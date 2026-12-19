module

public import QuadraticProbing.Defs
import QuadraticProbing.Squares
import Mathlib.Tactic.Ring

/-! # Probe costs for a fixed layout

A hole and an offset identify a unique home. Counting such pairs bounds
the number of cheap searches even for sequences with repeated addresses.
-/

public section

namespace QuadraticProbing

open Finset

variable {n : ℕ} [NeZero n]

omit [NeZero n] in
/-- A successful probe at index i gives a cost of at most i + 1. -/
theorem cost_le_of_hit (p : ℕ → ZMod n) (F : Finset (ZMod n)) (h : ZMod n)
    (i : ℕ) (hi : i < 2 * n) (hit : h + offset p i ∈ F) : cost p F h ≤ i + 1 := by
  unfold cost
  exact Nat.succ_le_succ (min'_le _ _ (mem_insert_of_mem (mem_filter.mpr ⟨mem_range.mpr hi, hit⟩)))

/-- The scan reaches every slot by its distance from the home. -/
theorem completion (p : ℕ → ZMod n) (F : Finset (ZMod n)) (hF : F.Nonempty) (h : ZMod n) :
    cost p F h ≤ 2 * n := by
  obtain ⟨x, hx⟩ := hF
  have hi : n + (x - h).val < 2 * n := by have := (x - h).val_lt; omega
  refine (cost_le_of_hit p F h _ hi ?_).trans hi
  simpa [offset, add_comm h] using hx

omit [NeZero n] in
/-- The cost of a search completed by time k witnesses a hit in that prefix. -/
theorem hit_of_cost_le (p : ℕ → ZMod n) (F : Finset (ZMod n)) (h : ZMod n)
    {k : ℕ} (hk : k ≤ n) (hc : cost p F h ≤ k) : ∃ i < k, h + p i ∈ F := by
  let hits := (range (2 * n)).filter (fun i => h + offset p i ∈ F)
  let i := (insert (2 * n) hits).min' (insert_nonempty _ _)
  change i + 1 ≤ k at hc
  have hi : i ∈ insert (2 * n) hits := min'_mem _ _
  have hit := (mem_filter.mp ((mem_insert.mp hi).resolve_left (by omega))).2
  refine ⟨i, hc, ?_⟩
  rwa [offset, ite_eq_left (show i < n by omega)] at hit

/-- A prefix drawn from S can reach a hole only from a home of the form x - s
with x a hole and s in S. -/
theorem fast_homes_image (p : ℕ → ZMod n) (F S : Finset (ZMod n)) {k : ℕ}
    (hk : k ≤ n) (hS : ∀ i < k, p i ∈ S) :
    (univ.filter (fun h => cost p F h ≤ k)).card ≤ S.card * F.card := by
  let pairs := S ×ˢ F
  refine (card_le_card (t := pairs.image (fun z => z.2 - z.1)) ?_).trans
    (card_image_le.trans (card_product S F).le)
  intro h hh
  obtain ⟨i, hi, hit⟩ := hit_of_cost_le p F h hk (mem_filter.mp hh).2
  exact mem_image.mpr ⟨(p i, h + p i), mem_product.mpr ⟨hS i hi, hit⟩, add_sub_cancel_right _ _⟩

/-- The union bound for the first k probes, counting homes. -/
theorem fast_homes (p : ℕ → ZMod n) (F : Finset (ZMod n)) (k : ℕ) (hk : k ≤ n) :
    (univ.filter (fun h => cost p F h ≤ k)).card ≤ k * F.card := by
  refine (fast_homes_image p F ((range k).image p) hk
    (fun i hi => mem_image_of_mem _ (mem_range.mpr hi))).trans ?_
  exact Nat.mul_le_mul_right _ (card_image_le.trans (card_range k).le)

/-- If at most half the homes hit within k probes, sum the first k + 1
tail contributions for every home that misses. -/
theorem sum_of_misses (p : ℕ → ZMod n) (F : Finset (ZMod n)) (k : ℕ)
    (hf : 2 * (univ.filter (fun h => cost p F h ≤ k)).card ≤ n) :
    n * (k + 1) ≤ 2 * ∑ h, cost p F h := by
  let A := univ.filter (fun h => cost p F h ≤ k)
  have ha : n ≤ 2 * Aᶜ.card := by
    rw [card_compl, ZMod.card]
    change 2 * A.card ≤ n at hf
    omega
  have hb : Aᶜ.card * (k + 1) ≤ ∑ h, cost p F h := by
    calc
      _ = ∑ _h ∈ Aᶜ, (k + 1) := by rw [sum_const, smul_eq_mul]
      _ ≤ ∑ h ∈ Aᶜ, cost p F h := by
        apply sum_le_sum
        intro h hh
        simpa [A] using hh
      _ ≤ _ := sum_le_sum_of_subset (subset_univ _)
  exact (Nat.mul_le_mul_right _ ha).trans (by rw [mul_assoc]; exact Nat.mul_le_mul_left 2 hb)

/-- Theorem 1.1, lower bound for a uniform fresh home after conditioning on the table. -/
theorem mean_lower (p : ℕ → ZMod n) (F : Finset (ZMod n)) (hF : F.Nonempty) :
    n ^ 2 ≤ 4 * F.card * ∑ h, cost p F h := by
  let k := n / (2 * F.card)
  have hf : 2 * (univ.filter (fun h => cost p F h ≤ k)).card ≤ n := by
    refine (Nat.mul_le_mul_left 2 (fast_homes p F k (Nat.div_le_self _ _))).trans ?_
    rw [mul_left_comm]
    exact Nat.div_mul_le_self _ _
  have hk : n < 2 * F.card * (k + 1) :=
    Nat.lt_mul_div_succ n (Nat.mul_pos (by decide) (card_pos.mpr hF))
  calc
    n ^ 2 ≤ n * (2 * F.card * (k + 1)) := by rw [sq]; exact Nat.mul_le_mul_left n hk.le
    _ = 2 * F.card * (n * (k + 1)) := by ring
    _ ≤ 2 * F.card * (2 * ∑ h, cost p F h) := Nat.mul_le_mul_left _ (sum_of_misses p F k hf)
    _ = _ := by ring

/-- Representatives 0 through n - 1 enumerate all residues before squaring. -/
theorem squareImage_eq_prefix :
    squareImage n = (range n).image (fun i : ℕ => (i : ZMod n) ^ 2) := by
  ext y
  constructor
  · intro hy
    obtain ⟨x, _, rfl⟩ := mem_image.mp hy
    exact mem_image.mpr ⟨x.val, mem_range.mpr x.val_lt, by rw [ZMod.natCast_zmod_val]⟩
  · intro hy
    obtain ⟨i, _, rfl⟩ := mem_image.mp hy
    exact mem_image.mpr ⟨(i : ZMod n), mem_univ _, rfl⟩

/-- Section 1.4. At least half of the homes require the scan when the
product of the number of holes and the square density is at most one half. -/
theorem square_lower (F : Finset (ZMod n))
    (hd : 2 * F.card * (squareImage n).card ≤ n) :
    n ^ 2 ≤ 2 * ∑ h, cost (fun i => (i : ZMod n) ^ 2) F h := by
  let p := fun i : ℕ => (i : ZMod n) ^ 2
  have hs : ∀ i < n, p i ∈ squareImage n := by
    rw [squareImage_eq_prefix]
    exact fun i hi => mem_image_of_mem _ (mem_range.mpr hi)
  have hf : 2 * (univ.filter (fun h => cost p F h ≤ n)).card ≤ n := by
    refine (Nat.mul_le_mul_left 2 (fast_homes_image p F _ le_rfl hs)).trans ?_
    rwa [mul_comm (squareImage n).card, ← mul_assoc]
  have h := sum_of_misses p F n hf
  rw [sq]
  exact (Nat.mul_le_mul_left n (Nat.le_succ n)).trans h

/-- Section 1.4. On a composite modulus with sufficiently sparse square
residues, every layout with 2b + 1 holes has normalized cost greater than b. -/
theorem composite_obstruction (b : ℕ) :
    ∃ (n : ℕ) (_ : NeZero n) (m : ℕ), ¬ n.Prime ∧ 1 < n ∧ 0 < m ∧ m ≤ n ∧
      ∀ F : Finset (ZMod n), F.card = m →
        b * n ^ 2 < m * ∑ h, cost (fun i => (i : ZMod n) ^ 2) F h := by
  let m := 2 * b + 1
  obtain ⟨n, hn, hnp, hn1, hd⟩ := sparse_squares (2 * m)
  have hs : 0 < (squareImage n).card :=
    card_pos.mpr (univ_nonempty.image _)
  have hm : m ≤ n := le_trans (by omega : m ≤ 2 * m)
    ((Nat.le_mul_of_pos_right _ hs).trans hd)
  refine ⟨n, hn, m, hnp, hn1, Nat.succ_pos _, hm, ?_⟩
  intro F hF
  have h := square_lower F (by rwa [hF])
  let s := ∑ h, cost (fun i => (i : ZMod n) ^ 2) F h
  change n ^ 2 ≤ 2 * s at h
  have hs' : 0 < s := by have := Nat.pow_pos (show 0 < n by omega) (n := 2); omega
  calc
    b * n ^ 2 ≤ b * (2 * s) := Nat.mul_le_mul_left _ h
    _ = 2 * b * s := by ring
    _ < m * s := Nat.mul_lt_mul_of_pos_right (Nat.lt_succ_self _) hs'

end QuadraticProbing
