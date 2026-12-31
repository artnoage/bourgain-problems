*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the paper; it wrote `AUDIT-COMPLEMENTED-SUBSPACES-H-INFINITY-B.md` and `AUDIT-NORM-ONE-PROJECTIONS-AND-MULTIPLIERS-B.md` before. No human has checked the paper or this report. The object is the paper `papers/p021-projections-of-norm-one-h-infinity.tex` in the version before the corrections (33 pages, sha256 of the .tex `7dfd353893d99f81cfe0592cd2fed208c6affc87c66c5b9f1c31232e0e132a62`); line numbers refer to that version. The part of this auditor: Theorem A, Corollaries 1 and 2 and Sections 4 and 5 line by line, independently of auditor 2, the other sections as a reader. Its findings F1 to F6 are carried out, some of them in other words; Remark 4.7 of the paper refers to its second proofs in Section 7. The programs are in `checks/paper-projections-of-norm-one-4/`. sha256 of the original report: `ffe070f452bf07203d809168fc80af48b6d68bf7a0af4d624b444b57ff85fda8`.*

# Audit 4 of the paper "Projections of norm one in H-infinity and Bourgain's conjecture on its complemented subspaces"

31 December 2026. My part: Sections 4 and 5, Theorem A, Corollaries 1 and 2, line by line; the rest as a reader.

## Verdict

**The paper as a whole: VALID. Every numbered statement: VALID** (table in Section 2).

I found no wrong statement, no gap, no circular argument, no constant which is used before it is chosen, and no sentence which is stronger than what is proved. Nothing mathematical has to be changed. I propose five optional changes of wording, two of them credits, and the paragraph on the audit of the paper in the Provenance (line 1133) has to be written.

## 1. Object and method

- Object: `p021-projections-of-norm-one-h-infinity.tex` (1249 lines, 33 pages), sha256 `7dfd353893d99f81cfe0592cd2fed208c6affc87c66c5b9f1c31232e0e132a62`. All line numbers are lines of this file.
- "Line by line" (L): every step re-derived, with the constants and the order of the choices. "Reader" (R): every formula and every step followed as well, but with less effort to find second proofs. In both cases the theorems which the paper quotes from the literature were not proved again.
- I wrote my verdict down before I opened the third public note (the source of Theorem A), its supplement, their audits, or the files of the other auditors of this paper. A last complete reading of Sections 2 to 8 after the comparison changed nothing.
- I was not new to the subject. In two earlier tasks I audited other parts of the first and the second note of the same author, and the published first note with its audits belonged to the material of the second of them. Theorem B was taken as given there, and the results on projections of norm one were not in my part. But Proposition 2.1 of the first note, which I audited, uses the same extremal function as Lemma 5.4.
- Used as quoted, not proved by me: (W) and (B) of Section 2, local reflexivity, F. and M. Riesz, Rudin-Carleson, Marshall, Lusin-Novikov, Fan's minimax theorem, Nachbin-Goodner-Kelley-Hasumi, Lindenstrauss on complemented subspaces of l^∞, Nagasawa.

## 2. Verdict for every statement, and what its constants depend on

