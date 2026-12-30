*Report of an independent AI agent (Grok Bot using Grok Build) on `NOTE-1-FIRST-PROOF.md`. No human has checked it.*

# Referee report 2: NOTE-1-FIRST-PROOF.md, Sections 0-8 and 10

Object: `NOTE-1-FIRST-PROOF.md`, sha256 81d19eef9f6805a18896ea9b475450be67518562ce03fb19a7ae11944ae42e30 (the file I read has this hash).
Scope: Theorems 1, 2, 4, that is Sections 0-8 and 10 (and the algebra of Section 9 as far as Theorem 4(iii) needs it). Section 11 and Theorem 3 are the task of another referee; I did not open other referee reports.

## 0. Verdicts

| | Verdict |
|---|---|
| Theorem 1 (expansion of order \(2d\), error \(O(\lvert p\rvert^{2d}\log^{2d+1})\)) | **VALID** |
| Theorem 2 (kernel \(O(\lvert x\rvert^{-3d}\log^{4d+11})\)) | **VALID** |
| Theorem 4 (media on \(\mathbb R^d\)), (i), (ii), (iii) | **VALID** |

I went through every line four times, assuming an error, and found no error and no missing step. No correction is needed for correctness. Section 6 lists five optional changes: one addition to the credits, one sentence on the constant \(\theta_0\), two on measurability on \(\mathbb R^d\), one remark.

Basis of the verdicts: the check by hand (Section 3). The computations (Section 4) only support it. They are in \(d=2\) and on the lattice. The exponent \(-3d\) at strong contrast was not tested directly, because by my estimate the kernel is far below the Monte Carlo noise; only its ingredients were tested.

## 1. The claim as stated

Setting: \(d\ge2\), \(\lambda\in(0,1]\), \(a(x)=\Phi((\omega_{x+j})_{|j|_\infty\le\rho})\) on \(\mathbb Z^d\), \(\omega_j\) i.i.d., \(\lambda\le a=a^t\le1\), no other assumption on the law. \(\mathcal B=I-\mathcal A\), \(\mathcal A=Pb(I-KQb)^{-1}P\), \(b=I-a\), is the averaged operator, \(\mathbb E[a\nabla u]=\mathcal B\,\mathbb E\nabla u\). All constants depend on \((d,\lambda,\rho)\) only.

- **Theorem 1.** \(\mathcal B(p)\) is continuous and \(|\mathcal B(p)-\sum_{|\alpha|<2d}B_\alpha\xi(p)^\alpha|\le C|p|^{2d}\log^{2d+1}(2+1/|p|)\), with real \(B_\alpha\) fixed by the law, \(|B_\alpha|\le C\), \(\lambda\le B_0=B_0^t\le1\). Hence an even expansion of \(m=\xi^*\mathcal B\xi\) up to degree \(2d\) with error \(O(|p|^{2d+2}\log^{2d+1})\).
- **Theorem 2.** \(|\mathcal A(x)|\le C\langle x\rangle^{-3d}\log^{4d+11}(2+|x|)\). Hence \(\mathcal B(\cdot)\in C^{2d-1,1-\eta}(\mathbb T)\) for every \(\eta\in(0,1)\).
- **Theorem 4.** The same on \(\mathbb R^d\) for jointly measurable symmetric \(a\) whose law is invariant under all translations of \(\mathbb R^d\), and such that \(a(x)\) is a.s. a function of \(x\) and the \(\omega_j\) with \(|j-x|\le\rho\): (i) the expansion, (ii) \(\|1_{Q(x)}\mathcal A1_{Q(y)}\|\le C\langle x-y\rangle^{-3d}\log^{4d+11}(2+|x-y|)\), (iii) the homogenized equations with error \(C\varepsilon^{2d}\log^{2d+1}(2/\varepsilon)\|f\|_{H^{2d}}\).

## 2. Independent reconstruction of the key estimates

I asked first what the estimates have to be and where they can come from, and then compared.

