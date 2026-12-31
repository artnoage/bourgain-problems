*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The objects are the audited versions of `NOTE-EQUIVALENT-FORM-W-STAR-PROJECTIONS.md` and `NOTE-ROTATION-INVARIANT-SUBSPACES.md`. Its findings F1 to F7 are carried out in the published versions. sha256 of the original report: d32edf891fe59a472b203e38305dd61ded9e23711773efd2018d7e2d3de49611.*

# Audit 5 of 5: second supplement [S] and fourth supplement [R] to the third note (P021)

Objects: the audited versions of [S] = `NOTE-EQUIVALENT-FORM-W-STAR-PROJECTIONS.md` (sha256 fed2ada18682b60d…) and of [R] = `NOTE-ROTATION-INVARIANT-SUBSPACES.md` (sha256 09770d5c8e310c31…). [I], [II], [III] are the three notes, as in the texts. I also read the introduction and Section 0 of [III], and the passages of [I], [II], [III] that [S] and [R] quote.

## 1. Verdict

**My part as a whole: VALID WITH MINOR FIXES.** The same verdict holds for [S] and for [R] separately.

- I re-derived every proof in both texts line by line. I found no gap and no mathematical error. No proof has to be changed.
- The fixes are credits, one missing hypothesis in a comment, and one title that says too much.
- The most important fix is a credit. [R] lists Proposition 1.1 under "What is new". Its main statement, L^1/H^1_0 ≅ l^1(L^1/H^1_0), is a theorem of Wojtaszczyk from 1979 (finding F1).
- Neither text claims to prove Bourgain's conjecture or (G1) in general. Both say clearly that these remain open.

## 2. Findings

### F1. [R], Proposition 1.1: known, except for the explicit form of U

*Place:* introduction, "What is new", last bullet; Section 5, third bullet.  
*Seriousness:* minor for the mathematics, because the proof is correct. The credit must be corrected before publication.

[R] says that Proposition 1.1 "may be known", because it was not checked whether Wojtaszczyk's isomorphism is w\*-continuous. The answer is in the paper which [R] cites for (W), P. Wojtaszczyk, Studia Math. 65 (1979), 147–173:

- P. 170: the projections he works with are not w\*-continuous, and this is "the main difficulty" for the problems that follow.
- P. 171, Problem 5.1: is L_1/H_1^0 isomorphic to its sum in the sense of l_1?
- P. 172, "Added in proof", (b): positive solutions of Problems 5.1 and 5.2 "have been obtained by the author, Decompositions of H_p spaces, Duke Math. J. (September 1979)".

By duality, a positive answer to Problem 5.1 says that H^∞ is w\*-isomorphic to l^∞(H^∞). This gives w\*-continuous U and V with VU = id. So only the form (1.1) of U goes beyond the known theorem.

Even this form is in the Studia paper. The embedding (g_n) ↦ Σf_n·(g_n∘r_n) in the proof of Proposition 1.5 (pp. 151–152) has Σ|f_n| ≤ 2, and g_n∘r_n = G_n∘h_n with G_n ∈ H^∞ and h_n a product of automorphisms of the disc, hence inner (Lemma 1.1 and Proposition 1.2, pp. 149–150). What the Studia paper does not have is a w\*-continuous left inverse of this embedding.

I read these pages in the scan. The Duke paper (vol. 46, pp. 635–644) is not openly available, and I have not read it. Bourgain, Acta Math. 152, p. 22, Proposition 2.10, refers to both papers of Wojtaszczyk for H^∞ ≅ l^∞(H^∞) and for the positive answer to Problem 5.2.

*Corrected text.* Delete the last bullet of "What is new" and add to "What is known":

> *Proposition 1.1.* That L^1/H^1_0 ≅ l^1(L^1/H^1_0), in other words that H^∞ is w\*-isomorphic to l^∞(H^∞), is due to P. Wojtaszczyk. It is Problem 5.1 in Studia Math. 65 (1979), p. 171, and its positive solution is announced there in "Added in proof", p. 172, with reference to *Decompositions of H_p spaces*, Duke Math. J. 46 (1979), 635–644 (not read by us). We give a short direct proof, because the explicit form (1.1) of U is used in Sections 2.6 and 2.10.

