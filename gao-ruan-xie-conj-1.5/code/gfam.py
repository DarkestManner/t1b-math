# G(r,c,a) = PG(r-1,q) minus (P(C) \ P(A)),  A < C,  dims a < c < r   (a=0: Bose-Burton B(r,c); c=a: PG)
from kl import padd, shift, trim, lc_defects, is_unimodal
from pg import qbin
from families import fill_Q
from functools import lru_cache
def make(q):
    def sub_cnt(n,k,d,e):   # d-dim subspaces of F^n meeting fixed k-dim subspace in dim e
        if e>k or d-e>n-k or e>d or e<0: return 0
        return qbin(k,e,q)*q**((d-e)*(k-e))*qbin(n-k,d-e,q)
    def flats(r,c,a):
        # yields (count, d, kind, params) ; kind 'A' : U<=A (restriction PG(d), contraction G(r-d,c-d,a-d))
        #                                  kind 'O' : U not<= C (restriction G(d,b,e), contraction PG(r-d))
        out=[]
        for d in range(0,a+1):
            out.append((qbin(a,d,q),d,'A',None))
        for d in range(1,r+1):
            for b in range(0,min(d-1,c)+1):       # dim U∩C = b < d  (U not inside C)
                for e in range(0,min(b,a)+1):
                    n=sub_cnt(c,a,b,e)*q**((d-b)*(c-b))*qbin(r-c,d-b,q)
                    if n: out.append((n,d,'O',(b,e)))
        return out
    @lru_cache(None)
    def mu(r,c,a):
        if r==0: return 1
        if c==a: return (-1)**r*q**(r*(r-1)//2)
        s=0
        for n,d,kind,p in flats(r,c,a):
            if d==r: continue
            s+=n*(mu_pg(d) if kind=='A' else mu(d,*p))
        return -s
    def mu_pg(d): return (-1)**d*q**(d*(d-1)//2)
    @lru_cache(None)
    def Q(r,c,a):
        if r==0: return (1,)
        if c==a: c=a=0
        return tuple(fill_Q(list(S(r,c,a)),r))
    @lru_cache(None)
    def S(r,c,a):
        if c==a: c=a=0
        out=[0]*(r+1)
        for n,d,kind,p in flats(r,c,a):
            if d==r: continue
            if kind=='A':
                qq=Q(d,0,0); m=abs(mu(r-d,c-d,a-d))
            else:
                qq=Q(d,*p); m=q**((r-d)*(r-d-1)//2)
            out=padd(out, shift([n*m*x for x in qq], r-d))
        return tuple(out)
    def Y(r,c,a):
        return trim(padd(list(S(r,c,a)), list(Q(r,c,a))))
    return Y
if __name__=="__main__":
    import sys
    from pgdel import make as mkN
    for q in [2,3]:
        Y=make(q); YN,_,_=mkN(q)
        for r in range(2,9):
            for c in range(0,r):
                assert Y(r,c,0)==YN(r,c), (q,r,c)
    print("G(r,c,0) == Bose-Burton family: OK")
    for q in [2,3,4,5]:
        Y=make(q); bad=0; worst=(9,None)
        R=int(sys.argv[1]) if len(sys.argv)>1 else 12
        for r in range(3,R+1):
            for c in range(1,r):
                for a in range(0,c):
                    y=Y(r,c,a); assert y==y[::-1],(r,c,a)
                    if lc_defects(y) or not is_unimodal(y):
                        bad+=1
                        if bad<=5: print("FAIL q=%d G(%d,%d,%d)"%(q,r,c,a),y,lc_defects(y))
                    m=min(y[i]*y[i]/(y[i-1]*y[i+1]) for i in range(1,len(y)-1))
                    if m<worst[0]: worst=(m,(r,c,a))
        print("q",q,"failures",bad,"tightest",worst,flush=True)
