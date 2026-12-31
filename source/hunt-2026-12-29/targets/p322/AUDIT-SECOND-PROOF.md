*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `SECOND-PROOF.md`, the whole text. Its corrections C1 to C5 are carried out in `SECOND-PROOF.md`, T1 and T2 on the sheets of P322 and P319 and K1 in `checks/second-proof-check1b.py`. The programs are in `checks/second-proof-audit`. sha256 of the original report: 1d6b6b009b1ba2cc34ab2de96dbd279b3aa4a52898d8c0d1f710cd57fa0dfcb4.*

# P322 and P319, second proof: outside audit 1

*Report of an outside auditor (an AI agent), 31 December 2026. No human has checked this report.*

**Object.** `SECOND-PROOF.md`, 45408 bytes, sha256 `bba40783132d3b702127c908045444a99281f749ffe8b33d57222534278fd512` (checked; identical with the file in the public repository), together with the sheets of P322 (`problem.tex`, sha256 `6ec3867e064b2591f932f5c6cb7e4a8a33b4288493fbd67b4cb945b78685dba3`) and P319 (`problem.tex`, sha256 `977c47b0df24f29d800692dc142c0af95b7552a2104fa94a9bb4f584d2d6bd3e`).

**Result: VALID, given the theorem (G).** I re-derived every lemma, the proposition, the corollary and both theorems line by line. I found no error, no gap and no hidden assumption in any proof. Theorem 1 holds as stated: every box, every interval of length less than 1/2 (exponentially small ones and intervals longer than 1/|Ω| included), band edges included, constant depending on λ only. Theorem 2 holds as stated for |E\_0| \< 2+|λ|. The input (G) is quoted correctly. The five corrections of the text in Section 8 are editorial; none of them is needed for a proof.

**Two sentences on the sheets go beyond this text.** (i) Sheet P322: "For |λ| ≥ 0.109 the bound is false". The text proves only that (G) fails there. (ii) Sheet P319: the theorem is stated for every real E\_0, the text treats |E\_0| \< 2+|λ|. Both sentences are true. Section 7 contains complete short proofs of both, independent of the paper. Section 8 contains corrections of the two sheets.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| Section 1 (1.1–1.4, formulas (1.1)–(1.3)) | VALID |
| Lemma 1 (contraction, (2.1), (2.2)) | VALID |
| Lemma 2 (phases) | VALID |
| Lemma 3 (two eigenvalues) | VALID |
| Lemma 4 (distortion) | VALID |
| Lemma 5 (any site), with (4.1), (4.2) | VALID |
| Lemma 6 (sites far from the ends) | VALID |
| Corollary 7 | VALID |
| Proposition 8 (first passage) | VALID |
| Theorem 1, with (6.1) | VALID |
| Remark on the edges after Theorem 1 | VALID WITH MINOR FIXES (one wrong word, C1) |
| Theorem 2(a): 7.1 and 7.2 | VALID |
| Theorem 2(b): 8.1, 8.2, 8.3 | VALID |
| Side claims in Section 9 | VALID |
| **The text as a whole** | **VALID** (given (G)) |

## 2. What I did

* Two complete readings, with a derivation of every displayed formula; the order of the constants was checked separately.
* A second derivation of the step that I consider the most critical one (Proposition 8), by a different method (Section 4).
* Exact symbolic checks of the algebra and random tests of every deterministic statement (Section 9).
* The three papers in the Credits were opened (arXiv versions named there) and the quotations compared.
* The paper on P183 was opened for the statement of (G). The first paper on P319/P322 was opened only after I had formed my opinion, for the comparison of the statements and of the methods. After that I also looked at the beginning of `THIRD-PROOF.md`, only to see which statements it covers. I did not open the audit reports or the note in the folder of the problem.

## 3. Line by line

**Section 1.** det A\_v = 1 and S A\_v S = A\_v^{-1}; S acts on the circle by θ → π/2 − θ, so ν\* = S\_\*ν is the stationary measure of the inverse matrices. (1.2) is Hölder's inequality with the L⁴ norm. In (1.2) and in "arc of length πρ" values ρ > 1 occur only where the bound is trivial. (1.3) needs only that N is Lipschitz.

