# First audit of the paper "Stability beyond the trivial time for all small solutions of the cubic Schrödinger equation on flat tori": abstract, Sections 1–4, Section 8, "Provenance"

*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the paper `papers/p136-cubic-nls-flat-tori-all-small-data.tex`. It is about the version of the paper before the corrections (sha256 of the .tex `51ff0a181ceee807...`); line numbers refer to that version. The findings are carried out in the published version. The programs are in `checks/paper-3-audit-1`. No human has checked the paper or this report. sha256 of the original report: `13c2cec0c12c978034a045d329a4513e02239e63ff4c9fa6c277cffd193f7dcb`.*

**Object.** `p136-cubic-nls-flat-tori-all-small-data.tex`, sha256 `51ff0a181ceee807e9d1c47d9452213593a637d33cdc3a6443e3f636a88f4da2`, 29 pages. The supplied PDF has the same text as a fresh compilation of the `.tex`.

**Scope.** The abstract, Sections 1 to 4, Section 8 and "Provenance" line by line. I also re-derived all of Sections 5 to 7, because Theorem 1 cannot be judged without them.

**Auditor.** An AI agent, 31 December 2026. No human took part.

Line numbers are those of the `.tex`; numbers of statements and formulas are those of the PDF.

## 1. Verdict

**The paper as a whole: VALID WITH MINOR FIXES.**

I found no mathematical error and no gap in any numbered statement. All corrections concern wording, credit or precision, and no proof uses a sentence that has to be changed. The most important one is F1: the sentence "For d ≥ 2 it is not a consequence of integrability" (line 247) claims more than is proved. Read literally it is wrong, because the identity of Lemma 3.4 in dimension d ≥ 2 follows from the identity in dimension one.

Corrected texts for F1 to F13 were given to the author.

## 2. Verdict for each statement

| Statement (lines) | Verdict | What I re-derived |
|---|---|---|
| Abstract (79) | VALID WITH MINOR FIXES | compared with Theorem 1, Props. 5.5, 8.1; F2, F3, F4 |
| 1.1 (86–91) | VALID | quotations from [BC] checked |
| 1.2 (93–140) | VALID WITH MINOR FIXES | see 4(a); F5 |
| Theorem 1 (151–174), proofs in Section 7 | VALID | see 4(b); F9 concerns wording only |
| Table 1, remarks, upper bounds, 1.4 (176–217) | VALID | exponents recomputed; statements on [P136a], [P136b], [N5] compared with the texts |
| Corollary 2 (199–205, 1105–1107) | VALID | (i) from Prop. 8.1; (ii) from algebraic ⇒ (A2), μ_1 ≤ d+1, ν ≥ 2 |
| 1.5 (219–238) | VALID WITH MINOR FIXES | F6 |
| 1.6 (240–255) | VALID WITH MINOR FIXES | F1, F7, F11, F12, F13 |
| 1.7, 1.8 (257–266) | VALID | |
| 2.1–2.3 and (2.1)–(2.7) (268–326) | VALID | signs of all brackets, constants 2j\|P\|, (2j)^{s+2}\|P\|, 2jj'\|P\|\|P'\|, time reversal, local existence |
| Lemma 2.1, (2.8) (337–365) | VALID | one step A → CDA; number of pairs (i,k); 1+(j−2)(j−1) ≤ ν(j−1) for 2 ≤ j ≤ ν+1; convergence; commutation with rotations |
| Lemma 3.1 (371–386) | VALID | S = p⊗q+q⊗p, Ω = 2⟨𝖦p,q⟩, \|S\| ≤ 8x² |
| Lemma 3.2 (395–443) | VALID | both cases, all signs; second derivation in Section 6 |
| Remark 3.3 (445–451) | VALID | sums, S = 0, sharpness of both exponents |
| Lemma 3.4 (456–496) | VALID | every step; two further proofs in Section 6 |
| Lemma 3.5 (504–523) | VALID | signs, 36 orders, each pair four times, two equal sums; second derivation in Section 6 |
| Lemma 4.1 (532–548) | VALID | Gram determinant ≥ g_-^r, Cramer, r_{e+1} ≥ r_e+1 |
| Lemma 4.2 (550–568) | VALID | ρ(p_d+1) = 1/4, first exit from the ball, case \|n\| < R_0 |
| Weights and (4.1) (570–578) | VALID | c_3, M_0 independent of s |
| Lemma 4.3 (580–593) | VALID | same sign / different clusters / same cluster |
| Prop. 4.4 (597–618) | VALID | see 4(e) |
| Lemmas 5.1, 5.2, 5.3, Props. 5.4, 5.5 (646–790) | VALID | factors 1/2, 1/2, 1/3, 1/6; contraction indices ≤ 3x; all exponents of η |
| Lemma 6.1, Props. 6.2, 6.3, Lemma 6.4, Prop. 6.5 (803–937) | VALID | Gram determinant, ψ ∈ [4/7,4], ∂ψ ≤ 8/r, sum over the steps, bootstrap |
| Prop. 8.1 (1081–1103) | VALID | change of \|u_0\|² = 4λε⁴t + O(ε⁶t + ε⁶t²) |
| Prop. 8.2 and comparison (1111–1129) | VALID, relative to [P136b, Theorem 2, Corollary 2.1] | reduction to the circle, λ/g, time/g; the quoted theorem was not re-proved |
| Remark 8.3 (1133–1143) | VALID WITH MINOR FIXES | matrix D, sum −3, λ²/6; F8 |
| Remark 8.4 (1145–1147) | VALID | new terms in h_1^0 and g followed through Lemma 5.1 |
| Remark 8.5 (1149–1159) | VALID | S = 0; the value is ≠ 0 by (A1) and Cauchy–Schwarz; formula confirmed exactly in 21 examples |
| Provenance (1161–1172) | VALID WITH MINOR FIXES | F1, F10; the placeholder is intended |

