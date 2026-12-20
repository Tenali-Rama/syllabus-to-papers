<!-- Written for this repo (not converted); companion to report.html (121 problems, 1,829 team ranks, AMP regionals). -->
# ICPC Amritapuri 2027 — Study Guide v2

> Source: written for this repo as a deep Python-first contest-prep guide. Statistics and topic shares are from `report.html`; all code was written for this guide — run it against the stress tester before trusting it in a contest. Contest date: 2 Jan 2027.

Deep version, built on report.html (121 problems, 1,829 team ranks). Python-first. Contest: 2 Jan 2027. Every topic has: recognition cues → technique catalogue → tested code → traps → drills with a pass criterion.

> **How to use this.** Don't read it passively. For each section: (1) read the cue table, (2) type the code from memory without looking, (3) do the drill, (4) log each problem as `cue → technique → bug I made`. A section is "done" only when its pass criterion is met. ICPC penalty = minutes to solve + 20 per wrong submission on solved problems, so every avoided WA is worth 20 minutes.

## 1 · Toolkit: I/O, templates, stress testing

### Template (save as template.py; start every problem from it)

```python
import sys
from collections import Counter, defaultdict, deque
from math import gcd, isqrt
from itertools import accumulate
from bisect import bisect_left, bisect_right
import heapq
data = sys.stdin.buffer.read().split(); p = 0
def ni():
    global p; p += 1; return int(data[p-1])
def ns():
    global p; p += 1; return data[p-1].decode()
def solve():
    n = ni()
    a = [ni() for _ in range(n)]
    return str(sum(a))
def main():
    t = ni()                       # delete if single test
    print("\n".join(solve() for _ in range(t)))
main()
```

Token reading removes all "how many lines / trailing space" parsing bugs. Use `ns()` for strings without spaces; for grids read `n` strings with `ns()`.

### Stress tester — the single best WA-killer

```python
# stress.py: python stress.py   (needs sol.py, brute.py; edit gen())
import random, subprocess
def gen():
    n = random.randint(1, 6)
    return f"1\n{n}\n" + " ".join(str(random.randint(1, 5)) for _ in range(n)) + "\n"
def run(f, s): return subprocess.run(["python3", f], input=s, capture_output=True, text=True).stdout.split()
for i in range(500):
    s = gen(); a, b = run("sol.py", s), run("brute.py", s)
    if a != b: print("DIFF on:\n" + s, "sol:", a, "brute:", b); break
else: print("all ok")
```

Rule: if a solution gets WA once and you can't see the bug in 3 minutes, write a brute force (try all possibilities, tiny n) and run this. Writing the brute is also how you *discover* patterns (§2).

### Triage after a bad verdict

| Verdict      | Check in this order                                                                                                            |
|--------------|--------------------------------------------------------------------------------------------------------------------------------|
| WA on sample | Misread statement; 0 vs 1-indexing; printing wrong variable                                                                    |
| WA on tests  | n=1 / all equal / max values; "any" vs "min/max"; missing modulo; the impossible case; a variable not reset between test cases |
| RE           | Index out of range; recursion depth; int() on non-number; dict key missing                                                     |
| TLE          | Complexity vs constraints (§7); print inside loop; `in` on a list (use set); string `+=` in loop                               |

**Pass:** stress tester works on a problem you've solved; template loads with no edits.

## 2 · Ad-hoc & constructive math (~45%)

No template exists, but a small set of *moves* solves most easy/medium ones. The report names "freezing on ad-hoc reading" as a top rank-killer, so train the routine until it is automatic.

### The routine (time-box: 5 min thinking before any code)

1.  Restate the problem in one sentence in your own words. Identify: what is given, what is asked (*any* / *min* / *count* / *yes-no*).
2.  Hand-run each sample. Find which operation produced the answer.
3.  Look at constraints: n ≤ 10⁵ → O(n log n) idea; n ≤ 10 → brute force is intended; huge values (10⁹, 10¹⁸) → a formula.
4.  Pick a move from the table below. If none fits in 5 min, write a brute force and print results for n = 1..12.

### Move catalogue

