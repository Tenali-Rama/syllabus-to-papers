---
syllabus: dsa-sorting-searching-trees
run: run-001_2026-12-04
difficulty: hard
paper_number: 3
marks: 100
duration_hours: 3
modules_covered: 4
question_types: [fill-in-the-blank, short answer, trace, numerical, derivation, compare/contrast, case study]
qa_verdict: ACCEPTED
reviewer_score: "76/90"
---

# Data Structures & Algorithms — End-Semester Examination
**Paper 3 (Hard) · Total marks: 100 · Duration: 3 hours**
| Instructions | |
|---|---|
| Answer ALL questions in all three sections | |
| Calculators | Non-programmable calculators are permitted |
| Negative marking | None |
| Section A recording | Write the single word/term that fills each blank on your answer sheet against the question number |
| Symbols | $n$ = number of input items; table size = number of hash-table slots; levels are counted from the root at level 0; "first-element pivot" means the textbook left/right-marker partition |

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

**Q1.** On average, sequential search of an unordered $n$-item list examines __________ items before finding a present target.
*(M1, 1 mark, S1)*

**Q2.** Searching an ordered list sequentially for an absent key stops early, at the first element __________ than the target.
*(M1, 1 mark, S2)*

**Q3.** A binary search of an $n$-item list makes at most $\lceil \log_2 n \rceil + 1$ comparisons; for $n = 100$ this bound evaluates to __________ .
*(M1, 1 mark, S4)*

**Q4.** The short-bubble optimization lets bubble sort terminate after a pass in which __________ exchanges occurred.
*(M1, 1 mark, S5)*

**Q5.** Insertion sort's running time is proportional to the number of __________ pairs in the input, which is why nearly-sorted inputs run almost linearly.
*(M1, 1 mark, S7)*

**Q6.** Merge sort combines the two sorted halves of a list into a single sorted list by the operation called __________ , and because that operation runs in linear time at each of about $\log_2 n$ levels, its total running time is O(___) .
*(M1, 1 mark, S9, S10)*

**Q7.** Quick sort's worst case O($n^2$) arises when every partition splits the sublist into sizes __________ and $n-1$.
*(M1, 1 mark, S12)*

**Q8.** An in-place sorting algorithm uses at most __________ extra memory beyond the input array.
*(M1, 1 mark, S13)*

**Q9.** A hash function maps the space of possible keys onto the much smaller space of table __________ .
*(M2, 1 mark, S15)*

**Q10.** In the mid-square method, the key is squared and the hash value is extracted from the __________ of the square.
*(M2, 1 mark, S16)*

**Q11.** An open-addressing table should rehash once its load factor exceeds roughly __________ (a common design threshold).
*(M2, 1 mark, S17)*

**Q12.** Linear probing's primary clustering occurs because collisions concentrate items into __________ runs of occupied slots.
*(M2, 1 mark, S18)*

**Q13.** Quadratic probing eliminates primary clustering but leaves __________ clustering: keys hashing to the same home slot still follow identical probe sequences.
*(M2, 1 mark, S19)*

**Q14.** The height of a node in a tree is the number of __________ on the longest downward path from that node to a leaf.
*(M3, 1 mark, S23)*

**Q15.** In a binary tree, level $i$ (root at level 0) holds at most $2^{i}$ nodes; consequently a tree of height $h$ holds at most $2^{h+1} - \_$ nodes in total.
*(M3, 1 mark, S24)*

**Q16.** An __________ traversal of a binary search tree emits the keys in sorted order.
*(M3, 1 mark, S26)*

**Q17.** A binary search tree built from sorted input degenerates to O(___) search because the tree becomes a chain.
*(M3, 1 mark, S30)*

**Q18.** A priority queue's dequeue operation removes the element with the most extreme priority rather than the element stored __________ .
*(M4, 1 mark, S31)*

**Q19.** When a new element is inserted into a min-heap, it is appended at the end and then percolates __________ (up/down) while its parent holds a larger value.
*(M4, 1 mark, S33)*

**Q20.** Building a heap bottom-up from the last parent costs O(___) overall, not the O($n \log n$) of repeated insertion.
*(M4, 1 mark, S35)*

---

## Section B — Short-Answer Questions (15 questions × 3 marks = 45 marks)

**Q21.** The ordered list `[7, 16, 28, 34, 41, 52, 63, 90]` is searched sequentially for the absent key 45. State which element the search examines last, and how many comparisons the ordered search uses — compared with 8 for an unordered list.
*(M1, 3 marks, S1)*

