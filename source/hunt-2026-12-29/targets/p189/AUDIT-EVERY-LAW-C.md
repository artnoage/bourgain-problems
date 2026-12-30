*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `RESULT-EVERY-LAW.md` (Sections 0 and 6 to 9). The findings are corrected in the published version. sha256 of the original report: 881c5ed0ef17236cd3c439dfe6930d5e2683ebcf333dd1f29a60184281ff6209.*

# Audit of `RESULT-EVERY-LAW.md`: the nonlinear part (Sections 0 and 6 to 9)

30 December 2026.

**Object.** `RESULT-EVERY-LAW.md` in its first version, 161299 bytes, sha256 `322d5b844118580d14bf047ea760697aed3c00204fed90b5a66aeb06cb61e001` (checked).

**My part.** Section 0 and Sections 6, 7, 8, 9. Propositions A, B, C are taken as given; I checked how they are used, in particular for the conditional law \(\varrho_B\). From Sections 1 to 5 I read what is needed for this (the definitions of \(q_0\) and \(g\), the rate in Proposition A(b), the hypotheses of B and C).

**Method.** Three complete passes in which every inequality was recomputed by hand; a second derivation of the step that I find most critical; own numerical tests of the scheme of Lemma 10 with 30 to 50 digits; every source that I could reach opened at the place cited (exceptions in Section 12).

## 1. Verdicts

| item | verdict |
|---|---|
| Section 6, reduction to \(\varrho_B\), and Lemma 9 | VALID |
| Lemma 10 (current through a bond at a good point) | VALID |
| Lemma 11 | VALID |
| Theorem 1 (given Propositions A, B, C) | VALID |
| Lemma 12 | VALID |
| Theorem 2 (given Propositions A, B, C) | VALID |
| Corollary 1 | VALID |
| Corollary 2 | VALID |
| Remark on the moments of \(t^*\) (7.3), "Small generalisation" (9.1), remark on \(\lambda=0\) (9.2) | VALID |
| Section 0, wording | VALID |
| Section 9, scope, credits, references | VALID, with the optional additions of Section 2 below |
| **The part as a whole** | **VALID** |

The verdicts on the theorems and corollaries are conditional on Propositions A, B and C, which other referees check.

I found no gap, no wrong sign or power, no constant that is used before it is chosen, no constant that depends on something it must not depend on, and no hidden genericity or smallness assumption. All findings are about wording and credits. None of them touches a statement or a proof.

## 2. Findings

All are minor or optional.

**F1 (9.1, second bullet; credit, minor).** The list of special solutions for which \(M(t)\) stays away from 0 names [KKFA], [BW] and [LW]. Two older results for all times are missing, although the companion [M, 7.3] has them: the localized time-periodic solutions \(\varphi(x)e^{-iEt}\) of Albanese and Fröhlich and of Albanese, Fröhlich and Spencer, which are quoted in [BW, Section 1, Remark], and the invariant tori of Fröhlich, Spencer and Wayne (1986). *Corrected text:* after "[LW, Theorem 1.1] (…)" and its relative clause add: "Older results of this kind, localized time-periodic solutions (Albanese, Fröhlich and Spencer, quoted from [BW, Section 1, Remark]) and invariant tori (Fröhlich, Spencer and Wayne), are described in [M, 7.3]."

**F2 (9.1, second bullet, last sentence; wording, optional).** "For general data it is open for every distribution." This is a statement about the whole literature. *Corrected text:* "For general data it is, as far as I know, open for every distribution."

**F3 (9.4, first sentence; wording, optional).** "I found no theorem on the long time behaviour of (0.1) … except" is right for general data. For \(\lambda\ne0\) and every bounded potential there are localized solutions \(\varphi(x)e^{-iEt}\) of large amplitude (continuation from the limit without hopping by the implicit function theorem; elementary). *Corrected text:* insert "for general initial data" after "I found no theorem on the long time behaviour of (0.1)".

