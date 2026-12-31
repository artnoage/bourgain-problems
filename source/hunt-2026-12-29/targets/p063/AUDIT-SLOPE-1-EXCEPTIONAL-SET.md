*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is `NOTE-SLOPE-1-EXCEPTIONAL-SET.md`. Its findings F1, F2 and F3 and its remarks I3, I4 and I5 are carried out in the published version; the other remarks are only for information. Names of internal files were removed. Line numbers refer to the audited file (two less than in the published text). sha256 of the original report: ea55803b33767f76409f80a88a252b809b7564e8e026a9819935e2b1eb450f3a.*

# Audit of the note on the exceptional set E_s (P063, slope 1, property (K))

Date of the audit: 30 December 2026 (UTC).
Object: the first version of `NOTE-SLOPE-1-EXCEPTIONAL-SET.md`, 55510 bytes, sha256 `b821ca6c18707185ea9c826895b0d9b897eac96de89b0d5baea80e05ab7f72f3` (checked). "L. n" is line n of this file.
Companions, taken as given: NOTE.md ("v1"), NOTE-SLOPE-1.md ("S1"), AUDIT-SLOPE-1.md. I checked only that the object quotes them correctly and that their hypotheses hold where they are used.

## 1. Summary

**Verdict for the whole text: VALID WITH MINOR FIXES.**

I re-derived every numbered statement line by line, and at the end I went through the whole text once more, statement by statement, with the same result. (A pass in between covered the part from the definition of class S to Section 7.) I found no gap and no wrong estimate. No constant is used before it is chosen, and every dependence of constants is as stated. The fixes concern two sentences outside the proofs (F1, F2) and one dependence that should be stated openly (F3). None of them affects a theorem.

I give second derivations of the two steps that I find most critical, and a third one for Lemma 7:

* Lemma 5(c) together with Theorem 1 (Section 5.1). The new argument works on the physical side with averages of f. It does not use the supremum over κ in (1.3).
* The failure of (K) in Section 6.2 (Section 5.2). The new argument uses compactness directly and needs no test function h.
* Lemma 7 (Section 5.3), without the projection and the resonance formula (4.1).

All numerical tests agree with the text (Section 6). They are evidence, not proof.

## 2. Verdicts

| Statement | Lines | Verdict | Finding |
|---|---|---|---|
| (1.1), (1.2) | 13–18 | VALID | |
| Lemma 1 (i)–(iv) | 20, 100–111 | VALID | |
| Theorem 1, (1.3), (2.1) | 29–33, 113–117 | VALID | I1 |
| Remark after Theorem 1, (2.2) | 119–121 | VALID WITH MINOR FIXES | F1 |
| Class S, (1.4), text up to (N) | 35–55 | VALID WITH MINOR FIXES | F2 |
| Lemma 3 (i), (ii) | 127–138 | VALID | I2 |
| Lemma 4 | 147–159 | VALID | |
| Lemma 5 (a), (b), (c) | 161–185 | VALID | |
| Lemma 6 | 189–202 | VALID | |
| Theorem 2 (i), (ii), (iii) | 57–66, 204–212 | VALID | |
| Remark (what enters) | 214–216 | VALID | |
| Lemma 7 | 224–249 | VALID | |
| Lemma 8 | 251–259 | VALID | |
| Theorem 3, with the statement on what each direction needs | 70–80, 261–265 | VALID | |
| Lemma 2 | 82, 267–277 | VALID | |
| Lemma 9 (a), (b) | 283–302 | VALID | F3 |
| Corollary 4 | 86–88, 304–318 | VALID | F3 |
| Remark on the example of the S1 audit | 320 | VALID | |
| Theorem 5 | 92–94, 322–370 | VALID | |
| Remark after Theorem 5 | 96 | VALID | F3, I3 |
| Section 7 | 372–390 | VALID | I4, I5 |
| Section 8 | 392–397 | VALID | F3 |
| **Whole text** | | **VALID WITH MINOR FIXES** | F1, F2, F3 |

## 3. Findings

### 3.1 Findings that need a change of the text

**F1 (minor; a false sentence). L. 121: "(The remark is not used below.)"** Formula (2.2) of this remark is used in Section 6.1, L. 340 ("By (2.2) Λ^w(f,g,h) is the integral of û_κ(ξ) over …"), for (∗)_1 in Theorem 5. (2.2) is correct, and its short derivation is complete: the double integral converges absolutely by Cauchy–Schwarz, because ∫|û_κ|²dξ = ‖w‖² for every κ. So nothing is missing in the proof.
*Corrected text:* "(Of this remark only formula (2.2) is used below, in Section 6.1.)"

