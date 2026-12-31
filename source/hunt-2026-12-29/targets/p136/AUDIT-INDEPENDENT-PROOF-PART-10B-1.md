*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of the independent proof (now `INDEPENDENT-PROOF-PART-10B.md` and `INDEPENDENT-PROOF-PART-10B-2.md`), Sections 0, 1, 3.1 to 3.3, 5, 6 and 7. All findings (F1 to F8) are carried out in the published version. sha256 of the original report: 22cfbb80e4fcbe0e54b96f579a7dc77b8f709bac428a94afdbdb8ec6f8cb02e5.*

# Audit of INDEPENDENT-PROOF-PART-10B.md, Sections 0, 1, 3.1 to 3.3, 5, 6, 7

Auditor 1, an AI agent, 31 December 2026.
Object: 72036 bytes, sha256 6c5587a1...5260 (checked on my copy).

## 1. Result

**My part as a whole: VALID WITH MINOR FIXES.** I found no gap and no error in any proof. I re-derived every step of Sections 1 and 3.1 to 3.3 by hand, and I have a second proof of the central step by a different method (Section 4 below). The fixes concern credits and the wording of a few sentences in Sections 0, 5 and 6.

| Statement | Verdict |
|---|---|
| Theorem 1, under (H2) and under (H2′) | VALID |
| 1.0, 1.1, 1.2 | VALID |
| Lemma 1.1 | VALID |
| 1.4, 1.5 | VALID |
| Corollary 5 | VALID |
| Remark in Section 0 (example) | VALID WITH MINOR FIXES (the example is right; title and credit: F2, F6) |
| 3.1: quoted facts, (Φ1), (Φ2), (Φ3), both equations | VALID |
| Lemma 3.1 | VALID |
| 3.3: (H1), (H2), (3.1) | VALID; for KdV given Lemma 4.1 and Theorem 4 (auditor 3) |
| Theorems 2, 3 | VALID as far as 3.1 to 3.3 go; no verdict on Sections 2 and 3.4 (auditor 2) |
| Theorem 4 | the consequence "strictly concave on $`E_3^+`$" in Section 0 is right; no verdict on its proof (auditor 3) |
| Section 5 | VALID WITH MINOR FIXES (F6, F7) |
| Section 6 | VALID WITH MINOR FIXES (F1 to F5) |
| Section 7 | VALID |

Independence: I did not know the text on strict concavity from an earlier audit. I have not read the other proof, the reports of its auditors, or any other report on this text.

## 2. Findings

All are minor. None touches a proof.

**F1. Section 6, "Closest known stability results": earlier results are missing.** The list omits Kuksin's announcement of 2008, the draft of Kappeler and Kuksin, and the averaging theorems for typical data. It also omits that [H] reaches times longer than $`T_0/\varepsilon`$. [HK] itself says, just before Problem 4.18, that stability up to $`\varepsilon^{-1}`$ is known for typical data and smoothing perturbations. Corrected text:

> *Closest known stability results.* For KdV with local Hamiltonian perturbations, Kuksin [Ku08, Theorem 2] (joint work with Kappeler) states that the actions change by $`o(1)`$ up to the time $`\varepsilon^{-1}`$ if $`I_j(u_0)=0`$ for $`j>n`$ and the $`L^2`$ norm of $`u_0`$ is small. An unpublished draft of Kappeler and Kuksin (2009) has rates for compact families of finite-gap data near 0 and splits the increment of the actions into a vector in a resonance space and a remainder (both as reported in [H, Section 1.3]). For smoothing perturbations and typical data, stability up to $`\varepsilon^{-1}`$ follows from the averaging theorems of Huang [Hu13], [Hu15], see [HK, Section 4.6]. Huang [H]: stability of all actions, with rates, up to $`T_0/\varepsilon`$ for KdV when the data are close to a compact family of finite-gap tori, under analytic perturbations; also up to $`S(\varepsilon)/\varepsilon`$ with some $`S(\varepsilon)\to\infty`$ for data that approach the tori as $`\varepsilon\to0`$ [H, Corollary 7.6], and, under additional uniform hypotheses, up to $`\varepsilon^{-1-\alpha}`$ [H, Corollary 6.5]. [Then Kappeler–Montalto and Bambusi–Gérard as now.] Small data: Bernier–Grébert, Yuan–Zhang, Yang–Zeng, quoted in [H, Section 1.3].

