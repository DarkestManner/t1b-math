# Small prime fields only (q prime) for simplicity; prime powers via GF tables if needed.
import itertools
def pg_points(dim, q):
    pts=[]
    for v in itertools.product(range(q), repeat=dim):
        if any(v):
            # normalize: first nonzero = 1
            i=next(k for k in range(dim) if v[k]); inv=pow(v[i],q-2,q)
            w=tuple((x*inv)%q for x in v)
            if w not in pts: pts.append(w)
    return pts
def rank_mod(vecs, q):
    M=[list(v) for v in vecs]; r=0; ncol=len(M[0]) if M else 0
    for c in range(ncol):
        piv=next((i for i in range(r,len(M)) if M[i][c]%q),None)
        if piv is None: continue
        M[r],M[piv]=M[piv],M[r]
        inv=pow(M[r][c],q-2,q)
        M[r]=[(x*inv)%q for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]%q:
                f=M[i][c]; M[i]=[(a-f*b)%q for a,b in zip(M[i],M[r])]
        r+=1
    return r
