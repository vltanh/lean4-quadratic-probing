module

public import QuadraticProbing.Cost
public import QuadraticProbing.Coverage
import Mathlib.Algebra.BigOperators.Ring.Finset

/-! # From one layout to independent uniform homes -/

public section

namespace QuadraticProbing

open Finset

/-- Triangular coverage makes the completion scan unreachable. -/
theorem triangular_completion (k : ℕ) (F : Finset (ZMod (2 ^ k))) (hF : F.Nonempty)
    (h : ZMod (2 ^ k)) :
    cost (fun i : ℕ => ↑(i * (i + 1) / 2)) F h ≤ 2 ^ k := by
  obtain ⟨x, hx⟩ := hF
  obtain ⟨i, hi⟩ := (triangular_bijective k).surjective (x - h)
  dsimp only at hi
  have hit : h + (↑(i.val * (i.val + 1) / 2) : ZMod (2 ^ k)) ∈ F := by
    rw [hi, add_comm, sub_add_cancel]
    exact hx
  refine (cost_le_of_hit _ F h i.val (by omega) ?_).trans i.isLt
  rwa [offset, ite_eq_left i.isLt]

variable {n : ℕ} [NeZero n]

/-- The slot erased by a successful insertion belongs to the current free set. -/
theorem fill_card (p : ℕ → ZMod n) (F : Finset (ZMod n)) (hF : F.Nonempty) (h : ZMod n) :
    (fill p F h).card = F.card - 1 := by
  have hc := completion p F hF h
  apply card_erase_of_mem
  let hits := (range (2 * n)).filter (fun i => h + offset p i ∈ F)
  let i := (insert (2 * n) hits).min' (insert_nonempty _ _)
  change i + 1 ≤ 2 * n at hc
  have hi : i ∈ insert (2 * n) hits := min'_mem _ _
  exact (mem_filter.mp ((mem_insert.mp hi).resolve_left (by omega))).2

/-- The number of holes after t insertions is independent of the home sequence. -/
theorem remaining_card (p : ℕ → ZMod n) {t : ℕ} (homes : Fin t → ZMod n) (ht : t ≤ n) :
    (remaining p homes).card = n - t := by
  have aux (l : List (ZMod n)) (F : Finset (ZMod n)) (hl : l.length ≤ F.card) :
      (l.foldl (fill p) F).card = F.card - l.length := by
    induction l generalizing F with
    | nil => simp
    | cons h l ih =>
      rw [List.length_cons] at hl
      have hF : F.Nonempty := card_pos.mp (by omega)
      rw [List.foldl_cons, ih _ (by rw [fill_card p F hF]; omega), fill_card p F hF,
        List.length_cons]
      omega
  simpa only [remaining, List.length_ofFn, card_univ, ZMod.card] using
    aux (List.ofFn homes) univ (by simpa only [List.length_ofFn, card_univ, ZMod.card] using ht)

/-- **Theorem 1.1** (lower inequality). Sum the fixed-layout lower bound
over the equally likely sequences of independent uniform homes. -/
theorem history_lower (p : ℕ → ZMod n) (m : ℕ) (hm : 0 < m) (hmn : m ≤ n) :
    n ^ (n - m) * n ^ 2 ≤ 4 * m * ∑ homes : Fin (n - m) → ZMod n,
      ∑ h, cost p (remaining p homes) h := by
  calc
    _ = ∑ _homes : Fin (n - m) → ZMod n, n ^ 2 := by
      rw [sum_const, card_univ, Fintype.card_fun, Fintype.card_fin, ZMod.card, smul_eq_mul]
    _ ≤ _ := by
      rw [mul_sum]
      apply sum_le_sum
      intro homes _
      have hc := remaining_card p homes (Nat.sub_le n m)
      rw [Nat.sub_sub_self hmn] at hc
      have h := mean_lower p (remaining p homes) (card_pos.mp (by rwa [hc]))
      rwa [hc] at h

end QuadraticProbing
