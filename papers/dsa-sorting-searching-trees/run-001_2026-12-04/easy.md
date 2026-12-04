---
syllabus: dsa-sorting-searching-trees
run: run-001_2026-12-04
difficulty: easy
paper_number: 1
marks: 100
duration_hours: 3
modules_covered: 4
question_types: [fill-in-the-blank, short answer, trace, numerical, compare/contrast, case study]
qa_verdict: ACCEPTED
reviewer_score: "76/90"
---

# Data Structures & Algorithms — End-Semester Examination
**Paper 1 (Easy) · Total marks: 100 · Duration: 3 hours**
| Instructions | |
|---|---|
| Answer ALL questions in all three sections | |
| Calculators | Non-programmable calculators are permitted |
| Negative marking | None |
| Section A recording | Write the single word/term that fills each blank on your answer sheet against the question number |
| Symbols | $n$ = number of input items; table size = number of hash-table slots; levels are counted from the root at level 0 |

*(Tags: each question is labelled `(Mn, marks, Sk)` — module, marks, and blueprint sub-topic.)*

## Exam at a Glance

| Section | Type | Questions | Marks |
|---|---|---|---|
| A | Fill in the blanks | 20 × 1 | 20 |
| B | Short answer | 15 × 3 | 45 |
| C | Long answer / application | 5 × 7 | 35 |
| **Total** | | **40** | **100** |

---

## Section A — Fill in the Blanks (20 questions × 1 mark = 20 marks)

**Q1.** The sequential search on an unordered list of $n$ items takes __________ comparisons in the worst case, giving a time complexity of O(___) .
*(M1, 1 mark, S1)*

**Q2.** When an ordered list is searched sequentially, the search can stop early once it passes the position where the target __________ have been located.
*(M1, 1 mark, S2)*

**Q3.** Binary search requires that the input list be __________ before the search begins.
*(M1, 1 mark, S3)*

**Q4.** Binary search halves the search space at every comparison, so a list of $n$ items needs at most about $\log_2 n$ comparisons — its complexity is therefore O(___) .
*(M1, 1 mark, S4)*

**Q5.** In merge sort, the two sorted halves are combined by the operation called __________ .
*(M1, 1 mark, S10)*

**Q6.** Quick sort reorders a list around a chosen element called the __________ , so that smaller items end up on one side and larger items on the other.
*(M1, 1 mark, S11)*

**Q7.** Quick sort degrades to O($n^2$) when the pivot chosen at every step is the __________ or the largest element of the current sublist.
*(M1, 1 mark, S12)*

**Q8.** In shell sort, the list is first sorted with large gaps, and the gap is __________ (reduced/increased) in each subsequent pass until it becomes 1.
*(M1, 1 mark, S8)*

**Q9.** A hash function transforms a search key into an integer that determines the item's storage __________ in the hash table.
*(M2, 1 mark, S15)*

**Q10.** The load factor of a hash table is defined as the number of stored items divided by the __________ .
*(M2, 1 mark, S17)*

**Q11.** In linear probing, when slot $h(k)$ is occupied, the algorithm examines slot $h(k)+1$, then $h(k)+2$, and so on; this build-up of contiguous filled slots is called __________ .
*(M2, 1 mark, S18)*

**Q12.** In the remainder method with table size $m$, the hash value of key $k$ is computed as __________ .
*(M2, 1 mark, S16)*

**Q13.** In separate chaining, all keys that hash to the same slot are kept together in one __________ at that slot.
*(M2, 1 mark, S20)*

**Q14.** In a tree, a node with no children is called a __________ node.
*(M3, 1 mark, S23)*

**Q15.** The maximum number of nodes possible at level $i$ of a binary tree (root at level 0) is __________ .
*(M3, 1 mark, S24)*

**Q16.** A binary search tree stores, in every node, all keys in its left subtree as __________ and all keys in its right subtree as greater than the node's key.
*(M3, 1 mark, S29)*

**Q17.** If a binary search tree is built by inserting keys in already-sorted order, the tree degenerates into a __________ , and search time becomes O($n$).
*(M3, 1 mark, S30)*

**Q18.** A queue that removes elements by priority rather than arrival order is called a __________ queue.
*(M4, 1 mark, S31)*

**Q19.** In a binary heap, deleting the smallest element (min-heap) removes the __________ and then restores the heap property by percolating the last element down.
*(M4, 1 mark, S34)*

**Q20.** Building a heap from an unordered list by percolating down from the last parent takes __________ time, which is better than inserting items one by one.
*(M4, 1 mark, S35)*

---

## Section B — Short-Answer Questions (15 questions × 3 marks = 45 marks)

