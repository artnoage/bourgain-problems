*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-INVARIANT-MEASURE.md`: Section 4, Theorem 1 with the remarks, Sections 5 and 6 with the literature, and a second reading of Section 3; Sections 0 to 3 and 5 are the subject of the report `AUDIT-INVARIANT-MEASURE-A.md`. The findings 1 to 5 are carried out in the published version (from finding 5, item 4, without the quotation, which was read only in an OCR text); the proof in Section 5.1 is not repeated there, only named. Added on 31 December 2026: the question at the end of the corrected text in finding 1 (whether $`h_A>0`$ almost everywhere on $`𝒳`$) has been answered since then for the measure which is constructed in the note; see the correction in the note. The programs are in `checks/invariant-measure-audit-b`. sha256 of the original report: 97972baf657c3b1274ec584216c8a0cf45b61283938ac84a5ff68d7300e1f145.*

# Audit B of `NOTE-INVARIANT-MEASURE.md`

Part B: Section 4 line by line, Theorem 1 with its four assertions, the remarks in Section 1, Sections 5 and 6 with the literature, and a second reading of Section 3.

Object: the audited version of `NOTE-INVARIANT-MEASURE.md`, 30 December 2026 (32459 bytes, sha256 `9d56f8237f5761fba45a8ec76005cacd9cf16ad57d0c513357a50c7fd34a6203`). It depends on [K], the audited version of `../p130/NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md` (one file at that time; 209266 bytes, sha256 `f50d5e5fe0cbe084bdd659a85e4d55eff4eced12f33b489ac20935b8ba968c0a`). I did not look at the report of any other reader. "Line n" is line n of the audited file.

[K] is taken as given. I read it once completely, and I read again the statements and proofs of [K] on which this text relies (list in Section 4).

## 1. Result

**Theorem 1 is correct if [K] is correct.** I found no gap in Section 3 or in Section 4. One sentence in Section 5 is false as it stands (finding 1), but the theorem does not depend on it. In the proof of (c) one sentence is missing (finding 2). The other findings are cosmetic or recommend additions to the text.

| Item | Verdict |
|---|---|
| Section 3, Proposition 3.1 (second reading, given [K]) | VALID |
| Section 4.1: flow, set $`𝒳`$, persistence, (4.1) | VALID |
| Section 4.2: Liouville, (4.2), (4.3), (4.4) | VALID |
| Section 4.3: invariance of $`\mu_\infty`$ | VALID |
| Theorem 1 (a) | VALID |
| Theorem 1 (b) | VALID |
| Theorem 1 (c) | VALID WITH MINOR FIXES (finding 2; the repair is complete) |
| Theorem 1 (d) | VALID |
| Theorem 1 as a whole | VALID WITH MINOR FIXES (only finding 2) |
| Remarks 1–5 after Theorem 1 | VALID |
| Section 5 | VALID WITH MINOR FIXES (finding 1) |
| Section 6 and the quotations in Section 1 | VALID; additions recommended (finding 5) |
| **Part B as a whole** | **VALID WITH MINOR FIXES** |

I derived the passage from Proposition 3.1 to the invariant measure in three other ways (Section 5). The first of them is shorter than the text and needs no mean over the time.

## 2. Findings

### Finding 1. Section 5, item 2, line 223: a false sentence on what is open (minor)

Text: "a measure whose support is the whole space $`H^\sigma`$ (we do not know whether $`h_A>0`$ almost everywhere; by (b) this can fail only on a set of small Gaussian measure)".

It is known that this fails. By (a) $`\mu_A(𝒳)=1`$. By Section 4.1 an orbit which meets $`ℬ`$ stays in $`\{\|u\|_{H^1}\le2r_0\}`$, so $`𝒳\subset\{\|u\|_{H^1}\le2r_0\}`$. The complement of this ball has positive $`\rho_A`$-measure (already $`|u_0|>2r_0`$ has positive probability), and $`h_A=0`$ almost everywhere there. So "$`h_A>0`$ a.e." is false for every measure as in the theorem, and its support is never the whole space.

Corrected text: "a measure whose support is the whole space $`H^\sigma`$. By construction $`\mu_A(𝒳)=1`$ and $`𝒳\subset\{\|u\|_{H^1}\le2r_0\}`$, so $`h_A=0`$ outside $`𝒳`$. This is a set of positive Gaussian measure (at most $`CA`$). We do not know whether $`h_A>0`$ almost everywhere on $`𝒳`$; by (b) this can fail only on a set of small Gaussian measure."

### Finding 2. Section 4.4 (c), line 215: a missing sentence (very minor)

The flow $`\Phi_t`$ is defined on $`𝒳`$. For $`m_\varphi`$ to be an invariant measure of this flow one needs $`𝒦(𝕋^{ℤ})\subset𝒳`$, but the definition of $`𝒯_*`$ gives only $`\varphi\in𝒳`$. The inclusion is true. Text to be added after the definition of $`m_\varphi`$:

"By Kronecker's theorem every orbit $`\{𝒦(\theta+t\widehat\omega):t\inℝ\}`$ is dense in $`𝒦(𝕋^{ℤ})`$. As $`\varphi\in𝒳`$, the torus meets the open set $`ℬ`$. Hence every orbit on it meets $`ℬ`$, and $`𝒦(𝕋^{ℤ})\subset𝒳`$. So $`𝒦`$ is a homeomorphism onto its image, which conjugates the translations by $`t\widehat\omega`$ with $`\Phi_t`$."

In the same paragraph the measurability of $`\varphi\mapsto\int\psi\,dm_\varphi`$ should be mentioned: on $`𝒯_*`$ it is the limit of the continuous functions $`\frac1T\int_0^T\psi(\Phi_t\varphi)dt`$, $`T=1,2,\dots`$

### Finding 3. Cosmetic points

* Line 169: $`𝒳`$ is open because $`\{u:\Phi_su\inℬ\}`$ is open for each $`s`$ (continuous dependence), and $`𝒳\subset\{\|u\|_{H^1}\le2r_0\}`$. Both facts are used later and should be stated.
* Lines 185–195: (4.2) is stated for $`E_N`$ and used for the smaller set $`E_N'`$. The same proof gives it, since $`\psi\ge0`$.
* Line 203: $`(t,u)\mapsto𝟏_B(\Phi_tu)`$ is a Borel function on $`ℝ\times𝒳`$, because $`(t,u)\mapsto\Phi_tu`$ is continuous. So $`\mu_T`$ is well defined. One sentence is enough.
* Line 49 (Remark 3): "not ergodic" is true for every $`\mu_A`$ as in (b), because the mass is invariant and not constant. "Its ergodic components are carried by single tori" needs the choice in (c).