Sources to add: [Ku08] S. Kuksin, *Three theorems on perturbed KdV*, in: Hamiltonian Dynamical Systems and Applications (W. Craig, ed.), Springer 2008, 85–92. [Hu13] G. Huang, *An averaging theorem for a perturbed KdV equation*, Nonlinearity 26 (2013), 1599–1621, arXiv:1301.1585. [Hu15] G. Huang, *On longtime dynamics of perturbed KdV equations*, J. Dyn. Control Syst. 21 (2015), 379–400, arXiv:1310.5462. I know the content of these three only from [H] and [HK] (of [Ku08] I saw the abstract).

**F2. Section 0 (Remark) and Section 6 ("Due to others"): the finite-dimensional background of the Remark and of (H2′) is not credited.** The example of the Remark is Nekhoroshev's classical one: $`h=I_1^2-I_2^2`$ with a drift of order one in the time $`\varepsilon^{-1}`$ on $`I_1=I_2`$ [BN, Appendix B.1, item 2]. The idea behind (H2′), that only directions tied to integer vectors matter, is also known there [BN, Appendix B.1, item 3]. The limit curves of the actions are in [B, Section 1.4]. Text to add to "Due to others":

> The example in the remark of Section 0 is Nekhoroshev's $`h=I_1^2-I_2^2`$. That only directions tied to integer vectors matter, as in (H2′), is known in finite dimension: Morbidelli and Guzzo for $`I_1^2-\alpha I_2^2`$, Niederman for the class of "Diophantine Morse" functions (both as reported in [BN, Appendix B.1]). Curves of actions that move only along the resonances of their own frequency are described, for finite dimension, in [B, Section 1.4].

Sources: [BN] A. Bounemoura, L. Niederman, *Generic Nekhoroshev theory without small divisors*, arXiv:0912.3725v2 (8 November 2010), Ann. Inst. Fourier 62 (2012), 277–324. [B] P. Bernard, *Hamiltonian Systems: Stability and Instability Theory*, arXiv:0807.1596v1 (10 July 2008), Encyclopedia of Mathematical Physics (2006), 631–636.

**F3. Section 6: "[H] (preprint of December 2026 ...)" is inaccurate.** Version 1 is of 25 October 2026 and already contains Theorem A.1, Proposition A.4 (the Hessian formula) and Corollary A.6. Versions 2 and 3 are of 12 November and 17 December. As priority is discussed there, the first date matters. Corrected text: "(preprint, first version of 25 October 2026, which already contains both statements; I found (4.6) independently, the priority is his)".

**F4. Section 6, "New": "Theorem 4 for potentials with infinitely many open gaps" claims slightly too much.** Strict concavity with a bound was known on an open dense subset of $`\ell^2_+`$ [KMol, Theorem 1.3] and in an $`\ell^2`$ neighbourhood of every compact set of finite-gap actions [H, Corollary A.6]. Both sets contain actions with infinitely many open gaps. New is the statement for *all* actions of $`H^1`$ potentials. Corrected text: "Theorem 4 for the actions of all potentials in $`H^1`$, with the inequality (4.12)".

**F5. Section 0, "Idea", and Section 6: "energy conservation (H3)" is misleading.** (H3) says that $`-g`$ is the derivative of a function $`F`$ along the rotations. It is not the conservation of the total energy, which is never used; $`\omega`$ need not even be a gradient. Corrected text in Section 0: "together with the Hamiltonian character (H3) of the perturbation". In Section 6:

> That a Hamiltonian perturbation moves the actions essentially only along resonances, and that convexity excludes such a drift, is the classical idea of Nekhoroshev's theorem in finite dimension. There the second step uses the conservation of the energy. Here it is replaced by 1.4: at almost every time each resonance that is present is kept to first order.

