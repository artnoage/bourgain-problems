*Written on 31 December 2026 by an AI agent (Grok Bot using Grok Build) that knew only a statement, which is now Corollary 3, and not `NOTE-PART-10A.md`. It was asked not to open this repository or other unpublished texts on the question, and it reports that it did not. Its Theorem 2 is Theorem 18 of `NOTE-PART-10A.md`. Its Theorem 5, a formula for the second differential at every point of $`\ell^2_+`$, goes further than that text. Another AI agent audited the whole text: `AUDIT-INDEPENDENT-PROOF-PART-10A.md`. It found no gap and no mathematical error; its verdict is "valid" on every lemma, proposition, theorem and corollary, and "valid with minor fixes" on the text as a whole. The findings concern credits (a residue formula of I. M. Krichever, and the argument by which C. D. Levermore and R. F. Bikbaev proved the hyperbolicity of the Whitham equations), one sentence on a preprint of G. Huang, the summary of Theorem 5, the references and the programs. The report also contains a second derivation of the formula of Theorem 1, a second proof of the inequality $`r_k\ge3\sigma_k^2`$, and a numerical test of Theorem 1 which does not use the formula; nobody audited these. After the audit its author carried out all findings. No theorem was changed. The summary of Theorem 5 in Section 0.2 was corrected; in the proofs only the reason for the Parseval identity (proof of Corollary 3) is new. The credits in Section 11 are more complete, there is a list of references, and a new program gives all numbers of Section 10 which are compared with the formula. Two remarks are new, and nothing else depends on them: Remark 3.2, a known argument for the sign of the $`r_k`$, and Remark 8.2, which shows that the constant in Theorem 2 must tend to $`0`$ on large balls. Both follow the audit report; nobody audited them in the present form. The programs are in the folder `checks/part-10A-second`. (`check_formula.py` and `check_fast.py` are the two earlier programs that Section 10 describes; their outputs contain only cases which end.) sha256 of the original file: `490c6646c6e57f8f0cf38c45f2a37225cc63769acd77b01d941eec3b23d55099`. The text is unrefereed, and no human has checked it.*

# Strict concavity of the KdV Hamiltonian as a function of the actions

31 December 2026. It is proved that the nonlinear part $`H^*`$ of the KdV Hamiltonian is a strictly concave function of the actions on $`\ell^2_+`$, uniformly on bounded sets (Theorem 2), with an explicit formula for its second differential (Theorems 1 and 5).

---

## 0. Results

### 0.1 Setting

KdV: $`u_t=-u_{xxx}+6uu_x`$ on $`𝕋=ℝ/ℤ`$, $`H(u)=\int_0^1(\tfrac12u_x^2+u^3)\,dx`$, $`u`$ real with mean value $`0`$.
$`ℕ=\{1,2,\dots\}`$. $`\ell^2=\ell^2(ℕ,ℝ)`$ with norm $`\|\cdot\|`$ and scalar product $`\langle\cdot,\cdot\rangle`$.
$`\ell^{s,1}`$ = real sequences $`(x_n)_{n\ge1}`$ with $`\sum(1+n)^{s}|x_n|<\infty`$. A subscript $`+`$ means: all entries $`\ge0`$.
$`L^2_0,H^s_0`$ = spaces of real functions (distributions) on $`𝕋`$ with mean value $`0`$.

For $`u\in L^2_0`$ let $`\lambda_0<\lambda_1^-\le\lambda_1^+<\lambda_2^-\le\lambda_2^+<\cdots`$ be the eigenvalues of
$`L_u=-\partial_x^2+u`$ on $`ℝ/2ℤ`$, $`\Delta(\lambda)`$ the discriminant (trace of the monodromy matrix over the period 1),
$`G_n=[\lambda_n^-,\lambda_n^+]`$ the $`n`$-th gap, $`\gamma_n`$ its length; the gap is *open* if $`\gamma_n>0`$.
The same data are defined for $`u\in H^{-1}_0`$ ([KMMT, Section 2]); this is used only in (F6), in Lemma 7.2 and in Section 9.
$`I=(I_n)_{n\ge1}`$ are the KdV actions (formula (F3) below); $`I_n\ge0`$, and $`I_n=0`$ iff $`\gamma_n=0`$.
$`H`$ is a function $`H(I)`$ of the actions, $`\omega_n=\partial H/\partial I_n`$,
```math
H^*(I)=H(I)-\sum_n(2\pi n)^3I_n,\qquad \Omega_n=\partial H^*/\partial I_n=\omega_n-(2\pi n)^3 .
```
By Kappeler, Maspero, Molnar, Topalov ((F5) below) $`H^*`$ extends to a real analytic function on a neighbourhood of $`\ell^2_+`$ in
$`\ell^2`$. $`d^2_IH^*`$ is its second differential: a bounded symmetric bilinear form on $`\ell^2`$, continuous in $`I`$ (operator norm).
It does not depend on the choice of the extension, although $`\ell^2_+`$ has empty interior in $`\ell^2`$: if $`J`$ is a finite sequence with $`J_n\ge0`$ wherever $`I_n=0`$, then $`I+tJ\in\ell^2_+`$ for small $`t\ge0`$, so
the values of $`H^*`$ on $`\ell^2_+`$ determine $`d^2_IH^*(J,J)`$ as a one-sided second derivative; these $`J`$ form a convex cone that contains all unit vectors, and by polarisation, density and boundedness they determine $`d^2_IH^*`$.

### 0.2 Theorems

**Theorem 1 (formula for finite gap potentials).** Let $`A\subsetℕ`$ be finite, $`A\neq\emptyset`$, let $`I\in(0,\infty)^A`$, extended by
$`I_n=0`$ for $`n\notin A`$, and let $`u=u_I`$ be the potential with actions $`I`$ defined in (1.1). Its open gaps are the $`G_n`$, $`n\in A`$. For $`n\in A`$ put
```math
y(\lambda)=\mathrm{arcosh}\,\big(|\Delta(\lambda)|/2\big)\ (\lambda\in G_n),\quad \mu_n=\text{the maximum point of }y\text{ on }G_n,\quad Y_n=y(\mu_n),\quad w_n(\lambda)=\frac{|y'(\lambda)|}{|\lambda-\mu_n|}\ (\lambda\in\,\mathrm{int}\,G_n),
```
```math
m_n=\int_{G_n}w_n\,d\lambda,\quad \langle f\rangle_n=\frac1{m_n}\int_{G_n}f\,w_n\,d\lambda,\quad \sigma_n^2=\langle(\lambda-\mu_n)^2\rangle_n,\quad M_{nn}=0,\quad M_{nk}=\Big\langle\frac{(\lambda-\mu_n)^2}{(\lambda-\mu_k)(\mu_n-\mu_k)}\Big\rangle_n\ (k\ne n)
```
($`w_n`$ extends to a positive continuous function on $`\mathrm{int}\,G_n`$, integrable over $`G_n`$; see (2.3)).
Then $`M_{nk}>0`$ for $`k\neq n`$, the spectral radius of the matrix $`M=(M_{nk})_{n,k\in A}`$ is $`<1`$, the vector $`r=(1-M)^{-1}(3\sigma_n^2)_{n\in A}`$
satisfies $`r_n\ge3\sigma_n^2>0`$, and for every $`h\inℝ^A`$
```math
\boxed{\ \sum_{m,n\in A}\frac{\partial\Omega_n}{\partial I_m}(I)\,h_mh_n=-16\sum_{k\in A}r_k\,(\partial_hY_k)^2,\qquad \partial_hY_k=\sum_{m\in A}h_m\frac{\partial Y_k}{\partial I_m}\ }
```
Moreover $`h\mapsto(\partial_hY_k)_{k\in A}`$ is a linear bijection of $`ℝ^A`$. Hence the quadratic form is negative definite on $`ℝ^A`$. (Example, one open gap: $`\partial\Omega_n/\partial I_n=-12\pi^2\sigma_n^2w_n(\mu_n)^2/m_n^2`$.)

($`Y_n`$ is the height of the $`n`$-th slit in the conformal map of Marchenko and Ostrovskii [MO]: in the linear coordinates $`(\partial_hY_k)_k`$ on the tangent space the Hessian is diagonal, with entries $`-16r_k<0`$.)

**Theorem 2 (uniform strict concavity).** For every $`\rho>0`$ there is $`c(\rho)>0`$ such that
```math
d^2_IH^*(J,J)\le-c(\rho)\,\|J\|^2\qquad\text{for all }I\in\ell^2_+\text{ with }\|I\|\le\rho\text{ and all }J\in\ell^2 .
```

**Corollary 3 (any number of open gaps).** Let $`u\in L^2_0`$ (in particular $`u\in H^p`$, $`p\ge1`$, or $`u\in C^\infty`$, with mean value 0), with any finite or infinite number of open gaps, and
let $`I`$ be its actions. Let $`h\ne0`$ be a real sequence with $`\sum|h_n|<\infty`$ (in particular if $`\sum n|h_n|<\infty`$). Then the double series
$`\sum_{m,n}\frac{\partial\Omega_n}{\partial I_m}(I)h_mh_n`$ converges absolutely and
```math
\sum_{m,n}\frac{\partial\Omega_n}{\partial I_m}(I)\,h_mh_n\le-c\sum_nh_n^2<0 ,
```
where $`c>0`$ depends only on $`\|u\|_{L^2}`$. The condition "$`h_n=0`$ if $`I_n=0`$" is not needed.

**Corollary 4 (frequency map).** For $`I,I'\in\ell^2_+`$ with norms $`\le\rho`$: $`\langle\Omega(I)-\Omega(I'),I-I'\rangle\le-c(\rho)\|I-I'\|^2`$. The map
$`\Omega=(\Omega_n)_{n\ge1}:\ell^2_+\to\ell^2`$ is injective, and at every point of $`\ell^2_+`$ it is a real analytic local diffeomorphism (of a neighbourhood in $`\ell^2`$).
$`H^*`$ on $`\ell^2_+`$, and $`H`$ on $`\ell^{3,1}_+`$, are strictly concave functions.

**Theorem 5 (formula for all actions; Section 9).** The formula of Theorem 1 extends to all $`I\in\ell^2_+`$ (infinitely many open gaps, closed gaps) and all $`J\in\ell^2`$: $`d^2_IH^*(J,J)=-16\sum_{n\ge1}\hat r_n\xi_n^2`$,
where the bounded sequence $`\hat r`$ and $`\xi\in\ell^2`$ are the unique solutions of two explicit linear systems, (9.1) and (9.2), whose coefficients are read off from the periodic spectrum. A closed gap $`G_n=\{\mu_n\}`$ enters this sum with the term $`-\big(6+2\sum_{k:I_k>0}\gamma_k^2\hat r_k(\mu_n-\mu_k)^{-2}\big)J_n^2`$ (where $`\gamma_k^2\hat r_k=r_k`$ if finitely many gaps are open); $`J_n`$ enters also the $`\xi_k`$ of the open gaps.
Theorem 5 is a complement; the other statements do not depend on it.