### Finding 4. What is new and what stays open (recommended wording)

Section 5 is fair, and item 1 says openly that the measure is an integral over invariant tori. In Section 0 this appears only in passing (line 11), and the limits of the result appear only in Remark 1 and Section 5. Bourgain's text of 2002 names "Kolmogorov–Arnold–Moser-type results" among the known cases, so a reader of the summary may ask what is new. I recommend for Section 0: "The measure depends on $`\sigma`$; measures on $`C^\infty(𝕋)`$ are not obtained. By [K] the measure can be chosen as an integral over invariant tori of full dimension. What is new is that this integral is absolutely continuous with respect to a Gaussian measure."

To the list in Section 5, item 2, one can add a question which is open as far as I know: does (1.1) with $`f`$ not linear have an invariant measure on smooth functions which is not an integral over tori? The limit measures of Kuksin, Shirikyan and Sy are candidates, but little is known about their support, as Section 6 says.

### Finding 5. Section 6: literature (recommended additions; I found no error)

1. *Equations with a conserved norm of high order.* If the equation may depend on $`\sigma`$, invariant measures on smooth functions are known for equations which are not regarded as integrable. G. Genovese, R. Lucà and N. Tzvetkov (arXiv:2103.04408v3, 30 June 2022, Theorem 1.1; cited in Section 6 for another purpose) prove for every $`\beta>1`$ that the Gaussian measure with the variances $`(1+|n|^\beta)^{-1}`$ is invariant for $`\partial_tu+\partial_t|D_x|^\beta u+\partial_xu+\partial_x(u^2)=0`$ on the circle. It lives on $`C^\alpha`$, $`\alpha<\frac{\beta-1}2`$; the reason is the conservation of the $`H^{\beta/2}`$-norm. In the same way the Gibbs measure of the defocusing equation with $`(-\partial_x^2)^k`$ in place of $`-\partial_x^2`$ lives on $`H^{k-1/2-}`$ (for $`k=2`$ see the comment after Theorem 1.2 in T. Oh, N. Tzvetkov, arXiv:1508.00824v2). Kuksin's sentence speaks of "a non-integrable Hamiltonian PDE" in general. So the text should say that its point is a fixed equation of second order and arbitrary $`\sigma`$.
2. *Parameters.* The closest result with parameters is L. Biasco, L. Corsi, G. Gentile, M. Procesi, arXiv:2412.02648v2 (25 January 2025), Theorem 2.3: for the quintic equation with a random convolution potential and Gevrey data, asymptotically full product measure of the data gives almost periodic solutions. It is cited in [K, Section 12] and deserves a sentence here. No invariant measure is stated there, the map between the data and the linear solutions is "bi-Lipschitz (non-symplectic)", and about Gaussian data they write "we did not investigate further such an issue" (p. 12).
3. "Little is known about the support of these measures" (line 233) is right for Schrödinger equations. For the two-dimensional Euler equations the limit measures on $`H^2`$ are known to vanish on sets of finite Hausdorff dimension: S. Kuksin, A. Shirikyan, *Mathematics of Two-Dimensional Turbulence* (2012), Corollary 5.2.15; quoted as Theorem 1.8 in M. Latocca, arXiv:2002.11086v4. I recommend "For Schrödinger equations little is known …".
4. Optional. An earlier source of the question is J. Bourgain, J. Math. Pures Appl. 76 (1997), 649–702, introduction: "the most important challenge is perhaps the question if we may produce an invariant measure which is supported by smooth functions". I read only an OCR text, so the wording should be checked in the original. A recent addition on fixed times in two dimensions is L. Tolomeo, N. Visciglia, arXiv:2512.13113v1.

