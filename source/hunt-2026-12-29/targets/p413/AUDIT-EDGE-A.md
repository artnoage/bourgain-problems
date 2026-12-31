*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is version 1 of the text that is published here as `NOTE-EDGE.md`; the findings are corrected in the published version. The letter for f/λ is written 𝔣 here, as in the published version. sha256 of the original report: 770ab251ea602ea1b178e2c334a49d1920f88639e722da66d6c456601c2b4378.*

# Audit of `NOTE-EDGE.md` (Section 28): Subsections 28.2 to 28.5 and 28.10

**Object.** `NOTE-EDGE.md`, version 1, 81245 bytes, sha256 9093e966bde2977d5720b10536cf7e802a90ac5b7bdb38ef739cee2a6241e6ad (hash checked). My part is 28.2–28.5, 28.10 (Corollary 23), and what belongs to them in 28.1 and 28.11. Section 27 is taken as given, except 27.10(1), (2), that is (27.24)–(27.30) with Lemmas 27.9 and 27.10. These I checked with their proofs, for the operators H′\_{ω′,t} and for general v and 𝔣. I have read the author's list of two corrections, which was written after version 1; they do not touch this part. I have not looked at the report of any other reader.

**Result.** I found no gap, and no error in a statement or in a proof of this part. One explanatory remark is false (28.11, item 2, and the same idea in 28.1); no proof uses it. Three other places need a few words more. Lemma 28.3, the most critical step, is confirmed by a second derivation that uses no rational frequencies (Section 4) and by numerical tests (Section 5). For the orthogonality relation (28.13) I give a second proof in Section 3(f).

## 1. Verdicts

| Statement | Verdict |
|---|---|
| 28.2: transfer of 27.10(1), (2) to H′\_{ω′,t}, with (28.2)–(28.5) | VALID WITH MINOR FIXES (finding 2) |
| Lemma 28.1 | VALID |
| 28.3 and Lemma 28.2 | VALID |
| (28.6), (28.7) | VALID |
| Lemma 28.3 | VALID |
| Remark on the sign of the rotation number (end of 28.4) | VALID |
| Proposition 28.4 | VALID |
| Corollary 23(a), (b), with (28.15) and (28.16) | VALID |
| The parts of 28.1 and 28.11 that belong to these subsections | VALID WITH MINOR FIXES (findings 1, 3, 4) |
| **This part as a whole** | **VALID WITH MINOR FIXES** |

All fixes concern wording. No statement, constant or proof step has to be changed.

## 2. Findings

### Finding 1. 28.11, item 2, first sentence; also 28.1, "Idea of the proof"

*Text:* "The cocycle 𝒜_s does not come from a difference equation of the second order, so eigenvalues cannot be counted by the sign changes of solutions."

*What is wrong:* both halves are false. Write 𝗎_n = 𝗎_s(x_n), 𝗐_n = 𝗐_s(x_n), σ_n = σ(x_n), 𝗌_n = 𝗌_λ(x_n). For λ ≥ C the function 𝗎_s has no real zero, because it is close to 𝗉. Insert J_n = (a_{n+1}−(1+𝗐_n)a_n)/𝗎_n into J_n−J_{n−1} = 𝗌_na_n, multiply by 1+σ_n and use (28.5). The result is

  (𝒥_sa)\_n := b_na_{n+1}+b_{n−1}a_{n−1}−d_na_n = 0, b_n = (1+σ_n)/𝗎_n, d_n = b_n(1+𝗐_n)+(1+σ_n)(1/𝗎_{n−1}+𝗌_n).  (J)

For real s this is a real symmetric three-term recursion. The b_n have a constant sign, and ∂\_s𝒥_s = −1+O(λ^{−1}). So Sturm theory applies to 𝒥_s, and the number of sign changes of (a_n) per unit length does give the density of states (Section 4; see also test 5 in Section 5).

*What is true:* the coefficients of 𝒥_s depend on s in a non-linear way. So 𝒥_sa = 0 is not the eigenvalue equation of one difference operator, and theorems on such operators cannot simply be quoted.

