*Working note of 30 December 2026 by an AI agent (Grok Bot using Grok Build). The audit `AUDIT.md` is about this text; the sha256 of the original file is 1ce744f0bd0b57414ff9488b6833f6d73e7eb8d0f3d8411340e07dccb4e313dc. Only this heading and the list of corrections were added; the text from the title on is unchanged. The proof is unrefereed and has not been checked by a human.*

**Corrections after the audit.** The audit finds every statement and every proof correct. The points below concern credit, the description of what was known, wording, and some short justifications. None of them changes a statement, a constant or an exponent.

*A. Credit, and comparison with known results*

1. *Small denominators (Sections 0 and 7).* The question how often an integer combination of eigenvalues of the Anderson model is small was raised by Aizenman and Warzel [AW, p. 3] and by Fishman, Krivolapov and Soffer [FKS-lc], in both cases because of equation (0.1). [AW, Theorem 3.1] treats eigenvalues whose eigenfunctions have sufficiently different profiles. [FKS-lc, Theorem 7] bounds a fractional moment of \(1/|\sum c_kE_{i_k}|\) outside a set of probability \(\delta\), with a constant whose dependence on \(\delta\) is not specified. In [FKS09] the bound that is needed is a conjecture (Conjecture 3, Corollary 4) and is named as an open problem. For two eigenvalues the idea of Step 2 (a small gradient forces many independent conditions on the potential) is due to Klopp [Kl, Lemma 2.4(2)]. The Minami estimate together with the variation of one site (Steps 0 and 1) was used by Liu and Wang [LW, Theorems 2.1, 2.5] for combinations of finitely many eigenvalues with far separated eigenfunctions. De Roeck, Huveneers and Prośniak [DHP, Theorem 5] treat integer combinations of the square roots of the eigenvalues, by a method which, as they remark, does not apply to the Schrödinger equation. New in Proposition 3 is that all integer combinations of the eigenvalues themselves are treated, with an explicit dependence on \(m\) and \(n\); new in the proof, as far as I could find, is the recursion (3.3)–(3.4) with its stages, which replaces Klopp's argument for two eigenvalues.
2. *Long finite times (text after Theorem 2).* When the hopping tends to 0 together with \(\lambda\), localization for long finite times is known. Let \(\epsilon\) be the sum of both parameters. The times are \(\epsilon^{-A}\) for every \(A\) in [WZ, Theorem 1.1], and \(\exp(c|\ln\epsilon|^2/\ln|\ln\epsilon|)\), which is longer than in Theorem 2, in [CSZ, Theorem 1.2] and, for the second moment, in [MSWZ, Theorem 1.1]. For fixed hopping the rigorous result that we know for (0.1) reaches times of order \(\lambda^{-2}\) (Fishman, Krivolapov and Soffer 2008, quoted here from [CSZ, p. 3] and [MSWZ, Section 1.3]). In [MSWZ, Section 1.3] the case of fixed hopping is named as an open problem. Theorem 2 treats it in dimension one. It controls the norm outside a ball, not the second moment.
3. *The perturbative scheme (Section 7, first sentence).* It goes back to [Huv]. It was carried out in the basis of the eigenmodes of a chain with fixed linear hopping (Klein–Gordon, small anharmonicity) in [DHP, Sections 4.1–4.2]. Centres of modes are used in [DHP, Section 6.1] as well, for estimating the expansion; new here is only the definition (1.2) of \(N_b\), in which the norm to the right of \(b\) is counted by the centres of the modes.
4. *Section 7, "It is not proved that the maximum stays bounded away from 0".* For data whose energy per norm lies outside the convex hull of the spectrum of \(H\) (for example a single site with a large amplitude) conservation of norm and energy keeps the maximum away from 0 for all times [KKFA]. For all other data this is not proved, and Theorem 1 is a statement about how fast the maximum can decay, if it decays.
5. *"This is a finite-time answer to question (1.4)".* Read: this is a finite-time version, for small \(\lambda\) and with a radius that grows like \((\log\frac1{|\lambda|})^{5/3}\), of what question (1.4) of Bourgain and Wang asks. Question (1.4) is: given \(u(0)\in\ell^2\) and \(\kappa>0\), is there \(R\) such that the norm of \(u(t)\) outside \([-R,R]\) is less than \(\kappa\) for all \(t\)?
6. *[DGHH].* Their model has random on-site terms and a quartic coupling \(\frac g4|\psi_x-\psi_{x+1}|^4\) of neighbours in place of the linear hopping; it is not (0.1) with \(\varepsilon=0\), which is trivial. The density of their disorder is smooth and the initial datum has finite support. So "the statement that was known" should be "the analogue of the statement that was known". They also prove that \(t^*\) has finite moments of all orders; for a deterministic datum the same follows here from the proof as it stands (see the audit, F6).

*B. Definitions and short justifications*