## 3. Answers to nine groups of questions, (a) to (i)

### (a) Section 4.1

*Global flow for small data, any sign of $`f`$: yes.* Let $`x(t)=\|u(t)\|_{H^1}^2`$. Since $`\langle n\rangle^2\le1+n^2\le2\langle n\rangle^2`$ and mass and energy are conserved, $`x(t)\le2x_0+Cx_0^2+Cx(t)^2`$ as long as $`x(t)\le1`$. Only $`|P(u)|\le C(f)\|u\|_{H^1}^4`$ is used, never the sign of $`P`$ or of $`f`$. At a first time with $`x(t)=4x_0`$ we would have $`2\le17Cx_0`$. So for $`17Cr_0^2<2`$, $`r_0<\frac12`$, even $`\|u(t)\|_{H^1}\le2\|u(0)\|_{H^1}`$ holds for all $`t\inℝ`$.

*Same $`r_0`$ for all Galerkin systems: yes.* $`H_N`$ and $`P_N`$ are the restrictions of $`H`$ and $`P`$ to $`ℂ^{ℤ_N}\subset H^1`$, so the constant $`C`$ is the same.

*$`𝒳`$ open, flow continuous: yes.* If $`\Phi_su\inℬ`$, then $`\Phi_su'\inℬ`$ for $`u'`$ near $`u`$, by continuous dependence on $`[0,s]`$. All orbits in $`𝒳`$ stay in $`\{\|u\|_{H^1}\le2r_0\}`$, so the nonlinear term has one Lipschitz constant $`C`$ there, and $`\|\Phi_tu-\Phi_tu'\|_{H^1}\le e^{C|t|}\|u-u'\|_{H^1}`$ on $`𝒳`$. With the continuity in $`t`$ this gives the continuity on $`ℝ\times𝒳`$.

*Persistence of $`H^\sigma`$: yes*, by the quoted tame estimate and Gronwall's lemma, for $`t`$ and $`-t`$. So $`𝒳\cap H^\sigma`$ is mapped onto itself.

*(4.1): correct.* The Galerkin system is $`\mathrm iu^N_t=-\partial_x^2u^N+\Pi_Nf(|u^N|^2)u^N`$, so the splitting into $`(1-\Pi_N)f(|u|^2)u`$ and $`\Pi_N[f(|u|^2)u-f(|u^N|^2)u^N]`$ is right. $`\Pi_N`$ is a contraction of $`H^1`$, the free group is isometric, both solutions stay in $`\{\|u\|_{H^1}\le2r_0\}`$, and the first term tends to $`0`$ uniformly for $`|t|\le T`$ by compactness.

### (b) Section 4.2: $`E_N`$, Liouville, $`E'_N`$

*Sets.* $`u\mapsto\sup_t|ℰ(\Phi^N_tu)-ℰ(u)|`$ is lower semicontinuous, so $`E_N`$ is closed. $`E'_N`$ is compact and $`\chi_N`$ is a Borel function. The measurability of the event $`v\in𝒢`$ in the proof of Proposition 3.1 causes no problem: for every admissible $`s`$ it is contained in $`\{u\in E_N\}`$, and Fubini's theorem is applied to the closed set $`E_N`$.

*Liouville.* In the coordinates $`u_n,\bar u_n`$ the divergence of the vector field $`\dot u_n=-\mathrm i\partial_{\bar u_n}H_N`$ is $`\sum_n(-\mathrm i\partial_{u_n}\partial_{\bar u_n}H_N+\mathrm i\partial_{\bar u_n}\partial_{u_n}H_N)=0`$, and the flow is complete. The density $`\prod(\pi\bar a_n)^{-1}e^{-ℰ}`$ is right for $`𝐄|\gamma_n|^2=1`$.

*(4.2).* The inequality $`e^{-ℰ(u)}\le e^\delta e^{-ℰ(\Phi_t^Nu)}`$ holds for $`u\in E_N`$ and every $`t\inℝ`$ by the definition of $`E_N`$. It is used only there. Afterwards the domain of integration is enlarged, which is allowed because $`\psi\ge0`$.

*$`E'_N`$.* $`E_N\setminus E_N'\subset\{\|u\|_{H^1}>\frac12r_0\}`$ has at most the measure $`4r_0^{-2}\int\|u\|_{H^1}^2d\rho\le CA`$. So $`\rho_{A,N}(E_N')\ge1-2A^{\epsilon/2}-CA`$.

### (c) The weak-$`*`$ limit $`\chi`$ and (4.4)

*Existence.* $`L^1(\rho)`$ is separable, because $`H^1`$ is a separable metric space. So bounded sequences in $`L^\infty(\rho)`$ have weak-$`*`$ convergent subsequences. The text does not claim that $`\chi`$ is an indicator function, and does not need it.

