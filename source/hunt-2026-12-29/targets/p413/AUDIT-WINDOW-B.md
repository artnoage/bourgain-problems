*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is version 1 of the text that is published here as `NOTE-WINDOW.md`; the findings are corrected in the published version. The letter for f/λ is written 𝔣 here, as in the published version. sha256 of the original report: 5e9b81a16ead4cff6d72f0a73b03f91025d692fd7343d239b5319463e21d80cb.*

# Audit of `NOTE-WINDOW.md` (Section 27, "The window around f(k)"): Subsections 27.9 to 27.11, the statements of 27.1, and a second reading of 27.5 to 27.8

**Object.** `NOTE-WINDOW.md`, version 1 of 31 December 2026, 90932 bytes, sha256 `1ee32452dbd6d0b00930540d752e8f4e88d26247c8ae731cc8e8be45d8baafa4` (checked).

**The part.** Subsections 27.9, 27.10, 27.11 and all statements and remarks of 27.1, line by line; a complete second reading of 27.5 to 27.8. I also read 27.2 to 27.4.

**Date.** 31 December 2026. I did not look for the reports of other readers.

**Method.** I read the text completely several times and recomputed every formula of the part at least twice, compared the changed versions of older proofs with the originals, checked the quoted theorems in the sources, and tested numerically what was cheap. Line numbers below are those of the audited file.

## 1. Result

**This part as a whole: VALID WITH MINOR FIXES.**

I found no gap. All theorems, corollaries, propositions and lemmas of the part are correct as they are stated; no hypothesis and no constant has to be changed. The fixes concern the wording of one remark, one sentence that needs a short additional argument, and clarifications.

| Statement | Verdict | Comment |
|---|---|---|
| Theorem 12 | VALID | the statement, and its proof in 27.8 together with 27.2 to 27.7 as I read them |
| Theorem 13 (a), (b), (c) | VALID | |
| Corollary 14 (a), (b) | VALID | |
| Corollary 15 | VALID | optional addition, finding 6 |
| Lemma 27.9 | VALID | |
| Lemma 27.10 (i), (ii) and (27.30) | VALID | one clarification, finding 4; second derivation in 5A |
| Lemma 27.11 (i), (ii), (iii) | VALID | second derivation of (i) in 5B |
| Theorem 16 | VALID | |
| Sentence after Theorem 16 ("the orders … cannot be improved") | VALID WITH MINOR FIXES | true, one step is missing, finding 2 |
| Theorem 17 | VALID | |
| 27.1: introduction, "Sharpness", Remarks (1) to (3), "Plan" | VALID | optional wording, finding 7 |
| Remark (1) at the end of 27.10 | VALID WITH MINOR FIXES | finding 1 |
| Remark (2) at the end of 27.10 | VALID | it is a sketch and is worded as one |
| List 27.11 | VALID WITH MINOR FIXES | findings 3 and 8 |
| Second reading: (27.9), (27.10), Lemmas 27.4 to 27.8, (27.20), (27.21) | VALID | |
| Read in addition: Lemma 27.1, Proposition 27.2, Lemma 27.3, (27.8) | VALID | |

The verdicts take the numbered statements of Sections 1 to 26, of [P412] and of the quoted papers as given (see Section 8).

## 2. Findings

None of these touches the proof of a theorem, corollary or lemma.

**1. Remark (1) at the end of 27.10 (line 512). Minor: slightly stronger than what is proved.** For a fixed Diophantine ω, a fixed s ≠ 0 and λ → ∞ the remark says: if |μ(s)| > 1, or if |μ(s)| < 1 and e(s) ∉ Σ_{μ(s)}, then "the energies near f(k)+s/λ belong to the localized region of Theorem 12".

- "Near" needs one lower bound 𝖫_ω(s′,0) ≥ γ₀ > 0 for all s′ in a neighbourhood of s. This is true, but the reason is not given. For |μ(s)| > 1 it is Herman's bound log|μ(s′)|. For e(s) ∉ Σ_{μ(s)} the cocycle is uniformly hyperbolic, and this is an open property.
- Theorem 12 is a statement for almost every ω ∈ DC(c₀) (exponent τ = 1.01), and the null set depends on λ and θ₁. So for one fixed ω it gives nothing for all large λ. The text mentions this only in a parenthesis.
- The critical value |μ(s)| = 1 is missing only if e(s) ∈ Σ_{μ(s)}. Otherwise the cocycle is again uniformly hyperbolic.

