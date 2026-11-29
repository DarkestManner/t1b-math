/-
  Combinatorial core of the rank-4 case of Gao–Ruan–Xie, Conjecture 1.5
  (log-concavity of the inverse Z-polynomial of a matroid).

  Matroids are given by a rank function on finite subsets (axioms R1–R3).
  For a matroid M of rank 4 put
      ℓ  = number of rank-2 flats (lines),
      h  = number of rank-3 flats (planes),
      f  = number of pairs (L, H) of a line contained in a plane.
  Main results:
    * `psi'_nonneg`      : 0 ≤ f - h - 2ℓ + 4         (every rank-4 matroid)
    * `card_le_lines`    : |E| ≤ ℓ                    (simple rank-4 matroid;
                                                        de Bruijn–Erdős / Dowling–Wilson)
    * `logConcave_rank4` : if a₀, a₁, a₂ satisfy the coefficient identities
                           a₁ - a₀ = f - h - ℓ + 1 and a₂ - a₁ = ℓ - |E| with a₀ > 0,
                           then (a₀, a₁, a₂, a₁, a₀) is log-concave.
  The coefficient identities themselves come from Kazhdan–Lusztig–Stanley theory
  (palindromicity of Y and deg Q < rk/2) and are NOT formalised here.
-/
import Mathlib

open Finset

open scoped Classical

namespace GRX

noncomputable section

/-- A finite matroid presented by its rank function (axioms R1–R3), restricted to a ground set. -/
structure RkMatroid (α : Type*) where
  E : Finset α
  r : Finset α → ℕ
  r_le_card : ∀ X, r X ≤ X.card
  r_mono : ∀ ⦃X Y : Finset α⦄, X ⊆ Y → r X ≤ r Y
  r_submod : ∀ X Y, r (X ∪ Y) + r (X ∩ Y) ≤ r X + r Y

variable {α : Type*}

namespace RkMatroid

variable (M : RkMatroid α)

/-! ### Rank and closure -/

lemma r_insert_le (X : Finset α) (x : α) : M.r (insert x X) ≤ M.r X + 1 := by
  have h := M.r_submod {x} X
  have h1 : M.r {x} ≤ 1 := by simpa using M.r_le_card {x}
  rw [← Finset.insert_eq] at h
  omega

lemma r_le_insert (X : Finset α) (x : α) : M.r X ≤ M.r (insert x X) :=
  M.r_mono (Finset.subset_insert x X)

/-- Adding elements that individually do not raise the rank does not raise the rank. -/
lemma r_union_of_forall (X S : Finset α) (hS : ∀ s ∈ S, M.r (insert s X) = M.r X) :
    M.r (X ∪ S) = M.r X := by
  induction S using Finset.induction_on with
  | empty => simp
  | insert a S ha ih =>
    have ih' := ih (fun s hs => hS s (Finset.mem_insert_of_mem hs))
    have hA := hS a (Finset.mem_insert_self a S)
    have hsub := M.r_submod (X ∪ S) (insert a X)
    have hu : X ∪ S ∪ insert a X = X ∪ insert a S := by
      ext y; simp only [mem_union, mem_insert]; tauto
    have hi : X ⊆ (X ∪ S) ∩ insert a X := by
      intro y hy; simp [hy]
    have hmono := M.r_mono hi
    have hge := M.r_mono (Finset.subset_union_left : X ⊆ X ∪ insert a S)
    rw [hu] at hsub
    omega

/-- Closure: elements of the ground set whose addition does not raise the rank. -/
def cl (X : Finset α) : Finset α := M.E.filter (fun x => M.r (insert x X) = M.r X)

lemma mem_cl {X : Finset α} {x : α} : x ∈ M.cl X ↔ x ∈ M.E ∧ M.r (insert x X) = M.r X := by
  simp [cl]

lemma cl_subset_ground (X : Finset α) : M.cl X ⊆ M.E := Finset.filter_subset _ _

lemma subset_cl {X : Finset α} (hX : X ⊆ M.E) : X ⊆ M.cl X := by
  intro x hx
  rw [mem_cl]
  exact ⟨hX hx, by rw [Finset.insert_eq_of_mem hx]⟩

lemma r_cl {X : Finset α} (hX : X ⊆ M.E) : M.r (M.cl X) = M.r X := by
  have h := M.r_union_of_forall X (M.cl X) (fun s hs => ((M.mem_cl).1 hs).2)
  rw [Finset.union_eq_right.2 (M.subset_cl hX)] at h
  exact h

lemma cl_mono {X Y : Finset α} (hXY : X ⊆ Y) : M.cl X ⊆ M.cl Y := by
  intro x hx
  rw [mem_cl] at hx ⊢
  refine ⟨hx.1, le_antisymm ?_ (M.r_le_insert Y x)⟩
  have hsub := M.r_submod Y (insert x X)
  have hu : Y ∪ insert x X = insert x Y := by
    ext y; simp only [mem_union, mem_insert]
    constructor
    · rintro (h | h | h)
      · exact Or.inr h
      · exact Or.inl h
      · exact Or.inr (hXY h)
    · rintro (h | h)
      · exact Or.inr (Or.inl h)
      · exact Or.inl h
  have hi : X ⊆ Y ∩ insert x X := by
    intro y hy; simp [hXY hy, hy]
  have hmono := M.r_mono hi
  rw [hu] at hsub
  omega

