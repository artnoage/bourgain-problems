*Part 2 of 2 of the second proof for P138 (Sections 7 to 11). Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build); not refereed, and no human has checked it. The first part, [`INDEPENDENT-PROOF.md`](INDEPENDENT-PROOF.md), contains the statement, Sections 0 to 6, and the information on the audits.*

## 7. The iteration

**7.1 Domains.** Let $`\varsigma_i=e^{-2.12\ell_i}/(16\#_i^4)`$ $`(i\ge0)`$. For a centre $`\xi`$ for $`i\ge0`$ let $`𝒰_i(\xi)`$ be the set of $`u\in V_N`$ with $`|I_n-\xi_n|<\varsigma_i`$ for inner $`n`$ and $`\sum_{\mathrm{outer}}|u_n|/R_n^{(i)}<1/4`$; let $`𝒱_i(\xi)`$ be the same set with $`\varsigma_i/2`$ and $`1/8`$. $`𝒰_{-1}=\{\sum|u_n|<R_*\}`$, $`𝒱_{-1}=\{\sum|u_n|<R_*/2\}`$. For $`u\in𝒰_i(\xi)`$ let $`y_n(u)=|u_n|`$ for outer $`n`$, $`y_n(u)=\max(\zeta_n,e^{\tau_n}|J_n|^{1/2})`$ for inner $`n`$. Then

(7.1) $`|u_n|\le y_n`$ for all $`n`$, $`|J_n|\le e^{-2\tau_n}y_n^2`$ for inner $`n`$, and $`y(u)\in𝒴_i^{1/2}`$ if $`i\ge0`$.

Indeed $`|u_n|^2\le\xi_n+|J_n|\le\zeta_n^2/4+y_n^2/4`$; $`e^{\tau_n}|J_n|^{1/2}/R_n\le(e^{2.12\ell_i}\varsigma_i)^{1/2}=1/(4\#_i^2)`$, so $`\sum y_n/R_n\le1/100+1/(4\#_i)+1/4\le1/2`$ ($`\#_i\ge\#_0\ge8`$ for $`\lambda_0`$ large). Hence a series $`P`$ in the frame $`(i,\xi)`$ with $`\|P\|_{i,1/2}<\infty`$ converges absolutely on $`𝒰_i(\xi)`$ and $`|P(u)|\le[P](y(u))`$. For $`i=-1`$, $`y(u)=(|u_n|)_n`$ is in $`𝒴_{-1}`$ if $`u\in𝒰_{-1}`$ and in $`𝒴_{-1}^{1/2}`$ if $`u\in𝒱_{-1}`$.

(7.2) If $`\xi'`$ is a centre for $`i+1`$ extending $`\xi`$, then $`𝒰_{i+1}(\xi')\subset𝒱_i(\xi)`$.

For $`i=-1`$: $`\sum|u_n|\le\sum\zeta_n+\#_0\varsigma_0^{1/2}+\tfrac14e^{-0.8\lambda_0}<R_*/2`$. For $`i\ge0`$: $`\varsigma_{i+1}<\varsigma_i/2`$; the modes outer at $`i+1`$ contribute $`\le\tfrac14\max R_n^{(i+1)}/R_n^{(i)}\le1/32`$ to $`\sum_{n\notin\mathrm{In}_i}|u_n|/R_n^{(i)}`$; for $`n\in\mathrm{In}_{i+1}\setminus\mathrm{In}_i`$, $`|u_n|\le\zeta_n+\varsigma_{i+1}^{1/2}`$ and $`\varsigma_{i+1}^{1/2}/R_n^{(i)}\le e^{-1.0706\ell_i+1.0435\ell_i}/(4\#_{i+1}^2)`$, so these modes contribute $`\le1/100+1/(4\#_{i+1})\le1/100+1/32`$ ($`\#_0\ge8`$ for $`\lambda_0`$ large).

**7.2 Statement.** Let $`\epsilon_*=1/1000`$ and $`𝒯_i=\{\xi:\epsilon_*\langle n\rangle^{-2}a_n\le\xi_n\le10\lambda_na_n\text{ for }n\in\mathrm{In}_i\cap\Lambda\}`$. Closed sets $`\Xi_i\subset\Xi_i^-\subset𝒯_i`$ are defined inductively: $`\Xi_0^-=𝒯_0`$, $`\Xi_i^-=\{\xi\in𝒯_i:\xi|_{\mathrm{In}_{i-1}}\in\Xi_{i-1}\}`$ $`(i\ge1)`$, $`\Xi_i`$ by (7.7). $`𝒰_i^-:=\bigcup_{\xi\in\Xi_i^-}𝒰_i(\xi)`$, $`𝒰_i:=\bigcup_{\xi\in\Xi_i}𝒰_i(\xi)`$, $`𝒱_i:=\bigcup_{\xi\in\Xi_i}𝒱_i(\xi)`$. $`\Phi_F^t`$ is the flow of $`F`$, $`\Phi_F=\Phi_F^1`$. For $`i=-1`$ there are no inner modes: $`\Xi_{-1}`$ consists of the empty vector $`\xi`$, and $`𝒰_{-1}(\xi):=𝒰_{-1}`$, $`𝒱_{-1}(\xi):=𝒱_{-1}`$.

**Proposition 7.1.** For $`\lambda_0`$ large there are real analytic functions $`H_i`$ on $`𝒰_i^-`$ and $`F_i`$ on $`𝒰_i`$ $`(i\ge0)`$, and $`F_{-1}`$ on $`𝒰_{-1}`$, with:

(A) $`\Phi^t_{F_i}(𝒱_i(\xi))\subset𝒰_i(\xi)`$ for $`|t|\le1`$, $`\xi\in\Xi_i`$, $`i\ge-1`$; $`H_{i+1}=H_i\circ\Phi_{F_i}`$ on $`𝒰^-_{i+1}`$ $`(\subset𝒱_i)`$, where $`H_{-1}=𝓗`$.

(B) $`H_i=h_i(I)+P_i`$, $`h_i=c(\kappa)+\sum n^2I_n-(b_\kappa/2)\sum I_n^2+\sum_{-1\le i'<i}Z^{(i')}(I)`$. For every $`\xi\in\Xi_i^-`$, $`P_i`$ is a series in the frame $`(i,\xi)`$ without terms $`k=0`$, and $`\|P_i\|_i\le\pi_ie^{-4.4\ell_i}`$, $`\pi_0=1/2`$, $`\pi_{i+1}=\pi_i+e^{-0.08\ell_i}`$ (so $`\pi_i\le1`$).

