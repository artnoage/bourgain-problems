# Referee report: "Rademacher averages cannot be uniformly dominated by bounded subgaussian orthonormal averages" (P369)

Audited file: `p369-reverse-rademacher-averages.tex` (590 lines, dated "6 December 2026; revised 29 December 2026"; PDF of
14 pages, identical in text to a fresh build). Date of this report: 29 December 2026. The paper and the repository were not
edited. I read the paper and checked every proof first, and only then the gate records of 5 December.

## 0. Verdict

**VALID WITH MINOR FIXES.** The negative answer to Problem 10.3 is correct and complete. All theorems, corollaries, lemmas
and propositions are correct with the stated constants. Every error I found is in a remark or in the surrounding text, and
none of them is used in a proof.

The three most serious issues:

1. **F13 (Remark 7.3(2)), false statement.** The class of systems biorthogonal to Gaussian-dominated systems does *not*
   contain RS(M, γ₀), so V2 for this class would not "contain both statements of Proposition 7.2(b)".
2. **F10 (Remark 6.2), false claim of openness.** For the Schatten classes S_q, 1 ≤ q < ∞, the reverse inequality does hold
   uniformly (Section 9, Option B: my argument, together with Theorem 1.1 of Pisier's arXiv:0810.5705 for q = 1).
3. **F1 (text after Theorem 1), wrong number of blocks.** The system has about 2n/log₂n blocks, not about √n.

Beyond corrections: two of the questions that the paper leaves open have short answers, as far as I can see. V1 holds for
C(M,C), and V2 fails for RS^{⊗2}(M,γ₀) (Section 9, Option A). These are my own arguments and nobody else has checked them.

| Fix | Place | Kind |
|---|---|---|
| F1 | text after Theorem 1 | must (wrong) |
| F2 | Discussion, on Lewko | must (imprecise) |
| F3 | Discussion, O(√n) | optional |
| F4 | Discussion, sources of the tensor results | recommended (provenance) |
| F5 | Discussion, "one of them" | optional |
| F6 | Remark 2.2 | must (claim true, proof incomplete) |
| F7 | Lemma 2.3(b), proof | optional |
| F8 | Lemma 2.5(c), proof | optional |
| F9 | Remark 4.3 | must (143 should be 142) |
| F10 | Remark 6.2, last sentence | must (false) |
| F11 | sentence after Proposition 6.3 | must (overstated) |
| F12 | Remark 7.3(1), last clause | must (answered in Option A) |
| F13 | Remark 7.3(2), last sentence | must (false) |
| F14 | Remark 7.5 | optional |
| F15 | "How this paper was made" | must (record) |
| F16 | bibliography, [Er] | must (title missing) |
| F17 | Remark 7.3(3), quotation from [P1, Remark 2.8] | optional (preprint version only) |
| S1-S4 | sheet | S1, S2 must; S3, S4 recommended |

The exact strings are in Section 6. I checked by script that every old string (also those of Section 9) occurs exactly once in
the source, and that the corrected files compile without errors or undefined references: 14 pages with F1-F17, 15 pages if
Option A is used as well.

## 1. Claim as stated

Theorem 1. For every n ≥ 2 there is a real orthonormal system φ_1,…,φ_n on {−1,1}^n such that (i) ‖φ_j‖\_∞ ≤ √2;
(ii) ‖Σa_jφ_j‖\_{ψ2} ≤ (4/√3)|a| for all a ∈ C^n; (iii) for some m ≤ n there are x_1,…,x_n in the unit ball of real ℓ_∞^m
with E‖Σr_jx_j‖ ≥ max{1, 0.08385 √(log₂n)} ∫‖Σφ_jx_j‖dμ. In particular K_n(4/√3, √2) ≥ 0.1007 √(ln n).

Further claims: Corollary 1 (a)-(d) (no uniform constant for C ≥ 4/√3, M ≥ √2; a second proof from the non-Sidon systems of
Bourgain and Lewko; failure among Sidon systems; one infinite system), Theorem 2 (upper bounds √2C², 2C²√(ln 2m),
√n·min{M, √2C²}) and Theorem 3 (order √(log n) for these systems).

## 2. Does it answer the question? Yes, in full

**The printed question** (J. Bourgain, M. Lewko, Ann. Inst. Fourier 67 (2017), no. 3, 1321-1352, read in the journal
version):

- Theorem 1.9, p. 1326: "Let φ_1, φ_2, …, φ_n be a ψ_2(C) system, uniformly bounded by M and let x_1, x_2, …, x_n be vectors in
  a normed space X. Then (1.5) ∫‖Σ_{j=1}^n φ_j(ω)x_j‖dω ≲ CM ∫‖Σ_{j=1}^n r_j(ω)x_j‖dω."
- Problem 10.3, p. 1348: "Are all orthonormal ψ_2(C) averages equivalent? In other words, if φ_1, φ_2, …, φ_n are uniformly
  bounded, orthonormal and ψ_2(C) can the inequality (1.5) be reversed?"
- Norm, p. 1323: "‖·‖_{ψ2} is the Orlicz norm associated to the function ψ_2(x) := e^{|x|²} − 1".

**Comparison, item by item.**

| Printed hypothesis or quantifier | Theorem 1 and Corollary 1 |
|---|---|
| "uniformly bounded" | one bound √2 for all n and j |
| "orthonormal" | exactly orthonormal (Lemma 3.2), real valued |
| "ψ_2(C)" | one constant 4/√3 for all n, for complex coefficients; at most twice this in the other common normalization of the Orlicz norm (Remark 2.2) |
| "vectors in a normed space X" | X = real ℓ_∞^m, m ≤ n. The question allows every normed space, so one family of spaces suffices for a counterexample |
| "reversed" | with any constant K(C,M): impossible, because the ratio is ≥ 0.1007√(ln n) |

- *Reading with one infinite system* ("a constant that may depend on the system"): refuted by Corollary 1(d).
- *Reading "all orthonormal ψ_2(C) averages are equivalent"*: refuted too, since the Rademacher functions are themselves an
  orthonormal ψ_2 system bounded by 1.
- *Constant depending on n*: this is trivially possible (K ≤ M√n, Lemma 2.3(c)), so uniformity in n is the only
  meaningful reading, as the paper says on p. 2.
- *Range of the constants.* Theorem 1 covers C ≥ 4/√3, M ≥ √2. Remark 5.4 covers every M > 1 and every C > √(8/3): choose ε with
  1+ε ≤ M and √(8/3)(1+ε) ≤ C. The remaining value M = 1 is also negative: Lewko's Theorem 4 (complex, C = 4), and, with values
  ±1 and C = 4/√3, Pisier's [P2, Corollary 5] combined with Proposition 5.1 (Section 9, Option C; this was noted in KILLER.md
  on 5 December but is not in the paper). For real systems with C < √(8/3) there is nothing left to ask: averaging
  ∫exp(|Σa_jφ_j|²/C²)dμ ≤ 2 over a in the real unit sphere and using Jensen's inequality for Σφ_j² (whose mean is n) gives
  C² ≥ 8/3 − o(1) as n → ∞, so only finitely many lengths n occur. For complex systems the same argument gives C² ≥ 2 − o(1).
  The paper does not treat complex systems with √2 ≤ C ≤ √(8/3). This does not matter for the question, because ≲ in (1.5)
  hides absolute constants.
