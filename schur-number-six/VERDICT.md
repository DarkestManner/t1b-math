# Is the sixth Schur number at least 539? Open. No palindromic colouring can show it, and FS-type 539s are excluded near every known colouring

**Status: `computed`** (answer: open; no colouring of `[1, 539]` found). The obstruction theorem and
`S(6) ≥ 538` are `formal`.

## Target

`S(k)` is the largest `n` such that `{1, …, n}` splits into `k` sum-free sets (no `x + y = z` in a
set, `x = y` allowed). `S(5) = 160` (Heule 2017). For six colours, as of 30 November 2026:

- `S(6) ≥ 536`: Fredricksen and Sweet, Electron. J. Combin. 7 (2000) #R32.
- `S(6) ≥ 537`: Chen, Zhu, Long, arXiv:2610.31362 (October 2026).
- `S(6) ≥ 538`: A. McKenna, doi:10.5281/zenodo.23937655 (November 2026), with a Lean proof.
- A 24.5-hour program-evolution search by Chen–Zhu–Long aimed at 539 found 1,021 colourings of
  `[1, 538]` and none of `[1, 539]` (github.com/jeffchen006/Schur-Number-6, `evolve538/`).
- Upper bound: `S(6) ≤ R_6(3) − 2 ≤ 1836`.

The request was to find `S(6) > 538`. Determining `S(6)` exactly is far outside what can be computed
here (the proof of `S(5) = 160` took about 14 CPU-years). We searched for a colouring of `[1, 539]`
and did not find one.

## Answer

1. **Obstruction (formal).** If `3 ∣ n + 1`, no colouring with `c(x) = c(n + 1 − x)` for all `x` is
   sum-free on `[1, n]`, for any number of colours: with `m = (n+1)/3`, `c(m) = c(2m) = c(m + m)`.
   So no palindromic 6-colouring of `[1, 539]` exists, while 714 of the 1,023 known colourings of
   `[1, 538]` are palindromic. The fact is elementary. It is the Schur form of the standard remark
   that a circulant colouring of `K_N` with `3 ∣ N` contains the monochromatic triangle
   `{0, N/3, 2N/3}`, and Fredricksen and Sweet sidestepped it at `n = 536` by splitting the pair
   `{179, 358}`. We state it, prove it in Lean, and apply it to 539.
2. **Four colours as the model case (computed).** `S(4) = 44` and `3 ∣ 45`, the only smaller instance
   of the obstruction. All 273 colourings of `[1, 44]` (up to renaming) are non-palindromic; the 24
   with one broken mirror pair break `{15, 30}` and are exactly the ones sum-free modulo 45
   ("FS-type"). They are not near palindromic colourings of `[1, 43]` (1,500 of them): the longest
   common initial segment is 6 for 10 of the 24 and at most 14 for 23 of them.
3. **Exclusions for 539 (computed, LRAT-certified).** Call a 6-colouring of `[1, 539]` *FS-type* if
   `c(x) = c(540 − x)` for `x ∉ {180, 360}` and it is sum-free modulo 540. Then there is no:
   - **A.** 6-colouring of `[1, 539]`, without any symmetry assumption, that agrees up to renaming on
     `[1, 150]` with one of the 1,585 published colourings of length `≥ 536` (1,289 distinct
     prefixes);
   - **B.** FS-type colouring that agrees on `[1, 100]` with one of the 144,480 colourings of
     `[1, 538]` obtained from the 714 palindromic ones by multiplying by the units modulo 539
     (58,532 distinct prefixes);
   - **C.** FS-type colouring in frame g`(540; Q, 38)` of Chen–Zhu–Long (the frame of the first 537),
     for each `Q = 148, …, 154`;
   - **D.** FS-type colouring that agrees on `[1, 80]` with a unit-normal form of the 538 family
     (35 prefixes), or (**D′**) on `[1, 100]` with a unit-normal form of the 537 family (383).
4. **`S(6) ≥ 538` (formal)**, by an encoding independent of McKenna's.

Undecided when stopped: FS-type, orbit prefixes of length 80 (39,945; some survive 10^5 conflicts
each); FS-type, 537 normal forms at length 80 and 538 normal forms at length 60 (one combined formula
each, no answer after 38 minutes of CaDiCaL); no symmetry, published prefixes of length 100 (dozens
undecided at 3·10^5 conflicts each).

Not settled: FS-type colourings that leave the known colourings within their first 100 entries
(which the four-colour case suggests is where a 539 would be), and non-FS-type colourings far from
the records.

## Exclusions

| | Class | Condition | Instances | Solve (CaDiCaL 2.1.2) | LRAT steps checked |
|---|---|---|---:|---:|---:|
| A | all 6-colourings of `[1,539]` | prefix of length 150 of a published record | 1,289 | 591 s | 7,548,609 |
| B | FS-type | prefix of length 100 of a unit multiple of a palindromic 538 | 58,532 | 333 s | 12,303,240 |
| C | FS-type | frame g`(540;Q,38)`, `Q = 148 … 154` | 7 frames | 359–1022 s each | 5.2M–8.1M each |
| D | FS-type | prefix of length 80 of a unit-normal form of the 538 family | 35 | 42 s | 968,408 |
| D′ | FS-type | prefix of length 100 of a unit-normal form of the 537 family | 383 | 17 s | 700,366 |

