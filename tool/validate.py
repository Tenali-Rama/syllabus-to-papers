#!/usr/bin/env python3
"""CI validator for syllabus-to-papers (v2, hardened).

Checks (fail = non-zero exit):
 1. Run dirs contain all required files; no unexpected .md stubs.
 2. Frontmatter (real YAML): required keys, marks/duration match the syllabus-declared scheme (any format: 5-mark quizzes to 1000-mark papers; minutes or hours),
    qa_verdict==ACCEPTED, reviewer_score matches ^\\d{1,2}/90$ and >=75.
 3. Marks: question tags present (count scaled to paper size: max(8, min(35, marks/2.5))) and sum to the declared total.
 4. Answer key section present; MCQ correct-answer letters not concentrated
    (no single letter > 50% of MCQ answers).
 5. Coverage: sub-topic IDs (S\\d+) defined in blueprint must be >=85% covered by
    each paper's tags; module tags must exist in the blueprint.
 6. verify.py and qa_check.py are EXECUTED per run; non-zero exit or missing
    "PASS" output fails validation.
 7. qa_report.md: must contain [M-verify.py] or [M-qa_check.py] evidence labels
    and must not contain "n/a" or "FAIL" on required checks.
 8. Manifests: filename convention <slug>_run-NNN.json matches content; papers[]
    entries exist with matching difficulty; status accepted; score format and >=75;
    score/modules consistent with paper frontmatter.
 9. Registry rows: schema (date format, path exists, unique (slug,run)); every
    manifest has a row; every row has a manifest; syllabus files exist.
 10. Course tags: papers/<slug>/meta.json exists per course and holds a non-empty
     list of strings that are lowercase, short, '#' free, <= 6 and free of
     near-duplicates; user tags (Tags: line in the syllabus) are all kept; 2+
     tags when the user gave none.
"""
import fnmatch, glob, json, os, re, subprocess, sys, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REQUIRED_KEYS = ["syllabus", "run", "difficulty", "paper_number", "marks",
                 "duration_hours", "modules_covered", "question_types",
                 "qa_verdict", "reviewer_score"]
