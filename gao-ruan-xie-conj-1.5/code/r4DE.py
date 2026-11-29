import itertools, random
from truncpg import Y_trunc as Ytp
from truncsum import Y_trunc as Yts
worst=(1e9,None); cnt=0
def chk(name,y):
    global worst,cnt
    a0,a1,a2=y[0],y[1],y[2]; D=a1-a0; E=a2-a1; cnt+=1
    if E>0 and D/E<worst[0]: worst=(D/E,name,y)
    if D<E: print("D<E:",name,y,flush=True)
qs=[2,3,4,5,7,8,9]
for s in (1,2,3,4):
    for parts in itertools.combinations_with_replacement([('P',a,q) for q in qs for a in range(1,5)]+[('U',a,m) for m in range(1,9) for a in range(1,min(m,4)+1)],s):
        tot=sum(p[1] for p in parts)
        if tot<4 or tot>9: continue
        chk(("T4",parts),Ytp(parts,4))
print("tested",cnt,"min D/E",worst)
