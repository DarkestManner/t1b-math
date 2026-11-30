/* encode.c - DIMACS CNF for "a 6-colouring of [1,n] with no monochromatic x+y=z (x=y allowed)
 * whose restriction to [1,L] is the given prefix".
 * Usage: ./encode n PREFIX   (PREFIX: digits 0-5 or '.', colour of 1,2,...,L; '.' = free; "-" for none)
 * Variable v(x,c) = 6(x-1)+c+1 means "x has colour c". Clauses:
 *   (1) v(x,0) | ... | v(x,5)                      for 1 <= x <= n
 *   (2) -v(x,c) | -v(y,c) | -v(x+y,c)              for 1 <= x <= y, x+y <= n, all c (x=y: 2 literals)
 *   (3) v(x, prefix[x])                            for 1 <= x <= L
 * No at-most-one clauses: they are not needed for unsatisfiability claims (dropping clauses only
 * enlarges the set of models), and a model can be decoded by taking any true colour. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define K 6
static int v(int x, int c) { return K * (x - 1) + c + 1; }
int main(int argc, char **argv) {
    if (argc != 3) { fprintf(stderr, "usage: encode n PREFIX\n"); return 2; }
    int n = atoi(argv[1]);
    const char *p = strcmp(argv[2], "-") ? argv[2] : "";
    int L = (int)strlen(p);
    if (n < 1 || L > n) { fprintf(stderr, "bad n/L\n"); return 2; }
    long m = n;
    for (int i = 0; i < L; i++) { if (p[i] == '.') continue; if (p[i] < '0' || p[i] > '5') { fprintf(stderr, "bad prefix\n"); return 2; } m++; }
    for (int x = 1; 2 * x <= n; x++) m += (long)K * (n - 2 * x + 1);
    printf("p cnf %d %ld\n", K * n, m);
    for (int x = 1; x <= n; x++) { for (int c = 0; c < K; c++) printf("%d ", v(x, c)); printf("0\n"); }
    for (int x = 1; 2 * x <= n; x++)
        for (int y = x; x + y <= n; y++)
            for (int c = 0; c < K; c++) {
                if (x == y) printf("-%d -%d 0\n", v(x, c), v(2 * x, c));
                else printf("-%d -%d -%d 0\n", v(x, c), v(y, c), v(x + y, c));
            }
    for (int x = 1; x <= L; x++) if (p[x - 1] != '.') printf("%d 0\n", v(x, p[x - 1] - '0'));
    return 0;
}
