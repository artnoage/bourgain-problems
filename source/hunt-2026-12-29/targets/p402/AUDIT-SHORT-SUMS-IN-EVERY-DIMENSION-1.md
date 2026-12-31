*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text, and that had audited `NOTE-SHORT-SUMS-OVER-FUCHSIAN-GROUPS.md` before. No human has checked it. The object is the first version of `NOTE-SHORT-SUMS-IN-EVERY-DIMENSION.md` (Sections 0 to 3; Sections 4 to 6 as second reader). It found no gap; the proof of Theorem 1 is complete as it was written. Its findings F1 to F8 concern a hypothesis of the quoted statements that was not mentioned, three places in the first paragraph that said a little more than is proved, wording and notation. They are carried out in the published version, in part with the words of the second report or of the author. For F5 the letters stay and a sentence explains them; of the double letters in F6 only the two polynomials of 3.7 are changed. The optional remark R1 stands now at the end of Section 4. R2 is not used, but the note refers at the end of 3.7 to the second derivation in Section 4.2 of the report. The letter 𝐡 is a sans-serif h in the original report and in the audited version. The programs are in `checks/short-sums-every-dimension-1`. sha256 of the original report: 7ff7b7f38d9a25519adbcfaeebf09d5e317609a5a60dd82242c696c03836ed6a.*

# Audit of `NOTE-SHORT-SUMS-IN-EVERY-DIMENSION.md`, Sections 0 to 3, and Sections 4 to 6 as second reader (auditor 1 of 2)

**Object.** `NOTE-SHORT-SUMS-IN-EVERY-DIMENSION.md`, first version, 39713 bytes, sha256 `9bf32b1c0c4797bf0cf45c921bf56db355a4b6ca341ccf2b0f0ddf3826c8ddba`.  
**My part.** Sections 0–3 (Lemmas 3–7, Theorem 1) line by line, three times; Sections 4–6 as second reader.  
**Read besides.** ALLDIM = `NOTE-EVERY-DIMENSION.md` (sha256 `a0f7cbf5…`): Section 0, the reduction at the end of Section 1, Sections 2, 3 and the first lines of 4; OBS and SF in the published versions; the proposed texts for the sheet of the problem, for OBS and for SF once. No search of the literature was made. I have seen no other report on this text.

## 1. Verdicts

| Place | Verdict |
|---|---|
| Section 0 (definitions, statements), first paragraph | VALID WITH MINOR FIXES (F2, F4) |
| Section 1, (1.1)–(1.7) | VALID WITH MINOR FIXES (F1: a hypothesis of the source is not mentioned) |
| Lemma 3 | VALID |
| Lemma 4 | VALID |
| 3.1 (constants), 3.2 | VALID |
| Lemma 5 | VALID |
| Lemma 6 | VALID |
| Lemma 7 | VALID |
| Theorem 1 (with 3.5–3.7) | VALID |
| **Sections 0–3 as a whole** | **VALID WITH MINOR FIXES** |
| Second reader: Proposition 2 | VALID |
| Second reader: Lemma 8, Corollaries 3, 4, 5 | VALID |
| Second reader: Section 6 | VALID WITH MINOR FIXES (F7) |

I found no gap. The proof of Theorem 1 is complete as written, and I confirm the two steps that carry it, Lemma 4 and 3.7, by second derivations (Section 4 below). All corrections concern one remark on a quoted hypothesis, the wording of the first paragraph, and notation.

## 2. Findings

**F1. Section 1, (1.1)–(1.4). Minor: a hypothesis of the quoted statements is not mentioned.** ALLDIM says at the end of its Section 1: "In §§2–5 we assume d ≥ 3". The formulas (2.1), (2.2) and Lemmas 1 and 3 stand in Sections 2 and 3 there. The note uses them for d ≥ 2, and Corollary 5 for p=2 rests on the case d=2. I went through these proofs: they do not use d ≥ 3. ALLDIM says so itself at the beginning of its Section 4 ("This is the only place where d ≥ 3 is used"). Theorem A(a) is stated for all d ≥ 2 (for d=2 it is quoted there from P402, Theorem 3). *Add at the beginning of Section 1:*

