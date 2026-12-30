*Report of an independent AI agent (Grok Bot using Grok Build) on `NOTE-1-FIRST-PROOF.md`. No human has checked it.*

# Referee report 1: Theorem 5 on Z^d and Theorem 3

**Object.** `NOTE-1-FIRST-PROOF.md` (29 December 2026, 403 lines), sha256 81d19eef9f6805a18896ea9b475450be67518562ce03fb19a7ae11944ae42e30. The checksum was verified before and after the work. Line numbers below refer to this file.

**Part checked.** Section 0; Section 1 without 1.5; Section 4 (Lemma 4.1(i),(ii)); Lemmas 5.1 and 6.1; the first sentence of the proof of Proposition 5.3; identity (6.2) with its proof; all of Section 11, including the changes for \(\mathbb R^d\) and the paragraphs of Section 10 to which they refer; Lemma 7.1; Section 7 from the definition of \(\mathsf T\) on; Section 9; Section 12.

**Not checked.** Sections 2, 3 and 8, Lemma 4.1(iii), Lemmas 5.2 and 5.4, the bound of \(\mathcal E\) on all frequencies, hence Theorem 2, Theorem 4(ii), and the continuity of \(\mathcal B\) in Theorem 1.

**Result.** I assumed that the proof was wrong and went through my part eight times, the last three times after writing this report. I found no error and no gap in it. Every step can be completed from the text by the reader, and the proof uses no external theorem as a black box. The required corrections concern Section 12 (an uncited earlier manuscript, a sentence on openness that is too broad, results on independent lattice coefficients that are missing or only half quoted) and a few words in the statements.

**Verdict: VALID WITH MINOR FIXES** (for the part checked).

---

## 1. Claim as stated

*Setting.* \(d\ge2\), \(\lambda\in(0,1]\), \(a\) a stationary random field of real symmetric matrices on \(\mathbb Z^d\) with \(\lambda I\le a\le I\) and range of dependence \(\rho\): \(a|_A\) and \(a|_B\) are independent if \(\operatorname{dist}(A,B)>\rho\). This contains every i.i.d. field. No smallness of \(1-\lambda\) and no other condition on the law. With \(b=I-a\), \(P=\mathbb E\), \(Q=I-P\) and \(K\) the projection onto gradient fields, \(\mathcal B=I-Pb(I-KQb)^{-1}P\), and \(\mathcal B(p)\) is its symbol. For the solutions of \(\nabla^*(a\nabla u)=\nabla^*f\) it satisfies \(\mathbb E[a\nabla u]=\mathcal B\,\mathbb E\nabla u\).

*Theorem 5.* There are real matrices \(B_\alpha\), \(|\alpha|<2d\), determined by the law of \(a\), with \(|B_\alpha|\le C\), \(\lambda\le B_0=B_0^t\le1\) and
\[ \Big|\mathcal B(p)-\sum_{|\alpha|<2d}B_\alpha\,\xi(p)^\alpha\Big|\le C\,|p|^{2d}\log^{2d+1}\!\big(2+\tfrac1{|p|}\big)\quad\text{for a.e. }p,\qquad C=C(d,\lambda,\rho),\quad \xi_j=e^{ip_j}-1 . \]

*Theorem 3.* For \(\nabla_\varepsilon^*(a(\cdot/\varepsilon)\nabla_\varepsilon u_\varepsilon)=\nabla_\varepsilon^*f\) on \(\varepsilon\mathbb Z^d\), and \(v_1,\dots,v_{2d}\) defined by the constant-coefficient recursion with the \(B_\alpha\),
\[ \Big\|\mathbb E\nabla_\varepsilon u_\varepsilon-\sum_{n=1}^{2d}\varepsilon^{n-1}\nabla_\varepsilon v_n\Big\|_\varepsilon\le C\,\varepsilon^{2d}\log^{2d+1}(2/\varepsilon)\,\|(1-\Delta_\varepsilon)^df\|_\varepsilon,\qquad 0<\varepsilon\le1 . \]

---

## 2. Does it answer the question?

**Side by side.**

| Source | Text | What the claim gives |
|---|---|---|
| Bourgain, arXiv:1705.06174v1, Section 1 | "Let \(\{\sigma_x(\omega);x\in\mathbb Z^d\}\) be i.i.d., \(\mathbb E[\sigma_x]=0\) and assume moreover, \(\lVert\sigma_x\rVert_\infty\le C\)"; \(L_\omega=-\Delta+\delta\nabla^*\sigma\nabla\) (1.2); "\(A=\langle L_\omega^{-1}\rangle^{-1}\)" (1.5) | The same model. \(a=1+\delta\sigma\) with \(\lvert\delta\rvert C<1\), divided by its upper bound, is the case \(\rho=0\), scalar, \(\lambda=(1-\lvert\delta\rvert C)/(1+\lvert\delta\rvert C)\). Every admissible contrast is covered. |
| The same, Theorem | "given \(\varepsilon>0\), there is \(\delta_0>0\) such that for \(\lvert\delta\rvert<\delta_0\), \(A\) has the form \(A=\nabla^*(1+K_1)\nabla\) with \(K_1\) given by a convolution operator with symbol satisfying \(\hat K_1(\xi)=O(\delta\lvert\xi\rvert^{d-\varepsilon})\)" | \(A=\nabla^*\mathcal B\nabla\) with no smallness, and the expansion of \(\mathcal B(p)\) has error \(\lvert p\rvert^{2d}\log^{2d+1}\) instead of \(\lvert p\rvert^{d-\varepsilon}\). |
| Duerinckx–Gloria–Lemm (DGL), arXiv:1903.05247v1, after Theorem 1.2 | "A natural conjecture concerns the same regularity for the symbol \(\hat B\) beyond the small ellipticity ratio regime \(\delta\ll1\) and under general mixing conditions (rather than in the iid case)." | Both extensions are proved: any \(\lambda\), and every finite-range law. |
| DGL, Conjecture 1.3 (Bourgain & Spencer) | "Under suitable mixing conditions on the random coefficient field \(a\), the operator \(B\) defined in Lemma 1.1 can be written as \(B=-\nabla\cdot B_0\nabla\) for some convolution operator \(B_0\) on \(L^2(\mathbb R^d)^d\) such that the Fourier symbol \(\hat B_0\) is of Hölder class \(C^{2d-\eta}\) at the origin for all \(\eta>0\)." | Theorem 5 on \(\mathbb R^d\) gives this for symmetric fields with finite range of dependence, with \(\lvert p\rvert^{2d}\log^{2d+1}\) in place of \(\lvert p\rvert^{2d-\eta}\). |
| DGL, footnote to Proposition 2.1(I) (meaning of "at the origin") | \(\lvert\hat B_0(\xi)-\sum_{\lvert\alpha\rvert\le\ell-1}\frac{\nabla^\alpha\hat B_0(0)}{\alpha!}\xi^\alpha\rvert\le C_\ell\lvert\xi\rvert^{\ell-\eta}\) for all \(\xi\in\mathbb R^d\) | Theorem 5 with \(\ell=2d\) (for \(\lvert p\rvert\ge1\) the estimate is trivial, because the polynomial has degree \(2d-1\)). |
| DGL, Proposition 2.1(II) | \(\lVert\nabla(\mathbb E[u_{\varepsilon,f}]-\bar u^\ell_{\varepsilon,f})\rVert_{L^2}\le\varepsilon^{\ell-\eta}C_\ell\lVert\langle\nabla\rangle^{2\ell-1}f\rVert_{L^2}\) | Theorem 3, and Theorem 4(iii) on \(\mathbb R^d\). The recursion is the same, their \(\bar a^{k}\) being the \(B_\alpha\) with \(\lvert\alpha\rvert=k-1\). |

