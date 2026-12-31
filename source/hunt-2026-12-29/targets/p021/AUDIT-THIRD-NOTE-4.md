*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The objects are the audited versions of `NOTE-NORM-CLOSE-TO-ONE-AND-DISC-ALGEBRA.md` and, as a second reader, of Section 1 of `NOTE-ALL-NORM-ONE-PROJECTIONS.md`. Its findings F1 to F8 are carried out in the published versions; for F7 the note refers to the proof given here. sha256 of the original report: d5f0b36c63ba9ad94ba28946b10b01c8f226ecaa8d339aa7a79b2c31731d8527.*

# Audit 4: the third supplement, and Section 1 of [III] as second reader

Auditor 4 (an AI agent; this is not a peer review).

**Object.** The audited versions of `NOTE-ALL-NORM-ONE-PROJECTIONS.md` = [III] (123918 bytes, sha256 9cbe75b3…) and of `NOTE-NORM-CLOSE-TO-ONE-AND-DISC-ALGEBRA.md` = "the supplement" (44010 bytes, sha256 6581595c…). [I], [II] are the first and the second note. "l." means the line of the audited version.

**My part.** The supplement line by line; Section 1 of [III]; the introduction and Section 0 of [III].

## 1. Result

**The part as a whole: VALID.** I found no gap and no false mathematical statement. The only factual error is a page number in the credits (F1). The other findings are optional improvements of the text. No proof needs a repair.

| Item | Verdict |
|---|---|
| [III] Lemma 1.1 | VALID |
| [III] Corollary 1.2 | VALID |
| [III] Lemma 1.3 | VALID |
| [III] Lemma 1.4 | VALID |
| [III] Lemma 1.5 | VALID |
| [III] Lemma 1.6 | VALID |
| [III] Lemma 1.7 | VALID |
| [III] Theorem 14 (Section 1; ker P by Theorem 15(e)) | VALID |
| [III] Remark 1.8 (1)–(4) | VALID |
| [III] Section 0, corollary on fixed points | VALID |
| Supplement, Theorem J | VALID |
| Supplement, Lemma 2.1 | VALID |
| Supplement, Lemma 3.1 (i)–(v) | VALID |
| Supplement, Lemma 4.1 | VALID |
| Supplement, Lemma 5.1 | VALID |
| Supplement, Lemma 6.1 | VALID |
| Supplement, Theorem K | VALID |
| Supplement, Corollary K1 | VALID |
| Supplement, Corollary K2 | VALID |
| Supplement, Corollary K3 | VALID |
| Supplement, Proposition of the appendix | VALID |

Section 8 of the supplement says clearly and correctly what is not proved. Section 9 is correct up to F1.

## 2. Findings

**F1. Wrong page number (trivial, should be corrected).** Supplement l.162 and [III] l.674: Wojtaszczyk's Corollary 4.7 is quoted from "pp. 170–171". In the scan it stands on p. 170 only; p. 171 begins with Problem 5.1. The wording of the quotation is right. *Corrected text:* "Corollary 4.7, p. 170".

**F2. A missing credit for the method of Lemma 6.1 (optional).** Lemma 6.1 also follows from two known theorems (see 4.2 below). *Proposed addition to Section 9:* "Lemma 6.1 also follows from the embedding of X\*\* as a norm-one complemented subspace of an ultrapower of X (S. Heinrich, J. reine angew. Math. 313 (1980), 72–104, Proposition 6.7, p. 86, due to Henson and Moore and to Stern) and from the local duality of ultraproducts (Theorem 7.3, p. 88, there; also Kürsten, Stern). A direct proof is given here."

**F3. The two conditions on C_2 (presentation).** [III] l.133 requires C_2 ≥ 4C_3, and l.135 requires C_2 ≥ C_1. They are compatible, since C_1 and C_3 are chosen before. *Proposed at l.133:* "We put C_2 := max(4C_3, C_1); the second condition is needed at the points with y = 0."

**F4. A statement without its half-line of proof (presentation).** Supplement l.88: "M(K\~;ℝ^d) = M(L;ℝ^d)\*\* isometrically" is true, but the reason is missing. *Proposed:* "(C(K\~;ℝ^d) with the norm sup|φ| is the dual of M(L;ℝ^d): test with the measures yρ, y a unit vector, 0 ≤ ρ ∈ M(L))". Only this duality and the isometric embedding M(L;ℝ^d) ⊂ M(K\~;ℝ^d) are used later.