**Q22.** Binary search (first-element pivot midpoint rule: $\text{mid} = \lfloor(\text{lo}+\text{hi})/2\rfloor$) runs on `[7, 16, 28, 34, 41, 52, 63, 90]` for the target 90. List every midpoint examined with its index, give the comparison count, and write the recurrence relation for binary search's comparison count $C(n)$.
*(M1, 3 marks, S3)*

**Q23.** Bubble sort (short-bubble) and selection sort both run on `[42, 9, 57, 23, 68, 14]`. Give the total swaps for each sort, and then state which of the two you would choose for a memory-constrained embedded device, with one reason.
*(M1, 3 marks, S5, S6, S14)*

**Q24.** (a) Insertion sort runs on the nearly-sorted list `[5, 8, 12, 10, 19, 25, 22, 30]`. State the number of shifts and explain why this input is insertion sort's near-best case. (2 marks, S7)
(b) Name a sorting algorithm that reduces the number of long-distance shifts before its final pass, and state the mechanism. (1 mark, S8)
*(M1, 3 marks, S7)*

**Q25.** Quick sort with a first-element pivot partitions `[47, 12, 63, 25, 58, 6, 39, 71]`. Show the array after each marker swap and after placing the pivot, give the pivot's final index, and write the two sublists that the recursion then processes.
*(M1, 3 marks, S11)*

**Q26.** A hash table of size 100 uses the mid-square method. Compute the hash values of the keys 54 and 77 (square the key, take the middle two digits of the 4-digit square).
*(M2, 3 marks, S16)*

**Q27.** A map ADT backed by a hash table currently stores 78 entries in 96 slots. Compute the load factor and state whether the table should rehash under a 0.75 policy threshold; if so, name a suitable new table size.
*(M2, 3 marks, S17, S22)*

**Q28.** A hash table of size 11 uses linear probing with $h(k) = k \bmod 11$. Insert 50, 64, 25, 43, 102 in order. Give the final slot of every key and count the total collisions.
*(M2, 3 marks, S18)*

**Q29.** A map implemented as a hash table of size 11 with separate chaining receives `put(34, "a"), put(12, "b"), put(45, "c"), put(23, "d"), put(56, "e"), put(67, "f"), put(78, "g"), put(90, "h")` with $h(k) = k \bmod 11$. Write the chain that holds the most keys, state the cost of `get(12)` in comparisons, and explain what a map's `get` returns for an absent key.
*(M2, 3 marks, S20, S21)*

**Q30.** A binary tree has 4 levels (levels 0–3, root at level 0). Compute the maximum number of nodes the tree can hold, stating the formula used; also state the maximum number of nodes on level 5 of any binary tree.
*(M3, 3 marks, S24)*

**Q31.** A tree is stored as nodes-and-references: root `K`; `K.left = F` (leaf), `K.right = W`; `W.left = R` (leaf), `W.right = Z` (leaf). Write the preorder, inorder and postorder traversals.
*(M3, 3 marks, S25)*

**Q32.** The postfix expression `8 3 - 4 2 + *` is converted to an expression tree. Draw (or describe) the tree, evaluate it, and write the equivalent infix expression with any necessary parentheses.
*(M3, 3 marks, S28)*

**Q33.** Determine whether the array `[11, 26, 14, 31, 20, 42, 18, 38]` is a valid min-heap by checking every parent–child pair; state the conclusion explicitly.
*(M4, 3 marks, S32)*

**Q34.** Perform one delete-min on `[11, 26, 14, 31, 20, 42, 18, 38]` (a valid min-heap). Show the array after moving the last element to the root and after every percolate-down swap, and give the final array.
*(M4, 3 marks, S34)*

**Q35.** Explain why heap sort achieves O($n \log n$): state what one delete-min costs in a heap of size $n$, and multiply out over a full sort. State one advantage heap sort has over merge sort.
*(M4, 3 marks, S36)*

---

## Section C — Long-Answer / Application Questions (5 questions × 7 marks = 35 marks)

**Q36.** *(M1, 7 marks, S12)*

(a) Partition `[31, 8, 55, 22, 49, 3, 40]` with a first-element pivot (left/right marker method). Show the array after each marker swap and after placing the pivot, and give the pivot's final index. (4 marks, S11)

(b) Suppose the same list had been sorted ascending before this partition. Show what the partition would then do and explain how this input drives quick sort towards O($n^2$). (3 marks, S12)

**Q37.** *(M1, 7 marks, S8)*

(a) Trace shell sort with gaps 4, 2, 1 on `[35, 12, 48, 6, 27, 54, 19, 41]`: show the list after the gap-4 pass, the gap-2 pass, and the final gap-1 pass. (3 marks)