## 3. Findings

### Should be corrected

**F1. Line 247 (1.6), with lines 255 and 1162. Important wording; wrong if read literally.**
Text: "For d ≥ 2 it is not a consequence of integrability: by [N5, Corollary 26.3] the cubic equation has no Birkhoff coordinates near zero which are tangent to the identity".
- Corollary 26.3 says that the *equation* in dimension d ≥ 2 has no *real analytic* Birkhoff coordinates of this kind. It says nothing about the origin of the *identity*.
- The identity for d ≥ 2 follows from the one for d = 1 (Section 6, A2), and that one belongs to the integrable equation on the circle.
- The three audits of Part 5 raised this point, and the published Part 5 has been corrected there. So line 1162 ("their corrections are carried out here as far as they concern the present text") is not yet true.

Correction: new sentences in line 247, half a sentence in line 255, and an unnumbered paragraph "Reduction to dimension one" after the proof of Lemma 3.4. No number changes.

**F2. Abstract, line 79. Minor.** "We assume that no two nonzero frequencies are orthogonal, together with a Diophantine condition" reads like (A1) and (A2). The times stated afterwards, with the exponents (s−s_1)/d and β/(2d), are proved only under (DC). Under (A1) and (A2) the exponents are (s−s_1)/(μ_2d) and β/(d(d+1)). Correction: "We show that **on almost every flat torus** all small solutions are stable …".

**F3. Abstract, line 79. Minor.** "analytic" is less than what is assumed. The class 𝒫(C_0) requires bounded coefficients; analytic terms with derivatives of u are excluded. Correction: "analytic, **with bounded coefficients**, and invariant …".

**F4. Abstract, line 79. Very minor.**
- "the trivial time, up to which … the actions change by o(ε²)": Prop. 5.5 gives o(ε²) only for |t| ≪ ε^{−2ν}. Correction: "**before** which".
- Last sentence on orthogonal frequencies, "nothing better is true for all small data": Prop. 8.1 concerns the actions, not the norm. Correction: "**for the actions** nothing better …".

**F5. Line 104. Very minor.** The numbers φ_k must be real, otherwise F is not real valued. Added.

**F6. Line 232, idea (2). Minor.** "… contains two high modes and in addition the product of two further modes which are not low" is not correct under (A1), (A2). On the torus (1.3) let a+b√3 = (2+√3)^k. Then n = ((2+a,b),(2+a,−b),(0,0)), m = ((2+2a,0),(1,0),(1,0)) is resonant for every k, with three high modes and |q_4| = 1. Lemma 3.2 itself is right. Correction: "contains two high modes, and the product of the moduli of the next two indices is large as well".

