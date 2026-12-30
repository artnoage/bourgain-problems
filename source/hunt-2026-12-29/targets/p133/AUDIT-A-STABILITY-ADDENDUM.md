*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. It is about version 1 of `NOTE-STABILITY-ADDENDUM.md` (118657 bytes, sha256 `7f5157cc794909886573b8ffb289ef5218483b6badaac161e557e93aab4df69d`), first page and Sections 1 to 4. All its findings are carried out in the published version. sha256 of the original report: `9943080120753e244d2d15d9a089a2bed82fb32bfaacf5bece2bb22d05913894`.*

# Audit A of the stability addendum, version 1: first page and Sections 1 to 4

Referee A, an AI agent who took no part in writing the text. 30 December 2026.

Object: 118657 bytes, sha256 `7f5157cc794909886573b8ffb289ef5218483b6badaac161e557e93aab4df69d` (checked). I read the whole text and both notes [S1], [S2] (version 1 of [S2] with the list of its corrections). Sections 5 to 7 were read only to compare them with the first page; their proofs are not judged here. I did not look for other reports on this text.

## 1. Result

**I found no gap and no mathematical error in Sections 1 to 4.** I derived every proof again, line by line. One phrase on the first page (F1) should be made precise. The other three remarks (F2 to F4) are optional. No statement in Sections 1 to 4 and no proof has to be changed.

| Item | Care point | Verdict |
|---|---|---|
| Section 1.1 (solution class, uniqueness, persistence of regularity, submanifolds) | (a) | VALID |
| Section 1.2 ((4), (5), (6), invariance in \(L^2\)) | (a) | VALID |
| Section 1.3 ((N1) to (N5) as quotations, d = 1 and d = 2) | (a) | VALID |
| Lemma 1 | (b) | VALID |
| Theorem C(a) | (b) | VALID |
| Theorem C(b) | (b), (g) | VALID |
| Theorem C(c) | (b) | VALID |
| Theorem C(d), with the citation of [BW, Theorem 1′] | (b) | VALID |
| Proposition 2 | (c) | VALID |
| Lemma 3 | (d) | VALID |
| Lemma 4 (i), (ii), (iii) and (24) | (d) | VALID |
| Theorem D | (e) | VALID |
| Remark after Theorem D (tangent space, mass) | (e) | VALID |
| Theorem E, part 1 | (f), (g) | VALID |
| Theorem E, part 2 | (f) | VALID |
| Statements on the first page | | VALID WITH MINOR FIXES (F1) |
| **My part as a whole** | | **VALID WITH MINOR FIXES** (F1, wording only) |

All of this is relative to (N1) to (N5), that is, to [S1] for d = 1 and to [S2] (with the Spectral Property) for d = 2.

## 2. Findings

**F1. First page, Theorem E: "plus a small solution which is flat at the blow-up point". Minor.**
The norm is not named. The proof needs a regular part that is small in \(X_M\) (property \(\mathsf B(M,\varepsilon)\)). For data near \(S(-1)\) the regular part is automatically small in \(L^2\), by conservation of mass. So a reader who takes "small" in the sense of \(L^2\) gets a claim about regular parts whose norm in \(X_M\) is arbitrary. This is stronger than what is proved; for Theorem F and Corollary 7 the text itself says so (Section 5.6, first remark, and the end of Section 5.4).
*Corrected text:* "plus a solution whose value at the blow-up time is small in \(X_M\) and flat at the blow-up point". (The entry for Theorem C names the norm, and the entry for Theorem F says that a bound is fixed. They need no change.)

**F2. Section 1.1, "In particular there is \(\varepsilon_0>0\) such that for \(z^*\in X_n\) ...". Cosmetic.**
The sentence is right for each \(n\), but \(\varepsilon_0\) and \(C\) depend on \(n\), and later \(\varepsilon_0\) is used without \(n\). It is always the number for \(n=M\), fixed before \(\varepsilon\) is chosen, so nothing goes wrong.
*Corrected text:* "In particular there are \(\varepsilon_0>0\) and \(C\), depending only on \(n\) and \(d\), such that ...".

**F3. After Theorem E. Optional addition.**
The text does not say in which sense \(\mathcal B\) is independent of the choices, and the reservation of Section 5.6 is made only for Theorem F. Both are easy (proofs in Section 3 below, item Theorem E).
*Suggested text:* "The germ of \(\mathcal B\) at \(S(-1)\) does not depend on \(\varepsilon\), \(\mathcal V\) and \(j\). As in Section 5.6, it is not excluded that arbitrarily close to \(S(-1)\) there are data with (25) whose parameters are not close to \(p_0\) or whose regular parts are not small in \(X_M\)."

