/* frame_enc.c - DIMACS for frame-restricted cyclic 6-colourings of Z_N \ {0}.
 * Usage: ./frame_enc N Q d mid E1,E2,... [PREFIX]
 *   E: elements with their own variable ("-" for none); Q = 0 switches the frame off;
 *   PREFIX (optional): digits 0-5 or '.', colour (0-based) of 1, 2, ..., L as unit clauses ('.' = free).
 * Model: colour c(x) in 1..6 for x in 1..N-1, with c(x) = c(N-x) unless x is in E.
 *   - exactly one colour per element;
 *   - no x <= y in 1..N-1 with x+y != 0 (mod N) and c(x) = c(y) = c(x+y mod N);
 *   - frame (f(x) = min(x, N-x)): colour j in 1..4 not allowed if f(x) < j;
 *     colour 5 not allowed if f(x) < d or Q-d < f(x) < Q; colour 5 forced if f(x) = d or N-2Q;
 *     colour 6 not allowed if f(x) < Q; forced if f(x) = Q, or (mid = 1 and f(x) > N-2Q).
 * Slots: x not in E uses slot f(x); the i-th element of E (sorted) uses slot N/2 + 1 + i.
 * Variable v(s,c) = 6(s-1) + c. Clauses may repeat; solvers do not care. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int N, Q, d, mid, E[64], nE;
static int f(int x) { return x < N - x ? x : N - x; }
static int inE(int x) { for (int i = 0; i < nE; i++) if (E[i] == x) return i; return -1; }
static int slot(int x) { int i = inE(x); return i >= 0 ? N / 2 + 1 + i : f(x); }
static int v(int x, int c) { return 6 * (slot(x) - 1) + c; }
int main(int argc, char **argv) {
    if (argc != 6 && argc != 7) { fprintf(stderr, "usage: frame_enc N Q d mid E [PREFIX]\n"); return 2; }
    const char *pre = argc == 7 ? argv[6] : "";
    N = atoi(argv[1]); Q = atoi(argv[2]); d = atoi(argv[3]); mid = atoi(argv[4]);
    if (strcmp(argv[5], "-")) { char *s = strdup(argv[5]); for (char *t = strtok(s, ","); t; t = strtok(NULL, ",")) E[nE++] = atoi(t); }
    for (int i = 0; i < nE; i++) for (int j = i + 1; j < nE; j++) if (E[j] < E[i]) { int t = E[i]; E[i] = E[j]; E[j] = t; }
    for (int i = 0; i < nE; i++) if (inE(N - E[i]) < 0) { fprintf(stderr, "E must be closed under negation\n"); return 2; }
    /* count clauses by writing to a temp buffer file */
    FILE *tmp = tmpfile(); long m = 0;
    for (int x = 1; x < N; x++) {
        if (inE(x) < 0 && x != f(x)) continue;            /* one representative per slot */
        for (int c = 1; c <= 6; c++) { fprintf(tmp, "%d ", v(x, c)); } fprintf(tmp, "0\n"); m++;
        for (int a = 1; a <= 6; a++) for (int b = a + 1; b <= 6; b++) { fprintf(tmp, "-%d -%d 0\n", v(x, a), v(x, b)); m++; }
    }
    for (int x = 1; x < N; x++)
        for (int y = x; y < N; y++) {
            int z = (x + y) % N; if (z == 0) continue;
            for (int c = 1; c <= 6; c++) { fprintf(tmp, "-%d -%d -%d 0\n", v(x, c), v(y, c), v(z, c)); m++; }
        }
    for (int x = 1; x <= (int)strlen(pre); x++) {
        if (pre[x - 1] == '.') continue;
        if (pre[x - 1] < '0' || pre[x - 1] > '5' || x >= N) { fprintf(stderr, "bad prefix\n"); return 2; }
        fprintf(tmp, "%d 0\n", v(x, pre[x - 1] - '0' + 1)); m++;
    }
    for (int x = 1; Q > 0 && x < N; x++) {
        int fx = f(x);
        for (int j = 1; j <= 4; j++) if (fx < j) { fprintf(tmp, "-%d 0\n", v(x, j)); m++; }
        if (fx < d || (Q - d < fx && fx < Q)) { fprintf(tmp, "-%d 0\n", v(x, 5)); m++; }
        if (fx == d || fx == N - 2 * Q) { fprintf(tmp, "%d 0\n", v(x, 5)); m++; }
        if (fx < Q) { fprintf(tmp, "-%d 0\n", v(x, 6)); m++; }
        if (fx == Q || (mid && fx > N - 2 * Q)) { fprintf(tmp, "%d 0\n", v(x, 6)); m++; }
    }
    printf("p cnf %d %ld\n", 6 * (N / 2 + nE), m);
    rewind(tmp); char buf[1 << 16]; size_t r;
    while ((r = fread(buf, 1, sizeof buf, tmp)) > 0) fwrite(buf, 1, r, stdout);
    return 0;
}
