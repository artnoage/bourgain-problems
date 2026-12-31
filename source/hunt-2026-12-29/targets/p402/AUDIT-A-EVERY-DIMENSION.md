*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-EVERY-DIMENSION.md` (hash below); the present version contains the corrections. The programs are in `checks/every-dimension-audit-a`. sha256 of the original report: bfee46538335051e3674c3bbca690502d36648c3dd777f98930452d4ca363b36.*

# Audit, part A: Sections 0–6 and Theorem D(a) (§9.1) of `NOTE-EVERY-DIMENSION.md`, first version

30 December 2026.
Audited file: `RESULT.md`, sha256 `8a20ead892438a1f2b13441626defc2bb7c8a0d0f9bd98185b08ecaff75c149a`. Older text P402: sha256 `954a65854a0a8216b58a3468391040f32f5478b03ca36cc5c330f1df26db4e2c`. Both checksums were verified. Notation as in the text. "Exponent" means a number that depends only on d and α₀.

## 1. Verdict

**The part as a whole: VALID WITH MINOR FIXES.**

I went through §§2–6 and §9.1 three times, line by line, writing out all estimates anew. I found no gap and no wrong estimate. Theorem A(a), Theorem A(b) and Theorem D(a) are proved, given two quoted theorems: He–de Saxcé (used in the form in which it is really proved) and Dyatlov–Zahl (one sentence is missing for groups with orientation-reversing elements, F1). All other findings concern wording, notation and credits.

| Place | Statement | Verdict | Constants depend on |
|---|---|---|---|
| §0 | Definitions of κ, α; (0.1) | VALID (F2, F3) | C on Γ, R₁ |
| §0, §5 | Theorem A(a) | VALID | exponent c on d, α₀; C on Γ (with its normalisation), U, c₁ |
| §0, §6 | Theorem A(b) | VALID (the min with 1 is superfluous, F3) | C on Γ, R₁, κ |
| §0 | "if and only if"; "above d−1 only δ"; lower half of the Corollary | VALID (wording: F4, F8) | d, η |
| §1 | (Q1) He–de Saxcé | VALID as quoted | s on E, κ; ε on E, κ, D₀; ε₁ and the threshold for ϱ on E, κ, D₀, τ |
| §1 | (Q2), (Q4), (Q5), (Q6) | VALID as quoted | – |
| §1 | (Q3) Dyatlov–Zahl, Möbius invariance of the FUP | VALID as quoted; application with F1 | – |
| §1 | Reduction to Γ⁺, d=2 from P402 | VALID | – |
| §2 | (2.1), (2.2), (2.3)–(2.5) | VALID | Γ, normalisation |
| §2 | Lemma 1 (i)–(iii) | VALID | C₁, r_Γ on Γ; C(K) on Γ, K |
| §2 | Lemma 2 (i)–(iii) | VALID | C and the smallness of τ on Γ, k |
| §3 | Lemma 3 | VALID | Γ, α₁ |
| §3 | Lemma 4 (i)–(iii) | VALID | a_n on n, α₁; C on Γ, α₁, n |
| §4 | Lemma 5 | VALID (and false for d=2, as the text says) | C_d on d |
| §4 | Lemma 6 | VALID | e_m on d; c₂ on d, α₁; c₃ is any number <1; C on Γ, α₁ |
| §4 | Proposition 7 | VALID | κ₁ on d, α₁; C on Γ, α₁; τ₀ on Γ, ε_b |
| §5 | Proposition 8 | VALID | ε₃ on d, α₀; τ₀ on Γ, d, α₀ |
| §5 | End of the proof | VALID | all exponents on d, α₀; C on Γ, U, c₁ |
| §9.1 | Independence of the normalisation; Step 1 | VALID (F2) | ε=κ′/2 on d, α₀; C on Γ, χ |
| §9.1 | Step 2, (9.1), FUP with exponent d/2−δ+ε | VALID | C on Γ, χ, C₁, ρ |
| §0, §9.1 | Theorem D(a), statement on the gap | VALID WITH MINOR FIXES (F1) | ε as in Step 1 |

## 2. Quoted results compared with the sources

**(a) (Q1)** W. He, N. de Saxcé, arXiv:2204.11453v2 (6 January 2025), definition of NC₀ and NC, Theorem 2.1, Corollary 2.11, with proofs (TeX source read; published in Ergodic Theory Dynam. Systems 45 (2025), no. 10, 3090–3147, according to Crossref and zbMATH).
- The definition of NC₀ and NC, det_E as the determinant of x↦ax, the range ϱ^{-1+ε} ≤ ‖ξ‖ ≤ ϱ^{-1−ε}, the factor 2π, different measures η₁,…,η_s, and s=s(E,κ), ε=ε(E,κ,D₀), τ∈(0,εκ) agree with the text. For E=M_d(R): det_E(a)=(det a)^d. ✓
- The remark on the bound is right. Their proof of Corollary 2.11 applies an inequality with the exponent 2D₀ s times and ends with |…|^{(2D₀)^s} ≤ ϱ^{ετ}, hence with the bound ϱ^{ετ/(2D₀)^s}. The same proof has a second small slip: the difference measure of η^{⊞D₀} satisfies NC(2ε,κ,τ/2), not NC(ε,κ,τ). Both are harmless. For ε′<ε, NC(ε′,κ,τ) implies NC(ε,κ,τ), the range of ξ shrinks and (0,ε′κ) ⊂ (0,εκ). So their statement becomes correct when ε is made smaller, and the text only uses that some ε₁(E,κ,D₀,τ)>0 exists.
- *Different measures.* Proposition 8 needs different measures η_j. [HS] prove Theorem 2.1 first for equal measures and sketch the general case (with a reference to He–Lakrec–Lindenstrauss). I checked this step. Let η_λ=Σλ_i(η_i⊟η_i), λ_i ≥ 0, Σλ_i ≤ 1 (⊟: law of x−x′). The first case bounds the Fourier coefficient at ξ of the s-fold product convolution of η_λ by a positive power of ϱ, uniformly in λ. It is a polynomial in λ, so the same holds for its coefficient at λ₁⋯λ_s. This coefficient is a sum over permutations of numbers of the form E_y|E_{x₁}e^{2πi⟨ξ,x₁y⟩}|² ≥ 0, and by s applications of Cauchy–Schwarz the one for the identity is ≥ |∫e^{2πi⟨ξ,x₁⋯x_s⟩}dη₁⋯dη_s|^{2^s}. ✓
- The text applies it with E=M_d, κ=κ₁, D₀=d, τ=ϑ. All four depend only on d, α₀; so do s, ε, ε₁ and the threshold for ϱ. ✓

**(Q2)** J.-P. Anker, H.-W. Zhang, arXiv:2006.06473v2 (22 July 2021), Theorem 1.1: agrees. Used only in the other part.

**(Q3)** S. Dyatlov, J. Zahl, arXiv:1504.06589v3 (11 May 2016), Definition 1.1, Theorem 3, §5, Appendix A: agrees with n=d+1. In the source β>0 is part of the definition; the text uses the same inequality for all real β but claims a gap only for β>0, so this is harmless. The Möbius invariance is right. In Appendix A the bundle of *positively oriented* frames is identified with Γ\PSO(1,n), so Γ preserves the orientation there: see F1.

**(Q4)** The regularity of μ is quoted correctly from [DZ, §5]. With torsion one passes to a torsion-free subgroup of finite index, which has the same μ.

**(Q5)** D. Witte Morris, arXiv:math/0106063v6 (7 May 2015), cocompact arithmetic subgroups of SO(1,n): agrees. Used only in the other part.

**(Q6), Reduction.** P402, Theorem 3, is stated there for normalised non-elementary convex cocompact Γ ⊂ PSL₂(C) with δ_Γ ≥ δ₀∈(0,1]: c(δ₀)α(Γ) ≤ κ(Γ). The definitions of κ and α are the same. With δ₀=min(α₀,1) and δ_Γ ≥ α(Γ) ≥ α₀ it is used exactly as stated. Passing to Γ⁺ changes neither Λ, δ, μ, κ, α nor the normalisation. My part uses nothing from §§7–8.

## 3. Re-derivation: what was checked, with the points of special care

**(0.1).** S^{(ρ)}∩B(0,R) needs ≤ C(R₁,R)ρ^{1−d} balls of radius 2ρ, each of mass ≤ Cρ^δ. The sets of admissible α and κ are intervals starting at 0 (as ρ<1, T ≥ 1), so every α₁<α(Γ) and every κ<κ(Γ) is admissible. This is used in §§3, 6, 9.1. ✓

**(b) Section 2.**
- *(2.1), (2.2).* Only γ∞≠∞ for γ≠1 is used, so torsion and orientation-reversing elements are covered.
- *Lemma 1(ii), two-sided count.* If the set is not empty, dist(y,Λ) ≤ Cρ′, so there is g∈Γ with go near (y,ρ′). The point γ(y,ρ′) has height λ_γρ′/(|y−q_γ|²+ρ′²) ≍ r/ρ′=:t and lies over B(p_γ,Ct). So γ₁=γg has λ_{γ₁} ≍ t and |p_{γ₁}−x| ≤ Cρ; here t ≤ ρ is exactly ρρ′ ≥ r. The map γ↦γg is injective because g does not depend on γ. Count: C(ρ/t)^δ=C(ρρ′/r)^δ. ✓ This is the equidistribution of the pairs (p_b,q_b) down to scale τ^{1/2}.
- *Lemma 1(iii).* w_γ(z)≠0 forces |z−q_γ| ≥ c, hence |γ′| ≤ Cr, and ψ_γ∘γ has Lipschitz constant C. The case |z′−q_γ|<c/2 is treated. ✓
- *(2.3), Lemma 2(i).* Replacing the arguments from left to right is correct also if W_{AB}(z)=0≠W̃_{AB}: if the next factor f_{i+1} is 0, both products vanish. There are 2k+1 factors, total size s^δτ^{2kδ}. ✓
- *Lemma 2(iii), second-order terms.* The last letter a_k is treated exactly, because z and z′ need not be close; this is why m(z)−m(z′) appears. For each of the other 2k letters both points lie in B(x₀,Cτ), |x₀−q_g| ≥ c by Lemma 2(ii), J″ is bounded there, so the relative error is O(τ) per letter. In the phase this gives O(|𝖽|σ_Aτ)=O(Mτ)=O(τ^{3/4}). The identity a_{j−1}′(p_{b_j})b_j′(p_{a_j})=τλ_{a_{j−1}}O_{a_{j−1}}Z_j(b_j) and σ_A ≍ sτ^{2k} are right. ✓
- *Uniformity in the group.* Γ enters only through multiplicative constants and through the thresholds r_Γ, τ₀. No exponent is taken from the coding. ✓

**(c) Sections 3 and 4.**
- *Lemma 3.* Zoom with γ, λ_γ ≍ r. The image S=γ^{-1}(H∪∞) contains q_γ and a point at distance ≥ c/2 from it, so its radius is ≥ c/4. The Jacobian is ≤ Cr. This is the only place where α(Γ) enters §§3–5, and only one R₁=R₁(Γ) is needed. ✓
- *Lemma 4(i).* With g=ε^{1/4}, r=ε^{1/2}: the Taylor error is r²=ε, w=Cε/g=Cε^{3/4}, w/r=Cε^{1/4}, and g^{a_{n−1}}=ε^{a_n}. ✓ *(ii)* is Fubini with the threshold ε^{1/2}. ✓ *(iii)* The first count uses τ^{1/2}-separated pairs (ρ=ρ′=τ^{1/2}, ρρ′=τ is allowed), therefore ε ≥ τ^{1/2} is needed. The second uses τ-separated pairs and #{a∈S_r: |q_a−y| ≤ τ} ≤ C(τ/r)^δ. ✓
- *Lemma 5.* It holds for every single O∈O(d). There is no transversality or genericity condition on the rotations; compactness of O(d) gives C_d. ✓
- *Lemma 6.* At y=p_b−sv′, x=q_b+sv one has 𝖴_b=s⁴(R_{v′}G_bR_v,s⁴). With s=ρ^{e_{m+1}/5} the hypothesis gives |Ω_𝐛∧(R_{v′}G_bR_v,s⁴)|<c₃s. The e_*-part gives |Ω″(p_b,q_b)∧X| ≤ Cs, and ζ↦max|ζ∧X| is a norm on ∧^{m−1}M_d because m−1<D. ‖Ω″‖ ≥ c‖Ω_𝐛‖ follows from 𝖴_{b₁}∧Ω_𝐛=0 and ‖t₁‖ ≥ 1. s=ρ^{2e_m} and ρ^{e_m} ≥ τ^{1/2} are right. The polynomial F depends only on 𝐛, not on b, so Lemma 4(iii) may be applied. ✓
- *Proposition 7: all affine hyperplanes at once.* If D+1 vectors (Z(b_i),1) are within ρ of one hyperplane of 𝔼, their determinant is ≤ Cρ, whatever W is. So θ(W^{(ρ)})^{D+1} ≤ Θ(a,a′) for every W, and Θ is summed over (a,a′). Lemma 6 is used with e_{D+1}=1/2 and ρ ≥ τ^{1/4} ≥ τ^{1/2}; Lemma 4(iii) with ε=Cρ^{1/2} ≥ τ^{1/2}. Chebyshev, the dyadic sum and the last step (ρ ≤ 1/4) are right. ✓
- *All matrices close to orthogonal matrices.* Indeed Z(b;y,x)∈R₊O(d) always. This is no obstacle in Lemmas 5, 6. It matters only for the determinant condition, for which D₀=d summands are used.
- *Determinant condition, Proposition 8(ii).* The alternating sum of det(X+ΣZ_i^{e_i}) keeps exactly the monomials that contain all Z_i. It equals 𝖣(Y₁,…,Y_d) and does not depend on X; n₀ ≥ 𝖣(I/√d,…,I/√d)=d!·d^{-d/2}. The step n_j ≤ n_{j−1}ρ/2 ⇒ Z_j^1 near Z_j^0+ker L is right, since L depends only on Y₁,…,Y_{j−1}. ρ=C_d′M^{-ε/d²} lies in [M^{-1},M^{-ε_b}] with room, since ε_b=ε/(8d²). P ≤ M^{-εκ₁/(2^{d+1}d²)} ≤ M^{-ϑ}, ϑ<εκ₁. ✓ (Second derivation in §4.)

**(d) Section 5.**
- *Order of constants (no circularity):* α₀ → α₁ → a_n, e_m, c₂ → κ₁ → k=s(M_d,κ₁) and ε(M_d,κ₁,d) → ε_b, ε₂, ϑ → ε₁ of (Q1), ε₃ → ε₄=1/(6k+3/4) → final exponent; only then τ₀(Γ,d,α₀). The number k of blocks is fixed before the words are formed.
- *Scales.* s=T^{-2/3}, τ=T^{-ε₄}: Ts²=T^{-1/3}, Tsτ^{2k}=T^{1/3−2kε₄}=T^{ε₄/4}=τ^{-1/4}=M, s ≤ τ. ✓
- *Linear phase.* On supp ψ_{a₀} (diameter ≤ Cs) the phase is linear up to O(Ts²); φ∈C² and |∇φ| ≥ 1/c₁ at one point v₀∈supp g suffice; T/c₁ ≤ |𝖽| ≤ CT. ✓
- *Phase as a matrix coefficient.* ⟨𝖽,Pu⟩=⟨𝖽u^T,P⟩, so N=σ_A𝖽u^T has rank one, |N|=σ_A|𝖽||u|∈[cM|z−z′|,CM]. (Q1) is valid for all N of this size, so there are no bad directions. For |z−z′| ≥ M^{-ε/4} the range of Proposition 8 is reached. ✓
- *Summation.* Not good tuples contribute M^{-ε_bκ₁} and M^{-ε₂}; good ones, after the square root, M^{-ε₃/2}, τ^{3/8}, M^{-εδ/8}; the rest is s+T^{-1/3}+τ. The powers of s^δ and τ^{kδ} cancel. ✓
- *Exponent depends only on d, α₀.* δ enters the exponents only in M^{-εδ/8}, and δ ≥ α(Γ) ≥ α₀. C depends on Γ. This is the same type of statement as in Bourgain–Dyatlov. ✓

**(e) Section 6.** |l| ≤ 3r/2 on S^{(r)}, |∇l| ≥ 1/√2 for |l| ≤ R₁/4, uniform C² bounds for all radii in [R₁,∞], h a multiple of (sin(x/2)/(x/2))². The logarithm (only for κ=1) is absorbed by the supremum. The minimum with 1 comes from ∫min(1,|t|^{-κ})dt; it can be dropped (F3). ✓

**(f) Section 9.1.**
- *Step 1.* The kernel of B*B is right. ωφ is bounded in C² uniformly in y,y′ (third derivatives of log|·| for small |y−y′|). |∇φ|=1/(|x−y||x−y′|), so there is no stationary point, also if Λ lies in a sphere. Schur's test with ∫|y−y′|^{-κ′}dμ₂(y′) ≤ C needs κ′<δ; κ′=½min{c(d,α₀),α₀} guarantees it. Uniformity in v₁,v₂ follows from the uniformity in the definition of κ. ✓
- *Step 2.* |y−y′|=2|z−z′|(1+|z|²)^{-1/2}(1+|z′|²)^{-1/2}; the unimodular factors are absorbed in the functions. (#𝒵)² ≤ Ch^{-2d(1−ρ)}. Powers of h: h^{-δ}·h^{d}·h^{-d+2ε}·h^{-δ}·h^{d}=h^{2(d/2−δ+ε)}. ✓ ρ depends only on ε₁, as [DZ, Def. 1.1] requires.
- *Gap.* Follows from [DZ, Thm 3] if d/2−δ+ε>0; see F1 for orientation and torsion.

## 4. Second derivation of the two most critical steps

**(A) Mass near spheres controls all affine hyperplanes of M_d** (replaces Lemma 6; only the case of D+1 vectors is needed later). Write Ω_𝐛=Ω′\_𝐛+Ω″\_𝐛∧e_\*.

*(A1) For 1 ≤ m ≤ D, 𝐛∈S_τ^m, b∈S_τ: ‖Ω_{(𝐛,b)}‖ ≥ c|Ω″_𝐛(p_b,q_b)|⁵ and ‖Ω″_𝐛‖ ≥ c‖Ω_𝐛‖.*

Proof. Let σ=|Ω″\_𝐛(p_b,q_b)| ≤ C. As m−1<D, max_{|X| ≤ 1}|ζ∧X| is a norm on ∧^{m−1}M_d, and by Lemma 5 every such X is a bounded combination of matrices R_{v′}G_bR_v. So |Ω″\_𝐛(p_b,q_b)∧R_{v′}G_bR_v| ≥ c₅σ for some unit vectors v,v′. For 0<h ≤ 1, y=p_b−hv′, x=q_b+hv we have 𝖴_b=h⁴(R_{v′}G_bR_v,h⁴), so the e_\*-part of Ω_𝐛∧𝖴_b at (y,x) has norm ≥ h⁴(c₅σ−C₆h−C₆h⁴). Take h=c₅σ/(4C₆). The second inequality follows from 𝖴_{b₁}∧Ω_𝐛=0 as in the text. ∎

*(A2) For τ^{1/4} ≤ ρ ≤ 1 all but Cρ^{c′}τ^{-(D+1)δ} of the 𝐛∈S_τ^{D+1} satisfy ‖Ω_𝐛‖ ≥ cρ^{1/2}, with c′=a_{8D}/(4E), E=5+5²+⋯+5^D.*

Proof. Let ε=ρ^{1/(2E)} ≥ τ^{1/2}. By Lemma 4(iii) for the largest coordinate of Ω″\_𝐛, all but Cε^{a_{8m}/2}τ^{-δ} of the b satisfy |Ω″\_𝐛(p_b,q_b)| ≥ cε‖Ω_𝐛‖, hence ‖Ω_{(𝐛,b)}‖ ≥ c(ε‖Ω_𝐛‖)⁵. Start with ‖𝖴_{b₁}‖ ≥ 1 and iterate D times: ‖Ω_𝐛‖ ≥ cε^E=cρ^{1/2} outside a proportion Cε^{a_{8D}/2}. ∎

Then one concludes as in Proposition 7. The reason why spheres suffice: W enters only through the determinant; for fixed blocks b_i the determinant is a polynomial of bounded degree in the *outer* variables (q_a,p_{a′}); its small values are controlled by Lemma 4, which knows μ only through spheres. The rotations O_b need not be spread out, because for one single b the directions around the pole (p_b,q_b) already produce all of M_d (Lemma 5).

**(B) The determinant condition, by induction on the degree.** *Let f be a polynomial on M_d of degree ≤ j with top part B(Z,…,Z), B symmetric j-linear of norm ≥ ν>0. Let Z₁,…,Z_j be independent, ρ>0 and Q ≤ 1 with P(Z_i∈W^{(ρ)}) ≤ Q for all i and all affine hyperplanes W. If 2^jt<j!νρ^j, then P(|f(Z₁+⋯+Z_j)| ≤ t) ≤ 2Q^{1/2^j}.*

Proof. For j=0 the probability is 0. Let j ≥ 1, S=Z₁+⋯+Z_{j−1}, and let Z⁰,Z¹ be independent copies of Z_j. By Cauchy–Schwarz P(|f(S+Z_j)| ≤ t)² ≤ P(|g(S)| ≤ 2t), g(S)=f(S+Z¹)−f(S+Z⁰). The part of g of degree j−1 is jB(Z¹−Z⁰,S,…,S). Choose unit X₂,…,X_j such that L(Y)=B(Y,X₂,…,X_j) has norm ≥ ν. If the form jB(Z¹−Z⁰,·) has norm <jνρ, then |L(Z¹−Z⁰)|<νρ, so Z¹ is ρ-close to Z⁰+ker L; probability ≤ Q. Otherwise the induction hypothesis applies to g with (2t,jνρ) instead of (t,ν). So P² ≤ Q+2Q^{1/2^{j−1}} ≤ 3Q^{1/2^{j−1}} for j ≥ 2, and P² ≤ Q for j=1. ∎

With f=det(X+·), j=d, ν=d^{-d/2}, Q=M^{ε₂}ρ^{κ₁}, t=M^{-ε/d}, ρ=C_dM^{-ε/d²} this gives P ≤ CM^{-(εκ₁/d²−ε₂)/2^d} ≤ M^{-ϑ}, for all X∈M_d. Only one scale ρ is used. This confirms Proposition 8(ii).

## 5. Attempts to break the results

1. *Λ contained in a sphere.* Then α=0, and κ=0 by (b). If the smallest sphere containing Λ is R^m×0, m<d, it is Γ-invariant and all matrices Z(b;q_a,p_{a′}) are block diagonal in M_m⊕M_{d−m}. So Proposition 7 must fail; it does, because Lemma 3 fails. Consistent.
2. *Λ close to a sphere, not inside.* Closeness bounds only the pair (exponent, constant): along a sequence Γ_n that approaches a group on a sphere with α(Γ_n) ≥ α₀, the constants C of Lemmas 3–6 grow, but no exponent changes. So the remark of Li–Naud–Pan ("arbitrarily close to a subgroup in PSL₂(R)") is not a counterexample to Theorem A(a), and it is not a proof of Theorem B. P402 says the same.
3. *d=3, Λ near a circle.* A circle lies in 2-spheres; same as 1 and 2.
4. *A subgroup G with Λ_G in a sphere S; products of groups in orthogonal subspaces (linked spheres).* μ(S^{(ρ)}) ≥ cρ^{δ−δ_G}, so κ ≤ α ≤ δ−max δ_{G_i}. Both sides of Theorem A tend to 0 together. Is there mass near other affine subspaces of M_d that spheres do not see? No: by (A) every such concentration is a small value of a polynomial in (q_a,p_{a′}).
5. *Small δ.* κ ≤ α ≤ δ, so c(d,α₀)→0 as α₀→0 is forced. Nothing in the proof needs a lower bound for δ other than δ ≥ α₀.
6. *Matrices in R₊O(d).* For d=3 the Haar measure on SO(3) satisfies the hyperplane condition, but det(O−I)=0 for all O. So the determinant condition does not follow from hyperplanes for D₀=1; with D₀=d it does, by (B).
7. *d=2.* The matrices R_{v′}OR_v span only a 2-dimensional space, so Lemma 5 and the use of E=M_2(R) fail. The text treats d=2 separately. See R3.
8. *d=1.* The same proof (D=1, E=R, D₀=1, α=δ) gives the theorem of Bourgain–Dyatlov with an exponent depending only on δ. Consistent.
9. *Known upper bound for the uncertainty principle.* By [DZ, remark after Def. 1.1] no exponent larger than d/2−δ/2 is possible. The gain here is ε ≤ α₀/4 ≤ δ/4. Consistent.
10. *Peng–Wu, Theorem 1.3, last sentence: in each dimension no positive gain is common to all M, not even among Zariski dense groups.* No contradiction to Theorem D(a): in their examples δ→0, hence α ≤ δ → 0.

*Sanity computations (not proof; scripts in the subfolder `scripts`).* Exact rational arithmetic, d=2,…,5: (2.1), composition and inversion formulas, the product of two derivatives in (2.5). Rank of span{R_{v′}OR_v}: 2, 9, 16 for d=2, 3, 4 and both signs of det O. The box identity behind (5.2) for d=2, 3, 4, the gradient formula of §9.1, the exponent arithmetic of §5. Floating point: in Lemma 2(iii) the relative error divided by τ stays below 1 for k=1, 2 and τ from 3·10⁻² to 3·10⁻⁴. For reflection groups in balls of R³ the smallest eigenvalue of the second moment matrix of (Z,1) under θ_{a,a′} is of order 10⁻³ for generic centres, 10⁻⁵ to 10⁻⁸ when the centres are within 0.03 of a plane, circle or sphere, and 0 to machine precision for centres in a plane. For two groups with a planar subgroup (δ−δ_G=0.030 and 0.141) the decay in the normal direction was fitted with exponents 0.038 and 0.155, the mass of the slabs with 0.029 and 0.140. All this is consistent with the theorems.

## 6. Findings, with corrected text

**F1 (minor, one sentence missing). Theorem D(a), last sentence of §9.1.** The text allows elements that reverse the orientation. [DZ, Thm 3] is written for Γ ⊂ PSO(1,n) acting on positively oriented frames. Add: "If Γ contains elements that reverse the orientation, apply [DZ, Thm 3] to Γ⁺, which has the same limit set. The resolvent of Γ\H^{d+1} is the restriction of the resolvent of Γ⁺\H^{d+1} to Γ-invariant functions, so its poles are among the poles of the latter." The repair is complete. In the same way torsion can be allowed (take a torsion-free normal subgroup of finite index); then "torsion-free" can be dropped if the resolvent is taken on Γ-invariant functions.

**F2 (cosmetic). Definition of κ(Γ).** In §9.1 the function g=χ̄χ is complex. Write "all real φ∈C²(U) and all complex-valued g∈C¹(U)" (split g into real and imaginary part).

**F3 (simplification). Theorem A(b) and (0.1).**
- κ(Γ) ≤ 1 always, because C must be uniform in g and g may depend on T. Take φ=x₁, a fixed cut-off G=1 near Λ, and g_T=T^{-1}cos(Tx₁)G or T^{-1}sin(Tx₁)G. The C¹ norms are bounded. The real part of the first integral plus the imaginary part of the second is T^{-1}μ(Λ), so one of them is ≥ μ(Λ)/(2T) in absolute value.
- α(Γ) ≤ 1 always: Λ is covered by C/ρ parallel slabs of width ρ.

So one can write "(b) κ(Γ) ≤ α(Γ)" and "(0.1) max(0,δ−(d−1)) ≤ α(Γ) ≤ min(δ,1)".

**F4 (presentation). "No Zariski density" in §0 after Theorem A and in the first paragraph of §11.** Formally right, but misleading, because the hypothesis α(Γ) ≥ α₀>0 implies Zariski density:

*α(Γ)>0 ⇔ Λ is not contained in a sphere ⇔ Γ⁺ is Zariski dense in SO(d+1,1)⁰.*

- If Λ lies in no sphere, then Λ spans R^{d+1,1}, every subgroup of finite index acts irreducibly, and a connected irreducible subgroup preserving a Lorentzian form is SO(d+1,1)⁰ (Di Scala–Leistner–Neukirchner, arXiv:math/0507047v1, 4 July 2005, abstract).
- If Γ⁺ is Zariski dense, then α(Γ)>0 by the known affine non-concentration of μ (quoted in [BKS, Remark 1.10(2)]) and R2 below.

Suggested text for §11: "Theorem A for d ≥ 3 (the rate depends only on d and a lower bound α₀ of the sphere exponent, and not on the constants of non-concentration; α(Γ)>0 means that Λ is not contained in a sphere, i.e. that Γ⁺ is Zariski dense)". The parenthesis after Theorem A should be changed in the same way.

**F5 (minor, wording). §10, item 1:** "For d=2 it is comparable to α (P402, Theorem 3)". P402 gives the lower bound κ ≥ c(δ₀)α only for δ ≥ δ₀, with c(δ₀) depending on δ₀. Write "for d=2 and δ ≥ δ₀ it is comparable to α with constants depending on δ₀".

**F6 (credits). §11.**
- *Peng–Wu* is described inaccurately. According to the TeX source of v1.0.1 (29 December 2026, doi:10.5281/zenodo.25736469), Theorem 1.1 holds for all convex cocompact manifolds of dimension n+1 ≥ 3 and *all* 0<δ<n, without a condition on Zariski density (for δ>n/2 the paper itself notes that a small gain for the resolvent of the Laplacian follows from self-adjointness). More important: by Theorem 1.3 the gain is ≥ c_na^{4δ+4}/(A⁸(1+log(A/a))). It depends on the Ahlfors constant A *and* on the directional spread a of Λ in the smallest round sphere containing it. Corrected text: "*Peng–Wu*, …: essential gaps for all convex cocompact groups and all 0<δ<d, with a gain that depends on an Ahlfors constant and on the directional spread of Λ in the smallest sphere containing it."
- *Baker–Khalil–Sahlsten*, arXiv:2407.16699v3 (20 December 2024), Remark 1.10(2), already say that the exponents of Bourgain–Dyatlov and Li–Naud–Pan depend only on the non-concentration exponent α, while theirs depends on C and α. Corrected text for the sentence "They ask for the removal …": "They observe that the exponents of Bourgain–Dyatlov and Li–Naud–Pan depend only on α, while theirs depend on C and α, and ask for the removal of the dependence on C (Remarks 1.10(2) and 1.23)."
- *Bourgain–Dyatlov*, arXiv:1704.02909v2 (17 May 2017), §1.3, already discuss a cocompact Γ ⊂ SL₂(R) acting on H³, i.e. Λ=R∪{∞}, δ=1: the box condition and the Fourier decay fail, and for the phase Im(zw), which vanishes on R×R, the general uncertainty principle fails. These are precursors of the mechanisms of Theorem A(b) and Theorem D(c). Suggested addition to the first item: "in §1.3 they note that for Λ=R∪{∞} ⊂ ∂H³ the Fourier decay fails, and that the general uncertainty principle fails for the phase Im(zw)".
- *References that were lost.* §11 credits "the mechanisms (mass near spheres; planes on which the bilinear phase vanishes; linked spheres)" to P402. But P402 (§11 there) names sources for the first two: *Fraser*, arXiv:2606.13170v1 (11 June 2026), for the bound of the decay by the mass near hyperplanes (there Corollaries 2.10, 2.11, and in Section 5 a theorem on Patterson–Sullivan measures of geometrically finite groups *with* parabolic elements), and an example of *Backus–Leng–Tao*, arXiv:2302.11708v3, Section 1 (two orthogonal segments). P402 also cites *Khalil*, arXiv:2305.00527v3 (28 December 2024); by Remark 1.3 there the strip for the exponential mixing depends only on the non-concentration of μ near sub-spheres. As round spheres are the central quantity of Theorem A, these three references should be restored in §11.
- The other sentences of §11 that concern my part (Bourgain–Dyatlov, Li–Naud–Pan, He–de Saxcé, Khalil, Backus–Leng–Tao, Dyatlov–Zahl, Lequen–Sahlsten) are right. In particular He and de Saxcé verify their determinant condition by random walk methods, so the use of the box inequality for this purpose is different from theirs.

**F7 (notation).**
- c₂, c₃ are Γ-constants in the proof of Lemma 3, but in Lemma 6 c₂ is an exponent and c₃ a constant, while the Conventions say that all c_• are exponents.
- s is a scale and also the number of factors in (Q1); τ is a scale and also the NC parameter; ρ in Definition 1.1 of [DZ] is an exponent.
- In Lemma 6, c₃ does not depend on Γ (c₃=1/2 works).

**F8 (cosmetic). Corollary in §0.** For δ∈(d−1,d) it is not claimed that groups with δ_Γ=δ exist. Add the convention inf ∅=+∞.

**Remarks (no correction needed).**

**R1.** The remark in (Q1) about the bound of [HS] is correct and the repair by a smaller ε is complete (§2 above).

**R2 (comparison with [BKS]).** *α(Γ) is equal to the supremum α_aff of all α for which μ is (C,α)-affinely non-concentrated for some C in the sense of [BKS, Def. 1.1, Remark 1.2].* So the words "with round spheres and hyperplanes instead of affine subspaces" in §11 hide no loss: Theorem A(a) removes exactly the constant C.

Proof. α_aff ≥ α(Γ) is Lemma 3. Conversely let α be admissible for α_aff, and let m(ρ) be the supremum of μ(S^{(ρ)}) over the spheres of radius ≥ R₁. Cover Λ∩S^{(ρ)} by balls of radius ρ^{1/2} with bounded overlap. In each of them S^{(ρ)} lies in the Cρ-neighbourhood of a tangent hyperplane, so it has at most the proportion C(ρ/ρ^{1/2})^α of the mass of the ball. All the balls lie in S^{(2ρ^{1/2})}. Hence m(ρ) ≤ Cρ^{α/2}m(2ρ^{1/2}). After j iterations m(ρ) ≤ C_jρ^{α(1−2^{-j})}. So α(Γ) ≥ α. ∎

**R3 (d=2 without P402).** For Γ⁺ ⊂ PSL₂(C) the proof of the text works with E=C, D=2, 𝔼=C⊕R, D₀=1. Write γ(x)=p_γ+ℓ_γ/(x−q_γ). Then Z(b;y,x)=τ^{-1}ℓ_b(p_b−y)^{-2}(x−q_b)^{-2}∈C, and at y=p_b−sv′, x=q_b+sv the vector 𝖴_b is s⁴(G_b·conj(vv′)²,s⁴), |G_b| ≍ 1. These numbers span C, which replaces Lemma 5. The determinant condition follows from the hyperplane condition, because |det_E(a)|=|a|². This is an independent confirmation of the case d=2 of Theorem A(a).

## 7. Earlier or simultaneous results

Searches on 30 December 2026: arXiv (many queries by title and abstract, and all submissions since 1 May 2026 for 12 queries); Hexagon (public interface, 21 terms in title and abstract); Crossref; zbMATH Open (titles and abstracts, and the lists of documents citing Bourgain–Dyatlov (49 entries), Dyatlov–Zahl (54), Li–Naud–Pan (20) and Backus–Leng–Tao (1)); the OpenAlex lists of papers citing Li–Naud–Pan (33), [BKS] (22) and He–de Saxcé (5). The OpenAlex list for Bourgain–Dyatlov could not be loaded (daily limit of the service). **I found no earlier or simultaneous result that contains Theorem A for d ≥ 3 or Theorem D(a).** Closest: Khalil, arXiv:2404.09424v2 (25 July 2024), and [BKS] (all dimensions, exponents depending on C and α); Backus–Leng–Tao, arXiv:2302.11708v3 (9 October 2023), and Peng–Wu (gaps, dependence on constants). Recent papers without overlap: Lequen–Sahlsten, arXiv:2607.18010v1 (20 July 2026; δ>1/2, explicit rates); Jin–Zhang–Zhang, arXiv:2601.19663v1 (27 January 2026; quasi-Fuchsian groups); Soares, arXiv:2610.17276v1 (12 October 2026; d=1). The absence of a hit is not a proof of novelty.

Section 11 is right for my part, up to F4 and F6.

## 8. What I did not check

- The proofs of the quoted theorems. For He–de Saxcé I read the derivation of Theorem 2.1 and Corollary 2.11 from their L²-flattening proposition, but not the proof of that proposition (the sum-product part). The proofs of Dyatlov–Zahl and Sullivan I did not check.
- The proof of Theorem 3 in P402 (d=2); R3 gives an independent route to the lower bound.
- §§7, 8, 9.2, 9.3 (other referee). In §11 I checked only the sentences that concern my part.
- The size of any exponent. The exponents of Theorem A(a) for d ≥ 3 are not explicit, as the text says.

## 9. Conclusion

Theorem A(a), Theorem A(b) and Theorem D(a) stand. The new points of the proof are correct: the exchange of roles between the blocks b and the outer variables (q_a,p_{a′}), which reduces all affine hyperplanes of M_d to round spheres, and the box inequality for the determinant. I confirmed both by a second derivation. Needed changes: F1 (one sentence), F5 and F6 (corrected wording and credits); recommended: F2–F4, F7, F8. **Part A: VALID WITH MINOR FIXES.**