> (ALLDIM assumes d ≥ 3 in its Sections 2 to 5. The proofs of (2.1), (2.2) and of Lemmas 1 and 3 there do not use this, so they hold for all d ≥ 2. Theorem A(a) is stated for all d ≥ 2.)

**F2. First paragraph. Minor: at three places it says a little more than is proved.** (i) In Theorem 1 the saving depends also on γ. (ii) The same is missing in "For δ_Γ ≥ d−1+η the saving depends only on d, κ and η". (iii) "the estimate is true for groups with exponent ≥ p−1+η" does not exclude cocompact groups (δ₁=p), which are not treated (Section 6, 2(iv)). *Corrected text:*

> The present text does the same for convex cocompact, not cocompact groups Γ of isometries of H^{d+1}, d ≥ 2. The saving depends only on d, on κ, on the exponent α(Γ), which measures how little mass the limit set has near round (d−1)-spheres, and in Theorem 1 also on the dimension γ of the measure ν. […] For δ_Γ ≥ d−1+η the saving depends only on d, κ and η (in Theorem 1 also on γ). […] the estimate is true for groups that are not cocompact and have an exponent ≥ p−1+η, uniformly.

**F3. Lemma 4, statement. Cosmetic: a dependence is not written.** The constant C comes from (1.4) with α₁=α₀/2 and from (1.5) with κ_F(d,α₀), so it depends also on α₀. This is harmless, because C in Theorem 1 may depend on α₀. *Corrected text:* "there is C=C(Γ,α₀,J)".

**F4. Section 0, the parenthesis after the definition of α(Γ). Cosmetic.** "In ALLDIM only spheres are mentioned" is not right: ALLDIM defines "sphere" as "a round (d−1)-sphere in R^d or a hyperplane (radius ∞)". *Corrected text:* "(This is the definition of ALLDIM, where hyperplanes are counted among the spheres.)"

**F5. Lemma 6, 3.5–3.7: the letter c. Cosmetic.** By Section 0 the constants c never depend on T. From Lemma 6 on, c=½T^{-4kn₁ε} is a fixed number that depends on T; it is used in this sense in 3.5, 3.6 and (3.3). In 3.7 c is again a generic constant ("|u| ≥ c", "≥ cθ² ≥ cT^{-2σ}"). *Corrected text:* write b=½T^{-4kn₁ε} and b_\*=b²T^{-4ε} for c and c_\* in Lemma 6, 3.5, 3.6 and (3.3).

**F6. Other double notation. Cosmetic.** Q_0 is the first cube, Q_0(X) a polynomial in 3.7, and Q₀ the exponent (1+2/κ)^d; in print the three symbols look the same. *Suggestion:* other letters for the exponent (for example M) and for the two polynomials of 3.7. Two meanings each have also γ (exponent, group element), ν (measure, index in ∂\_νP), β (function, multi-index), σ (signs, exponent), θ, η, q, N and S. I found no place where this leads to a mistake.

**F7. Section 6, item 1, last parenthesis. Cosmetic.** "(SF, Corollary 2, is the case p=1, for every δ₁>0.)" SF has δ<1. *Corrected text:* "for every δ₁∈(0,1)".

**F8. Trivial.** (i) 3.4: for complex v the expression |v|² has to be read as Σv_j². (ii) Proof of Lemma 3: "distance ≤ w" and the open neighbourhood H^{(w)}: enlarge the C in w. (iii) 3.1: say "the smallest k", "the smallest n₀", so that the numbers are functions of d,α₀,κ,γ.

**R1. Optional remark on Proposition 2 (no error).** If all functions z of (a) are admitted, the same construction gives more: *ε ≤ κα(Γ)*. Take T_n=ρ_n^{-1/κ}, z(y)=x(y) on Λ∩S^{(ρ)} and z(y)=y elsewhere, with the a, β, ν of Section 4. Then |z(y)−y| ≤ ρ_n=T_n^{-κ}, the phase is exactly T(A(w)+B(x(y))), and the integral is ν(𝖶)μ(S^{(ρ)}) ≥ cnT_n^{-κα′}. The statement of the note, with z(y)=y, is right as it stands. The number ε of 3.1 is far below κα₀, so there is no contradiction.

