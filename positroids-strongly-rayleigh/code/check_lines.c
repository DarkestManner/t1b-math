/* Exact check 2 (C, 128-bit integers), independent of check_minors.py.
 *
 * Minors are computed with the affine orientation formula
 * (x2-x1)(y3-y1) - (y2-y1)(x3-x1); the program checks that every ordered minor is >= 0 and
 * that the zero minors are exactly the triples inside the cyclic intervals {0..3}, {4..8},
 * {8..12}. The basis generating polynomial is computed as e_3(w) minus the products over the
 * non-bases, with e_3 from the elementary-symmetric recurrence. Exit code 0 iff all checks pass.
 */
#include <stdio.h>
typedef __int128 i128;
typedef struct { i128 re, im; } G;
static G gm(G a, G b) { G r = { a.re * b.re - a.im * b.im, a.re * b.im + a.im * b.re }; return r; }
static G ga(G a, G b) { G r = { a.re + b.re, a.im + b.im }; return r; }
static G gs(G a, G b) { G r = { a.re - b.re, a.im - b.im }; return r; }
static void pr(i128 x) { char s[64]; int k = 0, neg = x < 0; unsigned __int128 u = neg ? -x : x;
  do { s[k++] = '0' + (int)(u % 10); u /= 10; } while (u); if (neg) putchar('-'); while (k) putchar(s[--k]); }

#define N 13
static const long long P[N][2] = { {2,0},{5,0},{6,0},{7,0},{7,1},{5,3},{4,4},{3,5},{0,8},{0,5},{0,4},{0,3},{0,1} };
static const long long W[N][2] = { {299,5980},{299,5980},{299,5980},{1679,7758},{299,-11960},{299,-11960},
  {299,-11960},{299,-11960},{598,29302},{299,-11960},{299,-11960},{299,-11960},{299,-11960} };
static int in_line(int a, int b, int c) {
  return (c <= 3) || (a >= 4 && c <= 8) || (a >= 8);
}
int main(void) {
  int ok = 1, bases = 0, nb = 0;
  G w[N], e1 = {0,0}, e2 = {0,0}, e3 = {0,0};
  for (int k = 0; k < N; k++) { w[k].re = W[k][0]; w[k].im = W[k][1]; if (w[k].re <= 0) ok = 0; }
  for (int k = 0; k < N; k++) { e3 = ga(e3, gm(e2, w[k])); e2 = ga(e2, gm(e1, w[k])); e1 = ga(e1, w[k]); }
  G f = e3;
  for (int a = 0; a < N; a++) for (int b = a + 1; b < N; b++) for (int c = b + 1; c < N; c++) {
    long long m = (P[b][0] - P[a][0]) * (P[c][1] - P[a][1]) - (P[b][1] - P[a][1]) * (P[c][0] - P[a][0]);
    if (m < 0) ok = 0;
    if ((m == 0) != in_line(a, b, c)) ok = 0;
    if (m != 0) { bases++; continue; }
    nb++; f = gs(f, gm(gm(w[a], w[b]), w[c]));
  }
  printf("bases %d, non-bases %d, minors nonnegative and zero pattern = intervals: %s\n", bases, nb, ok ? "yes" : "no");
  printf("B_M(w) = "); pr(f.re); printf(" + "); pr(f.im); printf("i\n");
  if (ok && bases == 262 && f.re == 0 && f.im == 0) { printf("OK\n"); return 0; }
  return 1;
}
