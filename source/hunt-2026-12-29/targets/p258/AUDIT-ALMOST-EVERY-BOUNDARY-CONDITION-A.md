*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-ALMOST-EVERY-BOUNDARY-CONDITION.md`, the whole text. The findings F1 to F5 and the suggestion on Section 6 are carried out in the published version. sha256 of the original report: 0b478cdf9ed49a6b18c72dab314ef22b27588ad3690da8e5fa654fdd1484c063.*

# Audit A of `NOTE-ALMOST-EVERY-BOUNDARY-CONDITION.md`

Object: the audited version, 28470 bytes, sha256 `a3561d09b65400c89c2aadd648c91c516326f95fc1188768d8dd200b8b564803` (checked). 30 December 2026.
I re-derived every step, opened all five cited sources and ran numerical tests. I opened no other text of this collection on the question.

## 1. Verdict

**Whole text: VALID WITH MINOR FIXES.** I found no gap and no mathematical error. The fixes are wording only (F1 to F5); no estimate, constant or hypothesis changes.

| Statement | Verdict |
|---|---|
| Lemma 5 and (2.2) | VALID |
| Lemma 6 | VALID |
| Lemma 7 | VALID |
| Lemma 8 | VALID |
| Lemma 8a | VALID |
| Proposition 9, case A | VALID |
| Proposition 9, case B | VALID |
| Proposition 10 | VALID |
| Theorem 4 | VALID |
| Lemma 11 | VALID |
| Theorem 1 | VALID WITH MINOR FIXES (F1) |
| Theorem 2 | VALID WITH MINOR FIXES (inherits F1) |
| Proposition 3 | VALID |
| Section 6 | VALID |

What is proved is localization for Lebesgue almost every boundary condition. Bourgain's operator itself (\(t=0\)) stays open, and Section 6 says so.

## 2. Findings

**F1. Theorem 1, sentences 2 to 4 (wording; the only one that touches a statement).** The restriction to almost every \(t\) stands only in the first sentence. If the later sentences are read for all \(t\), the density of the eigenvalues is false: by Proposition 3 there is a dense \(G_\delta\) of \(t\) with no eigenvalue in \((-2,2)\). The decay (1.1) is also not proved for the exceptional \(t\), because their eigenvalues may lie in \(\mathcal N\). The proof gives exactly the restricted version.
Corrected text: "There is a set \(\mathcal T\subset\mathbb R\) of full Lebesgue measure such that for every \(t\in\mathcal T\): \(H_t\) has pure point spectrum; its eigenvalues are dense in \([-2,2]\); and for every eigenfunction \(u\) of \(H_t\) there is \(\kappa>0\) with (1.1)."

**F2. Section 3, Step 1, (3.1) to (3.3) (cosmetic).** \(\operatorname{Im}(e^{ik}\zeta(n-1))=\sin k\,\psi(n)\) and (3.2) need a real solution \(\psi\). Write "every real solution". It is only used for \(\psi_E\), which is real.

**F3. Lemma 8, quotation of [S, Theorem 1.8] (cosmetic).** The survey assumes \(A\ge0\) in that section. Apply it to \(H+2+C_0\), or use this direct proof. \(F_t(z)=\langle\delta_1,(H_t-z)^{-1}\delta_1\rangle=1/(t+1/F_0(z))\), so \(\int\operatorname{Im}F_t(z)\,dt=\pi\) for every \(z\) in the upper half plane. So \(\int\rho_t\,dt\) has the same Poisson integrals as Lebesgue measure and is equal to it.

**F4. Proposition 10 (cosmetic).** "if also \(m_1\ge4/c\)" should be "\(m_1\ge\max(m_0,4/c)\)".

**F5. Small additions (cosmetic).**
- Section 1, idea (b): add "in a compact interval that avoids \(\pm2\)" and "for values between \(c_0\) and \(C_0\) in modulus".
- Proof of Theorem 2: say why \(y_l\to\infty\). For fixed \(m\) the number of \(x\le N\) in (P) is at least \(Ne^{-\Lambda^m}\), which tends to infinity.
- Some letters have two meanings (\(\Lambda\): contour radius and constant in (P); \(\delta\); \(z\)). "Carmona's identity" has no reference.

*Suggestion, not an error.* Section 6 could say that the exceptional set of \(t\) has measure zero but contains a dense \(G_\delta\), so a genericity argument cannot settle \(t=0\).

*Size of the constants.* For \(c_0=C_0=1\) and \(E=2\cos k\), \(k\in[\pi/4,3\pi/4]\), the proof gives \(K_0\approx5.8\cdot10^4\), \(\Lambda\approx1.7\cdot10^{15}\) and \(\kappa\approx2\cdot10^{-5}\). They are finite and consistent, but (1.1) is a very weak rate.

## 3. Record of the check, in ten groups of questions

*Order of the constants.* \(c_0,C_0,I\) fix \(r,\sigma,v^*,D_*,\varkappa,q_0\), then \(K_0\); then \(K\ge K_0\) is taken from (P), which fixes \(\Lambda_K\); then \(m_0,m_1\), then \(B,k_0\). Nothing is used before it is chosen. \(\lambda\ne0\) is arbitrary, and I found no hidden smallness or genericity assumption.

**(a) Lemma 5.**
- \(p_n=\det(E-H_{[1,n]})\) satisfies the recursion of \(\psi_E(n+1)\) with \(p_0=1\), \(p_{-1}=0\). So \(\det(E-D)=\psi_E(b+1)+i\psi_E(b)\).
- For \(X_{ab}\) one deletes row \(b\) and column \(a\). The rest is block triangular with blocks \(E-H_{[1,a-1]}\) and a triangular block with diagonal \(-1\). The entry \(-i\) of \(D\) is in the deleted row, and the sign does not matter.
- \(X-X^*=X(D-D^*)X^*=-2iX\delta_b\delta_b^TX^*\) is right, so \(-\operatorname{Im}X_{aa}=|X_{ab}|^2\).
- The eigenvalues of \(D\) lie strictly in the lower half plane. The half circle gives \(+i\pi\), so \(\int F=-i\pi\).
- (2.2): for \(a\ge1\) the identities for \(a\) and \(a+1\le b\) give \(2\pi\delta^2\); for \(a=0\), \(R_E(0)=\psi_E(1)=1\) gives \(\pi\delta^2\). It holds for all \(0\le a<b\) and all \(\delta>0\), uniformly in \(V\).

**(b) Lemmas 6 and 7.**
- For each \(b\) there are \(b\) values of \(a\), so the sum is \(2\pi\sum b^{-3}<\infty\). Only finitely many pairs are exceptional, and the minimum of \(b^2R_E(b)/R_E(a)\) over them is positive.
- The recursion for \(\alpha_n\) and (2.5) are right.
- For \(n<j\le n^3\), (2.3) is used for \((n,j-1)\) and \((n,j)\): at most \(n^3\) terms with \(j^4\le n^{12}\), which gives \(n^{15}\).
- For \(j>n^3\), \(R_E(n)^2\le M_E^{2n}\) and \(n<j^{1/3}\), so \(\exp(\sqrt n)\) growth is enough.
- \(\det(w_n,U_n)=1\), so \(w\) and \(U\) span all solutions.

**(c) Lemma 8.**
- \(\mathcal N\) is defined by \(R_E\), that is by \(V\) alone. The coupling \(t\) only changes the value at site 0 (\(\varphi(0):=t\)), so one null set serves all \(t\).
- \(\varphi(n,H_t)\delta_1=\delta_n\) gives \(|\varphi(n,E)|\le C(E)n\) for \(\rho_t\)-almost every \(E\). By Lemma 7 such a solution is a multiple of \(u_E\), hence in \(\ell^2\).
- So \(\rho_t\) is carried by the countable set of eigenvalues, and \(\delta_1\) is cyclic. No other spectral component is left.
- An eigenfunction does not vanish at 1, so every eigenvalue has \(\rho_t(\{E\})>0\) and lies outside \(\mathcal N\).
- The complement of \(\mathcal N\) is an intersection of two \(F_\sigma\) sets, so \(\mathcal N\) is Borel.

**(d) Lemma 8a and Proposition 9.**
- Lemma 8a is right; I derive it again in Section 4.
- Case A: \(L\ge K^m/2\) holds for \(K\ge4\). The exceptional set has measure at most \(2\pi Le^{-\kappa_0L/2}+2\pi e^{-\kappa_0L/8}\), and the exponent \(1/2-1/16>1/4\) is enough. The size of the isolated values is not used.
- Case B, coordinates: (3.1) and (3.2) are right. The first block has \(K\) rotations, the others \(K^i-K^{i-1}\).
- Averaging: \(\varphi\mapsto\arg U_v(e^{i\varphi})\) has derivative \(|U_v(e^{i\varphi})|^{-2}\), so the mean of \(|U_v|^{-2}\) is 1. By Cauchy-Schwarz \(\Phi(v)<1\) for \(v\ne0\), and compactness gives \(q_0<1\).
- (3.4): \(D_i\le3\varkappa^2g_i\), \(\eta_1=\exp(12\pi\varkappa^2/K)-1\), \(\eta_2=4\pi D_*/K\) and \(\eta_3\) are right. Apart from \(K\) they depend only on \(c_0,C_0,I\), not on \(m\), \(x\) or the signs of \(V\).
- The intervals \([k_1,\beta_i]\) stay in \([k_1,k_2+r]\), because \(\sum_i2\pi/g_i\le4\pi/(K-1)\le8\pi/K\le r\).
- (3.4) is an integral for the fixed vector \(\zeta_0=1\) and is used only for \(\|S_m\cdots S_1\|\ge|\zeta_m|\). The true vector \(\zeta(x)\) enters only through \(\mathcal B_2\) and Lemma 8a.
- \(\mathcal B_2\) depends on \(V\) to the left of \(x\), but (2.2) with \(a=x\) bounds its measure by \(4\pi m\tau^{-2}q^{m/4}\) for every such \(V\).
- The proof gives an \(m_0\) that does not depend on \(K\), which is more than the statement says.

**(e) Proposition 10.**
- Disjointness is used only for \(b_j\le x_{j+1}\). The sum telescopes to \(\log R_E(N)\), because \(R_E(0)=1\). \(J\ge1\) follows from \(N\ge\exp(\Lambda^m)\).
- The negative parts have integral at most \(\pi e^{-2y_0}=\pi e^{-cm/2}\). There are \(2J+1\le3J\) of them, and \((J+1)y_0\le\frac12Jcm\).
- Chebyshev's inequality gives \(5e^{-cm}+12\pi e^{-cm/2}/(cm)\). Only linearity of the integral is used; no independence.

**(f) Section 4.**
- \(e^{-cm_k/3}\le(k+1)^{-2}\) is summable, and \(\Lambda^{m_k}\le\Lambda(k+1)^{B-2}\le k^{B-1}\).
- For \(N_k\le n<N_{k+1}\): \(N_k\ge n\exp(-B2^Bk^{B-1}-1)\) and \(k^{B-1}\le(\log n)^{1-1/B}\). So (2.3) carries (4.1) to all large \(n\), for every \(\kappa<1/B\).
- \(B\) depends on \(I\), so \(\kappa\) depends on \(E\). The text says this.
- (1.1) holds for every eigenfunction of the good \(t\), since all their eigenvalues are outside \(\mathcal N\).

**(g) Lemma 11.**
- The moduli are coprime, because \(z=4m\le4^m\le A<q_j\). \(Q\le2^{16m+4A^2}\le\exp(K^{3m})\) is right.
- \(x+K^i\) is not divisible by any \(q_j\) (\(0<|K^i-j|<q_j\)), nor by any \(p\le z\) (residue \(K^i\) if \(p\nmid K\), residue 1 if \(p\mid K\)).
- Other primes \(p\) with \(p^2\le N\) remove at most \(T/p^2+1\) values of \(l\) each. Primes with \(p^2>N\) remove none, because \(x+K^i\le N\).
- The total removed is at most \(T/4+m\sqrt N\le T/2\), using \(T\ge\frac12N^{8/9}\ge4m\sqrt N\).
- The intervals lie in \([1,N]\), and they are disjoint because \(Q>A\). All \(m\ge1\) and all \(N\ge\exp((9K^3)^m)\) are covered.

**(h) Quoted theorems (sources opened).**
- [S, Thm 1.8, p. 117]: \(\int d\mu_\alpha\,d\alpha=dE\), tested on \(L^1(dE)\). Fine, see F3.
- [DMS, Cor. 4.2, p. 65]: \(A_0\) without a.c. spectrum, \([\alpha,\beta]\subset\operatorname{spec}(A_0)\), cyclic range of \(P\). All satisfied by \(H_{t_0}\), and the conclusion is quoted correctly.
- [R, Thm 1.1]: finitely many values and nonempty a.c. spectrum imply that \(V\) is eventually periodic. The text uses it only for \(\lambda\mu+t\delta_1\), which has finitely many values and is not eventually periodic (it has arbitrarily long zero intervals but is not eventually zero).
- [G, Thm 1]: "there is a thin set \(Z\)" (first category). Quoted correctly; not needed for the proof.
- [B]: the operator (1.0) and the remark on Remling's theorem are there as the text says. The open question, as it was given to me, is there word for word.

**(i) Does it prove too much? No.**
- \(V=0\): (P) fails and \(\Phi(0)=1\), so case B gives no gain. It must fail, since the spectrum is a.c. (The argument of case A still gives growth for \(|E|>2\), which is true.)
- Values \(v\ne0\) at \(K,K^2,K^3,\dots\) only: (P) already fails for \(m=1\), because there are only about \(\log_KN\) nonzero values up to \(N\). Proposition 9 with \(x=0\) still holds and gives power growth. But \(R_E\) is polynomially bounded for \(|E|<2\), so the hypothesis of Lemma 7 fails.
- It must fail there. For small \(|v|\) and large integer \(K\), Zlatos (arXiv:math-ph/0210054v1, Theorem 4.1) proves purely singular continuous spectrum in \(J\subset(-2,2)\) for every boundary condition. For a.e. energy in \(J\) there is power growth, and the subordinate solution decays like a power (his Lemma 2.1).
- For random positions his Theorem 6.3 gives, for a.e. boundary condition, local dimension \(1-\ln(1+v^2/(4-E^2))/\ln K\) in the middle of \([-2,2]\) and dense pure point spectrum in the rest. If \(x_n/x_{n+1}\to0\) with bounded values \(a_n\), the spectrum in \((-2,2)\) is purely singular continuous when \(\sum a_n^2=\infty\) and purely a.c. otherwise (quoted there from Kiselev-Last-Simon and Krutikov-Remling).
- Periodic \(V\): if \(K^m-K^{m-1}\) exceeds the period, (1.2) forces \(V=0\). So (P) fails, as it must because of the bands.
- Patterns only up to a level \(M\), for example the \(K^M\)-periodic repetition of one block: Proposition 10 works for fixed \(m\le M\) and shows, for \(K\ge K_0\) and \(M\ge m_1\), that the bands in \(I\) have measure at most \(e^{-cM/3}\). The choice \(m_k\to\infty\) in Section 4 fails, as it must.
- Cross-check from outside: under (P), \(v\delta_0\) with some \(|v|\ge c_0\) is a limit of shifts of \(V\), and it is not reflectionless on any set of positive measure. So [R, Theorem 1.4 and the remark after it] excludes a.c. spectrum for every \(t\), in agreement with Theorem 4.

**(j) Sections 1 and 6.** Both "not settled" points are correct. "One cannot have every in place of almost every" follows from Proposition 3. The only statements of Section 1 that are too strong as printed are those in F1; the informal summary needs the small additions in F5.

## 4. Second derivation of the critical steps

**Lemma 5 by moments.** With \(F(z)=((z-D)^{-1})_{11}\), the measure \(d\nu=dE/(\pi R_E(b)^2)\) is \(-\frac1\pi\operatorname{Im}F(E)\,dE\). A closed path of length \(j\) from 1 that uses the entry \(-i\) at site \(b\) has \(j\ge2b-1\). So \(\int E^jd\nu=(D^j)_{11}=(H^j)_{11}\) for \(j\le2b-2\). As \(\psi_E(a)\) has degree \(a-1\le b-1\) and \(\psi_H(a)\delta_1=\delta_a\), we get \(\int\psi_E(a)^2d\nu=1\).

**Proposition 9, case B: norm growth without nested intervals.** Extend \(v_i\) to all \(k\in\mathbb R\) by \(v_i(k)=V(x+K^i)/\sin\bar k\), where \(\bar k\) is the nearest point of \([k_1,k_2]\). With \(\sigma=\min_{[k_1,k_2]}\sin k\): \(c_0\le|v_i|\le v^*=C_0/\sigma\), \(|v_i'|\le D_*=C_0/\sigma^2\), \(\varkappa=1+v^*\), and \(q_0=\max\{\Phi(v):c_0\le|v|\le v^*\}<1\). Let \(\zeta_0=1\), \(\zeta_i=U_{v_i}(e^{ig_ik}\zeta_{i-1})\) on \(\mathbb R\). The \(v_i\) are Lipschitz, so derivatives exist almost everywhere. As in the text, \(D_i:=\operatorname{ess\,sup}|\zeta_i'/\zeta_i|\le3\varkappa^2g_i\) for \(K\ge\max(2D_*,6\varkappa^2)\).

Put \(G(v,\theta)=|U_v(e^{i\theta})|^{-1}\le\varkappa\), with mean \(\Phi(v)\) in \(\theta\), and \(h(v,\theta)=\int_0^\theta(G(v,s)-\Phi(v))\,ds\). Then \(h\) is \(2\pi\)-periodic in \(\theta\), \(|h|\le2\pi\varkappa\), \(|\partial_vh|\le4\pi\varkappa^2\), \(|\partial_\theta h|\le\varkappa\). Write \(\zeta_{i-1}=\rho e^{i\phi}\), \(\theta=g_ik+\phi\). Then \(|\rho'/\rho|,|\phi'|\le D_{i-1}\) and \(|\zeta_i|^{-1}=\rho^{-1}(\Phi(v_i)+\partial_\theta h(v_i,\theta))\), and
\[ g_i\,\partial_\theta h=\tfrac{d}{dk}\bigl[h(v_i(k),\theta(k))\bigr]-\partial_vh\,v_i'-\partial_\theta h\,\phi' . \]
Let \(w(k)=\exp(-\operatorname{dist}(k,[k_1,k_2]))\), so \(|w'|\le w\) and \(\int w\le\pi+2\). Integration by parts has no boundary terms (\(w\) decays, \(\rho^{-1}\le\varkappa^{i-1}\)), and \(|(w\rho^{-1})'|\le(1+D_{i-1})w\rho^{-1}\). With \(1/g_i\le2/K\) and \(D_{i-1}/g_i\le6\varkappa^2/K\),
\[ \int_{\mathbb R}\frac{w}{|\zeta_i|}\,dk\le\Bigl(q_0+\frac{C_1}K\Bigr)\int_{\mathbb R}\frac{w}{|\zeta_{i-1}|}\,dk,\qquad C_1=4\pi\varkappa+6(2\pi+1)\varkappa^3+8\pi\varkappa^2D_* . \]
For \(K\ge2C_1/(1-q_0)\) the factor is at most \(q=(1+q_0)/2\), so \(\int_{k_1}^{k_2}|\zeta_m|^{-1}dk\le(\pi+2)q^m\). This is (3.4) with \(\pi+2\) in place of \(\pi\). The constants do not depend on \(m\), \(x\) or the signs.

**From the norm to the vector (Lemma 8a again).** Let \(r_i=|w_i|/|w_0|\) and let \(Q_i\) be the rotation that takes \(e_1\) to \(w_i/|w_i|\). Then \(Q_i^{-1}S_iQ_{i-1}\) is upper triangular with diagonal \(r_i/r_{i-1}\), \(r_{i-1}/r_i\) and corner \(|b_i|\le\varkappa\). Multiplying these matrices,
\[ \|S_m\cdots S_1\|\le r_m+\frac1{r_m}+\varkappa\,r_m\sum_{i=1}^m\frac1{r_{i-1}r_i}. \]
If \(r_i\ge\delta\) for \(0\le i\le m\) (so \(\delta\le r_0=1\)) and the norm is \(s\ge2/\delta\), this gives \(r_m\ge s\delta^2/(2(1+m\varkappa))\). Step 3 of the text then follows unchanged.

**Proposition 10 by Jensen's inequality.** Let \(A\subset I\) be a Borel set with \(|A|=\alpha>0\). Since \(\int R_E(a)^2/R_E(b)^2dE\le2\pi\) for \(a<b\), Jensen's inequality gives for all \(a<b\) (for \(a=b\) the left side below is 0)
\[ \frac1\alpha\int_A\log\frac{R_E(b)}{R_E(a)}\,dE\ge-\tfrac12\log^+\frac{2\pi}\alpha . \tag{*}\]
Let \(A=\{E\in I:\log R_E(N)<\frac12Jcm\}\) and suppose \(\alpha\ge e^{-cm/3}\).
- Gaps: by (*) each \(Y_j\) has mean at least \(-(cm/6+1)\) over \(A\). There are \(J+1\le2J\) of them, total at least \(-J(cm/3+2)\).
- Blocks: outside \(\mathcal B_j\), \(X_j\ge cm\). On \(A\cap\mathcal B_j\), of measure at most \(e^{-cm}\), (*) bounds the integral of \(X_j\) below by \(-\frac12e^{-cm}(cm+2)\). So the mean of \(X_j\) over \(A\) is at least \(cm-e^{-2cm/3}(\frac32cm+1)\).

So the mean of \(\log R_E(N)\) over \(A\) is at least \(J(\frac23cm-2-o(1))\), which exceeds \(\frac12Jcm\) for \(cm\ge13\). This contradicts the definition of \(A\). So \(|A|<e^{-cm/3}\), which is Proposition 10 with \(\frac12\) in place of \(\frac14\).

**Section 4 again.** Let \(\Lambda^{m_k}\) be about \(k^{B-1}\). Then the bad sets at \(N_k=\exp(k^B)\) have measure about \(k^{-c(B-1)/(3\log\Lambda)}\), which is summable for \(B>1+3\log\Lambda/c\). The choice \(B=2+6\log\Lambda/c\) in the text is safe. Scales \(N_k=2^k\) would not be summable, so the loss \(e^{-(\log n)^{1-\kappa}}\) comes from the method.

## 5. Numerical checks (not part of the proof; the programs are in `checks/audit-a`)

- Lemma 5: the integral divided by \(\pi\) is 1 to 20 digits by quadrature (random \(V\), \(b=3,5\), all \(a\le b\)) and to 39 digits by residues (random integer \(V\), \(b\le7\), all \(a\le b\)).
- (2.2) for \(\lambda\mu\), \(\lambda=1,3\), all pairs \(b\le40\), five values of \(\delta\): measured size at most 0.38 of the bound.
- Lemma 8a: 46790 admissible random samples, no violation. The triangular bound of Section 4: 20000 samples, no violation.
- (3.4): \(K=10,30,60\), \(m\le4\), random signs. Factors per step 0.931 to 0.933 for \(\lambda=1\) (\(q_0=0.945\)) and 0.980 to 0.981 for \(\lambda=0.5\) (\(q_0=0.985\)). The weighted version of Section 4: 0.915 to 0.916 for \(\lambda=1\).
- Proposition 9, \(K=16\), \(m\le8\), with zero, random or constant potential to the left (\(x=300\)): \(\int R_E(x)/R_E(x+K^m)\,dE\) decays geometrically at the same rate in all three cases. Monte Carlo estimates of the second moment jump (up to 82, although the exact value is at most \(2\pi\)) because of a heavy tail. The measures in (2.2) themselves stay below 0.08 of the bound.
- Periodic repetition of the block (\(K=16\), \(\lambda=4\)): band measure in \(I\) is 0.77, 0.44, 0.23, 0.13, 0.074, 0.042 for \(M=1,\dots,6\).
- Lemma 11: the construction was carried out for eight pairs \((K,m)\) with \(K\le10\), \(m\le3\). All congruences and size bounds hold; 92 to 98.5 percent of the tested \(l\) pass (squares of primes below \(2\cdot10^5\)).
- Lemma 7 for \(\mu\) at five energies, 700 to 2600 digits: \(|U_n|R_E(n)\le577\) for \(n\le2500\), and \(E\) is an eigenvalue of the truncated \(H_t\) for \(t=u(0)/u(1)\) up to \(10^{-14}\).

## 6. Sources opened

Bourgain arXiv:1012.5217v1 (TeX source); Remling arXiv:0706.1101v2; del Rio-Makarov-Simon and Simon's survey (B. Simon's page); Gordon (Project Euclid; the site refused a direct download, so I read the text through the web fetch tool); Zlatos arXiv:math-ph/0210054v1. The bibliographic data of [B], [DMS], [G] and [R] agree with Crossref.

## 7. Not checked

Whether the result is new; the page number of Remling's Theorem 1.1 in the Annals version (I read the arXiv version). No step was checked with a proof assistant.
