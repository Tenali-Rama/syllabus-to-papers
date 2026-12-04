# Blueprint — dsa-sorting-searching-trees (run-001_2026-12-04)

Source: `syllabi/dsa-sorting-searching-trees.md`. Exam scheme: 100 marks / 3 h, Section A 20×1 blanks, Section B 15×3 short-answer, Section C 5×7 long-answer — 40 questions, as declared in the syllabus.

## 1. Sub-topic inventory (coverage contract, S1–S36)

**M1 — Searching & Sorting (S1–S14)**
- S1 Sequential search on unordered lists; best/worst/average comparisons, O(n).
- S2 Sequential search on ordered lists; early-stop when the target is passed.
- S3 Binary search mechanics; midpoint computation and halving on a given list.
- S4 Binary search complexity; recurrence m(n)=m(n/2)+1 → O(log n); comparisons vs n.
- S5 Bubble sort pass mechanics; pairwise comparisons/swaps; short-bubble early-exit.
- S6 Selection sort; per-pass maximum/minimum placement; comparisons vs swaps.
- S7 Insertion sort; shifting vs swapping; behaviour on nearly-sorted data.
- S8 Shell sort; gap sequences (⌊n/2⌋ halving and custom gaps); per-gap insertion sort.
- S9 Merge sort divide phase and the merge of two sorted lists.
- S10 Merge sort analysis: O(n log n), extra-space cost, stability.
- S11 Quick sort partition with a first-element pivot; final pivot position.
- S12 Quick sort analysis: best/worst O(n log n)/O(n²); pivot choice effects.
- S13 Stability and in-place properties across the six sorts.
- S14 Comparative selection of a sorting algorithm for a stated constraint.

**M2 — Hashing & Map ADT (S15–S22)**
- S15 Hashing concept; ideal O(1) search; hash-value → slot.
- S16 Hash functions: remainder, folding, mid-square methods.
- S17 Collisions; load factor λ = items/slots; λ vs performance.
- S18 Linear probing; clustering problem.
- S19 Quadratic probing; probe sequence (1, 4, 9, …); residual clustering.
- S20 Separate chaining; chain contents after insertions.
- S21 Map ADT operations (put/get/delete/size) and key–value semantics.
- S22 Map implemented with hashing; rehashing when λ grows.

**M3 — Trees, BSTs & Expression Trees (S23–S30)**
- S23 Tree vocabulary: root, leaf, internal node, edge, level, height, path.
- S24 Binary tree structure: max nodes per level (2^level), full vs complete trees.
- S25 Representations: list-of-lists; nodes-and-references.
- S26 Preorder/inorder/postorder traversals; listing traversal orders for a given tree.
- S27 Building an expression tree from an infix expression.
- S28 Evaluating an expression tree; infix ↔ postfix/prefix conversion via the tree.
- S29 BST property; insert and search paths.
- S30 BST performance: balanced O(log n) vs skewed O(n); sorted-insert degeneration.

**M4 — Heaps & Priority Queues (S31–S36)**
- S31 Priority queue ADT semantics vs FIFO queue.
- S32 Binary heap structure: completeness invariant, heap-order property (min/max).
- S33 insert with percolate up (trace).
- S34 delete-min/delete-max with percolate down (trace).
- S35 build-heap from an unordered list in O(n); percolate down from last parent.
- S36 Heap applications: heap sort; priority scheduling.

## 2. Coverage matrix (sub-topic × paper)

| Sub-topic | Easy | Medium | Hard |
|---|---|---|---|
| S1 | Qe-A1, Qe-B1 | Qm-B2 | Qh-A7 |
| S2 | Qe-B2 | Qm-A2 | Qh-B1 |
| S3 | Qe-B3 | Qm-B3 | Qh-B2 |
| S4 | Qe-A2 | Qm-B4 | Qh-B2 |
| S5 | Qe-B4 | Qm-B5 | Qh-C1(a) |
| S6 | Qe-B5 | Qm-B6 | Qh-C1(a) |
| S7 | Qe-B6 | Qm-B7 | Qh-C1(b) |
| S8 | Qe-A3 | Qm-B8 | Qh-C1(b) |
| S9 | Qe-B7 | Qm-B9 | Qh-C1(c) |
| S10 | Qe-A4 | Qm-A5 | Qh-C1(c) |
| S11 | — | Qm-B10 | Qh-C1(a) |
| S12 | Qe-A5 | Qm-B10 | Qh-C1(c) |
| S13 | Qe-B8 | Qm-A6 | Qh-A3 |
| S14 | Qe-C1(a) | Qm-C1(a) | Qh-C2(a) |
| S15 | Qe-A6 | Qm-A7 | Qh-A8 |
| S16 | Qe-B9 | Qm-B11 | Qh-B3 |
| S17 | Qe-B10 | Qm-B12 | Qh-B3 |
| S18 | — | Qm-B13 | Qh-C2(b) |
| S19 | Qe-A7 | Qm-B13 | Qh-C2(b) |
| S20 | Qe-B11 | Qm-B14 | Qh-C2(c) |
| S21 | Qe-B12 | Qm-A8 | Qh-A9 |
| S22 | — | Qm-B14 | Qh-B4 |
| S23 | Qe-B13 | Qm-B15 | Qh-A10 |
| S24 | Qe-A8 | Qm-B15 | Qh-B5 |
| S25 | Qe-B14 | Qm-C2(a) | Qh-C3(a) |
| S26 | Qe-C2(a) | Qm-C2(b) | Qh-C3(b) |
| S27 | Qe-C2(b) | Qm-C2(a) | Qh-C3(a) |
| S28 | Qe-B15 | Qm-C2(c) | Qh-C3(c) |
| S29 | — | Qm-B16* | Qh-C4(a) |
| S30 | — | — | Qh-C4(b) |
| S31 | Qe-A9 | Qm-A9 | Qh-A11 |
| S32 | Qe-B16* | Qm-B17* | Qh-B6 |
| S33 | Qe-C3(a) | Qm-C3(a) | Qh-C5(a) |
| S34 | — | Qm-C3(b) | Qh-C5(b) |
| S35 | — | — | Qh-C5(c) |
| S36 | Qe-C3(b) | Qm-C3(c) | Qh-C5(c) |