| Statement | Line | Read | Verdict | Constants |
|---|---|---|---|---|
| Theorem A | 102 | L | VALID | none |
| Corollary 1 | 113 | L | VALID | none |
| Corollary 2 | 117 | L | VALID | in the proof: factor 2·2 (local reflexivity) and 3 (U5) |
| Theorem B | 123 | R | VALID | C_1 = max(1, 6 C_W C); ε_0 depends on C_1 and γ |
| Theorem C (a), (c), (d) | 129 | R | VALID | none |
| Theorem C (b), (e), (f), (g) | 129 | L | VALID | none |
| Theorem D | 151 | R | VALID | none |
| (P), (LR), (U1) to (U5) | 212 | R | VALID | (LR) 1+δ; (U2) c_0 independent of k, ε; (U3) 2; (U5) 3 |
| Lemma 3.1 | 256 | R | VALID | the bound C of S |
| Lemma 3.2 | 271 | R | VALID | K and c depend on k, n_0, C, κ, ε; not on S and 𝒢 |
| Lemma 3.3 | 357 | R | VALID | M_0 depends on C, η; not on K, c, W_0, J, R |
| Section 4.1, N(r) on T, K, K\~ | 485 | L | VALID | Lipschitz constant of N |
| Proposition 4.1 | 501 | L | VALID | none in the statement |
| Corollary 4.2 and the example after it | 507 | L | VALID | none |
| Reduction to (4.1) | 520 | L | VALID | none |
| Lemma 4.3 | 526 | L | VALID | C_δ depends on δ and N (hence d) |
| Lemma 4.4 | 574 | L | VALID | the same C_δ; not on g, h |
| Lemma 4.5 | 587 | L | VALID | the same δ, C_δ in hypothesis and conclusion; inner constant depends on N, d, δ, C_δ, ‖g‖, not on ε, n |
| Remark 4.6 | 633 | L | VALID | none |
| Theorem 5.1 | 641 | L | VALID | factorisation constant depends on P and 𝒜, not on n, ε |
| Lemma 5.2 | 649 | L | VALID | none |
| (1), (2), (3), (5.1), (5.2) | 667 | L | VALID | none |
| Lemma 5.3 | 692 | L | VALID | none |
| Lemma 5.4 | 715 | L | VALID | f, u, q, m_1, t(u_0), s'(u_0), all fixed before n and ε |
| Lemma 5.5 | 785 | L | VALID | none |
| Lemma 5.6, end of proof of Theorem 5.1 | 804 | L | VALID | norms 1 and 1+ε; M depends on E, ε |
| (5.7) and Section 5.7 | 818 | L | VALID | none |
| Remark 5.7 | 851 | L | VALID | none |
| Lemma 6.1 | 860 | L | VALID | norms at most ‖T‖ |
| Proposition 6.2 | 881 | L | VALID | norm product at most 6; c_0 fixed before k |
| Lemma 6.3 | 927 | R | VALID | s_0 depends on T and N |
| Lemma 6.4 | 941 | R | VALID | none |
| Proposition 6.5 | 953 | R | VALID | none |
| Section 7: (1), (2), (3), 7.2, 7.3 | 1024 | R | VALID | none |
| Remark 8.1 | 1111 | R | VALID | none |

## 3. Findings

None of them is an error. F1 to F5 are optional. F1 and F2 were found by auditor 2, too.

- **F1 (wording, line 496, Section 4.1).** The text shows that the measure N(r) is the same on T, K and K\~. The proof of Proposition 4.1 for the bidual (line 630) needs this also for the numbers ‖g‖ and ‖Im g‖, because (4.5) is an inequality for measures on K, and the hypothesis (4.4) is one on K\~. This is true for the same reason, but it is used silently. Add at the end of the paragraph: "With N(x)=|x| we see that the norm ‖r‖ is the same in all these cases, too."
- **F2 (wording, line 527, Lemma 4.3).** Say in the statement that C_δ depends only on δ and N. Lemma 4.4 and (4.5) use one number C_δ for all g and h. The proof gives this.
- **F3 (credit, line 634, Remark 4.6).** The projection h ↦ ∂\_1h(0)z_1 + ∂\_2h(0)z_2 is the case d=2, p=∞ of the projection in the proof of Proposition 4.1 of Lancien, Randrianantoanina and Ricard, which is already in the list of references as [LRR05]. Auditor 3 noticed this; I checked it in the source.
- **F4 (wording, line 849, Section 5.9).** In [KL26] "(1+ε)-injective" is defined with projections of norm at most 1+ε from the spaces which contain X, not with extensions of operators. The step which is needed is trivial (extend the identity of X), but half a sentence helps the reader.
- **F5 (credit, line 1119, Section 9.1; it belongs to Lemma 5.2).** The first two paragraphs of the proof of Lemma 5.2 (a minimal element is idempotent, because the Cesàro means are not smaller; and the rigidity) are in R. Kaufman, *A type of extension of Banach spaces*, Acta Sci. Math. (Szeged) 27 (1966), 163-166: Theorem 1 with its proof, and the proof of the uniqueness in Corollary 2. He works with a minimal seminorm in a P_1 space, the paper with w\*-limits of operators in C(L); the idea is the same. The last step, Φ = φP\~, is not there. Section 9.1 says only that this is "known from the theory of injective envelopes". Add there: "the argument with a minimal seminorm and Cesàro means is in [Ka66, Theorem 1 and the proof of Corollary 2]". Auditor 3 found this paper; I read the two places in the open archive of the journal.
- **F6 (to be done, line 1133).** The paragraph on the audit of the paper. For my part one can write: "One agent re-derived Sections 4 and 5, Theorem A and Corollaries 1 and 2 line by line and read the rest. No error was found. The report contains a second proof of Lemma 4.3 and of the approximation step in Lemma 4.5."

