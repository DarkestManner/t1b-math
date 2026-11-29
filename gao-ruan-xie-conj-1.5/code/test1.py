from kl import *
from math import comb
def uniform(k,n):
    full=(1<<n)-1
    return lattice_from_closure(n, lambda S: S if bin(S).count('1')<k else full)
def Yuni(k,n):
    Y=[0]*(k+1)
    for i in range(k//2+1): Y[i]+=comb(n,i)*comb(n-i-1,n-k)
    for i in range((k-1)//2+1): Y[k-i]+=comb(n,i)*comb(n-i-1,n-k)
    return Y
ok=True
for n in range(1,9):
    for k in range(1,n+1):
        L=uniform(k,n)
        P=kl_all(L); Y=inverse_Z(L,P); Yf,_=inverse_Z_fast(L)
        if Y!=Yuni(k,n) or Yf!=Y: ok=False; print("MISMATCH",k,n,Y,Yuni(k,n),Yf)
print("uniform ok",ok)
# graphic K4,K5
import itertools
def graphic(nv, edges):
    m=len(edges)
    def rank(S):
        par=list(range(nv))
        def f(x):
            while par[x]!=x: par[x]=par[par[x]]; x=par[x]
            return x
        r=0
        for e in range(m):
            if S>>e&1:
                a,b=f(edges[e][0]),f(edges[e][1])
                if a!=b: par[a]=b; r+=1
        return r
    return lattice_from_closure(m, closure_from_rank(m,rank))
for nv in [3,4,5,6]:
    E=list(itertools.combinations(range(nv),2))
    L=graphic(nv,E); P=kl_all(L); Y=inverse_Z(L,P); Yf,_=inverse_Z_fast(L)
    print("K",nv,"flats",L.N,"Y",Y,"fast",Yf==Y,"P_top",P[L.bot][L.top],"Z",Z_poly(L,P), "LC",is_log_concave(Y))