Section 5, third bullet:

> (W) is due to P. Wojtaszczyk, Studia Math. 65 (1979), Corollary 1.6 and Theorem 1.7. The projections in his proof are not w\*-continuous (p. 170). The w\*-version is also his (see the introduction). The embedding in the proof of his Proposition 1.5, pp. 151–152, has the form (1.1); our proof adds a w\*-continuous left inverse V.

### F2. [R], title: too broad

*Seriousness:* minor. The title says that the construction "gives no counterexample for H^∞". Theorem S proves this only for symmetric convolution semigroups on T. The body states the restriction correctly everywhere (introduction; Section 4, items 1 and 4). So do [S], Section 0, and [III].

*Corrected text:* "Fourth supplement to the third note: rotation-invariant spaces; for symmetric convolution semigroups on T the construction of the counterexamples for L_1 gives no counterexample for H^∞".

### F3. [S], Section 3, Step 1, sentence in parentheses: a hypothesis is missing

*Seriousness:* minor. This is a comment, and the proof of Theorem H does not use it.

The sentence says that Bourgain states two facts for every F with the bounded approximation property: every operator H^∞ → F is p-summing for some p < ∞, and it factors through L^∞. In both places he also assumes finite cotype. P. 22 extends Corollary 2.8, which has this hypothesis, and p. 46 speaks of a space "with cotype property". Without it both statements are false:

- *p-summing.* Let q : H^∞ → l^∞ be the restriction to an interpolating sequence. Let D : l^∞ → c_0 multiply the n-th block, of length 2^{n²}, by 1/n. Then Dq is not p-summing for any p < ∞, because q has a bounded linear right inverse and π_p(id of l^∞\_m) ≥ m^{1/p}.
- *Factorisation.* Let N_i = 2^{i²} as in Proposition I. The operator f ↦ (i^{−1}F_{N_i}f)\_i from H^∞ into (Σ_iA_{N_i})\_{c_0} does not factor through L^∞, by Lemma 4.1.

*Corrected text:* "(For a single space F with the bounded approximation property in which c_0 is not finitely representable, Bourgain states, loc. cit., p. 22, after Corollary 2.11, that every operator H^∞ → F is p-summing for some p < ∞, and on p. 46 that it factors through L^∞.)"

### F4. [R], Section 5, first bullet: wrong description of Acuaviva's copy of l^2

*Seriousness:* minor. The text credits him with "the idea to look for l^2 in the span of the characters with the frequencies 2^j (p. 10 …)". There are no frequencies 2^j in his paper. He uses the coordinate functions r_j(x) = x_j on {−1,1}^ℕ.

*Corrected text:* "… and so is the idea to look for l^2 in the span of a sequence of characters on which ψ is constant (p. 10; there these are the coordinate functions on {−1,1}^ℕ, and Khintchine's inequality is used; here they are the functions z^{2^j}, and Fournier's construction is used)".

### F5. [R], Theorem S (d) and Proposition 2.6: the choice of the weights is his

*Seriousness:* minor (credit). The text credits the idea of the proof of (d) to his Lemma 4.1, but it does not say that the functions ψ are modelled on his.

- The weights (log(l+2))^{1/2} are his λ_j = (log(j+1))^{1/2} (p. 8), with the index shifted by one.
- The averages Q_s, s = 2^r, with the threshold s^{−1/4} correspond to his Z_r with the threshold 2^{−r/4} (Lemma 4.1, p. 8).
- The function ψ of Proposition 2.6 corresponds to his choice λ_j = 1 (p. 9).

*Text to add to Section 5, first bullet:* "The weights in (d) and in Proposition 2.6 are his (λ_j = (log(j+1))^{1/2}, p. 8, and λ_j = 1, p. 9). New in the proof of (d) is the estimate (2.11), which replaces the independence of his coordinate functions."

### F6. [R], Section 5: Fournier's paper can be cited exactly