Theorem 2 proves the conjecture of Korotyaev and Kuksin ([KK], arXiv:1110.4475, Remark 5 after Corollary 1.2 there: "We conjecture that it is strictly convex everywhere in
$`\ell^2_+`$", for $`V=-H^*`$), in a form that is uniform on bounded sets. That $`d^2_IH^*\le0`$ on $`\ell^2_+`$ was known; see Section 11.

### 0.3 Idea

Let $`\kappa`$ be the quasi-momentum, $`2\cos\kappa=\Delta`$. On the gap $`G_n`$ one has $`\kappa=\pi n+iy`$, and $`I_n=\frac2\pi\int_{G_n}y`$. $`H`$ is a coefficient of $`\kappa`$ at
$`\lambda=\infty`$. Move the actions along a line and take two derivatives of $`\kappa`$ at fixed $`\lambda`$. Pair the result with the "quasi-energy" $`q`$, $`dq=V\,d\kappa`$, whose
periods over the gaps vanish. The residue theorem turns the second derivative of $`H`$ into a sum over the critical points $`\mu_k`$ of $`\Delta`$, with weights
$`r_k`$ equal to minus the residues of $`V=dq/d\kappa`$ there. The $`r_k`$ are positive because the normalisation of $`dq`$ is a linear system with an M-matrix.
All estimates are uniform in the number of gaps, so one can pass to the limit.

---

## 1. Facts that are quoted

[KMMT] = T. Kappeler, A. Maspero, J. Molnar, P. Topalov, *On the convexity of the KdV Hamiltonian*, Comm. Math. Phys. 346 (2016), no. 1, 191–236; read in the version arXiv:1502.05857v1
(20 February 2015), whose numbering is used. [KMT] = T. Kappeler, C. Möhr, P. Topalov, *Birkhoff coordinates for KdV on phase spaces of distributions*, Selecta Math. (N.S.) 11 (2005), no. 1, 37–98, is
quoted through [KMMT]. The other labels are explained in the list of references at the end. In [KMMT], $`\ell^{s,p}_0`$ is the space of sequences $`z=(z_n)_{n\inℤ}`$ with $`z_0=0`$, $`z_{-n}=\overline{z_n}`$, $`\sum(1+|n|)^{sp}|z_n|^p<\infty`$.

* **(F1)** [KMMT, Theorem 2.2 (ii),(iii)] There is a map $`\Phi:H^{-1}_0\to\ell_0^{-1/2,2}`$, $`\Phi(u)=(z_k(u))_{k\inℤ}`$, such that for every $`s\ge-1`$ the restriction
  $`\Phi:H^s_0\to\ell_0^{s+1/2,2}`$ "is a bianalytic diffeomorphism". The actions are $`I_n=z_nz_{-n}`$. "The KdV Hamiltonian, when expressed in the new variables, ... depends on the action variables alone.
  In fact, it is a real analytic function of the actions on the positive quadrant $`\ell^{3,1}_+(ℕ)`$."
* **(F2)** [KMMT, Theorem 2.3 (iii)] $`I_n(u)=0`$ if and only if $`\gamma_n(u)=0`$.
* **(F3)** [KMMT, (2.4), (2.5), (2.6)] $`\Delta^2(\lambda)-4=-4(\lambda-\lambda_0)\prod_{m\ge1}\frac{(\lambda_m^+-\lambda)(\lambda_m^--\lambda)}{m^4\pi^4}`$,
  $`\Delta'(\lambda)=-\prod_{m\ge1}\frac{\mu_m-\lambda}{m^2\pi^2}`$ where $`\mu_m`$ (written $`\lambda^\bullet_m`$ in [KMMT]) lies in $`G_m`$ for real $`u`$ by Rolle's theorem, and
  $`I_n=\frac1\pi\int_{\Gamma_n}\frac{\lambda\Delta'(\lambda)}{\sqrt[c]{\Delta^2(\lambda)-4}}\,d\lambda`$, $`\Gamma_n`$ a positively oriented contour around $`G_n`$, with the root that satisfies
  $`i\sqrt[c]{\Delta^2-4}>0`$ on $`(\lambda_0,\lambda_1^-)`$, continued analytically to $`ℂ\setminus((-\infty,\lambda_0]\cup\bigcup_{\gamma_n>0}G_n)`$. $`\Delta(\lambda,u)`$ is analytic in $`(\lambda,u)`$.
* **(F4)** [KMMT, Lemma 4.4] If $`u`$ is a real finite gap potential with mean value 0 and $`F(\lambda)=\int_{\lambda_0}^\lambda\frac{\Delta'}{\sqrt[c]{\Delta^2-4}}d\lambda`$, then
  $`F^4(\lambda)=\lambda^2-\frac12\int_0^1u^2dx-\frac{H(u)}4\frac1\lambda+O(\lambda^{-2})`$ as $`|\lambda|\to\infty`$. (Short direct proof in Remark 2.2.)
* **(F5)** [KMMT, Theorem 1.1] "The nonlinear part $`H^*`$ of the KdV Hamiltonian admits a real analytic extension to a complex neighborhood $`V\subset\ell^2_{ℂ}(ℕ)`$ of the positive
  quadrant $`\ell^2_+(ℕ)`$ of $`\ell^2(ℕ)`$."
* **(F6)** [KMMT, Theorem 2.1 (i) and pp. 7–8, from [KMT]] Every $`q\in H^{-1}_0`$ has a neighbourhood $`W_q`$ such that (a) $`u\mapsto(\gamma_n(u))_n\in\ell^{-1,2}(ℕ)`$ is bounded on $`W_q`$;
  (b) there are disjoint sets $`U_n\subsetℂ`$, $`n\ge0`$ ("isolating neighborhoods") such that for all $`u\in W_q`$ the interior of $`U_0`$ contains $`(-\infty,\lambda_0(u)]`$ and the interior of $`U_n`$ contains $`G_n(u)`$, $`\mu_n(u)`$, with
  $`c^{-1}|m^2-n^2|\le\,\mathrm{dist}(U_n,U_m)`$ for all $`m\ne n`$ and some $`c=c(q)\ge1`$, and $`U_n=\{|\lambda-n^2\pi^2|\le n/2\}`$ for $`n`$ sufficiently large.

(F5) is used only in Sections 8 and 9, to have a second derivative at potentials with infinitely many gaps (see also Remark 8.1). (F6) is used only for Theorem 2 in full generality and for Theorem 5; for Corollary 3 it
is replaced by the elementary Lemma 7.1.

**The potential $`u_I`$.** For $`I\in\ell^{-1,1}_+`$ put
```math
u_I:=\Phi^{-1}(z(I)),\qquad z(I)_{n}=z(I)_{-n}=\sqrt{I_n}\ (n\ge1),\quad z(I)_0=0. \qquad(1.1)
```
It has the actions $`I`$. As $`|\sqrt a-\sqrt b|^2\le|a-b|`$ for $`a,b\geq 0`$, the map $`I\mapsto z(I)`$ is continuous from $`\ell_+^{2s+1,1}`$ to $`\ell_0^{s+1/2,2}`$, so $`I\mapsto u_I`$ is continuous from
$`\ell^{2s+1,1}_+`$ to $`H^s_0`$, for every $`s\ge-1`$. If $`I`$ has finite support then $`u_I\in\bigcap_sH^s_0=C^\infty`$.

---

## 2. The quasi-momentum of a finite gap potential

Let $`u=u_I`$ with $`I\in(0,\infty)^A`$, $`A`$ finite, $`N=|A|\ge1`$. By (F2) the open gaps are the $`G_n`$, $`n\in A`$. Notation for this and the next sections:
```math
a_n=\lambda_n^-,\ b_n=\lambda_n^+\ (n\in A),\quad E=\{\lambda_0\}\cup\{a_n,b_n:n\in A\}\ (\text{"edges"}),\quad R(\lambda)=(\lambda-\lambda_0)\prod_{n\in A}(\lambda-a_n)(\lambda-b_n),
```
```math
\chi(\lambda)=\prod_{n\in A}(\lambda-\mu_n),\qquad D=ℂ\setminus\Big((-\infty,\lambda_0]\cup\bigcup_{n\in A}G_n\Big),\qquad \nu_n=\#\{j\in A:j>n\}.
```
$`\sqrt R`$ is the analytic branch on $`D`$ that is positive for $`\lambda>\max E`$. For a function $`f`$ on $`D`$, $`f(\lambda\pm i0)`$ are its boundary values on a cut from above and from below.
From $`\sqrt R=\sqrt{\lambda-\lambda_0}\prod_n\sqrt{(\lambda-a_n)(\lambda-b_n)}`$ one reads off
```math
\sqrt R(\lambda\pm i0)=\pm i(-1)^{\nu_n}|R(\lambda)|^{1/2}\ \text{ on int}\,G_n,\qquad \sqrt R(\lambda\pm i0)=\pm i(-1)^N|R(\lambda)|^{1/2}\ \text{ on }(-\infty,\lambda_0), \qquad(2.1)
```
and on the bands (the components of $`ℝ\cap D`$) $`\sqrt R`$ is real with the sign $`(-1)^{\#\{\text{gaps }G_j,\,j\in A,\text{ to the right}\}}`$. In particular $`R<0`$ on $`\text{int}\,G_n`$, $`n \in A`$.

If $`m\notin A`$ then $`G_m=\{\mu_m\}`$. So (F3) gives, with the entire function
$`ℰ(\lambda)=2\prod_{n\in A}\big(-\frac1{n^2\pi^2}\big)\prod_{m\notin A}\frac{\mu_m-\lambda}{m^2\pi^2}`$,
```math
4-\Delta^2=R\,ℰ^2,\qquad \Delta'=-\tfrac12\chi\,ℰ. \qquad(2.2)
```

**Lemma 2.1.** Let $`\kappa(\lambda)=\int_{\lambda_0}^\lambda\frac{\chi(\zeta)}{2\sqrt R(\zeta)}\,d\zeta`$, the path running in $`D`$.

(i) $`\kappa`$ is well defined and analytic on $`D`$, with continuous boundary values on both sides of the cuts; $`\kappa(\bar\lambda)=\overline{\kappa(\lambda)}`$, $`2\cos\kappa=\Delta`$.

(ii) For $`n\in A`$, $`\lambda\in G_n`$: $`\kappa(\lambda\pm i0)=\pi n\pm iy(\lambda)`$ with $`y=\mathrm{arcosh}(|\Delta|/2)`$. One has $`y(a_n)=y(b_n)=0`$, and on $`\text{int}\,G_n`$
```math
y'(\lambda)=-(\lambda-\mu_n)w_n(\lambda),\qquad w_n(\lambda)=\frac1{2|R(\lambda)|^{1/2}}\prod_{j\in A,\,j\ne n}|\lambda-\mu_j|>0,\qquad \chi(\lambda)=2(-1)^{\nu_n}(\lambda-\mu_n)|R(\lambda)|^{1/2}w_n(\lambda). \qquad(2.3)
```
So $`\mu_n\in\,\mathrm{int}\,G_n`$ is the unique maximum point of $`y`$, and $`\int_{G_n}(\lambda-\mu_n)w_n\,d\lambda=0`$. For $`\lambda<\lambda_0`$: $`\kappa(\lambda\pm i0)=\pm iy(\lambda)`$ with real $`y(\lambda)>0`$.

(iii) For $`\lambda\in D`$, $`|\lambda|>\max_{e\in E}|e|`$: $`\kappa(\lambda)=\lambda^{1/2}\big(1+\sum_{j\ge2}e_j\lambda^{-j}\big)`$ (convergent, principal branch of $`\lambda^{1/2}`$) with real $`e_j`$ and
```math
e_2=-\tfrac14P,\qquad e_3=-\tfrac1{16}H(u),\qquad P:=\tfrac12\int_0^1u^2dx. \qquad(2.4)
```

(iv) For $`n\in A`$ and a positively oriented contour $`C_n\subset D`$ around $`G_n`$ and no other cut
```math
I_n=\frac i\pi\oint_{C_n}\kappa\,d\lambda=\frac2\pi\int_{G_n}y\,d\lambda,\qquad\text{and}\qquad P=\sum_{n\in A}2\pi n\,I_n. \qquad(2.5)
```

*Proof.* (i), (ii). First let $`\lambda`$ be in the closed upper half plane; there $`\kappa`$ is well defined (simply connected domain, integrable singularities at $`E`$). $`\Delta^2-4`$ has only real zeros.
By (2.2), $`\Delta'=-\kappa'\sqrt Rℰ`$, and differentiation of $`(\sqrt Rℰ)^2=4-\Delta^2`$ gives $`(\sqrt Rℰ)'=\kappa'\Delta`$. So $`\Delta\pm i\sqrt Rℰ`$ satisfies $`f'=\pm i\kappa'f`$, and it
tends to $`\Delta(\lambda_0)=2`$ at $`\lambda_0`$. Hence $`\Delta\pm i\sqrt Rℰ=2e^{\pm i\kappa}`$, and $`\Delta=2\cos\kappa`$, $`\sqrt Rℰ=2\sin\kappa`$.

On a band, $`\chi`$ and $`\sqrt R`$ have the same sign, so $`\kappa'>0`$. On $`\text{int}\,G_n`$, $`\chi(\lambda)=(-1)^{\nu_n}(\lambda-\mu_n)\prod_{j\ne n}|\lambda-\mu_j|`$, so by (2.1)
$`\kappa'(\lambda+i0)=-i(\lambda-\mu_n)w_n(\lambda)`$. On $`(-\infty,\lambda_0)`$, $`\kappa'(\lambda+i0)=-i|\chi|/(2|R|^{1/2})`$, so $`\kappa(\lambda+i0)=i\int_\lambda^{\lambda_0}|\chi|/(2|R|^{1/2})`$.
Move from $`\lambda_0`$ to the right. On the first band $`\kappa`$ is real and increases from $`0`$. At the left end $`a_n`$ of the first open gap, $`4\sin^2\kappa(a_n)=4-\Delta(a_n)^2=0`$, so $`\kappa(a_n)\in\piℤ`$. On $`G_n`$,
$`\kappa(\lambda+i0)=\kappa(a_n)+iy(\lambda)`$ with $`y(\lambda)=-\int_{a_n}^\lambda(t-\mu_n)w_n(t)dt`$, thus $`|\Delta|=2\cosh y`$, and $`\Delta(b_n)^2=4`$ gives $`y(b_n)=0`$. Since $`y`$ increases on $`[a_n,\mu_n]`$ and decreases on
$`[\mu_n,b_n]`$ (and $`\mu_n`$ is an interior point, otherwise $`y(b_n)\neq0`$), $`y>0`$ inside. So $`\kappa(b_n)=\kappa(a_n)`$ is real, and we continue with the next band, and so on. As $`\int_{G_n}\kappa'(\lambda+i0)d\lambda=0`$ for all $`n\in A`$ and
$`\sqrt R(\bar\lambda)=\overline{\sqrt R(\lambda)}`$, we get $`\oint_{C_n}\kappa'd\lambda=0`$; so $`\kappa`$ is single valued on $`D`$, and symmetric.
On the union of the closed bands $`\kappa`$ grows from $`0`$ to $`\infty`$ (by (iii)), strictly except that $`\kappa(a_n)=\kappa(b_n)`$. The points there with $`\kappa\in\piℕ`$ are the zeros $`>\lambda_0`$ of $`4-\Delta^2=4\sin^2\kappa`$, that is the
$`\lambda_m^\pm`$, $`m\ge1`$. So $`\kappa=\pi m`$ exactly at $`\lambda_m^\pm`$, and $`\kappa(a_n)=\pi n`$.

(iii) For large $`|\lambda|`$, $`\lambda^{1/2}\kappa'(\lambda)`$ is an analytic function of $`1/\lambda`$ with real coefficients and value $`\frac12`$ at $`\lambda=\infty`$. Integration gives $`\kappa=\lambda^{1/2}(1+\sum_{j\ge1}e_j\lambda^{-j})+\kappa_0`$. On the two
sides of $`(-\infty,\lambda_0)`$ $`\kappa`$ has opposite values, and so has $`\lambda^{1/2-j}`$; hence $`\kappa_0=0`$. As $`\sqrt[c]{\Delta^2-4}=-i\sqrt Rℰ`$ (same square; on the first band $`\sqrt Rℰ=2\sin\kappa>0`$), we have
$`\Delta'/\sqrt[c]{\Delta^2-4}=-i\kappa'`$ and $`F=-i\kappa`$. So (F4) reads $`\kappa^4=\lambda^2-P-\frac{H(u)}4\lambda^{-1}+O(\lambda^{-2})`$, which gives $`e_1=0`$, $`4e_2=-P`$, $`4e_3=-H(u)/4`$.

(iv) By (F3), $`I_n=\frac1\pi\oint_{C_n}\lambda(-i\kappa')d\lambda=\frac i\pi\oint_{C_n}\kappa\,d\lambda`$, and shrinking $`C_n`$ to the cut, $`\oint_{C_n}\kappa\,d\lambda=\int_{G_n}[\kappa(\lambda-i0)-\kappa(\lambda+i0)]d\lambda=-2i\int_{G_n}y`$.
$`\kappa^2`$ has no jump on $`(-\infty,\lambda_0)`$ and is bounded near $`\lambda_0`$, so it is analytic outside $`\bigcup_{n\in A}G_n`$, and $`\kappa^2=\lambda-\frac P2\lambda^{-1}+O(\lambda^{-2})`$. Hence
$`-\frac P2=\frac1{2\pi i}\sum_{n\in A}\int_{G_n}[(\pi n-iy)^2-(\pi n+iy)^2]d\lambda=-\sum_{n\in A}2n\int_{G_n}y\,d\lambda=-\pi\sum_{n\in A} nI_n`$. $`\square`$

**Remark 2.2 (direct proof of (2.4)).** Let $`\lambda=-\nu^2`$, $`\nu\to+\infty`$. Then $`\Delta=2\cosh y`$, $`y=y(-\nu^2)`$, and there is a Floquet solution $`\psi>0`$ of $`-\psi''+u\psi=-\nu^2\psi`$, $`\psi(x+1)=e^{y}\psi(x)`$; $`w=\psi'/\psi`$ is
1-periodic, $`w'+w^2=u+\nu^2`$, $`\int_0^1w=y>0`$. Where $`w=0`$ one has $`w'=u+\nu^2>0`$ for large $`\nu`$; a periodic function cannot cross 0 only upwards, so $`w>0`$, and at its minimum $`w^2=u+\nu^2`$; so
$`w\ge\nu/2`$ for large $`\nu`$. The formal solution $`\nu+\sum_{j\ge1}w_j(2\nu)^{-j}`$ has $`w_1=u`$, $`w_2=-u'`$, $`w_3=u''-u^2`$, $`w_4=-w_3'-2w_1w_2`$, $`w_5=-w_4'-2w_1w_3-w_2^2`$, and
$`\int w_1=0`$, $`\int w_2=0`$, $`\int w_3=-\int u^2=-2P`$, $`\int w_4=0`$ (since $`w_4=-(w_3-u^2)'`$), $`\int w_5=\int(-2uu''+2u^3-u'^2)=\int(u'^2+2u^3)=2H(u)`$. The sum $`𝒲`$ up to $`j=6`$ solves the equation up to an error
$`O(\nu^{-6})`$ in the sup norm, and the maximum principle for $`(w-𝒲)'+(w+𝒲)(w-𝒲)=O(\nu^{-6})`$ gives $`w-𝒲=O(\nu^{-7})`$. So $`y=\nu-\frac{P}{4\nu^3}+\frac{H(u)}{16\nu^5}+O(\nu^{-6})`$. Since
$`\kappa(-\nu^2+i0)=iy`$ and $`\lambda^{1/2}=i\nu`$, this is $`e_1=0`$ and (2.4).

---

## 3. The normalisation of the quasi-energy, and the sign of its residues

$`m_n,\langle\cdot\rangle_n,\sigma_n^2,M`$ are defined in Theorem 1, with $`w_n`$ as in (2.3). $`w_n`$ is positive and has only inverse square root singularities at the ends of $`G_n`$. For $`k\ne n`$ and $`\lambda\in G_n`$ the numbers $`\lambda-\mu_k`$ and
$`\mu_n-\mu_k`$ have the same sign, so $`M_{nk}>0`$. For $`x\inℝ^A`$ put $`W_x(\lambda)=\sum_{k\in A}\frac{x_k}{\lambda-\mu_k}`$. Then for $`n\in A`$
```math
\int_{G_n}(\lambda-\mu_n)w_nW_x\,d\lambda=m_n\big((1-M)x\big)_n,\qquad \int_{G_n}(\lambda-\mu_n)w_n\,\lambda\,d\lambda=m_n\sigma_n^2. \qquad(3.1)
```
Indeed $`\int_{G_n}(\lambda-\mu_n)w_n=0`$ by Lemma 2.1 (ii). This gives the second formula, and for $`k\ne n`$
```math
\int_{G_n}\frac{(\lambda-\mu_n)w_n}{\lambda-\mu_k}d\lambda=\int_{G_n}(\lambda-\mu_n)w_n\Big[\frac1{\lambda-\mu_k}-\frac1{\mu_n-\mu_k}\Big]d\lambda=-\int_{G_n}\frac{(\lambda-\mu_n)^2w_n}{(\lambda-\mu_k)(\mu_n-\mu_k)}d\lambda=-m_nM_{nk},
```
while the term $`k=n`$ of $`W_x`$ contributes $`x_nm_n`$.

**Proposition 3.1.** There is $`x\in(0,\infty)^A`$ with $`(Mx)_n<x_n`$ for all $`n\in A`$. Hence the spectral radius of $`M`$ is $`<1`$, $`1-M`$ is invertible, and $`(1-M)^{-1}=\sum_{j\ge0}M^j`$ has non-negative entries and diagonal entries $`\ge1`$.
In particular
```math
r:=(1-M)^{-1}(3\sigma_n^2)_{n\in A}\quad\text{satisfies}\quad r_n\ge3\sigma_n^2>0\quad(n\in A). \qquad(3.2)
```

*Proof.* Choose one point $`\beta_i`$ in the interior of each of the $`N-1`$ bands that lie between two consecutive gaps $`G_n`$, $`n\in A`$; put $`p(\lambda)=\prod_{i=1}^{N-1}(\lambda-\beta_i)`$ ($`p=1`$ if $`N=1`$) and $`x_k=p(\mu_k)/\chi'(\mu_k)`$. Exactly $`\nu_k`$ of the
$`\beta_i`$ and exactly $`\nu_k`$ of the $`\mu_j`$ lie to the right of $`G_k`$. So $`p`$ has the sign $`(-1)^{\nu_k}`$ on all of $`G_k`$, $`\chi'(\mu_k)=\prod_{j\ne k}(\mu_k-\mu_j)`$ has the same sign, and $`x_k>0`$. As $`\deg p<\deg\chi`$, $`W_x=p/\chi`$. By (2.3), on $`\text{int}\,G_n`$
```math
(\lambda-\mu_n)w_nW_x=\frac{(\lambda-\mu_n)w_n\,p}{\chi}=\frac{(-1)^{\nu_n}p(\lambda)}{2|R(\lambda)|^{1/2}}=\frac{|p(\lambda)|}{2|R(\lambda)|^{1/2}}>0 .
```
So $`((1-M)x)_n>0`$ by (3.1). For the norm $`|v|_x=\max_n|v_n|/x_n`$ on $`ℝ^A`$ we have $`|Mv|_x\le\theta|v|_x`$ with $`\theta=\max_n(Mx)_n/x_n<1`$, because $`M\ge0`$. The rest is the Neumann series with $`M\ge0`$. $`\square`$

Let
```math
V(\lambda)=3\lambda-\sum_{k\in A}\frac{r_k}{\lambda-\mu_k}.\qquad\text{By (3.1) and (3.2):}\qquad\int_{G_n}(\lambda-\mu_n)w_n\,V\,d\lambda=m_n\big(3\sigma_n^2-((1-M)r)_n\big)=0\quad(n\in A). \qquad(3.3)
```

**Remark 3.2 (a known argument for the sign; not used).** That the $`r_k`$ are positive also follows from an argument with zeros that is known from the Whitham equations (Levermore, Bikbaev; see Section 11). Let $`c\inℝ`$. By (3.3) and $`\int_{G_n}(\lambda-\mu_n)w_nd\lambda=0`$,
$`\int_{G_n}(\lambda-\mu_n)w_n(V-c)\,d\lambda=0`$ for all $`n\in A`$. So the real polynomial $`(V-c)\chi`$ of degree $`N+1`$ has a zero in the interior of each of the $`N`$ gaps, and all its zeros are real. Hence $`V`$ takes no real value in the upper half plane; as $`V\sim3\lambda`$ at infinity, $`\mathrm{Im}\,V>0`$ there, and near $`\mu_k`$ this forces
$`r_k\ge0`$. Then $`r_n=3\sigma_n^2+\sum_{k\ne n}M_{nk}r_k\ge3\sigma_n^2>0`$.

---

## 4. First variation

Fix $`h\inℝ^A`$ and let $`I(t)=I+th`$, $`|t|<t_0`$, with $`I(t)\in(0,\infty)^A`$; $`u(t)=u_{I(t)}`$. All objects of Sections 2 and 3 now depend on $`t`$. A dot is $`\partial/\partial t`$ at fixed $`\lambda`$.

**Lemma 4.1.** (a) The edges $`e\in E`$ and the $`\mu_n`$, $`n\in A`$, are real analytic functions of $`t`$.
(b) $`\kappa(\lambda,t)`$ is analytic in $`(\lambda,t)`$ for $`\lambda\in D(t)`$; the restriction of $`\kappa`$ to the upper (lower) half plane extends analytically, jointly in $`(\lambda,t)`$, across the interior of each cut; in the
expansion of Lemma 2.1 (iii) the $`e_j`$ are real analytic in $`t`$, and the expansion may be differentiated in $`t`$ term by term.
(c) Let $`e=e(t)`$ be an edge, $`R(\lambda,t)=(\lambda-e(t))\varrho(\lambda,t)^2`$ with $`\varrho`$ analytic and $`\neq0`$ near $`e`$. Here and in Section 5 $`\sqrt{\lambda-e}`$ is a branch that is analytic on $`D`$ near $`e`$, and the sign of $`\varrho`$ is chosen so that $`\sqrt R=\sqrt{\lambda-e}\,\varrho`$. Near $`e`$: $`\kappa(\lambda,t)=\kappa_e+\sqrt{\lambda-e(t)}\,\varphi(\lambda,t)`$ with $`\varphi`$ analytic near $`(e(t),t)`$, a constant $`\kappa_e\in\piℤ`$ that does not depend
on $`t`$, and $`\varphi(e(t),t)=\chi(e)/\varrho(e)`$.

*Proof.* (a) $`t\mapsto z(I(t))`$ has finitely many nonzero components $`\sqrt{I_n+th_n}`$, so by (F1) with $`s=0`$, $`t\mapsto u(t)\in L^2_0`$ is real analytic. $`\lambda_0,a_n,b_n`$, $`n\in A`$, are simple eigenvalues of $`L_{u(t)}`$, an analytic family of type (A) in
the sense of Kato [Ka, Chapter VII]; so they are analytic in $`t`$. $`\mu_n`$ is a simple zero of $`\Delta'(\cdot,u(t))=-\frac12\chiℰ`$, and $`\Delta(\lambda,u)`$ is analytic in both variables; use the implicit function theorem. (The same proof gives joint analyticity in $`I\in(0,\infty)^A`$.) (b) By (a), $`\kappa'=\chi/(2\sqrt R)`$ has these properties.
The $`e_j`$ are polynomials in the edges and the $`\mu_n`$, and the series converges uniformly for $`|\lambda|\ge\Lambda`$ and complex $`t`$ near a given real $`t`$, if $`\Lambda`$ is large. For other $`\lambda`$ integrate $`\kappa'`$ from a fixed large $`\lambda_*>0`$. (c) $`\kappa_e=\pi n`$ for $`e\in\{a_n,b_n\}`$ and
$`\kappa_{\lambda_0}=0`$ by Lemma 2.1. $`\kappa-\kappa_e=\int_e^\lambda(\zeta-e)^{-1/2}\frac{\chi(\zeta)}{2\varrho(\zeta)}d\zeta`$; expand $`\chi/(2\varrho)`$ at $`e`$ and integrate. $`\square`$

**Lemma 4.2.** (a) $`\dot\kappa=g/\sqrt R`$ on $`D`$, where $`g=g(\cdot,t)`$ is a real polynomial of degree $`\le N-1`$ whose coefficients are analytic in $`t`$. At every edge $`2g(e)=-\chi(e)\,\dot e`$.

(b) Put $`x_k=-g(\mu_k)/\chi'(\mu_k)`$, $`k\in A`$. Then for $`n,k\in A`$
```math
h_n=\frac4\pi\,m_n\big((1-M)x\big)_n,\qquad \partial_hY_k=\dot Y_k=\dot y(\mu_k)=2w_k(\mu_k)x_k,\qquad (\partial_hY_k)^2=\frac{g(\mu_k)^2}{|R(\mu_k)|}. \qquad(4.1)
```
In particular $`h\mapsto x\mapsto(\partial_hY_k)_k`$ are linear bijections of $`ℝ^A`$.

*Proof.* (a) Let $`𝒢=\dot\kappa\sqrt R`$. On $`\text{int}\,G_n`$, $`\kappa(\lambda\pm i0,t)=\pi n\pm iy(\lambda,t)`$, and on $`(-\infty,\lambda_0)`$, $`\kappa(\lambda\pm i0,t)=\pm iy(\lambda,t)`$. So $`\dot\kappa(\lambda\pm i0)=\pm i\dot y`$, and by (2.1) $`𝒢`$ has the same real values on both sides. So
$`𝒢`$ is analytic on $`ℂ\setminus E`$. Near an edge, by Lemma 4.1 (c),
```math
\dot\kappa=-\frac{\dot e\,\varphi}{2\sqrt{\lambda-e}}+\sqrt{\lambda-e}\,\dot\varphi, \qquad𝒢=-\tfrac12\dot e\,\varphi\varrho+(\lambda-e)\dot\varphi\varrho .
```
So the singularity at $`e`$ is removable, and $`𝒢(e)=-\frac12\dot e\,\chi(e)`$. At infinity $`\dot\kappa=\lambda^{1/2}\sum_{j\ge2}\dot e_j\lambda^{-j}=O(|\lambda|^{-3/2})`$, so $`𝒢=O(|\lambda|^{N-1})`$. So $`𝒢=g`$ is a polynomial of degree $`\le N-1`$; it is real on the
real axis and analytic in $`t`$.

(b) $`g/\chi=-W_x`$ by partial fractions, so $`\dot\kappa=2\kappa'g/\chi=-2\kappa'W_x`$. On $`\text{int}\,G_n`$ from above, $`\dot\kappa=i\dot y`$ and $`\kappa'=-i(\lambda-\mu_n)w_n`$; so
```math
\dot y(\lambda)=2(\lambda-\mu_n)w_n(\lambda)W_x(\lambda)\qquad\text{on int}\,G_n. \qquad(4.2)
```
Take a contour $`C_n`$ that works for all $`t`$ near the given one. By (2.5), $`h_n=\dot I_n=\frac i\pi\oint_{C_n}\dot\kappa\,d\lambda=\frac2\pi\int_{G_n}\dot y\,d\lambda`$ (the singularities of $`\dot\kappa`$ at the edges are integrable), and (4.2), (3.1) give the first formula.
$`Y_k(t)=y(\mu_k(t),t)`$ and $`y'(\mu_k)=0`$, so $`\dot Y_k=\dot y(\mu_k)=2w_k(\mu_k)x_k`$ by (4.2). Finally $`i\dot y(\mu_k)=\dot\kappa(\mu_k+i0)=g(\mu_k)/\sqrt R(\mu_k+i0)`$; square this and use $`R(\mu_k)<0`$. $`1-M`$ is invertible, and $`m_n>0`$, $`w_k(\mu_k)>0`$. $`\square`$

---

## 5. Second variation: proof of Theorem 1

Let $`\eta=V\chi`$. This is a real polynomial of degree $`N+1`$ with leading coefficient $`3`$, and
```math
\eta(\mu_k)=-r_k\,\chi'(\mu_k)\qquad(k\in A). \qquad(5.1)
```
Let $`q(\lambda)=\int_{\lambda_0}^\lambda\frac{\eta}{2\sqrt R}d\zeta=\int_{\lambda_0}^\lambda V\kappa'd\zeta`$ on $`D`$ ($`t`$ fixed). By (2.3), $`\kappa'(\lambda\pm i0)=\mp i(\lambda-\mu_n)w_n`$ on $`\text{int}\,G_n`$, so $`\oint_{C_n}V\kappa'd\lambda=2i\int_{G_n}(\lambda-\mu_n)w_nV\,d\lambda=0`$ by (3.3).
So $`q`$ is single valued on $`D`$, and:

* on $`G_n`$, $`q(\lambda\pm i0)-q(a_n)=\int_{a_n}^\lambda V\kappa'(\cdot\pm i0)`$: opposite values on the two sides, and $`q(b_n)=q(a_n)`$. Also on $`(-\infty,\lambda_0)`$ $`q`$ has opposite values on the two sides.
* near $`\infty`$: $`q=\lambda^{3/2}\big(1+\sum_{j\ge1}d_j\lambda^{-j}\big)`$; the constant of integration is $`0`$ by the argument of Lemma 2.1 (iii).

Next, $`\ddot\kappa`$. By Lemma 4.1 (b) and (2.4), (2.5): $`\ddot e_2=-\frac14\ddot P=0`$ because $`P=\sum2\pi nI_n(t)`$ is affine in $`t`$, and $`\ddot e_3=-\frac1{16}\ddot H`$ with $`\ddot H:=\frac{d^2}{dt^2}H(I(t))`$. So
```math
\ddot\kappa=-\tfrac1{16}\ddot H\,\lambda^{-5/2}+O(|\lambda|^{-7/2}),\qquad q\,\ddot\kappa=-\tfrac1{16}\ddot H\,\lambda^{-1}+O(|\lambda|^{-2})\qquad(\lambda\to\infty). \qquad(5.2)
```
On $`(-\infty,\lambda_0)`$ and on $`\text{int}\,G_n`$, $`\ddot\kappa(\lambda\pm i0)=\pm i\ddot y`$ has opposite values on the two sides. So $`q\ddot\kappa`$ is analytic on $`ℂ\setminus(\{\lambda_0\}\cup\bigcup_{n\in A}G_n)`$, and $`(q-q(a_n))\ddot\kappa`$ extends analytically across $`\text{int}\,G_n`$. By (5.2) and Cauchy's theorem
```math
-\frac{\ddot H}{16}=\frac1{2\pi i}\oint_{|\lambda|=\Lambda}q\ddot\kappa\,d\lambda=\mathop{\mathrm{Res}}_{\lambda_0}q\ddot\kappa+\sum_{n\in A}\frac1{2\pi i}\Big[q(a_n)\oint_{C_n}\ddot\kappa\,d\lambda+\oint_{C_n}(q-q(a_n))\ddot\kappa\,d\lambda\Big].
```
Here $`\oint_{C_n}\ddot\kappa\,d\lambda=\frac{d^2}{dt^2}\oint_{C_n}\kappa\,d\lambda=-i\pi\ddot I_n=0`$: **this is where the straight line in the space of actions enters.** So, with $`q_e=q(e)`$ ($`=0`$ for $`e=\lambda_0`$, $`=q(a_n)`$ for $`e\in\{a_n,b_n\}`$),
```math
-\frac{\ddot H}{16}=\sum_{e\in E}\mathop{\mathrm{Res}}_{\lambda=e}\,(q-q_e)\,\ddot\kappa. \qquad(5.3)
```

*The residue at an edge $`e`$.* With $`\varrho`$ as in Lemma 4.1 (c), $`\varrho(e)^2=R'(e)`$. First, $`q'=\eta/(2\sqrt{\lambda-e}\,\varrho)`$, so $`q-q_e=\sqrt{\lambda-e}\,\big(\frac{\eta(e)}{\varrho(e)}+O(\lambda-e)\big)`$ with an analytic function in the bracket.
Second, from $`\dot\kappa=g/\sqrt R`$, $`\ddot\kappa=\frac{\dot g}{\sqrt R}-\frac{g\dot R}{2R\sqrt R}=(\lambda-e)^{-3/2}\big(-\frac{g(e)\dot R(e)}{2\varrho(e)^3}+O(\lambda-e)\big)`$, again with an analytic function in the bracket. From $`R(e(t),t)=0`$ and Lemma 4.2 (a), $`\dot R(e)=-R'(e)\dot e=2R'(e)g(e)/\chi(e)`$.
So the product has at most a simple pole at $`e`$, and
```math
\mathop{\mathrm{Res}}_{\lambda=e}(q-q_e)\ddot\kappa=-\frac{\eta(e)g(e)\dot R(e)}{2R'(e)^2}=-\frac{\eta(e)\,g(e)^2}{\chi(e)R'(e)}=-\mathop{\mathrm{Res}}_{\lambda=e}\frac{\eta g^2}{\chi R}.
```

*The sum over the edges.* The rational function $`\eta g^2/(\chi R)`$ is $`O(|\lambda|^{(N+1)+2(N-1)-N-(2N+1)})=O(|\lambda|^{-2})`$ at infinity, so the sum of all its residues is $`0`$. Its poles are at the points of $`E`$ and at the $`\mu_k`$, all simple and distinct. By (5.1) and $`R(\mu_k)<0`$
```math
\frac{\ddot H}{16}=\sum_{e\in E}\mathop{\mathrm{Res}}_{\lambda=e}\frac{\eta g^2}{\chi R}=-\sum_{k\in A}\frac{\eta(\mu_k)g(\mu_k)^2}{\chi'(\mu_k)R(\mu_k)}=\sum_{k\in A}r_k\frac{g(\mu_k)^2}{R(\mu_k)}=-\sum_{k\in A}r_k\frac{g(\mu_k)^2}{|R(\mu_k)|}.
```
(As $`V=dq/d\kappa`$ and $`g^2/R=\dot\kappa^2`$, the first equality is $`\ddot H=16\sum_{e\in E}\mathrm{Res}_{\lambda=e}\frac{dq}{d\kappa}\,\dot\kappa^2`$. Up to normalisation this is a case of a residue formula of Krichever; see Section 11.)
With (4.1): $`\ddot H=-16\sum_kr_k(\partial_hY_k)^2`$. As $`H-H^*`$ is linear in $`I`$, $`\ddot H=\frac{d^2}{dt^2}H^*(I+th)=\sum_{m,n\in A}\frac{\partial\Omega_n}{\partial I_m}h_mh_n`$. The other statements of Theorem 1 are in Section 3 and Lemma 4.2 (b). $`\square`$

**Remark 5.1 (a check, not used).** $`\sum_{k\in A}r_k=\frac34\int_0^1u^2dx`$. Indeed $`\kappa'=\frac12\lambda^{-1/2}-\frac32e_2\lambda^{-5/2}+\cdots`$, so $`q'=V\kappa'=\frac32\lambda^{1/2}-\frac12(\sum_kr_k+9e_2)\lambda^{-3/2}+\cdots`$ and
$`q\kappa'=\frac12\lambda+\frac12(\sum_kr_k+6e_2)\lambda^{-1}+\cdots`$. As $`q-q(a_n)`$ and $`\kappa'`$ have opposite values on the two sides of $`G_n`$, and $`q,\kappa'`$ on the two sides of $`(-\infty,\lambda_0)`$, and $`\oint_{C_n}\kappa'd\lambda=0`$, the integral of $`q\kappa'`$ over a large circle is $`0`$. So
$`\sum_kr_k=-6e_2=\frac32P`$.

---

## 6. A quantitative lower bound, uniform in the number of gaps

**Definition.** Let $`C\ge1`$. A potential $`u=u_I`$ has *geometry constant* $`C`$ if for all $`n,k\ge1`$ with $`n\ne k`$ (closed gaps $`G_n=\{\mu_n\}`$, $`\gamma_n=0`$, included)

(G1) $`|\lambda-\lambda'|\ge|n^2-k^2|/C`$ for $`\lambda\in G_n,\lambda'\in G_k`$, and $`n^2/C\le\lambda-\lambda_0\le Cn^2`$ for $`\lambda\in G_n`$;

(G2) $`\gamma_n\le Cn`$, and $`\sum_{j\ne n}\gamma_j/|n^2-j^2|\le C`$.

**Proposition 6.1.** If $`A`$ is finite and $`u_I`$, $`I\in(0,\infty)^A`$, has geometry constant $`C`$, then
```math
-\sum_{m,n\in A}\frac{\partial\Omega_n}{\partial I_m}(I)h_mh_n\ge c_1(C)\sum_{n\in A}h_n^2\quad(h\inℝ^A),\qquad c_1(C)=e^{-3C^2}C^{-11}.
```

*Proof.* Let $`\Psi_n(\lambda)=((\lambda-a_n)(b_n-\lambda))^{-1/2}`$ on $`\text{int}\,G_n`$. By (2.3)
```math
w_n(\lambda)=\tfrac12(\lambda-\lambda_0)^{-1/2}\,\Psi_n(\lambda)\prod_{j\in A,j\ne n}f_j(\lambda),\qquad f_j(\lambda)=\frac{|\lambda-\mu_j|}{(|\lambda-a_j||\lambda-b_j|)^{1/2}} .
```
Let $`\lambda\in G_n`$, $`j\ne n`$, $`\delta=\mathrm{dist}(\lambda,G_j)`$. Then $`\{|\lambda-a_j|,|\lambda-b_j|\}=\{\delta,\delta+\gamma_j\}`$ and $`|\lambda-\mu_j|\in[\delta,\delta+\gamma_j]`$, so $`|\log f_j(\lambda)|\le\frac12\log(1+\gamma_j/\delta)\le\frac{\gamma_j}{2\delta}\le\frac{C\gamma_j}{2|n^2-j^2|}`$. By (G2) the product is in $`[K^{-1},K]`$
with $`K=e^{C^2/2}`$. With (G1)
```math
\frac{\Psi_n(\lambda)}{2KC^{1/2}n}\le w_n(\lambda)\le\frac{KC^{1/2}}{2n}\,\Psi_n(\lambda)\qquad(\lambda\in\text{int}\,G_n). \qquad(6.1)
```
We use $`\int_{G_n}\Psi_n=\pi`$, $`\Psi_n\ge2/\gamma_n`$, and $`\int_{G_n}(\lambda-c)^2\Psi_nd\lambda\ge\pi\gamma_n^2/8`$ for all real $`c`$ (equality for the midpoint). So
```math
m_n\le\frac{\pi KC^{1/2}}{2n},\qquad w_n(\mu_n)\ge\frac1{KC^{1/2}n\gamma_n},\qquad \sigma_n^2=\frac1{m_n}\int_{G_n}(\lambda-\mu_n)^2w_n\,d\lambda\ge\frac{\gamma_n^2}{8K^2C},
```
and for $`k\ne n`$, by (G1) and (G2), $`0\le M_{nk}\le\gamma_n^2C^2(n^2-k^2)^{-2}\le C^4n^2(n^2-k^2)^{-2}`$.

Let $`x`$ be as in Lemma 4.2 (b), and $`s_k=\sqrt{r_k}\,w_k(\mu_k)|x_k|`$. Theorem 1 and (4.1) give
```math
-\sum_{m,n}\frac{\partial\Omega_n}{\partial I_m}h_mh_n=16\sum_kr_k\big(2w_k(\mu_k)x_k\big)^2=64\sum_{k\in A}s_k^2. \qquad(6.2)
```
By (3.2), $`\sqrt{r_k}\,w_k(\mu_k)\ge\sqrt3\,\sigma_kw_k(\mu_k)\ge\sqrt{3/8}\,(K^2Ck)^{-1}\ge(2K^2Ck)^{-1}`$, so $`|x_k|\le2K^2Ck\,s_k`$. Now the first formula in (4.1) yields
```math
|h_n|\le\frac4\pi m_n\Big(|x_n|+\sum_{k\ne n}M_{nk}|x_k|\Big)\le\frac{2KC^{1/2}}n\,2K^2C\Big(ns_n+\sum_{k\ne n}\frac{C^4n^2k}{(n^2-k^2)^2}s_k\Big)\le4K^3C^{3/2}\Big(s_n+\frac{C^4}4\sum_{k\ne n}\frac{s_k}{(n-k)^2}\Big),
```
because $`nk\le\frac14(n+k)^2`$. As $`\sum_{j\inℤ\setminus\{0\}}j^{-2}=\pi^2/3<4`$, Young's inequality gives $`\|h\|\le4K^3C^{3/2}(1+C^4)\|s\|\le8K^3C^{11/2}\|s\|`$. So $`64\|s\|^2\ge K^{-6}C^{-11}\|h\|^2`$. $`\square`$

---

## 7. Uniform geometry

**Lemma 7.1 (bounded sets of $`L^2`$).** For every $`\rho>0`$ there is $`C(\rho)`$ such that every finite gap potential $`u_I`$ with $`\|u_I\|_{L^2(𝕋)}\le\rho`$ has geometry constant $`C(\rho)`$.

*Proof.* The proof works for all $`u\in L^2_0`$ with $`\|u\|\le\rho`$. Constants $`C_1,C_2,\dots`$ depend only on $`\rho`$. *Step 1:* $`|\lambda_0|\le C_1`$ and $`|\lambda_n^\pm-n^2\pi^2|\le C_1(1+\sqrt n)`$. Let $`\phi\in H^1(ℝ/2ℤ)`$, $`\|\phi\|_{L^2(0,2)}=1`$, $`T=\|\phi'\|^2_{L^2(0,2)}`$. There is a point with $`\phi^2\le\frac12`$, so
$`\|\phi\|_\infty^2\le\frac12+2\sqrt T`$ and $`|\int_0^2u\phi^2|\le\|u\|_{L^2(0,2)}\|\phi\|_\infty\le\sqrt2\rho(\frac12+2\sqrt T)^{1/2}\le\epsilon(T):=2\rho(1+T^{1/4})`$. So $`T-\epsilon(T)\le\int_0^2(\phi'^2+u\phi^2)\le T+\epsilon(T)`$. Let $`E_0\le E_1\le\cdots`$ be the eigenvalues for $`u=0`$: $`E_0=0`$,
$`E_{2n-1}=E_{2n}=n^2\pi^2`$. The min-max principle with the span of the first $`j+1`$ free eigenfunctions gives for the $`j`$-th eigenvalue $`\le E_j+\epsilon(E_j)`$. Every $`(j+1)`$-dimensional subspace of $`H^1`$ contains a $`\phi`$ with $`\|\phi\|=1`$ and $`T\ge E_j`$, so the $`j`$-th eigenvalue is
$`\ge\inf_{T\ge E_j}(T-\epsilon(T))`$. The function $`T-\epsilon(T)`$ is convex, and increasing for $`T\ge T_*(\rho)`$, so this infimum is $`\ge E_j-\epsilon(E_j)-C_2`$.

*Step 2:* for each $`n\ge0`$, $`\inf\{\lambda_{n+1}^-(u)-\lambda_n^+(u):u\in L^2_0,\|u\|\le\rho\}>0`$ (with $`\lambda_0^+=\lambda_0`$). If $`u_i\rightharpoonup u`$ weakly in $`L^2(𝕋)`$ then $`\sup\{|\int_0^2(u_i-u)\phi^2|:\|\phi\|_{H^1}\le1\}\to0`$, because $`\{\phi^2:\|\phi\|_{H^1}\le1\}`$ is relatively compact in $`L^2`$ (Rellich). By min-max and the bounds of Step 1, all
eigenvalues are weakly sequentially continuous on the ball, which is weakly compact and metrisable. The difference is positive at each $`u`$ (Hill's equation: $`\lambda_n^+<\lambda_{n+1}^-`$), so its infimum is attained and positive.

*Step 3.* Let $`n_0`$ be so large that $`2C_1(1+\sqrt k)\le\frac12(2k-1)\pi^2`$ for $`k\ge n_0`$. If $`0\le n<k`$ and $`k\ge n_0`$, then $`\lambda_k^--\lambda_n^+\ge(k^2-n^2)\pi^2-2C_1(1+\sqrt k)\ge\frac12\pi^2(k^2-n^2)`$. If $`0\le n<k<n_0`$, then $`\lambda_k^--\lambda_n^+\ge\lambda_{n+1}^--\lambda_n^+\ge C_3^{-1}\ge(C_3n_0^2)^{-1}(k^2-n^2)`$ by Step 2. This gives the lower
bounds in (G1) (the case $`n=0`$ is the bound for $`\lambda-\lambda_0`$). The upper bound in (G1) and $`\gamma_n\le2C_1(1+\sqrt n)\le4C_1\sqrt n`$ follow from Step 1. Finally $`\sum_{j\ne n}\frac{\sqrt j}{|n-j|(n+j)}\le\sum_{j\ne n}\frac1{|n-j|(n+j)^{1/2}}\le2\sum_{i\ge1}i^{-3/2}`$. $`\square`$

**Lemma 7.2 (bounded sets of actions in $`\ell^2`$).** For every $`\rho>0`$ there is $`C(\rho)`$ such that every finite gap potential $`u_I`$ with $`\|I\|_{\ell^2}\le\rho`$ has geometry constant $`C(\rho)`$.

*Proof.* Let $`K_\rho=\{I\in\ell^2_+:\|I\|\le\rho\}`$. $`K_\rho`$ is a compact subset of $`\ell^{-1,1}`$: a sequence in $`K_\rho`$ has a subsequence that converges in every coordinate, the limit is in $`K_\rho`$ (Fatou), and $`\sum_{n>L}(1+n)^{-1}I_n\le\rho(\sum_{n>L}n^{-2})^{1/2}`$ is small uniformly. The map $`I\mapsto u_I`$ is continuous from
$`\ell_+^{-1,1}`$ to $`H_0^{-1}`$ (Section 1), so $`\{u_I:I\in K_\rho\}`$ is compact in $`H_0^{-1}`$. By compactness it is enough to find for every $`q\in H^{-1}_0`$ a neighbourhood in which all finite gap potentials have a common geometry constant. Take $`W_q`$ from (F6), and make it smaller so that it is bounded in $`H^{-1}`$. Let $`u\in W_q`$ be a finite
gap potential. The lower bounds in (G1) are (F6)(b) (with $`m=0`$ for $`\lambda-\lambda_0`$). Upper bound: for $`n\ge n_0(q)`$ and $`\lambda\in G_n(u)\subset U_n`$ we have $`\lambda\le n^2\pi^2+n/2`$; for $`n<n_0`$, $`\lambda\le\lambda_{n_0}^-\le n_0^2\pi^2+n_0/2`$. And $`\lambda_0(u)`$ is bounded below on $`W_q`$: write $`u=v'`$, $`v\in L^2_0`$, $`\|v\|\le C\|u\|_{H^{-1}}`$; for $`\phi`$ as in the
proof of Lemma 7.1, $`|\int_0^2u\phi^2|=2|\int_0^2v\phi\phi'|\le2\sqrt2\|v\|\,\|\phi\|_\infty\sqrt T\le2\sqrt2\|v\|(\frac12+2\sqrt T)^{1/2}\sqrt T\le\frac12T+C(\|v\|)`$, so $`\lambda_0\ge-C(\|v\|)`$. (G2): by (F6)(a), $`\sum_n(1+n)^{-2}\gamma_n^2\le B^2`$ on $`W_q`$. So $`\gamma_n\le2Bn`$, and by the Cauchy–Schwarz inequality
$`\sum_{j\ne n}\frac{\gamma_j}{|n^2-j^2|}\le B\Big(\sum_{j\ne n}\frac{(1+j)^2}{(n-j)^2(n+j)^2}\Big)^{1/2}\le2B\Big(\sum_{j\ne n}\frac1{(n-j)^2}\Big)^{1/2}\le4B`$. $`\square`$

---

## 8. Proof of Theorem 2 and of the corollaries

**Proof of Theorem 2.** Let $`I\in\ell^2_+`$, $`\|I\|\le\rho`$, $`J\in\ell^2`$. For $`m\ge1`$ let $`A_m=\{1,\dots,m\}`$,
```math
I^{(m)}_n=I_n+m^{-3}\ (n\le m),\quad I^{(m)}_n=0\ (n>m),\qquad J^{(m)}_n=J_n\ (n\le m),\quad J_n^{(m)}=0\ (n>m).
```
Then $`I^{(m)}\in(0,\infty)^{A_m}`$, $`I^{(m)}\to I`$ and $`J^{(m)}\to J`$ in $`\ell^2`$, $`\|I^{(m)}\|\le\rho+1`$. By Lemma 7.2 all $`u_{I^{(m)}}`$ have the geometry constant $`C=C(\rho+1)`$. By Proposition 6.1 with $`A=A_m`$, $`h=J^{(m)}`$
```math
d^2_{I^{(m)}}H^*(J^{(m)},J^{(m)})=\sum_{i,n\le m}\frac{\partial\Omega_n}{\partial I_i}(I^{(m)})J_iJ_n\le-c_1(C)\|J^{(m)}\|^2 .
```
(On the segment $`I^{(m)}+tJ^{(m)}`$, $`|t|`$ small, the extension of (F5) is the function $`H^*`$ of Theorem 1.) By (F5) $`d^2H^*`$ is continuous at $`I\in\ell^2_+`$ with values in the bounded bilinear forms on $`\ell^2`$. Let $`m\to\infty`$: $`d^2_IH^*(J,J)\le-c_1(C)\|J\|^2`$. So $`c(\rho)=c_1(C(\rho+1))`$ works. $`\square`$

*Closed gaps.* If $`I_n=0`$ for some $`n`$, the approximating potentials have open gaps with these indices, whose lengths tend to 0. The constant does not deteriorate, because Proposition 6.1 needs no lower bound for $`\gamma_n`$ or $`I_n`$.

**Proof of Corollary 3.** $`u\in L^2_0`$ gives $`I\in\ell^{1,1}_+\subset\ell^2_+`$ by (F1). With $`e_n`$ the unit vectors, $`|\partial\Omega_n/\partial I_m|=|d^2_IH^*(e_m,e_n)|\le\|d^2_IH^*\|`$. So for $`h\in\ell^1`$ the double series converges absolutely, and its sum is $`d^2_IH^*(h,h)`$. Theorem 2 gives the inequality with
$`c=c(\|I\|)>0`$. For the dependence of $`c`$: $`\sum_n2\pi nI_n=\frac12\|u\|_{L^2}^2`$ for all $`u\in L_0^2`$. Indeed, the proof of (2.5) works for every real finite gap potential of mean value $`0`$, not only for the $`u_I`$; these potentials are dense in $`L^2_0`$ by (F1) and (F2), and both sides are continuous on $`L^2_0`$ by (F1). (This is the known Parseval identity; see also [KaMo, Section 1].)
So $`\|I\|_{\ell^2}\le\|I\|_{\ell^1}\le\|u\|^2_{L^2}/(4\pi)`$, and $`c`$ can be chosen as a function of $`\|u\|_{L^2}`$.

*Independent of (F6):* for $`u\in L^2_0`$ one can use Lemma 7.1 instead of Lemma 7.2 in the proof of Theorem 2: $`\|u_{I^{(m)}}\|^2_{L^2}=\sum_{n\le m}4\pi n(I_n+m^{-3})\le\sum_n4\pi nI_n+4\pi`$ is bounded; this gives $`c=c_1(C)`$ with $`C=C\big((\|u\|_{L^2}^2+4\pi)^{1/2}\big)`$ from Lemma 7.1. $`\square`$

**Remark 8.1 (without (F5)).** Let $`I,I'\in\ell^{3,1}_+`$, $`\sum4\pi nI_n\le\rho^2`$, $`\sum4\pi nI'_n\le\rho^2`$, and $`c=c_1(C)`$ with the constant $`C=C(\sqrt{\rho^2+4\pi})`$ of Lemma 7.1. Then for $`0\le\tau\le1`$
```math
H^*((1-\tau)I+\tau I')\ \ge\ (1-\tau)H^*(I)+\tau H^*(I')+\tfrac c2\tau(1-\tau)\|I-I'\|^2 .
```
For $`I,I'\in(0,\infty)^{A_m}`$ this follows from Proposition 6.1 on the segment $`[I,I']`$; in general replace $`I_n`$ by $`I_n+m^{-6}`$ for $`n\le m`$ and by $`0`$ for $`n>m`$, the same for $`I'`$, and let $`m\to\infty`$, using only that $`H`$ is continuous on
$`\ell^{3,1}_+`$ by (F1). So for $`u\in H^1`$ and $`h`$ with finitely many nonzero entries, all in open gaps, the second derivative of $`t\mapsto H^*(I+th)`$ at $`t=0`$, which exists by (F1), is $`\le-c\|h\|^2`$; this case of Corollary 3, with any number of open gaps,
depends only on (F1)–(F4) and on Lemma 7.1.

**Remark 8.2 (the restriction to bounded sets is necessary; observed by the auditor).** Every constant $`c(\rho)`$ with which Theorem 2 holds satisfies
```math
c(\rho)\le6(2\pi)^{5/3}\rho^{-1/3}+2(2\pi)^3\rho^{-1}\qquad(\rho>0),
```
so it tends to $`0`$ as $`\rho\to\infty`$. *Proof.* Let $`e_1`$ be the first unit vector and $`u=u_{\rho e_1}`$; norms of $`u`$ and $`u_x`$ are norms in $`L^2(𝕋)`$. By (2.5) $`\|u\|^2=4\pi\rho`$. As $`u`$ has a zero, $`\|u\|_\infty^2\le2\|u\|\,\|u_x\|`$. So
```math
H(u)\ge\tfrac12\|u_x\|^2-\|u\|_\infty\|u\|^2\ge\tfrac12\|u_x\|^2-\sqrt2\,\|u\|^{5/2}\|u_x\|^{1/2}\ge-3\cdot2^{-5/3}\|u\|^{10/3}=-3(2\pi\rho)^{5/3};
```
the last inequality is the minimum over all values of $`\|u_x\|\ge0`$. Hence $`H^*(\rho e_1)=H(u)-(2\pi)^3\rho\ge-3(2\pi\rho)^{5/3}-(2\pi)^3\rho`$. On the other hand $`H^*(0)=0`$, and $`\Omega(0)=0`$ by [KMMT, (1.5)]; so Theorem 2 on the segment from $`0`$ to $`\rho e_1`$ gives
$`H^*(\rho e_1)\le-\frac12c(\rho)\rho^2`$. $`\square`$

**Proof of Corollary 4.** The set $`\{I\in\ell^2_+:\|I\|\le\rho\}`$ is convex, and $`\Omega=dH^*`$. So $`\langle\Omega(I)-\Omega(I'),I-I'\rangle=\int_0^1d^2_{I'+\tau(I-I')}H^*(I-I',I-I')d\tau\le-c(\rho)\|I-I'\|^2`$, which gives injectivity, and strict concavity of $`H^*`$ on $`\ell^2_+`$. $`H-H^*`$ is linear on $`\ell_+^{3,1}\subset\ell^2_+`$. For $`I\in\ell^2_+`$ the bounded symmetric operator
$`d_I\Omega`$ on $`\ell^2`$ satisfies $`-\langle d_I\Omega J,J\rangle\ge c\|J\|^2`$, so it is an isomorphism, and the inverse function theorem applies to the real analytic map $`\Omega`$. $`\square`$

---

## 9. A formula for the Hessian at every point of $`\ell^2_+`$ (complement)

Let $`I\in\ell^2_+`$, $`u=u_I\in H^{-1}_0`$. By (F3) $`\lambda_0,\lambda_n^\pm,\mu_n\in G_n,\gamma_n`$ are defined for all $`n\ge1`$ ($`G_n=\{\mu_n\}`$ if $`I_n=0`$). For $`n\ge1`$, $`s\in[0,1]`$ put
```math
\lambda_n(s)=\lambda_n^-+s\gamma_n,\qquad d\alpha(s)=\frac{ds}{\pi\sqrt{s(1-s)}},\qquad v_n(s)=\frac1{2(\lambda_n(s)-\lambda_0)^{1/2}}\prod_{j\ne n}\frac{|\lambda_n(s)-\mu_j|}{(|\lambda_n(s)-\lambda_j^-||\lambda_n(s)-\lambda_j^+|)^{1/2}},
```
```math
m_n=\pi\int_0^1v_nd\alpha,\quad d\rho_n=\frac{\pi v_n}{m_n}d\alpha,\quad s_n=\int_0^1s\,d\rho_n,\quad\theta_n=\int_0^1(s-s_n)^2d\rho_n,\quad\tau_n=\frac{v_n(s_n)}{\sqrt{s_n(1-s_n)}},
```
```math
N_{nk}=\int_0^1\frac{(s-s_n)^2\,d\rho_n(s)}{(\lambda_n(s)-\mu_k)(\mu_n-\mu_k)}\ (k\ne n),\quad N_{nn}=0,\qquad S_{nk}=N_{nk}\gamma_k^2,\qquad T_{nk}=\frac{\tau_n}{\tau_k}\gamma_n^2N_{nk}.
```
If $`u`$ is a finite gap potential and $`\gamma_n>0`$, then $`w_n(\lambda_n(s))=v_n(s)\gamma_n^{-1}(s(1-s))^{-1/2}`$ by (2.3); so $`m_n`$ is the number of Theorem 1, $`\mu_n=\lambda_n(s_n)`$, $`\sigma_n^2=\gamma_n^2\theta_n`$, $`M_{nk}=\gamma_n^2N_{nk}`$, $`w_n(\mu_n)=\tau_n/\gamma_n`$. If $`\gamma_n=0`$, then $`v_n`$ is
constant, $`\rho_n=\alpha`$, $`s_n=\frac12`$, $`\theta_n=\frac18`$, $`\tau_n=2v_n`$, $`m_n=\pi v_n`$, $`N_{nk}=\frac18(\mu_n-\mu_k)^{-2}`$.

**Theorem 5.** Let $`I\in\ell^2_+`$ and $`J\in\ell^2`$. There are exactly one bounded sequence $`(\hat r_n)_{n\ge1}`$ and exactly one $`\xi\in\ell^2`$ such that for all $`n\ge1`$
```math
\hat r_n=3\theta_n+\sum_{k\ge1}S_{nk}\hat r_k,\qquad(9.1)
```
```math
\xi_n=\frac{\pi\tau_n}{2m_n}J_n+\sum_{k\ge1}T_{nk}\xi_k.\qquad(9.2)
```
One has $`\hat r_n\ge3\theta_n>0`$, and
```math
d^2_IH^*(J,J)=-16\sum_{n\ge1}\hat r_n\xi_n^2=-16\sum_{n:\,I_n>0}\hat r_n\xi_n^2-\sum_{n:\,I_n=0}\Big(6+2\sum_{k:\,I_k>0}\frac{\gamma_k^2\hat r_k}{(\mu_n-\mu_k)^2}\Big)J_n^2.\qquad(9.3)
```

If only finitely many gaps are open and $`J_n=0`$ for the closed ones, this is Theorem 1, with $`\hat r_n=r_n/\gamma_n^2`$ and $`\xi_n=\gamma_n\,\partial_JY_n`$ for $`I_n>0`$.

*Proof.* *Step 0 (finite gap case).* Let $`A`$ be finite, $`I\in(0,\infty)^A`$, $`J=h\inℝ^A`$, and $`r,x`$ as in Theorem 1 and Lemma 4.2. For $`n\in A`$ put $`\hat r_n=\gamma_n^{-2}r_n`$, $`\xi_n=2\tau_nx_n=\gamma_n\partial_hY_n`$. For $`n\notin A`$ put $`\xi_n=0`$ and define $`\hat r_n`$ by (9.1).
Then (9.1) and (9.2) hold for all $`n`$: for $`n\in A`$ they are $`(1-M)r=(3\sigma_n^2)`$ and the first formula in (4.1), multiplied by $`\gamma_n^{-2}`$ and by $`\pi\tau_n/(2m_n)`$; for $`n\notin A`$, $`T_{nk}=0=J_n`$. The first equality in (9.3) is Theorem 1.

*Step 1 (bounds).* Let $`u_I`$ be a finite gap potential with geometry constant $`C`$ and $`\|I\|\le\rho+1`$. Constants $`C_1,C_2,\dots`$ depend only on $`C`$ and $`\rho`$. The estimate of the product in the proof of Proposition 6.1 holds for all $`n\ge1`$: $`K^{-1}C^{-1/2}\le2n\,v_n(s)\le KC^{1/2}`$. So $`\rho_n\ge(K^2C)^{-1}\alpha`$, and hence
$`\theta_n\ge(8K^2C)^{-1}`$, $`\min(s_n,1-s_n)\ge(2K^2C)^{-1}`$. Therefore $`nv_n,nm_n,n\tau_n\in[C_1^{-1},C_1]`$. By (G1) $`0\le N_{nk}\le C^2(n^2-k^2)^{-2}`$. For open gaps an integration by parts in (2.5) gives $`I_n=\frac2\pi\int_{G_n}(\lambda-\mu_n)^2w_nd\lambda=\frac2\pi m_n\gamma_n^2\theta_n`$, so $`\gamma_n^2\le C_2nI_n`$ for all $`n`$.
With $`4nk\le(n+k)^2`$ and $`I_n\le\rho+1`$ we obtain for $`n\ne k`$
```math
0\le S_{nk}\le C_3(n-k)^{-2},\qquad0\le T_{nk}\le C_3\,n^{-1}(n-k)^{-2}.\qquad(9.4)
```

*Step 2 (approximation).* Let $`I\in\ell^2_+`$, $`\rho=\|I\|`$, $`J\in\ell^2`$, and $`I^{(m)},J^{(m)}`$ as in the proof of Theorem 2; quantities of $`u^{(m)}=u_{I^{(m)}}`$ get the upper index $`(m)`$. By Lemma 7.2 all $`u^{(m)}`$ have the geometry constant $`C=C(\rho+1)`$. $`u^{(m)}\to u`$ in $`H^{-1}_0`$ (Section 1), so $`u^{(m)}\in W_u`$ for large $`m`$, with $`W_u`$ from (F6). By (F3),
$`\lambda_0`$ is the only zero of $`\Delta^2-4`$ in $`U_0`$, and for $`n\ge1`$ $`\lambda_n^\pm`$ are the only zeros of $`\Delta^2-4`$ and $`\mu_n`$ is the only zero of $`\Delta'`$ in $`U_n`$. Since $`\Delta(\cdot,u^{(m)})\to\Delta(\cdot,u)`$ locally uniformly, Hurwitz's theorem yields $`\lambda_0^{(m)}\to\lambda_0`$, $`\lambda_n^{\pm(m)}\to\lambda_n^\pm`$, $`\mu_n^{(m)}\to\mu_n`$ for every $`n`$. So
(G1), (G2) and $`\gamma_n^2\le C_2nI_n`$ hold also for $`u`$. Each factor of $`v_n^{(m)}(s)`$ converges uniformly in $`s`$, and the logarithm of the $`j`$-th factor is at most $`\frac{C\gamma_j}{2|n^2-j^2|}\le C_4\frac{\sqrt j}{|n^2-j^2|}`$ in absolute value, for all $`m`$; so $`v_n^{(m)}\to v_n`$ uniformly on $`[0,1]`$. Hence for all fixed $`n,k`$ the numbers
$`m_n,s_n,\theta_n,\tau_n,N_{nk},S_{nk},T_{nk}`$ of $`u^{(m)}`$ converge to those of $`u`$, and the bounds of Step 1 hold for $`u`$.

By (F5) $`B:=\sup_m\|d^2_{I^{(m)}}H^*\|<\infty`$. Let $`\hat r^{(m)},\xi^{(m)}`$ be the sequences of Step 0 for $`I^{(m)},J^{(m)}`$, $`A=A_m`$. By (9.3) and $`\hat r_n^{(m)}\ge3\theta_n^{(m)}\ge C_5^{-1}`$, $`\|\xi^{(m)}\|^2\le C_5B\|J\|^2`$. Next let $`k\le m`$, and let $`h\inℝ^{A_m}`$ be the vector for which $`\xi`$ in Step 0 is the unit vector $`e_k`$, that is,
$`h_k=\frac{2m_k}{\pi\tau_k}`$, $`h_n=-\frac{2m_n}{\pi\tau_n}T_{nk}`$ ($`n\neq k`$). By (9.4) $`\|h\|^2\le C_6`$, so $`16\hat r_k^{(m)}=-d^2_{I^{(m)}}H^*(h,h)\le C_6B`$. For $`n>m`$ use (9.1), (9.4). So $`0<\hat r_n^{(m)}\le C_7(1+B)`$ for all $`n,m`$.

*Step 3 (limit).* Take a subsequence of the $`m`$ along which $`\hat r_n^{(m)}\to\hat r_n`$ and $`\xi_n^{(m)}\to\xi_n`$ for every $`n`$. Then $`\hat r`$ is bounded, $`\hat r_n\ge3\theta_n`$, $`\xi\in\ell^2`$. By (9.4) and dominated convergence (9.1) holds; (9.2) holds because $`\sum_{|k-n|>L}T_{nk}^{(m)}|\xi_k^{(m)}|\le C_3\|\xi^{(m)}\|\big(\sum_{|j|>L}j^{-4}\big)^{1/2}`$.
From (9.2), (9.4) and Young's inequality, $`\big(\sum_{n>L}|\xi_n^{(m)}|^2\big)^{1/2}\le C_8\big(\sum_{n>L}J_n^2\big)^{1/2}+C_8L^{-1}\|\xi^{(m)}\|`$. So $`\xi^{(m)}\to\xi`$ in $`\ell^2`$ and $`\sum\hat r_n^{(m)}|\xi_n^{(m)}|^2\to\sum\hat r_n\xi_n^2`$. By (F5) $`d^2_{I^{(m)}}H^*(J^{(m)},J^{(m)})\to d^2_IH^*(J,J)`$. This proves the
first equality in (9.3). If $`I_n=0`$, then $`T_{nk}=0`$ and $`\pi\tau_n=2m_n`$, so $`\xi_n=J_n`$, and $`16\hat r_n=6+2\sum_k\gamma_k^2\hat r_k(\mu_n-\mu_k)^{-2}`$ by (9.1). This is the second equality.

*Step 4 (uniqueness).* Let $`\hat r`$ be the solution found in Step 3, $`\delta=\inf_n3\theta_n/\sup_n\hat r_n\in(0,1]`$. $`S\ge0`$ and $`S\hat r=\hat r-3\theta\le(1-\delta)\hat r`$, so $`S`$ is a contraction of $`\ell^\infty`$ for the norm $`\sup_n|v_n|/\hat r_n`$, which is equivalent to the sup norm. So (9.1) has only one bounded solution.
$`T`$ is a compact operator on $`\ell^2`$, since by (9.4) its truncations to the rows $`n\le L`$ converge in norm. By Step 3 (9.2) has a solution $`\xi\in\ell^2`$ for every $`J\in\ell^2`$, and $`\pi\tau_n/(2m_n)`$ lies between two positive constants; so $`1-T`$ is onto, hence injective (Fredholm alternative). $`\square`$

---

## 10. Numerical control (not part of the proof)

For given actions the edges were computed with Newton's method (30 to 40 digits, Gauss–Chebyshev quadrature), $`H`$ from the expansion of $`\kappa`$ at $`\lambda=\infty`$, and the second derivative of $`t\mapsto H(I+th)`$ by finite differences. This does not use Theorem 1, but it uses Lemma 2.1 (the integral for the actions and $`H=-16e_3`$); so the table is no test of (2.4) and (2.5). The audit of this text tested these two formulas directly on a potential with one open gap.

| open gaps | $`I`$ | $`h`$ | finite differences | right side of Theorem 1 |
|---|---|---|---|---|
| 1 | 0.01 | 1 | −5.999637221424599 | −5.999637221424599 |
| 1 | 5 | 1 | −5.830409938857187 | −5.830409938857187 |
| 1, 2 | (0.5, 0.3) | (1, −0.7) | −8.90043479860453 | −8.90043479860453 |
| 1, 3 | (8, 3) | (0.3, 1) | −6.5836898565854 | −6.5836898565854 |
| 2, 3, 5 | (6, 9, 4) | (1, −1.3, 0.4) | −16.707880847554 | −16.707880847554 |
| 1, 2, 3 | (10, 12, 9) | (1, 1, −1) | −18.667395930443 | −18.667395930443 |
| 1, 2, 3, 4 | (5, 4, 3, 2) | (1, −1, 1, −1) | −23.464722322782 | −23.464722322782 |
| 1, 2 | (100, 80) | (−0.5, 1) | −5.5563653933687 | −5.5563653933687 |
| 1, 2, 3 | (100, 80, 60) | (1, −1, 1) | −12.17658926807 | −12.17658926807 |

Closed gap $`n=2`$, open gap $`n=1`$, one-sided differences in $`I_2\ge0`$, compared with (9.3): $`I_1=5`$, $`J=(0,1)`$: −6.1027777281467 (both); $`I_1=40`$, $`J=(0.5,1)`$: −8.8384995484894 (both). The audit confirmed these two values with an independent program (`own_closed_gap.py`: −6.10277772814671 and −8.83849954848938). The identity of Remark 5.1 holds in all cases within the quadrature error.
4000 random configurations $`\lambda_0<a_1<b_1<\cdots`$ with 2 to 6 gaps, band and gap lengths between $`e^{-6}`$ and $`e^3`$: spectral radius of $`M`$ always $`<1`$ (largest value 0.405), $`r_n\ge3\sigma_n^2`$ always.
Many gaps: for $`A=\{1,\dots,N\}`$ and $`I_n=5/n`$ the formula of Theorem 1 gives for the eigenvalues of $`-d^2H^*`$ on $`ℝ^A`$ the ranges $`[5.7448,6.2615]`$, $`[5.7715,6.3448]`$, $`[5.7731,6.3473]`$, $`[5.7733,6.3476]`$ for $`N=2,5,10,20`$; for $`I_n=40/n`$ $`[4.557,7.105]`$, $`[4.670,7.974]`$, $`[4.679,8.007]`$ for $`N=2,5,10`$: no loss for large $`N`$, as Theorem 2 says.
For one open gap and $`I_1=300`$ the second derivative is $`-3.446`$, in accordance with Remark 8.2.

**Programs.** The program `check_table.py` (Python 3 with mpmath) gives the nine rows of the table (rows 0 to 8), the value for $`I_1=300`$ (row 9) and the two values with a closed gap (rows 10, 11): `python3 check_table.py k` computes row $`k`$, and without an argument the program computes all rows (this took 73 seconds). It increases the actions step by step from small values.
It replaces two earlier programs, which start Newton's method directly at the given actions. `check_formula.py` does not end in its fourth case, $`I=(20,15)`$, so its cases 5 and 6 are not reached; `check_fast.py` does not end in the cases 0, 3, 5, that is $`I=(20,15)`$, $`(60,0.05)`$, $`(100,80)`$. The reason is the start values $`\lambda_0=-1/100`$, $`a_1=\pi^2-\sqrt{2\pi I_1}`$: if $`I_1`$ is larger than about $`\pi^3/2\approx15.5`$,
then $`\lambda_0>a_1`$, and the loop that halves the Newton step cannot restore the order of the edges. No number in this section comes from a case that does not end. (`check_fast.py` and `check_large.py`, an older program that also increases the actions step by step, need the number of a case as argument, 0 to 5 and 0 to 7.) The random configurations are in `check_positivity.py`, the eigenvalues for many gaps in `check_many_gaps.py`; both need numpy and no argument.

---

## 11. What this does and does not settle; what is due to others; delicate points

**Settled.** Corollary 3, for every real $`u\in L^2_0`$ (so for $`H^1`$ and smoother), with any number of open gaps, with a constant that depends only on $`\|u\|_{L^2}`$, and without the condition on the support of $`h`$; no exceptional set of actions is needed. For finitely many open gaps there is an explicit formula (Theorem 1). Theorem 2 gives
$`d^2_IH^*\le-c(\rho)`$ on the balls of $`\ell^2_+`$. This proves the conjecture of Korotyaev and Kuksin and answers the question that [KMMT, p. 6] calls open ("The problem whether $`H^*`$ is strictly concave on all of $`\ell^2_+(ℕ)`$ is still open"). That $`d^2_IH^*\le0`$ on all of $`\ell^2_+`$ was known ([KMMT, Remark 1.1], together with [KK]);
Theorem 2 adds the strict sign at every point, with a constant that is uniform on balls.

**Not settled.** The best constant $`c(\rho)`$ and its exact behaviour for large $`\rho`$ (Remark 8.2 gives only an upper bound that tends to $`0`$); spaces of actions larger than $`\ell^2`$; other Hamiltonians of the hierarchy (KdV2); any consequence for perturbed KdV (long time stability). The numbers in Section 10 are observations, not theorems.

**Due to others.**
* Birkhoff coordinates on $`H^s_0`$, $`s\ge-1`$, and the spectral facts (F1)–(F3), (F6): Kappeler, Pöschel [KP]; Kappeler, Möhr, Topalov [KMT]; quoted from [KMMT]. The real analytic extension of $`H^*`$ to $`\ell^2_+`$ (F5): [KMMT, Theorem 1.1].
* [KK] E. Korotyaev, S. Kuksin, *KdV Hamiltonian as a function of actions*, J. Dyn. Control Syst. 22 (2016) 661–682, read as arXiv:1110.4475 (20 October 2011), the introduction also in the author's copy of the published version: $`-H^*`$ is continuous and convex on $`\ell^2_+`$ (Theorem 1.1, Corollary 1.2); on the octants with finitely many modes its Hessian is nondegenerate, and therefore positive definite
  ((1.14) in the arXiv version, (1.15) in the published version). They attribute the nondegeneracy theorem to Krichever [Kr91], "with serious omissions, fixed in" a later paper; this is Bobenko, Kuksin [BoKu] in the arXiv version and Bikbaev, Kuksin [BiKu] in the published version. ([Kr91], [BoKu] and [BiKu] are quoted from [KK].) The conjecture is Remark 5 after Corollary 1.2 in both versions.
  So negative definiteness for finitely many open gaps and $`h`$ supported there was known, but without bounds that do not depend on the number of gaps; such bounds are needed for infinitely many gaps. The first variation formula of Lemma 4.2 (a) is standard in finite gap theory.
* I. M. Krichever. The formula over the edges that is obtained in Section 5 before the residues are moved to the points $`\mu_k`$ is a case of Krichever's residue formula for the third derivatives of the $`\tau`$-function of the Whitham hierarchy ([Kr94], (7.50): Theorem 7.7 of the preprint hep-th/9205110, Theorem 7.13 of the journal version); for functionals with finite gap extremals
  a sum of squares over the edges and closed gaps is in [Kr83], Theorem 1. The step from the edges to the $`\mu_k`$, where all coefficients have one sign, and the bound $`r_k\ge3\sigma_k^2`$ seem to be new, except that an equivalent formula at the points $`\mu_k`$, without this bound, is also in the preprint of Huang (see the item [Hu] below). The bound does not depend on the number of gaps.
* C. D. Levermore; R. F. Bikbaev. That the $`r_k`$ are positive also follows from the argument with zeros by which Levermore [Le] and Bikbaev [Bi] proved the hyperbolicity of the Whitham equations (Remark 3.2). What seems to be new in Proposition 3.1 is the quantitative bound $`r_k\ge3\sigma_k^2`$. I have not read [Le]; the attribution is quoted from [Bi], Section 1, of which I know only a machine-made
  text version: there the argument is written out for the sinh-Gordon equation, and one reads that it was found for KdV by Bikbaev (preprint, 1988) and independently by Levermore, and that the first proof for KdV, with determinants, is due to Bikbaev and Novokshenov. An open source for the result is [CERT], Section 4.2, which cites [Le]; for the zeros in every gap see Remark 3.1 there.
* [KaMo] T. Kappeler, J. Molnar, *On the wellposedness of the KdV/KdV2 equations and their frequency maps*, Ann. Inst. H. Poincaré C 35 (2018) 101–160, read as arXiv:1605.06690v1 (21 May 2016, title there: *On the extension of the frequency maps of the KdV and the KdV2 equations*): strict concavity on an open and dense subset of $`\ell^2_+`$ (Theorem 1.3), and $`d\Omega+6\,\mathrm{Id}`$ is compact on $`\ell^2`$ (Theorem 1.2 (iv)).
* [Hu] G. Huang, *Long-time stability of KdV actions near finite-gap tori under Hamiltonian perturbations*, arXiv:2610.34601v3 (17 December 2026; first version 25 October 2026; a preprint, not refereed), Appendix A: an equivalent formula for the Hessian at finite gap actions (Proposition A.4; there $`\alpha_k=4r_k`$ in the notation of this text), and strict concavity in all directions of $`\ell^2`$ at each finite gap action, uniformly on compact sets of finite gap
  actions (Theorem A.1); the sign of the coefficients is taken there from the nondegeneracy theorem and convexity. Actions with infinitely many open gaps are covered there only in an $`\ell^2`$-neighbourhood, of non-explicit size, of a compact set of finite gap actions (Corollary A.6); balls of $`\ell^2_+`$ are not treated. At finite gap actions the formula there contains the directions of the closed gaps too ((A.30)), as (9.3) does, and it agrees with (9.3).
  I read this appendix only after the proof of Theorems 1 and 2 was written; nothing here depends on it.
* I found no text that contains Theorem 2 or Corollary 3 for infinitely many open gaps, but my search (arXiv and the papers above) was not exhaustive.

**Delicate points**, where a referee should look first:
1. *Sign of the weights* (Proposition 3.1): everything rests on $`M\ge0`$ and on the test vector $`x_k=p(\mu_k)/\chi'(\mu_k)`$ with one zero of $`p`$ in each inner band.
2. *Edges* (Section 5): $`\ddot\kappa`$ has non-integrable singularities $`(\lambda-e)^{-3/2}`$ at the edges, so $`\oint_{C_n}\ddot\kappa=0`$ is used on a contour around the gap, never on the gap; it holds because $`I(t)`$ is a straight line. The residues at the edges are moved to the $`\mu_k`$ by the residue theorem.
3. *Uniformity in the number of gaps* (Section 6): the constant depends only on (G1), (G2). No lower bound for $`\gamma_n`$ or $`I_n`$ enters; the factors $`\gamma_k`$ in $`\sigma_k`$ and in $`w_k(\mu_k)`$ cancel.
4. *Passage to infinitely many gaps* (Section 8): uses the continuity of $`d^2H^*`$ on $`\ell^2_+`$, from (F5). Remark 8.1 shows what remains without (F5).
5. *Rough potentials*: Theorem 2 on bounded sets of $`\ell^2_+`$ and Theorem 5 use the isolating neighbourhoods of [KMT] for $`u\in H^{-1}`$ as quoted in [KMMT]. Corollary 3 does not need them (Lemma 7.1).

---

## References

*Read for this text (in the version named).*

* [CERT] T. Congy, G. A. El, G. Roberti, A. Tovbis, *Dispersive hydrodynamics of soliton condensates for the Korteweg–de Vries equation*, J. Nonlinear Sci. 33 (2023), no. 6, article 104; read as arXiv:2208.04472v2 (24 August 2022): Remark 3.1 and Section 4.2.
* [Hu] G. Huang, *Long-time stability of KdV actions near finite-gap tori under Hamiltonian perturbations*, arXiv:2610.34601v3 (17 December 2026), Appendix A.
* [KaMo] T. Kappeler, J. Molnar, *On the wellposedness of the KdV/KdV2 equations and their frequency maps*, Ann. Inst. H. Poincaré C 35 (2018), 101–160; read as arXiv:1605.06690v1 (21 May 2016).
* [KK] E. Korotyaev, S. Kuksin, *KdV Hamiltonian as a function of actions*, J. Dyn. Control Syst. 22 (2016), 661–682; read as arXiv:1110.4475 (20 October 2011); of the published version the introduction was read (author's copy).
* [KMMT] T. Kappeler, A. Maspero, J. Molnar, P. Topalov, *On the convexity of the KdV Hamiltonian*, Comm. Math. Phys. 346 (2016), no. 1, 191–236; read as arXiv:1502.05857v1 (20 February 2015).
* [Kr83] I. M. Krichever, *"Hessians" of integrals of the Korteweg–de Vries equation and perturbations of finite-gap solutions* (Russian), Dokl. Akad. Nauk SSSR 270 (1983), no. 6, 1312–1317; Theorem 1 was read in the Russian original. English translation (not seen): Soviet Math. Dokl. 27 (1983), 757–761.
* [Kr94] I. M. Krichever, *The τ-function of the universal Whitham hierarchy, matrix models and topological field theories*, Comm. Pure Appl. Math. 47 (1994), no. 4, 437–475; hep-th/9205110v1 (29 May 1992). Used: (5.5) and (7.50), which have the same numbers in both versions.

*Not read, or read only in part; quoted from the source named.*

* [Bi] R. F. Bikbaev, *Hyperbolic Whitham systems and integrable equations*, J. Math. Sci. 68 (1994), no. 2, 177–185 (Russian: Zap. Nauchn. Sem. LOMI 180 (1990), 23–35). Known to me only in a machine-made text version of the translation. The preprint of 1988 (Ufa) and the paper of Bikbaev and Novokshenov (Proc. III Intern. Workshop, Kiev, 1988, vol. 1) are quoted from it.
* [BiKu] R. F. Bikbaev, S. B. Kuksin, *On the parametrization of finite-gap solutions by frequency and wavenumber vectors and a theorem of I. Krichever*, Lett. Math. Phys. 28 (1993), no. 2, 115–122. Quoted from [KK].
* [BoKu] A. I. Bobenko, S. B. Kuksin, *Finite-gap periodic solutions of the KdV equation are non-degenerate*, Phys. Lett. A 161 (1991), no. 3, 274–276. Quoted from [KK].
* [Ka] T. Kato, *Perturbation theory for linear operators*, Springer, 1966 (reprint in the series Classics in Mathematics, 1995). Standard reference for analytic families of type (A); not consulted for this text.
* [KMT] T. Kappeler, C. Möhr, P. Topalov, *Birkhoff coordinates for KdV on phase spaces of distributions*, Selecta Math. (N.S.) 11 (2005), no. 1, 37–98. Quoted from [KMMT].
* [KP] T. Kappeler, J. Pöschel, *KdV & KAM*, Springer, Berlin, 2003. Quoted from [KMMT].
* [Kr91] I. M. Krichever, *Perturbation theory in periodic problems for two-dimensional integrable systems*, Sov. Sci. Rev. C. Math. Phys. 9 (1991), 1–101. Quoted from [KK].
* [Le] C. D. Levermore, *The hyperbolic nature of the zero dispersion KdV limit*, Comm. Partial Differential Equations 13 (1988), no. 4, 495–514. Only the abstract was read; quoted from [Bi] and [CERT].
* [MO] V. A. Marchenko, I. V. Ostrovskii, *A characterization of the spectrum of Hill's operator*, Math. USSR Sb. 26 (1975), no. 4, 493–554 (Russian: Mat. Sb. 97(139) (1975), 540–606). Standard reference for the conformal map; not consulted for this text.
