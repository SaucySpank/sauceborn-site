"""Makes one copy of index.html per platform: /yt, /tt, /ig and /fb.

They show the same page. The visitor counter lists every copy on its own line
(Web Analytics > Visits > Paths), so you can see which platform sends people.
Run this again after every change of index.html:  python make_platform_links.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PLATFORMS = ("yt", "tt", "ig", "fb")

with open(os.path.join(HERE, "index.html"), encoding="utf-8", newline="") as f:
    page = f.read()

# The copies sit one folder deeper, so the pictures need the full path.
# "canonical" tells search engines that the normal page is the real one.
copy = page.replace('src="img/', 'src="/img/')
copy = copy.replace("</head>", '<link rel="canonical" href="https://sauceborngames.com/">\n</head>', 1)

for name in PLATFORMS:
    os.makedirs(os.path.join(HERE, name), exist_ok=True)
    with open(os.path.join(HERE, name, "index.html"), "w", encoding="utf-8", newline="") as f:
        f.write(copy)
print("made:", ", ".join("/" + name for name in PLATFORMS))
