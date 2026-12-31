*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is a working text that contained `RESULT-LARGER-P-SUPPLEMENT.md` as a part (Theorem L' with Lemma 13 and the remark with (7.30), and what is said about Theorems J', K' and L' outside the proofs). F1 to F8 are carried out in the published version; the optional reference at the end of F2 is not added. sha256 of the original report: b5d509c5162fd7e07ef0c78be55313d13720f14f642be63bca907779bacaecf5.*

# Audit B of `RESULT-LARGER-P-SUPPLEMENT.md`: Theorem L', the remark with (7.30), and all sentences on Theorems J', K', L' outside the proofs

30 December 2026. Notation as in the object: ϑ is the coefficient, θ the cut-off function, BS = arXiv:2505.22478v2, [V3] = version 3 of `RESULT.md`.

## 1. Result

**Verdict for my part as a whole: VALID WITH MINOR FIXES.**

Theorem L', Lemma 13 and the remark with (7.30) are correct as stated, and the proofs are complete. I re-derived every step. The two steps on which everything rests I also proved in a second way: the uniqueness in the class (0.15) (Section 6 below), and the comparison of two Gibbs measures whose coefficients agree on [-r,r] (Section 7 below). I found no gap.

The fixes concern only the text around the theorems. Two of them matter:

* **F1.** Section 9 (9) presents Theorem L' as new without naming its predecessors. For p = 3 and integrable coefficients the measure on the line, the flow and its invariance were proved in 2014 by Cacciafesta and de Suzzoni. The scheme of the first part of (L3) is theirs, too.
* **F2.** Section 9 (8) does not name the closest earlier results on thermostats: Carlen, Froehlich and Lebowitz for the equation on the circle, and Oh, Tolomeo, Wang and Zheng for an infinite volume limit (damped wave equation on the plane).

With these references added, the remaining claims of novelty stand, as far as I could find out.

**Version.** The verdict refers to version 10 of the working text of 30 December 2026, sha256 c6fba079c6fdf59ae69a0f3880eeaee33b4f4252d347069d737a6ed9bcc56510 (checked on my copy). It contained the later files `RESULT-LARGER-P.md` and `RESULT-LARGER-P-SUPPLEMENT.md` in one. Section numbers refer to it: Section 0, the end of Section 7, Section 8 and Section 9 are, for Theorems J', K' and L', now Sections S0, S1 and S2, S3 and S4. I also compared a later version of the working text (sha256 eb4debcefc6ccc929178988051f231e10e9a4e1baa31268a6ad88cdad9a3efb3) with version 10. In it Theorem L', its proof, Lemma 13, the remark, the bullets on J', K', L' in Section 8 and item (9) of Section 9 are unchanged. Four passages in or near my part are changed, all correctly: line 7 (where [V3] (Q3), (Q4) and Lemma 0 are used), the reading guide (this repairs F8), the words "for all powers p >= 2" in Section 9 (8), and the wording of the item on the literature search at the end of Section 9.

## 2. Verdicts

| Item | Verdict |
|---|---|
| Lemma 13 (coupling of two measures with different coefficients) | VALID |
| Step 1: the limit measure μ^ϑ, independence of θ, μ^1 = μ, μ^{ϑ_n} -> μ | VALID |
| Step 2: invariance on the circle, a priori bounds, claim that every random solution with (7.28) satisfies (0.15) | VALID |
| Step 3: uniqueness in the class (0.15) | VALID |
| (L1) | VALID |
| (L2) | VALID |
| (L3) | VALID |
| **Theorem L'** | **VALID** |
| Remark with (7.30), and the example with infinitely many intervals | VALID |
| Use of Lemma 8 (b), of (a), (b), (d) in the proof of Proposition 12, of the proofs of G', (D2), (I1), and of [V3] (Q3) and Lemma 0 | VALID (the hypotheses are satisfied) |
| Sentences on J', K', L' in Sections 0 and 8 | VALID WITH MINOR FIXES (F4, F5, F8) |
| Section 9 (8), (9), literature | VALID WITH MINOR FIXES (F1, F2, F3) |
| **My part as a whole** | **VALID WITH MINOR FIXES** |

F6 and F7 are proposals for the wording of (L2) and of Step 3. Both passages are correct as they stand, so they do not change the verdicts VALID.

## 3. Findings

No finding touches the mathematics. F1 and F2 should be corrected before the text is shown to others; the others are small. The object says for its citations what was read. I read the places that I name (see Section 10); the author should read them, too, before he takes over the texts below.

### F1. Predecessors of Theorem L'

*Place:* Section 9 (9). "The method is that of BS, only the statement is new, as far as we know; the coupling in Lemma 13 is the standard argument for convex potentials."

*What is wrong:* the direct predecessors for p = 3 are missing.