Corrected text: "(A) Let |μ(s)| > 1 or e(s) ∉ Σ_{μ(s)}. Then there are γ₀ ∈ (0,1] and an interval J around s, contained in {|s′| ≥ |s|/2}, with 𝖫_ω(s′,0) ≥ γ₀ for all s′ ∈ J (by 27.9(i), or because uniform hyperbolicity is an open property). Let 𝔣(k) ≠ 0 and 𝔣(j) = 0 for large |j|. By Theorem 12 with ϵ ≤ min{1,|s|/2} the spectrum in f(k)+λ^{−1}J is pure point for all large λ, every θ₁ and almost all those ω ∈ DC(c₀) for which this lower bound holds with the given J and γ₀. The null set depends on λ and θ₁; so for one fixed frequency this is proved only along a sequence λ_j → ∞, outside of one null set. (B) Let ω be Diophantine, 0 < |μ(s)| < 1 and e(s) ∈ Σ_{μ(s)}. Then there is absolutely continuous spectrum near f(k)+s/λ for all large λ, by Theorem 16. What is missing is the case |μ(s)| = 1, e(s) ∈ Σ_{μ(s)}, and the proof that the spectrum in (B) is purely absolutely continuous."

**2. After Theorem 16 (line 392): "Hence the orders λ^{−1} and λ^{−2} in condition (I) of Theorem 12 cannot be improved, even for one fixed frequency." Minor: true, but one step is missing.** Theorem 12 excludes null sets that depend on λ, so a contradiction at one fixed ω needs a sequence of values of λ. Suggested addition: "[Let 𝔣(0) = 3, 𝔣(j) = 0 for j ≠ 0, and k = 0. Suppose that (I) could be replaced by |E−f(k)| ≥ g(λ)/λ or |η| ≥ g(λ)/λ², with g > 0 and g(λ) → 0. Let λ_j → ∞ and fix θ₁. For the first alternative let η = 0 and take ω ∈ DC(c₀) outside of the null sets that belong to the λ_j. For the second one let η_j = g(λ_j)λ_j^{−2}. Since |[0,1]∖Ω′(½+η_j,c₀)| ≤ Cc₀, there is for small c₀ an ω outside of these null sets that belongs to Ω′(½+η_j,c₀) for infinitely many j. In both cases Theorem 16 for this ω is a contradiction for large j.]"

**3. 27.11, item 6 (line 528). Cosmetic.** "Theorems 12 to 15 do not depend on 27.10": there are no Theorems 14 and 15. Write "Theorems 12 and 13 and Corollaries 14 and 15 do not depend on 27.10." The list could also name Lemma 20.2 and Lemma 25.1(b), whose proofs are used in Lemmas 27.3, 27.4 and 27.8, and 25.8(2) and 26.8(1), which are used in 27.8.

**4. After the proof of Lemma 27.10 (line 444). Cosmetic.** 𝒜_s contains (1+σ)^{1/2}. Add: "λ is so large that ‖σ‖\_r ≤ ½, and the square root is the principal branch; so it is positive for real x and s." (This is satisfied, because ‖σ‖\_r ≤ C/λ.)

**5. 27.10, "Assumptions" (line 378). Cosmetic.** The word "Diophantine" is not defined for ω, and Sections 1 to 26 use only DC(c₀) with the exponent 1.01. [P412] and [AJ] allow every exponent, and so does the proof of Theorem 16. Add: "that is, ‖jω‖\_𝕋 ≥ γ|j|^{−τ′} for all j ≠ 0, with some γ, τ′ > 0".

**6. Corollary 15 (line 70), "both types of spectrum in one operator". Optional.** Part (b) says that the spectrum in (−∞,f(k)−ϵ/λ] is pure point. It does not say that there is any. Add: "By Remark (2) of 25.1 the spectrum contains Σ_λ+Σ_λ. This set is symmetric, so it contains numbers ≤ 0 < f(k)−ϵ/λ."

**7. 27.1, "Sharpness" (line 82), and the title of Theorem 17 (line 394): "separated at the distance 𝗋_ω". Optional.** What is proved is absolutely continuous spectrum in (f(0)+κ𝗋_ω, f(0)+𝗋_ω) and pure point spectrum from f(0)+(1+ϵ)𝗋_ω on. Nothing is said about the energies with 𝗋_ω ≤ E−f(0) < (1+ϵ)𝗋_ω. The exact statement follows immediately in both places, so this is only a matter of style.

**8. 27.11, item 7, credits (line 530). Optional.** The credits that are given are right. Two could be added.