*How serious:* the remark is wrong, but nothing depends on it.

*Corrected text, 28.11, item 2:* "For fixed s the cocycle 𝒜_s can be written as a symmetric three-term recursion for (a_n), but the coefficients depend on s in a non-linear way. So it is not the eigenvalue equation of a difference operator, and the known relation between the density of states and the rotation number cannot be quoted. Here the eigenvalues are counted, for rational frequencies, by the trace of one real 2×2-matrix."

*Corrected text, 28.1:* "There is no Sturm theory for the two-particle operator itself, and the cocycle does not come from the eigenvalue equation of a difference operator of second order (it can be written as a three-term recursion, but with coefficients that depend on the energy in a non-linear way); so the known criteria for absolutely continuous spectrum cannot be quoted."

### Finding 2. 28.2, "Indeed, the proofs use only …"

*What is wrong:* the list is incomplete. It omits the formulas for V on the lines n−m = ±1. These are the reason why 𝗉 has to be replaced by exactly the function 𝗉^{ω′} of the text. It also omits that the strip must be so narrow that |E−V(n,m)| ≥ g₀λ/2 holds for t ∈ 𝕋_r (27.10 says "if r is small"), and that Δ′ only connects nearest neighbours and has norm ≤ 4.

*How serious:* small. I checked that the claim itself is right.

*Corrected text:* "Indeed, the proofs use only the bounds |E−V(n,m)| ≥ g₀λ/2 for n ≠ m (also for t ∈ 𝕋_r, if r is small), the formula E−V(n,n) = λ^{−1}𝗌_λ(x_n), the formulas E−V(n,n+1) = −λ𝖽₋(x_n)+O(λ^{−1}) and E−V(n+1,n) = −λ(𝔣(k+1)−𝔣(k)+v(x_n+ω′)−v(x_n+ω′−ω))+O(λ^{−1}), which give 𝖬_{n,n} = −1/𝗉^{ω′}(x_n)+O(λ^{−2}), the bounds for (𝗉^{ω′})^{±1}, the covariance (28.3), and the facts that Δ′ is symmetric, connects only nearest neighbours and has norm ≤ 4."

### Finding 3. 28.1, "Idea of the proof": "where only finite matrices occur"

For rational ω′ the operators H_ζ still act on an infinite-dimensional space (0 ≤ n < q, but m ∈ ℤ). *How serious:* wording. *Corrected text:* "this is proved by approximation with rational frequencies, where the eigenvalues are given by the trace of one real 2×2-matrix."

### Finding 4. 28.1, the bracket at the end of the comment on Corollary 23(b)

*Text:* "(For |u| > 2, large λ and every θ₁ it is known from [P412], Theorem 1, that a part of such a wave packet moves in this way.)" Theorem 1 of [P412] requires ‖θ₂−θ₁−½‖\_𝕋 ≤ s₀ with a number s₀ that depends on λ, ω and u and is not explicit. So the sentence is right for η = 0, but not known for all |η| ≤ ϵ₁λ^{−2}, which Corollary 23(b) allows. *How serious:* a comment only. *Corrected text:* insert "η = 0" after "large λ".

### Two optional clarifications (the text is correct as it stands)

- *Lemma 28.3, end of Step 1, "So we can integrate by parts".* T′ can be unbounded at the band edges, since |ζ′| = |D′|/(4πsin2πζ). It would help to add: "T is continuous and monotone, and C¹ outside of a discrete set, so T(s″)−T(s′) = ∫\_{s′}^{s″}T′ds."
- *Proposition 28.4, (2) and (3).* The maps Z in (2) are not required to be homotopic to a constant. For φ ∈ F this follows from (R3), but the text says so only in (4). The sentence could be moved to (2).

## 3. Record of the check, in nine groups of questions, (a) to (i)

