#!/bin/bash
# Rebuild screenshots (s01.png...), layout.json, PDF and pptx of the UC1 pilot deck.
set -u
# usage: DECK_SCRATCH=<scratch dir> build_all.sh [--shots-only]
DECK="$(cd "$(dirname "$0")/.." && pwd)"
B="${DECK_SCRATCH:?set DECK_SCRATCH to a scratch folder}"; mkdir -p "$B"
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
cd "$B" || exit 1
N=$(python3 "$DECK/tools/build_page.py" "$DECK" "$DECK/tools/extract.js")
echo "slides=$N"
rm -f s[0-9][0-9].png chunk*.png c[0-9]*.html
k=0
for start in $(seq 1 5 "$N"); do
  k=$((k+1)); end=$((start+4)); [ "$end" -gt "$N" ] && end=$N; cnt=$((end-start+1))
  css="body>section:nth-of-type(-n+$((start-1))){display:none !important} body>section:nth-of-type(n+$((end+1))){display:none !important}"
  python3 -c "import sys,pathlib; p=pathlib.Path('page.html').read_text(); pathlib.Path(sys.argv[2]).write_text(p.replace('</style>', sys.argv[1]+'</style>', 1))" "$css" "c$k.html"
  "$CH" --headless=new --disable-gpu --user-data-dir="$B/prof" --hide-scrollbars --force-device-scale-factor=2 \
    --window-size=1920,$((cnt*1080)) --virtual-time-budget=6000 --run-all-compositor-stages-before-draw \
    --screenshot="chunk$k.png" "file://$B/c$k.html" >/dev/null 2>&1
  python3 -c "
import sys
from PIL import Image
im=Image.open(sys.argv[1]); s=int(sys.argv[2]); c=int(sys.argv[3])
[im.crop((0,i*2160,3840,(i+1)*2160)).save(f's{s+i:02d}.png') for i in range(c)]" "chunk$k.png" "$start" "$cnt"
done
if [ "${1:-}" = "--shots-only" ]; then ls s[0-9][0-9].png | wc -l; exit 0; fi
"$CH" --headless=new --disable-gpu --user-data-dir="$B/prof" --window-size=1920,10800 --virtual-time-budget=8000 \
  --dump-dom "file://$B/page_extract.html" > dom.html 2>/dev/null
python3 -c "
import re,html,pathlib
d=pathlib.Path('dom.html').read_text(); m=re.search(r'<pre id=\"out\">(.*?)</pre>', d, re.S)
pathlib.Path('layout.json').write_text(html.unescape(m.group(1)))"
"$CH" --headless=new --disable-gpu --user-data-dir="$B/prof" --virtual-time-budget=6000 --no-pdf-header-footer \
  --print-to-pdf="$DECK/grr_uc1_pilot_deck.pdf" "file://$B/page.html" >/dev/null 2>&1
python3 "$DECK/tools/build_pptx.py" "$DECK/grr_uc1_pilot_deck.pptx" layout.json "$DECK/project" .
echo "shots=$(ls s[0-9][0-9].png | wc -l)"