- *Need for general X.* The reverse inequality holds for scalars, Hilbert spaces and L^p, p ≤ 2 (Theorem 2(a)), and fails in
  every X without finite cotype (Remark 6.2). So the vector-valued test is necessary, and it is what the problem allows.

A complete negative answer is justified.

## 3. Step-by-step check

"OK" means that I verified the statement and its proof by hand, and the numbers by the scripts of Section 7. "FIX" means FIX NEEDED
and "ERROR" means a false statement; the exact replacement text is in Section 6 under the number given. An F-number after "OK" is an
optional or recommended change. There is no GAP in any proof of a numbered result.

| No. | Statement | Status | What was checked |
|---|---|---|---|
| 1 | Introduction 1.1, quotes and (1.1), (∗), (1.2) | OK | Compared with [BL] pp. 1321-1326, 1348-1349 and [P1], [P2]; theorem numbers right; "[11]" of [BL] is [P1] |
| 2 | Theorem 1 | OK | See 17 |
| 3 | Text after Theorem 1 | **ERROR, F1** | m = ⌊n/L⌋ ≈ 2n/log₂n. For n = 2^20 there are 104857 blocks, while √n = 1024 |
| 4 | Corollary 1 (a)-(d) | OK | See 20, 22, 23 |
| 5 | Theorem 2 and the text after it | OK | See 26. Inverting (b) gives m ≥ ½exp(K²/(4C⁴)); Remark 6.1(ii) gives dimension ≥ (K²/(16C⁴) − ln 2)/ln 5 |
| 6 | Theorem 3 | OK | See 29 |
| 7 | Discussion | **F2**; F3, F4, F5 | Mechanism described correctly; new sentences in Section 4 |
| 8 | Definition 2.1 | OK | κ_R ≤ κ ≤ 2κ_R is right |
| 9 | Remark 2.2 | **FIX, F6** | ‖f‖\_{ψ2} ≤ ‖f‖\_O ≤ 2‖f‖\_{ψ2} is true, but the proof of the left inequality is incomplete: it needs k‖f‖\_O < 1+s, and "s/k ≈ ‖f‖\_{ψ2}" would need k‖f‖\_O ≈ 1. For \|f\| = 1 the optimal k has k‖f‖_O = e^{1/2}. Bounds C ≥ 1.2011 and M ≥ 1: OK |
| 10 | Lemma 2.3 (a)-(c) | OK (F7) | (b) with a complex kernel and real X needs Re k; trivial |
| 11 | Remark 2.4 (Lévy) | OK | It is [P1, Proposition 1.5] with p = 1 and [P2, (10)-(11)]. The place in [Ta] could not be read (Section 8) |
| 12 | Lemma 2.5 (a)-(e) | OK (F8) | (a) exponent −2t²/Σℓ_k². (b) (1−2sσ²)^{−1/2} = 2 at s = 3/(8σ²); Hölder step right. (c) needs k ≥ 1. (d) e^u−1 ≥ u²/2 and ∫\|f\|² ≤ (∫\|f\|)^{2/3}(∫\|f\|⁴)^{1/3} give \|a\|/(√2C²). (e) convexity: OK |
| 13 | Lemma 3.1 | OK | (b) 2exp(−T²/(2(k−1))) < 2e^{−2ln 2} = ½, strict because k−1 < L. (c) integer steps. Exact enumeration for L ≤ 10 |
| 14 | Lemma 3.2 | OK | v_k is F_{k−1}-measurable; Gram matrix confirmed exactly for L ≤ 10 |
| 15 | Lemma 3.3 | OK | cosh x ≤ e^{x²/2}, p_k² > ½; √(8/3)·√2 = 4/√3, for complex coefficients |
| 16 | Lemma 4.1, Proposition 4.2 | OK | (1−2^{−L})^m ≤ e^{−1}; ⌊θ√L⌋+1 ≤ (θ+1)√L; c_A = 0.1677142… |
| 17 | Proof of Theorem 1 | OK | y(2^y+1) ≤ 4^y for y ≥ 2, so m ≥ √n ≥ 2^L; padding by n−mL < L signs keeps (i), (ii) and gives exactly {−1,1}^n; L ≥ ¼log₂n; if 0.08385√(log₂n) < 1 use the vector of Lemma 2.3(a). Verified by machine for all 16 ≤ n ≤ 2^20 |
| 18 | Remark 4.3 | **FIX, F9** | (1/0.08385)² = 142.2308…, so the bound exceeds 1 exactly for log₂n > 142.23…; "only for log₂n ≥ 143" is false for n between 2^142.24 and 2^143. The other numbers are right (Section 7) |
| 19 | Proposition 5.1 | OK | (a) block signs give orthogonality; (b) Lemma 2.5(c), then (b); (c) all-patterns event |
| 20 | Proof of Corollary 1(a), (b) | OK | √(8/3)·√(3/8) = 1; m → ∞; [BL, Theorem 1.2] has a real system of n+1 functions with bound 7 and universal C |
| 21 | Proposition 5.2 | OK | δ = B/A_*; 0.08385√142 = 0.99919 < 1; A_*−θ√L−1 increases for L ≥ 3.47; 8.4926 > 8.2580 at L = 19; the ratio is ≥ A_*/(2B) |
| 22 | Corollary 1(c) | OK | Sidon constant 1 (real), 2/π (complex) |
| 23 | Corollary 1(d) | OK | Independent union over L |
| 24 | Proposition 5.3 and the text after it | OK | {τ=t} ∈ F_t and contraction give the factor 1−p_L², and 1−p_L^{2m} for m copies; 1/(√2(1+θ)) = 0.26532; Maurey's walk has P(T_n ≥ n) ≥ (1+ε)^{−2} in [P2, Remark 2] |
| 25 | Remark 5.4 | OK | [P2, Theorem 1] says exactly this; √(8/3) = 1.63299 ≤ 1.64. Can be extended to M = 1 (Option C) |
| 26 | Proof of Theorem 2 | OK | (a) Minkowski in L²(μ), Hölder; L^q by Minkowski and Khintchine. (b) √(2 ln 2m)·√2C². Sharpness: c_A/√(ln 2) = 0.201445. (c) OK |
| 27 | Remark 6.1 | OK | (i) N = 2^{n−1}, 2C²√(n ln 2); (ii) ½-net of size 5^d; (iii) needs n ≥ 2 |
| 28 | Remark 6.2 | **FIX, F10** | Lattices of finite cotype: OK (Krivine calculus and the Maurey-Krivine square function estimate). No finite cotype: OK. The last sentence is false as a statement about what is open |
| 29 | Proof of Theorem 3 | OK | Induction q_i ≥ ¼: drift < √L/4, 2e^{−(θ−¼)²/2} = 0.73483 < ¾. Averaging order, reproducing identities, padding factor with K ≥ 1, 16/√(2 ln 2) = 13.589 ≤ 14. Kernel identities confirmed for L ≤ 10 |
| 30 | Paragraph after it (doubly stochastic kernels) | OK | |
| 31 | Proposition 6.3 | OK | c_jM ≤ 1, E_Q d_j = 0, ∫k d_j = ε_j |
| 32 | Sentence after Proposition 6.3 | **FIX, F11** | The proposition concerns martingale differences only |
| 33 | Question 7.1 and its discussion | OK | See Option B for a better general upper bound |
| 34 | V1, V2; "(1.2) ⇒ V1 ⇒ V2" | OK | |
| 35 | Proposition 7.2 | OK | x_j = ψ_j/M, γ = γ₀/M; [BL, Theorem 1.5] gives γ̃(C) |
| 36 | Remark 7.3(1) | **FIX, F12** | First two sentences OK. "Open" is answered positively by Option A |
| 37 | Remark 7.3(2) | **ERROR, F13** | By [P1, Corollary 1.12] every uniformly bounded system biorthogonal to a Gaussian-dominated one is ⊗²-Sidon. Rademacher-Sidon systems need not be. So only (a) and the second statement of (b) are covered |
| 38 | Remark 7.3(3) | OK (F17) | See Section 4; the quotes from [P1] (arXiv v6), [P2], [P3] are verbatim |
| 39 | Question 7.4 | superseded | By Option A, if accepted: yes for C(M,C), no for RS^{⊗2}(M,γ₀) |
| 40 | Remark 7.5 | OK (F14) | "We do not know whether this holds": it does, by Option A |
| 41 | Remark 7.6 | OK | Translations and modulations preserve the polytope, so the coordinates are orthogonal with equal variance; Khatri-Šidák gives domination of the marginals; probability 2m/2^m per block; the constants 13/4 and 9/4 agree with BLIND1 (3/√0.86 = 3.235, √(64/15)/√0.86 = 2.228) |
| 42 | Remark 7.7 | OK, one source not read | [As, Proposition 1] could not be fetched (Section 8). The wording agrees with the verbatim Russian quotation in CONSTRUCTOR.md, Section 6 |
| 43 | "How this paper was made" | **FIX, F15** | The audit of 5 December was of the constructor's report, not of this paper |
| 44 | Bibliography | OK except **F16** | [As], [Az], [BL], [Ho], [Kh], [MP], [P1], [P2], [Ri], [Ru], [Si], [LT], [Ta] agree with Crossref; [Er] lacks its title |

