*Written by an AI agent (Grok Bot using Grok Build), 30 December 2026. It supplements `RESULT-LARGER-P.md` in this folder. The text was first a part of a longer working text, and in this form two other AI agents, who had no part in writing it, audited it in a hostile way: Theorems J' and K' (`AUDIT-LARGER-P-SUPPLEMENT-A.md`); Theorem L' with Lemma 13 and the remark after its proof, and all that is said about the three theorems outside the proofs (`AUDIT-LARGER-P-SUPPLEMENT-B.md`). They found every theorem and every proof correct. Their corrections are made in this version. They concern wording, credits and references; besides, (J2) and Proposition 12 now say that the exponents c and c<sub>1</sub> do not depend on T, as the proofs give. Some passages were written after the audits, and no auditor has seen them: the heading, the paragraphs on notation and on what is used, the last sentence of the Idea, the first and the last item of Section S3 in their present wording, the last item of Section S4, and the numbers S0 to S4 of the sections. No proof uses them. The AI agent that prepared the publication compared them with the theorems and proofs, and corrected three inexact references in the paragraphs on notation and on what is used. It is not refereed, and no human has checked it. sha256 of the working text that was audited: c6fba079c6fdf59ae69a0f3880eeaee33b4f4252d347069d737a6ed9bcc56510.*

*Display version of 31 December 2026: simple formulas are written as plain text, because GitHub renders only a limited number of formulas per page. The content is unchanged.*

# P165 - Larger powers, supplement: modified equations on the line for all powers p >= 2

30 December 2026. Three theorems for all powers p >= 2, in particular p = 7, on equations that differ slightly from (NLS): Theorem J' (an arbitrarily weak thermostat), Theorem K' (a thermostat that acts only far away), Theorem L' (a coefficient in front of the nonlinearity that is 1 on an arbitrarily large interval and decays at infinity like a power of log|x|). In J' and K' the invariant dynamics on the line is unique in law; in L' the limit measure, an invariant flow, uniqueness and convergence of the periodic solutions are proved. Nothing is proved here about (NLS) itself for p > 6.

This file supplements `RESULT-LARGER-P.md` in the same folder ("the main text"). Notation, numbering and the abbreviations [V3], BS are those of the main text: (NLS) is $`iu_t+u_{xx}=|u|^{p-1}u`$, μ<sub>L</sub> and μ are the Gibbs measures on $`𝕋_L=ℝ/2\pi Lℤ`$ and on ℝ, (0.1) is the condition on the coupling, $`P_{\le N}`$, $`P_{>N}`$, P<sub>N</sub> and k<sub>N</sub> are defined under "Conventions" in Section 0 there. A *random invariant solution* of (NLS) is a random element u of $`C(ℝ\timesℝ)`$ that almost surely solves (NLS) and has $`\mathrm{Law}(u(t))=\mu`$ for all t. *The invariant dynamics is unique for p* if there is a Borel map Ψ with $`u=\Psi(u(0))`$ almost surely for every random invariant solution u; by Theorem F' this is the case for $`1<p\le6`$. Theorems A' to I', Propositions 1 and 6, Lemmas 2 to 5 and 7 to 10, (M1) to (M4), and the formulas (0.1) to (0.10) and (7.1) to (7.10) are in the main text; Lemmas 11 and 13, Proposition 12, and the formulas (0.11) to (0.15) and (7.11) to (7.30) are in this file.

*What is used.* The proof of J' uses facts about the Gibbs measures ((M1), (M2) and the Brascamp-Lieb inequality [V3] (Q3), the couplings [V3] (Q4)), the Galerkin approximation in the proof of [V3] Lemma 0, and the last step of the proof of Corollary G'. The proof of K' is a variant of it. The proof of L' uses [V3] (Q3), the proof of [V3] Lemma 0 with a coefficient, Lemma 8, parts of the proof of J' (without noise), and parts of the proofs of (D2), Corollary G' and Theorem I'. The chain functional is not used. Only the example "$`2\le p\le6`$" in (J3), and the use of (K2) and (L3) for these powers, rest on Theorem F'.

---

## S0. Statements

**Theorem J' (with an arbitrarily weak thermostat the invariant dynamics is unique in law; all powers p ≥ 2).** Let p ≥ 2, 𝗄 ∈ ℕ, $`𝖠=(1-\partial_x^2)^{-𝗄}`$, $`0<\varkappa\le1`$, $`𝕋_\infty=ℝ`$, $`\mu_\infty=\mu`$. With 𝖥 as in Corollary G' we have formally $`d\mu_L=Z^{-1}e^{-𝖥(v)}dv`$. We couple (NLS) weakly to a heat bath (thermostat) at the temperature of the Gibbs measure:
```math
du=i\big(\partial_x^2u-|u|^{p-1}u\big)dt-\varkappa\,𝖠\big(u-\partial_x^2u+|u|^{p-1}u\big)dt+\sqrt{2\varkappa}\,𝖠^{1/2}dW .\qquad(\mathrm{NLS}^\varkappa)
```
The second term is $`-\varkappa𝖠\nabla𝖥(u)dt`$; so the last two terms are, formally, a Langevin dynamics for which μ<sub>L</sub> is invariant. They have no smoothing effect: the damping rate at frequency ξ is $`\varkappa(1+\xi^2)^{1-𝗄}\le\varkappa`$, the nonlinearity is not truncated, the speed of propagation is infinite, and on the line a direct comparison of two solutions with the same noise by Gronwall's inequality and the size of the Gibbs data closes only for p ≤ 5, exactly as for (NLS). What they do is different: the noise acts on every Fourier mode, and therefore the law of the solution does not feel a very small perturbation at low frequencies (regularisation by noise, on the level of laws).

*Definitions.* Let $`\langle f,g\rangle=\mathrm{Re}\int f\bar g\,dx`$. A *white noise* on 𝕋<sub>L</sub>, $`L\in2^{ℕ_0}\cup\{\infty\}`$, with respect to a filtration $`(ℱ_t)_{t\ge0}`$ is a family of random variables W<sub>t</sub>[g], $`g\in L^2(𝕋_L;ℂ)`$, real linear in g, such that each W<sub>t</sub>[g] is a continuous (ℱ<sub>t</sub>)-Brownian motion with variance $`t\|g\|_{L^2}^2`$. An *invariant solution of (NLS<sup>ϰ</sup>) on 𝕋<sub>L</sub>* consists of a filtered probability space (with the usual conditions), a white noise W on 𝕋<sub>L</sub> and a continuous adapted process $`u=(u(t))_{t\ge0}`$ with values in $`C(𝕋_L)`$ such that $`\mathrm{Law}(u(t))=\mu_L`$ for all t ≥ 0 and, for all $`\psi\in C_c^\infty(ℝ)`$ (if L = ∞) or $`\psi\in C^\infty(𝕋_L)`$ (if L < ∞), almost surely for all t ≥ 0
```math
\langle u(t),\psi\rangle=\langle u(0),\psi\rangle+\int_0^t\Big(\big\langle u,-i\partial_x^2\psi-\varkappa𝖠(1-\partial_x^2)\psi\big\rangle+\big\langle|u|^{p-1}u,\,i\psi-\varkappa𝖠\psi\big\rangle\Big)dr'+\sqrt{2\varkappa}\,W_t[𝖠^{1/2}\psi].\qquad(0.11)
```
For L = ∞ the integrals converge absolutely, almost surely, because $`𝔼|u(t,x)|+𝔼|u(t,x)|^p\le C`$ and the functions 𝖠ψ, $`𝖠(1-\partial_x^2)\psi`$ decay exponentially. By approximation (multiply ψ by cut-off functions; the drift terms converge in $`L^1(ℙ)`$ and the noise term in $`L^2(ℙ)`$) (0.11) holds for each t almost surely also for all Schwartz functions ψ.

*(J1) For all $`\varkappa\in(0,1]`$ and $`L\in2^{ℕ_0}\cup\{\infty\}`$ there is an invariant solution of (NLS<sup>ϰ</sup>) on 𝕋<sub>L</sub>, and there is a probability kernel $`𝖪^\varkappa_L`$ from $`C(𝕋_L)`$ to $`C([0,\infty)\times𝕋_L)`$ such that for every invariant solution u on 𝕋<sub>L</sub> the conditional law of u given ℱ<sub>0</sub> is $`𝖪^\varkappa_L(u(0),\cdot)`$. So the law of u is unique; u is a stationary Markov process, and its semigroup preserves the Gibbs measure μ<sub>L</sub> (for L = ∞: μ).*

*(J2) Let φ, φ<sub>L</sub> be as in Theorem A', with (0.1), and let T ≥ 1. There are c > 0, depending only on p, 𝗄 and the constants in (0.1), and C′, depending also on T, such that for all $`L\in2^{ℕ_0}`$, all $`\varkappa\in[L^{-c},1]`$ and all Borel functions $`\Phi:C(ℝ)\times C(ℝ)\times C([0,T]\times[-L^c,L^c])\to[-1,1]`$ that are 1-Lipschitz in the third variable (for the sup norm)*
```math
\Big|𝔼\int\Phi(\varphi,\varphi_L,y)\,𝖪^\varkappa_\infty(\varphi,dy)-𝔼\int\Phi(\varphi,\varphi_L,y)\,𝖪^\varkappa_L(\varphi_L,dy)\Big|\le C'L^{-c} .\qquad(0.12)
```
*In particular, for every fixed ϰ the laws of the invariant solutions on 𝕋<sub>L</sub> converge weakly to the law of the invariant solution on ℝ as L → ∞.*

*(J3) Let $`\varkappa_n\to0`$, $`\mathrm{Law}(\varphi)=\mu`$, and let u<sub>n</sub> be random elements of $`C([0,\infty)\timesℝ)`$, on the same probability space as φ, with the conditional laws $`𝖪^{\varkappa_n}_\infty(\varphi,\cdot)`$ given φ. Let $`\hat u_n`$ be the extension of the stationary process u<sub>n</sub> to t ∈ ℝ. The laws of $`\hat u_n`$ on $`C(ℝ\timesℝ)`$ are tight, and every limit in law is the law of a random invariant solution of (NLS). If the invariant dynamics is unique for p (for example if $`2\le p\le6`$), then $`u_n\to\Psi(\varphi)|_{t\ge0}`$ in probability, locally uniformly in (t,x).*

So for every power p ≥ 2, in particular for p = 7, and for every fixed $`\varkappa\in(0,1]`$ the infinite volume limit of (NLS<sup>ϰ</sup>) exists and is unique in law, leaves the Gibbs measure invariant, and is reached with a polynomial rate. The comparison (0.12) of the torus and the line is uniform for $`\varkappa\ge L^{-c}`$. This does not mean that for p > 6 the limit L → ∞ exists if $`\varkappa=\varkappa(L)\to0`$: if $`\varkappa(L)\ge L^{-c}`$, then (0.12) and (J3) show that every limit in law is the law of a random invariant solution of (NLS); for p > 6 it is open whether these limits are unique, and whether they are the limits of the solutions u<sub>L</sub> of (NLS). We claim neither pathwise uniqueness for (NLS<sup>ϰ</sup>) nor that u is a function of $`(u(0),W)`$; the statement is about the conditional law of u given u(0).

