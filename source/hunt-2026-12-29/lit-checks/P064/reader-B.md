# P064, reader B: report on hexagon:2612.12324v1, Sections 4 and 5

*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026: one of three reports on the preprint hexagon:2612.12324v1 of Z. Wang; the summary is in [P064.md](../P064.md). No human has checked it. The programs named in it are in the folder [programs/B](programs/B). References to internal files are removed or replaced by the text of the notes of this reader; the mathematical text is unchanged. sha256 of the original report: 6479f4b1de75ea7712a58487b1829c3d3f3bb10932a23fccaf6eabdf57a892fd.*

Line numbers are lines of the TeX file. Equation numbers are those of the PDF. As in the paper, "≼" allows a loss R^ε.

**Result.** Sections 4 and 5 are correct. I derived every estimate again, line by line, in two passes. I found no gap and no error. The five findings below concern one missing sentence, one unclear wording and three unnecessary steps. No constant and no exponent has to change.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| Lemma 4.2 | CORRECT |
| Proposition 4.1 | CORRECT (Finding 2 is about wording). I also proved it by a second route, with a better exponent. |
| Lemma 5.2 | CORRECT |
| Proposition 5.1 | CORRECT (Finding 1 adds one sentence) |
| Corollary 5.3 | CORRECT (Finding 1 adds one sentence) |

The verdicts take two published theorems as given (part 4). I read both statements in the sources and checked their hypotheses.

## 2. Findings

**Finding 1. One sentence is missing (cosmetic).**
- Place: Section 5.2, lines 1329–1330. The remark is used at lines 1598–1599 and 1640–1641 (and through them in (5.13)), at lines 1726–1727 (bounded R), and at lines 1781–1783 (Corollary 5.3).
- What is missing: The text says that the argument for (5.3) "also applies to a single interval of length at most one and controls all subinterval integrals there". This is about subintervals of one fixed interval. In the applications the interval moves with θ. For example, after the decimation it is the arc bθ+bI. Such an arc can run over the end point of the fixed interval.
- Repair: An arc of length less than one is a union of at most two subintervals of [0,1). Take the single interval [0,1). Let V(x) be the ρ-variation on [0,1] of t ↦ ∫\_0^t f^(ξ)e(xξ)dξ. The argument for (5.3) gives ‖V‖\_2 ≲ ‖f‖\_2. Every arc integral has modulus at most 2V(x). With a weight φ on the arc it is at most C(‖φ‖\_∞+Var φ)V(x), by lines 1332–1340. So the supremum over all arcs is controlled. The arcs are short enough: 2b/H < 1 at line 1598, and at most 1/(50R²) at line 1781.

**Finding 2. Unclear wording in the two removals (cosmetic).**
- Place: Section 4.4, lines 1026–1029 and 1039–1041.
- What is unclear: "more than R^{-b_1} of the remaining squared mass" can be read as a proportion of what remains. With this reading the next sentence, "There are at most R^{b_1} such parts", does not follow. The meaning must be an absolute amount: the input that is still present on the translate has squared norm more than R^{-b_1}, while ‖v‖ ≤ 1. Then the removed parts are disjoint, there are at most R^{b_1} of them, and the rest satisfies the hypothesis of (4.9).
- Repair: Write "Whenever the remaining input has squared mass more than R^{-b_1} on a translate, remove ...".
- The result does not depend on the reading. Let m_i be the mass before step i, and let μ_i > R^{-b_1}m_i be the mass removed. Then Σ√μ_i ≤ R^{b_1/2} Σ μ_i/√m_i ≤ R^{b_1/2} ∫\_0^1 dm/√m = 2R^{b_1/2}. This is all that the triangle inequality needs.

**Finding 3. An unnecessary restriction in a citation (harmless).**
- Place: Lemma 4.2, line 844, and lines 916–917.
- The paper says "For p>d^3 their theorem bounds ...". Theorem 2 of Chalk and Smith holds for all primes p. The sentence of the paper is true, but the source is stronger. Nothing changes, because the primes p ≤ d³ are exceptional primes anyway.

**Finding 4. An unnecessary case (harmless).**
- Place: Sections 4.5 and 4.6, lines 1074–1094 and 1143–1148.
- The cases u < SR^{-ν} and u > SR^ν are proved correctly, but they are not needed. The bound for (s,u) > R^κ, the bound (4.13) for h ≥ R^ϑ and the bound for h < R^ϑ never use (4.12). They hold for all λ. The paragraph with ν could be deleted.

