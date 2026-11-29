# Are positroids strongly Rayleigh? No: a 13-element rank-3 positroid, the smallest in rank 3

**Status: `formal`** (answer: negative)

## Target

- C. Marcott, *Positroids have the Rayleigh property* (arXiv:1611.03583, 2016): proves positroids
  are Rayleigh, states that it is unknown whether they are strongly Rayleigh, and presents the
  result as evidence that they might be.
- A. K. Tewari, *Positroids, Dressian and stable polynomials* (arXiv:2309.17091), Problem 32: "Are
  positroids strongly Rayleigh?" It reports that none of the 22 known non-HPP matroids on at most
  8 elements is a positroid.
- A. K. Tewari, *Transversal matroids and the half plane property* (arXiv:2402.06302),
  Problem 35: do all rank-three positroids satisfy the half-plane property? And do all positroids?

Positroid: the column matroid of a real matrix whose maximal minors are all `≥ 0`. For basis
generating polynomials `B_M(z) = Σ_B Π_{e∈B} z_e`, strongly Rayleigh = real stable = half-plane
property (HPP): `B_M` does not vanish when every `Re z_e > 0` (equivalently every `Im z_e > 0`).
No answer to these questions was found in the literature up to November 2026.

## Counterexample

`M` on `E = {0, …, 12}`, rank 3, whose only dependent triples are those inside the cyclic intervals
`{0,1,2,3}`, `{4,5,6,7,8}`, `{8,9,10,11,12}` (262 bases). It is the column matroid of the
totally nonnegative integer matrix with columns `(x, y, 1)`:

| k | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| x | 2 | 5 | 6 | 7 | 7 | 5 | 4 | 3 | 0 | 0 | 0 | 0 | 0 |
| y | 0 | 0 | 0 | 0 | 1 | 3 | 4 | 5 | 8 | 5 | 4 | 3 | 1 |

These are 13 points listed counterclockwise on the boundary of the triangle `(0,0), (8,0), (0,8)`:
four on the bottom side, four on the hypotenuse, the corner `(0,8)`, four on the left side.

Exact zero of `B_M` with every coordinate in the open right half-plane:

| k | 0, 1, 2 | 3 | 4–7, 9–12 | 8 |
|---|---|---|---|---|
| `w_k` | `299 + 5980i` | `1679 + 7758i` | `299 − 11960i` | `598 + 29302i` |

`B_M(w) = 0` exactly; `z = i·w` is a zero with every `Im z_k > 0`. So `M` is not HPP, hence not
strongly Rayleigh. Since `M` has rank 3 it is Rayleigh (Wagner), consistent with Marcott's theorem.

`M` is also the transversal matroid of `A1 = {4,…,12}`, `A2 = {0,1,2,3,9,…,12}`, `A3 = {0,…,7}`
(`E∖A_k` are the three lines), so it is an explicit counterexample to Choe–Oxley–Sokal–Wagner
Conjecture 13.16 as well (Sokal reported unpublished counterexamples in 2005). It is not a lattice
path matroid: for any presentation `(A1, A2, A3)` of a simple rank-3 transversal matroid the lines
are the sets `E∖A_k` with at least 3 elements; in an interval presentation every element of
`E∖A2` lies in `A1` only or `A3` only, so `E∖A2` is covered by its intersections with the other two
lines, which here have at most one point in total. This is consistent with Tewari's theorem that
lattice path matroids have the HPP.

Second certificate (via Brändén, Adv. Math. 216 (2007), Thm 5.6): at `y_0 = y_1 = y_2 = −1` and
`y_k = 2` for `k ∈ {4,…,7, 9,…,12}`, writing `B_M = a + b z_3 + c z_8 + d z_3 z_8`, the Rayleigh
difference is `bc − ad = −32 < 0`.

## Smallest in rank 3 (numerical, not formal)

`M` is the smallest rank-3 positroid without the HPP, and on 13 elements the only one up to rotation
and reflection of the cyclic order. This part is supported by an exhaustive numerical scan, not by
an exact or formal proof:

