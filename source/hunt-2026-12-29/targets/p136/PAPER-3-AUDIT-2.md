# Second audit of the paper "Stability beyond the trivial time for all small solutions of the cubic Schrödinger equation on flat tori"

*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the paper `papers/p136-cubic-nls-flat-tori-all-small-data.tex`. It is about the version of the paper before the corrections (sha256 of the .tex `51ff0a181ceee807...`); line numbers refer to that version. The findings are carried out in the published version. The programs are in `checks/paper-3-audit-2`. No human has checked the paper or this report. sha256 of the original report: `116cd265b868be60158215f9575c11f3b5ae5efbf7ffb2bc42fabf879507bbe2`.*

**Object.** `p136-cubic-nls-flat-tori-all-small-data.tex`, 1244 lines, 29 pages, sha256 `51ff0a181ceee807e9d1c47d9452213593a637d33cdc3a6443e3f636a88f4da2` (as expected). The .tex compiles without warnings to the supplied PDF. "Line" means a line of this .tex. Numbers like (5.3) are those of the PDF.

**My part.** Sections 2.2 to 2.4, Lemma 3.2, Sections 5, 6 and 7. I went through them line by line five times and derived every estimate again. I also read the rest of the paper, and I derived Sections 3.1, 3.2, 4 and 8 again, because my part uses them. The literature belongs to the other agent, whose report I have not seen. I opened the published notes and the public reports on them only after my own opinion was fixed.

## 1. Verdict

**The paper as a whole: VALID WITH MINOR FIXES.**

I found no gap and no error in any proof. Theorem 1 (a), (b) and (c) are proved as stated. The fixes are corrections of wording; the texts are given in Section 2. Findings 1 and 2 matter most: a sentence on integrability in Section 1.6 is too strong, and a sentence of the abstract can be read as more than Theorem 1 says.

All constants may depend on the fixed data d, 𝖦 (with γ, τ), λ, C_0, ν. The table names every further dependence, and it says where a constant depends on less. O*(1) is the notation of the paper for quantities that are at most C(s,K)N^{c_0}, and therefore at most η^{-1/50} for small η.

| Statement | Dependence of the constants | Verdict |
|---|---|---|
| Abstract | none | VALID WITH MINOR FIXES (finding 2) |
| Theorem 1(a) | c: d, 𝖦, ν, a, β, not s; C_s, ε_s: also s, K_0 | VALID |
| Theorem 1(b) | s_0, s_1: d, τ and the case in (1.6); C, c, ε_0: s, K_0 | VALID |
| Theorem 1(c) | δ = 7^{-d}/(160(d+1)): d only; C_s, ε_s: s, a, β, K_0 | VALID |
| Table 1, Corollary 2 | as Theorem 1 and Proposition 8.1 | VALID |
| Sections 1.5, 1.6 | none | VALID WITH MINOR FIXES (findings 1, 3, 4) |
| (2.2) to (2.6), Section 2.3 | explicit numbers and s; existence: λ, C_0, s | VALID |
| Lemma 2.1, (2.8) | C: λ, C_0; η_0 and C_{s,R}: λ, C_0, s, R; nothing depends on B, 𝒢, D | VALID |
| Lemma 3.1 | c: 𝖦 with γ, τ | VALID |
| Lemma 3.2 | c_1: d, 𝖦 | VALID |
| Remark 3.3, Lemmas 3.4, 3.5 | none | VALID |
| Lemmas 4.1, 4.2 | p_d, ρ: d; C_2, R_0: d, 𝖦 | VALID |
| (4.1), Lemma 4.3 | C_s, c_s: s, d, 𝖦; M_0, c_2, c_3: d, 𝖦 | VALID |
| Proposition 4.4 | C_s: s, d, 𝖦, not K; C(s,K), η_0(s,K) | VALID |
| (5.1) to (5.4) | s_0: d, τ and the case in (1.6) | VALID |
| Lemma 5.1 | (i) C: d, 𝖦, λ, C_0, not N, s, R; (ii) O*(1): s, K | VALID |
| Lemma 5.2, (5.5) to (5.7) | bound for η: s, K | VALID |
| (5.8), (5.9), Lemma 5.3, Proposition 5.4 | s, K | VALID |
| Proposition 5.5 | s, K_0 | VALID |
| Lemma 6.1 | A = k√5: ν only | VALID |
| Proposition 6.2 | only the bound for η: s, K; uniform in J*, r, L, t_0, t_2 | VALID (one hypothesis is superfluous, finding 6) |
| Proposition 6.3 | c_4: d, ν; bound for η: s, K | VALID |
| Lemma 6.4 | C: d, 𝖦 | VALID |
| Proposition 6.5 | C_6: s, K; C_7: d, 𝖦; bound for η: s, K, not P, S, t_1 | VALID |
| Sections 7.1 to 7.4 | as Theorem 1 | VALID (finding 5 adds half a sentence) |
| Proposition 8.1 | c, ε_0: 𝖦, p, q, λ, C_0 | VALID |
| Proposition 8.2 | C_0 and F: d, 𝖦, λ | VALID, given [Iv26b, Corollary 2.1], which is quoted |
| Remarks 8.3, 8.4 | none | VALID |
| Remark 8.5 | none | VALID as a quotation of [Iv26c, Lemma 31.2]; I confirmed it in three exact examples and in a simulation |
| Provenance | none | VALID WITH MINOR FIXES (findings 1, 7) |

