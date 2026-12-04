# Study Starter — Data Structures & Algorithms (Sorting, Searching, Trees, Heaps)
**Read this before the Easy paper. Revisit after each attempt.**

## How to use this file
Read one module at a time, work the mini-examples on paper, then attempt the Easy paper. Mark what you got wrong, come back to those sub-topics, then move on.

## Module 1 — Searching & Sorting

### S1 — Sequential search (unordered)
- **What it is:** scan items left to right until found; worst case $n$ comparisons, O($n$).
- **Worked mini-example:** search 8 in `[4, 8, 15]` → 2 comparisons (positions 1). Search 99 → 3 comparisons.
- **Pitfall:** best case is 1 comparison (first item), worst is $n$ — don't say "always $n/2$".
- **Self-check:** worst-case comparisons in a 12-item list? *(Answer: 12.)*

### S2 — Sequential search (ordered)
- **What it is:** in a sorted list, an absent target is detected at the first element greater than it — stop early.
- **Worked mini-example:** search 25 in `[10, 20, 30]` → after seeing 30 (> 25) stop; 3 comparisons, target absent.
- **Pitfall:** ordering only helps the *absent-key* case; a present key costs the same as unordered.
- **Self-check:** does sorting help a sequential search that finds a present item faster? *(No.)*

### S3 — Binary search mechanics
- **What it is:** repeatedly compare the target with the midpoint of the remaining interval; discard half each step. Requires a **sorted** list.
- **Worked mini-example:** `[2, 5, 9, 14, 20]`, target 14: mid index 2 → 9 < 14 → right half; mid index 3 → found, 2 comparisons.
- **Pitfall:** binary search on an unsorted list silently gives wrong answers — sorting is a prerequisite, not an option.
- **Self-check:** which index is the first midpoint of indices 0–7? *(mid = 3.)*

### S4 — Binary search complexity
- **What it is:** recurrence $C(n) = C(n/2) + 1$ → O(log $n$); 1000 items ≈ 10 comparisons.
- **Worked mini-example:** $n = 16$ → at most 5 comparisons ($2^4 = 16$, +1 for the last single element).
- **Pitfall:** it's $\log_2$, not $\log_{10}$, and the bound counts *comparisons*, not items scanned.
- **Self-check:** bound for $n = 64$? *(7 comparisons.)*

### S5 — Bubble sort
- **What it is:** repeatedly compare adjacent pairs and swap inversions; each pass bubbles the largest remaining item to the end.
- **Worked mini-example:** `[3, 1, 2]`: pass 1 → `[1, 2, 3]` (2 swaps); pass 2 → no swaps, stop.
- **Pitfall:** the short-bubble flag stops after a pass with *zero* exchanges — without it the sort still runs all $n-1$ passes.
- **Self-check:** how many passes does bubble sort need on a sorted list of 5 items? *(1.)*

### S6 — Selection sort
- **What it is:** each pass selects the minimum of the unsorted part and swaps it into place; at most $n-1$ swaps total.
- **Worked mini-example:** `[4, 2, 7]`: pass 1 min 2 ↔ 4 → `[2, 4, 7]`; pass 2 min in place. 1 swap.
- **Pitfall:** selection sort minimises *swaps*, not comparisons — it still does ~$n^2/2$ comparisons.
- **Self-check:** max swaps for 10 items? *(9.)*

### S7 — Insertion sort
- **What it is:** grow a sorted prefix; insert each new element by shifting larger ones right. O($n$) on nearly-sorted data, O($n^2$) worst case.
- **Worked mini-example:** `[1, 3, 2]`: insert 2 → shift 3 → `[1, 2, 3]`; 1 shift.
- **Pitfall:** shifts, not swaps — the element being inserted is copied out and later written back.
- **Self-check:** shifts to sort `[1, 2, 3]`? *(0 — already sorted.)*

