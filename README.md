**中文** | [English](README.en.md)

# Precision-Search-Router

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Release](https://img.shields.io/github/v/release/MightyNight/Precision-Search-Router)
![Antigravity](https://img.shields.io/badge/Antigravity-First-4285F4.svg)
![Harness](https://img.shields.io/badge/Harness-Universal%20Agent%20Skills-success.svg)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)
![Python](https://img.shields.io/badge/python-3.8%2B-3776AB.svg)

**优先适配 Google Antigravity、同时兼容全类 Agent Harness** 的联网搜索统一路由器：平时默认走内置轻量搜索省 Token，仅在说出 **`精准搜索`** 时自动判定内容意图并分流至 **10 大主流搜索平台**（4 个免费月度主力 + 6 个可选收费平台），**零第三方依赖、零泄密隐藏粘贴配置、留空自动跳过、末尾零额外 Token 余额回显**。

---

## 💡 项目初衷

用 AI Agent 联网检索时常碰到三个痛点：
1. **常驻多个搜索 MCP 太费 Token**：每轮对话都要塞进大段工具 Schema，且单次抓取正文动辄几万字符。
2. **单一引擎总有短板**：查中文政策法规/红头文件腾讯元宝极准，但查英文论文和语义召回 Exa 更强，结构化与企业合规 Linkup 更稳，Google 多跳推理 Serper 更强，复杂网页抓取 Firecrawl 更合适。
3. **API Key 配置容易泄密且难维护**：小白经常把 Key 直接贴进对话、仓库 `.env` 或命令行参数，既危险又不知道每月免费额度还剩多少。

**本项目的解法**：用一个极轻的零依赖 Python CLI + 一条统一的 `精准搜索` 全局规则替代臃肿 MCP 矩阵——只配置你想用的平台（留空自动禁用），自带零泄密隐藏粘贴向导、小白直链 SOP 与零 Token 余额回显。

---

## ✨ 真实效果一眼对比（默认搜索 vs 四大已激活引擎）

打开仓库自带的离线交互式对比页 **[docs/comparison.html](docs/comparison.html)**（零外部依赖，直接用浏览器打开即可切换深浅色与中英筛选），内含针对「2026 年最好的 AI Agent 搜索 API 平台对比」在 **默认 `search_web` vs 腾讯元宝 WSA vs Exa (`lite`) vs Linkup (`standard`) vs Tavily (`basic`)** 的真实返回结果、实测耗时（`624 ms` ~ `10,000 ms`）、直链质量与真实槽点。

---

## 🌐 10 大搜索平台简介与横向对比

> 价格参考自 2026 年底各平台公开定价（汇率按约 `1:7.2` 估算人民币，最终请以各平台控制台为准）。**所有平台均可留空跳过，仅配置 1 个即可正常使用。**

| 平台 | 定位与简介 | 核心优势 | 主要短板 | 免费额度 / 参考单价 | 申请门槛 | 余额回显方式 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Linkup** | 面向 AI 的结构化搜索 API，主打企业合规与可审计来源 | 全档位 ISO 27001 + SOC 2 Type II；失败不计费；支持 Zod/Pydantic 结构化 JSON | `deep` 模式较贵（$50–55/千次）；中文生态一般 | **补足回 $20/月**（约 4,000 次标准搜索）；付费 $5–$6/千次 | 免绑卡，**需工作/企业邮箱** | **官方实时 API**（精确到分） |
| **Exa** | 神经/语义检索与研究论文索引引擎（Exa 3.0） | 论文/语义找同类网页极强；返回省 Token 的 `highlights`；延迟低 | 中文政务/红头文件覆盖弱于腾讯；ZDR 仅高档位 | **$10/月**（约 2,500 次 Lite）+ **$10 新手奖励**；付费 `lite` $4 / `auto` $7 / `deep` $12 | 免绑卡 | **本地账本**（读响应 `costDollars` 自动扣） |
| **Tavily** | 老牌 Agent 原生搜索，框架集成最成熟 | LangChain / LlamaIndex 开箱即用；搜/抓/爬一站式；失败抓取不计费 | 单价与多跳基准分相对中游；部分研究任务动态扣费 | **1,000 credits/月**（1 号重置）；PAYG $8 / 月付低至 $5/千次 | 免绑卡 | **官方实时 API**（`GET /usage`） |
| **腾讯元宝搜索 (WSA)** | 腾讯千亿级中文索引，叠加政务/公众号/权威信源 | 中文一手红头文件、发文字号、精确时间与直链极准；失败不计费 | 默认全文偏长费 Token（本工具已默认 `open_summary` + 去 `big5.`）；海外较弱 | 活动期有月免费额度（以控制台为准）；参考价极速 ¥14 / 标准 ¥20 / 旗舰 ¥26 每千次 | 腾讯云实名账号 | 本地月度计次 |
| **Parallel** *(可选)* | 自建网络级索引的 AI 原生搜索基础设施 | **性价比黑马**：Turbo/Fast 仅 $1/千次；短事实与多跳基准表现突出 | 高阶重型 Task 接口计费跨度极大；中文政企生态弱 | Turbo/Fast **$1/千次**（~$5/月免费需绑卡） | 免费额度需绑卡 | 本地月度计次 |
| **Firecrawl** *(可选)* | 网页渲染/整站爬虫为主、搜索为辅（`/v2/search`） | 动态反爬渲染、PDF 与干净 Markdown 清洗能力最强 | 纯搜索精准度与多跳能力不如专精搜索引擎 | **1,000 credits/月免卡**（2 credits/10 条搜索）；Hobby $16+/月 | 免绑卡 | 本地月度计次 |
| **Perplexity Search API** *(可选)* | 专供程序调用的原始排序检索接口（非对话合成） | **基准速度最快（~0.34s）**，短事实准确率第一梯队 | 无永久免费档；按付费计费 | 约 **$5/千次** | 需充值/绑卡 | 本地月度计次 |
| **Brave Search API** *(可选)* | 独立索引、不依赖 Google/Bing 的隐私友好搜索 | 独立索引抗单一源波动；计费透明无隐藏 token 费 | 免费试用通常需绑卡；多跳表现一般 | **$5/千次** | 试用需绑卡 | 本地月度计次 |
| **Serper** *(可选)* | 低价 Google SERP JSON 代理 API | **多跳推理与地缘/实时搜索最强**，返回 Google 原始排名 | 无按月免费循环（一次性注册额度）；仅元摘要无全文 | 约 **$1/千次**（送一次性注册额度） | 邮箱注册 | 本地月度计次 |
| **博查搜索 (Bocha)** *(可选)* | 国内中文 AI 搜索 + 独立 Semantic Reranker | 适合国内结构化信息卡、AI 摘要与语义重排 | 公开页未统一公示单价，以控制台为准 | 按控制台按量/套餐 | 国内账号实名 | 本地月度计次 |

### 独立公开基准参考（2026 年 11 月 `dev.to/cloro` 单次检索实测）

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

---

## 🎯 建议用法与组合方案

- **零预算个人主力（强烈推荐先配这 4 个）**：
  - 海外：`Linkup`（$20/月工作邮箱）+ `Exa`（$10/月免卡）+ `Tavily`（1,000 credits/月免卡）→ **合计约 7,500 次/月纯免费搜索**；
  - 国内：`腾讯元宝搜索 (WSA)`（中文政策法规/公众号/权威直链）→ 日常依然默认走内置 `search_web` 省 Token，只有说 **`精准搜索`** 才触发。
- **高频英文 Agent 生产环境**：主力切换 **`Parallel`**（$1/千次），语义/论文召回保留 **`Exa Lite`**（$4/千次）。
- **深度多跳 / 核对 Google 原始结果**：补充 **`Serper`**（~$1/千次）。
- **超低时延交互问答（边聊边搜）**：补充 **`Perplexity Search API`**（~0.34s）。
- **要抓复杂动态网页 / PDF / 整站文档**：组合 **`任意搜索引擎找 URL` + `Firecrawl 抓干净 Markdown`**，比单用任何一家都省钱且质量更高。
- **国内多引擎备份 / 语义重排**：在腾讯元宝之外补充 **`博查 (Bocha)`**。

---

## 🧩 Antigravity 优先 + 全类 Harness 兼容

本项目**优先深度适配 Google Antigravity**（安装脚本默认自动识别 Antigravity，同步安装 Skill 与 `always_on` 全局规则 `~/.gemini/config/rules/default-web-search.md`），同时遵循 **Agent Skills 开放标准（`SKILL.md`）**，兼容主流 AI Agent Harness：

| Harness | 默认 Skill 目录 | 规则/触发配置方式 | 安装参数示例 |
| :--- | :--- | :--- | :--- |
| **Google Antigravity（首选）** | `~/.gemini/config/skills/` | 自动写入 `~/.gemini/config/rules/default-web-search.md` | `.\install.ps1`（默认启用 `-Target antigravity` 并安装规则） |
| **Claude Code** | `~/.claude/skills/` | 可将 `rules/default-web-search.md` 合并进 `CLAUDE.md` | `.\install.ps1 -Target claude` / `bash install.sh --target claude` |
| **Cursor** | `~/.cursor/skills/` | 可导入 `.cursor/rules/` | `.\install.ps1 -Target cursor` / `bash install.sh --target cursor` |
| **OpenAI Codex** | `~/.codex/skills/` | 可将规则合并进 `AGENTS.md` | `.\install.ps1 -Target codex` / `bash install.sh --target codex` |
| **DeepSeek Harness (DSH)** | `~/.dsh/skills/` | 自动发现单层子目录 `SKILL.md` | `.\install.ps1 -Target dsh` / `bash install.sh --target dsh` |
| **WorkBuddy / OpenClaw / 其他** | `~/.agents/skills/`（通用） | 遵循 Agent Skills 标准 | `.\install.ps1 -Target agents` / `--dir <自定义路径>` |

---

## 🚀 快速开始

### 1. 前置要求
- **Python 3.8+**（Windows 终端请用 `python`，勿用 Microsoft Store 占位符 `python3`）
- **Node.js 18+**（仅用于在线更新检测 `scripts/check-update.mjs`，搜索与向导本身纯 Python 标准库零依赖）

### 2. 一键安装

```powershell
# Windows (PowerShell) — 优先自动安装到 Antigravity（含 Skill + 全局触发规则）
git clone https://github.com/MightyNight/Precision-Search-Router.git
cd Precision-Search-Router
powershell -NoProfile -ExecutionPolicy Bypass -File .\install.ps1

# 仅安装 Skill、不写入全局规则：
powershell -NoProfile -ExecutionPolicy Bypass -File .\install.ps1 -NoRule

# 指定其他 Harness（claude / cursor / codex / dsh / agents）：
powershell -NoProfile -ExecutionPolicy Bypass -File .\install.ps1 -Target claude
```

> Windows 也可直接双击 `install.bat` 安装；macOS / Linux 运行 `bash install.sh`（支持 `--target` 与 `--no-rule`）。
> 你也可以直接对 AI Agent 说：`帮我安装 https://github.com/MightyNight/Precision-Search-Router.git 并运行 --status 检查状态`。

### 3. 零泄密隐藏粘贴配置 API Key（小白直达 SOP：[docs/SETUP_SOP.md](docs/SETUP_SOP.md)）

```powershell
# 推荐新手：只配置 4 个免费主力，并自动在浏览器打开尚未配置的官网页面
python scripts/setup_keys.py --only-free --open

# 全量 10 个平台向导（不想配的直接按回车跳过）
python scripts/setup_keys.py --open

# 后续按需补充某个可选收费平台
python scripts/setup_keys.py --only parallel,serper --open
```

- 粘贴时**屏幕不回显任何字符**（`getpass`），不进命令历史、不进聊天记录。
- Windows 通过 `winreg` 直写 `HKCU\Environment`；macOS/Linux 写 `~/.config/precision-search-router/.env`（`chmod 600`，位于仓库外）。

### 4. 使用与自检

```bash
# 查看已激活平台（自动脱敏）
python scripts/setup_keys.py --status

# 查看已激活平台实时余额 / 本地月度计次
python skills/precision-search-router/scripts/multi_search.py --balance

# 自动按中英文与已激活平台池路由（未配置平台自动跳过）
python skills/precision-search-router/scripts/multi_search.py --provider auto --query="Model Context Protocol specification"

# 强制指定引擎与省额度档位
python skills/precision-search-router/scripts/multi_search.py --provider exa --exa-type lite --query="attention sink LLM paper"
```

在 Antigravity 中日常搜索无需额外指令（默认内置 `search_web` 省 Token）；需要高精度/一手直链时只需说：
- `精准搜索 2026年 家电以旧换新 补贴政策` → 自动分流至腾讯元宝
- `精准搜索 Model Context Protocol 2026 spec` → 自动分流至 Linkup / Exa / Tavily
- `精准搜索（用 Exa）tool use benchmark paper` → 显式指定引擎

回复末尾自动附带极简路由与余额标注：
`搜索路由：linkup/standard（余额: $19.99）`

---

## 🔄 检查与更新

内置 GitHub Release 24 小时缓存更新提醒（默认 `notify` 模式，离线静默降级，绝不覆盖本地修改）：

```bash
node scripts/check-update.mjs --force --verbose
node scripts/check-update.mjs --apply
```

设置环境变量 `DISABLE_UPDATE_CHECK=1` 可随时关闭提醒。

---

## 📁 目录结构

```text
Precision-Search-Router/
├── docs/
│   ├── SETUP_SOP.md                 # 中文小白逐步操作 SOP（10 平台直链与定价）
│   └── SETUP_SOP.en.md              # English Step-by-Step SOP
├── rules/
│   └── default-web-search.md        # Antigravity 全局「精准搜索」路由规则模板
├── skills/
│   └── precision-search-router/
│       ├── SKILL.md                 # 跨 Harness Agent Skill 清单
│       └── scripts/multi_search.py  # 10 平台统一零依赖 CLI + 零 Token 余额回显
├── scripts/
│   ├── setup_keys.py                # 零泄密隐藏粘贴 Key 配置向导
│   ├── check-update.mjs             # 在线更新检测脚本
│   └── pack-release.mjs             # Release 打包与 SHA256 生成
├── .env.example                     # 全部留空的环境变量说明模板
├── install.ps1 / install.sh / install.bat
├── CHANGELOG.md
├── SECURITY.md
└── LICENSE                          # MIT
```

---

## 开源协议

基于 [MIT License](LICENSE) 开源。各搜索平台 API 服务归各自官方所有，使用者需自行申请 Key 并遵守对应平台服务条款。
