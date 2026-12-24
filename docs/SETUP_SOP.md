# 零基础分步配置 SOP（10 大搜索平台申请 + 零泄密配置）

> **只需要记住一句话**：所有平台都是**可选**的——不想用的直接按回车跳过，路由器会**自动排除**，不会报错！
> 建议新手先只配 **前 4 个免费主力**（无需绑卡，几分钟搞定）。

---

## 一、最安全的零泄密配置方法（强烈推荐）

不要把 API Key 粘贴到聊天对话框、`.env` 文件或带明文参数的 `setx KEY "xxx"` 命令里（会进入终端历史记录）。

在本项目根目录打开终端，运行一键交互向导：

```powershell
# 一键启动（Windows，推荐用 python；macOS/Linux 用 python3）
python scripts/setup_keys.py

# 只配前 4 个免费主力，并自动在浏览器打开尚未配置的官网页面
python scripts/setup_keys.py --only-free --open

# 只补充某个平台（例如 Parallel 或 Serper）
python scripts/setup_keys.py --only parallel,serper --open

# 查看已激活平台（自动脱敏）和当前余额
python scripts/setup_keys.py --status
```

**操作手感**：
1. 终端会逐个打印官方注册/获取 Key 的直链（加了 `--open` 会自动弹出浏览器）。
2. 复制 Key 后回到终端，**右键粘贴（或 `Ctrl+V`）后直接按回车**。
3. **屏幕不会显示任何字符**（隐藏输入，防录屏/防截图泄密），保存后仅显示脱敏前后缀（例如 `tvly-...RwLY`）。
4. Windows 会直接写入用户注册表 `HKCU\Environment` 并刷新系统通知；macOS / Linux 会写入 `~/.config/precision-search-router/.env`（权限 `0600`，位于仓库外）。
5. 不想配的平台直接按 **回车跳过**；想取消某个已配平台，输入 **`CLEAR`** 后回车。

---

## 二、免费主力（推荐新手优先开通）

