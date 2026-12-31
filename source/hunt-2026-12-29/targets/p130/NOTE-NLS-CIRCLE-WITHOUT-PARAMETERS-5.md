*Part 5 of 5 of the note on the nonlinear Schrödinger equation on the circle (Sections 9 to 13). Written by an AI agent (Grok Bot using Grok Build), 30 December 2026; not refereed, and no human has checked it. The first part, [`NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md`](NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md), contains the theorems, the conventions, the table of contents and the information on the audits.*

## 9. The tori for finite $`N`$

In this section the angles $`\vartheta`$ and a point $`v\in𝒢`$ are fixed, $`m=𝗆(v)`$, and $`𝗊`$ is the point $`𝗊_j=v_j^{1/2}e^{-\mathrm i\vartheta_j}`$, $`j\inℤ_N`$. We write $`𝔲_{n,h}`$ for $`𝔲_{n,h}^{\rm a}`$.

### 9.1 The transformations near the tori

We use the coordinates $`(I_h,\theta_h)_{h\inℤ_N}`$ and the angle $`\theta_*`$ which is conjugate to $`m`$. Let $`\widehat\Phi_n(u,\theta_*)=(\Phi_n(u),\theta_*+\alpha_n(u))`$, $`\alpha_n=\int_0^1(\partial_mF_n)\circ\varphi_{F_n}^tdt`$, always for the fixed value of $`m`$. For a real vector $`\xi=(\xi_h^J,\xi_h^\theta,\xi^*)`$ let

```math
|\xi|_n=\max\Bigl(\max_h\frac{|\xi_h^J|}{𝔲_{n,h}},\ \max_h|\xi_h^\theta|,\ |\xi^*|\Bigr);\qquad|\xi|_{n}\le|\xi|_{n+1}.
```

Let $`𝒪_n`$ be the set of all points with real angles and $`|I_h-J_h^{(n)}(v)|\le(\frac14+2^{-n-2})𝔲_{n,h}`$ for all $`h\inℤ_N`$.

**Lemma 9.1.** *(a) $`\widehat\Phi_n`$ is defined on $`𝒪_{n+1}`$, $`\Phi_n(𝒪_{n+1})\subset𝒪_n`$, and for the points of* $`𝒪_{n+1}`$

```math
|\widehat\Phi_n(x)-x|_n\le2^{-0.7m_n},\qquad|(D\widehat\Phi_n-1)\xi|_n\le2^{-0.7m_n}|\xi|_n .
```

*(b) If $`\xi^J=0`$, $`\xi^*=0`$ and $`\xi_l^\theta=0`$ for $`l\in\Lambda_n`$, then $`D\widehat\Phi_n\xi=\xi`$.*

