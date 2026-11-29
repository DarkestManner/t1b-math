from math import comb
from fractions import Fraction
from kl import padd, pmul, lc_defects, is_unimodal
def Yu(k,n):
    Y=[0]*(k+1)
    for i in range(k//2+1): Y[i]+=comb(n,i)*comb(n-i-1,n-k)
    for i in range((k-1)//2+1): Y[k-i]+=comb(n,i)*comb(n-i-1,n-k)
    return Y
def D(k,h): return padd(Yu(k,h+1), pmul([1,1],Yu(k-1,h)), -1)
if __name__=='__main__':
  cnt=0
  for k in range(4,13):
      for h in range(k, 60):
          Dk=D(k,h)
          for n in range(h+1, 200):
              lam=Fraction(comb(n,k-1),comb(h,k-1))
              Y=[Fraction(a)-lam*b for a,b in zip(Yu(k,n),Dk)]
              if min(Y)<0: continue
              bad=[i for i in range(1,k) if Y[i]*Y[i]<Y[i-1]*Y[i+1]]
              if bad:
                  cnt+=1
                  if cnt<=15: print("k",k,"h",h,"n",n,"lambda",lam,"Y",[float(y) for y in Y],"bad",bad)
  print("total violating (k,h,n) with Steiner-count lambda:",cnt)
  