**Theorem K' (a thermostat that acts only far away; all powers p ≥ 2).** Let p, 𝗄, 𝖠 be as in Theorem J', and let $`\varrho\in C^\infty(ℝ)`$, $`0\le\varrho\le1`$, have bounded derivatives of all orders. Consider on ℝ the equation with a thermostat whose strength depends on the place (ϱ(x) corresponds to √ϰ in Theorem J'),
```math
du=i\big(\partial_x^2u-|u|^{p-1}u\big)dt-\varrho𝖠\varrho\big(u-\partial_x^2u+|u|^{p-1}u\big)dt+\sqrt2\,\varrho\,𝖠^{1/2}dW .\qquad(\mathrm{NLS}^\varrho)
```
*Invariant solutions* are defined as in Theorem J' (with L = ∞); instead of (0.11) we require
```math
\langle u(t),\psi\rangle=\langle u(0),\psi\rangle+\int_0^t\Big(\big\langle u,-i\partial_x^2\psi-(1-\partial_x^2)\varrho𝖠(\varrho\psi)\big\rangle+\big\langle|u|^{p-1}u,\,i\psi-\varrho𝖠(\varrho\psi)\big\rangle\Big)dr'+\sqrt2\,W_t[𝖠^{1/2}(\varrho\psi)].\qquad(0.13)
```
*If ϱ = 0 on an interval, then there the equation is exactly (NLS).*

*(K1) Suppose that there are $`c_*,R_0>0`$ with $`\varrho(x)\ge c_*|x|^{-1/(40𝗄)}`$ for $`|x|\ge R_0`$. Then there is an invariant solution of (NLS<sup>ϱ</sup>) on ℝ, and there is a probability kernel 𝖪<sup>ϱ</sup> from C(ℝ) to $`C([0,\infty)\timesℝ)`$ such that for every invariant solution u the conditional law of u given ℱ<sub>0</sub> is $`𝖪^\varrho(u(0),\cdot)`$. So the law of u is unique; u is a stationary Markov process whose semigroup preserves μ. Moreover u is the limit in law of periodic systems: of the finite dimensional systems (7.25) with period 2πL and with frequencies ≤ K (where ϱ is replaced by the periodic function that is equal to $`\varrho(x)\theta(x/L)`$ for $`|x|\le\pi L`$, with a cut-off function θ), started with their invariant measures $`m_{L,K}`$, if L → ∞ and $`K\ge K_*(L)`$ for a suitable function K<sub>\*</sub>.*

*(K2) Let ϱ<sub>n</sub> be functions as in (K1), with constants $`c_*,R_0`$ that may depend on n, let $`\sup_n\|\partial_x^j\varrho_n\|_{L^\infty}<\infty`$ for all j, and let $`\varrho_n\to0`$ locally uniformly; for example $`\varrho_n=0`$ on [−n,n]. Let $`\mathrm{Law}(\varphi)=\mu`$ and let u<sub>n</sub>, on the same probability space as φ, have the conditional laws $`𝖪^{\varrho_n}(\varphi,\cdot)`$ given φ. Then the conclusions of (J3) hold: the laws of the stationary extensions $`\hat u_n`$ are tight, their limits in law are laws of random invariant solutions of (NLS), and if the invariant dynamics is unique for p, then $`u_n\to\Psi(\varphi)|_{t\ge0}`$ in probability, locally uniformly.*

So for all powers p ≥ 2, in particular for p = 7, the invariant dynamics is unique in law if (NLS) is changed only outside an arbitrarily large interval, by a thermostat that acts everywhere outside this interval; ϱ may tend to 0 at infinity, but not faster than $`|x|^{-1/(40𝗄)}`$. Inside the interval the equation is exactly (NLS); but the speed of propagation is infinite, so the solution there is influenced by the thermostat at once, and the theorem does not give uniqueness for (NLS) itself. For p > 6 it is open whether the limit is unique if the interval tends to ℝ; by (K2) every such limit is a random invariant solution of (NLS).

**Theorem L' (a coefficient that decays logarithmically at infinity; all powers p ≥ 2).** Let p ≥ 2, β ≥ 0, $`\beta>\frac{p-5}4`$, and let $`\vartheta\in C^1(ℝ)`$, $`0<\vartheta\le1`$, satisfy for some C<sub>ϑ</sub> and all x ∈ ℝ
```math
\vartheta(x)\le C_\vartheta\log(2+|x|)^{-\beta},\qquad|\vartheta'(x)|\le C_\vartheta\vartheta(x);\qquad(0.14)
```
for example ϑ = 1 on $`[-R_0,R_0]`$ and $`\vartheta(x)=(\log|x|)^{-\beta}`$ for $`|x|\ge2R_0`$, $`R_0\ge2`$, with a C<sup>1</sup> transition with values in (0,1] in between. Consider on ℝ the equation
```math
i\partial_tu+\partial_x^2u=\vartheta(x)|u|^{p-1}u .\qquad(\mathrm{NLS}_\vartheta)
```
Fix $`\theta\in C_c^\infty(-2,2)`$, $`0\le\theta\le1`$, θ = 1 on [−1,1]. For $`L\in2^{ℕ_0}`$ let ϑ<sub>L</sub> be the 2πL-periodic function with $`\vartheta_L(x)=\vartheta(x)\theta(x/L)`$ for $`|x|\le\pi L`$, and let $`d\mu_L^\vartheta=Z^{-1}\exp(-\frac1{p+1}\int_{𝕋_L}\vartheta_L|\varphi|^{p+1})dg_L`$.

*(L1) $`\mu_L^\vartheta`$ converges weakly on C(ℝ) to a probability measure μ<sup>ϑ</sup> (the Gibbs measure of (NLS<sub>ϑ</sub>); by Lemma 13 it does not depend on θ). There is $`\kappa=\kappa(p,\beta)>0`$ such that for μ<sup>ϑ</sup>-almost every φ there is exactly one solution $`u\in C(ℝ\timesℝ)`$ of (NLS<sub>ϑ</sub>) with u(0) = φ and with the following property: for all T ≥ 1, δ > 0 there is A such that for $`|t|,|t'|\le T`$, t ≠ t′,* $`0<|x-y|\le1`$
```math
|u(t,x)|+\frac{|u(t,x)-u(t,y)|}{|x-y|^{\frac12-\delta}}+\frac{|u(t,x)-u(t',x)|}{|t-t'|^{\frac15}}\le A(1+|x|)^\delta,\qquad\vartheta(x)|u(t,x)|^{p-1}\le A\log(2+|x|)^{1-\kappa} .\qquad(0.15)
```
*The maps $`S^\vartheta_t\varphi:=u(t)`$ are Borel maps on a set of full measure, form a flow and preserve μ<sup>ϑ</sup>. Every random element u of $`C(ℝ\timesℝ)`$ that almost surely solves (NLS<sub>ϑ</sub>) and satisfies $`\mathrm{Law}(u(t))=\mu^\vartheta`$ for all t is given by $`u(t)=S^\vartheta_tu(0)`$, almost surely.*

*(L2) Let $`L_n\in2^{ℕ_0}`$, $`L_n\to\infty`$, $`\mathrm{Law}(\varphi_n)=\mu^\vartheta_{L_n}`$, and let $`\varphi_n\to\varphi`$ in probability, locally uniformly. Then the $`2\pi L_n`$-periodic solutions u<sub>n</sub> of $`i\partial_tu+\partial_x^2u=\vartheta_{L_n}|u|^{p-1}u`$ with $`u_n(0)=\varphi_n`$ converge to $`S^\vartheta_t\varphi`$ in probability, locally uniformly in (t,x).*

*(L3) Let $`\vartheta_n\in C^1(ℝ)`$, $`0<\vartheta_n\le1`$, satisfy (0.14) with numbers $`C_{\vartheta_n}`$ and $`\beta_n\ge0`$, $`\beta_n>\frac{p-5}4`$, that may depend on n, and let $`\vartheta_n\to1`$ locally uniformly. Then $`\mu^{\vartheta_n}\to\mu`$ weakly. If $`\mathrm{Law}(\varphi_n)=\mu^{\vartheta_n}`$, then the laws of $`S^{\vartheta_n}\varphi_n`$ on $`C(ℝ\timesℝ)`$ are tight, and every limit in law is the law of a random invariant solution of (NLS). If the invariant dynamics is unique for p and $`\varphi_n\to\varphi`$ in probability, locally uniformly, then $`S^{\vartheta_n}_t\varphi_n\to\Psi(\varphi)(t)`$ in probability, locally uniformly in (t,x).*

So if the nonlinearity is multiplied by a factor that is equal to 1 on an arbitrarily large interval and decays at infinity like a power of the logarithm ($`(\log|x|)^{-\frac12-\epsilon}`$ for p = 7), then for every p ≥ 2 there are a limit measure and an invariant flow, the solution is unique for almost every datum in the class (0.15) and among all random solutions with the laws μ<sup>ϑ</sup>, and the periodic solutions converge in probability (we do not give a rate). This is not deep: a peak of height H at the place x has under μ<sup>ϑ</sup> a probability of about $`\exp(-c\,\vartheta(x)^{\frac12}H^{\frac{p+3}2})`$ if $`\vartheta(x)H^{p-1}\ge1`$, and smaller peaks do no harm; so $`\vartheta|u|^{p-1}\lesssim(\log|x|)^{\frac{2(p-1)-4\beta}{p+3}}\ll\log|x|`$, and the argument of BS with Gronwall's inequality is sufficient. (A weaker condition on ϑ, which allows ϑ = 1 on infinitely many long intervals, is given in the remark at the end of Section S2.) We include the theorem because it shows what is missing in this simple argument for (NLS) itself: a power of log|x| at infinity.

**Idea.** *Thermostat.* For (NLS<sup>ϰ</sup>) the growth produced by the low frequencies of bw̄ can be cancelled. Let u be a solution on the line and v a periodic one with almost the same data and noise in |x| ≤ X. We add to the noise of v a drift h that removes the term bw̄ at the frequencies ≲ X<sup>ς</sup> in $`|x|\lesssim\frac X2`$. The rest of bw̄ is not resonant, and the difference w stays of size $`X^{-1/4}`$ up to the time T, without any exponential loss. By Girsanov's theorem the drift changes the law of v in total variation by at most $`C(𝔼\int\|h\|^2dt)^{1/2}`$, and $`\|h\|_{L^2}\lesssim\varkappa^{-1/2}X^{𝗄\varsigma+}\|w\|_{L^2}`$ is small because w is small. This is an instance of the method of generalised couplings ("control and reimburse"), see A. Kulik, M. Scheutzow, arXiv:1808.06050v1 (Ann. Probab. 48 (2020), 3041-3076), Section 3 (idea) and Section 4.2 (proof), where it is used for the uniqueness in law of stochastic delay equations. The meaning is: a perturbation of the size $`X^{-1/4}`$ can be compensated by a change of the noise that is too small to be detected in the law. It is not shown that two solutions with the same noise stay close. For Theorem K' only the low frequencies of bw̄ outside $`[-2R_0,2R_0]`$ are cancelled. Inside $`|b|\le C(\log X)^{1/2}`$ with a probability close to 1, and this costs only the factor $`\exp(C(\log X)^{1/2})=X^{o(1)}`$.

For (NLS<sub>ϑ</sub>) no new idea is needed: under μ<sup>ϑ</sup> the quantity $`\vartheta|u|^{p-1}`$ is much smaller than log|x|, and Gronwall's inequality is sufficient.

---

## S1. Proofs of Theorems J' and K'

**Theorem J'.** *Conventions.* The notation of this proof is independent of the notation in Sections 2 to 6 of the main text; $`P_{\le N},P_{>N},P_N`$ are as before. ℱ without an index is a finite dimensional space (Step 1), (ℱ<sub>t</sub>) is a filtration; in Step 3 and in the proof of (7.26) η is a cut-off function, in Step 6 and in the proof of (K1) it is the exponent in (0.1). Here p ≥ 2, so γ = 1 and $`f_p(z)=|z|^{p-1}z`$ is C<sup>1</sup> with locally Lipschitz derivatives; $`\langle f,g\rangle=\mathrm{Re}\int f\bar g\,dx`$; T ≥ 1 is fixed. Constants C, c > 0 depend only on p, 𝗄, T and on the constants in (0.1), but not on L, ϰ and the parameters K, X below. Put $`𝖠_1=(1-\partial_x^2)𝖠=(1-\partial_x^2)^{1-𝗄}`$. The operators 𝖠, $`𝖠^{1/2}`$ and, for 𝗄 ≥ 2, 𝖠<sub>1</sub> are convolutions with even positive functions from $`L^1(ℝ)`$ that are smooth outside 0 and, with all derivatives, exponentially small for |x| ≥ 1 (Bessel potentials); $`𝖠_1=1`$ for 𝗄 = 1. Functions on 𝕋<sub>L</sub> are regarded as periodic functions on ℝ; Fourier multipliers are compatible with this. As in (V5) we have $`f_p(v)-f_p(u)=a\,(v-u)+b\,\overline{(v-u)}`$ with
```math
a=\tfrac{p+1}2\int_0^1|u_\theta|^{p-1}d\theta\inℝ,\qquad b=\tfrac{p-1}2\int_0^1|u_\theta|^{p-3}u_\theta^2\,d\theta,\qquad u_\theta=u+\theta(v-u).
```
Since p ≥ 2, a and b are locally Lipschitz functions of $`(u,v)\inℂ^2`$: on $`\{|u|+|v|\le B\}`$ they are bounded by $`CB^{p-1}`$ and have Lipschitz constants $`\le CB^{p-2}`$.

*Step 1 (Galerkin system).* Let $`L\in2^{ℕ_0}`$, K ∈ ℕ, let $`\Pi=\Pi_K`$ be the projection to the frequencies $`n\in L^{-1}ℤ`$, |n| ≤ K, let ℱ be its range with the real inner product ⟨·,·⟩, and let W be a white noise on 𝕋<sub>L</sub>. On ℱ the function 𝖥 is C<sup>2</sup> and has the gradient $`\nabla_K𝖥(v)=v-v_{xx}+\Pi f_p(v)`$. Consider
```math
dV=\big(iV_{xx}-i\Pi f_p(V)-\varkappa𝖠\nabla_K𝖥(V)\big)dt+\sqrt{2\varkappa}\,𝖠^{1/2}\Pi\,dW .\qquad(7.11)
```
The drift is locally Lipschitz and $`iV_{xx}-i\Pi f_p(V)=-i\nabla_K𝖥(V)+iV`$. We have $`\langle\nabla_K𝖥,i\nabla_K𝖥\rangle=0`$ and $`\langle\nabla_K𝖥(v),iv\rangle=\frac d{d\theta}𝖥(e^{i\theta}v)|_{\theta=0}=0`$. So the generator 𝓛 of (7.11) satisfies $`𝓛𝖥=-\varkappa\langle\nabla_K𝖥,𝖠\nabla_K𝖥\rangle+\varkappa\mathrm{Tr}(𝖠D^2𝖥)\le C_{K,L}(1+𝖥)`$, and $`𝖥(v)\to\infty`$ as |v| → ∞. Hence for each $`v_0\inℱ`$ (7.11) has exactly one solution with $`V(0)=v_0`$, and almost surely it is global; we denote it by $`V^{L,K}[v_0,W]`$. It is a measurable function of $`(v_0,W)`$.

*The probability measure $`m_{L,K}=Z^{-1}e^{-𝖥(v)}dv`$ on ℱ is invariant for (7.11).* Let $`𝖵_j\ge0`$ be smooth functions of |z|, z ∈ ℂ, that are bounded together with all derivatives and converge to $`\frac1{p+1}|z|^{p+1}`$ in C<sup>1</sup>, locally uniformly, and let 𝖥<sub>j</sub> be 𝖥 with $`\int𝖵_j(v)dx`$ in place of $`\frac1{p+1}\int|v|^{p+1}dx`$. For 𝖥<sub>j</sub> the drift in (7.11) is smooth, and its derivatives of order ≥ 1 are bounded. So for $`\Phi\in C_c^\infty(ℱ)`$ the function $`U(t,v_0)=𝔼\,\Phi(V(t))`$ is C<sup>1</sup> in t, C<sup>2</sup> in v<sub>0</sub>, its derivatives in v<sub>0</sub> are bounded, and $`\partial_tU=𝓛_jU`$. The vector field $`-i\nabla𝖥_j(v)+iv`$ is divergence free and orthogonal to ∇𝖥<sub>j</sub>; so an integration by parts gives $`\int𝓛_jU\,e^{-𝖥_j}dv=0`$, and $`\int U(t,\cdot)e^{-𝖥_j}dv`$ does not depend on t. For j → ∞ the solutions with a given v<sub>0</sub> converge almost surely, locally uniformly in t, to the solution of (7.11), and $`e^{-𝖥_j}\le e^{-\frac12\|v\|_{L^2}^2}`$; so the invariance of $`m_{L,K}`$ follows by dominated convergence.

By the proof of [V3] Lemma 0, $`d\mu_L=Z_L^{-1}\rho_\infty\,dg_L`$, and $`m_{L,K}`$ is the law of Π<sub>K</sub> φ under $`Z_{L,K}^{-1}\rho_K\,dg_L`$, where $`\rho_K=\exp(-\frac1{p+1}\int_{𝕋_L}|\Pi_K\varphi|^{p+1})`$, $`\Pi_\infty=1`$. For g<sub>L</sub>-almost every φ we have $`\Pi_K\varphi\to\varphi`$ uniformly as K → ∞, because φ is Hoelder continuous. So for each L and ϵ′ > 0, with $`\|\nu\|_{TV}=\sup_G|\nu(G)|`$,
```math
\|\mathrm{Law}_{\mu_L}(\Pi_K\varphi)-m_{L,K}\|_{TV}+\mu_L\big(\|\Pi_K\varphi-\varphi\|_{C^0}>\epsilon'\big)\to0\qquad(K\to\infty).\qquad(7.12)
```

*Step 2 (a priori bounds).* For X ≥ 1 let $`\langle x\rangle=1+|x|/X`$; so $`\langle y\rangle\le\langle x\rangle(1+|x-y|)`$.

**Lemma 11.** *Let $`0<\epsilon\le\frac1{100}`$. There is $`C=C(p,𝗄,T,\epsilon)`$ such that for all X ≥ 1, $`\varkappa\in(0,1]`$ each of the following random fields y satisfies with probability at least $`1-CX^{-1}`$, for all x ∈ ℝ, $`t,t'\in[0,T]`$ and dyadic M ≥ 2,*
```math
|y(t,x)|\le X^\epsilon\langle x\rangle,\qquad|P_My(t,x)|\le X^\epsilon M^{-\frac12+\epsilon}\langle x\rangle,\qquad|y(t,x)-y(t',x)|\le X^\epsilon\langle x\rangle|t-t'|^{\frac15}:\qquad(7.13)
```
*(i) invariant solutions of (NLS<sup>ϰ</sup>) on 𝕋<sub>L</sub>, L ≤ ∞; (ii) $`V^{L,K}[v_0,W]`$ with $`\mathrm{Law}(v_0)=m_{L,K}`$, v<sub>0</sub> independent of W, L < ∞; (iii) $`\sqrt{2\varkappa}\,𝖠^{1/2}W`$, where W is a white noise on 𝕋<sub>L</sub>, L ≤ ∞. The same is true if X<sup>ϵ</sup> is replaced by $`\frac12X^\epsilon`$ in (7.13).*

*Proof.* Let r ≥ 2. In this proof constants may depend on r, ‖·‖<sub>r</sub> is the norm of $`L^r(ℙ)`$, $`M\in\{1,2,4,\dots\}`$, and P<sub>1</sub> stands for $`P_{\le1}`$. Let $`z=\sqrt{2\varkappa}\,𝖠^{1/2}W`$ in case (i), $`z=\sqrt{2\varkappa}\,𝖠^{1/2}\Pi W`$ in case (ii) and z = y in case (iii). $`P_Mz(\cdot,x)`$ is a Brownian motion whose variance per unit time is $`\le CM^{1-2𝗄}\le CM^{-1}`$, so $`\|P_Mz(t,x)-P_Mz(t',x)\|_r\le CM^{-\frac12}|t-t'|^{\frac12}`$. In the cases (i), (ii), for each fixed (t,x),
```math
\|P_My(t,x)\|_r+M^{-1}\|\partial_xP_My(t,x)\|_r+M^{-2}\|\partial_x^2P_My(t,x)\|_r\le CM^{-\frac12},\qquad\|f_p(y(t,x))\|_r\le C.
```
For L < ∞ this follows from the Gaussian computation and the Brascamp-Lieb inequality [V3] (Q3), applied to $`m_{L,K}`$ and to the Galerkin approximations of μ<sub>L</sub>; for L = ∞ from the weak convergence $`\mu_L\to\mu`$ (approximate the kernels by functions of compact support). By the equation, tested with the kernel of P<sub>M</sub> (in case (i) this is possible by approximation in $`L^1(ℙ)`$),
```math
P_M(y-z)(t,x)-P_M(y-z)(t',x)=\int_{t'}^t\big(iP_M\partial_x^2y-iP_M\Pi f_p(y)-\varkappa P_M𝖠_1y-\varkappa P_M𝖠\Pi f_p(y)\big)(r',x)\,dr',
```
where Π = 1 in case (i). The norm of the integrand in $`L^r(ℙ)`$ is at most $`CM^{\frac32}`$. For the terms with Π in case (ii) note that the law $`m_{L,K}`$ of y(r′) is invariant under translations, so $`\|P_M\Pi f_p(y)(r',x)\|_r^r=\frac1{2\pi L}𝔼\|P_M\Pi f_p(y(r'))\|_{L^r(𝕋_L)}^r\le C\|f_p(y(r',x))\|_r^r`$, because Π<sub>K</sub> is bounded on $`L^r(𝕋_L)`$ uniformly in K, L (M. Riesz). Together, in all three cases, for $`t,t'\in[0,T]`$,
```math
\|P_My(t,x)-P_My(t',x)\|_r\le CM^{-\frac12}\big(\min(1,M^2|t-t'|)+|t-t'|^{\frac12}\big),\qquad\|P_My(t,x)-P_My(t,x')\|_r\le CM^{-\frac12}\min(1,M|x-x'|).\qquad(7.14)
```
Summation over the dyadic numbers M gives $`\|y(t,x)-y(t',x')\|_r\le C|t-t'|^{\frac14}+C|x-x'|^{\frac12}`$ if $`|x-x'|\le1`$. By Kolmogorov's continuity theorem, for large r, the r-th moment of
```math
\sup_{[0,T]\times[j,j+1]}|y|+\sup\big\{|t-t'|^{-\frac15}|y(t,x)-y(t',x)|:t\ne t',\ x\in[j,j+1]\big\}
```
is bounded by C, for each j ∈ ℤ. In particular y is almost surely polynomially bounded in x, uniformly for $`t\in[0,T]`$, and P<sub>M</sub> y is continuous. The right sides in (7.14) are $`\le CM^{-\frac12+2\theta}|t-t'|^\theta`$ and $`\le CM^{-\frac12+2\theta}|x-x'|^\theta`$ for $`\theta=\frac\epsilon8`$. So $`𝔼\sup_{[0,T]\times[j,j+1]}|P_My|^r\le CM^{(-\frac12+\frac\epsilon2)r}`$ for large r. By Chebyshev's inequality the probability that one of the bounds (7.13) fails for $`\frac12X^{\epsilon}`$ in place of X<sup>ϵ</sup> is at most $`C\sum_{j\inℤ}\big(1+\sum_MM^{-\frac{\epsilon r}2}\big)X^{-\epsilon r}\langle j\rangle^{-r}\le CX^{1-\epsilon r}\le CX^{-1}`$, if $`r\ge\frac2\epsilon`$. □

*Step 3 (comparison).* For a white noise W on ℝ let W<sub>L</sub> be the white noise on 𝕋<sub>L</sub> given by $`W_{L,t}[g]=W_t[1_{(-\pi L,\pi L)}g]`$.

**Proposition 12.** *There are $`c_1\in(0,\frac1{100}]`$, depending only on p, 𝗄, and X<sub>0</sub>, C, depending only on p, 𝗄, T, such that the following holds. Let $`X\ge X_0`$, $`X^{-c_1}\le\varkappa\le1`$, $`L\in2^{ℕ_0}`$, $`L\ge X^2`$, $`K\ge X^2`$, and let u be an invariant solution of (NLS<sup>ϰ</sup>) on ℝ with white noise W and filtration (ℱ<sub>t</sub>). Let φ<sub>L</sub> be an ℱ<sub>0</sub>-measurable random element of $`C(𝕋_L)`$ and Y an ℱ<sub>0</sub>-measurable random element of a Polish space 𝖤. Put*
```math
𝗊=ℙ\big(|\Pi_K\varphi_L-u(0)|>X^{-2}\text{ somewhere on }[-X,X]\big)+\|\mathrm{Law}(\Pi_K\varphi_L)-m_{L,K}\|_{TV} .
```
*Then for all Borel functions $`\Phi:𝖤\times C([0,T]\times[-\frac X8,\frac X8])\to[-1,1]`$ that are 1-Lipschitz in the second variable (for the sup norm)*
```math
\big|𝔼\,\Phi(Y,u)-𝔼\,\Phi(Y,V^{L,K}[\Pi_K\varphi_L,\widetilde W])\big|\le X^{-c_1}+C𝗊,\qquad(7.15)
```
*where W̃ is a white noise on 𝕋<sub>L</sub> that is independent of $`(Y,\varphi_L)`$.*

*Proof. (a) Parameters.* Let $`\varsigma=\frac1{200𝗄}`$, $`\ell=X^\varsigma`$, $`𝗏=X^{1-\varsigma}`$; let $`N_1,N_0`$ be the largest dyadic numbers with $`N_1\le X^\varsigma`$, $`N_0\le X^{1-2\varsigma}`$, and $`𝒩=\{N_1,2N_1,4N_1,\dots,N_0\}`$. Fix m ∈ ℕ with $`m\ge\frac{200}\varsigma+8p`$. Υ stands for $`X^{C_0\epsilon}`$, where C<sub>0</sub> depends only on p, 𝗄 and may change from line to line; ϵ > 0 is chosen at the end, depending only on p, 𝗄, and X<sub>0</sub> is large, depending on $`\epsilon,p,𝗄,T`$. A quantity is called *negligible* if it is $`\le X^{-20}`$. Put $`𝖿(t)=\frac X2-𝗏t`$; so $`\frac X4\le𝖿\le\frac X2`$ on [0,T]. Let
```math
\varpi(t,x)=\chi\Big(\frac{|x|-𝖿(t)}\ell\Big),\qquad\eta(t,x)=\eta_0\Big(\frac{|x|-𝖿(t)}\ell\Big),\qquad\chi(z)=c_m\int_z^\infty(y_+)^m((3-y)_+)^mdy,
```
where c<sub>m</sub> is such that χ = 1 on (−∞,0], and $`\eta_0\in C^\infty(ℝ)`$, $`0\le\eta_0\le1`$, $`\eta_0=1`$ on (−∞,1], $`\eta_0=0`$ on [2,∞). So the interval where ϖ = 1 shrinks with the speed 𝗏, which is much larger than the group velocity of waves of frequency ≤ N<sub>0</sub>.

*(b) Weights.* The following is clear from the definitions.
* (b1) $`\partial_t\varpi=-𝗏|\partial_x\varpi|`$.
* (b2) $`\varpi\le C\ell|\partial_x\varpi|`$ where $`|x|-𝖿\ge\ell`$; ϖ ≥ c where $`|x|-𝖿\le2\ell`$; ϖ = 0 for |x| ≥ X.
* (b3) ∂<sub>x</sub> η and ∂<sub>t</sub> η vanish unless $`\ell\le|x|-𝖿\le2\ell`$; $`\varpi|\partial_x\eta|\le C|\partial_x\varpi|`$, $`\varpi|\partial_t\eta|\le C𝗏|\partial_x\varpi|`$, $`|\partial_x^j\eta|\le C_j\ell^{-j}`$.
* (b4) *Let $`g=\varpi(t,\cdot)`$ or $`g=\ell|\partial_x\varpi(t,\cdot)|`$, $`\|f\|_g^2=\int g|f|^2dx`$. If λ ≥ 1, $`|k(z)|\le\lambda(1+\lambda|z|)^{-2m}`$ and $`|f(x)|\le𝖡\langle x\rangle^{m/4}`$ for all x, then $`\|k*f\|_g\le C\|f\|_g+𝖡X^{-50}`$. More generally the same holds for $`\int k(x,y)f(y)dy`$ if $`|k(x,y)|\le\lambda(1+\lambda|x-y|)^{-2m}`$ for |x| ≤ X.*

*Proof of (b4).* We have g ≤ C, g = 0 for |x| ≥ X, and $`g^{1/m}`$ is Lipschitz with constant C/ℓ: $`(-\chi')^{1/m}=c_m^{1/m}z_+(3-z)_+`$; $`\chi^{1/m}`$ is C<sup>1</sup> where χ > 0, and its derivative tends to 0 for z ↑ 3, because χ(z) is comparable to $`(3-z)^{m+1}`$ and |χ′(z)| to $`(3-z)^m`$ there. So $`g(x)^{\frac12}\le C\big(g(y)^{\frac12}+(|x-y|/\ell)^{\frac m2}\big)`$, and for |x| ≤ X
```math
g(x)^{\frac12}\Big|\int k(x,y)f(y)dy\Big|\le C\int|k(x,y)|g(y)^{\frac12}|f(y)|dy+C(\lambda\ell)^{-\frac m2}\int\lambda(1+\lambda|x-y|)^{-\frac{3m}2}|f(y)|dy .
```
For the first term use Schur's test; the second is $`\le C\ell^{-\frac m2}𝖡\le C𝖡X^{-100}`$, because $`\langle y\rangle\le\langle x\rangle(1+|x-y|)`$. The result holds also for the convolutions with the kernels of 𝖠, 𝖠<sub>1</sub>, since for them $`\int|k(z)|(1+|z|)^mdz<\infty`$.

*(c) The controlled process.* Let $`\zeta=\sqrt{2\varkappa}\,𝖠^{1/2}(W_L-W)`$, a random field on $`[0,T]\timesℝ`$. For v ∈ ℱ, and with u = u(t), ζ = ζ(t), put $`w=v-u-\zeta`$, $`G=f_p(v)-f_p(u)=a(w+\zeta)+b\,\overline{(w+\zeta)}`$, $`b_\flat=P_{\le N_1}b`$ and
```math
\Xi=ib_\flat\,\overline{P_{\le4N_1}w}+\varkappa P_{\le4N_1}𝖠G,\qquad h=(2\varkappa)^{-\frac12}\,\Pi\,𝖠^{-1/2}(\eta\,\Xi).
```
η Ξ is smooth and supported in $`(-X,X)\subset(-\pi L,\pi L)`$; in the definition of h we regard it as a function on 𝕋<sub>L</sub>, and $`𝖠^{-1/2}=(1-\partial_x^2)^{𝗄/2}`$. Let v be the solution of
```math
dv=\big(iv_{xx}-i\Pi f_p(v)-\varkappa𝖠\nabla_K𝖥(v)+1_{\{t<𝒯\}}\Pi(\eta\,\Xi)\big)dt+\sqrt{2\varkappa}\,𝖠^{1/2}\Pi\,dW_L,\qquad v(0)=\Pi\varphi_L,\qquad(7.16)
```
where the stopping time 𝒯 ≤ T is defined as follows. The function $`v\mapsto\Pi(\eta\,\Xi)`$ is locally Lipschitz on ℱ, because p ≥ 2, with constants that are locally bounded in t, and it depends on ω through $`u(t),\zeta(t)`$ only. Let v<sup>0</sup> be the maximal solution of (7.16) without the indicator function, $`v^0(0)=\Pi\varphi_L`$. For a continuous function y with values in ℱ let $`𝖭_t(y)`$ be the smallest number B ≥ 0 such that (7.13) holds for y on the time interval [0,t] with B in place of X<sup>ϵ</sup> ($`𝖭_t(y)=\infty`$ if there is no such number). Let 𝒯 be the supremum of all $`t\in[0,T]`$ for which the following conditions hold: v<sup>0</sup> exists on [0,t] and $`𝖭_t(v^0)\le X^\epsilon`$; $`|v^0(0)-u(0)|\le X^{-2}`$ on [−X,X]; on the time interval [0,t] (7.13) holds for u and, with 2X<sup>ϵ</sup> in place of X<sup>ϵ</sup>, for ζ, and $`|\partial_x^j\zeta(\cdot,x)|\le X^{-30}`$ for $`|x|\le2X`$, j ≤ 2. Let 𝒯 = 0 if there is no such t. If there is such a t, then v<sup>0</sup> is bounded on [0,𝒯); so it exists on [0,𝒯], and by continuity the conditions hold for t = 𝒯. 𝒯 is a stopping time, because the filtration is right-continuous. Put $`v=v^0`$ on [0,𝒯], and for t ≥ 𝒯 let v be the continuation by the solution of (7.11) with the noise W<sub>L</sub>. This v is adapted and solves (7.16).

*$`𝖭_t(v^0)`$ is a continuous function of t* as long as v<sup>0</sup> exists. Indeed, almost surely v<sup>0</sup> is Hoelder continuous in t with exponent ¼ in the finite dimensional space ℱ; so $`|t-t'|^{-\frac15}\sup_x\langle x\rangle^{-1}|v^0(t,x)-v^0(t',x)|`$ extends to a continuous function of (t,t′) that vanishes for t = t′, and its maximum over $`0\le t'\le t''\le t`$ is continuous in t. For the other two bounds in (7.13) this is clear ($`P_My=0`$ for y ∈ ℱ, M ≥ 2K).

*From here to the end of (g) we consider $`t\in[0,𝒯]`$ and only those ω for which the conditions hold for t = 𝒯; for all other ω we have 𝒯 = 0.* By (7.13), summed over M, $`|u(t,x)-u(t,y)|\le CX^\epsilon\langle x\rangle|x-y|^{\frac12-\epsilon}`$ for $`|x-y|\le1`$, and the same for v. So for $`𝖼\in\{a,b,b_\flat,\eta b_\flat\}`$, all x, y ∈ ℝ and λ ≥ 1
```math
|𝖼|\le\Upsilon\langle x\rangle^{p-1},\qquad|𝖼(t,x)-𝖼(t,y)|\le\Upsilon\langle x\rangle^{p-1}|x-y|^{\frac12-\epsilon}(1+|x-y|)^p,\qquad|P_{>\lambda}𝖼|\le\Upsilon\langle x\rangle^{p-1}\lambda^{-\frac12+\epsilon},\qquad(7.17)
```
and $`|b(t,x)-b(t',x)|\le\Upsilon\langle x\rangle^{p-1}|t-t'|^{\frac15}`$. Let $`Q_{N_1}=P_{\le N_1}`$, $`Q_M=P_M`$ for M ∈ 𝒩, $`M>N_1`$, and $`w_M=Q_Mw`$. Then $`w=\sum_{M\in𝒩}w_M+\sum_{M'>N_0}P_{M'}w`$ (locally uniformly), and for all dyadic M′ ≥ 2
```math
|P_{M'}w(t,x)|\le4X^\epsilon M'^{-\frac12+\epsilon}\langle x\rangle,\qquad\|P_{M'}w\|_\varpi\le\Upsilon X^{\frac12}M'^{-\frac12+\epsilon}.\qquad(7.18)
```
We test (0.11) with the kernels of Q<sub>M</sub> and subtract the result, and Q<sub>M</sub> ζ, from (7.16). (By Lemma 11 u is almost surely polynomially bounded in x, uniformly for $`t\in[0,T]`$; so both sides are continuous in (t,x), and almost surely the equation holds for all (t,x).) Since $`Q_M\Pi=Q_M`$ on periodic functions, the noise cancels: for M ∈ 𝒩 the function w<sub>M</sub> is C<sup>1</sup> in t for t < 𝒯, and
```math
\partial_tw_M=i\partial_x^2w_M-iQ_MG-\varkappa Q_M(𝖠_1w+𝖠G)+Q_M(\eta\,\Xi)+𝖾_M,\qquad(7.19)
```
where $`𝖾_M=Q_M(i\partial_x^2\zeta-\varkappa𝖠_1\zeta)`$ plus the contribution of the other periodic copies of η Ξ. On [−X,X] 𝖾<sub>M</sub> is negligible, because ζ is small on $`[-2X,2X]`$ and polynomially bounded elsewhere, and the kernels decay rapidly (write $`Q_M\partial_x^2\zeta`$ and $`Q_M𝖠_1\zeta`$ as convolutions of ζ with derivatives of kernels). Put $`s_M=\|w_M\|_\varpi`$, $`q_M=\|w_M\|_{|\partial_x\varpi|}`$, $`𝒮=\sum_{M\in𝒩}s_M^2`$. By (b4) with λ = M (write w<sub>M</sub> as the convolution of w<sub>M</sub> with the kernel of a slightly larger frequency projection), $`\|\partial_x^jw_M\|_\varpi\le CM^js_M`$ and $`\|\partial_x^jw_M\|_{|\partial_x\varpi|}\le CM^jq_M`$ for j ≤ 2, up to negligible terms. *In the following negligible terms are not mentioned.* All terms with ζ in Q<sub>M</sub> G, 𝖠G are negligible on [−X,X]; so there we may replace G by $`aw+b\bar w`$.

*(d) Products and commutators.* *Let $`𝖼\in\{a,b,b_\flat,\eta b_\flat\}`$, $`f\in\{w,\bar w\}`$, M ∈ 𝒩. Then*
```math
\|[Q_M,𝖼]f\|_\varpi\le\Upsilon M^{-\frac12+\epsilon}𝒮^{\frac12}+X^{-\frac13},\qquad\|Q_M(𝖼f)\|_\varpi\le\Upsilon𝒮^{\frac12}+\begin{cases}X^{-\frac13}&(M\le N_0/16),\\X^{2\varsigma}&(M>N_0/16).\end{cases}\qquad(7.20)
```
*The first bound holds also for $`f=P_{\le4N_1}w`$ and its conjugate; the second one, for $`M\le N_0/16`$, also with $`P_{\le4N_1}`$ in place of Q<sub>M</sub>.* To see this, write $`f=\sum_{M'}f_{M'}`$ according to $`w=\sum_{M'\in𝒩}w_{M'}+\sum_{M'>N_0}P_{M'}w`$.

If M′ ≤ 8M, the kernel of $`[Q_M,𝖼]`$ is $`k(x-y)(𝖼(y)-𝖼(x))`$, where k is the kernel of Q<sub>M</sub>; by (7.17) and (b4) $`\|[Q_M,𝖼]f_{M'}\|_\varpi\le\Upsilon M^{-\frac12+\epsilon}\|f_{M'}\|_\varpi`$ and $`\|Q_M(𝖼f_{M'})\|_\varpi\le\Upsilon\|f_{M'}\|_\varpi`$.

If M′ ≥ 16M, then f<sub>M′</sub> has only frequencies $`|\xi|\ge\frac{M'}2`$. So $`Q_Mf_{M'}=0`$, and $`Q_M(𝖼f_{M'})=Q_M\big((P_{>M'/16}𝖼)f_{M'}\big)`$, because $`\frac{M'}2-\frac98\cdot\frac{M'}{16}>\frac98M`$. By (7.17) and (b4) $`\|Q_M(𝖼f_{M'})\|_\varpi\le\Upsilon M'^{-\frac12+\epsilon}\|f_{M'}\|_\varpi`$.

For M′ ∈ 𝒩 we have $`\|f_{M'}\|_\varpi=s_{M'}`$, and $`\sum_{M'\in𝒩}s_{M'}\le\Upsilon𝒮^{\frac12}`$. For $`M'>N_0`$ we use (7.18). In the first bound these terms have the factor $`\Upsilon M'^{-\frac12+\epsilon}`$ (if M′ ≤ 8M, then $`M^{-\frac12+\epsilon}\le CM'^{-\frac12+\epsilon}`$), so their sum is at most $`\Upsilon X^{\frac12}\sum_{M'>N_0}M'^{-1+2\epsilon}\le\Upsilon X^{\frac12}N_0^{-1+2\epsilon}\le X^{-\frac12+3\varsigma}\le X^{-\frac13}`$. The same holds in the second bound for $`M\le N_0/16`$, because then M′ ≥ 16M for all $`M'>N_0`$. If $`M>N_0/16`$, the terms with $`N_0<M'\le8M`$ give at most $`\Upsilon X^{\frac12}N_0^{-\frac12+\epsilon}\le X^{2\varsigma}`$. The additional statements follow in the same way ($`P_{\le4N_1}w_{M'}=0`$ for $`M'\ge16N_1`$).

*Consequences.*
* (d1) $`\|P_{\le4N_1}𝖠G\|_\varpi`$ and $`\|Q_{N_1}𝖠G\|_\varpi`$ are $`\le\Upsilon𝒮^{\frac12}+CX^{-\frac13}`$ (use (b4) for 𝖠).
* (d2) For M ∈ 𝒩, $`M\ge2N_1`$: $`\|Q_M𝖠G\|_\varpi\le CM^{-2}\|Q_MG\|_\varpi\le\Upsilon M^{-2}𝒮^{\frac12}+X^{-\frac13}`$. Indeed on the frequencies |ξ| ≈ M the operator 𝖠 is the convolution with $`M^{-2𝗄}`$ times a kernel as in (b4), λ = M.
* (d3) $`\|[Q_M,\eta]P_{\le4N_1}𝖠G\|_\varpi\le C(M\ell)^{-1}\|P_{\le4N_1}𝖠G\|_\varpi`$, because $`|\eta(x)-\eta(y)|\le C|x-y|/\ell`$.
* (d4) $`r_M:=\partial_tw_M-i\partial_x^2w_M`$ satisfies $`M^{-2}\|r_M\|_\varpi\le\Upsilon M^{-2}𝒮^{\frac12}+CX^{-\frac13}`$ for M ∈ 𝒩, by (7.19), (7.20), (d1), (d2) and $`\|Q_M(\eta\,\Xi)\|_\varpi\le C\|\Xi\|_\varpi\le\Upsilon𝒮^{\frac12}+CX^{-\frac13}`$.

*(e) The low piece $`M=N_1`$.* As $`P_{\le N_1}P_{\le4N_1}=P_{\le N_1}`$, we have
```math
Q_{N_1}(\eta\,\Xi)=i\eta b_\flat\bar w_{N_1}+i[Q_{N_1},\eta b_\flat]\overline{P_{\le4N_1}w}+\varkappa\eta\,Q_{N_1}𝖠G+\varkappa[Q_{N_1},\eta]P_{\le4N_1}𝖠G .
```
We insert this and $`Q_{N_1}(aw+b\bar w)=aw_{N_1}+b\bar w_{N_1}+[Q_{N_1},a]w+[Q_{N_1},b]\bar w`$ into (7.19) and estimate the terms in $`\frac d{dt}s_{N_1}^2=\int\partial_t\varpi|w_{N_1}|^2dx+2\mathrm{Re}\int\varpi\bar w_{N_1}\partial_tw_{N_1}dx`$.
* Transport and dispersion: $`-𝗏q_{N_1}^2+2\int|\partial_x\varpi||w_{N_1}||\partial_xw_{N_1}|\le-𝗏q_{N_1}^2+CN_1q_{N_1}^2\le-\frac{15}{16}𝗏q_{N_1}^2`$.
* The term $`-iaw_{N_1}`$ gives 0, because a is real.
* $`-ib\bar w_{N_1}+i\eta b_\flat\bar w_{N_1}=-i\big((1-\eta)b+\eta(b-b_\flat)\big)\bar w_{N_1}`$. By (b2) and (7.17) this gives at most $`\Upsilon\int_{|x|-𝖿\ge\ell}\varpi|w_{N_1}|^2+\Upsilon N_1^{-\frac12+\epsilon}s_{N_1}^2\le\Upsilon\ell q_{N_1}^2+\Upsilon N_1^{-\frac12+\epsilon}s_{N_1}^2`$, and $`\Upsilon\ell\le\frac{𝗏}{16}`$. (This is the place where the control is needed: without it the term $`b\bar w_{N_1}`$ could produce the growth factor $`\exp(2\int|b|dt)`$.)
* $`-\varkappa(1-\eta)Q_{N_1}𝖠G`$ gives, by (b2) and (d1), at most $`C\ell^{\frac12}q_{N_1}(\Upsilon𝒮^{\frac12}+X^{-\frac13})\le\frac{𝗏}{16}q_{N_1}^2+𝒮+X^{-\frac23}`$, since Υℓ/𝗏 is small.
* $`-\varkappa Q_{N_1}𝖠_1w=-\varkappa𝖠_1w_{N_1}`$ gives at most $`Cs_{N_1}^2`$. All commutators together give, by (7.20), (d1), (d3), at most $`s_{N_1}\big(\Upsilon(N_1^{-\frac12+\epsilon}+(N_1\ell)^{-1})𝒮^{\frac12}+CX^{-\frac13}\big)`$.

If ϵ is small, depending only on p, 𝗄, then $`\Upsilon N_1^{-\frac15}\log X\le1`$. So
```math
\tfrac d{dt}s_{N_1}^2\le-\tfrac{𝗏}2q_{N_1}^2+C𝒮+X^{-\frac12} .
```

*(f) The pieces $`M\ge2N_1`$.* Let $`g_M=P_{\le4N_1}w_M`$. Then $`g_M=0`$ for $`M\ge16N_1`$, $`\|\partial_x^jg_M\|_\varpi\le CM^js_M`$, $`\|\partial_x^jg_M\|_{|\partial_x\varpi|}\le CM^jq_M`$, and
```math
Q_M(\eta\,\Xi)=i\eta b_\flat\bar g_M+i[Q_M,\eta b_\flat]\overline{P_{\le4N_1}w}+\varkappa\eta P_{\le4N_1}Q_M𝖠G+\varkappa[Q_M,\eta]P_{\le4N_1}𝖠G .
```
As in (e), with $`CMq_M^2\le CN_0q_M^2\le\frac{𝗏}{16}q_M^2`$ and with (d2) for the terms $`-\varkappa Q_M𝖠G+\varkappa\eta P_{\le4N_1}Q_M𝖠G`$, all terms in $`\frac d{dt}s_M^2`$ except those with $`b\bar w_M`$ and $`b_\flat\bar g_M`$ give at most $`-\frac{15}{16}𝗏q_M^2+Cs_M^2+s_M\big(\Upsilon N_1^{-\frac15}𝒮^{\frac12}+CX^{-\frac13}\big)`$. Let $`\psi\in C_c^\infty(-1,1)`$, $`\int\psi=1`$, $`\psi_M=M\psi(M\cdot)`$, $`b(t)=b(0)`$ for t < 0, and
```math
b_\sharp(t,x)=M\int_{t-1/M}^t(\psi_M*b(r'))(x)\,dr' .
```
By (7.17) and the bound after it, for |x| ≤ X: $`|b-b_\sharp|\le\Upsilon M^{-\frac15}`$, $`|b_\flat-b_\sharp|\le\Upsilon M^{-\frac15}`$ if $`M\le8N_1`$, $`|\partial_xb_\sharp|\le\Upsilon M^{\frac12+\epsilon}`$, $`|\partial_tb_\sharp|\le\Upsilon M^{\frac45}`$. So, up to an error $`\Upsilon M^{-\frac15}s_M^2`$, the remaining terms are
```math
2\,\mathrm{Im}\,J(\varpi b_\sharp,w_M,w_M)-2\,\mathrm{Im}\,J(\varpi\eta b_\sharp,w_M,g_M),\qquad J(B,f,g)=\int B\bar f\bar g\,dx .
```
They are not resonant. For $`f\in\{w_M,g_M,r_M\}`$ let 𝖨f have the Fourier transform $`\xi^{-2}\hat f(\xi)`$; since the frequencies of f satisfy $`\frac M2\le|\xi|\le\frac98M`$, 𝖨 is the convolution with M<sup>−2</sup> times a kernel as in (b4), λ = M. *Identity:* if $`\partial_tf=i\partial_x^2f+r_f`$ and $`\partial_tg=i\partial_x^2g+r_g`$, then
```math
2iJ(B,f,g)=\frac d{dt}\int B\,\overline{𝖨f}\,\bar g-\int\partial_tB\,\overline{𝖨f}\,\bar g-i\int\partial_xB\big(\overline{𝖨f}\,\partial_x\bar g-\partial_x\overline{𝖨f}\,\bar g\big)-\int B\big(\overline{𝖨r_f}\,\bar g+\overline{𝖨f}\,\bar r_g\big).\qquad(7.21)
```
Indeed $`\partial_t(\overline{𝖨f}\,\bar g)=-i\big(\partial_x^2\overline{𝖨f}\,\bar g+\overline{𝖨f}\,\partial_x^2\bar g\big)+\overline{𝖨r_f}\,\bar g+\overline{𝖨f}\,\bar r_g`$, $`\partial_x^2𝖨f=-f`$, and $`\overline{𝖨f}\,\partial_x^2\bar g-\partial_x^2\overline{𝖨f}\,\bar g=\partial_x\big(\overline{𝖨f}\,\partial_x\bar g-\partial_x\overline{𝖨f}\,\bar g\big)`$. We apply (7.21) with $`f=w_M`$ and $`(B,g)=(\varpi b_\sharp,w_M)`$ or $`(\varpi\eta b_\sharp,g_M)`$; then $`r_f=r_M`$, and $`r_g=r_M`$ or $`P_{\le4N_1}r_M`$. By (b1), (b3) $`|\partial_tB|\le\Upsilon𝗏|\partial_x\varpi|+\Upsilon M^{\frac45}\varpi`$ and $`|\partial_xB|\le\Upsilon|\partial_x\varpi|+\Upsilon M^{\frac12+\epsilon}\varpi`$. With (d4) the last three terms in (7.21) are at most
```math
\Upsilon𝗏M^{-2}q_M^2+\Upsilon M^{-\frac65}s_M^2+\Upsilon M^{-1}q_M^2+\Upsilon M^{-\frac12+\epsilon}s_M^2+\Upsilon s_M\big(\Upsilon M^{-2}𝒮^{\frac12}+X^{-\frac13}\big),
```
and $`\Upsilon M^{-1}\le\Upsilon N_1^{-1}`$ is small. So there are real functions $`𝖱_M(t)`$ with $`|𝖱_M|\le\Upsilon M^{-2}s_M^2\le\frac14s_M^2`$ (up to a negligible term) and
```math
\frac d{dt}(s_M^2+𝖱_M)\le-\frac{𝗏}2q_M^2+Cs_M^2+s_M\big(\Upsilon N_1^{-\frac15}𝒮^{\frac12}+X^{-\frac3{10}}\big).
```

*(g) Conclusion for w.* We sum over M ∈ 𝒩. As $`\#𝒩\le2\log X`$ and $`\Upsilon N_1^{-\frac15}\log X\le1`$, we get $`\frac d{dt}\big(𝒮+\sum_M𝖱_M\big)\le C𝒮+X^{-\frac12}`$. Moreover ζ(0) = 0, so $`|w(0)|\le X^{-2}`$ on [−X,X] and $`𝒮(0)\le C\log X\cdot X^{-3}`$ (the values of w(0) outside [−X,X] give a negligible contribution to w<sub>M</sub>(0) on the support of $`\varpi(0,\cdot)\subset[-\frac X2-3\ell,\frac X2+3\ell]`$, because the kernels of Q<sub>M</sub> decay rapidly). By Gronwall's inequality
```math
𝒮(t)\le CX^{-\frac12}\qquad(0\le t\le𝒯).\qquad(7.22)
```
*Bound for v−u.* Let $`|x|\le\frac X8`$. If M ∈ 𝒩, $`M\le X^{\frac18}`$, then $`|w_M(t,x)|\le CM^{\frac12}s_M\le CX^{\frac1{16}-\frac14}`$, because ϖ = 1 on $`[-\frac X4,\frac X4]`$. For the larger frequencies use (7.18). As $`v-u=w+\zeta`$, we get $`|v-u|\le X^{-\frac1{20}}`$ on $`[0,𝒯]\times[-\frac X8,\frac X8]`$.

*Bound for the control.* On the support of η we have ϖ ≥ c. So by (b3), (b4), (7.17), (d1) and (7.22), for t < 𝒯
```math
\|h(t)\|_{L^2(𝕋_L)}^2\le\frac C\varkappa\sum_{j\le𝗄}\|\partial_x^j(\eta\,\Xi)\|_{L^2}^2\le\frac{\Upsilon N_1^{2𝗄}}\varkappa\big(𝒮+X^{-\frac23}\big)\le\frac{\Upsilon}\varkappa X^{2𝗄\varsigma-\frac12}\le\frac1\varkappa X^{-\frac13},
```
because $`2𝗄\varsigma=\frac1{100}`$. We put h = 0 for t ≥ 𝒯. With $`c_1\le\frac1{100}`$ and $`\varkappa\ge X^{-c_1}`$ we get $`\int_0^T\|h\|_{L^2}^2dt\le X^{-\frac14}`$ almost surely; for the ω that were excluded after the definition of 𝒯 we have h = 0.

*(h) Change of measure.* Since $`\sqrt{2\varkappa}\,𝖠^{1/2}h=1_{\{t<𝒯\}}\Pi(\eta\,\Xi)`$, (7.16) is (7.11) with the noise $`\widetilde W_t[g]=W_{L,t}[g]+\int_0^t\langle h(r'),g\rangle dr'`$ in place of W. Let $`dℚ=\exp\big(-\int_0^Th\cdot dW_L-\frac12\int_0^T\|h\|_{L^2}^2dt\big)dℙ`$. By Girsanov's theorem (h takes values in ℱ and $`\int_0^T\|h\|^2dt`$ is bounded) W̃ is under ℚ a white noise on [0,T] with respect to (ℱ<sub>t</sub>), hence independent of ℱ<sub>0</sub>; and ℚ = ℙ on ℱ<sub>0</sub>. As $`v=V^{L,K}[\Pi\varphi_L,\widetilde W]`$, we get $`𝔼_{ℚ}\Phi(Y,v)=𝔼\,\Phi(Y,V^{L,K}[\Pi\varphi_L,\widetilde W])`$ with W̃ as in the proposition on the right side. The relative entropy of ℙ with respect to ℚ is $`\frac12𝔼\int_0^T\|h\|^2dt`$; so $`\|ℙ-ℚ\|_{TV}\le\frac12X^{-\frac18}`$ by Pinsker's inequality.

If 𝒯 < T, then one of the following events occurs. (1) $`|v(0)-u(0)|>X^{-2}`$ somewhere on [−X,X]; the probability is ≤ 𝗊. (2) (7.13) fails for u, for $`\sqrt{2\varkappa}𝖠^{1/2}W`$ or for $`\sqrt{2\varkappa}𝖠^{1/2}W_L`$; the probability is $`\le CX^{-1}`$ by Lemma 11. (3) $`|\partial_x^j\zeta|>X^{-30}`$ somewhere on $`[0,T]\times[-2X,2X]`$ for some j ≤ 2. As W<sub>L</sub> and W agree on $`(-\pi L,\pi L)`$ and $`L\ge X^2`$, for $`|x|\le2X`$ and j ≤ 3 $`\partial_x^j\zeta(\cdot,x)`$ is a Brownian motion with variance $`\le Ce^{-cL}`$ per unit time; so the probability is $`\le CX^{-1}`$. (4) $`𝖭_T(v)>\frac12X^\epsilon`$; by Lemma 11 (ii) the probability is at most
```math
\|ℙ-ℚ\|_{TV}+\|\mathrm{Law}(\Pi\varphi_L)-m_{L,K}\|_{TV}+CX^{-1}\le\tfrac12X^{-\frac18}+𝗊+CX^{-1} .
```
Indeed, if none of these events occurs, then the conditions in the definition of 𝒯 hold for t = 0, hence for t = 𝒯, and $`𝖭_{𝒯}(v^0)=𝖭_{𝒯}(v)\le\frac12X^\epsilon`$. If 𝒯 < T, then by the continuity of $`𝖭_t(v^0)`$ the conditions hold also for some t > 𝒯, a contradiction. So $`ℙ(𝒯<T)\le X^{-\frac18}+2𝗊+CX^{-1}`$. If 𝒯 = T, then $`|\Phi(Y,u)-\Phi(Y,v)|\le X^{-\frac1{20}}`$. Finally $`|𝔼\Phi(Y,v)-𝔼_{ℚ}\Phi(Y,v)|\le2\|ℙ-ℚ\|_{TV}`$. This proves (7.15) for a suitable c<sub>1</sub>. □

*Step 4 (periodic solutions).* *Let L < ∞ and let u<sub>L</sub> be an invariant solution of (NLS<sup>ϰ</sup>) on 𝕋<sub>L</sub> with white noise W. Then*
```math
V^{L,K}[\Pi_Ku_L(0),W]\to u_L\quad\text{in probability in }C([0,T]\times𝕋_L)\qquad(K\to\infty).\qquad(7.23)
```
Let $`v=V^{L,K}[\Pi u_L(0),W]`$ and $`\tilde w=v-\Pi u_L`$. The noise cancels: $`\tilde w(0)=0`$ and $`\partial_t\tilde w=i\tilde w_{xx}-i\Pi g-\varkappa(𝖠_1\tilde w+𝖠\Pi g)`$ with $`g=f_p(v)-f_p(u_L)`$. If $`|v|,|u_L|\le B`$ on [0,T], then $`\|g\|_{L^2}\le C_B(\|\tilde w\|_{L^2}+\|(1-\Pi)u_L\|_{L^2})`$, and Gronwall's inequality gives $`\sup_{t\le T}\|\tilde w(t)\|_{L^2}\le C_{B,T}\sup_{t\le T}\|(1-\Pi_K)u_L(t)\|_{L^2}`$. The right side tends to 0 as K → ∞, almost surely, because $`\{u_L(t):0\le t\le T\}`$ is compact in $`L^2(𝕋_L)`$. Let ϵ′ > 0. By Lemma 11 (i), (ii) with X large and (7.12) there are $`B,B',K_0`$ (depending on L, ϵ′) such that for $`K\ge K_0`$ with probability at least 1−ϵ′ u<sub>L</sub> and v are bounded by B and have norm ≤ B′ in $`C^0([0,T];C^{\frac14}(𝕋_L))`$. A function that is bounded in this space and small in $`C^0([0,T];L^2(𝕋_L))`$ is small in C<sup>0</sup>. This proves (7.23).

*Consequence:* let Φ<sub>2</sub> be a bounded continuous function on $`C([0,T]\times𝕋_L)`$, $`𝗀_K(\phi)=𝔼\,\Phi_2(V^{L,K}[\Pi_K\phi,W])`$, a Borel function of ϕ. As W is independent of ℱ<sub>0</sub>, (7.23) shows that $`𝔼[\Phi_2(u_L)|ℱ_0]`$ is the limit of $`𝗀_K(u_L(0))`$ in $`L^1(ℙ)`$. So 𝗀<sub>K</sub> converges in $`L^1(\mu_L)`$, and the conditional law of u<sub>L</sub> given ℱ<sub>0</sub> is a function of u<sub>L</sub>(0) that is the same for all invariant solutions on 𝕋<sub>L</sub>.

*Step 5 (existence).* Let W be a white noise on ℝ. If L = ∞, choose $`L_n\in2^{ℕ_0}`$, $`L_n\to\infty`$, and $`K_n\ge L_n^2`$ such that for $`(L_n,K_n)`$ and $`\epsilon'=\frac1n`$ the left side of (7.12) is $`\le\frac1n`$. If L < ∞, let $`L_n=L`$, $`K_n\to\infty`$. Let ϕ<sub>n</sub> be independent of W with law $`m_{L_n,K_n}`$ and $`v_n=V^{L_n,K_n}[\phi_n,W_{L_n}]`$. By Step 1 $`\mathrm{Law}(v_n(t))=m_{L_n,K_n}`$ for all t ≥ 0, and by Lemma 11 (ii) (for all T ∈ ℕ, with X → ∞) the laws of v<sub>n</sub> on $`C([0,\infty)\timesℝ)`$ are tight. We describe W by the pair 𝖶 of independent real Brownian sheets $`𝖶^1_t(x)=W_t[\sigma_x]`$, $`𝖶^2_t(x)=W_t[i\sigma_x]`$, where $`\sigma_x=1_{[0,x]}`$ for x ≥ 0, $`\sigma_x=-1_{[x,0]}`$ for x < 0. By the theorems of Prokhorov and Skorokhod, after passing to a subsequence and to another probability space, there are $`(v_n,𝖶_n)`$ with the same laws as $`(v_n,𝖶)`$ which converge almost surely, locally uniformly, to some (u,𝖶). Let (ℱ<sub>t</sub>) be the usual augmentation of the filtration generated by $`u(r'),𝖶_{r'}`$, r′ ≤ t. The increments of 𝖶<sub>n</sub> after time t are independent of $`(v_n(r'),𝖶_{n,r'})_{r'\le t}`$. This passes to the limit; so 𝖶 defines a white noise W on ℝ, and by restriction to $`(-\pi L,\pi L)`$ on 𝕋<sub>L</sub> if L < ∞, with respect to (ℱ<sub>t</sub>).

By (7.12) and, for L = ∞, $`\mu_{L_n}\to\mu`$, we have $`m_{L_n,K_n}\to\mu_L`$ weakly on C(ℝ); so $`\mathrm{Law}(u(t))=\mu_L`$ for all t ≥ 0. To see that (0.11) holds, we test (7.11) for v<sub>n</sub> with ψ (for L = ∞ and large n with the $`2\pi L_n`$-periodic extension ψ<sub>n</sub> of $`\psi\in C_c^\infty(ℝ)`$). (1) In the nonlinear terms $`\Pi_{K_n}g_n`$ appears with $`g_n=i\psi_n-\varkappa𝖠\psi_n`$. As $`𝔼|f_p(v_n(t,x))|\le C`$, replacing $`\Pi_{K_n}g_n`$ by g<sub>n</sub> causes an error $`\le C\|(1-\Pi_{K_n})g_n\|_{L^1(𝕋_{L_n})}\le CL_n^{\frac12}K_n^{-2}\|g_n\|_{H^2}\to0`$ in $`L^1(ℙ)`$. (2) 𝖠ψ and 𝖠<sub>1</sub>ψ decay exponentially, and $`𝔼|v_n|+𝔼|f_p(v_n)|\le C`$; so the parts of the integrals over |x| ≥ r are at most $`Ce^{-cr}`$ in $`L^1(ℙ)`$, uniformly in n, and on |x| ≤ r $`v_n\to u`$ uniformly. (3) The noise term is $`\sqrt{2\varkappa}`$ times $`W^{(n)}_t[1_{(-\pi L_n,\pi L_n)}\Pi_{K_n}𝖠^{1/2}\psi_n]`$, where W<sup>(n)</sup> is the white noise given by 𝖶<sub>n</sub>. Its argument converges in L<sup>2</sup> to $`𝖠^{1/2}\psi`$ (times $`1_{(-\pi L,\pi L)}`$ if L < ∞), and $`W^{(n)}_t[g]\to W_t[g]`$ in probability for each fixed $`g\in L^2(ℝ)`$, since this holds for step functions. So (0.11) holds, and u is an invariant solution on 𝕋<sub>L</sub>.

*Step 6 (uniqueness on ℝ; (J1), (J2)).* Let u be an invariant solution on ℝ with $`W,(ℱ_t)`$. We may assume η ≤ 1 in (0.1). Take a coupling $`(\varphi,\varphi_L)`$ with (0.1) (it exists by [V3] (Q4)), and let $`𝗅_L(\phi,\cdot)`$ be the conditional law of φ<sub>L</sub> given φ = ϕ. We enlarge the probability space by a random variable φ<sub>L</sub> which, conditionally on all other variables, has the law $`𝗅_L(u(0),\cdot)`$, and we add φ<sub>L</sub> to all ℱ<sub>t</sub> and take the usual augmentation. Since φ<sub>L</sub> is a function of u(0) and of a random variable that is independent of all other variables, W is a white noise also with respect to the larger filtration, and $`(u(0),\varphi_L)`$ has the law of $`(\varphi,\varphi_L)`$. Let $`X=L^{\eta/4}`$, and let $`K\ge L^2`$ be so large that the left side of (7.12) with $`\epsilon'=L^{-1}`$ is $`\le L^{-1}`$. If L is large, then $`L^{-\eta}+L^{-1}\le X^{-2}`$, so in Proposition 12 $`𝗊\le CL^{-\eta}+2L^{-1}`$. With $`c_2=\frac14c_1\eta`$ we get for all $`L\ge L_0`$, where L<sub>0</sub> depends only on p, 𝗄, T and the constants in (0.1), all $`\varkappa\in[L^{-c_2},1]`$, all ℱ<sub>0</sub>-measurable Y and all Φ as in Proposition 12
```math
\big|𝔼\,\Phi(Y,u)-𝔼\,\Phi(Y,V^{L,K}[\Pi_K\varphi_L,\widetilde W])\big|\le CL^{-c_2}.\qquad(7.24)
```