*Seriousness:* minor. [R] says that only an extract was read. An open copy exists, and the credit is right.

*Corrected text:* "J. J. F. Fournier, *An interpolation problem for coefficients of H^∞ functions*, Proc. Amer. Math. Soc. 42 (1974), 402–408, identity (1), p. 402, and the proof of the Theorem, pp. 403–405. He applies the recursion directly if n_{k+1} > 2n_k; a sequence like n_k = 2^k he first splits into subsequences. The argument on the frequencies in (iv) shows that this is not necessary for 2^k."

### F7. Optional remarks

1. [R], "What is known", third bullet. For ψ(n) = |n|^α and ψ(n) = log(1+n²), X^ψ is isomorphic to one of Lusky's weighted spaces. So his Theorem 1.1 also gives the type of X^ψ in these two cases (Section 5.4 below). One sentence could say this.
2. [R], Corollary. On pp. 2–3 Acuaviva announces continuum many pairwise non-isomorphic complemented subspaces of L_1[0,1]. This could be mentioned next to "at least five".
3. [R], Section 5. On p. 2 he names antecedents of his examples (Rosenthal; Costé and Uhl; Schachermayer). They could be named here too.
4. [III], end of Section 0: "this is the H^∞-analogue of Acuaviva's counterexamples" could read "an H^∞-analogue", because his semigroups live on {−1,1}^ℕ.

## 3. Verdict for each statement

### [S], second supplement

| Statement | Verdict | What I checked in particular |
|---|---|---|
| Lemma 1.1 | VALID | Q_N² = Q_N from b(t)²+b(4−t)² = 1; A_N ⊂ E_N ⊂ A_{3N}; uniform bound by Poisson summation; b(t)b(4−t)1_{[1,3]} is smooth for every admissible b; w\*-continuity; Q'\_Nφ → φ |
| Lemma 1.2 | VALID | [III, Prop. 4.2] needs only uniformly bounded preadjoints that converge strongly |
| Theorem F (a) | VALID | both embeddings; decomposition method; 𝔼_\* is a separable dual; credit to Wojtaszczyk correct |
| Theorem F (b) | VALID | both inclusions; [III, Remark 4.4] re-derived |
| Theorem F (c) | VALID | order of the choices (N, then M, then i ≠ j; then n_j); b_1 becomes w\*-continuous without a change on ran a_1; δ = 1/(8C‖p‖) gives ‖ℬ𝒜−id‖ ≤ ½; decomposition method for the preduals |
| Lemma 2.1 | VALID | reduction to σ-finite μ; Fubini; dominated convergence; Lebesgue points |
| Theorem G | VALID | both directions; the three cases are exhaustive; measurability of the two sets; the last statement excludes l^∞ and finite dimension, which the direction "conjecture ⇒ (G1)" needs |
| Remark 2.2 | VALID | average over the rotations; the spectrum is bounded below, as the theorem of McGehee, Pigno and Smith requires |
| Theorem H (a), (b) | VALID | constants uniform in t through the l_r-sum; (U); C = 8C_1λ; Step 2 is applied to 𝔼'a in (b), where ba = id is not needed |
| Lemma 4.1 | VALID | average over the rotations is the convolution with g_N; Hardy's inequality |
| Proposition I | VALID | T is a norm limit of finite-rank operators; i against i²·log 2 |

### [R], fourth supplement

