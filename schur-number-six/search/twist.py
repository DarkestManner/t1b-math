"""k-colourings of [1,n], sum-free (x=y allowed), with twisted mirror symmetry c(n+1-x) = sigma(c(x)).
   sigma given as a permutation string, e.g. '1023' for k=4 swapping 0,1. Optional cyclic mod n+1."""
import sys, time, argparse
from pysat.solvers import Solver
def build(n, k, sigma, cyc=False, c1=0):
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
                if x + y - N >= 1: T.add(tuple(sorted({x, y, x + y - N})))
    for t in T:
        for c in range(k): cl.append([-v(a, c) for a in t])
    if sigma is not None:
        for x in range(1, n + 1):
            y = n + 1 - x
            if x <= y:
                for c in range(k): cl += [[-v(x, c), v(y, sigma[c])], [v(x, c), -v(y, sigma[c])]]
    cl.append([v(1, c1)])
    return cl, v
def decode(m, n, k, v):
    S = set(l for l in m if l > 0); return [next(c for c in range(k) if v(x, c) in S) for x in range(1, n + 1)]
def valid(w):
    n = len(w); c = [None] + w
    return all(c[x] != c[y] or c[y] != c[x + y] for x in range(1, n // 2 + 1) for y in range(x, n - x + 1))
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("n", type=int); ap.add_argument("k", type=int)
    ap.add_argument("sigma"); ap.add_argument("--cyc", action="store_true"); ap.add_argument("--budget", type=int, default=0); ap.add_argument("--c1", type=int, default=0)
    a = ap.parse_args()
    sigma = None if a.sigma == "none" else [int(ch) for ch in a.sigma]
    cl, v = build(a.n, a.k, sigma, a.cyc, a.c1); t0 = time.time()
    with Solver(name="cadical195", bootstrap_with=cl) as s:
        if a.budget: s.conf_budget(a.budget); r = s.solve_limited()
        else: r = s.solve()
        extra = ""
        if r: w = decode(s.get_model(), a.n, a.k, v); extra = "valid=%s word=%s" % (valid(w), "".join(map(str, w)) if a.n < 60 else "")
        print("n", a.n, "k", a.k, "sigma", a.sigma, "cyc", a.cyc, "c1", a.c1, {True: "SAT", False: "UNSAT", None: "UNKNOWN"}[r], "%.1fs" % (time.time() - t0), extra, flush=True)
