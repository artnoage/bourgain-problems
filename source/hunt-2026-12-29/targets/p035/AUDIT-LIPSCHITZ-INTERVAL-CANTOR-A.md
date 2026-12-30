*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-LIPSCHITZ-INTERVAL-CANTOR.md`, Sections 0 to 5 and 8 to 10; the lemmas of Sections 6 and 7, which `AUDIT-LIPSCHITZ-INTERVAL-CANTOR-B.md` is about, are taken as given. All findings are carried out in the published version. Bourgain's paper has the pages 245 to 253, and the sentence that is quoted from it is on p. 245, a page without a printed number (the report follows the record of the publisher and says 246 to 253). sha256 of the original report: 8cde14fe14c363f0a3f4914ea475cd328ade59ab49ad415cf5eb25f3a757064d.*

# Audit A of `NOTE-LIPSCHITZ-INTERVAL-CANTOR.md`: Sections 0 to 5 and 8 to 10

*Object:* the audited version of the note (889 lines, sha256 `fa002526…`, checked), and the parts of `NOTE-TREES-AND-SCALES.md` = [T] (audited second version, sha256 `f3d9f727…`, checked) which it quotes.
*My part:* Section 0 with all reductions and paragraphs, Sections 1–5, 8, 9, 10. The lemmas of Sections 6 and 7 are taken as given; I checked that they are used with the right hypotheses.
*Date:* 30 December 2026. This report was written by an AI system. "l. 90" means line 90 of the audited version; the published version has other line numbers.

The text does not claim to decide Bourgain's question (α = 1). It says so at the places where a reader could misunderstand it (l. 18, 28, 92), and that is correct.

---

## 1. Verdicts

**My part as a whole: VALID WITH MINOR FIXES.** I found no mathematical error, no gap and no circle in the choice of the parameters. The fixes are Findings F1–F3 below. They concern one heading, one sentence and missing references. No proof has to be changed.

| Statement | Verdict |
|---|---|
| Quotes of [T, Prop. 2.1, Lemmas 2.2, 2.3, App. A, Thm 10] | VALID |
| (0.1) | VALID |
| Lemma 0.2 (coding, extension operator, subsets) | VALID |
| Lemma 0.3 (random ultrametrics) | VALID |
| Theorem 2, from Theorem 1 | VALID |
| Corollary 3 | VALID (credit: F2) |
| Corollary 4(a), 4(b) | VALID (optional clarification: F4) |
| Remark 5 | VALID WITH MINOR FIXES (F1: the heading says more than is proved) |
| "What this settles / does not settle / is due to others" | VALID WITH MINOR FIXES (F1–F3) |
| "Scalars" (complex case) | VALID |
| (1.1)–(1.6), forest of windows | VALID |
| Lemma 2.1; (2.2), (2.3), (2.4) | VALID |
| Lemma 2.2 | VALID |
| (3.2), (3.3), (3.5); "Prop. 3.1 implies that there is no system" | VALID |
| Lemma 4.1; (4.3), (4.4); (4.6)–(4.9) | VALID |
| (5.1), Lemma 5.1, Lemma 5.2, (5.2) | VALID |
| Section 8 = Proposition 3.1 (given Sections 6, 7) | VALID |
| Section 9 (parameters, existence of I_k, π_k) | VALID |
| (10.1) | VALID |
| Theorem 1 (given Sections 6, 7) | VALID |

---

## 2. Findings

**F1. Remark 5 is worded more strongly than it is proved.** *Place:* heading of Remark 5 (l. 32), and l. 90 "By Remark 5 the statements do not follow from the DPP of the C(K)-spaces". *Problem:* the proof shows that Lip_0([0,1]×Y) is not isomorphic to a complemented subspace of a C(K)-space, and that F([0,1]×Y) is not isomorphic to a subspace of an L_1-space. It cannot show that a statement "does not follow". *Seriousness:* wording. *Corrected text:*
- heading: "**Remark 5 (these spaces are not complemented subspaces of C(K)-spaces).**"
- l. 90: "By Remark 5 the spaces Lip_0([0,1]×Y) considered there are not isomorphic to complemented subspaces of C(K)-spaces, so their DPP cannot be obtained from that of the C(K)-spaces by passing to a complemented subspace."

**F2. Credit: for the small space C^{1,α}\_\*(T^d) the DPP of the space and of its dual is an easy consequence of Bourgain 1984.** *Place:* Corollary 3 and the last sentences of l. 94. *Problem:* J. Bourgain, *The Dunford–Pettis property for the ball-algebras, the polydisc-algebras and the Sobolev spaces*, Studia Math. 77 (1984), 246–253, Proposition 2, gives the DPP of X and X^\* for X = C^{1,α}\_\*(T^d), in the same way as for C^{(k)}(T^d) there (proof in 2.1). It does not give the bidual, the higher duals, property (L), or Lip_0(I×Y). Bourgain writes on p. 246 "at this point it is not clear how they can be localized in order to show DPP of the bidual spaces". *Seriousness:* credit only; no statement of the text is wrong. *Text to add in "What is due to others":* "For the small space C^{1,α}\_\*(T^d) itself, the DPP of the space and of its dual follows already from Bourgain's Proposition 2 in Studia Math. 77 (1984), 246–253, in the same way as for C^{(1)}(T^d): the space is isometric to a closed subspace X of C(G,R³), G = T×T^{d−1}×T^{d−1}, for which all operators X → C(G,R³)/X, f ↦ φf+X, φ ∈ C(G), are compact. New in Corollary 3 are the bidual, the higher duals and property (L)." ([T, Section 13] already gives this credit to the same Proposition 2 for the predual in [T, Corollary 3].)

**F3. Missing references on the relation to Lip_0([0,1]²).** *Place:* l. 90–94. *Problem:* whether Lip_0([0,1]×Δ), Δ the middle-third Cantor set, is isomorphic to Lip_0([0,1]²) is stated as undecided in [KK, Section 6], and it belongs to Questions 3 and 4 of R. J. Aliaga, *Lipschitz spaces over non-porous sets*, arXiv:2507.12119v2 (25 February 2026). The reader should know this, because [0,1]×Δ is covered by Corollary 4(b): a positive answer would, together with Corollary 4(b), decide Bourgain's question positively for d = 2. In the other direction S. Hamad, *A third isomorphism class of Lipschitz spaces over planar sets*, Hexagon 2612.05198v1 (21 December 2026; preprint, its text and proofs were generated by an AI system according to its acknowledgment, so I treat it as unverified) states for K = {Σ_{j≥1} ω_j 2^{−j(j+5)/2} : ω_j ∈ {0,1}} that Lip_0([0,1]²) is not even isomorphic to a complemented subspace of Lip_0([0,1]×K). This K is bi-Lipschitz equivalent to an ultrametric space with doubling constant 2, so Corollary 4(b) covers it, too. A reader may also ask whether Corollary 4 decides the question by the back door, since Lip_0(M) ≅ Lip_0(R^d) for every non-porous M ⊂ R^d (Aliaga, loc. cit., Theorem 3.7). It does not: for d ≥ 2 every subset of R^d to which Corollary 4 applies is porous; I give a proof in 2.2. *Seriousness:* incomplete references. *Text to add in "What this does not settle":* "For every non-porous set M ⊂ R^d the space Lip_0(M) is isomorphic to Lip_0(R^d) (R. J. Aliaga, arXiv:2507.12119v2, Theorem 3.7), but for d ≥ 2 the subsets of R^d in Corollary 4 are all porous. It is not known whether Lip_0([0,1]×Δ), Δ the Cantor set, is isomorphic to Lip_0([0,1]²) ([KK, Section 6]; Aliaga, loc. cit., Questions 3 and 4). If it is, then Corollary 4(b) gives a positive answer to Bourgain's question for d = 2. For the thinner Cantor set K = {Σω_j2^{−j(j+5)/2}} S. Hamad (Hexagon 2612.05198v1, not refereed) states that Lip_0([0,1]²) is not isomorphic to a complemented subspace of Lip_0([0,1]×K)."

**F4–F8. Optional clarifications (nothing is wrong).**
- F4, l. 46: for diam Y > 1 one divides the metric by diam Y; then the interval becomes [0,1/diam Y], and one uses the last sentence of Lemma 0.2 (subsets). Say so.
- F5, l. 76, "with one m for all j,ω": add "since a doubling constant may be replaced by any larger integer".
- F6, l. 867: err consists of 6 (not 7) quantities which are at most δ/(100C_3B_k). The bound with 7 is true.
- F7, l. 869: the point "c_0 ∈ Γ'" has the same name as the constant c_0 of Proposition 3.1. Rename it.
- F8, Section 4.2: for k = 1 and k = q the empty product is one point and the empty sum is 0. Bourgain's 1984 paper is openly accessible, so l. 94 could quote p. 246 instead of the sheet of P035.

### 2.1. Proof of the claim in F2

Let X = C^{1,α}\_\*(T^d), 0 < α < 1, G = T×T^{d−1}×T^{d−1}, and for f ∈ C^∞(T^d) and a = |y−y'|^α let

ιf(t,y,y') = ( f(t,y), a^{−1}(f(t+a,y)−f(t,y)), a^{−1}(f(t,y)−f(t,y')) ) for y ≠ y',  ιf(t,y,y) = ( f(t,y), ∂\_tf(t,y), 0 ).

Since α < 1, ιf is continuous, and with the maximum norm on R³ ι is isometric. So X is a closed subspace of C(G,R³). Let φ ∈ C^∞(G) with Lipschitz constant L and |φ| ≤ M, let φ_0(t,y) = φ(t,y,y), ‖f‖\_{1,α} ≤ 1 and u = ‖f‖\_∞. The difference φ·ιf − ι(φ_0f) consists of
- terms (φ−φ_0)·q with |q| ≤ min(1, 2u/|y−y'|^α) and |φ−φ_0| ≤ min(L|y−y'|, 2M); they are at most min(L|y−y'|, 4Mu|y−y'|^{−α}) ≤ C(φ)u^{1/(1+α)};
- commutator terms, at most C(φ)(1+|y−y'|^{1−α})u, and (φ−φ_0)f, at most 2Mu.

So ‖φ·ιf − ι(φ_0f)‖ ≤ ω_φ(‖f‖\_∞) with ω_φ(u) → 0 for u → 0. The unit ball of X is relatively compact in C(T^d). Hence S_φ: X → C(G,R³)/X, f ↦ φ·ιf + X, is compact for φ ∈ C^∞(G), and by density for all φ ∈ C(G). Then S_φ^{\*\*} maps weakly null sequences to norm null ones, which is condition (*)(ii) of Bourgain's Proposition 2. If (x_n^\*) is weakly null in X^\*, (x_n^{\*\*}) weakly null in X^{\*\*} and ⟨x_n^\*,x_n^{\*\*}⟩ does not tend to 0, the proposition gives a sequence (x_k) in X equivalent to the c_0-basis with sup_n|⟨x_n^\*,x_k⟩| > δ/2 for all k. But (x_n^\*) restricted to the span of (x_k) is weakly null in ℓ_1, so it is norm null by the Schur property; and ⟨x_n^\*,x_k⟩ → 0 for k → ∞ and fixed n. This is a contradiction. So X^\* and X have the DPP. (Bourgain states Proposition 2 for functions with values in a finite-dimensional Hilbert space and for scalar multipliers φ ∈ C(G), as it is needed here; the Euclidean norm on R³ gives an equivalent norm on X. For scalar-valued functions, subspaces with this compactness property are called *strongly tight*, and the consequence for the DPP is stated in S. Saccone, *Tight uniform algebras*, in: Holomorphic Spaces, MSRI Publ. 33 (1998), Theorems 2.8, 2.9.)

### 2.2. For d ≥ 2 the subsets of R^d in Corollary 4 are porous (used in F3)

Let d ≥ 2, M ⊂ R^d, and let φ = (t,y): M → R×Y satisfy L^{−1}|x−x'| ≤ |t(x)−t(x')| + σ(y(x),y(x')) ≤ L|x−x'|, where σ = ρ^α for a metric ρ, 0 < α < 1, or σ is an ultrametric. Suppose that M is not porous. Then for every n there is a ball B(p,r), such that every point of B(p,(1−ε)r) has a distance ≤ εr from M, ε = 1/n. Fix δ ∈ (0,1/4), and let n be large. Choose K ≥ c_dδ^{−d} points of B(p,r/2) with mutual distances ≥ 2δr, and points x_1,…,x_K ∈ M at distances ≤ εr from them; then |x_i−x_j| ≥ δr.

For given i, j divide the segment between the two original points (its length is ≤ r) into n parts and replace the dividing points by points of M at distances ≤ εr. This gives a chain in M from x_i to x_j with n steps of length ≤ 3εr. So σ changes by at most 3Lεr in every step. If σ = ρ^α, then ρ(y(x_i),y(x_j)) ≤ n(3Lεr)^{1/α}, that is, σ(y(x_i),y(x_j)) ≤ 3Lε^{1−α}r. If σ is an ultrametric, then σ(y(x_i),y(x_j)) ≤ 3Lεr. In both cases this is ≤ δr/(2L) for large n. Hence |t(x_i)−t(x_j)| ≥ δr/(2L) for i ≠ j, while all t(x_i) lie in an interval of length ≤ 2Lr. So c_dδ^{−d} ≤ K ≤ 1+4L²/δ. For small δ this is false, because d ≥ 2. ∎

---

## 3. Record of the check, in twelve groups of questions

**(a) Lemma 0.2.** Correct. A ball of radius 4^{−i}/8 of an ultrametric space has diameter at most 4^{−i}/8 < 4^{−i−1}, so it meets only one ball of radius 4^{−i−1}; hence at most D³ subballs, and m = max(2,D³) digits suffice. |c(y)−c(y')| = d'/4 ∈ [d/4, d]. The extension operator goes through R^{1+k_0} and Whitney's linear operator, whose norm depends only on the dimension. Subsets without the base point are harmless: one moves the base point (isometry). Repeated summands and infinite index sets in (0.1) are covered: (10.1) is about arbitrary lists X_{N_1,N_1'},…,X_{N_M,N_M'}, repetitions allowed, and [T, Prop. 2.1(iv)] passes from finite sums to any index set, 2.1(iii) to complemented subspaces.

**(b) Lemma 0.3.** Correct. The probabilities in (a), the count D^6 in (b), the series in (c) (only here α < 1 is used), the doubling constant D^{6n}, n = ⌈1/α⌉, in (d), and the finite Ω (finitely many sequences of partitions of a finite set) are all right.

**(c) Theorem 2.** The constants are uniform: Step 1 has constants 1 (restriction, ultrafilter limit, scaling by s_j, retraction of [0,1] onto I_j'), the doubling constants of the finite sets are at most D², and Step 2 has the constants 1 and K(D²,α). Changing the base point is an isometry. *Corollary 3:* periodicity is handled by two arcs; φ_i has its support in the interior of B_i, so φ_ig_i extended by 0 is Lipschitz; the seminorm in y is not affected by factors that depend on t only. The convolution is a contraction because the norm is translation invariant. Step (iii) works because a system is finite, so one j serves all pairs; F-nullity passes by restriction of functionals, G-nullity by σ_j^{\*\*}. *Corollary 4(a):* Assouad and Whitney are used correctly.

**(d) Remark 5.** [KK, Theorem A] (arXiv:2610.36194v1) says: if M contains a bi-Lipschitz copy of C×K with C ⊂ R closed of positive measure and K containing a Cantor metric space, then F(M) is isomorphic to no subspace of an L_1-space, and Lip_0(M) is not isomorphic to ℓ_∞ if M is separable. This is what is used. The argument with injectivity is right: if Z^\* is complemented in C(K), then Z^{\*\*\*} is complemented in the injective space C(K)^{\*\*}, and Z^\* is complemented in Z^{\*\*\*}; so Z^\* is injective, hence complemented in ℓ_∞ (Z separable), hence isomorphic to ℓ_∞ (Lindenstrauss). *Does the DPP follow from known results?* For Lip_0(I×Y), its duals and the bidual of C^{1,α}\_\*: I found no such route. Mason's theorem gives only the DPP of F(M), and the DPP does not pass to duals in general ((⊕ℓ_2^n)\_{ℓ_1} has the Schur property, its dual contains a complemented copy of ℓ_2). Bourgain's 1984 theorem gives only X and X^\* for separable spaces of "C(K)-type". For C^{1,α}\_\* itself and its dual the DPP does follow from a known result: Finding F2.

**(e) Sections 1 and 2.** All correct; record in Section 5, second derivation in 4.1. Strands and the root are handled correctly in Lemma 2.1 and in Lemma 2.2. The use of independence is right: given i_k = l, the start windows and units of l are fixed, and the events for i_j, j ≠ k, are independent of i_k.

**(f) Section 3.** (3.3) needs only that every pair (𝐣_t,β) lies in at most one 𝒩_J(k) and in at most one 𝒞_J(k). (3.5) uses that the events are contained in events of i_j alone. [T, Lemma 2.3] is applied with p_0 = c_2δ to the infinite sequence (I_j,π_j)\_j, which is fixed before q and before G is used. q depends on F, δ, m, R through this sequence and on G only through 𝔊_{r_0}. This is the permitted dependence, since N(F,G,δ) = max I_q.

**(g) Section 4.** Correct. φ_J and D_J depend only on J (one choice for every J, made before 𝐉 and τ). (4.8) needs exactly this, because it is applied to G(J) = h|φ_J(w)| and hr(β)|D_J(t,β^e)|. The sets ℒ(e), 𝒳(e) depend on 𝐉 and e, but not on τ. Second derivation in 4.2.

**(h) Section 5.** Correct with ties and zeros: a_u is constant on {n = q_u}; q_{1/3} = q_{2/3} is allowed; for n = 0 one gets b_n = 1; children N(P') = 0 do no harm; leaves have λ(P) = N(P). In Lemma 5.2 the case p = 0 is treated, and e_± have means ≥ 1/3 − 1/12 = 1/4.

**(i) Sections 8 and 9.** No circle; see the table in Section 6. (2.1) follows from the F-nullity as claimed: the number of functionals and the radius depend only on m, R, Λ_k, κ_k, μ_k, and not on N, N', n_\*, the window or the system.

**(j) Section 10.** Correct. Different summands go to different cells of rank j+1, so equal summands are allowed. The limit along the ultrafilter keeps the norm, and 𝖡𝖠 = id. "Uniformly" is justified, because Lip_0(M_N) and Lip_0(M_∞) are 1-complemented in the same space E.

**(k) Computer tests.** Section 7. No failure. Mutation tests show that the programs find errors if the rules are weakened.

**(l) Literature.** Section 8. I found no source that contains Theorem 1 or Theorem 2, and no easy derivation from known results, except for the part named in F2.

---

## 4. Second derivations

### 4.1. The most critical step of my part: the conflict rule

The critical point of Sections 2, 4 and 9 is that the served sets of different labels are disjoint although the price of a label group j depends only on λ_j and not on the later λ_k. Here is a proof of Lemma 2.1 which uses only indices.

*Fact 1.* If one goes from a k-window to its parent, the index does not change or decreases by 1. (Node step inside a rank: 0; node step to the next rank, strand chain, root chain: 1.) So the indices of the windows between W_1(V) and V fill the whole integer interval [s,n], and i_k is busy at all these windows. The same holds for i_j and [s',n'].

*Fact 2.* For integers a, a' and M ≥ 1 we have |⌊a/M⌋−⌊a'/M⌋| ≤ |a−a'|. So d does not increase if two intervals of a grid are replaced by their ancestors in a coarser grid.

Let K_x, K'\_x ∈ 𝒢_x be the ancestors of K and K' (x ≤ n, x ≤ n'). By hypothesis d(K_n,K'\_n) ≤ 5, so d(K_x,K'\_x) ≤ 5 for all x ≤ n. All nodes on both paths contain β, so any two of them meet.

*If s' < s:* s−1 belongs to [s',n'], because s−1 < n ≤ n'. So i_j is busy at a window with the index s−1 and the interval K'\_{s−1}, while I_{s−1} = K_{s−1}. This is (e) at W_1(V).

*If s ≤ s':* let x = min(n,s'). Then x ∈ [s,n], so i_k is busy at a window with the index x and the interval K_x, and the ancestor of I' = K'\_{s'} in 𝒢_x is K'\_x. It remains to see s'−(λ_k−λ_j) ≤ x. This is trivial for x = s'. If x = n < s', then β is not a strand (for strands n = n' ≥ s'), and s' ≤ n' = n+λ_k−λ_j. This is (l) at W_1(V'). ∎

For (2.3): if 𝐣 ⊂ K^{(2)} and 𝐣 ⊂ (K'\_n)^{(2)}, then K and K'\_n are at distance ≤ 2 from the interval of 𝒢_n that contains 𝐣, so d(K,K'\_n) ≤ 4.

*Price.* For an earlier group j < k only the index s−1 is looked at. The nodes b' of this index which meet b lie on the path above b, because their rank s−1+λ_j is smaller than s+λ_k; there are at most max(m−1,1) of them, and 11 intervals. For a later group j > k there are λ_j−λ_k+1 ≤ λ_j indices, 11 intervals and at most m^{λ_j+1} nodes for each. So the price of the group j is at most 11(λ_j+1)m^{λ_j+1}γ_j in both cases. It does not contain λ_k for k ≠ j. This is why γ_j can be chosen after λ_j and before all later parameters. If one used the range of (l) also for the earlier labels, the price of γ_j would grow with λ_k, and the choice of the parameters in Section 9 would be circular.

### 4.2. The copies: exact form of (4.8)

Let e ∈ ℰ, p = π_>{J_> bad for e} ≤ γ_>, and let J_< be not bad for e. Then (J_<,r) ∈ 𝒳(e) if and only if 𝐉_r is bad for e and 𝐉_{r'} is bad for some r' < r. By independence, for 𝐆 ≥ 0,

E_𝐉[1_{𝒳(e)}(J_<,r)𝐆(J_<,l,𝐉_r)] = (1−(1−p)^{r−1})·E_{J_>}[1{J_> bad for e}𝐆(J_<,l,J_>)].

The mean over r = 1,…,m_2 gives

E_𝐉E_s[1_{𝒳(e)}𝐆(J(s))] ≤ ((m_2−1)/2)·p·E_J[1{J bad for e}𝐆(J)] ≤ m_2γ_>E_J𝐆(J).

This is (4.8) with a better constant. The bound (4.7) holds for every value of 𝐉, because for every J_< at most one r is removed: P(ℒ(e)) ≤ Σ_{j<k}γ'\_j + 1/m_2 ≤ 1/(12n_3). The purpose of the copies is that 𝒮 and π_min do not depend on the later labels; otherwise λ_k would have to be chosen after I_{k+1},…, which is impossible.

### 4.3. Theorem 2 from Theorem 1 without Lemma 0.3

Choose α < α' < 1. By Assouad's theorem (Y,ρ^{α'}) is bi-Lipschitz equivalent to a subset of some R^k, so (Y,ρ^α) is bi-Lipschitz equivalent to a subset of (R^k,|·|\_∞^β), β = α/α' < 1. As in Step 1 of the text it suffices to treat finite sets A ⊂ [0,1]^k with constants that depend only on k, β. Shift the dyadic cubes of side 2^{−j}, j ≥ −1, by a random vector θ, uniform in [0,1)^k, such that one cube of side 2 contains A+θ. Let d_θ(x,y) = 2^{−βj}, if j is the largest level for which x,y are in one cube. Then |x−y|^β ≤ d_θ(x,y) ≤ 2^β. Two points are separated at the level j+1 with probability at most k2^{j+1}|x−y|. So with 2^{−j_0} ≤ |x−y| < 2^{−j_0+1}

E_θd_θ(x,y) ≤ Σ_{j≥j_0}2^{−βj} + Σ_{j<j_0}2^{−βj}k2^{j+1}|x−y| ≤ C(k,β)|x−y|^β.

Every cube has 2^k subcubes, so the doubling constants of d_θ are at most 2^{k⌈1/β⌉}. There are only finitely many patterns of partitions of A. As in Step 2 of the text, f ↦ (f)\_θ and (g_θ) ↦ E_θg_θ show that Lip_0([0,1]×(A,|·|^β)) is complemented, with uniform constants, in a finite ℓ_∞-sum of spaces Lip_0([0,1]×(A,d_θ)). Lemma 0.2 (after division of d_θ by 2) and (0.1) finish the proof.

---

## 5. Line-by-line record

**[T, Section 2].** I proved Prop. 2.1(i)–(iv) and Lemmas 2.2, 2.3 again. (ii): local reflexivity for E^\*, then for E; test functionals are moved by adjoints and Hahn–Banach. (iii): δ becomes δ/(‖A‖‖B‖). (iv): the ℓ_∞-sum of finite-dimensional spaces is the bidual of the c_0-sum. Lemma 2.3 is proved for every p_0 > 0, and this is needed (p_0 = c_2δ). All are quoted correctly. The equivalence of the DPP of W^{1,∞}(T^d) with Bourgain's question ([T, Prop. A]) and [T, Theorem 10] are quoted correctly, too.

**Section 0.**
- Lemma 0.2: d ≤ d' ≤ 4d. Coding into {0,2}^{k_0}: distance between 2·4^{−i} − Σ_{j>i}2·4^{−j} = (4/3)4^{−i} and (8/3)4^{−i}.
- Corollary 4(b): (2/3)4^{−i} ≤ |y−y'| ≤ (4/3)4^{−i} for Y_0.
- Lemma 0.3(a): for fixed i the variable u_j must lie between ρ(y,z_i) and ρ(y',z_i), an interval of length ≤ ρ(y,y'), density 2^{j+2}; at most 2D³ centres (balls of radius 2^{−j−4} contain at most one point of Z_j). Total 8D³2^jρ. Refinement: Σ_{i≤j} ≤ 16D³2^jρ.
- (b): the centres lie in a ball of radius 2^{−j}+2^{−j−2} ≤ 2^{−j+1}; six halvings; D^6.
- (c): Σ_{j<j_0}2^{(1−α)j} ≤ 2^{(1−α)j_0}/(2^{1−α}−1) and 2^{(1−α)j_0}ρ ≤ 2^{1−α}ρ^α.
- (d): balls of d_ω are cells of 𝒬_j; n levels below at most D^{6n} cells, each of diameter ≤ r/2.
- Theorem 2, Step 1: for (t,y) with y ∈ ∪Y_j the values g_j(t,y) are defined for all large j and bounded by ‖g_j‖ times the distance from the base point; the limit is Lipschitz with the constant sup‖g_j‖ and extends to the closure. The map f ↦ f/s_j is an isometry between the spaces for the two metrics. A ball of Y_j is covered by D² balls of a quarter of the radius in Y, and those which meet Y_j lie in balls of half the radius with centres in Y_j. Step 2: |E_ωg_ω(t,y)−E_ωg_ω(t',y')| ≤ sup‖g_ω‖(|t−t'|+E_ωd_ω(y,y')).
- Corollary 3(i): Lip(B_i×T^{d−1}) with the norm max(‖·‖\_∞,Lip) is isomorphic to Lip_0([0,1]×T^{d−1})⊕K, since the diameter is bounded.
- "Scalars": Re identifies the real dual of E with (E^\*)\_R isometrically, also for E^\*; so (x_i),(Re y_i) is a system for the same F, G, δ. As a real space E is Lip_0(M_N;R)², with constants 1 and √2.
- l. 90: Lip_0(M), M ⊂ R^d bounded, is complemented in Lip_0 of a ball (Whitney), and this space in W^{1,∞}(T^d) by the operators A_1,B_1 of [T, App. A] with one ball.

**Section 1.**
- (1.1), (1.2): two points of β^1 are compared through one point of β^2.
- (1.3): X embeds isometrically into a finite-dimensional ℓ_∞ by the values f'(𝐣,c) and (f(t,c)−f(t,c'))/|c−c'|; Hahn–Banach. The functions are affine on the atoms, so the maximum over t is attained in 𝕋.
- (1.4): a pair (c,c') with |c−c'| = r(β_0) contributes to at most two halves β^e for β = β_0 and to at most one on each of the two paths below; C = 2(m−1)R/(R−1).
- Forest: the index increases by 0 or 1 from a window to its children; if a child β^e is a strand, it has the rank N+1 and β has the rank N, so the strand chain begins with n = N+1−λ; the root chain ends with n = 1−λ. (1.5) holds in all three cases. (1.6): |f| ≤ 1+1/R ≤ 2.

**Section 2.**
- If i is busy at (I,β^e) and the parent has the same interval, the parent is busy; so the parent of a start window has an interval of length R|I|. Start windows exist, because the roots are quiet.
- Lemma 2.1: see 4.1. The windows used in the proof lie on the paths, so they belong to the forest (they meet (0,1)).
- (2.2): K = K' = 𝐣. (2.3): d ≤ 4. (2.4): Θ, Θ' are intervals which contain 𝐣, so the larger of their left end points belongs to both; if the left end points are equal, neither unit is owned, which agrees with (2.4).
- Lemma 2.2, (e): at most max(m−1,1) nodes, 11 intervals. (l): for a given n the possible nodes are nodes of rank n+λ_j (if n+λ_j ≤ N), or strands (if n ≥ N+1−λ_j), or only the root (if n < 1−λ_j). In each case there are at most m^{λ_j+1}: inside a node b of rank ϱ there are at most m^{n+λ_j−ϱ}·m nodes of rank n+λ_j, and ϱ = s+λ_k ≥ n+λ_k; if b is the root and s < 1−λ_k, then n+λ_j ≤ λ_j−λ_k, or N < λ_j. So the sum of both kinds is at most γ'\_j.
- Units: min Θ belongs to at most 6 closed intervals K^{(2)}; an atom to exactly 5 (at most 5 that meet (0,1)). The last estimate: 5γ_j for 𝒩_J and 5γ_j for 𝒞_J.

**Section 3.**
- (3.2): Σ_e(𝐅(t,β^e)−𝐅(t,β))g(t,β^e) = Σ_e𝐅(t,β^e)g(t,β^e) − 𝐅(t,β)g(t,β), and the sum over β telescopes to the strands; the root term vanishes since g(t,C_N) = 0.
- (3.3): for each (𝐣_t,β) at most two indices k have the bound r(β), the others η_kr(β); so ≤ 3r(β), and C = 6(m−1)R/(R−1).
- (3.5): for a fixed final point E[|(𝐅_j^J)'| | i_k = l] ≤ η_j+γ_j, for a fixed (t,β,e) the increment is ≤ (η_j+10γ_j)r(β) in the mean; then (1.4).
- P(X ≥ c_0δ/4) ≥ c_0δ/(4C) from EX ≥ c_0δ/2, X ≤ C. The function Φ_J/C is in the unit ball of X ⊂ X^{\*\*}, so G-nullity gives {i_k : k ∈ Θ(J)} ∈ 𝔊_{r_0}, r_0 > 4C/(c_0δ).

**Section 4.**
- Lemma 4.1: 𝐓 is injective modulo constants, since all increments determine the system; val_J is the norm of the functional on 𝐓(E); its extension is given by ℓ_1-weights; dividing by u_J, w_J gives (4.1) and (4.2).
- (4.3): the test function for (t,b) has the slopes 1/h on 𝐣_{t−} and −1/h on 𝐣_{t+} for c ∈ b, and the only increment ≠ 0 is the one from the parent of b to b. The boundary cases t = 0, 1 are right with T_J = 0 outside [0,1]. For b = C_N: T_J(·,C_N) is constant and vanishes outside [0,1].
- (4.4): m_J ≤ val_J/η because u_J, w_J ≥ η. (4.9): E_𝐉B_𝐉 ≤ 4+C+3E_Jm_J ≤ C/η, by (4.5).
- (4.6)–(4.8): see 4.2.

**Section 5.**
- Lemma 5.1: Σ_P(Σ_{P'}Ψ_u(N(P'))−Ψ_u(N(P))) = −Σ_{roots}Ψ_u(N(P)) ≤ Σ_{roots}E|N(P)| ≤ Σ_PE|λ(P)|; together with E[a_uλ(P)] ≤ E|λ(P)| this gives 2ΣE|λ(P)| for each u, and 3·(2+2) = 12.
- Lemma 5.2: 0 ≤ a ≤ 3+(1/4)·4 = 4. (5.2): 4+4+6 = 14.

**Interface with Sections 6 and 7.** |ℰ(P)| ≤ 2·2R+1 = n_3, so P(ℒ(P)) ≤ n_3/(12n_3) = 1/12, the hypothesis of Lemma 5.2. (7.17) uses that v does not depend on s. Lemma 5.1 is applied to the finite forest of the quiet windows with λ_s(P) = sum of N_s over the final windows below P that are not below a quiet child; this is what the lemma needs. |ℰ(𝐣,β)| ≤ 5+1. (7.18) follows from the definitions in 2.3, 2.4 and 4.2. The sets ℰ, ℰ(𝐣,β) belong to the k-windows, so they do not depend on 𝐉 and τ. The hypotheses R³ε_1 ≤ A_2/4, μ ≤ 1/2, A_2 ≤ 1/8, 0 < ε_8 < 1, 4R^{−n_\*} < min(κ_k,A_2(k)), R^{n_\*} ≥ Λ_k, N' ≥ N+1 are all provided in Section 9.

**Section 8.** By (4.8) with 𝐆(J) = h|φ_J(w)| and the start window of w: E_𝐉Ex_1 ≤ m_2γ_>E_JΣh|φ_J|. With 𝐆(J) = hr(β)|D_J(t,β^e)| and at most 6 elements e': E_𝐉Ex_2 ≤ 6m_2γ_>E_JΣhr(β)|D_J|. The sum is ≤ 6m_2γ_>E_Jm_J ≤ 6m_2γ_>B. (8.1) holds for every value of 𝐉 with constants that do not depend on 𝐉, so one may take the mean. (8.2) and (8.3) give δ ≤ δ/4+δ/4, a contradiction.

**Section 9.** The six quantities in err: μ(1+λ²A_2^{−2}) (choice 4), ε_1 (2), (k_0+1)²/(π_min²Λ^{1/2}) (3), R^{−k_0/2} (1), Λ^{−1/4}λ²A_2^{−2} (3), π_min^{−1}(3A_2)^{1/2} (1; uses ε_1 ≤ A_2 and λ²/(A_2²Λ) ≤ A_2). So C_3B_k(err+6m_2γ_>) ≤ (6+6)δ/100 < δ/4. Σ_jγ'\_j ≤ 1/(24n_3) and γ_> ≤ δ/(100C_3m_2B_k), since choice 5 for the group j takes the minimum over all B_i, i ≤ j. *Existence of I_k, π_k:* if O_f(V) ≥ κ, then |f(t,c)−f(t',c)| ≥ κ|K| for some t,t' ∈ K^\*, c ∈ b. A net of K^\* with mesh κ|K|/8 and one point of b from every ball of radius κ|K|/8 loses at most 4·κ|K|/8. So a functional (f(t_0,c)−f(t_0',c))/(3|K|) of norm ≤ 1 has a value ≥ κ/6; similarly for D_f with the value ≥ μ/2. The number of these functionals is bounded by a number that depends only on m, R, Λ_k, κ_k, μ_k. By F-nullity each of them is large only on a set of 𝔉_{𝐫_k}, which has π_k-mass at most γ_k/𝐧_k.

**Section 10.** (i): both operators have norm 1 because atoms of length R^{−N_a'} consist of atoms of length R^{−N'}. (ii): inside a cell of rank j+1 the factor R^{−j} matches |ι_a(c)−ι_a(c')| = R^{−j}|c−c'|; for t > R^{−j} the function is constant in t; between different cells |c−c'| ≥ R^{−j}, and the values are at most 2R^{−j}‖g_a‖. The norm of 𝖠 is ≤ 4, of 𝖡 ≤ 1, 𝖡𝖠 = id. Theorem 1: 𝖠_N restricts to a grid and interpolates (norm ≤ 1), 𝖡 is a limit along the ultrafilter (norm ≤ 1), and the error is ≤ 3R^{−N−1}‖f‖ → 0. For M_N, N fixed, one uses N' → ∞.

---

## 6. The order of the parameters (no circle)

| Step | Chosen | May depend on | Used later in |
|---|---|---|---|
| 1 | C, C_3, c_0, c_1, c_2, n_3, m_2 | m, R | everything |
| 2 | ε_0 = c_1δ, η_k = 2^{−k}ε_0, B_k = C/η_k | + δ | 4, 5 |
| 3 | 𝒮_k, π_min(k) | (I_j,π_j), j < k | 4 |
| 4 | A_2(k), k_0(k); then ε_1(k); then λ_k, ε_8(k), κ_k; then μ_k | steps 1–3 | 5 |
| 5 | γ_k | λ_k, B_1,…,B_k | 6 |
| 6 | I_k, π_k | F, Λ_k, κ_k, μ_k, γ_k, max I_{k−1} | step 3 for k+1 |
| 7 | q | (I_j,π_j)\_{j≥1}, 𝔊_{r_0}, c_2δ | 8, 9 |
| 8 | N' ≥ N+1, n_\* | λ_q, κ_k, A_2(k), k ≤ q | the model |
| 9 | the system, φ_J, D_J for all J | all of the above | 10 |
| 10 | 𝐉, then T_s, then τ | φ_J, k_0 | Sections 6, 7 only |

Two places need care, and both are right. In step 5, γ_j is chosen before the later groups, and it enters the estimates for the groups k < j (through γ_>) and k > j (through (4.7)). Both conditions are included in choice 5. In step 6, the number of functionals must not depend on n_\*, N, N' or f, and it does not.

---

## 7. Computer tests (numerical evidence is not proof)

Programs and outputs are in `checks/lipschitz-interval-cantor-audit-a`. All models are small (m, R ≤ 3, N ≤ 5). After the first runs I repeated the programs, except the last two of the table, with new seeds (`run_all.sh`; outputs `out2_*.txt`). The table gives the totals of both runs. The outputs of the first runs were saved only in part; those of the second run are complete.

| Program | What was checked | Size | Failures |
|---|---|---|---|
| `test_sec12.py` | forest of windows by brute force, (1.1), (1.4)–(1.6), start windows, Lemma 2.1, (2.2)–(2.4), counts of Lemma 2.2, with true functions f | 6000 instances | 0 |
| `test_sec2_big.py` | Lemma 2.1 (all three cases), (2.2)–(2.4), counts, for arbitrary busy sets | 64000 instances, about 6·10⁷ pairs of windows that satisfy the hypothesis of Lemma 2.1 | 0 |
| `mut_sec2.py` | the same with weakened rules (below) | 2 × 150 instances per rule | as expected |
| `test_sec34.py` | (1.4), (3.2), (3.3), Lemma 4.1 by linear programming, (4.1)–(4.4), m_J ≤ val_J/η | 24000 instances | 0 |
| `test_sec4.py` | exact enumeration for (4.7), (4.8) | small cases, exact | 0 |
| `test_sec5.py` | (5.1), Lemma 5.1 (largest constant found 1.85, claimed 12), Lemma 5.2 (max a = 3, claimed 4), (5.2) (2.7, claimed 14), exact rational arithmetic with many ties and zeros | 48000 instances | 0 |
| `test_sec0_10.py` | Lemma 0.2 (coding, embedding), Lemma 0.3 (probabilities, mean, doubling constants), operators of Section 10 | 12000 instances | 0 |
| `test_sec7.py` | the interface: whole construction of Section 7 with Λ-windows, copies, weights, registers, node values; (4.7), (6.17), (7.1), (7.6)–(7.12), (7.15)–(7.18), Lemma 7.3, (7.20) | 11600 instances | 0 |
| `test_sec7b.py` | the same, with parameters for which (R3) and case (M) are more frequent | 18000 instances | 0 |
| `test_sec7_comb.py` | (R1)–(R3), (7.9), (7.10), (7.12) as purely combinatorial statements, for arbitrary sets of quiet windows, reference windows, mild windows and windows with a large short window | 160000 instances | 0 |

(The counter `pairs`, which `test_sec12.py` prints, is not used by the program; the pairs of Lemma 2.1 are counted under `triggered`.)

*Mutation tests.* To see that the programs would find an error I weakened the conflict rule (two seeds, 146089 and 140064 pairs of windows). Without (e), Lemma 2.1 fails for 27 % and 21 % of the pairs. With (l) without its lowest index it fails for 17 % and 12 %, and with (l) without the index n = s for 18 % and 15 %. With the distance 4, 3, 2 instead of 5 there are 69, 280, 957 failures for the first seed and 111, 320, 982 for the second. The disjointness then fails for 3 and 2, but not for 4, in agreement with d ≤ 4 in (2.3). So all parts of the rule are needed for Lemma 2.1. (With the index s instead of s−1 in (e) the lemma remains true.)

*The simulation of Section 7.* In the 18000 instances of `test_sec7b.py` rule (R1) was applied 318983 times, (R2) 6277 times and (R3) 639 times; there were 770768 clean correcting windows in case (N) and 11146 in case (M). No failure. The largest values found in all runs of `test_sec7.py` and `test_sec7b.py` were: 0.11 of the bound 28ε_8ρ in (7.6); |Y_s^e| ≤ 2.8 r(β) in (7.11) (claimed 13); 0.15 of the bound of Lemma 5.1; C = 4.6 in the first estimate and C = 1.9 in the second estimate of Lemma 7.3. In these runs (R3) occurred only with both windows of type 𝖫. Therefore I tested the rules also as combinatorial statements (`test_sec7_comb.py`): there (R3) occurred 8989 times with the types 𝖫𝖫, 1202 times with 𝖪𝖫, 1243 times with 𝖫𝖪 and never with 𝖪𝖪, as (7.9b) says. No failure.

---

## 8. Literature (searches up to 30 December 2026)

I searched arXiv, Hexagon, OpenAlex/Crossref data and open journal pages. I found no source for Theorem 1, Theorem 2 or the statement on the bidual in Corollary 3, and no decision of the DPP of Lip_0(R^d), W^{1,∞}(T^d) or C^{(1)}(T^d)^{\*\*} for d ≥ 2. Read, at the places named:
- J. Bourgain, Studia Math. 77 (1984), 246–253: Theorem 1, Proposition 2, Lemma 7 (X and X^\* for C^{(k)}(T^d); the bidual is left open). See F2.
- F. Mason, arXiv:2609.28842v1 (September 2026), Theorem 1 and Corollary 2: DPP of F(M), M ⊂ R^d. Quoted correctly.
- T. Kania, J. Kąkol, arXiv:2610.36194v1 (October 2026), Theorems A, D, Section 6. Quoted correctly.
- J. Bíma, arXiv:2303.03265v1, Theorem 4.9: F_p(M,ρ^α) ≅ ℓ_p for infinite doubling M; for p = 1 the dual statement is the one quoted.
- C. Gartland, arXiv:2406.10986, Theorem 4.16, Corollary 3.2. Quoted correctly.
- R. J. Aliaga, arXiv:2507.12119v2, Theorem 3.7, Questions 3, 4; S. Hamad, Hexagon 2612.05198v1. See F3.
- R. J. Aliaga, *Isomorphisms between Lipschitz and Lipschitz-free spaces*, arXiv:2612.39652v1 (23 December 2026), a survey: no statement on the DPP.
- S. Hamad, Hexagon 2612.05193v1 (21 December 2026): DPP of F(X) for Banach spaces X; only free spaces.
- F. Nazarov, lecture notes (September 2026; main theorem read): W^{1,1}(Ω) fails the DPP in dimensions > 1. These are L^1-type spaces; there is no statement on W^{1,∞} or on Lipschitz functions, and no contradiction to Theorems 1 and 2.
- A. Pełczyński, K. Senator, Studia Math. 84 (1986), 169–215, Theorem B: anisotropic spaces C_W, L_W^∞ of smooth functions are isomorphic to C or L^∞ only if W is a parallelepiped. It has no statement on the DPP and no Hölder conditions.
- S. Saccone, MSRI Publ. 33 (1998), Theorems 2.8, 2.9; T. W. Gamelin, S. V. Kislyakov, ESI preprint 710 (1999), Theorem 5.4: "strongly tight" subspaces of C(K) and the DPP of X and X^\*. No statement on biduals of spaces of smooth functions.

I did not read the reports of other AI agents who had checked drafts of the text for the author, so this audit does not depend on them.

---

## 9. What I did not check

- Sections 6 and 7 line by line; they are a subject of `AUDIT-LIPSCHITZ-INTERVAL-CANTOR-B.md`. I read them and simulated the construction (Section 7), and I found no error, but this is not an audit. My verdicts on Proposition 3.1, Theorem 1, Theorem 2 and Corollaries 3, 4 are conditional on the lemmas of Sections 6 and 7.
- The proofs of the quoted theorems of Mason, Kania–Kąkol, Bíma, Gartland and Hamad. Only Remark 5 depends on one of them ([KK, Theorem A]). Theorems 1, 2 and Corollaries 3, 4 depend on none.
- Explicit constants.