*$`\chi=0`$ outside the ball.* For $`g\in L^1(\rho)`$ $`\int\chi_N𝟏_{\{\|u\|_{H^1}>r_0/2\}}g\,d\rho\to0`$ by dominated convergence, because $`\|\Pi_Nu\|_{H^1}\to\|u\|_{H^1}`$.

*Product of the two sequences.* If $`G_N\to G`$ in $`L^1(\rho)`$, then $`|\int\chi_N(G_N-G)d\rho|\le\|G_N-G\|_{L^1}`$ and $`\int\chi_{N_l}G\,d\rho\to\int\chi G\,d\rho`$. Here $`G_N(u)=𝟏_{ℬ}(u)\psi(\Phi^N_t\Pi_Nu)`$, and (4.1) is available on $`ℬ`$. Correct.

*From continuous functions to Borel sets.* For closed $`F`$ take $`\psi_k=(1-k\,\mathrm{dist}(\cdot,F))_+\downarrow𝟏_F`$. A finite Borel measure on a metric space is inner regular with respect to closed sets. Correct.

*Negative $`t`$.* (4.1) is proved for $`|t|\le T`$, and $`E_N`$ is defined with all $`t\inℝ`$. So (4.4) holds for all $`t\inℝ`$.

### (d) Section 4.3

*Measurability:* see finding 3. *$`h_T`$:* $`\mu_T(B)\le e^\delta\rho(B)`$ for all Borel sets gives $`0\le h_T\le e^\delta`$. *Limit:* weak-$`*`$ compactness as above. The test function $`1`$ gives $`\mu_\infty(H^1)=\kappa\ge1-3A^{\epsilon/2}>0`$, so the measure is not zero. The test function $`𝟏_{H^1\setminus𝒳}`$ gives $`\mu_\infty(H^1\setminus𝒳)=0`$.

*Invariance for all bounded Borel functions:* correct. The convergence $`h_{T_k}\to h`$ is tested with functions in $`L^1(\rho)`$, and $`\psi`$ and $`\psi\circ\Phi_\tau`$ (extended by $`0`$) are such functions. This is where the bounded density is used.

### (e) Section 4.4

*(b).* $`e^\delta/(1-3A^{\epsilon/2})\le1+4A^{\epsilon/2}`$ for small $`A`$, since $`\delta=4A^{1/2}\ll A^{\epsilon/2}`$. The formula $`\sup_B|\mu(B)-\rho(B)|=\int(\frac h\kappa-1)_+d\rho`$ is right, and $`4A^{5\cdot10^{-6}}\le A^{10^{-7}}`$ for $`A`$ below an absolute constant.

*(c), the set $`𝒯_*`$.* $`C(𝕋^{ℤ},ℋ)`$ is a Polish space. The conditions on $`(\varphi,\widehat\omega,𝒦)`$ are closed, except $`\varphi\in𝒳`$, which is open, and $`k\cdot\widehat\omega\ne0`$ and the injectivity, which are countable intersections of open conditions. So $`𝒯_*`$ is a projection of a Borel set, hence analytic and measurable for the completion of every Borel measure. It is invariant, because $`\Phi_t𝒦(\theta)=𝒦(\theta+t\widehat\omega)`$.

*(c), use of [K, Theorem 2].* What is used is assertion (a) of [K, Theorem 1] for the Gaussian data [K, (1.6)] with probability at least $`1-A^{10^{-6}}`$. This is stated there. So $`\mu(𝒯_*^c)\le(1+4A^{\epsilon/2})(A^{10^{-6}}+CA)\le2A^{10^{-6}}`$. The restriction of an invariant measure to an invariant set is invariant, and the density is at most $`1+3A^{10^{-6}}`$, since $`\epsilon/2=5\cdot10^{-6}>10^{-6}`$.

*(c), ergodic decomposition.* The characters of $`𝕋^{ℤ}`$ are given by the $`k`$ with finite support, $`k\cdot\widehat\omega\ne0`$, and trigonometric polynomials are dense in $`C(𝕋^{ℤ})`$. So the time means along every orbit on the torus converge to $`m_\varphi`$. This shows that $`m_\varphi`$ does not depend on $`𝒦`$ and that $`\varphi\mapsto m_\varphi`$ is measurable, and together with the invariance and dominated convergence it gives $`\mu_*=\int m_\varphi\,d\mu_*(\varphi)`$. With finding 2 the proof is complete.

*(d).* Upper bound: $`e^\delta\rho(B)+3A^{\epsilon/2}\le\rho(B)+4A^{\epsilon/2}`$. Lower bound: $`\rho(ℬ\cap\Phi_t^{-1}B)=\rho(ℬ)-\rho(ℬ\cap\Phi_t^{-1}B^c)\ge1-CA-\rho(B^c)-4A^{\epsilon/2}\ge\rho(B)-5A^{\epsilon/2}`$. Both are right.

