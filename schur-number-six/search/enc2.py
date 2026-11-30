"""Integer 6-colourings of [1,n] (x=y allowed), variables v(x,c) for x in 1..n.
   options: pal = tie c(x)=c(n+1-x) for x not in E; cyc = also forbid x+y=z+(n+1);
   prefix = fixed colours of 1..L (assumptions)."""
import sys, time
from pysat.solvers import Solver
def build(n, k=6, pal=False, E=(), cyc=False):
    v = lambda x, c: (x - 1) * k + c + 1
    cl = [[v(x, c) for c in range(k)] for x in range(1, n + 1)]
    for x in range(1, n + 1):
        for a in range(k):
            for b in range(a + 1, k): cl.append([-v(x, a), -v(x, b)])
    T = set()
    for x in range(1, n // 2 + 1):
        for y in range(x, n - x + 1): T.add(tuple(sorted({x, y, x + y})))
    if cyc:
        N = n + 1
        for x in range(1, N):
            for y in range(x, N):
                z = x + y - N
                if z >= 1: T.add(tuple(sorted({x, y, z})))
    for t in T:
        for c in range(k): cl.append([-v(a, c) for a in t])
    E = set(E)
    if pal:
        for x in range(1, n + 1):
            y = n + 1 - x
            if x < y and x not in E and y not in E:
                for c in range(k): cl += [[-v(x, c), v(y, c)], [v(x, c), -v(y, c)]]
    return cl, v
def decode(model, n, k, v):
    S = set(l for l in model if l > 0)
    return [next(c for c in range(k) if v(x, c) in S) for x in range(1, n + 1)]
def valid(w):
    n = len(w); c = [None] + list(w)
    return all(not (c[x] == c[y] == c[x + y]) for x in range(1, n // 2 + 1) for y in range(x, n - x + 1))