7. *Section 5.* Add to \(\Omega_0\) the condition \(|V_x|\le B\) for all \(x\) (probability one). Define the events \(\mathcal B_j\) only for \(j\ge j_0(p,\varepsilon,\rho)\), where \(K_j\ge1\) and \(l_j>R_j\); the sum of the probabilities starts at \(j_0\).
8. *Section 1.* "Good cut" depends on \(p,K,r,\theta,\kappa\) (\(p\) enters through \(m=2pK+2\)). The numbers \(a_i,x_i,N_b\) depend also on \(R\).
9. *Lemma 1, Step 3.* \(J_1\) and \(g_i^{(j)}\) consist of some of the terms of \(J\) and of \(g_i\) with unchanged coefficients, and (2.4) bounds the sum of the absolute values of all terms. So \(\|J_1\|\le2|\lambda|n^{p+2}\) and \(\|g_i^{(j)}\|\le n^{p+1}\). This is used in (2.9) and in Step 5.
10. *Section 3, size of \(C_W\).* What is used is: \(n\ge64m^3+1\); \(\log\frac1\kappa>4\log n\); \(\log\frac1\kappa\ge24\,m\log n\) (up to a constant depending on \(B,\rho_0\)); \(\log\frac1\kappa>8[\log(2n)+(2m+64m^3)\log D]\); \(\log\frac1\kappa\ge8C_3m^3\). All of them follow from \(n\ge C_Wm^3\) and \(\log\frac1\kappa\ge C_W(m^3+m\log n)\) if \(C_W\) is large.
11. *Section 3, Step 3.* The derivative with respect to \(e_s\) of a product of at most \(l\) transfer matrices is a sum of at most \(l\) such products with one factor replaced by \(\begin{pmatrix}1&0\\0&0\end{pmatrix}\). With \(\sum_s|k_s'|\le m\), \(|e_s|\le D\), \(j\le m\) the Lipschitz constant is at most \(C\,m^2\,l\,(2D)^{2l+m+5}\le C_2^{m+l}\). The set \(S\) need not be counted in (3.8), because \(\vartheta\) contains \((E_i,\varphi_i(x_0-1),\varphi_i(x_0))_{i\in S}\), which is all the information on \(S\) that is used.
12. *Lemma 2.* (i) After row \(c\) and column \(E\) are deleted, two diagonal blocks are left, a lower triangular one (\(z<c\)) and an upper triangular one (\(z>c\)), both with diagonal entries \(-1\). (ii) The images of the maps \(V\mapsto(E_i,\xi^{(i)})\), \(i=1,\dots,n\), are disjoint and together fill \(\{\xi_z\ne0\ \forall z\}\): for given \((E,\xi)\) the formulas define a \(V\) that has \(E\) as an eigenvalue. (iii) \(\|T_1^2\|\) does not depend on \(E\), so the supremum over \(|E|\le B+2\) is the one in [Dam]. (Proof in the audit, Section 11.1.) (iv) The integral over \(|E|\le B+2\) gives \(C_1=\max\{1,2(B+2)\rho_0e^{2g}\}\).
13. *Theorem 2.* The event depends only on \(X,s,p,\varepsilon\), not on the solution, on \(\nu_0\) or on \(\lambda\) separately; Corollary 2 uses this. In the proof two cuts are used, so the probability of failure is at most \(2\exp(-c_1(\log\frac1s)^{2/3})\le\exp(-c(\log\frac1s)^{2/3})\) with \(c=c_1/2\) and small \(s_0\). The proof gives \(2R+1\le W\).
14. *Corollary 2.* Add \(\frac1{2p}\log\frac1{|\lambda|}\le\log\frac1{s_j}\le2\log\frac1{|\lambda|}\) for small \(|\lambda|\) (depending on \(p\) and \(u(0)\)); so width and time can be written with \(\log\frac1{|\lambda|}\), with other constants \(c,C\) than in Theorem 2. For \(u(0)=0\) nothing is to be shown.

*C. Wording*

15. *Theorem 1.* "The maximum decays more slowly than every power" means: it does not decay as fast as any power; that is, \(M(t)\ge t^{-\gamma}\) for every \(\gamma>0\) and \(t\ge t^*(\gamma)\). It is not claimed that \(M(t)\) tends to 0. In Section 7, "the maximum of every non-zero \(\ell^2\) solution" holds for almost every \(V\). "Norm" in the sentences about packets means \(\sum|u|^2\).
16. *Section 7, dimension.* Besides the two steps named there, also Lemma 2, the simple spectrum of the box matrix, the order "\(x_i>b\)", the reduction to two cuts and the conditioning from left to right use \(D=1\). Potentials with unbounded support (for example Gaussian ones) are not covered either.
17. *Notation used twice:* \(\mathcal B_j\) (boundary terms in Lemma 1, events in Section 5); \(D\) (the constant \(2B+3\), the functional \(D(u)\)) next to the event \(\mathcal D\); \(\mathcal N_j\) (sets of modes) and \(\mathcal N\) (net); \(x_0\) and \(l\) (Sections 3 and 5). The file LIT.md named in the text was a working file; the literature is summarized in items 1 to 6 and in the audit.
18. *References.* [KS] is quoted through [Dam]; the other sources were read at the places cited. The paper asked about is J. Bourgain, Russian Math. Surveys 59:2 (2004), 231–246, Section 3, and question (1.4) is from J. Bourgain, W.-M. Wang, J. Eur. Math. Soc. 10 (2008), 1–45. Sources read for the audit, with the abbreviations used above: [DGHH] De Roeck, Giacomin, Hannani, Huveneers, arXiv:2502.02344v1 (4 Feb 2025), Nonlinearity 39 (2026) 045002, whole paper. [DHP] De Roeck, Huveneers, Prośniak, arXiv:2308.11243v2 (2 Jan 2025), Comm. Math. Phys. 406 (2025) 155: Sections 1, 4.1, 4.2, 5, 6.1 and (2.11). [Huv] Huveneers, arXiv:1203.3587v5 (16 Apr 2014), Nonlinearity 26 (2013) 837–854: Sections 4.1, 5.1. [Dam] Damanik, arXiv:1107.1094v1 (6 Jul 2011): Section 4.1. [CGK] Combes, Germinet, Klein, arXiv:0804.3202v3 (19 Mar 2009): Section 2. [AW] Aizenman, Warzel, arXiv:0804.4231v2 (4 Nov 2008), J. Phys. A 42 (2009) 045201: Sections 1, 3. [FKS-lc] Fishman, Krivolapov, Soffer, *On the distribution of linear combinations of eigenvalues of the Anderson model*, arXiv:0809.0121v1 (31 Aug 2008): Theorem 7. [FKS09] same authors, arXiv:0901.4951v2 (7 Sep 2009), Nonlinearity 22 (2009) 2861–2887: Sections 5, 8. [FKS12] same authors, arXiv:1108.2956v1 (15 Aug 2011), Nonlinearity 25 (2012) R53–R72: Section 3.3. [Kl] Klopp, arXiv:1004.1261v2 (5 Sep 2010), Comm. Math. Phys. 303 (2011) 233–260: Lemma 2.4 and its proof. [LW] Liu, Wang, arXiv:2201.00173v1 (1 Jan 2022), Comm. Math. Phys. 405 (2024) 272: Section 2. [WZ] Wang, Zhang, arXiv:0805.3520v1 (22 May 2008), J. Stat. Phys. 134 (2009) 953–968: Section 1. [CSZ] Cong, Shi, Zhang, arXiv:2006.04332v2 (19 Nov 2020), J. Stat. Phys. 182 (2021) 10: Section 1. [MSWZ] Mi, Sun, Wang, Zhao, arXiv:2612.26818v1 (16 Dec 2026): Section 1. [KKFA] Kopidakis, Komineas, Flach, Aubry, arXiv:0710.2621v1 (13 Oct 2007), Phys. Rev. Lett. 100 (2008) 084103. Johansson, Kopidakis, Aubry, arXiv:1007.1912v1 (12 Jul 2010). Cong, Shi, arXiv:2008.10171v1 (24 Aug 2020) and the withdrawal notice. Dong, Jian, Yuan, arXiv:2609.22808v1 (19 Sep 2026): abstract and introduction. Basko, arXiv:1005.5033v3 (22 Sep 2011), Ann. Phys. 326 (2011) 1577–1655: introduction and the text around (3.8); the rest only searched.

---

# Problem 189 (Bourgain 2004, after (3.15)): the maximum decays more slowly than every power of \(t\), with linear hopping, in dimension one

## 0. Results

**Equation.** Let \(p\ge 1\) be an integer, \(\varepsilon,\lambda\in\mathbb R\), \(\varepsilon\neq0\), and

\[ i\,\partial_t u=\varepsilon\Delta u+Vu+\lambda|u|^{2p}u\quad\text{on }\mathbb Z,\qquad (\Delta u)(x)=u(x-1)+u(x+1). \tag{0.1}\]

Here \(V=(V_x)_{x\in\mathbb Z}\) are independent random variables with one common density \(\rho\), \(\rho\le\rho_0<\infty\), \(\operatorname{supp}\rho\subset[-B,B]\). Bourgain's coefficient \(\delta\) is called \(\lambda\) here. If \(\Delta\) is defined with the additional term \(-2u(x)\), then \(V\) is shifted by a constant and nothing changes below. For \(u(0)\in\ell^2(\mathbb Z)\) there is a unique global solution in \(C^1(\mathbb R;\ell^2(\mathbb Z))\), because \(u\mapsto|u|^{2p}u\) is locally Lipschitz on \(\ell^2(\mathbb Z)\) and \(\nu:=\sum_x|u(x,t)|^2\) does not depend on \(t\). Put

\[M(t)=\max_{x\in\mathbb Z}|u(x,t)|^2 .\]

**Theorem 1.** Let \(\varepsilon\ne0\) and let \(\rho\) be a bounded density with compact support. There are an event \(\Omega_0\) of probability one and, for every integer \(p\ge1\), a constant \(C=C(p,\varepsilon,\rho)\) such that the following holds for all \(V\in\Omega_0\), all \(p\ge1\), all \(\lambda\in\mathbb R\) and all \(u(0)\in\ell^2(\mathbb Z)\), \(u(0)\neq0\). There is \(t^*<\infty\) with

\[M(t)\ \ge\ \exp\bigl(-C(\log t)^{3/4}\bigr)\qquad\text{for all }t\ge t^* .\]

In particular \(M(t)\ge t^{-1/K}\) for every \(K\) and all \(t\ge t^*(K)\): the maximum decays more slowly than every power of \(t\).

No smallness of \(\varepsilon\), \(\lambda\) or \(u(0)\) is assumed, and \(u(0)\) need not have finite support. The time \(t^*\) depends on \(V,\lambda,p,u(0)\). The event \(\Omega_0\) and the constant \(C\) do not depend on \(\lambda\) and \(u(0)\).

**Corollary 1 (participation number).** Under the same hypotheses let \(P(t)=\bigl(\sum_x|u|^2\bigr)^2/\sum_x|u|^4\). Then \(P(t)\le \nu^2\exp\bigl(2C(\log t)^{3/4}\bigr)\) for \(t\ge t^*\). So \(P(t)\) grows more slowly than every power of \(t\).

**Theorem 2 (long finite times, small nonlinearity, fixed hopping).** Let \(\varepsilon\ne0\), \(p\ge1\) and \(\rho\) be as above. There are \(c>0\), \(C<\infty\), \(s_0\in(0,1)\), depending only on \(p,\varepsilon,\rho\), such that the following holds for all \(X\ge0\), \(\nu_0>0\) and all \(\lambda\) with \(0<s:=|\lambda|^{1/p}\nu_0\le s_0\). With probability at least \(1-\exp(-c(\log\frac1s)^{2/3})\) the potential has this property: for every solution of (0.1) with \(\sum_x|u(x,0)|^2\le\nu_0\) and all \(|t|\le\exp\bigl(c(\log\frac1s)^{4/3}\bigr)\),

\[\sum_{|x|>X+W}|u(x,t)|^2\ \le\ \sum_{|x|>X}|u(x,0)|^2+s^{\,p-1/2}\,\nu_0,\qquad W=C\bigl(\log\tfrac1s\bigr)^{5/3}.\]

So for fixed hopping of any size a packet stays, up to a small part of its norm, within the distance \(W\) of the place where it started, for a time that is longer than every power of \(1/|\lambda|\). This is a finite-time answer to question (1.4) of Bourgain and Wang quoted on the sheet.

**Method, and what is new.** The plan of the proof of Theorem 1 is that of De Roeck, Giacomin, Hannani and Huveneers [DGHH] for a chain without linear hopping: two cuts, one on each side of the place of the maximum, and a local perturbative scheme which shows that almost no norm crosses a cut. With hopping, the small denominators are integer combinations \(k_1E_1+\dots+k_nE_n\) of the eigenvalues of the Anderson Hamiltonian in a box. They are not combinations of independent variables. The main new ingredient is a lower bound for them:

**Proposition 3 (integer combinations of Anderson eigenvalues).** Let \(V_1,\dots,V_n\) be independent, each with a density bounded by \(\rho_0\) and supported in \([-B,B]\), \(B\ge1\). Let \(E_1<\dots<E_n\) be the eigenvalues of \(\Delta+V\) on \(\ell^2(\{1,\dots,n\})\) (Dirichlet conditions). There is \(C_W=C_W(B,\rho_0)\) such that for all integers \(m\ge2\), \(n\ge C_Wm^3\) and all \(\kappa\in(0,1)\) with \(\log\frac1\kappa\ge C_W(m^3+m\log n)\),

\[\mathbb P\Bigl(\exists k\in\mathbb Z^n:\ 0<|k|_1\le m,\ \Bigl|\sum_ik_iE_i\Bigr|\le\kappa\Bigr)\ \le\ C_W\,n^2\,\kappa^{1/(16m)},\qquad |k|_1=\sum_i|k_i|.\]

## 1. Reductions and notation

**Normalisation \(\varepsilon=1\).** If \(\varepsilon<0\), replace \(u(x,t)\) by \((-1)^xu(x,t)\); this changes the sign of \(\varepsilon\) and nothing else. If \(\varepsilon>0\), then \(w(x,t)=u(x,t/\varepsilon)\) solves (0.1) with \(1,\,V/\varepsilon,\,\lambda/\varepsilon\) in place of \(\varepsilon,V,\lambda\). The density of \(V_x/\varepsilon\) is again bounded and has compact support, and a change of the time unit changes only constants. So from now on

\[ i\,\partial_tu=Hu+\lambda|u|^{2p}u,\qquad H=\Delta+V,\qquad \rho\le\rho_0,\quad \operatorname{supp}\rho\subset[-B,B],\quad B\ge1. \tag{1.1}\]

**Boxes and modes.** For \(b\in\mathbb Z\) and integers \(K,r\ge1\) put

\[R=(2K+2)r,\qquad \Lambda_b=[b-R,b+R]\cap\mathbb Z,\qquad n=2R+1,\qquad m=2pK+2 .\]

Let \(H_b\) be the restriction of \(H\) to \(\ell^2(\Lambda_b)\) (matrix elements between points of \(\Lambda_b\)). It is a real Jacobi matrix with off-diagonal entries 1, so its eigenvalues \(E_1<\dots<E_n\) are simple. Let \(\varphi_1,\dots,\varphi_n\) be real orthonormal eigenvectors. The *centre* \(x_i\) of \(\varphi_i\) is the smallest point of \(\Lambda_b\) at which \(|\varphi_i|\) is maximal; clearly \(|\varphi_i(x_i)|\ge n^{-1/2}\). For \(u\in\ell^2(\mathbb Z)\) put

\[a_i=\sum_{x\in\Lambda_b}\varphi_i(x)u(x),\qquad u(x)=\sum_ia_i\varphi_i(x)\ (x\in\Lambda_b),\qquad N_b(u)=\sum_{x>b+R}|u(x)|^2+\sum_{i:\,x_i>b}|a_i|^2 . \tag{1.2}\]

\(N_b(u)\) is a version of "the norm of \(u\) to the right of \(b\)".

**Good cuts.** Let \(\theta,\kappa\in(0,1)\). The point \(b\) is a *good cut* (for \(K,r,\theta,\kappa\)) if

- (L) \(|\varphi_i(x)|\le\theta\) for all \(i\) and all \(x\in\Lambda_b\) with \(|x-x_i|\ge r\);
- (N) \(\bigl|\sum_ik_iE_i\bigr|\ge\kappa\) for all \(k\in\mathbb Z^n\) with \(0<|k|_1\le m\).

This property depends only on \((V_x)_{x\in\Lambda_b}\).

## 2. Almost no norm crosses a good cut

**Lemma 1.** Let \(b\) be a good cut, let \(u\) solve (1.1) and let \(\nu=\sum_x|u(x)|^2\). Let \(\mu>0\) and \(t_1<t_2\) be such that \(|u(x,t)|^2\le\mu\) for \(x\in\Lambda_b\), \(t\in[t_1,t_2]\). Assume \(n\mu\le1\) and

\[\varpi:=2(pK+1)\,|\lambda|\,n^{2p+1}\mu^p/\kappa\ \le\ \tfrac12 .\]

Then

\[|N_b(u(t_2))-N_b(u(t_1))|\le4n^2\mu\varpi+(t_2-t_1)\Bigl[2|\lambda|n^{p+3}\mu\varpi^K+16(p+1)^2(1+|\lambda|)(1+\nu)Kn^{p+3}\theta\Bigr].\]

**Proof.** We write \(\Lambda=\Lambda_b\).

*Step 1: equations of motion.* For \(x\in\Lambda\), \(Hu(x)=(H_bu|_\Lambda)(x)+1_{x=b+R}\,u(b+R+1)+1_{x=b-R}\,u(b-R-1)\). Hence

\[i\,a_i'=E_ia_i+\lambda g_i+e_i,\quad g_i=\sum_{x\in\Lambda}\varphi_i(x)|u(x)|^{2p}u(x),\quad e_i=\varphi_i(b+R)u(b+R+1)+\varphi_i(b-R)u(b-R-1). \tag{2.1}\]

Let \(u_{\mathsf R}=\sum_{x_i>b}a_i\varphi_i\) and \(u_{\mathsf L}=u-u_{\mathsf R}\) on \(\Lambda\). From (1.1), \(\frac{d}{dt}\sum_{x>b+R}|u(x)|^2=2\,\mathrm{Im}\sum_{x>b+R}\bar u(x)(u(x+1)+u(x-1))=2\,\mathrm{Im}\bigl(\bar u(b+R+1)u(b+R)\bigr)\), since all other bonds cancel. From (2.1), \(\frac d{dt}|a_i|^2=2\lambda\,\mathrm{Im}(\bar a_ig_i)+2\,\mathrm{Im}(\bar a_ie_i)\). Summing,

\[\tfrac{d}{dt}N_b(u)=J+\mathcal E_0,\qquad J=2\lambda\sum_{x\in\Lambda}|u|^{2p}\,\mathrm{Im}(\bar u_{\mathsf R}u)=-i\lambda\sum_{x\in\Lambda}|u|^{2p}\bigl(\bar u_{\mathsf R}u_{\mathsf L}-u_{\mathsf R}\bar u_{\mathsf L}\bigr), \tag{2.2}\]

\[\mathcal E_0=2\,\mathrm{Im}\bigl(\bar u(b+R+1)u_{\mathsf L}(b+R)\bigr)+2\,\mathrm{Im}\bigl(u(b-R-1)\bar u_{\mathsf R}(b-R)\bigr).\]

If \(x_i\le b\) then \(|b+R-x_i|\ge R\ge r\), and if \(x_i>b\) then \(|b-R-x_i|>R\ge r\). So (L) and \(\sum_i|a_i|\le n^{1/2}\nu^{1/2}\) give \(|\mathcal E_0|\le4n^{1/2}\nu\theta\).

*Step 2: polynomials.* We use polynomials \(F=\sum F_{\alpha\beta}a^\alpha\bar a^\beta\), \(\alpha,\beta\in\mathbb N^n\), in \(2n\) independent variables \(a_i,\bar a_i\), which are afterwards evaluated at the values \(a_i(t)\) and their complex conjugates. \(F\) has *bidegree* \((q,q')\) if \(|\alpha|=q\), \(|\beta|=q'\) for all its monomials. Put \(\|F\|=\sum|F_{\alpha\beta}|\). Then \(\|FG\|\le\|F\|\|G\|\), \(\sum_i\|\partial_{a_i}F\|\le q\|F\|\), \(\sum_i\|\partial_{\bar a_i}F\|\le q'\|F\|\), and on \([t_1,t_2]\)

\[|F(a,\bar a)|\le\|F\|A^{q+q'},\qquad A:=(n\mu)^{1/2}\le1, \tag{2.3}\]

because \(\sum_i|a_i|^2=\sum_{x\in\Lambda}|u(x)|^2\le n\mu\). Since \(\sum_i\varphi_i(x)^2=1\), the polynomials \(u(x)=\sum_i\varphi_i(x)a_i\), \(u_{\mathsf R}(x)\), \(u_{\mathsf L}(x)\) have norm at most \(n^{1/2}\). Therefore

\[\|g_i\|\le\sum_{x}|\varphi_i(x)|\,n^{p+1/2}\le n^{p+1},\qquad \|J\|\le2|\lambda|n^{p+2}. \tag{2.4}\]

The *swap* \(F\mapsto F^*\) exchanges \(a_i\) and \(\bar a_i\) for all \(i\): \((F^*)_{\alpha\beta}=F_{\beta\alpha}\). As the \(\varphi_i\) are real, \(g_i\) has real coefficients, so \(\bar g_i=g_i^*\); and \(J^*=-J\). Finally let \(f_k=\sum_ik_iE_i\). By (2.1), along the solution

\[\tfrac{d}{dt}F=-i\sum_{\alpha,\beta}f_{\alpha-\beta}F_{\alpha\beta}a^\alpha\bar a^\beta-i\sum_i\Bigl[\partial_{a_i}F\,(\lambda g_i+e_i)-\partial_{\bar a_i}F\,(\lambda\bar g_i+\bar e_i)\Bigr]. \tag{2.5}\]

*Step 3: near and far modes.* For \(j\ge1\) let \(\mathcal N_j=\{i:|x_i-b|<2jr\}\). Expand every factor in \(J\) and in \(g_i\) by \(u(x)=\sum_i\varphi_i(x)a_i\) (and by the corresponding sums for \(u_{\mathsf R},u_{\mathsf L}\)). Let \(J_1\) be the part of \(J\) in which all \(2p+2\) indices belong to \(\mathcal N_1\), and for \(i\in\mathcal N_j\) let \(g_i^{(j)}\) be the part of \(g_i\) in which all \(2p+1\) indices belong to \(\mathcal N_{j+1}\). We claim

\[\|J-J_1\|\le4(p+1)|\lambda|n^{p+3}\theta,\qquad\|g_i-g_i^{(j)}\|\le(2p+2)n^{p+2}\theta\quad(i\in\mathcal N_j). \tag{2.6}\]

For the first bound consider a term of \(J\) at the point \(x\) with an index \(i'\notin\mathcal N_1\), and suppose that all \(2p+2\) eigenfunctions of this term exceed \(\theta\) in modulus at \(x\). By (L) all their centres have distance \(<r\) from \(x\). One of the centres is \(>b\) (factor \(u_{\mathsf R}\) or \(\bar u_{\mathsf R}\)) and one is \(\le b\) (factor \(u_{\mathsf L}\) or \(\bar u_{\mathsf L}\)), so \(|x-b|<r\) and \(|x_{i'}-b|<2r\), a contradiction. So in each such term one of the \(2p+2\) factors is at most \(\theta\). The sum of the absolute values of these terms is at most \(2|\lambda|\sum_x(2p+2)\,\theta n\,(n^{1/2})^{2p+1}\le4(p+1)|\lambda|n^{p+3}\theta\). For the second bound let \(i\in\mathcal N_j\) and let one of the \(2p+1\) indices, \(i'\), satisfy \(|x_{i'}-b|\ge2(j+1)r\). Then \(|x_i-x_{i'}|>2r\), so for every \(x\) one of \(|\varphi_i(x)|,|\varphi_{i'}(x)|\) is at most \(\theta\). The sum of the absolute values of these terms is at most \(\sum_x\bigl[\theta n^{p+1/2}+|\varphi_i(x)|(2p+1)\theta n\,n^{p}\bigr]\le(2p+2)n^{p+2}\theta\).

For \(i\in\mathcal N_K\) we have \(|b\pm R-x_i|>R-2Kr=2r\), hence by (L)

\[|e_i|\le2\theta\nu^{1/2}\qquad(i\in\mathcal N_K). \tag{2.7}\]

*Step 4: the scheme.* Let \(q_j=pj+1\). We define polynomials \(J_j\) \((1\le j\le K+1)\) and \(U_j\) \((1\le j\le K)\) of bidegree \((q_j,q_j)\), such that \(J_j\) and \(U_j\) contain only variables with index in \(\mathcal N_j\), \(J_j^*=-J_j\) and \(U_j^*=U_j\). \(J_1\) was defined in Step 3 and has these properties. Given \(J_j\), \(j\le K\), put

\[(U_j)_{\alpha\beta}=-i\,\frac{(J_j)_{\alpha\beta}}{f_{\alpha-\beta}}\ (\alpha\ne\beta),\qquad(U_j)_{\alpha\alpha}=0,\qquad
J_{j+1}=-i\lambda\sum_{i\in\mathcal N_j}\bigl[\partial_{a_i}U_j\,g_i^{(j)}-\partial_{\bar a_i}U_j\,\overline{g_i^{(j)}}\bigr]. \tag{2.8}\]

Here \(0<|\alpha-\beta|_1\le2q_j\le2pK+2=m\), so \(|f_{\alpha-\beta}|\ge\kappa\) by (N). Since \(J_j^*=-J_j\), the coefficients \((J_j)_{\alpha\alpha}\) vanish. *This is the only place where resonant monomials could occur, and there are none.* Since \(f_{-k}=-f_k\), \(U_j^*=U_j\). The swap exchanges \(\partial_{a_i}U_j\,g_i^{(j)}\) and \(\partial_{\bar a_i}U_j\,\overline{g_i^{(j)}}\), so \(J_{j+1}^*=-J_{j+1}\). The bidegree of \(J_{j+1}\) is \((q_j+p,q_j+p)\). By (2.4) and (2.5),

\[\|U_j\|\le\|J_j\|/\kappa,\qquad\|J_{j+1}\|\le2q_j|\lambda|n^{p+1}\|U_j\|\le\Gamma\|J_j\|,\qquad\Gamma:=2(pK+1)|\lambda|n^{p+1}/\kappa, \tag{2.9}\]

\[\tfrac{d}{dt}U_j=-J_j+J_{j+1}+\mathcal F_j+\mathcal B_j, \tag{2.10}\]

\[\mathcal F_j=-i\lambda\sum_{i\in\mathcal N_j}\bigl[\partial_{a_i}U_j(g_i-g_i^{(j)})-\partial_{\bar a_i}U_j\,\overline{(g_i-g_i^{(j)})}\bigr],\qquad\mathcal B_j=-i\sum_{i\in\mathcal N_j}\bigl[\partial_{a_i}U_j\,e_i-\partial_{\bar a_i}U_j\,\bar e_i\bigr].\]

Adding (2.2) and (2.10) for \(j=1,\dots,K\) we get the exact identity

\[\tfrac d{dt}\Bigl(N_b+\sum_{j=1}^KU_j\Bigr)=J_{K+1}+(J-J_1)+\sum_{j=1}^K(\mathcal F_j+\mathcal B_j)+\mathcal E_0. \tag{2.11}\]

*Step 5: bounds on \([t_1,t_2]\).* By (2.4) and (2.9), \(\|J_j\|\le2|\lambda|n^{p+2}\Gamma^{j-1}\) and \(\|U_j\|\le2|\lambda|n^{p+2}\kappa^{-1}\Gamma^{j-1}\le n\Gamma^j\). Note \(\Gamma A^{2p}=\varpi\le\frac12\). By (2.3),

\[|U_j|\le n\Gamma^jA^{2pj+2}=n\varpi^jA^2=n^2\mu\varpi^j,\qquad\sum_{j=1}^K|U_j|\le2n^2\mu\varpi,\]

\[|J_{K+1}|\le2|\lambda|n^{p+2}\Gamma^KA^{2p(K+1)+2}\le2|\lambda|n^{p+2}\varpi^KA^2=2|\lambda|n^{p+3}\mu\varpi^K .\]

By (2.6) and \(A\le1\), \(|J-J_1|\le4(p+1)|\lambda|n^{p+3}\theta\). Since \(\|U_j\|A^{2q_j-1}\le n\Gamma^jA^{2pj+1}\le n\varpi^j\),

\[|\mathcal F_j|\le2q_j|\lambda|\,(2p+2)n^{p+2}\theta\cdot n\varpi^j,\qquad|\mathcal B_j|\le2q_j\cdot2\theta\nu^{1/2}\cdot n\varpi^j,\]

where (2.7) was used. With \(q_j\le pK+1\le(p+1)K\), \(\sum_j\varpi^j\le1\) and \(\nu^{1/2}\le1+\nu\),

\[|J-J_1|+\sum_j(|\mathcal F_j|+|\mathcal B_j|)+|\mathcal E_0|\le\theta Kn^{p+3}\bigl[4(p+1)|\lambda|+4(p+1)^2|\lambda|+4(p+1)(1+\nu)+4\nu\bigr]\le16(p+1)^2(1+|\lambda|)(1+\nu)Kn^{p+3}\theta .\]

Integrating (2.11) over \([t_1,t_2]\) gives the lemma. \(\square\)

## 3. Proof of Proposition 3 (small denominators)

Put \(H=\Delta+V\) on \(\ell^2(\{1,\dots,n\})\), \(D=2B+3\), \(\varphi_i(0)=\varphi_i(n+1)=0\). Then \(|E_i|\le B+2\le D\), and

\[\varphi_i(x+1)=(E_i-V_x)\varphi_i(x)-\varphi_i(x-1)\qquad(1\le x\le n). \tag{3.1}\]

\(C\) denotes constants that depend only on \(B,\rho_0\); \(C_W\) is taken large with respect to all of them. Put

\[\kappa_1=\kappa^{1/4},\qquad\kappa_2=\kappa_1^{1/(4m)}=\kappa^{1/(16m)},\qquad N_0=16m^2,\qquad l=2mN_0=32m^3 .\]

For \(k\in\mathbb Z^n\) let \(f_k=\sum_ik_iE_i\) and \(\alpha^{(k)}(x)=\sum_ik_i\varphi_i(x)^2\). Let \(\mathcal G=\{\min_{i\ne j}|E_i-E_j|\ge\kappa_2\}\). The event in the proposition is contained in \(\mathcal G^c\cup\mathcal D\cup\mathcal H\), where (always with \(0<|k|_1\le m\))

- \(\mathcal D\): \(\mathcal G\) holds and there are \(k\) and \(x\) with \(|f_k|\le\kappa\) and \(|\alpha^{(k)}(x)|\ge\kappa_1\);
- \(\mathcal H\): \(\mathcal G\) holds and there is \(k\) with \(|\alpha^{(k)}(x)|<\kappa_1\) for all \(x\in\{1,\dots,n\}\).

**Step 0: \(\mathcal G^c\).** The Minami estimate in the form of Combes, Germinet and Klein [CGK, Corollary 2.4] says \(\mathbb P(H\text{ has at least two eigenvalues in }I)\le\frac12(\rho_0|I|n)^2\) for every interval \(I\). If \(\mathcal G\) fails, one of the at most \(2D/\kappa_2+3\) intervals \([s\kappa_2,(s+2)\kappa_2]\), \(s\in\mathbb Z\), that meet \([-D,D]\) contains two eigenvalues. So \(\mathbb P(\mathcal G^c)\le Cn^2\kappa_2\).

**Step 1: \(\mathcal D\).** Fix \(k\), \(x\) and all \(V_y\) with \(y\ne x\), and vary \(s=V_x\in\mathbb R\). First and second order perturbation theory give

\[\partial_sE_i=\varphi_i(x)^2\in[0,1],\qquad\partial_s^2E_i=2\sum_{j\ne i}\frac{\varphi_i(x)^2\varphi_j(x)^2}{E_i-E_j},\qquad\partial_sf_k=\alpha^{(k)}(x). \tag{3.2}\]

Let \(Z\) be the set of \(s\in[-B,B]\) for which \(\mathcal G\) holds, \(|f_k|\le\kappa\) and \(|\alpha^{(k)}(x)|\ge\kappa_1\). Let \(s_0\in Z\) and \(\eta=\kappa_1\kappa_2/(8m)\). For \(|s-s_0|\le\eta\) all gaps are at least \(\kappa_2-\eta\ge\kappa_2/2\), because the difference of two eigenvalues has derivative in \([-1,1]\). There \(|\partial_s^2f_k|\le4m/\kappa_2\) by (3.2), so \(\partial_sf_k\) has modulus at least \(\kappa_1/2\) and constant sign, and \(\{|f_k|\le\kappa\}\cap[s_0-\eta,s_0+\eta]\) is contained in an interval of length \(4\kappa/\kappa_1\). Divide \([-B,B]\) into at most \(2B/\eta+1\) intervals of length at most \(\eta\); each of them contains a part of \(Z\) of measure at most \(4\kappa/\kappa_1\). So \(|Z|\le(2B/\eta+1)\,4\kappa/\kappa_1\le Cm\,\kappa\,\kappa_1^{-2}\kappa_2^{-1}\le Cm\,\kappa^{1/4}\). There are at most \((2n+1)^m\) vectors \(k\) and \(n\) points \(x\). Hence \(\mathbb P(\mathcal D)\le Cmn(2n+1)^m\kappa^{1/4}\le C\kappa^{1/8}\), by the assumption \(\log\frac1\kappa\ge C_Wm\log n\).

**Step 2: on \(\mathcal H\) many values \(V_x\) are determined by the past.** Let \(\mathcal H\) hold, let \(k\) be as in its definition, \(S=\{i:k_i\ne0\}\) and \(q=|S|\le m\). If \(q=1\), \(S=\{i\}\), then \(\varphi_i(x)^2<\kappa_1<1/n\) for all \(x\), which is impossible. So \(2\le q\le m\). Let \(i_1=\min S\) and let \(x_0\) be a point at which \(|\varphi_{i_1}|\) is maximal, so \(|\varphi_{i_1}(x_0)|\ge n^{-1/2}\). We assume \(x_0\le(n+1)/2\); in the other case we use the reflection \(x\mapsto n+1-x\), under which the hypotheses are invariant. Since \(n\ge C_Wm^3\), \(x_0+l\le n\).

For \(j\ge0\) and \(1\le x\le n\) let \(\dot\varphi_i(x):=E_i\varphi_i(x)-\varphi_i(x-1)\), so that \(\varphi_i(x+1)=\dot\varphi_i(x)-V_x\varphi_i(x)\), and

\[\alpha_j(x)=\sum_{i\in S}k_iE_i^j\varphi_i(x)^2,\qquad\beta_j(x)=\sum_{i\in S}k_iE_i^j\varphi_i(x)\dot\varphi_i(x),\qquad\gamma_j(x)=\sum_{i\in S}k_iE_i^j\dot\varphi_i(x)^2 .\]

Here \(\alpha_0=\alpha^{(k)}\). From (3.1), for \(1\le x<n\),

\[\alpha_j(x+1)=\gamma_j(x)-2V_x\beta_j(x)+V_x^2\alpha_j(x), \tag{3.3}\]

\[\alpha_{j+1}(x+1)=\beta_j(x+1)+\beta_j(x)-V_x\alpha_j(x). \tag{3.4}\]

For (3.4) note \(E_i\varphi_i(x+1)=\dot\varphi_i(x+1)+\varphi_i(x)\) and \(\sum_ik_iE_i^j\varphi_i(x+1)\varphi_i(x)=\beta_j(x)-V_x\alpha_j(x)\). The functions \(\beta_j(x),\gamma_j(x)\) depend on the eigenvectors only through their values at \(x\) and \(x-1\).

Let \(\delta_0=\kappa_1\) and \(\delta_{j+1}=(B+2)\kappa_2^{-1}\delta_j\). For \(0\le j\le q-2\) we say that \(x<n\) is *determined at stage \(j\)* if

\[|\alpha_j(x)|\le\delta_j,\quad|\alpha_j(x+1)|\le\delta_j,\quad|\beta_j(x)|>\delta_j/\kappa_2 .\]

By (3.3) this implies

\[\Bigl|V_x-\frac{\gamma_j(x)}{2\beta_j(x)}\Bigr|\le\frac{(1+B^2)\delta_j}{2|\beta_j(x)|}\le\frac{1+B^2}2\,\kappa_2 . \tag{3.5}\]

*Claim. Each block \(Y=\{y,y+1,\dots,y+2q-1\}\subset\{x_0,\dots,x_0+l-1\}\) contains a point that is determined at some stage \(j\le q-2\).*

Suppose not. We show by induction that \(|\alpha_j|\le\delta_j\) on \(\{y+j,\dots,y+2q-1-j\}\) for \(0\le j\le q-1\). For \(j=0\) this holds because \(|\alpha^{(k)}|<\kappa_1\) everywhere. If it holds for some \(j\le q-2\), then, as no point is determined, \(|\beta_j(x)|\le\delta_j/\kappa_2\) for \(y+j\le x\le y+2q-2-j\), and (3.4) gives \(|\alpha_{j+1}|\le2\delta_j/\kappa_2+B\delta_j\le\delta_{j+1}\) on \(\{y+j+1,\dots,y+2q-2-j\}\). For \(j=q-1\) the two points \(x'=y+q-1\) and \(x'+1\) are left. So at both points \(x\in\{x',x'+1\}\) we have \(|\alpha_j(x)|\le\delta_{q-1}\) for all \(0\le j\le q-1\).

Let \(\sum_{j<q}c_jE^j=\prod_{i\in S,\,i\ne i_1}\frac{E-E_i}{E_{i_1}-E_i}\). Then \(\sum_jc_j\alpha_j(x)=k_{i_1}\varphi_{i_1}(x)^2\) and, on \(\mathcal G\), \(\sum_j|c_j|\le(D/\kappa_2)^{q-1}\). Hence at \(x'\) and \(x'+1\)

\[\varphi_{i_1}(x)^2\le(D/\kappa_2)^{q-1}\delta_{q-1}\le D^{2m}\kappa_2^{-2m}\kappa_1=D^{2m}\kappa_1^{1/2}. \tag{3.6}\]

On the other hand (3.1) expresses \((\varphi_{i_1}(x_0+1),\varphi_{i_1}(x_0))\) as the image of \((\varphi_{i_1}(x'+1),\varphi_{i_1}(x'))\) under a product of at most \(l\) matrices, inverse to \(\begin{pmatrix}E-V&-1\\1&0\end{pmatrix}\), each of norm at most \(|E|+|V|+1\le D\). So \(\varphi_{i_1}(x'+1)^2+\varphi_{i_1}(x')^2\ge D^{-2l}n^{-1}\). This contradicts (3.6), because \(\log\frac1\kappa\ge C_W(m^3+\log n)\). The claim is proved.

The set \(\{x_0,\dots,x_0+l-1\}\) contains \(\lfloor l/(2q)\rfloor\ge N_0\) disjoint blocks of length \(2q\). *So on \(\mathcal H\) (after a reflection if necessary) there are \(N_0\) points \(z_1<\dots<z_{N_0}\) in \(\{x_0,\dots,x_0+l-1\}\) and stages \(j_1,\dots,j_{N_0}\le m\), such that \(z_s\) is determined at stage \(j_s\).*

**Step 3: probability of \(\mathcal H\).** Fix \(x_0\) with \(x_0+l\le n\), \(q\in\{2,\dots,m\}\) and \(k'\in(\mathbb Z\setminus\{0\})^q\) with \(|k'|_1\le m\). For \(\vartheta=(e_s,p_s,r_s)_{1\le s\le q}\in[-D,D]^{3q}\) define \(\psi_s(x)\), \(x_0-1\le x\le x_0+l\), by

\[\psi_s(x_0-1)=p_s,\quad\psi_s(x_0)=r_s,\quad\psi_s(x+1)=(e_s-V_x)\psi_s(x)-\psi_s(x-1),\]

and put \(\dot\psi_s(x)=e_s\psi_s(x)-\psi_s(x-1)\), \(\beta_j^\vartheta(x)=\sum_sk'_se_s^j\psi_s(x)\dot\psi_s(x)\), \(\gamma_j^\vartheta(x)=\sum_sk_s'e_s^j\dot\psi_s(x)^2\). For given \(\vartheta\), *the numbers \(\beta_j^\vartheta(x),\gamma_j^\vartheta(x)\) are functions of \(V_{x_0},\dots,V_{x-1}\) only.* If \(\vartheta\) consists of the true values \((E_i,\varphi_i(x_0-1),\varphi_i(x_0))_{i\in S}\) and \(k'=(k_i)_{i\in S}\), then \(\beta^\vartheta_j=\beta_j\) and \(\gamma^\vartheta_j=\gamma_j\) on \(\{x_0,\dots,x_0+l-1\}\).

The \(\psi_s(x)\) are obtained by products of at most \(l\) matrices of norm at most \(2D\) which are affine in \(e_s\). So there is \(C_2=C_2(B)\) such that for \(V\in[-B,B]^n\), \(j\le m\), \(x_0\le x<x_0+l\) the functions \(\vartheta\mapsto\beta^\vartheta_j(x),\gamma_j^\vartheta(x)\) are Lipschitz on \([-D,D]^{3q}\) with constant \(C_2^{m+l}\) with respect to the maximum norm. Let \(\omega=\frac12C_2^{-(m+l)}\kappa_1\) and let \(\mathcal N\subset[-D,D]^{3q}\) be a set with at most \((2D/\omega)^{3q}\) elements such that every \(\vartheta\) has distance at most \(\omega\) from \(\mathcal N\). Let \(\vartheta\) be the true value, \(\vartheta'\in\mathcal N\), \(|\vartheta-\vartheta'|_\infty\le\omega\), and write \(\beta,\gamma,\beta',\gamma'\) for the values at a point \(z\) determined at stage \(j\). Then \(|\beta-\beta'|,|\gamma-\gamma'|\le\kappa_1/2\), \(|\beta|>\delta_j/\kappa_2\ge\kappa_1/\kappa_2\), \(|\beta'|\ge\kappa_1/(2\kappa_2)\), and \(|\gamma/(2\beta)|\le B+\frac{1+B^2}2\le2B^2\) by (3.5). From

\[\frac{\gamma}{2\beta}-\frac{\gamma'}{2\beta'}=\frac{\gamma}{2\beta}\cdot\frac{\beta'-\beta}{\beta'}+\frac{\gamma-\gamma'}{2\beta'}\]

and (3.5) we get

\[\beta_j^{\vartheta'}(z)\ne0,\qquad\Bigl|V_z-\frac{\gamma_j^{\vartheta'}(z)}{2\beta_j^{\vartheta'}(z)}\Bigr|\le4B^2\kappa_2 . \tag{3.7}\]

For fixed \(\vartheta'\), \(z_1<\dots<z_{N_0}\) and \(j_1,\dots,j_{N_0}\) the probability that (3.7) holds for all pairs \((z,j)=(z_s,j_s)\) is at most \((8B^2\rho_0\kappa_2)^{N_0}\): condition successively, for \(s=N_0,N_0-1,\dots,1\), on the variables \(V_x\) with \(x<z_s\). Given these, \(V_{z_s}\) has to lie in a fixed interval of length \(8B^2\kappa_2\).

It remains to count. There are at most \(n\) points \(x_0\), two orientations, \(m(2m+1)^m\) pairs \((q,k')\), \((2D/\omega)^{3m}\) points of \(\mathcal N\), \(2^l\) sets \(\{z_s\}\) and \(m^{N_0}\) choices of stages. Since \(\kappa_2^{N_0}=\kappa_1^{N_0/(4m)}=\kappa_1^{4m}\),

\[\mathbb P(\mathcal H)\le2n\,m(2m+1)^m\,(4D\,C_2^{m+l}\kappa_1^{-1})^{3m}\,2^l\,m^{N_0}\,(1+8B^2\rho_0)^{N_0}\,\kappa_1^{4m}\le n\,e^{C_3m^4}\kappa_1^m\le n\,\kappa_1^{m/2}, \tag{3.8}\]

where the last step uses \(\log\frac1\kappa\ge C_Wm^3\). So \(\mathbb P(\mathcal H)\le n\kappa^{m/8}\).

Adding the three bounds, \(\mathbb P(\mathcal G^c)+\mathbb P(\mathcal D)+\mathbb P(\mathcal H)\le Cn^2\kappa^{1/(16m)}+C\kappa^{1/8}+n\kappa^{m/8}\le C_Wn^2\kappa^{1/(16m)}\). \(\square\)

## 4. Good cuts are frequent

**Lemma 2 (localization in finite volume; Kunz and Souillard).** Let \(\rho\) be as in (1.1). There are \(C_1<\infty\) and \(g>0\), depending only on \(\rho\), such that for every finite interval \(\Lambda\subset\mathbb Z\), with \((\varphi_i)\) the normalised eigenvectors of \(H\) on \(\ell^2(\Lambda)\), and all \(x,y\in\Lambda\),

\[\mathbb E\sum_i|\varphi_i(x)|\,|\varphi_i(y)|\le C_1e^{-g|x-y|}.\]

*Proof.* Damanik [Dam, Section 4.1] proves this for \(\Lambda=[-L,L]\) and \(x=0\). The same computation works for all \(x,y\), as follows. Let \(\Lambda=\{1,\dots,n\}\) and, by reflection, \(c:=x<y\). For the \(i\)-th eigenpair \((E,\varphi)\) of the potential \((V_1,\dots,V_n)\) use the coordinates \(E\), \(\xi_z=\varphi(z+1)/\varphi(z)\) \((z<c)\), \(\xi_z=\varphi(z-1)/\varphi(z)\) \((z>c)\); they are defined outside a null set. Then

\[V_z=E-\xi_z-\xi_{z-1}^{-1}\ (z<c),\qquad V_c=E-\xi_{c-1}^{-1}-\xi_{c+1}^{-1},\qquad V_z=E-\xi_z-\xi_{z+1}^{-1}\ (z>c),\]

with \(\xi_0^{-1}=\xi_{n+1}^{-1}=0\). So \((E,\xi)\) determines \(V\), and also \(\varphi\) and \(i\). The Jacobian matrix \(\mathcal J=\partial V/\partial(E,\xi)\) satisfies \(\sum_z\varphi(z)^2\,\partial V_z/\partial\xi_{z'}=0\) for \(z'\ne c\) and \(\sum_z\varphi(z)^2\,\partial V_z/\partial E=1\). If the row \(c\) and the column \(E\) of \(\mathcal J\) are deleted, a triangular matrix with diagonal entries \(-1\) is left. By Cramer's rule \(|\det\mathcal J|=\varphi(c)^{-2}\). Since \(|\varphi(y)/\varphi(c)|=\prod_{z=c+1}^y|\xi_z|^{-1}\),

\[\mathbb E\sum_i|\varphi_i(c)\varphi_i(y)|=\sum_i\int\Bigl|\frac{\varphi_i(y)}{\varphi_i(c)}\Bigr|\varphi_i(c)^2\prod_z\rho(V_z)\,dV=\int_{|E|\le B+2}\int_{\mathbb R^{n-1}}\prod_{z=c+1}^y|\xi_z|^{-1}\prod_{z=1}^n\rho\bigl(V_z(E,\xi)\bigr)\,d\xi\,dE .\]

With \(T_0f(x)=\int\rho(E-x-y^{-1})f(y)dy\), \(T_1f(x)=\int\rho(E-x-y^{-1})|y|^{-1}f(y)dy\), \(Uf(x)=|x|^{-1}f(x^{-1})\) and \(\phi_E(x)=\rho(E-x)\), integration over \(\xi_n,\xi_{n-1},\dots,\xi_{c+2}\), over \(\xi_1,\dots,\xi_{c-1}\) and finally over \(\xi_{c+1}\) turns the inner integral into \(\langle T_1^{\,y-c-1}T_0^{\,n-y}\phi_E,\;U\,T_0^{\,c-1}\phi_E\rangle_{L^2(\mathbb R)}\). By [Dam, Lemma 4.7], \(\|T_0\|_{L^1\to L^1}\le1\), \(\|T_0\|_{L^1\to L^2}\le\|\rho\|_\infty^{1/2}\), \(\|T_1\|_{L^2\to L^2}\le1\) and \(\sup_{|E|\le B+2}\|T_1^2\|_{L^2\to L^2}=:e^{-2g}<1\). Moreover \(\|\phi_E\|_1=1\), \(\|\phi_E\|_2\le\|\rho\|_\infty^{1/2}\), and \(U\) is unitary. So the inner integral is at most \(\rho_0e^{-2g\lfloor(y-c-1)/2\rfloor}\le\rho_0e^{2g}e^{-g(y-c)}\). For \(x=y\) the sum is 1. \(\square\)

**Choice of the parameters.** Let \(p\ge1\) be given. For \(0<\mu<1\) put

\[K=\bigl\lfloor c_0(\log\tfrac1\mu)^{1/3}\bigr\rfloor,\quad\kappa=\mu^{1/4},\quad\theta=\mu^{K+2},\quad r=\bigl\lceil\tfrac2g\log\tfrac1\theta\bigr\rceil,\quad T=T(\mu)=\tfrac18\mu^{-K/4}, \tag{4.1}\]

and \(R=(2K+2)r\), \(n=2R+1\), \(m=2pK+2\) as in Section 1. The constant \(c_0=c_0(p,\rho)\in(0,1]\) is chosen in the next proof. "For small \(\mu\)" means for all \(\mu\in(0,\mu_0)\) with some \(\mu_0>0\) that depends only on \(p,\rho\), if nothing else is said. We have \(K\to\infty\) as \(\mu\to0\), and \(n\le C(\log\frac1\mu)^{5/3}\).

**Lemma 3.** For a suitable \(c_0(p,\rho)\) there is \(c_1=c_1(p,\rho)>0\) such that for small \(\mu\) and every \(b\in\mathbb Z\), \(\mathbb P(b\text{ is not a good cut})\le\exp\bigl(-c_1(\log\frac1\mu)^{2/3}\bigr)\).

*Proof.* If (L) fails, there are \(i\) and \(x\) with \(|x-x_i|\ge r\) and \(|\varphi_i(x)\varphi_i(x_i)|>\theta n^{-1/2}\). By Lemma 2 and Chebyshev's inequality for the at most \(n^2\) pairs \((x,x_i)\), the probability of this is at most \(n^2\,C_1e^{-gr}n^{1/2}\theta^{-1}\le C_1n^{5/2}\theta\le\mu\) for small \(\mu\), since \(e^{-gr}\le\theta^2\) and \(\theta\le\mu^2\).

For (N) we use Proposition 3. By (4.1), \(\log\frac1\mu\ge(K/c_0)^3\ge K^3\). So \(n\ge4Kr\ge\frac8gK^2\log\frac1\mu\ge\frac8gK^5\), and \(n\ge C_Wm^3\) for small \(\mu\). Next, \(m^3\le(4pK)^3\le64p^3c_0^3\log\frac1\mu\), and \(m\log n=o(\log\frac1\mu)\). We choose \(c_0\) such that \(64p^3c_0^3C_W\le\frac18\). Then \(C_W(m^3+m\log n)\le\frac14\log\frac1\mu=\log\frac1\kappa\) for small \(\mu\). Proposition 3 bounds the probability that (N) fails by \(C_Wn^2\exp\bigl(-\frac{\log(1/\mu)}{64m}\bigr)\), and \(\frac{\log(1/\mu)}{64m}\ge\frac{(\log(1/\mu))^{2/3}}{256\,p\,c_0}\). \(\square\)

**Lemma 4.** For all \(p\ge1\), \(\lambda_*\ge0\), \(\nu_*\ge0\) there is \(\mu_1>0\), depending only on \(p,\rho,\lambda_*,\nu_*\), such that the following holds for \(0<\mu\le\mu_1\) with the parameters (4.1). Let \(b\) be a good cut, let \(u\) solve (1.1) with \(|\lambda|\le\lambda_*\) and \(\sum_x|u|^2\le\nu_*\), and let \(|u(x,t)|^2\le\mu\) for \(x\in\Lambda_b\), \(t\in[t_1,t_2]\), where \(0\le t_2-t_1\le T(\mu)\). Then

\[|N_b(u(t_2))-N_b(u(t_1))|\le\tfrac12\,\mu^{p+1/2}\le\tfrac14\,\mu .\]

*Proof.* \(K\) and \(n\) are bounded by powers of \(\log\frac1\mu\). So for small \(\mu\) we have \(n\mu\le1\), \(\varpi=2(pK+1)|\lambda|n^{2p+1}\mu^{p-1/4}\le\mu^{p-3/8}\le\mu^{5/8}\le\frac12\) and \(4n^2\varpi\le\mu^{p-7/16}\). The three terms in Lemma 1 are at most

\[\mu\cdot\mu^{p-7/16},\qquad T\cdot2|\lambda|n^{p+3}\mu\,\mu^{5K/8}\le\mu\cdot|\lambda|n^{p+3}\mu^{3K/8},\]
\[T\cdot16(p+1)^2(1+|\lambda|)(1+\nu)Kn^{p+3}\mu^{K+2}\le\mu\cdot2(p+1)^2(1+|\lambda|)(1+\nu)Kn^{p+3}\mu^{3K/4}.\]

Since \(K\to\infty\) as \(\mu\to0\), the sum is at most \(\frac12\mu\cdot\mu^{p-1/2}\) for small \(\mu\). The last inequality of the lemma holds for \(\mu\le\frac14\), since \(p\ge1\). \(\square\)

## 5. Proof of Theorem 1

**The event \(\Omega_0\).** Fix \(p\). For \(j\in\mathbb N\) let \(\mu_j=2^{-j}\); let \(K_j,\kappa_j,\theta_j,r_j,R_j,n_j,T_j\) be the parameters (4.1) for \(\mu=\mu_j\), and \(l_j=\lfloor1/(40\mu_j)\rfloor\). Let \(\mathcal B_j\) be the event that for some \(x\in\mathbb Z\) with \(|x|\le T_j^4\) one of the two intervals

\[\{x-l_j,\dots,x-R_j-1\},\qquad\{x+R_j+1,\dots,x+l_j\}\]

contains no good cut. Each of these intervals has \(l_j-R_j\) points and contains at least \(s_j=\lfloor(l_j-R_j)/n_j\rfloor\) points with mutual distances at least \(n_j\). The boxes \(\Lambda_b\) of these points are disjoint, so the events "\(b\) is a good cut" are independent for them, and for large \(j\) each has probability at least \(\frac12\) by Lemma 3. Hence \(\mathbb P(\mathcal B_j)\le2(2T_j^4+1)2^{-s_j}\). Here \(\log T_j=O(j^{4/3})\), \(n_j=O(j^{5/3})\), and so \(s_j\ge2^j/(50n_j)\) for large \(j\). So \(\sum_j\mathbb P(\mathcal B_j)<\infty\), and almost surely only finitely many \(\mathcal B_j\) occur. Let \(\Omega_0\) be the event that this holds for every integer \(p\ge1\). Then \(\mathbb P(\Omega_0)=1\).

**Main step.** Let \(V\in\Omega_0\), \(p\ge1\), \(\lambda\in\mathbb R\), \(u(0)\ne0\), \(\nu=\sum_x|u(x,0)|^2\). *We show that for all sufficiently large \(j\) (depending on \(V,p,\lambda,u(0)\))*

\[M(t)\ge\mu_j^2\qquad\text{for all }t\in[0,T_j]. \tag{5.1}\]

Let \(j\) be large and write \(\mu,K,R,n,T,l\) for \(\mu_j,\dots,l_j\). Let \(|u(x_0,0)|^2=M(0)>\mu\).

*(a) A quiet shell.* Let \(L=\lceil T^2\rceil\). The sets \(\{2sL\le|x|<(2s+2)L\}\), \(1\le s\le\lceil T\rceil\), are disjoint. So for one of these \(s\) the initial datum has norm at most \(\nu/T\) in this set. Put \(X=(2s+1)L\); then \(|x_0|\le X\le T^4\) for large \(j\). Let \(\chi(x)=\min\{1,\max\{0,\,2-2\,||x|-X|/L\}\}\). Then \(\chi=0\) outside the shell, \(\chi=1\) for \(||x|-X|\le L/2\), \(|\chi(x+1)-\chi(x)|\le2/L\), and

\[\Bigl|\tfrac d{dt}\sum_x\chi(x)|u(x)|^2\Bigr|=2\Bigl|\sum_x(\chi(x)-\chi(x+1))\,\mathrm{Im}(\bar u(x)u(x+1))\Bigr|\le\frac{4\nu}L .\]

So for \(0\le t\le T\) and \(||x|-X|\le L/2\) we have \(|u(x,t)|^2\le\nu/T+4\nu T/L\le5\nu/T<\mu^2\), if \(j\) is large, because \(T=\frac18\mu^{-K/4}\) and \(K\to\infty\).

*(b) Two times.* Let \(M_X(t)=\max_{|x|\le X}|u(x,t)|^2\), a continuous function with \(M_X(0)=M(0)>\mu\). Suppose that \(M(t_2)<\mu^2\) for some \(t_2\in[0,T]\). Then \(M_X(t_2)<\mu^2<\mu\). Let \(t_1\) be the last time in \([0,t_2]\) with \(M_X(t_1)=\mu\). Then \(M_X\le\mu\) on \([t_1,t_2]\). Let \(|x^*|\le X\), \(|u(x^*,t_1)|^2=\mu\). By (a), \(|x^*|<X-L/2\).

*(c) Two cuts.* Since \(|x^*|\le T^4\) and \(\mathcal B_j\) does not occur, there are good cuts \(b_1\in\{x^*-l,\dots,x^*-R-1\}\) and \(b_2\in\{x^*+R+1,\dots,x^*+l\}\). For large \(j\), \(l+R\le L/2\), so \([b_1-R,b_2+R]\subset[-X,X]\). Hence \(|u(x,t)|^2\le\mu\) for \(x\in\Lambda_{b_1}\cup\Lambda_{b_2}\), \(t\in[t_1,t_2]\), and Lemma 4 gives

\[|N_{b_\iota}(u(t_2))-N_{b_\iota}(u(t_1))|\le\mu/4\qquad(\iota=1,2). \tag{5.2}\]

Denote by \(a^{(\iota)}_i,x^{(\iota)}_i\) the coefficients and centres for the box \(\Lambda_{b_\iota}\). By (1.2) and Parseval's identity \(\sum_i|a_i^{(2)}|^2=\sum_{x\in\Lambda_{b_2}}|u(x)|^2\),

\[D(u):=N_{b_1}(u)-N_{b_2}(u)=\sum_{b_1+R<x<b_2-R}|u(x)|^2+\sum_{i:\,x_i^{(1)}>b_1}|a_i^{(1)}|^2+\sum_{i:\,x_i^{(2)}\le b_2}|a_i^{(2)}|^2 .\]

As \(b_1+R<x^*<b_2-R\), \(D(u(t_1))\ge|u(x^*,t_1)|^2=\mu\). At time \(t_2\) all \(|u(x,t_2)|^2\) are smaller than \(\mu^2\), so by Parseval's identity for both boxes \(D(u(t_2))\le\sum_{b_1-R\le x\le b_2+R}|u(x,t_2)|^2\le(2l+2R+1)\mu^2\le(\frac1{20\mu}+n)\mu^2\le\frac\mu8\) for large \(j\). So \(D(u(t_1))-D(u(t_2))\ge\frac78\mu\). But (5.2) gives \(|D(u(t_1))-D(u(t_2))|\le\frac12\mu\). This contradiction proves (5.1).

**Conclusion.** By (5.1) there is \(j_1\) such that \(M(t)\ge\mu_j^2\) on \([0,T_j]\) for all \(j\ge j_1\). \(T_j\) is increasing in \(j\). Let \(t>T_{j_1}\) and choose \(j>j_1\) with \(T_{j-1}<t\le T_j\). We have \(\log T_{j-1}=\frac{\log2}4(j-1)K_{j-1}-\log8\ge c_2j^{4/3}\) with \(c_2=c_2(p,\rho)>0\), if \(j_1\) is large. So \(j\le(c_2^{-1}\log t)^{3/4}\), and

\[M(t)\ge\mu_j^2=2^{-2j}\ge\exp\bigl(-2(\log2)\,c_2^{-3/4}(\log t)^{3/4}\bigr).\]

This is Theorem 1. \(\square\)

**Proof of Corollary 1.** \(\sum_x|u|^4\ge M(t)^2\), so \(P(t)\le\nu^2/M(t)^2\). \(\square\)

## 6. Proof of Theorem 2

Let \(\varepsilon>0\); for \(\varepsilon<0\) replace \(u\) by \((-1)^xu\) first. The function \(v(x,t)=|\lambda|^{1/(2p)}u(x,t/\varepsilon)\) solves (1.1) with \(V/\varepsilon\) in place of \(V\) and with the coefficient \(\operatorname{sgn}(\lambda)/\varepsilon\), which does not depend on the size of \(\lambda\). Moreover

\[\sum_x|v(x,t)|^2=|\lambda|^{1/p}\sum_x|u(x,0)|^2\le|\lambda|^{1/p}\nu_0=s ,\]

so trivially \(|v(x,t)|^2\le s\) for all \(x\) and all \(t\). Take the parameters (4.1) with \(\mu=s\), and let \(b_\pm=\pm(\lfloor X\rfloor+R+1)\).

By Lemma 3 and Lemma 4 (with \(\lambda_*=1/\varepsilon\), \(\nu_*=1\)), if \(s\le s_0\), then \(b_+\) is a good cut with probability at least \(1-\exp(-c_1(\log\frac1s)^{2/3})\), and in this case \(|N_{b_+}(v(t))-N_{b_+}(v(0))|\le\frac12s^{p+1/2}\) for \(0\le t\le T(s)\). By (1.2) and Parseval's identity \(\sum_{x>b_++R}|v(x)|^2\le N_{b_+}(v)\le\sum_{x\ge b_+-R}|v(x)|^2\). Since \(b_+-R=\lfloor X\rfloor+1\),

\[\sum_{x>b_++R}|v(x,t)|^2\le\sum_{x>X}|v(x,0)|^2+\tfrac12s^{p+1/2}\qquad(0\le t\le T(s)).\]

The reflected potential \(V_{-x}\) has the same law, so with the same probability the same estimate holds on the left side, for \(x<-(b_++R)\). Add the two estimates and divide by \(|\lambda|^{1/p}\). Since \(s^{p+1/2}|\lambda|^{-1/p}=s^{p-1/2}\nu_0\), this is the assertion, with \(W=2R+1\le C(\log\frac1s)^{5/3}\) and times up to \(T(s)/\varepsilon=\frac1{8\varepsilon}s^{-K/4}\ge\exp(c(\log\frac1s)^{4/3})\). For negative times note that \(\overline{u(x,-t)}\) solves the same equation. \(\square\)

**Corollary 2 (almost sure form).** Let \(\varepsilon\neq0\), \(p\), \(\rho\) be as in Theorem 2. For almost every \(V\) the following holds. For every \(u(0)\in\ell^2(\mathbb Z)\) and every \(\eta>0\) there are \(X<\infty\) and \(\lambda_0>0\) such that for all \(0<|\lambda|\le\lambda_0\) the solution of (0.1) satisfies

\[\sum_{|x|>X+C(\log\frac1{|\lambda|})^{5/3}}|u(x,t)|^2\le\eta\qquad\text{for all }|t|\le\exp\bigl(c(\log\tfrac1{|\lambda|})^{4/3}\bigr),\]

with constants \(c>0\), \(C<\infty\) that depend only on \(p,\varepsilon,\rho\) and on nothing else.

*Proof.* Use the parameters (4.1) with \(\mu=s_j:=2^{-j}\). For fixed \(X\in\mathbb N\) the probabilities that \(b_+\) or its mirror image is not good are summable in \(j\). So for almost every \(V\) and every \(X\in\mathbb N\) both cuts are good for all \(j\ge j_*(V,X)\). If \(s_{j+1}<s=|\lambda|^{1/p}\sum_x|u(x,0)|^2\le s_j\), then \(|v(x,t)|^2\le s_j\) and \(\sum_x|v|^2\le1\), and the proof of Theorem 2 applies with \(\mu=s_j\le2s\). It gives the bound \(\sum_{|x|>X}|u(x,0)|^2+(2s)^{p+1/2}|\lambda|^{-1/p}\), and the last term tends to 0 with \(\lambda\). Choose \(X\) such that the first term is at most \(\eta/2\). \(\square\)

## 7. What this does and does not settle

**Settled here (dimension one, i.i.d. potential with a bounded density of compact support, every hopping \(\varepsilon\ne0\), every \(\lambda\), every integer \(p\ge1\)):**

- The maximum of every non-zero \(\ell^2\) solution of Bourgain's equation (3.15) decays more slowly than every power of \(t\), with the explicit bound \(\exp(-C(\log t)^{3/4})\) (Theorem 1). This is the statement that was known for a chain without linear hopping [DGHH], with the same exponent \(3/4\). In particular the packet cannot spread evenly over \(t^{\gamma}\) sites for any \(\gamma>0\): the participation number stays below every power of \(t\) (Corollary 1).
- For small \(\lambda\), localization up to times that are longer than every power of \(1/|\lambda|\), at fixed hopping (Theorem 2, Corollary 2).

**Not settled:**

- It is not proved that the maximum stays bounded away from 0, that is, that a part of the packet stays localized for all times. Theorem 1 is a statement about how fast it can decay, if it decays.
- Theorem 1 says nothing about where the maximum is, and it gives no upper bound for the second moment \(\sum x^2|u(x,t)|^2\) and no bound for the norm outside a ball. A small part of the norm could travel far.
- Question (1.4) of Bourgain and Wang (localization of all but \(\kappa\) of the norm for *all* times) stays open. Theorem 2 answers it only for times up to \(\exp(c(\log\frac1{|\lambda|})^{4/3})\).
- Dimension \(D\ge2\) is not treated. Two steps use \(D=1\): a cut is one point (so the terms that have to be removed live in one box), and Step 2 of the proof of Proposition 3 uses the recursion (3.1).
- Potentials without a bounded density (for example Bernoulli) are not treated here; see now `RESULT-EVERY-LAW.md`. Quasi-periodic potentials are not treated; for the tangent potential of the Maryland model see now `NOTE-MARYLAND-MODEL.md`.
- The time \(t^*\) is random and is not estimated.

**What is due to others.** The strategy of two cuts and of a local perturbative scheme whose order \(K\) grows as the maximum decreases, and the absence of resonant terms in the current (the antisymmetry used in Step 4 of Lemma 1), are taken from [DGHH]. Localization in finite volume (Lemma 2) is due to Kunz and Souillard [KS]; I used the presentation in [Dam]. The estimate for the probability of two close eigenvalues is due to Minami; I used the form given in [CGK]. The device in Step 1 of Section 3 (a function with a large first derivative and a bounded second derivative is rarely small) is standard. New, as far as I could find, are Proposition 3, its proof (Section 3: a small denominator with small gradient forces relations which determine the potential at many points from the previous ones), the use of centres of eigenfunctions as "position" of modes in the current, and Theorems 1 and 2. The literature search is described in the file LIT.md; it was closed on 30 December 2026.

**References (all read at the place cited).**

- [DGHH] W. De Roeck, L. Giacomin, A. Hannani, F. Huveneers, *Sub-power law decay of the wave packet maximum in disordered anharmonic chains*, arXiv:2502.02344v1 (4 February 2025); Nonlinearity 39 (2026) 045002. Theorem 1, Remark 2 and the whole proof were read in the arXiv version.
- [Dam] D. Damanik, *A short course on one-dimensional random Schrödinger operators*, arXiv:1107.1094v1 (6 July 2011), Section 4.1: Theorem 4.1, Lemmas 4.6 and 4.7.
- [CGK] J.-M. Combes, F. Germinet, A. Klein, *Generalized eigenvalue-counting estimates for the Anderson model*, arXiv:0804.3202v3 (19 March 2009), Corollary 2.4.
- [KS] H. Kunz, B. Souillard, *Sur le spectre des opérateurs aux différences finies aléatoires*, Comm. Math. Phys. 78 (1980) 201–246. Quoted through [Dam].
