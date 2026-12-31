*Report of an AI agent, 30 December 2026, that saw only TEXT.md, an earlier version of the theorem on the w\*-continuous projections of norm one in H^∞ (Theorem 13 of `NOTE-NORM-ONE-PROJECTIONS-AND-MULTIPLIERS.md`, called Theorem 8′ here) with the proof that is printed in Section 8 there. No human has checked it. Its findings 1 to 9 were carried out in the version TEXT-v3.md, see `REPORT-2.md`. The two earlier versions are not included. sha256 of the original report: a30523a1607b7ccbb8cf7c5470d19f332f6b92f896da35eab82174748fe43eee.*

VERDICT: VALID WITH MINOR FIXES

I found no mathematical error, no gap and no circular argument. Fix 1 and 2 before printing. Findings 3 to 9 are correct sentences that lack a short reason; 10 is optional.

FINDINGS

1. Style, clash. "D(u,v) = E(uv̄)−E(u)·conj E(v)" (Step 2) and "|θ_1| ≤ |θ| ≤ |θ_1| in D" (Uniqueness). D is both the form and the disc, and the disc is never introduced. Call the form Δ and add to the Notation: "D is the open unit disc."

2. Style, undefined symbol. "∫θ^n dν = (θ^ng,g) = 0". The scalar product is never defined, although two measures occur. Add to the Notation: "(f_1,f_2) = ∫f_1 f̄_2 dm, always with m."

3. Missing reason, Step 2. "a.e. a positive semidefinite form, since E(|u−t|²) ≥ 0 for t ∈ ℂ". Here t must depend on the point. Add: "a.e. for all t in a countable dense set, hence for all t at once; take t = E(u)(ζ). For Cauchy–Schwarz, apply this to u+sv with s in a countable dense set."

4. Missing reason, Step 5. "B+conj B is w\*-dense in L^∞(𝒜)" (used twice). Add: "because E is w\*-continuous and maps L^∞(T) onto L^∞(𝒜) and H^∞+conj H^∞ onto B+conj B."

5. Missing reason, Step 5. "there is a least r ≥ 1 with u := Πz^r ≠ 0". Add: "otherwise b = Πb = b(0) for all b ∈ B."

6. Missing reason, Step 5. "(uΠz^n,z^r) = 0" and "(bΠz^n,z^r) = 0". Add: "both factors lie in z^rH², so the product lies in z^{2r}H²."

7. Missing reason, Step 5. "So b = Σ_{i≥0}c_iθ^i in L²(T)". Add: "the c_i do not depend on n, Σ|c_i|² ≤ ‖b‖², and the limit of θ^nb_n lies in ∩z^nH² = {0}."

8. Missing reason, bracket. "then Step 1 below gives Ph = (∫hF̄w dm)·F". Step 1 stands under the assumption dim X > 1. Write: "then X = ℂF, and Step 1 below, which does not use dim X > 1, gives Ph = φ(h)F = (∫hF̄w dm)·F".

9. Missing reason, Uniqueness.
- "we may assume F_1 = F". Add: "multiply g_1 by a constant of modulus 1; this does not change (α)."
- "the same holds for g_1". Add: "since θ = c̄θ_1 also carries |g_1|²m to m."

10. Style only.
- "nonconstant" is superfluous when θ(0) = 0.
- c is the maximum, the coefficients c_i and a unimodular constant.
- ζ^n and z^n are the same function on T.
- Write E(1) = 1 for "E1 = 1", and q_h·bx for "q_hbx".

STEPS (each derived by hand)

Notation, (R): verified.  
First part: verified, including ψ' and the range.  
Bracket: verified in both directions.  
Step 1: verified; v is unique among real functions in L^1(S), which is what Step 2 needs.  
Step 2: verified; the conjugation in D(h,ā) is right, and the identity is claimed and used only on S'.  
Step 3: verified; q_h^nF ∈ X follows by induction before q_h is known to be bounded, so there is no circle.  
Step 4: verified; the zero has order > N because x has order ≥ N, b(0) = 0 and q_h is analytic at 0.  
Step 5: verified; every orthogonality is with respect to m, as it must be. With ν instead, the expectation of z did not vanish at 0 in my examples.  
Step 6: verified.  
Uniqueness: verified.

ATTEMPTS TO REFUTE (all failed)

- Exact arithmetic: θ = z^d (d ≤ 5) and θ = z(z−a)/(1−az), with F constant, F not constant, F(0) = 0, and zeros of g on T.
- Floating point: Blaschke products of degree 3 to 5, and θ = z·exp((z+1)/(z−1)), where H²⊖θH² is infinite-dimensional, once with F singular inner and once with w unbounded.
- By hand, θ = z²: assuming the form from Step 4, I solved for all admissible weights. F = 1 gives exactly the predicted family, F = z and F = (z−a)/(1−az) give one projection each, and F = z² gives none, as the theorem says.
- |F| < 1 on a set of positive measure is possible only in rank one.

Wrong choices of g or F, run as controls, failed as they should. These examples test the first part and the formulas; the converse rests on the hand derivation.

My two scripts are `exact_tests.py` and `infinite_tests.py`.

RESULTS OF THE TWO TEST SCRIPTS (added on request). exact_tests.py passed every check, with three random h for each g: 150 random g for θ = z^d, 2 ≤ d ≤ 5 (F constant for 76, not constant for 74, F(0) = 0 for 37; 41 zeros on T in all), and 40 random g for θ = z(z−a)/(1−az) (15, 25 and 8). The arithmetic is exact, but poles were located, and norms compared, in floating point. For θ = z² and F = (z−a)/(1−az), 100 random values of a, the weight |z−a|²/(1+a²) was admissible and four nearby weights were not; the script prints "the only one", but that part is my hand calculation. infinite_tests.py (floating point) computed the negative Fourier coefficients of j, where E_ν(F̄h|θ) = j∘θ; they should be 0. For θ = z·exp((z+1)/(z−1)) they were at most 8.2e-11 with F = exp((z+1)/(2(z−1))) (0.25 with a wrong F), and at most 3.6e-9 with F = 1 and w unbounded; in that second case θ carried ν to m up to a relative error of 2.9e-11 (0.29 for a g outside H²⊖θH²). For 60 random Blaschke products of degree 3 to 5 they were at most 1.6e-15 (at least 7.3e-3 with zF in place of F).
