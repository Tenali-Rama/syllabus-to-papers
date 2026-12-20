#!/usr/bin/env python3
"""Build the GitHub Pages site into ./site (run from anywhere).

  python tool/build_site.py          # needs: pandoc, PyYAML, tool/node_modules (KaTeX)

Reads manifests/*.json, papers/**.md and papers/<slug>/meta.json, and writes the prototype
(Papers – prototype v8.html) as static pages filled with the real courses:

  index.html            the course list: search, tag rail, Continue, one row per course
  <slug>/index.html     the course: its tags and one row per paper
  <slug>/<run>/*.html   each paper (questions answered in place) and the study guide
"""
import html, json, os, re, shutil, subprocess, sys, glob
from urllib.parse import quote
import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import practice

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "site")
ASSETS = os.path.join(ROOT, "tool", "site")
# cache-buster: bumps automatically whenever a shipped asset changes, so browsers
# pick up new practice.js/style.css instead of serving their cached copy
ASSET_V = str(int(max(os.path.getmtime(os.path.join(ASSETS, f)) for f in ("style.css", "practice.js"))))
BRAND = "Papers"
KINDS = ["study", "easy", "medium", "hard"]
REPO_URL = "https://github.com/Tenali-Rama/syllabus-to-papers/blob/main"


def agent_links(source):
    """Invisible pointer from a built page to the repo file it was generated from.
    Humans see nothing (hidden element, no styling); agents reading the HTML get
    both an HTML comment and a fetchable anchor."""
    if not source:
        return ""
    gh = f"{REPO_URL}/{source}"
    return (f'<!-- agents: this page is generated from {source} in {REPO_URL} — read that file for the canonical source -->\n'
            f'<a rel="nofollow" href="{gh}" data-agent-source="{source}" hidden aria-hidden="true" tabindex="-1">source</a>')


def svg(path, size=22):
    """The prototype's line icons."""
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round">{path}</svg>')


SUN = svg('<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>')
MOON = svg('<path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/>')
BACK = svg('<path d="M15 5l-7 7 7 7"/>', 18)
FIND = svg('<circle cx="11" cy="11" r="7"/><path d="M21 21l-4.35-4.35"/>', 16)
X = svg('<path d="M18 6L6 18M6 6l12 12"/>', 14)

# Runs in <head>, before first paint: the saved theme, else the system's.
THEME_INIT_JS = """<script>try{var c=JSON.parse(localStorage.getItem('papers-cfg')||'{}').theme,t=localStorage.getItem('theme');
if(c==='dark'||(!c&&(t==='dark'||(!t&&matchMedia('(prefers-color-scheme:dark)').matches))))document.documentElement.dataset.mode='dark'}catch(e){}</script>"""


