*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `SECOND-PROOF-ALL-DIMENSIONS.md` (Sections 1 to 5 and 8). Findings 1 to 11 are carried out in the published version; finding 12 is optional, and nothing was changed for it. sha256 of the original report: 29764c445e2df1011e060c6d444610fc88fb161d0c6ffe42dc39d047c32d2a98.*

# Audit A of `SECOND-PROOF-ALL-DIMENSIONS.md`: Sections 1 to 5 and 8

30 December 2026. Object: `SECOND-PROOF-ALL-DIMENSIONS.md` in its first version, 126604 bytes, sha256 `79b8388501a432e5447449f42267b692971a96ed89801d9c9459791aff41ac32`. Line numbers refer to that version.

## 1. Verdict

**Sections 1 to 5 and 8 as a whole: VALID WITH MINOR FIXES.**

* **Sections 1 to 5.** I found no gap and no false statement. Two small corrections are needed, and both repairs are complete: a constant in Lemma 4.5 / Proposition 4.7 is taken at the wrong level (this matters for \(N=1\), which the recursion uses for \(r=1\)), and \(\mu_0\) denotes two different thresholds.
* **Section 8.** The mathematical statements are correct. The claims of novelty and the credits have to be corrected before the text is published (findings 3 to 5).
* **Theorem 1** follows from Proposition 2.3 and Theorem 2.4. Their proofs (Sections 6 and 7) belong to the other auditor. I read those sections only for the way they use Sections 2 to 5. Every hypothesis is satisfied there (Section 5 of this report).
* **Proposition 4.7**, the step I consider critical: Section 4 of this report gives a second proof without compactness and with explicit multipliers.

| Statement | Lines | Verdict | Finding |
|---|---|---|---|
| "From Theorem 1 to (3)", conventions, (1.1) | 26–35 | VALID | 11 |
| Lemma 2.1, finiteness of \(K\) | 40–49 | VALID | |
| (2.2), the norm \(\Vert\cdot\Vert_*\), Lemma 2.2, (2.3) | 52–84 | VALID | 12 |
| Lemma 2.5 | 114–124 | VALID | |
| Deduction of Theorem 1 from Lemma 2.1, Prop. 2.3, Thm. 2.4 | 108–110 | VALID | |
| Prop. 2.3 and Thm. 2.4 | 98–106 | statements well posed, quantifiers in the right order; no verdict on the proofs (Sections 6, 7) | |
| (H1)–(H4), (3.1) | 128–144 | VALID | |
| Lemma 3.1 | 148–155 | VALID | |
| Lemma 3.2 (hitting lemma) | 157–171 | VALID | |
| Lemma 3.3 (local inequality) | 175–191 | VALID | |
| (3.2), Lemma 3.4, Lemma 3.5 | 192–212 | VALID | 12 |
| Lemma 3.6 (linear algebra) | 216–229 | VALID | |
| (4.3), (4.4), Lemma 4.1 with (4.5) | 233–268 | VALID | 2 |
| Lemma 4.2, Lemma 4.3 | 270–302 | VALID | |
| Lemma 4.4 | 308–312 | VALID WITH MINOR FIXES | 2 |
| Lemma 4.5 | 314–346 | VALID WITH MINOR FIXES | 1, 2 |
| Lemma 4.6 | 350–354 | VALID | |
| **Proposition 4.7** | 358–384 | VALID WITH MINOR FIXES | 1, 2 |
| Corollary 4.8 | 386–390 | VALID | |
| Lemmas 5.2, 5.3, 5.4 | 436–477 | VALID | |
| Definition of light waves, Proposition 5.1 | 394–406, 478–486 | VALID | |
| Section 8 | 854–898 | VALID WITH MINOR FIXES | 3–10 |

## 2. Findings

### In Sections 1 to 5

**Finding 1 (minor; repair complete).** *Place:* Lemma 4.5 (line 316) and the proof of Proposition 4.7, parts (a) and (d) (lines 367 and 382).
*What is wrong:* the set \(\mathcal Z_m\) of Lemma 4.5 is defined by (4.8) with the constant \(C_\zeta\) that belongs to the \(\zeta\) of the lemma. In Proposition 4.7(a), condition (4.8) is secured with the constant for \(\zeta/4\). In (d), Lemma 4.5 is applied with \(\zeta/2N\). For \(N\ge2\) this fits as soon as \(C_\zeta\) is non-increasing in \(\zeta\), which is not said. For \(N=1\) we have \(\zeta/2>\zeta/4\), and the points of (a) need not satisfy (4.8) with the smaller constant.
*Corrected text:* "**Lemma 4.5.** Let \(m\le N\). For every \(\zeta\in(0,1]\) and every \(\mathsf C\ge1\) there is \(H_*(\zeta,\mathsf C)\) such that … Let \(\mathcal Z_m\) be the set of the \((t,x)\) which satisfy (4.8) with \(\mathsf C\) in the place of \(C_\zeta\), …". In 4.7(d): "\(H_1\ge\max(R_0^2,H_*(\zeta/2N,\mathsf C))\), \(\mathsf C\) the constant of (4.8) in (a)".
*Why this suffices:* the constant enters the proof of Lemma 4.5 at three places only: \(2^i\le C\log H_1\) in Step 2(a), the factor \(e^{3A_1}\) in Step 2(c), and the last line, which becomes \(C\,\mathsf C\,H_1^{-\gamma_1}K_1^4\le\zeta\). At each of them it is beaten by taking \(H_1\) large, and \(C_*\) does not depend on it.

**Finding 2 (cosmetic).** *Place:* Lemmas 4.1, 4.4, 4.5, Proposition 4.7, Corollary 4.8 (lines 254, 308, 316, 358, 386).
*What is wrong:* \(\mu_0\) is introduced in Lemma 4.1 as the threshold needed there. Lemma 4.4 uses the same letter for the threshold of Lemma 3.3.
*Corrected text*, after Lemma 4.1: "From now on \(\mu_0\) is the minimum of this number and of the threshold of Lemma 3.3 for \(M=N\), \(a_0=1\) and the constants which (4.6) gives in the proof of Lemma 4.4."

### In Section 8

**Finding 3 (not mathematical; must be corrected before publication).** *Place:* "What is new here", item (i) (line 884), and the Status paragraph (line 6).
*What is wrong:* item (i) claims Theorem 1 for \(n\ge4\), \(\frac{2n}{n-1}+\varepsilon_n\le p<\frac{2(n-1)}{n-2}\), as new. The same theorem, with its own top-rank theorem (Theorem 2.7 there), is in the public file `source/hunt-2026-12-29/targets/p344/NOTE-ALL-DIMENSIONS.md` of the same project (30 December 2026, commit f4fa5fa4).
*Corrected text:* "(i) A second proof of Theorem 1 for \(n\ge4\), by way of Theorem 2.4. The first proof is in `NOTE-ALL-DIMENSIONS.md` (30 December 2026)." In line 6 write "is not treated here" instead of "remains open". I did not check openness.