**F5. A superfluous sentence.** Supplement l.142: "We may assume η ≤ 1, since (b) becomes stronger when η decreases" is true but is never used. It can be deleted.

**F6. Zippin's correction (credits).** Supplement l.163 says that the correction of 1984 was not read. It is openly readable. *Proposed:* "with a correction in Israel J. Math. 48 (1984), 255–256 (a new proof of Lemma 3; its statement is not changed)".

**F7. A remark without a source (not used in any proof).** Supplement l.39 uses a linear extension operator u : C(Δ) → A(D) of norm one for a perfect null set Δ ⊂ T. The statement is true. The usual reference is Michael and Pełczyński, Illinois J. Math. 11 (1967), which I could not open. A short proof:

* Let I = I'∪I'' be a splitting of a clopen subset I of Δ, and θ > 0. Let ψ map the closed disc conformally onto the ellipse {|w|+|1−w| ≤ 1+θ}. By Rudin–Carleson there is G ∈ A(D), |G| ≤ 1, with G = ψ^{-1}(1) on I' and G = ψ^{-1}(0) on Δ∖I'. Put α = ψ∘G, F_{I'} = F_Iα, F_{I''} = F_I(1−α). Then F_{I'}+F_{I''} = F_I and |F_{I'}|+|F_{I''}| ≤ (1+θ)|F_I|.
* Start with F_Δ = 1 and split repeatedly with Σθ_n < ∞ and mesh → 0. The sums Σ_J|F_J| increase uniformly to a continuous function λ ≥ 1 with λ = 1 on Δ. The map Σc_J1_J ↦ Σc_JF_J is well defined and linear, and it is bounded by ‖f‖λ, so it extends to C(Δ).
* Multiply by g ∈ A(D) with g = 1 on Δ and |g| ≤ 1/λ on T (Rudin–Carleson theorem in Bishop's form with a majorant).

**F8. Notation (cosmetic).** The letters k (a function f̃u^♯ and an integer), V, T, C and K have several meanings. Most of these double uses are announced in the text. In Section 7 (Case I) the integer k follows directly after the ideals 𝒥_k; another letter would help.

## 3. What was checked

Every line below was derived again. The texts were read completely several times, the last time on the final wording.

### 3.1 [III], Section 1

**Lemma 1.1.**

* *(a)* Stone–Weierstrass, passage to the odd part, homogenisation by powers of |x|²: correct. N(z) = p(z)/(z·z)^k is holomorphic where z·z ≠ 0.
* *(b), the function 𝓊.* |x∧y|² = (|z|⁴−|z·z|²)/4 and −|y| ≤ 𝓋 ≤ 0 hold. χN is smooth off 0 and homogeneous, hence Lipschitz; with 1+e < 4 this gives (1.1).
* *(i)* The function is real-linear in w, so there is no |b|² term. Homogeneity gives the bound −A(|a|²/|z|+|a||b|) for |w| < 2.
* *(ii), (iii)* ℒ(|y|;a) = |a'|²/(4|y|), ℒ(|z|;a) ≥ |a|²/(4|z|), and ℒ(|z|e^{|w|²};a,b) ≥ |z||b|² are correct.
* *(iv)* I recomputed Δ(−s/(1+t²+s²)) = +8s/(1+t²+s²)³. With the scaling by R this gives ℒ(𝓋;αe) = 2|y|R⁴|α|²/|z|⁶, and the sign is right. In U both |y| and R are ≥ (√3/4)|z|, so c_1 = 2(√3/4)⁵ works.
* *(v)* All orders of magnitude of the derivatives of f are correct. D_y²f(e,·) = 0 follows from homogeneity of degree 1 in y. This excludes a term |α||a'|/|y|, which could not be absorbed near y = 0.
* *Order of the constants.* A = A(N,χ,d), then C_1(A,δ), then C_3(C_1,A,δ), then C_2. No constant is used before it is chosen.
* *Points with y = 0.* The three kinds of complex lines exhaust all cases. On a line with real direction the singular part of the Laplacian is 2|a|(C_2−C_1H)dt ≥ 0, because 0 ≤ H ≤ 1. A point with z = 0 is removable by continuity.
* *(c)* Generalised dominated convergence with the majorant C_δ|g(rζ)|, which converges in L^1; and 𝓊(0,·) = 0.
* *(d)* Lusin; disjoint clopen neighbourhoods; positive functions l_i in W_i by Hahn–Banach; one index set; Mazur's theorem in (L^1/H^1_0)^d. The constant C does not depend on ε, δ, n; C_δ is multiplied by ε. The order "first ε → 0, then δ → 0" is correct.

**Corollary 1.2.** The densities are (1,0), (−1,1), (0,−1). N(r_1,r_2) = ν_1 annihilates H^∞, but ν_1(1) = 1.

**Lemma 1.3 and facts (1)–(3).** The minimal contraction φ, the Cesàro limit, φ² = φ, the rigidity "τ = id_Y", and Φ = φP̃ are correct. The extreme point argument in (1) is correct. (1.3) and (1.4) are correct; here ‖P‖ = 1 is used.

**Lemma 1.4.** The four real measures come from G_1, G_2. The function N(w_1,w_2) = w_1ψ(w_2/w_1) is continuous, odd and homogeneous. ∫h dḠ_i = 0 uses h^♯ = 0 on D_0. The conclusion ∫f̃ψ(m)dμ = 0 is correct.

**Lemma 1.5.** I read Steps 1–4 of the proof of [I, Proposition 2.1] again. They carry over. Separation of points is used there only to find g_0, and here g_0 comes from the fact that ℬ is not self-adjoint. In (ii), (ζ−c)²s = 0 implies s = 0. The product ‖a‖‖b‖ is bounded independently of n and ε.

**Lemma 1.6.** t_n ∈ 𝒥_k by functional calculus in a self-adjoint closed algebra; ck ∈ ℳ; convergence of the increasing approximate unit by τ-smoothness of |μ|; S∖O ⊂ Z_0∪D_0. All correct.

**Lemma 1.7 and the end.** Fibres have at most two points by Corollary 1.2, and all subspaces of l^∞\_1 and l^∞\_2 are isometric to some l^∞\_d. The map q is closed, so the partition of unity exists. The proof that X is 1-injective is correct. The statement on ker P uses Theorem 15(e) with λ = −1. I read the proof of (e) only to see that it does not use Theorem 14; it does not.

**Remark 1.8.** The inequalities in (3) and the lattice argument in (4) were recomputed. They are correct, and so are the examples on H^∞(D²) in (2).

### 3.2 Introduction and Section 0 of [III]

The statements on Theorem 14 and on norms close to one agree with what is proved. In the corollary on fixed points the operator S is w\*-continuous, the invariant mean gives S(Qf) = Qf, and Theorem 14 applies to Q. The consequence drawn from the theorem of Izuchi and Izuchi and the remark on Ahern's algebras are correct.

### 3.3 Theorem J

* A(D)\*\* = 𝔸 = H^∞ ⊕\_∞ C(K_s) by F. and M. Riesz. It is a w\*-closed subalgebra with 1 of C(K') = M(T)\*, and K' is extremally disconnected. P\*\* has norm one and range X\*\*.
* A measure on K' annihilates 𝔸 if and only if it vanishes on K_s and its part on K annihilates H^∞. So Lemma 1.1 holds for 𝔸.
* Section 1 of [III] uses of H^∞ only this: it is a w\*-closed subalgebra with 1 of C(K\~), C(K\~) is a dual space, K\~ is extremally disconnected, and Lemma 1.1 holds for all measures on K\~. The step to "X ≅ H^∞" and the later step to "X ≅ l^∞" are correctly left out.
* Step 2: local reflexivity is applied first to b, then to a, and b'a' = ba holds exactly.
* Step 3: Sakai's theorem on the unique predual gives X\* isometric to L_1(μ).
* Step 4: if (A') and (B') both held, H^∞ would be injective, against Rudin. The argument uses only X ⊂ A(D) and not the norm of P, so it also serves K3.

### 3.4 Sections 2 and 3

* **Lemma 2.1.** Correct, for nets.
* **Which embedding, which algebra.** (H^∞)\_𝒰 ⊂ (L^∞)\_𝒰 = C(L), and A(D)\_𝒰 ⊂ C(T)\_𝒰. These are closed subalgebras with 1. The bidual is a w\*-closed subalgebra with 1 of C(L)\*\* = C(K\~). Separation of points is neither claimed nor needed.
* **Why the lemma passes to ultraproducts and biduals.** Lemma 1.1 is replaced by the inequality (I), which is stable under both operations. This is the decisive idea, and it is carried out correctly.
* **(i)** c(δ) = C_δ+4+Λ depends only on N and δ.
* **(ii)** (1) is correct (approximation of N by polynomials on the ball). In (2) the separation in C(L_i;ℝ^d) uses 𝒞_i = conv(𝒬_i∪ℛ_i) and is correct. In (3) the norms converge, so Lemma 2.1 applies.
* **(iii)** 𝒬 and ℛ are compact for σ(C(K\~;ℝ^d), M(L;ℝ^d)), so the convex hull of their union is compact. The result holds for all measures on K\~, not only for the normal ones. This is needed later and is really proved.
* **(iv), (v)** Correct.

### 3.5 Section 4

The constant 4 comes from the variation |V| of the X\*-valued measure V. One can choose f' in the unit ball of X with |s_{f'}| > (1−ε_1)t on a set of positive measure. This gives ‖a‖ ≤ 1 and ‖b‖ ≤ 3/(1−ε_1)+o(1) ≤ 4. The data τ, F, k, m_1, u_0, r, i depend on X, n, ε, but they do not enter the bounds. Lemma 1.1 is not used here.

### 3.6 Sections 5 and 6

* **Lemma 5.1.** α_j+α_{n−j} = 1, ‖T‖ ≤ 3, ‖Q‖ ≤ 6, Q(p,p^#) = p, and C_1 = 72C_W with the absolute constant C_W of (W).
* **Lemma 6.1.** Part (1) is local reflexivity, used twice. In part (2) the functionals Ψ_j have norm 1 and β‖w_j‖\_π ≤ Re Ψ_j(T_0)−ε. The claim on the projective norms is proved by an ε'-net. The strict inequalities are handled correctly.

### 3.7 Theorem K

* The negation is formed correctly: C, n, η are fixed, and δ = 1/j, N_0 = j. C = 20C_1 is absolute. δ and N_0 depend only on n and η.
* The ultraproduct may mix H^∞ and A(D), because both have (I) with the same function c.
* *Case I.* 2·C_1·5·2 = 20C_1, and ‖R−id‖ ≤ 1/2.
* *Case II.* Auerbach basis, clopen partition, small perturbation, local reflexivity with R = id on G_0, and the return to X_j by T_j are correct. The final contradiction uses {j : j ≥ N} ∈ 𝒰.
* The assumption "X ≇ H^∞" of [III, Lemma 1.6] is used there only to get self-adjoint ideals. The text says this, and it is so.

### 3.8 Corollaries and appendix

* **K1.** (a) is impossible because dim A_n = n+1. Then (b) with E = X.
* **K2, K3.** Whether (a) and (b) hold depends only on X. X\*\* is 1-injective by local reflexivity, X is (1+ε)-injective through PκS, and then the theorem of Kania and Lewicki applies. The infimum is attained. The two cases exclude each other.
* **Kania–Lewicki.** I read the paper completely (arXiv:2610.14121v2, 18 pp.). Theorem A, p. 1: "Every complex (1^+)-injective Banach space is 1-injective." It is quoted correctly, and its hypothesis is satisfied. The correspondence of (1)–(6) and Step 4 to the results of the paper is described correctly.
* **Appendix.** (0)–(7) and Steps 0–7 were checked line by line. The places which look dangerous are correct: the use of one t for all i in (1); the non-empty intersection needed for (1) in (4); the role of "for all w ∈ F(y)" in the order of Step 4; Krein–Šmulian in Step 6; the upper bound in (7), which is compared with every upper bound w and not only with those ≤ 1.

## 4. Second derivations

### 4.1 A different proof of Corollary 1.2

The proof uses outer functions and Brownian motion and no plurisubharmonic function on ℂ^d. It gives Lemma 1.1 for measures with finitely many directions.

**Proposition A.** Let r = (r_1,…,r_d), r_j ∈ M(K) real, r_j ⊥ H^∞. Suppose that the density of r with respect to |r| takes only the values ±b_1,…,±b_n, where the b_i ∈ ℝ^d are unit vectors and no two are proportional. Let N : ℝ^d → ℂ be continuous, odd and positively homogeneous of degree 1. Then N(r) ⊥ H^∞.

Corollary 1.2 is the case r = (ν_1−ν_2, ν_2−ν_3), with the lines through (1,0), (−1,1), (0,−1). If the b_i are linearly independent, the statement is linear algebra. So d = 2, n = 3 is the first case with content.

*Proof.* Let ‖r‖ = 1, h ∈ H^∞, ‖h‖ ≤ 1, M = max|N(b_i)|. Let v·b = Σv_jb_j on ℂ^d and L_i(v) = N(b_i)(v·b_i). L_i is ℂ-linear, |L_i(v)| ≤ M|v|, and N = L_i on ℝb_i because N is odd. For n = 1 the claim is trivial; let n ≥ 2. Fix δ ∈ (0,1/4). Let ε > 0 be small and η = ε^{1/4}. C_0 depends only on d.

*Step 0 (approximation).* As in part (d) of the proof of Lemma 1.1 we find disjoint measurable sets W_i^± ⊂ T, functions l_i^± ≥ 0 which vanish outside W_i^±, with Σ∫l_i^±dm ≤ 1, and g ∈ H^1_0(ℂ^d), such that for g° = Σb_i(l_i^+−l_i^−)

(A1) ‖g−g°‖\_1 ≤ C_0ε, (A2) |∫hN(g°)dm−∫h dN(r)| ≤ 2Mε.

For (A2) use compact sets E_i^± on which the density is ±b_i, with |r|(K∖∪E_i^±) ≤ ε. Keep only those indices of the nets for which ∫h l_{i,γ}^±dm differs from ∫\_{E_i^±}h d|r| by at most ε/(2n). This property survives convex combinations, so Mazur's theorem can be used afterwards. If g = 0, (A1) and (A2) give |∫h dN(r)| ≤ (C_0+2)Mε. Let g ≠ 0.

*Step 1 (division by an outer function).* Let l = |g°|, 𝒢 = {l > 0, |g−g°| ≤ ηl}, ℬ = T∖𝒢. On ℬ we have l ≤ |g−g°|/η, so

(A3) ∫\_ℬl dm ≤ C_0ε/η, ∫\_ℬ|g|dm ≤ 2C_0ε/η.

Let O be the outer function with |O| = l on 𝒢 and |O| = |g|/η on ℬ. It exists: |O| is integrable, |O| ≥ |g|/2, and log|g_j| ∈ L^1 for some j. Moreover, for small ε, ‖O‖\_1 ≤ 1+2C_0ε^{1/2} ≤ 2 and ∫\_ℬ|O|dm ≤ 2C_0ε^{1/2}. The function G = g/O is in the Smirnov class with bounded boundary values, so G ∈ H^∞(ℂ^d), |G| ≤ 1+η in D, G(0) = 0, and

(A4) 1−η ≤ |G| ≤ 1+η a.e. on 𝒢, |G| = η a.e. on ℬ.

*Step 2 (separation of the directions).* Let Q_iv = v−(v·b_i)b_i. On 𝒢∩W_i^± we have Q_iG = Q_i(g−g°)/O, so |Q_iG| ≤ η. Hence every product Π_i(Q_iG)\_{k_i} of coordinates is ≤ 2^nη in modulus a.e. on T, and by the maximum principle also in D. So Π_i|Q_iG| ≤ κ^n in D with κ = 2d^{1/2}η^{1/n}: at every point of D some i has |Q_iG| ≤ κ. Let s_0 > 0 be the minimum of max(|Q_iv|,|Q_kv|) over i ≠ k and unit vectors v ∈ ℂ^d; it is positive because real non-proportional vectors b_i, b_k are not proportional over ℂ. Let ε be so small that κ < s_0δ/2 and η < δ/2. Then at every point with |G| ≥ δ/2 exactly one i = i(z) has |Q_iG(z)| ≤ κ. The function i(z) is locally constant on {|G| ≥ δ/2}, hence constant on connected subsets.

*Step 3 (crossings).* Let z_t be Brownian motion from 0 and τ its exit time from D; z_τ has the distribution m. For F ∈ H^1 the process F(z_{t∧τ}) is a uniformly integrable martingale which ends at the boundary value. |O| and φ = |O||G|^{1/2} = |O|^{1/2}|g|^{1/2} = exp(½log|O|+½log|g|) are subharmonic, φ ≤ (|O|+|g|)/2, and they give uniformly integrable submartingales. Let S_0 = 0. For p ≥ 1 let T_p be the first time ≥ S_{p−1} with |G| = δ, and S_p the first time ≥ T_p with |G| = δ/2; put them = τ if this does not happen before τ. As |G| has a limit at τ, almost every path has only finitely many crossings. By (A4), up to null sets,

{z_τ ∈ 𝒢} = ⊔\_{p≥1}{T_p < τ = S_p}, {z_τ ∈ ℬ} = ⊔\_{p≥0}{S_p < τ = T_{p+1}}.

Let A_p = E[|O(z_{T_p})|; T_p < τ] and B_p = E[|O(z_{S_p})|; S_p < τ]; B_p → 0. Optional stopping gives

* (α) δ^{1/2}A_p ≤ (δ/2)^{1/2}B_p+E[φ(z_τ); T_p < τ = S_p],
* (β) B_p ≤ A_{p+1}+E[|O(z_τ)|; S_p < τ = T_{p+1}],
* (γ) A_p ≤ B_p+E[|O(z_τ)|; T_p < τ = S_p].

From (α) and (β), summed over p ≥ 1 (partial sums, B_p → 0):

(1−2^{−1/2})ΣB_p ≤ δ^{−1/2}∫φ dm+∫\_ℬ|O|dm ≤ 2.5δ^{−1/2} for small ε,

because φ ≤ (1+η)^{1/2}|O| on T and ‖O‖\_1 ≤ 2. So ΣB_p ≤ 9δ^{−1/2}, and by (γ) ΣA_p ≤ 9δ^{−1/2}+2.

*Step 4 (conclusion).* On {T_p < τ = S_p} the path stays in {|G| ≥ δ/2} from T_p to τ. So i(z_t) keeps the value i_p := i(z_{T_p}), which is known at the time T_p. At the end z_τ ∈ 𝒢∩W_k^± for some k. If k ≠ i_p, then s_0(1−η) ≤ max(|Q_kG(z_τ)|,|Q_{i_p}G(z_τ)|) ≤ κ, which is false. So k = i_p and N(g°(z_τ)) = L_{i_p}(g°(z_τ)). Hence

∫hN(g°)dm = ∫\_ℬhN(g°)dm+Σ_pE[(hL_{i_p}(g°))(z_τ); T_p < τ = S_p].

The first term is ≤ MC_0ε/η = MC_0ε^{3/4}. Replacing g° by g in the sum costs at most MC_0ε. As hL_i(g) ∈ H^1, optional stopping gives

E[(hL_{i_p}(g))(z_τ); T_p < τ = S_p] = E[(hL_{i_p}(g))(z_{T_p}); T_p < τ]−E[(hL_{i_p}(g))(z_{S_p}); S_p < τ].

Here |g| = |O||G| equals δ|O| at T_p and (δ/2)|O| at S_p. So the sum over p is at most Mδ(ΣA_p+½ΣB_p) ≤ 15Mδ^{1/2}. Together

|∫h dN(r)| ≤ 15Mδ^{1/2}+M(2ε+C_0ε+C_0ε^{3/4}).

Let ε → 0 and then δ → 0. ∎

*Comments.*

* One complex variable enters twice: the annihilator of H^∞ in L^1 is H^1_0, and outer functions with prescribed modulus exist. Both fail on T², in agreement with Remark 1.8 (2).
* The proof does not give the full Lemma 1.1. There n would grow with the accuracy of the approximation, and κ = 2d^{1/2}η^{1/n} would not tend to 0. Lemma 1.4 needs infinitely many directions. So the plurisubharmonic function of the text is not replaced by this proof; the two proofs confirm each other on Corollary 1.2.

**The case d = 2 in complex coordinates.** Put a = z_1−iz_2, b = z_1+iz_2. Then z is real if and only if b = ā, and

z·z = ab, |z|² = (|a|²+|b|²)/2, |y| = |a−b̄|/2, 𝓋 = −(|a|²−|b|²)²/(4|a−b̄|(|a|²+|b|²)).

The lemma says: if a complex measure a and its conjugate annihilate H^∞, then a·(a/|a|)^{2j} annihilates H^∞ for all j ∈ ℤ. I used these coordinates, with exact symbolic derivatives, for an independent numerical test of the Levi form (Section 6).

### 4.2 From the bidual of the ultraproduct to the spaces

Notation of Lemma 6.1.

**First argument, by known theorems.**

*(S) Let (Z_γ)\_𝒱 be an ultraproduct, a : G_1 → (Z_γ)\_𝒱, b : (Z_γ)\_𝒱 → G_2, dim G_i < ∞. Then there are a_γ : G_1 → Z_γ, b_γ : Z_γ → G_2 with lim‖a_γ‖ = ‖a‖, lim‖b_γ‖ ≤ ‖b‖ and lim b_γa_γ = ba.*

Represent a by operators a_γ. Let M = b\*(G_2\*) ⊂ ((Z_γ)\_𝒱)\*. By Heinrich's Theorem 7.3 (local duality of ultraproducts) there is S : M → (Z_γ\*)\_𝒱 with ⟨Sg,ax⟩ = ⟨g,ax⟩ for g ∈ M, x ∈ G_1; its norm is 1 in the proof there, and 1+ε' would be enough. Represent Sb\* : G_2\* → (Z_γ\*)\_𝒱 by operators c_γ : G_2\* → Z_γ\*, and let b_γ be the restriction of c_γ\* to Z_γ. Then lim y\*(b_γa_γx) = ⟨Sb\*y\*,ax⟩ = ⟨b\*y\*,ax⟩ = y\*(bax). This proves (S).

Now let Z = X_𝒰, a : G_1 → Z\*\*, b : Z\*\* → G_2. By Heinrich's Proposition 6.7 there are an ultrapower (Z)\_𝒱, an isometric embedding J : Z\*\* → (Z)\_𝒱 and Q : (Z)\_𝒱 → Z\*\* with ‖Q‖ = 1, QJ = id. Apply (S) to Ja and bQ; their product is ba. Choose one γ. This gives operators G_1 → X_𝒰 → G_2 with the strict inequalities of Lemma 6.1. Apply (S) again, to X_𝒰 = (X_j)\_𝒰. ∎

**Second argument, direct, with only one separation.** By part (1) of the proof in the text (local reflexivity) we may assume that a and b live on X_𝒰. Let a : G_1 → X_𝒰 be represented by (a_j), b : X_𝒰 → G_2, ‖b‖ < β'. The set 𝒦 = {lim_𝒰b_ja_j : b_j : X_j → G_2, ‖b_j‖ ≤ β'} ⊂ L(G_1,G_2) is convex. *Claim: ba is in the closure of 𝒦.* Otherwise there is a functional Ψ(T) = Σ_qy_q\*(Tx_q) with Re Ψ(ba) > sup_𝒦Re Ψ = β'lim_𝒰‖w_j‖\_π, where w_j = Σ_qa_jx_q⊗y_q\* ∈ X_j⊗\_πG_2\*. On the other hand Re Ψ(ba) ≤ ‖b‖‖w‖\_π with w = Σ_qax_q⊗y_q\*. And ‖w‖\_π ≤ lim_𝒰‖w_j‖\_π, because G_2\* is up to 1+ε' a quotient of some l^1_R, and X⊗\_πl^1_R = l^1_R(X) commutes with ultraproducts. So Re Ψ(ba) ≤ β'lim_𝒰‖w_j‖\_π, a contradiction. ∎ The text separates for every j and passes to the limit afterwards; here the limit is taken first.

**The subspaces E' in Case II.** From G' = span{y_l} ⊂ X_𝒰 to span{y_l^j} ⊂ X_j only finitely many norm equivalences have to pass to 𝒰-most j. N does not depend on j. The small operator T_j−id corrects the fact that e_i^j lies in this span only up to o(1).

## 5. Attempts to break the statements

All attempts agree with the text.

* **Projections of finite rank and characters.** f ↦ χ(f)F with a character χ and χ(F) = ‖F‖ = 1; Pf = (∫f z̄ dm)z, where D_0 = S; the strip of Remark 1.8 (3) with two-point fibres. The ranges are l^∞\_1 or l^∞\_2.
* **The space span{1,z} ≅ l^1_2.** Averaging over rotations shows that every projection of H^∞ onto it has norm ≥ 5/4, the norm of f ↦ a_0+a_1z. So the norms are not near 1, as K1 requires.
* **Averages over groups.** Finite rotation groups; the hyperbolic group (H^∞ of an annulus); parabolic and elliptic symbols φ in f = ψ·(f∘φ), and symbols which are not automorphisms. For domains of connectivity ≥ 3 the averages do not exist (Barrett 1990, Theorem 2; Diller 1994, Corollary 6, also for bounded functions and boundary values), and the invariant functions form a space ≅ H^∞ in any case by [I, Corollary 2.2]. So no counterexample arises here.
* **Real annihilating measures with infinitely many directions.** On the strip of Remark 1.8 (3) one may multiply ν_1−ν_2 by functions which vary slowly along the strip, and this gives infinitely many directions. The result is consistent with Lemma 1.1.
* **Other algebras.** On H^∞(D²) Lemma 1.1, Corollary 1.2 and Theorem 14 fail, as Remark 1.8 (2) says. For the algebras A(R) of finite Riemann surfaces with a space of real annihilators of dimension ≥ 2 Lemma 1.1 fails (Ahern). Milne's algebra with a norm-one projection onto a Hilbert space cannot have property (I) for all N, by the argument of the supplement itself. So a property which is special for the disc is really needed, and the text uses it at the right place: in (I).
* **Dual form of Corollary 1.2.** There is an absolute c > 0 such that for every measurable partition W_0, W_1, W_2 of T there are h_i ∈ H^∞, ‖h_i‖ ≤ 1, Σh_i = 0, Re h_i ≥ c on W_i. (Hahn–Banach; the uniformity follows from Lemma 3.1 (v) for an ultraproduct.) A sequence of partitions with c → 0 would refute the supplement. The numerical search found none.

## 6. Numerical tests (not proof)

**Levi form of 𝓊, δ = 0.2.** First program: general d, 60 digits, random p of degree 2k+1. Second program, independent of the first: d = 2, coordinates a, b, N = a^{1+j}b^{−j}, symbolic derivatives, 50 digits, points partly near the real space.

| Program | Case | C_1 | C_2 | Points with a negative eigenvalue | Smallest eigenvalue |
|---|---|---|---|---|---|
| 1 | d=2, k=1 | 0 | 10⁴ | 4 of 120 | −35 |
| 1 | d=2, k=1 | 3·10⁴ | 10⁹ | 0 of 160 | 0.096 |
| 1 | d=3, k=1 | 0 | 10⁴ | 7 of 120 | −82 |
| 1 | d=3, k=1 | 3·10⁴ | 10⁹ | 0 of 160 | 0.096 |
| 1 | d=2, k=3 | 10⁸ | 10¹⁸ | 0 of 80 | 0.096 |
| 2 | j=1 | 0 | 10⁹ | 45 of 240 | −119 |
| 2 | j=1 | 3·10⁴ | 10⁹ | 0 of 240 | 0.026 |
| 2 | j=3 | 0 | 10⁹ | 28 of 160 | −5237 |
| 2 | j=3 | 10⁷ | 10¹⁶ | 0 of 160 | 0.017 |
| 2 | j=−2 | 0 | 10⁹ | 33 of 160 | −188 |
| 2 | j=−2 | 10⁷ | 10¹⁶ | 0 of 160 | 0.054 |

So the correction term 𝓋 is really needed, and the order of the constants in the text works. The sub-mean-value inequality of 𝓊 was tested on 5·150 circles, also on circles which cross {y = 0} or are centred at z = 0; there was no violation. (This last test is weak: it does not detect a missing 𝓋.)

**Dual form of Corollary 1.2 on annuli (log-periodic partitions), linear programs.** Two sets (outer and inner circle): c = 0, as it must be. Three sets: c between 0.309 and 0.702 for 16 partitions. An adversarial search at degree 16 went down to 0.09, but this was an effect of the low degree: the same partitions give 0.26–0.30 at degree 32, 0.30–0.355 at degree 48 and 0.31–0.36 at degree 64.

**Appendix and Lemma 5.1.** Random tests of (1), (2), (6) and of the kernel in Lemma 5.1 (L^1 norm ≤ 1.44, the text claims ≤ 3): no violation.

## 7. Literature

| Source | What I read | Result |
|---|---|---|
| Kania, Lewicki, arXiv:2610.14121v2 (25 November 2026) | all 18 pages | quoted correctly |
| Wojtaszczyk, Studia Math. 65 (1979), 147–173 (scan) | pp. 147–155, 166–171 | Prop. 1.2 (p. 150), Cor. 1.6 (p. 152), Thm 1.7 (p. 153), Thm 4.3 (p. 168) correct; Cor. 4.7: see F1 |
| Zippin, Israel J. Math. 39 (1981), 359–364 | bibliographic data only; not openly available to me | data agree |
| Zippin, Israel J. Math. 48 (1984), 255–256 | all | see F6 |
| Heinrich, J. reine angew. Math. 313 (1980), 72–104 (scan) | pp. 86–90 | see F2 |
| Barrett, Ann. Inst. Fourier 40 (1990), 357–370 | all | Theorem 1, p. 357: quoted correctly in [III, Section 10] |
| Raghupathi, dissertation, 2008 (cited in [III, Section 10]) | pp. 77–82 | Propositions 4.2.10, 4.2.11 (p. 78) and Corollary 4.2.16 (p. 81): quoted correctly |
| Diller, *Failure of weak holomorphic averaging on multiply connected domains* (author's version; Math. Z. 1994) | all | used in Section 5 only |
| Michael, Pełczyński, Illinois J. Math. 11 (1967) | not openly available to me | see F7 |

## 8. Limits of this audit

* I took from [I] as given: Theorems 1 and 6 and the facts (W), (P), (LR). Of [I] I checked again only the proof of Proposition 2.1. [II] is used in my part only in comments.
* Theorem 15(e) belongs to another auditor. The statement on ker P in Theorem 14 depends on it.
* The supplement proves no estimate for δ(n,η) and no dichotomy for a fixed norm > 1. It says so itself (Section 8).