*(J1).* For L < ∞ the assertion on conditional laws was proved in Step 4. Let L = ∞, let ϰ be fixed, let Φ<sub>2</sub> be a function on $`C([0,T]\times[-r,r])`$ with $`|\Phi_2|\le1`$ and Lipschitz constant ≤ 1, and let Y be a random variable with |Y| ≤ 1 that is measurable with respect to the original ℱ<sub>0</sub>. (7.24) with $`\Phi(y,\cdot)=y\,\Phi_2(\cdot)`$ gives
```math
𝔼[Y\Phi_2(u)]=\lim_{L\to\infty}𝔼[Y𝗀_L(u(0))],\qquad𝗀_L(\phi)=\int𝔼\,\Phi_2\big(V^{L,K}[\Pi_K\phi',\widetilde W]\big)\,𝗅_L(\phi,d\phi') .
```
The functions 𝗀<sub>L</sub> do not depend on the invariant solution. Taking $`Y=Y'(u(0))`$ we see that the law of $`(u(0),u)`$ is the same for all invariant solutions on ℝ. For general Y the right side does not change if Y is replaced by $`𝔼[Y|u(0)]`$; so $`𝔼[Y\Phi_2(u)]=𝔼\big[𝔼[Y|u(0)]\,\Phi_2(u)\big]=𝔼\big[Y\,𝔼[\Phi_2(u)|u(0)]\big]`$, i.e. $`𝔼[\Phi_2(u)|ℱ_0]=𝔼[\Phi_2(u)|u(0)]`$. As $`T,r,\Phi_2`$ are arbitrary, this proves the existence of $`𝖪^\varkappa_\infty`$. For $`t_0>0`$ the process $`u(t_0+\cdot)`$ is an invariant solution with respect to $`W_{t_0+\cdot}-W_{t_0}`$, $`(ℱ_{t_0+t})_{t\ge0}`$; so its law is that of u and its conditional law given $`ℱ_{t_0}`$ is $`𝖪^\varkappa_L(u(t_0),\cdot)`$. This is the stationarity and the Markov property, and the semigroup preserves μ<sub>L</sub> because $`\mathrm{Law}(u(t))=\mu_L`$. Existence was proved in Step 5.

