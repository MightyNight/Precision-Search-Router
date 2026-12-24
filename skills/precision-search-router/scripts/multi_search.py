#!/usr/bin/env python3
"""Zero-dependency unified CLI for 10 AI & web search APIs.

Optional activation:
- Leave any API key unset/blank and that platform is automatically excluded
  from routing (never raises a missing-key error in `auto` / `cn` / `global` mode).

Security & zero-token balance footer:
- Reads keys from env -> Windows HKCU\\Environment -> POSIX ~/.config/precision-search-router/.env
- Never prints or logs API keys
- Appends live balance (Linkup, Tavily), local response-cost ledger (Exa),
  or local monthly call counts (other platforms without public balance endpoints).
"""

import argparse
import datetime
import gzip
import html
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from http.client import HTTPSConnection
from typing import Callable, Dict, List, Optional, Tuple

POSIX_ENV_PATH = os.path.expanduser("~/.config/precision-search-router/.env")
CACHE_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".quota_cache.json")

# Metadata shared with scripts/setup_keys.py (no secrets!)
PLATFORMS: List[dict] = [
    {
        "id": "linkup",
        "name": "Linkup",
        "env": "LINKUP_API_KEY",
        "region": "global",
        "tier": "free",
        "free_hint": "工作邮箱每月补足 $20（约 4,000 次标准搜索，免绑卡）",
        "signup_url": "https://app.linkup.so/sign-up",
    },
    {
        "id": "exa",
        "name": "Exa",
        "env": "EXA_API_KEY",
        "region": "global",
        "tier": "free",
        "free_hint": "每月 $10（约 2,500 次 Lite，免绑卡）+ $10 新手奖励",
        "signup_url": "https://dashboard.exa.ai/",
    },
    {
        "id": "tavily",
        "name": "Tavily",
        "env": "TAVILY_API_KEY",
        "region": "global",
        "tier": "free",
        "free_hint": "每月 1,000 credits（免绑卡，1 号重置）",
        "signup_url": "https://app.tavily.com/",
    },
    {
        "id": "tencent_wsa",
        "name": "腾讯元宝搜索 (WSA)",
        "env": "TENCENTCLOUD_WSA_APIKEY",
        "region": "cn",
        "tier": "free",
        "free_hint": "中文权威/政务/公众号（活动期有免费额度，按量 ¥14-26/千次）",
        "signup_url": "https://console.cloud.tencent.com/wsapi/index?tab=apikey",
    },
    {
        "id": "parallel",
        "name": "Parallel",
        "env": "PARALLEL_API_KEY",
        "region": "global",
        "tier": "paid",
        "free_hint": "可选：$1/千次 Fast/Turbo（$5/月免费需绑卡）",
        "signup_url": "https://platform.parallel.ai/",
    },
    {
        "id": "firecrawl",
        "name": "Firecrawl",
        "env": "FIRECRAWL_API_KEY",
        "region": "global",
        "tier": "paid",
        "free_hint": "可选：搜索+抓取 Markdown（每月 1,000 credits 免卡，付费 $16+/月）",
        "signup_url": "https://www.firecrawl.dev/app/api-keys",
    },
    {
        "id": "perplexity",
        "name": "Perplexity Search API",
        "env": "PERPLEXITY_API_KEY",
        "region": "global",
        "tier": "paid",
        "free_hint": "可选：超低时延 ~0.34s 事实搜索（约 $5/千次，付费）",
        "signup_url": "https://www.perplexity.ai/settings/api",
    },
    {
        "id": "brave",
        "name": "Brave Search API",
        "env": "BRAVE_SEARCH_API_KEY",
        "region": "global",
        "tier": "paid",
        "free_hint": "可选：独立索引隐私友好（$5/千次，试用需绑卡）",
        "signup_url": "https://api-dashboard.search.brave.com/",
    },
    {
        "id": "serper",
        "name": "Serper (Google SERP)",
        "env": "SERPER_API_KEY",
        "region": "global",
        "tier": "paid",
        "free_hint": "可选：Google 原始结果 JSON（~$1/千次，送一次性注册额度）",
        "signup_url": "https://serper.dev/",
    },
    {
        "id": "bocha",
        "name": "博查搜索 (Bocha)",
        "env": "BOCHA_API_KEY",
        "region": "cn",
        "tier": "paid",
        "free_hint": "可选：国内中文 AI 搜索 + 摘要/重排（按控制台计费）",
        "signup_url": "https://open.bochaai.com/",
    },
]

