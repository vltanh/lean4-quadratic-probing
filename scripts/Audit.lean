module

public meta import Lean.Elab.Command
import all QuadraticProbing.Defs
import all QuadraticProbing.Coverage
import all QuadraticProbing.Squares
import all QuadraticProbing.Cost
import all QuadraticProbing.History
import all QuadraticProbing.Solution

/-! # Check axioms of every library and Solution declaration, including private proofs. -/

open Lean Elab Command

elab "#audit" : command => do
  let env ← getEnv
  let allowed := [``propext, ``Classical.choice, ``Quot.sound]
  let mut checked := 0
  for modName in env.header.moduleNames, data in env.header.moduleData do
    unless (`QuadraticProbing).isPrefixOf modName do continue
    if modName == `QuadraticProbing.Challenge then
      throwError "The Challenge cannot be an import of the proof library"
    for decl in data.constNames do
      let axioms ← liftCoreM (collectAxioms decl)
      let unexpected := axioms.filter (!allowed.contains ·)
      unless unexpected.isEmpty do
        throwError m!"{decl} depends on {unexpected}"
      checked := checked + 1
      if (`QuadraticProbingChallenge).isPrefixOf decl then
        logInfo m!"{decl} uses {axioms}"
  if checked == 0 then throwError "Missing proof library"

#audit
