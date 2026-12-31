*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `RESULT-LARGER-P.md` (Theorems F', H' and I', Corollary G', what Section 0 says about them, and Sections 8 and 9). F1 to F7 and the optional suggestion O2 are carried out in the published version. For F5 the author uses other words: the class of Bourgain's uniqueness theorem is described there after Section 1.4 of `papers/p165-gibbs-dynamics-nls-line.pdf`. O1, a shorter proof of Lemma 10, is not carried out; it is in Section 4 A of this report. The programs of the numerical tests in Section 5 are not published. sha256 of the original report: 0b73a64f6a43740cd88cb6c957367e327ab39a683dedf8f81a97014e329baa8c.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# Audit C of `RESULT-LARGER-P.md`: Theorems F', H' and I', Corollary G', and Sections 8 and 9

30 December 2026. I did not look for reports of other readers.

**Object.** `RESULT-LARGER-P.md` in the audited version of 30 December 2026, 134217 bytes, sha256 `9c41fb13977625038d81feb8b017ad96c8aa211b4b3eb53dfdc5a7cc21269151` (checked). [V3] = version 3 of `RESULT.md`, sha256 `7397016b26e1e7fc9e8ab693957ef1badc1cfbd5f824e7c7ccc9500f0c93c022` (checked). BS = arXiv:2505.22478v2.

**My part.** Section 7: (M1) to (M4), Lemmas 8, 9, 10, Theorem F', Corollary G', Theorems H' and I', and the two remarks there; the remarks in Section 0 that belong to them; Sections 8 and 9; the literature.

**Taken as given.** Theorem B' (Sections 3 to 6), Proposition 1, Theorems A', C', D', E', the facts (V0) to (V6) from [V3], BS Theorem 1.3 and Proposition 3.12. I checked that they are used with their hypotheses and that (V0) to (V6) and (Q3) are quoted faithfully. If the proof of Theorem B' had a gap for some $`p\in(5,6]`$, then for this $`p`$ the proofs of Lemma 9, Theorem F', Corollary G'(b) and the last statements of (H1) and (I3) would be incomplete too. For $`p\le5`$ Theorem F' does not need the hard part of Theorem B', because (G1) alone gives (Y2) with a small $`\tau`$. Lemmas 8 and 10, (H2), (H3), (I1), (I2) do not use Theorem B'.

---

## 1. Result

The mathematics of my part is correct. I re-derived every step and found no gap. No formula, hypothesis or constant has to be changed. There are seven small corrections, all in the explanatory text of Sections 0, 8 and 9. The first one concerns the claim of novelty: Bourgain's survey of 2002 contains a sentence which, as printed, announces uniqueness for all $`p\ge3`$; the text should say why this is a misprint.