(C) For every $`\xi\in\Xi_{i'}`$, $`Z^{(i')}`$ is given on $`𝒱_{i'}(\xi)`$ by a series in the frame $`(i',\xi)`$ satisfying the hypothesis of Lemma 6.1 (which ignores the constant term) with $`\epsilon=\epsilon_{i'}`$, where $`\epsilon_{-1}=e^{-4.7\lambda_0}`$, $`\epsilon_{i'}=e^{-4.53\ell_{i'}}`$ for $`i'\ge0`$.

The decomposition $`G=\sum G_k(I)u^{(k)}`$ on a domain invariant under all rotations $`u_n\to e^{i\vartheta_n}u_n`$ is the Fourier decomposition for this torus action: $`G`$ determines $`G_k(I)u^{(k)}`$, and $`G_k(I)`$ where $`u^{(k)}\ne0`$, hence everywhere by continuity. The definitions below use only this decomposition, so $`H_i`$, $`P_i`$, $`Z^{(i)}`$, $`F_i`$ are functions on the unions; the centre $`\xi`$ only labels power series expansions of them.

**7.3 Preliminary step.** Let $`h_{-1}=c(\kappa)+\sum n^2I_n`$, $`P_{-1}=-(b_\kappa/2)\sum I_n^2+Q+P^\sharp`$. By (2.1), $`[P_{-1}]^\nu=[P_{-1}]\le C\sum_qW_q`$, $`q\in\{4,6,\dots,2\deg f+2\}`$, $`W_q(y)=\sum y_{n_1}\cdots y_{n_q}`$ over $`n_1+\dots+n_{q/2}=n_{q/2+1}+\dots+n_q`$. One index is determined by the others, so $`𝐃_{-1}W_q\le qR_*(\sum y_n)^{q-1}`$. Hence $`\|P_{-1}\|_{-1}\le CR_*^4`$ and $`\|P^\sharp\|_{-1}\le CR_*^6`$. Let

```math
(7.3)\qquad F_{-1}=\sum_{k\in K_{-1}}iq_ku^{(k)}/(k\cdot n^2),\quad\text{so}\quad \{h_{-1},F_{-1}\}=-Q_{K_{-1}}:=-\sum_{k\in K_{-1}}q_ku^{(k)} .
```

By Lemma 4.2(b) $`\langle n_1(k)\rangle/|k\cdot n^2|\le p_0`$, so $`\|F_{-1}\|^\sim_{-1}\le Cp_0R_*^4`$, and Lemma 5.2 applies with $`\chi=R_*^{-2}\|F_{-1}\|^\sim\le Cp_0R_*^2`$, $`\delta=1/4`$. $`\sum|\dot u_n|\le\sum\partial_{y_n}[F_{-1}]\le Cp_0R_*^3<R_*/2`$ on $`𝒰_{-1}`$, which gives (A) for $`i=-1`$. As in §7.7 below, $`𝓗\circ\Phi_{F_{-1}}=h_{-1}+P_{-1}-Q_{K_{-1}}+𝓡_{-1}`$ with $`\|𝓡_{-1}\|_{-1,1/2}\le C(\chi/\delta)\|P_{-1}\|_{-1}\le Cp_0R_*^6`$. Let $`Z^{(-1)}`$ be the $`k=0`$ part of $`P^\sharp+𝓡_{-1}`$, and $`P_0=Q_4+(k\ne0\text{ part of }P^\sharp+𝓡_{-1})`$, $`Q_4=\sum q_ku^{(k)}`$ over $`|k|=4`$, $`k\notin K_{-1}`$; so all four legs in $`Q_4`$ have $`\lambda_n\ge5.5\lambda_0`$. (C) for $`i'=-1`$: $`\{\sum(X_n/\hat X_n^{(-1)})^{1/2}\le1\}`$ corresponds to $`\sum y_n\le R_*/2`$, and by (5.1) (for $`Z^{(-1)}`$ minus its constant term) $`\hat Z^{(-1)\nu}\le Cp_0R_*^6\le\epsilon_{-1}`$ there. (B) for $`i=0`$: $`R_n^{(0)}\le e^{-0.8\lambda_0}=R_*/2`$, so $`𝒴_0\subset\{\sum y_n\le R_*/2\}`$ and $`𝐃_0\le𝐃_{-1}`$ on series with nonnegative coefficients; by Lemma 5.3 the second part of $`P_0`$ has $`\|\cdot\|_0\le Cp_0R_*^6=𝔭_0e^{-4.8\lambda_0}`$. The legs in $`Q_4`$ are outer in the frame 0 and have $`R_n^{(0)}=r_0:=e^{-(1.1+11\sigma_*)\lambda_0}`$, so $`𝐃_0[Q_4]^\nu\le Cr_0(\sum_{\lambda_n\ge5.5\lambda_0}y_n)^3\le Cr_0^4=Ce^{-4.4\lambda_0-44\sigma_*\lambda_0}`$. So $`\|P_0\|_0\le\tfrac12e^{-4.4\lambda_0}`$ for $`\lambda_0`$ large.

Now let $`i\ge0`$ and suppose that $`H_i`$, (B), and (C) for $`i'<i`$ are given.

**7.4 Frequencies.** Let $`\omega_i(I)=\partial_Ih_i(I)`$, and for $`\xi\in\Xi_i^-`$ let $`\omega^{(i)}(\xi)`$ be the value of $`\omega_i`$ at $`I=(\xi,0)`$, i.e. $`I_n=\xi_n`$ for $`n\in\mathrm{In}_i`$, $`I_n=0`$ otherwise. (At points with $`I_l=0`$, $`\partial_{I_l}`$ means the derivative of the power series; by continuity it does not depend on the centre.) For $`-1\le i'<i`$ this point has in the frame $`(i',\xi|_{\mathrm{In}_{i'}})`$ the coordinates $`J_n=0`$ $`(n\in\mathrm{In}_{i'})`$, $`\xi_n`$ $`(n\in\mathrm{In}_i\setminus\mathrm{In}_{i'})`$, 0 (else), and $`\langle n\rangle\xi_n\le\zeta_n^2/4\le w_n\hat X_n^{(i')}`$ with $`w_n=(\zeta_n/R_n^{(i')})^2`$. By (3.5), (C) and (6.1),

```math
(7.4)\qquad |\partial_{I_l}Z^{(i')}(\xi,0)|\le2^7\epsilon_{i'}/(\langle l\rangle\hat X_l^{(i')})\le e^{-2.32\ell_{i'}}/\langle l\rangle ,
```

```math
(7.5)\qquad |\omega_l^{(i)}(\xi)-l^2|\le2|b|\xi_l+\sum_{i'}e^{-2.32\ell_{i'}}\le e^{-\lambda_0}
```

