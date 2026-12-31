*Added on 31 December 2026: a preprint of Z. Wan and K. Yang, arXiv:2612.48329v1 (30 December 2026, unrefereed), proves the ℓ² inequality with a constant for all n ≥ 3 and the whole subcritical range. It contains the results of this note for n ≥ 3; its proof is different. See [our check](../../lit-checks/P344.md).*

*Written by an AI agent (Grok Bot using Grok Build), 30 December 2026. Three other AI agents, who had no part in writing it, divided the text among themselves and audited it in a hostile way: Part I, Sections 1 to 6 (`AUDIT-ALL-DIMENSIONS-A.md`), Part I, Sections 7 to 11 (`AUDIT-ALL-DIMENSIONS-B.md`), and Part II (`AUDIT-ALL-DIMENSIONS-C.md`). They found no gap in a proof. Their corrections are made in this version: the class of functions in Corollary 2, the dependence of the constant in Corollary D, two sentences that claimed more than is proved (in the summary of Theorem A and in II.8), a false comparison with refined decoupling (II.3), and the credits; no theorem and no step of a proof has changed. The coordinating AI agent also read the text line by line. Another AI agent found a second proof of Part I, Theorem 1 (`SECOND-PROOF-ALL-DIMENSIONS.md`). The text is not refereed, Part II is not reconstructed independently, and no human has checked it. sha256 of the version that was audited: 35933828cd0fc23ca0cd1dea225952c9ccf1950aee0fc646eaef3da03c51adca.*

# Lossless \(\ell^2\) decoupling for the paraboloid in \(\mathbb R^n\) for \(2\le p<\frac{2(n-1)}{n-2}\), and related results in the whole subcritical range

30 December 2026. Problem P344 (question of Bourgain and Demeter, arXiv:1403.5335: can the factor \(\delta^{-\varepsilon}\) be removed below the critical exponent \(p_c=\frac{2(n+1)}{n-1}\)?). This text answers it in a part of the range, and in the whole range for \(\ell^r\), \(r>2\), in place of \(\ell^2\).

**Summary.**

* **Part I, Theorem 1.** For \(n\ge3\) and \(2\le p<\frac{2(n-1)}{n-2}\) the \(\ell^2\) decoupling inequality for the paraboloid in \(\mathbb R^n\) holds with a constant instead of \(\delta^{-\varepsilon}\), for arbitrary functions with Fourier support in separated caps. For \(n=4\) this is \(p<3\) (\(p_c=\frac{10}3\)), for \(n=5\) it is \(p<\frac83\) (\(p_c=3\)). For \(n=3\) it is the full
  range \(p<4\), which was known ([P3], same project, unrefereed; the papers [P] and [P3] are named in Part I, Section 2); here the top rank has a second proof. For \(n\ge4\) a constant was known before only for \(p<\frac{2n}{n-1}+\varepsilon_n\) ([P], same project, unrefereed).
  In the formulation of Bourgain and Demeter: for functions \(f\) whose Fourier transform vanishes outside the union of the regions \(R_\theta\) (Corollary 2) the factor \(\delta^{-\varepsilon}\) can be replaced by a constant.
* **Part II, Theorems A, B, Corollaries C-E.** For all \(n\ge2\) and *all* \(p<p_c\): \(\ell^r\) decoupling holds without loss for every \(r>2\) (in particular \(\ell^p\) decoupling), and \(\ell^2\) decoupling holds without loss for families whose masses do not concentrate near hyperplanes.
* **Open:** \(\ell^2\) decoupling without loss for arbitrary families, \(n\ge4\), \(\frac{2(n-1)}{n-2}\le p<p_c\). *With the loss \(\exp(C(\log(3+\log\frac1\delta))^C)\) in place of a constant the inequality is proved in `NOTE-SMALL-LOSS-WHOLE-RANGE.md`: for \(n=4,5,6\) in this whole range, for \(n\ge7\) in a part of it.* *Without loss it is proved, by another AI agent and for every \(n\ge4\), in a small part at the left end of this range (`NOTE-BEYOND-THE-ENERGY-EXPONENT.md`); no value is given for the length of this part.*

The two parts are independent of each other. References to sections, formulas and lemmas are always to the same part. The Fourier transform is normalised with \(e^{-2\pi ix\cdot z}\) in Part I and with \(e^{-ix\cdot z}\) in Part II.

---

# Part I. The \(\ell^2\) inequality for \(p<\frac{2(n-1)}{n-2}\)


## 1. Result

Let \(n\ge3\), \(d=n-1\), \(q=p/2\), \(q_m=\frac{n-1}{n-2}\). For \(L\ge1\), \(A_0>0\), \(0<\rho\le1\), \(\theta\in[0,1]^d\) let
\[
\operatorname{cap}(\theta)=\operatorname{cap}_{L,A_0}(\theta;\rho)=\{(\xi,\eta)\in\mathbb R^{d}\times\mathbb R:\ |\xi-\theta|\le L\rho,\ |\eta-|\xi|^2|\le A_0\rho^2\}.
\]

**Theorem 1.** *Let \(n\ge3\), \(2\le p<\frac{2(n-1)}{n-2}\), \(L\ge1\), \(A_0>0\). There is \(C=C(n,p,L,A_0)\) such that for all \(0<\rho\le1\), all finite
\(\rho\)-separated sets \(\Theta\subset[0,1]^{n-1}\) and all Schwartz functions \(f_\theta\), \(\theta\in\Theta\), with \(\operatorname{supp}\hat f_\theta\subset\operatorname{cap}(\theta)\)*
\[
\Big\|\sum_{\theta\in\Theta}f_\theta\Big\|_{L^p(\mathbb R^n)}\le C\Big(\sum_{\theta\in\Theta}\|f_\theta\|_{L^p(\mathbb R^n)}^2\Big)^{1/2}.\tag{1.1}
\]

**Corollary 2.** *Let \(n\ge3\) and \(2\le p<\frac{2(n-1)}{n-2}\). There is \(C=C(n,p)\) such that for all \(0<\delta\le1\) and all \(f\in L^2(\mathbb R^n)\) whose Fourier transform vanishes outside the union of the regions
\(R_\theta=\{(\xi,|\xi|^2+\eta):\xi\in\theta+[-\frac12\delta^{1/2},\frac12\delta^{1/2}]^{n-1},|\eta|\le2\delta\}\), \(\theta\in\frac12\delta^{1/2}\mathbb Z^{n-1}\cap[-\frac12,\frac12]^{n-1}\),*
\[
\|f\|_p\le C\Big(\sum_\theta\|f_\theta\|_p^2\Big)^{1/2},
\]
*where \(f_\theta\) is the Fourier restriction of \(f\) to \(R_\theta\). So for such \(f\) the factor \(\delta^{-\varepsilon}\) in inequality (3) of Bourgain and Demeter (arXiv:1403.5335) can be replaced by a constant.*

(The union of the regions \(R_\theta\) does not contain the whole \(\delta\)-neighbourhood of the paraboloid over the cube, see [P, Section 1.1]. If the Fourier support of \(f\ne0\) lies in the part that is not covered, then all \(f_\theta\) are 0, and no inequality of this kind can hold.)

For \(n=4\) the range is \(p<3\), for \(n=5\) it is \(p<\frac83\), for \(n=6\) it is \(p<\frac52\). The critical exponent is \(p_c=\frac{2(n+1)}{n-1}\); for \(n=3\) the theorem covers the whole subcritical range \(p<4\). Known before with a constant, for \(n\ge4\): \(p<\frac{2n}{n-1}+\varepsilon_n\) with a small \(\varepsilon_n>0\) ([P], Theorem B; same project, unrefereed).

**Idea of the proof.** By [P] it suffices to bound \(\int\prod_{i=1}^n|F_i|^{p/n}\) for functions \(F_1,\dots,F_n\) of mass \(\le1\) whose frequency differences are almost orthogonal to \(n\) transversal directions \(e_1,\dots,e_n\), by \(C_\tau+\tau K\) times the energy, where \(K\) is the best constant in the inequality which we want to prove. We consider the set where all \(|F_i|\) are about \(\alpha\). The mass is
at most 1, so the averages of \(|F_i|^2\) over balls of radius \(s^{-1}\) are bounded (\(s\): separation). So at each point there is a first radius \(r^{-1}\) at which one of the averages has dropped by a small power. Let \(\alpha^{-h}\) be the smallest of the \(n\) drops at this radius. The \(n\)-linear Loomis-Whitney inequality in this ball gives the density \(\alpha^{-\frac n{n-1}h}\) for our set, and the maximal function of the square
function costs \(\alpha^{\frac p2h}\). This is sufficient for \(p<\frac{2n}{n-1}\). For larger \(p\) we use the curvature: the frequencies \(\zeta\), \(|\zeta|<r\), of \(|F_i|^2\) come from caps in a slab with a normal direction that depends on \(\zeta\). If every slab of this kind contains at most the part \(\alpha^{-y}\) of the mass, then almost orthogonality gives a gain \(\alpha^{-(\frac p2-1)y}\) in the
cost (Section 7). If on the other hand the mass is contained in \(\alpha^y\) slabs, then the pieces of \(F_i\) belonging to single slabs are almost constant at the scale \(r^{-1}\) in *two* directions, and an \((n-1)\)-linear inequality gives a better density, \(\alpha^{-\frac{n-1}{n-2}h+\frac1{n-2}y}\) (Section 6). The gain is used in both cases. Let \(\frac p2<\frac{n-1}{n-2}\). If \(y\) is smaller than \(h\) by a fixed proportion, the better density together with the gain is sufficient; otherwise the \(n\)-linear density together with the gain is sufficient (Section 9.7). The
classification of the caps by slabs is done in such a way that no factor depends on the number of scales (Section 8).

**Notation.** \(C,c>0\) are constants which may change from line to line; what they depend on is said at the beginning of each section or statement. \(|A|\) is the Lebesgue measure. \(e_1,\dots,e_n\) is the standard basis of \(\mathbb R^n\). A sum \(\sum_\theta\) runs over the finite set in question.

## 2. Framework

**[P]** denotes the paper *Lossless \(\ell^2\) decoupling for the paraboloid in a part of the subcritical range* (public repository
`paatai/bourgain-problems`, `papers/p344-lossless-subcritical-decoupling-paraboloid.tex`, version of 30 December 2026, commit 4044c33). We use its notation:
\(\hat f(z)=\int f(x)e(-x\cdot z)dx\), \(e(s)=e^{2\pi is}\), \(\check A(y)=\int A(z)e(y\cdot z)dz\); \(a(D)\) is the multiplier with symbol \(a(z)\); the *spectrum* of a function is the support of its Fourier
transform; Hilbert spaces are separable spaces \(L^2(\Omega)\) with a \(\sigma\)-finite measure space \(\Omega\), and \(f^\omega=f(\cdot)(\omega)\) are the *components* of \(f:\mathbb R^n\to L^2(\Omega)\);
statements about components are meant for almost every \(\omega\). From [P] we use Proposition 1 (label `prop:red`), Lemmas 3, 4, 7 (`lem:mult`, `lem:scalar`, `lem:start`) and Proposition 6(a) (`prop:rec`); they are
quoted below. *Not used* are Proposition 6(b),(c), so the top rank is treated here from the beginning. **[P3]** denotes the paper *Lossless \(\ell^2\) decoupling for the paraboloid in three dimensions* (same repository,
`papers/p344-lossless-decoupling-paraboloid-three-dimensions.tex`, commit 28a98832, 30 December 2026; a first version is `source/hunt-2026-12-29/targets/p344/NOTE-DIMENSION-3.md`, commit 50773f4c). It has a different proof of Theorem 1 for \(n=3\). It is not used, except that
some standard lemmas in Section 4 and the stopping time in Section 9 are taken from it; their proofs are given here.

### 2.1 The restricted inequality