- **(R1) Size of the fluctuations.** \(Z_k=S^{1/4}W_kS^{1/4}\) tests \(D_k\) with functions of height \(L^{-d}\) on balls of radius \(L\). One resampled site changes such a form by \(L^{-2d}\), provided \(R_k\) keeps smooth functions of scale \(L\) bounded pointwise. Efron-Stein over \(L^d\) sites gives \((L^dL^{-4d})^{1/2}=L^{-3d/2}\). This is Corollary 3.2(c). The only real input is a quenched pointwise bound for \(R_k\), that is (3.1).
- **(R2) Quenched bound.** Going down from scale \(L_k\) to a random scale \(r_*\) costs one fluctuation per scale. With \(\ell^2\) bounds alone \(|V_l|\sim L^{-d}\), which gives no gain and no summability. A gain of any power \(L^{-\gamma}\) is enough. It must come from a deterministic estimate slightly better than \(\ell^2\), and Lemma 1.2 provides it: \(T_k\) has norm \(1+O(\gamma)\) on \(\ell^2(|x|^{-2\gamma})\). So no Meyers or De Giorgi-Nash input is needed.
- **(R3) Remainder.** \(\mathcal E=Y^*\mathsf RY\) with two fluctuation factors in \(Y\), each \(L^{-d/2}\) on deterministic fields; squared, \(L^{-2d}\). This is Proposition 5.3.
- **(R4) Kernel at distance \(\gg L\log L\).** Clusters of \(W\)'s that are far apart are joined only by \(H\)'s. \(12|34\) (one long link) is removed by \(Q\); \(14|23\) needs the end points close; \(13|24\) remains, with three long links, \((L^{-d})^3\). For five factors: \(L^{-4d}\) times one free sum \(L^d\log^d\). Six factors: \((L^{-3d/2})^2\) by Lemma 5.4. So \(-3d\) is the natural exponent. This is Section 8.

## 3. Step-by-step check

"OK" means that I recomputed the step by hand and found it correct as written.

**Section 0**
1. *Setting, conventions, \(\frac4{\pi^2}|p|^2\le\mu\le|p|^2\).* OK.
2. *Lemma 0.* OK. \(\|KQb\|\le q<1\), so all inverses exist. \(\mathcal A\ge0\) because \(KQ\) is an orthogonal projection. \(\lambda\le\mathcal B\) because \(KQah=0\) gives \(\langle g,\mathcal Bg\rangle=\langle h,ah\rangle\), and \(\|h\|\ge\|g\|\).
3. *"Consequently" parts of Theorems 1 and 2; Theorem 2 implies Theorem 1 with a larger power of the logarithm.* OK.

**Section 1**

4. *(1.2), (1.3), \(\|R_k\|\le1/\lambda\).* OK.
5. *\(0\le D_k[\beta]\le q(I-qT_k)^{-1}\) and (1.4).* OK. \(1-\frac{(1-\tau)q}{1-q\tau}=\frac{1-q}{1-q\tau}\ge\lambda\).
6. *Lemma 1.1.* OK. Contour shift, \(\operatorname{Re}\mu(p+i\eta)\ge\mu(p)-C_A|\eta|^2\). All later time shifts are \(\le\frac34L_l^2\), inside the allowed \(\frac78L_l^2\).
7. *1.3(a)-(e), regularity of \(T_k,R_k,D_k,M_k,W_k,(I+T_kM_k)^{-1}\).* OK. The bounds hold for every realisation \(0\le\beta\le q\), so the uncountable family of weights \(\varphi\) causes no measurability problem.
8. *Lemma 1.2.* OK. For \(D\le a_x/2\) row and column sums are \(\le C\gamma\). For \(D>a_x/2\) the Schur weight \(a_y^{-d/2}\) gives \(a_x^{-d/2}\) in both sums, each of which needs \(d>1\).
9. *Resolvent bound \(2/\lambda\), Corollary 1.3.* OK. \((1-\lambda)(1+\lambda/2)\le1-\lambda/2\); \(\gamma\) depends on \((d,\lambda)\) only.
10. *Lemma 1.4.* OK. (i),(ii): \(\operatorname{Var}(Y_0^h)\le\frac12\sum_j\|\cdot\|^2\) and exchangeability give exactly the display; the absorption is allowed because \(Y\) is bounded. (iii): \(\|F-\mathbb E_nF\|_2^2=\frac12\|F-F^{(n)}\|_2^2\). Infinitely many variables: martingale convergence.
11. *(1.5).* OK.

**Section 2**