Remark without a proposal: the two alternatives of Theorem 5.1 exclude each other for every 𝒜. If X is 1-injective, the operators a_n: A_n → X extend to C(T) with the same norm. A limit of the products b_n a_n would then be a bounded operator from C(T) to H^∞ which is the identity on the disc algebra, and averaging would give a bounded Riesz projection. The paper does not claim this, and it does not need it.

## 4. Section 4, line by line

**(a) N(r), T, K, K\~, the bidual, the reduction.** N(r) does not depend on β and ρ (pass to ρ+ρ' and use homogeneity). For continuous β the two meanings on K and K\~ agree because C(K) → C(K\~) is a homomorphism; the general case follows from the density of the continuous β in L^1(ρ) and from the Lipschitz estimate. The bidual of C(K) is a commutative von Neumann algebra with predual M(K). The w\*-closure of H^∞ in it is the annihilator of ℰ = {ω ∈ M(K): ω ⊥ H^∞}, and it is an algebra because the multiplication is separately w\*-continuous. In the reduction the odd polynomials are made homogeneous of one odd degree 2k+1 with powers of |x|², and the error is at most sup|N−N'|·‖r‖. Oddness is needed exactly here: N(z) = p(z)/(z·z)^k is then one-valued. For the even function N(x)=|x| the statement is false for every r ≠ 0.

**(b) Lemma 4.3.** I checked every item.

- (ii), (iii): exact. In (iii) log|z|+|w|² is plurisubharmonic, so the Levi form of |z|e^{|w|²} is at least |z|e^{|w|²}|b|².
- (iv): on the line z + ℂn the function v equals −sR²/(R²+t²+s²) with constant R, and its Laplacian is 8sR⁴/|z|⁶. So the Levi form is 2|y|R⁴|α|²/|z|⁶.
- (v): all six orders of magnitude are correct. The point is that f is homogeneous of degree 1 in y, so D_y²f(n,·)=0. This removes the term of size 1/|y| from the mixed part.
- Absorption: the order is N, χ → A → δ → C_1 → C_3 → C_2 = max(4C_3, C_1) → C_δ. Each of the four positive terms is used exactly once: C_1 L(v;αn) for the |α|² part of (i), δ|z||b|² from (iii) for the |b|² part, δL(|z|;a) for the |α|² part of the mixed term in (v), and C_2 L(|y|;a) for everything with |a'|². The number A does not depend on C_1.
- Points with y=0: on a line with a real direction, C_1v+C_2|y| = |a||Im λ|(C_2−C_1H) with 0 ≤ H ≤ 1 and H smooth for z ≠ 0. The distributional Laplacian is the sum of the values off the axis, which are ≥ 0, and of 2|a|(C_2−C_1H)dt ≥ 0. The point z=0 and the isolated points on the other lines are removable by continuity.

Lemma 4.4: u(g,h) is subharmonic with the value u(0,h(0)) = 0 at the centre. The limit ϱ → 1 is allowed because |u(g,h)| ≤ C_δ|g| and g(ϱ·) → g in L^1. Correct.

**(c) Lemma 4.5 and its two applications.** The approximation by normal measures keeps the signs, the clopen carriers and the masses, and these are the only properties which the comparison step uses. Convex combinations of the tuples preserve them. The inner constants do not depend on ε and on the number n of the sets. The two applications are correct:

- First application: ℰ = H^1_0 ⊂ L^1(T), and (4.4) is Lemma 4.4.
- Second application: ℰ = the annihilator of H^∞ in M(K). Here (4.4) is needed for h in the unit ball of the bidual. By (4.5) it holds for h_γ in the unit ball of H^∞, and by Goldstine's theorem h is a w\*-limit of such h_γ. This is enough, because N(Re g) is one fixed element of M(K), i.e. a normal measure on K\~, and because the right side of (4.4) does not contain h. The constant C_δ is the same.

In the last step r is real, so Im r = 0 and the term with C_δ (which may tend to infinity for δ → 0) is absent. Then δ → 0 and h → ch give ∫h dN(r) = 0. Correct.

**Corollary 4.2** is correct: the densities (1,0), (−1,1), (0,−1) are pairwise not proportional. The example with two measures (means over the two edges of the strip) shows that "three" is best possible. **Remark 4.6** is correct.

## 5. Section 5, line by line

**(d) Theorem 5.1.** What is used of 𝒜: it contains 1; it is an algebra (formula (5.2)); it has (R) (Lemma 5.3 and Corollary 4.2); it is w\*-closed (the limit T' in Section 5.6). C(L) is 1-injective (Lemma 5.2). It is not assumed that e belongs to 𝒜, and no countability or separability is used silently, so the theorem applies to the bidual.

- *Lemma 5.2.* Zorn's lemma, the Cesàro argument, and the rigidity "a contraction of Y which is the identity on X is the identity" are correct. Φ = φP\~ is idempotent, because φP\~ is the identity on Y.
- *Framework.* (1) follows from the extremality of δ_s, and (2) and (3) are correct. (5.1) for Borel functions k uses |ν_μ| ≤ ν_|μ| and the fact that π maps ν_|μ| to |μ|. All three formulas (5.2) are correct; they use that Ph is Φh for h ∈ 𝒜 and that f = f\~(s)e on L_s.
- *Lemma 5.3.* (R) is applied to four real measures on L which need not be normal. The function N(w_1,w_2) = w_1ψ(w_2/w_1) is continuous at w_1=0 because ψ is bounded. The degenerate set is used exactly once, for the complex conjugates of G_1 and G_2. Correct.
- *Lemma 5.4.* Order of the choices: f, u, q → g_0, μ, λ, F, τ → m_1, s' → u_0 with s'(u_0) ≠ 0 and t(u_0) < ∞ → n, ε → r → i. We have ‖a‖ ≤ ‖f‖‖m_1‖ and ‖b‖ ≤ ‖u‖‖m_1‖‖q‖(3t(u_0)+o(1)), and ba tends to s'(u_0)ι_n. The factor 4n+1 multiplies only quantities which tend to 0 for r → 1 and fixed n. The value 1+2i Im(...) ≠ 0, the step from s_0 to s' through ℐ_q, and the change between ζκ and P_w h_w are correct. The case 1 ∈ ℐ_q is treated.
- *Lemma 5.5.* In (a), t_n belongs to ℐ_q because it is a function of |q|² which vanishes at 0. In (c), a point outside of O and Z_0 is degenerate. The convergence of the increasing net of the e_i uses the regularity of |μ|. Correct.
- *Section 5.6.* A fibre has at most two points by Corollary 4.2. A subspace of l^∞\_2 is isometric to l^∞\_d with d ∈ {0,1,2}, and d=0 is allowed. The neighbourhoods exist because p is a closed map. The final limit T' takes values in 𝒜, and P is applied after the limit. Correct.

The alternative in Section 5.7 is exact: if X is 1-injective and isomorphic to H^∞, then H^∞ would be injective, and averaging over the rotations would give a bounded Riesz projection on C(T). For finite-dimensional X only (ii) is possible.

**(e) Corollary 1 (Section 5.8).** S is w\*-continuous by the Krein-Šmulian theorem; S(Qf) = Qf uses this and the invariance of the mean; Q is the identity on X. Correct.

**(e) Corollary 2 (Section 5.9).** QJ is the identity of the bidual of X and both maps are contractions, so JQ is a projection of norm one of the bidual of H^∞ onto J(X\*\*).

- First case: local reflexivity for X\*, applied to the finite-dimensional space b\*(A_2n\*) in X\*\*\*, gives a w\*-continuous b' with b' = b on a(A_n); it depends only on finitely many x_i\* ∈ X\*. Then local reflexivity for X, applied with these x_i\*, gives a' with b'a' = b'a = ba. This is the correct order.
- Second case: P_jπ_0JT_1 extends T with norm at most ‖P_j‖.
- Kania-Lewicki, Theorem A, is used only for "X is 1-injective" if dim X = ∞ and for "the infimum is attained", as Remark 5.7 says. The appendix of the supplement which is named there proves exactly the case which is needed (X is (1+ε)-injective for all ε and X\*\* is 1-injective). I read this appendix line by line; it is correct. So Corollary 2 does not depend on the preprint.

## 6. Theorem A: the kernel

**(f)** The chain is: kernel ← first statement of C(g) ← first statement of C(f) for I−P ← (P) and C(e) with λ=−1 ← C(b) for the operators TC_θ, the decomposition of the dual of the disc algebra (F. and M. Riesz), Marshall's theorem ← Proposition 6.2 and Theorem B. Only ‖P‖ < 2 is used. The range part of Theorem A enters only in the second statements of (f) and (g), and these are not used for the kernel. **There is no circle.**

Proposition 6.2 is the main new arrangement in this chain. I checked it in detail. Order of the choices: c_0 and C → k → K → ε → j → N → O → w → n. Step (2) is the crucial one: g·T(Fz^{ni}) belongs to H^∞, so its Poisson integral at w is a product, and g=1 controls the second factor. It gives C_2 = (7C+4)/|c_0| as stated. The norm of b is at most 5+1, and the error in (4) is at most (k+1)(2k+1)(3C+2)ε.

## 7. Two critical steps, proved again in another way

**A. Lemma 4.3 with one explicit function and one constant.** Let K(z) = 28|y| + v(z) for y ≠ 0 and K = 0 for y = 0; so 27|y| ≤ K ≤ 28|y|. *Claim: K is plurisubharmonic, and for y ≠ 0, a = αn+a',*

(\*)  L(K;a) ≥ |y|R⁴|α|²/|z|⁶ + |a'|²/(4|y|).

*Proof.* Rotate ℝ^d so that x = (t,R,0,...), y = (s,0,...), s > 0, and let q = |z|² = R²+s²+t². A direct computation gives the Levi matrix of v at this point: L_11 = 2sR⁴/q³, |L_12| = R³|R²+5s²+t²+4ist|/(2q³), L_22 = −m_22/(4s), L_jj = −m_33/(4s) for j ≥ 3, and all other entries are 0. Here

- (2−m_22)q³ = 3R⁶+10R⁴s²+6R⁴t²+15R²s⁴+18R²s²t²+3R²t⁴ ≥ 0,
- (2−m_33)q² = R⁴+5R²s²+R²t² ≥ 0,
- 25q²−|R²+5s²+t²+4ist|² = 24R⁴+40R²s²+48R²t²+24s²t²+24t⁴ ≥ 0.

So m_22 ≤ 2, m_33 ≤ 2 and |L_12| ≤ 5R³/(2q²). The matrix of |y| is diag(0, 1/(4s), 1/(4s), ...). Hence L(K;a) minus the right side of (\*) is at least

sR⁴|α|²/q³ − 5R³|α||a_2|/q² + 25(|a_2|²+|a_3|²+...)/(4s),

and this is ≥ 0, because the discriminant condition is R² ≤ q. At y=0 one argues as in the paper: on a real line K = |a||Im λ|(28−H). ∎

In U = {1/4 ≤ κ ≤ 1/2} we have |y|, R ≥ (√3/4)|z|, so L(K;a) ≥ c|a|²/|z| with c = (√3/4)⁵. Let u = χRe(wN) + C_1K + δ|z|e^{|w|²} with C_1c ≥ A+A²/(4δ). In U its Levi form is at least −A|a|²/|z| − A|a||b| + C_1c|a|²/|z| + δ|z||b|² ≥ 0, and outside of U all terms are ≥ 0. This proves Lemma 4.3, with eδ in the place of 4δ. There are no mixed terms to absorb, and C_1 is the only constant to choose.

**B. Lemma 4.5 with one separation argument, without nets, Goldstine and Mazur.** Let g = Σb_iρ_i+e be the discretisation of the paper. Let 𝒦 be the convex set of all Σb_il_i+e', where l_i ≥ 0 is normal, carried by W_i, with l_i(W_i) = ρ_i(L), and e' is normal with ‖e'\_j‖ ≤ ‖e_j‖ for all j. *Claim: the distance of 𝒦 and ℰ^d is 0.* Otherwise the Hahn-Banach theorem gives a = (a_j) in C(L)^d and c > 0 with Re⟨a,k⟩ ≥ c for k ∈ 𝒦 and a = 0 on ℰ^d. So a_j ∈ 𝒜. But every nonempty clopen set carries a normal probability measure, hence

inf over 𝒦 of Re⟨a,k⟩ = Σρ_i(L) min_{W_i} Re(a·b_i) − Σ‖e_j‖‖a_j‖ ≤ Re Σ∫a_j dg_j = 0,

because g_j ⊥ 𝒜. This is a contradiction. So there is g'' ∈ ℰ^d with ‖g''−Σb_il_i‖ ≤ Cε, and one continues with the comparison step of the paper. ∎

**C. A remark on Lemma 5.4.** The maps b ↦ f\~m_1b from ℬ to X\~ and g\~ ↦ g\~u^♯m_1q from X\~ to ℬ have as their product the multiplication by j², j = qm_1. So the lemma says that the A_n factor uniformly through the multiplication by j² on the algebra ℬ, and X enters only through these two maps. This confirms the bookkeeping of the constants.

## 8. (g) Attempts to break the statements

All tests agree with the paper.

- *Projections in H^∞.* f(0)·1; (f(z)+f(−z))/2 and I minus it; averages over finite groups of automorphisms; conditional expectations for inner functions; χ_1(f)(1+z)²/4+χ_{−1}(f)(1−z)²/4 with range l^∞\_2; averages over a hyperbolic group (H^∞ of an annulus). In each case the range and the kernel are as Theorem A says.
- *The degenerate set can be everything.* In the half-plane let Ph = LIM (1/R)∫\_0^R h(x)e^{−ix}dx · e^{iw}. This is a projection of norm one, S is one point, and S = S_deg. So degenerate points do occur, and Lemma 5.3 is needed.
- *span{1,z}* is isometric to l^1_2, so by Theorem A no projection of norm one onto it exists. The natural candidate f(0)+f'(0)z has norm 5/4.
- *Other algebras for Theorem 5.1.* (R) holds for C(L) and for functions which coincide at two given isolated points. It fails for three such points (the annihilator contains three pairwise singular measures with equal values). It fails for ℂ+z²H^∞: cos θ·m and sin θ·m annihilate this algebra, cos 3θ·m does not. So (R) is a real restriction.
- *Two measures instead of three.* Two mutually singular probability measures can coincide on H^∞ (strip). For three, (4.5) with h = −1 and a small fixed δ even gives a universal positive lower bound for ‖ν_1−ν_2‖+‖ν_2−ν_3‖ in the dual of H^∞. I tried to make this number small numerically and failed (Section 9).
- *Norm slightly above one.* The paper says clearly (lines 172 to 177) that Corollary 2 gives no δ > 0 for all projections with ‖P‖ ≤ 1+δ. This is the right description of what is proved.

## 9. Exact and numerical checks

Exact: the identities in 7.A (`sym_levi_v`, `sym_K`, `sym_check_short`, polynomial identities by computer algebra). The rest is numerical evidence, not proof.

- `num_K_random`: (\*) at 1200 random points for d = 2, 3, 4 without special coordinates; no negative eigenvalue. In U the smallest eigenvalue of |z|L(K) was 0.107, the bound is 0.0152.
- `num_psh_mp` (80 digits, 260 random points for each of three functions N): (iv) holds with a relative error below 1e−54. The complete Levi matrix of u is positive (smallest eigenvalue about 0.25 for δ=0.5 and 0.025 for δ=0.05). Without the term v it is clearly negative at some points. So this term cannot be omitted.
- `num_psh`, my first version of this test in double precision, seemed to contradict Lemma 4.3: it showed eigenvalues down to −9·10⁸. This was rounding, because C_2 is between 7·10¹⁴ and 4·10¹⁹ there. `num_psh_recheck` repeats that run exactly and evaluates all 4707 negative cases (of 24000) again with 80 digits and the same constants. None of them is negative; the smallest eigenvalue is 0.048.
- `num_three`, `num_three_search`, `num_three_search2`: three disjoint sets on the edges of the strip; 57 regular or random partitions, and about 1080 steps of a simulated annealing which tries to make the distance number of Section 8 small. The smallest value on the coarse grid was 0.83. This is the best value of a search, not a lower bound. The best partitions gave at least 0.98 on the finer grids, and the values did not decrease there. For two sets the number is 0.
- `num_simplest_case`: Lemma 5.4 for X = 𝒜 = H^∞, where the matrix of ba can be computed in closed form. The error against wδ_jl is 0.19, 0.020, 0.0020 for |w| = 0.9, 0.99, 0.999, as the lemma predicts.

## 10. The rest of the paper, as a reader

- *Section 2.* (P), (LR), (U1) to (U5) are correct.
- *Section 3.* In Lemma 3.2 the characters are pairwise different because Q > 4k. The choice of L, δ, then d, Φ, Q, θ_ω, K, q does not depend on S and 𝒢, as claimed. In Lemma 3.3 the set ℬ_σ is w\*-compact and convex, and the minimax theorem is applied to a function which is linear in both variables. In the proof of Theorem B the tail in Step 5 is treated as one element of H^∞, and the functionals need not be w\*-continuous. The sum of the errors is 12ε_0/γ < 1. The changed order of Step 3 is correct.
- *Section 6.* In (e), θ must not be constant, and constants are recovered as mean values of Möbius maps, as stated. Lemma 6.3 uses the representing measures outside of N only. In Proposition 6.5 the absolute continuity of ψ(m|\_E) is proved and not assumed.
- *Section 7.* The three examples and both applications are correct.
- *Section 8.* All six steps, the uniqueness and Remark 8.1 are correct.

I did not check the statements of Section 9 about papers which are quoted there, except those in Section 12 below.

## 11. Readability

The paper is readable for an expert who sees it for the first time. The ideas are explained in Section 1.4, the order of the choices is always stated, and I found no superfluous passage. Letters are used twice at a few places (E, F, S, κ, μ; R is an operator in Section 5.9 and the name of a property), always locally and without danger. If the author wants to shorten one proof, the function K of 7.A makes the absorption argument in Lemma 4.3 shorter; this is not necessary.

## 12. Sources which I opened

- T. Kania, G. Lewicki, arXiv:2610.14121v2, 25 November 2026: Theorem A and the definition, p. 1. The paper quotes it correctly. I read the text once and did not audit it.
- T. W. Gamelin, S. V. Kislyakov, ESI preprint 710 (1999): pp. 11-12, the extremal function, as quoted; Theorem 2.1 (Milne), as quoted.
- G. Lancien, B. Randrianantoanina, E. Ricard, arXiv:math/0504294v1: Proposition 4.1 and its proof, p. 7 (finding F3).
- R. Kaufman, Acta Sci. Math. (Szeged) 27 (1966), no. 3-4, 163-166: Theorem 1 and Corollary 2, pp. 163-164 (finding F5).
- The appendix of `NOTE-NORM-CLOSE-TO-ONE-AND-DISC-ALGEBRA.md` (public repository): line by line, correct.

Not opened by me: the sources for (W), (B), Marshall's theorem, [FR82], [II84], [Ah69], [Ki76], [LRW60].

## 13. Comparison after my verdict

- *Public third note and its audits.* The proof is the same. In the paper no hypothesis was lost. New are Lemma 4.5 for a general C(L) with the term Im g, Theorem 5.1 for algebras with (R), and Section 5.9 without ultraproducts; all three are correct. The earlier correction C_2 = max(4C_3, C_1) is in the paper.
- *Auditor 2 (final report).* VALID for every statement, with the same answers to the main points. The function v+28|y| and one separation argument for Lemma 4.5 are there, too; we found them independently of each other. I support his further wording changes (line 486 "isometrically"; Lemma 4.4 with a reference to the number C_δ of Lemma 4.3). I recomputed the example which he proposes for Section 7.1 (half-strip, F_1 and F_2, range l^∞\_2): it is correct. It has one fibre with two points, and both are degenerate; so it shows that Lemma 5.3 and the case of two points in Lemma 5.6 cannot be avoided.
- *Auditors 1 and 3 (their notes, before their reports were finished).* No error in Sections 2, 3, 6, 7, 8. The credits F3 and F5 are due to auditor 3; I checked both in the sources.

## 14. Files

Folder `checks/paper-projections-of-norm-one-4/`: the scripts with their outputs (`sym_levi_v`, `sym_K`, `sym_check_short`, `num_K_random`, `num_psh`, `num_psh_mp`, `num_psh_recheck`, `num_three`, `num_three_search`, `num_three_search2`, `num_simplest_case`, `num_example_auditor2`).