(b) Explain, using your trace, why the final insertion-sort pass (gap 1) performs far fewer shifts than insertion sort applied to the original list, and state shell sort's average-case complexity class. (4 marks, S8)

**Q38.** *(M2, 7 marks, S18)*

(a) A hash table of size 13 receives the keys 26, 39, 52, 15, 48 with $h(k) = k \bmod 13$. Insert them twice: once with linear probing and once with quadratic probing. Give the final slot assignment under each scheme. (4 marks, S19)

(b) Compare the two placements from (a): which keys collided, where did each scheme push them, and why does quadratic probing reduce but not eliminate clustering? (3 marks, S19)

**Q39.** *(M3, 7 marks, S27)*

(a) Starting from the infix expression `(8 + 4) × (12 − 5) + 16 / 2`, construct its expression tree respecting normal operator precedence. Evaluate the tree bottom-up, showing every internal node's value. (4 marks, S28)

(b) The keys 45, 24, 53, 12, 37, 60 and 8 are inserted, in that order, into an initially empty binary search tree. Draw (or describe) the tree, then explain what the tree would look like if the inserts arrived as the sorted sequence 8, 12, 24, 37, 45, 53, 60 instead, and state the search complexity in each case. (3 marks, S29)

**Q40.** *(M4, 7 marks, S35)*

(a) Build a min-heap bottom-up from the array `[29, 18, 42, 7, 35, 11, 50, 24, 16]` by percolating down from the last parent. Show the array after each non-trivial percolate-down and give the final heap. Explain in one or two sentences why this build costs O($n$) rather than O($n \log n$). (4 marks)

(b) Continuing from your final heap, perform two successive delete-min operations. State each removed element and the array after the second re-percolation. What total order do repeated delete-mins emit, and what is heap sort's overall complexity? (3 marks, S36)

---

## Answer Key

### Section A
- **Q1.** $n/2$ — on average the target sits halfway through the list.
- **Q2.** greater (larger) — the ordered search can then safely declare absence.
- **Q3.** 8 — $\lceil \log_2 100 \rceil + 1 = 7 + 1 = 8$.
- **Q4.** zero (no) — a pass with no exchanges proves the list sorted.
- **Q5.** inverted (out-of-order) — each shift removes exactly one inversion.
- **Q6.** merging; O($n \log n$) — each of the $\log_2 n$ levels merges at most $n$ items in linear time.
- **Q7.** 0 — a degenerate split recurses $n$ levels deep.
- **Q8.** O(1) (constant) — a few variables' worth of extra space.
- **Q9.** slots (indices) — the key space maps onto slot positions.
- **Q10.** middle digits — e.g. $54^2 = 2916 \to 91$.
- **Q11.** 0.75 — above this, probe lengths degrade search cost.
- **Q12.** contiguous — occupied runs grow by absorbing neighbouring keys.
- **Q13.** secondary (residual) — same home slot ⇒ same $1^2, 2^2, \ldots$ probes.
- **Q14.** edges — height counts edges, not nodes.
- **Q15.** 1 — $2^0 + 2^1 + \cdots + 2^h = 2^{h+1} - 1$.
- **Q16.** inorder — left-root-right visits BST keys ascending.
- **Q17.** O($n$) — the chain has height $n-1$.
- **Q18.** first (earliest/oldest) — priority, not arrival position, decides dequeue.
- **Q19.** up — insert appends at the end and swaps upward while the parent is larger.
- **Q20.** O($n$) — most nodes sit near the leaves where percolation is short; summed heights are linear.

