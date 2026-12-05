#!/usr/bin/env python3
"""Media regression checks: every diagram a paper or guide references must exist,
be well-formed, and actually make it into the built site.

Two modes:
  python3 tool/check_media.py          # repo mode: papers/**.md and their image files
  python3 tool/check_media.py --site site   # site mode: built pages reference/render their images

Site mode exits non-zero if a page's source markdown contains figures the built page
fails to render (the inline-SVG regression), or if <img src> targets are missing.
"""
import glob, os, re, sys
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG_EXT = (".svg", ".png", ".jpg", ".jpeg", ".webp", ".gif")
MD_IMG = re.compile(r"!\[([^\]]*)\]\(([^)]+)\)")
HTML_IMG = re.compile(r'<img[^>]*\ssrc="([^"]+)"')
errors = []


def err(msg):
    errors.append(msg)


def check_repo():
    for mdir in sorted(glob.glob(os.path.join(ROOT, "papers", "**", "*"), recursive=True)):
        if not os.path.isdir(mdir):
            continue
        mds = sorted(glob.glob(os.path.join(mdir, "*.md")))
        if not mds:
            continue
        referenced = set()
        for md in mds:
            rel = os.path.relpath(md, ROOT)
            text = open(md, encoding="utf-8").read()
            for alt, src in MD_IMG.findall(text):
                referenced.add(os.path.basename(src))
                if not alt.strip():
                    err(f"{rel}: image {src} has empty alt text (needed for captions)")
                f = os.path.join(mdir, src)
                if not os.path.exists(f):
                    err(f"{rel}: image reference broken -> {src}")
                    continue
                if src.lower().endswith(".svg"):
                    try:
                        root = ET.parse(f).getroot()
                    except ET.ParseError as e:
                        err(f"{rel}: {src} is not valid XML ({e})")
                        continue
                    if not root.tag.endswith("svg"):
                        err(f"{rel}: {src} root element is not <svg>")
                    if root.find(".//{http://www.w3.org/2000/svg}script") is not None or root.find(".//script") is not None:
                        err(f"{rel}: {src} contains a <script> element (banned)")
                    if not root.get("viewBox"):
                        err(f"{rel}: {src} has no viewBox (will not scale on small screens)")
        # no orphans: every image shipped beside the mds must be referenced by one of them
        for f in sorted(glob.glob(os.path.join(mdir, "*"))):
            if f.lower().endswith(IMG_EXT) and os.path.basename(f) not in referenced:
                err(f"{os.path.relpath(mdir, ROOT)}: orphan image {os.path.basename(f)} (not referenced by any .md)")


def check_site(out):
    pages = sorted(glob.glob(os.path.join(out, "**", "*.html"), recursive=True))
    for page in pages:
        html = open(page, encoding="utf-8").read()
        for src in HTML_IMG.findall(html):
            if src.startswith(("http://", "https://", "data:")):
                continue
            f = os.path.normpath(os.path.join(os.path.dirname(page), src))
            if not os.path.exists(f):
                err(f"{os.path.relpath(page, out)}: <img> target missing -> {src}")
    # regression: a sample paper's answer key must survive into the built page (one hidden .ans per keyed question)
    for smd in sorted(glob.glob(os.path.join(ROOT, "papers", "*", "sample-paper", "*.md"))):
        slug = os.path.basename(os.path.dirname(os.path.dirname(smd)))
        page = os.path.join(out, slug, "sample.html")
        if not os.path.exists(page):
            err(f"site: missing built page {slug}/sample.html")
            continue
        text = open(smd, encoding="utf-8").read()
        n_key = len(re.findall(r"^- \*\*Q\d+\.\*\*", text, re.M))
        htm = open(page, encoding="utf-8").read()
        n_ans = htm.count('class="ans"')
        if n_key and n_ans < n_key:
            err(f"site: {slug}/sample.html embeds {n_ans} answers but the markdown answer key has {n_key} entries "
                f"(key entries must be list items: '- **Qn.** ...')")
        if re.search(r"^## Answer Key", text, re.M) and n_key == 0:
            err(f"site: {slug}/sample-paper answer key exists but no entries parse (entries must be '- **Qn.** ...')")
    # regression: a study guide whose markdown has figures must show them as inline <svg>
    for gmd in sorted(glob.glob(os.path.join(ROOT, "papers", "*", "study-guide", "*.md"))):
        slug = os.path.basename(os.path.dirname(os.path.dirname(gmd)))
        page = os.path.join(out, slug, "guide.html")
        if not os.path.exists(page):
            err(f"site: missing built page {slug}/guide.html")
            continue
        n_src = len(MD_IMG.findall(open(gmd, encoding="utf-8").read()))
        n_svg = open(page, encoding="utf-8").read().count("<svg")
        if n_svg < n_src:
            err(f"site: {slug}/guide.html renders {n_svg} inline <svg> but the markdown has {n_src} figures")


if __name__ == "__main__":
    if "--site" in sys.argv:
        check_site(sys.argv[sys.argv.index("--site") + 1])
    else:
        check_repo()
    for e in errors:
        print("ERROR:", e)
    print(f"media check: {'FAILED' if errors else 'OK'} ({len(errors)} problem(s))")
    sys.exit(1 if errors else 0)
