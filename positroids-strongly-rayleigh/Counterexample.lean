/-
A rank-3 positroid without the half-plane property.

Open problem: are positroids strongly Rayleigh, equivalently, do they have the half-plane
property? Asked by C. Marcott, "Positroids have the Rayleigh property" (arXiv:1611.03583, 2016);
Problem 32 of "Positroids, Dressian and stable polynomials" (arXiv:2309.17091); Problem 35 of
A. K. Tewari, "Transversal matroids and the half plane property" (arXiv:2402.06302), which asks it
already for rank three.

A positroid is the column matroid of a real matrix all of whose maximal minors are nonnegative.
A matroid has the half-plane property if its basis generating polynomial
`B_M(z) = ∑_{B basis} ∏_{e ∈ B} z_e` does not vanish when every `Re z_e > 0`; for basis generating
polynomials this is the same as being strongly Rayleigh (real stable).

The statement below restricts "every rank-3 positroid has the half-plane property" to integer
matrices and Gaussian-integer points. The unrestricted statement implies it, so refuting it gives a
negative answer. Core Lean only; computations are checked by the kernel (`decide +kernel`, no
`native_decide`); the only axiom used is `propext`.
-/

/-- Gaussian integers `re + im * i`. -/
structure GaussInt where
  re : Int
  im : Int
  deriving DecidableEq, Repr

namespace GaussInt

instance : Add GaussInt := ⟨fun a b => ⟨a.re + b.re, a.im + b.im⟩⟩
instance : Mul GaussInt := ⟨fun a b => ⟨a.re * b.re - a.im * b.im, a.re * b.im + a.im * b.re⟩⟩
instance : OfNat GaussInt 0 := ⟨⟨0, 0⟩⟩

end GaussInt

/-- A `3 × n` integer matrix, given by its columns. -/
abbrev Mat3 (n : Nat) := Fin n → Int × Int × Int

/-- The `3 × 3` minor on columns `a, b, c` (in that order). -/
def minor {n : Nat} (A : Mat3 n) (a b c : Fin n) : Int :=
  let (p0, p1, p2) := A a
  let (q0, q1, q2) := A b
  let (r0, r1, r2) := A c
  p0 * (q1 * r2 - q2 * r1) - p1 * (q0 * r2 - q2 * r0) + p2 * (q0 * r1 - q1 * r0)

/-- The elements of `Fin n` in increasing order (structural recursion, so the kernel reduces it). -/
def finList : (n : Nat) → List (Fin n)
  | 0 => []
  | n + 1 => (finList n).map Fin.castSucc ++ [Fin.last n]

/-- All triples `a < b < c` in `Fin n`. -/
def triples (n : Nat) : List (Fin n × Fin n × Fin n) :=
  (finList n).flatMap fun a => (finList n).flatMap fun b => (finList n).filterMap fun c =>
    if Nat.blt a.val b.val && Nat.blt b.val c.val then some (a, b, c) else none

/-- Totally nonnegative: every maximal minor with increasing columns `a < b < c` is `≥ 0`. -/
def IsTNN {n : Nat} (A : Mat3 n) : Prop :=
  ∀ t ∈ triples n, 0 ≤ minor A t.1 t.2.1 t.2.2

/-- The column matroid has rank 3. -/
def HasRank3 {n : Nat} (A : Mat3 n) : Prop :=
  ∃ a b c : Fin n, minor A a b c ≠ 0

/-- Basis generating polynomial of the column matroid of `A` (bases: triples with a nonzero
minor), evaluated at `w`. -/
def basisPoly {n : Nat} (A : Mat3 n) (w : Fin n → GaussInt) : GaussInt :=
  (triples n).foldl
    (fun acc t => if minor A t.1 t.2.1 t.2.2 ≠ 0 then acc + w t.1 * w t.2.1 * w t.2.2 else acc) 0

/-- Half-plane property, tested at Gaussian-integer points of the open right half-plane. -/
def HasHPPOnGaussInt {n : Nat} (A : Mat3 n) : Prop :=
  ∀ w : Fin n → GaussInt, (∀ k, 0 < (w k).re) → basisPoly A w ≠ 0

/-- "Every rank-3 positroid has the half-plane property", restricted to integer matrices and
Gaussian-integer points. -/
def RankThreePositroidsHaveHPP : Prop :=
  ∀ (n : Nat) (A : Mat3 n), IsTNN A → HasRank3 A → HasHPPOnGaussInt A

/-- Points on the boundary of the triangle `(0,0), (8,0), (0,8)`, listed counterclockwise, as
columns `(x, y, 1)`. Lines: `{0,1,2,3}` (bottom side), `{4,…,8}` (hypotenuse, ending at the corner
`8 = (0,8)`), `{8,…,12}` (left side). -/
def P13 (k : Fin 13) : Int × Int × Int :=
  let pts : List (Int × Int) :=
    [(2, 0), (5, 0), (6, 0), (7, 0), (7, 1), (5, 3), (4, 4), (3, 5), (0, 8), (0, 5), (0, 4),
     (0, 3), (0, 1)]
  let (x, y) := pts.getD k.val (0, 0)
  (x, y, 1)

/-- A zero of `B_M` with every coordinate in the open right half-plane. -/
def w13 (k : Fin 13) : GaussInt :=
  [⟨299, 5980⟩, ⟨299, 5980⟩, ⟨299, 5980⟩, ⟨1679, 7758⟩, ⟨299, -11960⟩, ⟨299, -11960⟩,
   ⟨299, -11960⟩, ⟨299, -11960⟩, ⟨598, 29302⟩, ⟨299, -11960⟩, ⟨299, -11960⟩, ⟨299, -11960⟩,
   ⟨299, -11960⟩].getD k.val 0

/-- The same zero rotated into the open upper half-plane (`z = i * w`). -/
def z13 (k : Fin 13) : GaussInt := ⟨-(w13 k).im, (w13 k).re⟩

theorem triples_13_length : (triples 13).length = 286 := by decide +kernel

theorem P13_TNN : IsTNN P13 := by unfold IsTNN; decide +kernel

theorem P13_rank3 : HasRank3 P13 := ⟨0, 4, 8, by decide +kernel⟩

theorem P13_num_bases : ((triples 13).filter fun t => minor P13 t.1 t.2.1 t.2.2 ≠ 0).length = 262 := by
  decide +kernel

theorem w13_re_pos : ∀ k, 0 < (w13 k).re := by decide +kernel

theorem w13_zero : basisPoly P13 w13 = 0 := by decide +kernel

theorem z13_im_pos : ∀ k, 0 < (z13 k).im := by decide +kernel

theorem z13_zero : basisPoly P13 z13 = 0 := by decide +kernel

/-- The rank-3 positroid of `P13` does not have the half-plane property. -/
theorem P13_not_HPP : ¬ HasHPPOnGaussInt P13 := fun h => h w13 w13_re_pos w13_zero

/-- Not every rank-3 positroid has the half-plane property. -/
theorem rank_three_positroids_not_HPP : ¬ RankThreePositroidsHaveHPP :=
  fun h => P13_not_HPP (h 13 P13 P13_TNN P13_rank3)

/-- Upper half-plane form: the basis generating polynomial is not real stable. -/
theorem P13_zero_upper_half_plane :
    ∃ z : Fin 13 → GaussInt, (∀ k, 0 < (z k).im) ∧ basisPoly P13 z = 0 :=
  ⟨z13, z13_im_pos, z13_zero⟩