### S8 — Shell sort
- **What it is:** insertion sort on sublists a gap apart, halving the gap each pass; final gap-1 pass sees a nearly-sorted list.
- **Worked mini-example:** `[5, 1, 4, 2]`, gap 2: sort {5,4} → `[4, 1, 5, 2]`; sort {1,2} → stays. Gap 1 → `[1, 2, 4, 5]`.
- **Pitfall:** the final pass is an ordinary insertion sort — shell sort doesn't replace it, it prepares for it.
- **Self-check:** last gap value in a ⌊n/2⌋ halving schedule? *(1.)*

### S9 — Merge sort: divide & merge
- **What it is:** split to singletons, then merge sorted runs by repeatedly outputting the smaller front element.
- **Worked mini-example:** merge `[2, 6]` and `[1, 3]`: compare 2/1 → 1; 2/3 → 2; 6/3 → 3; append 6 → `[1, 2, 3, 6]`.
- **Pitfall:** merging needs *both* lists already sorted — merging unsorted halves doesn't work.
- **Self-check:** first output of merging `[1, 5]` and `[2, 2]`? *(1.)*

### S10 — Merge sort analysis
- **What it is:** O($n \log n$) always; stable; needs an O($n$) auxiliary array, so not in-place.
- **Worked mini-example:** 8 items split into levels $8 \to 4 \to 2 \to 1$ (3 levels ≈ $\log_2 8$), each level merging ≤ 8 items.
- **Pitfall:** "stable" (equal keys keep order) and "in-place" (O(1) extra memory) are independent properties — merge sort is one but not the other.
- **Self-check:** extra memory for merge sort on $n$ items? *(O($n$).)*

### S11 — Quick sort partition
- **What it is:** pick a pivot (e.g. first element); left/right markers swap misplacements, then the pivot lands at the *split point* — its final position.
- **Worked mini-example:** `[4, 6, 2]`: left stops at 6, right stops at 2 → swap → `[4, 2, 6]`; markers cross → pivot ↔ index 1 → `[2, 4, 6]`, pivot index 1.
- **Pitfall:** the split point is where markers *cross*, not where the last swap happened.
- **Self-check:** after partition, is the pivot sorted? *(Yes — always, permanently.)*

### S12 — Quick sort analysis
- **What it is:** balanced splits give O($n \log n$); extreme pivots (always smallest/largest) give O($n^2$).
- **Worked mini-example:** on `[1, 2, 3]` with pivot 1: partition peels one element at a time — 3 levels of sizes 3, 2, 1.
- **Pitfall:** worst case is *sorted input with a bad pivot rule*, not "big input".
- **Self-check:** depth of recursion on perfectly balanced partitions of $n = 8$? *(3.)*

### S13 — Stability & in-place
- **What it is:** stability preserves the relative order of equal keys; in-place means O(1) extra memory.
- **Worked mini-example:** stable-sort `[(a,1), (b,1), (c,0)]` by number → `[(c,0), (a,1), (b,1)]` — a stays before b.
- **Pitfall:** bubble/insertion/merge are stable; selection/quick are not; none of these labels say anything about memory use.
- **Self-check:** is quick sort stable? *(No — long-distance swaps.)*

### S14 — Choosing a sort
- **What it is:** pick by constraint: fewest swaps → selection; stability → merge/insertion/bubble; low memory → in-place sorts; nearly-sorted → insertion/shell.
- **Worked mini-example:** sorting bank statements by amount where equal amounts must keep time order → merge sort (stability required).
- **Pitfall:** "O($n \log n$) is always best" is wrong under constraints — a stable O($n^2$) sort can beat an unstable O($n \log n$) one.
- **Self-check:** best sort for a nearly-sorted 10-item array? *(Insertion sort.)*

## Module 2 — Hashing & the Map ADT

### S15 — Hashing idea
- **What it is:** compute a key's storage slot directly from the key; goal O(1) search.
- **Worked mini-example:** key 42, table of 10 → slot $42 \bmod 10 = 2$.
- **Pitfall:** O(1) is the *goal* — collisions make real cost depend on the load factor.
- **Self-check:** slot of 17 with table size 10? *(7.)*

