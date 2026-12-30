*Written by an independent AI agent (Grok Bot using Grok Build) about the text in `RESULT.md` of this folder (the published file has an additional heading). This report covers Sections 1 and 5 to 9; for the rest see `AUDIT-1.md`. The programs are in `checks/audit-2`. No human has checked the proof or this report.*

# Audit of `RESULT.md`, Sections 1 and 5–9 (referee B)

Object: version 1, sha256 `ea2064f7…8502f`. Date: 30 December 2026. Theorem 3 (Sections 2–4) is the other referee's part; I use it as stated.

## 1. Verdict

**My part as a whole: VALID WITH MINOR FIXES.**

I re-derived every statement of Sections 1, 5, 6 and 7 twice and found no mathematical error. Given Theorem 3, the existence, closeness, frequency and probability statements of Theorem 1 and Corollary 1 are proved; only the word "invariant" in (iv) needs a sentence (F6). Theorem 2 is proved as stated and does not use Theorem 3. No constant is used before it is chosen, and none depends on the volume, the step or the site. The fixes concern Sections 0, 8 and 9 (one remark without a complete proof, attribution, credit, wording) and that sentence.

| Item | Verdict |
|---|---|
| Theorem 1 (given Theorem 3) | VALID WITH MINOR FIXES (F6: one sentence on (iv)) |
| Corollary 1 (given Theorem 3) | VALID WITH MINOR FIXES (F6, through (iv)) |
| Theorem 2 | VALID |
| 5.1 Coordinates | VALID |
| Lemma 7 | VALID |
| 5.3 First exclusion of parameters | VALID |
| Lemma 8 | VALID |
| Lemma 9 | VALID |
| 5.5 Hypotheses (H1)–(H3) of Theorem 3 | VALID |
| 5.6 Non-resonance | VALID |
| 5.7 Torus in the original variables | VALID |
| 6.1–6.2 Infinite volume | VALID WITH MINOR FIXES (F6) |
| 6.3 All small amplitudes | VALID |
| 7 Proof of Theorem 2 | VALID |
| 8 What is settled | VALID WITH MINOR FIXES (F1, F2, F3, F7, F8) |
| 9 New / due to others | VALID WITH MINOR FIXES (F2, F4) |

## 2. Findings

None of them puts a theorem in doubt. F1–F4 should be corrected; F5–F8 need one sentence each; F9 is optional.

### F1. Section 8, "Quantifiers": the statement for almost every \(a\in[1,2]^J\)

*What is wrong.* (i) \(I_j=a_jw_j^{-M}\) violates \(I_j\le1\) at the sites with \(w_j=1\). (ii) The boxes, the integers \(n_l\) and the whole iteration depend on \(a\); joint measurability is asserted, not proved, and needs a fixed rule for \(n_l\). (iii) \(A_0\) depends on \(a\) as well.

*Seriousness.* Minor, but this remark is the note's answer to Bourgain's word "abundance" (2006), so it should be a statement with a proof. **The repair is complete:**