*(J2).* Let u be an invariant solution on ℝ and φ<sub>L</sub> as at the beginning of this step. The conditional law of u given $`(u(0),\varphi_L)`$ is $`𝖪^\varkappa_\infty(u(0),\cdot)`$. So the first term in (0.12) is $`𝔼\,\Phi(u(0),\varphi_L,u)`$. Let u<sub>L</sub> be an invariant solution on 𝕋<sub>L</sub> with white noise W′, and enlarge its probability space by a random variable φ′, conditionally independent of the other variables given u<sub>L</sub>(0), such that $`(\varphi',u_L(0))`$ has the law of $`(\varphi,\varphi_L)`$. The second term in (0.12) is $`𝔼\,\Phi(\varphi',u_L(0),u_L)`$, W′ is independent of $`(\varphi',u_L(0))`$, and by (7.23) this is the limit of $`𝔼\,\Phi(\varphi',u_L(0),V^{L,K}[\Pi_Ku_L(0),W'])`$ for K → ∞. By (7.24) with $`Y=(u(0),\varphi_L)`$ the difference in (0.12) is at most $`CL^{-c_2}`$ if L is large, $`L^{-c_2}\le\varkappa\le1`$ and $`L^c\le\frac18L^{\eta/4}`$. This proves (0.12) for large L; for the other L it holds if C′ is large. The last statement of (J2) follows, since couplings with (0.1) exist.

