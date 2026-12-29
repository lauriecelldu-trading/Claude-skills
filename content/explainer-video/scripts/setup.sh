#!/usr/bin/env bash
# Installs narration, fonts and browser control. Safe to run again.
set -e
C=~/.cache/explainer-video; mkdir -p $C/fonts
python3 -c "import kokoro_onnx,pocketsphinx,num2words,scipy,soundfile" 2>/dev/null || pip install --break-system-packages -q kokoro-onnx pocketsphinx num2words scipy soundfile
python3 -c "from playwright.sync_api import sync_playwright" 2>/dev/null || pip install --break-system-packages -q playwright
command -v google-chrome >/dev/null || command -v chromium >/dev/null || python3 -m playwright install --with-deps chromium
G=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -s $C/voices.bin ] || { curl -fsSL -o $C/v.tmp $G/voices-v1.0.bin && mv $C/v.tmp $C/voices.bin; } || echo "WARNING: voice list did not download, so only your own recording will work"
[ -s $C/kokoro.onnx ] || { curl -fsSL -o $C/k.tmp $G/kokoro-v1.0.int8.onnx && mv $C/k.tmp $C/kokoro.onnx; } || echo "WARNING: voice model did not download, so only your own recording will work"
if [ ! -s $C/fonts/mono.woff2 ]; then T=$(mktemp -d); (cd $T; npm pack --silent @fontsource-variable/bricolage-grotesque @fontsource/jetbrains-mono >/dev/null; for z in *.tgz; do mkdir d; tar xzf $z -C d; cp -rn d/package/files . ; rm -rf d; done
  cp files/bricolage-grotesque-latin-wght-normal.woff2 $C/fonts/head.woff2; cp files/jetbrains-mono-latin-700-normal.woff2 $C/fonts/mono.woff2); rm -rf $T; fi
echo ready
