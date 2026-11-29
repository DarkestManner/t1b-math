"""Exact P, Z, Q, Y and Mobius invariant of Schubert (nested) matroids.

A nested matroid is given by its chain of cyclic flats Z_0 = {} < Z_1 < ... < Z_s (= E),
with cardinalities z_j and ranks r_j.  Rank function r(X) = min_j ( r_j + |X \\ Z_j| ).

Flats: F = Z_i u S with S subset of E \\ Z_i, |S| <= r_{i+1} - r_i - 1   (i < s),  and F = E.
  rank F = r_i + |S|
  M|F  = (M|Z_i) (+) Boolean(|S|)           -> Q, P, mu multiplicative
  M/F  = nested matroid with data (z_j - z_i - |S cap Z_j|, r_j - r_i - |S cap Z_j|)_{j>=i}
Everything is recursive with memoisation on normalised data.
"""
from functools import lru_cache
from itertools import product
from math import comb


def padd(a, b, c=1):
    n = max(len(a), len(b))
    r = [0] * n
    for i, x in enumerate(a):
        r[i] += x
    for i, x in enumerate(b):
        r[i] += c * x
    return r


def trim(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a


def normalize(data):
    """data: list of (z, r) with z nondecreasing, first (0,0).  Returns canonical tuple."""
    data = sorted(data)
    zs = [z for z, _ in data]
    rs = [r for _, r in data]
    # actual ranks of the Z_j
    R = []
    for j, zj in enumerate(zs):
        R.append(min(rs[l] + max(0, zj - zs[l]) for l in range(len(zs))))
    # merge equal z (keep min rank)
    pts = {}
    for z, r in zip(zs, R):
        pts[z] = min(r, pts.get(z, r))
    L = sorted(pts.items())
    changed = True
    while changed:
        changed = False
        for j in range(1, len(L) - 1):
            (z0, r0), (z1, r1), (z2, r2) = L[j - 1], L[j], L[j + 1]
            if r2 == r1 or r1 - r0 == z1 - z0:
                del L[j]
                changed = True
                break
    return tuple(L)


def rank_of(data):
    return data[-1][1]


def flats(data):
    """Yield (count, i, s, contraction_data) for all flats except E itself.
    i = index of the largest cyclic flat Z_i inside F, s = |S|."""
    zs = [z for z, _ in data]
    rs = [r for _, r in data]
    k = len(data) - 1
    for i in range(k):
        # F = Z_i u S is a flat with cyclic part Z_i  iff  |S cap Z_j| <= r_j - r_i - 1 for all j > i
        caps = [rs[j] - rs[i] - 1 for j in range(i + 1, k + 1)]
        blocks = [zs[j] - zs[j - 1] for j in range(i + 1, k + 1)]
        ranges = [range(0, min(b, caps[-1]) + 1) for b in blocks]
        for dist in product(*ranges):
            ok = True
            acc = 0
            for d, c in zip(dist, caps):
                acc += d
                if acc > c:
                    ok = False
                    break
            if not ok:
                continue
            s = sum(dist)
            cnt = 1
            for b, d in zip(blocks, dist):
                cnt *= comb(b, d)
            # contraction data
            cd = [(0, 0)]
            acc = 0
            for idx, j in enumerate(range(i + 1, k + 1)):
                acc += dist[idx]
                cd.append((zs[j] - zs[i] - acc, rs[j] - rs[i] - acc))
            yield cnt, i, s, normalize(cd)


def restriction(data, i):
    return normalize(list(data[: i + 1]))


@lru_cache(None)
def mu(data):
    """Signed Mobius invariant mu(bottom, top) of the lattice of flats."""
    r = rank_of(data)
    if r == 0:
        return 1
    tot = 0
    for cnt, i, s, cd in flats(data):
        tot += cnt * mu(restriction(data, i)) * (-1) ** s
    return -tot


def fill_low(S, r):
    """Given S (coefficients of a polynomial minus its low part X with deg X < r/2),
    with S + X palindromic of degree r, return X."""
    S = list(S) + [0] * (r + 1 - len(S))
    return trim([S[r - a] - S[a] for a in range((r + 1) // 2)])


@lru_cache(None)
def QY(data):
    """(Q_M, Y_M) for the nested matroid with normalised data."""
    r = rank_of(data)
    if r == 0:
        return (1,), (1,)
    S = [0] * (r + 1)
    for cnt, i, s, cd in flats(data):
        Qr, _ = QY(restriction(data, i))
        m = abs(mu(cd))
        rkF = data[i][1] + s
        for a, x in enumerate(Qr):
            S[r - rkF + a] += cnt * m * x
    Q = fill_low(S, r)
    Y = trim(padd(S, Q))
    return tuple(Q), tuple(Y)


@lru_cache(None)
def PZ(data):
    """(P_M, Z_M) via palindromicity of Z_M = sum_F t^{rk F} P_{M/F}."""
    r = rank_of(data)
    if r == 0:
        return (1,), (1,)
    S = [0] * (r + 1)
    S[r] += 1  # F = E
    for cnt, i, s, cd in flats(data):
        rkF = data[i][1] + s
        if rkF == 0:
            continue  # F = empty flat gives P_M itself
        Pc, _ = PZ(cd)
        for a, x in enumerate(Pc):
            S[rkF + a] += cnt * x
    P = fill_low(S, r)
    Z = trim(padd(S, P))
    return tuple(P), tuple(Z)


def Y(data):
    return list(QY(normalize(data))[1])


def Q(data):
    return list(QY(normalize(data))[0])


def P(data):
    return list(PZ(normalize(data))[0])


def Z(data):
    return list(PZ(normalize(data))[1])


# Golay G24 condensed Schubert expansion (arXiv:2609.20903, Section 6)
GOLAY_BLOCKS = {0: (0, 0), 1: (8, 7), 2: (12, 10), 3: (12, 11), 4: (16, 11), 5: (24, 12)}
GOLAY_CHAINS = {
    (0, 5): -123003, (0, 1, 5): 190509, (0, 2, 5): 141680, (0, 3, 5): 2576,
    (0, 4, 5): 190509, (0, 1, 2, 5): -212520, (0, 1, 4, 5): -296010,
    (0, 2, 4, 5): -212520, (0, 1, 2, 4, 5): 318780,
}


def golay(invariant):
    tot = []
    for chain, lam in GOLAY_CHAINS.items():
        data = [GOLAY_BLOCKS[b] for b in chain]
        tot = padd(tot, [lam * x for x in invariant(data)])
    return trim(tot)
