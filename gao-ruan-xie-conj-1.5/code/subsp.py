# Lattice of flats of a subset E of PG(r-1,q) (q prime) via subspaces; Y via palindromic route.
import itertools, random, sys, time
from kl import padd, shift, trim, lc_defects, is_unimodal
from families import fill_Q
def vecs(r,q): return list(itertools.product(range(q),repeat=r))
def build_subspaces(r,q):
    V=vecs(r,q); idx={v:i for i,v in enumerate(V)}
    zero=idx[tuple([0]*r)]
    def add(a,b): return idx[tuple((x+y)%q for x,y in zip(V[a],V[b]))]
    def smul(c,a): return idx[tuple((c*x)%q for x in V[a])]
    # points = normalized nonzero vectors
    def norm(v):
        i=next(k for k in range(r) if v[k]); inv=pow(v[i],q-2,q); return tuple((inv*x)%q for x in v)
    P=sorted({norm(v) for v in V if any(v)}); pid={p:i for i,p in enumerate(P)}
    vpt=[pid[norm(v)] if any(v) else -1 for v in V]
    subs={1<<zero:0}; level=[1<<zero]; allS=[(1<<zero,0)]
    for d in range(1,r+1):
        nxt=set()
        for S in level:
            members=[i for i in range(len(V)) if S>>i&1]
            for p in P:
                pi=idx[p]
                if S>>pi&1: continue
                T=S
                for m in members:
                    for c in range(1,q):
                        T|=1<<add(m,smul(c,pi))
                nxt.add(T)
        level=list(nxt)
        for T in level: allS.append((T,d))
    # point masks per subspace
    out=[]
    for T,d in allS:
        pm=0
        for i in range(len(V)):
            if T>>i&1 and vpt[i]>=0: pm|=1<<vpt[i]
        out.append((pm,d))
    return P,out
def lattice_Y(E_mask, subspaces, r):
    # flat spans: U with span(E cap U)=U; flat = E cap U.  Distinct flat spans <-> distinct flats.
    # rank of flat = dim U.  Determine flat spans: U is flat span iff E∩U not contained in any hyperplane of U,
    # equivalently: no proper subspace W<U with E∩U ⊆ W.  Compute via: span-dimension = min dim of subspace containing E∩U.
    by_mask={}
    for pm,d in subspaces:
        f=pm&E_mask
        if f not in by_mask or d<by_mask[f]: by_mask[f]=d
    # flats = keys; rank = minimal dim of subspace whose point set meets E exactly in f  (that's the span)
    flats=sorted(by_mask.items(), key=lambda x:x[1])
    # keep only f that are closed: f = E ∩ span(f): by construction f = E∩U for U = minimal subspace; ok.
    N=len(flats); masks=[f for f,_ in flats]; rk=[d for _,d in flats]
    top=max(range(N),key=lambda i:rk[i])
    # Mobius mu(F,G) for all F<=G, via down-sets
    down=[[j for j in range(N) if masks[j]&masks[i]==masks[j]] for i in range(N)]
    Q={}; Yr={}
    for G in range(N):
        dG=sorted(down[G], key=lambda j:-rk[j])
        mu={G:1}
        for F in dG:
            if F==G: continue
            s=0
            for K in dG:
                if K!=F and masks[K]&masks[F]==masks[F] and K in mu: s+=mu[K]
            mu[F]=-s
        R=rk[G]
        S=[0]*(R+1)
        for F in dG:
            if F==G: continue
            S=padd(S, shift([abs(mu[F])*x for x in Q[F]], R-rk[F]))
        Q[G]=fill_Q(S,R) if R>0 else [1]
        Yr[G]=trim(padd(S,Q[G]))
    return Yr[top], N
if __name__=="__main__":
    r=int(sys.argv[1]); q=int(sys.argv[2]); trials=int(sys.argv[3]); seed=int(sys.argv[4])
    random.seed(seed)
    t=time.time(); P,S=build_subspaces(r,q); print("points",len(P),"subspaces",len(S),"build",round(time.time()-t,1),flush=True)
    full=(1<<len(P))-1
    t=time.time(); y,N=lattice_Y(full,S,r); print("PG Y",y,"flats",N,"time",round(time.time()-t,1),flush=True)
    worst=None
    for it in range(trials):
        k=random.randint(r+1,len(P))
        E=0
        for i in random.sample(range(len(P)),k): E|=1<<i
        y,N=lattice_Y(E,S,r)
        if len(y)!=r+1: continue
        m=min(y[i]*y[i]/(y[i-1]*y[i+1]) for i in range(1,r))
        if lc_defects(y) or not is_unimodal(y): print("FAIL",bin(E),y,flush=True)
        if worst is None or m<worst[0]: worst=(m,k,y)
    print("worst margin",worst)
