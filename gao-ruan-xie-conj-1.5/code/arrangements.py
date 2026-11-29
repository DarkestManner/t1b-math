import itertools, sys, time
from subsp import build_subspaces, lattice_Y
from kl import lc_defects, is_unimodal
r=int(sys.argv[1]); q=int(sys.argv[2])
t=time.time(); P,S=build_subspaces(r,q); print("built",len(P),"points",len(S),"subspaces",round(time.time()-t,1),flush=True)
pid={p:i for i,p in enumerate(P)}
def span_mask(gens):
    # point mask of span of generator vectors
    vecs={tuple([0]*r)}
    for g in gens:
        new=set()
        for v in vecs:
            for c in range(q):
                new.add(tuple((a+c*b)%q for a,b in zip(v,g)))
        vecs=new
    m=0
    for v in vecs:
        if any(v):
            i=next(k for k in range(r) if v[k]); inv=pow(v[i],q-2,q)
            m|=1<<pid[tuple((inv*x)%q for x in v)]
    return m
e=[tuple(1 if j==i else 0 for j in range(r)) for i in range(r)]
def report(name,E):
    t=time.time(); y,N=lattice_Y(E,S,r)
    if len(y)!=r+1: print(name,"not spanning"); return
    m=min(y[i]*y[i]/(y[i-1]*y[i+1]) for i in range(1,r))
    print(name,"n=%d flats=%d"%(bin(E).count('1'),N),"Y=",y,"minLC=%.5f"%m,"FAIL" if (lc_defects(y) or not is_unimodal(y)) else "",round(time.time()-t,1),"s",flush=True)
# configurations in PG(5,q): unions of subspaces through a common core
if r==6:
    Y3=[e[0],e[1],e[2]]
    for c in range(2,4):
        E=0
        for i in range(c): E|=span_mask(Y3+[e[3+i]])
        report("%d solids through a common plane"%c,E)
    E=0
    for i in range(3,6): E|=span_mask([e[0],e[1],e[i]])
    report("3 planes through a common line",E)
    E=span_mask([e[0],e[1],e[2],e[3]])|span_mask([e[2],e[3],e[4],e[5]])
    report("two solids meeting in a line",E)
    E=span_mask([e[0],e[1],e[2]])|span_mask([e[3],e[4],e[5]])
    report("two skew planes",E)
    E=0
    for a,b,c_ in itertools.combinations(range(6),3): E|=span_mask([e[a],e[b],e[c_]])
    report("all coordinate planes",E)
    E=0
    for a,b,c_,d in itertools.combinations(range(6),4): E|=span_mask([e[a],e[b],e[c_],e[d]])
    report("all coordinate solids",E)
    E=0
    for a,b in itertools.combinations(range(6),2): E|=span_mask([e[a],e[b]])
    report("all coordinate lines",E)
    report("PG(5,q)",(1<<len(P))-1)
