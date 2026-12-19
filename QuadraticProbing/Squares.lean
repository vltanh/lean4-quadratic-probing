module

public import QuadraticProbing.Defs
import Mathlib.Algebra.Field.ZMod
import Mathlib.Algebra.Ring.Commute
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Data.Nat.Prime.Infinite

/-! # Reachable offsets for square probing -/

public section

namespace QuadraticProbing

open Finset

/-- Section 1.2. Each nonzero square modulo an odd prime has opposite roots.
Zero has a single root. -/
theorem prime_squares (p : ℕ) [NeZero p] (hp : p.Prime) (h : 2 < p) :
    2 * (squareImage p).card = p + 1 := by
  let : Fact p.Prime := ⟨hp⟩
  let roots (y : ZMod p) := univ.filter (fun x : ZMod p => x ^ 2 = y)
  have h0 : 0 ∈ squareImage p := mem_image.mpr ⟨0, mem_univ _, by simp⟩
  have hz : roots 0 = {0} := by ext; simp [roots]
  have hr : ∀ y ∈ (squareImage p).erase 0, (roots y).card = 2 := by
    intro y hy
    obtain ⟨hy0, hy⟩ := mem_erase.mp hy
    obtain ⟨x, _, rfl⟩ := mem_image.mp hy
    have hx : x ≠ 0 := by rintro rfl; simp at hy0
    have he : roots (x ^ 2) = {x, -x} := by
      ext
      simp [roots, sq_eq_sq_iff_eq_or_eq_neg]
    rw [he, card_pair (ZMod.ne_neg_self (hp.odd_of_ne_two h.ne') hx)]
  have hsum : p = ∑ y ∈ squareImage p, (roots y).card := by
    simpa only [squareImage, roots, card_univ, ZMod.card] using
      card_eq_sum_card_image (fun x : ZMod p => x ^ 2) univ
  rw [← sum_erase_add _ _ h0, sum_congr rfl hr, sum_const, smul_eq_mul, hz, card_singleton] at hsum
  have := card_erase_add_one h0
  omega

/-- Section 1.4. For coprime moduli, the Chinese remainder map identifies
the image of squaring with the product of the images. -/
theorem squareImage_mul {m n : ℕ} [NeZero m] [NeZero n] (h : m.Coprime n) :
    (squareImage (m * n)).card = (squareImage m).card * (squareImage n).card := by
  let e := ZMod.chineseRemainder h
  rw [← card_product]
  refine card_bijective e e.bijective ?_
  intro z
  simp only [squareImage, mem_product, mem_image, mem_univ, true_and]
  constructor
  · rintro ⟨x, rfl⟩
    rw [map_pow]
    exact ⟨⟨(e x).1, rfl⟩, ⟨(e x).2, rfl⟩⟩
  · rintro ⟨⟨x, hx⟩, ⟨y, hy⟩⟩
    refine ⟨e.symm (x, y), e.injective ?_⟩
    rw [map_pow, e.apply_symm_apply, Prod.pow_mk, hx, hy]

/-- Section 1.4. The reciprocal density of square offsets is unbounded
on composite moduli. Each fresh odd prime multiplies the density by at most
two thirds, so the reciprocal density grows by at least one half. -/
theorem sparse_squares (b : ℕ) :
    ∃ (n : ℕ) (_ : NeZero n), ¬ n.Prime ∧ 1 < n ∧ b * (squareImage n).card ≤ n := by
  have aux (k : ℕ) :
      ∃ (n : ℕ) (_ : NeZero n), ¬ n.Prime ∧ 1 < n ∧
        (k + 2) * (squareImage n).card ≤ 2 * n := by
    induction k with
    | zero =>
      refine ⟨15, inferInstance, by decide, by decide, Nat.mul_le_mul_left 2 ?_⟩
      exact (card_le_univ _).trans_eq (ZMod.card 15)
    | succ k ih =>
      obtain ⟨n, hn, _, hn1, hd⟩ := ih
      obtain ⟨p, hnp, hp⟩ := Nat.exists_infinite_primes (n + 1)
      let : NeZero p := ⟨hp.ne_zero⟩
      have hcop := (hp.coprime_iff_not_dvd.mpr (Nat.not_dvd_of_pos_of_lt (by omega) hnp)).symm
      have hs := prime_squares p hp (by omega)
      have hp' : 3 * (squareImage p).card ≤ 2 * p := by omega
      have hstep : (k + 3) * (squareImage p).card ≤ (k + 2) * p := by
        have h1 := Nat.mul_le_mul_right (squareImage p).card
          (show 2 * (k + 3) ≤ 3 * (k + 2) by omega)
        have h2 := Nat.mul_le_mul_left (k + 2) hp'
        rw [Nat.mul_assoc, Nat.mul_comm 3, Nat.mul_assoc] at h1
        rw [Nat.mul_left_comm _ 2] at h2
        omega
      refine ⟨n * p, inferInstance, Nat.not_prime_mul hn1.ne' hp.ne_one,
        hn1.trans_le (Nat.le_mul_of_pos_right n hp.pos), ?_⟩
      rw [squareImage_mul hcop, Nat.mul_left_comm, ← Nat.mul_assoc 2]
      exact (Nat.mul_le_mul_left _ hstep).trans (by
        rw [← Nat.mul_assoc, Nat.mul_comm _ (k + 2)]
        exact Nat.mul_le_mul_right p hd)
  obtain ⟨n, hn, hnp, hn1, hd⟩ := aux (2 * b)
  refine ⟨n, hn, hnp, hn1, ?_⟩
  rw [Nat.add_mul, Nat.mul_assoc] at hd
  omega

end QuadraticProbing
