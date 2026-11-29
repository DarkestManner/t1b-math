from truncsum import Y_trunc
from paving import Yu
from kl import pmul
pos=[]
for k in range(4,13,2):
    m=k//2
    for n in range(k+1,26):
        Uk=Yu(k,n); dU=Uk[m]-Uk[m-1]
        for h in range(2,n):
            for r in range(1,k):
                if not (r<=h and 0<=k-r<=n-h and r<h and k-r<n-h+0): continue
                if r>=h or k-r>n-h: continue
                Lam=Y_trunc(((k-r,n-h),(h,h)),k)
                Prod=pmul(Yu(k-r,n-h),Yu(r,h)) if k-r>0 else Yu(r,h)
                D=[a-b for a,b in zip(Lam,Prod)]
                dd=D[m]-D[m-1]
                if dd>0: pos.append((k,n,r,h,dd,dU, D))
print("cases with positive centre-gap loss:",len(pos))
for x in pos[:15]: print(x[:6], x[6])