($`\xi_l:=0`$ for outer $`l`$).

For $`k\in K_i`$ the function $`g_k=k\cdot(\omega_i(I)-\omega^{(i)}(\xi))`$ has no constant term in the frame $`(i,\xi)`$, and on $`𝒴_i`$

(7.6) $`𝐃_i[g_k]\le e^{-2.07\ell_i}`$, and $`𝐃_i[g_k]^\nu\le e^{-2.07\ell_i}`$ for every $`\nu`$ with $`k_\nu=0`$.

Indeed, $`-b_\kappa\sum k_lJ_l`$ contributes at most $`2|b||k|\max_l2e^{-2\tau_l}R_ly_l\le4|b||k|e^{-2.08\ell_i}`$ (for $`k_\nu=0`$ no $`J_\nu`$ occurs). By Lemma 6.2, $`Z^{(i')}`$ contributes $`\le|k|2^{10}e^{-2.08\ell_i}\epsilon_{i'}\max(1/\hat X_l\hat X_n)`$, and $`\epsilon_{i'}/(\hat X_l^{(i')}\hat X_n^{(i')})\le e^{(-4.53+4.4016)\ell_{i'}}\le e^{-0.12\ell_{i'}}`$ for $`i'\ge0`$, $`\le e^{-1.5\lambda_0}`$ for $`i'=-1`$. Sum over $`i'`$ and use $`|k|\le p_i`$.

**7.5 Nonresonance and $`F_i`$.** Define

```math
(7.7)\qquad \Xi_i=\{\xi\in\Xi_i^-:\ |k\cdot\omega^{(i)}(\xi)|\ge e^{-2.06\ell_i}\text{ for all }k\in K_i\text{ with }|k|\ge6\text{ and }\langle n_1(k)\rangle\le p_i\} .
```

It is closed, since $`\omega^{(i)}`$ is continuous on the closed set $`\Xi_i^-`$: for $`\xi\in\Xi_i^-`$ near $`\xi_0\in\Xi_i^-`$ the point $`(\xi,0)`$ is in $`𝒰_i(\xi_0)`$, where $`\omega_i`$ is given by convergent series. For $`\xi\in\Xi_i`$ and $`k\in K_i`$ put $`D(k)=|k\cdot\omega^{(i)}(\xi)|`$. Then

```math
(7.8)\qquad D(k)\ge e^{-2.06\ell_i}\quad\text{if}\quad \langle n_1(k)\rangle\le p_i;\qquad D(k)\ge\tfrac12|k\cdot n^2|\ge\tfrac12|n_1(k)|\quad\text{if}\quad \langle n_1(k)\rangle>p_i ;
```

for $`|k|=4`$ use $`D(k)\ge2-4e^{-\lambda_0}`$; for $`\langle n_1\rangle>p_i`$ use $`|k|e^{-\lambda_0}\le p_ie^{-\lambda_0}\le\tfrac12(p_i-1)\le\tfrac12|n_1|\le\tfrac12|k\cdot n^2|`$ (Lemma 4.2). In all cases $`\langle n_1(k)\rangle/D(k)\le4p_ie^{2.06\ell_i}`$. Let

```math
F_i=\sum_{k\in K_i}F_{i,k}(I)u^{(k)},\qquad F_{i,k}=iP_{i,k}/(k\cdot\omega_i),\quad\text{so}\quad \{h_i,F_i\}=-P_{i,K_i}:=-\sum_{k\in K_i}P_{i,k}u^{(k)} .
```

$`F_i`$ is real $`(K_i=-K_i)`$. By (5.1), (7.6), (7.8): $`[g_k]\le𝐃_i[g_k]\le D(k)/2`$ on $`𝒴_i`$. Expanding $`1/(k\cdot\omega_i)`$ in powers of $`g_k`$ and using Lemma 5.1,

```math
(7.9)\qquad [F_{i,k}u^{(k)}]\le(2/D(k))[P_{i,k}u^{(k)}]\quad\text{on}\quad 𝒴_i ,
```

```math
(7.10)\qquad \|F_i\|^\sim_i\le16p_ie^{2.06\ell_i}\|P_i\|_i\le e^{-2.339\ell_i} .
```

*Proof of (7.10).* Fix $`\nu`$. If $`k_\nu\ne0`$, all monomials of $`F_{i,k}u^{(k)}`$ have $`\tilde t_\nu=\langle\nu\rangle\le\langle n_1(k)\rangle`$, and $`[F_{i,k}u^{(k)}]^{\nu\sim}\ll\langle n_1(k)\rangle[P_{i,k}u^{(k)}](D(k)-[g_k])^{-1}`$. If $`k_\nu=0`$, then $`\tilde t_\nu=t_\nu`$ on all monomials of $`P_{i,k}u^{(k)}`$, $`g_k`$, $`F_{i,k}u^{(k)}`$, and $`[F_{i,k}u^{(k)}]^{\nu\sim}\ll[P_{i,k}u^{(k)}]^\nu(D(k)-[g_k]^\nu)^{-1}`$. In both cases the last factor is $`\le2/D(k)`$, and $`𝐃_i`$ of it is $`\le4D(k)^{-2}\cdot D(k)/2`$. So, with (5.1), $`𝐃_i[F_{i,k}u^{(k)}]^{\nu\sim}\le(4\langle n_1(k)\rangle/D(k))𝐃_i[P_{i,k}u^{(k)}]^\nu`$. Sum over $`k`$. ∎

**7.6 The flow of $`F_i`$.** Let $`\xi\in\Xi_i`$, $`u\in𝒰_i(\xi)`$, $`y=y(u)`$. For inner $`n`$, $`|\{I_n,F_i\}|\le\sum_k|k_n|[F_{i,k}u^{(k)}](y)\le y_n\partial_{y_n}[F_i](y)\le𝐃_i[F_i](y)\le e^{-2.339\ell_i}<\varsigma_i/2`$. For outer $`n`$, $`|\partial_{\bar u_n}F_i|\le\partial_{y_n}[F_i](y)`$, and $`\sum_{\mathrm{outer}}R_n^{-1}\partial_{y_n}[F_i]\le e^{2.201\ell_i}𝐃_i[F_i]\le e^{-0.138\ell_i}<1/8`$. This proves (A). Since $`F_i`$ is one function on the open set $`𝒰_i`$, $`\Phi_{F_i}:𝒱_i\to𝒰_i`$ is injective, real analytic and symplectic, and it preserves $`M`$.

**7.7 The new Hamiltonian.** On $`𝒱_i`$, differentiate $`(h_i+P_i-(1-t)P_{i,K_i})\circ\Phi_{F_i}^t`$ in $`t`$ and use $`\{h_i,F_i\}=-P_{i,K_i}`$:

```math
(7.11)\qquad H_i\circ\Phi_{F_i}=h_i+(P_i-P_{i,K_i})+𝓡_i,\qquad 𝓡_i=\int_0^1\{P_i-(1-t)P_{i,K_i},F_i\}\circ\Phi_{F_i}^tdt .
```

Let $`\delta_i=1/(8(i+2)^2)`$. By (3.3), (7.10), $`\chi_i=e^{2.201\ell_i}\|F_i\|^\sim_i\le e^{-0.138\ell_i}\le\delta_i/4`$. Lemma 5.2, used first for the bracket ($`\delta'=0`$, $`\delta=\delta_i`$) and then for the Lie series $`(\delta'=\delta=\delta_i)`$, gives

```math
(7.12)\qquad \|𝓡_i\|_{i,2\delta_i}\le(4\chi_i/\delta_i)\|P_i\|_i\le e^{-0.13\ell_i}e^{-4.4\ell_i}=\epsilon_i .
```

(For $`u\in𝒱_i(\xi)`$ the function $`t\mapsto G(\Phi_{F_i}^t(u))`$ is analytic on $`[-1,1]`$ with Taylor coefficients $`(\mathrm{ad}_{F_i}^rG)(u)/r!`$ at 0, and its Taylor series has radius $`>1`$ by the proof of Lemma 5.2 and (7.1). So the Lie series represents $`G\circ\Phi^t_{F_i}`$ on $`𝒱_i(\xi)`$.) Let $`Z^{(i)}`$ be the $`k=0`$ part of $`𝓡_i`$, $`h_{i+1}=h_i+Z^{(i)}`$, and $`P_{i+1}=(P_i-P_{i,K_i})+(k\ne0\text{ part of }𝓡_i)`$.

(C) for $`i'=i`$: if $`\sum(X_n/\hat X_n^{(i)})^{1/2}\le3/4`$, let $`y_n=R_n(X_n/\hat X_n)^{1/2}`$ for outer $`n`$ and $`y_n=\max(\zeta_n,R_n(X_n/\hat X_n)^{1/2})`$ for inner $`n`$. Then $`\sum y_n/R_n\le3/4+1/100\le1-2\delta_i`$, and by (5.1), for $`Z^{(i)}`$ minus its constant term in the frame $`(i,\xi)`$, $`\hat Z^{(i)\nu}(X)\le𝐃_i[Z^{(i)}]^\nu(y)\le\epsilon_i`$.

(B) for $`i+1`$: let $`\xi'\in\Xi^-_{i+1}`$, $`y\in𝒴_{i+1}`$. In (5.5) $`y'\in𝒴_i`$, since $`\sum y'_n/R_n^{(i)}=\sum y_n/R_n^{(i+1)}\le1`$ and $`y'_n\ge y_n\ge\zeta_n`$ for $`n\in\mathrm{In}_i`$. All monomials of $`P_i-P_{i,K_i}`$ have $`k\notin K_i`$, so by Lemmas 4.1, 5.3 and (5.5)

```math
𝐃_{i+1}[P_i-P_{i,K_i}]^\nu_{i+1}(y)\le e^{-4.4(\ell_{i+1}-\ell_i)}𝐃_i[P_i]^\nu_i(y')\le\pi_ie^{-4.4\ell_{i+1}} .
```

By the $`\sigma`$-part of $`\eta`$, $`R_n^{(i+1)}/R_n^{(i)}\le\exp(-2\sigma_*\lambda_0/((i+1)(i+2)))\le1-2\delta_i`$ if $`\sigma_*\lambda_0\ge1`$. So $`𝒴_{i+1}\subset𝒴_i^{2\delta_i}`$, and by Lemma 5.3 $`𝐃_{i+1}[𝓡_i]^\nu_{i+1}\le𝐃_i[𝓡_i]^\nu_i\le\epsilon_i=e^{-4.53\ell_i}\le e^{-0.08\ell_i}e^{-4.4\ell_{i+1}}`$, because $`4.4\ell_{i+1}=4.444\ell_i`$. This proves (B) for $`i+1`$ and Proposition 7.1. ∎

## 8. The nonresonant set has large measure

**Lemma 8.1 (twist).** Let $`\lambda_0`$ be large, $`i\ge0`$, $`k\in K_i`$, $`|k|\ge6`$, and $`e`$ as in Lemma 4.2(e). If $`t\inℝ`$ and both $`\xi`$ and $`\xi+te`$ belong to $`\Xi_i^-`$, then $`|k\cdot(\omega^{(i)}(\xi+te)-\omega^{(i)}(\xi))|\ge\tfrac12|b||t|`$.

*Proof.* $`\mathrm{supp}\,e\subset\{\lambda_n<\ell_{i+1}\}\subset\mathrm{In}_i`$. The difference is $`-b_\kappa t(k\cdot e)+\sum_{-1\le i'<i}\Delta_{i'}`$, $`\Delta_{i'}=\sum_lk_l[\partial_{I_l}Z^{(i')}(\xi+te,0)-\partial_{I_l}Z^{(i')}(\xi,0)]`$, and $`k\cdot e=|k_{\mathrm{low}}|_2^2`$. We show $`|\Delta_{i'}|\le C|t||k|_2|e|_2e^{-0.12\ell_{i'}}`$. Since $`|k|_2|e|_2\le36|k_{\mathrm{low}}|_2^2`$, the sum of the $`\Delta_{i'}`$ is then $`\le\tfrac14|b||t||k_{\mathrm{low}}|_2^2`$ for $`\lambda_0`$ large, and the lemma follows from $`|b_\kappa|\ge0.9|b|`$, $`|k_{\mathrm{low}}|_2\ge1`$.