### Section B
- **Q21.** The last element examined is 52 (the first value greater than 45). Comparisons = 6 (7, 16, 28, 34, 41, 52) versus 8 unordered. (splits: 1 + 2)
- **Q22.** mids: index 3 → 34 (34 < 90), index 5 → 52 (52 < 90), index 6 → 63 (63 < 90), index 7 → 90 — found. Comparisons = 4. Recurrence: $C(n) = C(n/2) + 1$, $C(1) = 1$. (splits: 2 + 1)
- **Q23.** Bubble sort: 7 swaps. Selection sort: 5 swaps. Choice: selection sort — it sorts in place with O(1) extra memory (and its 5 swaps already minimise data movement). (splits: 1 + 1 + 1)
- **Q24.** (a) 2 shifts — only 10 (past 12) and 22 (past 25) are misplaced; each needs a single shift. Nearly-sorted input has few inversions, so almost every insert lands immediately. (b) Shell sort — pre-sorts widely-spaced sublists with decreasing gaps, so the final gap-1 insertion pass sees a nearly-sorted list. (splits: 2 + 1)
- **Q25.** Pivot 47; left stops at 63 (idx 2), right stops at 6 (idx 5) → swap → `[47, 12, 39, 25, 58, 6, 63, 71]`; left stops at 58 (idx 4), right stops at 6 (idx 5) → swap → `[47, 12, 39, 25, 6, 58, 63, 71]`; markers cross (left idx 5, right idx 4) → place pivot at idx 4 → `[6, 12, 39, 25, 47, 58, 63, 71]`. Pivot 47's final index = 4. Recursion sublists: `[6, 12, 39, 25]` and `[58, 63, 71]`. (splits: 2 + 1)
- **Q26.** $54^2 = 2916$ → middle two digits 91. $77^2 = 5929$ → 92. Hash values: 91 and 92. (splits: 2 + 1)
- **Q27.** $\lambda = 78/96 = 0.8125 > 0.75$ → rehash. New size: a prime larger than $2 \times 96$, e.g. 197. (splits: 2 + 1)
- **Q28.** 50 → slot 6. 64 → slot 9. 25 → slot 3. 43 → slot 10. 102 → home 3 occupied → linear probe slot 4 (1 collision). Total collisions = 1. Final: 3:25, 4:102, 6:50, 9:64, 10:43. (splits: 2 + 1)
- **Q29.** Slot 1 holds the longest chain: $34, 12, 45, 23, 56, 67, 78$ (7 keys; 90 goes to slot 2). `get(12)`: hash 12 → slot 1, scan the chain — 12 is the 2nd key → 2 comparisons. An absent key: `get` signals absence (e.g. returns `None`/raises) after scanning the whole chain. (splits: 1 + 1 + 1)
- **Q30.** Max nodes $= \sum_{i=0}^{3} 2^i = 15$. Level 5 holds at most $2^5 = 32$ nodes. (splits: 2 + 1)
- **Q31.** Preorder: K, F, W, R, Z. Inorder: F, K, R, W, Z. Postorder: F, R, Z, W, K. (splits: 1 + 1 + 1)
- **Q32.** Tree: root `*`; left `−` (leaves 8, 3), right `+` (leaves 4, 2). Values: `−` = 5, `+` = 6, root = $5 \times 6 = 30$. Infix: `(8 − 3) × (4 + 2)`. (splits: 1 + 1 + 1)
- **Q33.** Checks: children of 11 → 26, 14 ✓; of 26 → 31, 20 ✗ (20 < 26); of 14 → 42, 18 ✓. **Not a valid min-heap** — the pair (26, 20) violates heap order. (splits: 1 per subtree check + 1 conclusion)
- **Q34.** Remove 11; move 38 to root: `[38, 26, 14, 31, 20, 42, 18]`. Children of 38: 26, 14 → swap with 14 → `[14, 26, 38, 31, 20, 42, 18]`; children of 38: 42, 18 → swap with 18 → `[14, 26, 18, 31, 20, 42, 38]`. (splits: 1 for move + 1 per swap + 1 for final array)
- **Q35.** One delete-min costs O(log $n$) (one percolate-down along the height); a full sort performs $n$ of them → O($n \log n$). Advantage over merge sort: heap sort runs in place, needing O(1) extra memory. (splits: 2 + 1)

