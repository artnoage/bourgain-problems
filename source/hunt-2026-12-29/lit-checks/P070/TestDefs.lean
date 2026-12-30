import CubeRadius

/-!
Tests of the definitions used in `CubeRadius.Spaces.radius_and_gaussian`.
Written for the check of hexagon:2612.11668v1; not part of the repository.
-/

open CubeRadius

namespace P070Test

/-- Every distortion is at least one when the dimension is positive. -/
theorem one_le_distortion {X : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X] {n : ℕ}
    (hn : 1 ≤ n) (T : X ≃L[ℝ] (Fin n → ℝ)) : 1 ≤ Spaces.distortion T := by
  have : Nonempty (Fin n) := ⟨⟨0, hn⟩⟩
  have : Nontrivial (Fin n → ℝ) := inferInstance
  have : Nontrivial X := T.toEquiv.nontrivial
  exact T.one_le_norm_mul_norm_symm

/-- Test 1: the cube has distance one from itself, in every dimension `n ≥ 1`. -/
theorem cube_self {n : ℕ} (hn : 1 ≤ n) : Spaces.bmDistance (Fin n → ℝ) n = 1 := by
  have : Nonempty (Fin n) := ⟨⟨0, hn⟩⟩
  have hmem : (1 : ℝ) ∈ Set.range (Spaces.distortion (Space := Fin n → ℝ) (dim := n)) := by
    refine ⟨ContinuousLinearEquiv.refl ℝ _, ?_⟩
    have h1 : ‖(ContinuousLinearEquiv.refl ℝ (Fin n → ℝ)).toContinuousLinearMap‖ = 1 :=
      ContinuousLinearMap.norm_id
    have h2 : ‖(ContinuousLinearEquiv.refl ℝ (Fin n → ℝ)).symm.toContinuousLinearMap‖ = 1 :=
      ContinuousLinearMap.norm_id
    unfold Spaces.distortion
    rw [h1, h2, one_mul]
  apply le_antisymm
  · exact csInf_le ⟨1, by rintro _ ⟨T, rfl⟩; exact one_le_distortion hn T⟩ hmem
  · refine le_csInf ⟨1, hmem⟩ ?_
    rintro _ ⟨T, rfl⟩
    exact one_le_distortion hn T

