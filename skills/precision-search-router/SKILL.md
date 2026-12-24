---
name: precision-search-router
description: Antigravity-first, cross-harness unified low-token web search router supporting 10 AI & web search platforms (Linkup, Exa, Tavily, Tencent Yuanbao WSA, Parallel, Firecrawl, Perplexity, Brave, Serper, Bocha). Unconfigured platforms are silently skipped. Triggers on "精准搜索" with automatic intent routing and zero-token balance/count display.
---

# Precision-Search-Router Skill

优先适配 **Google Antigravity**，同时遵循 **Agent Skills 开放标准** 兼容 Claude Code / Cursor / OpenAI Codex / DeepSeek Harness (DSH) / WorkBuddy / OpenClaw 及通用 `~/.agents/skills`。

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

## 10 大可选平台与建议用法（留空自动不激活）

| 类别 | 平台 ID | 环境变量 | 建议场景 | 余额显示 |
| :--- | :--- | :--- | :--- | :--- |
| 免费主力 | `linkup` | `LINKUP_API_KEY` | 海外首选池、企业合规、结构化来源（工作邮箱 $20/月） | 实时 API |
| 免费主力 | `exa` | `EXA_API_KEY` | 学术论文、语义检索、省 Token 高亮片段（$10/月免卡） | 本地账本扣减 |
| 免费主力 | `tavily` | `TAVILY_API_KEY` | Agent 生态兜底、快速教程与跨框架检索（1,000 credits/月） | 实时 API |
| 免费主力 | `tencent_wsa` | `TENCENTCLOUD_WSA_APIKEY` | 中文一手权威、政务红头文件、公众号与直链 | 本地月计次 |
| 可选收费 | `parallel` | `PARALLEL_API_KEY` | 高频英文 Agent 高性价比主力（$1/千次） | 本地月计次 |
| 可选收费 | `firecrawl` | `FIRECRAWL_API_KEY` | 动态网页渲染、PDF 与干净 Markdown 提取 | 本地月计次 |
| 可选收费 | `perplexity` | `PERPLEXITY_API_KEY` | 超低时延（~0.34s）实时事实问答 | 本地月计次 |
| 可选收费 | `brave` | `BRAVE_SEARCH_API_KEY` | 独立索引、隐私敏感场景 | 本地月计次 |
| 可选收费 | `serper` | `SERPER_API_KEY` | 多跳推理、Google 原始排名/地缘结果 | 本地月计次 |
| 可选收费 | `bocha` | `BOCHA_API_KEY` | 国内中文 AI 搜索备选与摘要重排 | 本地月计次 |

首次配置或补充新平台时，请引导用户在本机终端运行零泄密交互向导 `python scripts/setup_keys.py`（隐藏粘贴输入，不进命令历史、不落盘到仓库）。