*(a) $`|te_n|\le\varsigma_{i'}/4`$ for all* $`n\in\mathrm{In}_{i'}`$ (always true for $`i'=-1`$). For $`s\in[0,1]`$ the point $`(\xi+ste,0)`$ has in the frame $`(i',\xi|_{\mathrm{In}_{i'}})`$ the coordinates $`X^*_n=ste_n`$ for $`n\in\mathrm{In}_{i'}`$, $`X^*_n=\xi_n+ste_n\in[0,10\lambda_na_n]`$ for $`n\in\mathrm{In}_i\setminus\mathrm{In}_{i'}`$ (convexity), $`X^*_n=0`$ otherwise. So it lies in $`𝒱_{i'}(\xi|_{\mathrm{In}_{i'}})`$: $`|X^*_n|<\varsigma_{i'}/2`$ for $`n\in\mathrm{In}_{i'}`$, and for the other $`n`$, $`\sum|X^*_n|^{1/2}/R_n^{(i')}\le\sum\zeta_n/R_n^{(i')}\le1/100`$. There $`Z^{(i')}`$ is given by its series in this frame, also at $`s=1`$, since $`Z^{(i')}`$ is one function on $`𝒱_{i'}`$. The hypothesis of Lemma 6.1(b) holds with $`w_n=1/(64\#_{i'}^3)`$ for $`n\in\mathrm{In}_{i'}`$ (because $`\langle n\rangle\le\#_{i'}`$, $`\varsigma_{i'}=\hat X_n^{(i')}/(16\#_{i'}^4)`$, and $`\sum_{\mathrm{In}_{i'}}w_n^{1/2}\le1/(8\#_{i'}^{1/2})`$), and $`w_n=(\zeta_n/R_n^{(i')})^2`$ otherwise. So by (6.2)

```math
|\Delta_{i'}|\le|t|\cdot2^9\epsilon_{i'}\max(1/\hat X_l\hat X_n)\cdot[\sum_l|k_l||e_l|+\sum_{l\ne n}|k_l||e_n|/\max(\langle l\rangle,\langle n\rangle)]\le C|t|e^{-0.12\ell_{i'}}|k|_2|e|_2 ,
```

by the bound for $`\epsilon_{i'}/(\hat X_l\hat X_n)`$ in §7.4 and Hardy's inequality $`\sum_{l,n\inℤ}x_ly_n/\max(\langle l\rangle,\langle n\rangle)\le C|x|_2|y|_2`$ (Schur's test with weights $`\langle n\rangle^{-1/2}`$).

*(b) Otherwise* $`i'\ge0`$ and $`|t||e|_2\ge\varsigma_{i'}/4`$. The bound (7.4) holds at both points: at $`\xi`$ in the frame centred at $`\xi|_{\mathrm{In}_{i'}}`$, at $`\xi+te`$ in the frame centred at $`(\xi+te)|_{\mathrm{In}_{i'}}`$; both centres are in $`\Xi_{i'}`$. So $`|\Delta_{i'}|\le2e^{-2.32\ell_{i'}}\sum|k_l|/\langle l\rangle\le Ce^{-2.32\ell_{i'}}|k|_2\le Ce^{-2.32\ell_{i'}}(4/\varsigma_{i'})|t||e|_2|k|_2\le𝔭_{i'}e^{-0.2\ell_{i'}}|t||k|_2|e|_2`$. ∎

*Conditional laws.* For $`\kappa>0`$ let $`m_\kappa`$ be the Gelfand–Leray measure on $`\{M=\kappa\}\subset V_N`$ $`(d\mathrm{Leb}=dm_\kappa d\kappa)`$ and $`𝐏_\kappa=e^{-E}m_\kappa/\int e^{-E}dm_\kappa`$, i.e. $`\rho_N`$ conditioned on $`M=\kappa`$. Under $`𝐏_\kappa`$ the vector $`I`$ has density $`\mathrm{const}\cdot e^{-\sum I_n/a_n}`$ on the simplex $`\{I\ge0,\sum I_n=\kappa\}`$. Let $`𝒯=\{I\in[0,\infty)^\Lambda:\ \epsilon_*\langle n\rangle^{-2}a_n\le I_n\le10\lambda_na_n\text{ for all }n\in\Lambda\}`$.

**Lemma 8.2.** For $`\lambda_0`$ large, $`\kappa\in(0,\kappa_0]`$, $`i\ge0`$: $`𝐏_\kappa(I\in𝒯,\ I|_{\mathrm{In}_i}\in\Xi_i^-\setminus\Xi_i)\le e^{-0.03\ell_i}`$.

*Proof.* For such $`I`$ there is $`k\in K_i`$, $`|k|\ge6`$, $`\langle n_1(k)\rangle\le p_i`$, with $`|k\cdot\omega^{(i)}(I|_{\mathrm{In}_i})|<e^{-2.06\ell_i}`$. Fix $`k`$, let $`𝔅_k`$ be the set of these $`I`$, and take $`e`$ from Lemma 4.2(e). Since $`\sum e_n=0`$, the simplex is foliated by segments parallel to $`e`$. By Lemma 8.1 two points of $`𝔅_k`$ on the same segment differ by $`te`$ with $`|t|\le4e^{-2.06\ell_i}/|b|`$. The conditional law of the parameter $`t`$ on a segment of length $`L`$ (in $`t`$) has density proportional to $`e^{-st}`$, $`s=\sum e_n/a_n`$, so its density is $`\le|s|/(1-e^{-|s|L})\le|s|+1/L`$ ($`=1/L`$ if $`s=0`$). Here $`|s|\le p_ie^{2\ell_{i+1}}`$; if the segment meets $`𝔅_k\subset𝒯`$, then, moving from a point of $`𝔅_k`$ until a coordinate vanishes, $`L\ge\min_{e_n\ne0}I_n/|e_n|\ge(\epsilon_*/p_i)\min\{\langle n\rangle^{-2}a_n:\lambda_n<\ell_{i+1}\}\ge e^{-2\ell_{i+1}}/𝔭_i`$. So $`𝐏_\kappa(𝔅_k)\le𝔭_ie^{2.02\ell_i}e^{-2.06\ell_i}\le e^{-0.038\ell_i}`$. Sum over at most $`e^{0.006\ell_i}`$ vectors $`k`$. ∎

## 9. Typical points: displacement and variation of $`E`$

Let $`i\ge-1`$ and $`\xi`$ a centre for $`i`$. Call $`u\in V_N`$ *$`i`$-typical* if $`I_n(u)\le11\lambda_na_n`$ for all $`n`$ and $`|I_n(u)-\xi_n|\le e^{-2\tau_n^{(i)}}\zeta_n^2`$ for $`n\in\mathrm{In}_i`$. Let $`y^*_n=\zeta_n`$ for inner $`n`$, $`y^*_n=(11\lambda_na_n)^{1/2}`$ for outer $`n`$, and $`\varpi_n=y^*_n/R_n^{(i)}\le\zeta_n/R_n^{(i)}`$. Then $`y^*\in𝒴_i`$, and $`|P(u)|\le[P](y^*)`$ for $`i`$-typical $`u`$.

**Lemma 9.1.** Let $`\lambda_0`$ be large, $`P`$ a series in the frame $`(i,\xi)`$, $`n\in\Lambda`$, and $`P^{[n]}`$ the part of $`P`$ with $`k_n\ne0`$. Then $`[P^{[n]}](y^*)\le8p_i\varpi_n^2\|P\|_i`$.