| Item | Verdict |
|---|---|
| (M1) | VALID |
| (M2) | VALID |
| (M3) | VALID |
| (M4) | VALID |
| Lemma 8 (a), (b) | VALID |
| Lemma 9 | VALID |
| Theorem F', also with densities in L^q(mu), and "exactly one law" | VALID |
| Remark (distributional solutions) | VALID |
| Corollary G' (a) | VALID |
| Corollary G' (b) | VALID |
| Remark (criterion of Theorem C' without rate) | VALID |
| Lemma 10 | VALID |
| Theorem H' (H1) | VALID |
| Theorem H' (H2) | VALID |
| Theorem H' (H3) | VALID |
| Theorem I' (I1) | VALID |
| Theorem I' (I2) | VALID |
| Theorem I' (I3) | VALID |
| Remarks in Section 0 on F', G', H', I' | VALID WITH MINOR FIXES (F2, F3, F4) |
| Section 8 | VALID WITH MINOR FIXES (F3, F4) |
| Section 9 and the literature | VALID WITH MINOR FIXES (F1, F5, F6, F7) |
| **My part as a whole** | **VALID WITH MINOR FIXES** |

---

## 2. Findings

### F1. The survey of 2002 is not mentioned (Section 9, item (4))

*What is wrong.* J. Bourgain, Proc. Natl. Acad. Sci. USA 99 (2002), 15262-15268, Section 11, Problems, (iii), treats the same equation, (11.21): $`iu_t+u_{xx}-\rho u-u|u|^{p-2}=0`$, and prints: "For p ≥ 4 in Eq. 11.21, existence of a unique invariant dynamics in the limit for L → ∞ may be shown." His $`p`$ is our $`p+1`$. Read literally, this announces a unique limit dynamics for all our $`p\ge3`$, also for $`p>6`$, where the object says that uniqueness is open. The object claims novelty for $`p>3`$ and does not mention the sentence.

*Why it is a misprint for $`p\le4`$.* The abstract of the paper of 2000 says "If p≤ 4, uniqueness and continuous dependence on the initial data may be shown." BS, Section 1.1, reproduce the argument: one needs $`\frac{p-1}2\le1`$ in our notation, and footnote 2 says "In [Bou00], the condition is stated as p ≤ 4". Cacciafesta and de Suzzoni, arXiv:1512.02069v3, Remark 1.2, also attribute uniqueness to that paper "in the case of a cubic non linearity". (That the survey has a misprint is already noted in the problem sheet of P165 in this collection; I checked it with these sources.)

*Seriousness.* Minor for the mathematics. But it touches the claim of novelty, so I would fix it first: a reader who knows the survey will ask about it.

*Corrected text*, to be inserted after "(his $`p`$ is our $`p+1`$)":

```
(see also BS, Section 1.1 and footnote 2). In his survey, Proc. Natl. Acad. Sci. USA 99 (2002), 15262-15268, Section 11, Problem (iii), the corresponding sentence is printed as "For $p\ge4$ in Eq. 11.21, existence of a unique invariant dynamics in the limit for $L\to\infty$ may be shown", for the same equation. We read this as a misprint for $p\le4$, which is the condition in the abstract of the paper of 2000 and in the description of its proof in BS; so we do not count it as an announcement of uniqueness for powers above the cubic one.
```

### F2. "Only the uniqueness of the limit N → ∞ is open" (Section 0, after Theorem I')

*What is wrong.* "For $`p>6`$ only the uniqueness of the limit $`N\to\infty`$ is open." can be read as a reduction of the whole problem to this one question. That is not proved. Even if $`S^{(N)}\varphi`$ converged as $`N\to\infty`$, it would not follow that $`u_L`$ converges, or that the invariant dynamics is unique.

*Seriousness.* Minor (wording, but stronger than what is proved in one reading).

*Corrected text:*

```
For $p>6$ limits for $N\to\infty$ exist along subsequences and are random invariant solutions, by (I3); for this regularisation only their uniqueness is open. (Convergence of $S^{(N)}\varphi$ for $N\to\infty$ would not by itself imply the convergence of $u_L$ or the uniqueness of the invariant dynamics.)
```

### F3. A diagonal argument is omitted (Section 0, after Theorem H'; Section 8, fourth bullet)

*What is wrong.* (0.8) gives, for each fixed $`M`$, a set $`J_M`$ of density 0. The text concludes that $`𝒢_R/\log R\to\infty`$ outside *one* set of density 0. This is true, but needs one more step.

*Seriousness.* Minor (omitted step, statement correct).

*Corrected text*, after "outside a set of numbers $`j`$ of density 0":

```
(let $J_M$ be the set in (0.8) for $M\in\mathbb N$; these sets increase with $M$ and have density 0; choose $n_1<n_2<\dots$ with $\#(J_M\cap[1,n])\le n/M$ for all $n\ge n_M$ and take $\bigcup_M(J_M\cap[n_M,n_{M+1}))$ as the exceptional set)
```

*Proof that it works.* For $`n_M\le n<n_{M+1}`$ the part of the exceptional set in $`[1,n]`$ is contained in $`J_M\cap[1,n]`$, so it has at most $`n/M`$ elements. If $`j\in[n_M,n_{M+1})`$ is not exceptional, then $`j\notin J_M`$, that is, $`𝒢_{2^j}>M\log2^j`$.

### F4. The kind of convergence without a rate (Section 0, after Theorem F'; Section 8, first bullet)

*What is wrong.* "This removes the rate in the coupling (0.1)" and "couplings without a rate and regularised Hamiltonian flows lead to the same limit" do not say that almost sure convergence is replaced by convergence in probability. Corollary G' itself states this correctly.

*Seriousness.* Minor (wording).

*Corrected text:*

```
Section 0: This removes the rate in the coupling (0.1) (the convergence is then in probability instead of almost sure), and it applies to other approximations:
Section 8: ... lead to the same limit, in the sense of convergence in probability (Corollary G').
```

### F5. What is new for 3 < p ≤ 6, and what is known about Bourgain's class (Section 9, item (4))

*What is wrong.* (i) "New, as far as we know: the uniqueness for 3 < p ≤ 6" stands under "New in this file", but for $`3<p\le\frac{21}4`$ uniqueness in an explicit class is already Theorem D of [V3]. (ii) "we could not see in which class": there is an open second-hand description. Dodson, Soffer and Spencer, arXiv:2003.08849v2, Section 1.1, write that Bourgain "proves that weak limits of solutions as L goes to infinity converge to a unique distributional solution in C(H^s), for s < 1/2, which depends continuously on initial data in compact space time regions." (They do not mention the restriction on the power.)

*Seriousness.* Minor (attribution).

*Corrected text:*

```
... and we could not see in which class (Dodson, Soffer and Spencer, arXiv:2003.08849v2, Section 1.1, describe the result as convergence "to a unique distributional solution in $C(H^s)$, for $s<\frac12$, which depends continuously on initial data in compact space time regions", without mentioning the restriction on the power; Cacciafesta and de Suzzoni, arXiv:1512.02069v3, Remark 1.2, attribute uniqueness to it for the cubic equation) ...
New, as far as we know: the uniqueness for $\frac{21}4<p\le6$ (for $3<p\le\frac{21}4$ uniqueness in an explicit class is Theorem D of [V3]); for all $1<p\le6$, that uniqueness needs no condition on the solution except its laws at fixed times; ...
```

### F6. Missing references (Section 9, items (4), (5), (6))

*What is wrong.* Nothing false is said, but related work is not named. In particular the object does not mention Forlano, Killip, Visan at all.

*Seriousness.* Minor (attribution).

*Corrected text:*

```
(5), at the end: Another standard way to ergodicity is the spectral gap of the associated Markov process; for the real-valued measure with quartic potential see Forlano, Killip, Visan, arXiv:2401.04292v1, Lemma 2.10 and Corollary 2.11 (mixing under translations).
(6), at the end: That the infinite-volume limit is easier for regularised flows is known. Forlano, Killip, Visan, arXiv:2401.04292v1, Theorem 5.2 and Propositions 5.5 and 5.6, prove convergence, uniqueness and invariance for the regularised flows $H_\kappa$ of the mKdV equation; there the regularisation is removed afterwards by commuting flows (Section 6), which are not available for (NLS$_N$). Related: global existence for the cubic equation on $\mathbb R$ with a regularised nonlinearity and smooth bounded data (Dodson, Soffer, Spencer, arXiv:2003.08849v2, Theorem 2); existence, uniqueness and approximation by finite boxes for the cubic lattice equation, with data that include Gibbs data on $\mathbb Z$ (Vuoksenmaa, arXiv:2303.06325v1, Theorems 2.6 and 7.3).
(4), after "see also BS, Section 1.2": and, for the plane, Barashkov, Laarne, arXiv:2211.16111v5, with a weaker result for the Schroedinger equation.
```

(Of the last paper I read only the abstract.)

### F7. The statement on the literature search is out of date (Section 9, second bullet)

*Seriousness.* Minor.

*Corrected text*, to be added:

```
A further search on 30 December 2026 (arXiv API; public API of hexagonmath.org; zbMATH Open, including the works that cite Bourgain's paper of 2000; GitHub) found nothing for $p>5$ on the line with Gibbs data and nothing on uniqueness of the invariant dynamics.
```

### Two optional suggestions (no correction needed)

* **O1.** Steps (b) and (c) of Lemma 10 can be merged into one application of Proposition 1; then the second scale $`r`$ disappears. See derivation A in Section 4.
* **O2.** The idea of Theorem F' has precedents that could be named: Lanford, Proc. ICM Vancouver 1974, 377-381 (invariance of a Gibbs state gives a priori bounds for almost every initial point, these bounds give uniqueness, the approximations converge in measure), and Ambrosio, Figalli, arXiv:0803.1359v1, Definition 1.1 and Theorem 1.2 (uniqueness of flows whose laws at fixed times have densities bounded in $`L^r`$ of a Gaussian measure; the same kind of assumption as in the second part of Theorem F'; the method is different, and (NLS) does not satisfy the hypotheses on the vector field there).