*Step 7 (J3).* By stationarity and Lemma 11 (i) the laws of $`\hat u_n`$ on $`C(ℝ\timesℝ)`$ are tight. For $`\psi\in C_c^\infty(ℝ)`$ and $`t_1<t_2`$
```math
D(y)=\langle y(t_2)-y(t_1),\psi\rangle+\int_{t_1}^{t_2}\big(\langle y,i\partial_x^2\psi\rangle-\langle f_p(y),i\psi\rangle\big)dr'
```
is a continuous function of $`y\in C(ℝ\timesℝ)`$, and by (0.11) $`𝔼|D(\hat u_n)|\le C_\psi\big(\varkappa_n(t_2-t_1)+\varkappa_n^{\frac12}(t_2-t_1)^{\frac12}\big)\to0`$. So $`D(\hat u)=0`$ almost surely for every limit in law û, for all ψ in a countable dense set and all rational $`t_1,t_2`$: û is almost surely a solution of (NLS). As $`\mathrm{Law}(\hat u(t))=\mu`$, it is a random invariant solution. Let the invariant dynamics be unique for p. If $`(y,\tilde y,\varphi^*)`$ is a limit in law of $`(u_{n_k},u_{m_k},\varphi)`$, $`n_k,m_k\to\infty`$, then $`y(0)=\tilde y(0)=\varphi^*`$, because $`u_n(0)=\varphi`$, and by the first part y and ỹ have the laws of restrictions of random invariant solutions to t ≥ 0; so $`y=\Psi(\varphi^*)|_{t\ge0}=\tilde y`$ almost surely. As in the last step of the proof of Corollary G' it follows that $`u_n\to\Psi(\varphi)|_{t\ge0}`$ in probability, locally uniformly. □