**F7. Line 247. Minor; credit.** For d = 1 the vanishing was stated before [BFG] and [JM], as the result of a computation:
- J. Laurie, U. Bortolozzo, S. Nazarenko, S. Residori, arXiv:1110.4644v2 (23 October 2012), Phys. Rep. 514 (2012), 121–175, Appendix D, p. 76: "We verified that this is indeed the case by using parametrization (E.1) and utilizing the Mathematica package."
- A. I. Dyachenko, D. I. Kachulin, V. E. Zakharov, preprint, 12 November 2012 ([PDF](https://www.fieldsinstitute.ca/programs/scientific/12-13/mathofoceans/wavedynamics/Zakharov2.pdf)), end of Section 2, on the Schrödinger equation: "simple calculations end up with T = 0, as it must be for integrable system" (T is the six-wave amplitude).

For the equation in ℝ^d, d ≥ 2, V. E. Zakharov and E. I. Schulman, Physica D 29 (1988), 283–320, Section 4, after (4.2), say that it "cannot possess any additional integral of motion with quadratic main part". I read these places. The author should open them before taking the text over.

**F8. Line 1142 (Remark 8.3). Minor.** "The coefficient" is here the symmetric one, λ²/6. In Remark 8.5 (line 1155) it is the sum over all orders. With the second convention the value here is 18·λ²/6 = 3λ², which is what [N5, Prop. 26.1(ii)] states. Both numbers are now given.

**F9. Lines 998 and 1046–1074 (7.3, 7.4). Minor.** The constants C(s), C(s,K) and "small η" depend there also on a, β, K_0. Theorem 1 says so, the proof does not. One sentence is added.

### Optional

- **F10. Line 1164.** Further proofs of Lemma 3.4 are now public: `AUDIT-PART-5-A.md`, Section 4, and `AUDIT-PART-5-C.md`, Section 3. Added.
- **F11. Line 249.** For almost every profile the exact place is [BCGW, Corollary 1.6], in addition to Theorem 1.1. Added.
- **F12. Line 251.** [CF, Theorem 1.1] treats one explicit polynomial, 1 + 2cos x_1 + 2cos x_2; the text has the plural. Changed.
- **F13. Line 245.** R. Feola, R. Montalto, arXiv:2103.10162v1 (18 March 2021), J. Differential Equations 312 (2022), 276–316, Theorem 1.1: Schrödinger equations with certain quadratic nonlinearities with one derivative, every flat torus, almost every mass, all small data, time cε^{−2}. The mass is an external parameter, so this does not touch the novelty. One sentence is added.
- **F14. Line 163.** s_1 depends also on the case in (1.6). The statement is true as written (take the larger value). No change.
- **F15. Hypotheses which are not used.** (A2) is not used in Lemma 3.2; (A1) is enough. |J*| ≤ |J(t_0)| is not used in Prop. 6.2, because |J−J*| ≤ 3r/2 < 2. Harmless.
- **F16. Line 209.** That the power 6 cannot be improved for all F rests only on [N5, Prop. 30.4]. The paper says this correctly. I compared the quotation, but did not re-prove the proposition.
- **F17. Further references, only if wanted:** Bernier–Grébert, arXiv:2203.05799v2 (random multiplier, low regularity); Yu–Li, arXiv:2610.29307v1 (circle, external parameters, all small data); [SW, Remark 8] on the term of order six for rectangular tori.

## 4. The most delicate points

**(a) Section 1.2.** Correct.
- (DC) ⇒ (A1) and (A2), since 2⟨𝖦p,q⟩ = tr(𝖦S) with S = p⊗q+q⊗p ≠ 0.
- (DC) holds almost everywhere: the coefficient vector of tr(𝖦S) has length ≥ |S|, and Σ|S|^{−τ−1} converges exactly for τ > d(d+1)/2 − 1. The map M ↦ (MᵀM)^{−1} is a submersion.
- The example with θ = 2^{1/3} satisfies (DC) with τ = 2 (norm of an algebraic integer; the form is positive definite).
- Algebraic entries give (A2) with τ = max(1, d_0−1).
- The torus (1.3) satisfies (A1) and (A2), and S = diag(3,−1) violates (DC).
- "Trivial time": (1.5) is correct, and Prop. 5.5 proves what is announced.

**(b) Theorem 1.** Sections 4 to 7 prove all three parts with the stated quantifiers.
- (a) The numbers a_1, a_2 and hence c do not depend on s. Only C_s and ε_s do.
- (b) L^{(s_2−s_1)/μ_2+d/2} = 1 by the choice of s_1. The order of the choices is K, then c_7, then η, and K does not depend on c_7.
- (c) c_8 = 7^{−d}/20, δ_1 = c_8/(16(d+1)), so δ = 2δ_1 = 7^{−d}/(160(d+1)). This depends only on d. The threshold a > 3^d log((2ν+2)√5) is what (7.1) needs.
- Existence: the solution continues as long as ‖v‖_s ≤ K, and the bootstrap gives ‖v‖_s < K. For general data in (b) the approximation by Π_M v(0) is correct.
- All data of the class are allowed. No arithmetic condition on the actions is hidden.

**(c) Lemma 3.2.** Correct in degree six and eight.
- Under (DC): |α| ≤ 6b²/((√2−3/8)x) ≤ 5.8b²/x < 3b/8 for b < x/16, hence y ≥ b/8 and by ≥ x/47.
- In general: (3.3), then x ≤ Cb^{d+1} and x ≤ C(by)^{μ_2}, with the cases d ≤ 3 and d ≥ 3.
- Under (DC) even |q_4| ≥ c x^{1/2} holds (Section 6, B). The paper does not need this.

**(d) Lemmas 3.4 and 3.5.** Correct, also for repeated indices and when the inner index equals an outer one. The coefficient is −(λ²/18)Σ1/D_jl over the pairs with inner index in B. An additional F without terms of degree six changes nothing in degree six: F_8 enters first in degree eight, and ½{h_0,χ_2} has no resonant monomials. Lemma 3.4 holds for every real symmetric 𝖦, also indefinite.

**(e) Section 4.** Correct.
- Only monomials with |Ω| ≥ 1 are removed. So D = 1, the generating functions have bounded coefficients, their flows are bounded on H^s, and no derivative is lost.
- What remains has |Ω| < 1. If it changes W, Lemma 4.3 gives |κ·w| ≤ C_s|p_1|^s|p_2|^s and |p_3| ≥ c_2M^{ρ/2}. This is the only place where the clusters enter.
- C_s in (4.4) does not depend on K. C(s,K) and η_0(s,K) do not depend on M and t_1.
- The proposition holds for every flat torus and every real λ, for every time interval on which ‖v‖_s ≤ K.

**(f) Section 8.** All claims are true. Prop. 8.1 holds for both signs of λ. Remark 8.3: Σ1/D_jl = 2 − 5/2 − 5/2 = −3. Remark 8.5: exact in 10 random examples with d = 2 and 11 with d = 3.

**(g) Literature.** See Section 8. No claim of novelty is too strong, with the addition in F1 (the identity reduces to the known case d = 1).

**(h) Form.** The author line is exactly "Curated by Paata Ivanisvili". There is no affiliation, address or e-mail, also not in the PDF metadata. The folder named in line 1162 is public. Abstract and Provenance say that the proofs were generated using Grok Bot using Grok Build and that no human has checked them.

## 5. On what the constants depend

| Place | Dependence |
|---|---|
| Lemma 2.1 | C: λ, C_0. η_0, C_{s,R}: λ, C_0, s, R. Not on B, 𝒢, D |
| Lemma 3.1 | c: γ, τ |
| Lemma 3.2 | c_1: d, 𝖦. Not on λ, γ, τ |
| Lemmas 3.4, 3.5 | no constants, except λ in (3.7) |
| Lemmas 4.1, 4.2 | p_d, ρ: d. C_2, C_3, R_0: d, 𝖦 |
| (4.1), Lemma 4.3 | M_0, c_2, c_3: d, 𝖦, not s. C_s, c_s: s, d, 𝖦 |
| Prop. 4.4 | C_s: s, d, 𝖦, not K. C(s,K), η_0(s,K): also λ, C_0. Not on M, t_1 |
| Section 5 | s_0: d, τ. In Lemma 5.1(i) C does not depend on N, s, R. Prop. 5.5: first K, then c, then η |
| Section 6 | c_4: d, ν. C_7: d, 𝖦. C_6: s, K. "Small η" does not depend on P, S |
| Theorem 1 | see 4(b). δ: only d |
| Prop. 8.1 | c, ε_0: λ, C_0, p, q, 𝖦 |

Here "λ, C_0, d, 𝖦" (with γ, τ) are the parameters which the paper allows in every constant (line 277). No constant is used before it is chosen.

## 6. Second derivations of the two most critical steps

### A. The cancellation in degree six (Lemmas 3.4 and 3.5)

By (3.5), Σϱ²/D_jl = R(φ)·R', where R(φ) = Σ_k 1/(½+cos(2πk/3−φ)) and R' is the second sum. So everything rests on R ≡ 0.

**A1, telescoping.** We have ½+cos θ = −2 sin(θ/2+π/3) sin(θ/2−π/3). With h(θ) = cot(θ/2−π/3), which has period 2π, this gives

1/(½+cos θ) = −(1/√3)·[h(θ) − h(θ+4π/3)].

The sum over θ, θ+2π/3, θ+4π/3 is zero, because the three values of h are permuted.

**A2, reduction to d = 1.** Take n_j = ϱ cos α_j, m_l = ϱ cos γ_l and 𝖦 = 1. Then a = b = ½ in (3.5), and because R is even, Σϱ²/D_jl = R(φ)². No new denominator vanishes. So the identity for d = 1 gives R(φ) = 0, and this is all that is needed for every d and every 𝖦. For d = 1 there is a proof in two lines ([SY, Section 5.2]): Π(ξ−n_j) and Π(ξ−m_l) differ by a constant c, so (m_l−n_j)D_jl = c ≠ 0, and cΣ1/D_jl = Σ(m_l−n_j) = 0.

**A3, the factor −λ²/18.** Let p = n_j'+n_j''−m_l be the inner mode. The terms of H_4 with z_p are A z̄_p + B z_p, where A = 2λz_{n_j'}z_{n_j''}z̄_{m_l} and B = 2λz_{n_j}z̄_{m_l'}z̄_{m_l''}. The forced equation gives z_p = A/(ω_{n_j'}+ω_{n_j''}−ω_{m_l}−ω_p) = −A/(2D_jl). The effective term is −AB/(2D_jl) = −(2λ²/D_jl)·(monomial). Divided by the 36 orders this is −λ²/(18D_jl), as in (3.7).