### (f) Does the theorem prove too much?

I found no contradiction to a known result.

* *Linear equation* ($`f=0`$, excluded in (1.1)): $`ℰ`$ is conserved and $`\rho_A`$ is invariant.
* *Integrable cubic equation*, $`M=2k`$, $`k\ge2`$: the conserved energies are $`\|\partial_x^ku\|_{L^2}^2`$ plus terms which are bounded in terms of the $`H^{k-1}`$-norm. For the equivalent Gaussian measure with the weights $`(1+n^{2k})/A`$ they give directly a change of the quadratic form of order $`A`$ for typical data, for all times. This agrees with Proposition 3.1 and with the measures from higher conservation laws cited in Section 6.
* *Growth of Sobolev norms.* An invariant probability measure and Poincaré's recurrence theorem exclude $`\|\Phi_tu\|_{H^\sigma}\to\infty`$ on sets of positive $`\mu_A`$-measure. I know of no theorem which gives such growth for (1.1) on a set of small data of nearly full Gaussian measure. Theorem 1 says nothing on the exceptional set.
* *Non-squeezing* holds also in finite dimensions, together with Liouville's theorem. It does not exclude invariant measures.
* *A negative result on tori with a polynomial decay.* Z. Tong and Y. Li (arXiv:2610.22072v4, 20 December 2026, Theorem 1.1) construct, for the quintic equation, a special Fourier multiplier such that no forward trajectory stays in a fixed relative action neighbourhood of the torus $`|q_j|^2=A\langle j\rangle^{-M}`$. There the linear frequencies are such that $`\lambda_m-\lambda_{m+1}-\lambda_{m+2}+\lambda_{m+3}`$ is nearly $`0`$ for infinitely many $`m`$. For (1.1) $`\lambda_n=n^2`$ and this number is $`4`$. So this does not contradict [K]. By their Theorem 1.2 such a torus persists for almost every multiplier.
* *Quasi-invariance.* The papers cited in Section 6 show the absolute continuity of the transported Gaussian measure for each fixed $`t`$. This is consistent with Theorem 1.
* *$`H^{(M-1)/2}`$.* $`𝒳\cap H^{(M-1)/2}`$ is an invariant set of measure $`0`$ for $`\rho_A`$ and for $`\mu_A`$. This is no contradiction.

### (g) Different $`A`$ or $`M`$

By the theorem of Feldman and Hájek $`\rho_A`$ and $`\rho_{A'}`$ are mutually singular for $`A\ne A'`$, and also for $`M\ne M'`$. Hence so are the invariant measures. This is consistent: $`\rho_A`$-almost surely $`\frac1{2N+1}\sum_{|n|\le N}\langle n\rangle^M|u_n|^2\to A`$, so this limit exists and is a constant of the motion for $`\mu_A`$-almost every point. Proposition 3.1 shows the same: $`ℰ`$ is about $`2N+1`$ and changes by at most $`4A^{1/2}`$. Countable convex combinations of such measures $`\mu_A`$ are again invariant.

### (h) Remarks 1–5 and Section 5

All five remarks are true. Details:

* *Remark 1.* $`\sum\langle n\rangle^{-1}|\gamma_n|^2=\infty`$ almost surely, so $`\rho_A(H^{(M-1)/2})=0`$.
* *Remark 2.* The set of trigonometric polynomials is a countable union of finite-dimensional spaces. The mass is constant on a torus, because it is continuous and the orbits are dense, and its distribution under $`\rho_A`$ has a density. In (c) the ergodic components have the supports $`𝒦(𝕋^{ℤ})`$, which are homeomorphic to $`𝕋^{ℤ}`$ and so not contained in a torus of finite dimension.
* *Remark 3.* See finding 3.
* *Remarks 4, 5* are clear. It is fair to call 4 trivial.

*Is absolute continuity enough for Kuksin's formulation?* Yes. Every $`\rho_A`$-null set is a $`\mu_A`$-null set. This includes every periodic orbit, every torus of finite dimension, and every set of finite Hausdorff dimension (project it to a space $`ℂ^{ℤ_N}`$ of larger dimension). For $`\mu_A`$ as in (c) even the union of all periodic and quasi-periodic orbits is a null set. The bound on the total variation gives more: $`\mu_A(B)\le\rho_A(B)+A^{10^{-7}}`$ for all $`B`$, so $`\mu_A`$ is not concentrated on any set of small Gaussian measure.

*Fairness.* "A positive answer in the following sense" is justified for (1.1), every finite smoothness, and small data. Apart from finding 1 the text says what is not settled, but it should say so already in Section 0, and Section 5 could mention the question of invariant measures which are not integrals over tori; see finding 4.

### (i) Section 6, the quotations, and earlier results

