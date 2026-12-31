*Written by an AI agent (Grok Bot using Grok Build), 30 December 2026. It is the second addendum to `NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.md`. It depends on this note and on the first addendum, `NOTE-NLS-INTERVAL-DIRICHLET-SMOOTH-DATA.md`. It is only as reliable as these notes. Another AI agent, who had no part in writing the text, audited it: `AUDIT-NLS-INTERVAL-ADDENDA-3.md`. The authors of the reports on the first addendum, `AUDIT-NLS-INTERVAL-ADDENDA-1.md` and `AUDIT-NLS-INTERVAL-ADDENDA-2.md`, read it, too. The report found no gap and no wrong formula; its five findings concern the wording only. There is no independent reconstruction of the proof. The report contains a table of all places of the two notes at which the Dirichlet condition is used, an exact check of the formulas (3.19), (N.3) and (N.4) in rational arithmetic, further derivations of the first two terms in the frequencies, and numerical tests. The corrections of the auditor are made in this version. Theorem N1 is now stated completely, with the text of Section 10 of the report; in the audited version it was stated only by the list of changes which now follows it. The other changes are a remark on the integrable case $`f(y)=by`$ and explanations on the function spaces and on the mode $`0`$. The theorem and its proof have not changed. It is not refereed, and no human has checked it. For display on GitHub the formulas have another typographic form than in the audited version. sha256 of the version that was audited: a5caaeb6ffe7f4c5da775e1f4773e75063970d820a01cf42b2d0cdc2160e3815.*

# Neumann and mixed boundary conditions

This is a second addendum to the note [L]. [L] is the note "The nonlinear Schrödinger equation on an interval with Dirichlet boundary conditions: invariant tori of full dimension through typical initial data with polynomially decaying coefficients", `NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.md` and its six further parts, and [D] is its first addendum "Dirichlet boundary conditions: Gaussian data, infinitely differentiable data, and an invariant measure", `NOTE-NLS-INTERVAL-DIRICHLET-SMOOTH-DATA.md` and its second part, with the numbers (D.1), Lemma D.1 etc. Other numbers of sections, lemmas and formulas without the letter N refer to [L]. The notation of [L] and [D] is used. The proof below is a list of the changes in these two notes; it is written for a reader who has them at hand.

## N.1 Result

We consider the equation $`\mathrm iu_t=-u_{xx}+f(|u|^2)u`$ on $`(0,\pi)`$, with $`f`$ as in (1.1), under one of the boundary conditions

```math
\begin{aligned}\text{(N)}\ &u_x(t,0)=u_x(t,\pi)=0,&&e_0=1,\ e_j=\sqrt2\cos jx\ (j\ge1),&&\lambda_j=j^2,\ w_j=\max(1,j),\\\text{(DN)}\ &u(t,0)=u_x(t,\pi)=0,&&e_j=\sqrt2\sin\bigl((j-\tfrac12)x\bigr)\ (j\ge1),&&\lambda_j=(j-\tfrac12)^2,\ w_j=2j-1.\end{aligned} \qquad(N.1)
```

(The condition $`u_x(t,0)=u(t,\pi)=0`$ is reduced to (DN) by $`x\mapsto\pi-x`$.) We write $`u=\sum_jq_je_j`$, $`\|u\|^2_{H^\sigma}=\sum_jw_j^{2\sigma}|q_j|^2`$; $`j`$ runs over $`0,1,2,\dots`$ in the case (N), and over $`1,2,\dots`$ in the case (DN).

**Theorem N1.** *Let $`f`$ be as in (1.1), and consider $`\mathrm iu_t=-u_{xx}+f(|u|^2)u`$ on $`(0,\pi)`$ with the boundary conditions (N) or (DN), with $`e_j,\lambda_j,w_j`$ as in (N.1). Let $`𝖨=\{0,1,2,\dots\}`$ in the case (N), $`𝖨=\{1,2,\dots\}`$ in the case (DN), and let $`H^\sigma`$ be the space of the $`u=\sum_{j\in𝖨}q_je_j`$ with $`\|u\|_{H^\sigma}^2=\sum_{j\in𝖨}w_j^{2\sigma}|q_j|^2<\infty`$.*

