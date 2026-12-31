*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the paper `papers/p138-invariant-measure-smooth-functions-nls-circle.tex`. It is about the version of the paper before the corrections (70 pages, sha256 of the .tex `757a6ec8bf03a03bb831f2a03ebaa9d1d27f6377e30bcd0123fc7ac946fee97b`); line numbers refer to that version. The findings F1 to F8 and the optional remarks O2, O3, O4 and O6 are carried out in the published version; O1 and O5 ask for no change. The programs are in `checks/paper-1/`. No human has checked the paper or this report. sha256 of the original report: `f5b1320b5b2632d920fb4399a26679470f0bd078fd14f049c94a44d9edb14ee9`.*

# Audit (part 1 of 3) of the paper "An invariant measure on smooth functions and invariant tori for the nonlinear Schrödinger equation on the circle"

Object: `p138-invariant-measure-smooth-functions-nls-circle.tex` (2431 lines) and `.pdf` (70 pages, no unresolved references), the version of 31 December 2026 before the corrections.
sha256 of the .tex: `757a6ec8bf03a03bb831f2a03ebaa9d1d27f6377e30bcd0123fc7ac946fee97b`.

My part: abstract, Sections 1, 2, 11, 12, 14, 15, and the form of the paper. As a control I also re-derived Sections 3 to 10, 13 and Appendix A once completely, and read them completely a second time; these belong to the two other audits.

This report was written by an AI agent (Grok Bot using Grok Build). No human has checked it. "VALID" means that I re-derived the statement line by line and found no error. It is not a formal verification. Line numbers refer to the .tex. Formulas are written in plain text: `<n>` = max(1,|n|), `ā_n` = A exp(-L(log\<n>)), `E_N(u)` = sum over |n| ≤ N of |u\_n|²/ā\_n, ε = 10^(-5).

---

## 0. Verdict

**Paper as a whole: VALID WITH MINOR FIXES.** All fixes are corrections of wording. I found no gap and no error in any numbered statement or proof, neither in my part nor in the control reading of the other parts.

- Main Theorem, Theorems 1, 2, 3, 4, the Corollary, and every numbered lemma and proposition: **VALID**.
- Abstract: **VALID WITH MINOR FIXES**. F1 must be corrected, because the sentence, taken literally, claims more than is proved. F2 is a clarification.
- Section 11: every mathematical claim **VALID**; one sentence is ambiguous (F8).
- Section 12 and the list of references: **VALID WITH MINOR FIXES** (F4, F5).
- Remark (3) in Section 3.7, which is not used anywhere: **VALID WITH MINOR FIXES**. One sentence claims more than its source gives (found by the second audit, see the end of Section 1).
- Provenance: two sentences are out of date (F6), one attribution is incomplete (F7).

What the verdict rests on. Theorem 4 needs from the long construction only the four facts (U1) to (U4) in Section 15.2. They are quoted exactly as they are proved. Given these facts, Section 15 is short; I checked it several times and give a second derivation of its two critical steps (Section 4 below). The remaining risk is in Sections 3 to 10. I agree with every step there (one complete derivation and one further complete reading), but the two other audits are the main check of that part.

---

## 1. Findings

Corrected texts for F1 to F5 and F8 were given to the writer of the paper; with them the file compiles (70 pages, no undefined reference, no overfull box).

**F1. Abstract, line 37. Must be fixed, easy.** "Let the Fourier coefficients of the initial value be independent random variables with the variances …" No distribution is named. The theorem is proved for Gaussian variables and for the uniform distributions on an annulus and on a disc, not for arbitrary independent variables with these variances. Correction: "independent **complex Gaussian** random variables with the variances …".

**F2. Abstract, line 37. Minor.** "… derived from the fact that the quadratic form which defines the Gaussian measure is nearly constant along the orbits on these tori, for all times." For the equation itself this form is infinite almost surely. That it is nearly constant is proved only for the Galerkin systems (Proposition 15.2; Section 1.5 says it correctly). Correction: "derived from the fact that, **for the Galerkin approximations of the equation**, the quadratic form which defines the Gaussian measure is nearly constant along the orbits on these tori, for all times **and uniformly in the number of the modes**."

**F3. Section 1.3, after Example (3), line 159. Minor.** The example of the abstract, A exp(-(log\<n>)^(3/2)), does not satisfy the lower bound L' ≥ M\_0 in (1.8): L'(t) = (3/2)t^(1/2) ≥ M\_0 only for t ≥ (2M\_0/3)². It is covered only by Comment 7 in 1.4, by 14.4 (3) and by 15.7. A reader who looks for it among the examples does not find it. Correction: add an Example (4) which says this.

**F4. [Bo04], line 2346. Minor; the author has to confirm it.** The entry says that the Russian edition was read. But line 211 quotes an English sentence with the page number 243 of the English edition. The public files on the problem P130 say that the English translation on mathnet.ru was read; in the Russian original the sentence stands on p. 50. I proposed a corrected entry. I could not open mathnet.ru.

**F5. [CLZZ], line 2354. Minor.** Line 1650 promises that the list of references says in each case which works were not available. For this article the public notes say that only the abstract, the list of references and the appendix were read. The entry should say so.

