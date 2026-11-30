"""CZL frame g generalised: N, Q, d; palindromic in f(x)=min(x,N-x) except split set E (each x in E own variable).
   Writes DIMACS (with at-most-one) to stdout."""
import sys
def gen(N, Q, d, E=(), mid=True):
    n = N - 1
    f = lambda x: min(x, N - x)
    E = set(E)
    keys = sorted({("e", x) if x in E else ("f", f(x)) for x in range(1, N)})
    idx = {k: i for i, k in enumerate(keys)}
    key = lambda x: ("e", x) if x in E else ("f", f(x))
    var = lambda x, k: 6 * idx[key(x)] + k
    cl = set()
    for kk in keys:
        cl.add(tuple(6 * idx[kk] + k for k in range(1, 7)))
        for a in range(1, 7):
            for b in range(a + 1, 7): cl.add((-(6 * idx[kk] + a), -(6 * idx[kk] + b)))
    for x in range(1, N):
        for y in range(x, N):
            z = (x + y) % N
            if z:
                for k in range(1, 7): cl.add(tuple(sorted({-var(x, k), -var(y, k), -var(z, k)})))
    for x in range(1, N):
        fx = f(x)
        for j in (1, 2, 3, 4):
            if fx < j: cl.add((-var(x, j),))
        if fx < d or Q - d < fx < Q: cl.add((-var(x, 5),))
        if fx in (d, N - 2 * Q): cl.add((var(x, 5),))
        if fx < Q: cl.add((-var(x, 6),))
        if fx == Q or (mid and fx > N - 2 * Q): cl.add((var(x, 6),))
    return 6 * len(keys), sorted(cl), keys, var
if __name__ == "__main__":
    N, Q, d = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    E = [int(x) for x in sys.argv[4].split(",")] if len(sys.argv) > 4 and sys.argv[4] != "-" else []
    mid = not (len(sys.argv) > 5 and sys.argv[5] == "nomid")
    nv, cl, keys, var = gen(N, Q, d, E, mid)
    out = sys.stdout
    out.write("p cnf %d %d\n" % (nv, len(cl)))
    for c in cl: out.write(" ".join(map(str, c)) + " 0\n")