## 4. The new passages of 29 December

### 4.1 Lewko's Theorem 4 is a correct second negative answer

Source: M. Lewko, "On Subgaussian and Sidon Orthonormal Systems", hexagon:2612.10941v1 (title page December 28, 2026; record
created 2026-12-29). Theorem 4, verbatim: "For every even k ≥ 2, there is a unimodular orthonormal ψ_2(4) system of n = k2^k
functions and unit vectors x_j ∈ ℓ^∞_{2^k} such that E‖Σφ_jx_j‖_∞ = √k, E_r‖Σr_jx_j‖_∞ ≥ (1−e^{−2})k. There is a single infinite
such system for which reverse comparison fails with the testing vectors in c_0. For every M > 1, there is also a real
orthonormal ψ_2(2M) sequence bounded by M for which no finite partition restores reverse comparison, even with all testing
vectors in c_0."

I read the complete proof, including the lemmas it uses. All steps are correct:

1. ε uniform on the balanced sign vectors, Eε_iε_j = −1/(k−1). A random pairing gives E exp(tΣu_jε_j) ≤ exp(t²Σ(u_j−ū)²).
2. φ_j = √((k−1)/k) ε_j + iσ/√k: |φ_j| = 1, Eφ_iφ̄_j = 0, and Σ_jφ_j = iσ√k at every point.
3. Real parts have moment generating function ≤ e^{t²|a|²}; with 2^k independent blocks this gives ψ_2(4).
4. With x_{b,j} = e_b the φ-average is exactly √k. All signs of a block agree with probability 2^{1−k}, so the Rademacher average
   is ≥ (1−e^{−2})k. The ratio is ≥ (1−e^{−2})√k, of order √(log n).
5. Infinite system: independent stages. Real version: iσ replaced by σ, bound 1+k^{−1/2}.
6. Partitions: the signs are indexed by a q-ary tree of depth D and stopped when a coordinate of the state reaches H. For
   every partition some branch gives a set B in one part with |B| ≥ D/q and ‖Σ_Bf_v‖_∞ ≤ H. With q = m, D = m⁴,
   H = ⌈m²/√(1−M^{−2})⌉ and m2^D copies the ratio is ≥ (1−e^{−1})D/(mMH) → ∞.

The theorem answers the same question in the same generality. The mechanism is the one of the paper (blocks with small total
sum, independent copies, maximum over blocks), but the systems are different, and the case M = 1 is covered (complex). The
paper's sentence about it needs F2: the partition statement is about other systems than the unimodular ones, and Lewko
proves a lower bound only, not that his reverse constants "are of order √(log n)". Lewko's paper cites neither this paper nor
Eriksson, so "After this paper was written" is accurate.

### 4.2 The tensor question

| Source | Statement | Checked |
|---|---|---|
| L. Eriksson, ARR-2026-7PS6KN0T34826TC6 v1, Theorem 1 | ⊗^k is Sidon for k ≥ 3 with S_k(a) ≥ γ³A/(8M^k); a {−1,1}-valued OS with γ = 7/64 whose tensor square is not Sidon | whole proof read, correct |
| Companion paper [TP], Theorem 5 | finite real OS bounded by √2, Rademacher-Sidon with constant 1/(8√2), with ⊗²-Sidon constant ≥ √(N/(2 log(4N+4))) | whole proof read, correct |
| Lewko, Theorem 5 | Σ\|a_j\| ≤ KMR² log(2+R²M³) ‖Σa_jφ_j^{⊗3}‖_∞ | proof read, correct |
| Lewko, Theorem 6 | real unimodular OS with random-Sidon constant ≤ 4π/3 whose two-fold tensor is not Sidon | proof read, correct |

So "the three-fold tensor is Sidon, and the two-fold tensor need not be" is right, and "It has been answered since then" is
right in the sense that three proofs exist. None of them is refereed (F4).

### 4.3 The claim that V2 fails for RS(M, γ₀): correct

Proposition 7.2(b) gives: if V2 holds for RS(M,γ₀) with β = β(γ₀/M), every member has ⊗²-Sidon constant ≤ 1/(Mβ). The class
must therefore contain systems with *unbounded* ⊗²-Sidon constants and *the same* M and γ₀.

- [TP], Theorem 5: M = √2, γ₀ = 1/(8√2), constants → ∞ with N. OK.
- [Le], Theorem 6: M = 1, R ≤ 4π/3, that is γ₀ = 1/R ≥ 3/(4π), finite subfamilies with unbounded constants. OK.

V1 implies V2, so V1 fails as well. The claim is right for both pairs. A shorter proof that needs neither source, for all
M ≥ 1 and 0 < γ₀ ≤ 1, is in Option A (second proposition).

