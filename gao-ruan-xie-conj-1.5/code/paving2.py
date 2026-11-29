from math import comb, isqrt
from paving import Yu, D
def johnson(n,h,t):
    v=1
    for i in reversed(range(t)):
        v=(n-i)*v//(h-i)
    return v
def first_fail(k,n,h):
    A=Yu(k,n); Dk=D(k,h); J=johnson(n,h,k-1)
    # largest lam with all Y>=0
    lmax=J
    for a,b in zip(A,Dk):
        if b>0: lmax=min(lmax,a//b)
    best=None
    for i in range(1,k):
        # F(lam) = (A_i - lam D_i)^2 - (A_{i-1}-lam D_{i-1})(A_{i+1}-lam D_{i+1}) = c2 lam^2 + c1 lam + c0
        c2=Dk[i]**2-Dk[i-1]*Dk[i+1]; c1=-2*A[i]*Dk[i]+A[i-1]*Dk[i+1]+A[i+1]*Dk[i-1]; c0=A[i]**2-A[i-1]*A[i+1]
        F=lambda l: c2*l*l+c1*l+c0
        # scan candidate integer lam: check endpoints and near roots
        cands={1,lmax}
        disc=c1*c1-4*c2*c0
        if c2!=0 and disc>=0:
            r=isqrt(disc)
            for num in (-c1-r,-c1+r):
                l0=num//(2*c2)
                for d in range(-2,3): cands.add(l0+d)
        elif c2==0 and c1!=0:
            l0=-c0//c1
            for d in range(-2,3): cands.add(l0+d)
        for l in cands:
            if 1<=l<=lmax and F(l)<0:
                if best is None or l<best[0]: best=(l,i)
    return best,J,lmax
found=0
for k in range(4,13):
    for h in range(k,80):
        for n in range(h+2,400):
            b,J,lmax=first_fail(k,n,h)
            if b:
                found+=1
                if found<=20: print("k=%d h=%d n=%d: LC fails at index %d from lambda=%d; Johnson bound %d; lmax %d"%(k,h,n,b[1],b[0],J,lmax))
print("cases:",found)
