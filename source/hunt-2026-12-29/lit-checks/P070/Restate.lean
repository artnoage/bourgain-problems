import CubeRadius

/-!
Independent restatement of the theorem, written for the check of hexagon:2612.11668v1.
It uses only Mathlib notions in the statement (no definition of the repository) and
`IsLUB`/`IsGLB` instead of `sSup`/`sInf`, so that no junk value can occur.
-/

open CubeRadius MeasureTheory ProbabilityTheory

namespace P070Restate

universe u

/-- `d` is the Banach–Mazur distance from `X` to `ℓ_∞^n` (greatest lower bound, not `sInf`). -/
def IsDist (X : Type u) [NormedAddCommGroup X] [NormedSpace ℝ X] (n : ℕ) (d : ℝ) : Prop :=
  IsGLB {r : ℝ | ∃ T : X ≃L[ℝ] (Fin n → ℝ),
    r = ‖(T : X →L[ℝ] (Fin n → ℝ))‖ * ‖(T.symm : (Fin n → ℝ) →L[ℝ] X)‖} d

theorem isDist_bm {X : Type u} [NormedAddCommGroup X] [NormedSpace ℝ X] {n : ℕ} (hn : 2 ≤ n)
    (rank : Module.finrank ℝ X = n) : IsDist X n (Spaces.bmDistance X n) := by
  have positive : 0 < Module.finrank ℝ X := by omega
  have := FiniteDimensional.of_finrank_pos positive
  have : Nontrivial X := Module.finrank_pos_iff.mp positive
  let coord : X ≃ₗ[ℝ] (Fin n → ℝ) := LinearEquiv.ofFinrankEq X (Fin n → ℝ)
    (by rw [rank, Module.finrank_pi, Fintype.card_fin])
  have hset : {r : ℝ | ∃ T : X ≃L[ℝ] (Fin n → ℝ),
      r = ‖(T : X →L[ℝ] (Fin n → ℝ))‖ * ‖(T.symm : (Fin n → ℝ) →L[ℝ] X)‖} =
      Set.range (Spaces.distortion (Space := X) (dim := n)) := by
    ext r
    constructor
    · rintro ⟨T, rfl⟩; exact ⟨T, rfl⟩
    · rintro ⟨T, rfl⟩; exact ⟨T, rfl⟩
  unfold IsDist Spaces.bmDistance
  rw [hset]
  refine isGLB_csInf ⟨_, ⟨coord.toContinuousLinearEquiv, rfl⟩⟩ ⟨1, ?_⟩
  rintro _ ⟨T, rfl⟩
  exact T.one_le_norm_mul_norm_symm

/-- The set of all distances for real normed spaces of dimension `n` (universe `u`). -/
def Dists (n : ℕ) : Set ℝ :=
  {d : ℝ | ∃ (X : Type u) (_ : NormedAddCommGroup X) (_ : NormedSpace ℝ X),
    Module.finrank ℝ X = n ∧ IsDist X n d}