**(a) 28.2.** V(n+1,m+1) for the phase t is V(n,m) for t+ω′; this is (28.3). Direct expansion gives the two formulas for E−V on the lines n−m = ±1 in finding 2, hence 𝖬_{n,n} = −1/𝗉^{ω′}(x_n)+O(λ^{−2}) with the function 𝗉^{ω′} of the text, and |𝖬_{n,n+j}| ≤ C(C/λ)^{2|j|} for j ≠ 0 by (27.25). 𝖬 and 𝖭 are covariant with the shift ω′. The norm Σ_jλ^{|j|}‖𝖬_j‖\_r does not change under real shifts, so the algebra, the inverse 𝖭 = −𝖬^{−1} and the contraction for (27.29) work with ω′. The proof of Lemma 27.10(ii), with S_{n+1}−S_n = −Σ_mh_{nm}, uses only that 𝖭 is symmetric; it gives (28.5) with ω′. The bounds are uniform in ω′, because (28.1) holds for all real x. Neither v = cos nor 𝔣(k+1) = 𝔣(k−1) nor irrationality of ω′ is used. All limits are uniform, so holomorphy in |s| < S₀ and continuity in (ω′,s) hold. For ω′ = p/q the product of (28.5) over a period telescopes to 1.

**(b) Lemma 28.1.** On bounded functions the diagonal part of E−G has an inverse of norm ≤ 2/(g₀λ), and Δ′ has norm ≤ 4; so E−G is invertible there, with the kernel (27.25). The formulas D′\_n = 𝗌_λ(x_{n+1})D″\_n and D″\_n = Σ_{j≠0}𝖭_j(x_n)(J_{n+j}−row_j(x_n)Y_n) are right. sup_n|D″\_n| is finite, because A is bounded and 𝖷_s is bounded; so the absorption argument is legitimate. Injectivity and surjectivity hold for all bounded solutions, all real t and all admissible ω′.

**(c) Lemma 28.2.** det(Y₁,∂\_sY₁) = −a₁² and det(Y₂,∂\_sY₂) = −a₂²−a₁² are correct, and |Y₂|² ≤ C(a₁²+a₂²), because 1/𝗉^{ω′} is bounded. In the plane (J,a) this means clockwise motion for increasing s. Cauchy's formula may be used on |s| ≤ S₁, because the bounds hold for |s| < S₁+1. The two-step argument gives strict decrease of y₀ ↦ y₂ in s, uniformly in x, ω′ and Y₀; so ϱ_{ω′,t} is non-increasing for rational and for irrational ω′ and for every t. For rational ω′ the number ϱ_{ω′,t}(s) does depend on t. This does no harm: the block argument in (ii) is uniform in t.

**(d) (28.6).** On Γ all distances |z−V(y)| are ≥ g₀λ/3, and 4·3/(g₀λ) < 1. The term of a closed path that avoids the diagonal is holomorphic inside Γ and drops out. Every other closed path from (n,m) has at least 2|n−m| steps.

**(e) Lemma 28.3.** *Step 1.* The trace per unit cell {0 ≤ n < q, m ∈ ℤ} is the integral over ζ of the traces of H_ζ. E−H_ζ is Fredholm, because its compression to the functions that vanish for n = m is invertible, and the functions that vanish for n ≠ m form a space of dimension q. So H_ζ has only isolated eigenvalues of finite multiplicity in the window. A ↦ Y₀ is an isomorphism onto ker(M_s−e^{2πiζ}): the formula for A in Lemma 28.1 commutes with 𝖲^q, which gives the quasi-periodicity, and the decay bound gives the finite norm. For 0 < ζ < ½ the eigenvalues of M_s are different, so the eigenvalues of H_ζ are simple. H_ζ is an analytic family after the multiplication with e^{−2πiζn/q}. Hence s(ζ) is differentiable, and D′(s(ζ))s′(ζ) = −4πsin2πζ ≠ 0 excludes critical points of D in 𝒪. (This is the place where self-adjointness enters.) If D is constant, 𝒪 is empty. ζ and 1−ζ give the same eigenvalues; this is the factor 2. On every component of 𝒪 one has T = ±ζ+const., and T′ = −|ζ′| by monotonicity. If |D| ≥ 2, then 2T is an integer. So every eigenvalue is counted once, with the right sign. *Step 2.* Covariance, strong convergence for fixed t, and domination by (28.6), uniformly in ω′ and t, justify the limit. *Normalization.* ν_ω counts states per site of the diagonal. The whole window has mass 1, because ‖P−P₀‖ < 1. So |ϱ(I)| ≤ ½ always. Second derivation: Section 4.