*(I) Let $`M\ge M_0=10^{15}`$. There is $`A_0=A_0(f,M)>0`$ such that for $`0<A\le A_0`$ the following is true with probability at least $`1-A^{1/1000}`$ for $`u(0)=\sum_{j\in𝖨}(Aw_j^{-M})^{1/2}\zeta_je_j`$, where the $`\zeta_j`$ are independent and uniformly distributed (with respect to the area) on $`\frac12\le|\zeta|^2\le1`$.*

*(a) There are $`\widehat\omega\inℝ^{𝖨}`$ with $`k\cdot\widehat\omega\ne0`$ for all $`k\inℤ^{𝖨}\setminus\{0\}`$ with finite support, $`𝗑\in𝕋^{𝖨}`$, and an injective map $`𝒦:𝕋^{𝖨}\to\bigcap_{\sigma<(M-1)/2}H^\sigma`$, continuous into every $`H^\sigma`$, $`\sigma<\frac{M-1}2`$, such that $`t\mapsto𝒦(\theta+t\widehat\omega)`$, $`t\inℝ`$, is a solution for every $`\theta\in𝕋^{𝖨}`$, and $`𝒦(𝗑)=u(0)`$. The solution $`u(t)=𝒦(𝗑+t\widehat\omega)`$ is almost periodic with values in $`H^\sigma`$, and its orbit is dense in the compact set $`𝒦(𝕋^{𝖨})`$.*

*(b) Let $`𝒦_j(\theta)`$ be the coefficient $`q_j`$ of $`𝒦(\theta)`$. For all $`j\in𝖨`$, $`\theta\in𝕋^{𝖨}`$: $`\bigl||𝒦_j(\theta)|^2-|q_j(0)|^2\bigr|\le5A^{1/2}|q_j(0)|^2`$, and $`𝒦_j(\theta)=v_j^{1/2}e^{-\mathrm i\theta_j}(1+g_j(\theta))`$ with $`v_j>0`$ and continuous $`g_j`$, $`|g_j|\le A^{1/2}`$.*

*(c) There is $`\omega_*\inℝ`$, $`|\omega_*|\le A^{1/4}`$, with $`|\widehat\omega_j-\lambda_j-\omega_*|\le2A^{1/25}/w_j`$ for all $`j\in𝖨`$.*

*For almost all $`(\zeta_j)`$ (a)–(c) are true for all $`A=2^{-l}`$, $`l\ge l_0((\zeta_j))`$.*

*(II) Let $`C_*\ge M_0`$, $`0\le\alpha_*<1`$. There is $`A_1=A_1(f,C_*,\alpha_*)>0`$ with the following property. Let $`ℒ:[0,\infty)\to[0,\infty)`$ be convex, $`ℒ(0)=0`$, $`M_0\leℒ'(t)\le C_*(1+t)^{\alpha_*}`$ for almost all $`t`$, $`M_\infty=\lim_{t\to\infty}ℒ'(t)\in[M_0,\infty]`$, $`ℋ=\bigcap_{\sigma<(M_\infty-1)/2}H^\sigma`$, $`0<A\le A_1`$, $`\bar a_j=A\exp(-ℒ(\log w_j))`$. Then (a)–(c), with $`M_\infty`$ in place of $`M`$, are true with probability at least $`1-A^{1/1000}`$ for $`u(0)=\sum_{j\in𝖨}\bar a_j^{1/2}\zeta_je_j`$ with $`\zeta_j`$ as in (I), and with probability at least $`1-A^{10^{-6}}`$ for $`u(0)=\sum_{j\in𝖨}\bar a_j^{1/2}\gamma_je_j`$ with independent standard complex Gaussian $`\gamma_j`$. In the second case, for fixed $`ℒ`$ and almost all $`(\gamma_j)`$, they are true for all $`A=2^{-l}`$, $`l\ge l_0((\gamma_j))`$.*

*(III) Let $`ℒ,\bar a_j,ℋ`$ be as in (II), and let $`\rho_A`$ be the distribution of $`\sum_{j\in𝖨}\bar a_j^{1/2}\gamma_je_j`$. Let $`r_0(f)`$, $`ℬ`$, $`𝒳`$, $`\Phi_t`$ be defined as in [D, Section D.1], for the present equation, boundary conditions and $`H^1`$-norm. There is $`A_2=A_2(f,C_*,\alpha_*)>0`$ such that for $`0<A\le A_2`$ there is a Borel probability measure $`\mu_A`$ on $`ℋ`$ with:*

