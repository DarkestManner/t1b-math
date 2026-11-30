"""Collect the published colourings into words.tsv ("id<TAB>n<TAB>colours 0..5").
Usage: python3 load_records.py CZL_REPO MCKENNA_REPO BEEDBYTE_REPO
  CZL_REPO      clone of github.com/jeffchen006/Schur-Number-6   (537 certificate, 131 partitions, evolved words)
  MCKENNA_REPO  clone of github.com/mysticflounder/schur-538     (two 538 words)
  BEEDBYTE_REPO clone of github.com/beedbyte/schur6              (transcription of Fredricksen-Sweet 536)"""
import json, gzip, sys
cz, mck, bb = sys.argv[1:4]
out = []
fs = json.load(open(bb + "/repro/fredricksen_sweet_536.json"))
c = [None] * 537
for col, lst in enumerate(fs["listed_sets"]):
    for x in lst:
        assert c[x] is None; c[x] = col
        if x <= 268 and x != 179:            # mirror rule x <-> 537 - x, except the split pair 179 / 358
            assert c[537 - x] is None; c[537 - x] = col
assert all(v is not None for v in c[1:])
out.append(("FS536", 536, "".join(map(str, c[1:]))))
toks = open(cz + "/certificate.col").read().split(); assert toks[:2] == ["537", "6"]
out.append(("CZL537", 537, "".join(toks[2:])))
for line in open(cz + "/solutions537.txt"):
    if line.startswith("#") or not line.strip(): continue
    i, wd = line.split(); out.append(("CZL" + i, 537, "".join(str(int(ch) - 1) for ch in wd)))
for name in ["schur6-538.word", "schur6-538-b.word"]:
    wd = open(mck + "/" + name).read().strip(); out.append(("MCK" + name[6:-5], 538, "".join(str(int(ch) - 1) for ch in wd)))
for line in gzip.open(cz + "/evolve538/evolved_words.txt.gz", "rt"):
    if line.startswith("#"): continue
    i, n, wd = line.split(); out.append((i, int(n), wd))
for rid, n, w in out: assert len(w) == n and set(w) <= set("012345")
with open("words.tsv", "w") as f:
    for r in out: f.write("%s\t%d\t%s\n" % r)
print(len(out), "records")
