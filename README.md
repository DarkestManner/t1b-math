# Results

Counterexamples and proofs for published conjectures and open questions. Status levels:
`computed` = passed two independent exact computational checks; `formal` = also a Lean proof
accepted by two independent kernels; `rejected` = a check failed (kept, with the reason). Each
target folder holds the paper (`paper/`), the Lean proof, and the code for the computational
checks (`code/`).

| Target | Question | Answer | Status |
|---|---|---|---|
| [`positroids-strongly-rayleigh`](positroids-strongly-rayleigh/) | Are positroids strongly Rayleigh, i.e. do they have the half-plane property? Asked by Marcott (2016) and by Tewari: Problem 32 of arXiv:2309.17091 and, for rank 3, Problem 35 of arXiv:2402.06302. | No: a 13-element rank-3 positroid whose basis generating polynomial vanishes at a point with every coordinate in the open right half-plane. A numerical search over all rank-3 positroids on at most 13 elements indicates it is the smallest rank-3 example, and the only one on 13 elements up to rotating or reflecting the cyclic order. [Paper](positroids-strongly-rayleigh/paper/positroids-not-strongly-rayleigh.pdf) · [Lean proof](positroids-strongly-rayleigh/Counterexample.lean) · [Code](positroids-strongly-rayleigh/code/) | `formal` |
