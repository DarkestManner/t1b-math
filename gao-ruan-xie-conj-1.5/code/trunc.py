from kl import *
from pg import qbin
from families import fill_Q, check
from math import comb, factorial
from functools import lru_cache
import sys
# Generic "closed family" engine: a family is described by
#   cnt(m, j)  = number of rank-j flats in the rank-m member
#   mu(m)      = |mu| of the rank-m member (computed from Whitney numbers)
#   restriction of member m to a rank-j flat  = member j of family 'res' (may be same family)
#   contraction of member m by a rank-j flat = member m-j of family 'con'
# Truncation T_k of member m: proper flats are flats of rank<k; T|F = res member j; T/F = T_{k-j}(con member m-j).

class Fam:
    def __init__(self, name, cnt, wh, res, con):
        self.name=name; self.cnt=cnt; self.wh=wh  # wh(m,j) = sum over rank-j flats of |mu(bot,F)| * (-1)^j sign -> we store signed mu sums
        self.res=res; self.con=con
        self.Qc={}
    def Q(self, m):
        if m in self.Qc: return self.Qc[m]
        S=[0]*(m+1)
        if m==0: self.Qc[0]=[1]; return [1]
        for j in range(m):
            rf = self.res() 
            S=padd(S, shift([self.cnt(m,j)*abs(self.con().mu(m-j))*x for x in rf.Q(j)], m-j))
        q=fill_Q(S,m); self.Qc[m]=q; return q
    def mu(self, m):
        # mu of member m via Whitney numbers: signed sum_{j} wh(m,j) = 0 => mu_top = -sum_{j<m} wh(m,j)
        return -sum(self.wh(m,j) for j in range(m)) if m>0 else 1
    def mu_trunc(self, m, k):
        # |mu(T_k(member m))|
        if k==m: return abs(self.mu(m))
        return abs(sum(self.wh(m,j) for j in range(k)))
    def Y(self, m):
        return self.Ytrunc(m,m)
    def Ytrunc(self, m, k):
        rf=self.res(); cf=self.con()
        S=[0]*(k+1)
        for j in range(k):
            S=padd(S, shift([self.cnt(m,j)*cf.mu_trunc(m-j,k-j)*x for x in rf.Q(j)], k-j))
        q=fill_Q(S,k)
        return trim(padd(S,q))

def mk_pg(q):
    F=Fam("PG%d"%q, lambda m,j: qbin(m,j,q), lambda m,j: qbin(m,j,q)*(-1)**j*q**(j*(j-1)//2), None, None)
    F.res=lambda: F; F.con=lambda: F
    return F
def mk_bool():
    F=Fam("B", lambda m,j: comb(m,j), lambda m,j: comb(m,j)*(-1)**j, None, None)
    F.res=lambda: F; F.con=lambda: F
    return F
def mk_ag(q):
    P=mk_pg(q)
    # AG(m-1,q) rank m: rank-j flats (j>=1): q^{m-j} * [m-1, j-1]_q ; restriction AG(j-1); contraction by nonempty flat: PG(m-j-1)
    # contraction by empty flat = AG itself -> handle by treating j=0 term specially: con family must give mu of member m (AG) when j=0.
    class AG(Fam): pass
    A=AG("AG%d"%q, None, None, None, None)
    def cnt(m,j): return 1 if j==0 else q**(m-j)*qbin(m-1,j-1,q)
    # mu(bot,F) for F rank j flat of AG = mu(AG(j-1,q)); compute recursively
    muc={}
    def muAG(j):
        if j in muc: return muc[j]
        if j==0: muc[0]=1; return 1
        v=-sum(cnt(j,i)*muAG(i) for i in range(j)); muc[j]=v; return v
    A.cnt=cnt; A.wh=lambda m,j: cnt(m,j)*muAG(j)
    A.res=lambda: A
    # contraction: for j>=1 it's PG(m-j-1); for j=0 it's AG itself.  Override Y/Q computations:
    def Qm(m):
        if m in A.Qc: return A.Qc[m]
        if m==0: A.Qc[0]=[1]; return [1]
        S=[0]*(m+1)
        for j in range(m):
            cm = abs(muAG(m)) if j==0 else abs(P.mu(m-j))
            S=padd(S, shift([cnt(m,j)*cm*x for x in A.Q(j)], m-j))
        q_=fill_Q(S,m); A.Qc[m]=q_; return q_
    A.Q=Qm
    def Ytr(m,k):
        S=[0]*(k+1)
        for j in range(k):
            cm = A.mu_trunc(m,k) if j==0 else P.mu_trunc(m-j,k-j)
            S=padd(S, shift([cnt(m,j)*cm*x for x in A.Q(j)], k-j))
        return trim(padd(S,fill_Q(S,k)))
    A.Ytrunc=Ytr
    return A

if __name__=="__main__":
    B=mk_bool()
    # sanity: truncations of Boolean = uniform
    from test1 import Yuni
    for n in range(1,15):
        for k in range(1,n+1):
            assert B.Ytrunc(n,k)==Yuni(k,n),(k,n)
    print("bool truncations = uniform OK")
    fails=0
    for q in [2,3,4,5,7,8,9]:
        P=mk_pg(q); A=mk_ag(q)
        for m in range(2,11):
            for k in range(2,m+1):
                for fam in (P,A):
                    Y=fam.Ytrunc(m,k)
                    if not check("%s T%d(rank %d)"%(fam.name,k,m),Y): fails+=1
    print("PG/AG truncation fails:",fails)