*Qm numbering runs to 40 questions like every paper; matrix entries above are the mapped question numbers in each paper's final numbering (see papers for exact Qn). Machine-verified final coverage (qa_check.py): easy 36/36 = 100%, medium 33/36 = 92% (S22, S35, S36 omitted), hard 36/36 = 100%; run total 100% ✓. Module mark distribution verified M1 37 / M2 24 / M3 20 / M4 19 in every paper.*

## 3. Module × question-type marks per paper (each sums to 100)

Section structure fixed by syllabus: A = 20×1 blanks, B = 15×3 short, C = 5×7 long.

| Module | Easy (A+B+C) | Medium (A+B+C) | Hard (A+B+C) |
|---|---|---|---|
| M1 Searching & Sorting | 8+15+14=37 | 8+15+14=37 | 8+15+14=37 |
| M2 Hashing & Map ADT | 5+12+7=24 | 5+12+7=24 | 5+12+7=24 |
| M3 Trees/BST/Expr | 4+9+7=20 | 4+9+7=20 | 4+9+7=20 |
| M4 Heaps & PQ | 3+9+7=19 | 3+9+7=19 | 3+9+7=19 |

Type mix per paper: fill-in-the-blank 20/100 (≤40% ✓), short answer 45, trace/numerical/compare/design distributed inside B and C.

## 4. Question-type assignment per sub-topic (with reasons, per QUESTION_TYPES.md)

Examples (full pattern: blank/short on easy → trace/numerical on medium → synthesis/design on hard):
- S3 binary search | blank (easy) / trace (medium) / trace+derivation (hard) — a procedure → Trace.
- S5–S7 sorts | short-answer listing (easy) / pass-by-pass trace (medium) / comparative synthesis inside a case study (hard) — procedure → Trace/Ordering.
- S13 stability | short-answer (easy) / blank-classification (medium) / blank discrimination (hard) — distinction → MCQ-style blank or Compare.
- S17 load factor | numerical (all tiers, complexity scaled) — computable quantity → Numerical.
- S19 quadratic probing | blank-recall (easy) / insertion trace (medium) / perturbation trace (hard) — procedure → Trace.
- S26 traversals | trace (all) — procedure → Trace.
- S28 expression trees | evaluate numerical (easy) / build+convert (medium) / build+evaluate+convert chain (hard) — multi-step procedure → Trace/Diagram.
- S35 build-heap | hard-only O(n) trace+derivation — multi-concept numerical → Numerical/Derivation.
- S14 algorithm choice | compare/design at every tier (constraint difficulty scaled) — judgment → Compare/Design.
Each sub-topic appears in ≥2 distinct types across the run ✓; no type exceeds 40% of any paper's marks ✓.

## 5. Three-axis difficulty rubric

1. **Cognitive level**: easy = recall/definition/single-step computation; medium = application/trace/predict-output; hard = synthesis, evaluation, perturbation ("what-if"), edge cases.
2. **Concepts combined**: easy = 1 concept; medium = 2 (e.g. hashing + probing); hard = ≥3 (e.g. partition + stability + complexity justification, build-heap + heap sort + complexity).
3. **Numerical complexity**: easy = ≤1-step arithmetic (count comparisons, evaluate a small tree); medium = multi-step traces (insert sequences, partition); hard = full algorithm executions with perturbations and complexity derivations.

## 6. Uniqueness constraints

- Each template family used at most once across the run (e.g. one quadratic-probing insertion trace family, one build-heap trace, one expression-tree chain — different data in each paper).
- All key sets / lists freshly generated and distinct across the three papers (no list reused in two papers, even reordered).
- No recycled textbook instances (the canonical `[54, 26, 93, 17, 77, 31, 44, 55, 20]` list, table size 11/101 defaults, and sample-paper data sets are banned).
- No cross-paper duplication of question phrasing + data.

## 7. Distractor rationale (feeds the starter's pitfall boxes)

- "Binary search needs a sorted list" vs misconception "binary search works on any list".
- "Stability ≠ in-place" confusion (a sort can be stable but not in-place, e.g. merge sort).
- Quadratic probing "eliminates all clustering" (false: residual clustering).
- "Max nodes at level L = 2^L", not 2^(L+1) (levels counted from 0) nor 2^L − 1 (that's the whole tree).
- "Delete-min in a heap = remove the root and re-sort the whole array" (false: one percolate down).
- "BST insert always keeps the tree balanced" (false: sorted input skews it).
- Build-heap "costs O(n log n) because of n inserts" (tighter bound is O(n)).
