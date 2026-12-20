---
syllabus: icpc-competitive-programming
run: sample-paper
difficulty: sample
paper_number: 1
marks: not specified in the source
duration_hours: not specified in the source
modules_covered: 10
question_types: [short-answer, numerical, coding]
source: 'Practice set built on the Invariant move (cue: "operation", "can you make X", "possible?") from the ICPC Amritapuri 2027 study guide, section 2 (Ad-hoc & constructive math)'
paper_label: Practice Set
paper_label_short: practice set
---
# The Invariant Method — Practice Set
**Practice set · 10 questions · full worked answers included**

| Instructions | |
|---|---|
| Source | Built on the "Ad-hoc & constructive math" section of the ICPC study guide (move: *Invariant*; cue: "operation", "can you make X", "possible?"). |
| The idea | An invariant is a quantity an operation never changes (or changes in a controlled way, like by multiples of 2 or 3). If the target state breaks the invariant, the answer is NO. If it doesn't, find a construction to prove YES. |
| How to attempt | Read the four-step routine and the cheat sheet, then try every question before opening its answer in the Answer Key. Questions and answers are deliberately in separate places. |
| Answers | Every question has a worked answer in the Answer Key at the end. |

---

## The four-step routine

1. Write down exactly what one operation does.
2. Ask what it leaves unchanged: sum, sum mod k, parity, gcd, a count difference, a colouring balance, permutation parity.
3. Check the start state and the target state against that quantity.
4. If they agree, build the sequence of operations (or a greedy rule) that reaches the target.

## Cheat sheet

| Operation looks like | Try this invariant |
| --- | --- |
| Changes total by a fixed amount (±2, ±k) | Sum mod 2 / mod k |
| Moves a unit between elements | The sum itself |
| Replaces numbers by combinations | gcd |
| Removes or pairs two different things | Difference of counts |
| Tiling, covering, board moves | Colouring balance |
| Swaps | Permutation parity |
| Three-way rotating counts | Pairwise differences mod 3 |

**After the invariant, always ask:** is the invariant condition also *sufficient*? If yes, give a construction. If you suspect extra conditions (like `max ≤ sum − max` in Q1), test small cases with a brute force and the stress tester from the guide.

**Log template:** `problem | operation | invariant found | sufficient? | construction`

---

## Section A — Parities, sums and counts (4 questions)

**Q1.** Pair decrement. You have an array of non-negative integers. One operation: pick two **different** indices and decrease each of those elements by 1 (values must stay ≥ 0). Can you make every element 0 for (a) `[3, 3, 2]` (b) `[5, 1, 2]`? Then state a general rule for any array.

**Q2.** Absolute difference board. The numbers `1, 2, 3, 4, 5, 6` are written on a board. One operation: erase two numbers `a` and `b` and write `|a − b|` in their place. After 5 operations one number remains. Can it be `0`?

**Q3.** Coin flips. `n = 10` coins lie heads up. One operation: flip **exactly two** coins (any two). Can you reach a state with exactly one tail?

**Q4.** Mutilated chessboard. Remove two opposite corner squares of an 8×8 chessboard. Can the remaining 62 squares be tiled by 31 dominoes (each covering two adjacent squares)?

## Section B — Move-based invariants (4 questions)

**Q5.** Move one unit. Array `[1, 2, 3, 6]`. One operation: pick two indices `i ≠ j`, add 1 to `a[i]` and subtract 1 from `a[j]`. (a) Can you reach `[2, 2, 3, 6]`? (b) Can all elements become equal? What is the minimum number of operations?

**Q6.** gcd of a pair. Start with the pair `(12, 18)`. One operation: replace one number by the sum or the difference of the two numbers (e.g. `(a, b) → (a + b, b)` or `(a, b) → (a, b − a)`). Can you reach (a) `(7, 13)` (b) `(0, 6)`?

**Q7.** Chameleons. An island has 13 red, 15 green and 17 blue chameleons. When two chameleons of **different** colours meet, both change to the third colour. Can all chameleons eventually become the same colour?

**Q8.** Signs. Put a `+` or `−` in front of each of `1, 2, …, n` and add them up. Can the total be `0` for (a) `n = 10` (b) `n = 8`? For which `n` is it possible?

## Section C — Order and code (2 questions)

**Q9.** Exactly k swaps. Start with `[1, 2, 3, 4]`. One operation: swap any two elements. Can you reach `[2, 1, 4, 3]` using (a) exactly 3 swaps (b) exactly 4 swaps?

**Q10.** Coding problem: shrinking binary string. Given a binary string `s` (length up to 2·10⁵). One operation: delete two adjacent characters that are different (`01` or `10`). Output the minimum possible length of `s`. Try it on `0010110`. Write the solution.

## Answer Key

- **Q1.**

  **Invariant:** every operation lowers the sum by exactly 2, so the **parity of the sum never changes**. All zeros has sum 0 (even), so the starting sum must be even.

  **Extra necessary condition:** the largest element `m` needs a different partner for every one of its decrements, so `m ≤ sum − m`, i.e. `2m ≤ sum`.

  **Sufficiency:** if both hold, always decrement the two currently largest elements; this never gets stuck.

  - (a) `[3,3,2]`: sum 8 (even), `2·3 = 6 ≤ 8`. **YES.** Sequence: `[3,3,2] → [2,2,2] → [1,1,2] → [0,1,1] → [0,0,0]`.
  - (b) `[5,1,2]`: sum 8 is even, but `2·5 = 10 > 8`. **NO.** The 5 would need 5 partners and only 3 units exist elsewhere.

  ```python
  s, m = sum(a), max(a)
  print("YES" if s % 2 == 0 and 2 * m <= s else "NO")
  ```

  **Pattern:** invariant condition + extreme-element condition = full answer.

