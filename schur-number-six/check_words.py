"""Check 1 (Python, pair loop). For each word file (letter i = colour of i, letters 1-6):
   sum-free on [1,n] with x = y allowed; palindromic defects {x : c(x) != c(n+1-x)};
   sum-free modulo n+1. Also checks the base-6 numeral used in SchurSix.lean."""
import sys, re, glob
def load(p):
    w = open(p).read().strip(); assert re.fullmatch("[1-6]+", w), p; return w
def check(w):
    n = len(w); c = " " + w
    bad = [(x, y) for x in range(1, n // 2 + 1) for y in range(x, n - x + 1) if c[x] == c[y] == c[x + y]]
    pal = [x for x in range(1, (n + 1) // 2 + 1) if c[x] != c[n + 1 - x]]
    N = n + 1
    modbad = [(x, y) for x in range(1, N) for y in range(x, N) if (x + y) % N and c[x] == c[y] == c[(x + y) % N]]
    return n, bad, pal, modbad
ok = True
for p in sorted(glob.glob("records/*.word")):
    w = load(p); n, bad, pal, modbad = check(w)
    sizes = [w.count(str(k)) for k in range(1, 7)]
    print("%-36s n=%d colours=%d sizes=%s monochromatic=%d palindromic_defects=%s cyclic_mod_%d=%s"
          % (p, n, len(set(w)), sizes, len(bad), pal if len(pal) <= 4 else "%d positions" % len(pal), n + 1, "yes" if not modbad else "no (%d)" % len(modbad)))
    ok &= not bad and len(set(w)) <= 6
# palindromic obstruction, checked by brute force on small cases is not needed: it is a 2-line proof.
# Lean numeral: W538 = sum_{x=1}^{538} (letter_x - 1) 6^x
w = load("records/mckenna-538.word")
W = sum((int(w[x - 1]) - 1) * 6 ** x for x in range(1, 539))
lean = open("SchurSix.lean").read()
m = re.search(r"def W538 : Nat :=\s*(\d+)", lean)
ok &= bool(m) and int(m.group(1)) == W
print("SchurSix.lean numeral W538 matches records/mckenna-538.word:", bool(m) and int(m.group(1)) == W)
print("OK" if ok else "FAIL")
sys.exit(0 if ok else 1)
