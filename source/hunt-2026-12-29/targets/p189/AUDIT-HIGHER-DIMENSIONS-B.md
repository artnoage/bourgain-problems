*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-HIGHER-DIMENSIONS.md` (Section 0 as far as it concerns Theorems 2 to 4, Section 6, and the statements about the nonlinear equation in Section 7). The finding F1 is corrected in the published version, and the remarks O1 to O5 are taken into account there. sha256 of the original report: 69ad8930b46bd9aec23693d4e14699cf08f474812337c360ce277a9b114d815c.*

# Audit B of `NOTE-HIGHER-DIMENSIONS.md`: the nonlinear equation

## 0. Object, scope, result

**Object.** `NOTE-HIGHER-DIMENSIONS.md` in its first version, 63770 bytes, sha256 e5ba19050c92e3b769df3c2ed6293f9cd8a32f149ae86263178d98c49b9945aa (checked). "l. 38" means line 38 of this file. [G], [M], [O], [H], [E], [S] are the companion notes.

**My part.** Section 0 as far as it concerns Theorems 2, 3, 4 (with the participation number, the table, \(\Theta_D\) and \(v_c\)), Section 6, and everything on the nonlinear equation in Section 7. I use Theorem 1 without checking it; the other auditor does that. So "VALID" below always means: valid if Theorem 1 is true and if the statements quoted from the companion notes are true.

**How I worked.** I went twice, line by line, through [G, Sections 5–8], [H, Sections 4 and 5] and [M, Sections 1–5] with the new sizes. I made my own list of the places where sizes are used before I compared it with the author's lists. I derived the exponents from Theorem 1, gave a second proof of Theorem 2 by another route (Section 4), ran numerical tests (Section 5) and searched the literature (Section 6). I did not look for other reports.

**Result.** I found no gap and no error in the theorems and proofs of my part. There is one finding, a sentence in the introduction that says slightly more than what is proved (F1).

## 1. Verdicts

| Item | Verdict |
|---|---|
| Theorem 2 (l. 38–42), with the exceptional set and the moments of \(t^*\) | VALID |
| Participation number (l. 44) | VALID |
| Table of exponents (l. 46–53) | VALID |
| \(\Theta_D\), \(v_c\) (l. 55–57) and Theorem 3 (l. 59–63) | VALID |
| Theorem 4 (l. 65–67) | VALID |
| 6.1 What is used (l. 293) | VALID |
| 6.2 Parameters (l. 295–303) | VALID |
| 6.3 Proof of Theorem 2 (l. 305–318) | VALID |
| 6.4 Proof of Theorem 4 (l. 320–324) | VALID |
| 6.5 Proof of Theorem 3 (l. 326–339) | VALID |
| 7.1–7.3, statements and credits on the nonlinear equation | VALID |
| Introduction (l. 3), sentence on the bounds of [M], [H] and [G] | VALID WITH MINOR FIXES (F1) |
| **The nonlinear part as a whole** | **VALID WITH MINOR FIXES** (one sentence of the introduction; nothing in the theorems or proofs has to be changed) |

## 2. Findings

**F1 (wording, minor). Introduction, l. 3.**

- *Text:* "The bounds of [M] and [H] for the moments and of [G] for the mass outside a ball are improved in the same way."
- *What is wrong:* only the speed and the length of the time interval improve. In Theorem 4 the width is \((\log\frac1s)^5\), while in [G, Theorem B] it is \(W(s)=(\log\frac1s)^4\). So for bounded densities with compact support Theorem 4 does not contain [G, Theorem B]. For the moments the power of \(\log\frac1s\) becomes larger, too: the proof gives \(C_0=(3a+7)D+1\) with \(a=\frac5\alpha\), in place of \((2a+5)D+1\) in [H] and \(13D+1\) in [M]. (The theorems leave \(C_0\) open, so this is not visible in the statement of Theorem 3.)
- *Seriousness:* minor. Theorem 4 itself states the correct width, and 6.5 the correct \(C_0\).
- *Corrected text:* "The bounds of [M] and [H] for the moments and of [G] for the mass outside a ball are improved in the same way, as far as the speed and the length of the time interval are concerned; the width \((\log\frac1s)^4\) in [G, Theorem B] becomes \((\log\frac1s)^5\), and the power of \(\log\frac1s\) in the bounds for the moments becomes larger."

**Optional remarks.** These are not errors.

- O1. 7.1, l. 347, "Whether \(M(t)\) stays away from 0": one could add "for general data". For bounded \(V\) and data with large nonlinear energy it does stay away from 0 ([KKFA], see Section 6 below); this is said in [G, Section 9.2].
- O2. 6.4, l. 320, "for the potential \(V/\varepsilon\)": for \(\varepsilon<0\) it is \(V/|\varepsilon|\), after the change of sign in [G, Section 8.1].
- O3. 6.5, l. 330: the property (N) in [M] is needed for centres with \(|x_i-b|\le(2K+1)r\). It would help to say that \((2K+1)r\le4(K+1)r=\frac R2\), so that the condition on the centres in Theorem 1 is satisfied. (6.3 says this for Theorem 2.)
- O4. 6.5, second bullet: the term \(C_D(R+1)\) at the end of [M, Section 5] is now of order \(L^3\) in place of \(L^2\). It is absorbed by \(L^{C_0}\), as before.
- O5. Table, l. 46: "known in this series" could be followed by "under (H) and (T)". For \(D=1\) and every distribution of compact support that is not concentrated in one point, [E] has the exponent \(\frac{13}{14}\).

## 3. Groups of questions that were examined in detail

### (a) All places where the sizes of \(K,R,\kappa,\theta,\gamma_0,\ell,T\) are used

New sizes: \(R\le\frac1{10}L^3\) (before: \(\frac1{10}L^2\)), \(\ell\le8L^5\) (before: \(8L^4\)), \(\gamma_0\ge L^{-30D/\alpha}\) (before: \(L^{-20D/\alpha}\)), and \(\log T=\frac14KL-\log8\) of order \(L^{(2D+1)/(D+1)}(\log L)^{-2D/(D+1)}\). My list:

| Place | What is used | With the new sizes |
|---|---|---|
| [G, Lemma 6] | \(12Dmn\theta\le\min\{\kappa,\gamma_0\}\), \(R-2Kr\ge r\), \((2K+1)r\le\frac R2\) | true |
| [G, Lemma 7] | \(\ell\ge8(2R+1)\) | true, \(\ell\ge40R\) |
| [G, Section 5.3], inner sets | nothing | – |
| [G, Lemma 8] | \(R-2Kr\ge r\), \(m=2pK+2\), \(n\mu\le1\), \(\varpi\le\frac12\) | true |
| [G, Lemma 9(i)] | sizes of \(\kappa\), \(R\) against \(m\), \(\log R\) | replaced by Theorem 1 and (6.2) |
| [G, Lemma 9(ii)] | \(\ell\ge40RL^2\) and \(L^2\le16R^2\) | true; this needs a *lower* bound for \(R\) |
| [G, Lemma 9(iii)] | – | replaced by [H, (4.3)], which needs \(n^{1/2}\theta\le1\) |
| [G, Lemma 10] | \(K\ge9\), \(m\le L\), \(pK+1\le L\), \(\gamma_0\ge L^{-C}\), powers of \(n\) at most \(\mu^{-1/16}\) or \(\mu^{-1/32}\), \(K(\lceil\log L\rceil-\frac14)-\frac1{16}>p+\frac12\) | true |
| [G, Section 7.2] | \(K_j\) monotone, \(2T_j\le T_{j+1}\), \(T_j\ge\mu_j^{-2}\), \(\log T_j=o(L_j^2)\), \(\log\frac1{\theta_j}\ge4\lceil\log L_j\rceil\log T_j\), \(\ell_j\le L_j^C\) | true, because \(1+\frac D{D+1}<2\) |
| [G, Lemma 11] | \(\mu^2T\to\infty\), \(X\le T^4\), \(r+1\le T^4\), \(r+2+\lfloor\frac\ell8\rfloor+R\le\ell\le\frac12T^2\), \(n\le\mu^{-1/(32(p+1))}\), \(n\mu\le\frac18\), \(\theta(n\nu)^{1/2}\le(1-2^{-1/2})\mu^{1/2}\) | true for small \(\mu\) |
| [G, Section 7.4], [H], end of Section 4 | lower bound for \(\log T_{j-1}\), \(T_{j+1}\le T_j^2\) | true |
| [G, Section 8.1] | \(n\le\mu^{-1/(32(p+1))}\), \(\lfloor\frac\ell8\rfloor+2r+1\le L^4\), \(6n^{3/2}\theta\le\frac34\mu^{p+1/2}\), \(\lvert\varepsilon\rvert\mathcal T(s)\le T\) | true with \(L^5\) in place of \(L^4\); the statement is changed accordingly |
| [H, (4.2)], [H, (5.1)], [M, (1.2)] | the lists of sizes | replaced by (6.2) and (6.3) |
| [M, Lemma 1] | \(R\ge(2K+2)r\), \(\Gamma\le\frac12\) | true |
| [M, Lemma 2] | \((6R+3)^Dp_0\) small | true, it is at most \(CR^{-D/2}\) |
| [M, (4.2)] | \(n,n_1,K\) at most powers of \(L\) | true |
| [M, after (4.5)], [M, end of Section 5] | \(R\le L^2\) in \(A_3C_U\) and in \(\eta^{-1}\) | exponent now \((3a+7)D\) |
| [M, 4.3] | \(R\le L^2\) in \(X_*\le L^5\) | now \(L^6\) |
| [M, 4.4] | \(R_i\le i^2\) in \(C_V\) | now \(i^6\) and \(3i^3\) |
| [H, Section 5], \(\Theta(s_i)\ge\frac13\Theta(s)\) | \(2^{-3/2}>\frac13\) | **the old argument fails**, see below |
| [M, Section 5], \(\eta(D(R+1)+1)\le1\) | \(C_U\ge4\), \(A_3\ge2eD(2R+3)\) | true for every \(R\) |

*Comparison.* No place is missing in the author's lists in 6.3, 6.4 and 6.5. A mechanical search of the companion texts for all lines that contain these sizes gave the same places. The bound \(R\le L^2\) is used only at the places marked in the table, each time only as "a power of \(L\)", and each time the text gives the new power. There is no place where \(R\le L^2\) is needed and only \(R\le L^3\) is true.

*The one old argument that fails.* In [H, Section 5] the inequality \(\Theta(s_i)\ge\frac13\Theta(s)\) follows from \(\log\frac1{s_i}\ge\frac12\log\frac1s\) and \(2^{-3/2}>\frac13\). The new exponent \(\frac{2D+1}{D+1}\) is at least \(\frac53\), and \(2^{-5/3}=0.315<\frac13\). So this argument is no longer available. The author does not use it: 6.5 uses \(L-\log2\le\log\frac1{s_i}\le L\) instead, and this is correct.

### (b) Section 6.2: parameters and exponents

- *Exponents.* From \(\kappa=\mu^{1/4}\), \(m=2pK+2\), \(\log R\approx\log L\) and Theorem 1 one needs \(K^{1+1/D}(\log L)^2\lesssim L\), that is, \(K\approx(L/(\log L)^2)^{D/(D+1)}\). So \(\log T\approx KL\approx L^{(2D+1)/(D+1)}(\log L)^{-2D/(D+1)}\), and with \(\log T\approx\log t\) this gives \(L\lesssim(\log t)^{(D+1)/(2D+1)}(\log\log t)^{2D/(2D+1)}\). This is Theorem 2. Two checks: for \(D=1\) the formula gives \((\frac23,\frac23)\), as in [H, Theorem 1]; for \(D\to\infty\) it gives \((\frac12,1)\), as in [O, Theorem 1].
- *(6.2).* The order of \(R\) is \(K^2L\log L\approx L^{(3D+1)/(D+1)}(\log L)^{(1-3D)/(D+1)}=o(L^3)\). So \(R\le\frac1{10}L^3\) and \(\log R\le3\log L\). With \(m\le4pK\) we get \(C_*m^{1+1/D}(\log R)^2\le9C_*(4pc_0)^{1+1/D}L\le\frac L4\), and then \(C_*m^{1+1/D}\log R\le\frac L4\le R\). Also \(\frac\ell8\le\frac12(L^5+L^3)\), so \(\frac\ell8+2r+R+2\le L^5\) and \(\ell\le8L^5\).
- *Order of choice.* \(C_*\) (for \(A=5D\)), then \(c_0\), then \(K\) and the rest. No constant is used before it is chosen. \(c_0\) depends on \(D,p\) and \(C_*\) only.
- *\(K\to\infty\) and monotone:* true, since \(x/(\log x)^2\) increases for \(x\ge e^2\).
- *Bad points.* (G1) fails with probability at most \(6C_1(2R+1)^{2D}R^{-10D}\le R^{-5D}\) for large \(R\), (G2) with probability at most \(R^{-5D}\).
- *Centres.* The scheme uses only centres with \(|x_i-b|\le(2K+1)r\), and \((2K+1)r\le4(K+1)r=\frac R2\). So the condition in Theorem 1 is satisfied.
- *Sums over \(j\).* \(\theta_j^2\le T_j^{-8\lceil\log L_j\rceil}\), \(\ell_j\le8L_j^5\) and \(\log T_j=o(L_j^2)\) give \(\mathbb P(\mathfrak B_j)\le T_j^{-q}\) for every \(q\) and \(j\ge j(q,p)\).
- *Moments of \(t^*\).* \(\mathbb P(t^*>T_i)\le2T_i^{-q}\) and \(T_{i+1}\le T_i^2\) give all moments. The number \(j_1\) is not random. It depends on \(p,\lambda\) and \(u(0)\).
- *Exceptional set.* \(\mathfrak B_j\) depends on \(p\) but not on \(\lambda\) and \(u(0)\). The exceptional set is a countable union over \(p\), so it does not depend on \(p,\lambda,u(0)\).

### (c) Going around clusters for \(D\ge2\)

The argument of [G] is unchanged. The geometric part ([G, Lemma 7] and Section 5.3: *-connected clusters of bad points, inner sets whose whole boundary is good) uses only \(\ell\ge8(2R+1)\). The flux estimate [G, Lemma 8] needs that \(\Lambda_R(b)\subset\Lambda\) for the boundary points \(b\), which follows from \(r+2+\lfloor\frac\ell8\rfloor+R\le\ell\). The probability that a cluster is larger than \(\frac\ell8\) is at most \(e^{-L^2}\) by [G, Lemma 9(ii)], which needs \(\ell\ge40RL^2\), \(R\ge\frac L4\) and \(p_0\le2R^{-5D}\). All this is true. It is enough that \(\log T=o(L^2)\), because up to \(CT^{4D}\) clusters are considered. The proof in Section 4 below gives Theorem 2 without clusters and so is an independent check.

### (d) Theorems 3 and 4

*Theorem 3.*

- \(p_0\le R^{-2D}+6C_1n^{-3}+C_{\rm loc}n^4\theta^2\le R^{-3D/2}\); \(\frac{16}gK^2L\le R\le\frac{40}gK^2L\le L^3\); \(KL\ge\frac{c_0}2\Theta_D(s)\). So the list (6.3) is true.
- \(C_U=4n^{1+a}\), \(A_3=2eD(2R+3)^D\), \(A_3C_U\le CR^{(2+a)D}\le CL^{(6+3a)D}\le L^{(3a+7)D}\). So \(C_0=(3a+7)D+1\) is allowed.
- \(2\cdot5^DA_3\delta\le L^Cs^{(K+1)/2}\le s^{K/2}\le v_c(s)\), for example for \(c\le\frac{c_0}4\).
- \(X_*\le(4L^2+4)(2L^3+1)\le L^6\) outside an event of probability at most \(e^{-4L^2}\).
- \(\mathbb P(C_V>y)\le\sum_ie^4\exp(-\frac13\sqrt y-\frac16i^3)\le Ce^{-\sqrt y/3}\), because \(\frac{y+i^6}{3i^3}\ge\frac23\sqrt y\) and \(\frac{y+i^6}{3i^3}\ge\frac13i^3\).
- For \(s_{i+1}<s\le s_i\) the parameters of \(s_i\) are used, with \(L-\log2\le\log\frac1{s_i}\le L\). This is correct.
- \(C_V\) depends on \(V\) and \(p\), and not on \(\lambda,u,t,s\).

*Theorem 4.*

- For \(c<\frac1{64D(p+1)}\) and small \(s\): \(n\le(2s^{-c}+2\ell+1)^D\le\mu^{-1/(32(p+1))}\).
- The exceptional event for one value of \(\lfloor X\rfloor\) has probability at most \(e^{-2c\Theta_D(s)}\), because \(KL\ge\frac{c_0}2\Theta_D(s)\) and \(\Theta_D(s)/L^2\to0\). There are at most \(s^{-c}+1\) values of \(\lfloor X\rfloor\), and \(\Theta_D(s)/L\to\infty\). So one event of probability at least \(1-1/\mathcal T(s)\) is enough for all \(X\le s^{-c}\).
- The event depends on \(p,s,\lfloor X\rfloor\) and \(V\) only. So the statement is uniform in \(\nu_0\), \(\lambda\) and the solution. Negative times are covered by \(\bar u(x,-t)\) on the same event.
- The power \(s^{p-1/2}\nu_0\) comes from \(\mu^{p+1/2}|\lambda|^{-1/p}\) with \(\mu=s\). This does not depend on \(K\).

### (e) Statements, table, quotations

- *Quantifiers and hypotheses.* Theorems 2, 3 and 4 say exactly what the proofs give. In Theorem 2, \(C\) does not depend on \(\lambda\) and \(u(0)\), and \(t^*\) does; \(u(0)\in\ell^2\), \(u(0)\ne0\) is sufficient, and \(\lambda=0\) is allowed. Theorem 3 holds for all times, and Theorem 4 for each fixed \(s\) with the stated probability.
- *Participation number.* \(\sum_x|u|^4\ge M(t)^2\), so the statement is right.
- *Table.* All entries are right: \(\frac{D+1}{2D+1}\) is \(\frac35\), \(\frac47\), and tends to \(\frac12\). For \(D=1\), [G] and [H] have \(\frac23\), and [O] and [S] have \(\frac12\). The numbers \(\frac53\) and \(\frac74\) in l. 63 are right.
- *7.1.* With \(m\) in place of \(m^{1+1/D}\) one gets \(K\approx L/(\log L)^2\), and so the exponents \(\frac12\) and 2, as stated.
- *Quotations.* All quotations from [G], [H], [M], [O] and [S] in my part are exact, and their hypotheses are satisfied where they are used. (LOC\(_{\rm fin}\)) implies the property (LOC') of [H]. (T) is not used in Section 6 except through Theorem 1.

## 4. A second derivation of Theorem 2

This proof uses Theorem 1, (1.1), (LOC\(_{\rm fin}\)) for boxes and the independence of the \(V_x\). It does not use a large localized box, clusters or inner sets. In their place there is a weight that depends on a first-passage distance. (This distance is the tool of [M]; here I use it for the maximum.)

**Setting.** As usual we may assume \(\varepsilon=1\). Let \(L=\log\frac1\mu\), let \(C_*\) be the constant of Theorem 1 for \(A=2D\), let \(c_0\in(0,1]\) with \(36C_*(4pc_0)^{1+1/D}\le1\), and

\[ K=\Bigl\lfloor c_0\Bigl(\frac L{(\log L)^2}\Bigr)^{\frac D{D+1}}\Bigr\rfloor,\quad m=2pK+2,\quad\kappa=\mu^{1/4},\quad\theta=\mu^{K+2},\quad r=\Bigl\lceil\frac2g\log\frac1\theta\Bigr\rceil,\quad R=8(K+1)r, \]
\[ n=(2R+1)^D,\quad n_1=(2R+3)^D,\quad a=\tfrac5\alpha,\quad\gamma_0=n^{-a},\quad T=\mu^{-K/4}. \]

For small \(\mu\) we have \(K\ge9\), \(\frac{16}gK^2L\le R\le\frac{40}gK^2L\le L^3\), \(\log R\le3\log L\), hence \(C_*m^{1+1/D}(\log R)^2\le\frac L4=\log\frac1\kappa\) and \(R\ge C_*m^{1+1/D}\log R\). The numbers \(n,n_1,K,\gamma_0^{-1}\) are at most \(L^C\), and \(\log T=\frac14KL=o(L^2)\).

A point \(b\) is *good* if the eigenvalues \(E_i\) and eigenvectors \(\varphi_i\) (centres \(x_i\)) of \(H\) on \(\Lambda_R(b)\) satisfy:

- (L) \(|\varphi_i(y)|\le\theta\) for \(|y-x_i|\ge r\);
- (G) \(|E_i-E_k|\ge\gamma_0\) for \(i\ne k\);
- (N) \(|\sum_ik_iE_i|\ge\kappa\) for \(0<|k|_1\le m\), if \(|x_i-b|\le(2K+1)r\) whenever \(k_i\ne0\).

Since \((2K+1)r\le\frac R2\), Theorem 1 applies to (N). So a point is bad with probability \(p_0\le R^{-2D}+6C_1n^{-3}+C_{\rm loc}n^4\theta^2\le R^{-3D/2}\). Whether \(b\) is good depends only on \(V\) in \(\Lambda_R(b)\).

**Step 1 (current at a good point).** *Let \(b\) be good, \(x\sim b\), \(j_{x\to b}=2\,\mathrm{Im}(\bar u(b)u(x))\), and \(|u|^2\le\mu\) on \(\Lambda_{R+1}(b)\) during a time interval. Let \(m_b=\sum_{|y-b|\le R+1}|u(y)|^2\). For \(\mu\le\mu_0(p,\lambda,\dots)\) there is a real function \(U_{x,b}\) of the time with*

\[ |U_{x,b}|\le C_Um_b,\qquad\Bigl|j_{x\to b}+\frac{dU_{x,b}}{dt}\Bigr|\le\delta m_b,\qquad C_U=4n^{1+a},\quad\delta=\mu^{K/2}. \tag{A}\]

*Proof.* Let \(a_i=\sum_{y\in\Lambda_R(b)}\varphi_i(y)u(y)\). Then \(i\dot a_i=E_ia_i+\lambda h_i+e_i\), where \(h_i\) is the \(\varphi_i\) component of \(|u|^{2p}u\), and \(e_i\) comes from the sites with \(|y'-b|=R+1\).

- *Start.* Let \(J_0\) be the part of \(j_{x\to b}\) that contains only modes with \(|x_i-b|\le r\). The sum of the moduli of its coefficients is \(\|J_0\|\le2n\). It is antisymmetric under \(a\leftrightarrow\bar a\), and its coefficients are imaginary.
- *Recursion.* Let \(\mathcal L_0\) be the derivation with \(\dot a_i=-iE_ia_i\), so \(\mathcal L_0(a^\alpha\bar a^\beta)=-i\sum_i(\alpha_i-\beta_i)E_i\,a^\alpha\bar a^\beta\). Let \(\mathcal L_1\) be the derivation with \(\dot a_i=-i\lambda h_i^{\rm near}\), where in \(h_i\) only modes with centres at distance at most \(2r\) from \(x_i\) are kept. Put \(U_j=-\mathcal L_0^{-1}J_j\), \(J_{j+1}=\mathcal L_1U_j\).
- *Structure.* \(J_j\) has degree \(pj+1\) in \(a\) and in \(\bar a\) and contains only centres with \(|x_i-b|\le(2j+1)r\). If \(J_j\) is antisymmetric with imaginary coefficients, then \(U_j\) is symmetric with real coefficients, and \(J_{j+1}\) is again antisymmetric with imaginary coefficients. So no monomial with \(\alpha=\beta\) occurs in \(J_j\), and \(U_j\) is real. The denominators are at least \(\gamma_0\) for \(j=0\), and at least \(\kappa\) for \(1\le j\le K\), since \(|\alpha-\beta|_1\le2(pj+1)\le m\).
- *Size.* A monomial of degree \(q\) in \(a\) and in \(\bar a\) is at most \(m_b(n_1\mu)^{q-1}\), and \(\|J_{j+1}\|\le2(pj+1)|\lambda|n^{p+1}\|U_j\|\). With \(\Gamma=2(pK+1)|\lambda|n^{p+1}(n_1\mu)^p\kappa^{-1}\) we get \(|U_j|\le2n^{1+a}\Gamma^jm_b\) and \(|J_{K+1}|\le2n^{1+a}\kappa\Gamma^{K+1}m_b\). As \(p\ge1\), \(\Gamma\le L^C|\lambda|\mu^{3/4}\le\mu^{1/2}\) for small \(\mu\). So \(U=\sum_{j\le K}U_j\) satisfies \(|U|\le4n^{1+a}m_b\).
- *Remainder.* \(j_{x\to b}+\dot U\) is the sum of \(J_{K+1}\) and of terms with a factor \(\theta\). First, \(|j_{x\to b}-J_0|\le4\theta n^{1/2}m_b\). Second, a mode \(k\) that is omitted in \(h_i^{\rm near}\) has \(|x_k-x_i|>2r\), so \(|\varphi_i(y)\varphi_k(y)|\le\theta\) for all \(y\). Third, \(|e_i|\le\theta n_1^{1/2}m_b^{1/2}\) for the modes that occur, because \(R-(2K+1)r\ge r\). Together the remainder is at most \((2n^{1+a}\Gamma^{K+1}+CKn^{3/2+a}\theta)m_b\le L^C\mu^{(K+1)/2}m_b\le\mu^{K/2}m_b\). \(\square\)

**Step 2 (distance).** Let \(\mathsf T_z(x)\) be the smallest number of good points among \(y_1,\dots,y_N\), over all nearest neighbour paths \(z=y_0,y_1,\dots,y_N=x\). If \(x\sim y\) and \(\mathsf T_z(y)>\mathsf T_z(x)\), then \(y\) is good and \(\mathsf T_z(y)=\mathsf T_z(x)+1\). Let \(X_*(z)=\sup_x\bigl(|x-z|-2\cdot5^D\,\mathsf T_z(x)\bigr)_+\). *For small \(\mu\) and all \(k\in\mathbb N\)*

\[ \mathbb P\bigl(X_*(z)>(k+3)(2R+1)\bigr)\le e^{-k}. \tag{B}\]

*Proof.* Divide \(\mathbb Z^D\) into blocks of side \(2R+1\), one of them centred at \(z\). A block is black if the block of side \(3(2R+1)\) with the same centre contains a bad point. Its probability is \(p_b\le(6R+3)^Dp_0\le CR^{-D/2}\), and blocks at distance at least 4 (in units of blocks) are independent. By Peierls, the probability that some self-avoiding block path of \(N\ge k\) steps from \(z\) has at least \(\frac{N+1}2\) black blocks is at most \(\sum_{N\ge k}(2D)^N2^{N+1}p_b^{(N+1)/(2\cdot7^D)}\le e^{-k}\). Otherwise let \(|x-z|>(k+3)(2R+1)\), and let a path from \(z\) to \(x\) be given. Its loop-erased block path has \(N\ge k\) steps and at least \(\frac{N+1}2\) white blocks. At least \(\frac{N+1}{2\cdot5^D}\) of these have mutual distance at least 3, so their threefold enlargements are disjoint. \(z\) and \(x\) do not both lie in the same enlargement. So the path crosses each of these enlargements and meets there at least \(2R+1\) good points. Hence \(2\cdot5^D\,\mathsf T_z(x)\ge(2R+1)(N+1)\ge|x-z|\). \(\square\)

**Step 3 (scales).** Let \(\mu_j=2^{-j}\), with parameters \(L_j,K_j,R_j,T_j\), and let \(\mathfrak B_j\) be the event that \(X_*(z)>L_j^6\) for some \(|z|\le T_j^4\). Let \(k=\lceil L_j^2\rceil\). For large \(j\) we have \((k+3)(2R_j+1)\le L_j^6\), so \(\mathbb P(\mathfrak B_j)\le(2T_j^4+1)^De^{-L_j^2}\), and this is at most \(T_j^{-q}\) for every \(q\) and all \(j\ge j(q,p)\), because \(\log T_j=o(L_j^2)\). So almost surely, for every \(p\), only finitely many \(\mathfrak B_j\) occur. These events do not depend on \(\lambda\) and \(u(0)\).

*Claim: if \(\mathfrak B_j\) does not occur and \(j\ge j_1(p,\lambda,u(0))\), then \(M(t)\ge\mu_j^2\) for \(0\le t\le T_j\).* We omit the index \(j\) and suppose that \(M(t_2)<\mu^2\) for some \(t_2\in[0,T]\).

**Step 4 (a quiet shell).** Let \(L_0=\lceil T^2\rceil\), \(X_i=4iL_0\) for \(1\le i\le\lceil T\rceil\), and \(\chi_i(x)=\min\{1,(2-||x|-X_i|/L_0)_+\}\). The sets \(\{\chi_i>0\}\) are disjoint, and no bond meets two of them. The current through a bond is at most \(|u(x)|^2+|u(y)|^2\), so

\[ \sum_i\sup_{0\le t\le T}\sum_x\chi_i(x)|u(x,t)|^2\le\nu\Bigl(1+\frac{2DT}{L_0}\Bigr)\le(1+2D)\nu . \]

So there is \(i\) with \(|u(x,t)|^2\le(1+2D)\nu/T<\mu^2\) for \(\bigl||x|-X\bigr|\le L_0\), \(0\le t\le T\), where \(X=X_i\le T^4\). Here \(T\ge\mu^{-9/4}\) is used, that is, \(K\ge9\).

**Step 5 (time and place).** For large \(j\) the maximum of \(|u(0)|^2\) is larger than \(\mu\) and is attained in \(|x|\le L_0\). Let \(t_1<t_2\) be the last time before \(t_2\) at which \(\max_{|x|\le X}|u|^2=\mu\), and let \(x^*\) be a point where this value is attained. By Step 4, \(|x^*|<X-L_0\). So \(|u|^2\le\mu\) on \(\Lambda_{L_0}(x^*)\times[t_1,t_2]\), \(|u(x^*,t_1)|^2=\mu\) and \(X_*(x^*)\le L^6\).

**Step 6 (the functional).** Let \(\mathsf T=\mathsf T_{x^*}\), \(N_0=\lfloor(L_0-R-1-L^6)/(2\cdot5^D)\rfloor\), \(\mathsf T^\wedge=\min\{\mathsf T,N_0\}\), \(A_3=2eD(2R+3)^D\), \(\eta=(4C_UA_3)^{-1}\), \(v=2A_3\delta\), \(\Phi(z)=(1+e^{\eta z})^{-1}\), and

\[ S(\tau)=\sum_x\Phi\bigl(\mathsf T^\wedge(x)-v(\tau-t_1)\bigr)|u(x,\tau)|^2,\qquad\Psi(\tau)=\sum_x|\Phi'(\mathsf T^\wedge(x)-v(\tau-t_1))||u(x,\tau)|^2\le\eta S(\tau). \]

A bond contributes to \(\dot S\) only if \(\mathsf T^\wedge\) is different at its ends. Then the end \(b\) with the larger value is good and \(\mathsf T(b)\le N_0\). So \(|b-x^*|\le L_0-R-1\), and Step 1 can be used at \(b\). With \(G_\tau(b)=\int_{\mathsf T(b)-1}^{\mathsf T(b)}|\Phi'(\sigma-v(\tau-t_1))|\,d\sigma\)

\[ \dot S=v\Psi-\sum_{(x,b)}G_\tau(b)\,j_{x\to b}, \]

a finite sum over the pairs \(x\sim b\) with \(\mathsf T(b)=\mathsf T(x)+1\le N_0\). (For unbounded \(V\) differentiate \(e^{itV}u\), as in [H, Section 5].) We have \(|\Phi'(z)|\le e^{\eta|z-z'|}|\Phi'(z')|\), \(|\Phi''|\le\eta|\Phi'|\), \(|\mathsf T(y)-\mathsf T(b)|\le D(R+1)\) for \(|y-b|\le R+1\), and \(\eta(D(R+1)+1)\le1\). Hence

\[ \sum_{(x,b)}G_\tau(b)m_b\le A_3\Psi,\qquad\sum_{(x,b)}|\partial_\tau G_\tau(b)|m_b\le v\eta A_3\Psi . \]

Insert \(j_{x\to b}=-\dot U_{x,b}+O(\delta m_b)\), integrate by parts and use (A):

\[ S(t_2)-S(t_1)\ge\Bigl(v-\frac v4-\frac v2\Bigr)\int_{t_1}^{t_2}\Psi\,d\tau-\tfrac14\bigl(S(t_1)+S(t_2)\bigr). \]

So \(S(t_2)\ge\frac35S(t_1)\ge\frac35\Phi(0)\mu=\frac3{10}\mu\).

**Step 7 (contradiction).** We have \(v(t_2-t_1)\le2A_3\delta T\le2A_3\mu^{K/4}\le1\). Let \(Z_0=\lceil3L/\eta\rceil\); since \(\eta^{-1}\le L^C\), \(Z_0\le N_0\). At time \(t_2\) the points with \(\mathsf T\ge Z_0\) contribute at most \(e\,\mu^3\nu\) to \(S\). The other points lie in \(|x-x^*|\le2\cdot5^DZ_0+L^6\), and each of them contributes at most \(M(t_2)\). So \(\frac3{10}\mu\le L^{C}M(t_2)+e\,\mu^3\nu\), and \(M(t_2)\ge\frac\mu5L^{-C}>\mu^2\) for small \(\mu\). This is a contradiction, and the claim is proved.

**Step 8 (end).** Let \(j_3\ge j_1\) be the smallest number such that no \(\mathfrak B_j\) with \(j\ge j_3\) occurs, and \(t^*=T_{j_3}\). For \(t\ge t^*\) let \(j\ge j_3\) be minimal with \(T_j\ge t\). Then \(\log t\ge\frac14K_{j-1}L_{j-1}\ge c\,j^{(2D+1)/(D+1)}(\log j)^{-2D/(D+1)}\), so \(j\le C(\log t)^{(D+1)/(2D+1)}(\log\log t)^{2D/(2D+1)}\), and \(M(t)\ge2^{-2j}\). This is Theorem 2 for \(t>0\). For \(t<0\) use \(\bar u(x,-t)\). The moments of \(t^*\) are finite because \(\mathbb P(\mathfrak B_j)\le T_j^{-q}\) and \(T_{j+1}\le T_j^2\) for large \(j\). \(\square\)

The exponents agree with those of Section 6. In this proof, too, \(R\le L^3\) is used only as "\(R\) is at most a power of \(L\)", and \(\log T=o(L^2)\) is used in Step 3.

## 5. Numerical tests

These are consistency checks and prove nothing. The programs and their outputs are in `checks/higher-dimensions-audit-b`.

1. *Perturbative scheme, exact rational arithmetic.* The identities [M, (2.10)] and [G, (6.11)] hold exactly for thirteen small choices of \((n,p,K)\) with \(p\le3\), \(K\le3\). In 16 negative controls (a wrong sign in the scheme) they fail, as they should.
2. *Geometry, \(D=2,3\).* None of 36452 points in the inner boundary of the inner sets is bad. With clusters defined by nearest neighbours instead of *-neighbours, 326 of 4372 are bad, so the test can detect an error. The distance \(\mathsf T\) changes only at good points, and by exactly 1.
3. *All inequalities of 6.2–6.5* and those needed in [G] and [M], for \(D=2,3,10\), several \(p,C_*,g,\alpha\), and \(L\) up to \(10^{120}\) (420 digits). They hold from \(L\approx10^5\) to \(10^{8.5}\) on, depending on the constants. The numerical exponents are 0.5999992, 0.5714278 and 0.5238086, against \(\frac35\), \(\frac47\) and \(\frac{11}{21}\).
4. *[M, Lemma 1] in \(D=2\)* with real eigenvectors (81 sites, \(p=K=1\), \(\lambda=\pm1\), 80 random potentials and states, \(\mu\) from \(10^{-2}\) to \(10^{-20}\)). The identity holds up to rounding, the resonant coefficients vanish, and every bound of the proof holds with its explicit constant. In 32 of the 80 cases \(\Gamma\le\frac12\), and there the bound for \(U\) holds, too.
5. *Dynamics in \(D=2\)*, \(p=1\), a box of \(21\times21\) sites. For \(V_x\) uniform on \([0,150]\) (inside the hypothesis \(|\varepsilon|^\alpha C_\varrho<\frac1{128}\)) and \(t\le3000\) the smallest value of \(M(t)/\nu\) is between 0.48 and 1 in all samples, and there is no growth of the packet. For \(V_x\) uniform on \([0,20]\) (outside the hypothesis) the packet spreads slowly. Nothing contradicts the theorems, but such times are far too short to test them.
6. *All size conditions of Section 4*, for \(L\) up to \(10^{60}\). They hold for every \(L\) on the grid above \(10^{5.3}\) to \(10^{8.8}\), depending on the constants. The last one to become true is the condition in Step 4 (\(K\ge9\)).

## 6. Credits and literature

**Credits.** The credits for the nonlinear part in 7.2 are correct. I checked them at the source:

- [DGHH] arXiv:2502.02344v1 (4 February 2025), Theorem 1: \(M(t)\ge e^{-2(\ln t)^{3/4}}\) for \(t\ge t^*\), \(D=1\), a chain without harmonic coupling; \(M(t)\) is there the maximum of the local energies. Remark 2 there treats a variant of the discrete nonlinear Schrödinger equation in which the coupling is quartic.
- [Huv] arXiv:1203.3587v5 (16 April 2014), Section 4.2, Lemma 3: in every dimension the sum of the currents in a cluster of resonant bonds is expressed by the currents at its boundary and a time derivative. [DH] arXiv:1308.6263v2 (15 May 2014), Definition 6.1: a cut that goes around the clusters of resonant spots, in every dimension.

The bibliographic data of these papers agree with Crossref.

**Search** (30 December 2026: arXiv, Hexagon, Zenodo, OpenAlex, Crossref and two web searches). I found no bound for the maximum or for the second moment in dimension \(D\ge2\), at fixed hopping, for general data and for all times, that is equal to or better than Theorems 2 and 3. The nearest results are:

- *Better for a subclass of data.* G. Kopidakis, S. Komineas, S. Flach, S. Aubry [KKFA], arXiv:0710.2621v1 (13 October 2007), Phys. Rev. Lett. 100 (2008) 084103. For bounded \(V\) and data with large nonlinear energy the maximum does not tend to 0, in every dimension. This is credited in [G, Section 9.2]. It does not contradict 7.3, which speaks of general data.
- *Small hopping, long finite times, \(D=1\).* L. Mi, Y. Sun, P. Wang, J. Zhao, arXiv:2612.26818v1 (16 December 2026), Theorem 1.1: the second moment stays bounded up to \(\exp(|\ln\epsilon|^2/(6000\ln|\ln\epsilon|))\). Section 1.3 names fixed hopping and higher dimension as problems for future work.
- *Small hopping, every \(D\), times \(\epsilon^{-A}\).* H. Cong, Y. Shi, X. Wu, J. Stat. Phys. 191 (2024) 116. I could not open this paper; I know it from [G, Section 0], from Section 1.1 of arXiv:2612.26818v1 and from M. Lemm, S. Rademacher, J. Zhang, arXiv:2511.08925v1 (12 November 2025), Sections 2.3 and 6. The last paper uses it for Bose gases at large disorder and proves no other bound for (0.1).
- *Fixed harmonic coupling, small nonlinearity \(\lambda\), times \(\lambda^{-n}\) for every \(n\), \(D=1\).* W. De Roeck, F. Huveneers, O. A. Prośniak, arXiv:2308.11243v2 (2 January 2025), Theorem 1; Comm. Math. Phys. 406 (2025) 155: the Klein–Gordon chain at positive temperature, not one wave packet. Credited in [G, Section 9.3].
- *Quasi-periodic potentials on \(\mathbb Z^d\), small hopping, polynomial times.* H. Cong, Y. Shi, W.-M. Wang, arXiv:2309.15706v1 (27 September 2023), Theorem 1.1. For the nonlinear Maryland model see J. Differential Equations 490 (2027) 114957 (I saw only the bibliographic data). arXiv:2605.16624v2 (19 May 2026) on the same model is withdrawn.
- *Diffusion bound for \(D=1\).* H. Cong, Y. Shi, arXiv:2008.10171: withdrawn by the authors (v2, 6 March 2023).
- *State of the question.* L. Giacomin, thesis, HAL tel-05546338v1 (20 November 2025), p. 45 (page 50 of the PDF file): "To date, there exist no mathematical results regarding the long-time transport properties of the disordered DNLS for a generic set of initial data." The thesis treats \(D=1\) without harmonic coupling.
- *Numerics for \(D=2\).* B. Many Manda, B. Senyange, Ch. Skokos, arXiv:1908.07594v2 (abstract): the second moment grows like \(t^{1/5}\) or \(t^{1/3}\) in the observed time window. This does not contradict Theorems 2 to 4.

*A remark on the linear part.* The Zenodo record 25726469 (J. Wen), which the author could not open (l. 360), is listed by the public interface of Zenodo as open access, with the files `Preprint.pdf` and `Source.zip` and a supplement. I have not read it.

## 7. What I did not check

- Theorem 1 and Sections 1 to 5 (the other part of the audit), and the credits for the linear part.
- The companion notes as such. I checked their nonlinear parts line by line with the new sizes, and their linear parts only as far as they are quoted in my part.
- Explicit constants. I did not try to improve any result.