**F6. Title of the Remark in Section 0 ("convexity cannot be dropped"), and Section 5, "Not settled" 5 ("some convexity is needed").** The example shows that injectivity of $`A(I)`$ is not enough. It does not show that convexity is needed, because (H2′) admits indefinite $`A`$ (example in 3(a) below). The Remark should also say that (H2′) fails there; otherwise a reader may think that it contradicts Theorem 1. Corrected title: "Remark (injectivity of $`A(I)`$ is not enough)". Add: "(H2′) fails too: where $`I_1=I_2`$, $`k=(1,1,0,\dots)\in M(I)`$ and $`\langle A(I)k,k\rangle=0`$." In Section 5: "... by the remark in Section 0 some condition of the type (H2′) is needed".

**F7. Section 5, "Settled" 5: correct, but the range should be named in the terms of [HK].** They speak of times of order $`\varepsilon^{-p}`$, $`p\ge1`$, and call $`\varepsilon^{-2}`$ "a much harder question". Add: "(the case $`p=1`$ in the terminology of [HK, Section 4.6]; the perturbation is that of the Example in [HK, Section 4.1], where $`f`$ is analytic in $`u`$)".

**F8. Trivial points.**
- The text is not self-contained: $`h_s`$, $`R^\xi_t`$, system (1), (H1) to (H3) and Claims A to C are only in "the question". A public version must state them and drop the header line and the references to "the question".
- 3.1: for complex valued functions the gradient must be taken with the bilinear form, $`dF(u)[v]=\frac1\ell\int\nabla F\,v\,dx`$, not with the sesquilinear $`\langle\cdot,\cdot\rangle`$ of 2.1. The computations use the right one.
- $`s'\ge0`$ is not used in Section 1. It is used in the Remark, to get (H1).
- The quadratic form (3.1) was used for long time stability before: [BG, (2.6) and Section 3.1]. This could be said in Section 6.
- [GKT] is article 57 of Selecta Math. 31 (2025), no. 3.

## 3. The delicate points

**(a) Theorem 1, (H2′), the example.**
- *Ball.* For $`s>s'`$ the set $`\{|z|_s\le R\}`$ is rotation invariant. It is compact in $`h_{s'}`$: the tails are at most $`N^{-2(s-s')}R^2`$, and it is closed under coordinatewise convergence. (H1) to (H3) are literally the same, so the statement with a ball is contained word by word.
- *(H2′) is implied by (H2) and is strictly weaker.* Let $`B=\{z_n=0\ (n\ge3),\ |z_1|^2+|z_2|^2\le R^2\}`$ and $`\omega=(I_1,-2I_2,I_3,\dots)`$. (H2) fails for $`h=(\sqrt2,1,0,\dots)`$, since $`h_1^2-2h_2^2=0`$. (H2′) holds. If $`I_1,I_2>0`$, the first two coordinates of $`M(I)`$ lie on one line spanned by an integer vector, so $`h=c(k_1,k_2,0,\dots)`$, and $`k_1^2-2k_2^2\ne0`$ for integers not both 0. If $`I_1=0`$ or $`I_2=0`$, $`h`$ has one free component and the form is $`c^2`$ or $`-2c^2`$.
- *Remark: the example is right.* $`w'=-i(I_1-I_2)w-i\varepsilon(I_1+I_2)`$, $`g_1=g_2=2\mathrm{Re}(-i\bar w)=-2\,\mathrm{Im}\,w`$, and $`\frac d{dr}F(R^\xi_rz)=2(\xi_1+\xi_2)\,\mathrm{Im}\,w(r)=-\sum\xi_ng_n`$, so (H3) has the right sign. On the invariant set $`I_1'=2\varepsilon I_1`$.

**(b) 1.0 and 1.1: right.** The coordinates separate the points of the compact set $`B`$, so the norm topology on $`B`$ is that of coordinatewise convergence. This gives the joint continuity of $`(\theta,z)\mapsto\theta\cdot z`$ and the continuity of solutions in $`h_{s'}`$. $`g:B\to E`$ is continuous by Cauchy–Schwarz. The negation, the shortening of the interval, $`C_g>0`$ and $`a_j\ge\delta/C_g`$ are right. $`J^j`$ is constant beyond $`a_j`$, so it stays Lipschitz with values in $`K`$. Arzelà–Ascoli applies because $`K`$ is compact in $`E`$. $`|J(a)-J(0)|_E\ge\delta`$ follows from uniform convergence and equicontinuity.

