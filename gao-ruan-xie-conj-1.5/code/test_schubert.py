import schubert as S
from kl import lattice_from_closure, closure_from_rank, inverse_Z, kl_all, Z_poly
from nested import nested_iter, rank_fn
import time
# 1) brute force comparison on small nested matroids (Y via definitional route P -> Q -> Y)
bad=0; n_t=0
for n in range(3,10):
    for blocks,incs in nested_iter(n):
        rank,r=rank_fn(blocks,incs)
        L=lattice_from_closure(n, closure_from_rank(n,rank))
        Pm=kl_all(L); yb=inverse_Z(L,Pm); zb=Z_poly(L,Pm); pb=Pm[L.bot][L.top]
        data=[(0,0)]; z=0; rr=0
        for b,d in zip(blocks,incs): z+=b; rr+=d; data.append((z,rr))
        ys=S.Y(data); zs=S.Z(data); ps=S.P(data)
        n_t+=1
        if ys!=yb or zs!=zb or ps!=pb:
            bad+=1; print("MISMATCH",blocks,incs,yb,ys,pb,ps)
print("nested brute-force comparisons:",n_t,"mismatches:",bad)
# 2) Golay P and Z vs arXiv:2609.20903
t=time.time()
Pg=S.golay(S.P); Zg=S.golay(S.Z)
print("P_G24 =",Pg)
print("Z_G24 =",Zg)
print("paper P match:", Pg==[1,3311,162656,2419692,6722716,2923921])
print("paper Z match:", Zg==[1,3335,205436,4285820,31050690,95326605,137174576,95326605,31050690,4285820,205436,3335,1])
print("time",round(time.time()-t,1))