**F2 (minor; a sentence that is stronger than what is true). L. 45: "Such maps belong to the exceptional case: no part of positive measure has a Rajchman image."** The second half is true for every map of class S. (If Q_l → ∞, use e(Q_lβ) → 1. If Q_l is bounded, β has finitely many values.) The first half is false in general: β can have level sets of positive measure, and these belong to E_d, not to E_s.
*Example.* Take the map of Section 6 with p_l = 2^{l+1} instead of p_l = l+2. It is of class S. As Σ1/p_l < ∞, almost every y has only finitely many non-zero increments (Borel–Cantelli). So β has countably many values up to a null set, and E_1 = E_d. The same happens for φ_l = 0.
The text uses the right version later: Lemma 9 assumes (R2).
*Corrected text:* "For such maps no part of positive measure has a Rajchman image. So, if moreover all level sets of β are null sets, they belong to the exceptional case: E_1 = E_s up to null sets."

**F3 (minor; the origin of an input is not stated). L. 302, and through it Corollary 4 and L. 381; also L. 96.** Lemma 9(b) quotes S1, Corollary E.1. That corollary rests on v1, Corollary 1.4, and so on (W1) and (W2) of v1, which are results of Wang's unrefereed preprint 2612.09441. (The audit of S1, F7, says that both can be replaced by results of this collection.) L. 3 says that v1 and S1 are quoted where the results are applied to smooth maps, and L. 96 names (W1). But the text never says that these inputs come from Wang's preprint, and Section 8, which lists what is due to him, does not mention them. The logical position is good and worth stating:

* The negative statements (α_− and Theorem 5: "τ does not have (K)") need only Lemma 1(iii): if τ had (K), then so would 1_{E'}. No result of Wang is used.
* (∗)\_1 and (X) are also proved without Wang.
* The positive statement "α_+ has (K)" for smooth τ and the first sentence of L. 96 need (W1), for the part of τ off E_1. The application in L. 381 needs (W1) for "if" and (W2) for the necessity of (X).

*Suggested text, after the proof of Lemma 9:* "Corollary E.1 of S1 uses (W1) and (W2) of v1, which are taken from Wang's preprint (see the audit of S1, F7, for proofs that do not use it). The implication '(K) for τ ⇒ (K)_{E∩{τ≠0}}', and so the failure of (K) for α_− and in Theorem 5, needs only Lemma 1(iii)." *And in Section 8, in the paragraph on Wang:* "The condition (X) and the facts (W1), (W2) of v1, which are used here through S1, Corollary E.1, are due to him."

### 3.2 Remarks for information (no error)

* **I1. L. 113–117.** κ ↦ N_{B,W}(⌊κ/W⌋;w) is a step function, so it is measurable, and the exchange of ∫dκ and Σ_l is Tonelli's theorem. One could say so.
* **I2. L. 133.** In the display before (3.1), i is an index and the imaginary unit in the same line. Several letters have more than one meaning: κ is a frequency, a mass κ_l(w) and a threshold (Lemma 8); ρ is a bound (Lemma 5(c)), a radius ρ_l (Lemma 9, (6.1)) and a function (Section 6.2).
* **I3. L. 96: "infinitely many scales, each with a contribution tending to 0, add up."** For one test triple of Section 6.2 only the finitely many scales l_1 < l ≤ l_2 matter. Their number tends to ∞, and Σ1/p_l over them is about 1. Suggested: "more and more scales, each with a contribution tending to 0, add up".
* **I4. L. 68, 377: "a criterion in terms of α alone".** (1.7) also contains the numbers p_l, q_l of the representation of β. "In terms of α and the numbers p_l, q_l" is exact.
* **I5. L. 381.** The statement is right. A reader may want two half-sentences. A translation in y and an additive constant in β only translate h and f, so N_l and (K) do not change. The sets P_j need not be disjoint, by Lemma 1(iii), (iv). "(1.6) holds for every P_j" means: for the translate of P_j into [0,1) and the function of class S that belongs to it.
* **I6. L. 70–80.** (P1) and (P2) together force p_l → ∞, so the arcs in (1.7) become short by themselves. (The mean over j mod p_l of the differences in (P1), with j = 0 included, is 0, and the term j = 0 is σ_l(k)². So η_l ≥ σ_l(k)²/(p_l−1).) This could be said.
* **I7. L. 199.** ‖R_j‖\_{L²(ν)} ≤ 2π²j²‖ζ‖²_{L⁴(ν)} is true, since R_j is R_j' minus its mean. The text has 4π², which is fine. Also |Δ| ≤ 3.

## 4. What I checked, by groups of questions

**(a) Lemma 1.** The change of variables z = x+y in (1.1) is right. (1.2) is Cauchy–Schwarz with F against g(z)h(z−y).
(i), first half: the set {ĥ = 0 on (−N,N)} is symmetric, so duality gives ‖T−P_NT‖ ≤ tail_w(N). 1_{[0,1]}P_N is Hilbert–Schmidt. A set that lies in the ε-neighbourhood of a relatively compact set for every ε > 0 is totally bounded.
(i), second half: this is where [0,1] and the whole line are compared. T_w commutes with simultaneous translations, so one compact set 𝒦 serves all blocks [j,j+1). On such a block only the restrictions of f, g to [j−A,j+A+1) enter. Σa_jb_j ≤ 2A+1 by Cauchy–Schwarz. ∫uh = ∫(u−P_Nu)h, and sup_𝒦‖u−P_Nu‖ → 0 by compactness. So (K) on [0,1] is equivalent to the tail condition on ℝ.
(iii): e(ξy) = e(ξz)e(−ξ(z−y)) moves only g and h, and the frequencies of h by |ξ|. Trigonometric sums with arbitrary real frequencies are dense in L² of a finite measure with compact support. w'/w ∈ L²(|w|²dy) with norm ‖w'‖. (iv) is right.

**(b) Theorem 1.** For fixed l, f_a·h (after integration in y) has frequencies in ((a−1)W,(a+2)W). So g enters only through g_a, and each frequency of g lies in at most three windows. This gives √3. The order is: first a, for fixed l, by Cauchy–Schwarz; then l; then Tonelli in κ. The windows depend on l, but κ is one fixed point in the last step. So Σ_lN²(⌊κ/W_l⌋) is bounded by its supremum, and ∫|f̂|² ≤ 1 finishes the proof. The case where the sum in (1.3) is infinite is trivial.

**(c) Class S.** (S1)–(S3) are compatible: choose m_l, n_l, then ω_l and Q_l, in turn. (1.4) follows from the monotonicity of n_l and Q_l, with the factor 4/3 ≤ 2. In the proofs (S2) is used in total variation in exactly four places: (3.3), the h' part of Lemma 5(b), (3.4), and L. 334. It gives bounds that are uniform in k ∈ ℝ, because |e(kv)| = 1. (N) with C_* = p_0^{−1/4} is right. The passage from admissible step functions to general E uses only |N_l(k;w)−N_l(k;w')| ≤ 2‖w−w'‖ and Lemma 1(ii).

**(d) Lemmas 3, 4, 5.** Lemma 3(i): the bound n/A holds for A ≥ n; the true constant is smaller (Section 6). Lemma 3(ii): Poincaré's constant 1/(πm) and Bernstein's 2πA give 2A/m, and |ψ| ≤ 2 gives 4A/m.
Lemma 4, Step 1: ‖f_0(·+s)−f_0‖ ≤ 2πW_l|s| and (3.2). Step 2: F is constant on the mesh 1/n_l, and n_l | m_{l+1}. (3.3) by induction: with D_L = ∫_Jψ_L−|J|∏μ_i one has D_{L+1} = O(2^{−L−1})|J|+μ_{L+1}D_L and |μ_{L+1}| ≤ 1. The bound does not depend on k. A_{l+1}/m_{l+1} ≤ C_02^{−l−1}. Step 3: ĥ = 0 on (−A_l,A_l) and Lemma 3(i). It needs l_0(w) ≤ l−1, which is assumed.
Lemma 5(a) is a direct application. Lemma 5(b): reduction of k mod Q_l keeps k ∈ Q_{l−1}ℤ, since Q_{l−1} | Q_l. The three parts of h are right. In h'' the factor e(aW_lz) goes to g and does not disturb the frequency support of h''.
Lemma 5(c), line by line: k = aW_l depends on l, κ does not. |μ_{>l}(k)|²σ_l(k)² = |μ_{>l}(k)|²−|μ_{>l−1}(k)|² is an identity. Replacing k by κ changes each |μ_{>l}|², |μ_{>l−1}|² by at most 4πW_lΣ_{i≥l}ω_i = O(2^{−l}), and this can be summed. After that all terms belong to the same κ and the sum telescopes. The intermediate products lie in [0,1]. The blocks B_l, l ≥ L, are disjoint and cover {|ξ| ≥ A_L}, because A_l ≥ 2^l → ∞.