"The first fact is consistent with V2 for RS^{⊗2}(M,γ₀), but does not prove it" is true. By Option A this V2 is false.

## 5. The sheet's section "Our progress"

| Sentence | Consistent with the paper? |
|---|---|
| "Problem 10.3 as stated has a negative answer. For every n ≥ 2 …" (√2, 4/√3 for real and complex coefficients, max{1, 0.08385√(log₂n)}) | yes |
| "at least 0.1007√(ln n), and no constant independent of n exists" | yes |
| "The system consists of independent copies of a stopped random walk, and the failure persists among Sidon systems." | yes (for n ≥ 16 there are also fewer than L extra signs) |
| "√2C² for scalars, Hilbert spaces and L^p, p ≤ 2, and … 2C²√(ln 2m) in real ℓ_∞^m, which is sharp up to a constant factor" | yes (1 ≤ p ≤ 2) |
| "Open: whether Rademacher–Sidon systems have Sidon two- or three-fold tensors, and …" | **no**, contradicts the revised paper: S1 |
| "(13 pages, 2026)" | **no**, 14 pages: S2 |
| Label "verified (passed hostile audit and blind reconstruction)" | consistent; the audit of 5 December was of the constructor's report, and this report covers the paper |

Outside this section: "That tensor question is not settled by a negative answer to the literal inequality" (Statement) and
"The status search on 5 December 2026 found no published answer" (Previous results) are true but out of date (S3, S4), the date
is still 6 December 2026, and "two-fold and three-fold tensors" should read "three- or two-fold" as in [BL], p. 1349.

## 6. Corrections as exact replacement strings

### F1 (must)
Old:
```latex
For $n\ge16$ the system consists of about $\sqrt n$ independent blocks, each of which is a simple random walk of length about $\frac12\log_2n$ that is frozen when it leaves $[-\theta\sqrt L,\theta\sqrt L]$, $\theta=2\sqrt{\ln2}$ (Section~\ref{sec:block}).
```
New:
```latex
For $n\ge16$ put $L=\lfloor\frac12\log_2n\rfloor$. The system consists of $\lfloor n/L\rfloor$ independent blocks, about $2n/\log_2n$ of them, and fewer than $L$ additional independent signs. Each block is a simple random walk of length $L$ that is frozen when it leaves $[-\theta\sqrt L,\theta\sqrt L]$, $\theta=2\sqrt{\ln2}$ (Section~\ref{sec:block}).
```

### F2 (must)
Old:
```latex
His systems are unimodular, his reverse constants are also of order $\sqrt{\log n}$, and he shows that the inequality can fail after every finite partition of the system.
```
New:
```latex
His finite systems are complex valued and unimodular and satisfy $\psi_2(4)$, and his lower bound for their reverse constants is also of order $\sqrt{\log n}$. For every $M>1$ he also constructs a real orthonormal sequence bounded by $M$ and satisfying $\psi_2(2M)$ such that, for every finite partition of the sequence, the inequality fails on one of the parts.
```

### F3 (optional)
Old:
```latex
the general upper bound is $O(\sqrt n)$.
```
New:
```latex
the general upper bound proved here is $O(\sqrt n)$.
```

### F4 (recommended)
Old:
```latex
Proofs were given by L.~Eriksson \cite{Er}, in the companion paper \cite{TP}, and by Lewko \cite[Theorems~5 and~6]{Le}.
```
New:
```latex
Proofs were given by L.~Eriksson \cite{Er}, in the companion paper \cite{TP}, and by Lewko \cite[Theorems~5 and~6]{Le}; all three texts are unrefereed and were prepared with the help of AI systems.
```

### F5 (optional)
Old:
```latex
which are not affected by our examples; one of them is refuted by the failure of the two-fold tensor statement (Remark~\ref{rem:V}).
```
New:
```latex
which are not affected by our examples; for Rademacher--Sidon systems they are refuted by the failure of the two-fold tensor statement (Remark~\ref{rem:V}).
```

### F6 (must)
Old:
```latex
For the lower bound, if $s:=\psin f/\|f\|_O>1$, then convexity gives $\psi_2(u/s)\le\psi_2(u)/s$, so with $k$ almost optimal $\int\psi_2(k|f|/s)\le(k\|f\|_O-1)/s<1$, i.e.\ $\psin f<s/k\approx\psin f$, a contradiction.
```
New:
```latex
For the lower bound let $k>0$ with $s:=1+\int\psi_2(k|f|)\,d\mu<\infty$. Since $s\ge1$, convexity and $\psi_2(0)=0$ give $\int\psi_2(k|f|/s)\,d\mu\le(s-1)/s<1$, i.e.\ $\psin f\le s/k$; now take the infimum over $k$.
```

### F7 (optional)
Old:
```latex
(b) For every $\eps$, $\sum_j\eps_jx_j=\int k(\eps,\omega)\sum_j\phi_j(\omega)x_j\,d\mu(\omega)$,
```
New:
```latex
(b) If $X$ is a real space, then $\Phi$ is real and we replace $k$ by $\re k$. For every $\eps$, $\sum_j\eps_jx_j=\int k(\eps,\omega)\sum_j\phi_j(\omega)x_j\,d\mu(\omega)$,
```

### F8 (optional)
Old:
```latex
Since $u^k/k!\le e^u-1$ for $u\ge0$, $\E Y^{2k}\le k!\,s^{2k}$.
```
New:
```latex
Since $u^k/k!\le e^u-1$ for $u\ge0$ and $k\ge1$, $\E Y^{2k}\le k!\,s^{2k}$ for all $k\ge0$.
```

### F9 (must)
Old:
```latex
exceeds $1$ only for $\log_2n\ge143$.
```
New:
```latex
exceeds $1$ only for $\log_2n>142$.
```

### F10 (must)
Minimal version, which needs no new proof. The version with the full answer is in Option B.

Old:
```latex
Whether the reverse inequality holds uniformly in spaces of finite cotype that are not lattices, for instance in the Schatten classes $S_q$, $1\le q<\infty$, is open.
```
New:
```latex
We do not discuss spaces of finite cotype that are not lattices.
```

### F11 (must)
Old:
```latex
A counterexample must therefore have degenerate conditional variances.
```
New:
```latex
Counterexamples that consist of martingale differences must therefore have conditional variances that are not uniformly bounded below.
```

### F12 (must)
Minimal version; the version with the answer is in Option A.

Old:
```latex
the family $\Phi_{L,m}$ satisfies V1 with $\beta=\gamma/(16\sqrt L)$; whether $\beta$ can be taken independent of $L$ is open.
```
New:
```latex
the family $\Phi_{L,m}$ satisfies V1 with $\beta=\gamma/(16\sqrt L)$; we do not discuss here whether $\beta$ can be taken independent of $L$.
```

