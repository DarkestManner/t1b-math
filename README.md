# Results

Counterexamples and proofs for published conjectures. Status levels: `computed` = passed two
independent exact computational checks; `formal` = also a Lean proof accepted by two
independent kernels; `rejected` = a check failed (kept, with the reason). Each target folder
holds the paper (`paper/`), the Lean proof, and the code for the computational checks (`code/`).

| Target | Question | Answer | Status |
|---|---|---|---|
| [`positroids-strongly-rayleigh`](positroids-strongly-rayleigh/paper/positroids-not-strongly-rayleigh.pdf) | Marcott 2016; Problem 32 of arXiv:2309.17091; Tewari 2024, Problem 35: are (rank-3) positroids strongly Rayleigh / HPP? | No: 13-element rank-3 positroid (smallest and unique in rank 3, by numerical scan) | `formal` |