PLATFORM_MAP = {p["id"]: p for p in PLATFORMS}
CN_PRIORITY = ["tencent_wsa", "bocha"]
GLOBAL_PRIORITY = ["linkup", "exa", "tavily", "parallel", "serper", "perplexity", "brave", "firecrawl"]


def _read_posix_env() -> Dict[str, str]:
    values: Dict[str, str] = {}
    if not os.path.isfile(POSIX_ENV_PATH):
        return values
    try:
        with open(POSIX_ENV_PATH, "r", encoding="utf-8") as f:
            for line in f:
                s = line.strip()
                if not s or s.startswith("#") or "=" not in s:
                    continue
                k, v = s.split("=", 1)
                values[k.strip()] = v.strip().strip('"').strip("'")
    except OSError:
        pass
    return values


def get_key(env_name: str) -> Optional[str]:
    val = os.getenv(env_name)
    if val and val.strip():
        return val.strip()
    if sys.platform == "win32":
        try:
            import winreg  # type: ignore

            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Environment") as key:
                reg_val, _ = winreg.QueryValueEx(key, env_name)
                if reg_val and str(reg_val).strip():
                    return str(reg_val).strip()
        except OSError:
            pass
    else:
        val = _read_posix_env().get(env_name)
        if val:
            return val
    return None


def is_configured(pid: str) -> bool:
    return bool(get_key(PLATFORM_MAP[pid]["env"]))


def configured_ids(region: Optional[str] = None) -> List[str]:
    order = CN_PRIORITY if region == "cn" else (GLOBAL_PRIORITY if region == "global" else GLOBAL_PRIORITY + CN_PRIORITY)
    return [pid for pid in order if is_configured(pid)]


def post_json(url: str, headers: Dict[str, str], body: dict, timeout: int = 30) -> dict:
    data = json.dumps(body).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read()
        if "gzip" in (resp.headers.get("Content-Encoding") or "").lower():
            raw = gzip.decompress(raw)
        return json.loads(raw.decode("utf-8", errors="replace"))


def get_json(url: str, headers: Dict[str, str], timeout: int = 10) -> dict:
    req = urllib.request.Request(url, headers=headers, method="GET")
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read()
        if "gzip" in (resp.headers.get("Content-Encoding") or "").lower():
            raw = gzip.decompress(raw)
        return json.loads(raw.decode("utf-8", errors="replace"))


def load_cache() -> dict:
    cur_month = datetime.date.today().strftime("%Y-%m")
    try:
        with open(CACHE_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, ValueError):
        data = {}
    exa = data.setdefault("exa", {"month": cur_month, "monthly_remaining": 10.0, "onboarding_remaining": 0.0})
    if exa.get("month") != cur_month:
        exa["month"] = cur_month
        exa["monthly_remaining"] = 10.0
    counts = data.setdefault("counts", {"month": cur_month})
    if counts.get("month") != cur_month:
        data["counts"] = {"month": cur_month}
    return data


