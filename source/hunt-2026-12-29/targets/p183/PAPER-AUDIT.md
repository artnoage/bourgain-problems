*Written by an independent AI agent (Grok Bot using Grok Build) about the version of the paper with the sha256 given below. The corrections F1 to F5 are made in the present version of `papers/p183-lipschitz-density-of-states-anderson-bernoulli.tex`; F6 concerns an internal list. No human has checked the proof or this report.*

# Audit of the paper P183: Lipschitz density of states of the Anderson–Bernoulli model at small coupling

30 December 2026. Referee report written by an AI model (Claude Opus 5.6). No human has checked this report.

**Object.** `p183-lipschitz-density-of-states-anderson-bernoulli.tex`, sha256 `6e08ca30fda31d858fe5a9303003b3ad47edb1b6031fbaaa7e6bc0e6b7683097`, 38 pages. I compiled it: no undefined reference, no overfull box, and the text is identical to that of the supplied PDF. Line numbers refer to the .tex, statement numbers to the PDF. Notation is that of the paper: \(\Lambda=1/\lambda\), \(u(g)=2\log\|g\|\), \(\mathrm{PB}(R)\) is the pair bound of Section 8.

## 1. Verdict

| Statement | Verdict |
|---|---|
| Theorem 1 (density of \(\nu_E\), bounds in \(L^2\) and \(L^4\), uniqueness) | **VALID** |
| Theorem 2 (Lipschitz bound) | **VALID** |
| Theorem 3 (\(C^1\), formula for the derivative) | **VALID** |
| The paper as a whole | **VALID WITH MINOR FIXES** |

I re-derived every lemma, proposition and theorem, including the appendix, before I opened the notes, the two earlier audits and CHECK.md. I found no gap, no circular choice of constants and no hidden dependence on \(\lambda\), \(E\) or the arithmetic of \(\lambda\). The two parts of the proof fit together: each result of Sections 3–6 is used later in the form and in the range in which it is proved. The fixes concern credits and housekeeping. No statement, constant or proof has to change.

## 2. Findings

### To be corrected

**F1. Credit for the passage from close products to equal products (l. 179 and l. 815).** The paper credits this step to Hokanson [H1] alone. The draft of Kittle and Kogler [KK2], dated 19 December 2026, contains the same step in the proof of its Proposition 2.1: products that are close at scale \(e^{-n^A}\) coincide at a nearby algebraic tuple. *Seriousness:* wrong as a statement about sources, no effect on the proof. *Corrected text, l. 179:*

> The passage from close products to equal products at an algebraic parameter in Section 6 is from [KK2, proof of Proposition 2.1] and [H1].

*Corrected text, l. 815:*

> The passage from close products at the given parameters to equal products at one algebraic point is due to Kittle and Kogler [KK2, proof of Proposition 2.1] and to Hokanson [H1, section "Product entropy at polynomial depth"], for general finitely supported measures. In both texts the algebraic point comes from a lower bound for the positive minimum of an integer polynomial, and the products at this point are controlled with the help of Breuillard's height gap theorem.

**F2. Credit for the oscillation lemma (Section 9.3, l. 1174–1216, and l. 181).** Lemma 28 and its proof come from the paragraph "Oscillation" in the section "Cancellation in one frequency band" of [H1]: the same statement for \(e^D\le|Q|\le e^{12D}\), the same cut-offs at \(D/10\), \(D/20\) and \(e^{-D/8}\), the same Fourier inversion in the norm variable. The paper credits [H1] for Section 10 and [H2] for the twisted operator, but nobody for Lemma 28. *Seriousness:* credit only. *Text to add after the proof:*

> Lemma 28 and its proof follow the paragraph "Oscillation" in [H1, section "Cancellation in one frequency band"]. New are the explicit dependence on \(\lambda\) and the fact that only \(\mathrm{PB}(80D)\) is used about \(\nu\).

**F3. Hochman and Solomyak are missing (l. 168).** The paragraph on Furstenberg measures explains the threshold \(h>2\chi\) without its origin. *Seriousness:* omission in the literature section. *Text to add:*

> The number \(h/(2\chi)\) goes back to Hochman and Solomyak: under a Diophantine condition the stationary measure has dimension \(\min(1,h/(2\chi))\) (Invent. Math. 210 (2017), no. 3, 815–875; arXiv:1610.02641v2).

