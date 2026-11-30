---
title: "The sixth Schur number at 539: a symmetry obstruction and certified exclusions"
author: "t1b-math project"
date: "30 November 2026"
abstract: |
  The lower bound for the sixth Schur number moved twice in 2026, from 536 to 537 and then to 538,
  and a large automated search aimed at 539 came back empty. We explain part of that silence. A
  colouring of $\{1,\dots,n\}$ is palindromic if $x$ and $n+1-x$ always share a colour. Most known
  six-colourings of $\{1,\dots,538\}$ are palindromic (714 of 1023), and we show by a two-line
  argument that no palindromic Schur colouring of $\{1,\dots,n\}$ exists, with any number of colours,
  when $3 \mid n+1$. So the dominant family cannot reach 539. Four colours is the only smaller case
  where the obstruction applies ($S(4)=44$, $3 \mid 45$). There, all 273 extremal colourings are
  non-palindromic, and the 24 closest to palindromic break exactly the forced pair $\{15,30\}$ and are
  sum-free modulo 45, the shape of the Fredricksen–Sweet partition of $\{1,\dots,536\}$. We search
  the six-colour analogue, colourings of $\{1,\dots,539\}$ that are palindromic except on
  $\{180,360\}$ and sum-free modulo 540, and prove with LRAT-certified SAT computations that none
  (i) extends a prefix of length 100 of any of 144,480 six-colourings of $\{1,\dots,538\}$ obtained
  from the known palindromic ones by multiplication by units modulo 539, or (ii) lies in the frame
  that produced the 537 record, for seven consecutive values of its main parameter. With no
  symmetry assumption at all, no six-colouring of $\{1,\dots,539\}$ agrees with any of the 1,585
  published record colourings on $\{1,\dots,150\}$. We found no colouring of $\{1,\dots,539\}$.
  The obstruction and the bound $S(6)\ge 538$ are proved in Lean 4 and checked by three kernels.
---

# 1. Introduction

A set of positive integers is *sum-free* if it contains no $x,y,z$ with $x+y=z$; $x=y$ is allowed.
The Schur number $S(k)$ is the largest $n$ such that $[1,n]=\{1,\dots,n\}$ is the union of $k$
sum-free sets [Sch16]. The exact values are $S(1)=1$, $S(2)=4$, $S(3)=13$, $S(4)=44$ [GB65] and
$S(5)=160$ [Heu18]; the last took a SAT proof of about two petabytes. For six colours the upper bound
is $S(6)\le R_6(3)-2\le 1836$ [Eli20, Rad26], and the lower bound has a short history:

| Bound | Source | Method |
|---|---|---|
| $S(6)\ge 536$ | Fredricksen and Sweet, 2000 [FS00] | symmetric partitions |
| $S(6)\ge 537$ | Chen, Zhu and Long, October 2026 [CZL26] | SAT in a structured "frame" |
| $S(6)\ge 538$ | McKenna, November 2026 [McK26] | evolved search program |

After the 538, Chen, Zhu and Long ran a 24.5-hour program-evolution search with eight model-driven
islands and 2,359 long runs, aimed at 539 [CZL26, follow-up]. It produced 1,021 new colourings of
$[1,538]$ and none of $[1,539]$.

This paper asks why 539 is harder than 538, and what can be excluded with certainty. The results:

1. **An obstruction** (Theorem 1). If $3\mid n+1$, no palindromic Schur colouring of $[1,n]$ exists,
   with any number of colours. For $n=539$ this rules out the family that contains 714 of the 1,023
   known colourings of $[1,538]$. The fact is elementary and is the Schur-side form of the classical
   remark that a circulant colouring of $K_N$ with $3\mid N$ has a monochromatic triangle;
   Fredricksen and Sweet worked around it in 2000 without stating it. We state it, formalize it,
   and draw the consequence for 539.
2. **A model case.** Four colours is the only smaller case where the obstruction applies. We
   enumerate it completely (Section 4): the extremal colourings closest to palindromic have a
   specific shape, which we call *FS-type*, and they are not small edits of palindromic colourings.
