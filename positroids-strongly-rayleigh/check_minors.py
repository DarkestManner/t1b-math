"""Exact check 1 (Python, arbitrary-precision integers).

Computes every 3x3 minor of the 3x13 matrix with columns (x, y, 1) by cofactor expansion,
checks they are all >= 0 (totally nonnegative), takes the bases to be the column triples with a
nonzero minor, and evaluates the basis generating polynomial term by term in Gaussian integers.
"""
from itertools import combinations

PTS = [(2, 0), (5, 0), (6, 0), (7, 0), (7, 1), (5, 3), (4, 4), (3, 5), (0, 8),
       (0, 5), (0, 4), (0, 3), (0, 1)]
COLS = [(x, y, 1) for x, y in PTS]
# zero of B_M with every coordinate in the open right half-plane: (Re, Im)
W = [(299, 5980)] * 3 + [(1679, 7758)] + [(299, -11960)] * 4 + [(598, 29302)] + [(299, -11960)] * 4
# real point for the Rayleigh-difference certificate (elements 3 and 8 free)
Y = {0: -1, 1: -1, 2: -1, 4: 2, 5: 2, 6: 2, 7: 2, 9: 2, 10: 2, 11: 2, 12: 2}


def det(p, q, r):
    return (p[0] * (q[1] * r[2] - q[2] * r[1]) - p[1] * (q[0] * r[2] - q[2] * r[0])
            + p[2] * (q[0] * r[1] - q[1] * r[0]))


def mul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


minors = {S: det(*(COLS[s] for s in S)) for S in combinations(range(13), 3)}
bases = [S for S, d in minors.items() if d != 0]

f = (0, 0)
for S in bases:
    t = (1, 0)
    for e in S:
        t = mul(t, W[e])
    f = (f[0] + t[0], f[1] + t[1])

a = b = c = d = 0  # B_M = a + b*x3 + c*x8 + d*x3*x8 at the real point
for S in bases:
    t = 1
    for e in S:
        if e not in (3, 8):
            t *= Y[e]
    if 3 in S and 8 in S:
        d += t
    elif 3 in S:
        b += t
    elif 8 in S:
        c += t
    else:
        a += t

print("minimum minor:", min(minors.values()))
print("number of bases:", len(bases))
print("zero minors:", [S for S, v in minors.items() if v == 0])
print("all Re w_k > 0:", all(w[0] > 0 for w in W))
print("B_M(w) =", f)
print("Rayleigh difference D_{3,8}(y) = b*c - a*d =", b * c - a * d)
assert min(minors.values()) >= 0 and len(bases) == 262
assert all(w[0] > 0 for w in W) and f == (0, 0) and b * c - a * d < 0
print("OK")