- For two particles in *equal* quasi-periodic potentials the effective equation of a tightly bound pair and the resulting localization threshold are in G. Dufour and G. Orso, Phys. Rev. Lett. 109 (2012), 155306, arXiv:1206.0121v2 (16 October 2012), p. 2. This is not a rigorous paper; the threshold there is Δ_cr ≈ 2/|U|. [P412] cites it, the present text does not.
- One-dimensional quasi-periodic operators with an exact and proved transition between absolutely continuous and pure point spectrum are in Y. Wang, X. Xia, J. You, Z. Zheng and Q. Zhou, *Exact mobility edges for 1D quasiperiodic models*, Comm. Math. Phys. 401 (2023), 2521–2567; I read arXiv:2110.00962v1 (3 October 2021), Theorems 1.1, 1.3, 1.4 and Lemma 3.1. For the model of Theorems 1.3 and 1.4 the exponent is κ^{−1}max{log|λa_κ(E)|,0} (Lemma 3.1); so there, as in (27.4), the transition comes from a coupling that depends on the energy.

## 3. Record of the check, in eight groups of questions, (a) to (h)

**(a) Subsection 27.9.**

*Herman's argument, η = 0.* The coefficient of e^{−2πidx} in w has the modulus 2|v̂_d||sin πdω|. Since 𝖽₊ = w+const and 𝖽₋ = −w+const, the lowest frequency in 𝗉 is −2d, and its coefficient has the modulus 4|v̂_d|²sin²(πdω)/|𝗊| = 1/(λ𝗋_ω). At z = 0 the polynomial is 𝒫(0) = [[sρ,ρ],[0,0]], so 𝒫(0)^N = (sρ)^{N−1}𝒫(0), with norm ≥ |sρ|^N. Only moduli occur, so all signs of s and 𝗊 are covered. The highest frequency gives the same bound, because v is real.

*η′ ≠ 0.* 𝗌 has the lowest frequency −d with a coefficient of modulus 2πd|v̂_d||η′|. So 1+𝗌𝗉 has the lowest frequency −3d with the modulus 2πd|v̂_d||η′|/(λ𝗋_ω), while the other entries begin at −2d, −d and 0. After multiplication with e^{6πidx} the matrix at z = 0 has only the entry in the upper left corner. The bound does not contain s, as claimed.

*Constants.* For ϵ ∈ (0,1] we have γ₀ = log(1+ϵ) ∈ (0,1). If |f″(k)| ≤ q₀λ, the terms ϵ/λ and ϵλ^{−2} in the two maxima are exactly condition (III). q₀ depends on ϵ but not on γ₀, and λ₀ is chosen last. The case f″(k) = 0, where 𝖫_ω is not defined, belongs to (III).

*Theorem 13(c).* 𝖽_± ≥ δ₀ gives 𝗊 ≥ 2δ₀ and 𝗉 ≥ δ₀/2. For s, 𝗉 > 0 the identity a_{n+1}J_n = a_nJ_{n−1}+sa_n²+𝗉J_n² and J_n ≥ J_{n−1} give the factor 1+2(s𝗉)^{1/2} ≥ 1+(2ϵδ₀)^{1/2}. For s, 𝗉 < 0 the replacement of J by −J gives the same recursion with |s| and |𝗉|. In the second set 2+s𝗉 ≤ −2−4ϵ, and |J_{n+1}| ≥ (1+4ϵ)|J_n| follows by induction. In all cases |f″(k)| ≥ 4λ ≥ q₀λ, so (II) applies, and the rate depends only on ϵ and δ₀.

*Corollary 14.* (a) Corollary 7 with α = ½ is a statement for the same set Ω′(½+η,c₀) and for the energies |E−f(k)| ≥ λ^{−1/2}, or for all energies if |η| ≥ λ^{−3/2}. This contains |E−f(k)| ≥ δ₀λ/2 for large λ. (b) The set of Corollary 10 (with α = ½ and ε₀/2) does not depend on f; its intersection with the closed set Ω′(½+η,c₀) is a Borel set of the required measure. In both parts f(k) ≠ 0 gives |k| ≤ R, so λ₀ does not depend on k. The energy 0 satisfies |0−f(k)| ≥ δ₀λ, so it is outside of the new region. It is excepted only for the decay; for "pure point" a single energy does not matter.

*Corollary 15.* Hypothesis (i) of Proposition 8 is satisfied. From ‖2ω‖\_𝕋 ≥ c₀2^{−τ} we get 2|sin πω| ≤ 2−δ₁(c₀), so 𝖽_± ≤ −δ₁, and the proof of 13(c) applies with δ₁. The number λ₀ then depends on c₀, which is allowed. Also 𝗋_ω ≥ 4/λ > ϵ/λ.

