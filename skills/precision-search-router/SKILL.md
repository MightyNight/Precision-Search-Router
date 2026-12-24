---
name: precision-search-router
description: Unified low-token multi-engine web search router supporting 10 AI & web search platforms (Linkup, Exa, Tavily, Tencent Yuanbao WSA, Parallel, Firecrawl, Perplexity, Brave, Serper, Bocha). Unconfigured platforms are silently skipped. Triggers on "精准搜索" with automatic intent routing and zero-token balance/count display.
---

# Precision-Search-Router Skill

统一封装 10 大主流联网搜索平台（4 个免费月度额度主力 + 6 个可选收费/补充平台），**零第三方依赖**、**留空自动跳过**、**零额外 LLM Token 余额/计次回显**。

## 常用命令（Windows 使用 `python`，勿用 Microsoft Store 占位符 `python3`）

```bash
# 查看已激活平台清单（不泄密）
python scripts/multi_search.py --list

# 查看所有已激活平台余额/本月本地计次
python scripts/multi_search.py --balance

# 自动按中英语言与已激活平台路由（推荐）
python scripts/multi_search.py --provider auto --query="your query"

# 指定区域或单个引擎
python scripts/multi_search.py --provider cn --query="2026年 国家补贴政策"
python scripts/multi_search.py --provider global --query="Model Context Protocol spec"
python scripts/multi_search.py --provider exa --exa-type lite --query="LLM tool use paper"
python scripts/multi_search.py --provider parallel --query="AI agent benchmarks 2026"
python scripts/multi_search.py --provider serper --query="Python 3.13 benchmarks"
```

## 可选平台环境变量（留空自动不激活）

| 类别 | 平台 ID | 环境变量 | 余额显示 |
| :--- | :--- | :--- | :--- |
| 免费主力 | `linkup` | `LINKUP_API_KEY` | 实时 API |
| 免费主力 | `exa` | `EXA_API_KEY` | 本地账本扣减 |
| 免费主力 | `tavily` | `TAVILY_API_KEY` | 实时 API |
| 免费主力 | `tencent_wsa` | `TENCENTCLOUD_WSA_APIKEY` | 本地月计次 |
| 可选收费 | `parallel` | `PARALLEL_API_KEY` | 本地月计次 |
| 可选收费 | `firecrawl` | `FIRECRAWL_API_KEY` | 本地月计次 |
| 可选收费 | `perplexity` | `PERPLEXITY_API_KEY` | 本地月计次 |
| 可选收费 | `brave` | `BRAVE_SEARCH_API_KEY` | 本地月计次 |
| 可选收费 | `serper` | `SERPER_API_KEY` | 本地月计次 |
| 可选收费 | `bocha` | `BOCHA_API_KEY` | 本地月计次 |

首次配置或补充新平台时，请引导用户在本机终端运行零泄密交互向导 `python scripts/setup_keys.py`（隐藏粘贴输入，不进命令历史、不落盘到仓库）。
