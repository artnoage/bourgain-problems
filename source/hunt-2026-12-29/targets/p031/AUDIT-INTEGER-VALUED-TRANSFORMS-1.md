*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS.md` (now in three files), Sections 2 to 6. The verdict is VALID; no error and no gap was found. Of its optional remarks, R1 and R2 are carried out in the published version; R3 (letters with two meanings) is not. Section 5 contains a second derivation of Lemma 5(a),(c) and of the decisive step of Lemma 6(c), without nonstandard language. The numbers of lines refer to the audited version. In the published files they are larger by 24 in the first part (up to line 471, Sections 1 to 8), smaller by 467 in the second part (lines 472 to 680) and smaller by 676 in the third part (from line 681 on). sha256 of the original report: 21f25e41118e25f28f39bf5ea3f8058c17f2160b861a51c430075f09ad108f37.*

# Audit 1 of "Integer-valued Fourier–Stieltjes transforms on convex sets, and the invariant complemented subspaces of polydisc algebras": Sections 2 to 6

*Written on 31 December 2026 (UTC) by an AI agent. No human has checked this report. I did not look for or open reports of other agents.*

**Object.** The audited version of `NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS.md` (142094 bytes, sha256 546496605a963aa353267f25ed9ce9ecefb2d4aac6612dcfd7cb4f4014c3e6a3) and a proposal for the text on the sheet of Problem P031 (8153 bytes, sha256 304ef456478c74e876070c91a134aa5411824a5637f1f0af0a8e5dd08d93250e). I checked both hashes. "Line n" is line n of the audited version.

## 1. Result

**Sections 2 to 6 as a whole: VALID.** I re-derived every statement of these sections by hand, twice, and found no error and no gap. There are three optional remarks on the presentation (Section 7 below). None of them is needed for the correctness.

| Item | Lines | Verdict |
|---|---|---|
| (N), lemma of B. H. Neumann | 93 | VALID |
| 2.2: norm of 1_{x+T}, (C) for integer values, the partial order of the classes | 95–101 | VALID |
| Lemma 1 (a), (b) | 103–109 | VALID |
| 2.3, normal form in case (i) | 111–115 | VALID |
| 2.4: (U1), (U2), dimension, algebra 𝓑 | 117–138 | VALID |
| "Theorem A' implies Theorem A" | 140–146 | VALID |
| (3.1) to (3.5) | 156–168 | VALID |
| (S), Steinitz lemma with the constant d | 176–178 | VALID |
| Lemma 2 (local subgroups) | 172–180 | VALID |
| Lemma 3 with (3.6) (internal form of Cohen's theorem) | 182–200 | VALID |
| Lemma 4 (a), (b), (c) | 206–215 | VALID |
| (5.1) | 225 | VALID |
| Lemma 5 (a), (b), (c) | 227–242 | VALID |
| Lemma 6 (a), (b), (c), (d) with (6.1), (6.2) | 254–282 | VALID |
| Lemma 7 with (6.3), (6.4) | 284–306 | VALID |
| **Sections 2 to 6 as a whole** | 89–306 | **VALID** |

Theorem A' is stated in Section 2, but its proof ends in Section 8. Everything that Sections 2 to 6 contribute to it is valid. The verdict on Sections 7 and 8 belongs to another auditor (my own reading of them: Section 9 below).

## 2. Line-by-line log

**(N), line 93.** Correct. Discrete abelian groups are amenable. If T is finite, there are no subgroups of infinite index, and the statement is trivial.

**2.2, lines 95–101.**
- ∫\_{T^⊥}χ(a−x)dm(χ) is 1 if a−x ∈ T^⊥⊥ = T and 0 otherwise. So the norm of 1_{x+T} is 1.
- Restriction to Δ' is the image of the measure under the continuous map Δ̂ → Δ̂'. The image of a regular measure is regular.
- (C): g is bounded and integer-valued, 1_{g=m} is a polynomial in g, and g = Σm·1_{g=m}. In the source ([GS], Theorem 1.1, version arXiv:math/0611286v2) the idempotent case already has the form Σ±1_{x_j+T_j}. So nothing is missing.
- The relation [T] ≤ [T'] does not depend on the representatives. It is transitive and antisymmetric.

**Lemma 1, lines 103–109.**
- (a) T^⊥/(T+T')^⊥ is the dual group of (T+T')/T. So its order is [T+T':T] = [T':T∩T'], or it is infinite. If one of the two indices is infinite, the Haar measures are mutually singular. Finite combinations of measures χ(−x)dm_T with T in different classes are therefore mutually singular, also if they come from two different representations of g. This gives the uniqueness and the additivity of the norms. The bound ‖g_𝔥‖ ≥ 1 holds because g_𝔥 is integer-valued by its definition.
- (b) A coset of a group S ⊂ T of infinite index in T meets T_0 in the empty set or in a coset of S∩T_0. This group has infinite index in T_0, because [T:T_0] < ∞. The same is true for S = T∩T_j if [T:T∩T_j] = ∞. So (N), applied to T_0, gives a point p ∈ T_0 outside all exceptional sets, and γ(x) = g(x+p) = 0. This is correct for all x ∈ Δ.

**2.3, lines 111–115.** P does not change. Missing half-spaces are replaced by the true condition 0 ≥ −1 (or 0 > −1). The dimension d is replaced by D.

**2.4, lines 117–146.**
- The negation of Theorem A is formed correctly: M is fixed, and D is fixed in case (i). Everything else may depend on n. After passing to subsequences the set I is constant, and in case (ii) the type (plane or cone in dimension 3) is constant.
- (U2) follows from the ℵ₁-saturation of ultraproducts over ℕ. The second half follows from the first one, applied to the complement.
- If T' has finite index q in T, then qT ⊂ T', so the dimensions agree.
- A' ⇒ A: f is the ultraproduct of the functions g_n|P_n, so it is internal. The estimate |Σc_jf(γ_j)| ≤ M|Σc_jχ(γ_j)| ≤ M·sup_G|Σc_jγ_j| holds with the character χ = lim_𝔭χ_n. So the functional is well defined on the span and has norm ≤ M, and Hahn–Banach and Riesz give ‖f‖\_𝓑 ≤ M. The equality f = Σm_j1_{C_j} on P is a first-order property. So it holds in 𝔭-almost all components, and this contradicts the choice of g_n for n ≥ Σ|m_j|.

**(3.1)–(3.5), lines 156–168.** I recomputed all coefficients.
- (3.1): the average of the points π(y)+l·t_sπ(p_s).
- (3.3): η/4+(1−η)/2+1/2 = 1−η/4. The new number η/4 is again not infinitesimal.
- (3.4): π(y'') = ½π(y)+½π(y')−Σϑ_sπ(v_s), and the two decompositions with the weights ¼+¼+½ and ½+½ are correct.
- (3.5): the measure χ(y)dμ(χ) and its image in the dual group of Γ_y; then the product with 1_{K∩Γ_y}, which has norm 1.
- Only the convexity of Ω is used. So open and closed half-spaces, boundary points and sets with empty interior need no extra argument.

**(S), lines 176–178.** An extreme point of the cube cut by d+1 linear equations has at most d+1 coordinates in (0,1). If no coordinate were 0, at least k−d−1 coordinates would be 1. Since the sum is k−d−1, all coordinates would be equal to 1 and k = k−d−1. The step for k ≥ d uses that the sum of the numbers 1−λ_k(j) is d. Correct.

**Lemma 2, line 180.** T_1 = −T_1, and T_1 is closed under sums that stay in B. The set T_0∩B' is symmetric, so u is a finite sum of its elements. (S) with 𝔇 = (1/2d)𝔅 gives partial sums with π(s_k) ∈ ½𝔅. The sums σ_k start after the place of −u and run around the circle. Also when they pass the index N+1 one has σ_k = s_i−s_m, because s_{N+1} = 0. So all σ_k are in B. Each new summand is one of the u_j ∈ T_1, and σ_N = u. Correct, also for N = 0.

**Lemma 3, lines 182–200.**
- The restriction g° to Γ_y is integer-valued on the whole discrete group Γ_y and lies in B(Γ_y). So (C) may be applied.
- The class 𝔥 is maximal among the classes with (g°)\_𝔥 ≠ 0. So J∩T_j has infinite index in J for the other T_j, and (N) gives w_1,…,w_{2l+1}. For fixed p each of the l other cosets is hit by at most one p+w_i. So at least l+1 values g(p+w_i) are equal to (g°)\_𝔥(p). The majority function g̃ is internal, and it is equal to (g°)\_𝔥 on Γ_y.
- T is the group of periods: a translation by p ∈ T maps the finite set of the cosets u_i+J injectively into itself. T ⊂ H_y and T̃∩Γ_y = T.
- B_n ⊂ Γ_y for infinite n. So the internal set X contains all infinite n, and by (U2) it contains some q ∈ ℕ. Lemma 2 is applied in the components with (1/q)𝔅 instead of 𝔅, that is, with B = B_q and B' = B_{2dq}. This is allowed because d does not depend on the component. The result is K∩B_{2dq} = T̃∩B_{2dq}, K ⊂ H and K∩Γ_y = T.
- Since J ⊂ T, the support is a union of finitely many cosets u_i+T. This gives (3.6). The induction is on the number of the classes with a nonzero part, and this number decreases by exactly 1. The function g' is again internal, has finitely many values, vanishes outside H, and its restriction is in B(Γ_y).

**Lemma 4, lines 206–215.**
- (a) K is closed under \*ℤ-linear combinations because it is internal. So the subtraction of Σ⌊t_s⌋v_s with t_s ∈ \*ℝ is allowed.
- (b) K_y/L_y embeds into K/L. In the other direction (a) with the pair L ⊂ K gives K = L+K_y. Here "finite" is the usual finiteness. If the internal index is an infinite element of \*ℕ, the index is infinite. Correct.
- (c) correct, since V∩L_i ⊂ L_i.
- The case r = 0: π = 0 on K, so K ⊂ Γ_y, and all statements are true. If K is finite, no L_i exists.

**(5.1), line 225.** If the index q is finite, u+W consists of q^{l−1} cosets of q\*ℤ^l. If the index is infinite (also an infinite element of \*ℕ), then W∩ℤ^l has infinite index in ℤ^l, because an internal group that contains qe_s for all s contains q\*ℤ^l. The packing argument is correct for every u ∈ \*ℤ^l.

**Lemma 5, lines 227–242.**
- θ(a) ∈ Γ_z for a ∈ [0,N)^l, because Nv_s ∈ Γ_z and 0 ≤ a_s/N < 1.
- (a) Lemma 3 at the point z with H = V. The value of st A_N(F;z) is the sum of the numbers m_j/[\*ℤ^l:θ^{−1}(K_j)], with 1/∞ = 0. So it is rational.
- (b) [\*ℤ^l:θ^{−1}(L_i)] = [V:V∩L_i] ≥ Q. Correct.
- (c) With α = 1−(τ/R)(1−η) one has 1−τ/R+ητ/R = α and (τ/R)(1−η) = 1−α, and α ≥ η. So π(z_τ) has the stated form, z_τ ∈ P and Γ_z ⊂ Γ_{z_τ}. So (a) can be applied at every z_τ, also for infinite τ, with the same N and the same v_s. The step is at most 2l·max|F|/N, which is infinitesimal. The set of all τ with A_N(F;z_τ) > ξ is internal, so it has a least element. There the standard part would be the irrational number ξ. This contradiction is correct.

**Lemma 6, lines 254–282.**
- (a) A subgroup T_j of dimension < r meets K_y in a group of dimension < r = dim K_y, so of infinite index. (b) is Lemma 1(b) word for word.
- (d) The terms (K_j)\_y represent f_y, so by the uniqueness one of them is in the class 𝔥. Then dim K_j = r, and y is full for K_j.
- (c), reduction: by (3.4) it is enough to treat y ≼ y'.
- (6.1): the groups (K_j)\_{e'}, j ∉ J, have infinite index in K_{e'} by Lemma 4(b). So Σ_{j∈J} is not identically 0 on K_{e'}. It is constant on the cosets of K'\_{e'}.
- (6.2): the definition of "K-null at e" covers every z ∈ e+H_e. If F_0(p_0) ≠ 0, a coset of the group (K'')\_e, which has finite index in K_e, would be covered by finitely many cosets of subgroups of infinite index. This contradicts (N). So F_0 = 0.
- Order of the choices: κ_1, κ_2 (and z', e, K') → Q → v_1,…,v_l and V → z → N. There is no circle: κ_1 and κ_2 do not depend on V, z or N. (6.2) is proved for all z ∈ e+H_e with the same κ_2, and this is needed, because z is chosen after V.
- V∩Γ_{z'} ⊂ K'\_{e'} and V∩Γ_z ⊂ K_e, so (6.1) and (6.2) can be used in Lemma 5(b). Both cases e = y and e = y' are treated correctly. In the second case Lemma 5(c) is applied to (z',z).

**Lemma 7, lines 284–306.**
- N(y) is 0 or ≥ 1 and ≤ ‖f‖\_𝓑. So there is y with N(y) > 0 and N(y) > sup N−1.
- f' is internal and integer-valued, it vanishes outside C∩P, and f' ∈ 𝓑, because 1_{D_j}|P ∈ 𝓑. By the uniqueness in Lemma 1(a) ρ(f',y) = 0.
- (6.3): Lemma 6 (a) at y, then (c) from y to y\*, then (b) at y\*. The point y\* is full for K and for all K_j, because y ≼ y\* and y' ≼ y\*.
- N(y\*) = ‖g_{y\*}‖+‖ρ(f',y\*)‖ holds, because no class occurs in both parts, and ρ(f',y\*) ≠ 0 by Lemma 6(a).
- (6.4): the partition of the K_j into commensurability classes is the same at y, at y\* and in Γ, by Lemma 4(b). H = L+H_y and the invariance of g^𝔠 under L give (g^𝔠)\_y(p) = (g^𝔠)\_{y\*}(p−h) for p ∈ H_y ⊂ H_{y\*}. I checked the signs. So the norm does not decrease, N(y\*) ≥ N(y)+1 > sup N, and this is a contradiction.
- There are finitely many cosets D_j, because the sum in Lemma 3 is finite.

*A remark that may help readers.* "K-null at y" is equivalent to: (f_y)\_𝔥 = 0 for **all** 𝔥 ≥ [K_y]. It is stronger than (f_y)\_{[K_y]} = 0. (Example: Ω = ℝ, π(a,b) = a+b√2 on \*ℤ², f = 1, K = \*ℤ(1,0). Then (f_y)\_{[K_y]} = 0, but f is not K-null.) So the converse of Lemma 6(b) is false. The text does not use it.

## 3. Answers to five groups of questions

**(a) Reduction A → A'.**
- *Internal* are: Γ, Ω, P, f, the functions F(z+·)1_V and g̃, the sets T̃, 𝔅, B_n, X, the groups K, K_j, L, V, the cosets D_j, the function z → A_N(F;z), the set {N : z±N²v_s ∈ P for all s} and the set {τ : A_N(F;z_τ) > ξ}.
- *External* are: Γ_y, T, T_j, the group J in (3.6), ρ(f,y), the relation ≼ and the standard part.
- Overspill, underspill and "least element" are used only for internal sets.
- A counterexample to the bound gives an internal f with values in ℤ (not only in \*ℤ), because |g_n| ≤ M, and ‖f‖\_𝓑 ≤ M.
- "Not on d": 2.3 replaces ℝ^d by ℝ^D before the ultraproduct is formed. So the components have the same dimension D, and the constant 2d in Lemma 2 is a fixed natural number.

**(b) Lemma 1.** The uniqueness is correct for arbitrary (external) subgroups. Internal groups K_j enter only through their traces (K_j)\_y. Lemma 4(b) translates "commensurable in Γ" into "commensurable at y" and back, if y is full for the groups in question. The text always has this when it uses it.

**(c) Lemmas 2 and 3.** Cohen's theorem is used in its qualitative form for integer-valued functions on an arbitrary discrete abelian group. The dual group of Γ_y is compact, but in general not metrizable. This is covered: [GS], Theorem 1.1, is stated for all locally compact abelian groups. For integer values see also T. Sanders, arXiv:1610.07092v5, Theorem 12.3 (p. 51). Lemma 3 claims the equality only on Γ_y, and no extension to H is claimed. I checked all uses of Lemma 3: in Lemma 5(a), (6.1), (6.2), Lemma 6(d) and at the point y in Lemma 7 only values on Γ_y are used; in Section 8, r = 0, one has H ⊂ Γ_x, so that Γ_x already contains everything. In Lemma 7 the global cosets D_j are compared with f only through ρ(f',y) = 0, and the passage to other points is Lemma 6(c). So nothing is missing.

**(d) Lemmas 4 and 5.** No limit has to exist: A_N(F;z) is a bounded element of \*ℚ, so its standard part exists. The proof of (a) shows also that it does not depend on N; this is not claimed and not needed. The dependence on z is Lemma 5(c), and it is correct (see above). Boundary points, open and closed half-spaces and sets Ω with empty interior are covered, because only convexity is used. If Ω has empty interior, some groups have no full points. Then ρ(f,·) = 0 for them, and the statements are empty or trivial. The cases r = 0 and K finite are covered (see Lemma 4 above).

**(e) Lemmas 6 and 7.** That the part of maximal dimension "does not depend on the point" has the following exact meaning, and this is proved: there is one finite sum g = Σm_j1_{D_j} of internal cosets of dimension r such that ρ(f−g,y) = 0 for all y ∈ C∩P. The function f' satisfies all hypotheses again.

## 4. Examples

Here Γ is an ultrapower of ℤ or ℤ², ω is an infinite natural number, and a ≪ b means n|a| ≤ b for all n ∈ ℕ.

1. **Ω = [0,∞).** P = \*ℕ, Γ_y = {p : |p| ≪ y}, and y ≼ y' means y' ≥ ηy with a non-infinitesimal η > 0. The group q\*ℤ is full at y if and only if q ≪ y. For f = 1_{2\*ℤ}+1_{ω\*ℤ}−1_{{5}} one finds N(y) = 0 for finite y, N(y) = 1 for infinite y with not ω ≪ y, and N(y) = 2 for ω ≪ y. Lemma 7 takes y ≫ ω and gets the cosets 2\*ℤ and ω\*ℤ and f' = −1_{{5}}. If one takes a smaller infinite y by mistake, one gets exactly the situation N(y\*) = N(y)+1 of the proof. The open half-line (0,∞) gives the same.
2. **Ω = [0,1], π_n(a) = a/n.** With ω = [n] one has P = {0,…,ω}, Γ_y = {p : |p| ≪ min(y,ω−y)}. The group q\*ℤ with q ≪ ω is full in the deep points. If not q ≪ ω, it is never full, C∩P is finite and ρ = 0. One has 1 ≼ ω/2, but not ω/2 ≼ 1.
3. **P = ℕ², cosets of rank one through the corner.** For H = \*ℤ² all parts of 1_{\*ℤ(1,1)}, 1_{\*ℤ(1,0)} and 1_{(a,b)+\*ℤ(1,−1)} have dimension ≤ 1, so ρ = 0. For r = 1: \*ℤ(1,1) is full at (t,t) if and only if t is infinite. \*ℤ(1,0) is full at the boundary points (t,0) with infinite t, and the boundary makes no difficulty. \*ℤ(1,−1) is full at y if and only if min(y_1,y_2) is infinite.
4. **Triangle x, y ≥ 0, ωx+y ≤ ω².** At the centre Γ_y = {|p_1| ≪ ω, |p_2| ≪ ω²}. The group q_1\*ℤ×q_2\*ℤ is full there if and only if q_1 ≪ ω and q_2 ≪ ω². The group \*ℤ² = \*ℤ(ω,1)+\*ℤ(ω+1,1) is full, though these two generators are not in Γ_y. The text never assumes that generators of K lie in K_y.
5. **Angle 0 ≤ x_2 ≤ x_1/ω (infinitesimal opening).** In the basis (1,0), (ω,1) of \*ℤ² it is the quadrant. \*ℤ² is full at y if and only if y_2 and y_1−ωy_2 are infinite. In general all notions of Sections 3 to 6 are invariant under invertible internal affine maps of \*ℝ^d. So the size of the sides and of the angles plays no role.
6. **Degenerate cases.** Ω = {0}: Γ_y = ker π, all dimensions are 0. Ω a segment in the plane: only the direction of the segment gives full points. π not injective: groups K ⊂ K' of the same dimension with [K':K] = ∞ occur, so there are comparable classes of maximal dimension. Lemma 1(b) (with 𝔥 ≥ [T]) and the sets J, J° in Lemma 6 treat them correctly.
7. **Lemma 3 with a "wrong" function far away.** P = \*ℕ, y = ω, g = 1_{2\*ℤ} for |p| ≤ ω/10 and g = 1_{3\*ℤ} for |p| > ω/10. T̃ is not a group, but q = 11 is in X, and the lemma gives K = 2\*ℤ.
8. **Consistency with Theorem E.** For Ω_0 and f = 1_{\*V} one has ρ = 0 for every C. (Otherwise the support would contain four different points u, u+v_1, u+v_2, u+v_1+v_2, but a plane contains at most three points of the moment curve.) All statements of Sections 3 to 6 remain true. Only Lemma 8 (through Lemma G) fails. So Sections 2 to 6 do not prove too much.

I checked (3.4), Lemma 4(a) and the chain z_τ of Lemma 5(c) for these domains also by machine in exact arithmetic (Section 6).

## 5. Second derivation of Lemma 5(a),(c) and of the decisive step of Lemma 6(c), without nonstandard language

The derivation does not use Lemma 3 and not the groups Γ_y. It uses the quantitative idempotent theorem only for the groups ℤ^l: an integer-valued G ∈ B(ℤ^l) with ‖G‖ ≤ M is a sum of at most k = k(M) functions ±1_{y+T} (Sanders, Theorem 12.3 with δ = 1: at most 2M subgroups, and for each of them integer coefficients with ℓ¹ norm ≤ L(M)).

**Notation.** Δ is an abelian group, g ∈ B(Δ), ‖g‖ ≤ M, v_1,…,v_l ∈ Δ, θ(a) = Σa_sv_s for a ∈ ℤ^l, |a| = max|a_s|, A_N(x) = N^{−l}Σ_{a∈[0,N)^l}g(x+θ(a)). A point x ∈ Δ is *R-admissible* if g(x+θ(a)) ∈ ℤ for all |a| ≤ R. Let 𝒮 = {Σ_{j≤k}ε_ju_j : ε_j = ±1, u_j ∈ {0,1,1/2,1/3,…}}. This set is compact and countable.

**Proposition Q.** Let M ≥ 1, l ≥ 1, 0 < ε < 1. There are N_0 and R which depend only on M, l, ε, such that for all Δ, g, v_s as above:  
(a) If N ≥ N_0 and x+θ(a) is R-admissible for all a ∈ [0,N)^l, then A_N(x) has distance ≤ ε from 𝒮.  
(c) If x' has the same property, and x and x' are joined by a chain x = x_0,x_1,…,x_n = x' of R-admissible points with x_{τ+1}−x_τ ∈ θ({−1,0,1}^l), then |A_N(x)−A_N(x')| ≤ ε. The length n of the chain does not matter.

*Proof.* Choose real numbers ξ_0 < … < ξ_h outside 𝒮 with ξ_0 < −k−1, ξ_h > k+1 and ξ_{j+1}−ξ_j ≤ ε/16. Let δ = min(ε/16, min_j dist(ξ_j,𝒮)) > 0 and c_l = (1+2l)^l. Choose natural numbers K ≥ 2 with (kc_l+(l+4)M)/K ≤ δ/4, κ = K^{k+2}, I ≥ 8M/δ, and R_2 = κ^{I+1}.

*Compactness.* There is R = R(M,l,R_2) such that every h ∈ B(ℤ^l) with ‖h‖ ≤ M and h(a) ∈ ℤ for |a| ≤ R agrees on {|a| ≤ R_2} with an integer-valued G ∈ B(ℤ^l), ‖G‖ ≤ M. Otherwise there are h_n, integer-valued on {|a| ≤ n}, for which this is false. A subsequence of the measures converges weak\*, so h_n → h_∞ pointwise, ‖h_∞‖ ≤ M, and h_∞ is integer-valued everywhere. For large n of the subsequence h_n = h_∞ on {|a| ≤ R_2}, a contradiction.

*One measure that dominates all translates.* Let g(a) = ∫χ(a)dν(χ). Define t: Δ̂ → 𝕋^l by χ(v_s) = e^{it_s(χ)}. Let σ be the image of |ν| and ν_x the image of χ(x)dν(χ). Then g(x+θ(a)) = ∫e^{ia·t}dν_x(t), and |ν_x| ≤ σ **for all x ∈ Δ**, σ(𝕋^l) ≤ M. Let |t| = max_s|t_s|, |t_s| ≤ π. The sets E_i = {κ^{−i−1} < |t| ≤ κ^{−i}}, i = 1,…,I, are disjoint. So there is i ≤ I with σ(E_i) ≤ M/I ≤ δ/8. This i depends on g and on the v_s, but not on x. Let β(x) = ν_x({|t| ≤ κ^{−i−1}}). Then:

(1) |β(x+θ(b))−β(x)| ≤ ∫\_{|t|≤κ^{−i−1}}|e^{ib·t}−1|dσ ≤ lMκ^{−i−1} ≤ δ/4 for |b| ≤ 1.

(2) |A_{N'}(x)−β(x)| ≤ δ/8+(l+π)M/K ≤ δ/2 for all x and all N' with Kκ^i ≤ N' ≤ κ^{i+1}/K. [A_{N'}(x) = ∫D dν_x with D(t) = Π_sN'^{−1}Σ_{0≤a<N'}e^{iat_s}, |D| ≤ min(1,π/(N'|t|)), |D−1| ≤ lN'|t|. The parts |t| ≤ κ^{−i−1}, E_i, |t| > κ^{−i} contribute at most lM/K, δ/8, πM/K.]

(3) If x is R-admissible, then dist(β(x),𝒮) ≤ δ/2. Let G belong to h(a) = g(x+θ(a)) as in the compactness statement, G = Σ_{j≤k}ε_j1_{y_j+T_j}. For a subgroup T ⊂ ℤ^l let λ(T) be the smallest λ such that T contains l linearly independent vectors with |·| ≤ λ (∞ if rank T < l). For N' ≥ K the density D' of y+T in [0,N')^l satisfies  
 (i) |D'−1/[ℤ^l:T]| ≤ c_l/K if λ(T) ≤ N'/K, and (ii) D' ≤ 1/N' ≤ c_l/K if λ(T) > N'.  
[(i): tile ℝ^l by the translates of the fundamental parallelepiped of the lattice generated by the l vectors; its points have coordinates in (−lλ,lλ). So D'·[ℤ^l:T] is between (1−2lλ/N')\_+^l and (1+2lλ/N')^l. (ii): the differences of points of (y+T)∩[0,N')^l are vectors of T with |·| < λ(T), so they lie in a proper subspace. The points lie in a hyperplane, so there are at most N'^{l−1} of them.]  
Consider N'\_m = K^{m+1}κ^i, m = 0,…,k. They are in the range of (2), because κ = K^{k+2}, and N'\_m ≤ R_2. The k+1 intervals (N'\_m/K,N'\_m] are disjoint. So for one m no λ(T_j) is in (N'\_m/K,N'\_m], and for N' = N'\_m the number A_{N'}(x) has distance ≤ kc_l/K from 𝒮. With (2) this gives (3).

(4) For a chain as in (c) |β(x_0)−β(x_n)| ≤ ε/8. Suppose that some ξ_j lies between Re β(x_τ) and Re β(x_{τ+1}). By (1) |Re β(x_τ)−ξ_j| ≤ δ/4, and by (3) there is s ∈ 𝒮 with |Re β(x_τ)−s| ≤ δ/2. So |ξ_j−s| ≤ 3δ/4 < δ, a contradiction. So all Re β(x_τ) are in one interval between neighbouring ξ_j. Since |Im β(x_τ)| ≤ δ/2, |β(x_0)−β(x_n)| ≤ ε/16+δ ≤ ε/8.

(5) Let N ≥ N_0 = ⌈32lMκ^{I+1}/ε⌉, let x be as in (a), and N' = Kκ^i. Then A_N(x) differs from the mean of the numbers A_{N'}(x+θ(a)), a ∈ [0,N)^l, by at most 2lMN'/N ≤ ε/16. By (2) and (4) each of these numbers differs from β(x) by at most δ/2+ε/8. So |A_N(x)−β(x)| ≤ ε/16+ε/32+ε/8 < ε/4. With (3) we get (a), and with (4) |A_N(x)−A_N(x')| ≤ ε/2+ε/8 < ε. ∎

**Lemma 5(a),(c) follow.** In the proof of Theorem A all functions F are ultraproducts of restrictions of functions in B(Δ_n) with bounded norms. Let z ≼ z', z'−z ∈ V, N infinite, Nv_s ∈ Γ_z. The points z_τ of the text form a chain with steps in θ({−1,0,1}^l), and z_τ+θ(a) ∈ P for |a| ≤ 2N, because Γ_z ⊂ Γ_{z_τ}. So for every standard ε > 0 Proposition Q can be applied in almost all components, and |A_N(F;z)−A_N(F;z')| ≤ ε. In the same way st A_N(F;z) ∈ 𝒮 ⊂ ℚ.

**The decisive step of Lemma 6(c) in standard language.** For all M, l there are N_0, R with the following property. Let g ∈ B(Δ), ‖g‖ ≤ M, let m ≠ 0 be an integer, let N ≥ N_0, let x and x' be joined by a chain as in (c), and let x+θ(a) and x'+θ(a) be R-admissible for a ∈ [0,N)^l. Then it is impossible that g(x+θ(a)) = 0 for more than 3/4 of the a ∈ [0,N)^l and g(x'+θ(a)) = m for more than 3/4 of them. *Proof.* We may assume |m| ≤ M. Let q be a polynomial with q(m) = 1 and q(m') = 0 for the other integers |m'| ≤ M. Then q∘g ∈ B(Δ) has a norm ≤ C(M) and is integer-valued where g is. Apply Proposition Q to q∘g with ε = 1/4. The two densities would differ by more than 1/2. ∎

This confirms the most critical step of my part by an independent argument.

## 6. Tests (they are no proofs)

The programs are in `checks/integer-valued-transforms-1`.

- `lemma2.py`, `lemma2_torsion.py`, `lemma2_d3.py` (exact integer arithmetic; in d = 3 one membership test with a linear program): Lemma 2 for random local groups. 900 cases with d = 1, 2, 650 cases with Δ = ℤ^d×ℤ/m, d = 1, 2 (π not injective), 11 cases with d = 3. No violation. For d = 3, 𝔅 = conv(±e_1,±e_2,±e_3,±(1,1,1)) and T_0 = {0,±e_1,±e_2,±e_3} one has (1,1,1) ∈ B∩⟨T_0⟩, but (1,1,1) ∉ T_0. (By hand: the functionals x_1, x_1−x_2 and x_1+x_2−x_3 are ≤ 1 on 𝔅, so 2e_1, e_1−e_2 and e_1+e_2 are not in 𝔅, and T_0 satisfies the hypothesis.) So some shrinking of B is necessary in Lemma 2.
- `omega.py`, `ex_f.py`, `ex_f_rank1.py` (exact arithmetic with Laurent polynomials in ω = [n!]): (3.4), Lemma 4(a) and the chain z_τ of Lemma 5(c), also with nonstandard τ and R. Domains: closed and open half-line, [0,ω²], ℕ², the triangle (0,0), (ω²,0), (0,ω³), the angle 0 ≤ x_2 ≤ x_1/(ω+½) closed and open, a segment with empty interior; also cosets of rank one along the edges and through the corners. No violation.
- `propQ_density.py` (exact): the density estimates (3)(i),(ii) of Section 5 for l = 1, 2. No violation.
- `norms.py` (numerical): the smallest norm of an extension from [0,N) for N = 8,16,…,128. It is 1.00 for the even numbers. For "even numbers in the left half, odd numbers in the right half" it is 1.29, 1.57, 1.82, 2.06, 2.29. For "2ℤ on the left, {0,1 mod 4} on the right" (density ½ on both sides) it is 1.67, 2.01, 2.27, 2.54, 2.80. It grows like log N. This is what Lemma 6(c) predicts: the part of maximal dimension cannot change along the interval if the norm is bounded.
- `cosets_vs_norm.py` (numerical): all sets Λ ⊂ [0,N) with 0 ∈ Λ, N = 6, 8, 9, 10, 11. The smallest norm among the sets that need s = 1, 2, 3, 4, ≥ 5 cosets is about 1, 1.16, 1.33 to 1.34, 1.42 to 1.44, 1.49 to 1.52. This agrees with Theorem A(i) for D = 2.

## 7. Findings: optional remarks only

- **R1 (line 97, (C)); cosmetic.** (C) is used for the groups Γ_y and H_y, which are in general uncountable. The hypotheses are satisfied, but the reader finds the reference only in Section 14. Possible addition after (C): "Here Δ can be any abelian group, also an uncountable one; see [GS], Theorem 1.1, for the compact group Δ̂."
- **R2 (line 117); cosmetic.** After passing to a subsequence (n_k), "no representation with s ≤ n" becomes "no representation with s ≤ n_k", and so also with s ≤ k. This is what is used at the end of 2.4. Possible addition: "(Since n_k ≥ k, the k-th function of the subsequence has no representation with s ≤ k.)"
- **R3 (notation); cosmetic.** Some letters have two meanings: J is a group in the proof of (3.6) and a set of indices in Section 6; N is the side of a box in Sections 5 and 6 and a function N(y) in Lemma 7; l is a number and in line 302 an element of L; m is a Haar measure in 2.2 and an integer later. I found no place where this leads to an ambiguity.

I found nothing that must be changed.

## 8. General points

- *Is a constant used before it is chosen?* No. The only place with a longer chain of choices is Lemma 6(c); the order is given in Section 2 above.
- *Does a constant depend on something it must not depend on?* No. Sections 3 to 6 contain only finiteness statements about one fixed ultraproduct. The uniformity in Δ, π, Ω, g (and d in case (i)) comes from the proof by contradiction in 2.4. So L(M,D) and L'(M) are not effective, and the text says so.
- *Is a sentence stronger than what is proved?* I found none in lines 89–306.
- *Unstated assumptions?* None. The text says correctly (lines 154 and 316) that up to Section 6 only the convexity of Ω is used.
- *Quoted theorems.* Cohen's theorem: integer-valued g ∈ B(Δ) on a discrete abelian group; satisfied for g° on Γ_y (Lemma 3) and for f_y on H_y (Section 6). (N) and (S) are proved in the text. The rest is standard (Łoś, saturation, Hahn–Banach, Riesz).

## 9. Outside my part

I read the whole text. Sections 7 and 8 I also checked in detail for myself: Lemma G with the criterion (7.4), the types and (7.5), the Steps 3 to 6 and the exclusion of case (o); Lemma 8 with (7.7), the moments, (7.8), (7.9) and the overspill; the induction (8.1). Sections 1 and 9 to 14 I read critically, but not line by line. I found no error. This is not a verdict on these sections.

In the proposed text for the sheet statement (5) and the paragraph "Method" for (5) agree with the text and claim no more than Theorem A and Sections 2 to 8 prove.

## 10. What I did not do

- I did not check the literature in Section 14, except the two sources named in Section 3(c), which I read at the places cited.
- I did not check [V1]. Sections 2 to 6 do not use it.
- The tests in Section 6 are finite. They support the statements, but they prove nothing.