| Statement | Verdict | What I checked in particular |
|---|---|---|
| Proposition 1.1 | VALID WITH MINOR FIXES | the proof is correct (‖Δ'‖ ≤ 2ε, diagonal ≥ ¾, Neumann series, w\*-continuity); only the credit has to change (F1) |
| Lemma 1.2 | VALID | positive lower density; Wiener's theorem |
| Section 2.1 (P_ψ) | VALID | the two resolvent identities; (2.1); (2.2) in all four cases; KJ = id; P² = P; w\*-continuity of P, K and P_ψ |
| Lemma 2.1 | VALID | δ = 1/(8k²) is chosen before N_0 and N; the cases M < 2 and M ≥ 2; the constant 6 does not depend on k |
| Lemma 2.2 | VALID | C_1 = (3k_0/δ_0)²; the limit function φ; ν_c(T) ≥ 1/C_1; the exponent ε in (2.5) |
| Lemma 2.3 | VALID | all five steps; C does not depend on i, j, u, R; u_0 is chosen before j_0 |
| Theorem S (a) | VALID | (2.4) ⟺ (L); exactly one of (C), (L) holds |
| Theorem S (b) | VALID | r_s = (t/s)r_t+(1−t/s)r_t∗r_s; the five equivalences; the variation argument for the Radon–Nikodým property; Schur property in both directions |
| Lemma 2.4 | VALID | 2e^{−t}+t ≤ 2 on [0,1]; choice of the signs |
| Theorem S (c) | VALID | ‖f_n‖\_2 → 0; ‖y_n‖\_2 → 0; λ_b ≪ m; images under inner functions |
| Theorem S (d) | VALID | ψ(n) ≥ λ_{s+1}; (2.11); the variance; Borel–Cantelli for m and for every μ_u |
| Corollary | VALID | Section 4.1 below |
| Section 2.9 | VALID | the three cases exclude each other and are exhaustive; all examples, also ψ = Σ_jR_j^{1/2}min(1,\|n\|/R_j) and bounded ψ |
| Remark 2.5 | VALID | both halves |
| Proposition 2.6 | VALID | (i) induction over the cosets, ρ² = p−1; (ii); (iii); (iv) frequencies with at least three terms are not powers of 2 |
| Proposition M | VALID | Steps 1 to 5; the hypothesis of [I, Lemma 5.1] is satisfied |
| Remark 3.1 | VALID | the averaging in l^∞(H^∞); small errors are allowed in [I, Theorem 1] |
| Comments (1)–(3), Section 4 | VALID | the inner function in Comment (1); item 5 of Section 4 |

The numbered statements of [I], [II] and [III] are quoted correctly and used within their hypotheses.

## 4. Further points

### 4.1 The five spaces

Let Z be the space of the corollary and Z_0 the space of Proposition 2.6. All five spaces are infinite-dimensional and complemented in L^1/H^1_0. All 10 pairs are right:

| Pairs | Why the spaces are not isomorphic |
|---|---|
| l^1 with 𝔼_\*, Z, Z_0, L^1/H^1_0 (4 pairs) | the duals are l^∞ and H^∞ |
| 𝔼_\* with Z, Z_0, L^1/H^1_0 (3 pairs) | of these four, only 𝔼_\* has the Radon–Nikodým property |
| Z with Z_0, L^1/H^1_0 (2 pairs) | Z has the Schur property, the other two do not |
| Z_0 with L^1/H^1_0 (1 pair) | Z_0 has no complemented subspace isomorphic to L^1/H^1_0 (Proposition 2.6) |

The duals of 𝔼_\*, Z, Z_0 and L^1/H^1_0 are ≅ H^∞.

### 4.2 Acuaviva's paper

I read arXiv:2609.17283v1 completely (12 pages).

- *Credit.* It is complete except for F4 and F5. All page and number references in [S] and [R] are correct. The sentence "The construction is Acuaviva's" is exact (Section 5.5 below).
- *Restriction.* "Gives no counterexample for H^∞" is stated only for the treated family everywhere except in the title of [R] (F2).
- *Difference to his Theorem B.* He excludes all copies of L_1. Proposition 2.6 excludes only complemented copies of L^1/H^1_0. [R] says so.
- His paper is a preprint. I did not check the theorems of Costé, Enflo–Starbird and Liu that it uses. The proofs in [R] do not depend on them.

### 4.3 Claims that are too strong, and credits

- *Too strong:* only the title of [R] (F2) and the comment in [S] (F3).
- *Wojtaszczyk:* correct for (W) and for Theorem F (a); not for Proposition 1.1 (F1).
- *Lusky:* correct (Theorem 1.1 and the remark on (ΣH_n)\_∞, both on p. 21).
- *Lewis and Stegall:* the theorem is quoted as in Acuaviva, p. 2, and [R] says that it is quoted after him. I did not see the original.
- *Kalton* (Theorem 5.5, p. 372; Theorem 7.5, pp. 379–380) and *Bourgain* (Acta Math. 152; pp. 3, 20, 30): correct. For pp. 22 and 46 see F3.

## 5. Second derivations

I consider Section 2.4 of [R], the implication (L) ⇒ X^ψ ≅ l^∞, the most critical step. Section 5.1 proves it again in a different way.

### 5.1 Section 2.4: Steps 3, 4 and 5 replaced by a compactness argument

Assume (2.4). I use only Steps 1 and 2 of the proof in [R].

**Claim.** There are c > 0 and j_0 such that ‖(id−S_i)f‖ ≥ c‖f‖ whenever j ≥ j_0, 2^i ≤ ω_j < 2^{i+1}, and f is a trigonometric polynomial with frequencies in 2^{j−1} ≤ |n| ≤ 2^{j+1}. (We take j_0 so large that ω_{j_0} ≥ 2; then i ≥ 1.)

*Proof.* Otherwise there are j_ν → ∞, numbers i_ν with 2^{i_ν} ≤ ω_{j_ν} < 2^{i_ν+1}, and such polynomials f_ν with ‖f_ν‖ = f_ν(1) = 1 and ‖(id−S_{i_ν})f_ν‖ → 0. (Rotate and multiply by a constant.)

1. Let F_ν(x) = f_ν(exp(ix2^{−j_ν})), x ∈ ℝ. By Bernstein's inequality |F_ν'| ≤ 2. So a subsequence converges locally uniformly to a function F with |F| ≤ 1, F(0) = 1 and spectrum in K = {½ ≤ |ξ| ≤ 2}.
2. Let ψ_ν(ξ) = ψ(2^{j_ν}ξ)/ω_{j_ν} for ξ ∈ 2^{−j_ν}ℤ. By (0.2) and (2.5), |√ψ_ν(ξ)−√ψ_ν(ξ')| ≤ C|ξ−ξ'|^{ε/2} for |ξ−ξ'| ≤ 1. So a subsequence converges locally uniformly to a continuous function ψ_∞ on ℝ, and ψ_∞ ≥ 1/(4C_1) for |ξ| ≥ ½. We may also assume that 2^{−i_ν}ω_{j_ν} → θ ∈ [1,2].
3. Let ρ_ν be the image of r_{2^{−i_ν}} under e^{iθ'} ↦ 2^{j_ν}θ', |θ'| ≤ π. By (2.9), with n the least integer ≥ 2^{j_ν}/R, we have ρ_ν({|x| > R}) ≤ CR^{−ε} for 1 ≤ R ≤ 2^{j_ν}. So a subsequence converges weakly to a probability measure ρ on ℝ, and ρ̂ = 1/(1+θψ_∞).
4. S_{i_ν} acts on F_ν as the convolution with ρ_ν. In the limit F = ρ∗F. Near K the function 1−ρ̂ = θψ_∞/(1+θψ_∞) does not vanish. By Wiener's local inversion theorem there is k ∈ L^1(ℝ) with k̂·(1−ρ̂) = 1 near K. Hence F = k∗(δ_0−ρ)∗F = 0. This contradicts F(0) = 1. ∎

*Step 4 of [R] follows.* For j ≥ j_0 the claim, applied to W_jf, gives ‖W_jf‖ ≤ c^{−1}‖W_j(id−S_i)f‖ ≤ 6c^{−1}2^{−i/2}‖D_if‖ ≤ Cω_j^{−1/2}‖f‖\_ψ.

*The Riesz projection is not needed.* Let W̃_j^+ have the multiplier w̃_j(n)1_{n≥0} for j ≥ 1, and (w_0+w_1)(n)1_{n≥0} for j = 0. Their kernels are bounded in L^1(T). Put

α(f) = (ω_j^{1/2}W_jf)\_{j≥0} for f ∈ X^ψ, β((g_j)) = Σ_jω_j^{−1/2}W̃_j^+g_j for (g_j) ∈ l^∞(L^∞(T)).

α is bounded by Step 4. As W_kW̃_j^+ = 0 for |j−k| ≥ 3, Step 2 shows that β is bounded into X^ψ. Moreover βα = id. So the identity of X^ψ factors through a 1-injective space, X^ψ is injective, and X^ψ ≅ l^∞ as in [R].

### 5.2 Section 2.3: the last step of Lemma 2.2 with a fixed point instead of an invariant mean

Let φ be the limit function, 1/C_1 ≤ φ(n) ≤ 1 for n ≠ 0. By Schoenberg's theorem φ(n−n') = ‖ξ_n−ξ_{n'}‖² with vectors ξ_n in a Hilbert space. The map ξ_n ↦ ξ_{n+1} preserves distances, so it extends to an isometry of the closed affine hull of the bounded set {ξ_n}. It has a fixed point, the circumcentre of the set. If we take it as origin, then ξ_n = U^nη with U unitary, and φ(n) = 2(‖η‖²−Re⟨U^nη,η⟩).

Let η = η_d+η_c, where η_d is in the closed span of the eigenvectors of U and η_c is orthogonal to it. By Lemma 1.2 there is N' such that U^{N'l}η_d is close to η_d and ⟨U^{N'l}η_c,η_c⟩ is close to 0 for all l ≤ k_0. Then φ(N'l) is close to 2‖η_c‖² for l ≤ k_0. As φ(N'l) ≥ 1/C_1, we get 2‖η_c‖² ≥ 1/C_1 > 0. So (C) holds for φ, and hence for ψ, with N_0 = 0. The contradiction is the same as in [R].

### 5.3 Direct proof of (C) for the function in (d)

Let λ_l = (log(l+2))^{1/2} and k ∈ ℕ. Choose N at random, uniformly in {0,…,2^J−1}. For l ≤ k and a ≤ J let X_a = cos(2πNl2^{−a}). Then E X_a = 1 if 2^a divides l, and 0 otherwise. For a < b ≤ J the number 2^{b−a}±1 is odd, so E X_aX_b = 0 unless 2^b divides l. With M = Σ_{a≤J}λ_a this gives

E|Σ_{a≤J}λ_a(1−X_a)−M|² ≤ Σ_{a≤J}λ_a²+C_k ≤ J·log(J+2)+C_k.

The terms of ψ(Nl) with a > J add at most Ck²λ_J, and M ≥ J. So ψ(Nl)/M → 1 in L² for J → ∞ and every l ≤ k. This is (C) with N_0 = 0. So X^ψ ≅ H^∞ follows from Lemma 2.1 alone, without r_1 and without Lemma 2.2. The same proof works for λ_l = 1, i.e. for Proposition 2.6.

### 5.4 Check of Theorem S (a) against Lusky's theorem

For a weight v let Hv be the space of the holomorphic g on D with ‖g‖\_{Hv} = sup_rv(r)M_∞(g,r) < ∞. By Lusky, Studia Math. 175 (2006), Theorem 1.1, p. 21, Hv ≅ l^∞ if v satisfies his condition (B), and Hv ≅ H^∞ if it does not.

For f ∈ X^ψ let g = Σ_n(1+ψ(n))f̂(n)z^n, so that f = S_0g. Let ‖g‖\_− = sup_{i≥0}2^{−i/2}‖S_ig‖. For i ≥ 1 we have D_if = 2^{−i/2}(S_ig−S_if). Hence ½‖g‖\_− ≤ ‖f‖\_ψ ≤ 2‖g‖\_−.

*ψ(n) = log(1+n²).* Let v(r) = (1−log(1−r))^{−1/2}. The norms ‖g‖\_− and ‖g‖\_{Hv} are equivalent:

- *‖g‖\_{Hv} ≤ C‖g‖\_−.* Let r_i = 1−exp(−2^i). The multipliers m(n) = r_i^n(1+2^{−i}log(1+n²)) have kernels which are bounded in L^1(T) uniformly in i, because Σ_n(n+1)|Δ²m(n)| ≤ C. (Use log(1/r_i) ≥ exp(−2^i).) So M_∞(g,r_i) ≤ C‖S_ig‖ ≤ C2^{i/2}‖g‖\_−. For the other r use that M_∞(g,·) increases and that v(r_i) ≤ √2·v(r_{i+1}).
- *‖g‖\_− ≤ C‖g‖\_{Hv}.* Let 0 < s ≤ 1 and ϱ = 1−½√s. From e^{−sn²} = ϱ^n·exp(−sn²+n·log(1/ϱ)) we see that the convolution with the multiplier e^{−sn²} maps g to a function of norm ≤ C(1+log(1/s))^{1/2}‖g‖\_{Hv}. As (1+n²)^{−u} = Γ(u)^{−1}∫\_0^∞s^{u−1}e^{−s}e^{−sn²}ds, Jensen's inequality gives ‖μ_u∗g‖ ≤ C(1+1/u)^{1/2}‖g‖\_{Hv}. Integration over u gives ‖S_ig‖ ≤ C2^{i/2}‖g‖\_{Hv}.

(B) does not hold for v. Use its geometric form, p. 22, with φ(t) = −log v(e^t), 1−e^s = x and 1−e^t = x². Then φ(t)−φ(s)−φ'(s)(t−s) ≤ ½log 2. With s and t exchanged the expression is ≥ −½log 2+(1−x²)/(4x(1+2log(1/x))), which tends to ∞ for x → 0, as do φ'(s), φ'(t) and φ'(t)−φ'(s). So X^ψ ≅ Hv ≅ H^∞. (Lusky's own example, p. 21, is the weight (1−log(1−r))^{−1}.)

*ψ(n) = |n|^α.* In the same way X^ψ ≅ Hv with v(r) = (1−r)^{α/2}. (Here ‖W_jg‖ ≤ C2^{jα/2}‖g‖\_{Hv} and ‖S_iW_jg‖ ≤ C·min(1,2^{i−jα})‖W_jg‖.) This v satisfies (B) by his Example 2.4, p. 25. So X^ψ ≅ l^∞.

Both results agree with Theorem S (a).

### 5.5 "The construction is Acuaviva's"

Let p be the preadjoint of P. For y ∈ ran p we have y_j = 2^{−j/2}[S_{j−1}+2^{j−1}(id−S_{j−1})]y_0, j ≥ 1. So y ↦ y_0 is an isomorphism of ran p ≅ X^ψ_\* onto

{χ ∈ L^1/H^1_0 : ‖χ‖+Σ_{n≥1}2^{n/2}‖(id−S_n)χ‖ < ∞}.

This is his definition (3.6), p. 6, with L^1/H^1_0 in the place of L_1(G). So the sentence in [R] is exact.

## 6. Numerical tests

All of this is floating-point evidence and not proof. The scripts and their output are in `checks/third-note-5/`.

*Condition (C).* Smallest relative oscillation (max−min)/(max+min) of ψ(N_0+Nl), 1 ≤ l ≤ k, over all 0 ≤ N_0 < N ≤ 1024:

| ψ | k = 2 | k = 4 | k = 8 |
|---|---|---|---|
| \|n\|^{1/4} | .0507 | .1141 | .1859 |
| \|n\|^{1/2} | .1011 | .2252 | .3593 |
| \|n\| | .2001 | .4287 | .6365 |
| \|n\|² | .3848 | .7243 | .9060 |
| log(1+n²) | .0259 | .0567 | .0898 |
| Theorem S (d) | .0000 | .0020 | .0245 |
| Proposition 2.6 | .0000 | .0004 | .0263 |

For |n|^α the oscillation is at least (r−1)/(r+1) with r = ((k+1)/2)^α, for all N_0 < N. The table comes very close to this bound (.0506, .1140, .1858 for α = ¼), so more range does not help and (C) fails. For the other three functions the values become smaller when the range grows. For (d) I also took random N with J binary digits, N_0 = 0 and k = 8. The median of max_l|ψ(Nl)/M−1| was .222, .086, .039, .018 for J = 50, 200, 800, 3200.

*Condition (L).* Minimum of ψ(s)/ψ(t) over 64t ≤ s ≤ 2^J:

| ψ | J = 8 | J = 12 | J = 16 |
|---|---|---|---|
| \|n\|^α | 64^α | 64^α | 64^α |
| log(1+n²) | 3.91 | 2.00 | 1.60 |
| Theorem S (d) | .81 | .38 | .24 |
| Proposition 2.6 | .61 | .30 | .20 |

So (L) holds for |n|^α, and the numbers agree with its failure for the other three.

*Steps 3 and 4 of Lemma 2.3.* The norms ω_j‖A_j‖\_1 do not depend on j for |n|^α (1.36, 1.40, 1.63 for α = ½, 1, 2). For the function in (d), where (L) fails, they grow: 2.85, 4.30, 5.80, 7.30 for j = 4, 7, 10, 13. I also took rough functions ψ(n) = Σ_lξ_l2^{αl}(1−cos(2πn2^{−l})) with random ξ_l ∈ [⅓,3], for which (L) holds. There ω_j‖A_j‖\_1 stayed below 4.8 for all tested j ≤ 15. So smoothness of ψ is not needed, as the proof says.

*Riesz projection.* On a test family with k = 4, 16, 64, 256 the ratio ‖𝓡f‖\_ψ/‖f‖\_ψ was .66, .83, .91, .94 for |n|, and .67, .97, 1.34, 1.73 for log(1+n²). The latter values grow like log k and are those of the plain sup norm.

*Other checks.* The constant in (2.11) was at most 7.53. The coefficients in Fournier's recursion were right up to 5·10^{−14}. The largest ratio in the hypercontractive inequality of Proposition 2.6 (i) was 1.000000000000. Remark 2.5 was confirmed for ϱ_j = 2^j.

## 7. Attempts to break the statements

- *Degenerate ψ:* ψ = 0; ψ(n) = 1 for n ≠ 0; ψ with ψ(N) = 0 for some N ≥ 1 (then ψ is periodic). All of these are bounded. So (C) holds and X^ψ = H^∞ with an equivalent norm, as [R] says for bounded ψ.
- *Extreme cases of (L):* |n|² (the largest possible growth) and |n|+K·1_{n≠0} with large K. The constants change, the conclusion does not.
- *Lower bound without (L):* the second example in Section 2.9, Case 2, has ψ(n) ≥ n^{1/4} for n ≥ 1 and satisfies (C). It is correct; ψ(1) ≈ 1.105.
- *N_0 = 0 in (C):* Remark 2.5 is right. So the general form of (C) is needed.
- *Uniform constants in Theorem H (a):* they cannot be omitted, because H^∞ ≅ (Σ_nE_{N(n)})\_∞ is itself an l^∞-sum of finite-dimensional spaces (Theorem F (a)). The text assumes them.
- *Proposition M:* if E(n) depends only on n modulo 2, then ν has atoms at ±1 and X ≅ H^∞, as Step 4 says. If E(n) ≠ 0 exactly for n = 2^k, then Fournier's polynomials show directly that there is no bounded projection, in agreement with Step 5.

None of these attempts gave a contradiction.

## 8. Sources and limits

*Read at the source:* Wojtaszczyk 1979 (scan, pp. 149–156 and 170–172); Acuaviva v1 (complete); Bourgain, Acta Math. 152 (pp. 3, 20, 22, 30, 46); Kalton 1978 (pp. 372, 379–380); Fournier 1974 (pp. 402–405); Lusky 2006 (pp. 19–26).

*Not checked at the source:* Wojtaszczyk's Duke paper (not openly available); Lewis–Stegall; Enflo–Starbird; McGehee–Pigno–Smith; Bonami; Bukhvalov–Danilevich; Costé; Pigno; Liu. [S] and [R] quote those of these theorems which they use with the usual hypotheses, and I took them as known.
