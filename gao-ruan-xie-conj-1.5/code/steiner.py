from truncsum import Y_trunc
from paving import Yu
from kl import pmul
from math import comb
known=[]
# t=1 partitions: S(1,h,n) for h|n
for n in range(4,41):
    for h in range(2,n):
        if n%h==0: known.append((1,h,n))
# t=2
def pp(): 
    return [2,3,4,5,7,8,9,11,13,16]
for q in pp():
    known.append((2,q+1,q*q+q+1)); known.append((2,q,q*q))
    for d in range(3,6):
        v=(q**d-1)//(q-1)
        if v<=200: known.append((2,q+1,v))
        if q**(d-1)<=200: known.append((2,q,q**(d-1)))
for v in range(7,120):
    if v%6 in (1,3): known.append((2,3,v))
    if v%12 in (1,4): known.append((2,4,v))
    if v%20 in (1,5): known.append((2,5,v))
# t=3
for v in range(8,120):
    if v%6 in (2,4): known.append((3,4,v))
for q in pp():
    for d in range(2,5):
        if q**d+1<=200: known.append((3,q+1,q**d+1))
known+= [(3,6,22),(3,5,26),(3,5,17),(3,6,26),(3,5,65)]
# t=4,5
known+= [(4,5,11),(4,7,23),(4,5,23),(4,5,35),(4,5,47),(4,5,71),(4,5,83),(4,5,107),(4,5,131)]
known+= [(5,6,12),(5,8,24),(5,6,24),(5,7,28),(5,6,48),(5,6,72),(5,6,84),(5,6,108)]
known=sorted(set(known))
hits=[]
for (t,h,n) in known:
    lam_max=comb(n,t)//comb(h,t)
    for r in range(max(t,1),h):
        k=2*r-t+1
        if k>n or k<=r or k-r>n-h or k<3: continue
        if k>16: continue
        U=Yu(k,n)
        Lam=Y_trunc(((k-r,n-h),(h,h)),k)
        D=[a-b for a,b in zip(Lam,pmul(Yu(k-r,n-h),Yu(r,h)))]
        for lam in range(1,lam_max+1):
            Y=[a-lam*b for a,b in zip(U,D)]
            if min(Y)<=0: break
            bad=[i for i in range(1,k) if Y[i]*Y[i]<Y[i-1]*Y[i+1]]
            if bad:
                hits.append((t,h,n,r,k,lam,lam_max,Y,bad)); break
print("designs tested:",len(known)," hits:",len(hits))
for x in hits[:20]: print("S(%d,%d,%d) r=%d k=%d lambda=%d/%d Y=%s bad=%s"%x)