---

## 3. The proofs, line by line

**(M1).** For $`L<\infty`$ this is BS (1.13) (all $`p>1`$, $`R\ge10`$, $`\lambda\ge1`$, supremum over $`L\ge10`$). For $`L=\infty`$ the set is open in $`C(ℝ)`$, so $`\mu(G)\le\liminf_L\mu_L(G)`$. With $`r=10`$ we get $`\mu_L(|\varphi(x)|>a)\le C\exp(-ca^{(p+3)/2})`$, so the $`s`$-th moment is at most $`(Cs^{2/(p+3)})^s\le(Cs^{1/2})^s`$, because $`p>1`$.

**(M2).** Under $`g_L`$ the real and imaginary parts of $`\int\zeta\varphi`$ are centred Gaussian variables with variance at most $`\frac CL\sum_n|\hat\zeta(n)|^2/(1+n^2)\le C\sigma^2`$. The Brascamp-Lieb inequality applies to the Galerkin measures, whose density with respect to the Gaussian measure is $`e^{-(\text{convex, even})}`$; then the Galerkin parameter tends to infinity and Fatou's lemma is used. Nothing depends on $`L`$. For $`L=\infty`$ use lower semicontinuity under weak limits.

**(M3).** The expectation of $`\int_{|y|>L^\eta}(1+|y|)^{-4}(|\varphi_L|+|\varphi|)dy`$ is $`O(L^{-3\eta})`$, summable over $`L=2^j`$. The kernels of $`P_{\le K}`$ and $`\partial_xP_{\le K}`$ decay faster than $`(1+|y|)^{-4}`$, so $`Q(\varphi_L)\to Q(\varphi)`$ almost surely. $`\chi`$ has bounded support, so for large $`L`$ it is a function on $`𝕋_L`$. Fatou gives (V1) for $`\mu`$.

**(M4).** $`\mu`$ is translation invariant as a weak limit. $`𝖵(v)-\frac12\int|v|^2`$ is convex, so two solutions of the stochastic equation with the same noise approach each other like $`e^{-t}`$, $`P_tF`$ has the Lipschitz constant $`e^{-t}\lambda`$, and $`\mathrm{Var}(F)=2\int_0^\infty\int|\nabla P_tF|^2\le\lambda^2`$. The supports of $`\zeta_i(\cdot-k\ell)`$, $`1\le k\le n`$, lie in an interval of length at most $`n\ell<2\pi L`$ and are disjoint, also modulo $`2\pi L`$. So $`|\nabla S_nF|^2\le C/n`$, with $`C`$ independent of $`M`$ and $`L`$. The limits $`M\to\infty`$ and $`L\to\infty`$ are limits of expectations of bounded continuous functions. For a fixed finite family of test functions the $`C_c^\infty`$ functions of the values are dense in $`L^2`$ of the generated $`\sigma`$-algebra, and the families are directed; so the functions $`F`$ are dense in $`L^2(\mu)`$. (M4) is used only for the indicator function of a set that is exactly invariant; so the hypothesis "for all $`\varphi`$" is satisfied.

