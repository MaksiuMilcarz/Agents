#!/usr/bin/env bash
# Install this AGENTS.md + .agents/skills/ workflow into any project folder.
# Transports ONLY AGENTS.md and .agents/skills/ (no scripts/ clutter in target projects).
# Works both locally (via `init-agents`) and remotely via `curl -fsSL ... | bash -s --`.
#
# Usage:
#   init-agents [target-dir (default: .)] [--update] [--force-agents] [--gemini]
set -euo pipefail

REPO_URL="${AGENTS_REPO_URL:-https://github.com/MaksiuMilcarz/Agents.git}"
REPO_BRANCH="${AGENTS_REPO_BRANCH:-main}"

TARGET="."
UPDATE=0
FORCE_AGENTS=0
ADD_GEMINI=0
TARGET_SET=0

for arg in "$@"; do
  case "$arg" in
    --update|-u)    UPDATE=1 ;;
    --force-agents) FORCE_AGENTS=1 ;;
    --gemini|--all) ADD_GEMINI=1 ;;
    -h|--help)
      echo "Usage: $0 [target-dir (default: .)] [--update] [--force-agents] [--gemini]"
      echo "  default        Copy AGENTS.md + .agents/skills/ into target dir (skips existing)"
      echo "  --update, -u   Refresh .agents/skills/ in-place (preserves your customized AGENTS.md)"
      echo "  --force-agents Overwrite AGENTS.md too (only use if you haven't customized it)"
      echo "  --gemini       Also create a 1-line GEMINI.md shim for Gemini CLI"
      exit 0
      ;;
    --*)
      echo "Unknown option: $arg" >&2
      exit 1
      ;;
    *)
      if [[ "$TARGET_SET" -eq 0 ]]; then
        TARGET="$arg"
        TARGET_SET=1
      else
        echo "Unexpected extra argument: $arg" >&2
        exit 1
      fi
      ;;
  esac
done

TMP_CLONE=""
cleanup() {
  if [[ -n "$TMP_CLONE" && -d "$TMP_CLONE" ]]; then
    rm -rf "$TMP_CLONE"
  fi
}
trap cleanup EXIT

# Detect local repo vs remote piped execution (`curl | bash`).
SRC_ROOT=""
if [[ -n "${BASH_SOURCE[0]:-}" && -f "${BASH_SOURCE[0]}" ]]; then
  SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
  CANDIDATE_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
  if [[ -f "${CANDIDATE_ROOT}/AGENTS.md" && -d "${CANDIDATE_ROOT}/.agents/skills" ]]; then
    SRC_ROOT="$CANDIDATE_ROOT"
  fi
fi

if [[ -z "$SRC_ROOT" ]]; then
  TMP_CLONE="$(mktemp -d)"
  echo "Downloading workflow from ${REPO_URL} (${REPO_BRANCH})..."
  git clone --depth 1 --branch "$REPO_BRANCH" --quiet "$REPO_URL" "$TMP_CLONE"
  SRC_ROOT="$TMP_CLONE"
fi

mkdir -p "$TARGET/.agents"
TARGET_ABS="$(cd "$TARGET" && pwd)"

# 1. Install AGENTS.md (never silently overwrite customized project AGENTS.md).
if [[ ! -e "${TARGET_ABS}/AGENTS.md" || "$FORCE_AGENTS" -eq 1 ]]; then
  cp "${SRC_ROOT}/AGENTS.md" "${TARGET_ABS}/AGENTS.md"
  echo "COPIED:  ${TARGET_ABS}/AGENTS.md"
else
  echo "KEPT:    ${TARGET_ABS}/AGENTS.md (use --force-agents to overwrite)"
fi

# 2. Install or refresh .agents/skills/ cleanly.
if [[ ! -e "${TARGET_ABS}/.agents/skills" ]]; then
  cp -R "${SRC_ROOT}/.agents/skills" "${TARGET_ABS}/.agents/skills"
  echo "COPIED:  ${TARGET_ABS}/.agents/skills"
elif [[ "$UPDATE" -eq 1 ]]; then
  rm -rf "${TARGET_ABS}/.agents/skills"
  cp -R "${SRC_ROOT}/.agents/skills" "${TARGET_ABS}/.agents/skills"
  echo "UPDATED: ${TARGET_ABS}/.agents/skills"
else
  echo "KEPT:    ${TARGET_ABS}/.agents/skills (use --update to refresh skills)"
fi

# 3. Optional 1-line GEMINI.md shim (DSH and Antigravity read AGENTS.md natively).
if [[ "$ADD_GEMINI" -eq 1 ]]; then
  if [[ ! -e "${TARGET_ABS}/GEMINI.md" ]]; then
    printf 'Read and follow `AGENTS.md` as the primary repository operating contract, and load `.agents/skills/*/SKILL.md` on demand.\n' > "${TARGET_ABS}/GEMINI.md"
    echo "CREATED: ${TARGET_ABS}/GEMINI.md"
  else
    echo "KEPT:    ${TARGET_ABS}/GEMINI.md"
  fi
fi

echo "Ready. Fill in Section 4 (Project Context) of ${TARGET_ABS}/AGENTS.md with your project's commands."