12. *(2.1).* OK. \(2/L_j\le1/L_i\) is used once.
13. *Lemma 2.1.* OK. Deterministic pointwise bound for \(R^{(j)}s_y\), weighted \(\ell^2\) bound for \(Rs_x\), \(\theta_0/L_{l+1}=2\theta_2/L_l\). There is no circularity with Section 3.
14. *Lemma 2.2.* OK. (i) the factor \(L^{2d}\) of the union bound is beaten by \(L^{-p\gamma/2}\). (ii) exponents \(\frac32\theta_2,\theta_2,\frac12\theta_2\) recomputed. (iii) \(\Xi_l\) is deterministic.

**Section 3**

15. *Step 1, (3.2).* OK. The bracket equals \(-T_i\Xi_i\) by \(M_{i+1}=M_i+M_iN_iM_{i+1}+\Xi_i\).
16. *Step 2.* OK. Shifts \(\frac12+\frac14=\frac34\); \(P_{2L_l^2}=P_{L_l^2/4}P_{7L_l^2/4}\), \(P_{3L_l^2/2}=P_{L_l^2/4}P_{5L_l^2/4}\); \(\frac54L_l^2=\frac5{16}L_{l+1}^2\) is in the range of (2.1).
17. *Step 3, (3.3), random radius.* OK. The absorption needs \(\max A_i<\infty\), which holds. \(r_*\) does not depend on \(k,g,\sigma\), and all its moments are bounded. The event \(\{\mathcal X_l(z)\le1\}\) controls the operator \(V_l\), hence every \(g\), also random \(g\).
18. *Step 4.* OK. \(L_k^2/32=L_{k-2}^2/2\).
19. *Corollary 3.2(a).* OK. Here (3.1) is really used with a random field \(\mathsf g\).
20. *Corollary 3.2(b),(c).* OK. \(R_k^{(j)}\) has the law of \(R_k\); in (c) the count is \(L^{-4d}L^d\).

**Section 4**

21. *\(KQ=T-TP+X^2\), \(0\le XDX\le q\), \(X\mathsf R_0X=QH\), \(0\le H\le1/\lambda\).* OK.
22. *Lemma 4.1(i),(ii).* OK. Symmetry of \(a\) enters here, through \(\mathsf R\ge1\).
23. *Lemma 4.1(iii).* OK. In \(\mathcal T_5\) the product with two inner \(P\)'s contains \(PWP=0\).

**Section 5**