**F6. Provenance, lines 2305 and 2311, and line 274. Information.** The note on smooth data is public since 31 December 2026: `NOTE-SMOOTH-DATA.md`, "Infinitely differentiable data for the nonlinear Schrödinger equation on the circle: invariant tori of full dimension and an invariant measure on C^∞(T)", in the folder `source/hunt-2026-12-29/targets/p138` of https://github.com/paatai/bourgain-problems, with the reports `AUDIT-SMOOTH-DATA-A.md`, `-B.md`, `-C.md`. So "is not yet published" and "[the third of these reports is not yet final]" can be replaced. Proposal: a new entry [N8] for this note, cited in line 274 ("on the notes [N5], [N7] and [N8]") and in line 2305 ("The notes [N5], [N7] and [N8] are published together with the reports of their auditors."). If the open place in line 2313 on an independent proof is filled, the words "there is no independent second proof" in line 274 have to be changed at the same time.

**F7. Provenance, line 2307. Minor.** "The remark on the size of A\_0 … due to the sixth auditor": the bound A\_0 ≤ C(f)3^(-M) is also finding 7 of `AUDIT-NLS-CIRCLE-5.md`. Correct is "due to the fifth and the sixth auditor"; the short proof in Section 11 is the one of the sixth. The third audit of this version proposes the same change.

**F8. Section 11 (2), line 1612. Minor, wording.** "So (1.4) should be false for all small data with o(A^(1/2)) in place of 5A^(1/2)." Read literally, this says that the sharper estimate fails for every small datum. That is not meant, and it is wrong, for instance for plane waves, whose actions are constant. Line 265 says it correctly. Correction, with the words of line 265: "So (1.4) should **not be true** for all small data with o(A^(1/2)) in place of 5A^(1/2)."

**Optional remarks (no change needed)**

- O1. The Main Theorem is purely existential in ρ. Line 69 describes ρ; this is sufficient.
- O2. Kuksin, "Fifteen years of KAM for PDE" (2004), Problem 7.1, is quoted by Tong and Li [TL2] and in arXiv:2106.00499 for the problem of a slow decay of the actions. It could be mentioned in Comment 2 or in Section 12, as quoted there. I could not open the original.
- O3. Section 12 could mention arXiv:1801.03152 (Genovese, Lucà, Valeri) for the integrable derivative Schrödinger equation.
- O4. By (b) and Theorem 3 every invariant probability measure with a density ≤ K with respect to ρ\_A gives at most the mass K(A^(10^-6) + CA) to the complement of the tori. Line 269 says this only for measures with (a), (b).
- O5. Letters are overloaded: δ (Main Theorem, δ\_n, and δ = 4A^(1/2) in 15.5), s (exponent and sequence), n (mode and generation), M (M, M\_0, M\_∞, M\_n, M(w)). Every use is declared, and I found no place where this leads to an error.
- O6. Line 2102, the explanation after Lemma 15.1: the large part of AΨ is about ½L'(log w\_1)·W(w\_1)/w\_1² times the large part of D, not W(w\_1)/w\_1² times. For L(t) = Mt the difference is the factor M/2. The lemma itself contains the factor M(w\_1) and is right.

**The two other audits of this version.** I opened their working notes only after my own pass. They contain no gap either. I checked the changes which they propose: all are right, and all concern only the wording.

- One of them is a point which I had passed over in my control reading: Remark (3) in Section 3.7, line 571. The words "the corresponding statement is false" do not follow from [TL2, Theorem 1.1] for the data (1.2). The tube in that theorem has the relative half-width 3/10, and the quotients |u\_n(0)|²/(A\<n>^(-M)) of the data (1.2) fill the interval [1/2, 1], which is too wide for every such tube (1.3/0.7 \< 2). They do follow for data with quotients in [3/5, 1]. The text proposed by the second audit is right. Nothing in the paper depends on this remark.
- The corrections of the three audits fit together. In line 37 my text contains the change of the third audit, in line 2279 the text of the second audit contains the change of the third one.

---

## 2. Verdict for every numbered statement, and the dependence of the constants

No constant is used before it is chosen. The order of the choices in line 2301 is the one of the proof. No constant depends on the number N of the Galerkin system, on the angles, on the box, or on the sequence (s\_n), except where the table says so.

"Control" marks statements outside my part.