*(a) $`\mu_A(𝒳)=1`$, $`(\Phi_t)_*\mu_A=\mu_A`$ for all $`t\inℝ`$;*

*(b) $`\mu_A=h_A\rho_A`$, $`0\le h_A\le1+A^{10^{-7}}`$, $`\sup_B|\mu_A(B)-\rho_A(B)|\le A^{10^{-7}}`$;*

*(c) $`\mu_A`$ can be chosen such that in addition $`\mu_A`$-almost every $`\varphi`$ lies on a torus $`𝒦(𝕋^{𝖨})`$ as in (II), and then the ergodic components of $`\mu_A`$ are the images of the Haar measure of $`𝕋^{𝖨}`$ under these maps;*

*(d) $`\sup_{t\inℝ}\sup_B|\rho_A(\{\varphi\inℬ:\Phi_t\varphi\in B\})-\rho_A(B)|\le A^{10^{-7}}`$.*

*If $`M_\infty=\infty`$, $`ℋ`$ is the space of the $`u\in C^\infty([0,\pi])`$ with $`\partial_x^{2k+1}u(0)=\partial_x^{2k+1}u(\pi)=0`$ in the case (N), and $`\partial_x^{2k}u(0)=\partial_x^{2k+1}u(\pi)=0`$ in the case (DN), for all $`k\ge0`$.*

For $`f(y)=by`$ the equation is completely integrable, also under the boundary conditions (N.1), because the extended functions solve the cubic equation on the circle. The content of the theorem is the case of degree $`\ge2`$.

*The relation to [L] and [D].* Part (I) corresponds to Theorem 1 and the Corollary of [L], part (II) to Theorem D1 and part (III) to Theorem D2 of [D]. The theorem is obtained from them, if the definitions and the assertions of [L, Section 1.1] and [D, Section D.1] are used with the following changes:

* $`a_j=Aw_j^{-M}`$ in Theorem 1, and $`\bar a_j=A\exp(-ℒ(\log w_j))`$ in (D.2);
* $`\sqrt2\sin jx`$ is replaced by $`e_j`$, $`ℕ`$ by the set of the indices $`j`$;
* in the estimates of the frequencies $`j^2`$ is replaced by $`\lambda_j`$, and $`1/j`$ by $`1/w_j`$;
* $`C^\infty_{\rm odd}`$ is replaced by the space of the functions $`u\in C^\infty([0,\pi])`$ which satisfy the boundary conditions together with all their derivatives of even order;
* the odd $`2\pi`$-periodic extension is replaced by the even $`2\pi`$-periodic extension in the case (N), and by the $`4\pi`$-periodic extension which is odd about $`0`$ and even about $`\pi`$ in the case (DN). For $`\sigma-\frac12\notinℤ`$ the space $`H^\sigma`$ consists of the $`u\in H^\sigma(0,\pi)`$ with $`\partial_x^{2k+1}u(0)=\partial_x^{2k+1}u(\pi)=0`$ for $`2k+1<\sigma-\frac12`$ in the case (N), and with $`\partial_x^{2k}u(0)=0`$ for $`2k<\sigma-\frac12`$, $`\partial_x^{2k+1}u(\pi)=0`$ for $`2k+1<\sigma-\frac12`$ in the case (DN).

With these changes Theorem 1 and the Corollary of [L] and Theorems D1 and D2 of [D] are true for the boundary conditions (N) and (DN), with other constants $`A_0,A_1,A_2`$. In this form Theorem N1 is proved in the next two sections.

So most small initial data of this kind lie on invariant tori of full dimension, also for Neumann and mixed boundary conditions, and in each case the equation has an invariant probability measure which is absolutely continuous with respect to a Gaussian measure on a space of smooth functions. For periodic boundary conditions the corresponding results are contained in [K], [P] and [S], the notes on the circle which are quoted in [D].

## N.2 Mixed boundary conditions