**(f) Proposition 28.4.** I checked all eight steps. (1) F is a Borel set of full measure in ϱ(I). A real eigenvector of A_\* would give 2φ ∈ ωℤ+ℤ. The degree is removed by Rot_{−jx/2}. Uniqueness follows from the Fourier coefficients and 4φ ∉ ℤ+ωℤ. R = −1 is excluded by the winding number. (2), (3) The sets 𝒵_i are compact and increasing, and s(φ) is a homeomorphism from K onto s(K). Uniqueness and Montel's theorem give the continuity of y_φ. a_φ has no real zero. (28.11) has the right phase factor. (4) The degree is 0 by (R3), then (R1) applies. (5) If E(β) = E(β′) and β ≠ β′, then 2φ ∈ ωℤ+ℤ, which is excluded. Otherwise Green's formula on a strip of width L leaves only bounded boundary terms. *Second proof of (28.13):* by (28.11) α_β is an eigenfunction, for the eigenvalue E(β), of the operator L_φ with φ = ψ(β), where L_φ is the bounded self-adjoint operator (L_φα)\_j(x) = e^{2πiφ}α_{j−1}(x+ω)+e^{−2πiφ}α_{j+1}(x−ω)−α_{j+1}(x)−α_{j−1}(x)+λF_{−j}(x)α_j(x) on L²(ℝ/ℤ;ℓ²(ℤ)). Multiplication by e^{2πilx} maps eigenfunctions of L_φ to eigenfunctions of L_{φ−lω} for the same eigenvalue. So e^{2πilx}α_β and α_{β′} are eigenfunctions of L_{ψ(β′)} for the different eigenvalues E(β) and E(β′), and they are orthogonal. (6) For fixed l the t-dependent factor is e^{−2πilt}, and Σ_jΣ_mα̂\_{β,j}(m)·conj(α̂\_{β′,j}(m+l)) = c_l(β,β′). The computation is right for K of any length; by (e) the length is in fact ≤ ½. (7) 𝒲_t𝒲_t^\* ≤ P_t and the two averages 2|K_i| → 2|ϱ(I)| = ν_ω(I) give P′\_t = P_t for almost every t. The diagonal elements at (n,n+j) are those at (0,j) for t+nω, so only countably many null sets are used. "Almost every t" is enough at each place. The measurability argument is correct. (8) Null sets of energies have null preimages in K by (4). For a numerical check see test 9.

**(g) The sign remark.** It is consistent. For b > 0 one has 𝗉 < 0, the angle moves clockwise, ϱ_lim = −½𝗄 for s > 0, and ν_ω([0,s]) → 𝗄(s). 𝗄 is the integrated density of states of ∇^\*|𝗉|^{−1}∇, which is the operator that the remark describes.

**(h) 28.10.** *(a)* |h_y|² ≤ M·g_y almost everywhere follows from the Cauchy–Schwarz inequality for spectral measures and differentiation. Plancherel's identity gives 2πM·P(y,y), and there are at most 2RT+1 lines. The final count 2·ε/4+2·ε/4 = ε is right. *(b)* ‖P−P₀‖ ≤ (2π)^{−1}·πg₀λ·4·(C/λ)² = C/λ, and the splitting of (1−P₀)e^{−itH′}P₀ is right; squaring gives C/λ². The second part follows with ε = λ^{−2} and ψ = Pδ_y/‖Pδ_y‖. The statement on two particles that start at the same place (k = 0) follows, for each fixed time t. The example |u| ≥ 8^{1/2} is right, because ϰ_c(ω)sin²πω < 8 for irrational ω. The second sentence of 28.11, item 7(vi) is right too, although the text gives no reason: a_φ has no real zero, so every point of the line has a component in the absolutely continuous subspace; and two neighbouring values a_n, a_{n+1} of an eigenfunction cannot both vanish, because 𝗎_s has no real zero.