**Finding 4 (credits incomplete; should be corrected before publication).** *Place:* lines 877–878 and items (iii), (iv) of "What is new". The text names Wang and Yang for the recursion, the energy, the detection and the tree. Much more of Sections 3 to 6 is theirs. Places read in Z. Wang, Hexagon 2612.09439v2 (27 December 2026) and K. Yang, arXiv:2612.31158v1 (18 December 2026):

| In the text | Wang | Yang |
|---|---|---|
| systems of rank \(r\), \(M_r\), the recursion (Prop. 2.3) | §2.1, (2.1)–(2.3), Prop. 2.1 | Def. 6.1–6.5, Props. 6.7, 6.8 |
| Lemma 3.1, with the same convex function | (3.3) | Lemma 6.13 |
| enrichment by words; variable \(v\) with density \(\beta\), (3.2); Lemma 3.4 | §3.1, (3.1), (3.2) | §6.2, Step 1 (words) |
| functional \(\Phi(1-\eta\sum(h/f)^2)\), Lemma 4.1, the set \(\mathcal B\); stopping at \(s^{-2}\) | §3.2, (3.4) | §6.2, Steps 2, 3 |
| \(\mathcal G\), (4.7), Lemmas 4.2, 4.3, (4.11), parts (a)–(c) of the proof of Prop. 4.7 | Lemma 3.1 and its proof, (3.5)–(3.7) | Prop. 6.11 |
| windows, (5.3) | (4.1)–(4.3), (4.5) | Lemma 6.16 |
| five grids, colours, tree, layers, Lemma 5.2 | (4.4) | Lemma 6.15 |
| Lemma 5.3, uniform as \(C_i\to0\) by translation in \(v\) | (4.6)–(4.8) | Lemma 6.17 |
| Lemma 5.4, with the split \(\frac{vY_A}{vY_A+a_A}\) | (4.9), (4.10) | Lemmas 5.2, 6.18 |
| gain \(\omega^{q-1}\) for a layer | (4.11) | end of §6.6 |
| 6.3, the two truncations | §6, (6.1)–(6.4) | §§6.6, 6.8 |
| 6.4, 6.5: averages along a line, new normal, new labels | §5, (5.1)–(5.4) | Lemma 6.19 |

So, relative to Wang and Yang, only the light-wave hypothesis with its gain is new in item (iv), not the uniformity in the \(C_i\). Item (iii) is new relative to them: Wang's Lemma 3.1 detects *some* wave.
*Corrected text* for lines 877–878 (suggestion): "The systems of rank \(r\), the constants \(M_r\) and the recursion, Lemma 3.1, the enriched waves of 3.5, the functional of Lemma 4.1, Lemmas 4.2 and 4.3 and the compactness argument in the proof of Proposition 4.7, the windows, the tree with five grids and its layers, Lemmas 5.2 to 5.4, the two truncations of 6.3 and the averages of 6.4 and 6.5 are adapted from Z. Wang, *Hexagon* 2612.09439v2, Sections 2 to 6, and from K. Yang, arXiv:2612.31158v1, Sections 5 and 6 (both for exponential sums on tori)." A more detailed list exists in the subsection "Sources of the method, and what is new" of `papers/p344-lossless-subcritical-decoupling-paraboloid.tex` and can be taken over.

