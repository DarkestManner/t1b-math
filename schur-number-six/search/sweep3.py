"""Level-by-level refutation of prefixes with incremental CaDiCaL (one solver per worker).
   Output: jsonl with {prefix, L, status}. A prefix refuted at length L kills all longer ones."""
import sys, time, json, multiprocessing as mp, argparse
from enc2 import build, decode, valid
from pysat.solvers import Solver
G = {}
def init(n, pal, E, cyc):
    cl, v = build(n, pal=pal, E=E, cyc=cyc)
    G["s"] = Solver(name="cadical195", bootstrap_with=cl); G["v"] = v; G["n"] = n
def job(args):
    pre, budget = args
    s, v = G["s"], G["v"]; t0 = time.time()
    s.conf_budget(budget)
    r = s.solve_limited(assumptions=[v(i + 1, int(ch)) for i, ch in enumerate(pre)])
    w = None
    if r:
        w = "".join(map(str, decode(s.get_model(), G["n"], 6, v)))
    return pre, r, time.time() - t0, w
if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("wordfile"); ap.add_argument("n", type=int); ap.add_argument("levels")
    ap.add_argument("--budget", type=int, default=200000); ap.add_argument("--pal", action="store_true")
    ap.add_argument("--E", default=""); ap.add_argument("--cyc", action="store_true")
    ap.add_argument("--log", required=True); ap.add_argument("--desc", action="store_true")
    a = ap.parse_args()
    E = [int(x) for x in a.E.split(",") if x]
    words = [l.strip() for l in open(a.wordfile) if l.strip()]
    levels = [int(x) for x in a.levels.split(",")]
    dead = set()   # refuted prefixes
    alive = set(words)
    pool = mp.Pool(int(__import__("os").environ.get("NPROC","4")), initializer=init, initargs=(a.n, a.pal, E, a.cyc))
    log = open(a.log, "a")
    for L in levels:
        todo = sorted({w[:L] for w in alive if len(w) >= L})
        t0 = time.time(); res = {True: 0, False: 0, None: 0}
        for pre, r, dt, w in pool.imap_unordered(job, [(p, a.budget) for p in todo], chunksize=4):
            res[r] += 1
            log.write(json.dumps({"n": a.n, "L": L, "prefix": pre, "status": r, "sec": round(dt, 2), "word": w}) + "\n")
            if r is False: dead.add(pre)
            if r: print("SAT!", a.n, L, "valid", valid([int(c) for c in w]), flush=True)
        log.flush()
        alive = {w for w in alive if w[:L] not in dead}
        print("n %d L %d tested %d %s alive_words %d (%.0fs)" % (a.n, L, len(todo), res, len(alive), time.time() - t0), flush=True)
        if a.desc:
            if res[None] or res[True]: print('level', L, 'not fully refuted; stop', flush=True); break
            alive = set(words); continue
        if not alive: break
