*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of Part 10A of the note (now `NOTE-PART-10A.md`), the whole text. Findings 1 to 7 are carried out in the published version, 1 together with finding F1 and 3 together with finding F2 of the first report. Of the optional finding 8 all points are carried out except the remark on the constant $`c`$ in 53.1. sha256 of the original report: f2197d81a3dafa7dbcc85d80fb81528e02819fd2b545089c9251733e22628d21.*

# Audit 2 of Part 10A, version 1 (Sections 52 to 54)

31 December 2026. Auditor 2: the whole text line by line, and numerical tests with own programs.

Object: `NOTE-PART-10A.md`, 26837 bytes, sha256 `9ba6d44cc893ed2af1cda709e02e1109371175bee97f023c1afc1514df8aaf84` (copied first, hash checked). Background: Part 8, version 2, Sections 44.2 and 44.3.

I have not looked at any other report on the text. The programs of the author were not used.

---

## 1. Result

| Statement | Verdict | Findings |
|---|---|---|
| 53.1: facts (a) to (d), (53.1), (53.2), (53.2') | VALID | 8 (optional) |
| Lemma 53.1 (formula (53.3), constant 48) | VALID | none |
| Lemma 53.2 (sign and size of ρ_k, (53.4)) | VALID | none |
| Proposition 53.3 (lower bound independent of N) | VALID | none |
| Lemma 54.1 (uniform gap estimates) | VALID | none |
| Theorem 18 | VALID | none |
| Corollary 18.1 (i), (ii) | VALID | 5 (clarification) |
| Sentence after Corollary 18.1 (the frequencies determine the actions and the periodic spectrum) | VALID | none |
| **Part 10A as a whole** | **VALID WITH MINOR FIXES** | 1 to 7 |

I found no mathematical error and no gap. I recomputed every formula at least three times, gave a second derivation of (53.3) which does not use the function F (Section 4), and tried to break the statements numerically (Section 5); nothing broke. All constants are chosen in the right order: C_0 depends only on M, the constant of Proposition 53.3 only on C_0, and neither depends on N, on the sizes of the gaps or on which gaps are open. No smallness or genericity is used silently.

The fixes concern credit and wording. **Finding 1 must be corrected before publication:** the statement of Theorem 18 is an explicit conjecture of Korotyaev and Kuksin from 2011, and the text does not say so.

---

## 2. Findings

### Finding 1. The conjecture of Korotyaev and Kuksin is not mentioned (credit; must be fixed)

*Place:* "What is shown" and Comment 1 of Section 52.

The text says that [KMMT] calls the problem open and that [HK] expects a positive answer. The source is older. E. Korotyaev and S. Kuksin, *KdV Hamiltonian as function of actions*, arXiv:1110.4475v1 (20 October 2011), page 5, Remark 5 after Corollary 1.2, write about V = -H*:

> "We conjecture that it is strictly convex everywhere in ℓ²₊."

The published version (J. Dyn. Control Syst. 22 (2016), no. 4, 661–682; I read the introduction in the author's copy at https://webusers.imj-prg.fr/%7Esergei.kuksin/p/15_J.DynContrSyst.pdf) has the same sentence. Shortly afterwards the authors say what would follow: the twist inequality with the upper bound −Ct‖I₍₂₎−I₍₁₎‖², where C depends on the two points. This is Corollary 18.1 (i) without the uniformity of the constant. So Theorem 18 proves this conjecture, in a stronger form (a bound for the second derivative, uniform on balls).

The text must say exactly which statement is meant. [KMMT], page 3, uses the words "a conjecture of Korotyaev and Kuksin" for something else, which is proved there: the analytic extension of H* to ℓ²₊ and the strict concavity near 0. [KM], pages 4 and 5, does the same.

Also "It was not known whether" is a statement about the whole literature, while Comment 1 says that the search was not complete.

*Corrected text for "What is shown":*

> E. Korotyaev and S. Kuksin conjectured in 2011 that $`-H^*`$ is *strictly* convex everywhere on $`\ell^2_+`$ ([KK], Remark 5 after Corollary 1.2); [HK] expects the same, and [KMMT] calls the problem open. As far as we know it has not been solved before. We prove that ...

*Corrected text for Comment 1, after the first sentence:*

> They added: "We conjecture that it is strictly convex everywhere in $`\ell^2_+`$" ([KK], Remark 5 after Corollary 1.2, about $`-H^*`$). [KMMT] proved the local part of this (page 3 and Theorem 1.1: the analytic extension, and strict concavity near $`I=0`$).

### Finding 2. Reference list: [KK] (minor)

*Place:* last item of the references: "we have not read the paper itself."

Part 8 lists the same paper as [KK] with "Read: formulas (2.14), (2.25) and Lemma 4.1 of the arXiv version". The two statements contradict each other. [KK] should become a regular reference, with the places that were read. For the comparison in Comment 1 at least Theorem 1.1, Corollary 1.2 and Remark 5 of [KK] should be read. Journal data that can be added: [KMMT] appeared in Comm. Math. Phys. 346 (2016), no. 1, 191–236; [KM] appeared under the changed title *On the wellposedness of the KdV/KdV2 equations and their frequency maps*, Ann. Inst. H. Poincaré C 35 (2018), no. 1, 101–160.

### Finding 3. Comment 2: the formula of [H] is the same formula, not only one "of the same structure" (credit; minor)

*Place:* Comment 2 of Section 52.

For S = {1,…,N}, [H] (A.28) (and (A.23) for general support) is exactly (53.3). In the notation of [H]: a = 2w' = P/√R, so a'(c_k) = P'(μ_k)/√R(μ_k); Σh_n q_n = −2ẇ; η_k = 8b_k/a'(c_k), where b_k is the coefficient of λ^(−5/2) of the normalized differential of the second kind with its double pole at μ_k. By the bilinear relation b_k = E'(μ_k) = 3Q(μ_k)/(2√R(μ_k)) (Section 4 below), so η_k = 12ρ_k, and

−D²H*(h,h) = Σ η_k (−2p(μ_k)/√R(μ_k))² = −48 Σ ρ_k p(μ_k)²/|R(μ_k)|.

Compared with [H], new in Part 10A are: the expression of the coefficient as 12 times the residue of Q/P, from which the sign is visible; the quantitative bound (53.4); and the uniformity in N.

*Corrected text:*

> [H], (A.23) and (A.28), contains the same formula; the coefficients $`\eta_k`$ there are equal to $`12\rho_k`$. In [H] their signs are obtained from the theorem of Korotyaev and Kuksin together with Krichever's nondegeneracy theorem. Here the coefficients are identified as residues of $`𝖰/𝖯`$. This gives the signs directly, and also a lower bound for each $`|\rho_k|`$ (Lemma 53.2), which under the conditions (53.5) does not depend on the number of the open gaps.

### Finding 4. "(53.4) uses only one gap ... So it does not depend on the number of the gaps" is not exact (wording; minor)

*Place:* 54.4, delicate step 2; the same thought in Comment 2.

The measure σ_k contains the factor φ_k, that is, all μ_j and the ends of all other gaps. Lemma 53.2 alone gives no bound independent of N. The independence comes from (53.6), that is from (53.5). The proof is right; only the description is too short.

*Corrected text:*

> 2. *The lower bound (53.4).* The other gaps enter in two ways: through the bracket in Step 2, which is $`\ge1`$ because all $`\rho_j\le0`$, and through the weight $`\varphi_k`$ in $`\sigma_k`$. By (53.6) $`k\varphi_k`$ lies between two positive constants which depend only on $`C_0`$. So under (53.5) the bound $`|\rho_k|\ge\gamma_k^2/C`$ does not depend on $`N`$. The sign $`\rho_j\le0`$ for all $`j`$ has to be proved first.

### Finding 5. Definition of ω* and Corollary 18.1 (ii) (clarification; minor)

*Place:* the line before Corollary 18.1, and part (ii).

ℓ²₊ has empty interior in ℓ². So a "neighbourhood of I in ℓ²" is never contained in ℓ²₊, and ω* in (ii) must be the gradient of the analytic extension of H*. This is meant, but it should be said. (The extension is unique near ℓ²₊: two extensions agree at I + x for all small finitely supported complex x, by the identity theorem in finitely many variables, and hence, by continuity, in a ball around I.)

*Corrected text:*

> Let $`\omega^*(I)=\nabla H^*(I)\in\ell^2`$, where $`H^*`$ is the analytic extension to a neighbourhood of $`\ell^2_+`$ in $`\ell^2`$; for $`I\in\ell^2_+`$ with $`\sum n^3I_n<\infty`$ the frequencies of the KdV equation are $`(2\pi n)^3+\omega^*_n(I)`$.

### Finding 6. 54.4, delicate step 4 (wording; minor)

*Place:* "in 53 and 54 all potentials are smooth" and "belong to the classical theory of Hill's equation".

The first statement is not true for the set 𝒬 in the proof of Lemma 54.1: it contains all q in H^(−1)_0 with Σ I_n² ≤ M². The second statement has no reference. It is not needed: a closed ball of L² is compact in H^(−1), so in the proof of 54.1 it can take the place of 𝒬. The limit in 54.2 uses [KMMT], Theorem 1.1, in any case.

*Corrected text:*

> 4. *The space $`\ell^2`$.* For $`I\in\ell^2_+`$ the potential is in general only a distribution. The formulas of Section 53 are used only for finite-gap potentials, which are smooth; distributions occur in the compactness argument of 54.1 and, through [KMMT], Theorem 1.1, in the limit of 54.2. For potentials in $`L^2`$ one can take a closed ball of $`L^2`$ in the place of $`𝒬`$, because it is compact in $`H^{-1}`$; then only square integrable potentials occur in 54.1.

### Finding 7. 54.4, list of claims (trivial)

Lemma 54.1 is missing in the list.

### Finding 8. Optional

* Comments 3 and 4 use Σ2πnI_n = ½‖u‖² without a reference; it is, for example, (1.8)–(1.9) of [KK].
* In 53.1 one can add that c = 0, since E = λ^(3/2)+O(λ^(−1/2)) and w = λ^(1/2)+O(λ^(−3/2)) give 3m = E'/w' = 3λ+O(λ^(−1)). It is not needed.
* The title and the header speak of "the KdV Hamiltonian ... at all actions". On ℓ²₊ only the nonlinear part H* is defined. "The nonlinear part of the KdV Hamiltonian" would be exact.
* In the quotation from [KMMT], page 6, the words "strictly" and "all" are emphasized in the original.
* It may help readers to say in one sentence that (52.1) gives strict concavity in the usual sense on the convex set ℓ²₊, and strong concavity on every ball.

---

## 3. The delicate points

**(a) Facts of 53.1.** Compared with 44.2, 44.3 and [KMMT], Sections 2 and 4. The normalizations agree: equation, bracket, period 1, periodic spectrum of period 2, w = iF, I_n = (1/π)∮λΔ'/√(Δ²−4) dλ = −(1/π)∮F dλ = (i/π)∮(w−πn)dλ. Test of sign and factor with one short gap: w−πk ≈ ((λ−τ)²−γ²/4)^(1/2)/(2πk) gives I_k ≈ γ²/(8πk), as in [KMMT], (2.13). E is odd in z = (λ−λ_0)^(1/2), so there is no constant; there is no term λ^(1/2) because the mean value is 0. The expansions converge for large |λ|, because w² and wE are analytic there, so they may be differentiated in I by Cauchy's formula on a large circle. The joint analyticity of w², wE, (w−πk)², (w−πk)(E−e_k) follows from Cauchy's formula on a fixed circuit, as the text says.

A second proof of (53.1): with ∮_∞ over a large circle, 2πi[λ^(−5/2)]ẇ = ∮_∞ E ẇ dλ = Σ_j ∮_(Γ_j) E ẇ dλ = Σ_j e_j(−iπh_j), because (E−e_j)ẇ is analytic near G_j and Eẇ is analytic near (−∞,λ_0]. Since w = λ^(1/2) − (E_0/4)λ^(−3/2) − (H_K/16)λ^(−5/2)+…, this is −Ḣ_K/16 = −½Σe_jh_j, so Ḣ_K = 8Σe_jh_j.

**(b) Lemma 53.1.** All steps are right: degree of p; behaviour of F and ẇ on (−∞,λ_0); the two factorizations near λ_0 and near G_k; at most a simple pole at μ_k with residue −3ρ_k p²/R = +3ρ_k p²/|R|; Fẇ = O(λ^(−2)); the constant 6·8 = 48. The Example is right (−ρ_k ≈ γ_k²/8, p²/|R| ≈ h_k²/γ_k², total −6h_k²). Second derivation: Section 4.

**(c) Lemma 53.2.** Right for arbitrary disjoint gaps, also for very short gaps and very close neighbours. Q−tP changes its sign in the interior of each of the N gaps for every real t, so the last zero is real; hence Im m ≠ 0 off the real line, and Im m > 0 above. In Step 2 the subtraction and the signs are right; the bracket is ≥ 1 because λ and μ_k lie in the same gap and μ_j in another one. For N = 1, (53.4) is an equality.

**(d) Proposition 53.3.** Each step was recomputed with explicit dependence on C_0; no constant depends on N.

* Step 1: the factors lie between (1+γ_j/d)^(−1/2) and (1+γ_j/d)^(1/2). The sum over j is at most 2ζ(3/2)C_0², because √j/(j+k) ≤ (j+k)^(−1/2) ≤ |j−k|^(−1/2).
* Step 2: ∫(λ−x)²dα_k ≥ πγ_k²/8 for every real x; so |ρ_k| ≥ γ_k²/(8C²).
* Step 3: each term of the sum is at least a_k²/(8C⁴k²); γ_k² cancels.
* Step 4: |J_nk| ≤ γ_n²σ_n(G_n)/dist² ≤ C/(n²−k²)², and (n²−k²)² ≥ k²(n−k)². The convolution is bounded by Young's inequality.

A degeneration would need a violation of (53.5). I tried many long gaps of size √n, tiny gaps between long ones, a large action in one mode, and closing bands. Under (53.5) nothing degenerates.

**(e) Lemma 54.1.** [KMMT], Theorem 2.2 (ii), page 9: for s ≥ −1 the restriction of Φ is a bianalytic diffeomorphism H^s_0 → ℓ^(s+1/2,2)_0, onto the whole (real) sequence space; with s = −1 this is what is used. Isolating neighbourhoods, pages 7 and 8, (i) to (iii): common for all p in a neighbourhood W_q, for all m ≠ n with m, n ≥ 0, with G_0 = (−∞,λ_0]; so the case n = 0 is included. (2.13), page 9: for every ε there are n_0 and a neighbourhood with |8nπI_n/γ_n²−1| ≤ ε for n ≥ n_0; the text uses ε = ½. The set of sequences is closed, coordinatewise bounded and has uniformly small tails in the weighted norm, so it is compact. The bound for λ_0 from below is right. The case n < n_0 is treated correctly, also if the gap n_0 is closed.

**(f) 54.2.** [KMMT], Theorem 1.1, gives an analytic extension to a complex neighbourhood V ⊂ ℓ²_C(ℕ) of ℓ²₊(ℕ), so a neighbourhood of every point of ℓ²₊, also of points with I_n = 0. Hence D²H* is continuous in the norm of forms. On finite-gap actions the extension is H_K − Σ(2πn)³I_n, so Lemma 53.1 applies at I^(N). Arbitrary h ∈ ℓ² is reached by truncation. The limit is right.

**(g) Corollary 18.1 and the sentence after it.** Right. [KMMT], Corollary 5.7, page 37, is stated for all q in FL^(s,p)_0 with −1/2 ≤ s ≤ 0, 2 ≤ p < ∞; s = −1/2, p = 4 is the case I ∈ ℓ²₊.

**(h) Comments 1 to 4.** See Section 6 for the quotations. Comment 3: maximizing −½y²+Cx^(5/2)y^(1/2) over y gives C'x^(10/3); right. The numbers in 5.2 agree with it. Comment 4: |I| ≤ ΣnI_n = ‖u‖²/(4π); right.

**(i) Numerical test.** Section 5.

---

## 4. A second derivation of (53.3)

This derivation uses neither (53.1) nor the function F, only the expansion of w at infinity. It is the classical variation formula with the zeros of dw; [H], Appendix A, uses the same method for the matrix entries. I did it for one direction h and computed the constant with the bilinear relation.

Let I be replaced by I + sh, let dots be derivatives with respect to s at fixed λ. Then ∮_(Γ_k) ẇ dλ = −iπh_k and ∮_(Γ_k) ẅ dλ = 0. Let Θ = ẅ dλ − d(ẇ²/w'), a differential on the curve y² = R(λ), odd under the change of the sheets.

1. *Branch points.* Let e(s) be λ_0 or an end of a gap, w_e = 0 or πk. Then w − w_e = (λ−e)^(1/2)g with g analytic in (λ,s) and g(e) ≠ 0. Both ẅ and ∂_λ(ẇ²/w') have the leading term −¼ė²g(e)(λ−e)^(−3/2). So Θ = O((λ−e)^(−1/2))dλ, which is holomorphic on the curve.
2. *The points over μ_k.* ẇ²/w' = 2p²/(P√R) has a simple pole with the residue r_k = 2p(μ_k)²/(P'(μ_k)√R(μ_k)). So Θ has the principal part r_k(λ−μ_k)^(−2)dλ.
3. *Infinity.* ẅ = O(λ^(−3/2)) and ∂_λ(ẇ²/w') = O(λ^(−7/2)). So Θ is holomorphic there.
4. *Periods.* All integrals of Θ over the Γ_k are 0.

Hence Θ = Σ_k r_kD_k, where D_k is the odd differential of the second kind with principal part (λ−μ_k)^(−2)dλ on the chosen side, without residue, and with all Γ_j-integrals 0 (it is unique). Let D_k = (d_3λ^(−3/2) + d_5λ^(−5/2)+…)dλ. E·D_k is analytic near (−∞,λ_0], and E·D_k = (d_3 + d_5λ^(−1) + O(λ^(−2)))dλ at infinity, because E = λ^(3/2)+O(λ^(−1/2)). Therefore

2πi d_5 = Σ_j ∮_(Γ_j) E D_k = Σ_j ∮_(Γ_j) (E−e_j) D_k = 2πi E'(μ_k),

since (E−e_j)D_k is single-valued near G_j, and its only pole is that at μ_k for j = k. So d_5 = E'(μ_k) = 3Q(μ_k)/(2√R(μ_k)), with √R on the same side as in r_k, and

[λ^(−5/2)]ẅ = Σ_k r_kE'(μ_k) = 3Σ_k ρ_k p(μ_k)²/R(μ_k) = −3Σ_k ρ_k p(μ_k)²/|R(μ_k)|.

With H_K = −16[λ^(−5/2)]w we get d²H_K/ds² = 48Σ_k ρ_k p(μ_k)²/|R(μ_k)|. This is (53.3) with the same constant and the same sign.

---

## 5. Numerical tests (own programs; evidence, not proof)

**5.1 (53.3) against second difference quotients of H_K.** `fg_mp.py`, `fg_mp3.py`, `fg_mp4.py`, 50 to 62 digits. Unknowns are the 2N+1 band edges; equations: integral of w' over each band = π, the N actions, mean value 0. H_K is read off from the expansion of w at infinity; nothing of Section 53 is used on this side.

| I | second difference of H_K along h | (53.3) |
|---|---|---|
| (0.3, 0.1, 0.25) | −9.238050664041496052 | −9.238050664041496056 |
| (2, 0.5) | −4.992422041299143075 | −4.992422041299143078 |
| (0.001, 1, 0.02, 0.3) | −8.826419480014100155 | −8.826419480014100112 |
| (0.5, 1e−9, 0.2, 1e−6, 0.25) | −7.6643623340272849904 | −7.6643623340272849671 |
| (20, 5, 1, 3, 0.2), three directions | difference at most 3.2e−17 | |
| (100, 30, 10), three directions | difference at most 1.3e−17 | |
| (0.1, 40, 0.01, 25), three directions | difference at most 1.1e−16 | |

The trace identity ½∫u² = Σ2πnI_n holds in all these cases to 1e−26 or better. (53.4) holds for every gap. The fourth case, with two tiny gaps, first showed a difference of 0.15; this was the quadrature error divided by the square of a step of 1e−12, and it disappeared with 62 digits and a finer quadrature.

**5.2 One gap, from the potential itself.** `one_gap.py`: cnoidal wave, I_1 = ∫u²/(4π) and H_K = ∫(½u_x²+u³) from the potential, the right side of (53.3) with complete elliptic integrals. Agreement to 28–32 digits for I_1 from 2.4e−5 to 5913. Values of D²H*(e_1,e_1): −5.99999912 (I_1 = 2.4e−5), −5.937 (1.77), −5.376 (22.4), −3.764 (205), −1.504 (5913). The product (53.3)·I_1^(1/3) is −22.2, −24.9, −26.2, −27.2 for I_1 = 205, 831, 2136, 5913; the solitary wave gives the limit −(64/9)(3π/4)^(5/3) = −29.67. So the best c(M) seems to be at most of the order M^(−1/3), in agreement with Comment 3.

**5.3 End-to-end test with infinitely many open gaps.** `direct_ode.py`: u is a trigonometric polynomial; the actions come from the monodromy matrix of −y''+uy = λy, without any finite-gap formula. For a finite-gap point I' the defect D = V(I(u)) − V(I') − ⟨∇V(I'), I(u)−I'⟩, V = −H*, was computed. By Taylor's formula 2D is the integral 2∫(1−s)(−D²H*)(I'+sh)(h,h)ds over 0 ≤ s ≤ 1, h = I(u)−I'; this integral was computed with (53.3). Twelve cases with |I(u)| between 3.9 and 292, for example:

| u | I' | 2D/\|h\|² from the ODE | from (53.3) |
|---|---|---|---|
| 10cos 2πx | (0.3) | 5.94830966 | 5.94830966 |
| 30cos 2πx − 20cos 4πx | (2) | 5.55657711 | 5.55657711 |
| 40cos 2πx + 30cos 4πx + 20cos 6πx | (0.5, 1, 0.2) | 6.60128884 | 6.60128884 |
| −60cos 2πx + 25cos 4πx | (0.01, 3) | 6.59960434 | 6.59960434 |
| 100cos 2πx + 40cos 6πx | (10, 0.1) | 4.99564566 | 4.99564566 |

In eleven cases the two numbers agree to 2e−8 or better at once. In the last case of the table (|I(u)| = 292, first band 0.064, first gap 92) my finite-gap solver with 64 nodes per gap first gave 4.9926, against 4.995617 from the ODE. I traced this to the quadrature on both sides: with 256 nodes per gap (`direct_ode3.py`, `direct_ode4.py`) the value of (53.3) is 4.99564566, and with 160 or more nodes for the actions (`direct_ode2.py`) the value from the ODE is 4.99564566, too. The other results below with |I| = 100 were recomputed with 192 and 256 nodes and did not change (`recheck100.py`).

This test covers the normalization of the actions, the frequencies of open and closed gaps, the Hessian, and the statement of Theorem 18 itself (strict convexity of V with a quantitative bound) for potentials with all gaps open.

**5.4 Uniformity in N.** `many_gaps.py`, N = 5, 10, 20, 30 (smallest and largest eigenvalue of −D²H* on ℝ^N):

| I | N = 5 | N = 10 | N = 20 | N = 30 |
|---|---|---|---|---|
| I_n = 0.05 | 5.998, 6.006 | 5.998, 6.006 | 5.998, 6.006 | 5.998, 6.006 |
| I_n = 1 (γ_n ≈ 5√n) | 5.964, 6.122 | 5.967, 6.126 | 5.968, 6.127 | 5.968, 6.127 |
| about half of the gaps with I_n = 1e−10 | 5.979, 6.055 | 5.995, 6.017 | 5.973, 6.027 | 5.989, 6.029 |
| I_n = n^(−0.55) | 5.957, 6.089 | 5.958, 6.090 | 5.958, 6.090 | 5.958, 6.090 |

In all these cases kφ_k lies in [0.283, 0.366], the smallest quotient −ρ_kσ_k(G_k)/∫(λ−μ_k)²dσ_k lies between 1.00002 and 1.0022, and |J_nk|k(n−k)² ≤ 7.2e−3. With N = 20 and |I| = 100 (`big_actions.py`; seven choices, for example I = 100e_1, 100e_20, all I_n equal) the smallest eigenvalue lies between 3.67 and 5.85. For |I| = 1000 with N = 20 my double-precision program does not converge; this is a limit of the program, and the one-gap test covers larger actions.

**5.5 Search for a violation.** `adversary.py`: 4000 random finite-gap spectra (N ≤ 8, not only periodic ones; bands down to 1e−3, gaps down to 1e−6), 18094 gaps: ρ_k < 0 always, (53.4) always. Smallest eigenvalue of −D²H* found in a random search over I with |I| = M (evidence only, not a proved minimum):

| M | N = 1 | N = 2 | N = 4 | N = 8 |
|---|---|---|---|---|
| 0.1 | 5.9964 | 5.9941 | 5.9940 | 5.9940 |
| 1 | 5.9642 | 5.9418 | 5.9407 | 5.9406 |
| 10 | 5.6812 | 5.4963 | 5.4855 | 5.4850 |
| 100 | 4.3670 | 3.6999 | 3.6768 | 3.6720 |

`close_gaps.py` (40 digits): bands of length 1e−2, 1e−5, 1e−10 between two long gaps, gaps of length 1e−10 and 1e−7, a gap of length 1e−9 at the distance 1e−6 from a long one: ρ_k < 0 always, the quotient in (53.4) is between 1 and 6.2, and the identity of Step 2 of Lemma 53.2 holds to 5e−32 or better.

No violation was found.

---

## 6. Quotations and descriptions of the literature

Read at the places named, in the versions named by the text.

* [KMMT], arXiv:1502.05857v1: Theorem 1.1; page 6, "The problem whether H* is strictly concave on all of ℓ²₊(ℕ) is still open": word for word right (emphasis on "strictly" and "all"). Section 2, Section 4, Corollary 5.7: used correctly.
* [HK], arXiv:1309.1597v2, page 15, Theorem 3.13 (iii) and "Most likely, it is strictly convex everywhere on l²₊.": word for word right.
* [KM], arXiv:1605.06690v1, page 5, Theorem 1.3: described correctly. The authors add there that "the question arose whether H*₁ is strictly concave on all of ℓ²₊".
* [H], arXiv:2610.34601v3 (17 December 2026): Theorem A.1 (page 69), (A.23) (page 74), (A.28) (page 76), (A.29), (A.30) (page 77): described correctly, apart from finding 3. On page 6 the author explains why positivity of the finite blocks alone does not give injectivity on ℓ²; this is the point which Part 10A overcomes by the uniform constant.
* [KK], arXiv:1110.4475v1: finding 1.

The complete search of the literature was made by the first auditor. In a few web searches I found no proof of the conjecture and no later paper which claims one.

---

## 7. What was not checked

* The literature as a whole (see above). The paper of Kappeler, Möhr and Topalov (Selecta Math. 11 (2005)) was not read; its statements were taken from [KMMT].
* Part 10B and the use of Comment 4 there.
* The statements of the author about his own numerical tests and about what he has read.
* The proofs in [KMMT] of Theorem 1.1 and of the results quoted in its Section 2; Theorem 18 depends on them.

In the folder `checks/part-10A-2`: the programs `fg_np.py`, `fg_mp.py`, `fg_mp2.py`, `fg_mp3.py`, `fg_mp4.py`, `one_gap.py`, `many_gaps.py`, `big_actions.py`, `adversary.py`, `close_gaps.py`, `direct_ode.py`, `direct_ode2.py`, `direct_ode3.py`, `direct_ode4.py`, `recheck100.py`, `min100.py` (a second search for the minimum with |I| = 100: 3.6997 for N = 2, 3.6774 for N = 4, in agreement with the table in 5.5), and their outputs (`.txt`).