**Finding 5 (credits to the earlier texts of the same project; should be corrected before publication).** *Place:* items (ii), (iv), (v). For \(n=3\) the following are in `papers/p344-lossless-decoupling-paraboloid-three-dimensions.tex` (30 December 2026, commit 28a98832): the hitting lemma (`lem:hit`), a power gain for light waves (`lem:light`, gain \(\mathfrak b^{(q-1)/2}\)), a heat flow stretched in one direction combined with the hitting lemma (`prop:two`), the classification of caps by heavy slabs with blocks of scales, the inequality at one point and one time (`lem:tri`), and the remark that the labels lie in a plane and two waves are tight. `NOTE-ALL-DIMENSIONS.md` has special systems for all \(n\) and all ranks in another normal form (2.3, Section 3), light waves for all \(n\) with gain \(\beta^{q-1-\varepsilon'}\) (Proposition 7.1), and the classification with blocks (Section 8).
*Corrected text* for "What is new here" (suggestion): "(i) as in finding 3. (ii) The normal form (S1)–(S3), in which a vector \(\mathbf v\) spans the kernel of \(B\) and is orthogonal to all labels, for all \(n\) and \(r\), and the proof that the recursion preserves it exactly. (iii) The detection of a prescribed wave (Lemmas 4.4, 4.5, Proposition 4.7). (iv) The estimate for light waves in the form of Proposition 5.1: all \(n\), all directions of a ball \(\mathcal D\), gain \(\beta^{q-1}\log^2(2/\beta)\). (v) At the top rank, the flow after the stopping time with a choice of the charged wave that depends on the point (Lemmas 7.8, 7.9), and the count in Lemma 7.10. The hitting lemma, the classification with blocks, the stretched flow and a first form of (iv) are from the paper on \(n=3\)."

**Finding 6 (wording).** *Place:* lines 873–874, "The idea to stop, below the critical exponent, at each point at a scale where the averages of the square function drop". Both papers named there do this *at* the critical exponent \(p=6\) (Guth–Maldague–Wang: the sets \(\Omega_k\); Du, Section 3, "Selecting the squares").
*Corrected text:* "The idea to stop at each point at a scale at which the averages of the square function change is also due to these papers (for the parabola, there at the critical exponent \(p=6\))."

**Finding 7 (cosmetic).** *Place:* line 866, "Proposition 4.7 and Lemma 3.6 are proved by compactness". Lemma 7.5 uses compactness as well (choice of \(c_*\), compact set of pairs \((\mathbf v,B)\)). Add it. For Proposition 4.7 compactness is not necessary (Section 4 of this report).

**Finding 8 (cosmetic).** *Place:* line 869, list of standard facts. Also used: the structure of functions of polynomial growth with spectrum in a linear subspace and weak compactness in \(L^2_{loc}\) (4.7(b)), equivalence of norms on polynomials of bounded degree (4.6), Duhamel's formula (4.2), and the inequalities of Jensen, Minkowski and Schur.

**Finding 9 (cosmetic).** *Place:* line 876, "Section 5 of the first paper". Four papers have been named before. Write "Section 5 of arXiv:math/0505065v5 (Lemma 5.1, Proposition 5.2)".

**Finding 10 (cosmetic).** *Place:* line 878. The text cites an earlier note by an internal file name. Cite the public paper `papers/p344-lossless-subcritical-decoupling-paraboloid.tex` (30 December 2026, commit 4044c33c). Its Theorem B is \(p<\frac{2n}{n-1}+\varepsilon_n\), \(n\ge3\), as the text says. The idea of two measures (mass and energy) on one tree is also from there and should be credited.

### Harmless remarks

**Finding 11 (wording).** Line 23, "They ask whether this is true". Bourgain and Demeter (v3) write: "It is reasonable to hope that in the subcritical regime (3) one may be able to replace \(\delta^{-\epsilon}\) by a constant \(C_{p,n}\) independent of \(\delta\)", and call it "in general an extremely difficult question". The paraphrase is acceptable; a quotation would be better.

**Finding 12 (optional).** In Lemma 2.2(a) the first hypothesis is contained in the second. Lemma 3.5(a) does not need \(m(F)\le1\). The parenthesis after Proposition 4.7 says "for suitable \(n,N,q\)"; an example is \(n=4\), \(N=3\), \(\kappa_0=0\), \(\frac43<q<\frac32\). There the energy at scale \(T\) is of size \(T^{2-3q/2}\), so it is concentrated at \(T\approx1\), where \(f_j\approx(1+\upsilon^2+2T)g(y')\) is not detected.

## 3. Line-by-line check of Sections 1 to 5

### (a) Section 1

* *Tiling.* In one variable the intervals with centres \(\frac\rho2j\), \(|j|\le N'\), \(j\equiv N'\) mod 2, are \(N'+1\) intervals of length \(\rho\) with union \([-\frac\rho2(N'+1),\frac\rho2(N'+1)]\), which is the union of all intervals. As \(\operatorname{supp}\hat f\) is assumed to lie in the union of the \(\theta\), \(f\) is the sum over the subfamily. Nothing has to be said about points near \(|\xi_i|=\frac12\).
* *Reduction to Schwartz functions.* \(f_\theta\in L^p\) with compact spectrum is bounded with all derivatives. The spectrum of \(\varphi(\epsilon\cdot)f_\theta\) satisfies \(|\xi-c|\le\frac12\sqrt{n-1}\,\rho+C\epsilon\le\sqrt n\,\rho\) and \(|\eta-|\xi|^2|\le2\rho^2+C\epsilon\le3\rho^2\). The affine map has determinant 1 and preserves \(\eta-|\xi|^2\). Fatou's lemma finishes.
* *Exponents.* \(\frac{2n}{n-1}<\frac{2(n-1)}{n-2}\iff n(n-2)<(n-1)^2\). (1.1) holds since \(q<\frac{n-1}{n-2}\le\frac r{r-1}\) for \(2\le r\le n-1\).

### (b) Lemma 2.1 and absorption

* *Finiteness.* \((\sum|f_c|)^{p-2}\le(\#\Theta\,m)^{q-1}\) and \(\int(\sum|f_c|)^2\le\#\Theta\,E\), so \(K(\rho)\le(\max\#\Theta)^q\), for all Hilbert spaces and all separated sets at once. So \(K\le C+\frac12K\Rightarrow K\le2C\) is legitimate for each \(\rho\).
* *Interpolation.* If \(|u|\le1_A\), then \(\|a_cP_cu_c\|_\infty\le Ca_c\), so \(m\le C\) and \(E\le C\nu(A)\). This is a restricted strong type estimate at \(p_0\). Together with \(L^2(\nu)\to L^2\) (bounded overlap) real interpolation gives \(L^p(\nu)\to L^p\) with a constant that does not depend on \(\nu\). Finally \(\|u\|_{L^p(\nu)}^p=\sum a_c^{2-p}\|f_c\|_p^p=A^{p-2}\sum\|f_c\|_p^2=A^p\).
* (2.1) is used for \(p_0\), \(2L\), \(2A_0\) with \(\Lambda(n,p_0,2L,2A_0)\), after \(\Theta\) has been split. There is no circle.

### (c) Section 2.2

* (2.2): \(g+g'=B(z+z')+2\gamma\), hence \(w-w'=\frac{z_i-z_i'}{C_i}+2\gamma\cdot(z-z')+(z+z')^TB(z-z')=\frac{z_i-z_i'}{C_i}+(g+g')\cdot(z-z')\).
* The norm is finite: \(|\tilde f(x,v)|\le(\int\|\hat f^\omega\|_1^2d\omega)^{1/2}\le C\kappa^{n/2}\|f\|_2\) for all \(v\). \(v=0\) gives \(\|f\|_\infty\le\|f\|_*\). The multiplier \(e(v_0w/(\varepsilon s^2))\) is a translation in \(v\) and has norm \(\le(1+|v_0|)^n\).
* Lemma 2.2(b): the kernel of \(A(g(D))\) is the image of \(A^\vee\) under \(y\mapsto By\) with a unimodular factor, also for singular \(B\). (c): Parseval for the periodisation. In the general case the Fourier coefficients of \(\varphi^{\omega,a}\) decay rapidly and beat the translations by \(O(|k|/b)\).
* (2.3): \(e(\zeta^\omega\cdot y)f^\omega(T^Ty)\) has its spectrum in \(T\theta^\omega+\zeta^\omega\subset\theta(c_\theta)\). Both sides of (2.1) get the same Jacobian, and \(\|\cdot\|_\infty\le\|\cdot\|_*\).

### (d) Section 2.3

* *Quantifiers.* Tolerances of rank \(n\), then of the ranks \(n-1,\dots,1\); no \(\tau\) enters. Then \(\Lambda=\Lambda_0\), which does not depend on \(\tau\). Then \(\tau_1,\tau_2,\dots\) one after the other: when \(\tau_{r+1}\) is chosen, the factor \(CC_{\tau_1}\cdots C_{\tau_r}\) in front of it is fixed. \(C_\tau\) does not depend on \(\Lambda,L,A_0,\rho\). \(M_r\le K<\infty\) by Hölder and (2.3). If \(\Lambda\rho>1\), then \(\#\Theta\le C_\Lambda\).
* Lemma 2.5(b): with \(z-z'=y+\tau\mathbf v/|\mathbf v|\), \(y\perp\mathbf v\), (2.2) gives \(|\tau|\le\sqrt n\,(|w-w'|+3C_i^{-1}|y|)\), and \(|y|\le b^{-1}|g-g'|\). (c): \(|D\cdot BD'-e_l\cdot Be_l|\le b^{-1}(2\kappa_1+\kappa_1^2)=\frac b8+\frac{b^3}{256}\le\frac b4\) and \(e_l\cdot Be_l\ge\frac b2\). This is where two coefficients \(C_l=1\) are needed.

### (e) Section 3

* **(H1)–(H4), (3.1).** Direct. (H2) uses \(|x+y-z|^2\le2|x-z|^2+2|y|^2\), (H3) Jensen's inequality for \(e^{|x-z|^2/8t}\), (3.1) only \(H>n\).
* **Lemma 3.1.** With \(\delta=\mathsf q-\gamma>0\) the bracket is \(\gamma(1-\gamma)u^2-2\gamma\delta uv+\delta(1-\delta)v^2\ge\frac12\gamma(1-\gamma)u^2-Cv^2\). Then \(\iint\operatorname{Hess}\mathsf G=\int\mathsf G(t_1)-\int\mathsf G(t_2)\le C\int S(t_1)^{\mathsf q}\). True also for \(N=1\) (\(X=Z\)).
* **Lemma 3.2.** For \(\partial_t\mathsf w=-\Delta\mathsf w\), \(\frac d{dt}\int\mathsf w\Psi=\int\mathsf w(\partial_t-\Delta)\Psi\ge-\int\mathsf w\mathsf E\). At a removal the integral drops by at least \(\psi_0\) times the removed mass, so \(\psi_0Q\le\int\Psi(t_*)+\iint\mathsf E\). From \(1=\mathsf w(\tau_l)+\sum_{\tau_m>\tau_l}P_{\tau_m-\tau_l}k_m\): \(\tau_l<\tau_m\) forces \(\rho_l\le\frac12\rho_m\), so \(\tau_m-\tau_l\in[\frac34\tau_m,\tau_m]\) and the kernel is at most \((\frac43)^{n/2}p_{\tau_m}\). Since all balls are disjoint, \(\sum|B_l|\le(1+(\frac43)^{n/2})Q\). The case \(\tau_l=t_*\) is included.
* **Lemma 3.3.** \((\partial_\sigma-\mathcal A)[\mathsf V\mathsf N]=\mathsf N(\partial_\sigma-\mathcal A)\mathsf V+\mathsf V(\partial_\sigma-\mathcal A)\mathsf N-2\nabla\mathsf V\cdot A\nabla\mathsf N\) with \(\mathsf N=1-\eta\sum\varphi^2\). The terms are \(\mathsf N\mathsf V[\sum\mathsf p_jX_j\cdot AX_j-Y\cdot AY]\), \(+2\eta\mathsf V\sum\nabla\varphi\cdot A\nabla\varphi\), and cross terms \(\le C\eta\mathsf V\sum|X_j||\nabla\varphi|\), which are absorbed. \(\eta\) is chosen first, then \(\mu_0\). Zeros of \(v_j(0)\) do no harm: the monotone quantity is used for \(\sigma>0\) only, then Fatou.
* **3.5, Lemma 3.4.** Words of length \(k\): \(n^k(16n)^{-k}=16^{-k}\). \(\int(1+|v|)^{2n}\beta\,dv<\infty\). \(H_\ell=-2C_i\operatorname{Re}\sum_W\int\langle U_{\ell W},U_W\rangle\beta\) and \(J=-C_i\varepsilon\sum_W\int|U_W|^2\beta'\). So \(C_i\) enters only as a factor \(\le1\), and the constant in (4.1) is absolute.
* **Lemma 3.5.** (b): the spectrum of \(\langle f_\theta,f_{\theta'}\rangle\) lies in \(|\zeta|\ge s\operatorname{dist}(\theta,\theta')\), and \(ts^2\ge\vartheta\). Schur's test with the packing bound gives \(C_\vartheta m(F)\).
* **Lemma 3.6** (degenerating directions). In an eigenbasis that converges to \(\mathsf z_1,\dots,\mathsf z_n\), Cauchy–Binet gives \(\det(\iota_j^TA\iota_j)\ge c\prod_{k\in I_j}\lambda_k\). With \(S_k=k-\sum\mathsf p_j'\dim(E_j\cap Z_k)\ge c\) and Abel summation \(\Psi(A)\le c\log\lambda_1+C\). So a maximum exists on \(\{0<A\le1\}\), and variation in the directions \(-Y\), \(Y\ge0\), gives \(\sum\mathsf p_j'Q_j\le A^{-1}\). Then \(|y|_A^2\le(1+\eta)^{-1}\sum\mathsf p_j|\xi_j|_A^2\) for \(\xi_j\in E_j\), \(y=\sum\mathsf p_j\xi_j\): strict positivity, which is stable, and \(\mathcal K\) is compact. The dimensions are fixed on \(\mathcal K\), as the lemma says.

### (f) Section 4

* **4.1.** \(G''(z)=-\Theta_0^{-1}\kappa_0(1+x)^{-\kappa_0-2}[2+(1-\kappa_0)x]\le0\), \(x=z/\Theta_0\). In (4.4), \(\Phi\le\Theta_0^{\kappa_0}\prod f_j^{q/N}\) and \(\Phi\le z\), with \(w\ge\frac qN\ge\gamma\).
* **Lemma 4.1, signs.** \((\partial_t-\Delta)z=z[w\sum|X_j|^2-w^2|\sum X_j|^2]\). \((\partial_t-\Delta)G(z)=G'(z)(\partial_t-\Delta)z-G''(z)|\nabla z|^2\), and the last term is \(\ge0\). (4.6): \((\sum\xi_j)^2\le(1+\epsilon)(N-1)\sum_{j\ne i_0}\xi_j^2+C_\epsilon\xi_{i_0}^2\) and \((N-1)w<1\); for \(N=1\) it is trivial. The good direction \(e_m\) of \(f_m\) serves the coordinate \(m\le N\). Outside \(\mathcal B\) one index serves all coordinates of \(V\). \(\eta\), then \(\mu_0,c_1'\) (depending on \(w\)), then \(C_3\).
* **Integration at infinity and zeros.** \(|\int\Psi\Delta\chi_\varrho|\le C\varrho^{-2}\int\Phi(t)\to0\), as \(\int\Phi(t)\) is bounded by (4.4). The right side is integrable because \(\mathcal E(t_1)<\infty\). \(f_j>0\) for \(t>0\); at \(t_1=0\) Fatou is applied, also where \(u_j=0\).
* **Lemma 4.2.** (a): \(\frac{\sin X}X\le\frac12\) for \(|X|\ge2\). (b): the two cases \(\Phi(4t)>4\Phi(t)\) and \(\Phi(4t)\le4\Phi(t)\). In the second one all \(f_j\) are comparable on the parabolic cube, and the interior estimate gives \(|\Delta f_j|^2\le Ct^{-1}\operatorname{avg}|\nabla f_j|^2\). Duhamel's formula is applied to a bounded function with a bounded right side on \([t,4t]\): \(e_0\) is bounded there because \(\Phi\le Cf_j^\gamma\) and, by (H3), \(t|\nabla\log f_j(t)|^2\le2\log(2^{n/2}f_j(2t)/f_j(t))\). (c): the translation is made at time \(4^\nu t\ge R^2t\).
* **Lemma 4.3.** \(\varrho=\Phi(2^kt)/\Phi(t)\ge A2^k\) and \(D^2\le C'\varrho^{1/2}\), so \(\Phi D^2\le C'\varrho^{-1/2}\Phi(2^kt)\), and the sum over \(k\) converges.
* **Lemma 4.4.** With the averaged factor, all directions of \(V\) are good for the index \(m\), since \(|\nabla k_T|\le T^{-1/2}k_T\). So (ii) of Lemma 3.3 is (4.6) coordinate by coordinate. Only \((N-1)w<1\) is used, not \(Nw\le1\).
* **Lemma 4.5.** Rechecked with all times and all uses of (H2). All times that occur are \(2^at\), \(0\le a\le K_1\). The first scale \(T_2\) in Step 2(b) is what keeps the other functions comparable. In (c), \(\frac12C_*>\frac n2+G_0\) suffices, so \(C_*\) does not depend on \(\zeta\). For times beyond \(w_0^{-2}\) only (H1), (H2) and Lemma 4.2 are used, not (4.1). See also the short version at the end of Section 4 of this report.
* **Lemma 4.6.** \(0\le\mathsf p(2/a)\le1-2+C\mathsf SR^{-2}a^{-2}\) gives \(\mathsf S\ge ca^2R^2\). The sublevel estimate finishes.
* **Proposition 4.7.** (a) Chebyshev with \(\log^4(4R)\) against \(\log^2(4R)\); the sum over \(R=2^\nu\) converges. (b) \(\int\tilde M=\hat M(0)=0\), so the constant 1 disappears. The bounds for \(\mathsf H\) are uniform along the sequence, in which \(\mu,w_0,\Theta_0,t_1\) may vary. \(\mathsf L|_V\) is a polynomial because the spectrum of \(\mathsf L\) lies in \(\{\xi_V=0\}\). (c) gives \(D_\infty\ge D_0>0\), so (d) can choose \(R_0\), then \(H_1\), then the sequence. \(H_1\) is fixed before the contradiction argument.
* **"Bad for all waves" when the charged wave is very small.** The hypothesis \(\sqrt t|\nabla_V\log f_j|\ge\sigma_0D\), the conclusion \(|M_t*u_j|\ge cf_jD\) and (4.8) do not change under \(u_j\to\lambda_ju_j\), if \(\Theta_0\) is changed accordingly, and no constant depends on \(\Theta_0\). So the size of \(f_j\) relative to the other functions plays no role in the proposition. The price is visible in the application: the cost is \(\Phi|M_t*u_j|^2/f_j^2\). It is handled by \(\mathcal Y\) in 6.2 and by Lemma 7.8, not hidden.
* **Uniformity as \(C_i\to0\).** Section 4 does not contain the \(C_i\). They enter only through (4.1), where Lemma 3.4 gives an absolute constant.
* **Corollary 4.8.** On \(\mathcal B\) every \(j\) satisfies the hypothesis with \(\sigma_0=c_1'\). Points with \(D=0\) contribute nothing.

### (g) Section 5

* **Windows.** For given \(\omega\) and \(\mathsf a\) at most \(C\) windows matter, since \(\|B\|\le b^{-1}\); hence (5.3). (5.5): \(D\cdot(g-g')=R\,D\cdot BD'\ge c_{\mathcal D}R\) with \(D'=(z-z')/R\in\mathcal D\).
* **Five grids.** End points of two different grids at one scale have distance \(\ge\frac15\) of the scale. So each of the three conditions fails for at most one \(\iota\) per coordinate, and at least two of the five remain.
* **Lemma 5.2.** \(\mathfrak m(A)=Q_A\tilde{\mathfrak m}(A)\). An ancestor at a scale \(\ge C'R\) cannot have both \(A_{1,\pm}\) in the slab, by (5.6), so the modified ratios sum to at most 1. *No logarithm:* if \(g\in A_-\), all later products are \(\le\frac\omega2\), so this happens at most once per layer. If \(g\in A_+\), the product of the factors \(1-x_A\) without the last one is \(\ge\frac12\), so \(\sum x_A\le\log2+\frac12\). The depth of the tree never enters.
* **Lemma 5.3.** The displayed identity follows from (2.2) with \(g'=g_0\). The factor \(1/C_i\) is absorbed by the translation \(v\to v-\alpha\varepsilon s^2/R^2\) with \(\varepsilon s^2\le R^2\). This is the reason for the variable \(v\), and it gives uniformity as \(C_i\to0\).
* **Lemma 5.4.** \(\hat K_A(\zeta)\ne0\) puts \(g_A\) in a slab of width \(CR\) in the direction \(D=\zeta/R\). So the overlap, weighted with \(\mathfrak m(A)\), is \(\le C\omega^*\). The split with the parameter \(v\) and \(\int_0^\infty\frac{v^{q-2}dv}{v+a}=c_qa^{q-2}\) need exactly \(1<q<2\). \(l_A\in L^1\cap L^\infty\), so Plancherel applies.
* **5.6.** The exponent of \(\mathfrak m(A)\) in (5.7) is \(1-q=-\frac{q-1}{q'}-\frac1{q'}\). In the sum over the layers one logarithm comes from \(\sum\eta_\omega\) and one from the \(O(\log\frac2\beta)\) layers with \(\omega\ge\beta\). The layers \(\omega<\beta\) form a geometric series. The gain is \(\beta^{q-1}\log^2(2/\beta)\), as stated.

### Attempts to break the statements

* Proposition 4.7 without (4.1): false in general (example in finding 12, \(R\to\infty\), small \(\sigma_0\)). The text uses (4.1) exactly there, through Lemma 4.4.
* (4.5) without (4.1): the ratio of the two sides gets large (control in test 7).
* Lemma 4.4 without the averaging \(k_T\): false for \(Nw>1\) (test 6). The averaging is used.
* Lemma 5.3 without the variable \(v\): the constant blows up as \(C_i\to0\) (test 5).
* Lemma 4.1 with \(c_1'\) independent of \(w\): fails near \(w=\frac1{N-1}\) (test 2). The text lets \(c_1'\) depend on \(w\).
* \(N=1\), zeros of the \(u_j\), \(t_1=0\), \(\Theta_0\to0\) or \(\infty\), \(\beta=1\), trees of unbounded depth, singular \(B\): no problem except finding 1.

## 4. Second derivation of Proposition 4.7, without compactness

Notation and hypotheses as in Section 4 of the text; \(d=\dim V\), \(\mu\le\mu_0\). \(C_\zeta\) depends on \(n,N,w,q,C_0,\zeta\) only and grows from line to line. Used from the text: (H1), (H2), Lemmas 4.2, 4.3, 4.5 (in the form of finding 1), 4.6(a) and the sublevel estimate. Not used: weak limits, spectra of limits, sequences of systems.

**Statement.** For \(\zeta,\sigma_0\in(0,1]\) there are \(H_1\), \(c>0\) and a finite list \(\mathcal L\) of functions
\[
\hat M(\xi)=\big(1-\chi(\xi_V/r)\big)\,\chi_n(\xi/\Xi)\,e^{-4\pi^2|\xi|^2}\,e(\xi\cdot\upsilon),\qquad\upsilon\in\mathcal N\subset V\text{ finite},\tag{A}
\]
such that Proposition 4.7 holds. (\(\chi\in C_c^\infty(V)\), \(\chi_n\in C_c^\infty(\mathbf R^n)\) fixed, real, even, equal to 1 near 0 and on the unit ball, respectively.)

**Step 0. Good points.** By Lemma 4.2(c), Chebyshev and Lemma 4.3 (with \(\zeta/4\)), outside a set of \(\Phi D^2\)-measure \(\le\frac\zeta2\mathcal E(t_1/4)\) we have (4.8) and (4.11). Let \((t,x)\) be such a point, \(D=D(t,x)>0\), and let \(j\) be any index with \(\sqrt t|\nabla_V\log f_j(t,x)|\ge\sigma_0D\). Put
\[
u(y)=\frac{u_j(x+\sqrt ty)}{f_j(t,x)},\quad a=P_{1/2}u=\frac{f_j(\frac t2,x+\sqrt t\,\cdot)}{f_j(t,x)},\quad F=P_1u=\frac{f_j(t,x+\sqrt t\,\cdot)}{f_j(t,x)},\quad\mathsf H=\frac{a-1}D,\quad\mathsf L=\frac{F-1}D=P_{1/2}\mathsf H .
\]
All this is invariant under \(u_j\to\lambda u_j\). \(F(0)=1\), \(\mathsf L(0)=0\), \(|\nabla_V\mathsf L(0)|\ge\sigma_0\), \(D^2\le C_\zeta\).

* (0.1) By (H2) and (4.8) \(a(y)\le C_\zeta(1+|y|)^{n+2G_0}\). As \(|z-1|\le C(1+z)\min(1,|\log z|)\), Lemma 4.2(a) and the first average in (4.11) give \(\int_{|y|\le R}\mathsf H^2\le C_\zeta R^{2d_1}\) for \(R\ge1\), \(d_1=\frac32n+2G_0+1\).
* (0.2) Hence \(|\partial^\alpha\mathsf L(y)|\le C_{\zeta,\alpha}(1+|y|)^{d_1}\) for all \(\alpha\).
* (0.3) The second average in (4.11) gives \(\operatorname{avg}_{\upsilon\in V,|\upsilon|\le R}\min(D^{-2},\mathsf L(\upsilon)^2)\le C_\zeta\log^4(4R)\), \(R=1,2,4,\dots\)

**Step 1. If (A) does not see the point, \(\mathsf L|_V\) is close to a polynomial.** Let \(d_0=\lceil d_1\rceil\), \(R\ge1\), \(0<\theta\le1\), \(0<r\le1/R\) and \(\mathsf L_r=\chi(D_V/r)\mathsf L\). For \(|\alpha|=d_0+1\) (derivatives in \(V\)) and \(|\upsilon|\le1/r\)
\[
|\partial^\alpha\mathsf L_r(\upsilon)|\le r^{d_0+1}\int_V|\partial^\alpha\check\chi(\upsilon')|\,|\mathsf L(\upsilon-\upsilon'/r)|\,d\upsilon'\le C_\zeta r^{d_0+1-d_1}\le C_\zeta r .
\]
So \(|\mathsf L_r-\mathsf Q|\le C_\zeta rR^{d_0+1}\) on \(B_V(R)\), where \(\mathsf Q\) is the Taylor polynomial of \(\mathsf L_r|_V\) at 0 of degree \(\le d_0\). For \(\Xi\ge1\) write
\[
\mathsf L-\mathsf L_r=\underbrace{(1-\chi(D_V/r))\chi_n(D/\Xi)\mathsf L}_{=:\mathsf L^\sharp}+(1-\chi(D_V/r))(1-\chi_n(D/\Xi))P_{1/2}\mathsf H .
\]
The symbol of \((1-\chi_n(D/\Xi))P_{1/2}\) lives in \(|\xi|\ge\Xi\) and is at most \(e^{-\Xi^2}e^{-(2\pi^2-1)|\xi|^2}\) there. So by (0.1) the last term is \(\le C_\zeta e^{-\Xi^2}(1+|\upsilon|+\frac1r)^{d_1}\) on \(V\). Moreover \(|\nabla\mathsf L^\sharp(\upsilon)|\le C_\zeta(1+|\upsilon|+\frac1r)^{d_1}\), and since the multiplier of \(\mathsf L^\sharp\) annihilates constants and \(F=P_1u\),
\[
\mathsf L^\sharp(\upsilon)=\frac1D\big[(1-\chi(D_V/r))\chi_n(D/\Xi)P_1u\big](\upsilon)=\frac{M_t*u_j(x)}{f_j(t,x)\,D}\qquad\text{with }M\text{ from (A)}.
\]
Choose \(r\), then \(\Xi\), then a finite net \(\mathcal N\subset B_V(R)\), such that the first error, the last term and the oscillation of \(\mathsf L^\sharp\) between net points are each \(\le\theta/4\). Hence, **if \(|M_t*u_j(x)|<\frac\theta4f_j(t,x)D\) for all \(M\) in this list \(\mathcal L(R,\theta)\), then**
\[
|\mathsf L-\mathsf Q|\le\theta\ \text{ on }B_V(R),\qquad\mathsf Q\text{ a real polynomial on }V\text{ of degree}\le d_0 .\tag{1.a}
\]

**Step 2. The gradient of \(\mathsf Q\).** On \(B_V(1)\) the second derivatives of \(\mathsf L\) and \(\mathsf Q\) are \(\le C_\zeta\). So \(|\nabla(\mathsf L-\mathsf Q)(0)|\le C_\zeta\theta^{1/2}\), and \(|\nabla\mathsf Q(0)|\ge\frac12\sigma_0\) if \(\theta\le\theta_1(\zeta,\sigma_0)\). Also \(|\mathsf Q(0)|\le\theta\).

**Step 3. A lower bound for \(D\).** Let \(c(d_0)\) be the constant of Lemma 4.6(a) and \(R_1=R_1(\zeta,\sigma_0)\) the first power of 2 with \(\frac18c(d_0)\sigma_0^2R_1^2-4>C_\zeta\log^4(4R_1)\), \(C_\zeta\) from (0.3). Suppose (1.a) with \(R\ge R_1\). By Lemma 4.6(a), \(\operatorname{avg}_{B_V(R_1)}(\mathsf Q-\mathsf Q(0))^2\ge\frac14c(d_0)\sigma_0^2R_1^2\), and \((\mathsf Q-\mathsf Q(0))^2\le2\mathsf L^2+8\). So \(\operatorname{avg}_{B_V(R_1)}\mathsf L^2>C_\zeta\log^4(4R_1)\), and by (0.3) \(\mathsf L^2\le D^{-2}\) fails somewhere on the ball. With (0.2), \(D\ge D_0:=C_\zeta^{-1}(1+R_1)^{-d_1}>0\).

**Step 4. Growth.** Let also \(\theta\le\theta_2(\zeta)\), so that \(D\theta\le\frac14\). Suppose (1.a) with \(R\ge R_1\) and put \(\mathsf P=1+D\mathsf Q\). On \(B_V(R)\) we have \(|F-\mathsf P|\le\frac14\), so \(\mathsf P\ge-\frac14\) because \(F>0\). \(\mathsf P(0)\le\frac54\) and \(|\nabla\mathsf P(0)|\ge a:=\frac12\sigma_0D_0\). Let \(e=-\nabla\mathsf P(0)/|\nabla\mathsf P(0)|\), \(\mathsf S=\sup_{B_V(R)}|\mathsf P|\). If \(4/a\le R/2\), Taylor's formula and Markov's inequality give
\[
-\tfrac14\le\mathsf P(\tfrac4ae)\le\tfrac54-4+C(d_0)\mathsf SR^{-2}a^{-2},\qquad\text{so }\mathsf S\ge ca^2R^2 .
\]
By the sublevel estimate \(|\{\upsilon\in B_V(R):|\mathsf P|\le2R\}|\le C(a^2R)^{-1/d_0}|B_V(R)|\le\frac14|B_V(R)|\) for \(R\ge R_0(\zeta,\sigma_0)\). Elsewhere \(\mathsf P\ge2R\). So
\[
\frac{f_j(t,x+\sqrt t\upsilon)}{f_j(t,x)}=F(\upsilon)\ge R\qquad\text{for at least three quarters of the }\upsilon\in B_V(R).\tag{4.a}
\]

**Step 5. Conclusion.** Let \(\theta=\min(\theta_1,\theta_2,1)\), let \(\mathsf C\) be the constant of (4.8) in Step 0, \(H_1\) a power of 2 with \(H_1\ge\max(R_0^2,R_1^2,H_*(\zeta/2N,\mathsf C))\), \(K_1=\lceil C_*\log_2H_1\rceil\), \(R_a=H_1^{1/2}\), \(R_b=2^{(K_1-4)/2}\ge R_a\), \(\mathcal L=\mathcal L(R_a,\theta)\cup\mathcal L(R_b,\theta)\), \(c=\theta/4\). Remove the sets \(\mathcal Z_m\), \(m\le N\), of total measure \(\le\frac\zeta2\mathcal E(t_1/2)\). If at a remaining point with \(w_0^2H_1t\le1\) the function \(j\) were not detected by \(\mathcal L\), then (4.a) would hold for \(R=R_a\) and for \(R=R_b\). This says that \(f_j(t,x+\upsilon)\ge(T/t)^{1/2}f_j(t,x)\) on more than half of \(B_V(\sqrt T)\) for \(T=H_1t\) and for \(T=2^{K_1-4}t\), that is \((t,x)\in\mathcal Z_j\): a contradiction. \(\square\)

*Order of the constants:* \(C_\zeta\); \(d_1,d_0\); \(R_1,D_0,\theta,R_0\); \(H_1,K_1\); \(r,\Xi,\mathcal N\) for the two radii; \(c\). None depends on \(\mu\le\mu_0\), \(w_0\), \(\Theta_0\), \(t_1\), the \(u_j\) or the \(C_i\).

**Lemma 4.5 in short** (the reason why the removed set is small). Let \(T_1=H_1t\), \(H_2=2^{K_1-4}\), \(T''=H_2t\).

1. On \(\mathcal Z_m\) one factor \(f_m(t)\) is \(\le CH_1^{-1/2}k_{T_1}*_Vf_m(t)\). With the averaged factor the product is sub-monotone (Lemma 4.4), so \(\int_B\Phi(t)1_{\mathcal Z}\le CH_1^{-\gamma_1}|B|\varrho_B\) on balls \(B\) of radius \(\sqrt{T_1}\), and \(\varrho_B\approx\Phi(4T_1,x)\) unless \(f_m(\cdot,x)\) grows very fast after \(4T_1\).
2. Near \(x+\Upsilon\), \(f_m(4T_1,\cdot)\ge c\,\mathsf C^{-1}H_1^{-n/2-G_0}H_2^{1/2}f_m(4T_1,x)\), which is large if \(\frac12C_*>\frac n2+G_0\).
3. At time \(T''\), \(f_m(T'',\cdot)\le Cf_m(4T'',x)\) there. So either some \(f_j(\cdot,x)\) changes by a large factor between \(4T_1\) and \(4T''\), or \(f_m(\cdot,y)\) falls by a large factor on a fixed part of the cylinder. In all cases \(\varrho_B\le C\operatorname{avg}_{Q_B}|\mathcal G(T')-\mathcal G(T'')|^2\) for two of the times \(2^at\), \(a\le K_1\).
4. Integration gives \(C\,\mathsf C\,H_1^{-\gamma_1}K_1^4\,\mathcal E(t_1/2)\) with \(K_1\approx C_*\log_2H_1\): a power of \(H_1\) against a power of its logarithm.

## 5. Interface with Sections 6 and 7

I compared every use of Sections 2 to 5 in Sections 6 and 7 with the hypotheses. Nothing is missing in the statements.

| Use | Hypotheses to check | Result |
|---|---|---|
| 6.1 | (W1)–(W4), (S1)–(S3), comparison of \(\Vert\cdot\Vert_*\) with \(\Vert\cdot\Vert_\infty\) for \(\Lambda^2\ge4(L^2+A_0)/\varepsilon\) | satisfied |
| 6.2: Cor. 4.8 with \(N=r\), \(w=q/r\), \(\kappa_0=0\), \(\zeta=\frac12\), \(t_1=0\), \(t_2=s^{-2}\), \(w_0=s^2\), \(j\equiv i\) | \((r-1)w<1\), \(H_1s^2\le1\), \(\mathcal E(0)<\infty\) for the absorption | satisfied; \(N=1\) occurs (finding 1) |
| 6.2, 6.3: Section 5 with \(\beta=1\), \(\Sigma_R=S(t,\cdot)+W_R*u_i\); Lemma 5.4 for subsets \(\mathcal Q\) of pairs; Lemma 5.3, (5.2), (5.3), (5.7), (5.8) | (5.1) from Lemma 2.5(c); \(H\ge n+2G_0+1\); Lemma 5.4 is stated for arbitrary \(\mathcal Q\) | satisfied |
| 7.3: Lemma 3.5, (3.1), (H1) | \(m(F_m)\le1\), \(t\ge\vartheta s^{-2}\) | satisfied |
| 7.4: Lemma 3.3 with \(\tau=T_\lambda\), weights \(w_*\); Lemma 3.6 through Lemma 7.5 | \(s^2\le T_\lambda^{-1/2}\), \((n-1)w_*<1\), fixed dimensions and (3.3) on a compact set | satisfied |
| 7.5: Section 4 in the coordinates \(x_m=Ly_m\) (\(m\ne l\)), \(N=n-1\), \(\frac q{n-1}<w<\frac1{n-2}\) | \(L\mu\le\mu_0\), \(w_0=Ls^2\), \(L^2H_1\kappa^2\le1\), \(q_1\le2\) | satisfied |
| 7.5: Cor. 4.8 at \(t_1=4^{-k}r_+^{-2}\), \(\zeta=\frac14\), \(\mathcal Y=\emptyset\), \(j=m(t,y)\) | measurable \(j\), \(\mathcal E(0)<\infty\) for the iteration | satisfied |
| 7.5: Prop. 5.1, light at scale \(2^kr_+\), \(\beta=\min(1,C2^k\alpha^{-M_{ml}})\) | ball \(\mathcal D\) with (5.1), \(\lambda\le\delta\), \(\Sigma_R\ge W_R*u\) | satisfied |
| 7.5: Lemma 3.2 with \(\Psi\) of Lemma 4.1, \(\mathsf E=C\Phi D^2/t\) | disjoint balls, radii in \(\{2^\nu\rho_0\}\), \(8\rho_\lambda^2\in[t_-,t_*]\), \(\sup_t\int\Psi<\infty\) | satisfied |

## 6. Section 8, sentence by sentence

* *Settled.* Correct as a conditional statement.
* *Exponent \(\frac{2(n-1)}{n-2}\).* Correct. \((r-1)\frac qr<1\iff p<\frac{2r}{r-1}\), and \(r=n-1\) is the worst case. At the top rank \((n-1)-q(n-2)>0\iff q<\frac{n-1}{n-2}\), and \(\frac q{n-1}<w<\frac1{n-2}\) is the same condition.
* *Focusing example.* Recomputed: \(T_\lambda=\alpha^{2c_3/(n-1)}\), \(x_m=c_3\), \(\mathsf c=\frac{n}{n-1}c_3\), \(M_{ml}=\frac{c_3}{n-1}\), \(\mathsf d=(n-1)\mathsf c-nc_3=0\). There is equality in Lemma 7.4 and (7.12). (7.13) becomes \(q-1\ge q(n-1)-n\), that is \(q\le\frac{n-1}{n-2}\). The inequality is true for the example up to the critical exponent.
* *Size of the constant.* Correct with finding 7. \(C(3,p)\to\infty\) as \(p\to4\) is correct: the counterexample of Lai and Xu at \(p=4\) consists of fixed Schwartz functions for each scale, and the norms are continuous in \(p\).
* *Why no scale is lost.* Correct for Sections 4 and 5, see (f) and (g) above.
* *Credits.* See findings 3 to 6, 9, 10.

Literature. I read each source at the cited place.

| Source, version, date | Place | Result |
|---|---|---|
| Bourgain–Demeter, arXiv:1403.5335v3, July 2015 | Introduction, (3), definition of \(\theta\) | correct, finding 11 |
| Guth–Maldague–Wang, arXiv:2009.07953v1, September 2020 | Theorem 1.2 (sup-norm mass, \(L^2\) energy, \(p=6\), power of \(\log R\)); the sets \(\Omega_k\) | correct, finding 6 |
| J. Du, arXiv:2612.14426v1, December 2026 | Theorem 1.2 (weak type at 6), Section 3, Section 5 (operator and measure of Lemma 2.1) | correct, finding 6 |
| Lai–Xu, arXiv:2612.26385v1, 17 December 2026 | Theorem 1.1 | correct |
| Bennett–Carbery–Tao, arXiv:math/0509262v1 | Sections 3, 4 (Propositions 3.1, 4.1); credit to Carlen–Lieb–Loss | correct |
| Bennett–Carbery–Christ–Tao, arXiv:math/0505065v5 | Theorem 8.17; Section 5. With \(Z=V^\perp\), \(E_j=\operatorname{ran}B_j^*\) the condition is \(\sum\mathsf p_j\dim(E_j\cap Z)\le\dim Z\), so (3.3) is its strict form | correct, finding 9 |
| Bennett–Carbery–Christ–Tao, arXiv:math/0505691v1 | Theorem 2.2 | correct |
| Z. Wang, Hexagon 2612.09439v2, 27 December 2026 | Theorem 1.1, Sections 2 to 6 | correct, incomplete: finding 4 |
| K. Yang, arXiv:2612.31158v1, 18 December 2026 | Sections 5, 6 | correct, incomplete: finding 4 |

## 7. Numerical tests

They are consistency checks only. No step of the audit rests on them. The scripts are in `checks-second-proof/audit-a`; their log is `numerics.txt` there.

| Test | Result |
|---|---|
| 1. (2.2), the identities of 3.5, 5.3, 5.4 in exact rational arithmetic, 4000 random data, \(n=3,4,5\) | no failure |
| 1. Lemma 2.5 on random admissible \((\mathbf v,B)\) | (a) holds up to rounding; (b) best constant about 2.1; (c) \(\min D\cdot BD'/(b/4)=1.70\) |
| 2. Lemma 4.1 pointwise, \(n=3\), \(r=2\), enriched exponential sums, 600 systems with 400 points each, 8 pairs \((q,\kappa_0)\) | \((\partial_t-\Delta)\Psi/(\Phi D^2/t)\) outside \(\mathcal B\) is always positive, about \(\frac34w(1-w)\); inside \(\mathcal B\) it becomes negative, so the \(\mathcal B\)-term is necessary; formula confirmed with 60 digits |
| 2c. The same with \(w_0>0\) and the variable \(v\) | (4.1) with \(J\) holds; a finite \(C_3\) suffices |
| 7. (4.5) itself, sums of exponentials times mixtures of Gaussians, \(n=3\), \(r=2\), up to 9 decades of \(t\) | ratio of the two sides \(\le1.57\), no growth; without the \(\mathcal B\)-term up to 5.6; without (4.1) up to 9.1 |
| 3. Tree lemma, random families of cubes, dimension 2 and 3, depth 4 to 32 | \(A_-\) at most once per layer; \(\max\sum x_A=1.115\le\log2+\frac12\); slab mass\(/\omega\le1.9\), no growth with the depth |
| 4. Lemma 4.2(a), Lemma 3.6, Lemma 4.6(b) | consistent |
| 5. Lemma 5.3, 50 digits, \(C_i=1,\dots,10^{-8}\) | with \(v\) no growth as \(C_i\to0\); without \(v\) constants up to \(10^{16}\) |
| 6. Lemma 4.4 in \(\mathbf R^4\), \(N=3\), \(T=10^{-2},\dots,10^8\) | ratio \(\le1.11\); without \(k_T\) growth like \(T^{(Nw-1)/2}\), as predicted |

## 8. What was not checked

* The proofs in Sections 6 and 7, beyond their use of Sections 2 to 5.
* Any statement on openness of the larger range.
* The earlier note of the author on \(n=3\), to which the text refers (now `NOTE-DIMENSION-3.md`). It was not available to me.

I formed my opinion on Sections 1 to 5 before I opened other files of the project, and I read no other report. `NOTE-ALL-DIMENSIONS.md` and the two papers of the project were opened only to check the credits in Section 8; nothing from them was used for the mathematics.
