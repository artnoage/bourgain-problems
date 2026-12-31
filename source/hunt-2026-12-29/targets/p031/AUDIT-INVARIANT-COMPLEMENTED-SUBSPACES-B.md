*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-INVARIANT-COMPLEMENTED-SUBSPACES.md`, Sections 1 and 6 to 9, with a second reading of Sections 4 and 5 and a comparison with the literature. It found no mathematical error in a proof. All findings F1 to F9 are carried out in the published version. The auditor has not seen two pieces of the published version, which were added later: the part "What is new" of Section 1 and the remark on the bidisc in Section 4. Because of them the published version claims less than this report (F1, F2, Section 3 (f)): for one factor and for the bidisc the theorem for invariant subspaces also follows from known theorems, and the result seems to be new only for products of three or more factors. The paper of Pigno and Smith that is named at the end of Section 6 was not read for the published version either. What the published version says about the paper of Kessler is quoted from a literature check by another AI agent. The programs are in `checks/audit-b`. sha256 of the original report: 977842b959800afb29254b734d84d9cd859cf0f326d371acab481e3c5337c406.*

# Audit B of "Subspaces ℓ_∞^k of proportional dimension in invariant complemented subspaces of ball and polydisc algebras": Sections 1 and 6 to 9, second reading of Sections 4 and 5

Object: the audited version of `NOTE-INVARIANT-COMPLEMENTED-SUBSPACES.md`, 30269 bytes, sha256 9cbb029a1bb9a5e7e151d3f06a297ad1060b7193d2bb6a9eb884b4996741c5de (checked).
I read Sections 1 and 6 to 9 line by line, and I made a complete second reading of Sections 4 and 5. I also read Sections 2 and 3, because Sections 5 to 7 use them.
I did not look at the author's working folder or at any other report.

## 1. Verdicts

| Item | Verdict |
|---|---|
| Theorem 1, both directions | VALID |
| Corollary 2 | VALID (but see F2: for one ball it follows from known results, and for the disc it is trivial) |
| Theorem 3 | VALID (but see F1: the case D = 0 with complemented E is a known theorem) |
| Proposition 4 | VALID WITH MINOR FIXES (the first sentence of (a) says more than is proved; (b) and (c) are correct) |
| Lemma 8, Lemma 9, Lemma 10, Lemma 11 | VALID, each |
| Proposition 12 | VALID |
| (5.1) to (5.4) and Steps 1 to 3 of Section 5 | VALID |
| Lemma 5, Lemma 6, Lemma 7 (read because they are used) | VALID, each |
| Section 8 (what is settled) | VALID WITH MINOR FIXES (F2, F4) |
| Section 9 (credits) | VALID WITH MINOR FIXES (F1, F5, F7) |
| **All of this together** | **VALID WITH MINOR FIXES** |

I found no mathematical error in any proof. The two findings that matter, F1 and F2, concern what is new. They must be corrected before the text is shown to a specialist, but they do not touch a proof.

## 2. Findings

**F1. A known theorem is not cited (Sections 1 and 9). Moderate.**
Theorem 3 with D = 0 and E M-complemented is contained in J. Bourgain, *A remark on finite-dimensional P_λ-spaces*, Studia Math. 72 (1982), 285–289, Theorem 1 (p. 285): a finite-dimensional P_λ-space E contains a subspace F with dim F = m > c^{-1} dim E and d(F, ℓ_∞^m) ≤ c, c = c(λ). An M-complemented finite-dimensional subspace of C(K) is a P_M-space, so no invariance is needed. The same proof gives the version with (1.1); see 4.2 below. Bourgain says himself that his Theorem 5.1 extends this result ([B1, p. 41], reference [12] there). Lemma 5 is, when dim E = n, a special case of the version with (1.1): take v = VV\*, where V is the operator with kernel T. Its method (disjoint pieces of the kernels, then a random selection) is that of the proof of his Proposition 4 (pp. 287–289).

Corrected text, after Theorem 3: "For D = 0 and M-complemented E this is not new. J. Bourgain, *A remark on finite-dimensional P_λ-spaces*, Studia Math. 72 (1982), 285–289, Theorem 1, proves it for all M-complemented finite-dimensional subspaces of spaces C(K), invariant or not, and his proof also gives the version with (1.1). The new part of Theorem 3 is D ≥ 1." The same reference belongs in Section 9, next to the remark on Lemma 5.

**F2. For one ball Corollary 2 is trivial or follows from known results, and the text does not say so (Sections 1 and 8). Moderate.**
Let d = 1 and let E be invariant and M-complemented. Then E = ⊕\_{k∈Λ} H_k and the multiplier 1_Λ has norm ≤ M on ℕ. The method of McGehee, Pigno and Smith gives |Λ| ≤ 2·4^{16M} (proof in 4.3). Hence:

* Disc: n = |Λ| ≤ 2·4^{16M}. Corollary 2 is trivial, a one-dimensional F is enough.
* Ball B_m, m ≥ 2: some H_k ⊂ E has dimension ≥ n/(2·4^{16M}). It is 2^{m−1}-complemented in C(S_m) (Ryll and Wojtaszczyk). So Corollary 2 follows from Bourgain's 1982 theorem.
* Ball B_2: E is even isomorphic to ℓ_∞^n with a constant that depends only on M, because the spaces H_k on B_2 are uniformly isomorphic to ℓ_∞^{k+1} (Bourgain 1989) and E is a sum of boundedly many of them. For m ≥ 3 the same would follow from a claim of L. Eriksson (2026, not refereed). I know this claim only from the sheet of Problem P077 of this collection.

So Corollary 2 is new only for products of at least two balls, in particular for 𝔻^d with d ≥ 2. The hypothesis (1.1) is much weaker, and with it Theorem 1 is not trivial for one ball either. For the disc, however, Theorem 1 is contained in the trace form of Bourgain's theorem (F8). The same method, together with Lemma 5, gives Theorem 3 for D = 1 and complemented E (4.3); I do not know a place in the literature where this is stated.

Corrected text for Section 8: "For one ball (d = 1) the hypothesis of Corollary 2 is very restrictive: by the method of McGehee, Pigno and Smith, E is a sum of at most 2·4^{16M} spaces H_k. For the disc the dimension of E is therefore bounded in terms of M and Corollary 2 is trivial. For B_m, m ≥ 2, it follows from this, from the uniform complementation of H_k in C(S_m) (Ryll–Wojtaszczyk) and from Bourgain's theorem on P_λ-spaces. The new cases of Corollary 2 are products of at least two balls, in particular 𝔻^d, d ≥ 2. Condition (1.1) is satisfied by many more spaces, also for d = 1. For the disc this case follows from Bourgain's proof of [B1, Theorem 5.1]."

**F3. First sentence of Proposition 4(a). Minor.**
"δ must depend on the number of variables" is more than the proof gives. Proved is δ(M,d)·d ≤ 2λ(M,d)² for the polydisc and δ(M,m)·m ≤ λ(M,m)² for the ball. A λ that grows like the square root of the number of variables is not excluded with a fixed δ. Corrected text: "(a) δ and λ cannot both be chosen independent of the number of variables."

**F4. Last item of Section 8. Minor.**
The examples are correct but they are all in the polydisc, and for d = 1 "many spaces" is misleading because of F2. Add for the ball: H_k is invariant and 1-complemented in A(B_m), and for m ≥ 2 its dimension C(k+m−1, m−1) is unbounded; so are sums of boundedly many H_k. Add for (1.1): the polynomials of degree ≤ N in A(B_m) satisfy it with M = 1 and τ = 1/(m+1). (Take the Fejér multiplier 1 − k/(N+1); its trace is C(N+m+1, m+1)/(N+1) ≥ n/(m+1).) This also works for the disc. Say also that "the dimensions are unbounded" refers to varying x and Γ.

**F5. Section 9, "which has no known analogue in several variables". Minor.**
This is a claim about the literature which the text does not support. Write "for which I know no analogue in several variables".

**F6. References for Proposition 4(b) and (c). Minor.**
(b) That polynomial spaces of degree ≤ N have distance of order log N from ℓ_∞^{N+1} is recorded in [B1, p. 30, Remark (2)]; cite it. (c) (7.1) is needed for complex scalars. This is the usual complex form of the Maurey–Pisier theorem; say so. If one starts from the real form, a selection as in Lemma 5 gives the complex form with a worse constant, so the implication does not depend on this.

**F7. Section 9, "I did not find a quantitative version for ℕ^d". Minor.**
The neighbouring quantitative results should be named. For measures on all of ℤ^d: B. Green and T. Sanders, arXiv:math/0611286v2, Theorem 1.2 (at most exp exp(C‖μ‖⁴) cosets), and with a better bound T. Sanders, arXiv:1610.07092v5, Theorem 12.3. For ℕ, that is d = 1: the bound in F2. For ℕ^d with d ≥ 2 I found none either. A uniform version of Kessler's theorem for ℕ^d would describe all spaces in Corollary 2 for the polydisc, as F2 does for d = 1.

**F8. Condition (1.1). Suggestion.**
(1.1) depends only on τ/M (replace Q by Q/M), so M = 1 may be assumed. By trace duality it says that the nuclear norm of the inclusion E → X is at least (τ/M)n. It is a natural condition: for every finite-dimensional subspace of C(K) it is equivalent, up to constants, to the conclusion (4.2 and Lemma 6).

The same holds for every finite-dimensional subspace of H^∞(𝔻), after three changes in the proof of [B1, Theorem 5.1]. By trace duality π_2(Q|\_E) ≥ τ√n, so the vectors φ_k ∈ E can be chosen with (Σ‖Qφ_k‖²)^{1/2} ≥ (τ√n/3)‖(Σ|φ_k|²)^{1/2}‖\_∞. Take x_k ∈ E\* of norm 1 with ⟨Qφ_k, x_k⟩ = ‖Qφ_k‖. Lift Q\*x_k instead of P\*x_k. The local reflexivity step at the beginning can be done without changing Q on E, so the trace is preserved. The rest of his proof is unchanged. For A(𝔻) compose Q with f → f(r·), r close to 1. So for the disc Theorem 1 holds without invariance, by Bourgain's proof.

**F9. Small additions. Suggestion.**
The converse (Lemma 6) also holds in Theorem 3. The averaging of projections is due to Rudin (Proc. Amer. Math. Soc. 13 (1962), 429–432; I read it in arXiv:2208.06467v1, Theorem 2.2.1). Two sentences in [B1] are closer to the result than the ICM sentence. Page 4: "At this time, we don't know of extensions to other natural spaces, such as the polydisc- and ball-algebra's or spaces defined by singular integrals." Page 45, Remark (4): "Natural candidates are the polydisc-algebra's, the ball-algebra's …". In Section 8, first item, "it characterizes the invariant subspaces" is a statement on families with uniform constants; say "with uniform constants". The letters d (blocks, distance), D (dimension, number of half-spaces) and ℓ (homomorphisms, sequence spaces) each have two meanings.

## 3. Answers to six groups of questions

**(a) Section 1.** Corollary 2 follows from Theorem 1 with τ = 1, since a projection onto E has trace n on E. The converse is Lemma 6 and is stated correctly with M = λ and τ = δ (automatically λ ≥ 1 and δ ≤ 1). It holds for every finite-dimensional subspace, invariant or not. The constants depend only on M, τ and the m_i. For naturality see F8: the obvious necessary condition turns out to be sufficient for invariant subspaces.

**(b) Theorem 3.** The proof works for every compact abelian G.
* Translations act continuously on C(G), so E is spanned by characters. No connectedness or metrizability is used. If Γ has torsion, the ℓ_i vanish on it, and nothing else changes.
* K̂ = μ̂·Πh_{I_i}∘ℓ_i holds on all of Γ, because h_I = 0 on (−∞,0). This is the point where the unknown values of μ̂ outside Γ_+ are removed, and it is correct.
* ‖K‖\_1 ≤ 3^D M, ‖K‖\_∞ ≤ Mn, ‖K‖\_2² ≥ (τ/2)²εn. K has real coefficients, so K(x^{-1}) is the complex conjugate of K(x).
* T(x,y) = K(xy^{-1}) is a finite sum of products, so it is measurable for the product σ-algebra and Fubini applies without metrizability.
* D = 0 is included (empty product, ε = τ/(2M), and K is the sum of q(γ)χ_γ). The proof gives this case. For complemented E it is known, see F1.

**(c) Proposition 4.**
* (a) k ≤ 2λ² is right for complex scalars. It is a cotype 2 argument, not a type 2 argument: Khintchine with 2^{-1/2} for real signs and complex coefficients, E|X+iY| ≥ |E|X| + iE|Y||, then Minkowski.
* (b) is right. It does not contradict Bourgain's theorem on B_2. On B_2 the invariant projection onto H_N has norm 2(N+1)/(N+2) ≤ 2, so the obstruction is absent. On 𝔻² the space is span{1, …, e^{iNs}} in C(𝕋), and the Lebesgue constant is the obstruction.
* (c) is right. 3 = 2+1 comes from Helly, and 18 = 2·3² from (a) with 3λ(3). Only the case M = 3 is used, and the argument works for every Banach space X in place of A(𝔻^d). See 4.4 for a second proof. That finite cotype of A(𝔻²)\* was unknown is said in Bourgain, *Some results on the bidisc algebra*, Astérisque 131 (1985), 279–298, p. 285; cite it there. I did not examine the present state of that question.

**(d) Does it prove too much?** No. The bounds of McGehee–Pigno–Smith type are consistent with Corollary 2 and make it trivial for the disc (F2). A Sidon set such as {2^k} spans ℓ_1^n, up to a constant, and there (1.1) fails for large n, in agreement with Proposition 4(a). This can be seen directly. For strictly decreasing powers of 2 and odd s ≥ 3 the sum a_1 − a_2 + … + a_s lies strictly between a_1/2 and a_1, so it is not a power of 2, and (4.1) and Lemma 8 with c = n^{−1/2} give τn ≤ Σq ≤ M√(en), that is n ≤ e(M/τ)². For 𝔻^d with d ≥ 2 the exponents on a + b = N give 1-complemented spaces of unbounded dimension that are not uniformly isomorphic to ℓ_∞^n, so Corollary 2 is not trivial there. The examples in Section 8 are right: if (x+Γ)∩ℕ^d were infinite, Dickson's lemma would give two different elements y ≤ y', and y'−y would be a nonzero element of Γ∩ℕ^d.

**(e) Fairness.** The quotation from [B2, p. 947] is exact, and the text says correctly that it is a programme. "Analogue in several variables for invariant subspaces" is formally right. A sceptical reader will object as follows. Invariance reduces everything to scalar multipliers. In one variable the invariant complemented case is trivial. For complemented invariant subspaces of A(𝔻^d) the projections were known qualitatively. The final step from a kernel to ℓ_∞^k is Bourgain's from 1982. What remains, and what I did not find elsewhere, is Proposition 12: a bounded multiplier on an intersection of half-spaces is large on a positive proportion of one dyadic box, with constants that depend only on M, τ and D. This gives uniform results for d ≥ 2 and for general (1.1). I suggest that the text says this in one sentence.

**(f) Literature.** See Section 6. In short: Theorem 3 is known for D = 0. I found no source for Theorem 1 with at least two blocks, for Theorem 3 with D ≥ 1, or for Proposition 12.

## 4. Second derivations

### 4.1 Localization for D = 1 without Erdős–Szekeres and without pigeonhole
This is the step I consider most critical. Notation of Section 4 with one homomorphism ℓ. Let φ have finite support S, |S| ≤ n, ‖φ‖\_\* ≤ B; let 𝒯 ⊂ {φ ≥ α}, |𝒯| ≥ ϑn. Let ε₀n be the largest number of elements of 𝒯 with ℓ in one member of 𝒟.

**Claim.** ε₀ ≥ αϑ² m^{−(m−1)/2}/(12B), where m = ⌈4eB²/α²⌉.

*Proof.* Choose t_1, …, t_m independently and uniformly in 𝒯 and order them as a_1, …, a_m with ℓ(a_1) ≥ … ≥ ℓ(a_m). Lemma 8 with c = m^{−1/2} applies. As |φ| ≤ B, (4.1) gives

α√m ≤ B√e + B Σ_{3≤s≤m, s odd} m^{−s/2} X_s,

where X_s is the number of j_1 < … < j_s with a_{j_1} − a_{j_2} + … + a_{j_s} ∈ S. Let N_s be the number of (γ_1,…,γ_s) ∈ 𝒯^s with ℓ(γ_1) ≥ … ≥ ℓ(γ_s) and σ := γ_1 − γ_2 + … + γ_s ∈ S. Then E X_s ≤ C(m,s) s! N_s/|𝒯|^s ≤ m^s N_s/|𝒯|^s.

By monotonicity ℓ(σ) ≤ ℓ(γ_1) and ℓ(γ_1) ≤ ℓ(σ) + ℓ(γ_2). So ℓ(σ) or ℓ(γ_2) lies in [ℓ(γ_1)/2, ℓ(γ_1)].
* In the first case σ ∈ S is given and ℓ(γ_1) ∈ [ℓ(σ), 2ℓ(σ)]. This interval meets at most two members of 𝒟, so there are at most 2ε₀n choices of γ_1, and then at most |𝒯|^{s−2} choices of the rest.
* In the second case γ_2 is given, there are at most 2ε₀n choices of γ_1, and |𝒯|^{s−2} choices of the rest; σ is then determined.

So N_s ≤ 4ε₀n²|𝒯|^{s−2} and E X_s ≤ 4ε₀ m^s/ϑ². Since Σ_{s odd ≤ m} m^{s/2} ≤ (3/2) m^{m/2} and B√e ≤ α√m/2, we get α√m/2 ≤ 6Bε₀ϑ^{−2}m^{m/2}. ∎

*Remark.* For D ≥ 2 the same expectation, with the monotone subsequence of length m taken from J random elements by Erdős–Szekeres and with the count of Lemma 10, merges Lemmas 9 and 10 and gives Proposition 12 again.

### 4.2 A replacement for Lemma 5
**Proposition T.** Let K be compact, E ⊂ C(K), dim E = n, v: C(K) → E, ‖v‖ ≤ M and |tr(v|\_E)| ≥ τn, with M ≥ 1 and 0 < τ ≤ 1. Then E contains F with dim F ≥ τ⁴n/(2592M⁴) and d(F, ℓ_∞^{dim F}) ≤ 36M²/τ².

*Proof (Bourgain 1982, with the projection replaced by v).*
1. Trace duality gives τn ≤ √n·π_2(v), so π_2(v) ≥ τ√n. By Tomczak-Jaegermann's theorem (Lemma 1 there) n vectors suffice up to a factor 2. So there are g_1,…,g_n ∈ C(K) with (Σ‖vg_j‖²)^{1/2} ≥ (τ√n/3)‖(Σ|g_j|²)^{1/2}‖\_∞ > 0.
2. Take e_j ∈ E\*, ‖e_j‖ = 1, e_j(vg_j) = ‖vg_j‖, and μ_j = v\*e_j, ρ = Σ|μ_j|, f_j = dμ_j/dρ. Then ‖f_j‖\_{L¹(ρ)} ≤ M. With a_j proportional to ‖vg_j‖ and Σa_j² = 1, τ√n/3 ≤ ∫(Σa_j²|f_j|²)^{1/2}dρ ≤ (M∫max_j|f_j|dρ)^{1/2}. So ∫max_j|f_j|dρ ≥ τ²n/(9M).
3. Hence there are disjoint Borel sets A_j such that ∫\_{A_j}|f_j|dρ ≥ κ := τ²/(18M) for all j in a set J with |J| ≥ τ²n/(18M²).
4. Let ω_j be 1_{A_j} times the conjugate sign of f_j, and x_j = v\*\*ω_j ∈ E. Then e_j(x_j) ≥ κ, Σ_l|e_j(x_l)| ≤ M and ‖Σc_lx_l‖ ≤ M max|c_l|.
5. The random selection of Lemma 5 (with p = κ/(4M)) gives R' ⊂ J with |R'| ≥ (κ/(8M))|J| and (κ/2)max|c_l| ≤ ‖Σ_{l∈R'}c_lx_l‖ ≤ M max|c_l|. ∎

*Use.* In Theorem 3 let v be convolution with K\*K: ‖v‖ ≤ (3^D M)² and tr(v|\_E) = ‖K‖\_2² ≥ (τ/2)²εn. In Theorem 1 let V be the operator on C(Σ) with kernel T, and v = V²: ‖v‖ ≤ B², tr(v|\_E) = Σq²ψ²w ≥ ηn. So both theorems follow from Proposition 12 and Proposition T. In words: localization turns (1.1) relative to C_{Γ_+}(G) into (1.1) relative to C(G). Together, 4.1 and 4.2 are a second proof of Theorem 3 for D = 1 and all τ. It shares only the reduction to multipliers, Lemma 8, Lemma 11 and the random selection with the text.

### 4.3 Theorem 3 for D = 1 and complemented E, by the method of McGehee, Pigno and Smith
Let μ̂ = 1_Λ on Γ_+ = {ℓ ≥ 0}, ‖μ‖ ≤ M, |Λ| = n, and let s be the largest number of elements of Λ on one level {ℓ = v}.

**Claim.** n < (5/3)·4^{32M}·s. If all levels have at most one element, then n ≤ 2·4^{16M}.

*Proof.* Going down from the largest value of ℓ, cut Λ into consecutive unions of whole levels S_0, S_1, …, S_{J−1} with 4^j s ≤ |S_j| < 2·4^j s and a rest S_J with fewer than 4^J s elements. Put f_j = (2·4^j s)^{−1}Σ_{γ∈S_j}χ_γ, so |f_j| ≤ 1 and ‖f_j‖\_2 ≤ (2·4^j s)^{−1/2}. Let g_j ≥ 0 be a trigonometric polynomial uniformly close to |f_j| with ‖g_j‖\_2 ≤ ‖f_j‖\_2 (Fejér). Let h_j be the trigonometric polynomial with spectrum in {ℓ ≥ 0} and Re h_j = g_j; ‖h_j‖\_2 ≤ √2‖g_j‖\_2. Put a = 1/4 and

F = Σ_{j<J} f_j E_j, E_j = exp(−aΣ_{j<l<J}h_l).

* Since x ≤ (1−e^{−ax})/(1−e^{−a}) on [0,1], the sum telescopes and ‖F‖\_∞ ≤ 8.
* F has its spectrum in {ℓ ≥ 0}, and F̂ = 0 on S_J.
* Let γ ∈ S_j. Only the terms i ≥ j contribute to F̂(γ). As |e^{−z}−1| ≤ |z| for Re z ≥ 0, the terms f_i(E_i−1), i ≥ j, contribute at most a√2Σ_{i≥j}(2·4^i s)^{−1} = (4√2/3)a(2·4^j s)^{−1} < ½(2·4^j s)^{−1}. So Re F̂(γ) ≥ 4^{−j}/(4s).

Hence J/4 ≤ Re Σ_{γ∈Λ}F̂(γ) = Re∫F(x^{-1})dμ(x) ≤ 8M, J ≤ 32M, and n < (5/3)4^J s. If all levels have at most one element, take |S_j| = 4^j and f_j = 4^{−j}Σχ_γ; then J ≤ 16M and n < (4/3)4^J. ∎

*Consequence.* Some level Λ_v has at least (3/5)4^{−32M}n elements. The indicator function of {ℓ = v} is the transform of a measure of norm 1, so K = Σ_{Λ_v}χ_γ has ‖K‖\_1 ≤ M, and Lemma 5 with n := |Λ_v|, B = M, η = 1 finishes the proof. For D ≥ 2 this method does not apply directly, because h_j can be chosen with spectrum in one of the half-spaces {ℓ_i ≥ 0}, but not in all of them. There I know no substitute for the alternating sums of the text.

### 4.4 Proposition 4(c) without the bidual
Let y_1,…,y_N be as in (7.1) and Rx = (y_j(x))\_j, R: X → ℓ_1^N. Then R\*c = Σc_jy_j, so ‖R‖ ≤ 1 and ‖R\*c‖ ≥ ½max|c_j|. By separation, the image of the ball of radius 2+ε contains the unit ball of ℓ_1^N. Choose x_i with Rx_i = e_i, ‖x_i‖ ≤ 3, and We_i = x_i. Then RW = id, W(ℓ_1^N) is 3-complemented and 3-isomorphic to ℓ_1^N, and (a) gives δ(3)N ≤ 18λ(3)². ∎

## 5. What was checked line by line

* **Order of the constants.** m depends on B, α; J on m, D; c_1 = 2^{−J}; ϑ' on c_1, ϑ, m; ε by D steps with B = 3^{i−1}B_0; c_m, C_m on m only; B = MΠC_{m_i}, η = (τ/2)²Πc_{m_i}²·ε; δ = η³/(2048B⁶), λ = 16B²/η. Nothing is used before it is chosen. Nothing depends on n, E, Q, G or the ℓ_i.
* **Lemma 8.** Signs, (4.2) in both monotone cases, norm bound. **Lemma 9.** Repeated frequencies do no harm, because all terms with s ≥ 3 that miss S have φ = 0. I does not depend on the tuple by pigeonhole. **Lemma 10.** Both cases of the pair count; 𝒯 ⊂ S; ℓ_i(a) = 0; at most 2+2log_2 r dyadic intervals. **Lemma 11.** h_I on both cases; the measure is the image of e^{ict}dκ_ρ(t). **Proposition 12.** The norm grows by a factor 3 per step, and φ_i = φ on 𝒯_{i−1}.
* **Section 5.** #{φ ≥ τ/2} ≥ τn/(2M); b_j is an integer because at least one a exists; (5.1); the ratio formula and both bounds in (5.2), including A = 0; (5.3); (5.4); hypotheses (i) to (iv) with B ≥ 1 and η ≤ 1.
* **Lemma 5.** The Bernoulli inequality is used only when N ≥ 2, and then 2B²/(ηn) ≤ 1/2. A second proof chooses θ_1, θ_2, … one after another: the symmetry in (i) shows that the average over z of ∫\_{U_z∖V}|T(z,ζ)|dσ(ζ) is at least β(1−σ(V)). Then every θ_k is good and the set 𝒦 is not needed.
* **Lemma 7.** Q is used only on polynomials, so no weak\* continuity is needed for H^∞(Ω).
* **Hidden assumptions.** I found none.

**Numerical checks (not proof).** Exact arithmetic: Lemma 8 (coefficient identity and frequencies in 400 random cases), Lemma 11, (5.2) and (5.3) for m ≤ 4 and A ≤ 15, the moments 1/N_k. Exact counting: the counts in Lemma 10 and 4.1 for 300 random sets, no violation. Floating point: the construction of Lemma 5 for E_N in 𝔻² (N = 15, 40, 100) and 𝔻³ (N = 6, 9), distances about 2; ∫|K_k|dσ ≤ 2^{m−1} for m ≤ 4; the test function of 4.3 on 𝕋 and, with several elements on a level, on 𝕋²; the lacunary example in (d); the Lebesgue constants divided by log(N+1), at least 0.51 for N ≤ 10⁴.

## 6. Literature

**Read at the place cited**
* [B2], ICM 1983, vol. 2, p. 947: the quotation is exact.
* [B1], Acta Math. 152 (1984): Theorem 5.1 (p. 40), Lemma 5.2 (pp. 40–41, quoted there from earlier work), Theorem 0.4, pp. 4, 30, 41, 45. The text describes them correctly.
* Bourgain, Studia Math. 72 (1982), 285–289: see F1. ([B1] gives wrong page numbers for it.)
* Wojciechowski, Studia Math. 100 (1991): (31)–(32), p. 163, "Rudin-Shapiro construction". Correctly credited. The paper also uses the McGehee–Pigno–Smith inequality.
* Wojciechowski, Studia Math. 104 (1993), Theorem 7, p. 192: the invariant projections on A(𝔻^d) are given by the coset ring; he calls this known and refers to Kessler. Correctly credited. Qualitative only.
* Wojtaszczyk, Studia Math. 84 (1986), 97–104, Theorem 2 and the remark on p. 102: the homogeneous polynomials of degree N on the ball embed almost isometrically into ℓ_∞^k with k proportional to the dimension. No subspaces ℓ_∞^k are produced.
* Defant, Galicer, Mansilla, Mastyło, Muro, arXiv:2208.06467v1 (2022): Rudin's averaging (Theorem 2.2.1); the projection constant of span{χ_γ : γ ∈ Λ} is ‖Σ_Λχ_γ‖\_1 (Theorem 2.3.1); the Ryll–Wojtaszczyk formula with the bound 2^{n−1} (Corollary 3.4.1); on p. 33 the statement of Bourgain's 1989 theorem for B_2.
* Green, Sanders, arXiv:math/0611286v2 (2007), Theorem 1.2, and Sanders, arXiv:1610.07092v5 (2020), Theorem 12.3: quantitative idempotent theorems on all of Γ, no half-spaces.
* Pisier, Séminaire 1977–78, exposé 14, Théorème 2: if C_Λ has cotype 2, then Λ is a Sidon set. Not quantitative in the dimension.
* Pigno, Math. Scand. 41 (1977), 153–158, Theorem 2: an analogue of Kessler's theorem for one half-space given by a one-to-one homomorphism. The transform may also be unknown on a Sidon set. Qualitative.
* Pigno, Smith, Ark. Mat. 20 (1982), 271–274, Theorem P': a Littlewood–Paley inequality for analytic measures. This is not Proposition 12: there the transform vanishes outside the half-space, here it is unknown there.
* Bourgain, Ann. Inst. Fourier 35 (1985), 137–148: characterizations of Sidon sets; no complemented subspaces and no half-spaces.
* Bourgain, Astérisque 131 (1985), 279–298: Fourier coefficients in A(𝔻²), the dual spaces A(𝔻^d)\*, and A(𝔻²) is not isomorphic to A(𝔻³). Nothing on finite-dimensional complemented subspaces of A(𝔻^d).

**Known to me only through others**
* Bourgain, Milman, C. R. Acad. Sci. Paris 300 (1985), 263–266: if C_Λ has finite cotype, then Λ is a Sidon set (as quoted in arXiv:0912.3133v1, p. 1). In this form it gives some ℓ_∞^k, but not k proportional to the dimension.
* Bourgain, Israel J. Math. 68 (1989): the statement for B_2, from arXiv:2208.06467v1 and from the quotation on the sheet of Problem P077 of this collection. The IHES preprint is access-protected.
* The claim of L. Eriksson for B_m, m ≥ 3: from the same sheet.
* McGehee, Pigno, Smith, Ann. of Math. 113 (1981), 613–618, and Konyagin: the statement, from Green–Sanders. The proof in 4.3 is complete in itself.

**Not accessible to me, not read**
* Kessler, Bull. Amer. Math. Soc. 73 (1967), 258–260: AMS and Project Euclid put a check against automated access in front of the paper. I did not go around it. What the text says about Kessler agrees with Wojciechowski 1993 and Pigno 1977, which I read.
* Pigno, Smith, *Semi-idempotent and semi-strongly continuous measures*, J. Funct. Anal. 44 (1981), 138–162: the publisher's page asks for a captcha. By its title it is close to the last part of Section 9; the author should look at it.
* Pełczyński, CBMS 30; Kwapień–Pełczyński, Math. Nachr. 94 (1980); Bourgain, Lecture Notes in Math. 1153 (1985), 96–127. I cannot exclude that the last two contain further statements for D = 0. They would only strengthen F1.

Searches in arXiv, Crossref and (in part) OpenAlex for semi-idempotent measures and for finite-dimensional invariant complemented subspaces of polydisc or ball algebras gave nothing like Theorem 1, Theorem 3 with D ≥ 1, or Proposition 12. This is not a proof of novelty.
