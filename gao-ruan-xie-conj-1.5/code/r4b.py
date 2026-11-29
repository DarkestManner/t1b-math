import random, sys, itertools
from gf import pg_points, rank_mod
from fractions import Fraction
q=int(sys.argv[1]); iters=int(sys.argv[2]); seed=int(sys.argv[3])
random.seed(seed)
pts=pg_points(4,q); N=len(pts)
idx={p:i for i,p in enumerate(pts)}
# ambient lines and planes as bitmasks
def span_pts(vecs):
    out=0
    for i,p in enumerate(pts):
        if rank_mod(list(vecs)+[p],q)==rank_mod(list(vecs),q): out|=1<<i
    return out
lines=set(); planes=[]
for a,b in itertools.combinations(range(N),2):
    lines.add(span_pts([pts[a],pts[b]]))
lines=list(lines)
# planes = dual points: hyperplane x.c=0
for c in pts:
    m=0
    for i,p in enumerate(pts):
        if sum(x*y for x,y in zip(p,c))%q==0: m|=1<<i
    planes.append(m)
lines_in_plane=[[li for li,L in enumerate(lines) if L&H==L] for H in planes]
pc=lambda x: bin(x).count('1')
def evaluate(S):
    n=pc(S)
    Ls=[L&S for L in lines if pc(L&S)>=2]
    # planes spanned: contain 3 non-collinear points of S: |H&S|>=3 and not all on one line
    Hs=[]
    for hi,H in enumerate(planes):
        hs=H&S
        if pc(hs)<3: continue
        lin=[lines[li]&S for li in lines_in_plane[hi] if pc(lines[li]&S)>=2]
        if len(lin)==1 and lin[0]==hs: continue  # collinear
        if not lin: continue
        Hs.append((hs,[l for l in lin]))
    # rank 4 check: S not contained in a plane
    if any(hs==S for hs,_ in Hs): return None
    ell=len(Ls); h=len(Hs)
    I=sum(len(lin) for _,lin in Hs); J=sum(pc(L) for L in Ls)
    K=sum(sum(pc(l) for l in lin) for _,lin in Hs); P=sum(pc(hs) for hs,_ in Hs)
    a0=K-I-P+h-J+ell+n-1; a1=K-P-J+n; a2=a1+ell-n
    return (a0,a1,a2,a1,a0), n, ell, h
def score(Y):
    a0,a1,a2,_,_=Y
    E=a2-a1; D=a1-a0
    if E<=0: return Fraction(10**9)
    return Fraction(D*a1, a0*E)
best=None
for it in range(iters):
    k=random.randint(5,N)
    S=0
    for i in random.sample(range(N),k): S|=1<<i
    r=evaluate(S)
    if r is None: continue
    cur=score(r[0]); curS=S
    for step in range(400):
        T=curS ^ (1<<random.randrange(N))
        rr=evaluate(T)
        if rr is None: continue
        sc=score(rr[0])
        if sc<=cur:
            cur,curS,r=sc,T,rr
    if best is None or cur<best[0]:
        best=(cur,curS,r); print("iter",it,"min D*a1/(a0*E)=",float(cur),r,flush=True)
