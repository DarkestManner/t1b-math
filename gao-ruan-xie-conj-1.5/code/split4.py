from truncsum import Y_trunc
from paving import Yu
from kl import pmul
from paving2 import johnson
from math import comb
import sys
def second_moment_ok(lam,h,n,s):
    tot=lam*h
    if tot>lam*n: return False
    a,b=divmod(tot,n)   # b points with degree a+1, n-b with degree a
    minsum=b*comb(a+1,2)+(n-b)*comb(a,2)
    return minsum<=comb(lam,2)*s
K=int(sys.argv[1]); NMAX=int(sys.argv[2])
res=[]
for n in range(K+2,NMAX+1):
    U=Yu(K,n)
    for r in range((K+1)//2, K):
        s=2*r-K; t=s+1
        for h in range(r+1, n-(K-r)+1):
            Lam=Y_trunc(((K-r,n-h),(h,h)),K)
            D=[a-b for a,b in zip(Lam,pmul(Yu(K-r,n-h),Yu(r,h)))]
            J=johnson(n,h,t)
            sc=n-2*h+s
            if sc<0: J=min(J,1)
            elif n-h>sc: J=min(J,johnson(n,n-h,sc+1))
            lam=1
            while lam<=J and second_moment_ok(lam,h,n,s):
                Y=[a-lam*b for a,b in zip(U,D)]
                if min(Y)<=0: break
                if any(Y[i]*Y[i]<Y[i-1]*Y[i+1] for i in range(1,K)):
                    res.append((n,r,h,lam,J,Y)); break
                lam+=1
print("k",K,"feasible-by-bounds hits:",len(res))
for x in res[:15]: print("  n=%d r=%d h=%d lambda=%d (Johnson %d) Y=%s"%x)