**(c) 1.2: complete.** $`\rho_N`$ is a countable sum of measurable functions, bounded by $`C_g`$. Almost every $`\tau`$ is a Lebesgue point of the countably many $`\rho_N`$. The upper limit of the difference is at most $`2\rho_N(\tau)`$, and $`\rho_N(\tau)\to0`$, since $`\sum w_n|h_n(\tau)|\le C_g`$. This is the standard proof that a weighted $`\ell^1`$ space has the Radon–Nikodym property; reflexivity is not needed. Step 3 of my second proof gives the same result independently.

**(d) Lemma 1.1: right.**
- $`[r\xi]\in T^\infty`$ is defined coordinatewise for every real sequence $`\xi`$, also of infinite support, and is continuous in $`r`$.
- (1.3) is checked on characters and extended by density. (1.4) says that $`𝒯`$ is the set of all $`\theta`$ on which the characters $`\chi_k`$, $`k\in M`$, are 1; the argument by translation of $`m`$ and supports is complete.
- (1.5): $`(r,\theta)\mapsto G(([r\xi]+\theta)\cdot z)`$ is continuous on a compact set, so Fubini applies. (H3) is used for $`\xi\in E^*`$ with infinite support, as it is assumed.
- (iii): functionals of norm at most 1 that converge pointwise converge uniformly on the compact set $`\{\varphi_z:z\in B\}`$.
- (iv): for each fixed $`n`$ only $`\omega_n(I(y^j(t)))\to\omega_n^\circ`$ uniformly on $`[0,L]`$ is used. So the growth of $`\omega_n`$ in $`n`$ is harmless. Convergence in $`B`$ follows from compactness, and the rotation invariance of $`B`$ keeps the comparison points in $`B`$.
- (v): $`r_c`$ depends on $`c`$ and $`L`$ only, and the order $`j\to\infty`$, $`r\to0`$, $`c\to0`$, $`L\to\infty`$ is right.

**(e) 1.4 and 1.5, the heart: right.** $`\varphi_k`$ is differentiable where $`J`$ is, by the chain rule for $`\Omega\in C^1`$. The exceptional set is the null set of 1.2 together with the isolated zeros of $`\varphi_k`$ for the countably many $`k\inℤ^{(\infty)}`$. It is fixed before $`\tau_0`$ is chosen. $`A(J)h\in E^*`$ is continuous on $`E`$, so it vanishes on the closed span of $`M`$, also when $`h`$ is an infinite combination of resonances; here the boundedness of $`A(I):E\to E^*`$ is essential, and it is assumed in (H1). I looked for hidden hypotheses. None of the following is used: small divisors, non-degeneracy of $`\omega`$, symmetry of $`A`$, $`\omega`$ being a gradient, conservation of the total energy, differentiability of $`F`$ or $`X`$.

**(f) Corollary 5: right.** The numbers $`\varepsilon_k`$ may be made strictly decreasing to 0; then $`T_*\to\infty`$, $`\delta_*\to0`$, and both depend only on the data of the theorem.

**(g) 3.1: the quoted facts are in the cited papers with these normalisations, signs and spaces.**
- *KdV.* [KMMT, Theorem 2.2]: (i) $`\{z_n,z_{-n}\}=\int_0^1\nabla z_n\,\partial_x\nabla z_{-n}\,dx=i`$, (ii) $`H_0^s\to\ell^{s+1/2,2}_0`$ bianalytic for $`s\ge-1`$, (iii) $`H^{kdv}`$ is a function of the actions; (2.6) for $`I_n`$; $`\dot z_n=i\omega_nz_n`$ in the Introduction.
- *BO.* [GK, Theorem 1, Propositions 5.1 and 8.1, Corollaries 3.1 and 7.1, (3.13)] and [GKT, Theorem 1.1] agree, including $`\{\zeta_n,\overline{\zeta_k}\}=-i\delta_{nk}`$, the frequencies and $`s>-\frac12`$.
- *(Φ1) to (Φ3).* I recomputed both signs. KdV: $`d\Phi_k[\partial_x\nabla I_n]=\{z_{-k},z_nz_{-n}\}=-i\delta_{kn}z_{-n}`$. BO: $`d\zeta_k[\partial_x\nabla I_n]=-\{\zeta_k,\zeta_n\overline{\zeta_n}\}=i\delta_{kn}\zeta_n`$. For BO I also checked (Φ2) and (Φ3) numerically (Section 5 below).
- *Note.* [KMol], after Theorem 1.1, prints $`\dot z_n=-i\omega_nz_n`$ with the same bracket. The sign of [KMMT], used in the text, is the right one. The proof would not change with the other sign ($`F\to-F`$).