**Lemma 1.** *Step 1.* With g\_v the density of (A\_v^{-1})\_\*ν one has log g\_v(θ) = log f(A\_vθ) − 2 log|A\_v e\_θ|. The mean over v of ∫ log f(A\_vθ) dν is ∫ log f dν by stationarity, and this is finite because f is in L². So the terms with log f cancel and −2γ = ½ Σ\_v ∫ log(g\_v/f) dν ≤ 0. (f(A\_vθ) > 0 for ν-almost every θ, because (A\_v)\_\*ν ≤ 2ν.) Equality gives g\_v = f almost everywhere, so ν is invariant under the parabolic matrix (2.3), whose only fixed direction is 0; Poincaré recurrence and "no atoms" give the contradiction. *Step 2* is unique ergodicity and uses the uniqueness of ν\_E. *Step 3* is compactness of the closed interval Σ; it is allowed at the edges because (G) holds there. *Steps 4, 5*: correct; s, c, C depend on λ only. In (2.2) the random pair (x,y) must be independent of the factors of T; this is respected at every place where (2.2) is used.

**Lemma 2.** The recursions W\_j = W\_{j−1} − u\_j² (left, W\_0 = 0) and the same recursion with W\_n = 0 (right) are correct, and so are (i), (ii), (iv), (v). (Also checked symbolically for n = 5 with free potential.)

**Lemma 3.** At every bond j = 0,…,n the difference of the two lifts is strictly increasing and lies in πℤ at both eigenvalues, so the two oscillations add up to at least π. Correct, also for j = 0 and j = n, where one of the two phases is constant.

**Lemma 4.** F is a rational function which is real on ℝ and maps the upper half-plane into itself, so the partial fractions have r\_k > 0, β ≥ 0. If |F| ≤ 1/ε on the long interval, no pole lies in it. R ≥ 2 gives |p\_k − t| ≥ ½|t − y|, hence the factor 9; F grows by at most 2/ε over an interval of length Rδ; so the oscillation is at most 2δ·18/(Rδε) = 36/(Rε) = 1.5 \< π/2. Correct. The statement holds at all real energies, also outside Σ. In random tests the factor R = 1/ε was always enough, so the constant 24 is not delicate.

**Lemma 5.** *(a)* The Green function formula and |det(𝐮\_j, 𝐰\_j)| = |𝐮\_j||𝐰\_j||sin(θ^L\_j − θ^R\_j)| are correct. For a fixed real E the variable θ̃ is a function of V\_{j+1},…,V\_n and of the auxiliary vector y; it has the law ν\*\_E and is independent of θ^L\_j. The loss is Cη^{−s/2}η^{cK} ≤ Cη ≤ Cκ^{−3/4}, because 1 ≤ κ ≤ 1/η. The reduction to n − j ≥ j − 1 uses only that the law of V on the box is invariant under reflection. *(b)* F is monotone beyond the edge, because all poles are inside; so no information on the law at energies outside Σ is needed. *(c)* h\_κ∘F is bounded and harmonic with boundary values 1\_{|F| ≥ κ} except at finitely many points (at the poles the limit is 1), so (4.2) is the Poisson formula. The energy E is an integration variable; the expectation is taken for fixed E and then integrated (Fubini). *(d)* correct.

**Lemma 6.** Resolvent identity, G\_Λ(i,j) = G\_Λ(1,j)u\_i for i ≤ j, |𝐮\_{j−1}(x+iη)| ≥ |𝐮\_{j−1}(x)| and (2.1) at the real energy x ∈ Σ. The powers of η add up to η^{−1}η^{−(1−s)}η^{−s} = η^{−2}. Correct.

**Corollary 7.** Near the end Lemma 5 gives 2η·Cη^{−1/4}; at distance more than K log(1/η) with cK ≥ 2 Lemma 6 and (1.3) give 2η(πD + C). Correct.

**Proposition 8.** For fixed j the event {τ = j} and the arc J\_j are functions of V\_1,…,V\_j, and φ\_j is a function of V\_{j+1},…,V\_M and y. So, conditionally on V\_1,…,V\_j with τ = j, the direction of φ\_j hits J\_j with probability at least 3/4, and |φ\_j| \< 1/δ has probability at most 1/4 (δ ≤ 1/12, K large). This gives (5.1). No statement about the future is used as a condition: the inclusion 𝒜\_j ⊂ {Y ≥ 3/4} is a pointwise statement about the operator H\_+, the events 𝒜\_j are disjoint, and Chebyshev's inequality is applied to the unconditional expectation of Y. The trial function: the two pieces agree at the sites j and j+1, both of which are in [1,M] because j ≤ n \< M; the defect is (E−E\_0)ψ on [1,j] and has norm |ϱ||φ\_M| = |ϱ| ≤ δ‖ψ‖ at the sites M, M+1. So ‖(H\_+−E\_0)ψ‖ ≤ (R+1)δ‖ψ‖, and with η = 2(R+1)δ three quarters of the mass of ψ lies in the window. Correct. The half-line operator uses random signs beyond the box; this is legitimate, since τ ≤ n depends on V\_1,…,V\_n only.

