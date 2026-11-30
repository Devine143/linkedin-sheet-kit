#!/bin/bash
# render.sh - photograph sheet.html as a 2160 by 2700 PNG (portrait 4:5 at double size, so it zooms).
# Fails if any text spills out of its box or two blocks overlap.
#
# Usage: ./render.sh sheet.html image.png
# Needs Google Chrome. Set CHROME=/path/to/chrome if it is somewhere else.
set -euo pipefail

if [ "$#" -ne 2 ]; then
  echo "usage: ./render.sh sheet.html image.png" >&2
  exit 2
fi
html="$1"; out="$2"
[ -f "$html" ] || { echo "no such page: $html" >&2; exit 2; }

chrome="${CHROME:-}"
if [ -z "$chrome" ]; then
  for c in "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
           "$(command -v google-chrome 2>/dev/null || true)" \
           "$(command -v chromium 2>/dev/null || true)"; do
    if [ -n "$c" ] && [ -x "$c" ]; then chrome="$c"; break; fi
  done
fi
[ -n "$chrome" ] || { echo "Google Chrome not found. Set CHROME=/path/to/chrome" >&2; exit 2; }

tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
cp "$html" "$tmp/page.html"
page="file://$tmp/page.html"
flags=(--headless=new --disable-gpu --user-data-dir="$tmp/profile" --window-size=1080,1350 --virtual-time-budget=9000)

fit="$("$chrome" "${flags[@]}" --dump-dom "$page" 2>/dev/null | grep -o 'data-fit="[^"]*"' | head -n 1 || true)"
if [ "$fit" != 'data-fit="OK"' ]; then
  echo "FAIL: it does not fit. ${fit#data-fit=}" >&2
  echo "Cut words from the lines it names. Never shrink the type." >&2
  exit 1
fi

rm -f "$out"
"$chrome" "${flags[@]}" --hide-scrollbars --force-device-scale-factor=2 --screenshot="$out" "$page" >/dev/null 2>&1 || true
[ -s "$out" ] || { echo "FAIL: no image written" >&2; exit 1; }
echo "OK $out (fits, every line inside its box)"
