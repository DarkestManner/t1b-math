import random
from subsp import build_subspaces, lattice_Y
from kl import lattice_from_closure, closure_from_rank, inverse_Z_fast
from gf import rank_mod
from pgdel import make
random.seed(5)
P,_=build_subspaces(6,2)
def rep(vecs,q=2):
    n=len(vecs)
    rank=lambda S: rank_mod([vecs[i] for i in range(n) if S>>i&1] or [[0]*6], q)
    return lattice_from_closure(n, closure_from_rank(n,rank))
ok=0
for t in range(12):
    E=random.sample(P,random.randint(10,22)); L=rep(E)
    if L.rk[L.top]!=6: continue
    y,_=inverse_Z_fast(L)
    below=lambda G,k: [F for F in range(L.N) if L.rk[F]==k and G in L.upset[F]]
    T4=sum(len(below(X,2))-len(below(X,1)) for X in range(L.N) if L.rk[X]==4)
    T3=sum(len(below(Yf,2))-1 for Yf in range(L.N) if L.rk[Yf]==3)
    T2=sum(len(below(Ln,1))-1 for Ln in range(L.N) if L.rk[Ln]==2)
    assert y[3]-y[2]==T4-T3+T2,(y,T4,T3,T2); ok+=1
print("rank-6 flag formula verified on",ok,"random binary matroids")
Y,Q,mu=make(2)
print("rank-5 deletion increment at a point of PG(4,2):", (Y(5,0)[2]-Y(5,0)[1])-(Y(5,1)[2]-Y(5,1)[1]), "expected", 1-15)
