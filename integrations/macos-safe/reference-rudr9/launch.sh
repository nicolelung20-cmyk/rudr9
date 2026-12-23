#!/bin/bash
# Reference-only copy from the supplied archive. This script may start Hermes.
set -euo pipefail
HERMES_HOME="${HERMES_HOME:-$HOME/.hermes}"
command -v hermes >/dev/null 2>&1 || { echo "Hermes not found. Install first."; exit 1; }
if ! hermes profile list 2>/dev/null | grep -q planner; then
  echo "RUDR9 profiles missing — run the installer only after reviewing its changes."
  exit 1
fi
if command -v ollama >/dev/null 2>&1; then
  ollama list 2>/dev/null || true
fi
if ! hermes gateway status 2>/dev/null | grep -qi running; then
  echo "Starting Hermes gateway..."
  hermes gateway start
fi
hermes profile list 2>/dev/null | head -20 || true
hermes kanban list 2>/dev/null | head -10 || true
echo "Launch check complete."
