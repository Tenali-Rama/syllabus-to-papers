<!-- Converted from OR_study_guide.html; figures in figure-*.svg. Math uses $...$ (GitHub/MathJax). -->
# Operations Research — Study Guide

> Source: `OR_study_guide.html`. Converted to Markdown 2026-12-06; figures are the original inline SVGs, extracted unchanged.

A topic-by-topic study guide for the Operations Research exam: concepts, methods, worked examples, question types and a formula sheet.

**HIGH-YIELD** marks topics that came up repeatedly in class.

## Contents

1.  [Big picture: what the course covers](#big-picture)
2.  [1. Game theory](#1-game-theory)
3.  [2. Linear programming: simplex](#2-linear-programming-simplex-method)
4.  [3. Integer programming: branch and bound](#3-integer-programming-branch-and-bound)
5.  [4. CPM / PERT project networks](#4-cpm--pert-project-networks)
6.  [5. Maximal flow](#5-maximal-flow)
7.  [6. Queuing theory](#6-queuing-theory)
8.  [7. LINGO / coding](#7-lingo--coding)
9.  [8. QUESTION TYPE CATALOGUE](#8-question-type-catalogue)
10. [9. FORMULA SHEET](#9-formula-sheet)
11. [10. TEN MISTAKES THAT COST MARKS](#10-ten-mistakes-that-cost-marks)

## Big picture

The topics after simplex are: CPM/PERT, branch and bound, game theory, maximal flow, queuing theory and LINGO coding. Treat this as the likely exam syllabus.

| Topic | Signal |
|----|----|
| Game theory (pure, saddle, oddments, algebraic, dominance, LP method) | **HIGH-YIELD** |
| Maximal flow (Ford-Fulkerson, augmenting paths) | **HIGH-YIELD** |
| CPM / PERT | **HIGH-YIELD** |
| Integer LP, branch and bound | **HIGH-YIELD** |
| Simplex method (max, tableaux) | Long worked set |
| Queuing theory | Concepts and disciplines (slides) plus M/M/1 formulas and a worked example |
| LINGO code | Game LP and max-flow LP models; grammar, first model and integer (`@GIN`) models in 7c to 7f |

## 1. Game theory

> ⭐ **HIGH-YIELD** — came up repeatedly in class. The worked problems below are likely exam-style.

### 1a. Concepts and definitions

- Decision making in a competitive environment. Pure strategies: maximise gain or minimise loss, probability is 0 or 1 (e.g. $P=(0,1,0)$). Mixed strategies: fixed probabilities such as $(0.2, 0.8, 0)$.
- Players A (rows, maximiser) and B (columns, minimiser). Payoff matrix entries are outcomes for A.
- Maximin principle: A maximises the minimum gain (max of row minima). Minimax principle: B minimises the maximum loss (min of column maxima).
- Saddle point: maximin = minimax. Value of game $V>0$: A wins. $V<0$: B wins. $V=0$: fair.
- Method map:

| Matrix size | Method |
|----|----|
| $2\times2$ | Algebraic, analytical, matrix methods (algebraic and the oddments table are the usual choices) |
| $2\times n$ or $m\times2$ | Graphical method |
| $m\times n$ | Linear programming method |
- Working rule: pure strategies = a saddle point exists; mixed strategies = no saddle point.

### 1b. Method steps

**Step list for any game**

1.  Write row minima and column maxima. Maximin = max of row minima, minimax = min of column maxima.
2.  If equal: saddle point. $V$ = that value. Optimal pure strategies: $P=1$ on the saddle row, $Q=1$ on the saddle column.
3.  If not equal: reduce by dominance if possible (below), then solve the $2\times2$ left.

**Oddments method for $2\times2$ (no saddle)**

1.  Row oddments: for row 1 take $|a_{21}-a_{22}|$, for row 2 take $|a_{11}-a_{12}|$ (swap the differences). Probability = oddment / sum of oddments.
2.  Column oddments: column 1 gets $|a_{12}-a_{22}|$, column 2 gets $|a_{11}-a_{21}|$.
3.  Value: $V=\dfrac{a_{11}\cdot o_1 + a_{21}\cdot o_2}{o_1+o_2}$. Any of the 4 versions (using either row or either column) gives the same $V$.

**Algebraic method for $2\times2$**: for A, write one equation per column: $a_{11}P_1+a_{21}P_2=V$ and $a_{12}P_1+a_{22}P_2=V$, plus $P_1+P_2=1$. Same for B with rows and $Q$.

**Dominance property**

1.  Rule: rows: delete row $x$ if $x \le y$ (another row $y$); columns: delete column $x$ if $x \ge y$. (A row dominated = smaller is useless to the maximiser. A column dominated = larger is useless to the minimiser.)
2.  Shortcut: write the row sums (and column sums) and compare the row with the smallest sum against others one by one, marking each comparison "x" (the row compared, supposedly worse) or "y" (the other). If every entry satisfies $x\le y$ delete $x$.
3.  Averaging: a column (or row) can also be deleted if it is dominated by the average of two others. Example: columns 3 and 4 against the average of columns 1 and 2.
4.  Repeat: after deleting, compare again. Reduce to $2\times2$ (or a saddle). Put zero probability on deleted strategies.

> ⚠️ **Warning** — the sum comparison is only a screening trick; always confirm every entry satisfies the inequality before deleting.

### 1c. QUESTION TYPES

#### 📝 GT-1 — Saddle point / pure strategies · ⭐ HIGH-YIELD

Template: "Find the optimal strategies of A and B and the value of the game for this $m\times n$ payoff matrix."

|            | B1  | B2     | B3  | Row min |
|------------|-----|--------|-----|---------|
| A1         | 25  | 20     | 35  | 20      |
| A2         | 50  | **45** | 55  | **45**  |
| A3         | 58  | 40     | 42  | 40      |
| Column max | 58  | **45** | 55  |         |

Maximin = minimax = 45, saddle at (A2, B2). $V=45$ (A wins). $P=(0,1,0)$, $Q=(0,1,0)$.

#### 📝 GT-2 — $2\times2$ mixed by oddments · ⭐ HIGH-YIELD

Template: "No saddle point: find mixed strategies and $V$." Example $\begin{pmatrix}9&7\\5&11\end{pmatrix}$: maximin 7, minimax 9, no saddle.

|          | B1  | B2  | Oddments       | Prob |
|----------|-----|-----|----------------|------|
| A1       | 9   | 7   | $\|11-5\|=6$ | 3/4  |
| A2       | 5   | 11  | $\|9-7\|=2$  | 1/4  |
| Oddments | 4   | 4   |                |      |
| Prob     | 1/2 | 1/2 |                |      |

$V=\frac{9\cdot6+5\cdot2}{8}=8$. $P(A)=(3/4,1/4)$, $P(B)=(1/2,1/2)$.

#### 📝 GT-3 — Word problem: build the payoff matrix, then solve (matching coins) · ⭐ HIGH-YIELD

Template: "Two players match coins. A wins x on HH, y on TT, loses z on HT/TH. Determine the payoff matrix, best strategies, value."

- Version 1: A wins 2 on HH, 0 on TT, loses 1 on mixed. Matrix $\begin{pmatrix}2&-1\\-1&0\end{pmatrix}$. Maximin $-1$, minimax $0$, no saddle. Oddments: A: H 1, T 3 so $P=(1/4,3/4)$. B same. $V=\frac{2\cdot1+(-1)\cdot3}{4}=-\frac14$, B wins.
- Version 2 (with algebraic method): A wins 1 on HH, 0 on TT, loses 1/2 on mixed. Matrix $\begin{pmatrix}1&-\tfrac12\\-\tfrac12&0\end{pmatrix}$. Equations $P_1-\tfrac12P_2=V$, $-\tfrac12P_1=V$, $P_1+P_2=1$. So $P_1=-2V$, $P_2=-6V$, $-8V=1$, $V=-\tfrac18$, $P=(1/4,3/4)$, $Q=(1/4,3/4)$.

#### 📝 GT-4 — Solve using dominance, ending in a saddle · ⭐ HIGH-YIELD

Template: "Solve the following $4\times5$ game using the dominance property."

|            | B1    | B2  | B3  | B4  | B5  | Row min | Row sum |
|------------|-------|-----|-----|-----|-----|---------|---------|
| A1         | 4     | 6   | 5   | 10  | 6   | 4       | 31      |
| A2         | 7     | 8   | 5   | 9   | 10  | 5       | 39      |
| A3         | **8** | 9   | 11  | 10  | 9   | **8**   | 47      |
| A4         | 6     | 4   | 10  | 6   | 4   | 4       | 30      |
| Column max | **8** | 9   | 11  | 10  | 10  |         |         |

Route: delete A4 and A1 (dominated by A3), then columns 2, 4, 5 (dominated by column 1), then A2, then column 3. Left with A3, B1. $V=8$, $P(A)=(0,0,1,0)$, $P(B)=(1,0,0,0,0)$. The same answer follows directly by saddle point (maximin 8 = minimax 8). **Trick:** check for a saddle point first, it is much faster.

Cross-check: A2 is not dominated by A3 on the full matrix (10 > 9 in column 5). It only goes after columns are removed, so order matters.

#### 📝 GT-5 — $3\times4$ with averaging dominance, then $2\times2$ · ⭐ HIGH-YIELD

Matrix:

|     | B1  | B2  | B3  | B4  |
|-----|-----|-----|-----|-----|
| A1  | 5   | -3  | 3   | 4   |
| A2  | -4  | 5   | 4   | 5   |
| A3  | 4   | -4  | -3  | 3   |

Steps:

- A3 is dominated by A1 (delete).
- Columns 3 and 4 are $\ge$ the average of columns 1 and 2, which is $(1,\tfrac12)$, so delete them.
- Left: $\begin{pmatrix}5&-3\\-4&5\end{pmatrix}$.
- Oddments A: 9, 8 so $P=(9/17,8/17,0)$; B: 8, 9 so $Q=(8/17,9/17,0,0)$.
- $V=\frac{5\cdot9-4\cdot8}{17}=\frac{13}{17}$ (A wins).

#### 📝 GT-6 — Word problem: wage negotiation (company vs union), $4\times4$ with decimals · ⭐ HIGH-YIELD

Template: "Positive entries = wage increase. Find optimal strategies for company and union and the value."

|            | C1    | C2   | C3   | C4   | Row sum |
|------------|-------|------|------|------|---------|
| U1         | 0.25  | 0.20 | 0.14 | 0.30 | 0.89    |
| U2         | 0.27  | 0.16 | 0.12 | 0.14 | 0.69    |
| U3         | 0.35  | 0.08 | 0.15 | 0.19 | 0.77    |
| U4         | -0.02 | 0.08 | 0.13 | 0.00 | 0.19    |
| Column sum | 0.85  | 0.44 | 0.41 | 0.63 |         |

Steps:

- Delete U4 (dominated), then columns C1 and C4 (dominated), then U2 (dominated by U1).
- Left $U_1,U_3 \times C_2,C_3$: $\begin{pmatrix}0.20&0.14\\0.08&0.15\end{pmatrix}$.
- Oddments rows: $0.07, 0.06$ so $P(U)=(0.54,0,0.46,0)$; columns: $0.01,0.12$ so $P(C)=(0,0.077,0.923,0)$.
- $V=\frac{0.20\cdot0.07+0.08\cdot0.06}{0.13}=0.144$, union wins.

#### 📝 GT-7 — Algebraic method after dominance, $4\times4$ · ⭐ HIGH-YIELD

Template: "Solve using the algebraic method." Matrix (row sums 9, 13, 10, 12; column sums 10, 12, 10, 12):

|     | B1  | B2  | B3  | B4  |
|-----|-----|-----|-----|-----|
| A1  | 3   | 2   | 4   | 0   |
| A2  | 3   | 4   | 2   | 4   |
| A3  | 4   | 2   | 4   | 0   |
| A4  | 0   | 4   | 0   | 8   |

1.  **Delete** by dominance: remove A1 and B1, then A2 and B2, leaving $\begin{pmatrix}4&0\\0&8\end{pmatrix}$ on rows 3-4, columns 3-4.
2.  **Equations** for A: $4P_1=V$, $8P_2=V$, $P_1+P_2=1$.
3.  **Solve:** $\frac V4+\frac V8=1$, so $V=\frac83$ and $P=(2/3,1/3)$.
4.  **Final:** $P(A)=(0,0,2/3,1/3)$, $P(B)=(0,0,2/3,1/3)$, $V=8/3$.

Check against the full $4\times4$ matrix: every column gives A exactly $8/3$ and every row gives B exactly $8/3$, so correct.

The oddments form gives the same probabilities: 8/12, 4/12.

#### 📝 GT-8 — Game to LP, solve by simplex · ⭐ HIGH-YIELD, long

Template: "Transform the game into an LPP and solve using simplex."

Matrix $\begin{pmatrix}1&-1&3\\3&5&-3\\6&2&-2\end{pmatrix}$. Maximin $=-1$, minimax $=3$, so $-1\le V\le3$. Add a constant larger than minimax (for example 4) to every entry so that $V>0$: $\begin{pmatrix}5&3&7\\7&9&1\\10&6&2\end{pmatrix}$.

Steps:

1.  Player A: $5P_1+7P_2+10P_3\ge V$; $3P_1+9P_2+6P_3\ge V$; $7P_1+P_2+2P_3\ge V$; $P_1+P_2+P_3=1$.
2.  Divide by $V$ and put $x_i=P_i/V$: constraints $\ge1$ and $x_1+x_2+x_3=1/V$. A's problem: $\min Z=\sum x_i=1/V$.
3.  Player B: $y_j=Q_j/V$; $\max Z=y_1+y_2+y_3=1/V$ s.t. $5y_1+3y_2+7y_3\le1$, $7y_1+9y_2+y_3\le1$, $10y_1+6y_2+2y_3\le1$.
4.  Convention: always solve B's maximisation (slack variables, no artificials). A's answers come from the $c_j-z_j$ row under the slack columns (take them as positive).
5.  Read result: $V'=1/Z$; subtract the constant to get the true $V$; $Q_j=y_jV'$; $P_i=x_iV'$.

Tableau sequence (pivot cells bold):

| B.V         | $y_1$ | $y_2$ | $y_3$ | $S_1$ | $S_2$ | $S_3$ | Sol | Ratio |
|-------------|---------|---------|---------|---------|---------|---------|-----|-------|
| $S_1$     | 5       | 3       | **7**   | 1       | 0       | 0       | 1   | 1/7   |
| $S_2$     | 7       | 9       | 1       | 0       | 1       | 0       | 1   | 1     |
| $S_3$     | 10      | 6       | 2       | 0       | 0       | 1       | 1   | 1/2   |
| $c_j-z_j$ | 1       | 1       | 1       | 0       | 0       | 0       |     |       |

Iteration 1 (enter $y_3$, ratios 1/7, 1, 1/2, leave $S_1$)

| B.V         | $y_1$ | $y_2$  | $y_3$ | $S_1$ | $S_2$ | $S_3$ | Sol |
|-------------|---------|----------|---------|---------|---------|---------|-----|
| $y_3$     | 5/7     | 3/7      | 1       | 1/7     | 0       | 0       | 1/7 |
| $S_2$     | 44/7    | **60/7** | 0       | -1/7    | 1       | 0       | 6/7 |
| $S_3$     | 60/7    | 36/7     | 0       | -2/7    | 0       | 1       | 5/7 |
| $c_j-z_j$ | 2/7     | 4/7      | 0       | -1/7    | 0       | 0       |     |

Iteration 2 (enter $y_2$, ratios 1/3, 1/10, 5/36, leave $S_2$)

| B.V         | $y_1$ | $y_2$ | $y_3$ | $S_1$ | $S_2$ | $S_3$ | Sol  |
|-------------|---------|---------|---------|---------|---------|---------|------|
| $y_3$     | 2/5     | 0       | 1       | 3/20    | -1/20   | 0       | 1/10 |
| $y_2$     | 11/15   | 1       | 0       | -1/60   | 7/60    | 0       | 1/10 |
| $S_3$     | 24/5    | 0       | 0       | -1/5    | -3/5    | 1       | 1/5  |
| $z_j$     | 17/15   | 1       | 1       | 2/15    | 1/15    | 0       |      |
| $c_j-z_j$ | -2/15   | 0       | 0       | -2/15   | -1/15   | 0       |      |

Iteration 3 (optimal: all $c_j-z_j\le0$)

Result: $Z=1/5$ so $V'=5$, true $V=5-4=1$. B: $y=(0,\tfrac1{10},\tfrac1{10})$, $Q=y\cdot5=(0,\tfrac12,\tfrac12)$. A: from slack $c_j-z_j$: $x=(\tfrac2{15},\tfrac1{15},0)$, $P=x\cdot5=(\tfrac23,\tfrac13,0)$. Every step above recomputes correctly, and $V=1$ is consistent with maximin $-1\le1\le3$.

> ⚠️ **Warning** — never pivot on a negative or zero entry; ratios use positive column entries only.

#### 📝 GT-9 — Larger game with case-study dominance (sum method) then algebraic · ⭐ HIGH-YIELD

A $4\times5$ matrix with rows $(5,-3,2,4,3)$, $(-1,7,4,6,5)$, $(1,0,2,3,3)$, $(-2,-2,0,1,2)$ and column sums $3,2,8,14,13$. Dominance reduces to $\begin{pmatrix}5&-3\\-1&7\end{pmatrix}$ (rows A1, A2; columns B1, B2).

- No saddle (maximin $-1$, minimax $5$). Oddments A: $|{-1}-7|=8$, $|5-(-3)|=8$, so $P=(\tfrac12,\tfrac12,0,0)$. B: $|{-3}-7|=10$, $|5-(-1)|=6$, so $Q=(\tfrac58,\tfrac38,0,0,0)$. $V=\frac{5\cdot8-1\cdot8}{16}=2$.
- Algebraic check: $5P_1-P_2=V$ and $-3P_1+7P_2=V$ with $P_1+P_2=1$ give the same $P$, $V=2$. Answer: $V=2$.

### 1d. Tricks, warnings, remarks

- $\text{maximin}\le V\le\text{minimax}$. Use this to choose the constant: add any number greater than minimax so all entries are positive.
- Four versions of $V$: any row or column of the $2\times2$ gives the same value, so use the second one as a check.
- Check for a saddle point before doing dominance, it is faster.
- Oddments are the "difference swapped", ignore the sign (absolute value). Probability = oddment / total.
- For the LP method always solve B's max problem, read A from $c_j-z_j$ of slack columns, then undo the shift.
- Negative $V$ means B wins.

### 1e. Additional common question types

- Matrix method for $2\times2$: $V=\frac{ad-bc}{a+d-b-c}$, $p_1=\frac{d-c}{a+d-b-c}$, $q_1=\frac{d-b}{a+d-b-c}$ for $\begin{pmatrix}a&b\\c&d\end{pmatrix}$ without saddle. Check: $\begin{pmatrix}9&7\\5&11\end{pmatrix}$ gives $V=64/8=8$.
- Graphical method for $2\times n$: plot A's expected payoff against each B column as a line over $p\in[0,1]$, take the lower envelope, find its highest point (maximin), solve the two lines meeting there to get a $2\times2$ game.
- Games with unequal entries needing the "constant shift" when $V\le0$ before LP; "unfair game" and "fair game" definitions ($V=0$).

## 2. Linear programming: simplex method

Five worked maximisation problems, all with $\le$ constraints, plus the game-to-LP tableaux in section 1.

### 2a. Concepts and rules

- Coefficient of objective $c_j$; $C_B$ = objective coefficients of basic variables; $z_j=\sum C_{B_i}a_{ij}$. Slack variables $S_1,S_2,\dots$ added to each $\le$ constraint with coefficient 0 in the objective.
- Optimality: max case stop when all $c_j-z_j\le0$; min case stop when all $c_j-z_j\ge0$.
- Entering variable = largest positive $c_j-z_j$ (max case), its column is the key column. Leaving variable = smallest ratio $\text{Sol}/\text{key column entry}$ (positive entries only), its row is the key row. The intersection is the key element.
- Row updates: key row new = old / key element. Other rows: new = old $-\dfrac{(\text{corresponding key-column entry})\times(\text{key row old entry})}{\text{key element}}$.
- Signals at the optimal table: all $c_j-z_j<0$ for non-basic variables means a unique solution. A zero $c_j-z_j$ for a non-basic variable means multiple (alternative) optimal solutions.

### 2b. Worked examples

#### 📝 LP-1 — Max with two $\le$ constraints (tabular simplex)

Max $Z=12x_1+16x_2$ s.t.

- $10x_1+20x_2\le120$
- $8x_1+8x_2\le80$

Pivot 20 (ratio 6 vs 10), then pivot 4 (ratios 12 vs 8).

Final: $x_1=8$, $x_2=2$, $Z=128$.

| $C_B$ | B.V         | $x_1$ | $x_2$ | $S_1$ | $S_2$ | Sol |
|---------|-------------|---------|---------|---------|---------|-----|
| 16      | $x_2$     | 0       | 1       | 1/10    | -1/8    | 2   |
| 12      | $x_1$     | 1       | 0       | -1/10   | 1/4     | 8   |
|         | $c_j-z_j$ | 0       | 0       | -2/5    | -1      |     |

**Final table**

Step 2 intermediate: $x_2$ row $(\tfrac12,1,\tfrac1{20},0\;\vert\;6)$ and $S_2$ row $(4,0,-\tfrac25,1\;\vert\;32)$.

Row-update example (one per line):

- $8-\frac{8\times10}{20}=4$
- $0-\frac{8\times1}{20}=-\frac25$

#### 📝 LP-2 — Max, pivot on column of larger $c_j$ (two iterations)

Max $Z=40x_1+35x_2$ s.t. $2x_1+3x_2\le60$, $4x_1+3x_2\le96$. Iter 1: $x_1$ enters, ratios 30, 24, $S_2$ leaves, pivot 4. Iter 2: $x_2$ enters, ratios 8, 32, $S_1$ leaves, pivot $3/2$. Final: $x_1=18$, $x_2=8$, $Z=1000$.

| $C_B$ | B.V         | $x_1$ | $x_2$ | $S_1$ | $S_2$ | Sol |
|---------|-------------|---------|---------|---------|---------|-----|
| 35      | $x_2$     | 0       | 1       | 2/3     | -1/3    | 8   |
| 40      | $x_1$     | 1       | 0       | -1/2    | 1/2     | 18  |
|         | $c_j-z_j$ | 0       | 0       | -10/3   | -25/3   |     |

#### 📝 LP-3 — Max with alternative optima (multiple solutions)

Max $Z=30x_1+20x_2$ s.t. $x_1+2x_2\le80$, $3x_1+2x_2\le120$. Iter 1: $x_1$ enters, pivot 3 (ratios 80, 40). After iter 1: $x_1=40$, $x_2=0$, $Z=1200$, but $c_j-z_j$ for $x_2$ is 0, so another optimum exists. Iter 2 brings $x_2$ in (pivot $4/3$, ratios 30, 60): $x_1=20$, $x_2=30$, $Z=1200$.

| $C_B$ | B.V         | $x_1$ | $x_2$ | $S_1$ | $S_2$ | Sol |
|---------|-------------|---------|---------|---------|---------|-----|
| 20      | $x_2$     | 0       | 1       | 3/4     | -1/4    | 30  |
| 30      | $x_1$     | 1       | 0       | -1/2    | 1/2     | 20  |
|         | $c_j-z_j$ | 0       | 0       | 0       | -10     |     |

After iteration 2

Remember: "if one zero then multiple solutions".

#### 📝 LP-4 — Max with a $\ge$ constraint

Max $Z=6x_1+4x_2$ s.t. $2x_1+3x_2\le30$, $3x_1+2x_2\le24$, $x_1+x_2\ge3$.

- A $\ge$ constraint needs a surplus variable $-S_3$ plus an artificial variable (Big-M or two-phase); it must not be treated as a slack. Writing $x_1+x_2+S_3=3$ would solve $x_1+x_2\le3$ instead.
- Graphical solution: corners $(8,0)$, $(2.4,8.4)$, $(0,10)$ give $Z=48,48,40$. Optimal $Z=48$, with alternative optima along $3x_1+2x_2=24$ (the objective is parallel to that constraint).

#### 📝 LP-5 — Word problem with four constraints, upper bounds, final table (production planning)

Max $Z=4x_1+3x_2$ s.t. $2x_1+x_2\le1000$ (time), $x_1+x_2\le800$ (leather), $x_1\le400$, $x_2\le700$ (buckles). Four slacks $S_1..S_4$. Pivots: $x_1$ enters (ratios 500, 800, 400, $\infty$), $S_3$ leaves; $x_2$ enters (ratios 200, 400, $\infty$, 700), $S_1$ leaves; then $S_3$ (non-basic) enters with pivot 1 (ratios 200, 400) to reach optimum. Final: $x_1=200$, $x_2=600$, $Z=2600$. Check: $2\cdot200+600=1000$ and $200+600=800$.

The upper-bound rows ($x_1\le400$) are written as ordinary constraints; the ratio is $\infty$ when the key column entry is 0, and negative or zero ratios are ignored (for example $-100$).

### 2c. Graphical LP

Method: draw each constraint line, shade the feasible region, evaluate $Z$ at every corner point of the region and take the best (largest for max, smallest for min).

![Graphical LP: feasible region, corner points C1–C4 and the objective line shifted parallel until it touches the optimal corner.](figure-6.svg)

The optimum of a linear objective is always at a corner of the feasible region (or along a whole edge when the objective is parallel to a constraint — see LP-4). So slide the red objective line outward and check the last corner it touches, or just evaluate $Z$ at every corner point.

### 2d. Question types

| Type | Example |
|----|----|
| Solve max LP by simplex (all $\le$) | LP-1, LP-2, LP-3, LP-5 |
| Recognise alternative optima from a zero in $c_j-z_j$ | LP-3 |
| Word problem to LP, then simplex | LP-5 |
| Game theory to LP, then simplex | see GT-8 |
| Graphical corner-point method | corner-point evaluation |

### 2e. Additional common question types

- The Big M method, unrestricted-in-sign variables, the transportation simplex method and the Hungarian method usually follow the simplex algorithm.
- Two-phase simplex (phase one ends with objective 0 if feasible), the minimum ratio test, and degeneracy.
- Minimisation LPs with $\ge$ constraints (Big-M / two-phase), duality and sensitivity analysis, degeneracy, unbounded and infeasible LPs.

## 3. Integer programming: branch and bound

> ⭐ **HIGH-YIELD** — came up repeatedly in class. Two standard problems (ILP-1 and ILP-2) are worked below.

### 3a. Concepts

- Pure integer LP: all variables integer. Mixed integer LP: only some variables integer (e.g. $x_2$ integer, $x_1$ may be a fraction).
- Two methods: Gomory's cutting plane (uses simplex) and branch and bound (uses the graphical method). Only branch and bound is worked here.
- Warning: rounding the LP optimum may be infeasible or not optimal. Example: Max $Z=5x_1+2x_2$ s.t. $3x_1+4x_2\le8$. LP optimum $x_1=8/3$, $x_2=0$, $Z=40/3=13.33$. Rounding gives $(3,0)$ with $Z=15$ which is infeasible ($9>8$); $(2,0)$, $Z=10$ is feasible. $(2,2)$ is also infeasible. The best integer point is $(2,0)$, $Z=10$.

### 3b. Method steps

1.  Solve the LP relaxation (graphically). Record $Z$ and the fractional variable(s).
2.  Pick a variable with a fractional value (take the one with the larger fractional part: $x_1=3.75$ before $x_2=2.25$). Branch: $x\le\lfloor v\rfloor$ and $x\ge\lceil v\rceil$.
3.  Solve each subproblem (new LP with the extra constraint) by evaluating corner points.
4.  Branch again on any fractional solution. Stop a branch when the subproblem is infeasible, integer, or its $Z$ is worse than the best integer value so far.
5.  Best integer solution among the leaves is the answer.

### 3c. QUESTION TYPES

#### 📝 ILP-1 — Branch and bound, 2 variables · ⭐ HIGH-YIELD

Max $Z=8x_1+5x_2$ s.t. $9x_1+5x_2\le45$, $x_1+x_2\le6$, $x_1,x_2\ge0$ integers.

![Feasible region of ILP-1 (shaded), corners and Z=8x_1+5x_2.](figure-1.svg)


| Node | Extra constraint | LP optimum | $Z$ | Status |
|----|----|----|----|----|
| 0 (root) | none | $(3.75, 2.25)$ | 41.25 | branch on $x_1$ |
| 1 | $x_1\le3$ | $(3,3)$ | 39 | integer, candidate |
| 2 | $x_1\ge4$ | $(4,1.8)$ | 41 | branch on $x_2$ |
| 3 | $x_1\ge4$, $x_2\le1$ | $(40/9,1)=(4.44,1)$ | 40.56 | branch on $x_1$ |
| 4 | $x_1\ge4$, $x_2\ge2$ | none |  | infeasible |
| 5 | ... $x_2\le1$, $x_1\le4$ | $(4,1)$ | 37 | integer |
| 6 | ... $x_2\le1$, $x_1\ge5$ | $(5,0)$ | 40 | integer, **best** |

![Branch-and-bound tree for ILP-1.](figure-2.svg)


Answer: $x_1=5$, $x_2=0$, $Z=40$. Corner values: $(0,6)=30$, $(5,0)=40$, $(3.75,2.25)=41.25$ (hence root $Z=41.25$). Intersection of the two constraints: $x_1=6-x_2$, $9(6-x_2)+5x_2=45$, $x_2=9/4$.

> ⚠️ **Warning** — branching on $x_1$ at the root gave integer $(3,3)$ with $Z=39$. Do not stop there; another branch ($x_1\ge4$) still has a higher bound (41), so it must be explored.

#### 📝 ILP-2 — Branch and bound, second problem with ties · ⭐ HIGH-YIELD

Max $Z=x_1+x_2$ s.t. $2x_1+5x_2\le16$, $6x_1+5x_2\le30$, $x_1,x_2\ge0$, integers. (The statement says "where $x_1$ is a non-negative integer"; the solution treats both as integers.)

![Feasible region of ILP-2 (shaded), objective Z=x_1+x_2.](figure-3.svg)


| SP   | Extra constraint         | LP optimum            | $Z$ | Status         |
|------|--------------------------|-----------------------|-------|----------------|
| root | none                     | $(3.5,1.8)$         | 5.3   | branch $x_1$ |
| 1    | $x_1\le3$              | $(3,2)$             | 5     | integer        |
| 2    | $x_1\ge4$              | $(4,1.2)$           | 5.2   | branch $x_2$ |
| 3    | $x_1\ge4$, $x_2\le1$ | $(25/6,1)=(4.17,1)$ | 5.17  | branch $x_1$ |
| 4    | $x_1\ge4$, $x_2\ge2$ | none                  |       | infeasible     |
| 5    | ... $x_1\le4$          | $(4,1)$             | 5     | integer        |
| 6    | ... $x_1\ge5$          | $(5,0)$             | 5     | integer        |

Conclusion: SP-1 also gives $(3,2)$ with $Z=5$, so there are three integer optima, $(3,2)$, $(4,1)$ and $(5,0)$, all with $Z=5$. If only $x_1$ must be integer (as the statement literally reads), the answer is $(4,1.2)$ with $Z=5.2$ (SP-2 is already feasible for that case).

### 3d. Tricks

- Branch bounds are written as new constraint lines drawn on the same graph; the last constraint of each branch replaces the earlier bound on that variable.
- Always compute the intersection of the two main constraints for the root corner (eliminate one variable between them).
- Check an infeasible node by plugging the bounds into a main constraint.

### 3e. Additional common question types

- Gomory's cutting plane: build the fractional-cut row from the optimal simplex table, add it, apply dual simplex. Mixed-integer cut variant.
- 0-1 (binary) integer programs, knapsack, assignment-type formulations; branch and bound for minimisation (lower bounds).

## 4. CPM / PERT project networks

> ⭐ **HIGH-YIELD** — this topic came up repeatedly in class. Prioritise it.

### 4a. Concepts

- PERT = Project Evaluation and Review Technique. Project phases: initial (planning, organising resources), intermediate, final. A cost and resource-levelling curve over time is used to plan the project.
- Organising the project team (three types): pure project (team and one boss, no hierarchy), functional project (project divided among departments, resources shared in the same functional area), matrix project (members report to different managers; drawn as President over R&D, Eng, Manufacturing, Marketing with project managers A, B, C crossing the columns).
- Management tools: CPM/PERT and Gantt chart.
- Network rules: arcs are activities, nodes are events; a single start node and a single end node; no bidirectional arcs. Dummy activities (dashed arrows, duration 0) are used to keep precedence correct.
- CPM = one time estimate per activity. PERT adds three-time estimates $t_o, t_m, t_p$.

### 4b. Method steps

1.  Draw the network from the precedence table. Number events left to right.
2.  Forward pass: $E_j=\max_i[E_i+D_{ij}]$, where $i$ is the previous event. Write $E$ in the top half of the event box.
3.  Backward pass: $L_i=\min_j[L_j-D_{ij}]$, starting with $L_{\text{end}}=E_{\text{end}}$. Write $L$ in the lower half.
4.  Critical event: $E_i=L_i$. Critical activity: $E_i=L_i$, $E_j=L_j$ and $E_j-E_i=D_{ij}$. Critical path = chain of critical activities. Project completion time = $E$ of the last event (for example $22=22$ at the end node).
5.  PERT only: compute $t_e$ for each activity, then the probability of completion by a due date with $Z$.

Activity form (same answer, handy when the table is given as activities rather than events): $ES$ = max $EF$ of predecessors; $EF=ES+d$; $LF$ = min $LS$ of successors; $LS=LF-d$; slack $=LS-ES$ ($=LF-EF$). Slack 0 means critical. Project time = largest $EF$. Two paths can tie, so list every critical path.

PERT confidence levels: $T=T_e+z\sqrt{\sum\sigma^2}$ with $z=1.28$ (90%), $1.645$ (95%), $2.33$ (99%). Round the number of days **up**: a rounded-down figure gives less than the required confidence.

### 4c. QUESTION TYPES

#### 📝 CPM-1 — Draw network, find critical path and completion time (6 activities) · ⭐ HIGH-YIELD

Template: "Given the activity table, draw the network, find the critical path and project completion time."

| Activity | Predecessor | Duration |
|----------|-------------|----------|
| A        | \-          | 3        |
| B        | A           | 5        |
| C        | A           | 7        |
| D        | B           | 10       |
| E        | C           | 5        |
| F        | D, E        | 4        |

![CPM-1 network. Box: top = earliest, bottom = latest. Thick arcs = critical path A-B-D-F (22).](figure-4.svg)


Event times (earliest | latest): 1: 0|0, 2: 3|3, 3: 8|8, 4: 10|13, 5: 18|18, 6: 22|22. Critical path A-B-D-F, project time 22 (seconds). Path A-C-E-F is 19, event 4 has slack 3.

#### 📝 CPM-2 — Nine activities, two critical routes compared · ⭐ HIGH-YIELD

Template: same as CPM-1 with a longer table (weeks).

| Activity | Pred. | Time | Activity | Pred. | Time |
|----------|-------|------|----------|-------|------|
| A        | \-    | 5    | F        | E     | 4    |
| B        | \-    | 6    | G        | D, F  | 14   |
| C        | A     | 4    | H        | B, C  | 12   |
| D        | A     | 3    | I        | G, H  | 2    |
| E        | A     | 1    |          |       |      |

Events: 1: 0|0, 2: 5|5, 3: 9|12, 4: 10|10, 5: 6|6, 6: 24|24, 7: 26|26. Critical path A-E-F-G-I, completion time 26 weeks. The other long path A-D-G-I is 24.

Event 3 is not critical (B-H-I is only 20), so its earliest time is 9 and its latest time is 12. The unit is weeks.

#### 📝 CPM-3 — Fourteen activities with dummies · ⭐ HIGH-YIELD, hardest drawing

Template: "Draw the network (with dummies) and find the critical path."

| Act. | Pred. | Dur. | Act. | Pred.   | Dur. |
|------|-------|------|------|---------|------|
| A    | \-    | 2    | H    | C, D    | 6    |
| B    | \-    | 5    | I    | C, D    | 2    |
| C    | \-    | 4    | J    | E       | 5    |
| D    | B     | 5    | K    | F, G, H | 4    |
| E    | A     | 7    | L    | F, G, H | 3    |
| F    | A     | 3    | M    | I       | 12   |
| G    | B     | 3    | N    | J, K    | 8    |

Answer: critical path B-D-H-K-N, completion time 28. (The path A-E-J-N is only 22.) Activity table (earliest and latest times from the forward and backward pass):

| Act.  | A   | B     | C   | D     | E   | F   | G   | H     | I   | J   | K     | L   | M   | N     |
|-------|-----|-------|-----|-------|-----|-----|-----|-------|-----|-----|-------|-----|-----|-------|
| ES    | 0   | 0     | 0   | 5     | 2   | 2   | 5   | 10    | 10  | 9   | 16    | 16  | 12  | 20    |
| EF    | 2   | 5     | 4   | 10    | 9   | 5   | 8   | 16    | 12  | 14  | 20    | 19  | 24  | 28    |
| LS    | 6   | 0     | 6   | 5     | 8   | 13  | 13  | 10    | 14  | 15  | 16    | 25  | 16  | 20    |
| Float | 6   | **0** | 6   | **0** | 6   | 11  | 8   | **0** | 4   | 6   | **0** | 9   | 4   | **0** |

Because K and L share predecessors F, G, H, and H, I share C, D, dummy activities are needed to keep the paths right.

#### 📝 CPM-4 — Ten activities with dummy · ⭐ HIGH-YIELD

Table: A(-,2), B(-,3), C(A,2), D(B,3), E(B,2), F(C,D; 3), G(C,D; 2), H(C,D,E; 7), I(C,D,E; 5), J(H,F; 6). Critical path B-D-(dummy $D_1$)-H-J, total 19. Check: B+D+H+J = 3+3+7+6 = 19. ES of F, G, H, I = 6; EF of J = 19; floats of A, C, E are 2, 2, 1; B, D, H, J have float 0.

The network has a dashed dummy from event 4 to event 5 so that H and I wait for E as well as C and D.

#### 📝 CPM-5 — Network given as event pairs with dummies, event times · ⭐ HIGH-YIELD

Template: "Activities are given as $i$-$j$ with durations (including dummies); find event times and the critical path."

| Activity | 1-2 | 1-3 | 3-4 | 4-2 (dummy) | 2-5 | 4-6 | 3-9 | 5-7 | 6-7 | 6-8 | 8-7 (dummy) | 7-9 |
|----------|-----|-----|-----|-------------|-----|-----|-----|-----|-----|-----|-------------|-----|
| Time     | 3   | 5   | 3   | 0           | 4   | 2   | 5   | 8   | 2   | 4   | 0           | 3   |

Event times (earliest | latest): 1: 0|0, 2: 8|8, 3: 5|5, 4: 8|8, 5: 12|12, 6: 10|16, 7: 20|20, 8: 14|20, 9: 23|23. Critical path 1-3-4-2-5-7-9, project time 23. Path sum $5+3+0+4+8+3=23$ correct.

Latest time of event 6: $\min(20-2,\;20-4)=16$. Event 6 is not critical.

#### 📝 PERT-1 — Three-time estimates, probability of finishing by a date · ⭐ HIGH-YIELD

Template: "Draw the network, find the critical path and project time, and the probability that it is completed within $D$ weeks."

| Activity | $t_o$ | $t_m$ | $t_p$ | $t_e$ | $\sigma$ | $\sigma^2$ |
|----------|---------|---------|---------|---------|------------|--------------|
| (1)    | 3       | 6       | 9       | 6       | 1          | 1            |
| (2)    | 2       | 5       | 8       | 5       | 1          | 1            |
| (3)    | 6       | 12      | 18      | 12      | 2          | 4            |
| (4)    | 4       | 5       | 6       | 5       | 1/3        | 1/9          |
| (5)    | 8       | 11      | 14      | 11      | 1          | 1            |
| (6)    | 3       | 7       | 11      | 7       | 4/3        | 16/9         |
| (7)    | 3       | 9       | 15      | 9       | 2          | 4            |
| (8)    | 2       | 4       | 6       | 4       | 2/3        | 4/9          |
| (9)    | 8       | 16      | 18      | 15      | 5/3        | 25/9         |

Critical path (events) 1-2-3-5-8 with $T_e=6+12+11+4=33$. Variance of critical path $=1+4+1+\frac49=6.44$. $Z=\frac{36-33}{\sqrt{6.44}}=1.18$, probability $=0.881$, i.e. 88.1%.

For the activity with $(2,4,6)$: $t_e=(2+16+6)/6=4$. The last row $(8,16,18)$ gives $t_e=15$ and $\sigma=10/6$; it is not on the critical path.

#### 📝 PERT-2 — Nine activities with $t_o,t_m,t_p$, three-part question · ⭐ HIGH-YIELD

Table:

| Act. | Pred. | $t_o$ | $t_m$ | $t_p$ | $t_e$ |
|------|-------|---------|---------|---------|---------|
| A    | \-    | 4       | 6       | 8       | 6       |
| B    | A     | 5       | 7       | 15      | 8       |
| C    | A     | 4       | 8       | 12      | 8       |
| D    | B     | 15      | 20      | 25      | 20      |
| E    | B     | 10      | 18      | 26      | 18      |
| F    | C     | 8       | 9       | 16      | 10      |
| G    | E     | 4       | 8       | 12      | 8       |
| H    | D, F  | 1       | 2       | 3       | 2       |
| I    | G, H  | 6       | 7       | 8       | 7       |

1.  Critical path A-B-E-G-I, project completion time 47 days. Other paths: A-B-D-H-I = 43, A-C-F-H-I = 33.
2.  Probability of finishing in 55 days: $Z=\frac{55-47}{\sqrt{(4/6)^2+(10/6)^2+(16/6)^2+(8/6)^2+(2/6)^2}}=\frac{8}{\sqrt{12.22}}=2.28$, probability 98.87%. The sum of variances is $12.22$, $\sqrt{12.22}=3.50$, $Z\approx2.29$, same result to table precision.
3.  "If the company wants to be 90% sure of finishing by a due date, how many days before the due date should it start?" Use $Z=1.28$ for 90%: $T=47+1.28\times3.50\approx51.5$ days.

### 4d. Tricks and remarks

- "$E_i=L_i$" is the condition for a critical event; the end node must always satisfy $E=L$.
- Draw dummy activities as dashed arrows with duration 0 and give them names $D_1$, $D_2$.
- Use the box notation: top = earliest, bottom = latest. Don't swap them.
- Std deviation uses $(t_p-t_o)/6$ for every activity, but variance is summed only along the critical path.
- $t_o\le t_m\le t_p$ must hold.

### 4e. Additional common question types

- Crashing a project (shortening activities to reduce project time at extra cost).
- Network-based project scheduling: terminology, common errors, rules.
- Total float, free float and independent float of non-critical activities; time-cost trade-off; Gantt chart; probability of finishing earlier than the expected time ($Z<0$).

## 5. Maximal flow

> ⭐ **HIGH-YIELD** — this topic came up repeatedly in class. Prioritise it.

### 5a. Definitions

- Algorithms: Ford-Fulkerson and Dinic's. Only Ford-Fulkerson (augmenting paths) is worked here.
- Capacity = maximum flow an edge can carry. $0\le\text{flow}\le\text{capacity}$.
- Source: only outward edges. Sink: only inward edges.
- Bottleneck capacity of a path = minimum residual capacity on the path.
- Residual capacity = capacity $-$ flow. Edge label "1/2" means 1 out of 2, not one half.
- Blocked edge = flow equals capacity ("blocked road"); a path through a blocked edge cannot be used.

### 5b. Method steps

1.  Choose any path from source to sink with every edge unblocked.
2.  Bottleneck = smallest residual capacity on the path. Add that flow to every edge on the path. Edges reaching full capacity are blocked.
3.  Choose another unblocked path. Repeat.
4.  Stop when every path is blocked. Maximum flow = sum of the bottlenecks (equals the total into the sink).

Tabular layout: *Augmenting path (AP) | Bottleneck capacity (BC)*, total at the bottom.

### 5c. QUESTION TYPES

#### 📝 MF-1 — Seven-node network, Ford-Fulkerson · ⭐ HIGH-YIELD

Template: "Find the maximal flow through the given network using Ford-Fulkerson's algorithm."

Capacities: 1-2: 7, 1-3: 10, 2-3: 1, 2-4: 3, 2-5: 5, 3-4: 2, 3-6: 7, 4-5: 3, 4-6: 2, 5-7: 10, 6-7: 4.

| Augmenting path | Bottleneck |
|-----------------|------------|
| 1-2-5-7         | 5          |
| 1-3-6-7         | 4          |
| 1-3-4-5-7       | 2          |
| 1-2-4-5-7       | 1          |
| Total           | 12         |

![MF-1 final flows (flow/capacity). Total flow into node 7 = 8 + 4 = 12.](figure-5.svg)


Maximum flow = 12. Check with the min cut {2-5 (5), 4-5 (3), 6-7 (4)} of capacity 12. In the step-by-step picture, 2-5 is blocked at 5/5, then 6-7 at 4/4, then 3-4 at 2/2 and 4-5 at 3/3.

#### 📝 MF-2 — Source S, sink T, nodes A to D · ⭐ HIGH-YIELD

Capacities: S-A 14, S-B 11, A-C 8, A-D 5, B-C 4, B-D 6, C-T 13, D-T 12.

| AP      | BC  |
|---------|-----|
| S-A-C-T | 8   |
| S-A-D-T | 5   |
| S-B-D-T | 6   |
| S-B-C-T | 4   |
| Total   | 23  |

Maximum flow 23. Check: cut {A-C, A-D, B-C, B-D} = 8+5+4+6 = 23. The final flow on S-B is 10. The path order can vary but the total is always 23.

#### 📝 MF-3 — Source S, sink T, nodes A to E

Capacities: S-A 15, S-B 10, A-C 9, A-D 5, A-E 4, B-C 4, B-D 5, B-E 3, C-T 10, D-T 7, E-T 4.

| AP      | BC  |
|---------|-----|
| S-A-C-T | 9   |
| S-B-E-T | 3   |
| S-A-D-T | 5   |
| S-A-E-T | 1   |
| S-B-C-T | 1   |
| S-B-D-T | 2   |
| Total   | 21  |

Maximum flow 21. This equals C-T 10 + D-T 7 + E-T 4, so the sink arcs are all full, consistent with E-T capacity 4.

#### 📝 MF-4 — Six-node network

Capacities: 1-2 10, 1-3 8, 2-3 2, 2-4 5, 3-5 10, 5-4 8, 4-6 7, 5-6 10.

| AP        | BC  |
|-----------|-----|
| 1-2-4-6   | 5   |
| 1-3-5-6   | 8   |
| 1-2-3-5-6 | 2   |
| Total     | 15  |

Maximum flow 15. Check by min cut {1-3 (8), 2-3 (2), 2-4 (5)} = 15. The paths can be taken in any order (for example 1-2-4-6, then 1-2-3-5-6, then 1-3-5-6); the total is the same.

#### 📝 MF-5 — Seven-node network with a back edge 6-5

Capacities: 1-2 5, 1-3 6, 1-4 5, 2-3 2, 2-5 3, 3-4 3, 3-5 3, 3-6 7, 4-6 5, 6-5 1, 5-7 8, 6-7 7.

| AP        | BC  |
|-----------|-----|
| 1-2-5-7   | 3   |
| 1-4-6-7   | 5   |
| 1-3-6-7   | 2   |
| 1-3-5-7   | 3   |
| 1-3-6-5-7 | 1   |
| Total     | 14  |

Maximum flow 14. Check by min cut {2-5, 3-5, 6-5, 6-7} = 3+3+1+7 = 14.

### 5d. Tricks

- Blocked when flow equals capacity: remember that other paths through the same node may still work.
- Choose a path whose edges are all unblocked. A path is not rejected only because one edge is blocked; look for another route.
- Check by the total flow leaving the source = total flow entering the sink.

### 5e. Additional common question types

- Max-flow min-cut theorem: find the minimum cut (the sum of capacities of edges from the S side to the T side) to confirm the answer; residual graph with reverse edges (flow can be pushed back).
- Dinic's algorithm: BFS level graph then blocking flow.
- LP formulation of max flow (see LINGO model in section 7).

## 6. Queuing theory

Two layers: concepts (from the professor's slides, so definition questions are likely) and the M/M/1 formulas with one worked example (calculation questions are possible).

### 6a. Concepts

- Mathematical analysis of queues and waiting time. A queue forms when demand exceeds supply (capacity), at least for a short time. If long-term demand exceeds capacity the queue grows without bound.
- Things to know: the average (expected) waiting time, the percentage of customers who wait longer than a given time, the probability that a customer must wait (all servers busy), the average number in the queue, and the probability that servers are idle.
- Components of a basic queuing process: input source (calling population) sends jobs to the queue; arrival process; queue configuration; queue discipline; service mechanism (service process); served jobs leave the system.

| Component | What it specifies |
|----|----|
| Calling population | Where customers come from. Size finite or infinite; homogeneous (one type) or heterogeneous (several types). |
| Arrival process | How, when and where customers arrive. Key characteristic: inter-arrival times (needs data and statistical analysis). |
| Queue configuration | Number of queues (single line vs several lines), their location, their effect on customer behaviour, maximum size (finite or infinite capacity). |
| Service mechanism | One or several facilities with one or several parallel servers; characterised by the service time. |
| Queue discipline | The order in which waiting jobs are served. |

Queue disciplines: **FIFO** (first in, first out; the most common), **LIFO** (last in, first out), **SIRO** (service in random order), **SPT** (shortest processing time first), **PR** (service according to priority). Disciplines may be static or dynamic.

Single line vs multiple lines:

| Multiple lines | Single line |
|----|----|
| Service can be differentiated (express lanes), labour can specialise, customers have more choice, balking is deterred (several medium lines look less scary than one long one). | Guarantees fairness (FIFO for everyone), no anxiety about choosing a line, the most efficient set-up for minimising time in the queue, no jockeying (line switching). |

Other models named in the slides:

- **M/M/c:** $c$ servers in parallel, total capacity $c\mu$. Independent Poisson arrival streams add: $\lambda=\lambda_1+\lambda_2$. With exponential service, two servers act as combined rate $\mu=\mu_1+\mu_2$ in the slides' picture.
- **M/M/c/K:** an M/M/c model where at most $K$ customers can be in the system. A customer arriving when the system is full is turned away (balking). Examples: an ER waiting room, a telephone switchboard of limited size.
- **Priority disciplines** ($N$ classes, class 1 highest): *non-preemptive* (a customer already in service is never thrown out) and *preemptive* (a lower-priority customer in service is sent back to the queue when a higher-priority one arrives). With independent exponential service times and Poisson arrivals both can be analysed as special cases of M/M/c.
- **Cost/capacity trade-off:** more capacity raises the cost of service ($SC$) but lowers the cost of waiting ($WC$). Choose capacity to minimise $TC=WC+SC$. The decision variables in system design are $\lambda$, $c$ and $\mu$.
- **Mitigating long queues:** hide the queue, use the customer as a resource (fill in a form while waiting), make the wait comfortable or distracting, explain the reason for the wait, give a pessimistic time estimate (the wait feels shorter), be open about the discipline used.
- **Simulation** (also in the slides): operating a model of the system to evaluate performance under different configurations. *Discrete-event* simulation assumes the system changes instantaneously at discrete events; *continuous* simulation (flight, weather) tracks change continuously. Used before altering or building a system to find bottlenecks and under- or over-use of resources.

### 6b. M/M/1 formulas

M/M/1 = random (Poisson) arrivals, exponential service times, 1 server, first come first served, unlimited queue. "System" = the queue plus the customer being served.

| Quantity | Symbol | Formula |
|----|----|----|
| Utilisation (traffic intensity) | $\rho$ | $\lambda/\mu$ (must be below 1) |
| Probability the system is empty | $P_0$ | $1-\rho$ |
| Probability of exactly $n$ in the system | $P_n$ | $(1-\rho)\rho^n$ |
| Probability of more than $k$ in the system | | $\rho^{k+1}$ |
| Average number in the system | $L_s$ | $\dfrac{\lambda}{\mu-\lambda}$ |
| Average number in the queue | $L_q$ | $\dfrac{\lambda^2}{\mu(\mu-\lambda)}=L_s-\rho$ |
| Average time in the system | $W_s$ | $\dfrac{1}{\mu-\lambda}=\dfrac{L_s}{\lambda}$ |
| Average wait in the queue | $W_q$ | $\dfrac{\lambda}{\mu(\mu-\lambda)}=W_s-\dfrac1\mu=\dfrac{L_q}{\lambda}$ |

> ⚠️ **Traps** — $\lambda$ and $\mu$ must use the same time unit (service takes 4 minutes means $\mu=60/4=15$ per hour). If $\lambda\ge\mu$ the queue grows forever and the formulas do not apply.

#### 📝 QU-1 — Worked example

One server; students arrive at 12 per hour; service takes 4 minutes on average. Find utilisation, $P_0$, $L_s$, $L_q$, $W_s$, $W_q$ and the probability of 3 or more at the stall.

$\lambda=12$, $\mu=60/4=15$ per hour, $\lambda<\mu$ so the queue is stable.

- $\rho=12/15=0.8$ (server busy 80% of the time); $P_0=0.2$.
- $L_s=12/(15-12)=4$; $L_q=144/(15\times3)=3.2$.
- $W_s=1/3$ hour $=20$ min; $W_q=12/45$ hour $=16$ min.
- $P(\ge3)=P(>2)=\rho^3=0.8^3=0.512$.

Checks: $W_s=W_q+1/\mu$ gives $16+4=20$ min; $L_s=L_q+\rho$ gives $3.2+0.8=4$; $L_s=\lambda W_s$ gives $12\times\tfrac13=4$.

### 6c. Question types

- Definition questions: components, queue discipline (FIFO, LIFO, SIRO, SPT, PR), arrival vs service process, single vs multiple lines, preemptive vs non-preemptive.
- Calculation: given $\lambda$ and $\mu$, find utilisation, average number in system and queue, average waits, $P_0$ and $P(n\ge k)$.
- M/M/s with several servers (probability that all servers are busy) is a standard extension; the slides only name it.
## 7. LINGO / coding

Two models: a game-theory LP and a max-flow LP.

### 7a. Game theory model in LINGO

Payoff matrix (rows A1-A3, columns B1-B4): $\begin{pmatrix}4&1&3&2\\2&5&1&4\\3&2&6&1\end{pmatrix}$. Code:

    MAX = V;
    4*P1 + 2*P2 + 3*P3 >= V;
    1*P1 + 5*P2 + 2*P3 >= V;
    3*P1 + 1*P2 + 6*P3 >= V;
    2*P1 + 4*P2 + 1*P3 >= V;
    P1 + P2 + P3 = 1;
    4*Q1 + 1*Q2 + 3*Q3 + 2*Q4 <= V;
    2*Q1 + 5*Q2 + 1*Q3 + 4*Q4 <= V;
    3*Q1 + 2*Q2 + 6*Q3 + 1*Q4 <= V;
    Q1 + Q2 + Q3 + Q4 = 1;
    @FREE(V);
    END

Pattern: A's constraints use the matrix *columns* with $\ge V$; B's use the *rows* with $\le V$; probabilities sum to 1; $V$ free (can be negative). Note: putting both players' constraints in one model works, because A's constraints force $V\le$ game value and B's force $V\ge$ game value, so $V$ equals the game value.

### 7b. Max-flow model in LINGO

    MODEL:
    ! Objective Function;
    MAX = SA + SB + SC;
    ! Flow Conservation Constraints;
    SA = AB + AE + AD;
    SB + CB + AB = BD + BE;
    SC = CB + CE;
    DE + AE + BE + CE = ET;
    AD + BD = DE + DT;
    ! Capacity Constraints;
    SA <= 12; SB <= 10; SC <= 9;
    AB <= 3; CB <= 2; AE <= 3; AD <= 7;
    BD <= 4; BE <= 5; CE <= 6; DE <= 2;
    DT <= 15; ET <= 15;
    END

Pattern: objective = flow out of source; one conservation equation per intermediate node (inflow = outflow); one capacity inequality per arc.

### 7c. LINGO grammar (nine rules)

| Rule | Example |
|----|----|
| Wrap the model | `MODEL:` ... `END` |
| Every statement ends with `;` (a statement may span lines) | `SA <= 12;` |
| Comments start with `!` and must also end with `;` (otherwise the next line is swallowed) | `! Capacity constraints;` |
| Exactly one objective | `MAX = SA + SB;` or `MIN = ...;` |
| Constraints use `<=`, `>=`, `=` | `AB <= 3;` |
| Multiplication needs `*` | `4*P1`, not `4P1` |
| Names: start with a letter, then letters, digits, underscore; no spaces; case does not matter; no declaration needed | `CHAIRS`, `X1`, `SA` |
| Variables are $\ge0$ automatically, so do not type non-negativity | |
| Change a variable's type | `@FREE(V);` (any sign), `@GIN(X);` (whole number), `@BIN(Y);` (0 or 1), `@BND(10,X,50);` |

### 7d. Writing any model: four questions

1. What can I choose? These are the variables.
2. What do I want? One line, `MAX = ...;` or `MIN = ...;`.
3. What limits me? One line per limit, with a comment heading per group.
4. Any special variables? Add `@FREE`, `@GIN` or `@BIN` lines at the bottom.

#### 📝 LINGO-1 — Worked example (plain LP)

Chairs give 40 profit, tables 30. A chair needs 2 carpentry hours and 1 polishing hour, a table 1 and 1. There are 100 carpentry hours, 80 polishing hours, and at most 40 chairs can be sold.

    MODEL:
    ! Maximise weekly profit;
    MAX = 40*CHAIRS + 30*TABLES;
    ! Carpentry hours;
    2*CHAIRS + TABLES <= 100;
    ! Polishing hours;
    CHAIRS + TABLES <= 80;
    ! Market limit;
    CHAIRS <= 40;
    END

Both hour limits are tight: $2C+T=100$ and $C+T=80$ give $C=20$, $T=60$, profit $=800+1800=2600$. In the solution report row 1 is the objective, rows 2 and 3 have slack 0, and row 4 has slack 20 (20 below the market limit).

### 7e. Integer model (ties to section 3)

The ILP-1 problem from section 3 in LINGO:

    MODEL:
    MAX = 8*X1 + 5*X2;
    9*X1 + 5*X2 <= 45;
    X1 + X2 <= 6;
    ! Both variables must be whole numbers;
    @GIN(X1);
    @GIN(X2);
    END

Without the two `@GIN` lines LINGO returns the LP relaxation, $x=(3.75,2.25)$, $Z=41.25$. With them it runs branch and bound itself and returns $x=(5,0)$, $Z=40$, the same as the tree in section 3. Use one variable per `@GIN` line.

### 7f. Checks and common errors

- Max flow: one conservation line per **middle** node (none for $S$ or $T$) and one capacity line per arc. Count them against the diagram; a missing arc in a conservation line silently changes the answer.
- Game: A's lines use matrix **columns** with $\ge V$, B's lines use **rows** with $\le V$, both probability sets sum to 1, and `@FREE(V);` is needed because $V$ can be negative.

| Symptom | Usual cause |
|----|----|
| Syntax error on a line that looks fine | The line above lacks `;`, or a comment was never closed with `;` |
| Syntax error at `4P1` | Missing `*` |
| Answer is 0 or far too small | A variable spelt two ways (`SA` and `AS`) is treated as two variables |
| Unbounded | A capacity line is missing |
| No feasible solution | A wrong inequality direction, or a game with negative value and no `@FREE(V)` |

## 8. QUESTION TYPE CATALOGUE

Main question types, with how to recognise them and which method to use. Further types are listed under "Additional common question types" in the sections above.

| Question type | Topic | How to recognise it | Method to use | Priority |
|----|----|----|----|----|
| Saddle point / pure strategy game | Game theory | "Find optimal strategies and value" for a payoff matrix | Row minima, column maxima, maximin = minimax | High |
| $2\times2$ mixed strategy | Game theory | Maximin $\ne$ minimax, 2 rows 2 columns | Oddments table, then $V$ | High |
| Coin-matching word problem | Game theory | "Matching points / coins", gains for HH, TT, HT | Build matrix, then oddments or algebraic | High |
| Dominance reduction | Game theory | "Using dominance property", matrix larger than $2\times2$ | Row/column sums, $x\le y$ rows, $x\ge y$ columns, repeat | High |
| Dominance with averages | Game theory | Column bigger than average of two other columns | Delete, then oddments | High |
| Wage / union-company game | Game theory | Decimal $4\times4$, +/- wage change | Dominance to $2\times2$, oddments | High |
| Algebraic method | Game theory | "Solve using the algebraic method" | $aP_1+bP_2=V$ per column, $P_1+P_2=1$ | High |
| Game to LPP, simplex | Game theory + LP | "Transform the game into a linear programming problem" | Shift by constant, $x=P/V$, solve B's max LP, read A from $c_j-z_j$ | High |
| Ford-Fulkerson maximal flow | Network flow | Directed network with capacities, "maximal flow" | Augmenting paths, bottleneck, block saturated edges | High |
| CPM critical path | CPM | Activity, predecessor, duration table | Network, forward/backward pass, $E=L$ | High |
| Network with dummies | CPM | Shared predecessors, arcs given as $i$-$j$ | Dashed zero-duration arcs | High |
| PERT probability | PERT | $t_o, t_m, t_p$, "probability completed within $D$" | $t_e$, $\sum\sigma^2$ on critical path, $Z$, normal table | High |
| Branch and bound, 2 variables | ILP | Max/min LP with "integers" | Graph, branch on fractional variable, bound | High |
| Rounding trap | ILP | Compare LP optimum with integer optimum | Test rounded points for feasibility | High |
| Simplex, max, $\le$ constraints | LP | Max LP with slack variables | Tableau, key column/row/element | Normal |
| Alternative optima | LP | Zero $c_j-z_j$ for a non-basic variable at optimum | Pivot again to get the second corner | Normal |
| LINGO model of a game or flow | Coding | "Write the LINGO code" | Objective, constraints, @FREE | Normal |
| Queuing definitions | Queuing | Components, queue discipline, priorities, single vs multiple lines | Recall (section 6a) | Normal |
| M/M/1 numerical | Queuing | Given arrival rate and service time, "average number", "average wait" | Convert units, $\rho$, $L_s$, $L_q$, $W_s$, $W_q$ (section 6b) | Normal |
| LINGO integer or plain LP | Coding | "Write the LINGO program", whole-number variables | Objective, constraints, `@GIN` (sections 7d, 7e) | Normal |

## 9. FORMULA SHEET

### Game theory

- **Maximin:** $\text{Maximin}=\max_i\min_j a_{ij}$
- **Minimax:** $\text{Minimax}=\min_j\max_i a_{ij}$
- **Bound:** $\text{Maximin}\le V\le\text{Minimax}$; saddle point when maximin = minimax
- **Oddments (rows):** $o_1=|a_{21}-a_{22}|$, $o_2=|a_{11}-a_{12}|$
- **Oddments (columns):** $o'_1=|a_{12}-a_{22}|$, $o'_2=|a_{11}-a_{21}|$
- **Probability:** $p_i=\dfrac{o_i}{o_1+o_2}$

$$V=\frac{a_{11}o_1+a_{21}o_2}{o_1+o_2}$$

- **Algebraic:** $a_{11}P_1+a_{21}P_2=V$ and $a_{12}P_1+a_{22}P_2=V$, with $P_1+P_2=1$ (same for $Q$ with rows)
- **Averaging dominance:** delete a column $\ge$ the average of two others
- **LP method:** shift $k>\text{minimax}$, put $x_i=P_i/V'$, $y_j=Q_j/V'$
- **Player A:** $\min\sum x_i=1/V'$ with $\sum_i a_{ij}x_i\ge1$
- **Player B:** $\max\sum y_j=1/V'$ with $\sum_j a_{ij}y_j\le1$
- **Back-transform:** $V=V'-k$

### Simplex

- **$z_j$:** $z_j=\sum_i C_{B_i}a_{ij}$
- **Stop (max):** all $c_j-z_j\le0$; **stop (min):** all $c_j-z_j\ge0$
- **Ratio:** $\text{Sol}_i/a_{ik}$ ($a_{ik}>0$)
- **Key row:** new = old / key element
- **Other rows:** new = old $-\dfrac{(\text{key col entry})(\text{key row old entry})}{\text{key element}}$

### CPM / PERT

- **Forward pass:** $E_j=\max_i[E_i+D_{ij}]$
- **Backward pass:** $L_i=\min_j[L_j-D_{ij}]$
- **Critical event:** $E_i=L_i$

$$t_e=\frac{t_o+4t_m+t_p}{6},\quad \sigma=\frac{t_p-t_o}{6},\quad \sigma^2=\Big(\frac{t_p-t_o}{6}\Big)^2,\quad Z=\frac{D-T_e}{\sqrt{\sum\sigma^2}}$$

### Maximal flow

- **Capacity:** $0\le\text{flow}\le\text{capacity}$
- **Residual:** $\text{capacity}-\text{flow}$
- **Bottleneck:** min residual on the path
- **Max flow:** sum of bottlenecks

### Integer programming

- **Branch on** $x_k=v$: $x_k\le\lfloor v\rfloor$ or $x_k\ge\lceil v\rceil$

### Queuing (M/M/1)

- **Utilisation:** $\rho=\lambda/\mu$ ($<1$)
- **Empty system:** $P_0=1-\rho$
- **Exactly $n$:** $P_n=(1-\rho)\rho^n$; **more than $k$:** $P(>k)=\rho^{k+1}$
- **In system:** $L_s=\frac{\lambda}{\mu-\lambda}$
- **In queue:** $L_q=\frac{\lambda^2}{\mu(\mu-\lambda)}=L_s-\rho$
- **Time in system:** $W_s=\frac1{\mu-\lambda}$
- **Wait in queue:** $W_q=\frac{\lambda}{\mu(\mu-\lambda)}=W_s-\frac1\mu$
- **Little's law:** $L=\lambda W$
- **Units:** same time unit for $\lambda$ and $\mu$; **cost trade-off:** minimise $TC=WC+SC$

### Additional formulas

- **Matrix method $2\times2$:** $V=\dfrac{ad-bc}{a+d-b-c}$
- **Confidence level:** $T_e+z\sqrt{\sum\sigma^2}$ with $z=1.28$ (90%), $1.645$ (95%), $2.33$ (99%); round days up

## 10. TEN MISTAKES THAT COST MARKS

| \# | Mistake | Do this instead |
|----|----|----|
| 1 | CPM: taking the minimum in the forward pass or the maximum in the backward pass | Forward pass = max, backward pass = min |
| 2 | CPM: reporting one critical path when two tie | List every path whose length equals the project time |
| 3 | PERT: adding standard deviations, or using all activities | Add the **variances** of critical activities only, then take the square root |
| 4 | PERT: rounding a start time down (22.05 to 22) | Round up; 22 days gives less than the required confidence |
| 5 | Branch and bound: rounding the LP answer and stopping | Branch; the best integer point can be far from the rounded one |
| 6 | Game: skipping the saddle-point test | Row minima and column maxima first; it can end the question in two lines |
| 7 | Game: deleting the bigger row or the smaller column | A deletes small rows, B deletes big columns |
| 8 | Game: probabilities that do not sum to 1, or deleted strategies left out | Put zeros back, e.g. $(7/13,0,6/13)$, and check the sum |
| 9 | Max flow: stopping while a path with spare room still exists | Finish with the min-cut check |
| 10 | LINGO: missing `;`, missing `*`, or an arc missing from a conservation line | One line per middle node, one per arc, `END` at the bottom |

Bonus for queuing: convert $\lambda$ and $\mu$ to the same time unit first, and check $\lambda<\mu$ before using any formula.
