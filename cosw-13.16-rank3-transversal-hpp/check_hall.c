/* Exact check 2 (C, 128-bit integers), independent of check_sdr.py.
 *
 * Non-bases are found with Hall's condition on membership bitmasks; the
 * basis generating polynomial is computed as e_3(w) minus the products over
 * non-bases, with e_3 obtained from the recurrence of elementary symmetric
 * polynomials. Both values are printed in full; the program exits 0 iff
 * B_M(w) = 0 and every Re w_k > 0.
 */
#include <stdio.h>
typedef __int128 i128;
typedef struct { i128 re, im; } G;
static G gm(G a, G b) { G r = { a.re * b.re - a.im * b.im, a.re * b.im + a.im * b.re }; return r; }
static G ga(G a, G b) { G r = { a.re + b.re, a.im + b.im }; return r; }
static G gs(G a, G b) { G r = { a.re - b.re, a.im - b.im }; return r; }
static void pr(i128 x) { char s[64]; int k = 0, neg = x < 0; unsigned __int128 u = neg ? -x : x;
  do { s[k++] = '0' + (int)(u % 10); u /= 10; } while (u); if (neg) putchar('-'); while (k) putchar(s[--k]); }

#define N 11
/* membership bitmask: bit p set iff element is in A_{p+1} */
static const int mem[N] = { 1, 2, 4, 3, 3, 5, 5, 6, 6, 7, 7 };
static const long long W[N][2] = { {205, 55350}, {205, 55350}, {205, 46125}, {1732, -14301},
  {205, -11070}, {205, -11070}, {205, -11070}, {205, -11070}, {205, -11070}, {205, 5535}, {205, 5535} };

static int hall_ok(int s0, int s1, int s2) {
  int e[3] = { s0, s1, s2 };
  for (int T = 1; T < 8; T++) {
    int uni = 0, sz = 0;
    for (int t = 0; t < 3; t++) if (T >> t & 1) { uni |= mem[e[t]]; sz++; }
    if (__builtin_popcount(uni) < sz) return 0;
  }
  return 1;
}

int main(void) {
  G w[N], e1 = {0, 0}, e2 = {0, 0}, e3 = {0, 0};
  int ok = 1;
  for (int k = 0; k < N; k++) { w[k].re = W[k][0]; w[k].im = W[k][1]; if (w[k].re <= 0) ok = 0; }
  for (int k = 0; k < N; k++) { e3 = ga(e3, gm(e2, w[k])); e2 = ga(e2, gm(e1, w[k])); e1 = ga(e1, w[k]); }
  G f = e3; int nb = 0, bases = 0;
  for (int x = 0; x < N; x++) for (int y = x + 1; y < N; y++) for (int z = y + 1; z < N; z++) {
    if (hall_ok(x, y, z)) { bases++; continue; }
    nb++; f = gs(f, gm(gm(w[x], w[y]), w[z]));
  }
  printf("bases %d, non-bases %d\ne3(w) = ", bases, nb); pr(e3.re); printf(" + "); pr(e3.im);
  printf("i\nB_M(w) = "); pr(f.re); printf(" + "); pr(f.im); printf("i\nall Re w_k > 0: %s\n", ok ? "yes" : "no");
  if (ok && f.re == 0 && f.im == 0 && bases == 153) { printf("OK\n"); return 0; }
  return 1;
}