**Lemma 8.**
* *Is (0.6) at every fixed time enough? Yes.* The equation expresses $`\partial_t\partial_x^mv_j(t,\cdot)`$ by $`u(t)`$ at the same time $`t`$, and $`𝔼\|f\|_{L^r(B)}^r=\int_B𝔼|f(t,x)|^rdtdx`$. So only laws at single times enter; joint laws are never needed.
* *Step 1.* $`\sigma=C2^{(m-\frac12)j}`$ is correct for the integral and for the sum in (M2), for $`m\le3`$ and all $`j\ge0`$. The density enters through $`𝔼\Phi(u(t))\le K(\int\Phi^{q'}d\mu_L)^{1/q'}`$, which replaces $`r`$ by $`rq'`$ in the constants. The Morrey interpolation has an absolute constant for $`r\ge3`$; I checked both cases (radius below and above 1). The ratio of the bounds for gradient and function is $`Cr^{(p-1)/2}2^{2j}`$, and its power $`\frac2r`$ is $`\le C2^{\delta j/2}`$ for $`r\ge8/\delta`$. After interpolation the sum over $`j`$ is $`\sum2^{-\delta j/2}`$. With $`r=30\log(R+|x_0|)`$ the exceptional probabilities are summable over all boxes.
* *Step 2.* With $`h=|t-t'|^{1/2}`$ both errors are at most $`Cℒ^{1/2}|t-t'|^{\frac14-\frac\delta2}`$, and $`\frac14-\frac\delta2\ge\frac15`$. $`ℒ(x-z)\leℒ(x)(1+|z|)`$ and $`\int|\kappa_N|(1+|z|)^p\le C`$ for $`N\ge1`$ give the bound with $`𝖧_N`$.
* *Step 3.* At most $`T2^kR+1`$ times, each with probability at most $`K(C(2^kR)^{-cC'})^{1/q'}`$; $`C'`$ depends on $`p,q`$. Between grid points the change is at most $`C\log(2^kR)^p(2^kR)^{-1/5}`$.
* *Step 4.* $`\min(a+b,c)\le a+b^{1/5}c^{4/5}`$ is true, and the exponent is $`\le\frac12`$ exactly for $`p\ge1`$.
* *Uniformity.* All constants come from (M1), (M2) and the kernel bound. They do not depend on $`L`$ or $`N`$. The same proof covers $`L=\infty`$, $`N<\infty`$, as Theorem I' needs.

**Lemma 9.** I read Sections 3 to 6 again only for the question where the law or the period enters.
* The law of $`u`$ enters only in Lemma 2, for one time at a time. (G1), (G2) come from Lemma 8(a). For fixed time, index and set of cells the event is $`\{u(t)\in G\}`$ with $`\mu(G)\le2^{n_{\max}}\exp(-\frac{\beta_1}4A_0\Lambda)`$ by (M3), so its probability is at most $`K\mu(G)^{1/q'}`$. The numbers of admissible sets and of times are bounded by a power of $`R`$ that does not depend on $`A_0`$; so the factor $`\frac1{q'}`$ in the exponent is absorbed by a larger $`A_0=A_0(p,T,q,K)`$.
* The step from the grid of times to all times uses only (G2) and the decay of the kernels. Stationarity in time and joint laws are not used.
* The period occurs only in the remark that an interval is shorter than a period (Section 3). On the line it is not needed, because (M3) is a statement on the line.
* $`\delta`$ and $`\kappa`$ are fixed in Lemma 7 by exponents, before $`A_0`$ is chosen. So $`\kappa`$ is the same as in Theorem B'.
* For $`1<p<5`$ only (G1) is used.

**Theorem F'.** Lemmas 8(a) and 9 for $`u(\cdot-T)`$ on $`[0,2T]`$ and Borel-Cantelli give (X1), and (Y2) with $`\tau=1`$; so $`u\in𝒮`$ almost surely and $`u=r^{-1}(u(0))`$, where $`r^{-1}`$ is the Borel map from the proof of (D2). In the second version $`q`$ and $`K`$ may depend on $`T`$; this is allowed, because $`T`$ is fixed before $`R_1`$. If (0.6) holds, then $`\mathrm{Law}(u)`$ is the image of $`\mu`$ under $`r^{-1}`$; so there is at most one such law, and Theorem A' gives one. The claim "exactly one law on $`C(ℝ\timesℝ)`$" is correct.

**Remark (distributional solutions).** $`v_j(t,x)=\langle u(t),\eta_j(x-\cdot)\rangle`$ is jointly continuous by the Banach-Steinhaus theorem, so the set of $`(t,\omega)`$ for which $`\sum_jv_j(t)`$ converges locally uniformly (then automatically to $`u(t)`$) is measurable, and for every fixed $`t`$ it has probability 1. Fubini's theorem gives $`\bar u`$, and $`\bar u\in L^r_{loc}`$ by (7.4) and (M1). The weak derivatives of $`v_j`$ and $`\partial_xv_j`$ are in $`L^r(B)`$ with the same moment bounds, so Morrey's inequality can be used. The limit is $`u(t)`$ for *every* $`t`$, because $`\psi_{j_0}*u(t)\to u(t)`$ in $`𝒟'`$ for every $`t`$.