| Statement | Line | Verdict | Constants depend on |
|---|---|---|---|
| Main Theorem | 60 | VALID | ρ and μ: f, δ |
| Theorem 1 | 83 | VALID | A\_0(f, M) |
| Corollary | 106 | VALID | l\_0(ζ), random |
| Theorem 2 | 116 | VALID | A\_1(f, M) |
| Theorem 3 | 167 | VALID | A\_1(f, C\_\*, α\_\*); l\_0 random |
| Theorem 4 (a) to (d) | 179 | VALID | r\_0(f), A\_2(f, C\_\*, α\_\*) |
| Comments (1) to (10) in 1.4 | 207–227 | VALID | in (7): A\_1, A\_2 depend on f and L |
| Lemma 2.1 | 302 | VALID | C(f) |
| Lemma 2.2 | 323 | VALID | none |
| Lemma 3.1 (control) | 351 | VALID | C\_2(C\_1) |
| Lemmas 3.2, 3.3, 3.4 (control) | 379, 407, 415 | VALID | absolute |
| Proposition 3.5 (control) | 441 | VALID | ε\_1, C, c: number p of the sweeps |
| Lemma 3.6 (control) | 495 | VALID | p, M' |
| (3.7) (control) | 528 | VALID | C\_0(f), ρ\_0(f), c'(f, M') |
| (a'), (b'), Remarks (1), (2) in 3.7 (control) | 533–569 | VALID | exponent e; (1) rests on the note [N6] and says so |
| Remark (3) in 3.7 (control) | 571 | VALID WITH MINOR FIXES (end of Section 1) | none |
| Lemmas 4.1 to 4.5 (control) | 643–718 | VALID | absolute |
| Lemma 4.6 (control) | 763 | VALID | C'(C\_R); the explicit form (14.9) is also right |
| Lemma 5.1 (control) | 863 | VALID | m\_\*(f, M) |
| Lemma 5.2 (control) | 886 | VALID | q |
| Lemma 5.3 (control) | 906 | VALID | M; new form in 14.3: absolute constant times (M\_n/δ)^(s M\_n) |
| Lemmas 5.4, 5.5 (control) | 944, 955 | VALID | f; m\_\*(f, M) |
| Proposition 6.1, Lemmas 6.2, 6.3 (control) | 1035, 1043, 1083 | VALID | m\_\*(f, M) |
| Lemmas 7.1, 7.2 (control) | 1218, 1250 | VALID | factor 16/\|b\|; m\_\*(f, M) |
| Lemma 8.1, Proposition 8.2, Lemma 8.3 (control) | 1272, 1344, 1363 | VALID | m\_\*(f, M) |
| Lemmas 9.1 to 9.4, 9.6 (control) | 1384–1449, 1502 | VALID | m\_\*(f, M) |
| Proposition 9.5 (control) | 1468 | VALID | ε\_j(L) in (c): f, M, A, j; in Sections 13, 14 also the sequence s and the function L |
| Lemmas 10.1, 10.2 (control) | 1523, 1556 | VALID | A\_\*(f, M); n\_ι(f, M, A, ι) |
| Bound A\_0 ≤ C(f)3^(-M), Section 11 (5) | 1618–1626 | VALID | C(f) |
| Lemma 13.1, (R), Lemma 13.2 (control) | 1709, 1724, 1736 | VALID | A\_\*(f, M) |
| Remarks (1), (2) at the end of Section 13 (control) | 1794–1796 | VALID | in (2): c\_1, c\_2 |
| Lemma 14.1 (a), (b), (c) | 1830 | VALID | m\_\*(f, C\_\*, α\_\*) |
| (R') | 1860 | VALID | A\_\*(f, C\_\*, α\_\*) |
| Lemma 14.2 | 1866 | VALID | A\_\*(f, C\_\*, α\_\*) |
| Lemma 14.3 | 1872 | VALID | C(C\_\*, α\_\*) |
| Statements (1), (2), (3) in 14.4 | 1994–1998 | VALID | (2): also c\_1, c\_2; (3): also t\_0 |
| Lemma 15.1 | 2074 | VALID | only the factor r·M(w\_1) |
| Proposition 15.2 | 2112 | VALID | A\_3(f, C\_\*, α\_\*) |
| Lemma 15.3 | 2193 | VALID | none |
| Theorem 4 for a small slope at the beginning, 15.7 | 2240 | VALID | A\_2 depends also on t\_0 |

---

## 3. Record of the check, in ten groups (a) to (j)

### The interface (U1) to (U4), lines 2032 to 2061

| Fact | Proved in | Quoted exactly? |
|---|---|---|
| (U1) mixture, (13.4), (14.6) | Section 13.1, Lemma 13.1; Section 14.2 | yes |
| (U2) Ξ as a composition of real flows, groups, (15.4), flows stay in D^(6) | proof of Proposition 3.5 (part (1) with the weight 1), Section 3.5, Lemma 14.2 | yes |
| (U3) torus, changes of J\_j^(n) and I\_j, no change for \<j> > Y\_n, u^a ≤ a\_j/50 | (6.1), Lemma 9.1 (a), Proposition 9.5 (a), Section 5.4 | yes |
| (U4) probability ≥ 1 - A^0.0015 for every N | Lemma 10.2, Section 14.3 | yes |

### (a) Lemma 15.1 and the sum (15.11): right

*The lemma.* G(x) = W(x^(1/2)) satisfies G'(w²) = L'(log w)W(w)/(2w²). Since L' ≥ 2, W(w)/w² is nondecreasing. So with σ = W(w\_1)/w\_1² we have G' ≤ M(w\_1)σ/2 on [0, w\_1²] and W(w\_i) ≤ w\_i²σ.

- *Different signs of the two largest letters.* |c\_1² - c\_2²| ≤ |D| + (l-2)w\_3². Hence A|Ψ| ≤ σ[M(|D| + (l-2)w\_3²)/2 + (l-2)w\_3²] ≤ (M/2 + 1)(l-1)σw\_3²|D|.
- *Equal signs.* w\_1² + w\_2² ≤ |D| + (l-2)w\_3² + 1, where the 1 is needed only for c\_2 = 0. Hence A|Ψ| ≤ 2(l-1)σw\_3²|D|.
- *The integer D.* |D| ≥ 1 is used to absorb the terms without D. For a non-integer divisor close to 0 the lemma would be false. Terms with D = 0 are never removed by the first transformation, so they do not occur in (15.10).
- *Small w, repeated letters.* w\_3 = 1 is allowed (c\_3 = 0 or ±1); G is constant on [0,1], so G(0) = W(\<0>). A letter may occur several times. Only pairs of conjugate letters are cancelled, and these contribute neither to D nor to Ψ. That c\_1 ≠ 0 is proved.
- *Constant.* (M/2 + 1)(l-1) ≤ rM and 2(l-1) ≤ rM, because M ≥ 2 and l ≤ r.

*The sum.* I recomputed all powers.

- A: the factor 1/A and three letters give A^(1/2 - 3ε/2), each further letter gives A^((1-ε)/2). So r = 4 gives A^(1-2ε), and r ≥ 5 is smaller by C^r A^((r-4)(1-ε)/2).
- w\_1: -2 + 1/20 + 1/20 + 1/10 = -9/5, summable. Here w\_2^(1/20) ≤ w\_1^(1/20) and M(w\_1) ≤ Cw\_1^(1/10).
- w\_3: 2 + 1/20 + M\_0/8 - M\_0/2 ≤ 3 - 3M\_0/8, summable.
- Other letters: M\_0/8 + 1/20 - M\_0/2 \< -1, summable.
- Lemma 14.3 is applied with n = c\_1, c = c\_2 and o\_i = c\_3, …, c\_l. Its assumptions hold, since |c\_1| ≤ sum\_{i≥2}|c\_i| and |c\_i| ≤ |c\_2| for i ≥ 3.
- Counting: at most r³ choices of the places; c\_1, c\_3 and the r-3 other letters are free, the sign of c\_2 is free, and its mode is determined by the momentum. Every tuple is counted at least once.

So (15.11) ≤ CA^(1-2ε) ≤ A^(1/2).

### (b) Section 15.4: what is claimed for the quadratic form

- For the infinite sum nothing is claimed. It is infinite almost surely. Proposition 15.2 is a statement on the Galerkin systems: for every N, outside a set of ρ\_N-measure ≤ 2A^(ε/2), |E\_N(S\_t u) - E\_N(u)| ≤ 4A^(1/2) for **all** t. The bound is uniform in N.
- The bound for all times comes neither from a conservation law nor from an estimate of the growth. It comes from the torus: the whole orbit lies in K(T^(Z\_N)), and (15.8) holds at every point of the torus. The exact conservation of mass and energy is used only for the bound (15.1) in H^1.
- (i) *The iteration.* The action of the mode j is changed only from the generation ν(j) = min{n : \<j> ≤ Y\_n} on. So its relative change is at most 2^(-0.7m\_ν(j)) ≤ 2^(-0.6m\_0)\<j>^(-10), and sum\_j |I\_j(θ) - v\_j|/ā\_j ≤ CA^(0.6-ε). It is essential that the high modes enter late.
- (ii) *The first transformation* Ξ enters through E\_N(Ξ(X;m)) - E\_N(X) = sum\_l ∫\_0^1 {E\_N, F\_(l)} dt. This is exact: Ξ is a composition of flows, not a truncated series. All flows stay in D^(6), the F\_(l) are real, and m is a parameter. E\_N does not depend on the common phase, so the factor e^(-i a\_1(θ)) in (15.5) plays no role.
- The indices l are divided into 1+4q groups with disjoint sets S\_(l). So the sum over l costs only the factor 1+4q, although the number of the l depends on N.
- The remark in line 2120 is right: without the cancellation the sum diverges logarithmically (also seen numerically, Section 6).

### (c) Section 15.5: the measures ν\_N and the limit

- b\_N is an infimum of continuous functions, hence upper semicontinuous and Borel. G\_N is closed, because it is defined by suprema of continuous functions. Both are invariant.
- ν\_N has the density Z\_N^(-1) 1\_{G\_N} e^(-b\_N) with respect to the Lebesgue measure. The Hamiltonian vector field has divergence 0, the flow exists for all times and all data by conservation of the mass, and the density is constant on the orbits. So ν\_N is exactly invariant.
- 1\_{G\_N} ≤ g\_N ≤ e^(2δ)1\_{G\_N} with 2δ = 8A^(1/2): on G\_N the number E\_N(u) - b\_N(u) is at most the oscillation along the orbit, and this is ≤ 2·4A^(1/2).
- ρ\_N(G\_N) ≥ 1 - 2A^(ε/2) - CA uniformly in N (Chebyshev for ||u||\_{H^1} > r\_0/4, and (15.1)).
- *Limit.* g\_{N\_l}∘Π\_{N\_l} converges weakly-\* in L^∞(ρ); L^1(ρ) is separable. The convergence of the flows (15.2) is used only for initial values in the ball B, for fixed t, in H^1. It gives the convergence of 1\_B ψ(S\_t^N Π\_N u) in L^1(ρ), and the product of a strong limit in L^1 with a weak-\* limit in L^∞ passes to the limit. Uniformity in u or for t → ∞ is not needed, because the bound for all times is already contained in g\_N.
- In the proof of Lemma 15.3 B may be replaced by the whole space: g\_N(Π\_N u) ≠ 0 implies ||Π\_N u||\_{H^1} ≤ r\_0/2, and the ρ-measure of {||u|| ≥ r\_0, ||Π\_N u|| ≤ r\_0/2} tends to 0.
- g = 0 almost everywhere outside {||u||\_{H^1} ≤ r\_0/2}. No mass is lost: κ = ∫g dρ ≥ 1 - 3A^(ε/2), and μ = κ^(-1)gρ is a probability measure.
- Density ≤ e^(8A^(1/2))/(1 - 3A^(ε/2)) ≤ 1 + 4A^(ε/2) ≤ 1 + A^(10^-7) for small A, since ε/2 = 5·10^(-6) > 10^(-7).

### (d) Section 15.6: parts (c) and (d) of Theorem 4

- It is not claimed that the first measure μ gives full measure to the tori. The paper restricts μ to the set Y of the tori and normalises. This is allowed, because Y is invariant and μ(Y) ≥ 1 - 2A^(10^-6). The words "μ\_A can be chosen such that" say exactly this.
- *Measurability.* Y is the projection of a Borel set in a product of Polish spaces. The injectivity of K is a countable intersection of open conditions, because {θ ≠ θ'} is a countable union of compact sets. So Y is analytic and universally measurable.
- *Invariance.* If φ = K(θ), then S\_tφ = K(θ + tω̂) is on the same torus.
- *The torus lies in X.* It meets the open set B, because the orbit of φ does. Every orbit on it is dense, so every orbit meets B.
- *Ergodic components.* k·ω̂ ≠ 0 for all characters k ≠ 0 gives unique ergodicity of the translation flow on T^Z. K is a homeomorphism onto its image. So the image m\_φ of the Haar measure is the only invariant probability measure on the torus. The map φ → m\_φ is measurable as a limit of time averages, and μ\_\* = ∫ m\_φ dμ\_\*(φ) follows by dominated convergence.
- *Continuity into C^∞.* For M\_∞ = ∞ this is continuity into every H^σ (end of Section 14.3).
- *Part (d)* follows from |μ - ρ| ≤ τ, the invariance of μ, and the same estimate for the complement. The error is 2τ + CA. It is uniform in t, because only the invariance of μ is used.

### (e) Sections 14.4 and 15.7: weights with a small slope at the beginning

Right. L̃ is convex, because L' ≥ M\_0 for t ≥ t\_0, and L - L̃ is bounded. So b\_n/ā\_n lies between two positive constants which depend on C\_\*, α\_\*, t\_0. In 15.7 three properties of W change only by constants: W(w')/w'² ≤ CW(w)/w² for w' ≤ w, W(w) ≥ cw^(M\_0), and Lemma 14.3. In part (i) only the quotients a\_n/b\_n = s\_n occur.

### (f) Section 14

- (14.1) to (14.10), Lemma 14.1 (a), (b), (c), Lemma 14.2, Lemma 14.3 and the new form of Lemma 5.3: re-derived, right.
- \*Lemma 14.3 for α\_\* = 1.\* The claim that it is false is right. For L'(t) = C\_\*(1+t), o\_1 = o\_2 = c, n = 3c, r = 4, the logarithm of the left side divided by log c tends to (C\_\* log 3)/2 ≈ 0.549C\_\* ≥ 0.549M\_0. On the right side the corresponding number is M\_0/4. So no constant C is possible.
- *Uniformity of A\_1 in L.* Every condition "m\_0 large" is formulated with f, C\_\*, α\_\* only: (14.4) gives a lower bound for 2^(Γ(x)), and M\_n ≤ C\_\*(1+m\_n)^(α\_\*). Right.
- *Changed proofs.* Lemmas 7.1 and 7.2 use of the variances only the set A\_n = {\<j> \< w\_n}, (6.8), and in case (β) Lemma 14.1 (c). Lemma 8.1 uses (13.6) and the definition of the close modes; with 0.98999 I get E\_1 ≤ -1.96503x + 2 and E\_2 ≤ -1.75383x + 3. Lemma 10.1 uses the numbers t\_n = A^(1/3)τ\_n and the second property in (13.4); both do not contain ā\_n.
- *My own list of the places where the power law is used* is in Section 5 below. It agrees with Section 14.3; nothing is missing.

### (g) The Main Theorem and its description

- It follows from Theorem 4: take L as in Example (2) or (3), A ≤ A\_2 with A^(10^-7) ≤ δ, and the measure of part (c), which has also the properties (a), (b).
- The support of ρ is the whole space C^∞(T); the proof in line 165 is right. The support of μ is not the whole space, and Comment 5 says so.
- Comments (3) to (6) are right. In (4): a single torus has the ρ\_A-measure 0, because the mass is constant on it and has a continuous distribution. In (6): the law of large numbers is applied to the independent variables |γ\_n|².
- *"In this sense … a positive answer".* I consider this fair. Bourgain asks for an invariant measure on smooth functions and mentions measures on KAM tori as known; Kuksin excludes trivial invariant sets. The paper says openly that μ is an integral of measures on tori and that only small data are covered, and it explains why absolute continuity with respect to a Gaussian measure is more than a measure on one torus. One may still object that Bourgain had a measure in mind which does not come from tori; the text admits this limitation (lines 71, 269, 1641).
- Non-integrability of the equation for deg f ≥ 2 is not proved. Line 52 says "it is generally believed", which is correct.

### (h) Sections 11 and 12

- All limitations which I can think of are named: typical data only, extremely small A, very large M, use of the momentum, no Dirichlet conditions, no T^d, no stability, no Gevrey data, the support of μ, uniqueness, no independent proof.
- *Bound for A\_0.* The proof is right. With w = e^(9it)u\_3 and P = u\_1(0)² ū\_{-1}(0) the only product without a mode |n| ≥ 2 is u\_1² ū\_{-1}. So w runs, up to the error, through a circle of the radius ϱ = |b||P|/8 with a centre c. With probability 1/2 we have |c| ≥ max(|u\_3(0)|, ϱ), and (1.4) gives A ≤ C3^(-M)/b². If 2^(-M/2) is not small in comparison with |b|/C(f), then M is bounded in terms of f, and the claim is trivial.
- The resonance k = 2e\_2 + e\_{-1} - 2e\_0 - e\_3 and the Dirichlet example (1 + 64 = 16 + 49, 1+1+1+8 = 4+7) are right. The quintic term gives the coefficient 3f\_2 ≠ 0. The last conclusion in this item is worded ambiguously (F8).
- Section 11 (8), regularity in time: right.
- Literature: Section 7 below. The sentences on novelty are cautious ("We have not found in the literature …", "Our search was short") and not too strong.

### (i) Attempts to refute the Main Theorem

I found no obstruction; see Section 6.

### (j) Form

- The author line and the PDF metadata are exactly "Curated by Paata Ivanisvili". There is no affiliation, address or e-mail.
- The abstract and the Provenance say that the proofs were generated using Grok Bot using Grok Build, are unrefereed, and have not been checked by a human.
- Only public folders of the repository occur.
- The introduction claims nothing that is not proved. In the abstract F1 has to be corrected.
- I compiled the given .tex (pdflatex, three runs). The text of the given PDF is identical to the text of this compilation. The file with the corrections of all three audits also compiles.

---

## 4. Second derivations of the two critical steps

### 4.1 The cancellation (Lemma 15.1 and (15.10)), by convexity

Let G(x) = W(x^(1/2)) for x ≥ 1 and G = 1 on [0,1]. For x > 1 we have G'(x) = ½L'(½log x)·G(x)/x. The functions L' and G(x)/x are nondecreasing (L' ≥ 2), so **G is convex** on [0,∞). Let c\_1, …, c\_l be the letters of the reduced monomial, ordered by size, with the signs ς\_i. Let D = sum ς\_i c\_i² ≠ 0, AΨ = sum ς\_i G(c\_i²), σ = W(w\_1)/w\_1².