**(b) (27.22) to (27.26).** By (27.22) |E−V_t(n,m)| ≥ g₀λ for real t and η = 0. For |Im t| < r, |η| ≤ λ^{−2} and |s| ≤ S₀ the change is ≤ λ(Cr+Cλ^{−2})+S₀/λ, uniformly in n−m, so the bound g₀λ/2 holds. (27.25) follows because a path from y to y′ has at least |y−y′|₁ steps. The matrix 𝖬 has 𝖬_{n,n+j} = O((C/λ)^{2|j|}) and 𝖬_{n,n} = −1/𝗉+O(λ^{−2}). The norm Σ_jλ^{|j|}‖𝖬_j‖\_r is submultiplicative, because |i+j| ≤ |i|+|j| and because shifts by multiples of ω do not change ‖·‖\_r. So 𝖭 = −𝖬^{−1} exists, and (27.26) holds. Transposition is an isometric anti-automorphism of this algebra, and 𝖬 is symmetric; hence 𝖭 is symmetric.

**(c) Lemmas 27.9 and 27.10.** The equation H′A = EA was checked by hand at (n,n+1), (n+1,n), at |n−m| ≥ 2 and at (n,n), where it is (ι\*R)\_{n−1}−(ι\*R)\_n = λ^{−1}𝗌_λ(x_n)a_n. It was also checked numerically (Section 6, test 1). The map in 27.10(i) has the contraction constant Cλ^{−2}; the iteration stays in the set, and analyticity in x and s follows from uniform convergence. In (ii) the telescoping, the determinant formula for S_n and the bound for σ are right. In fact ‖σ‖\_r = O(λ^{−2}). For real x and s the function σ is real and small, so 1+σ > 0. (27.30) is right.

**(d) (R1) to (R3) and Lemma 27.11.**

- For μ = 0 and the energy 0 the matrix [[0,−1],[1,0]] is the rotation by +90° and N = ½. So N = 1−2ρ′ with ρ′ ∈ [0,½] has the correct sign. The conjugation with T_s, det T_s = −s, keeps the rotation number for s < 0 and changes its sign for s > 0. The frequency is ω for 𝖡_s and 2ω for 𝖲_s, and the matrix products along orbits agree.
- (27.32) is right, and the number of positive eigenvalues of the restriction is the number of eigenvalues of 𝒦_x^{[1,L]} below |s| by Sylvester's law. A monotone function that is continuous modulo 1 and has values in an interval of length ½ is continuous.
- The proof that 𝗄 is not constant near s if e(s) ∈ Σ_{μ(s)} is right: translates of one approximate eigenfunction along a set of positive density have orthogonal images as well, because their mutual distances are ≥ 3.
- (ii) needs Theorem 4.1(2) of [AJ]. It says: for α Diophantine (every exponent), potential 2λcos2π(·) with 0 < |λ| < 1 (λ₀ = 1 for the cosine by Theorem 1.4 there), *every* energy whose rotation number ρ is not c-resonant and satisfies 2ρ ∉ αℤ+ℤ, there is an analytic B: ℝ/ℤ → SL(2,ℝ), period 1 and not only PSL(2,ℝ), which conjugates the cocycle to a constant rotation. A Diophantine ρ has only finitely many resonances, so it is not c-resonant for any c > 0. If ω is Diophantine, then 2ω is Diophantine. It is important that the theorem holds for all couplings and all Diophantine rotation numbers, because μ(s) changes with s; a statement for almost every energy at a fixed coupling would not be enough. The text uses the theorem correctly.
- If sb < 0, then ρ(𝖡_s) = 0, which is not Diophantine. So in (ii) automatically sb > 0. This does no harm.
- (iii) 0 belongs to the spectrum of 𝒦_x, and 0 < 𝗄(s) ≤ C|s|^{1/2}; so there are points of the spectrum of 𝒦_x in every interval (0,ε). The diagonal element 2/|𝗉| gives |s₊| ≥ 4|b|/(b²−4sin²πω), hence |μ(s₊)| ≥ 2/(ϰ−4).

**(e) Proof of Theorem 16.**

