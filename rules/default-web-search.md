---
trigger: always_on
description: "默认使用内置 search_web 省 Token；统一由「精准搜索」触发，自动判定内容意图并分流至已激活的 1-3 个搜索平台，末尾附零 Token 余额/计次回显。"
---

# 联网搜索统一路由与省 Token 规则

## 1. 默认策略（未触发精准搜索）
- 日常联网搜索、快速概念了解、通识查询与总结类检索，**默认使用内置 `search_web` 工具**，不主动调用外部搜索 API，节省额度与上下文 Token。

## 2. 统一触发开关：「精准搜索」→ 内容判定 → 自动分流
仅当用户明确说出 **「精准搜索」**（或明确点名某平台、明确要求核验一手原文/精确直链）时激活。先做内容与语言意图判定，再自动调用 **1 个（跨区/交叉核验时并行 2–3 个）已激活**的平台（未配置 Key 的平台自动跳过）：

| 判定出的内容类型 | 自动路由建议（默认省额度参数） |
| :--- | :--- |
| **中文一手权威 / 政策法规 / 政务公告 / 发文字号 / 腾讯生态** | `precision-search-router` `--provider cn`（优先 **腾讯元宝** → **博查**） |
| **英文/海外通用检索 / 国际资讯 / 官网 / API 定价核验** | `precision-search-router` `--provider global`（**Linkup → Exa → Tavily → Parallel → Serper → Perplexity → Brave → Firecrawl**） |
| **学术论文 / arXiv / 语义找相似页面 / GitHub 源码** | 优先 `--provider exa --exa-type lite` |
| **欧美商业调研 / 结构化来源核验 / 合规政策** | 优先 `--provider linkup --linkup-depth standard` |
| **多跳推理 / Google 原始排名（若已配）** | 优先 `--provider serper` |
| **超快事实检索（若已配）** | 优先 `--provider perplexity` |
| **搜索并抓取干净 Markdown（若已配）** | 优先 `--provider firecrawl` |
| **中英混合 / 国内外横向对比 / 多源交叉核验** | 并行调用 **2–3 个** 对应已激活平台，去重合并后给出结论 |

- **显式点名优先**：如用户写「精准搜索（用 Exa）...」，直接遵循指定平台。
- **路由透明与零 Token 余额回显**：每次回复末尾附一行极简标注，直接透传脚本括号内的余额/计次，例如：`搜索路由：linkup/standard（余额: $19.99）`、`exa/lite（估算余额: ~$19.99）`、`tavily/basic（余额: 999/1000 credits）`、`tencent_wsa/open_summary（本月本地计次: 10次, 无公开余额API）`。
- **安全红线**：严禁在规则文件、日志、聊天或提交记录中写入或回显任何明文 API Key。引导用户配置新 Key 时，统一提示其在本机终端运行 `python scripts/setup_keys.py`（隐藏粘贴输入）。
- **失败回退**：若已激活平台均失败（网络异常、限流、欠费或未配置任何 Key），自动回退至内置 `search_web` 并说明原因。