**F4. Notation. Optional.**
Some letters have two meanings within Sections 1 to 4: \(q\) (the number in (7) and the function \(u-S\) in Lemma 1), \(a\) (a number in Lemma 1, a vector in (15)), \(w\) (the difference in the proof of Theorem C(b), the remainder in Theorem C(d), a vector in (15)). No proof is ambiguous because of this.

## 3. Line-by-line record

*Constants.* I looked for constants that are used before they are chosen, or that depend on something they must not depend on. There are none. In the proof of Theorem C(b) constants may depend on \(\tilde u\), as the text says; \(\varepsilon\) and the constant in (10) do not.

### Section 1.1
* \((m_*,2m_*)=(5,10)\) for d = 1 and \((3,6)\) for d = 2 are admissible: \(\frac2{m_*}+\frac d{2m_*}=\frac d2\). The second estimate in (3) is Minkowski's inequality.
* *Uniqueness.* The Hölder exponents fit: \(\frac12=\frac{4/d}{2m_*}+\frac1{2m_*}\) and \(1=\frac{4/d}{m_*}+\frac1{m_*}\). \(\mathsf X\) is finite because both functions are in the class. Right.
* *Persistence of regularity, both dimensions.* \([t_0,t_2]\subset I\) is compact, so \(t_3\) exists. \(\nabla u\in L^{m_*}(J;L^{2m_*})\) because \(H^1\subset L^{2m_*}\). So the absorption is legitimate, and it is uniform in \(t_4\). \(W^{1,2m_*}\subset L^\infty\) because \(2m_*>d\), and \(L^{m_*}\subset L^{4/d}\) in time on bounded intervals. The Moser estimate and Gronwall's lemma in \(X_n\) finish the proof. \(n\ge2\) is used and assumed.
* \(\mathcal P_n(x_0)\): the codimension is \(2n\) or \(n(n-1)\). [BW, (1.19)] has the condition \(|\alpha|<A-[\frac d2]\); for d = 1, 2 this is the same set of \(\alpha\).
* *Submanifolds.* The definition and the remark on zero sets are right (the kernel has finite codimension, so it has a closed complement).

### Section 1.2
\(S^\sharp=Q\), (5), (6), \(dt=|t|^2d\tau\), \(|t|^2(|v|^{4/d}v)^\sharp=|v^\sharp|^{4/d}v^\sharp\) and \(\|r^\sharp\|_{L^{2m_*}}^{m_*}d\tau=\|r\|_{L^{2m_*}}^{m_*}dt\) are right. The last one uses \((\frac d2-\frac d{2m_*})m_*=2\). (6) extends from \(X_2\) to \(L^2\) because all operators in it are unitary.

### Section 1.3, compared with the notes

| | d = 1, [S1] | d = 2, [S2] |
|---|---|---|
| (N1) | Theorem A, part 3; codimension \(2N+6\) | Theorem A, part 3; \(N(N-1)+8\) |
| (N2) | Theorem B, parts 1 and 4; limit in \(X_{N/2}\) | Theorem B, parts 1 and 4; limit in \(X_{N/2-1}\) |
| (N3) | (0.9), every weight \(e^{-c\langle y\rangle}\); \(\kappa=\frac N2+\frac34\) | (0.7), weight \(e^{-\langle y\rangle/8}\) in \(H^{N-2}\); \(\kappa=\frac{N+1}2\) |
| (N4) | Lemma 1.1, (2.10), Proposition 2.3 | (1.12), Lemma 1.5, Lemma 1.6 with \(m=0\) |
| (N5) | (4.8), Lemma 1.1 | (4.5), Lemma 1.5 |

Each statement is there, for both dimensions, with norms that are equivalent to those used here. The homeomorphism in (N2) follows as stated, from \(f=\beta^{-1}(\pi(\mathcal C^{-1}u_0-Q))\) and the isomorphism \(f\mapsto z^*\). The bounds by \(\epsilon=\|z^*\|_{X_M}\) in (N3) use the inverse of this isomorphism; the bound in \(X_2\) is Theorem B, part 1. S2-CORRECTIONS changes nothing in these places.

