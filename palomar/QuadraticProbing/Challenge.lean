module

public import Mathlib.Data.ZMod.Basic
public import Mathlib.Data.Fintype.Card
public import Mathlib.Data.Fintype.BigOperators
public import Mathlib.Data.Finset.Max
public import Mathlib.Data.Nat.Prime.Defs

/-! # Coverage and lower bounds for quadratic probing

Slots and homes are residues modulo n. A fixed layout F has m free slots.
A fresh key chooses its home uniformly and tries home plus p(i) for i from
zero to n minus one, then scans from home if necessary. A probe counts even
if it repeats a location or succeeds. Summing over homes clears denominators.

Section 1 of the manuscript gives a lower bound n/(4m) and shows why a
matching upper bound for squares cannot hold on arbitrary composite sizes.
The comparison concerns these finite estimates and coverage facts. The upper
bound for the random insertion process lies outside its scope. -/

@[expose] public section

-- BEGIN SHARED DEFINITIONS
namespace QuadraticProbing

variable {n : ℕ} [NeZero n]

/-- Offsets reachable by squaring, before translating by the home. -/
def squareImage (n : ℕ) [NeZero n] : Finset (ZMod n) :=
  Finset.univ.image (fun x : ZMod n => x ^ 2)

/-- Probe indices start at zero. A linear scan starts at the home at index n. -/
def offset (p : ℕ → ZMod n) (i : ℕ) : ZMod n :=
  if i < n then p i else ↑(i - n)

/-- Number of probes through the first hit on a free slot, with repeats.
The sentinel gives cost 2n + 1 for a full table. -/
def cost (p : ℕ → ZMod n) (F : Finset (ZMod n)) (h : ZMod n) : ℕ :=
  let hits := (Finset.range (2 * n)).filter (fun i => h + offset p i ∈ F)
  (insert (2 * n) hits).min' (Finset.insert_nonempty _ _) + 1

end QuadraticProbing
-- END SHARED DEFINITIONS

namespace QuadraticProbingChallenge

open QuadraticProbing

/-- The first n triangular offsets cover the power-of-two table exactly once. -/
theorem triangular_bijective (k : ℕ) :
    Function.Bijective (fun i : Fin (2 ^ k) => ((i.val * (i.val + 1) / 2 : ℕ) : ZMod (2 ^ k))) := by
  sorry

/-- The initial half of the square sequence on a prime table has no repetitions. -/
theorem square_prefix (p : ℕ) (hp : p.Prime) :
    Function.Injective (fun i : Fin ((p + 1) / 2) => (i.val : ZMod p) ^ 2) := by
  sorry

/-- An odd prime table has exactly (p + 1)/2 square offsets, counting zero. -/
theorem prime_squares (p : ℕ) [NeZero p] (hp : p.Prime) (h : 2 < p) :
    2 * (squareImage p).card = p + 1 := by
  sorry

/-- Coprime table sizes give multiplicative counts of reachable square offsets. -/
theorem squareImage_mul {m n : ℕ} [NeZero m] [NeZero n] (h : m.Coprime n) :
    (squareImage (m * n)).card = (squareImage m).card * (squareImage n).card := by
  sorry

variable {n : ℕ} [NeZero n]

/-- Completion reaches a hole within 2n probes whenever a hole exists. -/
theorem completion (p : ℕ → ZMod n) (F : Finset (ZMod n)) (hF : F.Nonempty) (h : ZMod n) :
    cost p F h ≤ 2 * n := by
  sorry

/-- At most km homes find a hole within the first k probes. -/
theorem fast_homes (p : ℕ → ZMod n) (F : Finset (ZMod n)) (k : ℕ) (hk : k ≤ n) :
    (Finset.univ.filter (fun h => cost p F h ≤ k)).card ≤ k * F.card := by
  sorry

/-- Theorem 1.1, lower inequality conditional on any fixed layout with a hole.
The sum over homes is n times the expected probe count. -/
theorem mean_lower (p : ℕ → ZMod n) (F : Finset (ZMod n)) (hF : F.Nonempty) :
    n ^ 2 ≤ 4 * F.card * ∑ h, cost p F h := by
  sorry

/-- When the square image occupies at most 1/(2m) of the table,
the mean cost is at least n/2 for every layout with m holes. -/
theorem square_lower (F : Finset (ZMod n)) (hF : F.Nonempty)
    (hd : 2 * F.card * (squareImage n).card ≤ n) :
    n ^ 2 ≤ 2 * ∑ h, cost (fun i => (i : ZMod n) ^ 2) F h := by
  sorry

/-- For every nonnegative integer b, some composite size and feasible positive hole count
give mean cost strictly greater than b times n/m, for every such layout. -/
theorem composite_obstruction (b : ℕ) :
    ∃ (n : ℕ) (_ : NeZero n) (m : ℕ), ¬ n.Prime ∧ 1 < n ∧ 0 < m ∧ m ≤ n ∧
      ∀ F : Finset (ZMod n), F.card = m →
        b * n ^ 2 < m * ∑ h, cost (fun i => (i : ZMod n) ^ 2) F h := by
  sorry

end QuadraticProbingChallenge