### B. The arithmetic of the resonances (Lemma 3.2)

Let x, b, y be the moduli of q_1, q_3, q_4, σ_1 = 1, α' = Σ_{i≥4}σ_iq_i and R_2 = Σ_{i≥4}σ_i q_i⊗q_i. So |α'| ≤ 5y and |R_2| ≤ 5y². Let S = 0.

- **σ_2 = −1, σ_3 = −1.** From q_1+α' = q_2+q_3 one gets (q_1−q_2)⊗(q_1−q_3) + transpose = α'⊗α' − R_2. Its norm is at most 30y². Both factors on the left are nonzero integer vectors, so |q_1−q_3| ≤ 30y²/√2 ≤ 21.3y², and x ≤ b + 21.3y².
- **σ_2 = −1, σ_3 = +1.** Now (q_1−q_2)⊗(q_2−q_3) + transpose = −α'⊗α' − R_2 and q_2−q_3 = q_1+α'. So x ≤ 21.3y² + 5y ≤ 26.3y².
- **σ_2 = +1.** The trace of S = 0 gives x² + |q_2|² ≤ b² + 5y² ≤ |q_2|² + 5y², so x ≤ √5·y.

So always x ≤ b + 26.3y², and therefore b ≥ x/2 or y² ≥ x/54. Hence by ≥ x/54 and b² ≥ by. This is Lemma 3.2 with μ_1 = 2, μ_2 = 1. Since |q_2| ≥ x/7, the same formulas give |q_4| ≥ c x^{1/2}.