### S16 — Hash functions
- **What it is:** remainder ($k \bmod m$); folding (split key into pieces, add, then mod); mid-square (square, take middle digits).
- **Worked mini-example:** mid-square of 12 with 2-digit extraction: $12^2 = 144$ → middle digits 44.
- **Pitfall:** folding adds pieces *before* the final mod; skipping the mod leaves you out of table range.
- **Self-check:** $25 \bmod 8$? *(1.)*

### S17 — Load factor
- **What it is:** $\lambda = \text{items}/\text{slots}$; search cost grows as $\lambda \to 1$; open addressing rehashes around 0.75.
- **Worked mini-example:** 6 items, 12 slots → $\lambda = 0.5$.
- **Pitfall:** λ can exceed 1 with chaining (chains just grow) but not with open addressing (slots fill).
- **Self-check:** λ of 30 items in 40 slots? *(0.75.)*

### S18 — Linear probing
- **What it is:** on collision try $h+1, h+2, \ldots$; creates *primary clustering* — contiguous occupied runs that attract more collisions.
- **Worked mini-example:** table 5, insert 3, 8: $8 \bmod 5 = 3$ occupied → 8 goes to slot 4.
- **Pitfall:** probing wraps around (mod table size); never fall off the end.
- **Self-check:** where does 13 land in the example? *(Slot 0 — wrap.)*

### S19 — Quadratic probing
- **What it is:** try $h+1^2, h+2^2, h+3^2, \ldots$; breaks primary clusters but keys with the same home slot still share the probe sequence (secondary clustering).
- **Worked mini-example:** home 0 occupied → try 1, then 4, then 9 (mod table size).
- **Pitfall:** quadratic probing *reduces* clustering; claiming it eliminates clustering is the classic wrong answer.
- **Self-check:** third probe offset? *($3^2 = 9$.)*

### S20 — Separate chaining
- **What it is:** each slot holds a linked chain of all keys hashing there; lookups scan one chain.
- **Worked mini-example:** table 4, keys 2 and 6 → both to slot 2 → chain 2 → 6; lookup of 6 scans 2 items.
- **Pitfall:** a long chain degenerates to linear search within the slot — chaining doesn't make lookups free.
- **Self-check:** can λ exceed 1 with chaining? *(Yes.)*

### S21 — Map ADT
- **What it is:** key–value store with `put(key, value)`, `get(key)`, `delete(key)`, `size()`; keys are unique.
- **Worked mini-example:** `put("x", 5)` then `get("x")` → 5; `delete("x")` then `get("x")` → absent.
- **Pitfall:** a map is defined by its *operations*, not by any particular implementation.
- **Self-check:** what does `put` do for an existing key? *(Updates the value.)*

### S22 — Rehashing
- **What it is:** when λ passes a threshold, build a larger table (≈ next prime after 2× size) and re-insert everything — positions change!
- **Worked mini-example:** table 5 holding 4 items (λ = 0.8) → rebuild at 11; key 7 moves from slot 2 to slot 7.
- **Pitfall:** rehashing is not "copy the array" — every item must be re-hashed from its key.
- **Self-check:** why can't you just copy slots? *(Slot = h(key, table size), and the size changed.)*

## Module 3 — Trees, BSTs & Expression Trees

### S23 — Tree vocabulary
- **What it is:** root (no parent), leaf (no children), internal node (≥ 1 child), level (distance from root), height (longest downward edge count).
- **Worked mini-example:** A→(B, C), B→D: leaves D, C; height 2 (A→B→D); B and A are internal.
- **Pitfall:** height counts *edges*, not nodes — a single node has height 0.
- **Self-check:** level of D? *(2.)*

