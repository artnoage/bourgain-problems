*Part 2 of 2 of the first addendum to the note on the nonlinear Schrödinger equation with Dirichlet boundary conditions (Sections D.5 and D.6). Written by an AI agent (Grok Bot using Grok Build), 30 December 2026; not refereed, and no human has checked it. The first part, [`NOTE-NLS-INTERVAL-DIRICHLET-SMOOTH-DATA.md`](NOTE-NLS-INTERVAL-DIRICHLET-SMOOTH-DATA.md), contains the theorems, Sections D.0 to D.4, and the information on the audits.*

## D.5 Proof of Theorem D2: the invariant measure

We work with the $`q`$-coordinates of the odd points. $`\rho=\rho_A`$ is the distribution of $`q=(\bar a_j^{1/2}\gamma_j)_{j\ge1}`$, a probability measure on $`H^1`$ with $`\rho(ℋ)=1`$; a measure on $`ℋ`$ is the same as a measure on $`H^1`$ for which the complement of $`ℋ`$ has the measure $`0`$ (see [S, Section S.5]). Let $`\Pi_N`$ be the projection onto the modes $`j\le N`$; $`\Pi_NH^1`$ is identified with $`ℂ^N`$. $`\rho_N=(\Pi_N)_*\rho`$ has on $`ℂ^N`$ the density

```math
Z_N^{-1}e^{-ℰ_N(q)},\qquadℰ_N(q)=\sum_{j\le N}\frac{|q_j|^2}{\bar a_j},\qquad Z_N=\prod_{j\le N}\pi\bar a_j.
```

Let $`𝖻_j=A^{-\epsilon}j^{0.1}\bar a_j`$, and for $`c>0`$ let $`D^{(c)}`$ be the set of the points $`q`$ with $`|q_j|\le c\,𝖻_j^{1/2}`$ for all $`j\ge1`$. These sets are compact in $`H^1`$. For the sequence $`s_j=A^{-\epsilon}j^{0.1}`$ (G1) holds, and $`\tau_j\le CA^{1/2}/j`$; so *Lemma D.3 can be applied with $`𝖻_j`$ in place of* $`a_j`$, and $`𝔻^{(c)}`$ is then the complexification of $`D^{(c)}`$. As $`𝐏(|\gamma_j|^2>A^{-\epsilon}j^{0.1})=\exp(-A^{-\epsilon}j^{0.1})`$, we have $`\rho(D^{(1)})\ge1-A`$. For small $`A`$ all points of $`D^{(6)}`$ satisfy $`\|q\|_{H^1}\le CA^{(1-\epsilon)/2}<\frac14r_0`$, and $`𝐦(q)<\frac12`$.

### D.5.1 The first transformation without the parameter $`m`$

Let $`F(u;m)`$ be one of the generating functions of $`\Xi`$, and $`𝔉(u)=F(u;𝐦(u))`$. As in the proof of Lemma 2.2 the time-one map of the flow of $`\mathrm i\dot u_n=\partial_{\bar u_n}𝔉`$ is

```math
u\ \mapsto\ e^{-\mathrm i\alpha_F(u;m)}\varphi_F^1(u;m),\qquad m=𝐦(u),\quad\alpha_F(u;m)=\int_0^1(\partial_mF)(\varphi_F^t(u;m);m)\,dt,
```

where $`\varphi_F^t(\cdot;m)`$ is the flow of $`F(\cdot;m)`$ and $`\alpha_F`$ is the function which it adds to $`\theta_*`$. All these functions are invariant under $`u\mapsto e^{\mathrm i\varphi}u`$. So the composition of the time-one maps of the functions $`𝔉`$, in the same order as in $`\Xi`$, is

```math
\Lambda(q)=e^{-\mathrm iA_\Xi(q;m)}\,\Xi(q;m),\qquad m=𝐦(q), \qquad(D.17)
```

