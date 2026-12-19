module

public import QuadraticProbing.Defs

/-! # Distinct quadratic offsets in Section 1 -/

public section

namespace QuadraticProbing

/-- The triangular offsets visit every slot of a power-of-two table exactly once. -/
theorem triangular_bijective (k : ℕ) :
    Function.Bijective (fun i : Fin (2 ^ k) => ((i.val * (i.val + 1) / 2 : ℕ) : ZMod (2 ^ k))) := by
  refine (Fintype.bijective_iff_injective_and_card _).mpr
    ⟨Function.Injective.of_lt_imp_ne ?_, by rw [Fintype.card_fin, ZMod.card]⟩
  intro i j hij heq
  have h := ((ZMod.natCast_eq_natCast_iff _ _ _).mp heq).mul_left' 2
  rw [Nat.mul_div_cancel' (Nat.two_dvd_mul_add_one i.val),
      Nat.mul_div_cancel' (Nat.two_dvd_mul_add_one j.val), ← pow_succ'] at h
  have factor :
      j.val * (j.val + 1) - i.val * (i.val + 1) =
        (j.val + i.val + 1) * (j.val - i.val) := by
    have hsq := Nat.pow_le_pow_left (show i.val ≤ j.val from hij.le) 2
    rw [Nat.add_mul, one_mul, ← Nat.sq_sub_sq, Nat.mul_succ, Nat.mul_succ,
        ← pow_two, ← pow_two]
    omega
  have hd := h.dvd'
  rw [factor] at hd
  have ho : Odd (j.val + i.val + 1) ∨ Odd (j.val - i.val) := by
    simp only [Nat.odd_iff]
    omega
  rcases ho with ho | ho
  · have hdiv := (ho.coprime_two_left.pow_left (k + 1)).dvd_of_dvd_mul_left hd
    rw [pow_succ'] at hdiv
    exact Nat.not_dvd_of_pos_of_lt (by omega) (by omega) hdiv
  · have hdiv := (ho.coprime_two_left.pow_left (k + 1)).dvd_of_dvd_mul_right hd
    rw [pow_succ'] at hdiv
    exact Nat.not_dvd_of_pos_of_lt (by omega) (by omega) hdiv

/-- The square offsets are distinct up to and including index `(p - 1) / 2` for a prime table. -/
theorem square_prefix (p : ℕ) (hp : p.Prime) :
    Function.Injective (fun i : Fin ((p + 1) / 2) => (i.val : ZMod p) ^ 2) := by
  apply Function.Injective.of_lt_imp_ne
  intro i j hij heq
  rw [← Nat.cast_pow, ← Nat.cast_pow, ZMod.natCast_eq_natCast_iff] at heq
  have hd := heq.dvd'
  rw [Nat.sq_sub_sq, hp.dvd_mul] at hd
  rcases hd with hd | hd <;> exact Nat.not_dvd_of_pos_of_lt (by omega) (by omega) hd

end QuadraticProbing
