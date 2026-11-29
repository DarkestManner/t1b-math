import itertools, random
import schubert as S
from truncpg import Y_trunc as Ytp
from subsp import build_subspaces, lattice_Y
rows=[]
def add(name,y,n):
    a0,a1,a2=y[0],y[1],y[2]; rows.append((name,n,a0,a1,a2))
# nested rank 5, all chains on <= 14 elements
def comps(n):
    if n==0: yield (); return
    for f in range(2,n+1):
        for r in comps(n-f): yield (f,)+r
for n in range(5,15):
    for blocks in comps(n):
        for incs in itertools.product(*[range(1,b) for b in blocks]):
            if sum(incs)!=5: continue
            data=[(0,0)]; z=r=0
            for b,d in zip(blocks,incs): z+=b; r+=d; data.append((z,r))
            y=S.Y(data); add(("nested",blocks,incs),y,None)
# truncations of sums to rank 5
for parts in itertools.combinations_with_replacement([('P',a,q) for q in (2,3,4,5,7) for a in range(1,5)]+[('U',a,m) for m in range(1,9) for a in range(1,min(m,4)+1)],2):
    if sum(p[1] for p in parts)>=5: add(("T5",parts),Ytp(parts,5),None)
for parts in itertools.combinations_with_replacement([('P',a,q) for q in (2,3) for a in range(1,4)]+[('U',a,m) for m in range(1,6) for a in range(1,min(m,3)+1)],3):
    if sum(p[1] for p in parts)>=5: add(("T5",parts),Ytp(parts,5),None)
# random subsets of PG(4,2)
P,Ss=build_subspaces(5,2); random.seed(3)
for it in range(400):
    k=random.randint(5,31); E=0
    for i in random.sample(range(31),k): E|=1<<i
    y,_=lattice_Y(E,Ss,5)
    if len(y)==6: add(("PG42sub",k),y,k)
import pickle; pickle.dump(rows,open('rank5rows.pkl','wb'))
print("collected",len(rows))
