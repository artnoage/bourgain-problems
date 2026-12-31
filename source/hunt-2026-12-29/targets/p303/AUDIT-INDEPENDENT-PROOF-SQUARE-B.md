*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is `INDEPENDENT-PROOF-SQUARE.md`, Parts 4 and 5 and Section 8.2. The report lists eight points of version 1. An addendum is about version 2, the final version of the author, who has repaired F1, F2, F7 and parts of F3 and F4 himself. The rest of F3 and F4, F5 and the two new remarks of the addendum are carried out in the published version, with the words of the report; F6 and F8 ask for no change. sha256 of the original report: `518469a2bfde6e1b1f6d3d9b7435a03866ac608efd98d77aa1d963de3b276737`.*

# Audit by auditor B: Parts 4 and 5, Section 8.2, Proposition 5.4

**Result.** I found no gap and no invalid statement. Parts 4 and 5 and Section 8.2 are VALID WITH MINOR FIXES. Proposition 5.4 follows from the single certificate of 8.2 for all 16 components of the set of folds. There are six small corrections (F1 to F5 and F7). Each has a corrected text below, and none of them changes a statement that is used later.

**Object.** The first complete version of the text (version 1, Parts 0 to 9), 101948 bytes, sha256 `eba5b190c5b00cf1759875d0a9322ffe027b299258e53cfe536d91262f422f84`. I first audited Parts 4 and 5 in an earlier version that ended with Part 5, 54835 bytes, sha256 `c0d95b58008888663aa04d1cb2f763aa2f8279500aa01c5fdbd7f38e5da72366`. Both hashes are checked. The complete text begins with exactly these 54835 bytes, so Parts 4 and 5 have no changed passages and all verdicts hold for both versions.

**Scope.** Lemmas 1.3, 2.3, 2.4, 2.5 and Proposition 2 are taken as given; they belong to the part of auditor A. Not audited: Parts 0 to 3, 6, 7, 9 and Sections 8.3 to 8.5. I read them only for the notation and to see how they use Parts 4 and 5.

**Sources.** I read only these two texts and, after my own programs for 8.2 had finished, the author's `cert_a.py` and `cert_fold.py`. I opened no other text on this question, no report of another agent, and not the public repository. Whatever I add below is my own derivation.

**Proof and test.** "Test" means a floating point computation; it proves nothing. The certificate for 8.2 (Section 6) is in exact and ball arithmetic. The star of the adjoint is written ∗.

## 1. Verdicts

| item | verdict |
|---|---|
| 4.1: (4.1), (4.2), (4.3), (i), (ii) | VALID |
| Lemma 4.1 | VALID |
| Lemma 4.2 | VALID WITH MINOR FIXES (F1) |
| 4.4 and (4.6) | VALID WITH MINOR FIXES (F4) |
| **Part 4 as a whole** | **VALID WITH MINOR FIXES** |
| Lemma 5.1 | VALID |
| (5.1) | VALID WITH MINOR FIXES (F3) |
| Lemma 5.2, (5.2), (5.3) | VALID (F5 is wording) |
| 5.3: (5.4), (5.5) | VALID WITH MINOR FIXES (F2) |
| Proposition 5.3: (5.6), (5.7), B_0=B_1=B_2=0 | VALID |
| Data of B_3: (5.8), analyticity of B_3 on 𝓕 | VALID WITH MINOR FIXES (F4) |
| Section 8.2: the coin, (8.1), (8.2), (8.3), data at the cusp, B_3 | VALID WITH MINOR FIXES (F7) |
| Proposition 5.4, for all 16 components | VALID |
| **Part 5 as a whole, with 8.2** | **VALID WITH MINOR FIXES** |

## 2. Findings

**F1. Lemma 4.2, proof, case κ_1=0: "So a further critical point with κ_1,κ_2≢0 exists iff c'=0".** Minor.
By (i), P=0 and ∇P=0 give a critical point only if the eigenvalue there is simple. The text does not say this. It is true: q=0 and x≠0 give det K'=-(x^2+y^2)≠0, so rank 𝒦(r)≥2 for every r.
*Add:* "(At the centre the eigenvalue is simple, because det K'≠0 implies rank 𝒦(r)≥2.)"
The same remark is needed for "If pq=0, then … there is a third critical point". There x≠0, because det Q=-x^2≠0.

**F2. Section 5.3, displayed block form of 𝔐.** Minor, but the display is false if F is a fixed space.
With F=u_0(0)^⊥ and τ≠0, the term πφ_{00}ς^{-1}u_0(τ)u_0(τ)^∗ has off-diagonal blocks O(τ/ς) and an FF-block O(τ^2/ς), not O(1) and O(τ). The conclusion "N is holomorphic near 0" is correct.
*Corrected text:* "Use the decompositions Cu_0(τ)⊕F(τ), F(τ)=ker u_0(τ)^#, which depend analytically on τ."
Or, without blocks: "H=ς𝔐 is holomorphic, and H(0,θ,τ,τ')=πφ_{00}(θ)𝒜_{00}(τ) has rank one. So the 3×3 minors of H are O(ς^2), and det H=ς^3g with g holomorphic. At τ=τ'=θ=0 the block form gives g(0)=πφ_{00}(0)|u_0|^2det(P_FKP_F restricted to F)≠0. Hence N=ς·adj(H)/det H is holomorphic near 0."
In the inner part of Proposition 5.3, τ=±ε^4, so the wrong terms are O(ε^3) and harmless.

