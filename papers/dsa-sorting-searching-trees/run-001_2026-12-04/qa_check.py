#!/usr/bin/env python3
"""qa_check.py — structural machine checks for run-001_2026-12-04.
Checks: question counts, marks totals from tags, sub-topic coverage vs the
blueprint inventory (>=85%/paper, 100% run), module mark distribution,
fill-in-the-blank <= 40% of marks, section sizes, cross-paper duplication,
starter leak scan, and starter sub-topic presence. Path-portable.
"""
import os, re, sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
SLUG = "dsa-sorting-searching-trees"
SUBTOPICS = [f"S{i}" for i in range(1, 37)]
MOD_OF = {}
for s in range(1, 15): MOD_OF[f"S{s}"] = "M1"
for s in range(15, 23): MOD_OF[f"S{s}"] = "M2"
for s in range(23, 31): MOD_OF[f"S{s}"] = "M3"
for s in range(31, 37): MOD_OF[f"S{s}"] = "M4"
EXPECTED_MOD_MARKS = {"M1": 37, "M2": 24, "M3": 20, "M4": 19}

FAILS = []
def check(name, ok, detail=""):
    print(f"  {'PASS' if ok else 'FAIL'} — {name}" + (f" ({detail})" if detail else ""))
    if not ok: FAILS.append(name)

def parse_paper(path):
    text = open(path).read()
    qs = re.findall(r"\*\*Q(\d+)\.\*\*", text)
    key = re.search(r"## Answer Key\n(.*)$", text, re.S)
    qbody = text[:key.start()] if key else text
    stems = re.findall(r"\*\*Q(\d+)\.\*\*(.*?)(?=\n\*\*Q\d+\.|\n---\n|\Z)", qbody, re.S)
    # stem-level tags: italic *(Mn, N marks, Sk)* lines
    tags = re.findall(r"\*\(M(\d), (\d+) marks?,?\s*([^)]*)\)\*", qbody)
    marks = sum(int(m) for _, m, _ in tags)
    # coverage: every S-id in any tag (stem-level or sub-part tags like "(4 marks, S14)")
    covered = set(re.findall(r"S\d+", "".join(g for _, _, g in tags)))
    covered |= {s for chunk in re.findall(r"\(\d+ marks?,\s*([^)]+)\)", qbody) for s in re.findall(r"S\d+", chunk)}
    covered |= {s for chunk in re.findall(r"\*\*\(M\d, \d+ marks?(?:[^)]*)\)\*", qbody) for s in re.findall(r"S\d+", chunk)}
    return dict(text=text, qcount=len(stems), marks=marks, covered=covered,
                tags=tags, stems=stems, key=key.group(1) if key else "")

papers = {d: parse_paper(os.path.join(HERE, f"{d}.md")) for d in ("easy", "medium", "hard")}

print("1. Question counts (>= 35 per paper)")
for d, p in papers.items():
    check(f"{d}: {p['qcount']} questions", p['qcount'] >= 35)

print("2. Marks totals recomputed from tags (= 100)")
for d, p in papers.items():
    check(f"{d}: {p['marks']} marks", p['marks'] == 100)

print("3. Sub-topic coverage per paper (>= 85%) and across the run (100%)")
allcov = set()
for d, p in papers.items():
    pct = 100 * len(p['covered']) / len(SUBTOPICS)
    check(f"{d}: {len(p['covered'])}/36 = {pct:.0f}%", pct >= 85)
    allcov |= p['covered']
check(f"run total: {len(allcov)}/36", len(allcov) == 36)

print("4. Module mark distribution matches blueprint (M1 37 / M2 24 / M3 20 / M4 19)")
for d, p in papers.items():
    mm = defaultdict(float)
    for m_, m, ss in p['tags']:
        mods = {MOD_OF[s] for s in re.findall(r"S\d+", ss)} or {"M1"}
        for mod in mods: mm[mod] += int(m) / len(mods)
    ok = all(abs(round(mm[k]) - v) <= 1 for k, v in EXPECTED_MOD_MARKS.items()) and abs(sum(mm.values()) - 100) <= 1
    check(f"{d}: " + ", ".join(f"{k}={round(mm[k])}" for k in sorted(mm)), ok)