| Move                    | Cue in statement                                 | What to do                                                                                                           |
|-------------------------|--------------------------------------------------|----------------------------------------------------------------------------------------------------------------------|
| Invariant               | "operation", "can you make X", "possible?"       | Find what the operation never changes (sum parity, sum mod k, gcd, count of odds). If target breaks it → impossible. |
| Bounding                | "minimum number of operations"                   | Lower bound from a counting argument; then show a construction hitting it. Answer = max(bound1, bound2) is common.   |
| Extremes                | "maximum/minimum", sorting seems natural         | The max or min element is special. Sort and look at ends.                                                            |
| Small cases → pattern   | Counting/games with a single n                   | Brute force n=1..15, print, guess formula (period, n mod k, powers of 2, triangular numbers), prove loosely, submit. |
| Case split              | Answer differs "when n is odd"                   | Split by parity / n \< small / equal elements. Test each branch by brute force.                                      |
| Pairing / symmetry      | Games; arrays of even length                     | Mirror the opponent; pair index i with n+1-i.                                                                        |
| Construction by pattern | "Output any array/string such that…"             | Try sorted, alternating, rotated by 1, big-small-big-small. Verify with a checker you write.                         |
| Simulation              | Tiny constraints, process described step by step | Just simulate. Don't hunt for cleverness when n ≤ 1000.                                                              |

#### Worked example A — invariant + bounding

Operation: pick two *different* indices, decrease each by 1 (values must stay ≥ 0). Can all elements become 0?

Each operation lowers the sum by 2, so the sum must be even (invariant). Also the largest element needs distinct partners: others must supply at least max total decrements, so `max ≤ sum − max`. Both conditions together are sufficient (always decrement the two largest).

```python
s, m = sum(a), max(a)
print("YES" if s % 2 == 0 and 2*m <= s else "NO")
```

Pattern to remember: **necessary condition from invariant + necessary condition from the extreme element = answer.**

#### Worked example B — game: brute force finds the pattern

Two players alternately remove 1, 2 or 3 stones from n; who takes the last stone wins. Who wins?

```python
win = [False] * 16            # win[n]: player to move wins with n stones
for n in range(1, 16):
    win[n] = any(not win[n-k] for k in (1, 2, 3) if k <= n)
print([n for n in range(16) if not win[n]])   # [0, 4, 8, 12]
```

Losing positions are multiples of 4. Generalise: remove 1..k → first player loses iff `n % (k+1) == 0`. Winning move: leave a multiple of (k+1). If the formula isn't obvious, change the allowed moves in the brute force and look at the new losing set. Always: "no moves = loss; a position is winning iff some move reaches a losing one."

> **Traps.** Forgetting the impossible case (find it first). Reading "any" as "minimum". 1-indexed statement vs 0-indexed list. Not testing n=0/1. Coding before understanding the sample.

**Drill:** 10 problems from AMP 2025 + AMP 2024 (easiest by solve count). For each, write the *move* used in your log. **Pass:** ≥ 6/10 solved in ≤ 20 min each, and you can name the move for every one, including the ones you failed after reading the editorial.

## 3 · Graphs & trees (~25%)

| Cue                                                              | Technique                                    |
|------------------------------------------------------------------|----------------------------------------------|
| "minimum moves/steps", unweighted, grid                          | BFS (visited marked when *pushed*)           |
| several start points ("nearest fire/exit")                       | Multi-source BFS: push all sources at dist 0 |
| components, reachability, flood fill, islands                    | Iterative DFS/BFS or DSU                     |
| groups merge over time, "same group?"                            | DSU                                          |
| two teams, "adjacent must differ", odd cycle                     | Bipartite 2-colouring                        |
| edge weights differ, min total cost                              | Dijkstra (heapq)                             |
| state has extra info (keys, walls broken, parity, position+mask) | BFS over states `(r,c,extra)`                |
| subtree sizes, depth, parent, "tree" given                       | BFS order from root, process in reverse      |
| "order tasks", dependencies, detect cycle in directed graph      | Kahn's topological sort                      |