**Corollary G' (a).** $`v=e^{-it}u`$ solves $`i\partial_tv=𝖧_N\nabla𝖥(v)`$: the term $`-(1-𝖧_N)u`$ and the $`+v`$ from the phase combine to $`𝖧_Nv`$. Modes outside $`ℱ`$ are constant in $`v`$. The constant mode needs no special treatment: the term $`\frac12|v|^2`$ is part of $`𝖥`$. Modes with $`𝗁(n/N)=0`$ inside $`ℱ`$ do no harm. The vector field is $`C^1`$ because $`p>1`$. $`\frac{dh}{dt}=0`$, because $`\int\nabla h\,\overline{𝖧_N\nabla h}`$ is real; $`h\ge\frac12\|v_{ℱ}\|^2`$ gives global existence. The divergence is the trace of an antisymmetric times a symmetric map, so it is 0. Under $`g_L`$ the two components are independent, and the conditional density under $`\mu_L`$ is proportional to $`e^{-h}`$, with the correct normalisation of $`g_L`$. $`\mu_L`$ is invariant under the constant phase $`e^{it}`$. $`N=\infty`$ is (V0).

**Corollary G' (b).** *Tightness:* Lemma 8(b), uniform in $`L_n\ge10`$ and $`N_n`$. *Limits:* $`\theta_n\to\theta`$ in $`L^1`$ together with the second derivative, uniform first moments of $`u_n`$ and $`f_p(u_n)`$ from (M1), locally uniform convergence for the main term. *Convergence:* two subsequences have a joint limit $`(u,\tilde u,\varphi^*)`$ with $`u(0)=\tilde u(0)=\varphi^*`$, and Theorem F' gives $`u=\tilde u`$; so $`(u_n)`$ is Cauchy in probability. The limit is identified by the joint law with $`\varphi`$. $`\mathrm{Law}(\varphi)=\mu`$ follows from $`\varphi_n\to\varphi`$.

**Remark without rate.** $`\{𝒢>\frac\gamma4\log R_j\}`$ is open, so its probability does not increase in the limit. $`u_L`$ is stationary, so $`t_0\in\tauℤ`$ is allowed. The proof of (D1) needs only a sequence $`R_j\to\infty`$. All this is correct.

**Lemma 10.** *Order of the constants:* $`m=m(p)`$; then $`A_0=CA`$; then $`C_*`$ and $`R_0`$ of Proposition 1; then $`c_2=c_2(p,A)`$; then "large", which depends on $`p,A,K`$. Nothing depends on the number of scales that are used.
* (a) $`2+\frac2{1-2\delta_p}<4.01`$ and $`\frac{0.7}{4.01}=0.1746>\frac16`$; the logarithms are absorbed.
* (b) $`|x_0|\le2R^2`$ and $`|x|\le R^2`$ give $`|x_0+x|\le3R^2\le(2R)^2=X`$. $`D_1(R)\le D_1(2R)`$ makes the set in $`G`$ larger and the cost smaller, so $`𝒢_R(u^0)\le𝒢_{2R}(u)`$. $`\big||v|^{p-1}-|u|^{p-1}\big|\le1`$ holds for $`p\le2`$ and for $`p>2`$. $`X^{-\gamma/13}\ge R^{-\gamma/6}`$ for large $`X`$.
* (c) $`r\approx X^{c_1}`$, $`r^2\le\frac X4`$ since $`2c_1<1`$; $`16pAc_2\log X\le\frac\gamma4\log r`$ if $`c_2\le\gamma c_1/(128pA)`$; $`\|w^0(t_1)\|_\sigma^2\le Cr^{-1}`$.
* (d) The good scales are used in decreasing order. $`T_*(X_i)\ge\min(\tau,c_2\sum_{k=i+1}^n(j_k\log4)^{-\beta})`$ for every $`n`$, and the sum diverges.
* *Why nothing is needed about $`𝒢_R(v)`$:* up to the time $`T_*(X)`$ the function $`v`$ differs from $`u`$ by at most $`(\log X)^{-p}`$, and then the functionals differ by at most $`4p`$. After $`T_*(X)`$ only the trivial bound (7.6) is used, for a time $`c_2(\log X)^{-\beta}`$.
* The lemma itself allows $`\beta=1`$. It needs only $`\sum_{j\in J}j^{-\beta}=\infty`$.

**(H1).** From (0.7), $`|u|^{p-1}+|v|^{p-1}\le2A^{p-1}\log(2+|x|)^2`$, so $`\beta=1`$. (Y2) for $`u`$ puts all large $`j`$ into $`J^1`$, and $`\sum\frac1j=\infty`$. About $`v`$ only (X1) and (0.7) are used. For $`p\le5`$ (0.7) follows from (X1), because $`\frac12\le\frac2{p-1}`$. $`S_t\varphi`$ itself satisfies the conditions, by (G1) for random invariant solutions and $`\frac2{p+3}\le\frac2{p-1}`$.