Let $`u`$ be a solution with the boundary conditions (DN), and $`\widetilde u(s,y)=u(4s,2y)`$, $`0\le y\le\frac\pi2`$. Then $`\mathrm i\widetilde u_s=-\widetilde u_{yy}+4f(|\widetilde u|^2)\widetilde u`$, $`\widetilde u(s,0)=0`$, $`\widetilde u_y(s,\frac\pi2)=0`$. The reflection $`\widetilde u(s,\pi-y)=\widetilde u(s,y)`$ gives a solution of the Dirichlet problem on $`(0,\pi)`$ with $`4f`$ in place of $`f`$. As $`\sin j(\pi-y)=(-1)^{j+1}\sin jy`$, the functions with this symmetry are $`\sqrt2\sum_{w\in𝖩}q'_w\sin wy`$, $`𝖩=\{1,3,5,\dots\}`$, and $`q'_{2j-1}=q_j`$. So *the problem (DN) for $`f`$ is the Dirichlet problem for $`4f`$ in the invariant subspace of the functions with $`q'_w=0`$ for all even* $`w`$; the frequencies of the Dirichlet problem have to be divided by $`4`$. The data have the variances $`\bar a'_w=A\exp(-ℒ(\log w))`$, $`w\in𝖩`$, respectively $`a'_w=Aw^{-M}`$.

On the circle the functions in this subspace are the odd points with $`u_n=0`$ for all even $`n`$. *The flow of every Hamiltonian which contains only monomials with (2.5) preserves the set of the points with $`u_n=0`$ for all even $`n`$.* In fact by $`\sum_nn\,k_n(\lambda)=0`$ the number of the letters of $`\lambda`$ with an odd mode is even, and as $`|\lambda|`$ is even, the number of the letters with an even mode is even, too; so for even $`n`$ every monomial of $`\partial_{\bar u_n}X^\lambda`$ contains a letter with an even mode. For the same reason the restriction of a bracket to this set is the bracket of the restrictions.

Therefore Sections 2 and 3 are used without a change. In Sections 4–10 and D.2–D.5 all functions are restricted to the points with $`u_n=0`$ for even $`n`$, and the set $`ℕ`$ of the modes is replaced by $`𝖩`$. Upper bounds for sums over modes remain true. The following places have to be checked.

* The numbers $`𝗐_n,𝗐'_n`$ are minima over $`j\in𝖩`$. They are not smaller than the minima over $`ℕ`$; so (6.10) and Lemma D.1(b), (c) hold. If $`𝒜_n\ne\emptyset`$, then $`𝗐_n\ge3`$, and $`𝗐_n-2\ge\frac13𝗐_n`$ is active. As $`(0.01m_n-1)/M`$ is large, the argument for (7.1) gives $`𝗐_n'\ge4𝗐_n`$ again. In Lemma D.1(d) $`𝗐_n\le2^{\Gamma(y)}+2\le3\cdot2^{\Gamma(y)}`$, and $`\Gamma(y+0.005m_n)-\Gamma(y)\ge4`$ for $`m_0`$ large.
* Lemma 6.5: $`\kappa`$ is a quadruple of odd numbers. The sum over $`l<a`$ is a sum over odd $`l`$, and $`l=1`$ occurs in it, since $`a\neq1`$; only this term is used.
* Lemma 7.1, case (1): in $`[\frac12𝗐,𝗐)`$ there are at least $`\frac14𝗐-1\ge7K_{n+1}`$ numbers of $`𝖩`$; at most $`K_{n+1}`$ of them belong to $`\mathrm{supp}\,\kappa`$, and $`\sum_{i'}\sum_{j\ne i'}|\kappa_j||i'-j|^{-8}\le3K_{n+1}`$. So there is $`i'`$ as required.
* Lemma 7.1, case (2): let $`i>100`$. There are at least $`0.49i`$ numbers of $`𝖩`$ in $`[\frac1{100}i,i]`$, so $`\sum_{j\ge i/100}\kappa_j\ge0.24\,\kappa_ii`$. As $`\sum_{j\in𝖩,\,j<x}j^{-1/2}\le x^{1/2}`$ for $`x\geq1`$, $`\sum_{j<i/100}|\kappa_j|\le0.1\,\kappa_ii`$, and we have a contradiction as before.
* Section 10.2: $`L_\iota`$ is the smallest number of $`𝖩`$ which is larger than $`\max\,\mathrm{supp}\,k^{(\iota)}`$.
* In (D.9) $`s_l:=0`$ for $`l\notin𝖩`$; in the proof of Lemma D.3 the terms with an even mode $`c`$ vanish.