**F4. The spectral gap theorem behind [Bo14a] is not named (l. 162).** Bourgain says that it is due to Bourgain and Yehudayoff and adapts arguments of Bourgain and Gamburd. *Seriousness:* minor. *Corrected last sentence of the paragraph:*

> The proof uses a spectral gap theorem of Bourgain and Yehudayoff, which carries the method of Bourgain and Gamburd over from SU(2) to SL\(_2(\mathbb R)\) and needs arithmetic information on \(\lambda\); see [Bo14a, Section 0].

**F5. Provenance (l. 1687).** "The present text itself has not been audited" must be updated.

**F6. CHECK.md describes another file.** It certifies a .tex with sha256 `4605b12d…` and a PDF with `41f5d032…`. The files I was given have `6e08ca30…` and `9067010f…`. This audit covers the latter. CHECK.md should be regenerated, and the difference between the two versions should be known.

### Optional

- **O1 (l. 1067).** Kittle and Kogler describe their Lemma 2.1 as a form of a criterion of Spadaro, developed further by Kinnunen, Kurki and Mudarra. One could say so.
- **O2 (l. 815).** With a non-explicit absolute constant, the core of Proposition 17 is a case of Breuillard's uniform spectral gap in \(\ell^2\) (arXiv:0804.1395v1, Corollary 1.6). The explicit elementary proof in the paper is still of value.
- **O3 (l. 127).** An example shows that Theorem 1 also needs small \(\lambda\). For \(\lambda=\frac12\) and \(E\in\{\frac12,\frac32,\frac52\}\) both letters lie in \(\mathrm{SL}_2(\mathbb Z)\), so the group is discrete and \(\nu_E\) is singular (by the main theorem of [H1] and its remark on discrete groups).

## 3. The points of special care

### (a) The interface between the two parts

| Result | Used in | Form and range needed there | Agrees |
|---|---|---|---|
| Prop 6(a), coordinates | Lemma 20(b); Prop 21; Section 11.3 | \(\lVert\mathsf g\rVert\le2\Lambda^{1/3}\), letters of norm \(\le1+C_0\lambda^{1/3}\), all \(\lvert E\rvert\le2+\lambda\) | yes |
| Prop 6(b), \(\mathbb E\lVert W_n\rVert^{-1}\) | Lemma 20(a); finiteness of the stopping time for \(\Pi\) | \(n=\lceil\Lambda^3\rceil\); \(n\to\infty\) | yes |
| Prop 6(c), bounds for \(L\) | Lemma 29; Section 11.4(a) | \(10D\le2nL\le\Lambda^{10}D\); \(0.14D_i/L\le C\Lambda^2D_i\) | yes |
| Prop 14, characters | Prop 21, Step 1 | time \(\lceil\Lambda^{1/3}\rceil\), supremum norm, conjugated letters, \(\Lambda^{130}\le\lvert n\rvert\le\exp(\frac12\Lambda^{1/100})\) | yes |
| Prop 15, base bound | Lemma 20(a) | inverse letters, time \(\lceil\Lambda^3\rceil\), arcs of length \(8\exp(-\Lambda^{1/100})\) | yes |
| Cor 16 | Prop 21, Step 3; Prop 23, Step 3 | for \(\mathsf g_*\nu\) and for \(\nu\), arcs of mass \(\ge\frac12\) | yes |
| Prop 19, no concentration | (11.7) only | forward product, operator norm, \(m=l_0\ge\Lambda^{122}\), radius \(3^{l_0}e^{-j_0}\le\exp(-l_0^{11/2})\) | yes |

The inverse and the transposed letters are conjugate to the letters by the isometries \(\mathsf S\) and \(\mathsf D\), so all results and the pair bound pass to \(\nu^*\) and \(\nu^t\). New letters stand on the right in \(\Pi W_l\) and on the left in \(W_l^t\Pi^t\), as stationarity requires in each place.

### (b) Order of the constants, and the arithmetic of \(\lambda\)

The order is: \(c_0,C_0,m_0\); then the exponents \(6,13,8,26,25,26,11\) of Sections 7–11; then \(C_3\); then \(N_1,M_0,M\); then \(\lambda_0\). \(M\) enters the conditions of Sections 9–11 only through \(\log M=O(\log\Lambda)\), so \(C_3>32\cdot61\) can be chosen without reference to \(M\). There is no circle. The statements "for small \(\lambda\)" are uniform in \(N\), \(j\), \(D\) and \(E\), so the infinite induction does not use up \(\lambda_0\).

