*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text; it had audited Sections 3 to 5 and 9 of `NOTE-ALL-NORM-ONE-PROJECTIONS.md` before (`AUDIT-THIRD-NOTE-2.md`). No human has checked it. The object is the audited version of `NOTE-ROTATION-INVARIANT-SUBSPACES-2.md`, Sections 1, 2, 5, 6 and 8 (Theorems C and D). Its findings F1 to F7 are carried out in the published version, some of them in other words; the optional sentence in F8 is not added. The second proofs in Sections 4 and 5 are not printed there; the note refers to them, and one of the agents who wrote the note has read them since then and found no error. The programs are in `checks/rotation-invariant-2-2/`. sha256 of the original report: e75203032cd3c759a59eefd980761600fbad47a26590e804cc6963b7caa45ebf.*

# Hostile audit, part 2: Sections 5, 6 and 8 of `NOTE-ROTATION-INVARIANT-SUBSPACES-2.md`, with Lemma 1 and Proposition 2

The auditor is an AI agent. It took no part in writing the note; it had audited an earlier note of this series.

**Object** (the audited versions):

| File | Bytes | sha256 |
|---|---|---|
| `NOTE-ROTATION-INVARIANT-SUBSPACES-2.md` | 58151 | 1041d2f6c37e1eff3f7d013c911f8ee7654ef15169518beb9a01b23fcb64340e |
| the text for the sheet of the problem | 2660 | b557779ff91647b08ca019b1f59c5fc4f6f0e89b8e7d716f184d16de42de619c |
| a list of the places of the earlier notes that are used (only for the auditors, not published) | 4200 | 1fa1597091a901d76dbfdaba8457bb1e4c3cdb320925d93b33da517cf80353c8 |

**Method.** I read the whole text once. I went through my part line by line three times and derived every step again. For the most critical part (Lemma 8 and Steps 3, 5, 6 of the proof of Theorem C) I give a second proof, which uses no theorem of probability theory (Section 4 below). I tried to break the statements with simple matrices and with small computations. I opened no report of another reader. "l. n" means line n of the audited version of the note.

## 1. Result

| Item | Verdict |
|---|---|
| Lemma 1 | VALID |
| Proposition 2 | VALID |
| Lemma 7 | VALID |
| Lemma 8 | VALID |
| Theorem C (Steps 0 to 7) | VALID |
| Corollary 6 | VALID |
| Lemma 10 | VALID |
| Lemma 11 | VALID |
| Theorem D | VALID |
| Corollary 9, with the examples after it | VALID |
| Section 8 | VALID |
| **My part as a whole** | **VALID WITH MINOR FIXES** |

I found no gap. No statement, no constant and no proof has to be changed. The fixes are two missing credits (F1, F2), one inexact sentence in the paragraph "Idea" (F4) and optional small points.

The rest of the text (introduction, Sections 3, 4, 7, 9) I read once and did not audit line by line; I saw no error. The text for the sheet and the list of the places used agree with the note.

## 2. Findings

**F1 (minor; credits).** *Place:* Section 9; introduction, "What is new, what is known" (l. 15); Section 6, Examples (l. 373). *What is missing:* the known theorem which is closest to the subject. For the weighted spaces of holomorphic functions with radial weights the dichotomy "≅ l^∞ or ≅ H^∞" is a theorem of W. Lusky (Studia Math. 175 (2006), 19–45, Theorem 1.1, p. 21). [R] names it in its introduction, and [R, Section 5] says that X^ψ is isomorphic to such a space for ψ(n) = |n|^α and for ψ(n) = log(1+n²). The present note does not mention it. Also the construction of X^ψ and of the projection (D_iE_j), which is used in the Examples, is due to A. Acuaviva; the note cites only [R]. The sentence "We have not found Theorems A to E and their corollaries in the literature" stays true and fair. *Text for Section 9:*

> *Known cases and examples.* For the weighted spaces of holomorphic functions with radial weights the dichotomy "≅ l^∞ or ≅ H^∞" is a theorem of W. Lusky (Studia Math. 175 (2006), 19–45, Theorem 1.1, p. 21). For ψ(n) = |n|^α, 0 < α ≤ 2, and for ψ(n) = log(1+n²) the spaces X^ψ are isomorphic to such spaces, so their type follows also from his theorem (see [R, Section 5]). The spaces X^ψ, the isometry J and the projection (D_iE_j) carry a construction of A. Acuaviva (arXiv:2609.17283v1) over to H^∞; see the introduction of [R].

*and in the introduction after "we made no systematic search":* "(For another kind of rotation-invariant spaces, the weighted spaces of holomorphic functions with radial weights, the dichotomy is due to Lusky; see Section 9.)"

