#!/usr/bin/env python3
"""Zero-leak interactive API key setup wizard for Precision-Search-Router.

Why this is safer than `setx KEY "xxx"` or editing `.env` in a chat:
- Uses `getpass.getpass()` so pasted API keys are NOT echoed on screen.
- Never puts API keys in CLI arguments or shell history.
- On Windows, writes directly to `HKCU\\Environment` via `winreg` and broadcasts
  `WM_SETTINGCHANGE` so new terminals pick up changes immediately.
- On macOS/Linux, writes to `~/.config/precision-search-router/.env` with mode 0600
  (outside the Git repository).
- Press Enter to leave any platform blank (= automatically disabled in router).
"""

import argparse
import ctypes
import os
import sys
import webbrowser
from typing import Dict

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL_SCRIPTS = os.path.join(REPO_ROOT, "skills", "precision-search-router", "scripts")
sys.path.insert(0, SKILL_SCRIPTS)

import multi_search as ms  # noqa: E402


def mask_key(val: str) -> str:
    if not val:
        return "(未配置)"
    if len(val) <= 10:
        return "***"
    return f"{val[:5]}...{val[-4:]}"


def broadcast_env_change() -> None:
    if sys.platform != "win32":
        return
    try:
        hwnd_broadcast = 0xFFFF
        wm_settingchange = 0x001A
        smto_abortifhung = 0x0002
        result = ctypes.c_ulong()
        ctypes.windll.user32.SendMessageTimeoutW(
            hwnd_broadcast, wm_settingchange, 0, "Environment", smto_abortifhung, 2000, ctypes.byref(result)
        )
    except Exception:
        pass


def save_key_windows(env_name: str, value: str) -> None:
    import winreg  # type: ignore

    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Environment", 0, winreg.KEY_SET_VALUE) as key:
        if value:
            winreg.SetValueEx(key, env_name, 0, winreg.REG_SZ, value)
        else:
            try:
                winreg.DeleteValue(key, env_name)
            except FileNotFoundError:
                pass
    broadcast_env_change()


def save_key_posix(env_name: str, value: str) -> None:
    cfg_dir = os.path.dirname(ms.POSIX_ENV_PATH)
    os.makedirs(cfg_dir, mode=0o700, exist_ok=True)
    current: Dict[str, str] = ms._read_posix_env()
    if value:
        current[env_name] = value
    else:
        current.pop(env_name, None)
    tmp_path = ms.POSIX_ENV_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        for k, v in sorted(current.items()):
            f.write(f"{k}={v}\n")
    os.chmod(tmp_path, 0o600)
    os.replace(tmp_path, ms.POSIX_ENV_PATH)


def save_key(env_name: str, value: str) -> None:
    if sys.platform == "win32":
        save_key_windows(env_name, value)
    else:
        save_key_posix(env_name, value)
    if value:
        os.environ[env_name] = value
    else:
        os.environ.pop(env_name, None)


def print_status() -> None:
    print("\n=== Precision-Search-Router 平台激活状态（已脱敏）===")
    for p in ms.PLATFORMS:
        cur = ms.get_key(p["env"]) or ""
        tier = "免费主力" if p["tier"] == "free" else "可选收费"
        state = "✓ 已激活" if cur else "○ 跳过/未配置"
        print(f"  [{tier}] {p['name']:22s} | {state:10s} | {mask_key(cur)}")
    print()


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Zero-leak interactive API key setup wizard")
    parser.add_argument("--status", action="store_true", help="Show masked configuration status and exit")
    parser.add_argument("--open", action="store_true", help="Auto-open signup/API-key page before prompting unconfigured keys")
    parser.add_argument("--only-free", action="store_true", help="Prompt only the 4 free-tier platforms")
    parser.add_argument("--only", default="", help="Comma-separated platform IDs (e.g. exa,parallel)")
    parser.add_argument("--test", action="store_true", help="Print live/tracked balance summary after saving")
    args = parser.parse_args()

    if args.status:
        print_status()
        print("余额摘要:", ms.balance_summary())
        return 0

    selected = ms.PLATFORMS
    if args.only:
        wanted = {x.strip().lower() for x in args.only.split(",") if x.strip()}
        selected = [p for p in ms.PLATFORMS if p["id"] in wanted]
    elif args.only_free:
        selected = [p for p in ms.PLATFORMS if p["tier"] == "free"]

    target_desc = "Windows 注册表 HKCU\\Environment" if sys.platform == "win32" else ms.POSIX_ENV_PATH + " (chmod 600)"
    print("=" * 64)
    print("  Precision-Search-Router 零泄密 API Key 配置向导")
    print("=" * 64)
    print(f"存储位置：{target_desc}")
    print("安全提示：粘贴时屏幕【不会回显任何字符】，直接右键/Ctrl+V 后按回车即可。")
    print("跳过说明：直接按回车 = 保持原状（未配置平台自动不激活）；输入 CLEAR 并回车 = 移除该 Key。\n")

    import getpass

    for idx, p in enumerate(selected, 1):
        cur = ms.get_key(p["env"]) or ""
        tier = "免费主力" if p["tier"] == "free" else "可选收费"
        print(f"[{idx}/{len(selected)}] {p['name']} ({tier}) — {p['free_hint']}")
        print(f"    官方申请入口: {p['signup_url']}")
        print(f"    当前状态    : {mask_key(cur)} ({p['env']})")
        if args.open and not cur:
            try:
                webbrowser.open(p["signup_url"])
                print("    -> 已在默认浏览器为你打开申请页面")
            except Exception:
                pass
        try:
            raw = getpass.getpass(f"    粘贴 {p['env']}（回车跳过，CLEAR 移除）: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n已取消，已保存的 Key 保持不变。")
            return 130
        if not raw:
            print("    -> 已跳过\n")
            continue
        if raw.upper() == "CLEAR":
            save_key(p["env"], "")
            print("    -> 已移除该平台 Key（路由中自动跳过）\n")
            continue
        save_key(p["env"], raw)
        print(f"    -> 已安全保存（脱敏校验: {mask_key(raw)}）\n")

    print_status()
    if args.test:
        print("正在核验已激活平台余额/状态...")
        print(ms.balance_summary())
    print("提示：重启你的 AI Agent 或新开终端窗口，即可让所有新配置自动生效。")
    print("小白分步图文引导见：docs/SETUP_SOP.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