### 1. Linkup（`LINKUP_API_KEY`）— 海外首选池
- **免费额度**：**$20/月**（非叠加，每月补足到 $20，约 4,000 次标准搜索），**无需绑卡**
- **前提注意**：需使用**符合条件的工作/企业邮箱（Professional email）**注册；普通个人邮箱可能不享受每月 $20 自动补足
- **余额回显**：支持**官方实时接口**（精确到分）
- **逐步操作**：
  1. 打开 [https://app.linkup.so/sign-up](https://app.linkup.so/sign-up)
  2. 用工作邮箱注册（或关联对应的 Google / Microsoft / GitHub 账号）并完成邮箱验证
  3. 登录后进入 **Home / API Keys** 页面，创建并复制 API Key
  4. 回到终端粘贴到 `LINKUP_API_KEY` 提示处（回车保存）

### 2. Exa（`EXA_API_KEY`）— 学术论文 / 语义检索最强
- **免费额度**：**$10/月**（每月 1 号刷新，约 2,500 次 Lite 搜索）+ **$10 新手一次性奖励**，**无需绑卡**
- **余额回显**：无普通 Key 查余额接口，本工具用**本地账本**读取每次响应里的 `costDollars.total` 自动扣减估算
- **逐步操作**：
  1. 打开 [https://dashboard.exa.ai/](https://dashboard.exa.ai/)
  2. 点击 Google 或邮箱免费登录注册
  3. 在左侧 **API Keys** 页面点击 Create API Key 并复制
  4. 回到终端粘贴到 `EXA_API_KEY` 提示处（回车保存）

### 3. Tavily（`TAVILY_API_KEY`）— Agent 生态最熟 / 稳定兜底
- **免费额度**：**1,000 credits/月**（每月 1 号重置，基础搜索 1 credit/次），**无需绑卡**
- **余额回显**：支持**官方实时接口**（`GET /usage`，统计偶有轻微延迟）
- **逐步操作**：
  1. 打开 [https://app.tavily.com/](https://app.tavily.com/)
  2. 用 Google / GitHub / Microsoft / LinkedIn 或邮箱登录
  3. 进入 **Home / API Keys**，创建/复制 `tvly-` 开头的 Key
  4. 回到终端粘贴到 `TAVILY_API_KEY` 提示处（回车保存）

### 4. 腾讯云元宝搜索 WSA（`TENCENTCLOUD_WSA_APIKEY`）— 中文一手权威首选
- **额度与费用**：活动期新用户有月免费额度（以控制台活动专区为准）；按量参考价极速 ¥14 / 标准 ¥20 / 旗舰 ¥26 每千次，失败不计费
- **余额回显**：Bearer API Key 无公开余额 API，本工具提供**本地月度计次**
- **逐步操作**：
  1. 打开 [https://console.cloud.tencent.com/wsapi/index?tab=apikey](https://console.cloud.tencent.com/wsapi/index?tab=apikey)
  2. 登录腾讯云账号并开通元宝搜索服务（免费额度规则可查看 [活动专区](https://console.cloud.tencent.com/wsapi/activity)）
  3. 在 **服务 API Key** 页签点击新建并复制 `sk-` 开头的 Key（明文仅展示一次）
  4. 回到终端粘贴到 `TENCENTCLOUD_WSA_APIKEY` 提示处（回车保存）

---

## 三、可选收费 / 补充平台（按需选配，留空自动不激活）

| 平台 | 环境变量 | 参考价格 / 试用 | 核心强项 | 官方申请入口（一步直达） |
| :--- | :--- | :--- | :--- | :--- |
| **Parallel** | `PARALLEL_API_KEY` | Turbo/Fast **$1/千次**（$5/月免费需绑卡） | 性价比极高、短事实与多跳基准前列 | [platform.parallel.ai](https://platform.parallel.ai/) |
| **Firecrawl** | `FIRECRAWL_API_KEY` | 免费 **1,000 credits/月免卡**；付费 $16+/月 | 搜索 + 复杂网页/PDF 转干净 Markdown | [firecrawl.dev/app/api-keys](https://www.firecrawl.dev/app/api-keys) |
| **Perplexity Search API** | `PERPLEXITY_API_KEY` | 付费（约 **$5/千次**） | 超低时延（~0.34s）事实检索 | [perplexity.ai/settings/api](https://www.perplexity.ai/settings/api) |
| **Brave Search API** | `BRAVE_SEARCH_API_KEY` | **$5/千次**（试用需绑卡） | 独立索引、隐私友好 | [api-dashboard.search.brave.com](https://api-dashboard.search.brave.com/) |
| **Serper** | `SERPER_API_KEY` | 约 **$1/千次**（送一次性注册额度） | Google 原始 SERP JSON，多跳最强 | [serper.dev](https://serper.dev/) |
| **博查搜索（Bocha）** | `BOCHA_API_KEY` | 按控制台套餐/按量计费 | 国内中文 AI 搜索 + 摘要/重排 | [open.bochaai.com](https://open.bochaai.com/) |

> **统一领取流程**：点击直链登录 → 控制台找到 **API Keys** → 点击 Create/新建并复制 Key → 运行 `python scripts/setup_keys.py --only <平台ID>`（例如 `parallel`、`firecrawl`、`serper`）隐藏粘贴保存。

---

## 四、配置完成后的自检命令

```bash
# 查看各平台激活状态（脱敏）
python scripts/setup_keys.py --status

# 查看已激活平台余额/计次
python skills/precision-search-router/scripts/multi_search.py --balance

# 实测自动路由（自动挑已激活且语言最匹配的引擎）
python skills/precision-search-router/scripts/multi_search.py --provider auto --query="Model Context Protocol specification"
```

---

## 五、常见问题排查（FAQ）

1. **Windows 敲 `python3` 弹出 Microsoft Store 或退出码 `9009`？**
   - 改用 `python`（例如 `python scripts/setup_keys.py`），或在 Windows「设置 → 应用 → 高级应用设置 → 应用执行别名」里关闭 `python3.exe`。
2. **刚配完 Key，新开的 IDE/Agent 还没读到？**
   - `setup_keys.py` 已写入 `HKCU\Environment` 并广播刷新；请**完全重启 Agent 客户端或新开终端窗口**。CLI 本身也内置了直接读注册表兜底。
3. **不想继续用某个平台，怎么停用？**
   - 再跑一次 `python scripts/setup_keys.py --only <平台ID>`，在提示时输入 **`CLEAR`** 后回车，该平台立即移出路由。
4. **Exa 或腾讯元宝的本地余额/计次和控制台对不上？**
   - 本地账本位于 Skill 目录下的 `.quota_cache.json`（已被 `.gitignore` 忽略，不含任何 Key），直接修改对应数字即可重新对齐。