3. **Certified exclusions for 539** (Section 5): FS-type colourings of $[1,539]$ extending any
   prefix of length 100 from a set of 144,480 known six-colourings of $[1,538]$; FS-type colourings
   in the record-producing frame for seven parameter values; arbitrary colourings of $[1,539]$
   extending any published record prefix of length 150. Every exclusion is checked twice, by
   different encoders and solvers, and certified by an LRAT proof verified by an independent checker.
4. **Formal proofs** in Lean 4 of Theorem 1, of its consequence for 539, and of $S(6)\ge 538$ by an
   encoding independent of McKenna's.

We did not find a colouring of $[1,539]$. $S(6)\ge 539$ remains open.

# 2. Definitions

A *Schur $k$-colouring* of $[1,n]$ is a map $c:[1,n]\to\{1,\dots,k\}$ with no $x,y\ge 1$, $x+y\le n$,
$c(x)=c(y)=c(x+y)$. Write $N=n+1$.

* $c$ is *palindromic* if $c(x)=c(N-x)$ for all $x\in[1,n]$.
* $c$ is *cyclic* if it is also sum-free modulo $N$: no $x,y\in[1,n]$ with $x+y\ne N$ and
  $c(x)=c(y)=c(x+y \bmod N)$.
* $c$ is *FS-type* if $3\mid N$, $c$ is cyclic, and $c(x)=c(N-x)$ for every $x\notin\{N/3,2N/3\}$.

**Lemma 0.** *A palindromic Schur colouring is cyclic. If $c$ is cyclic and $u$ is a unit modulo $N$,
then $x\mapsto c(ux \bmod N)$ is again a cyclic Schur colouring of $[1,n]$; it is palindromic if $c$ is.*

*Proof.* If $x+y=z+N$ with $c(x)=c(y)=c(z)$, then $y=z+(N-x)$ and $c(N-x)=c(x)$, a monochromatic
solution in $[1,n]$. Multiplication by a unit is a bijection of $\mathbb Z_N\setminus\{0\}$ that
preserves $x+y\equiv z$ and commutes with $x\mapsto -x$. $\square$

So palindromic colourings of $[1,n]$ are exactly the symmetric sum-free partitions of
$\mathbb Z_N\setminus\{0\}$, the objects that also give circulant Ramsey colourings of $K_N$, and
each comes with an orbit under the roughly $\varphi(N)/2$ units modulo $\pm 1$.

# 3. The records

We re-verified every published colouring we could obtain: the Fredricksen–Sweet partition of
$[1,536]$ (in the transcription of [Bee26]); the 537 certificate and the 131 partitions of [CZL26];
McKenna's two words for 538; and the 1,629 colourings with $n\ge 531$ produced by the evolution
search of [CZL26]. All 1,764 are Schur colourings; two programs with different algorithms agree
(Section 6). Their symmetry:

