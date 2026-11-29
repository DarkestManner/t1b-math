import random, itertools
from subsp import build_subspaces
from kl import lattice_from_closure, closure_from_rank, kl_all, inverse_kl_lower, inverse_Z, Lattice
from gf import rank_mod
from pg import qbin
random.seed(11)
def rep(vecs,q):
    n=len(vecs)
    rank=lambda S: rank_mod([vecs[i] for i in range(n) if S>>i&1] or [[0]*len(vecs[0])], q)
    return lattice_from_closure(n, closure_from_rank(n,rank))
def sub_lattice(L, G):
    # lattice [bot, G] as its own Lattice object (restriction M|G)
    els=[F for F in range(L.N) if G in L.upset[F]]
    idx={F:i for i,F in enumerate(els)}
    ups=[{idx[H] for H in L.up[F] if H in idx} for F in els]
    return Lattice([L.rk[F] for F in els], ups)
cnt={'a':0,'b':0,'c':0}
for q,r,trials in [(2,4,60),(3,4,40),(2,5,25),(2,6,6),(3,3,30)]:
    P,_=build_subspaces(r,q)
    for t in range(trials):
        k=random.randint(r+1,len(P)); E=random.sample(P,k)
        L=rep(E,q)
        if L.rk[L.top]!=r: continue
        Pm=kl_all(L); Q=inverse_kl_lower(L,Pm); Y=inverse_Z(L,Pm,Q)
        ys={G: inverse_Z(sub_lattice(L,G)) for G in range(L.N)}
        # (b) alternating-sum identity for i <= r/2
        for i in range(0, r//2+1):
            s=sum((-1)**L.rk[G]*(ys[G][i] if i<len(ys[G]) else 0) for G in range(L.N))
            assert s==0,(q,r,i,s)
        cnt['b']+=1
        # (a) rank-4 flag formulas
        if r==4:
            n=sum(1 for F in range(L.N) if L.rk[F]==1); lines=[F for F in range(L.N) if L.rk[F]==2]; planes=[F for F in range(L.N) if L.rk[F]==3]
            f23=sum(1 for Ln in lines for H in planes if H in L.upset[Ln])
            assert Y[1]-Y[0]==f23-len(planes)-len(lines)+1 and Y[2]-Y[1]==len(lines)-n,(Y,)
            cnt['a']+=1
        # (c) centre gap via Q coefficients, even rank 2m
        if r%2==0:
            m=r//2; mu=L.mobius_to_top()
            qc=lambda F,j: (Q[F][j] if 0<=j<len(Q[F]) else 0)
            gap=sum((qc(F,L.rk[F]-m)-qc(F,L.rk[F]-m+1))*abs(mu[F]) for F in range(L.N) if L.rk[F]<=2*m-1)
            assert gap==Y[m]-Y[m-1],(gap,Y)
            cnt['c']+=1
print("checks passed:",cnt)
# (d) PG closed form and ratio formula
from pg import P_pg,Q_pg,Y_pg
for q in (2,3,4,5,7):
    QP=Q_pg(14,q,P_pg(14,q))
    for r in range(2,14):
        y=Y_pg(r,q,QP)
        assert y==[qbin(r,k,q)*q**(k*(k-1)//2+(r-k)*(r-k-1)//2) for k in range(r+1)]
        for i in range(1,r):
            from fractions import Fraction
            assert Fraction(y[i]**2,y[i-1]*y[i+1])==Fraction((q**(r-i+1)-1)*(q**(i+1)-1),(q**(i+1)-q)*(q**(r-i+1)-q))
print("PG closed form and LC-ratio formula verified for q<=7, r<=13")
