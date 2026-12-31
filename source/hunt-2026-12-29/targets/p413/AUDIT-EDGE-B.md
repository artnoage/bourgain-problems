*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is version 1 of the text that is published here as `NOTE-EDGE.md`; the findings are corrected in the published version. The letter for f/λ is written 𝔣 here, as in the published version. sha256 of the original report: 54fbd791906ccf4ba91f5590f230d5242d908355dae9f316eb2ed5bbc627e18e.*

# Audit of `NOTE-EDGE.md` (Section 28): the introduction, 28.1, 28.6 to 28.9 and 28.11

- **Object:** `NOTE-EDGE.md`, version 1 of 30 December 2026, 81,245 bytes, sha256 `9093e966bde2977d5720b10536cf7e802a90ac5b7bdb38ef739cee2a6241e6ad`.
- **Audited line by line:** the introduction with the list of external theorems, 28.1, 28.6 to 28.9, and 28.11.
- **Read and taken as given:** 28.2 to 28.5 and 28.10 (another auditor), and the numbered statements of Section 27 and of the earlier texts. 27.10, parts (1) and (2), was read with its proofs.
- **Date:** 31 December 2026.

## 1. Result

**This part as a whole: VALID WITH MINOR FIXES. I found no gap.** No theorem, lemma or corollary of the part is false, and none needs an additional hypothesis. Corrections are needed in two sentences of the introduction, in one sentence of the proof of Theorem 19(iii), and in some comments. Both corrections which the author made after version 1 are right (section 3).

| Statement | Verdict |
|---|---|
| Introduction and list of external theorems | VALID WITH MINOR FIXES (findings 1, 2) |
| Theorem 18 | VALID |
| Theorem 19(i) | VALID |
| Theorem 19(ii) | VALID |
| Theorem 19(iii) | VALID WITH MINOR FIXES (finding 3, one sentence of the proof) |
| Theorem 20(a), (b), (c) and its last statement | VALID |
| Corollary 21 | VALID |
| Theorem 22 | VALID (it rests, as the text says, on the preprint [Av], Theorem 8, or for trigonometric polynomials on [Ge], Theorem 1.1) |
| Corollary 23, statement and comments (its proof is in 28.10) | VALID |
| Lemma 28.5 | VALID |
| Lemma 28.6 | VALID |
| Lemma 28.7 | VALID |
| 28.9: the claim for s₀ ∈ 𝖪, the route through [Ge], the critical values of the cosine | VALID |
| "What this means" and "Idea of the proof" (28.1), and 28.11 | VALID WITH MINOR FIXES (findings 4 to 8) |
| **This part as a whole** | **VALID WITH MINOR FIXES** |

I wrote down the verdicts on version 1 before I opened the author's list of corrections. Two things changed later, and neither has to do with the two corrections. Finding 4 is new. Theorem 19(iii), which I had called VALID with a remark on its proof, now has the stricter label for the same remark.

## 2. Findings

### To be corrected

**1. Introduction, last paragraph of the list of external theorems.**
- *Problem.* "No theorem of this note depends on them" is false for Herman's bound. Theorem 20(b) uses Corollary 14(a), this uses Theorem 13(a), and this uses Herman's bound in 27.9(i). The last statement of Theorem 20 uses it too.
- *Severity.* Minor. The bound is proved completely in 27.9, so no theorem loses its proof. The list "Which statement needs which external theorem" stays right.
- *Corrected text.* Correction 1 of the author.

**2. Introduction, first paragraph.**
- *Problem.* The sentence "If b² > ϰ_c(ω)sin²πω, then for large λ there is no spectrum near f(k) beyond this distance" cites Theorem 19. Theorem 19(ii) of version 1 does not say this. Only its proof shows it, for every θ₁.
- *Severity.* Minor. The claim is right.
- *Corrected text.* Correction 2 of the author.

**3. 28.7, proof of Theorem 19(iii).**
- *Problem.* "Choose ε ≤ c′ and then λ₁ such that C′(ε+λ₁^{−1}) ≤ 2ϵc′" is not possible for every ε ≤ c′. If ε = c′ and C′ > 2ϵ, there is no such λ₁.
- *Severity.* Minor. The construction works for every ε > 0, so a smaller ε can be taken. The repair is complete.
- *Corrected text.* "Choose first ε ≤ min{c′, ϵc′/C′} and then λ₁ ≥ C′/(ϵc′). Then C′(ε+λ^{−1}) ≤ 2ϵc′ for λ ≥ λ₁." In 28.8(5) the same choice is uniform in ω, because C′ and c′ are.

