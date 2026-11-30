# Search and analysis scripts (Python 3, `pip install python-sat`)

Run from a scratch directory; scripts read and write files in the current directory.

| Script | Purpose | Used for |
|---|---|---|
| `load_records.py CZL MCK BEEDBYTE` | collect the 1,764 published colourings into `words.tsv` | Section 3 |
| `structure.py` | validity, palindromy, cyclicity, unit-normal frames; writes `literal_all.txt`, `norm_537.txt`, `norm_538.txt` | Section 3 |
| `orbit.py 538` | the 144,480 unit multiples of the palindromic 538s (`orbit_538.txt`), each re-checked | row B |
| `enc2.py` | CNF for colourings of `[1,n]`: optional palindromic ties except a set `E`, optional cyclic constraints | check 1 of rows A, B, D |
| `sweep3.py WORDS n L1,L2,… [--pal --cyc --E 180,360] --log F` | refute prefixes level by level with incremental CaDiCaL (PySAT) | check 1 of rows A, B, D |
| `frameg.py N Q d E` | CNF for frame g of Chen–Zhu–Long with split set `E` (DIMACS on stdout) | check 1 of row C |
| `modenc.py N k` | symmetric sum-free k-partitions of `Z_N \ {0}` (palindromic colourings of `[1,N-1]`) | calibration, Section 4 |
| `enum44.py` | all 4-colourings of `[1,44]`: palindrome defects and cyclicity | Proposition 3(1–3) |
| `prop3_4.py` | palindromic 43s vs FS-type 44s | Proposition 3(4) |
| `twist.py n k sigma [--c1 c]` | twisted mirror symmetry `c(n+1-x) = sigma(c(x))` | Section 4, last paragraph |

Typical session (the three repositories cloned next to each other):

```sh
python3 load_records.py ../Schur-Number-6 ../schur-538 ../schur6
python3 structure.py
python3 orbit.py 538
python3 sweep3.py literal_all.txt 539 150 --budget 300000 --log A.jsonl                     # row A, check 1
python3 sweep3.py orbit_538.txt 539 100 --pal --cyc --E 180,360 --budget 100000 --log B.jsonl  # row B, check 1
python3 frameg.py 540 151 38 180,360 > g.cnf && cadical g.cnf                                # row C, check 1
```
