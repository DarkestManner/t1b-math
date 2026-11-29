# COSW Conjecture 13.16: rank-3 transversal matroids and the half-plane property

**Status: `formal`** (verdict: false)

## Target

Y.-B. Choe, J. G. Oxley, A. D. Sokal, D. G. Wagner, *Homogeneous multivariate polynomials with the
half-plane property*, Adv. in Appl. Math. 32 (2004) 88–187 (arXiv:math/0202034), Conjecture 13.16:

> All rank-3 transversal matroids have the half-plane property.

A matroid has the half-plane property (HPP) if its basis generating polynomial
`B_M(z) = Σ_B Π_{e∈B} z_e` does not vanish when every `z_e` lies in the open right half-plane
`Re z > 0`. For a homogeneous polynomial this is equivalent to non-vanishing on the open upper
half-plane.

Prior status: Sokal's survey (arXiv:math/0503607, 2005) says he had found a class of rank-3
transversal matroids lacking the HPP and planned to publish it; no such publication was found.
Tewari (arXiv:2402.06302, 2024) lists the conjecture as open. No published explicit counterexample
was found.

## Counterexample

`M = M[A1, A2, A3]` on `E = {0, …, 10}` with

    A1 = {0, 3, 4, 5, 6, 9, 10}
    A2 = {1, 3, 4, 7, 8, 9, 10}
    A3 = {2, 5, 6, 7, 8, 9, 10}

Rank 3, 153 bases. The 12 non-bases are the 3-subsets of the lines `{0,1,3,4}`, `{0,2,5,6}`,
`{1,2,7,8}`: a triangle with vertices `0, 1, 2`, two extra points on each side, and two free
points `9, 10`.

Exact zero of `B_M` with every coordinate in the open right half-plane (`w_k = Re + Im·i`):

| k | 0, 1 | 2 | 3 | 4–8 | 9, 10 |
|---|---|---|---|---|---|
| `w_k` | `205 + 55350i` | `205 + 46125i` | `1732 − 14301i` | `205 − 11070i` | `205 + 5535i` |

`B_M(w) = 0` exactly. Since `B_M` is homogeneous of degree 3, `z = i·w` is a zero with every
`Im z_k > 0`.

A second certificate (via Brändén, Adv. Math. 216 (2007), Thm 5.6: a multiaffine real polynomial is
stable iff all Rayleigh differences are non-negative on `ℝ^n`): at the real point
`y = (−9, −9, ·, ·, 2, 2, 2, 2, 2, −1, −1)` (coordinates 2 and 3 free), writing
`B_M = a + b z_2 + c z_3 + d z_2 z_3`, the Rayleigh difference is `bc − ad = −14 < 0`.

The zero was found by numerically minimising Rayleigh differences over presentations of the form
(element multiplicities per membership pattern) and then solving the bilinear equation in
`z_2, z_3` exactly over `ℚ(i)`. Minimality is not claimed.

## Checks run

1. `python3 check_sdr.py` — bases by trying all six SDR assignments; `B_M(w)` summed term by
   term in Python integers; also the Rayleigh difference. Output: 153 bases, `B_M(w) = (0, 0)`,
   all `Re w_k > 0`, `bc − ad = −14`, `OK`.
2. `gcc -O2 check_hall.c && ./a.out` — non-bases by Hall's condition on membership bitmasks;
   `B_M(w) = e_3(w) − Σ_{non-bases}` with `e_3` from the elementary-symmetric recurrence, in
   128-bit integers. Output: 153 bases, 12 non-bases, `B_M(w) = 0 + 0i`, `OK`.
3. Lean 4.35.0 (commit `eb6cafb7`), core only, `Counterexample.lean`
   (sha256 `bf939aaa…f645e936`): `lean -o Counterexample.olean Counterexample.lean`.
   `#print axioms COSW_Conjecture_13_16_false` → `[propext]`. All computations use
   `decide +kernel`; no `native_decide`.
4. Second kernel: `leanexport Counterexample -- COSW_Conjecture_13_16_false
   A11_zero_upper_half_plane A11_num_bases > export.ndjson` (lean4export 3.1.0,
   sha256 `c46c4922…5600e04b`), then `nanoda_bin` 0.4.19 (Rust, independent of the C++ kernel) with
   `permitted_axioms: ["propext"]`, `unpermitted_axiom_hard_error: true`, `nat_extension: true`:
   `Checked 777 declarations with no errors`. Also `con-leche --verified`: `accepted 648
   declarations`.

## Formal statement

`COSW_Conjecture_13_16_GaussInt` quantifies over all presentations `A : Fin 3 → Fin n → Bool` with a
transversal of size 3 (every rank-3 transversal matroid has such a presentation, and its bases are
exactly the transversal triples) and asserts `B_{M[A]}(w) ≠ 0` for every `w : Fin n → ℤ[i]` with
all `Re w_k > 0`. The conjecture implies this statement, since `ℤ[i] ⊆ ℂ` and `B_M` has integer
coefficients. The theorem `COSW_Conjecture_13_16_false : ¬ COSW_Conjecture_13_16_GaussInt` therefore
refutes Conjecture 13.16. `A11_zero_upper_half_plane` gives the upper half-plane form.