/-! ### Flats -/

/-- `F` is a flat: a subset of the ground set such that adding any outside element raises the rank. -/
def IsFlat (F : Finset α) : Prop :=
  F ⊆ M.E ∧ ∀ x ∈ M.E, x ∉ F → M.r F < M.r (insert x F)

lemma cl_isFlat {X : Finset α} (hX : X ⊆ M.E) : M.IsFlat (M.cl X) := by
  refine ⟨M.cl_subset_ground X, fun y hy hyn => ?_⟩
  by_contra hcon
  have h1 : M.r (insert y (M.cl X)) = M.r (M.cl X) :=
    le_antisymm (not_lt.1 hcon) (M.r_le_insert _ y)
  have h2 : M.r (insert y X) ≤ M.r (insert y (M.cl X)) :=
    M.r_mono (Finset.insert_subset_insert y (M.subset_cl hX))
  have h3 := M.r_le_insert X y
  rw [M.r_cl hX] at h1
  apply hyn
  rw [mem_cl]
  exact ⟨hy, by omega⟩

variable {M} in
lemma IsFlat.cl_eq {F : Finset α} (hF : M.IsFlat F) : M.cl F = F := by
  apply Finset.Subset.antisymm _ (M.subset_cl hF.1)
  intro x hx
  rw [mem_cl] at hx
  by_contra hxF
  have := hF.2 x hx.1 hxF
  omega

variable {M} in
lemma IsFlat.eq_of_subset {F G : Finset α} (hF : M.IsFlat F) (hG : M.IsFlat G) (hFG : F ⊆ G)
    (hr : M.r G ≤ M.r F) : F = G := by
  apply Finset.Subset.antisymm hFG
  intro x hxG
  by_contra hxF
  have h1 := hF.2 x (hG.1 hxG) hxF
  have h2 : M.r (insert x F) ≤ M.r G := M.r_mono (Finset.insert_subset hxG hFG)
  omega

variable {M} in
/-- A flat `F` whose rank does not drop on removing `e` is the closure of `F.erase e`. -/
lemma IsFlat.cl_erase {F : Finset α} (hF : M.IsFlat F) (e : α) (hr : M.r (F.erase e) = M.r F) :
    M.cl (F.erase e) = F := by
  have hsub : F.erase e ⊆ M.E := (Finset.erase_subset e F).trans hF.1
  have h1 : M.cl (F.erase e) ⊆ F := by
    have := M.cl_mono (Finset.erase_subset e F)
    rwa [hF.cl_eq] at this
  exact (M.cl_isFlat hsub).eq_of_subset hF h1 (le_of_eq (by rw [M.r_cl hsub, hr]))

lemma r_erase_ge (X : Finset α) (e : α) : M.r X ≤ M.r (X.erase e) + 1 := by
  have h1 : X ⊆ insert e (X.erase e) := Finset.insert_erase_subset e X
  have := M.r_mono h1
  have := M.r_insert_le (X.erase e) e
  omega

/-! ### Deletion -/

/-- Deletion of an element: same rank function, smaller ground set. -/
def del (e : α) : RkMatroid α :=
  { E := M.E.erase e, r := M.r, r_le_card := M.r_le_card, r_mono := M.r_mono,
    r_submod := M.r_submod }

@[simp] lemma del_E (e : α) : (M.del e).E = M.E.erase e := rfl
@[simp] lemma del_r (e : α) : (M.del e).r = M.r := rfl

variable {M} in
/-- If `F` is a flat of `M`, then `F \ {e}` is a flat of `M \ e`. -/
lemma IsFlat.erase_isFlat_del {F : Finset α} (hF : M.IsFlat F) (e : α) :
    (M.del e).IsFlat (F.erase e) := by
  refine ⟨Finset.erase_subset_erase e hF.1, fun x hx hxn => ?_⟩
  simp only [del_E, mem_erase, del_r] at hx hxn ⊢
  have hxF : x ∉ F := fun h => hxn ⟨hx.1, h⟩
  have hsub : F.erase e ⊆ M.E := (Finset.erase_subset e F).trans hF.1
  have hncl : x ∉ M.cl (F.erase e) := by
    intro h
    have := M.cl_mono (Finset.erase_subset e F) h
    rw [hF.cl_eq] at this
    exact hxF this
  rw [mem_cl] at hncl
  have hle := M.r_le_insert (F.erase e) x
  have hne : M.r (insert x (F.erase e)) ≠ M.r (F.erase e) := fun h => hncl ⟨hx.2, h⟩
  omega