## 2. Findings

All are minor, and none changes the validity of a proof. The degree of seriousness is given in brackets.

**1. Section 1.6, line 247, and "Provenance", line 1162: the sentence on integrability is too strong.** [A remark that is not right as it stands; correct it before publication.] The paper says about the cancellation in degree six: "For d ≥ 2 it is not a consequence of integrability: by [Iv26c, Corollary 26.3] the cubic equation has no Birkhoff coordinates near zero ...". The corollary is quoted correctly, but it only concerns the equation for d ≥ 2. The identity of Lemma 3.4 for d ≥ 2 does follow from the case d = 1. There it is a consequence of integrability: this gives it for integer points, and by scaling and density for all real points.

Reason. In (3.5) the first factor depends only on φ. For d = 1, 𝖦 = 1 write 𝒩w = Re(ω̄w). Then the second factor is |ω|²(½ + cos(α_j + γ_l - 2 arg ω)), and

Σ_{j,l} ϱ²/D_jl = |ω|^{-2} R(φ) R(2 arg ω - φ), with R(φ) = Σ_{k=0,1,2} 1/(½ + cos(2πk/3 - φ)).

Here φ and arg ω are independent. So the identity for d = 1 says exactly that R ≡ 0, and R ≡ 0 is all that the proof uses for d ≥ 2.

Two public reports on Part 5 made this point before (AUDIT-PART-5-A, finding 2, and AUDIT-PART-5-C, finding 2), and the published note was changed (Section 27, Remark 2). I saw it there and derived it again. The paper still has the old wording. So the sentence in "Provenance" that the corrections of the reports "are carried out here as far as they concern the present text" is not yet true for this one point; with the change it is. Corrected text:

```latex
For $d\ge2$ the cubic equation itself has no Birkhoff coordinates near zero which are
tangent to the identity, on any flat torus \cite[Corollary~26.3]{N5}. But the identity
can be reduced to the one for $d=1$ (see \cite[Section~27, Remark~2]{N5}): the factor
which vanishes in the proof of Lemma~\ref{lem:vanish} depends only on the angle
$\varphi$, and neither on $\sG$ nor on $d$.
```

Optional: in line 255 ("What seems to be new") add after "Lemma 3.4 for d ≥ 2" the words "(the identity can be reduced to the known case d = 1)".

