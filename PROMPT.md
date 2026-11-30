# The prompt: turn a post into a sheet

Paste this into Claude (Claude Code, in this folder), then paste your post under it.

```
Turn the post below into content.json for a one-page sheet, using content.json in this folder as the shape.

Rules:
- Find one way to group the points: three groups, levels or steps. If the points will not fall into three groups, tell me and stop.
- 6 to 9 items in total, split across the three groups.
- Each item: a title of 1 to 4 words, one line of 16 words or fewer, and a box line saying what a person still does.
- The headline holds the post's number and is 10 words or fewer. "highlight" is its last 1 to 3 words.
- Use only words and numbers that are in my post. Do not add claims.
- The footer ask asks for the repost and names me.
- Keep my spelling.

Then run:
python3 build_sheet.py content.json sheet.html
./render.sh sheet.html image.png
python3 check.py content.json sheet.html

If render.sh says a line does not fit, shorten that line in content.json and run all three again. Never make the type smaller. Show me image.png when all three pass.

My post:
```