*Quotations.* I checked these word by word, and they are correct: Bourgain, Publ. Math. IHES S88 (1998), p. 15 (Numdam); Bourgain, PNAS 99 (2002), Section 11, Problem (i) (PMC137704); Kuksin, ICM 1998, Section 2.1, p. 823 (scan of the proceedings at mathunion.org); Sy and Yu, arXiv:2011.13904v2, Remark 1.7, including "very unlikely". Kuksin's next sentence connects the problem with the question whether high Sobolev norms of typical solutions grow without bound; compare [K, (1.7)], by which they stay bounded for most of the data here.

*References.* The arXiv numbers, authors and titles in Section 6 are correct, and the descriptions of the results are fair.

*Earlier results.* I found no earlier invariant measure for (1.1) with $`f`$ not linear which is absolutely continuous with respect to a Gaussian measure on functions smoother than those of the Gibbs measure (about 50 queries to arXiv and web searches, up to 30 December 2026). So the last paragraph of Section 6 can stay. The closest results are:

* *High conserved norm:* finding 5, item 1. These are invariant measures on functions of any finite smoothness, but the equation changes with the smoothness.
* *Random potential:* finding 5, item 2. Full measure of the data, no invariant measure.
* *Tori without parameters or with slower decay:* arXiv:2412.11845v2, 2610.26044v1, 2610.22072v4, and G. Huang, arXiv:2612.03140v2 (generalized Benjamin–Ono equations). They contain tori, in part with their Haar measures, but no absolutely continuous measure.
* *Lattices and particle systems:* L. Corsi, G. Gentile, M. Procesi, arXiv:2404.09025v1, Theorem 2.6, and R. Bottini, L. Corsi, arXiv:2612.20670v1, Theorem 2.21. The frequencies or unperturbed actions of the tori have large, asymptotically full product measure (in the second paper for quadratic unperturbed Hamiltonians). No invariant measure is stated. D. Dolgopyat, B. Fayad, J. Paradela, arXiv:2605.15928v1, and H. Cong, W. Ding, Z. Zhang, J. Zhao, arXiv:2607.10259v1, obtain tori for uncountably many frequency vectors. Both say that they do not claim a set of large product measure.
* Of J. Fröhlich, T. Spencer, C. E. Wayne (J. Stat. Phys. 42 (1986)) and J. Pöschel (Commun. Math. Phys. 127 (1990)) I could open only the abstracts.

## 4. Second reading of Section 3

*Agreement with [K].* Everything in (U1)–(U4) is quoted correctly, and the proofs in [K] give what is used:

* (U1): [K, (13.1)–(13.4), Lemma 13.1].
* (U2): [K, Lemma 2.1, Proposition 3.5, (3.7), Lemma 13.2]. (2.3) is step (1) of the proof of Proposition 3.5 with $`𝔴=1`$. The sets $`𝒮_j`$ of one sweep are disjoint, and there are $`p=4q`$ sweeps. The proof of Lemma 13.2 bounds the whole chain of flows in $`𝔻^{(6)}`$.
* (U3): [K, (6.1), (6.10), Section 6.5, Lemmas 9.1, 9.2, Proposition 9.5]. In Section 9 of [K] $`𝔲_{n,h}`$ means the polar unit $`𝔲^{\rm a}_{n,h}`$, as the text says. $`F_n`$ contains only the angles of the modes in $`\Lambda_n`$.
* (U4): [K, Lemma 10.2, Section 13.3], uniformly in $`s`$ and $`N`$.

I saw no error in these parts of [K].

*(3.2).* Correct. A second derivation: at most $`3Y_n`$ modes have $`\nu(j)=n`$, and each contributes at most $`2^{-0.7m_n}s_j\le2^{-0.7m_n}A^{-\epsilon}Y_n^{0.1}`$. As $`Y_n=2^{3\cdot10^{-8}m_n}`$, the sum is at most $`CA^{-\epsilon}2^{-0.69m_0}\le A^{0.6}`$.

*(3.4).* Correct. With symmetric coefficients the sum over ordered tuples has no multinomial factor, and in one group every tuple is counted at most once. The number of the functions $`F_{(l)}`$ grows with $`N`$ (one for each dyadic block), but it does not enter.

*Case 1.* The exponents are right. Of $`w_1`$: $`M-2(\frac M2-\frac1{20})-\frac12(\frac M2-\frac1{20})=-\frac M4+\frac18`$. Of $`r`$: at most $`M+1`$. Of $`A`$: $`-1+\frac32(1-\epsilon)`$. The letters are counted correctly.

*Case 2, with a second derivation of (3.6).* The text is correct. Here is another way for opposite signs, where $`w_i=|n_i|`$ for $`i=1,2`$. By the mean value theorem for $`s\mapsto s^{M/2}`$ we have $`w_1^M-w_2^M=\eta\,(n_1^2-n_2^2)`$ with $`0\le\eta\le\frac M2w_1^{M-2}`$, and $`\varsigma_1(n_1^2-n_2^2)=D(\lambda)-\sum_{i\ge3}\varsigma_in_i^2`$. Hence

```math
A|\Psi(\lambda)|\le\tfrac M2w_1^{M-2}\bigl(|D(\lambda)|+rw_3^2\bigr)+rw_3^M .
```