**2. Abstract, line 79.** [Wording; the abstract should not claim more than Theorem 1.] (i) The number s_1 is not explained. (ii) The exponents (s-s_1)/d and β/(2d) are those under (DC), that is, on almost every torus. But the abstract describes the weaker condition (A1), (A2). Under it alone the theorem gives (s-s_1)/(μ_2 d) and β/(μ_1 d). So the sentence can be read as stronger than what is proved. Corrected text:

```latex
We show that all small solutions are stable for longer than this trivial time
$\varepsilon^{-2\nu}$, $\nu\in\{2,3\}$. On almost every flat torus this is true for data
of size $\varepsilon$ in $H^s$ with large $s$ up to the time
$c\,\varepsilon^{-2\nu}(\log\frac1\varepsilon)^{(s-s_1)/d}$, where $s_1$ does not depend
on $s$; for data with ...
```

**3. Section 1.5 (2), line 232.** [Wording in the description of the ideas.] "In dimension d ≥ 2 two of them can be large" is true for d = 1 as well (Remark 3.3). The last sentence, "... in addition the product of two further modes which are not low", is unclear. It suggests that q_4 is not low, and without (DC) this is false. On the √2 torus (1.3) the monomial with n = (-176,43), (-1,0), (0,1) and m = (-124,73), (-53,-28), (0,-1) is resonant, with |q_1| ≈ 181, |q_3| ≈ 60 and |q_4| = 1. (Lemma 3.2 itself is right, also here.) Corrected text: "Two of them can be large." and

```latex
So every resonance with a high mode contains two high modes and in addition two further
modes for which the product $\abs{q_3}\,\abs{q_4}$ is large.
```

**4. Section 1.5 (5), line 238.** [Wording in the description of the ideas.] "It is this second step which needs the product |q_3||q_4| in (2)" is not accurate. In the proof of (b) the first step, for the actions, uses the product too, because S comes from Lemma 5.3(iii). Corrected text:

```latex
For data in $H^s$ both steps use the bound for the product $\abs{q_3}\,\abs{q_4}$ in (2),
and this bound determines the exponent in part~(b) of the theorem.
```

**5. Section 7.4, "Actions", line 1055.** [Half a sentence is missing in the proof of (c); harmless.] L is defined with an integer part. For d ≥ 2 a mode with |n| > L need not satisfy |n| ≥ c_4(log 1/η)^{1/d}; for example c_4(log 1/η)^{1/d} = 10.9, L = 10, |n| = √101. The estimate is still right, because (7.1) is a strict inequality. The text should say so:

```latex
\emph{Actions.} By~\eqref{eq:L} $L^d=\big(c_4^d+o(1)\big)\log\frac1\eta$ for $\eta\to0$.
So by~\eqref{eq:zsize} and the strict inequality~\eqref{eq:aprime} we have for small $\eta$
```

**6. Proposition 6.2, line 831.** [Optional.] The hypothesis |J*| ≤ |J(t_0)| is never used. It can be deleted.

**7. "Provenance", from line 1162.** [Information; no change of text needed now.] When I began, Part 5 and its reports were not public. Since the commit 2b08191f of 03:55 UTC they are, so the sentence is true now. All quotations of Part 4 and Part 5 in the paper agree with the published files. The placeholder in lines 1171 and 1172 is intended and has to be replaced before publication.

## 3. The most delicate points