**Q21.** Apply bubble sort to the list `[13, 4, 27, 8, 15]`. Show the list after each complete pass, state the total number of swaps performed, and state how many passes run before the algorithm stops early.
*(M1, 3 marks, S5)*

**Q22.** Apply selection sort to the list `[29, 10, 14, 37, 6]`. Show the list after each pass and state how many swaps the algorithm performs in total.
*(M1, 3 marks, S6)*

**Q23.** Insertion sort is applied to the already-sorted list `[2, 9, 12, 17, 25, 31]`. State the number of shifts performed and explain why this is the best case of insertion sort, with its time complexity.
*(M1, 3 marks, S7)*

**Q24.** Merge the two sorted lists `[3, 11, 19]` and `[1, 8, 20]` into a single sorted list. Explain, in one or two sentences, the comparison rule the merge step uses.
*(M1, 3 marks, S9)*

**Q25.** Records `[("A2", 4), ("B1", 4), ("C3", 2)]` are sorted in ascending order of the numeric field using a stable sort. Write the resulting order, define *stability*, and state whether selection sort is stable.
*(M1, 3 marks, S13)*

**Q26.** A hash table has size 11. Using the remainder method, compute the home slot for each of the keys 25, 43 and 87.
*(M2, 3 marks, S16)*

**Q27.** Using separate chaining in a hash table of size 7, where $h(k) = k \bmod 7$, the keys 12, 25, 33, 47 and 56 arrive one after another. Write the chain contents of every non-empty slot after all five insertions.
*(M2, 3 marks, S20)*

**Q28.** Define the two operations `put(key, value)` and `get(key)` of the map ADT, and give one example call of each.
*(M2, 3 marks, S21)*

**Q29.** A hash table using open addressing currently holds 9 items in 11 slots. State the rule for *rehashing*, what the new table size should be, and what must happen to every existing item.
*(M2, 3 marks, S22)*

**Q30.** For the tree below, identify the root, list all leaf nodes, and state the height of the tree.

```
        R
       / \
      A   B
     /
    C
```
*(M3, 3 marks, S25)*

**Q31.** A binary search tree is built by inserting the keys 40, 20, 60, 10 in that order. Write the search path (as a sequence of keys visited) when searching for the key 10.
*(M3, 3 marks, S29)*

**Q32.** Evaluate the expression tree below, showing the value computed at each internal node.

```
        (–)
       /   \
     (×)    4
    /   \
   5     3
```
*(M3, 3 marks, S28)*

**Q33.** Explain the two properties every binary heap must satisfy, and state whether the array `[4, 9, 6, 14, 17, 8, 11]` is a valid min-heap, with a one-line justification per check.
*(M4, 3 marks, S32)*

**Q34.** Repeatedly removing the root of a min-heap and re-heapifying produces the items in ascending order. Name the sorting algorithm built on this idea and state its time complexity.
*(M4, 3 marks, S36)*

**Q35.** Four print jobs arrive with priorities: J1 = 3, J2 = 1, J3 = 4, J4 = 2 (a smaller number means higher priority). Write the order in which a priority queue processes them, and state one difference from a normal FIFO queue.
*(M4, 3 marks, S31)*

---

## Section C — Long-Answer / Application Questions (5 questions × 7 marks = 35 marks)

**Q36.** A developer must sort data in three situations: (i) a small list that must be sorted with the fewest possible data swaps; (ii) a log file where records with equal timestamps must keep their original relative order; (iii) a very large list stored on a device where extra memory is scarce.
*(M1, 7 marks, S13)*

(a) For each situation, choose a sorting algorithm studied in this course and give one reason per choice. (4 marks, S14)

(b) One of the three situations specifically *requires* stability and one is unaffected by it. Explain which is which and why. (3 marks, S13)

**Q37.** *(M1, 7 marks, S10)*

(a) Trace selection sort on the list `[42, 9, 57, 23, 68, 14]`: show the list after each pass and state the total swap count. (4 marks, S6)

(b) Merge sort splits the list `[20, 7, 33, 4, 18]` repeatedly. Show the split levels down to single elements, and state merge sort's overall time complexity. (3 marks, S10)

**Q38.** The keys 22, 33 and 44 are inserted, one after another, into a hash table of size 11 with $h(k) = k \bmod 11$ that resolves collisions by quadratic probing ($1^2, 2^2, 3^2, \ldots$)
*(M2, 7 marks, S19)*

(a) Insert the keys 22, 33 and 44 in that order. Show the home slot, any probes, and the final slot of each key. (4 marks)

(b) After these insertions the table holds 9 keys in 11 slots. Compute the load factor, and explain what action an open-addressing table should take when it grows too large. (3 marks, S22)

