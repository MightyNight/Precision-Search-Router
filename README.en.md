[中文](README.md) | **English**

# Precision-Search-Router

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Release](https://img.shields.io/github/v/release/MightyNight/Precision-Search-Router)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)
![Python](https://img.shields.io/badge/python-3.8%2B-3776AB.svg)

A cross-harness **AI Agent web search router**: defaults to your built-in search tool to save tokens, and routes explicit **`精准搜索` / precision search** requests across **10 search providers** (4 free-tier core + 6 optional paid/extra providers). **Zero Python dependencies, zero-leak hidden-input key wizard, blank keys auto-disabled, and zero-extra-token balance footer.**

---

## 💡 Why This Project

1. **Always-on search MCP servers burn context tokens**: loading 3–5 search tool schemas every turn and dumping full scraped bodies wastes tokens fast.
2. **No single engine wins everywhere**: Tencent Yuanbao excels on authoritative Chinese/government sources, Exa leads semantic/paper recall, Linkup shines on structured/compliant search, Serper excels at multi-hop Google SERPs, and Firecrawl dominates scraping/Markdown.
3. **API key hygiene is painful for beginners**: pasting keys into chats, `.env` files, or plain `setx` commands leaks secrets into logs and shell history.

**Precision-Search-Router** replaces bloated MCP stacks with a single zero-dependency Python CLI, a clean intent-routing rule, a hidden-input key setup wizard, and a beginner-friendly step-by-step SOP.

---

## ✨ Features

- **10 optional providers (leave blank = automatically skipped)**:
  - **Free-tier core (4)**: Linkup ($20/mo work email), Exa ($10/mo no card + $10 onboarding), Tavily (1,000 credits/mo no card), Tencent Yuanbao Search WSA.
  - **Optional paid / extra (6)**: Parallel, Firecrawl (`/v2/search`), Perplexity Search API, Brave Search API, Serper (Google SERP), Bocha.
- **Zero-leak interactive setup (`scripts/setup_keys.py`)**:
  - Uses `getpass` hidden paste (no screen echo, no CLI args, no shell history).
  - Writes to `HKCU\Environment` via `winreg` on Windows, or `~/.config/precision-search-router/.env` (`0600`) on macOS/Linux.
  - `--open` launches official signup pages directly; see [docs/SETUP_SOP.en.md](docs/SETUP_SOP.en.md).
- **Zero-extra-token balance / counter footer**:
  - Live balances for **Linkup** and **Tavily**, local response-cost ledger for **Exa**, and local monthly call counters for providers without public balance APIs.
- **Cross-harness installer**: auto-detects Antigravity, Claude Code, Cursor, Codex, DSH, and `~/.agents/skills`.

---

## 🚀 Quick Start

```bash
git clone https://github.com/MightyNight/Precision-Search-Router.git
cd Precision-Search-Router

# Install skill (use install.ps1 / install.bat on Windows, bash install.sh on macOS/Linux)
bash install.sh

# Configure only the 4 free-tier providers with hidden paste & auto-open signup links
python3 scripts/setup_keys.py --only-free --open

# Check masked status and balances
python3 scripts/setup_keys.py --status
python3 skills/precision-search-router/scripts/multi_search.py --balance

# Run auto-routed search
python3 skills/precision-search-router/scripts/multi_search.py --provider auto --query="Model Context Protocol specification"
```

---

## 🔄 Update Check

Built-in 24h-cached GitHub Release notifier (`notify` mode by default; offline-safe; never overwrites dirty local edits):

```bash
node scripts/check-update.mjs --force --verbose
node scripts/check-update.mjs --apply
```

Set `DISABLE_UPDATE_CHECK=1` to disable update checks.

---

## License

[MIT](LICENSE) © 2026 MightyNight. Third-party search APIs are governed by their respective providers' terms of service.
