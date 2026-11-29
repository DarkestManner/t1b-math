from kl import *
from gf import *
from trunc import mk_ag, mk_pg
import itertools
def rep_lattice(vecs,q):
    n=len(vecs)
    rank=lambda S: rank_mod([vecs[i] for i in range(n) if S>>i&1] or [[0]*len(vecs[0])], q)
    return lattice_from_closure(n, closure_from_rank(n, rank))
for q,d in [(2,3),(2,4),(3,3)]:
    # AG(d-1,q): vectors with last coord 1
    vecs=[v+(1,) for v in itertools.product(range(q),repeat=d-1)]
    L=rep_lattice(vecs,q); Y=inverse_Z(L); Yf,_=inverse_Z_fast(L)
    print("AG",d-1,q,Y,Yf==Y, mk_ag(q).Y(d))
    P=pg_points(d,q); L=rep_lattice(P,q); Y=inverse_Z(L); print("PG",d-1,q,Y,mk_pg(q).Y(d))
