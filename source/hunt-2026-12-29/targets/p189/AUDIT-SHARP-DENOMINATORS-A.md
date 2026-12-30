*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-SHARP-DENOMINATORS.md` (Section 0 as far as it concerns Theorem A and Corollaries 1 and 2, Sections 1 to 4, and the statements about the linear problem in Section 7). The findings F1 to F6 are taken into account in the published version. F7 asks for no change. Of the three papers named in F8 the first two are now cited. sha256 of the original report: 50d0245ec6ad54735a9b7538daf6e2d1b5aa67960d9d3694091e4c982539bc73.*

# Audit A of `NOTE-SHARP-DENOMINATORS.md`: the linear part

30 December 2026.
Object: `NOTE-SHARP-DENOMINATORS.md` in its first version, 393 lines, 68553 bytes, sha256 b0f6f801848f3d751e7cc9a95720f70f6ecc004174193dd0122ab9cdc8c8d144 (checked).
My part: Section 0 as far as it concerns Theorem A and Corollaries 1 and 2; Sections 1 to 4; Sections 7.1, 7.2, 7.3 on the linear problem.
I have not looked for or read any other report on this text. "l." means the line of the file.

## 1. Result

**All statements and all proofs of my part are correct as they stand.** I verified them by hand, line by line, three times, and tried to break them by exact, high-precision and random tests. I found no gap, no wrong constant, no constant that is used before it is chosen, and no unstated smallness or genericity. No proof in my part uses a companion note; the inputs are textbook facts (Rellich, Bézout, Fubini, Borel–Cantelli).

The only changes I ask for are in the credits of 7.2: the direct predecessor of Theorem A(c) is not named there (F1), and two pointers are missing (F2, F3). The other remarks are optional.

| Item | Verdict |
|---|---|
| (1.1), Lemma 1 with (1.2) and (1.3) | VALID |
| Remark after Lemma 1 (determinant) | VALID |
| Lemma 2 | VALID |
| Lemma 3 | VALID |
| Theorem A(a) | VALID |
| Theorem A(b) | VALID |
| Theorem A(c) | VALID |
| (0.3), (0.4), the bounds for \(\mathcal N(N,m)\) (4.3) | VALID |
| Proposition in 4.4 (the order is optimal) | VALID |
| Corollary 1 | VALID |
| Corollary 2 | VALID |
| Claims of Section 0 on the linear part (power \(\alpha/2\), unbounded example, condition (3.1) of [AW], comparison with [O] and [H], row \(\log\frac1\kappa\) of the table, point masses) | VALID |
| 7.1, linear part (with the remark on \(D\ge2\)) | VALID |
| 7.2, linear part | VALID WITH MINOR FIXES (F1 to F3: additions; no sentence is wrong) |
| 7.3, linear part | VALID |
| **My part as a whole** | **VALID WITH MINOR FIXES** (only the credits in 7.2; the mathematics is VALID without any change) |

## 2. Findings

**F1. Theorem A(c) has a predecessor that 7.2 does not name.** Place: 7.2, "Combinations of eigenvalues" (l. 348), and the entry [DHP] (l. 371). Seriousness: minor (credit).
De Roeck, Huveneers and Prośniak [DHP, Theorem 5] (arXiv:2308.11243v2) treat the square roots \(\nu\) of the eigenvalues of the random Jacobi matrix of a harmonic chain on an interval \(I\subset\mathbb Z\) (constant \(b_x\), i.i.d. potential with a \(C^1\) density of compact support). For a fixed even \(m\) and fixed integers \(0<|\sigma_k|\le m\), the probability that \(|\sum_{k=1}^m\sigma_k\nu_k|\le\epsilon\) for some \(m\) different \(\nu_k\) is at most \(C_m|I|^m\epsilon^{1/(2m(m+1))}\). The proof moves all \(V_x\) by the same number. This is described in [G, 9.3] and [K, 8.2], but 7.2 cites [DHP] only for the nonlinear part, and it sends the reader for "special combinations" to [G, 9.3] and [O, 5.3] without saying that one of them is the case of Theorem A(c). Theorem A(c) is much stronger: the exponent \(\alpha/2\) for all \(m\), an explicit dependence on \(m\) and \(N\), no density.
Suggested text, after the sentence on [LPPS]: *"For the square roots of the eigenvalues, a bound of this kind was proved by De Roeck, Huveneers and Prośniak [DHP, Theorem 5]: for a fixed number \(m\) of eigenvalues of an interval \(I\) and smooth densities with compact support, with the probability \(C_m|I|^m\epsilon^{1/(2m(m+1))}\); see [K, Section 8.2]."* Add "Theorem 5" to the entry [DHP].

**F2. [FKS1] did more than raise the question, and [FKS2] names as open the question that (0.3) answers.** Place: l. 348, also l. 45. Seriousness: minor (credit).
[FKS1, (10), Corollary 3, Proposition 4, Theorem 7] (arXiv:0809.0121v1) already uses the derivative \(\sum_kc_k|\psi_k(j)|^2\) of an integer combination of a fixed number of eigenvalues, at a site \(j\) where one eigenfunction dominates; the lower bound there is exponentially small in the distance. [O, 5.3] says this, the present text does not. Conjecture 3 of [FKS2] (arXiv:0901.4951v2) is that the joint density of \(R\) eigenvalues is bounded by a number proportional to \(R!\). It is derived there from [AW, Theorem 3.1] under the assumption of distinct profiles, and the authors write that it "is not known how to prove that for the Anderson model the profiles of the wave functions" are distinct "and how to quantify this". For Jacobi matrices (0.3) does this: with [AW, Theorem 3.1] it gives, on the event (0.3) and for bounded densities, the bound \(R!\,(N^{C+1}\varrho_\infty)^R\), a weak form of the conjecture. One sentence on this would make the interest of (0.3) clearer. [FKS2] is cited in [G], not here.

**F3. Two eigenvalues.** Place: end of the same paragraph. Seriousness: minor (pointer).
For \(k=e_i-e_j\) and Hölder continuous laws, bounds were known, for example Bourgain, arXiv:1308.4905v1, Corollary 2. They are credited in [H, Section 6.2]. The last sentence should read: *"Further results for special combinations are described in [G, Section 9.3], [O, Section 5.3], [H, Section 6.2] (two eigenvalues) and [K, Section 8.2] (square roots)."*

**F4. Random \(b_x\)** (optional addition). Place: after Theorem A or Corollary 2, l. 63.
No constant depends on a lower bound for \(|b_x|\). So, by conditioning, Theorem A, (0.3), (0.4) and Corollary 2 hold also for random \(b_x\) that are independent of \((V_x)\), with \(0<|b_x|\le b_*\) almost surely. This is worth a sentence, because in the class of [DHH, Section 1] the couplings are random (uniform on \([0,1]\)). Its free-fermion members (isotropic XY coupling between neighbours, no terms of longer range) are covered after this conditioning, and for them one gets [DHH, Assumption 1] with \(\nu=\frac12\), for every interval \(J\).

**F5. Optimality of \(\alpha/2\)** (optional clarification). Place: l. 31.
The sentence is correct, and it is about \(N=2\), \(e_0=2|b_1|\). Nothing is shown for \(e_0=0\), which is the case used in (0.4) and Corollary 2. There my tests for bounded densities look linear in \(s\). A reader may take \(\beta=\alpha/2\) in Corollary 2 for optimal. Suggested addition: *"For \(e_0=0\), the case of (0.4) and Corollary 2, I do not know whether the power \(\alpha/2\) is optimal."*

**F6. Two places where one more half-sentence helps** (optional).
(i) 4.5: the exponent \(10m\) comes from \(N^{10}+N\mathcal N(N,m)^3\le2(N+m)^{10m}\), that is, from \(\mathcal N\le(N+m)^{2m}\) in 4.3. Say so.
(ii) 4.2: measurability is not mentioned. The event in case (2) is relatively closed in the open set \(\{J>0\}\), so Fubini's theorem applies as in 4.1.

**F7. Nuances, no change needed.** In [CGGZ, Section 4] the equivalence is only implicit. [Kl] has periodic boundary conditions. \(C_a\) in the sentence on [Ros] depends also on the coupling constant. \(n^3\) in Lemma 2 is correct but not sharp (\(3n^2\) is enough, see 4.2 below).

**F8. Further literature that could be cited** (optional; I read it at the places named).
C. Shirley, *Decorrelation estimates for random discrete Schrödinger operators in dimension one and applications to spectral statistics*, arXiv:1311.6036v1 (23 November 2013), Lemma 4.7: Klopp's Lemma 2.4 carried over to random Jacobi matrices.
J. Z. Imbrie, R. Mavi, *Level spacing for non-monotone Anderson models*, arXiv:1506.06692v3 (3 February 2016), Theorem 1.3: for a one-particle model at weak hopping \(\gamma\), motivated by limited level attraction, two levels have a distance below \(\delta\) with probability at most \(|\Lambda|\exp(-b|\log\gamma|^{3/4}|\log\delta|^{1/4})\).
B. T. McDonough, M. Lemm, A. Lucas, *Non-perturbatively slow spread of quantum correlations in non-resonant systems*, arXiv:2510.11831v1 (13 October 2025), Proposition D.9: without hopping, for independent Gaussian fields, the levels of \(\mathcal V\) spins are separated by about \(3^{-(1+\delta')\mathcal V}\). This is the elementary case of Corollary 2.

## 3. Groups of questions that were examined in detail

**(a) Section 1.** \((JX-XJ)(x,y)=(V_x-V_y)X(x,y)+b_xX(x+1,y)+b_{x-1}X(x-1,y)-b_yX(x,y+1)-b_{y-1}X(x,y-1)\). For \(x>y\) the only neighbours outside \(\Pi\) are points with an index \(0\) or \(N+1\) (no contribution, as \(b_0=b_N=0\)) and, for \(x=y+1\), the diagonal points \((y,y)\) and \((y+1,y+1)\). They give \(0=(\mathcal LY)(y+1,y)+b_y\mathsf a(y)-b_y\mathsf a(y+1)\), which is (1.2). Symmetry: both entries between \((x,y)\) and \((x+1,y)\) are \(b_x\), both between \((x,y)\) and \((x,y+1)\) are \(-b_y\). (1.3): \(2|Y|_2^2\le8Nb_*^2\|\mathcal L^{-1}\|^2\max\mathsf a^2\) and \(\sqrt{1+8t^2}\le1+3t\). Determinant: both bases are orthonormal for the Hilbert–Schmidt product, so the two determinants agree up to the sign; \(\mathcal L\) is invertible if and only if the Jacobian is not 0, because \(E_i\ne E_j\).

**(b) Lemma 2.** \(\vartheta'\) exists because only finitely many slopes are excluded. A component has length at most \(2s/\vartheta'\le4s/\vartheta\). At most one component begins at the left end of \(I_0\); every other left end point belongs to \(M_j\). Single points are counted and have measure 0. The count is made for each \(j\) separately, so branches that coincide or cross, and a polynomial \(Q\) with multiple factors, do no harm. The factors are monic in \(\lambda\), so an affine or constant branch gives a linear factor. \(\deg\mathsf G\le d-1\), so Bézout gives at most \(d(d-1)\le n^2\) common zeros in \(\mathbb C^2\). \(\mathsf G=0\) means \(q=h(\lambda-\vartheta'v)\), hence affine, which is excluded by the choice of \(\vartheta'\). \(1+2n+2n^2\le5n^2\). For singular laws only (0.2) is used, for intervals and points. **\(n^3\) is right.**

**(c) Section 3.** (3.1) uses \(x_1-x_2\ge1\) on \(\Pi\). (3.2) is correct at crossings, since the term \((\lambda_j-\lambda_i)\langle Y_i,Y_j'\rangle\) vanishes there. \(\langle Y,\mathsf W_xY\rangle=\sum_j\alpha_j^2\lambda_j'(V_x)\) over the eigenspace, so \(|\lambda_j'|\ge N^{-2}\) for one of these \(j\). \(5n^3\le\frac58N^6\). The set in the bracket is closed (compactness of the unit sphere), so Fubini applies. The point \(x\) depends on \(V\), and this is repaired by the sum over \(x\). Independence is used only for one \(V_x\) against the others. For \(N=2\) there is one point and \(\mathcal L=V_2-V_1\). For \(\vartheta>\frac12N^{-1/2}\), also \(\vartheta\ge1\), the bound is at least 1. The last step gives \(24b_*C_1N^{19/2}\vartheta^\alpha\).

**(d) Section 4.** 4.1: the coefficients of \(Q\) are polynomials in the coefficients of \(\det(\lambda-J(v))\); the coefficient of \(\lambda^{n-j}\) is \(O((1+|v|)^j)\), so its degree is at most \(j\); coinciding \(g_k\) are allowed. The two cases and \(\sum|\mathcal O|^3\le|\mathcal Z|^3\) are correct. 4.2: \(I_0\) is empty or \((v_0,\infty)\); a polynomial in the \(X_i\) that is invariant under permutations and changes of signs is a symmetric polynomial in the \(X_i^2=E_i\); a polynomial in \(v\) that is \(O(v^{j/2})\) for \(v\to+\infty\) has degree at most \(j/2\); \(|c|_2\ge\frac12B_1^{-1/2}\); \((2B_1^{1/2})^\alpha\le2B_1^{1/2}\). 4.3: \(C\) depends only on \(A,\alpha,C_1,b_*\) (and on \(B_1\) for the square roots), the sum over \(m\) is bounded as claimed, and \(N\log(2m)\le2m\log N\) for \(m>N\) is correct. 4.4: \((N-3)h^2-3h-1\ge0\) for \(N\ge7\), \(3j\ge\mu\) and \(\mathcal N\le w_h^6\) are correct; \(\mathcal N(N,m)\) is increasing in \(m\). 4.5: correct, also for unbounded \(V\); (4.1) holds for all \(m\) and \(e_0\in\mathbb Q\) at the same time because these are countable. 4.6: \(N^{10}+N27^N\le100^N\), and \(C_2100^Ne^{-C\alpha N/2}=C_2^{1-N}e^{-N(6-\log100)}\le e^{-N}\).

**(e) Section 0.** *Power \(\alpha/2\):* \(\sqrt{d^2+4b_1^2}-2|b_1|\le s\) if \(d^2\le4|b_1|s\), and for a law with \(\varrho([v-r,v+r])\ge cr^\alpha\) on its support the probability is at least \(c's^{\alpha/2}\). *Unbounded example:* \(E_i\in[(4N)^i-2,(4N)^i+3]\). If \(j\) is the largest index with \(k_j\ne0\), then \(|\sum_ik_iE_i|\ge(4N)^{j-1}(3N+1)-3N+1\ge1\) for \(j\ge2\), and \(\ge4N-2\) for \(j=1\). *(3.1) of [AW]:* (0.3) gives \(\sigma_{\min}(\mathsf A)\ge N^{-C}\), and the sum of the squared minors over ordered \(n\)-tuples is \(n!\det(\mathsf A^T\mathsf A)\); correct. *Point masses:* if all \(V_x\) are equal, then \(\varphi_{N+1-i}^2=\varphi_i^2\) for all \(b\), so (a) fails for small \(\vartheta\).

**7.1, \(D\ge2\).** The entry between \(\{x,y\}\) and \(\{x',y\}\) is \(\sigma(x,y)\) in one direction and \(\sigma(x',y)\) in the other, where \(\sigma=\pm1\) says whether this is the chosen order. So symmetry needs \(\sigma(x,y)=\sigma(x',y)\) for all moves that avoid the diagonal, and already in a box of \(2\times2\) points two particles can be exchanged by such moves. Correct.

## 4. Second derivation of the most critical step

I regard the estimate for the eigenvalues of \(\mathcal L\) near 0 (Lemma 3 with the count in Lemma 2) as the critical step: the potential \(V_x-V_y\) is not monotone, and the laws may be singular.

**4.1 Lemma 3 for densities of bounded variation, without branches and without Lemma 2.** *Let \(V_x\) have densities \(\varrho_x\) with finite total variation. Then \(\mathbb P(\operatorname{dist}(0,\operatorname{spec}\mathcal L)\le s)\le|\Pi|\,s\sum_xx\operatorname{Var}(\varrho_x)\).*
Let \(w=(1,2,\dots,N)\). Then \(\mathcal L(V+\tau w)=\mathcal L(V)+\tau\mathsf D\) with \(\mathsf D=x_1-x_2\ge1\), so the ordered eigenvalues satisfy \(\lambda_j(V+\tau w)\ge\lambda_j(V)+\tau\) for \(\tau>0\). Let \(\chi(t)=\max(-s,\min(s,t))\). The difference \(\chi(\lambda_j(V+\tau w))-\chi(\lambda_j(V))\) is never negative, and it is at least \(\tau\) if \(-s\le\lambda_j(V)\le s-\tau\). With \(\varrho=\prod\varrho_x\),

\[ \tau\,\mathbb P(-s\le\lambda_j\le s-\tau)\le\int\chi(\lambda_j(V))\,[\varrho(V-\tau w)-\varrho(V)]\,dV\le s\,\tau\sum_xx\operatorname{Var}(\varrho_x). \]

Let \(\tau\to0\) and sum over \(j\). (That \(\lambda_j=s\) has probability 0 follows from the same bound for small intervals around \(s\).) For uniform laws on intervals of length 1 this is \(\frac12N^2(N^2-1)s\). This is the method of [Ves, Lemma 7] with the weights \(x\).

**4.2 Hölder continuous laws: Lemma 2 with a resultant, for all branches at once.** *Under the hypotheses of Lemma 2 the measure is at most \(3n^2C_1(4s/\vartheta)^\alpha\).*
\(Q\) is monic of degree \(n\) in \(\lambda\) and has total degree \(n\), so every irreducible monic factor \(q\) has \(\deg_\lambda q\) equal to its total degree \(d\). By analyticity \(q=\prod_{i=1}^d(\lambda-h_i(v))\) on \(I_0\), with \(d\) different functions \(h_i\) among the \(g_j\), and every \(g_j\) occurs in this way. If \(d=1\), the branch is affine and has at most one component (none if it is constant). Let \(d\ge2\); then no \(h_i\) is affine.
(i) \(q(v,\pm s)=\prod_i(\pm s-h_i(v))\) is a polynomial of degree at most \(d\) and not zero, so there are at most \(2d\) pairs \((i,v)\) with \(h_i(v)=\pm s\).
(ii) Let \(\mathsf G=\partial_vq+\vartheta'\partial_\lambda q\) and \(R(v)=\operatorname{Res}_\lambda(q,\mathsf G)=\prod_i\mathsf G(v,h_i(v))\). Since the roots of \(q(v,\cdot)\) are \(O(1+|v|)\) for complex \(v\), \(\deg R\le d(d-1)\). From \(q(v,h_i(v))=0\) we get \(\mathsf G(v,h_i)=(\vartheta'-h_i')\,\partial_\lambda q(v,h_i)\), so \(R=\pm\operatorname{disc}_\lambda(q)\prod_i(\vartheta'-h_i')\). This is not identically zero, because \(q\) is irreducible and no \(h_i\) is affine. For every pair \((i,v)\) with \(h_i'(v)=\vartheta'\), also at a crossing, the \(i\)-th factor of \(R\) vanishes at \(v\). So there are at most \(d(d-1)\) such pairs, and the same number for \(-\vartheta'\).
With at most \(d\) components that begin at the left end of \(I_0\), the branches of \(q\) have at most \(d+2d+2d(d-1)\le3d^2\) components together. Equal factors have equal branches and are counted once. The sum over the different factors is at most \(3n^2\).
This confirms Lemma 2, and it shows directly that multiplicities and crossings are harmless.

**4.3 Corollary 2 and the last form of (0.4) without orbits.** On the tensor square of the Fock space, \(\mathbf H(v)\otimes1-1\otimes\mathbf H(v)\) is a real symmetric matrix of size \(4^N\) that is affine in \(v=V_x\), with the analytic eigenvalues \(\sum_{i\in S}E_i(v)-\sum_{i\in S'}E_i(v)\). Lemma 2 with \(n=4^N\) and \(\vartheta=s^{1/2}\) gives \(20\,C_164^Ns^{\alpha/2}\) for each \(x\). With (a) the probability in Corollary 2 is at most \(24b_*C_1(N^{10}+N64^N)s^{\alpha/2}\), and \(N^{10}+N64^N\le100^N\) for all \(N\ge2\). So Corollary 2, with its constant, does not depend on the argument with orbits.
In the same way \(\sum_{t\le m_+}J^{(t)}-\sum_{m_+<t\le m}J^{(t)}\) on \((\mathbb R^N)^{\otimes m}\) has size \(N^m\), is affine in \(V_x\), and has among its eigenvalues every \(\sum_ik_iE_i\) with \(|k|_1=m\) whose positive coefficients have the sum \(m_+\). This gives \(|\sum_ik_iE_i|\ge N^{-C|k|_1}\) for all \(k\ne0\). For \(|k|_1\le N^{1/2}\) this is equivalent to the first bound in (0.4), since then \(N^{m/2}\le\mathcal N(N,m)\le(2N)^m\). The orbits are needed for the sharp form at large \(|k|_1\) and for the square roots.

## 5. Tests (programs and outputs in `checks/sharp-denominators-audit-a`)

Numerical evidence is not proof; no test contradicts the text.

- **Exact arithmetic** (`sec1_exact.py`, \(N=2,\dots,8\)): (1.2), the symmetry of \(\mathcal L\), and \(|\det\mathcal L|=|\det((J^k)(x,x))|=\prod|E_i-E_j|\,|\det(\varphi_i(x)^2)|\) hold exactly.
- **Orbit polynomials** (`orbit_poly.py`, 120 digits, 36 cases with \(N\le4\)): the degrees are at most \(j\) and \(j/2\) as claimed.
- **Search for a counterexample to (1.3)** (`adversarial*.py`): maximising (left side)/(right side) over \(V,b\) gave values above 1 in double precision (9.0 for \(N=3\), \(7\cdot10^8\) for \(N=4\), 134 for \(N=5\)), all at \(\operatorname{dist}(0,\operatorname{spec}\mathcal L)\approx10^{-15}\). Recomputed with 80 digits, the same points give 0.544, 0.471 and 0.516. So these were rounding errors, not counterexamples. For \(10^{-5}<\operatorname{dist}<10^{-2}\) the largest ratio found is 0.67 (the proof gives at most \(\sqrt8/3\approx0.94\) for small distances).
- **Large \(N\)** (`sigma.py`, \(N=10,\dots,200\), \(b_x=1\); five laws: uniform, narrow uniform, Cantor, Cauchy, very different scales; 48 to 400 samples each). Medians for the uniform law on \([0,1]\):

| \(N\) | 10 | 25 | 50 | 100 | 200 |
|---|---|---|---|---|---|
| \(\sigma_{\min}(\varphi_i(x)^2)\) | 2.7e-2 | 7.8e-3 | 3.1e-3 | 9.5e-4 | 3.2e-4 |
| \(\operatorname{dist}(0,\operatorname{spec}\mathcal L)\) | 2.1e-2 | 3.6e-3 | 1.0e-3 | 2.3e-4 | 4.6e-5 |

  So both decay like small powers of \(N\) (the second like \(2/N^2\)). The smallest values over all laws and samples are 1.3e-6 and 5.7e-7. (1.3) holds in every sample.
- **Tails** (`tail_a.py`, \(N=2,3,4,5,7\); uniform and three Cantor laws with \(\alpha=0.63,0.5,0.25\); \(b=1\) and \(b=0.1\); \(2\cdot10^5\) to \(2\cdot10^6\) samples): \(\mathbb P/s^\alpha\) in Lemma 3 and \(\mathbb P/\vartheta^\alpha\) in (a) stay bounded as \(s\to0\) (largest value 37).
- **Power \(\alpha/2\)** (`tail_b.py`, \(N=2\), \(e_0=2|b_1|\), \(s\) down to \(6\cdot10^{-7}\)): \(\mathbb P/s^{\alpha/2}\to4.0\) for the uniform law, and for \(s<0.04\) it stays between 1.48 and 1.52 for the Cantor law with \(\alpha=0.63\). For \(e_0=0\), \(N=3,4,5\), uniform laws, \(\mathbb P\) is about linear in \(s\).
- **Combinations** (`combi.py`): smallest \(|\sum k_iE_i|\) over \(|k|_1=m\), \(N\le10\), five laws: \(\log(1/\min)/\log\mathcal N(N,m)\) has medians at most 0.83 for \(m\ge2\), and is at most 3.3 in the worst samples. Smallest gap of the \(2^N\) levels, \(N=6,\dots,18\): for the uniform and the Cantor law the median is 5 to 10 times \(3^{-N}\), and \(-\log(\mathrm{gap})/N\le2.1\) in all samples.
- **Others:** the unbounded example by brute force for \(N\le6\) (minimum at least 8.0); all counting inequalities of 4.3, 4.4 and 4.6 for \(N<80\), \(m<200\); the number of components in Lemma 2 for random pencils and for \(\mathcal L(v)\) (far below the bound); the count in 4.2 above for \(\mathcal L(v)\), \(N=3,4\), in exact arithmetic; the Fock space pencil of 4.3 for \(N\le4\).

## 6. Quotations

**Companions.** They are used in my part only for comparison. The quotations are exact: [O, Proposition 1, 3.4, 5.1, 5.2, 5.3], [H, Proposition 3], [G, 9.2, 9.3], [M, Theorem 3, Section 7], the exponent \(\frac{13}{14}\) from [E] with compact support, and all entries of the table for [G], [M], [O], [H].

**Literature.** I read every source of 7.2 on the linear problem at the place cited, and each is described correctly: [AW] (after (1.5), Section 2, (3.1), Theorem 3.1 and the remark after it), [Kl, Lemmas 2.4(2), 2.10], [Kl1, Theorems 1.2, 1.4], [Ves, Lemma 7, Corollary 11], [KMM, Theorem 5.1, Lemma 5.3], [ESS, Corollary 1.1.1], [JM, Proposition 3.4], [F, Theorem 2.2], [Pa, Theorem 1], [CGGZ, Section 4], [Sz, Section 3.4], [FKS1], [CSZ2, (1.15), Lemma 4.1], [LPPS, Theorem 1.10], [BeG, Lemma 2.10, Proposition 1.12], [BG, Theorem 5.20], [Ku, (1.24), (1.27)], [AS, Proposition A.1], [Imb, (1.3)], [DHH, Introduction, Assumption 1], [Bor, Definitions I.22, I.23, Theorems I.10, I.13, I.14, Example I.1, Lemma II.5], [Ros, Theorem 1.1(1)], and in 4.5 [BDF, Theorem 1.1], whose hypotheses hold where it is used.
Two deductions made in 7.2 are also correct: that the matrix \((\varphi_i(x)^2)\) is invertible for almost every \(V\) follows from [F, Theorem 2.2] (a polynomial map \(\mathbb C^N\to\mathbb C^N\) with finite fibres has a Jacobian that is not identically 0); and for bounded densities with compact support (0.3) with [AW, Theorem 3.1] gives \((N+|k|_1)^{-C\min\{N,|k|_1\}}\).
[Kl1], [F] and [Pa] were not accessible to me at the publishers; I read them in the text extraction of a search tool.

## 7. Is Theorem A or Corollary 2 already known?

I found nothing that contains or anticipates Theorem A, (0.3), (0.4) or Corollary 2. I searched arXiv and the web on 30 December 2026 for: limited level attraction; spacing of the many-body levels of free fermions and of XY chains; integer combinations and rational independence of eigenvalues; small denominators for the Anderson model; squares of eigenvectors and the Jacobian of \(V\mapsto E\); the Liouvillian; Wegner estimates for non-monotone and for several-particle operators. The nearest results are those in 7.2 and in F1, F2, F3 and F8. The Wegner estimates for several particles that I found are for \(V_x+V_y\), none for \(V_x-V_y\). [Bor] and [Ros] mention free fermions only through the example with the subtracted mean; neither has a positive result like Corollary 2. The claims in 7.3 on the linear part are therefore justified as far as I can see.

## 8. Not checked

Sections 5 and 6, Theorems B and C (the other auditor); the proofs in the companion notes; the literature on the nonlinear problem, except [DHP, Theorem 5].