**R2. Optional.** With the second derivation 4.2 below, the directions ω_i, the determinant and the d-fold reconstruction in 3.7 are not needed.

## 3. Ten groups of questions, (a) to (j)

**(a) (1.1)–(1.5).** (1.1), (1.2), (1.4) are (2.1), Lemma 1(i), the first bound of Lemma 1(ii) and Lemma 3 of ALLDIM, with the same quantifiers; constants depend on Γ (and K, α₁). (1.3) stands in the proof of Lemma 1(iii) there, as the note says. (1.5) follows from the definition of κ(Γ) in ALLDIM: the bound CT^{-κ} is required for every neighbourhood U and every c₁>0, with one C for all real φ∈C²(U) and all g∈C¹(U) with ‖φ‖\_{C²}+‖g‖\_{C¹} ≤ c₁ and |∇φ| ≥ 1/c₁ on supp g. So the decay is uniform in the C² norm. By Theorem A(a) κ(Γ) ≥ c(d,α₀)>0. The property passes to smaller exponents, so half of c(d,α₀) is admissible, and it depends on d and α₀ only (for d=2 too: ALLDIM takes δ₀=min(α₀,1) in P402, Theorem 3). α(Γ) is the same number, by definition (F4).

**(b) (1.6), (1.7).** Correct. Σψ_i=1−∏(1−ϑ_i) telescopes; the balls B(x_i,2r) cover the r-neighbourhood of E by maximality; near a point at most C(d) of the ϑ_j are not 0, so the derivatives are bounded for any order of the indices. If v_i=v_{i′}, both x_i and x_{i′} are within Cr of p_{v_i}, so the multiplicity is bounded. If |v_ix−x_i| ≤ 5r, then λ_{v_i}/|x−q_{v_i}|=|v_ix−p_{v_i}| ≤ Cr with λ_{v_i} ≥ r/C, which gives c₂; the formula holds in H^{d+1} as well.

**(c) Lemma 3.** Correct. *Small coefficients:* then the constant coefficient is ±1 and |F| ≥ ½ on B(0,2). Otherwise a coefficient a_β, β≠0, exceeds c_n, and with β_i ≥ 1 the coefficient β_ia_β of ∂\_iF is ≥ c_n without cancellation. *N₁:* induction for ∂\_iF/|∂\_iF|\_∞ with g/c_n in the place of ϵ. *N₂:* Taylor's formula gives |⟨∇F(v),v′−v⟩| ≤ 2ϵ+C(r/h)² ≤ Cϵ, and |∇F(v)|>ϵ^{1/4}, so x′ is within w=Cϵ^{3/4}h of a hyperplane through x; w ≤ r for ϵ ≤ ϵ₀, and for ϵ>ϵ₀ the bound is trivial. (1.4) is used at the centre x∈N₂ ⊂ Λ with radius r ≤ 1. The number of balls is ≤ C(h/r)^δ. *Exponents:* a_{n−1}/4=a_n and α₁/4 ≥ a_n for n ≥ 1. *Uniformity:* x₀ and h enter only through (0.1) and (1.4), which are uniform for x∈Λ and all radii ≤ 1.

**(d) Lemma 4.** Correct. *Order of the constants:* C₃ comes from (1.1), (1.3) and c₂; after it c₁ ≤ min(1/(2C_JC₃),1/C₃). *Bad i:* |∇P| ≤ ρR+C_JR·2C₃τ ≤ 2ρR on supp ψ_i. The coefficient of size R sits at some β≠0, and β_ν ≥ 1 gives |∂\_νP|\_∞ ≥ R. So Σ_{i bad}ψ_i ≤ 1 is supported in {|∂\_νP| ≤ 2ρ|∂\_νP|\_∞}, and Lemma 3 with degree J−1 applies. *Other i:* on |x−q| ≥ c₂/2 the point vx stays in B(x_i,C₃r), where |∇P| lies between ½G₀ and (3/2)G₀. Hence |∇φ| ≍ (λ_v/h)G₀/(τG₀) ≍ 1, |φ| ≤ C, and |D²φ| ≤ C(τ²R+τG₀)/(τG₀) ≤ C(τ/ρ+1)=C(c₁+1). g vanishes for |x−q|<c₂ and is C¹ by its formula for |x−q|>c₂/2, so it is bounded in C¹(U). The cut-off of φ acts only where |x−q|<¾c₂, away from supp g. ξ ≥ c₁R^{1/2} ≥ 1. The number of terms is ≤ Cτ^{-δ}, each is ≤ Cr^δξ^{-κ_F}, and τ^{-δ}r^δ=h^δ. ε_F=min(κ_F/2,a_{J−1}/4) depends on d,α₀,J only. *Attempts to break it:* Section 5.