- Loops and parallel elements do not affect the HPP, so a smallest example is simple. A simple
  rank-3 positroid on `ℤ_n` is given by its lines: cyclic intervals of size `≥ 3`, any two sharing
  at most one point. This was checked exactly against all rank-3 positroids generated from Grassmann
  necklaces (bases by Oh's theorem) for `5 ≤ n ≤ 10`: the simple ones give exactly these
  configurations. The direction the scan needs, that every line is a cyclic interval, holds for all
  `n`: a line `L` that is not one has `a, c, e ∈ L` and `b, d ∉ L` with `a, b, c, d` in cyclic order,
  and the columns `a, b, c, d, e` of a totally nonnegative representation give a simple rank-3
  positroid on 5 elements with a non-interval line; the `n = 5` enumeration (16 positroids) has
  none. Up to rotation and reflection
  there are 8, 13, 24, 40, 71, 119, 216, 372 configurations for
  `n = 6, …, 13`.
- `scan_rank3.py N` minimises every Rayleigh difference `D_ij / |y|⁴` of every configuration:
  for each pair class, 200 L-BFGS-B starts in the subspace where points on the same lines share a
  value, plus 40 starts in full space. On the known example it finds `−0.0335` on every seed, while
  plain random starts find it in about 1 of 50 runs.
- Result: no negative value for any of the 491 configurations with `n ≤ 12` (for `n = 12`, a second
  pass with new seeds and 120 full-space starts per pair class agrees); for `n = 13`, exactly one
  configuration is negative, `M`, with minimum `−0.0335`.

Not covered: positroids of rank `≥ 4` on 9 to 12 elements, so `M` is not claimed to be the smallest
positroid overall. (arXiv:2309.17091 reports that none of the non-HPP matroids on 8 elements it
examined is a positroid.)

The certificate was obtained from the numerical minimiser by rounding to an integer point and
solving the bilinear equation in `z_3, z_8` exactly over `ℚ(i)`.

## Checks run

1. `python3 check_minors.py` — all 286 minors by cofactor expansion (minimum `0`), bases = nonzero
   minors, `B_M(w)` summed term by term in Python integers, Rayleigh difference. Output:
   262 bases, zero minors exactly the 24 interval triples, `B_M(w) = (0, 0)`, all `Re w_k > 0`,
   `bc − ad = −32`, `OK`.
2. `gcc -O2 check_lines.c && ./a.out` — minors by the affine orientation formula, checks every
   ordered minor `≥ 0` and zero exactly on the interval triples; `B_M(w) = e_3(w) − Σ_{non-bases}`
   with `e_3` from the elementary-symmetric recurrence, in 128-bit integers. Output: 262 bases,
   24 non-bases, `B_M(w) = 0 + 0i`, `OK`.
3. Lean 4.35.0 (commit `eb6cafb7`), core only, `Counterexample.lean`
   (sha256 `fd2df629…c0dbc34f`): `lean -o Counterexample.olean Counterexample.lean`.
   `#print axioms rank_three_positroids_not_HPP` → `[propext]`. All computations by
   `decide +kernel`; no `native_decide`.
4. Second kernel: `leanexport Counterexample -- rank_three_positroids_not_HPP
   P13_zero_upper_half_plane P13_num_bases triples_13_length > export.ndjson` (lean4export 3.1.0,
   sha256 `1760a11d…ebaee66fd83a`), then `nanoda_bin` 0.4.19 (Rust, independent of the C++ kernel)
   with `permitted_axioms: ["propext"]`, `unpermitted_axiom_hard_error: true`,
   `nat_extension: true`: `Checked 799 declarations with no errors`. Also `con-leche --verified`:
   `accepted 667 declarations`.

## Formal statement

`RankThreePositroidsHaveHPP` asserts, for every `3 × n` integer matrix `A` with all increasing-column
minors `≥ 0` and some nonzero minor, that `B_{M[A]}(w) ≠ 0` for every `w : Fin n → ℤ[i]` with all
`Re w_k > 0`. "Every rank-3 positroid has the HPP" implies it (integer matrices are real matrices,
`ℤ[i] ⊆ ℂ`). `rank_three_positroids_not_HPP : ¬ RankThreePositroidsHaveHPP` therefore answers
Tewari's Problem 35 and, a fortiori, Problem 32 and Marcott's question, in the negative.
`triples_13_length` confirms the triple list has all `C(13,3) = 286` entries;
`P13_zero_upper_half_plane` gives the upper half-plane form.
