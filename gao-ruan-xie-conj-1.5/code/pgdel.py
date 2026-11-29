from kl import padd, shift, trim, lc_defects, is_unimodal
from pg import qbin
from families import fill_Q
from functools import lru_cache
import sys
# N(m,c) = PG(m-1,q) minus all points of a c-dim subspace T (0<=c<m).  c=0: PG; c=m-1: AG.
def make(q):
    def cnt(m,c,a,b):
        # number of a-dim U in F_q^m with dim(U cap T)=b, dim T=c
        if b>c or a-b>m-c or b>a: return 0
        return qbin(c,b,q)*q**((a-b)*(c-b))*qbin(m-c,a-b,q)
    @lru_cache(None)
    def mu(m,c):  # signed Mobius invariant of N(m,c)
        if m==0: return 1
        s=0
        for a in range(0,m):
            for b in range(0,min(a,c)+1):
                if a>0 and b==a: continue   # U subset of T, not a flat span (except U=0)
                if a==0: s+=1; continue
                s+=cnt(m,c,a,b)*mu(a,b)
        return -s
    @lru_cache(None)
    def Q(m,c):
        if m==0: return (1,)
        S=sum_terms(m,c,m)
        return tuple(fill_Q(S,m))
    def sum_terms(m,c,top):
        # sum over proper flat spans U (dim a<m) of Q_{N(a,b)} t^{m-a} |mu(M/F_U)|
        S=[0]*(m+1)
        for a in range(0,m):
            for b in range(0,min(a,c)+1):
                if a>0 and b==a: continue
                if a==0:
                    coef=abs(mu(m,c)); qq=(1,)
                else:
                    coef=cnt(m,c,a,b)*q**((m-a)*(m-a-1)//2); qq=Q(a,b)
                S=padd(S, shift([coef*x for x in qq], m-a))
        return S
    def Y(m,c):
        S=sum_terms(m,c,m)
        return trim(padd(S, list(Q(m,c))))
    return Y, Q, mu
if __name__=="__main__":
    for q in [2,3,4,5,7,8,9]:
        Y,Q,mu=make(q)
        for m in range(2,15):
            for c in range(0,m):
                y=Y(m,c)
                assert y==y[::-1],(q,m,c)
                d=lc_defects(y)
                if d or not is_unimodal(y):
                    print("FAIL q=%d m=%d c=%d"%(q,m,c), y, d, is_unimodal(y))
        print("q",q,"done",flush=True)
