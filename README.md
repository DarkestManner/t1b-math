# Results

Counterexamples and proofs for published conjectures. Status levels: `computed` = passed two
independent exact computational checks; `formal` = also a Lean proof accepted by two
independent kernels; `rejected` = a check failed (kept, with the reason). Details and the
exact checks run are in each target's VERDICT.md.

| Target | Question | Answer | Status |
|---|---|---|---|
| [`positroids-strongly-rayleigh`](positroids-strongly-rayleigh/VERDICT.md) | Marcott 2016; Problem 32 of arXiv:2309.17091; Tewari 2024, Problem 35: are (rank-3) positroids strongly Rayleigh / HPP? | No: 13-element rank-3 positroid (smallest and unique in rank 3, by numerical scan) | `formal` |
| [`schur-number-six`](schur-number-six/VERDICT.md) | Is the sixth Schur number at least 539? (records: 536 Fredricksen–Sweet 2000; 537 arXiv:2610.31362; 538 McKenna, doi:10.5281/zenodo.23937655) | Open, no colouring of [1,539] found. No palindromic colouring can give 539 (3 ∣ 540, Lean); FS-type 539s excluded near all 144,480 known-family 538s and in the 537 frame (LRAT-certified); S(6) ≥ 538 re-proved in Lean | `computed` (obstruction, S(6) ≥ 538: `formal`) |
