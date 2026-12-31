*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-INVARIANT-COMPLEMENTED-SUBSPACES.md`, Sections 2 to 5. It found nothing that must be corrected. Of its optional remarks, R2, R3 and R4 are carried out in the published version; R1 is mentioned there after the proof of Proposition 12, and R5 in Sections 1 and 8. The auditor has not seen two pieces of the published version, which were added later: the part "What is new" of Section 1 and the remark on the bidisc in Section 4. The programs are in `checks/audit-a`. sha256 of the original report: 09f41505ff62587328ade4c9d532706ed4a5215a7ebd6a5f962f21d9c0c7535c.*

# Audit A of "Subspaces ℓ_∞^k of proportional dimension in invariant complemented subspaces of ball and polydisc algebras": Sections 2 to 5 (Lemmas 5 to 11, Proposition 12, proof of Theorem 1)

Object: the audited version of `NOTE-INVARIANT-COMPLEMENTED-SUBSPACES.md`, 30269 bytes, sha256 `9cbb029a1bb9a5e7e151d3f06a297ad1060b7193d2bb6a9eb884b4996741c5de` (checked before reading).
I did not look at any other report or at the author's working folder.

## 1. Verdict

**Sections 2 to 5 as a whole: VALID.** I found no gap, no wrong constant and no sentence in Sections 2 to 5 that says more than is proved. Nothing has to be changed for correctness. The remarks in Section 3 are optional.

| Item | Verdict |
|---|---|
| Lemma 5 | VALID |
| Lemma 6 (converse part of Theorem 1) | VALID |
| Lemma 7 (a) and (b) | VALID |
| Lemma 8 | VALID |
| Lemma 9 | VALID |
| Lemma 10 | VALID |
| Lemma 11 | VALID |
| Proposition 12 | VALID |
| (5.1) to (5.4) and the checks (i) to (iv) in Section 5 | VALID |
| Theorem 1, both directions | VALID |
| Corollary 2 (a projection onto E has trace n, so it follows from Theorem 1) | VALID |

The most critical step is the localization: Lemma 9, Lemma 10, Proposition 12. In 4.1 and 4.2 below I give a second derivation for all D, and for D = 1 a third one that uses nothing from Section 4 of the text.

No constant is used before it is chosen. In Lemma 9, m, J and c_1 are fixed before φ. In Section 5 the order is ε, then A_i, then T, then B and η. All constants depend only on M, τ and m_1,…,m_d. No largeness of n is used: for small n the statements reduce to dim F ≥ 1.

## 2. Line by line

### Lemma 5

* **t, β.** On Σ∖U_z we have |T| ≤ t, so this part contributes at most tB = ηn/2 to (iv). By (iii), ∫\_{U_z}|T| ≥ (ηn/2)/(Bn) = η/(2B) = β. Correct.
* **σ(U_z).** At most B/t = 2B²/(ηn). (2.2) needs only |T(z,ζ)| = |T(ζ,z)|. Correct.
* **N.** N−1 ≤ ηn/(4B²) gives (N−1)·2B²/(ηn) ≤ 1/2, and N ≥ ηn/(4B²). If N = 1 there are no other points, and nothing is needed.
* **Expectation.** For fixed ζ the factor 1(ζ∈U_{θ_k})|T(θ_k,ζ)| depends only on θ_k, and the factors 1(ζ∉U_{θ_l}), l ≠ k, depend only on the other points. So the expectation factorizes, and Π(1−p) ≥ 1−(N−1)p. Fubini is allowed also for non-metrizable Σ, because T is a finite sum of products u_j(z)v_j(ζ) and so is measurable for the product σ-algebra.
* **A_k, ω_k.** U_z is open, so A_k is a Borel set. On A_k we have |T(θ_k,ζ)| > t > 0, so the sign is defined and Borel.
* **𝒦.** Nβ/2 ≤ |𝒦|B + Nβ/4 gives |𝒦| ≥ Nβ/(4B) > 0. Correct.
* **x_k ∈ E.** ζ → T(·,ζ) = Σ_j v_j(ζ)u_j is a norm continuous map into the finite-dimensional space E. Its integral against a bounded Borel function is in E.
* **R.** The event k ∈ R is independent of the other choices, so the probability is p·P(Σ_{l∈R,l≠k}|x_l(θ_k)| > κ/2) ≤ p·(2/κ)·pB = p/2. Correct. R' ≠ ∅ because its size is at least a positive number.
* **Final constants.** (β/(32B))(β/(4B))(ηn/(4B²)) = η³n/(2048B⁶) and 2B/κ = 8B/β = 16B²/η. Correct.
* **Norm.** The maximum principle, applied ball by ball, shows that the norm in X of a polynomial is its supremum over Σ. So F ⊂ E has the norm of X.

### Lemma 6

Correct. The extension of u is by Hahn–Banach in each coordinate, Q = u^{-1}ũ is a projection onto F with norm ≤ λ, and Q|\_E is a projection of E onto F, so its trace is dim F. Invariance of E is not needed.

### Lemma 7

* **Restriction to Σ** is injective on polynomials, so H_k can be considered in L²(σ).
* **Stabilizer.** A monomial z^a is multiplied by e^{is(|a^{(i)}|−a^{(i)}\_1)} under the maps used in the text. So only monomials with a^{(i)} = (k_i,0,…,0) occur in K_V(·,e). For m_i = 1 the condition is empty, and K_V(·,e) contains only (z^{(i)})^{k_i} by homogeneity.
* **"This space does not depend on V".** K_V(·,ζ) = cΠ⟨·,ζ^{(i)}⟩^{k_i} with c ≠ 0, so V is the span of functions that are defined without V. H_k itself is one of the possible V. Correct. The trace gives c = w(k).
* **E ⊂ H^∞.** E is a finite-dimensional space of functions on Ω. Pointwise convergence is a Hausdorff vector topology on it, hence equal to the norm topology. So t → f_t is norm continuous in E, and f_k is a Riemann integral in E. All homogeneous parts of f − Σf_k vanish, so E consists of polynomials.
* **Averages.** They are taken only for polynomials f, where u → f∘u is continuous into a finite-dimensional space. Q_0(f∘v) = (Q_0f)∘v follows from invariance of the Haar measure (put w = vu). Q_0 maps H_k into E∩H_k, and it is scalar there by (a).
* **Measure on 𝕋^d.** The map z → (z_1^{(1)},…,z_1^{(d)}) sends Ω onto 𝔻^d, so ‖f‖\_X = sup_{𝔻^d}|g| = sup_{𝕋^d}|g|. Evaluation at e gives Σ_{k∈Λ}q_0(k)ĝ(k). For k ∉ Λ this yields ∫e^{ik·t}dν = 0 = q_0(k), as needed for (3.1) on all of ℕ^d.
* **Real part.** The transform of μ_0^\* is the conjugate of that of μ_0. So μ̂ = Re q_0, ‖μ‖ ≤ M, |q| ≤ M, and Σqw = Re tr ≥ τn. Correct.

### Lemma 8

* The mixed terms are 2c Re(f\bar χ\bar g) and −2c Re(gχ\bar f), and they cancel. So |f_j|²+|g_j|² = (1+c²)(|f_{j−1}|²+|g_{j−1}|²).
* In the expansion one passes from g to f with the factor cχ and from f to g with −c\bar χ. Starting in g and ending in f there are s (odd) changes, (s−1)/2 of them of the second kind. This is the stated formula.
* (4.2) is proved for each i separately, so different directions in different coordinates do no harm. Repeated elements do no harm, since everything is a formal identity.
* Even more is true: ℓ_i of the alternating sum lies between ℓ_i(a_{j_1}) and ℓ_i(a_{j_s}).

### Lemma 9

* J_D → J_{D−1} → … → J_0 = m: one application of Erdős–Szekeres for each ℓ_i. "Monotone" is meant in the weak sense, for which the theorem holds with (r−1)²+1.
* By linearity, the left side of (4.1) is cΣφ(a_j) plus terms with s ≥ 3. These vanish if no alternating sum with s ≥ 3 lies in S. The first part is ≥ c·m·α = αm^{1/2}. The contradiction with m > eB²/α² is correct.
* One set I serves at least 2^{−J}|𝒯|^J tuples. The other J−s coordinates are free, so at least 2^{−J}|𝒯|^s s-tuples are good. Correct.
* **Trivial alternating sums** (a − a + b): they are counted, and this is harmless. Lemma 10 uses only the number |ℛ|. A trivial tuple has two equal entries at positions of opposite parity, so there are at most ((s²−1)/4)|𝒯|^{s−1} of them. For large 𝒯 this is less than c_1|𝒯|^s. If they alone are enough, then c_1|𝒯| ≤ (s²−1)/4, hence ϑ'n < 1, and Lemma 10 asks for one element only.

### Lemma 10

* Each side has r = (s+1)/2 terms: t_0,t_2,…,t_{s−1} and t_1,t_3,…,t_s. The largest term is at most the sum of the other side, hence at most r times its largest term. This gives (4.3).
* At most (s+1)² pairs (j,j'), with j ≠ j', so one of them is not 0. Since α > 0, 𝒯 ⊂ S, so t_l ∈ S also for l ≠ 0.
* Number of tuples with a given pair (t_l,t_k): for l = 0, s−1 entries in 𝒯 with one relation, so ≤ |𝒯|^{s−2}. For l ≠ 0, t_0 and s−2 entries in 𝒯, and t_0 is determined, so ≤ |𝒯|^{s−2}. For s = 3 both numbers are |𝒯|. Correct.
* The interval [x,r²x], x > 0, meets at most ⌊log₂(r²x)⌋ − ⌊log₂x⌋ + 1 ≤ 2log₂r + 2 dyadic intervals. If ℓ_i(a) = 0 then ℓ_i(b) = 0, so I = {0}. If ℓ_i(a) > 0 then ℓ_i(b) > 0, so {0} does not occur. Correct.

### Lemma 11

* Γ is discrete, so γ → e^{−iℓ_i(γ)t} is a character for every homomorphism ℓ_i: Γ → ℝ. The topology of G is pointwise convergence on Γ, so t → x_t is continuous.
* The image of a finite measure on ℝ under a continuous map into G is regular, also if G is not metrizable: images of compact sets are compact, and inner regularity on ℝ carries over.
* h_I = 1 for |x−c| ≤ r, that is on [2r,4r] = [2^p,2^{p+1}], and h_I = 0 for x ≤ c−2r = r. The norm is ≤ 2+1.
* For I = {0}: by duality the transform of the Haar measure of (ker ℓ_i)^⊥ is the indicator function of ker ℓ_i.

### Proposition 12

Lemma 9 needs a real function with finite support and the lower bound φ ≥ α only on 𝒯. Negative values of φ elsewhere are allowed, since only the values at points of 𝒯 and outside S enter the proof. φ_i is real, supp φ_i ⊂ S, and φ_i = φ ≥ α on 𝒯_{i−1}. So the hypotheses hold in every step. In fact the cut-offs are not needed at all, see R1.

### Section 5

* z^a ∈ H_{ρ(a)}, so #{a : ρ(a) = k} = w(k) and |S| ≤ Σ_{Λ}w(k) = n.
* ∫e^{−ia·s} with respect to the image of μ is ∫e^{−iρ(a)·t}dμ(t) = μ̂(ρ(a)). Correct.
* τn ≤ Σφ ≤ M#{φ ≥ τ/2} + (τ/2)n gives #{φ ≥ τ/2} ≥ τn/(2M). Correct.
* An interval [2^p,2^{p+1}) that contains an integer has p ≥ 0. So b_j is an integer, and b_j ≤ a_j ≤ 2b_j. The set of these a is not empty, because εn > 0.
* (5.1): each such a has ρ(a) ∈ Λ', and each k ∈ Λ' is counted at most w(k) times. Correct.
* (5.2): the quotient of the binomials and both bounds are correct. A = 0: h = 1, ψ(0) = 1, ψ(k) = 0 for k > 0. m = 1: ψ(k) = (k+1)/(A+1) for k ≤ 2A, and ψ ≤ 2.
* (5.3): ∫|⟨z,ζ⟩|^{2k}dσ_m = 1/N_k, orthogonality, d_k ≤ N_k and Σ_{k≤K}N_k = C(K+m,m) are correct. The bound (2m)^m does not depend on A or z.
* (5.4) follows from (3.1), since only k ∈ ℕ^d occur in ℋ.
* (i) q and ψ are real, and K_k(ζ,z) is the conjugate of K_k(z,ζ). (ii) is uniform in z because (5.3) holds for every z ∈ S_m and e^{−it}z ∈ Σ. (iii) and (iv) are correct, and (iv) holds for every z.
* So B = MΠC_{m_i} ≥ 1 and η = (τ/2)²Πc_{m_i}²ε ≤ 1 are admissible in Lemma 5.

## 3. Optional remarks (none is needed for correctness)

**R1. The cut-offs in the proof of Proposition 12 are superfluous.** Lemmas 9 and 10 allow every nonempty 𝒯 ⊂ {φ ≥ α}. So Lemma 10 can be applied to φ itself and to 𝒯_{i−1}. Lemma 11 is then needed only for Theorem 3. Possible text:

> *Proof.* We show by induction on i that there are I_1,…,I_i ∈ 𝒟 such that 𝒯_i = {γ : φ(γ) ≥ α, ℓ_j(γ) ∈ I_j for j ≤ i} has at least ϑ_in elements, where ϑ_i > 0 depends only on B_0, α, ϑ_0, D. For i = 0 this is the hypothesis. If it is true for i−1, apply Lemma 10 to φ, 𝒯 = 𝒯_{i−1} and ϑ = ϑ_{i−1}. This gives I_i. Take ε = ϑ_D. ∎

**R2. Lemma 5.** One could say why T is assumed to be a finite sum of products: it makes T measurable for the product σ-algebra, so that Fubini's theorem applies when Σ is not metrizable (needed for Theorem 3).

**R3. Lemma 7(b).** Two half-sentences would help: E now consists of polynomials, so 𝒰 acts continuously on E (continuity of the integrand of Q_0f), and |q| ≤ M because |μ̂| ≤ ‖μ‖.

**R4. Section 5, Step 1.** "Since a_j is an integer, p ≥ 0, so b_j is an integer" is clearer.

**R5. One ball.** For d = 1, Corollary 2 has a short proof without Section 4 (Section 4.3 below): the number of homogeneous components of E is at most e^{CM}. The author may want to say that the new difficulty in Corollary 2 is the case of several blocks z^{(i)} (d ≥ 2). Theorem 1 with τ < 1 is not covered by this shortcut.

## 4. Second derivations

### 4.1 Proposition 12 for all D: direct proof by contradiction

Let m be the least integer > eB_0²/α². Let J be such that every sequence of J elements of Γ has a subsequence of m elements along which all ℓ_i are monotone. Put R = (m+1)/2, κ(ϑ) = ϑ²/(2^JR²), ϑ⁺ = κ(ϑ)/(2+2log₂R) and 𝒯_0 = {φ ≥ α}.

**Step 1.** *For all t_1,…,t_J ∈ 𝒯_0 there is I = {i_1<…<i_s}, s odd, 3 ≤ s ≤ m, with t_I := t_{i_1} − t_{i_2} + … + t_{i_s} ∈ S.*

Take a subsequence a_1,…,a_m on which all ℓ_i are monotone, a_{m+1} := 0, c = m^{−1/2}. Let w_j = χ_{a_j−a_{j+1}}(x), P = [[1,−c],[c,1]], y^{(0)} = (1,0)^T and y^{(j)} = diag(1,w_j)Py^{(j−1)}. P is (1+c²)^{1/2} times a rotation, so |y^{(m)}|² = (1+1/m)^m < e. The second component of y^{(m)} is

f = Σ_N p(N)χ_{v(N)}, N ∈ {0,1}^m, N_m = 1, N_0 := 0, p(N) = c^{#up}(−c)^{#down}, v(N) = Σ_jN_j(a_j−a_{j+1}).

If N has its steps at j_1<…<j_s, then s is odd and v(N) = a_{j_1}−a_{j_2}+…+a_{j_s}. For fixed i the numbers ℓ_i(a_j−a_{j+1}), j < m, have the same sign. So ℓ_i(v(N)) lies between ℓ_i(a_m) and ℓ_i(a_1), and it is ≥ 0. So f has all frequencies in Γ_+ and ‖f‖\_∞ < √e. The N with one step contribute cχ_{a_j}. If no v(N) with s ≥ 3 were in S, (4.1) would give αm^{1/2} ≤ B_0√e, which is false.

**Step 2.** *Let 𝒯 ⊂ 𝒯_0, |𝒯| ≥ ϑn > 0, and fix i. Write g ~ h if R^{−1}ℓ_i(g) ≤ ℓ_i(h) ≤ Rℓ_i(g). Then N(g) := #{t ∈ 𝒯 : t ~ g} ≥ κ(ϑ)n for some g ∈ S.*

Suppose N(g) < κn for all g ∈ S. Let t_1,…,t_J be independent and uniform in 𝒯. For I as in Step 1 let E_I be the event t_I ∈ S, and put t_0 = t_I. On E_I,

ℓ_i(t_0)+ℓ_i(t_{i_2})+…+ℓ_i(t_{i_{s−1}}) = ℓ_i(t_{i_1})+ℓ_i(t_{i_3})+…+ℓ_i(t_{i_s}),

with r = (s+1)/2 ≤ R terms ≥ 0 on each side. So t_a ~ t_b for one of the r² ≤ R² pairs (a,b) on opposite sides.

* If a, b ≠ 0: given t_b ∈ 𝒯 ⊂ S, the probability of t_a ~ t_b is < κn/|𝒯| ≤ κ/ϑ².
* If a = 0: choose c ∈ I, c ≠ b. For fixed g ∈ S and fixed t_e (e ≠ c) at most one value of t_c gives t_I = g. So P(t_I = g, t_b ~ g) ≤ N(g)/|𝒯|². The sum over the at most n elements g of S is < κn²/|𝒯|² ≤ κ/ϑ².

So P(⋃E_I) < 2^JR²κ/ϑ² = 1. By Step 1 this probability is 1. Contradiction.

**Step 3.** The elements t ~ g lie in {ℓ_i = 0}, or in at most 2+2log₂R dyadic intervals. So some I_i ∈ 𝒟 contains ℓ_i(t) for at least ϑ⁺n elements t ∈ 𝒯. Apply this for i = 1,…,D to 𝒯_{i−1} and put 𝒯_i = {t ∈ 𝒯_{i−1} : ℓ_i(t) ∈ I_i}, ϑ_i = ϑ_{i−1}⁺. Then ε = ϑ_D. ∎

### 4.2 Proposition 12 for D = 1, Γ = ℤ, ℓ(k) = k: a proof that shares nothing with Section 4 of the text

**One-sided McGehee–Pigno–Smith inequality.** *Let μ be a complex measure on 𝕋 with μ̂(j) = 0 for all j ∈ ℕ∖{λ_1>…>λ_N}, λ_N ≥ 0. Then Σ_k|μ̂(λ_k)|/k ≤ C_0‖μ‖ with C_0 = 28.* Nothing is assumed about μ̂(j) for j < 0.

*Proof.* Let S_0 = {1}, S_1 = {2,…,5}, … be consecutive blocks with |S_l| = 4^l (the last one, S_r, may be incomplete). Let |ε_k| = 1 and f_l = 4^{−l}Σ_{k∈S_l}ε_ke^{iλ_kx}. So ‖f_l‖\_∞ ≤ 1 and ‖f_l‖\_2 ≤ 2^{−l}. If |f_l| = Σa_ne^{inx}, put h_l = a_0+2Σ_{n>0}a_ne^{inx}. Then Re h_l = |f_l| and ‖h_l‖\_2 ≤ √2·2^{−l}. Since |f_l| is Lipschitz, all series converge absolutely. Let F_0 = f_0, F_l = F_{l−1}e^{−h_l/4}+f_l and F = F_r = Σ_lf_lE_l with E_l = exp(−(h_{l+1}+…+h_r)/4).

* |F| ≤ C_1 = 1/(1−e^{−1/4}) < 4.53, because x ≤ C_1(1−e^{−x/4}) on [0,1].
* f_lE_l has no frequencies below min{λ_k : k ∈ S_l}. So F has its spectrum in [λ_N,∞), and for k ∈ S_l only the f_jE_j with j ≥ l contribute to F̂(λ_k). Therefore |F̂(λ_k)−4^{−l}ε_k| ≤ Σ_{j≥l}‖f_j‖\_2‖E_j−1‖\_2 ≤ Σ_{j≥l}2^{−j}·(√2/4)·2^{−j} = (√2/3)4^{−l} < ½4^{−l}.
* ∫F(−x)dμ(x) = Σ_kF̂(λ_k)μ̂(λ_k). Choose ε_k as the conjugate sign of μ̂(λ_k). Then C_1‖μ‖ ≥ ½Σ_k4^{−l(k)}|μ̂(λ_k)| ≥ (1/6)Σ_k|μ̂(λ_k)|/k, since 4^l < 3k for k ∈ S_l. ∎

**Localization.** Let φ: ℕ → ℝ have support S, |S| ≤ n, ‖φ‖\_\* ≤ B, 𝒯 = {φ ≥ α}, |𝒯| ≥ ϑn, and let every element of 𝒟 contain fewer than εn elements of 𝒯, where 8ε < ϑ. Let I^{(0)} = {0}, I^{(p)} = [2^{p−1},2^p), let p(t) be the index of t, and s_p = |S∩I^{(p)}|. Apply the inequality to φ times the de la Vallée-Poussin multiplier that is 1 on [0,2^P] and 0 from 2^{P+1} on (norm ≤ 3), with P = p(t'), and sum over t' ∈ 𝒯:

(∗) Σ_{t,t'∈𝒯, p(t)≤p(t')} 1/σ(t,t') ≤ 3C_0Bn/α, σ(t,t') = s_{p(t)}+…+s_{p(t')+1}.

Let 8ε/ϑ ≤ u ≤ 1. Call p heavy if s_p > un/2. There are fewer than 2/u heavy p. The set 𝒯' of all t for which p(t) and p(t)+1 are not heavy has at least ϑn − (4/u)εn ≥ ϑn/2 elements. Divide the indices p greedily into at most 5/u consecutive groups, each a single heavy index or of S-mass ≤ un/2. For t,t' ∈ 𝒯' in one group with p(t) ≤ p(t') we have σ(t,t') ≤ un. By Cauchy–Schwarz there are at least ½(ϑn/2)²/(5/u) = ϑ²n²u/40 such pairs. As 1/σ ≥ n^{−1}∫\_{σ/n}^1u^{−2}du, the left side of (∗) is at least (ϑ²n/40)log(ϑ/(8ε)). So ε ≥ (ϑ/8)exp(−120C_0B/(αϑ²)). ∎

### 4.3 Corollary 2 for one ball without Section 4

For E = ⊕\_{k∈Λ}H_k ⊂ A(B_m) with a projection of norm ≤ M, Lemma 7(b) gives 1_Λ = μ̂ on ℕ with ‖μ‖ ≤ M. By 4.2, Σ_{k≤|Λ|}1/k ≤ C_0M, so |Λ| ≤ e^{C_0M}. So E contains some H_N with w(N) ≥ e^{−C_0M}n. For T = K_N on H_N we have ∫|K_N(z,ζ)|dσ(ζ) = Π_{j=1}^{m−1}(N+j)/(N/2+j) ≤ 2^{m−1}, |K_N| ≤ w(N) and ∫|K_N|²dσ(ζ) = w(N). Lemma 5 with B = 2^{m−1}, η = 1 gives the conclusion.

### 4.4 Lemma 5: deterministic choice of the points

Choose θ_1,θ_2,… one after the other and let V_j = U_{θ_1}∪…∪U_{θ_j}, so σ(V_j) ≤ 2jB²/(ηn). By (i) and (ii), the average over θ of ∫\_{U_θ∩V_j}|T(θ,ζ)|dσ(ζ) is at most Bσ(V_j) ≤ 2jB³/(ηn). This is ≤ β/2 for j ≤ η²n/(8B⁴). So there is θ_{j+1} with ∫\_{A_{j+1}}|T(θ_{j+1},ζ)|dσ(ζ) ≥ β/2, where A_{j+1} = U_{θ_{j+1}}∖V_j. The A_j are disjoint. The rest of the proof is unchanged, with κ = β/2 and at least η²n/(8B⁴) indices. It gives dim F ≥ η³n/(256B⁶) and distance ≤ 8B²/η. This confirms Lemma 5.

## 5. Numerical and exact tests

These are tests, not proofs. The programs `t1` to `t8` are in `checks/audit-a`.

* **Theorem 1 in A(𝔻²)**, span of the monomials of degree N = 3·2^p, up to N = 24576 (`t2`). Kernel T of Section 5, sets A_k, 𝒦, R', F. ‖T‖\_{L¹} ≤ 2.62 (bound of the text 16), η = 1. All inequalities of Lemma 5 hold. Without random thinning, dim F ≈ 0.03n for large N. The computed bounds for the distance from ℓ_∞^{dim F} lie between 1.0 and 38.1 over all runs (bound of the text 91 to 109).
* **Localization is needed** (`t5`). For de la Vallée-Poussin weights on ℕ^d the L¹ norm of Σq(k)e^{ik·x} grows (d = 1: 2.0 to 3.8; d = 2: 3.2 to 7.0), and ‖T‖\_{L¹} stays at about 1.13 and 2.30. A signed q was also tested.
* **Ball B_2** (`t5`): H_N with N = 100, 400, 1600 (`dim F ≈ 0.06n`, sampled distance bounds ≤ 19, text 64), and a multiplier on A(B_2).
* **Lemma 8** (`t1`, `t4`): 400 random monotone sequences in ℕ^D, D ≤ 3, mixed directions and repetitions: recursion = alternating sum exactly. For a chain without relations a linear program gives the upper bounds 1.155, 1.302, 1.435, 1.557 for the norm of φ = 1 on the chain, m = 3,…,6. The test function of Lemma 8 (with optimal c) gives the lower bounds 1.155, 1.299, 1.431, 1.553. So the lemma is practically sharp.
* **Lemma 9** (`t3`, `t7`): ‖φ‖\_\* computed by linear programming for 16 sets (random, lacunary, intervals, boxes, hyperbolic cross, functions with negative values) is always at least the lower bound from Lemma 8. Random sets of 30, 100 and 300 points with coordinates below 10^{12} contain only the trivial triples a−a+b. Random sets of 100 to 10000 points contain monotone chains of length 18 without any alternating sum in S (all 2^{17}−18 sums checked exactly), so their norm is ≥ 2.6. The longest monotone chains have 20 to 201 elements, so the lower bound grows with the set as long as these chains have no alternating sum in S. In boxes, all 900 random chains had an alternating sum in S. This is what Lemma 9 says.
* **Lemma 10** (`t4`): every counting step checked by brute force for s = 3 and 5, D = 1, 2, also with zeros.
* **Attempt to break Proposition 12**, D = 2 (`t6`): φ ≥ 1 on P+1 boxes [2^p,2^{p+1})×[2^{P−p},2^{P−p+1}), support in slightly larger boxes. The minimal ‖φ‖\_\* (linear program on a grid) is 1.00, 1.62, 2.23, 2.76 for 1, 2, 3, 4 boxes. For the single middle box it is 1.00, 1.08, 1.17, 1.32. The norm grows with the number of boxes, as the proposition predicts.
* **Lemma 5** (`t8`): 400 random finite probability spaces with non-uniform measure and complex kernels, expectations computed exactly. All inequalities are true.
* **(5.2), (5.3)** (`t1`, `t5b`): exact rational arithmetic for m ≤ 5 and twelve values of A between 0 and 33. Direct quadrature agrees with the formula in the proof of (5.3) to six digits (m ≤ 3, A ≤ 128).

## 6. Limits of this audit

* I could not read [B1] (Acta Math. 152): the publisher pages answered with a bot check. Nothing in Sections 2 to 5 depends on it. The statements about it in Sections 1 and 9 are not checked here.
* Sections 1 and 6 to 9 are not part of this audit. I read them once and noticed no error, but this is not a verdict.
* The constants of Proposition 12 are far too small for a direct numerical test. The tests above check the individual steps and the qualitative behaviour.
