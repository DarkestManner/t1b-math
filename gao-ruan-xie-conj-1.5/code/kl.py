"""Exact computation of KL, inverse KL, Z and inverse Z polynomials of a matroid
from its lattice of flats.  Polynomials are lists of Python ints (index = degree).

Definitions (Elias-Proudfoot-Wakefield, Gao-Xie, Proudfoot-Xu-Young, FMSV/GRX):
  chi_[F,G](t) = sum_{F<=K<=G} mu(F,K) t^{rk G - rk K}
  P: t^{rk} P_[F,G](1/t) = sum_{F<=K<=G} chi_[F,K](t) P_[K,G](t),  deg P < rk/2, P_[F,F]=1
  Qhat = P^{-1} in the incidence algebra, Q = (-1)^rk Qhat
  Y_M(t) = (-1)^rk M * sum_F (-1)^{rk F} Q_{M|F}(t) t^{rk M/F} mu_{M/F}
         = sum_F Q_{M|F}(t) t^{rk M/F} |mu_{M/F}|
"""
from itertools import combinations


def padd(a, b, c=1):
    n = max(len(a), len(b))
    r = [0] * n
    for i, x in enumerate(a):
        r[i] += x
    for i, x in enumerate(b):
        r[i] += c * x
    return r


def pmul(a, b):
    if not a or not b:
        return []
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return r


