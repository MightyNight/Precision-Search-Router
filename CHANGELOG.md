# Changelog

## v1.0.0

- 首次开源发布 `Precision-Search-Router`，为 AI Agent 提供「默认内置搜索省 Token + 单一触发词 `精准搜索` 内容判定自动分流」统一解决方案。
- 支持 **10 大主流搜索平台**（全部可选，留空自动排除出路由，不报错不阻塞）：
  - 免费月度额度主力：Linkup、Exa、Tavily、腾讯云元宝搜索（WSA）
  - 可选收费/补充平台：Parallel、Firecrawl（v2 search）、Perplexity Search API、Brave Search、Serper（Google SERP）、博查（Bocha）
- 新增零泄密交互式配置向导 `scripts/setup_keys.py`（`getpass` 隐藏粘贴、Windows 直写 `HKCU\Environment` / macOS & Linux 写 `~/.config/precision-search-router/.env` `0600`、可选 `--open` 自动打开官网注册页、支持 `--status` 与一键验活）。
- 内置零额外 LLM Token 余额/计次回显（Linkup & Tavily 实时 API、Exa 本地账本扣减、腾讯元宝与其余平台本地月度计次）。
- 提供面向小白的逐步操作 SOP（中英双语 `docs/SETUP_SOP.md` / `docs/SETUP_SOP.en.md`），附各平台官方直链、费用与绑卡/工作邮箱提示。
- 提供跨 Harness 自动识别安装脚本（`install.ps1` / `install.sh` / `install.bat`）、全局触发规则模板（`rules/default-web-search.md`）、GitHub Actions 自动发版流水线与在线更新检测（`notify` 模式）。