### F13 (must)
Old:
```latex
Thus V2 for the class of uniformly bounded systems biorthogonal to Gaussian-dominated systems would contain both statements of Proposition~\ref{prop:V}(b), and in particular would give ``Rademacher--Sidon implies $\otimes^3$-Sidon''.
```
New:
```latex
Thus V2 for the class of uniformly bounded systems biorthogonal to Gaussian-dominated systems would contain the hypotheses of Proposition~\ref{prop:V}(a) and of the second statement of Proposition~\ref{prop:V}(b), and in particular would give ``Rademacher--Sidon implies $\otimes^3$-Sidon''. It would not contain the hypothesis of the first statement of (b): every system in this class is $\otimes^2$-Sidon \cite[Corollary~1.12]{P1}, while Rademacher--Sidon systems need not be, by~(3).
```

### F14 (optional)
Old:
```latex
is not affected by independent copies, because both sides are additive over blocks.
```
New:
```latex
is not affected by independent copies with block signs, because both sides are additive over blocks (exactly for real systems and real $a$, and up to an absolute constant in general).
```

### F15 (must)
Old:
```latex
Theorems~\ref{thm:main}, \ref{thm:upper} and~\ref{thm:order} and Corollary~\ref{cor:qual} passed a hostile audit by another AI agent (5 December 2026).
```
New:
```latex
The report on which this paper is based, with the proofs of Theorems~\ref{thm:main}, \ref{thm:upper} and~\ref{thm:order} and Corollary~\ref{cor:qual}(a)--(c) up to small later changes, passed a hostile audit by another AI agent (5 December 2026). The full text of the paper was audited by a further AI agent (29 December 2026).
```

### F16 (must)
Same wording as in the bibliography of the companion paper.

Old:
```latex
L.~Eriksson, AIRR working paper ARR-2026-7PS6KN0T34826TC6, version~1 (15 December 2026), \url{https://airr.science/papers/ARR-2026-7PS6KN0T34826TC6/}.
```
New:
```latex
L.~Eriksson, \emph{Three Is the Sharp Tensor Threshold for Rademacher--Sidon Systems (Bourgain--Lewko Note p.~1349)}, AIRR working paper ARR-2026-7PS6KN0T34826TC6, version~1, 15 December 2026, not peer reviewed, \url{https://airr.science/papers/ARR-2026-7PS6KN0T34826TC6/}.
```

### F17 (optional)
The quoted remark is in arXiv v6. According to the companion paper [TP] (section "Proof of Corollary 6, and questions of Pisier")
the published version does not contain it. I could not check the published version (Section 8).

Old:
```latex
already implies $\otimes^2$-Sidon'' \cite[Remark~2.8]{P1}.
```
New:
```latex
already implies $\otimes^2$-Sidon'' \cite[Remark~2.8]{P1} (preprint version~v6; see \cite{TP} on the published version).
```

### S1 (sheet, must)
Old:
```latex
Open: whether Rademacher--Sidon systems have Sidon two- or three-fold tensors, and the weaker converses of the inequality related to that question; also whether the reverse constant is \(O(\sqrt{\log n})\) for every system.
```
New:
```latex
The tensor question of the Note added was answered later in December 2026: the three-fold tensor of a uniformly bounded Rademacher--Sidon system is Sidon, and the two-fold tensor need not be (L.~Eriksson, working paper of 15 December 2026; our paper ``A second proof that three is the tensor threshold for Rademacher--Sidon systems''; M.~Lewko, hexagon:2612.10941v1, Theorems~5 and~6; all unrefereed). Theorem~4 of Lewko's preprint is another negative answer to Problem~10.3. Open: the weaker converses of the inequality for bounded orthonormal \(\psi_2(C)\) systems, and whether the reverse constant is \(O(\sqrt{\log n})\) for every system.
```
If Option A is accepted, the last sentence becomes "Open: whether the reverse constant is \(O(\sqrt{\log n})\) for every system."

### S2 (sheet, must; adjust to the final page count)
Old:
```latex
(13 pages, 2026)
```
New:
```latex
(14 pages, 2026)
```

### S3 (sheet, recommended)
Old:
```latex
That tensor question is not settled by a negative answer to the literal inequality.
```
New:
```latex
A negative answer to the literal inequality does not settle that tensor question, which was answered separately in December 2026 (see below).
```

### S4 (sheet, recommended)
Old:
```latex
The status search on 5~December 2026 found no published answer.
```
New:
```latex
The status search on 5~December 2026 found no published answer. M.~Lewko posted another negative answer on 29~December 2026 (hexagon:2612.10941v1, Theorem~4, unrefereed).
```

## 7. Computations rerun

My own scripts and outputs are not published. None of the proofs in the paper depends on a computation beyond the
one-line constants.

- `constants.py` (interval arithmetic, 40 digits): θ = 1.6651092223…, 4/√3 = 2.3094010767…, (ln 2)^{−1/2} = 1.2011224087…,
  c_A = 0.1677142272…, c_A/2 = 0.0838571136…, 0.08385/√(ln 2) = 0.1007141139…, c_A/√(ln 2) = 0.2014453165…,
  0.08385√(log₂15) = 0.16573…, (1−1/e)/(√2θ) = 0.2684368855…, 1/(√2(1+θ)) = 0.2653200008…, 2e^{−(θ−1/4)²/2} = 0.7348272253…,
  16/√(2 ln 2) = 13.5891488…, √(8/3) = 1.6329931618…, A_*(19) = 8.49255793…, θ√19+1 = 8.25804283…, (1/0.08385)² = 142.2308698….
  All printed digits of the paper are right. The one wrong conclusion is F9.
- The middle term of Proposition 4.2 is ≤ 1 for L = 1,…,15, it is 1.0217, 1.0855, 1.0057 for L = 16, 17, 18, and it is > 1 for all
  L ≥ 19, because A_* > θ√L+1 there (row 21). So "exceeds 1 for L ≥ 16" holds.
- Choice of L and m in Theorem 1: m ≥ 2^L, m ≤ n, L ≥ ¼log₂n and n−mL < L hold for every 16 ≤ n ≤ 2^20.
- `ratios.py` (exact laws; dyadic lower bounds for p_k, valid by contraction) for m = 2^L: L = 6: 1.14636, L = 8: 1.52262, L = 12: 1.91683.
  The three lower bounds 1.146, 1.522, 1.916 of Remark 4.3 are right, and n = 384 for L = 6 is right.
- `brute.py` (complete enumeration, L ≤ 10): orthogonality, p_k² > ½, |S_k| ≤ ⌊T⌋+1, and the identities of the kernel in Theorem 3 with
  min q_i ≥ 0.8588.
- `extras.py` (complete enumeration): the system of the second proposition of Option A, with independent signs in place of the z_j,
  for n = 4, 8, 16, and the ±1-valued pairs of Option C for L ≤ 10. All inequalities used in the proofs hold there.
- `check_fixes.py`: the string and compilation check of Section 0.

## 8. Literature

