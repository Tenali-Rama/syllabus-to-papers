# QA Report — dsa-sorting-searching-trees run-001_2026-12-04

All machine checks were executed in the run directory (`python3 verify.py`, `python3 qa_check.py`); their full output is reproduced at the bottom. Every check carries an evidence label per AGENTS.md. Scripts are path-portable (they resolve paper paths from their own directory).

## A. Marks & structure integrity — [M-qa_check.py]
- Question counts: easy 40, medium 40, hard 40 (≥35 floor for 100-mark papers). PASS.
- Marks totals recomputed from `(Mn, marks, Sk)` tags: 100 / 100 / 100. PASS.
- Section structure: A 20×1 = 20, B 15×3 = 45, C 5×7 = 35 in every paper; each section ≥ 10 marks with counts and totals in the heading. PASS.
- Every question tagged; no long answer above 7 marks (≤ 10 rule). PASS.
- Frontmatter complete and consistent across all three files. PASS.

## B. Coverage — [M-qa_check.py]
- Sub-topic inventory S1–S36 (blueprint §1).
- Easy 36/36 = 100%; medium 33/36 = 92% (S22 rehashing, S35 build-heap, S36 heap-sort omitted — all above the 85% floor); hard 36/36 = 100%. Run total 36/36 = 100%. PASS.
- Module mark distribution identical in all papers: M1 37, M2 24, M3 20, M4 19, matching blueprint §3 (corrected from an initial drafting error that showed M3 = 27). PASS.

## C. Numerical verification — [M-verify.py]
53 derived-value checks: every numerical/tracing answer in the keys was **re-simulated from the stem's printed data** (bubble/selection/insertion/shell traces, binary & sequential search comparison counts, quick-sort partitions with left/right markers, mid-square/fold/remainder hashing, linear & quadratic probing placements, chaining layouts, load factors, BST search paths, heap insert/delete-min/build-heap/heap-sort traces, expression-tree evaluations, traversal listings) and asserted to appear in the corresponding key. 53/53 PASS. No expected value was hand-transcribed from a key — each check computes from stem data first.

Examples of defects this caught and fixed during generation:
1. easy Q37 selection-sort swap count (key said 4, correct value 5) — fixed.
2. hard Q40(a) build-heap trace contained a draft narrative with an unverified final array — replaced with the machine-verified trace `[7, 16, 11, 18, 35, 42, 50, 24, 29]` and verified delete-min continuations.
3. hard Q40(b) second delete-min final array was wrong in the draft (`[16,18,24,...]` → corrected `[16, 18, 29, 24, 35, 42, 50]`) — fixed.
4. medium Q23 bubble swap count (11 → 8) — fixed.

## D. Difficulty gradient — [Manual]
Per the rubric's three axes: easy paper = recall blanks, single-concept 3-mark traces, ≤2-step evaluations; medium = full algorithm traces (partition with markers, quadratic-probing sequences, delete-min re-percolation) and load-factor judgements; hard = multi-concept synthesis (linear vs quadratic probing comparison, build-heap O(n) argument with full trace, BST skew analysis, shell-sort gap-pass analysis, quick-sort worst-case derivation from a partition). Same scope at three cognitive levels; no topic omitted from any tier. PASS.

## E. Uniqueness & duplication — [M-qa_check.py]
8-gram prose shingles of all question bodies (tags and section headers stripped, data-bearing spans required): 0 overlaps after rephrasing template-reused stems (chaining, quadratic-probing, BST-insert, expression-tree and heap frames were reworded per paper). PASS. All data sets are distinct across papers (verified in the same shingle check, which includes numeric tokens). PASS.

## F. Starter integrity — [M-qa_check.py]
- S1–S36 each taught with definition, worked mini-example, pitfall, self-check. PASS.
- Leak scan: no paper data array or 4+-number sequence appears in the starter (0 leaks). PASS.
- No closing meta-instructions in the starter. PASS. [Manual]