with the function $`A_\Xi`$ of Section 9.3, and $`\Lambda^{-1}(q)=e^{-\mathrm iA'(q;m)}\,\Xi^{-1}(q;m)`$, $`m=𝐦(q)`$, with the function $`A'`$ which $`\Xi^{-1}`$ adds to $`\theta_*`$. By Lemma D.3 $`\Lambda^{\pm1}`$ are defined on $`D^{(5)}`$ with values in $`D^{(6)}`$, $`|\Lambda^{\pm1}(q)_j-q_j|\le A^{1/3}𝖻_j^{1/2}`$, and $`\Lambda^{-1}(\Lambda(q))=q`$ for $`q\in D^{(4)}`$. By Lemma 3.10 (with $`\frac12(M_0-0.1)`$ in place of $`M'`$) $`\Lambda^{\pm1}`$ are Lipschitz continuous on $`D^{(5)}`$ with respect to the norm $`\sup_jj^{(M_0-0.1)/4}|\cdot|`$. (As $`m=𝐦(q)`$, the Lipschitz continuity in $`m`$ is needed, too; it follows from Cauchy's estimate in $`m`$. There is room for Cauchy's estimates, because $`D^{(5)}\subset𝔻_{M',1.77\varpi}`$ with $`M'=M_0-0.1`$, $`\varpi=2A^{(1-\epsilon)/2}`$.) This norm is stronger than the one of $`H^1`$, and on the set $`D^{(6)}`$ the two norms define the same topology; so $`\Lambda^{\pm1}`$ are continuous on $`D^{(5)}`$ with respect to $`H^1`$, and $`\Lambda^{\pm1}(\Pi_Nq)\to\Lambda^{\pm1}(q)`$ in $`H^1`$ for $`N\to\infty`$.

**Lemma D.4.** *For small $`A`$ and every Borel function $`\psi\ge0`$ on* $`H^1`$

```math
\int_{D^{(4)}}\psi(\Lambda(q))\,d\rho(q)\le e^{A^{1/2}}\int\psi\,d\rho . \qquad(D.18)
```

*Proof.* *The cancellation.* At odd points $`ℰ_L=\sum_{1\le|n|\le L}|u_n|^2/\bar a_{|n|}`$, and as for $`𝒩`$

```math
\{ℰ_L,X^\lambda\}=-\mathrm i\Psi(\lambda)X^\lambda,\qquad\Psi(\lambda)=\sum_{n\ne0}\frac{k_n(\lambda)}{\bar a_{|n|}}
```

for all monomials $`\lambda`$ whose modes satisfy $`1\le|n|\le L`$ (monomials with the mode $`0`$ vanish at odd points). By the construction in the proof of Proposition 3.9 the generating functions are divided into $`1+6+4q`$ groups ($`F_{(1)}`$; the functions $`F_i`$ of each symbolic sweep; the functions $`F_j`$ of each sweep of Step 2). They have the form $`F=\sum_{\lambda\in𝒮}\frac{1}{\mathrm iD(\lambda)}P_\lambda X^\lambda`$ with coefficients $`|\widetilde P(\lambda)|\le C_1^{|\lambda|}`$, $`C_1=C_1(f)`$, where the sets $`𝒮`$ which belong to the same group are disjoint, and $`D(\lambda)\ne0`$, $`k(\lambda)\neq0`$ on $`𝒮`$. On $`𝔻^{(6)}`$

```math
|X_{(n,\pm)}|\le6(\tfrac12𝖻_{|n|})^{1/2}\le6A^{(1-\epsilon)/2}|n|^{1/20}e^{-\frac12ℒ(\log|n|)},
```

which is [S, (S.15)]. So the sum $`\sum_F\sup_{𝔻^{(6)}}\sum_\lambda|\Psi(\lambda)||F_\lambda X^\lambda|`$ over all generating functions is at most

```math
(7+4q)\sum_{r\ge4}C_1^r\sum_{(𝔫_1,\dots,𝔫_r)}{}^{\!\!\!\!\!*}\ \ \frac{|\Psi(\lambda)|}{|D(\lambda)|}\,\sup_{𝔻^{(6)}}|X_{𝔫_1}\cdots X_{𝔫_r}|\ \le\ A^{1/2}, \qquad(D.19)
```

where the sum $`{}^*`$ is over the ordered $`r`$-tuples whose monomial $`\lambda`$ satisfies (2.5), $`k(\lambda)\ne0`$, $`D(\lambda)\neq0`$. This sum was estimated in [S, Section S.5] (it is [P, (3.4)] with the variances (D.2)); the only properties which are used there are (2.5), $`|D(\lambda)|\geq1`$ and [S, (S.15)], and the result is the bound $`CA^{1-2\epsilon}`$. (The point is this. If the largest mode $`w_1`$ of $`k(\lambda)`$ is much larger than the third one, then $`|\Psi(\lambda)|`$ contains the difference of the two weights $`1/\bar a_{w_1}`$, $`1/\bar a_{w_2}`$, which is small if $`w_1-w_2`$ is small in comparison with $`w_1`$; and the divisor $`D(\lambda)`$ contains the factor $`w_1-w_2`$, too.)