**(e) 3.1.** The order is κ′, Q₀, k; then m_hi, m_lo, J, c₀, η, σ; n₀; ε_F; ε. The choice is not circular: ε_F needs only d,α₀,J. I checked every inequality at the place where it is used, in exact rational arithmetic, in 864 cases (d=2,3 with κ from 1 to 3/100, d=4 with κ ≥ 1/7, also with non-integer 2/κ; γ down to 1/100; α₀ down to 1/1000; ε_F as a parameter, since it enters only through the upper bound for ε): no failure. The places are: 1−m_lo(J+1) ≤ −1; c₀+m_hi−κ=−3κ/8 ≤ −c₀; 2ε−σγ<−4kn₁ε; one interval for |β| ≥ 2/κ; min(ηε_F,c₀)>(8kn₁+4)ε; J(m_i−m_{i+1})+η ≤ ¾c₀; η−½+4σ(k−1) ≤ −1/5; the final count. T₀ depends on Γ,C₀ and the four numbers only, not on a,z,β,ν.

**(f) 3.2, Lemma 5.** Correct. A_j, j ≥ i, is constant on the cubes of 𝒫_i, so {i_w=i} is a union of such cubes and ∫\_{i_w=i}ξ_w=∫\_{i_w=i}A_i. Half-open cubes are disjoint and nested, so mass on boundaries plays no role. μ(N) ≤ Cn₁T^{-4ε}, because 𝒫_i has ≤ Ch_i^{-δ} elements. One point y_\* for all w∈𝖶\* comes from Fubini's theorem, at the price ν(𝖶\*) ≥ T^{-2ε}/16. y_\*∉N gives the lower bound for μ(Q_i). (3.1) needs one y′∈Q_i with a(y′)≠0, which exists as A(Q_i;w)≠0, and 5𝐡_i ≤ (2C₀)^{-1}.

**(g) Lemma 6.** Correct. First claim: independence of the y_i, Jensen's inequality for the power 2k, and Φ_i ≤ 1. Second claim: c ≤ ∫Φ_idλ=𝖤_i[F], Cauchy–Schwarz, and 1_{Q_i} ≤ χ_i. The positivity of |F|² is what allows the larger weight; the price is h_i^δ/μ(Q_i) ≤ T^{4ε}. F is defined on supp χ_i, also where a(y)=0, because (3.1) is stated for the ball and not only for Q_i. All functions are Borel by Fubini's theorem; so are 𝒢, 𝒢_i and the section 𝒢″.

**(h) 3.4, Lemma 7.** Correct. With s=(Σv_j²−2⟨v,p⟩)/N, |s| ≤ ½ for complex |v| ≤ 2/C₆, so the homogeneous parts of ½log(1+s) of degree m are ≤ C(C₆|v|/2)^m, uniformly in w because (2C₀)^{-2} ≤ N ≤ C. The error is T·T^{-m_lo(8k+1)}=T^{-1−1/(4k)}. For z(y)→y one needs N_i ≤ T^{c₀} and 𝐡_i^{-1} ≤ CT^{κ/2}. The constant term of the expansion drops out in the absolute value.