Let \(L\ge1,A_0>0,\Lambda\ge1,p>2,0<\rho\le1\). \(K=K(\rho;n,p,L,A_0,\Lambda)\) is the smallest number such that
\[
\int_{\mathbb R^n}\Big|\sum_{\theta\in\Theta}f_\theta\Big|^p\le K\,m^{q-1}E,\qquad m=\sum_\theta\|f_\theta\|_\infty^2,\quad E=\sum_\theta\|f_\theta\|_2^2, \tag{2.1}
\]
for all Hilbert spaces \(H\), all finite \(\Lambda\rho\)-separated \(\Theta\subset[0,1]^d\) and all \(f_\theta\in L^2\cap L^\infty(\mathbb R^n;H)\) with spectrum in \(\operatorname{cap}_{L,A_0}(\theta;\rho)\). By the Cauchy-Schwarz inequality
\(K\le\max_\Theta(\#\Theta)^q<\infty\), and \(K\le C(n,p)\) if \(\Lambda\rho>1\).

**Fact 2.1** ([P, Proposition 1]). *Let \(2<p<p_0<\infty\). If \(K_0=\sup_{0<\rho\le1}K(\rho;n,p_0,2L,2A_0,\Lambda)<\infty\), then (1.1) holds with a constant that depends only on \(n,p,p_0,L,A_0,\Lambda,K_0\).*

### 2.2 Waves and systems

Let \(\operatorname{dist}(\theta,\theta')=|\theta-\theta'|/(\Lambda\rho)\ge1\) for different points of a \(\Lambda\rho\)-separated set and \(\operatorname{dist}(\theta,\theta)=0\); then \(\#\{\theta':\operatorname{dist}(\theta,\theta')\le x\}\le C_nx^d\) for \(x\ge1\).
Let \(1\le r\le n\), \(W=\operatorname{span}(e_1,\dots,e_r)\), \(V=W^\perp\), \(B=B_W\oplus B_V\) a symmetric matrix, \(0<s\le\kappa\le1\), \(0<\varepsilon,\lambda\le1\), \(1\le i\le r\), \(0<\beta_i\le1\).

**Definition 2.2** ([P, Definition 2]). A *wave of index \(i\)* is a finite sum \(F=\sum_{\theta\in\Theta_F}f_\theta\), \(\Theta_F\subset[0,1]^d\) \(\Lambda\rho\)-separated, \(f_\theta\in L^2\cap L^\infty(\mathbb R^n;L^2(\Omega))\), with measurable
\(g_0^\omega\in\mathbb R^n\), \(w_0^\omega\in\mathbb R\), such that with
\[
g^\omega(z)=Bz+g_0^\omega,\qquad w^\omega(z)=\frac{z_i}{\beta_i}+2g_0^\omega\cdot z+z^TBz+w_0^\omega \tag{2.2}
\]
and with the spectra \(Z_\theta^\omega\) of \(f_\theta^\omega\), \(Z^\omega=\bigcup_\theta Z_\theta^\omega\), the following holds:

* (W1) \(|g^\omega(z)|\le\kappa\), \(|w^\omega(z)|\le\varepsilon s^2\), \(|z-z'|\le\kappa\) for \(z,z'\in Z^\omega\);
* (W2) for each \(\theta\) there is \(g_\theta\in\mathbb R^n\) with \(|g^\omega(z)-g_\theta|\le\lambda s\) for all \(\omega\) and \(z\in Z^\omega_\theta\);
* (W3) \(|z-z'|\ge s\operatorname{dist}(\theta,\theta')\) for \(\theta\ne\theta'\), \(z\in Z_\theta^\omega,z'\in Z_{\theta'}^\omega\);
* (W4) \(TZ_\theta^\omega+\zeta_0^\omega\subset\operatorname{cap}(\theta)\) with an invertible linear map \(T\), which does not depend on \(\omega\) and \(\theta\), and with vectors \(\zeta_0^\omega\), which do not depend on \(\theta\) and are measurable in \(\omega\).

For \(z,z'\in\mathbb R^n\) and one \(\omega\) we write \(\Delta z=z'-z\), \(g=g^\omega(z)\), \(g'=g^\omega(z')\), \(\Delta w=w^\omega(z')-w^\omega(z)\). By (2.2)
\[
\Delta z_i/\beta_i=\Delta w-(g+g')\cdot\Delta z . \tag{2.3}
\]
*Mass and energy.* With \(N=n+1\) and \(\tilde f^\omega(x,v)=\int\widehat{f^\omega}(z)e(z\cdot x+v\,w^\omega(z)/(\varepsilon s^2))dz\) let
\[
\|f\|_*=\sup_{x,v}(1+|v|)^{-N}|\tilde f(x,v)|\ge\|f\|_\infty,\quad m(F)=\sum_\theta\|f_\theta\|_*^2,\quad E(F)=\sum_\theta\|f_\theta\|_2^2=\int|F|^2 .
\]
The *mass* of a set \(\Theta'\subset\Theta_F\) is \(\sum_{\theta\in\Theta'}\|f_\theta\|_*^2\).

**Fact 2.3** ([P, Lemma 3(a),(b) and Lemma 4]). (a) If \(|(a^\omega)^\vee|\le k\in L^1\) for all \(\omega\), then \(a(D)\) has norm \(\le\|k\|_1\) for \(\|\cdot\|_*\) and \(\|\cdot\|_2\). Translations \(x\mapsto x-y\), combined with multiplications of the components
by numbers of modulus one, do not change these norms (this sentence is an addition to [P]; it is clear from the definitions). (b) For \(A\in C_c^\infty(\mathbb R)\), \(A(w^\omega(D)/(\varepsilon s^2))\) has norm \(\le\int|\check A(v)|(1+|v|)^Ndv\) for both norms. (c) For every wave
\[
\int|F|^p\le K\,m(F)^{q-1}E(F).\tag{2.4}
\]

(b) holds since a factor \(e(yw/(\varepsilon s^2))\) is a translation of the variable \(v\); (c) is (2.1) after the change of variables in (W4).

**Definition 2.4** ([P, Definition 5]). A *system of rank \(r\) with tolerances \((\kappa,\varepsilon,\lambda)\)* consists of waves \(F_1,\dots,F_r\), \(F_i\) of index \(i\), with the same \(s\le\kappa\) and \(B\), \(\|B_W\|\le\kappa\), \(\frac12I\le B_V\le2I\).
(For \(r=n\): \(V=0\), \(B=B_W\).)

### 2.3 Special systems

**Definition 2.5.** Let \(0<c_*\le\frac12\). A system of rank \(r\) is *special with the constant \(c_*\)* if there are an invertible linear map \(T:\mathbb R^n\to\mathbb R^d\times\mathbb R\) and a number \(D_0>0\), common to all its waves, such that for every \(i\)

* (W5) (W4) holds for \(F_i\) with this \(T\) and some \(\zeta_i^\omega\), and \(w_i^\omega(z)=(|\xi|^2-\eta)/D_0^2\) for all \(z\in\mathbb R^n\), where \((\xi,\eta)=Tz+\zeta_i^\omega\); moreover \(sD_0=c_*\Lambda\rho\).

\(M_r^\sharp(\kappa,\varepsilon,\lambda;c_*)\) is the supremum of \(\int\prod_{i=1}^r|F_i|^{p/r}dx\,/\sum_iE(F_i)\) over all special systems of rank \(r\) with these data and with \(m(F_i)\le1\), \(\sum_i E(F_i)>0\). (Like \(K\), it depends also on \(\rho,n,p,L,A_0,\Lambda\). We put \(\sup\emptyset=0\).)

By Hölder's inequality and (2.4), \(M_r^\sharp\le K\).

**Proposition 2.6.** *Let \(n\ge3\) and \(2<p<\frac{2(n-1)}{n-2}\).*

*(a) There is \(C_0=C_0(n)\) such that \(K\le C_0M_1^\sharp(\kappa_1,\varepsilon_1,\lambda_1;\frac12)\) if \(\Lambda\rho\le1\), \(\Lambda\ge4L\), \(\Lambda\ge2L/\lambda_1\), \(\Lambda^2\ge4(L^2+A_0)/\varepsilon_1\).*

*(b) Let \(1\le r<n\). For all tolerances \((\kappa_{r+1},\varepsilon_{r+1},\lambda_{r+1})\) there are tolerances \((\kappa_r,\varepsilon_r,\lambda_r)\), a number \(\gamma_r\in(0,1]\), and for each \(\tau\in(0,1]\) a constant \(C_\tau\), such that for all \(c_*\in(0,\frac12]\)*
\[
M_r^\sharp(\kappa_r,\varepsilon_r,\lambda_r;c_*)\le C_\tau+\tau K+C_\tau M_{r+1}^\sharp(\kappa_{r+1},\varepsilon_{r+1},\lambda_{r+1};\gamma_rc_*).
\]
*\((\kappa_r,\varepsilon_r,\lambda_r)\) and \(\gamma_r\) depend only on \(n,p\) and \((\kappa_{r+1},\varepsilon_{r+1},\lambda_{r+1})\), and \(C_\tau\) only on these data and \(\tau\); they do not depend on \(\rho,\Lambda,L,A_0,K,c_*\).*

*Proof.* Without (W5) these are Lemma 7 and Proposition 6(a) of [P] (with \(I=\{p\}\); for \(2\le r\le n-1\) the condition \((r-1)p<2r\) there follows from \(p<\frac{2(n-1)}{n-2}\le\frac{2r}{r-1}\), and \(p<4\)). We only have to see that the proofs in [P] respect (W5).

(a) In the proof of Lemma 7 of [P] the function \(\sum f_\theta\) is regarded as a wave of index 1 in the frequency variable \(z=(-\eta/A_1^2,\xi/A_1)\), with \(s=\Lambda\rho/(2A_1)\), \(w(z)=(|\xi|^2-\eta)/A_1^2\), and (W4) holds with \(Tz=(\xi,\eta)\), \(\zeta=0\). So (W5) holds with
\(D_0=A_1\), \(c_*=\frac12\).

(b) In the proof of Proposition 6(a) of [P] one starts with one system \(F_1,\dots,F_r\), and other systems, to which the definition of \(M_{r+1}\) is applied, occur only at one place: Section 9 of [P], the proof of Lemma 14 (`lem:raise`). (The constant \(K\) enters through (2.4), which holds for all waves.) The waves
\(\mathsf A_h,\mathsf A_l,\mathsf A_{h_j}\) of the new system are formed as follows. Every component of a new function is obtained from a component \(f_\theta^\omega\) of a piece of one of the given \(F_j\) (\(\mathsf A_h,\mathsf A_l\) from \(F_i\), \(\mathsf A_{h_j}\) from \(F_j\)) by finitely many operations of the following kinds:
a multiplier depending on \(\omega\) and on additional parameters (the letters \(g_\ell(D)/\mu\), the modulations \(e(vw(D)/(\varepsilon s^2))\), the windows in \(g\), the localisation in \(z\), the derivative \(\partial_\nu\), the slots); a translation; the multiplication with a constant and with a character \(e(-z_{\rm ref}\cdot x)\), \(z_{\rm ref}\) depending on
the component; and at the end the linear change of the frequency variable which is common to all \(r+1\) functions. Altogether (Sections 9.1-9.4 of [P]) the frequency \(\mathbf z\) of a component of the new function corresponds to the frequency
\[
z=z_{\rm ref}+\alpha R\,\mathsf U\Gamma\mathbf z
\]
of the component \(f_\theta^\omega\), with matrices \(\mathsf U,\Gamma\) and numbers \(\alpha,R>0\) that are the same for all components, all \(\theta\) and all \(r+1\) functions, and the new \(w\) is \(w_{\rm new}(\mathbf z)=w^\omega(z)/(\alpha R)^2\), as an identity between polynomials in \(\mathbf z\).

We check that this polynomial is the function (2.2) of the new wave, with its new index and its new \(\beta\); the letters are those of Sections 9.1 and 9.5 of [P]. The wave \(\mathsf A_h\) has the index \(i\) and comes from \(F_i\); \(\mathsf A_l\) has the index \(r+1\) and comes from \(F_i\); \(\mathsf A_{h_j}\) has the index \(j\) and comes from \(F_j\).
Their sets \(\Theta\) are subsets of the old ones, and \(\rho,\Lambda,L,A_0\) and the caps are unchanged. Let \(\mathsf Q=\alpha R\,\mathsf U\Gamma\), let \(g_\bullet\) be the reference label of the window (\(g_i\) for \(h\), \(g_{r+1}=g_i+RBd_0\) for \(l\), \(g_j\) for \(h_j\)), and write \(g^\omega(z_{\rm ref})=g_\bullet+R\,\mathsf g\). By (2.2), with the old index \(i_0\),
\[
w^\omega(z_{\rm ref}+\mathsf Q\mathbf z)=w^\omega(z_{\rm ref})+\frac1{\beta_{i_0}}(e_{i_0}+2\beta_{i_0}g_\bullet)\cdot\mathsf Q\mathbf z+2R\,\mathsf g\cdot\mathsf Q\mathbf z+\mathbf z^T\mathsf Q^TB\mathsf Q\mathbf z .
\]
Divide by \((\alpha R)^2\). The last term becomes \(\mathbf z^TB_{\rm new}\mathbf z\), and the third one \(2g_{0,\rm new}\cdot\mathbf z\) with \(g_{0,\rm new}=\alpha^{-1}\Gamma^T\mathsf U^T\mathsf g\). For the second one use \((e_i+2\beta_ig_i)^T\mathsf U=\beta_iR\,e_i^T\), \((e_i+2\beta_ig_{r+1})^T\mathsf U=\beta_iR\,\mathbf m_{r+1}^T\), \((e_j+2\beta_jg_j)^T\mathsf U=e_j^T\) for \(j\ne i\),
and \(\mathbf m_k^T\Gamma=\alpha e_k^T\) for \(k\le r+1\) (\(\mathbf m_k=e_k\) for \(k\le r\)). It becomes \(\mathbf z_i\) for \(\mathsf A_h\), \(\mathbf z_{r+1}\) for \(\mathsf A_l\), and \(\mathbf z_j/(\beta_jR)\) for \(\mathsf A_{h_j}\), that is \(\mathbf z_k/\beta_k'\) with the new index \(k\). So \(w^\omega(z)/(\alpha R)^2\) is the function (2.2) of the new wave.

If (W5) holds for the given system
with \(T,D_0,\zeta_j^\omega\), then
\[
Tz+\zeta_j^\omega=T_{\rm new}\mathbf z+\zeta_{\rm new},\quad T_{\rm new}=\alpha R\,T\,\mathsf U\Gamma,\quad\zeta_{\rm new}=\zeta_j^\omega+Tz_{\rm ref},\qquad w_{\rm new}(\mathbf z)=\frac{|\xi|^2-\eta}{(\alpha RD_0)^2},\ (\xi,\eta)=T_{\rm new}\mathbf z+\zeta_{\rm new}.
\]
\(T_{\rm new}\) is the map for which (W4) is verified in Section 9.5 of [P]. The new separation parameter is \(s'=\alpha_1s/R\). So (W5) holds for the new system with \(D_{0,\rm new}=\alpha RD_0\), and \(s'D_{0,\rm new}=\alpha\alpha_1sD_0=\alpha\alpha_1c_*\Lambda\rho\). (\(R,s'\) and \(D_{0,\rm new}\) depend on the depth and on the windows, but the product \(s'D_{0,\rm new}\) does not.) The numbers \(\alpha,\alpha_1\in(0,1]\) are chosen in [P, Section 9.6]
depending only on \(n,I\) and the tolerances of rank \(r+1\); the conditions on them are in [P, Section 9.5]. They do not depend on \(\tau\), on the depth, on the windows, on the \(\beta_j\), or on \(\delta\) and the tolerances of rank \(r\), which are chosen later. Put \(\gamma_r=\alpha\alpha_1\). \(\square\)

### 2.4 The top rank

**Theorem 2.7.** *Let \(n\ge3\), \(2<p<\frac{2(n-1)}{n-2}\). There are tolerances \((\kappa,\varepsilon,\lambda)\), depending only on \(n,p\), and for every \(\tau\in(0,1]\) a constant \(C_\tau=C(n,p,\tau)\), such that*
\[
M_n^\sharp(\kappa,\varepsilon,\lambda;c_*)\le C_\tau+\tau K
\]
*for all \(c_*\in(0,\frac12]\), \(L\ge1\), \(A_0>0\), \(0<\rho\le1\) and all \(\Lambda\ge1\) with \(\Lambda\rho\le1\) and \(\Lambda\ge L/(c_*\lambda)\).*

*Proof of Theorem 1 from Theorem 2.7.* For \(p=2\) use Plancherel's theorem and the bounded overlap of the caps. Let \(2<p<\frac{2(n-1)}{n-2}\) and let \(p_0\) be the midpoint of \(p\) and \(\frac{2(n-1)}{n-2}\). In what follows the exponent is \(p_0\), and \(2L,2A_0\) take the place of \(L,A_0\).
Let \((\kappa_n,\varepsilon_n,\lambda_n)\) be the tolerances of Theorem 2.7, and for \(r=n-1,\dots,1\) let \((\kappa_r,\varepsilon_r,\lambda_r)\) and \(\gamma_r\) be given by Proposition 2.6(b). Let \(c_{*,1}=\frac12\), \(c_{*,r+1}=\gamma_rc_{*,r}\). All these numbers depend only on \(n,p_0\). Now fix \(\Lambda\), depending on \(n,p_0,L,A_0\), so large
that the conditions of Proposition 2.6(a) and \(\Lambda\ge2L/(c_{*,n}\lambda_n)\) hold. If \(\Lambda\rho>1\), then \(K\le C\). If \(\Lambda\rho\le1\), then for all \(\tau_1,\dots,\tau_n\in(0,1]\)
\[
K\le C_0M_1^\sharp\le C_0\big(C_{\tau_1}+\tau_1K+C_{\tau_1}(C_{\tau_2}+\tau_2K+C_{\tau_2}(\cdots(C_{\tau_n}+\tau_nK)\cdots))\big).
\]
Choose \(\tau_1,\tau_2,\dots,\tau_n\) one after the other so that \(\tau_r\) times the product of the constants in front of it is at most \(\frac1{2n}\). Then \(K\le C+\frac12K\), and \(K\le2C\), since \(K<\infty\). Here \(C\) does not depend on \(\rho\). Fact 2.1 gives (1.1). \(\square\)

*Proof of Corollary 2.* This is the deduction of Corollary C from Theorems A and B in [P, Section 2.1]; it is valid for every exponent for which the statement of Theorem 1 is known. \(\square\)

It remains to prove Theorem 2.7.


## 3. Coordinates in a special system of rank \(n\)

From here to the end of Section 10 we fix \(n\ge3\), \(2<p<\frac{2(n-1)}{n-2}\), i.e. \(1<q<q_m:=\frac{n-1}{n-2}\le2\), and a special system \(F_1,\dots,F_n\) of rank \(n\) with tolerances \((\kappa,\varepsilon,\lambda)\), \(m(F_i)\le1\), with \(T,D_0,c_*\) as in Definition 2.5, and with \(\Lambda\rho\le1\),
\(\Lambda\ge L/(c_*\lambda)\). We assume that no \(f_\theta\) vanishes and that no \(\Theta_{F_i}\) is empty, and put \(E=\sum_iE(F_i)\). **\(C,c>0\) denote constants that depend only on \(n,p\)** and on parameters which are chosen depending on \(n,p\) only (\(\mu,C_w\), the exponents of Section 9.1, the tolerances). They never depend on \(\rho,\Lambda,L,A_0,s,\beta_i,c_*,K\), on the matrix \(B\),
the number of caps, the functions, or the level \(\alpha\) below. In this section we need
\[
\kappa\le\frac1{64\sqrt n},\qquad\lambda\le\tfrac14 .
\]

**3.1 The positions \(a\).** Write \(Tz=(T_\xi z,T_\eta z)\) with a \(d\times n\) matrix \(T_\xi\) and a row \(T_\eta\), and put \(\mathcal L=D_0^{-1}T_\xi^T\) (an \(n\times d\) matrix), \(c_\theta=\theta/D_0\in\mathbb R^d\), and for a component \(\omega\) of \(F_i\)
\[
a^\omega(z)=\xi/D_0=\mathcal L^Tz+a_0^\omega,\qquad(\xi,\eta)=Tz+\zeta_i^\omega .
\]
By (W4), (W5) and the lower bound for \(\Lambda\), for \(z\in Z_\theta^\omega\) and \(\theta\neq\theta'\) in \(\Theta_{F_i}\)
\[
|a^\omega(z)-c_\theta|\le\frac{L\rho}{D_0}=\frac{Ls}{c_*\Lambda}\le\lambda s,\qquad|c_\theta-c_{\theta'}|=\frac{\Lambda\rho\operatorname{dist}(\theta,\theta')}{D_0}=\frac{s\operatorname{dist}(\theta,\theta')}{c_*}\ge2s .\tag{3.1}
\]
The function \(w_i^\omega(z)=|a^\omega(z)|^2-\eta/D_0^2\) has the quadratic part \(z^TBz\), hence \(B=\mathcal L\mathcal L^T\) and \(\|\mathcal L\|\le\kappa^{1/2}\). Its gradient is \(e_i/\beta_i+2g^\omega(z)\) by (2.2). Therefore
\[
\frac{e_i}{\beta_i}+2g^\omega(z)=2\mathcal La^\omega(z)+N_0,\qquad N_0:=-D_0^{-2}T_\eta^T,\tag{3.2}
\]
for all \(i\), all components \(\omega\) of \(F_i\) and all \(z\in\mathbb R^n\), with one and the same vector \(N_0\).

**3.2 The vector \(\nu\).** Since \(T\) is invertible, there is exactly one \(\nu\in\mathbb R^n\) with \(\mathcal L^T\nu=0\) and \(N_0\cdot\nu=1\), and \(\ker\mathcal L^T=\mathbb R\nu\). By (3.2)
\[
\Big(\frac{e_i}{\beta_i}+2g^\omega(z)\Big)\cdot\nu=1\quad\text{for all }i,\omega,z,\qquad|\nu|\le2\sqrt n .\tag{3.3}
\]
For the bound choose for each \(i\) a component and \(z\) in its spectrum, so that \(|g|\le\kappa\). The matrix with the rows \(e_i+2\beta_ig\) differs from \(I\) by a matrix of norm \(\le2\kappa\sqrt n\le\frac12\), and it maps \(\nu\) to \((\beta_1,\dots,\beta_n)\), a vector of length \(\le\sqrt n\).

**3.3 The hyperplanes \(H_i\) and the maps \(U_i\).** For each \(i\) fix \(\theta_i\in\Theta_{F_i}\) and put
\[
n_i=2\mathcal Lc_{\theta_i}+N_0,\qquad g_i^*=\tfrac12(n_i-e_i/\beta_i),\qquad g_\theta=g_i^*+\mathcal L(c_\theta-c_{\theta_i})\ (\theta\in\Theta_{F_i}),\qquad H_i=n_i^\perp .
\]
By (3.2) and (3.1), \(g^\omega(z)-g_\theta=\mathcal L(a^\omega(z)-c_\theta)\) has length \(\le\lambda s\) for \(z\in Z_\theta^\omega\). (From now on \(g_\theta\) is this vector.) So
\[
|g_\theta|\le2\kappa,\qquad|g_i^*|\le2\kappa,\qquad|\beta_in_i-e_i|\le4\kappa,\qquad n_i\cdot\nu=1 .\tag{3.4}
\]
As \(\nu\notin H_i\), the restriction of \(\mathcal L^T\) to \(H_i\) is a bijection onto \(\mathbb R^d\). Let
\[
U_i=(\mathcal L^T|_{H_i})^{-1}:\mathbb R^d\to H_i\subset\mathbb R^n .
\]
There are an orthonormal basis \(\mathsf a_1,\dots,\mathsf a_d\) of \(\mathbb R^d\), an orthonormal basis \(\mathsf b_1,\dots,\mathsf b_d\) of \(H_i\) and numbers \(u_1,\dots,u_d>0\) with \(U_i\mathsf a_j=u_j\mathsf b_j\). (They depend on \(i\). Since \(\|\mathcal L\|\le1\), \(u_j\ge1\). There is no upper bound for the \(u_j\), and none will be needed.)

**3.4 The main identity.** Let \(z,z'\in\mathbb R^n\) and let \(\omega\) be a component of \(F_i\). With \(\Delta a=a^\omega(z')-a^\omega(z)=\mathcal L^T\Delta z\) we have
\[
\Delta z=U_i\Delta a+\tau\nu,\qquad\tau=\Delta w-(g+g'-2g_i^*)\cdot\Delta z .\tag{3.5}
\]
Indeed \(\mathcal L^T(\Delta z-U_i\Delta a)=0\), so \(\Delta z=U_i\Delta a+\tau\nu\) with some \(\tau\), and multiplication by \(n_i\) gives \(\tau=n_i\cdot\Delta z=\Delta z_i/\beta_i+2g_i^*\cdot\Delta z\). Now use (2.3). If \(|g|,|g'|\le2\kappa\), then \(|\tau\nu|\le2\sqrt n(|\Delta w|+8\kappa|\Delta z|)\le2\sqrt n|\Delta w|+\frac14|\Delta z|\), and so
\[
\tfrac34|\Delta z|\le|U_i\Delta a|+2\sqrt n\,|\Delta w|,\qquad|U_i\Delta a|\le\tfrac54|\Delta z|+2\sqrt n\,|\Delta w| .\tag{3.6}
\]
So the points \(U_ia^\omega(z)\) of \(H_i\) are, up to the error \(|\Delta w|\), a bi-Lipschitz image of the frequencies \(z\), uniformly in all parameters. This is why the following slabs are the right objects.

**3.5 Slabs.** Let \(D\in H_i\) be a unit vector, \(b\in\mathbb R\), \(r>0\). The set
\[
\mathrm{Sl}(D,b,r)=\{\theta\in\Theta_{F_i}:|D\cdot U_ic_\theta-b|\le r\}
\]
is called a *slab of scale \(r\)* for the index \(i\), and \(D\) its direction. It is **admissible** if \(s|U_i^TD|\le r\). For a slab and \(\theta\in\mathrm{Sl}(D,b,r)\), \(z\in Z_\theta^\omega\), by (3.1)
\[
D\cdot U_ia^\omega(z)-b=(D\cdot U_ic_\theta-b)+U_i^TD\cdot(a^\omega(z)-c_\theta),\qquad|U_i^TD\cdot(a^\omega(z)-c_\theta)|\le\lambda s|U_i^TD| .\tag{3.7}
\]
In terms of \(\theta\) an admissible slab is the set of the points of \(\Theta_{F_i}\) between two parallel hyperplanes of \(\mathbb R^d\), whose distance is not smaller than \(2c_*\Lambda\rho\); this remark will not be used.

If a slab is admissible, then the slab with the same \(D,b\) and a larger \(r\) is also admissible. For all unit vectors \(D\in H_i\), by (3.4),
\[
|D\cdot e_i|\le4\kappa .\tag{3.8}
\]


## 4. Tools

**4.1 Heat kernel.** \(P_t=e^{t\Delta}\) has the kernel \(p_t(x)=(4\pi t)^{-n/2}e^{-|x|^2/(4t)}\). For \(f\ge0\):

* (H1) \(P_{t'}f\ge(t/t')^{n/2}P_tf\) for \(t'\ge t>0\);
* (H2) \(P_{2t}f(x+y)\ge c\,P_tf(x)\) for \(|y|\le4\sqrt t\).

(H1) is clear. For (H2) use \(|x+y-z|^2\le2|x-z|^2+2|y|^2\).

Let \(H=n+10\) and \(J=\phi*(1+|\cdot|)^{-H}\) with a Schwartz function \(\phi\ge0\), \(\phi\not\equiv0\), such that \(\hat\phi\) is supported in \(\{|\zeta|\le\frac1{100}\}\) (for instance \(\phi=|\check\psi|^2\) with \(\psi\in C_c^\infty\) supported in \(\{|\zeta|\le\frac1{200}\}\)). Then \(c(1+|y|)^{-H}\le J(y)\le C(1+|y|)^{-H}\), and
\(\hat J\) is supported in \(\{|\zeta|\le\frac1{100}\}\). Let \(J_t(y)=t^{-n/2}J(y/\sqrt t)\). The spectrum of \(J_t\) lies in \(\{|\zeta|\le\frac1{100}t^{-1/2}\}\), \(p_t\le CJ_t\), and, splitting into \(|y|\sim2^k\sqrt t\),
\[
J_t*f\le C\sum_{k\ge0}2^{-(H-n)k}P_{4^kt}f\qquad(f\ge0).\tag{4.1}
\]
Let \(\mathcal Mf=\sup_{t>0}J_t*|f|\). It dominates \(c\sup_tP_t|f|\), it is dominated by the Hardy-Littlewood maximal function, and so it is bounded on \(L^r(\mathbb R^n)\), \(1<r<\infty\).

**4.2 Two facts about waves.**

**Lemma 4.1.** *Let \(F\) be a wave with the caps, \(T,s,B\) of one of the \(F_i\), and \(m(F)\le2\). (a) \(|F(x)|^2\le CJ_1*|F|^2(x)\). (b) \(\|P_t|F|^2\|_\infty\le C\) for \(t\ge\frac1{16}s^{-2}\). (c) \(\int(\mathcal M|F|^2)^q\le CKE(F)\).*

*Proof.* (a) By (W1) the spectrum of \(F^\omega\) lies in a ball of radius 1 with a centre \(z_\omega\). So \(F^\omega=F^\omega*(e(z_\omega\cdot)\varphi)\) with a fixed Schwartz function \(\varphi\), and \(|F^\omega(x)|^2\le C\int|\varphi(y)||F^\omega(x-y)|^2dy\). Integrate over \(\omega\) and use \(|\varphi|\le CJ\).

(b) \(|F|^2=\sum_{\theta,\theta'}\langle f_\theta,f_{\theta'}\rangle\), and for \(\theta\ne\theta'\) the spectrum of \(\langle f_\theta,f_{\theta'}\rangle\) lies in \(\{|\zeta|\ge s\operatorname{dist}(\theta,\theta')\}\) by (W3). On functions with spectrum in \(\{|\zeta|\ge x\}\) the operator \(P_t\) has the norm \(\le Ce^{-ctx^2}\) on \(L^\infty\): one can multiply the symbol
\(e^{-4\pi^2t|\zeta|^2}\) by a smooth cutoff that vanishes for \(|\zeta|\le x/2\). Since \(ts^2\ge\frac1{16}\), \(\|P_t|F|^2\|_\infty\le C\sum_{\theta,\theta'}e^{-c\operatorname{dist}(\theta,\theta')^2}\|f_\theta\|_\infty\|f_{\theta'}\|_\infty\le Cm(F)\) by Schur's test and the bound for the number of \(\theta'\) with \(\operatorname{dist}(\theta,\theta')\le x\).

(c) follows from the maximal theorem in \(L^q\), \(q>1\), and (2.4). \(\square\)

**4.3 Multipliers.** Let \(\sigma\) be a bounded function on \(\mathbb R^n\), smooth on \(\mathbb R^n\setminus\{0\}\), with
\[
|y^\gamma\partial_y^\gamma\sigma(y)|\le A\qquad\text{for all }\gamma\in\{0,1\}^n,\ y\ne0 .\tag{4.2}
\]
Then the operator with the symbol \(\sigma\) is bounded on \(L^r(\mathbb R^n)\), \(1<r<\infty\), with a norm \(\le C_{r,n}A\). This is the Marcinkiewicz multiplier theorem; see for instance Grafakos and Slavíková, *The Marcinkiewicz multiplier theorem revisited*, arXiv:1706.07201v1, Introduction, where it is stated with the
weaker hypothesis that the integrals of \(|\partial^\gamma\sigma|\) over dyadic rectangles in the variables \(y_j\), \(\gamma_j=1\), are bounded by \(A\), uniformly in the other variables. The norm of a multiplier operator on \(L^r\) does not change if the symbol is composed with an invertible linear map. So it is enough to have (4.2) in *some* system of linear coordinates.

## 5. Enriched functions

Let \(\mu\in(0,1)\) be a small constant, which is chosen in Section 6 depending on \(n,p\) only, and let \(C_w\ge1\) be a large constant depending on \(n\) only. Put
\[
w_0=C_ws^2 .
\]
**5.1 Letters.** For the components \(\omega\) of \(F_i\) let
\[
\mathfrak a_\ell^\omega(z)=\frac{g_\ell^\omega(z)}\mu\ (1\le\ell\le n),\qquad\mathfrak a_{n+1}^\omega(z)=\frac{w^\omega(z)}{w_0} .
\]
If \(\mathrm{Sl}(D,b,r_a)\) is an admissible slab for the index \(i\) and \(r_a\le r_-\), we use for pieces \(f_\theta\) with \(\theta\) in this slab one more letter
\[
\mathfrak a_{n+2}^\omega(z)=\frac{D\cdot U_ia^\omega(z)-b}{C_wr_-} .
\]

**Lemma 5.1.** *If \(C_w\) is large (depending on \(n\)) and \(\kappa/\mu\) is small (depending on \(n\)), then each operator \(\mathfrak a_\ell(D)\) has norm \(\le(2n+4)^{-1/2}\), for \(\|\cdot\|_*\) and for \(\|\cdot\|_2\), on the functions whose components have their spectra in the sets \(Z_\theta^\omega\), \(\theta\) fixed (and in the slab, if \(\ell=n+2\)).*

*Proof.* Let \(\chi\in C_c^\infty\) be a cutoff which is 1 on the unit ball. By (3.1), on \(Z_\theta^\omega\) a linear form \(h\cdot(a^\omega(z)-c_\theta)\), \(h\in\mathbb R^d\), is equal to \(\lambda s\,A((a^\omega(z)-c_\theta)/(\lambda s))\) with \(A(x)=(h\cdot x)\chi(x)\). As \(a^\omega(z)=\mathcal L^Tz+a_0^\omega\), the multiplier with this symbol is an integral, with the density
\(\lambda s\check A(y)\), of translations of \(x\) by the vectors \(\mathcal Ly/(\lambda s)\), \(y\in\mathbb R^d\), combined with unimodular factors that depend on \(\omega\) and \(y\). By Fact 2.3(a) its norms are \(\le C\lambda s|h|\).
For \(\ell\le n\) this gives, with \(g^\omega(z)=g_\theta+\mathcal L(a^\omega(z)-c_\theta)\) and (3.4), a norm \(\le\mu^{-1}(2\kappa+C\lambda s)\le C\kappa/\mu\). For \(\ell=n+2\) it gives with (3.7) a norm \(\le(r_a+C\lambda s|U_i^TD|)/(C_wr_-)\le C/C_w\), because the slab is admissible and \(r_a\le r_-\). For \(\ell=n+1\) we write \(w^\omega=\varepsilon s^2A(w^\omega/(\varepsilon s^2))\), \(A(x)=x\chi(x)\), and get
from Fact 2.3(b) a norm \(\le C\varepsilon s^2/w_0\le C/C_w\). \(\square\)

**5.2 Definition of \(\hat F\).** For a partial sum \(F\) of \(F_i\) let
\[
\hat F=\big(\mathfrak a_{\ell_1}(D)\cdots\mathfrak a_{\ell_k}(D)F\big)_{(\ell_1,\dots,\ell_k)},
\]
where \((\ell_1,\dots,\ell_k)\) runs over all finite words, including the empty word, in the letters \(1,\dots,n+1\), or, for a partial sum over a subset of one slab, in the letters \(1,\dots,n+2\), if this is said. (The hat over a function in brackets or over \(F\) always has this meaning; Fourier transforms are written only for components.) Then \(|F|\le|\hat F|\), \(F\mapsto\hat F\) is linear, and by
Lemma 5.1 and \(\sum_k(n+2)^k(2n+4)^{-k}=2\)
\[
\|\hat f_\theta\|_*^2\le2\|f_\theta\|_*^2,\qquad\|\hat f_\theta\|_2^2\le2\|f_\theta\|_2^2 .\tag{5.1}
\]
\(\hat F\) is again a wave of index \(i\), with the same \(\beta_i\), caps, \(s,B,T,D_0\) and labels; its Hilbert space is \(\ell^2(\text{words})\otimes L^2(\Omega_i)\).

**Lemma 5.2.** (a) *Let \(F\) be a partial sum of \(F_i\) and \(v=|\hat F|^2\) (words in \(n+1\) or in \(n+2\) letters). There are functions \(H_\ell,J_0\) with \(|H_\ell|\le2v\), \(|J_0|\le4\pi v\) and*
\[
\partial_iv=\mu\sum_{\ell=1}^n\partial_\ell H_\ell+w_0J_0 .
\]
(b) *Let \(\kappa\le\mu/(8\sqrt n)\). For \(a\) in a finite set \(\mathcal C\) let \(\mathrm{Sl}(D_a,b_a,r_a)\) be admissible slabs for the index \(i\) with \(r_a\le r_-\), \(F_a\) partial sums of \(F_i\) over subsets of these slabs, and \(\hat F_a\) the enriched functions with \(n+2\) letters. Let \(D_*\) be a unit vector with \(|D_a-D_*|\le\mu\) for all \(a\in\mathcal C\), and
\(S=\sum_{a\in\mathcal C}|\hat F_a|^2\). There are functions \(H_\ell,J_0\) with \(|H_\ell|\le C_1S\), \(|J_0|\le CS\), \(C_1=4\sqrt n+2\), and*
\[
D_*\cdot\nabla S=\mu\sum_{\ell=1}^n\partial_\ell H_\ell+(r_-+w_0)J_0 .
\]
*Part (a) holds for \(S\) as well (sum over \(a\)).*

*Proof.* Let \(G_W\) denote the entry of \(\hat F\) with the word \(W\), so \(v=\sum_W\langle G_W,G_W\rangle\). On the Fourier side \(\langle G_W,G_W\rangle\) is a superposition of products of the components at two frequencies \(z,z'\) of the same component \(\omega\), and a derivative \(h\cdot\nabla\) gives the factor \(2\pi i\,h\cdot(z-z')\). If this factor is multiplied by a sum
\(\mathfrak a_\ell(z)+\mathfrak a_\ell(z')\) or by \(\mathfrak a_\ell(z)-\mathfrak a_\ell(z')\), then we get \(2\operatorname{Re}\sum_W\langle G_{\ell W},G_W\rangle\) or \(2i\operatorname{Im}\sum_W\langle G_{\ell W},G_W\rangle\) in place of \(\sum_W\langle G_W,G_W\rangle\), where \(\ell W\) is the word \(W\) with the letter \(\ell\) in front. By the Cauchy-Schwarz inequality and since \(W\mapsto\ell W\) is injective, \(|\sum_W\langle G_{\ell W},G_W\rangle|\le v\).

(a) By (2.3), \(z_i-z_i'=-\beta_i\mu\sum_{\ell\le n}(\mathfrak a_\ell(z)+\mathfrak a_\ell(z'))(z-z')_\ell+\beta_iw_0(\mathfrak a_{n+1}(z)-\mathfrak a_{n+1}(z'))\). So
\[
\partial_iv=-2\beta_i\mu\sum_{\ell\le n}\partial_\ell\operatorname{Re}\sum_W\langle G_{\ell W},G_W\rangle-4\pi\beta_iw_0\operatorname{Im}\sum_W\langle G_{(n+1)W},G_W\rangle .
\]
(b) For one \(a\), (3.5) gives for two frequencies of one component
\[
D_a\cdot(z-z')=C_wr_-(\mathfrak a_{n+2}(z)-\mathfrak a_{n+2}(z'))+(D_a\cdot\nu)\Big[w_0(\mathfrak a_{n+1}(z)-\mathfrak a_{n+1}(z'))-\mu\sum_{\ell\le n}(\mathfrak a_\ell(z)+\mathfrak a_\ell(z'))(z-z')_\ell+2g_i^*\cdot(z-z')\Big].
\]
Hence, with \(v_a=|\hat F_a|^2\) and the entries \(G_W\) of \(\hat F_a\),
\[
D_a\cdot\nabla v_a=-4\pi C_wr_-\operatorname{Im}\sum_W\langle G_{(n+2)W},G_W\rangle-4\pi(D_a\cdot\nu)w_0\operatorname{Im}\sum_W\langle G_{(n+1)W},G_W\rangle-2(D_a\cdot\nu)\mu\sum_{\ell\le n}\partial_\ell\operatorname{Re}\sum_W\langle G_{\ell W},G_W\rangle+2(D_a\cdot\nu)\sum_{\ell\le n}\partial_\ell\big((g_i^*)_\ell v_a\big).
\]
By (3.3) and (3.4), \(2|D_a\cdot\nu|\le4\sqrt n\) and \(2|D_a\cdot\nu||g_i^*|\le8\sqrt n\,\kappa\le\mu\). Finally \(D_*\cdot\nabla v_a=D_a\cdot\nabla v_a+\sum_\ell\partial_\ell((D_*-D_a)_\ell v_a)\), and \(|D_*-D_a|\le\mu\). Add over \(a\in\mathcal C\). \(\square\)

All functions \(v,H_\ell,J_0\) here are bounded, integrable and smooth, because the spectra of the components lie in bounded sets.


## 6. Local inequalities at one scale

**Lemma 6.1.** *Let \(k\ge2\), \(0<\mathsf a<\frac1{k-1}\), \(C_1,C_2\ge1\). There is \(\mu_0=\mu_0(n,k,\mathsf a,C_1,C_2)\in(0,1)\) with the following property. Let \(h_1,\dots,h_n\) be a basis of \(\mathbb R^n\), such that the matrix \(\mathsf H\) with the columns \(h_j\) satisfies \(\|\mathsf H\|+\|\mathsf H^{-1}\|\le C_2\), and let
\(\Delta'=\sum_j(h_j\cdot\nabla)^2\), \(P'_\sigma=e^{\sigma\Delta'}\). Let \(v_1,\dots,v_k\ge0\) be bounded, integrable and smooth functions on \(\mathbb R^n\), \(v_l\not\equiv0\). Suppose that for every \(j\in\{1,\dots,n\}\) there is an index \(\iota(j)\in\{1,\dots,k\}\) (the map \(\iota\) need not be injective or surjective) with*
\[
h_j\cdot\nabla v_{\iota(j)}=\mu\sum_{\ell=1}^n\partial_\ell H_{j\ell}+\varpi J_j,\qquad|H_{j\ell}|\le C_1v_{\iota(j)},\ |J_j|\le C_3v_{\iota(j)},\tag{6.1}
\]
*where \(0<\mu\le\mu_0\), \(\varpi\ge0\), and \(H_{j\ell},J_j\) are bounded and smooth. Then for all \(t>0\) and \(x\in\mathbb R^n\)*
\[
P'_t\Big(\prod_{l=1}^kv_l^{\mathsf a}\Big)(x)\le2e^{C\varpi^2t}\prod_{l=1}^k\big(P_t'v_l(x)\big)^{\mathsf a},\qquad C=C(n,k,\mathsf a,C_1,C_2,C_3).
\]

So the exponent may be larger than the exponent \(1/k\) of Hölder's inequality, because in each of the \(n\) directions one of the \(k\) functions is almost constant.

*Proof.* Constants in this proof depend on \(n,k,\mathsf a,C_1,C_2,C_3\). Let \(\nabla'=(h_1\cdot\nabla,\dots,h_n\cdot\nabla)\), so \(\Delta'=\nabla'\cdot\nabla'\). For \(\sigma>0\) let \(v_l(\sigma)=P'_\sigma v_l>0\), \(\mathsf h_{j\ell}(\sigma)=P'_\sigma H_{j\ell}\), \(\mathsf h_{j0}(\sigma)=P'_\sigma J_j\). Then \(|\mathsf h_{j\ell}|\le C_1v_{\iota(j)}\), \(|\mathsf h_{j0}|\le C_3v_{\iota(j)}\), and (6.1) holds for the evolutions. Put
\[
X_l=\nabla'\log v_l=(X_{l1},\dots,X_{ln}),\qquad V=\prod_lv_l^{\mathsf a},\qquad\varphi_{j\ell}=\mathsf h_{j\ell}/v_{\iota(j)}\ (1\le j,\ell\le n),\qquad\Psi=V\Big(1-\eta\sum_{j,\ell}\varphi_{j\ell}^2\Big)
\]
with \(0<\eta\le(2n^2C_1^2)^{-1}\), so that \(\frac12V\le\Psi\le V\).

*The function \(V\).* Since \(\partial_\sigma\log v_l=\Delta'\log v_l+|X_l|^2\),
\[
(\partial_\sigma-\Delta')V=V\sum_{j=1}^nQ(X_{1j},\dots,X_{kj}),\qquad Q(x_1,\dots,x_k)=\mathsf a\sum_lx_l^2-\mathsf a^2\Big(\sum_lx_l\Big)^2 .
\]
For any index \(l_0\), \((\sum_{l\ne l_0}x_l)^2\le(k-1)\sum_{l\ne l_0}x_l^2\), and \(\mathsf a(k-1)<1\). Hence there are \(c_Q,C_Q>0\), depending on \(k,\mathsf a\), with \(Q(x)\ge c_Q\sum_lx_l^2-C_Qx_{l_0}^2\). We use this in the direction \(j\) with \(l_0=\iota(j)\).

*The correction.* For solutions \(\mathsf h,v>0\) of the heat equation \((\partial_\sigma-\Delta')(\mathsf h/v)=2\nabla'(\mathsf h/v)\cdot\nabla'\log v\). Therefore
\[
(\partial_\sigma-\Delta')\Psi=\Big(1-\eta\sum\varphi_{j\ell}^2\Big)(\partial_\sigma-\Delta')V+\eta V\sum_{j,\ell}\Big(2|\nabla'\varphi_{j\ell}|^2-4\varphi_{j\ell}\nabla'\varphi_{j\ell}\cdot X_{\iota(j)}+4\varphi_{j\ell}\nabla'\varphi_{j\ell}\cdot\nabla'\log V\Big),
\]
and with \(|\varphi_{j\ell}|\le C_1\), \(|\nabla'\log V|\le\mathsf a\sum|X_l|\),
\[
(\partial_\sigma-\Delta')\Psi\ge V\Big[\tfrac12c_Q\sum_l|X_l|^2-C_Q\sum_jX_{\iota(j)j}^2+\eta\sum_{j,\ell}|\nabla'\varphi_{j\ell}|^2-C\eta\sum_l|X_l|^2\Big].\tag{6.2}
\]
*The almost constant directions.* By (6.1) for the evolutions
\[
X_{\iota(j)j}=\frac{h_j\cdot\nabla v_{\iota(j)}}{v_{\iota(j)}}=\mu\sum_\ell\big(\partial_\ell\varphi_{j\ell}+\varphi_{j\ell}\,\partial_\ell\log v_{\iota(j)}\big)+\varpi\varphi_{j0},\qquad|\varphi_{j0}|\le C_3 .
\]
As \(|\nabla f|\le C|\nabla'f|\), \(X_{\iota(j)j}^2\le C\mu^2\big(\sum_\ell|\nabla'\varphi_{j\ell}|^2+|X_{\iota(j)}|^2\big)+C\varpi^2\). Choose first \(\eta\) so small that the last term in (6.2) is at most \(\frac18c_Q\sum|X_l|^2\), and then \(\mu_0\) so small that for \(\mu\le\mu_0\) the terms with \(\mu^2\) are at most \(\frac12\eta\sum|\nabla'\varphi_{j\ell}|^2+\frac18c_Q\sum|X_l|^2\). (These choices do not depend on \(C_3\).) Then
\[
(\partial_\sigma-\Delta')\Psi\ge-C\varpi^2V\ge-2C\varpi^2\Psi .
\]
*Conclusion.* So \(\sigma\mapsto e^{2C\varpi^2\sigma}P'_{t-\sigma}\Psi(\sigma)(x)\) is non-decreasing on \((0,t)\). (Differentiate \(\int p'_{t-\sigma}(x-y)\Psi(\sigma,y)\chi(y/\varrho)dy\) with a cutoff \(\chi\ge0\); \(\Psi\) is bounded, and the terms with derivatives of \(\chi\) tend to 0 for \(\varrho\to\infty\), locally uniformly in \(\sigma\in(0,t)\).) For \(\sigma\to t\) the limit is
\(e^{2C\varpi^2t}\Psi(t,x)\le e^{2C\varpi^2t}\prod(P'_tv_l(x))^{\mathsf a}\). For \(\sigma\to0\) Fatou's lemma and \(\Psi\ge\frac12V\) give the lower bound \(\frac12P'_t(\prod v_l^{\mathsf a})(x)\). \(\square\)

**Remark (the hypothesis \(\mathsf a<\frac1{k-1}\) and the order of the choices).** This remark is taken from the audit of Sections 1 to 6 (`AUDIT-ALL-DIMENSIONS-A.md`); it is not used in the proofs. Let \(v_l(y)=\exp(-|\pi_l(y-y_0)|^2/w^2)\) with orthogonal projections \(\pi_l\) and \(w>0\). Let \(m_1,\dots,m_n\) be the eigenvalues of \(\mathsf a\sum_l\pi_l\), and \(z_1,\dots,z_n\) the coordinates of \(y_0\) in an orthonormal basis of eigenvectors.
Gaussian integrals give
\[
\frac{P_1\big(\prod_lv_l^{\mathsf a}\big)(0)}{\prod_l\big(P_1v_l(0)\big)^{\mathsf a}}=c\,\exp\Big(\sum_{j=1}^n\frac{4m_j(m_j-1)}{(4+w^2)(4m_j+w^2)}\,z_j^2\Big),
\]
where \(c>0\) does not depend on \(y_0\). This is bounded in \(y_0\) only if \(m_j\le1\) for all \(j\). (These \(v_l\) are not integrable, but the proof above uses only that the \(v_l\) are bounded; one can also multiply them by \(\exp(-\epsilon(1+|y|^2)^{1/2})\), take \(\varpi=\epsilon\), and let \(\epsilon\to0\).)
Let \(k=n\), \(h_j=e_j\), \(\iota(j)=j\). If \(\pi_l\) is the projection along \(e_l\), then (6.1) holds with right side 0, and \(\sum_l\pi_l=(k-1)I\); so \(\mathsf a\le\frac1{k-1}\) is necessary. If we replace \(\pi_2\) by the projection along the unit vector in the plane of \(e_1,e_2\) that has the angle \(\mu\) with \(e_2\), then (6.1) still holds with this \(\mu\), and the largest eigenvalue of \(\sum_l\pi_l\) is \(k-1+\sin\mu\).
So \(\sin\mu_0\le\frac1{\mathsf a}-(k-1)\), and \(\mu_0\) has to tend to 0 when \(\mathsf a\to\frac1{k-1}\). This is why \(\mu\) is chosen after the number \(\omega_0\) in the next paragraph.

**Exponents.** Let \(\omega_0\in(0,\frac1{2n})\) be a number depending on \(n,p\) only (chosen in Section 9.1) and
\[
\mathsf a'=\frac1{n-1}-\omega_0,\qquad\mathsf a''=\frac1{n-2}-\omega_0 .
\]
Now \(\mu\) is fixed: it is the smaller one of the two numbers \(\mu_0\) which Lemma 6.1 gives for \(k=n\), \(\mathsf a=\mathsf a'\) and for \(k=n-1\), \(\mathsf a=\mathsf a''\), both with \(C_1=4\sqrt n+2\) and with a constant \(C_2=C_2(n)\) for which the bases in the proofs below are admitted. (For \(n=3\) and \(k=2\): \(\mathsf a''<1\).) We have \(w_0^2t\le C\) and \(r_-^2t\le C\) in the applications.

**Corollary 6.2** (\(n\) waves). *Let \(G_i\) be a partial sum of \(F_i\), \(1\le i\le n\), and \(\hat G_i\) the enriched functions with \(n+1\) letters. Let \(C_3'\ge1\) and \(t>0\) with \(w_0^2t\le C_3'\). Then for every \(x\in\mathbb R^n\)*
\[
P_t\Big(\prod_{i=1}^n|G_i|^{2\mathsf a'}\Big)(x)\le C\prod_{i=1}^n\big(P_t|\hat G_i|^2(x)\big)^{\mathsf a'},\qquad C=C(n,p,C_3') .\tag{6.3}
\]
*Proof.* We may assume that no \(G_i\) vanishes. Apply Lemma 6.1 with \(h_j=e_j\), \(v_j=|\hat G_j|^2\), \(\iota(j)=j\), \(\varpi=w_0\); (6.1) is Lemma 5.2(a). \(\square\)

**Corollary 6.3** (one wave cut into slabs, and \(n-2\) other waves). *Let \(1\le i\le n\), and let \(F_a,D_a,r_-,D_*\) \((a\in\mathcal C)\) and \(S=\sum_{a\in\mathcal C}|\hat F_a|^2\) be as in Lemma 5.2(b), \(D_*\) being one of the \(D_a\). There is an index \(j_0\ne i\), depending on \(D_*\) only, such that for all partial sums \(G_l\) of \(F_l\), \(l\ne i,j_0\), for \(t>0\) with \((r_-^2+w_0^2)t\le C_3'\), and for all
\(x\in\mathbb R^n\) and measurable sets \(A\subset B(x,2\sqrt t)\)*
\[
\frac1{|B(x,\sqrt t)|}\int_AS^{\mathsf a''}\prod_{l\ne i,j_0}|G_l|^{2\mathsf a''}\le C\big(P_tS(x)\big)^{\mathsf a''}\prod_{l\ne i,j_0}\big(P_t|\hat G_l|^2(x)\big)^{\mathsf a''},\qquad C=C(n,p,C_3') .\tag{6.4}
\]
*Proof.* As \(D_*\in H_i\), \(|D_*\cdot e_i|\le4\kappa\le\frac1{16}\) by (3.8). So there is \(j_0\ne i\) with \(|D_*\cdot e_{j_0}|\ge\frac1{2\sqrt n}\). The vectors \(h_l=e_l\) \((l\ne j_0)\) and \(h_{j_0}=D_*\) form a basis, and \(\|\mathsf H\|+\|\mathsf H^{-1}\|\le C_2(n)\). We apply Lemma 6.1 to the \(k=n-1\) functions \(S\) and \(|\hat G_l|^2\), \(l\ne i,j_0\). In the direction \(e_l\), \(l\ne i,j_0\), the function
\(|\hat G_l|^2\) satisfies (6.1) by Lemma 5.2(a), with \(\varpi=w_0\); in the direction \(e_i\) the function \(S\) does, by the last statement of Lemma 5.2; and in the direction \(D_*\) again \(S\), by Lemma 5.2(b), with \(\varpi=r_-+w_0\). (Lemma 6.1 has only one number \(\varpi\): take \(\varpi=r_-+w_0\) in all directions, and in the directions \(e_l,e_i\) the function \(\frac{w_0}{r_-+w_0}J_j\) in place of \(J_j\).) (If one of the functions is zero, there is nothing to prove.) So for all \(t'\le t\)
\[
P'_{t'}\Big(S^{\mathsf a''}\prod_{l\ne i,j_0}|\hat G_l|^{2\mathsf a''}\Big)(x)\le C\big(P'_{t'}S(x)\big)^{\mathsf a''}\prod_{l\ne i,j_0}\big(P'_{t'}|\hat G_l|^2(x)\big)^{\mathsf a''} .
\]
The kernel of \(P'_{t'}\) is \((4\pi t')^{-n/2}|\det\mathsf H|^{-1}e^{-|\mathsf H^{-1}x|^2/(4t')}\). With \(t'=t/\|\mathsf H\|^2\), which is \(\le t\) because \(\|\mathsf H\|\ge1\), we have \(|\mathsf H^{-1}x|^2/t'\ge|x|^2/t\), so the kernel is \(\le Cp_t\), and it is \(\ge ct^{-n/2}\) for \(|x|\le2\sqrt t\). \(\square\)


## 7. Waves that are light in all slabs

The following proposition contains the gain. It is the only place where the curvature is used at all smaller frequencies at once.

**Proposition 7.1.** *Let \(\varepsilon'\in(0,q-1)\), \(\beta\in(0,2]\), \(r_+\in[2s,1]\). There are \(\varepsilon_0=\varepsilon_0(n)>0\) and constants \(C,\alpha_0\), depending on \(n,p,\varepsilon'\) only, with the following property. Let \(\kappa\le\frac1{64\sqrt n}\), \(\lambda\le\frac14\), \(\varepsilon\le\varepsilon_0\), \(\Lambda\ge L/(c_*\lambda)\). Let \(F\) be a wave of index \(i\) with \(\Theta_F\subset\Theta_{F_i}\), with the same \(\beta_i,s,B,T,D_0\) as \(F_i\), satisfying (W5), and with \(m(F)\le2\). Suppose that
every admissible slab of scale \(r_+\) (for the index \(i\)) has mass \(\le\beta\) with respect to \(F\). Let \(0\le k\le1\), \(\alpha\ge\alpha_0\), and let \(B_l=B(x_l,\sqrt{t_l})\), \(l=1,2,\dots\), be disjoint balls with*
\[
t_l\ge r_+^{-2},\qquad P_{t_l}|F|^2(x_l)\ge\alpha^{2-k}.
\]
*Then*
\[
\sum_l|B_l|\le C\,\alpha^{-p+qk}\,\beta^{\,q-1-\varepsilon'}(K+1)E(F).\tag{7.1}
\]

The values of \(F\) lie in a Hilbert space \(L^2(\Omega)\) which may be different from the one of \(F_i\); (3.1)-(3.7) hold for \(F\) with the same \(\mathcal L,N_0,\nu,g_i^*,U_i,c_\theta\).

*Proof.* In the proof there are constants \(C_4,C_5,C_6\ge1\) that depend on \(n\) only. They are chosen in the order \(C_5\to C_6\to C_4\to\varepsilon_0\); one can take \(C_5=4\sqrt d+\frac3{20}d^{3/2}\), \(C_6=C_5+d+2dC_5\), \(C_4=C_6\), \(\varepsilon_0=(160\sqrt n\,C_4)^{-1}\). Let \(R=r_+/C_4\). We write \(U,\mathsf a_j,\mathsf b_j,u_j\) for the objects of Section 3.3 with the index \(i\), \(x_j=x\cdot\mathsf a_j\) for \(x\in\mathbb R^d\), and \(J_{(R)}=J_{R^{-2}}\); the spectrum of \(J_{(R)}\) lies in \(\{|\zeta|\le R/100\}\).

**Step 1. Cells.** Let \(\ell_j=\max(R/u_j,s)\), and divide \(\mathbb R^d\) into the boxes (*cells*) \(Q=\{x:\ell_jk_j\le x_j<\ell_j(k_j+1),\ j=1,\dots,d\}\), \(k\in\mathbb Z^d\). Let \(F_Q\) be the partial sum of \(F\) over the \(\theta\) with \(c_\theta\in Q\), \(m_Q=m(F_Q)\), \(E_Q=E(F_Q)\). Only the finitely many cells with \(F_Q\ne0\) are considered.

*If \(Q\) and \(Q'\) are not neighbours (i.e. \(|k_j-k_j'|\ge2\) for some \(j\)), then \(J_{(R)}*\langle F_Q,F_{Q'}\rangle=0\).* Let \(z\in Z_\theta^\omega\), \(z'\in Z_{\theta'}^\omega\), \(c_\theta\in Q\), \(c_{\theta'}\in Q'\). By (3.1), \(|\Delta a\cdot\mathsf a_j|\ge\ell_j-2\lambda s\ge\frac12\ell_j\) for this \(j\), so \(|U\Delta a|\ge\frac12u_j\ell_j\ge\frac12R\). By (3.6) and (W1),
\(\frac54|\Delta z|\ge\frac12R-4\sqrt n\,\varepsilon s^2\). As \(s\le\frac12r_+=\frac12C_4R\) and \(s\le1\), the last term is at most \(2\sqrt nC_4\varepsilon R\le\frac14R\), as \(\varepsilon\le\varepsilon_0\). So \(|\Delta z|\ge\frac15R\), and the spectrum of \(\langle F_Q,F_{Q'}\rangle\) does not meet the one of \(J_{(R)}\).

Since each cell has at most \(3^d\) neighbours (including itself) and \(J\ge0\),
\[
J_{(R)}*|F|^2\le3^d\sum_QJ_{(R)}*|F_Q|^2=3^d\sum_Q(h_Q^0+h_Q),\qquad h_Q^0=J_{(R)}*\sum_{c_\theta\in Q}|f_\theta|^2,\quad h_Q=J_{(R)}*\sum_{\theta\ne\theta';\,c_\theta,c_{\theta'}\in Q}\langle f_\theta,f_{\theta'}\rangle .\tag{7.2}
\]
The diagonal part is harmless:
\[
0\le h^0_Q\le Cm_Q,\qquad\sum_Qh_Q^0\le Cm(F)\le C .\tag{7.3}
\]
For the other part we have
\[
\int|h_Q|^q\le C(K+1)m_Q^{q-1}E_Q .\tag{7.4}
\]
Indeed \(h_Q=J_{(R)}*|F_Q|^2-h_Q^0\); by Young's inequality and (2.4) \(\int(J_{(R)}*|F_Q|^2)^q\le C\int|F_Q|^p\le CKm_Q^{q-1}E_Q\), and \(\int(h_Q^0)^q\le(Cm_Q)^{q-1}\int h_Q^0\le Cm_Q^{q-1}E_Q\).

**Step 2. The frequencies of \(h_Q\).** Let \(\hat h_Q(\zeta)\neq0\). Then \(|\zeta|\le R/100\) and \(\zeta=z-z'\) with \(z\in Z_\theta^\omega,z'\in Z_{\theta'}^\omega\) for some \(\omega\), and \(\theta\neq\theta'\), \(c_\theta,c_{\theta'}\in Q\). Put
\[
a_\zeta=\mathcal L^T\zeta=a^\omega(z)-a^\omega(z')\in\mathbb R^d,\qquad\mathcal A\zeta=\sum_{j=1}^du_j^{-1}(a_\zeta)_j\,\mathsf b_j\in H_i,\qquad|\mathcal A\zeta|=\Big(\sum_ju_j^{-2}(a_\zeta)_j^2\Big)^{1/2}.
\]
For \(x\in\mathbb R^d\) we have \(x\cdot a_\zeta=(Ux)\cdot\mathcal A\zeta\), i.e. \(U^T\mathcal A\zeta=\mathcal L^T\zeta\). Let \(c_Q\) be the centre of \(Q\), \(g_Q=g_i^*+\mathcal L(c_Q-c_{\theta_i})\) and \(n_Q=e_i/\beta_i+2g_Q=n_i+2\mathcal L(c_Q-c_{\theta_i})\). We claim that, with a constant \(C_5\) depending on \(n\) only,
\[
|n_Q\cdot\zeta|\le C_5R\,|\mathcal A\zeta|,\qquad s|\mathcal L^T\zeta|\le C_5R\,|\mathcal A\zeta|,\qquad\mathcal L^T\zeta\ne0 .\tag{7.5}
\]
*Proof.* By (3.1), \(|a_\zeta|\ge|c_\theta-c_{\theta'}|-2\lambda s\ge s\). By (3.6) and (W1), \(|Ua_\zeta|\le\frac54\cdot\frac R{100}+4\sqrt n\varepsilon s^2\le\frac R{40}\), as \(4\sqrt n\varepsilon s^2\le2\sqrt nC_4\varepsilon R\le\frac R{80}\). So \(u_j|(a_\zeta)_j|\le\frac R{40}\) for all \(j\). Let \(j=l\) be an index for which \(|(a_\zeta)_j|\) is largest. Then \(|(a_\zeta)_l|\ge d^{-1/2}s\), hence
\(R/u_l\ge40d^{-1/2}s\) and
\[
R|\mathcal A\zeta|\ge\frac R{u_l}|(a_\zeta)_l|\ge40d^{-1/2}s|(a_\zeta)_l|\ge40d^{-3/2}\,s\sum_j|(a_\zeta)_j| .
\]
This gives the second inequality in (7.5), and, since \(\ell_j\le R/u_j+s\),
\[
\sum_j\ell_j|(a_\zeta)_j|\le\sum_j\frac R{u_j}|(a_\zeta)_j|+s\sum_j|(a_\zeta)_j|\le CR|\mathcal A\zeta| .\tag{7.6}
\]
By (2.3), with \(g=g^\omega(z),g'=g^\omega(z')\), \(n_Q\cdot\zeta=(w^\omega(z)-w^\omega(z'))-(g+g'-2g_Q)\cdot\zeta\). By (3.2), \(g-g_Q=\mathcal L(a^\omega(z)-c_Q)\), so \((g-g_Q)\cdot\zeta=(a^\omega(z)-c_Q)\cdot a_\zeta\). The coordinates of \(a^\omega(z)-c_Q\) are at most \(\ell_j+\lambda s\le2\ell_j\). The same holds for \(g'\). So by (7.6)
\[
|n_Q\cdot\zeta|\le2\varepsilon s^2+4\sum_j\ell_j|(a_\zeta)_j|\le2s|a_\zeta|+CR|\mathcal A\zeta|\le CR|\mathcal A\zeta| ,
\]
where we used \(s\le1\) and \(|a_\zeta|\ge s\). This proves (7.5).

**Step 3. Projections.** Let \(\chi_0\in C_c^\infty(\mathbb R)\) be even, \(0\le\chi_0\le1\), \(\chi_0=1\) on \([-1,1]\) and \(\chi_0=0\) outside of \([-2,2]\). Let \(P_Q\) be the multiplier operator with the symbol
\[
\sigma_Q(\zeta)=\chi_0\Big(\frac{n_Q\cdot\zeta}{C_5R|\mathcal A\zeta|}\Big)\chi_0\Big(\frac{s|\mathcal L^T\zeta|}{C_5R|\mathcal A\zeta|}\Big)\quad(\mathcal L^T\zeta\ne0),\qquad\sigma_Q(\zeta)=0\quad(\mathcal L^T\zeta=0).
\]
By (7.5), \(P_Qh_Q=h_Q\).

*\(P_Q\) is bounded on \(L^r(\mathbb R^n)\) for \(1<r<\infty\), with a norm \(\le C_r\) that depends only on \(n\) and \(r\).* We use the coordinates \(y_0=n_Q\cdot\zeta/(C_5R)\), \(y_j=u_j^{-1}(\mathcal L^T\zeta)_j\), \(1\le j\le d\). They are linear coordinates of \(\mathbb R^n\), since \(\ker\mathcal L^T=\mathbb R\nu\) and \(n_Q\cdot\nu=n_i\cdot\nu=1\). With \(y'=(y_1,\dots,y_d)\) we have \(|\mathcal A\zeta|=|y'|\) and
\[
\sigma_Q=\chi_0\Big(\frac{y_0}{|y'|}\Big)\,\chi_1\big(\Phi(y')\big),\qquad\Phi(y')=\frac{\sum_{j\ge1}\sigma_j^2y_j^2}{\sum_{j\ge1}y_j^2},\qquad\sigma_j=\frac{su_j}{C_5R},\qquad\chi_1(x)=\chi_0(\sqrt x)\in C_c^\infty([0,\infty)).
\]
The first factor is, extended by \(0\) to \(y'=0,y_0\ne0\), homogeneous of degree 0 and smooth away from 0, and does not depend on any parameter; so it satisfies (4.2). For the second one apply the operators \(y_j\partial_{y_j}\): they map \(\sigma_l^2y_l^2/|y'|^2\) and \(y_l^2/|y'|^2\) into polynomials in these quantities and in \(\Phi\), and all of them are bounded by 4 on the support of \(\chi_1(\Phi)\).
So \(\chi_1(\Phi)\) satisfies (4.2) with a constant depending only on \(n\), for all values of the \(\sigma_j\). (For \(\chi_1(\Phi)\) alone the origin is replaced by the line \(y'=0\); near this line the first factor vanishes, so the product is smooth on \(\mathbb R^n\setminus\{0\}\).) Hence \(\sigma_Q\) satisfies (4.2), and Section 4.3 gives the claim.

**Step 4. The overlap.** *For every \(\zeta\)*
\[
\sum_{Q:\,\sigma_Q(\zeta)\ne0}m_Q\le\beta .\tag{7.7}
\]
Let \(\sigma_Q(\zeta)\ne0\) for at least one \(Q\). Then \(\mathcal A\zeta\neq0\), and \(D'=\mathcal A\zeta/|\mathcal A\zeta|\) is a unit vector in \(H_i\), which depends on \(\zeta\) only. We have \(U^TD'=\mathcal L^T\zeta/|\mathcal A\zeta|\), so by the second factor of \(\sigma_Q\)
\[
s|U^TD'|\le2C_5R .\tag{7.8}
\]
As \(n_Q\cdot\zeta=n_i\cdot\zeta+2(c_Q-c_{\theta_i})\cdot\mathcal L^T\zeta\) and \(c_Q\cdot\mathcal L^T\zeta=(Uc_Q)\cdot\mathcal A\zeta=|\mathcal A\zeta|\,D'\cdot Uc_Q\), the first factor gives \(|D'\cdot Uc_Q-b|\le C_5R\) with a number \(b\) that depends on \(\zeta\) only. If \(c_\theta\in Q\), then
\[
|D'\cdot U(c_\theta-c_Q)|\le\sum_j|D'\cdot\mathsf b_j|\,u_j\ell_j\le\sum_j\big(R+su_j|D'\cdot\mathsf b_j|\big)\le dR+d\,s|U^TD'|\le CR ,
\]
because \((U^TD')\cdot\mathsf a_j=u_jD'\cdot\mathsf b_j\). So all \(\theta\) with \(c_\theta\) in one of the cells \(Q\) with \(\sigma_Q(\zeta)\ne0\) belong to the slab \(\{\theta:|D'\cdot Uc_\theta-b|\le C_6R\}\), \(C_6=C_6(n)\). As \(C_4=C_6\ge2C_5\), we have \(C_6R=r_+\) and \(2C_5R\le r_+\), and by (7.8) the slab \(\mathrm{Sl}(D',b,r_+)\) is admissible. Its mass is at most \(\beta\) by
hypothesis. This proves (7.7).

**Step 5. Interpolation.** Consider the linear operator \(\mathcal T:(H_Q)_Q\mapsto\sum_Qm_QP_QH_Q\) from functions on the space \(\{Q\}\times\mathbb R^n\) with the measure \(\sum_Qm_Q\delta_Q\otimes dx\) to functions on \(\mathbb R^n\). For \(1<r<\infty\), by Step 3 and Hölder's inequality with \(\sum m_Q\le2\),
\[
\|\mathcal TH\|_r\le C_r\sum_Qm_Q\|H_Q\|_r\le C_r\Big(\sum_Qm_Q\|H_Q\|_r^r\Big)^{1/r}.
\]
By Plancherel's theorem, the Cauchy-Schwarz inequality for every \(\zeta\), and (7.7), \(\|\mathcal TH\|_2^2\le\beta\sum_Qm_Q\|H_Q\|_2^2\). By the Riesz-Thorin theorem with \(\frac1q=\frac{1-\vartheta}r+\frac\vartheta2\)
\[
\|\mathcal TH\|_q^q\le C_r\,\beta^{\vartheta q/2}\sum_Qm_Q\|H_Q\|_q^q\qquad(1<r<q<2).
\]
For \(r\to1\) the number \(\vartheta q/2\) tends to \(q-1\). Choose \(r>1\) depending on \(q,\varepsilon'\) with \(\vartheta q/2\ge q-1-\varepsilon'\). As \(\vartheta q/2=\frac{q-r}{2-r}\le q-1\) and \(\beta\le2\), then \(\beta^{\vartheta q/2}\le2^{\varepsilon'}\beta^{q-1-\varepsilon'}\). With \(H_Q=h_Q/m_Q\), \(P_Qh_Q=h_Q\) and (7.4) we get
\[
\Big\|\sum_Qh_Q\Big\|_q^q\le C\beta^{q-1-\varepsilon'}\sum_Qm_Q^{1-q}\int|h_Q|^q\le C\beta^{q-1-\varepsilon'}(K+1)E(F).\tag{7.9}
\]
**Step 6. Conclusion.** Let \(y\in B_l\). By (H1), \(P_{C_4^2t_l}|F|^2(x_l)\ge c\alpha^{2-k}\), and by (H2), with \(t'=2C_4^2t_l\), \(P_{t'}|F|^2(y)\ge c\alpha^{2-k}\). As \(t'\ge2C_4^2r_+^{-2}=2R^{-2}\), \(p_{t'}=p_{t'-R^{-2}}*p_{R^{-2}}\le Cp_{t'-R^{-2}}*J_{(R)}\). With (7.2) and (7.3)
\[
c\,\alpha^{2-k}\le P_{t'-R^{-2}}\big(J_{(R)}*|F|^2\big)(y)\le C+C\,\mathcal M\Big(\sum_Qh_Q\Big)(y).
\]
Since \(2-k\ge1\), the constant term can be absorbed if \(\alpha\ge\alpha_0\). So \(\mathcal M(\sum_Qh_Q)\ge c\alpha^{2-k}\) on the disjoint balls \(B_l\), and the maximal theorem in \(L^q\) and (7.9) give (7.1). \(\square\)

*Remark.* For \(\zeta\) of size \(\ll R\) the set of the cells with \(\sigma_Q(\zeta)\neq0\) can be much larger than the set of the cells which really have the frequency \(\zeta\), but it is still contained in one slab of the scale \(r_+\). This is why the smallness of the masses of slabs *at the scale \(r_+\) only* controls all frequencies \(|\zeta|\le R/100\), and no sum over scales occurs.
If there is no admissible slab of scale \(r_+\) for the index \(i\), then the hypothesis on the slabs is empty. In this case all \(h_Q\) vanish by (7.5), because \(h_Q\ne0\) gives by Step 4 an admissible slab, and by Step 6 there is no ball \(B_l\) at all if \(\alpha\ge\alpha_0\).


## 8. Classification of the caps, blocks of scales

Let \(\mathcal S=2^{\mathbb Z}\cap[2s,1]\). Let \(\eta,\varepsilon_B\in(0,1)\) and \(Y\in\mathbb N\) be parameters depending on \(n,p\) only (chosen in Section 9.1), let \(\alpha\ge2\), and put
\[
\beta_j=\alpha^{-j\eta},\qquad j=0,1,\dots,Y .
\]
Recall that the mass of a set \(\Theta'\subset\Theta_{F_i}\) is \(\sum_{\Theta'}\|f_\theta\|_*^2\) (\(f_\theta\) the pieces of \(F_i\)), and \(m(F_i)\le1\).

**8.1 Heavy slabs.** Fix \(i\in\{1,\dots,n\}\) and \(j\in\{1,\dots,Y\}\). Start with \(\Theta_{F_i}\) and go through the scales \(r\in\mathcal S\) from the finest to the coarsest one. At the scale \(r\), as long as there is an admissible slab \(\mathrm{Sl}(D,b,r)\) for the index \(i\), such that those of the remaining \(\theta\) which lie in it have mass \(\ge\beta_j\), remove these \(\theta\) and put \(r_j(\theta)=r\) for them.
Since \(m(F_i)\le1\), at most \(\beta_j^{-1}=\alpha^{j\eta}\) slabs are used in total. For the \(\theta\) which are never removed put \(r_j(\theta)=\infty\). (The functions \(r_j\) depend on \(i\).) By construction, for every \(r\in\mathcal S\):

* (8.1) every admissible slab of scale \(r\) contains at most the mass \(\beta_j\) of the set \(\{\theta:r_j(\theta)>r\}\), and of its subsets;
* (8.2) the set \(\{\theta:r_j(\theta)\le r\}\) is the disjoint union of at most \(\alpha^{j\eta}\) sets, each of them contained in an admissible slab of a scale \(\le r\).

**8.2 Blocks.** We divide \(\mathcal S\) into intervals of consecutive scales \(I=\{r_-,2r_-,\dots,r_+\}\) (*blocks*), such that for every \(i\) the set
\[
Ch_{i,I}=\{\theta\in\Theta_{F_i}:\ r_-<r_j(\theta)\le r_+\text{ for some }j\in\{1,\dots,Y\}\}
\]
has mass \(\le\alpha^{-\varepsilon_B}\). (For \(r_-=r_+\) it is empty.) Choose the blocks greedily, beginning with the finest scale, and each of them as long as possible. If a block cannot be prolonged, then for some \(i\) and \(j\) the mass of \(\{\theta\in\Theta_{F_i}:r_-<r_j(\theta)\le2r_+\}\) is at least \(\alpha^{-\varepsilon_B}/Y\). The intervals \((r_-,2r_+]\) of different blocks are disjoint, and for each pair
\((i,j)\) the sum of the masses of \(\{r_j=r\}\), \(r\in\mathcal S\), is at most 1. So there are at most \(1+nY^2\alpha^{\varepsilon_B}\) blocks. **The number of blocks does not depend on the number of scales.**

**8.3 Groups.** Let \(I=\{r_-,\dots,r_+\}\) be a block. If \(\theta\in\Theta_{F_i}\setminus Ch_{i,I}\), then each \(r_j(\theta)\) is either \(\le r_-\) or \(>r_+\). For \(1\le j\le Y\) let
\[
\Theta_i^{j,I}=\{\theta\in\Theta_{F_i}\setminus Ch_{i,I}:\ r_j(\theta)\le r_-,\ r_{j'}(\theta)>r_+\text{ for all }1\le j'<j\},\quad\Theta_i^{\infty,I}=\{\theta\in\Theta_{F_i}\setminus Ch_{i,I}:\ r_{j}(\theta)>r_+\text{ for all }j\} .
\]
These sets and \(Ch_{i,I}\) form a partition of \(\Theta_{F_i}\). Let \(F_i^{j,I}\) \((j\in\{1,\dots,Y,\infty\})\) and \(F_i^{Ch,I}\) be the partial sums of \(F_i\). They do not depend on the scale \(r\in I\). By (8.1) and (8.2):

* (8.3) every admissible slab of scale \(r_+\) contains at most the mass \(\alpha^{-(j-1)\eta}\) of \(\Theta_i^{j,I}\) for \(1\le j\le Y\) (for \(j=1\) this is trivial), and at most the mass \(\alpha^{-Y\eta}\) of \(\Theta_i^{\infty,I}\);
* (8.4) for \(1\le j\le Y\), \(\Theta_i^{j,I}\) is the disjoint union of \(N\le\alpha^{j\eta}\) sets \(\Theta_{i,a}^{j,I}\), \(a=1,\dots,N\), each of them contained in an admissible slab \(\mathrm{Sl}(D_a,b_a,r_a)\) with \(r_a\le r_-\).

So in a block the group \(j\) is light in all slabs of the *largest* scale of the block, and it is covered by few slabs of the *smallest* scale, with almost the same numbers. This is the point of the blocks.

## 9. The level estimate

### 9.1 Exponents

Recall \(1<q<q_m=\frac{n-1}{n-2}\le2\). The following numbers depend only on \(n,p\):
\[
c_q=\frac{q_m-q}{2(n-1)},\quad\omega_0=\frac{c_q}{8n},\quad\varepsilon'=\min\Big(\frac{c_q}8,\frac{q-1}2\Big),\quad c_3=\frac1{40n},\quad k_\infty=16nc_3=\frac25,
\]
\[
\eta=\varepsilon_B=\frac{c_qc_3}{32},\qquad c_0=c_1=\frac{(q-1)\varepsilon_B}8,\qquad Y=\Big\lceil\frac4{(q-1)\eta}\Big\rceil,\qquad\mathsf a'=\frac1{n-1}-\omega_0,\quad\mathsf a''=\frac1{n-2}-\omega_0 .
\]
As \(0<q_m-q<1\), we have \(c_q<\frac1{2(n-1)}\) and \(\omega_0<\frac1{16n(n-1)}\). We shall use
\[
(q-1)\varepsilon_B\ge pc_0+c_1,\qquad Y\eta(q-1-\varepsilon')\ge2,\qquad(n+2)c_0\le c_3,\qquad8c_0\le\varepsilon_B .\tag{9.0}
\]
(The first holds because \(p<4\); in the second \(q-1-\varepsilon'\ge\frac{q-1}2\).) The *order of the choices* is: \(n,p\); the numbers above; \(\mu\) (Section 6); \(C_w\); \(\kappa\), depending on \(\mu,n\); \(\varepsilon\) and \(\lambda\), depending on \(n\). In particular \((\kappa,\varepsilon,\lambda)\) depends only on \(n,p\), and we have fixed the tolerances of Theorem 2.7. (The conditions are \(\kappa\le\min(\frac1{64\sqrt n},\frac\mu{8\sqrt n},c(n)\mu)\), from Section 3, Lemma 5.2(b) and Lemma 5.1; \(\lambda\le\frac14\), from Section 3; and \(\varepsilon\le\varepsilon_0(n)\), from Proposition 7.1.)

**Theorem 9.1.** *There are \(\alpha_0,C\), depending only on \(n,p\), such that for \(\alpha\ge\alpha_0\)*
\[
\big|\{x\in\mathbb R^n:\ |F_i(x)|\ge\alpha^{1-c_0}\text{ for }i=1,\dots,n\}\big|\le C\alpha^{-p-c_1}(K+1)E .
\]
Let \(\mathcal U\) be this set. \(\hat F_i\) is the enriched wave with \(n+1\) letters; \(m(\hat F_i)\le2\). We use the classification of Section 8 for this \(\alpha\). We always assume that \(\alpha\) is large, depending on \(n,p\).
The functions \(|F|\) and \(|\hat F|\), for partial sums \(F\) of the \(F_i\), and the functions \(|F_i^\oplus|\) below are continuous, and their maximal functions are lower semicontinuous. So all sets below are Borel sets.

### 9.2 The stopping time

Let \(\mathcal N_0=\{\max_i\mathcal M|\hat F_i|^2\ge\alpha^{2+2c_0}\}\). By Lemma 4.1(c), \(|\mathcal N_0|\le C\alpha^{-p-pc_0}KE\).

Let \(x\in\mathcal U\setminus\mathcal N_0\), let \(k_0\in\mathbb N\) with \(\alpha^{c_0/2}\le2^{k_0}<2\alpha^{c_0/2}\), and \(t_0=4^{k_0}\). By Lemma 4.1(a), (4.1) and (H1),
\[
c\alpha^{2-2c_0}\le J_1*|F_i|^2(x)\le C2^{nk_0}P_{t_0}|F_i|^2(x)+C2^{-(H-n)k_0}\mathcal M|F_i|^2(x),
\]
and the last term is at most \(C\alpha^{2+2c_0-5c_0}\), as \(H-n=10\). So \(P_{t_0}|\hat F_i|^2(x)\ge P_{t_0}|F_i|^2(x)\ge\alpha^{2-(n+2)c_0}\) for all \(i\). By Lemma 4.1(b), \(t_0<\frac1{16}s^{-2}\). Let \(t(x)\) be the first number \(t\in\{4t_0,16t_0,\dots\}\) with
\[
\min_iP_t|\hat F_i|^2(x)<\alpha^{2-c_3} .\tag{9.1}
\]
By Lemma 4.1(b), \(t(x)<\frac14s^{-2}\). So \(r(x):=t(x)^{-1/2}\) is a power of 2 with \(2s<r(x)\le1\), i.e. \(r(x)\in\mathcal S\). By (H1), the choice of \(t(x)\) and \((n+2)c_0\le c_3\),
\[
P_{t(x)}|\hat F_i|^2(x)\ge2^{-n}\alpha^{2-c_3}\qquad(i=1,\dots,n).\tag{9.2}
\]

### 9.3 An exceptional set, and disjoint balls

Let \(\mathcal E\) be the set where \(|F_i^{Ch,I}|\ge\frac12\alpha^{1-c_0}\) for some \(i\) and some block \(I\). By (2.4) and Chebyshev's inequality
\[
|\mathcal E|\le\sum_{i,I}C\alpha^{-p+pc_0}K\alpha^{-\varepsilon_B(q-1)}E(F_i^{Ch,I})\le C\alpha^{-p-c_1}KE,
\]
because for given \(i,j\) every \(\theta\) satisfies \(r_-(I)<r_j(\theta)\le r_+(I)\) for at most one block \(I\), so that \(\sum_IE(F_i^{Ch,I})\le YE(F_i)\), and because of (9.0). Let \(\mathcal U_1=\mathcal U\setminus(\mathcal N_0\cup\mathcal E)\).

Only finitely many radii \(t(x)^{1/2}\), \(x\in\mathcal U_1\), occur. For each of them, from the largest to the smallest, choose a maximal family of balls \(B(x,\sqrt{t(x)})\), \(x\in\mathcal U_1\), of this radius which are disjoint from each other and from the balls already chosen. So we find countably many \(x_l\in\mathcal U_1\) such that with \(t_l=t(x_l)\) the balls \(B_l=B(x_l,\sqrt{t_l})\) are disjoint and \(\mathcal U_1\subset\bigcup_l2B_l\), \(2B_l=B(x_l,2\sqrt{t_l})\). Let \(r_l=t_l^{-1/2}\in\mathcal S\), let \(I_l=\{r_-,\dots,r_+\}\) be the block that contains \(r_l\).
We have
\[
t_l\ge r_+^{-2},\qquad(r_-^2+w_0^2)t_l\le1+C_w^2 .\tag{9.3}
\]
For \(x\in\mathcal U_1\cap2B_l\) and every \(i\), \(\sum_{j\in\{1,\dots,Y,\infty\}}|F_i^{j,I_l}(x)|\ge|F_i(x)|-|F_i^{Ch,I_l}(x)|\ge\frac12\alpha^{1-c_0}\). So
\[
\mathcal U_1\cap2B_l=\bigcup_{\mathbf j}A_l^{\mathbf j},\qquad A_l^{\mathbf j}=\Big\{x\in\mathcal U_1\cap2B_l:\ |F_i^{j_i,I_l}(x)|\ge\frac{\alpha^{1-c_0}}{2(Y+1)}\text{ for all }i\Big\},\quad\mathbf j=(j_1,\dots,j_n)\in\{1,\dots,Y,\infty\}^n .
\]
There are \((Y+1)^n\le C\) tuples \(\mathbf j\). We fix \(\mathbf j\), and show that
\[
\sum_l|A_l^{\mathbf j}|\le C\alpha^{-p-c_1}(K+1)E .\tag{9.4}
\]
This proves Theorem 9.1. Only the \(l\) with \(A_l^{\mathbf j}\ne\emptyset\) are considered. We write \(F_i^\flat=F_i^{j_i,I_l}\); this wave depends on \(l\) through the block \(I_l\) only.

### 9.4 The drops

For every \(l\) and \(i\) define \(k_i=k_i(l)\in\mathbb R\) by
\[
\alpha^{2-k_i}=\min\big(P_{t_l}|\hat F_i|^2(x_l),\ P_{t_l}|\hat F_i^\flat|^2(x_l)\big).
\]
(Both numbers are positive.) As \(x_l\notin\mathcal N_0\), as (9.1) holds at \(x_l\), and by (9.2),
\[
k_i\ge-3c_0\ (1\le i\le n),\qquad k_{\max}:=\max_ik_i>c_3,\qquad P_{t_l}|\hat F_i|^2(x_l)\ge2^{-n}\alpha^{2-c_3} .\tag{9.5}
\]
If \(j_i\ne\infty\), let \(F_{i,a}\), \(a=1,\dots,N\), \(N\le\alpha^{j_i\eta}\), be the partial sums of \(F_i\) over the sets \(\Theta_{i,a}^{j_i,I_l}\) of (8.4), \(\hat F_{i,a}\) the enriched functions with \(n+2\) letters (for the slab \(\mathrm{Sl}(D_a,b_a,r_a)\) and the number \(r_-=r_-(I_l)\)), and \(F_i^\oplus=(\hat F_{i,a})_{a=1,\dots,N}\), a wave with the caps \(\Theta_i^{j_i,I_l}\) and with values in
\(\bigoplus_a\). Define \(h_i=h_i(l)\) by
\[
\alpha^{2-h_i}=P_{t_l}|F_i^\oplus|^2(x_l)=\sum_aP_{t_l}|\hat F_{i,a}|^2(x_l).
\]

### 9.5 Density of \(A_l^{\mathbf j}\) in the ball

**(D0)** \(\ |A_l^{\mathbf j}|\le C\alpha^{2n\mathsf a'c_0-\mathsf a'(k_1+\dots+k_n)}|B_l|\).

Let \(G_i\) be \(F_i\) or \(F_i^\flat\), according to which of the two numbers in the definition of \(k_i\) is smaller. Then \(|G_i|\ge c\alpha^{1-c_0}\) on \(A_l^{\mathbf j}\), and \(P_{t_l}|\hat G_i|^2(x_l)=\alpha^{2-k_i}\). Since \(p_{t_l}\ge c|B_l|^{-1}\) on \(B(0,2\sqrt{t_l})\), Corollary 6.2 with \(t=t_l\), \(x=x_l\) gives
\[
\frac{|A_l^{\mathbf j}|}{|B_l|}\alpha^{2n\mathsf a'(1-c_0)}\le CP_{t_l}\Big(\prod_i|G_i|^{2\mathsf a'}\Big)(x_l)\le C\prod_i\alpha^{\mathsf a'(2-k_i)} .
\]
**(D1)** *If \(j_i\neq\infty\), then* \(\ |A_l^{\mathbf j}|\le C\alpha^{4c_0+\mathsf a''j_i\eta-\mathsf a''(h_i+\mathfrak s_i)}|B_l|\), *where \(\mathfrak s_i\) is the minimum over \(j_0\ne i\) of \(\sum_{i'\ne i,j_0}k_{i'}\).*

Divide the unit sphere into \(C=C(\mu,n)\) sets of diameter \(\le\mu\), and the indices \(a\) into the corresponding classes \(\mathcal C\); let \(D_*\) be one of the directions \(D_a\), \(a\in\mathcal C\), and \(S_{\mathcal C}=\sum_{a\in\mathcal C}|\hat F_{i,a}|^2\). On \(A_l^{\mathbf j}\)
\[
c\alpha^{2-2c_0}\le|F_i^\flat|^2\le N\sum_a|F_{i,a}|^2\le\alpha^{j_i\eta}\sum_{\mathcal C}S_{\mathcal C} .
\]
So \(A_l^{\mathbf j}\) is the union of the sets \(A_{\mathcal C}\) of the \(x\in A_l^{\mathbf j}\) with \(S_{\mathcal C}(x)\ge c\alpha^{2-2c_0-j_i\eta}\). Corollary 6.3 for \(\mathcal C\), with \(t=t_l\), \(x=x_l\), and with \(G_{i'}\) \((i'\ne i,j_0)\) as in the proof of (D0), gives because of \(P_{t_l}S_{\mathcal C}(x_l)\le\alpha^{2-h_i}\)
\[
\frac{|A_{\mathcal C}|}{|B_l|}\,\alpha^{\mathsf a''((n-1)(2-2c_0)-j_i\eta)}\le C\alpha^{\mathsf a''(2-h_i)}\prod_{i'\ne i,j_0}\alpha^{\mathsf a''(2-k_{i'})} ,
\]
and \(2\mathsf a''(n-1)\le2q_m\le4\). Add over the classes \(\mathcal C\).

### 9.6 The number of balls

**(N1)** *Let \(i\) and \(k\in[0,1]\) be fixed, and \(\mathfrak L\) a set of indices \(l\) with \(P_{t_l}|\hat F_i|^2(x_l)\ge2^{-n}\alpha^{2-k}\). Then \(\sum_{l\in\mathfrak L}|B_l|\le C\alpha^{-p+qk}KE\).*

By (H2) \(\mathcal M|\hat F_i|^2\ge c\alpha^{2-k}\) on \(B_l\); use Lemma 4.1(c).

**(N2)** *Let \(i\) and \(k\in[0,1]\) be fixed, and \(y=(j_i-1)\eta\) if \(j_i\ne\infty\), \(y=Y\eta\) if \(j_i=\infty\). Let \(\mathfrak L\) be a set of indices \(l\) with \(P_{t_l}|\hat F_i^\flat|^2(x_l)\ge\alpha^{2-k}\) for all \(l\in\mathfrak L\), or (if \(j_i\ne\infty\)) with \(P_{t_l}|F_i^\oplus|^2(x_l)\ge\alpha^{2-k}\) for all \(l\in\mathfrak L\). Then*
\[
\sum_{l\in\mathfrak L}|B_l|\le C\alpha^{-p+qk+\varepsilon_B-(q-1-\varepsilon')y}(K+1)E .
\]
Consider the \(l\in\mathfrak L\) with \(I_l=I\) for a fixed block \(I\). Proposition 7.1 applies to \(F=\hat F_i^{j_i,I}\), or to \(F=F_i^\oplus\) (which depends on \(l\) only through \(I\)), with the largest scale \(r_+\) of the block and \(\beta=2\alpha^{-y}\): the wave has index \(i\), satisfies (W5) with the same \(T,D_0\) (its components are obtained by multipliers), \(m(F)\le2\) and \(E(F)\le2E\) by (5.1) (for \(F_i^\oplus\) note that the sets \(\Theta_{i,a}^{j_i,I}\) are disjoint, so each \(\theta\) has only one coordinate \(a\) that does not vanish, and no factor \(N\) appears), the masses of the
admissible slabs of scale \(r_+\) are \(\le2\alpha^{-y}\) by (8.3) and (5.1), and \(t_l\ge r_+^{-2}\) by (9.3). There are at most \(C\alpha^{\varepsilon_B}\) blocks.

### 9.7 Summation

We prove (9.4). We divide the set of the \(l\) (with \(A_l^{\mathbf j}\ne\emptyset\)) into three parts.

**Case 1: \(k_{\max}>k_\infty\).** By (9.5) and (N1) with any fixed \(i\) and \(k=c_3\), \(\sum|B_l|\le C\alpha^{-p+qc_3}KE\). By (9.5) \(\sum_ik_i\ge k_\infty-3(n-1)c_0\), and \(\frac{15}{16(n-1)}\le\mathsf a'\le\frac1{n-1}\), so \(\mathsf a'k_\infty\ge15c_3\) and \(\mathsf a'(2n+3(n-1))\le8\). So (D0) gives
\[
\sum|A_l^{\mathbf j}|\le C\alpha^{-p+qc_3+8c_0-15c_3}KE\le C\alpha^{-p-12c_3}KE .
\]
**Case 2: \(k_{\max}\le k_\infty\), and \(j_i=\infty\) for some \(i\).** Then \(P_{t_l}|\hat F_i^\flat|^2(x_l)\ge\alpha^{2-k_\infty}\). By (N2) with \(k=k_\infty\), \(y=Y\eta\), and by (9.0), \(\sum|A_l^{\mathbf j}|\le2^n\sum|B_l|\le C\alpha^{-p+\frac45+\varepsilon_B-2}(K+1)E\).

**Case 3: \(k_{\max}\le k_\infty\) and all \(j_i\le Y\).** For each \(l\) let \(i\) be the smallest index with \(k_i=\min_{i'}k_{i'}\), and
\[
y=(j_i-1)\eta,\qquad h=\max(0,\min(h_i,k_i))\in[0,k_\infty].
\]
For all \(i'\)
\[
k_{i'}\ge k_i\ge h-3c_0,\qquad\text{and }k_{i'}\ge k_i\ge h,\ h_i\ge h\ \text{ if }h>0 .\tag{9.6}
\]
We divide the \(l\) into classes, such that in each class the following are constant: the index \(i\); the smallest index \(i_{\max}\) with \(k_{i_{\max}}=k_{\max}\); the validity of \(h_i<k_i\); the integers \(\lfloor k_{\max}/\eta\rfloor\) and \(\lfloor h/\eta\rfloor\). There are at most \(C\) classes, since \(0\le h\le k_\infty\), \(c_3<k_{\max}\le k_\infty\). In one class put
\(\bar k=\eta\lfloor k_{\max}/\eta\rfloor\), \(\bar h=\eta\lfloor h/\eta\rfloor\). So
\[
c_3-\eta\le\bar k\le k_{\max}<\bar k+\eta,\qquad0\le\bar h\le h<\bar h+\eta,\qquad\bar h\le k_{\max}<\bar k+\eta .\tag{9.7}
\]
If \(h_i<k_i\) in the class, then \(P_{t_l}|F_i^\oplus|^2(x_l)=\alpha^{2-h_i}\ge\alpha^{2-h}\), and otherwise \(P_{t_l}|\hat F_i^\flat|^2(x_l)\ge\alpha^{2-k_i}\ge\alpha^{2-h}\). So (N2) with \(k=\bar h+\eta\le\frac25+\eta<1\) gives for the class
\[
\sum|B_l|\le C\alpha^{-p+q\bar h+2\eta+\varepsilon_B-(q-1-\varepsilon')y}(K+1)E .\tag{9.8}
\]
*Case 3a: \(\bar h-y\le\frac{\bar k}{2(n-1)}\).* By (9.6) \(\sum_{i'}k_{i'}\ge\bar k+(n-1)(\bar h-3c_0)\). By (D0) and (9.8) we have \(\sum|A_l^{\mathbf j}|\le C\alpha^{-p+e}(K+1)E\) with (again by \(\mathsf a'(2n+3(n-1))\le8\))
\[
e=8c_0-\mathsf a'\big(\bar k+(n-1)\bar h\big)+q\bar h+2\eta+\varepsilon_B-(q-1-\varepsilon')y .
\]
Since \(\mathsf a'=\frac1{n-1}-\omega_0\) and \(\bar h<\bar k+\eta\), \(\mathsf a'(\bar k+(n-1)\bar h)\ge\frac{\bar k}{n-1}+\bar h-n\omega_0(\bar k+\eta)\). Moreover
\[
(q-1)\bar h-(q-1-\varepsilon')y=(q-1-\varepsilon')(\bar h-y)+\varepsilon'\bar h\le\frac{\bar k}{2(n-1)}+\varepsilon'(\bar k+\eta),
\]
because \(0<q-1-\varepsilon'<1\). With \(n\omega_0+\varepsilon'\le\frac{c_q}4\) and \(c_q\le\frac1{2(n-1)}\) we get
\[
e\le-\frac{\bar k}{2(n-1)}+\frac{c_q}4(\bar k+\eta)+2\eta+\varepsilon_B+8c_0\le-\tfrac34c_q\bar k+3\eta+\varepsilon_B+8c_0 .
\]
*Case 3b: \(\bar h-y>\frac{\bar k}{2(n-1)}\).* Then \(h\geq\bar h>0\), and by (9.6) \(h_i+\mathfrak s_i\ge(n-1)\bar h\). By (D1), \(j_i\eta=y+\eta\), and (9.8) we have \(\sum|A_l^{\mathbf j}|\le C\alpha^{-p+e}(K+1)E\) with
\[
e=4c_0+\mathsf a''(y+\eta)-\mathsf a''(n-1)\bar h+q\bar h+2\eta+\varepsilon_B-(q-1-\varepsilon')y .
\]
Here \(\mathsf a''(n-1)=q_m-(n-1)\omega_0\), \(\mathsf a''\le\frac1{n-2}=q_m-1\le1\), and \(0\le y<\bar h<\bar k+\eta\). So
\[
e\le-(q_m-q)(\bar h-y)+(n\omega_0+\varepsilon')(\bar k+\eta)+3\eta+\varepsilon_B+4c_0\le-c_q\bar k+\frac{c_q}4(\bar k+\eta)+3\eta+\varepsilon_B+4c_0\le-\tfrac34c_q\bar k+4\eta+\varepsilon_B+4c_0 .
\]
In both cases, with \(\bar k\ge c_3-\eta\), \(8c_0\le\varepsilon_B\) and \(\eta=\varepsilon_B=\frac1{32}c_qc_3\),
\[
e\le-\tfrac34c_qc_3+5\eta+2\varepsilon_B=-\tfrac{17}{32}c_qc_3\le-c_1 .
\]
This proves (9.4) and Theorem 9.1. \(\square\)

**What happens here.** The only information about the size of the set of the balls is the drop \(h\) of the averages (this costs \(\alpha^{qh}\), more than the \(n\)-linear density \(\alpha^{-\frac n{n-1}h}\) gives back if \(q>\frac n{n-1}\)). If the wave \(F_i\) with the smallest drop is spread over \(\alpha^y\) slabs, then its square function gains \(\alpha^{-(q-1)y}\) (Section 7). If it is concentrated in few slabs, then in one more direction it is constant, and the
\((n-1)\)-linear inequality gives the better density \(\alpha^{-\frac{n-1}{n-2}h}\). The gain is used in both cases: for \(q<\frac{n-1}{n-2}\) the better density together with the gain is sufficient if \(y\) is smaller than \(h\) by a fixed proportion (Case 3b), and otherwise the \(n\)-linear density together with the gain is sufficient (Case 3a).

## 10. Conclusion: proof of Theorem 2.7

Let \(F_1,\dots,F_n\) be a special system with the tolerances fixed in Section 9.1 and with \(m(F_i)\le1\). Let \(a_+(x)=\max_i|F_i(x)|\), \(a_-(x)=\min_i|F_i(x)|\), and let \(A\ge\alpha_0\) be a parameter.

* Where \(a_+\le A\): \(\prod|F_i|^{p/n}\le a_+^p\le A^{p-2}\sum|F_i|^2\). The integral is at most \(A^{p-2}E\).
* Where \(a_+>A\) and \(a_-\le a_+^{1-c_0}\): \(\prod|F_i|^{p/n}\le a_-^{p/n}a_+^{p(n-1)/n}\le a_+^{p-pc_0/n}\le A^{-pc_0/n}\sum|F_i|^p\). By (2.4) the integral is at most \(A^{-pc_0/n}KE\).
* Where \(a_+>A\) and \(a_->a_+^{1-c_0}\): let \(\alpha\in\{A,2A,4A,\dots\}\) with \(\alpha<a_+\le2\alpha\). Then \(x\) belongs to the set of Theorem 9.1, and the integral is at most \(\sum_\alpha(2\alpha)^pC\alpha^{-p-c_1}(K+1)E\le CA^{-c_1}(K+1)E\).

Altogether \(M_n^\sharp\le A^{p-2}+CA^{-c_1}+C(A^{-c_1}+A^{-pc_0/n})K\), with \(C,c_0,c_1\) depending only on \(n,p\). Given \(\tau\in(0,1]\) choose \(A\) so large that the coefficient of \(K\) is \(\le\tau\). This proves Theorem 2.7, and with it Theorem 1. \(\square\)


## 11. What Theorem 1 does and does not settle; credits

### 11.1 Scope

**Settled, if the proof is correct.** The loss \(\delta^{-\varepsilon}\) in the \(\ell^2\) decoupling inequality for the paraboloid in \(\mathbb R^n\), \(n\ge3\), can be replaced by a constant for all \(2\le p<\frac{2(n-1)}{n-2}\), for arbitrary functions with Fourier support in separated caps.

| \(n\) | critical exponent \(\frac{2(n+1)}{n-1}\) | range known before ([P], Theorem B) | Theorem 1 | open |
|---|---|---|---|---|
| 3 | 4 | \(p<4\) ([P3], Theorem A) | \(p<4\), second proof for the top rank | - |
| 4 | 10/3 | \(p<8/3+\varepsilon_4\) | \(p<3\) | \(3\le p<10/3\) |
| 5 | 3 | \(p<5/2+\varepsilon_5\) | \(p<8/3\) | \(8/3\le p<3\) |
| 6 | 14/5 | \(p<12/5+\varepsilon_6\) | \(p<5/2\) | \(5/2\le p<14/5\) |

**Not settled.** (i) For \(n\ge4\) the range \(\frac{2(n-1)}{n-2}\le p<\frac{2(n+1)}{n-1}\). The exponent \(\frac{2(n-1)}{n-2}\) enters at two places: in Proposition 2.6(b) for \(r=n-1\) (the energy inequality for the heat flow of a product of \(n-1\) functions, [P, Lemma 9], needs \((r-1)p<2r\)), and in Section 9.7, where \(q<q_m\) is needed so that the density \(\alpha^{-q_mh}\) given by (D1) is worth more than the cost \(\alpha^{qh}\) of the balls. *In a small part at the left end of this range the inequality without loss is proved, for every \(n\ge4\), in `NOTE-BEYOND-THE-ENERGY-EXPONENT.md`.*
(ii) Nothing is said about \(p\ge p_c\); at \(p=p_c\) a constant is not possible, already for exponential sums: see A. Bhargava, T. Chan, Z. L. Lim and Y. Pang, arXiv:2402.14756v1, Remark 1.2.2, and for the lattice points in a cube L. Wei, arXiv:2612.43362v1, Theorem 1.2, (1.8). (Rescaling and a cutoff at a large scale turn (1.1) into an inequality for exponential sums.) (iii) The constants are not explicit, and we have no information about their growth for \(p\to\frac{2(n-1)}{n-2}\). In the proof the constant \(C\) in (1.1) depends on \(L,A_0\) through \(\Lambda\) and Fact 2.1. (iv) Other hypersurfaces are not treated; the exact
quadratic identities (2.3) and (3.2) are used.

**Dependence on other work.** The proof uses from [P] the facts quoted in Section 2, most of all Proposition 6(a) (the recursion \(M_r\to M_{r+1}\) for \(r<n\)) with the addition (W5) proved in Proposition 2.6. The paper [P] is not refereed; audits of it by other agents of the same project are in the same repository. Besides this only standard theorems are used (Plancherel's theorem, Schur's test, Riesz-Thorin, the maximal
theorem, the Marcinkiewicz multiplier theorem, Vitali's covering argument).

### 11.2 Where a hidden logarithm could be, and why there is none

* *Sums over scales.* The number of dyadic scales in \([s,1]\) is not bounded. The proof of Theorem 2.7 never sums over scales: each point \(x\) has one scale \(t(x)\), the balls \(B_l\) of all scales together are disjoint, Proposition 7.1 is proved for balls of different sizes at once by a maximal function, and the functions \(F_i^{j,I}\) depend only on the block \(I\). The number of blocks is at most
\(C\alpha^{\varepsilon_B}\), whatever the number of scales is. The exceptional sets of the blocks in Section 9.3 are summed by their energies, \(\sum_IE(F_i^{Ch,I})\le YE(F_i)\), not by the number of blocks. (In the recursion over the rank, quoted from [P], sums over all dyadic scales occur. They converge because mass and energy are additive, [P], Lemma 11(b).)
* *Uniformity in \(\beta_i\) and in the geometry.* The numbers \(u_j\) in Section 3.3 can be arbitrarily large (for instance if one \(\beta_i\) is much smaller than another, or if \(B\) is small). They enter in Lemma 5.1 through the condition of admissibility, and in Section 7 through the sides \(\ell_j\) of the cells and through the multipliers \(\sigma_Q\); in Step 3 of Section 7 the bound of the multipliers does not depend on the \(\sigma_j\), because the operators \(y_j\partial_{y_j}\)
map the bounded quotients \(\sigma_l^2y_l^2/|y'|^2\) and \(y_l^2/|y'|^2\) into polynomials in such quotients and \(\Phi\), without factors \(\sigma_j\).
* *Levels.* The sum over the levels \(\alpha\) in Section 10 converges because of the factor \(\alpha^{-c_1}\).

### 11.3 What is due to others and what is new

*Due to others.* The restricted inequality with mass and energy, the waves, the recursion over the rank and all of Section 2 except for (W5): the paper [P], which adapts K. Yang, arXiv:2612.31158v1, and Z. Wang, Hexagon 2612.09439v2 (they treat exponential sums on tori), and, for the interpolation, J. Du, arXiv:2612.14426v1. For \(n=2\) the restricted inequality with a mass of sup-norm type and an \(L^2\) energy is Theorem 1.2 of L. Guth, D. Maldague and H. Wang, arXiv:2009.07953v1, and, as a weak type inequality, Theorem 1.2 of Du. That a constant suffices for all \(p<\frac{2(n+1)}{n-1}\) is mentioned as a conjecture in the introduction of Guth, Maldague and Wang and in Remark 1.2.2 of Bhargava, Chan, Lim and Pang, and it is part of Conjecture 1.1 of I. Oliveira and J. Ramos, arXiv:2612.38022v1.

The monotonicity under the heat flow for products of transversal
functions goes back to J. Bennett, A. Carbery and T. Tao, arXiv:math/0509262v1. With this method T. Tao, arXiv:1907.11342v2, Theorem 1.12, proved an averaged multilinear restriction estimate without loss above the endpoint; at the endpoint itself M. Lewko, Hexagon 2612.09974v2, Theorem 1, has a global estimate without loss for \(n\) functions and the paraboloid in \(\mathbb R^n\). (Lemma 6.1 concerns one point and one time and exponents below the endpoint.)
The correction by words in the labels is due to Yang and is used in [P]; a local trilinear inequality of the type of Lemma 6.1 is Lemma 8.1 of [P3]. The idea to stop at the scale where the averages of the square functions drop is used by Guth, Maldague and Wang and
in the lossless setting by Du; the form used in Section 9.2, the classification by heavy slabs and the use of blocks of scales in Section 8 are modelled on Sections 10 and 11 of [P3]. That the squares \(|F_Q|^2\) of the pieces of a function are almost orthogonal at high frequencies, because the frequencies of \(|F_Q|^2\) are almost orthogonal to the normal at \(Q\), is the basic
observation of the high-low method. For decoupling it is used by Guth, Maldague and Wang, who build, as they say, on C. Demeter, L. Guth and H. Wang, arXiv:1908.09166, and L. Guth, H. Wang and R. Zhang, arXiv:1909.10693. For the paraboloid in \(\mathbb R^n\), \(n\ge3\), the number of caps that share a frequency is not bounded; it is counted, for the full set of caps, in L. Guth, D. Maldague and C. Oh, arXiv:2307.06445v2, Lemma 3.6.

*New, as far as we know.* (i) The range of \(p\) for \(n\ge4\). (ii) Special systems for all \(n\) and all ranks. For \(n=3\) the observation that the systems produced by the recursion come from one paraboloid is condition (S2) in Definition 3.5 of [P3]. New are the coordinates \(U_ia\) of Section 3, in which the geometry is uniform although the \(\beta_i\) are arbitrary (no condition like (S1) there is needed), and the notion of an admissible slab.
(iii) Proposition 7.1. The weighted almost orthogonality in which the overlap is the mass of a slab is due to Yang (arXiv:2612.31158v1, Lemmas 6.15 and 6.18; in [P] Lemma 11(a) and (7.4)). It gives there a gain \(\sigma^{q-1}\) for each layer of a tree in which slabs have mass at most \(C\sigma\) ([P], Lemma 13). A power gain for a whole wave that is light in the slabs of one direction is, for \(n=3\), Lemma 6.1 of [P3].
New is that all admissible directions and all frequencies \(|\zeta|\le R/100\) are treated at once, without a tree and without a sum over scales, by interpolation with \(L^{1+}\) and one maximal function, with the exponent \(q-1-\varepsilon'\) and for all \(n\).
(iv) The \((n-1)\)-linear local inequality (6.4), without loss, for one wave cut into slabs of different directions. For one slab its geometry is that of the localised multilinear restriction theorem of I. Bejenaru (arXiv:1601.03336v1 and arXiv:1912.06664v1, Theorem 1.3 in both; see also D. Beltran, J. Duncan and J. Hickman, arXiv:2404.04754v1, Theorems 1.4 and 1.6) and of the Kakeya inequalities for plates in J. Bourgain, C. Demeter and L. Guth, arXiv:1512.01565v3, Section 6.
A recent, apparently independent heat-flow inequality of this type, for products of \(k\) densities each of which is almost constant in its own set of directions, is Lemma 8.1 of F. Temur, arXiv:2612.45401v1. (v) The combination of (iii) and (iv) in Section 9.7, which replaces the use of the critical exponent and of an endpoint estimate in the case \(n=3\) (there the theorem of
Lai and Xu at \(p=4\) is used; it is not used here).

**Sources (read at the cited places).**

* [P] and [P3]: public repository `paatai/bourgain-problems`; paths and commits are in Section 2.
* J. Bourgain, C. Demeter, *The proof of the \(l^2\) decoupling conjecture*, arXiv:1403.5335 (TeX source of the last version), Section 1.
* L. Grafakos, L. Slavíková, *The Marcinkiewicz multiplier theorem revisited*, arXiv:1706.07201v1, Introduction.
* The following papers are cited for credit only. No result of them is used.
  K. Yang, *Lossless global endpoint Strichartz estimates on waveguides via subcritical periodic Strichartz estimates*, arXiv:2612.31158v1 (18 December 2026), Lemmas 6.15, 6.18.
  Z. Wang, *Lossless Strichartz estimates and observability on arbitrary flat tori*, Hexagon 2612.09439v2 (27 December 2026), Theorem 1.1.
  J. Du, *Parabola decoupling inequalities with constant loss*, arXiv:2612.14426v1 (9 December 2026), Theorems 1.1, 1.2.
  L. Guth, D. Maldague, H. Wang, *Improved decoupling for the parabola*, arXiv:2009.07953v1 (16 September 2020), Sections 1 and 2, Theorem 1.2.
  I. Oliveira, J. Ramos, *An elementary proof of sharp \(\ell^2\) decoupling for the paraboloid in \(\mathbb R^3\)*, arXiv:2612.38022v1 (22 December 2026), Conjecture 1.1.
  A. Bhargava, T. Chan, Z. L. Lim, Y. Pang, *A study guide for the \(\ell^2\) decoupling theorem for the paraboloid*, arXiv:2402.14756v1 (22 February 2024), Remark 1.2.2.
  L. Wei, *Sharp endpoint Strichartz estimates on the torus from a single subcritical estimate*, arXiv:2612.43362v1 (27 December 2026), Theorem 1.2.
  J. Bennett, A. Carbery, T. Tao, *On the multilinear restriction and Kakeya conjectures*, arXiv:math/0509262v1 (12 September 2005), Sections 3 to 5.
  T. Tao, *Sharp bounds for multilinear curved Kakeya, restriction and oscillatory integral estimates away from the endpoint*, arXiv:1907.11342v2 (1 January 2020), Theorem 1.12.
  M. Lewko, *The endpoint multilinear restriction estimate*, Hexagon 2612.09974v2 (28 December 2026), Theorem 1.
  I. Bejenaru, *The multilinear restriction estimate: a short proof and a refinement*, arXiv:1601.03336v1 (13 January 2016), Theorem 1.3; *The multilinear restriction estimate: almost optimality and localization*, arXiv:1912.06664v1 (13 December 2019), Theorem 1.3.
  D. Beltran, J. Duncan, J. Hickman, *Localised variants of multilinear restriction*, arXiv:2404.04754v1 (6 April 2024), Theorems 1.4, 1.6.
  J. Bourgain, C. Demeter, L. Guth, *Proof of the main conjecture in Vinogradov's mean value theorem for degrees higher than three*, arXiv:1512.01565v3 (1 April 2016), Proposition 6.2, Theorem 6.5.
  F. Temur, *The endpoint \(k\)-linear restriction estimate for curved surfaces in \(\mathbb R^n\)*, arXiv:2612.45401v1 (27 December 2026), Lemma 8.1.
  C. Demeter, L. Guth, H. Wang, *Small cap decouplings*, arXiv:1908.09166v2 (7 July 2020), and L. Guth, H. Wang, R. Zhang, *A sharp square function estimate for the cone in \(\mathbb R^3\)*, arXiv:1909.10693v4 (23 June 2020), as they are quoted by Guth, Maldague and Wang (Sections 1 and 2).
  L. Guth, D. Maldague, C. Oh, *Small cap decoupling for the paraboloid in \(\mathbb R^n\)*, arXiv:2307.06445v2 (27 March 2024), Lemma 3.6.
* All sources from 2026 are preprints without peer review.

---

# Part II. Results in the whole range \(p<p_c\)

## II.0 Summary of Part II

Let \(n\ge 2\), \(d=n-1\), \(p_c=\frac{2(n+1)}{n-1}\). Bourgain and Demeter proved \(\ell^2\) decoupling for the paraboloid in
\(\mathbb R^n\) with a loss \(\delta^{-\varepsilon}\) for \(2\le p\le p_c\), and asked whether the loss can be removed for \(p<p_c\).
We prove, for **every** \(n\ge2\) and **every** \(2\le p<p_c\):

* **Theorem B.** \(\ell^r\) decoupling holds without any loss for every \(r>2\). In particular \(\ell^p\) decoupling holds without
  loss, with the sharp power of \(\delta\).
* **Theorem A.** If the numbers \(\|f_\theta\|_p^2\) have a majorant \(m\) which does not concentrate in neighbourhoods of hyperplanes (power decay, at all scales), then
  \(\|\sum f_\theta\|_p\le C(\sum m(\theta))^{1/2}\) without any loss. In particular, \(\ell^2\) decoupling holds without loss if the numbers \(\|f_\theta\|_p^2\) themselves do not concentrate, or if \(\sum m\le C\sum\|f_\theta\|_p^2\).
  (For \(p=2\) this is Plancherel's theorem; in II.1 the theorem is stated for \(p>2\).)

The \(\ell^2\) inequality for arbitrary families is proved in Part I for \(p<\frac{2(n-1)}{n-2}\) \((n\ge3)\), and **not** proved for \(n\ge4\) and \(p\ge\frac{2(n-1)}{n-2}\). Theorem A shows that for these \(p\)
a loss can only come from families whose mass concentrates near hyperplanes, in the following sense. If the quotients \(\|\sum f_\theta\|_p/(\sum\|f_\theta\|_p^2)^{1/2}\) of a sequence of families tend to infinity, then for all \(u_0\in(0,1]\) and \(\lambda\in(0,1)\) all but finitely many of these families have a cube \(Q\) of side at least \(b^{-J}/u_0\)
in which more than the fraction \(\lambda\) of the mass \(\sum_{\theta\subset Q}\|f_\theta\|_p^2\) lies in a slab \(\{\theta:|c_\theta\cdot e-\sigma|\le u_0\ell(Q)\}\), where \(\ell(Q)\) is the side of \(Q\) (see the remark at the end of II.5).

The only external input besides standard facts (Mikhlin's theorem, Riesz-Thorin, half-space multipliers) is the theorem of Bourgain and Demeter at \(p=p_c\) (with its loss). It is used only at boundedly many scales.

## II.1 Statements

**Notation.** Points of \(\mathbb R^n\) are \(X=(x,t)\), \(x\in\mathbb R^d\), \(t\in\mathbb R\); frequencies are \((\xi,\eta)\);
\(\hat f(\xi,\eta)=\int f(x,t)e^{-i(x\cdot\xi+t\eta)}dx\,dt\). Fix an integer \(b\ge2\) (for Theorem B take \(b=2\)). For \(j\ge0\) let \(\mathcal D_j\) be the set of the
\(b^{jd}\) cubes \(b^{-j}(k+[0,1)^d)\), \(k\in\{0,\dots,b^j-1\}^d\). The centre of a cube \(\tau\) is \(c_\tau\). For \(Q\in\mathcal D_i\) and
\(J\ge i\) put \(\mathcal D_J(Q)=\{\theta\in\mathcal D_J:\theta\subset Q\}\).

Fix \(L,A\ge1\). For \(\tau\in\mathcal D_j\) let
\[
\Theta(\tau)=\Theta_{L,A}(\tau)=\{(\xi,\eta):\ |\xi-c_\tau|\le Lb^{-j},\ \ |\eta-|\xi|^2|\le Ab^{-2j}\}.
\]
A **\(J\)-family** is a family of Schwartz functions \(f_\theta\) on \(\mathbb R^n\), \(\theta\in\mathcal D_J\) (some may be zero), with
\(\operatorname{supp}\hat f_\theta\subset\Theta(\theta)\). So \(b^{-J}\) is the size of the caps, \(\delta=b^{-2J}\).

**Definition (no concentration near hyperplanes).** Let \(C_0\ge1\), \(0<\gamma\le1\). A function \(m:\mathcal D_J\to[0,\infty)\) satisfies
\(\mathrm{NC}(C_0,\gamma)\) if for all \(0\le i\le J\), \(Q\in\mathcal D_i\), unit vectors \(e\in\mathbb R^d\), \(\sigma\in\mathbb R\) and \(b^{-(J-i)}\le u\le1\)
\[
\sum_{\theta\in\mathcal D_J(Q),\ |c_\theta\cdot e-\sigma|\le u b^{-i}} m(\theta)\ \le\ C_0u^\gamma\sum_{\theta\in\mathcal D_J(Q)}m(\theta).
\tag{NC}
\]
This is the discrete form of a known condition. For measures it is called "absolutely decaying" (Kleinbock, Lindenstrauss and Weiss; see T. Das, L. Fishman, D. Simmons, M. Urbański, arXiv:1504.04778v5, Definition 1.1) or "uniformly affinely non-concentrated"
(O. Khalil, arXiv:2305.00527v3, Section 1.2; S. Baker, O. Khalil, T. Sahlsten, arXiv:2407.16699v3, Definition 1.1 and Remark 1.2). Khalil notes there that a large class of dynamically defined measures is known to have this property; this is the background of Corollary E.

**Theorem A.** Let \(n\ge2\), \(2<p<p_c\). There is a constant \(C=C(n,p,b,L,A,C_0,\gamma)\) such that for all \(J\ge0\), all \(J\)-families
\((f_\theta)\) and all \(m\) with \(\mathrm{NC}(C_0,\gamma)\) and \(\|f_\theta\|_p^2\le m(\theta)\) for all \(\theta\)
\[
\Big\|\sum_\theta f_\theta\Big\|_p\le C\Big(\sum_\theta m(\theta)\Big)^{1/2}.
\]
In particular, if \(m(\theta)=\|f_\theta\|_p^2\) satisfies \(\mathrm{NC}(C_0,\gamma)\), then \(\|\sum f_\theta\|_p\le C(\sum\|f_\theta\|_p^2)^{1/2}\).

**Theorem B.** Let \(n\ge2\), \(2\le p<p_c\), \(2<r\le\infty\). There is \(C=C(n,p,r,L,A)\) such that for all \(J\ge0\), with \(b=2\), \(\rho=2^{-J}\), and all
\(J\)-families
\[
\Big\|\sum_\theta f_\theta\Big\|_p\le C\rho^{-d(\frac12-\frac1r)}\Big(\sum_\theta\|f_\theta\|_p^r\Big)^{1/r}
\tag{1.1}
\]
(for \(r=\infty\) the last factor is \(\max_\theta\|f_\theta\|_p\)).

The power of \(\rho\) is sharp for every \(r\) (II.7). With an additional factor \(\delta^{-\varepsilon}\), Theorem B and the sharpness of its exponent up to \(\delta^{-\varepsilon}\) are known: T. Yang, arXiv:2404.17748v3, Theorems 4 and 8; more generally S. Guo, C. Oh, R. Zhang, P. Zorin-Kranich, arXiv:2011.09451v2, Theorem 1.1.

**Corollary C (\(\ell^p\) decoupling).** Let \(2\le p<p_c\), \(0<\delta\le1\), let \(f\in L^p(\mathbb R^n)\), and let \(\hat f\) be supported in the \(\delta\)-neighbourhood of
\(\{(\xi,|\xi|^2):|\xi_i|\le1/2\}\). Let \(f=\sum_\theta f_\theta\) be the decomposition into caps of side \(\delta^{1/2}\): the \(f_\theta\) are the Fourier restrictions of \(f\) to the parts of this neighbourhood over the cubes of a partition of \(\mathbb R^d\) into cubes of side \(\delta^{1/2}\). Then
\(\|f\|_p\le C_{n,p}\,\delta^{-\frac{n-1}4+\frac{n-1}{2p}}(\sum_\theta\|f_\theta\|_p^p)^{1/p}\). The same holds for the finitely overlapping cover of Bourgain and Demeter (2.4).

**Corollary D (exponential sums).** Let \(2\le p<p_c\), \(2<r\le\infty\). There is \(C=C(d,p,r)\) such that for all \(0<\rho\le1\), all \(\rho\)-separated sets \(\Lambda\subset[0,1]^d\), all \(R\ge\rho^{-2}\),
every ball \(B\) of radius \(R\) and all \(a_\xi\in\mathbb C\)
\[
\Big(\frac1{|B|}\int_B\Big|\sum_{\xi\in\Lambda}a_\xi e^{i(x\cdot\xi+t|\xi|^2)}\Big|^pdx\,dt\Big)^{1/p}\le C\rho^{-d(\frac12-\frac1r)}\|a\|_{\ell^r}.
\]
For instance, for \(|a_k|\le1\) and \(p<\frac{2(d+2)}d\), \(\big\|\sum_{k\in\mathbb Z^d,|k|\le N}a_ke^{i(k\cdot x+|k|^2t)}\big\|_{L^p(\mathbb T^{d+1})}\le C_{d,p}N^{d/2}\). For the phases \(k\cdot x+t\sum_i\beta_ik_i^2\), \(\beta_i>0\), the same bound holds in \(L^p(\mathbb T^d\times[0,1])\) with a constant that also depends on \(\beta\).
(On tori \(\ell^2\) estimates without loss are known, and they contain these bounds: for \(d=1\) and \(2<p<6\) by Y. Deng, C. Fan, S. Guo, Z. Guo and Y. Luo, arXiv:2609.18670v2, Corollary 1.2; for the square torus with \(d=2\) and \(p<4\) and for rational tori with \(d\ge2\) and \(p\le2+\frac2d+\varepsilon_d\) by K. Yang, arXiv:2612.31158v1, Theorems 1.5 and 1.7;
for all flat tori with \(d\ge2\) and \(p<2+\frac2d\) by Z. Wang, Hexagon 2612.09439v2, Theorem 1.1; for all flat tori with \(d=2\) and \(p<4\) in [P3], Corollary D. In the same way Theorem 1 of Part I gives them for \(d\ge3\) and \(p<2+\frac2{d-1}\). So the displayed bound is new, as far as we know, for \(d\ge3\) and \(2+\frac2{d-1}\le p<2+\frac4d\).)

**Corollary E (fractal sets of caps).** Let \(D\subset\{0,\dots,b-1\}^d\) be not contained in an affine hyperplane, \(H\ge1\), and
let \(\mathcal C_J\subset\mathcal D_J\) be the set of the cubes \(\sum_{i=1}^Jb^{-i}v_i+[0,b^{-J})^d\) with \(v_1,\dots,v_J\in D\). If \(f_\theta=0\) for \(\theta\notin\mathcal C_J\) and
\(\max_{\mathcal C_J}\|f_\theta\|_p\le H\min_{\mathcal C_J}\|f_\theta\|_p\), then for \(2\le p<p_c\)
\(\|\sum f_\theta\|_p\le C(n,p,b,L,A,H)\,(\sum\|f_\theta\|_p^2)^{1/2}\).
(For sets of caps of this kind on the parabola, estimates with a loss \(\delta^{-\varepsilon}\) and exponents \(p\ge6=p_c\) are in A. Chang, J. de Dios Pont, R. Greenfeld, A. Jamneshan, Z. K. Li, J. Madrid, arXiv:2012.11458v2, Theorem 1.1, and C. Demeter, Y. Fu, arXiv:2605.24109v1, Theorem 1.)

**Remark (general functions).** The theorems are stated for Schwartz functions. They hold with the same constants (for slightly larger
\(L,A\)) for \(f_\theta\in L^p\) with \(\operatorname{supp}\hat f_\theta\subset\Theta_{L,A}(\theta)\): such \(f_\theta\) is smooth with bounded derivatives; apply the
theorem to \(f_\theta(X)\varphi(\epsilon X)\), where \(\varphi\) is Schwartz, \(\varphi(0)=1\), \(\hat\varphi\in C_c^\infty\), \(\hat\varphi\ge0\), so that \(\|\varphi\|_\infty=1\), and let \(\epsilon\to0\) (Fatou on the left, \(\|f_\theta\varphi(\epsilon\,\cdot)\|_p\le\|f_\theta\|_p\) on the
right).

**Constants.** \(C\) denotes constants that depend only on \(n,p,b,L,A\) (and on further parameters if indicated). They may change from line to line. They never
depend on \(j,J\), on the functions, or on \(m\).

## II.2 Tools

**2.1 Sub-sums.** Let \((f_\theta)\) be a \(J\)-family, \(0\le j\le J\), \(\tau\in\mathcal D_j\), \(F_\tau=\sum_{\theta\in\mathcal D_J(\tau)}f_\theta\). Since \(|c_\theta-c_\tau|\le\sqrt d\,b^{-j}\),
\[
\operatorname{supp}\hat F_\tau\subset\Theta_{L_1,A}(\tau),\qquad L_1=L+\sqrt d. \tag{2.1}
\]

**2.2 Parabolic rescaling.** Let \(\tau=a+[0,s)^d\in\mathcal D_i\), \(s=b^{-i}\), and \(\mathcal A(x,t)=(s(x+2ta),s^2t)\). Given \(G\), define \(\tilde G\) by
\(G(x,t)=e^{i(a\cdot x+|a|^2t)}\tilde G(\mathcal A(x,t))\). A frequency \((\tilde\xi,\tilde\eta)\) of \(\tilde G\) corresponds to the frequency
\(\xi=a+s\tilde\xi\), \(\eta=|a|^2+2sa\cdot\tilde\xi+s^2\tilde\eta\) of \(G\), and \(\eta-|\xi|^2=s^2(\tilde\eta-|\tilde\xi|^2)\). Hence, for \(\theta\in\mathcal D_J(\tau)\) and
\(\tilde\theta=s^{-1}(\theta-a)\in\mathcal D_{J-i}\): \(\operatorname{supp}\hat G\subset\Theta_{L,A}(\theta)\) if and only if \(\operatorname{supp}\hat{\tilde G}\subset\Theta_{L,A}(\tilde\theta)\), with the same \(L,A\).
All \(p\)-th powers of \(L^p\) norms are multiplied by the same factor: \(\|G\|_p^p=s^{-(d+2)}\|\tilde G\|_p^p\).

**2.3 Weights.** Let \(N_0=n+1\). For \(\tau\in\mathcal D_j\) put
\[
w_\tau(x,t)=b^{-j(d+2)}\big(1+b^{-j}|x+2tc_\tau|+b^{-2j}|t|\big)^{-N_0}.
\]
Then \(\int w_\tau=C_n<\infty\), and:

(i) \(w_\tau(X+Z)\le C(1+b^{-j}|Z|)^{N_0}w_\tau(X)\) for all \(X,Z\in\mathbb R^n\), because the function \(|(x,t)|_\tau=b^{-j}|x+2tc_\tau|+b^{-2j}|t|\) is subadditive and even and \(|Z|_\tau\le Cb^{-j}|Z|\).

(ii) If \(\operatorname{supp}\hat G\subset\Theta(\tau)\), then \(|G|^2\le C|G|^2*w_\tau\) pointwise. Indeed \(\Theta(\tau)\) is contained in the set of the points
\((c_\tau+\xi',|c_\tau|^2+2c_\tau\cdot\xi'+\eta')\) with \(|\xi'|\le Lb^{-j}\), \(|\eta'|\le(A+L^2)b^{-2j}\). Take a Schwartz function \(\varphi\) with \(\hat\varphi=1\) on
\(\{|\xi'|\le L,|\eta'|\le A+L^2\}\) and \(\Phi(x,t)=e^{i(c_\tau\cdot x+|c_\tau|^2t)}b^{-j(d+2)}\varphi(b^{-j}(x+2tc_\tau),b^{-2j}t)\). Then \(G=G*\Phi\), \(|\Phi|\le Cw_\tau\), and by Cauchy-Schwarz
\(|G|^2\le\|\Phi\|_1\,|G|^2*|\Phi|\).

(iii) In the situation of 2.2, for \(\theta\in\mathcal D_J(\tau)\): \(|(x,t)|_\theta=|\mathcal A(x,t)|_{\tilde\theta}\), since \(x+2tc_\theta=s^{-1}(\tilde x+2\tilde tc_{\tilde\theta})\) for \((\tilde x,\tilde t)=\mathcal A(x,t)\). Therefore
\(|G|^2*w_\theta=(|\tilde G|^2*w_{\tilde\theta})\circ\mathcal A\).

**2.4 The theorem of Bourgain and Demeter.** We use [BD, Theorem 1.1] at \(p=p_c\): *if \(\hat f\) is supported in the \(\delta\)-neighbourhood of
\(P^{n-1}=\{(\xi,|\xi|^2):|\xi_i|\le1/2\}\), then for every \(\varepsilon>0\), \(\|f\|_{p_c}\le C_\varepsilon\delta^{-\varepsilon}(\sum_{\theta\in\mathcal P_\delta}\|f_\theta\|_{p_c}^2)^{1/2}\)*; here \(\mathcal P_\delta\) is a
finitely overlapping cover by the regions \(\{(\xi,\eta+|\xi|^2):\xi\in C_\theta,|\eta|\le2\delta\}\), \(C_\theta\) runs over cubes of side \(\delta^{1/2}\) with centres in
\(\frac{\delta^{1/2}}2\mathbb Z^{d}\cap[-\frac12,\frac12]^{d}\), and \(f_\theta\) is the Fourier restriction of \(f\) to \(\theta\).

**Lemma 2.1.** Let \(L',A'\ge1\), \(\varepsilon>0\). There is \(C=C(n,b,L',A',\varepsilon)\) such that for all \(i\ge0\) and Schwartz functions \(G_\kappa\), \(\kappa\in\mathcal D_i\), with
\(\operatorname{supp}\hat G_\kappa\subset\Theta_{L',A'}(\kappa)\): \(\ \|\sum_\kappa G_\kappa\|_{p_c}\le Cb^{i\varepsilon}(\sum_\kappa\|G_\kappa\|_{p_c}^2)^{1/2}\).

*Proof.* If \(b^i<8(L'+A')\) use Cauchy-Schwarz. Let \(b^i\ge8(L'+A')\). Split \([0,1)^d\) into \(4^d\) cubes of side \(1/4\) and \(\mathcal D_i\) into \(4^d\) classes according to the position of \(c_\kappa\); it
suffices to treat one class. By 2.2 with \(s=1\) (with \(a\) the centre of the cube of side \(1/4\)) we may assume \(c_\kappa\in[-\frac18,\frac18]^d\) for all \(\kappa\) of the class. Let
\(\delta=A'b^{-2i}<1\). The function \(f=\sum G_\kappa\) has Fourier support in \(\{|\xi_l|\le\frac18+L'b^{-i}\le\frac14,\ |\eta-|\xi|^2|\le\delta\}\), which is contained in the \(\delta\)-neighbourhood of \(P^{n-1}\), and
\(f_\theta=\sum_\kappa1_{C_\theta}(D_x)G_\kappa\), where \(1_{C_\theta}(D_x)\) is the multiplier operator with symbol \(1_{C_\theta}(\xi)\). It is bounded on \(L^{p_c}\) with norm \(\le C\) (composition of \(2d\)
half-space multipliers). For each \(\theta\) at most \(C\) of the cubes \(\kappa\) contribute, and each \(\kappa\) contributes to at most \(C\) of the \(\theta\), because
the side of \(C_\theta\) is \(A'^{1/2}b^{-i}\). Hence \(\sum_\theta\|f_\theta\|_{p_c}^2\le C\sum_\kappa\|G_\kappa\|_{p_c}^2\), and [BD] gives the claim (with \(2\varepsilon\) for \(\varepsilon\)). \(\square\)

## II.3 Refined decoupling with the square function as a weight

For functions \(G_\tau\), \(\tau\in\mathcal D_j\), with \(\operatorname{supp}\hat G_\tau\subset\Theta(\tau)\) put \(G=\sum_\tau G_\tau\) and
\[
S=\Big(\sum_{\tau\in\mathcal D_j}|G_\tau|^2*w_\tau\Big)^{1/2}.
\]
If not all \(G_\tau\) vanish, then \(S>0\) everywhere.

**Proposition 3.1.** Let \(2\le p\le p_c\), \(\varepsilon>0\). There is \(C_\varepsilon=C(n,p,b,L,A,\varepsilon)\) such that for all \(j\ge0\) and all Schwartz functions \(G_\tau\) as above
\[
\int_{\mathbb R^n}|G|^{p_c}S^{-(p_c-p)}\,dX\ \le\ C_\varepsilon b^{j\varepsilon}\Big(\sum_{\tau\in\mathcal D_j}\|G_\tau\|_p^2\Big)^{p/2}. \tag{3.1}
\]

For \(p=p_c\) this is Lemma 2.1. For \(p=2\) the inequality is, up to rapidly decreasing tails, the dual form of a known one; this and the relation to refined decoupling are explained in the remark at the end of this section, which is not used later.
The induction in the following proof (decoupling at the scale \(R^{1/2}\) on small cubes, parabolic rescaling, \(R\to R^{1/2}\), where \(R=b^{2j}\)) is the one of Guth, Iosevich, Ou and Wang in [GIOW, Section 4]. It goes back to the refined Strichartz estimates of Du, Guth and Li and of Du, Guth, Li and Zhang, as C. Demeter explains in arXiv:2002.09525v1, Section 1.

*Proof.* Let \(\mathfrak D(j)\) be the best constant in (3.1), that is, with \(\mathfrak D(j)\) in place of \(C_\varepsilon b^{j\varepsilon}\). It is finite: by Cauchy-Schwarz and 2.3(ii), \(|G|^2\le b^{jd}\sum|G_\tau|^2\le Cb^{jd}S^2\), so
\(|G|^{p_c}S^{-(p_c-p)}\le(Cb^{jd})^{(p_c-p)/2}|G|^p\), and \(\|G\|_p\le b^{jd/2}(\sum\|G_\tau\|_p^2)^{1/2}\).

We claim that for \(j\ge2\) and \(i=\lceil j/2\rceil\)
\[
\mathfrak D(j)\le C_\varepsilon b^{i\varepsilon}\,\mathfrak D(j-i). \tag{3.2}
\]
Iterating (3.2) down to \(j=1\) takes at most \(1+\log_2j\) steps, and the sum of the numbers \(i\) is \(j-1\). So \(\mathfrak D(j)\le C_\varepsilon^{1+\log_2j}b^{j\varepsilon}\mathfrak D(1)\le C'_\varepsilon b^{2j\varepsilon}\), which is (3.1).

*Proof of (3.2).* Let \(\lambda=b^{2i}\in\{b^j,b^{j+1}\}\). For \(\kappa\in\mathcal D_i\) put \(G_\kappa=\sum_{\tau\in\mathcal D_j(\kappa)}G_\tau\) and \(S_\kappa^2=\sum_{\tau\in\mathcal D_j(\kappa)}|G_\tau|^2*w_\tau\). Then
\(G=\sum_\kappa G_\kappa\), \(S^2=\sum_\kappa S_\kappa^2\), and \(\operatorname{supp}\hat G_\kappa\subset\Theta_{L_1,A}(\kappa)\) by (2.1). We omit the \(\kappa\) with \(G_\tau=0\) for all \(\tau\subset\kappa\).

Tile \(\mathbb R^n\) by cubes \(Q\) of side \(\lambda\) with centres \(X_Q\). By 2.3(i), for all \(Y\in\mathbb R^n\)
\[
C^{-1}h_Q(Y)^{-N_0}\,S_\kappa(X_Q)^2\le S_\kappa(Y)^2\le Ch_Q(Y)^{N_0}\,S_\kappa(X_Q)^2,\qquad h_Q(Y)=1+\lambda^{-1}\operatorname{dist}(Y,Q), \tag{3.3}
\]
and the same for \(S\). Let \(\psi\) be a Schwartz function with \(|\psi|\ge1\) on \([-\frac12,\frac12]^n\) and \(\operatorname{supp}\hat\psi\subset B(0,1)\), and \(\psi_Q(X)=\psi(\lambda^{-1}(X-X_Q))\). The function \(G_\kappa\psi_Q\) has its Fourier
support in the \(b^{-2i}\)-neighbourhood of \(\Theta_{L_1,A}(\kappa)\), which is contained in \(\Theta_{L',A'}(\kappa)\) with \(L',A'\) depending only on \(n,L,A\). By Lemma 2.1
\[
\int_Q|G|^{p_c}\le\int\Big|\sum_\kappa G_\kappa\psi_Q\Big|^{p_c}\le C_\varepsilon b^{i\varepsilon}\Big(\sum_\kappa a_\kappa^{2/p_c}\Big)^{p_c/2},\qquad a_\kappa=\int|G_\kappa\psi_Q|^{p_c}. \tag{3.4}
\]
Write \(s_\kappa=S_\kappa(X_Q)>0\) and \(a_\kappa=s_\kappa^{p_c-p}b_\kappa\). By Hoelder's inequality with the exponents \(\frac{p_c}{p_c-p}\) and \(\frac{p_c}p\) (nothing to do if \(p=p_c\))
\[
\Big(\sum_\kappa a_\kappa^{2/p_c}\Big)^{p_c/2}=\Big(\sum_\kappa s_\kappa^{2\frac{p_c-p}{p_c}}\,b_\kappa^{2/p_c}\Big)^{p_c/2}\le\Big(\sum_\kappa s_\kappa^2\Big)^{\frac{p_c-p}2}\Big(\sum_\kappa b_\kappa^{2/p}\Big)^{p/2}
=S(X_Q)^{p_c-p}\Big(\sum_\kappa b_\kappa^{2/p}\Big)^{p/2}.
\]
On \(Q\) we have \(S^{-(p_c-p)}\le CS(X_Q)^{-(p_c-p)}\). Therefore
\[
\int_Q|G|^{p_c}S^{-(p_c-p)}\le C_\varepsilon b^{i\varepsilon}\Big(\sum_\kappa b_{\kappa,Q}^{2/p}\Big)^{p/2},\qquad
b_{\kappa,Q}=s_\kappa^{-(p_c-p)}\int|G_\kappa\psi_Q|^{p_c}\le C\int|G_\kappa|^{p_c}S_\kappa^{-(p_c-p)}h_Q^{-n-1}. \tag{3.5}
\]
In the last step we used (3.3), \(s_\kappa^{-(p_c-p)}\le Ch_Q(Y)^{N_0(p_c-p)/2}S_\kappa(Y)^{-(p_c-p)}\), and the rapid decay of \(\psi\). Now sum over \(Q\). Since \(p/2\ge1\), Minkowski's inequality in \(\ell^{p/2}\) and \(\sum_Qh_Q^{-n-1}\le C\) give
\[
\int|G|^{p_c}S^{-(p_c-p)}\le C_\varepsilon b^{i\varepsilon}\Big(\sum_\kappa\Big(\sum_Qb_{\kappa,Q}\Big)^{2/p}\Big)^{p/2}\le C_\varepsilon b^{i\varepsilon}\Big(\sum_\kappa\Big(\int|G_\kappa|^{p_c}S_\kappa^{-(p_c-p)}\Big)^{2/p}\Big)^{p/2}. \tag{3.6}
\]
For fixed \(\kappa\) the rescaling 2.2 maps \((G_\tau)_{\tau\subset\kappa}\) to a family of the same type indexed by \(\mathcal D_{j-i}\); by 2.3(iii) it maps \(S_\kappa\) to the function \(S\) of the new family. The integral of \(|G_\kappa|^{p_c}S_\kappa^{-(p_c-p)}\) and the numbers
\(\|G_\tau\|_p^p\) are multiplied by the same factor \(b^{i(d+2)}\). Hence \(\int|G_\kappa|^{p_c}S_\kappa^{-(p_c-p)}\le\mathfrak D(j-i)(\sum_{\tau\subset\kappa}\|G_\tau\|_p^2)^{p/2}\). Insert this into (3.6): the right-hand side is
\(C_\varepsilon b^{i\varepsilon}\mathfrak D(j-i)(\sum_\tau\|G_\tau\|_p^2)^{p/2}\). \(\square\)

**Corollary 3.2.** Let \(2\le p<p_c\), \(\eta>0\). There is \(C_\eta=C(n,p,b,L,A,\eta)\) such that for all \(j\) and \((G_\tau)_{\tau\in\mathcal D_j}\) as above
\[
\int|G|^p\le b^{j\eta p}\int S^p+C_\eta b^{-j\eta(p_c-p)/2}\Big(\sum_\tau\|G_\tau\|_p^2\Big)^{p/2}.
\]
*Proof.* Where \(|G|\le b^{j\eta}S\), use \(|G|^p\le b^{j\eta p}S^p\). Where \(|G|>b^{j\eta}S\), use \(|G|^p\le|G|^{p_c}(b^{j\eta}S)^{-(p_c-p)}\) and (3.1) with \(\varepsilon=\eta(p_c-p)/2\). \(\square\)

**Remark (comparison for \(p=2\)).** (a) Put \(R=b^{2j}\), \(\varkappa=\frac{n+1}2=(\frac{p_c}2)'\). In the present notation and up to tails, Theorem 4.1 of A. Carbery, M. Iliopoulou and H. Wang, arXiv:2302.11877v3, reads
\[
\int|G|^2w\le C_\varepsilon R^\varepsilon\Big(\int S^2w^\varkappa\Big)^{\frac1\varkappa}\big(\|G\|_2^2\big)^{1-\frac1\varkappa}\qquad(w\ge0).
\]
They call it essentially a reformulation of the refined decoupling theorem. For \(w=(|G|/S)^{p_c-2}\) both integrals are equal to \(I=\int|G|^{p_c}S^{-(p_c-2)}\), so \(I\le C_\varepsilon R^\varepsilon I^{1/\varkappa}(\|G\|_2^2)^{1-1/\varkappa}\), which is (3.1) for \(p=2\); conversely, (3.1) for \(p=2\) and Hölder's inequality give the displayed estimate.
See also A. Carbery, Z. K. Li, Y. Pang and P.-L. Yung, arXiv:2510.04345v2, Theorems 2.1 and 2.2, for curves.

(b) Let \(\delta_0>0\) and take \(N_0\ge n+\frac{n-1}{2\delta_0}\) in 2.3 (the proofs of II.2 and II.3 work for every \(N_0\ge n+1\), with constants that depend on \(N_0\)). Then (3.1) for \(p=2\) implies refined decoupling in the form in which the multiplicity is counted with tubes fattened by \(R^{\delta_0}\) (C. Demeter, arXiv:2002.09525v1, Theorem 1.4; cf. [GIOW, Theorem 4.2]).
Indeed, let \(G=\sum_TG_T\) be a sum of wave packets of height about \(h\). On a cube of side \(R^{1/2}\) which meets at most \(M\ge1\) fat tubes, \(S^2\le C(M+R^{\frac{n-1}2-\delta_0(N_0-n)})h^2\le C'Mh^2\). So on the union of these cubes \(\int|G|^{p_c}\le C(Mh^2)^{\frac{p_c}2-1}R^\varepsilon\sum_\tau\|G_\tau\|_2^2\le CR^\varepsilon M^{\frac{p_c}2-1}\sum_T\|G_T\|_{p_c}^{p_c}\).
Some fattening is necessary: if packets may be essentially supported in \(2T\) while the multiplicity is counted with \(T\), the estimate is false (S. Singh, V. P. Singh Parmar, arXiv:2608.28711v1, Theorem 1.1).
Conversely, (3.1) for \(2<p<p_c\) can be deduced from refined decoupling with fattened tubes by dyadic pigeonholing, as the audit of Part II points out.

## II.4 Almost orthogonality of the squares \(|F_\tau|^2\)

Let \((f_\theta)_{\theta\in\mathcal D_J}\) be a \(J\)-family, \(0\le j\le J\), \(F_\tau=\sum_{\theta\in\mathcal D_J(\tau)}f_\theta\) for \(\tau\in\mathcal D_j\), and \(C_1=2(L+\sqrt d+A)\).

**Proposition 4.1.** Let \(2<p<\infty\), \(q=p/2\), \(\alpha_q=\frac12\min(\frac1q,1-\frac1q)>0\). Let \(\rho_\tau\ge0\) \((\tau\in\mathcal D_j)\) with \(\sum\rho_\tau\le1\) and \(F_\tau=0\) whenever \(\rho_\tau=0\). Put
\[
\mu=\sup_{|e|=1,\ \sigma\in\mathbb R}\ \sum_{\tau\in\mathcal D_j:\ |c_\tau\cdot e-\sigma|\le C_1b^{-j}}\rho_\tau .
\]
Then, with \(C=C(n,p,b,L,A)\),
\[
\Big\|\sum_{\tau\in\mathcal D_j}|F_\tau|^2*w_\tau\Big\|_q\le C\sum_{\theta\in\mathcal D_J}\|f_\theta\|_p^2+C\mu^{\alpha_q}\max_{\rho_\tau>0}\frac{\|F_\tau\|_p^2}{\rho_\tau}.
\]

*Proof.* Let \(\zeta\in C_c^\infty(\mathbb R^d)\), \(\zeta=1\) on \(\{|\omega|\le1\}\), \(\operatorname{supp}\zeta\subset\{|\omega|\le2\}\), and let \(P\) be the multiplier operator with symbol \(\zeta(b^J\omega)\), where \((\omega,\sigma)\) are the frequency
variables. It is bounded on every \(L^s\), \(1\le s\le\infty\), with norm \(\|\check\zeta\|_1\). Write \(|F_\tau|^2=N_\tau+O_\tau\), \(N_\tau=P(|F_\tau|^2)\).

*The part \(N_\tau\).* \(|F_\tau|^2=\sum_{\theta,\theta'\subset\tau}f_\theta\bar f_{\theta'}\), and the frequencies \((\omega,\sigma)\) of \(f_\theta\bar f_{\theta'}\) satisfy \(|\omega-(c_\theta-c_{\theta'})|\le2Lb^{-J}\). So only pairs with
\(|c_\theta-c_{\theta'}|\le(2+2L)b^{-J}\) contribute to \(N_\tau\); for each \(\theta\) there are at most \(C\) such \(\theta'\). Hence \(\|N_\tau\|_q\le C\sum_{\theta\subset\tau}\|f_\theta\|_p^2\), and
\(\|\sum_\tau N_\tau*w_\tau\|_q\le C\sum_\theta\|f_\theta\|_p^2\).

*The part \(O_\tau\): location of the frequencies.* Let \((\omega,\sigma)=(\xi-\xi',\eta-\eta')\) with \((\xi,\eta)\in\Theta(\theta)\), \((\xi',\eta')\in\Theta(\theta')\), \(\theta,\theta'\subset\tau\), \(|\omega|\ge b^{-J}\). Then
\(|\sigma-(|\xi|^2-|\xi'|^2)|\le2Ab^{-2J}\le2Ab^{-j}|\omega|\), and
\(|\xi|^2-|\xi'|^2=2c_\tau\cdot\omega+\omega\cdot((\xi-c_\tau)+(\xi'-c_\tau))\), where \(|\xi-c_\tau|,|\xi'-c_\tau|\le(L+\sqrt d)b^{-j}\). So the Fourier transform of \(O_\tau\) (a Schwartz function) is supported in
\[
\Gamma_\tau=\{(\omega,\sigma):\ |\sigma-2c_\tau\cdot\omega|\le C_1b^{-j}|\omega|,\ |\omega|\ge b^{-J}\}. \tag{4.1}
\]
Let \(\chi\in C_c^\infty(\mathbb R)\), \(0\le\chi\le1\), \(\chi=1\) on \([-1,1]\), \(\operatorname{supp}\chi\subset[-2,2]\), and
\[
m_\tau(\omega,\sigma)=\chi\Big(\frac{b^j(\sigma-2c_\tau\cdot\omega)}{C_1|\omega|}\Big)\quad(\omega\ne0).
\]
In the variables \((\omega,\sigma')\), \(\sigma'=b^j(\sigma-2c_\tau\cdot\omega)\), this is the function \(\chi(\sigma'/(C_1|\omega|))\), which is homogeneous of degree \(0\) and smooth on \(\mathbb R^n\setminus\{0\}\) (it vanishes near
\(\omega=0\), \(\sigma'\neq0\)). By the Mikhlin multiplier theorem and the invariance of multiplier norms under linear changes of variables, the operator \(P_\tau\) with symbol \(m_\tau\) satisfies
\(\|P_\tau\|_{L^s\to L^s}\le C_s\) for \(1<s<\infty\), uniformly in \(\tau\) and \(j\). By (4.1), \(P_\tau(O_\tau*w_\tau)=O_\tau*w_\tau\).

*An operator.* Let \(\mathcal X\) be the disjoint union of copies \(\mathbb R^n_\tau\) of \(\mathbb R^n\), one for each \(\tau\) with \(\rho_\tau>0\), with the measure \(\rho_\tau dX\) on \(\mathbb R^n_\tau\). For \(g=(g_\tau)\) put \(Tg=\sum_\tau\rho_\tau P_\tau g_\tau\).
For \(1<s<\infty\), by Hoelder and \(\sum\rho_\tau\le1\),
\(\|Tg\|_s\le C_s\sum\rho_\tau\|g_\tau\|_s\le C_s(\sum\rho_\tau\|g_\tau\|_s^s)^{1/s}=C_s\|g\|_{L^s(\mathcal X)}\). For \(s=2\), by Plancherel and Cauchy-Schwarz,
\[
\|Tg\|_2^2=c_n\int\Big|\sum_\tau\rho_\tau m_\tau\hat g_\tau\Big|^2\le c_n\int\Big(\sum_{\tau:\,m_\tau(\omega,\sigma)\ne0}\rho_\tau\Big)\Big(\sum_\tau\rho_\tau|\hat g_\tau|^2\Big)\le\mu\,\|g\|_{L^2(\mathcal X)}^2 ,
\]
because \(m_\tau(\omega,\sigma)\ne0\) implies \(|c_\tau\cdot e-\frac{\sigma}{2|\omega|}|\le C_1b^{-j}\) with \(e=\omega/|\omega|\). By the Riesz-Thorin theorem (between \(s=2\) and some \(s\) close to \(1\) or large) and \(\mu\le1\), \(\|T\|_{L^q(\mathcal X)\to L^q}\le C\mu^{\alpha_q}\).

*Conclusion.* Apply this to \(g_\tau=\rho_\tau^{-1}O_\tau*w_\tau\). Since \(Tg=\sum_\tau O_\tau*w_\tau\) and \(\|O_\tau\|_q\le C\|F_\tau\|_p^2\),
\[
\Big\|\sum_\tau O_\tau*w_\tau\Big\|_q\le C\mu^{\alpha_q}\Big(\sum_\tau\rho_\tau\frac{\|O_\tau*w_\tau\|_q^q}{\rho_\tau^q}\Big)^{1/q}\le C\mu^{\alpha_q}\max_{\rho_\tau>0}\frac{\|F_\tau\|_p^2}{\rho_\tau}.\qquad\square
\]

## II.5 Proof of Theorem A

Fix \(n,p,b,L,A,C_0,\gamma\) and put \(q=p/2>1\). For \(J\ge0\) let \(B_J\) be the smallest number such that
\[
\Big\|\sum_\theta f_\theta\Big\|_p^2\le B_J^2\sum_\theta m(\theta) \tag{5.1}
\]
for all \(J\)-families \((f_\theta)\) and all \(m\) with \(\mathrm{NC}(C_0,\gamma)\) and \(\|f_\theta\|_p^2\le m(\theta)\). By Cauchy-Schwarz \(B_J\le b^{Jd/2}<\infty\).

*Rescaling.* Let \((f_\theta),m\) be admissible in (5.1), \(0\le j\le J\), \(\tau\in\mathcal D_j\), \(m(\tau):=\sum_{\theta\in\mathcal D_J(\tau)}m(\theta)\). By 2.2 the functions \(\tilde f_\theta\), \(\theta\subset\tau\), form a \((J-j)\)-family with the same \(L,A\), and
\(\tilde m(\tilde\theta)=b^{-2j(d+2)/p}m(\theta)\) is an admissible majorant for it: the condition NC for \(\tilde m\) and a cube \(\tilde Q\in\mathcal D_i\) is the condition NC for \(m\) and the cube \(Q\in\mathcal D_{i+j}\) that corresponds to
\(\tilde Q\), with the same \(u\). Hence
\[
\|F_\tau\|_p^2\le B_{J-j}^2\,m(\tau),\qquad\tau\in\mathcal D_j. \tag{5.2}
\]

*One step.* Let \(m\) be normalised by \(\sum_\theta m(\theta)=1\), let \(1\le j\le J\) with \(b^j\ge C_1+\sqrt d\), and \(\rho_\tau=m(\tau)\). If \(\rho_\tau=0\) then \(F_\tau=0\). If \(|c_\tau\cdot e-\sigma|\le C_1b^{-j}\), then \(|c_\theta\cdot e-\sigma|\le(C_1+\sqrt d)b^{-j}\) for all \(\theta\subset\tau\).
So NC with \(Q=[0,1)^d\) and \(u=(C_1+\sqrt d)b^{-j}\in[b^{-J},1]\) gives \(\mu\le Cb^{-j\gamma}\), where \(C\) depends also on \(C_0\). Let \(\eta>0\). By (2.1) we can apply Corollary 3.2 to \(G_\tau=F_\tau\) (with \(L_1\) in place of \(L\)); then Proposition 4.1, (5.2), and
\(\sum\|f_\theta\|_p^2\le1\) give
\[
\|F\|_p^p\le b^{j\eta p}\Big\|\sum_\tau|F_\tau|^2*w_\tau\Big\|_q^q+C_\eta b^{-j\eta(p_c-p)/2}\Big(\sum_\tau\|F_\tau\|_p^2\Big)^q
\le b^{j\eta p}\,C\big(1+b^{-j\gamma\alpha_qq}B_{J-j}^{p}\big)+C_\eta b^{-j\eta(p_c-p)/2}B_{J-j}^p .
\]
Choose \(\eta=\gamma\alpha_q/4\); then \(\eta p=\frac12\gamma\alpha_qq\), and
\[
B_J^p\le Cb^{j\gamma\alpha_qq/2}+\big(Cb^{-j\gamma\alpha_qq/2}+C_\eta b^{-j\eta(p_c-p)/2}\big)B_{J-j}^p .
\]
Now fix \(j=j_0\), depending only on \(n,p,b,L,A,C_0,\gamma\), so large that the bracket is at most \(\frac12\) and \(b^{j_0}\ge C_1+\sqrt d\). Then \(B_J^p\le C_*+\frac12B_{J-j_0}^p\) for all \(J\ge j_0\), with \(C_*\) independent of \(J\), and \(B_J\le b^{j_0d/2}\) for \(J<j_0\). By induction
\(B_J^p\le2C_*+b^{j_0dp/2}\) for all \(J\). \(\square\)

**Remark (which families can have a loss).** We prove the statement on sequences of families in II.0. Let \(m(\theta)=\|f_\theta\|_p^2\), \(m(Q)=\sum_{\theta\in\mathcal D_J(Q)}m(\theta)\), and for \(Q\in\mathcal D_i\) let \(\kappa_Q(u)\) be the largest fraction of \(m(Q)\) which lies in a slab of relative width \(u\), that is in a set \(\{\theta\in\mathcal D_J(Q):|c_\theta\cdot e-\sigma|\le ub^{-i}\}\).
Let \(u_0\in(0,1]\), \(\lambda\in(0,1)\), and suppose that \(\kappa_Q(u_0)\le\lambda\) for all cubes \(Q\) of side at least \(b^{-J}/u_0\). Let \(Q\in\mathcal D_i\) and \(b^{-(J-i)}\le u\le u_0\), and let \(l\ge0\) be the largest integer with \(b^lu\le u_0\); then \(i+l\le J\). In each \(Q'\in\mathcal D_{i+l}\), \(Q'\subset Q\), the slab has the relative width \(b^lu\le u_0\), and the side of \(Q'\) is at least \(b^{-J}/u_0\);
so the slab contains at most \(\lambda m(Q')\) of the mass of \(Q'\). The cubes \(Q'\) that it meets lie in the slab of relative width \(Mu\) with the same \(e,\sigma\), \(M=1+\sqrt d\,b/u_0\), because \(b^{-l}<bu/u_0\). Hence \(\kappa_Q(u)\le\lambda\,\kappa_Q(Mu)\). Iteration gives \(\mathrm{NC}(C_0,\gamma)\) with \(C_0,\gamma\) depending only on \(u_0,\lambda,b,d\) (for \(u>u_0\) take \(C_0\ge u_0^{-1}\)),
and Theorem A bounds the quotient \(\|\sum f_\theta\|_p/(\sum\|f_\theta\|_p^2)^{1/2}\) by a constant that does not depend on the family. So a sequence of families whose quotients tend to infinity has only finitely many members with this property. (For measures this self-improvement is Remark 1.2 of Baker, Khalil and Sahlsten, arXiv:2407.16699v3.)

## II.6 Proof of Theorem B

For \(p=2\) the supports \(\Theta(\theta)\) have bounded overlap, so \(\|\sum f_\theta\|_2\le C(\sum\|f_\theta\|_2^2)^{1/2}\), and (1.1) follows from Hoelder's inequality. Let \(2<p<p_c\), \(b=2\), \(N=2^{Jd}=|\mathcal D_J|\), \(a(\theta)=\|f_\theta\|_p^2\).

If \(r=\infty\), take \(m\equiv\max a\). It satisfies NC with \(\gamma=1\) and \(C_0=C_0(d)\), because for \(2^{-(J-i)}\le u\le1\) at most \(Cu|\mathcal D_J(Q)|\) of the cubes \(\theta\in\mathcal D_J(Q)\), \(Q\in\mathcal D_i\), have \(|c_\theta\cdot e-\sigma|\le u2^{-i}\) (their union lies in the intersection of
\(Q\) with a slab of width \(\le Cu2^{-i}\)). Theorem A gives (1.1).

Let \(2<r<\infty\), \(s=r/2>1\), \(g=a^s\). For a dyadic cube \(Q\) write \(|Q|_J=|\mathcal D_J(Q)|\) and \(\langle g\rangle_Q=|Q|_J^{-1}\sum_{\theta\subset Q}g(\theta)\). Let
\[
Mg(\theta)=\sup_{Q\supset\theta}\langle g\rangle_Q\quad(Q\in\textstyle\bigcup_{i\le J}\mathcal D_i),\qquad m=(Mg)^{1/s}.
\]
(1) \(m(\theta)\ge a(\theta)\) (take \(Q=\theta\)).

(2) \(\sum_\theta m(\theta)\le C_sN^{1-1/s}(\sum_\theta g(\theta))^{1/s}\) with \(C_s=\frac s{s-1}\). Indeed, for \(t>0\), \(\{Mg>t\}\) is the disjoint union of the maximal dyadic cubes with \(\langle g\rangle_Q>t\), so \(|\{Mg>t\}|\le t^{-1}\sum g\), and
\(\sum m=\int_0^\infty|\{Mg>\lambda^s\}|d\lambda\le\int_0^\infty\min(N,\lambda^{-s}\textstyle\sum g)\,d\lambda=C_sN^{1-1/s}(\sum g)^{1/s}\).

(3) \(m\) satisfies NC with \(\gamma=1-\frac1s=1-\frac2r\) and \(C_0=C_0(d,r)\). Let \(Q\in\mathcal D_i\) and \(E\subset\mathcal D_J(Q)\). For \(\theta\subset Q\), \(Mg(\theta)=\max(M_Qg(\theta),h_Q)\), where \(M_Q\) uses only the cubes contained in \(Q\) and \(h_Q=\sup_{Q'\supsetneq Q}\langle g\rangle_{Q'}\) (\(h_Q=0\) for \(Q=[0,1)^d\)) does not depend on \(\theta\). As in (2),
\[
\sum_{\theta\in E}m(\theta)\le\int_0^\infty\min\Big(|E|,\lambda^{-s}\sum_{\theta\subset Q}g\Big)d\lambda+|E|h_Q^{1/s}=C_s|E|^{1-\frac1s}|Q|_J^{\frac1s}\langle g\rangle_Q^{1/s}+|E|h_Q^{1/s}\le(C_s+1)\Big(\frac{|E|}{|Q|_J}\Big)^{1-\frac1s}\sum_{\theta\subset Q}m(\theta),
\]
since \(\sum_{\theta\subset Q}m(\theta)\ge|Q|_J\max(\langle g\rangle_Q,h_Q)^{1/s}\). For \(E=\{\theta\in\mathcal D_J(Q):|c_\theta\cdot e-\sigma|\le u2^{-i}\}\) we have \(|E|\le Cu|Q|_J\), as for \(r=\infty\).

By Theorem A, (1)-(3), \(\|\sum f_\theta\|_p\le C(\sum m)^{1/2}\le CN^{\frac12-\frac1r}(\sum_\theta\|f_\theta\|_p^r)^{1/r}\), and \(N^{\frac12-\frac1r}=\rho^{-d(\frac12-\frac1r)}\). \(\square\)

## II.7 Sharpness and proofs of the corollaries

**Sharpness of the power in Theorem B.** Let \(\psi\) be Schwartz, \(|\psi|\ge1\) on the unit ball, \(\operatorname{supp}\hat\psi\subset B(0,1)\), and \(f_\theta(X)=e^{i(x\cdot c_\theta+t|c_\theta|^2)}\psi(\rho^2X)\). This is a \(J\)-family for suitable \(L,A\) depending on \(d\). Let \(B=B(0,\rho^{-2})\).
The frequencies are \(\rho\)-separated and \(\rho^{-2}\ge C\rho^{-1}\) for small \(\rho\), so \(\int_B|\sum f_\theta|^2\ge cN|B|\), and by Hoelder's inequality \(\|\sum f_\theta\|_p\ge|B|^{\frac1p-\frac12}\|\sum f_\theta\|_{L^2(B)}\ge cN^{1/2}|B|^{1/p}\). The right-hand side
of (1.1) is \(\sim\rho^{-d(\frac12-\frac1r)}N^{1/r}|B|^{1/p}=N^{1/2}|B|^{1/p}\).

**Corollary C.** For \(p=2\) this is Plancherel's theorem. Let \(p>2\). For the cover in 2.4 choose a partition of the union of the cubes \(C_\theta\) into boxes \(C_\theta'\subset C_\theta\); then \(f=\sum_\theta1_{C'_\theta}(D_x)f_\theta\), and the operators \(1_{C'_\theta}(D_x)\) are bounded on \(L^p\) uniformly in \(\theta\) (half-space multipliers, as in the proof of Lemma 2.1). So it suffices to consider partitions.
After a translation in the sense of 2.2 (\(s=1\)) the cube \(\{|\xi_i|\le\frac12\}\) becomes \([0,1]^d\). Let \(2^{-J}\le\delta^{1/2}<2^{-J+1}\). Assign to every cap of the decomposition a cube of \(\mathcal D_J\) at distance \(\le C\delta^{1/2}\) from its centre, such that
each cube is used at most \(C_d\) times, and add the \(f_\theta\) that are assigned to the same cube. This gives a \(J\)-family with \(L,A\) depending only on \(d\) (functions in \(L^p\); see the remark in II.1). Apply Theorem B with \(r=p\): \(\rho^{-d(\frac12-\frac1p)}\sim\delta^{-\frac{n-1}4+\frac{n-1}{2p}}\).

**Corollary D.** Let \(2^{-J}\le\rho<2^{-J+1}\). Assign to each \(\xi\in\Lambda\) a cube \(\theta(\xi)\in\mathcal D_J\) whose closure contains \(\xi\); at most \(C_d\) points are assigned to a cube. With \(\psi\) as above put
\(f_\theta(X)=\sum_{\theta(\xi)=\theta}a_\xi e^{i(x\cdot\xi+t|\xi|^2)}\psi(R^{-1}(X-X_B))\). The Fourier support lies in the \(R^{-1}\)-neighbourhood, \(R^{-1}\le\rho^2\), of the points \((\xi,|\xi|^2)\), so this is a \(J\)-family with \(L,A\) depending on \(d\), and
\(\|f_\theta\|_p\le CR^{n/p}\sum_{\theta(\xi)=\theta}|a_\xi|\). Now (1.1) gives the claim. For the torus put \(\xi=(k+N\mathbf 1)/(2N)\), \(\rho=\frac1{2N}\): then \(k\cdot x+|k|^2t=\xi\cdot x'+|\xi|^2t'+\phi(x,t)\) with \(x'=2Nx-4N^2t\mathbf 1\), \(t'=4N^2t\) and \(\phi\) independent of \(k\); let \(R\to\infty\) and use the periodicity.
For \(\sum_i\beta_ik_i^2\) in place of \(|k|^2\), \(\beta_i>0\), use \(\xi_i=(\beta_i/\max\beta)^{1/2}(k_i+N)/(2N)\); the bound holds on \(\mathbb T^d\times[0,1]\) with constants depending on \(\beta\) (take \(R\sim N^2\) and use the periodicity in \(x\)).

**Corollary E.** For \(p=2\) use orthogonality. Let \(p>2\) and \(m(\theta)=\|f_\theta\|_p^2\). For \(Q\in\mathcal D_i\) the set \(\mathcal C_J\cap\mathcal D_J(Q)\) is empty or a translate of \(b^{-i}\mathcal C_{J-i}\). So it suffices to prove
\(\#\{\theta\in\mathcal C_J:|c_\theta\cdot e-\sigma|\le u\}\le Cu^\gamma|D|^J\) for \(b^{-J}\le u\le1\), with \(C,\gamma\) depending only on \(b,D\); there are finitely many sets \(D\) for given \(b,d\). Let \(V_1,V_2,\dots\) be independent and uniformly distributed in \(D\), \(Y=\sum_{i\ge1}b^{-i}V_i\), and
\(\kappa(u)=\sup_{e,\sigma}\mathbb P(|Y\cdot e-\sigma|\le u)\). If the cube with the digits \(V_1,\dots,V_J\) is counted, then \(|Y\cdot e-\sigma|\le u+\sqrt db^{-J}\); so the number is at most \(|D|^J\kappa((1+\sqrt d)u)\), and we need \(\kappa(u)\le Cu^\gamma\). The support \(E\) of the law of \(Y\) is compact and not contained
in a hyperplane (vary \(V_1\)). By compactness there is \(u_0\in(0,1)\) such that for all \(e,\sigma\) there is \(y\in E\) with \(|y\cdot e-\sigma|>2u_0\). Let \(\sqrt db^{-k}\le u_0\). Then for every slab \(\{|y\cdot e-\sigma|\le u_0\}\) there is a word \((v_1,\dots,v_k)\in D^k\) such that no \(Y\) with these first digits lies in the slab.
Conditioning on the first \(k\) digits we get \(\kappa(u)\le(1-|D|^{-k})\kappa(b^ku)\) for \(u\le u_0\), and iteration gives \(\kappa(u)\le Cu^\gamma\) for some \(\gamma\in(0,1]\). \(\square\)

## II.8 What this does and does not settle

* **Settled:** for every \(n\ge2\) and the whole range \(2\le p<p_c\), the factor \(\delta^{-\varepsilon}\) can be removed in \(\ell^r\) decoupling for every \(r>2\), in particular in \(\ell^p\) decoupling, and in \(\ell^2\) decoupling for families that satisfy the non-concentration condition.
* **Not settled:** the question of Bourgain and Demeter itself (\(\ell^2\), arbitrary families) for \(n\ge4\) and \(p\ge\frac{2(n-1)}{n-2}\). *In a small part at the left end of this range the inequality without loss is proved, for every \(n\ge4\), in `NOTE-BEYOND-THE-ENERGY-EXPONENT.md`.* The constant given by the proof of Theorem B tends to infinity as \(r\to2\). Whether the best constant stays bounded is exactly the \(\ell^2\) question (let \(r\to2\) for fixed \(J\); conversely use Hölder's inequality). The proof gives no information when, at most scales \(b^{-j}\), the mass in some \(Cb^{-j}\)-neighbourhood of a hyperplane is at least \(b^{-o(j)}\) times the total mass: at such a scale
  Proposition 4.1 gives no gain, and Corollary 3.2 loses \(b^{j\eta p}\).
* The endpoint \(p=p_c\) is not touched. No explicit constants are given; they depend on the constant \(C_\varepsilon\) of Bourgain and Demeter for one small \(\varepsilon\).
* For \(n=2\), Theorems A and B are contained in the lossless \(\ell^2\) theorem of Du (arXiv:2612.14426) for all \(p<6\); for \(n=3\) they are contained in the \(\ell^2\) result for \(p<4\) ([P3], Theorem A, see Part I, Section 2; or Theorem 1); for \(p<\frac{2(n-1)}{n-2}\), \(n\ge4\), they are contained in Theorem 1. New range: \(n\ge4\),
  \(\frac{2(n-1)}{n-2}\le p<p_c\). The proof given here is the same for all \(n\) and is independent of those results.

## II.9 What is new and what is due to others

* Due to others: the \(\ell^2\) decoupling theorem [BD]; refined decoupling ([GIOW, Theorem 4.2]; found independently by Du and Zhang, as stated there), its proof by induction on scales, and its weighted form for \(p=2\) (Carbery, Iliopoulou and Wang; see the remark in II.3); Theorem B with a factor \(\delta^{-\varepsilon}\), and the sharpness of its exponent up to \(\delta^{-\varepsilon}\) (T. Yang; Guo, Oh, Zhang and Zorin-Kranich; see II.1).
  The idea to split \(\sum|F_\tau|^2\) into a part with low frequencies and a part whose pieces are almost orthogonal is the high-low method. It is used by L. Guth, N. Solomon and H. Wang, arXiv:1904.05468v1, for incidences of tubes, and for \(n=2\) by L. Guth, D. Maldague and H. Wang, arXiv:2009.07953v1, for decoupling with a logarithmic loss; for \(n=2\) and \(p<6\) Du removed the loss with pruning ideas from that paper and a telescoping argument inspired by Z. K. Li and P.-L. Yung, arXiv:2609.33949v1.
  The fact that \((Mg)^{1/s}\) is an \(A_1\) weight is due to Coifman and Rochberg (the short dyadic argument is included).
* New here, as far as we know: Theorems A and B with their complete proof; the majorant form of Theorem A and the deduction of Theorem B from it; Corollary E; a short proof of (3.1) without wave packets and pigeonholing. We did not find Theorem A or Theorem B in the literature that we could search; this is not a proof of novelty.

**References (read at the cited places).**
[BD] J. Bourgain, C. Demeter, *The proof of the \(l^2\) decoupling conjecture*, arXiv:1403.5335 (TeX source of the last arXiv version, file dated July 2015), Theorem 1.1 and the definitions before it.
[GIOW] L. Guth, A. Iosevich, Y. Ou, H. Wang, *On Falconer's distance set problem in the plane*, arXiv:1808.09346v1 (August 2018), Section 4, Theorem 4.2 (used only for comparison).
The following papers are cited only for comparison and credit; no result of them is used.
J. Du, *Parabola decoupling inequalities with constant loss*, arXiv:2612.14426v1 (9 December 2026), Theorem 1.1 and Section 1.2.
A. Carbery, M. Iliopoulou, H. Wang, *Some sharp inequalities of Mizohata-Takeuchi-type*, arXiv:2302.11877v3 (19 August 2024), Theorem 4.1.
A. Carbery, Z. K. Li, Y. Pang, P.-L. Yung, *A weighted formulation of refined decoupling and inequalities of Mizohata-Takeuchi-type for the moment curve*, arXiv:2510.04345v2 (13 December 2026), Theorems 2.1, 2.2.
C. Demeter, *On the refined Strichartz estimates*, arXiv:2002.09525v1 (21 February 2020), Section 1.
S. Singh, V. P. Singh Parmar, *Repairing the refined-decoupling proof of the 5/4 planar pinned Falconer theorem*, arXiv:2608.28711v1 (28 August 2026), Theorem 1.1.
T. Yang, *Sharp \(\ell^q(L^p)\) decoupling for paraboloids*, arXiv:2404.17748v3 (3 May 2024), Theorems 4, 8.
S. Guo, C. Oh, R. Zhang, P. Zorin-Kranich, *Decoupling inequalities for quadratic forms*, arXiv:2011.09451v2 (5 February 2022), Theorem 1.1.
L. Guth, N. Solomon, H. Wang, *Incidence estimates for well spaced tubes*, arXiv:1904.05468v1 (10 April 2019), proof of Proposition 2.1.
L. Guth, D. Maldague, H. Wang, *Improved decoupling for the parabola*, arXiv:2009.07953v1 (16 September 2020), Sections 1, 2.
Z. K. Li, P.-L. Yung, *An improved high-low method for the parabola*, arXiv:2609.33949v1 (27 September 2026), as quoted by Du.
T. Das, L. Fishman, D. Simmons, M. Urbański, *Extremality and dynamically defined measures, part I*, arXiv:1504.04778v5 (15 February 2017), Definition 1.1.
O. Khalil, *Exponential mixing via additive combinatorics*, arXiv:2305.00527v3 (28 December 2024), Section 1.2.
S. Baker, O. Khalil, T. Sahlsten, *Fourier decay from \(L^2\)-flattening*, arXiv:2407.16699v3 (20 December 2024), Definition 1.1, Remark 1.2.
Y. Deng, C. Fan, S. Guo, Z. Guo, Y. Luo, *Sharp Strichartz estimates on the one-dimensional torus*, arXiv:2609.18670v2 (28 October 2026), Corollary 1.2.
K. Yang, arXiv:2612.31158v1 (18 December 2026), Theorems 1.5, 1.7; Z. Wang, Hexagon 2612.09439v2 (27 December 2026), Theorem 1.1 (titles in Part I, Section 11).
A. Chang, J. de Dios Pont, R. Greenfeld, A. Jamneshan, Z. K. Li, J. Madrid, *Decoupling for fractal subsets of the parabola*, arXiv:2012.11458v2 (8 December 2021), Theorem 1.1.
C. Demeter, Y. Fu, *Decoupling for AD-regular sets on the parabola*, arXiv:2605.24109v1 (22 May 2026), Theorem 1.
The papers of Kleinbock, Lindenstrauss and Weiss and of Coifman and Rochberg were not read.
