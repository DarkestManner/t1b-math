from truncsum import Y_trunc
from kl import lc_defects, is_unimodal
import itertools, sys
def cm(y): return min(y[i]*y[i]/(y[i-1]*y[i+1]) for i in range(1,len(y)-1))
fails=0; tested=0; worst=(9,None)
parts_pool=[(a,m) for m in range(1,9) for a in range(1,min(m,3)+1)]
for c in range(2,6):
    for combo in itertools.combinations_with_replacement(parts_pool,c):
        tot=sum(a for a,m in combo)
        if tot>11: continue
        for k in range(3,tot):
            y=Y_trunc(combo,k); tested+=1
            if lc_defects(y) or not is_unimodal(y):
                fails+=1
                if fails<=10: print("FAIL",combo,k,y,lc_defects(y),flush=True)
            mm=cm(y)
            if mm<worst[0]: worst=(mm,(combo,k,y))
print("tested",tested,"fails",fails,"tightest",worst)