- *Choice of s₀.* ϱ_∞(I) is an interval of positive length; almost every value is Diophantine and is not one of the countably many values taken on an interval. So s₀ exists.
- *Uniformity.* The cocycle does not contain θ₁, so λ₁ and ϵ₁ do not depend on θ₁. The convergence of ϱ on I₂ follows from (R2) and compactness; by (R3) the limit differs from ϱ_∞ by a constant. Hence ϱ(I₂) has positive length for all large λ.
- *Reducibility.* The degree argument for the period 2, the exclusion of real eigenvectors, the comparison of Fourier coefficients (this needs 4φ ∉ ℤ+ωℤ) and the exclusion of the constant −1 are right.
- *Borel selection.* {φ ∈ K : s(φ) ≤ c} is compact, so s(φ) is a Borel function; y_φ depends continuously on s(φ).
- *(27.33).* The degree of Z is 0, and (R1) together with |φ−φ′| ≤ ¼ gives the inequality.
- *Wave packets.* Parseval's identity is used for fixed j and m, and K lies in one period. The sums over j and m converge. H′𝒲ξ = 𝒲(E(·)ξ) extends from polynomials to bounded Borel functions.
- *Energies.* E(K) lies in the open interval, because I₂ ⊂ [s_\*−δ′,s_\*+δ′] with δ′ < δ.
- *Positive measure of the set of energies.* Nothing is needed. The proof uses only that a set S of measure 0 has a preimage E^{−1}(S) of measure 0, and this follows from (27.33). That E(K) has positive measure is then a consequence.

**(f) Proof of Theorem 17.**

- *The set 𝒬.* {(ω,e) : ω ∉ ℚ, e ∈ Σ^ω} is relatively closed. The map (ω,e) ↦ (ω,|sin πω|ϰ(e)^{1/2}) is a homeomorphism onto its image, because ϰ is strictly monotone. So 𝒬 is a Borel set. For 0.9 < μ₀ < 1 one gets 4 < u² < 4.34.
- *0 ∈ Σ^ω.* By symmetry N(0) = ½. If 0 were not in the spectrum, Theorem 2.2 of [AJ] would give ½ ∈ 2ωℤ+ℤ, which is false. The positive measure near 0 follows from Theorem 1.3 of [AJ].
- *Which constants depend on g₀ = u−2?* r, C, λ₁(ω), ϵ₁ and λ₂(ω) do. Here g₀ < 0.084 may be small. This is harmless, because u is fixed before these numbers are chosen.
- *Part (a).* e(s₀) = 2−μ₀(ϰ(e)−2) = e and s₀/λ = μ₀𝗋_ω, with κ < μ₀ < 1.
- *Beyond the threshold.* ϰ < 4.34 gives s₊/λ ≥ 2𝗋_ω/0.34 > 5𝗋_ω. The estimate ‖(H′−E)A‖ ≤ ‖A‖/(2λ) gives ‖PA‖ ≥ ½‖A‖, and the normalized vectors tend weakly to 0. So the spectral subspace is infinite-dimensional. All constants are uniform in θ₁.
- *Quantifiers.* The order is κ, ϵ, then μ₀, u, c₀, λ₀, Λ, then λ ≥ Λ and θ₁, and at last the set Ω_{λ,θ₁}. The sets 𝒬_{u,Λ} need not be measurable. Outer measure is continuous along increasing sequences, so Λ exists.

**(g) Remarks and lists.** The formula for 𝗋_ω is the same in (27.3), 27.9, Corollaries 14 and 15, Remark (2) of 27.1, 27.10 (λ𝗋_ω = 2|b|/sin²πω), Theorem 17 and 27.11, item 8. It agrees with Remark (3) of 25.1 up to a factor 1+O(λ^{−2}), as the text says. All sentences of 27.1 are proved or follow from the theorems. In 27.10 and 27.11 the exceptions are findings 1 and 2. Remark (2) of 27.10 is right as a sketch. For small |s₀| the conjugation with diag(|s₀|^{−1/4},|s₀|^{1/4}) turns 𝖡_{s₀} into 1+O(|s₀|^{1/2}); 𝗉 has a constant sign, because |𝖽_±| ≥ g₀; and the constant in Eliasson's theorem depends only on ω and the strip. The open points in item 8 are stated honestly.

**(h) Literature.** See Section 7.

## 4. Second reading of 27.5 to 27.8