With $`|D(\lambda)|\ge|\sigma_3|w_1\ge w_1`$, $`rw_3^2\le\frac1{256}w_1`$ and $`rw_3^M\le w_1^{M/2}`$ this gives (3.6) with about $`\frac M2`$ in place of $`M+1`$. It shows the reason for the cancellation: the weight is a smooth function of $`n^2`$, and the divisor is the difference of the $`n^2`$, both up to low modes. The numerical maximum in Section 6 agrees with this formula.

*Conclusion.* For $`r=4`$ both cases give $`A^{1-2\epsilon}`$, and the series in $`r`$ is geometric for small $`A`$. So (3.3), (3.1) and Proposition 3.1 follow, with constants which depend on $`f`$ and $`M`$ only.

## 5. Second derivations of the passage to the invariant measure

### 5.1 An exactly invariant measure for each Galerkin system (complete proof of (a), (b), (d))

By Section 3(a) above we may assume that $`\|\Phi_t^Nu\|_{H^1}\le2\|u\|_{H^1}`$ for $`\|u\|_{H^1}<r_0`$ and all $`t`$, $`N`$. For $`u\inℂ^{ℤ_N}`$ let

```math
b_N(u)=\inf_{t\inℝ}ℰ(\Phi_t^Nu),\qquad G_N=\Bigl\{u:\ \sup_tℰ(\Phi_t^Nu)-b_N(u)\le2\delta,\ \ \sup_t\|\Phi_t^Nu\|_{H^1}\le\tfrac12r_0\Bigr\}.
```

$`b_N`$ is a Borel function, $`G_N`$ is closed, and both are invariant under the flow. If $`u\in E_N`$ and $`\|u\|_{H^1}\le\frac14r_0`$, then $`u\in G_N`$. So $`\rho_{A,N}(G_N)\ge1-2A^{\epsilon/2}-CA\ge1-3A^{\epsilon/2}`$.

Let $`\nu_N=Z_N^{-1}𝟏_{G_N}e^{-b_N}du`$ with $`Z_N=\prod_{|n|\le N}\pi\bar a_n`$ as in (4.2). The density is constant along the orbits, so *$`\nu_N`$ is invariant under $`\Phi_t^N`$ by Liouville's theorem alone*. With respect to $`\rho_{A,N}`$ it has the density

```math
g_N=𝟏_{G_N}e^{ℰ-b_N},\qquad𝟏_{G_N}\le g_N\le e^{2\delta}\,𝟏_{G_N}.
```

Let $`g_{N_l}(\Pi_{N_l}u)\to g`$ in the weak-$`*`$ topology of $`L^\infty(\rho)`$. Then $`0\le g\le e^{2\delta}`$, $`\int g\,d\rho\ge1-3A^{\epsilon/2}`$, and $`g=0`$ a.e. outside $`\{\|u\|_{H^1}\le\frac12r_0\}\subsetℬ`$, as in Section 4.2. For bounded continuous $`\psi`$ on $`H^1`$ and $`\tau\inℝ`$, by (4.1),

```math
\int\psi(\Phi_\tau u)\,g\,d\rho=\lim_l\int𝟏_{ℬ}\,\psi(\Phi_\tau^{N_l}\Pi_{N_l}u)\,g_{N_l}(\Pi_{N_l}u)\,d\rho=\lim_l\int\psi\circ\Phi_\tau^{N_l}\,d\nu_{N_l}=\lim_l\int\psi\,d\nu_{N_l}=\int\psi\,g\,d\rho .
```

(In the second step $`𝟏_{ℬ}`$ can be dropped, because $`\rho(\|u\|_{H^1}\ge r_0,\ \|\Pi_Nu\|_{H^1}\le\frac12r_0)\to0`$.) So $`\mu=g\rho/\int g\,d\rho`$ is an invariant probability measure with a density $`\le e^{2\delta}/(1-3A^{\epsilon/2})\le1+4A^{\epsilon/2}`$. This is (a) and (b), with the constants of the text.

(d) follows from (a) and (b). With $`\tau_A=4A^{\epsilon/2}`$ we get $`\rho(ℬ\cap\Phi_t^{-1}B)\le\mu(\Phi_t^{-1}B)+\tau_A=\mu(B)+\tau_A\le\rho(B)+2\tau_A`$, and the same for $`B^c`$.

This proof uses neither (4.2)–(4.4) nor Section 4.3. The proof of (c) does not change. The author may prefer this version.

### 5.2 Relative entropy

Let $`p=\rho_{A,N}(E'_N)`$, $`\nu_0=p^{-1}𝟏_{E_N'}\rho_{A,N}`$ and $`H(\nu|\rho)=\int\log\frac{d\nu}{d\rho}\,d\nu`$. By Liouville's theorem

```math
H\bigl((\Phi_t^N)_*\nu_0\,\big|\,\rho_{A,N}\bigr)=\log\frac1p+\int\bigl[ℰ(\Phi_t^Nw)-ℰ(w)\bigr]d\nu_0(w)\le4A^{\epsilon/2}.
```