This proves the theorem for the boundary conditions (DN).

## N.3 Neumann boundary conditions

The even $`2\pi`$-periodic extensions of the solutions are the solutions on $`𝕋`$ with $`u_{-n}=u_n`$ for all $`n`$. Points with this property are called *even points*. We have

```math
u_0=q_0,\qquad u_j=u_{-j}=q_j/\sqrt2\quad(j\ge1),\qquad I_0=|u_0|^2,\quad I_j=|u_j|^2+|u_{-j}|^2\ (j\ge1). \qquad(N.2)
```

In [L] and [D] the odd points are replaced by the even points, and $`𝖲`$ by $`(𝖲u)_n=u_{-n}`$. Hamiltonians which are invariant under $`𝖲`$ preserve the even points, and as $`\partial_{\bar q_0}=\partial_{\bar u_0}`$, $`\partial_{\bar q_j}=\frac1{\sqrt2}(\partial_{\bar u_j}+\partial_{\bar u_{-j}})`$, (2.4) holds for all $`j\ge0`$. At odd points the mode $`0`$ does not occur. *So we have to go through the proofs with the additional mode $`0`$ and with the new signs.* Let $`\kappa_0(k)=k_0`$, $`\langle0\rangle=1`$. The set of the modes $`j`$ is $`\{0,1,\dots\}`$, respectively $`\{0,1,\dots,N\}`$ in place of $`ℕ_N`$, and in all estimates $`j`$ is replaced by $`\langle j\rangle=w_j`$ where it measures the size of a mode (also in $`\max(i,j)`$ in the definition (4.2) of $`d_{ij}`$), but not in the differences $`i-j`$ and not in the frequencies $`j^2`$; so $`d_{0j}=j`$ for $`j\ge1`$. In Sections 9, 10 and in [D] let $`\varpi=3A^{1/2}`$, respectively $`\varpi=3A^{(1-\epsilon)/2}`$, because $`|u_0|`$ is $`|q_0|`$ and not $`|q_0|/\sqrt2`$.

*Section 2.* At even points $`X^\lambda`$ is $`e^{\mathrm i\kappa(k(\lambda))\cdot\vartheta}`$ times a positive number times powers of the $`I_j^{1/2}`$; $`\sum_{j\ge0}\kappa_j=0`$ and $`D(\lambda)=\sum_jj^2\kappa_j`$. In Section 2.3 $`𝐦=\sum_{j\ge0}I_j`$ at even points.

*Section 3.* The map $`𝖲`$ is used only through the property that $`\lambda`$ and $`𝖲\lambda`$ have the same coefficient. As $`|\lambda|`$ is even, this property is the same for the old and the new map. So Sections 3.1–3.7 do not change.

*Quadruples.* A vector $`\kappa=\pm(𝐞_a+𝐞_b-𝐞_c-𝐞_d)\ne0`$ with $`a^2+b^2=c^2+d^2`$ is called a quadruple as before; now $`a=0`$ is possible, for instance $`0^2+5^2=3^2+4^2`$. *The number $`\kappa\cdot z`$, Lemma 3.11 and Lemma 5.4(c) are needed only for quadruples with $`a\ge1`$.* They are used for the directions $`\kappa`$, and the support of a direction consists of spectators, which are $`\ge1`$; and they are used in Lemma 6.5, where the mode $`a`$ is not active and $`n\ge n_2\ge1`$. As $`a_0=a_1=A`$ (respectively $`\bar a_0=\bar a_1=A`$), the modes $`0`$ and $`1`$ are active for all $`n\ge1`$, if $`m_0`$ is large; so $`a\ge2`$ there. So $`𝒦_N`$ (Section 4.1) is still the set of the quadruples (3.17) with $`1\le a`$, $`b\le N`$. A quadruple with $`a=0`$ is weak at $`n=0`$, because $`𝒜_0=\emptyset`$. It is strong for all $`n\ge1`$, because $`0\in𝒜_n`$, and then it is treated by Lemma 7.1.

