# Security Policy

## Reporting a Vulnerability

If you discover a security vulnerability in this project, please **do not** open a public issue.

Instead, please report it privately via [GitHub Security Advisories](https://github.com/MightyNight/Precision-Search-Router/security/advisories/new) or contact the maintainer directly.

Please include:
- A clear description of the vulnerability and potential impact
- Steps to reproduce or a minimal proof of concept
- Any suggested remediation, if available

## API Key Handling

- This project never commits, logs, or passes API keys via CLI arguments.
- On Windows, `scripts/setup_keys.py` stores keys directly in `HKCU\Environment` via `winreg` using hidden input (`getpass`).
- On macOS / Linux, keys are stored in `~/.config/precision-search-router/.env` with `chmod 600` permissions (outside the repository).
- Local quota tracking (`.quota_cache.json`) stores only numeric balances/counters and `YYYY-MM` dates — never API keys or search queries.