* F. Cacciafesta, A.-S. de Suzzoni, arXiv:1405.5107v1 (20 May 2014), J. Funct. Anal. 269 (2015), no. 1, 271-324, Theorem 1. For i u_t + u_xx = χ|u|^2 u on the line, with χ >= 0 "integrable and smooth enough", there is a measure ρ with ρ(L^2) = 0, the equation is globally well-posed on its support, and ρ is invariant. (Page 2 requires χ and (1-Δ)^{s_0/2} χ to be O(\<x>^{-α}) with α > 1, s_0 > 1/4; page 6 requires such bounds for χ^{1/3}.) So for p = 3 and, for example, ϑ = \<x>^{-4} the existence of the measure, the flow and the invariance in (L1) are known.
* A.-S. de Suzzoni, arXiv:1403.2274v2 (1 Jul 2014), Theorem 1.1: the same for the cubic Klein-Gordon equation on the line.
* F. Cacciafesta, A.-S. de Suzzoni, arXiv:1507.03820v2 (25 Apr 2016), Section 2.2, (7), (8), and Theorem 1. Coefficients χ_N with compact support, χ_N = 1 on [-N,N], N -> infinity; the limit is a random weak solution of the cubic equation whose law at each time is the limit measure (theorems of Prokhorov and Skorokhod). This is the scheme of the first part of (L3).
* The same authors, arXiv:1512.02069v3 (12 Feb 2019), Commun. Contemp. Math. 22 (2020), no. 2, 1950012, (4) and Theorem 1: the same scheme for general nonlinearities. The approximating systems are periodic with a cut-off χ_L in front of the potential, as in the definition of μ_L^ϑ. The object quotes this paper, but only for Theorem F' and Corollary G' (Section 0, after Theorem F', and Section 9 (4)).
* The argument of Lemma 13 (Langevin equations with the same noise, convexity) is the one in the proof of BS, Lemma 3.15, for two coefficients instead of two periods.

*How serious:* attribution only; no influence on the proofs. This is the most relevant finding.

*Corrected text:*

```text
  (9) Theorem L'. For $p=3$ and coefficients $\chi\ge0$ that are integrable and smooth enough, a Gibbs measure on the line, a global flow on its support and the invariance are due to F. Cacciafesta and A.-S. de Suzzoni (arXiv:1405.5107v1, Theorem 1; J. Funct. Anal. 269 (2015), 271-324), and before, for the cubic Klein-Gordon equation, to A.-S. de Suzzoni (arXiv:1403.2274v2, Theorem 1.1). Coefficients $\chi_N$ with compact support and $\chi_N=1$ on $[-N,N]$, $N\to\infty$, and random weak solutions of the cubic equation as limits, as in the first part of (L3), are in Cacciafesta-de Suzzoni, arXiv:1507.03820v2, Section 2.2 and Theorem 1 (for more general nonlinearities see arXiv:1512.02069v3, (4) and Theorem 1). New, as far as we know: coefficients that are not integrable and decay only like a power of $\log|x|$, for all powers $p\ge2$; the uniqueness among all random solutions with the laws $\mu^\vartheta$; the convergence in probability of the periodic solutions. The method is that of BS; the coupling in Lemma 13 (Langevin equations with the same noise, convexity of the potential) is the argument of BS, Lemma 3.15, for two coefficients instead of two periods.
```

### F2. Predecessors of Theorems J' and K'

*Place:* Section 9 (8).

*What is wrong:* these papers are missing.

* E. Carlen, J. Froehlich, J. Lebowitz, arXiv:1409.2327v1 (8 Sep 2014), Comm. Math. Phys. 342 (2016), no. 1, 303-332, equation (2.14): dφ = J DH(φ) dt - (β/2) σ^2 DH(φ) dt + σ dw on the circle, σ^2 of trace class. With β = 1, σ^2 = 2ϰA this is the structure of (NLS^ϰ). They treat the focusing case with exponent < 6 in the energy, prove that a (generalised grand canonical) Gibbs measure is invariant, and for exponents <= 4 that it is approached exponentially fast.
* The same authors and W.-M. Wang, arXiv:1712.09588v1 (27 Dec 2017), Nonlinearity 32 (2019), no. 4, 1352-1374: quantitative rates; by the abstract the analysis "also applies to the easier case of defocusing nonlinearities". With a frequency truncation before: J. Lebowitz, P. Mounaix, W.-M. Wang, arXiv:1202.1642v1 (8 Feb 2012), Comm. Math. Phys. 321 (2013), no. 1, 69-84.
* T. Oh, L. Tolomeo, Y. Wang, G. Zheng, arXiv:2211.03735v4 (19 Nov 2025), Theorem 1.2: damped wave equation with space-time white noise on R^2. The periodic invariant dynamics converge in probability, along a sequence of periods, to an invariant dynamics on the plane, and the limit is unique in a class. The proof uses the finite speed of propagation.
* A. de Bouard, A. Debussche, R. Fukuizumi, arXiv:1708.01961v2 (25 Sep 2017), SIAM J. Math. Anal. 50 (2018), no. 6, 5887-5920, Theorems 1 to 3: an equation on the line with space-time white noise and an invariant Gibbs measure, but with a confining potential and parabolic dissipation.

The two claims of (8) are not contained in these papers: the infinite volume limit for a dispersive equation with infinite speed of propagation and data without decay, and the thermostat that is switched off in a large interval. They stand.

*How serious:* attribution only, as F1.

*Corrected text,* to be inserted after "... in finite volume is standard, too.":

```text
On the circle an equation of the form (NLS$^\varkappa$), with a trace class operator $\frac12\sigma^2$ in place of $\varkappa\mathsf A$, is equation (2.14) in E. Carlen, J. Froehlich, J. Lebowitz (arXiv:1409.2327v1; Comm. Math. Phys. 342 (2016), 303-332), who study the focusing case: invariance of the Gibbs measure and, for nonlinearities up to the cubic one, exponential convergence to it; see also Carlen-Froehlich-Lebowitz-Wang (arXiv:1712.09588v1) and, with a truncation of the frequencies, Lebowitz-Mounaix-Wang (arXiv:1202.1642v1). For the damped wave equation with space-time white noise on $\mathbb R^2$ an invariant dynamics was constructed as a limit in probability of periodic invariant dynamics by T. Oh, L. Tolomeo, Y. Wang, G. Zheng (arXiv:2211.03735v4, Theorem 1.2); they use the finite speed of propagation, which is not available for (NLS$^\varkappa$). For a stochastic Gross-Pitaevskii equation on the line with a confining potential, parabolic dissipation and space-time white noise see A. de Bouard, A. Debussche, R. Fukuizumi (arXiv:1708.01961v2, Theorems 1 to 3).
```

Optional: the limit ϰ -> 0 in (J3) has an analogue on the two-dimensional torus, Y. Zine, arXiv:2212.00604v1 (1 Dec 2022).

### F3. Precision of citations

*Place:* Section 9 (8), Idea (5).

*What is wrong:*

* arXiv:2604.05911v1 is quoted for "damping and noise that are localised in space". There the damping is localised, but the noise is bounded and acts on the two Fourier modes 1 and e^{ix}. (arXiv:2506.10318v2 and arXiv:2407.15058v1 are quoted correctly.)
* arXiv:2310.02190v1 is quoted for "uniqueness of the Gibbs measure". Its abstract claims uniqueness only within "a fairly large class" of measures. Uniqueness without this restriction is in L. Tolomeo, arXiv:1811.06294v4 (27 Feb 2020), Comm. Math. Phys. 377 (2020), 1311-1347, for a class of equations that contains the wave equation in one dimension.
* arXiv:1808.06050, 2609.08935 and 2308.04918 are cited without version. I read v1 of each (18 Aug 2018, 8 Sep 2026, 9 Aug 2023).
* The Kulik-Scheutzow quotation is correct. Section 3 has the title "Outline: generalized couplings and the Control-and-Reimburse strategy" and explains the idea for the weak uniqueness of stochastic delay equations; the proof is in Section 4.2. Published: Ann. Probab. 48 (2020), no. 6, 3041-3076.

*How serious:* small.

*Corrected text:*

```text
(for example arXiv:2506.10318v2 for Schroedinger equations and arXiv:2407.15058v1 for wave equations; in arXiv:2604.05911v1 the damping is localised in space and the noise acts on two Fourier modes only), and uniqueness of the Gibbs measure as invariant measure of damped wave equations with space-time white noise (L. Tolomeo, arXiv:1811.06294v4 in one dimension; arXiv:2310.02190v1 in two dimensions, within a large class of measures)
```

### F4. "Nothing is truncated or smoothed there"

*Place:* Section 8, bullet on Theorem J'. *What is wrong:* the damping and the noise contain the smoothing operator A. *How serious:* wording; a reader could take it for a stronger statement. *Corrected text:*

```text
The nonlinearity of (NLS) is neither truncated nor smoothed there; the smoothing operator $\mathsf A$ appears only in the damping and in the noise.
```

### F5. Condition on β

*Place:* status line and Section 8, bullet on Theorem L'. *What is wrong:* β > (p-5)/4 is given without β >= 0. *How serious:* trivial. *Corrected text:* `$\beta\ge0$, $\beta>\frac{p-5}4$`.

### F6. The numbers L_n in (L2)

*Place:* (L2). *What is wrong:* nothing in substance; the periodic problems are defined for L in 2^{N_0} only, and this should be repeated. *How serious:* trivial. *Corrected text:* `Let $L_n\in2^{\mathbb N_0}$, $L_n\to\infty$,` as in Corollary G'.

### F7. Dependence of X in Step 3

*Place:* proof of L', Step 3. *What is wrong:* nothing in substance; (7.13) needs X large depending on A only, and C_ϑ enters in the next sentence, through (7.17). *How serious:* trivial. *Corrected text:*

```text
By (0.15) with $\delta=\frac\epsilon2$, (7.13) holds for $u$ and $v$ if $X$ is large, depending also on $A$ ($P_My$ is the convolution of $y$ with a function with integral 0). Since $\vartheta$ is bounded and Lipschitz continuous, (7.17), (7.18), (7.20) hold for $w=v-u$ and $\mathsf c\in\{\vartheta a,\vartheta b\}$ if $X$ is large, depending also on $C_\vartheta$, and $w_M=Q_Mw$, $M\in\mathcal N$, satisfies
```

### F8. Reading guide

*Place:* reading guide, "I' to L' ... are independent of Sections 2 to 6". *What is wrong:* this is true for the proofs, but the examples "p <= 6" in (I3) and (J3) use Theorem F'; and L' uses also [V3] (Q3) and Lemma 0. *How serious:* trivial; already repaired in the later version of the working text.

## 4. The critical points

### (a) The measures

**Limit and independence of the cut-off.** Correct. If q_1 = q_2 on [-r,r], Lemma 13 and the Cauchy-Schwarz inequality give |∫F dν_L[q_1] - ∫F dν_L[q_2]| <= C_F e^{-r/4}, where C_F depends on F and p, but not on L, r or ϑ. This is applied to ϑ_L and ϑ^{(r)} = ϑ θ(·/r). For fixed r the integrals with ϑ^{(r)} converge as L -> infinity, because the density with respect to g_L is bounded and continuous; so ∫F dμ_L^ϑ converges. Two cut-off functions θ, and the identity μ^1 = μ, are the case r = L. For μ^{ϑ_n} -> μ one lets n -> infinity for fixed r, then r -> infinity.

**Lemma 13.** Correct: 1/2 (weight; the true constant is e^{1/2}/4 = 0.412...) - 2 (mass term) + 1/2 (Young) = -1. The forcing lives on |x| > r and has the size e^{-r/2}, also for the periodised weight. The moments on the lattice are bounded uniformly in h and L. Continuity of q_1, q_2 is needed only for h -> 0, and it holds wherever the lemma is used. (The discontinuous q in Step 2 enters only (7.27) and a quotient of normalising constants; measurable q is enough there.)

**Tail bounds for the maximum.** The formula exp(-c ϑ(x)^{1/2} H^{(p+3)/2}) appears only in the explanation after (L3), with the word "about". It is right: the action 2∫_0^H (s^2 + 2ϑ s^{p+1}/(p+1))^{1/2} ds is comparable to ϑ^{1/2} H^{(p+3)/2} if and only if ϑH^{p-1} is bounded from below. The proof does not use the formula. It uses, for fixed t, Gaussian tails of the maximum and of the Hoelder constant on unit intervals, from (7.27), and ∫exp(E_k/2) dμ^ϑ <= C for the local potential energy E_k. These two facts give the formula up to an arbitrarily small loss: for every ε > 0

    μ^ϑ( max over [x,x+1] of |φ| >= H ) <= C exp( -c (ϑ(x) H^{p+3+ε})^{2/(4+ε)} )   for all H > 0 and all x,

and the same for μ_L^ϑ, |x| <= L-2, with constants that do not depend on L. *Proof.* Let ε = 4δ/(1-2δ), and let B^2 be the largest of the numbers 1, [φ]^2 in C^{1/2-δ}([x-1,x+2]), and the integral of ϑ|φ|^{p+1} over [x-1,x+2]. Then P(B > λ) <= C e^{-cλ^2}. Let H be the maximum. If H <= 2B, the argument of Step 2 gives ϑ(x) H^{p+3+ε} <= C B^{4+ε}. If H > 2B, then |φ| >= H/2 on an interval of length 1, so ϑ(x) H^{p+1} <= C B^2 <= C H^2, hence (ϑ(x) H^{p+3+ε})^{2/(4+ε)} <= C H^2, and the Gaussian tail of the maximum is sufficient.

**Local energy.** Correct. ∫exp(E_k/2) dμ_L^ϑ is the quotient of the normalising constants of ν_L[q], q = ϑ_L (1 - 1/2 on [k,k+2]), and of μ_L^ϑ. Jensen's inequality and (7.27) bound it, uniformly in k and L; the limit L -> infinity is lower semicontinuity.

**Role of |ϑ'| <= C_ϑ ϑ.** Used at exactly two places: ϑ(y) >= e^{-C_ϑ} ϑ(x) for |x-y| <= 1 in Step 2, and the Lipschitz bound for ϑ in (7.17). The measures and the periodic problems do not need it.

**Places where ϑH^{p-1} < 1.** No separate case is needed. The first bound of (7.3) gives d <= 2^{-2/(1-2δ)} < 1 for every H > 0, so the last inequality of Step 2 holds for every H.

**Proposition 12.** From its proof L' uses (a), (b), (d) with k = 1 and repeats (e) and (g) without the control.

### (b) Uniqueness by Gronwall's inequality

* *What is used of u and v.* The first part of (0.15) gives (7.13) for large X. The second part gives 2ϑ|b| <= C A (log X)^{1-κ} for |x| <= X. The time quotient in (0.15) is not needed for uniqueness; it does no harm.
* *Weight.* ϖ = 1 on [-X/4, X/4] and ϖ = 0 for |x| >= X. It moves inwards with the speed v = X^{1-1/200}, and the term -v q_M^2 absorbs the dispersion C M q_M^2, because M <= N_0 <= X^{1-1/100}. The kernels have polynomial decay only; (b4) is proved for such kernels and for weights of this kind.
* *Terms.* ϑa is real and drops out. ϑb gives the factor (log X)^{1-κ}. The commutators, summed over the dyadic M from N_1 to N_0, give at most S + X^{-1/2}. The frequencies above N_0 are contained in the terms X^{-1/3}.
* *Exponential factor against boundary terms.* S' <= C A (log X)^{1-κ} S + X^{-1/2} and S(0) = 0. The factor is exp(C A T (log X)^{1-κ}) = X^{C A T (log X)^{-κ}} = X^{o(1)} for every fixed T, against X^{-1/2}. So one step on [0,T] is enough. T enters only through "X large" (also through v T <= X/4).
* *Exponent.* With l = log|x|: ϑH^{p+3} is at most of order l^2, and ϑH^{p-1} = ϑ^{4/(p+3)} (ϑH^{p+3})^{(p-1)/(p+3)}. This gives the exponent (2(p-1)-4β)/(p+3), which is < 1 exactly if 4β > p-5. With δ > 0 it is ((2+e/2)(p-1) - (4+e)β)/(p+3+e), e = 4δ/(1-2δ), and tends to the first number for δ -> 0.
* *Order of the constants.* First δ = δ(p,β), then κ. For the uniqueness first ε = ε(p), then A (which depends on u, v, T, ε), then X. No constant is used before it is chosen.

### (c) (L1), (L2), (L3)

* **(L1).** Existence: limits in law of periodic solutions, with (7.28). The claim in Step 2 uses only the laws at fixed times and the equation, so nothing is assumed about joint laws, and every random solution with (7.28) is in the class (0.15) almost surely. The class is a Borel set (countably many closed conditions) and invariant under translations in time, and u -> u(0) is injective on it. So the theorem of Lusin and Souslin gives Borel maps on a Borel set of full measure; the flow property follows from the invariance under translations in time, and the invariance of the measure is (7.28). Correct.
* **(L2).** The zeros of ϑ_L do no harm. On the circle only 0 <= ϑ_L <= 1 and ϑ_L in C^1 are used. The second bound in (0.15) is claimed and used only for the limits, whose coefficient is ϑ > 0. Uniqueness of the limit in law of (u_n, φ) and φ_n -> φ in probability give convergence in probability, as in Corollary G'. Correct.
* **(L3).** The constants in Lemma 8 (b) depend on p, T, δ only, because 0 < ϑ_n <= 1, and not on C_{ϑ_n}, β_n; so the laws are tight. The limits have the laws lim μ^{ϑ_n} = μ, and they solve (NLS) because ϑ_n -> 1 locally uniformly. The constants in (0.14) are used only to define S^{ϑ_n} for fixed n. The last statement is a correct use of the definition of "the invariant dynamics is unique for p". (L3) gives no information on uniqueness for p > 6, and the text does not claim any. Correct.

### (d) The remark with (7.30)

Correct. The decay of ϑ is used only in the last lines of Step 2 and in Step 3. Since ϑ <= 1 and (4+e)/(p+3+e) >= 4/(p+3), the new second bound follows for small δ. With X = X_n one gets S' <= (λ_n log X_n + C) S + X_n^{-1/2} with λ_n -> 0, so S <= X_n^{-2/5}, and a sequence X_n -> infinity is enough for u = v. (0.14) with β > (p-5)/4 implies (7.30) if ε_0 < (4β-p+5)/(p+3).

Example: for |x| <= r_n^4 the quotient is at most C (log r_n)^{2(p-1)/(p+3)+ε_0} / (log r_n)^3, and 2(p-1)/(p+3) < 2. For r_n^4 <= |x| <= X_n = r_{n+1}^{1/2} it is at most C (log X_n)^{e'-1} with e' < 1. Both tend to 0. The condition r_n^4 <= r_{n+1}^{1/2} means 8 log r_n <= log r_{n+1}; it follows from log r_{n+1} >= (log r_n)^3 and log r_n >= 3. The condition |ϑ'| <= C_ϑ ϑ, which is still required, can be satisfied, because the transition regions are long.

### (e) p >= 2 and p > 1; β = 0

* p >= 2 is used at one place only: a and b are Lipschitz functions of (u,v), in (7.17). [V3] Lemma 0, Lemma 8, Lemma 13 and Step 2 hold for p > 1. For 1 < p < 2 the coefficients are Hoelder continuous with exponent p-1, the commutators gain M^{-(p-1)/2+} instead of M^{-1/2+}, and the argument still closes (Section 6). So p >= 2 is a convenience and not a hidden restriction.
* β = 0 is allowed for 2 <= p < 5, where the exponent 2(p-1)/(p+3) is < 1. With ϑ = 1 this agrees with BS, Theorem 1.1 (3 <= p <= 5), and with Theorems A', F', G' (p <= 6): μ^1 = μ, and the flow is the same.
* For p = 5 Theorem L' needs β > 0, while BS treat p = 5, ϑ = 1. There is no contradiction: the exponent is then exactly 1, one step on [0,T] fails, and BS use short time steps. Theorem L' does not claim the borderline β = (p-5)/4. For p = 7 the condition is β > 1/2, as in the text.
* (0.14) requires ϑ > 0. So L' for p = 3 does not contain the results in F1 for coefficients with zeros. This is not an error.

### (f) Sections 0, 8, 9

The complete list is in Section 9 below. No sentence claims more about (NLS) with p > 6 than is proved. "Unique in law" is used correctly for J' and K': the conditional law given u(0), among solutions with the law μ at every time. The text says explicitly that pathwise uniqueness is not claimed. For L' "uniqueness" without "in law" is right: it is a deterministic statement in the class (0.15), and u(t) = S^ϑ_t u(0) almost surely for all random solutions with the laws μ^ϑ. "In probability" is used correctly in (J3), (K2), (L2), (L3). Kulik-Scheutzow: see F3.

## 5. Line-by-line check: what else was verified

* *(7.27).* [V3] (Q3) requires an even convex W and a positive definite A. This holds for the Galerkin approximations with 0 <= q <= 1 and for the lattice measures.
* *Lemma 13.* ϖ_0'' <= ϖ_0/4; the discrete Laplacian of the periodised weight is <= 1/2 times the weight for h <= 1; 2 Re(conj(w) Δ_h w) <= Δ_h |w|^2; monotonicity of f_p; the weight is <= C e^{-|x|/2} on |x| <= πL; the choice τ = r; convergence of the lattice measures as h -> 0; Fatou's lemma.
* *Periodic problem.* [V3] Lemma 0 with ϑ_L f_p(v): conservation of the mass and of the Hamiltonian, Liouville's theorem, uniform Hoelder bounds, comparison of two Galerkin solutions. ϑ_L is in C^1(T_L), because θ(·/L) vanishes for |x| >= 2L and 2L < πL.
* *Lemma 8 (b).* With H = 1 its proof uses only (7.27), (M2), the equation and |ϑ f_p(u)| <= |f_p(u)|. So it holds with the coefficient, uniformly in L >= 10 and in ϑ, and also on the line.
* *(7.29).* Union over k and over the times in a grid of width (R+|k|)^{-1}; between the grid points the third bound of (7.3).
* *Step 2, exponents.* 2/(1-2δ) = 2+ε_1, 1+1/(1-2δ) = 2+ε_1/2, 1-(p-1)/(p+3+ε_1) = (4+ε_1)/(p+3+ε_1).
* *Step 3.* Equation for w_M, (7.17), (7.18), (7.20) with ϑa, ϑb; the sum over M; S <= X^{-2/5}; then |w_M| <= C M^{1/2} s_M for M <= X^{1/8} and (7.18) for the larger M give |v-u| <= X^{-1/20} on |x| <= X/8.
* *Step 4.* The steps "Limits" and "Convergence" of the proof of G' with ϑ_{L_n} f_p(u_n) -> ϑ f_p(u) locally uniformly, and uniqueness from Step 3 in place of Theorem F'. The Borel maps as in the proofs of (D2) and (I1).

## 6. Second derivation of the critical step (uniqueness), without Proposition 12

Let u, v be in the class (0.15), w = v-u, w(0) = 0, and let δ > 0 be small, depending on p. K denotes constants that depend on p, T, A, C_ϑ, δ; R is large. Let P = P_{<=R}, with a kernel bounded by C R (1+R|z|)^{-30}, and σ(x) = (1+x^2/R^2)^{-4}. Then

* σ(x) <= C (1+|x-y|/R)^8 σ(y), |σ'| <= (4/R) σ, and the integral of σ (1+|x|)^s over |x| > R^2 is at most C R^{-6+2s} for 0 <= s <= 1.

Let ||f||^2 = ∫σ|f|^2 and M(t) = ||P w(t)||^2. With c_1 = ϑa (real) and c_2 = ϑb

    d_t Pw = i d_x^2 Pw - i (c_1 Pw + c_2 conj(Pw)) - i [P,c_1] w - i [P,c_2] conj(w).

1. Dispersion: at most (8/R) ||Pw|| ||d_x Pw|| <= C M.
2. The term with c_1 Pw gives 0.
3. The term with c_2: 2∫σ ϑ|b| |Pw|^2 <= C A (log R)^{1-κ} M + R^{-5}. Split at |x| = R^2.
4. |c_i(x)-c_i(y)| <= K (1+|x|)^{pδ} |x-y|^{1/2-δ} (1+|x-y|). By Schur's test ||[P,c_i] w|| <= K R^{-1/2+(2p+1)δ} ||w|| + R^{-2}, and ||w|| <= M^{1/2} + ||P_{>R} w|| <= M^{1/2} + K R^{2δ}.

So M' <= (C + C A (log R)^{1-κ}) M + R^{-1+(4p+8)δ} and M(0) = 0. For every fixed T this gives M <= T exp(C T + C A T (log R)^{1-κ}) R^{-1+(4p+8)δ} <= R^{-3/4} on [0,T] for large R.

5. For |x| <= R and N = R^{1/2}: |P_{<=N} w| <= C N^{1/2} M^{1/2} <= C R^{-1/8} and |P_{>N} w| <= K R^δ N^{-1/2+δ}. R -> infinity gives w = 0. QED

*Variants.* With (7.30) take R = X_n^{1/2}: then 2ϑ|b| <= λ_n log X_n for |x| <= R^2, and exp(T λ_n log X_n) = R^{2Tλ_n} = R^{o(1)}. For 1 < p < 2 replace -1/2 in step 4 by -(p-1)/2; then M <= R^{-(p-1)+}, and N = R^{(p-1)/2} works in step 5.

(The weight e^{-|x|/R} would not be allowed here, because the kernels of P_{<=R} do not decay exponentially. The object does not make this mistake.)

## 7. Second derivation of the comparison of the measures, instead of Lemma 13

On the lattice of Lemma 13 let q_1 = q_2 on [-r,r]. By the Markov property the law of φ in (-r,r), given φ for |x| >= r, depends only on z = (φ(-r), φ(r)), and it is the same kernel Q_z for q_1 and q_2. For two boundary values z, z' solve the Langevin equations in (-r,r) with fixed boundary values and the same noise. By convexity, and since Re conj(w(x)) w(x±h) <= |w(x)| |w(x±h)|, the difference w satisfies

    d|w|/dτ <= Δ_h|w| - |w| .

The function G(x) = (|z_- - z'\_-| + |z_+ - z'\_+|) cosh(αx)/cosh(αr), with (2cosh(αh)-2)/h^2 = 1, satisfies Δ_h G = G, and G >= |w| at x = ±r. By the maximum principle and τ -> infinity there is a coupling of Q_z and Q_{z'} with |φ_1-φ_2| <= G. Now take z, z' independent, with the laws given by q_1, q_2. As E|φ(±r)| <= C, we get for h -> 0

    E|φ_1(x)-φ_2(x)| <= C cosh(x)/cosh(r)   for |x| <= r,

and therefore |∫F dν_L[q_1] - ∫F dν_L[q_2]| <= C_F e^{-r}. This gives everything that Step 1 takes from Lemma 13, with a better rate that is not needed.

## 8. Attempts to break the statements

By hand: ϑ = 1 with p < 5; ϑ with compact support (excluded by (0.14), harmless); β = (p-5)/4 (the exponent is 1 and the argument fails, as it should); L small compared with the supports of the functions F in Step 1 (the estimate is trivial, as the text says); a negative exponent e_1 (harmless); T large. Nothing broke.

Numerically (programs in `checks/larger-p-supplement-audit-b`, all run again before this report; evidence only, not proof):

* `check_L.py`: the identities for the exponents (symbolic); for p = 7, β = 1/2 the exponent is exactly 1. The largest quotient (discrete Laplacian of the periodised weight)/(weight) is 0.2507 for h <= 1; the proof needs 0.5. The identity f_p(v)-f_p(u) = a(v-u) + b conj(v-u) holds to 28 digits for p = 2, 2.5, 3, 7.
* `transfer.py`: transfer operator on R^2, radial part. If the coefficient 1 is replaced by 0 outside [-R,R], E|φ(0)|^2 changes by 0.234 e^{-3.32R} (p = 3) and 0.211 e^{-4.34R} (p = 7), much faster than the proof needs. One-point tails for constant ϑ = 1, 0.1, 0.01 agree with the action in 4 (a); for example p = 7, ϑ = 0.01, H = 3.5: -log P = 19.6, action 17.2.
* `lemma13_mc.py`: simulation of the coupling of Lemma 13 (L = 4, 100 lattice points, 150 samples, q_1 = 1, q_2 = 1 on [-r,r] and 0 outside). The left side of the lemma divided by e^{-r/2} is 0.34, 0.35, 0.33, 0.31 (p = 3) and 0.65, 0.62, 0.61, 0.53 (p = 7) for r = 2, 4, 6, 8: bounded, as claimed.
* `example730.py`: worst case of the example after (7.30) with log r_1 = 3, log r_{n+1} = (log r_n)^3, p = 7. The quotient in (7.30) for n = 1,...,5 is 1.47, 0.98, 0.94, 0.84, 0.59 (β = 0.51) and 1.54, 0.83, 0.56, 0.17, 0.005 (β = 0.6). It tends to 0, slowly if β is close to (p-5)/4.

## 9. The sentences on J', K', L', one by one

"ok" means: correct, and not stronger than what the theorems state. (The proofs of J' and K' are the part of the other auditor.)

| Place in version 10 | Content | Result |
|---|---|---|
| Status line | J': uniqueness in law and limit L -> infinity, thermostat of arbitrarily small fixed strength, p >= 2 | ok |
| Status line | K': uniqueness in law also if the thermostat acts only far away | ok |
| Status line | L': limit measure, invariant flow, uniqueness, convergence in probability | ok; add β >= 0 (F5) |
| Reading guide | independence of Sections 2 to 6 | F8 |
| Before H' | "random invariant solution", "unique for p", Ψ | ok; used correctly in (J3), (K2), (L3) |
| J', introduction | formal Gibbs measure, Langevin dynamics, damping rate <= ϰ, no smoothing effect, infinite speed | ok |
| J', introduction | direct comparison "closes only for p <= 5, exactly as for (NLS)" | ok: 2(p-1)/(p+3) <= 1 means p <= 5 |
| J', introduction | the law "does not feel a very small perturbation at low frequencies" | ok as explanation |
| After (0.11) | absolute convergence; Schwartz functions for each t almost surely | ok |
| After (J3) | the limit exists, is unique in law, invariant, polynomial rate, uniform for ϰ >= L^{-c} | ok |
| After (J3) | "This does not mean that for p > 6 the limit exists if ϰ(L) -> 0 ... it is open whether these limits are unique, and whether they are the limits of the solutions u_L" | ok |
| After (J3) | neither pathwise uniqueness nor that u is a function of (u(0),W) | ok |
| After (K2) | unique in law if (NLS) is changed only outside an arbitrarily large interval, by a thermostat that acts everywhere outside; ϱ may tend to 0, not faster than \|x\|^{-1/(40k)} | ok |
| After (K2) | "Inside the interval the equation is exactly (NLS); but ... the theorem does not give uniqueness for (NLS) itself"; open for p > 6 if the interval tends to R | ok |
| L', example in (0.14) | ϑ = 1 on [-R_0,R_0], (log\|x\|)^{-β} for \|x\| >= 2R_0, R_0 >= 2 | ok (log 4 > 1) |
| After (L3) | (log\|x\|)^{-1/2-ε} for p = 7; list of what is proved; "we do not give a rate" | ok |
| After (L3) | probability of a peak; ϑ\|u\|^{p-1} at most of order (log\|x\|)^{(2(p-1)-4β)/(p+3)} | ok, also if the exponent is negative (Gaussian peaks give (p-1)/2-β, which is then smaller) |
| After (L3) | "This is not deep"; what is missing for (NLS) is "a power of log\|x\| at infinity" | ok |
| Idea (5) | drift; w of size X^{-1/4}; no exponential loss; Girsanov; exp(C(log X)^{1/2}) = X^{o(1)} for K' | ok, agrees with (7.22) and the bound for h |
| Idea (5) | Kulik-Scheutzow, Section 3, "control and reimburse" | correct (F3) |
| Idea (5) | "It is not shown that two solutions with the same noise stay close" | ok |
| Section 8, J' | the same as I' "in the sense of laws and with a polynomial rate"; uniform for L^{-c} <= ϰ <= 1 | ok |
| Section 8, J' | "Nothing is truncated or smoothed there" | F4 |
| Section 8, K' | thermostat only outside an arbitrarily large interval, ϱ -> 0 slowly | ok |
| Section 8, L' | limit measure, invariant flow, uniqueness, convergence in probability without a rate | ok; add β >= 0 (F5) |
| Section 8, "Not settled" | J', K', L' are listed as results on changed equations only | ok |
| Section 9 (8) | method known; new: infinite volume limit of a dispersive equation without decay, thermostat switched off in an interval | the claims stand; add F2, F3 |
| Section 9 (9) | "only the statement is new" | F1 |
| Section 9, last items | no later result than BS for p > 5 | confirmed up to 30 December 2026 |

## 10. Literature

Search on 30 December 2026: arXiv API (about 65 queries: Gibbs measures on the line, infinite volume, damped and stochastic Schroedinger equations, thermostats, inhomogeneous nonlinearities, uniqueness in law, generalised couplings), Crossref, web. I found no paper that contains L', J' or K', and no result for p > 5 on the line later than BS (version 2 of 22 December 2026).

Of every paper that is cited in this report I read the abstract and the places cited, in the arXiv version given. I read more of 1405.5107v1, 1507.03820v2 and 1512.02069v3 (introductions; Appendix A of the last), 1409.2327v1 (Section 2), 1808.06050v1 (Sections 3 and 4.2) and BS (introduction, Lemma 3.15, Proposition 5.4). Journal data are from Crossref; I did not see the journal versions.

Related recent papers without conflict: F. Klaus, arXiv:2609.29147v2 (17 Oct 2026), and S. Kotani, Y. Wang, J. Xu, S. Zhang, arXiv:2609.23324v1 (20 Sep 2026): deterministic results for the cubic equation with data that do not decay.

## 11. What I did not check

* The proofs of Theorems J' and K' (the other auditor). I read them once and used only the statements.
* Theorems A' to I' were taken as given. I checked only how they are used in L'.
* Bourgain's paper of 2000 is not openly available; I did not see it.
* I did not open the reports of other readers.
