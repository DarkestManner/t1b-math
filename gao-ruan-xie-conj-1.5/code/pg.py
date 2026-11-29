from kl import *
def qint(n,q): return sum(q**i for i in range(n))
def qbin(n,k,q):
    if k<0 or k>n: return 0
    num=1;den=1
    for i in range(k):
        num*=q**(n-i)-1; den*=q**(i+1)-1
    return num//den
def chi_pg(k,q):
    c=[1]
    for i in range(k): c=pmul(c,[-q**i,1])
    return c
def P_pg(R,q):
    P={0:[1]}
    for r in range(1,R+1):
        Rhs=[0]*(r+1)
        for k in range(1,r+1):
            Rhs=padd(Rhs,[qbin(r,k,q)*x for x in pmul(chi_pg(k,q),P[r-k])])
        p=[-Rhs[a] for a in range((r+1)//2)]
        assert all(Rhs[r-a]==p[a] for a in range(len(p)))
        P[r]=trim(p)
    return P
def Q_pg(R,q,P):
    # Qhat_r = -sum_{k<r} [r,k] Qhat_k P_{r-k}
    Qh={0:[1]}
    for r in range(1,R+1):
        s=[]
        for k in range(r):
            s=padd(s,[qbin(r,k,q)*x for x in pmul(Qh[k],P[r-k])])
        Qh[r]=[-x for x in s]
    return {r:trim([(-1)**r*x for x in Qh[r]]) for r in Qh}
def Y_pg(r,q,Q):
    Y=[0]*(r+1)
    for k in range(r+1):
        Y=padd(Y,shift([qbin(r,k,q)*q**((r-k)*(r-k-1)//2)*x for x in Q[k]],r-k))
    return trim(Y)
if __name__=="__main__":
    for q in [2,3,4,5,7,8,9,11,13,16]:
        P=P_pg(12,q); Q=Q_pg(12,q,P)
        for r in range(2,13):
            Y=Y_pg(r,q,Q)
            assert Y==Y[::-1]
            d=lc_defects(Y)
            if d or not is_unimodal(Y): print("q",q,"r",r,"Y",Y,"defects",d,"unimodal",is_unimodal(Y))
        print("q",q,"done; r=6:", [round(x/ Y_pg(6,q,Q)[0],4) for x in Y_pg(6,q,Q)])
