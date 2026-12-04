---
syllabus: dsa-sorting-searching-trees
run: run-001_2026-12-04
difficulty: medium
paper_number: 2
marks: 100
duration_hours: 3
modules_covered: 4
question_types: [fill-in-the-blank, short answer, trace, numerical, compare/contrast, case study]
qa_verdict: ACCEPTED
reviewer_score: "76/90"
---

# Data Structures & Algorithms — End-Semester Examination
**Paper 2 (Medium) · Total marks: 100 · Duration: 3 hours**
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

**Q1.** In a sequential search over an ordered list, an *absent* key costs fewer comparisons than in an unordered list because the search stops as soon as it examines a value __________ than the target.
*(M1, 1 mark, S2)*

**Q2.** A binary search over a list of about 1000 items needs at most roughly __________ comparisons to find any present item.
*(M1, 1 mark, S4)*

**Q3.** With the short-bubble optimization, bubble sort's best case (an already-sorted list) costs only one pass and O(___) time.
*(M1, 1 mark, S5)*

**Q4.** Selection sort performs exactly one swap per pass at most, so its total number of swaps never exceeds __________ .
*(M1, 1 mark, S6)*

**Q5.** Shell sort works by performing insertion sorts on sublists whose elements are a fixed __________ apart, halving the gap each pass.
*(M1, 1 mark, S8)*

**Q6.** Merge sort is not in-place: merging two sublists requires an additional array whose size is proportional to __________ .
*(M1, 1 mark, S10)*

**Q7.** In quick sort's partition step, the position where the left and right markers cross is called the __________ , and the pivot is swapped into it.
*(M1, 1 mark, S11)*

**Q8.** Merge sort is __________ (stable/unstable) but not in-place, whereas quick sort is in-place but typically __________ (stable/unstable).
*(M1, 1 mark, S13)*

**Q9.** Hashing aims to reach the search cost of O(___) by computing a key's storage position instead of comparing it against every item.
*(M2, 1 mark, S15)*

**Q10.** A load factor approaching 1 in an open-addressing hash table makes probe sequences __________ (longer/shorter), degrading performance.
*(M2, 1 mark, S17)*

**Q11.** The long runs of occupied slots created by linear probing are called __________ clusters.
*(M2, 1 mark, S18)*

**Q12.** In separate chaining, a lookup for an absent key still costs O(___) comparisons on average within a chain of length $c$.
*(M2, 1 mark, S20)*

**Q13.** The map ADT operation that removes a key together with its associated value is called __________ .
*(M2, 1 mark, S21)*

**Q14.** A binary tree in which every node has exactly zero or two children is called a __________ binary tree.
*(M3, 1 mark, S24)*

**Q15.** Traversing a binary search tree in __________ order visits the keys in ascending sorted order.
*(M3, 1 mark, S29)*

**Q16.** Inserting an already-sorted sequence into a binary search tree makes every insert a right-child insert, so search and insert degrade to O(___) .
*(M3, 1 mark, S30)*

**Q17.** The postorder traversal of an expression tree produces the __________ form of the expression.
*(M3, 1 mark, S26)*

**Q18.** A binary heap is always stored in an array as a __________ binary tree, which is why an element at index $i$ has children at $2i+1$ and $2i+2$.
*(M4, 1 mark, S32)*

**Q19.** When inserting into a min-heap, the new element moves __________ (up/down) the tree until its parent is no longer larger.
*(M4, 1 mark, S33)*

**Q20.** In delete-min, the heap's last element is temporarily moved to the root and then percolates __________ (up/down) to restore the heap property.
*(M4, 1 mark, S34)*

---

## Section B — Short-Answer Questions (15 questions × 3 marks = 45 marks)

**Q21.** An ordered list is `[5, 9, 16, 23, 31, 40, 47]`. Sequentially search for the key 40 and state the number of comparisons used; then search for the absent key 38 and state how many comparisons the ordered search needs before stopping.
*(M1, 3 marks, S1)*

**Q22.** Binary search with $h(k)$ midpoint rule is applied to `[8, 15, 22, 31, 40, 47, 53, 66, 78]`. For the target 53, list the midpoints examined and the number of comparisons; repeat for the target 47.
*(M1, 3 marks, S3)*

**Q23.** Two sorts run on `[23, 7, 41, 15, 29, 8]`: bubble sort (with the short-bubble optimization) and selection sort. State the number of swaps each performs in total, and which sort performs fewer data moves and why.
*(M1, 3 marks, S6)*

