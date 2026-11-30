/* lrat_check.c - minimal checker for textual LRAT proofs of unsatisfiability (RUP steps only).
 * Usage: ./lrat_check formula.cnf proof.lrat ; prints "s VERIFIED UNSAT" and exits 0 iff the proof
 * derives the empty clause and every step is a valid RUP step with the given hints.
 * Lines: "id l1 ... lk 0 h1 ... hm 0" adds clause id; "id d i1 ... ij 0" deletes clauses.
 * A step is accepted iff, starting from the negation of the new clause, each hint is unit (its one
 * unassigned literal is then set) or falsified; the last hint processed must be falsified.
 * Negative hints (RAT) are rejected. Clause ids of the formula are 1..m in file order. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef struct { int *lit; int len; } Cl;
static Cl *cls; static long cap = 0, maxid = 0;
static signed char *val; static int nv;
static void grow(long id) {
    if (id < cap) return;
    long nc = cap ? cap : 1024; while (nc <= id) nc *= 2;
    cls = realloc(cls, nc * sizeof(Cl)); memset(cls + cap, 0, (nc - cap) * sizeof(Cl)); cap = nc;
}
static int litval(int l) { int x = abs(l); if (x > nv) { fprintf(stderr, "var out of range\n"); exit(1); } signed char s = val[x]; return l > 0 ? s : -s; }
static void setlit(int l) { val[abs(l)] = l > 0 ? 1 : -1; }
static int *buf; static long bufcap;
static int readint(FILE *f, long *out) { return fscanf(f, "%ld", out) == 1; }
int main(int argc, char **argv) {
    if (argc != 3) { fprintf(stderr, "usage\n"); return 2; }
    FILE *f = fopen(argv[1], "r"); if (!f) return 2;
    char line[256]; long m = 0;
    int c;
    /* skip comments, read header */
    while ((c = fgetc(f)) == 'c') { while ((c = fgetc(f)) != '\n' && c != EOF); }
    ungetc(c, f);
    if (fscanf(f, " p cnf %d %ld", &nv, &m) != 2) { fprintf(stderr, "bad header\n"); return 2; }
    val = calloc(nv + 1, 1);
    bufcap = 1 << 20; buf = malloc(bufcap * sizeof(int));
    for (long i = 1; i <= m; i++) {
        long len = 0, x;
        for (;;) { if (!readint(f, &x)) { fprintf(stderr, "short cnf\n"); return 2; } if (x == 0) break; buf[len++] = (int)x; }
        grow(i); cls[i].lit = malloc((len ? len : 1) * sizeof(int)); memcpy(cls[i].lit, buf, len * sizeof(int)); cls[i].len = (int)len;
    }
    fclose(f); maxid = m;
    FILE *p = fopen(argv[2], "r"); if (!p) return 2;
    int *trail = malloc((nv + 1) * sizeof(int));
    long steps = 0; int empty = 0;
    long id;
    while (readint(p, &id)) {
        /* peek: deletion? */
        int ch; do ch = fgetc(p); while (ch == ' ');
        if (ch == 'd') {
            long x; while (readint(p, &x) && x != 0) { if (x <= 0 || x >= cap || !cls[x].lit) { fprintf(stderr, "bad delete %ld\n", x); return 1; } free(cls[x].lit); cls[x].lit = NULL; }
            continue;
        }
        ungetc(ch, p);
        if (id <= maxid) { fprintf(stderr, "non-increasing id %ld\n", id); return 1; }
        long len = 0, x;
        for (;;) { if (!readint(p, &x)) { fprintf(stderr, "truncated\n"); return 1; } if (x == 0) break; if (len >= bufcap) return 3; buf[len++] = (int)x; }
        /* assign negation of clause */
        int nt = 0, ok = 0;
        for (long i = 0; i < len; i++) {
            int lv = litval(buf[i]);
            if (lv == -1) continue;          /* duplicate literal: already false */
            if (lv == 1) { ok = 1; }         /* tautology (l and -l): trivially implied */
            else { setlit(-buf[i]); trail[nt++] = abs(buf[i]); }
        }
        for (;;) {
            if (!readint(p, &x)) { fprintf(stderr, "truncated hints\n"); return 1; }
            if (x == 0) break;
            if (ok) continue;
            if (x < 0) { fprintf(stderr, "RAT hint not supported (step %ld)\n", id); return 1; }
            if (x >= cap || !cls[x].lit) { fprintf(stderr, "hint %ld missing (step %ld)\n", x, id); return 1; }
            Cl *h = &cls[x]; int unass = 0, ul = 0, sat = 0;
            for (int j = 0; j < h->len; j++) { int lv = litval(h->lit[j]); if (lv == 1) { sat = 1; break; } if (lv == 0) { unass++; ul = h->lit[j]; } }
            if (sat || unass > 1) { fprintf(stderr, "hint %ld not unit (step %ld)\n", x, id); return 1; }
            if (unass == 0) { ok = 1; continue; }   /* conflict reached; remaining hints ignored */
            setlit(ul); trail[nt++] = abs(ul);
        }
        for (int i = 0; i < nt; i++) val[trail[i]] = 0;
        if (!ok) { fprintf(stderr, "step %ld: no conflict\n", id); return 1; }
        grow(id); cls[id].lit = malloc((len ? len : 1) * sizeof(int)); memcpy(cls[id].lit, buf, len * sizeof(int)); cls[id].len = (int)len;
        maxid = id; steps++;
        if (len == 0) { empty = 1; break; }
    }
    if (!empty) { fprintf(stderr, "no empty clause\n"); return 1; }
    printf("s VERIFIED UNSAT (%ld steps)\n", steps);
    return 0;
}