**Theorem 1.** On the event of two eigenvalues Lemmas 3 and 4 give at every bond ν\*(J\_j) ≥ 3/4 or ν(J\_j^R) ≥ 3/4, at j = n the first and at j = 0 the second. So τ ≤ n and ℬ\_{τ−1} occurs. {τ = j} depends on V\_1,…,V\_j and ℬ\_{j−1} on V\_j,…,V\_n; the common site V\_j costs a factor 2, because its two values have probability 1/2. ν\_{E\_0}(J\_i^R) = ν\*\_{E\_0}(J̃\_{n−i}) by reflection. So P(two eigenvalues) ≤ 2P(τ ≤ n)² ≤ C(nδ + δ^{3/4} log(1/δ))². Correct. No single site variable is moved and no density of the site law is used.

**7.1.** The set P = {f > 0} satisfies A\_±P ⊂ P. A matrix with |trace| \< 2 preserves a finite measure equivalent to Lebesgue measure, so for it inclusion is equality. I recomputed A\_+^{-1}A\_−A\_+^{-1} = (0, 1; −1, E\_0−3λ). For −2+3λ \< E\_0 \< 2+λ the traces E\_0−λ and E\_0−3λ are in (−2,2), so A\_+ and A\_− are both in the group 𝒢; the other half of the spectrum is symmetric, and the two ranges cover (−2−λ, 2+λ) because 3λ \< 2. (iii): B\_{k+1} = 1 + t(a\_k,c\_k)^T(−c\_k,a\_k), |tc\_k| = |t|^{2^k} with |t| = 2λ \< 1, a\_k → 1, and D\_k = 1 + ε\_k(𝐧 + o(1)). So the closed group 𝒢 contains all translations of the coordinate cot θ, and P has full measure. Correct.

**7.2.** Q is chosen before K and does not depend on δ; this is necessary and it is respected. The six defects of χ have total square at most 4δ², ‖χ‖² ≤ 2Q\_1, and one of |χ\_0|, |χ\_1| is at least 1/2. The two halves use disjoint sites and independent y, y′. Correct. *Second argument:* the paper on P183 (Theorem 3) also contains N′(E) = ½ Σ\_v ∫ F\_E(t)F\_E(E−λv−t) dt with F\_E(t) = f\_E(arctan t)/(1+t²). By 7.1 the integrand is positive almost everywhere for |E\_0| \< 2+|λ|, so N′(E\_0) > 0 at once. (The paper on P319 and P322 argues in this way.)

**8.1–8.3.** (8.1) with η\_n = ς/n is correct for every box of length at least ℓ = ⌊n^{2/5}⌋. The number of boxes is at most n/ℓ, so the total error in (8.2) is of order n^{1/4} log n/ℓ, which tends to 0. The limit (8.3) needs the continuity of N′ at E\_0. The extension to C\_c(ℝ) uses the weight 1/(1+x²), for which the expectations are bounded; correct. Two points in one box: 2n·C(ℓ²/n² + n^{−3/2} log² n) = O(n^{−1/5}); this is where the exponent 3/2 > 1 in Theorem 1 is needed. The product ∏(1−b\_p) converges, because max b\_p → 0 and Σb\_p converges. Convergence of the Laplace functionals for all nonnegative f in C\_c(ℝ) is convergence in law of the point processes in the vague topology, so the result is not only about counting functions.

**Section 9.** The proof with an L^p bound, 2 \< p \< ∞, gives the exponent 2 − 2/p, and p = 2 is not enough, neither for β > 0 nor for 8.3. The bound λ\_0 \< 0.109 for (G) is correct: ν(A\_−^kB) ≥ 2^{−k}ν(B) and A\_−^k contracts by e^{−2κk} at θ\_−; 2^{2/3} + 2^{−2/3} = 2.21736….

**Order of the constants.** λ; then s, c, C of Lemma 1; K, K\_1, C of Lemma 5; C of Lemma 6 and Corollary 7; ε from (1.2); R = 24/ε; K and C of Proposition 8; C of Theorem 1. In 7.2: q, ε\_\*, Q, Q\_1, K. No constant is used before it is chosen, and none depends on n, I or E.