**F2 (minor; credits).** *Place:* Section 5, Step 5 (l. 309–317), and Section 9. For random *probability* measures the representation (5.5) is a known theorem: T. Austin, *Exchangeable random measures*, Ann. Inst. H. Poincaré Probab. Statist. 51 (2015), 842–861, arXiv:1302.2116 (I read version 6 of 12 September 2013), Theorem B. It says: an exchangeable random probability measure on A^ℕ, A a standard Borel space, has the law of ∫\_0^1⊗\_aλ_a(t,·)dt with an exchangeable sequence (λ_a) of random measurable maps from [0,1) to the probability measures on A. The method of Step 5 (sample points from the random measure, recover the measure by the law of large numbers, apply the theorem of Aldous and Hoover) is in Sections 2 and 3.3 there. Step 5 itself is correct. Complex measures are not treated in that theorem, but (5.5) follows from it: for given Γ take the law of the sequence ((y_a,H))\_a, where y has the law |Γ|/‖Γ‖ and H is as in Step 5, and A = T×{|z| ≤ C}. (By de Finetti λ_a = λ(ω,κ_a). The second coordinates are equal for all a; so for almost every t the second marginals of all λ_a(t,·) are one and the same point mass, at a number H(ω,t).) This confirms Step 5 once more. *Text for Section 9:*

> The representation (5.5) is, for random probability measures, a theorem of T. Austin (*Exchangeable random measures*, Ann. Inst. H. Poincaré Probab. Statist. 51 (2015), 842–861; arXiv:1302.2116, Theorem B), and the method of Step 5 is described in Sections 2 and 3.3 of his paper. We give the argument because we need complex measures.

**F3 (optional; credits).** *Place:* Section 9, first item: "We know this from general knowledge; we have not looked up the literature". There is a reference which can be read openly: B. Host and F. Parreau, *Sur les mesures dont la transformée de Fourier-Stieltjes ne tend pas vers 0 à l'infini*, Colloq. Math. 41 (1979), 285–289. They work with the positive generalised character χχ̄ and its powers and prove (Theorem 1, p. 286): if there is a measure whose transform does not tend to 0 at infinity, but tends to 0 outside of a set E, then E contains a translate of the spectrum of a Riesz product. This is close to the method of Theorem A. It does not contain Theorem A (no uniform lower bounds, no progressions n'+lN with n' < N). *Text:* replace the quoted sentence by "See for instance B. Host and F. Parreau, Colloq. Math. 41 (1979), 285–289; no theorem of this theory is used."

**F4 (trivial; wording).** *Place:* l. 241, "Idea". Ramsey's theorem alone gives only the invariance under increasing maps. *Text:* "… and by Ramsey's theorem we can arrange that the limits are invariant under all increasing maps of the coordinates; by the theorem of Ryll-Nardzewski they are then invariant under permutations."

**F5 (trivial; notation).** *Place:* Step 3 (l. 297). The letter R for the mixing measure collides with R_s (Lemma 8, shortly before) and with the rotations R_t. Take for instance ϱ.

**F6 (optional; references for the theorems used by name, l. 243 and Section 9).** C. Ryll-Nardzewski, Colloq. Math. 4 (1957), 149–156, Theorem 6 with its part (γ), p. 156. D. J. Aldous, J. Multivariate Anal. 11 (1981), 581–598, Theorem 1.4; D. N. Hoover found the theorem independently (see O. Kallenberg, J. Multivariate Anal. 30 (1989), 137–154, Introduction). For separately exchangeable arrays with values in a standard Borel space the theorem is Theorem 3.3 in T. Austin's paper (quoted there from Kallenberg's book of 2005, Corollary 7.23). Where a source speaks of real random variables, the theorem carries over to compact metrisable spaces by a Borel isomorphism onto a Borel subset of ℝ. Also optional: the use of Ramsey's theorem in Step 2 is the method by which A. Brunel and L. Sucheston get spreading models (see arXiv:1006.0957v2, Section 0.1).

**F7 (optional; clarity).** *Place:* Corollary 3, introduction (l. 9), sheet item (14): "X ≅ H^∞, or X_\* has the Schur property". This is correct with the inclusive "or". A reader can take it for an exclusive alternative. *Text after Corollary 3:* "(The two alternatives do not exclude each other: for ψ(n) = log(1+|n|) both hold for X = J(X^ψ), see Section 6 and [R, Theorem S (b)].)"

**F8 (optional; Section 8).** The text does not say whether the remaining case occurs. If this is what the authors know, add: "We do not know an example of the remaining case." It does not occur for the spaces J(X^ψ) of [R]. Proof: by [R, Theorem S (a)] one of the conditions (L), (C) of [R, Section 0] holds. (L) gives X^ψ ≅ l^∞, hence (b). Suppose (C), and use it with δ = 1/2: for every k there are 0 ≤ N_0 < N such that on the numbers n = N_0+Nl, 1 ≤ l ≤ k, either ψ ≤ 1/2, or M/2 ≤ ψ ≤ 3M/2 for some M > 0. In the first case r_0(n) ≥ (1+ψ(n))^{−1} ≥ 2/3. If M ≤ 2, then r_0(n) ≥ 1/4. If M > 2, let 2^i ≤ M < 2^{i+1}, i ≥ 1; then x = 2^{−i}ψ(n) ∈ [1/2,3), and the entry D_iE_{i+1} gives r_i(n) ≥ 2^{−1/2}x/(1+x)² ≥ 1/(12√2) > 1/17. So (i) holds with c = 1/17.

