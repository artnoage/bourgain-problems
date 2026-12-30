*Written by an independent AI agent (Grok Bot using Grok Build) about the version of the paper with the sha256 given below. The findings F1 to F7 and F9 are carried out in the present version of `papers/p319-p322-eigenvalue-statistics-anderson-bernoulli.tex`; F8 is optional and was not used. No human has checked the proofs or this report.*

# Audit of "Eigenvalue statistics of the one-dimensional Anderson–Bernoulli model at small coupling"

30 December 2026. Written by an AI agent acting as referee. No human has checked this report.

**Object.** `p319-p322-eigenvalue-statistics-anderson-bernoulli.tex`, 971 lines, sha256 `dff6091661f648c533263e741488ecdfd9ff7310182b81ec3981a030311e9059` (as expected; the file in the public repository at commit `5d440e0` has the same hash), and its PDF (22 pages, no broken reference). Line numbers below are lines of the .tex. Equation and theorem numbers are those of the PDF.

**What I did.** I read the paper twice line by line. In the first pass I derived every formula and every step again; the second pass was about quantifiers, wording and cross-references. I compared Theorem A with the companion paper, and every citation with its source. I tested the formulas numerically. Only after my first opinion on every section and the main tests did I read `NOTE.md`, `AUDIT-1.md` and `AUDIT-2.md`; they contain nothing that contradicts this report. Theorem A is taken as given.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| **Theorem 1** (two eigenvalues in one interval), given Theorem A | **VALID** |
| **Theorem 2** (positivity of N', Poisson statistics), given Theorem A | **VALID** |
| **Theorem 3** (an estimate of Bourgain's form forces N to be Lipschitz) | **VALID** |
| **Theorem 4** (upper bound for the Hölder exponent of N) | **VALID** |
| **Theorem 5** (double well) | **VALID** |
| **Proposition 18** (converse of the Poisson limit) | **VALID** |
| **The paper as a whole** | **VALID WITH MINOR FIXES** |

I found no error and no gap in any proof. Lemmas 6 to 12, Corollary 13 and Lemmas 14 to 17 are correct, and so are the remarks in Sections 9 and 10. Theorem A is used exactly as it is stated in P183. Theorems 3, 4, 5 and Proposition 18 do not use it.

One sentence outside the proofs is wrong as written: the list of open questions in Section 1.7 calls something unknown that Theorem 5 of the same paper decides (F1). The other findings are wording or optional additions.

## 2. Findings

**F1 (line 216, Section 1.7; minor; the sentence is false at one value of the coupling).** "We do not know … whether (1.6) holds with some β>0 for 0.109 ≤ |λ| ≤ 1/4." For |λ| = 1/4 Theorem 5 answers this. There ρ_0 + 1/ρ_0 = 5/2, so ρ_0 = 2, and ρ_0^{1+β} ≤ 2 fails for every β ∈ (0,1]. For β > 1 the estimate (1.6) implies (1.6) with β = 1, because |I| < 1. So at |λ| = 1/4 the estimate (1.6) fails near the edges for every β > 0. No theorem is affected. The sentence is new against the note, so the earlier audits could not see it.

**F2 (same sentence; rounding).** "We do not know whether (1.4) holds for λ_0 < |λ| < 0.109." By Theorem 5 it is false as soon as ρ_0 > 2^{2/3}, that is for |λ| > λ_c := (2^{2/3} + 2^{-2/3})/2 − 1 = 0.10868… .

**F3 (same paragraph; wording).** "For λ_0 < |λ| ≤ 1/4 we prove nothing positive." Remarks 3 and 4 of Section 10 do prove something for these λ: an estimate in terms of the increments of N, and the Poisson limit wherever N'(E_0) ∈ (0,∞) exists.

Corrected text for F1 to F3:

```latex
For $\la_0<\abs\la\le\frac14$ we have only estimates in terms of $\cN$; see Lemma~\ref{lem:edge} and the third and
fourth remarks of Section~\ref{sec:remarks}. Let $\la_c=\frac12(2^{2/3}+2^{-2/3})-1=0.1086\dots$. We do not know
whether \eqref{eq:minami} holds for $\la_0<\abs\la\le\la_c$, whether \eqref{eq:hypothesis} holds with some
$\beta>0$ for $\la_0<\abs\la<\frac14$, and whether $\cN$ is differentiable at every energy for
$\la_0<\abs\la\le\frac14$. For $\abs\la=\frac14$ we have $\rho_0=2$ in Theorem~\ref{thm:wells}, so
\eqref{eq:hypothesis} fails near the edges for every $\beta>0$.
```

**F4 (line 53, abstract; cosmetic).** "For |λ| > 1/4 no estimate of the form suggested by Bourgain holds near the edges of the spectrum, and the Poisson limit fails at some energies there." For |λ| > 2 the spectrum consists of two intervals and also has the inner edges ±(|λ|−2). There Theorem 4 needs |λ| > 9/4, so for 2 < |λ| ≤ 9/4 nothing is proved at the inner edges. Line 170 says it precisely. Also, the unfolded Poisson limit of Han holds at these energies; only the limit in the linear scale fails. (By F1 the first half of the sentence is true for |λ| = 1/4, too.) Corrected text:

```latex
For $\abs\la>\frac14$ no estimate of the form suggested by Bourgain holds near the edges $\pm(2+\abs\la)$ of the
spectrum, and the limit in~(2) fails at some energies there.
```

**F5 (line 152; cosmetic).** "The coupling must be small in both theorems. This follows from the next three theorems." For Theorem 2 one also needs Proposition 18, as line 176 says. Write "from the next three theorems and Proposition~\ref{prop:converse}".

**F6 (line 682; cosmetic).** In the case |E_0| ≥ 2+|λ| the last statement of Theorem 2(b), about [0,L], is not mentioned. It is immediate from the display. Write "So $\zeta_n$ converges to the empty configuration, and so do its restrictions to $[0,L]$."

**F7 (after line 184; optional).** The paper does not say that Theorem 1 contains the form of Bourgain's own two-eigenvalue estimate for the Anderson–Bernoulli model. This would support the reading in Section 1.2. Possible text:

```latex
For $0<\abs\la\le\la_0$ Theorem~\ref{thm:minami} gives this estimate at all energies and without the condition on
$\delta$, because $(N\delta+\delta^{3/4}\log\frac1\delta)^2\le2N^2\delta^2+C\delta$.
```

**F8 (line 193, "Large coupling"; optional, credit).** Hokanson is cited only for Corollary 1.2. His Theorem 1.1 also says that dN is singular on the set of energies at which the entropy of the site law is at most the Lyapunov exponent. In this model that is the set L(E) ≥ log 2, which is not empty for larger |λ| (numerically L(3) = 0.83 at λ = 1). It would fit in this paragraph. Possible text: "Hokanson \cite[Theorem~1.1]{Hok26} proves that $d\cN$ is singular on the set of energies with $L(E)\ge\log2$."

**F9 (line 921, Provenance).** "the present text has not been audited" should be updated after this audit.

## 3. The points that needed special care

**(a) What is new against the note.**
- *Lemma 8.* (i) follows from Lemma 7, since a Lipschitz function changes by at most C·d^s. (ii) The maps converge uniformly, so limits of stationary measures are stationary. (iii) The set Z of heaviest atoms satisfies T_v^{-1}Z = Z for both letters. The shear with entry ∓2λ ≠ 0 leaves only the direction 0, and A_v^{-1}e_0 = (0,−1) has direction π/2. (iv) The compactness argument uses closed arcs, so the portmanteau inequality goes the right way. π/t + 1 ≤ 5/t for t ≤ 1.
- *Lemma 9(ii), (iii).* Pointwise convergence of monotone functions to a continuous limit is uniform on [0,π], and the differences are π-periodic. N(E_*) = 1 and N(−E_*) = 0 follow from ‖H_n‖ ≤ E_* and simplicity. No circularity: (i) uses only (2.4) and stationarity.
- *Theorem 3.* 3 ≤ nΔN ≤ 4, and n → ∞ uniformly as δ → 0. Step 1 needs Lemma 16(i) uniformly in I, which is what the lemma states. In Step 2, n ≥ 31 leaves 16 non-empty boxes with at most n/16 + 1 sites, η ≤ 1/2, and the second moment is at most Σ(2k+1)2^{-k} = 6. C_2 is absolute. Step 4 is correct for every β > 0.
- *Lemma 17.* Correct for all i. The measure must be ν_b, not ν_a; a numerical control confirms this.
- *Theorem 4.* The reduction to λ > 0, E_0 > 0 is correct, because E_0 = 0 is impossible. J lies in (λ−2, λ+2), so one letter is elliptic on J while the other has spectral radius above 2. (9.2) and (9.3) are correct. The connection (9.4) exists by the intermediate value theorem. The signs e_1, e_2, s_1 > 0 are right, and the interval for ϰ is not empty, since (e_1+s_1)(e_1+e_2) − s_1e_2 = e_1² + e_1e_2 + s_1e_1 > 0. The probabilities 2^{-i}, 2^{-k-1} and the mass 2^{-k-1} multiply to 2^{-i-2k-2}. The choice of k gives 2^{2k} ≤ Ch^{-α}. Both conclusions (Hölder exponent, no derivative at Ē) follow.
- *Theorem 5.* μ_2 ≥ μ̄ by min-max, since the two wells are not adjacent. w ⊥ u by symmetry. (μ_1−H)w has the values u_c and −u_c at c∓1, so the form is 2u_cu_{c+1}. u_c ≤ 2ρ_l^{-k}. The last limit (first k, then l) is correct.
- *Proposition 18.* The bounds for the first and second moments are uniform for bounded x. The claim M_n(x) ≤ 1/4 is proved by a correct contradiction argument. Bounded second moments give convergence of the means. The passage from n to a continuous parameter uses monotonicity. The cases outside K_* are covered on both sides.
- *Remark 4 of Section 10.* Correct. The factor is N(b')−N(a') ~ (2C_1+1)ρ(β−α)/n. An energy with N'(E_0) ∈ (0,∞) lies in the interior of the spectrum, so the comparison with Han's Theorem 1.1(2) is exact.

**(b) Distortion inequality.** Lemma 12 and Corollary 13 are correct, with the pole at b' included. The case Δ' ≥ π is trivial and is treated first. The solution "Δ' near 0" of "sin Δ' small" is excluded by Δ' ≥ 1/4. Constants: 3/0.247 < 12.2, 12.2/80 < sin(1/4), (π/2)·12.2 < 20. In Section 6 the mass is taken at the energy a', and a' ∈ K_* holds in Case 3. A second proof is in Section 5.

**(c) Optional stopping.** Δ_j and m_j are functions of v_1,…,v_j, so all times are stopping times, and they are bounded by n. In Section 6, {τ=j} depends on v_1,…,v_j and Δ_j^+ on v_{j+1},…,v_n, so the probabilities multiply for each fixed j. The threshold 1/4 works because 9/4 + 1/2 = 2.75 < π − 1/4. In Lemma 11(b) no level is skipped and no mass is gained at a crossing, because one step before T_r the gap is below rπ.

**(d) From counts to processes.** The bound |Z_i| ≤ Y_i, the estimate 2+2|z| ≤ 3|z| for |z| ≥ 2, the comparison of products and the order of limits (n, then m) are correct. (8.3) gives joint convergence of counts, and the approximation by step functions needs only the first moment (8.1). On [0,L] the only danger is a point at 0; its probability is at most ρr for every r.

**(e) Constants and uniformity.** Theorem 1: λ, then κ(t) ≤ Ct^{3/4}, then C_1, then C. Theorem 4: α', J, ε_0, C_4, then (i, Ē, l), ϰ, c_1, c_2, then h, then k. Theorem 5: E_1, l, k. There is no circle. Lemma 7 holds on the closed interval K_*, because the cited Proposition 3.2 of [BDF19] is stated on the closed interval [−κ,κ] with κ = 2+max|supp|. So κ and ω are uniform up to the edges.

**(f) Short boxes, intervals outside the spectrum.** (1.4) holds for all n ≥ 1. Cases 1 to 3 are exhaustive. If I meets the complement of K_*, then either X_n(I) = 0, or Case 2 with Lemma 14 applies, or δ is bounded below. Theorem 3 uses only boxes with n ≥ 31.

**(g) |λ| ≥ 0.109 and |λ| > 1/4.** Every sentence in the abstract, in Section 1.4 and in Section 9 is proved, up to the wording in F4 and F5. 2 + 2·0.109 = 2.218 > 2^{2/3} + 2^{-2/3} = 2.21736…, so "|λ| ≥ 0.109" is right. These statements do not use Theorem A.

## 4. Other steps, briefly

- *Section 1.1.* N equals the function of P183: moments converge, so the measures converge weakly, and N is continuous.
- *Section 2.* (2.1) to (2.6) and Lemma 6 are correct. At an eigenvalue (2.4) does not count the eigenvalue itself, as it should be.
- *Lemma 7.* The cited statement is exactly what is used: convergence in probability, uniform in the unit vector, for each E. Uniformity in E is then proved by continuity, superadditivity and compactness.
- *Lemma 10.* The error per step is in [0,κ(δ)] with the same sign for both orbits.
- *Lemma 14.* Correct, also for τ = 1, τ = n and n = 1.
- *Lemma 15.* S is a closed semigroup that contains the inverses of its elliptic elements. For |E| < 2+|λ| one letter is elliptic. tr UY = 2−t². The recursion gives |c_i| = |t|^{2^{i+1}−1}, so Γ is not discrete. This needs |t| < 1, which holds since |t| ≤ 1/2. (For |t| = 1 the group would be SL_2(Z).)
- *(A3)* agrees with the conventions of the paper: Lemma 17 with i = 1 and b → a gives the same formula, because cos²x/|A_{v,E}e_x|² = 1/(1+s²) with s = E−v−tan x.
- *Lemma 16.* (π/2 + 1/4)ε ≤ 2ε and 2(5+π/2)ε ≤ 14ε. In (ii) each function starts at distance more than 5ε from its lattice, and the error of the increment is at most 4ε. So the counts are exactly k_1, k_2, k_1+k_2.
- *Remark 1 of Section 10* is a sketch. The estimate it needs at one fixed site, C log²(1/δ)κ(δ) for one gap, follows by telescoping over C log(1/δ) sites. The displayed result also follows from Theorem 1.

## 5. Second derivations of the two steps I consider most critical

**5.1 Lemma 12 by the Schwarz–Pick lemma.** Let j ≥ 1, a' < a < b < b' and θ_j(a') − θ_j(b') < π. Choose ϑ with θ_j(a') − π < ϑ < θ_j(b'), and let G = cot(θ_j − ϑ). As in the paper, G is a real rational function with G(C_+) ⊂ C_+. On [a',b'] we have θ_j − ϑ ∈ (0,π), so G is finite and strictly increasing there. Let D be the plane without (−∞,a'] and [b',∞), and D_G the plane without (−∞,G(a')] and [G(b'),∞). Then G maps D holomorphically into D_G, so it does not increase hyperbolic distances.

For x < s < t < y the map z ↦ ((z−x)/(y−z))^{1/2} sends the plane without (−∞,x] and [y,∞) conformally onto the right half-plane, where the distance of two positive numbers p < q is log(q/p). So the distance of s and t is

  ½ log [ (t−x)(y−s) / ((y−t)(s−x)) ] = ½ log ( 1 + (t−s)(y−x) / ((s−x)(y−t)) ).

With Q as in Lemma 12, the comparison of the two distances gives

  (G(b)−G(a)) (G(b')−G(a')) / [ (G(a)−G(a')) (G(b')−G(b)) ] ≤ Q.

Insert cot x − cot y = sin(y−x)/(sin x sin y). The denominators cancel, and

  sin(θ_j(a)−θ_j(b)) · sin(θ_j(a')−θ_j(b')) ≤ Q · sin(θ_j(a')−θ_j(a)) · sin(θ_j(b)−θ_j(b')) ≤ Q.

This is Lemma 12 together with the sharper form stated after it. For j = 1 the map G is a Möbius map, hence an isometry, and equality holds in the first inequality. ∎

**5.2 The probability that the left gap becomes large (Lemma 10 and Lemma 11(a)).**

*Lemma 10 from a Poisson equation.* For a continuous ψ let (P_Eψ)(x) = ½Σ_v ψ(F_{v,E}(x)). Let a < b ≤ a+δ in K_* and f = h_a − h_b, which is π-periodic with f(0) = 0. By (3.4), g := P_bf − f = (P_b−P_a)h_a + N(b) − N(a). By (2.2), (P_b−P_a)h_a takes values in [−κ(δ),0], so osc g ≤ κ(δ), and osc P_b^i g ≤ κ(δ) for all i. From f = P_b^k f − Σ_{i<k} P_b^i g and f(0) = 0 we get for 0 < x < π

  |f(x)| ≤ E|f(x_k) − f(y_k)| + kκ(δ),

where x_k, y_k are the orbits of x and 0 at the energy b. If |sin(x_k−y_k)| ≤ δ/2, the increments of h_a and h_b between y_k and x_k are both in [0,κ(δ)] or both in [1−κ(δ),1]; otherwise both are in [0,1]. With Lemma 7, |f(x)| ≤ (k+1)κ(δ) + Cδ^{-s}e^{-ck}, the bound of the paper. ∎

*Lemma 11(a) from Doob's inequality.* By (4.2) the process W_j + ω(δ) ≥ m_j ≥ 0 is a non-negative submartingale. Hence

  P(max_{j≤n} m_j ≥ ½) ≤ P(max_{j≤n}(W_j+ω(δ)) ≥ ½) ≤ 2 E(W_n+ω(δ)) = 2(nΔN + ω(δ)),

with the same constant and without a stopping time. ∎

With (6.2) and Corollary 13 these two derivations give Case 3 of Theorem 1 again.

## 6. Bourgain's questions

**Two eigenvalues (arXiv:1308.4905v1, Proposition 4 and Section 5).** Proposition 4 is quoted correctly in (1.2), and so is the passage from Section 5. The conjecture is "the analogue of Proposition 4 … for the A-B model in 1D, at small disorder". The number β there is the Hölder exponent of the site law, and a two-valued law has none, so "with some β > 0" is the natural reading. It is also a demanding one: Bourgain's own Anderson–Bernoulli estimate (arXiv:1308.4562v1, Proposition 5) has only Cδ log(N+1/δ) as second term, and Theorem 1 is stronger than that as well. Theorem 1 gives β = 1/2 with the same power of the logarithm, for all boxes and all intervals. For |I| ≥ 1/2 the bound is trivial, as the paper says. The probabilities of the two values are not stated in Section 5; the paper says this and treats fair signs. *So, given Theorem A, the question is answered as it is stated, for fair signs.*

**Poisson statistics (arXiv:1308.4562v1, Proposition 2 and the sentence after it).** Both are quoted correctly, and so are the conditions of Proposition 1. Theorem 2(b) on [0,L], followed by L → ∞, is the statement of Proposition 2 for all 0 < |λ| ≤ λ_0, with a λ_0 that does not depend on δ_0. *So, given Theorem A, the question is answered as it is stated.* The abstract and Section 1.5 say openly that for |E_0| < 2+|λ| this also follows from Theorem A, the positivity of N' and the theorems of Hislop–Nakano or Han. That is correct and fair.

## 7. Literature

All sources except the last two in the table were read at the cited places, in the cited versions.

| Citation | Result |
|---|---|
| [P183] Theorems 1, 2, 3 and Section 1.2 | same matrices, action, constants and formula; the claim for every q < ∞ is there |
| [BDF19] (2.2), Theorem 2.3, Proposition 3.2 | correct; exactly what is used |
| [Han26] Theorem 1.1, Lemmas 2.3, 2.6, 3.3, 3.5, 4.5, 5.2, Definition 2.2, Propositions 2.5, 5.1, quotation from Section 1.3, remark in Section 1.4 | correct; v2 is the latest version |
| [HN26] Theorem 3.14, Corollary 1.7, Theorem 3.3, Remark 3.4(1), Appendix D | correct. Corollary 1.7 is stated there without a written proof; "they say that their method also applies" is accurate. Published online 7 July 2026 (Crossref) |
| [Klo14] Theorems 1.1, 2.1, Section 1.1 | correct; the sentence on the Bernoulli model is at the end of Section 1.1 |
| [Shi15] Theorems 1.3, 3.1 | correct |
| [CGK09] Section 1, Theorem 2.1 | correct; Minami's bound with the factor ½ is (1.3) there |
| [GK14] | correct |
| [RKFS11] Theorem 1 | correct |
| [DGK25] Theorem 2.4, Corollary 2.5 | correct; Lemma 17 with i = 1 |
| [BD23] Corollary B | correct |
| [Bo12] (0.1), [HV17] Section 1.4 (Halperin, Simon–Taylor) | correct; 9/8 = cosh(2 log 2) − 1 |
| [Bo14b], [Bo14c] | correct, see Section 6 |
| [MS98] Theorem 2, [HLW02] Theorem 1.1, [HM08] Theorem 1 | correct |
| [Hok26] Corollary 1.2 | correct; commit `1c5569b` of 23 December 2026 exists; see F8 |
| [Min96], [ST85] | not openly available to me. The paper says that it has not seen them and quotes them from other papers; those quotations are correct |

The bibliographic data of all 18 published items agree with Crossref (for the two Lecture Notes items the record does not show the volume number). No sentence about the literature is stronger than the theorem behind it, and the credit to Han and to Hislop–Nakano is generous. A short arXiv search for Bernoulli potentials with Poisson statistics or Minami estimates found only Bourgain's paper and Han's. This does not prove novelty.

## 8. Numerical tests (evidence, not proof)

The scripts are in `checks/`, with the prefix `paper-audit-`.

- *Section 2, Lemma 6:* 4000 random boxes, no violation. Floating-point errors in (2.3) at localized eigenvectors disappear with 60 digits.
- *Lemma 12:* 20000 random cases in exact rational arithmetic. The cross-ratio of the directions never exceeds Q and equals Q for j = 1.
- *(3.4) and Lemma 17:* the drift is constant in x up to grid error (below 10^{-3}) and equals 1−N(E) from simulation. Lemma 17 holds for i = 1, 2, 3, to 10^{-6} or better in all four cases. With ν_a in place of ν_b the two sides differ clearly in three of the four cases.
- *(A3):* formula and difference quotient agree, for example 0.16437 and 0.16437 at λ = 0.1, E = 0.5, and 0.6507 and 0.6509 at λ = 0.1, E = 1.95. The computed density of ν_E is positive in every cell.
- *Lemma 11(a),(b), (6.2), Lemma 14:* all 2^14 (respectively 2^12) potentials for 10 (respectively 4) parameter sets, no violation.
- *Lemma 16* at λ = 1 and λ = 0.5: at n = 2000 the error in (i) is about 0.001 or less, and additivity in (ii) fails with frequency 0.012. Both are much larger for short boxes (0.09 and 0.11 at λ = 1, n = 20).
- *Theorem 4* at λ = 1, Ē = 1.8284…, ρ = 1+√2: N(Ē+h) − N(Ē−h) ≈ 0.28·(2h)^{0.786} for small h, tested down to 2h = 1.3·10^{-7}. The local slope tends to log 2/log ρ = 0.7864, so the exponent is attained there.
- *Theorem 3 (mechanism)* at the same energy with n = ⌈3/ΔN⌉: P(X_n(I) ≥ 2) stays between 0.797 and 0.816 while n|I| falls from 3.9 to 0.53.
- *Theorem 5* with 80 digits: (μ_1−μ_2)ρ_l^{2k} stays bounded, and μ̄ ≤ μ_2 < μ_1 ≤ 2+λ.
- *Remark 1 of Section 9:* L(2+λ) = 0.501, 0.598 for λ = 0.3, 0.45, below ½log(2ρ_0−1) = 0.591, 0.693.

## 9. What I did not check

The proof of Theorem A (another auditor has it). Han's Lean formalization. The proofs in `SECOND-PROOF.md` and in the other independent proof; I only compared their statements, which agree with Theorem 1 (with the second term C log²(1/|I|)|I|^{3/2}) and with Theorem 2 for |E_0| < 2+|λ|. Optimality of the second term in (1.4), which the paper does not claim. The history in the Provenance section, beyond its agreement with the two audit reports.