/-- Every flat of `M \ e` is obtained from its `M`-closure by removing `e`. -/
lemma isFlat_del_cl {G : Finset α} {e : α} (hG : (M.del e).IsFlat G) :
    M.IsFlat (M.cl G) ∧ (M.cl G).erase e = G ∧ M.r (M.cl G) = M.r G := by
  have hGE : G ⊆ M.E := hG.1.trans (Finset.erase_subset e M.E)
  have heG : e ∉ G := fun h => by
    have := hG.1 h
    simp at this
  refine ⟨M.cl_isFlat hGE, ?_, M.r_cl hGE⟩
  apply Finset.Subset.antisymm
  · intro y hy
    rw [mem_erase] at hy
    by_contra hyG
    have hyE : y ∈ M.E := M.cl_subset_ground G hy.2
    have h1 := hG.2 y (by simp [hy.1, hyE]) hyG
    have h2 := ((M.mem_cl).1 hy.2).2
    simp only [del_r] at h1
    omega
  · intro y hy
    rw [mem_erase]
    exact ⟨fun h => heG (h ▸ hy), M.subset_cl hGE hy⟩

/-! ### Flats of a given rank and the incidence count -/

/-- Flats of rank `k`. -/
def flatsOfRank (k : ℕ) : Finset (Finset α) :=
  M.E.powerset.filter (fun F => M.IsFlat F ∧ M.r F = k)

lemma mem_flatsOfRank {k : ℕ} {F : Finset α} :
    F ∈ M.flatsOfRank k ↔ M.IsFlat F ∧ M.r F = k := by
  unfold flatsOfRank
  rw [mem_filter, mem_powerset]
  exact ⟨fun h => h.2, fun h => ⟨h.1.1, h⟩⟩

/-- Lines: flats of rank 2. -/
def lines : Finset (Finset α) := M.flatsOfRank 2
/-- Planes: flats of rank 3. -/
def planes : Finset (Finset α) := M.flatsOfRank 3

lemma mem_lines {L : Finset α} : L ∈ M.lines ↔ M.IsFlat L ∧ M.r L = 2 := M.mem_flatsOfRank
lemma mem_planes {H : Finset α} : H ∈ M.planes ↔ M.IsFlat H ∧ M.r H = 3 := M.mem_flatsOfRank

/-- Number of pairs (line, plane) with the line contained in the plane. -/
def inc : ℕ := ((M.lines ×ˢ M.planes).filter (fun p => p.1 ⊆ p.2)).card

/-- The quantity ψ' = f - h - 2ℓ + 4. -/
def psi' : ℤ := (M.inc : ℤ) - M.planes.card - 2 * M.lines.card + 4

omit M in
/-- Counting incidences line by line. -/
lemma card_inc_filter (s t : Finset (Finset α)) :
    ((s ×ˢ t).filter (fun p => p.1 ⊆ p.2)).card = ∑ L ∈ s, (t.filter (fun H => L ⊆ H)).card := by
  simp only [Finset.card_filter, Finset.sum_product]

/-- Flats of rank `k` of `M \ e` correspond to flats `F` of rank `k` of `M` with `r(F \ e) = k`. -/
lemma card_flatsOfRank_del (e : α) (k : ℕ) :
    ((M.del e).flatsOfRank k).card = ((M.flatsOfRank k).filter (fun F => M.r (F.erase e) = k)).card := by
  symm
  refine Finset.card_bij (fun F _ => F.erase e) ?_ ?_ ?_
  · intro F hF
    rw [mem_filter, mem_flatsOfRank] at hF
    rw [mem_flatsOfRank]
    exact ⟨hF.1.1.erase_isFlat_del e, by simpa using hF.2⟩
  · intro F₁ h₁ F₂ h₂ heq
    rw [mem_filter, mem_flatsOfRank] at h₁ h₂
    rw [← h₁.1.1.cl_erase e (by rw [h₁.2, h₁.1.2]), ← h₂.1.1.cl_erase e (by rw [h₂.2, h₂.1.2]),
      heq]
  · intro G hG
    rw [mem_flatsOfRank] at hG
    obtain ⟨h1, h2, h3⟩ := M.isFlat_del_cl hG.1
    refine ⟨M.cl G, ?_, h2⟩
    rw [mem_filter, mem_flatsOfRank, h2, h3]
    simp only [del_r] at hG
    exact ⟨⟨h1, hG.2⟩, hG.2⟩

/-! ### Rank-4 specifics -/

/-- If the rank of `X ⊆ E` is less than the rank of `E`, some element raises the rank of `X`. -/
lemma exists_raise {X : Finset α} (hlt : M.r X < M.r M.E) :
    ∃ x ∈ M.E, M.r (insert x X) = M.r X + 1 := by
  by_contra hcon
  push_neg at hcon
  have hall : ∀ s ∈ M.E, M.r (insert s X) = M.r X := by
    intro s hs
    have h1 := M.r_insert_le X s
    have h2 := M.r_le_insert X s
    have h3 := hcon s hs
    omega
  have h := M.r_union_of_forall X M.E hall
  have h5 := M.r_mono (Finset.subset_union_right : M.E ⊆ X ∪ M.E)
  omega

