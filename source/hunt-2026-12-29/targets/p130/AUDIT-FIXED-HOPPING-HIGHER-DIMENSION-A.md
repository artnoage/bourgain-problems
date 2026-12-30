*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-FIXED-HOPPING-HIGHER-DIMENSION.md`, Sections 1.3, 2 and 4; the other sections are the subject of `AUDIT-FIXED-HOPPING-HIGHER-DIMENSION-B.md`. The findings F1 to F4 are carried out in the published version. The text for F1 contains there a few more clauses from Section 1.5 of [Tor]. The explanation in `NOTE-RANDOM-POTENTIAL-FIXED-HOPPING.md` that F2 also concerns is corrected, too. Item 2 of F3 is given here in a shorter form. The programs are in `checks/fixed-hopping-higher-dimension-audit-a`, their outputs in the folder `out` there. sha256 of the original report: 3783f0d4043baec16c11e7f256542e1d17366ecb24211ad7ca9b01a705606628.*

# Audit A of `NOTE-FIXED-HOPPING-HIGHER-DIMENSION.md`: Sections 1.3, 2 and 4 (Proposition 3 and the two quoted inputs)

30 December 2026. The audit was made by an AI agent; no human has checked it.

**Object.** The audited version of `NOTE-FIXED-HOPPING-HIGHER-DIMENSION.md`, called H in this report, 47720 bytes, sha256 `9b779cc2204b88b9701ba884b0cdfee60a231dc5ec78869297f1535d32ff6557` (checked). Used with it: [G] = the audited version of `NOTE-RANDOM-POTENTIAL-FIXED-HOPPING.md` (`785bb065…`), [Tor] = `papers/p218-full-dimensional-tori-random-nls.tex` (`67750377…`), [Eig] = `papers/p218-eigenvalues-anderson-model-nonresonance.tex` (`166e60c6…`). I also compared [G] with the version that was published in the repository at that time (`4c02d3ec…`).

**Result.** The proof of Proposition 3 is correct and complete. The two inputs are quoted exactly, their hypotheses are satisfied, and I found no error in their proofs. No theorem, exponent or constant has to be changed. There are four findings, all about the text. Two of them should be corrected before publication: missing credits and reservations in Section 4.4 (F1), and an incorrect reason in Remark 3 of Section 2.4, which is not used in any proof (F2).

## 1. Verdicts

| Item | Verdict |
|---|---|
| Section 1.3 (other normalisations) | VALID |
| Input 1, Section 4.1; Proposition 1(a) of [Tor] with the constants | VALID |
| Input 2, Section 4.2; Theorem 3(iv) of [Eig], first part; simplicity of the eigenvalues in Lemma 13 of [Eig] | VALID |
| Proposition 3, Step 1 (localisation around a maximum point) | VALID |
| Proposition 3, Step 2 (labels) | VALID |
| Proposition 3, Step 3 (smaller boxes) | VALID |
| Proposition 3, Step 4 (the box \(\Lambda_N\)) | VALID |
| **Proposition 3**, with \(K_0=56d+41\), \(\gamma_0=\min(1,\frac\mu2)\), \(c_H=1\), \(N_0=L_0\) | **VALID** |
| Section 2.4, Remark 1 | VALID |
| Section 2.4, Remark 2 | VALID |
| Section 2.4, Remark 3 | VALID WITH MINOR FIXES (F2) |
| Section 4.3 (checks) | VALID WITH MINOR FIXES (F3, wording only) |
| Section 4.4 (credits) | VALID WITH MINOR FIXES (F1, F4) |
| **Part A as a whole** | **VALID WITH MINOR FIXES** |

## 2. Findings

### F1. Section 4.4: the paper of Fröhlich, Spencer and Wayne is not named, and the reservations of [Tor] are not repeated

*Place.* Bullet "Solutions for all times in dimension \(d\ge2\)" and the last paragraph.

*What is wrong.* J. Fröhlich, T. Spencer and C. E. Wayne, Localization in disordered, nonlinear dynamical systems, J. Stat. Phys. 42 (1986), 247–274, is an early and well-known work on invariant tori with infinitely many frequencies in disordered lattices, and H does not name it anywhere. The texts from which H takes its credits do: [Eig] Section 1.7, [G] Section 12, and [Tor] Section 1.5. The last one contains a long reservation about it and a second one about H. Cong, Z. Liu, Z. Zhang and J. Zhao, J. Stat. Phys. 193 (2026), Paper No. 132 (tori of full dimension for every fixed diagonal linear part, if \(\sum_jI_j^2\) is added to the Hamiltonian; the actions are the parameters). It ends with: "Before anyone claims priority for it, a person should read [FSW86] (mainly Sections 1, 2 and 4.2) and [CLZZ26]." Neither H nor [G] names the second paper.

What can be said about the first paper from open sources (I could not read the original):

* Summary in zbMATH Open, Zbl 0629.60105: "For some models of classical, disordered anharmonic crystal lattices, we prove that, with large probability, there are quasiperiodic lattice vibrations of finite total energy which lie on some infinite-dimensional, compact invariant tori in phase space. Such vibrations remain localized, for all times, and there is no transport of energy through the lattice. Our general concepts and techniques extend to other systems, such as disordered, nonlinear Schrödinger equations, or randomly coupled rotors."
* X. Yuan, arXiv:1212.4559v1, pp. 1–3: the theorem is formulated on \(\mathbb Z^d\) for every \(d\), for \(\sum_j\omega_jI_j+\varepsilon\sum f\) with short range, \(f=O(I^2)\), weakly correlated frequencies and actions like \(\exp(-|j|^{d+\alpha})\), with a probability arbitrarily close to one. It "can also be applied to the discrete nonlinear Schrödinger equation with a random potential"; the nonlinear term there is of convolution type.
* J. Bourgain and W.-M. Wang, arXiv:0805.4632v1, p. 8, on \(H=\varepsilon\Delta+V\): "no Diophantine property of the eigenvalues seems to be known at present. So a possible extension of the standard KAM method, as outlined in e.g., [FSW] is not feasible."
* M. Johansson, G. Kopidakis and S. Aubry, arXiv:1007.1912v1, p. 2: the existence of such tori was proved there, "but only in a special family of modified random DNLS-type systems not including eq. (1)".

The second paper is not openly accessible. Its title, authors, volume and number agree with Crossref and zbMATH Open; for its content I rely on [Tor], whose authors read the first two pages.

*How serious.* No effect on the mathematics. As described by Yuan, the theorem of the first paper does not contradict the last paragraph of 4.4: it gives a torus near given actions, and it does not say that given data, or nearly all data, lie on a torus. But a text on solutions for all times in \(d\ge2\) must name this paper, and a statement of the kind "as far as we know, there was no proof" must repeat the reservations that its own source makes. To be corrected before publication.

*Corrected text*, at the beginning of the bullet:

> An early work on this question is J. Fröhlich, T. Spencer and C. E. Wayne, Localization in disordered, nonlinear dynamical systems, J. Stat. Phys. 42 (1986), 247–274. We could not read it. According to its summary (zbMATH Open, Zbl 0629.60105) it proves for some models of disordered anharmonic crystals that with large probability there are vibrations of finite energy which lie on infinite-dimensional compact invariant tori and remain localised for all times, and its techniques "extend to other systems, such as disordered, nonlinear Schrödinger equations". As described by X. Yuan, arXiv:1212.4559v1, pp. 1–3, the theorem holds on \(\mathbb Z^d\) for every \(d\), for nonlinear couplings of short range, weakly correlated frequencies and actions near \(\exp(-|j|^{d+\alpha})\). It gives a torus near given actions; it does not say that given data lie on a torus. H. Cong, Z. Liu, Z. Zhang and J. Zhao, J. Stat. Phys. 193 (2026), Paper No. 132, construct tori of full dimension for every fixed diagonal linear part, if \(\sum_jI_j^2\) is added to the Hamiltonian (as described in [Tor]). We do not know whether the theorems of these two papers can be applied to the equation (1); see [Tor], Section 1.5.

and in the last paragraph: "As far as we know, and with the reservations about the papers of Fröhlich, Spencer and Wayne and of Cong, Liu, Zhang and Zhao, there was no proof for the equation (1) …".

### F2. Section 2.4, Remark 3: the reason why the gradient is small is not right

*Place.* "In the example the gradient is small, because at large disorder the four sites are nearly decoupled from the other sites." The same inexactness is in [G], Section 11, item 5 (also in the published version): "in a larger box with large disorder both are small there".

*What is wrong.* Let the sites 1, 2, 3, 4 form a unit square in this cyclic order, \(V_1=V_3=p\), \(V_2=V_4=p'\), in a larger box, and let \(f\) be the combination of [G]. Then \(f=O(1/W)\), but **the gradient of \(f\) is in general of order one, not small, if \(|p-p'|\) is of the order \(W\)**. The two opposite corners 1 and 3 are coupled only in second order, through 2 and 4, with the strength \(k=2/(p-p')\). The neighbours outside of the square shift the energies of the four sites by numbers \(d_1,\dots,d_4\), and these are of the same order \(1/W\). In second order

\[ f\approx\operatorname{sgn}(p-p')\Bigl[\sqrt{(d_1-d_3)^2+4k^2}-\sqrt{(d_2-d_4)^2+4k^2}\Bigr],\qquad\frac{\partial f}{\partial V_1}\approx\operatorname{sgn}(p-p')\,\frac{d_1-d_3}{\sqrt{(d_1-d_3)^2+4k^2}} . \]

So on the scale that matters the four sites are not decoupled from the others. Numerically (5×5 box, all other values random, `sq_box.py`) the median of \(\max_x|\partial f/\partial V_x|\) at these potentials is 0.65, 0.75, 0.84, 0.86 for \(W=40,150,600,1200\); it does not decrease. (Samples in which the four eigenvectors are not concentrated on the square were left out; for \(W\ge150\) these are at most 5 percent.) The formula for \(f\) is confirmed with a median error of \(0.07/W\), \(0.005/W\), \(0.0003/W\) for \(W=150,600,2400\), while \(|f|\) itself is about \(3/W\) to \(4/W\) (`sq_formula.py`; \(|p-p'|\ge W/5\), and no outer neighbour of the square within \(W/20\) of \(p\) or \(p'\)).

*What is true.* The gradient is small near a slightly different set, which is still given by two conditions: \(V_1-V_3=\delta\), \(V_2-V_4=\delta'\) with \(\delta,\delta'\) of the size \(1/W\) that depend on the potential at the neighbours of the square. After this tuning the median of the gradient is \(7.6\cdot10^{-4}\), \(4.0\cdot10^{-6}\), \(1.8\cdot10^{-7}\) for \(W=150,600,1200\), and in most cases (79 to 88 percent) the point is a saddle of \(f\) as a function of the two differences \(V_1-V_3\) and \(V_2-V_4\) (`sq_box2.py`; \(|p-p'|\ge W/5\)). So the difficulty that [G] describes exists, and the conclusion of Remark 3 (no contradiction to Input 2) is right.

*How serious.* Minor. The remark is not used in any proof.

*Corrected text* for Remark 3:

> 3. *The example of the unit square.* [G], Section 11, item 5, describes a difficulty in dimension \(d\ge2\). Let four sites form a unit square, with the values \(V_1,\dots,V_4\) of the potential in cyclic order. For the matrix of these four sites alone the combination \(f=\lambda_a+\lambda_b-\lambda_c-\lambda_d\) and its gradient vanish if \(V_1=V_3\) and \(V_2=V_4\); for \(V=(p+a,p'+b,p-a,p'-b)\) one has \(f=\frac12(p-p')(a^2-b^2)+\dots\), a saddle in \((a,b)\). In a larger box at large disorder the gradient is small, according to second-order perturbation theory, near a set which is given by two conditions \(V_1-V_3=\delta\), \(V_2-V_4=\delta'\), where \(\delta,\delta'\) are typically of the size \(1/W\) and depend on the potential at the neighbours of the square. So a proof with many independent groups of sites seems to be impossible. This is no contradiction to Input 2: (12) bounds the probability that the combination is small, and not its gradient. In the proof in [Eig] the gradient is considered on cubes of a fixed side \(L_0\), and it is bounded from below only by a very small number: outside of a set of probability \(Cu\) by a power of \(u/|\Lambda|\), with a constant which depends on \(W\). Small values of the gradient near the set above are not excluded by this bound, and they need not be excluded. For (H) it is sufficient that the right side of (12) contains some positive power of \(\eta\); the value of the exponent influences only \(K_0\).

### F3. Section 4.3: three small points of wording (cosmetic)

1. "several of the agents use the same AI model" is weaker than the source. The Provenance section of [Tor] says "All agents use one AI model". Better: "most or all of the agents use the same AI model".
2. In place of "But no agent has proved the theorem again from the statement" the text should be as explicit as the Provenance section of [Eig]: this part was audited, and there is no independent reconstruction of it.
3. "[G] says in its first paragraph which checks it has had" is true for the published version (`4c02d3ec…`), but not for the file that was supplied with H (`785bb065…`). Name the version.

Everything else in 4.3 agrees with the two Provenance sections.

### F4. Optional small improvements

1. *Section 4.4, "Eigenvalues".* "in a different way, by varying the potential at one site" does not name the difference: [Eig] also varies only one value \(V_y\) in its last step (Lemma 18). In `RESULT-GENERAL.md` the site is far from all centres, and a Remez inequality is used.
2. *Section 4.4, "Long times".* According to [Eig], Section 1.7, the result of Cong, Shi and Wu is for small hopping and a small nonlinear term. Say so. One could also name the results of this collection at fixed hopping: Theorem 7 of [Eig] and Theorem B of `RESULT-GENERAL.md`.
3. *Section 4.4, "Eigenvalues".* Two more notes in `targets/p189` contain bounds of this kind: `NOTE-HIGHER-DIMENSIONS.md`, Theorem 1 (\(d\ge2\), centres in the inner half, constants that depend on \(W\)), and `NOTE-SHARP-DENOMINATORS.md`, Theorem A(b) (Jacobi matrices, so \(d=1\)). The second one has another proof, and with other exponents it would be sufficient for Step 3 if \(d=1\).
4. *Section 2.3.* One sentence would help the reader: "The numbers \(K_1\), \(\varsigma\), \(K\) are explicit functions of \(d\) and \(W\); they are fixed before \(t_0\) and \(t_1\)."

## 3. Proposition 3, line by line

**Step 1.** Markov's inequality with (11) gives \(3t^{-1}\sum_{x,y}w_y^{-d-1}(1+|x-y|)^{-d-1}\), a convergent sum over \(\mathbb Z^d\times\mathbb Z^d\) that does not depend on \(N\). (15) uses only one term of the sum in (14), at \(y=\bar x\), and the maximality of \(|\varphi(\bar x)|\). The tail is \(\le\frac12\) for \(\mathsf r=C\log(tw_{\bar x})\), since \(\log(2Ctw^{d+1})\le C'\log(tw)\) for \(tw\ge2\). Division by \(\mathsf m^{1/2}\) costs the factor \((C\log(tw_{\bar x}))^{d/2}\), and (16) needs \(C(C\log(tw))^{d/2}\le t^{d+1}w\), which is true for \(t\ge t_0(d,W)\). The number of eigenvectors with the same maximum point \(x\) is at most \((C\log(tw_x))^d\), because \(\sum_n\varphi_n(x)^2=1\).

**Step 2.** If \(n\notin\mathsf N(\mathsf A)\), then \(|\bar x_n-j|>\rho_j\) for all \(j\in\mathsf A\); so the splitting of \(|\mathsf A|=\sum_{j\in\mathsf A}\sum_n\varphi_n(j)^2\) is right. The exponents: \(1+2(d+2)=2d+5\) (one power for the number of the \(n\) with \(\bar x_n=x\), the rest from (16)); \(\frac\mu2K_1=3d+7\); \(2d+5-(3d+7)=-d-2\); the sum over \(j\in\mathbb Z^d\) is at most \(Ct^{-d-2}<1\). So \(|\mathsf A|<|\mathsf N(\mathsf A)|+1\), and for integers this is Hall's condition. The injective map is a bijection because both sets have \(|\Lambda|\) elements. (17) needs \(1+K_1\log(tw_j)\le tw_j\). (18): \(2(d+2)+(3d+7)=5d+11\le56d+41\), and \(\frac\mu2\ge\gamma_0\). \(t_0\) depends only on \(d\) and \(W\).

**Step 3.** \(B(x,r)\) is a product of intervals with at least \(r+1\ge L_0+1\) and at most \(2r+1\) sites, also at the boundary and for \(r\) near \(2N\): if both halves stick out, then the side is \([-N,N]\) with \(2N+1\ge r+1\) sites. So \(B(x,r)\) is regular. The list of the four coefficient vectors is complete: the positive and the negative part of \(l\) have the same sum, 1 or 2. In the union bound the exponent of \(r\) is \(\frac15(14d-\varsigma)=-2\), that of \(w_x\) is \(-\frac\varsigma5=-\frac{14d+10}5<-d\), and that of \(t\) is \(-\frac\varsigma5\le-1\). Both sums are extended over infinite sets, so the constant does not depend on \(N\).

**Step 4.**

* (20) follows from \(tw_i\le\mathsf Q\) for all \(i\in\operatorname{supp}l\) and (17).
* \(\mu K=8(2d+5+4\varsigma)=464d+360\ge4\mu K_1=24d+56\), so \(K-2K_1\ge\frac12K\). \(r\le\mathsf Q^2\) holds for large \(t\), also if \(r=2N\), because \(r\) is a minimum. Hence (21). \(r\ge L_0\), because \(2N\ge L_0\); so \(r\) is in the range of Step 3.
* \(r=2N\): \(B=\Lambda\), the \(\lambda_i\) are different eigenvalues of \(H_B\) because the labels are a bijection, and (19) gives the claim.
* Tails: \(\|\varphi_i-\varphi_i'\|\le C\mathsf Q^{2d+4-\mu K/8}=C\mathsf Q^{-1-4\varsigma}\). The spare factor \(\mathsf Q^{-1}\) absorbs the constant \(100\cdot2d\,C\). \(\|T\|\le2d\) is right.
* (24): \(4\epsilon^2/\eta^2\le4\cdot10^{-4}\). (25): \(|E_{k(i)}-\lambda_i|\le\epsilon/\sqrt{9/10}\). The numbers \(k(i)\) are different: \(\frac9{10}-\frac1{100}>\epsilon^2\); the identity \(\langle\varphi_i',\varphi_{i'}'\rangle=-\langle\varphi_i-\varphi_i',\varphi_{i'}-\varphi_{i'}'\rangle\) is right.
* End: \(|l\cdot\lambda|\ge\eta-8\epsilon\ge\frac12\eta\ge\frac12\mathsf Q^{-4\varsigma}\ge\mathsf Q^{-4\varsigma-1}\), and \(4\varsigma+1=56d+41\).
* *Is a constant used before it is chosen?* No. The order is \(\mu\), \(K_1\), \(\varsigma\), \(K\) (explicit in \(d,W\)), \(L_0(d)\), the constants \(C\), then \(t_0\), \(t_1\), and at last \(C_H=\max(t_1,C)\).
* *Does \(t_1\) depend on \(N\), \(j\) or \(l\)?* No. It is used for \(r\le\mathsf Q^2\), for (22), for \(\mathsf Q\ge2\) and for \(t_1\ge t_0\). In all these places only \(\mathsf Q\ge t\) and \(R\le\mathsf Q\) are used.

I tried to break the statement in the extreme cases: \(N=L_0\); \(t\) much larger than every power of \(N\); \(R=2N\); \(x_j\) in a corner of \(\Lambda_N\); \(B(x_j,r)=\Lambda\) although \(r<2N\); \(W\) close to \(32d^2\) (then \(K_1\), \(K\), \(t_0\), \(t_1\) are large, but fixed); \(|l|=2\). Nothing fails.

**The hypothesis.** The text of (H) in H and in [G], Section 1.3, is the same word for word, with the same quantifiers and the same definitions of \(\Lambda_N\), \(w_x\) and \(|\cdot|\). In both the labelling may depend on \(t\) and \(N\), and the proof uses this freedom. For \(t<t_1\) the lower bound \(1-C_H/t\) for the probability is not positive if \(C_H\ge t_1\); so nothing has to be shown.

## 4. The two inputs

**Input 1.** [Tor], (1.1): \((\Delta u)_x=\sum_{|y-x|_1=1}u_y\) without a diagonal term, \(V_x\) independent with densities at most \(D_0\), \(|V_x|\le V_*\), \(V_*\ge1\). Here \(\varepsilon=1\), \(D_0=1/W\), \(V_*=W>32\). I derived Section 2.2 of [Tor] again:

* Lemma 2 of [Tor], dependence on one value \(V_x\): \(V_x=F(E)=E+\varepsilon^2\langle\chi,(H'-E)^{-1}\chi\rangle\), \(F'(E)=|\psi(x)|^{-2}\), and substitution on the intervals between the points of \(\operatorname{spec}(H')\). The exceptional case \(E\in\operatorname{spec}(H')\) is treated correctly.
* A priori bound \(D_0\int_{|t|\le1/(2D_0)}|t|^{-1/2}dt=(8D_0)^{1/2}=D_1\). Induction over \(|\Lambda|\) with \(\mathsf q=2dD_1|\varepsilon|^{1/2}\); \(\mathsf q<1\) if and only if \(32d^2D_0|\varepsilon|<1\). It works for all finite sets.
* Integral over an interval of length \(2V_*+4d|\varepsilon|\), then the inequality of Cauchy and Schwarz with the exponents \(\frac32,\frac12\). The case \(x=y\) is trivial.

So \(\mu_*=\log(1/\mathsf q)=\frac12\log\frac W{32d^2}=\mu\) and \(C_{\rm loc}=2+\frac{4d}W\le2+\frac1{8d}\le3\). The decay is in \(|x-y|_1\ge|x-y|\). Only the cubes \(\Lambda_N\) are needed. The quotation in Section 4.1 is exact.

**Input 2, hypotheses.** Only (D) is assumed: independent \(V_x\), densities at most \(\rho=1/W\), support in \([-W_*,W_*]\) with \(W_*=\max(1,W)\). Localisation and small hopping are not used: every \(\varepsilon\ne0\) is allowed. \(|c|\) is the maximum norm; for integer vectors \(c\ne0\) it is at least 1 (so is every usual norm). The tuples are ordered, and "distinct" means pairwise different. For \(s=\frac15\) and \(\beta=14\) the proof needs \(\nu\) with \(3+9\nu\le\frac1s-1=4\) and \(2m+5+4\nu(m+5)\le14\); \(\nu=\frac1{36}\) serves \(m=2,3,4\) at once. \(L_0=rS\) with \(r=2\lceil\frac{m+1}2\rceil+1\) and \(S\) the smallest integer with \(\nu S\ge144\,dm\,r^{d-1}\); so here \(L_0\) depends only on \(d\). \(C\) depends on \(d\) and \(W\). An \(\ell\)-regular set is \(\ell'\)-regular for \(\ell'\le\ell\), so the largest of the three numbers can be used. (12) is right.

**Input 2, proof.** I derived every step again, in four separate passes:

* Lemma 9 (two free sites): the two source terms; \(A_l\), \(B_l\) are monic of the degrees \(l-1\), \(l-2\); the recursion stays in the cone \(K\).
* Lemma 10: the degrees \(2l-2\) and \(2l-3\) give each of the numbers \(0,\dots,2r_0-2\) once, and \(2r_0-2\ge m-1\).
* Lemma 12, last claim (spectral averaging), and Lemma 13: the induction works for arbitrary intervals, because \(X_j\le1+X_j^{(x)}\) and only positive parts occur. The nested case is Theorem 2.3 of Combes, Germinet and Klein, arXiv:0804.3202v3 (read). Simplicity follows with \(u\to0\).
* Lemma 14: Step 1 (a coefficient of a polynomial that is affine in each variable); Step 2 (the minors of a symmetric matrix are bounded by a principal minor: exchange of columns, \(|Z'_{ij}|^2\le2\), Hadamard); Step 3 (at most \(4^{|U|}\) terms, \(|U|\le Cn\)); Step 4 (the coefficient is \(\pm\varepsilon^n\det Z_{KK}\), because a shortest path has no shortcuts and its first \(n\) points have no neighbours in the set \(N\) there). The bound does not depend on \(\Lambda\).
* Lemma 15: \(K_0-V_y\ge2W_1\), and the set \(S\) does not depend on \(V_y\).
* Lemma 16 (the main step): \(q=m(2+2dL_0^{d-1})\) parameters; a net of at most \(\zeta^{-2q}\) points; the events of one slab depend on disjoint sets of variables; the exponent is \(\frac{\nu S^d}{16}-2q\ge dm\,(rS)^{d-1}\ge1\); in one trial the probability is at most \(C(\zeta/\eta_3)^{1/4}\le e^{Cm^2}\zeta^{\nu/8}\).
* Lemma 18: the polynomial \(P_b\) has degree at most \(mn^{m-1}\), because only one eigenvalue is unbounded as a function of \(V_y\); multiplicities and the area formula are used correctly. Lemma 19: nested intervals.
* Proposition 20: \(\mathbb P(G_u)\le Cu\), with \((1+2\nu)(1-\nu)\ge1\) for \(\nu\le\frac12\); the exponents are \(2m+5+4\nu(m+5)\) of \(n\) and at most \(3(1+\nu)^2\le3+9\nu\) of \(1/u\). The end of the proof of (iv) with \(u=(n^\beta\eta)^s\) is right.

I found no error. The proof of this part of the theorem is complete in [Eig] up to textbook facts; the quoted formula of Aizenman and Warzel is not needed for it. This is one more audit, and not an independent proof from the statement.

## 5. Remarks 1 to 3 and Section 1.3

**Remark 1.** Right. With \(\mu_*\) in place of \(\mu\) in the definitions of \(K_1\) and \(K\), only the products \(\mu_*K_1=6d+14\) and \(\mu_*K=8(2d+5+4\varsigma)\) enter the exponents. So \(K_0\), \(c_H\), \(N_0\) do not change.

**Remark 2.** Right: \(56+41=97\), \(8\cdot576=4608\), \(\gamma_0=\frac\gamma2\).

**Remark 3.** See F2. For the isolated square I found \(f=\frac12(p-p')(a^2-b^2)+\dots\) by second-order perturbation theory and confirmed it with 60 digits (`sq_exact.py`). Near a saddle \(\mathbb P(|f|\le\eta)=O(\eta\log\frac1\eta)\), which is much smaller than \(\eta^{1/5}\). Monte Carlo (5×5 box, 400000 samples for each \(W\), `mc_quad.py`): for small \(\eta\) the probability that some \(|E_a+E_b-E_c-E_d|\le\eta\) is close to \(4.3\cdot10^3\eta\), \(1.25\cdot10^3\eta\), \(3\cdot10^2\eta\) for \(W=10,40,150\), down to \(\eta=10^{-8}\). For potentials that are drawn near the degenerate set the probability of \(|f|\le\eta\) is also linear for small \(\eta\) (`mc_square_local.py`; for \(W=150\): \(2.6\cdot10^{-2}\), \(3.0\cdot10^{-3}\), \(2.9\cdot10^{-4}\), \(3.1\cdot10^{-5}\), \(3.2\cdot10^{-6}\) for \(\eta=10^{-3},\dots,10^{-7}\)). So the square does not contradict Input 2.

**Section 1.3.** Right. \(u_x(t)=(\varepsilon/|\delta|)^{1/2}q_x(\varepsilon t)\) gives (1) with \(V/\varepsilon\) and \(b_x=\operatorname{sgn}\delta\), so (2) holds with \(b_*=1\) for both signs of \(\delta\). For \(\varepsilon<0\) the factor \((-1)^{x_1+\dots+x_d}\) changes the sign of the hopping, and the law of \(z_x\) is invariant under \(z\to-z\). \(A=A'|\delta|/|\varepsilon|\). For an interval of length \(W'\) the condition is \(W'/|\varepsilon|>32d^2\), and the constant is removed by a factor \(e^{\mathrm i\tau t}\).

## 6. Sections 4.3 and 4.4

**4.3** agrees with the Provenance sections of [Tor] and [Eig], up to F3: both kinds of checks for Proposition 1(a) of [Tor], with the same constants in the second proof; two audits of Theorem 3(iv) of [Eig], the second one by the agent that had found it; two more complete readings; no second proof.

**4.4**, compared with the sources:

* Elgart and Klein, arXiv:1509.08521v2: Hall's theorem, labels by the sites of the box, Hall's condition with a trace ((4.46)–(4.53), (6.30)–(6.33), Appendix C). The credit is right and fair.
* `RESULT-GENERAL.md`, Proposition 2: quoted exactly (\(W>64d^2\); \(r^{-C_*m^2}\); centres in the inner half; \(C_*\) depends on \(A,d,W\); audited). The two reasons why it is not used here (boxes at the boundary, an exponent that depends on \(W\)) are right.
* Bourgain and Wang, arXiv:0805.4632v1, p. 4, on the papers of Albanese, Fröhlich and Spencer; Kopidakis et al., arXiv:0710.2621v1, pp. 1–2 (written there for chains; the argument works in every dimension); Liu and Wang as quoted in [Eig], Section 1.7; Cong, Shi and Wu (see F4.2); Geng, Sun and Wang, Potential Anal. 65, as in its review (hopping bounded by \(\varepsilon e^{-\varrho|n|}\)): right.
* Volumes, pages and years agree with Crossref. For the two papers of which only the abstract is known the text says so.
* The description of Theorem 1 of [Tor] is right.
* Last paragraph: a short search (OpenAlex, arXiv) gave nothing that contradicts it. It should contain the reservations of F1.

## 7. Second derivations

### A. The labels (Step 2) without Hall's theorem

Assume (14). The matrix \((\varphi_n(j)^2)_{j,n}\) is doubly stochastic. By the theorem of Birkhoff and von Neumann it is a convex combination of permutation matrices. So there is a random bijection \(j\mapsto n(j)\) with \(\mathbb P(n(j)=n)=\varphi_n(j)^2\). Call \(j\) bad if \(|\bar x_{n(j)}-j|>\rho_j\). The expected number of bad \(j\) is

\[ \sum_j\ \sum_{n:\,|\bar x_n-j|>\rho_j}\varphi_n(j)^2 . \]

Since \(|\varphi_n|\) is maximal at \(\bar x_n\), \(\varphi_n(j)^2\le|\varphi_n(j)||\varphi_n(\bar x_n)|\). We collect the \(n\) with \(\bar x_n=x\) and use (14) with \(y=j\). The inner sum is at most

\[ \sum_{|x-j|>\rho_j}t\,w_j^{d+1}(1+|x-j|)^{d+1}e^{-\mu|x-j|}\le C(t\,w_j)^{d+1}e^{-\frac\mu2\rho_j}=C(t\,w_j)^{-2d-6}. \]

The sum over \(j\in\mathbb Z^d\) is at most \(Ct^{-2d-6}<1\) for \(t\ge t_0\). So at least one bijection has no bad \(j\), and this is the first part of (17). This proof uses neither (16) nor the number of the eigenvectors with the same maximum point. ∎

### B. The transfer (Step 4) without the gap (23)

Let \(r<2N\), and let \(\epsilon\) be as in (22). By (15) and (20) \(\|\varphi_i-\varphi_i'\|^2\le C\mathsf Q^{2(d+1)-\mu K/4}\), so \(\|\varphi_i-\varphi_i'\|\le C\mathsf Q^{-d-4-4\varsigma}\), and (22) holds for \(t\ge t_1\). For \(S\subset\operatorname{supp}l\) let \(\Pi_S\) be the spectral projection of \(H_B\) for \(\bigcup_{i\in S}[\lambda_i-10\epsilon,\lambda_i+10\epsilon]\).

1. For \(i\in S\) we have \(\|(1-\Pi_S)\varphi_i'\|\le(10\epsilon)^{-1}\|(H_B-\lambda_i)\varphi_i'\|\le\frac1{10}\).
2. For \(i,i'\in S\) we have \(|\langle\varphi_i',\varphi_{i'}'\rangle-\delta_{ii'}|=|\langle\varphi_i-\varphi_i',\varphi_{i'}-\varphi_{i'}'\rangle|\le\epsilon^2\). So the Gram matrix of the vectors \(\Pi_S\varphi_i'\), \(i\in S\), differs from the unit matrix by at most \(\epsilon^2+\frac1{100}\) in every entry. As \(|S|\le4\), it is invertible, and the rank of \(\Pi_S\) is at least \(|S|\).
3. So for every \(S\) at least \(|S|\) of the numbers \(E_k\) have a distance of at most \(10\epsilon\) to some \(\lambda_i\), \(i\in S\). By Hall's theorem there is an injective map \(i\mapsto k(i)\) with \(|E_{k(i)}-\lambda_i|\le10\epsilon\).
4. By (19), used only for the coefficients of \(l\), \(|l\cdot\lambda|\ge\eta-40\epsilon\ge\frac6{10}\eta\ge\frac12\mathsf Q^{-4\varsigma}\ge\mathsf Q^{-(56d+41)}\). ∎

This confirms the exponent and the distinctness of the \(k(i)\) in a way that does not use the lower bound for the distances of the eigenvalues of \(H_B\).

## 8. Numerical illustrations (not a part of any proof)

* `steps.py`: \(d=2\), \(N=5\), \(W=150,945,6989\); \(d=2\), \(N=8\), \(W=945\); \(d=1\), \(N=40\), \(W=40,240\). The mean of \(\sum_n|\varphi_n(x)\varphi_n(y)|\) divided by \(3e^{-\mu|x-y|}\) is at most 0.34. A labelling with \(|x_j-j|\le1\) exists in all samples. At most two eigenvectors have the same maximum point. In all 21185 cases in which \(\epsilon\) is at most \(\frac1{100}\) of the smallest distance of the eigenvalues of \(H_B\), (25) holds and the \(k(i)\) are different. The injective choice of derivation B exists in all 23699 cases that were tested.
* `exponents.py`: all identities between the exponents in Section 2.3, in Proposition 20 of [Eig] and in the derivations A and B, checked symbolically.
* `eig_checks.py`: Lemma 14, Step 2, and Lemma 18 of [Eig] on small random examples; no violation.
* `sq_*.py`, `mc_*.py`: the unit square (F2 and Section 5). The outputs of all scripts are in the folder `out` next to them.

## 9. What was not checked

* Section 3 of H and the use of (H) in [G]; this is the part of the other auditor. Sections 0, 1.1, 1.2 and 1.4–1.6 were only read.
* [Eig] outside of Theorem 3(iv), first part, and the lemmas on which it depends; [Tor] outside of Proposition 1(a) and the passages about it.
* The originals of Fröhlich–Spencer–Wayne, Hall, Minami, Aizenman–Molchanov, Albanese–Fröhlich(–Spencer), the published version of Liu–Wang, and the papers of Cong–Liu–Zhang–Zhao, Cong–Shi–Wu, Geng–Sun–Wang and Wang. For these I used only bibliographic data, abstracts, reviews or quotations in other papers.
* I did not look at any other report on this text.