```python
g = [[] for _ in range(n+1)]
for _ in range(m):
    u, v = ni(), ni(); g[u].append(v); g[v].append(u)

# BFS / multi-source BFS (sources = list of start nodes)
def bfs(sources):
    dist = [-1]*(n+1); q = deque()
    for s in sources: dist[s] = 0; q.append(s)
    while q:
        u = q.popleft()
        for v in g[u]:
            if dist[v] == -1: dist[v] = dist[u]+1; q.append(v)
    return dist

# DSU, iterative find with path halving
par = list(range(n+1))
def find(x):
    while par[x] != x: par[x] = par[par[x]]; x = par[x]
    return x
def union(a, b):
    a, b = find(a), find(b)
    if a == b: return False
    par[a] = b; return True

# Bipartite check
def bipartite():
    col = [-1]*(n+1)
    for s in range(1, n+1):
        if col[s] != -1: continue
        col[s] = 0; q = deque([s])
        while q:
            u = q.popleft()
            for v in g[u]:
                if col[v] == -1: col[v] = col[u]^1; q.append(v)
                elif col[v] == col[u]: return False
    return True

# Tree: parent, order, subtree sizes (root = 1)
parent = [0]*(n+1); order = []; seen = [False]*(n+1)
q = deque([1]); seen[1] = True
while q:
    u = q.popleft(); order.append(u)
    for v in g[u]:
        if not seen[v]: seen[v] = True; parent[v] = u; q.append(v)
size = [1]*(n+1)
for u in reversed(order):
    if parent[u]: size[parent[u]] += size[u]

# Dijkstra; g[u] holds (v, w)
def dijkstra(s):
    INF = float('inf'); d = [INF]*(n+1); d[s] = 0; h = [(0, s)]
    while h:
        du, u = heapq.heappop(h)
        if du > d[u]: continue
        for v, w in g[u]:
            nd = du + w
            if nd < d[v]: d[v] = nd; heapq.heappush(h, (nd, v))
    return d

# Kahn topological sort on directed graph with indegree array indeg
q = deque(i for i in range(1, n+1) if indeg[i] == 0); topo = []
while q:
    u = q.popleft(); topo.append(u)
    for v in g[u]:
        indeg[v] -= 1
        if indeg[v] == 0: q.append(v)
# len(topo) < n  ⇒ cycle
```

#### Worked example — state-space BFS: grid, may break at most K walls

Shortest path from (0,0) to (n−1,m−1) in a grid of `.` and `#`, allowed to walk through at most K walls. The cell alone isn't the state: `(r, c, used)` is.

```python
INF = -1
dist = {(0, 0, 0): 0}; q = deque([(0, 0, 0)]); ans = -1
while q:
    r, c, k = q.popleft(); d = dist[(r, c, k)]
    if (r, c) == (n-1, m-1): ans = d; break
    for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
        nr, nc = r+dr, c+dc
        if not (0 <= nr < n and 0 <= nc < m): continue
        nk = k + (grid[nr][nc] == '#')
        if nk > K or (nr, nc, nk) in dist: continue
        dist[(nr, nc, nk)] = d+1; q.append((nr, nc, nk))
print(ans)
```

Recipe: decide the state, decide the transitions, BFS if every move costs 1 (Dijkstra otherwise). Number of states = product of ranges — check it fits in ~10⁶.

> **Traps.** Recursive DFS (RE on deep trees). Marking visited on pop (queue blow-up/TLE). Forgetting the grid bounds check *before* indexing. Directed vs undirected: adding both edge directions by habit. Unreachable nodes: distance −1/INF must be handled in output. Multiple test cases: rebuild `g`, `dist` every case.

**Drill:** 8 problems (3 grid BFS, 2 components/DSU, 1 bipartite, 1 tree, 1 Dijkstra/state). **Pass:** BFS-grid, DSU, bipartite typed from memory in \< 5 min each with no errors.

## 4 · Number theory & counting (~12%)

| Cue                                                        | Tool                                                           |
|------------------------------------------------------------|----------------------------------------------------------------|
| primes up to 10⁶–10⁷, "count primes" | Sieve (bytearray)                                              |
| factorise many numbers ≤ 10⁶                    | Smallest-prime-factor sieve                                    |
| one number up to 10¹²                           | Trial division to √n / divisors in O(√n)                       |
| gcd / lcm / "make all divisible"                           | `math.gcd`; lcm = a//gcd\*b                                    |
| "modulo 10⁹+7"                                  | Reduce after every ×/+; `pow(a,e,M)`; inverse = `pow(a,M-2,M)` |
| "number of ways to choose / distribute"                    | nCr; stars-and-bars                                            |

