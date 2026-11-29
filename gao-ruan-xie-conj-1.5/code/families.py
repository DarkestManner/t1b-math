from kl import *
from pg import qbin, qint
from math import factorial, comb
from fractions import Fraction

def fill_Q(S, r):
    """Given S = Y minus the Q_M term (as list), return Q via palindromicity."""
    S = S + [0]*(r+1-len(S))
    if r == 0: return [1]
    return trim([S[r-a]-S[a] for a in range((r+1)//2)])

def check(name, Y):
    assert Y == Y[::-1], (name, Y)
    d = lc_defects(Y)
    u = is_unimodal(Y)
    if d or not u:
        print("FAIL", name, Y, "LC defects", d, "unimodal", u)
        return False
    return True

# ---- braid matroids via EGF:  sum Y_n x^n/n! = -(1/t) log(1 - t G),  G = sum_{b>=1} Q_b x^b/b!
def braid(NMAX):
    # Y_{K_n}: rank n-1.  Use exact rationals via ints times factorials: work with coefficient dicts
    # Direct formula: Y_n = sum over set partitions of [n] into k blocks of prod Q_{b_i} * t^{k-1} (k-1)!
    # Compute B[n][k] = sum over partitions of [n] into k blocks of prod Q_{b_i} (poly), via recursion on block containing element 1.
    Q = {1: [1]}
    Ys = {}
    B = {(0,0): [1]}
    for n in range(1, NMAX+1):
        # B[(n,k)] for k>=2 uses Q_b, b<n; B[(n,1)] = Q_n unknown
        for k in range(2, n+1):
            s = []
            for b in range(1, n-k+2):
                if (n-b, k-1) in B:
                    s = padd(s, [comb(n-1, b-1)*x for x in pmul(Q[b], B[(n-b, k-1)])])
            B[(n,k)] = s
        S = [0]*n
        for k in range(2, n+1):
            S = padd(S, shift([factorial(k-1)*x for x in B[(n,k)]], k-1))
        r = n-1
        Qn = fill_Q(S, r) if n > 1 else [1]
        Q[n] = Qn
        B[(n,1)] = Qn
        Ys[n] = trim(padd(S, Qn))
    return Ys, Q

Ys, Qb = braid(30)
print("braid Q_5,Q_6:", Qb[5], Qb[6], " Y_6:", Ys[6])
bad = [n for n in Ys if n>=2 and not check("K%d"%n, Ys[n])]
print("braid up to 30 failures:", bad)
