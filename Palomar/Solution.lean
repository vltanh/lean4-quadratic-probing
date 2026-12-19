module

public import QuadraticProbing.History
public import QuadraticProbing.Squares
public import QuadraticProbing.Coverage

/-! # Coverage and lower bounds for quadratic probing -/

public section

namespace QuadraticProbingChallenge

open QuadraticProbing

/-- The first n triangular offsets cover the power-of-two table exactly once. -/
theorem triangular_bijective (k : ℕ) :
    Function.Bijective (fun i : Fin (2 ^ k) => ((i.val * (i.val + 1) / 2 : ℕ) : ZMod (2 ^ k))) := by
  exact QuadraticProbing.triangular_bijective k

/-- The initial half of the square sequence on a prime table has no repetitions. -/
theorem square_prefix (p : ℕ) (hp : p.Prime) :
    Function.Injective (fun i : Fin ((p + 1) / 2) => (i.val : ZMod p) ^ 2) := by
  exact QuadraticProbing.square_prefix p hp

/-- An odd prime table has exactly (p + 1)/2 square offsets, counting zero. -/
theorem prime_squares (p : ℕ) [NeZero p] (hp : p.Prime) (h : 2 < p) :
    2 * (squareImage p).card = p + 1 := by
  exact QuadraticProbing.prime_squares p hp h

/-- Coprime table sizes give multiplicative counts of reachable square offsets. -/
theorem squareImage_mul {m n : ℕ} [NeZero m] [NeZero n] (h : m.Coprime n) :
    (squareImage (m * n)).card = (squareImage m).card * (squareImage n).card := by
  exact QuadraticProbing.squareImage_mul h

variable {n : ℕ} [NeZero n]

/-- Completion reaches a hole within 2n probes whenever a hole exists. -/
theorem completion (p : ℕ → ZMod n) (F : Finset (ZMod n)) (hF : F.Nonempty) (h : ZMod n) :
    cost p F h ≤ 2 * n := by
  exact QuadraticProbing.completion p F hF h

/-- The triangular order never needs the scan on a power-of-two table. -/
theorem triangular_completion (k : ℕ) (F : Finset (ZMod (2 ^ k))) (hF : F.Nonempty)
    (h : ZMod (2 ^ k)) :
    cost (fun i : ℕ => ↑(i * (i + 1) / 2)) F h ≤ 2 ^ k := by
  exact QuadraticProbing.triangular_completion k F hF h

/-- At most km homes find a hole within the first k probes. -/
theorem fast_homes (p : ℕ → ZMod n) (F : Finset (ZMod n)) (k : ℕ) (hk : k ≤ n) :
    (Finset.univ.filter (fun h => cost p F h ≤ k)).card ≤ k * F.card := by
  exact QuadraticProbing.fast_homes p F k hk

/-- Theorem 1.1, lower inequality conditional on any fixed layout with a hole.
The sum over homes is n times the expected probe count. -/
theorem mean_lower (p : ℕ → ZMod n) (F : Finset (ZMod n)) (hF : F.Nonempty) :
    n ^ 2 ≤ 4 * F.card * ∑ h, cost p F h := by
  exact QuadraticProbing.mean_lower p F hF

/-- Each successful insertion removes exactly one hole. -/
theorem remaining_card (p : ℕ → ZMod n) {t : ℕ} (homes : Fin t → ZMod n) (ht : t ≤ n) :
    (remaining p homes).card = n - t := by
  exact QuadraticProbing.remaining_card p homes ht

/-- Theorem 1.1, lower inequality. Average over independent uniform homes for
the history and the next key. There are n^(n-m) equally likely histories. -/
theorem history_lower (p : ℕ → ZMod n) (m : ℕ) (hm : 0 < m) (hmn : m ≤ n) :
    n ^ (n - m) * n ^ 2 ≤ 4 * m * ∑ homes : Fin (n - m) → ZMod n,
      ∑ h, cost p (remaining p homes) h := by
  exact QuadraticProbing.history_lower p m hm hmn

/-- When the square image occupies at most 1/(2m) of the table,
the mean cost is at least n/2 for every layout with m holes. -/
theorem square_lower (F : Finset (ZMod n)) (_hF : F.Nonempty)
    (hd : 2 * F.card * (squareImage n).card ≤ n) :
    n ^ 2 ≤ 2 * ∑ h, cost (fun i => (i : ZMod n) ^ 2) F h := by
  exact QuadraticProbing.square_lower F hd

/-- For every nonnegative integer b, some composite size and feasible positive hole count
give mean cost strictly greater than b times n/m, for every such layout. -/
theorem composite_obstruction (b : ℕ) :
    ∃ (n : ℕ) (_ : NeZero n) (m : ℕ), ¬ n.Prime ∧ 1 < n ∧ 0 < m ∧ m ≤ n ∧
      ∀ F : Finset (ZMod n), F.card = m →
        b * n ^ 2 < m * ∑ h, cost (fun i => (i : ZMod n) ^ 2) F h := by
  exact QuadraticProbing.composite_obstruction b

end QuadraticProbingChallenge