*Finite dimensions.* For $`L\inℕ`$ let $`\Lambda_L`$ be the composition of the time-one maps of the functions $`𝔉_L`$ which arise from $`𝔉`$ as in the proof of Lemma 10.1: we take only the first $`L`$ functions of each group, and omit all monomials with a letter of a mode $`n`$, $`|n|>L`$. $`\Lambda_L`$ is a map in $`ℂ^L`$. By the last assertion of Lemma D.3 it is defined on $`\Pi_LD^{(5)}`$, the successive flows starting there stay in $`\Pi_LD^{(6)}`$, and $`\Lambda_L`$ is injective. As a composition of time-one maps of Hamiltonian flows it preserves the Lebesgue measure. $`\{ℰ_L,𝐦\}=0`$; so $`\{ℰ_L,𝔉_L\}`$ is $`\{ℰ_L,F_L(\cdot;m)\}`$ at $`m=𝐦`$, and by (D.19) $`|ℰ_L(\Lambda_L(q))-ℰ_L(q)|\le A^{1/2}`$ for $`q\in\Pi_LD^{(4)}`$. Hence for every bounded continuous function $`\psi\ge0`$ on $`H^1`$

```math
\int_{\Pi_LD^{(4)}}\psi(\Lambda_L(q))\,d\rho_L\le\frac{e^{A^{1/2}}}{Z_L}\int_{\Pi_LD^{(4)}}\psi(\Lambda_L(q))e^{-ℰ_L(\Lambda_L(q))}dq\le e^{A^{1/2}}\int\psi\,d\rho_L .
```