**Answer: yes, with three remarks on the scope.**

1. For i.i.d. symmetric coefficients on \(\mathbb Z^d\), in particular for Bourgain's scalar model, Theorems 5 and 3 give the conjectured regularity at the origin and the equivalent statement on the homogenized equations at every ellipticity ratio. The words "for a.e. \(p\)" lose nothing here, because a multiplier is only defined almost everywhere and Theorem 3 is an \(L^2\) statement. The scalar symbol \(m(p)=\xi^*\mathcal B(p)\xi\) of Bourgain's \(A\) does not depend on how \(\mathcal B(p)\) is defined on \(\xi(p)^\perp\), and its expansion up to \(O(|p|^{2d+2}\log^{2d+1})\) is also proved.
2. Kim–Lemm (arXiv:1804.10260v1) and Bhagwati–Lemm (arXiv:2612.20372v1) state the conjecture as decay \(\lvert x\rvert^{-3d+\eta}\) of the kernel, that is, as regularity \(C^{2d-\eta}\) on the whole torus. This form needs Theorem 2, which is in the other referee's part. For finite-range laws that are not functions of independent variables it is not claimed, and the text says so (l. 385).
3. Not covered, as the text says: non-symmetric matrices and correlations of infinite range. DGL do not mention symmetry in their assumption (1.1) (but their Lemma 1.1 calls \(B\) self-adjoint, which is true for symmetric \(a\)). For infinite range some restriction on the correlations is needed, by Hu's second paper (hexagon:2612.05313v1).

Bourgain states a theorem and no conjecture. His estimate (1.7), read literally as a size bound, cannot hold: the first term of his series (2.5) is, up to the sign, \(\langle bKP^\perp b\rangle=\delta^2\operatorname{Var}(\sigma)K(0,0)\), a constant matrix with diagonal entries \(\delta^2\operatorname{Var}(\sigma)/d\). So (1.7) must be read modulo a Taylor polynomial at \(0\), as DGL do. The summary of (1.7) in Section 12 should say this (correction 6).

---

## 3. Step-by-step check

**Preliminaries**

1. **Lemma 0 and 1.1 (l. 13, 31–33). OK.** \(KQ\) is an orthogonal projection because \(K\) and \(P\) commute, so \(\mathcal A=Pb^{1/2}(I-b^{1/2}KQb^{1/2})^{-1}b^{1/2}P\ge0\). The lower bound: with \(h=(I-KQb)^{-1}g\) one has \(Ph=g\), \(KQah=0\) and \(\langle g,\mathcal Bg\rangle=\langle h,ah\rangle\ge\lambda\|h\|^2\ge\lambda\|g\|^2\). Translation invariance follows term by term from the Neumann series and the invariance of the law. The formula for \(\widehat{\mathbb E\nabla u}\) is correct.
2. **(1.2), (1.3), the order bound and (1.4) (l. 40–43). OK.** \(D_k[\beta]\le q(I-qT_k)^{-1}\) holds as an operator inequality, so it passes to \(M_k\) and to its symbol, and \(1-\frac{(1-\tau)q}{1-q\tau}=\frac{1-q}{1-q\tau}\ge\lambda\). Symmetry of \(\beta\) is used in \(R_k[\beta]^*=(I-\beta T_k)^{-1}\).
3. **Lemma 1.1 (l. 45–47). OK.** Contour shift with \(|\eta|=A/\sqrt{1+t}\). The integrand is periodic, so the shift is allowed. The time integral is \(2\int_1^\infty s^{-d-1}e^{-|x|/s}ds\le C\langle x\rangle^{-d}\). For the last bound the remaining time is at least \(L_l^2/8\).
4. **1.3(a)–(e) and the regularity of \(T_k,R_k,D_k,M_k\) (l. 49–57). OK.** The constant \(\theta_0(d,\lambda)\) is decreased only finitely often, because the scale enters no constant. In (c) the operator is applied to \(g\in\mathcal H\); this should be said (correction 9), since a weighted norm with a decreasing weight can be finite for other \(g\).
5. **Lemma 1.2 (l. 59–67). OK.** Writing \(\frac{w(x)}{w(y)}e^{s}-1=(e^s-1)+(r^\gamma-1)e^s\), the first part is the one already treated and the factor \(e^s\) in the second is absorbed by \(e^{-A|x-y|/L}\). The near part has row and column sums \(\le C\gamma\). In the far part both sums in the Schur test need exactly \(d>1\). Then \(q(1+\lambda/2)\le1-\lambda/2\), which gives the weighted resolvent bound \(2/\lambda\) for every \(\lambda>0\). This lemma is the only place where a small gain beyond the energy estimate enters, and it holds at every ellipticity ratio.
6. **Corollary 1.3 (l. 69–72). OK.** Uses \(w(z)=1\), \(2\gamma<d\) and monotone convergence in the two truncations. The gain is \(L^{-\gamma}\) over the trivial \(L^{-d/2}\).
7. **Lemma 1.4 (l. 74–80). OK.** Martingale differences and exchangeability; the induction gives constants that depend only on the exponent. Countably many variables with values in different measurable spaces are allowed. This is what Steps 1 and 2 of Section 11 need, where the "variables" are restrictions of \(b\) to blocks.