- **(27.9)** The three potentials of the limit operator and the errors O(λ²η²) and O(λ^{−2}) are right; the remaining hopping terms are 1/λ.
- **Lemma 27.4.** The formulas for g give residual 0 at p_j, q_j and the stated residual at d_j, of size C|𝗊|δ^{−4}. The case 𝗊 = 0 is allowed. Only denominators with |j| ≤ 2 occur.
- **Lemma 27.5 and (27.12).** Both computations were repeated. The only denominator is 𝗊.
- **Lemma 27.6.** With τ = 1.01 the exponent in (27.13) is 1−1/(2τ) = 0.505 < 0.6. The convexity of 𝖫_N(y), the mean value step and the use of Lemma 6.1 with Ξ = CN^{0.9}, K = N^{0.05} are right.
- **Lemma 27.7.** (27.16) follows by telescoping from N𝖫_N ≥ γ₀N for all N. (27.18) is right. The function u_y has residuals only at the indices n₀−K and n₀+K+1, and the supports are as stated for all three types of sites.
- **Lemma 27.8.** 0.95/6 > 1/8, and the number of steps is bounded because K ≥ cM.
- **27.8.** The three sets cover 𝔚_ω. In (27.21) the reference frequency ω₀ is a point of the bad set, and only (L\*) for (ω₀,E₀,β), ω₀ ∈ Ω′ and |E₀| ≥ δ₀/4 are used. The union bound over N′, i, x, β, l gives the outer measure ≤ N^{−2}. The decay rate after the chain of steps is about γ_\*/8 > γ_\*/10, which gives the rates 1/400 and γ₀/160.
- **Changed versions of older proofs.** I compared Lemma 27.1, Proposition 27.2, Lemma 27.3 and 27.8(1), (2) with the originals: Lemmas 6.2 and 6.3, Step 1 of Proposition 10.1, 11.1, 11.2, Lemmas 14.1, 20.2, 20.4(i), 20.5, 22.2, 22.3, 25.8, (26.2), Lemma 26.1(b), (c), and 26.8. All changes are right. In particular the bound for ‖g‖ of weakly good sites is not used in the proof of Lemma 6.3; and the parameter S does not enter C_V for kind (I), so C₀ is not chosen in a circle.

## 5. Second derivations

**A. Lemma 27.10(ii) from the conserved current of the two-dimensional operator.** Let ⟨a,b⟩ = Σab, without complex conjugation.

1. Let g, g′ be finitely supported sequences, R = (E−G)^{−1}ιg, J = −λι\*R = −𝖬g, so g = 𝖭J; and similarly R′, J′. Let P_N be the indicator function of the points (p,q), p ≠ q, with p+q ≥ 2N+1. Let y_l = (N+l,N−l), e₁ = (1,0), e₂ = (0,1). Since G has only nearest neighbour hopping,

   Φ_N := ⟨R′,[G,P_N]R⟩ = Σ_{l≠0}{R′(y_l)[R(y_l+e₁)−R(y_l+e₂)]−R(y_l)[R′(y_l+e₁)−R′(y_l+e₂)]}.

2. From [G,P_N] = P_N(E−G)−(E−G)P_N and the symmetry of G,

   Φ_N = Σ_{n≥N}[(ι\*R′)\_ng_n−g′\_n(ι\*R)\_n] = λ^{−1}Σ\_{n≥N}Σ_mh_{nm}, h_{nm} = 𝖭_{nm}(J_nJ′\_m−J′\_nJ_m) = −h\_{mn}.

   The terms with n, m ≥ N cancel. So Φ_N = λ^{−1}S_N, with S_N = Σ_{n≥N>m}h_{nm} as in the text.
3. Both sides are bilinear in (g,g′), with kernels that decay like (C/λ)^{|n−N|+|n′−N|}. So the identity holds for all sequences that grow at most exponentially with a fixed rate, if λ is large. In particular it holds for g = ∇a, g′ = ∇a′, where (J,a), (J′,a′) are orbits of 𝖷.
4. The functions A, A′ of Lemma 27.9 solve H′A = EA at every point and decay away from the line. By Green's identity

   𝒥_N = Σ_l{A′(y_l)[A(y_l+e₁)−A(y_l+e₂)]−A(y_l)[A′(y_l+e₁)−A′(y_l+e₂)]}

   does not depend on N. The term l = 0 is λ^{−1}(J_Na′_N−J′_Na_N) = λ^{−1}j_N. The other terms are Φ_N.

So λ𝒥_N = j_N+S_N = (1+σ(x_N))j_N is constant. With j_{N+1} = det𝖷(x_N)j_N this is Lemma 27.10(ii). The number 1+σ is the ratio of the full current to its part on the line. The kernel of Φ_N is O(λ^{−3}), and an antisymmetric bilinear form on the two-dimensional space of orbits is a multiple of j_N; so Φ_N = O(λ^{−3})j_N and σ = O(λ^{−2}).

**B. Lemma 27.11(i), monotonicity without Sylvester's law.** 𝖡_s = [[1,s],[0,1]]·[[1,0],[𝗉,1]]. For a fixed vector u ≠ 0 the angle of [[1,s],[0,1]]u has the s-derivative −u₂²/|[[1,s],[0,1]]u|² ≤ 0. So the lifts of the action on directions are non-increasing in s and increasing in the angle, and the same is true for all iterates. For s = 0 the direction (0,1) is fixed, so the rotation number is 0. Hence the continuous representative of ρ(𝖡_s) with the value 0 at s = 0 is non-increasing on all of ℝ. It agrees with ½𝗄(s) for s < 0 and with −½𝗄(s) for s > 0. This proof needs no assumption on the sign of 𝗉 and holds for every v. That 𝗄 is not constant near a point of the spectrum of 𝒦_x also follows from the fact that 𝗄 is the distribution function of the density of states of 𝒦_x, whose support is the spectrum.

