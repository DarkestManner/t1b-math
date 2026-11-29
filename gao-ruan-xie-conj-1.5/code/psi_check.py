import random, itertools
from subsp import build_subspaces, lattice_Y
from kl import lattice_from_closure, closure_from_rank, kl_all, inverse_Z
random.seed(7)
worst=None; cnt=0
for q in (2,3):
    P,S=build_subspaces(4,q)
    for it in range(400):
        k=random.randint(4,len(P)); E=0
        for i in random.sample(range(len(P)),k): E|=1<<i
        y,N=lattice_Y(E,S,4)
        if len(y)!=5: continue
        n=bin(E).count('1'); psi=2*y[1]-y[0]-y[2]; cnt+=1
        assert psi>=n-3 and y[2]>=y[1], (q,bin(E),y)
        if worst is None or psi-(n-3)<worst[0]: worst=(psi-(n-3),q,n,y)
# graphic matroids on 5 vertices (rank 4), definitional route P -> Q -> Y
V=5; allE=list(itertools.combinations(range(V),2))
for m in range(4,11):
    for edges in itertools.combinations(allE,m):
        def rank(Sm,edges=edges):
            par=list(range(V))
            def f(x):
                while par[x]!=x: x=par[x]
                return x
            r=0
            for i,(a,b) in enumerate(edges):
                if Sm>>i&1:
                    x,yv=f(a),f(b)
                    if x!=yv: par[x]=yv; r+=1
            return r
        if rank((1<<m)-1)!=4: continue
        L=lattice_from_closure(m,closure_from_rank(m,rank)); y=inverse_Z(L,kl_all(L))
        n=sum(1 for i in range(L.N) if L.rk[i]==1)   # simple points = atoms
        psi=2*y[1]-y[0]-y[2]; cnt+=1
        assert psi>=n-3 and y[2]>=y[1], (edges,y)
print("checked",cnt,"rank-4 matroids; psi >= n-3 and a2 >= a1 always; tightest (psi-(n-3), q, n, Y):",worst)