**Theorem K'.** The proof is that of Theorem J' with the following changes. ϱ takes the place of √ϰ, and constants may now also depend on finitely many of the norms $`\|\partial_x^j\varrho\|_{L^\infty}`$ and, where this is said, on $`c_*,R_0`$. We may assume $`R_0\ge1`$. Two facts are used again and again. (1) If ϱ<sub>1</sub> is smooth and bounded together with its derivatives, then $`[Q_M,\varrho_1]`$ has a kernel bounded by $`CM^{-1}`$ times a kernel as in (b4) with λ = M. (2) The operator $`𝖫=\varrho𝖠\varrho(1-\partial_x^2)`$ is equal to $`𝖫f=\varrho𝖠_1(\varrho f)+2\varrho𝖠\partial_x(\varrho'f)-\varrho𝖠(\varrho''f)`$, because $`\varrho f_{xx}=(\varrho f)_{xx}-2(\varrho'f)_x+\varrho''f`$; the kernels of 𝖠 and 𝖠∂<sub>x</sub> are integrable and decay exponentially. So 𝖫 is bounded with respect to ‖·‖<sub>ϖ</sub> in the sense of (b4), and by (1) $`\|[Q_M,𝖫]f\|_\varpi\le CM^{-1}\|f\|_\varpi`$ up to negligible terms.

*Galerkin system.* Let $`\theta\in C_c^\infty(-2,2)`$, $`0\le\theta\le1`$, θ = 1 on [−1,1], and let ϱ<sub>L</sub> be the 2πL-periodic function with $`\varrho_L(x)=\varrho(x)\theta(x/L)`$ for $`|x|\le\pi L`$; its derivatives are bounded uniformly in L. Let $`K\ge L^2`$. (7.11) is replaced by
```math
dV=\big(iV_{xx}-i\Pi f_p(V)-\Pi\varrho_L𝖠\varrho_L\nabla_K𝖥(V)\big)dt+\sqrt2\,\Pi\varrho_L𝖠^{1/2}dW .\qquad(7.25)
```
The noise has the covariance operator 2𝖡<sub>K</sub>, where $`𝖡_K=\Pi\varrho_L𝖠\varrho_L\Pi`$ is a nonnegative symmetric operator on ℱ that does not depend on V, and the additional drift is $`-𝖡_K\nabla_K𝖥`$. So Step 1 holds without other changes, and $`m_{L,K}`$ is invariant for (7.25).

*Lemma 11* holds for invariant solutions of (NLS<sup>ϱ</sup>), for the solutions of (7.25) with the initial law $`m_{L,K}`$, $`K\ge L^2`$, and for $`\sqrt2\varrho𝖠^{1/2}W`$, $`\sqrt2\varrho_L𝖠^{1/2}W`$. In the proof we need the following two bounds. (i) The variance of $`P_M\Pi\varrho_L𝖠^{1/2}W(x)`$ per unit time is $`\|𝖠^{1/2}(\varrho_Lk)\|_{L^2}^2\le C\|k\|_{H^{-𝗄}}^2\le CM^{1-2𝗄}`$, where k is the kernel of P<sub>M</sub> Π at x, because the multiplication by ϱ<sub>L</sub> is bounded on $`H^{-𝗄}`$. (ii) The norms in $`L^r(ℙ)`$ of $`\varrho_L𝖠\varrho_L(1-\partial_x^2)y(x)`$ and $`\varrho_L𝖠\varrho_L\Pi f_p(y)(x)`$ are ≤ C by (2), Minkowski's inequality and $`\|\Pi f_p(y)(x)\|_r\le C`$ (translation invariance, as before). If we apply P<sub>M</sub> Π, then the norms are ≤ C for $`M\le\frac K2`$, because then $`P_M\Pi=P_M`$. For M ≥ 2K we have $`P_M\Pi=0`$. For $`\frac K2<M<2K`$ the norm in $`L^1(𝕋_L)`$ of the kernel of P<sub>M</sub> Π is $`\le C\log(2+KL)\le C\log(2+M)`$. So in all cases the norm in $`L^r(ℙ)`$ of the time derivative of $`P_M(y-z)`$ is $`\le CM^{\frac32}`$, and the rest of the proof does not change.

*Comparison.* Instead of Proposition 12 we prove: *let ϱ be as in (K1), u an invariant solution of (NLS<sup>ϱ</sup>), φ<sub>L</sub>, Y, 𝗊, Φ as in Proposition 12, $`L\ge X^2`$, $`K\ge L^2`$. Then for all $`X\ge X_1`$, where X<sub>1</sub> (which depends also on $`c_*,R_0`$) and C do not depend on $`L,K,u,\varphi_L,Y,\Phi`$,*
```math
\big|𝔼\,\Phi(Y,u)-𝔼\,\Phi(Y,V^{L,K}[\Pi_K\varphi_L,\widetilde W])\big|\le C(\log X)^{-1}+C𝗊,\qquad(7.26)
```
*where $`V^{L,K}`$ now belongs to (7.25).* The parameters and weights are those of Proposition 12. Let $`\theta_0\in C^\infty(ℝ)`$, $`0\le\theta_0\le1`$, $`\theta_0=0`$ on $`[-R_0,R_0]`$, $`\theta_0=1`$ for $`|x|\ge2R_0`$. Now $`\zeta=\sqrt2\varrho_L𝖠^{1/2}W_L-\sqrt2\varrho𝖠^{1/2}W`$, $`w=v-u-\zeta`$, and
```math
h=2^{-\frac12}𝖠^{-1/2}\Big(\eta P_{\le4N_1}𝖠(\varrho G)+i\varrho^{-1}\theta_0\eta\,b_\flat\overline{P_{\le4N_1}w}\Big),\qquad\eta\,\Xi:=\sqrt2\varrho𝖠^{1/2}h=\eta\varrho P_{\le4N_1}𝖠(\varrho G)+i\theta_0\eta\,b_\flat\overline{P_{\le4N_1}w} .
```
(As before, functions with support in (−X,X) are regarded as functions on 𝕋<sub>L</sub>; there $`\varrho_L=\varrho`$.) v solves (7.25) with W<sub>L</sub> and the additional drift $`1_{\{t<𝒯\}}\Pi(\eta\,\Xi)`$, $`v(0)=\Pi\varphi_L`$. In the definition of 𝒯 we require in addition that |u| and |v<sup>0</sup>| are $`\le(\log X)^{\frac1{2p}}`$ on $`[0,t]\times[-3R_0,3R_0]`$. Then $`|b_\flat|\le C(\log X)^{\frac12}`$ for $`|x|\le2R_0`$.

For t < 𝒯, M ∈ 𝒩 we get
```math
\partial_tw_M=i\partial_x^2w_M-iQ_MG-Q_M𝖫w-Q_M\big(\varrho𝖠(\varrho G)\big)+Q_M(\eta\,\Xi)+𝖾_M .
```
𝖾<sub>M</sub> now contains $`-Q_M𝖫\zeta`$ instead of $`-\varkappa Q_M𝖠_1\zeta`$, which is negligible for the same reason. It contains also Q<sub>M</sub> applied to $`(\varrho𝖠\varrho-\varrho_L𝖠\varrho_L)(v-v_{xx}+f_p(v))`$, which is negligible on [−X,X], uniformly in K, because $`\varrho=\varrho_L`$ on [−L,L] (for the term with $`v_{xx}`$ use (2) for ϱ and for ϱ<sub>L</sub>: for $`|x|\le2X`$ the operator $`\varrho𝖠\varrho(1-\partial_x^2)-\varrho_L𝖠\varrho_L(1-\partial_x^2)`$ maps v to $`\varrho\,\big(𝖠_1((\varrho-\varrho_L)v)+2𝖠\partial_x((\varrho'-\varrho_L')v)-𝖠((\varrho''-\varrho_L'')v)\big)`$, where no derivative of v appears), and the term $`Q_M\varrho_L𝖠\varrho_Lg`$ with $`g=(1-\Pi)f_p(v)`$. The latter is negligible, too: for J ∈ ℕ write $`g=\partial_x^Jg_J`$ with $`\|g_J\|_{L^2(𝕋_L)}\le K^{-J}\|g\|_{L^2(𝕋_L)}\le K^{-J}L^{C}`$, and move the derivatives to the left, where each of them costs at most a factor $`CM\le CX\le CK^{\frac14}`$. The new terms are estimated as follows.
* $`\|Q_M𝖫w-𝖫w_M\|_\varpi\le\Upsilon M^{-1}𝒮^{\frac12}+X^{-\frac13}`$. For the pieces w<sub>M′</sub>, M′ ∈ 𝒩, this is the bound for $`[Q_M,𝖫]`$. For $`M'>N_0`$ and $`M\ge N_0^{1/2}`$ the same bound and (7.18) give at most $`\Upsilon M^{-1}X^{\frac12}N_0^{-\frac12+\epsilon}\le X^{-\frac13}`$. For $`M'>N_0`$ and $`M<N_0^{1/2}`$ we have $`Q_MP_{M'}=0`$, and $`Q_M𝖫P_{M'}w`$ is bounded by $`C_J(M/M')^J\|P_{M'}w\|_\varpi`$ (write $`P_{M'}w`$ as a derivative of order J and move the derivatives to the left). So $`-Q_M𝖫w`$ contributes at most $`Cs_M^2+s_M(\Upsilon N_1^{-1}𝒮^{\frac12}+X^{-\frac13})`$ to $`\frac d{dt}s_M^2`$, and it is admissible in (d4).
* Let $`g=𝖠(\varrho G)`$. (7.17) and (7.20) hold for $`𝖼=\varrho a,\varrho b,\theta_0\eta b_\flat`$ as well. We have $`\|g\|_\varpi\le\Upsilon𝒮^{\frac12}+CX^{-\frac13}`$: for the pieces of w with M′ ∈ 𝒩 this is clear; for $`M'>N_0`$ split $`𝖼=P_{\le M'/16}𝖼+P_{>M'/16}𝖼`$; in the first part the product has frequencies of size ≈ M′ and 𝖠 gives the factor $`CM'^{-2}`$, in the second part we have the factor $`\Upsilon M'^{-\frac12+\epsilon}`$; use (7.18). As in (d2) $`\|Q_Mg\|_\varpi\le\Upsilon M^{-2}𝒮^{\frac12}+X^{-\frac13}`$ for $`M\ge2N_1`$. Hence in

  $`\displaystyle -Q_M(\varrho g)+Q_M(\eta\varrho P_{\le4N_1}g)=-\varrho Q_Mg+\eta\varrho P_{\le4N_1}Q_Mg-[Q_M,\varrho]g+[Q_M,\eta\varrho]P_{\le4N_1}g`$

  the commutators are $`\le CM^{-1}(\Upsilon𝒮^{\frac12}+X^{-\frac13})`$ in ‖·‖<sub>ϖ</sub>. For $`M=N_1`$ the first two terms are $`-(1-\eta)\varrho Q_{N_1}g`$ and are treated as in (e), for $`M\ge2N_1`$ they are treated as in (f).
* In (e) the terms with b are now $`-i\big((1-\eta)b+\eta(b-b_\flat)+(1-\theta_0)\eta b_\flat\big)\bar w_{N_1}`$. The new third term is supported in $`|x|\le2R_0`$ and contributes at most $`C(\log X)^{\frac12}s_{N_1}^2`$. The commutator $`i[Q_M,\theta_0\eta b_\flat]\overline{P_{\le4N_1}w}`$ is estimated by (7.20). In (f) ηb<sub>♭</sub> is replaced by $`\theta_0\eta b_\flat`$, and ηb<sub>♯</sub> by $`\theta_0\eta b_\sharp`$. As $`|\theta_0'|\le C`$, the bounds for ∂<sub>t</sub> B, ∂<sub>x</sub> B do not change.

