from math import comb
from paving import Yu, D
from paving2 import johnson
import itertools
found=0
for k in range(4,9):
    for n in range(k+3,60):
        A=Yu(k,n); cap=comb(n,k-1)
        Ds={h:D(k,h) for h in range(k,n)}
        for h1,h2 in itertools.combinations(range(k,n-1),2):
            J1=johnson(n,h1,k-1); J2=johnson(n,h2,k-1)
            if J1==0 or J2==0: continue
            c1=comb(h1,k-1); c2=comb(h2,k-1)
            # extreme points of the feasible box intersected with the counting constraint
            pts=set()
            for l1 in {0,J1,min(J1,cap//c1)}:
                l2=min(J2,(cap-l1*c1)//c2) if cap>=l1*c1 else -1
                if l2>=0: pts.add((l1,l2))
            for l2 in {0,J2,min(J2,cap//c2)}:
                l1=min(J1,(cap-l2*c2)//c1) if cap>=l2*c2 else -1
                if l1>=0: pts.add((l1,l2))
            # also sample a grid
            for a in range(0,11):
                for b in range(0,11):
                    l1=J1*a//10; l2=J2*b//10
                    if l1*c1+l2*c2<=cap: pts.add((l1,l2))
            for l1,l2 in pts:
                Y=[A[i]-l1*Ds[h1][i]-l2*Ds[h2][i] for i in range(k+1)]
                if min(Y)<=0: continue
                lam_tot=l1+l2
                if l1*h1+l2*h2-(lam_tot*(lam_tot-1)//2)*(k-2)>n: continue
                if any(Y[i]*Y[i]<Y[i-1]*Y[i+1] for i in range(1,k)):
                    found+=1
                    if found<=10: print("k",k,"n",n,"h",(h1,h2),"lam",(l1,l2),"Y",Y)
print("found",found)
