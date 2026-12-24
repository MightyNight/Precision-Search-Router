# Step-by-Step Setup SOP (10 Search Providers + Zero-Leak Configuration)

> **Golden rule**: Every provider is **optional**. Leave any key blank (press Enter) and the router **silently skips it** with zero errors.
> Beginners should start with the **first 4 free-tier providers** (no credit card required).

---

## 1. Safest Zero-Leak Setup (Recommended)

Do **not** paste API keys into AI chats, `.env` files inside Git repos, or plain CLI arguments (`setx KEY "xxx"` leaks into shell history).

Run the interactive wizard from the repository root:

```bash
# Start interactive wizard (Windows: use `python`; macOS/Linux: use `python3`)
python scripts/setup_keys.py

# Configure only the 4 free-tier providers and auto-open signup pages in your browser
python scripts/setup_keys.py --only-free --open

# Add specific optional paid providers later
python scripts/setup_keys.py --only parallel,serper --open

# Show masked status and balances
python scripts/setup_keys.py --status
```

- Input uses `getpass` — **nothing is echoed on screen** while pasting.
- Windows saves directly to `HKCU\Environment` via `winreg` (never puts secrets in process args).
- macOS / Linux saves to `~/.config/precision-search-router/.env` with `chmod 600` (outside the repo).
- Press **Enter** to skip any provider; type **`CLEAR`** to remove an existing key.

---

## 2. Free-Tier Core Providers (4)

1. **Linkup (`LINKUP_API_KEY`)** — **$20/mo topped back up** (~4,000 standard searches, no card; **requires an eligible work/professional email**). Live balance via `GET /v1/credits/balance`.
   - Open [https://app.linkup.so/sign-up](https://app.linkup.so/sign-up) → Sign up with work email → Verify email → Copy API key from dashboard.
2. **Exa (`EXA_API_KEY`)** — **$10/mo recurring** (~2,500 Lite searches, no card) + **$10 one-time onboarding bonus**. Local ledger tracks `costDollars.total`.
   - Open [https://dashboard.exa.ai/](https://dashboard.exa.ai/) → Sign in → **API Keys** → Create & copy key.
3. **Tavily (`TAVILY_API_KEY`)** — **1,000 credits/mo** (resets on the 1st, no card). Live balance via `GET /usage`.
   - Open [https://app.tavily.com/](https://app.tavily.com/) → Sign in → **Home / API Keys** → Copy `tvly-...` key.
4. **Tencent Yuanbao Search WSA (`TENCENTCLOUD_WSA_APIKEY`)** — Strongest for authoritative Chinese / gov / WeChat sources (promotional free tier + ¥14–26/1k PAYG). Local monthly counter.
   - Open [https://console.cloud.tencent.com/wsapi/index?tab=apikey](https://console.cloud.tencent.com/wsapi/index?tab=apikey) → Enable service → Create & copy `sk-...` key.

---

## 3. Optional Paid / Extra Providers (6 — Blank = Auto-Disabled)

| Provider | Env Var | Typical Pricing / Trial | Best For | Direct Link |
| :--- | :--- | :--- | :--- | :--- |
| **Parallel** | `PARALLEL_API_KEY` | **$1/1k** Fast/Turbo ($5/mo free, card required) | Best cost/performance AI-native search | [platform.parallel.ai](https://platform.parallel.ai/) |
| **Firecrawl** | `FIRECRAWL_API_KEY` | **1,000 credits/mo** free (no card); $16+/mo paid | Search + dynamic scraping / PDF to Markdown | [firecrawl.dev/app/api-keys](https://www.firecrawl.dev/app/api-keys) |
| **Perplexity Search API** | `PERPLEXITY_API_KEY` | Paid (~**$5/1k**) | Fastest factual latency (~0.34s) | [perplexity.ai/settings/api](https://www.perplexity.ai/settings/api) |
| **Brave Search API** | `BRAVE_SEARCH_API_KEY` | **$5/1k** (trial requires card) | Independent privacy-focused index | [api-dashboard.search.brave.com](https://api-dashboard.search.brave.com/) |
| **Serper** | `SERPER_API_KEY` | ~**$1/1k** (one-time signup credits) | Google SERP JSON, strong multi-hop | [serper.dev](https://serper.dev/) |
| **Bocha (博查)** | `BOCHA_API_KEY` | Console pricing | Chinese AI search + summaries | [open.bochaai.com](https://open.bochaai.com/) |

---

## 4. Verify After Setup

```bash
python scripts/setup_keys.py --status
python skills/precision-search-router/scripts/multi_search.py --balance
python skills/precision-search-router/scripts/multi_search.py --provider auto --query="Model Context Protocol specification"
```