So $`\frac d{dt}(𝒮+\sum_M𝖱_M)\le C(\log X)^{\frac12}𝒮+X^{-\frac12}`$, and $`𝒮\le\exp(C(\log X)^{\frac12})X^{-\frac12}\le X^{-\frac12+\frac1{100}}`$ on [0,𝒯]. As before $`|v-u|\le X^{-\frac1{20}}`$ for $`|x|\le\frac X8`$. On the support of θ<sub>0</sub>η we have $`\varrho\ge c_*X^{-1/(40𝗄)}`$, so $`|\partial_x^j\varrho^{-1}|\le C(c_*)X^{(1+𝗄)/(40𝗄)}\le C(c_*)X^{\frac1{20}}`$ for j ≤ 𝗄. Hence for t < 𝒯
```math
\|h(t)\|_{L^2(𝕋_L)}^2\le C(c_*)X^{\frac1{10}}\,\Upsilon N_1^{2𝗄}\big(𝒮+X^{-\frac23}\big)\le X^{-\frac13}
```
for large X, because $`\frac1{10}+\frac1{100}+\frac1{100}-\frac12<-\frac13`$. Step (h) does not change (Girsanov's theorem is now used for the cylindrical Brownian motion W<sub>L</sub> and the $`L^2(𝕋_L)`$-valued adapted process h with $`\int_0^T\|h\|^2dt\le X^{-\frac14}`$), except that there is one more event in the estimate of $`ℙ(𝒯<T)`$: |u| or |v| exceeds $`\frac12(\log X)^{\frac1{2p}}`$ somewhere on $`[0,T]\times[-3R_0,3R_0]`$. If $`\epsilon<\frac1{4p}`$ and $`\log X\ge3R_0`$, then by Lemma 11, applied with log X in place of X, for u and for the solution of (7.25) with the initial law $`m_{L,K}`$ the probability is $`\le C(\log X)^{-1}`$; for v we have to add $`\|ℙ-ℚ\|_{TV}+𝗊`$ as in (h). This proves (7.26).

*(K1).* The existence is proved as in Step 5, with $`L_n\to\infty`$, $`K_n\ge L_n^2`$ and (7.25). In the limit of the drift term note that $`\langle\Pi\varrho_L𝖠\varrho_L\nabla_K𝖥(v_n),\psi_n\rangle=\langle v_n,(1-\partial_x^2)\varrho_L𝖠(\varrho_L\Pi\psi_n)\rangle+\langle f_p(v_n),\Pi\varrho_L𝖠(\varrho_L\Pi\psi_n)\rangle`$ and that $`\|(1-\Pi_{K_n})g\|_{H^2(𝕋_{L_n})}\le K_n^{-2}\|g\|_{H^4(𝕋_{L_n})}`$ for $`g=\psi_n`$ and $`g=\varrho_L𝖠(\varrho_L\psi_n)`$. The uniqueness and the Markov property follow from (7.26) exactly as (J1) for L = ∞ follows from (7.24): with $`X=L^{\eta/4}`$, η from (0.1), and K sufficiently large depending on L the right side of (7.26) tends to 0 as L → ∞. For the last statement of (K1) let $`K_*(L)\ge L^2`$ be such that for $`K\ge K_*(L)`$ and $`\epsilon'=\frac1L`$ the left side of (7.12) is $`\le\frac1L`$. If $`L_n\to\infty`$, $`K_n\ge K_*(L_n)`$, then by Step 5 every subsequence has a subsequence along which the solutions of (7.25) with the initial laws $`m_{L_n,K_n}`$ converge in law to an invariant solution of (NLS<sup>ϱ</sup>). The law of the limit is unique; so the whole sequence converges.

*(K2).* By Lemma 11 the laws of $`\hat u_n`$ are tight. For $`\psi\in C_c^\infty(ℝ)`$ $`\varrho_n\psi\to0`$ in H<sup>j</sup> for every j, since the derivatives of ϱ<sub>n</sub> are bounded uniformly in n and $`\varrho_n\to0`$ uniformly on the support of ψ. So by (0.13), with D from Step 7, $`𝔼|D(\hat u_n)|\le C\|(1-\partial_x^2)\varrho_n𝖠(\varrho_n\psi)\|_{L^1}+C\|\varrho_n𝖠(\varrho_n\psi)\|_{L^1}+C\|\varrho_n\psi\|_{L^2}\to0`$ with C depending on $`t_1,t_2`$. The rest is Step 7. □

---

## S2. Proof of Theorem L'

**Theorem L'.** *Step 1 (the measures).* Let $`\varpi_0(x)=\exp(-\frac12(1+x^2)^{\frac12})`$. For a measurable function $`q:𝕋_L\to[0,1]`$ let ν<sub>L</sub>[q] be the probability measure with the density $`Z^{-1}\exp(-\frac1{p+1}\int_{𝕋_L}q|\varphi|^{p+1})`$ with respect to g<sub>L</sub>; so $`\mu_L^\vartheta=\nu_L[\vartheta_L]`$, $`\mu_L=\nu_L[1]`$. For all L and q the moments of linear functionals under ν<sub>L</sub>[q] are bounded by those under g<sub>L</sub>, by the Brascamp-Lieb inequality ([V3] (Q3), applied to the Galerkin approximations as for (M2)); so
```math
\int|\varphi(x)|^sd\nu_L[q]\le(Cs^{\frac12})^s,\qquad\int|\varphi(x)-\varphi(y)|^sd\nu_L[q]\le(Cs^{\frac12}|x-y|^{\frac12})^s\qquad(s\ge1),\qquad(7.27)
```
and the inequality in (M2) holds for ν<sub>L</sub>[q]; the constants depend only on p.

**Lemma 13.** *Let $`L\in2^{ℕ_0}`$, $`1\le r\le\pi L`$, and let $`q_1,q_2:𝕋_L\to[0,1]`$ be continuous with $`q_1=q_2`$ on [−r,r]. There are random functions $`\varphi_1,\varphi_2`$ on one probability space with $`\mathrm{Law}(\varphi_i)=\nu_L[q_i]`$ and*
```math
𝔼\int_{-\pi L}^{\pi L}\varpi_0|\varphi_1-\varphi_2|^2dx\le Ce^{-\frac r2},\qquad C=C(p).
```

*Proof.* Let n ∈ ℕ be large, $`h=\frac{2\pi L}n\le1`$, $`\Lambda_h=hℤ/2\pi Lℤ`$. For $`f,g:\Lambda_h\toℂ`$ let $`(f,g)_h=h\sum_{x\in\Lambda_h}\mathrm{Re}f(x)\bar g(x)`$, $`\Delta_hf(x)=h^{-2}(f(x+h)+f(x-h)-2f(x))`$ and
```math
F_i(\varphi)=\tfrac12(\varphi,\varphi-\Delta_h\varphi)_h+\tfrac h{p+1}\sum_{x\in\Lambda_h}q_i(x)|\varphi(x)|^{p+1},\qquad\nabla F_i(\varphi)=\varphi-\Delta_h\varphi+q_if_p(\varphi),\qquad\nu_i^h=Z^{-1}e^{-F_i(\varphi)}d\varphi .
```
F<sub>i</sub> is C<sup>2</sup>, convex and $`\ge\frac12(\varphi,\varphi)_h`$. So, as in Step 1 of the proof of Theorem J', the equation $`d\varphi=-\nabla F_i(\varphi)d\tau+\sqrt2\,dB`$, where B is the standard Brownian motion for the inner product $`(\cdot,\cdot)_h`$, has global solutions, and $`\nu_i^h`$ is invariant. Let $`\varphi_1(\tau),\varphi_2(\tau)`$ be solutions for i = 1, 2 with the same B and with independent initial values with the laws $`\nu_1^h,\nu_2^h`$; so $`\mathrm{Law}(\varphi_i(\tau))=\nu_i^h`$ for all τ ≥ 0. Then $`w=\varphi_1-\varphi_2`$ satisfies
```math
\partial_\tau w=\Delta_hw-w-q_1\big(f_p(\varphi_1)-f_p(\varphi_2)\big)-(q_1-q_2)f_p(\varphi_2).
```
Let $`\bar\varpi(x)=\sum_{j\inℤ}\varpi_0(x+2\pi Lj)`$. As $`\varpi_0''\le\frac14\varpi_0`$ and $`\varpi_0(x+z)\le e^{|z|/2}\varpi_0(x)`$, we have $`\Delta_h\bar\varpi\le\frac12\bar\varpi`$ for h ≤ 1. We use $`2\mathrm{Re}\,\bar w\Delta_hw\le\Delta_h|w|^2`$, summation by parts, $`\mathrm{Re}\,\bar w(f_p(\varphi_1)-f_p(\varphi_2))\ge0`$ (convexity of $`|z|^{p+1}`$) and $`2ab\le\frac12a^2+2b^2`$, and get
```math
\frac d{d\tau}(\bar\varpi,|w|^2)_h\le\big(\tfrac12-2+\tfrac12\big)(\bar\varpi,|w|^2)_h+2h\sum_{x\in\Lambda_h,\,r<|x|\le\pi L}\bar\varpi|\varphi_2|^{2p} .
```
By (Q3) and the Gaussian computation on Λ<sub>h</sub> the moments of $`\varphi_i(\tau,x)`$ are bounded by constants that depend only on p and on the order of the moment. So $`𝔼(\bar\varpi,|w(\tau)|^2)_h\le C(e^{-\tau}+e^{-\frac r2})`$, and with τ = r we get a coupling of $`\nu_1^h`$ and $`\nu_2^h`$ with $`𝔼(\bar\varpi,|\varphi_1-\varphi_2|^2)_h\le Ce^{-\frac r2}`$.

Let h → 0; functions on Λ<sub>h</sub> are extended by linear interpolation. The Gaussian measures $`\propto\exp(-\frac12(\varphi,\varphi-\Delta_h\varphi)_h)d\varphi`$ converge to g<sub>L</sub> weakly on $`C(𝕋_L)`$, because the covariances converge and $`𝔼|\varphi(x)-\varphi(y)|^2\le C|x-y|`$ uniformly in h. The densities $`\exp(-\frac h{p+1}\sum q_i|\varphi|^{p+1})\le1`$ converge to $`\exp(-\frac1{p+1}\int q_i|\varphi|^{p+1})`$ uniformly on compact subsets of $`C(𝕋_L)`$. So $`\nu_i^h\to\nu_L[q_i]`$ weakly; the couplings are tight, every limit is a coupling of $`\nu_L[q_1]`$ and $`\nu_L[q_2]`$, and the bound holds for it by Fatou's lemma, since $`\bar\varpi\ge\varpi_0`$. □

*The limit L → ∞.* Let 𝔉 be the set of the functions $`F(\varphi)=f(\int\zeta_1\varphi,\dots,\int\zeta_m\varphi)`$ with m ∈ ℕ, $`\zeta_i\in C_c^\infty(ℝ)`$ and $`f:ℂ^m\toℝ`$ bounded and Lipschitz. For r ≥ 1 let $`\vartheta^{(r)}=\vartheta\,\theta(\cdot/r)`$, which is supported in $`[-2r,2r]`$. Let F ∈ 𝔉. For L ≥ 2r the functions ϑ<sub>L</sub> and ϑ<sup>(r)</sup> agree on [−r,r]. So by Lemma 13 and the Cauchy-Schwarz inequality, with C<sub>F</sub> independent of L, r and ϑ (if the supports of the functions ζ<sub>i</sub> are not contained in $`[-\pi L,\pi L]`$, the estimate is trivial, because then $`r\le\frac L2`$ is bounded),
```math
\Big|\int F\,d\mu_L^\vartheta-\int F\,d\nu_L[\vartheta^{(r)}]\Big|\le C_Fe^{-\frac r4} .
```
For fixed r and L → ∞ we have $`\int Fd\nu_L[\vartheta^{(r)}]\to\int Fd\nu_\infty[\vartheta^{(r)}]`$, where $`\nu_\infty[\vartheta^{(r)}]`$ has the density $`Z^{-1}\exp(-\frac1{p+1}\int\vartheta^{(r)}|\varphi|^{p+1})`$ with respect to the Gaussian measure $`g_\infty=\lim g_L`$ on C(ℝ); indeed, this function is bounded and continuous on C(ℝ). So $`\int Fd\mu_L^\vartheta`$ converges for each F ∈ 𝔉. By (7.27) and Kolmogorov's criterion the measures $`\mu_L^\vartheta`$ are tight on C(ℝ); hence they converge weakly to a measure μ<sup>ϑ</sup> (for which (7.27) and (M2) hold, too), and $`|\int Fd\mu^\vartheta-\int Fd\nu_\infty[\vartheta^{(r)}]|\le C_Fe^{-\frac r4}`$ for all r ≥ 1. This holds also for ϑ = 1, and $`\mu^1=\mu`$, because by Lemma 13 with $`q_1=1`$, $`q_2=\theta(\cdot/L)`$, r = L the integrals of F with respect to μ<sub>L</sub> and $`\mu_L^1`$ differ by at most $`C_Fe^{-\frac L4}`$. If $`\vartheta_n\to1`$ locally uniformly, then for each r $`\int Fd\nu_\infty[\vartheta_n^{(r)}]\to\int Fd\nu_\infty[1^{(r)}]`$ by dominated convergence, so $`\limsup_n|\int Fd\mu^{\vartheta_n}-\int Fd\mu|\le2C_Fe^{-\frac r4}`$ for all r. With the tightness we get $`\mu^{\vartheta_n}\to\mu`$ weakly.

*Step 2 (a priori bounds).* The proof of [V3] Lemma 0 does not change if $`|u|^{p-1}u`$ is replaced by $`\vartheta_L|u|^{p-1}u`$ and $`|\varphi|^{p+1}`$ by $`\vartheta_L|\varphi|^{p+1}`$ (note that $`\vartheta_L\in C^1(𝕋_L)`$; the constants there may depend on L and ϑ). So for $`\mu_L^\vartheta`$-almost every φ there is a unique 2πL-periodic solution of the equation with the coefficient ϑ<sub>L</sub>, and $`\mu_L^\vartheta`$ is invariant. Lemma 8 (b) holds with the same proof, with constants that do not depend on L and ϑ, for these periodic solutions and also for all random solutions u of (NLS<sub>ϑ</sub>) on ℝ×ℝ with
```math
\mathrm{Law}(u(t))=\mu^\vartheta\qquad\text{for all }t\inℝ ,\qquad(7.28)
```
because the proof (with 𝖧 = 1) uses only (7.27), (M2) and the equation.

*Claim: if u is a random solution of (NLS<sub>ϑ</sub>) with (7.28), then almost surely u satisfies (0.15) for all T ≥ 1 and δ > 0.* It suffices to consider one T ∈ ℕ and one small δ. By Lemma 8 (b), applied to u(·−T) on [0,2T], for all large dyadic R the bounds (7.3) hold on [−T,T] with probability $`\ge1-CR^{-10}`$; by the Borel-Cantelli lemma this gives the first bound in (0.15). For k ∈ ℤ let $`ℰ_k(\varphi)=\frac1{p+1}\int_k^{k+2}\vartheta|\varphi|^{p+1}dx`$. We have $`\int e^{ℰ_k/2}d\mu^\vartheta\le C`$: for large L let $`q=\vartheta_L(1-\frac12 1_{[k,k+2]})`$; then $`\int e^{ℰ_k/2}d\mu_L^\vartheta`$ is the quotient of the normalising constants of ν<sub>L</sub>[q] and $`\mu_L^\vartheta`$, its inverse is $`\int e^{-ℰ_k/2}d\nu_L[q]\ge\exp(-\frac12\intℰ_kd\nu_L[q])\ge e^{-C}`$ by Jensen's inequality and (7.27); let L → ∞. So as in the proof of (7.9), for large dyadic R, with probability $`\ge1-CR^{-10}`$,
```math
\int_x^{x+1}\vartheta|u(t,y)|^{p+1}dy\le A_1ℒ(x)\qquad(|t|\le T,\ x\inℝ).\qquad(7.29)
```
Suppose that (7.3) and (7.29) hold on [−T,T]. Let $`H=|u(t,x)|>0`$, $`𝔩=ℒ(x)`$, $`d=(H/(2A_0𝔩^{\frac12}))^{2/(1-2\delta)}`$. Then d < 1, and $`|u(t,y)|\ge\frac H2`$ for $`|x-y|\le d`$. By (0.14) $`\vartheta(y)\ge c\,\vartheta(x)`$ for $`|x-y|\le1`$. So $`\vartheta(x)H^{p+1}d\le C𝔩`$, i.e. $`\vartheta(x)H^{p+3+\epsilon_1}\le C𝔩^{2+\frac{\epsilon_1}2}`$ with $`\epsilon_1=\frac{4\delta}{1-2\delta}`$, and
```math
\vartheta(x)|u(t,x)|^{p-1}=\vartheta(x)^{\frac{4+\epsilon_1}{p+3+\epsilon_1}}\big(\vartheta(x)H^{p+3+\epsilon_1}\big)^{\frac{p-1}{p+3+\epsilon_1}}\le C\,\vartheta(x)^{\frac{4+\epsilon_1}{p+3+\epsilon_1}}\,𝔩^{\frac{(2+\epsilon_1/2)(p-1)}{p+3+\epsilon_1}} .
```
Almost surely this holds for one (random) R; then $`𝔩\le C(R)\log(2+|x|)`$. With $`\vartheta(x)\le C_\vartheta\log(2+|x|)^{-\beta}`$ the right side is $`\le A\log(2+|x|)^{e_1}`$, $`e_1=\frac{(2+\epsilon_1/2)(p-1)-(4+\epsilon_1)\beta}{p+3+\epsilon_1}`$. For δ → 0 $`e_1\to\frac{2(p-1)-4\beta}{p+3}`$, and this is < 1 because $`4\beta>p-5`$. So for small $`\delta=\delta(p,\beta)`$ we get the second bound in (0.15) with some $`\kappa=\kappa(p,\beta)\in(0,1)`$.

*Step 3 (uniqueness).* Let 𝒵<sub>ϑ</sub> be the set of all solutions $`u\in C(ℝ\timesℝ)`$ of (NLS<sub>ϑ</sub>) that satisfy (0.15) for all T ≥ 1, δ > 0. *If $`u,v\in𝒵_\vartheta`$ and $`u(t_0)=v(t_0)`$ for some t<sub>0</sub>, then u = v.* As 𝒵<sub>ϑ</sub> is invariant under translations in time and under $`u\mapsto\overline{u(-t,x)}`$, we may assume $`t_0=0`$, and it is enough to show u = v on [0,T], T ≥ 1. We use (a), (b) and (d) in the proof of Proposition 12 with 𝗄 = 1, without noise, damping and control (ζ = 0, Ξ = 0, no ϰ), and with ϑa, ϑb in place of a, b. By (0.15) with $`\delta=\frac\epsilon2`$, (7.13) holds for u and v if X is large, depending also on A (P<sub>M</sub> y is the convolution of y with a function with integral 0). Since ϑ is bounded and Lipschitz continuous, (7.17), (7.18), (7.20) hold for $`w=v-u`$ and $`𝖼\in\{\vartheta a,\vartheta b\}`$ if X is large, depending also on C<sub>ϑ</sub>, and $`w_M=Q_Mw`$, M ∈ 𝒩, satisfies
```math
\partial_tw_M=i\partial_x^2w_M-iQ_M(\vartheta aw+\vartheta b\bar w)=i\partial_x^2w_M-i\vartheta aw_M-i\vartheta b\bar w_M-i[Q_M,\vartheta a]w-i[Q_M,\vartheta b]\bar w .
```
By (0.15) $`2\vartheta|b|\le C\sup_{0\le\theta'\le1}\vartheta|u+\theta'(v-u)|^{p-1}\le CA(\log X)^{1-\kappa}`$ for |x| ≤ X, X ≥ 2. As in (e) the term with ϑa gives 0, and with $`CN_0\le\frac{𝗏}2`$ we get for all M ∈ 𝒩
```math
\tfrac d{dt}s_M^2\le-𝗏q_M^2+CMq_M^2+CA(\log X)^{1-\kappa}s_M^2+s_M\big(\Upsilon M^{-\frac12+\epsilon}𝒮^{\frac12}+CX^{-\frac13}\big),\qquad\tfrac d{dt}𝒮\le CA(\log X)^{1-\kappa}𝒮+X^{-\frac12} .
```
Since $`𝒮(0)=0`$, $`𝒮\le T\exp(CAT(\log X)^{1-\kappa})X^{-\frac12}\le X^{-\frac25}`$ on [0,T] for large X. As in (g) this gives $`|v-u|\le X^{-\frac1{20}}`$ on $`[0,T]\times[-\frac X8,\frac X8]`$, and X → ∞ gives u = v.

*Step 4 (conclusion).* Let $`L_n\to\infty`$ and let u<sub>n</sub> be the periodic solutions in (L2). By Step 2 and Lemma 8 (b) the laws of u<sub>n</sub> are tight, and as in the step "Limits" of the proof of Corollary G' (with $`\vartheta_{L_n}f_p(u_n)`$ in place of $`f_p(u_n)`$; $`\vartheta_{L_n}\to\vartheta`$ locally uniformly) every limit in law is a random solution of (NLS<sub>ϑ</sub>) with (7.28); by Step 2 it is in 𝒵<sub>ϑ</sub> almost surely. Such solutions exist, since by Skorokhod's theorem there are $`\varphi_n\to\varphi`$ with $`\mathrm{Law}(\varphi_n)=\mu^\vartheta_{L_n}`$. 𝒵<sub>ϑ</sub> is a Borel set, and by Step 3 u ↦ u(0) is injective on it. So as in the proofs of (D2) and (I1), with $`\Sigma=\{u(0):u\in𝒵_\vartheta\}`$, we get the Borel maps $`S^\vartheta_t`$ on Σ with $`S^\vartheta_{t+s}=S^\vartheta_tS^\vartheta_s`$, $`\mu^\vartheta(\Sigma)=1`$, the invariance of μ<sup>ϑ</sup>, and $`u(t)=S^\vartheta_tu(0)`$ almost surely for every random solution with (7.28). This proves (L1). (L2) follows as in the step "Convergence" of the proof of Corollary G'.

*(L3).* $`\mu^{\vartheta_n}\to\mu`$ was shown in Step 1. $`u_n=S^{\vartheta_n}\varphi_n`$ is a random solution of (NLS<sub>ϑ<sub>n</sub></sub>) with (7.28) for ϑ<sub>n</sub>. The constants in Lemma 8 (b) do not depend on n; so the laws of u<sub>n</sub> are tight, and since $`\vartheta_n\to1`$ locally uniformly and $`\mu^{\vartheta_n}\to\mu`$, every limit in law is a random invariant solution of (NLS). The last statement follows as in the step "Convergence" of the proof of Corollary G'. □

**Remark (a weaker condition on the coefficient).** *Theorem L' remains true if the first condition in (0.14) is replaced by the following one: there are $`\epsilon_0>0`$ and $`X_n\to\infty`$ with*
```math
\lim_{n\to\infty}\frac1{\log X_n}\,\sup_{|x|\le X_n}\vartheta(x)^{\frac4{p+3}}\log(2+|x|)^{\frac{2(p-1)}{p+3}+\epsilon_0}=0,\qquad(7.30)
```
*and the second bound in (0.15) by $`\vartheta(x)|u(t,x)|^{p-1}\le A\,\vartheta(x)^{\frac4{p+3}}\log(2+|x|)^{\frac{2(p-1)}{p+3}+\epsilon_0}`$ (there is no κ then; in (L3) ϵ<sub>0</sub> and the sequence of the numbers X may be different for each of the coefficients).* If (0.14) holds with $`\beta>\frac{p-5}4`$, then (7.30) holds for every sequence $`X_n\to\infty`$ and small ϵ<sub>0</sub>. *Proof:* the decay of ϑ was used only in the last lines of Step 2 and in Step 3. Since ϑ ≤ 1 and $`\frac{4+\epsilon_1}{p+3+\epsilon_1}\ge\frac4{p+3}`$, the last formula in Step 2 gives the new second bound if δ is small, depending on p, ϵ<sub>0</sub>. In Step 3 take $`X=X_n`$: by (7.30) $`2\vartheta|b|\le\lambda_n\log X_n`$ for $`|x|\le X_n`$, with $`\lambda_n\to0`$ (depending on A); so $`\frac d{dt}𝒮\le(\lambda_n\log X_n+C)𝒮+X_n^{-\frac12}`$, hence $`𝒮\le X_n^{-\frac25}`$ on [0,T] for large n, and n → ∞ gives u = v. Nothing else changes. □

For example ϑ may be equal to 1 on infinitely many intervals $`r_n\le|x|\le r_n^2`$, if $`\vartheta(x)\le(\log|x|)^{-\beta}`$, $`\beta>\frac{p-5}4`$, for $`r_n^4\le|x|\le r_{n+1}^{1/2}`$, $`\log r_1\ge3`$ and $`\log r_{n+1}\ge(\log r_n)^3`$ (take $`X_n=r_{n+1}^{1/2}`$).

---

## S3. What this does and does not settle

* For every p ≥ 2 and every fixed $`\varkappa\in(0,1]`$ the infinite volume limit of (NLS<sup>ϰ</sup>) exists and is unique in law, leaves the Gibbs measure invariant, and is reached with a polynomial rate (Theorem J'). The nonlinearity of (NLS) is neither truncated nor smoothed there; the smoothing operator 𝖠 appears only in the damping and in the noise. The comparison of the torus with the line is uniform for $`L^{-c}\le\varkappa\le1`$. The invariant dynamics on the line is unique in law also if the thermostat acts only outside an arbitrarily large interval and ϱ tends to 0 slowly at infinity, not faster than $`|x|^{-1/(40𝗄)}`$ (Theorem K').
* For every p ≥ 2 we have the limit measure, the invariant flow, uniqueness and convergence in probability (without a rate) for (NLS<sub>ϑ</sub>), where the nonlinearity has a coefficient that is 1 on an arbitrarily large interval and decays at infinity like $`(\log|x|)^{-\beta}`$, β ≥ 0, $`\beta>\frac{p-5}4`$ (Theorem L').
* Not settled: (NLS) itself for p > 6. If the thermostat is switched off (ϰ → 0, or $`\varrho_n\to0`$ locally uniformly) or if the coefficient tends to 1, then, under the conditions in (J3), (K2) and (L3), the invariant solutions of the modified equations converge in law along subsequences to random invariant solutions of (NLS). Whether the limit is unique is open for p > 6; if the invariant dynamics of (NLS) is unique for p, then it is the limit in all three cases.

## S4. New and not new

* *Theorems J' and K'.* The method of generalised couplings with Girsanov's theorem is known (Kulik and Scheutzow, arXiv:1808.06050v1, read: abstract, introduction, Theorem 2.1, Sections 3 and 4.2); invariance of Gibbs measures under Langevin and similar dynamics in finite volume is standard, too. On the circle an equation of the form (NLS<sup>ϰ</sup>), with a trace class operator $`\frac12\sigma^2`$ in place of ϰ𝖠, is equation (2.14) in E. Carlen, J. Froehlich, J. Lebowitz (arXiv:1409.2327v1; Comm. Math. Phys. 342 (2016), 303-332), who study the focusing case: invariance of the Gibbs measure and, for nonlinearities up to the cubic one, exponential convergence to it; see also Carlen, Froehlich, Lebowitz and Wang (arXiv:1712.09588v1) and, with a truncation of the frequencies, Lebowitz, Mounaix and Wang (arXiv:1202.1642v1). For the damped wave equation with space-time white noise on ℝ<sup>2</sup> an invariant dynamics was constructed as a limit in probability of periodic invariant dynamics by T. Oh, L. Tolomeo, Y. Wang, G. Zheng (arXiv:2211.03735v4, Theorem 1.2); they use the finite speed of propagation, which is not available for (NLS<sup>ϰ</sup>). For a stochastic Gross-Pitaevskii equation on the line with a confining potential, parabolic dissipation and space-time white noise see A. de Bouard, A. Debussche, R. Fukuizumi (arXiv:1708.01961v2, Theorems 1 to 3). New, as far as we know: the use for the infinite volume limit of a dispersive equation with data that do not decay, for all powers p ≥ 2; the fact that for the uniqueness of the infinite volume dynamics the thermostat may be switched off in an arbitrarily large interval. In finite volume there are many results on damped and randomly forced equations, also with damping and noise that are localised in space: uniqueness of the invariant measure and exponential mixing (for example arXiv:2506.10318v2 for Schroedinger equations and arXiv:2407.15058v1 for wave equations; in arXiv:2604.05911v1 the damping is localised in space and the noise acts on two Fourier modes only), and uniqueness of the Gibbs measure as invariant measure of damped wave equations with space-time white noise (L. Tolomeo, arXiv:1811.06294v4 in one dimension; arXiv:2310.02190v1 in two dimensions, within a large class of measures); read: abstracts. The question there is a different one: the invariant measures of a well-posed system in finite volume, and not the uniqueness of the dynamics in infinite volume. The other papers on stochastic Schroedinger and Ginzburg-Landau equations on the whole line that we found concern other situations: noise that decays in space, solutions in Sobolev spaces, and questions of mixing (for example arXiv:2609.08935v1 and arXiv:2308.04918v1; read: abstracts and the beginning of the introductions).
* *Theorem L'.* For p = 3 and coefficients χ ≥ 0 that are integrable and smooth enough, a Gibbs measure on the line, a global flow on its support and the invariance are due to F. Cacciafesta and A.-S. de Suzzoni (arXiv:1405.5107v1, Theorem 1; J. Funct. Anal. 269 (2015), 271-324), and before, for the cubic Klein-Gordon equation, to A.-S. de Suzzoni (arXiv:1403.2274v2, Theorem 1.1). Coefficients χ<sub>N</sub> with compact support and $`\chi_N=1`$ on [−N,N], N → ∞, and random weak solutions of the cubic equation as limits, as in the first part of (L3), are in Cacciafesta and de Suzzoni, arXiv:1507.03820v2, Section 2.2 and Theorem 1 (for more general nonlinearities see arXiv:1512.02069v3, (4) and Theorem 1). New, as far as we know: coefficients that are not integrable and decay only like a power of log|x|, for all powers p ≥ 2; the uniqueness among all random solutions with the laws μ<sup>ϑ</sup>; the convergence in probability of the periodic solutions. The method is that of BS; the coupling in Lemma 13 (Langevin equations with the same noise, convexity of the potential) is the argument of BS, Lemma 3.15, for two coefficients instead of two periods.
* Literature search: 29 and 30 December 2026 (arXiv, Crossref, web), partly made in the audits. No paper was found that contains Theorem J', K' or L'.