**(H2).** *First part:* correct; random invariant solutions exist for all $`p>1`$, so $`\Psi`$ really gives a flow. *Second part:*
* Splitting inequality: the projection of a path to $`[-R^2,R^2]`$ does not lower $`G_R`$ and does not increase the cost; each new jump costs at most $`\kappa_0\log(1+2R^2)\le3\kappa_0\log R`$. If there are $`n\ge5M/\gamma`$ parts and $`𝒢_R>\frac\gamma4\log R`$ on each of them, then $`𝒢_R>1.1M\log R`$ on the whole interval.
* All $`t_0,\tau,M`$ at once: countably many rational intervals and $`M\inℕ`$, then property (i). The null set does not depend on $`t_0,\tau,M`$.
* $`ℬ`$ is a countable union of closed sets, $`𝒱`$ is Borel, $`v\mapsto v(0)`$ is injective on $`𝒱`$ by Lemma 10; so $`𝒜`$ and $`\Phi`$ are Borel (Lusin-Souslin).
* $`𝒜`$ is *exactly* invariant under translations: $`j+1\in J^K(v)`$ implies $`j\in J^{K+1}(v^0)`$ for large $`j`$. So (M4) applies and $`\mu(𝒜)\in\{0,1\}`$.
* $`\Psi`$ is built from $`\Phi`$ by iteration, for negative times with complex conjugation. It does not depend on the solution.
* $`\frac{2(p-1)}{p+3}\le1+\beta_p`$, with equality for $`p\ge5`$.

**(H3).** *Direction of semicontinuity:* $`\{𝒢_R\le M\log R\}`$ is closed, so $`ℙ(u\in F)\ge\limsup_kℙ(u_{L_k}\in F)`$. This is the direction that is needed: lower bounds for the probability pass to the limit. Then $`𝔼Y_n\ge\frac{\epsilon_0}2`$, $`ℙ(Y_n\ge\frac{\epsilon_0}4)\ge\frac{\epsilon_0}4`$, and the reverse Fatou lemma gives infinitely many such $`n`$ with positive probability. For these $`n`$ the partial sum is at least $`\frac{\epsilon_0}4n^{1-\beta_p}\to\infty`$. Here $`\beta_p<1`$ is needed.

**Theorem I'.**
* *(7.9)*: (V1) and (M3) with $`K=1`$ on a grid of times, and the last bound of (7.3) between the grid points.
* *(7.10)*: $`\theta(x)\le(1+|x-y|)^{10}\theta(y)`$; linear terms $`\le CN^2f`$; $`\int_{I_k}V\le CN^{-(1-𝖺)}(1+|k|)ℒ(x)^{𝖺}`$ by Hoelder, because $`|I_k|=\frac1N\le1`$; summation over $`k`$ gives $`C(N\log R)^{𝖺}`$. The region $`|x|>R`$ contributes $`CN^2R^{-4}`$. $`f`$ is bounded and measurable, so Gronwall's inequality can be used. The polynomial bound in the definition of a solution makes all convolutions with $`\kappa_N`$ finite.
* *(I2)*: $`N^2\le C(\log L_i)^{2b}`$ and $`(N\log R_i)^{𝖺}\le C(\log L_i)^{𝖺(1+b)}`$; $`2b<1`$, and $`𝖺(1+b)<1`$ is equivalent to $`b<\frac2{p-1}`$. So the exponential factor is at most $`L_i^{\eta/4}`$ for large $`L`$, uniformly in the stated range of $`N`$. The limit does not depend on the starting value $`L`$, because $`L_i=2^iL`$ are tails of one sequence. Time reflection is allowed because $`𝗁`$ is real and even.
* *(I1)*: $`𝒵`$ is Borel and invariant under time translation; for fixed $`N`$, $`\exp(C(N^2+(N\log R)^{𝖺}))R^{-4}\to0`$ since $`𝖺<1`$. There is no circular argument between (I1) and (I2): $`u^{(N)}`$ is constructed first and is then identified with $`S^{(N)}\varphi`$.
* *(I3)*: a diagonal choice of $`L_n`$, then "Tightness" and "Limits" from Corollary G'(b), which do not use $`p\le6`$; then (H2).

**Section 8, heuristics.** I recomputed the numbers: $`2+\sqrt{17}=6.1231`$ from $`p^2-4p-13=0`$; $`3+\frac23\sqrt{33}=6.8297`$ from $`3p^2-18p-17=0`$; $`6.0166`$ as the first zero in the table of Lemma 7; $`E^{6.5}`$ against $`E^6`$ for $`p=7`$; $`D\ll E^{1/11}`$; $`e^{-C\Lambda/E}`$. They are correct, and the text marks the discussion clearly as heuristic.

---

## 4. Second derivations of the critical steps

I regard Lemma 10 as the most critical step, because (H1), (H2) and (H3) rest on it, and Lemma 8(a) as the second one, because Theorem F' rests on it.

### A. Lemma 10 with one application of Proposition 1 per scale

Let $`j\in J^K(u)`$ be large, $`R=2^{j-1}`$, $`X=4^j=(2R)^2`$, $`t_1=T_*(X)`$, $`c_2=\frac\gamma{3200pA}`$, $`t'=\min(\tau,t_1+c_2(\log X)^{-\beta})`$ and $`I_+=[0,t']`$. Let $`|x_0|\le\frac X2=2R^2\le R^3`$.

*Claim:* $`|w(t,x_0)|\le R^{-\gamma/6}`$ for $`t\in I_+`$. For large $`R`$ this is at most $`(\log\frac X2)^{-p}`$, so
```math
T_*(\tfrac X2)\ge\min\big(\tau,T_*(X)+c_2(\log X)^{-\beta}\big).
```