**F3. (5.1), use of Lemma 1.3.** Minor: the hypotheses hold, but they are not verified.
The discs ℬ' and condition (1.2) are not mentioned, and "Im S>0 on the shifted path" is only asserted.
*Add:* "Take ℬ'={|x|≤r/2, |y|≤r''} with r^3/8<r''^2<r'^2. On ℬ\ℬ' either |x|≥r/2 and χ=1, or E≥r''^2-r^3/8>0 at C_0; so (1.1) holds there. For real C near C_0, Im E(Φ_η)=-ηχ(3x^2-3t-η^2χ^2)≤0, since χ>0 only for |x|≥r/4 and |t|+η^2 is small. This is (1.2), and it gives Im S≥Im s>0 on the shifted path."
Also fix the orientation of y so that det ∂κ/∂(x,y)>0; this is needed for the square root in (5.1a).

**F4. 4.4: "connected analytic manifold of dimension 15 with an immersion to U(4)" and "real-analytic on 𝒯"; 5.3, data of B_3: "it is analytic on the stratum 𝓕".** Minor: two reasons are missing. The statements are true.
(a) *Immersion.* For (A), (B), (C0) the point x_1 is regular, so x_1(C), and with it (T,Δ,a:b,K), is an analytic function of C. For 𝓕 use Lemma 2.3(iii): on {g=0} the fold point is the analytic function ξ_0(C).
(b) *Uniqueness.* The local analytic functions fit together on 𝒯 only if the data do not depend on choices. For pairs, G and a_j in (1.4) are determined by M at the neighbouring coins with ω_1≠ω_2 (continue M around ω_j), and then on 𝒯 by continuity. For folds:
*Add after (5.8):* "For C∈𝓕 take e∈ker H(C) and n⟂e as in Lemma 2.3(iii). Then the coordinates (x,y) are unique up to the sign of y, and 𝒜 does not depend on the choice of u. So K and the 𝒜_{ml}, and with them B_3, are well-defined real-analytic functions on 𝓕. On a component of 𝓕 where the second derivative transversal to ker H is negative, B_3(C) is defined as the complex conjugate of B_3(C̄)."
Then B(t)=-(3/2π)t^3(B_3+O(t)) holds on all 16 components.
Remark: other normal form coordinates may be used too. For example, the flow of `2y∂_x-(3x^2-3t)∂_y` preserves x^3-3tx+y^2 but changes u_2 and w_1. B_3 stays the same, because by (5.6) and (5.7) it is the leading coefficient of log|t|. (Test: relative change below 3e-27.)

**F5. Lemma 5.2, proof: "On the paths |S|≥c'|ς|^6".** Wording.
On the real path this bound is not uniform for arg ς→0 or arg ς→π/6, because a zero of S approaches the path. *Say:* "Start with arg ς=π/12, where the path [-r,r] satisfies the bounds, and rotate from there. Take L>max|X_j(θ)| and 2L|ς|^2<r."