**Finding 5. An unnecessary phrase (harmless).**
- Place: Lemma 5.2, lines 1550–1552, "after a permutation by units".
- For coprime b_1, b_2 write η = η_1+η_2 with η_i in G_{b_i}. Then e(tη) = e(tη_1)e(tη_2), so K_{b_1b_2}(t) = K_{b_1}(t mod b_1)K_{b_2}(t mod b_2) exactly. The conclusion about the ℓ¹ norm is the same.

**Points that look like gaps but are not.** I checked each of these objections twice and rejected it.
- In (4.4) each output point x has its own multiplier m_x. This is allowed. For fixed choices m_x the operator is linear, and the bound for its Gram matrix takes the supremum over all pairs of multipliers.
- In Lemma 4.2 with k = 0 the curve contains the line m = n. The phase on it is (a−b)P_p(m), which is not constant because a ≠ b.
- In the case h ≥ R^ϑ the numbers b, i_0, w and a depend on λ. The paper fixes b. Then the slopes (h'/p)^{-1} do not depend on λ, the number a only enters the shifts a_p of (4.4), and i_0 is handled by a square sum.
- In (5.6) the choice between the two cases for a block depends on λ. The supremum is at most the sum of the two bounds.
- In (5.6) Proposition 4.1 is applied to a single path c(t) in ℓ². This is allowed because c(t) does not depend on δ or λ.

## 3. Steps

### 3.1 Table

| No. | Lines | What I derived again | Mark |
|---|---|---|---|
| 1 | 763–807 | Chinese remainder theorem for Γ_P; both families; the supremum over λ is a finite maximum | OK |
| 2 | 819–828 | Divisor bounds, constants to the power ω(n), bounded R | OK |
| 3 | 843–848 | Chalk–Smith on the line Y=0 gives \|W_p\| ≤ 2d−2+p^{-1/2} | OK, Finding 3 |
| 4 | 850–853 | a=b: Parseval and Cauchy–Schwarz give p^{3/2}‖W_p‖\_∞² | OK |
| 5 | 854–867 | a≠b: restoring W_p(0)=√p costs at most 2√p‖W_p‖\_∞. The curve is c_p(P_p(X)−P_p(Y))+k=0, and the phase on it is (a−b)P_p(X)+const. A component with constant phase would have finitely many points. This covers every component. No component is vertical, and none is repeated since p>d. Bound for each k: (3d²−3d)√p+d² | OK |
| 6 | 872–891 | Gauss sums. At p=2 the modulus of 2^{-r/2}S_r is 0 or √2, and it depends on a mod 2^{min(r,3)} | OK |
| 7 | 911–921 | (4.4), types of factors at odd p. Two characters: step 5 with W_p=ε_pχ_p. Character with 1 or indicator: at most √p+1. Two indicators or constants: at most 2 for k≠0 and p for k=0 | OK |
| 8 | 923–935 | (4.4), Gram matrix. In family (ii) m_x has period h_0. So the inner product of rows x and y vanishes unless h/h_0 divides x−y, and then it is h/h_0 times a correlation mod h_0. The factor at 2 costs at most 128. Row sums divided by h are ≼ h^{1/2} | OK |
| 9 | 939–949 | (4.5): Gaussian majorant and Poisson summation | OK |
| 10 | 950–953 | Differences have order below 4R², so distinct ones are at least 1/(16R⁴) apart | OK |
| 11 | 963–969 | (4.6), first count: k=(r,v) determines r, and k ≤ 2(n,v) | OK |
| 12 | 970–974 | (4.6), second count: [n,r]=Ds and (n,r) ≤ 4R²/(Ds) | OK |
| 13 | 976–987 | (4.7): at most 1+400V²/H_R differences of order about V, each from ≼R²/V pairs. A difference of order at most R^{1+γ} is alone in its arc since γ<0.001 | OK |
| 14 | 989–996 | (4.8) | OK |
| 15 | 998–1024 | (4.9): small orders give R^{-b/2} pointwise. For the rest, a pair occurs for ≼R^{1−b/2} translates, and the sum over all λ is ≼R^{-b} | OK |
| 16 | 1026–1032 | At most R^{b_1} parts. If v' sits on λ_i+S_R, then U_λv' = e(λ_ix)U_{λ−λ_i}z with z on S_R. So all translates are treated at once | OK, Finding 2 |
| 17 | 1033–1039 | q(λ) ≤ R^{1−τ_0} and q(λ) ≥ R^{1+τ_0} both cost R^{-τ_0/2} | OK |
| 18 | 1039–1047 | Second removal: at most R^{b_2} parts for each first part; (4.9) for the rest | OK, Finding 2 |
| 19 | 1051–1063 | D=hmn, g=hs, existence of ξ_0, hs annihilates ξ−ξ_0, (4.11) | OK |
| 20 | 1066–1073 | The translation keeps squarefree orders and allowed primes; q(λ) ≤ 4RhS | OK |
| 21 | 1078–1081 | u<SR^{-ν}: O(hS²R^{-2ν}) translates, cost R^{τ_0/2−ν} | OK |
| 22 | 1083–1090 | u>SR^ν: ≼RS/u frequencies, bound R^{-ν/2} | OK |
| 23 | 1096–1101 | (s,u)>R^κ: ≼SR^{-κ} values of s with at most 2hS frequencies each | OK, Finding 4 |
| 24 | 1105–1116 | h ≥ R^ϑ: (b,w)=1, unique i_0, reduced target (a+jw)/(h'w) | OK |
| 25 | 1118–1133 | The multipliers have the form of (4.4). I checked family (ii) also at primes dividing both h' and w, and at 2, where the period divides 2^{min(3,e)} | OK |
| 26 | 1135–1149 | (4.13): square sum over i_0, sum over b, Cauchy–Schwarz over O(S²) groups | OK |
| 27 | 1151–1170 | h < R^ϑ: (a,b) ≤ h(s,u), the three cases at a prime of g, q(ξ−λ)=ab/(gg_0) | OK |
| 28 | 1172–1195 | Γ(ξ−λ)=L(ξ)M(λ) with \|L\|≼√(g/A) and \|M\|≼√(g/B); Möbius sum for coprimality | OK |
| 29 | 1197–1210 | Dyadic blocks, square sum over t, sum over g: R^{-1/2+3(ϑ+κ)} | OK |
| 30 | 1212–1226 | Every part saves R^{2τ_0}. Exponents: −2.5·10^{-8}, −4·10^{-7}, −1.5·10^{-7}, −9·10^{-7} | OK |
| 31 | 1235–1268 | Definition of the interval operator, countable supremum, grid | OK |
| 32 | 1270–1299 | (5.2): at most 1+2^{mρ} pieces at level m; the two geometric series meet at 2^{mρ/2}=B/A | OK |
| 33 | 1301–1328 | (5.3): theorem on R, lower semicontinuity, transfer to Z by the reproducing kernel, Plancherel | OK |
| 34 | 1329–1330 | Single interval | OK, Finding 1 |
| 35 | 1332–1340 | Weights of bounded variation: partial integration on each piece | OK |
| 36 | 1367–1383 | (5.5): for fixed K, K' the difference lies in an arc of length 18ϱ, and each pair allows at most 10 values of λ. So ΣB_λ² ≤ 10M_0 | OK |
| 37 | 1385–1422 | (5.4): product paths by Minkowski; operator norms O(A_0²√M_0) and O(A_0²R²); M_0^{1/ρ+1/2} ≤ M_0 | OK |
| 38 | 1433–1466 | (5.6): at most R^β blocks; the rest costs R^{-b/2+(1−2/ρ)} | OK |
| 39 | 1468–1507 | (5.6), one block: either ≼R^{1−γ} pairs, or one common δ. In the second case (5.2) is applied to U_* with A≲R^{-σ} and B≼R^{1/2} | OK |
| 40 | 1509–1515 | Exponents below −2.4·10^{-10}, −4.9·10^{-6}, −8.9·10^{-9} | OK |
| 41 | 1541–1553 | The average over n+p^{e−r}z forces p^r \| P'(n). K is the pushforward minus its average over the subgroup of order p, so ‖K_{p^e}‖\_1 ≤ 2ρ(p^e) | OK, Finding 5 |
| 42 | 1555–1568 | (5.9): in the interpolation formula every term has valuation at least r−m(j−1) > v | OK |
| 43 | 1570–1583 | (5.8): ⌊e/2⌋ ≥ e/3; the spare power from 1/(3m) to 1/(8m) absorbs constants; Euler product | OK |
| 44 | 1601–1639 | (5.10), (5.11): exponential identities, Jacobian, weight e(−tv/b) with \|tv/b\|<1, P_p=b^{-1}(P−t) with exceptional primes independent of b and t, Σ‖f_r‖²=‖f‖² | OK |
| 45 | 1598–1599, 1640–1641 | Zero as the only second centre | OK, Finding 1 |
| 46 | 1655–1668 | Prefixes with common end point; (5.13) with H/2 > 2b | OK |
| 47 | 1670–1687 | (b,b')>Y: the Möbius identity, \|ν_s\| ≤ τ(s), bound Y^{-c} | OK |
| 48 | 1689–1716 | (b,b')≤Y: mn \| D, at most k pairs for each choice, M_0≼Y². The longer length H_B^+ gives one difference per arc. Result B^{-2c+2(1−2/ρ)}Y² | OK |
| 49 | 1720–1746 | H_R^+ ≥ bH_G. Small b: R^{-10^{-12}c²}. Large b: R^{2α−(1−α)c²/8}. Both are better than σ_P=10^{-14}c² | OK |
| 50 | 1766–1784 | Φ_{N,P} is uniformly Schwartz for N ≥ N_0. The weight is the same at each centre, so (5.1) controls the central part for all N and θ at once. The tails are O_A(R^{-A}) because N^d/𝓗_R ≥ R^{0.001}/2 | OK, Finding 1 |

### 3.2 A second derivation of Proposition 4.1

The full proof is in [SECOND-DERIVATION-B.md](SECOND-DERIVATION-B.md). It covers both families. It uses (4.4), (4.5) and (4.6), but none of Sections 4.5 and 4.6.

**Theorem B.** If |J| ≥ 4R^{2+2/15}, then ‖U_*v‖\_{2,J} ≼ R^{-1/30}‖v‖.

This contains Proposition 4.1. The steps are:
1. If every translate carries squared mass at most R^{-b} and |J| ≥ R^{2+b}, then the maximum is ≼R^{-b/4}.
2. One removal gives fewer than R^b parts. So the norm is ≼ R^{-b/4} + κR^{b/2}, where κ is the norm for input on one translate.
3. For such input I sort the pairs (ξ,λ) by the exponents of each prime in q(ξ), q(λ) and q(ξ−λ). For each pattern Γ(ξ−λ) splits into a factor of ξ, a factor of λ, and a factor at the common primes. Let h be the common part of the order of ξ−λ. The separation of frequencies gives the bound (h/R)^{1/2}. The estimate (4.4) gives the bound R^{1/2}h^{-3/4}. The smaller of the two is at most R^{-1/10}, so κ ≼ R^{-1/10}.
4. The choice b=2/15 gives −b/4 = b/2−1/10 = −1/30.

So the tiny exponents of the paper are far from the limit of the method, and a slip in one of its small parameters would not endanger the result.

## 4. Cited theorems

**A. J. H. H. Chalk and R. A. Smith, On Bombieri's estimate for exponential sums, Acta Arith. 18 (1971), 191–212.** I read the scan `matwbn.icm.edu.pl/ksiazki/aa/aa18/aa18121.pdf`.
- Theorem 2 (p. 201): "Let f, ψ be given elements of k[X,Y] with ψ not identically zero and suppose that they satisfy condition (C) (see (9)). Then (38) |S_2(f,ψ)| ≤ (d_1²−3d_1+2d_1d_2)p^{1/2}+d_1² for all primes p, where d_1=d(ψ) and d_2=d(f)." Here k is the field with p elements, and S_2 is the sum of e(f(x,y)) over the points of ψ=0 in k².
- Condition (9) (p. 192): f ≢ a (mod ψ_j) in k[X,Y], for all a in k and all absolutely irreducible ψ_j | ψ in k[X,Y].
- Hypotheses in Lemma 4.2: ψ = c_p(P_p(X)−P_p(Y))+k and f = aP_p(X)−bP_p(Y) have degree d. The paper shows that the phase is not constant on any geometric component. This is stronger than (9). Reducible ψ are allowed. The case a=b does not satisfy (9), and the paper correctly treats it without the theorem.
- Theorem 1 (p. 197–198), for absolutely irreducible ψ, is stated for p ≥ d_1²d_2². Theorem 2 removes this restriction.

**B. R. Oberlin, A. Seeger, T. Tao, C. Thiele and J. Wright, A variation norm Carleson theorem, J. Eur. Math. Soc. 14 (2012), 421–464.** I read the TeX source of arXiv:0910.1555v2, not the journal text.
- Theorem 1.2: "Suppose r > 2. Then S extends to a bounded operator S: L^p → L^p(V^r) for r' < p < ∞." Here S\[f](ξ,x) is the integral of f^(η)e(ηx) over η<ξ on the real line. The variation is homogeneous.
- Hypotheses in (5.3): p=2 and r=ρ>2, so ρ'<2=p. The paper needs the supremum too. It is controlled because each primitive starts at zero. The data 1_K f^ are not smooth, and the approximation in lines 1314–1316 settles this.

Everything else is standard: Schur's test, Poisson summation, Parseval, Minkowski, and Lagrange interpolation.

## 5. Tests

The programs are in `programs/B`, the outputs in `programs/B/out`, and `programs/B/run_all.sh` runs everything. The norms in T2, T7 and T10 are lower bounds found by local maximisation. They can reveal a false claim, but they cannot prove a bound. No test can see exponents like 10^{-8}.

| No. | Program | What was tested | Result |
|---|---|---|---|
| T1 | t1 | Lemma 4.2, d=2,…,5, many primes | max \|W_p\| = 1.00, 1.98, 2.96, 3.30. The sum in (4.3) divided by p^{3/2} is at most 2.06, 6.30, 8.21, 11.86 |
| T2 | t2 | (4.4), both families, h up to 899 | norm/h^{1/4} between 0.45 and 2.72. For h=8,…,128 (powers of 2) the norm stays at 4.00 |
| T3 | t3 | (4.6), (4.7), separation, R ≤ 64 | the first count is at most 1.62A, the second at most 12R²/q(δ), and the separation is at least 1.11/(16R⁴) |
| T4 | t4 | Section 4.5, all translates for R ≤ 11 and squarefree ones for R ≤ 14 | all identities hold, at most τ(D)² triples |
| T5 | t5, t5b | L(ξ)M(λ) in Section 4.6, all cases at common primes | error at most 7·10^{-33}, and the sizes of L and M are as claimed |
| T6 | t11 | form of the multipliers for h ≥ R^ϑ, with p=2 and primes dividing h' and w; Gauss sums | 8,613 residue classes and 103,213 components, all as claimed |
| T7 | t6 | Proposition 4.1 with J=[0,H_R): squares R ≤ 32, squarefree squares and n³+n R ≤ 28, full group R ≤ 6 | R^{1/4} times the largest norm found lies between 0.93 and 1.47. No growth was found |
| T8 | t7 | Lemma 5.2 for nine polynomials | ‖K‖\_1/(2ρ) ≤ 0.984, (5.9) never violated and sometimes sharp, K multiplicative up to 5·10^{-17} |
| T9 | t8 | identity (5.11) for eight pairs (b,g) | relative error at most 6·10^{-14} |
| T10 | t9 | interval operator of Section 5: squares R ≤ 9, squarefree cubes R ≤ 9, cubes with H_R^+ R ≤ 5 | R^{1/4} times the norm is at most 2.08 |
| T11 | t12 | Möbius identity in (5.12); mn \| D and multiplicity | 200 random cases and 4.0 million pairs, all correct |
| T12 | t10 | decomposition in my second derivation | error at most 1.2·10^{-15} |

## 6. What I did not check

- Sections 1–3 and 6 (other readers). I only saw that Section 6 uses Lemmas 4.2 and 5.2 and Corollary 5.3 in the form proved here. At line 1811 it cites Corollary 5.3 for uniform Schwartz bounds. These stand in the proof (lines 1768–1771), not in the statement.
- The proofs inside the two cited theorems.
- The journal version of the variation norm theorem (I read arXiv v2).
- Numerical values of the implied constants. "Sufficiently large R" is very large in places. For example, lines 950–952 need R^{0.001} > 1600. This is harmless, because bounded R is covered by trivial bounds.
- I made no numerical test of (5.2), (5.4) or the final bound (5.12). For (5.12) I tested only the arithmetic.