**4. 28.1, "Idea of the proof", second sentence.**
- *Problem.* "So the known criteria for absolutely continuous spectrum cannot be quoted" is too strong. A. Kiselev and Y. Last, *Solutions, spectrum, and dynamics for Schrödinger operators on infinite domains*, arXiv:math/9906021v1 (2 June 1999; Duke Math. J. 102 (2000), 125–150), Theorems 3.1 and 3.2, give a criterion for discrete Schrödinger operators on ℤ^d: if for every E in a set S of positive measure there is a solution u ≢ 0 with liminf_{R→∞} R^{−1}Σ_{|n_i|≤R}|u(n)|² < ∞, then S is filled with absolutely continuous spectrum. The Bloch solutions (28.11) satisfy this condition, because they are bounded and decay exponentially away from the line. By step (4) of the proof of Proposition 28.4 their energies form a set of positive measure. So the existence of absolutely continuous spectrum can be quoted, for every θ₁. What does not follow from this criterion is that the spectrum is *purely* absolutely continuous.
- *Severity.* Minor. It is a comment, and no proof uses it.
- *Corrected text.* "There is no Sturm theory for the two-particle operator, and the cocycle does not come from a difference operator of second order; so the criteria for purely absolutely continuous spectrum that I know cannot be quoted directly. (The criterion of A. Kiselev and Y. Last, arXiv:math/9906021v1, Theorems 3.1 and 3.2, can be applied to the Bloch solutions below. It gives absolutely continuous spectrum for every θ₁, but not that the spectrum is purely absolutely continuous.)" The paper should also be named in 28.11, item 6.

### Wording of comments

**5. 28.11, item 6 (what is known).** A reference is missing: Z. Wang, D. Xu, Q. Zhou, *Subordinacy theory for long-range operators: hyperbolic geodesic flow insights and monotonicity theory*, arXiv:2506.23098v1 (29 June 2025). It is the nearest recent work on purely absolutely continuous spectrum that I found outside of second-order operators.
- *Suggested text.* "For one-particle quasi-periodic operators with hopping of finite range, Z. Wang, D. Xu and Q. Zhou (arXiv:2506.23098v1) prove a criterion of subordinacy type (Theorem 1.1). With it they obtain purely absolutely continuous spectrum for almost every phase if the potential is small (Theorem 1.6), and for every phase for finite-range perturbations of the almost Mathieu operator with 0 < |λ| < 1 (Corollary 1.9). For hopping of infinite range they obtain absolutely continuous spectrum, but not that it is pure (Theorem 1.11). The effective equation on the line n₁−n₂ = k has hopping of infinite range and depends on the energy, so these results do not contain the theorems of this note."

**6. "What this means" (1), last sentence.** "Except for the cosine" should be "except for the cosine with f(k+1) = f(k−1)", as in 28.11, item 7(iii).

**7. "Idea of the proof", "where only finite matrices occur".** The operators H_ζ act on infinite-dimensional spaces. Better: "where the eigenvalues near f(k) are counted by the trace of one real 2×2 matrix".

**8. 28.1, paragraph after Theorem 22, on Theorem 12(II).** The comment is right for a fixed 𝔣, but it leaves out that condition (II) needs |f″(k)| ≥ q₀λ and that λ₀ depends on c₀ and γ₀. If |f″(k)| < q₀λ, condition (III) gives the same for |s| ≥ ϵ. For smaller |s| one has 𝖫_ω(s,0) < γ₀ if ϵ is small, so nothing is lost. Better: "for λ ≥ λ₀(v,𝔣,c₀,γ₀), every θ₁ and almost every ω ∈ [0,1]∩DC(c₀) (by condition (II), or by (III) if |f″(k)| < q₀λ)".

### Optional

**9. Continuity of 𝖫(s,0) in s (same paragraph).** This is a known theorem: A. Avila, S. Jitomirskaya, C. Sadel, *Complex one-frequency cocycles*, arXiv:1306.1605v2 (21 March 2017; J. Eur. Math. Soc. 16 (2014), 1915–1935), Theorem 1.5. With it, for fixed ω, every compact set of s without critical values is the union of two compact sets, one as in Theorem 22 and one on which 𝖫(s,0) ≥ γ₀ > 0.

