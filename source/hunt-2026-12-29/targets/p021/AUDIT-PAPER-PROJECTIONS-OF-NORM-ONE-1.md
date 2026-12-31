*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the paper; it wrote `AUDIT-THIRD-NOTE-3.md` before. No human has checked the paper or this report. The object is the paper `papers/p021-projections-of-norm-one-h-infinity.tex` in the version before the corrections (33 pages, sha256 of the .tex `7dfd353893d99f81cfe0592cd2fed208c6affc87c66c5b9f1c31232e0e132a62`); line numbers refer to that version. The part of this auditor: Theorem B and Sections 2, 3 and 7 line by line, the other sections as a reader. Its findings F1 to F8 and its remarks O1, O3, O4 and O5 are carried out, some of them in other words; the optional remark O2 is not added. The programs are in `checks/paper-projections-of-norm-one-1/`. sha256 of the original report: `4fef7934e8950b83bd0cea4cb44639f6b7266efee737b14e1403e12b1819e433`.*

# Audit 1 of 4: "Projections of norm one in H^∞ and Bourgain's conjecture on its complemented subspaces" (P021)

Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the paper. (The same agent wrote the earlier report `AUDIT-THIRD-NOTE-3.md` on Theorems 19 and 20 of the third note and on model spaces; the paper only mentions these results, in Section 9.2.) No human has checked this report.

**Object.** `p021-projections-of-norm-one-h-infinity.tex` (1249 lines) and `.pdf` (33 pages), sha256 of the .tex `7dfd353893d99f81cfe0592cd2fed208c6affc87c66c5b9f1c31232e0e132a62`. "l." means a line of this .tex file.

**My part.** Sections 2, 3 and 7, and Theorem B with its place in the introduction: line by line, two complete passes and three more readings at the end, every formula recomputed by hand. The rest (Sections 4, 5, 6, 8, 9): read completely as a reader, several times, formulas recomputed. The public notes and their audits were opened only after my opinion on my part was written down.

## 1. Result

**The paper as a whole: VALID WITH MINOR FIXES.** I found no mathematical error and no gap. No statement, no constant and no proof has to be changed. The fixes are: one missing sentence in the Provenance paragraph (F1), one missing sentence on the literature (F2), four corrections of wording (F3–F6), and the paragraph in l. 1133 which was still to be written (F8).

**Theorem B: VALID.** Nothing is assumed on T, and weak\* continuity of T or P is used nowhere. The two inputs from the literature, (B) (Bourgain) and (W) (Wojtaszczyk), are quoted correctly. I compared both with the original papers, and I also proved both independently (Sections 5.3 and 5.4).

My part, line by line:

| Statement | Lines | Verdict |
|---|---|---|
| (W), (P), (LR), (B) | 216–233 | VALID |
| (U1), (U2), (U3), (U4), (U5) | 241–249 | VALID (wording of (U5): F4) |
| Lemma 3.1 | 256–269 | VALID |
| Lemma 3.2 | 271–355 | VALID (wording: F3) |
| Lemma 3.3, Case 1 and Case 2 | 357–406 | VALID (wording: F5) |
| Theorem B, both directions, and the sentence on complemented subspaces | 123–125, 252, 408–482 | VALID |
| Sentences on Theorem B in the abstract and in l. 121, 162, 173 | | VALID, not stronger than what is proved |
| 7.1 (1), (2), (3) | 1026–1045 | VALID |
| 7.2 | 1047–1050 | VALID |
| 7.3 | 1052–1053 | VALID |

The rest, as a reader:

| Statement | Verdict |
|---|---|
| Theorem A (range and kernel), Corollary 1 | VALID |
| Corollary 2 | VALID. "X is 1-injective" for dim X = ∞ and "the infimum is attained" use a theorem from a preprint of Kania and Lewicki. For the case which is needed Remark 5.7 refers to a complete proof in the appendix of the supplement. I checked that proof line by line: it is correct (Section 6). So the corollary does not depend on the preprint |
| Theorem C (a)–(g) | VALID |
| Theorem D, Remark 8.1 | VALID |
| Proposition 4.1, Corollary 4.2, Lemmas 4.3, 4.4, 4.5, Remark 4.6 | VALID |
| Theorem 5.1, Lemmas 5.2, 5.3, 5.4, 5.5, 5.6, Remark 5.7 | VALID |
| Lemmas 6.1, 6.3, 6.4, Propositions 6.2, 6.5 | VALID |

## 2. Findings

None of them touches a proof.

