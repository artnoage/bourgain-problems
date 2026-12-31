*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-EVEN-DIMENSIONS.md`; [U] is `NOTE-ODD-DIMENSIONS.md`, ALLDIM is `NOTE-EVERY-DIMENSION.md`, P402 is `NOTE.md`. The findings F1 to F3 are carried out in the note. sha256 of the original report: 3e832dae35a48832e2cdc311c1e4d4e875d687a71af52329668a416d51d6cac5.*

# Audit B of `NOTE-EVEN-DIMENSIONS.md`: Sections 4 to 6, with 0, 1.2 to 1.4, 7 and 8

30 December 2026.

Object: the first version of the note, 73840 bytes, 535 lines, sha256 `3fb1fb5d6cd7ea465c341e0d79efffbc9d8a5c81ec06525a125f5b8a918fc842` (confirmed). Line numbers refer to this file. The companions [U], ALLDIM and P402 have the checksums named in it. I used Proposition 4 and (T6), (T7) as black boxes.

## 1. Result

**The part as a whole: VALID WITH MINOR FIXES.**

I found no gap. Proposition 5 and the proof of Theorem E are correct, given Proposition 4 and the quoted results. The cited results together do give "if and only if" in Corollary 1 for every d ≥ 1 and 0 < δ < d.

Three things should be changed: a superfluous hypothesis in (5.7), one sentence in Section 7, and the credits in Section 8. The credits matter most. A text of Peng and Wu of 27 December 2026 seems to contain, without saying so, a gain that depends only on d when δ_Γ is close to d/2. This would include Corollary 2(b). It would not include the main range of Theorem E, Corollary 1 or Corollary 2(a).

| Item | Verdict |
|---|---|
| 1.2, 1.3, 1.4: (1.2) to (1.7), (L1) to (L5) | VALID |
| Quotations (T1) to (T4) | VALID |
| Lemma 3 with (4.2) | VALID |
| Lemma 4 | VALID |
| 4.2: (4.3), the times t_i, (4.4), (4.5) | VALID |
| Lemma 5 | VALID |
| Lemma 6 | VALID |
| Lemma 7 | VALID |
| **Proposition 5** | **VALID** |
| 5.1 to 5.4 without (5.7) | VALID |
| (5.7) | VALID WITH MINOR FIXES (F1) |
| **Theorem E** (given Proposition 4 and the quoted results) | **VALID** |
| **Corollary 1**, **Corollary 2**, **Corollary 3** (given the quoted results) | **VALID** each |
| Section 0 | VALID WITH MINOR FIXES (only the novelty remark in line 29, see F3a) |
| Section 7 | VALID WITH MINOR FIXES (F2) |
| Section 8 | VALID WITH MINOR FIXES (F3) |

## 2. Findings

### F1. (5.7), line 454, used in line 488. Trifle.

(5.7) is stated for good A. In the proof of w(g) ≤ Cr^δ it is applied to all pairs (A,B) with W̃_{AB} ≠ 0, because the sum in (5.9) runs over all of them. The proof of (5.7) uses only W̃_{AB} ≠ 0 and small τ, so nothing is lost.

Corrected text: "(5.7) *Let A,B be such that W̃_{AB}≠0, and let g=E_{AB}. Then …*"

### F2. Section 7, "Not settled" (3), line 524. Presentation only.

The text says that for δ_Γ > d/2+ε Theorem E "is a statement about the uncertainty principle only; it gives no gap". In fact it says nothing there. By [U, Lemma 6.2] β_d^\*(Λ_Γ) ≥ 0 always, so e(Γ) ≥ δ_Γ−d/2 ≥ ε. In the same way e_\*(d,δ) > 0 is trivial for δ > d/2.

Corrected text: "(3) For δ_Γ ≥ d/2+ε(d,η) Theorem E is trivial, because β_d^*(Λ_Γ) ≥ 0 always ([U, Lemma 6.2]). Its content lies in d/2−1+η ≤ δ_Γ < d/2+ε(d,η)." The sentence (4) in [U, §8] can be changed in the same way.

### F3. Credits and novelty: line 29, and Section 8, lines 529 and 531. No mathematical flaw.

**F3a. Peng–Wu on closed manifolds (the most important point).** "A uniform gap above half entropy for quantum limits on closed hyperbolic manifolds", doi:10.5281/zenodo.25677508, v2.0.0, 27 December 2026. Their theorem says that every quantum limit on a closed hyperbolic manifold of dimension n+1 ≥ 3 has entropy at least n/2 plus a constant that depends only on n. Their n plays the role of d.

*What their text contains.* Section 2.4 states two "deterministic exclusions". Sections 3 to 9 prove them for two subsets X, Y of R^n. As far as I can see, these sections use only the following: bounds h^{−[f(v)−f(u)]−o(1)} and h^{−[g(v)−g(u)]−o(1)} for the covering numbers at scale h^v in balls of radius h^u, a lower bound for the norm of the operator with phase w·log|x−y| cut off to X and Y, and conditions on f and g. These conditions hold for f(t)=g(t)=at if a ≥ n/2 is close enough to n/2.

*My deduction. They do not state it, and I have read their proof but not audited it.*
- Suppose there were groups Γ_j with exponents δ_j → n/2 and β_n^*(Λ_{Γ_j}) < 1/j.
- Then for each j the norm in the uncertainty principle for Λ_{Γ_j}(h^{1−1/j}) and some cut-off function is at least h^{2/j} for arbitrarily small h. Choose such an h_j so small that all constants of Γ_j and of the cut-off function are at most h_j^{−1/j}.
- The phase log|x−y| changes only by a constant under dilations, so after localisation one may assume |x−y| ≍ 1.
- Along h_j → 0 their hypotheses hold with f(t)=g(t)=max(δ_j,n/2)t. The exclusions with z=1 and slope n/2 (the first one for odd n, the second one for even n) give a contradiction.

So for every d ≥ 2 there would be c(d) > 0 with e(Γ) ≥ c(d) whenever |δ_Γ−d/2| ≤ c(d). For smaller δ_Γ the resolvent is holomorphic for Im λ > δ_Γ−d/2, and Corollary 2(b) follows.

*What it does not give.* For δ_Γ < d/2−c(d) their conclusion is weaker than the volume bound h^{d/2−δ}. So Theorem E in its main range, Corollary 1 and Corollary 2(a) are not touched.

*Suggested text.* In lines 29 and 529 add "(for Corollary 2(b) see also Peng–Wu in Section 8)". In line 531 add: "*Peng–Wu*, doi:10.5281/zenodo.25677508, v2.0.0 (27 December 2026): quantum limits on closed hyperbolic manifolds. The deterministic part of their proof (§§2.4–9) concerns two sets with covering exponents close to d/2 and the phase log|x−y|. Applied to Λ_Γ it would give a gain that depends only on d for |δ_Γ−d/2| ≤ c(d), and so Corollary 2(b). This is not stated there, and we have not checked the proof. Not covered are Theorem E for δ_Γ < d/2−c(d), Corollary 1 and Corollary 2(a)." The same remark concerns [U] for odd d ≥ 3.

**F3b. Backus–Leng–Tao**, arXiv:2302.11708v3 (9 October 2023). They prove the uncertainty principle with exponent d/2−δ+ε₀ under a "nonorthogonality condition". For the Fourier phase they describe it as "a quantitative form of the statement that 'X and Y do not lie in submanifolds which have orthogonal tangent spaces'". This is the known notion closest to the tangent and normal spaces in Propositions 3 to 5. From it they get a gap for all Zariski dense convex cocompact groups in every dimension, with ε₀ depending on δ_Γ, the regularity constant and the nonorthogonality constant. P402 (§11) credits this, and also Naud and Stoyanov, who had the first gaps beyond d/2−δ. But line 531 refers only to [U, §9], which does not mention them, and to ALLDIM §11.

Suggested text: "*Backus–Leng–Tao*, arXiv:2302.11708v3: the uncertainty principle under a nonorthogonality condition, and a gap for all Zariski dense groups in every dimension, with an improvement that depends on δ, the regularity constant and the nonorthogonality constant. The first gaps beyond d/2−δ are due to Naud (surfaces) and Stoyanov (higher dimensions). See P402, §11."

**F3c. Source of Section 7, "Not settled" (4).** The example of two orthogonal segments is Example 6.1 in Dyatlov's survey, arXiv:1903.02599v2, §6.1, and it is also in Backus–Leng–Tao. Dyatlov adds that the example "cannot be generalized to the phase" log|x−y| and conjectures an uncertainty principle for this phase and porous sets in dimension 2 (Conjecture 6.2). None of the four texts cites the survey.

**F3d. Optional updates.**
- Peng–Wu on convex cocompact manifolds has a new version v1.1.0 of 30 December 2026. Its explicit gain is better but still depends on the regularity constant and the directional spread. The description in line 531 stays correct.
- Baker–Khalil–Sahlsten, arXiv:2407.16699v3, say that producing an improvement independent of the non-concentration constant "remains open in higher dimensions". This is a good motivation for Theorem E.
- Li–Zhang, arXiv:2612.01951v1, prove a discrete analogue with pairs of orthogonal affine subspaces. P402 cites it.

## 3. Record of the check

I went through 1.2 to 1.4 and Sections 4 and 5 seven times with the text open and re-derived every line. The other sections of my part were read at least five times. An exact rational computation (`exponents.py`) confirms every inequality between exponents in Sections 4 and 5.

**1.2 to 1.4.**
- In (1.2), e=0 would give g₁g₂(∞)=∞, hence g₁g₂=1, because ∞ has trivial stabiliser. The formulas for λ and O follow from the limit of t²γ′(tu).
- (1.3) to (1.7) hold exactly. My own script confirms them with 60 digits for d=4 and 6 (errors below 10^{-48}).
- (L2) needs ϵ₁ ≤ 1, which is true since d(·,·) ≤ 1. (L5) needs exactly d+1 > dim S.

**Quotations.** (T1) is ALLDIM §2, (T2) is Step 2 of ALLDIM §9.1, (T3) is [U, (Q2)], (T4) is [U, Lemma 2.1(i)]. All are exact, and their hypotheses hold where they are used. I re-derived (T4), and also (T5) for even d.

**(a) Section 4.2.**
- If one functional is smaller than ρ^{1/2}, all points p_{g′} lie in a ball of radius Cρ^{1/4}. The count is then ≤ Cρ^{δ/4}r^{-δ}, which suffices because δ ≥ 1. Otherwise the kernels move by at most Cρ^{1/2}, which gives (4.3).
- The times exist because r/ρ² ≤ ρ. Their number depends only on n₀, and t_i, t_i′ ≤ ρ.
- In Lemma 4 the identity |p_{g₂}−q_{g₁}|²=λ_{g₁}λ_{g₂}/λ_{g₁g₂} gives the separation for all three products.
- (4.4) uses d=2p because V^⊥ must again have dimension p. (4.5) holds for both types because R_e(V^⊥)=(R_eV)^⊥.

**(b) Lemma 5.**
- *Choice of l₁, l₂.* Cauchy–Schwarz gives a sum ≥ cρ^{2c₂}t^{-2δ}t′^{-δ}. Pairs with |q_{l₁}−q_{l₂}| ≤ ρ^{c₅}, including l₁=l₂, contribute at most Cρ^{c₅δ}t^{-2δ}t′^{-δ}, and c₅δ ≥ 1/72 > 2c₂.
- *(4.6) to (4.8)* are correct. (4.6) holds because U_i(R) is the same for l₁ and l₂.
- *Several comparable singular values.* By (4.7) Θ is within O(ρ^{1/3}) of a map of rank one. So for σ ≥ ρ^{1/9} the second singular value is much smaller than the first. If two singular values of Θ are comparable and of this size, then ℬ is empty.
- *σ near 1.* The equation sin 2φ=σ+O(ρ^{1/3}) has a double root at φ=π/4. This costs a square root and gives |φ−φ_j| ≤ Cρ^{1/6}, as the text says. The vectors α′, β and the angles φ_j are chosen once for V₁ and V₂′, so they do not depend on R.
- *Dimension ≤ 3.* By (4.8), 𝐯(p_R) is a combination of 𝐯(q₁), D_{q₁}z₂+𝐨 and D_{q₁}ê, and only ê depends on R. The error is ρ^{1/6−1/72}=ρ^{11/72}. Lemma 3 allows dimension ≤ p+1, and this is where p ≥ 2 is used.
- *Case 2.* The error is ρ^{1/9−1/72}=ρ^{7/72}, and 7/72 > c₄ > c₃. So S_X is rich, and the maximal family contains a subspace within ρ^{c₃} of L_X(l₁,R).
- *(i)* needs 6c₂ < η/400, which holds.

**(c) Lemmas 6 and 7 and the end.**
- Lemma 6: 𝒦 has at least cρ^{7c₂}t_{i+1}′^{-δ} elements, and c₃−2a₁=7/400. (4.2) needs 7c₂=0.00035η < (7/400−1/100)η/8=0.0009375η. In (4.9), 1/100−2a₁=3/400 > 0.
- Lemma 7: (4.2) needs 4c₂=0.0002η < (1/50−1/100)η/8=0.00125η, and ρ⁴·ρ^{-2}=ρ². L₁ depends only on l, and L₂ only on R, as the argument needs.
- The contradiction with (L5) needs p+2 ≤ 2p, that is p ≥ 2.
- There are n+(n−1)+2=2n+1 exceptional sets, and n is bounded in terms of n₀ only. The exponent c₂ does not depend on n₀.

**(e) Section 5.**
- *Scales.* Tsτ^{2k}=M, s=τ^{4k+1/2}, τ=ρ^{64}, r=ρ^{384k+32}, so n₀=384k+33 is admissible.
- *Reduction.* (5.1) and (5.2) with the average over a₀ are correct. (5.3) is [U, (5.7)], and its proof does not use the parity of d. The tuples that are not good contribute at most Cs^δM^{-c}.
- *Use of Proposition 4.* In (5.4) the replacement costs τM=τ^{3/4}, and the expectation over B stands inside the absolute value, as in the definition of 𝒥. (3.1) and (3.2) hold for the normalised measures because ε_b, ε_g ≤ ε₅/4, and the X_j are independent. So Proposition 4 is used exactly as stated.
- *(5.6)* needs 4ω < η/192, which holds. In *(5.7)* the induction loses O(τ) at each step, so constants do not accumulate. In *(5.8)* L and L′ depend on A, V, W, but not on B.
- *Supremum over V, W.* π_A is a supremum of probabilities of finite events. Each event lies in the union over ℒ×ℒ, which does not depend on V and W. So there is no question of measurability.
- *w(g) ≤ Cr^δ.* The formula of words, summed over a₀, and the conformality of μ give Σ W_{AB}(z) ≤ |g′(z)|^δ almost everywhere, where the sum runs over the pairs with E_{AB}=g. On the support |z−q_g| ≥ c. This is correct.
- *No circle.* The order is: d, η; then κ, k₁, ω₀, c₂; then ω; then k, ε₅, ε₆; then ε_b, ε_g, n₀; then ε. All depend only on d and η.

**(f) Section 6.**
- *d=1.* I read Bourgain–Dyatlov v2: Theorem 2, Remark 3 and the last subsection of the section on the uncertainty principle. The exponent is 1/2−δ+ε₁/4, ε₁ depends only on δ and can be chosen increasing. They assume a surface group in SL(2,R). Selberg's lemma and the orientation preserving subgroup lead to that case with the same Λ and δ.
- *d=2.* P402, Theorem 6(a), holds for δ₀ ∈ (0,1) and δ₀ ≤ δ_Γ < 2, with torsion allowed and without Zariski density. The step to the orientation preserving subgroup is needed and is made.
- *Vanishing.* ALLDIM, Theorem D(b), gives for every δ ∈ (0,⌊(d−1)/2⌋], end point included, and every η > 0 a normalised group with δ_Γ=δ exactly. I re-derived its formulas (9.2) to (9.6) for this. The convention inf∅=+∞ covers values δ without groups.
- *Corollary 2(b).* ⌊(d−1)/2⌋+η₀=d/2−1/4 holds in both parities, and the exponent used is ≥ ε(d) > 0, as the theorem of Dyatlov and Zahl requires.
- *Corollary 3.* [U, (7.1), Lemma 7.1, Corollary 2(i)] are used correctly.

## 4. Second derivation of the critical step, Lemma 5(ii)

I consider the claim about the unit vector ê the most critical step. Let P₁, P₂ be the projections to V₁ and V₂′, H=R_ê, ε=2ρ^{1/3}. Then (4.6) says ‖HP₁H−P₂‖ ≤ ε. Put a=P₁ê, a′=P₂ê, a_⊥=(1−P₁)ê, b=(1−P₂)ê.

1. Apply the inequality to ê, and use Hê=−ê. This gives 2|a|²ê=a+a′+O(ε) and |a|=|a′|+O(ε). The same argument for the complements gives 2|a_⊥|²ê=a_⊥+b+O(ε) and |a_⊥|=|b|+O(ε).
2. H is the identity on V₁∩ê^⊥, which has dimension ≥ p−1. So this space lies within ε of V₂′, and the second singular value of Θ=(1−P₂)|_{V₁} is ≤ ε.
3. *Case σ ≥ ρ^{1/9}.* Let v₁ ∈ V₁ be the top singular vector of Θ, and write v₁=αa/|a|+x with x ∈ V₁∩a^⊥. Then σ²|x|²=⟨Θv₁,Θx⟩ ≤ σε|x|, so v₁ is within O(ε/σ) of ±a/|a|. The same holds for the top singular vectors v₂ ∈ V₂′ and a′, w₁ ∈ V₁^⊥ and a_⊥, w₂ ∈ V₂′^⊥ and b.
4. If |a|² ≥ ½, step 1 shows that ê is within O(ε/σ) of one of ±(v₁+v₂)/|v₁+v₂|, ±(v₁−v₂)/|v₁−v₂|. Otherwise |a_⊥|² ≥ ½, and the same holds with w₁, w₂. So ±ê is within O(ρ^{2/9}) of one of four vectors that depend only on V₁ and V₂′. This is better than ρ^{1/6} in the text, and nothing special happens at σ=1. By (4.8), 𝐯(p_R) is within Cρ^{2/9−1/72}=Cρ^{15/72} of a subspace of dimension ≤ 3.
5. *Case σ < ρ^{1/9}.* Apply 1−P₁ to the first equation of step 1. This gives 2|a|²|a_⊥| ≤ σ|a|+O(ε), so |a| or |a_⊥| is O(ρ^{1/9}). These are the types N and T.

*Geometric meaning.* In the exact case V₁=V₂′ the vector ê lies in V₁ or in V₁^⊥, so p_R lies on a p-sphere through q₁ and q₂ that is tangent or orthogonal to V₁ at q₁. If V₁≠V₂′, there are only two possible lines for ê, and p_R lies on one of two circles through q₁ and q₂. Circles are negligible for δ ≥ p−1+η exactly when p ≥ 2.

*Lemma 6, seen geometrically.* Type N at the time i puts many p_R near a p-sphere S that is orthogonal at p_R to the image under R of the sphere Σ′ of L′. Type T at the time i+1, moved by e, puts the same points near a p-sphere that is tangent to this image at p_R. By (T4) two p-spheres that share so many points almost coincide, which is impossible. This agrees with the proof in the text.

## 5. Attempts to break Proposition 5 (point (d)) and numerics

- **A large subgroup that preserves a p-sphere Σ.** Suppose its exponent is δ−κ with κ < c₂/n₀. Its words of size r are then more than the bound of Proposition 5 allows, and P_VO_gP_W=0 for V tangent and W normal to Σ. The proposition survives because (4.1) requires F(q_g,W) to lie in one fixed L′ of dimension p+2. For normal spaces W this is possible only for q_g near at most two points of Σ.
- **Two orthogonal p-spheres.** If log|x−y| were a sum f(x)+g(y) on open parts of two p-spheres with spans E and E′ of dimension p+2, then 𝔅 would have rank ≤ 1 on E×E′, and dim(E∩E′^⊥) ≥ p+1. But dim E′^⊥=p. The extreme case is a pair of orthogonal p-spheres with two common points. There the norm in (4.1) is small only near these points.
- **Numerical test of this case.** I took a group in dimension d=4 generated by two subgroups that preserve orthogonal 2-spheres, and 57451 words g=h₁h₂. The proportion with ‖P_VO_gP_W‖ ≤ ρ falls from 0.431 at ρ=1/2 to 0.00275 at ρ=1/4096, roughly like ρ^{0.7} (elements weighted by word length, not by the Patterson–Sullivan measure).
- **Other examples.** If Γ preserves Σ, then O_g maps tangent spaces of Σ to tangent spaces of Σ, and the norm in (4.1) is 1. If Λ_Γ lies in a sphere of dimension ≤ d−1, two p-planes in it cannot be orthogonal, and subspaces L outside its span are negligible by Lemma 3.
- **Consistency of the threshold.** Two orthogonal unit (p−1)-spheres have |x−y|²=2, so there is no gain for δ ≤ p−1. If d is even and Λ_Γ lies in a round (d−1)-sphere, Theorem E follows from [U, Theorem U] in dimension d−1 and [U, (7.1)], with exactly the same threshold d/2−1+η.
- **Lemma 5, Cases 1 and 2.** About 1000 to 4000 numerical solutions of (4.6) per setting (p=2 and 3, σ generic, equal to 1, near 1, near ρ^{1/9}, and 0) all lie within the predicted distances. For several comparable singular values there are no solutions.
- The author's script gives the numbers stated in Section 8 (1056 solutions, largest angle 2.1·10^{-6}).

None of this is proof.

## 6. Literature (point (g))

**I found no statement of a gain for limit sets that depends only on δ and d for d ≥ 3 outside this project.** Theorem E and Corollary 1 for even d ≥ 4 are not stated in any text I found. The one qualification is F3a. The descriptions of Khalil, Baker–Khalil–Sahlsten, Cladek–Tao and Peng–Wu in Section 8 are accurate. With F3 the credit is fair.

*Searched up to 30 December 2026.* arXiv by topic and by the names of the authors in question; the complete arXiv listings of the mailings of 23 to 30 December in math.SP, math.DS and math.CA, by title; OpenAlex citation lists of Dyatlov–Zahl and of Backus–Leng–Tao; DataCite (arXiv and Zenodo) for December; the open Hexagon interface; the public repositories of Peng and Wu.

*Closest items, none of them about uniform gains for groups with d ≥ 2.*
- Cohen–Dyatlov, arXiv:2610.37549v1 (subsets of R) and arXiv:2609.30261v2 (surfaces).
- Peng–Wu, Hexagon 2612.10012v1 (surfaces).
- Jin–Zhang–Zhang, arXiv:2601.19663v1 (quasi-Fuchsian three-manifolds).
- Lequen–Sahlsten, arXiv:2607.18010v1 (Fuchsian Schottky groups, δ > 1/2).
- Kelmer–Khalil–Sarkar, arXiv:2603.20552v1 (δ > d/2, no uniformity).
- Wu–Peng, "An explicit polynomial excess over half entropy on closed real hyperbolic manifolds", GitHub, v1.0.0, 28 December 2026. It makes the constant of the closed-manifold text explicit, so it belongs to F3a.

## 7. What was not checked

- Sections 1 to 3 beyond my part belong to the other referee. I re-derived Sections 2 and 3 once and found no error, but this does not replace that audit.
- The proofs of (T6), (T7) and most proofs in the companions were not audited.
- The proof of Peng and Wu was read, not audited. F3a depends on it.
- The arXiv interface, Zenodo and OpenAlex did not answer all of my last queries; I used the arXiv listings instead.
- I did not look at any other report on this text.

The programs `identities.py`, `lemma5_case12.py`, `example_d.py` and `exponents.py` are in `checks/even-dimensions-audit-b`.