*Proof.* As in (b), $`𝒢_R(u^0;I_+)\le𝒢_{2R}(u;[0,\tau])\le\frac\gamma4\log(2R)+K`$. For $`v^0`$ use property (ii):
```math
𝒢_R(v^0;I_+)\le𝒢_R(v^0;[0,t_1])+𝒢_R(v^0;[t_1,t']).
```
On $`[0,t_1]`$ we have $`|w|\le(\log X)^{-p}`$ for $`|x|\le X`$, so the first term is at most $`\frac\gamma4\log(2R)+K+4p`$. The second term is at most $`4p\,c_2(\log X)^{-\beta}A(\log(2+X))^{1+\beta}\le16pAc_2\log X=\frac\gamma{100}\log(2R)`$, because $`|x_0+x|\le3R^2\le X`$ for $`|x|\le R^2`$. Proposition 1 on $`I_+`$ with $`w^0(0)=0`$ gives
```math
\sup_{I_+}\|P_{\le R}w^0\|_\sigma^2\le(\log R)^3\exp\big(C_*+(\tfrac\gamma4+\tfrac\gamma{200})\log(2R)+K+2p\big)R^{-\gamma+7\delta_p}\le R^{-0.73\gamma},
```
since $`-1+0.007+0.25+0.005=-0.738`$. With $`|P_{>R}w^0|\le CR^{-\frac12+\delta_p}(\log R)^{\frac12}`$ on $`[-1,1]`$ we get $`\int_{-1}^1|w^0|^2\le R^{-0.7\gamma}`$, and the last part of (a) gives the claim. $`\square`$

*End.* $`X_i\le\frac14X_{i+1}\le\frac12X_{i+1}`$ and $`T_*`$ is nonincreasing, so $`T_*(X_i)\ge\min(\tau,c_2\sum_{k=i+1}^n(j_k\log4)^{-\beta})`$ for all $`n`$. The sum diverges, so $`T_*(X_i)=\tau`$ for all $`i`$. Then the claim gives $`|w|\le(\frac12X_i^{1/2})^{-\gamma/6}`$ on $`[0,\tau]\times[-\frac{X_i}2,\frac{X_i}2]`$, and $`w=0`$. $`\square`$

This proves Lemma 10 completely, again without any assumption on $`𝒢_R(v)`$, and without the second scale $`r`$.

### B. Lemma 8(a), first two bounds, with a grid of times instead of Morrey's inequality

For $`g\in C^1`$ on an interval $`I`$ of length 1: $`\sup_I|g|^r\le\|g\|_r^r+r\|g\|_r^{r-1}\|g'\|_r`$. So if the $`r`$-th moments of $`g(x)`$ and $`g'(x)`$ are at most $`a^r`$ and $`b^r`$ for each fixed $`x`$, then
```math
(𝔼\sup_I|g|^r)^{1/r}\le a(1+rb/a)^{1/r}.
```
Apply this at a fixed time $`t`$, with the moment bounds of Step 1 (the bound for $`\partial_t\partial_x^2v_j`$ needs (M2) with four derivatives, which holds in the same way). The norms of the suprema over $`x`$ are at most
* $`Cr^{\frac12}2^{-\frac j2+\frac jr}`$ for $`v_j(t)`$ and $`Cr^{\frac12}2^{\frac j2+\frac jr}`$ for $`\partial_xv_j(t)`$,
* $`Cr^{\frac p2}2^{\frac{3j}2+\frac jr}`$ for $`\partial_tv_j(t)`$ and $`Cr^{\frac p2}2^{\frac{5j}2+\frac jr}`$ for $`\partial_t\partial_xv_j(t)`$.

Take grid times with distance $`2^{-10j}r^{-p}`$; there are at most $`1+2^{10j}r^p`$ of them in a unit interval. The maximum over the grid costs the factor $`C2^{10j/r}`$. Between two grid times the change is at most the integral of $`\sup_x|\partial_tv_j(s)|`$ over one step; by Minkowski's inequality its norm, including the maximum over the grid, is at most $`C2^{-7j}`$, and $`C2^{-6j}`$ for $`\partial_xv_j`$. For $`r\ge22/\delta`$ we have $`\frac{11}r\le\frac\delta2`$ and obtain exactly the bounds of the object,
```math
(𝔼\sup_B|v_j|^r)^{1/r}\le Cr^{\frac12}2^{-(1-\delta)\frac j2},\qquad(𝔼\sup_B|\partial_xv_j|^r)^{1/r}\le Cr^{\frac12}2^{(1+\delta)\frac j2}.
```
The rest of the proof is unchanged. Every expectation here is taken at one fixed time, so (0.6), or the bound for the densities, at each fixed time is enough.

### C. (M4) by mixing

$`\mu`$ is the law of the stationary Markov process that belongs to the ground state of $`-\frac12\Delta+\frac12|z|^2+\frac1{p+1}|z|^{p+1}`$ on $`ℝ^2`$, because the trace formula for $`\mu_L`$ converges to it as $`L\to\infty`$. This operator has compact resolvent and a simple lowest eigenvalue. So for $`F`$ and $`G`$ that depend on $`\varphi`$ on two half-lines at distance $`d`$ we have $`|\mathrm{Cov}(F,G)|\le e^{-cd}\|F\|_2\|G\|_2`$, where $`c>0`$ is the spectral gap. So $`\mu`$ is mixing under translations, and therefore ergodic.

---

## 5. Attempts to break the statements