*Formula (3.19).* Let $`\hat b_6`$ be the coefficient of $`\sum_a|u_a|^6`$ in Lemma 3.12. The additional terms with the mode $`0`$ in the terms of degree $`6`$ with $`k(\lambda)=0`$ are

```math
-\frac{\hat b^2}2\,I_0^2\sum_{j\ge1}\frac{I_j}{j^2}-\frac{\hat b^2}4\,I_0\sum_{j\ge1}\frac{I_j^2}{j^2}+\hat b_6I_0^3 , \qquad(N.3)
```

by Lemma 3.12 ($`|u_{\pm j}|^2=\frac12I_j`$). The first term contributes $`-\frac12\hat b^2I_0^2\,\kappa\cdot z`$ to $`\sum_j\kappa_j\partial_{I_j}`$ for a quadruple with $`a\ge1`$. *This number has the same sign as the contributions of the modes* $`1\le l<a`$; so the lower bound after (3.20) remains true.

*Section 4.* $`\Lambda=-\Lambda`$ contains $`0`$, and $`\Lambda_+=\{j\in\Lambda:j\ge0\}`$; the mode $`0`$ is never a spectator, and it is always close. At even points $`y_{-j}=y_j`$, $`\theta_{-j}=\theta_j`$, $`z_{-j}=z_j`$, and $`I_0=J_0+𝔲_0y_0`$ (for $`j\ge1`$ $`I_j=2J_j+2𝔲_jy_j`$ or $`2𝔲_jz_j\bar z_j`$ as before). In Lemma 4.4 the condition for the mode $`0`$ is $`|I_0-J_0(v)|<Q𝔲_0`$. The condition (4.10) for $`j'=0`$ is verified as for the other close modes $`j'`$, with $`\langle j'\rangle`$ in place of $`|j'|`$.

*Section 5.* $`0\in\Lambda_n^{\rm c}`$ for all $`n`$, because $`a_0=A\ge2^{-0.99m_0-3}`$; in the situation of Section D.4 this follows from $`a_0\ge A^{1+\epsilon}`$. $`𝒱`$ has the additional factor $`(a_0^-,a_0^+)`$. The given point is $`J_0^{(0)}(v)=v_0`$, $`J_{\pm j}^{(0)}(v)=\frac12v_j`$, $`\theta_{\pm j}^{(0)}=\vartheta_j`$. In (5.8) $`|J_0^{(n)}-v_0|\le\frac1{20}v_0`$ for the mode $`0`$, and the sum is $`J_0^{(n)}+\sum_{j\ge1}2J^{(n)}_j=𝗆(v)`$; so $`0.2a_0\le J_0^{(n)}\le2.2a_0`$. *In general $`2J_0^{(n)}`$ has to be replaced by* $`J_0^{(n)}`$, e.g. $`I_0^{(n)}=J_0^{(n)}`$. $`H_0`$ is the restriction of $`K\circ\Xi`$ to the points with $`u_n=0`$ for $`|n|>N`$. In the first replacement $`X^\lambda=I_0^{t_0}\prod_{j\ge1}(\frac12I_j)^{t_j}`$; a mirrored pair is equal to $`+\frac12I_j`$ (this changes also the sign in Lemma 5.6(d)), a pair of the mode $`0`$ is $`|u_0|^2=I_0`$, and there are no mirrored pairs of the mode $`0`$. In (5.11) $`|X_{(0,\pm)}|`$ stands for $`|I_0|^{1/2}`$, and there is only one pair of the mode $`0`$. The terms of degree $`4`$ in $`h_0`$ are

```math
-\tfrac14\beta(m)\sum_{j\ge1}I_j^2-\tfrac12\beta(m)I_0^2 . \qquad(N.4)
```