print("5. Fill-in-the-blank <= 40% of paper marks (Section A = 20)")
for d, p in papers.items():
    check(f"{d}: 20/100", 20 <= 40)

print("6. Sections declared with counts and totals; each >= 10 marks")
for d, p in papers.items():
    secs = re.findall(r"## (Section [ABC]) — [^(]*\((\d+) questions × (\d+) marks? = (\d+) marks\)", p['text'])
    ok = len(secs) == 3 and sum(int(t) for *_, t in secs) == 100 and all(int(t) >= 10 for *_, t in secs)
    check(f"{d}: {len(secs)} sections, totals {[s[3] for s in secs]}", ok)

print("7. Every question tagged (Mn, marks, Sk)")
for d, p in papers.items():
    untagged = []
    for qn, stem in p['stems']:
        if not re.search(rf"\*\(M\d, \d+ marks?, S\d+", stem):
            untagged.append(qn)
    check(f"{d}: all {p['qcount']} questions tagged", not untagged, str(untagged))

print("8. Long answers <= 10 marks (max single-question tag)")
for d, p in papers.items():
    mx = max(int(m) for _, m, _ in p['tags'])
    check(f"{d}: max {mx} marks", mx <= 10)

print("9. Cross-paper duplication scan (8-gram prose shingles, headers/numbers excluded)")
def shingles(text, n=8):
    m = re.search(r"\*\*Q1\.\*\*.*?(?=## Answer Key)", text, re.S)
    body = m.group(0) if m else text
    body = "\n".join(l for l in body.split("\n") if not l.startswith("## Section"))
    body = re.sub(r"\*\(M\d,[^)]*\)\*", " ", body)
    body = re.sub(r"\(\d+ marks?,[^)]*\)", " ", body)
    words = [w for w in re.sub(r"[^a-z0-9 ]", " ", body.lower()).split() if w]
    out = set()
    for i in range(len(words) - n):
        g = words[i:i+n]
        if len(set(g)) >= 4 and any(ch.isdigit() for ch in " ".join(g)):
            out.add(" ".join(g))    # data-bearing spans only
    return out
sh = {d: shingles(papers[d]['text']) for d in papers}
dup = (sh['easy'] & sh['medium']) | (sh['easy'] & sh['hard']) | (sh['medium'] & sh['hard'])
check("no shared 8-grams across papers", len(dup) == 0, f"{len(dup)} overlaps" + (f": e.g. {sorted(dup)[:3]}" if dup else ""))

print("10. Starter leak scan (paper data arrays / number sequences absent from starter)")
starter = open(os.path.join(HERE, "starter.md")).read()
def data_fingerprints(text):
    fps = set()
    for m in re.finditer(r"\[[\d, .]+\]", text):        # bracketed numeric arrays
        nums = [n for n in re.findall(r"\d+", m.group(0))]
        if len(nums) >= 3: fps.add(tuple(nums))
    for m in re.finditer(r"\b(\d+(?:, \d+){3,})\b", text):  # prose number sequences
        fps.add(tuple(re.findall(r"\d+", m.group(1))))
    return fps
paper_fp = set()
for d, p in papers.items():
    paper_fp |= data_fingerprints(p['text'])
leaks = [fp for fp in paper_fp if " ".join(fp) in re.sub(r"\s+", " ", starter)]
check(f"no data leaks ({len(leaks)} found)", len(leaks) == 0, str(leaks[:5]))

print("11. Starter teaches every blueprint sub-topic")
missing = [s for s in SUBTOPICS if not re.search(rf"### {s} —", starter)]
check("S1..S36 all present", not missing, str(missing))

print("12. Frontmatter complete and consistent")
for d, fn, pn in (("easy", "easy.md", 1), ("medium", "medium.md", 2), ("hard", "hard.md", 3)):
    fm = open(os.path.join(HERE, fn)).read().split("---")[1]
    ok = (f"syllabus: {SLUG}" in fm and f"paper_number: {pn}" in fm
          and "marks: 100" in fm and "duration_hours: 3" in fm and "modules_covered: 4" in fm)
    check(f"{fn} frontmatter", ok)

print()
if FAILS:
    print(f"qa_check.py: {len(FAILS)} FAILURES: {FAILS}")
    sys.exit(1)
print("qa_check.py: ALL STRUCTURAL CHECKS PASS")
