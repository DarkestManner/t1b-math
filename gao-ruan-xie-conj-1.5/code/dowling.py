from kl import padd, pmul, shift, trim, lc_defects, is_unimodal
from families import fill_Q, braid
from math import comb, factorial
from fractions import Fraction
import sys
NMAX=int(sys.argv[1]) if len(sys.argv)>1 else 12
_, QK = braid(NMAX+1)
def dowling(m, NMAX):
    # partitions of a k-set... B[(s,k)] = sum over partitions of [s] into k blocks of prod m^{b-1} Q_{K_b}
    B={(0,0):[1]}
    for s in range(1,NMAX+1):
        for k in range(1,s+1):
            acc=[]
            for b in range(1,s-k+2):
                if (s-b,k-1) in B:
                    acc=padd(acc,[comb(s-1,b-1)*m**(b-1)*x for x in pmul(QK[b],B[(s-b,k-1)])])
            B[(s,k)]=acc
    c=lambda k: 1 if k==0 else __import__('math').prod(1+i*m for i in range(k))
    Qd={0:[1]}; Y={}
    for n in range(1,NMAX+1):
        S=[0]*(n+1)
        for z in range(0,n):
            # zero set of size z (restriction Q_z(G)), rest n-z elements into k blocks
            s=n-z
            for k in range(1,s+1):
                term=pmul(Qd[z],B[(s,k)])
                S=padd(S, shift([comb(n,z)*c(k)*x for x in term], k))
        q=fill_Q(S,n); Qd[n]=q; Y[n]=trim(padd(S,q))
    return Y
# sanity: m=1 Dowling Q_n(trivial) = M(K_{n+1})
Yb,_=braid(NMAX+1)
Y1=dowling(1,NMAX)
assert all(Y1[n]==Yb[n+1] for n in range(1,NMAX+1)), "dowling m=1 != braid"
print("Dowling m=1 matches braid")
bad=0
for m in list(range(2,40))+[50,64,100,128,256]:
    Y=dowling(m,NMAX)
    for n in range(2,NMAX+1):
        y=Y[n]; assert y==y[::-1]
        if lc_defects(y) or not is_unimodal(y):
            print("FAIL m=%d n=%d"%(m,n),y,lc_defects(y)); bad+=1
print("Dowling failures:",bad)