**C. Herman's bound by convexity.** Let 𝖫(y) be the exponent of 𝖠(·+iy). It is convex in y. As y → +∞, e^{4πid(x+iy)}𝖠(x+iy) tends uniformly to [[sρ,ρ],[0,0]], which has a dominated splitting if sρ ≠ 0. So 𝖫(y) = 4πdy+log|sρ|+o(1). A convex function lies above its asymptote, hence 𝖫(0) ≥ log|sρ|. For η′ ≠ 0 the same argument with 6πd gives (ii).

## 6. Numerical tests (evidence, not proof)

The scripts are in `checks/window-audit-b/`, and their outputs in `checks/window-audit-b/logs/`. "Full operator" means H′ (or H) on a strip |n−m| ≤ 3, 4 or 7 around the line.

1. **Exact cocycle** (`t1`; λ = 10, 20, 40, ten sets of data, strip |n−m| ≤ 7). λ²sup|𝖭₀−𝗉| is 0.5 to 1.0, λ²sup|𝖭₁| about 0.26 to 0.48, and 𝖭₂, 𝖭₃ are of the order λ^{−4}, λ^{−6}. The iteration for (27.29) converges in 3 to 6 steps. λ²sup|σ| is 0.18 to 0.95. The identity in 27.10(ii) holds up to 10^{−15}. H′A = EA holds up to rounding at all types of points. For η = 0, u = 3, s = 1.5, sup|𝒜_s−𝖡_s| = 0.0087, 0.0022, 0.00055 for λ = 10, 20, 40.
2. **Position of the transition** (`t2`, `t2b`, `t2c`). For λ = 20, u = 2.02, ω = √2−1, where 𝗋_ω = 0.2174, the participation ratios (in sites) of the eigenvectors for boxes of length L = 500, 1000, 2000 are:

   | (E−f(0))/𝗋_ω | L = 500 | 1000 | 2000 | median decay rate at L = 2000 | mean of log\|μ\| |
   |---|---|---|---|---|---|
   | 0.90 to 0.95 | 97 | 183 | 377 | 0.001 | −0.063 |
   | 0.95 to 1.00 | 94 | 195 | 413 | 0.001 | −0.023 |
   | 1.00 to 1.05 | 33 | 30 | 28 | 0.023 | 0.021 |
   | 1.05 to 1.10 | 12.3 | 10.0 | 9.8 | 0.062 | 0.057 |
   | 1.4 to 1.6 | 4.3 | 4.3 | 4.3 | 0.44 | 0.45 |
   | 1.8 to 2.0 | 2.8 | 2.8 | 2.8 | 0.58 | 0.61 |

   So the transition of the full operator is at |E−f(0)| = 𝗋_ω already for λ = 20. For the golden mean and u = 2.1 the median decay rates near the maximum are 0.65 and 0.73 for λ = 20 and |μ| in [1.8,2) and [2,2.2), and 0.69, 0.76, 0.81 for λ = 60 and |μ| in [1.8,2), [2,2.2), [2.2,2.6); the values of log|μ| for these states are 0.63 to 0.69, 0.69 to 0.79, and 0.79 to 0.81.
