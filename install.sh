#!/usr/bin/env bash
# visual-prompt-engine installer and updater for macOS and Linux
#
#   curl -fsSL https://raw.githubusercontent.com/Masethung-Creative/Visual-Prompt-Engine/main/install.sh | bash
#   curl -fsSL .../install.sh | bash -s -- --agent all
#   ./install.sh --agent antigravity --update
#   ./install.sh --agent codex --project
#   ./install.sh --uninstall
#
# Options
#   --agent <list>   antigravity | claude | codex | copilot | all   (default: claude)
#   --project        install into the current project folder instead of your home folder
#   --update         check version and update only if newer (preserves any custom/ folder)
#   --uninstall      remove the skill
#   -h, --help       show this help

set -euo pipefail

REPO="${VPE_REPO:-Masethung-Creative/Visual-Prompt-Engine}"
BRANCH="${VPE_BRANCH:-main}"
SKILL="visual-prompt-engine"
SUBPATH="plugins/${SKILL}/skills/${SKILL}"

AGENTS="claude"
SCOPE="user"
ACTION="install"
UPDATE_MODE="false"

info() { printf '\033[1;34m==>\033[0m %s\n' "$*"; }
ok()   { printf '\033[1;32m ✓\033[0m %s\n' "$*"; }
fail() { printf '\033[1;31m ✗\033[0m %s\n' "$*" >&2; exit 1; }

usage() { sed -n '2,16p' "$0" 2>/dev/null | sed 's/^# \{0,1\}//'; exit 0; }

while [ $# -gt 0 ]; do
  case "$1" in
    --agent)     [ $# -ge 2 ] || fail "--agent needs a value"; AGENTS="$2"; shift 2 ;;
    --agent=*)   AGENTS="${1#*=}"; shift ;;
    --project)   SCOPE="project"; shift ;;
    --update)    UPDATE_MODE="true"; shift ;;
    --uninstall) ACTION="uninstall"; shift ;;
    -h|--help)   usage ;;
    *)           fail "Unknown option: $1 (use --help)" ;;
  esac
done

[ "$AGENTS" = "all" ] && AGENTS="antigravity,claude,codex,copilot"

skills_dir() {
  local agent="$1"
  if [ "$SCOPE" = "project" ]; then
    case "$agent" in
      antigravity) echo "$PWD/.agents/skills" ;;
      claude)      echo "$PWD/.claude/skills" ;;
      codex)       echo "$PWD/.agents/skills" ;;
      copilot)     echo "$PWD/.github/skills" ;;
      *)           return 1 ;;
    esac
  else
    case "$agent" in
      antigravity) echo "$HOME/.gemini/config/skills" ;;
      claude)      echo "$HOME/.claude/skills" ;;
      codex)       echo "$HOME/.agents/skills" ;;
      copilot)     echo "$HOME/.copilot/skills" ;;
      *)           return 1 ;;
    esac
  fi
}

read_version() {
  local vf="$1/version.json"
  if [ -f "$vf" ]; then
    sed -n 's/.*"version"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p' "$vf" | head -n1
  fi
}

# Locate the skill source: the local clone if run from one, otherwise download.
SRC=""
TMP=""
cleanup() { if [ -n "$TMP" ]; then rm -rf "$TMP"; fi; }
trap cleanup EXIT

get_source() {
  local here
  here="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" 2>/dev/null && pwd || true)"
  if [ -n "$here" ] && [ -f "$here/$SUBPATH/SKILL.md" ]; then
    SRC="$here/$SUBPATH"
    return
  fi
  command -v curl >/dev/null 2>&1 || fail "curl is required"
  command -v tar  >/dev/null 2>&1 || fail "tar is required"
  TMP="$(mktemp -d)"
  info "Downloading ${REPO}@${BRANCH}"
  curl -fsSL "https://codeload.github.com/${REPO}/tar.gz/refs/heads/${BRANCH}" | tar -xz -C "$TMP" \
    || fail "Download failed — check the repository name and your internet connection"
  SRC="$(find "$TMP" -maxdepth 1 -mindepth 1 -type d | head -n1)/$SUBPATH"
  [ -f "$SRC/SKILL.md" ] || fail "SKILL.md not found in downloaded archive"
}

SRC_VERSION=""
if [ "$ACTION" = "install" ]; then
  get_source
  SRC_VERSION="$(read_version "$SRC")"
fi

IFS=',' read -r -a LIST <<< "$AGENTS"
for agent in "${LIST[@]}"; do
  agent="$(echo "$agent" | tr '[:upper:]' '[:lower:]' | tr -d ' ')"
  dir="$(skills_dir "$agent")" || fail "Unknown agent '$agent' (use antigravity, claude, codex, copilot or all)"
  target="$dir/$SKILL"
  if [ "$ACTION" = "uninstall" ]; then
    if [ -d "$target" ]; then rm -rf "$target"; ok "Removed from $agent: $target"
    else info "Not installed for $agent ($target)"; fi
  else
    existing_version="$(read_version "$target")"
    if [ "$UPDATE_MODE" = "true" ] && [ -n "$existing_version" ] && [ -n "$SRC_VERSION" ] && [ "$existing_version" = "$SRC_VERSION" ]; then
      ok "Already up to date for $agent (v$existing_version): $target"
      continue
    fi

    custom_backup=""
    if [ -d "$target/custom" ]; then
      custom_backup="$(mktemp -d)"
      cp -R "$target/custom" "$custom_backup/custom"
    fi

    mkdir -p "$dir"
    rm -rf "$target"
    cp -R "$SRC" "$target"

    if [ -n "$custom_backup" ] && [ -d "$custom_backup/custom" ]; then
      mkdir -p "$target/custom"
      cp -R "$custom_backup/custom/." "$target/custom/"
      rm -rf "$custom_backup"
      info "Preserved user custom/ library for $agent"
    fi

    if [ "$UPDATE_MODE" = "true" ] && [ -n "$existing_version" ]; then
      ok "Updated $agent (v$existing_version -> v$SRC_VERSION): $target"
    else
      ok "Installed for $agent (v$SRC_VERSION): $target"
    fi
  fi
done

[ "$ACTION" = "install" ] && info "Done. Restart your agent, then ask for a cinematic or digital visual prompt."
exit 0
