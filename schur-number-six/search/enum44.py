"""All 4-colourings of [1,44] with no monochromatic x+y=z (x=y allowed), up to colour renaming
   (value precedence). Report palindrome-defect sets and cyclicity mod 45."""
import collections
from pysat.solvers import Solver
n, k = 44, 4
v = lambda x, c: (x - 1) * k + c + 1
cl = [[v(x, c) for c in range(k)] for x in range(1, n + 1)]
for x in range(1, n + 1):
    for a in range(k):
        for b in range(a + 1, k): cl.append([-v(x, a), -v(x, b)])
for x in range(1, n // 2 + 1):
    for y in range(x, n - x + 1):
        for c in range(k): cl.append(sorted({-v(x, c), -v(y, c), -v(x + y, c)}))
sols = []
with Solver(name="cadical195", bootstrap_with=cl) as s:
    while s.solve():
        m = set(l for l in s.get_model() if l > 0)
        w = [next(c for c in range(k) if v(x, c) in m) for x in range(1, n + 1)]
        s.add_clause([-v(x, w[x - 1]) for x in range(1, n + 1)])
        mp = {}; cw = []
        for c in w:
            if c not in mp: mp[c] = len(mp)
            cw.append(mp[c])
        sols.append(tuple(cw))
sols = sorted(set(sols))
print("colourings of [1,44] (all labelings blocked; distinct up to renaming):", len(sols))
N = 45; hist = collections.Counter()
for w in sols:
    c = (None,) + w
    D = tuple(x for x in range(1, 23) if c[x] != c[N - x])
    cyc = all(not ((x + y) % N and c[x] == c[y] == c[(x + y) % N]) for x in range(1, N) for y in range(x, N))
    hist[(len(D), cyc)] += 1
for kk, vv in sorted(hist.items()): print("defect pairs", kk[0], "cyclic mod 45", kk[1], "count", vv)
best = min(sols, key=lambda w: sum(1 for x in range(1, 23) if w[x - 1] != w[N - x - 1]))
c = (None,) + best
print("min-defect example:", "".join(map(str, best)), "defects", [x for x in range(1, 23) if c[x] != c[N - x]])