| Source | Status | Read at |
|---|---|---|
| Bourgain-Lewko, Ann. Inst. Fourier 67 (2017) 1321-1352 | refereed; human authors | journal PDF, pp. 1321-1326, 1346-1349, proof of Theorem 1.2 |
| Pisier [P1], arXiv:1602.02430v6; Math. Res. Lett. 24 (2017) 893-932 | refereed; human | Theorems 1.1, 1.7, 1.10, 2.7, Lemma 1.4, Proposition 1.5, Corollary 1.12, Proposition 2.3, Remarks 2.4, 2.5, 2.8 |
| Pisier [P2], arXiv:1704.02969v5; J. Fourier Anal. Appl. 25 (2019) 995-1007 | refereed; human | Theorem 1, Remark 2, Corollary 5, Definition 7, (10)-(11), Lemma 10 |
| Pisier [P3], arXiv:1607.01053v3 | preprint; human | Remark 10.5 |
| Lewko, hexagon:2612.10941v1, 28 December 2026 | preprint, not refereed, no formal proof. Record: authorshipMode "no-human-author-claimed", humanUnderstanding "some". Text: "developed in conversations with OpenAI's ChatGPT, which contributed substantially to the mathematical arguments" | Theorems 4, 5, 6 with complete proofs |
| Eriksson, ARR-2026-7PS6KN0T34826TC6 v1, 15 December 2026 | working paper, "not yet screened", not peer reviewed; developed with an AI system under a human author; Lean covers only finite algebraic parts | complete |
| Companion paper [TP] | AI-generated, unrefereed | complete |
| Pisier, arXiv:0810.5705v2, "Remarks on the non-commutative Khintchine inequalities for 0<p<2" | human; used in Option B | Theorem 1.1 |
| Pisier, Ann. Sci. École Norm. Sup. (4) 13 (1980) 23-43 (Numdam) | refereed; human; used in Option B | p. 27 and footnote (1), p. 32 |

Not checked at the source:

- The published version of [P1]: the journal page refused access. All numbers and quotes were compared with arXiv v6, as the paper
  announces in its bibliography.
- S. V. Astashkin, Izv. Math. 81 (2017) 1063-1079, Proposition 1: the full text was not reachable today (mathnet.ru did not
  answer; the journal version is behind a paywall). Only the bibliographic data were confirmed.
- M. Talagrand, 2nd ed. 2021, Lemma 19.4.7: the author's open copy contains only Part I (pp. 1-152) and the table of contents. The
  same criterion was read in [P1, Proposition 1.5] and [P2, (10)-(11)].
- Lindenstrauss-Tzafriri II, Maurey-Pisier, Khatri and Šidák were used as classical results, without rereading.

Novelty: apart from Lewko's Theorem 4 (posted later) I found no other answer to Problem 10.3. The statement "We know of no earlier
answer" is acceptable.

## 9. Referee's additions (my own arguments, not independently checked)

They are not needed for the paper's theorems. They matter because the paper calls these points open. I recommend a separate
check before use. Each block below is LaTeX that compiles inside the paper.

### Option A: V1 holds for C(M,C), and V2 fails for RS(M,γ₀) and RS^{⊗2}(M,γ₀)

Replaces Question 7.4. It answers the question, the last clause of Remark 7.3(1) and the last sentence of Remark 7.5, and it
makes Proposition 7.2(a) unconditional.

Old:
```latex
\begin{question}\label{q:V}
Does V1 or V2 hold for $\cC(M,C)$? For $\RS^{\otimes2}(M,\gamma_0)$?
\end{question}
```
New:
```latex
\begin{proposition}\label{prop:V1true}
V1, and hence V2, holds for $\cC(M,C)$, with $\beta=c\gamma^4/(MC^4)$ for an absolute constant $c>0$. In particular the conclusions of Proposition~\ref{prop:V}(a) hold without any hypothesis.
\end{proposition}

\begin{proof}
Let $\Phi=(\phi_1,\dots,\phi_n)\in\cC(M,C)$, $\|x_j\|\le1$, $S=\sum_j|\lambda_j|>0$ and $\E\|\sum_j\lambda_jr_jx_j\|\ge\gamma S$, so that $\gamma\le1$. We may assume $X=\spn\{x_j\}$. Let $g=(g_1,\dots,g_n)$ be a standard real Gaussian vector on a probability space $\Gamma$, on which $\E$ also denotes the expectation, and let $c_1,c_2$ be absolute constants.

\emph{Step 1: domination in $L^2$.} Let $y_1,\dots,y_n$ be vectors in a finite-dimensional normed space $Y$, $Z=\|\sum_j\bar\phi_jy_j\|$ and $G=\|\sum_jg_jy_j\|$. For $N\ge1$ the functions $\rho_R\bar\phi_j(\omega_R)$, $R\le N$, on $\Omega^N\times\{-1,1\}^N$ satisfy $\psi_2(4C/\sqrt3)$, by Lemma~\ref{lem:tools}(b),(c) as in the proof of Proposition~\ref{prop:copies}(b). Apply \cite[Lemma~1.4]{P1} to them and to the vectors $y_je_R$ of $\ell_\infty^N(Y)$. By Gaussian concentration, the maximum of $N$ independent copies of $G$ has expectation at most a constant times $\sqrt{\ln2N}\,\E G$. So the maximum of $N$ independent copies of $Z$ has expectation at most $c_1C\sqrt{\ln2N}\,\E G$, and by Markov's inequality and independence $\mu(Z>2c_1C\sqrt{\ln2N}\,\E G)\le1/N$ for every $N\ge1$. Hence $\|Z\|_{L^2(\mu)}\le K_2\,\E G$ with $K_2=c_2C\ge1$. By \cite[Proposition~1.5]{P1} with $p=2$ there is a linear operator $u:L^2(\Gamma)\to L^2(\mu)$ with $u(g_j)=\bar\phi_j$ such that $u\otimes\mathrm{id}_Y:L^2(\Gamma;Y)\to L^2(\mu;Y)$ has norm at most $K_2$ for every finite-dimensional $Y$.

\emph{Step 2: a dual function.} Let $\gamma'=\sqrt{2/\pi}\,\gamma$. By Jensen's inequality $\E\|\sum_j\lambda_jg_jx_j\|\ge\gamma'S$. Let $D(g)\in X^*$ be a measurable function of $g$ with $\|D\|\le1$ and $\langle\sum_j\lambda_jg_jx_j,D\rangle=\|\sum_j\lambda_jg_jx_j\|$. The Mehler operators $T_\delta f(g)=\E'f(\delta g+\sqrt{1-\delta^2}\,g')$, $0\le\delta\le1$, multiply the Hermite chaos of degree $d$ by $\delta^d$. So $D_\delta:=\delta^{-1}(T_\delta-T_0)D$, $0<\delta\le1$, satisfies $\|D_\delta\|\le2/\delta$ everywhere and $D_\delta=\sum_jg_j\hat D_j+h$, where $\hat D_j=\E[g_jD]\in X^*$ and $\|\langle x,h\rangle\|_{L^2(\Gamma)}\le\delta\|x\|$ for $x\in X$.

\emph{Step 3: conclusion.} Let $F=\sum_j\lambda_j\phi_jx_j$, $\delta=\gamma'/(2K_2)$ and $H=(u\otimes\mathrm{id})D_\delta$. By orthonormality
\[
\int\langle F,H\rangle\,d\mu=\sum_j\lambda_j\langle x_j,\hat D_j\rangle+\sum_j\lambda_j\int\phi_j\,u(\langle x_j,h\rangle)\,d\mu .
\]
The first sum equals $\E\|\sum_j\lambda_jg_jx_j\|\ge\gamma'S$, and the second is at most $K_2\delta S=\gamma'S/2$ in absolute value. On the other hand $\|F\|\le MS$ and $\int\|H\|^2\,d\mu\le(2K_2/\delta)^2=16K_2^4/\gamma'^2$, so for every $R>0$
\[
\frac{\gamma'S}2\le\int\|F\|\,\|H\|\,d\mu\le R\int\|F\|\,d\mu+\frac{MS}R\cdot\frac{16K_2^4}{\gamma'^2}.
\]
With $R=64MK_2^4/\gamma'^3$ this gives $\int\|F\|\,d\mu\ge\gamma'^4S/(256MK_2^4)$.
\end{proof}

\begin{proposition}\label{prop:V2false}
Let $M\ge1$, $0<\gamma_0\le1$ and $k\ge1$. Then V2, and hence V1, fails for the class $\{\psi^{\otimes k}:\psi\in\RS(M,\gamma_0)\}$. In particular V2 fails for $\RS(M,\gamma_0)$ and for $\RS^{\otimes2}(M,\gamma_0)$.
\end{proposition}

\begin{proof}
Let $n=2^L$, let $w_1,\dots,w_n$ be the Walsh functions on $\{-1,1\}^L$, let $z_1,\dots,z_n$ be independent and uniformly distributed on the unit circle, and let $\xi\in\{0,1\}$ with $\Prob(\xi=1)=1/n$, all independent. Put $\psi_j=\xi z_j+(1-\xi)w_j$. As in Proposition~\ref{prop:sidon}, $\psi$ is an OS with $|\psi_j|=1$ and $\|\sum_ja_j\psi_j\|_{L^\infty}\ge\|\sum_ja_jz_j\|_{L^\infty}=|a|_1$, so $\psi\in\RS(1,1)\subset\RS(M,\gamma_0)$. Let
\[
t_0=\sqrt{2n\ln4n},\qquad U=\Bigl\{t\in\{-1,1\}^n:\max_y\Bigl|\sum_jt_jw_j(y)\Bigr|\le t_0\Bigr\},\qquad x_j=(t_j)_{t\in U}\in\ell_\infty(U).
\]
By Lemma~\ref{lem:tools}(a) and a union bound over the $n$ points $y$, $|U|\ge2^{n-1}$. Given $\lambda\in\C^n$ choose $\tau$ with $\sum_j|\re(e^{i\tau}\lambda_j)|\ge\frac2\pi|\lambda|_1$, and put $s_j=\sgn\re(e^{i\tau}\lambda_j)$. The vector $(r_js_j)_j$ is uniformly distributed, so with probability at least $\frac12$ it belongs to $U$, and then $\|\sum_j\lambda_jr_jx_j\|\ge|\sum_j\lambda_js_j|\ge\frac2\pi|\lambda|_1$. Hence the hypothesis of V2 holds with $\gamma=1/\pi$.

Now let $\lambda=(1,\dots,1)$. With probability at least $1-k/n$ all $k$ coordinates of $\psi^{\otimes k}$ have $\xi=0$. Then $\psi^{\otimes k}_j=w_j(y_1\cdots y_k)$, and $\|\sum_j\psi_j^{\otimes k}x_j\|\le t_0$. Otherwise this norm is at most $n$. So $\int\|\sum_j\psi^{\otimes k}_jx_j\|\le t_0+k=o(n)$, while $\sum_j|\lambda_j|=n$, and no $\beta>0$ is possible. (A set like $U$ is also used in the proof of \cite[Theorem~6]{Le}.)
\end{proof}
```