24. *Lemma 5.1.* OK. \(H_{k,l+1}-H_{k,l}=J_{k,l}^*N_lJ_{k,l+1}\); total shift \(\frac\sigma2L_k^2+\frac14L_l^2\le\frac34L_l^2\).
25. *Lemma 5.2.* OK. (3.1) with \(\sigma=\frac18\); \(g\) is deterministic, so \(R_k^{(j)}g\) and \(R_kg\) have the same law.
26. *Proposition 5.3.* OK. \(Y=KQS^{3/4}Z\mathsf a\); \(Z\) and \(\mathsf a\) are dependent, which Hölder with \(L^4\) handles. (i) loses \(\|\kappa_k\|_{\ell^1}^2\le C\log^2(2L)\), (ii) loses nothing.
27. *Lemma 5.4.* OK. \(Y_3=KQS^{3/4}ZH'QZ\mathsf a\); one logarithm from the convolution of \((1+|\cdot|)^{-d}\) with itself; \(\ell^2\) norm \(L^{-2d+d/2}\).

**Section 6**

28. *(6.1), Lemma 6.1.* OK. In the cubic term the relevant sets are \(\ge r/4\ge5(\sqrt d\rho+1)>2\sqrt d\rho\) apart, which is what independence needs. The block factor \(e^{\theta(|i-j|+2\sqrt d)}-1\) is exact.
29. *Lemma 6.2, (6.2).* OK. \(1+\tau n^*\tilde{\mathcal C}n\ge\frac12\) for \(k\ge k_0(d,\lambda,\rho)\).

**Section 7**

30. *Lemma 7.1, (7.1).* OK. \(v\) is \(0\) on the diameter and \(1\) on the arc; the jumps at \(\pm r\) are handled. \(2r_k\le1/L_{k+1}\), so Proposition 5.3(ii) applies.
31. *Continuity of \(\mathcal B\).* OK. This uses the bound of \(\mathcal E_k\) on all frequencies, 5.3(i).
32. *Dyadic Taylor sum.* OK. Powers \(\log^{2d+1}\) (terms \(i<k\)) and \(\log^{2d-1}\) (terms \(i\ge k\)).
33. *Passage to \(\xi\), uniqueness, reality, \(B_0\), expansion of \(m\).* OK.

**Section 8**

34. *Step 1.* OK. It uses Lemma 6.2 only, so it is not circular.
35. *Step 2.* OK. The conditions on \(A_1\) are exactly those needed: \(d\) (tail), \(40d/\theta_0\) (truncation), \(3d/(40\theta_1)\) (first term), \(A_1\log2>\sqrt d(1+\rho)\) (geometry). \((I-\tilde{\mathcal A}T)^*\delta_0=\chi_0+T(\mathcal A-\tilde{\mathcal A})\delta_0\). Tail \(\|1_{|y|>\ell}\chi_0\|\le CL^{-d}\log^{d+2}\).
36. *Step 3.* OK, \(CL^{-3d}\log^2\).
37. *Step 4, truncation and finite sums.* OK. \(\tilde W\) is neither self-adjoint nor stationary, but the identity of Lemma 4.1(iii) is used before the replacement. Strong convergence and dominated convergence justify the block sums.
38. *Step 4, independence, singletons, chain.* OK. \(\ell+(16\ell+5\sqrt dL)+2\ell\le24\ell<40\ell\).
39. *Step 4, list (8.3).* OK. All 15 and 52 partitions checked. \(12|34\), \(12|345\), \(123|45\) cancel exactly. \(14|23\) and the pairs \(15,23,24,34\) of \(\{1..5\}\) put \(1\) and \(n\) in one component. For \(13|24\), \(13|245\), \(14|235\), \(25|134\), \(35|124\) every subtracted term vanishes.
40. *Step 5.* OK. Balls of radius \(13\ell\) and \(14\ell\), so \(15\ell\) suffices. \(\mathsf W_m\) is replaced by \(W\) only after the expectation has factorised, so independence is not lost; error \(L^{-20d}(C\ell)^{10d}\le CL^{-4d}\). \(\mathsf B_I\le C\log^5\) for \(|I|=2\), and \(\le CL^d\log^{d+6}\) for \(|I|=3\) (one free point). Totals \(L^{-3d}\log^{10}\) and \(L^{-3d}\log^{d+11}\).
41. *Conclusion.* OK. \(L\ge c|x|/\log|x|\) gives \(|x|^{-3d}\log^{4d+11}\), and \(\sum|x|^{2d-\eta}|\mathcal A(x)|<\infty\).

**Section 10**

42. *Measurability and invariance.* OK. What is needed: joint measurability (Fubini), invariance of the law of \(a\), as a random element of \(L^2_{loc}\), under all translations of \(\mathbb R^d\) (expectations become Fourier multipliers), and locality of \(a(x)\) for a.e. \(x\) (then \(1_Vb\) is a.s. a function of the \(\omega_j\) with \(\operatorname{dist}(j,V)\le\rho\); test with \(\varphi\in C_c\)). No action of the translations on \(\Omega\) is assumed; the text avoids it correctly by expanding \(Q=I-P\) in the Neumann series.
43. *Section 1 on \(\mathbb R^d\).* OK. Only differences \(vT_kv^{-1}-T_k\) are estimated through kernels, where \(|v(x)/v(y)-1|\) cancels the singularity. 1.3(d): \(G_R\) is entire and bounded in the strip, it converges at Lebesgue points, and Montel applies.
44. *Section 2 on \(\mathbb R^d\).* OK. The supremum over continuous \(x,y\) comes from \(V_l=P_{L_l^2/8}V_l^\natural P_{L_l^2/8}\).
45. *Section 3 on \(\mathbb R^d\).* OK. \(g_i=P_{3L_i^2/2}g_{i+1}+n_iD_{i+1}S_{i+1}g_{i+1}\) satisfies \(S_ig_i=(I+N_iD_{i+1})S_{i+1}g_{i+1}\); injectivity of \(S_i\) replaces its bounded inverse.
46. *Sections 4-7 on \(\mathbb R^d\), (10.1).* OK, including the vanishing of the odd terms and the trivial range \(|p|>r_{k_0}\).
47. *Section 8 on \(\mathbb R^d\).* OK. \(H(u-v)=\sum_\nu c_\nu\phi_\nu(u)\psi_\nu(v)\) on unit cubes reduces everything to scalar matrix elements, for which the factorisation and Lemma 1.4(iii) hold.
48. *Theorem 4(iii).* OK. I checked the algebra of Section 9 in this setting: \(|\hat G_n|\le C|\varepsilon p|^{n-1}|\hat f|\), the terms with \(2\le n+|\alpha|\le2d\) cancel, and \(|\varepsilon p|>1\) is trivial.
49. *Examples.* OK. Poisson process with i.i.d. marks and white noise with covariant functionals of \(\mathcal N|_{B(x,\rho')}\) satisfy the hypotheses with \(\rho\ge\rho'+\sqrt d\) (the cube boundaries have measure zero; translations act measurably). Hu's Gaussian media are covered for bounded measurable \(a_0\). The checkerboard is rightly excluded.

**Where I expected an error, and why there is none**
- Uniformity in \(k\) of the moments: \(r_*\) does not depend on \(k\), and moment orders are doubled a fixed number of times, never along the scales.
- Dependence of \(H\) on the law through \(M_k\): only (1.4) and the regularity of \(M_k\) are used.
- Constants depending on the law: none; \(\gamma,\theta_0,\theta_1,k_0,A_1,i_*\) depend on \((d,\lambda,\rho)\) only.

## 4. Computations (support only, not proof)

My scripts are in `checks_mine/`, written from scratch: `a_identities` for (a), `b_duality` for (b), `g_duality_allfreq_exact` and `i_bond_fourth_order` for (c), `f_allfreq` for (d), `e_scalings` for (e), `h_sixth_order` for (f), `c_clusters` for (g), `d_fourth_order` for (h). All use \(d=2\).

**(a) Identities, exact enumeration** (torus \(4\times2\), \(a(x)=\Phi(\omega_x,\omega_{x+e_1})\), full symmetric matrices, \(\lambda=0.12\), 256 configurations). Lemma 0, (1.2), (1.3), (1.5), (3.2), the display of Step 2, the \(g_i\) of Section 10, \(X\mathsf R_0X=QH\), Lemma 4.1(i)-(iii), the formulas for \(Y\) and \(Y_3\), the telescoping of Lemma 5.1 and (6.2) hold with errors \(\le1.4\cdot10^{-14}\). \(\mathcal E\) has spectrum in \([2.2\cdot10^{-5},7.3\cdot10^{-3}]\), so it is \(\ge0\). (A first version of the script showed a false mismatch in Step 2, because it inverted heat operators of condition number about \(10^{22}\); with the explicit symbols the error is \(10^{-15}\).)

**(b) Special law with an exact answer.** Independent bonds \(\{\lambda,1\}\) with probability \(\frac12\) on \(\mathbb Z^2\), \(\lambda=0.1\). By duality \(\mathcal B(0)=\sqrt\lambda I\). Measured: \(\mathcal A(0)=0.683745\pm2.5\cdot10^{-5}\), exact \(0.683772\). The remainder of Proposition 5.3(ii), measured as the plain difference \(\mathcal A(0)-M_k(0)-\mathbb E[WHW](0)-\mathbb E[WHWHW](0)\), so that its sign is a real test of Lemma 4.1(ii) (the symbol \(n^*M_kn\) inside \(H\) was fitted in a first run):

| \(L\) | 1 | 2 | 4 | 8 | 16 |
|---|---|---|---|---|---|
| \(L^4\mathcal E_k(0)\) | 0.00282 | 0.00377 | 0.00451 | 0.00477(3) | 0.00483(7) |

It is positive and appears to saturate, consistent with \(L^{-2d}\) without a logarithm.

**(c) Duality at all frequencies.** For this law I derived \(\det\mathcal B(p)=\lambda\) for every \(p\). Exact enumeration confirms it to \(2\cdot10^{-14}\) if the zero mode of the torus is chosen self-dually (with periodic potentials there is a finite-size defect). Monte Carlo gives \(\det\mathcal B(p)/\lambda\) between \(0.998\) and \(1.000\), \(\pm0.003\). The leading fourth-order kernel of this law, \(v^2K_{ij}(x)^3\) up to a constant factor, is traceless for \(x\ne0\), as the identity requires (also checked by enumeration, \(10^{-14}\)).

**(d) Proposition 5.3 at all frequencies**, same law (tori of side 64 and 128, 120 to 240 samples; again a plain difference, with a constant approximate value of \(n^*M_kn\) inside \(H\)). Eigenvalues of \(L^4\mathcal E_k(p)\):

| \(\lvert p\rvert L\) | \(L=1\) | \(L=2\) | \(L=4\) |
|---|---|---|---|
| about 1 | 0.0023, 0.0077 | 0.0031, 0.008(1) | noise 0.006 too large |
| about 2 | 0.0019, 0.0201 | 0.0026, 0.0256(5) | 0.0031, 0.027(2) |
| \(p=(\pi,\pi)\) | 0.0015, 0.0180 | 0.0018, 0.0191(3) | 0.0019, 0.0203(7) |

Bounded in \(L\) up to the corner of the torus, as claimed.

**(e) Scalings of Sections 3 and 5**, \(\lambda=0.1\), \(L=1,\dots,32\), 400 samples, for the bond law and for a non-diagonal medium of range 1 with rank-one directions. \(L^{3d/2}\operatorname{std}Z_k\), the best constant in (3.1) (mean about 0.5, maximum \(\le1.7\)), \(L^d(1+|w|/L)^d\|\mathsf a(w)\|_2\) and \(|x|^d\|R_k(0,x)\|_2\) show no growth in \(L\). (For the non-diagonal medium \(\mathsf a\) was computed with a rough constant in the symbol of \(H\).)

**(f) Lemma 5.4.** \(L^{3d/2}\|Y_3\delta_0e\|\) and \(L^d\|Y\delta_0e\|\):

| \(L\) | 1 | 2 | 4 | 8 | 16 |
|---|---|---|---|---|---|
| bond, \(Y_3\) | 0.024 | 0.028 | 0.036 | 0.035 | 0.036 |
| non-diagonal, \(Y_3\) | 0.021 | 0.028 | 0.034 | 0.033 | 0.033 |
| bond, \(Y\) | 0.072 | 0.077 | 0.088 | 0.087 | 0.088 |
| non-diagonal, \(Y\) | 0.066 | 0.076 | 0.085 | 0.081 | 0.083 |

My first run for the non-diagonal medium showed growth (\(Y_3\): 0.04, 0.08, 0.25, 0.85), which would contradict the lemma. The cause was my script: it used the isotropic value \(0.65\) for \(n^*M_kn\), while this medium has \(M_k(0)\approx\begin{pmatrix}0.716&0.025\\0.025&0.502\end{pmatrix}\). Then \(D-M'\) is not centred, and one predicts growth \(L^{d/2}\) for \(Y\) and \(L^d\) for \(Y_3\). With one fitted parameter this reproduces the faulty \(Y\) values within 4 percent, and with the measured \(M_k(0)\) the growth is gone.

**(g) Clusters, exact rational arithmetic.** All partitions for \(n=4,5\): exactly the list (8.3) survives, and there the summand equals the full expectation.

**(h) Small contrast.** Exact enumeration on three tori with a skewed law: orders 1-3 of the series vanish off the diagonal, order 4 is \(v^2K(x)K(x)^tK(x)\), order 5 is the sum of exactly the four clusters of (8.3). On \(\mathbb Z^2\), \(|x|^6|KK^tK|\to(2\pi)^{-3}\approx0.0040\). So the leading term has size \(|x|^{-3d}\) also for \(d=2\), in agreement with Theorem 2 and, for \(d\ge3\), with Bhagwati-Lemm, Proposition A.1, who prove that this term dominates for small \(\delta\).

**(i) \(d=1\).** \(\mathcal B=1/\mathbb E[a^{-1}]\), so \(\mathcal A\) is a multiple of \(\delta_0\); consistent.

**Authors' scripts.** I re-ran `check_identities`, `check_quadratic_form`, `check_clusters`, `check_products`, `check_symbol_d1_and_pt` and `check_regularity` and reproduced the recorded outputs. `check_finite_range`, `check_iteration`, `check_regularity_large`, `check_two_scales`, `check_form_bound` I only read.

## 5. Literature and credit

- No external theorem is used as a black box in Sections 0-8 and 10. Lemma 0 and Hu's identity are proved in the text; the rest is textbook material (Young, Schur test, maximum principle, Cauchy, Montel, martingale convergence).
- Compared with the TeX sources and stated correctly in Section 12: Hu, hexagon:2612.05308v1 (Theorem 1.1, Lemmas 2.1-2.3 and 3.1-3.3, Sections 4-5) and hexagon:2612.05313v1 (Theorem 1.1); Bhagwati-Lemm, arXiv:2612.20372v1 (Theorem 1.1, Corollary 1.2); Bourgain, arXiv:1705.06174v1; Kim-Lemm, arXiv:1804.10260v1 (Theorem 1.1); Duerinckx-Lemm-Pagano, arXiv:2406.09909v1 (Theorem 3.1, Corollary 3.6); Duerinckx-Gloria-Lemm, arXiv:1903.05247v1 (Conjecture 1.3, Proposition 2.1).
- Hu's counterexample has covariance \(\sim|x|^{-\gamma}\), \(d<\gamma<2d\), so infinite range. It does not contradict the claim.
- The attribution of the scheme to Hu is fair. Compared with his paper, the following parts of my sections are not there: Sections 1-3 (he uses a Gaussian Calderon-Zygmund input), the bound of \(\mathcal E\) on all frequencies (he has \(|p|\le1/L\)), Lemma 4.1(iii), and Section 8. (I compared only with the papers in the folder and made no further novelty search.)
- One omission: at small contrast the case \(d=2\) was known, see correction 1.
- Not checked by me (not used in the proofs): the works quoted there from abstracts, and Marahrens-Otto.

## 6. List of corrections

**Required for correctness: none.** Recommended:

1. *Section 12, "Earlier results at small contrast", after "Theorem 1.1: \(d\ge3\), \(\delta<c_d\eta\), kernel bound \(|x|^{-3d+\eta}\)".* Add: "Theorem 1.3 there gives the same bound for every \(d\ge2\) for the operator with an added mass \(\mu>0\), uniformly in \(\mu\), and Duerinckx, Lemm and Pagano (arXiv:2406.09909v1, footnote before Theorem 2.5) note that the case \(d=2\) follows by letting the mass tend to 0. So at small contrast the exponent \(-3d+\eta\) was known in every dimension \(d\ge2\)." (I read both places in the TeX sources.)
2. *Section 1.3, after the sentence on \(\theta_0\) that ends "with a smaller constant \(\theta_1(d,\lambda,\rho)\))".* Add: "All reductions depend only on the constants of Section 1, so the final value can be fixed before Section 2, where \(\theta_2=\theta_0/4\) is defined." (As written, \(\theta_0\) is still decreased in Lemma 5.1, after its use in Sections 2-3. This is harmless.)
3. *Section 10, Setting, after "(\(\rho\ge1\))".* Add: "As an element of \(L^2_{loc}\), \(a\) is then a.s. a measurable function of \((\omega_j)_j\); \(b^{(j)}\) is this function of the family with \(\omega_j\) resampled."
4. *Section 10, examples, after "to a ball \(B(x,\rho')\)".* Add: "(take \(\rho\ge\rho'+\sqrt d\); if the functional is only defined almost surely, as for Wiener integrals, take a jointly measurable version)".
5. *Optional remark after Theorem 2.* "For \(a=1+\delta\sigma\) the term of order four of the perturbation series of \(\mathcal A\) is \(\delta^4\operatorname{Var}(\sigma)^2K(x)K(x)^tK(x)\), \(x\ne0\), of size \(|x|^{-3d}\) also for \(d=2\); so the exponent cannot be improved term by term."

Note: the last sentences of the Plan in Section 0 (the shortest way to the expansion) depend on Section 11, which I did not check.

## 7. Verdict

- **Theorem 1: VALID.**
- **Theorem 2: VALID.**
- **Theorem 4: VALID** (additions 3 and 4 make the measurability explicit; nothing in the proof changes).