> **Corollary 2.** Let \(P\in\mathcal P\), \(M>d/r\), \(c_2\) as in Corollary 1, and let \(a\) be uniformly distributed on \([1,2]^J\) (product measure). There is \(C\) such that for almost every \(v\) and almost every \(a\) there is \(A_0(v,a)>0\) with the following property: for every \(A\in(0,A_0(v,a))\) the system of Corollary 1 has an invariant torus with (i), (iv), (v), rationally independent frequencies and \(\sup_{j,\theta}\bigl||z_j|^2/(Aa_jw_j^{-M})-1\bigr|\le CA^{c_2}\).
>
> *Proof.* \(I^a_j=\frac12a_jw_j^{-M}\le1\) satisfies (1.2) with constants independent of \(a\). In 5.6 let \(n_l\) be the smallest \(n\) with \(|l|\le2^{m_n}\), \(2^{-m_n}\le\min_{\operatorname{supp}l}\tau_j\) and \(4\cdot2^{-m_n}\le\varepsilon2^{-i(l)}\), where \(i(l)\ge1\) is a fixed enumeration of \(\mathbb Z^J_{\rm fin}\setminus\{0\}\). Fix \(N\). \((\tau_j)_{j\in\Lambda_N}\) is a Borel function of \(a\) with countably many values. Where it is constant, the boxes of all generations are fixed and the coefficients of \(H_*\) are continuous in \(a\); all further objects (normal form, coefficients of \(H_n\), quasi-norms, the sets \(G_n\), \(\omega^{(n)}\), limits) arise by countably many algebraic operations, limits and comparisons. So \(\{(a,v):v|_N\in\mathcal G_N(a)\}\) and its limsup are Borel sets, and for every \(a\) the complement of the limsup has \(v\)-probability at most \(C\varepsilon^{1/100}\). Use this for \(P_{2A_i}\) and \(\varepsilon=(2A_i)^r\), \(A_i=i^{-q}\). By Borel–Cantelli for every \(a\), and Fubini, almost every \((a,v)\) lies in all but finitely many good sets. As \(2A_iI^a_j=A_ia_jw_j^{-M}\), conclude as in 6.3. ∎

### F2. Sections 8 ("Settled") and 9: wrong attribution of the format

*Place.* "The format of Theorem 1 is that of the theorem of Fröhlich, Spencer and Wayne as quoted by Bourgain: for a prescribed sequence \(I_j\) …".

*What is wrong.* Bourgain says neither "prescribed sequence" nor "probability close to one". 2004, p. 243: "the construction of tori of full dimension for (3.24) with ε = 0". 2006, p. 184: "For a typical realization of the {V_j}, there is an 'abundance' of invariant tori of full dimension". The format is in Yuan, arXiv:1212.4559v1, Theorem 1 (\(\mathrm{Prob}(\Omega(I^0))\) arbitrarily close to one for given \(I^0\)), and in Pöschel 1990, Section 3.

*Seriousness.* Minor (a false attribution at the place where the claim "settled" is justified). *Corrected text:* "The format of Theorem 1 is that of the theorem of Fröhlich, Spencer and Wayne as stated by Yuan (arXiv:1212.4559v1, Theorem 1) and of Pöschel (1990, Section 3). Bourgain's wording is less specific (…quotations…); Corollaries 1 and 2 correspond to it."

### F3. Sections 0 and 8: "exactly this class"

Bourgain writes only "i.i.d. variables"; he fixes no law. The note proves the case of uniform laws, and of densities bounded above and below on \([0,1]\). *Seriousness:* minor overstatement. *Corrected text:* "for this class (ε = 0, …), with \(V_j\) i.i.d. uniform on \([0,1]\) (more general laws: Section 8)".

### F4. Section 9: references and credit

* "H. Tong and Y. Li" must be "Z. Tong and Y. Li" (Zhicheng Tong, Yong Li).
* The theorem of Fröhlich–Spencer–Wayne is not quoted from the same source in both papers. The survey of 2004 cites J. Stat. Phys. 42 (1986), 247–274. The paper of 2006 cites *An invariant torus for nearly integrable Hamiltonian systems with infinitely many degrees of freedom*, Lecture Notes in Phys. 262 (1986), 256–268.
* Missing: S. Kuksin, *Fifteen years of KAM for PDE* (AMS Transl. (2) 212 (2004), 237–258; ETH preprint 2002, doi 10.3929/ethz-a-004447062), Problem 7.1: "What happens under perturbations to infinite-dimensional tori (3.5) with n = ∞, where the actions I_j > 0 decays as j^{-M} for some M > 0?" (for one-dimensional Hamiltonian PDE). Yuan attributes his Problem 1 to Kuksin and Bourgain.
* Missing: results where the actions need only be \(O(\langle j\rangle^{-q})\), for rotators with twist. L. Corsi, G. Gentile, M. Procesi, arXiv:2404.09025v1, Theorem 2.6: \(\frac12I\cdot I+\varepsilon f(\theta)\) with Fourier weights \(\exp(2s\sum h_j|\nu_j|)\), \(h_j\ge c(\log(1+\langle j\rangle))^\sigma\), \(\sigma>2\). R. Bottini, L. Corsi, arXiv:2612.20670v1: \(f\) depending on \(I\) too, \(h_j=\langle j\rangle^\alpha\), \(\alpha>2\). There the coupling must decay faster than every power of the site, which excludes (3.24), where the effective coupling at \(j\) has size \(\delta I_j\). The authors of 2404.09025 point this out for NLS in their Section 3: "if we only require that \(I\in\ell^{q,\infty}(\mathbb R)\) then we obtain \(h_j<\log(1+\langle j\rangle)\), which does not satisfy (2.11)", and "Whether maximal tori of Sobolev regularity persist is a completely open problem."