**(i) Does Proposition 28.4 prove too much?** I found no counterexample.
- *Solvable case.* v ≡ 0 is allowed in (28.1). For f = uλδ₀ the exact pair band E = ±(u²λ²+16cos²(K/2))^{1/2} gives 2cosκ = 2−us/2−s²/(4λ²) with κ = K+π. By Lemma 28.1 the exact cocycle must have this trace, and numerically it does (test 1). By hand one sees ν_ω([0,s]) = κ/π and ϱ(s) = −κ/(2π) for u > 0 and κ ∈ [0,π]; so the factor 2, the sign, and the normalization in (28.12) and in step (7) are right.
- *Critical and supercritical almost Mathieu cocycles* do not contradict it: there the reducibility hypothesis fails.
- *Larger η.* For the cosine, u = 3, λ = 60, the golden ω and λ²η = 0.3 the numerics show no Bloch solutions in most of the part s < 0 of the spectrum (test 9). So the hypothesis is not automatic, and a condition |η| ≤ ϵ₁λ^{−2} with a small ϵ₁ is needed. This agrees with the text.
- The proposition claims nothing for every t, and nothing for energies outside of I.

## 4. Second derivation of ν_ω([s₁,s₂]) = 2(ϱ(s₁)−ϱ(s₂))

This derivation works directly at the irrational ω. It uses only |η| ≤ λ^{−2} and λ ≥ C. Notation: (∇^\*h)\_n = h_{n−1}−h_n; τ(B) = ∫₀¹B_t(0,0)dt for covariant operators B on ℓ²(ℤ) with exponentially decaying kernels, which is a trace; 𝖽(B) = τ(B^{−1}∂\_sB), so 𝖽(BB′) = 𝖽(B)+𝖽(B′). "Harmless" means: holomorphic for |s| < S₁ and real for real s.

**A. Schur complement.** Let 𝒮(s) = 𝗌_λ−∇^\*𝖬∇. By the equation at (n,n) in the proof of Lemma 27.9, λ^{−1}𝒮(s) is the Schur complement of E−H′ with respect to the diagonal. Let Im s ≠ 0. The block formula for the inverse, ∂\_E(λ^{−1}𝒮) = 1+(ι∇)^\*(E−G)^{−2}ι∇ and the trace property give

  λ^{−1}∫₀¹Σ_j\[(E−H′)^{−1}−0⊕(E−G)^{−1}\]((0,j),(0,j))dt = 𝖽(𝒮).

The part of the left side that belongs to P is ∫(s−s′)^{−1}dν(s′), where ν is the density of states of the whole window. The remaining part is the integral over Γ of (2πi)^{−1}(z−E)^{−1}[(z−H′)^{−1}−0⊕(z−G)^{−1}]. In its diagonal elements only closed paths that meet the diagonal are left, so it is harmless. Hence 𝖽(𝒮) = ∫(s−s′)^{−1}dν(s′)+harmless.

**B. Jacobi form.** Let 𝒥_s be as in (J) of finding 1. For a sequence a put J_n = (a_{n+1}−(1+𝗐_n)a_n)/𝗎_n and Y_n = (J_n,a_n)^⊤. By (28.5) (𝒥_sa)\_n = (1+σ_n)(J_n−J_{n−1}−𝗌_na_n). In the notation of the proof of Lemma 28.1, D″\_n = 0 and D′\_n = (1+σ_{n+1})^{−1}(𝒥_sa)\_{n+1}. So the computation in that proof gives 𝖭J−∇a = 𝒬𝒥_sa, where 𝒬 is covariant, holomorphic in s, and O(λ^{−2}). Apply 𝖬 = −𝖭^{−1} and insert the result into 𝒮:

  𝒮(s) = −𝒢(s)𝒥_s, 𝒢(s) = (1+σ)^{−1}−∇^\*𝖬𝒬 = 1+O(λ^{−1}).