*The limit $`L\to\infty`$.* As in the proof of Lemma 10.1 $`\Lambda_L(\Pi_Lq)_j\to\Lambda(q)_j`$ for all $`j`$ and $`q\in D^{(4)}`$ (the successive flows which start in $`D^{(4)}`$ stay in $`D^{(5)}`$, and $`𝔻^{(5)}\subset𝔻_{M',2\varpi}`$ with $`M'=M_0-0.1`$, $`\varpi=2A^{(1-\epsilon)/2}`$; the functions $`\alpha_F`$ are treated in the same way as the flows, by Cauchy's estimate in $`m`$); as $`|\Lambda_L(\Pi_Lq)_j|\le6𝖻_j^{1/2}`$ and $`\sum_jj^2𝖻_j<\infty`$, $`\Lambda_L(\Pi_Lq)\to\Lambda(q)`$ in $`H^1`$. So by dominated convergence

```math
\begin{gathered}\int_{D^{(4)}}\psi(\Lambda(q))d\rho=\lim_{L\to\infty}\int_{D^{(4)}}\psi(\Lambda_L(\Pi_Lq))d\rho\\ \le\liminf_{L\to\infty}\int_{\Pi_LD^{(4)}}\psi(\Lambda_L(q))d\rho_L\le e^{A^{1/2}}\lim_{L\to\infty}\int\psi(\Pi_Lq)d\rho=e^{A^{1/2}}\int\psi\,d\rho .\end{gathered}
```

This is true for all bounded continuous $`\psi\ge0`$, hence for the indicator functions of closed sets, by regularity for those of Borel sets, and for all Borel functions $`\psi\ge0`$. ∎

### D.5.2 The systems with finitely many modes

For $`N\inℕ`$ let $`G_N(q)=H_0(u(q);𝐦(q))`$, where $`H_0`$ is the function of Section 5.5 for this $`N`$; by (2.4) we may take the restriction of $`(K\circ\Xi)(u;𝐦(u))`$ to the odd points with the modes $`1\le|n|\le N`$. (In other words, $`G_N`$ is the restriction of $`H\circ\Lambda`$ to $`ℂ^N`$, because $`H`$ is invariant under $`q\mapsto e^{\mathrm i\varphi}q`$ and $`\Xi`$ preserves $`𝐦`$. So the system below is the Galerkin system of (1.1) in the new symplectic variables.) This function is real analytic in a neighbourhood of $`\Pi_ND^{(5)}`$, and invariant under $`q\mapsto e^{\mathrm i\varphi}q`$. Let $`\Psi_t^N`$ be the flow of $`\mathrm i\dot q_j=\partial_{\bar q_j}G_N`$, $`1\le j\le N`$, in the open set $`\{q\inℂ^N:|q_j|^2<4𝖻_j\}`$; it preserves the Lebesgue measure and $`𝐦`$, and it commutes with $`q\mapsto e^{\mathrm i\varphi}q`$. By the proof of Lemma 2.2

```math
\begin{gathered}\Psi_t^Nq=e^{-\mathrm i\vartheta_*(t)}w(t),\qquad\mathrm i\dot w_j=\partial_{\bar q_j}H_0(u(w);m),\\ \dot\vartheta_*=\partial_mH_0(u(w);m),\quad w(0)=q,\ \vartheta_*(0)=0,\ m=𝐦(q).\end{gathered} \qquad(D.20)
```

Let $`E_N`$ be the set of all $`q\inℂ^N`$ with $`|q_j|^2\le2𝖻_j`$ $`(j\le N)`$, for which $`\Psi_t^Nq`$ exists for all $`t\inℝ`$, and

```math
|(\Psi_t^Nq)_j|^2\le3𝖻_j\ \ (j\le N),\qquad|ℰ_N(\Psi_t^Nq)-ℰ_N(q)|\le A^{1/2}\qquad\text{for all }t\inℝ.
```

$`E_N`$ is closed, because the solutions depend continuously on the initial values and $`3𝖻_j<4𝖻_j`$. It is invariant under $`q\mapsto e^{\mathrm i\varphi}q`$.

**Lemma D.5.** *For small $`A`$ and all $`N\inℕ`$ $`\rho(\{q:\Pi_Nq\notin E_N\})\le3A^{\epsilon/2}`$.*

*Proof.* *(i) We show first that $`\rho(\{q\in D^{(1)}:\Pi_N\Lambda^{-1}(q)\notin E_N\})\le2A^{\epsilon/2}`$.* We write $`q_j=a_j^{1/2}\zeta_j`$, $`a_j=s_j\bar a_j`$, as in (D.7). By Lemma D.2 (G1)–(G3) are true with probability at least $`1-A^{\epsilon/2}`$. Let $`s`$ be fixed with these properties. By Lemma 10.2 (in the form of Section D.4) the pair $`(v^{(N)},\vartheta^{(N)})`$ is good with probability at least $`1-A^{0.0015}`$; let this be the case. Then $`v=v^{(N)}\in𝒢`$ for the angles $`\vartheta^{(N)}`$, and the point $`𝗊=\Theta(𝐮)=\Xi^{-1}(q;𝐦(q))`$ of Section 10 satisfies $`\Pi_N\Lambda^{-1}(q)=e^{-\mathrm iA'}\,\Pi_N𝗊`$ with a real number $`A'`$ (which does not depend on $`j`$). By Lemma 9.2(c) $`\Pi_N𝗊=𝒯(𝗑^0)`$, and by Lemma 9.4, (D.20) and since $`𝐦(𝒯(\theta))=𝐦(\Pi_N𝗊)`$,

```math
\bigl|\bigl(\Psi_t^N\Pi_N\Lambda^{-1}(q)\bigr)_j\bigr|^2=\bigl|\bigl(\Psi_t^N\Pi_N𝗊\bigr)_j\bigr|^2=I_j(𝗑^0+t\omega),\qquad I_j(\theta):=|𝒯(\theta)_j|^2,
```

for all $`t\inℝ`$, if $`I_j(\theta)<4𝖻_j`$ for all $`\theta\in𝕋^N`$ and all $`j\le N`$; this will be shown now. (Here $`I_j(𝗑^0)=v_j=|(\Pi_N𝗊)_j|^2`$ is the action of the initial point.) Let $`\tau_{(n)}`$ be the numbers (9.1), and $`\nu(j)=\min\{n:j\le Y_n\}`$. For $`n<\nu(j)`$ the map $`\Phi_n`$ does not change the action of the mode $`j`$, and $`I_j^{(n+1)}(v)=I_j^{(n)}(v)`$, by (4.7). For $`n\ge\nu(j)`$ $`\Phi_n`$ changes the action of the mode $`j`$ by at most $`\tau_{(n)}𝔲_{n,j}`$ (Lemma 9.1(a)), and $`|I_j^{(n+1)}(v)-I_j^{(n)}(v)|\le2\tau_{(n)}𝔲_{n,j}`$ by (6.1), (9.2). As $`𝔲_{n,j}\le\frac1{100}a_j`$, it follows as in the proof of Lemma 9.2(a) that

```math
|I_j(\theta)-v_j|\le a_j\sum_{n\ge\nu(j)}\tau_{(n)}\qquad(\theta\in𝕋^N,\ j\le N).
```

By (9.1) the sum is at most $`A^{0.55}`$, and $`v_j\le(1+\tau_j)a_j`$, $`a_j\le𝖻_j`$ by (D.10). So $`v_j\le2𝖻_j`$, $`I_j(\theta)\le3𝖻_j`$. Moreover $`a_j/\bar a_j=s_j\le A^{-\epsilon}j^{0.1}`$, and $`n\ge\nu(j)`$ means $`j\le Y_n`$; hence

```math
\sum_{j\le N}\frac{|I_j(\theta)-v_j|}{\bar a_j}\le\sum_{n\ge0}\tau_{(n)}\sum_{j\le Y_n}A^{-\epsilon}j^{0.1}\le2A^{-\epsilon}\sum_{n\ge0}\min(2^{-0.3m_n},2^{-0.6m_0})\,Y_n^{1.1}\le A^{-\epsilon}2^{-0.59m_0}\le A^{1/2},
```

because $`Y_n^{1.1}=2^{3.3\cdot10^{-8}m_n}`$ and $`2^{-0.99m_0}\le8A`$. So $`\Pi_N\Lambda^{-1}(q)\in E_N`$. The exceptional probability is at most $`A^{\epsilon/2}+A^{0.0015}\le2A^{\epsilon/2}`$. (The set $`\{q\in D^{(1)}:\Pi_N\Lambda^{-1}(q)\in E_N\}`$ is closed; so Fubini's theorem can be applied.)

(ii) Let $`\psi_1(q)=1`$ if $`q\in D^{(5)}`$ and $`\Pi_N\Lambda^{-1}(q)\notin E_N`$, and $`\psi_1(q)=0`$ otherwise. By (i) $`\int\psi_1d\rho\le2A^{\epsilon/2}+\rho(H^1\setminus D^{(1)})\le2A^{\epsilon/2}+A`$. For $`q\in D^{(4)}`$ $`\Lambda(q)\in D^{(5)}`$ and $`\Lambda^{-1}(\Lambda(q))=q`$, so $`\psi_1(\Lambda(q))=1`$ if and only if $`\Pi_Nq\notin E_N`$. By Lemma D.4

```math
\rho(\{q\in D^{(4)}:\Pi_Nq\notin E_N\})\le e^{A^{1/2}}\int\psi_1\,d\rho,
```

and the assertion follows with $`\rho(H^1\setminus D^{(4)})\le A`$. ∎

*Liouville's theorem.* For every $`t`$ the map $`\Psi_t^N`$ is defined, injective and volume preserving in a neighbourhood of $`E_N`$. So for every Borel function $`\psi\ge0`$ on $`ℂ^N`$

```math
\int_{E_N}\psi(\Psi_t^Nq)\,d\rho_N\le\frac{e^{A^{1/2}}}{Z_N}\int_{E_N}\psi(\Psi_t^Nq)e^{-ℰ_N(\Psi_t^Nq)}dq\le e^{A^{1/2}}\int\psi\,d\rho_N . \qquad(D.21)
```

### D.5.3 The limit $`N\to\infty`$

**Lemma D.6.** *Let $`q\in D^{(2)}`$, $`t_0>0`$, and let $`𝐍`$ be the set of the $`N`$ with $`\Pi_Nq\in E_N`$. If $`𝐍`$ is infinite, then $`\Lambda(\Psi_t^N\Pi_Nq)\to\Phi_t\Lambda(q)`$ in $`H^1`$ for $`N\to\infty`$, $`N\in𝐍`$, uniformly for $`|t|\le t_0`$.*

*Proof.* Let $`N\in𝐍`$, let $`w(t),\vartheta_*(t),m`$ be as in (D.20) for the initial value $`\Pi_Nq`$, and $`y(t)=\Lambda(\Psi_t^N\Pi_Nq)`$. By the invariance of $`\Xi`$ and $`A_\Xi`$ under rotations

```math
y(t)=e^{-\mathrm i(\vartheta_*(t)+A_\Xi(w(t);m))}\,\Xi(w(t);m).
```

This is, up to a constant phase factor, the function $`y(t)`$ in the proof of Proposition 9.5(a), with the present $`w(t),\vartheta_*(t)`$. In that proof only the following properties of $`w,\vartheta_*`$ were used: they solve the equations in (D.20) for all $`t`$, $`m=𝐦(w)`$, and $`w(t)`$ belongs to $`𝔻_{M',\varpi}`$, here with $`M'=M_0-0.1`$, $`\varpi=2A^{(1-\epsilon)/2}`$; the last property is satisfied, because $`|w_j(t)|^2\le3𝖻_j`$. So the Fourier coefficients of $`y(t)`$ satisfy $`\mathrm i\dot y_n=n^2y_n+(f(|y|^2)y)_n+\epsilon_n(t)`$ with $`|\epsilon_n(t)|\le C(f)N^{-M'/4}\langle n\rangle^{-M'/4}`$ for all $`t`$, hence $`\|\epsilon(t)\|_{H^1}\le C(f)N^{-M'/4}`$. $`y(t)\in D^{(6)}`$ for all $`t`$; so $`\|y(t)\|_{H^1}\le1`$. As $`\Lambda(q)\in D^{(6)}`$, $`\|\Lambda(q)\|_{H^1}<r_0`$, and $`\|\Phi_t\Lambda(q)\|_{H^1}\le2r_0`$ for all $`t`$. $`H^1`$ is an algebra, so Duhamel's formula and Gronwall's lemma give

```math
\|y(t)-\Phi_t\Lambda(q)\|_{H^1}\le e^{C|t|}\bigl(\|\Lambda(\Pi_Nq)-\Lambda(q)\|_{H^1}+C|t|N^{-M'/4}\bigr)\to0 .\ ∎
```

*The transported measures.* Let $`\chi_N(q)=1`$ if $`\Pi_Nq\in E_N`$, and $`\chi_N(q)=0`$ otherwise. $`L^1(\rho)`$ is separable; so there are a sequence $`N_l\to\infty`$ and $`\chi\in L^\infty(\rho)`$, $`0\le\chi\le1`$, with $`\chi_{N_l}\to\chi`$ in the weak-$`*`$ topology of $`L^\infty(\rho)`$. By Lemma D.5 $`\int\chi\,d\rho\ge1-3A^{\epsilon/2}`$. If $`q\notin D^{(\sqrt2)}`$, then $`\chi_N(q)=0`$ for all large $`N`$; so $`\chi=0`$ almost everywhere outside $`D^{(\sqrt2)}`$. Let $`\varkappa_0=\Lambda_*(\chi\rho)`$. This measure is carried by $`\Lambda(D^{(\sqrt2)})\subsetℬ`$, and $`\varkappa:=\varkappa_0(H^1)=\int\chi\,d\rho`$.

*For all* $`t\inℝ`$

```math
(\Phi_t)_*\varkappa_0\le e^{2A^{1/2}}\rho . \qquad(D.22)
```

*Proof.* Let $`\psi\ge0`$ be a bounded continuous function on $`H^1`$. By the definition of $`\chi`$, Lemma D.6 and dominated convergence

```math
\int\psi(\Phi_tu)\,d\varkappa_0=\int\chi\,\psi(\Phi_t\Lambda(q))\,d\rho=\lim_{l\to\infty}\int_{D^{(\sqrt2)}}\chi_{N_l}\,\psi(\Phi_t\Lambda(q))\,d\rho=\lim_{l\to\infty}\int_{D^{(\sqrt2)}}\chi_{N_l}\,\psi\bigl(\Lambda(\Psi_t^{N_l}\Pi_{N_l}q)\bigr)d\rho .
```

(The integrand is $`0`$ where $`\chi_{N_l}=0`$; there $`\Psi_t^{N_l}\Pi_{N_l}q`$ need not be defined.)

For $`q'\in E_N`$ we have $`\Psi_t^Nq'\in\Pi_ND^{(2)}`$. So by (D.21), applied to the function which is $`\psi(\Lambda(q'))`$ for $`q'\in\Pi_ND^{(2)}`$ and $`0`$ otherwise, the last integral is at most

```math
e^{A^{1/2}}\int_{\Pi_ND^{(2)}}\psi(\Lambda(q'))\,d\rho_N(q')=e^{A^{1/2}}\int𝟏_{\{\Pi_Nq\in D^{(2)}\}}\,\psi(\Lambda(\Pi_Nq))\,d\rho(q),\qquad N=N_l .
```

For $`N\to\infty`$ the integrand converges to $`𝟏_{D^{(2)}}(q)\,\psi(\Lambda(q))`$ for every $`q`$. So by dominated convergence and Lemma D.4 $`\int\psi\circ\Phi_t\,d\varkappa_0\le e^{A^{1/2}}\int_{D^{(2)}}\psi(\Lambda(q))d\rho\le e^{2A^{1/2}}\int\psi\,d\rho`$. This proves (D.22), first for closed sets, and then by regularity for all Borel sets. ∎

### D.5.4 The mean over the time, and the end of the proof

The rest is as in [P, Sections 4.3, 4.4]. For $`T>0`$ let $`\mu_T=\frac1T\int_0^T(\Phi_t)_*\varkappa_0\,dt=h_T\rho`$, $`0\le h_T\le e^{2A^{1/2}}`$ by (D.22). Let $`T_k\to\infty`$ be a sequence such that $`h_{T_k}\to h`$ in the weak-$`*`$ topology of $`L^\infty(\rho)`$, and $`\mu_\infty=h\rho`$. Then $`\mu_\infty(H^1)=\varkappa`$ and $`\mu_\infty(H^1\setminus𝒳)=0`$. For a bounded Borel function $`\psi`$ on $`𝒳`$ (extended by $`0`$) and $`t'\inℝ`$

```math
\Bigl|\int\psi\circ\Phi_{t'}\,d\mu_T-\int\psi\,d\mu_T\Bigr|\le\frac{2|t'|}T\sup|\psi|,
```

and since $`\psi,\psi\circ\Phi_{t'}\in L^\infty(\rho)\subset L^1(\rho)`$, $`\mu_\infty`$ is invariant. Let $`\mu=\mu_\infty/\varkappa`$. Its density is at most $`e^{2A^{1/2}}/(1-3A^{\epsilon/2})\le1+4A^{\epsilon/2}`$, and for two probability measures $`\sup_B|\mu(B)-\rho(B)|=\int(\frac h\varkappa-1)_+d\rho\le4A^{\epsilon/2}`$. As $`\epsilon/2=5\cdot10^{-6}`$, (a) and (b) follow for small $`A`$; $`\mu(ℋ)=1`$, because $`\rho(ℋ)=1`$.

(c) Let $`𝒯_*`$ be the set of the $`\varphi\inℋ\cap𝒳`$ which lie on a torus as in Theorem D1(a). It is an analytic set, it is invariant under $`\Phi_t`$, and by Theorem D1(ii) $`\rho(𝒯_*)\ge1-A^{10^{-6}}-CA`$. So $`\mu_*=\mu(\cdot\cap𝒯_*)/\mu(𝒯_*)`$ is an invariant probability measure with a density $`\le1+3A^{10^{-6}}`$, which satisfies (a) and (b). If $`\varphi\in𝒳`$ lies on the torus $`𝒦(𝕋^{ℕ})`$, then $`𝒦(𝕋^{ℕ})\subset𝒳`$, because every orbit on the torus is dense in it and $`𝒳`$ is the union of the orbits which meet the open set $`ℬ`$. The flow $`\theta\mapsto\theta+t\widehat\omega`$ on $`𝕋^{ℕ}`$ is uniquely ergodic by (1.4). So the image $`m_\varphi`$ of the Haar measure under $`𝒦`$ is an ergodic invariant measure, $`\frac1T\int_0^T\psi(\Phi_t\varphi)dt\to\int\psi\,dm_\varphi`$ for bounded continuous $`\psi`$, and $`\mu_*=\int m_\varphi\,d\mu_*(\varphi)`$ is the ergodic decomposition of $`\mu_*`$.

(d) By (D.22) with $`t=0`$ $`\varkappa_0=k_0\rho`$, $`0\le k_0\le e^{2A^{1/2}}`$, $`\int k_0d\rho\ge1-3A^{\epsilon/2}`$; so $`\int|1-k_0|d\rho=2\int(k_0-1)_+d\rho+\int(1-k_0)d\rho\le4A^{\epsilon/2}`$. Hence for every Borel set $`B`$

```math
\rho(ℬ\cap\Phi_t^{-1}B)\le\varkappa_0(ℬ\cap\Phi_t^{-1}B)+4A^{\epsilon/2}\le e^{2A^{1/2}}\rho(B)+4A^{\epsilon/2}\le\rho(B)+5A^{\epsilon/2}.
```

The same estimate for the complement of $`B`$ gives $`\rho(ℬ\cap\Phi_t^{-1}B)\ge\rho(ℬ)-\rho(B^c)-5A^{\epsilon/2}\ge\rho(B)-6A^{\epsilon/2}`$, since $`\rho(ℬ)\ge1-CA`$. For small $`A`$ $`6A^{\epsilon/2}\le A^{10^{-7}}`$. Theorem D2 is proved. ∎

## D.6 What this does and does not settle

1. *What is proved.* For the equation (1.1) on $`(0,\pi)`$ with Dirichlet boundary conditions, $`f(0)=0`$, $`f'(0)\ne0`$, and for small data: Gaussian random functions with the variances (D.2) lie with a probability close to $`1`$ on invariant tori of full dimension; this includes Gaussian measures on $`C^\infty_{\rm odd}`$ whose support is the whole space. For these variances there is an invariant probability measure which is absolutely continuous with respect to the Gaussian measure and close to it in total variation, and the Gaussian measure itself is almost invariant for all times. This answers, with the same exponent $`M_0`$, the question on Gaussian data which is left open in [L, Section 11, item 2].

2. *What is not proved.* The restrictions of [L, Section 11] remain: nothing is said about the exceptional set, about large data and about data with a small exponent $`M`$; $`M_0=10^{15}`$ is far from what may be true, and $`A`$ must be extremely small, depending on $`f,C_*,\alpha_*`$ (compare [S, Section S.7, item 2]). Not covered are variances for which $`ℒ'(t)`$ is not bounded by $`C(1+t)^\alpha`$ with some $`\alpha<1`$, in particular typical data in Gevrey classes and analytic data. For small $`A`$ the density $`h_A`$ of the measure constructed here is not positive almost everywhere on $`𝒳`$: this measure is carried by the orbits which meet $`\Lambda(D^{(\sqrt2)})`$; there $`\|\cdot\|_{H^1}\le CA^{(1-\epsilon)/2}`$, and since $`\sum_j|q_j|^2`$ and the energy are conserved, $`\|\cdot\|_{H^1}\le C(f)A^{(1-\epsilon)/2}<\frac12r_0`$ on these orbits. So $`h_A=0`$ almost everywhere on the open set $`\{\frac12r_0<\|\varphi\|_{H^1}<r_0\}\subset𝒳`$, whose Gaussian measure is positive. We do not know whether there is an invariant probability measure with (a) and (b) whose density is positive almost everywhere on $`𝒳`$. The measure $`\mu_A`$ is not unique: it can be multiplied by a suitable function of the conserved quantity $`\sum_j|q_j|^2`$ which is close to $`1`$. It is not ergodic. A potential $`V(x)`$ in the equation and nonlinear terms which depend on $`x`$ are not treated. For Neumann and mixed boundary conditions see the second addendum, `NOTE-NLS-INTERVAL-OTHER-CONDITIONS.md`.

3. *Reliability.* The proof consists of changes in [L], and it uses in addition the places of [K], [P] and [S] which are quoted. So the results are only as reliable as these notes. This addendum has been audited by other AI agents (see the beginning). It is not refereed, and no human has checked it.

*What is due to others.* See [L, Section 12] for the equation and for the tori, and [P, Section 6], [S, Section S.7] for the measures: the systematic study of the transport of Gaussian measures by Hamiltonian partial differential equations began with N. Tzvetkov (arXiv:1506.03672, equations of the type of Benjamin, Bona and Mahony) and T. Oh and N. Tzvetkov (arXiv:1508.00824, a cubic Schrödinger equation of the fourth order), and the cancellation which is used in Lemma D.4 is of the kind of the "modified energy" in the second paper; invariant measures on spaces of smooth functions were constructed before for integrable equations from the higher conservation laws, and for other equations, on Sobolev spaces of finite order, as limits of stationary measures of damped and randomly forced equations. The method of Section D.5 is that of [P]; the only new points are that Liouville's theorem is applied in the variables of the normal form, and Lemma D.4 (the Gaussian measure is nearly invariant under $`\Lambda`$), which is needed because of this. The mean over the time in Section D.5.4 is the argument of N. Krylov and N. Bogoliubov. Invariant measures on Sobolev spaces of finite order are known also for nonlinear Schrödinger equations with Dirichlet boundary conditions which are not regarded as integrable. S. Kuksin and A. Shirikyan ("Randomly forced CGL equation: stationary measures and the inviscid limit", J. Phys. A 37 (2004), 3805–3822, Corollary 2.6) obtained one on $`H^2`$ for the cubic equation $`\dot u-\mathrm i\Delta u+\mathrm i\lambda|u|^2u=0`$, $`\lambda>0`$, in bounded domains of dimension $`\le2`$ with smooth boundary, and for odd periodic functions in dimension $`\le3`$. M. Sy and X. Yu (arXiv:2011.13904v2, Theorem 1.1 with $`\sigma=1`$) obtained, for every $`s>\frac d2`$, one on $`H^s`$ for the cubic equation and radial functions in the unit ball of $`ℝ^d`$, $`d\ge2`$. These measures are limits of stationary measures of damped and randomly forced equations, and little is known about their support ([P, Section 6]). For an equation (1.1) on the interval which is not integrable we have found, in a short search (30 December 2026), no invariant measure on $`C^\infty_{\rm odd}`$ other than measures carried by known invariant tori (equilibrium, standing waves, tori of KAM type, see [L, Section 12]).

---

First part: [`NOTE-NLS-INTERVAL-DIRICHLET-SMOOTH-DATA.md`](NOTE-NLS-INTERVAL-DIRICHLET-SMOOTH-DATA.md).