def page(title, rel, main, rail, crumbs=None, search=False, math=False, main_attrs="", extra_hd="", source=None):
    """One screen of the prototype: the header (brand and search on the course list, breadcrumbs elsewhere, always
    the theme toggle, plus any extra paper-page controls), then main beside its rail.
    crumbs = [(title, href), ...], "Papers" first, current page last.
    source = repo-relative path of the file this page was generated from (for agent_links)."""
    home = f"{rel}index.html"
    if crumbs:
        up = crumbs[-2]
        head = (f'<nav class="cr" aria-label="Breadcrumb"><a class="wm" href="{home}">{BRAND}</a><i>/</i>'
                + "".join(f'<a href="{h}">{html.escape(t)}</a><i>/</i>' for t, h in crumbs[1:-1])
                + f'<span aria-current="page">{html.escape(crumbs[-1][0])}</span></nav>'
                f'<a class="bk" href="{up[1]}">{BACK}<span>{html.escape(up[0])}</span></a>')
    else:
        head = f'<span class="wm">{BRAND}</span>'
        if search:
            head += (f'<div class="sw"><span class="si">{FIND}</span>'
                     f'<input class="search" id="q" type="search" placeholder="Search courses, papers and questions" aria-label="Search" autocomplete="off">'
                     f'<button class="sq" id="qc" type="button" aria-label="Clear search" hidden>{X}</button>'
                     f'<kbd class="sk">/</kbd><div class="sug" id="sug" hidden></div></div>')
    kx = f'\n<link rel="stylesheet" href="{rel}katex/katex.min.css">' if math else ""
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{THEME_INIT_JS}<title>{html.escape(title)}</title>
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Crect x='7' y='3' width='13' height='17' rx='2' fill='%233d82e6'/%3E%3Crect x='4' y='7' width='9' height='13' rx='2' fill='white' stroke='%233d82e6' stroke-width='1.6'/%3E%3C/svg%3E">
<link rel="preload" href="{rel}fonts/inter-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{rel}fonts/atkinson-hyperlegible-next-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{rel}style.css?v={ASSET_V}">{kx}
{agent_links(source)}</head><body>
<div class="wrap"><header class="hd">{head}{extra_hd}<button class="tg" id="tg" type="button" aria-label="Switch light or dark">{MOON}</button></header>
<div class="sp" id="sp" hidden><i></i></div>
<div class="cols"><main{main_attrs}>{main}</main><aside class="rail">{rail}</aside></div></div>
<script src="{rel}practice.js?v={ASSET_V}" defer></script></body></html>"""


def split_frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}, text
    try:
        return yaml.safe_load(m.group(1)) or {}, text[m.end():]
    except Exception:
        return {}, text[m.end():]


DETAILS = re.compile(r"^([ \t]*)<details><summary>(.*?)</summary>(.*)</details>[ \t]*$", re.M)

def open_details(md):
    """One-line <details> blocks are raw HTML to pandoc, so $maths$ inside them never gets parsed.
    Split the tags onto their own lines with blank lines between so the inner text is read as markdown."""
    return DETAILS.sub(lambda m: f"{m[1]}<details><summary>{m[2]}</summary>\n\n{m[1]}{m[3].strip()}\n\n{m[1]}</details>", md)

def md_to_html(md, hlb=True):
    fmt = "gfm+tex_math_dollars+smart+hard_line_breaks" if hlb else "gfm+tex_math_dollars+smart"
    r = subprocess.run(["pandoc", "-f", fmt, "-t", "html5", "--mathjax"],
                       input=open_details(md), capture_output=True, text=True, check=True)
    return r.stdout

def render_math(h, where):
    """Pre-render every formula with KaTeX; a formula KaTeX rejects fails the build."""
    r = subprocess.run(["node", os.path.join(ROOT, "tool", "render_math.mjs")], input=h, capture_output=True, text=True)
    info = json.loads(r.stderr.strip().splitlines()[-1]) if r.stderr.strip() else {"rendered": 0, "failed": []}
    if r.returncode != 0 or 'class="math' in r.stdout:
        sys.exit(f"MATH FAILED in {where}:\n  " + "\n  ".join(info.get("failed", ["unknown error"])))
    return r.stdout, info["rendered"]

def pretty(slug):
    return slug.replace("-", " ").title()

def count_questions(md):
    return len(re.findall(r"\(M\d+,\s*\d+", md))


QDIV = re.compile(r'<div class="q"[^>]*>')

def question_texts(doc):
    """Plain-text snippets of each question, in page order; practice.js anchors them as #q0, #q1, ..."""
    out = []
    for chunk in QDIV.split(doc)[1:]:
        chunk = chunk.split('<div class="sheet"')[0]
        t = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", chunk)).strip()
        if t:
            out.append(t[:200])
    return out

def difficulty_label(d):
    return {"easy": "Easy", "medium": "Medium", "hard": "Hard", "study": "Study guide"}[d]

def course_tags(slug):
    """Tags belong to the course, not the run: papers/<slug>/meta.json (rules in AGENTS.md, checked by validate.py)."""
    rel = os.path.join("papers", slug, "meta.json")
    p = os.path.join(ROOT, rel)
    if not os.path.exists(p):
        sys.exit(f"missing {rel}: every course has a tags file (see AGENTS.md, 'Course tags')")
    with open(p, encoding="utf-8") as f:
        tags = json.load(f).get("tags")
    if not isinstance(tags, list) or not tags or not all(isinstance(t, str) and t for t in tags):
        sys.exit(f"{rel}: 'tags' must be a non-empty list of strings")
    return tags

def tag_list(tags, href=None):
    """The prototype's tag list. tags = the course's tag names, or {tag: courses carrying it} for the course list.
    With href (a format string taking the url-encoded tag) the tags link to the course list filtered by that tag."""
    names = sorted(tags) if isinstance(tags, dict) else tags
    if href:
        return '<div class="tl">' + "".join(f'<a href="{href.format(quote(t))}">{html.escape(t)}</a>' for t in names) + "</div>"
    return '<div class="tl">' + "".join(
        f'<button type="button" data-t="{html.escape(t, quote=True)}">{html.escape(t)} <em>{tags[t]}</em></button>' for t in names) + "</div>"