Accompanying changes, again as exact strings.

**A1** (instead of F12). Old:
```latex
whether $\beta$ can be taken independent of $L$ is open.
```
New:
```latex
in fact $\beta$ can be taken independent of $L$ (Proposition~\ref{prop:V1true}).
```

**A2** (instead of F13). Old:
```latex
Thus V2 for the class of uniformly bounded systems biorthogonal to Gaussian-dominated systems would contain both statements of Proposition~\ref{prop:V}(b), and in particular would give ``Rademacher--Sidon implies $\otimes^3$-Sidon''.
```
New:
```latex
For $\cC(M,C)$ the domination holds even in $L^2$, and V1 is true (Proposition~\ref{prop:V1true}). For the whole class of uniformly bounded systems biorthogonal to Gaussian-dominated systems V2 is false, because it is false for $\RS^{\otimes2}(M,\gamma_0)$ (Proposition~\ref{prop:V2false}).
```

**A3** (Remark 7.3(3)). Old:
```latex
The first fact is consistent with V2 for $\RS^{\otimes2}(M,\gamma_0)$, but does not prove it.
```
New:
```latex
Proposition~\ref{prop:V2false} gives a direct proof for all $M\ge1$ and $0<\gamma_0\le1$, and shows that V2 also fails for $\RS^{\otimes2}(M,\gamma_0)$, although $\psi\otimes\psi\otimes\psi$ is Sidon.
```

**A4** (Remark 7.5). Old:
```latex
We do not know whether this holds.
```
New:
```latex
It holds, by Proposition~\ref{prop:V1true} with $X=L^\infty(\mu)$, $x_j=\phi_j/M$ and $\lambda_j=a_j$.
```

**A5** (Discussion, instead of F5). Old:
```latex
which are not affected by our examples; one of them is refuted by the failure of the two-fold tensor statement (Remark~\ref{rem:V}).
```
New:
```latex
which are not affected by our examples. They hold for $\cC(M,C)$ (Proposition~\ref{prop:V1true}) and fail for Rademacher--Sidon systems (Remark~\ref{rem:V} and Proposition~\ref{prop:V2false}).
```

Why the two answers do not contradict each other: the proof of the first proposition uses domination of (φ̄_j) by Gaussians in L², which
holds for ψ_2 systems. For ψ⊗ψ one only has domination of a biorthogonal system in L¹.

### Option B: K-convex spaces, Schatten classes, and a better general upper bound

This is the full form of F10. It also improves the general bound O(√n) to O(log n · √(log log n)) for fixed C and M.

