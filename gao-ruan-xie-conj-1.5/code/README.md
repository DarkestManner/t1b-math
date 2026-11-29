# Code

Exact integer computations (Python 3, plus one C program). The scripts are research scripts, and several print diagnostics when imported.

## Engines
- `kl.py`: generic lattice-of-flats engine. It computes P, Q (via Q̂ = P⁻¹) and Y by the definitions, plus a second route for Y via palindromicity.
- `schubert.py`: exact P, Z, Q, Y and μ for Schubert (nested) matroids, and the Golay G₂₄ values via Eberhardt's condensed Schubert expansion (arXiv:2609.20903, §6).
- `pg.py`, `pgdel.py`, `gfam.py`, `trunc.py`, `truncsum.py`, `truncpg.py`, `families.py`, `dowling.py`, `pc.py`, `freeext.py`: closed recursions for structured families (projective geometries and their deletions, truncations, braid, Dowling, parallel connections, free extensions).
- `subsp.py`, `gf.py`: restrictions of PG(r−1,q) for prime q.
- `c/golay_mu.c`: brute-force Möbius invariants of contractions of G₂₄ over all 2²⁴ subsets. This is the independent check of a₀,…,a₄.

## Verification scripts
- `test1.py`: uniform matroids against GRX Theorem 1.1 (n ≤ 8), and braid matroids.
- `test_ag.py`, `chk_pgdel.py`: family engines against brute force.
- `test_schubert.py`: nested engine against brute force (254 matroids). It also reproduces P and Z of G₂₄ from Eberhardt's paper.
- `checks.py`: the identities used in the note, by the definitional route (P → Q → Y):
  - the alternating-sum identity;
  - the rank-4 flag formulas;
  - the centre-gap formula;
  - the projective-geometry closed form and its ratio formula.
- `check6.py`: the rank-6 flag formula and the rank-5 deletion increment.
- `psi_check.py`: ψ ≥ n − 3 and a₂ ≥ a₁ on random rank-4 matroids.

## Searches
These look for counterexamples; none was found:
- `margins.py`, `ncmargin.py`, `firstorder.py`
- `r4search.py`, `r4b.py`, `r4DE.py`, `rank5data.py`
- `paving*.py`, `split*.py`, `steiner.py`
- `truncmulti.py`, `arrangements.py`, `badalov.py`, `nested.py`

Example:

```
python3 -c "import schubert as S; print(S.golay(S.Y))"
gcc -O2 -o golay_mu c/golay_mu.c && ./golay_mu
```