**10. Comment after Corollary 23 on [P412], Theorem 1.** For η ≠ 0 that theorem needs a bound for |η| which depends on λ, ω and u. One could add "for η = 0".

**11. Theorem 20.** One may take Ω_\* = [0,1]∩DC(c₀). No set of frequencies has to be discarded a second time, and Ω_\* depends only on ε₀ (section 5, S1). The argument in the note is right too.

**12. 28.11, item 7(i).** After correction 2 the reference "see the proof of Theorem 19(ii)" can become "Theorem 19(ii)".

## 3. The two corrections of the author

I read the author's list of two corrections (sha256 `cee66191da05ce05007f245b058a9c4aabc6a331afc079c279d02464693cc173`) after my own verdict on version 1.

**Correction 1 (Herman's bound): the new wording is right.** The bound is proved in 27.9 and used where the correction says. The list of external theorems does not change. One could write "through Theorem 13(a) and Corollary 14(a), and so also in the last statement of Theorem 20", but this is not necessary.

**Correction 2 (addition to Theorem 19(ii)): the new wording is right.**
- With κ′ = ½(1+|μ(s₊)|) < 1 the proof gives the inclusion for every operator H′_{ω,t}, t ∈ ℝ, as soon as C(λ^{−1}+λ²|η|) ≤ ½(1−|μ(s₊)|). This is a condition on λ₁ and ϵ₁ only.
- κ′ depends only on ω, k and 𝔣, as stated. Part (i) is then used with κ = κ′ and only for the type of the spectrum.
- I had derived the inclusion for every θ₁ in another way (section 5, S3).
- With this addition the citation in the introduction is right.

Applying exactly these two changes to version 1 gives a file of 81,605 bytes with sha256 `1b1bbf326a7cc298243aea902e15c6c2127a477a771c2a5032a969bc7989967f`. These are the size and the hash announced for the author's corrected version. I did not open that file.

## 4. Record of the check, in groups of questions

**The claim "holds word for word" in 28.2.** It is right. The proofs of (27.25) to (27.30) and of Lemmas 27.9 and 27.10 use only the bounds |E−V(n,m)| ≥ g₀λ/2 off the diagonal, the formula for E−V(n,n), the bounds for 𝗉^{±1}, the covariance (28.3) and the symmetry of Δ′. For ω′ ≠ ω I computed again: E−V(n,n+1) = −λ𝖽₋(x_n)+O(1/λ), and the corresponding term for (n+1,n) gives exactly the function 1/𝗉^{ω′} of 28.2. The cosine and 𝔣(k+1) = 𝔣(k−1) enter only from Lemma 27.11 on.

**(a) External theorems.** All quotations agree with the arXiv versions named in the note.
- *(E1), [AJ], Theorem A.1(1).* The source allows any constant A_\* ∈ SL(2,ℝ), so A_\* = 1 is allowed. The smallness is ‖A−A_\*‖\_ε < C₀^{−1}ε^{r₀} with 0 < ε < 1, r₀ = r₀(τ) and C₀ = C₀(κ,τ,‖A_\*‖). It does not depend on the constants in the Diophantine condition for ρ, and it is the same for all ω ∈ DC(c₀).
- *(E2), [AJ], Theorem 4.1.* It holds for all real energies, for 0 < |μ| < 1 in the case of 2cos, and the width c depends only on the coupling and the frequency. In case (1) the source has a sequence B^{(n)} with values in SL(2,ℝ) and period 1, with uniform convergence to a constant rotation for |Im y| < c. In case (2) there is one B in SL(2,ℝ) on that strip. In case (3) there is one B in PSL(2,ℝ). So the strip is fixed before δ′, as (28.14) needs. In case (1) each B^{(n)} is holomorphic on the strip and periodic, hence bounded on every smaller strip, and only this is used.
- *(E3), [AJ], Theorem 2.2.* It holds for every irrational frequency, as quoted.
- *(E4), [Av], Theorem 8.* The hypotheses are β(ω) = 0 and exponent 0 on |Im x| < ε₀. The conclusion is a real conjugation in SL(2,ℝ) with period 1, on every strip of width ε′ < ε₀ fixed in advance, to a cocycle arbitrarily close to a rotation. This is what the note says. It is still a preprint: arXiv lists v2 of 29 July 2023 without a journal reference, and I found none in Crossref.
- *(E5), [Ge], Theorem 1.1.* Trigonometric polynomials, subcritical, β = 0, every 0 < r < h(E), B_n in PSL(2,ℝ), one fixed R ∈ SL(2,ℝ). The quotation about Avila's proof is literal. The journal data are right.
- *(E6) and (R1) to (R3)* are quoted correctly.
- The preprint is used only in Theorem 22, and in Corollary 23(a) when it is applied to Theorem 22.

**(b) Lemma 28.5.** With D = diag(d^{−1},d) the off-diagonal entries become d^{−2}𝗌(1+𝗐) and d²𝗎, so ‖D𝒜_sD^{−1}−1‖ ≤ C(d²+d^{−2}(s̄+ϵ₁)+λ^{−1}). The order d, then s̄ and ϵ₁, then λ₁ is right, and nothing depends on a constant that is chosen later. δ_E depends only on r/2 and on the Diophantine constants of ω.

**(c) Theorem 18.** ‖(H−f(k))ψ_L‖² ≤ (Cλ|η|)²‖ψ_L‖²+4 is right: there are at most four points next to the ends of the support, each with one neighbour in it. So there is spectrum in the interior of the interval if Cϵ₁ ≤ s̄/2. The closed interval is harmless: Proposition 28.4 treats closed intervals, and the density of states has no atoms because ϱ is continuous.

**(d) Lemma 28.6.** I checked T_s𝖡_sT_s^{−1} = [[2+s𝗉,−1],[1,0]] and 2+s𝗉(x) = e(s)−2μ(s)cos2π(2x+ω). So the step x → x+ω becomes y → y+2ω. As det T_s = −s, the matrix |s₀|^{−1/2}DB′T_{s₀} has determinant 1 for both signs of s₀. Its period is 1, also for lifts from PSL(2,ℝ). The parabolic case is conjugated by a constant matrix into the ε′-neighbourhood of ±1. The cone argument needs 4ε″ ≤ ℓ < e^ℓ−e^{−ℓ}, which holds. If A_\* is hyperbolic, 2ρ(A) ∈ ωℤ+ℤ, and there is nothing to prove.

**(e) Theorem 19(i).** |s| ≤ s̄ is covered by Lemma 28.5. For s̄ ≤ |s| ≤ S_κ, both signs, Lemma 28.6 and a finite covering give one δ_\*. S_κ does not depend on λ. No uniformity for μ → 0 is needed, and none is claimed.

**(f) Lemma 28.7 and Theorem 19(ii), (iii).**
- The equivalence |μ(s₊)| ≥ m ⟺ (ϰ−2)m ≤ 2+max Σ_m follows from (27.32) and min Σ_m = −max Σ_m. max Σ_m is convex and even in m, hence non-decreasing for m ≥ 0. The maximum of 2cos2α+√2·sin2α is √6. The limit for ω → ½ is right.
- *(ii)* The Schur complement, multiplied by λ, is s−∇\*𝖬∇−λ²(v(x_n)−v(x_n+η)). −1/𝗉 has the sign of b, ∇∇\* = 2−𝐀, and the norm of ∇\*|𝗉|^{−1}∇ is |s₊|. The first bound |s| ≤ C is obtained without the expansion of 𝖬, so there is no circle.
- *(iii)* The approximate eigenfunctions in the proof of Theorem 17 use only (27.22), η = 0 and e(s₊) ∈ Σ_{μ(s₊)}. They have disjoint supports on the line and tend weakly to 0, so the subspace is infinite-dimensional. The interval 𝖨 lies where it should, because λ𝗋_ω > 4. See finding 3 for the order of the constants.

**(g) Theorem 20.** The constants are uniform on 𝖣 = [0,1]∩DC(c₀). 𝒞_i and 𝒢_i are compact, increasing and do not depend on λ, so i and Ω_\* do not either. s̄ is independent of ω. Part (b) needs almost every ω ∈ Ω_\* to be allowed in Corollary 14(a). This is so, because Ω′(½,c₀) = [0,1]∩DC(c₀) = 𝖣. The hypotheses R = 0, m = |u|, δ₀ = 1 hold, and (1+ϵ)𝗋_ω ≥ 4/λ. The set of pairs (θ₁,ω) for which (a) fails is a Borel set, and Fubini's theorem is applied in the right direction. In (c) the constants C′, c′ are uniform and C₂ ≤ C_u. The claim on a positive measure in "What this means" is right if one first fixes ϵ, and then takes ε₀ smaller than the measure of the neighbourhood of ½, which depends only on u and ϵ.

**(h) Corollary 21.** s̄, C₀ and Λ depend only on v, u and ε₀. Ω depends on λ, because the set in Corollary 14(b) does, and the statement says so. The pure point part is not empty, since P(y,y) < 1 far from the line and g₀λ/2 ≥ C₀/λ. Only this is claimed.

**(i) Theorem 22.** 𝖪 may contain isolated points. The proof gives the conclusion in a neighbourhood of each s₀ ∈ 𝖪, so Proposition 28.4 is applied to intervals. In the uniformly hyperbolic case (E3) is enough. For trigonometric polynomials 𝗉 = 𝖽₊𝖽₋/𝗊 is one, and R cannot be hyperbolic. For the cosine with 𝔣(k+1) = 𝔣(k−1) only |μ(s)| = 1 can be critical. The remark on the continuity of the exponent is right; see finding 9.

**(j) Comments.** I compared every sentence of "What this means" and of 28.11 with the theorems. Apart from findings 4 to 8 they are right. Comment (3) agrees with the second part of Corollary 14(a). Eliasson, Avila–Jitomirskaya and Jitomirskaya–Kachkovskiy (Theorems 3.1 and 4.1) are named fairly. Bourgain and Kachkovskiy (arXiv:1811.09692v2, Section 1) announce only "some non-trivial absolutely continuous spectrum", and not that it is pure. So the sentence that no result on purely absolutely continuous spectrum is known to the author is not contradicted. The literature search is in section 7.

**(k) Numerics.** See section 6.

## 5. Second derivation of the critical step

The most critical step of this part is the passage from the limit cocycle 𝖡_s to the exact cocycle 𝒜_s, for all s up to κ times the threshold with one λ₁, and in Theorem 20 uniformly in ω. I derived it again in another way.

**S1. Uniformity, without the sets 𝒞_i and 𝒢_i.** Let 𝒫 = {(ω,s) : ω ∈ 𝖣, s̄ ≤ |s| ≤ S_κ(ω)}. This set is compact, because S_κ is continuous on 𝖣.
1. For (ω₀,s₀) ∈ 𝒫 take r′ and ℓ from the claim (28.14) in the proof of Lemma 28.6. Put r″ = r′/2 and δ′ = min{δ_E(r″)/4, ℓ/16, 1/16}, and take B and A_\* for this δ′.
2. B is holomorphic on 𝕋_{r′} and has period 1, so it is bounded and uniformly continuous on 𝕋_{r″}. Hence B(x+ω)𝖡_s^ω(x)B(x)^{−1} is continuous in (ω,s), uniformly on 𝕋_{r″}. The same B and A_\* satisfy the inequality with 2δ′ for all (ω,s) ∈ 𝒫 near (ω₀,s₀).
3. Finitely many such neighbourhoods cover 𝒫. For λ ≥ Λ the error C‖B‖²/λ is smaller than the remaining room for all of them.
4. Eliasson's theorem is then applied with the frequency ω, not ω₀. This is allowed, because δ_E(r″) is the same for all ω ∈ 𝖣.

Together with Lemma 28.5 for |s| ≤ s̄ this proves Theorem 20(a) for every ω ∈ 𝖣. For one fixed ω it is Theorem 19(i).

**S2. (28.14) without [AJ], Theorem 4.1.** Let 0 < |μ(s₀)| < 1. If e(s₀) ∉ Σ_{μ(s₀)}, the cocycle is uniformly hyperbolic. Let e(s₀) ∈ Σ_{μ(s₀)}, and let L(δ) be the exponent of y ↦ 𝖲_{s₀}(y+iδ) over y ↦ y+2ω.
1. L is even, convex and piecewise affine with slopes in 2πℤ (arXiv:1306.1605v2, Theorem 1.4), and L(δ) = 2πδ+log|μ| for large δ. So L(δ) = max{L(0), 2π|δ|+log|μ|}.
2. If L(0) > 0, then L is constant near 0, and the cocycle is uniformly hyperbolic (same paper, Theorem 1.2). This is excluded, so L(δ) = 0 for |δ| ≤ −log|μ|/(2π).
3. Hence 𝖡_{s₀} is subcritical for |Im x| < −log|μ|/(4π). [Ge], Theorem 1.1, for the potential 2μcos and the frequency 2ω, gives (28.14) on every smaller strip, with a fixed matrix R that is not hyperbolic. A constant conjugation brings R close to a rotation.

So in Theorems 19(i), 19(ii) and 20(a) the external theorem (E2) can be replaced by [Ge], Theorem 1.1.

**S3. The inclusion in Theorem 19(ii), for every θ₁.** Let E = f(k)+s/λ be in the spectrum with |E−f(k)| ≤ g₀λ/2, let A_j be a Weyl sequence of unit vectors, and let a be the diagonal part of A_j. The equations off the diagonal give the other part as (E−G)^{−1}ι∇a+o(1), so ‖a‖ ≥ c > 0. The equations on the diagonal give

  s‖a‖² = ⟨∇a, 𝖬∇a⟩ + λ²⟨(v(x_n)−v(x_n+η))a, a⟩ + o(1).

As 𝖬 = −1/𝗉+O(1/λ), this gives −C(λ^{−1}+λ²|η|) ≤ s·sgn b ≤ |s₊|+C(λ^{−1}+λ²|η|). For η = 0 and large λ the operator sgn(b)𝖬 is positive, so s·sgn b ≥ 0: the spectrum lies on one side of f(k), as the end of 28.7 says.

**S4. Existence of absolutely continuous spectrum, for every θ₁.** Let φ ∈ F as in the proof of Proposition 28.4. By (28.11) the solution A^φ_t is bounded along the line and decays exponentially away from it, so Σ_{|n_i|≤R}|A^φ_t|² ≤ CR. By step (4) of that proof the energies E(φ), φ ∈ K, form a compact set of positive measure, if |K| > 0. The theorem of Kiselev and Last (finding 4) then gives absolutely continuous spectrum on this set, for every θ₁. This check uses neither the isometry nor the completeness, that is steps (5) to (8). It does not show that the spectrum is pure.

## 6. Numerical tests (not part of any proof)

All computations are in double precision, with my own code. v is the cosine, f = uλδ₀ and θ₂ = θ₁+½, if nothing else is said. The operator is restricted to a strip |n₁−n₂| ≤ 4 of length L = 1500 or 1000. The exact cocycle 𝒜_s was computed by the iteration in 27.10.

**Theorem 19.** The window is |E−f(0)| ≤ (|u|−2)λ/2. By part (ii) and its proof all the spectrum in the window lies within 𝗋_ω if ϰ = u²/sin²πω > ϰ_c(ω). By part (iii) there is spectrum beyond 𝗋_ω if ϰ < ϰ_c(ω).

| λ, u, ω | ϰ and ϰ_c | Eigenvalues in the window | Largest distance from f(0), in units of 𝗋_ω | Limit for λ → ∞, the modulus of μ(s₊) |
|---|---|---|---|---|
| 50, 3, golden mean | 10.36 > 6.84 | 1500, all within 𝗋_ω | 0.5089 | 0.5092 |
| 50, 3, 0.46831 | 9.09 > 7.62 | 1500, all within 𝗋_ω | 0.7219 | 0.7227 |
| 50, 2.5, 0.46831 | 6.31 < 7.62 | 1000, of these 128 beyond 1.05𝗋_ω | 1.521 | 1.528 |
| 200, 2.5, 0.46831 | 6.31 < 7.62 | 1000, of these 128 beyond 1.05𝗋_ω | 1.5273 | 1.5277 |
| 50, 2.2, 0.46831 | 4.89 < 7.62 | 1000, of these 318 beyond 1.05𝗋_ω | 3.607 | 3.695 |

- *Side.* In all cases no eigenvalue in the window lies below f(0).
- *Inside, |μ| < 1.* At energies of the spectrum the computed Lyapunov exponent of the exact cocycle is at most 3·10⁻⁵, and the eigenvectors are extended along the line.
- *Outside, |μ| > 1.* The exponent is log|μ| up to 4·10⁻³ for λ = 50 (for instance 0.1851 against 0.1862 at |μ| = 1.205) and up to 10⁻⁴ for λ = 200. The eigenvectors are localized, with widths of at most 6 sites.
- *Rotation number.* The number of eigenvalues in [f(0), f(0)+s/λ), divided by L, agrees with 2(ϱ(0)−ϱ(s)) up to about 2/L, and up to 4.4/L in the topmost cluster of eigenvalues.

**Other tests.**
- *Lemma 28.7.* For five frequencies and m = 1, 1.1, 1.5, 3, the value of ϰ with |μ(s₊)| = m, computed from 𝒦_x, agrees with 2+(2+max Σ_m)/m up to 3·10⁻⁷. ϰ_c is 6.840 for the golden mean, 7.072 for √2−1, 6.725 for π−3 and 7.9997 for ω ≈ 0.49999. The minimum on a grid is about 6.59.
- *Step 1 of Lemma 28.3.* For ω = 8/13 the eigenvalues of H_ζ satisfy tr 𝒜_s^{(13)} = 2cos2πζ up to 1.2·10⁻⁹.
- *28.11, item 8.* Reproduced. I get 1.1002 instead of 1.1003 for ϰ = 7.339 exactly, which is within the rounding of ϰ, and 0.9166.
- *Theorems 18 and 22 for another potential.* With v = 0.7cos2πx+0.3cos6πx, 𝔣(0) = 0, 𝔣(1) = −2.3, 𝔣(−1) = −3.1, 𝔣(j) = −2.8 otherwise, and λ = 100, the exponent 𝖫(s,δ) vanishes for 0 ≤ δ ≤ 0.03 at the tested points of the spectrum with s ≤ 2.8, and the eigenvectors there are extended. At s ≥ 3.4 the exponent is positive and the eigenvectors are localized.

No computation contradicts a statement of the part.

## 7. Literature on two interacting quasi-periodic particles

I searched the arXiv (about 45 queries), Crossref and the web on 30 and 31 December 2026. **I found no published or posted proof of purely absolutely continuous spectrum, or of ballistic motion, for two interacting quasi-periodic particles at large λ, except in the texts of this project ([P412], Theorem 1, and Theorems 16 and 17 of Section 27, for the existence of absolutely continuous spectrum, and in [P412] also of a ballistic part).** What I found:
- *Announcement.* J. Bourgain, S. Jitomirskaya and I. Kachkovskiy: some absolutely continuous spectrum near the interaction energy (arXiv:1811.09692v2, Section 1; also a conference abstract of January 2018 and a lecture of March 2019). No proof is available.
- *Physics and numerics.* D. L. Shepelyansky, cond-mat/9609134v1; A. Barelli, J. Bellissard, P. Jacquod, D. L. Shepelyansky, cond-mat/9610182v1; A. Eilmes, R. A. Römer, M. Schreiber, cond-mat/0106603v1; K. M. Frahm, D. L. Shepelyansky, arXiv:1509.02788v2; S. Longhi, arXiv:2308.04495v1; C. Rosas, U. A. Díaz-Reynoso, F. Mireles, G. A. Domínguez-Castro, arXiv:2611.13553v1 (10 November 2026), on an effective Aubry–André model for a bound pair with equal phases. I read the abstracts of these papers. None of them claims a proof about the spectral type.
- *Nearest rigorous work.* arXiv:2506.23098v1 (finding 5), for one particle.

## 8. What I did not check

- The proofs of the external theorems, and the journal versions of [AJ] and [Ge].
- 28.2 to 28.5 and 28.10 as an auditor. I read them completely and saw no error.
- The numbered statements of Section 27 and of the earlier texts, on which Theorem 20(b), the last statement of Theorem 20 and Corollary 21 rest.
- OpenAlex refused my queries (rate limit), so I used the arXiv and Crossref. Of one paper of 2026 in Phys. Rev. A on quasi-periodic interactions I saw only the title.
- I did not look for earlier checks that were made for the author.

Scripts and outputs are in the folder `checks/edge-audit-b`: `lemma287`, `check_cocycle` with `cocycle.py`, `theorem19`, `beyond`, `top`, `item8` and `general` (`.py` and `.out`).
