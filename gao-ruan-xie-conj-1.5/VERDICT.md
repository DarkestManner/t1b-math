# Gao–Ruan–Xie, Conjecture 1.5

**Source.** A. L. L. Gao, X. Ruan, M. H. Y. Xie, *The inverse Z-polynomial of a matroid*, arXiv:2507.01332v1, Conjecture 1.5.

**Statement.** For every matroid M, the coefficients of the inverse Z-polynomial Y_M(t) form a log-concave sequence with no internal zeros.

## Verdict: partial (conjecture open)

**Proved.** The conjecture holds for every matroid of rank ≤ 4. Since all coefficients are positive, so does GRX Conjecture 1.4 (unimodality) in rank ≤ 4. The quantitative form, for a simple rank-4 matroid with n points:

    a₂ − a₁ = W₂ − W₁ ≥ 0,   (a₁ − a₀) − (a₂ − a₁) ≥ n − 3,   so   a₁² − a₀a₂ ≥ a₁(n − 3) > 0.

The proof is in `note/note.tex` (PDF in `note/note.pdf`).

**Not proved.** Rank ≥ 5. In rank 5, no linear inequality of the rank-4 type can imply log-concavity (note §7), and the deletion increment of the centre gap can be negative.

**No counterexample found.** The search covered:
- projective geometries (q ≤ 64, r ≤ 16) and their deletions;
- braid matroids up to K₃₀ and Dowling geometries;
- about 3·10⁵ truncated direct sums;
- all nested matroids on ≤ 12 elements;
- paving and elementary split matroids within packing bounds, and those from 233 known Steiner systems;
- random restrictions of PG(3,2), PG(3,3), PG(4,2) and PG(5,2);
- Badalov's rank-10 example, and the Golay matroid G₂₄.

## Checks run

1. **Lean 4 (v4.36.0, Mathlib v4.36.0), `lean/GRXConj15/Rank4.lean`.**
   - Theorems:
     - `psi'_nonneg`: f − h − 2ℓ + 4 ≥ 0 for every rank-4 matroid;
     - `card_le_lines`: ℓ ≥ n for simple rank-4 matroids, via Mathlib's de Bruijn–Erdős inequality;
     - `logConcave_rank4`: log-concavity from the two coefficient identities, which are taken as hypotheses.
   - Results:
     - `lake build` succeeds;
     - `#print axioms` shows only `propext`, `Classical.choice` and `Quot.sound`;
     - `leanchecker` and `leanchecker-paranoid` replays exit 0.
   - Caveats:
     - The replay uses the same kernel implementation as Lean, so this is **not** two independent kernels.
     - The Kazhdan–Lusztig–Stanley input (palindromicity of Y and deg Q < rk/2, which give the coefficient identities) is not formalised.
2. **Exact computation of the coefficient identities** (`code/checks.py`, `code/check6.py`, `code/psi_check.py`). These go through the definitional route P → Q̂ = P⁻¹ → Y, on random restrictions of PG(3,2), PG(3,3), PG(4,2), PG(5,2) and PG(2,3):
   - rank-4 flag formulas: 99 matroids;
   - alternating-sum identity in ranks 3–6: 159;
   - centre-gap formula: 105;
   - rank-6 flag formula: 12;
   - ψ ≥ n − 3 together with a₂ ≥ a₁: 1,502, equality only at B₄.
3. **G₂₄, two independent routes.**
   - Route A, the Schubert expansion (`code/schubert.py`). It reproduces Eberhardt's published P_{G₂₄} and Z_{G₂₄} exactly and agrees with brute force on 254 nested matroids. It gives Y_{G₂₄} = [384307, 4182528, 20507904, 59586560, 116705358, 164469228, 182101304, …] (palindromic) and Q_{G₂₄} = [384307, 3043775, 10118252, 17201976, 15651086, 3812963]. Both are log-concave.
   - Route B, a brute-force C program (`code/c/golay_mu.c`), confirms a₀,…,a₄.

## Novelty check (2026-11-29)
- Not covered by the prior literature on Y:
  - GRX (sparse paving);
  - Braden–Ferroni–Matherne–Nepal, arXiv:2510.01086 (open; corank 2 checked computationally);
  - arXiv:2601.17314 (equivariant; uniform and q-niform);
  - arXiv:2603.25254 (fan matroids, explicit Y);
  - the RealRooted open-problem tracker (issue #1405).
- Eberhardt (arXiv:2609.20903) gives P, Z and H for G₂₄, but not Q or Y.
- An anonymous evidencepress.org "candidate" release on equivariant unimodality could not be fetched. Search summaries describe it as equivariant only.
