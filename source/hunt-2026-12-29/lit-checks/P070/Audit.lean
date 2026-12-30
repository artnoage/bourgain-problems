import CubeRadius
import Lean

/-!
Audit of the compiled environment for the check of hexagon:2612.11668v1:
* own traversal of all constants used (transitively, types and values) by the main theorems;
* list of all axioms met, all opaque/unsafe/partial constants of the project;
* fully elaborated statement with explicit instances for the operator norms.
-/

open Lean Meta Elab Command

partial def auditClosure (env : Environment) (start : Array Name) : IO (NameSet × Array Name × Nat) := do
  let mut seen : NameSet := {}
  let mut stack := start
  let mut missing : Array Name := #[]
  let mut noValue := 0
  while h : stack.size > 0 do
    let c := stack[stack.size - 1]
    stack := stack.pop
    if seen.contains c then continue
    seen := seen.insert c
    match env.find? c with
    | none => missing := missing.push c
    | some info =>
      for d in info.type.getUsedConstants do
        unless seen.contains d do stack := stack.push d
      match info.value? (allowOpaque := true) with
      | some v =>
        for d in v.getUsedConstants do
          unless seen.contains d do stack := stack.push d
      | none =>
        match info with
        | .inductInfo i => for d in i.ctors do unless seen.contains d do stack := stack.push d
        | .ctorInfo i => unless seen.contains i.induct do stack := stack.push i.induct
        | .recInfo i => for d in i.all do unless seen.contains d do stack := stack.push d
        | .axiomInfo _ => pure ()
        | .quotInfo _ => pure ()
        | _ => noValue := noValue + 1
  return (seen, missing, noValue)

run_cmd do
  let env ← getEnv
  let mods := env.header.moduleNames
  let mut total : Nat := 0
  let mut thms : Nat := 0
  let mut odd : Array (Name × String) := #[]
  for (name, info) in env.constants.map₁.toList do
    if let some idx := env.getModuleIdxFor? name then
      if (`CubeRadius).isPrefixOf mods[idx.toNat]! then
        total := total + 1
        match info with
        | .axiomInfo _ => odd := odd.push (name, "AXIOM")
        | .opaqueInfo _ => odd := odd.push (name, "opaque")
        | .thmInfo _ => thms := thms + 1
        | .defnInfo d => if d.safety != .safe then odd := odd.push (name, "unsafe/partial")
        | _ => pure ()
  logInfo m!"project constants: {total}, theorems: {thms}, axioms/opaque/unsafe: {odd}"
  for target in [`CubeRadius.Spaces.radius_and_gaussian, `CubeRadius.main,
      `CubeRadius.Spaces.operator_bounds] do
    let (seen, missing, noValue) ← auditClosure env #[target]
    let mut axs : Array Name := #[]
    let mut inProject : Nat := 0
    for c in seen.toList do
      if let some (.axiomInfo _) := env.find? c then axs := axs.push c
      if let some idx := env.getModuleIdxFor? c then
        if (`CubeRadius).isPrefixOf mods[idx.toNat]! then inProject := inProject + 1
    logInfo m!"{target}: constants used {seen.size} (project: {inProject}), axioms {axs}, missing {missing}, without value {noValue}"

#check @CubeRadius.Spaces.radius_and_gaussian
#check @CubeRadius.main
#check @CubeRadius.Spaces.operator_bounds

set_option pp.funBinderTypes true in
set_option pp.piBinderTypes true in
#print CubeRadius.Spaces.RadiusAndGaussian

set_option pp.explicit true in
set_option pp.funBinderTypes true in
#print CubeRadius.Spaces.distortion

-- the norm on the cube is the maximum of the absolute values of the coordinates
example (n : ℕ) (x : Fin n → ℝ) (r : ℝ) (hr : 0 ≤ r) : ‖x‖ ≤ r ↔ ∀ i, |x i| ≤ r := by
  simp only [pi_norm_le_iff_of_nonneg hr, Real.norm_eq_abs]

-- the norm of a continuous linear map is the operator norm
example (n : ℕ) (X : Type*) [NormedAddCommGroup X] [NormedSpace ℝ X] (T : X →L[ℝ] (Fin n → ℝ)) :
    ‖T‖ = sInf {c : ℝ | 0 ≤ c ∧ ∀ x, ‖T x‖ ≤ c * ‖x‖} := rfl

-- the rate at n = 2 and in general is the expected real number
example (n : ℕ) : CubeRadius.Spaces.rate n
    = (n : ℝ) ^ ((2 : ℝ) / 3) / (Real.log n) ^ ((1 : ℝ) / 6) := rfl