/-- Test 2: the Euclidean plane has distance `√2` from the square. -/
theorem euclidean_plane : Spaces.bmDistance (EuclideanSpace ℝ (Fin 2)) 2 = √2 := by
  have lower : ∀ T : EuclideanSpace ℝ (Fin 2) ≃L[ℝ] (Fin 2 → ℝ), √2 ≤ Spaces.distortion T := by
    intro T
    set a := ‖T.toContinuousLinearMap‖ with ha
    set b := ‖T.symm.toContinuousLinearMap‖ with hb
    have ha0 : 0 ≤ a := norm_nonneg _
    have hb0 : 0 ≤ b := norm_nonneg _
    let u : Fin 2 → ℝ := ![1, 1]
    let v : Fin 2 → ℝ := ![1, -1]
    have hu : ‖u‖ ≤ 1 := by
      rw [pi_norm_le_iff_of_nonneg zero_le_one]
      intro i; fin_cases i <;> simp [u]
    have hv : ‖v‖ ≤ 1 := by
      rw [pi_norm_le_iff_of_nonneg zero_le_one]
      intro i; fin_cases i <;> simp [v]
    have hadd : (2 : ℝ) ≤ ‖u + v‖ := by
      have := norm_le_pi_norm (u + v) 0
      refine le_trans ?_ this
      simp [u, v]; norm_num
    have hsub : (2 : ℝ) ≤ ‖u - v‖ := by
      have := norm_le_pi_norm (u - v) 1
      refine le_trans ?_ this
      simp [u, v]; norm_num
    have hSu : ‖T.symm u‖ ≤ b := by
      have h := T.symm.toContinuousLinearMap.le_opNorm u
      have h' : ‖T.symm u‖ ≤ b * ‖u‖ := h
      nlinarith
    have hSv : ‖T.symm v‖ ≤ b := by
      have h := T.symm.toContinuousLinearMap.le_opNorm v
      have h' : ‖T.symm v‖ ≤ b * ‖v‖ := h
      nlinarith
    have hSadd : 2 ≤ a * ‖T.symm u + T.symm v‖ := by
      have h := T.toContinuousLinearMap.le_opNorm (T.symm (u + v))
      have h' : ‖T (T.symm (u + v))‖ ≤ a * ‖T.symm (u + v)‖ := h
      rw [T.apply_symm_apply, map_add] at h'
      exact hadd.trans h'
    have hSsub : 2 ≤ a * ‖T.symm u - T.symm v‖ := by
      have h := T.toContinuousLinearMap.le_opNorm (T.symm (u - v))
      have h' : ‖T (T.symm (u - v))‖ ≤ a * ‖T.symm (u - v)‖ := h
      rw [T.apply_symm_apply, map_sub] at h'
      exact hsub.trans h'
    have hpar := parallelogram_law_with_norm ℝ (T.symm u) (T.symm v)
    have key : 2 ≤ (a * b) ^ 2 := by
      have h1 : 4 ≤ (a * ‖T.symm u + T.symm v‖) ^ 2 := by nlinarith
      have h2 : 4 ≤ (a * ‖T.symm u - T.symm v‖) ^ 2 := by nlinarith
      have h3 : ‖T.symm u‖ * ‖T.symm u‖ ≤ b * b :=
        mul_self_le_mul_self (norm_nonneg _) hSu
      have h4 : ‖T.symm v‖ * ‖T.symm v‖ ≤ b * b :=
        mul_self_le_mul_self (norm_nonneg _) hSv
      have h5 : (a * ‖T.symm u + T.symm v‖) ^ 2 + (a * ‖T.symm u - T.symm v‖) ^ 2
          = a ^ 2 * (2 * (‖T.symm u‖ * ‖T.symm u‖ + ‖T.symm v‖ * ‖T.symm v‖)) := by
        linear_combination a ^ 2 * hpar
      have h6 : a ^ 2 * (2 * (‖T.symm u‖ * ‖T.symm u‖ + ‖T.symm v‖ * ‖T.symm v‖))
          ≤ a ^ 2 * (2 * (b * b + b * b)) := by gcongr
      nlinarith
    show √2 ≤ a * b
    exact Real.sqrt_le_iff.mpr ⟨by positivity, key⟩
  let J : EuclideanSpace ℝ (Fin 2) ≃L[ℝ] (Fin 2 → ℝ) := EuclideanSpace.equiv (Fin 2) ℝ
  have hJ : Spaces.distortion J ≤ √2 := by
    have h1 : ‖J.toContinuousLinearMap‖ ≤ 1 := by
      apply ContinuousLinearMap.opNorm_le_bound _ zero_le_one
      intro x
      rw [one_mul, pi_norm_le_iff_of_nonneg (norm_nonneg _)]
      intro i
      exact PiLp.norm_apply_le x i
    have h2 : ‖J.symm.toContinuousLinearMap‖ ≤ √2 := by
      apply ContinuousLinearMap.opNorm_le_bound _ (Real.sqrt_nonneg _)
      intro x
      have hx : ‖J.symm x‖ = √(∑ i, ‖x i‖ ^ 2) := EuclideanSpace.norm_eq (J.symm x)
      show ‖J.symm x‖ ≤ √2 * ‖x‖
      rw [hx, Fin.sum_univ_two]
      have a0 := norm_le_pi_norm x 0
      have a1 := norm_le_pi_norm x 1
      apply Real.sqrt_le_iff.mpr
      refine ⟨by positivity, ?_⟩
      rw [mul_pow, Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)]
      nlinarith [norm_nonneg (x 0), norm_nonneg (x 1), norm_nonneg x]
    calc Spaces.distortion J ≤ 1 * √2 :=
          mul_le_mul h1 h2 (norm_nonneg _) zero_le_one
      _ = √2 := one_mul _
  apply le_antisymm
  · have hbdd : BddBelow (Set.range (Spaces.distortion (Space := EuclideanSpace ℝ (Fin 2))
        (dim := 2))) := ⟨√2, by rintro _ ⟨T, rfl⟩; exact lower T⟩
    exact (csInf_le hbdd (Set.mem_range_self J)).trans hJ
  · refine le_csInf ⟨_, Set.mem_range_self J⟩ ?_
    rintro _ ⟨T, rfl⟩
    exact lower T

end P070Test

#print axioms P070Test.cube_self
#print axioms P070Test.euclidean_plane
