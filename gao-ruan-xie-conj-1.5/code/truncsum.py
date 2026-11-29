# Y of truncations T_k(U_{a1,m1} (+) ... (+) U_{as,ms})
from kl import padd, pmul, shift, trim, lc_defects, is_unimodal
from families import fill_Q
from math import comb
from functools import lru_cache
import itertools, sys
@lru_cache(None)
def Qu(a,m):
    # inverse KL of U_{a,m} (Gao-Xie Thm 3.3), Boolean if a==m
    if a==0 or a==m: return (1,)
    from fractions import Fraction
    out=[]
    for i in range((a-1)//2+1):
        v=Fraction(comb(m,a)*(m-a)*(a-2*i)*comb(a,i),(m-a+i)*(m-i))
        assert v.denominator==1; out.append(int(v))
    return tuple(out)
def mu_u(a,m):
    return (-1)**a*comb(m-1,a-1) if a>0 else 1
def wpoly(parts):
    # Whitney numbers of first kind (signed) of direct sum, as poly in x (x^rank)
    w=[1]
    for a,m in parts:
        wu=[comb(m,j)*(-1)**j for j in range(a)]+[mu_u(a,m)]
        w=pmul(w,wu)
    return w
def mu_trunc(parts,j):
    tot=sum(a for a,m in parts)
    if j==0: return 1
    w=wpoly(parts)
    if j>=tot: return w[tot] if tot<len(w) else 0
    return -sum(w[:j])
def Y_trunc(parts,k):
    # parts: tuple of (a,m); k <= total rank
    S=[0]*(k+1)
    # flats of the direct sum: per part choose size f in [0,a-1] (count C(m,f), Boolean) or full (a)
    choices=[]
    for a,m in parts:
        ch=[(f,comb(m,f),(1,),(a-f,m-f)) for f in range(a)]+[(a,1,Qu(a,m),(0,0))]
        choices.append(ch)
    for combo in itertools.product(*choices):
        rk=sum(c[0] for c in combo)
        if rk>=k: continue
        cnt=1; Q=[1]; rest=[]
        for (f,c,q,r) in combo:
            cnt*=c; Q=pmul(Q,list(q))
            if r[0]>0: rest.append(r)
        mu=abs(mu_trunc(tuple(rest),k-rk))
        S=padd(S, shift([cnt*mu*x for x in Q], k-rk))
    q=fill_Q(S,k)
    return trim(padd(S,q))
if __name__=="__main__":
    from paving import Yu
    # sanity: T_k(B_n) = U_{k,n};  T_k(U_{a,m}) = U_{k,m}
    assert Y_trunc(((5,5),),3)==Yu(3,5) and Y_trunc(((4,7),),3)==Yu(3,7)
    # sanity: no truncation of direct sum = product
    from kl import pmul as pm
    assert Y_trunc(((2,4),(3,5)),5)==pm(Yu(2,4),Yu(3,5))
    print("sanity ok")
    found=0; tested=0
    M=int(sys.argv[1]) if len(sys.argv)>1 else 12
    for m1 in range(1,M+1):
      for a1 in range(1,m1+1):
        for m2 in range(1,M+1):
          for a2 in range(1,m2+1):
            if (a2,m2)<(a1,m1): continue
            tot=a1+a2
            for k in range(2,tot):
                y=Y_trunc(((a1,m1),(a2,m2)),k); tested+=1
                assert y==y[::-1]
                if lc_defects(y) or not is_unimodal(y):
                    found+=1
                    if found<=10: print("FAIL T_%d(U_{%d,%d}+U_{%d,%d})"%(k,a1,m1,a2,m2),y,lc_defects(y))
    print("tested",tested,"failures",found)
