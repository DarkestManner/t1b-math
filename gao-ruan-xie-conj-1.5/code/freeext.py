# M = FE(r): PG(r-1,q) plus one free (generic) point e.
from kl import padd, shift, trim, lc_defects, is_unimodal
from families import fill_Q
from trunc import mk_pg
from pg import qbin
from functools import lru_cache
def make(q):
    P=mk_pg(q)
    u=lambda k: q**(k*(k-1)//2)
    muT=lambda s: P.mu_trunc(s,s-1) if s>=1 else 1     # |mu(T_{s-1}(PG(s-1)))|
    @lru_cache(None)
    def muFE(r):
        if r==1: return 1    # FE(1): PG(0) + free point = two parallel points -> U_{1,1}
        return u(r)+muT(r)
    @lru_cache(None)
    def S(r):
        out=[0]*(r+1)
        for k in range(0,r):          # flats F not containing e, rank k (k<=r-1)
            m = 1 if k==r-1 else muFE(r-k)
            out=padd(out, shift([qbin(r,k,q)*u(k)*m], r-k))
        for k in range(0,r-1):        # flats F+e, rank k+1 <= r-1 ; Q = Q_PG(k) * Q_{B1} = u(k)
            out=padd(out, shift([qbin(r,k,q)*u(k)*muT(r-k-1+1) if False else qbin(r,k,q)*u(k)*abs(P.mu_trunc(r-k, r-k-1))], r-k-1))
        return out
    def Y(r):
        s=S(r); return trim(padd(s, fill_Q(s,r)))
    return Y
if __name__=="__main__":
    from pg import P_pg,Q_pg,Y_pg
    for q in [2,3,4,5,7,8,9,16]:
        Y=make(q); PQ=Q_pg(16,q,P_pg(16,q))
        out=[]
        for r in range(4,15,2):
            y=Y(r); assert y==y[::-1],(q,r,y)
            m=r//2; yp=Y_pg(r,q,PQ)
            out.append((r, y[m]-y[m-1], yp[m]-yp[m-1], "LCfail" if lc_defects(y) else "ok"))
        print("q",q,"(r, delta(FE), delta(PG), status):",out)