```python
MOD = 10**9 + 7
def sieve(N):
    s = bytearray([1])*(N+1); s[0] = s[1] = 0
    for i in range(2, isqrt(N)+1):
        if s[i]: s[i*i::i] = bytearray(len(range(i*i, N+1, i)))
    return s                                  # s[x]==1 ⇒ x prime

def build_spf(N):                             # ok to ~10**6 in Python
    spf = list(range(N+1))
    for i in range(2, isqrt(N)+1):
        if spf[i] == i:
            for j in range(i*i, N+1, i):
                if spf[j] == j: spf[j] = i
    return spf
def factor(x, spf):
    f = {}
    while x > 1: f[spf[x]] = f.get(spf[x], 0) + 1; x //= spf[x]
    return f

def divisors(n):
    ds = []
    for d in range(1, isqrt(n)+1):
        if n % d == 0: ds.append(d); ds.append(n//d) if d*d != n else None
    return ds

N = 200005
fact = [1]*(N+1)
for i in range(1, N+1): fact[i] = fact[i-1]*i % MOD
inv = [1]*(N+1); inv[N] = pow(fact[N], MOD-2, MOD)
for i in range(N, 0, -1): inv[i-1] = inv[i]*i % MOD
def C(n, r): return 0 if r < 0 or r > n else fact[n]*inv[r] % MOD * inv[n-r] % MOD
```

#### Worked example — stars and bars

Distribute n identical candies to k kids, each gets ≥ 1. Count mod 10⁹+7. Give each kid one candy first; distribute the remaining n−k freely: `C(n−1, k−1)`. Variant: each ≥ 0 → `C(n+k−1, k−1)`. Print 0 if n \< k (the `C` function above handles it).

#### Other counting facts worth knowing

