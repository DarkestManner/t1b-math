# Y of T_k( PG(a1-1,q1) (+) ... (+) PG(as-1,qs) (+) uniforms )
from kl import padd, pmul, shift, trim, lc_defects, is_unimodal
from families import fill_Q
from pg import qbin
from truncsum import Qu, mu_u
from math import comb
import itertools, sys
def part_flats(p):
    kind,a,x=p   # ('P',a,q) projective rank a ; ('U',a,m) uniform rank a on m
    out=[]
    if kind=='P':
        for j in range(a+1):
            out.append((j, qbin(a,j,x), (x**(j*(j-1)//2),), ('P',a-j,x)))
    else:
        for j in range(a): out.append((j, comb(x,j), (1,), ('U',a-j,x-j)))
        out.append((a,1,Qu(a,x),('U',0,0)))
    return out
def part_w(p):
    kind,a,x=p
    if kind=='P': return [qbin(a,j,x)*(-1)**j*x**(j*(j-1)//2) for j in range(a+1)]
    return [comb(x,j)*(-1)**j for j in range(a)]+[mu_u(a,x)]
def mu_trunc(parts,j):
    parts=[p for p in parts if p[1]>0]
    tot=sum(p[1] for p in parts)
    if j==0: return 1
    w=[1]
    for p in parts: w=pmul(w,part_w(p))
    if j>=tot: return w[tot]
    return -sum(w[:j])
def Y_trunc(parts,k):
    S=[0]*(k+1)
    for combo in itertools.product(*[part_flats(p) for p in parts]):
        rk=sum(c[0] for c in combo)
        if rk>=k: continue
        cnt=1; Q=[1]; rest=[]
        for (j,c,qq,r) in combo:
            cnt*=c; Q=pmul(Q,list(qq)); rest.append(r)
        S=padd(S, shift([cnt*abs(mu_trunc(rest,k-rk))*x for x in Q], k-rk))
    return trim(padd(S,fill_Q(S,k)))
if __name__=="__main__":
    from pg import P_pg,Q_pg,Y_pg
    Pq=P_pg(8,3); Qq=Q_pg(8,3,Pq)
    assert Y_trunc((('P',5,3),),5)==Y_pg(5,3,Qq)
    from kl import pmul as pm
    Pq2=P_pg(8,2); Qq2=Q_pg(8,2,Pq2)
    assert Y_trunc((('P',3,2),('P',4,2)),7)==pm(Y_pg(3,2,Qq2),Y_pg(4,2,Qq2))
    print("sanity ok")
    fails=0; tested=0; worst=(9,None)
    qs=[2,3,4,5,7]
    for s in (2,3):
        for parts in itertools.combinations_with_replacement([('P',a,q) for q in qs for a in range(2,6)],s):
            tot=sum(p[1] for p in parts)
            if tot>12: continue
            for k in range(4,tot):
                y=Y_trunc(parts,k); tested+=1
                if lc_defects(y) or not is_unimodal(y):
                    fails+=1
                    if fails<=10: print("FAIL",parts,k,y,lc_defects(y),flush=True)
                m=min(y[i]*y[i]/(y[i-1]*y[i+1]) for i in range(1,len(y)-1))
                if m<worst[0]: worst=(m,(parts,k))
    print("tested",tested,"fails",fails,"tightest",worst)