**Suggestions (not findings).**

* S1. The proof in Section 4 below can be added to the note, or it can replace Lemma 8 and Steps 3, 5 and 6. Then the proof of (i) in Theorem C uses Ramsey's theorem, but no theorem of probability theory; the remark in l. 15 ("its proof uses several classical theorems of probability theory"), Section 9, the list of the places used and the optional sentence in "Idea" on the sheet would have to be adapted. Before that the proof needs a second reader; only I have checked it.
* S2. The estimate in Section 5 below can replace Lemmas 10 and 11.

## 3. What was checked

**(a) Lemma 1.** R_{−t}PR_t has the preadjoint (R_t)\_\*P_\*(R_{−t})\_\*, and t ↦ (R_t)\_\*P_\*(R_{−t})\_\*φ is continuous in norm; so Q is the adjoint of a bounded operator of the predual. X = ker(id−P) is w\*-closed, so Q maps into X. Q(z^nv) is an eigenvector of R_t for the eigenvalue e^{int}, so it is z^nE(n)v; v ↦ z^nv and h ↦ ĥ(n) are w\*-continuous, so E(n) is a matrix, with ‖E(n)‖ ≤ ‖Q‖ and E(n)² = E(n) for every n ≥ 0, also for n = 0. Hahn–Banach is applied to a functional on a subspace of c_0(J;C(T)): the norm of a finite combination f of the z^ne_j is the same in c_0(J;C(T)) and in H^∞(D;l^∞), and (Qf)\_i is a polynomial, so its value at 1 is bounded by ‖Q‖‖f‖. The dual is l^1(J;M(T)), also for infinite J. The reflection x ↦ x̄ gives E(n)\_{ij} = ∫x^{−n}dν_{ij} = ν̂_{ij}(n) with the right sign. Q' is w\*-continuous (bounded convergence for each j, dominated convergence over j, metrisable balls, Krein–Šmulian), and Q' = Q on the w\*-dense set of the finite sums Σz^nv_n. X = {f : f̂(n) ∈ ran E(n) for all n} is proved in both directions.

**(b) [I, Theorem 1] and [R, Proposition 1.1].** [I, Theorem 1], second sentence: "a complemented subspace X of H^∞ is isomorphic to H^∞ if and only if the A_k factor uniformly through X". [I, Section 0] allows Z_k in the place of A_k and a multiple c·ι_k with |c| ≥ c_0 > 0. By [R, Proposition 1.1] (Wojtaszczyk) l^∞(H^∞) is w\*-isomorphic to the range of a w\*-continuous projection in H^∞. So X, as a complemented subspace of l^∞(J;H^∞), is isomorphic to a complemented subspace of H^∞. The property "the A_k factor uniformly through X" is invariant under isomorphisms. So the quotation in Section 1 is exact, and its hypotheses hold where it is used. [R, Lemma 1.2 (i), (ii)] is quoted correctly in Step 3 of Proposition 2.

**Proposition 2.** (2.1), (2.2) (Cauchy–Schwarz with the weights σ_{ij}) and (2.3) are right. The one-sided means in Wiener's theorem are allowed. The order of the choices is right: first S and λ, then N_0 and κ = λ̂_d(N_0) ≠ 0, then K and δ, then q > N_0, then k ∈ S. 0 ≤ n'' < N'' holds because n'\_k+N_0N_k < (N_0+1)N_k ≤ qN_k; so b is a contraction (average over the N''-th roots of unity). n''+lN'' = n'\_k+(N_0+ql)N_k, so ba(z^l) = λ̂_k(N_0+ql)z^l and ‖ba−κι_K‖ ≤ 2Kδ. κ does not depend on K and δ.

**(e) Theorem C.** Order of the choices: Γ_0 and P (they do not depend on k), then k, q, g and its support A, then t < s, then M, then the row j.

