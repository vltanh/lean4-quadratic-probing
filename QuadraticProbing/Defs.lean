module

public import Mathlib.Data.ZMod.Basic
public import Mathlib.Data.Fintype.Card
public import Mathlib.Data.Fintype.Pi
public import Mathlib.Data.Fintype.BigOperators
public import Mathlib.Data.Finset.Max
public import Mathlib.Data.Nat.Prime.Defs

/-! # Finite tables with translated offsets -/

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

/-- Insert a key at the first free location, erasing that slot from F. -/
def fill (p : ℕ → ZMod n) (F : Finset (ZMod n)) (h : ZMod n) : Finset (ZMod n) :=
  F.erase (h + offset p (cost p F h - 1))

/-- Process the homes in index order, starting with every slot free. -/
def remaining (p : ℕ → ZMod n) {t : ℕ} (homes : Fin t → ZMod n) : Finset (ZMod n) :=
  (List.ofFn homes).foldl (fill p) Finset.univ

end QuadraticProbing
-- END SHARED DEFINITIONS
