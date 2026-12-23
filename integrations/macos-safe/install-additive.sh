#!/usr/bin/env bash
# macOS-safe, additive installer for the RUDR9 Ponytail hook.
# Default behavior stages the plugin only; it does not edit Hermes config,
# profile SOUL.md files, models, services, or running processes.
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
HERMES_HOME="${HERMES_HOME:-$HOME/.hermes}"
SOURCE="$HERE/plugin/rudr9-ponytail"
TARGET="$HERMES_HOME/plugins/rudr9-ponytail"
DRY_RUN=0
REPLACE=0
ENABLE=0

usage() {
  cat <<'USAGE'
Usage: ./install-additive.sh [--dry-run] [--replace] [--enable]

Default: copy the plugin into ~/.hermes/plugins/rudr9-ponytail only.
--enable   Explicitly ask Hermes to enable the plugin (edits Hermes config).
--replace  Back up an existing plugin directory before replacing it.
--dry-run  Print planned actions without changing anything.

This installer never overwrites SOUL.md, changes model/context settings,
installs remote skills, restarts services, or launches Hermes.
USAGE
}

while (($#)); do
  case "$1" in
    --dry-run) DRY_RUN=1 ;;
    --replace) REPLACE=1 ;;
    --enable) ENABLE=1 ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown option: $1" >&2; usage >&2; exit 2 ;;
  esac
  shift
done

[[ "$(uname -s)" == "Darwin" ]] || { echo "This installer is for macOS." >&2; exit 1; }
command -v hermes >/dev/null 2>&1 || { echo "Hermes CLI not found on PATH." >&2; exit 1; }
[[ -f "$SOURCE/__init__.py" && -f "$SOURCE/plugin.yaml" ]] || { echo "Plugin source is incomplete: $SOURCE" >&2; exit 1; }

if [[ -e "$TARGET" && "$REPLACE" -ne 1 ]]; then
  echo "Refusing to overwrite existing plugin: $TARGET" >&2
  echo "Inspect it first; use --replace to preserve a timestamped backup." >&2
  exit 1
fi

if [[ "$DRY_RUN" -eq 1 ]]; then
  echo "DRY RUN: would stage $SOURCE at $TARGET"
  [[ "$ENABLE" -eq 1 ]] && echo "DRY RUN: would run 'hermes plugins enable rudr9-ponytail'"
  exit 0
fi

mkdir -p "$(dirname "$TARGET")"
if [[ -e "$TARGET" ]]; then
  BACKUP="${TARGET}.backup.$(date +%Y%m%d-%H%M%S)"
  cp -R "$TARGET" "$BACKUP"
  echo "Backed up existing plugin to: $BACKUP"
fi
TMP_TARGET="${TARGET}.staging.$$"
trap 'rm -rf "$TMP_TARGET"' EXIT
mkdir -p "$TMP_TARGET"
cp "$SOURCE/__init__.py" "$SOURCE/plugin.yaml" "$TMP_TARGET/"
if [[ -e "$TARGET" ]]; then rm -rf "$TARGET"; fi
mv "$TMP_TARGET" "$TARGET"
trap - EXIT

echo "Plugin staged at: $TARGET"
if [[ "$ENABLE" -eq 1 ]]; then
  hermes plugins enable rudr9-ponytail
  echo "Plugin enable command completed. Verify with: hermes plugins list"
else
  echo "Not enabled; no Hermes configuration was changed."
  echo "To enable later, run: hermes plugins enable rudr9-ponytail"
fi
