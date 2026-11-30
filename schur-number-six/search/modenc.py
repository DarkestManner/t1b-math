"""Symmetric sum-free k-partitions of Z_N^*: classes closed under x -> -x, no x+y=z (mod N) inside a class.
Variables v(a,c) for reps a in 1..N//2, colour c in 0..k-1."""
import sys, time
def rep(x, N):
    x %= N
    return min(x, N - x)
def triples(N):
    H = N // 2
    T = set()
    for a in range(1, H + 1):
        for b in range(a, H + 1):
            for z in (a + b, b - a):
                c = rep(z, N)
                if c: T.add(tuple(sorted(set((a, b, c)))))
    return sorted(T)
def cnf(N, k, extra=()):
    H = N // 2
    v = lambda a, c: (a - 1) * k + c + 1
    cl = []
    for a in range(1, H + 1): cl.append([v(a, c) for c in range(k)])
    for t in triples(N):
        for c in range(k): cl.append([-v(a, c) for a in t])
    cl.append([v(1, 0)])
    return H * k, cl, v
if __name__ == "__main__":
    from pysat.solvers import Solver
    N, k = int(sys.argv[1]), int(sys.argv[2])
    nv, cl, v = cnf(N, k)
    t0 = time.time()
    with Solver(name="cadical195", bootstrap_with=cl) as s:
        r = s.solve()
        print("N", N, "k", k, "SAT" if r else "UNSAT", "%.1fs" % (time.time() - t0), "clauses", len(cl))
