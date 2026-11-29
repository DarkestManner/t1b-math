from pg import P_pg, Q_pg, Y_pg
from pgdel import make
from families import braid
def minratio(y):
    best=None
    for i in range(1,len(y)-1):
        r=y[i]*y[i]/(y[i-1]*y[i+1])
        if best is None or r<best[0]: best=(r,i)
    return best
print("PG(r-1,q): min LC ratio (value, index)")
for q in [2,3,5,9,16,64]:
    P=P_pg(16,q); Q=Q_pg(16,q,P)
    print(q, [ (r, round(minratio(Y_pg(r,q,Q))[0]-1,6), minratio(Y_pg(r,q,Q))[1]) for r in (4,6,8,10,12,14,16)])
Yb,_=braid(30)
print("braid", [(n, round(minratio(Yb[n])[0]-1,4), minratio(Yb[n])[1]) for n in (5,8,12,16,20,25,30)])