Under (A1) alone, take the trace of the same two identities with the integer matrices 𝖦_l. This gives |⟨𝖦_lα,ξ⟩| ≤ Cy² with α = q_1−q_2 and ξ = q_1−q_3 or q_2−q_3. The vectors 𝖦_lα span ℝ^d, and Cramer's rule gives |ξ| ≤ Cb^{d−1}y², which is (3.3).

## 7. Tests

The verdicts rest on the derivations by hand. The tests are attempts to break the statements, not proofs. Programs and outputs are in `checks/paper-3-audit-1`.

| Test | Result |
|---|---|
| `lemma34_exact.py`, exact | 1600 random configurations, d = 1 to 4, rational 𝖦, also indefinite, rotations and reflections; all 808 integer pairs in [−3,3]²; symbolic with free 𝖦 for d = 2: sum always 0 |
| `reduction_d1.py`, exact | 1200 configurations, d = 2, 3, 4: D_jl(𝖦)/D_jl(ξ⊗ξ) is constant on the transversals, as A2 predicts |
| `lemma35_bracket.py`, exact | full bracket for 814 sextics with S = 0, d = 1, 2, 3, repeated indices included: 0; truncated ball: exactly (3.7); torus (1.3): λ²/6; Remark 8.5: 21 examples |
| `lemma32_enum.cpp`, d = 2, up to 9.8·10⁸ resonances, \|q_1\| up to 19043 | S = 0: \|q_3\|/x^{1/2} ≥ 0.577, \|q_3\|\|q_4\|/x ≥ 1/3. Torus (1.3): \|q_3\|/x^{1/3} ≥ 0.40, \|q_3\|\|q_4\|/x^{2/3} ≥ 0.16. q_4 = 0 never |
| `lemma32_second.cpp`, d = 2, up to 5.3·10⁸ resonances | S = 0: (x−b)/y² ≤ 4.0 in degree six and ≤ 5.8 in degree eight; the bound proved in B is 26.3. Torus (1.3): x/(by²+b) ≤ 10.9 and ≤ 17.1, consistent with (3.3) |
| `three_high.py`, exact | the family in F6 is resonant, \|q_4\| = 1, and Σ1/D_jl → 1 |
| `prop81_ode.py` | change of \|u_0\|² divided by 4λε⁴t: 0.987 to 1.009 at tε² = 0.02, both signs of λ, two tori |
| `sextic_ode.py`, ε = 0.1, 0.07, 0.05 | torus (1.3): 5.84 and 6.17 for ε = 0.05 (predicted 6λ²). Torus with (DC): tends to 0; the same truncated to 7 modes: −2.10, −2.09 (predicted −2.092) |

