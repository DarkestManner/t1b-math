from kl import *
from gf import pg_points, rank_mod
from pgdel import make
from trunc import mk_pg, mk_ag
def rep_lattice(vecs,q):
    n=len(vecs)
    rank=lambda S: rank_mod([vecs[i] for i in range(n) if S>>i&1] or [[0]*len(vecs[0])], q)
    return lattice_from_closure(n, closure_from_rank(n, rank))
for q,m in [(2,3),(2,4),(3,3),(2,5)]:
    Y,Q,mu=make(q)
    pts=pg_points(m,q)
    for c in range(0,m):
        # T = span of first c standard basis vectors -> points with support in first c coords
        E=[p for p in pts if any(p[c:])] if c>0 else pts
        L=rep_lattice(E,q); yb=inverse_Z(L)
        print(q,m,c,"brute",yb,"family",Y(m,c),"OK" if yb==Y(m,c) else "MISMATCH")
