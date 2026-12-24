**中文** | [English](README.en.md)

# Precision-Search-Router

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Release](https://img.shields.io/github/v/release/MightyNight/Precision-Search-Router)
![Antigravity](https://img.shields.io/badge/Antigravity-First-4285F4.svg)
![Harness](https://img.shields.io/badge/Harness-Universal%20Agent%20Skills-success.svg)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)
![Python](https://img.shields.io/badge/python-3.8%2B-3776AB.svg)

**优先适配 Google Antigravity、同时兼容全类 Agent Harness** 的联网搜索统一路由器：平时默认走内置轻量搜索省 Token，仅在说出 **`精准搜索`** 时自动判定内容意图并分流至 **10 大主流搜索平台**（4 个免费月度主力 + 6 个可选收费平台），**零第三方依赖、零泄密隐藏粘贴配置、留空自动跳过、末尾零额外 Token 余额回显**。

> [!IMPORTANT]
> **平时默认不启用（零额外额度消耗、最省 Token）**。
> 当你对默认搜索结果**不满意**，或需要**进一步核验一手信源、精进报告/回答质量**时，直接发送 **`精准搜索`** 即可触发二轮多引擎精准检索，大幅提升结果质量与可信度。

---

## 💡 项目初衷

这个项目的灵感来自一次偶然的结合：在听了**刘润的直播**中提到多款海外 AI 搜索工具后，又读到了一篇介绍**腾讯元宝搜索**的公众号文章。于是萌生了一个念头——**把国内外最靠谱的搜索工具整合到一起**，让 AI Agent 检索时能拿到更权威、可溯源、高信噪比的一手信源，从而直接拉升最终的**产出质量**。

对于需要撰写**商业计划书（BP）、汇报报告、行业调研**，以及希望**扩充视野、系统学习世界知识**的同学来说，高质量的外部信源引用往往决定了结论的可信度与深度。在此基础上，项目顺手解决了三个工程痛点：
1. **常驻多个搜索 MCP 太费 Token**：每轮对话都要塞进大段工具 Schema，且单次抓取正文动辄几万字符。
2. **单一引擎总有短板**：查中文政策法规/红头文件腾讯元宝极准，但查英文论文和语义召回 Exa 更强，结构化与企业合规 Linkup 更稳，Google 多跳推理 Serper 更强，复杂网页抓取 Firecrawl 更合适。
3. **API Key 配置容易泄密且难维护**：小白经常把 Key 直接贴进对话、仓库 `.env` 或命令行参数，既危险又不知道每月免费额度还剩多少。

**本项目的解法**：用一个极轻的零依赖 Python CLI + 一条统一的 `精准搜索` 全局规则替代臃肿 MCP 矩阵——只配置你想用的平台（留空自动禁用），自带零泄密隐藏粘贴向导、小白直链 SOP 与零 Token 余额回显。

---

## ✨ 真实效果一眼对比（默认搜索 vs 四大已激活引擎）

直接点击查看 **[docs/COMPARISON.md](docs/COMPARISON.md)**（GitHub 原生排版 + Mermaid 耗时柱状图 + 可折叠真实结果），一目了然对比 **默认 `search_web` vs 腾讯元宝 WSA（624 ms）vs Exa（$0.004）vs Linkup（$0.005）vs Tavily（1 credit）** 的直链质量、发布时间与真实槽点。

---

## 🌐 支持的 10 大搜索平台（精简速览）

> 全部可选，**留空自动跳过不激活**；完整实测、评分与公开基准见 **[docs/COMPARISON.md](docs/COMPARISON.md)**，申请步骤与直链见 **[docs/SETUP_SOP.md](docs/SETUP_SOP.md)**。

### 免费主力（4 家，推荐新手先配）

| 平台 | 免费额度 | 强项 | 余额回显 |
| :--- | :--- | :--- | :--- |
| **[Linkup](https://app.linkup.so/sign-up)** | **$20/月**（需工作邮箱，免卡） | 结构化 JSON、企业合规、官方计费页 | 实时 API |
| **[Exa](https://dashboard.exa.ai/)** | **$10/月 + $10 新手**（免卡） | 学术论文、语义检索、省 Token 高亮 | 本地账本 |
| **[Tavily](https://app.tavily.com/)** | **1,000 credits/月**（免卡） | Agent 框架生态最熟、兜底稳定 | 实时 API |
| **[腾讯元宝 WSA](https://console.cloud.tencent.com/wsapi/index?tab=apikey)** | 活动期月免费（参考 ¥14–26/千次） | 中文政务/红头文件/公众号、624 ms 极快 | 本地计次 |

### 可选收费 / 补充（6 家，按需开通）

| 平台 | 参考价 / 试用 | 一句话定位 |
| :--- | :--- | :--- |
| **[Parallel](https://platform.parallel.ai/)** | **$1/千次**（$5/月需绑卡） | 高频英文 Agent 性价比首选 |
| **[Firecrawl](https://www.firecrawl.dev/app/api-keys)** | 1,000 credits/月免卡；$16+/月 | 搜 + 抓动态网页 / PDF 转 Markdown |
| **[Perplexity](https://www.perplexity.ai/settings/api)** | ~$5/千次（付费） | 超低时延（~0.34 s）实时事实检索 |
| **[Brave Search](https://api-dashboard.search.brave.com/)** | $5/千次（试用需绑卡） | 独立索引、隐私友好 |
| **[Serper](https://serper.dev/)** | ~$1/千次（送注册额度） | Google 原始 SERP，多跳最强 |
| **[博查 Bocha](https://open.bochaai.com/)** | 按控制台计费 | 国内中文 AI 搜索备选 + 摘要重排 |

### 推荐组合

- **零预算主力**：`Linkup + Exa + Tavily`（海外约 **7,500 次/月**）+ `腾讯元宝`（中文一手权威）
- **高频英文 / 多跳**：加 `Parallel`（$1/千次）或 `Serper`（Google 排名）
- **抓动态网页 / PDF**：**任意搜索找链接 + `Firecrawl` 抓正文**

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
