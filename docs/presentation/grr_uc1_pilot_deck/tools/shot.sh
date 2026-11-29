#!/bin/bash
# usage: DECK_SCRATCH=<scratch dir> shot.sh <slide-id> [...]  -> renders each slide alone to $DECK_SCRATCH/one_<id>.png (1920x1080)
DECK="$(cd "$(dirname "$0")/.." && pwd)"
B="${DECK_SCRATCH:?set DECK_SCRATCH to a scratch folder}"; mkdir -p "$B"
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
cd "$B" || exit 1
for id in "$@"; do
  python3 - "$id" "$DECK" <<'EOF'
import sys, pathlib
sid, D = sys.argv[1], pathlib.Path(sys.argv[2])
css = (D / "project/deck.css").read_text()
sec = (D / f"project/slides/{sid}.html").read_text()
head = ('<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" '
        'href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap">'
        '<style>body{margin:0;background:#888} section{width:1920px;height:1080px;position:relative;'
        'overflow:hidden;box-sizing:border-box} aside{display:none}' + css + '</style></head><body>')
pathlib.Path(f"one_{sid}.html").write_text(head + sec + "</body></html>")
EOF
  "$CH" --headless=new --disable-gpu --user-data-dir="$B/prof_$id" --hide-scrollbars --window-size=1920,1080 \
    --virtual-time-budget=5000 --screenshot="$B/one_$id.png" "file://$B/one_$id.html" >/dev/null 2>&1
  echo "$B/one_$id.png"
done
