/-
The sixth Schur number: `S(6) ≥ 538`, and no palindromic colouring can give `S(6) ≥ 539`.

`S(k)` is the largest `n` such that `{1, …, n}` splits into `k` sum-free sets (no `x + y = z`
inside one set, `x = y` allowed). Known: `S(5) = 160` (Heule 2017); for six colours the record is
`S(6) ≥ 538` (A. McKenna, Nov 2026, doi:10.5281/zenodo.23937655), after `536` (Fredricksen and
Sweet 2000) and `537` (Chen, Zhu, Long, arXiv:2610.31362).

This file proves, in core Lean only:

* `schur_six_538`: an explicit 6-colouring of `[1, 538]` with no monochromatic `x + y = z`.
  The witness is McKenna's word, re-encoded independently as base-6 digits of one numeral and
  checked pair by pair (all 144,453 ordered pairs) by `decide +kernel`.
* `no_palindromic_of_three_dvd`: for any number of colours, if `3 ∣ n + 1` then no colouring with
  `c x = c (n + 1 - x)` is sum-free on `[1, n]` (take `x = y = (n + 1) / 3`).
* `no_palindromic_539`: hence a 6-colouring of `[1, 539]` can never be palindromic, although the
  537 record and 714 of the 1,023 known colourings of `[1, 538]` are.

No `native_decide`, no `sorry`.
-/

/-- `c` is a Schur colouring of `[1, n]`: no `x, y ≥ 1` with `x + y ≤ n` and `c x = c y = c (x + y)`. -/
def IsSchurColouring (k n : Nat) (c : Nat → Fin k) : Prop :=
  ∀ x y : Nat, 1 ≤ x → 1 ≤ y → x + y ≤ n → ¬ (c x = c y ∧ c y = c (x + y))

/-- `S(k) ≥ n`: `[1, n]` splits into `k` sum-free sets. -/
def SchurLowerBound (k n : Nat) : Prop := ∃ c : Nat → Fin k, IsSchurColouring k n c

/-- `c` is palindromic on `[1, n]`: `x` and `n + 1 - x` get the same colour. -/
def IsPalindromic (k n : Nat) (c : Nat → Fin k) : Prop :=
  ∀ x : Nat, 1 ≤ x → x ≤ n → c x = c (n + 1 - x)

theorem SchurLowerBound.mono {k n m : Nat} (h : SchurLowerBound k n) (hm : m ≤ n) :
    SchurLowerBound k m :=
  let ⟨c, hc⟩ := h
  ⟨c, fun x y hx hy hxy => hc x y hx hy (by omega)⟩

/-! ## No palindromic colouring when `3 ∣ n + 1` -/

theorem no_palindromic_of_three_dvd (k n : Nat) (c : Nat → Fin k) (h3 : 3 ∣ n + 1)
    (hpal : IsPalindromic k n c) : ¬ IsSchurColouring k n c := by
  intro hS
  obtain ⟨m, hm⟩ := h3
  have hm1 : 1 ≤ m := by omega
  have h1 : c m = c (n + 1 - m) := hpal m hm1 (by omega)
  have h2 : n + 1 - m = m + m := by omega
  rw [h2] at h1
  exact hS m m hm1 hm1 (by omega) ⟨rfl, h1⟩

theorem no_palindromic_539 (c : Nat → Fin 6) (hpal : IsPalindromic 6 539 c) :
    ¬ IsSchurColouring 6 539 c :=
  no_palindromic_of_three_dvd 6 539 c ⟨180, by decide⟩ hpal

/-! ## The witness for `S(6) ≥ 538` -/

/-- `W538 = ∑_{x=1}^{538} d_x 6^x`, where `d_x + 1` is letter `x` of McKenna's word
(`records/mckenna-538.word`). -/
def W538 : Nat :=
  8128470832279861494721068064051066047594399862101975652110884035465150469832184623349256175276831034122884461157396362589205782341935688258180374892849559467361024228068010204405068363689978646376276413572318624706512446040289142135893403339979191777664462613982917063602082983467635150093844596235373212547943078663393362416315317001370597900619090597342054822303099399948353285108478601947916323866361773809757133524

/-- Colour of `x`: base-6 digit `x` of `W538`. -/
def col (x : Nat) : Nat := W538 / 6 ^ x % 6

/-- `inner x m`: no `y ∈ [1, m]` with `col x = col y = col (x + y)`. -/
def inner (x : Nat) : Nat → Bool
  | 0 => true
  | y + 1 => inner x y && !(col x == col (y + 1) && col (y + 1) == col (x + (y + 1)))

/-- `outer n m`: `inner x (n - x)` holds for every `x ∈ [1, m]`. -/
def outer (n : Nat) : Nat → Bool
  | 0 => true
  | x + 1 => outer n x && inner (x + 1) (n - (x + 1))

theorem inner_spec {x : Nat} : ∀ {m : Nat}, inner x m = true →
    ∀ y, 1 ≤ y → y ≤ m → ¬ (col x = col y ∧ col y = col (x + y)) := by
  intro m
  induction m with
  | zero => intro _ y h1 h2; omega
  | succ m ih =>
    intro h y h1 h2 hc
    simp only [inner, Bool.and_eq_true] at h
    by_cases hy : y ≤ m
    · exact ih h.1 y h1 hy hc
    · have hy' : y = m + 1 := by omega
      subst hy'
      have h3 := h.2
      rw [hc.1, hc.2] at h3
      have e : (col (x + (m + 1)) == col (x + (m + 1))) = true := Nat.beq_refl _
      rw [e] at h3
      exact absurd h3 (by decide)

theorem outer_spec {n : Nat} : ∀ {m : Nat}, outer n m = true →
    ∀ x, 1 ≤ x → x ≤ m → inner x (n - x) = true := by
  intro m
  induction m with
  | zero => intro _ x h1 h2; omega
  | succ m ih =>
    intro h x h1 h2
    simp only [outer, Bool.and_eq_true] at h
    by_cases hx : x ≤ m
    · exact ih h.1 x h1 hx
    · have hx' : x = m + 1 := by omega
      subst hx'
      exact h.2

/-- The kernel evaluates all `144,453` ordered pairs `(x, y)` with `x, y ≥ 1`, `x + y ≤ 538`. -/
theorem check_538 : outer 538 537 = true := by decide +kernel

/-- The colouring, as a map to `Fin 6`. -/
def c538 (x : Nat) : Fin 6 := ⟨col x, Nat.mod_lt _ (by decide)⟩

theorem schur_six_538 : SchurLowerBound 6 538 := by
  refine ⟨c538, ?_⟩
  intro x y hx hy hxy hc
  have hin := outer_spec check_538 x hx (by omega)
  exact inner_spec hin y hy (by omega) ⟨congrArg Fin.val hc.1, congrArg Fin.val hc.2⟩

/-- The statement in the form used by McKenna's `schur_six_538`. -/
theorem schur_six_538' :
    ∃ c : Nat → Fin 6, ∀ x y : Nat, 1 ≤ x → 1 ≤ y → x + y ≤ 538 →
      ¬ (c x = c y ∧ c y = c (x + y)) :=
  schur_six_538

#print axioms schur_six_538
#print axioms no_palindromic_539
