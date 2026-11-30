/* k4_enum.c - backtracking count of Schur 4-colourings (x = y allowed), up to colour renaming
 * (value precedence: the colours first appear in the order 0, 1, 2, 3).
 * Prints: number of colourings of [1,44]; how many have exactly one palindrome defect pair
 * (x with c(x) != c(45-x), x <= 22) and are sum-free mod 45; number of palindromic colourings
 * of [1,43]. Independent of the SAT-based enumeration in search/enum44.py. */
#include <stdio.h>
static int c[64], n, pal;
static long cnt, cnt_fs;
static int ok(int x, int k) {                 /* can x get colour k given c[1..x-1]? */
    for (int y = 1; 2 * y <= x; y++) if (c[y] == k && c[x - y] == k) return 0;
    return 1;
}
static void rec(int x, int used) {
    if (x > n) {
        cnt++;
        if (!pal) {
            int defects = 0, cyc = 1;
            for (int y = 1; y <= 22; y++) if (c[y] != c[45 - y]) defects++;
            for (int a = 1; a < 45 && cyc; a++) for (int b = a; b < 45; b++) {
                int z = (a + b) % 45; if (z && c[a] == c[b] && c[b] == c[z]) { cyc = 0; break; } }
            if (defects == 1 && cyc) cnt_fs++;
        }
        return;
    }
    if (pal && x > (n + 1) / 2) {             /* mirrored half: forced colour */
        int k = c[n + 1 - x];
        if (ok(x, k)) { c[x] = k; rec(x + 1, used); }
        return;
    }
    for (int k = 0; k < 4 && k <= used; k++)
        if (ok(x, k)) { c[x] = k; rec(x + 1, k == used ? used + 1 : used); }
}
int main(void) {
    n = 44; pal = 0; cnt = cnt_fs = 0; rec(1, 0);
    printf("4-colourings of [1,44]: %ld, of which FS-type (one defect pair, cyclic mod 45): %ld\n", cnt, cnt_fs);
    n = 45; pal = 0; cnt = 0; rec(1, 0); printf("4-colourings of [1,45]: %ld\n", cnt);
    n = 43; pal = 1; cnt = 0; rec(1, 0); printf("palindromic 4-colourings of [1,43]: %ld\n", cnt);
    n = 44; pal = 1; cnt = 0; rec(1, 0); printf("palindromic 4-colourings of [1,44]: %ld\n", cnt);
    return 0;
}