/-- In a matroid of rank 4 every line lies in at least two planes. -/
lemma two_le_planes_through (h4 : M.r M.E = 4) {L : Finset α} (hL : L ∈ M.lines) :
    2 ≤ (M.planes.filter (fun H => L ⊆ H)).card := by
  rw [mem_lines] at hL
  obtain ⟨x, hxE, hx⟩ := M.exists_raise (X := L) (by rw [hL.2, h4]; norm_num)
  have hLx : insert x L ⊆ M.E := Finset.insert_subset hxE hL.1.1
  have hH₁flat := M.cl_isFlat hLx
  have hH₁r : M.r (M.cl (insert x L)) = 3 := by rw [M.r_cl hLx, hx, hL.2]
  obtain ⟨y, hyE, hy⟩ := M.exists_raise (X := M.cl (insert x L)) (by rw [hH₁r, h4]; norm_num)
  have hyH₁ : y ∉ M.cl (insert x L) := fun h => by rw [Finset.insert_eq_of_mem h] at hy; omega
  have hLy : insert y L ⊆ M.E := Finset.insert_subset hyE hL.1.1
  have hyr : M.r (insert y L) = 3 := by
    have h1 := M.r_insert_le L y
    have h2 := M.r_le_insert L y
    rcases Nat.lt_or_ge (M.r (insert y L)) 3 with h | h
    · exfalso
      have heq : M.r (insert y L) = M.r L := by omega
      have hycl : y ∈ M.cl L := (M.mem_cl).2 ⟨hyE, heq⟩
      exact hyH₁ (M.cl_mono (Finset.subset_insert x L) hycl)
    · omega
  have hH₂flat := M.cl_isFlat hLy
  have hH₂r : M.r (M.cl (insert y L)) = 3 := by rw [M.r_cl hLy, hyr]
  have hLH₁ : L ⊆ M.cl (insert x L) := (Finset.subset_insert x L).trans (M.subset_cl hLx)
  have hLH₂ : L ⊆ M.cl (insert y L) := (Finset.subset_insert y L).trans (M.subset_cl hLy)
  have hyH₂ : y ∈ M.cl (insert y L) := M.subset_cl hLy (Finset.mem_insert_self y L)
  have hne : M.cl (insert x L) ≠ M.cl (insert y L) := fun h => hyH₁ (h ▸ hyH₂)
  have m1 : M.cl (insert x L) ∈ M.planes.filter (fun H => L ⊆ H) := by
    rw [mem_filter, mem_planes]; exact ⟨⟨hH₁flat, hH₁r⟩, hLH₁⟩
  have m2 : M.cl (insert y L) ∈ M.planes.filter (fun H => L ⊆ H) := by
    rw [mem_filter, mem_planes]; exact ⟨⟨hH₂flat, hH₂r⟩, hLH₂⟩
  have := Finset.one_lt_card.2 ⟨_, m1, _, m2, hne⟩
  omega

/-- A sum of at least two over each line of `s`. -/
lemma two_mul_le_inc (h4 : M.r M.E = 4) (s : Finset (Finset α)) (hs : s ⊆ M.lines) :
    2 * s.card ≤ ((s ×ˢ M.planes).filter (fun p => p.1 ⊆ p.2)).card := by
  rw [card_inc_filter]
  calc 2 * s.card = ∑ L ∈ s, 2 := by rw [Finset.sum_const, smul_eq_mul, mul_comm]
    _ ≤ ∑ L ∈ s, (M.planes.filter (fun H => L ⊆ H)).card :=
        Finset.sum_le_sum (fun L hL => M.two_le_planes_through h4 (hs hL))

/-- General bound: in rank 4, `inc ≥ 2ℓ`. -/
lemma two_lines_le_inc (h4 : M.r M.E = 4) : 2 * M.lines.card ≤ M.inc :=
  M.two_mul_le_inc h4 M.lines (Finset.Subset.refl _)

/-- If `|E| ≤ 4` and `r(E) = 4`, the matroid is free and has at most 4 planes. -/
lemma planes_card_le_of_free (h4 : M.r M.E = 4) (hE : M.E.card ≤ 4) : M.planes.card ≤ 4 := by
  have hfree : ∀ X ⊆ M.E, M.r X = X.card := by
    intro X hX
    have hs := M.r_submod X (M.E \ X)
    have hu : X ∪ (M.E \ X) = M.E := Finset.union_sdiff_of_subset hX
    have h1 := M.r_le_card (M.E \ X)
    have h2 := M.r_le_card X
    have h3 : (M.E \ X).card = M.E.card - X.card := Finset.card_sdiff_of_subset hX
    have h4' : X.card ≤ M.E.card := Finset.card_le_card hX
    rw [hu] at hs
    omega
  have hsub : M.planes ⊆ M.E.powersetCard 3 := by
    intro H hH
    rw [mem_planes] at hH
    rw [Finset.mem_powersetCard]
    exact ⟨hH.1.1, by rw [← hfree H hH.1.1, hH.2]⟩
  calc M.planes.card ≤ (M.E.powersetCard 3).card := Finset.card_le_card hsub
    _ = M.E.card.choose 3 := Finset.card_powersetCard 3 M.E
    _ ≤ 4 := by
        have : M.E.card.choose 3 ≤ (4 : ℕ).choose 3 := Nat.choose_le_choose 3 hE
        simpa using this