3. **Herman's bounds** (`t3`). 22 random trigonometric polynomials of degree 1, 3, 5, both signs, η′ = 0 and η′ ≠ 0: the smallest difference between 𝖫_ω and the bound is 0.11. All bounds in 13(c) hold in 18 further tests.
4. **Conserved current** (`t4`). λ𝒥_N is constant up to 2·10^{−12}, and λ𝒥_N/j_N agrees with 1+σ(x_N) up to a constant factor 1.00000000, in 6 cases.
5. **Rotation number** (`t5`). ρ(𝖡_s) = ∓½𝗄(s) up to 5·10^{−5} for b = ±2.4 and 21 values of s; it is non-increasing in s.
6. **η ≠ 0** (`t6`; λ = 20, u = 2.1). For |η| = 1.2𝗋_ω/(πλ) all states near f(0) have participation ratios ≤ 2.9. For the factor 0.3 instead of 1.2 the exponent of (27.1) is between 0.011 and 0.27, and the participation ratios go up to 96. For the factors 0.05 and 0.01 there are extended states, and the computed exponent of (27.1) is at most 0.034 there.
7. **Condition (III)** (`t7`; f(−1) = f(0) = f(1) = 0.8λ). Participation ratios above 30 occur only for λ|E−f(0)| < 0.01, 0.01, 0.001 for λ = 10, 20, 40. So the window is much smaller than 1/λ, as Theorem 12 says.
8. **Lemma 27.7(3)** (`t8`; 60 digits, 𝖽_± with zeros). The residual of u_y is only at the indices n₀−K and n₀+K+1, of size e^{−0.5K} to e^{−1.7K}. (27.18) holds.
9. **s₊ and the spectrum beyond the threshold** (`t9`, `t9b`). μ(s₊) = 5.89, 3.36, 0.58 for b = 2.02, 2.1, 3.0; the lower bounds 2/(ϰ−4) are 5.11, 2.68, 0.35. The full operator has eigenvalues with λ(E−f(0)) → s₊: for b = 2.1, where s₊ = 15.176, the nearest value is 13.31, 14.91, 15.15, 15.175 for λ = 20, 60, 200, 10000, and for b = 2.02, where s₊ = 25.632, it is 18.49, 24.19, 25.48, 25.629. (The convergence is slow because g₀λ is small there.) For λ = 10000 the number of eigenvalues with |λ(E−f(0))−s₊| < 0.1 grows with the length L = 300, 600, 1200 of the box: 3, 8, 17 for b = 2.02 and 9, 18, 37 for b = 2.1.
10. **f(k+1) ≠ f(k−1)** (`t10`; λ = 20, 40), once with zeros of 𝖽₊ and once without. All states with |E−f(0)| > 𝗋_ω are localized (participation ratio ≤ 6.7), in agreement with Theorem 13(a). Extended states are found only for |E−f(0)| below about 𝗋_ω/2, and the exponent of (27.1) vanishes there. So for f(k+1) ≠ f(k−1) the bound 𝗋_ω seems not to be sharp; the text does not claim that it is.

## 7. Quoted theorems and literature

*Checked at the place of use.*

- [AJ], arXiv:0805.1761v1 (12 May 2008): Theorem 1.3 (p. 4), Theorem 2.2 (p. 8), Theorem 4.1(2) (p. 12), Theorem A.1 (p. 28), in the PDF and in the TeX source. They say what is used, and the hypotheses are satisfied, including the condition on 2ω.
- J. Bourgain and M. Goldstein, arXiv:math-ph/0011053v1 (1 November 2000): Lemma 1.1 and comments (2), (3) after Theorem 1. The credits are right.
- J. Bourgain and I. Kachkovskiy, arXiv:1811.09692v2 (24 December 2018): Theorem 2.3 excludes the energies |E−f(j)| < λexp(−(log λ)^μ), as quoted in Sections 25 and 26. Section 1 announces absolutely continuous spectrum for suitable phase differences near ½.
- [P412]: Theorem 1, Section 3 with Lemmas 12 to 18, and Theorem 15 (Eliasson's theorem, for every Diophantine exponent). They are used correctly.

*Is a sharp transition of this kind known for two interacting quasi-periodic particles?* I found no rigorous paper with such a result. I made two searches in arXiv on 30 December 2026 and went through the list of Kachkovskiy's papers there (23 entries, the latest is arXiv:2610.00733). The joint manuscript of Bourgain, Jitomirskaya and Kachkovskiy is not there. The announcements are qualitative: the AMS abstract 1137-47-103 (received 29 January 2018; I read an archived copy) says that for a difference of the phases "close to pi/2" the "droplet band has some ac spectrum", without a threshold. The papers of Jitomirskaya and Kachkovskiy and of Kachkovskiy, Parnovski and Shterenberg in this list treat other operators (mainly one-particle operators with monotone potentials). In physics there are effective equations and thresholds for bound pairs in equal potentials (finding 8), and numerical work on two particles in the Aubry–André potential, for instance arXiv:1112.3847v1 (16 December 2011), arXiv:1509.02788v2 (29 October 2015) and arXiv:2611.13553v1 (10 November 2026); of these I read only the abstracts. As far as I can see, the credits in item 7 are right, and the statement "I have not found localization results for energies at the distance C/λ from f(k)" is justified. My search was limited, too.

## 8. What was not checked

- The numbered statements of Sections 1 to 26 and of [P412], and the theorems of Avila and Jitomirskaya, Eliasson, Bourgain and Goldstein, are taken as given. I read their statements, and the proofs of the older statements where the present text uses them in a changed form (listed in Section 4).
- Explicit constants were not computed.
- The numerical tests are for finite boxes and strips, in double precision except for test 8.
- 27.2 to 27.4 are the main part of another auditor. I read them completely and compared them with the older proofs, but with less care than my own part.
