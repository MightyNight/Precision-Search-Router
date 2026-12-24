[中文](README.md) | **English**

# Precision-Search-Router

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Release](https://img.shields.io/github/v/release/MightyNight/Precision-Search-Router)
![Antigravity](https://img.shields.io/badge/Antigravity-First-4285F4.svg)
![Harness](https://img.shields.io/badge/Harness-Universal%20Agent%20Skills-success.svg)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)
![Python](https://img.shields.io/badge/python-3.8%2B-3776AB.svg)

An **Antigravity-first, cross-harness** AI Agent web search router: defaults to your built-in search tool to save tokens, and routes explicit **`精准搜索` / precision search** requests across **10 search providers** (4 free-tier core + 6 optional paid/extra providers). **Zero Python dependencies, zero-leak hidden-input key wizard, blank keys auto-disabled, and zero-extra-token balance footer.**

> [!IMPORTANT]
> **Disabled by default to save tokens and free quotas.**
> Whenever you are **not satisfied with the default search results** — or want **stronger primary sources and deeper research** — simply send **`精准搜索`** (or ask for a precision search) to trigger a second-pass multi-engine search upgrade.

---

## 💡 Why This Project

The idea grew from a simple pairing: hearing several overseas AI search tools mentioned on **Liu Run's livestream**, and reading a WeChat article introducing **Tencent Yuanbao Search**. That sparked the thought of **combining the best Chinese and global search engines in one workflow** — upgrading source quality, traceability, and final output quality.

Whether you are drafting **business plans, executive reports, or market research**, or simply **expanding your learning of global knowledge**, better primary sources directly raise the credibility and depth of every answer. Along the way, this project also solves three practical engineering pain points:
1. **Always-on search MCP servers burn context tokens**: loading 3–5 search tool schemas every turn and dumping full scraped bodies wastes tokens fast.
2. **No single engine wins everywhere**: Tencent Yuanbao leads authoritative Chinese/gov sources, Exa excels at semantic/paper recall, Linkup shines on structured/compliant search, Serper excels at multi-hop Google SERPs, and Firecrawl dominates scraping/Markdown.
3. **API key hygiene is painful for beginners**: pasting keys into chats, `.env` files, or plain `setx` commands leaks secrets into logs and shell history.

**Precision-Search-Router** replaces bloated MCP stacks with a single zero-dependency Python CLI, a clean intent-routing rule, a hidden-input key setup wizard, and a beginner-friendly step-by-step SOP.

---

## ✨ Live Before-vs-After Comparison

View **[docs/COMPARISON.md](docs/COMPARISON.md)** directly on GitHub (native Markdown tables, Mermaid latency chart, and collapsible real results) comparing **built-in `search_web` vs Tencent Yuanbao WSA (`624 ms`) vs Exa (`lite`, `$0.004`) vs Linkup (`standard`, `$0.005`) vs Tavily (`basic`, `1 credit`)**.

---

## 🌐 10 Supported Providers (Quick Overview)

> All providers are optional — **leave blank to auto-skip**. Full benchmarks and live outputs are in **[docs/COMPARISON.md](docs/COMPARISON.md)**; click-by-click signup links are in **[docs/SETUP_SOP.en.md](docs/SETUP_SOP.en.md)**.

### Free-Tier Core (4 — Recommended Starting Set)

| Provider | Free Allowance | Best For | Balance |
| :--- | :--- | :--- | :--- |
| **[Linkup](https://app.linkup.so/sign-up)** | **$20/mo** (work email, no card) | Structured JSON, compliance, official pricing | Live API |
| **[Exa](https://dashboard.exa.ai/)** | **$10/mo + $10 bonus** (no card) | Papers, semantic search, token-light highlights | Local ledger |
| **[Tavily](https://app.tavily.com/)** | **1,000 credits/mo** (no card) | Broadest agent ecosystem, solid fallback | Live API |
| **[Tencent Yuanbao WSA](https://console.cloud.tencent.com/wsapi/index?tab=apikey)** | Promo free tier (¥14–26/1k PAYG) | Authoritative CN/gov/WeChat, 624 ms | Local count |

### Optional Paid / Extra (6)

| Provider | Pricing / Trial | Best For |
| :--- | :--- | :--- |
| **[Parallel](https://platform.parallel.ai/)** | **$1/1k** ($5/mo card req.) | High-volume English agents |
| **[Firecrawl](https://www.firecrawl.dev/app/api-keys)** | 1,000 credits/mo free; $16+/mo | Dynamic scraping & PDF to Markdown |
| **[Perplexity](https://www.perplexity.ai/settings/api)** | ~$5/1k (paid) | Fastest latency (~0.34 s) |
| **[Brave Search](https://api-dashboard.search.brave.com/)** | $5/1k (trial card req.) | Independent privacy-focused index |
| **[Serper](https://serper.dev/)** | ~$1/1k (signup credits) | Google SERP JSON, multi-hop |
| **[Bocha](https://open.bochaai.com/)** | Console pricing | Chinese AI search & reranking |

**Recommended stacks**: Start with `Linkup + Exa + Tavily` (~**7,500 free searches/mo**) + `Tencent Yuanbao WSA`; add `Parallel`/`Serper` for scale/multi-hop, or pair any search with `Firecrawl` for full Markdown extraction.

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