* *Step 0.* Every q-th of the numbers s with 2^{q−1} ≥ M gives n_{a+1} ≥ Mn_a. (5.1): h_M(g) ≥ n_b(1−M^{−1}Σ_a|g_a|) > 0. Subsets of a system as in (A_c) are again such systems.
* *Step 1.* 𝓜 is the ball of radius C in the dual of the separable space C(T^ℕ), so it is compact and metrisable; C(𝓜) is separable too, and the P_M have mass ≤ C. So one subsequence for (5.3) is enough. Γ̂_{M,j}(g) = γ̂_j(h_M(g)) ≥ 0 for all g, and this passes to P-almost all Γ.
* *Step 2.* For given m the L-subsets of {1,…,M} are coloured with a number of colours which does not depend on M; so Ramsey's finite theorem applies and gives |B| ≥ m+L. For s(L') ≤ m the set {s(1),…,s(L')} is an initial part of an L-subset of {1,…,|B|}. For arguments supported in {1,…,|B|} the new homomorphism is g ↦ h_M(β_\*g); i_M and the weights σ_{i_Mj} are kept. So the numbers (5.4) for an argument and for its image under s_\* differ by at most 1/m from some m on, and the limits are invariant.
* *Lemma 8.* |Θ| ≤ (R_s)\_\*|Θ| and equal finite masses give |Θ| = (R_s)\_\*|Θ|; Ryll-Nardzewski is applied to the probability measure |Θ|/‖Θ‖ on K^ℕ. ∫conj(h∘R_s)·h d|Θ| = ‖Θ‖ with a unimodular integrand gives h = h∘R_s a.e.; with s(a) = a+m the function h is a.e. equal to functions of (ξ_a)\_{a>m}; the upper limits of their real and imaginary parts are measurable for the tail σ-field and a.e. equal to Re h, Im h. So the lemma is right for complex measures. It is applied correctly to Θ = ∫Γ^{⊗d}⊗(Γ^\*)^{⊗(d'−d)}dP on (T^{d'})^ℕ, and Stone–Weierstrass on 𝓜 gives the invariance of P (the functions contain the constants, are closed under conjugation and separate points).
* *Step 3.* De Finetti is applied to |Γ_0|/‖Γ_0‖. h(u) = ∫h dμ_u^{⊗ℕ} is measurable, and |h(u)| = 1 for almost all u by Kolmogorov's law. For g ∈ G_q the product is z^{q+1}z̄^q = z|z|^{2q}. The moment argument is right (Weierstrass on [0,1], then the bounded function t^{−q_0}1_{t≥δ}).
* *Step 4.* P_M{Γ̂(g) ≥ 1/(4C)} ≥ Σ_{j∈U(n)}σ_{ij} ≥ Σ_{j∈U(n)}|E(n)\_{ij}| ≥ r_i(n)/(2C) ≥ γ̂_i(n)/(2C). It needs n = h_M(g) > 0, which is (5.1). The set is closed, and the upper limit is used in the right direction.
* *Step 5.* The Borel version of the density exists (partitions, martingale convergence; Γ ↦ |Γ|(B) is a Borel function). The array (y^{(j)}\_a,H^{(j)}) is separately exchangeable: in j by conditional independence, in a because dπ_\*Γ/d|π_\*Γ| at πy is dΓ/d|Γ| at y, and π_\*Γ has the same law as Γ. So the theorem of Aldous and Hoover is applied in its version for separate exchangeability, with values in the compact metrisable space T×{|z| ≤ C}. Γ is a Borel function of the array by the law of large numbers; so one may pass to the representing array. H^{(j)} is a function of (ω,η_j,κ_1,ζ_{j1}) and of (ω,η_j,κ_2,ζ_{j2}); for given (ω,η_j) these are independent, so H^{(j)} is a.s. constant for given (ω,η_j). For given (ω,κ) the terms of F_p(g) are independent and have the same law, and the mean over the ζ_{ja} factorises over a. This is (5.5).
* *Step 6.* Σ_{a∈A}(1−y_a)Π_by_b ≤ Se^{−S} ≤ 1/e; for the best a ∈ A the error is ≤ 2k²C/(e(2q+1)) ≤ 1/(16C) for 2q+1 ≥ 32k²C²/e. The second error is ≤ C·2/(32C²) = 1/(16C). Together: 1/(4C)−2/(16C) = 1/(8C). The index a depends on (ω,(κ_b)\_{b∈A}); the bound min_{b∈A}|W_ω(κ_b)|² takes care of this. κ_s, κ_t are independent of each other and of (ω,(κ_b)\_{b∈A}), because s, t ∉ A. |W_ω(κ_\*)| > 0 for almost all κ_\*, because L^1([0,1];ℂ^k) is separable. So (5.6) is right.
* *Step 7.* The set is open, and the lower limit is used in the right direction. n' = h_M(g) > 0 and N−n' = h_M((e_s−e_t)−g) > 0 for large M by (5.1), because the last non-zero coordinate of (e_s−e_t)−g is 1, at s. n'+lN = h_M(g+l(e_s−e_t)), and r_j ≥ γ̂_j > 1/(9C). The row j may depend on k; this is allowed in (i).
* *That c does not enter in 1/(9C)* is plausible: by Lemma 7, T blocks with r_i(n_s) ≥ c give a row j with at least Tc/(2C²) blocks on which r_j reaches 1/2. So "for some c > 0" is equivalent to "for c = 1/2".

**(f) Lemma 7.** r_i(n) ≤ Σ_l|E(n)\_{il}|r_l(n) ≤ CΣ_{l∈U(n)}|E(n)\_{il}|+½r_i(n), and r_i(n) < ∞. So the constant 2C is right, with U(n) = {j : r_j(n) ≥ 1/2}.

**(g) Corollary 6.** (α) ⟹ (β) is Theorem C. (β) ⟹ (γ): Σ_sM_i(s) ≤ 2CΣ_jσ_{ij}|{s : r_j(n_s) ≥ 1/2}| ≤ 2C²K, because r_j(n_s) ≥ 1/2 implies M_j(s) ≥ 1/2. The bound is uniform in i. (γ) ⟹ (α): the quotients of consecutive numbers are ≤ 2, and n'+kN > (k/2)(n'+N) because n' < N; so more than log_2k−1 blocks are met. Σ_{2^s≤n<2^{s+1}}r_i(n)/n ≤ M_i(s) is right, and so is the comment on Hardy's inequality.

**(h) Section 6.**

* *Lemma 10.* δ²F = −2 at 0 and 1 at ±4N; b' = b−½b(·−4N)−½b(·+4N); the two shifted copies live in (9N/2,6N) and (−7N/2,−2N), outside of [0,4N]; w̃_s = 1 on [N/2,2N] and 0 outside of [0,4N], also for s = 1, where w_0 enters. (9/2)·½·4N = 9N.
* *Lemma 11.* b(qh) ≠ 0 only for 2^{r−1} < q < 2^{r+1}. Σ_n‖δ²u_q(n)‖ ≤ 3D_q: at most D_q from the interior and at most D_q from each end point (also for h = 2, where the interior is one point). Lemma 10 is used only with h ≥ 2, as it must be. The sum of 9h·3D_q over q gives 27·2^{−r}V'.
* *Theorem D.* The product formula for δ²(w_sa), the values 2/N, −3/N, 1/N of δ²w_s at N/2, N, 2N, and NΣ‖δ²b‖ ≤ 2Y+6m_s+4Z are right; Y ≤ 2V; Z ≤ 3Y+2C; together 14(2V+C). r depends only on V and C; c = 2^{−r−5}; 1/16+1/12 < 1/6. If s ≥ r and α_i(s) ≥ 1/6, then m_s ≥ c, and the maximum m_s is attained in one of the blocks s−1, s, s+1. The number of the exceptional s is at most 3K_c+r, uniformly in i; K_c comes from Corollary 6, where c is already fixed. The "for example" list after the theorem and the counterexample f(−z) = f(z) to (6.1) are right.
* *Corollary 9.* (6.2) gives E(n)\_{ij} = ∫r^ndκ_{ij}(r) with 0^0 = 1; the second difference has the density r^{n−1}(1−r)², also for r = 0, n = 1; Σ_{n≥1}nr^{n−1}(1−r)² is 1 for r < 1 and 0 for r = 1. So (6.1) holds with V = C'. In Lemma 1 one can take this Q, because it commutes with the rotations.
* *Examples.* e^{−uφ} is completely monotone for a Bernstein function φ, so σ_u and π_i exist, the moments of π_i are (1+2^{−i}ψ(n))^{−1}, and ψ is negative definite. The proof of [R, (2.2)] carries over to measures on [0,1], because such a measure is determined by its moments. The types for ψ(n) = |n|^α and ψ(n) = log(1+|n|) are those of [R, Theorem S (a)]: (L), and (C) with N_0 = 0, hold.

**(i) Section 8.** By Corollary 6 "(i) does not hold" is equivalent to (γ); so "It is exactly this" is right. The independence of Q is proved: for (b) by Theorem B; for (i) by ran E'(n) = ran E(n), E(n) = E'(n)E(n) and r_i(n) ≤ ‖E(n)‖r'\_i(n) ≤ ‖Q‖r'\_i(n), and by symmetry. The consequences (few blocks with a large r_i(n); X ≇ l^∞; dim X = ∞; E(n)\_{ij} → 0) are right. The remark on measures which are not absolutely continuous is right (F. and M. Riesz for ν_{ij}−g_{ij}m), and "proved here only under the hypothesis of Theorem C" is right, because every proof of X ≅ H^∞ in the note goes through (i).

**(c) Statements.** The introduction says what is proved: the uniformity in i, the finite-dimensional cases, the "for instance" lists and the open case are stated correctly. In the text for the sheet, item (14) is Corollary 3, Lemma 1, Theorem C and Corollary 12, and the insertion in "What remains open" is exactly the open case of Section 8. The second way to Theorem E, which is sketched in the list of the places used, is correct.

**(d) Novelty.** The sentence is fair, with F1 and F2 added. In several short searches I found no source which contains one of Theorems A to E. The closest ones are Lusky's theorem (the same dichotomy for other spaces) and the paper of Host and Parreau (the method of Theorem A).

## 4. Second derivation of the critical part of Theorem C

*Taken from the note:* Steps 0 and 1, the part of Step 2 before Lemma 8 (Ramsey), Step 4 (with Lemma 7) and Step 7. So Γ_0 is a complex measure on T^ℕ with Γ̂_0(e_1) > 0, P is a finite positive measure on 𝓜, and Γ̂_0(g) and the integrals (5.4) for P are invariant under s_\* for all strictly increasing s. *Replaced:* Lemma 8 and Steps 3, 5, 6. Let u_a(ξ) = ξ_a^{−1} on T^ℕ; so Γ̂(g) = ∫Π_au_a^{g_a}dΓ.

**4.1.** *Let K be a compact metrisable space, and let Θ be a complex measure on K^ℕ which is invariant under R_s for all strictly increasing s. For f ∈ C(K) the functions f_a(ξ) = f(ξ_a) converge for a → ∞ in the w\*-topology of L^∞(|Θ|); let 𝔼f be the limit. For f^1,…,f^p ∈ C(K) and different a_1,…,a_p ∈ ℕ*

(1) ∫Π_{i≤p}f^i(ξ_{a_i})dΘ = ∫Π_{i≤p}𝔼f^i dΘ.

*In particular Θ is invariant under finite permutations of the coordinates.*

*Proof.* Let F ∈ C(K^ℕ) depend only on ξ_1,…,ξ_n, and let a > n. The map b ↦ b (b ≤ n), b ↦ b+a−n−1 (b > n) is strictly increasing; so ∫F·f_a dΘ = ∫F·f_{n+1}dΘ. These F are dense in L^1(|Θ|), and dΘ/d|Θ| has modulus 1; so the f_a converge. For (1) let first a_1 < … < a_p. The left side does not change if (a_1,…,a_p) is replaced by another increasing p-tuple. We let a_p → ∞, then a_{p−1} → ∞, and so on. In each limit one factor f^i(ξ_{a_i}) is replaced by 𝔼f^i, and the other factors, multiplied by dΘ/d|Θ|, are a fixed function in L^1(|Θ|). This gives (1). The right side is symmetric in f^1,…,f^p; so (1) holds for all different a_1,…,a_p, and the left side does not depend on them. The linear combinations of the functions Πf^i(ξ_{a_i}) are dense in C(K^ℕ). ∎

We apply 4.1 to Γ_0 (K = T) and, as in the note, to Θ = ∫Γ^{⊗d}⊗(Γ^\*)^{⊗(d'−d)}dP(Γ) (K = T^{d'}). So by Stone–Weierstrass P is invariant under the maps π_\* for the finite permutations π.

**4.2 (Step 3).** *For infinitely many q we have Γ̂_0(g) ≠ 0 for all g ∈ G_q.* Let χ be the w\*-limit of the u_a in L^∞(|Γ_0|). By (1) Γ̂_0(g) = ∫χ|χ|^{2q}dΓ_0 for g ∈ G_q. If this is 0 for all q ≥ q_0, then all moments of the image of χ|χ|^{2q_0}Γ_0 under |χ|² are 0. So this image is 0, ∫\_{|χ|²≥δ}χdΓ_0 = 0 for all δ > 0, and Γ̂_0(e_1) = ∫χdΓ_0 = 0, a contradiction. ∎

**4.3 (recurrence).** *For P-almost every Γ the following holds: for every a ∈ ℕ there are s_1 < s_2 < … with ∫Fu_{s_n}^l dΓ → ∫Fu_a^l dΓ for all l ∈ ℤ and all F ∈ C(T^ℕ) which do not depend on the coordinate a.*

*Proof.* Let a, n ∈ ℕ and I = {a}∪{s : s > n}. Let 𝓖 be the finite set of the g ∈ ℤ^{(ℕ)} with g_a = 0, support in {1,…,n} and |g_b| ≤ n for all b. For s ∈ I let Z_s(Γ) = (Γ̂(g+le_s))\_{g∈𝓖,|l|≤n}. The finite permutations of I do not move the supports of the g ∈ 𝓖. So the joint distribution of the Z_s, s ∈ I, under P is invariant under finite permutations of I. We divide the bounded range of the Z_s into finitely many Borel sets U of diameter ≤ 1/n. Let H ⊂ I be a set with M+1 elements, a ∈ H. The events V_r = {Z_r ∈ U, Z_s ∉ U for all s ∈ H∖{r}}, r ∈ H, are disjoint and have the same P-measure; so P(V_a) ≤ P(𝓜)/(M+1). As M is arbitrary, P{Z_a ∈ U, Z_s ∉ U for all s ∈ I∖{a}} = 0. There are countably many triples (a,n,U). So for all Γ outside of one null set there is, for all a and n, an index s > n, s ≠ a, with |Γ̂(g+le_s)−Γ̂(g+le_a)| ≤ 1/n for all g ∈ 𝓖 and |l| ≤ n. This gives a sequence s_n → ∞, which we can take increasing, with Γ̂(g+le_{s_n}) → Γ̂(g+le_a) for all l and all g with g_a = 0. This is the claim for F = Π_bu_b^{g_b}, and the linear combinations of these F are uniformly dense in the set of all F in question. ∎

**4.4 (replacement).** Let Γ be as in 4.3 and ρ = |Γ|. For every a choose (s_n) as in 4.3 and pass to a subsequence such that u_{s_n}^l → χ_{a,l} w\* in L^∞(ρ) for all l ∈ ℤ. Then |χ_{a,l}| ≤ 1, χ_{a,−l} = conj χ_{a,l}, and 1−|χ_{a,l}| ≤ l²(1−|χ_{a,1}|) ρ-a.e., as in (3.3) of the note. *Let A ⊂ ℕ be finite, let l_b ∈ ℤ for b ∈ A, and let F ∈ C(T^ℕ) not depend on the coordinates in A. Then*

(2) ∫FΠ_{b∈A}u_b^{l_b}dΓ = ∫FΠ_{b∈A}χ_{b,l_b}dΓ.

*Proof by induction over |A|.* Let A = A'∪{a}, a ∉ A', and let (s_n) belong to a. By 4.3 the left side is the limit of ∫(Fu_{s_n}^{l_a})Π_{b∈A'}u_b^{l_b}dΓ. For large n the function Fu_{s_n}^{l_a} does not depend on the coordinates in A'; so by the induction hypothesis the integral is ∫Fu_{s_n}^{l_a}Π_{b∈A'}χ_{b,l_b}dΓ. For n → ∞ it tends to the right side of (2). ∎

**4.5 (Steps 5 and 6).** Let k ≥ 1, and let q, g and A be as in Step 6 of the note: 2q+1 ≥ 32k²C²/e, g ∈ G_q, g > 0, Γ̂_0(g) ≠ 0, A the support of g. By Step 4 the set {Γ : Γ̂(g) ≥ 1/(4C)} has positive P-measure. Let Γ be in this set and outside of the null set of 4.3, let y_b = |χ_{b,1}| and Ψ = Π_{b∈A}χ_{b,g_b}; so |Ψ| = Π_{b∈A}y_b. By (2) with F = 1 we have Γ̂(g) = ∫ΨdΓ. As in the note Σ_{a∈A}∫(1−y_a)|Ψ|dρ ≤ C/e. So there is a ∈ A with ∫(1−y_a)|Ψ|dρ ≤ C/(e(2q+1)), and for 1 ≤ l ≤ k

|∫|χ_{a,l}|²ΨdΓ−Γ̂(g)| ≤ ∫(1−|χ_{a,l}|²)|Ψ|dρ ≤ 2k²C/(e(2q+1)) ≤ 1/(16C).

Let s > t > max A. By (2) with F = u_s^lu_t^{−l}

Γ̂(g+l(e_s−e_t)) = ∫u_s^lu_t^{−l}ΨdΓ.

If s → ∞ along the sequence (s_n) of a, with t fixed, and then t → ∞ along the same sequence, the right side tends to ∫|χ_{a,l}|²ΨdΓ. So there are s > t > max A with

Re Γ̂(g+l(e_s−e_t)) ≥ 1/(4C)−1/(16C)−1/(16C) = 1/(8C) for l = 1,…,k.

The pair (t,s) can depend on Γ, but there are only countably many pairs. So for one pair this holds on a set of positive P-measure. This is (5.6) for this pair, and Step 7 of the note, applied to it, ends the proof. ∎

The constants are the same as in the note. So Theorem C has two proofs which agree and which have only Steps 0, 1, 2 (before Lemma 8), 4 and 7 in common.

## 5. A second derivation for Theorem D

Let b, ε and V' be as in Lemma 11, D = Σ_n‖δ²b(n)‖ (so V' = ND), and B_j(z) = Σ_nb_j(n)z^n. For |z| = 1 we have Σ_nδ²b_j(n)z^n = (z+z̄−2)B_j(z) = −|1−z|²B_j(z). So Σ_j|B_j(e^{it})| ≤ D/(4sin²(t/2)) ≤ π²D/(4t²) for 0 < |t| ≤ π. Moreover Σ_j|B_j(e^{it})| ≤ Σ_n‖b(n)‖ ≤ (3N/2)ε. For 0 < ϱ ≤ N we use the second bound for |t| ≤ πϱ/N and the first one for the other t:

Σ_j‖B_j‖\_1 ≤ (3/2)ϱε+V'/(4ϱ),

and for ϱ > N this is trivial. In the proof of Theorem D V' ≤ 14(2V+C). With ϱ = 42(2V+C) and c = 1/(24ϱ) we get α_i(s) < 1/16+1/12 < 1/6 for all s ≥ 1 with m_s < c. The rest is as in the note. This confirms Lemmas 10 and 11 as far as they are used.

## 6. Attempts to break the statements

* *Diagonal matrices.* Each coordinate is a semi-idempotent measure. With one frequency per coordinate the norm is 1, but then every row has only one block. If one coordinate has a finite spectrum with k elements, then log k ≤ C_0C (McGehee, Pigno, Smith). No counterexample.
* *Lacunary spectra, arbitrary matrices, random signs.* Let {n ≥ 1 : E(n) ≠ 0} = {n_1 < n_2 < …} with n_{a+1} ≥ 2n_a. Fournier's construction (used in [R, Section 2.10]) gives for finite sums with Σ|c_a|² ≤ 1 a function F ∈ H^∞ with ‖F‖ ≤ √e and F̂(n_a) = c_a (an alternating sum of at least three of the n_a lies strictly between two consecutive ones). So |Σ_ac_aν̂_{ij}(n_a)| = |(ν_{ij}∗F)(1)| ≤ √e‖ν_{ij}‖, and by Minkowski's inequality (Σ_ar_i(n_a)²)^{1/2} ≤ √e·C for every i. So at most eC²/c² of the n_a have r_i(n_a) ≥ c, and the hypothesis of Theorem C never holds for such spectra. This must be so, because they contain no long progressions. In particular random signs or Hadamard-type blocks on a lacunary spectrum give no counterexample.
* *One large row.* For E = [[0,bE_1],[0,E_1]] row 0 is large only where rows of E_1 are large (Lemma 7), and Σ_j‖ν_{0j}‖ ≤ C forces a row of E_1 which is large on many blocks. No counterexample.
* *Block diagonal matrices with symmetry* are covered by Corollary 13. *The spaces X^ψ:* for |n|^α condition (γ) holds; for log(1+|n|) the i-th row is large on about 2^i blocks and (i) holds. Both agree with the known types.

*Numerics* (floating point; tests, not proofs; scripts and outputs in `checks/rotation-invariant-2-2/`):

| Test | Result |
|---|---|
| Lemma 7, random idempotents: r_i(n) divided by its bound | at most 0.804 |
| w_s, w̃_s, δ²w_s for s ≤ 8 | agree, in exact rational arithmetic |
| ‖W_0‖\_1; ‖W_s‖\_1 for 1 ≤ s ≤ 9 | 1.273; 1.064 (bounds √2; 3/2) |
| Lemma 10, Lemma 11, estimate of Section 5: left side divided by right side | at most 0.018, 0.027, 0.368 |
| NΣ‖δ²b‖/(2Y+6m_s+4Z); Z/(3Y+2C) | at most 0.984; 0.252 |
| the two estimates of Step 6 in random models | ratios at most 0.952; 0.930 |
| X^ψ, ψ = \|n\|^{1/2} and \|n\|: number of blocks with M_i(s) ≥ 1/2, for i ≤ 24 | at most 22 and 12; constant from i = 8 and i = 9 on |
| X^ψ, ψ = log(1+\|n\|): the same number, among 900 blocks | 56, 217, 884 for i = 0, 2, 4 |
| the sum in (6.1) over n ≤ 2^17 for these three ψ | between 0.58 and 4.33 |
| smallest norm C for the spectra {1}, {1,3}, …, {1,3,9,27,81} with one large row (linear programme, circle replaced by a 16-gon) | 0.98, 1.23, 1.47, 1.65, 1.84; the bound from Fournier's functions is 0.61, 0.86, 1.05, 1.21, 1.36 |

## 7. Literature that was read

W. Lusky, Studia Math. 175 (2006), 19–45, Theorem 1.1 (OCR). T. Austin, arXiv:1302.2116, version 6 (12 September 2013), Sections 1, 2, 3. B. Host and F. Parreau, Colloq. Math. 41 (1979), 285–289 (OCR). C. Ryll-Nardzewski, Colloq. Math. 4 (1957), 149–156 (OCR). D. J. Aldous, J. Multivariate Anal. 11 (1981), 581–598, Introduction (OCR). O. Kallenberg, J. Multivariate Anal. 30 (1989), 137–154, Introduction (OCR). S. A. Argyros, V. Kanellopoulos, K. Tyros, arXiv:1006.0957, version 2 (17 April 2014), Introduction. J. Bourgain, Studia Math. 75 (1983), 193–216: the conjecture stands directly after Corollary 2 (OCR). The paper of Acuaviva and the book of Kallenberg are quoted after [R] and after Austin.

## 8. Limits of this audit

[I], [S], [R] and the proof of the part of the theorem of McGehee, Pigno and Smith were not audited again; only the quoted places were compared. Sections 3, 4 and 7 were read, not checked line by line. The proof in Section 4 of this report was checked only by its author. The search for literature was short. No human has checked this report.
