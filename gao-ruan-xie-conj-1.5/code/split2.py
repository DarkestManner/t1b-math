from truncsum import Y_trunc
from paving import Yu
from kl import pmul
from paving2 import johnson
import sys
K=int(sys.argv[1]); NMAX=int(sys.argv[2])
hits=0
for k in [K]:
    for n in range(k+2,NMAX+1):
        U=Yu(k,n)
        for r in range((k+1)//2, k):          # need r >= k/2 so that two stressed sets may coexist
            t=2*r-k+1                          # every t-subset in at most one stressed set
            for h in range(r+1, n-(k-r)+1):
                Lam=Y_trunc(((k-r,n-h),(h,h)),k)
                Prod=pmul(Yu(k-r,n-h),Yu(r,h))
                D=[a-b for a,b in zip(Lam,Prod)]
                J=johnson(n,h,t) if t>0 else 1
                # feasible lambda: 1..J ; find first lambda where Y_M fails LC (coefficients positive)
                for lam in (list(range(1,min(J,4000)+1))):
                    Y=[a-lam*b for a,b in zip(U,D)]
                    if min(Y)<=0: break
                    bad=[i for i in range(1,k) if Y[i]*Y[i]<Y[i-1]*Y[i+1]]
                    if bad:
                        hits+=1
                        if hits<=20: print("k=%d n=%d r=%d h=%d: LC fails at lambda=%d (Johnson cap %d, t=%d) Y=%s bad=%s"%(k,n,r,h,lam,J,t,Y,bad),flush=True)
                        break
print("k",K,"hits",hits)
