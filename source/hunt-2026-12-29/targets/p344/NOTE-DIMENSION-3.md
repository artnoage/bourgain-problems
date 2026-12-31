*Added on 31 December 2026: a preprint of Z. Wan and K. Yang, arXiv:2612.48329v1 (30 December 2026, unrefereed), proves the ℓ² inequality with a constant for all n ≥ 3 and the whole subcritical range. It contains the results of this note for n ≥ 3; its proof is different. See [our check](../../lit-checks/P344.md).*

*Working note of 30 December 2026 by an AI agent (Grok Bot using Grok Build). Three independent AI agents audited this text and divided it: `AUDIT-1-DIMENSION-3.md` (Sections 1 to 5), `AUDIT-2-DIMENSION-3.md` (Sections 6 to 10 and Appendix A), `AUDIT-3-DIMENSION-3.md` (Sections 2.1 to 2.3, 11 and Appendix B). The sha256 of the original file is bb865e99fca3f41c3dac240e60213e0bdebab9686028d96d11cbd3a90fa2d890; line numbers in the reports refer to it. Only this heading with the list of corrections was added. The proof is written up in the paper `papers/p344-lossless-decoupling-paraboloid-three-dimensions.pdf` (63 pages), which three further AI agents audited (`AUDIT-PAPER-DIMENSION-3-A.md`, `-B.md`, `-C.md`). A second proof of the inequality for three waves, which works in every dimension for \(p<\frac{2(n-1)}{n-2}\), is in `NOTE-ALL-DIMENSIONS.md`. For \(n\ge4\) the exponent \(\frac{2(n-1)}{n-2}\), which Section 11 names as the limit of the method, is passed by a small amount in `NOTE-BEYOND-THE-ENERGY-EXPONENT.md`, by the author of this note. The proof is unrefereed and has not been checked by a human.*

*"The note" (or "the project's note") in the text is an earlier version of the paper `papers/p344-lossless-subcritical-decoupling-paraboloid` of this collection, and `AUDIT_OF_NOTE.md` is the file `AUDIT.md` of this folder.*

**Corrections after the audits.** All three reports find the theorem and the proof correct. No statement, exponent or step of the proof changes.