- **Q2.**

  **Invariant:** `|a − b|` has the same parity as `a + b` (because `a − b ≡ a + b mod 2`). Replacing `a, b` with `|a − b|` therefore keeps the **parity of the total sum**.

  Sum is `1+2+3+4+5+6 = 21`, which is odd. So the last remaining number is odd.

  **Answer: NO**, it can never be 0.

- **Q3.**

  **Invariant:** the **parity of the number of tails**. Flipping two coins changes the tail count by −2, 0 or +2.

  Start: 0 tails (even). Target: 1 tail (odd).

  **Answer: NO.** Impossible regardless of how many operations you use.

- **Q4.**

  **Invariant (colouring):** colour the board like a chessboard. Every domino covers exactly one black and one white square, so any tiling covers equal numbers of each colour.

  Opposite corners have the **same colour**. Removing them leaves 30 squares of one colour and 32 of the other.

  **Answer: NO.** 30 ≠ 32, so no tiling exists.

- **Q5.**

  **Invariant:** the **sum** of the array. Here it is 12.

  - (a) `[2,2,3,6]` has sum 13. **NO.**
  - (b) All equal needs `sum % n == 0`: `12 % 4 = 0`, so the common value is `12 / 4 = 3`. **YES.**

  **Minimum operations:** each operation moves one unit from a too-big element to a too-small one, and cannot fix more than one unit of excess. So the answer is the total excess above the mean: `(6 − 3) = 3` operations (deficits: `(3−1) + (3−2) = 3`, matching).

  ```python
  mean = sum(a) // n
  ans = sum(x - mean for x in a if x > mean) if sum(a) % n == 0 else -1
  ```

- **Q6.**

  **Invariant:** `gcd(a, b)`. Both `a ± b` and `b` are combinations of the old pair, and the old pair is recoverable from the new one, so the gcd never changes. Here it is 6.

  - (a) `(7, 13)` has gcd 1. **NO.**
  - (b) `(0, 6)` has gcd 6. **YES:** `(12, 18) → (12, 6) → (6, 6) → (0, 6)`.

  (This is the idea behind Euclid's algorithm: it walks to `(g, 0)` where `g` is the gcd.)

- **Q7.**

  **Invariant:** differences between colour counts, **mod 3**.

  One meeting changes the counts `(r, g, b)` by `(−1, −1, +2)` (or a permutation of that). Each pairwise difference then changes by 0 or ±3, so it is constant mod 3.

  Start: `r − g = −2 ≡ 1`, `g − b = −2 ≡ 1`, `r − b = −4 ≡ 2 (mod 3)`.

  If all chameleons were one colour, **two** counts would be 0, so some pairwise difference would be `≡ 0 (mod 3)`. None of our three differences is 0 mod 3.

  **Answer: NO.**

- **Q8.**

  **Invariant:** flipping the sign of `x` changes the total by `2x`, an even number. So the **parity of the total equals the parity of `1 + 2 + … + n = n(n+1)/2`** for every choice of signs.

  To get 0 we need `n(n+1)/2` even, which happens exactly when `n mod 4 ∈ {0, 3}`. (It is also sufficient.)

  - (a) `n = 10`: sum 55 is odd. **NO.**
  - (b) `n = 8`: sum 36 is even. **YES.** Use blocks of four: `(1 − 2 − 3 + 4) + (5 − 6 − 7 + 8) = 0 + 0`.

  For `n ≡ 3 (mod 4)`, start with `1 + 2 − 3 = 0` and then continue with blocks of four from 4 onward.

- **Q9.**

  **Invariant:** **permutation parity**. Every swap flips whether the permutation is even or odd.

  `[2,1,4,3]` is two disjoint swaps, so it is an **even** permutation. Reaching it needs an even number of swaps.

  - (a) exactly 3 swaps (odd): **NO.**
  - (b) exactly 4 swaps (even): **YES.** Do the two needed swaps, then swap one pair and swap it back.

  **Rule:** exactly `k` swaps works iff `k ≥ minimum swaps` and `k` has the same parity as the permutation.

- **Q10.**

  **Invariant:** each deletion removes one `0` and one `1`, so **`count0 − count1` never changes**. The final length is therefore at least `|count0 − count1|`.

  **Achievability:** while both characters are still present, some adjacent pair must differ, so you can keep deleting. Stop when only one character remains; at that point the length is exactly `|count0 − count1|`.

  For `0010110`: zeros = 4, ones = 3, answer = `|4 − 3| = 1`.

  ```python
  import sys
  def main():
      data = sys.stdin.read().split()
      t = int(data[0])
      out = []
      for i in range(1, t + 1):
          s = data[i]
          out.append(str(abs(s.count('0') - s.count('1'))))
      print("\n".join(out))
  main()
  ```

  Complexity: O(n) per test. No simulation needed.

**Cheat sheet recap — after the invariant, always ask:** is the invariant condition also *sufficient*? If yes, give a construction. If you suspect extra conditions (like `max ≤ sum − max` in Q1), test small cases with a brute force and the stress tester from the guide.