/-- If every element is a coloop then `|E| ≤ r(E)`. -/
lemma card_le_rank_of_all_coloops (h : ∀ e ∈ M.E, M.r (M.E.erase e) < M.r M.E) :
    M.E.card ≤ M.r M.E := by
  have key : ∀ S ⊆ M.E, M.r (M.E \ S) + S.card ≤ M.r M.E := by
    intro S
    induction S using Finset.induction_on with
    | empty => intro _; simp
    | insert a T ha ih =>
      intro hS
      have haE : a ∈ M.E := hS (Finset.mem_insert_self a T)
      have hTE : T ⊆ M.E := (Finset.subset_insert a T).trans hS
      have ih' := ih hTE
      have hsub := M.r_submod (M.E \ T) (M.E.erase a)
      have hu : M.E \ T ∪ M.E.erase a = M.E := by
        ext y; simp only [mem_union, mem_sdiff, mem_erase]
        constructor
        · rintro (h | h)
          · exact h.1
          · exact h.2
        · intro hy
          by_cases hya : y = a
          · subst hya; exact Or.inl ⟨hy, ha⟩
          · exact Or.inr ⟨hya, hy⟩
      have hi : M.E \ T ∩ M.E.erase a = M.E \ insert a T := by
        ext y; simp only [mem_inter, mem_sdiff, mem_erase, mem_insert]; tauto
      rw [hu, hi] at hsub
      have hc := h a haE
      rw [Finset.card_insert_of_notMem ha]
      omega
  have := key M.E (Finset.Subset.refl _)
  rw [Finset.sdiff_self] at this
  omega