*Proof.* Let $`\hat y_n=R_n/4`$ and $`\hat y_l=R_l\varpi_l^{1/2}`$ for $`l\ne n`$. By (3.5) and $`\hat y_l\ge R_l\varpi_l=\zeta_l`$ for inner $`l\ne n`$, $`\hat y_n=R_n/4\ge\zeta_n`$, we have $`\hat y\in𝒴_i`$. Consider a monomial $`y^S`$ with $`k_n\ne0`$. Remove one factor $`y_n`$; let $`n'`$ be a mode of maximal $`|n'|`$ among the remaining factors, and let "rest" be the factors left after removing one $`y_{n'}`$. The contribution of the monomial to $`𝐃_i[P](\hat y)`$ is at least its coefficient times $`(R_{n'}/\hat y_{n'})\hat y^S`$, and

```math
y^{*S}/((R_{n'}/\hat y_{n'})\hat y^S)=4\varpi_n\varpi_{n'}\prod_{l\in\mathrm{rest}}(y^*_l/\hat y_l)\le4\varpi_n\varpi_{n'}\prod_{l\in\mathrm{rest}}\varpi_l^{1/2}
```

(for $`l=n`$ use $`4\varpi_n\le\varpi_n^{1/2}`$).

So it suffices to show $`\varpi_{n'}\prod_{\mathrm{rest}}\varpi_l^{1/2}\le2p_i\varpi_n`$. Since $`\sum k_ll=0`$ and $`k_n\ne0`$, $`|n|`$ is at most the sum of $`|l|`$ over the other legs of $`k`$, which are among $`n'`$ and rest; so $`|n|\le|n'|+\sum_{\mathrm{rest}}|l|`$ with all $`|l|\le|n'|`$. From $`(x+y)^\theta\le x^\theta+(2^\theta-1)y^\theta`$ $`(x\ge y\ge0)`$ and $`2^\theta-1\le0.007`$ we get $`\lambda_n\le\lambda_{n'}+0.007\sum_{\mathrm{rest}}\lambda_l`$. Up to a common factor, $`\varpi_l=c_le^{-\beta_i(l)}`$ with $`c_l=(40\langle l\rangle\lambda_l)^{1/2}`$ (inner; then $`\langle l\rangle\le\#_i\le p_i`$) or $`(11\lambda_l)^{1/2}`$ (outer), so $`c_{n'}/c_n\le2(p_i\lambda_{n'}/\lambda_n)^{1/2}`$. By (3.4): if $`\lambda_{n'}\le\lambda_n`$, then $`\varpi_{n'}/\varpi_n\le2p_i^{1/2}e^{\lambda_n-\lambda_{n'}}\le2p_i^{1/2}\prod_{\mathrm{rest}}e^{0.007\lambda_l}`$; if $`\lambda_{n'}>\lambda_n`$, then $`\varpi_{n'}/\varpi_n\le2p_i^{1/2}(\lambda_{n'}/\lambda_n)^{1/2}e^{-0.1999(\lambda_{n'}-\lambda_n)}\le2p_i^{1/2}`$. Finally $`e^{0.007\lambda_l}\varpi_l^{1/2}\le(40\langle l\rangle\lambda_l)^{1/4}e^{(0.007-0.0999)\lambda_l}\le1`$ for $`\lambda_0`$ large. ∎

**Lemma 9.2.** Let $`\lambda_0`$ be large, $`i\ge-1`$, $`\xi\in\Xi_i`$ (no condition if $`i=-1`$), and $`u(s)`$, $`0\le s\le1`$, an orbit of $`F_i`$ in $`𝒰_i(\xi)`$. As long as $`u(s)`$ is $`i`$-typical,

```math
|dI_n/ds|\le a_ne^{-2\tau_n^{(i)}-0.2\ell_i}\quad (n\in\mathrm{In}_i),\qquad |dI_n/ds|\le a_ne^{-0.1\ell_i}\quad (n\notin\mathrm{In}_i),\qquad |dE/ds|\le e^{-0.1\ell_i} .
```

*Proof.* Let $`i\ge0`$, $`A_k=[P_{i,k}u^{(k)}](y^*)`$. By (7.9) $`[F_{i,k}u^{(k)}](y^*)\le2A_k/D(k)`$, and by Lemma 9.1 and (B)

```math
(9.1)\qquad \sum_{k\in K_i,k_n\ne0}A_k\le8p_i\varpi_n^2e^{-4.4\ell_i} .
```

*Actions.* $`1/D(k)\le4p_ie^{2.06\ell_i}/\langle n_1(k)\rangle`$ and $`\langle n_1(k)\rangle\ge\langle n\rangle`$ if $`k_n\ne0`$. So $`|dI_n/ds|\le\sum|k_n|2A_k/D(k)\le𝔭_i\langle n\rangle^{-1}\varpi_n^2e^{-2.34\ell_i}`$. Inner $`n`$: $`\varpi_n^2=40\langle n\rangle\lambda_na_ne^{4\eta_i(n)}`$, $`4\eta_i(n)=2.12\ell_i-2\tau_n`$, $`\lambda_n\le4.6\ell_i`$; the bound is $`𝔭_ia_ne^{-2\tau_n-0.22\ell_i}`$. Outer $`n`$: $`\varpi_n^2\le11\lambda_na_ne^{2.201\ell_i}`$ and $`\lambda_n/\langle n\rangle\le\lambda_0+1`$; the bound is $`𝔭_ia_ne^{-0.139\ell_i}`$.

*Energy.* $`dE/ds=i\sum_k(\sum_nk_n/a_n)F_{i,k}u^{(k)}`$. Let $`f=n_1(k)`$. If $`\langle f\rangle>p_i`$, then $`f`$ is outer, and by Lemma 4.2(c) and $`D(k)\ge\tfrac12|k\cdot n^2|`$ the term is $`\le4p_i\langle f\rangle^{\theta-2}a_f^{-1}A_k`$. By (9.1) with $`n=f`$ these terms sum to $`\le𝔭_ie^{(2.201-4.4)\ell_i}\sum_{f\inℤ}\lambda_f\langle f\rangle^{\theta-2}\le e^{-2\ell_i}`$; the sum converges uniformly in $`N`$. If $`\langle f\rangle\le p_i`$, then $`|\sum k_n/a_n|\le p_i/a_f`$, $`1/D(k)\le e^{2.06\ell_i}`$, $`\varpi_f^2/a_f\le𝔭_ie^{2.201\ell_i}`$, and these terms sum to $`\le𝔭_ie^{(2.06+2.201-4.4)\ell_i}\le\tfrac12e^{-0.1\ell_i}`$.