**(a) Lemma 2.1.** Correct.
- *Orders.* A term of degree 2q carries the factor η^{q-1}. Step j changes only the degrees 2q ≥ 2j, and the part of degree 2j only by removing the monomials of 𝒢.
- *Number of terms and loss.* |ad^k P|/k! ≤ (2j(j-1))^k · binom(i+k-1, k) · |χ|^k |P|, and |χ| ≤ DA^{j-1}. For given q there are at most q pairs (i,k), and one more term from the integral. So one step replaces A by CDA.
- *Powers of D.* Before step j we have A ≤ CD^{j-2}. The generating function has the size (ηD^ν)^{j-1}, because 1 + (j-2)(j-1) ≤ ν(j-1) for j = 2, 3, 4 (for ν = 3 this is 1 ≤ 3, 3 ≤ 6, 7 ≤ 9). The remainder has D^{ν(ν+1)}.
- *Domain.* Φ maps {|z| < 2R} into {|z| < 3R}, and Φ^{-1} maps {|z| < R} into {|z| < 2R} (norm in ℓ¹). This is what both uses need: B = ℤ^d with D = 1 in Section 4, and B = B_N with D = CN^{2τ} in Section 5. R is fixed by s and K, and then η is small.
- *(2.8)* is right for smooth solutions, with weights up to ⟨n⟩^{2s}.