**Delicate points.**

* *Intervals of every length, every N, edges.* If 2(R+1)|I| > 1/2, the bound is trivial. Otherwise nothing relates |I| and |Ω|. E\_0 may be any point of I ∩ Σ, also an edge; Lemma 1 and (1.2) hold uniformly on the closed set Σ. An interval may stick out of Σ; there only deterministic statements are used, and part (b) of Lemma 5.
* *Energies near ±2.* Nothing special happens; all bounds are uniform in E ∈ Σ.
* *N′(E\_0) = 0.* This does not occur for |E\_0| \< 2+|λ|, by Theorem 2(a). For the other energies see S1 below.
* *Uniformity in λ.* The constants depend on λ and no claim is made for λ → 0; the sheet says C(λ), which is right.

## 4. The critical step: a second derivation of Proposition 8

This derivation uses Lemma 1, (1.2) and the L² bound for f\_E, but not Sections 4 and 5 of the text, and nothing about N. I found it before I opened the first paper; it turned out to be related to the optional stopping argument there.

Let E\_0 ∈ Σ, ϱ = Rδ ≤ 1/4, E\_± = E\_0 ± ϱ, ν\* = ν\*\_{E\_0}, J\_0 = {0} and X\_j = ν\*(J\_j). Assume first that E\_+ and E\_− are in Σ.

*(a) Growth of the arcs.* We have A\_v(E) = U\_{E−E\_0}A\_v(E\_0) with U\_s = (1, s; 0, 1). The flow U\_s moves the direction θ with speed −sin²θ ∈ [−1,0]. The lift of θ^L\_j is non-increasing in E, so J\_j is the arc from θ^L\_j(E\_+) to θ^L\_j(E\_−). Passing from j to j+1, we first apply A\_{j+1}(E\_0) to J\_j and then move the two end points outwards by at most ϱ. Hence

```text
A_{j+1}(E_0) J_j ⊂ J_{j+1},
J_{j+1} \ A_{j+1}(E_0) J_j ⊂ B(θ^L_{j+1}(E_+), ϱ) ∪ B(θ^L_{j+1}(E_−), ϱ).
```

*(b) Submartingale.* ν\* is stationary for the inverse matrices, that is, ν\*(B) = ½ Σ\_v ν\*(A\_v(E\_0)B). So E[ν\*(A\_{j+1}(E\_0)J\_j) | V\_1,…,V\_j] = X\_j, and by (a) X\_j is a submartingale with values in [0,1]. Doob's maximal inequality gives

```text
P(τ ≤ n) = P(max_{1≤j≤n} X_j ≥ 3/4) ≤ (4/3) E X_n .
```

*(c) The mean.* X\_0 = 0 because ν\* has no atoms, so by (a) and (b)

```text
E X_n ≤ Σ_{j=1}^n Σ_± E ν*(B(θ^L_j(E_±), ϱ)).
```

Each term is at most Cϱ^{3/4} by (1.2). For large j we do better. Let y′ be independent of V with [y′] \~ ν\_{E\_±} and ϑ\_j = [A\_j(E\_±)⋯A\_1(E\_±)y′]; then ϑ\_j \~ ν\_{E\_±}. By (2.2), |sin(ϑ\_j − θ^L\_j(E\_±))| ≥ ϱ has probability at most Cϱ^{−s/2}e^{−cj}. Otherwise B(θ^L\_j(E\_±), ϱ) ⊂ B(ϑ\_j, 3ϱ), and

```text
E ν*(B(ϑ_j, 3ϱ)) = ∬_{|θ−θ'| ≤ 3ϱ} f_{E_±}(θ) f*_{E_0}(θ') dθ dθ' ≤ 6ϱ ‖f_{E_±}‖_2 ‖f_{E_0}‖_2 .
```

We use the first bound for j ≤ K log(1/ϱ) and the second one for the other j, with cK ≥ 2. This gives E X\_n ≤ C(nϱ + ϱ^{3/4} log(1/ϱ)), which is Proposition 8.

*(d) Edges.* Let E\_0 = E\_e := 2+λ (the lower edge is symmetric). For E ≥ E\_e the coordinate x\_j = cot θ^L\_j(E) satisfies x\_1 ≥ 2 and x\_{j+1} ≥ E−λ−1/x\_j ≥ 1. So these directions lie in (0, π/4], while ν\*\_{E\_e} lives on {1/(2+2λ) ≤ cot θ ≤ 1}, that is, in [π/4, π/2). Since ν\* has no atoms, the part of J\_j that comes from E ≥ E\_e has measure 0. So X\_j is the measure of the arc that belongs to [E\_e−ϱ, E\_e], and (a)–(c) apply to this arc; only the end point with the energy E\_e−ϱ ∈ Σ contributes.

