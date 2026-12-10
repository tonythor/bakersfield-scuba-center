#!/usr/bin/env python3
"""Copy the shared header and footer into every page of the website.

Edit _layout/header.html or _layout/footer.html, then run:
    python3 _scripts/sync_layout.py      (or: make layout)

Each page keeps its own content. Only the text between these markers is
replaced:
    <!-- HEADER:BEGIN -->  ...  <!-- HEADER:END -->
    <!-- FOOTER:BEGIN -->  ...  <!-- FOOTER:END -->
The current page's menu link gets aria-current="page".
Every <img src="images/..."> without width/height gets them filled in from
the image file, which stops the page jumping around while photos load.
Python 3.8+ standard library only.
"""
import datetime
import os
import re
import sys

from imgsize import image_size

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = ROOT
LAYOUT = os.path.join(ROOT, "_layout")
STUB_MARK = "<title>Moved</title>"  # redirect pages made by apply_seo.py


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def stamp(doc, name, body):
    pat = re.compile(rf"(<!-- {name}:BEGIN[^>]*-->)(.*?)(<!-- {name}:END -->)", re.S)
    if not pat.search(doc):
        return doc, False
    return pat.sub(lambda m: m.group(1) + "\n" + body.strip() + "\n" + m.group(3), doc), True


def add_size(m):
    tag = m.group(0)
    if " width=" in tag:
        return tag
    src = re.search(r'src="(images/[^"]+)"', tag)
    size = src and image_size(os.path.join(SITE, src.group(1)))
    if not size:
        return tag
    return tag[:-1].rstrip("/").rstrip() + f' width="{size[0]}" height="{size[1]}">'


def main():
    header = read(os.path.join(LAYOUT, "header.html"))
    footer = read(os.path.join(LAYOUT, "footer.html")).replace("{{year}}", str(datetime.date.today().year))
    problems = 0
    pages = sorted(f for f in os.listdir(SITE)
                   if f.endswith(".html") and STUB_MARK not in read(os.path.join(SITE, f))[:300])
    for page in pages:
        path = os.path.join(SITE, page)
        doc = read(path)
        url = "/" if page == "index.html" else "/" + page[:-5]  # clean URL, as in the menu
        h = header.replace(f'<a href="{url}">', f'<a href="{url}" aria-current="page">')
        new, ok1 = stamp(doc, "HEADER", h)
        new, ok2 = stamp(new, "FOOTER", footer)
        if not (ok1 and ok2):
            print(f"  ! {page}: missing HEADER/FOOTER markers")
            problems += 1
        new = re.sub(r"<img\b[^>]*>", add_size, new)
        for src in re.findall(r'src="(images/[^"]+)"', new):
            if not os.path.exists(os.path.join(SITE, src)):
                print(f"  ! {page}: missing image {src}")
                problems += 1
        if new != doc:
            with open(path, "w", encoding="utf-8") as f:
                f.write(new)
    print(f"layout synced into {len(pages)} pages" + (f", {problems} problems" if problems else ""))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
