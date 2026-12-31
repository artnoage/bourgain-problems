*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-SHORT-SUMS-FOR-ALL-LENGTHS.md` (Sections 1 and 2). It found no gap and no wrong statement. Its remarks R1 to R7 concern the wording only; they are carried out in the published version, in part with the words of the author. The note refers to its second derivations (Section 7 of the report), to A and B in a remark after the proof of Lemma 4 and to C in the proof of Proposition 6. The numbers of lines are those of the audited version; in the published version they are larger by 2 after line 90, by 4 after line 150 and by 6 after line 262. The letters 𝐃 and 𝐌 are printed in bold; in the original report and in the audited version they are sans-serif letters. The programs are in `checks/short-sums-all-lengths-1`. sha256 of the original report: a38982b0616c544840ecd2ceeced6bd69fd4f6ad470bf59b57a4f5ee44de84a4.*

# Audit of `NOTE-SHORT-SUMS-FOR-ALL-LENGTHS.md`, Sections 1 and 2: letters, Lemma 4, Propositions 5 and 6 (auditor 1 of 3)

**Object.** `NOTE-SHORT-SUMS-FOR-ALL-LENGTHS.md`, first version, 42193 bytes, sha256 910b4b085d4fac8b998a4fca62245d74880cb516a6b08ef21497a151e3f8a88a. "l." means a line of this file. **What I read.** The object: Sections 1 and 2 line by line (three times, the last time after this report was written), all other sections twice as a reader. ALLDIM, Sections 1 to 5, and SSA, Sections 0 to 3, 5, 6, beside it. The source of (Q1): W. He, N. de Saxcé, *Semisimple random walks on the torus*, arXiv:2204.11453v2 (6 January 2025), Section 2 completely. I did not look for or open any report of another auditor.

## 1. Verdicts

| Item | Verdict |
|---|---|
| (1.1)–(1.5), letters (l. 37–55) | VALID |
| 2.1, (2.1), the case d=2 (l. 59–68) | VALID |
| (2.2) and Lemma 4 (l. 70–90) | VALID |
| Proposition 5 (l. 92–98) | VALID |
| 2.3, (2.3) and Proposition 6 (l. 100–120) | VALID |
| **Sections 1 and 2 as a whole** | **VALID** |

I found no gap and no wrong statement. The remarks in Section 2 of this report are about wording only; none of them changes a statement or an exponent. As a reader I found no error in Sections 0 and 3 to 7 either (see Section 9 of this report); this is not a verdict on the parts of auditors 2 and 3.

## 2. Remarks (all cosmetic)

- **R1, l. 47–49.** P=q_a has to be excluded in (1.3), (1.4), because aP=∞ there. It is excluded by the convention before (1.1); one could add "(P≠q_a)".
- **R2, l. 29, 74, 102.** J∈N means J ≥ 1: "degree ≤ 8J" is false for J=0, and 2.3 divides by J. Text: "J∈{1,2,…}".
- **R3, l. 108–116.** For l ≥ 2 the pair (a_{l−1},a_l) lies in S_τ×S_τ, so Proposition 5 is used with r=τ. This is allowed, and it is said later, in Section 4 (l. 178); it could be said here.
- **R4, l. 116.** (Q1) is written with e^{2πi⟨ξ,·⟩}, here the phase is e^{iξ(·)}, and ‖ξ‖ is only comparable with max(|N|\_\*,|c_j|). Both cost a constant. This is harmless, since N,c are in the range M^{1±ε_E/2} and (Q1) allows M^{1±ε_E}. One could say so.
- **R5, l. 118–120.** (2.3) is for ρ-neighbourhoods as in (Q1) (open), while the events in (ii) are "≤ρ". Use (2.3) with 2ρ; the factor 2^{κ_♯} is absorbed for large M, because all inequalities between the exponents are strict.
- **R6, l. 120.** The step "otherwise |𝐃₀(Y_1,…,Y_i,I,…,I)| ≥ c_dρ|𝐃₀(Y_1,…,Y_{i−1},I,…,I)|" is right but short. Possible text: "Let L_i(Y)=𝐃₀(Y_1,…,Y_{i−1},Y,I,…,I). As L_i(I)=𝐃₀(Y_1,…,Y_{i−1},I,…,I), we have ‖L_i‖ ≥ |L_i(I)|/|I|. So |L_i(Y_i)|<c_dρ|L_i(I)| implies that Y_i has distance <ρ from the hyperplane ker L_i, if c_d|I| ≤ 1; and L_i depends only on Y_1,…,Y_{i−1}."
- **R7, l. 55.** The constant c(n) in ‖FG‖ ≥ c(n)‖F‖‖G‖ depends also on d and R₂, that is, on Γ. Nothing else is used.

## 3. Section 1

- **(1.1).** In R^{d+1}: |J(u)|=1/|u|, |J(u)−J(u′)|=|u−u′|/(|u||u′|), and the last coordinate of J(u) is u_{d+1}/|u|². O_γ acts on the first d coordinates. So all three formulas hold for points of H^{d+1} and of R^d. Also tested exactly.
- **(1.2).** ALLDIM, (2.2), with o′: γo′ has bounded hyperbolic distance from (p_γ,λ_γ) for γ≠1. The element γ=1 is included with a constant that depends on o′. The count follows from SSA, (1.2), with |p_g−x| ≤ (1+CK)ρ; if (1+CK)ρ>1, use the total count.
- **Letters.** Σψ_a=1 on the r-neighbourhood of Λ from SSA, (1.6). |∇ψ_a| ≤ C/r, because an element occurs for at most C indices.
- **(1.3).** ψ_a(Z(aP))≠0 gives an index i with v_i=a, |Z(aP)−x_i| ≤ 4r; with the height ≤ r this is |aP−x_i| ≤ √17·r<5r, and SSA, (1.7), applies.
- **(1.4).** The three cases are complete. (i) |P−q_a| ≥ c₂/2, |x−q_a| ≥ c₂/4: |Z(aP)−ax| ≤ |aP−ax| ≤ Crϱ₁. (ii) |P−q_a|<c₂/2, |x−q_a|<c₂: both numbers are 0. (iii) The rest is {|P−q_a| ≥ c₂/2, |x−q_a|<c₂/4} and {|P−q_a|<c₂/2, |x−q_a| ≥ c₂}; there ϱ₁ ≥ c₂/4, and both numbers are in [0,1].
- **(1.5).** I derived ALLDIM, Lemmas 3 and 4(i)–(iii), again. They use the definition of α(Γ), conformality, (Q4)(ii) and the counts of ALLDIM, Lemma 1(ii); neither d ≥ 3 nor the orientation is used. For the letters only λ_b ≍ τ, λ_a ≍ r and upper bounds for counts are used, so the change of the sets S_r (here from SSA, (1.7), there from ALLDIM, Lemma 1(iii)) is harmless. The claim "d ≥ 3 is used only in Section 4 of ALLDIM" is right for Sections 2 to 5 (only Lemma 5 there needs it). In Lemma 4 and Proposition 5 the bound (1.5) is applied to one real coordinate, or to a scalar polynomial. ‖FG‖ ≥ c‖F‖‖G‖ for vector valued G: take a coordinate of G with the largest norm and use compactness.

## 4. Section 2.1 and 2.2, Lemma 4

- **d=2.** J reverses the orientation, so γ preserves it if and only if det O_γ=−1. In complex notation γ(x)=p_γ+ℓ_γ/(x−q_γ), |ℓ_γ|=λ_γ, O_γw=(ℓ_γ/|ℓ_γ|)w̄. Then Z(b;y,x)w is the conjugate of z_bw with z_b=τ^{-1}ℓ_b(p_b−y)^{-2}(x−q_b)^{-2}, and O_aZ(b;y,x) is the multiplication by (ℓ_a/|ℓ_a|)z_b. So 𝐌 is the plane of the antilinear maps, E_0 ≅ C, and X↦O_aX is an isometry of 𝐌 onto E_0. This agrees with the remark at the end of ALLDIM, Section 5. With one orientation reversing letter, Z leaves 𝐌 (tested); so the hypothesis on the orientation is needed for this form of the proof, and Section 6 removes it for Theorem 1.
- **(2.1).** w_a(p_b)≠0 and w_b(p_{a′})≠0 give |p_b−q_a|,|p_{a′}−q_b| ≥ c₂ by (1.4); all p_γ,q_γ are bounded; so ζ is bounded from above and below.
- **Degrees.** For n ≥ 1: Z-part 8(n−1)+4, e_j-part 8(n−j), e_\*-part 8n; for n=0: 4 and 8. So ≤ 8J for J ≥ 1. Coefficients ≤ C, as g_b∈[c,C].
- **(2.2).** At y=p_b, x=q_b every component except the e_n-component has a positive power of |p_b−y||x−q_b| or (n=1) the factor K(0)=0.
- **Base n=0.** ALLDIM, Lemma 6, with ρ^{2^{-J}}∈[τ^{1/2},1]. For d=2: with y=p_b−sv′, x=q_b+sv one needs that the R_{v′}O_bR_v span 𝐌. They are all the reflections, and two orthogonal ones are a basis with bounded coefficients. The condition m−1<dim 𝐌 for 1 ≤ m ≤ 𝐃 is what makes ζ↦max_{|X| ≤ 1}|ζ∧X| a norm. ‖Ω″‖ ≥ c‖Ω_𝐛‖ does not depend on the space.
- **Step (n−1,m)→(n,m+1).** (i) Range: 1 ≤ m ≤ 𝐃+n=dim 𝔼_{n−1} is exactly the range in which the induction hypothesis is available, and with m=1 it covers all 1 ≤ m′ ≤ dim 𝔼_n. (ii) The wedge with 𝖴_b^{(n)} is evaluated only at the point (p_b,q_b): |Ω_{(𝐛,b)}^{(n)}(p_b,q_b)|=g_b^{2n}|Ω_𝐛^{(n)}(p_b,q_b)∧e_n|. (iii) u_1∧⋯∧u_m∧e_n=πu_1∧⋯∧πu_m∧e_n for the projection π along e_n, and |ω∧e_n|=|ω| for ω∈∧^m𝔼_{n−1}. (iv) π𝖴^{(n)}=(|p−y||x−q|)^{ℓ(n)−ℓ(n−1)}𝖴^{(n−1)}: the Z-, e_j- (j<n) and e_\*-components have the common factor; ℓ(1)−ℓ(0)=0, otherwise 4. (v) Π, Ω_𝐛^{(n−1)} and so F depend only on b_1,…,b_m; the letter b enters only through the point (p_b,q_b). So (1.5) may be used for fixed 𝐛. (vi) ‖ΠΩ_𝐛^{(n−1)}‖ ≥ cρ^e, |F(p_b,q_b)| ≤ Cρ^{2e} ≤ C₆ρ^e‖F‖; C₆ρ^e ≥ τ^{1/2} since e ≤ 1, C₆ ≥ 1. If C₆ρ^e>1, then ρ ≥ c and the trivial count suffices. (vii) Exponents: e(0,m) ≤ 2^{-J−1}, e(n,1)=2^{n−J−1}, e(n,m+1)=2e(n−1,m) ≤ 2^{n−J−1}; so e(J,·) ≤ ½. (viii) The degree of F is ≤ 8nm ≤ n_\*. (ix) One constant c₅ (≤ ½ and ≤ all g_b^{2n}) for all (n,m) is enough. (x) Tuples with equal letters have Ω=0; they are inside the exceptional set, and this is consistent, as c(n,m)/2<δ for m ≥ 2.

## 5. Proposition 5

- *From hyperplanes to Ω.* If W={⟨ν,·⟩=t}, |ν|=1, then the vectors 𝐱_{b_i}+e_\* have scalar products <ρ with (ν,−t), whose length is ≥ 1. After a rotation one column of their matrix is ≤ ρ; so the determinant is ≤ Cρ. The scalar factors (|p_b−y||x−q_b|)^{ℓ(J)} at (y,x)=(q_a,p_{a′}) are ≤ C. The bound holds for all W with the same C₄, so the supremum over W stands on the left side.
- *From (q_a,p_{a′}) to norms.* For fixed 𝐛 with ‖Ω_𝐛‖ ≥ c₅ρ^{1/2}, |Ω_𝐛(q_a,p_{a′})| ≤ C₄ρ implies |Ω_𝐛(q_a,p_{a′})| ≤ (C₄/c₅)ρ^{1/2}‖Ω_𝐛‖, and the second bound of (1.5) counts the pairs. The other 𝐛 are counted by Lemma 4. The order of the summation over pairs and 𝐛 is interchanged; this is right, since all terms are ≥ 0.
- *Range.* ρ ≥ M^{-1}=τ^{1/4}, so Lemma 4 (ρ ≥ τ^{1/2}) and (1.5) (ϵ=Cρ^{1/2} ≥ τ^{1/2}) apply; ϵ ≤ 1 for small τ.
- *Number of bad pairs.* Chebyshev and the sum over dyadic ρ₁ ≤ 2M^{-ε_b} give CM^{-ε_bc₄} ≤ CM^{-ε_bκ_♯}. For the remaining pairs θ ≤ ρ₁^{c₄/𝐃′} ≤ (2ρ)^{2κ_♯} ≤ ρ^{κ_♯}, and the last step is equivalent to ρ ≤ ¼.
- κ_♯ depends only on Lemma 4 and (1.5), not on ε_b. So ε_b may be chosen in 2.3 as a function of κ_♯: no circle.

## 6. Proposition 6

- **(Q1) for E=E_0⊕R^J.** In the source E is any normed finite-dimensional semisimple algebra over R, in Theorem 2.1 and in Corollary 2.11; E=R⊕⋯⊕R (Li) and simple E are named as special cases. The proof in Section 2 of the source (sum-product theorem, L²-flattening, Fourier decay) treats E=E_1⊕⋯⊕E_r; nowhere is E supposed to be simple. M_d(R)⊕R^J (d ≥ 3) and C⊕R^J (d=2) are semisimple with unit. The number of factors depends on (E,κ), ε on (E,κ,D₀), and the bound for the scale on E, its norm, κ,D₀ and the third parameter. The statement is monotone in ε, so "making ε_E smaller" is allowed. I did not check the papers on which the source relies.
- **Splitting.** f_l=f_{l,0}−f_{l,1}+i(f_{l,2}−f_{l,3}), 0 ≤ f_{l,m} ≤ 1, gives 4^k sums with measures θ_l′ ≤ θ_{a_{l−1},a_l}. If one mass is <M^{-ε₂}, the sum is ≤ (c₃τ^δ)^{-k}M^{-ε₂}. Otherwise division by the mass costs M^{ε₂}, which is (2.3).
- **Product.** In E_0 the product of the first components is O_{a₀}Z_1O_{a₁}Z_2⋯O_{a_{k−1}}Z_k. ‖·‖ is multiplicative on R_+O(d), so the other components are (ζ_1⋯ζ_k)^{2j}. The phase is a real linear functional ξ of the product; ‖ξ‖ is comparable with max(|N|\_\*,|c_j|). For d=2 only the projection of N to E_0 matters; for N=fu^T its Hilbert–Schmidt norm is |f||u|/√2 (tested exactly).
- **(i)** The support is in a ball of radius C ≤ M^{ε_E}. **(iii)** For ρ ≤ M^{-ε_b} by (2.3) and ε₂ ≤ ε_E; for ρ ≥ M^{-ε_b} by 1 ≤ M^{ε_bκ_♯}ρ^{κ_♯} and ε_bκ_♯ ≤ ε_E. Additional independent summands do not increase sup_Wη(W^{(ρ)}); proper affine subspaces lie in hyperplanes.
- **(ii)** det_E(a)=(det a_0)^d∏a_j for d ≥ 3, and det(a_0)∏a_j for d=2, where |a_0|² (complex) is the 2×2 determinant. If |det_E| ≤ M^{-ε_E}, then |det(y_0+x_0)| ≤ M^{-ε_E/(2d)} or |y_j+x_j| ≤ M^{-ε_E/(2J)} for one j; right in both cases. The hyperplanes used are {x_j=const} and (hyperplane of E_0)⊕R^J. The radii M^{-ε_E/(2J)} and C_dM^{-ε_E/(2d²)} are in the range of (2.3), because ε_b=ε_E/(8d²J) is smaller than both exponents. The alternating sum of det(y_0+⋯) is 𝐃₀(Y_1,…,Y_d), independent of y_0 (tested exactly); 𝐃₀(I,…,I)=d!. Exponents: ε₂−ε_Eκ_♯/(2J) ≤ −ε_Eκ_♯/(4J); ε₂−ε_Eκ_♯/(2d²)<−ε_Eκ_♯/(4d²); after the root of order 2^d and the sum over j the bound is ≤ M^{-ϑ}; ϑ<ε_Eκ_♯.
- **Conclusion.** ε₃ is the minimum of ε₂ and the exponent of (Q1) for (E,κ_♯,d,ϑ); it depends only on d,α₀,J, and τ₀ only on Γ,J,α₀.

**Order of the constants.** Γ,o′,ϕ → c₂,R₂ → c₃ → Lemma 4 → κ_♯ → (k,ε_E) → ε_b,ε₂,ϑ → ε₃ → τ₀. No constant is used before it is chosen. No sentence of Sections 1 and 2 is stronger than what is proved.

## 7. Second derivations

**A. The induction step of Lemma 4 without the points q_b.** I take this step as the most critical one. For n ≥ 1

 𝖴_b^{(n)}(p_b,x)=g_b^{2n}e_n *for every* x∈R^d,

because every other component contains a positive power of |p_b−y| or the factor K(p_b−y). So ‖Ω_{(𝐛,b)}^{(n)}‖<c₅ρ^{2e} implies |(ΠΩ_𝐛^{(n−1)})(p_b,x)| ≤ Cρ^{2e} for *all* x∈B(0,R₂). Let F(y,x)=Σ_βf_β(y)x^β be the largest coordinate of ΠΩ_𝐛^{(n−1)}, ‖F‖ ≥ cρ^e, and choose β with ‖f_β‖ ≥ c‖F‖. Then |f_β(p_b)| ≤ Cρ^{2e} ≤ Cρ^e‖f_β‖. The balls B(p_b,Cτ), b∈S_τ, have bounded overlap and μ-mass ≥ cτ^δ, and |f_β| ≤ Cρ^e‖f_β‖ on them, as τ ≤ ρ² ≤ ρ^e. By ALLDIM, Lemma 4(i) (one variable), there are ≤ Cρ^{ea}τ^{-δ} such b (if Cρ^e>1 this is trivial). So the step holds again, with c(n,m+1)=min(c(n−1,m),e(n−1,m)a). It uses neither the joint distribution of (p_b,q_b) nor the third count of ALLDIM, Lemma 1(ii). (2.2) for all x was tested exactly.

**B. The base n=0 for d=2 without the points q_b.** Let y=p_b−sv′, s=ρ^{e_{m+1}/3}, |x−q_b| ≥ ½, v=(x−q_b)/|x−q_b|. Then 𝖴_b^{(0)}(y,x)=s²|x−q_b|²(g_bR_{v′}O_bR_v,s²|x−q_b|²). For fixed x and variable v′ the R_{v′}O_bR_v are all reflections. So |Ω_𝐛(p_b,x)∧(X,0)| ≤ Cs for X∈𝐌, |X| ≤ 1, hence |Ω″(p_b,x)| ≤ Cs, first for these x, then for all x∈B(0,R₂). With ‖Ω″‖ ≥ c‖Ω_𝐛‖ one finishes as in A, with e_m=e_{m+1}/6. (For d ≥ 3 this shortcut does not work as it stands, because for one x the span is only {symmetric matrices}·O_bR_v; the text uses both poles.)

**C. Condition (ii) of NC₀.** Put m_i=|𝐃₀(Y_1,…,Y_i,I,…,I)|, m_0=d!. If m_d<(c_dρ)^dm_0, let i be the first index with m_i<c_dρm_{i−1}. Then m_{i−1}>0, and with L_i as in R6 dist(Y_i,ker L_i)=m_i/‖L_i‖ ≤ m_i|I|/m_{i−1}<ρ. Given all variables except Z_i^1, this puts Z_i^1 into the ρ-neighbourhood of a fixed hyperplane; (2.3) bounds the probability by M^{ε₂}(2ρ)^{κ_♯}, and there are d indices. For d=2 no polarisation is needed at all: |y_0+x_0|² ≤ t implies |Re(y_0+x_0)| ≤ t^{1/2}, a neighbourhood of one line.

## 8. Programs (each with its output)

1. `exact_tests.py` (rational arithmetic). For d=2,3,4: (1.1); Z^TZ=ζ²I; the polynomial form of 𝖴^{(n)}, n ≤ 3. For d=2,3: (2.2), also at (p_b,x) and (y,q_b) for arbitrary x,y; |Ω_𝐛^{(n)}∧e_n|=|ΠΩ_𝐛^{(n−1)}|, n ≤ 3; det_E; the alternating sum. For d=2: Z∈𝐌, O_aZ∈E_0; |fu^T| on E_0. All hold. *Rank:* the vectors (Z,ζ²,…,ζ^{2J},1) of 𝐃+J+1 random letters were linearly independent in every case tried (d=2, J=0..5, 30 trials each; d=3, J=0..3, 8 each; d=4, J=1,2, 2 each).
2. `constants_test.py` (exact): the inequalities between ε_E,ε_b,ε₂,ϑ and all exponents of (ii),(iii), d=2..8, J=1..20, and the recursion for e(n,m) with its range of m: 19998 inequalities, none violated.
3. `schottky_test.py`, `schottky_small_rho.py` (floating point): letters of concrete Schottky groups, d=2 (13734 letters) and d=3 (2540 and 2684 letters). The largest concentration of 𝐱_b(q_a,p_{a′}) near hyperplanes that a local search found (so a lower bound for the supremum) decreases with ρ for J=0..3 (d=2) and J=0..2 (d=3), at smaller ρ for larger J (d=2, J=3: below 0.03 only at ρ=10^{-8}). It cannot fall below a floor given by the finite number of letters, since some hyperplane contains any 𝐃+J of the vectors. For a Fuchsian group (α=0) all mass lies on one hyperplane, as it must. The lower tail of ‖Ω_𝐛^{(n)}‖ is as in Lemma 4, down to the share of tuples with equal letters.
4. `oscillation_test.py` (Monte Carlo): the means of Proposition 6 for k=1..4 (d=2, J=1,2; d=3, J=2) decay with M for frequencies in N only, in c only and in both; most slowly for c only (the largest value at M=3000 is 0.22, for d=2, J=2, k=4).
5. `group_sums_test.py` (floating point): sums as in Theorem 3 with P=Rt, Rt², Rv₁t, Rv₁, and as in Theorem 1 with κ=1,½,⅓,¼: decay, and a mean square of the size of square root cancellation.

Programs 3 to 5 are illustrations, not proof.

## 9. The rest of the text, as a reader

I recomputed, and found right: Lemma 7 (heights s₁r_{i+1}⋯r_n, both directions of (b), (3.1), the error Cr_i⋯r_ns₁² in (c), and that ALLDIM, Lemma 2(iii), does not need z,z′∈Λ); (4.1), (4.2), (4.4); Case 1 (Rr′=R^{-4} ≤ M^{-2}, M₂τ ≤ M^{-2}); Case 2 (Y∈[R^{1/5},R^{2/5}], 2/(25k) ≤ e ≤ 1/(4k), M ≥ R^{2c₇}, |N|\_\* ≍ Yτ^{2k}|Z_g−Z_{g′}|); the constants, jets, first cube, chain and end of Theorem 9 against SSA, Section 3; the reduction to Γ⁺, (6.1), (6.2), the intervals and Corollary 2 against SSA, Section 5. Both cases of Theorem 3 use Proposition 6 inside its hypotheses: N=0, f_l=ζ_l^{iθ} in Case 1; f_l=1 and |c_j(g)−c_j(g′)| ≤ M in Case 2.

## 10. Limits

The verdict covers Sections 1 and 2. The statements of SSA and ALLDIM outside the places named above, and the theorem of He and de Saxcé, are taken as given. No search of the literature was made. Numerical evidence is not proof.