**F6. Remark, not an error.** B_3 has rank ≤3 for all data, so 0 is always an eigenvalue.
Reason: φ_{20}=θφ_{00}. So the part of N_{4,k} with the right factor u_2^∗N_0 exists only for k=1, and there the factor in (5.7) is 1-e^{iπ(4-4)/3}=0. Hence N_0^∗u_2 and N_0^∗w_1 enter B_3 only in the form v_0'y^∗+yv_0'^∗, and B_3 acts on span(v_0',N_0^∗u_1,y). The eigenvalue 0 in 8.2 is therefore exact. The certificate of 8.2 is of the right kind, because it separates four eigenvalues by sign changes and does not need det B_3≠0.

**F7. Section 8.2, proof of (8.2), step (β): "For |κ_2|≥ε, Ψ_s→Ψ_0 uniformly".** Minor, but the sentence is false.
At v=-2/3 (τ=0) the two zeros of P(·,v) meet, and Ψ_0 is unbounded there: |Ψ_0| grows like 1.08|v+2/3|^{-1/2}. The limit of the integral is still correct.
*Corrected text:* "For |κ_2|≥ε, Ψ_s→Ψ_0 in L^1. Away from v=-2/3 the convergence is uniform. Near v=-2/3, Ψ_s=𝒫_1+𝒬_1𝒟_1^{-1/2} with 𝒫_1,𝒬_1,𝒟_1 analytic in (κ_2,s), where 𝒟_1 is the discriminant in w of w·det(1-e^{is}D(κ)C). It has one simple zero κ_2=κ^•(s). So |Ψ_s|≤C|κ_2-Re κ^•(s)|^{-1/2} with C independent of s, which is uniformly integrable."
Section 8.3 does not have this problem. There the discriminant of P(·,v) is (x^2-pq)t^2 in the cases (A), (B), and in the case (C0) the two zeros meet only at v=v_0 (checked exactly).

**F8. Remarks on 8.1 and 8.2, no correction needed.**
- 8.1 says that poles are computed exactly in Q(i). The pole p=-(-2+3i)^{1/2} of f in 8.2 is not in Q(i). The program encloses it in a ball and certifies its quadrant, which is enough.
- The program's check "the product with (5.8) is 1" covers the weights -1 to 4. This alone does not determine N_{5,k}. But the recursion is finite and exact, and my different algorithm gives the same B_3.
- Adding cu_0 to u_2 also adds c̄u_1u_0^∗+cu_0u_1^∗ to 𝒜_{30}. These terms vanish between N_0 and N_0.

## 3. What was checked in Parts 4 and 5

The letters (a) to (i) are groups of questions.

**(a) 4.1.** I re-derived (4.1), (4.2), (4.3) and Σ(r). The key identity is Y=2i(K_T-K)(K+i)^{-1} on u_1^⊥ and Yu_1=-2iu_1. Test: 40 random triples (K, a:b, κ) with 40 digits, all errors below 1.3e-38, also for the limit in (ii). (i) holds because κ↦r is a local diffeomorphism for κ_1,κ_2≢0, and because the determinant vanishes at least to second order at a multiple eigenvalue. Every T with energy 0 mod π is D(κ) for some κ, by the deck transformation, so (i), (ii) and κ=0 cover all cases.

**(b) Lemma 4.1.** Correct: Q=cẽẽ^T; the formula m·ẽ^⊥=-y Im(âe_1k_1+b̂e_2k_2) and its relation to (2.4); the exclusion of pq=0; the dimension 3+3+1+8=15. The 16 sign patterns, the connectedness of each set, and the action of the four symmetries on (σ',s,sign y,s_3) were re-derived. They were also tested on random fold coins of all 16 patterns, and the orbit of one pattern has 16 elements. (2.4) agrees with a direct third derivative (test, 2e-23).

**(c) Lemma 4.2.**
- *Cases.* I solved (4.4) again. If det K'≠0, then ρ=iK'η and K_{33}=η^TK'η. If det K'=0, then K'=λzz^∗, det Q=y^2 and ρ=μz. κ=(0,0) gives only x_1. The cases κ_1=0 and κ_2=0 are covered by (ii).
- *The point x_2.* Simplicity, balancedness, full support and nondegeneracy hold in all three cases. I re-derived (4.5), v_0=m_1/(âx), the expansion at r_1=∞, the centre and c'.
- *No third point.* pq=0 or c'=0 gives a third critical point of the same energy, so C∈Σ (with F1). Test: for 12 random coins of each class, a search over the whole torus finds exactly the two stated points with the stated types. For (C0) with c'=0 or p=0 it finds exactly three.
- *Components.* I counted 4,2,2,4,4,4,4,4 components. E↔W, N↔S and C→C̄ keep the normal form at x_1 and are transitive in each class. An exchange of x_1 and x_2 is not needed. The axis swap is needed only to bring the case κ_2=0 to (C0).

**(d) 4.4 and (4.6).** Other critical points may degenerate or meet on 𝒯, but by Lemmas 4.1 and 4.2 never at the energy of the event. G and a_j at this energy depend only on M near this energy, so they are analytic on all of 𝒯. By Proposition 2, W^c is a hypersurface near C with both sides in W, so ∂W_i contains the image of a non-empty open subset of 𝒯. This is used for one W_i at a time, so it does not matter how many components of W touch the stratum.

**(e) Lemma 5.1.** Correct: 16t^3=(h(ξ_+)-h(ξ_-))^2; w(C_0)=q_3/2; dt≠0; the two monodromies are different transpositions; existence and uniqueness of the isomorphism; one branch works on the connected set {t≠0}, and t=0 follows by closedness; reality follows from uniqueness; analyticity follows from Cauchy's formula. (Test: series for one coin with 80 digits.)

**(f) (5.1), Lemma 5.2, (5.3).**
- The branch of S^{-1/2} and the factor i·(-iπ)=π are right. F3 supplies the hypotheses of Lemma 1.3.
- The continuation in arg ς is correct: the zeros rotate by 4π in x, and S^{-1/2} changes sign after one turn around three simple zeros, so the integrals over the doubly traversed circles vanish. The bound C/|ς|, the holomorphy in (ς,θ,τ), the absence of logarithms and the convergence of the double series for small r are correct.
- Test of (5.3): 15 pairs (m,l), random complex θ, relative error 1e-36.
- Test of (5.1) with (5.2) on the walk itself (coin I of Section 5, t=0): the coefficients of ς^{-1}, ς, ς^3, ς^5 agree up to 1e-28, 3e-25, 2e-22, 2e-19.

**(g) 5.3.** At C_0, P_F𝒜_{00}=0 and all other terms of (5.2) tend to 0 or to K for s→0. So P_FM(s;C_0)P_F→P_FKP_F, and Re P_FKP_F≥½ by (0.1). (5.5) follows from MN=NM=1 at the orders ς^{-1} and ς^0. N_{0,k}=0 for k≥1. Treating the t in K̂ as a parameter τ' is legitimate: N is analytic in (τ,τ'), and τ=τ'=t is put at the end. Test: B_3 does not change if a term Rθς^4 is added to 𝔐.

**(h) Proposition 5.3.**
- *Outer part.* Termwise integration is justified, because the double series converges absolutely at both ends and the denominators (i+j)/6+1 are ≥1/6 in modulus. The exponents (w+w'+6)/4 of |t| are right. A logarithm appears only for i+j=-6. For s<0 the factor is e^{iπ(j-i)/6}=-e^{iπj/3}, which gives 1-e^{iπ(w'-4k')/3}. w+w'≥0 forces κ≥2.
- *Inner part.* The critical values in ξ are ±2 for t>0 and ±2i for t<0. |M_j|≤C^{j+1}ℓ and Re φ(ξ)≥c>0 hold. The exceptional set has measure O(e^{-c'/ε}), and |N|≤2 there. No log ε appears.
- *Joining.* Both parts end at |s|=Λ|t|^{3/2} with one fixed Λ, so nothing has to be matched. The constants are chosen in the order r, (c,δ), Λ, δ_1, then small t. There is no circle.
- *B_0=B_1=B_2=0.* Correct. c_{11}=0 was recomputed, and Section 4(b) proves it in a different way.
- *Data of B_3.* The terms with w=0 or w'=0 have factor 0. The u_0-parts of 𝒜_{30} and 𝒜_{01} and the t-dependence of K̂ do not matter. Another choice of the coordinates (x,y) changes u_2 and w_1, but not B_3 (F4). N_{w,k} is analytic in τ=τ'=t, so B(t) is one analytic function for both signs of t.

**(i) Proposition 5.4.** The discriminant is a homogeneous polynomial of degree 12 in the matrix entries, so the coefficient of (4 log ε)^{12} is disc B(t). The expansion in ε^j(log ε)^i is unique, so disc B(t)≡0 and disc B_3=0. This works for either sign of t. See Section 7 for the 16 components.

## 4. Second derivation of the critical step (Lemma 5.2 with (5.7))

**(a) Lemma 5.2 by reduction to two integrals.** Put S=s-x^3+3tx. From

`d/dx(x^nS^{1/2}) = [n s x^{n-1}+(3n+3/2)t x^n-(n+3/2)x^{n+2}]S^{-1/2}`

every integral ∫x^mS^{-1/2}dx over [-r,r] equals a_mJ_0+b_mJ_1+(boundary terms), where J_i=∫x^iS^{-1/2}dx. Here a_m and b_m are polynomials in (s,t), quasi-homogeneous of weights 2m and 2m-2 for the weights s:6, t:4, x:2. The boundary terms are holomorphic in (s,t) near 0, since S(±r)≠0. By induction |a_m|≤(Cρ)^m and |b_m|≤(Cρ)^m/ρ for |s|≤ρ^3, |t|≤ρ^2. So the power series 𝒜_e(x,S) can be summed for small ρ. Up to terms holomorphic in (s,t), J_0=ς^{-1}φ_{00}(θ) and J_1=ςφ_{10}(θ). Therefore

`M(ω+s)=Ĝ(s,t,τ)+𝐚(s,t,τ)ς^{-1}φ_{00}(θ)+𝐛(s,t,τ)ςφ_{10}(θ)`, with Ĝ, 𝐚, 𝐛 holomorphic near 0.

φ_{00} and φ_{10} are holomorphic for |θ|<4^{-1/3}, because the zeros of 1-X^3+3θX stay different. This is Lemma 5.2 without the rotation of the path. It also gives φ_{20}=θφ_{00}, φ_{30}=(9/5)θφ_{10}+(2/5)φ_{00} and φ_{01}=(3/5)φ_{00}+(6/5)θφ_{10}. These agree with (5.3) (test, 1e-40).

**(b) c_{11}=0 without the values of the Beta function.** Let I_0=ς^{-1}φ_{00}(θ), I_1=ςφ_{10}(θ), s,t real, Δ=s^2-4t^3. The same reduction gives

`∂_sI_0=-(sI_0+2tI_1)/(6Δ), ∂_sI_1=(2t^2I_0+sI_1)/(6Δ)`.

The trace is 0, so I_0 conj(I_1)-I_1 conj(I_0)=:-2id is constant in s. The constant is the same for large s>0 and for large -s>0, because φ_{00}(0) and φ_{10}(0) have the phases e^{-iπ/6} and e^{iπ/6}; its value is d=4π. It follows that

`1/|I_0|^2=-(3Δ/(td))·∂_s arg I_0`.

For large |s|, arg I_0=-arg ς+Im(l_0+l_1θ+l_2θ^2+l_3θ^3+…). The term t^2/|s| of 1/|I_0|^2 comes only from Im(l_3)θ^3=Im(l_3)t^3/s^2. This is real and even in s, so its derivative is odd. Hence the coefficients of t^2/|s| for s>0 and for s<0 are opposite and cancel. For κ=2 only the terms with w=w'=1 count, and they are |I_0|^{-2} times a constant matrix. So B_2=0. (Test: the identity holds up to 3e-42, with d=4π for both signs of s.)

**(c) The rule for the logarithm.** By (a) the outer integrand is a double series in t and |s|^{1/6}. A term c_±t^κ|s|^{-1} contributes -(3/2)(c_++c_-)t^κlog|t|. All other outer terms and the inner region give powers of |t|^{1/4}. This is (5.7), read directly from N^∗N for s>0 and s<0.

## 5. Test of the main statement by direct integration, for two fold coins

- **Coin I (my own):** a=3/5, b=4/5, p=q=x=-1, y=1, K_{31}=1/2+i, K_{32}=-1/4-i, K_{33}=1/3. Then ker H=R(4,-3)/5 and q_3=0.2304. Curve C(τ)=e^{iτΓ}C_0 with Γ=diag(1,1,-1,-1), dt/dτ=0.18791….
- **Coin II:** the coin of 8.2. Curve C(τ)=(rotation by the angle τ in the components N,S)·C_0, dt/dτ=-0.46224….

M(s;C) was computed from its definition (residue in k_1, graded Gauss quadrature in k_2, 90 to 130 digits) without any expansion of the text. S(t)=∫N^∗N ds over |s|≤0.05 was computed for 36 values |t|^{1/4}∈[0.001,0.03] and both signs of t. It was fitted with powers of |t|^{1/4} and with t^qlog|t|. The other critical energies of both coins (8 for coin I, 14 for coin II, found numerically) are nondegenerate, different from each other and outside the window. So S=πR+(analytic in t), and (5.6) and (5.7) predict the coefficient -(3/2)B_3 for t^3log|t|.

| coefficient in S(t) | coin I, t<0 | coin I, t>0 | coin II, t<0 | coin II, t>0 |
|---|---|---|---|---|
| t·log: norm (should be 0) | 1.7e-41 | 1.7e-41 | 2.1e-42 | 2.1e-42 |
| t^2·log: norm (should be 0) | 4.0e-29 | 4.0e-29 | 5.7e-30 | 5.8e-30 |
| t^3·log: relative deviation from -(3/2)B_3 (matrix norm) | 1.5e-21 | 1.5e-21 | 1.6e-22 | 1.6e-22 |

- The first two rows are from the fit with the logarithmic terms q=1,…,7, the third from the fit with q=3,…,7. Both have 36 unknowns. A fit with only 31 unknowns still gives deviations of at most 1.2e-19 (coin I) and 5.5e-20 (coin II) in the third row.
- The coefficients of t^4log|t| for t<0 and t>0 agree up to 2.1e-18 (coin I) and 9.7e-19 (coin II), relative. This fits the claim that B(t) is one analytic function.
- For coin II, B_3 is the matrix of 8.2 from my ball computation. So this tests 8.2 and Proposition 5.3 together. The eigenvalues read from the fit are -141.6337993396, -0.05615276925, 0 (up to 1e-21) and 1.97583668206.
- For coin I the eigenvalues of B_3 are -243.5350949, -0.0302927, 0, 1.7204947.

## 6. Section 8.2

I wrote `my82_exact.py` and `my82_ball.py` from the text alone and read the author's programs only afterwards.

**The coin (exact, Gaussian rationals).** C computed from K equals the printed matrix in all 16 entries. CC^∗=1, Cu=u, 1 is a simple eigenvalue, and u has full support. H=½[[1,-1],[-1,1]] has rank 1. q_3=3/8, both from (2.4) and from the exact Taylor expansion of E. So C is a fold with positive second derivative transversal to ker H. By Lemma 4.1 no other critical point has its energy. Its signs are (σ',s,sign y,s_3)=(-,+,+,-).

**(8.1)** is an exact identity (25 grid points, degree ≤2 in each variable). (4.2) equals the exact inverse at three rational points.

**(α) and (8.3).** Re-derived. w=(X+i)/(X-i), so w=0 is X=-i, and |w|<1 is Im X<0. The residues give 𝒢(-i,v) and `T/((1+X^2)∂_XP)`. The sign rule follows from `E=-P/∂_sP`, `∂_1E=½(1+X^2)∂_XP/∂_sP` and the fact that `∂_sP` has the sign of adj 𝒦. Here det K'=-1, so adj 𝒦≤0, and X_in belongs to τ<0 for v<-2/3, as the text says. Test: at v=-2, -0.8, -0.3, 1 the difference Ψ_s-Ψ_0 for s=iσ is O(σ).

**(β), the finite part.** At s=0, 𝒟 has a zero of order exactly 3 in κ_2, because the direction of κ_1 is not tangent to the cusp. The inner region gives only odd powers of ς, so the coefficient of s^0 is the Hadamard finite part, without a logarithm. Correct with F7.

**(γ), the residues.** The orientation, dv=-(2/3)τdτ, `∂_XP=τ` and the signs ±2πi are right. The finite parts in κ_2 and in τ agree, because |τ| is |κ_2|^{-1/2} times a power series in κ_2 and so has no constant term. Exact checks:
- The coefficient of 1/τ of f at infinity is 0.
- The poles of the first sum are v=i and v=i/2; P(-i,v) vanishes at i/2 and at -2-5i/2.
- The only pole of f in the third quadrant is p=-(-2+3i)^{1/2}≈-0.8960-1.6741i, which comes from v=-i. The poles with X=±i are 5/2∓3i/2 and 1/2±3i/2. No pole lies on a path.

So K is an algebraic matrix, with X_p=-i-½+p:

`K = 𝒢(-i,i) - (4/3)T(-i,i/2)/∂_vP(-i,i/2) + T(X_p,-i)/(p(1+X_p^2))`.

**Test of K by direct numerical integration.** M(s;C) was computed at 38 points s=ς^6, and a Puiseux series was fitted. The constant term differs from K by 1.6e-31. The coefficients of ς^{-1}, ς, ς^3, ς^5 agree with the data at the cusp up to 2e-33, 5e-30, 1.5e-27, 1.7e-24 (the last two compressed to F).

**Data at the cusp.** E_02=1, E_30=3/8, E_21=1/8, E_12=-3/8, E_40=9/64 are exact. The formulas for φ_2, c_4, g_1, g_2, j_1, j_0, u_0, u_1, u_2, w_1 are correct; the Jacobian |∂κ/∂(ξ,η)|=2 is contained in j_0. Multiples of u_0 in u_2 and w_1 do not matter, as the text says.

**B_3 (ball arithmetic, 400 bits).** I computed N=ς·adj(ς𝔐)/det(ς𝔐), which is not the author's algorithm.

| x | det(B_3-x), my program | text |
|---|---|---|
| -1000 | 8.60013897212e11 | 8.6001…·10^{11} |
| -1 | -395.003104136 | -395.003… |
| -1/100 | 0.129800849350 | 0.129800… |
| 1 | -147.003045471 | -147.003… |
| 3 | 1358.11118501 | 1358.11… |

All five signs are certified by the balls. A real polynomial of degree 4 with four sign changes has four different real zeros: -141.63380, -0.05615277, 0, 1.97583668. disc B_3≈4.2148e11.

**Is every truncation controlled?** Yes. The coefficients N_{w,k} with w≤5, k≤3 are finite algebraic expressions in the data. Power series are cut only by weight, which is exact, so no tail estimate is needed. This holds for my program and for the author's, which uses 200 bits, runs in under a second and gives the same digits. The author's program imports helper functions from `cert_c.py`, which I did not audit; my computation does not depend on them.

## 7. Proposition 5.4 from one certificate, for all 16 components

1. *Action.* On (σ',s,sign y,s_3), E↔W changes s, y, s_3. N↔S changes s, y. The axis swap changes y, and also s_3 if s=+. C→C̄ changes σ'. So (E↔W)(N↔S) changes s_3 alone, and the action is transitive on the 16 patterns. The 16 images of the certificate coin give all 16 patterns (checked).
2. *Covariance.* R(gCg^{-1})=gR(C)g^{-1} and R(C̄)=conj R(C), and t does not change. For C→C̄ this holds because -h(-ξ)=-ω+x̃^3-3tx̃ with x̃(ξ)=-x(-ξ). So B_3 goes to gB_3g^{-1} or to its conjugate, and disc B_3 is the same number at all 16 images. Test: for the 8 images with σ'=-1, B_3 was computed separately, with K from direct integration. The eigenvalues are the same and the covariance holds up to 3e-39. For σ'=+1 there is nothing to test, since B_3 is defined there by conjugation (F4).
3. *Analyticity.* disc B_3 is real-analytic on each component of 𝓕, also at coins of Σ, because the fold is always alone at its energy (Lemma 4.1) and B_3 is well defined (F4). It is ≠0 at one point of each component, so it does not vanish identically on any non-empty open subset.
4. *Conclusion.* Let W_i be bad and let C_0∈∂W_i∩(W^c\Σ) be a fold coin. Near C_0, W^c is a hypersurface of fold coins of one component, outside Σ, and W_i contains at least one of its sides. So an open piece of it lies in ∂W_i. By the first part of the proposition disc B_3=0 on this piece, which contradicts 3.

The certificate coin does not have to lie outside Σ. Numerically it does: its 14 other critical energies mod π are nondegenerate, different from each other, and at least 0.25 away from the energy of the fold.

## 8. Use of Parts 4 and 5 in Parts 6 to 9

| place | what is used | result |
|---|---|---|
| 6.1, α_1=α_2=0 in Case II | (4.5), and E(0,κ_2)=0 on the whole line κ_1=0 | correct: `∂_2^2E=0` gives `(H_j^{-1})_{11}=0`, and `∂_2u_j∈U` |
| 7.11 | (4.6), Lemma 4.2, the eight classes | correct: C→C̄ exchanges the order of the energies, and the conditions are required for both orders at one coin of each class |
| 8.2 | (4.1), (4.2), (5.1a), (5.7), (5.8), φ_{20}=θφ_{00} | correct |
| 8.3 | Lemma 4.2, and (α), (β) of 8.2 | the product formula for P is right; the rest was not audited |
| 8.4, Case II | 4.3: (1-C)u(v) is a multiple of (0,0,1,-1) | correct |
| 8.5 | classes of Lemma 4.2 | all eight coins lie in the classes named there (exact check) |
| Part 9 | Proposition 5.4 | used exactly as proved |

## 9. Files

All in `checks/independent-proof-square-audit-b/`; the file `README.md` there gives the commands. My earlier report on Parts 4 and 5 is not published. The reason given there under F4(b) for folds, and one phrase on P_F𝒜_{10} in item 5.3, were wrong and are corrected here.
- Part 4: `check41.py`, `check_lemma41.py`, `check_lemma42.py`, `check_lemma42_sym.py`.
- Part 5: `foldcoin.py`, `localdata.py`, `walkM.c`, `drv.py`, `walls.py`, `integ.py`, `runall.py`, `fit.py`, `results.jsonl`, `fit.txt`, `test52_t0.py`, `test52_theta.py`, `test53.py`, `b3.py`, `b3_extra.py`, `b3_coord.py`, `rank_check.py`, `wronsk.py`, `crit_coin1.py`.
- 8.2 and Proposition 5.4: `my82_exact.py`, `my82_ball.py`, `test82_K.py`, `test83.py`, `crit82.py` with their outputs (`.txt`), and the folder `coin82/` (direct test for the coin of 8.2, and the 16 images).
- Uses in Part 8: `check85_classes.py`, `disc83.py`.

## Addendum: version 2

**Object.** Version 2, the final version of the author, 111049 bytes, sha256 `74bdc5e18eeaeb7287300a165a017d93a8dfe1bf637da91ba3bd836ff7fee6a5` (checked). Line numbers below are those of version 2; the published version has the same lines up to Section 8.5. My own word diff against version 1 finds the same 22 places as the list that I was given, so that list is complete. In Parts 3, 4, 5 and Sections 8.1 to 8.3 nine lines differ: 149 (Section 3.1), 198 and 203 (proof of Lemma 4.2), 206 (4.4), 217 (5.2), 232 and 236 (5.3), 413 and 414 (steps (β) and (γ) of the proof of (8.2)). Section 8.3 itself has no changed line. The certificate programs for 8.2 (`cert_a.py`, `cert_fold.py`, `cert_c.py`) are unchanged.

**Verdict for version 2.** I found no gap and no invalid statement. All nine changes are correct. Lemma 4.2, (5.4), (5.5) and Section 8.2 are now VALID. Parts 4 and 5 as a whole stay VALID WITH MINOR FIXES, because three small additions are still missing (the rest of F3, F4(b), F5). They concern reasons and wording only; the statements themselves are true.

| item | version 1 | version 2 |
|---|---|---|
| Lemma 4.2 | VALID WITH MINOR FIXES | VALID |
| 4.4 and (4.6) | VALID WITH MINOR FIXES | VALID WITH MINOR FIXES (F4(b)) |
| **Part 4 as a whole** | VALID WITH MINOR FIXES | **VALID WITH MINOR FIXES** |
| (5.1) | VALID WITH MINOR FIXES | VALID WITH MINOR FIXES (rest of F3) |
| 5.3: (5.4), (5.5) | VALID WITH MINOR FIXES | VALID |
| Data of B_3: (5.8), analyticity of B_3 on 𝓕 | VALID WITH MINOR FIXES | VALID WITH MINOR FIXES (F4(b)) |
| Section 8.2 | VALID WITH MINOR FIXES | VALID |
| **Part 5 as a whole, with 8.2** | VALID WITH MINOR FIXES | **VALID WITH MINOR FIXES** |

All other items of Section 1 stay VALID, in particular Proposition 5.4 for all 16 components. Of Part 3 I checked only the changed remark in 3.1. The changed lines of Parts 6 to 9 do not use Parts 4 and 5 in a new way (9.4 names their formulas only as tests), so the table in Section 8 still holds. Apart from that I did not audit these lines.

### My findings in version 2

| finding | repaired? | details |
|---|---|---|
| F1, simple eigenvalue at the centre | completely | Line 203 gives the rank argument. The case pq=0 needs nothing more: the third point lies on κ_1=0 or κ_2=0, where the text proves simplicity before (4.5), and x≠0 follows from det Q≠0. |
| F2, block form for τ≠0 | completely | Lines 232 and 236 use the decomposition belonging to u_0(τ). |
| F3, hypotheses of Lemma 1.3 | partly | The orientation of y is fixed (line 217). Still missing in line 221: the discs ℬ' and the check of (1.1) and (1.2). |
| F4, strata | partly | (a), the immersion, is repaired (line 206). (b) is open: lines 206 and 247 do not say why the data are well defined on a whole stratum. |
| F5, lower bound for S in Lemma 5.2 | not at all | Line 227 is unchanged. Wording only. |
| F6 | nothing to repair | It was a remark. |
| F7, convergence in (β) | completely | Line 413, by the same argument as in my corrected text. |
| F8 | nothing to repair | These were remarks; the text is unchanged there. |

### The changed passages

- **3.1, 𝒫 as a semialgebraic set (149).** Correct. The map p↦(T,𝔈,Φ(p)) is injective, because C''=TΦ(p) on F and K''=i(1+C'')(1-C'')^{-1}. Its image consists of all (T,𝔈,C) with 𝔈∈𝒢 and ker(1-TC)=𝔈. This is a semialgebraic subset of the compact set 𝕋×Gr(2,4)×U(4), where Gr(2,4) is the set of all 2-planes. The inverse map is analytic, so submanifolds, dimensions and relative frontiers are the same in 𝒫 and in the image.
- **Lemma 4.2, simple eigenvalues (198).** Correct. Suppose 1 is a double eigenvalue of T_1C. As C∉Σ, both balanced rays of the kernel have full support, and both are regular by Lemma 2.1(ii). They form a Dirac event, which is different from {x_1,x_2} because T_1≠T_2. So C would have two events. Multiplicity ≥3 is excluded by (z2). The points of energy 0 mod π are T=±D(k), and -D(k)=D(k+(π,π)), so they are the D(κ).
- **Lemma 4.2, (C0) (203).** Correct. The upper left block of 𝒦(r) is K' for every r, and dim ker(1-D(κ)C)=dim ker 𝒦(r). The added converse follows from the text before it.
- **4.4 (206).** Correct. Each parameter set of Lemma 4.2 is a smooth hypersurface in the space of all (T,Δ,a:b,K), and x_1 is regular there. For folds the map from {g=0} to the fold point is an analytic left inverse.
- **5.2 (217).** Correct. The square root in (5.1a) is now well defined. See the first remark at the end.
- **5.3 (232, 236).** Correct. Let P_F be the projection onto ker u_0^#(τ) along u_0(τ). Then P_F𝒜_{00}(τ)=0=𝒜_{00}(τ)P_F, also for complex τ, so the singular term stands only in the first diagonal entry. The bound ¼ is enough, because only a bounded inverse is used.
- **(β) (413).** Correct. v=-2/3 is the only other point where the two zeros meet. The discriminant has a simple zero there, because `∂_1E=0` and, by Lemma 4.1, `∂_2E≠0`. The first and last coefficients of the polynomial in w do not vanish for real κ_2. (Exact check with z=e^{iκ_2}: at s=0 the discriminant is const·(z-1)^3((3-2i)z+3+2i), and the two coefficients have no zero with |z|=1.) So |Ψ_s|≤C|κ_2-κ_∗(s)|^{-1/2} uniformly in s, and ∫Ψ_s→∫Ψ_0 over |κ_2|≥ε. Test for s=iσ, σ=10^{-1},…,10^{-5}: near this point |Ψ_s||κ_2-κ_∗(s)|^{1/2} has a supremum between 0.96 and 1.01, and the integral of |Ψ_s-Ψ_0| falls from 0.90 to 0.014, like σ^{1/2}.
- **(γ) (414).** Correct. κ_2=-6τ^{-2}+12τ^{-4}-…, so κ_2^{-3/2}dκ_2 is dτ times an even power series in τ^{-1}. A part that is analytic in κ_2 gives O(τ^{-3})dτ, and 𝒢(-i,v) is such a part, because it is rational and bounded for v→∞. Exact check: the coefficient of τ^{-1} in f is 0 in all 16 entries.

### Still open, with the text to insert

1. **F3, line 221, after "E≠0 for |y| near r'":** "Take ℬ'={|x|≤r/2, |y|≤r''} with r^3/8<r''^2<r'^2. On ℬ\ℬ' either |x|≥r/2 and χ=1, or E≥r''^2-r^3/8>0 at C_0; so (1.1) holds there. For real C near C_0, Im E(Φ_η)=-ηχ(3x^2-3t-η^2χ^2)≤0, since χ>0 only for |x|≥r/4 and |t|+η^2 is small. This is (1.2), and it gives Im S≥Im s>0 on the shifted path."
2. **F4(b), end of line 247:** "For C∈𝓕 take e∈ker H(C) with q_3>0 and n⟂e as in Lemma 2.3(iii). Then the coordinates (x,y) of 5.1 are unique, and 𝒜 does not depend on the choice of u. So K and the 𝒜_{ml}, and with them B_3, are well-defined real-analytic functions on 𝓕. On a component of 𝓕 where the second derivative transversal to ker H is negative, B_3(C) is defined as the complex conjugate of B_3(C̄)."
   This is needed because 5.1 keeps the vector e of C_0 for all nearby coins, and this gives other coordinates at a nearby fold coin C.
   **Line 206:** "For pairs, G and a_j are determined by M at the neighbouring coins with ω_1≠ω_2, and then on 𝒯 by continuity."
3. **F5, line 227, in place of "On the paths":** "Start with arg ς=π/12, where the path [-r,r] satisfies the following bounds, and rotate from there. Take L>max|X_j(θ)| and 2L|ς|^2<r. On these paths".

### Two new remarks, no result changes

- **Sign of w_1 in 8.2 (lines 415 and 416).** For κ=ξ(1,1)+η(1,-1) the Jacobian ∂κ/∂(ξ,η) is -2. So with the new sign rule for y in 5.2 the printed w_1 has the wrong sign. B_3 contains w_1 only in w_1w_1^∗, so nothing changes. It is enough to add "the sign of w_1 does not matter".
- **Introduction, line 18: "At C_0 R is not analytic."** For folds the text proves this only where B_3≠0. The sentence is not used in the proof. "In general, R is not analytic at C_0" would be safe.

### Second program of the author, and files

The new program `recheck_fold.py` computes K by quadrature of (8.3) instead of the residue formula (8.2). I ran it: its eigenvalues and determinants of B_3 agree with my ball computation in all printed digits. New files of mine: `check_v2.py`, `check_v2_coeff.py` and their outputs (`.txt`). The output of the author's program is in `recheck_fold_v2.txt`.