Rows A, B and D are single formulas: the base CNF plus a prefix trie (`trie_cnf.py`) that is
satisfied by any colouring whose prefix is in the list. Exact figures for every certificate,
including the shorter-prefix runs, are in `results/cert.log`.

## Checks run

1. **Records.** `python3 check_words.py` (pair loop) and `gcc -O2 check_words.c && ./a.out
   records/*.word` (bitset shifts `A ∩ (A + x)`). Output: all four headline words valid
   (`fredricksen-sweet-536`, `chen-zhu-long-537`, `mckenna-538`, `mckenna-538-b`); class sizes as
   published; FS 536 palindromic except `{179, 358}` and cyclic mod 537; CZL 537 palindromic; the
   Lean numeral matches `records/mckenna-538.word`; `OK`. A word with one letter changed is rejected.
   `search/load_records.py` + `search/structure.py` re-check all 1,764 published words and give the
   family table and frames; `search/orbit.py 538` builds and re-checks the 144,480 orbit colourings.
2. **Four colours.** `search/enum44.py` (SAT enumeration with blocking clauses) and
   `gcc -O2 k4_enum.c && ./a.out` (plain backtracking) agree: 273 colourings of `[1,44]`, 24 FS-type,
   0 of `[1,45]`, 1,500 palindromic of `[1,43]`, 0 palindromic of `[1,44]`.
3. **Exclusions, check 1.** CNF from the Python encoders (`search/enc2.py`, `search/frameg.py`),
   solved one instance per prefix or frame with CaDiCaL 1.9.5 (PySAT) or 2.1.2: all UNSAT.
4. **Exclusions, check 2.** CNF from the C encoders (`encode.c`: no symmetry; `frame_enc.c`: FS-type,
   frame optional), prefix lists appended by `trie_cnf.py`, solved by CaDiCaL 2.1.2 with
   `--lrat --binary=false`; every proof verified by `lrat_check.c` (RUP steps with explicit hints
   only). `frame_enc.c` and `search/frameg.py` produce the same 152,009 clauses for frame
   g`(540;151,38)` up to variable naming. A proof with one hint removed is rejected.
5. **Controls.** The same pipelines at `N = 539` complete true 538 prefixes (all 90 normal-form
   prefixes of length 144, all 35 of length 80) and never report one unsatisfiable; frame
   g`(538;151,38)` yields a valid 537 in 23 s.
6. **Lean.** Lean 4.35.0 (commit `eb6cafb7`), core only, `SchurSix.lean`
   (sha256 `687ad58d…fcc356159757`): `lean SchurSix.lean` prints the axioms
   `[propext, Quot.sound]` for `schur_six_538` and `no_palindromic_539`; kernel computation by
   `decide +kernel`, no `native_decide`, no `sorry`. Second kernels: `leanexport SchurSix --
   schur_six_538 schur_six_538' no_palindromic_539 no_palindromic_of_three_dvd
   SchurLowerBound.mono` (lean4export 3.1.0), then `nanoda_bin` 0.4.19 with
   `permitted_axioms: ["propext", "Quot.sound"]`, `unpermitted_axiom_hard_error: true`: exit 0,
   `Checked 1577 declarations with no typechecker errors`; `con-leche --verified`:
   `accepted 1415 declarations`. With `Quot.sound` not permitted, nanoda rejects the export.

## Formal statements

```lean
def IsSchurColouring (k n : Nat) (c : Nat → Fin k) : Prop :=
  ∀ x y : Nat, 1 ≤ x → 1 ≤ y → x + y ≤ n → ¬ (c x = c y ∧ c y = c (x + y))
def IsPalindromic (k n : Nat) (c : Nat → Fin k) : Prop :=
  ∀ x : Nat, 1 ≤ x → x ≤ n → c x = c (n + 1 - x)

theorem no_palindromic_of_three_dvd (k n : Nat) (c : Nat → Fin k) (h3 : 3 ∣ n + 1)
    (hpal : IsPalindromic k n c) : ¬ IsSchurColouring k n c
theorem no_palindromic_539 (c : Nat → Fin 6) (hpal : IsPalindromic 6 539 c) :
    ¬ IsSchurColouring 6 539 c
theorem schur_six_538 : ∃ c : Nat → Fin 6, IsSchurColouring 6 538 c   -- via SchurLowerBound
```

## Errors found and discarded during the work

- A default argument banned the sixth colour, so true 538 prefixes came out "unsatisfiable" at
  `N = 539`. The control run caught it; all affected results were rerun.
- A first batch of "exclusions" assumed full palindromy modulo 540. They were vacuous: that class is
  empty by the obstruction. That is how the obstruction was found.
- An early draft claimed that every FS-type colouring of `[1,44]` shares 24 initial entries with a
  palindromic colouring of `[1,43]`; only one does. Corrected above.

## Files

- `paper/paper.md` (source), `paper/paper.tex` (pandoc), `paper/paper.pdf`: the paper.
- `SchurSix.lean`: Lean proofs. `records/`: the four headline colourings (letters 1–6; the
  Fredricksen–Sweet word from the beedbyte transcription, the others as published).
- `check_words.py`, `check_words.c`: record checkers. `k4_enum.c`: four-colour enumeration.
- `encode.c`, `frame_enc.c`, `trie_cnf.py`, `lrat_check.c`, `certify.sh`: certificate pipeline.
- `search/`: Python encoders, sweeps and analysis scripts. `data/`: the prefix lists of rows A and B.
- `results/cert.log`: every certificate run (exit codes, times, proof sizes, steps, CNF hashes).
