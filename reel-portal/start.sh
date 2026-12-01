#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
port="${REEL_PORTAL_PORT:-8787}"
if curl -fsS --max-time 2 "http://127.0.0.1:$port/health" >/dev/null 2>&1; then
  echo "Reel Studio already running."
else
  mkdir -p "$HOME/.local/state/opencode-reel-portal"
  nohup python3 server.py > "$HOME/.local/state/opencode-reel-portal/server.log" 2>&1 < /dev/null &
  for i in {1..30}; do
    if curl -fsS --max-time 1 "http://127.0.0.1:$port/health" >/dev/null 2>&1; then break; fi
    sleep 0.2
  done
  curl -fsS --max-time 2 "http://127.0.0.1:$port/health" >/dev/null
  echo "Reel Studio started."
fi
if [[ -n "${CODESPACE_NAME:-}" ]]; then
  # Never make the port public.
  timeout 15s gh codespace ports visibility "$port:private" -c "$CODESPACE_NAME" >/dev/null 2>&1 || echo "Confirm port $port is Private in Codespaces Ports before opening."
  echo "Open: https://$CODESPACE_NAME-$port.${GITHUB_CODESPACES_PORT_FORWARDING_DOMAIN:-app.github.dev}"
fi
echo "Studio password (keep private): python3 reel-portal/server.py --password"