/-- The theorem of the paper, restated: for all `n ≥ 2` the supremum of all distances exists as a
least upper bound and has order `n^{2/3} (log n)^{-1/6}`; the constants do not depend on `n`. -/
theorem restated :
    ∃ c C : ℝ, 0 < c ∧ 0 < C ∧ ∀ n : ℕ, 2 ≤ n → ∃ Rn : ℝ, IsLUB (Dists.{0} n) Rn ∧
      c * ((n : ℝ) ^ (2 / 3 : ℝ) / (Real.log n) ^ (1 / 6 : ℝ)) ≤ Rn ∧
      Rn ≤ C * ((n : ℝ) ^ (2 / 3 : ℝ) / (Real.log n) ^ (1 / 6 : ℝ)) := by
  obtain ⟨c, C, hc, hC, h⟩ := Spaces.operator_bounds.{0}
  refine ⟨c, C, hc, hC, fun n hn => ?_⟩
  obtain ⟨hup, X, gX, sX, rX, _, hlow⟩ := h n hn
  have hmem : Spaces.bmDistance X n ∈ Dists.{0} n := ⟨X, gX, sX, rX, isDist_bm hn rX⟩
  have hbdd : ∀ d ∈ Dists.{0} n,
      d ≤ C * ((n : ℝ) ^ (2 / 3 : ℝ) / (Real.log n) ^ (1 / 6 : ℝ)) := by
    rintro d ⟨Y, gY, sY, rY, hd⟩
    obtain ⟨T, hT⟩ := hup Y rY
    exact (hd.1 ⟨T, rfl⟩).trans hT
  refine ⟨sSup (Dists.{0} n), isLUB_csSup ⟨_, hmem⟩ ⟨_, hbdd⟩, ?_, csSup_le ⟨_, hmem⟩ hbdd⟩
  refine le_trans ?_ (le_csSup ⟨_, hbdd⟩ hmem)
  refine (isDist_bm hn rX).2 ?_
  rintro _ ⟨T, rfl⟩
  exact hlow T

/-- The upper bound for spaces in an arbitrary universe. -/
theorem upper_any_universe :
    ∃ C : ℝ, 0 < C ∧ ∀ n : ℕ, 2 ≤ n → ∀ d ∈ Dists.{u} n,
      d ≤ C * ((n : ℝ) ^ (2 / 3 : ℝ) / (Real.log n) ^ (1 / 6 : ℝ)) := by
  obtain ⟨_, C, _, hC, h⟩ := Spaces.operator_bounds.{u}
  refine ⟨C, hC, fun n hn => ?_⟩
  rintro d ⟨Y, gY, sY, rY, hd⟩
  obtain ⟨T, hT⟩ := (h n hn).1 Y rY
  exact (hd.1 ⟨T, rfl⟩).trans hT

/-- The Gaussian assertion restated with `IsDist` and an explicit unit ball: outside an event of
probability at most `C exp(-c n)` every space whose unit ball is
`{x : |⟨g_j, x⟩| ≤ 1 for all j ≤ 2n}` has distance at least `c n^{2/3} (log n)^{-1/6}`. -/
theorem gaussian_restated :
    ∃ c C : ℝ, 0 < c ∧ 0 < C ∧ ∀ n : ℕ, 2 ≤ n →
      ∃ good : Set (Fin n × Fin (2 * n) → ℝ), MeasurableSet good ∧
        1 - C * Real.exp (-(c * n)) ≤
          (Measure.pi (fun _ : Fin n × Fin (2 * n) => gaussianReal 0 1)).real good ∧
        ∀ g ∈ good, ∃ (X : Type) (_ : NormedAddCommGroup X) (_ : NormedSpace ℝ X)
          (e : (Fin n → ℝ) ≃ₗ[ℝ] X), (∀ x, ‖e x‖ ≤ 1 ↔ ∀ j, |∑ i, g (i, j) * x i| ≤ 1) ∧
            ∃ d, IsDist X n d ∧
              c * ((n : ℝ) ^ (2 / 3 : ℝ) / (Real.log n) ^ (1 / 6 : ℝ)) ≤ d := by
  obtain ⟨c, C, hc, hC, h⟩ := Spaces.radius_and_gaussian
  refine ⟨c, C, hc, hC, fun n hn => ?_⟩
  obtain ⟨_, _, good, hm, hp, hall⟩ := h n hn
  refine ⟨good, hm, hp, fun g hg => ?_⟩
  obtain ⟨X, gX, sX, e, rX, hball, hd⟩ := hall g hg
  refine ⟨X, gX, sX, e, fun x => ?_, _, isDist_bm hn rX, hd⟩
  rw [hball, Spaces.polar_eq, CubeRadius.polarGauge, pi_norm_le_iff_of_nonneg zero_le_one]
  simp only [Real.norm_eq_abs]

end P070Restate

#print axioms P070Restate.restated
#print axioms P070Restate.upper_any_universe
#print axioms P070Restate.gaussian_restated