**F1 (minor; honesty of the Provenance paragraph; l. 1129–1131).** L. 1131 lists the parts which the audits of the notes do not cover. The list is incomplete. The present proofs of Lemma 3.2 (with Lemma 3.1), of Case 2 of Lemma 3.3, of Step 3 of Theorem B and of Proposition 6.2 are second proofs from the audit reports (`AUDIT-COMPLEMENTED-SUBSPACES-H-INFINITY-A.md`, Sections 5.1–5.3; `AUDIT-THIRD-NOTE-2.md`, Section 4.1). They were written by the auditors. So the audits checked other proofs of these statements, not the ones which are printed. L. 1129 says that the printed proofs are taken from the reports, but neither l. 1129 nor l. 1131 says that they are not covered by the audits. (For Proposition 6.2 the third note says, in l. 693 of `NOTE-ALL-NORM-ONE-PROJECTIONS.md`, that its author has checked the auditor's proof.) *Add at the end of l. 1131:* "The second proofs which are taken from the audit reports (Lemma 3.1 and the present proof of Lemma 3.2, Case 2 of Lemma 3.3, Step 3 in the proof of Theorem B, and Proposition 6.2) were written by the auditors; so the audits of the notes do not cover them either." (For the three statements in Section 3 the present audit is a check by an agent who did not write these proofs.)

**F2 (minor; literature; l. 1117).** "We did not find Theorem B in the literature." The closest known argument is Bourgain's localisation method in [Bo83b], and this paper was not read. The text says so only in l. 1135, in another context. It belongs here. *Add at the end of l. 1117:* "The localisation method of [Bo83b], as it is described there, is the argument closest to our proof which we know; but we did not read [Bo83b] itself, so we cannot exclude that a statement like Theorem B is contained in it."

**F3 (cosmetic; Lemma 3.2 (c), l. 348).** In this proof v is the random function Σα_s1_{I_s}z^{n_s}, but in b(g) = Σv_l(g,θ^l)z^l the v_l are the coefficients of the kernel V_k. *Add before "Clearly ‖a‖ ≤ 1":* "Here v_l = v_{k,l} are the coefficients of the kernel V_k (they have nothing to do with the function v of part (a))."

**F4 (cosmetic; (U5), l. 249).** With 𝒱_kb the error is 3ε, not ε. *Corrected bracket:* "(replace b, C and ε by 𝒱_kb, 3C and 3ε; note that 𝒱_kι_k = ι_k)".

**F5 (cosmetic; Lemma 3.3, l. 395).** "Suppose that the lemma is false for R" should be "Suppose that the assertion of the lemma is false for the given operators J, R and the given functional c", because J and c stay fixed in the whole argument.

**F6 (cosmetic; (B), l. 232).** The bracket "(Some of the f_i may vanish identically.)" needs a reason, because Bourgain writes "positive" and the text applies (B) to functions G_i1_{E_i'} which may be 0. One sentence is enough: replace f_i by f_i1_{𝕋∖B}+δ1_{B_i}, where the sets B_i are pairwise disjoint and of small positive measure, B = ∪B_i, and δ > 0 is small. (Check: if Σ∫f_i = 1, Σ∫\_Bf_i ≤ ρ/6 and δm(B) ≤ 1/2, then (B) with ρ/3 gives Σ∫f_i|γ−φ_i| ≤ (ρ/3)(3/2)+2ρ/6 ≤ ρ.)

**F7 (cosmetic, optional).** Letters: γ is the constant of (B) in Section 3 and an automorphism in l. 1048. In Case 1 of Lemma 3.3 ϵ is a number and ϵ_i are unimodular numbers.

**F8.** The paragraph on the audit of the paper, l. 1133, has to be written. For my part the text can be: "Sections 2, 3 and 7 and Theorem B were checked line by line by an AI agent who had no part in writing the paper; it found no mathematical error. Its report contains second derivations of the estimate (3.4) and of Case 2 of Lemma 3.3, and independent proofs of (B) and (W)."

*Optional additions (the paper is complete without them).*

* O1. Before Lemma 3.2 one sentence of intuition would help: "If S is defined on C(𝕋) and Sf(ζ) = ∫f dμ_ζ, then c(S) is, for fixed S, close to ∫μ_ζ({ζ})dm(ζ) when L is large and δ is small; so c(S) measures the part of the representing measures which sits on the diagonal." This also shows the link with Section 6.
* O2. L. 1117: the factorisation through T or I−T also follows from Lemma 3.2 and Theorem B. For each k let K, c_k be as in Lemma 3.2 for C = max(1,‖T‖,‖I−T‖), κ = 1/4, ε = ε_k → 0, ε_k ≤ 1/2. As c_k(T)+c_k(I−T) = c_k(ι_K) has modulus ≥ 1/2, one of the two operators has |c_k| ≥ 1/4 for infinitely many k; by (U1)–(U3) the A_k factor uniformly through it. (The first note has this as Remark 1.3.)
* O3. A simpler example for 7.2, which needs neither Theorem A nor the annulus: see the end of Section 5.4.
* O4. The remark on ℒ_∞-spaces in l. 173 has a proof in two lines, see Section 5.5.
* O5. L. 166 says that the last step of Corollary 2 is quoted from a preprint. One could add here, too, what Remark 5.7 says: for the case which is needed there is a complete proof in the supplement.

## 3. Line-by-line check of my part

### 3.1 Section 2

* **(W).** If Φ: ℓ^∞(H^∞) → H^∞ is an isomorphism, U = Φ/‖Φ‖ on the first M coordinates and W = ‖Φ‖·(first M coordinates of Φ^{-1}), then WU = id, ‖U‖ ≤ 1, ‖W‖ ≤ C_W = ‖Φ‖‖Φ^{-1}‖, for all M.
* **(P).** αβ is a projection of X onto α(H^∞); all isomorphisms are right. Only (W) is used.
* **(LR).** u: G\*(F\*) → L^1/H^1_0; G' = (uG\*)\* is weak\* continuous, G' = G on E_0, ‖G'‖ ≤ (1+δ)‖G‖. Correct. It is applied only with dim F < ∞ and dim E_0 < ∞.
* **(B).** Compared with Bourgain's Lemma 10 (p. 210) and p. 213, 203: γ is numerical and does not depend on ρ; the threshold depends on ρ only and *every* n ≥ n(ρ) is allowed; the bounds hold a.e. on the whole circle. This is the form that is needed: in Lemma 3.3 the number n = |σ_0| is random.
* **(U1)–(U5).** Correct. In (U3): b'Ta'(f)−cf = (g−g(0))/z and ‖g−g(0)‖ ≤ 2‖g‖. In (U4): id_X = P∘j (j the inclusion) and P = id_XP give all three equivalences.
* **Same form everywhere.** The definitions in l. 121 (for T on H^∞ and for a space X) and in (2.2) (for T ∈ L(E,Y)) agree. The later uses have the same form: Theorem 5.1; Lemma 5.4 (a constant s'(u_0) in front of ι_n, by (U2)); Proposition 6.2 (constant c_0, by (U2)); Section 5.9 (for X\*\*, with (U5)). In all of them the constant is independent of k and ε.

### 3.2 Lemmas 3.1 and 3.2

* **Lemma 3.1.** Correct; it needs only linearity and a countable dense set of (c_i).
* **Order of the choices.** ε_1 (from k, C, κ, ε, n_0) → L, δ → d → Φ → Q > 4k → θ_ω → K → q > K. Nothing depends on S or 𝒢. K does not depend on q, because ℱ_K commutes with rotations.
* **Følner set.** |jΦ△Φ|/|Φ| ≤ 2Σβ_p/B. All elements are > d, so X^{(j)} is an analytic polynomial which vanishes at 0, of degree ≤ D. It is correct that h(jn) is needed also for jn ∉ Φ: the functions d_s are defined on Φ' = ∪jΦ.
* **θ_ω.** ‖X^{(1)}‖\_2 ≥ 1−δ, so ‖θ−X^{(1)}‖\_2² → 1−‖X^{(1)}‖\_2² ≤ 2δ, and √(2δ)+δ < 3√δ. Then |θ^l−v^l| ≤ l|θ−v| gives (3.3).
* **Exact averaging over the q-th roots of unity.** Y^{(j)} ∈ A_K (here K ≥ D is used), so |Y^{(j)}|² has frequencies in [−K,K], and q > K makes the mean over ζ·(q-th roots of unity) exact at *every* ζ. Lemma 3.1 with q^{-1/2}Y_β^{(j)} gives E_β‖SY_β^{(j)}‖\_2² ≤ C²δ_1².
* **(3.7).** Bessel's inequality for the orthogonal functions y_{s',ln_{s'}} of norm L^{-1/2}, then Lemma 3.1 with Σg_s² ≤ 1: right.
* **Different characters.** The exponent vector is je_s−le_{s'} mod Q. For s = s' (only if j ≠ l) it is (j−l)e_s ≠ 0. Two different pairs with s ≠ s' can only agree if they are exchanged and j+l ≡ 0 mod Q; this is impossible since 2 ≤ j+l ≤ 4k < Q. (For Q = 4k and j = l = 2k it would happen; so Q > 4k is the right condition.)
* **Mean value of the diagonal.** Σ_s(d_s\*)² ≤ C²/L bounds the variance (the n_s are independent), Σ_sd_s\* ≤ C gives |c_β| ≤ C and the error δC. c_β contains no j. The sum ε_1 = C(δ_1+6k√δ+2L^{-1/2}+δ) is right.
* **Probability argument.** κ ≤ |c(S)| ≤ ε_1+E|c_β| gives P(|c_β| ≥ κ/2) ≥ (κ/2−ε_1)/C. There are 4k² pairs (j,l) and 2kn_0 pairs (l,g), and E|(g,θ_β^l)| ≤ ε_1C. The condition on ε_1 contains only k, C, κ, ε, n_0.
* **The maps a, b.** a(f) = ℱ_K(f∘θ), ‖a‖ ≤ 1. b(g)(x)+g(0) = ∫gV_k(xθ̄)dm, ‖b‖ ≤ 3+1. b is defined on all of H^∞. ‖bSa(z^j)−c'z^j‖ ≤ 2k·ε/(4k²), and summing over j ≤ k gives ≤ ε/2.

### 3.3 Lemma 3.3

* **Case 1.** ρ_{i,p} exists because R is weak\* continuous. Σu_i ≤ C a.e.: the number of the p's does not enter, therefore M_0 does not depend on K or c. The events "i ∈ σ_0" and "some j ∈ σ_0∖{i} has the point in E_j" are independent; the expectation π_0M·ϵ·C(C+1) is right. The two exceptional events have probability < 1/4 and ≤ 1/4. Δ is the sum of the parts off E_i, on E_i∖E_i' and on E_i'. At least half of σ_0 remains, so Σ_σ|1−ψ_i| ≤ ρ|σ_0| ≤ 2ρ|σ|. M_0 depends on C and η only (through ϵ, ρ, π_0 = ϵ²/C, n(ρ)).
* **Case 2.** 𝓑_σ is convex and weak\* compact in (H^∞)^{2|σ|}. The functionals t_{σ,φ} live on ℒ_\*, with pointwise convergence on ℒ_\*; φ ↦ t_{σ,φ}(R') is weak\* continuous *because R' is*. So 𝒯_σ is compact and convex, and so is 𝒯. Re t(R') is linear in both variables and continuous in t, ℛ is convex: this is the hypothesis of Ky Fan's theorem (compact in one variable, no topology in the other). Case 1 is applied to R' of norm ≤ 2C; this is why Case 1 is proved for norms ≤ 2C.
* **(LR).** t_0 is a *finite* convex combination, so t_0(R') sees R' only at finitely many elements (φ_i−γ)J_ie_p. (LR) with δ = 1 gives R' ∈ ℛ with t_0(R') = t_0(R). The order is right: first t_0, then R'. A direct use of (LR) without the minimax step would be circular, because the functions φ_i of Case 1 depend on R'.

### 3.4 Theorem B

* **Step 1.** 6C_W·δ/(12C_W)+δ/2 = δ. ‖J‖ ≤ 1, ‖S‖ ≤ 6C_WC. C_1 = max(1,6C_WC) does not depend on K, M, δ.
* **Step 2.** C_W, C → C_1 → ε_0 (depends on C_1, γ) → ε_r, η_r → (K_r,c_r) → M_r ≥ 2M_0(C_1,η_r) → (J^r,S^r), for *all* r, before the selections begin. This is needed, because the limit along the ultrafilter in (3.12) uses all r. No constant is used before it is chosen. |τ_i^r(1)−1| ≤ ε_0+ε_r ≤ 2ε_0 is right.
* **Step 3.** The set of r is in 𝒰 because the limits are ≤ C_1²η_t < 2C_1²η_t (η_t > 0). Markov: the mean over i of Σ_{t\<s}|…| is ≤ 2C_1²Σ_{t\<s}η_t, so at least half of the i are in Σ. M_{r_s}/2 ≥ M_0(C_1,η_{r_s}). The unimodular ϵ_i may depend on r and i', which is allowed. One i_s ∈ σ for all r: σ is finite and was chosen from the data at r_s only, and the limit of a finite average is the average of the limits. 4C_1²Ση_t ≤ (4/3)C_1²ε_0. r_s ≥ s gives η_{r_s} ≤ η_s.
* **Step 4.** |𝒢_j| ≤ Σ_{i\<j}k_i ≤ k_j². ‖S_j^♯‖ ≤ C_1². The disjoint sets 𝒩^p: only finite sums enter in |Σ_{p≤P_0}ϵ_pℓ(g_p)| ≤ C_1‖ℓ‖, so ℓ need not be weak\* continuous. 𝒩_j is chosen after b_j, and s_{j+1} after 𝒩_j.
* **Step 5.** The infinite sum Σ_{i>j} is *one* element of H^∞, and the text never says that R_{(s_j)} of the sum is the sum of the images; the sum is cut into three parts, and only linearity is used. s_i ∈ 𝒩_{i−1} ⊂ 𝒩_j for i > j. The error is (4/γ)(ε_{k_j}+k_j²ε_{k_j}+ε_0) ≤ 12ε_0/γ < 1. 𝐔𝐀 = id because ℱ_{k_j}f → f weak\*.
* **Weak\* continuity.** It is used only for the auxiliary operators G' (Step 1), R' ∈ ℒ_\* (Lemma 3.3), ℱ_k and 𝒱_k. For T and P it is neither assumed nor used.
* **L. 173** ("equivalent form of the conjecture"): correct, it is Theorem B and logic.

### 3.5 Section 7

* This version of Section 7 contains no gap series. The examples are the following.
* **7.1 (1).** |1+z|²+|1−z|² = 2+2|z|² ≤ 4; the values at ±1 give the isometry with ℓ^∞\_2.
* **7.1 (2).** t_j(2^i) = 1 for j < i and −1 for j = i; |φ_j|+|ψ_j| = (1+|t_j|²)/2; Σ_{j>i}|F_j| ≤ |ψ_i|. So 𝖳𝖱 = id, and 𝖱𝖳 is a projection of norm one onto a copy of ℓ^∞. It is not weak\* continuous, in agreement with Theorem D.
* **7.1 (3).** Both directions are right. L^∞(𝕋) occurs because it is 1-injective and isometric to a subspace of ℓ^∞.
* **7.2.** X_γ is a closed algebra isometric to H^∞ of an annulus; if it were 1-injective, it would be C(S') with more than one point in S', and C(S') has zero divisors. The coordinate function of the annulus has no square root. The quoted isometry theorem is right (own proof in Section 5.5).
* **7.3.** Correct: ‖I−P‖ = 2 by Theorem C(e), so the number 2 in (f) and (g) is sharp.

### 3.6 Dependence of the constants

| Constant | Depends on | Does not depend on |
|---|---|---|
| C_W, γ | numerical | M; ρ, n |
| n(ρ) | ρ | the f_i |
| K, q, c in Lemma 3.2 | k, n_0, C, κ, ε | S, 𝒢 |
| M_0 | C, η | M, K, c, W_0, J, R |
| C_1 | C_W and the constant C in (2.2) for T/‖T‖ | K, M, δ |
| ε_0 | C_1, γ | r and all later choices |
| K_r, c_r; then M_r; then J^r, S^r | r, C_1, γ, ε_0 | the selections in Steps 3 and 4 |

## 4. Attempts to break Theorem B

All are consistent with the theorem.

* **X = ℓ^∞; T = inclusion H^∞ → L^∞.** If ι_k ≈ ba through a 1-injective space, extend a to C(𝕋), compose b with 𝒱_k and average over rotations. This gives an analytic polynomial μ of degree ≤ 2k with ‖μ‖\_1 ≤ 3C and μ̂(j) ≈ 1 for 0 ≤ j ≤ k. Hardy's inequality gives C ≥ c·log k. So there is no uniform factorisation.
* **X = ℓ^∞⊕H^∞, X = H^∞⊕(any complemented space), finite sums.** All are ≅ H^∞ by (P), and the A_k factor uniformly.
* **Weakly compact T; separable targets.** Here the theorem says that the A_k do not factor uniformly, because H^∞ is neither reflexive nor separable. (Operators from H^∞ into separable spaces are weakly compact, by Bourgain's theorem that H^∞ is a Grothendieck space.) The natural candidate for a contradiction is Tf = (T_kf)\_k with values in (ΣA_{2L_k})\_2 or in the c_0-sum, where L_k → ∞, M_k increases very fast and T_kf = Σ_{0\<l≤2L_k}v_{L_k,l}f̂(M_kl)z^l. Each T_k has norm ≤ 4, and T_k(p(z^{M_k})) = p for p ∈ Z_{L_k}. But T does not map H^∞ into these spaces. To see this take, for k in a sparse infinite set, polynomials φ_k, ψ_k of degree ≤ L_k with |φ_k|+|ψ_k| ≤ 1, φ_k(1) ≈ 1, φ_k(0) ≈ 0, ψ_k(0) ≈ 1 (with errors whose sum is small), and f = Σ_kψ_1(z^{M_1})⋯ψ_{k−1}(z^{M_{k−1}})φ_k(z^{M_k}). Then ‖f‖ ≤ 1 and ‖T_kf‖ ≥ 1/2 for all these k. (This is the mechanism of Step 3 in the simplest case.)
* **T defined on the disc algebra.** There the theorem would be false: for T = id the A_k factor uniformly, but the identity of H^∞ does not factor through a separable space. The proof uses that the domain is H^∞ in l. 454: the infinite sums Σχ_sJ_{(s)}f_s lie in H^∞, but in general not in the disc algebra.
* **T far from weak\* continuous.** T = canonical map into the bidual, T = (ℱ_k)\_k into ℓ^∞((A_k)) and into ℓ^∞((A_k))/c_0((A_k)): there is a left inverse.
* **Quotient maps q: H^∞ → H^∞/θH^∞.** If θ is a finite product of interpolating Blaschke products, the quotient is finite-dimensional or ≅ ℓ^∞, and the A_k do not factor uniformly. Otherwise there are points w_n, |w_n| → 1, with θ∘h_{−w_n} → 0 locally uniformly; Vf = lim f∘h_{−w_n} (along an ultrafilter) kills θH^∞, so V = βq, and V(f∘B) = f(λ·), |λ| = 1, for a Blaschke product B with the zeros w_n, if (w_n) is sparse. So the identity factors through q.
* **The functional c.** Let S_N be a smooth cut-off to the frequencies in [N,2N]. These operators are uniformly bounded, and the A_k do not factor uniformly through them, because f ↦ (S_{2^j}f)\_j factors through the Bloch space, which is ≅ ℓ^∞. So c must be small on the S_N. It is, because Φ is a *multiplicative* Følner set: the probability of N ≤ n_s ≤ 2N is at most 2/B. With an additive average (Φ an interval) c(S_N) would be bounded below, and Lemma 3.2 would be false. For a fixed rotation S ≠ id we have c(S) → 0 as L → ∞ and δ → 0, although the A_k factor through S. This is no contradiction: Step 1 first replaces T by S_iTJ_i ≈ ι_K.
* **Lemma 3.3 needs M large.** For M = 1 and J, R the natural inclusion and 𝒱_K it is false for small η, since |φ| ≤ |1−ψ| ≤ η.

## 5. Second derivations

The two steps which I find most critical are the estimate (3.4) in Lemma 3.2 (Section 5.1) and Case 2 of Lemma 3.3 (Section 5.2).

### 5.1 Estimate (3.4), without Lemma 3.1 and Bessel's inequality

Notation of the paper. Extend S to S̃: C(𝕋) → L^∞(𝕋) with the same norm (L^∞ is 1-injective), S̃f(ζ) = ∫f dμ_ζ, ‖μ_ζ‖ ≤ C, and let dν(ζ,η) = dμ_ζ(η)dm(ζ) on 𝕋². Then |ν|(B×𝕋) ≤ C·m(B) for Borel sets B of points ζ, and (S̃f,g) = ∫∫f(η)ḡ(ζ)dν also for bounded Borel functions f.

*Replacement.* |(Sℱ_Kθ_β^j,θ_β^l)−(S̃v_β^j,v_β^l)| ≤ ∫|ℱ_Kθ^j−v^j|(βη)dλ(η)+C‖θ^l−v^l‖\_1, where λ is the second marginal of |ν|, λ(𝕋) ≤ C. The function |ℱ_Kθ^j−v^j| is continuous up to finitely many jumps. So its mean over the q-th roots of unity β tends to ‖ℱ_Kθ^j−v^j‖\_1 uniformly in η as q → ∞. (λ may be singular; this is why every η is needed.)

*Main term.* (S̃v_β^j,v_β^l) = Σα_s^jᾱ_{s'}^lb_{ss'} with |b_{ss'}| ≤ m_{ss'} := |ν|{(ζ,η): βη ∈ I_s, βζ ∈ I_{s'}}. Here Σm_{ss'} ≤ C and m_{ss'} ≤ C/L, so Σ|b_{ss'}|² ≤ C²/L. The characters are different and nontrivial (all pairs if j ≠ l, s ≠ s' if j = l), so these terms have second moment ≤ C²/L. For j = l the diagonal is Σ_sh_s(jn_s), h_s(n) = ∫∫\_{βη,βζ∈I_s}(ηζ̄)^ndν, |h_s| ≤ m_{ss}. Its variance is ≤ Σm_{ss}² ≤ C²/L. By (3.2) its mean differs by at most δC from c_β := Σ_sE_{n∈Φ}h_s(n), which contains no j, and |c_β| ≤ C. This is (3.4). ∎

### 5.2 Lemma 3.3, Case 2, without the minimax theorem

For R' ∈ ℛ let 𝒯(R') = {t ∈ 𝒯: Re t(R') ≤ η/2}. It is compact and convex, and not empty by Case 1. *The sets 𝒯(R') have the finite intersection property.* Otherwise there are R'\_1,…,R'\_N ∈ ℛ such that the compact convex set {(Re t(R'\_j))\_j: t ∈ 𝒯} ⊂ ℝ^N does not meet {x: x_j ≤ η/2 for all j}. Strict separation gives numbers λ_j, which must be ≥ 0, with Σλ_j = 1 and Re t(Σλ_jR'\_j) > η/2 for all t ∈ 𝒯. But Σλ_jR'\_j ∈ ℛ, and this contradicts Case 1. So there is t_0 in all 𝒯(R'), R' ∈ ℛ. The end is as in the paper: t_0 is a finite combination, (LR) gives R' ∈ ℛ with t_0(R') = t_0(R), and η ≤ Re t_0(R) ≤ η/2 is a contradiction. ∎

### 5.3 An independent proof of (B)

It uses only M. Riesz's theorem in L^{5/4}, the L²-bound of the conjugate function f̃, and a minimax theorem. Let ν_0 = 40 and γ = 1/(ν_02^{ν_0}).

**Weight form.** *For ρ > 0 there is n(ρ) such that for n ≥ n(ρ), pairwise disjoint A_1,…,A_n ⊂ 𝕋 and Δ ≥ 1 with ∫Δ ≤ 2 there are φ_i, ψ_i ∈ H^∞, |φ_i|+|ψ_i| ≤ 1, with Σ∫\_{A_i}|γ−φ_i|Δ ≤ ρ and Σ∫|1−ψ_i|Δ ≤ ρn.*

*Construction.* Let K be large, Λ_k = {K^k ≤ Δ < K^{k+1}} (k ≥ 0), D_k = K^k|Λ_k|; so ΣD_k ≤ 2. Let β_k = K^{3(l−k)/4} on Λ_l for l ≥ k+ν_0 and 0 elsewhere, B_k = β_k+iβ̃_k, q_{ik} = K(1_{A_i∩Λ_k}+i·(conjugate function)), and p_{ik} = q_{ik}^{1/2}(1+B_k)^{−1/2}. Both factors have arguments in [−π/4,π/4], so Re p_{ik} ≥ 0. Therefore w_{ik} = p_{ik}/(1+p_{ik}) lies in the disc with the diameter [0,1], i.e. |w|² ≤ Re w, and φ_{ik} = w², ψ_{ik} = (1−w)² satisfy |φ_{ik}|+|ψ_{ik}| ≤ 1. For a residue class c mod ν_0 let k run through the levels k ≡ c, k ≤ k_max, and let φ_i[c] = Σ_kφ_{ik}Π_{k'\<k}ψ_{ik'}, ψ_i[c] = Π_kψ_{ik}. Then |φ_i[c]|+|ψ_i[c]| ≤ 1. Put φ_i = γ(1−Π_c(1−φ_i[c])) and ψ_i = ν_0^{−1}Σ_cψ_i[c]. As |1−Π(1−x_c)| ≤ 2^{ν_0−1}Σ|x_c| for |x_c| ≤ 1, we get |φ_i|+|ψ_i| ≤ 1; and |γ−φ_i| ≤ |1−φ_i[c]| on the levels of class c.

*Estimates.* On A_i∩Λ_k, k ≡ c, k ≤ k_max: |1−φ_i[c]| ≤ 2|1−w_{ik}|+3Σ_{k'≠k, k'≡c}|w_{ik'}|.
1. There Re q_{ik} = K and β_k = 0, so |1−w_{ik}| ≤ 1/|p_{ik}| ≤ K^{−1/2}(1+|β̃_k|). By M. Riesz and Hölder ∫\_{Λ_k}|β̃_k|Δ ≤ C·K·D_k^{1/5}(Σ_{l≥k+ν_0}K^{−(l−k)/16}D_l)^{4/5}, and the sum over k is ≤ C·K·K^{−ν_0/20} = CK^{−1}. Total ≤ CK^{−1/2}.
2. |w_{ik'}| ≤ |p_{ik'}|, and ‖q_{ik'}‖\_2² ≤ 2K²|A_i∩Λ_{k'}|. Hölder's inequality over the disjoint sets A_i∩Λ_k (exponents 4, 4/3) gives, with j = |k−k'| ≥ ν_0, at most C·K^{1/2}·K^{1−j/4}D_{k'}^{1/4}D_k^{3/4} for k' > k. For k' < k, where |1+B_{k'}| ≥ K^{3j/4} on Λ_k, it gives at most C·K^{1/2}·K^{1−j/8}D_{k'}^{1/4}D_k^{3/4}. Total ≤ C·K^{1/2}·K^{−4}.
3. The levels k > k_max contribute at most ∫\_{Δ≥K^{k_max+1}}Δ, which tends to 0 as k_max → ∞.
4. |1−ψ_{ik'}| ≤ 2|w_{ik'}| and Σ_i|q_{ik'}|^{1/2} ≤ n^{3/4}(Σ_i|q_{ik'}|²)^{1/4}. The same computation, now for all pairs of levels, gives Σ_i∫|1−ψ_i|Δ ≤ C·K^{1/2}·K^{11}·n^{3/4}, independently of k_max.

Choose K, then n(ρ), then k_max (depending on Δ). ∎

**From the weight form to (B).** Let ∫Σf_i = 1, F = Σf_i, A_i = {f_i > 0}. For g' ≥ 0, t' ≥ 0 with ∫g'+t' = 1 let Θ_{g',t'}(φ,ψ) = n^{−1}∫Σ|1−ψ_i|g'+t'Σ∫f_i|γ−φ_i|. The weight form with Δ = 1+g'+t'F gives (φ,ψ) with Θ_{g',t'}(φ,ψ) ≤ 2ρ. Θ is convex and weak\* lower semicontinuous in (φ,ψ) on a convex weak\* compact set, and affine in (g',t'). By the minimax theorem one pair (φ,ψ) serves for all (g',t'). This is (B) with 2ρ. ∎

(Bourgain's proof is different, and his constant is another one. For the paper only the existence of a numerical γ matters.)

### 5.4 An independent proof of (W), with C_W = 1

Work in the upper half-plane ℂ_+. Let b(w) = (w−i)/(w+i), ε_n = 2^{−n²}, and for p ∈ ℝ let θ_p(w) = Π_{m≥1}b((w−p)/ε_m), a convergent Blaschke product. For fixed w ∈ ℂ_+ and n → ∞ through the odd numbers θ_p(p+ε_nw) → b(w): the factors with m < n tend to b(0) = −1 and those with m > n to 1, with errors ≤ 2|w|2^{−(n²−m²)} and ≤ 2·2^{−(m²−n²)}/Im w. Let 𝒰 be a free ultrafilter which contains the set of the odd numbers. V_pf(w) = lim_{n→𝒰}f(p+ε_nw) is a multiplicative contraction of H^∞(ℂ_+), and V_p(f∘θ_p) = f∘b for f ∈ H^∞(𝔻). With the functions F_j of Section 7.1 (2) put

U((f_j)) = Σ_jF_j·(f_j∘θ_{2^j}), Wf = ((V_{2^j}f)∘b^{−1})\_j.

At 2^i we have F_i → 1 and Σ_{j≠i}|F_j| → 0, so V_{2^i}U((f_j)) = f_i∘b, that is, WU = id on ℓ^∞(H^∞), with ‖U‖, ‖W‖ ≤ 1. So E := ℓ^∞(H^∞) is isometric to a complemented subspace of H^∞, and Pełczyński's method gives H^∞ ≅ E⊕Y ≅ E⊕E⊕Y ≅ E⊕H^∞ ≅ E. ∎

*By-product (O3).* UW is a projection of norm one in H^∞ whose range is isometric to ℓ^∞(H^∞). This range is ≅ H^∞ by (W), but not isometric to H^∞, because the algebra ℓ^∞(H^∞) has zero divisors (isometry theorem of 7.2). So "isomorphic" in Theorem A (i) cannot be replaced by "isometric".

### 5.5 Two small ones

*The isometry theorem quoted in 7.2.* Let T be a linear isometry of a uniform algebra 𝒜 onto ℬ, u = T1. T\* maps extreme points of the dual balls onto extreme points, so Tf(y) = u(y)f(x(y)) with |u(y)| = 1 on the Choquet boundary of ℬ. Hence u·T(fg) = Tf·Tg. As Tg = 1 for some g, u·T(g²) = 1; so u is invertible, and u^{−1}T is an isometric isomorphism of the algebras.

*The remark in l. 173.* Let X be an infinite-dimensional ℒ_∞-space which is complemented in H^∞. X\*\* is injective. H^∞ is a dual space, so X is complemented in X\*\*, hence injective, and X ≅ ℓ^∞ by (5.7).

## 6. The other sections, as a reader

* **Section 4.** The Levi forms, the Laplacian of the correction term, the absorption of the mixed terms and the exceptional points were recomputed. Lemma 4.4 and the transfer Lemma 4.5 are right, for H^∞ and for (H^∞)\*\*. The homogeneity and the oddness of N are used where they are stated. Remark 4.6 is right.
* **Section 5.** I followed the proof for a general algebra with property (R). No property of H^∞ is used that is not in the hypotheses of Theorem 5.1. The extremal function, (5.1)–(5.7), the partition of unity and Section 5.9 are right. The implication "uniform factorisation through X ⟹ X ≅ H^∞" uses Theorem B exactly in the form in which it is proved.
* **Corollary 2 and the appendix of the supplement** (`NOTE-NORM-CLOSE-TO-ONE-AND-DISC-ALGEBRA.md`). The statement there is: if X is (1+ε)-injective for every ε > 0 and X\*\* is 1-injective, then X is 1-injective. Both hypotheses hold in the second case of the proof (l. 847). I checked Steps 0–7: the coordinates from the atoms of X\* = L_1(μ), the disc inequalities (1) and (2), the ball lemma (3) for arbitrary families of balls of bounded radii, the face arguments (4)–(6), Zorn's lemma in Step 4, |u| = 1, the weak\* continuity of J, and the least upper bounds in Step 7. All are correct.
* **Section 6.** The constants (2C+2)ε, (4C+2)ε, (7C+4)ε, (3C+2)ε and ‖b‖ ≤ 6 in Proposition 6.2 are right; the measurable choice in Lemma 6.3, Lemma 6.4, Proposition 6.5 and the proof of (a)–(g) too. (e) ⟹ (f) ⟹ (g) and the statement on U² = I are correct.
* **Section 8.** All steps, the uniqueness and Remark 8.1 are right. Theorem D is used in no other proof, as l. 159 says.

## 7. Numerical tests (floating point; evidence only, no verdict rests on them)

The programs and their outputs are in `checks/paper-projections-of-norm-one-1/`.

* `test_lemma32.py`: estimate (3.4) at the level of v, k = 1, Q = 5, S = multiplication + weighted rotation + convolution. The mean deviations in (3.4) for (j,l) = (1,1), (2,2), (1,2), (2,1) are 0.0195, 0.0211, 0.0137, 0.0147 for L = 16, 0.0149, 0.0163, 0.0138, 0.0115 for L = 32 and 0.0141, 0.0154, 0.0115, 0.0110 for L = 64 around the predicted values u(0) = 1/4 for j = l (u is the symbol of the multiplication part) and 0 for j ≠ l. (Here Σ_s‖g_s−1_{I_s}‖\_2 ≈ 0.45 and Φ has only 3 to 5 elements, so only the order of magnitude has a meaning.)
* `test_sec7.py`: sup(Σ_{j≤30}|F_j|+|ψ_1⋯ψ_30|) = 1.0000 on 4·10⁵ points of the closed half-plane; the limits of Σa_jF_j at 2^i are a_i for i = 1, 3, 6, 10; sup(|1+z|²+|1−z|²) = 3.99995.
* `test_BW.py`: one level of the construction in 5.3: sup(|φ|+|ψ|) ≤ 1.000000; Σ∫\_{A_i}|1−φ_i| = 0.165 (N = 10²) and 0.0186 (N = 10⁴), where N is the factor in q; the mean of n^{−1}Σ|1−ψ_i| is 0.85, 0.59, 0.31 for n = 50, 400, 1600 (N = 10²). For 5.4: the largest error |θ_p(p+ε_nw)−b(w)| at four points is 0.27, 0.015, 0.00094 for n = 3, 5, 7.
* `test_B_levels.py`: the complete construction in 5.3 with four levels of the weight Δ and small parameters: sup(|φ_i|+|ψ_i|) ≤ 1.0000 in all runs. (The loss terms are small only for much larger K, N and n; no more is claimed.)

## 8. Sources

Read at the quoted places, in open copies:
* J. Bourgain, *H^∞ is a Grothendieck space*, Studia Math. 75 (1983), 193–216 (scan in the archive of the journal): pp. 193–194 (Theorem 1, Corollary 2, the conjecture; the quotation in l. 84 is literal), p. 203, pp. 210–213 (Lemma 10, γ_2 = 2^{−14}γ_1^{11}). (B) is quoted correctly.
* P. Wojtaszczyk, Studia Math. 65 (1979), 147–173 (scan in the archive of the journal): Corollary 1.6 (p. 152), Theorem 1.7 (p. 153), Theorem 4.3 (p. 168), Corollary 4.4 (p. 169), Corollary 4.7 and Section 5 (p. 170). Quoted correctly.
* P. F. X. Müller, arXiv:0911.0074v1 (31 October 2009), pp. 1–2: the factorisation through T or Id−T on ℓ^∞(H^p), 1 < p ≤ ∞, and the description of Bourgain's localisation method, with reference to [Bo83b]. Quoted correctly; for H^∞ one uses (W). Theorem B is not stated there.
* T. Kania and G. Lewicki, arXiv:2610.14121v2 (25 November 2026), Theorem A, p. 1: quoted correctly (I read the statement, not the proof; see the remark on Corollary 2 in Section 6).
* A. Acuaviva, arXiv:2609.17283v1 (15 September 2026), abstract, p. 1: supports the sentence in l. 95.
* X. Fu, K. Guo and D. Li, arXiv:2412.14808v4 (15 September 2025), Lemma 4.11, p. 22: quoted correctly.

Not verified: Bourgain, Israel J. Math. 45 (1983) [Bo83b] (I had no open copy; the paper, too, says that it was not read). For Bourgain, Acta Math. 152 (1984), Theorem 5.1 (quoted in l. 95), and for de Leeuw–Rudin–Wermer 1960 the open servers which I tried returned no PDF; the second one is replaced by the proof in 5.5. I did not look up the sources of the standard theorems (local reflexivity, Fan's minimax theorem, Pełczyński, Carathéodory).

## 9. Comparison with the public notes and their audits (read last)

State of the public repository: commit `09c1335a1f8f80f2e7ead400b8678655b166404e` (31 December 2026).

* `AUDIT-COMPLEMENTED-SUBSPACES-H-INFINITY-A.md` came to the same result for Theorem B, for another version of the proof. Lemma 3.1, the proof of Lemma 3.2, Case 2 of Lemma 3.3 and Step 3 in the paper are its Sections 5.1–5.3; the only change is that θ_ω comes from Carathéodory's theorem and not from an explicit formula. All its corrections (δ ≤ ε, C_1 ≥ 1, the list of conditions on ε_0, the missing line in Step 4) are in the paper.
* My derivations 5.1–5.4 are different from those in the reports. No finding of mine contradicts a report.
* L. 1129 (who audited what) agrees with the notes and reports, except for F1.

## 10. Readability and limits

The paper is readable for an expert. Section 3 is dense, but complete: I could check every line without the notes. The order of the choices is stated at the places where it matters, and the text says where weak\* continuity is not assumed. The most difficult point for a reader is the meaning of c(S); see O1. I found nothing that is superfluous; (U5) is used only in Section 5.9.

Limits: no formal (machine) verification; Sections 4, 5, 6, 8 were read as a reader and are the parts of other auditors; [Bo83b] and [Bo84] were not read; the proof in the preprint of Kania and Lewicki was not checked (only the proof in the supplement, for the case which is needed).