The relative entropy is lower semicontinuous in both measures for weak convergence. By (4.1) therefore $`H((\Phi_t)_*(\chi\rho/\kappa)\,|\,\rho)\le4A^{\epsilon/2}`$ for all $`t\inℝ`$, and by convexity the same holds for the time means. The set $`\{H(\cdot|\rho)\le4A^{\epsilon/2}\}`$ is compact in the weak topology of $`L^1(\rho)`$. So a subsequence of the time means converges against all bounded Borel functions, the limit is invariant as in Section 4.3, and Pinsker's inequality gives $`\sup_B|\mu(B)-\rho(B)|\le\sqrt2\,A^{\epsilon/4}\le A^{10^{-7}}`$.

This gives (a), the absolute continuity and the total variation in (b), but not the pointwise bound of the density. It shows how little is needed: only the *mean* of $`ℰ(\Phi^N_tw)-ℰ(w)`$ over $`E_N'`$ has to be bounded above, uniformly in $`t`$ and $`N`$.

### 5.3 Haar measures of the tori

Let $`\chi_*=\chi𝟏_{𝒯_*}`$. By unique ergodicity $`\frac1T\int_0^T(\Phi_t)_*(\chi_*\rho)dt\to\mu':=\int m_\varphi\,\chi_*(\varphi)\,d\rho(\varphi)`$ weakly for $`T\to\infty`$, without a subsequence. By (4.4) $`\mu'\le e^\delta\rho`$. So the measure in (c) is, up to normalization, this integral of the Haar measures, and on $`𝒯_*`$ the limit in Section 4.3 does not depend on the sequence $`T_k`$. Without Proposition 3.1 the integral $`\mu'`$ with, for instance, $`\chi=𝟏_{ℬ}`$ is an invariant measure, too, but its absolute continuity is then not known. This agrees with line 11 of the text.

## 6. Numerical tests (evidence only, no proof)

* *Inequalities of Section 3.* I tested 378515 random monomials with $`|n|\lesssim10^{10}`$, $`r\le12`$, $`M\in\{2,3,4,6,10,25,60\}`$ in exact integer arithmetic. No inequality of Case 1 or Case 2 is violated. The largest quotient of the two sides of (3.6) is $`0.333`$ for $`M=2`$ and $`0.492`$ for $`M=60`$, in each case $`\frac M{2(M+1)}`$, as the formula in Section 4 predicts.
* *The part $`r=4`$ of the sum in (3.4)*, with the factors $`\langle n\rangle^{-M/2}`$ for the letters, without the factors in $`A`$, over all modes $`|n|\le N`$. For $`M=4`$ it is $`115.8,\,135.7,\,146.0,\,151.2,\,153.7,\,155.0,\,155.6`$ for $`N=8,16,\dots,512`$, so it converges. If $`A|\Psi|`$ is replaced by the largest weight $`\langle n\rangle^M`$ in the monomial, the sum grows like $`\log N`$ (from $`135`$ to $`296`$). This shows the cancellation.
* *Galerkin systems*, $`f(y)=y+5y^2`$, $`M=4`$, $`A=0.005`$, eight Gaussian samples with the same low modes for all $`N`$, time $`10^4`$. The table gives $`\sup_t|ℰ(\Phi_t^Nu)-ℰ(u)|`$:

| sample | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| $`N=8`$ | 0.168 | 0.109 | 2.009 | 0.149 | 0.053 | 0.880 | 0.771 | 0.337 |
| $`N=16`$ | 0.162 | 0.116 | 2.000 | 0.169 | 0.048 | 0.885 | 0.774 | 0.352 |
| $`N=32`$ | 0.160 | 0.117 | 2.003 | 0.173 | 0.049 | 0.886 | 0.771 | 0.351 |

  From $`N=16`$ to $`N=32`$ the values change by at most 3 per cent, while $`ℰ`$ itself doubles. For $`A=0.00125`$, $`N=8`$ and times up to $`10^6`$ the suprema are between $`0.03`$ and $`0.37`$; in five of the eight samples they grow by at most 10 per cent after the time $`6\cdot10^4`$. The equations with $`f(y)=-y+5y^2`$ and $`f(y)=y-5y^2`$, where $`f`$ changes sign, behave in the same way.
* *The identity behind (4.2)*, $`\int e^{-(ℰ(\Phi^N_tu)-ℰ(u))}d\rho_{A,N}=1`$: the numerical value is $`1.0002\pm0.0005`$ ($`N=6`$, $`M=4`$, $`A=0.01`$, $`t=30`$, 40000 samples).

These tests have $`M\le6`$ for the dynamics and moderate $`A`$. They test the mechanism, not the theorem.

## 7. Limits of this audit

* [K] was not audited as a whole. The theorem is only as reliable as [K], as the text says itself.
* I did not follow explicit constants beyond what is needed to see that $`A_2`$ depends on $`f`$ and $`M`$ only.
* Sources of which I could read only the abstract or an OCR text are named as such above.