For the coincidences, let \(\mathcal S\) be the set of words whose products lie in one ball of radius \(e^{-m^{11/2}}\). Lemma 18 shows that *all* words of \(\mathcal S\) give the same product at *one* complex point with \(\lambda_*\ne0\). There Proposition 17 bounds the probability by \(e^{-c_0m}\), with the same \(c_0\) at every complex point. The given \(\lambda\) enters only through the factor \(|\lambda|^{3m^2}\ge e^{-3m^3}\). This is why \(m\ge\log(1/\lambda)\) is needed, and \(l_0\) satisfies it. The distance from \(\lambda\) to algebraic numbers never occurs, so a \(\lambda\) extremely close to a number with many coinciding words is harmless. The degenerate cases of Lemma 18 (a constant polynomial, a constant resultant, quotient ring \(0\), common factor \(\lambda^{k_0}\)) are all treated. I checked the degrees \(2m^2,3m^2,8m^2\) and the use of Cramer's rule.

### (c) The spectral gap in a window

The gap (Prop 12) is an inequality for every function with spectrum in the window. Its proof uses words of length \(Cs^{-1/8}(\log R_2)^2\) and the matrices \(\mathsf u,\mathsf v\), which do not depend on \(E\). The energy enters Prop 14 only through \(\|\mathsf g\|\le2\Lambda^{1/3}\), the bound \(3\) for the norm of the letters, and the distance \(O(\lambda^{1/3})\) between the averaging operator and a unitary average. The inequalities that decide are:

| Needed for | Inequality |
|---|---|
| lower end of the window | \(130/4=32.5>32\) |
| upper end of the window | \(1/100<1/32\) |
| gain against comparison error | \(\frac14+\frac5{100}=\frac3{10}<\frac13\) |
| decay after \(\Lambda^{1/3}\) steps | \(\frac13-\frac3{10}=\frac1{30}>\frac1{100}\) |

### (d) The induction over scales

*Start.* \(\mathrm{PB}(N_1)\) follows from Prop 21. *Step.* \(\mathrm{PB}(R)\) gives \(\mathrm{PB}(R^2/4)\): for radii down to \(e^{-3R^2/4}\) only bands \(N\le\frac34R^2\) occur, and for them \(N^{1/2}\le R\). *Closing.* Prop 23 gives \(\|f_r\|_2^2\le C\Lambda^{133}M_0^2=C\Lambda^{2C_3+683}\), and \(M^2=\Lambda^{2C_3+800}\) is needed. The output contains \(M_0\), not \(M\), so nothing deteriorates. In \(L^4\) the exponents are \(\frac34(2C_3+683)<2C_3+800\).

In Prop 23 I checked the covering, \(\mathbb P(T<\infty)\le80\rho t\), the absence of mass loss, the distortion bound, both cases \(\gamma_k\ge r^2\) and \(\gamma_k<r^2\), and the constants \(16000\), \(32000\), \(128000\).

### (e) The entropy argument

