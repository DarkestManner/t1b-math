"""Numerical minimality scan over all simple rank-3 positroids on n points (not an exact check).

A simple rank-3 positroid on Z_n is given by its lines: cyclic intervals of size >= 3, any two
sharing at most one point (an endpoint of both). Up to rotation and reflection there are
8, 13, 24, 40, 71, 119, 216, 372 such configurations for n = 6, ..., 13.

By Branden (Adv. Math. 216, 2007, Thm 5.6) the basis generating polynomial is stable iff every
Rayleigh difference D_ij = b*c - a*d (B_M = a + b x_i + c x_j + d x_i x_j) is >= 0 on R^n.
For every configuration and every pair class we minimise D_ij / |y|^4: 200 L-BFGS-B starts in the
subspace where points with the same line memberships share a value, plus 40 starts in full space.

Usage: OMP_NUM_THREADS=1 python3 scan_rank3.py N   (prints every configuration with a negative value)
"""
import itertools
import sys

import numpy as np
from scipy.optimize import minimize


def configurations(n):
    ivs = list({frozenset((a + t) % n for t in range(L)) for a in range(n) for L in range(3, n)})

    def canon(fam):
        keys = []
        for r in range(n):
            for s in (1, -1):
                keys.append(tuple(sorted(tuple(sorted((s * x + r) % n for x in I)) for I in fam)))
        return min(keys)

    out = set()

    def rec(start, cur):
        out.add(canon(cur))
        for k in range(start, len(ivs)):
            if all(len(ivs[k] & J) <= 1 for J in cur):
                rec(k + 1, cur + [ivs[k]])

    rec(0, [])
    return sorted(out)


def rayleigh(n, bases, i, j):
    others = [k for k in range(n) if k not in (i, j)]
    pos = {k: t for t, k in enumerate(others)}
    m = len(others)
    grp = {k: [] for k in "abcd"}
    for S in bases:
        hi, hj = i in S, j in S
        rest = [pos[k] for k in S if k not in (i, j)]
        grp["d" if hi and hj else "b" if hi else "c" if hj else "a"].append(rest + [m] * (3 - len(rest)))
    arr = {k: np.array(v, dtype=int).reshape(-1, 3) for k, v in grp.items()}

    def fg(y):
        yy = np.append(y, 1.0)
        V, G = {}, {}
        for k, A in arr.items():
            g = np.zeros(m + 1)
            if len(A):
                y0, y1, y2 = yy[A[:, 0]], yy[A[:, 1]], yy[A[:, 2]]
                V[k] = (y0 * y1 * y2).sum()
                np.add.at(g, A[:, 0], y1 * y2)
                np.add.at(g, A[:, 1], y0 * y2)
                np.add.at(g, A[:, 2], y0 * y1)
            else:
                V[k] = 0.0
            G[k] = g[:m]
        D = V["b"] * V["c"] - V["a"] * V["d"]
        gD = G["b"] * V["c"] + V["b"] * G["c"] - G["a"] * V["d"] - V["a"] * G["d"]
        s = y @ y
        return D / s**2, gD / s**2 - 4 * D * y / s**3

    return fg, others


def scan(n, lines, sym_starts=200, full_starts=40, seed=0):
    L = [set(l) for l in lines]
    bases = [S for S in itertools.combinations(range(n), 3) if not any(set(S) <= l for l in L)]
    sig = {}
    for e in range(n):
        sig.setdefault(tuple(k for k, l in enumerate(L) if e in l), []).append(e)
    C = list(sig.values())
    rng = np.random.default_rng(seed)
    best = (np.inf, None)
    for a in range(len(C)):
        for b in range(a, len(C)):
            if a == b and len(C[a]) < 2:
                continue
            i, j = C[a][0], (C[b][1] if a == b else C[b][0])
            fg, others = rayleigh(n, bases, i, j)
            cls = [[t for t, k in enumerate(others) if k in c] for c in C]
            P = np.zeros((len(others), len(cls)))
            for q, c in enumerate(cls):
                P[c, q] = 1.0
            P = P[:, P.sum(axis=0) > 0]

            def fs(u):
                f, g = fg(P @ u)
                return f, P.T @ g

            for _ in range(sym_starts):
                r = minimize(fs, rng.normal(size=P.shape[1]), jac=True, method="L-BFGS-B")
                best = min(best, (r.fun, (i, j)))
            for _ in range(full_starts):
                r = minimize(fg, rng.normal(size=len(others)), jac=True, method="L-BFGS-B")
                best = min(best, (r.fun, (i, j)))
    return best


if __name__ == "__main__":
    n = int(sys.argv[1])
    confs = configurations(n)
    neg = 0
    for idx, fam in enumerate(confs):
        v, p = scan(n, [list(l) for l in fam], seed=idx)
        if v < -1e-9:
            neg += 1
            print(f"negative {v:.5f} lines {[sorted(l) for l in fam]} pair {p}", flush=True)
    print(f"n={n}: {len(confs)} configurations, {neg} with a negative Rayleigh difference")