def k_file(k):
    return {"study": "starter.html"}.get(k, f"{k}.html")


def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    for f in ("style.css", "practice.js"):
        shutil.copy(os.path.join(ASSETS, f), OUT)
    kdist = os.path.join(ROOT, "tool", "node_modules", "katex", "dist")
    if not os.path.isdir(kdist):
        sys.exit("katex missing: run `npm install --prefix tool` first")
    os.makedirs(os.path.join(OUT, "fonts"))       # Inter for the interface, Atkinson Hyperlegible Next for reading surfaces
    for pkg, faces in (("inter", ("inter",)), ("atkinson-hyperlegible-next", ("atkinson-hyperlegible-next",))):
        fdir = os.path.join(ROOT, "tool", "node_modules", "@fontsource-variable", pkg, "files")
        for face in faces:
            for style in ("normal", "italic"):
                shutil.copy(os.path.join(fdir, f"{face}-latin-wght-{style}.woff2"), os.path.join(OUT, "fonts"))
    os.makedirs(os.path.join(OUT, "katex"))
    shutil.copy(os.path.join(kdist, "katex.min.css"), os.path.join(OUT, "katex"))
    shutil.copytree(os.path.join(kdist, "fonts"), os.path.join(OUT, "katex", "fonts"))
    open(os.path.join(OUT, ".nojekyll"), "w").close()

    runs = []
    for mf in sorted(glob.glob(os.path.join(ROOT, "manifests", "*.json"))):
        m = json.load(open(mf))
        d = os.path.join(ROOT, "papers", m["syllabus"], m["run"])
        if not os.path.isdir(d):
            continue
        m["dir"], m["title"] = d, pretty(m["syllabus"])
        runs.append(m)

    # ---- standalone study guides (papers/<slug>/study-guide/), including courses with no run yet ----
    guides = {}
    for gpath in sorted(glob.glob(os.path.join(ROOT, "papers", "*", "study-guide", "*.md"))):
        slug = os.path.basename(os.path.dirname(os.path.dirname(gpath)))
        guides.setdefault(slug, gpath)
    raw_guides = {}          # self-contained HTML guides: copied to the site byte-for-byte, no conversion
    for gpath in sorted(glob.glob(os.path.join(ROOT, "papers", "*", "study-guide", "*.html"))):
        slug = os.path.basename(os.path.dirname(os.path.dirname(gpath)))
        raw_guides.setdefault(slug, gpath)
    samples = {}
    sample_labels = {}       # slug -> (h1 label, short label); overridable per course via sample.md frontmatter
    for spath in sorted(glob.glob(os.path.join(ROOT, "papers", "*", "sample-paper", "*.md"))):
        slug = os.path.basename(os.path.dirname(os.path.dirname(spath)))
        samples.setdefault(slug, spath)
        fm = split_frontmatter(open(spath, encoding="utf-8").read())[0]
        if fm.get("paper_label"):
            sample_labels[slug] = (str(fm["paper_label"]), str(fm.get("paper_label_short", fm["paper_label"])))

    files = {"study": "starter.md", "easy": "easy.md", "medium": "medium.md", "hard": "hard.md"}
    for m in runs:
        for kind, fn in files.items():
            src = os.path.join(m["dir"], fn)
            if not os.path.exists(src):
                continue
            _, body = split_frontmatter(open(src, encoding="utf-8").read())
            h1 = re.search(r"^#\s+(.+)$", body, re.M)
            if kind != "study":
                m["title"] = re.sub(r"\s+[—-]\s+End-Semester Examination.*$", "", h1.group(1).strip() if h1 else m["title"])
            m.setdefault("pages", {})[kind] = {"body": body, "nq": len(re.findall(r"^### S\d+", body, re.M)) if kind == "study" else count_questions(body)}
        m["title"] = m["title"].replace(" — ", ": ")   # copy gate 19 (no dashes in page copy)

    # ---- paper + study pages ----
    total_math = 0
    search_papers, search_questions = [], []
    # ---- exam timer widgets (shared: paper pages, study pages, standalone guides, sample papers) ----
    clock = svg('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 3"/>', 16)
    TM_HD = (f'<button class="tmb" id="tmb" type="button" aria-label="Exam timer">{clock}<span hidden>Timer</span></button>'
             f'<span class="tset" id="tset" hidden><input id="tmin" type="text" inputmode="numeric" placeholder="Minutes, e.g. 90" aria-label="Timer minutes">'
             f'<button type="button" id="tgo">Start</button></span>')
    chips = "".join(f'<button type="button" data-min="{m}">{m}m</button>' for m in (15, 25, 45, 60, 90))
    TM_SHEET = ('<div class="tpop" id="tsheet" hidden>'
                '<div class="tphead"><span class="tptitle">Exam timer</span>'
                '<button type="button" class="tclose" id="tclose" aria-label="Close timer">\u00d7</button></div>'
                '<div class="tprun" id="trunrow" hidden>'
                '<div class="tclock" id="tclock">0:00</div>'
                '<div class="tstat" id="tstat"></div>'
                '<div class="tbar"><i id="tbarfill"></i></div>'
                '<div class="tbtns">'
                '<button type="button" id="tpause" hidden>Pause</button>'
                '<button type="button" id="tresume" class="primary" hidden>Resume</button>'
                '<button type="button" id="tedit" hidden>Edit</button>'
                '<button type="button" id="treset" class="danger" hidden>Reset</button></div></div>'
                '<div class="tpnew" id="tnewrow" hidden>'
                '<div class="tpchips" id="tpchips">' + chips + '</div>'
                '<div class="trow"><input id="tmin2" type="text" inputmode="numeric" placeholder="Custom minutes" aria-label="New timer minutes">'
                '<button type="button" id="tgo2" class="primary">Start</button></div></div>'
                '<div id="thist" hidden><h4>History</h4><div id="thistbody"></div></div>'
                '</div>')
    for m in runs:
        pages = m.get("pages", {})
        os.makedirs(os.path.join(OUT, m["syllabus"], m["run"]), exist_ok=True)
        for kind in KINDS:
            if kind not in pages:
                continue
            p, rel, label = pages[kind], "../" * 2, difficulty_label(kind)
            where = f'{m["syllabus"]}/{m["run"]}/{k_file(kind)}'
            tm_hd = TM_HD
            tm_sheet = TM_SHEET
            if kind == "study":
                body = re.sub(r"^#[^\n]*\n", "", p["body"], count=1)       # the page's own title is "Study guide"
                body = "\n".join(l for l in body.splitlines()              # drop closing meta-instructions; the site
                                 if "does not appear in the exam papers" not in l)   # already links the next paper
                h, toc = practice.study_toc(practice.tag_study_html(md_to_html(body)))
                nxt = next((k for k in ["easy", "medium", "hard"] if k in pages), None)
                nx = f'<a class="nx" href="{k_file(nxt)}"><span>Next: the {difficulty_label(nxt)} paper</span><span>\u203a</span></a>' if nxt else ""
                main_html = f'<article class="note"><h1>Study guide</h1>{h}{nx}</article>' + tm_sheet
                attrs = ' data-kind="study"'
                rail = ('<section><h3>In this guide</h3><div class="toc">'
                        + "".join(f'<a href="#h{i}" data-h="{i}">{t}</a>' for i, t in enumerate(toc)) + "</div></section>")
                cards = svg('<rect x="8" y="3" width="13" height="17" rx="2"/><path d="M4 7v12a2 2 0 0 0 2 2h9"/>', 17)
                extra_hd = (tm_hd
                            + f'<button class="stb" id="stb" type="button" aria-label="Story mode: swipe through the guide one card at a time" title="Story mode">{cards}<span hidden>Cards</span></button>'
                            + '<span class="rd" id="rd">0%</span>')
            else:
                head_md, key_md = practice.split_key(p["body"])
                meta, table, questions = practice.front_matter(head_md)
                q_md, st = practice.transform(questions, key_md)
                p["nq"] = st["n"]
                front = (f'<p class="sub">{html.escape(meta)}</p>' if meta else "") + f'<details class="front"><summary>Instructions</summary>\n\n{practice.instructions_md(table)}\n\n</details>'
                cells = "".join(f'<button type="button" data-j="{i}" aria-label="Question {l}">{l}</button>' for i, l in enumerate(st["labels"]))
                counted = f'Questions \u00b7 0/{st["n"]} answered'
                bar = f'<div class="pb" role="progressbar" aria-label="Questions answered" aria-valuemin="0" aria-valuemax="{st["n"]}" aria-valuenow="0"><i></i></div>'
                ring = ('<svg class="ring" viewBox="0 0 44 44" aria-hidden="true"><circle class="rt" cx="22" cy="22" r="19"/>'
                        '<circle class="rf" cx="22" cy="22" r="19" pathLength="100" stroke-dasharray="0 100"/></svg>')
                main_html = ('<h1>Question Paper</h1>' + md_to_html(front + chr(10) + chr(10) + q_md) +
                             '<button type="button" class="rs" data-r="1" hidden>Reset this paper</button>'
                             f'<button type="button" class="fab" data-g="1" aria-label="Question list, 0 of {st["n"]} answered">{ring}<span>0/{st["n"]}</span></button>'
                             f'<div class="sheet qsheet" hidden><div class="scrim" data-g="0"></div><div class="panel"><h3>{counted}</h3>{bar}<div class="gr">{cells}</div></div></div>'
                             + tm_sheet)
                attrs = f' data-kind="paper" data-course="{html.escape(m["title"], quote=True)}" data-paper="{label}"'
                rail = f'<section><h3>{counted}</h3>{bar}<div class="gr">{cells}</div></section>'
                extra_hd = tm_hd
            body_html, n_math = render_math(main_html, where)
            total_math += n_math
            url = f'{m["syllabus"]}/{m["run"]}/{k_file(kind)}'
            search_papers.append({"c": m["title"], "t": label, "r": f'{m["date"]} \u00b7 {m["run"]}', "u": url,
                                  "src": f'papers/{m["syllabus"]}/{m["run"]}/{files[kind]}',
                                  "s": (m["title"] + " " + label + " " + m["date"]).lower()})
            for i, t in enumerate(question_texts(body_html) if kind != "study" else []):
                search_questions.append({"t": t, "c": m["title"], "p": label, "u": f"{url}#q{i}",
                                         "s": (t + " " + m["title"] + " " + label).lower()})
            doc = page(f'{m["title"]}, {label}', rel, body_html, rail, math=True, main_attrs=attrs, extra_hd=extra_hd,
                       crumbs=[(BRAND, f"{rel}index.html"), (m["title"], "../index.html"), (label, None)],
                       source=f'papers/{m["syllabus"]}/{m["run"]}/{files[kind]}')
            with open(os.path.join(OUT, m["syllabus"], m["run"], k_file(kind)), "w", encoding="utf-8") as f:
                f.write(doc)

    # ---- raw (verbatim) HTML guides: copied unchanged, own styling/JS (flashcards, quizzes) travels with them ----
    for slug, gpath in sorted(raw_guides.items()):
        if slug in guides:
            continue                      # a converted Markdown guide takes precedence
        title = pretty(slug)
        gdir = os.path.join(OUT, slug)
        os.makedirs(gdir, exist_ok=True)
        shutil.copy(gpath, os.path.join(gdir, "guide.html"))
        doc_src = open(gpath, encoding="utf-8").read()
        m = re.search(r"<title>([^<]+)</title>", doc_src)
        label = m.group(1).strip() if m else "Study guide"
        search_papers.append({"c": title, "t": "Study guide", "r": "study guide", "u": f"{slug}/guide.html",
                              "src": f'papers/{slug}/study-guide/{os.path.basename(gpath)}',
                              "s": (title + " study guide " + label).lower()})

    # ---- standalone study-guide pages ----
    GUIDE_HEAD = re.compile(r"^<!--[^>]*-->\n+#[^\n]*\n+(?:>[^\n]*\n+)*")   # repo header comment, H1, "Source:" blockquote(s)
    def inline_svgs(h, slug):
        """Embed the study-guide's SVG diagrams directly into the page (they always render) as figures with captions."""
        def rep(m):
            f = os.path.join(ROOT, "papers", slug, "study-guide", os.path.basename(m.group(1)))
            if not os.path.exists(f):
                return m.group(0)
            svgtxt = re.sub(r"<\?xml[^>]*\?>\s*", "", open(f, encoding="utf-8").read())
            alt = (m.group(2) or "").strip()
            cap = f"<figcaption>{html.escape(alt)}</figcaption>" if alt else ""
            return f'<figure class="fig">{svgtxt}{cap}</figure>'
        return re.sub(r'<img src="([^"]+\.svg)"(?:[^>]*?alt="([^"]*)")?[^>]*>', rep, h)
    def callouts(h):
        """Classify guide blockquotes so CSS can colour them: star = HIGH-YIELD, warning sign = warning."""
        def cls(m):
            body = m.group(1)
            if re.match(r'\s*<p>\s*(⭐|🌟)', body):
                kind = "hy"
            elif re.match(r'\s*<p>\s*(⚠|🚫)', body):
                kind = "warn"
            else:
                return m.group(0)
            return f'<blockquote class="{kind}">{body}</blockquote>'
        return re.sub(r'<blockquote>(\s*<p>.*?)</blockquote>', cls, h, flags=re.S)
    def unwrap_figs(h):
        """A figure is block-level: unwrap the <p> pandoc wraps around it (invalid HTML, odd gaps)."""
        return re.sub(r'<p>(<figure class="fig">.*?</figure>)</p>', r'\1', h, flags=re.S)
    cards = svg('<rect x="8" y="3" width="13" height="17" rx="2"/><path d="M4 7v12a2 2 0 0 0 2 2h9"/>', 17)
    guide_extras = (f'<button class="stb" id="stb" type="button" aria-label="Story mode: swipe through the guide one card at a time" title="Story mode">{cards}<span hidden>Cards</span></button>'
                    + '<span class="rd" id="rd">0%</span>')
    guide_html = {}
    for slug, gpath in sorted(guides.items()):
        title = pretty(slug)
        gdir = os.path.join(OUT, slug)
        os.makedirs(gdir, exist_ok=True)
        for f in glob.glob(os.path.join(ROOT, "papers", slug, "study-guide", "*.svg")):
            shutil.copy(f, gdir)
        body = GUIDE_HEAD.sub("", open(gpath, encoding="utf-8").read().lstrip())
        h, toc = practice.study_toc(practice.tag_study_html(md_to_html(body, hlb=False)))
        h = inline_svgs(h, slug)
        h = callouts(h)
        h = unwrap_figs(h)
        s_lab = sample_labels.get(slug, ("professor\u2019s sample paper", "professor\u2019s sample"))
        nx = f'<a class="nx" href="sample.html"><span>Next: the {s_lab[0]}</span><span>\u203a</span></a>' if slug in samples else ""
        main_html = f'<article class="note"><h1>Study guide</h1>{h}{nx}</article>{TM_SHEET}'
        rail = ('<section><h3>In this guide</h3><div class="toc">'
                + "".join(f'<a href="#h{i}" data-h="{i}">{t}</a>' for i, t in enumerate(toc)) + "</div></section>")
        body_html, n_math = render_math(main_html, f"{slug}/study-guide")
        total_math += n_math
        doc = page(f"{title}, Study guide", "../", body_html, rail, math=True, main_attrs=' data-kind="study"',
                   extra_hd=TM_HD + guide_extras,
                   crumbs=[(BRAND, "../index.html"), (title, "index.html"), ("Study guide", None)],
                   source=f'papers/{slug}/study-guide/{os.path.basename(gpath)}')
        with open(os.path.join(gdir, "guide.html"), "w", encoding="utf-8") as f:
            f.write(doc)
        guide_html[slug] = True
        search_papers.append({"c": title, "t": "Study guide", "r": "study guide", "u": f"{slug}/guide.html",
                              "src": f'papers/{slug}/study-guide/{os.path.basename(gpath)}',
                              "s": (title + " study guide").lower()})

    # ---- professor's sample papers (papers/<slug>/sample-paper/), rendered like a question paper ----
    sample_stats = {}
    for slug, spath in sorted(samples.items()):
        title = pretty(slug)
        h1_lab, s_lab = sample_labels.get(slug, ("Professor\u2019s Sample Paper", "professor\u2019s sample"))
        _, body = split_frontmatter(open(spath, encoding="utf-8").read())
        head_md, key_md = practice.split_key(body)
        meta, table, questions = practice.front_matter(head_md)
        q_md, st = practice.transform(questions, key_md)
        sample_stats[slug] = st["n"]
        front = (f'<p class="sub">{html.escape(meta)}</p>' if meta else "") + \
                (f'<details class="front"><summary>Instructions</summary>\n\n{practice.instructions_md(table)}\n\n</details>' if table else "")
        cells = "".join(f'<button type="button" data-j="{i}" aria-label="Question {l}">{l}</button>' for i, l in enumerate(st["labels"]))
        counted = f'Questions \u00b7 0/{st["n"]} answered'
        bar = f'<div class="pb" role="progressbar" aria-label="Questions answered" aria-valuemin="0" aria-valuemax="{st["n"]}" aria-valuenow="0"><i></i></div>'
        ring = ('<svg class="ring" viewBox="0 0 44 44" aria-hidden="true"><circle class="rt" cx="22" cy="22" r="19"/>'
                '<circle class="rf" cx="22" cy="22" r="19" pathLength="100" stroke-dasharray="0 100"/></svg>')
        # raster diagrams: block-level figures with captions, like the guide figures
        q_html = re.sub(r'<p><img src="([^"]+\.png)"[^>]*?alt="([^"]*)"[^>]*/?>\s*</p>',
                        lambda m: f'<figure class="fig"><img src="{m.group(1)}" alt="{html.escape(m.group(2))}">'
                                  f'<figcaption>{html.escape(m.group(2))}</figcaption></figure>',
                        md_to_html(front + "\n\n" + q_md, hlb=False))
        main_html = (f'<h1>{h1_lab}</h1>' + q_html +
                     '<button type="button" class="rs" data-r="1" hidden>Reset this paper</button>'
                     f'<button type="button" class="fab" data-g="1" aria-label="Question list, 0 of {st["n"]} answered">{ring}<span>0/{st["n"]}</span></button>'
                     f'<div class="sheet qsheet" hidden><div class="scrim" data-g="0"></div><div class="panel"><h3>{counted}</h3>{bar}<div class="gr">{cells}</div></div></div>'
                     + TM_SHEET)
        rail = f'<section><h3>{counted}</h3>{bar}<div class="gr">{cells}</div></section>'
        body_html, n_math = render_math(main_html, f"{slug}/sample")
        total_math += n_math
        doc = page(f"{title}, {h1_lab}", "../", body_html, rail, math=True,
                   main_attrs=f' data-kind="paper" data-course="{html.escape(title, quote=True)}" data-paper="{html.escape(h1_lab, quote=True)}"',
                   extra_hd=TM_HD,
                   crumbs=[(BRAND, "../index.html"), (title, "index.html"), (s_lab.capitalize(), None)],
                   source=f'papers/{slug}/sample-paper/{os.path.basename(spath)}')
        os.makedirs(os.path.join(OUT, slug), exist_ok=True)
        for f in glob.glob(os.path.join(ROOT, "papers", slug, "sample-paper", "*.png")):
            shutil.copy(f, os.path.join(OUT, slug))
        with open(os.path.join(OUT, slug, "sample.html"), "w", encoding="utf-8") as f:
            f.write(doc)
        search_papers.append({"c": title, "t": s_lab.capitalize(), "r": s_lab, "u": f"{slug}/sample.html",
                              "src": f'papers/{slug}/sample-paper/{os.path.basename(spath)}',
                              "s": (title + " " + s_lab + " sample paper").lower()})

    # ---- course pages + course list ----
    by_slug = {}
    for m in runs:
        by_slug.setdefault(m["syllabus"], []).append(m)
    for slug in list(guides) + list(raw_guides):
        by_slug.setdefault(slug, [])
    courses = []
    for slug, rs in by_slug.items():
        rs.sort(key=lambda r: (r["date"], r["run"]), reverse=True)
        courses.append((slug, rs))
    home_rows, tag_n, course_index = [], {}, []
    for slug, rs in sorted(courses, key=lambda c: (c[1][0]["title"] if c[1] else pretty(c[0])).casefold()):
        latest, older = (rs[0], rs[1:]) if rs else (None, [])
        title, tags = (latest["title"] if latest else pretty(slug)), course_tags(slug)
        for t in tags:
            tag_n[t] = tag_n.get(t, 0) + 1
        course_index.append({"t": title, "g": " \u00b7 ".join(tags), "u": f"{slug}/index.html",
                             "src": f"syllabi/{slug}.md",
                             "s": (title + " " + " ".join(tags)).lower()})

        def rows_of(run, note=""):
            out = ""
            for k in KINDS:
                if k in run["pages"]:
                    n = run["pages"][k]["nq"]
                    right = "Read this first" if k == "study" else f'{n} question{"s" if n != 1 else ""}'
                    out += (f'<a class="row" href="{run["run"]}/{k_file(k)}"><span><b>{difficulty_label(k)}</b>'
                            + (f'<small>{note}</small>' if note else "") + f'</span><span class="r">{right}</span></a>')
            return out

        earlier = ""
        if older:
            earlier = '<div class="lab">Earlier runs</div><div class="rows">' + "".join(
                rows_of(r, f'Run {int(r["run"].split("_")[0][4:])} \u00b7 {r["date"]}') for r in older) + "</div>"
        guide_block = (f'<div class="lab">Guide</div><div class="rows">'
                       f'<a class="row" href="guide.html"><span><b>Study guide</b></span><span class="r">Interactive</span></a>'
                       f'</div>') if slug in guides or slug in raw_guides else ""
        _sh = sample_labels.get(slug, ("", "professor\u2019s sample"))[1]
        sample_row = (f'<a class="row" href="sample.html"><span><b>{_sh.capitalize()}</b></span>'
                      f'<span class="r">{sample_stats[slug]} questions \u00b7 with answers</span></a>') if slug in sample_stats else ""
        if latest:
            papers_block = f'<div class="rows">{sample_row}{rows_of(latest)}</div>'
        else:
            tail = '<div class="sub">Generated papers appear here when a run is produced.</div>' if sample_row else \
                   '<p class="sub">No papers yet \u2014 the study guide is up; papers appear here when a run is generated.</p>'
            papers_block = f'<div class="rows">{sample_row}</div>{tail}' if sample_row else tail
        main_html = (f'<h1>{html.escape(title)}</h1><div class="inl">{tag_list(sorted(tags), "../index.html#tag={}")}</div>'
                     f'{guide_block}<div class="lab">Papers</div>{papers_block}{earlier}')
        doc = page(title, "../", main_html, f'<section><h3>Tags</h3>{tag_list(sorted(tags), "../index.html#tag={}")}</section>',
                   crumbs=[(BRAND, "../index.html"), (title, None)], source=f"syllabi/{slug}.md")
        with open(os.path.join(OUT, slug, "index.html"), "w", encoding="utf-8") as f:
            f.write(doc)

        n_q = sum(latest["pages"][k]["nq"] for k in latest["pages"] if k != "study") if latest else 0
        if not latest:
            right = f"Study guide \u00b7 {_sh.capitalize()}" if slug in sample_stats else "Study guide"
        else:
            right = f'{n_q + sample_stats.get(slug, 0)} question{"s" if (n_q + sample_stats.get(slug, 0)) != 1 else ""}'
        home_rows.append(f'<a class="row" data-c="{slug}" data-n="{html.escape(title, quote=True)}" data-s="{html.escape((title + " " + " ".join(tags)).lower(), quote=True)}" href="{slug}/index.html">'
                         f'<span><b>{html.escape(title)}</b><small>{html.escape(" \u00b7 ".join("#" + t for t in tags))}</small></span><span class="r">{right}</span></a>')

    main_html = (f'<div id="nav" hidden><div class="lab">Continue</div><div class="rows"><a class="row" href="#">'
                 f'<span><b></b><small></small></span><span class="r"></span></a></div></div>'
                 f'<h1 class="lab" id="cl">Courses</h1><div class="rows" id="lst">{"".join(home_rows)}</div>'
                 '<p class="sub" id="none" hidden>Nothing matches. Try a course name or tag.</p>'
                 f'<p class="sub repo"><a href="{REPO_URL.rsplit("/", 2)[0]}/tree/main" rel="noopener">Source on GitHub</a></p>')
    rail = f'<section><h3>Tags</h3>{tag_list(tag_n, None)}</section>'
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:   # the home search's suggestions
        f.write(page(BRAND, "", main_html, rail, search=True, source="registry.md"))
    with open(os.path.join(OUT, "search-index.json"), "w", encoding="utf-8") as f:   # the home search's suggestions
        json.dump({"courses": course_index, "papers": search_papers, "questions": search_questions}, f, ensure_ascii=False)
    # llms.txt: the standard file AI agents fetch first — points at the repo and maps every page to its source file
    llms = ["# Papers", "",
            f"Source repository: {REPO_URL.rsplit('/', 2)[0]}/tree/main",
            "Every page is generated from a file in that repo; the repo file is the canonical source.",
            "Each page also carries an HTML comment (`agents:`) and a hidden anchor (`data-agent-source`) "
            "linking to its source file.", "",
            "## Pages",
            "- Home: generated from registry.md"]
    llms += [f'- [{e["t"]} \u2014 {e["c"]}]({e["u"]}): generated from {e["src"]}'
             for e in sorted(search_papers, key=lambda e: e["u"])]
    llms += [f'- [{e["t"]}]({e["u"]}): course page, generated from {e["src"]}' for e in sorted(course_index, key=lambda e: e["u"])]
    with open(os.path.join(OUT, "llms.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(llms) + "\n")
    print(f"built {sum(len(r['pages']) for r in runs)} pages across {len(courses)} courses, {total_math} formulas rendered by KaTeX -> {OUT}")


if __name__ == "__main__":
    main()
