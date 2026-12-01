#!/usr/bin/env bash
# Optional setup. Installs packages, but makes no AI requests.
set -euo pipefail
venv="$HOME/.local/share/reel-portal/venv"
mkdir -p "$(dirname "$venv")"
python3 -m venv "$venv"
"$venv/bin/python" -m pip install --upgrade google-genai faster-whisper
if ! command -v ffmpeg >/dev/null || ! command -v ffprobe >/dev/null; then
  sudo apt-get update
  sudo apt-get install -y ffmpeg
fi
echo "Analysis dependencies ready; configure GEMINI_API_KEY and REEL_GEMINI_MODEL via Codespace secrets, then restart Reel Studio."