**Q39.** Consider the tree below.
*(M3, 7 marks, S27)*

```
        T
       / \
      A   B
     / \    \
    C   D    E
```

(a) Write the preorder, inorder and postorder traversals of this tree. (3 marks, S26)

(b) Construct the expression tree for the infix expression `(4 + 6) × 3 − 8`, and evaluate it bottom-up showing each internal node's value. (4 marks, S28)

**Q40.** *(M4, 7 marks, S33)*

(a) Stored as the array `[7, 12, 18, 25]`, this min-heap receives one more value, 4. Show the array after each swap of the percolate-up, then write the final array. (4 marks, S33)

(b) An operating system queue holds the tasks below; a smaller number means higher priority. Write the processing order under a priority queue, and explain one advantage of a priority queue over a FIFO queue for this workload. (3 marks, S31)

| Task | Priority |
|---|---|
| P1 | 3 |
| P2 | 1 |
| P3 | 4 |
| P4 | 2 |

---

## Answer Key

### Section A
- **Q1.** $n$ comparisons; O($n$) — the absent-item case forces a comparison with every element.
- **Q2.** *cannot* (would) — once a larger element than the target is seen in an ordered list, the target cannot appear later.
- **Q3.** sorted — binary search's halving depends on being able to discard a half based on a comparison with the midpoint.
- **Q4.** O(log $n$) — each comparison halves the remaining interval.
- **Q5.** merging — pairwise comparison of the front elements of the two sorted halves.
- **Q6.** pivot — partition places the pivot at its final sorted position.
- **Q7.** smallest — an extreme pivot splits the list into sizes $0$ and $n-1$, giving $n$ levels of recursion.
- **Q8.** reduced — shell sort finishes with gap = 1, a plain insertion sort on a nearly-sorted list.
- **Q9.** slot (index/bucket) — the hash value is the storage location.
- **Q10.** number of slots (table size) — $\lambda = \text{items}/\text{slots}$.
- **Q11.** clustering — contiguous occupied slots lengthen later probe sequences.
- **Q12.** $k \bmod m$ — the remainder upon division by the table size.
- **Q13.** chain (linked list) — all colliding keys share the slot's chain.
- **Q14.** leaf — zero children.
- **Q15.** $2^i$ — each level doubles because every node has at most two children.
- **Q16.** smaller (less) than the node's key — the BST ordering property.
- **Q17.** skewed (degenerate) tree resembling a linked list — each inserted key becomes the right child of the previous one.
- **Q18.** priority — dequeue order is by priority, not arrival.
- **Q19.** root — the min-heap's smallest element is always at the root.
- **Q20.** O($n$) — one downward percolation per non-leaf, cheapest at the shallow top levels where most nodes cannot move far.

### Section B
- **Q21.** Pass 1 → `[4, 13, 8, 15, 27]`; pass 2 → `[4, 8, 13, 15, 27]`; pass 3 → no exchanges, algorithm stops. Total swaps = 4, passes = 3. (splits: 1 + 1 + 1)
- **Q22.** Worked per pass: pass 1 min = 6, swap with 29 → `[6, 10, 14, 37, 29]`; pass 2 min = 10, already in place; pass 3 min = 14, already in place; pass 4 min = 29, swap with 37 → `[6, 10, 14, 29, 37]`; pass 5 min = 37, already in place. Final `[6, 10, 14, 29, 37]`; swaps = 2 — at most $n-1$ swaps total. (splits: 2 for trace + 1 for count)
- **Q23.** 0 shifts — every element is already ≥ its predecessor, so each insertion places immediately; best case O($n$). (splits: 1 + 2)
- **Q24.** `[1, 3, 8, 11, 19, 20]`. Merge rule: repeatedly compare the front elements of the two lists and output the smaller one. (splits: 2 + 1)
- **Q25.** `[("C3", 2), ("A2", 4), ("B1", 4)]` — A2 stays before B1. Stability = equal keys keep their original relative order. Selection sort is **not** stable (long-distance swaps can reorder equal keys). (splits: 1 + 1 + 1)
- **Q26.** $25 \bmod 11 = 3$; $43 \bmod 11 = 10$; $87 \bmod 11 = 10$. (Note 43 and 87 collide — a collision, resolved by probing or chaining.) (splits: 1 + 1 + 1)
- **Q27.** $12 \bmod 7 = 5$, $25 \bmod 7 = 4$, $33 \bmod 7 = 5$, $47 \bmod 7 = 5$, $56 \bmod 7 = 0$. Chains: slot 0 → 56; slot 4 → 25; slot 5 → 12 → 33 → 47. (splits: 1 hash per key up to 2, chain listing 1)
- **Q28.** `put(key, value)` stores/updates the value under the key; `get(key)` returns the stored value (or signals absence). Example: `put("id7", 90)`; `get("id7")` → 90. (splits: 1 + 1 + 1)
- **Q29.** Rehashing: when $\lambda$ passes a threshold, allocate a larger table (commonly the next prime ≈ 2× old size) and re-insert every item because slot positions change. New size should be a prime larger than $2 \times 11$ (e.g. 23). (splits: 1 + 1 + 1)
- **Q30.** Root = R. Leaves = C, B. Height = 2 (longest path R→A→C has 2 edges). (splits: 1 + 1 + 1)
- **Q31.** Path: 40 → 20 → 10 (three keys visited). (splits: 3, one per edge decision)
- **Q32.** Leaf values 5, 3 → node × gives $5 \times 3 = 15$; then $15 - 4 = 11$. Result **11**. (splits: 1 per internal node, 3 total)
- **Q33.** Properties: (1) completeness — every level full except possibly the last, filled left to right; (2) heap-order — every parent ≤ its children (min-heap). Check `[4, 9, 6, 14, 17, 8, 11]`: 9, 6 ≤ 4 ✓; 14, 17 ≤ 9 ✓; 8, 11 ≤ 6 ✓ → valid min-heap. (splits: 1 + 1 + 1)
- **Q34.** Heap sort; O($n \log n$) — each of $n$ deletions costs at most O(log $n$).
- **Q35.** Order: J2 (1) → J4 (2) → J1 (3) → J3 (4). FIFO would process J1 first regardless of priority. (splits: 2 + 1)

