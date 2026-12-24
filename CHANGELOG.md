# Changelog

## v1.0.3

- 在中英双语 `README.md` / `README.en.md` 顶部补充 `[!IMPORTANT]` 高亮说明：平时默认不启用省 Token，对默认结果不满意或需要精进时发送 `精准搜索` 触发二轮搜索提升。

## v1.0.2

- 补充中英双语 `README.md` / `README.en.md` 的项目背景与创作初衷（源自刘润直播海外搜索工具分享与腾讯元宝搜索公众号文章启发，聚焦商业计划、汇报报告与世界知识学习的信源质量提升）。

## v1.0.1

- 将 `docs/comparison.html` 替换为 GitHub 原生可直接渲染的 **[docs/COMPARISON.md](docs/COMPARISON.md)**（含 Mermaid 耗时柱状图、前后对比表、`<details>` 可折叠真实返回结果与公开基准表），点击链接不再进入源码视图。
- 精简中英双语 `README.md` / `README.en.md` 中的 10 大平台对比表（拆分为「免费主力 4 家 + 可选收费 6 家」精简列），显著提升 GitHub 与移动端阅读体验。

## v1.0.0

- 首次开源发布 `Precision-Search-Router`，**优先适配 Google Antigravity、同时兼容全类 Agent Harness**（Claude Code / Cursor / Codex / DSH / WorkBuddy / OpenClaw / 通用 `~/.agents/skills`）。
- 完整补全 **10 大搜索平台**的简介、优劣对比表、公开基准参考与组合建议用法（全部可选，留空自动排除出路由，不报错不阻塞）：
  - 免费月度额度主力：Linkup、Exa、Tavily、腾讯云元宝搜索（WSA）
  - 可选收费/补充平台：Parallel、Firecrawl（v2 search）、Perplexity Search API、Brave Search、Serper（Google SERP）、博查（Bocha）
- 新增零泄密交互式配置向导 `scripts/setup_keys.py`（`getpass` 隐藏粘贴、Windows 直写 `HKCU\Environment` / macOS & Linux 写 `~/.config/precision-search-router/.env` `0600`、可选 `--open` 自动打开官网注册页、支持 `--status` 与一键验活）。
- 内置零额外 LLM Token 余额/计次回显（Linkup & Tavily 实时 API、Exa 本地账本扣减、腾讯元宝与其余平台本地月度计次）。
- 提供面向小白的逐步操作 SOP（中英双语 `docs/SETUP_SOP.md` / `docs/SETUP_SOP.en.md`），附各平台官方直链、费用与绑卡/工作邮箱提示。
- 新增离线交互式效果对比页 `docs/comparison.html`（内置 `search_web` vs 腾讯元宝 / Exa / Linkup / Tavily 真实实测对比、耗时柱状图与中英筛选）。
- 提供跨 Harness 自动识别安装脚本（`install.ps1` / `install.sh` / `install.bat`）、全局触发规则模板（`rules/default-web-search.md`）、GitHub Actions 自动发版流水线与在线更新检测（`notify` 模式）。
