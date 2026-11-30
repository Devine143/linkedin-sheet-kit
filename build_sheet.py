#!/usr/bin/env python3
"""
build_sheet.py - turn a sheet's content.json into the HTML page render_sheet.sh photographs.

Every word lives in content.json; the design lives in template.html beside this
file. Nothing here invents text. Stdlib only.

Usage
  python3 build_sheet.py content.json sheet.html            # write the page
  python3 build_sheet.py content.json sheet.html --words    # also print the words: list for the brief

content.json (see example.json):
  layout       "rows" (nine full-width rows, reads on a phone) or "cols" (three columns)
  headline     the headline before the marked words
  highlight    the 1 to 3 words on the yellow label, which end the headline
  sub          one or two short lines under the headline
  byline       the name pill
  box_label    the small caption on every right-hand box, e.g. "You still"
  groups       three groups: {name, colour: emerald|sun|coral, items: [{title, line, box}]}
  footer       {rule, rule_hi, ask}: the large line, its yellow ending, the small ask
"""

import html
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
COLOURS = ("emerald", "sun", "coral")
LAYOUTS = ("rows", "cols")


def esc(s):
    return html.escape(str(s), quote=True)


def fail(msg):
    print("FAIL:", msg, file=sys.stderr)
    sys.exit(1)


def validate(c):
    for key in ("layout", "headline", "highlight", "sub", "byline", "box_label", "groups", "footer"):
        if key not in c:
            fail(f"content.json has no {key}")
    if c["layout"] not in LAYOUTS:
        fail(f"layout must be one of {', '.join(LAYOUTS)}")
    if not isinstance(c["sub"], list) or not 1 <= len(c["sub"]) <= 2:
        fail("sub must be a list of one or two lines")
    if not 1 <= len(c["groups"]) <= 3:
        fail("one to three groups")
    for g in c["groups"]:
        if g.get("colour") not in COLOURS:
            fail(f"group {g.get('name')}: colour must be one of {', '.join(COLOURS)}")
        if not g.get("items"):
            fail(f"group {g.get('name')} has no items")
        for it in g["items"]:
            for k in ("title", "line", "box"):
                if not it.get(k):
                    fail(f"an item in {g['name']} has no {k}")
    for k in ("rule", "rule_hi", "ask"):
        if not c["footer"].get(k):
            fail(f"footer has no {k}")


def ask_html(ask, name):
    """The footer ask, with the byline name kept on one line so it never breaks in two."""
    a = esc(ask)
    n = esc(name)
    return a.replace(n, f'<span class="nb">{n}</span>') if n and n in a else a


def body(c):
    n = 0
    trays = []
    for g in c["groups"]:
        cards = []
        for it in g["items"]:
            n += 1
            cards.append(
                f'\n      <article class="card">\n        <div class="num">{n}</div>\n'
                f'        <div class="what"><h3>{esc(it["title"])}</h3><p>{esc(it["line"])}</p></div>\n'
                f'        <div class="still"><b>{esc(c["box_label"])}</b><span>{esc(it["box"])}</span></div>\n'
                f'      </article>')
        trays.append(
            f'  <section class="tray {g["colour"]}">\n    <h2><span class="tab"><i>{esc(g["name"])}</i></span></h2>\n'
            f'    <div class="cards">{"".join(cards)}\n    </div>\n  </section>')
    sub = "<br>".join(esc(s) for s in c["sub"])
    f = c["footer"]
    return (
        f'<header>\n  <h1>{esc(c["headline"])} <mark>{esc(c["highlight"])}</mark></h1>\n'
        f'  <div class="sub">\n    <p>{sub}</p>\n    <span class="by">{esc(c["byline"])}</span>\n  </div>\n</header>\n'
        f'<main>\n' + "\n".join(trays) + '\n</main>\n'
        f'<footer>\n  <div class="rule">{esc(f["rule"])} <em>{esc(f["rule_hi"])}</em></div>\n'
        f'  <div class="ask">{ask_html(f["ask"], c["byline"])}</div>\n</footer>')


def words(c):
    """Every piece of text on the page, in reading order, headline first, the ask last."""
    out = [f'{c["headline"]} {c["highlight"]}', " ".join(c["sub"]), c["byline"]]
    for g in c["groups"]:
        out.append(g["name"])
        for it in g["items"]:
            out += [it["title"], it["line"], it["box"]]
    out += [c["box_label"], f'{c["footer"]["rule"]} {c["footer"]["rule_hi"]}', c["footer"]["ask"]]
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 2:
        print(__doc__.strip().split("\n\n")[1], file=sys.stderr)
        sys.exit(2)
    src, out = args
    with open(src, encoding="utf-8") as fh:
        c = json.load(fh)
    validate(c)
    with open(os.path.join(HERE, "template.html"), encoding="utf-8") as fh:
        page = fh.read()
    title = f'{c["headline"]} {c["highlight"]}'
    page = page.replace("{{TITLE}}", esc(title)).replace("{{LAYOUT}}", c["layout"]).replace("{{BODY}}", body(c))
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(page)
    print(f"wrote {out}")
    if "--words" in sys.argv:
        print("words:")
        for w in words(c):
            print(f"  - {w}")


if __name__ == "__main__":
    main()