*Seriousness:* minor; the first is an error, the second an inexact reference, the others are omissions of credit.

### F5. Section 0: Theorem 2 is proved for integer \(r\) only

Theorem 1 allows \(2r\in\mathbb N\); the summary calls \(d/r\) sharp without the restriction. For Bourgain's class (even degree) nothing changes. *Corrected text:* add "(\(r\) integer)". Or cover all \(r\) by the following remark, which I proved while checking the threshold (it is not gauge invariant, so it does not replace Theorem 2 for Bourgain's class):

> Let \(P=\frac12\sum_x(z_x^{2r+2}+\bar z_x^{2r+2})\), \(2r\in\mathbb N\), \(\sum_jI_j^r=\infty\), \(0<\kappa<1\). For almost every \(v\) and every \(\varepsilon\in(0,1]\) there are infinitely many \(j\) such that no solution on \([0,\infty)\) keeps \(|z_j|^2\) in \([(1-\kappa)I_j,(1+\kappa)I_j]\).
>
> *Proof.* Let \(q=2r+2\), \(z_j=J^{1/2}e^{\mathrm i\varphi}\), \(v=v_j\). Then \(\dot J=-q\varepsilon J^{q/2}\sin q\varphi\), \(E=vJ+\varepsilon J^{q/2}\cos q\varphi\) is constant, and \(\dot J^2=q^2(\varepsilon^2J^q-(E-vJ)^2)\). Let \(v<(r+1)\varepsilon((1-\kappa)I_j)^r\) and suppose \(J\) stays in the interval. If \(\dot J(t_0)>0\), \(J_0=J(t_0)\), then for \(J\ge J_0\) convexity gives \(\varepsilon(J^{q/2}-J_0^{q/2})\ge(r+1)\varepsilon J_0^r(J-J_0)\ge v(J-J_0)\), so \(\varepsilon J^{q/2}-|E-vJ|\ge\varepsilon J_0^{q/2}-|E-vJ_0|>0\): \(\dot J\) stays bounded below and \(J\) leaves the interval. So \(\dot J\le0\) always and \(J\downarrow J_\infty\ge(1-\kappa)I_j\). On the limit set \(\sin q\varphi=0\), \(q\varphi\) is constant and \(0=\dot\varphi=-(v+(r+1)\varepsilon J_\infty^r\cos q\varphi)\), so \(v=(r+1)\varepsilon J_\infty^r\), a contradiction. The events \(v_j<(r+1)2^{-k-1}((1-\kappa)I_j)^r\) are independent with divergent sum of probabilities; use the second Borel–Cantelli lemma for every \(k\). ∎

### F6. Theorem 1(iv): "invariant set"

A solution is defined in 1.1 by components in \(C^1\), without a bound in \(j\). In such a class uniqueness is not automatic for infinite systems (it fails for the linear chain \(\mathrm i\dot z_j=z_{j+1}+z_{j-1}\): take \(z_0\) flat at \(t=0\) and solve successively for \(z_{\pm1},z_{\pm2},\dots\)). Nor is there a global flow in general: for the coupling in F5, solutions with \(v<(r+1)\varepsilon J(0)^r\), \(\dot J(0)>0\) blow up in finite time. *Seriousness:* minor. *Text to add:* "On bounded sets of \(\ell^\infty(J)\) the right-hand side of (1.1) is Lipschitz, so the solution through a point of \(K(\mathbb T^J)\) is unique among solutions with \(\sup_j|z_j(t)|\) locally bounded in \(t\); invariance is meant in this class."