| Quantity | Value | Needed |
|---|---|---|
| surplus at the start | \(\ge0.99\,c_0l_0\) | – |
| loss per step | \(3b\), \(b=l_0^{1/2}\) | – |
| number of steps | \(\le\Lambda^{12}\log N\le\lambda b\) | total loss \(\le3\lambda l_0\) |
| room at the end | \(3j_{i_*}\le0.03\,c_0l_0\) | \(<0.7\,c_0l_0\) |
| scale after removing the increment | \(j'-\frac12D_i\ge t_i-4.75D_i\) | \(\ge j_i=t_i-5D_i\) |
| exceptional probability per step | \(e^{-b}+CN^2e^{-b}+3Me^{-b/16}+e^{-b/5}\) | \(\le e^{-b/20}\) |
| smoothing gain | \(CM(e^{-b/4}+e^{-\lambda^{26}D})\), \(\lambda^{26}D\ge\Lambda^{23}b\) | \(\le e^{-b/23}\) |
| final exponent | \(b/23\ge\frac1{46}N^{1/32}\) | \(\ge N^{1/33}\) |

Four places looked dangerous and are correct.

1. The full law of \(W^+\) is used to count heavy cells, but the probability is estimated only on the part with large surplus. The factor \(e^{\Gamma}\) cancels between (11.10) and (11.11).
2. The increment stops at a random time. The proof sums over all lengths \(s\le N^2\), and for fixed \(s\) the increment is independent of the past.
3. Directions near which \(\nu^t\) is dense are excluded with a stationary point \(Y_l\), first for fixed \(l\), then by a union over \(l\le N^2\).
4. In Lemma 29 the restriction to the good event is dropped only after squaring. So Lemma 28 is applied to a full expectation.

### (f) From the density to the integrated density of states

The signs in the Schur complement, the recursion for \(a_j\), the independence of \(V_j,\theta_j,\theta_j'\), the weak limit and the null boundary are right. The jump at \(\pm(2+\lambda)\) is excluded correctly. \(E\mapsto f_E\in L^2\) is continuous because the tail bound is uniform in \(E\) and the Fourier coefficients are continuous by uniqueness. At \(E=2+\lambda\) the function \(F_E*F_E\) is continuous with support in \([0,2]\), so it vanishes at \(2\) and at \(2+2\lambda\), and \(\mathcal N'=0\) there. As a check of the formula, \(\lambda=0\) gives Cauchy laws and \(\mathcal N'(E)=1/(\pi\sqrt{4-E^2})\), the free density.

### (g) Uniqueness

Lemma 20(c) proves it for small \(\lambda\) and \(|E|\le2+\lambda\), as stated in Theorem 1. It is true for all real \(E\) and \(\lambda\ne0\): \(\mathsf u\) and \(\mathsf v\) are unipotent with different fixed directions. So the group is not compact, and a finite invariant set of directions would be fixed pointwise by powers of both, which is impossible. Furstenberg's theorem applies.

## 4. Check statement by statement

All entries are correct; the right column names what I verified.

| Statement | Verified |
|---|---|
| Section 2, (2.1)–(2.18) | matrix identities, singular directions, \(\delta_w\), conjugation, Taylor bounds, martingale |
| Lemma 4, Lemma 5 | constant \(\frac1{36}\); three disjoint translates in both cases |
| Prop 6 | (3.1), both cases, \(E<0\); \(5184\), \(10368\), \(20736\) |
| Lemmas 7, 8, Prop 9 | parities, length \(10nk^2\), \(\frac68(1+\frac2{31})^3<0.92\), choice of \(k\) and \(n\) |
| Lemmas 10, 11, Prop 12 | \(\frac1{140}-\frac1{700}>\frac1{280}\); commutator bound; sum over dyadic blocks |
| Lemma 13, Props 14, 15, Cor 16 | both operators; Steps 1–4; Fejér kernel; \(130+\frac23<131\) |
| Prop 17, Lemma 18, Prop 19 | see 3(b) |
| Lemma 20 | \(\alpha=\lambda^3\); rate \(\ge\lambda^6\); Azuma with increments \(C\Lambda^6\) |
| Prop 21 | Jackson kernel, \(\varepsilon_2\delta^{-2}\to0\), supermartingale, \(C_3+137+132+\frac23<C_3+275\) |
| Props 23, 24 | see 3(d) |
| Lemma 25, Prop 26 | \(\lVert g\rVert\ge Z^{10\Lambda^3}\); \(8M^2\); van der Corput; rate \(\lambda^7/48\ge\lambda^8\) |
| Lemmas 27, 28 | \(\sup\lvert p_w\rvert=\lVert w\rVert\); three ranges of \(\zeta\), \(\mathrm{PB}(80D)\) is exactly what is needed |
| Lemma 29 | \(\lvert\mathrm{Err}\rvert\le Ce^{-N-0.9D}\); window \([3.98D,6.04D]\); range of \(Q\); loss \(CM^2\) from \(\mathrm{PB}(j)\) |
| Prop 30, Lemma 31, proof of Prop 22 | see 3(e) |
| Lemma 32, Section 12 | see 3(f) |
| Appendix, Props 33–35, A.4 | Følner step; 20 factors and \(40m\) letters; solvability; not used for the theorems |

The remark at the end of Section 8 on all fixed \(q<\infty\) is also correct.

**What P319 and P322 may use.** Besides Theorems 1–3, the proofs give two facts for all \(|E|\le2+|\lambda|\). For each fixed \(q<\infty\) one has \(\|f_E\|_{L^q}\le|\lambda|^{-4800}\) if \(|\lambda|\) is small in terms of \(q\) (end of Section 8). And \(\|f_E-S_{e^N}f_E\|_{L^2}\to0\) as \(N\to\infty\), uniformly in \(E\) (Section 12.4). These are the hypotheses (H.i) and (H.ii) of CONSEQUENCES.md.

## 5. Second derivations of the two most critical steps

### 5.1 No concentration, by another route

This replaces Prop 17 and Lemma 18 by two published theorems, and shows that \(E\) plays no role for exact coincidences.

**Step 1: \(E\) drops out.** Let \(\mathsf u=A_-A_+^{-1}\) and \(\mathsf v=A_-^{-1}A_+\) at a complex point with \(z=2\lambda_*\ne0\). Then \(A_-=\mathsf uA_+=A_+\mathsf v^{-1}\). So in every unitary representation \(T=\frac12(A_++A_-)\) satisfies
\[ T^2=A_+\,q\,A_+,\qquad q=\tfrac14(1+\mathsf v^{-1})(1+\mathsf u),\qquad \|T^{2k}\|\le\|q\|^k . \]
In \(\ell^2(\Gamma)\) the norm of \(q\) equals its norm in \(\ell^2(\langle\mathsf u,\mathsf v\rangle)\), by decomposition into cosets. It depends only on \(z\).

**Step 2: a uniform gap.** Let \(f\) be a unit vector, \(\alpha=\|f-\mathsf uf\|\), \(\beta=\|f-\mathsf vf\|\). As in Lemma 4, \(\|qf\|^2\le1-\frac1{36}(\alpha+\beta)^2\). The group \(\langle\mathsf u,\mathsf v\rangle\) is Zariski dense in \(\mathrm{SL}_2\), so it is not amenable. Breuillard's uniform gap (arXiv:0804.1395v1, Corollary 1.6, for \(\{1,\mathsf u,\mathsf v\}\)) gives \(\max(\alpha,\beta)^2\ge\varepsilon\) with an absolute \(\varepsilon>0\). Hence \(\mathbb P(W_m^*=g)\le(1-\frac\varepsilon{36})^{\lfloor m/2\rfloor/2}\) for all complex \((E_*,\lambda_*)\) with \(\lambda_*\ne0\). If \(\mathsf u,\mathsf v\) are free generators, for instance for transcendental \(\lambda_*\), the norm is explicit: \(\|q\|^2=\frac{27}{32}\).

**Step 3: from close to equal.** Let \(\mathcal S\) be the set of words with \(\|W_\omega-B\|\le r\). Consider \(\lambda t-1\) and the entries of \(W_\omega-W_{\omega'}\), \(\omega,\omega'\in\mathcal S\), as polynomials in \(E,\lambda,t\). Suppose they have no common zero in \(\mathbb C^3\). By the arithmetic Nullstellensatz of Krick, Pardo and Sombra (arXiv:math/9911094v1, Theorem 1, three variables) there are an integer \(a\ne0\) and integer polynomials \(g_i\) with \(a=\sum g_if_i\), \(\deg g_i\le12m^3\) and coefficients at most \(e^{Cm^4}\). At \(t=1/\lambda\), with \(\max(|E|,1/\lambda)\le e^{m^2}\), this gives \(1\le r\,e^{Cm^5}\), which is false for \(r=e^{-m^{11/2}}\) and large \(m\). So all words of \(\mathcal S\) coincide at one point with \(\lambda_*\ne0\), and Step 2 applies. \(\square\)

### 5.2 Why the surplus cannot get lost, by Shannon entropy

This is an averaged version of Section 11. It confirms all exponents, but not the exceptional probability \(e^{-b/22}\).

Fix \(\Pi\) and \(i\). Let \(W=W_{\tau_i}\), and let \(h\) be the increment. For simplicity take a fixed number \(s\le N^2\) of letters; conditioning on the true number changes each entropy by at most \(\log(N^2+1)\). Let \(H_j(X)\) be the entropy of the cell of \(X\) in a partition of \(\mathrm{SL}_2(\mathbb R)\) into cells of left-invariant size \(e^{-j}\). As in the paper, \(u(h)\le\frac12D_i\) and \(j'-\frac12D_i\ge j_i\).

1. *Chain rule.* \(H_{j'}(Wh)=H_{j'}(Wh\mid h)+I(\mathrm{cell}_{j'}(Wh);h)\).
2. *Old information.* Given \(h\), the cell of \(Wh\) confines \(W\) to boundedly many cells of level \(j'-u(h)\ge j_i\). So the first term is at least \(H_{j_i}(W)-C\).
3. *New information.* The cell of \(Wh\) determines the direction \(z_{Wh}\) up to \(e^{-u(h)}\), outside small probability. This direction is within \((MN)^Ce^{-u(h)}\) of \(z_h\). In turn \(z_h\) is within \(32M^2e^{-u(h)}\) of \(h^tY\) with probability at least \(\frac12\), where \(Y\sim\nu^t\) is independent of \(h\) and \(h^tY\sim\nu^t\). By \(\mathrm{PB}(\frac12D_i)\), \(\nu^t\)-typical arcs of length \(\rho\ge e^{-D_i/2}\) have mass at most \((MN)^C\rho\). So the second term is at least \(\mathbb E\,u(h)-C\log(MN)\).
4. *Depth.* \(u(Wh)\le u(W)+u(h)\).

Hence \(H_{j'}(W^+)-\mathbb E\,u(W^+)\ge H_{j_i}(W)-\mathbb E\,u(W)-C\log(MN)\): information grows at least as fast as depth. The difference is at least \(0.99c_0l_0-C\) at the start by Prop 19. At the end it is at most \(3j_{i_*}+C\log N\le0.04c_0l_0\), by counting cells. So the gains \(H_{j_i+D_i}(W_{\tau_i})-H_{j_i}(W_{\tau_i})\) add up to at least \(0.9c_0l_0\) over at most \(\lambda b\) steps, and one of them exceeds \(b\). \(\square\)

The paper replaces entropies by masses of single balls. That gives the same balance with probability \(1-e^{-b/20}\) per step, which is what a summable band estimate needs.

## 6. Attempts to break the theorem

| Obstruction | Why it disappears for small \(\lambda\) |
|---|---|
| Halperin, Simon–Taylor: \(\mathcal N\) is not Hölder of order above \(2\log2/\operatorname{arccosh}(1+\lambda)\) | The bound tends to \(\infty\) and is below \(1\) only for \(\lambda>\frac98\). It excludes \(C^k\) for large \(k\) at fixed \(\lambda\), which the paper does not claim. |
| Isolated eigenvalues of finite boxes | A box of length \(n\) has probability at least \(2^{-n}\) and fixes an eigenvalue only up to \(e^{-\gamma n}\), \(\gamma=O(\lambda^{1/3})\). The resulting Hölder exponent \(\log2/\gamma\) is large. |
| Singular \(\nu_E\) or \(d\mathcal N\) at large \(\lambda\) | This needs entropy at most \(2L\) or \(L\). Here the entropy is at least \(c_0\) per letter and \(L\le C_0\lambda^{1/3}\). The paper uses exactly this in (11.7). |
| Discrete groups (always singular) | If \(\langle\mathsf u,\mathsf v\rangle\) is discrete, then \(2\lambda\ge1\) by the Shimizu–Leutbecher lemma. The example \(\lambda=\frac12\) in O3 is a real obstruction, but not a small one. |
| Algebraic \(\lambda\) with many coinciding words | They lower the entropy from \(\log2\) to not less than \(c_0\), uniformly. |
| \(\lambda\) extremely close to such a number | See 3(b): distances to algebraic numbers do not occur. |
| \(E=0\) and other energies where the matrix at \(\lambda=0\) has finite order | No averaging over the rotation is used. The gap comes from \(\mathsf u,\mathsf v\), which do not contain \(E\). |
| The edges \(\pm2\), \(\pm(2-\lambda)\), \(\pm(2+\lambda)\) | One formula for \(\mathsf g\) covers them, with \(\lVert\mathsf g\rVert\le2\Lambda^{1/3}\). At \(E=2+\lambda\) the end of the support has local dimension \(\log2/(2\operatorname{arccosh}(1+\lambda))\). This allows an \(L^2\) density only for \(\lambda\le\frac14\) and an \(L^4\) density only for \(\lambda\le0.1087\). Both are compatible with a small \(\lambda_0\). |

## 7. Abstract, introduction and sources

No sentence of the abstract or the introduction is stronger than what is proved. The claim that the window of Prop 14 is empty for \(10^{-519}\le\lambda\le\frac12\) is correct. The overview and the table of constants agree with the proofs.

I compared these statements with the sources:

- **Bourgain:** the review of [Bo04] in zbMATH, arXiv:1101.2148v1, 1307.6867v1 and 1308.4562v1. All quotations are verbatim, and all theorem descriptions and equation numbers are right.
- **Hart–Virág** (1506.06385v1, Theorem 1), **Han** (2610.21268v2, Theorem 1.1), **J. Li** (1811.06484v2, Theorem 4.19), **Kittle** (2305.05757v4), **Breuillard–Gamburd** (0911.3022v1): right.
- **Hokanson** [H1], [H2] at commit 1c5569b: theorems, section titles and the statement that Bourgain's question remains open are right. See F2.
- **Kittle–Kogler** [KK1], [KK2] at commit 81a4abd: right as far as cited. See F1.
- **Paik–Shmalo:** the announcement 2612.37168v1 agrees with the text. The Zenodo record of [PS1] refused access from this machine, so I could not check the numbers of its Lemmas 3 and 4 myself. The earlier audit of the core note read them there.
- **P311:** Theorems 1 and 4, Section 5 and the remark on arcs are cited correctly.
- The journal data of all refereed entries agree with Crossref. An arXiv search found no earlier Lipschitz result for all small \(\lambda\).

After my own check I read both notes, both audits and CHECK.md. The changed constants listed there (\(c_0=\frac1{194400}\), \([3.98D,6.04D]\), \(32000\), \(128000\), \(16\rho,26\rho,27\rho\)) are correct in the paper. Both earlier audits agree with my findings on the mathematics.

## 8. Numerical tests (evidence only)

- **Formula of Theorem 3** against differences of \(\mathcal N(E)=\nu_E(\tan x>0)\): \(0.47393\) from both at \(\lambda=0.15\), \(E=1.9\); \(0.38275\) and \(0.38261\) at \(\lambda=0.3\), \(E=2\).
- **Parameters:** 186 inequalities between the parameters, with \(C=10^6\), \(c=10^{-6}\), \(C_0=100\), hold for \(\Lambda=10^{1000},10^{3000},10^{10000}\) and for \(N\) from \(N_1\) to far beyond. With \(C_3=1900\) exactly the conditions around \(b\ge\Lambda^{61}\) fail, as the paper says.
- **Linearisation in Lemma 29**, 3000 digits, 373 samples: error at most \(e^{-N-0.98D}\) (claimed \(Ce^{-N-0.9D}\)); window \([4.01D,6.02D]\).
- **Words of Lemma 8** up to \(k=61\): relative error at most \(0.126\,k^3\sigma\). **Lemma 10** for \(R\le64\): the smallest value is \(0.0113\), against the \(1/140\approx0.0071\) used in its proof.
- **Inequality (11.12):** largest quotient \(2.95\), allowed \(10\). **Lemma 4:** smallest gain \(0.059\), claimed \(1/36\approx0.028\).
- **Twisted averages** decay for \(\zeta\) from \(3\) to \(3000\), also at \(E=0\), \(2\) and \(2+\lambda\).
- **Bands of \(\nu_E\):** fast decay inside the band. At \(E=2+\lambda\) one has \(2L=\log2\) at \(\lambda\approx0.134\). Above this value the bands show no decay at the resolution used (\(2^{18}\) cells); for \(\lambda\le0.08\) they decay.
- **Discrete example:** at \(\lambda=\frac12\), \(E=\frac12,\frac32,\frac52\) the norm \(\|f_r\|_2\) grows with the resolution; at \(\lambda=0.45\) it is stable.

## 9. What this audit does not cover

- The correctness of the cited preprints. The paper uses none of their theorems. Section 5.1 of this report uses two published theorems, but the paper does not need them.
- [Bo04], [SVW98] and [ST85] themselves, which the authors have not seen either, as they say.
- An explicit \(\lambda_0\), better exponents, other site laws.
- The reason for the hash mismatch in F6.
- Author and referee are AI models. There is no formal verification and no human check.