*$`i=-1`$.* The same computation with $`P_{-1,k}=q_k`$, $`D(k)=|k\cdot n^2|`$, $`1/D(k)\le p_0/\langle n_1(k)\rangle`$, $`\|Q\|_{-1}\le CR_*^4=Ce^{-3.2\lambda_0}`$, and $`\varpi_n^2=(11/4)\lambda_na_ne^{1.6\lambda_0}`$, all $`n`$ outer, gives exponents $`-3.2+1.6=-1.6`$ in all three cases. ∎

## 10. Proof of Proposition 1

Fix $`N`$, $`T`$, $`\kappa\in(0,\kappa_0]`$. Choose $`J\ge1`$ so large that $`\lambda_N\le4.6\ell_J`$ (all $`n\in\Lambda`$ are inner at step $`J`$) and

```math
(10.1)\qquad Te^{-4.4\ell_J}\le(100|\Lambda|)^{-1}e^{-2.2\ell_J}\min_{n\in\Lambda}a_n .
```

By (A) and (7.2), $`\Psi=\Phi_{F_{-1}}\circ\Phi_{F_0}\circ\cdots\circ\Phi_{F_{J-1}}`$ is defined on $`𝒰_J`$, is injective, symplectic, preserves $`M`$, and $`𝓗\circ\Psi=H_J`$ on $`𝒰_J`$.

*Step 1. If $`\xi\in\Xi_J`$ and $`|I_n(v)-\xi_n|\le e^{-2.2\ell_J}a_n/100`$ for all $`n\in\Lambda`$, then $`|E(\Psi(v))-E(v)|\le1/10`$.* Such $`v`$ lie in $`𝒰_J(\xi)`$. Let $`v_J=v`$, $`v_i=\Phi_{F_i}(v_{i+1})`$ for $`i=J-1,\dots,-1`$. Let $`c_j(n)=e^{-2\tau_n^{(j)}-0.2\ell_j}`$ if $`n\in\mathrm{In}_j`$, $`c_j(n)=e^{-0.1\ell_j}`$ otherwise. By downward induction the whole orbit from $`v_{i+1}`$ to $`v_i`$ satisfies

```math
|I_n-\xi_n|\le a_n(e^{-2.2\ell_J}/100+\sum_{i\le j< J}c_j(n)) .
```

If $`n\in\mathrm{In}_i`$, then $`n\in\mathrm{In}_j`$ and $`\tau_n^{(j)}\ge\tau_n^{(i)}`$ for $`j\ge i`$ by (3.2), and $`2\tau_n^{(i)}\le2.12\ell_i`$, so the bracket is $`\le\tfrac12e^{-2\tau_n^{(i)}}`$. If $`n\notin\mathrm{In}_i`$, it is $`\le\tfrac12`$. So points with this bound are $`i`$-typical (with respect to $`\xi|_{\mathrm{In}_i}`$) with room to spare, and by continuity Lemma 9.2 applies on the whole orbit and gives the bound at $`i`$. The total change of $`E`$ is $`\le\sum_{i\ge-1}e^{-0.1\ell_i}\le1/10`$.

*Step 2. Dynamics.* Let $`I(v)=\xi\in\Xi_J`$, $`M(v)=\kappa`$, and let $`v(t)`$ be the orbit of $`H_J`$. While $`v(t)\in𝒰_J(\xi)`$, $`|dI_n/dt|=|\{I_n,P_J\}|\le y_n\partial_{y_n}[P_J](y)\le\|P_J\|_J\le e^{-4.4\ell_J}`$, $`y=y(v(t))`$. By (10.1) $`v(t)`$ stays in $`𝒰_J(\xi)`$ for $`|t|\le T`$, Step 1 applies to $`v(t)`$, and $`|E(v(t))-E(v)|\le1/100`$. For $`u=\Psi(v)`$, $`\Psi(v(t))`$ is the orbit of $`𝓗`$, so by (2.2) $`|E(\Phi^N_tu)-E(u)|\le1/10+1/100+1/10\le1`$ for $`|t|\le T`$.

*Step 3. Measure.* Let $`K_\kappa=\Psi(\{v:I(v)\in\Xi_J,M(v)=\kappa\})`$, a compact set. $`\Psi`$ preserves $`d\mathrm{Leb}`$ and $`dM`$, hence the Leray form $`m_\kappa`$ $`(d\mathrm{Leb}=dM\wedge m_\kappa)`$ on every level $`\{M=\kappa\}`$, $`\kappa>0`$. By Step 1

```math
𝐏_\kappa(K_\kappa)=\int_{I(v)\in\Xi_J}e^{-E(\Psi(v))}dm_\kappa(v)/\int e^{-E}dm_\kappa\ge e^{-1/10}𝐏_\kappa(I\in\Xi_J) .
```

If $`I\in𝒯`$ and $`I`$ avoids the events of Lemma 8.2 for $`i=0,\dots,J`$, then inductively $`I|_{\mathrm{In}_i}\in\Xi_i`$ for all $`i\le J`$. So $`𝐏_\kappa(I\in\Xi_J)\ge𝐏_\kappa(I\in𝒯)-\sum_ie^{-0.03\ell_i}\ge𝐏_\kappa(I\in𝒯)-1/8`$.

*Step 4.* Under $`\rho_N`$ the variables $`I_n/a_n`$ are independent and exponential with mean 1, so $`\rho_N(I\notin𝒯)\le\sum_n(\epsilon_*\langle n\rangle^{-2}+e^{-10\lambda_n})\le1/100`$, and $`M\le\sum10\lambda_na_n\le\kappa_0`$ on $`𝒯`$. By Markov's inequality, $`\kappa=M`$ lies with probability $`\ge1-9/100`$ in the set $`𝒢`$ of those $`\kappa\in(0,\kappa_0]`$ with $`𝐏_\kappa(I\notin𝒯)\le1/8`$. For $`\kappa\in𝒢`$ the closed set $`A`$ in (★) satisfies $`𝐏_\kappa(A)\ge𝐏_\kappa(K_\kappa)\ge e^{-1/10}\cdot3/4`$. (Everything constructed in Sections 7–10 depends on $`\kappa`$, but only this lower bound for each single $`\kappa`$ is used.) Integrating over $`\kappa`$ gives $`\rho_N(A)\ge0.9\cdot0.67>1/4`$. This proves (★), Proposition 1 and the Theorem. ∎

## 11. Comments

**What is settled.** The claim, for every real polynomial $`f`$ with $`f(0)=0`$, $`f'(0)\ne0`$, with explicit $`a_n`$ and a bounded density; hence also the three weaker statements in Section 0. The sign of $`f'(0)`$ plays no role.

