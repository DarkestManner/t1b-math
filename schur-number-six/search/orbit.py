"""Unit orbit (mod N = n+1) of the palindromic, cyclic records of length n: literal canonical words."""
import math, sys
def canon(w):
    m = {}; return "".join(str(m.setdefault(ch, len(m))) for ch in w)
n = int(sys.argv[1]); N = n + 1
src = []
for l in open("words.tsv"):
    rid, m, w = l.split()
    if int(m) != n: continue
    c = [None] + [int(ch) for ch in w]
    if all(c[x] == c[N - x] for x in range(1, N)): src.append(c)
units = [u for u in range(1, N // 2 + 1) if math.gcd(u, N) == 1]
out = set()
for c in src:
    for u in units:
        out.add(canon("".join(str(c[(u * x) % N]) for x in range(1, N))))
for w in out:
    cc = [None] + [int(ch) for ch in w]
    assert all(not (cc[x] == cc[y] == cc[x + y]) for x in range(1, n // 2 + 1) for y in range(x, n - x + 1))
open("orbit_%d.txt" % n, "w").write("\n".join(sorted(out)) + "\n")
print("palindromic sources", len(src), "units", len(units), "distinct valid literal words", len(out))
