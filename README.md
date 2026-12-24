**中文** | [English](README.en.md)

# Precision-Search-Router

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Release](https://img.shields.io/github/v/release/MightyNight/Precision-Search-Router)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)
![Python](https://img.shields.io/badge/python-3.8%2B-3776AB.svg)

跨 Harness 通用的 **AI Agent 联网搜索统一路由器**：默认走内置轻量搜索省 Token，仅在说出 **`精准搜索`** 时自动判定内容意图并分流至 **10 大主流搜索平台**（4 个免费月度主力 + 6 个可选收费平台），**零第三方依赖、零泄密粘贴配置、留空自动跳过、末尾零额外 Token 余额回显**。

---

## 💡 项目初衷

用 AI Agent 联网检索时常碰到三个痛点：
1. **常驻多个搜索 MCP 太费 Token**：每轮对话都要塞进大段工具 Schema，且单次抓取正文动辄几万字符。
2. **单一引擎总有短板**：查中文政策法规/红头文件腾讯元宝极准，但查英文论文和语义召回 Exa 更强，结构化与企业合规 Linkup 更稳，复杂网页抓取 Firecrawl 更合适。
3. **API Key 配置容易泄密且难维护**：小白经常把 Key 直接贴进对话、仓库 `.env` 或命令行参数，既危险又不知道每月免费额度还剩多少。

**本项目的解法**：用一个极轻的零依赖 Python CLI + 一条统一的 `精准搜索` 全局规则替代臃肿 MCP 矩阵——只配置你想用的平台（留空自动禁用），并自带零泄密隐藏粘贴向导与零 Token 余额回显。

---

## ✨ 核心特性

- **单一开关 `精准搜索` + 自动分流**：平时默认使用 Agent 内置搜索（如 `search_web`）省额度；说出「精准搜索」后先判定语言与任务类型，再路由至 1 个（跨语言/交叉核验时 2–3 个）最匹配的**已激活**平台。
- **10 大搜索平台全可选（留空自动跳过）**：
  - **免费月度额度主力（4）**：[Linkup](https://app.linkup.so/sign-up)（$20/月工作邮箱）、[Exa](https://dashboard.exa.ai/)（$10/月免卡 + $10 新手）、[Tavily](https://app.tavily.com/)（1,000 credits/月免卡）、[腾讯云元宝搜索 WSA](https://console.cloud.tencent.com/wsapi/index?tab=apikey)（中文一手权威/政务/公众号）。
  - **可选收费 / 补充平台（6）**：[Parallel](https://platform.parallel.ai/)、[Firecrawl](https://www.firecrawl.dev/app/api-keys)（v2 search）、[Perplexity Search API](https://www.perplexity.ai/settings/api)、[Brave Search API](https://api-dashboard.search.brave.com/)、[Serper](https://serper.dev/)、[博查 Bocha](https://open.bochaai.com/)。
- **零泄密交互式配置向导 (`scripts/setup_keys.py`)**：
  - `getpass` 隐藏粘贴（屏幕不回显、不进终端历史、不进聊天记录）；
  - Windows 通过 `winreg` 直写 `HKCU\Environment`，macOS/Linux 写 `~/.config/precision-search-router/.env`（`chmod 600`，仓库外）；
  - 支持 `--open` 自动在浏览器打开各平台申请直链，附小白逐步图文级 SOP：[docs/SETUP_SOP.md](docs/SETUP_SOP.md)。
- **零额外 Token 余额 / 计次回显**：
  - Linkup（`GET /v1/credits/balance`）与 Tavily（`GET /usage`）实时查余额；
  - Exa 本地账本自动读取响应 `costDollars.total` 扣减（月初自动重置 $10 月度池）；
  - 腾讯元宝与其余平台本地月度计次；每次结果末尾仅多一段极短括号标注（约 10 Token）。
- **跨 Harness 一键安装**：自动识别 Antigravity、Claude Code、Cursor、Codex、DSH、通用 `~/.agents/skills` 等目录。

---

## 🚀 快速开始

### 1. 前置要求
- **Python 3.8+**（Windows 终端请用 `python`，勿用 Microsoft Store 占位符 `python3`）
- **Node.js 18+**（仅用于在线更新检测 `scripts/check-update.mjs`，搜索本身纯 Python 标准库零依赖）

### 2. 一键安装 Skill 与规则

```powershell
# Windows (PowerShell)
git clone https://github.com/MightyNight/Precision-Search-Router.git
cd Precision-Search-Router
powershell -NoProfile -ExecutionPolicy Bypass -File .\install.ps1
```

> Windows 也可直接双击 `install.bat` 安装；macOS / Linux 运行 `bash install.sh`。
> 若希望直接由 AI Agent 安装，可对任意支持 Agent Skills 的工具说：
> `帮我安装 https://github.com/MightyNight/Precision-Search-Router.git 并运行 --status 检查状态`

### 3. 零泄密粘贴配置 API Key（小白看 [SETUP_SOP.md](docs/SETUP_SOP.md)）

```powershell
# 推荐：仅引导配置 4 个免费主力，并自动在浏览器打开申请页面
python scripts/setup_keys.py --only-free --open

# 全量 10 个平台向导（不想配的直接回车跳过）
python scripts/setup_keys.py --open

# 只追加某个可选收费平台（如 Parallel / Serper / Firecrawl）
python scripts/setup_keys.py --only parallel,serper --open
```

### 4. 日常使用示例

```bash
# 查看已激活平台（脱敏）
python scripts/setup_keys.py --status

# 一键查看已激活平台余额/计次
python skills/precision-search-router/scripts/multi_search.py --balance

# 自动按中英文与已激活池路由
python skills/precision-search-router/scripts/multi_search.py --provider auto --query="Model Context Protocol specification"

# 指定引擎与省额度参数
python skills/precision-search-router/scripts/multi_search.py --provider exa --exa-type lite --query="attention sink LLM paper"
```

输出示例：
```text
## 查询词: Model Context Protocol specification | 引擎: linkup/standard（余额: $19.99） | 结果: 5条
1. [Specification - Model Context Protocol](https://modelcontextprotocol.io/specification/...)
    - 摘要: ...
```

---

## 🔄 检查与更新

内置 GitHub Release 24 小时缓存更新提醒（默认 `notify` 模式，离线静默降级，绝不覆盖本地修改）：

```bash
# 手动检查更新
node scripts/check-update.mjs --force --verbose

# 一键安全更新（仅在干净 Git 工作区执行 fast-forward 拉取）
node scripts/check-update.mjs --apply
```

如需关闭更新提醒，设置环境变量 `DISABLE_UPDATE_CHECK=1` 即可。

---

## 📁 目录结构

```text
Precision-Search-Router/
├── docs/
│   ├── SETUP_SOP.md                 # 中文小白逐步操作 SOP（10 平台直链与定价）
│   └── SETUP_SOP.en.md              # English Step-by-Step SOP
├── rules/
│   └── default-web-search.md        # 统一「精准搜索」路由与省 Token 全局规则模板
├── skills/
│   └── precision-search-router/
│       ├── SKILL.md                 # 跨 Harness Agent Skill 清单
│       └── scripts/multi_search.py  # 10 平台统一零依赖 CLI + 零 Token 余额回显
├── scripts/
│   ├── setup_keys.py                # 零泄密交互式 Key 配置向导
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
