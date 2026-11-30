/* Check 2 (C, bitsets; independent of check_words.py). For each word given on the command line
 * (file with letters 1-6, letter i = colour of i): for every colour class A (as a bitset) and every
 * x in A, A & (A << x) restricted to [1,n] must be empty (no x, y in A with x + y in A, x = y allowed).
 * Prints n, class sizes and OK/FAIL; exit code 0 iff every word passes. */
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#define MAXN 4096
#define W ((MAXN + 63) / 64)
typedef struct { uint64_t b[W]; } Set;
static int get(const Set *s, int i) { return (s->b[i >> 6] >> (i & 63)) & 1; }
static void put(Set *s, int i) { s->b[i >> 6] |= 1ULL << (i & 63); }
static void shl(const Set *s, int k, Set *o) {   /* o = s << k */
    memset(o, 0, sizeof *o);
    int q = k >> 6, r = k & 63;
    for (int i = W - 1; i >= q; i--) {
        uint64_t v = s->b[i - q] << r;
        if (r && i - q - 1 >= 0) v |= s->b[i - q - 1] >> (64 - r);
        o->b[i] = v;
    }
}
int main(int argc, char **argv) {
    int allok = 1;
    for (int a = 1; a < argc; a++) {
        FILE *f = fopen(argv[a], "r"); if (!f) { printf("%s: cannot open\n", argv[a]); return 2; }
        static char w[MAXN + 2]; int n = 0, ch;
        while ((ch = fgetc(f)) != EOF) { if (ch == '\n') continue; if (ch < '1' || ch > '6' || n >= MAXN - 1) { printf("%s: bad letter\n", argv[a]); return 2; } w[++n] = (char)ch; }
        fclose(f);
        Set cls[6]; memset(cls, 0, sizeof cls); int size[6] = {0};
        for (int i = 1; i <= n; i++) { put(&cls[w[i] - '1'], i); size[w[i] - '1']++; }
        long viol = 0;
        for (int c = 0; c < 6; c++)
            for (int x = 1; x <= n; x++) if (get(&cls[c], x)) {
                Set t; shl(&cls[c], x, &t);
                for (int i = 0; i < W; i++) { uint64_t m = t.b[i] & cls[c].b[i];
                    while (m) { int bit = i * 64 + __builtin_ctzll(m); if (bit <= n) viol++; m &= m - 1; } }
            }
        printf("%s: n=%d sizes=%d,%d,%d,%d,%d,%d monochromatic_pairs=%ld %s\n", argv[a], n,
               size[0], size[1], size[2], size[3], size[4], size[5], viol, viol ? "FAIL" : "OK");
        if (viol) allok = 0;
    }
    return allok ? 0 : 1;
}
