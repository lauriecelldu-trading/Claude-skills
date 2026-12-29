#!/usr/bin/env bash
# Installs what the engine needs. Safe to run again. Needs apt, pip and npm registries.
set -e
SUDO=""; [ "$(id -u)" = 0 ] || SUDO="sudo"
python3 -c "import cairocffi,cv2,scipy,mido,soundfile,fontTools,brotli" 2>/dev/null || pip install --break-system-packages -q cairocffi opencv-python-headless scipy mido soundfile fonttools brotli
if ! command -v fluidsynth >/dev/null || [ ! -f /usr/share/sounds/sf2/FluidR3_GM.sf2 ]; then
  ($SUDO apt-get update -qq && $SUDO apt-get install -y -qq fluidsynth fluid-soundfont-gm libcairo2) >/dev/null 2>&1 || echo "WARNING: could not install fluidsynth and its soundfont, so films will have effects but no music"
fi
for c in gcc ffmpeg; do command -v $c >/dev/null || $SUDO apt-get install -y -qq $c; done
if ! ls ~/.fonts/paper-anton400.ttf >/dev/null 2>&1; then
  T=$(mktemp -d); (cd "$T"; npm pack --silent @fontsource/anton @fontsource/dm-sans @fontsource/crimson-text >/dev/null; for z in *.tgz; do mkdir "${z%.tgz}"; tar xzf "$z" -C "${z%.tgz}"; done)
  python3 - "$T" <<'P'
import sys,glob,os
from fontTools.ttLib import TTFont
W={'anton-latin-400-normal':'anton400','dm-sans-latin-500-normal':'dmsans500','dm-sans-latin-700-normal':'dmsans700','crimson-text-latin-600-italic':'crimson600'}
os.makedirs(os.path.expanduser('~/.fonts'),exist_ok=True)
for k,fam in W.items():
    t=TTFont(glob.glob(f'{sys.argv[1]}/*/package/files/{k}.woff2')[0]);t.flavor=None   # each weight becomes its own family, so cairo picks it by name
    for n in t['name'].names:
        if n.nameID in(1,4,16):n.string=fam
        if n.nameID in(2,17):n.string='Regular'
    t['head'].macStyle=0;t['OS/2'].usWeightClass=400;t['OS/2'].fsSelection=64;t['post'].italicAngle=0
    t.save(os.path.expanduser(f'~/.fonts/paper-{fam}.ttf'))
P
  rm -rf "$T"; fc-cache -f
fi
echo "ready"
