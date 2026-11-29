from kl import padd, shift, trim, lc_defects, is_unimodal
from families import fill_Q
from math import comb
from functools import lru_cache
# PC(k,s): parallel connection of k copies of U_{2,s+1} at a common point p. rank k+1, |mu| = s^k.
def make(s):
    @lru_cache(None)
    def Q(k):
        if k==0: return (1,)
        S=terms(k)
        return tuple(fill_Q(S,k+1))
    def terms(k):
        S=[0]*(k+2)
        for j in range(0,k+1):   # type A transversal flats, rank j
            S=padd(S, shift([comb(k,j)*s**j * s**(k-j)], k+1-j))
        for j in range(0,k):     # type B flats {p} u A_I, rank j+1 (j<k proper)
            S=padd(S, shift([comb(k,j)*x for x in Q(j)], k-j))
        return S
    def Y(k):
        return trim(padd(terms(k), list(Q(k))))
    return Y
if __name__=="__main__":
    for s in [1,2,3,4,5,10,100]:
        Y=make(s)
        out=[]
        for k in range(1,16):
            y=Y(k); assert y==y[::-1],(s,k,y)
            if lc_defects(y) or not is_unimodal(y): out.append((k,y,lc_defects(y),is_unimodal(y)))
        print("s=",s,"Y(PC(4,s))=",Y(4)," failures:",out[:3])
