# 实测效果对比：内置默认搜索 vs 四大已激活专业引擎

> 采集时间：**2026-12-24**（现场真实调用，无美化、无造假，真实槽点全部保留）
> 中文查询词：`2026年 最好的 AI Agent 搜索 API 平台 对比`
> 英文查询词：`best web search API for AI agents 2026 comparison pricing`

[← 返回 README](../README.md) · [小白逐步配置 SOP](SETUP_SOP.md)

---

## 一、使用前 vs 使用后（一眼看懂）

| 维度 | 使用前：仅内置 `search_web` | 使用后：默认省 Token + `精准搜索` 分流 |
| :--- | :--- | :--- |
| **日常小查询** | 省事省 Token，直接给 AI 归纳摘要 | **继续走默认 `search_web`**，0 外部 API 消耗 |
| **直链可用性** | ❌ 全部是 `vertexaisearch...` 临时跳转链 | ✅ **100% 原始落地直链**，可审计核验真伪 |
| **发布时间** | ❌ 无时间戳，无法判断是否过时 | ✅ 元宝**精确到秒**、Exa **5/5**、Linkup **3/5** |
| **信源权威与时效** | 偏二手媒体汇总，漏掉 `Linkup` / 腾讯元宝 | 元宝 **624 ms 命中 28 分钟前报道**；Linkup 命中**官方计费文档** |
| **实测耗时** | 中文约 **`10,000 ms`** | 元宝 **`624 ms`** / Exa **`1,552 ms`** / Tavily **`3,902 ms`** |
| **额外 Token 成本** | 无 | **0 MCP Schema Token**，末尾仅约 **10 Token** 余额括号回显 |

---

## 二、实测耗时对比（ms，越短越快）

```mermaid
xychart-beta
    title "实测响应耗时对比（毫秒，越低越快）"
    x-axis ["腾讯元宝 WSA", "Exa (lite)", "Tavily (basic)", "Linkup (standard)", "默认 search_web"]
    y-axis "耗时 (ms)" 0 --> 11000
    bar [624, 1552, 3902, 6550, 10000]
```

---

## 三、维度横向评分表

| 平台 | 实测耗时 | 直链 | 日期 | 最新命中时间 | 本次成本 / 余额 | 一句话实测评价 |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **默认 `search_web`** | ~10 s | ❌ 跳转链 | ❌ 无 | 不可核验 | 内置 / 0 Key | 摘要省事，但无直链无日期，难以核验价格真伪 |
| **腾讯元宝 WSA** | **624 ms** | ✅ 5/5 | ✅ **5/5 精确到秒** | **2026-12-24 15:51** | 本地月计次（第 1 次） | 速度最快、中文时效极强；商业资讯混入较多需辨别 |
| **Exa (`lite`)** | **1,552 ms** | ✅ 5/5 | ✅ **5/5** | **2026-12-16** | **$0.004**（估算 `~$10.00`） | 5 条全是 2026 Q4 横评与归一化价格表，信噪比最高 |
| **Linkup (`standard`)** | 6,550 ms | ✅ 5/5 | ⚠️ 3/5 | **2026-12-22** | **$0.005**（实时 `$19.98`） | 最会挖各家**官方一手计费页**；实时余额精确到分 |
| **Tavily (`basic`)** | 3,902 ms | ⚠️ 含 1 条异常 | ❌ 0/5 | 不可核验 | 1 credit（`999/1000`） | 生态最熟适合兜底；本次缺日期且有 1 条异常 URL 前缀 |

---

## 四、各平台真实返回结果（点击展开查看）

<details>
<summary><strong>1. 默认内置 search_web（中文 &amp; 英文 — 使用前）</strong></summary>

- **中文查询（约 10,000 ms）**：
  - 返回 AI 归纳表格（Tavily、Exa、Perplexity Sonar、Firecrawl、Brave），附带 13 条 `vertexaisearch.cloud.google.com/grounding-api-redirect/...` 临时跳转链。
  - **局限**：无真实落地 URL、无发布时间、遗漏 **Linkup** 与国内 **腾讯元宝 / 博查**。
- **英文查询**：
  - 返回对比表格（Exa、Tavily、Firecrawl、Brave、Parallel、String、Serper/SerpApi），附带 7 条临时跳转链。
  - **局限**：同样无直链、无日期，无法直接作为可审计 RAG 信源。

</details>

<details open>
<summary><strong>2. 腾讯元宝搜索 WSA（624 ms · 5/5 直链+秒级时间 · 本地计次: 1次）</strong></summary>