**(i) 3.5, 3.6.** Correct. For 1 ≤ |β|<2/κ there are ≤ 1+CT^{1−c₀}𝐡_0^{|β|} ≤ CT intervals, and the number of these β is <⌈2/κ⌉^d ≤ Q₀. For |β| ≥ 2/κ the length T^{c₀−1}𝐡_0^{-|β|} ≥ cT^{c₀} exceeds the range. So the loss is T^{-Q₀} with Q₀ chosen before k; this is why kκ′γ ≥ Q₀+3 is possible. (𝐡_{i+1}/𝐡_i)^{|β|} ≤ (𝐡_{i+1}/𝐡_i)^J because the quotient is ≥ 1, and it is ≤ 2T^{m_i−m_{i+1}}.

**(j) 3.7.** Correct. |1−tu_ω|²N=N−2t⟨ω,p⟩+t² is (3.2) in the direction ω. The 2k numbers u_l,ū_l have power sums 2ΣRe u_l^j; Newton's identities give coefficients within CT^{η−1/2}. |u−ū′| ≥ |u−u′| holds in the closed upper half-plane, also for real u. *Separation:* the proof uses only q,q′ ≥ 0, in |q²−q′²| ≥ |q−q′|². It covers boundary points (q=q′=0: |p−p′|=θ) and points one above the other (p=p′: |N−N′| ≥ θ²). *Directions:* the set of (ω_i) with |det| ≥ c₅ has measure ≥ ½, the exceptional set has measure <½, and c₅ depends on d and k only; if p(w_l^0)=p(w_{l′}^0) the condition is empty. *Reconstruction:* 1/u gives ⟨ω,p⟩ and N, Lipschitz for |u| ≥ c; |q²−H| ≤ CT^{-1/10} because q² ≥ 0; |q−H^{1/2}|² ≤ |q²−H|. The centres (p̃,H^{1/2}) lie in 𝖧, and the radius is between T^{-κ} and 1, so (b) applies. The final comparison of exponents is right, with room ≥ 2−o(1).

## 4. Second derivations

**4.1 Lemma 4: pull-back to the unit scale, then cells of size R^{-1/2}.** *Step 1.* Let h ≤ r_Γ (for larger h omit this step). Take g∈Γ from (1.3) with λ_g ≍ h, |p_g−x₀| ≤ Ch. If gζ∈B(x₀,2h), then |ζ−q_g|=λ_g/|gζ−p_g| ≥ c. By (0.1)

 ∫χ(x)e^{iP((x−x₀)/h)}dμ(x)=h^δ∫G(ζ)e^{iRF(ζ)}dμ(ζ), G=h^{-δ}(χ∘g)|g′|^δ, F(ζ)=R^{-1}P̃(J(ζ−q_g)), P̃(u)=P((p_g−x₀)/h+(λ_g/h)O_gu).

The affine map in P̃ and its inverse are bounded, uniformly in x₀ and h. So the largest non-constant coefficient of P̃ is between R/C and CR; G is bounded in C¹ and vanishes for |ζ−q_g|<c; F is bounded in C³ on 𝖣={ζ∈U: |ζ−q_g| ≥ c/2}. The parameters x₀,h enter only through bounded data. This also explains the uniformity in Lemma 3.

*Step 2.* |∇F(ζ)|=R^{-1}|ζ−q_g|^{-2}|∇P̃(J(ζ−q_g))|. Take ν with |∂\_νP̃|\_∞ ≥ R/C. Then H(v)=R^{-1}|v|^{2(J−1)}∂\_νP̃(v/|v|²) is a polynomial of degree ≤ 2(J−1) with |H|\_∞ ≥ c, since ∂\_νP̃↦H is linear and injective on polynomials of degree ≤ J−1. By ALLDIM, Lemma 4(i), μ{ζ∈Λ∩𝖣: |∇F(ζ)| ≤ 2ρ} ≤ Cρ^a, a=4^{-(2J−2)}α₁, α₁=α₀/2.