*(e) Theorem 1 again.* If some E\_0 ∈ I ∩ Σ satisfies [E\_0−Rδ, E\_0+Rδ] ⊂ Σ, use it. Otherwise I lies within (R+1)δ of an edge; take E\_0 = this edge and (R+1)δ in place of δ (if R(R+1)δ > 1/4, the bound of Theorem 1 is trivial). With Section 6 of the text this proves Theorem 1 for all boxes and all intervals a second time. ∎

So Theorem 1 does not depend on Lemma 5, Lemma 6, Corollary 7 or on the regularity of N.

## 5. The input (G)

* **Quotation.** (G) is contained in Theorem 1 (one stationary measure, density f\_E, L² norm at most |λ|^{−2400}, L⁴ norm at most |λ|^{−4800}, for all |E| ≤ 2+|λ|) and Theorem 3 (N ∈ C¹(ℝ)) of the paper on P183. A measure with a density has no atoms. So (G) is quoted correctly, with C\_\* = 4800. The second proof of P183 states the same with L^p for every finite p and |E| ≤ 2+2|λ|. Neither proof of P183 uses P319 or P322, so there is no circle. The proofs of P183 were not part of this audit.
* **"N is Lipschitz" alone would not be enough.** The text uses the L⁴ bound for f\_E at *every* E ∈ Σ, the edges included. It says so in (G) and in Section 9, and the theorem on the sheet of P183 contains this bound (item 1). So the statement that is used is really there; but the short form "uses the Lipschitz theorem of P183" (README) means this item, too.
* **Which part is used where.** Uniqueness: Lemma 1, Step 2. No atoms: Lemma 1, Step 1. L⁴ bound uniform in E ∈ Σ: (1.2), and through it (4.1), the choice of ε in Section 6 and the exponent 3/4. N Lipschitz: (1.3), and through it Corollary 7, Proposition 8, Theorem 1, (8.1) and (8.3). Continuity of N′ (only at the point E\_0): last line of 7.2, and the limit before (8.3). So Theorem 1 needs only the Lipschitz property of N, and by Section 4 not even this.
* **Other results of this collection or unpublished results:** none. arXiv:2610.21268 is not used. (G) is named in the header of the file, but not at the place where it is stated (C2).

## 6. Comparison with the sheets and with the paper

| Sheet | Covered by this second proof? |
|---|---|
| P322: bound C(λ)(\|Ω\|\|I\| + \|I\|^{3/4} log(1/\|I\|))² for all 0 \< \|λ\| ≤ λ\_0, all boxes, all intervals with 0 \< \|I\| \< 1/2 | yes, completely (last display of Section 6) |
| P322: this implies Bourgain's Proposition 4 with β = 1/2 | yes |
| P322: for \|λ\| ≥ 0.109 the bound is false | no; proof in S2 below |
| P319: Poisson limit with intensity N′(E\_0), and N′(E\_0) > 0, for \|E\_0\| \< 2+\|λ\| | yes, completely |
| P319: \|E\_0\| ≥ 2+\|λ\| (N′(E\_0) = 0, limit is the empty process) | no; proof in S1 below |