**(h) Lemma 3.1 and 3.3: right.** $`\partial_x(f(x,u))\in H_0^1`$ and $`d\Phi(u):H_0^1\to h_{3/2}`$ depend continuously on $`u\in H_0^2`$, so $`X:B\to h_{3/2}\subset h_{1/2}`$ is continuous. $`u(r)`$ is $`C^1`$ in $`H_0^2`$ by (Φ1) with $`m=2`$, and its derivative is identified by the injectivity of $`d\Phi`$ on $`H_0^0`$. The sign and the factor 2 in $`g_n=dI_n(u)[\partial_x f]`$ are right. For $`\xi\in E^*`$ the approximation by $`\xi^N`$ has the common bound $`|\xi|_{E^*}\max_B|g|_E`$. In 3.3, given Lemma 4.1, $`\Omega=dH`$ is analytic from a neighbourhood of $`E_3^+`$ in $`E_3`$ to $`E_3^*`$. For BO, $`|\Omega_n(I)|\le2n\sum|I_k|`$, and (3.1) follows from $`\min(n,k)=\#\{j:j\le n,\ j\le k\}`$ with absolute convergence for $`h\in E_1`$.

**(i) Sections 5 to 7.**
- *Too strong:* only the sentences in F4 and F6. The list "Not settled" is honest and complete.
- *Problem 4.18:* the quotation is exact. The claim is justified with the restriction that the text states (perturbations $`\varepsilon\partial_xf(x,u)`$, times $`T_0/\varepsilon`$); see F7. It does not contradict [HK, Problem 4.12], where solutions that do not follow the averaged equation are expected: that is about general, not only Hamiltonian, perturbations.
- *Credits:* fair in tone, but incomplete (F1, F2) and with one wrong date (F3). The statements on [KK] (Corollary 1.2, Remark 5, (1.14)), [KMMT] ((1.8) and the sentence "... is still open"), [KMol, Theorem 1.3], [KMo], [BG] and [H] are correct.
- *Section 7:* all titles, volumes, pages, versions and dates agree with arXiv and Crossref.

## 4. Second derivation of the central step (1.2 to 1.5)

The text averages over short pieces of the orbit near one time $`\tau_0`$. I use instead the limit of whole orbits as measures on $`B`$. After 1.1 we have $`J^j\to J`$ uniformly in $`E`$ and $`a_j\to a>0`$. Fix $`0<a'<a`$ and take $`j`$ so large that $`a_j>a'`$.

1. *Limit measures.* Let $`\mu_j`$ be the image of the normalised Lebesgue measure of $`[0,a']`$ under $`\tau\mapsto(\tau,z^j(\tau/\varepsilon_j))\in[0,a']\times B`$. This space is compact and metrizable. So a subsequence converges weakly to a probability measure $`\mu=\frac1{a'}d\tau\,\mu_\tau(dz)`$ with probability measures $`\mu_\tau`$ on $`B`$. As $`\int|I(z)-J(\tau)|_E\,d\mu=\lim\frac1{a'}\int_0^{a'}|J^j-J|_E\,d\tau=0`$, for almost every $`\tau`$ the measure $`\mu_\tau`$ is carried by $`\{z\in B:I(z)=J(\tau)\}`$.

