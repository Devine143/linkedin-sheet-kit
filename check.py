#!/usr/bin/env python3
"""
check.py - check a sheet before it goes out. Stdlib only.

  python3 check.py content.json sheet.html

Checks: the headline is 10 words or fewer; the sheet is 80 to 260 words; no line
is over 16 words; every piece of text in content.json is on the page; and the
page holds no word that is not in content.json. Exit 0 when nothing fails.
"""

import html as htmllib
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_sheet import words  # noqa: E402

HEADLINE_MAX, TOTAL_MIN, TOTAL_MAX, LINE_MAX = 10, 80, 260, 16


def visible_text(page):
    page = re.sub(r"<head\b.*?</head>|<style\b.*?</style>|<script\b.*?</script>|<!--.*?-->", " ", page, flags=re.S | re.I)
    return re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", " ", page))).strip()


def tokens(s):
    return set(re.findall(r"[a-z0-9]+(?:['\u2019-][a-z0-9]+)*", s.lower()))


def main():
    if len(sys.argv) != 3:
        print("usage: python3 check.py content.json sheet.html", file=sys.stderr)
        sys.exit(2)
    with open(sys.argv[1], encoding="utf-8") as f:
        items = words(json.load(f))
    with open(sys.argv[2], encoding="utf-8") as f:
        seen = visible_text(f.read())
    fails = []
    n = len(items[0].split())
    if n > HEADLINE_MAX:
        fails.append(f"headline is {n} words, keep it to {HEADLINE_MAX}")
    total = sum(len(w.split()) for w in items)
    if total > TOTAL_MAX:
        fails.append(f"{total} words on the sheet, {TOTAL_MAX} at most: cut a block")
    if total < TOTAL_MIN:
        print(f"note: {total} words; under {TOTAL_MIN} it may work better as a simple picture")
    for w in items:
        if len(w.split()) > LINE_MAX:
            fails.append(f"line over {LINE_MAX} words: {w}")
    missing = [w for w in items if w not in seen]
    if missing:
        fails.append("not on the page: " + "; ".join(missing))
    listed = set().union(*(tokens(w) for w in items))
    extra = sorted(t for t in tokens(seen) - listed if not t.isdigit())
    if extra:
        fails.append("on the page but not in content.json: " + ", ".join(extra))
    for f in fails:
        print("FAIL", f)
    print(f"{'FAIL' if fails else 'PASS'}: {len(items)} pieces of text, {total} words")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