* $`p\to1+`$: all exponents scale with $`\gamma=p-1`$, and the smallness of $`\delta_p`$ and $`\kappa_0`$ is relative to $`\gamma`$. No contradiction.
* $`\beta=1`$ with sparse good scales: then the sum can converge and Lemma 10 says nothing. The text does not claim more.
* Constant and plane-wave solutions: $`𝒢_R`$ is bounded, uniqueness holds, consistent.
* Non-uniqueness of Tychonoff type: such solutions grow faster than (X1) or (0.7) allow. The hypotheses of (D1) and (H1) exclude them.
* Symmetries: conjugation with time reversal, constant phases and translations map random invariant solutions to random invariant solutions. So by uniqueness they commute with $`S_t`$; no contradiction arises.
* Zeros of $`𝗁`$: such modes of $`u`$ rotate with $`e^{it}`$. This is compatible with invariance and disappears as $`N\to\infty`$.
* $`1<p\le5`$: the results agree with the direct argument by Gronwall's inequality.

**Numerics (not a proof).**
* The functional (0.3), computed exactly by dynamic programming on a grid for 750 random fields with $`p\in\{1.5,3,5.5,7\}`$ and four values of the exponent $`C_\sharp`$: no violation of $`𝒢_R(u^0)\le𝒢_{2R}(u)`$ for $`|x_0|\le2R^2`$, of the reduction to paths in $`[-R^2,R^2]`$, of (i), (ii), or of the splitting inequality in (H2).
* (NLS<sub>N</sub>) with $`p=5.7`$ and 11 active modes: divergence $`-8.4\cdot10^{-9}`$, while the absolute values of its terms sum to $`1.0\cdot10^2`$; $`h=49.6298279213`$ at $`t=0`$ and $`49.6298279176`$ at $`t=1`$.
* Exact arithmetic: all exponents in Lemmas 8 and 10, in derivation A, in (H2) and in (I2).
* The author's three programs (`check_exponents.py`, `check_identities.py` and `lemma6_check.py` in the folder `checks`) run, and `check_exponents.py` gives the table and the value 6.01664 of the text.

---

## 6. Literature

**What the object says about other papers is correct.** F1, F5 and F6 concern omissions and the description of what is new. In detail:
* Bourgain, [Comm. Math. Phys. 210 (2000), 605-620](https://doi.org/10.1007/s002200050792): not openly available. I read only the abstract on the publisher's page. The quotation in Section 9 is literal, and his $`p`$ is our $`p+1`$.
* Cacciafesta, de Suzzoni, [arXiv:1512.02069v3](https://arxiv.org/abs/1512.02069v3) (12 February 2019): Theorem 1 (values in $`C(ℝ,𝒟')`$, $`V\in C^2`$, so $`p\ge3`$ for powers), Remark 1.1 "(possibly) not unique", Remark 1.2: quoted correctly.
* BS, [arXiv:2505.22478v2](https://arxiv.org/abs/2505.22478v2) (22 December 2026): Theorem 1.1 ($`3\le p\le5`$), Remark 1.2, Theorem 1.3, Section 1.2, Proposition 3.12, Lemma 3.9, Proposition 5.4 (all $`p\ge3`$): used correctly. On $`p>5`$ they write "At present, we know of neither a proof nor an obstruction beyond this threshold."
* Forlano, Killip, Visan, [arXiv:2401.04292v1](https://arxiv.org/abs/2401.04292v1) (9 January 2024): not mentioned in the object or in [V3]; see F6.

**Other papers that I cite**, each read at the place cited:
* Bourgain, Proc. Natl. Acad. Sci. USA 99 (2002), 15262-15268, [open at PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC137704/)
* Dodson, Soffer, Spencer, [arXiv:2003.08849v2](https://arxiv.org/abs/2003.08849v2) (4 May 2020)
* Vuoksenmaa, [arXiv:2303.06325v1](https://arxiv.org/abs/2303.06325v1) (11 March 2023)
* Ambrosio, Figalli, [arXiv:0803.1359v1](https://arxiv.org/abs/0803.1359v1) (10 March 2008)
* Lanford, Proc. ICM Vancouver 1974, 377-381, [open copy](https://people.math.harvard.edu/~knill/history/lanford/papers/LanfordVancouver.pdf)
* Barashkov, Laarne, [arXiv:2211.16111v5](https://arxiv.org/abs/2211.16111v5) (13 January 2026), abstract only

**Search for newer results, up to 30 December 2026.** I found no result for $`p>5`$ on the line with Gibbs data, and none on uniqueness of the invariant dynamics of (NLS), in
* the arXiv API (many queries, the last at about 17:00 UTC),
* the public API of hexagonmath.org,
* zbMATH Open (among others the 34 works listed there as citing Bourgain's paper of 2000),
* GitHub (only the formalisation of BS for $`3\le p\le5`$, `bbringmann/NLSInfiniteVolume`, commit b7735c1697, 22 December 2026; I did not rebuild it).

---

## 7. What I did not check, and procedure

* The proof of Theorem B' and the proofs of Proposition 1 and Theorems A', C', D', E' were not audited by me. I read them only as far as Lemma 9 and the other uses require.
* The body of Bourgain's paper of 2000 could not be read.
* Besides the object and [V3] I used one other file of this collection, the problem sheet of P165 (for F1).
* OpenAlex could not be used (too many requests).
