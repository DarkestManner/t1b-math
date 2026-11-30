"""Proposition 3(4): palindromic Schur 4-colourings of [1,43] (up to renaming) and, for each FS-type
4-colouring of [1,44] (palindromic about 45 except the pair {15,30}), the longest initial segment it
shares with a palindromic colouring of [1,43]."""
import collections
from pysat.solvers import Solver
def canon(w):
    mp = {}; return tuple(mp.setdefault(c, len(mp)) for c in w)
def allcol(n, k, E=()):
    v = lambda x, c: (x - 1) * k + c + 1
    cl = [[v(x, c) for c in range(k)] for x in range(1, n + 1)]
    for x in range(1, n + 1):
        for a in range(k):
            for b in range(a + 1, k): cl.append([-v(x, a), -v(x, b)])
    for x in range(1, n // 2 + 1):
        for y in range(x, n - x + 1):
            for c in range(k): cl.append(sorted({-v(x, c), -v(y, c), -v(x + y, c)}))
    for x in range(1, n + 1):                      # palindromic about n+1, except on E
        y = n + 1 - x
        if x < y and x not in E:
            for c in range(k): cl += [[-v(x, c), v(y, c)], [v(x, c), -v(y, c)]]
    out = set()
    with Solver(name="cadical195", bootstrap_with=cl) as s:
        while s.solve():
            m = set(l for l in s.get_model() if l > 0)
            w = [next(c for c in range(k) if v(x, c) in m) for x in range(1, n + 1)]
            s.add_clause([-v(x, w[x - 1]) for x in range(1, n + 1)])
            out.add(canon(w))
    return sorted(out)
def lcp(a, b):
    i = 0
    while i < min(len(a), len(b)) and a[i] == b[i]: i += 1
    return i
sym43 = allcol(43, 4); fs44 = allcol(44, 4, E=(15,))
print("palindromic 4-colourings of [1,43]:", len(sym43), " FS-type 4-colourings of [1,44]:", len(fs44))
d = collections.Counter(max(lcp(a, b) for b in sym43) for a in fs44)
print("longest common initial segment with a palindromic 43 -> number of FS-type 44s:", sorted(d.items()))