**Q24.** Run insertion sort on `[31, 4, 26, 19, 48, 10]`. Show the state of the list after each element is inserted, and state the total number of shifts.
*(M1, 3 marks, S7)*

**Q25.** Quick sort uses its first element as the pivot. Partition the list `[24, 38, 15, 42, 9, 31, 27]`: show the sublist after the partition swaps, give the pivot's final index, and explain what the pivot's position tells us about the final sorted list.
*(M1, 3 marks, S12)*

**Q26.** A hash table uses the folding method on the number 436-555-4601 (grouped into two-digit pieces 43, 65, 54, 60, 1). Sum the pieces, then compute the final slot with the remainder method and table size 11.
*(M2, 3 marks, S16)*

**Q27.** A hash table holds 12 items in 16 slots. Compute the load factor, and state what happens to average search cost as this value approaches 1.
*(M2, 3 marks, S17)*

**Q28.** Five keys — 22, 33, 44, 56 and 67 — are inserted in order into a quadratic-probing hash table of size 11, where $h(k) = k \bmod 11$. Give the final slot of each key.
*(M2, 3 marks, S19)*

**Q29.** Keys 20, 30, 41, 12, 53, 64 and 75 arrive in that order at a separate-chaining hash table of size 9 with $h(k) = k \bmod 9$. Write the resulting chains, and state which single slot would slow lookups the most and why.
*(M2, 3 marks, S20)*

**Q30.** For the tree below, list the nodes at level 2, count the leaves, and state whether the tree is a full binary tree, with a one-line reason.
*(M3, 3 marks, S23)*

```
        N
       / \
      P   Q
     /   / \
    R   S   T
```

**Q31.** The tree below is stored as a list-of-lists: `['M', ['E', [], []], ['U', ['G', [], []], []]`. Write the preorder and postorder traversals implied by this representation.
*(M3, 3 marks, S25)*

**Q32.** The keys 50, 30, 70, 20, 40, 60 and 80 are inserted, in that order, into an initially empty binary search tree. Draw (or describe) the resulting tree, and write the search path for the key 60.
*(M3, 3 marks, S29)*

**Q33.** A min-heap holds `[5, 9, 11, 14, 17, 21]`. Insert the value 3: show the array after each percolate-up swap and write the final array, stating the number of swaps.
*(M4, 3 marks, S33)*

**Q34.** Starting from your final heap in Q33 (or from `[3, 9, 5, 14, 17, 21, 11]` if you could not complete Q33), perform one delete-min. Show the array after the re-percolation and state which element was removed.
*(M4, 3 marks, S34)*

**Q35.** Five tasks arrive in the order A(5), B(2), C(4), D(1), E(3); a smaller number means higher priority. Write the priority-queue processing order, and explain why a FIFO queue would give the first arrival an unfair advantage here.
*(M4, 3 marks, S31)*

---

## Section C — Long-Answer / Application Questions (5 questions × 7 marks = 35 marks)

**Q36.** *(M1, 7 marks, S10)*

(a) Merge the two sorted lists `[12, 28, 45]` and `[7, 33, 50]`, listing which comparison decides each output element. (4 marks, S9)

(b) State two reasons merge sort is preferred over quick sort for a file whose elements are mostly already in order but which must be sorted stably, and one reason it may be rejected on a memory-constrained system. (3 marks, S13)

**Q37.** *(M1, 7 marks, S14)*

(a) Partition the list `[24, 38, 15, 42, 9, 31, 27]` with the first element as pivot (left/right marker method). Show the array after each marker swap and after the pivot placement. (3 marks, S11)

(b) Using your partition result, write the two sublists quick sort recurses into, and explain how a pivot that always lands at the end of the sublist changes quick sort's complexity. (4 marks, S12)

**Q38.** A hash table has size 13 and uses linear probing with $h(k) = k \bmod 13$. The keys 34, 47, 60 and 21 are inserted in order.
*(M2, 7 marks, S18)*

(a) Show the home slot, probe steps and final slot of each key, and count how many collisions occur in total. (4 marks)

(b) Compute the table's load factor after these four insertions, and explain the term *primary clustering* using your own trace as the example. (3 marks, S17)

**Q39.** *(M3, 7 marks, S27)*

(a) Build the expression tree for the infix expression `(9 − 3) × (4 + 5)`, and evaluate it bottom-up, showing each internal node's value. (4 marks, S28)

(b) Derive both the postfix and the prefix form of the expression from your tree. (3 marks, S26)

**Q40.** *(M4, 7 marks, S34)*

(a) A min-heap is stored as `[6, 10, 12, 25, 17, 30]`. Perform one delete-min: show the array immediately after moving the last element to the root and after every percolate-down swap, and give the final array. (4 marks, S33)