| $n$ | palindromic (hence cyclic) | cyclic, not palindromic | neither |
|---|---:|---:|---:|
| 536 | 0 | 1 (Fredricksen–Sweet) | 6 |
| 537 | 501 | 7 | 74 |
| 538 | 714 | 1 | 308 (including McKenna's two) |

The Fredricksen–Sweet partition is palindromic except for the pair $\{179,358\}$, and
$537 = 3\cdot 179$. It is FS-type. McKenna's words break 14 and 21 mirror pairs and are not cyclic.

For each palindromic colouring we chose, among all unit multiples, the one in which the sixth colour
starts as late as possible. After this normalization each family occupies a single frame:

* all 501 palindromic 537s have their sixth colour starting at 151, their fifth at 38 and their
  fourth at 4 (the "frame g" of [CZL26]); the 500 distinct normal forms agree on 211 of the 269
  classes $\{x,N-x\}$;
* all 714 palindromic 538s have their sixth colour starting at 145, their fifth at 6 and their fourth
  at 5; the 688 distinct normal forms agree on 226 of 269 classes.

Two rigid families, then, both palindromic, at $N=538$ and $N=539$.

# 4. The obstruction, and four colours as a model

**Theorem 1.** *Let $k\ge 1$ and $3\mid n+1$. No palindromic Schur $k$-colouring of $[1,n]$ exists.*

*Proof.* Let $m=(n+1)/3$. Then $m\ge 1$, $2m\le n$, and $n+1-m=2m$. A palindromic $c$ has
$c(m)=c(n+1-m)=c(2m)=c(m+m)$, a monochromatic solution with $x=y=m$. $\square$

**Corollary 2.** *No palindromic six-colouring of $[1,539]$ exists. The cyclic-symmetric
(circulant) route gives $S(6)\ge n$ only for $n\not\equiv 2 \pmod 3$; after 538 the next candidate
is $n=540$, with $N=541$ prime.*

Along the known values $S(k)$, the quantity $S(k)+1$ is $2, 5, 14, 45, 161$. The obstruction applies
only at $k=4$. There the palindromic family stops one short: the largest $n$ with a palindromic
4-colouring is 43 (we checked this both by SAT and by exhaustive backtracking), while $S(4)=44$.
Six colours at 539 is the same situation. So we enumerated four colours completely.

**Proposition 3** (computation). *Up to renaming colours:*

1. *there are 273 Schur 4-colourings of $[1,44]$ and none of $[1,45]$;*
2. *none is palindromic, and the number of broken mirror pairs $\{x,45-x\}$ is distributed as below;*
3. *the 24 colourings with exactly one broken pair break the pair $\{15,30\}$ (any other single
   broken pair would leave $c(15)=c(30)$), and they are exactly the cyclic ones among the 273, so
   they are FS-type;*
4. *there are 1,500 palindromic 4-colourings of $[1,43]$. The longest initial segment on which an
   FS-type colouring of $[1,44]$ agrees with one of them has length 6 for 10 of the 24, length 8, 9,
   10 and 14 for 4, 2, 6 and 1 of them, and length 24 for one.*

| broken mirror pairs | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| colourings of $[1,44]$ | 24 | 72 | 90 | 62 | 22 | 3 |
| of which cyclic mod 45 | 24 | 0 | 0 | 0 | 0 | 0 |

At four colours, then, the step past the palindromic record is FS-type: one forced broken pair, the
rest symmetric, cyclic modulo $N$. It is not a small edit of a palindromic colouring one shorter:
most FS-type 44s share fewer than a quarter of their entries, as an initial segment, with every
palindromic 43. The Fredricksen–Sweet 536 has the same FS-type shape. The six-colour analogue at 539
is an FS-type colouring: palindromic except on $\{180,360\}$ and sum-free modulo 540. That is where
we searched, and item 4 is a warning about where in that class a solution may sit.

We also tested a second way around Theorem 1, a twisted symmetry $c(N-x)=\sigma(c(x))$ for a
colour involution $\sigma\ne\mathrm{id}$, which escapes the obstruction when $\sigma$ moves
$c(N/3)$. It is poor: with four colours it reaches only $n=23$ (one swapped pair) and $n=12$ (two),
against $S(4)=44$. We did not pursue it.

# 5. Searches for 539

**Encodings.** A colouring is encoded with one Boolean variable per (element, colour); every
element gets a colour, and each colour gets a clause forbidding each triple $\{x,y,x+y\}$. An
FS-type colouring of $[1,539]$ needs only 272 element classes: 268 mirror pairs, the singleton
270, and 180 and 360 separately. A *prefix* fixes the colours of $1,\dots,L$; since colours can be
renamed, every prefix is put in canonical form (colours numbered by first appearance), and a
refuted canonical prefix excludes every colouring that agrees with it up to renaming.

**Frames.** Frame g$(N;Q,d)$ of [CZL26] prescribes, in terms of $f(x)=\min(x,N-x)$: colour $j\le 4$
only if $f(x)\ge j$; colour 5 absent if $f(x)<d$ or $Q-d<f(x)<Q$, present at $f(x)\in\{d,N-2Q\}$;
colour 6 absent if $f(x)<Q$, present at $f(x)=Q$ and at every $f(x)>N-2Q$. The 537 record lives in
frame g$(538;151,38)$.

**Calibration.** The methods find what they should. In frame g$(538;151,38)$ CaDiCaL 2.1.2 finds a
palindromic 537 from scratch in 23 seconds. Normal forms of the 538 family truncated to their first
80 or 144 classes are all completed back to valid colourings of $[1,538]$ at $N=539$; at lengths 30
to 50 most runs end undecided within the conflict budget, and none is reported unsatisfiable. Without
symmetry, all 774 length-150 prefixes of published 538s are satisfiable at $n=538$. The same inputs
at $N=540$ and $n=539$ then measure 539.

**Unit orbits.** By Lemma 0, the 714 palindromic 538s and their multiples by the 210 units modulo
$\pm1$ of $\mathbb Z_{539}$ give 144,480 distinct Schur colourings of $[1,538]$, each re-checked.
Their literal prefixes are a much richer set of seeds than the published words: 58,532 distinct
prefixes of length 100, against 1,140 from the published words.

**Results.** Each line is a complete, certified unsatisfiability result.

| | class of colourings of $[1,539]$ | condition | instances | result |
|---|---|---|---:|---|
| A | all Schur 6-colourings (no symmetry) | agrees on $[1,150]$ with a published record ($n\ge 536$, 1,585 words) | 1,289 prefixes | none |
| B | FS-type | agrees on $[1,100]$ with one of the 144,480 orbit colourings of $[1,538]$ | 58,532 prefixes | none |
| C | FS-type | lies in frame g$(540;Q,38)$, $148\le Q\le 154$ | 7 frames | none |
| D | FS-type | agrees on $[1,80]$ with a unit-normal form of the 538 family | 35 prefixes | none |
| D$'$ | FS-type | agrees on $[1,100]$ with a unit-normal form of the 537 family | 383 prefixes | none |

Line A says that no 539 begins, up to renaming, with the first 150 entries of any record colouring
of length 536 to 538. Line B says the same, in the FS-type class, for all known 538s and their unit multiples,
already at length 100, under 19% of the word. Line C closes the frame that produced the first
537, around its parameter, for the shape that the four-colour case suggests.

Line D was the hardest to close one prefix at a time: 21 of its 35 instances survive $2\cdot10^5$
conflicts, and each then took 11 to 28 seconds of unrestricted solving. All 21 are unsatisfiable;
none gave a 539. Combined in one formula, the 35 take 42 seconds.

**What is not decided.** Shorter prefixes are harder. In the FS-type class we did not complete the
orbit prefixes of length 80 (39,945 of them); the 537 normal forms at length 80 and the 538 normal
forms at length 60, each combined into one formula, were still undecided after 38 minutes of
CaDiCaL; with no
symmetry assumption, prefixes of length 100 of the published records leave dozens of instances
undecided at $3\cdot10^5$ conflicts each. Nothing here excludes an FS-type 539 that differs from
every known colouring within its first 100 entries, or a 539 of a different shape altogether.

# 6. Verification

Each claim was checked by two independent computations, and the exclusions were certified.

* **Colourings.** `check_words.py` tests every pair $(x,y)$; `check_words.c` tests, for each colour
  class $A$ stored as a bitset and each $x\in A$, that $A\cap(A+x)$ is empty. Both accept the four
  headline records and reject a word with one letter changed. The 144,480 orbit colourings were
  each checked as they were generated.
* **Exclusions.** Check 1: CNF generated in Python, solved with CaDiCaL 1.9.5 through PySAT, one
  instance per prefix or frame. Check 2: CNF generated by separately written C programs
  (`encode.c`, `frame_enc.c`), solved with CaDiCaL 2.1.2 producing LRAT proofs, verified by
  `lrat_check.c`, an 84-line checker written for this purpose that accepts only RUP steps with
  explicit hints. The two frame encoders produce the same set of 152,009 clauses up to variable
  naming. For lines A, B, D and D$'$ the prefixes of each line are combined into one formula with a
  prefix trie: one variable per trie node, a clause forcing some listed continuation and clauses
  forcing the edge actually taken. Any colouring with a listed prefix satisfies it, so one
  certificate excludes the whole list. As a control, the same construction over the 774 prefixes of
  published 538s at $n=538$ is satisfiable, and its model decodes to a valid colouring with a listed
  prefix. The checker rejects a proof with one hint removed.
* **Lean.** `SchurSix.lean` (Lean 4.35.0, core only) proves Theorem 1 for every $k$ and $n$
  (`no_palindromic_of_three_dvd`), Corollary 2 (`no_palindromic_539`) and $S(6)\ge 538$
  (`schur_six_538`). The witness is McKenna's word, re-encoded as the base-6 digits of a single
  numeral and checked over all 144,453 ordered pairs by the kernel (`decide +kernel`, no
  `native_decide`). Axioms: `propext`, `Quot.sound`. The export is accepted by the C++ kernel, by
  nanoda 0.4.19 and by con-leche `--verified`.
* **Controls and errors.** Two early results did not survive these checks and were discarded. A
  default parameter silently banned the sixth colour, which made the true 538 prefixes "unsatisfiable"
  at $N=539$; a control run caught it. And a batch of "exclusions" for fully palindromic colourings
  modulo 540 turned out to be Theorem 1 in disguise, true for trivial reasons. That second episode
  is how Theorem 1 was found.

# 7. Discussion

The dominant families at 537 and 538 are palindromic (McKenna's own 538 is not), and palindromic
colourings cannot reach 539. Four colours show what the next step looked like the one time it happened: an FS-type
colouring, cyclic and symmetric except for the forced pair. At six colours that shape is excluded
near every colouring we know: from 144,480 known 538s by prefixes of length 100, and in the record
frame for seven parameter values. This does not
show that $S(6)=538$. It does show that a 539, if one exists, is not a small modification of the
known colourings, which is consistent with the failure of local search to find one. Proposition 3(4)
cuts the other way as well: at four colours the FS-type step agrees with the nearest palindromic
colouring on only 6 to 14 initial entries in 23 of 24 cases. If six colours behave alike, a 539 would
agree with the known 538s on well under 100 entries, outside the reach of Line B.

Three directions look feasible with more computation. One is a complete search of FS-type
colourings of $[1,539]$, split by unit-normal form, which would settle whether the shape that
worked at four colours exists at six. Another is non-FS-type colourings with few broken mirror
pairs. The last is palindromic colourings of $[1,540]$, through symmetric partitions of
$\mathbb Z_{541}$, which skip 539 entirely and are not obstructed.

# Reproducibility

All code and data are in the directory `schur-number-six/` of the repository; `VERDICT.md` lists the
commands, the hashes of the inputs and certificates, and the outputs. Computations ran on four cores
in a few hours.

# Use of AI

The searches, the proofs, the Lean formalization and this text were produced by Claude (Anthropic),
working in a Claude Code session at the request of the repository owner, who directed the project.

# References

- [Eli20] S. Eliahou, *The Schur degree of additive sets*, arXiv:2006.01502 (2020).
- [GB65] S. W. Golomb, L. D. Baumert, *Backtrack programming*, J. ACM 12 (1965), 516–524.
- [Bee26] Beedbyte, *Local Schur S(6) certificate-extension obstruction*, github.com/beedbyte/schur6
  (2026), transcription of the Fredricksen–Sweet partition.
- [CZL26] Z. Chen, L. Zhu, F. Long, *A new lower bound for the sixth Schur number: $S(6)\ge 537$*,
  arXiv:2610.31362 (2026); data and the November 2026 follow-up at
  github.com/jeffchen006/Schur-Number-6.
- [FS00] H. Fredricksen, M. M. Sweet, *Symmetric sum-free partitions and lower bounds for Schur
  numbers*, Electron. J. Combin. 7 (2000), #R32.
- [Heu18] M. J. H. Heule, *Schur number five*, AAAI 2018.
- [McK26] A. McKenna, *The sixth Schur number is at least 538*, doi:10.5281/zenodo.23937655 (2026).
- [Rad26] S. P. Radziszowski, *Small Ramsey numbers*, Electron. J. Combin. DS1, revision 18 (2026).
- [Sch16] I. Schur, Über die Kongruenz $x^m+y^m\equiv z^m \pmod p$, Jahresber. Dtsch. Math.-Ver.
  25 (1916), 114–117.