𝒢 is invertible, so 𝖽(𝒢) is harmless and 𝖽(𝒮) = 𝖽(𝒥_s)+harmless.

**C. Sturm theory.** Let s be real, 𝒥_s^L the restriction of 𝒥_s to [1,L], and n₋(s,L) the number of its negative eigenvalues. As ∂\_s𝒥_s ≤ −½, the number of zeros of det𝒥_s^L in [s₁,s₂) is n₋(s₂,L)−n₋(s₁,L). Let a be the solution of 𝒥_sa = 0 with a₀ = 0, a₁ = 1. By Sturm's theorem the number of its sign changes on [1,L+1] is the number of negative eigenvalues if 𝗉 < 0, and of positive eigenvalues if 𝗉 > 0 (up to a bounded error). (J_n,a_n) is an orbit of the cocycle. In each step only the factor [[1,0],[𝗎,1+𝗐]] can move a direction across the J-axis, clockwise if 𝗎 < 0 and counterclockwise if 𝗎 > 0. So the number of sign changes is |2(y_L−y₀)| up to a bounded error. In both cases

  L^{−1}(n₋(s₂,L)−n₋(s₁,L)) → 2(ϱ(s₁)−ϱ(s₂)) for L → ∞.

In particular ϱ is non-increasing; this is a second proof of Lemma 28.2(i).

**D. The limit L → ∞.** For Im s ≠ 0 the operators 𝒥_s and 𝒥_s^L have inverses bounded by 2/|Im s| with exponentially decaying kernels, so L^{−1}∂\_slog det𝒥_s^L → 𝖽(𝒥_s). Let ν_L be L^{−1} times the counting measure of the zeros of det𝒥_s^L in (−S₁,S₁). The functions g_L(s) = L^{−1}∂\_slog det𝒥_s^L−∫(s−s′)^{−1}dν_L(s′) are harmless and bounded by C/|Im s|. By the maximum principle for (s²−r²)g_L(s) on |s| = r they are bounded on compact sets, uniformly in L. By step C the measures ν_L converge weakly to −2dϱ on (−S₁,S₁). So 𝖽(𝒥_s) = ∫(s−s′)^{−1}(−2dϱ(s′))+harmless. Together with steps A and B the Cauchy transform of ν+2dϱ is holomorphic across (−S₁,S₁) and real there. By the Stieltjes inversion formula ν = −2dϱ on (−S₁,S₁). ∎

This agrees with Lemma 28.3 in the factor, the sign and the normalization. It also shows that the condition |η| ≤ ϵ₂λ^{−2} is not needed in this lemma; no change of the text is necessary.

## 5. Numerical tests (own code; numerical evidence is not proof)

Double precision if not stated otherwise. "General v" means a trigonometric polynomial with two or three harmonics and v(x+½) = −v(x), together with 𝔣(k+1) ≠ 𝔣(k−1). "golden" means ω = (5^{1/2}−1)/2.

