"""trie_cnf.py BASE.cnf PREFIXES L > combined.cnf
Appends to BASE.cnf (from encode.c or frame_enc.c, where colour c in 0..5 of x <= L is variable
6(x-1)+c+1) clauses saying "the colouring of [1, L] is one of the strings in PREFIXES".
Trie node variables t_u (root = true). For a node u at depth j with children A_u:
    -t_u  or  OR_{a in A_u} v(j+1, a)                (some listed continuation is taken)
    -t_u  or  -v(j+1, a)  or  t_child(u, a)          (follow the edge that is taken)
If a colouring with prefix p in PREFIXES exists, it satisfies the combined formula (set t_u true
exactly on the path of p), so UNSAT of the combined formula excludes every prefix in the file."""
import sys
base, pref, L = sys.argv[1], sys.argv[2], int(sys.argv[3])
P = sorted({l.strip()[:L] for l in open(pref) if len(l.strip()) >= L})
assert P and all(len(p) == L and set(p) <= set("012345") for p in P)
with open(base) as f:
    hdr = f.readline().split(); assert hdr[:2] == ["p", "cnf"]
    nv, m = int(hdr[2]), int(hdr[3]); body = f.read()
v = lambda x, c: 6 * (x - 1) + c + 1
children = [{}]           # node -> {colour: child}
for p in P:
    u = 0
    for ch in p:
        a = int(ch)
        if a not in children[u]: children[u][a] = len(children); children.append({})
        u = children[u][a]
depth = [0] * len(children)
for u in range(len(children)):
    for a, w in children[u].items(): depth[w] = depth[u] + 1
t = lambda u: nv + 1 + u
extra = [[t(0)]]
for u, ch in enumerate(children):
    if not ch: assert depth[u] == L; continue
    j = depth[u]
    extra.append([-t(u)] + [v(j + 1, a) for a in sorted(ch)])
    for a, w in ch.items(): extra.append([-t(u), -v(j + 1, a), t(w)])
out = sys.stdout
out.write("p cnf %d %d\n" % (nv + len(children), m + len(extra)))
out.write(body)
for c in extra: out.write(" ".join(map(str, c)) + " 0\n")
sys.stderr.write("prefixes %d trie nodes %d extra clauses %d\n" % (len(P), len(children), len(extra)))
