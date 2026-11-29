from math import comb
from paving import Yu, D
found=0
for k in range(4,11):
    for n in range(k+2,80):
        A=Yu(k,n)
        for c in range(2,n-k+1):
            H=n-c
            if H<k: continue
            Dbig=D(k,H)
            Y0=[a-b for a,b in zip(A,Dbig)]
            for hs in range(k, min(k-2+c, n-1)+1):
                if hs>=H: continue
                cap=(comb(n,k-1)-comb(H,k-1))//comb(hs,k-1)
                Ds=D(k,hs)
                for lam in range(0,cap+1):
                    Y=[a-lam*b for a,b in zip(Y0,Ds)]
                    if min(Y)<=0: break
                    bad=[i for i in range(1,k) if Y[i]*Y[i]<Y[i-1]*Y[i+1]]
                    if bad:
                        found+=1
                        if found<=12: print("k=%d n=%d |H|=%d plus %d blocks of size %d (cap %d): Y=%s bad=%s"%(k,n,H,lam,hs,cap,Y,bad))
                        break
print("found",found)
