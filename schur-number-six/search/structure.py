"""Structure of the published records (reads words.tsv from load_records.py).
For every word: sum-free on [1,n]; palindromic (c(x) = c(n+1-x)); sum-free mod n+1.
For the palindromic ones (which are then cyclic): the multiplier u (unit mod N = n+1) that puts the
sixth colour deepest, the resulting frame (first elements of colours 6, 5, 4), and the positions on
which all normalised half-words agree. Writes literal_all.txt (canonical words, n >= 536) and
norm_<n>.txt (normalised half-words) for the searches."""
import math, collections
def canon(w):
    m = {}; return "".join(str(m.setdefault(ch, len(m))) for ch in w)
recs = [(r, int(n), w) for r, n, w in (l.split() for l in open("words.tsv"))]
hist = collections.Counter(); norm = collections.defaultdict(dict); frames = collections.Counter()
for rid, n, w in recs:
    c = [None] + [int(ch) for ch in w]; N = n + 1
    assert all(not (c[x] == c[y] == c[x + y]) for x in range(1, n // 2 + 1) for y in range(x, n - x + 1)), rid
    pal = all(c[x] == c[N - x] for x in range(1, N))
    cyc = all(not ((x + y) % N and c[x] == c[y] == c[(x + y) % N]) for x in range(1, N) for y in range(x, N))
    hist[(n, pal, cyc)] += 1
    if pal and n >= 537:
        best = None
        for u in range(1, N // 2 + 1):
            if math.gcd(u, N) != 1: continue
            d = [c[(u * a) % N] for a in range(1, N // 2 + 1)]
            first = {}
            for i, col in enumerate(d): first.setdefault(col, i + 1)
            f = sorted(first.values()); key = (f[5], f[4], f[3])
            if best is None or key > best[0]: best = (key, canon("".join(map(str, d))))
        frames[(n, best[0])] += 1; norm[n][best[1]] = rid
print("n, palindromic, cyclic mod n+1 : count")
for k, v in sorted(hist.items()): print("  ", k, v)
print("deepest unit-normal frame (first element of colours 6, 5, 4) : count")
for k, v in sorted(frames.items()): print("  ", k, v)
for n, d in sorted(norm.items()):
    W = sorted(d); H = len(W[0])
    fixed = sum(all(w[i] == W[0][i] for w in W) for i in range(H))
    print("n=%d: %d distinct normalised half-words, %d of %d positions shared by all" % (n, len(W), fixed, H))
    open("norm_%d.txt" % n, "w").write("\n".join(W) + "\n")
lit = sorted({canon(w) for r, n, w in recs if n >= 536})
open("literal_all.txt", "w").write("\n".join(lit) + "\n")
print(len(lit), "distinct canonical words with n >= 536 -> literal_all.txt")