2. *Invariance.* Let $`𝒯_\tau=\{\theta\in T^\infty:\chi_k(\theta)=1\ \forall k\in M(J(\tau))\}`$. For a monomial $`\varphi(z)=\prod_{n\le N}z_n^{p_n}\bar z_n^{q_n}`$ and $`k=p-q`$, (1) gives
```math
\varepsilon_j\frac d{d\tau}\varphi(z^j(\tau/\varepsilon_j))=-i\,k\cdot\omega(J^j(\tau))\,\varphi(z^j(\tau/\varepsilon_j))+O(\varepsilon_j).
```
Multiply by $`\psi\in C_c^1(0,a')`$, integrate by parts and let $`j\to\infty`$. Only finitely many $`\omega_n`$ occur, and they are continuous on $`K`$. The result is $`\int\psi(\tau)\,k\cdot\omega(J(\tau))\int_B\varphi\,d\mu_\tau\,d\tau=0`$. So for almost every $`\tau`$, at once for all of the countably many $`\varphi`$, $`\int\varphi\,d\mu_\tau=0`$ if $`k\notin M(J(\tau))`$. Since $`\varphi(\theta\cdot z)=e^{-ik\cdot\theta}\varphi(z)`$, we get $`\int\varphi(\theta\cdot z)\,d\mu_\tau=\int\varphi\,d\mu_\tau`$ for $`\theta\in𝒯_\tau`$. The monomials span a dense subspace of $`C(B)`$ (Stone–Weierstrass). So $`\mu_\tau`$ is invariant under $`𝒯_\tau`$.

3. *Derivative of $`J`$.* By (1.1), $`\langle\xi,J(\tau)-J(\tau')\rangle=\int_{\tau'}^\tau\int_B\langle\xi,g\rangle\,d\mu_\sigma\,d\sigma`$ for $`\xi\in E^*`$. So $`J(\tau)-J(\tau')=\int_{\tau'}^\tau\big(\int_Bg\,d\mu_\sigma\big)d\sigma`$, a Bochner integral in the separable space $`E`$. By Lebesgue's theorem for such integrals $`J`$ is differentiable almost everywhere in the norm of $`E`$, and $`J'(\tau)=\int_Bg\,d\mu_\tau`$.

4. *$`J'`$ lies in the closed span of the resonances.* Let $`\xi\in E^*`$ vanish on $`M(J(\tau))`$. Then $`[r\xi]\in𝒯_\tau`$ for all $`r`$. Integrate (H3) with respect to $`\mu_\tau`$. By invariance the left side is 0 and the right side is $`-\int\langle\xi,g\rangle\,d\mu_\tau=-\langle\xi,J'(\tau)\rangle`$. By Hahn–Banach $`J'(\tau)`$ is in the closed span of $`M(J(\tau))`$.

5. *End.* $`\varphi_k=k\cdot\omega(J)`$ has the derivative $`\langle A(J)J',k\rangle`$ where $`J`$ is differentiable, and this is 0 at every zero of $`\varphi_k`$ that is not isolated. There are countably many $`k`$. So for almost every $`\tau`$, $`A(J)J'\in E^*`$ vanishes on $`M(J)`$, hence on $`J'`$: $`\langle A(J)J',J'\rangle=0`$. If $`J_n(\tau)=0`$, then $`\mu_\tau`$ is carried by $`\{z_n=0\}`$, where $`g_n=0`$, so $`J_n'(\tau)=0`$. (H2′) gives $`J'=0`$ almost everywhere on $`(0,a')`$, for every $`a'<a`$. So $`J(a)=J(0)`$, which contradicts (1.2). ∎

This proof needs neither the comparison with the linear flow (iv), nor the uniformity (iii), nor an order of limits. It confirms Theorem 1 independently of the most delicate part of the text.

## 5. Attempts to break the statements

*On paper.* A limit velocity that is an infinite combination of resonances, resonances present only on a Cantor set of times, unbounded $`\omega_n`$, vanishing actions, and $`A`$ that is not symmetric: all are covered by the proof. A drift at speed $`\varepsilon`$ through higher and higher modes is excluded by the compactness of $`B`$.

*Numerically* (floating point, not proof). Supremum of $`|I(t)-I(0)|_{\ell^1}`$ for $`t\le1/\varepsilon`$ over 3000 to 5700 initial data, two modes:

| Model | $`\varepsilon=0.04`$ | 0.01 | 0.0025 | 0.000625 |
|---|---|---|---|---|
| $`\omega=(I_1,I_2)`$, $`F=2\mathrm{Re}(z_1\bar z_2)`$: (H2) holds | 0.235 | 0.190 | 0.107 | 0.065 |
| $`\omega=(I_1,-2I_2)`$, $`F=2\mathrm{Re}(z_1z_2)`$: (H2) fails, (H2′) holds | 0.662 | 0.402 | 0.192 | 0.066 |
| $`\omega=(I_1+5I_2,\,I_2-5I_1)`$, not a gradient, $`F=2\mathrm{Re}(z_1z_2)`$: (H2) holds | 0.590 | 0.270 | 0.096 | 0.046 |
| double resonance $`\omega=(J_1+5J_2,\,J_2-5J_1)`$, $`J_n=I_n-\frac12`$, not a gradient, four harmonics in $`F`$: (H2) holds | 1.328 | 0.756 | 0.430 | 0.252 |
| $`\omega=(I_1,-I_2)`$, $`F=2\mathrm{Re}(z_1z_2)`$: (H2′) fails | 1.565 | 1.565 | 1.565 | 1.566 |
| $`\omega=(I_1+5I_2,\,-I_2-5I_1)`$, $`F=2\mathrm{Re}(z_1z_2)`$: (H2′) fails | 1.565 | 1.565 | 1.565 | 1.566 |

This is what Theorem 1 and the Remark predict. In the example of the Remark $`I_1(T_0/\varepsilon)/I_1(0)=e^{2T_0}`$ to 10 digits.

*BO signs.* With a truncated Lax operator (70 modes): $`|\zeta_n|^2=\gamma_n`$ to $`5\cdot10^{-15}`$, $`d\zeta_k[\partial_x\nabla\gamma_n]=i\delta_{kn}\zeta_n`$ to $`2\cdot10^{-9}`$, and $`d\zeta_n[ℋ\partial_x^2u-\partial_x(u^2)]=i\omega_n\zeta_n`$ to $`2\cdot10^{-8}`$.

## 6. Literature search (31 December 2026)

**Result: I found no earlier theorem of the kind of Theorem 1, 2 or 3.** The closest results are those named in Section 6 of the text and in F1 and F2.

What I searched:
- arXiv API, 39 queries: perturbed KdV with actions, averaging or Nekhoroshev; Benjamin–Ono with perturbation or Nekhoroshev; Nekhoroshev in infinite dimension; averaging with resonances and convexity; KdV Hamiltonian with concave or convex; Toda with Nekhoroshev; Bounemoura with stability; steepness with rational subspaces; and similar.
- OpenAlex: the papers that cite Huang–Kuksin 2014, Kuksin 2008, [KMMT], [KK], [Hu13], [Hu15], [KMo] and Bernier–Grébert. The list for [BG] was refused (error 429).
- 14 web searches, among them "stability of actions of perturbed KdV for all initial data", "Problem of Huang and Kuksin", "strict concavity of the KdV Hamiltonian", "limit curves in Nekhoroshev theory", and large data for the defocusing Schrödinger equation.

Seen, without such a theorem: Bounemoura (J. Differential Equations 2010, finite dimension, quasi-convex, finitely differentiable), Henrici–Kappeler (arXiv:0812.4912, Toda), Bambusi–Maiocchi–Turri (Nonlinearity 32 (2019), Schrödinger equation, data of large probability), Kunze–Stuart (arXiv:1111.4306), Yu–Li (arXiv:2512.16299). [H] does not mention Problem 4.18.

## 7. Limits of this audit

- I read Sections 2, 3.4 and 4 (3.4 twice) and saw no error, but I give no verdict on them.
- Not opened: Kuksin 2008 (abstract only), the draft of Kappeler and Kuksin, [Hu13], [Hu15], Niederman 2007, Morbidelli–Guzzo 1996, and Kappeler–Möhr–Topalov 2005, from which [KMMT] quotes its Theorem 2.2.
- The changes proposed in F1 to F8 do not touch any proof, so Sections 1 and 3.1 to 3.3 need no new audit after them.

The programs `test_models.py`, `test_nongradient.py`, `test_rank2.py`, `test_bo_birkhoff.py` and their outputs are in the folder `checks/part-10B-second-audit-1`.