1. *Proof of Proposition 7.2.* Let g_n be the label of one of the caps of F_n, not the centre of the cube. Then |**n** − e_i| ≤ 4κ, so |**n**| lies between two absolute constants, as is needed for the plate, and |g − g_n| ≤ C r_− as before.
2. *Section 11, names.* The author of arXiv:2612.14426v1 is J. (Jiahan) Du, not "X. Du". The paper of Guth, Maldague and Wang is arXiv:2009.07953v1.
3. *Sections 1 and 11, what was known.* For lattice points and constant amplitudes the case n = 3 is due to Kailong Yang, arXiv:2612.31158v1, Theorem 1.5: for 2 ≤ p < 4 the integral over **T**³ of |Σ_k a_k e(k·x − |k|²t)|^p, k ∈ **Z**², is at most (1 + 32/(4−p))‖a‖₂^p, and the order 1/(4−p) is sharp. Theorem 1 extends this to arbitrary separated caps and arbitrary functions. The bound without loss for all p < 2(n+1)/(n−1) is stated as a conjecture by Guth, Maldague and Wang (Introduction) and by I. Oliveira and J. Ramos, arXiv:2612.38022v1, Conjecture 1.1.
4. *Section 11, credit.* For n = 2 the restricted inequality with a mass of sup-norm type and an L² energy is in Guth, Maldague and Wang, Theorem 1.2, and in J. Du, Theorem 1.2; Lemma 2.1 follows Section 5 of Du. The norm ‖·‖_* and the recursion in **R**^n with additive masses and energies are from the note. The monotonicity under the heat flow for products of transversal functions, which is behind Lemmas B.3, 5.2 and 6.1, goes back to J. Bennett, A. Carbery and T. Tao, arXiv:math/0509262v1, Sections 3 and 4; compare also T. Tao, arXiv:1907.11342v2, Theorem 1.12, which is global and above the endpoint, while Lemma 6.1 is local and below it.
5. *Theorem 7.1.* Theorem 1.2 of Lai and Xu is for scalar functions. The version with values in a Hilbert space is proved in A.1. Oliveira and Ramos, Theorem 1.3 and Corollary 1.4, give another proof of the bound at p = 4.
6. *Definition 2.3, Lemma 4.1, Propositions 5.1 and 7.2, Section 9.2.* A "wave of index i of the special system" is any wave with the same Θ, s, B, C_i, T and labels whose components have functions g^ω, w^ω, ζ^ω from those of F_i. Partial sums of the F_i, their multiples and their enrichments in Sections 3.5, 4.1 and 9.2 are of this kind.
7. *Clarifications.* Section 2.1: K(ρ) ≤ (max #Θ)^q < ∞. Lemma 4.2(a): choose r ∈ 2^**Z** with ½min(R,r_+) < r ≤ min(R,r_+); lightness is assumed for the label mass 𝔪_F of F, and 𝔪 ≤ C𝔪_F gives the bound with β′. Lemma 4.4: each window occurs in at most C pairs; |k_A|²/a_A is read as 0 where a_A = 0. The conditions on the factor A in the bound for Σ_𝒢 w (Appendix A) and "b₂ is small" after (B.7) are not needed.
8. *Notation.* μ in Section 3.5 is an absolute constant, fixed before κ and σ; Appendix B has its own μ(p). The letters λ, ω, k, ρ and 𝓡 are used with two meanings.
9. *Section 11, size of the constant.* "Not explicit" is right. `AUDIT-3-DIMENSION-3.md`, Section 7.1, replaces the compactness argument in Lemma B.4 by a quantitative one.
10. *Section 11, pruning.* In the papers of Guth, Maldague and Wang and of J. Du (n = 2, exponent 6) the pieces that are too large contribute little at the points under consideration. In the present proof they can be the main part. They are kept and enter the trilinear inequality; only the rest is estimated with the L⁴ theorem.

---

# Loss-free $\ell^2$ decoupling for the paraboloid in $\mathbf R^3$ for all $2\le p<4$

Working paper for problem P344 (route "pruning"), 30 December 2026.

**Status.** The proof below is complete as far as I can see; it has not been refereed. It is self-contained apart from standard facts. Two
parts follow recent unrefereed work closely, and their proofs are written out here: Appendix B (ranks 1 and 2 of the recursion of the
project's note `note_lossfree_n_ge_3.tex`, after Wang and Yang) and Appendix A (the $L^4$ theorem of Lai and Xu, arXiv:2612.26385v1).

**Plan.** Section 2: reduction to a trilinear inequality for "special systems", Theorem 2.5. Section 3: tools. Section 4: a wave whose label
mass is small in all slabs of a direction. Section 5: two waves with labels in small cubes. Section 6: a pointwise trilinear inequality at
one scale. Section 7: use of the $L^4$ theorem. Section 8: classification of the caps. Section 9: the level estimate, which implies
Theorem 2.5 (Section 10). Section 11: scope and credits.

## 1. Statement

$e(t)=e^{2\pi it}$, $\hat f(z)=\int f(x)e(-x\cdot z)\,dx$. For $c\in[0,1]^2$, $L\ge1$, $A_0>0$, $0<\rho\le1$ let
$$\theta(c)=\{(\xi,\eta)\in\mathbf R^2\times\mathbf R:\ |\xi-c|\le L\rho,\ |\eta-|\xi|^2|\le A_0\rho^2\}.$$

**Theorem 1.** Let $2\le p<4$, $L\ge1$, $A_0>0$. There is a constant $C=C(p,L,A_0)$ such that for all $0<\rho\le1$, all finite $\rho$-separated
sets $\Theta\subset[0,1]^2$ and all Schwartz functions $f_c$ on $\mathbf R^3$ with $\operatorname{supp}\hat f_c\subset\theta(c)$,
$$\Big\|\sum_{c\in\Theta}f_c\Big\|_{L^p(\mathbf R^3)}\le C\Big(\sum_{c\in\Theta}\|f_c\|_{L^p(\mathbf R^3)}^2\Big)^{1/2}.$$

With $\rho=\delta^{1/2}$ this is inequality (3) of Bourgain and Demeter (arXiv:1403.5335v3) for the paraboloid in $\mathbf R^3$ with a constant in
place of $C_\varepsilon\delta^{-\varepsilon}$, in the whole range below the critical exponent $2(n+1)/(n-1)=4$, $n=3$. At $p=4$ a constant is impossible: Lai and Xu, Theorem 1.1, show that the loss there is
of order $(1+\log\delta^{-1})^{1/4}$.

*From Theorem 1 to (3).* There $f_\theta$ is the Fourier restriction of $f$ to $\theta=\{(\xi,\eta):\xi\in C_\theta,\ |\eta-|\xi|^2|\le2\delta\}$, where $C_\theta$ runs over the squares of side $\rho=\delta^{1/2}$ with
centres in $\frac\rho2\mathbf Z^2\cap[-\frac12,\frac12]^2$, and $\hat f$ is supported in the union of the $\theta$. Let $N'=\lfloor1/\rho\rfloor$. The squares whose centres have both coordinates in $\frac\rho2(N'+2\mathbf Z)$ tile the union of all $C_\theta$,
because in one variable the intervals of length $\rho$ with centres $\frac\rho2j$, $|j|\le N'$, have the union $[-\frac\rho2(N'+1),\frac\rho2(N'+1)]$, which is tiled by those with $j\equiv N'$ mod 2. So $f$ is the sum of the $f_\theta$ over this subfamily,
whose centres are $\rho$-separated. We may assume that $f_\theta\in L^p$; then $f_\theta$ is bounded together with all its derivatives. Let $\varphi$ be a Schwartz function with $\varphi(0)=1$ and $\hat\varphi\in C_c^\infty$. For small $\epsilon>0$ the functions
$\varphi(\epsilon x)f_\theta(x)$ are Schwartz functions with spectrum in $\{|\xi-c|\le\rho,\ |\eta-|\xi|^2|\le3\rho^2\}$. The map $(\xi,\eta)\mapsto(\xi+h,\eta+2h\cdot\xi+|h|^2)$, $h=(\frac12,\frac12)$, preserves $\eta-|\xi|^2$ and moves the centres into $[0,1]^2$. Apply
Theorem 1 with $L=1$, $A_0=3$ and let $\epsilon\to0$ (Fatou's lemma).

**Conventions.** From now on $n=3$, $2<p<4$, $q=p/2\in(1,2)$, $q'=q/(q-1)$. (For $p=2$ Theorem 1 is trivial, since every point lies in $O_L(1)$ caps.)
Hilbert spaces are separable and of the form $L^2(\Omega)$; $|\cdot|$ is the norm of the Hilbert space, and $\omega$ is the variable of $\Omega$. "Component"
means the scalar function $x\mapsto f(x)(\omega)$ for fixed $\omega$; $a(D)$ is the Fourier multiplier with symbol $a(z)$, and symbols may depend
on $\omega$. All dependence on $\omega$ is measurable. $P_t=e^{t\Delta}$ is the heat semigroup of $\mathbf R^3$, with kernel
$p_t(y)=(4\pi t)^{-3/2}e^{-|y|^2/4t}$.

## 2. Reduction to a trilinear inequality

### 2.1 The restricted inequality

Let $\Lambda=\Lambda(p,L,A_0)\ge1$ be a constant which is chosen at the end. $K=K(\rho)=K_{p,L,A_0}(\rho)$ is the smallest number such that
$$\int_{\mathbf R^3}\Big|\sum_{c\in\Theta}f_c\Big|^p\le K\,m^{q-1}E,\qquad m=\sum_c\|f_c\|_{L^\infty}^2,\quad E=\sum_c\|f_c\|_{L^2}^2 ,\tag{2.1}$$
for all Hilbert spaces, all finite $\Lambda\rho$-separated $\Theta\subset[0,1]^2$ and all $f_c\in L^2\cap L^\infty$ with values in the Hilbert space and
$\operatorname{supp}\hat f_c\subset\theta(c)$. By Cauchy-Schwarz $K(\rho)\le(\#\Theta)^q<\infty$.

**Lemma 2.1** (note, Prop. 1.2). If $\sup_{0<\rho\le1}K(\rho)<\infty$ for every $p\in(2,4)$ and all $L,A_0$, then Theorem 1 holds.

*Proof.* Let $2<p<p_0<4$ and let $\Lambda=\Lambda(p_0,2L,2A_0)$. Split $\Theta$ into $O(\Lambda^2)$ sets which are $\Lambda\rho$-separated; it is enough to treat one of them. Let $a_c>0$, $\sum a_c^2=1$. Let $P_c$ be a smooth Fourier
projection equal to 1 on $\theta(c)$, with symbol supported in the cap with $2L,2A_0$; in the coordinates $(\xi-c)/\rho$, $(\eta-|c|^2-2c\cdot(\xi-c))/\rho^2$
the caps are one fixed set, so the kernels of $P_c$ are bounded in $L^1$. Consider $Tu=\sum_ca_cP_cu_c$ on functions on $\Theta\times\mathbf R^3$ with the
measure $\nu=a_c^2\,dx$. If $|u|\le1_A$, then (2.1) for $p_0,2L,2A_0$, with $m\le C\sum a_c^2=C$ and $E\le C\nu(A)$, gives $\|Tu\|_{p_0}\le C\nu(A)^{1/p_0}$.
Also $\|Tu\|_2\le C\|u\|_{L^2(\nu)}$. By interpolation $\|Tu\|_p\le C\|u\|_{L^p(\nu)}$ with $C$ independent of $(a_c)$. Take $a_c=\|f_c\|_p/A$,
$A^2=\sum\|f_c\|_p^2$ (drop the $c$ with $f_c=0$) and $u_c=f_c/a_c$: $\|\sum f_c\|_p^p\le C\sum a_c^{2-p}\|f_c\|_p^p=CA^p$. $\square$

### 2.2 Waves

Fix $0<s\le\kappa\le1$, $0<\varepsilon,\lambda\le1$, a symmetric $3\times3$ matrix $B$, an index $i\in\{1,2,3\}$ and $0<C_i\le1$. A **wave of index $i$** is
a finite sum $F=\sum_{\theta\in\Theta_F}f_\theta$, $\Theta_F\subset\Theta$, $f_\theta\in L^2\cap L^\infty(\mathbf R^3;L^2(\Omega))$, together with
$\gamma^\omega\in\mathbf R^3$, $c^\omega\in\mathbf R$, such that with
$$g^\omega(z)=Bz+\gamma^\omega,\qquad w^\omega(z)=z_i/C_i+2\gamma^\omega\cdot z+z^TBz+c^\omega\qquad(z\in\mathbf R^3)$$
and with $\theta^\omega$ the Fourier support of the component $f_\theta(\cdot)(\omega)$:

* (W1) $|g^\omega(z)|\le\kappa$, $|w^\omega(z)|\le\varepsilon s^2$, $|z-z'|\le\kappa$ for $z,z'\in\bigcup_\theta\theta^\omega$;
* (W2) for each $\theta$ there is a *label* $g_\theta$ with $|g^\omega(z)-g_\theta|\le\lambda s$ for all $\omega$ and $z\in\theta^\omega$;
* (W3) $|z-z'|\ge s\operatorname{dist}(\theta,\theta')$ for $\theta\ne\theta'$, $z\in\theta^\omega$, $z'\in\theta'^\omega$, where
  $\operatorname{dist}(\theta,\theta')=|c_\theta-c_{\theta'}|/(\Lambda\rho)\ge1$;
* (W4) there are an invertible linear $T$ and $\zeta^\omega$ with $T\theta^\omega+\zeta^\omega\subset\theta(c_\theta)$.

For $z,z'\in\mathbf R^3$ and fixed $\omega$, writing $g=g^\omega(z)$, $g'=g^\omega(z')$ etc., the definitions give the *exact* identities
$$g-g'=B(z-z'),\qquad \big(e_i+C_i(g+g')\big)\cdot(z-z')=C_i(w-w').\tag{2.2}$$
Since the $c_\theta$ are $\Lambda\rho$-separated points of the plane,
$\#\{\theta':\operatorname{dist}(\theta,\theta')\le x\}\le Cx^2$ for $x\ge1$.

*Norms.* For $f$ with components as above let $\tilde f(x,v)$ have the components $\int\hat f^\omega(z)e(z\cdot x+v\,w^\omega(z)/(\varepsilon s^2))\,dz$, and put
$$\|f\|_*=\sup_{x,v}(1+|v|)^{-4}|\tilde f(x,v)|\ \ge\|f\|_\infty,\qquad m(F)=\sum_\theta\|f_\theta\|_*^2,\qquad E(F)=\sum_\theta\|f_\theta\|_2^2=\int|F|^2 .$$
We call $m$ the mass and $E$ the energy. They are finite, because by (W1) the spectrum of each component lies in a ball of radius $\kappa$, so that $|\tilde f(x,v)|\le C\|f\|_2$. The last equality holds because for fixed $\omega$ the sets $\theta^\omega$ are disjoint.

**Lemma 2.2** (note, Lemma 2.2). (a) If $|(a^\omega)^\vee|\le k\in L^1$ for all $\omega$, then $\|a(D)f\|_*\le\|k\|_1\|f\|_*$ and
$\|a(D)f\|_2\le\|k\|_1\|f\|_2$. (b) The same holds for $a^\omega(z)=A(g^\omega(z))$ with constant $\|A^\vee\|_{L^1(\mathbf R^3)}$, and for $a^\omega(z)=A(w^\omega(z)/(\varepsilon s^2))$,
$A\in\mathcal S(\mathbf R)$, with constant $\int|A^\vee(v)|(1+|v|)^4dv$. (c) Let $\varphi^{\omega}_a(z)=\varphi^{\omega,a}(z/b-a)$, $a\in\mathbf Z^3$, $b>0$, with $\varphi^{\omega,a}$ in a bounded
subset of $C_c^\infty$ of a fixed ball. Then for bounded $G$ and every $M$
$$\sum_a|\varphi_a(D)G(x)|^2\le C_M\int b^3(1+b|y|)^{-M}|G(x-y)|^2dy .$$

*Proof.* (a) is Minkowski's inequality. (b) $A(Bz+\gamma)$ acts by $\int A^\vee(y)\,e(-\gamma^\omega\cdot y)f(x-By)\,dy$ and the phase is unimodular; a function of
$w/(\varepsilon s^2)$ is a convolution in $v$, and $1+|v-v'|\le(1+|v|)(1+|v'|)$. (c) If $\varphi^{\omega,a}=\varphi$ does not depend on $a$, the numbers
$\varphi_a(D)G(x)$ are, up to phases, the Fourier coefficients of the periodisation of $y\mapsto\check\varphi(y)G(x-y/b)$; use Parseval and Cauchy-Schwarz. In general expand
$\varphi^{\omega,a}$ in a Fourier series on a larger cube, times a fixed cutoff; the coefficients decay rapidly, and the $k$-th exponential is a translation of $x$ by
$O(|k|/b)$. $\square$

By (W4), a linear change of variables and multiplication of the components by the characters $e(\zeta^\omega\cdot x)$ (which does not change $|\cdot|$),
$$\int|F|^p\le K\,m(F)^{q-1}E(F)\qquad\text{for every wave }F.\tag{2.3}$$

If $F$ is a wave, then so are $\sum_\theta a_\theta f_\theta$, $|a_\theta|\le1$, in particular the partial sums $F_{\Theta'}=\sum_{\theta\in\Theta'}f_\theta$; and the functions
$(a_\nu(D)F)_\nu$ with values in $\ell^2(\nu)\otimes L^2(\Omega)$, if $\sum_\nu(\|a_\nu(D)f_\theta\|_*^2+\|a_\nu(D)f_\theta\|_2^2)<\infty$. The labels, $s$, $B$, $C_i$, $T$ do not change.

### 2.3 Special systems and the trilinear theorem

**Definition 2.3.** A *special system* with parameters $(\kappa,\varepsilon,\lambda,b_*,\sigma)$ consists of three waves $F_1,F_2,F_3$, $F_i$ of index $i$, with the
same $\Theta$, $s\le\kappa$ and $B$, $\|B\|\le\kappa$ (the $C_i,\Omega_i,\Theta_{F_i},\gamma_i^\omega,c_i^\omega$ may differ), such that

* (S1) $B=\mathcal L\mathcal L^T$, $\mathcal L=\sigma\mathcal L_1$, where $\mathcal L_1$ is a real $3\times2$ matrix with $\|\mathcal L_1\|\le1/b_*$ whose two $2\times2$
  minors with the rows $\{1,2\}$ and $\{2,3\}$ have absolute value $\ge b_*$;
* (S2) there are $D_0>0$, an invertible linear $T$ and vectors $\zeta_i^\omega,g_{*i}\in\mathbf R^3$ such that $T\theta^\omega+\zeta_i^\omega\subset\theta(c_\theta)$ for the pieces of
  $F_i$ and, writing $(\xi,\eta)=Tz+\zeta_i^\omega$,
  $$g_i^\omega(z)=g_{*i}+\mathcal L\xi/D_0,\qquad w_i^\omega(z)=(|\xi|^2-\eta)/D_0^2\qquad(z\in\mathbf R^3),$$
  and (W2) holds with the labels $g_\theta=g_{*i}+\mathcal Lc_\theta/D_0$.

$M^\sharp$ is the supremum of $\int\prod_{i=1}^3|F_i|^{p/3}dx\big/\sum_{i=1}^3E(F_i)$ over all special systems (with given parameters) with $m(F_i)\le1$.

So in a special system the labels of each family lie in a plane parallel to the range of $B$, the families 1 and 3 are "tight" (their labels are
determined by the two other coordinates, see Lemma 2.6(a)), and the family 2 need not be.

**Proposition 2.4** (ranks 1 and 2 of the recursion). There is $b_*\in(0,1)$, depending on $p$ only, and for every
$\kappa\in(0,1]$ there is a number $\sigma=\sigma(p,\kappa)\in(0,1)$, with the following property. For all $\varepsilon,\lambda\in(0,1]$ and $\tau\in(0,1]$ there is a constant $C_\tau$, depending on
$p,\kappa,\varepsilon,\lambda,\tau$ only, such that
$$K\le C_\tau+\tau K+C_\tau M^\sharp ,$$
where $M^\sharp$ belongs to the parameters $(\kappa,\varepsilon,\lambda,b_*,\sigma)$, provided $\Lambda\ge\Lambda_0(p,L,A_0,\kappa,\varepsilon,\lambda)$. The inequality holds for all $\rho\le1$ with $\Lambda\rho\le1$.

This is Proposition 2.4 of the note for $r=1,2$ and $n=3$, where it is valid for all $p<4$ (Remark 8.3 there), with the additional information (S1), (S2) on
the systems of rank 3 which its proof produces. The proof is given in Appendix B.

**Theorem 2.5.** For every $p\in(2,4)$ there are parameters $\kappa\in(0,1]$, $\sigma=\sigma(p,\kappa)$, $\varepsilon,\lambda$, depending on $p$ only, such that for every $\tau\in(0,1]$
$$M^\sharp\le C_\tau+\tau K ,$$
with $C_\tau$ depending on $p$ and $\tau$ only.

*Proof of Theorem 1 from 2.1, 2.4, 2.5.* If $\Lambda\rho>1$, then $\#\Theta\le C_\Lambda$ and $K(\rho)\le C$. Otherwise use Proposition 2.4 with $\tau=\frac14$ and then Theorem 2.5 with
$\tau=1/(4C_{1/4}+4)$: $K\le C+\frac14K+\frac14K$. As $K<\infty$, $K\le2C$ with $C$ depending on $p$ only. Now apply Lemma 2.1. $\square$

So everything is reduced to Theorem 2.5, which is the new part. The parameters are chosen in this order: $b_*$ is given; $\kappa$ is small depending on
$p,b_*$; then $\sigma$ is given; then $\varepsilon,\lambda$ are small depending on $p,b_*,\kappa,\sigma$. The conditions on $\kappa$ are: $\kappa\le\frac14$, $4\kappa\le\frac12b_*^3$ (Lemma 2.6(b)), $\kappa\le\kappa_1/60$ (Section 5.2) with $\kappa_1=\kappa_1(b_*)$ from Lemma 2.6(c),
$\kappa\le\mu/16$ and $\kappa/\mu$ small enough for Case 1 of Section 3.5, where $\mu$ is an absolute constant. None of them involves $\sigma$. From now on $C,c>0$ denote constants depending on $p$ and on
these parameters, hence on $p$ only. **They never depend on $\rho,\Lambda,K$, the number of caps, the functions, or the level $\alpha$ below.**
We fix a special system with $m(F_i)\le1$ and put $E=\sum_iE(F_i)$.

**Lemma 2.6.** Let $v_0\in\mathbf R^3$ be the vector product of the two columns of $\mathcal L_1$. Then $Bv_0=0$.

(a) There is $C_S=C_S(b_*)$ such that $|x|\le C_S\max_{j\ne i}|x_j|$ for $i\in\{1,3\}$ and all $x$ in the range of $\mathcal L$. In particular this holds for
$x=g_\theta-g_{\theta'}$ if $\theta,\theta'$ belong to the same family $i\in\{1,3\}$.

(b) If $\kappa$ is small depending on $b_*$, then for $i\in\{1,3\}$, fixed $\omega$, and all $z,z'$ with $|g|,|g'|\le2\kappa$ (notation as in (2.2))
$$|z-z'|\le C\big(|g-g'|+|w-w'|\big),\qquad C=C(b_*,\sigma).$$

(c) There are $\kappa_1\in(0,\frac14)$ with $C_S\kappa_1\le\frac14$, depending on $b_*$ only, and $c_B>0$, depending on $b_*$ and $\sigma$, such that $D\cdot BD'\ge c_B$ whenever $j\in\{1,2,3\}$ and
$|D-e_j|,|D'-e_j|\le\kappa_1$.

*Proof.* (a) Let $x=\mathcal L_1u$ and let $M'$ be the $2\times2$ matrix of the rows $j\ne i$ of $\mathcal L_1$. For $i\in\{1,3\}$ we have $|\det M'|\ge b_*$ and
$\|M'^{-1}\|=\|M'\|/|\det M'|\le b_*^{-2}$. So $|u|\le b_*^{-2}|(x_j)_{j\ne i}|$ and $|x|\le b_*^{-3}|(x_j)_{j\neq i}|$. The same computation shows $|\mathcal L_1u|\ge b_*^2|u|$.

(b) Write $z-z'=y+tv_0/|v_0|$ with $y\in\operatorname{range}\mathcal L$. Then $|g-g'|=|By|\ge c|y|$, because $B$ is bounded below on the range of $\mathcal L$. The $i$-th component of $v_0$ is, up to sign, the minor of the rows
$j\ne i$, so $|e_i\cdot v_0|/|v_0|\ge b_*\cdot b_*^2$. By (2.2), $|t|(b_*^3-4\kappa)\le|w-w'|+2|y|$, and $4\kappa\le\frac12b_*^3$.

(c) Every row of $\mathcal L_1$ occurs in one of the two minors, so it has length $\ge b_*^2$, i.e. $|\mathcal L_1^Te_j|\ge b_*^2$. Hence
$D\cdot BD'=\sigma^2(\mathcal L_1^TD)\cdot(\mathcal L_1^TD')\ge\sigma^2(b_*^4-3\kappa_1b_*^{-2})\ge\frac12\sigma^2b_*^4$ if $\kappa_1$ is small. $\square$

*Label masses.* For a wave $F$ let $\mathfrak m_F=\sum_\theta\|f_\theta\|_*^2\,\delta_{g_\theta}$, a measure on $\mathbf R^3$ (the space of labels) of total mass $m(F)$. A *slab of width $r$ in direction $D$* is a set
$\{g:|D\cdot g-b|\le r\}$, $b\in\mathbf R$. For $j\in\{1,2,3\}$ and $\beta'>0$ we say that $F$ is **$(e_j,\beta')$-light up to scale $r_+$** if
$$\mathfrak m_F\{|D\cdot g-b|\le r\}\le\beta'\qquad\text{for all }b\in\mathbf R,\ |D-e_j|\le\kappa_1,\ r\in2^{\mathbf Z}\cap[s/8,r_+].$$

## 3. Tools

### 3.1 The heat kernel

For $f\ge0$ and $t>0$:

* (H1) $P_{t'}f\ge(t/t')^{3/2}P_tf$ for $t'\ge t$;
* (H2) $P_{t'}f(x+y)\ge c\,P_tf(x)$ for $2t\le t'\le8t$, $|y|\le4\sqrt t$; and $P_tf(x+y)\le3\cdot2^{3m}P_{4^mt}f(x)$ if $|y|\le2^m\sqrt t$, $m\ge1$;
* (H3) $t|\nabla\log P_tf|^2\le2\log\big(2^{3/2}P_{2t}f/P_tf\big)$;
* (H4) $|\nabla p_t|\le Ct^{-1/2}p_{2t}$.

(H1), (H4) are obvious. (H2): $|x+y-z|^2\le2|x-z|^2+2|y|^2$ gives the first part; for the second, if $|x-z|\ge2|y|$ then $|x+y-z|\ge\frac12|x-z|$ and
$p_t(x+y-z)\le2^{3m}p_{4^mt}(x-z)$, and if $|x-z|<2|y|$ then $p_{4^mt}(x-z)\ge e^{-1}2^{-3m}(4\pi t)^{-3/2}$. (H3): for the probability measure proportional to
$p_t(x-z)f(z)dz$ one has $|\nabla\log P_tf|^2\le\mathbf E|x-z|^2/(4t^2)$ and
$P_{2t}f/P_tf=2^{-3/2}\mathbf E\,e^{|x-z|^2/(8t)}\ge2^{-3/2}e^{\mathbf E|x-z|^2/(8t)}$ by Jensen's inequality.

Fix a number $H\ge20$, depending on $p$ only (it is chosen in Section 9.1 in terms of the exponents of Section 8.1; no constant enters its choice), and a function $J=\phi*(1+|\cdot|)^{-H}$, where $\phi\ge0$ is a Schwartz function, $\phi\not\equiv0$, with $\hat\phi$ supported in $\{|\zeta|\le\frac1{100}\}$. Then
$$c(1+|y|)^{-H}\le J(y)\le C(1+|y|)^{-H},\qquad\operatorname{supp}\hat J\subset\{|\zeta|\le\tfrac1{100}\}.$$
Put $J_t(y)=t^{-3/2}J(y/\sqrt t)$. Then $p_t\le CJ_t$, and, splitting into $|y|\sim2^k\sqrt t$,
$$J_t*f\le C\sum_{k\ge0}2^{-(H-3)k}P_{4^kt}f\qquad(f\ge0).\tag{3.1}$$
Let $\mathcal Mf=\sup_{t>0}J_t*|f|$. It dominates $c\sup_tP_t|f|$, it is bounded on $L^r(\mathbf R^3)$ for $1<r<\infty$ and of weak type $(1,1)$, being dominated by the Hardy-Littlewood maximal function.

### 3.2 Two caloric functions

Let $u,u'\ge0$ be bounded and integrable functions on $\mathbf R^3$, $a=P_tu$, $b=P_tu'$, $S=a+b$, $S_0=u+u'\not\equiv0$.

**Lemma 3.1.** Let $1<q<2$. The constants depend on $q$ and $\gamma$ only.

(i) $\int_0^\infty\!\int S^{q-2}|\nabla S|^2dx\,dt\le C\int S_0^q$.
(ii) For $0<\gamma<1$ and $u\not\equiv0$: $\int_0^\infty\!\int S^q(a/S)^\gamma|\nabla\log a|^2dx\,dt\le C_\gamma\int S_0^q$; the same for $b$. In particular
$\int_0^\infty\!\int S^{q-2}|\nabla a|^2dx\,dt\le C\int S_0^q$.
(iii) $\iint_{\{S(t,x)\le\frac12S(2^kt,x)\}}S(2^kt,x)^q\,dx\,\frac{dt}t\le Ck^2\int S_0^q$ for $k=1,2,\dots$
(iv) $t\mapsto\int S(t)^{q-2}|\nabla a(t)|^2dx$ is non-increasing. The same holds for $\partial a$, $\partial$ a directional derivative, in place of $\nabla a$.

*Proof.* If $G(X,Z)$ is smooth on $0<X\le Z$, then $(\partial_t-\Delta)G(a,S)=-\sum_{m}\operatorname{Hess}G(\partial_ma,\partial_mS)$. For $G=Z^q$ this gives (i) after integration:
$q(q-1)\iint S^{q-2}|\nabla S|^2\le\int S_0^q$. For (ii) take $G=C_\gamma Z^q-X^\gamma Z^{q-\gamma}$, $0\le G\le C_\gamma Z^q$. With $u_1=dX/X$, $v_1=dZ/Z$, $\delta=q-\gamma$,
$$\operatorname{Hess}G=C_\gamma q(q-1)Z^qv_1^2+X^\gamma Z^{q-\gamma}\big[\gamma u_1^2+\delta v_1^2-(\gamma u_1+\delta v_1)^2\big]\ge\tfrac12\gamma(1-\gamma)X^\gamma Z^{q-\gamma}u_1^2$$
for large $C_\gamma$, since $[\dots]\ge\frac12\gamma(1-\gamma)u_1^2-Cv_1^2$ and $X^\gamma Z^{q-\gamma}\le Z^q$. Integrate; the last statement follows from $a^2S^{-2}\le(a/S)^\gamma$. The integrations over $\mathbf R^3$ are
justified with a cutoff $\chi(x/R)$: the error is at most $CR^{-2}(t_2-t_1)\int S(t_1)^q$, and $R\to\infty$; then let $t_1\to0$, $t_2\to\infty$.

(iii) Let $g(t)=S(t)^{q/2}$. For $s_1\ge0$, $m_1>0$ one has $s_1^q-m_1^q-qm_1^{q-1}(s_1-m_1)\ge c|s_1^{q/2}-m_1^{q/2}|^2$ (homogeneity and $q>1$). Apply this under the probability measure $p_t(y)dy$ to
$s_1=S(t,x-y)$, whose mean is $m_1=S(2t,x)$: $\int p_t(y)|g(t,x-y)-g(2t,x)|^2dy\le C[P_t(S(t)^q)-S(2t)^q](x)$. Also
$\iint p_t(y)|g(t,x-y)-g(t,x)|^2dy\,dx\le6t\|\nabla g(t)\|_2^2$. Hence
$$\|g(2t)-g(t)\|_2^2\le C\int_t^{2t}\!\!\int S^{q-2}|\nabla S|^2dx\,dt'+Ct\int S(t)^{q-2}|\nabla S(t)|^2dx ,$$
and $\int_0^\infty\|g(2t)-g(t)\|_2^2\frac{dt}t\le C\int S_0^q$ by (i). By the triangle inequality in $L^2(dx\,dt/t)$ and the scale invariance of $dt/t$,
$\int_0^\infty\|g(2^kt)-g(t)\|_2^2\frac{dt}t\le Ck^2\int S_0^q$. On the set in (iii), $|g(2^kt)-g(t)|\ge(1-2^{-q/2})g(2^kt)$.

(iv) $(X,v)\mapsto X^{-\beta}|v|^2$ is convex on $(0,\infty)\times\mathbf R^m$ for $0\le\beta\le1$ (for $m=1$ the Hessian determinant is $2\beta(1-\beta)v^2X^{-2\beta-2}$; in general the function is the supremum over unit vectors $e$ of $X^{-\beta}(e\cdot v)^2$).
As $(S,\nabla a)(t')=P_{t'-t}(S,\nabla a)(t)$, Jensen's inequality gives $S(t')^{q-2}|\nabla a(t')|^2\le P_{t'-t}(S(t)^{q-2}|\nabla a(t)|^2)$. Integrate in $x$. $\square$

### 3.3 A hitting lemma

**Lemma 3.2.** Let $0<t_-<t_*$ and let $\Psi\ge0$ be a smooth function on $[t_-,t_*]\times\mathbf R^3$ with $\sup_t\int\Psi(t,x)dx<\infty$ and
$(\partial_t-\Delta)\Psi\ge-\mathsf E$, $\mathsf E\ge0$ measurable. Let $B_1,\dots,B_M$ be disjoint balls whose radii $\rho_l$ are powers of 2, let $\tau_l=8\rho_l^2\in[t_-,t_*]$ and suppose $\Psi(\tau_l,\cdot)\ge\psi_0$ on $B_l$. Then
$$\psi_0\sum_l|B_l|\le3\Big(\int\Psi(t_*,x)\,dx+\int_{t_-}^{t_*}\!\!\int\mathsf E\,dx\,dt\Big).$$

*Proof.* We may assume that $\iint\mathsf E<\infty$. Let $\tau^{(1)}>\tau^{(2)}>\dots$ be the different values of $\tau_l$. We let $t$ decrease from $t_*$, start with the density $w=1$, let it move by the heat flow, and at each time $\tau^{(\nu)}$ we remove the mass which lies in the balls with
$\tau_l=\tau^{(\nu)}$. So $w(t_*)=1$, between two removal times $w(t_1)=P_{t_2-t_1}w(t_2^-)$ for $t_1<t_2$, and $w(\tau_l^-)=w(\tau_l)1_{(\bigcup B)^c}$, the union over the balls with this time; $0\le w\le1$. Between two removal times $\partial_tw=-\Delta w$ and $|\nabla w(t)|\le C(t_2-t)^{-1/2}$. With a cutoff $\chi_\varrho=\chi(x/\varrho)$,
$$\frac d{dt}\int w\Psi\chi_\varrho\ge-\int w\,\mathsf E\,\chi_\varrho+\int\Psi\big(2\nabla w\cdot\nabla\chi_\varrho+w\Delta\chi_\varrho\big),$$
and the last integral tends to 0 in $L^1(dt)$ as $\varrho\to\infty$. Hence
$$\int w(t_1)\Psi(t_1)\le\int w(t_2^-)\Psi(t_2)+\int_{t_1}^{t_2}\!\!\int w\,\mathsf E\,dx\,dt .$$
At a removal time $\int w(\tau^-)\Psi(\tau)\le\int w(\tau)\Psi(\tau)-\psi_0\cdot(\text{removed mass})$. Adding up, $\psi_0Q\le\int\Psi(t_*)+\iint\mathsf E$, where $Q$ is the total removed mass.

Let $k_l=w(\tau_l)1_{B_l}$ be the density removed at $B_l$, so $\sum_l\int k_l=Q$. Since the constant 1 is invariant under the heat flow, just before the removal at time $\tau_l$ we have $1=w(\tau_l)+\sum_{m:\tau_m>\tau_l}P_{\tau_m-\tau_l}k_m$. Integrate over $B_l$ and sum:
$$\sum_l|B_l|=Q+\sum_m\sum_{l:\tau_l<\tau_m}\int_{B_l}P_{\tau_m-\tau_l}k_m .$$
If $\tau_l<\tau_m$ then $\rho_l\le\rho_m/2$, so $\frac34\tau_m\le\tau_m-\tau_l\le\tau_m$ and $p_{\tau_m-\tau_l}\le(4/3)^{3/2}p_{\tau_m}$. As the $B_l$ are disjoint, the sum over $l$ is at most $(4/3)^{3/2}\int P_{\tau_m}k_m=(4/3)^{3/2}\int k_m$.
So $\sum|B_l|\le(1+(4/3)^{3/2})Q\le3Q$. $\square$

As the bound does not depend on $M$, the lemma also holds for countably many balls.

### 3.4 Chains of partial sums

**Lemma 3.3.** Let $F$ be a wave and $\Theta_1\supset\Theta_2\supset\dots\supset\Theta_J$ a chain of subsets of $\Theta_F$. Then
$$\int\sup_j|F_{\Theta_j}|^p\,dx\le CK\,m(F_{\Theta_1})^{q-1}E(F_{\Theta_1}).$$

*Proof.* Drop the $\theta$ with $f_\theta=0$. Put $m_1=m(F_{\Theta_1})$, $E_1=E(F_{\Theta_1})$ and $\nu(\theta)=\|f_\theta\|_*^2/m_1+\|f_\theta\|_2^2/E_1$, so $\sum_{\Theta_1}\nu(\theta)=2$. Order $\Theta_1=\{\theta_1,\theta_2,\dots\}$ so that every $\Theta_j$ is a final segment, and let
$I_l=[x_l,x_l+\nu(\theta_l))$, $l=1,2,\dots$, be consecutive intervals which fill $[0,2)$. For an interval $I\subset[0,2)$ put $F_I=\sum_l\frac{|I_l\cap I|}{|I_l|}f_{\theta_l}$. This is a wave, and since $\|f_{\theta_l}\|_*^2\le m_1|I_l|$, $\|f_{\theta_l}\|_2^2\le E_1|I_l|$ and the
coefficients are $\le1$, $m(F_I)\le m_1|I|$ and $E(F_I)\le E_1|I|$. By (2.3), $\int|F_I|^p\le K|I|^qm_1^{q-1}E_1$. The final segment starting with $\theta_l$ has the sum $F_{[x_l,2)}$, and $[x_l,2)$ is, up to a null set, a disjoint union of dyadic
intervals of lengths $2^{1-k}$, $k\ge0$, at most one for each $k$. So $\sup_j|F_{\Theta_j}|\le\sum_{k\ge0}\max_I|F_I|$, $I$ dyadic of length $2^{1-k}$, and
$$\Big\|\sup_j|F_{\Theta_j}|\Big\|_p\le\sum_k\Big(\sum_{|I|=2^{1-k}}\int|F_I|^p\Big)^{1/p}\le\sum_k\big(2^k2^{(1-k)q}Km_1^{q-1}E_1\big)^{1/p}\le C\big(Km_1^{q-1}E_1\big)^{1/p}.\ \square$$

### 3.5 Enriched functions

Let $\mu\in(0,1)$ be a small constant depending on $p$ only (chosen in Section 6), and $\kappa\le\mu/16$. For a function $G:\mathbf R^3\to L^2(\Omega)$ attached to an index $i$ and to $\gamma^\omega,c^\omega$ as in Section 2.2, and a number $w_0>0$, let
$$a_\ell(z)=g_\ell(z)/\mu\ (\ell=1,2,3),\qquad a_4(z)=w(z)/w_0,\qquad\hat G=\hat G[w_0]=\big(a_{\ell_1}(D)\cdots a_{\ell_n}(D)G\big)_{(\ell_1,\dots,\ell_n)},$$
where $(\ell_1,\dots,\ell_n)$ runs over all finite words in $\{1,2,3,4\}$, including the empty word. So $|G|\le|\hat G|$. (The hat with a function in brackets always has this meaning; the Fourier transform is only written on scalar components.) $\hat G$ will be used in the following cases.

*Case 1.* $G=F$ is a wave of the special system and $w_0\ge C_ws^2$. By Lemma 2.2(b), $a_\ell(D)$ has norm $\le C\kappa/\mu$ for $\ell\le3$ and $\le C\varepsilon s^2/w_0$ for $\ell=4$, for $\|\cdot\|_*$ and for the $L^2$ norm. If $\kappa/\mu$ is small and $C_w$ is large, all four norms
are $\le\frac18$. As $\sum_n4^n8^{-2n}\le2$, $\hat F$ is a wave with the same labels, with
$$\|\hat f_\theta\|_*^2\le2\|f_\theta\|_*^2,\qquad m(\hat F)\le2m(F),\qquad E(\hat F)\le2E(F).\tag{3.2}$$

*Case 2.* $G\in L^2$, the spectrum of every component of $G$ lies in a ball of radius 1, and $|g_\ell|\le\mu/8$, $|w|\le w_0/8$ on it. Then $\int|\hat G|^2\le2\int|G|^2$ by Plancherel's theorem, and $|\hat G|^2\le C\int|\hat G|^2$ pointwise by Bernstein's inequality for the components.

*Case 3.* A finite sum of functions as in Cases 1 and 2 with the same $\gamma^\omega,c^\omega$ and the same $w_0$.

If $w_0'\ge w_0$, then $|\hat G[w_0']|\le|\hat G[w_0]|$ pointwise. $G\mapsto\hat G$ is linear.

**Lemma 3.4.** In all three cases $v=|\hat G|^2$ satisfies $\partial_iv=\mu\sum_{\ell=1}^3\partial_\ell H_\ell+w_0J$ with $|H_\ell|\le2v$ and $|J|\le4\pi v$.

*Proof.* Write $\hat G=(G_W)_W$, $W$ the words. The function $\partial_iv=\sum_W\partial_i\langle G_W,G_W\rangle$ has on the frequency side the factor $2\pi i(z_i-z_i')$, and by (2.2) $z_i-z_i'=-C_i(g+g')\cdot(z-z')+C_i(w-w')$. Hence
$$\partial_iv=-2C_i\mu\sum_{\ell\le3}\partial_\ell\operatorname{Re}\sum_W\langle G_{\ell W},G_W\rangle-4\pi C_iw_0\operatorname{Im}\sum_W\langle G_{4W},G_W\rangle ,$$
and $\sum_W|G_{\ell W}|^2\le v$. $\square$

### 3.6 Almost orthogonality of label cubes

Dyadic cubes are the cubes $2^{-l}(k+[0,1)^3)$, $k\in\mathbf Z^3$, in the space of labels.

**Lemma 3.5.** Let $G=\sum_QG_Q$, $Q$ running over dyadic cubes of side $R$, and suppose that on the spectrum of each component of $G_Q$ the label $g^\omega(z)$ has distance at most $R/4$ from $Q$. If $t^{-1/2}\le R$, then $J_t*|G|^2\le27\,J_t*\sum_Q|G_Q|^2$.

*Proof.* If $z,z'$ are in the spectra of the $\omega$-components of $G_Q$, $G_{Q'}$ and $|z-z'|\le\frac1{100}t^{-1/2}$, then $|g-g'|\le\|B\||z-z'|\le R/100$, so $Q'$ is one of the 27 cubes which touch $Q$. For all other pairs $J_t*\langle G_Q,G_{Q'}\rangle=0$. Use $2|\langle G_Q,G_{Q'}\rangle|\le|G_Q|^2+|G_{Q'}|^2$. $\square$

For a wave $F$ and $F_Q=F_{\{\theta:g_\theta\in Q\}}$ the hypothesis holds if $R\ge s/8$ and $\lambda\le\frac1{32}$, by (W2). We always assume $\lambda\le\frac1{100}$.

### 3.7 Two facts about waves

**Lemma 3.6.** Let $F$ be a wave with $m(F)\le1$ of the special system (for $m(F)\le C$ use scaling). (a) $|F(x)|^2\le C\,J_1*|F|^2(x)$. (b) $\|P_t|F|^2\|_\infty\le C$ for $t\ge\frac1{16}s^{-2}$; more generally this holds for $\|e^{t\mathcal A}|F|^2\|_\infty$ if $\mathcal A=\sum_m(\ell_m\cdot\nabla)^2$ with vectors
$\ell_m$ such that $\sum_m(\ell_m\cdot\zeta)^2\ge\frac12|\zeta|^2$ for all $\zeta$.

*Proof.* (a) For fixed $\omega$ the spectrum of $F$ lies in a ball of radius $\kappa\le1$, so $F^\omega$ is, up to a character, reproduced by a fixed Schwartz kernel; use Cauchy-Schwarz and sum over $\omega$. (b) $|F|^2=\sum_{\theta,\theta'}\langle f_\theta,f_{\theta'}\rangle$, and for $\theta\ne\theta'$ the spectrum of
$\langle f_\theta,f_{\theta'}\rangle$ lies in $\{|\zeta|\ge s\operatorname{dist}(\theta,\theta')\}$ by (W3). In the coordinates in which $\mathcal A$ is the Laplacian, $e^{t\mathcal A}$ acts on functions with spectrum in $\{|\zeta|\ge x\}$ with norm $\le Ce^{-ctx^2}$ on $L^\infty$. So
$\|e^{t\mathcal A}|F|^2\|_\infty\le C\sum_{\theta,\theta'}e^{-c\operatorname{dist}(\theta,\theta')^2}\|f_\theta\|_\infty\|f_{\theta'}\|_\infty\le Cm(F)$, by the packing bound and Schur's test ($\operatorname{dist}(\theta,\theta):=0$). $\square$

## 4. Light waves

This section contains the only place where infinitely many scales have to be summed for one wave. The argument is that of Sections 4 and 5 of the note (tree of label cubes, layers); the new point is the factor $\beta'^{(q-1)/2}$ for light waves.

### 4.1 Enrichment with modulations

Let $F$ be a wave of index $i$, $g_0\in\mathbf R^3$ and $\mu'\in(0,1)$ such that $|g^\omega(z)-g_0|\le c_1\mu'$ on the spectra of $F$, where $c_1$ is a small absolute constant. Let $\beta(v)=c(1+v^2)^{-5}$ be a probability density on
$\mathbf R$. $U=U(F;g_0,\mu')$ is the function with the components
$$\prod_{\ell\in W}\frac{g_\ell(D)-g_{0,\ell}}{\mu'}\;e\Big(\frac{v\,w(D)}{\varepsilon s^2}\Big)F,\qquad W\text{ a finite word in }\{1,2,3\},\ v\in\mathbf R,$$
and $|U|^2$ is the sum over $W$ and the integral against $\beta(v)dv$. By Lemma 2.2(b) each letter has norm $\le\frac18$, and $\|e(vw(D)/(\varepsilon s^2))f\|_*\le(1+|v|)^4\|f\|_*$. So $U$ is a wave with the same labels, $U=\sum_\theta u_\theta$ with
$\|u_\theta\|_*^2\le C\|f_\theta\|_*^2$, $E(U)\le CE(F)$. For $P:\mathbf R\to$ Hilbert space with spectrum in $[-1,1]$,
$$|P(0)|^2\le C\int|P|^2\beta,\qquad\int|P(v+h)|^2\beta(v)dv\le C(1+|h|)^{10}\int|P|^2\beta .\tag{4.1}$$
Hence $|F|^2\le C|U|^2$. If $n=e_i+2C_ig_0$, then (2.2) gives $n\cdot(z-z')=-C_i\big((g-g_0)+(g'-g_0)\big)\cdot(z-z')+C_i(w-w')$, and as in Lemma 3.4 (now $w-w'$ becomes $\varepsilon s^2\partial_v$, and one integrates by parts in $v$, $|\beta'|\le C\beta$)
$$n\cdot\nabla|U|^2=\mu'\sum_{\ell=1}^3\partial_\ell H_\ell+s^2J',\qquad|H_\ell|\le2|U|^2,\quad|J'|\le C|U|^2.\tag{4.2}$$

### 4.2 The lemma

$W_R(y)=R^3(1+R|y|)^{-H}$, $M_R(y)=R^3M(Ry)$.

**Lemma 4.1.** Let $F$ be a wave of index $i\in\{1,3\}$ of the special system, $m(F)\le1$, let $j\ne i$ and suppose that $F$ is $(e_j,\beta')$-light up to scale $r_+\in2^{\mathbf Z}$, $s/8\le r_+\le1$, $\beta'\le1$. Let $U$ be as in 4.1 and $u=|U|^2$. Let $M$ be a Schwartz function with $\hat M\in C_c^\infty$
supported in $\{\frac12\le|\zeta|\le2,\ |\zeta/|\zeta|-e_j|\le\kappa_1/4\}$. For $R\in\mathcal R:=\{s,2s,4s,\dots\}$ let $\Sigma_R:\mathbf R^3\to(0,\infty)$ be a measurable function with $\Sigma_R\ge W_R*u$. Then for every $c_2>0$
$$\sum_{R\in\mathcal R}e^{-c_2(R/r_+)^2}\int_{\mathbf R^3}\Sigma_R^{q-2}\,|M_R*u|^2\,dx\le C\,\beta'^{(q-1)/2}\,K\,E(F).$$
$C$ depends on $p$, the parameters, $H$, $c_2$ and finitely many derivatives of $\hat M$.

*Proof.* $\delta,L_1$ are small powers of 2 and $L_0$ is a large power of 2, chosen in the order $L_0,L_1,\delta$ and depending on $c_B$ only; $\lambda,\varepsilon\le\delta$. $\mathcal D_0$ is the set of unit vectors $D$ with $|D-e_j|\le\kappa_1/4$. $R\in\mathcal R$, so $R\ge s$; only finitely many $R$ matter, because $M_R*u=0$ if $R\ge1$ (the spectrum of $u$ lies in $\{|\zeta|\le\kappa\}$, $\kappa\le\frac14$). Points of the spectra ($z_h$, $z_0$ below) are chosen for
each component separately; they are used only in inequalities for this component, which are integrated over the components afterwards.

**Step 1: windows.** Let $\chi\in C_c^\infty((-1,1)^3)$ with $\sum_{h\in\mathbf Z^3}\chi(\cdot-h)=1$. For $h\in\delta R\mathbf Z^3$ let $U_h=\chi\big((g(D)-h)/(\delta R)\big)U$, $\Theta_h=\{\theta:|g_\theta-h|_\infty\le2\delta R\}$, $m_h=\sum_{\theta\in\Theta_h}\|u_\theta\|_*^2$, $E_h=\sum_{\theta\in\Theta_h}\|u_\theta\|_2^2$.
By (W2) only $\theta\in\Theta_h$ contribute to $U_h$; windows with $\Theta_h=\emptyset$ are dropped. By Lemma 2.2(b) and (2.3)
$$\int|U_h|^p\le CKm_h^{q-1}E_h.\tag{4.3}$$
If $z,z'$ are in the spectrum of the same component of $U_h$, then $|g-g'|\le4\delta R$, $|w-w'|\le2\varepsilon s^2\le2\delta R$, and Lemma 2.6(b) gives
$$|z-z'|\le C_4\delta R.\tag{4.4}$$
Moreover
$$\sum_h|U_h|^2\le C\,W_R*u.\tag{4.5}$$
Indeed, fix a component of $U$ and for each $h$ (for which this component of $U_h$ is not 0) a point $z_h$ of its spectrum in the window $h$. By (4.4) the symbol of the window may be multiplied by $\varphi((z-z_h)/b)$, $b=C_4\delta R$, $\varphi\in C_c^\infty$, $\varphi=1$ on the unit ball. The product is $\varphi^h(z/b-a_h)$ where $a_h\in\mathbf Z^3$ is next to $z_h/b$ and the $\varphi^h$ are bounded in $C_c^\infty$ (note $g=Bz+\gamma$,
$\|B\|\le1$). As $|z_h-z_{h'}|\ge|g(z_h)-g(z_{h'})|\ge|h-h'|-4\delta R$, each value $a_h$ occurs at most $C$ times. Now apply Lemma 2.2(c) and sum over the components.

**Step 2: pairs.** $M_R*u=\sum_{(h,l)}M_R*\langle U_h,U_l\rangle$, and only those pairs matter for which there are $\omega$ and $z,z'$ in the spectra of $U_h^\omega,U_l^\omega$ with $\zeta=z-z'\in R\operatorname{supp}\hat M$. Then $g-g'=B\zeta$ has length $\le2R$, and $D\cdot(g-g')=|\zeta|D\cdot B(\zeta/|\zeta|)\ge\frac12c_BR$ for all $D\in\mathcal D_0$ by Lemma 2.6(c). If $\delta\le c_B/100$,
$$D\cdot(y-y')\ge\tfrac14c_BR\qquad(D\in\mathcal D_0,\ |y-h|_\infty\le2\delta R,\ |y'-l|_\infty\le2\delta R).\tag{4.6}$$
Each window occurs in at most $C$ pairs.

**Step 3: the tree.** Let $\mathfrak m=\sum_\theta\|u_\theta\|_*^2\delta_{g_\theta}$, $\mathfrak e=\sum_\theta\|u_\theta\|_2^2\delta_{g_\theta}$. Per coordinate use the five nested families of grids with end points $\ell_0(2^{-k}\mathbf Z+\frac\iota5)$, $k\ge0$, $\iota\in\{0,\dots,4\}$, where $\ell_0\in s2^{\mathbf Z}$ exceeds all sides in use. At each scale the end points of two different
families have distance at least $\frac15$ of the scale, because $2^k$ is invertible modulo 5. Consider a pair $(h,l)$ at scale $R$ and one coordinate. Each of the three conditions "the labels of $\Theta_h$ lie in one interval of length $L_1R$", "those of $\Theta_l$ lie in one interval of length $L_1R$", "both lie in one interval of length $L_0R$" fails for at most one $\iota$, if $20\delta<L_1$ and $L_0\ge32$. So the pairs of all scales split into finitely many *colours* such that within one
colour the following holds: a product of three of the families is fixed; the numbers $\log_2(R/s)$ lie in one residue class modulo $\log_2(L_0/L_1)$; the cubes of side $L_0R$ are called the *parents* at scale $R$, their subcubes of side $L_1R$ the *children*, so the children are the parents of the next finer scale of the class; each pair $(h,l)$ is assigned to a parent $A$ with two children $A',A''$ which contain the labels of $\Theta_h$ and of $\Theta_l$; and the
positions of $A',A''$ in $A$ depend only on the colour. We say that $A$ *carries a group* if a pair is assigned to it. If $L_1\le c_B/32$, then (4.6) implies for such $A$
$$D\cdot(y-y')\ge\tfrac18c_BR\qquad\text{for }y\in A',\ y'\in A'',\ D\in\mathcal D_0;\tag{4.7}$$
in particular $A'\ne A''$. Let $\{A_+,A_-\}=\{A',A''\}$ with $\mathfrak m(A_+)\ge\mathfrak m(A_-)$ and $x_A=\mathfrak m(A_-)/(\mathfrak m(A_+)+\mathfrak m(A_-))\le\frac12$. (Groups with $\mathfrak m(A_+)=0$ do not contribute and are dropped.)

Let $Q_A$ be the product, over all parents $A_1\supsetneq A$ of the colour which carry a group and satisfy $A\subset A_{1,+}\cup A_{1,-}$, of the factors $1-x_{A_1}$ if $A\subset A_{1,+}$ and $x_{A_1}$ if $A\subset A_{1,-}$. The *layer* of $A$ is the number $\omega\in\{1,\frac12,\frac14,\dots\}$ with $\omega/2<Q_A\le\omega$.

**Lemma 4.2.** Fix a colour and a layer $\omega$; all sums are over the parents $A$ of this colour and layer which carry a group.

(a) For each $R$, $D\in\mathcal D_0$, $b\in\mathbf R$ and $C_*\geq 1$: the sum of $\mathfrak m(A)$ over the $A$ at scale $R$ with $|D\cdot g-b|\le C_*R$ for some $g\in A$ is at most $C\omega_R^*$, $\omega_R^*=\min\big(\omega,(1+R/r_+)\beta'\big)$, $C=C(C_*)$.

(b) Over all scales, $\sum_A\mathfrak m(A_-)\le C$, $\sum_A\mathfrak e(A_-)\le CE(F)$ and $\sum_Ax_A\mathfrak e(A_+)\le CE(F)$.

*Proof.* (a) These $A$ are disjoint and contained in a slab of width $CR$ in direction $D$. It is covered by $C(1+R/r_+)$ slabs of width $r\in2^{\mathbf Z}$, $r\le\min(R,r_+)$, $r\ge s/8$, and $F$ is light; this gives the bound with $\beta'$. For the other bound write $\mathfrak m(A)=\mathfrak m(A_0)\prod\mathfrak m(A_{\nu+1})/\mathfrak m(A_\nu)$ along the chain of parents from the root
$A_0$ to $A$. If $A_\nu$ carries a group and $A_{\nu+1}=(A_\nu)_\pm$, then $\mathfrak m(A_{\nu+1})/\mathfrak m(A_\nu)$ is the factor $1-x_{A_\nu}$ or $x_{A_\nu}$ of $Q_A$ times $\rho_\nu=\big(\mathfrak m(A_{\nu,+})+\mathfrak m(A_{\nu,-})\big)/\mathfrak m(A_\nu)\le1$. So $\mathfrak m(A)=Q_A\tilde{\mathfrak m}(A)$, where $\tilde{\mathfrak m}$ is $\mathfrak m(A_0)$ times the product of the modified ratios. All ancestors of
the $A$ in question meet the slab $\{|D\cdot g-b|\le C_*R\}$. An ancestor $A_1$ at a scale $R_1\ge C'R$ carrying a group cannot have both $A_{1,+}$ and $A_{1,-}$ meeting it, by (4.7); so the sum of the modified ratios over the children of $A_1$ which meet the slab is $\le1$. In the last $O(1)$ generations it is $\le2$. Hence $\sum\tilde{\mathfrak m}(A)\le C\mathfrak m(\mathbf R^3)\le C$, and $Q_A\le\omega$.

(b) Follow, for a given label $g$, the chain of parents containing $g$ from coarse to fine. If $g\in A_-$ with $A$ in the layer $\omega$, then all later products are $\le x_A\omega\le\omega/2$ and the chain has left the layer for ever. So this happens at most once, and integration against $\mathfrak m$ and $\mathfrak e$ gives the first two bounds. For the $A$ in the layer with $g\in A_+$, the product of the factors $1-x_A$ over all of them but the last is $\ge\frac12$; hence $\sum x_A\le\log2+\frac12$. Integrate against
$\mathfrak e$. $\square$

**Step 4: long kernels.** Let $A$ carry a group at scale $R$, $g_A\in A$ fixed, $n_A=e_i+2C_ig_A$. If $\zeta=z-z'\in R\operatorname{supp}\hat M$ is a frequency of $\langle U_h,U_l\rangle$ for a pair of $A$, then $|g-g_A|,|g'-g_A|\le CR$ and by (2.2) $|n_A\cdot\zeta|\le C_5C_iR^2$ (as $s\le R$). Let $\psi\in C_c^\infty(\mathbf R)$, $\psi=1$ on $[-C_5,C_5]$, and
$\hat K_A(\zeta)=\hat M(\zeta/R)\psi(n_A\cdot\zeta/(C_iR^2))$, $L_A=|K_A|$. Then $M_R*\langle U_h,U_l\rangle=K_A*\langle U_h,U_l\rangle$ for these pairs, and $\|L_A\|_1\le C$.

**Lemma 4.3.** $L_A*|U_h|^2\le C\,W_R*|U_h|^2$ for every window $h$ occurring in $A$, with $C$ independent of $C_i$.

*Proof.* $K_A(x)=\int M_R(x-\alpha n_A/(C_iR^2))\check\psi(\alpha)d\alpha$. So we need to bound $|U_h(x-\alpha n_A/(C_iR^2))|^2$. Fix a component of $U_h$ ($\omega$, $W$, $v$) and a point $z_0$ in its spectrum, with $g_0=g(z_0)$, $w_0=w(z_0)$, and put $\zeta=(z-z_0)/R$, $|\zeta|\le C_4\delta$. The identity (2.2), in the form $(e_i+2C_ig_0)\cdot(z-z_0)+C_i(z-z_0)^TB(z-z_0)=C_i(w-w_0)$, gives
$$\frac{n_A\cdot(z-z_0)}{C_iR^2}=2\,\frac{g_A-g_0}R\cdot\zeta-\zeta^TB\zeta+\frac{w-w_0}{R^2}.$$
So the translation by $-\alpha n_A/(C_iR^2)$ is, up to a unimodular constant, the composition of a multiplier $e(-\alpha(\dots))$ of a function of $\zeta$ with bounded derivatives, which may be multiplied by a cutoff and then has a kernel $\le C(1+|\alpha|)^{C}R^3(1+R|y|)^{-H-4}$, and of $e(-\alpha w/R^2)$, which replaces $v$ by $v-\alpha\varepsilon s^2/R^2$. By Cauchy-Schwarz, (4.1) and summation
over the components, $|U_h(x-\alpha n_A/(C_iR^2))|^2\le C(1+|\alpha|)^{C}\int R^3(1+R|y|)^{-H-4}|U_h(x-y)|^2dy$. Integrate against $|M_R|$ and $|\check\psi|$. $\square$

**Step 5: weighted orthogonality.** Fix a colour, a layer $\omega$ and $R$. For a parent $A$ carrying a group let $d_A=\sum\langle U_h,U_l\rangle$ over the pairs assigned to $A$, and $a_A=\sum|U_h|^2$ over the windows occurring in them. $|d_A|\le Ca_A$. The part of $M_R*u$ belonging to this colour and layer is $T_R=\sum_AK_A*d_A$.

**Lemma 4.4.** $\displaystyle\int\Sigma_R^{q-2}|T_R|^2dx\le C(\omega_R^*)^{q-1}\sum_A\mathfrak m(A)^{1-q}\int a_A^{q-2}|d_A|^2dx.$

*Proof.* If $\hat K_A(\zeta)\ne0$ and $D=\zeta/|\zeta|$, then $D\in\mathcal D_0$ and $|D\cdot g_A+D_i/(2C_i)|\le CR$. So by Lemma 4.2(a), Cauchy-Schwarz at each frequency and Plancherel, $\int|\sum_AK_A*b_A|^2\le C\sum_AY_A^{-1}\int|b_A|^2$ with $Y_A=\mathfrak m(A)/\omega_R^*$, for arbitrary $b_A\in L^2$. By Lemma 4.3, (4.5) and $W_R*W_R\le CW_R$,
$$\sum_AL_A*a_A\le C\sum_hW_R*|U_h|^2\le CW_R*u\le C\Sigma_R .$$
For $v>0$ let $d_A=\frac{vY_A}{vY_A+a_A}d_A+\frac{a_A}{vY_A+a_A}d_A=:l_A+k_A$. Then
$$\frac{|T_R|^2}{v+\Sigma_R}\le\frac2v\Big|\sum K_A*l_A\Big|^2+\frac2{\Sigma_R}\Big|\sum K_A*k_A\Big|^2,\qquad\Big|\sum K_A*k_A\Big|^2\le\Big(\sum L_A*a_A\Big)\Big(\sum L_A*\frac{|k_A|^2}{a_A}\Big).$$
Integration in $x$ gives $\int\frac{|T_R|^2}{v+\Sigma_R}\le C\sum_A\int\big(\frac{|l_A|^2}{vY_A}+\frac{|k_A|^2}{a_A}\big)\le C\sum_A\int\frac{|d_A|^2}{vY_A+a_A}$. Multiply by $v^{q-2}$ and integrate over $v\in(0,\infty)$; since $1<q<2$, $\int_0^\infty\frac{v^{q-2}dv}{vY+a}=c_qY^{1-q}a^{q-2}$. $\square$

**Step 6: cost of one pair and summation.** Let $(h,l)$ be assigned to $A$, say with the labels of $\Theta_h$ in $A_+$ and those of $\Theta_l$ in $A_-$ (otherwise exchange the roles). As $q<2$, $a_A^{q-2}|U_h|^2|U_l|^2\le|U_h|^{p-2}|U_l|^2$, and by Hölder's inequality and (4.3)
$$\mathfrak m(A)^{1-q}\!\int|U_h|^{p-2}|U_l|^2\le CK\,\mathfrak m(A)^{1-q}(m_h^{q-1}E_h)^{1/q'}(m_l^{q-1}E_l)^{1/q}\le CK\Big(\frac{m_l}{\mathfrak m(A)}E_h\Big)^{1/q'}E_l^{1/q}\le CK\big(x_A\mathfrak e(A_+)\big)^{1/q'}\mathfrak e(A_-)^{1/q}.$$
Here we used $(q-1)/q=1/q'$, $m_h\le\mathfrak m(A)$ and $m_l/\mathfrak m(A)\le x_A$. Each $A$ has at most $C$ pairs. By Hölder's inequality and Lemma 4.2(b) the sum over all $A$ of all scales (fixed colour and layer) is at most $CKE(F)$. As $\omega_R^*\le(1+R/r_+)\min(\omega,\beta')$, Lemma 4.4 gives for each colour and layer
$$\sum_{R}e^{-c_2(R/r_+)^2}\int\Sigma_R^{q-2}|T_R|^2\le C\min(\omega,\beta')^{q-1}KE(F).$$
Finally sum over the finitely many colours and over the layers, with the weights $\eta_\omega=\min(1,\omega/\beta')^{(q-1)/2}$, $\sum_\omega\eta_\omega\le C\log(2/\beta')$: by Cauchy-Schwarz the left side of the lemma is at most
$$C\log(2/\beta')\sum_\omega\eta_\omega^{-1}\min(\omega,\beta')^{q-1}KE(F)\le C\beta'^{q-1}\log^2(2/\beta')KE(F)\le C\beta'^{(q-1)/2}KE(F).\ \square$$

## 5. Two waves in small label cubes

### 5.1 Statement

Fix numbers depending on $p$ only:
$$c_\nu=\frac{2-q}{100},\qquad c_b=\frac{c_\nu}{64},\qquad0<c_5\le\frac{c_\nu}{2^{8}},\qquad c'\ge\frac{28c_\nu}{q-1}.$$

**Proposition 5.1.** There are $\alpha_0,C$ such that the following holds for $\alpha\ge\alpha_0$. Let $F$, $G$ be waves of the indices $i\in\{1,3\}$ and $k\ne i$ of the special system, $m(F),m(G)\le1$, and let $j$ be the third index. Suppose that the
labels of $F$ lie in a cube of side $4\alpha^{-1}$ and those of $G$ in a (possibly different) cube of side $4\alpha^{-1}$. Let $r_+\in2^{\mathbf Z}$, $s/8\le r_+\le\alpha^{-1}$, let $F$ be $(e_j,\beta')$-light up to scale $r_+$ with $\beta'\le\alpha^{-c'}$, and let $\alpha^{2-2c_5}\le\lambda\le\alpha^2$. Then
$$\big|\{x:\ \text{there is }t\ge r_+^{-2}\text{ with }P_t|F|^2(x)\ge\lambda,\ P_t|G|^2(x)\ge\lambda\}\big|\le C\alpha^{-p-c_b}(K+1)\big(E(F)+E(G)\big).$$

*Notation.* $\nu=\alpha^{-c_\nu}$, $L=\nu^{-10}$, $\nu_1=\nu^{1/16}$, $E=E(F)+E(G)$. $g_0,g_0'$ are the centres of the two cubes, $|g_0|,|g_0'|\le2\kappa$. As $s\le8\alpha^{-1}$, there is $\mu'=C\alpha^{-1}$ such that
$U=U(F;g_0,\mu')$ and $U'=U(G;g_0',\mu')$ are defined (Section 4.1). $u=|U|^2$, $u'=|U'|^2$. So $|F|^2\le Cu$, $|G|^2\le Cu'$. We may assume that $u,u'\not\equiv0$. By (2.3)
$$\int(u+u')^q\le CKE,\qquad\int(u+u')\le CE.\tag{5.1}$$
Put $n_i=e_i+2C_ig_0$, $n_k=e_k+2C_kg_0'$ and introduce coordinates $y$ by $x=y_in_i+y_je_j+Ly_kn_k$. Then $\partial_{y_i}=n_i\cdot\nabla$, $\partial_{y_j}=\partial_j$, $\partial_{y_k}=L\,n_k\cdot\nabla$, and $|x|\ge c|y|$. In this section $\nabla$ without
index, $\Delta_y$, "ball" and the results of Sections 3.1-3.3 refer to the coordinates $y$ when they are applied to the functions
$$a=e^{t\Delta_y}u,\qquad b=e^{t\Delta_y}u',\qquad S=a+b,$$
while $P_t$ is still the heat semigroup in the coordinates $x$. All integrals and measures of sets are with respect to $dx=c_{g_0,g_0'}L\,dy$; since both sides of the inequalities in Section 3 contain the same Jacobian, this makes no difference. All constants $C$ are independent of $L$.

By (4.2), written in $y$-derivatives ($\partial_\ell=\sum_mc_{\ell m}\partial_{y_m}$ with $|c_{\ell m}|\le2$), and $s\le C\mu'$, with $\mu_1:=CL\mu'\le C\alpha^{-1/2}$ and with new functions $H_m,H_m'$ (linear combinations of the functions in (4.2)),
$$\partial_{y_i}u=\mu_1\Big(\sum_m\partial_{y_m}H_m+sH_0\Big),\quad|H_m|\le u;\qquad\partial_{y_k}u'=\mu_1\Big(\sum_m\partial_{y_m}H'_m+sH'_0\Big),\quad|H'_m|\le u'.\tag{5.2}$$

### 5.2 A functional and its error term

Let $A=\alpha^2$, $q_1=(q+2)/2\in(q,2)$, $\psi(z)=z^{q_1/2}(A+z)^{-(q_1-q)/2}$, $\Theta=\psi(a)\psi(b)$. Then $e(z):=z\psi'(z)/\psi(z)\in[\frac q2,\frac{q_1}2]$, $z^2\psi''/\psi\le-e(1-e)$ (because the function $e$ is non-increasing), and
$$\Theta\le(ab)^{q/2}\le S^q,\qquad\Theta\le A^{-(q_1-q)}S^{q_1}=\alpha^{-(2-q)}S^{q_1}.\tag{5.3}$$
Let $h_m=e^{t\Delta_y}H_m$, $h'_m=e^{t\Delta_y}H'_m$ $(m=0,\dots,3)$, so $|h_m|\le a$, $|h_m'|\le b$, and for a small $\eta=\eta(p)>0$
$$\Psi=\Theta\,N,\qquad N=1-\eta\sum_m(h_m/a)^2-\eta\sum_m(h'_m/b)^2\in[\tfrac12,1].$$

**Lemma 5.2.** For $\alpha\ge\alpha_0$ and $t>0$, $(\partial_t-\Delta_y)\Psi\ge-\mathsf E$ with $\mathsf E=C\Theta\min\big((\partial_j\log a)^2,(\partial_j\log b)^2\big)+C\mu_1^2s^2\Theta$.

*Proof.* Let $X=\nabla\log a$, $Y=\nabla\log b$, $e=e(a)$, $e'=e(b)$. Then
$$(\partial_t-\Delta_y)\Theta\ge\Theta\sum_mQ(X_m,Y_m),\qquad Q(X,Y)=e(1-e)X^2-2ee'XY+e'(1-e')Y^2 .$$
As $e,e'$ lie in a compact part of $(0,1)$, $Q(X,Y)\ge c(X^2+Y^2)-C\min(X^2,Y^2)$. For $v=h_m/a$ one has $(\partial_t-\Delta_y)v=2X\cdot\nabla v$, hence $(\partial_t-\Delta_y)v^2=4vX\cdot\nabla v-2|\nabla v|^2$; similarly for $v'=h_m'/b$. Since $\nabla\Theta=\Theta(eX+e'Y)$ and $|v|,|v'|\le1$,
$$(\partial_t-\Delta_y)\Psi\ge\Theta\Big[N\sum_mQ(X_m,Y_m)+\eta\sum\big(|\nabla v|^2+|\nabla v'|^2\big)-C\eta(|X|^2+|Y|^2)\Big].$$
By (5.2), $X_i=\mu_1\sum_m\partial_{y_m}h_m/a+\mu_1sh_0/a$ and $\partial_{y_m}h_m/a=\partial_{y_m}v+vX_m$, so $X_i^2\le C\mu_1^2\big(\sum|\nabla v|^2+|X|^2+s^2\big)$; the same holds for $Y_k^2$. For the direction $i$ we use $Q\ge c(X_i^2+Y_i^2)-CX_i^2$, for $k$ the bound with $-CY_k^2$, and for $j$ the bound with the
minimum. If $\eta$ is small and then $\mu_1$ is small compared with $\eta$, everything is absorbed except $\mathsf E$. $\square$

**Lemma 5.3.** Let $t_1=(\log\alpha)^2s^{-2}$, $t_*=8t_1$. For $\alpha\ge\alpha_0$
$$\int\Psi(t_*)\,dx+\int_{r_+^{-2}}^{t_*}\!\!\int\mathsf E\,dx\,dt\le C\nu^{1/4}(K+1)E.$$

*Proof.* **(0)** By Lemma 3.6(b), $S(t)\le C$ for $t\ge\frac1{16}s^{-2}$. By (5.3) $\int\Psi(t_*)\le C\alpha^{-(2-q)}\int S(t_*)\le C\alpha^{-(2-q)}E$. The second term of $\mathsf E$ contributes at most $C\mu_1^2s^2t_*KE\le C\alpha^{-1/2}KE$, because $\int S(t)^q\le\int(u+u')^q$. It remains to
estimate the integral of $\Theta\min((\partial_j\log a)^2,(\partial_j\log b)^2)$.

**(1) $a\le\nu S$ or $b\le\nu S$.** If $a\le\nu S$, the integrand is at most $S^q(a/S)^{q/2}|\nabla\log a|^2\le\nu^{1/4}S^q(a/S)^{1/4}|\nabla\log a|^2$, and Lemma 3.1(ii) with (5.1) gives $C\nu^{1/4}KE$. The same for $b$. From now on $a>\nu S$ and $b>\nu S$, and we use
$$\Theta\,(\partial_j\log a)^2\le\nu^{-2}\min\big(S^{q-2},\alpha^{-(2-q)}S^{q_1-2}\big)|\partial_ja|^2.\tag{5.4}$$

**(2) Atypical points.** Let $\epsilon=\frac1{10}$. We call $(t,y)$ atypical if $S(4^mt,y)>\nu^{-1}2^{\epsilon m}S(t,y)$ for some $m\ge1$; let $m$ be the smallest such number. By (H3), (H1) and $a>\nu S$, $t|\nabla\log a|^2\le2\log\big(8\nu^{-1}S(4t)/S(t)\big)$. If $m\ge2$, the logarithm is $\le C\log\frac1\nu$, and
$S(t)^q\le(\nu2^{-\epsilon m})^qS(4^mt)^q$. If $m=1$, then $\varrho=S(t)/S(4t)<\nu$ and $\varrho^q\log(8/(\nu\varrho))\le C\nu^q\log\frac1\nu$. So in all cases $S(t)^qt|\nabla\log a|^2\le C\nu^q\log\frac1\nu\,2^{-\epsilon m}S(4^mt)^q$, and $S(t)\le\frac12S(4^mt)$. By Lemma 3.1(iii) (with $2m$ for $k$) the atypical points contribute at most
$C\sum_m\nu^q\log\frac1\nu\,2^{-\epsilon m}m^2KE\le C\nu KE$.

**(3) Typical points: weights.** For $T>0$ let
$$\tilde S(T,y)=\sup_{y'}S(T,y+y')(1+|y'|/\sqrt T)^{-10}.$$
Then $\tilde S(T,y+y')\le(1+|y'|/\sqrt T)^{10}\tilde S(T,y)$. At a typical point $(t,y)$ (a point that is not atypical)
$$\tilde S(T,y)\le C\nu^{-1}\Gamma(T/t)\,S(t,y),\qquad\Gamma(x)=\max(x^{\epsilon/2},x^{-3/2}).\tag{5.5}$$
Indeed, by (H2) $S(T,y+y')\le C2^{3m}S(4^mT,y)$ if $2^m\sim1+|y'|/\sqrt T$, and $S(T',y)\le C\nu^{-1}(T'/t)^{\epsilon/2}S(t,y)$ for $T'\ge t$ by typicality and (H1), $S(T',y)\le(t/T')^{3/2}S(t,y)$ for $T'\le t$; the factor $2^{(3-10)m}$ makes the supremum over $m$ harmless. So for $0\le\varsigma\le1$
$$S(t,y)^{-\varsigma}\le C\nu^{-1}\Gamma(T/t)\,\tilde S(T,y)^{-\varsigma}\quad\text{at typical points}.\tag{5.6}$$
Moreover for $R>0$, $T=R^{-2}$, $N_0\geq 14$ and $0\le t_0\le T$
$$\int R^3(1+R|x'|)^{-N_0}\,S(t_0,x-x')\,dx'\le C_6L\,\tilde S(T,x).\tag{5.7}$$
Here $S(t_0,x-x')$ means $S$ at the point with these $x$-coordinates. Since $|x'|\ge c|y'|$ and $dx'=cL\,dy'$, the left side is at most $CL\int R^3(1+R|y'|)^{-N_0}S(t_0,y-y')dy'$; replacing the kernel by its convolution with $p_T$, which is larger up to a constant, and using $p_T*S(t_0)=S(T+t_0)\le CS(2T)=Cp_T*S(T)$, we get (5.7).

**(4) Decomposition of $u$.** Let $\mathcal R=\{2s,4s,8s,\dots\}$ and take a smooth partition of unity $1=\varphi(\zeta/s)+\sum_{R\in\mathcal R}\eta_0(\zeta/R)$ with $\varphi$ supported in $|\zeta|\le2$ and $\eta_0$ in $\frac12\le|\zeta|\le2$. For a frequency $\zeta=z-z'$ of $u$ with $|\zeta|\ge s$, (2.2) gives
$|n_i\cdot\zeta|=C_i|-((g-g_0)+(g'-g_0))\cdot\zeta+(w-w')|\le C\alpha^{-1}|\zeta|$. Let $\kappa'=\kappa_1/32$, $\kappa\le\kappa_1/60$. If a unit vector $D$ satisfies $|D\cdot n_i|<2\kappa'$ and $|D\cdot n_k|<2\kappa'$, then $|D_i|,|D_k|\le2\kappa'+4\kappa<\kappa_1/7$, and so $|D-e_j|<\kappa_1/4$ or $|D+e_j|<\kappa_1/4$. So $\eta_0(\zeta)$ can be split, by a smooth partition of unity in $\zeta/|\zeta|$ taken from a bounded set of functions, into
$\eta_{gen}+\eta_++\eta_-+\eta'$, where $|n_k\cdot\zeta|\ge\kappa'|\zeta|$ on $\operatorname{supp}\eta_{gen}$, $|\zeta/|\zeta|\mp e_j|\le\kappa_1/4$ on $\operatorname{supp}\eta_\pm$, and $|n_i\cdot\zeta|\ge\kappa'|\zeta|$ on $\operatorname{supp}\eta'$. For large $\alpha$ the last part does not meet the spectrum of $u$. Accordingly
$$u=u_{low}+\sum_{R\in\mathcal R}\big(u_R^{gen}+u_R^++u_R^-\big),\qquad\partial_ja=\partial_ja_{low}+\sum_R\big(\partial_ja_R^{gen}+\partial_ja_R^++\partial_ja_R^-\big),$$
where $a_\bullet=e^{t\Delta_y}u_\bullet$. The sums are finite, since the spectrum of $u$ is bounded.

**(5) Low part.** Let $T=s^{-2}$. $\partial_ju_{low}$ is the convolution of $u$ with a kernel bounded by $C_Ns\cdot s^3(1+s|x|)^{-N}$, so $|\partial_ju_{low}|\le CsL\tilde S(T)$ by (5.7) with $t_0=0$, and $|\partial_ja_{low}(t)|\le CsL(1+t/T)^5\tilde S(T)$. By the second bound in (5.4), and (5.6) with $\varsigma=2-q_1$, the contribution of $a_{low}$ is at most
$$C\alpha^{-(2-q)}\nu^{-3}L^2s^2\int_0^{t_*}(1+t/T)^{10}\Gamma(T/t)\,dt\int\tilde S(T)^{q_1}dx\le C\alpha^{-(2-q)}\nu^{-3}L^2(\log\alpha)^{C}E\le C\nu E .$$
Here $\tilde S(T)\le\sup S(T)\le C$ and $\int\tilde S(T)\,dx\le CE$ (by (H2), $\tilde S(T,y)\le C\int T^{-3/2}(1+|y'|/\sqrt T)^{-10}S(2T,y-y')dy'$), and $\nu^{-3}L^2=\nu^{-23}=\alpha^{23(2-q)/100}$.

**(6) Generic part.** Let $t_R=(LR)^{-2}$. On $\operatorname{supp}\eta_{gen}(\cdot/R)$ the vector $\zeta^y=(n_i\cdot\zeta,\zeta_j,Ln_k\cdot\zeta)$ satisfies $cLR\le|\zeta^y|\le CLR$. We have $\partial_ja_R^{gen}(t)=\mathcal K*\partial_{y_k}a(t_R)$ with
$$\hat{\mathcal K}(\zeta)=\frac{\zeta_j}{L\,n_k\cdot\zeta}\,\eta_{gen}(\zeta/R)\,e^{-4\pi^2(t-t_R)|\zeta^y|^2}.$$
As a function of $\zeta/R$ this is $L^{-1}e^{-ctL^2R^2}$ times a function from a bounded subset of $C_c^\infty$ (for $t\le t_R$ the exponential is bounded with its derivatives). So $|\partial_ja_R^{gen}(t)|\le CL^{-1}e^{-ctL^2R^2}K_R*|\partial_{y_k}a(t_R)|$, $K_R(x)=R^3(1+R|x|)^{-20}$. Let $T=R^{-2}$. By (5.7), $\tilde S(T)\ge cL^{-1}K_R*S(t_R)$, and since
$(X,v)\mapsto X^{q-2}v^2$ is convex and homogeneous (Lemma 3.1(iv)), Jensen's inequality gives
$$\int\tilde S(T)^{q-2}\big(K_R*|\partial_{y_k}a(t_R)|\big)^2dx\le CL^{2-q}\int S(t_R)^{q-2}|\nabla a(t_R)|^2dx .$$
With (5.4) and (5.6), $\varsigma=2-q$, and with $\tau=tL^2R^2$, $\Gamma(T/t)=\Gamma(L^2/\tau)\le L^{\epsilon}\Gamma(1/\tau)$, the contribution of $a_R^{gen}$ alone would be at most
$$C\nu^{-3}L^{-2}L^{2-q}L^\epsilon\,t_R\!\int S(t_R)^{q-2}|\nabla a(t_R)|^2dx\cdot\int_0^\infty e^{-2c\tau}\Gamma(1/\tau)d\tau .$$
By Lemma 3.1(iv), $t_R\int S(t_R)^{q-2}|\nabla a(t_R)|^2dx\le\frac43\int_{t_R/4}^{t_R}\int S^{q-2}|\nabla a|^2dx\,dt$, and the intervals $[t_R/4,t_R]$, $R\in\mathcal R$, do not overlap. To sum over $R$ before squaring we use the Cauchy-Schwarz inequality with the weights $\min(\tau,1/\tau)^{1/10}$, whose sum over $R$ is bounded for each $t$; this only
changes the integrand in $\tau$ by the factor $\max(\tau,1/\tau)^{1/10}$. So by Lemma 3.1(ii) the generic part contributes at most $C\nu^{-3}L^{-q+\epsilon}KE\le C\nu KE$.

**(7) Light part.** Let $M^\pm$ be the function with Fourier transform $\eta_\pm$, so $u_R^\pm=M_R^\pm*u$. On $\operatorname{supp}\eta_\pm(\cdot/R)$ we have $|\zeta_j|\ge R/4$. We factor $e^{t\Delta_y}=e^{t\partial_{y_k}^2}e^{t(\partial_{y_i}^2+\partial_{y_j}^2)}$. The symbol $2\pi i\zeta_je^{-4\pi^2t((n_i\cdot\zeta)^2+\zeta_j^2)}$, multiplied by a cutoff which is 1 on the support, is
$Re^{-ctR^2}$ times a function of $\zeta/R$ from a bounded subset of $C_c^\infty$. Hence $|\partial_ja_R^\pm(t)|\le CRe^{-ctR^2}k*|M_R^\pm*u|$, where $k$ is the convolution of $K_R$ with the Gaussian of $e^{t\partial_{y_k}^2}$, and $\int k(x')(1+R|y'|)^{10}dx'\le C(1+tR^2)^5$. With $T=R^{-2}$ and the slow variation of $\tilde S(T)$ (and Cauchy-Schwarz),
$$\int\tilde S(T)^{q-2}\big(k*|M_R^\pm*u|\big)^2dx\le C(1+tR^2)^{10}\int\tilde S(T)^{q-2}|M_R^\pm*u|^2dx .$$
By (5.4), (5.6), $\Gamma(T/t)=\Gamma(1/(tR^2))$, integration over $t\ge r_+^{-2}$ (with $\tau=tR^2\ge(R/r_+)^2$), and Cauchy-Schwarz over $R$ as in (6), the light part contributes at most
$$C\nu^{-3}\sum_\pm\sum_{R\in\mathcal R}e^{-c(R/r_+)^2}\int\tilde S(R^{-2})^{q-2}|M_R^\pm*u|^2dx .$$
By (5.7), $\Sigma_R=C_6L\tilde S(R^{-2})\ge W_R*u$. So Lemma 4.1 (applied to $M^+$ and to the complex conjugate of $M^-$) bounds this by $C\nu^{-3}L^{2-q}\beta'^{(q-1)/2}KE\le C\nu^{-13}\alpha^{-c'(q-1)/2}KE\le C\nu KE$. $\square$

### 5.3 Proof of Proposition 5.1

Let $\mathcal X$ be the set in the proposition. By Lemma 3.6(b) only $t\le\frac1{16}s^{-2}$ occur, if $\alpha\ge\alpha_0$. For $x\in\mathcal X$ there is thus $t\in[r_+^{-2},\frac1{16}s^{-2}]$ with
$$P_tu(x)\ge c_2\lambda,\qquad P_tu'(x)\ge c_2\lambda.\tag{5.8}$$
We choose one such $t$ and call it $T(x)$. Put $\mathcal N=\{\mathcal Mu+\mathcal Mu'>\alpha^{2+c_\nu}\}$ ($\mathcal M$ in the coordinates $x$). By (5.1) $|\mathcal N|\le C\alpha^{-p-qc_\nu}KE$.

**Stage 1.** Let $\mathcal Z=\{x:\exists t\in[r_+^{-2},t_1]:a(t,x)\ge\nu_1\lambda,\ b(t,x)\ge\nu_1\lambda\}$. For $x\in\mathcal Z$ let $\varrho\in2^{\mathbf Z}$ with $\frac12\sqrt t<\varrho\le\sqrt t$ and $\tau=8\varrho^2\in(2t,8t]$. By (H2), $a(\tau,\cdot),b(\tau,\cdot)\ge c\nu_1\lambda$ on the ball $B(x,\varrho)$ (in the coordinates $y$). $\psi$ is increasing and
$\psi(c\nu_1\lambda)\ge c\nu_1\lambda^{q_1/2}\alpha^{-(q_1-q)}\ge c\nu_1\alpha^{q-2c_5}$. So $\Psi(\tau,\cdot)\ge\psi_0:=c\nu_1^2\alpha^{p-4c_5}$ there. By Vitali's lemma there are disjoint balls $B_l$ of this kind with $|\mathcal Z|\le C\sum|B_l|$, and Lemma 3.2 with $t_-=r_+^{-2}$ and Lemma 5.3 give
$$|\mathcal Z|\le C\nu_1^{-2}\alpha^{-p+4c_5}\nu^{1/4}(K+1)E=C\alpha^{-p+4c_5-c_\nu/8}(K+1)E .$$

**Stage 2.** Let $x\in\mathcal X\setminus\mathcal N$, $T=T(x)$. By (4.2) $n_k\cdot\nabla P_Tu'=P_T(\mu'\sum\partial_\ell H_\ell+s^2J')$, and $T\le s^{-2}$, so with (H4), (H2) and $x\notin\mathcal N$, for $|v|\le L^2\sqrt T$,
$$|P_Tu'(x+vn_k)-P_Tu'(x)|\le CL^2\mu'\sup_{|v'|\le L^2\sqrt T}P_{2T}u'(x+v'n_k)\le CL^2\mu'L^6\mathcal Mu'(x)\le CL^8\alpha^{1+c_\nu}\le\tfrac12c_2\lambda .$$
The last step holds for $\alpha\ge\alpha_0$ since $L^8\alpha^{c_\nu}=\alpha^{81c_\nu}$, $81c_\nu<0.81$ and $\lambda\ge\alpha^{2-2c_5}$. Hence, by (H2), $P_{2T}u'\ge c\lambda$ at all points $x+v'n_k+x'$, $|v'|\le L^2\sqrt T$, $|x'|\le4\sqrt T$; these contain the ball $B(x,2\sqrt T)$ in the coordinates $y$. Now $4T\Delta_y-2T\Delta_x$ is elliptic, so $b(4T)=e^{4T\Delta_y}u'$ is the convolution of $P_{2T}u'$ with a Gaussian probability density which
in the coordinates $y$ has the size of $p_T$ up to constants. We conclude
$$b(4T(x),\cdot)\ge c_1\lambda\quad\text{on the ball }B(x,\sqrt{T(x)})\text{ in the coordinates }y.\tag{5.9}$$
Let $C_\alpha^2=C_3\log\alpha$ with a large constant $C_3$. By (H1), $b(C_\alpha^2T,x)\ge cC_\alpha^{-3}\lambda\ge\nu_1\lambda$, and $C_\alpha^2T\le t_1$. So
$$a(C_\alpha^2T(x),x)<\nu_1\lambda\qquad\text{for }x\in\mathcal X':=\mathcal X\setminus(\mathcal N\cup\mathcal Z).\tag{5.10}$$
By Vitali's lemma there are $x_l\in\mathcal X'$ such that the balls $B_l=B(x_l,\sqrt{T_l})$, $T_l=T(x_l)$ (coordinates $y$), are disjoint and each $x\in\mathcal X'$ lies in some $5B_l$ with $T(x)\le4T_l$. By (5.9), the maximal theorem in the coordinates $y$ and (5.1), $\sum|B_l|\le C\lambda^{-q}KE$.

Let $x\in\mathcal X'\cap5B_l$, $T(x)\le4T_l$, and let $V_l=B(x_l,C_\alpha\sqrt{T_l})$ in the coordinates $y$. For $x'\notin V_l$ we have $|x-x'|\ge cC_\alpha\sqrt{T_l}$, so $P_{T(x)}(u1_{V_l^c})(x)\le C\alpha^{-cC_3}P_{2T(x)}u(x)\le C\alpha^{-cC_3+2+c_\nu}\le\frac12c_2\lambda$. Thus $\mathcal M(u1_{V_l})(x)\ge c\lambda$, and by the weak type $(1,1)$ inequality and (5.10)
$$|\mathcal X'\cap5B_l|\le\frac C\lambda\int_{V_l}u\,dx\le\frac C\lambda|V_l|\,a(C_\alpha^2T_l,x_l)\le CC_\alpha^3\nu_1|B_l| .$$
Summing over $l$, $|\mathcal X'|\le C(\log\alpha)^{3/2}\nu_1\lambda^{-q}KE\le C(\log\alpha)^{3/2}\alpha^{-p-c_\nu/16+2qc_5}KE$. Since $c_5\le c_\nu/2^8$, each of the three bounds is at most $C\alpha^{-p-c_\nu/64}(K+1)E$. $\square$

## 6. A local trilinear inequality

Let $a'=\frac12-2^{-12}$. (Any fixed $a'<\frac12$ is possible here.)

**Lemma 6.1.** There is an absolute constant $\mu\in(0,1)$ with the following property. For $i=1,2,3$ let $G_i$ be a function with the index $i$ as in one of the cases of Section 3.5, with numbers $w_{0,i}$, and let $t>0$ with $w_{0,i}^2t\le C_7$. Then for *every* $x\in\mathbf R^3$
$$P_t\Big(\prod_{i=1}^3|G_i|^{2a'}\Big)(x)\le C\prod_{i=1}^3\Big(P_t|\hat G_i|^2(x)\Big)^{a'},\qquad\hat G_i=\hat G_i[w_{0,i}],$$
where $C$ depends on $C_7$ only.

*Proof.* We may assume $G_i\not\equiv0$. Let $v_i(\sigma)=P_\sigma|\hat G_i|^2>0$ for $\sigma>0$, and $h_{i\ell}(\sigma)=P_\sigma H_{i\ell}$, $h_{i0}(\sigma)=P_\sigma J_i$ with the functions of Lemma 3.4, so $|h_{i\ell}|\le2v_i$, $|h_{i0}|\le4\pi v_i$ and $\partial_iv_i=\mu\sum_\ell\partial_\ell h_{i\ell}+w_{0,i}h_{i0}$. Put
$X_i=\nabla\log v_i$, $V=\prod v_i^{a'}$, $\varphi_{i\ell}=h_{i\ell}/v_i$ and (sums over $i,\ell\in\{1,2,3\}$)
$$\Psi=V\Big(1-\eta\sum_{i,\ell}\varphi_{i\ell}^2\Big),\qquad\tfrac12V\le\Psi\le V.$$
As in the proof of Lemma 5.2,
$$(\partial_\sigma-\Delta)V=V\sum_{m=1}^3Q(X_{1m},X_{2m},X_{3m}),\qquad Q(X,Y,Z)=a'(X^2+Y^2+Z^2)-a'^2(X+Y+Z)^2,$$
$$(\partial_\sigma-\Delta)\Psi\ge V\Big[\Big(1-\eta\sum\varphi_{i\ell}^2\Big)\sum_mQ(X_{1m},X_{2m},X_{3m})+\eta\sum|\nabla\varphi_{i\ell}|^2-C\eta\sum|X_i|^2\Big].$$
For $Z=0$ we have $Q\ge a'(1-2a')(X^2+Y^2)$. So $Q(X_{1m},X_{2m},X_{3m})\ge c\sum_iX_{im}^2-CX_{mm}^2$: in the direction $m$ the function $v_m$ takes the role of $Z$. Moreover $\partial_mv_m/v_m=\mu\sum_\ell(\partial_\ell\varphi_{m\ell}+\varphi_{m\ell}X_{m\ell})+w_{0,m}\varphi_{m0}$, so
$X_{mm}^2\le C\mu^2\big(\sum_\ell|\nabla\varphi_{m\ell}|^2+|X_m|^2\big)+Cw_{0,m}^2$. Choose first $\eta$ and then $\mu$ small. Then with $w^2=\sum w_{0,i}^2$
$$(\partial_\sigma-\Delta)\Psi\ge-Cw^2V\ge-2Cw^2\Psi .$$
Hence $\sigma\mapsto e^{2Cw^2\sigma}P_{t-\sigma}\Psi(\sigma)(x)$ is non-decreasing on $(0,t)$. (Differentiate $\int p_{t-\sigma}(x-y)\Psi(\sigma,y)\chi(y/\varrho)dy$; $\Psi$ is bounded, and the terms with derivatives of $\chi$ tend to 0 for $\varrho\to\infty$.) As $\sigma\to t$ it tends to $e^{2Cw^2t}\Psi(t,x)\le C\prod(P_t|\hat G_i|^2(x))^{a'}$.
As $\sigma\to0$, Fatou's lemma and $\Psi\ge\frac12V$ give the lower bound $\frac12P_t(\prod|\hat G_i|^{2a'})(x)\ge\frac12P_t(\prod|G_i|^{2a'})(x)$. $\square$

This is the place where three different directions are used. It is a pointwise version, at one scale, of the trilinear Kakeya inequality; $\mu$ is now fixed, and we assume $\kappa\le\mu/16$ and that $\kappa/\mu$ is so small that Case 1 of Section 3.5 applies.

## 7. The $L^4$ theorem at one scale

**Theorem 7.1** (Lai and Xu, arXiv:2612.26385v1, Theorem 1.2; proof in Appendix A). Let $A_1,M_1\ge1$. Let $I$ be a finite set, $b_\iota\in\mathbf R^2$ for $\iota\in I$, and suppose that every disc of radius $64A_1$ contains at most $M_1$ of the points $b_\iota$ (counted with multiplicity). Let $g_\iota\in L^4(\mathbf R^3)$ have values in a Hilbert space and
$$\operatorname{supp}\hat g_\iota\subset\{(\xi,\eta):|\xi-b_\iota|\le\tfrac12A_1,\ |\eta-|\xi|^2|\le\tfrac12A_1\}.$$
Then $\|\sum_\iota g_\iota\|_4^4\le C(A_1,M_1)\,(1+\log\#I)\,\big(\sum_\iota\|g_\iota\|_4^2\big)^2$.

We use it for the pieces of a wave with labels in small cubes, after removing the places where a single piece is too large.

Let $F$ be a wave of index $i\in\{1,3\}$ of the special system with $m(F)\le1$, let $r_-\in2^{\mathbf Z}$, $s/8\le r_-\le1$, and let $\varkappa_1,\dots,\varkappa_N$ be different dyadic label cubes of side $r_-$, $N\le\alpha^{C}$ with $\alpha$ as below. Let $F_n$ be the partial sum of $F$ over some set of $\theta$ with labels in $\varkappa_n$,
$m_n=m(F_n)$, $E_n=E(F_n)$, so $\sum m_n\le1$, $\sum E_n\le E(F)$. Let $\alpha\ge2$ be a parameter and $0<c_{\rm cut}<1$. (The constant in (a) depends also on the constant $C$ in $N\le\alpha^C$.)

**Proposition 7.2.** There are functions $c_n:\mathbf R^3\to[0,1]$ such that

(a) $\int|\sum_n(1-c_n)F_n|^4dx\le C\log\alpha\;\alpha^{(1-c_{\rm cut})(4-p)}KE(F)$ for $\alpha\ge2$;

(b) $\sum_n\int|c_nF_n|^2dx\le C\alpha^{-(1-c_{\rm cut})(p-2)}KE(F)$;

(c) the spectrum of each component of $c_nF_n$ lies in a ball of radius 1, and on it we have $|g|\le2\kappa$, $|w|\le C_8r_-^2$, and $g$ has distance at most $\frac18r_-$ from $\varkappa_n$ (recall $\lambda\le\frac1{100}$).

*Proof.* Let $g_n$ be the centre of $\varkappa_n$, $\mathbf n=e_i+2C_ig_n$. Let $z,z'$ be in the spectrum of $F_n^\omega$. Then $|g-g_n|\le Cr_-$, $|w|\le\varepsilon s^2\le Cr_-^2$, hence $|z-z'|\le Cr_-$ by Lemma 2.6(b) and $|\mathbf n\cdot(z-z')|\le CC_ir_-^2$ by (2.2). So the spectrum is contained in a translate of the plate
$\mathcal P_n=\{|\zeta|\le C_9r_-,\ |\mathbf n\cdot\zeta|\le C_9C_ir_-^2\}$. For $y=y^\perp+\tau\mathbf n/|\mathbf n|$, $y^\perp\cdot\mathbf n=0$, put $|y|_n=r_-|y^\perp|+C_ir_-^2|\tau|$ and
$$F_n^*(x)^2=C|\mathcal P_n|\int(1+|y|_n)^{-8}|F_n(x-y)|^2dy .$$
For fixed $\omega$ the function $F_n^\omega$ is reproduced, up to a character, by a kernel which is $\le C_M|\mathcal P_n|(1+|y|_n)^{-M}$. Hence $|F_n|\le F_n^*$. Also $F_n^*(x+y)\le(1+|y|_n)^4F_n^*(x)$, and $\int(F_n^*)^p\le C\int|F_n|^p\le CKm_n^{q-1}E_n$ by Jensen's inequality and (2.3).

Let $T_n=\alpha^{1-c_{\rm cut}}m_n^{1/2}$ (we drop the $n$ with $m_n=0$), $A_n=\{F_n^*\ge T_n\}$ and $c_n=1_{A_n}*w_n$, where $w_n\ge0$, $\int w_n=1$, $w_n(y)\le C|\mathcal P_n|(1+|y|_n)^{-20}$ and $\hat w_n$ is supported in $\{|\zeta|\le c_{10}r_-,\ |\mathbf n\cdot\zeta|\le c_{10}C_ir_-^2\}$ with a small $c_{10}$.

*First claim:* $|(1-c_n)F_n|\le CT_n$. This is clear where $F_n^*\le T_n$. Let $\Lambda_1=F_n^*(x)/T_n>1$. If $x-y\notin A_n$, then $F_n^*(x)\le(1+|y|_n)^4T_n$, so $1+|y|_n\ge\Lambda_1^{1/4}$, and $1-c_n(x)\le\int_{1+|y|_n\ge\Lambda_1^{1/4}}w_n\le C\Lambda_1^{-17/4}\le C/\Lambda_1$.

*Second claim:* (b). By the slow variation of $F_n^*$, $\int c_n^2|F_n|^2\le\int c_n(F_n^*)^2\le C\int_{A_n}(F_n^*)^2\le CT_n^{2-p}\int(F_n^*)^p\le C\alpha^{-(1-c_{\rm cut})(p-2)}m_n^{1-q}Km_n^{q-1}E_n$.

*Spectrum.* $A_n$ has finite measure, so the spectrum of $c_n$ lies in $\operatorname{supp}\hat w_n$. If $z$ is in the spectrum of $F_n^\omega$ (which lies in a ball of radius $\kappa$) and $z'=z+\zeta$, $\zeta\in\operatorname{supp}\hat w_n$, then $|g(z')-g(z)|\le\|B\|c_{10}r_-\le c_{10}\kappa r_-$, and by (2.2)
$$C_i|w(z')-w(z)|=\big|\mathbf n\cdot\zeta+C_i\big((g(z)-g_n)+(g(z')-g_n)\big)\cdot\zeta\big|\le CC_ir_-^2 .$$
As $|g(z)|\le\kappa$ and $g(z)$ has distance at most $\lambda s\le8\lambda r_-$ from $\varkappa_n$, this gives (c), and the same statement for the spectrum of $(1-c_n)F_n$.

*Third claim:* (a). For each $n$ choose $\theta_n$ with label in $\varkappa_n$ among the caps of $F_n$ and let $b_n=c_{\theta_n}/(D_0r_-)$. By (S2), for $z$ in the spectrum of $(1-c_n)F_n^\omega$ and $(\xi,\eta)=Tz+\zeta_i^\omega$ we have $||\xi|^2-\eta|=D_0^2|w(z)|\le C(D_0r_-)^2$ and
$|\mathcal L(\xi-c_{\theta_n})|=D_0|g(z)-g_{\theta_n}|\le CD_0r_-$, so $|\xi-c_{\theta_n}|\le CD_0r_-$, since $|\mathcal Lu|\ge\sigma b_*^2|u|$. Similarly, if $|b_n-b_{n'}|\le C$, then $|g_{\theta_n}-g_{\theta_{n'}}|\le Cr_-$, and so each disc of radius $C$ contains at most $C'$ of the $b_n$. After multiplication of the
components with the characters $e(\zeta_i^\omega\cdot x)$, the linear change of variables $T$, and the scaling $(\xi,\eta)\mapsto(\xi/(D_0r_-),\eta/(D_0r_-)^2)$ (both sides of Theorem 7.1 scale in the same way), Theorem 7.1 applies with constants $A_1,M_1$ depending on $p$ only. By the first claim,
$$\|(1-c_n)F_n\|_4^4\le CT_n^{4-p}\int|F_n|^p\le C\alpha^{(1-c_{\rm cut})(4-p)}m_n^{2-q}Km_n^{q-1}E_n=C\alpha^{(1-c_{\rm cut})(4-p)}Km_nE_n .$$
As $\sum_n(m_nE_n)^{1/2}\le(\sum m_n)^{1/2}(\sum E_n)^{1/2}\le E(F)^{1/2}$ and $\log N\le C\log\alpha$, (a) follows. $\square$

The gain is in (a): for $c_{\rm cut}>0$ Chebyshev's inequality at a level close to $\alpha$ gives $\alpha^{-4}\alpha^{(1-c_{\rm cut})(4-p)}=\alpha^{-p-c_{\rm cut}(4-p)}$, so a loss of powers of $\log\alpha$ is harmless. This is where $p<4$ enters.

## 8. Classification of the caps, blocks of scales

### 8.1 Exponents

All exponents depend on $p$ only. With $c_\nu=(2-q)/100$, $c_b=c_\nu/64$, $c'=28c_\nu/(q-1)$ as in Section 5 we put
$$c_6=\frac{c_b}8,\quad\varepsilon_I=\frac{q-1}4c_6,\quad c_5=\frac{q-1}8\varepsilon_I,\quad c_3=\frac{c_5}8,\quad c_4=\frac{c_3}{16},\quad c_{\rm cut}=\frac{c_4}{16},\quad\varepsilon_B=\frac{4-p}4c_{\rm cut},\quad c_0=\frac{q-1}{16}\varepsilon_B .$$
Since $0<q-1<1$ and $4-p<2$, each of these numbers is smaller than the preceding one. The following inequalities will be used; $a'=\frac12-2^{-12}$ as in Section 6.
$$c_5\le c_\nu/2^8,\qquad\varepsilon_I+2c_5+2c_6<c_b,\qquad c_6(q-1)>c_5+\varepsilon_I,\qquad\varepsilon_I(q-1)>qc_5;\tag{8.1}$$
$$c_{\rm cut}(4-p)>4c_0+2\varepsilon_B,\qquad\varepsilon_B(q-1)>pc_0,\qquad2(q-1)>\varepsilon_B+pc_0;\tag{8.2}$$
$$a'c_4>c_5(1-2a')+3c_0+2\varepsilon_B+c_{\rm cut}(p-2),\qquad2a'c_5>qc_3+3c_0,\qquad a'c_3>qc_4+5c_0 .\tag{8.3}$$
(Proof of the first inequality in (8.3): $c_5(1-2a')=128c_4\cdot2^{-11}=c_4/16$, $c_{\rm cut}(p-2)\le2c_{\rm cut}=c_4/8$, $2\varepsilon_B\le c_{\rm cut}=c_4/16$, $3c_0\le\varepsilon_B\leq c_4/32$, and $a'>\frac7{16}$. The others are obvious.) All these inequalities hold with a margin of $4c_1$, where $c_1:=c_0/3$.
We also put $\beta=\alpha^{-c'-5}$ and $C_{10}=2c'+13$.

### 8.2 The classification

Let $F_1,F_2,F_3$ be a special system with $m(F_i)\le1$, $\alpha\ge\alpha_0$, $r_0\in2^{\mathbf Z}$ with $\frac12\alpha^{-1}<r_0\le\alpha^{-1}$ and
$$\mathcal S=\{r\in2^{\mathbf Z}:\ s/8\le r\le1\}.$$
Let $i\in\{1,3\}$, $\Theta_i=\Theta_{F_i}$, and let $\mathfrak m_i$ be the label mass of $F_i$. The mass of a set $\Theta'\subset\Theta_i$ is $\sum_{\Theta'}\|f_\theta\|_*^2$.

*Heavy slabs.* Let $j\ne i$. Start with $\Theta_i$ and go through the scales $r\in\mathcal S$, $r\le r_0$, from the finest to the coarsest. At the scale $r$, as long as there is a slab $\{g:|D\cdot g-b|\le r\}$, $|D-e_j|\le\kappa_1$, $b\in\mathbf R$, such that the remaining caps with labels in it have mass $\ge\beta$, remove these caps, and put
$r_{ij}(\theta)=r$ for them. At most $\beta^{-1}$ slabs are used in total. For the caps which are never removed let $r_{ij}(\theta)=\infty$. By construction, for $r\in\mathcal S$, $r\le r_0$:
$$\{\theta:r_{ij}(\theta)>r\}\ \text{is }(e_j,\beta)\text{-light up to scale }r,\ \text{and so are its subsets}.\tag{8.4}$$

*Doubly heavy caps.* Let $j<k$ be the two indices different from $i$. For $r\in\mathcal S$ let
$$\Theta_i^{dh}(r)=\{\theta\in\Theta_i:\max(r_{ij}(\theta),r_{ik}(\theta))\le r\}\ \ (r\le r_0),\qquad\Theta^{dh}_i(r)=\Theta_i\ \ (r>r_0).$$
These sets increase with $r$. *The labels of $\Theta_i^{dh}(r)$ lie in at most $C\alpha^{2c'+10}$ dyadic cubes of side $r$.* For $r>r_0$ this is clear since the labels are bounded. Let $r\le r_0$. Every $\theta\in\Theta_i^{dh}(r)$ has its label in one of the at most $\beta^{-2}$ intersections of a slab of width $\le r$ in a direction $D$ with $|D-e_j|\le\kappa_1$ and a
slab of width $\le r$ in a direction $D'$ with $|D'-e_k|\le\kappa_1$. If $x$ is the difference of two labels in the same intersection, then $|x_j|,|x_k|\le2r+\kappa_1|x|$, and Lemma 2.6(a) gives $|x|\le C_S(2r+\kappa_1|x|)\le2C_Sr+\frac14|x|$. So each intersection contains only labels in a ball of radius $Cr$.

*Stopped caps.* For $r\le r_0$ the complement of $\Theta_i^{dh}(r)$ is the union of
$$\Theta_i^{st,1}(r)=\{r_{ij}>r\},\qquad\Theta_i^{st,2}(r)=\{r_{ij}\le r<r_{ik}\}.$$
By (8.4) the first set is $e_j$-light and the second one $e_k$-light up to scale $r$. For $r>r_0$ let $\Theta_i^{st,\tau}(r)=\emptyset$. $F_i^{dh,r}$ and $F_i^{st,\tau,r}$ are the corresponding partial sums, so $F_i=F_i^{dh,r}+F_i^{st,1,r}+F_i^{st,2,r}$ for all $r\in\mathcal S$.

### 8.3 Blocks for the stopped parts ($I$-blocks)

Divide $\{r\in\mathcal S:r\le r_0\}$ into intervals of consecutive scales $I=\{r_-,2r_-,\dots,r_+\}$ such that for both $i\in\{1,3\}$ the set
$$Ch_{i,I}=\{\theta\in\Theta_i:\ r_{ij}(\theta)\in(r_-,r_+]\ \text{or}\ r_{ik}(\theta)\in(r_-,r_+]\}$$
has mass $\le\alpha^{-\varepsilon_I}$ (this set is empty if $r_-=r_+$). Choose the blocks greedily, starting at the finest scale and each as long as possible. If a block $(r_-,\dots,r_+)$ cannot be prolonged, then for some $i,j$ the mass of $\{r_-<r_{ij}\le2r_+\}$ is at least $\frac12\alpha^{-\varepsilon_I}$; the intervals $(r_-,2r_+]$ of different blocks are disjoint, and for each of the four pairs $(i,j)$ the masses of $\{r_{ij}=r\}$, $r\in\mathcal S$, have sum $\le1$. So there are at most $C\alpha^{\varepsilon_I}$ blocks. For $r\in I$ we have $F_i^{st,\tau,r}=F_i^{st,\tau,I}+F_i^{ch,\tau,r}$, where $F_i^{st,\tau,I}$ is the partial sum over
$$\{r_{ij}>r_+\}\ (\tau=1),\qquad\{r_{ij}\le r_-,\ r_{ik}>r_+\}\ (\tau=2),$$
which is independent of $r$ and light, in the direction $e_j$ resp. $e_k$, up to scale $r_+$; and $F_i^{ch,\tau,r}$ is the partial sum over $\{\theta\in Ch_{i,I}:r<r_{ij}\leq r_+\}$ for $\tau=1$, and for $\tau=2$ over
$\{\theta\in Ch_{i,I}:r_{ij}\le r\}\setminus\{\theta\in Ch_{i,I}:\max(r_{ij},r_{ik})\le r\}$. All these sets are monotone in $r$. So Lemma 3.3 gives, also for the enriched functions,
$$\int\sup_{r\in I}|\hat F_i^{ch,\tau,r}|^pdx\le CK\alpha^{-\varepsilon_I(q-1)}E(F_{i,Ch_{i,I}}),\qquad\sum_IE(F_{i,Ch_{i,I}})\le2E(F_i).\tag{8.5}$$

### 8.4 Blocks for the doubly heavy parts ($B$-blocks)

For a dyadic label cube $Q$ of side $r\in\mathcal S$, $r/2\in\mathcal S$, let $\operatorname{ch}_i(Q)$ be a dyadic subcube of side $r/2$ which contains the largest mass of $\Theta_i^{dh}(r/2)$ among the 8 subcubes (any fixed choice, if there are several). $Q_r(\theta)$ is the dyadic cube of side $r$ containing $g_\theta$. We say that $\theta$ has a *side event* at $r$ if $\theta\in\Theta_i^{dh}(r/2)$ and
$Q_{r/2}(\theta)\ne\operatorname{ch}_i(Q_r(\theta))$. For $\theta\in\Theta_i^{dh}(r)$ let $M_r(\theta)$ be the mass of $\{\theta'\in\Theta_i^{dh}(r):g_{\theta'}\in Q_r(\theta)\}$. This decreases if $r$ decreases, and at a side event $M_{r/2}(\theta)\le\frac12M_r(\theta)$, because the selected subcube carries at least as much mass of $\Theta_i^{dh}(r/2)$. As $M_r\le1$, each $\theta$
has at most $C\log\alpha$ *proper* side events, i.e. side events with $M_{r/2}(\theta)\ge\alpha^{-C_{10}}$.

Divide $\mathcal S$ into intervals of consecutive scales $b=\{r_-,\dots,r_+\}$, each contained in $\{r\le r_0\}$ or in $\{r>r_0\}$, such that for $i\in\{1,3\}$ the set $Ps_{i,b}$ of the $\theta$ with a proper side event at some $r\in b$, $r>r_-$, and the set $Ch_{i,b}=\{\theta:r_-<\max(r_{ij},r_{ik})\le r_+\}$ (for $r_+\leq r_0$; empty otherwise) have mass
$\le\alpha^{-\varepsilon_B}$. This is possible with at most $C\alpha^{\varepsilon_B}\log\alpha$ blocks.

Let $b$ be a block and $i\in\{1,3\}$. For a dyadic cube $Q$ of side $r_+$ let $\varkappa_Q$ be the cube of side $r_-$ which is obtained from $Q$ by repeated application of $\operatorname{ch}_i$, and let $F_{i,Q}$ be the partial sum of $F_i$ over the $\theta\in\Theta_i^{dh}(r_-)$ with labels in $\varkappa_Q$. If $\theta\in\Theta_i^{dh}(r_-)$, $g_\theta\in Q$, is not of this kind, then $\theta$ has
a side event at some $r\in b$, $r>r_-$; so $\theta\in Ps_{i,b}$ or $M_{r_-}(\theta)<\alpha^{-C_{10}}$. The set $Ti_{i,b}$ of the $\theta\in\Theta_i^{dh}(r_-)$ with $M_{r_-}(\theta)<\alpha^{-C_{10}}$ has mass at most $C\alpha^{2c'+10}\alpha^{-C_{10}}\le\alpha^{-2}$. Therefore, for all $r\in b$,
$$F_i=\sum_QF_{i,Q}+F_i^{sd,b}+F_i^{ch,b,r}+F_i^{st,1,r}+F_i^{st,2,r},\tag{8.6}$$
where $F_i^{sd,b}$ is a partial sum over a subset of $Ps_{i,b}\cup Ti_{i,b}$ and $F_i^{ch,b,r}$ the partial sum over $\{\theta\in Ch_{i,b}:\max(r_{ij},r_{ik})\le r\}$. The number of the cubes $Q$ with $F_{i,Q}\ne0$ is at most $\alpha^C$. We apply Proposition 7.2 with the exponent $c_{\rm cut}$ to the $F_{i,Q}$ and denote the functions $c_n$ there by $c_{i,Q}$. Put
$$G_i^r=\sum_Qc_{i,Q}F_{i,Q}+F_i^{st,1,r}+F_i^{st,2,r}\qquad(r\in b).$$

**Lemma 8.1.** There is a set $\mathcal E$ with $|\mathcal E|\le C\alpha^{-p-c_1}KE$ such that $|G_i^r(x)|\ge\frac12\alpha^{1-c_0}$ for $i\in\{1,3\}$ and *all* $r\in\mathcal S$, whenever $|F_i(x)|\ge\alpha^{1-c_0}$ and $x\notin\mathcal E$.

*Proof.* Let $\mathcal E$ be the set where for some $i,b$ one of the functions $|\sum_Q(1-c_{i,Q})F_{i,Q}|$, $|F_i^{Ps}|$, $|F_i^{Ti}|$, $\sup_{r\in b}|F_i^{ch,b,r}|$ is at least $\frac18\alpha^{1-c_0}$, where $F_i^{sd,b}=F_i^{Ps}+F_i^{Ti}$ according to the two sets. By Proposition 7.2(a), (2.3), Lemma 3.3 and Chebyshev's inequality the measure for one block is at most
$$CK\alpha^{-p}\Big[\alpha^{4c_0-c_{\rm cut}(4-p)}\log\alpha\,E+\alpha^{pc_0-\varepsilon_B(q-1)}\big(E(F_{i,Ps_{i,b}})+E(F_{i,Ch_{i,b}})\big)+\alpha^{pc_0-2(q-1)}E\Big].$$
Sum over the $C\alpha^{\varepsilon_B}\log\alpha$ blocks. As each $\theta$ lies in at most $C\log\alpha$ of the sets $Ps_{i,b}$ and in at most one $Ch_{i,b}$, the claim follows from (8.2). $\square$

## 9. The level estimate

**Theorem 9.1.** Let $c_1=c_0/3$ as in Section 8.1. There are $\alpha_0,C$, depending on $p$ only, such that for every special system with $m(F_i)\le1$ and all $\alpha\ge\alpha_0$
$$\big|\{x:|F_i(x)|\ge\alpha^{1-c_0},\ i=1,2,3\}\big|\le C\alpha^{-p-c_1}(K+1)E .$$

Let $\mathcal U$ be this set. $\hat F_i$ denotes the enriched wave with $w_0=C_ws^2$. The functions $\hat F_i^{st,\tau,r}$ etc. are the corresponding partial sums of $\hat F_i$.

### 9.1 The stopping time

Let $\mathcal N_0=\{\max_i\mathcal M|\hat F_i|^2\ge\alpha^{2+2c_0}\}$. By (2.3), $|\mathcal N_0|\le C\alpha^{-p-pc_0}KE$. The number $H$ of Section 3.1 is now fixed so that $H\ge20$ and $H-3\ge6(c_5+c_6)/c_5$.

Let $x\in\mathcal U\setminus\mathcal N_0$ and let $k_0\in\mathbf N$ with $\alpha^{c_0/2}\le2^{k_0}<2\alpha^{c_0/2}$, $t_0=4^{k_0}$. By Lemma 3.6(a), (3.1) and (H1),
$$c\alpha^{2-2c_0}\le J_1*|F_i|^2(x)\le C2^{3k_0}P_{t_0}|F_i|^2(x)+C2^{-(H-3)k_0}\mathcal M|F_i|^2(x),$$
and the last term is $\le C\alpha^{2+2c_0-17c_0/2}$. So $P_{t_0}|\hat F_i|^2(x)\ge P_{t_0}|F_i|^2(x)\ge\alpha^{2-4c_0}$ for $i=1,2,3$. In particular $t_0<\frac1{16}s^{-2}$ by Lemma 3.6(b). Let $t(x)$ be the first $t\in\{4t_0,16t_0,\dots\}$ with
$$\min_iP_t|\hat F_i|^2(x)<\alpha^{2-c_3}.\tag{9.1}$$
By Lemma 3.6(b), $t(x)\le\frac14s^{-2}$, so $r(x):=t(x)^{-1/2}\in\mathcal S$. By (H1) and the choice of $t(x)$ (and $4c_0<c_3$)
$$P_{t(x)}|\hat F_i|^2(x)\ge\tfrac18\alpha^{2-c_3}\qquad(i=1,2,3).\tag{9.2}$$

**Case I**: $r(x)\le r_0$ and there are $i\in\{1,3\}$ and $\tau\in\{1,2\}$ with $P_{t(x)}|\hat F_i^{st,\tau,r(x)}|^2(x)\ge\alpha^{2-c_5}$. **Case II**: all other $x\in\mathcal U\setminus\mathcal N_0$. Let $\mathcal U_I,\mathcal U_{II}$ be the corresponding sets.

### 9.2 Case I

Fix $i$ and $\tau$; let $e_j$ be the direction in which $F_i^{st,\tau,r}$ is light, and $k$ the third index. (So for $\tau=2$ the letters $j,k$ of Section 8.2 are exchanged.) Fix an $I$-block $I=\{r_-,\dots,r_+\}$ and consider the $x\in\mathcal U_I$ with these data and $r(x)\in I$. By (8.5) the set where
$\sup_{r\in I}\mathcal M|\hat F_i^{ch,\tau,r}|^2\ge c\alpha^{2-c_5}$ has measure at most $C\alpha^{-p+qc_5-\varepsilon_I(q-1)}KE(F_{i,Ch_{i,I}})$, and the sum over $I$ is admissible by (8.1). For the other $x$ the waves
$$F:=\hat F_i^{st,\tau,I},\qquad G:=\hat F_k$$
satisfy, by (9.2) and $c_3<c_5$, with $t=t(x)$,
$$P_t|F|^2(x)\ge c\alpha^{2-c_5},\qquad P_t|G|^2(x)\ge c\alpha^{2-c_5}.\tag{9.3}$$
$F$ is $(e_j,2\beta)$-light up to scale $r_+\le r_0$, and $m(F),m(G)\le2$.

Let $\mathsf w,\mathsf w'$ run over the dyadic label cubes of side $r_0$, let $F_{\mathsf w},G_{\mathsf w'}$ be the partial sums, and $m_{\mathsf w}=m(F_{\mathsf w})$, $m_{\mathsf w'}=m(G_{\mathsf w'})$. As $t^{-1/2}\le r_0$, Lemma 3.5 gives $P_t|F|^2\le C\sum_{\mathsf w}J_t*|F_{\mathsf w}|^2$, and similarly for $G$. We call $\mathsf w$ *good for $(x,t)$* if
$$J_t*|F_{\mathsf w}|^2(x)\ge c_7m_{\mathsf w}\alpha^{2-c_5},\qquad\mathcal M|F_{\mathsf w}|^2(x)\le m_{\mathsf w}\alpha^{2+c_6},\qquad m_{\mathsf w}\ge\alpha^{-4}.$$
The windows which violate the first condition contribute at most $2c_7\alpha^{2-c_5}$ to the sum. Those which violate the second one contribute at most
$$V_{ex}(x)=\sum_{\mathsf w}\mathcal M|F_{\mathsf w}|^2(x)\,1\{\mathcal M|F_{\mathsf w}|^2(x)>m_{\mathsf w}\alpha^{2+c_6}\},\qquad\int V_{ex}\le\sum_{\mathsf w}(m_{\mathsf w}\alpha^{2+c_6})^{1-q}CKm_{\mathsf w}^{q-1}E(F_{\mathsf w}),$$
so $|\{V_{ex}\ge c\alpha^{2-c_5}\}|\le C\alpha^{-2q+c_5-c_6(q-1)}KE$. The windows with $m_{\mathsf w}<\alpha^{-4}$ satisfying the second condition contribute at most $C\alpha^3\cdot\alpha^{-4}\alpha^{2+c_6}\le\alpha^{3/2}$, because there are at most $C\alpha^3$ windows. So outside of a set of measure $C\alpha^{-p+c_5-c_6(q-1)}KE$ (which is admissible after summation over the
$C\alpha^{\varepsilon_I}$ blocks, by (8.1)) the good windows contribute at least $c\alpha^{2-c_5}$, and by the second condition their masses add up to at least $c\alpha^{-c_5-c_6}$. The same holds for $G$. Consequently, up to admissible sets,
$$1_{\{x\in\mathcal U_I:\,r(x)\in I\}}\le C\alpha^{2(c_5+c_6)}\sum_{\mathsf w,\mathsf w'}m_{\mathsf w}m_{\mathsf w'}1_{\mathcal Y_{\mathsf w,\mathsf w'}},\tag{9.4}$$
where $\mathcal Y_{\mathsf w,\mathsf w'}$ is the set of the $x$ for which there is $t\ge r_+^{-2}$ such that $\mathsf w$ and $\mathsf w'$ are good for $(x,t)$ (with respect to $F$ and $G$).

Let $F'=m_{\mathsf w}^{-1/2}F_{\mathsf w}$, $G'=m_{\mathsf w'}^{-1/2}G_{\mathsf w'}$, waves of mass 1, and $x\in\mathcal Y_{\mathsf w,\mathsf w'}$. Let $k_1\in\mathbf N$ be minimal with $2^{(H-3)k_1}\ge C_{11}\alpha^{c_5+c_6}$. By (3.1) and (H1)
$$c_7\alpha^{2-c_5}\le J_t*|F'|^2(x)\le C8^{k_1}P_{4^{k_1}t}|F'|^2(x)+C2^{-(H-3)k_1}\alpha^{2+c_6},$$
so for large $C_{11}$, $P_{4^{k_1}t}|F'|^2(x)\ge c8^{-k_1}\alpha^{2-c_5}\ge c\alpha^{2-c_5-3(c_5+c_6)/(H-3)}\ge\alpha^{2-2c_5}=:\lambda$. The same holds for $G'$ with the same $k_1$. $F'$ is $(e_j,\beta')$-light up to scale $r_+$ with $\beta'=2\beta/m_{\mathsf w}\le2\alpha^{-c'-1}\le\alpha^{-c'}$. By Proposition 5.1
$$|\mathcal Y_{\mathsf w,\mathsf w'}|\le C\alpha^{-p-c_b}(K+1)\Big(\frac{E(F_{\mathsf w})}{m_{\mathsf w}}+\frac{E(G_{\mathsf w'})}{m_{\mathsf w'}}\Big).$$
Insert this into (9.4) and use $\sum m_{\mathsf w}\le2$, $\sum m_{\mathsf w'}\le2$. For each block we get $C\alpha^{-p-c_b+2(c_5+c_6)}(K+1)E$, and after summation over the blocks, (8.1) yields $|\mathcal U_I|\le C\alpha^{-p-c_1}(K+1)E$.

### 9.3 Case II

Only finitely many radii $t(x)^{1/2}$ occur, and they are powers of 2. Choosing disjoint balls greedily, from the largest radius to the smallest, we find $x_l\in\mathcal U_{II}$ such that with $t_l=t(x_l)$ the balls $B_l=B(x_l,\sqrt{t_l})$ are disjoint and $\mathcal U_{II}\subset\bigcup_l2B_l$. Let $r_l=t_l^{-1/2}\in\mathcal S$, and let $b=b(l)$ be the $B$-block of $r_l$, with the smallest scale $r_-=r_-(b)$ and the largest $r_+$.

*Choice of functions.* For $i\in\{1,3\}$ let $w_b=C_{12}r_-^2$ with $C_{12}\ge\max(8C_8,64C_w)$; as $r_-\ge s/8$, $w_b\ge C_ws^2$. The function $G_i^{r_l}$ of Section 8.4 belongs to Case 3 of Section 3.5 with $w_0=w_b$: the parts $F_i^{st,\tau,r_l}$ are as in Case 1, and the $c_{i,Q}F_{i,Q}$ as in Case 2, by Proposition 7.2(c) and $2\kappa\le\mu/8$. Let $V_{b,i}=\sum_Q|(c_{i,Q}F_{i,Q})^\wedge[w_b]|^2$. The labels on the spectrum of $c_{i,Q}F_{i,Q}$ have distance $\le\frac18r_-$ from
$\varkappa_Q\subset Q$, and $t_l^{-1/2}=r_l\le r_+$, the side of $Q$. So Lemma 3.5 and the definition of Case II give
$$P_{t_l}|\hat G_i^{r_l}[w_b]|^2(x_l)\le C\big(J_{t_l}*V_{b,i}(x_l)+\alpha^{2-c_5}\big),\qquad\int V_{b,i}\le C\alpha^{-(1-c_{\rm cut})(p-2)}KE ,\tag{9.5}$$
the last inequality by Proposition 7.2(b). Now define $K_{i}=K_{i,l}$ by
$$K_2^{-1}=\alpha^{-2}P_{t_l}|\hat F_2|^2(x_l),\qquad K_i^{-1}=\alpha^{-2}\min\Big(P_{t_l}|\hat F_i|^2(x_l),\ J_{t_l}*V_{b,i}(x_l)+\alpha^{2-c_5}\Big)\quad(i=1,3).$$
Let $\tilde G_2=F_2$, and for $i\in\{1,3\}$ let $\tilde G_i=F_i$ or $\tilde G_i=G_i^{r_l}$, according to which of the two terms in the minimum is smaller. We apply Lemma 6.1 to $\tilde G_1,\tilde G_2,\tilde G_3$ with $t=t_l$, $x=x_l$; the condition holds because $w_b^2t_l=C_{12}^2r_-^4r_l^{-2}\le C$ and $s^4t_l\le1$. By Lemma 8.1, $|\tilde G_i|\ge\frac12\alpha^{1-c_0}$ on $\mathcal U\setminus\mathcal E$, so
$$\frac{|2B_l\cap\mathcal U\setminus\mathcal E|}{|B_l|}\,\alpha^{6a'(1-c_0)}\le CP_{t_l}\Big(\prod_i|\tilde G_i|^{2a'}\Big)(x_l)\le C\prod_i\big(\alpha^2K_i^{-1}\big)^{a'},$$
$$|2B_l\cap\mathcal U\setminus\mathcal E|\le C\alpha^{3c_0}(K_1K_2K_3)^{-a'}|B_l|.\tag{9.6}$$

*Size of the $K_i$.* As $x_l\notin\mathcal N_0$, $K_i\ge c\alpha^{-2c_0}$ for $i=1,2,3$. By (9.2), $K_2\le8\alpha^{c_3}$ and $K_1,K_3\le\alpha^{c_5}$. By (9.1), $K_i>\alpha^{c_3}$ for at least one $i$. So there are at most $C\log^3\alpha$ dyadic classes for $(K_1,K_2,K_3)$. We subdivide each class according to the validity of the inequalities $K_2\ge\alpha^{c_4}$, $K_1<\frac12\alpha^{c_5}$, $K_3<\frac12\alpha^{c_5}$, $K_1>\alpha^{c_3}$, $K_3>\alpha^{c_3}$, $K_1\le K_3$, and consider the $l$ in one class. For these

* (C1) $\sum|B_l|\le C\alpha^{-p+qc_3}KE$;
* (C2) $\sum|B_l|\le CK_2^q\alpha^{-p}KE$;
* (C3) $\sum|B_l|\le CK_i\alpha^{-p+c_{\rm cut}(p-2)+2\varepsilon_B}KE$ if $i\in\{1,3\}$ and $K_i<\frac12\alpha^{c_5}$ in this class.

(C1) and (C2): by (H2), $\mathcal M|\hat F_2|^2\ge cP_{t_l}|\hat F_2|^2(x_l)$ on $B_l$; use (9.2) resp. the definition of $K_2$, and $\int(\mathcal M|\hat F_2|^2)^q\le CKE$. (C3): $K_i^{-1}>2\alpha^{-c_5}$ implies $J_{t_l}*V_{b,i}(x_l)\ge\frac12\alpha^2K_i^{-1}$, hence $\mathcal MV_{b,i}\ge c\alpha^2K_i^{-1}$ on $B_l$. For each block $b$ the weak type
$(1,1)$ inequality and (9.5) bound the sum over the $l$ with $b(l)=b$ by $CK_i\alpha^{-2-(1-c_{\rm cut})(p-2)}KE=CK_i\alpha^{-p+c_{\rm cut}(p-2)}KE$. There are at most $C\alpha^{\varepsilon_B}\log\alpha$ blocks.

*Conclusion.* Let $S_{cl}$ be the sum of $\alpha^{3c_0}(K_1K_2K_3)^{-a'}|B_l|$ over one class.

(A1) $K_2\ge\alpha^{c_4}$ and $\min(K_1,K_3)<\frac12\alpha^{c_5}$. Let $K_i$, $i\in\{1,3\}$, be the smaller one of $K_1,K_3$. By (C3) and $(K_1K_3)^{-a'}K_i\le K_i^{1-2a'}\le\alpha^{c_5(1-2a')}$,
$$S_{cl}\le C\alpha^{-p+3c_0+c_5(1-2a')-a'c_4+c_{\rm cut}(p-2)+2\varepsilon_B}KE .$$
(A2) $K_2\ge\alpha^{c_4}$ and $K_1,K_3\ge\frac12\alpha^{c_5}$. By (C1), $S_{cl}\le C\alpha^{-p+3c_0-2a'c_5+qc_3}KE$.

(B) $K_2<\alpha^{c_4}$. Then one of $K_1,K_3$ is $>\alpha^{c_3}$, and by (C2), $S_{cl}\le C\alpha^{-p+3c_0-a'c_3+2a'c_0+qc_4}KE$.

By (8.3) each of the exponents is $\le-p-2c_1$. With (9.6) and Lemma 8.1, $|\mathcal U_{II}|\le|\mathcal E|+\sum_l|2B_l\cap\mathcal U\setminus\mathcal E|\le C\alpha^{-p-c_1}KE$. Together with $\mathcal N_0$ and Case I this proves Theorem 9.1. $\square$

## 10. Conclusion

*Proof of Theorem 2.5.* Let $F_1,F_2,F_3$ be a special system with $m(F_i)\le1$, $E=\sum E(F_i)$. Let $a_+(x)=\max_i|F_i(x)|$, $a_-(x)=\min_i|F_i(x)|$ and let $A_0'\ge\alpha_0$ be a parameter.

* Where $a_+\le A_0'$: $\prod|F_i|^{p/3}\le a_+^p\le A_0'^{\,p-2}\sum|F_i|^2$. The integral is at most $A_0'^{\,p-2}E$.
* Where $a_+>A_0'$ and $a_-\le a_+^{1-c_0}$: $\prod|F_i|^{p/3}\le a_-^{p/3}a_+^{2p/3}\le a_+^{p-pc_0/3}\le A_0'^{-pc_0/3}\sum|F_i|^p$. By (2.3) the integral is at most $A_0'^{-pc_0/3}KE$.
* Where $a_+>A_0'$ and $a_->a_+^{1-c_0}$: let $\alpha=2^\nu A_0'$, $\nu=0,1,\dots$ with $\alpha<a_+\le2\alpha$. Then $x$ is in the set of Theorem 9.1, and the integral is at most $\sum_\alpha(2\alpha)^pC\alpha^{-p-c_1}(K+1)E\le CA_0'^{-c_1}(K+1)E$.

So $M^\sharp\le A_0'^{\,p-2}+C A_0'^{-c_1}+CA_0'^{-c_1}K$ (as $c_1\le pc_0/3$), and given $\tau$ we choose $A_0'$ so large that the last coefficient is $\le\tau$. $\square$

With Proposition 2.4 and Lemma 2.1 this proves Theorem 1.

## 11. What this does and does not settle

**Settled, if the proof is correct.** For $n=3$ the $\ell^2$ decoupling inequality (3) of Bourgain and Demeter (arXiv:1403.5335v3) for the paraboloid holds without the factor $\delta^{-\varepsilon}$ for every $2\le p<4=\frac{2(n+1)}{n-1}$. This is the full open range below the critical exponent in $\mathbf R^3$. The
theorem holds for all $\rho$-separated sets of caps and for functions with values in a Hilbert space (the constant $K(\rho)$ is defined for these).

**Not settled.**

* *The critical exponent and beyond.* At $p=4$ a constant is false; by Lai and Xu (arXiv:2612.26385v1, Theorem 1.1) the sharp loss is of order $(1+\log\delta^{-1})^{1/4}$. Nothing is said here about $p>4$.
* *The size of the constant.* $C(p,L,A_0)$ is not explicit (Lemma B.4 is proved by compactness), and the proof gives no information on its growth as $p\to4$. It must tend to infinity.
* *Dimensions $n\ge4$.* The proof does not cover them. In the recursion for general $n$ (note, Proposition 2.4) rank $r$ is reduced to rank $r+1$ under the condition $(r-1)\frac pr<2$. For $r=n-1$ this is $p<\frac{2(n-1)}{n-2}$, and for $n\ge4$ this number is smaller than the critical exponent $\frac{2(n+1)}{n-1}$. For $n=3$ it is equal to 4, which is
  the reason why the ranks 1 and 2 cause no difficulty here. For $n\ge4$ even a complete analogue of Theorem 2.5 would therefore give at most the range $p<\frac{2(n-1)}{n-2}$.
* *Other surfaces.* The exact quadratic identities (2.2) are used everywhere. Perturbations of the paraboloid, or hyperbolic paraboloids, are not treated.

**Dependence on other work.** The proof is self-contained apart from standard facts (Hausdorff-Young and Plancherel, Vitali's covering lemma, maximal theorems, interpolation, interior estimates for the heat equation). In particular the note and the paper of Lai and Xu are not used as black boxes: Appendix B contains the ranks 1 and 2 of the recursion for $n=3$, and
Appendix A the $L^4$ theorem. Both appendices follow the sources closely.

### What is new and what is due to others

*Due to others.* The restricted inequality with masses and energies, the reduction Lemma 2.1, the recursion over the rank and all of Appendix B: the project's note, which adapts Z. Wang, *Hexagon* 2612.09439v2, and Kailong Yang, arXiv:2612.31158v1 (these treat the tori), with the corrections of the referee report `AUDIT_OF_NOTE.md`. The $L^4$ theorem of Appendix A and its
proof by a maximum principle on the simplex: Lai and Xu, arXiv:2612.26385v1. The idea that below the critical exponent one may stop at each point at a scale where the averages of the square function drop, remove the pieces which are too large there ("pruning"), and use the critical estimate only for the rest: Guth, Maldague and Wang; in the loss-free setting X. Du,
arXiv:2612.14426v1, for the parabola. All December 2026 sources are preprints without peer review.

*New here, as far as I know.* (i) Theorem 2.5, the top rank inequality for $n=3$ in the whole range $p<4$; the note had it for $p<3+\varepsilon$. (ii) The observation that the systems of rank 3 produced by the recursion are degenerate in a useful way: the labels of each family lie in a plane, and for two of the three families they are determined by the two other coordinates
(Definition 2.3, Lemma 2.6). (iii) The estimate for light waves with a power gain (Lemma 4.1). (iv) The estimate for two waves with labels in small cubes (Proposition 5.1), with the anisotropic heat flow and the hitting lemma, Lemma 3.2. (v) The classification of the caps by heavy slabs, and the two kinds of blocks of scales, which avoid any sum over all scales (Section 8). (vi) The pointwise
trilinear inequality at one scale, Lemma 6.1, applied to pruned functions (Section 9.3).

### Why no scale is lost

For the reader who looks for the hidden logarithm: scales are summed only (a) in Lemma 4.1 and in Appendix B, where the tree lemma (Lemma 4.2) makes the sums over all scales convergent by mass and energy; (b) in the integrals $\int\int(\dots)dx\,dt$ in Lemma 3.1, 5.3, which are bounded by $\int S_0^q$; (c) over at most $C\alpha^{\varepsilon_I}$ or $C\alpha^{\varepsilon_B}\log\alpha$
blocks of scales in Sections 8 and 9, where the number of blocks is controlled by the mass, not by the number of scales, and is compensated by a power of the level $\alpha$; and (d) over dyadic levels $\alpha$, where Theorem 9.1 gives $\alpha^{-c_1}$. The stopping time $t(x)$ in Section 9.1 depends on the point; the sum over its values is controlled by disjoint balls.

## Appendix A. Proof of Theorem 7.1

The theorem and the idea of its proof are due to Lai and Xu (arXiv:2612.26385v1, Theorem 1.2 and Sections 2-4; read in the TeX source of 16 December 2026). They work with finite Gram matrices; the version below uses the integrals directly. $C$ denotes absolute constants in this appendix, $A,M$ stand for $A_1,M_1$.

For $b\in\mathbf R^2$ let $\mathcal C(b)=\{(\xi,\eta):|\xi-b|\le\frac A2,\ |\eta-|\xi|^2|\le\frac A2\}$.

**A.1 Reductions.** *Hilbert space values.* Let $\mathcal H$ be finite-dimensional (the general case follows by projecting to finitely many coordinates and passing to the limit) with orthonormal basis $(e_m)$, and let $\gamma_m$ be independent complex Gaussian variables with $\mathbf E|\gamma_m|^2=1$. For $v\in\mathcal H$, $\mathbf E|\sum\gamma_m\langle v,e_m\rangle|^4=2|v|^4$. Let
$g_\iota^\gamma=\sum_m\gamma_m\langle g_\iota,e_m\rangle$. If the theorem holds for scalar functions, then
$$2\Big\|\sum_\iota g_\iota\Big\|_4^4=\mathbf E\Big\|\sum_\iota g_\iota^\gamma\Big\|_4^4\le C_*\,\mathbf E\Big(\sum_\iota\|g_\iota^\gamma\|_4^2\Big)^2\le C_*\Big(\sum_\iota\big(\mathbf E\|g_\iota^\gamma\|_4^4\big)^{1/2}\Big)^2=2C_*\Big(\sum_\iota\|g_\iota\|_4^2\Big)^2$$
by Minkowski's inequality in $L^2(d\mathbf P)$. *Schwartz functions.* A scalar $g_\iota\in L^4$ with bounded spectrum is bounded with all derivatives. Multiply all $g_\iota$ with $\eta(x/n)$, where $\hat\eta\in C_c^\infty$, $\eta(0)=1=\|\eta\|_\infty$. The products are Schwartz functions, converge in $L^4$, have no larger norms, and for large $n$ their spectra lie in the sets $\mathcal C(b_\iota)$ with
$2A$ in place of $A$; discs of radius $128A$ contain at most $CM$ of the points. So let the $g_\iota$ be scalar Schwartz functions, and $g_\iota\ne0$.

From now on the letters $A,M$ stand for $2A_1$ and $CM_1$.

**A.2 A functional on the simplex.** Let $I=\{1,\dots,N\}$. By homogeneity, and writing $g_\iota$ as $\sqrt{q_\iota}$ times a function of norm 1, $q_\iota=\|g_\iota\|_4^2$, we may assume that $\sum_\iota\|g_\iota\|_4^2=1$, and we have to show the following for functions with $\|g_\iota\|_4=1$ (these are now called $g_\iota$):
$F(q)\le CA^3M^2(1+\log N)$ for all $q$ in the simplex $\Delta=\{q_\iota\ge0,\sum q_\iota=1\}$, where
$$F(q)=\Big\|\sum_\iota\sqrt{q_\iota}\,g_\iota\Big\|_4^4=\sum_{i,j,k,l}w_{ijkl}G_{ijkl},\qquad w_{ijkl}=\sqrt{q_iq_jq_kq_l},\quad G_{ijkl}=\operatorname{Re}\int g_i\bar g_j\bar g_kg_l\,dx .$$
For $q\in\Delta$ let $x_i=b_i-\sum_jq_jb_j\in\mathbf R^2$, $V(q)=\sum q_i|x_i|^2$, $\mathsf H(q)=-\sum q_i\log q_i\in[0,\log N]$. For a function $\Phi$ on $\Delta$ let
$$\mathsf D\Phi(q)=\sum_{\nu=1,2}\frac{d^2}{ds^2}\Big|_{s=0}\Phi\big((q_i(1+sx_{i,\nu}))_i\big),\qquad x_i=(x_{i,1},x_{i,2}).$$
The curves stay in $\Delta$ for small $|s|$, because $\sum q_ix_i=0$, and coordinates $q_i=0$ remain $0$, so $F$ and $\mathsf H$ are smooth along them. One computes $\mathsf D\mathsf H=-V$.

**Lemma A.1.** If $F\le U_0(1+V)$ and $\mathsf DF\ge-U_0(1+V)$ on $\Delta$ with a constant $U_0$, then $F\le2U_0(1+\mathsf H)\leq 2U_0(1+\log N)$.

*Proof.* Let $q$ be a maximum point of $\Phi=F-2U_0\mathsf H$ on $\Delta$. Then $0\ge\mathsf D\Phi=\mathsf DF+2U_0V\ge U_0(V-1)$, so $V\le1$ and $\Phi(q)\le F(q)\le2U_0$. $\square$

We verify the two hypotheses with $U_0=CA^3M^2$.

**A.3 The second derivative.** With $w=w_{ijkl}$,
$$\mathsf Dw=w\Big[\tfrac14|x_i+x_j+x_k+x_l|^2-\tfrac12(|x_i|^2+|x_j|^2+|x_k|^2+|x_l|^2)\Big]=w\Big[x_i\cdot x_l+x_j\cdot x_k-\tfrac14|b_i-b_j-b_k+b_l|^2\Big].$$
Let $u_{ij}=(g_i\bar g_j)^\wedge$. By Plancherel's theorem
$$G_{ijkl}=\operatorname{Re}\int u_{ij}\bar u_{kl}\,dz=\operatorname{Re}\int u_{ik}\bar u_{jl}\,dz,\qquad\int|u_{ij}u_{kl}|\,dz\le\|g_ig_j\|_2\|g_kg_l\|_2\le1,\tag{A.1}$$
and $G_{ijkl}=G_{jilk}$ (complex conjugation). Therefore
$$\mathsf DF=2\sum wG_{ijkl}\,x_i\cdot x_l-\tfrac14\sum wG_{ijkl}|b_i-b_j-b_k+b_l|^2 .$$
Let $h=h(z)\in\mathbf R^2$ be the horizontal part of $z=(h,\cdot)\in\mathbf R^3$. For $h\ne0$ let $n_h$ be a unit vector orthogonal to $h$, and $S_h=1-2n_hn_h^T$, the reflection which fixes $h$ (for $h=0$ take $n_h=(0,1)$). Then $x_i\cdot x_l=x_i\cdot S_hx_l+2(n_h\cdot x_i)(n_h\cdot x_l)$. Insert this into the first sum, once with each of the two
representations in (A.1). (The second one arises from the first by exchanging the names $j,k$.) With
$$T_{ijkl}=\operatorname{Re}\int u_{ij}\bar u_{kl}\;x_i\cdot S_{h(z)}x_l\,dz,\quad\mathcal U(z)=\sum_{i,j}\sqrt{q_iq_j}\,(n_h\cdot x_i)u_{ij}(z),\quad\mathcal W(z)=\sum_{i,j}\sqrt{q_iq_j}\,(n_h\cdot x_j)u_{ij}(z)$$
we get
$$2\sum wG_{ijkl}x_i\cdot x_l=\sum w\,(T_{ijkl}+T_{ikjl})+4\operatorname{Re}\int\mathcal U\bar{\mathcal W}\,dz,\qquad4\operatorname{Re}\,\mathcal U\bar{\mathcal W}=|\mathcal U+\mathcal W|^2-|\mathcal U-\mathcal W|^2 .\tag{A.2}$$

**A.4 Geometry.** Let $\mathcal G$ be the set of the $(i,j,k,l)$ for which there are $\zeta_a=(\xi_a,\eta_a)\in\mathcal C(b_a)$, $a=i,j,k,l$, with $\zeta_i-\zeta_j-\zeta_k+\zeta_l=0$. It is invariant under $j\leftrightarrow k$ and under $(i,j)\leftrightarrow(k,l)$. For such points put $h=\xi_i-\xi_j=\xi_k-\xi_l$, $v=\xi_i-\xi_k=\xi_j-\xi_l$. The last coordinates give
$|\,|\xi_i|^2-|\xi_j|^2-|\xi_k|^2+|\xi_l|^2|\le2A$, and the left side is $2|h\cdot v|$. So with
$$d=b_i-b_j,\quad d'=b_k-b_l,\quad e=b_i-b_k,\quad e'=b_j-b_l$$
$$|h-d|,\ |h-d'|,\ |v-e|,\ |v-e'|\le A,\qquad|h\cdot v|\le A,\qquad|d-d'|=|e-e'|\le2A.\tag{A.3}$$
If $z\in\operatorname{supp}u_{ij}\cap\operatorname{supp}u_{kl}$, then $z=\zeta_i-\zeta_j=\zeta_k-\zeta_l$ with such points, and $h(z)=h$; if $z\in\operatorname{supp}u_{ik}\cap\operatorname{supp}u_{jl}$, then $h(z)=v$ for such points. So for $(i,j,k,l)\notin\mathcal G$ the numbers $G_{ijkl},T_{ijkl},T_{ikjl}$ vanish.

*The last term of (A.2).* $\mathcal U-\mathcal W=\sum\sqrt{q_iq_j}\,(n_h\cdot d)\,u_{ij}$ and $|n_h\cdot d|=|n_h\cdot(d-h)|\le A$ on $\operatorname{supp}u_{ij}$. Hence $\int|\mathcal U-\mathcal W|^2=\sum w\operatorname{Re}\int u_{ij}\bar u_{kl}(n_h\cdot d)(n_h\cdot d')\le A^2\sum_{\mathcal G}w$. Also $\frac14|d-d'|^2\le A^2$ on $\mathcal G$. So
$$\mathsf DF\ge-\sum_{\mathcal G}w\,|T_{ijkl}+T_{ikjl}|-2A^2\sum_{\mathcal G}w,\qquad F\le\sum_{\mathcal G}w.\tag{A.4}$$

**Lemma A.2.** Let $(i,j,k,l)\in\mathcal G$ and $\max(|d|,|d'|)\ge\max(|e|,|e'|)=:r$, $D=|d|$. Then
$$|T_{ijkl}+T_{ikjl}|\le CA\Big(1_{\{r\le4A\}}+\frac1{1+D}\Big)|x_i||x_l| .$$

*Proof.* By (A.1), $|T_{ijkl}|,|T_{ikjl}|\le|x_i||x_l|$, which settles the case $r\le4A$. Let $r>4A$. Then $\max(|d|,|d'|)>4A$, so $D>2A$, and all the vectors $h$, $v$ in (A.3) satisfy $|h|\ge D-A\ge D/2$, $|v|\ge r-A\ge3A$. For non-zero $h,h',v\in\mathbf R^2$
$$\|S_h-S_{h'}\|\le\frac{2|h-h'|}{|h'|},\qquad\|S_h+S_v\|=\frac{2|h\cdot v|}{|h||v|}.\tag{A.5}$$
(Let $\phi$ be the angle between the two vectors. $S_h$ is the reflection in the line $\mathbf Rh$; $S_h-S_{h'}$ has norm $2|\sin\phi|$, and the distance of $h'$ to $\mathbf Rh$ is $|h'||\sin\phi|\le|h-h'|$. $S_h+S_v$ has norm $2|\cos\phi|$.) Since the two integrals in (A.1) are equal,
$$T_{ijkl}+T_{ikjl}=\operatorname{Re}\int u_{ij}\bar u_{kl}\,x_i\cdot(S_{h(z)}-S_d)x_l\,dz+\operatorname{Re}\int u_{ik}\bar u_{jl}\,x_i\cdot(S_{h(z)}+S_d)x_l\,dz .$$
In the first integral $|h(z)-d|\le A$, so $\|S_{h(z)}-S_d\|\le2A/D$. In the second one $h(z)=v$, where $v$ belongs to a quadruple of points with the vector $h$ as in (A.3), and $\|S_v+S_d\|\le\|S_v+S_h\|+\|S_h-S_d\|\le\frac{2A}{|h||v|}+\frac{2A}D\le\frac{CA}D$. $\square$

**A.5 Counting.** For fixed $i,j$, with $D=|b_i-b_j|$, let $\mathcal G_{ij}$ be the set of the $(k,l)$ with $(i,j,k,l)\in\mathcal G$ and $\max(|d|,|d'|)\ge\max(|e|,|e'|)$. Then
$$\#\mathcal G_{ij}\le CM^2(1+D),\qquad\sum_{(k,l)\in\mathcal G_{ij}}\Big(1_{\{r\le4A\}}+\frac1{1+D}\Big)\le CM^2 .\tag{A.6}$$
Given $k$, $b_l$ lies in the disc of radius $2A$ around $b_k-d$, so there are at most $M$ possible $l$. We have $|e|\le D+2A$. If $D\le10A$, $b_k$ is in a disc of radius $12A$ around $b_i$ and there are at most $M$ possible $k$. If $D>10A$, then by (A.3) $|d\cdot e|\le|h\cdot v|+|d-h||e|+|h||e-v|\le A(1+|e|+D+A)\le CAD$, so $e$ lies in a rectangle with sides $CA$
and $CD$, which is covered by $CD/A$ discs of radius $64A$. This gives the first bound, and the second one follows, because for $r\le4A$ there are at most $M$ possible $k$.

By the symmetry $j\leftrightarrow k$ (which exchanges $d,d'$ and $e,e'$) the sums in (A.4) are at most twice the sums over $(i,j,k,l)$ with $(k,l)\in\mathcal G_{ij}$. By $2\sqrt{q_iq_jq_kq_l}\le q_iq_j+q_kq_l$, the symmetry $(i,j)\leftrightarrow(k,l)$ (which changes $D=|d|$ into $|d'|$; since $|d-d'|\leq 2A$ this changes $1+D$ at most by a factor $3A$) and (A.6)
$$\sum_{\mathcal G}w\le CM^2A\sum_{i,j}q_iq_j(1+|b_i-b_j|)\le CM^2A\Big(2+\sum_{i,j}q_iq_j|b_i-b_j|^2\Big)=CM^2A(2+2V).$$
In the same way, with $2\sqrt{q_iq_jq_kq_l}|x_i||x_l|\le q_iq_j|x_i|^2+q_kq_l|x_l|^2$, Lemma A.2 and (A.6),
$$\sum_{\mathcal G}w|T_{ijkl}+T_{ikjl}|\le CA^2M^2\sum_{i,j}q_iq_j(|x_i|^2+|x_j|^2)=2CA^2M^2V .$$
So $F\le CA^3M^2(1+V)$ and $\mathsf DF\ge-CA^3M^2(1+V)$, and Lemma A.1 gives Theorem 7.1 with the constant $CA^3M^2$. $\square$

## Appendix B. Ranks one and two: proof of Proposition 2.4

This appendix is the recursion of the note (its Sections 3-7) for $n=3$ and the ranks 1 and 2, with the corrections of the audit, and with the additional information on the matrices which we need. The method (energy inequality, detection, mass layers, raising the rank) is due to Z. Wang (Hexagon 2612.09439v2)
and Kailong Yang (arXiv:2612.31158v1), the adaptation to $\mathbf R^n$, with sup-norm masses, to the note. In this appendix $C,c>0$ denote constants which depend on $p$ only, unless something else is said; in particular they do not depend on the tolerances $\kappa_r,\varepsilon_r,\lambda_r$, which are chosen at the end in terms of such constants.

### B.1 Systems of rank one and two

Let $r\in\{1,2\}$. A *system of rank $r$* with tolerances $(\kappa_r,\varepsilon_r,\lambda_r)$ consists of waves $F_1,\dots,F_r$, $F_i$ of index $i$ and with $C_i=1$, with common $\Theta$, $s\le\kappa_r$ and $B$, which satisfy (W1), (W2) with these tolerances and (S2) (for $i\le r$, with common $D_0$ and $T$) with a real $3\times2$ matrix $\mathcal L$ such that $B=\mathcal L\mathcal L^T$, and

* for $r=1$: the rows of $\mathcal L$ are $0,(1,0),(0,1)$, so $B=\operatorname{diag}(0,1,1)$, and the first component of $g_{*1}$ is 0 (so the first component of $g^\omega(z)$ and of all labels is 0);
* for $r=2$: the rows of $\mathcal L$ are $-b^{1/2}\hat e,\ b^{1/2}\hat e,\ \hat e^\perp$, where $\hat e\in\mathbf R^2$ is a unit vector, $\hat e^\perp$ a unit vector orthogonal to $\hat e$, and $b_1\le b\le b_2$. So $B=\begin{pmatrix}b&-b&0\\-b&b&0\\0&0&1\end{pmatrix}$.

$M_r$ is the supremum of $\int\prod_{i\le r}|F_i|^{p/r}dx\big/\sum_{i\le r}E(F_i)$ over these systems with $m(F_i)\le1$. We write $V=\operatorname{span}(e_2,e_3)$ for $r=1$, $V=\operatorname{span}(e_3)$ for $r=2$, and $D_V$ for the $V$-part of a vector. On $V$ the form $B$ is the identity. By Hölder's inequality and (2.3) $M_r\le K<\infty$.

**Lemma B.1.** There is $C_0$, depending on $p$ only, such that $K\le C_0M_1$ if $\Lambda\ge\Lambda_0(L,A_0,\kappa_1,\varepsilon_1,\lambda_1)$ and $\Lambda\rho\le1$.

*Proof.* Let $F=\sum f_c$ be as in (2.1). Let $A=A(L,A_0,\kappa_1)$ be large, $z=(-\eta/A^2,\xi/A)$, $C_1=1$, $\gamma=0$, $c=0$. Then $w(z)=(|\xi|^2-\eta)/A^2$, $g(z)=(0,\xi/A)$, so (S2) holds with $D_0=A$, $g_{*1}=0$. Let $s=\Lambda\rho/(2A)$ and $g_c=(0,c/A)$. If $\Lambda$ is large, $|w|\le A_0\rho^2/A^2\le\varepsilon_1s^2$, $|g-g_c|\le L\rho/A\le\lambda_1s$ and
$|z-z'|\ge(|c-c'|-2L\rho)/A\ge s|c-c'|/(\Lambda\rho)$. In the coordinates $u=(\xi-c)/\rho$, $\tau_0=(\eta-|c|^2-2c\cdot(\xi-c))/\rho^2$ we have $w/(\varepsilon_1s^2)=4(|u|^2-\tau_0)/(\varepsilon_1\Lambda^2)$, and the cap is contained in the box $|u|\le L$, $|\tau_0|\le L^2+A_0$. Take a smooth cutoff which is 1 on this box and is a fixed function of $u/L$ and
$\tau_0/(L^2+A_0)$. If $\Lambda^2\ge4(L^2+A_0)/\varepsilon_1$, then the symbol $e(vw/(\varepsilon_1s^2))$ times this cutoff, as a function of $u/L$ and $\tau_0/(L^2+A_0)$, has derivatives of order $\le4$ bounded by $C(1+|v|)^4$. So its kernel has $L^1$ norm $\le C(1+|v|)^4$ with an absolute constant, and $\|f_c\|_*\le C\|f_c\|_\infty$. $\square$

**Proposition B.2.** The constants $C_\tau$ depend on $\tau$, $p$ and on all the parameters named.

(a) There is $c(p)>0$ with the following property. Let $b_2\in(0,1]$ and $b_1=c(p)b_2$. For all $\kappa_2,\varepsilon_2,\lambda_2\in(0,1]$ there are $\kappa_1,\varepsilon_1,\lambda_1$ such that $M_1\le C_\tau+\tau K+C_\tau M_2$ for all $\tau\in(0,1]$, where $M_2$ belongs to $(\kappa_2,\varepsilon_2,\lambda_2,b_1,b_2)$.

(b) There is $b_2^0>0$ depending on $p$ only, for $b_1\le b_2\le b_2^0$ there is $b_*$ depending on $p,b_1$, and for $\kappa\in(0,1]$ there is $\sigma=\sigma(p,b_1,\kappa)$, such that for all $\varepsilon,\lambda\in(0,1]$ there are $\kappa_2,\varepsilon_2,\lambda_2$ with $M_2\le C_\tau+\tau K+C_\tau M^\sharp$ for all $\tau\in(0,1]$, where $M^\sharp$ belongs to
$(\kappa,\varepsilon,\lambda,b_*,\sigma)$.

*Proof of Proposition 2.4.* Fix $b_2=b_2^0$ and $b_1=c(p)b_2$; this gives $b_*$. Given $\kappa,\varepsilon,\lambda$, take the tolerances of rank 2 from (b), those of rank 1 from (a), and $\Lambda_0$ from Lemma B.1. Combine the three inequalities with suitable values of $\tau$. $\square$

In B.2-B.6 we fix $r\in\{1,2\}$ and a system of rank $r$ with $m(F_i)\le1$, $E=\sum E(F_i)$, $a=q/r$. Since $q<2$,
$$(r-1)a<1.\tag{B.1}$$

### B.2 The energy inequality

Let $\mu\in(0,1)$ be small, depending on $p$, and $\kappa_r\le c_1\mu$ with $c_1$ from Section 4.1. Let $U_i=U(F_i;0,\mu)$ be the enriched waves of Section 4.1, $u_i=|U_i|^2$. So $|F_i|^2\le Cu_i$, $m(U_i)\le C$, $E(U_i)\le CE(F_i)$, and by (4.2)
$$\partial_iu_i=\mu\sum_\ell\partial_\ell H_{i\ell}+s^2J_i,\qquad|H_{i\ell}|\le2u_i,\ |J_i|\le Cu_i.\tag{B.2}$$
Let $f_i=P_tu_i>0$, $h_{i\ell}=P_tH_{i\ell}$, $\Phi=\prod_if_i^a$, $S=\sum_if_i$, $D=\big(t\sum_i|\nabla\log f_i|^2\big)^{1/2}$ and $\mathcal E=\int_0^\infty\int\Phi D^2dx\frac{dt}t$. Lemma 3.1 holds for $r$ functions instead of two. For $0<\gamma<\min(a,1)$, $\Phi\le S^q(f_i/S)^\gamma$ for each $i$, so $\mathcal E\le CKE<\infty$. More precisely, if $f_l<\nu S$ for some $l$, then $\Phi\le\nu^{a-\gamma}S^q(f_i/S)^\gamma$ for *each* $i$
(for $i=l$ from $\Phi\le S^q(f_l/S)^a$, for $i\ne l$ from $\Phi\le S^q(f_l/S)^a(f_i/S)^a$), and so
$$\iint_{\{\min_lf_l<\nu S\}}\Phi D^2dx\frac{dt}t\le C\nu^{a-\gamma}KE.\tag{B.3}$$
Let $0<\vartheta\le1$, $t_*=\vartheta s^{-2}$. As in Lemma 3.6(b), whose proof uses only (W3), $\|S(t_*)\|_\infty\le C_\vartheta$. So $\int S(t_*)^q\le C_\vartheta E$, and by Lemma 3.1 with $t_*$ as initial time the part $t\ge t_*$ of $\mathcal E$ is $\le C_\vartheta E$.

**Lemma B.3.** If $\mu$ is small, there are $c_1',c_2>0$ and $C$, depending on $p$ only, such that
$$\int\Phi(0)dx+c_2\mathcal E\le C_\vartheta E+C\vartheta KE+C\sum_{e_j\in V}\iint_{\mathcal B_j,\,t\le t_*}\Phi D^2dx\frac{dt}t,\qquad\mathcal B_j=\{\sqrt t\,|\partial_j\log f_i|\ge c_1'D\ \text{for all }i\le r\}.$$

*Proof.* Let $\varphi_{i\ell}=h_{i\ell}/f_i$ and $\Psi=\Phi(1-\eta\sum\varphi_{i\ell}^2)\in[\frac12\Phi,\Phi]$. With $X_i=\nabla\log f_i$ and $Q(\xi)=a\sum\xi_i^2-a^2(\sum\xi_i)^2$ we get as in the proof of Lemma 6.1
$$(\partial_t-\Delta)\Psi\ge\Phi\Big[\Big(1-\eta\sum\varphi_{i\ell}^2\Big)\sum_{m=1}^3Q(X_{1m},..,X_{rm})+\eta\sum|\nabla\varphi_{i\ell}|^2-C\eta\sum|X_i|^2\Big].$$
By (B.1) and the Cauchy-Schwarz inequality, $Q(\xi)\ge c\sum\xi_i^2-C\xi_{i_0}^2$ for each $i_0$. For $m\le r$ take $i_0=m$; by (B.2) $X_{mm}^2\le C\mu^2(\sum_\ell|\nabla\varphi_{m\ell}|^2+|X_m|^2)+Cs^4$. For $m>r$: if $\sqrt t|X_{i_0m}|<c_1'D$ for some $i_0$, use this $i_0$; the error is $\le Cc_1'^2\sum|X_i|^2$. Otherwise the point is in $\mathcal B_m$. Choosing $\eta$, then $\mu$
and $c_1'$ small, we get $(\partial_t-\Delta)\Psi\ge\Phi\big[c_2D^2/t-Cs^4-C\sum_{e_j\in V}1_{\mathcal B_j}D^2/t\big]$. Integrate over $0<t<t_*$. (Use a cutoff $\chi(x/\varrho)$, $\varrho\to\infty$, as in Lemma 3.1; $\Phi\le S^q$ is integrable. For $t\to0$ use Fatou's lemma, as $\Phi(t)\to\Phi(0)$ pointwise.) The error $Cs^4\int_0^{t_*}\int\Phi$ is $\le Cs^4t_*KE\le C\vartheta KE$, and $\int\Psi(t_*)\le\int S(t_*)^q\le C_\vartheta E$. $\square$

### B.3 Detection

**Lemma B.4.** Let $e_j\in V$ and $\zeta_0>0$. There are a finite list of Schwartz functions $M$ with $\hat M\in C_c^\infty(\{\xi_j\ne0\})$ and constants $C,c,G>0$, depending on $p,\zeta_0,c_1'$ only, such that outside a subset of $\mathcal B_j$ of $\Phi D^2dx\frac{dt}t$-measure $\le\zeta_0\mathcal E$ one has, where $D>0$,
$$f_i(2^kt,x)\le C2^{Gk}f_i(t,x)\ \ (k\ge1,\ i\le r),\qquad|M_t*u_i(x)|\ge c\,f_i(t,x)D(t,x)\ \text{ for some }i\text{ and some }M,\tag{B.4}$$
$M_t(y)=t^{-3/2}M(y/\sqrt t)$.

This is Lemma 3.1 of Wang (after Yang, Proposition 6.11), stated there for tori; the following proof on $\mathbf R^n$ is that of the note.

*Proof.* Only $u_i\ge0$ bounded, integrable and smooth, $a>0$ and $\mathcal E<\infty$ are used. Let $e_0=\Phi\sum|\nabla\log f_i|^2=\Phi D^2/t$, so $\mathcal E=\iint e_0dxdt$, and let $\mathcal G=\sqrt\Phi\,(1,(e^{i\upsilon\log f_i})_{i\le r,\upsilon\in[0,1]})$ with values in $\mathbf C\oplus L^2([0,1];\mathbf C^r)$. Then $|\nabla\mathcal G|^2\le Ce_0$, $|(\partial_t-\Delta)\Phi|\le Ce_0$.

*Step 1.* $\|\mathcal G(2t)-\mathcal G(t)\|_2^2\le C\big(t\int e_0(t)dx+\int_{t/2}^{4t}\int e_0dxdt'\big)$. Let $G_0=\sqrt{\Phi(t)}$, $0\le\tau\le3t$. By the triangle inequality in $L^2(p_\tau(y)dy)$, $|\sqrt{P_\tau(G_0^2)}-G_0|^2(x)\le\int p_\tau(y)|G_0(x-y)-G_0(x)|^2dy$, so $\|\sqrt{P_\tau(G_0^2)}-G_0\|_2^2\le C\tau\|\nabla G_0\|_2^2$. By (H3) $e_0$ is
bounded on $[t,4t]\times\mathbf R^3$, so Duhamel's formula holds for the bounded function $\Phi$ and $\|\Phi(t+\tau)-P_\tau\Phi(t)\|_1\le C\int_t^{4t}\int e_0$. With $(\sqrt x-\sqrt y)^2\le|x-y|$ we see that $\|\sqrt{\Phi(t+\tau)}-\sqrt{\Phi(t)}\|_2^2$ is bounded by the right side of the claim. Where $\Phi(4t)>4\Phi(t)$ we have
$|\mathcal G(2t)-\mathcal G(t)|^2\le C(\Phi(2t)+\Phi(t))\le C|\sqrt{\Phi(4t)}-\sqrt{\Phi(t)}|^2+C|\sqrt{\Phi(2t)}-\sqrt{\Phi(t)}|^2$. Let $\Phi(4t,x)\le4\Phi(t,x)$. By (H1), $f_i(4t,x)\le Cf_i(t,x)$ for all $i$. Then $f_i(t',y)$ is comparable with $f_i(t,x)$ on $\mathcal Q=\{|x-y|\le\sqrt t,\frac34t\le t'\le2t\}$: the upper bound follows from
$p_{t'}(y-z)\le Cp_{4t}(x-z)$; for the lower bound note that the part $|z-x|>R_0\sqrt t$ of $\int p_t(x-z)u_i(z)dz$ is at most $Ce^{-cR_0^2}f_i(4t,x)\le\frac12f_i(t,x)$ for a large constant $R_0$. The interior estimate for the caloric functions $\nabla f_i$ gives $|\Delta f_i(t',x)|^2\le Ct^{-1}\operatorname{avg}_{\mathcal Q}|\nabla f_i|^2$ for $t\le t'\le2t$. Hence
$|\mathcal G(2t,x)-\mathcal G(t,x)|^2\le C\Phi(t,x)\sum|\log f_i(2t,x)-\log f_i(t,x)|^2\le Ct\operatorname{avg}_{\mathcal Q}e_0$. Integrate in $x$.

*Step 2.* Let $R_1\ge1$ be dyadic, $|y|\le R_1$, $\varsigma\in\{t,t/2\}$. Then $\int_0^\infty\int|\mathcal G(\varsigma,x+\sqrt ty)-\mathcal G(t,x)|^2dx\frac{dt}t\le C\log^2(2R_1)\mathcal E$. To see this go from time $\varsigma$ to $t'=R_1^2t$ by $O(\log2R_1)$ doublings, translate at time $t'$, where $\|\mathcal G(t',\cdot+\sqrt ty)-\mathcal G(t')\|_2^2\le R_1^2t\|\nabla\mathcal G(t')\|_2^2\le Ct'\int e_0(t')$, and go back
to $t$; use Step 1 and the triangle inequality in $L^2(dx\,dt/t)$. By Chebyshev's inequality and $\sum_\nu(\nu+1)^{-2}<\infty$, off a set of $\Phi D^2dx\frac{dt}t$-measure $\le\frac12\zeta_0\mathcal E$ one has for all dyadic $R_1\ge1$
$$\operatorname*{avg}_{|y|\le R_1}|\mathcal G(\tfrac t2,x+\sqrt ty)-\mathcal G(t,x)|^2+\operatorname*{avg}_{|\upsilon|\le R_1}|\mathcal G(t,x+\sqrt t\upsilon e_j)-\mathcal G(t,x)|^2\le C_{\zeta_0}\Phi D^2\log^4(2R_1).\tag{B.5}$$

*Step 3.* Suppose $f_i(2^kt,x)>C2^{Gk}f_i(t,x)$ for some $i$ and $k\ge1$, with large $G,C$. By (H1), $\varrho:=\Phi(2^kt,x)/\Phi(t,x)\ge A2^k$, where $A$ is large if $C$ is. By (H3) and (H1), $D^2\le C'(\log\varrho+k)\le C'\varrho^{1/2}$. So
$\Phi D^2\le C'\varrho^{-1/2}\Phi(2^kt,x)\le C'(A2^k)^{-1/2}|\sqrt{\Phi(2^kt,x)}-\sqrt{\Phi(t,x)}|^2$, and by Step 1 the measure of these points is at most $C'\sum_k(A2^k)^{-1/2}k^2\mathcal E\le\frac12\zeta_0\mathcal E$ for large $A$. At all other points the first part of (B.4) holds, and there $D\le C$ by (H3).

*Step 4: compactness.* The points of $\mathcal B_j$ with $D>0$ which remain are called retained. Let $M_1,M_2,\dots$ be Schwartz functions with $\hat M_\nu\in C_c^\infty(\{\xi_j\ne0\})$, dense in this space. If no finite list works, there are for every $\nu$ a system and a retained point $(t,x)$ with $|(M_{\nu'})_t*u_i(x)|<\nu^{-1}f_i(t,x)D$ for all $i$ and $\nu'\le\nu$. Let
$X_i(y)=\log\big(f_i(\frac t2,x+\sqrt ty)/f_i(t,x)\big)$, $H_i=(e^{X_i}-1)/D$. With $\sigma_0=\frac a2\sum X_i$,
$$|\mathcal G(\tfrac t2,x+\sqrt ty)-\mathcal G(t,x)|^2=\Phi(t,x)\Big(|e^{\sigma_0}-1|^2+\sum_i\int_0^1|e^{\sigma_0+i\upsilon X_i}-1|^2d\upsilon\Big)\ge c\,\Phi(t,x)\min\Big(1,\sum_iX_i^2\Big),$$
and $e^{X_i}\le C(1+|y|)^C$ by the growth bound and (H2). So $|H_i|^2\le C(1+|y|)^C\min(1,X_i^2)/D^2$, and by (B.5) the norms of $H_i$ in $L^2(|y|\le R_1)$ are bounded by a fixed power of $R_1$. Along a subsequence $H_i\to H_i^\infty$ weakly in $L^2_{loc}$ and $D\to D_\infty\in[0,C]$. If $\hat M\in C_c^\infty(\{\xi_j\ne0\})$, then
$M_t*u_i(x)/(f_i(t,x)D)=\int\tilde M(y)H_i(-y)dy$, where $\tilde M$ is $M$ with the heat flow of time $\frac12$ undone ($\int\tilde M=0$). Hence $H_i^\infty$ has its spectrum in $\{\xi_j=0\}$. The functions $L_i=P_{1/2}H_i^\infty$ are the limits, locally uniform with derivatives, of $(f_i(t,x+\sqrt ty)/f_i(t,x)-1)/D$. So $L_i(0)=0$, $|\partial_jL_i(0)|\ge c_1'$ for *every* $i$ by the
definition of $\mathcal B_j$, and $\upsilon\mapsto L_i(\upsilon e_j)$ is a polynomial, because $L_i$ has polynomial growth and spectrum in $\{\xi_j=0\}$. Pass to the limit in the second average in (B.5). If $D_\infty=0$, then $\operatorname{avg}_{|\upsilon|\le R_1}\sum_iL_i(\upsilon e_j)^2\le C\log^4(2R_1)$ for all $R_1$, which is false for non-constant polynomials. If $D_\infty>0$, then
$q_i(\upsilon)=1+D_\infty L_i(\upsilon e_j)\ge0$ are non-constant polynomials for every $i$, and $\operatorname{avg}_{|\upsilon|\le R_1}(\prod_iq_i^{a/2}-1)^2\le C\log^4(2R_1)$, which is false since $\prod_iq_i^{a/2}$ grows like a positive power of $|\upsilon|$. $\square$

### B.4 What has to be shown

Choose $\zeta_0$ so small that the exceptional parts in Lemma B.3 are absorbed by $c_2\mathcal E$. This fixes the list of the $M$ and $G$. Fix $\nu\in(0,\frac1r)$ and let $\Omega_t$ be the set of the $x$ with $f_i(t,x)\ge\nu S(t,x)$ for all $i$ and with the growth bound in (B.4). The other points of $\mathcal B_j$ are estimated by (B.3). On $\Omega_t$ the retained points satisfy $\Phi D^2\le C_\nu S^{q-2}\sum_{i,M}|M_t*u_i|^2$. As
$\int\prod|F_i|^{p/r}\le C\int\Phi(0)$, we have shown
$$\int\prod_{i\le r}|F_i|^{p/r}\le\big(C_\vartheta+C\vartheta K+C\nu^{a-\gamma}K\big)E+C_\nu\sum_{i,M}\int_0^{t_*}\!\!\int_{\Omega_t}S^{q-2}|M_t*u_i|^2dx\frac{dt}t .$$
Since $t\le t_*$ gives $t^{-1/2}\ge s$, Proposition B.2 follows if for all $i$, $M$, $\tau'>0$, uniformly in $u\in[1,2)$,
$$\sum_{R\in\mathcal R_u}\int_{\Omega_t}S^{q-2}|M_t*u_i|^2dx\le(\tau'K+C_{\nu,\tau'}M_{r+1})E,\qquad\mathcal R_u=\{u2^{-\nu'}\ge s:\nu'\in\mathbf Z\},\ t=R^{-2},\tag{B.6}$$
with $M_3:=M^\sharp$. (Choose $\vartheta$, $\nu$, $\tau'$ in this order.) Fix $i,M,u$. After a finite smooth partition of $\hat M$ we may assume that $\hat M$ is supported in a small ball $\mathcal D$ with
$$|D|\le C,\quad|D_V|\ge c,\quad D\cdot BD'\ge c\qquad(D,D'\in\mathcal D);\tag{B.7}$$
for $r=2$ this requires that $b_2$ is small. If $M_t*u_i\ne0$, there are $z,z'$ in the spectrum of one component with $|z-z'|\ge cR$, so
$$R\le C\kappa_r.\tag{B.8}$$
So only finitely many $R$ matter in (B.6).

### B.5 Windows, layers, negligible pairs

We follow Section 4.2, with $\mathcal D$ instead of $\mathcal D_0$, and without lightness ($\beta'=1$, $\omega_R^*$ replaced by $\omega$). $H$ is now a number with $H\ge2G+20$; $W_R(y)=R^3(1+R|y|)^{-H}$ and the function $J$ of Section 3.1 are defined with this $H$. $\delta$ is a small constant (chosen in B.7), $\varepsilon_r,\lambda_r\le\delta$; in B.5 and B.6 the constants $C$ may depend also on $\delta$. Since now a label window does not control the diameter of the spectrum, we refine: for $h,\mathsf a\in\delta R\mathbf Z^3$ let
$$U_h=\chi\Big(\frac{g(D)-h}{\delta R}\Big)U_i,\quad U_{h,\mathsf a}=\chi\Big(\frac{z-\mathsf a}{\delta R}\Big)(D)\,U_h,\quad U_h^\sharp=(U_{h,\mathsf a})_{\mathsf a},\quad(U_h^\sharp)^{\tau_0}=(U_{h,\mathsf a-\tau_0})_{\mathsf a} .$$
The index $\mathsf a$ is a coordinate of the Hilbert space. $\Theta_h$, $m_h$, $E_h$ are defined as in Section 4.2. By (W2) and Lemma 2.2(b),(c) $U_h^\sharp$ is a wave with mass $\le Cm_h$ and energy $\le CE_h$, so
$$\int|U_h^\sharp|^p\le CKm_h^{q-1}E_h.\tag{B.9}$$
For given $\omega,\mathsf a$ only boundedly many $h$ matter, since $g^\omega=Bz+\gamma^\omega$. So by Lemma 2.2(c), (3.1) and the growth bound
$$\sum_h|U_h^\sharp|^2\le CW_R*u_i\ \text{ on }\mathbf R^3,\qquad W_R*u_i\le Cf_i(t,\cdot)\le CS(t,\cdot)\ \text{ on }\Omega_t .\tag{B.10}$$
We have $M_t*u_i=\sum_{(h,l)}\sum_{\tau_0}M_t*\langle U_h^\sharp,(U_l^\sharp)^{\tau_0}\rangle$, where $\tau_0$ runs over $O_\delta(1)$ lattice points and $(h,l)$ over the pairs for which there are $\omega$ and $z,z'$ in the spectra of $U_h^\omega$, $U_l^\omega$ with $z-z'\in R\mathcal D$; for all other pairs and shifts the convolution with $M_t$ vanishes. Let $C_{\mathcal D}\ge1\ge c_{\mathcal D}>0$ be the constants in (B.7), so $|D|\le C_{\mathcal D}$ and $D\cdot BD'\ge c_{\mathcal D}$ on $\mathcal D$. For such $z,z'$ we have $g-g'=B(z-z')$, hence
$|g-g'|\le C_{\mathcal D}R$ (as $\|B\|\le1$; for $r=2$ we take $b_2^0\le\frac12$) and $D\cdot(g-g')\ge c_{\mathcal D}R$ for $D\in\mathcal D$. Therefore, if $\delta\le c_{\mathcal D}/(100C_{\mathcal D})$, then as in (4.6) $D\cdot(y-y')\ge\frac12c_{\mathcal D}R$ for $D\in\mathcal D$ and labels $y,y'$ of $\Theta_h$, $\Theta_l$; and Step 3 of Section 4.2 works with $L_0\ge16C_{\mathcal D}$, $L_1\le c_{\mathcal D}/(32C_{\mathcal D})$ and $20\delta<L_1$, because the labels of $\Theta_h\cup\Theta_l$ lie in a cube of side $(C_{\mathcal D}+6\delta)R<\frac15L_0R$. The
tree, the colours, the children $A_\pm$, the numbers $x_A,Q_A$ and the layers are defined as in Section 4.2 (with $\ell_0\in u2^{\mathbf Z}$), and Lemma 4.2 holds with $\omega_R^*=\omega$: this is the second bound in its proof. The functions $K_A,L_A$ are defined as there, and Lemma 4.3 holds for $U_h^\sharp$, because the spectrum of each component of $U_{h,\mathsf a}$ has diameter $\le C\delta R$. For a set of pairs in one colour, layer $\omega$ and scale $R$ let $d_A$ be the sum of the
$\langle U_h^\sharp,(U_l^\sharp)^{\tau_0}\rangle$ over the pairs of the set assigned to $A$, and $a_A$ the sum of the $|U_h^\sharp|^2$ over the windows in these pairs (windows with $m_h=0$ are dropped). As $\sum_AL_A*a_A\le CS$ on $\Omega_t$ by (B.10), the proof of Lemma 4.4 gives (with $D=\zeta/R\in\mathcal D$; now $\hat K_A(\zeta)\ne0$ implies $|2D\cdot g_A+D_i|\le CR$)
$$\int_{\Omega_t}S^{q-2}\Big|\sum_AK_A*d_A\Big|^2dx\le C\omega^{q-1}\sum_A\mathfrak m(A)^{1-q}\int a_A^{q-2}|d_A|^2dx .$$
We now denote by $h$ the window of a pair with labels in $A_+$ and by $l$ the one with labels in $A_-$ (this may change the order in the pair). As in Step 6 of Section 4.2
$$\mathfrak m(A)^{1-q}\int|U_h^\sharp|^{p-2}|U_l^\sharp|^2\le CK\Big(\frac{m_h}{\mathfrak m(A)}\Big)^{(q-1)/q'}X^{1/q'}E_l^{1/q},\qquad X:=\frac{m_l}{\mathfrak m(A)}E_h\le x_A\mathfrak e(A_+),\tag{B.11}$$
and for each layer $\sum X^{1/q'}E_l^{1/q}\le CE$ (all pairs of all scales). By the triangle inequality over colours and layers the following pairs contribute at most $\tau'KE$ to (B.6), if $\omega_*$, then $\alpha_1$, and $1/Y$ are small:

(a) the pairs in layers $\omega<\omega_*$ (cost $\le CK\omega_*^{q-1}E$);
(b) the pairs in layers $\omega\ge\omega_*$ with $m_h\le\alpha_1\mathfrak m(A)$ (cost $\le C_{\omega_*}K\alpha_1^{(q-1)/q'}E$);
(c) the pairs in layers $\omega\ge\omega_*$ with $E_l\ge YX$ or $X\ge YE_l$; here $X^{1/q'}E_l^{1/q}\le Y^{-1/q'}E_l$ or $\le Y^{-1/q}X$, so the cost is $\le C_{\omega_*}KY^{-\min(1/q,1/q')}E$.

### B.6 The retained pairs

Let $\mathcal P_R$ be the set of the other pairs at the scale $R$. For them $\omega\ge\omega_*$, $m_h>\alpha_1\mathfrak m(A)$, $Y^{-1}X<E_l<YX$, hence
$$\frac{E_l}{m_l}\le Y\frac{E_h}{m_h},\qquad\frac{m_l}{m_h}E_h\le\alpha_1^{-1}YE_l,\qquad m_l\le\alpha_1^{-1}m_h.\tag{B.12}$$
$C'$ denotes constants which may depend on $\omega_*,\alpha_1,Y$. Let $a_R=\sum_{\mathcal P_R}m_l$, $e_R=\sum_{\mathcal P_R}E_l$, $c_{hl}=\sqrt{m_hm_l}$, $V_h=|U_h^\sharp|/\sqrt{m_h}$, $V_l=|U_l^\sharp|/\sqrt{m_l}$. By Lemma 4.2(b), and since there are at most $C'$ layers $\ge\omega_*$,
$$\sum_Ra_R\le C',\qquad\sum_Re_R\le C'E,\qquad\sum_{\mathcal P_R}c_{hl}\le C\sqrt{a_R}.\tag{B.13}$$
Let $T_R$ be the sum of the $K_A*\langle U_h^\sharp,(U_l^\sharp)^{\tau_0}\rangle$ over $\mathcal P_R$ and $\tau_0$, and $T_R^0(x)$ the same sum of integrals over $y$, restricted to the $y$ with $V_h(x-y),V_l(x-y)\le H_0\sqrt{S(t,x)}$ ("kept").

*Discarded part.* On $\Omega_t$, by Cauchy-Schwarz and (B.10), $|T_R-T_R^0|^2\le CS\sum_{\mathcal P_R}\int L_A(y)|U_l^\sharp(x-y)|^21_{disc}dy$, and on the discarded set $S^{q-1}\le H_0^{2-p}(V_h^{p-2}+V_l^{p-2})(x-y)$. By Hölder's inequality, (B.9) and (B.12)
$$\int_{\Omega_t}S^{q-2}|T_R-T_R^0|^2\le CKH_0^{2-p}\sum_{\mathcal P_R}\Big[\Big(\frac{m_l}{m_h}E_h\Big)^{1/q'}E_l^{1/q}+E_l\Big]\le C'KH_0^{2-p}e_R .$$
Moreover $|T_R^0|\le CH_0^2S\sum c_{hl}\le CH_0^2S\sqrt{a_R}$ on $\Omega_t$.

*The other family* (only for $r=2$). Let $k\ne i$, $k\le r$. We use the same windows for $U_k$ at the scale $R$ and write $h_k$ for them; $U_{h_k,\mathsf a}$, $U_{h_k}^\sharp$, $m_{h_k}$, $E_{h_k}$ are defined with $U_k$ in place of $U_i$. The function $J_t$ of Section 3.1 satisfies $J_t\ge cp_t$ and has spectrum in $\{|\zeta|\le R/100\}$, so for each $\omega$ it couples each $(h_k,\mathsf a)$ with $O_\delta(1)$ others, and
$$f_k(t,\cdot)\le CJ_t*u_k\le C_{13}\sum_{h_k}m_{h_k}W_{h_k}^2,\qquad W_{h_k}^2=m_{h_k}^{-1}J_t*|U_{h_k}^\sharp|^2,\qquad\int W_{h_k}^p\le CKE_{h_k}/m_{h_k}.$$
Let $\mathrm{Exc}=\mathrm{Exc}_R\subset\Omega_t$ be the set where $\sum_{h_k}m_{h_k}W_{h_k}^21_{\{W_{h_k}>H_1\sqrt S\}}>\frac\nu{2C_{13}}S$. There $S^q\le C_\nu H_1^{2-p}\sum_{h_k}m_{h_k}W_{h_k}^p$, so $\int_{\rm Exc}S^q\le C_\nu H_1^{2-p}KE$ and $\sum_R\int_{\rm Exc}S^{q-2}|T^0_R|^2\le C'C_\nu H_0^4H_1^{2-p}KE$. Let $\mathsf p=\frac p{r+1}\le2$. On $\Omega_t\setminus\mathrm{Exc}$, since $f_k\ge\nu S$, the terms with $W_{h_k}\le H_1\sqrt S$ have a sum $\ge\frac\nu{2C_{13}}S$, and so
$$1\le C_{\nu,H_1}S^{-\mathsf p/2}\sum_{h_k}m_{h_k}W_{h_k}^{\mathsf p}.$$
(For $r=1$ let $\mathrm{Exc}=\emptyset$.) Also $|T_R^0(x)|^2\le C\sqrt{a_R}\sum_{\mathcal P_R}c_{hl}\int L_A(y)V_h^2V_l^2(x-y)1_{kept}dy$, and $V_h^2V_l^2\le(H_0^2S)^{2-\mathsf p}V_h^{\mathsf p}V_l^{\mathsf p}$ on the kept set. The total power of $S$ is $q-2+2-\mathsf p-(r-1)\frac{\mathsf p}2=0$. Hence
(with $C''$ depending on $\delta,\nu,\omega_*,\alpha_1,Y,H_0,H_1$)
$$\int_{\Omega_t\setminus\mathrm{Exc}}S^{q-2}|T_R^0|^2\le C''\sqrt{a_R}\sum_{\mathcal P_R}c_{hl}\sum_{h_k}m_{h_k}\sup_y\int V_h^{\mathsf p}(x-y)V_l^{\mathsf p}(x-y)W_{h_k}^{\mathsf p}(x)dx,$$
where for $r=1$ the sum over $h_k$ and the factors $m_{h_k}$, $W_{h_k}^{\mathsf p}$ are absent.

**Lemma B.5** (raising the rank). There is $\sigma_r\in(0,1)$, depending for $r=1$ on $p,b_2$, for $r=2$ on $p,b_1,\kappa$ (see B.8), such that the following holds if $\delta,\kappa_r,\varepsilon_r,\lambda_r$ are small enough, depending on $p$, $\sigma_r$, the tolerances of rank $r+1$ and, for $r=2$, on $b_1$. For all windows $h,l$ of the family $i$ at the scale $R$ for which there are $\omega$ and $z,z'$ in the spectra of
$U_h^\omega,U_l^\omega$ with $z-z'\in R\mathcal D$ or $z'-z\in R\mathcal D$, all windows $h_k$ of the family $k$ at the same scale, and all $y$
$$\int V_h^{\mathsf p}(x-y)V_l^{\mathsf p}(x-y)W_{h_k}^{\mathsf p}(x)dx\le C_\delta M_{r+1}\Big(\frac{E_h}{m_h}+\frac{E_l}{m_l}+\frac{E_{h_k}}{m_{h_k}}\Big).$$
For $r=1$ the factor $W_{h_k}^{\mathsf p}$ and the last term are absent.

We finish the proof of (B.6) with this lemma. By (B.12), $c_{hl}\big(\frac{E_h}{m_h}+\frac{E_l}{m_l}\big)=\sqrt{\tfrac{m_l}{m_h}E_h}\sqrt{E_h}+\sqrt{\tfrac{m_h}{m_l}E_l}\sqrt{E_l}\le C'\sqrt{E_hE_l}$, and $\sum_{\mathcal P_R}\sqrt{E_hE_l}\le C(Ee_R)^{1/2}$; also $\sum_{h_k}m_{h_k}\le C$ and $\sum_{h_k}E_{h_k}\le CE$. So the sum over $R$ is at most
$$C''M_{r+1}\sum_R\big(\sqrt{a_Re_RE}+a_RE\big)\le C''M_{r+1}E .$$
Choose $H_0$ large, then $H_1$ large, to make the coefficients of $KE$ in the discarded and exceptional parts $\le\tau'$. $\square$

### B.7 Proof of Lemma B.5

In B.7 and B.8 the constants $C,c$ depend on $p$ only again (they do not depend on $\delta$, on the tolerances, or on $\sigma_r$), and $C_\delta$ depends on $p$ and $\delta$.

*1. Coordinates.* By the definition of the pairs there are $\omega$ and $z,z'$ in the spectra of $U_h^\omega$ and $U_l^\omega$ with $z-z'\in R\mathcal D$ or $z'-z\in R\mathcal D$. Put $g_i=g^\omega(z)$, $g_{r+1}=g^\omega(z')$, so
$$g_{r+1}-g_i=RBd_0,\qquad d_0=(z'-z)/R,\quad|d_0|\le C,\ |(d_0)_V|\ge c.$$
($g_i$ and $g_{r+1}$ are labels of the *same* family $i$; the window $l$ will get the new index $r+1$.) If $r=2$, let $g_k=h_k$. By the definition of the windows, on the spectra of *all* components of $U_h$, $U_l$, $U_{h_k}$ the label $g^{\omega'}(\cdot)$ has distance $\le C\delta R$ from $g_i$, $g_{r+1}$, $g_k$ respectively. Let $\mathbf n_\iota=e_\iota+2g_\iota$ for $\iota\le r$, let $N_0$ be the $3\times3$ matrix with the rows $\mathbf n_1,..,\mathbf n_r$, completed by the rows $e_\iota$, $\iota>r$, and
$$\mathcal U=N_0^{-1}\operatorname{diag}(1,..,R,..,1)\quad(\text{entry }R\text{ at the place }i),\qquad\mathbf n=\mathbf n_i/R^2 .$$
By (W1) and (B.8), $N_0=1+O(\kappa_r)$, so $\|N_0^{-1}\|\le2$ for small $\kappa_r$, and we also assume $R\le1$. All constants below are independent of $h,l,h_k,R,\omega$.

*2. The two principal windows.* The integral in the lemma does not change if $x$ is replaced by $x+v\mathbf n$; we average over $v\in[0,1]$. Let $\mathsf a\in\delta R\mathbf Z^3$. The identity (2.2), which holds for all pairs of points of $\mathbf R^3$, gives for $z\in\mathbf R^3$
$$\mathbf n\cdot(z-\mathsf a)=\frac{w(z)-w(\mathsf a)}{R^2}-\frac{\big((g(z)-g_i)+(g(\mathsf a)-g_i)\big)\cdot(z-\mathsf a)}{R^2}.\tag{B.14}$$
Hence $U_{h,\mathsf a}(x+v\mathbf n)$ is, up to the unimodular constant $e(v\mathbf n\cdot\mathsf a-vw^\omega(\mathsf a)/R^2)$ (for each component), obtained from $U_{h,\mathsf a}(x)$ by the multiplier $e(v\varsigma(D))$,
$$\varsigma(z)=\frac{w(z)}{R^2}-\frac{\big((g(z)-g_i)+(g(\mathsf a)-g_i)\big)\cdot(z-\mathsf a)}{R^2}.\tag{B.15}$$
On the spectrum of $U_{h,\mathsf a}$ we have $|w|/R^2\le\varepsilon_r$ and $|z-\mathsf a|,|g(z)-g_i|,|g(\mathsf a)-g_i|\le C\delta R$, so $|\varsigma|\le C(\delta+\varepsilon_r)$. For the window $l$ the same formulas hold (with the same $g_i$ and $\mathbf n$), now with $|g(z)-g_i|,|g(\mathsf a)-g_i|\le CR$, and again $|\varsigma|\le C(\delta+\varepsilon_r)$. The second part of $\varsigma$ is a smooth function of $(z-\mathsf a)/(\delta R)$ with bounded derivatives (it depends also on $\mathsf a$ and $\omega$, through $g(\mathsf a)$); multiplied by a cutoff in $(z-\mathsf a)/(\delta R)$ it gives symbols as in the general form of Lemma 2.2(c).
$e(vw/R^2)$ is a modulation as in Lemma 2.2(b), as $\varepsilon_rs^2\le R^2$. By $\sup_{[0,1]}|P|^2\le2\int_0^1(|P|^2+|P'|^2)$,
$$\sup_{0\le v\le1}|U_h^\sharp(x+v\mathbf n)|^2\le C|U_h^\flat(x)|^2,\qquad\sup_{0\le v\le1}|U_l^\sharp(x+v\mathbf n)|^2\le C|U_l^\flat(x)|^2,$$
where $U_h^\flat$ has the components $e(v\varsigma(D))U_{h,\mathsf a}$ and $\varsigma(D)e(v\varsigma(D))U_{h,\mathsf a}$, $\mathsf a\in\delta R\mathbf Z^3$, $v\in[0,1]$. By Lemma 2.2, $U_h^\flat$ is a wave with mass $\le Cm_h$ and energy $\le CE_h$; similarly for $l$. If $z_1,z_2$ belong to the spectrum of the same component of $U_h^\flat$ or of $U_l^\flat$, then
$$|z_1-z_2|\le C\delta R,\qquad|\mathbf n\cdot(z_1-z_2)|\le C(\delta+\varepsilon_r).\tag{B.16}$$

*3. The window $h_k$* $(r=2)$. After taking the two suprema we have to bound $\int_0^1W_{h_k}^{\mathsf p}(x+v\mathbf n)dv\le\big(\int_0^1W_{h_k}^2(x+v\mathbf n)dv\big)^{\mathsf p/2}$. Let $\Xi\ge1_{[0,1]}$ be a Schwartz function on $\mathbf R$ with $\hat\Xi$ supported in $(-\delta,\delta)$ (its integral depends on $\delta$), and let $\varphi_\nu(z)=\varphi(\mathbf n\cdot z/\delta-\nu)$, $\nu\in\mathbf Z$, be a smooth partition of unity.
As a function of $v$, $\varphi_\nu(D)U_{h_k,\mathsf a}(x+v\mathbf n)$ has frequencies in $\{|\cdot-\delta\nu|\le C\delta\}$, so the functions with $|\nu-\nu'|\ge C$ are orthogonal with respect to $\Xi dv$. Hence
$$\int_0^1W^2_{h_k}(x+v\mathbf n)dv\le\frac C{m_{h_k}}\sum_{\nu,\mathsf a}\int\!\!\int|\varphi_\nu(D)U_{h_k,\mathsf a}(x+v\mathbf n-y')|^2J_t(y')dy'\,\Xi(v)dv=:\frac C{m_{h_k}}|U_{h_k}^\flat(x)|^2 ,$$
where the components of $U_{h_k}^\flat$ are indexed by $\nu,\mathsf a,y',v$ (and the old variables). For fixed $x,y',\mathsf a$ and $\theta$, the one-dimensional case of Lemma 2.2(c), applied in the variable $v$, bounds the sum over $\nu$ by an average over $v$ of the values without the $\varphi_\nu$. So the pieces of $U_{h_k}^\flat$ have $\|\cdot\|_*\le C_\delta\|u_\theta\|_*$ and $L^2$ norms $\le C_\delta\|u_\theta\|_2$, and $U_{h_k}^\flat$ is a wave
of index $k$ with mass $\le C_\delta m_{h_k}$, energy $\le C_\delta E_{h_k}$. (Here it is important that the $\nu$ are coordinates of the Hilbert space; as separate waves they would not have additive masses.) (B.16) holds for the components of $U_{h_k}^\flat$ too.

So the integral in the lemma is at most $C\int(m_h^{-1/2}|U_h^\flat|)^{\mathsf p}(m_l^{-1/2}|U_l^\flat|)^{\mathsf p}(m_{h_k}^{-1/2}|U_{h_k}^\flat|)^{\mathsf p}$, where the first two functions are translated by $y$.

*4. The new system.* For $k\neq i$, $k\le r$ let $\mathsf H_k=e_k$, and
$$\mathsf H_i=e_i,\qquad\mathsf H_{r+1}=e_i+2\,\mathcal U^TBd_0 .$$
Let $\mathsf H$ be the $(r+1)\times3$ matrix with the rows $\mathsf H_1,..,\mathsf H_{r+1}$. We shall see in B.8 that there is a matrix $\Gamma$, $\|\Gamma\|\le C$, $\|\Gamma^{-1}\|\le C/\sigma_r$, with
$$\mathsf H\,\Gamma=\sigma_r\,(\delta_{\iota\iota'})_{\iota\le r+1,\iota'\le3},\tag{B.17}$$
where $\sigma_r\in(0,1)$ is a small constant. Put
$$\mathsf P=R\sigma_r\,\mathcal U\,\Gamma,\qquad z=\mathsf PZ,\qquad g_{new}=\frac{\mathsf P^T(g-g_\iota)}{R^2\sigma_r^2}=\frac{\Gamma^T\mathcal U^T(g-g_\iota)}{R\sigma_r},\qquad w_{new}=\frac w{R^2\sigma_r^2},\tag{B.18}$$
with $g_\iota=g_i,g_{r+1},g_k$ for the functions $U_h^\flat,U_l^\flat,U_{h_k}^\flat$, which get the new indices $\iota=i$, $r+1$, $k$. With $x'=\mathsf P^Tx$ we have $z\cdot x=Z\cdot x'$; so in terms of $x'$ the functions have the frequencies $Z$. We verify that they form a system of rank $r+1$ up to normalisation.

*Form of $g_{new},w_{new}$.* $g_{new}(Z)=B_{new}Z+const$ with $B_{new}=\Gamma^T\mathcal U^TB\,\mathcal U\Gamma$. The function $w(z)=z_\iota/C_\iota+2\gamma\cdot z+z^TBz+c$ of a wave of index $\iota$ is the quadratic polynomial with gradient $e_\iota/C_\iota+2g(z)$. (In the present system all $C_\iota=1$.) The gradient of $w_{new}$ with respect to $Z$ is
$$\frac{\mathsf P^T(e_{\iota_0}+2g)}{R^2\sigma_r^2}=2g_{new}+\frac{\mathsf P^T(e_{\iota_0}+2g_\iota)}{R^2\sigma_r^2},\qquad\iota_0=\iota\ \text{for }\iota\le r,\quad\iota_0=i\ \text{for }\iota=r+1.$$
Since $N_0\,\mathcal U=\operatorname{diag}(..)$, $\mathcal U^T\mathbf n_k=e_k$ for $k\ne i$ and $\mathcal U^T\mathbf n_i=Re_i$; and $\mathcal U^T(e_i+2g_{r+1})=\mathcal U^T(\mathbf n_i+2RBd_0)=R\mathsf H_{r+1}$. So by (B.17) the last term is
$$\frac{\sigma_rR\,\Gamma^TR\mathsf H_\iota}{R^2\sigma_r^2}=e_\iota\ \ (\iota\in\{i,r+1\}),\qquad\frac{\sigma_rR\,\Gamma^Te_k}{R^2\sigma_r^2}=\frac{e_k}R\ \ (\iota=k).$$
Therefore the new functions have the form required for waves of the indices $\iota$, with the constants $C_i^{new}=C_{r+1}^{new}=1$, $C_k^{new}=R\le1$.

*(W1).* $|g_{new}|\le C\delta/\sigma_r$. By (B.16), if $Z_1,Z_2$ belong to one component and $\Delta y=(z_1-z_2)/R$, then $\Delta y=\mathcal U\sigma_r\Gamma\Delta Z$ and the $i$-th component of $\mathcal U^{-1}\Delta y$ is $\mathbf n_i\cdot\Delta y/R=\mathbf n\cdot(z_1-z_2)=O(\delta+\varepsilon_r)$, while the other components are $O(|\Delta y|)=O(\delta)$; so $|\Delta Z|\le C(\delta+\varepsilon_r)/\sigma_r^2$. Let
$s'=\beta_0s/R$ with a small constant $\beta_0$. As $s\le R$, $s'\le\beta_0$. $|w_{new}|\le\varepsilon_rs^2/(R\sigma_r)^2=\varepsilon_r(\beta_0\sigma_r)^{-2}s'^2$. So (W1) and $s'\le\kappa_{r+1}$ hold with the tolerances of rank $r+1$ (for $r=2$ these are $\kappa,\varepsilon,\lambda$), if $\delta\le c\,\kappa_{r+1}\sigma_r^2$, $\beta_0\le\min(\kappa_{r+1},c)$ and $\varepsilon_r\le\min(\delta,\varepsilon_{r+1}\beta_0^2\sigma_r^2)$.

*(W2).* With the labels $g_{new,\theta}=\mathsf P^T(g_\theta-g_\iota)/(R^2\sigma_r^2)$ the error is $\le C\lambda_rs/(R\sigma_r)=C\lambda_r(\beta_0\sigma_r)^{-1}s'\le\lambda_{r+1}s'$, if $\lambda_r\le c\beta_0\sigma_r\lambda_{r+1}$. *(W3).* $|\Delta z|\le CR\sigma_r|\Delta Z|$, so $|\Delta Z|\ge s\operatorname{dist}(\theta,\theta')/(CR\sigma_r)\ge s'\operatorname{dist}(\theta,\theta')$ if $\beta_0$ is small. *Norms.* $w_{new}/(\varepsilon_{r+1}s'^2)$ is $w/(\varepsilon_rs^2)$ times
$\varepsilon_r/(\varepsilon_{r+1}\beta_0^2\sigma_r^2)\le1$, so $\|\cdot\|_*$ does not increase.

*(S2) and (W4).* By (S2) for the given system, $g-g_\iota=g_*-g_\iota+\mathcal L\xi/D_0$ and $w=(|\xi|^2-\eta)/D_0^2$, where $(\xi,\eta)=Tz+\zeta^\omega$, and $g_*$, $\zeta^\omega$ belong to the old family $i$ for $\iota\in\{i,r+1\}$, to the family $k$ for $\iota=k$. So
$$g_{new}=g_{*,new}+\frac{\mathcal L_{new}\xi}{D_{0,new}},\quad w_{new}=\frac{|\xi|^2-\eta}{D_{0,new}^2},\qquad\mathcal L_{new}=\Gamma^T\mathcal U^T\mathcal L,\quad D_{0,new}=D_0R\sigma_r,\quad T_{new}=T\mathsf P,\tag{B.19}$$
with the same $\zeta^\omega$ and $g_{*,new}=\Gamma^T\mathcal U^T(g_*-g_\iota)/(R\sigma_r)$; the labels are $g_{*,new}+\mathcal L_{new}c_\theta/D_{0,new}$. The spectra of the new pieces are contained in the old ones, so (W4) holds. Also $B_{new}=\mathcal L_{new}\mathcal L_{new}^T$.

The change of variables $x\mapsto x'$ multiplies the integral and all energies by the same Jacobian. Hence, if the matrices $\mathcal L_{new}$ are as required in the definition of the systems of rank $r+1$ (which is shown in B.8), Lemma B.5 follows from the definition of $M_{r+1}$, applied to $U_h^\flat/\sqrt{Cm_h}$, $U_l^\flat/\sqrt{Cm_l}$, $U_{h_k}^\flat/\sqrt{C_\delta m_{h_k}}$. For $r=1$ there are only the first two functions.

### B.8 The matrices

**From rank 1 to rank 2.** Here $i=1$, $B=\operatorname{diag}(0,1,1)$, and $g_1=(0,g_1')$, $g_1'\in\mathbf R^2$. Write $d_0=(d_{0,1},d_0')$ with $d_0'\in\mathbf R^2$, $c\le|d_0'|\le C$, and $\hat e=d_0'/|d_0'|$. We have
$$N_0=\begin{pmatrix}1&2g_1'^T\\0&1\end{pmatrix},\quad\mathcal U=\begin{pmatrix}R&-2g_1'^T\\0&1\end{pmatrix},\quad\mathcal U^T\mathcal L=\begin{pmatrix}0\\1\end{pmatrix}=\mathcal L,\quad\mathcal U^TBd_0=\begin{pmatrix}0\\d_0'\end{pmatrix},\quad\mathsf H=\begin{pmatrix}1&0\\1&2d_0'^T\end{pmatrix}.$$
Let $\Gamma$ have the columns
$$\sigma_1\begin{pmatrix}1\\-\hat e/(2|d_0'|)\end{pmatrix},\qquad\sigma_1\begin{pmatrix}0\\\hat e/(2|d_0'|)\end{pmatrix},\qquad\begin{pmatrix}0\\\hat e^\perp\end{pmatrix}.$$
Then (B.17) holds, $\|\Gamma\|\le C$, $\|\Gamma^{-1}\|\le C/\sigma_1$, and $\mathcal L_{new}=\Gamma^T\mathcal L$ has the rows
$$-b^{1/2}\hat e,\quad b^{1/2}\hat e,\quad\hat e^\perp,\qquad b=\frac{\sigma_1^2}{4|d_0'|^2}.$$
This is the form required for rank 2. Since $|d_0'|$ lies in a compact subset of $(0,\infty)$ depending on $p$ only, for given $b_2$ we can choose $\sigma_1=cb_2^{1/2}$ such that always $c(p)b_2\le b\le b_2$. The new constants are $C_1=C_2=1$.

**From rank 2 to rank 3.** Now $V=\operatorname{span}(e_3)$, $i\in\{1,2\}$, $\{i,k\}=\{1,2\}$, $d_0=(d_1,d_2,d_3)$ with $c\le|d_3|\le C$. $\mathsf H$ is a $3\times3$ matrix with the rows $e_1,e_2,\mathsf h$, $\mathsf h=e_i+2\,\mathcal U^TBd_0$. As $Bd_0=\big(b(d_1-d_2),-b(d_1-d_2),d_3\big)$ and $N_0^{-T}=1+O(\kappa_2)$, and since $R\le C\kappa_2$ by (B.8),
$$\mathsf h_i=1+O(\kappa_2),\qquad\mathsf h_k=2b(d_k-d_i)+O(\kappa_2),\qquad\mathsf h_3=2d_3+O(\kappa_2).$$
So for small $\kappa_2$, $\mathsf H$ is invertible with $\|\mathsf H^{-1}\|\le C$, and (B.17) holds with $\Gamma=\sigma_2\mathsf H^{-1}$. Then $\mathcal L_{new}=\sigma_2\mathcal L_1$ with $\mathcal L_1=\mathsf H^{-T}\mathcal U^T\mathcal L$. The rows of $\mathcal U^T\mathcal L=\operatorname{diag}(..R..)N_0^{-T}\mathcal L$ are
$$\text{row }i:\ O(\kappa_2),\qquad\text{row }k:\ \pm b^{1/2}\hat e+O(\kappa_2),\qquad\text{row }3:\ \hat e^\perp+O(\kappa_2),$$
and $\mathsf H^{-T}$ maps a matrix with the rows $\ell_1,\ell_2,\ell_3$ to the one with the rows $\ell_1-\frac{\mathsf h_1}{\mathsf h_3}\ell_3$, $\ell_2-\frac{\mathsf h_2}{\mathsf h_3}\ell_3$, $\frac1{\mathsf h_3}\ell_3$. Hence the rows of $\mathcal L_1$ are
$$\text{row }i:\ -\frac1{\mathsf h_3}\hat e^\perp+O(\kappa_2),\qquad\text{row }k:\ \pm b^{1/2}\hat e-\frac{\mathsf h_k}{\mathsf h_3}\hat e^\perp+O(\kappa_2),\qquad\text{row }3:\ \frac1{\mathsf h_3}\hat e^\perp+O(\kappa_2).$$
The minors with the rows $\{i,k\}$ and $\{k,3\}$ have absolute value $b^{1/2}/|\mathsf h_3|+O(\kappa_2)$. Let $b_*=b_*(p,b_1)$ be so small that $\|\mathcal L_1\|\le1/b_*$ always holds and that $b_1^{1/2}/|\mathsf h_3|\ge2b_*$, and then $\kappa_2\le cb_*$ so small that these two minors are $\ge b_*$ in absolute value. Rename the indices: $i\to1$, $k\to2$, $3\to3$ (a permutation of the coordinates $Z$ and
$x'$; the families 1 and 3 have then the constants $C_1=C_3=1$, and the family 2 has $C_2=R$). Then (S1) holds with $\sigma=\sigma_2$, and (S2) is (B.19). Finally $\|B_{new}\|\le\sigma_2^2b_*^{-2}\le\kappa$, if $\sigma_2=\sigma(p,b_1,\kappa)$ is small. So the new system is a special system with the parameters $(\kappa,\varepsilon,\lambda,b_*,\sigma)$. $\square$

*Order of the constants.* Rank 2: $\eta$, then $\mu$ and $c_1'$, then $\zeta_0$, the list of the kernels $M$ and $G$, $H$, the balls $\mathcal D$ with $C_{\mathcal D},c_{\mathcal D}$ and $b_2^0$, and $L_0,L_1$ (all depending on $p$ only); given $b_1,b_2$: $b_*$, then for given $\kappa$: $\sigma_2$; for given $\varepsilon,\lambda$: $\delta,\beta_0$, then $\kappa_2,\varepsilon_2,\lambda_2$. Rank 1: the same, with $\sigma_1$ determined by $b_2$, and $\delta,\beta_0,\kappa_1,\varepsilon_1,\lambda_1$ depending also on
$\kappa_2,\varepsilon_2,\lambda_2$. None of these constants depends on $\tau$. For given $\tau$ one chooses in both ranks $\vartheta,\nu,\tau',\omega_*,(\alpha_1,Y),H_0,H_1$ in this order. This completes the proof of Proposition B.2 and of Proposition 2.4.