*Opposite signs of c\_1, c\_2.* By convexity 0 ≤ G(c\_1²) - G(c\_2²) ≤ G'(c\_1²)(c\_1² - c\_2²) with the left derivative. Moreover c\_1² - c\_2² = ±(D - sum\_{i≥3} ς\_i c\_i²) ≤ |D| + (l-2)w\_3². The other letters contribute at most (l-2)w\_3²σ. With G'(c\_1²) ≤ ½M(w\_1)σ, |D| ≥ 1 and w\_3 ≥ 1 we get A|Ψ| ≤ (½M(w\_1) + 1)(l-1)σw\_3²|D|.

*Equal signs.* The trivial bound is A|Ψ| ≤ lW(w\_1) = lσw\_1².

- If (l-2)w\_3² ≤ ½(c\_1² + c\_2²), then |D| ≥ ½c\_1², and A|Ψ| ≤ 2lσ|D|.
- Otherwise w\_3² ≥ w\_1²/(2(l-2)), and A|Ψ| ≤ 2l²σw\_3² ≤ 2l²σw\_3²|D|.

This is (15.7) with r² in place of r. It is sufficient for (15.11), since every power of r is absorbed by C^r.

*The leading term explicitly.* Let r = 4 and k = e\_n - e\_{n'} + e\_a - e\_{a'}. The momentum gives a' - a = n - n' = p, and D = 2p(n - a'). Take W(w) = w^M, fix a, a' and let n → ∞. Then Ψ/D = (M/2A)n^(M-2)(1 + o(1)). Up to a factor A^(-2ε)n^(1/10) the product of the four variables is of the order A²/W(n) = A²n^(-M). So the sum over n is O(A^(1-2ε)) times sum\_n n^(-2+1/10), which is finite. This agrees with (15.11). Without the cancellation Ψ/D would be of the order n^(M-1)/A, and the sum over 1/n diverges.

*Interpretation.* E\_N∘Ξ^(-1) is a modified energy. On the tori it is equal to sum\_j v\_j/ā\_j up to CA^(0.6-ε) by part (i), and it differs from E\_N by at most CA^(1-2ε). So the oscillation of E\_N is even O(A^(0.6-ε)); the paper needs and claims only 4A^(1/2).

### 4.2 The passage to the limit, without the functions b\_N

Let G\_N be the closed invariant set of Section 15.5. For bounded continuous ψ ≥ 0 Liouville's theorem and the invariance of G\_N give for all t

∫ 1\_{G\_N} (ψ∘S\_t^N) dρ\_N = ∫ 1\_{G\_N} ψ exp(E\_N - E\_N∘S\_{-t}^N) dρ\_N ≤ e^(2δ) ∫ ψ dρ\_N.

Let 1\_{G\_N}∘Π\_N → γ weakly-\* in L^∞(ρ) along a subsequence. Then 0 ≤ γ ≤ 1, ∫γ dρ ≥ 1 - 3A^(ε/2), and γ = 0 almost everywhere outside {||u||\_{H^1} ≤ r\_0/2}. By (15.2), as in Lemma 15.3, λ\_t := (S\_t)\_\*(γρ) ≤ e^(2δ)ρ for every t. So λ\_t = h\_tρ with 0 ≤ h\_t ≤ e^(2δ). The time averages h^T = T^(-1)∫\_0^T h\_t dt belong to the set {0 ≤ h ≤ e^(2δ)}, which is compact and metrizable in the weak-\* topology. Let h^∞ be a limit point for T → ∞. It vanishes outside X, because every λ\_t is carried by X. For bounded continuous ψ the function 1\_X·(ψ∘S\_τ) belongs to L^1(ρ), so

∫ (ψ∘S\_τ)h^∞ dρ = lim T^(-1)∫\_0^T ∫ ψ(S\_{t+τ}u)γ(u) dρ(u) dt = ∫ ψh^∞ dρ.

So h^∞ρ is invariant, its density is ≤ e^(2δ), and its mass is ∫γ dρ ≥ 1 - 3A^(ε/2). After normalisation this is Theorem 4 (a), (b) with the same numbers. The only input is again Proposition 15.2 and (15.2).

---

## 5. My own list of the places where the power law a\_n = A\<n>^(-M) is used

I made this list from the text of Sections 2 to 10 and 13, and then compared it with Section 14.3.

1. *Only an upper bound for a\_n:* (5.3), (5.5), (5.8), (5.11), the size of the mass m(v), sum\_i b\_{n+1,i} in Lemma 6.3 (a), Lemma 6.2, Lemma 8.3, the sum of u\_l over S\_n in Lemma 9.1, Lemma 9.3, the sums in 10.3. Treated by M\_0 in place of M.
2. *A lower bound for a\_n (no faster decay):* (6.8); case (β) of Lemma 7.1; w\_n → ∞, i.e. every mode becomes active (9.2, and n\_ι in 10.2). Treated by Lemma 14.1 (b), (c).
3. *Growth of K\_n:* δ\_nK\_{n+1} ≥ m\_{n+1} in Proposition 8.2; Lemma 9.6. Treated by Lemma 14.1 (a).
4. *Quotients a\_j/a\_{j'} of comparable modes:* Lemma 5.3; Lemma 3.6 and Lemma 13.2; Proposition 9.5 (b), (c); Lemma 10.1. Treated by the new form of Lemma 5.3 and by Lemmas 14.2, 14.3.
5. *Monotonicity of a\_n in |n|:* the comparison of the units in 6.5 and 9.1. Treated by (13.7).
6. *Size of the actions of inactive modes:* Lemma 5.5 (a), (b), Lemma 8.1. Treated by (13.6), with 0.98999 in place of 0.99.
7. *The set A\_n is a symmetric interval of modes:* case (γ) of Lemma 7.1. A\_n is defined with ā\_j, which is monotone.

Every item is treated in Section 14.3. Sections 2, 3 and 4 do not contain a\_n.

---

## 6. Attempts to refute the theorems; numerical experiments

**Arguments (heuristic; they only show that the theorem survives the obvious tests)**

- *Conserved quantities.* Mass, momentum and energy prevent ergodicity, but not an invariant density close to 1. Comment 4 says that μ is not ergodic.
- *First order.* The first correction of E\_N is O(A) with a convergent sum over the modes; this is Section 4.1.
- *Exact resonances.* D(k) = 0 with k ≠ 0 needs at least six letters. A resonant term can move actions by a relative amount A^(1/2) in a pendulum zone. The dangerous case are resonances which couple two high modes to lower ones, for instance k = e\_n - e\_{n+1} + e\_c + e\_{1-c} - 2e\_0 with n = c(c-1). The term is of the size Aā\_c relative to ā\_n, with c ≈ n^(1/2). Its divisor is moved by the action of the mode 0; here it is about 2bI\_0, so it is not small. With further low letters it can be small, but a divisor below χ has a probability of the order χ/A, and only χ of about the size Aā\_c is dangerous. This is summable in c. It is the scheme of the paper: the precision is tied to the largest action.
- *Plane waves, two-mode solutions, trigonometric polynomials, single tori* are null sets for ρ. Small plane waves with the amplitude a are linearly stable on T also in the focusing case, because k²(k² + 2|a|²f'(|a|²)) > 0 for all integers k ≠ 0 and small a. Large plane waves are not in X.
- *Forced response.* Low modes force the high modes. For variances which decrease much faster than A^|n| closeness to a Gaussian measure would be impossible. This agrees with A\_1 ≤ C exp(-L(log 3)), and it is no contradiction for the variances considered.
- *Growth of Sobolev norms.* I know of no theorem on growth for typical small data on T. The known constructions concern special data or T^d, d ≥ 2.
- *Wave turbulence.* Kinetic theory predicts a transfer of energy for random data, but in a limit in which the torus becomes large. For a fixed torus and A → 0 it does not contradict the theorem.

**Numerical experiments (evidence, not proof; the programs and their outputs are in `checks/paper-1/`)**

- *Lemma 15.1:* 374,837 random reduced monomials of degree 4, 6, 8 for three families of convex L. The largest quotient of the left and the right side of (15.7) was 0.19.
- *Lemma 14.3:* worst configurations for log c up to 10^8, with M\_0 = 10. For α\_\* = 0, 0.5, 0.8, and for α\_\* = 0.9 with C\_\* = 10, the necessary constant is bounded. For α\_\* = 0.9 and C\_\* = 40 it still increases at the end of the range; the maximum is expected near log c ≈ 10^9. For α\_\* = 1 it grows linearly in log c, as the paper says.
- *Sum (15.11) for r = 4*, without the factor A, for N = 8, 16, …, 512 and the weights \<n>^4. With the cancellation: 115.8, 135.7, 146.0, 151.2, 153.7, 155.0, 155.6, which converges. Without it: 177, 232, 282, 329, 375, 421, 467, which grows like log N. For the weights W = exp(4((1+t)^(3/2) - 1)/1.5), t = log\<n>: from 168 to 222.6 with the cancellation, from 213 to 469 without it.
- *Dynamics:* Galerkin systems of the cubic-quintic equation, Gaussian data, 6 samples in each case; T = 2·10^5, 2·10^4, 2·10^3 for N = 8, 16, 32. The variances are far from those of the theorem. Only the mechanism is tested.

| Variances | N | A | Oscillation of E\_N on [0,T] | 8A^(1/2) |
|---|---|---|---|---|
| A\<n>^(-4) | 8 | 10^-3 | 0.016–0.098 | 0.253 |
| A\<n>^(-4) | 16 | 10^-3 | 0.008–0.068 | 0.253 |
| A\<n>^(-4) | 32 | 10^-3 | 0.002–0.029 | 0.253 |
| A\<n>^(-4) | 8 | 10^-4 | 0.0015–0.0073 | 0.080 |
| A\<n>^(-4) | 16 | 10^-4 | 0.0005–0.0051 | 0.080 |
| A\<n>^(-4) | 32 | 10^-4 | 0.0001–0.0028 | 0.080 |
| A/W, defocusing | 8 | 10^-3 | 0.022–0.128 | 0.253 |
| A/W, defocusing | 16 | 10^-3 | 0.012–0.094 | 0.253 |
| A/W, defocusing | 32 | 10^-3 | 0.002–0.041 | 0.253 |
| A/W, defocusing | 16 | 10^-4 | 0.0008–0.0071 | 0.080 |
| A/W, focusing | 8 | 10^-3 | 0.022–0.123 | 0.253 |
| A/W, focusing | 16 | 10^-3 | 0.011–0.089 | 0.253 |
| A/W, focusing | 32 | 10^-3 | 0.002–0.039 | 0.253 |

The oscillation is about proportional to A and does not grow with N. From T/10 to T it grows by a factor between 1.0 and 1.8. The sum of the oscillations of the single terms is 2 to 8 times larger.

---

## 7. Literature

**Quotations compared with the source, all exact:** Bourgain 1997 (end of the introduction), 1998 (pp. 15, 20), 2002 (Section 11), 1996 (pp. 202, 214–215, with the remark on the misprint); Kuksin 1998 (Section 2.1 and p. 823); Bernier and Procesi (pp. 2, 4, 7, 9, 11, 12, 14, Theorem 2.4, Corollary 2.5); Sy 2018 (p. 2); Sy and Yu (Remark 1.7); Wang (abstract).

**Statements compared with the source, all as reported:**

- at the place cited: [GLT] Theorem 1.1, [OT] after Theorem 1.2, [La] Theorem 1.8, [CGP] Theorem 2.6, [BC] Theorem 2.21, [WY] Table 1, [BCGP] Theorem 2.3, [TL2] Theorem 1.1 (the theorem itself; for the conclusion in line 571 see the end of Section 1), [Wu] (1.2)–(1.4), [ToV] Theorem 1.1;
- authors' versions: [Ba97], [Ba99], [KS04];
- only the abstract, the summary or the beginning: [BFG], [BG], [BGR], [DFP], [Hu], [Kn1], [Kn2], [Kn3], [OST], [Po99], [PTV], [Sy19], [TL1], [Tz].

The bibliographic data of about 20 entries were confirmed with Crossref.

**Not opened, because I could reach no open copy:** [CLZZ], [KS12], [LRS], [Zh], [TV], [DTV], [GK], [KP], [Bo94], [Bo00], [Bo04], [Bo05]. Except for [CLZZ] and [Bo04] (F4, F5) the paper itself says that it quotes them after other texts.

**New search (31 December 2026):** about 31 searches in arXiv and on the web for invariant measures on smooth functions for non-integrable Schrödinger equations, 2023 to 2026. I found no competing result. The nearest hits concern integrable equations (arXiv:2305.14565 on KdV and mKdV, arXiv:1801.03152 on the derivative equation) or rough data (arXiv:2502.02162). That I found nothing is no proof of novelty; the paper is equally careful.

---

## 8. Comparison with the public notes and audits (after my own opinion was fixed)

- I read `NOTE-SMOOTH-DATA.md`, `AUDIT-SMOOTH-DATA-A/B/C.md`, `AUDIT-INVARIANT-MEASURE-A/B.md` and `AUDIT-NLS-CIRCLE-1.md` to `-6.md`. Their verdicts are VALID or VALID WITH MINOR FIXES. Their corrections are carried out in the paper.
- Lemma 15.1 is Lemma A of `AUDIT-INVARIANT-MEASURE-A.md`, generalised to convex L. The measures ν\_N are those of `AUDIT-INVARIANT-MEASURE-B.md`. The new proofs of Lemmas 7.1, 7.2, 8.1, 10.1 come from the audits 3, 4, 5, as the Provenance says (one exception for A\_0: F7).
- I disagree with no finding of these reports.

---

## 9. Is the paper readable?

Yes, for an expert who accepts the length. The interface (U1) to (U4), the order of the choices (line 2301), Appendix A and the overview in Section 1.5 help a lot. An expert can check Section 15 alone, if (U1) to (U4) are accepted. I would delete nothing.

The heaviest feature is that the changes for general variances are given twice, in Sections 13.3 and 14.3. A later version could write Sections 5 to 10 from the beginning for a\_j = s\_jā\_j with a general function L; then both lists disappear. This is a suggestion, not a condition.

---

## 10. What I did not check

- The works named as not opened in Section 7, and the note [N6], on which only Remark (1) in Section 3.7 rests.
- Sections 3 to 10 and 13 only as a control: one complete derivation and one further complete reading.
- The statements of the Provenance on who found what, and with which tools the proofs were generated: I compared them with the public notes and reports where these exist; the rest I cannot check.
- I did not try to improve any constant, and I made no formal verification.
- The paper says that there is no independent second proof of its theorems. My second derivations do not replace one: they concern single steps and use (U1) to (U4).