(b) A web server receives requests with priorities: R1(3), R2(1), R3(2), R4(1), R5(4) (smaller = more urgent). Write the processing order under a priority queue that serves higher priority first and, among equal priorities, keeps FIFO order. Justify your tie handling. (3 marks, S31)

---

## Answer Key

### Section A
- **Q1.** *greater (larger)* — an ordered search may stop at the first element beyond the target's would-be position.
- **Q2.** 10 — $2^{10} = 1024$, so $\lceil \log_2 1000 \rceil = 10$.
- **Q3.** O($n$) — one clean pass with zero exchanges proves sortedness.
- **Q4.** $n-1$ — one swap or none per pass, over $n-1$ passes.
- **Q5.** gap (interval/distance) — sublists are formed by stride equal to the gap.
- **Q6.** $n$ (the list size) — the merge buffer is linear in input size.
- **Q7.** split point — the crossing index is the pivot's final position.
- **Q8.** stable / unstable — merge preserves equal-key order; quick's long-distance swaps do not.
- **Q9.** O(1) — position computed directly from the key.
- **Q10.** longer — more occupied slots mean more probes per lookup.
- **Q11.** primary — self-reinforcing contiguous runs under linear probing.
- **Q12.** O($c$) — a chain scan is linear in the chain's length.
- **Q13.** delete (remove) — the key–value pair is removed by key.
- **Q14.** full — every internal node has exactly two children.
- **Q15.** inorder — left-root-right yields ascending keys in a BST.
- **Q16.** O($n$) — the tree degenerates to a linked list of height $n-1$.
- **Q17.** postfix — leaves (operands) print before their operator node.
- **Q18.** complete — the array layout has no holes, exactly matching completeness.
- **Q19.** up — while the parent is larger, parent and child swap upward.
- **Q20.** down — it sinks until both children are ≥ it.

### Section B
- **Q21.** Key 40: 6 comparisons (5, 9, 16, 23, 31, 40). Key 38: 6 comparisons (stops after examining 40, the first value greater than 38, instead of scanning 47) — one comparison fewer than the unordered case. (splits: 2 + 1)
- **Q22.** Target 53: mids 40 (idx 4), 53 (idx 6) → found in 2 comparisons. Target 47: mids 40 (idx 4), 53 (idx 6), 47 (idx 5) → found in 3 comparisons. (splits: 2 for first trace + 1 for second)
- **Q23.** Bubble sort on `[23, 7, 41, 15, 29, 8]` (short-bubble): 8 swaps over 5 passes. Selection sort: 4 swaps. Selection sort performs fewer data moves because it makes at most one swap per pass, whereas bubble sort swaps on every inverted adjacent pair. (splits: 1 + 1 + 1)
- **Q24.** Insert 4: `[4, 31, 26, 19, 48, 10]` (1 shift); insert 26: `[4, 26, 31, 19, 48, 10]` (1); insert 19: `[4, 19, 26, 31, 48, 10]` (2); insert 48: unchanged (0); insert 10: `[4, 10, 19, 26, 31, 48]` (4). Total shifts = 8. (splits: 2 for trace + 1 for count)
- **Q25.** Pivot 24; left mark stops at 38 (idx 1), right mark stops at 9 (idx 4) → swap → `[24, 9, 15, 42, 38, 31, 27]`; markers cross (left at 42, right at 15) → swap pivot with index 2 → `[15, 9, 24, 42, 38, 31, 27]`. Pivot's final index = 2. Meaning: 24 is in its final sorted position; everything left is smaller, everything right is larger. (splits: 2 + 1)
- **Q26.** $43 + 65 + 54 + 60 + 1 = 223$; $223 \bmod 11 = 3$. Final slot 3. (splits: 1 + 2)
- **Q27.** $\lambda = 12/16 = 0.75$. As $\lambda \to 1$, probe sequences lengthen and average search cost rises towards O($n$). (splits: 2 + 1)
- **Q28.** 22 → slot 0. 33 → home 0 occupied, probe $1^2$ → slot 1. 44 → home 0, probes: slot 1 occupied, $2^2 = 4$ → slot 4. 56 → home 1, probe $1^2$ → slot 2. 67 → home 1, slot 2 occupied, $2^2 = 4$ → slot 5. Final: 0:22, 1:33, 2:56, 4:44, 5:67. (splits: 3)
- **Q29.** 20→2; 30→3; 41→5; 12→3; 53→8; 64→1; 75→3. Chains: 1:[64], 2:[20], 3:[30, 12, 75], 5:[41], 8:[53]. Slot 3 is slowest — its chain holds 3 keys, so a lookup may need 3 comparisons. (splits: 2 + 1)
- **Q30.** Level 2 nodes: R, S, T. Leaves: R, S, T. Not a full binary tree — node P has exactly one child. (splits: 1 + 1 + 1)
- **Q31.** Representation order is root, left subtree, right subtree → Preorder: M, E, U, G. Postorder: E, G, U, M. (splits: 2 + 1)
- **Q32.** Tree: 50 root; left 30 (children 20, 40); right 70 (children 60, 80). Search path for 60: 50 → 70 → 60. (splits: 2 + 1)
- **Q33.** Insert 3 at index 6: `[5, 9, 11, 14, 17, 21, 3]`. Parent of index 6 is 11 → swap → `[5, 9, 3, 14, 17, 21, 11]`. Parent of index 2 is 5 → swap → `[3, 9, 5, 14, 17, 21, 11]`. Swaps = 2. (splits: 2 + 1)
- **Q34.** Remove root 3; move last element 11 to root: `[11, 9, 5, 14, 17, 21]`. Children of 11 are 9 and 5 → swap with 5 → `[5, 9, 11, 14, 17, 21]`; index 2 now has no children → stop. Removed element: 3. Final array `[5, 9, 11, 14, 17, 21]`. (splits: 2 + 1)
- **Q35.** Order: D(1) → B(2) → E(3) → C(4) → A(5). A FIFO queue would run A first purely because it arrived first, even though it has the lowest priority; priority queueing decouples service order from arrival order. (splits: 2 + 1)