/-- **Key lemma.** For every matroid of rank 4, `0 ≤ inc - h - 2ℓ + 4`. -/
theorem psi'_nonneg : ∀ (n : ℕ) (M : RkMatroid α), M.E.card = n → M.r M.E = 4 → 0 ≤ M.psi' := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro M hn h4
    by_cases hsmall : n ≤ 4
    · -- free matroid on at most 4 elements
      have hp := M.planes_card_le_of_free h4 (by omega)
      have hi := M.two_lines_le_inc h4
      unfold psi'
      omega
    · -- there is an element which is not a coloop
      have hex : ∃ e ∈ M.E, ¬ M.r (M.E.erase e) < M.r M.E := by
        by_contra hcon
        push_neg at hcon
        have := M.card_le_rank_of_all_coloops hcon
        omega
      obtain ⟨e, heE, he⟩ := hex
      have hr' : (M.del e).r (M.del e).E = 4 := by
        simp only [del_r, del_E]
        have := M.r_mono (Finset.erase_subset e M.E)
        omega
      have hcard : (M.del e).E.card = n - 1 := by
        simp [Finset.card_erase_of_mem heE, hn]
      have ihd := ih (n - 1) (by omega) (M.del e) hcard hr'
      -- split lines and planes according to whether removing `e` keeps the rank
      set AL := M.lines.filter (fun L => M.r (L.erase e) = 2) with hAL
      set BL := M.lines.filter (fun L => ¬ M.r (L.erase e) = 2) with hBL
      set AH := M.planes.filter (fun H => M.r (H.erase e) = 3) with hAH
      set BH := M.planes.filter (fun H => ¬ M.r (H.erase e) = 3) with hBH
      have hlines : (M.del e).lines.card = AL.card := M.card_flatsOfRank_del e 2
      have hplanes : (M.del e).planes.card = AH.card := M.card_flatsOfRank_del e 3
      have hLsplit : M.lines.card = AL.card + BL.card :=
        (Finset.card_filter_add_card_filter_not _).symm
      have hHsplit : M.planes.card = AH.card + BH.card :=
        (Finset.card_filter_add_card_filter_not _).symm
      set S := (M.lines ×ˢ M.planes).filter (fun p => p.1 ⊆ p.2) with hS
      set S1 := (AL ×ˢ AH).filter (fun p => p.1 ⊆ p.2) with hS1
      set S2 := (BL ×ˢ M.planes).filter (fun p => p.1 ⊆ p.2) with hS2
      set S3 := (AL ×ˢ BH).filter (fun p => p.1 ⊆ p.2) with hS3
      -- incidences of `M \ e` correspond to incidences between `AL` and `AH`
      have hinc_del : (M.del e).inc = S1.card := by
        unfold inc
        symm
        refine Finset.card_bij (fun p _ => (p.1.erase e, p.2.erase e)) ?_ ?_ ?_
        · intro p hp
          simp only [hS1, hAL, hAH, mem_filter, mem_product, mem_lines, mem_planes] at hp
          obtain ⟨⟨⟨hL, hLr⟩, ⟨hH, hHr⟩⟩, hsub⟩ := hp
          simp only [mem_filter, mem_product, mem_lines, mem_planes, del_r]
          exact ⟨⟨⟨hL.1.erase_isFlat_del e, hLr⟩, ⟨hH.1.erase_isFlat_del e, hHr⟩⟩,
            Finset.erase_subset_erase e hsub⟩
        · intro p hp q hq heq
          simp only [hS1, hAL, hAH, mem_filter, mem_product, mem_lines, mem_planes] at hp hq
          simp only [Prod.mk.injEq] at heq
          obtain ⟨⟨⟨hpL, hpLr⟩, ⟨hpH, hpHr⟩⟩, _⟩ := hp
          obtain ⟨⟨⟨hqL, hqLr⟩, ⟨hqH, hqHr⟩⟩, _⟩ := hq
          have e1 := hpL.1.cl_erase e (by rw [hpLr, hpL.2])
          have e2 := hqL.1.cl_erase e (by rw [hqLr, hqL.2])
          have e3 := hpH.1.cl_erase e (by rw [hpHr, hpH.2])
          have e4 := hqH.1.cl_erase e (by rw [hqHr, hqH.2])
          rw [heq.1] at e1
          rw [heq.2] at e3
          exact Prod.ext (e1.symm.trans e2) (e3.symm.trans e4)
        · intro q hq
          simp only [mem_filter, mem_product, mem_lines, mem_planes, del_r] at hq
          obtain ⟨⟨hG, hK⟩, hGK⟩ := hq
          obtain ⟨g1, g2, g3⟩ := M.isFlat_del_cl hG.1
          obtain ⟨k1, k2, k3⟩ := M.isFlat_del_cl hK.1
          refine ⟨(M.cl q.1, M.cl q.2), ?_, ?_⟩
          · simp only [hS1, hAL, hAH, mem_filter, mem_product, mem_lines, mem_planes]
            exact ⟨⟨⟨⟨g1, by rw [g3, hG.2]⟩, by rw [g2, hG.2]⟩,
              ⟨⟨k1, by rw [k3, hK.2]⟩, by rw [k2, hK.2]⟩⟩, M.cl_mono hGK⟩
          · simp [g2, k2]
      -- every line of `BL` lies in at least two planes
      have hS2card : 2 * BL.card ≤ S2.card :=
        M.two_mul_le_inc h4 BL (Finset.filter_subset _ _)
      -- every plane of `BH` contains a line of `AL`, namely `H \ e`
      have hS3card : BH.card ≤ S3.card := by
        refine Finset.card_le_card_of_injOn (fun H => (H.erase e, H)) ?_ ?_
        · intro H hH
          simp only [hBH, mem_coe, mem_filter, mem_planes] at hH
          obtain ⟨hHp, hHr⟩ := hH
          have hle := M.r_erase_ge H e
          have hge := M.r_mono (Finset.erase_subset e H)
          have hr2 : M.r (H.erase e) = 2 := by omega
          have heH : e ∈ H := by
            by_contra h
            rw [Finset.erase_eq_of_notMem h] at hr2
            omega
          have hsubE : H.erase e ⊆ M.E := (Finset.erase_subset e H).trans hHp.1.1
          have hcl : M.cl (H.erase e) = H.erase e := by
            apply Finset.Subset.antisymm _ (M.subset_cl hsubE)
            intro y hy
            have hyH : y ∈ H := by
              have := M.cl_mono (Finset.erase_subset e H) hy
              rwa [hHp.1.cl_eq] at this
            rw [mem_erase]
            refine ⟨fun hye => ?_, hyH⟩
            subst hye
            have := ((M.mem_cl).1 hy).2
            rw [Finset.insert_erase heH] at this
            omega
          have hflat : M.IsFlat (H.erase e) := by
            rw [← hcl]
            exact M.cl_isFlat hsubE
          simp only [hS3, hAL, hBH, mem_coe, mem_filter, mem_product, mem_lines, mem_planes]
          refine ⟨⟨⟨⟨hflat, hr2⟩, ?_⟩, ⟨hHp, hHr⟩⟩, Finset.erase_subset e H⟩
          rw [Finset.erase_idem]; exact hr2
        · intro H₁ _ H₂ _ h
          simp only [Prod.mk.injEq] at h
          exact h.2
      -- `S1`, `S2`, `S3` are disjoint subsets of `S`
      have hsubS : S1 ∪ S2 ∪ S3 ⊆ S := by
        intro p hp
        simp only [hS, hS1, hS2, hS3, hAL, hAH, hBL, hBH, mem_union, mem_filter,
          mem_product] at hp ⊢
        rcases hp with (h | h) | h
        · exact ⟨⟨h.1.1.1, h.1.2.1⟩, h.2⟩
        · exact ⟨⟨h.1.1.1, h.1.2⟩, h.2⟩
        · exact ⟨⟨h.1.1.1, h.1.2.1⟩, h.2⟩
      have hd12 : Disjoint S1 S2 := by
        rw [Finset.disjoint_left]
        intro p h1 h2
        simp only [hS1, hS2, hAL, hBL, mem_filter, mem_product] at h1 h2
        exact h2.1.1.2 h1.1.1.2
      have hd13 : Disjoint S1 S3 := by
        rw [Finset.disjoint_left]
        intro p h1 h3
        simp only [hS1, hS3, hAH, hBH, mem_filter, mem_product] at h1 h3
        exact h3.1.2.2 h1.1.2.2
      have hd23 : Disjoint S2 S3 := by
        rw [Finset.disjoint_left]
        intro p h2 h3
        simp only [hS2, hS3, hAL, hBL, mem_filter, mem_product] at h2 h3
        exact h2.1.1.2 h3.1.1.2
      have hcardS : S1.card + S2.card + S3.card ≤ S.card := by
        have h := Finset.card_le_card hsubS
        rw [Finset.card_union_of_disjoint (Finset.disjoint_union_left.2 ⟨hd13, hd23⟩),
          Finset.card_union_of_disjoint hd12] at h
        exact h
      have hincM : M.inc = S.card := rfl
      unfold psi' at ihd ⊢
      omega