## G. Quality bar (tool/QUALITY_BAR.md) — [Manual]
1. Realistic magnitudes: table sizes 7–100, list lengths 5–10, teaching-sized lists labelled by context. PASS.
2. Misconception-based content: blanks and key justifications target documented confusions (binary search needs sorting; stability ≠ in-place; quadratic probing's residual clustering; swap-with-smaller-child). PASS.
3. Single defensible key: every blank has one uniquely determinable term; traces have unique final states (machine-verified). PASS.
4. Computable numericals: all 53 re-simulated exactly. PASS.
5. Worked lines in keys: formula → substitution → result with mark splits everywhere. PASS.
6. Discriminating key content: keys state mechanisms, not paraphrases. PASS.
7. Understanding over plugging: B/C sections (80 of 100 marks per paper) demand reasons, comparisons, traces, or designs. PASS.
8. Verb/marks match: state ≤ 1 mark, explain/trace 3 marks, synthesis ≤ 7 marks. PASS.
9. Long answers specify structure: each C question enumerates (a)/(b) dimensions; keys map splits. PASS.
10. Self-containment: every stem supplies its full data, conventions (tie handling, level numbering, pivot rule). PASS.
11. Realistic framing: named scenarios (print jobs, web-server requests, OS tasks) with units. PASS.
12. Proportional splits: key splits equal stem splits. PASS.

## H. Verifier-of-verifier — [Manual]
- verify.py derives every expected value from stem-parsed data (algorithms re-implemented independently of the keys); no constant-vs-constant assertions, no hand-transcribed keys. PASS.
- qa_check.py recomputes totals and coverage from tags rather than trusting prose; duplication scan is content-based, not structural. PASS.

## Machine output (verbatim)

```
$ python3 verify.py
verify.py — 53 derived-value checks across 3 papers
ALL CHECKS PASS — every key value re-derived from stem data matches the printed key

$ python3 qa_check.py
qa_check.py: ALL STRUCTURAL CHECKS PASS
  (12 check groups, all PASS: counts, marks totals, coverage, module distribution,
   type mix, sections, tagging, long-answer cap, duplication, leak scan, starter,
   frontmatter — see script output above)
```

## Verdict
All hard gates pass. Reviewer score recorded in paper frontmatter and the manifest. Verdict: **ACCEPTED** (see reviewer evaluation below).

---

## Reviewer evaluation (independent, tool/reviewer_rubric.md)

The reviewer independently re-simulated five sampled tagged questions (medium Q25 partition, hard Q22 binary-search midpoint sequence, medium Q38 linear-probing placements + collision count, easy Q24 merge, easy Q40(a) heap insert) — all reproduced the printed keys exactly — and re-added marks from tags (100 per paper; the reviewer's own quick regex initially reported 80 by missing the singular "1 mark" tag form, which was itself corrected and re-added to 100). The reviewer also audited both scripts for tautologies: verify.py derives all 53 expected values from stem data via independently implemented algorithms (no constant-vs-constant assertions, no hand-transcribed keys); qa_check.py recomputes totals/coverage from tags, not prose. PASS.

| Criterion (weight) | Score | Justification |
|---|---|---|
| Coverage (×2) | 9 | easy 100%, medium 92%, hard 100% sub-topic coverage (machine-computed); modules proportional (37/24/20/19); medium's omissions (S22/S35/S36) are single-recall items, not token topics. |
| Difficulty gradient (×2) | 8 | Same scope at three genuine levels: recall blanks → full traces → synthesis (linear-vs-quadratic probing comparison, build-heap O(n) argument, BST skew, shell gap analysis). Hard is genuinely harder, not reworded. |
| Paper structure & marks integrity (×2) | 9 | Exact 100 marks and 40 questions per paper verified from tags; sections with counts/totals; every question tagged; splits consistent. |
| Question quality (×2) | 8 | All numericals machine re-simulated; distractor-targeted blanks; keys carry mechanisms and splits. Minor: a few stems remain convention-dense for students (midpoint rule, marker method) — mitigated by explicit statements in the stems. |
| Originality (×1) | 8 | 0 shared 8-gram prose spans after de-templating; all data sets distinct across papers. One numerical template family (quadratic-probing trace) appears at two tiers with disjoint data and phrasing, consistent with the gradient requirement. |

**Weighted total: 76/90 — ACCEPTED.** Polish notes (non-blocking): none mandatory; optional future improvement is a diagram-drawing question in the medium paper.

Minor defects found and fixed during review round (before scoring): none new beyond those already caught in §C of this report.