**F4 (9.3, "Level spacing"; credit, optional).** One more theorem on small gaps for a purely atomic law exists: J. Z. Imbrie, *Localization and eigenvalue statistics for the lattice Anderson model with discrete disorder*, arXiv:1705.01916v4 (11 May 2021), Theorem 1.3: every dimension, weak hopping, law uniform on \(N\) equally spaced values with \(N\) large; the probability that a box \(\Lambda\) has a gap smaller than \(\delta\) is at most \(|\Lambda|^2\) times a large negative power of \(|\log\delta|\), if \(\delta\) is not smaller than \(\gamma^{\operatorname{Diam}\Lambda}\), where \(\gamma\) is the hopping. It does not contain Proposition B and is not needed. One sentence would be fair.

**F5 (0 and 8.6, Corollaries 1 and 2; clarity, optional).** It is nowhere said in words that the second moment stays finite for all times. It follows from (0.4) with \(q=2\) and \(d_0=\mathsf r_s(t)+1\), for all data with finite second moment and all \(\lambda\). *Corrected text,* at the end of the first paragraph of the proof of Corollary 2: "In particular \(\mathcal D(t)<\infty\) for all \(t\)."

**F6 (9.2; pedantic).** The list of textbook facts could be completed by "the existence theorem for ordinary differential equations in a Banach space and the standard inequalities", which are used in Sections 0, 7 and 8.

## 3. Section 6

### 3.1 The restriction to \(\varrho_B\)

* \(\varrho_B-\varrho\) has mass \(\tau_B\) on \([-B,B]\) and mass \(\tau_B\) outside, so the total variation is \(2\tau_B\). The operators \(\mathsf M\) have norms \(\le1\), and \(\mathsf M\pi(\mathsf J)\mathsf M\) is quadratic in \(\mathsf M\). So \(|q_0(\varrho_B)-q_0(\varrho)|\le4\tau_B\). Correct. \(B_0\) depends only on \(\varrho\).
* For a point mass \(\mathsf M\) is unitary and the number (1.4) is 1. So \(q_0(\varrho_B)\le\bar q<1\) implies that \(\varrho_B\) is not a point mass. Correct.
* In Section 2, \(g=\frac12\min\{1,\frac1{24}\log\frac1{q_0}\}\), which decreases when \(q_0\) increases. So \(g(\varrho_B)\ge\bar g\). The decisive point is that Proposition A(b) contains the rate \(g/2\) *per site*. I checked its proof for this: every step of length \(\ell+1\) gains \(e^{-g\ell}\), and the number \(r_0\), which depends on \(B\), enters only the lower bound \(C_A\sqrt n\) for the distance. So the rate does not depend on \(B\).
* Order of choice: \(\varrho\to q_0,B_0,\bar q,\bar g\); then \((p,K,\zeta)\to B\); then \(B\to a_1,C_A,N_0,C_*\); then \(s_*\). The numbers \(r,R,n\) contain only \(K,\bar g,s\). So the condition \(\tau_B\le\zeta\bar g/(120(K+2)^2)\) is not circular, and the constant \(30(K+2)^2/\bar g\) in \(n\le C\log\frac1s\) does not depend on \(B\).

### 3.2 Lemma 9

* (6.3): \(n=(8K+4)r+1\) and \(r\le\frac{2(K+2)}{\bar g}\log\frac1s+1\). With \(12\le6/\bar g\) the sum is at most \(22(K+2)^2\bar g^{-1}\log\frac1s\). Correct.
* Under (V) the values in the box are independent with the law \(\varrho_B\), and (L), (G), (N) depend only on them.
* (L): \(n\le(8K+5)r\) and the first part of (6.4) give \(C_A\sqrt n\le r\), and \(e^{-\bar gr/2}\le\theta\). (G): Proposition B with \(A=4\), \(N=n\ge\log\frac1s\ge N_0\). (N): Proposition C with \(A=4\); \((2K+1)r=\frac R2\) exactly, \(R\ge\log\frac1s\ge C_*m^{13}\), and \(\kappa=s^{1/4}\) satisfies (0.7) by the last part of (6.4). All hypotheses are satisfied.
* (a): \(2\tau_Bn\le\frac\zeta2\log\frac1s\), so \(\mathbb P(\text{(V)})\ge s^{\zeta/2}\). (b): \(m\le4pK\), \(C_*m^{13}\le\log\frac1s\), \(C_*m^{12}\le C_*^{1/13}(\log\frac1s)^{12/13}\), and \(s_*\) can be chosen independently of \(K\). Correct.
* "Good" depends on \(V\) in \([b-R,b+R]\) only, so points at distance \(\ge n\) give independent events. Correct.

