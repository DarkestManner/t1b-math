from kl import lattice_from_closure, closure_from_rank, inverse_Z_fast, lc_defects, is_unimodal
import sys, itertools, time
def compositions(n, minpart=1):
    if n==0: yield (); return
    for f in range(minpart,n+1):
        for rest in compositions(n-f,minpart): yield (f,)+rest
def nested_iter(n):
    # chain block sizes b_1..b_s (sum n), rank increments d_i with 1<=d_i<b_i  (Z_i cyclic, no coloops/loops)
    for blocks in compositions(n):
        if any(b<2 for b in blocks): continue
        for incs in itertools.product(*[range(1,b) for b in blocks]):
            yield blocks, incs
def rank_fn(blocks,incs):
    z=[0]; rho=[0]
    for b,d in zip(blocks,incs): z.append(z[-1]+b); rho.append(rho[-1]+d)
    masks=[(1<<zi)-1 for zi in z]
    def rank(S):
        return min(rho[i]+bin(S&~masks[i]).count('1') for i in range(len(z)))
    return rank, rho[-1]
if __name__=='__main__':
    N=int(sys.argv[1])
    tested=0; fails=0; worst=(9,None); t0=time.time()
    for n in range(4,N+1):
        for blocks,incs in nested_iter(n):
            rank,r=rank_fn(blocks,incs)
            if r<4: continue
            L=lattice_from_closure(n, closure_from_rank(n,rank))
            y,_=inverse_Z_fast(L); tested+=1
            if lc_defects(y) or not is_unimodal(y):
                fails+=1; print("FAIL",blocks,incs,y,lc_defects(y),flush=True)
            m=min(y[i]*y[i]/(y[i-1]*y[i+1]) for i in range(1,len(y)-1))
            if m<worst[0]: worst=(m,(blocks,incs,y))
        print("n",n,"tested so far",tested,"fails",fails,"time",round(time.time()-t0),flush=True)
    print("tightest",worst)
    