### Lemma 1
\(N_1+N_2\) is the right source term, and \(\frac d2(1+\frac4d)-\frac d2=2\) gives the factor \(|t|^{-2}\). \(Q^{4/d}|\eta|\) and \(Q|\eta|^{4/d}\) are bounded by \(C(K)e^{-3|y|/4}\|e^{-|\cdot|/4}\eta\|_{L^\infty}\). The boundary term vanishes by the assumption \(u-S\to z(0)\). Gronwall's lemma on an interval of length at most 1 needs only \(\kappa>1\). \(C(K)\) does not depend on \(\delta\), \(a\) or \(z\).
One detail is easy to get wrong, and the text has it right: \(N_1\) is formed with \(u-S\), not with \(z\). For d = 1 the function \(\zeta=z^\sharp\) alone can decay more slowly near the soliton than \(\tau^{-\kappa}\): like \(\tau^{-M/2-1/2}\) if \(z^*\) is smooth and vanishes exactly to the order \(M\).
The credit to [P1, Proposition 9.1(a)] is right.

### Theorem C
*(a)* follows from (N2), (N3) and Lemma 1 with \(\delta=1\). The constant is uniform in \(z^*\).

*(b)* About \(\tilde u\) nothing is used except the class of Section 1.1 and (9). In particular it is not assumed that \(\tilde u(t)\) is in \(X_M\) or \(H^1\), that it is bounded, or that \(\tilde u(-\delta)\) or \(\tilde u(-1)\) is close to anything.
* Step 1: \(|t'|^2h^\sharp=i(\mathsf Vw+G_w)\in L^1_{loc}(L^2)\); passing from \(A_0\) to \(A\) is a bounded perturbation.
* Step 2: \(\mathsf X(\rho)=2C_1\mathsf y_*\) would give \(1\le(2C_1)^{m_*}\mathsf y_*^{4/d}\). \(\mathsf X\) is finite and continuous because \(w\) is in the class. In (12) \(\nu\le m\) if and only if \(m\le m_*\), and \(\nu\le m_*\), so Hölder's inequality in time on a unit interval applies.
* Step 3: all terms of \(G_w\) are covered, for \(4/d=4\) and for \(4/d=2\). (13) is right.
* Step 4: after multiplication by \(\langle\tau\rangle^{b'}\) the four sums give \(\tau^{-1}\mathsf m\), \(\tau^{1-b'}\mathsf m^2\), \(\tau^{4-\kappa}\mathsf m\), \(\tau^{4-b'}\mathsf m^2\). So \(\kappa>4\) and \(b'>4\) are used. For \(M\ge10\): \(\kappa\ge5.75\), \(b\ge4.75\) (d = 1), \(\kappa\ge5.5\), \(b\ge4.5\) (d = 2). For the boundary term \(b'>3\) is enough.

A second derivation is in Section 4.1.

*(c)* Both inclusions are right. "Exactly" is justified: every solution on \([-1,0)\) with (9), \(z^*\in\mathcal P_M\) and \(\|z^*\|_{X_M}<\varepsilon\) has its datum in \(\mathcal M_\varepsilon\), without any condition on the distance of the datum from \(S(-1)\).

*(d)* I read [BW] at Numdam. Theorem 1′ (p. 200) with (1.23) to (1.25) is quoted correctly: given \(A\) there is \(A_1\) such that for \(\phi\in\mathcal P_{A_1}\) there is a blow-up solution \(u=\tilde R+z_\phi+w\) on \([-\delta,0]\), \(w\in C([-\delta,0];X_A)\), \(\|w(t)\|_{X_A}\le|t|^A\) for \(|t|\to0\). (1.8) is printed with the phase \(\frac{|x|^2-4}{4it}\); for equation (1) it must be \(\frac{i(|x|^2-4)}{4t}\), as the addendum says, and then \(\tilde R\) is \(S\) up to the constant phase of \(t^{-d/2}\). \(B\ge5\) gives (9) with \(\varrho=B>4\).
*Density.* The functional is a distribution supported at \(0\). \(\int|p(\xi)|^2\langle\xi\rangle^{-2M}d\xi<\infty\) forces \(\deg p<M-\frac d2\). The splitting into real and imaginary parts is compatible with \(\mathcal P_M\). A dense subspace meets an open ball in a dense subset of the ball, and (N2) carries the density over to the data. Right.

### Proposition 2
\(D\Lambda(h)=(1-\pi)-DG(\pi h)\pi\) is the identity on \(Z_0\), so it is onto. \(D\Lambda_N(h)X_N\) is a dense subspace of the finite-dimensional space \(Z_0\), so it is \(Z_0\). \(\Lambda_N\) is a composition with a bounded inclusion, so it is real-analytic. \(\mathcal C\) is an isomorphism of \(X_N\), and \(Q\in\mathcal S\). Right for every integer \(N\ge M\).

### Lemma 3
(16) and (17) are right. Each derivative in \(p\) costs 2 in the index, because of \(|x|^2\) and \(y\cdot\nabla\); the induction in Step 1 starts with a loss of 2 for continuity in the operator norm. In Step 2 \(\partial_{p_i}E\) and \(D_kE\) are both \(C^{j-1}\). So \(E\in C^j\) from \(X_{n+2j}\) to \(X_n\), and in Theorem D \(N\ge M+2j\) is exactly what the proof needs. The parameter domain is convex, so the line integrals make sense.

### Lemma 4
The composition law (by hand, and checked symbolically) is
\[ p\circ p'=\big(\theta+\theta'-\mu\,w'\!\cdot a+\beta'\mu^2|a|^2,\ \mu\mu',\ a+\tfrac{a'}\mu,\ w+\mu w'-2\beta'\mu^2a,\ \beta+\mu^2\beta'\big). \]
It has no poles for \(\mu>0\) and is defined for all parameters. So the parameters form a global group, and there is no problem with local groups or domains. \(\mathsf P\) is needed only for \(\mu^2-4\beta>0\) and \(g\ge\frac12\).
* (i) The three transformations in the table compose to (19). \(\frac{dt'}{dt}=\frac{\mu^2}{g^2}\) and \(-t'=(\mu^2-4\beta)(T-t)/g\). (23) and the extension to all solutions of the class are right: the factor \(\mu(t)^2\) of the nonlinearity is exactly \(\frac{dt'}{dt}\).
* (ii) \(\lambda=(T-t)/\nu\) and \(x(t)=x_0-(T-t)v\) are right.
* (iii) (21) follows from (7) and strong continuity at \(t=T\). In (22) the gradient of the phase is \(w(t)+2\beta(t)x-\frac{\mu(t)}2y=O(1+|y|)\), so \(\lambda\|\nabla\tilde S_p\|_{L^2}\to\|\nabla Q\|_{L^2}\).
* (24) is right and is a real-analytic change of parameters near \(p_0\).

### Theorem D
\(H\) is \(C^j\) by Lemma 3 with \(n=M\). \(\partial_{p_i}(\mathsf G_p^{-1}S(-1))|_{p_0}=-\mathsf D_iS(-1)\). The \(e_i\) are right, and their real span is the span of (8). \(\ker(1-\pi)=Y_0\) and \(E\cap Y_0=\{0\}\) make the vectors \((1-\pi)e_i\) independent. The implicit function theorem gives \(\mathsf p\in C^j\). The equivalence \(k\in\bigcup_{p\in P}\mathsf G_p\mathcal M\iff H''(k)=0\) holds for \(k\in\mathcal V\), because \(\mathsf G_p^{-1}k\in V'\) there. \(\mathcal V\) can be made smaller after \(P\) is fixed.
Codimension: \(2M+6-5=2M+1\) and \(M(M-1)+8-7=M(M-1)+1\). For M = 8 this is 17 and 57, for M = 10 it is 21 and 91.

*Remark on the tangent space.* In both notes the further conditions vanish on \(N_0\). \(\mathrm{Re}\int Q\bar h=\mathrm{Re}\int Q\,\overline{P_0h}\) follows from \(\mathrm{Im}\int(h-P_0h)\,\overline{iQ}=0\), and \(\int Q\rho=\frac12\int|y|^2Q^2\ne0\). So the statement on the mass is right. "Of second order" is right, because \(z^*\) is a Lipschitz function of the datum (see the formula for \(f\) in (N2)) and \(\mathsf p\) is \(C^1\).

### Theorem E
*Order of the choices:* \(P,\mathcal V_0\) (Theorem D), \(\varepsilon_C\) (Theorem C), \(\varepsilon\), then \(\mathcal V\). There is no circle.
*Step 1* uses Lemma 4(i) for solutions in \(L^2\) and Theorem C(b) with \(\delta=1\). It needs no regularity of \(u_0\). *Step 2* uses the continuity of \(z^*\) and of \(\mathsf p\), and (10). Both are right.

*Closeness of the parameters* is written in the definition of \(\mathsf B(M,\varepsilon)\), in the sentence after it and on the first page. So it is an open assumption, not a hidden one.

*Independence of the choices.* Let \((\varepsilon,\mathcal V)\), \((\varepsilon',\mathcal V')\) be two choices for the same \(M,N\), possibly with different \(P,P'\) and \(j,j'\). If \(u_0\) is close to \(S(-1)\) and \(u_0\in\mathsf G_p\mathcal M\), \(p\in P\), then \(p=\mathsf p(u_0)\) is close to \(p_0\). So \(p\in P'\), and Step 2 gives \(\mathsf B(M,\varepsilon')\). Hence both sets agree near \(S(-1)\).

*Uniqueness of the parameters.* It holds even without the condition \(|p-p_0|<\varepsilon\), if \(\theta\) is taken modulo \(2\pi\). Let (25) hold with \(p\) and \(\hat p\). \(\tilde S_p\) has constant norm and tends weakly to \(0\), so \(\tilde u\) has no limit in \(L^2\) at \(T\); hence \(T=\hat T\). Then \(\tilde S_p-\tilde S_{\hat p}\) converges in \(L^2\), and its limit is its weak limit \(0\). Now \(\lambda^{d/2}|\tilde S_p|(t,x_0+\lambda y)=Q(y+\nu v)\) for all \(t\). Comparing the moduli gives \(x_0,\nu,v\), and then the phase.

*Part 2.* \(S(t_1)=\mathsf G_{\mathsf q(t_1)}S(-1)\) is right. For \(\hat p=p(-1+h)\circ\mathsf q(t'(-1+h))\) I checked symbolically that \(T(\hat p)=T-h\) and that \(x_0,\nu,v\) do not change. The case \(h<0\) is covered, because \(\tilde u,\tilde S_p,\tilde z\) are extended to times before \(-1\). \(R\mathsf G_{(\theta,\mu,a,w,\beta)}=\mathsf G_{(\theta,\mu,Ra,Rw,\beta)}R\) is right, and the norms are invariant as defined in Section 1.1.

### First page
I compared every sentence with Theorems C, D, E and with the statements of Theorem F, Corollaries 5 and 7 and Proposition 8. The numbers 21, 91, 11 and the ranges of \(M,N,j\) agree. "Only the phase rotations are added there, in a remark" is right ([S1, Section 6.5], [S2, Section 8.1]). "From the notes they use only the facts listed in Section 1.3" is right for the proofs of Theorems C, D, E; the remark after Theorem D uses a few more facts and says so. The only imprecise phrase is F1.

## 4. Second derivations

### 4.1 Theorem C(b), the most critical step

Let \(w=(\tilde u-u)^\sharp\) and \(y_\sigma:=\|w(\sigma)\|_{L^2}\). By (9) and (10) \(y_\sigma\le K\sigma^{-b'}\) for large \(\sigma\).

*(i) Local bound by a contraction instead of a continuity argument.* On \([\sigma,\sigma+\vartheta]\) \(w\) solves
\[ w(s)=e^{(s-\sigma)A_0}w(\sigma)+\int_\sigma^se^{(s-s')A_0}i\mathcal D(w)(s')\,ds',\qquad|\mathcal D(w)-\mathcal D(w')|\le C(1+|w|^{4/d}+|w'|^{4/d})|w-w'|,\quad\mathcal D(0)=0, \]
because \(Q+\eta_1\) is bounded. The right side is a contraction on the ball of radius \(C'y_\sigma\) in \(L^\infty L^2\cap L^{m_*}L^{2m_*}\), if \(\vartheta\) is small (independent of \(\sigma\)) and \(y_\sigma\) is small: the Lipschitz constant is at most \(C(\vartheta+y_\sigma^{4/d})\). By the uniqueness in Section 1.1 its fixed point is \(w\). After \(1/\vartheta\) steps
\[ \|w\|_{L^\infty([\sigma,\sigma+1];L^2)}+\|w\|_{L^{m_*}([\sigma,\sigma+1];L^{2m_*})}\le C\,y_\sigma . \]

*(ii) Source.* The pointwise bounds of Step 3 and interpolation between the two norms in (i) give \(\int_k^{k+1}\|G_w\|_{L^2}\le C(k^{-2}+y_k)y_k\) and \(\int_k^{k+1}\|P_0iG_w\|_{L^2}\le C(k^{-\kappa}+y_k)y_k\).

*(iii) Discrete equation.* Let \(\mathcal U=U(1)\) and \(w_k=w(k)\). Then \(w_{k+1}=\mathcal Uw_k+R_k\) with \(\|R_k\|\le C(k^{-2}+y_k)y_k\), \(\|P_0R_k\|\le C(k^{-\kappa}+y_k)y_k\), and
\[ w_k=\mathcal U^{-J}w_{k+J}-\sum_{j=0}^{J-1}\mathcal U^{-1-j}R_{k+j}. \]
On \(N_0\) we have \(A^4=0\), so \(\|\mathcal U^{-j}P_0\|\le C(1+j)^3\); and \(\|\mathcal U^{-j}P_c\|\le C\). The first term is \(O(J^{3-b'})\to0\).

*(iv) Conclusion without weights.* Let \(Y_k:=\sup_{i\ge k}y_i\) (integers \(i\)). Then
\[ y_i\le C\,\theta_i\,Y_i,\qquad\theta_i:=\sum_{j\ge0}\Big[(i+j)^{-2}+(1+j)^3\big((i+j)^{-\kappa}+Y_{i+j}\big)\Big], \]
and \(\theta_i\) is non-increasing. So \(Y_k\le C\theta_kY_k\). Since \(\kappa>4\) and \(\sum_jj^3Y_j<\infty\), we have \(\theta_k\to0\). Hence \(Y_k=0\) for large \(k\), and \(\tilde u=u\) by uniqueness. \(\square\)

This confirms the conditions of the text. What is needed is \(\kappa>4\) and \(\sum j^3Y_j<\infty\); for a power rate the latter means \(b'>4\). The exponent 4 is natural for this argument: the model equation \(x''''=x^2\) (a nilpotent chain of length 4 with a quadratic term) has the decaying solution \(x=840\,\tau^{-4}\). This says nothing about (1) itself.

### 4.2 Transversality and codimension in Theorem D, without (N5) on \(Y_0\)

*Transversality from (N3).* Let \(h\in Y_0\). Apply (N3) to the solutions that belong to \(f=sh\), divide by \(s\) and let \(s\to0\): \(\|e^{-|y|/4}U(\tau)h\|_{L^\infty}\le C\langle\tau\rangle^{-\kappa}\) with \(C\) independent of \(\tau\). For \(e\in E\subset N_0\) the function \(U(\tau)e=\sum_{j\le3}\tau^jA^je/j!\) is a polynomial in \(\tau\) with values in the finite-dimensional space \(N_0\). It tends to \(0\) in the norm \(\|e^{-|y|/4}\cdot\|_{L^\infty}\) only if \(e=0\). So \(E\cap Y_0=\{0\}\).

*Codimension by counting conditions.* By the remark after Theorem D the tangent space is described by the \(2M\) or \(M(M-1)\) flatness functionals and by \(h\mapsto\mathrm{Re}\int Q\bar h\). The flatness functionals are linearly independent and vanish on \(N_0\). The last functional has the value \(\int Q\rho\ne0\) at \(\rho\in N_0\). So all of them are independent, and the codimension is the number of the flatness conditions plus one.

*Consistency for two values of M.* \(c(12)-c(10)=4\) for d = 1: the derivatives of order 10 and 11, two complex numbers. \(c(12)-c(10)=42\) for d = 2: the orders 9 and 10, \(10+11=21\) complex numbers. This agrees with the fact, which follows from Theorem C, that near \(S(-1)\) the manifold for \(M=12\) consists of the data on the manifold for \(M=10\) with \(z^*\in\mathcal P_{12}\) small in \(X_{12}\).

### 4.3 The bound \(\|U(\tau)P_c\|_{L^2\to L^2}\le C\) for d = 1

[S1] gets it from the distorted Fourier transform. The short argument of [S2, Lemma 1.6] works for d = 1, too. Write \(f=a+ib\). \(L_-\ge0\) has the kernel \(\mathbb RQ\); \(L_+\ge0\) on \(Q^\perp\), because \(L_+Q_1=-2Q\) and \(\int QQ_1=0\). On \(\{P_0f=0\}\) the form \((L_+a,a)+(L_-b,b)\) is coercive in \(H^1\): the weak limit of a minimising sequence would satisfy \(a=-\frac c2Q_1+c''Q'\), and \((a,y^2Q)=(a,yQ)=0\) gives \(c=c''=0\); \(b=c'Q\), and \((b,\rho)=0\) gives \(c'=0\). The form is conserved, so \(U(\tau)P_c\) is bounded in \(H^1\) uniformly in \(\tau\in\mathbb R\), by duality in \(H^{-1}\), and by interpolation in \(L^2\).

## 5. Attempts to break the statements

* *\(S\) itself:* \(z^*=0\), \(p=p_0\). It is in \(\mathcal M_\varepsilon\) and \(\mathcal B\).
* *Symmetric copies \(\tilde S_p\), \(p\ne p_0\), zero regular part:* in \(\mathcal B\) with \(\tilde z^*=0\). They are not of type (9). If \(T\ne0\), \(\tilde S_p\) is regular at \(t=0\) or blows up earlier. If \(T=0\) and one of \(x_0,\nu,v,\theta\) differs from its value for \(S\), then \(\tilde S_p-S\) does not converge in \(L^2\). So they do not contradict Theorem C(b).
* *Time translates \(S(\cdot+h)\), blow-up at another time:* the parameter of the datum is \(\mathsf q(-1+h)\) with \(T=-h\). Consistent with Theorems D and E.
* *Another blow-up point:* \(a\) and \(w\) give every \(x_0\) and every velocity near \(0\). Consistent.
* *\((1+s)S(-1)\):* not in \(\mathcal B\) for small \(s\ne0\). For \(s<0\) the mass is too small. For \(s>0\) conservation of mass would give \(\|\tilde z^*\|_{L^2}^2\approx2s\|Q\|_{L^2}^2\), but \(\|\tilde z^*\|\le Cs\). This agrees with the tangent space.
* *Rough \(\tilde u\):* a solution that is only in \(L^2\) and satisfies (9) is covered by (b); the proof uses no regularity.
* *Large regular part, distant parameters:* excluded by the definition of \(\mathsf B(M,\varepsilon)\); see F1 and F3.

None of these contradicts a statement.

## 6. Computations (programs and logs in the folder `checks/stability-addendum-audit-a`)

*Exact (sympy), d = 1 and 2, `check_sym.py`:* composition law, associativity, inverse; (19) from the three transformations; \(t'(T)=0\); \(-t'=(\mu^2-4\beta)(T-t)/g\); \(\frac{dt'}{dt}=(\mu/g)^2\); \(x(T)=x_0\); \(\lambda=(T-t)/\nu\); the velocity; (24); \(\mathsf q(t_1)\); \(T(\hat p)=T-h\); \(x_0,\nu,v\) of \(\hat p\); \(t'(T)=0\) for (26). All hold.

*Numerical (an illustration, not a proof):*
* `check_pde.py`, 40 digits, random \(p\), differences of order 8. The relative residual of (1) for \(\mathsf G_{p(t)}u(t')\) is at most \(3\cdot10^{-20}\) for \(u=S\) and \(u=e^{it}Q\), d = 1 and 2. For the linear flow (23) and for (4) to (6) it is at most \(2\cdot10^{-21}\). (20) holds to \(10^{-34}\).
* `check_dirs.py`: the \(e_i\) agree with finite differences of \(p\mapsto\mathcal C^{-1}\mathsf G_p\mathcal CQ\) to \(2\cdot10^{-12}\) (d = 1). The functions (8) are linearly independent. \(\int Q\rho=\frac12\int|y|^2Q^2=0.83913\) (d = 1), \(6.9474\) (d = 2).
* `check_linear_d1.py`, d = 1: \(\|U(\tau)P_c\|\le3.1\) at the tested times up to \(\tau=128\), and \(\|U(\tau)P_0\|/\langle\tau\rangle^3\to4.32\). For a smooth regular part that vanishes to order 10 the local decay of the linearised solution and its \(L^2\) distance from the free solution have measured exponents near 6. For \(M=10\) the text claims at least 5.75 and 4.75. For order 4 the measured local exponent is near 3 (the formula for \(\kappa\) with \(M=4\) gives 2.75).

## 7. Limits of this audit

* (N1) to (N5) were compared with [S1] and [S2]. The notes themselves were not audited again, except that I also derived the bound in Section 4.3 and read the proof of [S2, Lemma 1.6].
* The proof of [BW, Theorem 1′] was not checked. In my part it is used only in Theorem C(d).
* The proofs in Sections 5 to 7 belong to the other referee.
