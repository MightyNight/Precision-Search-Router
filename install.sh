#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_NAME="precision-search-router"
TARGET="auto"
TARGET_DIR=""
NO_RULE="false"
WITH_RULE="false"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --target) TARGET="$2"; shift 2 ;;
    --dir) TARGET_DIR="$2"; shift 2 ;;
    --with-rule) WITH_RULE="true"; shift ;;
    --no-rule) NO_RULE="true"; shift ;;
    *) echo "Unknown arg: $1" >&2; exit 1 ;;
  esac
done

resolve_skill_root() {
  case "$1" in
    antigravity) echo "$HOME/.gemini/config/skills" ;;
    claude) echo "$HOME/.claude/skills" ;;
    cursor) echo "$HOME/.cursor/skills" ;;
    codex) echo "$HOME/.codex/skills" ;;
    dsh) echo "$HOME/.dsh/skills" ;;
    agents) echo "$HOME/.agents/skills" ;;
    auto)
      for cand in \
        "$HOME/.gemini/config/skills" \
        "$HOME/.claude/skills" \
        "$HOME/.cursor/skills" \
        "$HOME/.codex/skills" \
        "$HOME/.dsh/skills" \
        "$HOME/.agents/skills"; do
        if [[ -d "$cand" ]]; then
          echo "$cand"
          return
        fi
      done
      echo "$HOME/.gemini/config/skills"
      ;;
    *) echo "Unsupported --target: $1" >&2; exit 1 ;;
  esac
}

SKILL_ROOT="$(resolve_skill_root "$TARGET")"
if [[ -z "$TARGET_DIR" ]]; then
  TARGET_DIR="$SKILL_ROOT/$SKILL_NAME"
fi

mkdir -p "$TARGET_DIR"
rm -rf "$TARGET_DIR/scripts" "$TARGET_DIR/SKILL.md"
cp -R "$REPO_DIR/skills/$SKILL_NAME/." "$TARGET_DIR/"
chmod +x "$TARGET_DIR/scripts/multi_search.py" 2>/dev/null || true
echo "[OK] Skill installed to: $TARGET_DIR"

# Antigravity-first: auto-install global rule when targeting Antigravity unless --no-rule
if [[ "$NO_RULE" != "true" && ( "$WITH_RULE" == "true" || "$SKILL_ROOT" == *".gemini/config/skills"* ) ]]; then
  RULE_DIR="$HOME/.gemini/config/rules"
  mkdir -p "$RULE_DIR"
  cp "$REPO_DIR/rules/default-web-search.md" "$RULE_DIR/default-web-search.md"
  echo "[OK] Antigravity routing rule installed to: $RULE_DIR/default-web-search.md"
fi

echo ""
echo "Next steps:"
echo "  1) Zero-leak key setup (recommended): python3 \"$REPO_DIR/scripts/setup_keys.py\" --only-free --open"
echo "  2) Check status & balances         : python3 \"$REPO_DIR/scripts/setup_keys.py\" --status"
echo "  3) Beginner SOP                    : $REPO_DIR/docs/SETUP_SOP.md"