def save_cache(data: dict) -> None:
    try:
        with open(CACHE_PATH, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except OSError:
        pass


def record_call(pid: str, inc: int = 1) -> str:
    data = load_cache()
    counts = data["counts"]
    counts[pid] = int(counts.get(pid, 0)) + max(0, inc)
    if inc > 0:
        save_cache(data)
    return f"本月本地计次: {counts[pid]}次"


def fetch_linkup_balance() -> str:
    key = get_key("LINKUP_API_KEY")
    if not key:
        return "未配置"
    try:
        res = get_json("https://api.linkup.so/v1/credits/balance", {"Authorization": f"Bearer {key}"}, timeout=6)
        bal = res.get("balance")
        if bal is not None:
            return f"余额: ${float(bal):.2f}"
    except Exception:
        pass
    return "余额查询失败"


def fetch_tavily_balance() -> str:
    key = get_key("TAVILY_API_KEY")
    if not key:
        return "未配置"
    try:
        res = get_json("https://api.tavily.com/usage", {"Authorization": f"Bearer {key}"}, timeout=6)
        acc = res.get("account") or {}
        used, limit = acc.get("plan_usage"), acc.get("plan_limit")
        if used is not None and limit is not None:
            return f"余额: {max(0, int(limit) - int(used))}/{int(limit)} credits"
    except Exception:
        pass
    return "余额查询失败"


def update_exa_balance(cost: Optional[float]) -> str:
    data = load_cache()
    exa = data["exa"]
    if cost and cost > 0:
        m_rem = float(exa.get("monthly_remaining", 0.0))
        o_rem = float(exa.get("onboarding_remaining", 0.0))
        if m_rem >= cost:
            exa["monthly_remaining"] = round(m_rem - cost, 4)
        else:
            left = cost - m_rem
            exa["monthly_remaining"] = 0.0
            exa["onboarding_remaining"] = round(max(0.0, o_rem - left), 4)
        save_cache(data)
    total = float(exa.get("monthly_remaining", 0.0)) + float(exa.get("onboarding_remaining", 0.0))
    return f"估算余额: ~${total:.2f}"


def clean_text(text: str, max_len: int) -> str:
    text = html.unescape(text or "")
    text = re.sub(r"\s+", " ", text).strip()
    if max_len > 0 and len(text) > max_len:
        return text[:max_len].rstrip() + "..."
    return text


def _need_key(pid: str) -> str:
    env_name = PLATFORM_MAP[pid]["env"]
    key = get_key(env_name)
    if not key:
        raise RuntimeError(f"{pid} 未配置（缺少 {env_name}），已跳过。运行 python scripts/setup_keys.py 可交互式配置。")
    return key


# --- Provider implementations ---

def search_linkup(args, domains: List[str]) -> Tuple[List[dict], str, str]:
    key = _need_key("linkup")
    body: dict = {"q": args.query, "depth": args.linkup_depth, "outputType": "searchResults", "maxResults": args.max_results}
    if domains:
        body["includeDomains"] = domains
    res = post_json("https://api.linkup.so/v1/search", {"Content-Type": "application/json", "Authorization": f"Bearer {key}"}, body)
    items = [
        {"title": clean_text(r.get("name", ""), 180), "url": r.get("url", ""), "snippet": clean_text(r.get("content", ""), args.snippet_len), "date": r.get("publishedAt", "") or ""}
        for r in res.get("results", [])[: args.max_results]
    ]
    return items, f"linkup/{args.linkup_depth}", fetch_linkup_balance()


def search_exa(args, domains: List[str]) -> Tuple[List[dict], str, str]:
    key = _need_key("exa")
    body: dict = {"query": args.query, "type": args.exa_type, "numResults": args.max_results, "contents": {"highlights": {"maxCharacters": max(200, args.snippet_len)}}}
    if domains:
        body["includeDomains"] = domains
    res = post_json("https://api.exa.ai/search", {"Content-Type": "application/json", "x-api-key": key}, body)
    cost = res.get("costDollars", {}).get("total")
    items = []
    for r in res.get("results", [])[: args.max_results]:
        hl = r.get("highlights") or []
        snip = " | ".join(hl) if hl else (r.get("text") or "")
        items.append({"title": clean_text(r.get("title", ""), 180), "url": r.get("url", ""), "snippet": clean_text(snip, args.snippet_len), "date": (r.get("publishedDate") or "")[:10]})
    meta = f"exa/{args.exa_type}" + (f" (${cost})" if cost is not None else "")
    return items, meta, update_exa_balance(float(cost) if cost is not None else None)


def search_tavily(args, domains: List[str]) -> Tuple[List[dict], str, str]:
    key = _need_key("tavily")
    body: dict = {"query": args.query, "search_depth": args.tavily_depth, "max_results": args.max_results, "include_answer": False, "include_raw_content": False}
    if domains:
        body["include_domains"] = domains
    res = post_json("https://api.tavily.com/search", {"Content-Type": "application/json", "Authorization": f"Bearer {key}"}, body)
    items = [
        {"title": clean_text(r.get("title", ""), 180), "url": r.get("url", ""), "snippet": clean_text(r.get("content", ""), args.snippet_len), "date": (r.get("published_date") or "")[:10]}
        for r in res.get("results", [])[: args.max_results]
    ]
    return items, f"tavily/{args.tavily_depth}", fetch_tavily_balance()


def search_tencent_wsa(args, domains: List[str]) -> Tuple[List[dict], str, str]:
    key = _need_key("tencent_wsa")
    body: dict = {"Query": args.query, "Switch": "open_summary"}
    if domains:
        body["Site"] = domains[0]
    cnt = max(10, min(50, ((args.max_results + 9) // 10) * 10))
    body["Cnt"] = cnt
    conn = HTTPSConnection("api.wsa.cloud.tencent.com", timeout=20)
    conn.request(
        "POST",
        "/SearchPro",
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json; charset=utf-8", "Accept-Encoding": "gzip", "Host": "api.wsa.cloud.tencent.com"},
        body=json.dumps(body).encode("utf-8"),
    )
    resp = conn.getresponse()
    raw = resp.read()
    if "gzip" in (resp.getheader("Content-Encoding") or "").lower():
        raw = gzip.decompress(raw)
    data = json.loads(raw.decode("utf-8", errors="replace"))
    rsp = data.get("Response") or {}
    if rsp.get("Error"):
        raise RuntimeError(rsp["Error"].get("Message", "Tencent WSA error"))
    items, seen = [], set()
    for p in rsp.get("Pages") or []:
        doc = json.loads(p)
        url = doc.get("url") or ""
        if "big5." in url:
            continue
        norm = re.sub(r"[?#].*$", "", url)
        if norm in seen:
            continue
        seen.add(norm)
        title = clean_text(doc.get("title", ""), 180)
        snip = clean_text(doc.get("passage") or doc.get("content") or "", args.snippet_len)
        if not title:
            continue
        items.append({"title": title, "url": url, "snippet": snip, "date": doc.get("date", "") or ""})
        if len(items) >= args.max_results:
            break
    return items, "tencent_wsa/open_summary", record_call("tencent_wsa", 1) + "(无公开余额API)"


def search_parallel(args, domains: List[str]) -> Tuple[List[dict], str, str]:
    key = _need_key("parallel")
    body: dict = {
        "objective": args.query,
        "search_queries": [args.query],
        "advanced_settings": {"max_results": args.max_results, "excerpt_settings": {"max_chars_per_result": max(300, args.snippet_len)}},
    }
    res = post_json("https://api.parallel.ai/v1/search", {"Content-Type": "application/json", "x-api-key": key}, body)
    items = []
    for r in (res.get("results") or [])[: args.max_results]:
        excerpts = r.get("excerpts") or []
        snip = " | ".join(excerpts) if isinstance(excerpts, list) else str(excerpts)
        items.append({"title": clean_text(r.get("title", ""), 180), "url": r.get("url", ""), "snippet": clean_text(snip, args.snippet_len), "date": (r.get("publish_date") or "")[:10]})
    return items, "parallel/search", record_call("parallel", 1)


def search_firecrawl(args, domains: List[str]) -> Tuple[List[dict], str, str]:
    key = _need_key("firecrawl")
    body: dict = {"query": args.query, "limit": args.max_results}
    res = post_json("https://api.firecrawl.dev/v2/search", {"Content-Type": "application/json", "Authorization": f"Bearer {key}"}, body)
    data = res.get("data")
    rows = data.get("web", []) if isinstance(data, dict) else (data if isinstance(data, list) else [])
    items = [
        {"title": clean_text(r.get("title", ""), 180), "url": r.get("url", ""), "snippet": clean_text(r.get("description") or r.get("markdown") or "", args.snippet_len), "date": ""}
        for r in rows[: args.max_results]
    ]
    return items, "firecrawl/v2", record_call("firecrawl", 1)


def search_perplexity(args, domains: List[str]) -> Tuple[List[dict], str, str]:
    key = _need_key("perplexity")
    body: dict = {"query": args.query, "max_results": args.max_results}
    res = post_json("https://api.perplexity.ai/search", {"Content-Type": "application/json", "Authorization": f"Bearer {key}"}, body)
    items = [
        {"title": clean_text(r.get("title", ""), 180), "url": r.get("url", ""), "snippet": clean_text(r.get("snippet", ""), args.snippet_len), "date": (r.get("date") or "")[:10]}
        for r in (res.get("results") or [])[: args.max_results]
    ]
    return items, "perplexity/search", record_call("perplexity", 1)


def search_brave(args, domains: List[str]) -> Tuple[List[dict], str, str]:
    key = _need_key("brave")
    qs = urllib.parse.urlencode({"q": args.query, "count": min(20, max(1, args.max_results))})
    res = get_json(f"https://api.search.brave.com/res/v1/web/search?{qs}", {"Accept": "application/json", "X-Subscription-Token": key})
    items = [
        {"title": clean_text(r.get("title", ""), 180), "url": r.get("url", ""), "snippet": clean_text(r.get("description", ""), args.snippet_len), "date": (r.get("page_age") or "")[:10]}
        for r in ((res.get("web") or {}).get("results") or [])[: args.max_results]
    ]
    return items, "brave/web", record_call("brave", 1)


def search_serper(args, domains: List[str]) -> Tuple[List[dict], str, str]:
    key = _need_key("serper")
    body: dict = {"q": args.query, "num": args.max_results}
    res = post_json("https://google.serper.dev/search", {"Content-Type": "application/json", "X-API-KEY": key}, body)
    items = [
        {"title": clean_text(r.get("title", ""), 180), "url": r.get("link", ""), "snippet": clean_text(r.get("snippet", ""), args.snippet_len), "date": (r.get("date") or "")[:10]}
        for r in (res.get("organic") or [])[: args.max_results]
    ]
    return items, "serper/google", record_call("serper", 1)


def search_bocha(args, domains: List[str]) -> Tuple[List[dict], str, str]:
    key = _need_key("bocha")
    body: dict = {"query": args.query, "summary": True, "count": args.max_results}
    res = post_json("https://api.bochaai.com/v1/web-search", {"Content-Type": "application/json", "Authorization": f"Bearer {key}"}, body)
    pages = ((res.get("data") or {}).get("webPages") or {}).get("value") or []
    items = [
        {"title": clean_text(r.get("name", ""), 180), "url": r.get("url", ""), "snippet": clean_text(r.get("summary") or r.get("snippet") or "", args.snippet_len), "date": (r.get("datePublished") or "")[:10]}
        for r in pages[: args.max_results]
    ]
    return items, "bocha/web", record_call("bocha", 1)


RUNNERS: Dict[str, Callable] = {
    "linkup": search_linkup,
    "exa": search_exa,
    "tavily": search_tavily,
    "tencent_wsa": search_tencent_wsa,
    "parallel": search_parallel,
    "firecrawl": search_firecrawl,
    "perplexity": search_perplexity,
    "brave": search_brave,
    "serper": search_serper,
    "bocha": search_bocha,
}


def balance_summary() -> str:
    parts = []
    for p in PLATFORMS:
        pid = p["id"]
        if not is_configured(pid):
            continue
        if pid == "linkup":
            parts.append(f"Linkup（{fetch_linkup_balance()}）")
        elif pid == "exa":
            parts.append(f"Exa（{update_exa_balance(None)}）")
        elif pid == "tavily":
            parts.append(f"Tavily（{fetch_tavily_balance()}）")
        else:
            parts.append(f"{p['name']}（{record_call(pid, 0)}）")
    return " | ".join(parts) if parts else "当前未配置任何外部搜索 API Key（可运行 python scripts/setup_keys.py 进行引导配置）"


def run_provider(args) -> Tuple[List[dict], str, str]:
    domains = [d.strip() for d in args.include_domains.split(",") if d.strip()]
    if args.provider in RUNNERS:
        return RUNNERS[args.provider](args, domains)

    if args.provider == "cn":
        candidates = configured_ids("cn")
    elif args.provider == "global":
        candidates = configured_ids("global")
    else:
        has_cjk = bool(re.search(r"[\u4e00-\u9fff]", args.query))
        candidates = (configured_ids("cn") + configured_ids("global")) if has_cjk else (configured_ids("global") + configured_ids("cn"))

    if not candidates:
        raise RuntimeError("没有任何已激活的搜索平台（未配置的平台已自动跳过）。请运行 python scripts/setup_keys.py 配置至少一个 Key，或回退至内置 search_web。")

    errors = []
    for pid in candidates:
        try:
            return RUNNERS[pid](args, domains)
        except Exception as exc:
            errors.append(f"{pid}: {exc}")
    raise RuntimeError("所有已激活平台均失败: " + "; ".join(errors))


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Unified 10-platform AI & Web Search Router CLI")
    parser.add_argument("--query", default="", help="Search query")
    parser.add_argument("--provider", choices=["auto", "cn", "global"] + list(RUNNERS.keys()), default="auto")
    parser.add_argument("--max-results", type=int, default=5)
    parser.add_argument("--snippet-len", type=int, default=320)
    parser.add_argument("--include-domains", default="", help="Comma-separated domains")
    parser.add_argument("--exa-type", choices=["lite", "fast", "auto", "deep-lite", "deep"], default="lite")
    parser.add_argument("--tavily-depth", choices=["basic", "advanced"], default="basic")
    parser.add_argument("--linkup-depth", choices=["fast", "standard", "deep"], default="standard")
    parser.add_argument("--json", action="store_true", help="Output JSON instead of Markdown")
    parser.add_argument("--no-balance", action="store_true", help="Skip trailing balance fetch")
    parser.add_argument("--balance", action="store_true", help="Show balances/counts of activated platforms")
    parser.add_argument("--list", action="store_true", help="List all 10 platforms and activation status")
    parser.add_argument("--record-tencent", type=int, default=0, help="Increment local Tencent WSA call counter")
    args = parser.parse_args()

    if args.record_tencent > 0:
        print(f"腾讯元宝（{record_call('tencent_wsa', args.record_tencent)}, 无公开余额API）")
        return 0

    if args.list:
        for p in PLATFORMS:
            status = "已激活" if is_configured(p["id"]) else "未配置（自动跳过）"
            tier_tag = "免费主力" if p["tier"] == "free" else "可选收费"
            print(f"- {p['id']:12s} | {tier_tag} | {status} | {p['name']} ({p['env']})")
        return 0

    if args.balance:
        print(balance_summary())
        return 0

    if not args.query:
        print("## 搜索失败\n缺少 --query 参数（可用 --list 或 --balance）", file=sys.stderr)
        return 1

    try:
        items, meta, bal = run_provider(args)
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", errors="replace")[:400]
        print(f"## 搜索失败 ({e.code})\n{detail}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"## 搜索失败\n{e}", file=sys.stderr)
        return 1

    bal_suffix = "" if args.no_balance else f"（{bal}）"
    if args.json:
        print(json.dumps({"provider": meta, "balance": None if args.no_balance else bal, "query": args.query, "results": items}, ensure_ascii=False, indent=2))
        return 0

    print(f"## 查询词: {args.query} | 引擎: {meta}{bal_suffix} | 结果: {len(items)}条")
    for idx, item in enumerate(items, 1):
        date_str = f" ({item['date']})" if item.get("date") else ""
        print(f"{idx}. [{item['title']}]({item['url']}){date_str}")
        if item.get("snippet"):
            print(f"    - 摘要: {item['snippet']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