### S24 — Binary tree structure
- **What it is:** each node ≤ 2 children; level $i$ holds ≤ $2^i$ nodes; a tree of height $h$ holds ≤ $2^{h+1}-1$ nodes; *full* = 0 or 2 children everywhere, *complete* = all levels full except possibly the last, filled left-to-right.
- **Worked mini-example:** levels 0–2: max nodes $1 + 2 + 4 = 7$.
- **Pitfall:** max nodes at level $i$ is $2^i$, not $2^i - 1$ (that's the whole tree above height $i$).
- **Self-check:** max nodes at level 3? *(8.)*

### S25 — Tree representations
- **What it is:** list-of-lists `[root, left, right]` with empty lists for absent children; or nodes-and-references objects.
- **Worked mini-example:** `[5, [3, [], []], []]` is a node 5 with left child 3, no right child.
- **Pitfall:** the empty list `[]` *is* the absent subtree — every leaf still carries two empty lists.
- **Self-check:** root of `['r', [], ['q', [], []]]`? *(r, with right child q.)*

### S26 — Traversals
- **What it is:** preorder = root, left, right; inorder = left, root, right; postorder = left, right, root.
- **Worked mini-example:** tree A with children B, C: preorder A B C; inorder B A C; postorder B C A.
- **Pitfall:** inorder on a BST gives sorted keys — but only for a *valid* BST.
- **Self-check:** postorder of B with child C (left)? *(C B.)*

### S27 — Building an expression tree
- **What it is:** operators are internal nodes, operands are leaves; precedence decides the tree shape.
- **Worked mini-example:** `1 + 2 * 3`: root `+`; left leaf 1; right `*` with leaves 2, 3 — `*` binds tighter so it sinks lower.
- **Pitfall:** ignoring precedence flattens the tree and changes the value — build `*` subtrees first.
- **Self-check:** root of `(1+2)*3`? *( ×.)*

### S28 — Evaluating & converting expression trees
- **What it is:** evaluate bottom-up (children first); postorder output = postfix; preorder output = prefix; inorder = infix (parenthesise sub-expressions).
- **Worked mini-example:** tree `+`(1, `*`(2,3)): evaluate 2×3 = 6, then 1+6 = 7; postfix `1 2 3 * +`.
- **Pitfall:** infix from a tree needs parentheses exactly where a child subtree contains a lower-precedence operator.
- **Self-check:** value of tree `*`(4, `+`(1,2))? *(12.)*

### S29 — BST insert & search
- **What it is:** smaller keys go left, larger right, at every node; search follows one root-to-leaf path.
- **Worked mini-example:** insert 8, 3, 10, 1: 1 walks 8 → 3 → left; path visited: 8, 3.
- **Pitfall:** first key inserted becomes the root permanently — insertion order shapes the whole tree.
- **Self-check:** search cost for 1 in the example? *(3 comparisons.)*

### S30 — BST performance
- **What it is:** balanced → O(log $n$); sorted insertion → chain of height $n-1$ → O($n$).
- **Worked mini-example:** insert 1, 2, 3 → right-leaning chain 1→2→3; searching 3 visits all 3 nodes.
- **Pitfall:** the BST property alone does *not* guarantee balance — that needs extra machinery (AVL/red-black).
- **Self-check:** height after inserting 5 sorted keys? *(4.)*

## Module 4 — Heaps & Priority Queues

### S31 — Priority queue ADT
- **What it is:** dequeue removes the most extreme priority element, not the oldest; ties usually keep FIFO order.
- **Worked mini-example:** arrive A(2), B(1) → dequeue B first despite arriving second.
- **Pitfall:** a priority queue is an *abstract* type — heaps are the usual implementation, not the definition.
- **Self-check:** two tasks with priority 3 arrive in order X then Y — who goes first? *(X, FIFO among equals.)*

### S32 — Binary heap structure
- **What it is:** a *complete* binary tree with heap order: min-heap parent ≤ children; array form: children of index $i$ at $2i+1, 2i+2$.
- **Worked mini-example:** `[1, 3, 2]` is a min-heap; `[2, 1, 3]` is not (parent 2 > child 1).
- **Pitfall:** completeness and heap order are separate requirements — an array can be complete yet violate order (e.g. `[2, 1, 3]`), and order alone without completeness breaks the array indexing.
- **Self-check:** is `[1, 5, 2, 9]` a min-heap? *(Yes: 5, 2 ≤ 1 and 9 ≤ 5.)*

### S33 — Insert (percolate up)
- **What it is:** append at the end, then swap with the parent while the parent is larger.
- **Worked mini-example:** `[2, 5, 6]` insert 1 → `[2, 5, 6, 1]` → swap with 5 → `[2, 1, 6, 5]` → swap with 2 → `[1, 2, 6, 5]`.
- **Pitfall:** the new element may bubble all the way to the root, or not move at all — both are normal.
- **Self-check:** parent index of index 5? *(2.)*

### S34 — Delete-min (percolate down)
- **What it is:** remove the root, move the *last* element to the root, swap it with its smaller child while a child is smaller.
- **Worked mini-example:** `[1, 5, 2, 9]` delete-min: move 9 to root → `[9, 5, 2]` → smaller child of 9 is 2 → swap → `[2, 5, 9]`.
- **Pitfall:** you swap with the *smaller* child, not the left child by default.
- **Self-check:** `[1, 5, 2]` after delete-min? *(2 to root; it has one child 5, no swap → `[2, 5]`.)*

### S35 — Build-heap in O(n)
- **What it is:** percolate down each non-leaf from the last parent ($\lfloor n/2 \rfloor - 1$) back to the root; total cost O($n$) because most nodes sit low and move little.
- **Worked mini-example:** `[3, 1, 2]`: last parent index 0 → percolate 3 down → swap with 1 → `[1, 3, 2]`.
- **Pitfall:** iterate parents from the *last* one backwards to the root — forward order leaves the bottom broken.
- **Self-check:** last parent index for $n = 7$? *(2.)*

### S36 — Heap applications
- **What it is:** heap sort = build heap + repeated delete-min (min-heap → ascending output); heaps power priority schedulers.
- **Worked mini-example:** heap `[1, 3, 2]`: delete-min × 3 emits 1, 2, 3.
- **Pitfall:** each delete-min is O(log $n$), so the whole sort is O($n \log n$) — not O($n$), even though building is.
- **Self-check:** complexity of sorting via $n$ delete-mins? *(O($n \log n$).)*

## Formula sheet

| Concept | Formula |
|---|---|
| Sequential search (unordered, worst) | $n$ comparisons |
| Binary search bound | $\lceil \log_2 n \rceil$ comparisons |
| Bubble sort passes | $\le n-1$ (early exit on a clean pass) |
| Selection sort swaps | $\le n-1$ |
| Insertion sort best/worst | O($n$) / O($n^2$) |
| Merge / heap sort | O($n \log n$) |
| Quick sort best/worst | O($n \log n$) / O($n^2$) |
| Remainder hash | $h(k) = k \bmod m$ |
| Load factor | $\lambda = \text{items} / \text{slots}$ |
| Quadratic probing offsets | $1^2, 2^2, 3^2, \ldots \pmod m$ |
| Max nodes at level $i$ | $2^i$ |
| Max nodes, tree of height $h$ | $2^{h+1} - 1$ |
| Heap children of index $i$ | $2i+1$, $2i+2$ |
| Last parent index | $\lfloor n/2 \rfloor - 1$ |
| Build-heap cost | O($n$) |

## Misconception checklist
1. Binary search works on any list — **false**, it needs sorted data.
2. Stability and in-place are the same — **false**, they are independent properties.
3. Quadratic probing eliminates clustering — **false**, only primary clustering; secondary remains.
4. Max nodes at level $i$ is $2^i - 1$ — **false**, that's the cumulative count up to height $i-1$... $2^i$ is right.
5. Delete-min re-sorts the whole heap — **false**, one percolate-down suffices.
6. BST insertion keeps a tree balanced — **false**, sorted input degenerates it to a chain.
7. Build-heap costs O($n \log n$) like $n$ inserts — **false**, bottom-up build is O($n$).
8. In a heap you swap with the left child — **false**, swap with the *smaller* child (min-heap).
9. Hashing guarantees O(1) search — **false**, only under low load and good hashing.
10. Merge sort's stability means it uses no extra memory — **false**, stability and in-place are unrelated.
