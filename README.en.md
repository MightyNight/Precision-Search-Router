[中文](README.md) | **English**

# Precision-Search-Router

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Release](https://img.shields.io/github/v/release/MightyNight/Precision-Search-Router)
![Antigravity](https://img.shields.io/badge/Antigravity-First-4285F4.svg)
![Harness](https://img.shields.io/badge/Harness-Universal%20Agent%20Skills-success.svg)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)
![Python](https://img.shields.io/badge/python-3.8%2B-3776AB.svg)

An **Antigravity-first, cross-harness** AI Agent web search router: defaults to your built-in search tool to save tokens, and routes explicit **`精准搜索` / precision search** requests across **10 search providers** (4 free-tier core + 6 optional paid/extra providers). **Zero Python dependencies, zero-leak hidden-input key wizard, blank keys auto-disabled, and zero-extra-token balance footer.**

---

## 💡 Why This Project

1. **Always-on search MCP servers burn context tokens**: loading 3–5 search tool schemas every turn and dumping full scraped bodies wastes tokens fast.
2. **No single engine wins everywhere**: Tencent Yuanbao leads authoritative Chinese/gov sources, Exa excels at semantic/paper recall, Linkup shines on structured/compliant search, Serper excels at multi-hop Google SERPs, and Firecrawl dominates scraping/Markdown.
3. **API key hygiene is painful for beginners**: pasting keys into chats, `.env` files, or plain `setx` commands leaks secrets into logs and shell history.

**Precision-Search-Router** replaces bloated MCP stacks with a single zero-dependency Python CLI, a clean intent-routing rule, a hidden-input key setup wizard, and a beginner-friendly step-by-step SOP.

---

## ✨ Live Before-vs-After Showcase

Open **[docs/comparison.html](docs/comparison.html)** directly in your browser (zero external dependencies, light/dark toggle, CN/EN filter tabs) to inspect real side-by-side results comparing **built-in `search_web` vs Tencent Yuanbao WSA vs Exa (`lite`) vs Linkup (`standard`) vs Tavily (`basic`)** on the same 2026 AI agent search API comparison query — including measured latencies (`624 ms` to `~10,000 ms`), direct URL quality, timestamps, and real-world quirks.

---

## 🌐 All 10 Supported Providers Compared

> Prices reflect publicly listed rates as of late 2026 (confirm current pricing in each console). **All providers are optional — leave any key blank and it is silently excluded from routing.**

| Provider | Overview | Strengths | Limitations | Free Tier / Pricing | Requirements | Balance Tracking |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Linkup** | Structured AI search API built for compliance & provenance | ISO 27001 + SOC 2 Type II on all plans; failed calls unbilled; Zod/Pydantic JSON | `deep` mode is pricey ($50–55/1k); weaker CN ecosystem | **Topped up to $20/mo** (~4,000 standard); $5–$6/1k paid | No card, **work email required** | **Live REST API** |
| **Exa** | Neural/semantic & research-paper search engine (Exa 3.0) | Best semantic/paper recall; token-efficient `highlights`; low latency | Weaker CN gov coverage; ZDR requires Growth tier | **$10/mo** (~2,500 Lite) + **$10 onboarding**; `lite` $4 / `auto` $7 / `deep` $12 | No card | **Local ledger** (`costDollars`) |
| **Tavily** | Agent-native search with the broadest framework ecosystem | Turnkey LangChain/LlamaIndex integration; search/extract/crawl | Mid-pack multi-hop score; dynamic research credit burn | **1,000 credits/mo** (resets 1st); $8 PAYG / down to $5/1k | No card | **Live REST API** (`/usage`) |
| **Tencent Yuanbao WSA** | Tencent's Chinese web + gov + WeChat ecosystem index | Authoritative CN primary/gov docs, exact dates & direct URLs | Verbose full body by default (mitigated via `open_summary` + `big5.` filter) | Promo free tier; ¥14/¥20/¥26 per 1k PAYG | Tencent Cloud account | Local monthly count |
| **Parallel** *(optional)* | Self-indexed AI-native web intelligence API | **$1/1k Fast/Turbo** value leader; top short-fact & multi-hop scores | Heavy async tasks vary widely in price | **$1/1k** Turbo/Fast ($5/mo free credit) | Free credit requires card | Local monthly count |
| **Firecrawl** *(optional)* | Dynamic scraping/crawling first, `/v2/search` second | Best JS rendering, PDF parsing & clean Markdown extraction | Pure search accuracy trails dedicated search engines | **1,000 credits/mo** free (2 credits/10 results); $16+/mo | No card | Local monthly count |
| **Perplexity Search API** *(optional)* | Raw ranked web results API (no LLM synthesis overhead) | **Fastest median latency (~0.34s)**; top short-fact accuracy | Paid only | ~**$5/1k** | Paid account | Local monthly count |
| **Brave Search API** *(optional)* | Independent privacy-focused web index | Zero dependency on Google/Bing; flat transparent pricing | Free trial generally requires card | **$5/1k** | Trial requires card | Local monthly count |
| **Serper** *(optional)* | Low-cost Google SERP JSON API | Strongest multi-hop & regional Google ranking coverage | One-time signup credit (no monthly reset); snippets only | ~**$1/1k** | Email signup | Local monthly count |
| **Bocha (博查)** *(optional)* | Domestic Chinese AI search + semantic reranker | Good CN summaries & structured cards | Exact pricing shown in console | Console pricing | CN account | Local monthly count |

### Independent Public Benchmark Reference (Nov 2026 `dev.to/cloro`)

| Provider | SimpleQA | FreshQA | FRAMES (Multi-hop) | Median Latency |
| :--- | :---: | :---: | :---: | :---: |
| **Parallel** | **97.8%** | 82.1% | 65.7% | 2.99 s |
| **Perplexity Search API** | 97.5% | 84.1% | 62.9% | **0.34 s** |
| **Exa** | 97.3% | 82.7% | 63.8% | 0.74 s |
| **SerpApi / Google SERP (Serper ref.)** | 95.0% | **88.3%** | **78.2%** | 8.20 s |
| **Brave Search API** | 93.0% | 84.6% | 53.9% | 1.21 s |
| **Tavily** | 91.7% | 81.3% | 48.2% | 2.00 s |
| **Firecrawl** | 91.7% | 79.9% | 43.4% | 0.93 s |

---

## 🎯 Recommended Stacks

- **Zero-cost personal stack (start with the first 4)**: `Linkup` ($20/mo work email) + `Exa` ($10/mo) + `Tavily` (1,000 credits/mo) ≈ **7,500 free searches/mo**, plus `Tencent Yuanbao WSA` for Chinese primary sources.
- **High-volume English agents**: Add **`Parallel`** ($1/1k) and keep **`Exa Lite`** ($4/1k) for semantic/paper retrieval.
- **Multi-hop / Google ranking verification**: Add **`Serper`** (~$1/1k).
- **Real-time low-latency interactive agents**: Add **`Perplexity Search API`** (~0.34s).
- **Complex dynamic pages & PDFs**: Pair **any search provider → `Firecrawl` for Markdown extraction**.
- **Chinese backup / reranking**: Add **`Bocha`**.

---

## 🧩 Antigravity-First + Universal Harness Compatibility

| Harness | Default Skill Path | Rule Integration | Install Flag |
| :--- | :--- | :--- | :--- |
| **Google Antigravity (Primary)** | `~/.gemini/config/skills/` | Auto-installs `~/.gemini/config/rules/default-web-search.md` | `install.ps1` / `bash install.sh` (default) |
| **Claude Code** | `~/.claude/skills/` | Merge `rules/default-web-search.md` into `CLAUDE.md` | `-Target claude` / `--target claude` |
| **Cursor** | `~/.cursor/skills/` | Import into `.cursor/rules/` | `-Target cursor` / `--target cursor` |
| **OpenAI Codex** | `~/.codex/skills/` | Merge into `AGENTS.md` | `-Target codex` / `--target codex` |
| **DeepSeek Harness (DSH)** | `~/.dsh/skills/` | Auto-discovers single-depth `SKILL.md` | `-Target dsh` / `--target dsh` |
| **WorkBuddy / OpenClaw / Others** | `~/.agents/skills/` | Standard Agent Skills spec | `-Target agents` / `--dir <path>` |

---

## 🚀 Quick Start

```bash
git clone https://github.com/MightyNight/Precision-Search-Router.git
cd Precision-Search-Router

# Install (Antigravity-first; pass --target <harness> or --no-rule as needed)
bash install.sh

# Zero-leak hidden-input setup for the 4 free-tier core providers
python3 scripts/setup_keys.py --only-free --open

# Check masked status & balances
python3 scripts/setup_keys.py --status
python3 skills/precision-search-router/scripts/multi_search.py --balance

# Auto-routed search
python3 skills/precision-search-router/scripts/multi_search.py --provider auto --query="Model Context Protocol specification"
```

See [docs/SETUP_SOP.en.md](docs/SETUP_SOP.en.md) for click-by-click signup instructions.

---

## 🔄 Update Check

```bash
node scripts/check-update.mjs --force --verbose
node scripts/check-update.mjs --apply
```

Set `DISABLE_UPDATE_CHECK=1` to disable update notifications.

---

## License

[MIT](LICENSE) © 2026 MightyNight. Third-party search APIs are governed by their respective providers' terms of service.
