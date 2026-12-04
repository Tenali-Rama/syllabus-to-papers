# Data Structures & Algorithms — Sorting, Searching, Trees & Heaps

Course slug: `dsa-sorting-searching-trees`
Source: textbook Chapters 5–6 (Searching, Sorting, Hashing & Map ADT; Trees, Expression Trees, Heaps & Priority Queues), plus an end-term sample paper used only to fix the exam style.
Tags: exam prep, data structures, algorithms, computer science

## Modules

### M1 — Searching & Sorting Algorithms
- Sequential (linear) search on ordered and unordered lists; comparison counts and O(n) analysis.
- Binary search on sorted lists; iterative mechanics, midpoint rule, O(log n) recurrence.
- Bubble sort; pass-by-pass behaviour; the short-bubble early-exit optimization; number of swaps.
- Selection sort; comparisons vs swaps; in-place behaviour.
- Insertion sort; shifting; best/worst case; why it suits nearly-sorted data.
- Shell sort; gap sequences (2^k and custom increments); per-gap insertion sort.
- Merge sort; splitting and merging; merge step on two sorted lists; O(n log n) analysis; extra space.
- Quick sort; partition (first-element pivot); pivot placement; best/worst case O(n log n) vs O(n²).
- Stability, in-place property, and comparative selection among sorting algorithms.

### M2 — Hashing & the Map ADT
- Hashing as a direct-search technique; ideal O(1) goal.
- Hash functions: remainder method, folding method, mid-square method.
- Collisions; load factor λ = items/slots and its effect on performance.
- Open addressing: linear probing (clustering problem).
- Quadratic probing; residual clustering.
- Separate chaining with linked chains.
- The Map ADT: put/get/delete/size semantics and key–value abstraction.
- Map implementation with a hash table; rehashing on load-factor growth.

### M3 — Binary Trees, BSTs & Expression Trees
- Tree vocabulary: node, edge, root, leaf, internal node, level, height, path.
- Binary tree definition and structural properties (max nodes per level = 2^level; full vs complete binary trees).
- Representations: list-of-lists and nodes-and-references.
- Traversals: preorder, inorder, postorder (and the traversal stack mechanism).
- Expression trees: building from an infix expression; evaluating; converting to prefix/postfix.
- Binary search tree property; insert and search.
- BST performance: balanced O(log n) vs skewed O(n).

### M4 — Heaps & Priority Queues
- Priority queue ADT: dequeue-by-priority semantics vs FIFO.
- Binary heap structure: complete-tree invariant and heap-order property (min-heap and max-heap).
- insert with percolate up; trace mechanics.
- delete-min / delete-max with percolate down; trace mechanics.
- build-heap from an unordered list in O(n); downward percolation from the last parent.
- Heap applications: heap sort, priority scheduling.

## Assessment scheme (end-term examination, adapted from the sample paper's style)

- **Total: 100 marks. Duration: 3 hours.** — declared as `exam: 100 marks, 3 hours` (machine-readable).
- **Section A — Fill in the Blanks:** 20 questions × 1 mark = 20 marks. Answer ALL.
- **Section B — Short-Answer Questions:** 15 questions × 3 marks = 45 marks. Answer ALL.
- **Section C — Long-Answer / Application Questions:** 5 questions × 7 marks = 35 marks. Answer ALL.
- Grand total = 20 + 45 + 35 = 100 marks; 40 questions (≈1 question per 2.5 marks, satisfying the ≥35 floor for a 100-mark paper).
- Question types allowed: fill-in-the-blank, short answer, trace/predict-output, numerical, compare/contrast, diagram/draw, derivation, case study. No MCQs (the sample paper uses blanks and open response, not options).