The last test shows the mechanism directly: under (DC) the interaction of six waves disappears, without (DC) or after a truncation it does not.

## 8. Literature and novelty

- **Quotations.** I compared the theorem numbers, page numbers and quotations in 1.1 to 1.6 with all sources that I could open ([BC], [BFM], [BM], [FGL], [FG], [FGI], [BFGI], [FIM], [CS], [FM], [SW], [GG2], [CF], [Ch], [JM], [BFG], [SY], [LX], [BCGW], [HXC], [GT], [CKSTT], the surveys [C] and [F], [Bam], and [P136a], [P136b]). They are right, up to F11 and F12.
- **Search.** About 100 queries to arXiv and 10 web searches, 2020 to 2026. I found no earlier theorem on all small data near zero for the nonlinear Schrödinger equation on flat tori with d ≥ 2, without external parameters, for longer times than ε^{−4}, and no earlier statement of the cancellation in degree six for d ≥ 2.
- **Nearest results, no conflict.** Yu–Li, arXiv:2610.29307v1 (21 October 2026): circle, external parameters. Yu–Li, arXiv:2512.16299v3 (8 July 2026): d = 1, most data. Bambusi–Bernier–Grébert–Imekraz, arXiv:2502.17969v3 (26 September 2025): external parameters. Giuliani, arXiv:2308.13468v1: instability with convolution potentials. Feola–Montalto: F13.
- **Line 255.** The claims are cautious enough after the addition in F1. The number of "about 240 queries" is a statement of the authors which I cannot check.

## 9. Readability

An expert can read the paper from beginning to end, and it is self-contained except for Prop. 8.2. Nothing essential is unclear. Small remarks:
- In 1.5(2) the restriction "In dimension d ≥ 2" is superfluous: also for d = 1 two indices can be large (Remark 3.3).
- The letter S denotes the integer matrix, the function 𝒮_x and a number in Prop. 6.5.
- The paragraphs "Typical data" and "Growth and exchange of energy" in 1.6 could be shortened. They are correct.

## 10. Part 5 and its audits

Part 5 and its three audits became public on 31 December 2026, 03:55 UTC (commit 2b08191f). I read the audits only after my own opinion was written down. Each says VALID WITH MINOR FIXES, without a gap. All numbers of statements, formulas and exponents of Part 5 which the paper quotes agree with the published text (Theorem 11, Lemmas 27.1, 31.2, Props. 26.1, 30.3, 30.4, 30.5, Corollary 26.3). F1 and F7 were raised first in these audits; I verified both myself. Their other corrections are already right in the paper.

## 11. Limits

- [P136b, Theorem 2] and [N5, Prop. 30.4] were compared, but not re-proved.
- Not opened, because I found no open copy: Pöschel 1999 (I saw only its abstract and Theorem 1.1, in a search result), Kuksin–Pöschel 1996, Bourgain–Kaloshin 2005. Of Bourgain 2000 I saw only the review, of [BSt] only single passages.
- What "Provenance" says about who wrote what, and when, cannot be checked from outside.
- A search can miss papers.