### F7. Section 8: relation to the actions of Fröhlich–Spencer–Wayne

(1.2) contains \(e^{-a|j|}\) and Pöschel's \(e^{-(\log|j|)^{1+\tau}}\), but not \(e^{-|j|^{1+\tau}}\), whose neighbour ratios are unbounded. So Theorem 1 does not contain the original theorem. Some restriction of this kind is needed for general \(P\): with \(P=\sum|z_x|^2(z_x\bar z_{x+e_1}+\mathrm{c.c.})\) the site \(x+e_1\) is driven with strength \(\varepsilon|z_x|^2z_x\), so its action cannot stay far below \(\varepsilon^2I_x^3\). *Seriousness:* minor. *Text to add:* "Theorem 1 does not contain the original theorem of Fröhlich, Spencer and Wayne: by (1.2) the ratios of neighbouring actions are bounded, which excludes \(e^{-|j|^{1+\tau}}\)."

### F8. Section 8: "\(\omega\) is a function of \(v\), defined on the good set"

\(\omega\) and \(K\) are limits along a subsequence which may depend on \(v\). Better: "for each good \(v\) the construction provides some \(\omega\); uniqueness and measurability in \(v\) are not claimed." *Minor.*

### F9. Optional

* Corollary 1: the proof produces the countable family \(A_i=i^{-q}\); one torus serves all \(A\in(A_{i+1},A_i]\). The statement is correct; a remark would prevent a misreading.
* Title: "failure below it" is proved for one explicit coupling and includes the borderline. Suggestion: "failure at and below it for a suitable coupling".
* Section 0: "no union bound over the infinitely many resonances … is needed" is true for the iteration (Theorem 3), not for the whole proof. There are two harmless union bounds: over the resonances of order \(\le L\) at all sites (5.3), and over all \(l\) with freely chosen thresholds (5.6). Add "in the iteration".

## 3. Re-derivation of the main steps

**Section 1.** \(P_x\) contains \(z_j\) only if \(|x-j|\le R\), so equation \(j\) involves only \(B(j,2R)\). For \(I_j=w_j^{-M}\) neighbour ratios are \(\le2^M\), and \(\sum w_j^{-M\vartheta r}<\infty\) for some \(\vartheta<1\) iff \(M>d/r\).

**5.1.** \(z_j=J_j^{1/2}e^{-\mathrm i\theta_j}\) gives \(\dot\theta_j=\partial_{J_j}H\), \(\dot J_j=-\partial_{\theta_j}H\); \(J_j=I_j(1+\varrho y_j)\) turns this into (2.6) for \(\varrho^{-1}H\).

**Lemma 7.** (a) \(\prod I_j^{q_j/2}\le CI_k^{|q|/2}\le CI_k^{r+1}\), as \(|q|\ge2r+2\) and \(I_k\le1\); the \(y\)-series converges since \(\varrho e^2=e^{-1}\). (b) Both supports contain the contraction site \(k\), so the product has diameter \(\le L+L'\), and the sum over \(k\) runs over \(|k-i|\le L+L'\) only. The factor \(I_k^{-s}\) of the bracket is compensated by one of the two factors \(I_k^s\).

**5.3.** If (5.4) fails for \(l\), then \(|l\cdot v|\le2e_l\) with \(e_l=\max_{\operatorname{supp}l}\varepsilon_j^\vartheta\). Conditionally on the other coordinates this has probability \(\le4e_l\). Boundedly many \(l\) have their maximum at a given \(j\). Total: \(C\sum_{j\in J}\varepsilon_j^\vartheta\le C\varepsilon^\vartheta\).