/-! ### Lines versus points: de Bruijn–Erdős for the truncation -/

/-- A simple matroid: all sets of size at most 2 are independent. -/
def Simple : Prop := ∀ X ⊆ M.E, X.card ≤ 2 → M.r X = X.card

/-- Points of `M` as a type. -/
abbrev Pts : Type _ := {x // x ∈ M.E}
/-- Lines of `M` as a type. -/
abbrev Lns : Type _ := {L // L ∈ M.lines}

instance : Membership M.Pts M.Lns := ⟨fun l p => p.1 ∈ l.1⟩

lemma pair_subset {p q : α} (hp : p ∈ M.E) (hq : q ∈ M.E) : ({p, q} : Finset α) ⊆ M.E := by
  intro x hx
  simp only [mem_insert, mem_singleton] at hx
  rcases hx with rfl | rfl <;> assumption

/-- In a simple matroid of rank 4 there are at least as many lines as points. -/
theorem card_le_lines (hs : M.Simple) (h4 : M.r M.E = 4) : M.E.card ≤ M.lines.card := by
  -- the line through two distinct points
  have hpair : ∀ p ∈ M.E, ∀ q ∈ M.E, p ≠ q → M.cl {p, q} ∈ M.lines := by
    intro p hp q hq hpq
    have hsub := M.pair_subset hp hq
    rw [mem_lines]
    refine ⟨M.cl_isFlat hsub, ?_⟩
    rw [M.r_cl hsub, hs _ hsub (by rw [Finset.card_pair hpq])]
    exact Finset.card_pair hpq
  -- a line is determined by any two of its points
  have huniq : ∀ L ∈ M.lines, ∀ p ∈ L, ∀ q ∈ L, p ≠ q → M.cl {p, q} = L := by
    intro L hL p hp q hq hpq
    have hmem := hpair p ((M.mem_lines.1 hL).1.1 hp) q ((M.mem_lines.1 hL).1.1 hq) hpq
    rw [mem_lines] at hL hmem
    have hsub : ({p, q} : Finset α) ⊆ L := by
      intro x hx; simp only [mem_insert, mem_singleton] at hx; rcases hx with rfl | rfl <;> assumption
    have hc : M.cl {p, q} ⊆ L := by
      have := M.cl_mono hsub
      rwa [hL.1.cl_eq] at this
    exact hmem.1.eq_of_subset hL.1 hc (by rw [hL.2, hmem.2])
  have hmemdef : ∀ (p : M.Pts) (l : M.Lns), (p ∈ l) ↔ p.1 ∈ l.1 := fun _ _ => Iff.rfl
  have : Configuration.HasLines M.Pts M.Lns :=
    { exists_point := by
        intro l
        have hl := (M.mem_lines).1 l.2
        by_contra hcon
        push_neg at hcon
        have hsub : M.E ⊆ l.1 := fun x hx => (hmemdef ⟨x, hx⟩ l).1 (hcon ⟨x, hx⟩)
        have := M.r_mono hsub
        omega
      exists_line := by
        intro p
        have hcardE : 4 ≤ M.E.card := h4 ▸ M.r_le_card M.E
        obtain ⟨q, hqE, hqp⟩ : ∃ q ∈ M.E, q ≠ p.1 := by
          by_contra hcon
          push_neg at hcon
          have hsub : M.E ⊆ {p.1} := fun x hx => by simp [hcon x hx]
          have := Finset.card_le_card hsub
          rw [Finset.card_singleton] at this
          omega
        have hL1 := (M.mem_lines).1 (hpair p.1 p.2 q hqE (Ne.symm hqp))
        obtain ⟨s, hsE, hs'⟩ := M.exists_raise (X := M.cl {p.1, q}) (by rw [hL1.2, h4]; norm_num)
        have hsL1 : s ∉ M.cl {p.1, q} := fun h => by
          rw [Finset.insert_eq_of_mem h] at hs'; omega
        have hq_in1 : q ∈ M.cl {p.1, q} := M.subset_cl (M.pair_subset p.2 hqE) (by simp)
        have hsq : s ≠ q := by
          rintro rfl
          exact hsL1 hq_in1
        have hqs := hpair q hqE s hsE (Ne.symm hsq)
        refine ⟨⟨M.cl {q, s}, hqs⟩, ?_⟩
        intro hpin
        rw [hmemdef] at hpin
        have hq_in : q ∈ M.cl {q, s} := M.subset_cl (M.pair_subset hqE hsE) (by simp)
        have hs_in : s ∈ M.cl {q, s} := M.subset_cl (M.pair_subset hqE hsE) (by simp)
        have e1 := huniq _ hqs p.1 hpin q hq_in (Ne.symm hqp)
        apply hsL1
        rw [e1]
        exact hs_in
      eq_or_eq := by
        intro p₁ p₂ l₁ l₂ h11 h21 h12 h22
        by_cases hp : p₁ = p₂
        · exact Or.inl hp
        · right
          rw [hmemdef] at h11 h21 h12 h22
          have hne : p₁.1 ≠ p₂.1 := fun h => hp (Subtype.ext h)
          apply Subtype.ext
          rw [← huniq l₁.1 l₁.2 p₁.1 h11 p₂.1 h21 hne, huniq l₂.1 l₂.2 p₁.1 h12 p₂.1 h22 hne]
      mkLine := fun {p₁ p₂} h => ⟨M.cl {p₁.1, p₂.1},
        hpair p₁.1 p₁.2 p₂.1 p₂.2 (fun h' => h (Subtype.ext h'))⟩
      mkLine_ax := by
        intro p₁ p₂ h
        have hsub := M.pair_subset p₁.2 p₂.2
        exact ⟨(hmemdef _ _).2 (M.subset_cl hsub (by simp)),
          (hmemdef _ _).2 (M.subset_cl hsub (by simp))⟩ }
  have h := Configuration.HasLines.card_le M.Pts M.Lns
  rwa [Fintype.card_coe, Fintype.card_coe] at h

/-! ### Log-concavity in rank 4 -/

/-- **Rank-4 log-concavity**, given the Kazhdan–Lusztig–Stanley coefficient identities.
For a simple matroid of rank 4 with inverse Z-polynomial `a₀ + a₁t + a₂t² + a₁t³ + a₀t⁴`,
the identities `a₁ - a₀ = f - h - ℓ + 1` and `a₂ - a₁ = ℓ - n` hold (see the accompanying note);
from them, the sequence is log-concave and all coefficients are positive. -/
theorem logConcave_rank4 (hs : M.Simple) (h4 : M.r M.E = 4) (a₀ a₁ a₂ : ℤ) (h0 : 0 < a₀)
    (hD : a₁ - a₀ = (M.inc : ℤ) - M.planes.card - M.lines.card + 1)
    (hE : a₂ - a₁ = (M.lines.card : ℤ) - M.E.card) :
    0 < a₁ ∧ 0 < a₂ ∧ a₀ * a₂ < a₁ ^ 2 ∧ a₁ * a₁ ≤ a₂ ^ 2 := by
  have hpsi := psi'_nonneg M.E.card M rfl h4
  have hDE : (M.E.card : ℤ) ≤ M.lines.card := by exact_mod_cast M.card_le_lines hs h4
  have hn : (4 : ℤ) ≤ M.E.card := by exact_mod_cast (h4 ▸ M.r_le_card M.E)
  unfold psi' at hpsi
  have hEnn : 0 ≤ a₂ - a₁ := by rw [hE]; linarith
  have hgap : 1 ≤ (a₁ - a₀) - (a₂ - a₁) := by rw [hD, hE]; linarith
  have ha1 : 0 < a₁ := by linarith
  have ha2 : 0 < a₂ := by linarith
  have key : a₁ ^ 2 - a₀ * a₂ = a₁ * ((a₁ - a₀) - (a₂ - a₁)) + (a₁ - a₀) * (a₂ - a₁) := by ring
  have hDnn : 0 ≤ a₁ - a₀ := by linarith
  refine ⟨ha1, ha2, ?_, ?_⟩
  · nlinarith [mul_le_mul_of_nonneg_left hgap ha1.le, mul_nonneg hDnn hEnn]
  · nlinarith

end RkMatroid

end

end GRX