### Section C
- **Q36.** (a) Pivot 31; left stops at 55 (idx 2), right stops at 3 (idx 5) → swap → `[31, 8, 3, 22, 49, 55, 40]`; left stops at 49 (idx 4), right passes 22 and stops at 3's side → markers cross (left idx 4 > right idx 3) → place pivot at idx 3 → `[22, 8, 3, 31, 49, 55, 40]`. Pivot 31's final index = 3. (splits: 2 for swaps + 1 for placement + 1 for index)
  (b) On an already-ascending list every left-mark runs to the end without finding a larger element until the right end, so each partition moves the pivot only one position (to the sublist's far end), splitting sizes $n-1$ and 0. Depth becomes $n$ and total work is $n + (n-1) + \cdots + 1 = O(n^2)$. (splits: 1 + 2)
- **Q37.** (a) Gap-4 pass: sort index sets {0,4}, {1,5}, {2,6}, {3,7} (elements 35/27, 12/54, 48/19, 6/41) → `[27, 12, 19, 6, 35, 54, 48, 41]`. Gap-2 pass: sort {0,2,4,6} → `[19, 6, 27, 12, 35, 41, 48, 54]`, then {1,3,5,7} → `[19, 6, 27, 12, 35, 41, 48, 54]` stays after re-sorting both strides; final gap-2 array: `[19, 6, 27, 12, 35, 41, 48, 54]`. Gap-1 pass (plain insertion sort) → `[6, 12, 19, 27, 35, 41, 48, 54]`. (splits: 1 per pass)
  (b) The gap-4 and gap-2 passes move far-misplaced elements (6, 12, 19, 41, 27, 35) most of the way home with few comparisons, so the gap-1 pass runs on an almost-sorted list and performs nearly zero shifts, whereas plain insertion sort on `[35, 12, 48, 6, 27, 54, 19, 41]` must shift every inverted pair from scratch. Shell sort's average-case complexity is about O($n^{1.5}$) (between O($n$) and O($n^2$), i.e. sub-quadratic). (splits: 3 + 1)
- **Q38.** (a) Linear: 26 → 0; 39 → 0 occupied → 1; 52 → 0, probes 1, 2 → slot 2; 15 → home 2 occupied → probe 3; 48 → home 9, free → slot 9. Final linear: 0:26, 1:39, 2:52, 3:15, 9:48.
  Quadratic: 26 → 0; 39 → 0 occupied, $1^2$ → 1; 52 → 0, slot 1 occupied, $2^2 = 4$ → slot 4; 15 → home 2, free → slot 2; 48 → home 9 → slot 9. Final quadratic: 0:26, 1:39, 2:15, 4:52, 9:48. (splits: 2 + 2)
  (b) Colliding keys were 39 and 52 (both home 0). Linear probing pushed 52 immediately beside the others, extending the occupied run 0–3 (primary clustering). Quadratic probing jumped 52 to slot 4, breaking up the contiguous run, but 26 and 39 still follow the same probe sequence from home 0 — residual (secondary) clustering remains, so it reduces but does not eliminate clustering. (splits: 1 + 1 + 1)
- **Q39.** (a) Precedence: `×` and `/` bind first. Tree: root `+`; left `×` with children `+` (8, 4) and `−` (12, 5); right `/` with leaves 16, 2. Values: 8+4 = 12, 12−5 = 7, `×` = 84, 16/2 = 8, root = 84 + 8 = **92**. (splits: 2 for tree + 2 for evaluation)
  (b) Insert order 45, 24, 53, 12, 37, 60, 8: root 45; 45.left = 24 (24.left = 12 (12.left = 8), 24.right = 37); 45.right = 53 (53.right = 60). Height 3 → search O(log $n$). Sorted order 8, 12, 24, 37, 45, 53, 60: every key becomes the right child of the previous one — a right-leaning chain of height 6 → search O($n$). (splits: 1 + 2)
- **Q40.** (a) The last parent is index 3; percolate down from idx 3, then idx 2, idx 1, idx 0.
  - idx 3 (value 7; children 24, 16): 7 is already the smallest → no swap.
  - idx 2 (value 42; children 11, 50): swap with 11 → `[29, 18, 11, 7, 35, 42, 50, 24, 16]`.
  - idx 1 (value 18; children 7, 35): swap with 7 → `[29, 7, 11, 18, 35, 42, 50, 24, 16]`; 18's new children 24, 16 → swap with 16 → `[29, 7, 11, 16, 35, 42, 50, 24, 18]`.
  - idx 0 (value 29; children 7, 11): swap with 7 → `[7, 29, 11, 16, 35, 42, 50, 24, 18]`; 29's children 16, 35 → swap with 16 → `[7, 16, 11, 29, 35, 42, 50, 24, 18]`; 29's children 24, 18 → swap with 18 → `[7, 16, 11, 18, 35, 42, 50, 24, 29]`.
  **Final heap: `[7, 16, 11, 18, 35, 42, 50, 24, 29]`.**
  Cost argument: the build performs one percolate-down per non-leaf node, and a node's work is bounded by its height; since $\sum_{v} \text{height}(v) = O(n)$ in a complete tree, the total is O($n$). (splits: 2 for trace + 1 for final heap + 1 for cost argument)

  (b) Delete-min 1: remove 7, move 29 to root → `[29, 16, 11, 18, 35, 42, 50, 24]`; children of 29 are 16, 11 → swap with 11 → `[11, 16, 29, 18, 35, 42, 50, 24]`; index 2 now has children 42, 50, both larger → stop. Removed: 7.
  Delete-min 2: remove 11, move last element 24 to root → `[24, 16, 29, 18, 35, 42, 50]`; children of 24 are 16, 29 → swap with 16 → `[16, 24, 29, 18, 35, 42, 50]`; 24's children 18, 35 → swap with 18 → `[16, 18, 29, 24, 35, 42, 50]`. Removed: 11.
  Repeated delete-mins emit ascending order; heap sort is O($n \log n$) overall. (splits: 1 per delete + 1 for order/complexity)