*Step 3.* Let τ=R^{-1/2}, ρ=R^{-1/4}, and take the cells of size τ, ψ_i, v_i of (1.6), (1.7) with E=Λ∩supp G. The cells with |∇F|<ρ somewhere on B(x_i,C₃τ) have |∇F| ≤ ρ+Cτ ≤ 2ρ on supp ψ_i and contribute ≤ Cρ^a. For the others put ξ=Rτ|∇F(x_i)| ≥ R^{1/4}. After the substitution ζ→v_iζ the phase ξ^{-1}R(F(v_iζ)−F(x_i)) has gradient ≍ 1 and second derivatives ≤ C(Rτ²+ξ)/ξ ≤ C. By (1.5) each cell gives ≤ Cτ^δR^{-κ_F/4}. Hence

 |∫χe^{iP((x−x₀)/h)}dμ| ≤ Ch^δ(R^{-κ_F/4}+R^{-a/4}).

This is Lemma 4 with another ε_F(d,α₀,J). No small constant c₁ is needed.

**4.2 The last step of 3.7, directly in R^{d+1}.** Let y_\*=0. For v∈C^d let v²=Σv_j², and ℓ_w(v)=1+(v²−2⟨v,p(w)⟩)/N(w), so |v−w|²=N(w)ℓ_w(v) for real v. For D,D⁰∈𝒢_{n₁} with the same w_{k+1},…,w_{2k} let F_D=∏\_{l ≤ k}ℓ_{w_l}, a polynomial of degree ≤ 2k with F_D(0)=1. The Taylor coefficients of G=log F_D−log F_{D⁰} at 0 are 2(P_β(D)−P_β(D⁰)), so by (3.3) they are ≤ CT^{η−1/2} for 1 ≤ |β| ≤ 2k. Since F_D−F_{D⁰}=F_{D⁰}(e^G−1) has degree ≤ 2k, *all* its coefficients are ≤ CT^{η−1/2}.

Fix l, put p=p(w_l), q=q(w_l), and let e∈R^d be a unit vector. At v=p+iqe we have v²−2⟨v,p⟩=−|p|²−q²=−N(w_l), so F_D(v)=0 and |F_{D⁰}(v)| ≤ CT^{η−1/2}. For w′=w_{l′}^0 with p′,q′, and Δ=p−p′,

 N(w′)ℓ_{w′}(v)=|Δ|²+q′²−q²+2iq⟨Δ,e⟩.

Choose e with |⟨p−p(w_{l′}^0),e⟩| ≥ c(d,k)|p−p(w_{l′}^0)| for all l′ ≤ k. Then |N(w′)ℓ_{w′}(v)| ≥ cf, f=||Δ|²+q′²−q²|+q|Δ|. *Claim: θ²:=|w_l−w′|²=|Δ|²+(q−q′)² ≤ 2f for q,q′ ≥ 0.* If q ≥ |Δ|, then |Δ|² ≤ q|Δ|, so |Δ|² ≤ f and (q−q′)² ≤ |q²−q′²| ≤ ||Δ|²+q′²−q²|+|Δ|² ≤ f. If q<|Δ|, then q² ≤ q|Δ|, so |Δ|²+q′² ≤ ||Δ|²+q′²−q²|+q² ≤ f, and θ² ≤ |Δ|²+q′²+q² ≤ 2f. Hence

 ∏\_{l′ ≤ k}|w_l−w_{l′}^0|² ≤ CT^{η−1/2}.

With |w_l^0−w_{l′}^0| ≥ T^{-σ} the nearest w_{l_1}^0 satisfies |w_l−w_{l_1}^0|² ≤ CT^{η−1/2+2σ(k−1)} ≤ CT^{-11/32}. So every w_l lies in one of k fixed balls of radius CT^{-11/64} ≤ CT^{-κ′}, and the count at the end of 3.7 gives the same contradiction. This confirms 3.7. It holds for d=1 too.

## 5. Attempts to break the statements

All numerics are for d=2, in double precision, with two groups generated by inversions in disjoint circles, and with μ computed from the transfer operator (total mass and second moments stable to about 10^{-6}): GA (circles of radius 1 around (±1.2,±1.2) and of radius 0.6 around 0; δ=0.95978) and GB (four circles of radius 0.92 nearly on a line; δ=0.55554). They are evidence, not proof.

