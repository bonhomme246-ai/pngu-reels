#!/usr/bin/env bash
# Rebuilds the Reel render pipeline in a fresh Linux workspace.
# Paths are fixed (/home/claude/png-v3, /home/claude/tts) because the scripts use them.
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
mkdir -p /home/claude/png-v3 /home/claude/tts
cp -r "$HERE"/pipeline/png-v3/* /home/claude/png-v3/
cp "$HERE"/pipeline/tts/tts.py /home/claude/tts/
(cd /home/claude/png-v3/fonts_pkg && npm ci --silent)
(cd /home/claude/png-v3/three_pkg && npm ci --silent)
pip install --break-system-packages -q "sherpa-onnx==1.12.26" playwright numpy pillow
python3 -m playwright install chromium
if [ ! -d /home/claude/tts/kokoro-en-v0_19 ]; then
  curl -L -o /home/claude/tts/kokoro.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/kokoro-en-v0_19.tar.bz2
  tar xjf /home/claude/tts/kokoro.tar.bz2 -C /home/claude/tts
fi
echo "Pipeline ready."
