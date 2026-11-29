/-
Counterexample to Conjecture 13.16 of Y.-B. Choe, J. G. Oxley, A. D. Sokal and D. G. Wagner,
"Homogeneous multivariate polynomials with the half-plane property",
Adv. in Appl. Math. 32 (2004) 88-187:

  "All rank-3 transversal matroids have the half-plane property."

A polynomial has the half-plane property if it does not vanish when every variable lies in
the open right half-plane `Re z > 0`; a matroid has it if its basis generating polynomial
`B_M(z) = ∑_{B basis} ∏_{e ∈ B} z_e` does.

The statement below restricts the conjecture to Gaussian-integer points. The conjecture implies
this restriction (`ℤ[i] ⊆ ℂ`, and `B_M` has integer coefficients), so refuting the restriction
refutes the conjecture. Core Lean only; the computation is checked by the kernel (`decide +kernel`,
no `native_decide`); the only axiom used is `propext`.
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

/-- A presentation `(A 0, A 1, A 2)` of a rank-3 transversal matroid on `Fin n`:
`A p e = true` iff the element `e` belongs to the set `A p`. -/
abbrev Presentation (n : Nat) := Fin 3 → Fin n → Bool

/-- `x, y, z` can be matched to distinct sets of the presentation (a system of distinct
representatives). For a presentation of rank 3 these triples `x < y < z` are exactly the bases. -/
def IsTransversal {n : Nat} (A : Presentation n) (x y z : Fin n) : Bool :=
  (A 0 x && A 1 y && A 2 z) || (A 0 x && A 2 y && A 1 z) || (A 1 x && A 0 y && A 2 z) ||
  (A 1 x && A 2 y && A 0 z) || (A 2 x && A 0 y && A 1 z) || (A 2 x && A 1 y && A 0 z)

/-- The elements of `Fin n` in increasing order (structural recursion, so the kernel reduces it). -/
def finList : (n : Nat) → List (Fin n)
  | 0 => []
  | n + 1 => (finList n).map Fin.castSucc ++ [Fin.last n]

/-- All triples `x < y < z` in `Fin n`. -/
def triples (n : Nat) : List (Fin n × Fin n × Fin n) :=
  (finList n).flatMap fun x => (finList n).flatMap fun y => (finList n).filterMap fun z =>
    if Nat.blt x.val y.val && Nat.blt y.val z.val then some (x, y, z) else none

/-- The basis generating polynomial `B_M` of the transversal matroid `M[A]`, evaluated at `w`. -/
def basisPoly {n : Nat} (A : Presentation n) (w : Fin n → GaussInt) : GaussInt :=
  (triples n).foldl
    (fun acc t => if IsTransversal A t.1 t.2.1 t.2.2 then acc + w t.1 * w t.2.1 * w t.2.2 else acc) 0

/-- The presentation has a transversal of size 3, i.e. `M[A]` has rank 3. -/
def HasRank3 {n : Nat} (A : Presentation n) : Prop :=
  ∃ x y z : Fin n, x.val < y.val ∧ y.val < z.val ∧ IsTransversal A x y z = true

/-- Half-plane property, tested at Gaussian-integer points of the open right half-plane. -/
def HasHPPOnGaussInt {n : Nat} (A : Presentation n) : Prop :=
  ∀ w : Fin n → GaussInt, (∀ k, 0 < (w k).re) → basisPoly A w ≠ 0

/-- Conjecture 13.16 of Choe–Oxley–Sokal–Wagner, restricted to Gaussian-integer points. -/
def COSW_Conjecture_13_16_GaussInt : Prop :=
  ∀ (n : Nat) (A : Presentation n), HasRank3 A → HasHPPOnGaussInt A

/-- The counterexample: `A 0 = {0,3,4,5,6,9,10}`, `A 1 = {1,3,4,7,8,9,10}`,
`A 2 = {2,5,6,7,8,9,10}`. Geometrically, a triangle `0, 1, 2` whose three sides are 4-point lines
`{0,1,3,4}`, `{0,2,5,6}`, `{1,2,7,8}`, plus two free points `9, 10`. -/
def A11 (p : Fin 3) (e : Fin 11) : Bool :=
  match p.val with
  | 0 => [0, 3, 4, 5, 6, 9, 10].contains e.val
  | 1 => [1, 3, 4, 7, 8, 9, 10].contains e.val
  | _ => [2, 5, 6, 7, 8, 9, 10].contains e.val

/-- A zero of `B_{M[A11]}` with every coordinate in the open right half-plane. -/
def w11 (k : Fin 11) : GaussInt :=
  [⟨205, 55350⟩, ⟨205, 55350⟩, ⟨205, 46125⟩, ⟨1732, -14301⟩, ⟨205, -11070⟩, ⟨205, -11070⟩,
   ⟨205, -11070⟩, ⟨205, -11070⟩, ⟨205, -11070⟩, ⟨205, 5535⟩, ⟨205, 5535⟩].getD k.val 0

/-- The same zero rotated into the open upper half-plane (`z = i * w`). -/
def z11 (k : Fin 11) : GaussInt := ⟨-(w11 k).im, (w11 k).re⟩

theorem A11_rank3 : HasRank3 A11 := ⟨0, 1, 2, by decide, by decide, by decide⟩

theorem A11_num_bases : ((triples 11).filter fun t => IsTransversal A11 t.1 t.2.1 t.2.2).length = 153 := by
  decide +kernel

theorem w11_re_pos : ∀ k, 0 < (w11 k).re := by decide +kernel

theorem w11_zero : basisPoly A11 w11 = 0 := by decide +kernel

theorem z11_im_pos : ∀ k, 0 < (z11 k).im := by decide +kernel

theorem z11_zero : basisPoly A11 z11 = 0 := by decide +kernel

/-- The rank-3 transversal matroid `M[A11]` on 11 elements does not have the half-plane property. -/
theorem A11_not_HPP : ¬ HasHPPOnGaussInt A11 := fun h => h w11 w11_re_pos w11_zero

/-- Conjecture 13.16 of Choe–Oxley–Sokal–Wagner is false. -/
theorem COSW_Conjecture_13_16_false : ¬ COSW_Conjecture_13_16_GaussInt :=
  fun h => A11_not_HPP (h 11 A11 A11_rank3)

/-- Upper half-plane form (for readers using `Im z > 0` as the convention). -/
theorem A11_zero_upper_half_plane :
    ∃ z : Fin 11 → GaussInt, (∀ k, 0 < (z k).im) ∧ basisPoly A11 z = 0 :=
  ⟨z11, z11_im_pos, z11_zero⟩