**(e) Lemma 6.** The three cases σ ≥ t/2, σ = 0, 0 < σ < t/2 are complete. In the last one σ < 1/4, so μ ≠ 0, n ≥ 2 and 1/n ≤ 2σ/t. ζ is defined on all of Q_l^{−1}ℤ, so |Δ| ≤ 2+2/n everywhere, not only on the support of ν_l. This is needed for (3.4). nk ∈ Q_{l−1}ℤ. (N) is used only for the L⁴ norm of ζ.

**(f) Theorem 2.** Order of choices in (ii): ε, then w', then t = √ε ≤ 1/2, then l large depending on w' and ε. Lemma 6 is applied to w', not to 1_E. (iii): for σ_l(k) = 0 the bound 4·2^{−l/2} gives C' = 4. Two consistency tests: point masses ν_l give β = const and σ_l = 0. For the linear pattern φ_l(y) = ⌊p_l{q_ly}⌋/Q_l with Q_l = r_lp_l, Q_{l−1} | r_l, the norm N_l(k;1_{[0,1)}) with k = r_l stays bounded below, because e(kφ_l) has a large Fourier coefficient at the frequency q_l. So (K) fails by (i). Directly, (∗)_1 fails there with λ = r_l, m = −q_l. The two agree.

**(g) Lemmas 7, 8, Theorem 3.** Lemma 7, Step 1: (3.1) with A = q/2 needs q_l ≥ 2n_{l−1}, which is assumed, and 2√2 ≤ 4. Step 2: both sides of (4.1) converge along the Fejér sums. Step 3: Cauchy–Schwarz in (j,x) leaves R(s) = ∫Γ(u+s)Γ̄(u)du, which is affine between the points j/p. R is complex in general. Its positivity is not used and not needed. Step 4 bounds ∫(∫|𝒜_x|dz)²dx by ‖w‖². Step 5 gives 3κ_l(w); it is also right for p = 1, 2.
Lemma 8: |F_0|, |G|, ‖h‖² are right. The exceptional set X has measure 1/D and does not depend on z. The bound does not depend on l.
Theorem 3: two arcs of the form ≤ 1/p_l cover one of the form ≤ 2/p_l, so (1.7) is equivalent to κ_l(1_E) → 0. "⇒" uses only (P2). The liminf in (P2) is needed, because the indices l come from κ_l. "⇐" uses only (N) and (P1).

**(h) Lemma 2.** The Fourier coefficients of v ↦ e(tv/p) and the bound C log p are right. The Gauss sums have modulus p^{−1/2} for b ≠ b' and the mean is 0 for b = b' ≠ 0. (P2): σ² = 1−1/p ≥ 2/3. (N): the range |t| ≤ 1/2 uses Var(V/p) ≥ c > 0 for all odd p. The range 1/2 ≤ |t| ≤ p/2 uses |ĉ_0| ≤ 2/3 for large p, and continuity without zeros for the finitely many other primes. All odd primes are covered, 3 and 5 included.

**(i) Lemma 9, Corollary 4.** The removed measure is at most 1/2, and E is flat for β as claimed. I read v1, Section 3.1, again: the paragraphs "Extension", "Slopes" and "(1.3) holds" use only that E is compact, that E has no isolated points, and that β is flat on E. (R2) for both maps is right.
α_−: the relations from v1, (3.1) and (3.2), give (S3) with C_0 = 6 and (R1). q_lβ_{l−1} ∈ ℤ, and the supremum in (1.7) is |E'| for every l. (∗)\_1 is proved in v1, Section 3.2.
α_+: (5.1) gives (S1), (S3), (R1), and q_{l+1}β_l ≡ v_l/p_l mod 1. An arc of length < 2/p_l contains at most two of the points v/p_l, each of mass ≤ 2/p_l. (∗)\_1 follows from (K).
The primes and the patterns "squares mod p_l" are the same for both maps. The numbers q_l, r_l differ, and the text says so. The condition p_l ≥ 16^l is used only in v1, (3.3), for (∗)\_1 of α_−.
Remark L. 320: the example of the S1 audit, Section 7, "has had no audit of its own". So I re-derived its Steps 1 and 2. They are right: the square of the form is at most (5/8)^{l−1}+3(5/8)^{l−1}. With the extra condition (S2) the example is of class S with (N); (S3) follows from its condition 1 and m_l = 4^ln_{l−1}. γ_{l,k} = (e(kb_l)−1)r_l/2, so N_l ≤ θ_l and (1.6) holds.