Old:
```latex
Whether the reverse inequality holds uniformly in spaces of finite cotype that are not lattices, for instance in the Schatten classes $S_q$, $1\le q<\infty$, is open.
\end{remark}
```
New:
```latex
The reverse inequality also holds uniformly in every $K$-convex space (Proposition~\ref{prop:Kconvex}), for instance in the Schatten classes $S_q$, $1<q<\infty$. For $S_1$ it then follows from Pisier's theorem that, for an orthonormal sequence, the non-commutative Khintchine inequality for one $q\in(1,2)$ implies the one for $p=1$ (G.~Pisier, \emph{Remarks on the non-commutative Khintchine inequalities for $0<p<2$}, arXiv:0810.5705, Theorem~1.1). We do not know whether it holds uniformly in every space of finite cotype.
\end{remark}

\begin{proposition}\label{prop:Kconvex}
There is an absolute constant $c$ such that, with $B=\max\{1,cCM\}$,
\[
K_X(\Phi)\le4B\,K(X)\sqrt{\ln(4B^2K(X))}\qquad\text{for }\Phi\in\cC(M,C)\text{ and every $K$-convex space }X,
\]
where $K(X)$ is the $K$-convexity constant, the norm of the projection onto the Rademacher functions in $L^2(\{-1,1\}^n;X)$, supremum over $n$. Consequently $K_n(C,M)\le c(C,M)\ln(n+1)\sqrt{\ln\ln(n+2)}$ for $n\ge2$.
\end{proposition}

\begin{proof}
For all vectors $z_j$ in a normed space and $W=\|\sum_j\phi_jz_j\|$, or $W=\|\sum_j\bar\phi_jz_j\|$, we have $\psin W\le B(\E\|\sum_jr_jz_j\|^2)^{1/2}$. To see this, apply ($\ast$) to the functions $\rho_R\phi_j(\omega_R)$, $R\le N$, and the vectors $z_je_R$. By the Khintchine--Kahane inequalities with constants $O(\sqrt p)$, the maximum of $N$ independent copies of $\|\sum_jr_jz_j\|$ has expectation at most a constant times $\sqrt{\ln2N}\,(\E\|\sum_jr_jz_j\|^2)^{1/2}$. So Markov's inequality and independence give $\mu(W>c'CM\sqrt{\ln2N}\,(\E\|\sum_jr_jz_j\|^2)^{1/2})\le1/N$ for all $N\ge1$.

Let $x_j\in X$. We may replace $X$ by $\spn\{x_j\}$; then $K(X^*)=K(X)$. Let $A=(\E\|\sum_jr_jx_j\|^2)^{1/2}$ and choose $f$ in the unit ball of $L^2(\{-1,1\}^n;X^*)$ with $\E\langle\sum_jr_jx_j,f\rangle=A$. With $y_j=\E[r_jf]$ we have $\sum_j\langle x_j,y_j\rangle=A$ and $(\E\|\sum_jr_jy_j\|^2)^{1/2}\le K(X)$. Put $F=\sum_j\phi_jx_j$, $H=\sum_j\bar\phi_jy_j$ and $s=BK(X)$. Then $\int\langle F,H\rangle\,d\mu=A$ by orthonormality, $\|F\|_{L^2}\le\psin{\|F\|}\le BA$ and $\psin{\|H\|}\le s$. Since $ue^{-u/2}\le1$, $\int_{\|H\|>R}\|H\|^2\le s^2e^{-R^2/(2s^2)}\int e^{\|H\|^2/s^2}\le2s^2e^{-R^2/(2s^2)}$. Hence
\[
A\le R\int\|F\|\,d\mu+BA\cdot2s\,e^{-R^2/(4s^2)}=R\int\|F\|\,d\mu+\frac A2\qquad\text{for }R=2s\sqrt{\ln(4Bs)},
\]
and $\E\|\sum_jr_jx_j\|\le A\le2R\int\|F\|\,d\mu$. For the last statement use $K(E)\le c\ln(1+\dim E)$ for $E=\spn\{x_j\}$ (G.~Pisier, Ann. Sci. \'Ecole Norm. Sup. (4) \textbf{13} (1980), 23--43, footnote on p.~32).
\end{proof}
```

**B1** (Discussion, instead of F3). Old:
```latex
Whether $K_n(C,M)=O(\sqrt{\log n})$ in general is open (Question~\ref{q:order}); the general upper bound is $O(\sqrt n)$.
```
New:
```latex
Whether $K_n(C,M)=O(\sqrt{\log n})$ in general is open (Question~\ref{q:order}); Proposition~\ref{prop:Kconvex} gives $K_n(C,M)=O(\log n\sqrt{\log\log n})$ for fixed $C$ and $M$.
```

Notes. For S_1: for 1 < q < 2 the proposition and Lust-Piquard's inequality for Rademacher functions give Pisier's hypothesis (K_q)
for (φ_j). His Theorem 1.1 ("Let 1 < q < 2. Recall that (ξ_k) is assumed orthonormal in L_2(φ). Then (K_q) ⇒ (K_p) for all
1 ≤ p < q") gives (K_1), and E‖Σr_jx_j‖_{S_1} is at most the norm |||(x_j)|||_1 on its left side. Pisier's footnote of 1980 reads: "Il en
résulte que pour tout espace X de dimension n, on a R(Id_X) ≤ K Log(n+1), où K est une constante numérique"; R(Id_X) is the norm of
the Rademacher projection on L²(X) (p. 27). Question 7.1 then remains open in the range between √(log n) and log n·√(log log n).

### Option C: the case M = 1 in Remark 5.4

Old:
```latex
and the negative answer holds for every bound $M>1$, with $C=1.64\,M$.
```
New:
```latex
and the negative answer holds for every bound $M>1$, with $C=1.64\,M$. It also holds for $M=1$. Pisier \cite[Corollary~5]{P2} constructed two sequences $\phi^{\pm}_k=\eps_k(\one_{B_{k-1}}\pm\one_{B_{k-1}^c})$ of independent signs, where $B_{k-1}$ depends only on the past of $\eps_k$ and has probability $\frac12$, whose union is orthonormal and has Sidon constant of order $\sqrt n$. For real $a_k,b_k$ the conditional moment generating function of $a_k\phi_k^++b_k\phi_k^-$ is at most $\exp(\lambda^2(|a_k|+|b_k|)^2/2)\le\exp(\lambda^2(a_k^2+b_k^2))$. So the union, and its copies with block signs, satisfy the bound of Lemma~\ref{lem:mgf}, and Proposition~\ref{prop:copies}(c) gives $\sup_nK_n(4/\sqrt3,1)=\infty$ with functions that take only the values $\pm1$.
```

## 10. Comparison with the gate records of 5 December

- AUDIT.md and AUDITOR1.md: hostile audit of CONSTRUCTOR.md, "all items VALID or VALID WITH FIXES (11 minor; no fatal/serious)". My
  check agrees with it. Changes made after that audit: the ψ_2 constant 4/√3 for complex coefficients (it was √(128/15) = 2.92), the case
  2 < q < ∞ of Theorem 2(a), and Corollary 1(d). All three are correct.
- BLIND1.md: a different construction (conditioned Gaussian blocks). Remark 7.6 describes it correctly.
- KILLER.md: it already contains the case M = 1 of Option C, and it lists the averaged ⊗²-inequality of Remark 7.5 as apparently open; Option A
  answers it.

## 11. What I did not check

- [As, Proposition 1] and [Ta, Lemma 19.4.7] at the source (Section 8).
- The options of Section 9 have been checked only by me.
- The primary literature for the classical theorems of Khintchine-Kahane, Krivine, Maurey-Pisier, Khatri and Šidák.

## 12. Verdict

**VALID WITH MINOR FIXES**: F1, F2, F6, F9, F10, F11, F12, F13, F15, F16 in the paper and S1, S2 in the sheet are needed; F4, S3 and S4 are
recommended; F3, F5, F7, F8, F14 and F17 are optional. The theorems and their proofs stand as they are.