**(b) Lemma 5.1.** Correct.
- For ν = 3 the terms after the first step are, in degree six, F_6 + ½{H_4,χ_2} + ½{h_0,χ_2}, and in degree eight F_8 + {F_6,χ_2} + ⅓{{H_4,χ_2},χ_2} + ⅙{{h_0,χ_2},χ_2}; the second step adds {h_0,χ_3}. Brackets of h_0 with non-resonant monomials contain no resonant ones.
- *What remains.* The trivial part h_1^0(J), the part h_1', and the resonant part g of degree eight. All contraction indices are at most 3x, so the coefficients of g are at most Cx^{4τ}.
- *Why degree six vanishes in spite of the cut-off.* The coefficient is a sum over nine contraction indices n_{j'} + n_{j''} - m_l, and the cut-off omits those outside of B_N. If all six indices are at most N/3, nothing is omitted, and Lemmas 3.4 and 3.5 give 0. Otherwise the sum can be incomplete and different from 0. An exact computation shows that this does happen, so h_1' is really there. But then |q_1| > N/3 and |q_2| ≥ N/21, and the vector field of h_1' is at most O*(1)N^{-(s-d/2)}. It goes into the error ζ.

**(c) Lemma 5.3 and Proposition 5.4.** Correct.
- N = η^{-64/(ρs)}, N_1 = N^{1/4}. The error is |ζ| ≤ η^{64/ρ-1}, and N_1^{2s} = η^{-32/ρ}, so N_1^{2s}|ζ| ≤ Cη^{32/ρ-1} with 32/ρ ≥ 256. With N^{2s} = η^{-128/ρ} the estimate would fail. So the high modes must be taken from N_1 on. There Proposition 4.4 gives N_1^{-(ρ/2)(s-d/2)} ≤ η^4, because s ≥ d.
- Lemma 3.2 is used for the pair (q_3,q_4) after cancellation, and this is the pair in 𝒮_x. The sum in (iii) converges because σ + (s-s_2) = s - d/2 - 1.

**(d) Sections 6.1 to 6.3.** Correct.
- *The point J\*.* The Gram determinant of independent integer vectors is at least 1. So the radius grows at most by A^{#B_L} ≤ η^{-1/8}.
- *Definiteness.* The only quadratic form that has to be definite is |J-J*|² itself. The condition λ ≠ 0 is needed, its sign is not: on Σκ_n = 0 the frequencies are -λκ·J.
- *Approximate integral.* It is |J-J*|² - (2η^{ν-1}/λ)(g-G). The denominators in G are at least kr/2, and |∂ψ_κ| ≤ 8/r. All errors are at most η^{ν+1}O*(1)/r.
- *Exit time.* r²(1 + η^{0.4} + ½) < (9/4)r², so the solution cannot leave the ball during a step.
- *Iteration.* Every complete step uses ∫ϖ ≥ ½η^{1/4}, so there are finitely many. The number of steps does not enter the bound.

**(e) Section 6.4.** Correct. P and S are chosen after s and K, as functions of L. The threshold for η in Proposition 6.5 is uniform in P ∈ [η^{1/100}, 1], S ≥ 0 and t_1 ≤ η^{-ν-0.1}. There is no circle: the bound for S is required only as long as Δ ≤ L^{-2-d/2}P.

**(f) Section 7.** Correct. The table is in Section 4. The exponent in (b) comes from (s_2-s_1)/μ_2 + d/2 = 0, so (s-s_1)/(μ_2 d) is right. Theorem 1(b) says that s_0 and s_1 depend only on d and τ. This is right although (1.6) has two cases, because one can take the larger of the two values. In (c), δ = 7^{-d}/(160(d+1)) depends only on d. The final times follow from log(1/η) = 2 log(1/ε) and L ≥ ½c_4(log 1/η)^{1/d}.

**(g) Order of the constants.** No constant is used before it is chosen, and none depends on ε.
- First s_0 and c_4, then s.
- (b): K from C_8(s) and K_0; then c_7 from C_9(s,K) and C_6(s,K); then η.
- (a): a_1 and a_2 from a, β, c_1, c_4, not from s; then K = 2K_s; then η.
- (c): c_8 and δ_1 from d; then K = 2K_s; then η.

**(h) Attempts to refute the theorem.** None succeeded; see Section 5.

**(i) Form.** The author line is exactly `\author{Curated by Paata Ivanisvili}`, and the PDF metadata agree. There is no affiliation, address or e-mail. The abstract and "Provenance" say that the proofs were generated using Grok Bot using Grok Build and that no human has checked them. The only comment in the .tex is the intended placeholder. After findings 1 and 2 the abstract and the introduction claim nothing that is not proved or marked as a quotation.

**Readability.** An expert can follow the paper at first reading. The unclear or superfluous passages are those in findings 1 to 6.

## 4. Table of the exponents

I checked all entries, and all inequalities between powers of η and L in Sections 5 to 7, with exact fractions for d = 1, ..., 7, both conditions on the torus, ν = 2, 3 and several values of τ, ρ, s (540 cases, no failure). Constants that depend on s and K are omitted except where they matter.

| | (b) | (a) | (c) |
|---|---|---|---|
| T | c_7 η^{-ν} L^{(s-s_1)/μ_2} | η^{-ν} exp(a_2 L^{β/μ_1}) | η^{-ν-δ_1} |
| P, or bound for 𝒯_L(0) | C_s K_0² L^{-2(s-1)} | exp(-a_1 L^β) | η^{3c_8} |
| S | L^{-(s-s_2)/μ_2} | exp(-2a_2 L^{β/μ_1}) | not needed |
| η^ν T L^{d/2} S | c_7 L^0 | L^{d/2} exp(-a_2 L^{β/μ_1}) | not needed |
| Δ | L^{-2-d/2} P | L^{-2-d/2} P | 3η^{1/8} |
| Y | L/7 | P^{-1/(4s)} | η^{-c_8/(2s)} |
| part (I) | C_s K_0² | L^{2s+d/2} P | L^{2s+d/2} η^{1/8} |
| part (II) | empty | P^{1/2} | η^{c_8} |
| part (III) | c_7 L^{-d/2} | exp(a_2 L^{β/μ_1} - (a_1/8μ_2) L^β) | η^{3δ_1} |
| part (IV) | C_s K_0² + η^{1/2} | η^{1/2} | η^{1/2} |
| result, divided by ε² | L^{-2(s-s')} | exp(-(a_1/16μ_2) L^β) | η^{2δ_1} = ε^{2δ} |

Here c_8 = 7^{-d}/20, δ_1 = c_8/(16(d+1)), δ = 2δ_1. With τ = max(1, d(d+1)/2) the numbers are:

| d | condition | μ_1, μ_2 | σ | s_2 | s_1 | δ |
|---|---|---|---|---|---|---|
| 1 | (DC) | 2, 1 | 8 | 19/2 | 10 | 1/2240 |
| 2 | (DC) | 2, 1 | 24 | 26 | 27 | 1/23520 |
| 2 | (A1), (A2) | 3, 3/2 | 36 | 38 | 79/2 | 1/23520 |
| 3 | (DC) | 2, 1 | 48 | 101/2 | 52 | 1/219520 |
| 3 | (A1), (A2) | 4, 2 | 96 | 197/2 | 203/2 | 1/219520 |

## 5. Attempts to refute the theorem

These are numerical or exact tests. They are evidence, not proof.

- **Exact solutions.** Plane waves have constant actions. Data on a line a + ℤb reduce to the integrable equation for d = 1. Data on a coset of a sublattice reduce to the same problem with the metric MᵀGM, which inherits (DC), (A1), (A2). No contradiction.
- **Near resonances.** I took the metric G = [[1, h/2], [h/2, 2^{2/3}]] with h = 0.02 and h = 0.005, so that the quartet {0, p, q, p+q} is almost resonant with the divisor h, and integrated the full cubic equation up to the time 20ε^{-2}. For ε² ≪ h the actions change by 4|λ|ε⁴/h. For ε² of the size h or larger there is an exchange of the order ε². So ε_0 must depend on γ, as the theorem says. Metrics for which this happens at infinitely many scales violate (A2) and (DC).
- **d = 1, F = 0.** The equation is integrable; the theorem is true there and much weaker than what is known.
- **Upper bound.** Proposition 8.2 is consistent with the times in (a), (b) and (c).
- **Resonances of degree six, full cubic equation on 32 × 32 modes, data on an exact resonance with κ·J = 0.** On a (DC) torus the drift of the actions is only of the order ε⁸, as Lemma 3.4 predicts. On the √2 torus the resonance of Remark 8.3 gives drift/ε⁶ = 5.61 and 11.20 at ε = 0.05; the coefficient λ²/6 predicts 5.68 and 11.36.
- **Resonances of degree eight on the (DC) torus.** The drift divided by ε⁸κ_n, extrapolated to ε = 0, is 12.55 for the resonance of Remark 8.5 (predicted 12.56), and 5.185 for a hexagon times actions (predicted 5.182), with the right signs for λ = ±1. This confirms the factors ⅓ and ⅙ in Lemma 5.1 and the coefficient in Remark 8.5.
- **Lemma 3.2.** I enumerated all resonances of degree six with |q_3| ≤ 6 for d = 2 (569240 under (DC), 4840304 on the √2 torus), and all resonances with indices up to 40 (degree six) and up to 16 (degree eight) for d = 1. The index q_4 is never 0, and with x = |q_1| the quotients x/(|q_3||q_4|)^{μ_2} stay bounded (at most 3 under (DC), at most 8.1 on the √2 torus). A random search in degree eight for d = 2, 3 gave no growth either.

## 6. Second derivations of the two most critical steps

### A. Proposition 6.2, by energy, mass and a linear form

Write [f] = f(z(t)) - f(z(t_0)).

1. Let E' = h_0 + ηh_1^0 + η^{ν-1}g. All three parts commute with Λ, so dE'/dt = η^{ν+1}{E',Q} + dE'(z)ζ = η^{ν+1}O*(1). (The full energy would give only η^ν O*(1), because {Λ,Q} ≠ 0. So the truncated energy is needed.)
2. The mass ℳ is conserved up to ζ, because g and Q are gauge invariant. As h_0 = λℳ² - (λ/2)|J|², this gives [|J|²] = (2/λ)(η[h_1^0] + η^{ν-1}[g]) + η^{ν+1}O*(1)(t-t_0), and |η[h_1^0]| ≤ ηO*(1)r.
3. d/dt(J*·J) = -iη^ν Σ_κ (κ·J*)g^κ + η^{ν+1}O*(1). For |κ·J*| > 2kr let φ_κ(t) = g^κ(z(t)). Then φ_κ' = -iλη(κ·J)φ_κ + ρ_κ with Σ|ρ_κ| ≤ η²O*(1), so -iη^ν(κ·J*)φ_κ = (η^{ν-1}/λ)ψ_κ(φ_κ' - ρ_κ). Integrate by parts in t. Since |ψ_κ'| ≤ (8/r)|J'| ≤ η^ν O*(1)/r, the result is (η^{ν-1}/λ)[G] + η^{ν+1}O*(1)(t-t_0)/r, because 2ν-1 ≥ ν+1.
4. The remaining harmonics have 0 < |κ·J*| ≤ 2kr and |q_1| > L. They contribute at most 4krη^ν ∫θ_L to -2[J*·J].
5. |J-J*|² = |J|² - 2J*·J + |J*|². The sum is (6.3), up to a further term η^{0.9}r, which changes nothing in Proposition 6.3.

### B. Lemma 3.2 under (DC)

Let sym(a,b) = a⊗b + b⊗a. Then √2|a||b| ≤ |sym(a,b)| ≤ 2|a||b|. Let x = |q_1|, b = |q_3|, y = |q_4|, σ_1 = 1, σ_2 = -1, α' = Σ_{i≥4}σ_iq_i and E = Σ_{i≥4}σ_i q_i⊗q_i. So |α'| ≤ 5y and |E| ≤ 5y².

- If σ_3 = 1, then q_2 = q_1 + q_3 + α', and the quadratic relation becomes sym(q_1,q_3) = E - α'⊗α' - sym(q_1+q_3, α'). Hence √2xb ≤ 30y² + 20xy ≤ 50xy, so b ≤ 36y.
- If σ_3 = -1, then q_1 = q_2 + q_3 - α' and sym(q_2,q_3) = sym(q_2+q_3, α') - α'⊗α' - E. In the same way √2|q_2|b ≤ 50|q_2|y, so b ≤ 36y.
- In particular y = 0 would give b = 0 and q_1 = q_2, which is excluded. So y ≥ 1.
- With α = q_1 - q_2 ≠ 0 we have |α| ≥ 1, |α| ≤ 6b and √2x|α| ≤ 6b² + 6b|α|. Hence x ≤ 9b² ≤ 324by.
- If σ_1 = σ_2, the trace of the quadratic relation gives x² ≤ 6b², so x ≤ 2.5b. If moreover y = 0, then q_3 = q_1 + q_2 and sym(q_1,q_2) = 0, which is impossible. So y ≥ 1 and x ≤ 2.5by.

This is the lemma with μ_1 = 2 and μ_2 = 1. The enumeration agrees: the largest quotient |q_3|/|q_4| is 5 in degree six (d = 1, 2) and 8 in degree eight (d = 1).

## 7. Programs

All programs are in the folder `checks/paper-3-audit-2`: `exponents.py` (exponents), `lemma32_*.cpp`, `low_q4.cpp` and `second_derivation_B.py` (Lemma 3.2, finding 3), `nf_exact.py` and `nf_octic.py` (normal form in exact arithmetic), `reduction_d1.py` (finding 1), `lemma61_check.py`, `onestep_check.py` (Proposition 6.2), `simulate_sextic.py`, `simulate_octic.py`, `near_resonance.py` (full equation).

I also ran the test programs of the writer (`checks/paper-3`). Their output is as claimed.

## 8. Limits of this audit

- I did not check the literature. That is the task of the other agent.
- I did not prove the quoted results again: [Iv26b, Corollary 2.1], and from [Iv26c] Proposition 30.4, Corollary 26.3 and the general form of Lemma 31.2. Theorem 1 uses none of them.
- I derived Sections 3.2, 4 and 8 again as input for my part and found no error, but they are the other agent's part.
- Repeated readings by the same agent are not independent of each other. No human has checked this report.