1. [2026 AI Agent 搜索工具推荐：三款主流工具的能力边界与适配场景](https://news.qq.com/rain/a/20260719A091DJ00) — `2026/07/19 21:53`
2. [解决信息短板：8款AI Agent搜索Skill推荐及选型指南](https://finance.sina.com.cn/roll/2026-08-31/doc-iniqfeat8927618.shtml) — `2026/08/31 15:34`
3. [拿下 AA 榜单国内第一，元宝搜索如何用 AI 原生架构重塑搜索质价比](https://www.163.com/dy/article/LEU4T5HJ0511FQO9.html) — **`2026/12/24 15:51`**（采集前 28 分钟）
4. [“搜索又死了？”1亿MAU凭空蒸发，AI搜索战争悄然惨烈](https://news.qq.com/rain/a/20261123A0EWCE00) — `2026/11/23 21:11`
5. [Agent 专业级隐私搜索基建选型指南：AnySearch 深度解析](https://news.qq.com/rain/a/20260828A08GHR00?refer=cp_1009) — `2026/08/28 15:39`

</details>

<details open>
<summary><strong>3. Exa (lite)（1,552 ms · $0.004 · 5/5 直链+日期 · 估算余额: ~$10.00）</strong></summary>

1. [Best Web Search APIs for AI Agents in 2026](https://www.edenai.co/post/best-web-search-apis-for-ai-agents) — `2026-12-16`（归一化 1K 次成本对比）
2. [Best Web Search API for AI Agents 2026: 12 Compared](https://everyinfra.com/en/blog/best-web-search-api-for-ai-agents) — `2026-11-06`（含 `2026-12-14` 复核表）
3. [Best web search API for AI agents: 11 priced for developers](https://useobsession.com/blog/best-web-search-api-for-ai-agents) — `2026-11-11`
4. [Best Web Search APIs for AI Agents and RAG](https://www.datasumi.com/blog/best-web-search-apis-ai-agents-rag-2026) — `2026-10-31`（直接返回精简 Markdown 表）
5. [The best web search API for AI agents, priced and compared](https://crawlfolio.com/best-web-search-apis/) — `2026-09-26`（1K / 100K / 1M 成本测算）

</details>

<details>
<summary><strong>4. Linkup (standard)（6,550 ms · $0.005 · 5/5 直链 · 实时余额: $19.98）</strong></summary>

1. [Best Web Search APIs for AI Agents in 2026 (Compared)](https://www.apipick.com/blog/best-web-search-apis-for-ai-agents-2026) — `2026-05-29`
2. [Credits & Pricing - Tavily Docs（官方文档）](https://docs.tavily.com/documentation/api-credits)
3. [How much does Exa cost? Exa API pricing explained（官方博文）](https://exa.ai/blog/exa-api-pricing) — **`2026-12-22`**
4. [Brave Search API Pricing (2026)](https://replynodes.com/blog/brave-search-api-pricing-ai-agents/) — `2026-12-17`
5. [SerpApi API Pricing, Free Tier and Alternatives](https://agentgid.com/apis/serpapi/)

</details>

<details>
<summary><strong>5. Tavily (basic)（3,902 ms · 1 credit · 0/5 日期 · 实时余额: 999/1000 credits）</strong></summary>

1. [Best Web Search APIs for AI Agents in 2026](https://www.agenticsearch.cloud/posts/best-web-search-api-ai-agents)
2. Best Web Search APIs for AI Agents in 2026: Honest Comparison | Parallel — *（原始 URL 含异常前缀，已仅作文本展示）*
3. [Best Search APIs for AI Agents in 2026: 10 Compared](https://dupple.com/learn/best-search-apis-for-ai-agents)
4. [Best Web Search APIs for AI Agents in 2026](https://llmwebsearch.com/best/web-search-apis-for-ai-agents)
5. [Best Search APIs for AI Agents 2026: Cost per 1k](https://devshot.co/reviews/best-search-apis-for-ai-agents)

</details>

---

## 五、其余 6 个平台为何不在本次实测中？

**Parallel、Firecrawl、Perplexity Search API、Brave Search API、Serper、博查（Bocha）** 在本次采集环境中未配置 Key——这正是本项目的核心机制：**留空自动跳过不激活，不报错、不强迫绑卡**。按 [SETUP_SOP.md](SETUP_SOP.md) 填入任意 Key 后即可自动纳入路由。

---

## 六、公开基准参考（2026-11 `dev.to/cloro` 单次检索实测）

| 平台 | SimpleQA（短事实） | FreshQA（近期事件） | FRAMES（多跳推理） | 中位时延 |
| :--- | :---: | :---: | :---: | :---: |
| **Parallel** | **97.8%** | 82.1% | 65.7% | 2.99 s |
| **Perplexity Search API** | 97.5% | 84.1% | 62.9% | **0.34 s** |
| **Exa** | 97.3% | 82.7% | 63.8% | 0.74 s |
| **SerpApi / Google SERP（参考 Serper）** | 95.0% | **88.3%** | **78.2%** | 8.20 s |
| **Brave Search API** | 93.0% | 84.6% | 53.9% | 1.21 s |
| **Tavily** | 91.7% | 81.3% | 48.2% | 2.00 s |
| **Firecrawl** | 91.7% | 79.9% | 43.4% | 0.93 s |

*注：Linkup、腾讯元宝与博查未列入该英文榜单。*
