*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-TWO-FREQUENCIES.md`; Findings 1 to 7 are corrected in the published version, and the optional Remark 8 (Section 5.4) is Remark (2) at the end of Section 12 there. The programs are in `checks/two-frequencies-audit-a`. sha256 of the original report: 7750f71e70d31696e70d12e8e44566b67a0614b60869aa6f289cf52516b6d019.*

# Audit A of `NOTE-TWO-FREQUENCIES.md`: Sections 1, 2, 3, 10, 11, 12, 13

30 December 2026. Object: the first version of `NOTE-TWO-FREQUENCIES.md`, 99390 bytes, sha256 e0ce66d1f5132dd8641ed743be670e0767bb965f6d6485ad21f3e3fbdcfbbcfb (checked). Notation is that of the object.

## 0. Result

**My part as a whole: VALID WITH MINOR FIXES.**

- Every lemma, proposition, theorem and corollary of my part is correct as stated. I found no gap, no circular choice of constants, and no unstated smallness or genericity assumption.
- The minor fixes are three places in Section 3 (two in the derivation of (F2), one for small n in (F3)) and a few remarks on wording. None of them changes a statement, a hypothesis or a constant that is used later.
- Theorem 1 and Corollaries 2 to 4 use Theorem 5, whose proof (Sections 4 to 9) was checked by the other auditor (`AUDIT-B-TWO-FREQUENCIES.md`). For these items my verdict is about Section 13 and about what Section 13 takes from Theorems 5 and 6. I read Sections 4 to 9 only for the interface (Section 7 below).
- I give second derivations of the steps I consider most critical: Proposition 10.4 (iv), (v), (vii); Lemma 11.1 (d); (F1) and (F2) with uniform constants; 12.3 without (F3); 12.6.

## 1. Verdicts

| Item | Verdict | Remark |
|---|---|---|
| Section 1 (model, class 𝒰_∞, 𝖣, 𝓔₊(ω), (1.1)) | VALID | Finding 5 (wording) |
| Section 2, statements of Theorems 1, 5, 6, Corollaries 2, 3, 4, (LD₂) | VALID | agree with what is proved |
| Section 2, "Small sets of excluded frequencies" | VALID | true as written; it says less than its title, Finding 4 |
| Section 2, comparison with equal frequencies | VALID | HΨ = 0 checked |
| Section 3, (Q6) | VALID | |
| Section 3, (F1) | VALID | |
| Section 3, (F2) and its derivation | VALID WITH MINOR FIXES | Findings 1, 2 |
| Section 3, (F3) | VALID WITH MINOR FIXES | Finding 3 (only small n, which are not used later) |
| Section 3, determinants do not vanish identically | VALID | |
| Lemma 10.1 | VALID | |
| Lemma 10.2 | VALID | |
| Lemma 10.3 | VALID | |
| Proposition 10.4 | VALID | c₁ depends only on c |
| Remarks after 10.4 | VALID WITH MINOR FIXES | Finding 6 (not used) |
| Lemma 11.1, (11.4) | VALID | the number 2J is attained in numerical examples |
| Lemma 11.2 | VALID | |
| (11.6), Lemma 11.3, Lemma 11.4 | VALID | |
| Theorem 6 (Section 12) | VALID | |
| Theorem 1 (13.1), given Theorem 5 | VALID | |
| Corollary 2 (13.2) | VALID | |
| Corollary 3 (13.3) | VALID | complete proof of positivity at large coupling |
| Corollary 4 (13.4) | VALID | |
| **Part as a whole** | **VALID WITH MINOR FIXES** | |

## 2. Findings

None of the findings affects the truth of a result.

**Finding 1. Section 3, "(F2) with uniform constants", last sentences. A half sentence is missing.** Formula (3.31) of Goldstein–Schlag controls the deviation of the two sums from *their mean* N(2L_{2ℓ}−L_ℓ), not from NL. One has to say why N(2L_{2ℓ}−L_ℓ) ≥ NL−Cℓ. Seriousness: minor; the missing line is immediate. Corrected text:

> "… there log‖M_N‖ is, up to O(ℓ), a difference of two sums of shifts of ℓ^{−1}log‖M_{2ℓ}‖ and ℓ^{−1}log‖M_ℓ‖ (as in their (4.3)). The mean of this difference is N(2L_{2ℓ}−L_ℓ). If we integrate the identity over x (on the exceptional set all terms are ≤ CN), we get N(2L_{2ℓ}−L_ℓ) ≥ NL_N−Cℓ ≥ NL−Cℓ. So (3.31) for the two sums gives (F2) for C(log N)^A ≤ H ≤ cN, if ℓ = ⌈c₀H⌉ with a small constant c₀."

**Finding 2. Same paragraph. Two constants.** (a) "By Dini's theorem L_n ≤ L+γ/100 for n = 2^k large, and by subadditivity for all large n": subadditivity gives L_n ≤ L_{2^k}+2^kB/n, so L+γ/50 for all large n. This is enough for the avalanche principle. (b) The range "H ≤ N" should be "H ≤ cN", because the blocks must be shorter than N. For cN < H ≤ NL use H = cN and change the constant; for H > NL the set is empty, because log‖M_N‖ ≥ 0. Seriousness: cosmetic.

**Finding 3. Section 3, "For small n the estimates are trivial if C₀ is large".** This is clear for (F1) and (F2). For (F3) one needs a bound that is uniform in e, and "not identically 0" for each single e is only the first half of the argument. Seriousness: cosmetic, because Section 12 uses (F3) only for n = 2M+1 with M large. Corrected text (or restrict (F3) to n ≥ n₀):

> "For (F3) and n ≤ n₀: D_n(x,e) is continuous and, for fixed e, real analytic and not identically 0 in x. By compactness there are k and τ > 0 such that for all e with (e,0) ∈ 𝖪, all x ∈ [0,1] and n ≤ n₀ one of the numbers |∂_x^jD_n(x,e)|, 0 ≤ j ≤ k, is ≥ τ. So |{x ∈ [0,1] : |D_n(x,e)| < s}| ≤ Cs^{1/k} uniformly in e, and (F3) holds for n ≤ n₀ if C₀ is large."

**Finding 4. Section 2, "Small sets of excluded frequencies".** The statement is true as written: outer measure is continuous along increasing sequences of arbitrary sets. But "[0,1]²∖𝖷 has outer measure ≥ 1−η" does not say that 𝖷 is small, unless ε₀(·,1) is measurable. It is measurable under the assumption made there, so the stronger sentence is also true. Seriousness: optional improvement. Proposed text:

> "… for all ω ∈ [0,1]² outside a set 𝖷 = 𝖷(θ,U,W) of outer measure ≤ η."

*Proof.* If 𝓔₊(ω) = R for all ω ∈ 𝖣, then 𝓔_1(ω) = [−E_max,E_max] =: 𝓔 does not depend on ω. (1) For fixed M, i the set of all (ω,θ,E,t) for which a function g as in (LD₂) exists is closed (g varies in a compact set of finite dimension). So for fixed θ, E the measure of the bad t is a lower semicontinuous function of ω, and the condition "≤ e^{−M^{1/2}}" is closed in ω. Hence the sets Ω₀^{(i)} in 4 (ii) are countable unions of relatively closed sets. (2) For fixed U, W, E, θ, n, i the number 𝒥 is continuous in (ω,θ,E) by (5.4), and "not M-good", "not fairly M-good" are open conditions. So (7.1)_M and (7.2)_M are closed conditions on ω, and {ω : 𝗆(ω) ≤ 𝗊} is relatively closed. (3) 𝖣 is a Borel set. So ε₀(·,1) is a Borel function on 𝖣∩[0,1)², and |{ε₀(·,1) < ε}| → 0 as ε → 0. ∎

**Finding 5. Section 1, "this is the class of [BK], Definition 2.1".** [BK] count the patterns in boxes [0,N−1]² for all N ≥ 2 and compare with N^{C_int}. The union over all C_int is the same class; for a fixed C_int it is the same up to a change of C_int. Corrected text: "this is, up to a change of C_int, the class of …". Seriousness: cosmetic.

**Finding 6. Two sentences about Section 10.** (a) Section 10, Remark (1): for ω₁ = ω₂ the *closed line on the torus* with slope a/b (in lowest terms) contains about 2L/max(|a|,|b|) of the points. A single segment in [0,1]² contains only about 2L/(max(|a|,|b|)(|a|+|b|−1)) of them. Corrected text: "the closed lines on the torus with rational slope a/b contain about L/max(|a|,|b|) of them". (b) Summary, second paragraph: "contains at most L^{0.7} of the points" is stronger than Proposition 10.4. Corrected text: "contains at most CL^{0.7} of the points, where C depends on ω and on the degree of the set". Seriousness: cosmetic, not used.

**Finding 7. Section 3, source of (F2).** The text says that Goldstein–Schlag, Ann. of Math. 154 (2001), was not read. An open preprint version exists: M. Goldstein, W. Schlag, *Hölder continuity of the integrated density of states for quasiperiodic Schrödinger equations and averages of shifts of subharmonic functions*, Preprint ESI 845 (23 February 2000). I read it. Its Theorem 7.1 is (F2), already with L and not L_n: mes{x : |n^{−1}log‖M_n(x,E)‖−L(E)| > δ} ≤ exp(−cδn+r_n), c = c(γ), r_n ≤ C(log n)^A. Its Theorem 5.1 is 0 ≤ L_n−L < C₀/n on compact intervals with L > γ. The dependence of the constants is stated (γ, |E|, V, ω). The proof of Theorem 7.1 is the derivation given in the object, and it uses neither that E is real nor that V is real. I recommend to cite it. Seriousness: none.

**Remark 8 (optional).** (F3) can be avoided completely, see 5.4. Then Theorem 6 rests only on (Q6), on the deviation theorem for sums of shifts of bounded subharmonic functions, and on the avalanche principle.

## 3. Results of the check for five groups of questions, (a) to (e)

**(a) Section 3.**
- *Diophantine condition.* (3.1) in Goldstein–Schlag 2005 is ‖nω‖ ≥ c/(n(log n)^a), a > 1. DC_♯ is contained in this class.
- *Numbers and content.* (3.2), (3.8), (3.28), (3.31), Proposition 3.3, Corollary 3.6, (4.1), (4.3), (4.4), Proposition 4.3, Corollary 4.4 exist with these numbers and say what the object says.
- *L > 0 on the whole line.* "inf_{E∈R}L(E) > γ" is indeed a standing assumption of their Section 3, and the object says so. I read their proofs (Lemmas 2.3 to 2.9, Propositions 2.10, 3.1, 3.4, Lemmas 3.2, 3.5, Corollary 3.6, Proposition 4.3): they fix one energy E, and the assumption enters only as L_n(E) ≥ L(E) ≥ γ at this energy, together with a bound for |E|. Proposition 4.3 even assumes only L(E) > 0. So the claim of the object is right. Independently of this, 5.3 below gives (F1) and (F2) on compact sets with L > 0 from two facts that contain no such assumption, and 5.4 removes (F3).
- *Complex energies, imaginary phase.* Corollary 4.4 allows E₁ ∈ C and |y| < ρ₀. The remark after (4.1) says that the proofs do not use that V is real. Both are quoted correctly.
- *L_n against L.* Lower bounds pass from L_n to L because L_n ≥ L. Upper bounds use L_n−L ≤ K_n/n. The derivation (compare n with n′ ∈ [n,n²] and the same ℓ, then sum over n, n², n⁴, …) is correct.
- *Derivation of (F2).* Correct after Finding 1; a complete version is in 5.3.
- *Identically vanishing determinants.* If D_n ≡ 0, then det M_n = 1 gives D_{n−1}(x)D_{n−1}(x+α) = 1, so D_{n−1} has the periods 1 and 2α and is ≡ ±1. Then D_{n+1} = −D_{n−1}, so M_{n+1} is ∓ the identity matrix for all x (the text says "triangular", which is also true), and L(e) = 0. Correct, also for n = 1.

**(b) Section 10.**
- *(iii), when is the first case possible?* Exactly when all vectors have m₂ = l₂ = 0, i.e. k₂ is constant along the run. Then (ii) allows at most three points. In the second case the τ_i are strictly increasing positive integers, because v₁(𝗐⁰) > 0.
- *(iv) for strictly concave curves and negative differences.* With f = −Θ₋ and the sign of the second coordinate changed, only differences D_k−D_l of the numbers D_k = s_k−f(t_k) enter. They are ≤ η in modulus in all cases. The integer vectors do not change; the wedge changes its sign, and Lemma 10.2 uses only its modulus. Correct.
- *Exponent.* Two independent computations give 2.02/3 = 0.6733… < 0.7.
- *c₁.* The conditions are c₁L^{−12} < κ = c(2L)^{−1.01}; 12c₁L^{−12}/κ < c(8L²)^{−5}; and (2L+1)²c₁L^{−12} ≤ 1. For all L ≥ 1 they follow from conditions on c₁ and c only.
- *Attempts to break it:* Section 6. No counterexample; the hypothesis on horizontal *and* vertical segments is necessary (a horizontal line contains 2L+1 points).

**(c) Section 11.**
- *J.* It is any integer with |L(e,y)−L(e,y′)| ≤ 2πJ|y−y′| on 𝖤×[−2y_b,2y_b]. It exists and is uniform by convexity in y, L ≥ 0 and continuity on a compact set.
- *Quantized acceleration* is not used anywhere, so there is no hypothesis of that theorem to check. Section 11 needs only the two inequalities (11.1). Evenness in y is not used either, so complex e is allowed.
- *Lengths and positions.* The intervals in Lemma 11.1 are arbitrary pairwise disjoint subintervals of [−M,M]. They enter only through |B_i| ≤ N and through the splitting of [0,N−1] into q bad and at most q+1 other intervals.
- *Boundary conditions.* Lemma 11.2 covers both ends by the four choices a ∈ {n−m,n−m+1}, b ∈ {n+m−1,n+m}, which are the four entries of M_{W_n}.
- *The number 2J* cannot be expected to be smaller: Section 6 has numerical examples with J = 1 and J = 2 and exactly 2J disjoint bad windows.

**(d) Section 12.**
- *Contour.* r₀ is chosen by compactness of 𝓔, before M, θ, t, E. For every e ∈ 𝒮_A one has r/2 ≤ r(e) ≤ 3r₀ with r = exp(−M^{0.85}). The set 𝒟 is a finite union of discs with real centres, its boundary consists of closed curves over the intervals of {G > 0}, and the residue theorem applies to each of them.
- *Distance from both spectra.* dist(z,𝒮_A) ≥ r(e)/3 and dist(E−z,𝒮_B) ≥ r(e) on Γ, both re-derived. Eigenvalues of A outside 𝒮_A may lie on Γ; they do no harm, because only (A−z)^{−1}P_A is used.
- *Non-real z.* In Case 1 only the distance to Σ₁, Σ₂ is used. In Case 2 z ∈ 𝖤₁ and E−z ∈ 𝖤₂, which are compact subsets of C on which L₁, L₂ > 0, and Section 11 is written for complex e.
- *Exceptional phases.* A does not depend on t, so 𝒳 is a union of at most 2M+1 open sets, each of measure ≤ C₀exp(−M^{0.8}/K_{2M+1}). Their sum is ≤ e^{−M^{1/2}} for large M.
- *Norm of g.* ≤ CM·36e^{2M^{0.85}} ≤ ¼e^{M^{0.95}}.
- *E near the edge of 𝓔₊(ω).* r₀, and with it all constants, gets worse when 𝓔 approaches the complement of 𝓔₊(ω). For a fixed compact 𝓔 ⊂ 𝓔₊(ω) everything is uniform. This is why Theorem 1 has the parameter δ.

**(e) Section 13.**
- *Null sets.* By Section 8 the set F depends on U, W and γ₃, not on 𝗊 or 𝓔(·). In 13.1 countably many δ = 1/k are used, so the null set can be chosen independent of δ. This independence is what allows δ′ = δ′(ω) in Corollary 4.
- *Measurability.* Statements for a.e. ω in a set that may be non-measurable are to be read with outer measure, as Section 1 says. This is consistent everywhere in my part. See also Finding 4.
- *ε₀(ω,δ).* For general δ it is ε₀(ω,1/k) with the smallest k ≥ 1/δ, and 𝓘_δ ⊂ 𝓘_{1/k}. Correct. K′ is a compact subset of the interior of 𝓔_δ(ω), because the distance condition is relaxed to δ/2 and the interval is shortened by ½.
- *Corollary 3.* The proof in 13.3 is complete and elementary; it needs only that α is irrational. λ₀ = 17C_v/c_v² depends only on v₀ (and on the choice of h_*).
- *Corollary 4.* Correct at both edges.

## 4. Line by line record

**Section 1.** ηU and the translates of U stay in 𝒰_∞(C_int). Example (i): at most 2R+4M+2 patterns for u(n₁−n₂), at most (2R+2M+1)²+1 for finite support, at most the number of periods for periodic U. Example (ii): C′e^{−R^{c′}} ≤ e^{−M²} since R^{c′} ≥ M²+log C′. ‖H‖ ≤ 4+sup|v₁|+sup|v₂|+sup|U|+‖W‖_{h₀} < E_max. (DL) implies (1.1) by the triangle inequality in ℓ² with weight, since the matrix elements have modulus ≤ 1. L = inf L_n by subadditivity. The complement of 𝓔₊(ω) is the image of a compact set. (0,1,−1,0) in (A2) excludes ω₁ = ω₂.

**Section 2.** For equal frequencies and θ₂ = θ₁+½ the potential is 0 on the diagonal, and at (n,n±1) the two diagonal neighbours of Ψ cancel. So HΨ = 0; this is the state in [BK], Remark 2.4 (5). Theorem 6 does not need (A2).

**Lemma 10.1.** The three cases of (10.1) are complete. For a₀ ≠ 0 the substitution s = a₀ω₂+a₁ gives an integral over an interval of length |a₀|, which is largest when the interval is centred at 0; then (1+log|a₀|)/|a₀| ≤ 1. The number of vectors with maximum norm 𝗁 is ≤ 8(2𝗁+1)³ ≤ 216𝗁³. For 𝗁 ≥ 2, ε = 𝗁^{−5} ≤ 1/4. The series converges. The finitely many small values are treated by "a.e. ω is not a zero of any of the countably many polynomials", which are all ≢ 0.

**Lemma 10.2.** The four coefficients are 2×2 minors with entries ≤ 2L, so ≤ 8L². If all vanish, the first two equations give (m₂′,l₂′) = τ(m₂,l₂) with τ = m₁′/m₁. If (m₂,l₂) = 0, we are in the first case. Otherwise at least one of m₂, l₂ is ≠ 0 and gives l₁′ = τl₁. No case is missing; m₁ ≠ 0 and m₁′ ≠ 0 are needed and are satisfied where the lemma is used.

**Lemma 10.3.**
- 𝖱 can be made real, because conjugation permutes its factors up to constants. It is squarefree, and deg_s𝖱 ≥ 2 because s−s₋ and s−s₊ are factors.
- The factors are irreducible of positive degree in s, hence irreducible over C(t) (Gauss), separable and pairwise coprime. So the discriminant is ≢ 0, of degree ≤ CB².
- Zeros of the leading coefficient and of factors in t alone are in 𝒯₁. Multiple factors of Q do not matter, since only the sign of Q between consecutive zeros is used.
- Isolated points of 𝒜 lie over 𝒯₁: for t ∉ 𝒯₁ a point of 𝒜 with Q = 0 lies on a whole curve s = s_j(t) of zeros of Q. Isolated curves are the sets with Θ₋ = Θ₊ = s_j.
- Number of sets over one component: at most B+2 curves and B+1 strips, so ≤ 2B+3 ≤ 2B+6. In all at most CB² exceptional vertical lines (with at most B+1 points of 𝒫 each) and at most CB³ sets S.
- The formula for s_j″ is right (checked by differentiation). If 𝖱₁ ∤ 𝖭, Bezout gives ≤ 3(deg 𝖱₁)² common zeros. If 𝖱₁ | 𝖭 (this includes 𝖭 ≡ 0), s_j is affine.

**Proposition 10.4.**
- Preparations: |l_i| ≤ |m_i| because 0 ≤ ω_i < 1; l_i = 0 if m_i = 0; distances on axis-parallel lines are ≥ κ.
- (ii): {Θ₋ > s⁰} and {Θ₊ < s⁰} are disjoint, and each is an interval or the complement of an interval in I. They cannot both be complements with two components, because each of these would contain both ends of I. So the rest of I has at most three components.
- (iii): the wedge is ≤ 4η′. An integer vector that is a rational multiple of a primitive vector is an integer multiple. min(2L/m,m^{1.01}/c) ≤ C(c)L^{1.01/2.01}.
- Case 1: the comparison with chords is right in both mixed cases. If one of Θ_± is affine, it is ℓ itself.
- (iv): chord slopes are monotone in both end points, so |f−ℓ| ≤ β₂−β₁ on [t_{i−1},t_j].
- (v): j−i+2 points on a horizontal line force j = i+1 and ν = 2. Otherwise T = Σ(τ_k−τ_{k−1})/(τ_i−τ_{i−1}) ≥ ν, because each of the ν equal increments contributes 1.
- (vi): total ≤ 1+2+rη ≤ 4.
- (vii): (10.4) and (10.5) hold also for the horizontal class (a = 0, ν ≤ 2). 2^aX² = 2^{−a−2b}L^{2.02}. The number of non-empty classes is ≤ C(c)(1+log L)².

**Lemma 11.1.** Order of the choices: y_b, γ, J; then C₀ (increased, depending on J); then C₂; then C₁. Not circular.
- (a) 1+4Ne^{2πJ+K} ≤ e^{2K} because K ≥ log N+2πJ+4.
- (b) The index k = M+j+l runs in [0,N−1] for 0 ≤ j ≤ N−2M−1. −qT+2qK+(q+1)K+4πJt₀N ≤ −qT+4qK because q ≥ 3.
- (c) H₁ ≥ K, so (F2) applies. C₀e^{−H₁/C₀} ≤ ρ/8.
- (d) Harnack 9/7; the mean of the Green function over |ζ−z_j| = t₀ is ≤ T because log(2ρ) ≤ 0; (4q+6)/(100q) ≤ 0.06.
- (e) ρ ≤ N^{−2}; the discs are disjoint modulo 1 by the Diophantine condition; the mass of the strip is ≤ 2JN+K/y_b; (N−2M)(q−0.1) ≥ N(2J+0.7).

**(11.4), Lemmas 11.2, 11.3, 11.4, (11.6).** (M/2−1−2J(4m+1))/(2J+1) ≥ M/(8(J+1)) for large M. |G(n,a)| ≤ 2exp(−mL+2K+𝗅_M). e^a−1 ≤ 2a for a ≤ 1/8. The Hilbert–Schmidt bound gives e^{−r₀M/32}·C(r₀)M ≤ e^{−r₀M/40}. In 11.4 finitely many e₀ suffice by compactness of Σ, and R′ exists because α is irrational.

**Section 12.**
- 12.1: L_k ≥ 0 is continuous, the sets 𝖤_k(r) decrease to the compact set of the e_k with e₁+e₂ ∈ 𝓔 as r → 0. Correct, also if 𝖤_k is empty.
- (12.1): both cases. In the second case |e₁+e₂−E| ≤ 3r₀ and |E−e−e₂| ≤ 2r₀ contradict E−e ∉ 𝖤₂.
- Case 2 in 12.4: |e₁+e₂−E| ≤ 8r₀, |z−e₁| ≤ 4r₀, |E−z−e₂| ≤ 10r₀. These are the constants in the definition of 𝖤_k(r).
- (12.4), Case 2: k(m+1) ≤ M/(20(J+1)) is less than half of the length M/(8(J+1)) of the run of good windows, so all k applications of (11.5) are allowed. k(γm−m^{1/2}) ≥ cM dominates M^{0.85}.
- (12.5): the commutator lives at the four points in (12.4). The second bound uses P_Au_z = u_z and Lemma 11.3.
- 12.6: ∮w_z = 0 and ∮u_z = −2πiP_Aδ₀; sign checked by hand, by 5.5 and numerically.

**Section 13.** 13.1: see 3 (e). 13.2: 𝖥 is holomorphic in 𝗐 ∈ C and ‖𝖥(0)‖ = λ^n. 13.3: cone |φ₁| ≥ |φ₂| is preserved because λc_v ≥ 2; y₁ ≤ y₂−y₁ because y₁ ≤ h_*/4; 2log(λc_v/2)−log(4λC_v) = log(λc_v²/(16C_v)); for |e| > 2λC_v one has λC_v−1 ≥ λC_v/2. 13.4: e₁+e₂ > e₁⁺+e₂⁺−2δ′ and e_i ≤ e_i⁺ give e_i > e_i⁺−2δ′.

## 5. Second derivations

### 5.1 Proposition 10.4, Case 2: other proofs of (iv), (v), (vii)

Let f be strictly convex on I, D_k = s_k−f(t_k), all D_k in one interval of length η, and 4η < c(8L²)^{−5}.

**(iv′)** *Let 1 ≤ i < j ≤ r and 𝗐_i = 𝗐_j. Then |v(𝗐_i)∧v(𝗐(i−1,k))| ≤ 4η for i ≤ k ≤ j.*

Proof. Let a = t_i−t_{i−1} = t_j−t_{j−1} and ξ = t_k−t_{i−1} ≥ a. Let β₁, β₂, σ be the slopes of the chords of f over [t_{i−1},t_i], [t_{j−1},t_j], [t_{i−1},t_k]. From s_i−s_{i−1} = s_j−s_{j−1} we get a|β₂−β₁| ≤ 2η. By convexity β₁ ≤ σ ≤ β₂. Now v(𝗐_i) = (a, aβ₁+D_i−D_{i−1}) and v(𝗐(i−1,k)) = (ξ, ξσ+D_k−D_{i−1}). So

  v(𝗐_i)∧v(𝗐(i−1,k)) = aξ(σ−β₁)+a(D_k−D_{i−1})−ξ(D_i−D_{i−1}),

and the modulus is ≤ 2ηξ+aη+ξη ≤ 4η. ∎

(Geometrically: p_{i−1}, p_i, p_{j−1}, p_j span a parallelogram. On a strictly convex arc this is impossible, and near such an arc its area is so small that (A2) forces it to be 0.)

**(v′)** By Lemma 10.2 either p_{i−1},…,p_j lie on one horizontal line, so ν = 2 by (ii); or 𝗐(i−1,k) = τ_k𝗐_i with rational 0 = τ_{i−1} < τ_i = 1 < … < τ_j. If i and j are the first and the last index with 𝗐_i = 𝗐_j = 𝗐, then each of the ν(𝗐) indices with 𝗐_k = 𝗐 contributes 1 to τ_j = Σ(τ_k−τ_{k−1}), and the other terms are positive. So 𝗐(i−1,j) = τ_j𝗐 with τ_j ≥ ν(𝗐). This is (10.3). This proof does not use (iii) or the factor 1/κ; η ≤ c₁L^{−10} is enough here.

**(vii′)** Let λ = L^{−2.02/3}. By (vi) fewer than 4/λ indices i have |v(𝗐_i)|_∞ > λ. For the others and a ≥ 0 let 𝖢_a be the set of all 𝗐 with 2^a ≤ ν(𝗐) < 2^{a+1} (a = 0 for horizontal 𝗐, where ν ≤ 2). As in the text |m_i| ≤ 2^{1−a}L and |m_iω_i−l_i| ≤ λ ≤ 1, and different pairs (m_i,l_i) give numbers m_iω_i−l_i with distance ≥ min(1,c(2^{2−a}L)^{−1.01}). So #𝖢_a ≤ C(c)(1+λ2^{−a}L^{1.01})², and

  Σ_{𝗐∈𝖢_a}ν(𝗐) ≤ C(c)2^a(1+λ²2^{−2a}L^{2.02}) = C(c)(2^a+λ²2^{−a}L^{2.02}).

Sum over a with 2^a ≤ C(c)L^{0.51}: r ≤ 4/λ+C(c)(L^{0.51}+λ²L^{2.02}) ≤ C(c)L^{2.02/3}. ∎ This confirms the exponent 0.6733… without the dyadic classes in b and without logarithms.

### 5.2 Lemma 11.1 (d) with Jensen's formula instead of the Green function

Let m_j(t) be the mean of u over |ζ−z_j| = t. As D(z_j,ρ/2) ⊂ D(z_j′,ρ), s−u ≥ 0 there. Since |z_j′−z_j| ≤ ρ/8, the Poisson kernel of D(z_j,ρ/2) at z_j′ is ≥ (4−1)/(4+1) = 3/5. As s−u is superharmonic,

  (3/5)(s−m_j(ρ/2)) ≤ s−u(z_j′) ≤ T/36+4K, so m_j(ρ/2) ≥ NL(e)−5T/108−7K.

By (11.3) m_j(t₀) ≤ NL(e)−qT+4qK. Jensen's formula gives

  qT−5T/108−(4q+7)K ≤ m_j(ρ/2)−m_j(t₀) = ∫_{t₀}^{ρ/2}μ(D(z_j,τ))dτ/τ ≤ T·μ(D(z_j,ρ/2)).

So μ(D(z_j,ρ/2)) ≥ q−0.047−0.064 ≥ q−0.12. The counting in (e) gives N(2J+0.71) ≤ 2JN+K/y_b, the same contradiction. ∎

### 5.3 (F1) and (F2) with uniform constants from two facts

*Facts.* (S) Theorem 3.8 of ESI 845 with (3.10) there (it is (3.31) in Goldstein–Schlag 2005): for u 1-periodic and subharmonic with |u| ≤ 1 in a neighbourhood of R, |{x : |Σ_{k≤n}u(x+kα)−n⟨u⟩| > δn}| ≤ exp(−cδn+r_n), r_n ≤ C(log n)^A; by the proof the constants depend only on the width of the neighbourhood and on α. (P) The avalanche principle (Proposition 3.3 in Goldstein–Schlag 2005). Neither contains a condition on the Lyapunov exponent.

Let 𝖪 be compact, γ = min_𝖪L > 0, u_n = n^{−1}log‖M_n(·+iy,e)‖, 0 ≤ u_n ≤ B in |Im z| < d for (e,y) ∈ 𝖪.
1. |u_n(x+α)−u_n(x)| ≤ 2B/n. Averages over ⌊δn/(4B)⌋ shifts change u_n by ≤ δ/2. So by (S) |{|u_n−L_n| > δ}| ≤ e^{−c(δ)n} for n ≥ n(δ), uniformly on 𝖪.
2. L_{2^k} decreases to L and both are continuous, so L_{2^k} ≤ L+γ/100 on 𝖪 for large k (Dini), and L_n ≤ L+γ/50 for n ≥ n₁.
3. Let ℓ = ⌈c₀H⌉, C(log N)^A ≤ H ≤ cN. Outside a set of measure ≤ 4Ne^{−cℓ} all shifts of u_ℓ and u_{2ℓ} that occur are within γ/100 of their means. Then all blocks have norm ≥ μ := e^{γℓ/2} ≥ N, and log‖A_{i+1}‖+log‖A_i‖−log‖A_{i+1}A_i‖ ≤ 0.08γℓ < ½log μ. By (P), averaged over the ℓ starting points,
  log‖M_N(x)‖ = Σ_{j<N}ℓ^{−1}log‖M_{2ℓ}(x+jα)‖−Σ_{j<N}ℓ^{−1}log‖M_ℓ(x+jα)‖+O(ℓ).
4. Integration gives N(2L_{2ℓ}−L_ℓ) = NL_N+O(ℓ) ≥ NL−Cℓ.
5. (S) for the two sums with δN = H/4 gives log‖M_N‖ ≥ NL−H outside a set of measure ≤ C₀e^{−H/C₀}. For cN < H ≤ NL use H = cN; for H > NL the set is empty. This is (F2).
6. (F1): use 3 and the upper half of (S) at the heights y+η, |η| ≤ 1/N, with ℓ ≍ (log N)^A. Outside a set of measure ≤ N^{−10} (for each η) we have log‖M_N‖ ≤ NL_N(e,y+η)+C(log N)^A. L_N is convex in y and bounded, hence Lipschitz, so N|L_N(e,y+η)−L_N(e,y)| ≤ C. The sub-mean value property on discs of radius 1/N gives the bound at every x. Step 4 with the same ℓ for N and N′ ∈ [N,N²] gives L_N−L ≤ C(log N)^A/N. ∎

Nothing here uses that e or v is real.

### 5.4 Theorem 6 without (F3)

Put B_s = B(t)+s₁|δ_{−M}⟩⟨δ_{−M}|+s₂|δ_M⟩⟨δ_M|, s ∈ [0,1]². With P_Λ as in Lemma 11.2,

  det(e′−B_s) = P_{[−M,M]}−s₁P_{[−M+1,M]}−s₂P_{[−M,M−1]}+s₁s₂P_{[−M+1,M−1]}.

The four P are, up to signs, the entries of M_{[−M,M]}(θ₂+t,e′). By (F2) with H = M^{0.7}, for t outside a set of measure ≤ (2M+1)C₀e^{−H/C₀} ≤ e^{−M^{1/2}}, the largest one is ≥ ½exp((2M+1)L₂(e′)−M^{0.7}) for all e′ = E−e ∈ 𝖤₂, e ∈ 𝒮_A. A polynomial a−s₁b−s₂c+s₁s₂d with largest coefficient 1 has modulus < δ on a set of measure ≤ 16δ^{1/2} in [0,1]². [The coefficients are alternating sums of at most four values at the corners of [0,1]², so the modulus is ≥ ¼ at one corner (σ₁,σ₂). The polynomial is affine in each variable. So it is ≥ ½δ^{1/2} in modulus at (s₁,σ₂) for all s₁ outside a set of measure ≤ 4δ^{1/2}/(1−2δ^{1/2}), and for these s₁ it is < δ only for s₂ in a set of measure ≤ 4δ^{1/2}/(1−2δ^{1/2}). The sum is ≤ 16δ^{1/2} for δ ≤ 1/16; for larger δ there is nothing to prove.] With δ = e^{−M^{0.7}} the (at most 2M+1) bad sets do not cover [0,1]². So for each such t there is an s with |det(E−e−B_s)| ≥ ½exp((2M+1)L₂(E−e)−2M^{0.7}) for all these e, which is more than 12.3 needs.

Use B_s in place of B. (12.1): the minors in Cramer's rule get at most one more term each, of the same size. Lemma 11.3: the equation for an eigenvector has two more terms at ±M of modulus ≤ 1. Lemma 11.4: the test function is supported in [−M+1,M−1]. 12.4: nothing changes. 12.5: the equation for w_z holds on [−M+1,M−1], and the windows and cut-offs stay there. (12.6) and 12.6 concern h₂(t) and functions supported in [−3M/4,3M/4]. So the proof goes through, and the final g belongs to H₀, not to B_s. ∎

### 5.5 The last step 12.6 from the functional calculus

Without cut-offs the integral can be computed: by residues (z = e ∈ 𝒮_A inside, z = E−b outside)

  𝖦 := −(1/2πi)∮_Γu_z⊗w_zdz = Σ_{e∈𝒮_A,b∈𝒮_B}⟨ψ_e,δ₀⟩⟨ψ_b,δ₀⟩(e+b−E)^{−1}ψ_e⊗ψ_b,

so (A⊗1+1⊗B−E)𝖦 = P_Aδ₀⊗P_Bδ₀. By the second bounds in (12.5), (12.6) and by (12.3), ‖g₀−𝖦‖ ≤ CM·12e^{M^{0.85}}e^{−c₄M} ≤ e^{−c₅M}. As g₀ is supported in [−3M/4,3M/4]², H₀ acts on it like A⊗1+1⊗B. Hence ‖(H₀−E)g₀−δ₀⊗δ₀‖ ≤ ‖P_Aδ₀⊗P_Bδ₀−δ₀⊗δ₀‖+Ce^{−c₅M} ≤ 2e^{−c₂M}+Ce^{−c₅M}. This confirms the sign and the estimate, and it uses only the second halves of (12.5), (12.6). ∎

## 6. Attempts to break the statements

Numerical evidence, not proof. Frequencies ω₁ = √2−1, ω₂ = √3−1 unless stated. They are in 𝖣: quadratic irrationals are badly approximable, and a non-zero element of Z[√2,√3] with coefficients ≤ 𝗁 has modulus ≥ c𝗁^{−3}, because its norm is a non-zero integer. The scripts are in `checks/two-frequencies-audit-a`.

| Statement | Test | Outcome |
|---|---|---|
| (10.1) | all \|a_i\| ≤ 3, five values of ε, quadrature | left side ≤ 0.25 of the right side |
| Lemma 10.2 | all pairs of vectors, L = 1, 2, exact integers | 0 violations |
| Lemma 10.3 | 22 random and 10 degenerate polynomials of degree 1 to 6 (double curves, isolated point, factors in t, thin strips) | never more than 2B+6 sets; sign of s_j″ constant on every component |
| Prop. 10.4, all thin S of Case 2 at once: by (A2) their points form a weakly convex chain | longest such chain in 𝒫 (no two consecutive horizontal steps) for L = 8, 17, 34, 50, 70 | 16, 29, 49, 64, 81, about 4.8L^{2/3}; similar for two other pairs of frequencies |
| same, ω₁ = ω₂ (control) | L = 8, 17, 34, 50 | 2L+1, as the text says |
| Prop. 10.4, parabolas | all parabolas through 3 points of 𝒫, L ≤ 7 | at most 6 points |
| Prop. 10.4, hyperbolas | all (t−a)(s−b) = c through 3 points, L ≤ 8 | at most 5 points |
| Prop. 10.4, conics | all non-degenerate conics through 5 points, L ≤ 5 | at most 12 points; 12 is attained by conics symmetric about (½,½) |
| Prop. 10.4, ellipses and hyperbolas symmetric about (½,½) | all of them, L ≤ 80, exact integer arithmetic | at most 16 points |
| Prop. 10.4, sloped lines | L up to 10⁶ | at most about 2L^{1/2} (3L^{1/2} for π, e) |
| Prop. 10.4, rational slope | by (A2), exactly | at most one point on each line of slope a/b, ab ≠ 0 |
| Lemma 11.1, J = 1 | almost Mathieu, λ = 2, M = 250, resonant and random phases | at most 2 disjoint bad windows; 2 occurs at resonant phases |
| Lemma 11.1, J = 2 | v = 12(cos4πx+k cos2πx), k ≈ 2.5316 tuned so that the sites ±20, ±75 resonate at θ = 0; slope of L(e,·)/2π is 2 | exactly 4 disjoint bad windows; in a scan never more than 4 for T ≥ 12 |
| Section 12 | literal implementation (𝒮_A, 𝒮_B, discs, Γ, cut-offs, g), λ₁ = 3, λ₂ = 2.5 | ‖(H₀−E)g−δ₀‖ = 5·10^{−4}, 8·10^{−7}, 2.5·10^{−9}, 1·10^{−11}, 2.5·10^{−14} for M = 16, 24, 32, 40, 48; residue identities to 10^{−13}; the ratios in (12.2) are ≥ 1/3 and ≥ 1 |

Two things looked like a failure at first, and I followed them up. One case of the test of Lemma 10.3 showed changes of sign of s_j″; it was floating point noise, and the exact formula has a constant sign. In the test of Section 12 the error first stopped at 10^{−8}; the reason was the evaluation of arccos near ±1 in my program, not the construction. For the small threshold T = 8 the scan for J = 2 found 6 disjoint "bad" windows; this does not contradict Lemma 11.1, which has the term 𝗅_M = C₁(log M)^{A₀}.

Consistency: for U = W = 0 Theorem 1 contains localization of the one-particle operators for every phase and a.e. frequency when L > 0 on the spectrum. This agrees with what is generally known for one particle (I did not re-read a source for this sentence).

## 7. Interface to Part I

I read Sections 4 to 9 for what they need from my part; I did not audit them.
- Lemma 7.1 applies Proposition 10.4 to the sets (𝒜_P−a+j)∩[0,1]². They are given by one polynomial inequality of degree ≤ CM⁴ on a closed rectangle (possibly degenerate). Their axis-parallel segments are translates of segments in 𝒜_P, so they are ≤ L^{−20} ≤ c₁(c)L^{−12} for M ≥ C(ω). The hypotheses are satisfied.
- (5.5) follows from (LD₂): e^{−4γ₃M}+(1/16)e^{−2γ₃M} ≤ ¼e^{−2γ₃M}.
- 4 (i) is correct: the new coefficients are integers, not all 0, of modulus ≤ (1+|l|)²𝗁.
- Theorem 5 is applied in 13.1 with Ω₀ = 𝖣 and 𝓔(ω) = 𝓔_δ(ω), a compact subset of [−E_max,E_max]. This is allowed.

## 8. Sources read

- A. Avila, *Global theory of one-frequency Schrödinger operators I*, arXiv:0905.3902v1 (25 May 2009): Section 1.3, Remark 3.
- M. Goldstein, W. Schlag, arXiv:math-ph/0501005v2 (27 Sep 2005): Sections 2 to 4, the formulas and statements listed in 3 (a).
- M. Goldstein, W. Schlag, Preprint ESI 845 (23 February 2000): Sections 2 to 5 and 7, in particular Proposition 2.2, Theorem 3.8, Lemmas 4.1 to 4.3, Theorems 5.1, 7.1.
- J. Bourgain, I. Kachkovskiy, arXiv:1811.09692v2 (24 Dec 2018): Section 2, in particular Definition 2.1, Remark 2.4, Section 2.4.
- S. Jitomirskaya, W. Liu, Y. Shi, arXiv:1908.03805v1 (10 Aug 2019): introduction.

I have not read Bourgain–Goldstein–Schlag, Acta Math. 188 (2002), nor Sorets–Spencer. The object does not use them.

## 9. Procedure

I formed my opinion without looking for reports that other AI agents had written for the author.
