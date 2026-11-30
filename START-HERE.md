# The LinkedIn sheet kit: start here

Make a one-page sheet like the one in my post: one picture that carries a whole list, sharp enough to zoom into, with every word checked by a script. The `content.json` in this folder is that very sheet, so you can build it first and see it work.

## What you need

- Claude Code (in the Claude desktop app or a terminal).
- Google Chrome. The kit uses it to take the picture.
- Python 3, which a Mac already has.

## Make your first sheet

1. **Unzip this folder** and open it in Claude Code.
2. **Build the example**, to see it work. Ask Claude to run, or run yourself:
   ```
   python3 build_sheet.py content.json sheet.html
   ./render.sh sheet.html image.png
   python3 check.py content.json sheet.html
   ```
   Open `image.png`.
3. **Make your own:** paste `PROMPT.md` into Claude with your post under it. Claude writes your `content.json`, builds the page, takes the picture and checks it.

## Make it yours

- **Colours and fonts** sit at the top of the `<style>` in `template.html` (`--emerald`, `--sun`, `--coral`, `--ink`, `--paper`, and the two Google fonts in the `<link>`). Ask Claude: "change the colours to my brand: ..." and rebuild.
- **Layout:** `"layout": "rows"` gives one full-width row per item, easy to read on a phone. `"cols"` puts the three groups side by side.
- **Your name** goes in `byline`, and in the footer `ask`.

## The files

| File | What it does |
| --- | --- |
| `content.json` | Every word on the sheet. The only file you change for each new sheet |
| `template.html` | The design. Change it once for your brand |
| `build_sheet.py` | Puts the words into the design and writes `sheet.html` |
| `render.sh` | Takes the picture at 2160 by 2700, and fails if any line spills out of its box |
| `check.py` | Checks the word counts, and that every word on the page is from your file and nothing else |
| `PROMPT.md` | What to tell Claude to turn your post into a sheet |

## Good to know

- **Why built, not drawn:** I tried the same sheet as one ChatGPT prompt. It got 35 of 36 lines right and dropped one, my name. At this many words, a drawn picture slips. A built page cannot.
- **If it does not fit,** cut words. Small type is the first thing people stop reading.
- **Write the caption to walk the sheet** in the same order, so someone who never zooms in still gets the post.

Free to use and change.

Don Proudfoot