**Lemmas 3 and 4.** *Uniformity:* for lines, products and powers of lines, circles and polynomials in one variable through points of Λ, the largest values of h^{-δ}μ{|F| ≤ ϵ} over 10 points x₀ for h=0.1 and 0.01 are at most 4.3 times those for h=1 (ϵ ≥ 2^{-9}); the values of h^{-δ}|∫χe^{iP}dμ| at R=5000 for h=1 and for h=0.03 differ by a factor ≤ 4.1. *Zero sets with much mass:* the circle K={|x|²=1.88} is orthogonal to the four outer circles of GA and contains the limit set of the subgroup of these four inversions, whose exponent is s₄=0.63463. So μ(K^{(ρ)}) ≥ cρ^{δ−s₄} and α(GA) ≤ δ−s₄=0.325. For F_h(v)=(|x₀+hv|²−1.88)/h (normalised) the slopes of h^{-δ}μ{|F_h| ≤ ϵ} for ϵ from 2^{-5} to 2^{-11} are 0.319, 0.329, 0.320 for h=1, 0.1, 0.01 (expected 0.325), and the values have the same size (0.042, 0.032, 0.047 at ϵ=2^{-11}). For P=RF_h^J, J=1, 2, 4, the slopes of h^{-δ}|∫χe^{iP}dμ| for R from 100 to 2·10⁴ are −0.44, −0.28, −0.12 for h=1, −0.31, −0.13, −0.08 for h=0.1, −0.33, −0.16, −0.08 for h=0.01, to be compared with −0.325/J. *One variable, large J:* for P=R(⟨e,v⟩−t)^J with a line that carries much mass (GB, mass of the ρ-strip about ρ^{0.41} to ρ^{0.46}) and R up to 10⁸ the decay sets in very late, and at the end of the range it is of the order R^{-α/J} or slower (J=2: slopes −0.19 and −0.22; J=4: −0.06 and −0.09; J=8: −0.03 and −0.00, where the integral is still more than 80 per cent of the trivial size). This is expected, because P is bounded on a strip of width R^{-1/J}; so ε_F has to depend on J. Lemma 4 allows this, and its ε_F ≤ 4^{-(J−1)}α₀/8 is far below α₀/J.

**Theorem 1 with adapted coefficients.** GA, cells of diameter ≤ T^{-κ}, ν = M=T^{κγ} point masses (as concentrated as (b) allows), α and β optimised by alternating maximisation, then also all z (|z(y)−y| ≤ 2T^{-κ}) and all w (within T^{-κ}) by random search. This is a local search, so the values are lower bounds for the supremum. "Arc": z on K where possible, w on the dual arc of Section 4 of the note. "Random": w in the half-space; "boundary": w∈Λ in the inner disc, z in the outer ones. Fitted exponents of |S| in T:

| κ, γ, largest T | arc: α,β / also z,w | κ(δ−s₄) | random | boundary | κγ/2 |
|---|---|---|---|---|---|
| ½, 1, 10⁵ | −0.164 / −0.167 | 0.163 | −0.248 / −0.245 | −0.256 / −0.241 | 0.25 |
| ¾, 1, 10⁴ | −0.268 / −0.267 | 0.244 | −0.401 / −0.365 | −0.357 / −0.312 | 0.375 |
| 0.3, 1, 10⁶ | −0.089 / −0.075 | 0.098 | −0.153 / −0.132 | −0.148 / −0.132 | 0.15 |
| ½, ½, 10⁵ (M ≤ 18) | −0.118 / −0.074 | 0.163 | −0.134 / −0.098 | −0.150 / −0.097 | 0.125 |

So the best attack I found is the one of Proposition 2, in the sharper form R1 (z moved onto the sphere). Random signs β_b or α_𝐚 give the other two necessary conditions ε ≤ κγ/2 and ε ≤ κδ/2. Moving z and w gains a factor <2.5 at the sizes tested. All this is compatible with Theorem 1, whose ε is much smaller.