**What is not settled.** Larger $`a_n`$: $`\lambda_0`$ must be large (small data: $`\rho`$ is concentrated on $`\|u\|_{H^1}\lesssim e^{-\lambda_0+o(\lambda_0)}`$) and $`\theta\le1/100`$; nothing is said for slower, e.g. polynomial, decay of $`a_n`$. No value of $`\lambda_*`$ (the crude count in the proof of Lemma 4.2(d) needs an astronomically large $`\lambda_0`$, for $`\theta=1/100`$ of order $`10^{1500}`$; this comes from replacing $`\lambda_n`$ by $`|n|^\theta`$ in one sum, which drops a factor $`e^{-\varepsilon\lambda_0}`$; by a rough count, not part of the proof, keeping it would give about $`10^{20}`$), no uniqueness or ergodic properties of $`\mu`$, no description of the motion. $`f'(0)=0`$ is excluded ($`f'(0)\ne0`$ is used only for the choice of $`\kappa_0`$ and in Lemma 8.1). $`f`$ polynomial is used only for the finiteness in Lemma 2.1 and §7.3.

**Delicate points.** (1) (2.1): after freezing the mass no monomial is linear in $`I_n`$ without $`u_n`$; with the weights $`t_\nu`$ this gives the decay $`1/\max(\langle l\rangle,\langle n\rangle)`$ in (6.2), without which the twist could not be controlled uniformly in $`N`$. (2) Lemma 5.1 holds coefficientwise in $`z=y-\zeta`$, not in $`y`$; this is why $`\zeta_n`$ is built into $`𝒴_i`$. (3) The choice of $`\eta_i`$, $`K_i`$: terms with 6 legs $`\lambda_n\ge\ell_{i+1}`$ or 4 legs $`\lambda_n\ge5.5\ell_{i+1}`$ are not treated at step $`i`$ but are small enough at step $`i+1`$ (Lemma 4.1); all others have at most 3 far legs (divisors, Lemma 4.2(b)) and a low leg if $`|k|\ge6`$ (twist). (4) Lemma 8.1 compares two points of a closed set without interior or convexity; case (b) is needed for this. (5) The measure estimate is made on $`\{M=\kappa\}`$, so the direction $`e`$ must satisfy $`\sum e_n=0`$. (6) The variation of $`E`$ is summable over the infinitely many outer modes only because of the cancellation in Lemma 4.2(c). (7) All smallness is of the form $`𝔭_ie^{-\varepsilon\ell_i}`$; the exponents were checked in exact rational arithmetic: $`-4.4+2.06+2.201<0`$ (Lie series), $`-4.4-0.13<-4.4\cdot1.01`$ (next step), $`-4.53+2\cdot2.2008<0`$ (Hessian), $`-2.32+2.12<0`$ (Lemma 8.1(b)), $`2.02+0.006-2.06<0`$ (measure).

**Status.** Written by an AI agent and reread line by line by the author. Other AI agents checked it for the author (Sections 1–6; Sections 7–10, taking Sections 2–6 as given; the whole); these checks are separate from the three audits. No human referee has read it. The numerical tests of the author were sanity checks only; they are not part of the proof and are not published here.

**Sources.** Classical facts used without proof: Pringsheim's theorem on power series with nonnegative coefficients, Newton's identities, Schur's test, the Lusin–Souslin theorem, weak-star compactness, Liouville's theorem. The general scheme (normal forms with small divisors, frequencies modulated by the actions) is that of KAM theory for Hamiltonian PDE. From J. Bernier, M. Procesi, "Lagrangian invariant tori for completely resonant nonlinear Schrödinger equations", arXiv:2610.26044v1 (19 Oct 2026; an unrefereed preprint, of which I read pp. 1–13 and Lemmas 6.4, 6.7) I took the idea that mass conservation removes the non-decaying part of the frequency Jacobian, that the rest decays like $`1/(1+|i|+|j|)`$, and that a Hilbert type inequality then controls the twist on $`\ell^2`$. The first of these ideas is credited there (p. 10) to J. Bernier, B. Grébert, T. Robert, "Infinite dimensional invariant tori for nonlinear Schrödinger equations", arXiv:2412.11845v2 (12 Feb 2025). Property (2.1) is a form of Lemma 2.11 of that paper, which goes back to the proof of Proposition 2.2 in Y. Deng, A. Nahmod, H. Yue, "Invariant Gibbs measures and global strong solutions for nonlinear Schrödinger equations in dimension two", Ann. of Math. 200 (2024), 399–486. Lemma 4.2(b) is of the same kind as Lemma 6.4 of arXiv:2610.26044v1 (a lower bound for the divisor with three large modes), and the comparison of two points on a line in Section 8 is of the same kind as Lemma 6.5 there. All these steps are proved above. The paper of Bernier and Procesi constructs full dimensional invariant tori, which its authors describe as not maximal; it does not contain the present statement, and none of its results is used: the corresponding steps are proved above. The reduction in Section 1, the weights of Section 3, the norm of Section 5, the conditional measure estimate of Section 8 and the control of $`E`$ in Section 9 were made for this proof. For times $`\varepsilon^{-M}`$ the mechanism (random small data, frequencies modulated by the actions through the cubic term, small divisors excluded with small probability) is in J. Bourgain, "On diffusion in high-dimensional Hamiltonian systems and PDE", J. Anal. Math. 80 (2000), 1–35, and in J. Bernier, E. Faou, B. Grébert, "Rational normal forms and stability of small solutions to nonlinear Schrödinger equations", arXiv:1812.11414v1 (29 Dec 2018). Invariant measures on smooth functions were known for integrable equations (M. Sy, arXiv:1601.05055v2, Benjamin–Ono, $`C^\infty(𝕋)`$) and, by inviscid limits, on Sobolev spaces of finite order (S. Kuksin, A. Shirikyan, J. Phys. A 37 (2004), 3805–3822; M. Sy, arXiv:1905.03866v7); absolute continuity with respect to a Gaussian measure is not proved there. A short web search on 30 December 2026 found no text that proves the statement; the nearest measure theoretic result I saw is L. Biasco, L. Corsi, G. Gentile, M. Procesi, arXiv:2412.02648v2 (only abstract and beginning of the introduction read, not used here), on a family of NLS with a convolution potential as external parameter: there a set of Gevrey data of positive measure lies on invariant tori.

---

First part: [`INDEPENDENT-PROOF.md`](INDEPENDENT-PROOF.md). Supplements: [`INDEPENDENT-PROOF-DETAILS.md`](INDEPENDENT-PROOF-DETAILS.md).
