"""Exact check 1 (Python, arbitrary-precision integers).

Bases: 3-subsets of E admitting a system of distinct representatives of
(A1, A2, A3), found by trying all 6 assignments. The basis generating
polynomial is evaluated term by term in Gaussian integers.
"""
from itertools import combinations, permutations

A = [  # presentation (A1, A2, A3) of M on E = {0, ..., 10}
    {0, 3, 4, 5, 6, 9, 10},
    {1, 3, 4, 7, 8, 9, 10},
    {2, 5, 6, 7, 8, 9, 10},
]
N = 11
# zero in the open right half-plane: w[k] = (Re, Im)
W = [(205, 55350), (205, 55350), (205, 46125), (1732, -14301)] \
    + [(205, -11070)] * 5 + [(205, 5535)] * 2
# real point for the Rayleigh-difference certificate (elements 2, 3 free)
Y = {0: -9, 1: -9, 4: 2, 5: 2, 6: 2, 7: 2, 8: 2, 9: -1, 10: -1}


def mul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


bases = [S for S in combinations(range(N), 3)
         if any(all(S[t] in A[p[t]] for t in range(3)) for p in permutations(range(3)))]

f = (0, 0)
for S in bases:
    t = (1, 0)
    for e in S:
        t = mul(t, W[e])
    f = (f[0] + t[0], f[1] + t[1])

# f = a + b*x2 + c*x3 + d*x2*x3 at the real point; Rayleigh difference is b*c - a*d
a = b = c = d = 0
for S in bases:
    t = 1
    for e in S:
        if e not in (2, 3):
            t *= Y[e]
    if 2 in S and 3 in S:
        d += t
    elif 2 in S:
        b += t
    elif 3 in S:
        c += t
    else:
        a += t

print("number of bases:", len(bases))
print("non-bases:", [S for S in combinations(range(N), 3) if S not in bases])
print("all Re w_k > 0:", all(w[0] > 0 for w in W))
print("B_M(w) =", f)
print("Rayleigh difference D_{2,3}(y) = b*c - a*d =", b * c - a * d)
assert len(bases) == 153 and all(w[0] > 0 for w in W) and f == (0, 0) and b * c - a * d < 0
print("OK")