**ν on few balls.** By (b) with ρ=T^{-κ} a set of ν-mass m needs ≥ mT^{κγ}/C₀ balls of radius T^{-κ}, and this is exactly what the final count in 3.7 contradicts. Without the condition on ν(B(w,ρ)) the theorem is false (one point w, a(y)=e^{-iT log|z(y)−w|}). One can also try to align the phases of N points z_𝐚 and M points w by moving the points inside their balls. A count of degrees of freedom (NM conditions, about (N+M)log T free digits) suggests that this works, apart from special configurations like the arc, only for min(N,M) ≤ C log T, far below powers of T. This is a heuristic remark, not a proof; the random search does not contradict it.

**Elementary steps.** (3.2), u_ω and (4.1) hold to 10^{-13}. The smallest value of f/θ² on a grid is 0.50. An adversarial search over configurations with 1 ≤ |w−y_\*| ≤ 2 (k=1,2,3, also q=0) finds ∏|w_l−w_{l′}^0|²/max|P_β(D)−P_β(D⁰)| bounded (15, 255, 4550), as 4.2 says. In finite random models of Lemmas 5 and 6 (400 trials) no inequality of the proofs is violated.

## 6. Sections 4–6 as second reader

*Proposition 2.* Correct. For a sphere, s²+q²+R²=2A₀s on the circle gives |x−w|²=2s(A₀−⟨x−x_c,e⟩), and s ≥ A₀−1>0. The centre is within 1 of x_1, so C₀=R₀+4 does not depend on n. |T log|y−w|−TA−TB| ≤ 2ρT=½. The negation of the definition of α(Γ) is taken correctly (one R₁, all n). The two consequences after the proposition are right: ALLDIM, Theorem B gives κ(Γ) ≤ η with δ_Γ=δ exactly for 0<δ ≤ d−1, and by Theorem A(a) α(Γ) is then small.

*Lemma 8.* Correct. The derivatives of Θ_i are bounded because v_i contributes a factor t for each factor t^{-1} of ψ_i. The classes 𝒬′ make the sets E_g disjoint. ν(B(w,ρ)) ≤ Cρ^δ for ρ ≥ T^{-κ₁} uses t ≤ KT^{-κ₁}. The poles are avoided by the partition 𝖪_a, and the hypothesis on |w−y| is needed only where a(y)≠0.

*Corollaries 3, 4.* Correct. The map (i,g)→v_ig is used with weights ψ_i that sum to 1, so nothing is counted twice. (5.3) and (5.5) agree with direct computation for 3000 random pairs. In 5.3 both cases of |ψ_i(Z_γ)−Θ_i(Z_g)| ≤ Cs² are right, and the error Ts²=T^{1−2κ₁} is where κ>½ is needed. T_1=2(T+θ) lies in [3T/2,5T/2], so Lemma 8 applies with a larger K. 5.4: the counting bound needs X ≥ |θ|^κ for 1 ≤ |θ| ≤ T, which holds. For GA and X=3000 the two sums stay at the size of random sums for T from 10 to 2·10⁷ (for Corollary 3 one has to take into account that the symmetries of GA and λ_γ=λ_{γ^{-1}} give each value λ_γ a multiplicity of about 16).

*Corollary 5.* Correct: d=p, κ=½+θ₀<1, δ_\* ≥ δ₁, and α(G) ≥ δ₁−(p−1) ≥ η. Passing to G^{(D)} changes neither μ nor α.

*Section 6.* Correct, apart from F7. (3) of OBS gives the exponent 3qε and the error T^{-2θ₀}, because S_k(δ_Γ) ≤ C. The case δ₁<p−1+η uses δ_Γ−δ₁ ≥ η and ½+θ₀ ≥ ½. The list of what is not proved is complete as far as I can see.

*The proposed texts for the sheet, for OBS and for SF (not my part).* The quoted passages of OBS and SF agree with the published files. In items 1 and 2 "exponent at least p−1+η" should be "exponent in [p−1+η,p)", as in item 3, because cocompact groups are not treated. I did not check the quotation from the sheet.

## 7. What was not checked

The proofs of Theorems A(a) and B of ALLDIM and of Theorem 3 of P402 (used for d=2); I checked their statements and the way they are used. The statements of OBS were checked only as quotations. No explicit constants, no literature. The numerics cover d=2 only, except for the constants and the algebra.

The programs and their outputs are in `checks/short-sums-every-dimension-1`.