**Lemma 8.** \(\tau_j\le\beta_1\varepsilon_j^\vartheta\le\beta_1|l\cdot v^0|\) on \(\operatorname{supp}l\) makes the relative variation \(X\) of \(l\cdot v\) in the box have weighted \(\ell^s\)-sum \(\le L\beta_1^se^{2s}\le\frac12\). \(X\) contains only \(\xi_j\) with \(j\in\operatorname{supp}l\), so supports do not grow. The loss is \(|l\cdot v^0|^{-s}\le C\varepsilon_k^{-\vartheta s}\).

**Lemma 9.** Orders: \(F^{(p)}\) has exponent \(p\kappa\) and range \(pL_1\); \(Y^{(p)}\) has exponent \(1+(p-1)\kappa\). The term with \(\mathrm{ad}\,N\) innermost starts from \(Z^{(p_n)}-Y^{(p_n)}\), so \(N\) never has to be estimated. For \(1\le p\le K\) the terms of order \(p\) sum to \(Y^{(p)}+\mathrm{ad}_{F^{(p)}}N=Z^{(p)}\). All terms in \(T',T''\) have order \(\ge K+1\), hence exponent \(\ge1+K\kappa\ge41\).

**5.5.** \(W_0(\{k\})I_k^s=2^{-m_0}/\tau_k\le C\varepsilon_k^{-1}\) is the price of the global norm; since \(41s-1=3.1\), it is paid: \([T]_{W_0,1}\le C\sum_k\varepsilon_k^3\le C\varepsilon^2\). (H1): \(C\varepsilon_j^{\kappa s}\le1\) and \(C\varepsilon_k\le C\varepsilon^\kappa\varepsilon_k^\vartheta\le\frac14\tau_k\). (H2): \(C\varepsilon^2\le\varepsilon^{1/10}\le2^{-m_0/2}\). (H3): \(C\varepsilon^{0.1}\le\varepsilon^{0.08}\le2^{-0.4m_0}\).

**5.6–5.7.** \(n_l\) and \(t_l\) depend on neither \(N\) nor \(v\). (5.12) follows from (2.7) and (2.4), (5.13) from \(|\zeta_j|\le C\varepsilon_j\) and \(3\cdot2^{-5m_0}\le96\varepsilon\).

**Order of the constants.** Data → \(\kappa,K,L_1,L\) → \(\beta_1\) → \(C\) → \(\varepsilon_0\); \(c_1\) and \(m_*\) are absolute.

**6.1–6.3.** See (b) and (c) below.

**Section 7.** All identities for \((u,p,q)\) checked symbolically. (7.1): \(|\nu\sigma|+|\mathfrak a|\le\kappa\) gives \(\sigma^2\le\kappa^2/\nu^2\) and \(1-\sigma^2\le\kappa^2/\mu^2\); add. \(\mathbb P(\mathcal A_{x,k})=2D-3D^2\ge D\) for \(D\le\frac13\). \(|\Delta|/2g\in[2^{-5/4},2^{5/4}]\) gives \(|u|\ge0.357\), while the assumption gives \(|u|\le\frac14+o(1)\). Period: \(2\pi/\Omega\le\pi2^{1/4-r}/(\varepsilon I_x^r)\le1.87/(\varepsilon I_x^r)\).

## 4. Points of special care

**(a) Normal form.** Three losses of probability: \(C\varepsilon^\vartheta\) from 5.3, which is the only sum over sites and converges over all of \(J\); \(2\varepsilon^{0.014}\) from Theorem 3, conditionally on each box and then averaged, without a sum over sites or boxes; \(\varepsilon\) from 5.6. All terms of the normal form have range \(\le L'(K,L_1)\). (H1)–(H3) hold with constants independent of \(\Lambda_N\).

**(b) Infinite volume.** The good set is \(\limsup_N\mathcal G_N\), a Borel set with \(\mathbb P\ge\limsup\mathbb P(\mathcal G_N)\); the \(\mathcal G_N\) themselves need not converge. For fixed good \(v\) the tori converge along a subsequence, uniformly on \(\mathbb T^J\): \(W^I_j(l)\ge(I_j/I_i)^s\) and \(I_i\to0\) make \(\{W^I_j(l)e^{s|l|/4}\le X\}\) finite, which gives tightness. The limit solves (1.1), since equation \(j\) is that of the finite system once \(B(j,2R)\subset\Lambda_N\). Injectivity: \(\sup d_j\le\pi\) is finite, so \(\sup d_j\le\frac12\sup d_i\) forces \(d=0\). Rational independence: \(|l\cdot\omega|\ge t_l>0\), with \(t_l\) independent of \(N\).

**(c) All small amplitudes.** \(P_A\in\mathcal P\) because \(A^{q/2-r-1}\le1\). \(\sum_iA_i^{r/100}<\infty\) for \(A_i=i^{-q}\), \(q=\lceil200/r\rceil\), and \(1\le A_i/A\le(1+1/i)^q\le1+CA^{1/q}\). The step from "probability close to 1 for one amplitude" to "almost every \(v\), all small \(A\)" is correct.

**(d) Theorem 2.** Correct, and for \(d=r=1\) the coupling lies literally in Bourgain's class, (1.2) of 2006 with \(\varepsilon=0\) and all \(\lambda_j\) equal: take the product \(|z_x|^2z_x\bar z_{x+1}\) for \(j=x\) and \(|z_{x+1}|^2z_x\bar z_{x+1}\) for \(j=x+1\) (\(x\) even). It is consistent with Theorem 1: for this coupling a pair fails to have a torus with relative error \(\eta\) essentially iff \(|\Delta_x|\lesssim\varepsilon I_x^r/\eta\), so with \(\eta=\varepsilon^c\) the total probability is of order \(\varepsilon^{1-c}\sum I_x^r\). So the condition for this example is \(\sum I_j^r<\infty\): weaker than (1.2) in general and the same as (1.2) for power laws, also for \(M\) slightly above \(d/r\) (heuristic, not needed for the verdict). The one-site example in F5 gives the same threshold by a different mechanism.

**(e) Bourgain's question.** The class contains (3.24)–(3.26) with \(\varepsilon=0\), and the reading is right. All quotations are verbatim correct, with the correct pages. Given Theorem 3, the note answers the question for \(V_j\) uniform on \([0,1]\): for quartic couplings on \(\mathbb Z\) there are tori of full dimension with \(I_j\sim A|j|^{-M}\) for every \(M>1\), almost every \(V\) and all small \(A\), and for \(M\le1\) this is false in general. Sentences stronger than what is proved: F1, F3, F5 (and, in wording, F8 and F9). The credit is fair after F2 and F4. Comparison:

* Fröhlich–Spencer–Wayne: \(e^{-|j|^{1+\tau}}\) (from the quotations; see F7).
* Pöschel 1990, Section 3, "Finite Range Couplings" (read): i.i.d. frequencies on \(\mathbb Z^d\), weights \([A]=\sum\log^\gamma(1+|i|)\), \(\gamma>1\), which he calls the "lightest" example; tori localized like \(e^{-\log^\gamma|i|}\). The note's sentence is exact.
* arXiv:2610.22072v4 (Tong–Li): quintic NLS, \(M>4\), almost every multiplier. The description and the credit for the two ideas are accurate.
* arXiv:2508.13501v3 (Tong–Li): couplings \(\varepsilon_n\) that "decay rapidly enough", e.g. \(\sim qe^{-R|n|}\). The note is right that (3.24) is not covered.
* arXiv:2404.09025, 2612.20670: see F4.

I found no earlier result with polynomially decaying actions for a lattice with a uniform coupling constant. The result is new to the best of my search.

## 5. Attempts to break the theorems

* *Cubic couplings* (\(r=\frac12\), \(2v_x\approx v_y\)) and *sites with \(v_j\approx0\)* for non-gauge-invariant \(P\): these \(l\) are in (5.4). For the one-site coupling the obstruction \(v_j<(r+1)\varepsilon I_j^r\) lies inside the excluded set.
* *Higher order resonances:* at order \(p\) they cost \(\varepsilon_j^{1+(p-1)\kappa}\), which is summable.
* *\(M\downarrow d/r\):* \(\kappa\to0\), \(K\to\infty\), \(\varepsilon_0\to0\); no contradiction.
* *Very large neighbour ratios* (\(I_{x+e_1}\ll\varepsilon^2I_x^3\)): would break Theorem 1 for general \(P\) (F7), and are excluded by (1.2).

None succeeded.

## 6. Numerical checks (evidence, not proof)

* *Lemma 9.* Exact Gaussian-rational arithmetic, 4 sites, quartic coupling without gauge invariance, \(K=3\): for \(p=1,2,3\) the terms of order \(p\) sum exactly to \(Z^{(p)}\); ranges and reality are as claimed (`test_lemma9.py`).
* *Section 7.* The identities are symbolically exact (`sym7.py`). In 1500 random pairs (\(r=1,2,3\)) the smallest value of \(\max_t|u|/|\nu\mu|\) is 1.019. Inside the window of the proof \(\max_t|u|\ge0.424\); the proof gives 0.357 (`test_thm2.py`).
* *F5.* The identities are exact for \(q=3,4,5,6\). Of 1200 random solutions below the threshold (\(r=\frac12,1,2\)) none stays in the interval (`test_onesite.py`).
* *Chain* (`diag.c`). \(d=1\), \(P=\sum_x\bigl[2(|z_x|^2+|z_{x+1}|^2)\,\mathrm{Re}(z_x\bar z_{x+1})+0.6\,\mathrm{Re}(z_x^2z_{x+1}^2)\bigr]\), initial actions \(w_j^{-M}\), random \(v\) and phases, no parameters excluded. \(D=\sup_{j,t}\bigl||z_j|^2/I_j-1\bigr|\); \(D_{\rm far}\) is the same over the sites with \(|j|\ge n/4\), \(n\) the number of sites:

| \(M\) | \(\varepsilon\) | \(n\) | time | runs | median \(D\) | median \(D_{\rm far}\) |
|---|---|---|---|---|---|---|
| 2 | 0.01 | 40 | \(2\cdot10^5\) | 24 (23 finite) | 1.05 | 0.0195 |
| 2 | 0.003 | 40 | \(2\cdot10^5\) | 24 | 0.336 | 0.0060 |
| 2 | 0.001 | 40 | \(2\cdot10^5\) | 24 | 0.118 | 0.0020 |
| 2 | 0.0003 | 40 | \(2\cdot10^5\) | 24 | 0.036 | 0.0006 |
| 1.5 | 0.003 | 160 | \(6\cdot10^4\) | 16 | 0.39 | 0.025 |
| 0.5 | 0.003 | 160 | \(6\cdot10^4\) | 16 | 0.96 | 0.89 |

For \(M=2\) the deviation is proportional to \(\varepsilon\); for \(M=0.5<d/r\) it is of order one even at far sites. This is consistent with Theorems 1 and 2.

*Reliability of the chain runs.* My first program had no energy check. I repeated all 128 runs with checks of energy and of non-finite values, with the steps 0.1 and 0.05; the table is from these runs. The medians agree for both steps, and in the finite runs the energy error is at most \(1.5\cdot10^{-4}\) and \(5\cdot10^{-6}\). One run (\(M=2\), \(\varepsilon=0.01\)) blows up in finite time, at \(t\approx1516\), also with step 0.025. The reason is \(v_{-1}=0.0025<\varepsilon\); such \(v\) are excluded by (5.4). It is a second example for the remark on the global flow in F6.

## 7. Limits of this audit

* Theorem 3 is used as given; its audit is the other referee's part. I re-derived the displayed estimates of Sections 2–4 once for my own orientation and saw no error.
* The two papers of Fröhlich, Spencer and Wayne (1986) were not read (closed access); what I say about them comes from Bourgain, Pöschel and Yuan.
* Novelty is a statement about my search only.
* I did not look at other reports on this note.