### 3.3 Lemma 10

* (6.5), (6.8), (6.11), (6.12): signs correct. Real terms \(V_x|u|^2\) and \(\lambda|u|^{2p+2}\) drop out of \(\frac d{dt}|u(b)|^2\), also for unbounded \(V\).
* The scheme solves \(\mathcal L_0U_j=-J_j\) with \((\mathcal L_0F)_{\alpha\beta}=-if_{\alpha-\beta}F_{\alpha\beta}\): \(-if\cdot(-i)J/f=-J\). Correct.
* *Which combinations are divided by.* Only \(k=\alpha-\beta\ne0\) for monomials of \(J_j\) with \(j\le K\). They have \(|k|_1\le2q_j\le2pK+2=m\) and support in \(\mathcal N_j\subset\mathcal N_K\), that is \(|x_i-b|\le(2K+1)r=\frac R2\). So (N) covers *all* of them. \(J_{K+1}\) contains modes up to \((2K+3)r\), but it is never divided. For \(j=0\) (G) is used, which is better than (N).
* *No resonant terms.* \(J_j^*=-J_j\) gives \((J_j)_{\alpha\alpha}=0\); \(f_{-k}=-f_k\) gives \(U_j^*=U_j\); since the eigenvectors are real, the swap exchanges the two terms in the bracket, so \(J_{j+1}^*=-J_{j+1}\). Correct.
* *Modes far away.* (6.13): for fixed \(y\) either \(|y-x_i|\ge r\), then \(|\varphi_i(y)|\le\theta\), or \(|y-x_l|\ge r\) for all \(l\notin\mathcal N_{j+1}\) at the same time. The sum over \(y\) is \((2p+2)n^{p+3/2}\theta\). \(\|j-J_0\|\le4n^{3/2}\theta\). Correct.
* *Terms from outside the box.* Only \(e_i\) with \(i\in\mathcal N_j\), \(j\le K\), occur; there \(R-|x_i-b|\ge(2K+1)r\ge r\), so (6.9) holds.
* *Coefficients.* \(\|h_i\|\le n^{p+1}\), \(\|J_0\|\le2n\), \(\|U_j\|(n_1\mu)^{pj}\le\frac{2n}{\gamma_0}\Gamma^j\), \(\sum_j|\mathcal F_j|\le(4p+4)\frac{n^{3/2}\theta}{\gamma_0}m_b\), \(\sum_j|\mathcal G_j|\le16(pK+1)\frac{n\theta}{\gamma_0}m_b\). So \(C_9=20p+24\) is enough. The first inequality in (6.7) and the term \(\frac{2n}{\gamma_0}\Gamma^{K+1}\) are correct.
* (V) is not used in Lemma 10. \(U_{x,b}\) does not depend on \(u,\mu,I\). It is real valued on solutions.
* The time integral is used only in the form \(|\int_{t_1}^{t_2}j+[U]_{t_1}^{t_2}|\le\delta\int m_b\). Correct.

## 4. Section 7, Theorem 1