**Identities**

8. **Lemma 4.1(i),(ii) (l. 141–153). OK.** \(KQ=T-TP+X^2\); \(0\le XDX\le q\) because \(\frac{qs^2}{1-q\tau}\le q\); \(X\mathsf R_0X=QH\); \(\mathsf R=\mathsf R_0+\mathsf R_0\mathsf V\mathsf R_0+\mathsf R_0\mathsf V\mathsf R\mathsf V\mathsf R_0\). With \(PWP=0\) one gets \(\mathcal E=Y^*\mathsf RY\ge0\). Positivity of the remainder is an exact identity and does not depend on any estimate.
9. **Lemma 5.1 (l. 160–166). OK.** \(H_{k,l+1}-H_{k,l}=J_{k,l}^*N_lJ_{k,l+1}\) is correct. The time shift \(\frac{\sigma L_k^2}2+\frac{L_l^2}4\le\frac34L_l^2\) is within the range of Lemma 1.1. The sum \(\sum_{l\ge k}L_l^{-d}e^{-c|x|/L_l}\) gives the stated kernel, and the limit \(l\to\infty\) is dominated convergence. The decay \(|x|^{-d}\) is optimal because the symbol of \(H\) jumps at \(p=0\).
10. **First sentence of the proof of Proposition 5.3 (l. 176). OK.** \(Yg=KQS^{3/4}Z\mathsf a\), \(\|Yg\|\le\|Z\mathsf a\|\).
11. **Lemma 6.1 (l. 186–191), also for finite-range laws (l. 299). OK.** After localisation the relevant sets are at distance \(\ge r/4\ge5(\sqrt d\rho+1)>\rho\). \(H\) itself is not local and need not be: the expectations of the products vanish by independence and centring for any bounded deterministic \(H\). The factor \(e^{\theta(|i-j|+2\sqrt d)}-1\) for the blocks is right (expand both exponentials).
12. **(6.2) (l. 194–197). OK.** \((I+\tilde{\mathcal C}T)(\mathcal A-\tilde{\mathcal A})=\mathcal E(I-T\mathcal A)\) and \((I+\tilde{\mathcal C}T)^{-1}=I-\tilde{\mathcal A}T\). All operators are multipliers, so the identity can be used pointwise in \(p\), as Step 7 does.

**Section 11**