**(j) Theorem 5.** (6.1) can be satisfied step by step and gives (S1), (S3), (R1). (6.2) holds because φ_i, i < l, is constant on full periods of φ_l. (R2) needs Σ1/p_l = ∞.
Section 6.1: σ_l² ≤ 4/p_l. A window [N,Ψ(N)] that starts in B_l ends before 2^{l+2}n_{l+1}, by q_{l+1} ≥ Ψ(2^{l+1}n_l). For (∗)\_1 the δ-windows are right, also for m < 0. The bound is uniform in λ, first for fixed δ, then δ → 0.
Section 6.2: 2Q_l | Q_{l'} for l' > l makes k/Q_l an integer for l ≤ l_1, and gives 1/2+ℤ+[0,4^{−l}] for l_1 < l ≤ l_2. c ∈ (0,e^{−2}], since p_l ≥ 4 there. The representation of z ∈ S is unique, because 2^l/Q_l ≤ min(1/q_l,1/Q_{l−1}). The three losses in (6.4) are β_{l_1}/2 ≤ 1/8, 2^{−l_1} and 4^{−l_2}. (6.5) holds with |q_lz|\_𝕋 ≤ 3·4^{−l}. The main term is ∫\_{E'}(1−cρ)O ≥ (1−e^{−2})(7/8−o(1))|E'|, and (1−e^{−2})·7/8 = 0.756… > 1/2. h has mean 0 over its short period, so it tends weakly to 0, and P_N is compact on L²[−1,2]. The contradiction is complete. It works for every E' ⊂ [0,1) of positive measure.

**(k) Sections 7, 8.** I found no false sentence. The text says clearly that (K)\_{E_s} is open for arbitrary smooth maps, and that Bourgain's question in its literal form is not completely answered. The condition in the "Question" is necessary, since h_{k,N} has norm ≤ |E|^{1/2} and frequencies |ξ| ≥ N. The sentence that such test functions detect all known failures is marked as "not a claim". I checked it for class P and for Section 6.2: 1_Ee(kβ) is 1_E·(constant) plus 1_EΓ(q_l·), respectively 1_E(ρ−c), up to o(1), and the part of the first term with frequencies |ξ| ≥ N tends to 0 as N → ∞. If g is localised to [0,δ) with a small fixed δ, then 1_E(y−z) can be replaced by 1_E(y), and the lower bounds of the text survive with constants that depend on δ and E, but not on the scale.
The description of what is open agrees with Bourgain's remark (2) as it is quoted on the sheet of Problem P063 ("decide when the compactness property … holds").
Section 8 against Wang's version 2: I read the TeX source of Hexagon 2612.09441v2, 30 December 2026, completely. The numbers of the statements (Theorem 1.2, Propositions 7.4 and 7.5), the quoted sentence, the description of the finite moment F_1(n,H_R), the Rajchman images of the slope-one pair, and the bounded overlap of frequency windows are reported correctly. The credit is fair, apart from F3.

## 5. Second derivations

### 5.1 Lemma 5(c) and Theorem 1, on the physical side

Let β be of class S, w an admissible step function, l > l_0(w). For f ∈ L² let 𝓜_i f(z) = ∫f(z+v)dν_i(v). This is the Fourier multiplier μ_i(κ), a contraction. Let 𝓜_{>l} = ∏_{i>l}𝓜_i, with multiplier μ_{>l}; so 𝓜_{>l−1} = 𝓜_l𝓜_{>l}. Put

Δ_l(y,z) = (𝓜_{>l}f)(z+β_l(y)) − (𝓜_{>l−1}f)(z+β_{l−1}(y)).

If the increments were independent random variables, this would be the l-th martingale difference of f(z+β(y)). Let h_l be the part of h with frequencies in B_l. C depends only on C_0.

**Claim A.** |Λ^w(f,g,h_l) − ∬w(y)Δ_l(y,z)g(z)h_l(z−y)dydz| ≤ C2^{−l/2}‖w‖‖f‖‖g‖‖h_l‖.

*Proof.* Let J run through the intervals of the mesh 1/m_{l+1}, and let h̄_J(z) be the mean of h_l(z−·) over J. By Poincaré and Bernstein, as in Lemma 3(ii), replacing h_l(z−y) by h̄_J(z) costs at most C(A_{l+1}/m_{l+1})‖w‖‖f‖‖g‖‖h_l‖ ≤ C2^{−l}‖w‖‖f‖‖g‖‖h_l‖, both for f(z+β(y)) and for (𝓜_{>l}f)(z+β_l(y)). On J the functions w and β_l are constant. Let D_J(z) = ∫_J f(z+β(y))dy − |J|(𝓜_{>l}f)(z+β_l(J)). Its Fourier transform is f̂(κ)e(κβ_l(J))[∫_Je(κβ_{>l}(y))dy − |J|μ_{>l}(κ)]. By (3.3), which holds for all real κ, ‖D_J‖ ≤ 2^{−l}|J|‖f‖. Hence
|Σ_Jw_J∫g h̄_JD_J dz| ≤ 2^{−l}‖f‖Σ_J|w_J||J|‖g h̄_J‖ ≤ 2^{−l}‖f‖(Σ_J|w_J|²|J|)^{1/2}(Σ_J|J|‖g h̄_J‖²)^{1/2} ≤ 2^{−l}‖w‖‖f‖‖g‖‖h_l‖.
So f(z+β(y)) can be replaced by (𝓜_{>l}f)(z+β_l(y)). The term with 𝓜_{>l−1}f is constant in y on the mesh 1/n_{l−1}, and ĥ_l = 0 on (−A_l,A_l). So by Lemma 3(i) it is at most 2^{−l/2}‖w‖‖f‖‖g‖‖h_l‖. ∎

**Claim B.** If N_l(k;w) ≤ ρσ_l(k)+C'2^{−l/2}‖w‖ for all k ∈ Q_{l−1}ℤ, with ρ ≤ ‖w‖, then
|∬wΔ_l g h_l| ≤ √3‖g‖‖h_l‖{ρ(‖𝓜_{>l}f‖²−‖𝓜_{>l−1}f‖²)^{1/2} + C(1+C')2^{−l/2}‖w‖‖f‖}.

*Proof.* Split f = Σf_a into windows [aW_l,(a+1)W_l), k_a = aW_l, f_a = e(k_a·)f_a°. On the window of f_a the multiplier μ_{>l} differs from μ_{>l}(k_a) by at most CW_lΣ_{i>l}ω_i ≤ C2^{−l}. A shift of f_a° by φ_l(y) costs at most CW_lω_l ≤ C2^{−l}. The same holds for μ_{>l−1}. As k_aβ_{l−1}(y) ∈ ℤ, for every y
Δ_l\[f_a\](y,z) = e(k_az)μ_{>l}(k_a)γ_{l,k_a}(y)f_a°(z+β_{l−1}(y)) + (error of L²(dz) norm ≤ C2^{−l}‖f_a‖).
For fixed a only the part g_a of g with frequencies in −((a−1)W_l,(a+2)W_l) enters, and Σ‖g_a‖² ≤ 3‖g‖². So the left side is at most
Σ_a(|μ_{>l}(k_a)|N_l(k_a;w)+C2^{−l}‖w‖)‖f_a‖‖g_a‖‖h_l‖ ≤ √3‖g‖‖h_l‖{ρ(Σ_a|μ_{>l}(k_a)|²σ_l(k_a)²‖f_a‖²)^{1/2}+(C+C')2^{−l/2}‖w‖‖f‖}.
Finally Σ_a|μ_{>l}(k_a)|²σ_l(k_a)²‖f_a‖² = Σ_a(|μ_{>l}(k_a)|²−|μ_{>l−1}(k_a)|²)‖f_a‖² = ‖𝓜_{>l}f‖²−‖𝓜_{>l−1}f‖²+O(2^{−l})‖f‖². ∎

**Claim C (this is Lemma 5(c)).** Let ĥ = 0 on (−A_L,A_L) and let f, g, h be unit vectors. If ρ > ‖w‖, the bound tail_w ≤ ‖w‖ is enough. Otherwise A, B and Cauchy–Schwarz in l give
|Λ^w(f,g,h)| ≤ √3ρ(Σ_l‖h_l‖²)^{1/2}(Σ_{l≥L}(‖𝓜_{>l}f‖²−‖𝓜_{>l−1}f‖²))^{1/2} + C(1+C')2^{−L/2}‖w‖ ≤ √3ρ + C(1+C')2^{−L/2}‖w‖,
because the second sum telescopes and is at most ‖f‖² ≤ 1. ∎

This proof uses the windows of f only for one scale at a time. So the point "k depends on l" does not arise. It confirms Lemma 5(c), and with it Theorem 2(ii), (iii), independently of the supremum over κ in Theorem 1.

### 5.2 Failure of (K) in Section 6.2 without a test function h

Let (K)\_{E'} hold. For n = l_1 → ∞ take the k, ρ, c, S, D of Section 6.2, written k_n, ρ_n, c_n, S_n, D_n, and let T_n = T_{1_{E'}}(e(k_n·)D_n, e(−k_n·)D_n). Then
T_n(x) = ∫_{E'}e(k_nβ(y))D_n(x+y+β(y))D_n(x+y)dy, supported in [−1,2].
By (6.3) we may replace e(k_nβ(y)) by ρ_n(y). By (6.5), used with z = x+y ∈ S_n, we may replace ρ_n(y) by ρ_n(y−z) = ρ_n(−x). Both errors are O(4^{−n}) in L¹(dx). So
T_n(x) = ρ_n(−x)P_n(x)+o(1) in L¹, P_n(x) = ∫_{E'}D_n(x+y+β(y))D_n(x+y)dy ≥ 0, ∫P_n = ∫_{E'}O_n(y)dy ≥ (7/8−o(1))|E'|.
By (K) and translation invariance a subsequence of T_n converges in L²[−1,2], hence in L¹, to some u. As |ρ_n| = 1, P_n → |u| in L¹, and then ρ_n(−x)|u(x)| → u(x) in L¹. But ρ_n(−·) has a period that tends to 0 and mean c_n ∈ (0,e^{−2}]. Along a further subsequence c_n → c_∞ ≤ e^{−2}, and ρ_n(−·)|u| ⇀ c_∞|u| weakly. So u = c_∞|u|, hence |u| = c_∞|u| and u = 0. Then ∫P_n → 0, a contradiction. ∎

This uses the same properties (6.3)–(6.5), but not Lemma 1(i), the function h or the constant 1/2.

### 5.3 Lemma 7 without the projection (4.1)

Let n = n_{l−1}, q = q_l, b = β_{l−1}. With z = x+y and 𝒜_x as in the text, T(x) = ∫𝒜_x(z)Γ(q(z−x))dz and
‖T‖² = ∫dx∬𝒜_x(z)𝒜̄_x(z')Γ(q(z−x))Γ̄(q(z'−x))dzdz'.
Let x run through an interval I of length 1/q. If neither z−I nor z'−I contains a point of (1/n)ℤ, then 𝒜_x(z)𝒜̄_x(z') does not depend on x ∈ I, and the mean of ΓΓ̄ over I is R(q(z−z')). In the other cases y = z−x or y' = z'−x lies in the set 𝒩 of the points at distance ≤ 1/q from (1/n)ℤ. |w|² is constant on the cells, so ‖w1_𝒩‖² ≤ (2n/q)‖w‖². By the Cauchy–Schwarz inequality of Step 4,
|‖T‖² − ∫dx∬𝒜_x(z)𝒜̄_x(z')R(q(z−z'))dzdz'| ≤ 10‖w1_𝒩‖‖w‖ ≤ 10(2n/q)^{1/2}‖w‖².
Steps 3 (properties of R), 4 and 5 of the text bound the main term by η_l‖w‖²+3κ_l(w). So
N_l(k;w)² ≤ η_l‖w‖²+3κ_l(w)+15(n_{l−1}/q_l)^{1/2}‖w‖².
The error is weaker than in Lemma 7, but it tends to 0, and this is all that the proof of Theorem 3 needs. ∎

## 6. Numerical tests

Own scripts, in `checks/exceptional-set-audit`. Double precision, except where "exact" is written. Suprema were computed by alternating maximisation, so they are lower bounds for the true values.

1. *Theorem 1 on ℤ_128* (`thm1_cyclic.py`). Eight pairs (w,β): β = 0, random, slope, steps, combs, squares, rare values; three seeds. The ratio of the left side to the ℓ² sum on the right is at most 1.456 < √3.
2. *Telescoping in Lemma 5(c)* (`lemma5c_telescope.py`, exact phases). Three data sets (types α_+, α_−, rare values with 12 scales), 260 to 400 frequencies κ each, also adversarial ones. Σ_l|μ_{>l}(k_l)|²σ_l(k_l)² ≤ 1.054, and 2^l times the error of block l is at most 2.
3. *Lemmas 7, 8* (`lemma78_primes.py`), primes 3 to 31. If q_lβ_{l−1} ∈ ℤ, then N_l ≥ σ_l up to the accuracy of the search (0.82 to 0.98), and the functions of Lemma 8 give 0.21 to 0.27 for every p. If q_lβ_{l−1} ≡ v/p' mod 1, the largest values found are 0.70, 0.62, 0.52, 0.41, 0.41, 0.33, 0.29, 0.26 for p = 3, 5, 7, 11, 13, 17, 23, 31. All values lie below (η_l+3κ_l)^{1/2}, so also below the bound of Lemma 7.
4. *Lemma 2* (`lemma2_squares.py`), 52 odd primes between 3 and 617. Constant in (N): at most 1.343 (at p = 5). η_l√p/log²p ≤ 0.64 (at p = 3). min σ_l for |t| ≥ 1/2 is 0.4714 (at p = 3). The author's `checks/exceptional-set/check_squares.py` gives the same numbers for the common primes, up to one or two units in the third decimal. I also ran his `checks/exceptional-set/check_lemma7.py`; it agrees with item 3. (Outputs: `author_check_*.out`.)
5. *Section 6.2* (`thm5_exact.py`, `thm5_exact_b.py`; exact integers of up to 146280 bits, Monte Carlo in y, z). E' = [0,1): Λ = 0.866 ± 0.007 (l_1 = 1, l_2 = 8), 0.941 ± 0.010 (l_1 = 2), 0.974 ± 0.057 (l_1 = 3). E' = seven intervals, |E'| = 1/2: 0.433 ± 0.005, 0.469 ± 0.013. The proof needs at least |E'|/2. (6.3) and |q_lz|_𝕋 ≤ 3·4^{−l} hold in all samples, the mean of O(y) is 0.89 to 0.98, and the measure in (6.5) is about 0.05·4^{−l_1} to 0.2·4^{−l_1}. In items 2 and 5 the growth conditions with Ψ and ρ_l^{−l} were left out; they serve only (1.8) and smoothness.
6. *Corollary 4* (`cor4_exact.py`, exact), primes 17, 257, 4099. (S3), (R1) and the residues of q_{l+1}β_l mod 1 are as claimed. For α_+, κ_{l+1} = 2/p_l ≤ 4/p_l. For α_− it is 1.
7. *Lemma 6* (`lemma46_model.py`), random laws. |Δ| ≤ 1.96 and ‖Δ‖_2 ≤ 0.48·4π²(1+n)‖ζ‖_4². *(3.1)* (`small_checks.py`): the exact norm is below n/A for A/n between 1 and 50. `small_checks2.py` is a sanity check of the main term in Section 5.3.

## 7. What I did not check, and sources

* v1, S1 and the audit of S1 were taken as given. I read the places that are quoted.
* I did not check the proofs in Wang's paper. (W1) and (W2) are used through S1, Corollary E.1 (F3).
* I did not read Bourgain's paper (J. Anal. Math. 50 (1988), 169–181, doi 10.1007/BF02796120). OpenAlex lists the journal version as closed access. The sheet of Problem P063 gives the address of the preprint IHES/M/87/03 in the archive of the IHES. My one request on 30 December 2026 was answered with an access check (error 403), as in the audit of S1, and I did not try to get around it. So I judge the relation to his remark (2) only by the quotation on the sheet of Problem P063 and by Wang's text.
* The novelty claims of Section 8 were compared only with v1, S1, the audit of S1 and Wang's version 2.

## 8. The verdict for a corrected text

I wrote Sections 1 to 7 first, with all verdicts and the findings F1, F2, F3. (After that I added I6 and the checks of the S1 example and of the sentence on known failures in Section 4, went through the whole text once more, and corrected references and wording, among them the wording of F3. No verdict changed.) At 21:25 UTC on 30 December 2026, I looked for a list of corrections by the author. There was none then, and there was none when I finished (time below). The author's working notes and his later text `NOTE-SLOPE-1-CRITERION.md` mention no error of the object. That text quotes from it only Lemma 1(i), (iii), (iv) and the "Question"; Lemma 1 is VALID. I did not audit `NOTE-SLOPE-1-CRITERION.md`. According to the author it contains an exact criterion for all smooth maps. If it is correct, then the paragraph "Not settled" (L. 383) describes an older state and needs an update.

**With the corrections F1, F2 and F3 of Section 3.1 the text would be VALID.**

*Time of the last check: 21:40 UTC, 30 December 2026.*