* (7.1) can be satisfied in both cases; \(K_j,B_j\) depend only on \(p,\varrho\). From (7.1): \(C_U\le4L^2\mu^{-1/100}\), \(k_0\le\mu^{-1/50}\), \(W',\ell\le\mu^{-1/3}\), because \(\frac14+\frac1{50}<\frac13\).
* \(\mathbb P(\mathfrak B_j)\le5T^4e^{-L^2}=5e^{2KL-L^2}\le2^{-j}\): there are at most \(4T^4+1\) intervals, and each contains \(\lceil\mu^{-1/4}L^2\rceil\) independent trials. The Borel–Cantelli lemma is used for each \(p\); the intersection over \(p\) is countable. The event does not involve \(\lambda\) or \(u(0)\). So the exceptional set depends on \(\varepsilon\) only, as claimed.
* *(a)* The energy estimate for \(\chi\) gives \(\frac{4\nu}P\), so \(5\nu/T\) and \(20\nu/T\); this is \(<\mu^2\) for large \(j\), because \(\mu^2T\ge\mu^{-1/2}\) for \(K\ge5\). No decay of \(u(0)\) is needed.
* *(b)* \(M_X\) is continuous, \(M_X(0)=M(0)\ge\mu\), \(M_X(t_2)<\mu^2\). So \(t_1\) exists, (7.4) holds, and \(|x^*|<X-\frac P2\).
* *(c)* \(W+R<W'\) gives the two inclusions and \(S_{k+1}\ge S_{k-1}+m_+^{(k)}+m_-^{(k)}\). There are \(k_0/2\) steps (\(k_0\) is even), so \(S_{k_0+1}\ge\mu\exp(\frac{k_0}{8C_U})\ge\mu^{-1}\), against \(S_{k_0+1}\le2\ell\mu\le2\mu^{2/3}\). Correct. All points stay in \([-X,X]\).
* *(d)* \(\Gamma\le\mu^{5/8}\) for large \(j\) uniformly in \(K_j\) (no constant is raised to the power \(K\)). \(\frac58(K+1)-\frac{K+1}2=\frac{K+1}8\ge\frac34\) for \(K\ge5\), and \(K+2-\frac{K+1}2\ge\frac34\). So \(\delta\le\mu^{(K+1)/2}\) and \(2T\delta n_1\mu\le2n_1\mu^{3/2}\). The final inequality \(\frac12\mu\le2\ell\mu^2+2C_Un_1\mu^2+2n_1\mu^{3/2}\) is impossible for large \(j\). Correct.
* *7.3.* \(T_j\) increases, \(M(t)\ge\frac14t^{-4/K_{j-1}}\), \(\log t\le\frac12K_jL_j\le L_j^{14/13}\), so \(\mathsf e(t)\le C(\log t)^{-1/14}\). Negative times: \(\bar u(x,-t)\) solves the same equation. General \(\varepsilon\): \(M_u(t)=M_w(|\varepsilon|t)\). Correct.
* *Moments of \(t^*\).* \(\mathbb P(j_3\ge j)\le e^{-L_j^2/2}\) beats every power of \(T_{j+1}=e^{K_{j+1}L_{j+1}/2}\). Correct.

## 5. Section 8, Theorem 2

* *8.1.* \(16n\le W\le9n/\varpi\). An interval of \(k\) points on one side of 0 meets at most \(\frac kW+2\) blocks. The three inequalities (8.2) are correct, also for \(x,y\) on different sides of 0 and for \(d_0\) that is not an integer. If \(b\) is active, its neighbourhood lies in \(|y|\ge d_0\). At most two active points are within \(R+1\) of a given \(y\): three of them would need an interval of at least \(4R+3\) points.
* *Lemma 12.* \(2^he^{-4h}\le e^{-h}\), \(2\sum_{h\ge k}e^{-h}\le3.17\,e^{-k}\). \(X_*\) is defined with \(\mathsf T_0\), so it does not depend on \(d_0\). (8.3) correct.
* *8.2.* (8.4): only bonds \(\{b',b\}\) with \(b\) active contribute. (8.5): \(p-\frac14\ge\frac p2+\frac14\) for \(p\ge1\); the thresholds for \(s\) depend only on \(p\), because \(K\le(\log\frac1s)^{1/2}\), \(n\le(\log\frac1s)^2\) and \(\gamma_0^{-1}\le s^{-1/100}\). \(\frac K2=N+2\).
* *8.3.* \(\Delta F(b)\le qWf_Z(b)^{q-1}\), \((1+\frac1q)^{q-1}\le e\), \(2e\le6\), Hölder. At the maximum \(t'\) of \(Y_Z\) one can divide by \(Y_*^{q-1}\). The limit \(Z\to\infty\) and (8.3) give \(2(X_q(0)+d_0)+X_*+6W+2a+4qA_0C_U+12qW\delta t\), and \(6W+6qW\le12qWC_U\). So (8.7) holds for every real \(q\ge1\).
* *8.4.* \(4W\eta\le1\), \(|\partial_\tau G_\tau|\le v\eta G_\tau\), \(C_UA_0\eta=\frac14\), \(A_0\delta=\frac v2\), so the coefficient of \(\int\Psi\) is \(-\frac v4\), and \(S(t)\le\frac53S(0)\). The two evaluations of \(F\) at \(\zeta_0=X+Y+W\) are correct. (8.8) correct.
* *8.5.* In both cases (8.1) and (8.9) hold for large \(i\): \(12W\delta\le108\,n\,s^{N+2-1/(8N)}\le s^{N+1}\), and \(s^{-1/(4N)}\ge\exp(\frac14(\log\frac1s)^{1/2})\) absorbs the powers of \(n\); for compact support \(C_0=5+2a_1\), which does not depend on \(p\). \(\mathbb P(C_V>y)\le\sum_i4e\,e^{-33i}e^{-2\sqrt y}\), by \(\frac yW+W\ge2\sqrt y\) and \(W_i\ge11i\). \(\mathsf v,\mathsf w\) satisfy (0.2); (8.10) and (0.6) with \(c_0=c_6/8\) correct. \(C_V\) depends on \(V,p,\varepsilon,\varrho\) only.
* The passage from \(s\) to the dyadic \(s_i\ge s\) is allowed, because (0.3) for \(s\) implies (0.3) for \(s_i\). \(4W_i^2+36qW_iC_{U,i}\le q\,\mathsf w(s)\) for \(q\ge1\).
* *General \(\varepsilon\).* \(t\to|\varepsilon|t\), \(s\to|\varepsilon|^{-1/p}s\); (0.2), (0.6) and the tail of \(C_V\) are preserved with the new constants. Correct.

## 6. The corollaries and Section 0

* *Corollary 1.* (0.3) holds with \(d_0=0\), \(s=|\lambda|^{1/p}\nu\) for all times, since \(M\le\nu\). (0.4) with \(q=2\), times \(\nu^{1/2}\). The constants are uniform in \(\lambda\) and \(u(0)\). Correct.
* *Corollary 2.* \(\mathsf r_s(t)<\infty\) by compactness of the orbit; (0.3) holds with \(d_0=\mathsf r_s(t)+1\); that \(C_V\) does not depend on \(d_0\) is really needed and really proved. \(5\beta t\le2X_2(0)+2\mathsf r_s+2+C_V+2\mathsf w+\beta t\) gives \(\mathsf r_s\ge\beta t\) for large \(t\). \(t_k\to\infty\) because \(|x_k|\le\mathsf r_s(t_k)\). The converse and the case \(M(t)\to0\) are correct.
* *Section 0.* The solution concept is adequate for unbounded \(V\) (the equation for \(v=e^{itV}u\) is an ordinary differential equation in \(\ell^2\) with a locally Lipschitz right-hand side). Every sentence after Theorems 1 and 2 follows from what is proved. The sketch of the case of unbounded support agrees with Section 6. I found no sentence that is stronger than the proof.

## 7. Second derivations

### 7.1 Lemma 11, parts (c) and (d), with one exponential weight

I find the step from "\(M\) falls from \(\mu\) to \(\mu^2\)" to a contradiction the most critical one, because the good points are rare and the boundary terms \(C_Um_b\) are not small. Here is another proof. It uses (7.1) to (7.5) and Lemma 10, but no pigeonhole principle.

Let \(b_\pm^{(k)}\), \(1\le k\le k_0+1\), be as in (7.5). Since \(b_+^{(k+1)}-b_+^{(k)}\ge W'-W+1=2R+3\), and the same on the left, the neighbourhoods of radius \(R+1\) of these points are pairwise disjoint. Let \(q=(1+\frac1{4C_U})^{-1}\). Let \(\omega(x)=1\) for \(b_-^{(1)}\le x<b_+^{(1)}\), \(\omega(x)=q^k\) for \(b_+^{(k)}\le x<b_+^{(k+1)}\) and for \(b_-^{(k+1)}\le x<b_-^{(k)}\), \(1\le k\le k_0\), and \(\omega=0\) elsewhere. Put \(S(t)=\sum_x\omega(x)|u(x,t)|^2\).

By (6.5), \(\dot S=\sum_x[\omega(x)-\omega(x-1)]\,j_{x-1\to x}\), so only currents \(j_{b-1\to b}\) at the good points \(b=b_\pm^{(k)}\) occur. The jump of \(\omega\) at \(b_\pm^{(k)}\) is \(q^{k-1}-q^k=\frac{q^k}{4C_U}\) for \(k\le k_0\), and \(q^{k_0}\) for \(k=k_0+1\). The jumps on each side add up to 1. In the neighbourhood of \(b_\pm^{(k)}\), \(k\le k_0\), we have \(\omega\ge q^k\). So
\[ \sum_{\pm,\,k\le k_0}\frac{q^k}{4C_U}\,C_U\,m_\pm^{(k)}(t)\le\tfrac14S(t). \]
Lemma 10 on \([t_1,t_2]\) and \(m_b\le n_1\mu\) give
\[ S(t_1)\le S(t_2)+\tfrac14S(t_1)+\tfrac14S(t_2)+4C_Un_1\mu\,q^{k_0}+2\delta T\,n_1\mu . \]
Now \(q^{k_0}\le\exp(-\frac{k_0}{8C_U})\le e^{-2L}=\mu^2\), \(\delta T\le\mu^{1/2}\), \(S(t_1)\ge|u(x^*,t_1)|^2=\mu\) and \(S(t_2)\le2\ell\mu^2\). Hence \(\frac34\mu\le\frac52\ell\mu^2+4C_Un_1\mu^3+2n_1\mu^{3/2}\), which is false for large \(j\). This is complete, and it confirms the choice of \(k_0,\ell,T\) in (7.2).

### 7.2 Lemma 10 as a truncated Neumann series

Along a solution \(\frac d{dt}F=(\mathcal L_0+\mathcal N+\mathcal E)F\), where \(\mathcal L_0\) is the linear part, \(\mathcal N\) the part with \(\lambda h_i\) (near indices only) and \(\mathcal E\) the rest. \(\mathcal L_0\) and \(\mathcal N\) map symmetric to antisymmetric polynomials with respect to the swap, and \(\mathcal L_0^{-1}\) exists on antisymmetric ones, because they have no diagonal terms and (N), (G) hold. So \(U=-\sum_{j\le K}(-\mathcal L_0^{-1}\mathcal N)^j\mathcal L_0^{-1}J_0\) satisfies \((\mathcal L_0+\mathcal N)U=-J_0+J_{K+1}\) exactly. One factor \(\mathcal L_0^{-1}\mathcal N\) costs \(\frac{2(pK+1)|\lambda|n^{p+1}}\kappa\) and gains \((n_1\mu)^p\); the product is \(\Gamma\). This is the content of Lemma 10. The swap is the reversal of time (\(u\to\bar u\)), under which a current is odd.

### 7.3 (0.4) from (0.5)

The two parts of Theorem 2 are proved with different test functions. They are consistent: (0.5) with \(X=Y=\rho\) says \(\mathbb P_t(|x|>4\rho+c)\le4\mathbb P_0(|x|>\rho)+4e^{-\rho/\mathsf w}\) with \(c=2(d_0+\mathsf vt)+C_V+\mathsf w\), for the probability measures \(\nu^{-1}|u(x,t)|^2\). Multiplying by \(q\rho^{q-1}\) and integrating gives \(X_q(t)\le2(d_0+\mathsf vt)+C_V+16X_q(0)+(16q+1)\mathsf w\). This is (0.4) with 16 in place of 2 in front of \(X_q(0)\). It is enough for Corollary 2.

## 8. Numerical tests

Own code, written from the definitions in the text; numerical evidence is not proof. Files in `checks/every-law-audit-c`.

1. *The scheme, literally* (50 digits; Bernoulli potentials; \((p,K,r)=(1,1,1),(2,1,1),(1,1,2),(1,2,1)\); boxes of 13 to 25 sites; up to 45882 monomials; arbitrary values of \(u\) at the two sites outside the box). Diagonal coefficients of \(J_j\) vanish, \(J_j\) is antisymmetric, \(U_j\) symmetric, \(U\) real, and (6.15) holds, all up to relative errors below \(10^{-49}\).
2. *The bounds* (6.13), (6.14), (6.7) with the measured numbers \(\theta,\kappa,\gamma_0\) and \(\Gamma=\frac12\), 25 samples, also for \(u\) adapted to single modes: all quotients left/right are below 1 (at most 0.38 in (6.14), at most \(1.4\cdot10^{-4}\) in (6.7)).
3. *True trajectories.* Chain of 7 sites, \(V=\pm1\), \(\mu=10^{-3}\), time 2000: \(\sup_t|\int_0^tj|=0.43\,\nu\), and \(\sup_t|\int_0^tj+[U_0+\dots+U_K]|=1.2\cdot10^{-3}\nu,\ 5.1\cdot10^{-6}\nu,\ 6.5\cdot10^{-8}\nu,\ 2.9\cdot10^{-9}\nu\) for \(K=0,1,2,3\). For \(\mu\ge10^{-2}\) higher orders do not always help (small denominators), as expected.
4. *A box with small \(\theta\)*: uniform law on five values, \(K=1\), \(r=4\), 49 sites, \(\theta=3.7\cdot10^{-3}\), 86386 monomials. \(|j|/m_b=2\cdot10^{-2}\), \(|j+\dot U|/m_b=1.9\cdot10^{-5}\), which is \(|j-J_0|/m_b\); \(|J_2|/m_b\) is proportional to \(\mu^2\). On a trajectory up to time 3000 with \(\mu\approx5\cdot10^{-3}\): \(|\int j|\le4\cdot10^{-2}m_b\), with \([U_0]\) \(2.5\cdot10^{-6}m_b\), with \([U_0+U_1]\) \(5.3\cdot10^{-7}m_b\).
5. *Sections 7 and 8.* (8.2), the jumps of \(\mathsf T\), "at most two active points" and (8.3): 6.1 million pairs, no violation. Lemma 12: no contradiction. (8.4): defect \(2\cdot10^{-16}\). The step (7.6) and the weighted version in 7.1 above: 2935 random and exponential profiles, no violation.
6. *\(q_0\)* (discretised): below 1 for the Bernoulli laws tried; for a law with \(\mathbb P(|V|=2^k)\sim2^{-k}\) the inequality \(|q_0(\varrho_B)-q_0(\varrho)|\le4\tau_B\) holds in all cases.

## 9. Comparison with the companion notes

* Lemma 10 is [M, Lemma 1] for dimension one. The proof is repeated completely.
* Section 8 follows [M, Sections 3 to 5]. The proofs are repeated. Lemma 12 replaces [M, Lemma 2] and has its own proof. The factor 10 in [M] is \(2D\cdot5^D\) for \(D=1\), as 9.1 says.
* The quiet shell and the argument with the last time are in [G, 7.3]; here they are repeated with proof. The pigeonhole step is new and proved.
* Statements of the companions that are used without proof ([M, Theorem 3], [O, Theorem 1 and Section 3.4], [G, 9.2 and 9.3], [R]) occur only in comparisons and remarks, never in a proof. They are quoted correctly, and the section numbers exist.

## 10. Literature

I opened every source of the reference list at the place cited, except those named in Section 12. Versions, dates and journal data agree with arXiv, Hexagon and Crossref. I found no wrong sentence.

* *Bourgain.* The two quotes from [B] agree with the problem sheet. [B06, problem (c)] asks for the growth of \(D(t)\); (1.4) in [BW] is described correctly.
* *Is Proposition C known?* I searched arXiv, the web, Hexagon and Crossref on 30 December 2026 for quantitative lower bounds for integer combinations of eigenvalues of the Anderson–Bernoulli model and found none. The nearest results are those that 9.3 names: [LPPS, Theorem 1.10] (no rate, Frostman condition), [BGS, Theorem 1] (irreducibility under the extended Riemann hypothesis), [Ek, Theorem 4], [FKS1] (uniform law). The deduction with the permutation \((ab)(cd)\) is correct.
* *Are results for all times with singular laws known?* I found none for general data, except those that 9.4 names.
* *Credits.* [DGHH] (scheme with an order that grows, last time with maximum \(\mu\), no linear hopping), [Huv, 4.1], [DHP, Section 4], [DGHP, Theorem 2, 1.3, 3] and the quote from [Gia] are correct. [SVW, Theorem 4.5], [GSo], [BDF], [JZ], [Hae], [Han], [Hur, Theorem 1.3], [B1], [Sod], [MS], [WZ], [KKFA], [LW], [Li], [LSZ] are described correctly.
* *Side claims of 9.1 and 9.2.* \(R\ge16K^2\log\frac1s\) and the exponents \(\frac{12}{13},\frac{13}{12}\); \(\log\frac1{s_0}\ge C_*(12p+2)^{13}\) and \((24p)^{13}C_*\); the statement for \(\lambda=0\); the generalisation to \(\lambda_x\): recomputed, correct.

## 11. Attempts to break the statements

Without success: \(\lambda=0\); \(\nu\) large; \(u(0)\) with very slow decay; \(\mu=0\) outside the ball; \(d_0\) large, not an integer, or depending on \(t\) and \(u\); \(q=1\) and \(q\to\infty\); \(\mathcal N_0=\emptyset\) (impossible at a good point if \(n\theta^2<1\), and harmless in Lemma 10); \(K_j\to\infty\) with \(j\) (no constant is raised to the power \(K\)); very large \(|V_x|\) between the good points (only real terms, they do not enter the currents); laws with \(\mathbb E\log^+|V_0|=\infty\); laws with atoms far apart; \(x^*\) near the edge of \([-X,X]\); \(t_2=0\); good points close to 0 on both sides; \(p\ge2\).

One attack on condition (N) for Bernoulli laws is instructive. If the box contains a block of length \(L\) and, elsewhere, the complementary block (\(a\) and \(b\) exchanged), then to every eigenvalue \(E\) of the first block belongs an eigenvalue \(a+b-E\) of the second one (for \(\varepsilon=1\)), up to an error \(e^{-cL}\). So there are combinations \(E_i+E_{i'}-E_l-E_{l'}\) of this size (numerically \(e^{-0.78L}\) for \(a,b=\mp2\)). Such blocks exist with probability about \(R^22^{-L}\), so typical boxes have resonances of the size \(R^{-c}\), but not smaller ones of this kind. The proof needs only \(\kappa=s^{1/4}\), which is much smaller than every power of \(1/R\). So there is no conflict, and the text rightly does not claim more.

## 12. Files, and sources that I could not open

* Code and output are in `checks/every-law-audit-c`.
* [CKM]: neither the publisher's page nor Project Euclid could be opened from my machine. Its hypotheses are confirmed by [Hur, Theorem 1.2], [Ek], the remark after [SVW, Proposition 3.3] and the abstract. Its Theorem 4.1 (an estimate of Wegner type) is cited with this number and content in [Hur, Section 4]; the number of its Theorem 2.1 is not checked.
* [B06]: the PDF could not be opened; I saw the relevant text (problem (c), Theorem 3.1) in an extract of a search tool. [Gia]: the same; the quote and the title of the section are verbatim in that text.
* [B]: only the quotes in the problem sheet, as the object says.
* The papers of Albanese and Fröhlich, of Albanese, Fröhlich and Spencer and of Fröhlich, Spencer and Wayne (F1) are quoted from [BW, Section 1] and [M, 7.3]; I did not read them.
