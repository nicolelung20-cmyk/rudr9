#!/bin/bash
# Reference-only copy from the supplied archive.
# WARNING: --hermes-only changes global Hermes provider/base URL/context keys.
# WARNING: --systemd is Linux-only and restarts the Ollama service.
set -euo pipefail
CTX=65536
MODE=""
MODEL=""
while [[ $# -gt 0 ]]; do
  case $1 in
    --modelfile) MODE="modelfile"; MODEL="${2:-}"; shift 2 ;;
    --systemd) MODE="systemd"; shift ;;
    --hermes-only) MODE="hermes"; shift ;;
    --help|-h) echo "Usage: $0 [--modelfile MODEL] [--systemd] [--hermes-only]"; exit 0 ;;
    *) echo "Unknown: $1"; exit 1 ;;
  esac
done
command -v ollama >/dev/null 2>&1 || { echo "Ollama not found"; exit 1; }
do_modelfile() {
  local base="${MODEL:-}"
  if [ -z "$base" ]; then ollama list; read -rp "Base model name: " base; fi
  [ -n "$base" ] || exit 1
  local new_name="${base//:/-}-64k"
  cat > /tmp/Modelfile.hermes64k << EOF
FROM $base
PARAMETER num_ctx $CTX
EOF
  ollama create "$new_name" -f /tmp/Modelfile.hermes64k
  rm -f /tmp/Modelfile.hermes64k
  echo "Model created: $new_name"
  echo "Review provider, base URL, model name, and context before changing Hermes."
}
do_systemd() {
  [ -d /etc/systemd/system ] || { echo "Not a systemd system"; exit 1; }
  sudo mkdir -p /etc/systemd/system/ollama.service.d
  sudo tee /etc/systemd/system/ollama.service.d/context.conf >/dev/null << EOF
[Service]
Environment="OLLAMA_CONTEXT_LENGTH=$CTX"
Environment="OLLAMA_KEEP_ALIVE=24h"
EOF
  sudo systemctl daemon-reload
  sudo systemctl restart ollama
}
do_hermes() {
  command -v hermes >/dev/null 2>&1 || { echo "Hermes not found"; exit 1; }
  hermes config set model.provider custom
  hermes config set model.base_url http://localhost:11434/v1
  hermes config set model.context_length "$CTX"
  hermes config set model.ollama_num_ctx "$CTX"
}
if [ -z "$MODE" ]; then
  echo "Choose: 1) Modelfile 2) systemd (Linux only) 3) Hermes config"
  read -rp "Choice [1]: " choice
  case "${choice:-1}" in 1) do_modelfile ;; 2) do_systemd; do_hermes ;; 3) do_hermes ;; *) exit 1 ;; esac
else
  case "$MODE" in modelfile) do_modelfile ;; systemd) do_systemd; do_hermes ;; hermes) do_hermes ;; esac
fi