*(c) $`\widehat\Phi_n`$ commutes with the maps $`\theta_h\mapsto\theta_h+\varphi`$ (for all $`h\inℤ_N)`$, $`\varphi\inℝ`$.*

*Proof.* (a) By (6.1) $`𝒪_{n+1}`$ is contained in $`\{|I_h-J_h^{(n)}|\le0.6\,𝔲_{n,h}\}`$. The estimates (6.15) hold for $`\Phi_n=\varphi_{F_n}^1`$ as well as for $`\varphi_{F_n}^{-1}`$. So the displacement is at most $`\varepsilon𝔲_{n,h}`$ for $`I_h`$ and $`\varepsilon`$ for $`\theta_h`$, $`\varepsilon=2^{-0.72m_n}`$, and $`\Phi_n(𝒪_{n+1})\subset𝒪_n`$ since $`2^{-n-2}-2^{-n-3}\ge2\cdot2^{-0.7m_n}`$. For the derivatives we use (6.15) and Cauchy's estimates as in Section 6.5, but we keep the minimum: for $`h,l\in\Lambda_n`$

```math
|\Delta_{hl}^{JJ}|\le\frac{\min(𝔲_h,𝔲_l)}{𝔲_l}\varepsilon',\quad|\Delta_{hl}^{J\theta}|\le\min(𝔲_h,𝔲_l)\varepsilon',\quad|\Delta_{hl}^{\theta J}|\le\frac{\min(𝔲_h,𝔲_l)}{𝔲_h𝔲_l}\varepsilon',\quad|\Delta_{hl}^{\theta\theta}|\le\frac{\min(𝔲_h,𝔲_l)}{𝔲_h}\varepsilon'
```

with $`𝔲_h=𝔲_{n,h}`$, $`\varepsilon'=C\delta_n^{-1}\varepsilon`$. If we multiply by $`𝔲_l`$ for the entries $`\cdot J`$ and divide by $`𝔲_h`$ for the entries $`J\,\cdot`$, all these numbers become $`\le\varepsilon'`$. For the entries with a spectator $`l\in S_n`$ or $`h\in S_n`$ the estimates in Section 6.5 and $`𝔲_l\langle l\rangle\le Y_n𝔲_n^{\rm a-}`$ $`(l\in S_n)`$ give in the same normalization at most $`Y_n\varepsilon'\langle l\rangle^{-2}`$ for $`h\in\Lambda_n`$, $`l\in S_n`$; $`\varepsilon'`$ for $`h\in S_n`$, $`l\in\Lambda_n`$; and $`Y_n\varepsilon'/(\langle l\rangle d_{hl})`$ for $`h,l\in S_n`$. So the sums over $`l`$ are at most $`CY_n\varepsilon'\le\frac12\,2^{-0.7m_n}`$. For $`\alpha_n`$ we have ($`\partial_m`$ costs the factor $`1/𝔲_{n,*}`$, with half of the radius in $`m`$) $`|\alpha_n|\le C\varepsilon𝔲_n^+/𝔲_{n,*}`$, $`|\partial_{I_l}\alpha_n|𝔲_l+|\partial_{\theta_l}\alpha_n|\le C\varepsilon'𝔲_l/𝔲_{n,*}`$ for $`l\in\Lambda_n`$ and $`|\partial_{I_l}\alpha_n|𝔲_l\le C\varepsilon'𝔲_l/(\langle l\rangle𝔲_{n,*})`$ for $`l\in S_n`$. As $`𝔲_l\le𝔲_n^+=2^{2gm_n}𝔲_{n,*}`$ for $`l\in\Lambda_n`$, and $`\sum_{l\in S_n}𝔲_l\le𝔲_{n,*}`$ (for $`l\in S_n`$ we have $`𝔲_l=a_l/50`$ and $`\langle l\rangle>Y_n`$), the sum over $`l`$ is again small enough.

(b) $`F_n`$ does not depend on the angles $`\theta_l`$, $`l\in S_n`$. (c) follows from the first condition in (2.2). ∎

Let $`\widehat\Psi_n=\widehat\Phi_0\circ\dots\circ\widehat\Phi_{n-1}`$. It is defined on $`𝒪_n`$. For $`\theta\in𝕋^{ℤ_N}`$ let $`(J^{(n)},\theta,0)`$ be the point with $`I=J^{(n)}(v)`$, the angles $`\theta`$, and $`\theta_*=0`$, and

```math
\widehat{𝒯}_n(\theta)=\widehat\Psi_n(J^{(n)},\theta,0).
```

**Lemma 9.2.** *(a) $`\widehat{𝒯}_n`$ converges uniformly to a map $`\widehat{𝒯}=(𝒯,𝖺)`$, and $`|\widehat{𝒯}(\theta)-(v,\theta,0)|_0\le8\cdot2^{-0.7m_0}`$.*

*(b) For $`\theta,\theta'\in𝕋^{ℤ_N}`$, $`\xi=\theta'-\theta`$ (with $`|\xi_l|\le\pi)`$, and $`\widehat{𝒯}`$ or* $`\widehat{𝒯}_n`$

```math
|\widehat{𝒯}(\theta')-\widehat{𝒯}(\theta)-(0,\xi,0)|_0\le16\cdot2^{-0.7m_{\nu}}\sup_l|\xi_l|,
```

*where $`\nu=0`$ in general, and $`\nu=\min\{n:Y_n>L\}`$ if $`\xi_l=0`$ for all $`l`$ with $`\langle l\rangle\le L`$.*

*(c) $`\widehat{𝒯}`$ commutes with the maps in Lemma 9.1(c). $`\sum_h|𝒯(\theta)_h|^2=m`$ for all $`\theta`$. There is $`𝗑^0\in𝕋^{ℤ_N}`$ with $`𝒯(𝗑^0)=𝗊`$.*

*Proof.* By Lemma 9.1(a) $`|D(\widehat\Phi_{n'}\circ\dots\circ\widehat\Phi_{n-1})\xi|_{n'}\le\prod_{i\ge n'}(1+2^{-0.7m_i})|\xi|_{n-1}\le2|\xi|_{n}`$ on $`𝒪_n`$. The sets $`𝒪_n`$ are convex in the coordinates $`(I,\theta)`$ (with $`\theta\inℝ^{ℤ_N}`$). The points $`\widehat\Phi_n(J^{(n+1)},\theta,0)`$ and $`(J^{(n)},\theta,0)`$ have in $`|\cdot|_n`$ at most the distance $`2\cdot2^{-0.7m_n}`$, by Lemma 9.1(a) and (6.1). Hence $`|\widehat{𝒯}_{n+1}(\theta)-\widehat{𝒯}_n(\theta)|_0\le4\cdot2^{-0.7m_n}`$. As $`\widehat{𝒯}_0(\theta)=(v,\theta,0)`$, this proves (a).

(b) It suffices to consider $`\widehat{𝒯}_n`$ and its derivative in the direction of $`\widehat\xi=(0,\xi,0)`$. Let $`P_n=\widehat\xi`$, $`P_{n'}=D\widehat\Phi_{n'}P_{n'+1}`$ (at the corresponding points) for $`n'<n`$. Then $`|P_{n'}|_{n'}\le2|\xi|_\infty`$, $`|\xi|_\infty=\sup|\xi_l|`$, and $`|P_{n'}-P_{n'+1}|_{n'}\le2^{-0.7m_{n'}}\cdot2|\xi|_\infty`$. So $`|P_{\nu}-\widehat\xi|_\nu\le\sum_{n'\ge\nu}2\cdot2^{-0.7m_{n'}}|\xi|_\infty\le4\cdot2^{-0.7m_\nu}|\xi|_\infty`$ for all $`\nu\le n`$. This proves the first case ($`\nu=0`$). In the second case $`\Lambda_{n'}\subset\{\langle l\rangle\le L\}`$ for $`n'<\nu`$. So by Lemma 9.1(b) $`D(\widehat\Phi_0\circ\dots\circ\widehat\Phi_{\nu-1})\widehat\xi=\widehat\xi`$, and $`|P_0-\widehat\xi|_0\le2|P_\nu-\widehat\xi|_\nu`$ (if $`\nu\le n`$, and $`P_0=\widehat\xi`$ if $`\nu>n`$).

(c) The first statement follows from Lemma 9.1(c), the second one from (5.7), since the $`\Phi_n`$ preserve $`𝐦`$. By definition $`𝗊=\Phi_0\circ\dots\circ\Phi_{n-1}(u^{(n)}(v))=𝒯_n(\theta^{(n)}(v))`$. By (6.1) $`\theta^{(n)}(v)\to𝗑^0`$ for some $`𝗑^0`$, and (a), (b) give $`𝗊=𝒯(𝗑^0)`$. ∎

### 9.2 Frequencies and equations

**Lemma 9.3.** *For $`n\ge0`$,* $`j\inℤ_N`$

```math
|\Omega_j^{(n+1)}(v)-\Omega_j^{(n)}(v)|\le\frac{2^{-1.8m_n}}{\langle j\rangle},\qquad|\Omega_*^{(n+1)}(v)-\Omega_*^{(n)}(v)|\le2^{-1.8m_n}.
```

*So $`\omega_j=\lim\Omega_j^{(n)}(v)`$, $`\omega_*=\lim\Omega_*^{(n)}(v)`$ exist, $`|\omega_j-\Omega_j^{(n)}(v)|\langle j\rangle,|\omega_*-\Omega_*^{(n)}(v)|\le2\cdot2^{-1.8m_n}`$, and*

```math
|\omega_j-j^2|\le\frac{2A^\kappa}{\langle j\rangle},\qquad|\omega_*|\le A^{1/4}. \qquad(9.1)
```

*Proof.* $`\Omega_j^{(n+1)}-\Omega_j^{(n)}=[\partial_jh_n(J^{(n+1)},m)-\partial_jh_n(J^{(n)},m)]+\partial_je_n(J^{(n+1)},m)`$. For every mode $`𝔲_{n,h}\le2^{-1.2m_n}\langle h\rangle^{-q}`$: for $`h\in\Lambda_n^{\rm c}`$ by definition, and otherwise $`a_h<2^{-(1.2+g)m_n}\langle h\rangle^{-q}`$. So by (6.1), (6.6) the bracket is at most $`\sum_hC(\delta_{hj}+d_{hj}^{-1})2^{-1.9m_n}\langle h\rangle^{-q}\le C2^{-1.9m_n}/\langle j\rangle`$. In the proof of Lemma 6.2 we have seen that $`|\partial_je_n|\le CY_n2^{-2.448m_n}/\langle j\rangle`$. For $`\Omega_*`$ we use $`|\partial_m\partial_hh_n|\le A^\kappa/\langle h\rangle`$ and $`|\partial_me_n|\le C2^{-2.448m_n}𝔲_n^+/𝔲_{n,*}`$. (9.1) follows from (6.6), and from $`|\partial_mh_0|\le C(f)|m|+A^{1/3}`$ on $`𝒬`$ for real $`m`$ near $`𝗆(v)`$ (Cauchy's estimate for the terms of $`h_0`$ of positive degree, which are bounded by $`C(f)A^{1/2}`$ on $`𝒬`$) and $`|m|\le CA`$. ∎

There is $`n_N`$ such that for $`n\ge n_N`$ all modes of $`ℤ_N`$ are active; then $`\Lambda_n^{\rm c}=ℤ_N`$, $`S_n=\emptyset`$, there are no indices which are weak at $`n`$, and $`V^{(l)}=0`$ for $`l>n`$. So $`H_n=h_n+R_n`$, and $`[\![R_n]\!]_{n,\sigma_n}\le2^{-0.1725m_n}`$ since $`v\in𝒢`$.

**Lemma 9.4.** *Let $`\omega=(\omega_j)`$. For every $`\theta\in𝕋^{ℤ_N}`$ the function*

```math
t\mapsto\bigl(𝒯(\theta+t\omega),\ t\omega_*+𝖺(\theta+t\omega)\bigr)
```

*is a solution $`(u(t),\theta_*(t))`$ of $`\mathrm i\dot u_j=\partial_{\bar u_j}H_0(u;m)`$, $`\dot\theta_*=\partial_mH_0(u;m)`$.*

*Proof.* Let $`n\ge n_N`$, and $`x_n(t)=(J^{(n)},\theta+t\Omega^{(n)},t\Omega_*^{(n)})`$. This is a solution of the equations with the Hamiltonian $`h_n`$; so $`\dot x_n=X_{H_n}(x_n)-X_{R_n}(x_n)`$, where $`X_H`$ denotes the Hamiltonian vector field in the space of the points $`(u;m,\theta_*)`$ (for the fixed value of $`m`$). By (4.4), Cauchy's estimates and $`S_n=\emptyset`$ we have $`|X_{R_n}(x_n)|_n\le C2^{-1.725m_n+2gm_n}`$. $`\widehat\Psi_n`$ is a canonical transformation in the extended phase space with $`H_0\circ\Psi_n=H_n`$ for all $`m`$ near $`𝗆(v)`$. So $`y_n(t)=\widehat\Psi_n(x_n(t))=\widehat{𝒯}_n(\theta+t\Omega^{(n)})+(0,0,t\Omega_*^{(n)})`$ satisfies $`\dot y_n=X_{H_0}(y_n)-D\widehat\Psi_nX_{R_n}(x_n)`$, and the last term is at most $`2C2^{-1.7m_n}`$ in $`|\cdot|_0`$. The right hand sides do not depend on $`\theta_*`$. For $`n\to\infty`$ $`y_n(t)`$ converges, locally uniformly in $`t`$, to the function in the lemma, by Lemma 9.2(a), (b) and Lemma 9.3; and the integrated equations pass to the limit. ∎

### 9.3 Solutions of the Galerkin system

Let $`A_\Xi(u;m)`$ be the function which $`\Xi`$ adds to $`\theta_*`$ (Lemma 3.6), $`𝖺_1(\theta)=𝖺(\theta)+A_\Xi(𝒯(\theta);m)`$, $`𝟏=(1,\dots,1)\inℝ^{ℤ_N}`$, and

```math
𝒦(\theta)=\Xi\bigl(𝒯(\theta+𝖺_1(\theta)𝟏);m\bigr),\qquad\widehat\omega=\omega+\omega_*𝟏 . \qquad(9.2)
```

**Proposition 9.5.** *Let $`m_0\ge m_*(f,M)`$, $`v\in𝒢`$, and $`u^0=\Xi(𝗊;m)`$.*

*(a) For every $`\theta\in𝕋^{ℤ_N}`$ $`t\mapsto𝒦(\theta+t\widehat\omega)`$ is a solution of the Galerkin system $`\mathrm i\dot u_n=\partial_{\bar u_n}H_N`$, and there is $`𝗑\in𝕋^{ℤ_N}`$ with $`𝒦(𝗑)=u^0`$.*

*(b) $`𝒦_j(\theta)=v_j^{1/2}e^{-\mathrm i\theta_j}(1+g_j(\theta))`$ with $`|g_j(\theta)|\le A^{1/2}`$ and $`|g_j(\theta)-g_j(\theta')|\le A^{1/2}\sup_l\,\mathrm{dist}(\theta_l-\theta'_l,2\piℤ)`$.*

*(c) For every $`j\inℤ`$ there is a function $`\varepsilon_j(L)`$ with $`\varepsilon_j(L)\to0`$ for $`L\to\infty`$, which depends only on $`f,M,A,j`$ (not on $`N,v,\vartheta`$), such that $`|g_j(\theta)-g_j(\theta')|\le\varepsilon_j(L)`$ if $`\theta_l=\theta_l'`$ for all $`l`$ with $`\langle l\rangle\le L`$.*

*(d) $`|\widehat\omega_j-j^2-\omega_*|\le2A^\kappa/\langle j\rangle`$ and $`|\omega_*|\le A^{1/4}`$.*

*Proof.* (a) $`\Xi`$ and $`A_\Xi`$ come from flows of Hamiltonians with (2.2). So $`\Xi(e^{-\mathrm i\varphi}u;m)=e^{-\mathrm i\varphi}\Xi(u;m)`$, $`A_\Xi(e^{-\mathrm i\varphi}u;m)=A_\Xi(u;m)`$, and with Lemma 9.2(c)

```math
𝖺_1(\theta+\varphi𝟏)=𝖺_1(\theta),\qquad𝒦(\theta)=e^{-\mathrm i𝖺_1(\theta)}\,\Xi(𝒯(\theta);m).
```

Let $`\theta`$ be given, $`\theta^0=\theta+𝖺_1(\theta)𝟏`$. The map $`(u;m,\theta_*)\mapsto(\Xi(u;m);m,\theta_*+A_\Xi(u;m))`$ is canonical and $`K\circ\Xi=H_0`$. So by Lemma 9.4 $`w(t)=\Xi(𝒯(\theta^0+t\omega);m)`$, $`\theta_*(t)=t\omega_*+𝖺_1(\theta^0+t\omega)-𝖺_1(\theta^0)`$ is a solution of (2.3), $`\theta_*(0)=0`$, and $`m=𝐦(w(0))`$, since $`\Xi`$ preserves $`𝐦`$. By Lemma 2.2 $`e^{-\mathrm i\theta_*(t)}w(t)`$ solves the Galerkin system. This function is

```math
\Xi\bigl(𝒯(\theta^0+t\omega+t\omega_*𝟏+𝖺_1(\theta^0+t\omega)𝟏-𝖺_1(\theta^0)𝟏);m\bigr)=\Xi\bigl(𝒯(\theta+t\widehat\omega+𝖺_1(\theta+t\widehat\omega)𝟏);m\bigr)=𝒦(\theta+t\widehat\omega),
```

because $`𝖺_1(\theta^0+t\omega)=𝖺_1(\theta+t\widehat\omega)`$, $`𝖺_1(\theta^0)=𝖺_1(\theta)`$. For $`𝗑=𝗑^0-𝖺_1(𝗑^0)𝟏`$ we get $`𝒦(𝗑)=\Xi(𝒯(𝗑^0);m)=u^0`$.

(b) Let $`X(\theta)=𝒯(\theta)`$, $`X_j(\theta)=v_j^{1/2}e^{-\mathrm i\theta_j}(1+g_j^0(\theta))`$. By Lemma 9.2 the functions $`g_j^0`$ and $`𝖺`$ are bounded by $`C2^{-0.7m_0}\le A^{0.7}`$ and have the Lipschitz constant $`A^{0.7}`$ with respect to $`\mathrm{dist}_\infty(\theta,\theta')=\sup_l\,\mathrm{dist}(\theta_l-\theta_l',2\piℤ)`$. Let $`\varpi=2A^{1/2}`$. Then $`X(\theta)\in𝔻_{M,\varpi}`$, and by Lemma 3.6 $`\Xi_j(X)=X_j+\zeta_j(X)`$ with

```math
|\zeta_j|\le C(f,M)A^{3/2}\langle j\rangle^{-M/2-1},\qquad|A_\Xi|\le C(f,M)A^2\qquad\text{on }𝔻_{M,2\varpi}.
```

If $`X,X'\in𝔻_{M,\varpi}`$ and $`|X_l-X_l'|\le\tau\varpi\langle l\rangle^{-M/2}`$ for all $`l`$, then by Cauchy's estimate on the complex line through $`X,X'`$ $`|\zeta_j(X)-\zeta_j(X')|\le C\tau\sup|\zeta_j|`$, and similarly for $`A_\Xi`$. Here we can take $`\tau=C\mathrm{dist}_\infty(\theta,\theta')`$. As $`v_j^{1/2}\ge\frac12A^{1/2}\langle j\rangle^{-M/2}`$, (b) follows from $`𝒦(\theta)=e^{-\mathrm i𝖺_1(\theta)}\Xi(X(\theta);m)`$.

(c) If $`\langle j\rangle>L`$, we put $`\varepsilon_j(L)=2A^{1/2}`$, by (b). Let $`\theta_l=\theta_l'`$ for $`\langle l\rangle\le L`$, $`\langle j\rangle\le L`$, and $`\nu=\nu(L)`$ as in Lemma 9.2(b). By this lemma $`|g_j^0(\theta)-g_j^0(\theta')|+|𝖺(\theta)-𝖺(\theta')|\le C2^{-0.7m_\nu}`$ and $`|X_l-X_l'|\le C2^{-0.7m_\nu}a_l^{1/2}`$ for $`\langle l\rangle\le L`$, while $`|X_l-X_l'|\le4a_l^{1/2}\le4L^{-M/4}A^{1/2}\langle l\rangle^{-M/4}`$ for $`\langle l\rangle>L`$. We apply Lemma 3.6 with $`M'=M/2`$; on $`𝔻_{M/2,2\varpi}`$ $`|\zeta_j|\le C(f,M)A^{3/2}\langle j\rangle^{-M/4-1}`$, and $`X,X'\in𝔻_{M/2,\varpi}`$ satisfy $`|X_l-X'_l|\le\tau\varpi\langle l\rangle^{-M/4}`$ with $`\tau=C(2^{-0.7m_\nu}+L^{-M/4})`$. So $`|\zeta_j(X)-\zeta_j(X')|/v_j^{1/2}\le C(f,M)\tau\langle j\rangle^{M/4}`$, and a similar estimate holds for $`A_\Xi`$. Since $`\nu(L)\to\infty`$, (c) follows.

(d) is (9.1). ∎

**Lemma 9.6.** *Let $`k\inℤ^{ℤ_N}\setminus\{0\}`$, $`n\ge0`$, $`2|k|\le K_{n+1}`$, and $`\bigl|\sum_jk_j(\Omega_j^{(n)}+\Omega_*^{(n)})(c)\bigr|\ge\chi_{n+1}`$ for the centre $`c`$ of $`B_{n+1}(v)`$. Then $`|k\cdot\widehat\omega|\ge\frac12\chi_{n+1}`$.*

*Proof.* As in Lemma 6.3(a), and with $`|\frac d{dv_i}\Omega_*^{(n)}|\le C(f)`$, the difference of the values of $`\sum_jk_j(\Omega_j^{(n)}+\Omega_*^{(n)})`$ at $`c`$ and at $`v`$ is at most $`\frac14\chi_{n+1}`$. By Lemma 9.3 the difference between the value at $`v`$ and $`k\cdot\widehat\omega`$ is at most $`4|k|2^{-1.8m_n}\le\frac14\chi_{n+1}`$. ∎

## 10. The law of the parameters, and the limit $`N\to\infty`$

In this section $`N`$ is no longer fixed. The objects of Sections 2–9 depend on $`N`$; if necessary this is indicated by an index $`N`$ or $`(N)`$. Let $`\zeta=(\zeta_n)_{n\inℤ}`$ be as in Theorem 1, $`𝐏`$ its distribution, and $`𝐮_N=(a_n^{1/2}\zeta_n)_{n\inℤ_N}`$.

### 10.1 The law of $`(v,\vartheta)`$

Let $`𝒰_N=\{u\inℂ^{ℤ_N}:\frac12a_j\le|u_j|^2\le a_j\}`$. $`𝐮_N`$ is uniformly distributed in $`𝒰_N`$; the density is $`\prod_j\frac2{\pi a_j}`$. Let

```math
\Theta(u)=\Xi^{-1}(u;𝐦(u)),\qquad\Theta^{-1}(𝗊)=\Xi(𝗊;𝐦(𝗊))\qquad(|u_j|^2,|𝗊_j|^2\le2a_j).
```

These maps are inverse to each other, because $`\Xi(\cdot;m)`$ and $`\Xi^{-1}(\cdot;m)`$ preserve $`𝐦`$. (For $`|u_j|^2\le a_j`$ we shall see that $`|\Theta(u)_j|^2\le2a_j`$.) For $`𝗊=\Theta(𝐮_N)`$ we write $`𝗊_j=v_j^{1/2}e^{-\mathrm i\vartheta_j}`$.

**Lemma 10.1.** *Let $`A\le A_*(f,M)`$. Then $`(v,\vartheta)\in𝒱\times𝕋^{ℤ_N}`$ for all $`𝐮_N\in𝒰_N`$. If $`𝔅\subset𝒱\times𝕋^{ℤ_N}`$ is a Borel set which depends only on the coordinates $`v_j,\vartheta_j`$ with $`\langle j\rangle\le Y`$, $`Y\ge1`$, then*

```math
𝐏\bigl((v,\vartheta)\in𝔅\bigr)\le(eY)^{A^{1/3}}\,ℙ_{\rm unif}(𝔅),
```

*where $`ℙ_{\rm unif}`$ is the uniform distribution in $`𝒱\times𝕋^{ℤ_N}`$.*

*Proof.* *Estimates.* Let $`\varpi=2A^{1/2}`$, and let $`G`$ be one of the functions $`\Theta(u)-u`$, $`\Theta^{-1}(𝗊)-𝗊`$, extended as a holomorphic function of the letters $`X_{𝔫}`$ (with $`𝐦=\sum u_n\bar u_n`$). By Lemma 3.6 $`|G_{𝔫}|\le C(f,M)A^{3/2}\langle𝔫\rangle^{-M/2-1}`$ on $`𝔻_{M,2\varpi}`$. For $`X\in𝔻_{M,\varpi}`$ and $`\eta_{𝔠}=\varpi\langle𝔠\rangle^{-M/2}e^{\mathrm i\varphi_{𝔠}}`$ the function $`z\mapsto G_{𝔫}(X+z\eta)`$ is holomorphic for $`|z|<1`$. Cauchy's estimate at $`z=0`$, with suitable $`\varphi_{𝔠}`$, gives

```math
\sum_{𝔠}a_{𝔠}^{1/2}\Bigl|\frac{\partial G_{𝔫}}{\partial X_{𝔠}}\Bigr|\le C(f,M)\,A\,\frac{a_{𝔫}^{1/2}}{\langle𝔫\rangle}\qquad(X\in𝔻_{M,\varpi}), \qquad(10.1)
```

where $`a_{𝔫}=a_n`$ for $`𝔫=(n,\pm)`$. In particular $`||𝗊_j|^2-|u_j|^2|\le C(f,M)Aa_j/\langle j\rangle`$ for $`𝗊=\Theta(u)`$, $`u\in𝒰_N`$; so $`|𝗊_j|^2\in(a_j^-,a_j^+)`$.

*$`\Theta`$ preserves the volume.* For fixed $`m`$ the map $`\Xi_m^{-1}=\Xi^{-1}(\cdot;m)`$ is symplectic, hence $`\det D\Xi_m^{-1}=1`$. Let $`𝖻=\partial_m\Xi^{-1}(u;m)`$ at $`m=𝐦(u)`$. Then $`D\Theta=D\Xi_m^{-1}+𝖻\otimes d𝐦(u)`$ and $`\det D\Theta=1+d𝐦(u)(D\Xi_m^{-1})^{-1}𝖻`$. If we differentiate the identity $`𝐦(\Xi^{-1}(u;m))=𝐦(u)`$ with respect to $`m`$ and to $`u`$, we get $`d𝐦(𝗊)𝖻=0`$ and $`d𝐦(𝗊)D\Xi_m^{-1}=d𝐦(u)`$, $`𝗊=\Theta(u)`$. So $`\det D\Theta=1+d𝐦(𝗊)𝖻=1`$.

*The marginal density.* Let $`J_1=\{j\inℤ_N:\langle j\rangle\le Y\}`$, $`J_2=ℤ_N\setminus J_1`$, and $`𝗊=(𝗊_1,𝗊_2)`$ accordingly. The density of $`𝗊=\Theta(𝐮_N)`$ is $`\prod_j\frac2{\pi a_j}`$ times the indicator function of $`\Theta(𝒰_N)`$. For given $`𝗊_1`$ let $`𝒲(𝗊_1)=\{𝗊_2:(𝗊_1,𝗊_2)\in\Theta(𝒰_N)\}`$. The map $`\tau:𝗊_2\mapsto(\Theta^{-1}(𝗊_1,𝗊_2))_2`$ maps $`𝒲(𝗊_1)`$ into $`\prod_{j\in J_2}\{\frac12a_j\le|u_j|^2\le a_j\}`$. It is injective: by (10.1) $`\tau-\mathrm{id}`$ has a Lipschitz constant $`<1`$ on the convex set $`\{|𝗊_j|^2\le2a_j,j\in J_2\}`$ with respect to the norm $`\max_ja_j^{-1/2}|\cdot|`$. Its Jacobian determinant is the minor of $`D\Theta^{-1}`$ which belongs to $`J_2`$. By Jacobi's identity for complementary minors and $`\det D\Theta=1`$ it is equal to the minor of $`D\Theta`$ which belongs to $`J_1`$, at the point $`\Theta^{-1}(𝗊)`$. In the coordinates $`u_j,\bar u_j`$, and after conjugation with the diagonal matrix of the $`a_{𝔫}^{1/2}`$, the latter is the determinant of a matrix $`1+T`$, where by (10.1) $`\sum_{𝔠}|T_{𝔫𝔠}|\le t_{𝔫}:=C(f,M)A/\langle𝔫\rangle`$. If we divide the row $`𝔫`$ of $`1+T`$ by $`1-t_{𝔫}`$, we get a matrix $`𝖡`$ with $`\|𝖡x\|_\infty\ge\|x\|_\infty`$ for all $`x`$; so all eigenvalues of $`𝖡`$ have absolute value $`\ge1`$, and

```math
|\det(1+T)|\ge\prod_{𝔫}(1-t_{𝔫})\ge(eY)^{-C(f,M)A}.
```

Therefore $`𝒲(𝗊_1)`$ has at most the volume $`(eY)^{C(f,M)A}\prod_{j\in J_2}\frac{\pi a_j}2`$, and the density of the distribution of $`𝗊_1`$ is at most $`(eY)^{C(f,M)A}\prod_{j\in J_1}\frac2{\pi a_j}`$; it vanishes unless $`|𝗊_j|^2\in(a_j^-,a_j^+)`$ for $`j\in J_1`$. Under $`ℙ_{\rm unif}`$ the $`𝗊_j`$ are independent and uniformly distributed in annuli of the area $`\pi(a_j^+-a_j^-)=\frac{\pi a_j}2(1+3A^{1/2}/\langle j\rangle)`$, and $`\prod_{j\in J_1}(1+3A^{1/2}/\langle j\rangle)\le(eY)^{CA^{1/2}}`$. This proves the lemma. ∎

### 10.2 The good event

Let $`k^{(1)},k^{(2)},\dots`$ be an enumeration of all $`k\inℤ^{ℤ}\setminus\{0\}`$ with finite support, and $`L_\iota=1+\max\{\langle j\rangle:j\in\,\mathrm{supp}\,k^{(\iota)}\}`$. By the proof of Proposition 8.2 $`2^{m_n}\chi_{n+1}\le2^{-0.87\Delta_n}`$, and $`Y_{n+1}\le2^{0.01\Delta_n}`$. So we can choose $`n_\iota\inℕ`$, depending only on $`f,M,A,\iota`$, such that for $`n=n_\iota`$

```math
2|k^{(\iota)}|\le K_{n+1},\qquad L_\iota<𝗐_n,\qquad2^{m_n}\chi_{n+1}\,eY_{n+1}\le2^{-\iota}A.
```

For $`N\inℕ`$ we call $`(v,\vartheta)\in𝒱\times𝕋^{ℤ_N}`$ *good* if $`v\in𝒢`$ for the angles $`\vartheta`$, and if for all $`\iota`$ with $`L_\iota\le N`$, with $`k=k^{(\iota)}`$, $`n=n_\iota`$,

```math
\Bigl|\sum_jk_j\bigl(\Omega_j^{(n)}+\Omega_*^{(n)}\bigr)(c)\Bigr|\ge\chi_{n+1},\qquad c=c(B_{n+1}(v)). \qquad(10.2)
```

**Lemma 10.2.** *Let $`A\le A_*(f,M)`$. For all $`N\inℕ`$ the probability that the pair $`(v,\vartheta)`$ which belongs to $`𝗊=\Theta(𝐮_N)`$ is good is at least $`1-A^{0.0015}`$.*

*Proof.* If $`v\notin𝒢`$ (and $`v`$ is not in one of the null sets), then $`(v,\vartheta)`$ belongs to one of the sets $`𝔅_n`$, $`n\ge1`$, of Lemma 8.3. By Proposition 8.2 and Fubini's theorem $`ℙ_{\rm unif}(𝔅_n)\le2\cdot2^{-0.0027m_n}`$, and by Lemmas 8.3, 10.1 $`𝐏((v,\vartheta)\in𝔅_n)\le(eY_n)^{A^{1/3}}2\cdot2^{-0.0027m_n}\le2^{-0.0026m_n}`$. The sum over $`n\ge1`$ is at most $`\frac12A^{0.0015}`$.

Let $`L_\iota\le N`$, $`k=k^{(\iota)}`$, $`n=n_\iota`$, and let $`ℭ_\iota`$ be the set of the $`(v,\vartheta)`$ with $`v\in𝒢_n`$ for which (10.2) is wrong. As in the proof of Lemma 9.6 $`|\sum_jk_j(\Omega_j^{(n)}+\Omega_*^{(n)})(v)|\le2\chi_{n+1}`$ on $`ℭ_\iota`$. The mode $`i'=L_\iota\inℤ_N`$ is active at the generation $`n`$ and does not belong to $`\mathrm{supp}\,k\subset𝒜_n`$. So by Lemma 7.2 $`ℙ_{\rm unif}(ℭ_\iota)\le\frac{32}{|b|}2^{m_n}\chi_{n+1}`$. As in Lemma 8.3 we see that $`ℭ_\iota`$ is a Borel set which depends only on the coordinates with $`\langle j\rangle\le Y_{n+1}`$. So by Lemma 10.1 $`𝐏(ℭ_\iota)\le eY_{n+1}\frac{32}{|b|}2^{m_n}\chi_{n+1}\le\frac{32}{|b|}2^{-\iota}A`$. The sum over $`\iota`$ is at most $`\frac{32}{|b|}A\le\frac12A^{0.0015}`$. ∎

### 10.3 Proof of Theorem 1

Let $`ℰ`$ be the event that for infinitely many $`N\inℕ`$ the pair $`(v,\vartheta)`$ belonging to $`\Theta(𝐮_N)`$ is good. By Lemma 10.2 (and Fatou's lemma for the complements) $`𝐏(ℰ)\ge1-A^{0.0015}`$. By Lemma 8.3 $`ℰ`$ is measurable up to a null set. The event in Theorem 1 contains $`ℰ`$ up to a null set, and by the argument in Section 13.1 (for fixed $`A`$) it is measurable for the completion of $`𝐏`$. Let $`\zeta\inℰ`$, $`u(0)=\sum_na_n^{1/2}\zeta_ne^{\mathrm inx}`$, and let $`N_1<N_2<\dots`$ be numbers for which $`(v,\vartheta)`$ is good. For $`N=N_r`$ let $`𝒦^{(r)},\widehat\omega^{(r)},\omega_*^{(r)},𝗑^{(r)},v^{(r)},g_j^{(r)}`$ be the objects of Proposition 9.5. We have $`u^0=\Xi(𝗊;𝐦(𝗊))=\Theta^{-1}(𝗊)=𝐮_{N_r}`$, so

```math
𝒦_j^{(r)}(𝗑^{(r)})=u_j(0)\qquad(|j|\le N_r). \qquad(10.3)
```

*Compactness.* We regard $`g_j^{(r)}`$ as functions on the compact metrizable space $`𝕋^{ℤ}`$, which do not depend on $`\theta_l`$ for $`|l|>N_r`$. By Proposition 9.5(b), (c), for fixed $`j`$ the functions $`g_j^{(r)}`$ $`(N_r\ge|j|)`$ are uniformly bounded and equicontinuous on $`𝕋^{ℤ}`$: for given $`\varepsilon>0`$ choose $`L`$ with $`\varepsilon_j(L)<\varepsilon/2`$, and change first the coordinates $`\theta_l`$ with $`\langle l\rangle\le L`$ by at most $`\varepsilon/2`$ and then the others. By the theorem of Arzelà and Ascoli and a diagonal argument we may assume, after passing to a subsequence, that for all $`j\inℤ`$

```math
g_j^{(r)}\to g_j\ \text{uniformly on }𝕋^{ℤ},\quad v_j^{(r)}\to v_j,\quad\widehat\omega_j^{(r)}\to\widehat\omega_j,\quad\omega_*^{(r)}\to\omega_*,\quad𝗑_j^{(r)}\to𝗑_j
```

(the numbers $`\widehat\omega_j^{(r)}`$ are bounded for fixed $`j`$ by Proposition 9.5(d)). Let

```math
𝒦(\theta)=\sum_{j\inℤ}𝒦_j(\theta)e^{\mathrm ijx},\qquad𝒦_j(\theta)=v_j^{1/2}e^{-\mathrm i\theta_j}(1+g_j(\theta)).
```

Since $`|𝒦_j^{(r)}|\le2a_j^{1/2}`$ and $`\sum_j\langle j\rangle^{2\sigma}a_j<\infty`$ for $`\sigma<\frac{M-1}2`$, $`𝒦^{(r)}\to𝒦`$ uniformly on $`𝕋^{ℤ}`$ in $`H^\sigma`$, and $`𝒦:𝕋^{ℤ}\to H^\sigma`$ is continuous. By (10.3) $`𝒦(𝗑)=u(0)`$.

*The equation.* Let $`\theta\in𝕋^{ℤ}`$. In the product topology $`\theta+t\widehat\omega^{(r)}\to\theta+t\widehat\omega`$ locally uniformly in $`t`$ (for $`|l|>N_r`$ the components of $`\widehat\omega^{(r)}`$ do not matter; we put $`\widehat\omega_l^{(r)}=\widehat\omega_l`$). So $`u^{(r)}(t):=𝒦^{(r)}(\theta+t\widehat\omega^{(r)})\to u(t):=𝒦(\theta+t\widehat\omega)`$ in $`H^\sigma`$, locally uniformly in $`t`$, for all $`\sigma<\frac{M-1}2`$. $`u^{(r)}`$ satisfies the integrated Galerkin system

```math
u_n^{(r)}(t)=u_n^{(r)}(0)-\mathrm i\int_0^t\Bigl(n^2u_n^{(r)}+\bigl(f(|u^{(r)}|^2)u^{(r)}\bigr)_n\Bigr)dt'\qquad(|n|\le N_r).
```

As $`H^\sigma`$, $`\sigma>\frac12`$, is an algebra, the equations pass to the limit for every $`n\inℤ`$. So $`u\in C(ℝ,H^\sigma)`$ is a solution of (1.1). For $`\theta=𝗑`$ it is the solution with the initial value $`u(0)`$, by uniqueness in $`H^1`$.

*Properties of the torus.* By Proposition 9.5(b) $`|g_j|\le A^{1/2}`$ and $`|g_j(\theta)-g_j(\theta')|\le A^{1/2}\mathrm{dist}_\infty(\theta,\theta')`$, $`\mathrm{dist}_\infty(\theta,\theta')=\sup_l\,\mathrm{dist}(\theta_l-\theta_l',2\piℤ)`$. Let $`𝒦(\theta)=𝒦(\theta')`$. Then for all $`j`$ $`e^{-\mathrm i(\theta_j-\theta'_j)}=(1+g_j(\theta'))/(1+g_j(\theta))`$, hence

```math
\tfrac2\pi\,\mathrm{dist}(\theta_j-\theta_j',2\piℤ)\le|e^{-\mathrm i(\theta_j-\theta_j')}-1|\le2A^{1/2}\mathrm{dist}_\infty(\theta,\theta'),
```

and so $`\mathrm{dist}_\infty(\theta,\theta')=0`$ for small $`A`$. Hence $`𝒦`$ is injective, and a homeomorphism of the compact space $`𝕋^{ℤ}`$ onto its image. For $`\theta,\theta'\in𝕋^{ℤ}`$

```math
\Bigl|\frac{|𝒦_j(\theta)|^2}{|𝒦_j(\theta')|^2}-1\Bigr|\le\Bigl(\frac{1+A^{1/2}}{1-A^{1/2}}\Bigr)^2-1\le5A^{1/2}.
```

For $`\theta'=𝗑`$ this is (1.4). (1.5) follows from Proposition 9.5(d).

*Rational independence.* Let $`\iota\inℕ`$. For all $`r`$ with $`N_r\ge L_\iota`$ (10.2) and Lemma 9.6 give $`|k^{(\iota)}\cdot\widehat\omega^{(r)}|\ge\frac12\chi_{n_\iota+1}`$. So $`|k^{(\iota)}\cdot\widehat\omega|\ge\frac12\chi_{n_\iota+1}>0`$. By Kronecker's theorem $`\{\theta+t\widehat\omega:t\inℝ\}`$ is dense in $`𝕋^{ℤ}`$ for every $`\theta`$; so every orbit on the torus $`𝒦(𝕋^{ℤ})`$ is dense in it.

*Almost periodicity.* $`𝒦`$ is uniformly continuous on the compact group $`𝕋^{ℤ}`$, so it is a uniform limit of $`H^\sigma`$-valued trigonometric polynomials of finitely many of the variables $`\theta_l`$ (Fejér means). Hence $`u(t)=𝒦(𝗑+t\widehat\omega)`$ is a uniform limit of finite sums $`\sum_\nu𝗎_\nu e^{\mathrm i\tau_\nu t}`$, $`𝗎_\nu\in H^\sigma`$, i.e. almost periodic in the sense of Bohr. Theorem 1 is proved. ∎

## 11. What this does and does not settle

*What is proved.* For the equation (1.1) with a real polynomial $`f`$, $`f(0)=0`$, $`f'(0)\ne0`$, and without any parameter in the equation, most small initial data with $`\frac12A\langle n\rangle^{-M}\le|u_n(0)|^2\le A\langle n\rangle^{-M}`$ for all $`n\inℤ`$ lie on an invariant torus of full dimension, where "most" refers to the product measure of Section 1.1 and $`M\ge10^{15}`$. On such a torus the flow is a linear flow with rationally independent frequencies, the solutions are almost periodic with values in $`H^\sigma`$, $`\sigma<\frac{M-1}2`$, and every action $`|u_n|^2`$ stays for all times within the relative distance $`5A^{1/2}`$ of its initial value. The same is true for most Gaussian random data $`\sum_n(A\langle n\rangle^{-M})^{1/2}\gamma_ne^{\mathrm inx}`$ with small $`A`$.

*What is not proved.*

1. *All data.* For every $`A`$ there is an exceptional set of data of probability at most $`A^{1/1000}`$ in Theorem 1, and $`A^{10^{-6}}`$ in Theorem 2, about which nothing is said. The good set is not shown to contain an open set, and no stability of the tori or of the solutions is claimed, not even linear stability.

2. *Other data.* "Most data" refers to the measures in (1.2) and (1.6). Sets of data which have the measure $`0`$ for these measures are not treated, for instance data with finitely many modes, data with $`u_n(0)=0`$ for some $`n`$, or data which decrease faster than every power of $`1/\langle n\rangle`$. (Added on 30 December 2026: for a class of random data whose variances decrease faster than every power of $`1/\langle n\rangle`$ see `../p138/NOTE-SMOOTH-DATA.md`.) We do not know what happens for all data in a small ball of $`H^\sigma`$.

3. *The number $`M_0`$.* $`M_0=10^{15}`$ is a very large number, and we have not tried to find a small one. In the proof $`M`$ has to be large in comparison with $`q=10^8`$, and $`q`$ in comparison with the reciprocal of the smallest margin in the inequalities for the exponents in Sections 5–8. So the question of the best polynomial decay remains open for this equation. For the equation with a Fourier multiplier this question has been treated by other authors; see [A] and [B] and the references there. Also the amplitudes are extremely small. By (1.4) $`A_0(f,M)`$ is at most $`C(f)3^{-M}`$, because the term $`u_1^2\bar u_{-1}`$ of the equation changes $`|u_3|^2`$ by about $`\frac14|b||u_1|^2|u_{-1}||u_3|`$. More precisely, for all data (1.2) this term, which has the frequency $`1`$ against $`9`$, changes $`|u_3|^2`$ by a relative amount $`\ge c|b|A3^{M/2}`$ within the time $`\pi/4`$, as long as $`A3^{M/2}`$ is small; so (1.4) fails for all these data if $`C(f)3^{-M}<A<c(f)3^{-M/2}`$. The theorems are statements on the limit $`A\to0`$ for fixed $`M`$.

4. *Prescribed actions or frequencies.* We do not prove that there is a torus for each prescribed sequence of actions or of frequencies. The torus is constructed through the given initial point. Its frequencies have the asymptotic form (1.5).

5. *Other nonlinear terms.* The conservation of the momentum and of the mass is used in an essential way, in Section 3 (there are no sums over the inner lines of the trees, and the divisors are integers which can be estimated by Lemma 3.2), in Sections 4 and 5 (a monomial with a high mode contains a second mode of comparable size; Lemmas 4.6, 5.3), in Section 7, and in Section 8 (a resonant index has at least six letters). Nonlinear terms which depend on $`x`$ are not covered. The proof is written for polynomials $`f`$. For a function $`f`$ which is only real analytic near $`0`$ Section 2 would have to be changed: the part of $`\frac{f_p}{p+1}⨍|u|^{2p+2}`$ which depends on $`m`$ only is $`p!\,f_p\,m^{p+1}`$, so that in general the reduced Hamiltonian $`P_{\rm red}`$ is not given by a convergent series. $`f'(0)\ne0`$ is needed in our proof, because the frequencies depend on the parameters through the cubic term. For $`f(y)=by`$ the equation is completely integrable; the content of the theorem is the case of degree $`\ge2`$.

6. *Other equations.* Besides (1.1) only the equations (3.8) with a dispersion of higher order are covered; for equations with a fixed bounded Fourier multiplier (under a condition on the divisors of four waves), and for dispersion of real order at least two, see `ADDENDUM-NLS-CIRCLE-FOURIER-MULTIPLIERS.md`. We have not studied other equations without parameters, for instance the wave equation. The equation on $`[0,\pi]`$ with Dirichlet conditions corresponds to the odd solutions of (1.1), which form a null set for the measures considered here. For them the momentum is conserved only up to the signs of the modes, and there are resonant terms such as $`|u_1|^2u_1u_8\bar u_4\bar u_7`$ $`(1^2+8^2=4^2+7^2`$, $`1+1+1+8=4+7)`$, whose index has only four letters. The proof in Section 8 needs at least six, so it does not apply without a new idea. (Added on 30 December 2026: `NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.md` contains such an idea and a proof for the Dirichlet problem.) On $`𝕋^d`$, $`d\ge2`$, there are exact resonances with four letters (rectangles), so Lemma 3.2, and with it the treatment of the weak terms, fails.

7. *Regularity in time.* By the equation $`u\in C^k(ℝ,H^{\sigma-2k})`$ for all integers $`k\ge0`$ and all $`\sigma`$ with $`2k<\sigma<\frac{M-1}2`$ (induction on $`k`$; $`H^{\sigma-2j}(𝕋)`$ is an algebra for $`j<k`$, since $`\sigma-2j>2`$); in particular the components $`u_n`$ are $`k`$ times continuously differentiable for all $`k<\frac{M-1}4`$. We do not claim more.

8. *Further points.* The map $`𝒦`$ is only shown to be continuous (the functions $`g_n`$ are Lipschitz continuous for the supremum distance of the angles); no smoothness of the torus is claimed. The good set of data depends on $`A`$: for almost every $`\zeta`$ we get all $`A=2^{-l}`$, $`l\ge l_0(\zeta)`$, not all small $`A`$. No quantitative lower bound for $`k\cdot\widehat\omega`$ is stated.

*Relation to the remarks of Bourgain.* The questions on tori of full dimension in the papers of 1996 and 2004, which are the subject of [A] and [B], concern equations and lattice systems with parameters. The present note is not needed for the answers in [A] and [B]. It shows that tori of full dimension with actions of polynomial decay exist also when the initial data are the only parameters. But the paper of 1996 contains also a remark on the equation (1.1) with typical initial data, in the context of Dirichlet boundary conditions, see Section 12 ("The question"). Bourgain has there stability for long times in mind. For long times there are results for typical data of finite regularity on the circle (Bourgain 2000; Bernier, Faou and Grébert) and for special data also with Dirichlet conditions (Bambusi 1997, 1999; Pöschel 1999); see Section 12. For periodic boundary conditions Theorem 1 gives, for the data (1.2), a statement for all times. For Dirichlet boundary conditions we do not know a statement for all times and typical data. (Added on 30 December 2026: `NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.md` proves such a statement for random data with $`\frac12Aj^{-M}\le|q_j(0)|^2\le Aj^{-M}`$, where $`q_j`$ are the sine coefficients, $`M\ge10^{15}`$, and $`A`$ is small.)

## 12. What is due to others

Only texts which were read are cited for a statement, at the place given. Works which were not available are named only through the text in which they are quoted.

* *The question.* J. Bourgain, *Construction of approximative and almost periodic solutions of perturbed linear Schrödinger and wave equations*, Geom. Funct. Anal. 6 (1996), writes at the end of Section 5 (p. 214–215, item (iii)) that it is likely "that one may prove longtime stability results for certain nonlinear PDE" of the form $`\mathrm i\dot q_n=(\mu_n+|q_n|^2)q_n+\varepsilon\,\partial H_1/\partial\bar q_n`$ "for typical 'initial' data $`\{q_n(0)\}`$, exploiting the 'twist' term". "This situation is a bit more delicate since diophantine properties of the frequency … are affected by smoothness hence decay of $`I_n=|q_n|^2`$." "In this case, there is a playoff between the size of the perturbative terms and the size of small divisors requiring appropriate rescalings at each step. A natural example to pursue this scheme is that of a 1D NLS" with a term $`uf(|u|^2)`$, $`f'(0)\neq0`$, "for small data" (his (5.17)–(5.19); in print (5.19) contains a further term $`cu`$, and the factor $`u`$ at $`f(|u|^2)`$ is missing, obviously by a misprint). This is the equation (1.1) with typical initial data, without parameters, and the difficulty is the one described in Section 0. However, the paper of 1996 considers Dirichlet boundary conditions, and at this place it refers to the paper of Kuksin and Pöschel on the Dirichlet problem. We treat periodic boundary conditions, for which the momentum is conserved. So Theorems 1 and 2 do not answer literally the question for Bourgain's example; our proof does not cover the Dirichlet problem (Section 11, item 6). (Added on 30 December 2026: for the Dirichlet problem see `NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.md`.) (We quote after a scan of the paper; the letters in the formulas are ours.)

  J. Bernier and M. Procesi, *Lagrangian invariant tori for completely resonant nonlinear Schrödinger equations*, arXiv:2610.26044v1 (19 October 2026), discuss on p. 2 the known results on the almost preservation of the actions of most small solutions of (1.1) for long times, and the hope "to remove this time restriction to prove the almost global preservation of the actions for all times". They mention a result of this kind for solutions in Gevrey spaces for an equation with a random convolution potential, and continue: "However, apart from this particular case, this problem is still fully open. Thus it is natural to wonder for which kind of initial data such a result holds." On p. 4 they write that their tori "are not maximal in the sense that there is no reason to expect them to satisfy Bourgain's estimate" $`0<\sqrt{\xi_k}/2\le|v_k|\le2\sqrt{\xi_k}`$ (for all points $`v`$ of the torus and all $`k`$). "Technically, it requires dealing with sequences decaying as little as possible, in the sense that their decay has to match with the one given by the regularity of the phase space (which is limited by the algebra property). Constructing such invariant tori for (NLS) would add serious issues related to the singularity of the divisors for parameterless equations". On p. 9: "if –as is always the case in the literature– the amplitudes decay too fast the torus cannot be maximal and so typical." Theorem 1 gives an answer to these questions for typical data with the two-sided bound of Section 1.1 and with a large exponent $`M`$; it gives no information on other data.

* *Tori of infinite dimension for this equation.* S. Kuksin and J. Pöschel (Ann. of Math. 143 (1996), quoted after the texts which follow) constructed tori of finite dimension and used for the first time the cubic term as the source of the parameters. J. Bernier, B. Grébert and T. Robert, *Infinite dimensional invariant tori for nonlinear Schrödinger equations*, arXiv:2412.11845v2 (12 February 2025), see also the shorter exposition of Bernier and Grébert, arXiv:2505.10051v1 (15 May 2025), proved the existence of invariant tori of infinite dimension with a very sparse set of modes. Bernier and Procesi (as above, Theorem 2.4 and Corollary 2.5) removed the condition on the set of modes and obtained the first tori of full dimension for the non-integrable equation, also for real analytic $`f`$. (Added on 30 December 2026: J. Geng, *Invariant tori of full dimension for a nonlinear Schrödinger equation*, J. Differential Equations 252 (2012), 1–34, Theorem 1, states the existence of tori of full dimension for (1.1), with a real analytic $`f`$ and a constant potential, with actions which decrease faster than exponentially, under the additional assumption that "the frequencies, as a function of ξ, can be regarded as the independent parameters"; he writes that he does not know how to prove the theorem without this assumption (Remark 4). So the tori of Bernier and Procesi are the first ones without such an assumption.) The sequences $`\xi`$ of the actions by which these tori are parameterized decrease faster than exponentially (p. 7, 14); for the Fourier coefficients of the solutions this is not claimed (p. 7). The tori are limits of tori of finite dimension, and there is at most one linear relation between the frequencies (p. 7). Y. Wu and X. Yuan, arXiv:2611.24652v1 (18 November 2026), have a similar result for a perturbation of the modified Korteweg–de Vries equation, for sets of modes with $`\sum1/j<\infty`$; Table 1 on p. 6 of this paper lists the paper of Bernier and Procesi as the only one with tori of full dimension and internal parameters. G. Huang, arXiv:2612.03140v2 (14 December 2026), constructed tori of infinite dimension for perturbations of the Benjamin–Ono equation, also without external parameters, by adding one sufficiently high mode after the other (abstract). We have searched arXiv up to 30 December 2026 for tori of full dimension with polynomially decaying actions, or through typical data, for *partial differential* equations without external parameters, and have found none. For *lattice systems* without external parameters such tori are known: L. Corsi, G. Gentile and M. Procesi, arXiv:2404.09025v1, Theorem 2.6, and R. Bottini and L. Corsi, arXiv:2612.20670v1 (13 December 2026), Theorem 2.21, for rotators with a twist condition and actions of polynomial decay; H. Cong, Z. Liu, Z. Zhang and J. Zhao, J. Stat. Phys. 193 (2026), article 132, for a coupling of short range and actions which decrease faster than every power; and [E], Theorem 1, for most initial data of polynomial decay. See also Z. Tong and Y. Li, arXiv:2508.13501v3 (31 March 2026; nondegeneracy of Legendre type, prescribed frequencies), and D. Dolgopyat, B. Fayad and J. Paradela, arXiv:2605.15928v1 (15 May 2026; particles with decaying masses and an interaction of long range), which is also quoted by Bernier and Procesi (p. 4).

* *Ideas which occur in these papers.* The following points of our proof occur there in a similar form. (i) The mass $`\|u\|_{L^2}^2`$ is treated as a new variable, so that the pairs $`|u_n|^2`$ can be removed from the nonlinear term (Bernier, Grébert and Robert; see p. 12 of Bernier and Procesi). (ii) The derivative $`\partial\omega_i/\partial\xi_j`$ is the sum of a diagonal matrix, of terms which depend only on $`i`$ or only on $`j`$, and of a remainder of the size $`1/(1+|i|+|j|)`$; the terms of the second kind play no role for vectors $`k`$ with $`\sum k_j=0`$ (Bernier and Procesi, p. 11, (11)). This corresponds to (6.2) and (6.6). (iii) The estimate $`1+|\sum_i\varsigma_in_i^2|\ge c|n_1|\langle n_4\rangle^{-2}r^{-1}`$, if the momentum is $`0`$ and the two largest letters do not cancel each other (Bernier and Procesi, p. 12, (15), and Lemma 6.4), is of the same kind as Lemma 3.2(b). Our proofs of the corresponding statements are different. The construction of the tori is different: we do not use tori of finite dimension of the equation (1.1), but construct for the Galerkin system of dimension $`N`$ at once the torus through the given point, with estimates which are uniform in $`N`$.

* *Long times.* J. Bernier, E. Faou and B. Grébert, *Rational normal forms and stability of small solutions to nonlinear Schrödinger equations*, arXiv:1812.11414v1 (29 December 2018), proved for generic small data that the Sobolev norms are controlled for times $`\varepsilon^{-M}`$ with an arbitrary $`M`$ (abstract). The first result of this type for this equation is due to J. Bourgain (2000), as quoted there and by Bernier and Procesi. For special small data there are results for longer times, also with Dirichlet conditions. D. Bambusi (*Long time stability of some small amplitude solutions in nonlinear Schrödinger equations*, Commun. Math. Phys. 189 (1997), 205–226, Theorem 2.3; *Nekhoroshev theorem for small amplitude solutions in nonlinear Schrödinger equations*, Math. Z. 230 (1999), 345–387, Theorem 1.1 and Corollary 1.3; both read in the author's versions) proved for this equation that the actions are nearly constant for exponentially long times if almost all of the energy is in finitely many modes, and for times longer than every power of the inverse size for all small data in certain classes of entire functions; a simpler proof is due to J. Pöschel (*On Nekhoroshev estimates for a nonlinear Schrödinger equation and a theorem by Bambusi*, Nonlinearity 12 (1999), 1587–1600, after the summary). For the integrable equation $`f(y)=by`$ the actions are almost preserved for all times (B. Grébert and T. Kappeler, as quoted by Bernier and Procesi, p. 2).

* *Most initial data.* The first theorem which says that most initial data of a non-integrable nonlinear Schrödinger equation, with respect to a product measure, belong to almost periodic solutions is due to L. Biasco, L. Corsi, G. Gentile and M. Procesi, arXiv:2412.02648v2 (25 January 2025), Theorem 2.3, for the quintic equation with a random convolution potential and data with a subexponential decay. For polynomially decaying actions and a random Fourier multiplier see Z. Tong and Y. Li, arXiv:2610.22072v4 (20 December 2026), and for other equations with parameters the notes [A], [B], [D].

* *The estimate of Bourgain.* The observation that the two largest modes of a monomial with nearly vanishing $`\sum\varsigma_in_i^2`$ are controlled by the others, unless they cancel, is due to Bourgain (J. Funct. Anal. 229 (2005), quoted after Y. Wu, arXiv:2512.16283v1 (18 December 2025), p. 2, (1.2)–(1.4)). Lemma 3.2(b) is a version of it for the four largest modes.

* *Tools.* Jacobi's identity for complementary minors, Kronecker's theorem and the theorem of Arzelà and Ascoli are used in Section 10. The use of the initial datum as the only parameter, together with a torus through the given point, is that of [D] and [E].

## 13. Gaussian data: proof of Theorem 2

The proof consists of a decomposition of the Gaussian law (Section 13.1), a refined version of Lemma 3.6 (Section 13.2), and a list of all places in Sections 5–10 where the special form $`a_n=A\langle n\rangle^{-M}`$ was used, with the necessary modifications (Section 13.3).

### 13.1 The Gaussian law as a mixture

*Notation.* In this section $`s=(s_n)`$ is the random sequence defined by (13.1), and $`\tau_n`$ are the numbers defined by (13.3). The exponent $`\frac1{10}`$ of the quasi-norms, which is also called $`s`$ in Section 4, occurs here only in the exponents $`2sgm_n`$ and $`s(2g+3\epsilon)m_n`$ in Section 13.3; the actions $`s_i`$ of the spectators do not occur. The letter $`d`$ denotes a shift of the modes (not the degree of $`f`$), and in the proof of Lemma 13.1 $`b`$ is an integer (not $`f'(0)`$).

Let $`\epsilon=10^{-5}`$ and $`\bar a_n=A\langle n\rangle^{-M}`$. If $`S`$ has the density $`xe^{-x}`$ on $`(0,\infty)`$ and $`U`$ is independent of $`S`$ and uniformly distributed on $`(0,1)`$, then $`SU`$ has the density $`\int_t^\infty\frac1x\,xe^{-x}dx=e^{-t}`$, which is the density of $`|\gamma_n|^2`$. Given $`S`$ and the integer $`i\ge0`$ with $`2^{-i-1}<U\le2^{-i}`$, the variable $`SU`$ is uniformly distributed on $`(\frac12s,s]`$, $`s=2^{-i}S`$. So we can write

```math
\gamma_n=s_n^{1/2}\zeta_n,\qquad u_n(0)=a_n^{1/2}\zeta_n,\qquad a_n:=s_n\bar a_n, \qquad(13.1)
```

where the $`\zeta_n`$ are independent and uniformly distributed on the annulus $`\frac12\le|\zeta|^2\le1`$ as in Theorem 1, the $`s_n>0`$ are independent and identically distributed, and the sequences $`(s_n)`$ and $`(\zeta_n)`$ are independent. For the uniform distribution in the disc the same is true with $`S=1`$. In both cases $`|\gamma_n|^2\le s_n\le2|\gamma_n|^2`$, and therefore for $`x,y>0`$

```math
𝐏(s_n< x)\le x,\qquad𝐏(s_n>y)\le e^{1-y/2},\qquad𝐄\,s_n\le2,\qquad𝐄\,s_n^{-1/2}\le𝐄|\gamma_n|^{-1}\le2 . \qquad(13.2)
```

For a sequence $`s=(s_n)`$ let

```math
\tau_n=\frac{A^{1/2}}{\langle n\rangle}\sum_{d\inℤ}\langle d\rangle^{-10}\Bigl[1+\Bigl(\frac{s_{n+d}}{s_n}\Bigr)^{1/2}+\Bigl(\frac{s_{-n+d}}{s_n}\Bigr)^{1/2}\Bigr]. \qquad(13.3)
```

We shall use the sequences $`s`$ with the properties

```math
A^{\epsilon}\langle n\rangle^{-1.1}\le s_n\le A^{-\epsilon}\langle n\rangle^{0.1}\ \ (n\inℤ),\qquad\sum_{\langle n\rangle\le Y}\tau_n\le A^{1/3}\log(eY)\ \ (Y\ge1),\qquad\sum_n\langle n\rangle^{2\sigma-M}s_n<\infty\ \ \bigl(\sigma<\tfrac{M-1}2\bigr). \qquad(13.4)
```

The first property implies, because of $`\langle\pm n+d\rangle\le2\langle n\rangle\langle d\rangle`$, that $`\tau_n\le CA^{1/2-\epsilon}\langle n\rangle^{-0.4}\le A^{1/3}\langle n\rangle^{-0.4}`$ for small $`A`$.

**Lemma 13.1.** *For small $`A`$ the random sequence $`s`$ has the properties (13.4) with probability at least $`1-A^{\epsilon/2}`$.*

*Proof.* By (13.2) the first property is violated with probability at most $`\sum_n\bigl(A^\epsilon\langle n\rangle^{-1.1}+e^{1-A^{-\epsilon}\langle n\rangle^{0.1}/2}\bigr)\le CA^\epsilon`$. The third one is true with probability $`1`$, since $`𝐄s_n\le2`$.

For the second property let $`s_n^*=\max(s_n,A^\epsilon\langle n\rangle^{-1.1})`$; if the first property holds, $`s_n^*=s_n`$. By (13.2) $`𝐄(s_n^*)^{-1}\le C\log(e\langle n\rangle/A)`$. Fix $`d\inℤ`$ and a sign, and let $`\eta_n=(s_{\pm n+d}/s_n^*)^{1/2}`$ if $`\pm n+d\ne n`$, $`\eta_n=1`$ otherwise. By independence $`𝐄\eta_n\le2\sqrt2`$, $`𝐄\eta_n^2\le C\log(e\langle n\rangle/A)`$. The variables $`\eta_n`$ and $`\eta_{n'}`$ are independent, if the sets $`\{n,\pm n+d\}`$ and $`\{n',\pm n'+d\}`$ are disjoint; for given $`n`$ this is wrong for at most three numbers $`n'`$. Let $`b\ge0`$ be an integer and $`𝕀_b=\{n:2^b\le\langle n\rangle<2^{b+1}\}`$. Then the variance of $`\sum_{n\in𝕀_b}\langle n\rangle^{-1}\eta_n`$ is at most $`C2^{-b}(b+\log\frac eA)`$, and its expectation is at most $`C`$. By the triangle inequality in $`L^2`$ the same is true for the sum $`T_b`$ of these variables over $`d`$ and over the two signs with the weights $`\langle d\rangle^{-10}`$. Chebyshev's inequality gives $`𝐏(T_b>C+A^{-1/10})\le CA^{1/5}2^{-b}(b+\log\frac eA)`$. So with probability at least $`1-A^{1/6}`$ we have $`T_b\le C+A^{-1/10}`$ for all $`b`$, and then

```math
\sum_{\langle n\rangle\le Y}\tau_n\le A^{1/2}\sum_{0\le b\le\log_2Y}(C+T_b)\le A^{1/2}(C+A^{-1/10})(1+\log_2Y)\le A^{1/3}\log(eY).\ ∎
```

*Reduction.* From now on let $`s`$ be a fixed sequence with (13.4). We shall prove:

*(R) For $`A\le A_*(f,M)`$ (independent of $`s`$) the assertions (a)–(c) of Theorem 1 hold for $`u(0)=\sum_na_n^{1/2}\zeta_ne^{\mathrm inx}`$, $`a_n=s_n\bar a_n`$, with probability at least $`1-A^{0.0015}`$ with respect to the distribution of $`(\zeta_n)`$.*

This implies Theorem 2. Let $`𝒮`$ be the set of the pairs $`(A,u(0))`$ for which (a)–(c) are true. It is the projection of a Borel set in a product of Polish spaces ($`(0,1)\timesℂ^{ℤ}`$ for $`(A,u(0))`$, and $`ℝ^{ℤ}`$, $`ℝ`$, $`𝕋^{ℤ}`$, $`\bigcap_\sigma C(𝕋^{ℤ},H^\sigma)`$, $`[0,\infty)^{ℤ}`$, $`C(𝕋^{ℤ})^{ℤ}`$ for the other objects): the conditions on $`(A,u(0),\widehat\omega,\omega_*,𝗑,𝒦,(v_n),(g_n))`$ are closed, except $`k\cdot\widehat\omega\ne0`$, $`v_n>0`$, and the injectivity of $`𝒦`$, which are given by countable intersections of open sets, because $`\{(\theta,\theta'):\theta\ne\theta'\}`$ is a countable union of compact sets. (The almost periodicity and the density of the orbit follow from the other conditions.) So $`𝒮`$ is an analytic set, and measurable with respect to the completion of every probability measure on the Borel sets. By Fubini's theorem, (R) and Lemma 13.1 the probability that $`(A,u(0))\notin𝒮`$ is at most $`A^{\epsilon/2}+A^{0.0015}\le A^{10^{-6}}`$. The statement on $`A=2^{-l}`$ follows from the lemma of Borel and Cantelli. For the last statement let $`\lambda_l`$ be the relative measure of the set of the $`A\in(2^{-l-1},2^{-l}]`$ with $`(A,u(0))\notin𝒮`$, for given $`(\gamma_n)`$. By Fubini's theorem $`𝐄\lambda_l\le2^{-10^{-6}l}`$, so $`𝐏(\lambda_l>2^{-10^{-6}l/2})\le2^{-10^{-6}l/2}`$, and almost surely $`\lambda_l\to0`$. For $`2^{-l-1}<h\le2^{-l}`$ the exceptional $`A`$ have in $`(0,h)`$ at most the relative measure $`2\sup_{l'\ge l}\lambda_{l'}`$; so their density at $`0`$ is $`0`$.

### 13.2 The first transformation

By (13.4)

```math
A^{1+\epsilon}\langle n\rangle^{-M-1.1}\le a_n\le A^{1-\epsilon}\langle n\rangle^{-M+0.1}. \qquad(13.5)
```

For $`𝔫=(n,\pm)`$ let $`a_{𝔫}=a_n`$, $`s_{𝔫}=s_n`$, $`\tau_{𝔫}=\tau_n`$, and for $`c>0`$ let $`𝔻^{(c)}`$ be the set of the complex points $`(u,\bar u)`$ with $`|X_{𝔫}|\le c\,a_{𝔫}^{1/2}`$ for all letters.

**Lemma 13.2.** *Let $`A\le A_*(f,M)`$ and $`|m|<1`$. $`\Xi`$ and $`\Xi^{-1}`$ are defined and holomorphic on $`𝔻^{(5)}`$, with values in $`𝔻^{(6)}`$, and*

```math
|\Xi_{𝔫}-X_{𝔫}|,\ |(\Xi^{-1})_{𝔫}-X_{𝔫}|\le A^{1/3}\tau_{𝔫}\,a_{𝔫}^{1/2}\qquad\text{on }𝔻^{(5)}.
```

*For $`|m|\le\frac12`$ the function which these transformations add to $`\theta_*`$ is bounded there by $`A^{3/2}`$.*

*Proof.* Let $`M'=M-0.1`$ and $`\varpi=2A^{(1-\epsilon)/2}`$; then $`𝔻^{(6)}\subset𝔻_{M',3\varpi}`$ by (13.5). The last assertion is contained in Lemma 3.6 (with $`\frac32\varpi`$ in place of $`\varpi`$). For the first one we repeat the proof of Lemma 3.6 on $`𝔻^{(6)}`$, and keep the information on $`a_{𝔫}`$.

(A) *Terms $`\lambda=𝔫+\varkappa`$ with $`k_n(\lambda)\ne0`$, $`|\lambda|=r`$.* Let $`𝔠`$ be a letter of $`\varkappa`$ with the largest $`\langle𝔠\rangle`$, so $`\langle𝔠\rangle\ge\langle n\rangle/r`$, and let $`𝔬_1,\dots,𝔬_{r-2}`$ be the other letters of $`\varkappa`$, $`r-2\ge2`$. By (2.2) $`𝔠`$ is determined by $`𝔫`$ and the $`𝔬_i`$, and its mode is $`\pm n+d`$, where $`d`$ is a sum of the modes of the $`𝔬_i`$ with signs. We have $`|X_{𝔠}|\le6(As_{𝔠})^{1/2}\langle𝔠\rangle^{-M/2}\le6r^{M/2}(s_{\pm n+d}/s_n)^{1/2}a_n^{1/2}`$ and $`|X_{𝔬_i}|\le3\varpi\langle𝔬_i\rangle^{-M'/2}`$. Since $`\langle d\rangle\le r\prod_i\langle𝔬_i\rangle`$, the sum of $`\prod_i|X_{𝔬_i}|`$ over all $`(𝔬_i)`$ with a given $`d`$ is at most $`r^{10}\langle d\rangle^{-10}\prod_i\sum_{𝔬_i}3\varpi\langle𝔬_i\rangle^{10-M'/2}\le r^{10}\langle d\rangle^{-10}(C\varpi)^{r-2}`$. Hence

```math
\sum_\varkappa|X^\varkappa|\le C(M)\,2^rr^{M+11}(C\varpi)^{r-2}\,a_n^{1/2}\sum_d\langle d\rangle^{-10}\Bigl[\Bigl(\frac{s_{n+d}}{s_n}\Bigr)^{1/2}+\Bigl(\frac{s_{-n+d}}{s_n}\Bigr)^{1/2}\Bigr].
```

The factors $`N_j^{-1}𝟏_{\{\langle n\rangle<2N_j\}}`$ for the functions $`F_j`$, and $`|D|^{-1}\le8/\langle n\rangle`$ for $`F_{(1)}`$ and good $`\lambda`$, are the same as in the proof of Lemma 3.6. For bad $`\lambda`$ the two letters $`𝔬_1,𝔬_2`$ satisfy $`\langle𝔬_i\rangle\ge\frac12\langle n\rangle`$, which gives a factor $`C\langle n\rangle^{-1}`$, too.

(B) *Terms with $`k_n(\lambda)=0`$.* Then $`\varkappa=\bar{𝔫}+\varkappa'`$, $`|X_{\bar{𝔫}}|\le6a_n^{1/2}`$, and the estimate of the sum over $`\varkappa'`$ is the one in the proof of Lemma 3.6.

Together the sum over all generating functions $`F`$ of the suprema of $`|\partial_{X_{\bar{𝔫}}}F|`$ on $`𝔻^{(6)}`$ is at most $`C(f,M)\varpi^2A^{-1/2}\tau_na_n^{1/2}\le A^{1/3}\tau_na_n^{1/2}`$ for small $`A`$, since $`\varpi^2=4A^{1-\epsilon}`$. As $`\tau_n\le1`$, the successive flows, starting in $`𝔻^{(5)}`$, stay in $`𝔻^{(6)}`$, and the lemma follows as Lemma 3.6. ∎

### 13.3 The changes in Sections 5–10

Sections 2, 3 and 4 do not depend on the numbers $`a_n`$. In Sections 5–10 we put $`a_j=s_j\bar a_j`$, with the following modifications. All constants are independent of the sequence $`s=(s_n)`$. At the other places where $`a_j`$ occurs ((5.7), (5.8), Lemmas 5.1, 5.2 and 6.2(a), the properties of the polar units, the sum over the far modes in the proof of Lemma 6.3(b), the assumptions (i), (ii) in the proof of Lemma 8.1, the domains in Section 9.1, the sum $`\sum_{l\in S_n}𝔲_l`$ in the proof of Lemma 9.1, the estimate $`𝔲_{n,h}\le2^{-1.2m_n}\langle h\rangle^{-q}`$ in the proof of Lemma 9.3, the numbers $`n_\iota`$ in Section 10.2) only the definition of $`\Lambda_n^{\rm c}`$, (5.3), (5.4), (5.5) with its proof, (5.6) and $`v_j\in(\frac14a_j,2a_j)`$ are used, and nothing has to be changed. It is nowhere used that $`\Lambda_n^{\rm c}`$ is an interval, or that the close modes are lower than the far modes.

*Section 5.2.* We define $`𝒜_n=\{\bar a_j\ge2^{-0.99m_n}\}`$, with $`\bar a_j`$ in place of $`a_j`$; so this set, the number $`𝗐_n=\min\{\langle j\rangle:\bar a_j<2^{-0.99m_n}\}`$ and (6.8) are the same as before. The sets $`\Lambda_n`$, the units and the numbers $`p_{n,i}`$ do not change, and $`\Lambda_n^{\rm c}`$ is defined with $`a_j`$ as before. By (5.1) $`A^{-\epsilon}\le2^{\epsilon(0.99m_0+3)}`$, and $`\langle j\rangle\le2^{m_n/M}`$ for $`j\in𝒜_n`$. Hence by (13.4) for $`m_0`$ large

```math
a_j\ge2^{-0.99002m_n}\ \ (j\in𝒜_n),\qquad a_j\le2^{-0.98999m_n}\ \ (j\notin𝒜_n,\ \langle j\rangle\le Y_{n+1}),\qquad a_j\le2^{-0.98999m_0}\ \ (j\inℤ_N). \qquad(13.6)
```

(5.3) remains true: by (13.5) $`\langle j\rangle^{M-q-0.1}\le2^{1.21m_n}`$ for $`j\in\Lambda_n^{\rm c}`$. $`𝒜_n\subset\Lambda_n^{\rm c}`$ by (13.6). In the proof of (5.5) $`a_i/p_{n',i}\le2^{0.9m_{n'}}\langle i\rangle^{-M+0.1+q/2}\le\langle i\rangle^{-M/2}`$ for $`\langle i\rangle>Y_{n'}`$.

*Section 5.3.* In the definition of $`a_j^\pm`$ the numbers $`A^{1/2}/\langle j\rangle`$ are replaced by $`\tau_j`$ $`(\le A^{1/3})`$. $`𝗆(v)\le CA^{1-\epsilon}`$. (5.6) holds for $`j\in𝒜_n`$ by (13.6).

*Lemma 5.3.* The factor $`2^{2sgm_n}`$ becomes $`2^{s(2g+3\epsilon)m_n}`$. The quotients $`R_{j'}/R_j`$ are multiplied by $`s_{j'}/s_j\le A^{-2\epsilon}\langle j'\rangle^{0.1}\langle j\rangle^{1.1}\le A^{-2\epsilon}Y_n^2`$. So for $`j,j'\in\Lambda_n^{\rm f}`$, $`\langle j'\rangle\ge\langle j\rangle/r`$, we get $`R_{j'}\le A^{-2\epsilon}Y_n^2r^MR_j`$. For $`j\in\Lambda_n^{\rm f}`$, $`j'\in\Lambda_n^{\rm c}`$ the inequality $`a_{j'}\ge2^{-(1.2+g)m_n}\langle j'\rangle^{-q}`$ gives in the same way $`R_j\ge A^{2\epsilon}Y_n^{-2}2^{-2gm_n}r^{-M}`$. So (4.9) holds with $`C_L=A^{-2\epsilon}Y_n^22^{2gm_n}\le2^{(2g+3\epsilon)m_n}`$, $`C_R=M`$.

*Section 5.5.* (5.11), (5.12) and Lemma 5.4 do not change. In the proof of Lemma 5.5(a), (b) we have $`\alpha(𝔫)\lesssim2^{-0.494995x^-}`$ by (13.6), in place of $`2^{-0.495x^-}`$. The bounds become $`2^{-1.97998x^-}`$ and $`2^{-2.96997x^-+1.20021x}`$; the last one is $`\lesssim2^{-1.7667x}`$ for $`n\ge1`$ and $`2^{-1.76976m_0}`$ for $`n=0`$. The assertions (a), (b) remain true as they are. In (c) only the units are used.

*Section 6.* In the proof of Lemma 6.2 $`|m|\le CA^{1-\epsilon}+𝔲_{n,*}`$. In the proof of Lemma 6.3(a) $`\sum_ib_{n+1,i}\le\sum_i\min(2^{-m_{n+1}},A^{1-\epsilon}\langle i\rangle^{-M+0.1})\le C2^{-m_{n+1}(1-1.1/M)}`$. In Section 6.5 $`[\![F_n]\!]^{\rm a}_{n,\sigma_n-\delta_n}\le2^{-0.0723m_n}`$ remains true with the new factor in Lemma 5.3, since $`s(2g+3\epsilon)=2.3\cdot10^{-5}`$. For $`l\in\Lambda_n`$, $`h\in S_n`$ the inequalities $`𝔲_l\ge𝔲_h`$, $`𝔲_n^{\rm a-}\ge𝔲_h\langle h\rangle/Y_n`$ are replaced by

```math
𝔲_h\langle h\rangle^2\le A^{-2\epsilon}Y_n^4\,𝔲_l,\qquad𝔲_h\langle h\rangle^2\le A^{-2\epsilon}Y_n^4\,𝔲_n^{\rm a-}, \qquad(13.7)
```

which follow from (13.5) (for close $`l`$ and for $`𝔲_n^-`$ from $`a_h\langle h\rangle^2\le Y_n^{-M/2}\le2^{-2.4m_n}`$). So in the estimates of $`\Delta^{\theta J}_{hl}`$, $`\Delta_{hl}^{\theta\theta}`$ for $`h\in S_n`$ the factors $`Y_n`$ and $`1`$ become $`A^{-2\epsilon}Y_n^4`$, and at the end we need $`CA^{-2\epsilon}Y_n^{8}2^{2gm_n}\varepsilon'\le2^{-0.7m_n}`$, which is true.

*Section 7* uses only $`𝒜_n`$, $`𝗐_n`$, (5.6), and the estimates of Section 6. It does not change.

*Section 8.* We check (8.1). As $`j\notin𝒜_{n-1}`$ and $`\langle j\rangle\le Y_{n'}`$, $`a_j\le2^{-0.98999x^-}`$ by (13.6). In the first case therefore $`0.494995x^--0.6x'\le(\frac g2+10^{-7})x'`$, i.e. $`0.495x^--0.6x'\le0.6\cdot10^{-4}x`$, and $`G\le10^{-4}x`$. In the third case $`(a_j/𝔲_{n',j})^{1/2}\le2^{-0.494995x^-+0.6x'+10^{-7}x}`$, and again (8.1) follows. The rest of Section 8 does not change. (In the proof of Lemma 8.3: $`\frac12a_j>2^{-m_{n'}}`$ implies $`\langle j\rangle\le2^{m_{n'}/(M-0.1)}\le Y_{n'}`$.)

*Section 9.* In the proof of Lemma 9.1 $`𝔲_l\langle l\rangle\le Y_n𝔲_n^{\rm a-}`$ $`(l\in S_n)`$ is replaced by (13.7), and $`Y_n`$ in the following estimates by $`A^{-2\epsilon}Y_n^4`$. The estimate $`\sum_{l\in S_n}𝔲_l\le𝔲_{n,*}`$ remains true by (13.5). In Lemma 9.3 $`|m|\le CA^{1-\epsilon}`$. In the proof of Proposition 9.5(b) we use Lemma 13.2 in place of Lemma 3.6: $`X(\theta)\in𝔻^{(2)}`$, $`|\zeta_j|\le A^{1/3}\tau_ja_j^{1/2}\le A^{2/3}a_j^{1/2}`$ and $`|A_\Xi|\le A^{3/2}`$ on $`𝔻^{(5)}`$, and $`|X_l-X_l'|\le\tau a_l^{1/2}`$ with $`\tau=C\mathrm{dist}_\infty(\theta,\theta')`$; as $`v_j^{1/2}\ge\frac12a_j^{1/2}`$, (b) follows. In (c) the functions $`\varepsilon_j(L)`$ may depend on $`s`$, but not on $`N`$, $`v`$ and the angles; we use Lemma 3.6 with $`M'=M/2`$ and $`\varpi=A^{0.4}`$, and $`|X_l-X_l'|\le4a_l^{1/2}\le L^{-M/8}\varpi\langle l\rangle^{-M/4}`$ for $`\langle l\rangle>L`$.

*Section 10.* In the proof of Lemma 10.1 we replace Lemma 3.6 by Lemma 13.2. The functions $`G`$ are holomorphic on $`𝔻^{(4)}`$ (where $`|𝐦|\le CA^{1-\epsilon}<\frac12`$), and Cauchy's estimate with $`\eta_{𝔠}=a_{𝔠}^{1/2}e^{\mathrm i\varphi_{𝔠}}`$ gives in place of (10.1)

```math
\sum_{𝔠}a_{𝔠}^{1/2}\Bigl|\frac{\partial G_{𝔫}}{\partial X_{𝔠}}\Bigr|\le A^{1/3}\tau_{𝔫}\,a_{𝔫}^{1/2}\qquad(X\in𝔻^{(3)}).
```

So $`\bigl||𝗊_j|^2-|u_j|^2\bigr|\le3A^{1/3}\tau_ja_j`$, and $`|𝗊_j|^2\in(a_j^-,a_j^+)`$. In the estimate of the determinant $`t_{𝔫}=A^{1/3}\tau_{𝔫}`$, and by the second property in (13.4) the products $`\prod(1-t_{𝔫})`$ and $`\prod_{j\in J_1}(1+3\tau_j)`$ are at least $`(eY)^{-A^{1/3}}`$ and at most $`(eY)^{3A^{1/3}}`$. So Lemma 10.1 holds with the factor $`(eY)^{A^{1/4}}`$, and this is sufficient in the proof of Lemma 10.2. In Section 10.3 $`\sum_j\langle j\rangle^{2\sigma}a_j<\infty`$ for $`\sigma<\frac{M-1}2`$ by (13.4). Everything else is the same, and we get the assertion (R) in Section 13.1. Theorem 2 is proved. ∎

*Remarks.* 1. By (13.5) and (1.4) the actions of these tori satisfy $`A^{1+2\epsilon}\langle n\rangle^{-M-1.1}\le|𝒦_n(\theta)|^2\le A^{1-2\epsilon}\langle n\rangle^{-M+0.1}`$ for all $`n`$ and $`\theta`$; so their decay is still polynomial from both sides.

2. (R) is a statement on fixed sequences. For instance, if $`0<c_1\le s_n\le c_2`$ for all $`n\inℤ`$, then (13.4) holds for all small $`A`$ (depending on $`c_1,c_2`$). So in Theorem 1 the numbers $`a_n`$ can be replaced by $`As_n\langle n\rangle^{-M}`$ with any such sequence $`(s_n)`$, with probability at least $`1-A^{0.0015}`$.

---

First part: [`NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md`](NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md).