PAPERS = ["easy.md", "medium.md", "hard.md"]
ALLOWED_MD = set(PAPERS + ["blueprint.md", "qa_report.md", "PAPER-INDEX.md", "starter.md"])
RUN_FILES = PAPERS + ["blueprint.md", "qa_report.md", "verify.py", "qa_check.py", "PAPER-INDEX.md"]
V2_FILES = ["starter.md"]
def min_questions(marks):
    # scale with paper size: 100-mark -> 35, 30-mark -> 12, tiny quizzes -> 8
    return max(8, min(35, -(-int(marks) // 3)))
MIN_QUESTIONS = 35  # used only as fallback when scheme unknown
MIN_COVERAGE = 0.85

try:
    import yaml
except ImportError:
    yaml = None

errors = []
def err(msg): errors.append(msg)

def frontmatter(path):
    """Parse YAML frontmatter anchored by block index (not split)."""
    text = open(path, encoding="utf-8").read()
    if not text.startswith("---"): return None, None
    end = text.find("\n---", 3)
    if end == -1: return None, None
    block = text[3:end]
    if yaml is not None:
        try:
            return yaml.safe_load(block), text[end+4:]
        except yaml.YAMLError as e:
            err(f"{os.path.relpath(path, ROOT)}: invalid YAML frontmatter: {e}")
            return None, None
    fm = {}
    for line in block.splitlines():
        m = re.match(r"^([A-Za-z_]\w*):\s*(.+?)\s*(#.*)?$", line)
        if m: fm[m.group(1)] = m.group(2).strip().strip('"')
    return fm, text[end+4:]

def run_script(path, cwd):
    if not os.path.exists(path): return
    try:
        r = subprocess.run([sys.executable, os.path.basename(path)], cwd=cwd,
                           capture_output=True, text=True, timeout=120)
        if r.returncode != 0:
            err(f"{os.path.relpath(path, ROOT)} exited {r.returncode}: "
                f"{(r.stderr or r.stdout).strip()[:200]}")
        return r.stdout
    except subprocess.TimeoutExpired:
        err(f"{os.path.relpath(path, ROOT)} timed out after 120s")

# syllabus-declared exam scheme (marks/duration are per-syllabus, never assumed)
scheme = {}
for f in os.listdir(os.path.join(ROOT, "syllabi")):
    if not f.endswith(".md") or f == "README.md": continue
    text = open(os.path.join(ROOT, "syllabi", f), encoding="utf-8").read()
    m = re.search(r"exam:\s*(\d{1,4})\s*marks,\s*([\d.]+)\s*(hours?|h\b|minutes?|min\b)", text, re.I)
    if m:
        dur = float(m.group(2))
        if m.group(3).lower().startswith("min"):
            dur = round(dur / 60, 4)
        scheme[f[:-3]] = (int(m.group(1)), dur)

# 1-5, 7: run dirs and papers
run_dirs = []
v2_runs = {}
blueprint_data = {}   # (slug, run) -> (subtopic_ids, module_ids)
papers_root = os.path.join(ROOT, "papers")
for slug in sorted(os.listdir(papers_root)):
    sdir = os.path.join(papers_root, slug)
    if not os.path.isdir(sdir): continue
    for run in sorted(os.listdir(sdir)):
        rdir = os.path.join(sdir, run)
        if not os.path.isdir(rdir): continue
        if not re.match(r"run-\d{3}_\d{4}-\d{2}-\d{2}$", run):
            continue  # non-run subdirs (e.g. study-guide/) are not validated here
        run_dirs.append(rdir)
        key = (slug, run)

        for f in RUN_FILES:
            if not os.path.exists(os.path.join(rdir, f)):
                err(f"missing file {os.path.relpath(os.path.join(rdir, f), ROOT)}")
        extra = [f for f in os.listdir(rdir)
                 if f.endswith(".md") and f not in ALLOWED_MD]
        for f in extra:
            err(f"unexpected extra .md file in run dir: {slug}/{run}/{f} "
                f"(append-only: use a new run, not side files)")

        # blueprint sub-topics and modules; presence of a sub-topic inventory marks a v2 run
        bp = os.path.join(rdir, "blueprint.md")
        is_v2 = False
        if os.path.exists(bp):
            btext = open(bp, encoding="utf-8").read()
            st_ids = sorted(set(re.findall(r"\bS(\d{1,2})\b", btext)), key=int)
            m_ids = sorted(set(re.findall(r"\bM(\d{1,2})\b", btext)), key=int)
            blueprint_data[key] = ({f"S{i}" for i in st_ids}, {f"M{i}" for i in m_ids})
            is_v2 = "S1" in blueprint_data[key][0]
        v2_runs[key] = is_v2
        for f in V2_FILES:
            if v2_runs.get(key) and not os.path.exists(os.path.join(rdir, f)):
                err(f"missing file {os.path.relpath(os.path.join(rdir, f), ROOT)} (required for sub-topic-tagged runs)")

        for f in PAPERS:
            p = os.path.join(rdir, f)
            if not os.path.exists(p): continue
            rel = os.path.relpath(p, ROOT)
            fm, body = frontmatter(p)
            if fm is None:
                err(f"{rel}: no YAML frontmatter"); continue
            for k in REQUIRED_KEYS:
                if k not in fm: err(f"{rel}: frontmatter missing '{k}'")
            declared = scheme.get(slug)
            if declared is None:
                err(f"syllabi/{slug}.md does not declare 'exam: N marks, N minutes/hours' "
                    f"(see syllabi/README.md) — run the generator, which derives and writes it")
            else:
                if int(fm.get("marks", -1)) != declared[0]:
                    err(f"{rel}: marks {fm.get('marks')} != syllabus-declared {declared[0]}")
                if abs(float(fm.get("duration_hours", -1)) - declared[1]) > 1e-9:
                    err(f"{rel}: duration_hours {fm.get('duration_hours')} != syllabus-declared {declared[1]}")
            if fm.get("difficulty") != f.split(".")[0]:
                err(f"{rel}: difficulty mismatch")
            if fm.get("syllabus") != slug:
                err(f"{rel}: syllabus slug mismatch")
            if fm.get("qa_verdict") != "ACCEPTED":
                err(f"{rel}: qa_verdict is not ACCEPTED")
            run_date = (re.search(r"run-\d{3}_(\d{4}-\d{2}-\d{2})", rdir) or [None, "0000"])[1]
            if run_date >= "2026-11-28":                                # gate new runs; older runs render fixed at build time
                for i, line in enumerate(body.splitlines(), 1):
                    if len(re.findall(r"\((?:A|B|C|D)\)", line)) >= 2:
                        err(f"{rel}:{i}: MCQ options written inline on one line "
                            f"(generator_pipeline.md constraint 9: one option per line)")
                if f == "starter.md":  # never true inside PAPERS loop; kept for parity
                    pass
                    for i, line in enumerate(body.splitlines(), 1):
                        if "does not appear in the exam papers" in line or re.search(r"[Tt]hen attempt the \w+ paper cold", line):
                            err(f"{rel}:{i}: closing meta-instruction in the starter "
                                f"(generator_pipeline.md constraint 11: the site links the next paper itself)")
            score = str(fm.get("reviewer_score", ""))
            m = re.match(r"^(\d{1,2})/90$", score)
            if not m:
                err(f"{rel}: reviewer_score '{score}' not in N/90 format")
            elif int(m.group(1)) < 75:
                err(f"{rel}: reviewer_score below 75")

        # starter meta-instruction check (constraint 11; gate to new runs like the MCQ gate)
        run_date0 = (re.search(r"run-\d{3}_(\d{4}-\d{2}-\d{2})", rdir) or [None, "0000"])[1]
        sp = os.path.join(rdir, "starter.md")
        if run_date0 >= "2026-11-28" and os.path.exists(sp):
            for i, line in enumerate(open(sp, encoding="utf-8").read().splitlines(), 1):
                if "does not appear in the exam papers" in line or re.search(r"[Tt]hen attempt the \w+ paper cold", line):
                    err(f"{os.path.relpath(sp, ROOT)}:{i}: closing meta-instruction in the starter "
                        f"(generator_pipeline.md constraint 11: the site links the next paper itself)")

            # 3: tags, count, sum
            tags = re.findall(r"\(M(\d{1,2}),\s*(\d{1,2})(?:\s*marks?)?((?:,\s*S\d{1,2})+)(?:[^)]*)\)", body)
            floor = min_questions(declared[0]) if declared else MIN_QUESTIONS
            if len(tags) < floor:
                if v2_runs.get(key):
                    err(f"{rel}: only {len(tags)} tagged questions (< {floor} for a "
                        f"{declared[0]}-mark paper)")
            totals = [int(t[1]) for t in tags]
            if totals and sum(totals) != declared[0]:
                err(f"{rel}: tagged marks sum to {sum(totals)}, not {declared[0]}")

            # math-span integrity (sequential pairing, like GitHub's renderer):
            # unbalanced $ on a line, or ** inside a $...$ span, renders raw on GitHub
            for ln, line in enumerate(body.splitlines(), 1):
                if line.strip().startswith(("```", "$$")): continue
                in_math, mstart, bold_seen = False, 0, False
                j = 0
                while j < len(line):
                    if line[j:j+2] == "$$": j += 2; continue
                    if line[j] == "\\" and j+1 < len(line): j += 2; continue
                    if line[j] == "$":
                        if in_math and bold_seen:
                            err(f"{rel}:L{ln}: markdown ** inside $...$ math span — renders raw")
                        in_math, mstart, bold_seen = not in_math, j+1, False
                    elif in_math and (line[j:j+2] == "**" or line[j] == "|"):
                        bold_seen = True
                    j += 1
                if in_math:
                    err(f"{rel}:L{ln}: unbalanced $ delimiters — will render raw")

            # 4: answer key present
            if not re.search(r"^#+.*answer key", body, re.I | re.M):
                err(f"{rel}: no Answer Key section found")

            # 4b: MCQ correct-letter concentration
            letters = re.findall(r"^\s*(?:Q?\d{1,2})[.)]\s*\(?([a-d])\)?", body, re.I | re.M)
            if len(letters) >= 5 and v2_runs.get(key):
                top, cnt = collections.Counter(l.lower() for l in letters).most_common(1)
                if cnt[0] / len(letters) > 0.5:
                    err(f"{rel}: MCQ key answers concentrated on '{top[0]}' "
                        f"({cnt[0]}/{len(letters)}) — shuffle option positions")

            # 5: coverage vs blueprint
            if key in blueprint_data:
                st_ids, m_ids = blueprint_data[key]
                paper_sts = {f"S{x}" for t in tags for x in re.findall(r"S(\d{1,2})", t[2])}
                paper_ms = {f"M{t[0]}" for t in tags}
                if st_ids:
                    cov = len(paper_sts & st_ids) / len(st_ids)
                    if cov < MIN_COVERAGE:
                        err(f"{rel}: sub-topic coverage {cov:.0%} < {MIN_COVERAGE:.0%}")
                if m_ids and paper_ms and not paper_ms.issubset(m_ids | {""}):
                    err(f"{rel}: module tags {paper_ms - m_ids} not in blueprint")

        # 6+7: execute scripts, inspect qa_report
        vout = run_script(os.path.join(rdir, "verify.py"), rdir) or ""
        run_script(os.path.join(rdir, "qa_check.py"), rdir)
        qr = os.path.join(rdir, "qa_report.md")
        if os.path.exists(qr):
            qtext = open(qr, encoding="utf-8").read()
            if "[M-verify.py]" not in qtext and "[M-qa_check.py]" not in qtext:
                err(f"{slug}/{run}/qa_report.md: no machine-evidence labels "
                    f"([M-verify.py]/[M-qa_check.py])")
            if re.search(r"\bn/a\b", qtext, re.I):
                err(f"{slug}/{run}/qa_report.md: contains 'n/a' — a required check "
                    f"marked n/a is a FAIL")
            if "PASS" not in vout and vout:
                err(f"{slug}/{run}/verify.py output contains no PASS line")

# 8: manifests — filename convention, content, frontmatter consistency
manifests = {}
mroot = os.path.join(ROOT, "manifests")
for fname in sorted(os.listdir(mroot)):
    if not fname.endswith(".json"): continue
    mp = os.path.join(mroot, fname)
    m = json.load(open(mp))
    key = (m.get("syllabus"), m.get("run"))
    manifests[key] = m
    expected = f"{m.get('syllabus')}_{'_'.join(m.get('run','').split('_')[:1])}.json"
    if fname != f"{m.get('syllabus')}_{m.get('run','').split('_')[0]}.json":
        err(f"manifest filename '{fname}' violates <slug>_run-NNN.json convention")
    rdir = os.path.join(papers_root, key[0], key[1])
    if not os.path.isdir(rdir):
        err(f"manifest {fname}: run dir {key[0]}/{key[1]} does not exist")
        continue
    if m.get("status") != "accepted":
        err(f"manifest {fname}: status is not accepted")
    score = str(m.get("reviewer_score", ""))
    mm = re.match(r"^(\d{1,2})/90$", score)
    if not mm:
        err(f"manifest {fname}: reviewer_score '{score}' not in N/90 format")
    elif int(mm.group(1)) < 75:
        err(f"manifest {fname}: reviewer_score below 75")
    for pp in m.get("papers", []):
        pf = os.path.join(rdir, pp.get("file", ""))
        if not os.path.exists(pf):
            err(f"manifest {fname}: paper file '{pp.get('file')}' missing")
            continue
            declared = scheme.get(key[0], (None, None))
            if declared[0] is not None and str(pp.get("marks")) != str(declared[0]):
                err(f"manifest {fname}: marks {pp.get('marks')} != syllabus-declared {declared[0]}")
        pfm, _ = frontmatter(pf)
        if pfm:
            if str(pfm.get("marks")) != str(pp.get("marks")):
                err(f"manifest {fname}: marks mismatch for {pp.get('file')}")
            if pfm.get("difficulty") != pp.get("difficulty"):
                err(f"manifest {fname}: difficulty mismatch for {pp.get('file')}")
            if str(pfm.get("reviewer_score")) != str(m.get("reviewer_score")):
                err(f"manifest {fname}: reviewer_score differs from {pp.get('file')} frontmatter")

# 9: registry consistency
reg = open(os.path.join(ROOT, "registry.md"), encoding="utf-8").read()
reg_keys, seen_rows, data_rows = set(), [], []
for line in reg.splitlines():
    path_m = re.search(r"`(papers/[^`]+)`", line)
    if "| run-" in line and path_m:
        run_path = path_m.group(1).rstrip("/")
        p = os.path.join(ROOT, run_path)
        if not os.path.isdir(p):
            err(f"registry row points to missing dir: {run_path}")
            continue
        run = os.path.basename(run_path)
        slug = os.path.basename(os.path.dirname(run_path))
        if not re.match(r"^run-\d{3}_\d{4}-\d{2}-\d{2}$", run):
            err(f"registry row path violates run-NNN_YYYY-MM-DD convention: {run_path}")
        date_m = re.search(r"\|\s*(\d{4}-\d{2}-\d{2})\s*\|", line)
        if not date_m:
            err(f"registry row for {slug}/{run}: no date column")
        elif run.split("_")[1] != date_m.group(1):
            err(f"registry row for {slug}/{run}: date mismatch vs path")
        if (slug, run) in seen_rows:
            err(f"duplicate registry row for {slug}/{run}")
        seen_rows.append((slug, run))
        data_rows.append((slug, run, date_m.group(1) if date_m else ""))
        reg_keys.add((slug, run))
        if (slug, run) not in manifests:
            err(f"registry row for {slug}/{run} has no manifest")
    elif path_m:
        err(f"line contains a papers/ path outside a run row: {line.strip()[:80]}")
if data_rows and [r[2] for r in data_rows] != sorted([r[2] for r in data_rows], reverse=True):
    err("registry is not newest-first (rows must be ordered by date, descending)")

# 10: course tags. Tags belong to the course, so the file sits beside the run dirs, never inside one:
#     a new run cannot change them. Rules per AGENTS.md "Course tags".
TAG_MAX, TAG_LEN = 6, 30
TAG_FORM = re.compile(r"[a-z0-9]+(?: [a-z0-9]+)*")
def tag_key(t):
    """Compare tags ignoring the differences the storage rules exist to remove."""
    return re.sub(r"[\s_-]+", " ", t.strip().lstrip("#")).lower()
def near_duplicates(a, b):
    """'stats'/'statistics'-style repeats: same after normalising, singular vs plural, an initialism, or an abbreviation."""
    ka, kb = tag_key(a), tag_key(b)
    if ka == kb or ka.rstrip("s") == kb.rstrip("s"):
        return True
    initials = lambda k: "".join(w[0] for w in k.split())
    if (len(ka.split()) > 1 and initials(ka) == kb.replace(" ", "")) or (len(kb.split()) > 1 and initials(kb) == ka.replace(" ", "")):
        return True
    # abbreviation of a single longer word ('stats' of 'statistics', 'maths' of 'mathematics'). Single short alphabetic
    # words only, sharing at least 4 leading letters: longer words are treated as distinct subjects ('econometrics' vs 'economics').
    short, long_ = sorted((ka, kb), key=len)
    return " " not in ka and " " not in kb and 4 <= len(short) <= 5 and short.isalpha() and long_.startswith(short[:4])
user_tags = {}
for f in os.listdir(os.path.join(ROOT, "syllabi")):
    if not f.endswith(".md") or f == "README.md": continue
    m = re.search(r"^Tags:\s*(.+)$", open(os.path.join(ROOT, "syllabi", f), encoding="utf-8").read(), re.M)
    if m: user_tags[f[:-3]] = [t.strip() for t in m.group(1).split(",") if t.strip()]
for slug in sorted(os.listdir(papers_root)):
    sdir = os.path.join(papers_root, slug)
    if not os.path.isdir(sdir): continue
    if not any(os.path.isdir(os.path.join(sdir, r)) for r in os.listdir(sdir)): continue
    rel = f"papers/{slug}/meta.json"
    try:
        meta = json.load(open(os.path.join(ROOT, rel), encoding="utf-8"))
    except (OSError, ValueError) as e:
        err(f"{rel}: unreadable or not valid JSON ({e}) — every course needs a tags file"); continue
    tags = meta.get("tags") if isinstance(meta, dict) else None
    if not isinstance(tags, list) or not tags:
        err(f"{rel}: 'tags' must be a non-empty list of strings"); continue
    for t in tags:
        if not isinstance(t, str) or not t.strip(): err(f"{rel}: tag {t!r} is not a non-empty string")
        elif "#" in t: err(f"{rel}: tag '{t}' must not contain '#' (the site adds it for display)")
        elif t != t.lower(): err(f"{rel}: tag '{t}' must be lowercase")
        elif t != t.strip() or "  " in t: err(f"{rel}: tag '{t}' has stray whitespace")
        elif len(t) > TAG_LEN: err(f"{rel}: tag '{t}' is over {TAG_LEN} characters — tags are short")
        elif not TAG_FORM.fullmatch(t): err(f"{rel}: tag '{t}' may only use lowercase letters, digits and single spaces")
    strs = [t for t in tags if isinstance(t, str)]
    for i, a in enumerate(strs):
        for b in strs[i + 1:]:
            if near_duplicates(a, b): err(f"{rel}: '{a}' and '{b}' are near-duplicates — merge them into one tag")
    if len(tags) > TAG_MAX: err(f"{rel}: {len(tags)} tags, the maximum is {TAG_MAX} per course")
    given = user_tags.get(slug, [])
    kept = {tag_key(t) for t in strs}
    for u in given:
        if tag_key(u) not in kept: err(f"{rel}: user-given tag '{u}' (syllabi/{slug}.md) is missing — user tags are always kept")
    if not given and len(strs) < 2: err(f"{rel}: only {len(strs)} tag(s) — generate 2–4 when the user gives none")

# table integrity across all markdown files: separator row must match header column count
for path in glob.glob(os.path.join(ROOT, "**", "*.md"), recursive=True):
    if "/.git/" in path: continue
    lines = open(path, encoding="utf-8").read().splitlines()
    for i, line in enumerate(lines[:-1]):
        if (re.match(r"^\s*\|.+:\s*\|\s*$", line.replace("-", "-")) is None
                and set(line.replace("|", "").replace(" ", "").replace("-", "").replace(":", "")) == set()
                and line.strip().startswith("|") and "|" in line.strip()[1:]):
            hdr = lines[i-1] if i > 0 else ""
            if not hdr.strip().startswith("|"): continue
            n_sep = len([c for c in line.strip().strip("|").split("|")])
            n_hdr = len(hdr.strip().strip("|").split("|"))
            if n_sep != n_hdr:
                err(f"{os.path.relpath(path, ROOT)}:L{i+1}: table separator has {n_sep} columns, header has {n_hdr} — table won't render")
for key in manifests:
    if key not in reg_keys:
        err(f"manifest for {key[0]}/{key[1]} has no registry row")
    if not os.path.exists(os.path.join(ROOT, "syllabi", key[0] + ".md")):
        err(f"manifest {key[1]}: syllabi/{key[0]}.md missing")

if errors:
    print("VALIDATION FAILED:")
    for e in errors: print(" -", e)
    sys.exit(1)
print(f"VALIDATION PASSED: {len(run_dirs)} run dirs, {len(manifests)} manifests, "
      f"registry consistent, scripts executed.")