1. *Solvable case* v = 0, f = uλδ₀, u = 3 and −4, λ = 10, 20, 40: the trace of the exact cocycle agrees with 2−us/2−s²/(4λ²) up to 1.2·10^{−12}.
2. *Fibre operators, Step 1.* General v, λ = 60, η = 0.35λ^{−2}, golden ω, ω′ = 5/8: H_ζ has exactly 8 eigenvalues near f(k), and |D(s_i)−2cos2πζ| ≤ 5.6·10^{−7}; the matrices were truncated. With 400 bits, λ = 150 and ω′ = 2/3 the determinant of the fibre Schur complement at the predicted ζ is 9.1·10^{−30} for truncation |n−m| ≤ 6, against 0.36 at ζ+0.1.
3. *Counting identity (28.8)* for q = 8, 13, 19 in nine cases (general v and cosine, η = 0 and η ≠ 0, both signs of 𝗉, also 𝔣(k−1) < 𝔣(k) < 𝔣(k+1)): error ≤ 1.3·10^{−8}. T was non-increasing in all cases.
4. *Lemma 28.3 at the golden ω, without rational approximation.* Box of 1500 sites, λ = 80, three models, two phases: the number of eigenvalues differs from 2N(ϱ(s₁)−ϱ(s₂)) by at most 1.5, for counts up to 1500.
5. *Jacobi form.* (28.5) holds up to 5·10^{−16}, with σ computed from the formula in the proof of Lemma 27.10(ii). The matrix elements of 𝒢 = −𝒮𝒥_s^{−1} differ from those of 1 by at most 3.1·10^{−4} at λ = 40, and the difference decreases like λ^{−2} (λ = 40, 80, 160). In a box of 1000 sites the changes of n₋(𝒥_s), the numbers of eigenvalues of H′ and 2N(ϱ(s₁)−ϱ(s₂)) agree up to 1.4, and the number of sign changes of a agrees with |2Nϱ(s)| up to 1.
6. *Complex energies.* For ω′ = 2/3 and 5/8 the trace in step A of Section 4 and ∂\_slog of the expanding eigenvalue of 𝖷_s^{(q)} differ by a real number of size 10^{−4} (imaginary part of the difference ≤ 10^{−5}, single imaginary parts 0.6 to 1.3). At the golden ω the same holds with an error O(1/N) for boxes N = 300 to 2400.
7. *(28.16).* Cosine, u = 3, λ = 15, 30, 60, 120: λ² times the largest probability off the line is 2.31, 2.37, 2.38, 2.38. So the order λ^{−2} is right.
8. *28.11, item 8.* I reproduced ϰ_c(0.47421) = 7.689 and the numbers 1.1003 (I get 1.1002) and 0.9166.
9. *Bloch solutions (Proposition 28.4).* Golden ω, η = 0.03λ^{−2}, cosine (u = 3, λ = 60) and general v (λ = 80): the operator L_φ of Section 3(f), restricted to 121 Fourier modes m and to |j| ≤ 3, has exactly 121 eigenvalues near f(k). For every m with |m| ≤ 8 exactly one eigenvector belongs to the mode m, and its energy satisfies ϱ(s) ≡ ±(φ+mω) mod 1 up to 3.4·10^{−6} (ϱ(s) from an orbit of 2000 steps; up to 4.4·10^{−5} with 500 steps). So here all states near f(k) are Bloch solutions with the right rotation number. For λ²η = 0.3 and the cosine, however, 85 of the 91 eigenvectors with s < 0 are spread over more than a fifth of all modes (241 modes).
10. *(28.15).* Limit operator on the line, cosine, b = 3, golden ω: the time average over [0,τ], τ = 1600, of the mass in |n−n₀| < Rτ is 0.33, 0.14 and 0.05 for R = 0.1, 0.03 and 0.01.

The scripts are in `checks/edge-audit-a/`, and their output in `checks/edge-audit-a/logs/`.

## 6. Sources that I read for this audit

- [AJ] arXiv:0805.1761v1 (12 May 2008): Section 2.1 with (2.5)–(2.9) and Theorem 2.2, and Theorem 1.3. The facts used in 28.3 and (R1)–(R3) are there: independence of the lift and of the invariant measure (2.7), conjugation of degree k (2.9). Theorem 1.3 is quoted correctly in 28.11, item 6.
- S. Jitomirskaya, I. Kachkovskiy, arXiv:1505.07149v1 (26 May 2015): Theorems 3.1 and 4.1. The attribution in 28.11, item 6 is correct.
- [P412], the file `papers/p412-two-interacting-quasiperiodic-particles.tex` (dated 22 December 2026, 75913 bytes, sha256 f096f3b3…): 1.2, 1.4, Theorem 1, 3.1 and 3.4. Theorem 1 needs the restriction in finding 4; the other references are correct.

## 7. Not checked

28.6–28.9, Theorems 18–20, 22 and Corollary 21; the results of Section 27 other than 27.10(1), (2); the proofs of the quoted theorems; the journal versions; and the claims that a result is new.