### Section C
- **Q36.** (a) (i) Selection sort — at most $n-1$ swaps, the minimum among the simple sorts. (ii) Merge sort — stable, so equal timestamps keep their order. (iii) Selection sort (or insertion sort) — sorts in place, O(1) extra memory. (splits: 4, one per situation + 1 for any correct extra justification)
  (b) Situation (ii) requires stability (equal-key order is part of the requirement); (i) and (iii) involve distinct or order-irrelevant keys, so stability is irrelevant there. (splits: 1 + 1 + 1)
- **Q37.** (a) Pass 1: min 9 ↔ 42 → `[9, 42, 57, 23, 68, 14]`; pass 2: min 14 ↔ 42 → `[9, 14, 57, 23, 68, 42]`; pass 3: min 23 ↔ 57 → `[9, 14, 23, 57, 68, 42]`; pass 4: min 42 ↔ 57 → `[9, 14, 23, 42, 68, 57]`; pass 5: min 57 ↔ 68 → `[9, 14, 23, 42, 57, 68]`. Swaps = 5. (splits: 3 for trace + 1 for count)
  (b) Splits: `[20, 7] | [33, 4, 18]` → `[20] [7]` and `[33] [4, 18]` → `[4] [18]`; re-merging gives `[7, 20]`, `[4, 18]`, `[4, 7, 18, 20, 33]`. Complexity O($n \log n$). (splits: 2 + 1)
- **Q38.** (a) 22 → home 0, placed at 0. 33 → home 0, occupied; probe $1^2 = 1$ → slot 1. 44 → home 0, occupied; probe $1^2$ → slot 1 occupied; probe $2^2 = 4$ → slot 4. Final: slot 0 = 22, slot 1 = 33, slot 4 = 44. (splits: 1 + 1 + 2)
  (b) $\lambda = 9/11 \approx 0.82$. With $\lambda$ this high an open-addressing table should rehash: allocate a larger table (≈ next prime after $2m$, e.g. 23) and re-insert all keys. (splits: 1 + 2)
- **Q39.** (a) Preorder: T, A, C, D, B, E. Inorder: C, A, D, T, B, E. Postorder: C, D, A, E, B, T. (splits: 1 + 1 + 1)
  (b) Tree: root `−`; left child `×` with children `+` (leaves 4, 6) and leaf 3; right leaf 8. Values: `+` = 10, `×` = 30, root = $30 - 8 = 22$. (splits: 2 for tree + 2 for evaluation)
- **Q40.** (a) Insert 4 as the last element: `[7, 12, 18, 25, 4]`. Parent of 4 is 12 → swap → `[7, 4, 18, 25, 12]`. Parent 7 > 4 → swap → `[4, 7, 18, 25, 12]`. Final array `[4, 7, 18, 25, 12]`. (splits: 1 for placement + 1 per swap + 1 for final array)
  (b) Order: P2 (1) → P4 (2) → P1 (3) → P3 (4). Advantage: urgent tasks are served first regardless of arrival time, so latency for high-priority work does not depend on queue length. (splits: 2 + 1)