13. **Setting and "What remains valid" (l. 291–299). OK.** Joint independence of any finite number of distant restrictions follows by induction, and this suffices for countable families. The i.i.d.-based medium of Section 0 has range at most \(\max(1,\lceil2\sqrt d\rho\rceil)\). The list of ingredients in the Plan (l. 27) is complete. There is no circularity: \(\theta_0,\gamma\) are fixed in Sections 1 and 5 before \(c_2=\theta_0/8\) is chosen, and Step 3 introduces no new inverse.
14. **Step 1, the corridor argument (l. 306–316). OK.** Consecutive cubes are separated by \(\rho+2>\rho\). A given point lies in the corridors for a fraction \(\le d(\rho+1)/r\) of their positions. Removing the corridors costs \(r^{-1/2}\) after averaging over the position, by Cauchy–Schwarz and the \(\ell^2\) bound of Corollary 1.3. For fixed position the blocks are independent, and the bound \(C(r/L)^\gamma L^{-d/2}\) on a block holds for every \(\beta\), in particular for the resampled field. With \(r=\lceil\sqrt L\,\rceil\) and \(\gamma\le\frac14\) the total is \(L^{-\gamma/2}\). The average over \(\tau\) is an average of random variables with deterministic bounds, so Minkowski applies.
15. **Step 2, (11.3) (l. 318–322). OK.** Classes modulo \(2r+\rho+2\) give distance \(\ge(\rho+1)L_j\). The number of classes costs \((r+1)^{d/2}\). The telescoping sum starts at \(r_0\approx\frac2{\theta_0}\log\frac1\delta\) and converges geometrically. All sums over \(\iota\) converge absolutely because \(\sum G_\iota<\infty\).
16. **Step 3, (11.4)–(11.8) (l. 324–340). OK.** I verified (11.4) and (11.5) by algebra and numerically. \(\mathcal W=(I-M_mN)(I+D_jN)W\) is a product of \(L_j\)-regular operators. Localisation: \(\min(a,b)\le\sqrt{ab}\) for the block norms; the weights fit because \(\frac{3c_2}2=\frac{3\theta_0}{16}<\frac{\theta_0}2\) and \(\frac{c_2}{L_m}-\frac{3c_2}{2L_l}\ge\frac{c_2}{4L_m}\). The constant \(C_3\) in \(G_\iota\) does not depend on the exponent \(p\). \(X_\iota^r\) is a function of \(b|_{V_\iota^r}\), since \(M_m\) is a fixed deterministic operator.
17. **Step 4, starting point and bootstrap (l. 342–346). OK.** (11.9) and (11.10) are correct. With \(\kappa=\frac{d/2}{d/2+\alpha}\) both main terms have the exponent \(F(\alpha)=\frac{2\alpha}{1+2\alpha/d}\). \(F(\alpha)\ge\frac87\alpha\) for \(\alpha\le\frac{3d}8\), and \(F(\frac{3d}8)=\frac{3d}7\). So a number of repetitions that depends only on \((d,\lambda)\) leads from \(\gamma/2\) to \(\frac{3d}8\). The doubling \(p\to2p\) is harmless, because the hypothesis is made for all \(p=2^s\).
18. **Step 5, iteration over scales (l. 348–362). OK.** This was the place I trusted least, because the number of factors \(J_h\) grows with \(l\). The bound (11.13) is uniform: the time intervals of the \(N_h\) are disjoint and contained in \([1,L_l^2]\), so \(\sum_h|N_h(p+i\eta)|\le C\) and the product is at most \(e^C\). \(t_h\ge\frac3{32}L_l^2\). Since \(L_m\ge\frac12L_j^{3/4}\), the \(h\)-th error is \(\le C_p(j+1)^{d/2}L_j^{-d/16}\mathsf N\), summable over the distinct \(j=l_{h-1}\). The final term with \(W_0\) is covered by (11.6) with \(m=0\). For \(l\ge1\) the iteration always reaches \(l_n=0\).
19. **Step 6 (l. 364–368). OK.** \(\|Z\mathsf a\|\le C\mathsf z(4)(\sum_w\|\mathsf a(w)\|_4^2)^{1/2}\) and \(\sum_w\|\mathsf a(w)\|_4^2\le CL^{-d}\|g\|^2\) by (11.11) with \(u=H'\delta_we\). Together \(\mathcal E_k(p)\le CL_k^{-2d}\) for a.e. \(|p|\le1/L_k\). The passage from test functions \(g\) with small frequencies to the symbol is correct, as \(\mathcal E_k\) is a non-negative multiplier.
20. **Step 7 (l. 370–372). OK.** For real \(|p|\le1/L_k\), \(\mathsf D_k=1+\tau_kn^*(\mathcal C_k-\mathcal E_k)n\ge\frac12\) for \(k\ge k_0(d,\lambda,\rho)\). Cauchy's estimate extends \(|\mathsf D_k|\ge\frac14\) to a complex neighbourhood of width \(c_3/L_k\). \(\mathsf f_k\) is holomorphic and bounded on \(U_{k+1}\), and \(r_k=c_4/L_{k+1}\) fits the set on which the proof of Lemma 7.1 works. The exceptional null sets are countably many.
21. **Lemma 7.1 (l. 201–203). OK.** The harmonic measure of the half disc and the maximum principle; the two corners are harmless because \(v\ge0\) and \(|\phi(\pm r)|\le\delta\).
22. **Section 7 from \(\mathsf T\) on (l. 207–211). OK.** The \(i\)-th Taylor remainder is \(\le C|p|^{2d}(i+1)^{2d}\); the sum over \(i<k\) gives \((k+1)^{2d+1}\), and this is where the power of the logarithm comes from. The tail is \(\le C|p|^{2d}(k+1)^{2d-1}\). Change of variables \(p_j=-i\log(1+\xi_j)\), uniqueness, reality of \(B_\alpha\), \(\lambda\le B_0\le1\) and the evenness of \(m(p)\) are correct, also for a.e. \(p\).

**Consequences**

23. **Section 9, Theorem 3 (l. 255–261). OK.** The scaling is right (\(u(x)=\varepsilon^{-1}u_\varepsilon(\varepsilon x)\)). The terms with \(n+|\alpha|=m\) cancel for \(2\le m\le2d\) and are \(O(|p|^{2d}|\hat f^\varepsilon|)\) for \(m>2d\). The comparison with \((1-\Delta_\varepsilon)^d\) and the Poisson summation argument (needs \(t>d/2\)) are correct. Only the expansion for a.e. \(p\) is used. The word "Equivalently" is not right (correction 7).
24. **Changes for \(\mathbb R^d\) (l. 374, with l. 271, 273, 279, 283, 287). OK.** \(b|_V\) is measurable with respect to the completed \(\sigma\)-algebra of \(a(x)\), \(x\in V\) (Fubini). The blocks have distance \(\ge2\rho\) and the corridors have density \(\le2d\rho/r\). \(Y_\tau\) is continuous in \(\tau\) and measurable in \(\omega\), hence jointly measurable. The singular kernel of \(T_k\) is handled by the strong limit of \(T_k^\delta\): the local part cancels in \(vT_kv^{-1}-T_k\). The holomorphic extension 1.3(d) is proved with \(G_R\) and Montel's theorem. No negative power of \(S\) is applied to a random field. The use of \(u=\delta_xe\) in (11.11) is legitimate, because \(u\) enters only through \([u]_{l,\cdot}\) and \(P_tu\), \(t>0\). Invariance under all translations is needed for the Fourier multipliers, and the text assumes it.

**The points named in the task**

| Point | Where it matters | Finding |
|---|---|---|
| Dependence of constants on \((d,\lambda,\rho)\) | all steps | Correct. \(\rho\) enters only through Lemma 6.1, Steps 1 and 2 and \(k_0\). No constant depends on the scale, on the law, or on the number of iterations in Step 5. |
| Interchange of limits | items 1, 6, 9, 15 | Always dominated or monotone convergence, or norm-convergent series. |
| Measurability | items 7, 14, 24 | Trivial on \(\mathbb Z^d\), correctly treated on \(\mathbb R^d\). |
| Use of symmetry | items 1, 2, 8 | Essential in (1.4), \(XDX\le q\) and \(\mathcal E\ge0\). |
| Independence at distance | items 11, 14, 15 | Used only for sets at distance \(>\rho\). |
| Behaviour as \(\lvert p\rvert\to0\) | items 19–22 | \(\mathcal E_k\) is used only for \(\lvert p\rvert\le1/L_k\), \(k\to\infty\). The constants are uniform. |
| "For a.e. \(p\)" | items 19, 20, 22, 23 | Consistent. The approximants are continuous, only \(\mathcal A\) and \(\mathcal E_k\) are defined almost everywhere. |

**Cited results used in the proof.** None as a black box. The proof uses Cauchy's estimates, the maximum principle, Montel's theorem (only on \(\mathbb R^d\)), Schur's test, Young's inequality and Neumann series. The moment inequality of Efron–Stein type is proved (Lemma 1.4). DGL Proposition 2.1 is not used, since Section 9 proves the passage to the homogenized equations directly.

---

## 4. Computations

Numerics are only a check. Scripts and outputs are in `num/`.

### 4.1 Own derivations, by arguments different from those of the text

- **Order of the remainder.** Smoothing at scale \(L\) averages \(L^d\) nearly independent cells, so \(Z\) has kernel of size \(L^{-d}\cdot L^{-d/2}\) on \(|x-y|\lesssim L\). \(Yg\) contains two such centred factors, each with relative size \(L^{-d/2}\), so \(\|Yg\|\sim L^{-d}\|g\|\) and \(\mathcal E\sim L^{-2d}\). This is what Step 6 proves.
- **Exponents of the two-scale recursion.** From \(\mathsf z_l\lesssim(L_m/L_l)^{d/2}\mathsf z_m+\mathsf z_m^2\) the best choice of \(m\) turns \(\alpha\) into \(2\alpha/(1+2\alpha/d)\), with fixed point \(d/2\). So a finite bootstrap reaches every exponent below \(d/2\), which already gives the conjectured order \(\varepsilon^{2d-\eta}\) (with small changes in Step 6). Step 5 is needed only for the sharper logarithmic form. The text has the same exponents.
- **Product bound (11.13) at real \(p\), other proof.** By the order bound, \(1-\nu_hn^*M_{l_h}n\ge\frac{1-q\tau_{l_{h-1}}}{1-q\tau_{l_h}}\). The product over \(h\) telescopes, so the longitudinal factor of \(\Pi_h\) is at most \(1/\lambda\) for any number of scales. The transversal contribution is bounded because \(\sum_h\nu_h\le1\).
- **Constant in Lemma 1.2.** On \(\mathbb R^2\), on the fields \(r^{-1+is}e^{im\theta}(\alpha e_r+\beta e_\theta)\), \(K\) is the projection onto the direction \((s,m)\). Hence \(\|[\log|x|,K]\|=\sup\frac{|m|}{m^2+s^2}=1\). So the weight costs \(C\gamma\) with \(C\) of order one, as the lemma says.
- **The exponent \(2d\) is right, and one logarithm is needed in general.** For \(a=1+\delta\sigma\) the fourth-order term of \(\mathcal A(x)\), \(x\ne0\), contains \(\delta^4\operatorname{Var}(\sigma)^2K(x)K(-x)K(x)\sim|x|^{-3d}\). Its symbol has a part \(|p|^{2d}\log|p|\) with non-zero coefficient (\(d=2\): \(\int(I-2\omega\omega^t)(p\cdot\omega)^4d\omega\ne0\)). Numerical check on the lattice (`fourth_order.py`): \(\sum_{|x|\le R}x_1^4[K(x)K(-x)K(x)]_{11}\) changes by \(-0.0044\) with each doubling of \(R\) between 16 and 128; the prediction is \(-\frac{\log2}{16\pi^2}=-0.00439\). This is a computation of the leading term at small contrast. It agrees with the sharpness of \(|x|^{-3d}\) shown by Bhagwati and Lemm.

### 4.2 Exact tests of the identities (`exact_identities.py`, `orbit_identities.py`)

The whole probability space is enumerated, with my own code for \(d=2\). 33 quantities per case: the equation, \(\mathbb E[a\nabla u]=\mathcal B\,\mathbb E\nabla u\), \(\mathcal B\ge\lambda\), (1.3), the order bound for \(D_k\), \(KQ=T-TP+X^2\), \(0\le XDX\le q\), \(X\mathsf R_0X=QH\), Lemma 4.1(i),(ii), \(\mathcal E\ge0\), (6.2), \(Yg=KQS^{3/4}Z\mathsf a\), the telescoping identity of Lemma 5.1, both halves of (11.4), (11.5), (11.12).

| Probability space | Tori | \(\lambda\) | Scales \(k\) | Cases | Largest error |
|---|---|---|---|---|---|
| i.i.d. scalar, i.i.d. full symmetric matrices, and \(a(x)=g(\omega_x,\omega_{x+e_1})\) | 2×2, 3×2, 2×3 | 0.02, 0.3 | 0, 1, 2 | 18 | \(2.5\cdot10^{-13}\) |
| all translates of one random field (stationary), scalar and full matrices | 6×6, 8×6 | 0.02, 0.3 | 0, 1, 2 | 8 | \(3.9\cdot10^{-13}\) |

In the second family \(\|\mathcal E_0\|\) is up to \(1.3\) and \(\|\mathcal E_1\|\) up to \(4\cdot10^{-3}\), far above the rounding error, so \(\mathcal E=Y^*\mathsf RY\) and (6.2) are really tested.

### 4.3 Weights and products (`weights_and_products.py`)

- \(\|wT_kw^{-1}-T_k\|/\gamma\) for \(d=2\), \(\gamma=0.05\): 0.485, 0.552, 0.620, 0.684 for \(L=4,8,16,32\); for \(\gamma=0.25\): 0.537, 0.620, 0.708, 0.792. The slow growth must stop at a value of order one by the computation in 4.1.
- \(\sup_p|\Pi_h(p)|\) for the worst \(M\) allowed by (1.4): 9.9, 10.0, 10.0, 10.0, 10.0 for \(\lambda=0.1\) and \(l=5,10,20,40,160\) (4 to 16 factors), that is \(1/\lambda\), independent of \(l\). For \(\lambda=0.02\): 49.4 and then 50.0. The values at \(p+i\eta\), \(|\eta|=0.02\lambda/L_l\), are the same.

### 4.4 Scaling of the fluctuations (`mc_scaling.py`, Monte Carlo)

\(d=2\), torus of side \(8L\), 256 samples. "i.i.d." is \(a\in\{\lambda,1\}\) with probability \(\frac12\); "range" is a majority rule on 3×3 windows. The proof says that all columns stay bounded as \(L\) grows.

| Field, \(\lambda\) | \(L\) | \(L^3\max_x\lVert Z(x,0)\rVert_p\), \(p=2,4,8\) | \(\sup_xL^2(1+\lvert x\rvert/L)^2\lvert H'(x)\rvert\) | \(L^4\lVert Yg\rVert^2/\lVert g\rVert^2\) longitudinal | the same, transversal |
|---|---|---|---|---|---|
| i.i.d., 0.1 | 2 | 0.537, 0.665, 0.838 | 1.14 | 0.0039 ± 0.0002 | 0.0016 ± 0.0001 |
| i.i.d., 0.1 | 4 | 0.429, 0.537, 0.670 | 1.32 | 0.0057 ± 0.0003 | 0.0023 ± 0.0001 |
| i.i.d., 0.1 | 8 | 0.381, 0.485, 0.649 | 1.38 | 0.0069 ± 0.0004 | 0.0025 ± 0.0001 |
| i.i.d., 0.1 | 16 | 0.405, 0.539, 0.703 | 1.42 | 0.0060 ± 0.0003 | 0.0024 ± 0.0001 |
| i.i.d., 0.1 | 32 | 0.389, 0.509, 0.656 | 1.44 | 0.0065 ± 0.0004 | 0.0025 ± 0.0001 |
| range, 0.1 | 2 | 0.784, 0.883, 1.014 | 1.06 | 0.0345 ± 0.0016 | 0.0126 ± 0.0004 |
| range, 0.1 | 4 | 0.818, 0.973, 1.143 | 1.36 | 0.1176 ± 0.0083 | 0.0405 ± 0.0018 |
| range, 0.1 | 8 | 0.834, 1.054, 1.456 | 1.36 | 0.1523 ± 0.0095 | 0.0597 ± 0.0024 |
| range, 0.1 | 16 | 0.912, 1.222, 1.635 | 1.44 | 0.1614 ± 0.0092 | 0.0722 ± 0.0030 |
| range, 0.1 | 32 | 0.915, 1.190, 1.526 | 1.46 | 0.1871 ± 0.0118 | 0.0783 ± 0.0035 |
| i.i.d., 0.02 | 2 | 1.483, 2.186, 3.279 | 1.93 | 0.0518 ± 0.0021 | 0.0181 ± 0.0007 |
| i.i.d., 0.02 | 4 | 1.240, 1.580, 2.052 | 2.57 | 0.1489 ± 0.0070 | 0.0506 ± 0.0018 |
| i.i.d., 0.02 | 8 | 1.218, 1.593, 2.256 | 2.68 | 0.2380 ± 0.0110 | 0.0696 ± 0.0024 |
| i.i.d., 0.02 | 16 | 1.293, 1.720, 2.258 | 2.80 | 0.2484 ± 0.0112 | 0.0802 ± 0.0028 |
| i.i.d., 0.02 | 32 | 1.401, 1.826, 2.485 | 2.87 | 0.2673 ± 0.0126 | 0.0898 ± 0.0033 |

The columns level off for each field. From \(L=16\) to \(L=32\) some values still rise, by up to 16 %, which is at most about two standard errors. So the table agrees with the bounds, but it cannot exclude a slow growth.

### 4.5 The authors' scripts

I reran nine of them. `check_identities`, `check_two_scales`, `check_quadratic_form`, `check_iteration`: errors at most \(1.4\cdot10^{-14}\). `check_products`, `check_finite_range`, `check_clusters`, `check_symbol_d1_and_pt`: same output as the shipped files up to rounding. I did not rerun the two regularity simulations, which belong to Section 3.

`check_form_bound` tests (11.11) for a field with finite range of dependence that is not a finite-range function of i.i.d. variables (independent rows of a 1-dependent 4-colouring, \(\lambda=0.05\), \(d=2\)). My run with 200 samples (seed 1) gave the following ratios of the two sides of (11.11) for the pairs \(u/v\). They stay bounded, as the text says.

| \(L\) | point/point | point/wave | wave/wave | tail/wave | tail/tail | block/block | \(L^d\sum_w\lVert\mathsf a(w)\rVert_2^2/\lVert g\rVert^2\) |
|---|---|---|---|---|---|---|---|
| 4 | 0.359 | 0.093 | 0.046 | 0.050 | 0.071 | 0.125 | 0.016 |
| 8 | 0.336 | 0.091 | 0.042 | 0.047 | 0.068 | 0.106 | 0.016 |
| 16 | 0.323 | 0.089 | 0.045 | 0.048 | 0.069 | 0.101 | 0.015 |
| 32 | 0.315 | 0.089 | 0.046 | 0.050 | 0.070 | 0.097 | 0.016 |

---

## 5. Literature and credit

**Sources read.** The TeX of the cited papers, and in addition Gu (arXiv:1601.07958v3), Duerinckx (arXiv:2102.06319v2), Conlon–Spencer (arXiv:1101.4914v1), Conlon–Dabkowski (arXiv:2610.01656v1), Marahrens–Otto (arXiv:1304.4408v2) and Jin's manuscript (see below), at the places cited. Proofs in these papers were not checked, except that I read Hu's 2612.05308v1 completely.

**Credits that are correct.** Lemma 0, (1.4), Lemma 4.1(i),(ii), weights and localisation, the use of the Efron–Stein inequality at scale \(L\) and the dyadic Taylor argument are credited to Hu with the right places (his Lemmas 2.1–2.3, 3.1–3.3, Sections 4 and 5). The new part of the proof in my range is Lemma 1.2 with Corollary 1.3, the corridor argument, (11.3)–(11.5), the iteration over scales and Step 6. I did not find these in the sources above. All version numbers and dates in Section 12 agree with arXiv and Hexagon.

**Missing: an earlier claim of the finite-contrast result in the Gaussian case.** K. Jin, *Bourgain–Spencer accuracy at finite ellipticity contrast*, is a manuscript in the public GitHub repository MColbrook/AIM, [pull request #204](https://github.com/MColbrook/AIM/pull/204) (submitted 27 November 2026, merged 24 December 2026), folder `research/solutions/453-bourgain-spencer-nonperturbative-homogenization/`, `main.tex` with sha256 e2446a8d75b58b9953b5bbac35cb9dcadd4a8c8163cdfa7f6d2fc633dd9edcaa.

- *Statement (Theorem 1).* \(d\ge2\), \(a=a_0(C_0*\xi)\) on \(\mathbb R^d\) with \(\xi\) Gaussian white noise and \(C_0\) smooth with compact support, \(a_0\in C_b^1\) symmetric, \(\lambda I\le a_0\le I\), any \(\lambda>0\): one family of \(2d\) constant tensors with error \(C_{f,\eta}\varepsilon^{2d-\eta}\) for every \(0<\eta<1\). This is the model of Hu's Theorem 1.1, three weeks earlier.
- *Method.* Different from Hu's and from the one here: cell averages, a coarse edge operator, a sparse mask for the exceptional cells, chain estimates. It contains a bound \(C_{\zeta}\langle i-j\rangle^{-3d+\zeta}\) for the kernels of the coarse-grained operators.
- *Status.* The pull request says "an analytic solution claim awaiting independent mathematical review". The review in the repository was made by an AI and says "Solved", "without human peer review or local Lean verification". I read the manuscript but did not referee it.
- *Relation to the claim here.* It does not treat the lattice, i.i.d. coefficients or non-Gaussian media, so it does not anticipate Theorems 1–3 and 5. But it must be cited, and it touches item (5) of "New here".

**Too broad: the sentence on openness (l. 389).** "I found no result for i.i.d. coefficients on \(\mathbb Z^d\) at general ellipticity ratio" is not true as it stands. Known at every ellipticity ratio are, for example:

- Y. Gu, arXiv:1601.07958v3 (3 October 2016), Theorems 1.4 and 1.6: i.i.d. conductances on \(\mathbb Z^d\) with values in \((\delta,1)\) that satisfy a logarithmic Sobolev inequality, equation with a massive term \(\alpha>0\), \(d\ge2n+1\): \(\|u_\varepsilon-u_0-\sum_{k=1}^n\varepsilon^k(u_k+v_k)\|=o(\varepsilon^n)\) in \(L^2(\varepsilon\mathbb Z^d\times\Omega)\), with \(\mathbb Eu_k=0\) and \(v_k\) deterministic. Taking expectations gives \(\mathbb Eu_\varepsilon=u_0+\sum_{k\le n}\varepsilon^kv_k+o(\varepsilon^n)\) for every \(n\le\frac{d-1}2\). So for the lattice model (with these laws) an expansion of the averaged solution at every ellipticity ratio was already proved, to about one quarter of the conjectured order. Not cited in the claim.
- M. Duerinckx, arXiv:2102.06319v2 (1 May 2023), Theorem 2: for Gaussian media on \(\mathbb R^d\) with integrable correlations, half of the conjectured order: \(d\) tensors and error \(O(\varepsilon^{d-\eta})\), in a norm that is \(L^2\) on balls of radius \(\varepsilon\) and \(L^p\), \(p>d/\eta\), at large distances. Section 2.1 adds: "Our analysis is easily repeated mutatis mutandis in the Poisson setting and in the iid discrete setting". So order \(d-\eta\) at every ellipticity ratio is announced there for i.i.d. lattice coefficients, without a written proof. This is the highest order stated for the lattice before the claim. The claim cites the paper for its abstract only and does not mention the remark.
- J. G. Conlon, T. Spencer, arXiv:1101.4914v1 (25 January 2011), Theorem 1.1: independent symmetric matrices on \(\mathbb Z^d\), \(d\ge2\), massive term \(\eta>0\), uniformly in \(\eta\): the difference between the averaged and the homogenized Green's function and its differences of order \(j=1,2\) are bounded by \(C(1+|x|)^{2-d-j-\alpha}\) (\(j=0,1,2\)) with some \(\alpha(d,\Lambda/\lambda)>0\). (Conlon and Dabkowski say that the argument for \(j=2\) needs a positive semigroup, as for diagonal matrices.) Not cited in the claim.
- J. G. Conlon, M. Dabkowski, arXiv:2610.01656v1 (1 October 2026), Theorem 1.1: the case \(j=2\) for all independent symmetric matrices, \(d\ge2\); it "holds for all \(\lambda\), \(0<\lambda\le1\)". Their Lemma 4.3, with Section 5, bounds the kernel of the averaged operator itself: \(|\hat q(x,\eta)|\le C(1+|x|)^{-d-\beta}\) with some \(\beta>0\), uniformly in \(\eta\in(0,1]\). For \(\eta\to0\) this is the object \(\mathcal A(x)\) of Theorem 2. The claim quotes only the abstract.

The first result stops below order \(d/2\), the second below order \(d\), and the other two have a small gain \(\alpha\) or \(\beta\). None of them gives an expansion of order \(2d\) or a kernel bound \(|x|^{-3d+\eta}\), so the claim of novelty survives when the sentence is made precise.

**Search for newer work.** arXiv (about 20 queries by keywords and authors, newest first), Hexagon, Zenodo, GitHub (code, pull requests, repositories) and a web search, last repeated on 29 December 2026 at 21:41 UTC (arXiv again at 22:46 UTC). I found nothing on an expansion of order \(2d\) for independent lattice coefficients at general contrast. The newest related items are Hu's two papers, Bhagwati–Lemm and Jin's manuscript.

**Smaller points.** The first author of arXiv:2612.20372 is Max Bhagwati, not "A.". Kim–Lemm also have Theorem 1.3: \(d\ge2\), the operator \(L_\omega+\mu\) with a mass, bounds uniform in \(\mu>0\), at small contrast. Duerinckx–Lemm–Pagano (arXiv:2406.09909v1, footnote 2, before Theorem 2.5) note that the case \(d=2\) without mass follows by letting \(\mu\to0\). So at small contrast the exponent \(-3d+\eta\) was known for \(d=2\) too, and "including \(d=2\)" in item (1) of "New here" is new only in the sense that no smallness is assumed. Optional: Lemma 1.2 is an \(\ell^2\) bound with power weights of a classical type; Conlon–Dabkowski use a weighted Calderón–Zygmund inequality (their Theorem 5.1) for the same operator.

**Other reports.** I wrote the check, the corrections and the verdict before I looked at any other file on this problem. Afterwards I read the constructor's notes, the two last earlier reports on Section 11, the report `p403-audit-2` (version of 29 December, 22:50 UTC: Theorems 1, 2 and 4 VALID), and the statement and plan of the independent reconstruction `p403-recon`. They contain no objection to my part, and I changed no judgement on the proof because of them. From `p403-audit-2` I took one thing: its first correction led me to the right number of the theorem with a mass in Kim–Lemm (1.3, I had written 1.2) and to the footnote in Duerinckx–Lemm–Pagano; I checked both in the papers. The reconstruction, whose author was given only the statement, reaches the same theorem with another starting point for the iteration (monotonicity of \(D_L\) in \(L\) instead of Lemma 1.2). Its version of 29 December, 22:44 UTC, states the expansion with one logarithm, \(|p|^{2d}\log(2+1/|p|)\), and that this order is attained for i.i.d. scalar fields at small contrast. I did not check these proofs.

---

## 6. Required corrections

None of them touches the proof. Corrections 1–3 are necessary before the text is shown to anyone; the others are small.

1. **Section 12, "Openness check", second sentence (l. 389).** Replace "I searched arXiv (keywords and the listings of 1-29 December 2026) and Hexagon. I found no result for i.i.d. coefficients on \(\mathbb Z^d\) at general ellipticity ratio." by: "I searched arXiv (keywords and the listings of 1-29 December 2026), Hexagon and GitHub. I found no expansion of order \(2d\) for i.i.d. coefficients on \(\mathbb Z^d\) at general ellipticity ratio. Known at every ellipticity ratio are: expansions with error \(o(\varepsilon^n)\), \(n\le\frac{d-1}2\), for i.i.d. conductances with a logarithmic Sobolev inequality (Gu); order \(d-\eta\), which Duerinckx proves for Gaussian media on \(\mathbb R^d\) and announces for the i.i.d. discrete setting; and bounds for the averaged Green function that gain a small power of \(|x|\) (Conlon–Spencer, Conlon–Dabkowski). See below."
2. **Section 12, list of sources, after the first item (l. 390).** Add: "K. Jin, *Bourgain–Spencer accuracy at finite ellipticity contrast*, manuscript, GitHub repository MColbrook/AIM, pull request #204 (27 November 2026, merged 24 December 2026). Theorem 1: \(d\ge2\), \(a=a_0(C_0*\xi)\) on \(\mathbb R^d\) as in Hu's Theorem 1.1, any \(\lambda\): error \(C_{f,\eta}\varepsilon^{2d-\eta}\) for every \(0<\eta<1\), by a different method. It does not treat the lattice or non-Gaussian media. (Statement read, proof not checked; no independent review known.)" In **"New here", item (5) (l. 401)**, replace "which seems to be new also in the Gaussian case" by "for Gaussian media Jin has a bound of order \(-3d+\zeta\), for every \(\zeta>0\), for coarse-grained operators".
3. **Section 12, items on Duerinckx (l. 394) and Conlon–Dabkowski (l. 395).** In the first replace "half of the order (abstract)" by: "Theorem 2: for Gaussian media on \(\mathbb R^d\) with integrable correlations and any \(\lambda\) the expansion with \(d\) tensors has error \(O(\varepsilon^{d-\eta})\) in a mixed norm (half of the order). Section 2.1 says that the analysis carries over to the i.i.d. discrete setting. (Statements read, proofs not checked.)" and add: "Y. Gu, arXiv:1601.07958v3 (3 October 2016), Theorems 1.4 and 1.6: i.i.d. conductances on \(\mathbb Z^d\) with a logarithmic Sobolev inequality, every ellipticity ratio, \(d\ge2n+1\): two-scale expansion with error \(o(\varepsilon^n)\) in \(L^2(\varepsilon\mathbb Z^d\times\Omega)\), hence an expansion of the averaged solution to order \(n\le\frac{d-1}2\). (Statements read, proofs not checked.)" Replace the second by: "J. G. Conlon, T. Spencer, arXiv:1101.4914v1 (25 January 2011), Theorem 1.1, and J. G. Conlon, M. Dabkowski, arXiv:2610.01656v1 (1 October 2026), Theorem 1.1: independent symmetric matrices on \(\mathbb Z^d\), \(d\ge2\), every \(\lambda\in(0,1]\): the difference between the averaged and the homogenized Green's function (with a massive term, uniformly) and its differences of order \(j\le2\) are \(O(|x|^{2-d-j-\alpha})\) with some \(\alpha(d,\lambda)>0\). By Lemma 4.3 and Section 5 of the second paper the kernel of the averaged operator is \(O(|x|^{-d-\beta})\) with some \(\beta>0\). These are not expansions of order \(2d\). (Statements read, proofs not checked.)"
4. **Section 12, item on Bhagwati–Lemm (l. 392).** "A. Bhagwati" → "M. Bhagwati".
5. **Section 12, item on Kim–Lemm (l. 393) and "New here", item (1) (l. 401).** Add to the former: "Theorem 1.3: the same bound for every \(d\ge2\) for \(L_\omega+\mu\), uniformly in \(\mu>0\); Duerinckx, Lemm and Pagano (footnote 2, before Theorem 2.5) note that the case \(d=2\) without mass follows by \(\mu\to0\)." In the latter replace "including \(d=2\)" by "including \(d=2\), without smallness of the contrast".
6. **Section 12, item on Bourgain (l. 393).** Replace "symbol \(1+O(\delta|\xi|^{d-\eta})\)" by "symbol \(1+O(\delta|\xi|^{d-\eta})\), to be read modulo a Taylor polynomial at \(0\), since the symbol at \(0\) is \(1-\delta^2\operatorname{Var}(\sigma)K(0,0)+O(\delta^3)\)".
7. **Theorem 3 (l. 23).** "Equivalently, \(U_\varepsilon=\dots\) solves" → "Moreover, \(U_\varepsilon=\dots\) solves". The bound on \(r_\varepsilon\) concerns only the constant-coefficient recursion. It does not involve \(u_\varepsilon\), so it is not equivalent to the first estimate.
8. **Section 0, Setting (l. 7–9).** Add: "If \(\lambda'\le a\le\Lambda'\), divide by \(\Lambda'\). So Bourgain's \(1+\delta\sigma\) with \(|\delta|\,\|\sigma\|_\infty<1\) is covered with \(\lambda=\frac{1-|\delta|\|\sigma\|_\infty}{1+|\delta|\|\sigma\|_\infty}\)."
9. **1.3(c) (l. 53).** "whenever the right side is finite" → "for \(g\in\mathcal H\), whenever the right side is finite".

---

## 7. Verdict

**VALID WITH MINOR FIXES**, for Theorem 5 on \(\mathbb Z^d\), Theorem 3, and Theorem 5 on \(\mathbb R^d\) with Theorem 4(iii). The proof is complete in my part and I found no mathematical error. The result answers the Bourgain–Spencer conjecture, in the form of DGL (regularity at the origin, equivalently the homogenized equations up to order \(2d\)), for i.i.d. and finite-range symmetric coefficients at every ellipticity ratio. The global kernel form (Theorem 2) was not part of my check.