### Section C
- **Q36.** (a) Compare 12 vs 7 → out 7; 12 vs 33 → out 12; 28 vs 33 → out 28; 45 vs 33 → out 33; 45 vs 50 → out 45; remaining 50 → out. Result `[7, 12, 28, 33, 45, 50]`. (splits: 3 for merge + 1 for comparisons shown)
  (b) Preferred: merge sort is stable (equal keys keep order — needed for multi-key sorting) and its O($n \log n$) guarantee holds even for partially ordered data. Rejected reason: it needs an O($n$) auxiliary buffer, which a memory-constrained system may not afford. (splits: 2 + 1)
- **Q37.** (a) Pivot 24; left stops at 38, right stops at 9 → swap → `[24, 9, 15, 42, 38, 31, 27]`; left stops at 42 (idx 3), right passes to 15 (idx 2) → crossed → place pivot at idx 2 → `[15, 9, 24, 42, 38, 31, 27]`. (splits: 2 for trace + 1 for final array)
  (b) Left sublist `[15, 9]`, right sublist `[42, 38, 31, 27]`. If every pivot lands at the end of its sublist, each partition peels off one element only, recursion depth becomes $n$, and quick sort degrades to O($n^2$). (splits: 1 + 3)
- **Q38.** (a) 34 → home 8, placed at 8. 47 → home 8 occupied → probe slot 9. 60 → home 8 occupied → probe 9 occupied → probe 10. 21 → home 8 occupied → probes 9, 10 occupied → probe 11. Total collisions = 1 + 2 + 3 = 6. Final: 8:34, 9:47, 10:60, 11:21. (splits: 3 + 1)
  (b) $\lambda = 4/13 \approx 0.31$. Primary clustering: keys 47, 60 and 21 all wanted slot 8 and were forced into the very slots the earlier keys had just filled, lengthening the occupied run 8–11 and raising future probe counts — exactly the pattern in (a). (splits: 1 + 2)
- **Q39.** (a) Tree: root `×`; left `−` (leaves 9, 3), right `+` (leaves 4, 5). Values: `−` = 6, `+` = 9, root = $6 \times 9 = 54$. (splits: 2 + 2)
  (b) Postfix: `9 3 - 4 5 + *`. Prefix: `* - 9 3 + 4 5`. (splits: 2 + 1)
- **Q40.** (a) Remove 6; move 30 to root: `[30, 10, 12, 25, 17]`. Children 10, 12 → swap with 10 → `[10, 30, 12, 25, 17]`; children of 30 are 25, 17 → swap with 17 → `[10, 17, 12, 25, 30]`. (splits: 1 for move + 2 for swaps + 1 for final array)
  (b) Order: R2(1) → R4(1) → R3(2) → R1(3) → R5(4). Tie handling: R2 and R4 share priority 1, so FIFO among equals keeps R2 (earlier arrival) first — without that rule the order within a priority class would be arbitrary. (splits: 2 + 1)