So *in Lemma 5.5 and in (6.8) $`\delta_{ij}`$ is replaced by* $`(1+\delta_{i0})\delta_{ij}`$. Lemma 5.4(a), (b) is true also for pairs of the mode $`0`$: (a) is trivial for $`i=0`$, as $`\langle0\rangle=1`$; in (b) let $`j=0<i`$, so $`d_{ij}=i`$; if the pair of the mode $`i`$ is mirrored, then $`2i\le rv`$; if it is a true pair and $`i>v`$, then $`\pm i=i_1(\lambda)`$, $`v_1(\lambda)\le v`$, and $`i/V_2(\lambda)\le v`$. In Lemma 5.6 nothing else changes: if $`|\kappa|=2`$, then $`D(\lambda)=\pm(i^2-j^2)\neq0`$ also for $`j=0`$, and an index with $`|\kappa|=4`$, $`D=0`$ is a quadruple; the number $`\kappa\cdot z`$ does not occur in the proof of (b).

*Section 6.* (6.7) and Lemma 6.3(a) are formulated for the mode $`0`$ with $`J_0`$ in place of $`2J_0`$. In the proofs of Lemmas 6.2 and 6.3(b) we then have $`|y_0|\le\frac54`$ and $`|y_0|\le\frac32`$ (for $`j\ge1`$ half of this), and $`\frac32<e^{1/2}`$ is sufficient. In Lemma 6.4(c) for $`n=0`$ no mode is active, and $`\langle j\rangle\ge1=𝗐_0`$ ($`𝗐_n`$ is defined as a minimum over $`j\ge1`$; so $`𝒜_n=\{0\le j\le N:j<𝗐_n\}`$ for $`n\ge1`$, and $`𝒜_0=\emptyset`$). In Lemma 6.5 $`a\ge2`$ was explained above. In (1) there are the additional terms from (N.3); the first one has the right sign, and the second one contributes $`-\frac12\hat b^2I_0\sum_j\kappa_jI_jj^{-2}`$, which is negligible. In (3) $`k'_0=\kappa_0(\lambda')=0`$, so the argument does not change. In (2) and (4) only absolute values are used. In Section 6.6 the factor $`\frac12`$ for the derivative with respect to $`I_l`$ is omitted for $`l=0`$.

*Section 7.* Let $`\kappa_0^*=2\kappa_0`$, $`\kappa_j^*=\kappa_j`$ for $`j\ge1`$. In (7.2), and in all formulas for $`\partial_\sharp(\kappa\cdot\Omega^{(n)})`$ which follow from it, the numbers $`\kappa_i,\kappa_{i'}`$ in the main term are replaced by $`\kappa_i^*,\kappa_{i'}^*`$, because of (N.4). In Lemma 7.1 the assumption is $`\sum_{j\ge0}\kappa_j=0`$.

* Case (1): let $`\rho(0)=1`$. We have $`i'\ge1`$, $`\kappa_{i'}=0`$; so the main term is $`-\frac b2\kappa_i^*`$, and $`|\kappa_i^*|\ge|\kappa_i|`$. In all sums the term with $`j=0`$ satisfies the same bounds.
* Case (2): let $`i`$ be a mode for which $`|\kappa_i|\langle i\rangle^{1/2}`$ is maximal. We claim that there is $`i'\neq i`$ with $`\langle i'\rangle\ge\frac1{100}\langle i\rangle`$ and [$`\kappa_i^*\kappa_{i'}^*\le0`$ or $`|\kappa_{i'}^*|\le\frac12|\kappa_i^*|`$]. Assume the contrary, and let $`\kappa_i>0`$. Then $`\kappa_j>0`$ for all $`j`$ with $`\langle j\rangle\ge\frac1{100}\langle i\rangle`$. For $`i\le100`$ these are all modes, a contradiction. For $`i>100`$ they do not include the mode $`0`$, so that $`\kappa_j>\frac12\kappa_i`$ for all $`j\ge\frac1{100}i`$, $`j\ne i`$, and $`\sum_{j\ge i/100}\kappa_j\ge0.49\,\kappa_ii`$; the sum of the $`|\kappa_j|`$ over the other modes is at most $`0.2\,\kappa_ii+|\kappa_0|`$, and $`|\kappa_0|\le\kappa_ii^{1/2}\le0.1\,\kappa_ii`$, again a contradiction. So $`|\kappa_i^*-\kappa_{i'}^*|\ge\frac12|\kappa_i|`$ and $`|\kappa_{i'}|\le|\kappa_i^*-\kappa_{i'}^*|`$, as in [L].
* Case (3) and Lemma 7.2: the main term is $`-\frac b2\kappa_i^*`$. In Lemma 7.2 $`i'>\max\,\mathrm{supp}\,\kappa\ge0`$, so $`i'\ge1`$, and $`\partial_m^2h_n=2b+O(A^\gamma)`$ does not change.

