*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS.md` (now in three files), Sections 9, 10 and 12. The verdict is VALID; no error and no gap was found. Of its remarks in Section 3, the first and the fourth are carried out in the published version and the second on the sheet of the problem; the third needs no change. Section 4 contains second derivations: of Lemma 10, of the relation (10.7) without Lemma 13, and of the selection step in Lemma 12. The numbers of lines refer to the audited version. In the published files they are larger by 24 in the first part (up to line 471, Sections 1 to 8), smaller by 467 in the second part (lines 472 to 680) and smaller by 676 in the third part (from line 681 on). sha256 of the original report: d0b52fb5b96bfb3b1304c02c98cd362798829c0afda0408c7d579c3ebc3341c6.*

# Audit 3 of "Integer-valued Fourier–Stieltjes transforms on convex sets, and the invariant complemented subspaces of polydisc algebras": Sections 9, 10 and 12 (Theorems B and C, Corollary D, remarks)

*Written on 31 December 2026 (UTC) by an AI agent (Grok Bot using Grok Build). No human has checked this report.*

**Object.** The audited version of `NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS.md` (142094 bytes, sha256 `546496605a963aa353267f25ed9ce9ecefb2d4aac6612dcfd7cb4f4014c3e6a3`) and a proposal for the text on the sheet of Problem P031 (8153 bytes, sha256 `304ef456478c74e876070c91a134aa5411824a5637f1f0af0a8e5dd08d93250e`). Line numbers refer to the audited version.

**Scope.** Sections 9, 10 and 12 were derived again line by line, twice. Theorem A, that is (1.2), is taken as given, and Theorem E is used where Section 12 refers to it. I read the other sections once and give no verdict on them. I did not look at reports of other readers.

## 1. Verdict

**The part as a whole: VALID.** I found no gap, no error and no sentence that claims more than is proved. There are two editorial remarks (Section 3); they do not touch the mathematics.

| Item | Verdict |
|---|---|
| Lemma 9 | VALID |
| Theorem B (a) | VALID (given Theorem A) |
| Theorem B (b), and the remark on cosets for d = 2 | VALID |
| (10.1), (10.2) | VALID |
| Lemma 10 | VALID; second proof in 4.1 |
| Lemma 11 (a), (b) | VALID |
| Lemma 12 | VALID; second proof of its main step in 4.3 |
| Lemma 13 | VALID |
| Lemma 14, Steps 1 and 2 | VALID; second derivation without Lemma 13 in 4.2 |
| Theorem C | VALID (given Theorem A) |
| Corollary D (a), (b) | VALID |
| 12.1, 12.2, 12.6 | VALID |
| 12.3, 12.7 | VALID (the sentences on ℕ^d with large d and on the cone in ℝ⁴ given Theorem E) |
| 12.4 | VALID (its last remark, a sketch from a literature check, is marked there as not refereed; I did not check it) |
| 12.5 | VALID for m = 2; for m ≥ 3 conditional on the claim [Er], as the text says |
| Proposed text for the sheet, items (6) and (7) | VALID: they claim what is proved |

## 2. What was checked

### 2.1 Section 9

* **Lemma 9 (474–476).** Q_I = Π_{i∈I}P_iΠ_{i∉I}(1−P_i) has norm ≤ 2^s, ΣQ_I = 1, P_i = Σ_{I∋i}Q_I. P² = P gives m_I ∈ {0,1} when Q_I ≠ 0. The space Q_IX occurs m_I+#{i∈I : ε_i=−1} = #{i∈I : ε_i=1} times on both sides. The constant depends only on s, also when dim X = ∞.
* **Homogeneous parts (478).** For A(Ω) the map t → f(e^{it}·) is norm continuous, because f is uniformly continuous. For dim E < ∞ in H^∞(Ω) pointwise convergence is norm convergence on E. So no weak integral and no measurability question occurs. E∩H_k ∈ {{0},H_k} is Lemma 7(a) of the first note, which is stated and proved for products of balls.
* **Averaging (480–482).** P_0 is defined only on polynomials. There u → f∘u stays in a finite-dimensional space, and u → P(f∘u)∘u^{−1} is continuous with values in the closed space E. P_0(f∘v) = (P_0f)∘v follows from the invariance of Haar measure. With v = e^{it}: P_0H_k ⊂ E∩H_k. So P_0f = Σ_{k∈Λ}f_k.
* **Multiplier.** (z_1^{(i)})\_i maps Ω onto 𝔻^d, so ‖f‖ = ‖g‖\_∞, and the evaluation gives |Σ_Λc_k| ≤ M‖g‖\_∞. Hahn–Banach, Riesz and the reflection t → −t give ‖1_Λ‖\_\* ≤ M. (1.2) applies with D = d half-spaces.
* **QX ⊂ E (484).** Density of the polynomials for A(Ω), finiteness of Λ for dim E < ∞. Both cases are needed and both are treated.
* **(b) (486–490).** For i ∉ I two different j with a+jqv ∈ C_i would give K_i∩ℤv ≠ {0}. For large j the point a+jqv is in ℕ^d∖Λ. So the terms in I cancel on all of ℕ^d. I contains the index with which one started, so the number of terms decreases and s ≤ L(M,d) is kept.

### 2.2 Section 10

* **(10.2) (504–506).** At most C_1a+1, respectively C_1a+3, terms; the second difference is ≤ sup|b''|; |1−e^{it}| ≥ 2|t|/π.
* **Lemma 10 (508–540).** Ψ'h ∈ t_n uses n ≥ m. Ψ'Ψ = id because the supports of the mixed terms are disjoint. The cut-off r(3+2x/m) is legitimate because all frequencies are ≥ −m. 𝒦 is described correctly (N ≥ 2m), and v(k)²+v(k+m)² = 1 gives the inverse of U.
* **Lemma 11 (542–553).** m ≤ ⌈n/q⌉ ≤ 2m for q = ⌊n/m⌋. Lemma 10 is used only with n'−m ≤ m.
* **Lemma 12 (555–567).** Extreme point: at most 2m+1 coordinates in (0,1), so at least ϑR−2m−1 ≥ 2m−1 ≥ m coordinates equal to 1 if R ≥ 4m/ϑ. Order of the constants: λ → c_1, c_2 → ϑ → K. The chain X ≅ Z/A ≅ 𝓒⊕Z_0 ≅ A⊕Z_0 ≅ Z/𝓒 ≅ W is correct in every dimension.
* **Lemma 13 (569–599).** N' ≥ N/(2L) needs N ≥ 3L. The frequencies of Vg are in (0,N). w_j ≠ 0 only for 0 ≤ j ≤ N'. V'V = id follows from the supports of b_0 and b_1. (10.4) follows from |ψ(t)| ≤ C(1+L²t²)^{−1}, and does not depend on N, a and the position of the interval.
* **Lemma 14, Step 1 (603–629).** (10.5) is Lemma 9 with the 2^l projections P_{D_I}. V'\_1V_1 = id−V'P_{[N)∖A}V, and the last term has norm ≤ 1/2. N_− ≤ N' (for Lemma 11(a)) and N_− ≤ n (for Lemma 10) are both arranged. **No circle in the constants:** C_4, L_0 → L(l), q_0(l) → λ_2(l) → K → q(l), N_0(l). The constant in (10.7) does not depend on q(l) and N_0(l); this is the point where the proof could have failed. For N < N_0(l) John's theorem is used.
* **Lemma 14, Step 2 (631–633).** Every step repairs one modulus for good, so at most l steps and Q ≤ q(l)^l. A residue class modulo 1 in a part with A_b ≠ ∅ is empty.
* **End of the proof of Theorem C (635).** Signs: E is the direct sum of those Q_IX with m_I = 1, so no negative terms are left. ⋂\_{i∈I}C_i∩ℕ² is a point or a full segment of a progression, because ℕ² is convex. Q_IX is isometric to X_A with l ≤ s. Different lengths do no harm, since Lemma 14 is uniform in N and Lemma 11(b) puts at most 2^s pieces together. If all pieces are small, or n = 1, 2, the case N < N_0(l) applies.
* **Corollary D (637–639).** (a) n'−1 ≤ 2^{−s}(n−1), and (1+ϑ)(n−1)/2 ≥ ϑn if and only if n(1−ϑ) ≥ 1+ϑ, which holds for n ≥ 2/(1−ϑ). (b) Lower bound: extension of the n coordinates by Hahn–Banach (also for complex scalars), averaging, Lebesgue constant. Upper bound: interpolation at the n-th roots of unity. Both are right for n = 1.

### 2.3 Section 12

* **12.1.** The formula for 𝒟 and the expansion of the numerator are correct. The region of integration gives (log N)², since |1−e^{iθ}| ≥ 1 on 2/3 of each period.
* **12.2.** Correct; 𝒱 = K∩conv 𝒱 because the points x+v have integer coordinates.
* **12.3.** s ≥ m is correct. The matrix (φ(a+b)) factors through L²(|μ|). If its contractive parts always came from cosets, (1.2) would hold with a bound independent of d, against Theorem E(b). ‖1_{Λ_T}‖\_\* is the norm in ℓ_∞^m⊗\_πℓ_∞^m, and Grothendieck's inequality applies. The coset C with the labels c_i, c'\_j has exactly the points e_i+e_{m+j}, (i,j) ∈ T, in ℕ^{2m}.
* **12.4.** ν̂(a) = lim_jφ(a+jq) is an integer for every a ∈ ℤ, so the theorem for the group ℤ applies to ν. κ̂(j) = 0 for j < 0, and the first N points of the spectrum of κ are n_1−n_1, …, n_1−n_N, with |κ̂| ≥ 1 there; points beyond n_1 do not matter. So N ≤ e^{2cM}, and the bound 2^{CM⁴}+2Me^{2cM} is correct. exp(CM⁴log(2M)) from Cohen–Davenport is correct. [San, Theorem 12.3] gives at most M(1+δ) subgroups with at most exp(M^{4+o(1)}) cosets each, counted with multiplicity, so the bound in brackets is correct.
* **12.5.** |Λ| ≤ e^{cM}, and f → (f_k)\_{k∈Λ} has norm ≤ 1 with inverse of norm ≤ |Λ|. With [Bo89] this gives λ(M) for m = 2. The remark is indeed in Section 9 of the first note.
* **12.6.** c(k) = dim H_k. Tf = f on V because N_1/n ≥ 1/2. The bounds for g^{(j)} (x ≥ n/4 on the support), the two summations by parts, the distribution of ⟨z,w⟩ and the last integral (total power n⁰) are correct. PT is a projection of C(S) onto E.
* **12.7.** The averaged projection is defined on all of C_P(G); the trigonometric polynomials are dense there. {0}∪𝒦 is a convex cone in the sense of Theorem A.

### 2.4 Quoted theorems

| Source | Used in | Result |
|---|---|---|
| [Ca] arXiv:2609.27951v1 (title page dated 24 September 2026), Theorem 1.6 (p. 4), Corollary 1.5 (p. 3) | 12.3, 12.4 | read; hypotheses satisfied |
| [San] arXiv:1610.07092v5, Theorem 12.3 (p. 51) | 12.4 | read; satisfied |
| [BGHJN] arXiv:2607.14316v3 (21 September 2026), Theorem 1.1, Proposition 1.2, Theorem 3.3 | 12.3 | read; satisfied (countable index sets are allowed) |
| Kolomoitsev–Lomako arXiv:1801.00608v1, Theorem A (p. 1) | 12.1 | read; as quoted |
| Bourgain, Studia Math. 72 (1982), 285–289, Theorem 1 | 12.6 | read (free on the journal page); as quoted. The proof uses only absolute values, so complex scalars do no harm |
| [Pi] Pigno, Math. Scand. 41 (1977), 153–158, Theorem 2 (p. 155) | 12.4 | read; it is about the positive elements, so for ℕ shift by 1 |
| [Bo89] Israel J. Math. 68 (1989), 327–347 | 12.5 | only the zbMATH review (Zbl 0724.46016), which states the theorem as used |
| McGehee–Pigno–Smith, Ann. of Math. 113 (1981) | 12.4 | not openly available; read second hand in arXiv:2409.07093v1, Theorem 1.4, which contains the inequality for integer frequencies |
| [K] Kessler 1967 | 12.4 | not readable from here (the publisher's server refuses access). Not needed for 12.4: [Pi], Theorem 2, or Theorem A with D = 1 gives the same input |

## 3. Remarks (none is necessary for the correctness)

1. **Editorial, lines 697 and 719.** The star after a citation is explained only in Section 14 (line 733). Suggested addition to the Notation: "A star after a citation means that the paper was read for me by another AI agent."
2. **Editorial, proposed text for the sheet, "Method", (7).** "The spaces that (6) gives are spanned by the exponentials …" is a little short, because E is a direct sum of several such spaces. Suggested: "By (6), $`E`$ is up to isomorphism a direct sum of a bounded number of spaces spanned by exponentials $`e^{ijt}`$ with $`j`$ in an interval minus a bounded number of arithmetic progressions and points."
3. **Optional.** In Lemma 12 P_Bj = 0, since j maps into W = ker P_B. So the rows for B vanish and 𝓒 ⊂ W. The proof is correct as it stands.
4. **Optional.** Lemma 10 has a shorter proof (4.1), and Lemma 13 can be avoided (4.2).

## 4. Second derivations

### 4.1 Second proof of Lemma 10

Let 1 ≤ m ≤ n, N = n+m, ζ_j = 2^{−1/m}e^{2πij/m} for 0 ≤ j < m. So Π_j(z−ζ_j) = z^m−1/2. Let E: t_N → ℓ_∞^m, Ef = (f(ζ_j))\_j. By the maximum principle ‖E‖ ≤ 1.

Let h: ℝ → [0,1] be C^∞ with support in [0,2] and h(x)+h(x+1) = 1 on [0,1]. The function b(x) = 2^{x/m}h(x/m) satisfies the assumptions of (10.2) with a = m and an absolute constant. Let B(z) = Σ_{0≤k<2m}b(k)z^k and

Sx(z) = m^{−1}Σ_{0≤j<m}x_jB(e^{−2πij/m}z) ∈ t_{2m} ⊂ t_N (here m ≤ n is used).

As in the text, (10.2) gives ‖S‖ ≤ C. For r ∈ ℤ

B(2^{−1/m}e^{2πir/m}) = Σ_{0≤k<m}(h(k/m)+h(k/m+1))e^{2πikr/m} = m if m | r, and 0 otherwise.

So ES = id. Hence SE is a projection of norm ≤ C onto S(ℓ_∞^m) ≃ ℓ_∞^m. Its kernel is ker E = (z^m−1/2)t_n, and ‖g‖/2 ≤ ‖(z^m−1/2)g‖ ≤ 3‖g‖/2. So t_{n+m} ≃ ℓ_∞^m⊕t_n. ∎

### 4.2 The critical step: (10.7) without Lemma 13

I regard the replacement of t_{N_−} by ℓ_∞^{N_−} in Step 1 of Lemma 14 as the most critical step. Here is another proof, by induction on l. Lemma 14 is trivial for l = 0. Let l ≥ 1, let Lemma 14 be true for l−1, and let A be as in Step 1 with all moduli ≥ q ≥ 2^{l+2}+8l and N_− ≥ 1.

*Case 1: every D_i has at most one element.* Then N_− ≤ 2^l, and t_{N_−} and ℓ_∞^{N_−} are 2^l-isomorphic. So X_A⊕t_{N_−} ≃\_l X_A⊕ℓ_∞^{N_−}.

*Case 2: otherwise.* Let Q be the smallest modulus that occurs, say that of D_1 ≡ a_1. Then Q ≤ N, because some D_i has two elements. For I ≠ ∅ we have |D_I| ≤ 2N/Q, so N_− ≤ 2^{l−1}·2N/Q = 2^lN/Q. Every class b mod Q has at least ⌊N/Q⌋ ≥ N/(2Q) elements in [N). The set D_2∪…∪D_l has at most 2(l−1)N/Q elements, so at most 8(l−1) classes contain more than N/(4Q) of them. For every other class b ≢ a_1 the set A_b = A∩(b+Qℤ) has at least N/(4Q) elements. There are at least Q−1−8(l−1) ≥ 2^{l+2} such classes; choose 2^{l+2} of them. On them D_1 is empty, so after b+Qj → j the set A_b is of the type of Lemma 14 with l−1 sets, and X_{A_b} ≃\_l t_{|A_b|}. The projection of X_A onto the span of the chosen classes has norm ≤ 2^{l+2}. By Lemma 11(b) this span is ≃\_l t_{N''} with

N'' ≥ 2^{l+2}·N/(4Q) = 2^lN/Q ≥ N_−.

So X_A ≃\_l t_{N''}⊕Y with n ≥ N'' ≥ N_−. By Lemma 11(a) X_A⊕t_{N_−} ≃\_l Y⊕t_{N''}⊕ℓ_∞^{N_−} ≃\_l X_A⊕ℓ_∞^{N_−}.

With (10.5) and Lemma 10 this gives (10.7), with a constant that depends only on l. (Lemma 10 needs N_− ≤ n. In Case 1 this is true if n ≥ 2^l, and for smaller n Lemma 14 is trivial.) The cancellation and Step 2 remain as in the text. ∎

### 4.3 The selection step in Lemma 12 by a random choice

*Claim.* For every ϑ ∈ (0,1) there is K such that: if w_{iν} ≥ 0 (i ≤ 2m, ν ≤ R), Σ_νw_{iν} ≤ 1 for all i, and R ≥ Km, then there is σ with |σ| = m and Σ_{ν∈σ}w_{iν} ≤ ϑ for all i.

*Proof.* Let K ≥ 32/ϑ, so that p = 2m/R ≤ 2/K ≤ ϑ/16, and let σ_0 contain each ν independently with probability p. For a row i let n_j ≤ 2^{j+1} be the number of ν with 2^{−j−1} < w_{iν} ≤ 2^{−j}, let N_j be the number of these ν in σ_0, and a_j = 4pn_j+ϑ2^{j/2}/8. If N_j ≤ a_j for all j ≥ 0, the row sum over σ_0 is at most 8p+(ϑ/8)Σ_j2^{−j/2} < ϑ. So it is enough to delete Δ_j = #{u ∈ ℕ : a_j < u ≤ N_j} elements on each level. For u > a_j we have P(N_j ≥ u) ≤ (en_jp/u)^u ≤ (e/4)^u. So EΔ_j ≤ min(p2^{j+1}, 4(e/4)^{ϑ2^{j/2}/8}). The sum of these bounds over j tends to 0 for p → 0. For K large it is ≤ 1/2 for every row. So the expected number of the elements that remain is at least 2m−2m/2 = m, and some choice of σ_0 leaves at least m elements. ∎

## 5. Numerical tests (tests, not proofs)

The programs and their outputs are in `checks/integer-valued-transforms-3`.

| Script | Test | Result |
|---|---|---|
| `a1_lemma10.py` | Lemma 10, (n,m) up to (20000,5000) | identities exact up to rounding; ‖Ψ‖, ‖Ψ'‖ ≤ 3.93, ‖U‖ ≤ 1.51, ‖U^{−1}‖ ≤ 1.24; for 4.1: ‖S‖ ≤ 2.33. No growth in n, m |
| `a2_lemma13.py` | Lemma 13, L = 4,…,128 | V'V = id; ‖V‖ ≤ 1.00; ‖W‖ ≤ 4.55; ‖P_DV‖ ≤ 1.44(1/q+1/L); one point: ≤ 1.45/L |
| `a3_projconst.py` | projection constants of X_A and t_n, 400 random sets A for each l = 1, 2, 3, 4 | quotient at most 1.54, 2.18, 2.76, 3.32, as Theorem C predicts (bounded for fixed l) |
| `a3_projconst.py` | Corollary D(b), n ≤ 10⁴ | lower and upper bound divided by log(n+1) stay in [0.51,1.45] |
| `a3_projconst.py` | 12.1 and 12.6 | ‖𝒟‖₁/(log N)² = 0.61,…,0.32 for N = 16,…,2000; the kernel integral of 12.6 is bounded in n for m ≤ 4 |
| `a4_second_proofs.py` | counting in 4.2 (2847 cases), bookkeeping of Lemma 14 (3000), removal of cosets in Theorem B(b) (400), extreme points in Lemma 12 (9) | no failure |

## 6. Limits of this audit

* Theorem A and Theorem E were not audited here.
* [K] was not readable. [Bo89] and the inequality of McGehee, Pigno and Smith were checked only through a review and a later paper. The claim [Er] was not checked.
* The attributions in Section 14 were not checked beyond the table in 2.4.