def trim(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a


def shift(a, k):
    return [0] * k + list(a)


class Lattice:
    """Graded lattice given by elements 0..N-1 with ranks and an order relation.
    leq(i, j) must be a fast test.  Element 0 is the bottom, N-1 the top."""

    def __init__(self, ranks, upsets):
        # upsets[i] = set of j with i <= j (including i)
        self.N = len(ranks)
        self.rk = ranks
        self.up = [sorted(u, key=lambda j: ranks[j]) for u in upsets]
        self.upset = [set(u) for u in upsets]
        self.bot = min(range(self.N), key=lambda i: ranks[i])
        self.top = max(range(self.N), key=lambda i: ranks[i])
        self._mu = None

    def interval(self, i, j):
        # elements k with i<=k<=j, sorted by rank
        return [k for k in self.up[i] if j in self.upset[k]]

    def mobius_all(self):
        if self._mu is not None:
            return self._mu
        mu = [dict() for _ in range(self.N)]
        for i in range(self.N):
            m = mu[i]
            ups = self.up[i]
            for j in ups:
                if j == i:
                    m[j] = 1
                    continue
                s = 0
                for k in ups:
                    if k != j and j in self.upset[k] and k in m:
                        s += m[k]
                m[j] = -s
        self._mu = mu
        return mu

    def mobius_to_top(self):
        """mu(F, top) for all F, computed top-down."""
        top = self.top
        mu = {top: 1}
        order = sorted(range(self.N), key=lambda i: -self.rk[i])
        for i in order:
            if i == top:
                continue
            s = 0
            for k in self.up[i]:
                if k != i:
                    s += mu[k]
            mu[i] = -s
        return mu


def kl_all(L):
    """P_[F,G] for all pairs, by the defining recursion.  Returns dict of dicts."""
    mu = L.mobius_all()
    rk = L.rk
    N = L.N
    # chi_[F,G]
    chi = [dict() for _ in range(N)]
    for i in range(N):
        for j in L.up[i]:
            d = rk[j] - rk[i]
            c = [0] * (d + 1)
            for k in L.interval(i, j):
                c[rk[j] - rk[k]] += mu[i][k]
            chi[i][j] = c
    P = [dict() for _ in range(N)]
    # process pairs by increasing rank difference
    pairs = sorted(((i, j) for i in range(N) for j in L.up[i]), key=lambda p: rk[p[1]] - rk[p[0]])
    for (i, j) in pairs:
        d = rk[j] - rk[i]
        if d == 0:
            P[i][j] = [1]
            continue
        # RHS without the k=i term (chi_[i,i]=1 times P_[i,j]) -> sum_{k>i} chi_[i,k] P_[k,j]
        R = [0] * (d + 1)
        for k in L.interval(i, j):
            if k == i:
                continue
            R = padd(R, pmul(chi[i][k], P[k][j]))
        # t^d P(1/t) - P(t) = R ; P has deg < d/2
        R = R + [0] * (d + 1 - len(R))
        p = [0] * ((d + 1) // 2)
        for a in range(len(p)):
            # coefficient of t^a in LHS is -p[a] (since t^d P(1/t) has degrees > d/2)
            p[a] = -R[a]
        # consistency: coefficient of t^{d-a} must be p[a]
        for a in range(len(p)):
            assert R[d - a] == p[a], ("KL recursion inconsistent", i, j, R, p)
        for a in range((d + 1) // 2, d - (d + 1) // 2 + 1):
            assert R[a] == 0, ("KL middle nonzero", R)
        P[i][j] = trim(p) or [0]
    return P


def inverse_kl_lower(L, P=None):
    """Q_[bot,G] for all G, via Qhat = P^{-1}."""
    if P is None:
        P = kl_all(L)
    rk = L.rk
    b = L.bot
    Qh = {}
    for j in sorted(L.up[b], key=lambda x: rk[x]):
        if j == b:
            Qh[j] = [1]
            continue
        s = []
        for k in L.interval(b, j):
            if k == j:
                continue
            s = padd(s, pmul(Qh[k], P[k][j]))
        Qh[j] = [-x for x in s]  # since P_[j,j]=1
    Q = {j: trim([((-1) ** (rk[j] - rk[b])) * x for x in Qh[j]]) for j in Qh}
    return Q


def inverse_Z(L, P=None, Q=None):
    if Q is None:
        Q = inverse_kl_lower(L, P)
    mu_top = L.mobius_to_top()
    rk = L.rk
    r = rk[L.top] - rk[L.bot]
    Y = [0] * (r + 1)
    for F in range(L.N):
        d = rk[L.top] - rk[F]
        term = [abs(mu_top[F]) * x for x in Q[F]]
        Y = padd(Y, shift(term, d))
    return trim(Y)


def Z_poly(L, P=None):
    if P is None:
        P = kl_all(L)
    rk = L.rk
    r = rk[L.top] - rk[L.bot]
    Z = [0] * (r + 1)
    for F in range(L.N):
        Z = padd(Z, shift(P[F][L.top], rk[F] - rk[L.bot]))
    return trim(Z)


def inverse_Z_fast(L):
    """Y via palindromicity: Q_G determined from lower terms (needs mu all pairs).
    Independent route used as a cross-check (assumes Y palindromic, BHMPW)."""
    mu = L.mobius_all()
    rk = L.rk
    b = L.bot
    Q = {}
    Yl = {}
    for G in sorted(L.up[b], key=lambda x: rk[x]):
        r = rk[G] - rk[b]
        S = [0] * (r + 1)
        for F in L.interval(b, G):
            if F == G:
                continue
            S = padd(S, shift([abs(mu[F][G]) * x for x in Q[F]], rk[G] - rk[F]))
        S = S + [0] * (r + 1 - len(S))
        q = [0] * ((r + 1) // 2) if r > 0 else [1]
        if r > 0:
            for a in range(len(q)):
                q[a] = S[r - a] - S[a]
        Q[G] = trim(q)
        Yl[G] = trim(padd(S, q))
    return Yl[L.top], Q


# ---------------- matroid -> lattice of flats ----------------

def lattice_from_closure(n, closure, rank_of_flat=None):
    """Build lattice of flats. closure: bitmask -> bitmask."""
    bot = closure(0)
    flats = {bot: 0}
    levels = [[bot]]
    while True:
        nxt = set()
        for F in levels[-1]:
            for e in range(n):
                if not (F >> e) & 1:
                    G = closure(F | (1 << e))
                    nxt.add(G)
        nxt -= set(flats)
        if not nxt:
            break
        r = len(levels)
        for G in nxt:
            flats[G] = r
        levels.append(sorted(nxt))
    fl = [F for lev in levels for F in lev]
    ranks = [flats[F] for F in fl]
    idx = {F: i for i, F in enumerate(fl)}
    N = len(fl)
    ups = []
    for i, F in enumerate(fl):
        ups.append({j for j, G in enumerate(fl) if G & F == F})
    L = Lattice(ranks, ups)
    L.flats = fl
    return L


def closure_from_rank(n, rank):
    def cl(S):
        r = rank(S)
        T = S
        for e in range(n):
            if not (S >> e) & 1 and rank(S | (1 << e)) == r:
                T |= 1 << e
        return T
    return cl


def is_log_concave(a):
    return all(a[i] * a[i] >= a[i - 1] * a[i + 1] for i in range(1, len(a) - 1))


def lc_defects(a):
    return [(i, a[i] * a[i] - a[i - 1] * a[i + 1]) for i in range(1, len(a) - 1) if a[i] * a[i] < a[i - 1] * a[i + 1]]


def is_unimodal(a):
    i = 0
    while i + 1 < len(a) and a[i] <= a[i + 1]:
        i += 1
    while i + 1 < len(a) and a[i] >= a[i + 1]:
        i += 1
    return i == len(a) - 1


def no_internal_zeros(a):
    nz = [i for i, x in enumerate(a) if x != 0]
    return all(a[i] != 0 for i in range(nz[0], nz[-1] + 1)) if nz else True