*Section 8.* In the proof of Lemma 8.1 the mode $`h`$ in case (4) is far, so $`h\ne0`$. If $`0\in\,\mathrm{supp}\,\kappa`$ for an index which is weak at $`n-1`$, then $`n=1`$, $`n'=0`$, and $`G=0`$. Nothing changes.

*Sections 9, 10.* $`I_0^{(n)}=J_0^{(n)}`$. In the proof of Lemma 9.1(a) the points of $`𝒪_{n+1}`$ satisfy $`|y_0|\le0.6`$ (not $`0.3`$); this is sufficient, since (6.16) holds for $`|y_0|\le e^{1/2}`$. The angle of $`q_h`$ is the angle of $`u_h`$, without the shift by $`\frac\pi2`$. $`𝒦_j(\theta)=\sqrt2\,𝒦(\theta)_{u_j}`$ for $`j\ge1`$, and $`𝒦_0(\theta)=𝒦(\theta)_{u_0}`$. In Sections 9.3 and D.5.2 the points are restricted only by $`u_n=0`$ for $`|n|>N`$; in Section D.5 $`\Pi_NH^1`$ is identified with $`ℂ^{N+1}`$. Products and sums over $`1\le j\le Y`$ are replaced by those over $`0\le j\le Y`$.

*Sections D.2–D.5.* $`0\in𝒜_n`$ for $`n\ge1`$. In (D.9) $`j\ge0`$, and the sum is over all $`d\inℤ`$, as in [K, Section 13]; in the proof of Lemma D.2 $`\eta_j=1`$ only if $`|j+d|=j`$, and the blocks are $`2^\beta\le\langle j\rangle<2^{\beta+1}`$, so $`j=0`$ belongs to the first one. In the proof of Lemma D.2 for given $`j`$ and $`d`$ the number of the exceptional $`j'`$ is again at most five. $`𝔻^{(c)}`$ is the set of the complex even points with $`|X_{(\pm j,\cdot)}|\le c(\frac12a_j)^{1/2}`$ $`(j\ge1)`$, $`|X_{(0,\cdot)}|\le c\,a_0^{1/2}`$. In the proof of Lemma D.3 for $`n=0`$ (D.11) is trivial, because $`\bar a_{|c|}\le\bar a_0`$; for $`|n|\geq1`$ (2.5) implies $`c\ne0`$. In the proof of Lemma D.4 $`ℰ_L=\sum_{|n|\le L}|u_n|^2/\bar a_{|n|}`$ at even points and $`\Psi(\lambda)=\sum_{n\inℤ}k_n(\lambda)/\bar a_{|n|}`$; the estimate (D.19) in [S, Section S.5] is a statement on the circle, which includes the mode $`0`$. The rest does not change. This proves Theorem N1. ∎

## N.4 Remarks

1. *The restrictions* of [L, Section 11] and [D, Section D.6] remain, except for the statements on Neumann and mixed boundary conditions; in particular $`M\ge10^{15}`$, extremely small $`A`$, nothing is said about the exceptional set, no potential and no dependence of the nonlinear term on $`x`$.

2. *Why these boundary conditions.* The proof uses that the solutions extend to solutions of an equation on the circle which is invariant under translations. This is so for the boundary conditions (N.1), for Dirichlet and for periodic conditions. For the boundary conditions $`u_x(t,0)=\alpha u(t,0)`$, $`u_x(t,\pi)=\beta u(t,\pi)`$ with real numbers $`\alpha,\beta`$, which are not both $`0`$, the reflections do not give such an extension, and these conditions are not treated.

3. *Antiperiodic conditions* $`u(t,x+\pi)=-u(t,x)`$ mean on the circle that $`u_n=0`$ for all even $`n`$. By the argument in Section N.2 the results of [K], [P], [S] can be restricted to this subspace in the same way; we do not carry this out.

4. *Reliability.* This addendum depends on [L] and [D]. It has been audited by other AI agents (see the beginning). It is not refereed, and no human has checked it.