The two questions of Bourgain (the estimate at small disorder; Poisson statistics for all small λ and E\_0 ∈ [−2+δ\_0, 2−δ\_0]) are covered completely. (Bourgain's form of the second question, points in [E\_0, E\_0+L/N] with first N → ∞ and then L → ∞, is contained in the last parenthesis of 8.3.) The range of λ and the quantifiers are the same as in Theorem 1 of the paper, and the same as in Theorem 2 of the paper except for |E\_0| ≥ 2+|λ|. The lines on P319 and P322 in the README claim only what the text proves.

**The sentence on the sheets about the further proofs** ("Two further agents, who knew only the statements …, found proofs of their own") is right for the questions as asked. It should be made precise because of the two lines marked "no" (corrections T1, T2 in Section 8).

**Remark on independence.** For Theorem 1 the two proofs share their deterministic core: at every bond the left or the right phase makes at least half a turn of the projective line, and the Herglotz property of the cotangent of the phase gives a distortion inequality (Lemmas 3 and 4 here). For Theorem 2(a) both proofs show, by the same iteration, that the set {f\_E > 0} is invariant under a large group. The estimates of the first passage are different (local spectral measures and trial functions here, optional stopping in the paper), and so are the step from f\_E > 0 to N′(E\_0) > 0 and the proofs of the Poisson limit. This is not a defect, but an error in the common parts would hit both proofs. I therefore checked Lemmas 3 and 4 and 7.1 with particular care; they are correct.

## 7. Supplements: the two sentences that are not covered by the text

**S1. The energies |E\_0| ≥ 2+|λ| (sheet P319).** *Let 0 \< |λ| ≤ λ\_0. Then ξ\_n converges in law to the empty process, that is, to the Poisson process with intensity N′(E\_0) = 0.*

*Proof.* N′(E\_0) = 0 because N′ is continuous and N is constant outside Σ. If |E\_0| > 2+|λ|, then H\_{[1,n]} has no eigenvalue in [E\_0−a/n, E\_0+a/n] for large n. Let E\_0 = 2+|λ| and ζ = −1+i in Section 8. Then Re z\_n = E\_0 − 1/n ∈ Σ, so (8.1) holds for Λ = [1,n] with the same proof, and (1/n) Σ\_j E Im G(j,j;z\_n) → πN′(E\_0) = 0. Hence E ξ\_n(f\_ζ) → 0. As f\_ζ(x) = 1/((x+1)²+1) is bounded below by a positive constant on [−a,a], E ξ\_n([−a,a]) → 0 for every a. For E\_0 = −2−|λ| take ζ = 1+i. ∎

**S2. The bound fails for |λ| ≥ 0.109 (sheet P322).** *Let |λ| ≥ 0.109. For no constant C is P(H\_Ω has at least two eigenvalues in I) ≤ C(|Ω||I| + |I|^{3/4} log(1/|I|))² for all boxes Ω and all intervals I with 0 \< |I| \< 1/2.*

*Proof.* Let λ > 0. Then 2+2λ ≥ 2.218 > 2^{2/3}+2^{−2/3} = 2cosh((2/3)log 2). Let H^{(k)} be the operator on ℓ²([1,∞)) with zero boundary condition and V = +1 on [1,k], V = −1 on [k+1,∞). Its essential spectrum is [−2−λ, 2−λ], and the top of its spectrum is at least λ+2cos(π/(k+1)). So for large k the top is an eigenvalue E\_k with 2cosh((2/3)log 2) − λ \< E\_k \< 2+λ. Fix such a k and write E+λ = 2cosh κ(E), κ = κ(E\_k) > (2/3)log 2.

For E near E\_k and i ≥ k the solution with u\_0 = 0, u\_1 = 1 is u\_i = a(E)e^{κ(E)(i−k)} + b(E)e^{−κ(E)(i−k)} with analytic a, b. Here a(E\_k) = 0 and b(E\_k) ≠ 0. The zero is simple: if a′(E\_k) = 0, then u\_{j+1}∂\_Eu\_j − u\_j∂\_Eu\_{j+1} → 0 at E\_k as j → ∞, but by Lemma 2(iii) this expression is −Σ\_{i≤j}u\_i² ≤ −1.

Take the box Ω\_L = [1, 2k+2L] and the symmetric potential with +1 on the first k and on the last k sites and −1 on the 2L sites between them. E is an eigenvalue with an even (odd) eigenfunction if and only if u\_{k+L+1} = u\_{k+L} (u\_{k+L+1} = −u\_{k+L}), that is,

```text
a(E) = − b(E) e^{−2κ(E)L} (e^{−κ(E)} ∓ 1)/(e^{κ(E)} ∓ 1).
```

Since a has a simple zero at E\_k, for large L each of the two equations has a solution with |E−E\_k| ≤ C\_k e^{−2κL}, by the intermediate value theorem. (For these E the factor e^{−2κ(E)L} is at most 2e^{−2κL} if L is large, because L|κ(E)−κ| → 0.) The two solutions are different eigenvalues, because the eigenvalues are simple. So with I\_L = [E\_k − C\_ke^{−2κL}, E\_k + C\_ke^{−2κL}]

```text
P(H_{Ω_L} has at least two eigenvalues in I_L) ≥ 2^{−2k−2L} = c_k |I_L|^{(log 2)/κ},   (log 2)/κ < 3/2,
```

while |Ω\_L| ≤ C log(1/|I\_L|), and the right side of the asserted bound is at most C′|I\_L|^{3/2} log²(1/|I\_L|). This is a contradiction for large L. For λ \< 0 replace V by −V. ∎

(Numerically, at λ = 0.109 and k = 200: E\_k = 2.108760, (log 2)/κ = 1.49865, and |E−E\_k|e^{2κL} is constant for L = 10, 20, 40.)

## 8. Corrections as exact pairs

Every old text occurs exactly once in its file (checked by a script). All of them are editorial. C4, T1 and T2 make the texts agree with each other.

**`SECOND-PROOF.md`**

C1 (remark on the edges; I need not be closed, so I ∩ Σ need not be closed; nothing depends on it). Old:

```text
$`E_0`$ is any point of the closed set $`I\cap\Sigma`$;
```

New:

```text
$`E_0`$ is any point of the non-empty set $`I\cap\Sigma`$;
```

C2 (source and range of (G)). Old:

```text
**(G) (given).** $`\nu_E`$ exists, is unique and has no atoms. There are absolute constants
```

New:

```text
**(G) (given; contained in Theorems 1 and 3 of `papers/p183-lipschitz-density-of-states-anderson-bernoulli.pdf`).** $`\nu_E`$ exists, is unique and has no atoms (this is used only for $`0<|\lambda|\le\lambda_0`$ and $`E\in\Sigma`$). There are absolute constants
```

C3 (8.3; Theorem 1 needs intervals shorter than 1/2). Old:

```text
has two eigenvalues in $`[E_0-\frac an,E_0+\frac an]`$. Theorem 1 gives
```

New:

```text
has two eigenvalues in $`[E_0-\frac an,E_0+\frac an]`$, an interval of length less than $`\frac12`$ for $`n>4a`$. For these $`n`$ Theorem 1 gives
```

C4 (Section 9; adds S1, so that the text covers all energies on sheet P319). Old:

```text
At the two edges $`E_0=\pm(2+|\lambda|)`$ Theorem 2 says nothing (there $`N'(E_0)=0`$).
```

New:

```text
At the two edges $`E_0=\pm(2+|\lambda|)`$ Theorem 2 says nothing. There $`N'(E_0)=0`$, and $`\xi_n`$ converges to the empty process: at $`E_0=2+|\lambda|`$ take $`\zeta=-1+\mathrm i`$ in Section 8; then $`\mathrm{Re}\,z_n=E_0-\frac1n\in\Sigma`$, so (8.1) for $`\Lambda=[1,n]`$ and the limit before (8.3) hold with the same proofs, $`𝐄\,\xi_n(f_\zeta)\to\pi N'(E_0)=0`$, and $`f_\zeta`$ is bounded below by a positive constant on every bounded interval; at $`E_0=-2-|\lambda|`$ take $`\zeta=1+\mathrm i`$. For $`|E_0|>2+|\lambda|`$ there is no eigenvalue near $`E_0`$.
```

C5 (Section 9; which form of (G) is used where). Old:

```text
$`\sup_{E\in\Sigma}\|f_E\|_{L^4}<\infty`$ for the given $`\lambda`$; $`N\in C^1(ℝ)`$. The continuity
```

New:

```text
$`\sup_{E\in\Sigma}\|f_E\|_{L^4}<\infty`$ for the given $`\lambda`$; $`N\in C^1(ℝ)`$ (Theorem 1 uses only that $`N`$ is Lipschitz, in (1.3); the continuity of $`N'`$ is used only at the point $`E_0`$, in 7.2 and before (8.3)). The continuity
```

**Sheet of P322**

T1. Old:

```text
Two further agents, who knew only the statements and the theorem of sheet P183, found proofs of their own.
```

New:

```text
Two further agents, who knew only the statements and the theorem of sheet P183, found proofs of their own of the estimate. (The last sentence of the theorem, about \(|\lambda|\ge0.109\), is not part of these proofs; it follows from Theorem~5 of the paper.)
```

**Sheet of P319**

T2. Old: the same sentence as in T1 (it occurs exactly once in this file, too). New:

```text
Two further agents, who knew only the statements and the theorem of sheet P183, found proofs of their own for \(|E_0|<2+|\lambda|\). (For the other energies the limit is the empty process; this case is elementary.)
```

**`checks/second-proof-check1b.py`** (published script of the second proof; it does not run, because a file was renamed)

K1. Old:

```text
exec(open('check1.py').read().split("# check 1")[0])
```

New:

```text
exec(open('second-proof-check1.py').read().split("# check 1")[0])
```

*Remark.* The published script `second-proof-check1.py` prints "violations 1" for Lemma 3. This is an artefact: the script follows the phase on a grid of energies and loses one turn. I recomputed this trial (number 44) with exact lifts: the sum of the two oscillations is 1.310·π, not 0.310·π. The script `check1b` works with exact lifts; with the corrected file name it runs through 1501 trials without a violation. So the sentence "without any violation" in the text is right.

## 9. Numerical tests (not part of any proof)

| Test | Result |
|---|---|
| All matrix identities, Lemma 2(i), (iii), (v), Green function formula for n = 5 with free potential (symbolic) | exact |
| Lemma 1, Step 1: identity −2γ = ½ Σ\_v ∫ log(g\_v/f) dν with a numerically computed f\_E, λ = 0.1, five energies from 0 to the edge | both sides agree (relative difference 0.8 % at the edge, below 0.1 % at the other energies) |
| Lemma 3, exact lifts, 0.05 ≤ λ ≤ 2.5, symmetric potentials with very small gaps included: 216066 pairs (sample, bond) | no violation, smallest sum of the oscillations 3.1415927 |
| Lemma 4, windows with oscillation exactly π/2, ε from 0.9 to 0.001: 191583 cases | no violation; Rε = 1 was always enough (the text uses 24) |
| Inclusion A\_{j+1}(E\_0)J\_j ⊂ J\_{j+1} and growth at most ϱ at each end (Section 4 above): 206943 cases | no violation |
| Iteration in 7.1(iii), 200 digits, four pairs (λ, E\_0): distance of D\_k^{m\_k} from U\_σ | tends to 0 as claimed (below 10^{−22} at k = 6 for λ = 0.1) |
| (4.2): harmonic measure by exact root finding against the angle, 4000 cases | difference at most 3·10^{−13} |
| Trial function of Proposition 8: 618 cases in double precision, 346 in 60 digits | no violation (one double precision case failed by rounding; with 80 digits it satisfies the bound with ratio 0.14) |
| Structure of Section 6 with numerically computed ν\_E, λ = 0.1, 0.3, 0.7, 1.2, energies near the edge included: 1914 boxes with two eigenvalues in I | at every bond ν\*(J\_j) ≥ 3/4 or ν(J\_j^R) ≥ 3/4; τ ≤ n and ℬ\_{τ−1} always |
| P(τ ≤ n) and (4/3)E X\_n, λ = 0.1 and 0.3, seven energies from 0 to the edge, δ = 10^{−4}, 10^{−5}, 10^{−6}, n from 50 to 400, 32 parameter sets with 20000 samples each | P(τ ≤ n) ≤ (4/3)E X\_n; increments of the submartingale ≥ −10^{−9}; E X\_n proportional to nδ inside the band, as long as it is small |
| E\|G(j,j;x+iη)\|·η^{1/4} for λ = 0.05, 0.1, sites j = 1, …, 100, η from 10^{−1} to 10^{−7} | at most 1.1, decreasing for η ≤ 10^{−3} |
| P(two eigenvalues in I)/(nδ)², λ = 0.1, 0.3, 0.5, n ≤ 1600, δ from 10^{−3} to 10^{−7}, windows at the edges included | bounded |
| Numbers of eigenvalues in [E\_0, E\_0+8/n], n = 2000 and 20000, λ = 0.3, 0.5 | approach the Poisson law; zero at the edge |

(All values of λ in these tests, 0.01 included, are probably outside the range of the theorem, because λ\_0 is extremely small. The tests concern the deterministic statements and the structure of the argument, which do not need small λ.)

## 10. Other remarks

* *Display version.* The file differs from the version of 30 December 2026 in the public history only in the notation of the formulas (compared token by token). That version without its first two lines has the sha256 `77d9185b…` that the header names.
* *Credits.* The statements quoted from arXiv:1308.4905v1 (Proposition 4, (1.14), Section 5), arXiv:1308.4562v1 (Propositions 2 and 5, (4.14), the two ingredients in Section 1, the remark after Proposition 2) and arXiv:1101.0900v4 (Theorems 1.1 and 2.1, Section 1.1) are quoted correctly.
* *Standard facts used without a reference:* partial fractions of rational functions that preserve the upper half-plane, Poisson formula for bounded harmonic functions, Poincaré recurrence, convergence of Laplace functionals as a criterion for convergence in law of point processes. All are used correctly.
* *Files.* The scripts of the tests are in the folder `checks/second-proof-audit`.
* *Not checked:* the proofs of (G); the claims about novelty; the first proof; the statement that the author of the text saw only the two statements and (G).