Arrangements of n distinct items: n!. Choose ordered pair from n: n(n−1). Subsets of n items: 2ⁿ (`pow(2,n,MOD)`). Pairs with property via complement: total − bad. Sum 1..n = n(n+1)/2 (use `//`). Count of multiples of d up to n: `n//d`. Inclusion–exclusion for two sets: \|A\|+\|B\|−\|A∩B\| (multiples of a or b up to n: n//a+n//b−n//lcm).

> **Traps.** Missing the modulus. Using `/` instead of `//` (floats lose precision above 2⁵³). Sieve of 10⁸ in Python (use C++). Trial-dividing each of many numbers (sieve once). Precomputing factorials to a bound smaller than max n.

**Drill:** 6 problems. **Pass:** sieve and nCr written from memory in 6 min, correct on a brute-force comparison for n ≤ 12.

## 5 · Greedy, sorting, two pointers, binary search (~12%)

| Cue                                             | Technique                                       |
|-------------------------------------------------|-------------------------------------------------|
| "min number of X to cover/schedule"             | Sort by key + sweep; intervals: sort by **end** |
| pairs/triples with sum/difference condition     | Sort, two pointers from both ends               |
| longest/shortest subarray, all values positive  | Sliding window                                  |
| "minimise the maximum" / "maximise the minimum" | Binary search on the answer + greedy check      |
| repeatedly take current largest/smallest        | Heap (`heapq`; negate for max-heap)             |
| "how many at the same time"                     | Event sweep                                     |

```python
# Interval scheduling: max number of non-overlapping intervals
iv.sort(key=lambda x: x[1]); last = -10**18; cnt = 0
for l, r in iv:
    if l >= last: cnt += 1; last = r

# Minimum platforms (event sweep with two sorted lists)
arr, dep = sorted(A), sorted(D); i = j = cur = best = 0
while i < n:
    if arr[i] <= dep[j]: cur += 1; i += 1; best = max(best, cur)
    else: cur -= 1; j += 1

# Sliding window: longest subarray with sum <= S (all a[i] > 0)
l = cur = best = 0
for r in range(n):
    cur += a[r]
    while cur > S: cur -= a[l]; l += 1
    best = max(best, r-l+1)

# Binary search on answer: split a into <= m parts, minimise the largest part sum
def ok(T):
    parts, cur = 1, 0
    for x in a:
        if cur + x > T: parts += 1; cur = x
        else: cur += x
    return parts <= m
lo, hi = max(a), sum(a)
while lo < hi:
    mid = (lo+hi)//2
    if ok(mid): hi = mid
    else: lo = mid+1
print(lo)
```

**Greedy proof in one sentence (exchange argument):** "If an optimal answer chose differently at this step, swapping to my choice keeps it feasible and no worse." If you can't say it, test with the stress tester against brute force.

**Binary-search-on-answer checklist:** (1) answer is monotone (if T works, T+1 works); (2) `lo` = smallest conceivable, `hi` = definitely feasible; (3) `ok(T)` is O(n) greedy; (4) use `lo<hi` with `mid=(lo+hi)//2` and `hi=mid`/`lo=mid+1` to avoid infinite loops.

> **Traps.** Sorting by start instead of end. No tie-break key. Two pointers on unsorted data. Sliding window with negative numbers (invalid). Binary search with a non-monotone check. Sorting a list of pairs and losing original indices — sort `(value, index)`.

**Drill:** 8 problems. **Pass:** for each greedy, you state the sort key and the one-line exchange argument before coding.

## 6 · Prefix sums & basic strings (~5%)

```python
pre = [0] + list(accumulate(a))               # sum a[l..r] (0-idx, inclusive) = pre[r+1]-pre[l]

# Difference array: add v to a[l..r] for many ops, materialise once
diff = [0]*(n+1)
for l, r, v in ops: diff[l] += v; diff[r+1] -= v
a = list(accumulate(diff))[:n]

# 2D prefix sums
P = [[0]*(m+1) for _ in range(n+1)]
for i in range(n):
    for j in range(m):
        P[i+1][j+1] = g[i][j] + P[i][j+1] + P[i+1][j] - P[i][j]
# rectangle rows r1..r2, cols c1..c2 inclusive:
# P[r2+1][c2+1] - P[r1][c2+1] - P[r2+1][c1] + P[r1][c1]

# Count subarrays with sum divisible by k (prefix remainders)
cnt = Counter({0: 1}); s = ans = 0
for x in a:
    s = (s + x) % k; ans += cnt[s]; cnt[s] += 1

# Strings
cnt = Counter(s); is_pal = s == s[::-1]
letters = [0]*26
for ch in s: letters[ord(ch)-97] += 1
t = "".join(sorted(s))                        # anagram key
```

**Idea behind the remainder trick:** subarray (l..r\] has sum divisible by k iff pre\[r\] ≡ pre\[l\] (mod k) — so count equal prefix remainders. Same trick: equal prefix XOR → subarray XOR 0; equal (count of a − count of b) → balanced subarrays (encode a=+1, b=−1).

String problems in this band are counting/manipulation: frequency parity ("can be rearranged to palindrome": at most one odd count), first/last occurrence, adjacent equal pairs, substring by brute force when n ≤ 2000, prefix counts per letter for range queries. No KMP/hashing needed for top-50.

> **Traps.** Mixing prefix conventions (fix: `pre[i]` = sum of the first i elements). `s += c` in loops (use a list + join). Mutating a string (convert to list). Using prefix sums when updates interleave with queries (that needs a Fenwick tree; skip).

**Drill:** 6 problems. **Pass:** subarray-count trick explained aloud without notes.

## 7 · Complexity & Python speed

| n                                | Intended            | In Python                     |
|----------------------------------|---------------------|-------------------------------|
| ≤ 10                             | O(n!) / brute force | fine                          |
| ≤ 20                             | O(2ⁿ)    | borderline, itertools helps   |
| ≤ 2000                           | O(n²)               | ~4·10⁶ ops fine    |
| ≤ 10⁵                 | O(n log n)          | fine with simple loops        |
| ≤ 10⁶                 | O(n)                | use builtins / comprehensions |
| ≥ 10⁷ loop iterations | —                   | port to C++                   |

Python does roughly 10⁷ simple operations per second. Builtins (`sum, sorted, max, Counter, accumulate`) run in C — prefer them to hand loops. Use `set`/`dict` for membership, never `x in list`. Collect output and print once. **Two-strike rule:** TLE twice with a correct algorithm → port to C++ (§9).

## 8 · Practice sets and logging

| Set                                        | Use                                          |
|--------------------------------------------|----------------------------------------------|
| codechef.com/ICPCAMRRP25 (AMP 2025)        | Main drill set; math/ad-hoc heavy            |
| codechef.com/ICPCKANRP25 (Kanpur 2025)     | Mock 1; easiest solved 101/101, then a cliff |
| codechef.com/ICPCAMROS24 (AMP 2024 onsite) | Mock 2                                       |
| codechef.com/AM19MOS (AMP 2019 onsite)     | Mock 3                                       |
| codechef.com/KA19MOS (Kanpur 2019)         | String-heavy drills                          |

**Order problems by solve count** on the standings page: easiest first, always. Skip anything solved by ≤ 15 teams (hard tail).

### Problem log (one row per problem)

```text
problem | minutes | cue I should have spotted | technique | bug/penalty cause | redo date
```

Redo every problem that took \>30 min or got a WA, 2 days later, from a blank file. That's where the learning is.

### Mock post-mortem (after each of the 4 mocks)

\(1\) Time of each AC and of the first attempt. (2) Every WA/RE/TLE and its cause category: misread / edge case / complexity / implementation. (3) Time spent on problems never solved — was the 45-min rule applied? (4) Which topic's cue did you miss? Put it in the next repair day.

## 9 · C++ escape hatch (for the port moment)

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll MOD = 1e9+7;
ll pw(ll b, ll e){ ll r=1; b%=MOD; while(e){ if(e&1) r=r*b%MOD; b=b*b%MOD; e>>=1; } return r; }
int main(){
    ios_base::sync_with_stdio(false); cin.tie(NULL);
    int n; cin >> n;
    vector<ll> a(n); for(auto& x : a) cin >> x;
    // sieve: vector<char> s(N+1,1); for(ll i=2;i*i<=N;i++) if(s[i]) for(ll j=i*i;j<=N;j+=i) s[j]=0;
    cout << accumulate(a.begin(), a.end(), 0LL) << "\n";
}
```

**Traps:** `int` overflows at 2.1·10⁹ (use `ll`; cast before multiplying: `(ll)a*b`). Negative mod: `((x%MOD)+MOD)%MOD`. `endl` flushes — use `"\n"`. Uninitialised variables and out-of-bounds are silent. Port only an algorithm that is already correct in Python; keep the Python as your reference for the stress test.

## 10 · Contest-day protocol (2 Jan)

1.  **Minutes 0–20:** read all statements. Mark each E / M / H using constraints, sample, and the scoreboard solve counts as it fills. Write the order on paper.
2.  **Easy band first:** aim for the easiest 4 accepted by minute 120. Penalty counts, so speed matters as much as count.
3.  **Before submit:** read constraints aloud (n size, modulo?, multiple tests?), run the samples, run n=1 and an all-equal case, check output format. One WA = 20 minutes.
4.  **45-minute rule:** no new idea for 45 min → park it, write one line of what you tried, switch.
5.  **Mediums** (15–40% solved) are where rank 50 is won: after the easy band, take the medium whose cue you recognise from your log, not the one that looks shortest.
6.  **Hard tail:** one person only, never at the expense of an unattempted easy/medium.
7.  **If the set feels brutal:** everyone's does. In the hardest historical set (Kanpur 2023) rank 50 was 2 solves — fastest clean easy solves win.
8.  **Setup the night before:** template.py, stress.py, C++ snippets in files you can open in 5 seconds; test the judge login and language version.

> **Benchmark:** 4 solves in 5 h is achievable; 5 fast, clean solves is the rank-50 line; 6 solves would plausibly be top 30 with ~380 teams. Skipped on purpose: flows, geometry theorems, suffix structures, heavy DP — nothing above the top-50 line needed them.
