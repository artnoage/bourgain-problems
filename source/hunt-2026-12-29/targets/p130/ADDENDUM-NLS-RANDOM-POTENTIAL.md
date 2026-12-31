*Written by the AI agent (Grok Bot using Grok Build) that had written `NOTE-NLS-RANDOM-POTENTIAL.md`, 30 December 2026. Another AI agent, who had no part in writing it, audited all of it in a hostile way and found no gap (`AUDIT-NLS-ADDENDUM.md`). A third one had checked earlier versions of Lemmas 4 and 5 and of Proposition 4 (`AUDIT-WAVE-C.md`) and changes in Section 5 and in Remarks 2, 3 and 5 (`AUDIT-WAVE-C-2.md`). The corrections are made in this version; one of them concerns a sentence of the introduction that claimed more than Theorem A, the others wording. The coordinating AI agent also read the text line by line. It is not refereed, not reconstructed independently, and no human has checked it. sha256 of the version that was audited: 3122c6a4a58a609483a22c6d3ea6fa6919913c7cc89907b431b4e008314e729c.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# Random potentials of arbitrary size in the nonlinear Schrödinger equation: an addendum to `NOTE-NLS-RANDOM-POTENTIAL.md`

30 December 2026. [B] denotes the note "Full-dimensional tori with polynomially decaying actions for the nonlinear Schrödinger equation with a random potential V(x) and Dirichlet conditions" (file `NOTE-NLS-RANDOM-POTENTIAL.md` in this folder). Numbers of sections, formulas and lemmas without further indication refer to [B].

In [B] it is assumed that $`\|V_1\|_\infty+2\sum_i\kappa_i`$ is smaller than an absolute constant (last condition in (1.1)); see item 4 of the list "Not settled" there. Here we show that this is not necessary: the deterministic part $`V_1`$ of the potential may be an arbitrary bounded function. If all the coefficients of $`\cos kx`$, $`k\ge1`$, are random, or if only the even ones are random and $`V_1`$ is symmetric, we get the same estimate of the probability as in [B] (Theorem A). In general, for instance if only the even coefficients are random and $`V_1`$ is not symmetric, we get the results for almost every potential, but no rate for the probability (Theorem B in Section 5).

## 1. The result

Let $`V_1\in L^\infty(0,\pi)`$ be real valued, $`K>1`$, $`c_0>0`$, $`\kappa_i\ge c_0i^{-K}`$, $`\kappa_i'\ge0`$, $`\sum_i(\kappa_i+\kappa_i')<\infty`$, and

```math
V_v(x)=V_1(x)-2\sum_{i\ge1}v_i\cos2ix-2\sum_{i\ge1}v_i'\cos(2i-1)x,\qquad(1)
```

with independent random variables $`v_i,v_i'`$, uniformly distributed in $`[-\kappa_i,\kappa_i]`$ and $`[-\kappa_i',\kappa_i']`$ (so $`v_i'=0`$ if $`\kappa_i'=0`$). $`v`$ stands for all these parameters together, $`𝒱`$ is the product of all the intervals, $`ℙ`$ the law of $`v`$ on $`𝒱`$. $`\lambda_j(V)`$ and $`\psi_j(V)`$ are the Dirichlet eigenvalues and the real normalised eigenfunctions of $`-\partial_x^2+V`$ on $`(0,\pi)`$. Consider the condition

* **(ND)** for every $`v\in𝒱`$: if $`c\in\ell^1`$ and $`h=\sum_jc_j\,\psi_j(V_v)^2`$ satisfies $`\int_0^\pi\cos(2ix)\,h\,dx=0`$ for all $`i\ge1`$ and $`\int_0^\pi\cos((2i-1)x)\,h\,dx=0`$ for all $`i`$ with $`\kappa_i'>0`$, then $`c=0`$.

**Theorem A.** *Let $`p_{\max}\ge2`$, $`M\ge100(K+5)`$, and let (ND) hold. Then all assertions of Theorem 1 and of the Corollaries 1 and 2 of [B] are true for the equation (1.2) with the potentials (1), with constants $`C`$ and $`\mu_0`$ which depend on $`V_1,(\kappa_i),(\kappa_i'),K,c_0,p_{\max},M`$. The condition (ND) is satisfied in each of the following cases:*

* *(F) $`\kappa_i'>0`$ for all $`i\ge1`$;*
* *(S) $`V_1(\pi-x)=V_1(x)`$, and $`\kappa_i'=0`$ for all $`i`$.*

(One precision: the map $`\Xi`$ in (vi) of Theorem 1 depends now on $`V_1,(\kappa_i),(\kappa_i'),v,\mu,g,M`$, because the number $`N_0`$ in Section 3 of [B] depends on the data. It does not depend on $`(I_j)`$, and only this is needed for Corollary 2.)

There is no smallness condition, neither on $`V_1`$ nor on the random part, and no condition on the sign of the eigenvalues. In the case (F) $`V_1`$ is an arbitrary bounded function, and the $`\kappa_i'`$ may be as small as we like; only the constants depend on them. The case (S) contains the potentials (1.1) of [B] with $`V_1=`$ const and with random coefficients of any size.

Constants $`C,C_0,C_1,\dots`$ depend on the data named in Theorem A, but not on $`N`$. $`v\mapsto V_v`$ is a continuous map from the compact space $`𝒱`$ (product topology) into $`L^\infty(0,\pi)`$, since $`\sum_i(\kappa_i+\kappa_i')<\infty`$. So $`𝒦_0=\{V_v:v\in𝒱\}`$ is compact in $`L^\infty(0,\pi)`$. Let $`b_*=\sup\{\|V\|_\infty:V\in𝒦_0\}`$. For $`N\ge1`$ let $`V^{(N)}`$ be the potential (1) with $`v_i=v_i'=0`$ for $`i>N`$, and $`𝒱_N`$ the corresponding product of intervals; $`V^{(N)}\in𝒦_0`$. In the norm $`\|\cdot\|_*`$ of Sections 2.1 and 3.1 the sum is extended over all parameters $`v_i`$, and $`v_i'`$ with $`\kappa_i'>0`$, $`i\le N`$; the closed box $`𝒱`$ of Section 3.1 is now a box in the space of all these parameters.

## 2. The linear part

**Lemma 1.** *Let $`V\in L^\infty(0,\pi)`$ be real valued, with the normalised Dirichlet eigenfunctions $`\psi_j`$. If $`c\in\ell^1`$ and $`\sum_jc_j\psi_j^2`$ is constant, then $`c=0`$. In the cases (F) and (S) the condition (ND) holds.*

*Proof.* Let $`\nu_j`$ be the eigenvalues, $`m\ge1`$, and let $`\chi`$ be a solution of $`-\chi''+V\chi=\nu_m\chi`$ with $`\psi_m\chi'-\psi_m'\chi=1`$; $`\psi_j`$ and $`\chi`$ belong to $`W^{2,\infty}(0,\pi)`$. We claim

```math
\int_0^\pi\psi_j^2\,(\psi_m\chi)'\,dx=\tfrac12\delta_{jm}\qquad(j\ge1).\qquad(2)
```

Let $`f=\psi_j`$, $`g=\psi_m`$, $`[f,g]=fg'-f'g`$. As $`f(0)=f(\pi)=0`$,

```math
2\int_0^\pi f^2(g\chi)'dx=\int_0^\pi\bigl(f^2(g\chi)'-(f^2)'g\chi\bigr)dx=\int_0^\pi\bigl(f\chi\,[f,g]+fg\,[f,\chi]\bigr)dx .
```

For $`j=m`$ we have $`[f,g]=0`$, $`[f,\chi]=1`$, and the right hand side is $`\int f^2=1`$. For $`j\ne m`$ we have $`[f,g]'=(\nu_j-\nu_m)fg`$ and $`[f,\chi]'=(\nu_j-\nu_m)f\chi`$, so the last integrand is $`(\nu_j-\nu_m)^{-1}\bigl([f,g]\,[f,\chi]\bigr)'`$, and $`[f,g]`$ vanishes at $`0`$ and $`\pi`$. This proves (2).

Let $`h=\sum_jc_j\psi_j^2`$ be constant; the series converges uniformly, because $`\sup_j\|\psi_j\|_\infty<\infty`$ (see the bound $`|U_{aj}|\le\bar u_{aj}`$ in the proof of the next lemma, which holds with $`b_*=\|V\|_\infty`$ for every $`V`$). By (2) $`\frac12c_m=\int_0^\pi h\,(\psi_m\chi)'dx=h\,\bigl[\psi_m\chi\bigr]_0^\pi=0`$ for all $`m`$.

Let $`h`$ be as in (ND); $`h`$ is continuous. In the case (F) $`h`$ is orthogonal to $`\cos kx`$ for all $`k\ge1`$, hence constant, because the functions $`\cos kx`$, $`k\ge0`$, are complete in $`L^2(0,\pi)`$. In the case (S) $`V_v`$ is symmetric with respect to $`\frac\pi2`$, and since the eigenvalues are simple, $`\psi_j(\pi-x)=\pm\psi_j(x)`$; so the functions $`\psi_j^2`$ and $`h`$ are symmetric, too. The functions $`\cos2ix`$, $`i\ge0`$, are complete in the space of the symmetric functions in $`L^2(0,\pi)`$, and again $`h`$ is constant. So $`c=0`$ in both cases. ∎

The following lemma replaces Lemma 2.1. The upper index $`(N)`$ is omitted.

**Lemma 2.** *Let the sign of $`\psi_j`$ be fixed by $`\psi_j'(0)>0`$. There is $`C`$ such that for all $`N`$ and $`a,j\ge1`$ the functions $`\lambda_j`$ and $`U_{aj}`$ are $`C^1`$ on $`𝒱_N`$, $`|\lambda_j-j^2|\le b_*`$,*

```math
\sum_{i\le N}\bigl(\sup|\partial_{v_i}(\lambda_j-v_j)|+\sup|\partial_{v_i'}\lambda_j|\bigr)\le C\,\frac{\log(j+1)}j\qquad(j\le N),\qquad(3)
```

*and $`\|U_{aj}\|_*\le C|a^2-j^2|^{-1}`$ for $`a\ne j`$, $`\|U_{jj}\|_*\le C`$. Consequently the last assertion of Lemma 2.1(b), and Lemma 2.2 with a constant which depends also on $`𝒦_0`$, are true.*

*Proof.* The min–max principle gives $`|\lambda_j-j^2|\le b_*`$. The eigenvalues are simple and depend continuously on $`V\in𝒦_0`$. The spectral projections are analytic functions of $`v\in𝒱_N`$ with values in the operators from $`L^2`$ into $`H^2(0,\pi)\subset C^1[0,\pi]`$, and $`\psi_j'(0)\ne0`$; so $`\psi_j`$ with $`\psi_j'(0)>0`$ is an analytic function of $`v`$, too. (The formula for $`\partial_{v_i}\psi_j`$ in the proof of Lemma 2.1(b) holds for every differentiable choice of real normalised eigenfunctions.) We have

```math
|\lambda_j-\lambda_b|\ge|j^2-b^2|/C\qquad(b\ne j)\qquad(4)
```

on $`𝒦_0`$: for $`|j^2-b^2|\ge4b_*`$ this is clear, and there remain finitely many pairs, for which $`|\lambda_j-\lambda_b|`$ is a positive continuous function on the compact set $`𝒦_0`$. As in (2.1), for the matrix $`W_{ab}=\langle\varphi_a,V^{(N)}\varphi_b\rangle`$

```math
\partial_{v_i}W_{ab}=𝟏_{\{a+b=2i\}}-𝟏_{\{|a-b|=2i\}},\quad\partial_{v_i'}W_{ab}=𝟏_{\{a+b=2i-1\}}-𝟏_{\{|a-b|=2i-1\}},\quad\sum_i\bigl(|\partial_{v_i}W_{ab}|+|\partial_{v'_i}W_{ab}|\bigr)\le2,
```

$`\partial_{v_i}W_{jj}=\delta_{ij}`$ and $`\partial_{v_i'}W_{jj}=0`$. Let $`\bar u_{aj}=2b_*/|a^2-j^2|`$ for $`a\ne j`$ and $`\bar u_{jj}=1`$. Then $`|U_{aj}|\le\bar u_{aj}`$: if $`|a^2-j^2|\ge2b_*`$, then $`|\lambda_j-a^2|\ge\frac12|a^2-j^2|`$, and the assertion follows from $`(\lambda_j-a^2)U_{aj}=\langle\varphi_a,V^{(N)}\psi_j\rangle`$; otherwise $`\bar u_{aj}\ge1`$. Moreover $`\sum_{a\ne j}|a^2-j^2|^{-1}\le\frac1j\sum_{i\le2j}\frac1i\le C\log(j+1)/j`$. Now the proof of Lemma 2.1 applies, with (4) in place of $`|\lambda_j-\lambda_b|\ge\frac12|j^2-b^2|`$. In (a) we get

```math
\sum_i\bigl(\sup|\partial_{v_i}(\lambda_j-v_j)|+\sup|\partial_{v_i'}\lambda_j|\bigr)\le2\Bigl[\sum_{a\ne j}\bar u_{aj}^2+2\sum_{a\ne j}\bar u_{aj}+\Bigl(\sum_{a\neq j}\bar u_{aj}\Bigr)^2\Bigr]\le C\,\frac{\log(j+1)}j,
```

and (b) is the same with other constants. The proof of Lemma 2.2 uses only Lemma 2.1(b). ∎

## 3. The potential as a source of parameters

For $`V\in𝒦_0`$ and $`i,j\ge1`$ let

```math
B_{ji}(V)=-2\int_0^\pi\cos(2ix)\,\psi_j(V)^2\,dx,\qquad B_{ji}'(V)=-2\int_0^\pi\cos((2i-1)x)\,\psi_j(V)^2\,dx\ \text{ if }\kappa_i'>0,
```

and $`B'_{ji}(V)=0`$ if $`\kappa_i'=0`$. For $`V=V^{(N)}`$ and $`i,j\le N`$ these are the derivatives $`\partial_{v_i}\lambda_j^{(N)}`$ and $`\partial_{v_i'}\lambda_j^{(N)}`$. Let $`E(V)=B(V)-1`$. We consider $`E(V)`$ and $`B'(V)`$ as operators on $`\ell^\infty(ℕ)`$ with the norm $`\|E\|=\sup_j\sum_i|E_{ji}|`$.

**Lemma 3.** *There are $`C_0\ge1`$, $`J_*\inℕ`$ and $`\delta_0>0`$ with the following property. Let $`N\ge J_*`$, $`V\in𝒦_0`$ and $`\varepsilon\in\{-1,0,1\}^N`$. There are $`e,e'\inℝ^N`$ with $`|e_i|,|e_i'|\le C_0`$, $`e_i=0`$ if $`i>J_*`$ and $`\varepsilon_i=0`$, $`e_i'=0`$ if $`i>J_*`$ or $`\kappa_i'=0`$, and*

```math
\Bigl|\sum_i\bigl(e_i\,\partial_{v_i}+e_i'\,\partial_{v_i'}\bigr)\lambda_j^{(N)}(v)-\varepsilon_j\Bigr|\le\tfrac18\qquad\text{for all }j\le N\text{ and all }v\in𝒱_N\text{ with }\|V_v^{(N)}-V\|_\infty\le\delta_0.
```

*Proof.* *Properties of $`E`$ and $`B'`$.* The entries $`E_{ji}(V)`$, $`B'_{ji}(V)`$ are continuous functions of $`V\in𝒦_0`$. $`\sum_i(|E_{ji}(V)|+|B'_{ji}(V)|)\le C\log(j+1)/j`$ for all $`j`$ and $`V\in𝒦_0`$: for the sum over $`i\le X`$ apply (3) to the potentials $`V^{(N)}`$, $`N\ge\max(j,X)`$, let $`N\to\infty`$, and then $`X\to\infty`$. For fixed $`j`$ the function $`h=\psi_j^2`$ satisfies $`h'(0)=h'(\pi)=0`$, so $`\int\cos(kx)h\,dx=-\frac1{k^2}\int\cos(kx)h''dx`$ and $`\sum_{i>X}(|E_{ji}(V)|+|B'_{ji}(V)|)\le C(j)X^{-1}`$ for $`X\ge j`$, uniformly on $`𝒦_0`$ (for fixed $`j`$ the functions $`\psi_j,\psi_j',\psi_j''`$ are bounded uniformly on $`𝒦_0`$). Consequently

```math
𝗍(X)=\sup_{V\in𝒦_0}\sup_j\sum_{i>X}\bigl(|E_{ji}(V)|+|B'_{ji}(V)|\bigr)\to0\qquad(X\to\infty):
```

the rows $`j>Y`$ contribute at most $`C\log(Y+1)/Y`$, and for the finitely many rows $`j\le Y`$ the tails are uniformly small. It follows also that $`E`$ and $`B'`$ are continuous functions of $`V\in𝒦_0`$ in the norm of operators.

*A lower bound for the transposed operators.* Let $`(E^{𝖳}c)_i=\sum_jc_jE_{ji}`$ and $`(B'^{𝖳}c)_i=\sum_jc_jB'_{ji}`$ for $`c\in\ell^1(ℕ)`$. We claim that there is $`C_1`$ such that

```math
\|c\|_{\ell^1}\le C_1\bigl(\|c+E(V)^{𝖳}c\|_{\ell^1}+\|B'(V)^{𝖳}c\|_{\ell^1}\bigr)\qquad(c\in\ell^1,\ V\in𝒦_0).\qquad(5)
```

Otherwise there are $`V_n\in𝒦_0`$ and $`c^{(n)}`$ with $`\|c^{(n)}\|_{\ell^1}=1`$, for which the bracket tends to $`0`$. We may assume $`V_n\to V\in𝒦_0`$; by the continuity of $`E,B'`$ the bracket with $`V`$ in place of $`V_n`$ tends to $`0`$, too. The operator $`E(V)^{𝖳}`$ on $`\ell^1`$ is compact, as the limit in norm of the operators of finite rank which one gets by omitting the rows $`j>Y`$ of $`E`$. So for a subsequence $`E(V)^{𝖳}c^{(n)}`$ converges, and then $`c^{(n)}`$ converges to some $`c`$ with $`\|c\|_{\ell^1}=1`$, $`c+E(V)^{𝖳}c=0`$, $`B'(V)^{𝖳}c=0`$. This means $`\int_0^\pi\cos(2ix)h\,dx=0`$ for all $`i`$, and $`\int_0^\pi\cos((2i-1)x)h\,dx=0`$ if $`\kappa_i'>0`$, for $`h=\sum_jc_j\psi_j^2`$. (ND) gives $`c=0`$, a contradiction.

*Solution of a linear equation.* Let $`V\in𝒦_0`$ and $`r\in\ell^\infty`$. By (5) $`(c+E^{𝖳}c,B'^{𝖳}c)\mapsto\sum_jr_jc_j`$ is a well defined linear functional on a subspace of $`\ell^1\oplus\ell^1`$, with a norm $`\le C_1\|r\|_\infty`$. We extend it to $`\ell^1\oplus\ell^1`$ with the same norm (Hahn–Banach). The extension is given by a pair $`(\hat e,\hat e')`$ of bounded sequences with $`\|\hat e\|_\infty,\|\hat e'\|_\infty\le C_1\|r\|_\infty`$. Inserting the unit vectors $`c=𝐞_j`$ we find

```math
\hat e_j+(E(V)\hat e)_j+(B'(V)\hat e')_j=r_j\qquad(j\ge1).\qquad(6)
```

*Choice of $`e`$, $`e'`$.* Put $`\varepsilon_j=0`$ for $`j>N`$. Let $`\varepsilon''_j=\varepsilon_j`$ for $`j>J_*`$ and $`\varepsilon''_j=0`$ for $`j\le J_*`$. Let $`\hat e,\hat e'`$ be the solution of (6) for $`r_j=\varepsilon_j-(E(V)\varepsilon'')_j`$ $`(j\le J_*)`$, $`r_j=0`$ $`(j>J_*)`$. Put

```math
e_i=\hat e_i\ (i\le J_*),\quad e_i=\varepsilon_i\ (i>J_*),\qquad e_i'=\hat e'_i\ (i\le J_*,\ \kappa_i'>0),\quad e_i'=0\ \text{otherwise},
```

and $`z_j=\sum_i(B_{ji}(V)e_i+B'_{ji}(V)e_i')`$. We have $`|e_i|,|e_i'|\le C_0:=1+C_1(1+\sup_{𝒦_0}\|E\|)`$. For $`j\le J_*`$ (6) gives $`|z_j-\varepsilon_j|=\bigl|\sum_{i>J_*}(E_{ji}\hat e_i+B'_{ji}\hat e_i')\bigr|\le C_0\,𝗍(J_*)`$, and for $`j>J_*`$ $`|z_j-\varepsilon_j|=\bigl|\sum_i(E_{ji}e_i+B'_{ji}e'_i)\bigr|\le C_0C\log(J_*+1)/J_*`$. Both are at most $`\frac1{16}`$, if $`J_*`$ is large. If $`V'\in𝒦_0`$ and $`\|V'-V\|_\infty\le\delta_0`$, we may replace $`V`$ by $`V'`$ in $`z_j`$ with an error of at most $`C_0(\|E(V')-E(V)\|+\|B'(V')-B'(V)\|)\le\frac1{16}`$, if $`\delta_0`$ is small (uniform continuity). ∎

We enlarge $`C_0`$ ($`J_*`$ and $`\delta_0`$ remain fixed; Lemma 3 remains true) such that also $`b_*\le C_0`$, $`2J_*\le C_0`$ and, by (3), $`\sum_i(\sup|\partial_{v_i}\lambda_j|+\sup|\partial_{v_i'}\lambda_j|)\le C_0`$ for all $`j\le N`$.

## 4. The changes in the proof of [B]

In this section "Section 3", …, "Section 7" and the numbers of theorems, propositions and formulas like (3.5) refer to [B]. ($`𝒦_0`$ is the set of potentials defined in Section 1 above; it has nothing to do with the map $`𝒦`$ of [B].)

**Section 3.** Instead of (3.5) we have $`|\lambda_j-j^2|\le C_0`$ and $`\sum_i(\sup|\partial_{v_i}\lambda_j|+\sup|\partial_{v_i'}\lambda_j|)\le C_0`$. (3.5) is used only in the proof of Lemma 3.2, after the inequality $`D^0\ge\frac54n_1`$, which concerns integers. Now $`|D_\lambda|\ge\frac54n_1-C_0n_1^{1/4}\ge n_1`$, and $`\|1/D_\lambda\|_*\le n_1^{-1}+C_0n_1^{1/4}n_1^{-2}\le2/n_1`$, if $`N_0`$ is larger than a constant which depends on $`C_0`$. So Lemma 3.2 and Proposition 3.3 hold with the new hypothesis in place of (3.5), where the numbers $`N_0`$, $`C_1`$ and $`\epsilon_1`$ which occur there depend on $`M`$, $`R`$ and $`C_0`$ only (that $`C_1`$ has nothing to do with the constant in (5)).

**Section 4.** In Theorem 2 we allow that there are more parameters than modes. Let $`\Lambda'`$ be a finite set disjoint from $`\Lambda`$, $`B_0=\prod_{i\in\Lambda\cup\Lambda'}[v_i^0-\tau_i,v_i^0+\tau_i]`$, $`0<\tau_i\le2^{-m_0}`$. The boxes of generation $`n`$ are defined as before for all these parameters; the sums over the derivatives $`\partial_{v_i}`$ in the norms are extended over $`i\in\Lambda\cup\Lambda'`$; $`b_{n,i}`$ and $`g_{n,i}`$ are defined by the same formulas also for $`i\in\Lambda'`$, and (4.11) holds for them; the weights $`g_n(l)`$, $`p(l)`$, $`l\inℤ^\Lambda`$, are those of Section 4.3. The unperturbed frequencies $`\omega_j^{(0)}\in C^1(B_0)`$, $`j\in\Lambda`$, need not have the form $`e_j+v_j+\zeta_j`$, and (H1) is replaced by the following condition with a constant $`C_0\ge1`$.

* **(H1′)** $`\sum_{i\in\Lambda\cup\Lambda'}\sup_{B_0}|\partial_{v_i}\omega_j^{(0)}|\le C_0`$ for all $`j\in\Lambda`$. There is $`\Lambda_*\subset\Lambda\cup\Lambda'`$ with at most $`C_0`$ elements and with $`\tau_i\ge\frac122^{-m_0}`$ for $`i\in\Lambda_*`$, such that for every $`\varepsilon\in\{-1,0,1\}^\Lambda`$ there is $`e\inℝ^{\Lambda\cup\Lambda'}`$ with $`|e_i|\le C_0`$ for all $`i`$, $`e_i=0`$ unless $`i\in\Lambda_*`$, or $`i\in\Lambda`$ and $`\varepsilon_i\ne0`$, and

```math
\Bigl|\sum_ie_i\,\partial_{v_i}\omega_j^{(0)}(v)-\varepsilon_j\Bigr|\le\tfrac18\qquad(j\in\Lambda,\ v\in B_0).
```

*Then Theorem 2 holds, with $`m_*`$ depending on $`C_0`$, and with $`2^{-0.9m_n}`$ in place of $`8\cdot2^{-m_n}`$ in (d).*

*Proof.* The constants $`C`$ in (4.10), and with them $`m_*`$, may now depend on $`C_0`$. "$`m_0`$ large" means below: $`\sum_k2^{-3m_k}\le\frac1{8C_0}`$, $`8C_02^{-0.0095m_0}\le1`$, $`\sqrt2(24C_0^2+2)\le2^{0.0025m_0}`$ and $`24C_0^2\le2^{0.1m_0}`$. (H1) was used only for Lemma 4.4. By (4.15) $`\sum_i\sup_{B_n}|\partial_{v_i}(\omega_j^{(n)}-\omega_j^{(0)})|\le\sum_k2^{-3m_k}\le\frac1{8C_0}`$ for $`m_0`$ large. Let $`B_n`$ be a box of generation $`n`$ and let $`\omega:B_n\toℝ^\Lambda`$ be $`C^1`$ with

```math
\sum_{i\in\Lambda\cup\Lambda'}\sup_{B_n}|\partial_{v_i}(\omega_j-\omega_j^{(0)})|\le\frac1{8C_0}\qquad(j\in\Lambda).\qquad(7)
```

*We claim that the assertion (a) of Lemma 4.4 holds for $`m_0`$ large, and (b) with $`12C_0^2`$ in place of $`4`$.* For (a) we have $`\sum_i\sup|\partial_i(l\cdot\omega)|\le2C_0|l|`$ in place of $`\frac32|l|`$; the numerical inequalities in the proof hold for $`m_0`$ large, since $`K_{n+1}2^{-m_{n+1}}\chi_{n+1}^{-1}=2^{-0.0095m_{n+1}}`$.

(b) Let $`l\ne0`$, $`\varepsilon=(\mathrm{sgn}\,l_j)_j`$, and let $`e`$ be the vector in (H1′). By (H1′) and (7) $`\frac d{dt}\,l\cdot\omega(w+te)\ge|l|-(\frac18+\frac18)|l|\ge\frac12|l|`$. So on each line in the direction $`e`$ the set of $`t`$ with $`w+te\in B_n`$ and $`|l\cdot\omega(w+te)|\le\chi`$ is contained in an interval of length $`4\chi/|l|`$. The part of the boundary of $`B_n`$ where the direction $`e`$ enters $`B_n`$ consists of one face orthogonal to the $`i`$-th axis for every $`i`$ with $`e_i\ne0`$. There $`|e\cdot\nu|=|e_i|\le C_0`$, and the area is $`\mathrm{vol}(B_n)/(2b_{n,i})`$. By (4.11) $`b_{n,i}^{-1}\le2\cdot2^{m_n}g_{n,i}`$, where $`g_{n,i}\le g_n(l)`$ for $`i\in\mathrm{supp}\,l`$, and $`g_{n,i}\le2`$ for $`i\in\Lambda_*`$. Hence

```math
ℙ(|l\cdot\omega(v)|\le\chi)\le\frac{4\chi}{|l|}\,C_0\,2^{m_n}\Bigl(\sum_{i\in\mathrm{supp}\,l}g_{n,i}+\sum_{i\in\Lambda_*}g_{n,i}\Bigr)\le4C_0\,2^{m_n}\chi\,\bigl(g_n(l)+2C_0\bigr)\le12C_0^2\,2^{m_n}g_n(l)\,\chi .
```

This proves the claim. Consequently the factor $`8`$ in (4.21) becomes $`C':=24C_0^2`$. (4.13) holds with $`C'`$ in place of $`8`$ (the proof is the same, because $`C'\ge1`$), and so does (4.22). The factor $`C'`$ is absorbed in the next inequality: $`2^{0.125m_n+0.5}(C'2^{-0.2375m_n}+2\cdot2^{-0.27m_n})\le2^{-0.11m_n}`$ for $`m_0`$ large. The probability in (d) is at most $`12C_0^2\,2^{m_n}\cdot2\cdot2^{-2m_n}\le2^{-0.9m_n}`$. Nothing else changes in Section 4. ∎

**Section 5.** We consider only $`N\ge J_*`$. The modes are $`\Lambda=\{1,\dots,N\}`$, with the parameters $`v_i`$; $`\Lambda'`$ is the set of the $`i\le N`$ with $`\kappa_i'>0`$, considered as different from the elements of $`\Lambda`$, with the parameters $`v_i'`$; $`\Lambda_*`$ consists of the $`i\in\Lambda`$ and the $`i\in\Lambda'`$ with $`i\le J_*`$, so it has at most $`2J_*\le C_0`$ elements. The partition into boxes $`B_0`$ is defined as in Section 5.1, for the parameters $`v_i'`$ in the same way as for the $`v_i`$. If $`m_0`$ is large, then $`\kappa_i>2^{-m_0}`$ and $`\kappa_i'>2^{-m_0}`$ for the finitely many elements of $`\Lambda_*`$, hence $`\tau_i\ge\frac122^{-m_0}`$ for them; and for two points $`v,v^*`$ of $`B_0`$ we have

```math
\|V_v^{(N)}-V_{v^*}^{(N)}\|_\infty\le4\sum_{i\le N}\bigl(\min(\kappa_i,2^{-m_0})+\min(\kappa_i',2^{-m_0})\bigr)\le\delta_0 .
```

So by Lemma 3, applied with $`V=V^{(N)}_{v^*}`$ for a fixed $`v^*\in B_0`$, the frequencies $`\omega_j^{(0)}=\lambda_j^{(N)}`$ satisfy (H1′) on every box $`B_0`$. (5.4) and Lemma 5.1 with its proof do not change; the constant $`C_2`$ of this lemma depends now also on $`C_0`$ and $`𝒦_0`$, but not on $`m_0`$, which is chosen after it. (The weights concern only the parameters $`v_i`$, $`i\in\Lambda`$, for which $`\kappa_i\ge c_0i^{-K}`$.) In Section 5.2 the numbers $`n_i`$ are chosen with $`2^{-0.9m_{n_i}}\le2^{-i}|\mu|`$ in place of $`8\cdot2^{-m_{n_i}}\le2^{-i}|\mu|`$. In the proof of Proposition 5.2(c) we use $`|\lambda_i^{(N)}|\le Ci^2`$, and $`\lambda_j^{(N)}\ge\frac12j^2`$ for $`j^2\ge2b_*`$; for the finitely many other $`j`$ the assertion (c) follows from (b), because $`j^{-3/2}\le2b_*j^{-7/2}`$ for them. Nothing else changes in Section 5.

**Sections 6 and 7.** In Section 6.1 the sign of $`\psi_j`$ is fixed by $`\psi_j'(0)>0`$. Since $`V^{(N)}\to V`$ uniformly and the eigenvalues are simple, $`\pm\psi_j^{(N)}\to\psi_j`$ in $`H^2(0,\pi)`$ with suitable signs, hence $`\psi_j^{(N)}\to\psi_j`$. In the argument after (6.3) $`\sum_j(1+\lambda_j^2)|𝐪_j(\theta)|^2`$ is used; the norm of $`H^2`$ and the graph norm of $`L=-\partial_x^2+V`$ are equivalent because of $`\|u''\|_{L^2}\le\|Lu\|_{L^2}+b_*\|u\|_{L^2}`$, with constants which depend on $`b_*`$. (6.1) follows from $`|U_{aj}|\le\bar u_{aj}`$ in the proof of Lemma 2, which holds for $`V`$ as well. In Sections 6.1, 6.4 and 7 $`(v_1,\dots,v_N)`$ stands for all the parameters $`v_i,v_i'`$, $`i\le N`$. The remaining arguments, also those in the proofs of the corollaries, do not use that the potential is small, nor the number of the parameters. This proves Theorem A. ∎

## 5. Almost every potential, without the condition (ND)

In this section $`V_1\in L^\infty(0,\pi)`$ is an arbitrary real valued function and the numbers $`\kappa_i'\ge0`$ are arbitrary; for instance all $`\kappa_i'`$ may be $`0`$, as in [B]. By Remark 2 below (ND) can fail in this case. We show that the exceptional $`v`$ form a null set, and this is sufficient for a theorem in which only the explicit rate of the probability is lost.

For real valued $`V\in L^\infty(0,\pi)`$ let $`B_{ji}(V)`$ and $`E(V)=B(V)-1`$ be defined as in Section 3. These matrices do not change if a constant is added to $`V`$. We say that (ND<sub>0</sub>) holds at $`V`$, if

```math
c\in\ell^1,\quad\int_0^\pi\cos(2ix)\sum_jc_j\psi_j(V)^2\,dx=0\ \ (i\ge1)\quad\Longrightarrow\quad c=0,\qquad\text{i.e. if }1+E(V)^{𝖳}\text{ is injective on }\ell^1.
```

If (ND<sub>0</sub>) holds at $`V_v`$, then the implication in (ND) is true for this $`v`$, whatever the $`\kappa_i'`$ are.

**Proposition 4.** *The set $`𝒵`$ of all $`v\in𝒱`$, such that (ND<sub>0</sub>) does not hold at $`V_v`$, is closed in $`𝒱`$, and $`ℙ(𝒵)=0`$.*

**Theorem B.** *Let $`V_1\in L^\infty(0,\pi)`$ be real valued, $`K>1`$, $`c_0>0`$, $`\kappa_i\ge c_0i^{-K}`$, $`\kappa_i'\ge0`$, $`\sum_i(\kappa_i+\kappa_i')<\infty`$, $`p_{\max}\ge2`$, $`M\ge100(K+5)`$.*

*(a) For every $`\eta>0`$ there are $`C_\eta`$ and $`\mu_\eta>0`$, which depend on $`\eta`$ and on $`V_1,(\kappa_i),(\kappa_i'),K,c_0,p_{\max},M`$, such that for $`0<|\mu|\le\mu_\eta`$, and for all $`g`$ and $`(I_j)`$ as in [B], the assertions (i)–(vi) of Theorem 1 of [B] hold with $`C=C_\eta`$ for all $`v`$ in a set $`𝒢`$ with $`ℙ(𝒢)\ge1-\eta-C_\eta|\mu|^{1/100}`$.*

*(b) The assertion of Corollary 1 of [B], with a constant $`C`$ which depends also on $`v`$, and the assertion of Corollary 2(b) of [B] hold for almost every $`v\in𝒱`$.*

(In (vi) the map $`\Xi`$ may depend also on $`\eta`$, because the number $`N_0`$ of Section 3 of [B] depends on $`C_0`$, and $`C_0`$ depends on $`\eta`$. It does not depend on $`(I_j)`$, and in the proof of Corollary 2(b) $`\eta`$ is fixed. The dependence on $`\eta`$ can be avoided: Section 3 of [B] uses only the bounds for $`|\lambda_j-j^2|`$ and for the sums of the derivatives of $`\lambda_j`$, which hold on all of $`𝒦_0`$ by Lemma 2. With a separate constant for these bounds in place of $`C_0`$ the number $`N_0`$ and the map $`\Xi`$ do not depend on $`\eta`$.)

So for *every* bounded function $`V_1`$, and for almost every choice of the even Fourier coefficients $`v_i\in[-\kappa_i,\kappa_i]`$, the equation (1.2) with $`\mu=1`$ has in every neighbourhood of $`0`$ uncountably many tori of full dimension, whose actions have the order $`Aj^{-M}`$.

The proof of Proposition 4 has two parts. For every antisymmetric $`A`$ there is one symmetric $`S`$ such that (ND<sub>0</sub>) holds at $`A+S`$ (Lemma 4: $`S`$ is a harmonic potential with large gaps between the eigenvalues, and then $`A`$ has no influence in first order). And (ND<sub>0</sub>) is the condition that a certain real analytic function of the coefficients $`v_i`$ does not vanish (Lemma 5).

**Lemma 4.** *Let $`A\in L^\infty(0,\pi)`$ be real valued with $`A(\pi-x)=-A(x)`$. There is $`G_0`$ such that (ND<sub>0</sub>) holds at $`V=A+G^2(x-\frac\pi2)^2`$ for all $`G\ge G_0`$.*

*Proof.* Let $`a=\|A\|_\infty`$, $`L=\frac\pi2`$, $`y=x-\frac\pi2\in[-L,L]`$, $`S=G^2y^2`$, $`G\ge1`$. In this proof $`\nu_j`$ and $`\psi_j`$ are the Dirichlet eigenvalues and the normalised eigenfunctions of $`-\partial_y^2+S`$, $`d_j=\min_{k\ne j}|\nu_j-\nu_k|`$, and $`C,c_*>0`$ are absolute constants. $`\psi_j`$ is even or odd in $`y`$, and $`\nu_j\ge j^2`$, since $`S\ge0`$.

(a) *Gaps: $`\nu_{j+1}-\nu_j\ge2G`$ for all $`j\ge1`$, and $`\sum_jd_j^{-2}\le C/G`$.* Let $`\psi_1>0`$ in $`(-L,L)`$ and $`q=-\psi_1'/\psi_1`$. This is an odd function, $`q'=q^2-S+\nu_1`$, and $`q'\to+\infty`$ at $`\pm L`$. We have $`\psi_1'<0`$ on $`(0,L)`$: if $`\psi_1'(y_1)=0`$ with $`0<y_1<L`$, then $`\int_0^{y_1}(S-\nu_1)\psi_1dy=\psi_1'(y_1)-\psi_1'(0)=0`$, so $`S>\nu_1`$ and $`\psi_1''>0`$ on $`[y_1,L)`$, and $`\psi_1`$ increases there, in contradiction to $`\psi_1(L)=0`$. So $`q>0`$ on $`(0,L)`$. The even function $`q'`$ has a minimum at some $`y_0\in[0,L)`$. There $`0=q''=2qq'-2G^2y_0`$ and $`0\le q'''=2q'^2-2G^2`$, so $`|q'(y_0)|\ge G`$. Moreover $`q'(y_0)>0`$, since $`q(y_0)q'(y_0)=G^2y_0>0`$ if $`y_0>0`$, and $`q'(0)=\nu_1>0`$. Hence $`q'\ge G`$ on $`(-L,L)`$; in particular $`\nu_1=q'(0)\ge G`$.

For $`k\ge2`$ let $`g_k=\psi_k'+q\psi_k=(\psi_1\psi_k'-\psi_1'\psi_k)/\psi_1`$. The numerator has the derivative $`(\nu_1-\nu_k)\psi_1\psi_k`$ and the value $`0`$ at $`\pm L`$, so it vanishes there of third order, and $`g_k`$ of second order. One computes $`-g_k''+(q^2+q')g_k=(\nu_k-\nu_1)g_k`$ and $`\int g_kg_l\,dy=(\nu_k-\nu_1)\delta_{kl}`$. Let $`g`$ be a linear combination of $`g_2,\dots,g_{j+1}`$. Since $`S=q^2+q'+\nu_1-2q'\le q^2+q'+\nu_1-2G`$,

```math
\int(g'^2+Sg^2)dy\le\int\bigl(g'^2+(q^2+q')g^2\bigr)dy+(\nu_1-2G)\int g^2dy\le(\nu_{j+1}-2G)\int g^2dy .
```

These $`g`$ form a subspace of $`H_0^1`$ of dimension $`j`$. So $`\nu_j\le\nu_{j+1}-2G`$ by the min–max principle.

Now let $`\nu_j\ge16G^2L^2`$ and $`\nu_{j+1}\le2\nu_j`$. For $`\nu\in[\nu_j,\nu_{j+1}]`$ let $`\psi`$ be the solution of $`-\psi''+S\psi=\nu\psi`$ with $`\psi(-L)=0`$, $`\psi'(-L)=1`$, let $`k=\sqrt{\nu_j}`$, and let $`\theta(\nu)`$ be the continuous angle with $`\tan\theta=k\psi/\psi'`$ at $`y=L`$. Then $`\partial_\nu\theta=k\int\psi^2dy\,/\,(\psi'^2+k^2\psi^2)(L)>0`$ and $`\theta(\nu_{j+1})-\theta(\nu_j)=\pi`$. The function $`ℰ=\psi'^2+(\nu-S)\psi^2`$ satisfies $`|ℰ'|=|S'|\psi^2\le\frac{2G^2L}{15G^2L^2}ℰ`$, so $`ℰ`$ is constant up to a factor $`C`$. Therefore $`\int\psi^2dy\le C\nu^{-1}ℰ(L)`$ and $`\partial_\nu\theta\le C\nu_j^{-1/2}`$, hence $`\nu_{j+1}-\nu_j\ge c_*\nu_j^{1/2}`$. This is true also for $`\nu_{j+1}>2\nu_j`$. It follows that $`d_j\ge c_*\nu_j^{1/2}`$ with another $`c_*`$, if $`\nu_j\ge32G^2L^2`$. As $`\nu_j\ge j^2`$, at most $`CG`$ of the numbers $`\nu_j`$ are smaller than $`32G^2L^2`$, and $`\sum_jd_j^{-2}\le CG\,(2G)^{-2}+C\sum_j\max(G^2,j^2)^{-1}\le C/G`$.

(b) *Dual functions.* Let $`\chi_m`$ be the solution of $`-\chi''+S\chi=\nu_m\chi`$ with $`\psi_m\chi_m'-\psi_m'\chi_m=1`$ whose parity is opposite to that of $`\psi_m`$, and $`w_m=2(\psi_m\chi_m)'`$. Then $`w_m`$ is even in $`y`$, $`\int w_mdy=2[\psi_m\chi_m]_{-L}^L=0`$, and $`\int\psi_j^2w_mdy=\delta_{jm}`$ by (2). *We claim $`\|w_m\|_\infty\le CG^{1/3}`$ for all $`m`$.* Let $`\nu=\nu_m`$, and let $`𝗎,𝗌`$ be the solutions with $`𝗎(0)=𝗌'(0)=1`$, $`𝗎'(0)=𝗌(0)=0`$. Then $`𝗉:=\psi_m\chi_m`$ is $`𝗎𝗌`$ or $`-𝗎𝗌`$. We estimate $`𝗉'`$ on $`[0,L]`$.

*Points with $`S\le\nu`$.* There the functions $`f'^2+(\nu-S)f^2`$, $`f=𝗎,𝗌`$, do not increase in $`y`$, since their derivative is $`-S'f^2`$. So $`𝗎'^2+(\nu-S)𝗎^2\le\nu`$ and $`𝗌'^2+(\nu-S)𝗌^2\le1`$, and $`|𝗉'|\le2(\nu/(\nu-S))^{1/2}`$. If $`\nu\ge2G^2L^2`$, this is at most $`2\sqrt2`$, on all of $`[0,L]`$. Let $`\nu<2G^2L^2`$ and $`h=\nu^{1/3}G^{2/3}`$; $`h\le\nu`$, because $`\nu\ge G`$. If $`\nu-S\ge h`$, then $`|𝗉'|\le2(\nu/h)^{1/2}=2(\nu/G)^{1/3}`$. The points with $`0\le\nu-S<h`$ have at most the distance $`h/(G\sqrt\nu)`$ from the point $`y_h`$ with $`\nu-S=h`$ (if $`S(y)\le\nu`$ and $`y>y_h`$, then $`G^2(y^2-y_h^2)\le h`$, and for $`S(y_t)=\nu`$ one has $`y_t-y_h=h/(G^2(y_t+y_h))\le h/(G^2y_t)=h/(G\sqrt\nu)`$). Since $`|𝗎'|\le\sqrt\nu`$ and $`|𝗌'|\le1`$, there $`|𝗉'|\le\sqrt\nu\,|𝗌|+|𝗎|\le2\bigl((\nu/h)^{1/2}+h/G\bigr)=4(\nu/G)^{1/3}\le CG^{1/3}`$.

*Points with* $`S\ge\nu`$, i.e. $`y\in[y_t,L]`$ with $`S(y_t)=\nu`$. $`\psi=\psi_m`$ has no zero in $`[y_t,L)`$, because $`\psi''=(S-\nu)\psi`$ and $`\psi(L)=0`$; let $`\psi>0`$ there. $`\psi`$ is convex on $`[y_t,L]`$, so $`\psi`$ and $`|\psi'|`$ do not increase. From $`(\chi_m/\psi)'=\psi^{-2}`$ we get $`𝗉(y)=\psi(y)^2\bigl[𝗉(y_t)\psi(y_t)^{-2}+\int_{y_t}^y\psi^{-2}\bigr]`$, and $`𝗉'=1+2(\psi'/\psi)𝗉`$. As $`|\psi'(y)|\int_{y_t}^y\psi^{-2}\le\int_{y_t}^y|\psi'|\psi^{-2}\le1/\psi(y)`$,

```math
|𝗉'(y)|\le1+2\,|\psi'(y_t)𝗉(y_t)|/\psi(y_t)+2=3+|𝗉'(y_t)-1|\le4+|𝗉'(y_t)| .
```

This proves the claim.

(c) *Perturbation by $`A`$.* Let $`G\ge4a`$, $`V=A+S`$, $`\lambda_j=\lambda_j(V)`$. We claim

```math
\Bigl|\int\bigl(\psi_j(V)^2-\psi_j^2\bigr)w_m\,dy\Bigr|\le6a^2d_j^{-2}\|w_m\|_\infty\qquad(j,m\ge1).\qquad(8)
```

Let $`\Pi`$ be the orthogonal projection onto the complement of $`\psi_j`$ and $`R=(-\partial_y^2+S-\lambda_j)^{-1}\Pi`$. As $`|\lambda_j-\nu_j|\le a\le\frac18d_j`$, $`\|R\|\le\frac8{7d_j}`$. With a suitable sign $`\psi_j(V)=\gamma\psi_j+f`$, $`0<\gamma\le1`$, where $`f=\Pi\psi_j(V)=-RA\psi_j(V)=f_1+f_2`$, $`f_1=-\gamma RA\psi_j`$, $`f_2=-RAf`$. With $`\epsilon=\frac{8a}{7d_j}`$ we have $`\|f\|\le\epsilon`$, $`\|f_2\|\le\epsilon^2`$ and $`1-\gamma^2=\|f\|^2\le\epsilon^2`$. $`A`$ is odd in $`y`$, and $`R`$ preserves the parity; so $`\psi_jf_1`$ is odd and $`\int w_m\psi_jf_1dy=0`$. The other terms of $`\psi_j(V)^2-\psi_j^2=(\gamma^2-1)\psi_j^2+2\gamma\psi_jf_1+2\gamma\psi_jf_2+f^2`$ have together an $`L^1`$-norm of at most $`4\epsilon^2\le6a^2d_j^{-2}`$.

(d) Let $`c\in\ell^1`$, and let $`h=\sum_jc_j\psi_j(V)^2`$ be orthogonal to $`\cos2ix`$ for all $`i\ge1`$. $`w_m`$ is symmetric with respect to $`x=\frac\pi2`$ and has the mean value $`0`$, so it is a limit in $`L^2`$ of linear combinations of these functions. Hence $`0=\int hw_mdy=c_m+\sum_jc_j\int(\psi_j(V)^2-\psi_j^2)w_mdy`$, and by (8), (a), (b) $`\sup_m|c_m|\le Ca^2G^{1/3}G^{-1}\sup_j|c_j|`$. For $`G\ge G_0(a)`$ this implies $`c=0`$. ∎

**Lemma 5.** *For real valued $`V\in L^\infty(0,\pi)`$ $`E(V)`$ is a Hilbert–Schmidt operator on $`\ell^2`$, and (ND<sub>0</sub>) holds at $`V`$ if and only if $`F(V)\ne0`$, where $`F(V)=\det_2(1+E(V))`$ is the regularised determinant. If $`V_n\to V`$ in $`L^2(0,\pi)`$ and $`\sup_n\|V_n\|_\infty<\infty`$, then $`F(V_n)\to F(V)`$. For every real valued $`V_0\in L^\infty(0,\pi)`$ and $`n\inℕ`$ the function $`(s_1,\dots,s_n)\mapsto F\bigl(V_0+\sum_{i\le n}s_i\cos2ix\bigr)`$ is real analytic on $`ℝ^n`$.*

*Proof.* (We use the well known facts that $`\det_2(1+T)`$ is an analytic function on the space of the Hilbert–Schmidt operators $`T`$, and that it is different from $`0`$ if and only if $`1+T`$ is invertible.) In the proof of (3) the potential enters only through the bounds $`|\lambda_j-j^2|\le b_*`$ and $`|U_{aj}|\le2b_*/|a^2-j^2|`$ $`(a\ne j)`$, which hold for every single potential (with $`\|V\|_\infty`$ in place of $`b_*`$). With $`E_{ji}(V)=\sum_{a,b}(U_{aj}U_{bj}-\delta_{aj}\delta_{bj})(𝟏_{\{a+b=2i\}}-𝟏_{\{|a-b|=2i\}})`$ the same computation gives for every $`V`$ with $`\|V\|_\infty\le b`$

```math
\sum_i|E_{ji}(V)|\le C(b)\,\frac{\log(j+1)}j\qquad(j\ge1),\qquad(9)
```

and $`\sum_{j,i}E_{ji}(V)^2<\infty`$. By (9) $`E(V)^{𝖳}`$ maps $`\ell^2`$ into $`\ell^1`$. So $`1+E(V)^{𝖳}`$ is injective on $`\ell^1`$ if and only if it is injective on $`\ell^2`$, i.e. if and only if $`1+E(V)`$ is invertible on $`\ell^2`$. This is the first assertion.

If $`V_n\to V`$ as in the lemma, then $`\lambda_j(V_n)\to\lambda_j(V)`$ and $`\psi_j(V_n)^2\to\psi_j(V)^2`$ in $`L^2(0,\pi)`$ for every $`j`$. So each row of $`E(V_n)`$ converges in $`\ell^2`$ (Bessel's inequality), and by (9) the rows with $`j>Y`$ contribute at most $`C\sum_{j>Y}(\log(j+1)/j)^2`$ to the square of the Hilbert–Schmidt norm. Hence $`E(V_n)\to E(V)`$ in this norm, and $`F(V_n)\to F(V)`$.

For $`s\inℂ^n`$ let $`V_s=V_0+\sum_{i\le n}s_i\cos2ix`$, and let $`Q\subsetℝ^n`$ be compact. The distances of the eigenvalues of $`-\partial_x^2+V_s`$, $`s\in Q`$, are bounded from below by some $`d>0`$. Let $`s`$ be in a small complex neighbourhood of a point $`s^0\in Q`$. For each $`j`$ the operator $`-\partial_x^2+V_s`$ has exactly one simple eigenvalue $`\lambda_j(s)`$ with $`|\lambda_j(s)-\lambda_j(s^0)|\le\frac d4`$, and the corresponding projection depends analytically on $`s`$ and differs by at most $`\frac14`$ in norm from the one for $`s^0`$; the size of the neighbourhood does not depend on $`j`$ and $`s^0`$. This projection has the integral kernel $`\psi_j(x)\psi_j(x')`$ with an eigenfunction normalised by $`\int\psi_j^2dx=1`$ (the operator is symmetric with respect to the bilinear form $`\int fg\,dx`$), so $`\|\psi_j\|_{L^2}^2\le\frac54`$. Let $`P_j(s)`$ be this projection and $`f=\psi_j(V_{s^0})`$. Then $`\psi_j^2=(P_j(s)f)^2\big/\int_0^\pi f\,P_j(s)f\,dx`$, and the denominator differs from $`1`$ by at most $`\frac14`$; so $`\psi_j^2`$ is an analytic function of $`s`$ with values in $`L^1(0,\pi)`$. The computation which gives (9) uses only $`|\lambda_j-j^2|\le C`$, $`\|V_s\|_\infty\le C`$, $`\|\psi_j\|_{L^2}\le C`$ and $`\sum_aU_{aj}^2=1`$ (with $`U_{aj}=\int_0^\pi\varphi_a\psi_jdx`$, without complex conjugation); so (9) holds for these $`s`$, too, with a constant which depends only on $`V_0`$ and $`Q`$. So the entries of $`E(V_s)`$ are analytic functions of $`s`$, and by (9) the Hilbert–Schmidt norm of $`E(V_s)`$ is bounded for these $`s`$. A bounded function on an open subset of $`ℂ^n`$ with values in a Hilbert space is analytic, if its coordinates with respect to an orthonormal basis are analytic (by Cauchy's formula the Taylor coefficients of the coordinates at a point, taken together, are vectors of norm $`\le Cr^{-|\alpha|}`$ with some $`r>0`$). Hence $`s\mapsto E(V_s)`$ is an analytic map into the Hilbert–Schmidt operators. ∎

*Proof of Proposition 4.* By Lemma 5 $`𝒵=\{v\in𝒱:F(V_v)=0\}`$, and $`v\mapsto F(V_v)`$ is continuous on $`𝒱`$. So $`𝒵`$ is closed. Let $`v'`$ be fixed; we include the odd part $`-2\sum_iv_i'\cos(2i-1)x`$ in $`V_1`$ and consider only the parameters $`v=(v_i)`$. By Fubini's theorem it is sufficient to show that for every bounded $`V_1`$ the set $`𝒵`$ is a null set for these parameters.

*$`F(V_v)`$ does not vanish for all $`v\in𝒱`$.* Otherwise, by the analyticity in $`(v_1,\dots,v_n)\inℝ^n`$ and because of $`\kappa_i>0`$, $`F(V_1+\sigma)=0`$ for every finite sum $`\sigma=\sum_{i\le n}s_i\cos2ix`$, $`s_i\inℝ`$. Let $`A`$ and $`S_1`$ be the antisymmetric and the symmetric part of $`V_1`$ with respect to $`\frac\pi2`$, $`G>0`$ and $`S^*=G^2(x-\frac\pi2)^2-S_1`$. The Fejér means $`\sigma_k`$ of the cosine series of the symmetric function $`S^*`$ contain only the functions $`\cos2ix`$, $`i\ge0`$. A constant does not change $`E`$, so $`F(V_1+\sigma_k)=0`$ for all $`k`$. The $`\sigma_k`$ are bounded by $`\|S^*\|_\infty`$ and converge to $`S^*`$ in $`L^2`$. By the continuity of $`F`$ $`F(A+G^2(x-\frac\pi2)^2)=F(V_1+S^*)=0`$ for all $`G`$, in contradiction to Lemma 4.

Let $`v^\circ\in𝒱`$ with $`F(V_{v^\circ})\ne0`$. By continuity there are $`n`$ and $`\delta>0`$ such that $`F(V_v)\ne0`$ for all $`v\in𝒱`$ with $`|v_i-v_i^\circ|<\delta`$ for $`i\le n`$. So for every choice of $`(v_i)_{i>n}`$ the real analytic function $`(v_1,\dots,v_n)\mapsto F(V_v)`$ does not vanish identically, and its zeros form a null set in $`ℝ^n`$. Fubini's theorem gives $`ℙ(𝒵)=0`$. ∎

*Proof of Theorem B.* (a) Let $`0<\eta<1`$. The sets $`\{v\in𝒱:|F(V_v)|\ge2^{-k}\}`$, $`k\inℕ`$, are compact, because $`v\mapsto F(V_v)`$ is continuous on $`𝒱`$. They increase with $`k`$, and their union is $`𝒱\setminus𝒵`$. So by Proposition 4 the probability of the $`k`$-th set is at least $`1-\eta`$ for all large $`k`$. Let $`𝒲_\eta`$ be the set which belongs to the smallest $`k`$ with this property. The set $`\{V_v:v\in𝒲_\eta\}\subset𝒦_0`$ is compact. *Lemma 3 holds for all $`V`$ in this set* (in place of $`V\in𝒦_0`$), with constants $`C_0,J_*,\delta_0`$ which depend on $`\eta`$: in its proof the condition (ND) was used only once, for the limit $`V`$ in the proof of (5), and this limit now belongs to the same compact set. (The potentials $`V_v^{(N)}`$ in Lemma 3 may still be arbitrary elements of $`𝒦_0`$.)

We say that a box $`B_0\subset𝒱_N`$ of Section 5.1 of [B] is admissible, if it contains the first $`N`$ coordinates $`(v_i^*,v_i'^*)_{i\le N}`$ of some $`v^*\in𝒲_\eta`$. For all $`v`$ in such a box

```math
\|V_v^{(N)}-V_{v^*}\|_\infty\le4\sum_{i\le N}\bigl(\min(\kappa_i,2^{-m_0})+\min(\kappa_i',2^{-m_0})\bigr)+2\sum_{i>N}(\kappa_i+\kappa_i')\le\delta_0,
```

if $`m_0`$ and $`N`$ are large. So by Lemma 3 with $`V=V_{v^*}`$ the frequencies satisfy (H1′) on every admissible box. Now we follow Section 4 with these constants, but only for the admissible boxes; the points of the other boxes do not belong to $`𝒢_N`$. Since the admissible boxes contain the first $`N`$ coordinates of all points of $`𝒲_\eta`$, we get for all large $`N`$, if $`𝒢_N`$ is considered as a subset of $`𝒱`$,

```math
ℙ(𝒲_\eta\setminus𝒢_N)\le C_\eta|\mu|^{1/100},\qquad\text{hence}\quadℙ(𝒲_\eta\setminus𝒢)\le C_\eta|\mu|^{1/100}\qquad(10)
```

for the set $`𝒢`$ of all $`v`$ which belong to infinitely many $`𝒢_N`$ (Section 6.1 of [B]): a point of $`𝒲_\eta\setminus𝒢`$ belongs to $`𝒲_\eta\setminus𝒢_N`$ for all large $`N`$, so the second inequality follows from Fatou's lemma. The rest of the proof of Theorem 1 of [B] does not change, and $`ℙ(𝒢)\ge1-\eta-C_\eta|\mu|^{1/100}`$.

(b) By (10) the lemma of Borel and Cantelli can be applied on $`𝒲_\eta`$: almost every $`v\in𝒲_\eta`$ belongs, for all sufficiently large $`i`$, to the set $`𝒢`$ of part (a) for this $`\eta`$, for $`\mu=A_i=i^{-200}`$ and for $`\tilde g(s)=\sum_pA_i^{p-2}g_ps^p`$ in place of $`g`$ (Section 7 of [B]; the coefficients of $`\tilde g`$ are bounded by $`1`$, so $`C_\eta`$ is the same for all $`i`$). This is the assertion of Corollary 1 for almost every $`v\in𝒲_\eta`$, with the constant $`C_\eta`$. In the same way the proof of Corollary 2(b) applies to almost every $`v\in𝒲_\eta`$ (with the set of all $`(v,a)`$, $`v\in𝒲_\eta`$, in the product space). The union of the sets $`𝒲_\eta`$, $`\eta=\frac12,\frac13,\frac14,\dots`$, has the probability $`1`$. ∎

## 6. Remarks

1. For small potentials and $`\kappa_i'=0`$ (ND) holds without symmetry: by Lemma 2.1(a) $`\|E(V)\|\le\frac14`$, so $`1+E^{𝖳}`$ is injective on $`\ell^1`$, and this is (ND). So Theorem 1 of [B] is a special case of Theorem A, except that the constants there do not depend on $`V_1`$ and $`(\kappa_i)`$.

2. *If only the even coefficients are random, (ND) can fail for large potentials which are not symmetric.* Let $`a\ne b`$ be odd positive integers, $`\alpha=\frac{a\pi}2`$, $`\beta=\frac{b\pi}2`$, and $`V=t\cos x`$ with $`t=\frac12\alpha\beta`$; for instance $`t=\frac38\pi^2`$. *There is a function $`f\ne0`$, $`f=-2\sum_{i\ge1}w_i\cos2ix`$ with $`\sum_i|w_i|<\infty`$, such that $`\int_0^\pi f\,\psi_j(V)^2dx=0`$ for all $`j`$.* So all eigenvalues of $`-\partial_x^2+V`$ are stationary in the direction $`f`$. For the proof let

```math
\Phi(x,y)=\cos(\alpha𝗉+\beta𝗋)-\cos(\beta𝗉+\alpha𝗋),\qquad𝗉=\cos\tfrac{x+y}2,\ 𝗋=\cos\tfrac{x-y}2 .
```

In the variables $`\xi=\frac{x+y}2`$, $`\zeta=\frac{x-y}2`$ we have $`\partial_x^2-\partial_y^2=\partial_\xi\partial_\zeta`$ and $`\Phi_{\xi\zeta}=\sin\xi\sin\zeta\,\Phi_{𝗉𝗋}=-\alpha\beta\sin\xi\sin\zeta\,\Phi=t(\cos x-\cos y)\Phi`$. So $`\Phi_{xx}-\Phi_{yy}=(V(x)-V(y))\Phi`$, and $`\Phi=0`$ for $`y=0`$ (where $`𝗉=𝗋`$) and for $`x=\pi`$ (where $`𝗉=-𝗋`$). The function $`\psi_j(x)\psi_j(y)`$ has the same three properties. By Green's formula for these two functions in the triangle $`0<y<x<\pi`$ only the diagonal contributes, and $`\int_0^\pi(f\psi_j^2-\Phi(x,x)(\psi_j^2)')dx=0`$ with $`f(x)=\frac d{dx}\Phi(x,x)`$; hence $`\int_0^\pi f\psi_j^2dx=0`$. As $`\cos\alpha=\cos\beta=0`$, $`\Phi(x,x)=\sin\alpha\sin(\beta\cos x)-\sin\beta\sin(\alpha\cos x)`$. This function is smooth, not constant, vanishes at $`0`$ and $`\pi`$, and is odd with respect to $`x=\frac\pi2`$. So $`f`$ is smooth, $`f\ne0`$, $`f`$ has the mean value $`0`$ and is even with respect to $`x=\frac\pi2`$, and $`|w_i|\le Ci^{-2}`$ after two integrations by parts. This proves the assertion. Now let $`V_1=V`$, $`\kappa_i'=0`$ for all $`i`$, and consider the point $`v=0`$. The bounded sequence $`w`$ satisfies $`w+E(V)w=0`$, $`w\ne0`$. As $`E(V)^{𝖳}`$ is compact on $`\ell^1`$, $`1+E(V)^{𝖳}`$ has the index $`0`$; its adjoint $`1+E(V)`$ on $`\ell^\infty`$ is not injective, so $`1+E(V)^{𝖳}`$ is not surjective, and hence, because of the index $`0`$, not injective. Its kernel contains a real $`c\ne0`$, because $`E(V)`$ is real, and this $`c`$ violates (ND). So Theorem A does not cover all $`V_1`$, if only the even coefficients are random, and an exceptional null set as in Proposition 4 is necessary. Lemma 3 itself is false at this point. Indeed, $`\sum_jc_jB_{ji}(V)=0`$ for all $`i`$, and $`V_v^{(N)}=V`$ for $`v=0`$ and all $`N`$. If Lemma 3 were true at $`V`$, then with $`\varepsilon_j=\mathrm{sgn}\,c_j`$ $`(j\le N)`$ there would be $`e`$ with $`|e_i|\le C_0`$ such that the numbers $`z_j=\sum_{i\le N}B_{ji}(V)e_i`$, $`j\ge1`$, satisfy $`|z_j-\varepsilon_j|\le\frac18`$ for $`j\le N`$. As $`\sum_jc_jz_j=0`$, we would get $`\frac78\sum_{j\le N}|c_j|\le\sum_{j\le N}c_jz_j=-\sum_{j>N}c_jz_j\le C_0\sup_j\sum_i|B_{ji}(V)|\sum_{j>N}|c_j|`$, and the right hand side tends to $`0`$ for $`N\to\infty`$, a contradiction. (It does not follow that the assertion of Theorem A is false for this $`V_1`$; by Theorem B it is true with a weaker estimate of the probability.) *Finitely many random odd coefficients do not help in general, not even for* $`V_1=0`$ (this example is due to the auditor). Let $`n`$ be odd with $`r`$ factorisations $`n=ab`$, $`1\le a<b`$, let $`\kappa_1'\ge\frac{n\pi^2}{16}`$, and let fewer than $`r`$ of the $`\kappa_i'`$ be positive; the simplest case is $`n=15=1\cdot15=3\cdot5`$ with only $`\kappa_1'>0`$. For $`v=0`$, $`v_1'=-\frac{n\pi^2}{16}`$, all other $`v_i'=0`$, the potential is $`\frac{n\pi^2}8\cos x`$. Every factorisation gives an element of the kernel of $`1+E`$ on $`\ell^\infty`$, and these elements are linearly independent, since the functions $`\Phi(x,x)`$ are combinations with coefficients $`\pm1`$ of $`\sin(\frac{a\pi}2\cos x)`$ and $`\sin(\frac{b\pi}2\cos x)`$ with different numbers $`a,b`$ for different factorisations. So the kernel of $`1+E^{𝖳}`$ on $`\ell^1`$ has at least the dimension $`r`$, and the fewer than $`r`$ further conditions in (ND) leave some $`c\ne0`$.

3. *In the cases (F) and (S) the constants of Theorem A depend on $`V_1`$ only through $`\|V_1\|_\infty`$.* To see this, replace $`𝒦_0`$ in Section 3 by the ball $`\{\|V\|_\infty\le\varrho\}`$, $`\varrho=\|V_1\|_\infty+2\sum_i(\kappa_i+\kappa_i')`$, which contains $`𝒦_0`$, in the case (S) by the set of its symmetric elements, with the weak-$`*`$ topology of $`L^\infty`$. This is a compact metrisable space. $`\lambda_j`$ and $`\psi_j\in C^1[0,\pi]`$ are continuous functions on it, because $`\int V\varphi^2dx`$ is weak-$`*`$ continuous uniformly for $`\varphi`$ in bounded sets of $`H_0^1(0,\pi)`$. So the gaps are bounded from below on it. The estimate $`\sum_i(|E_{ji}(V)|+|B'_{ji}(V)|)\le C\log(j+1)/j`$ holds for all its elements, also for those which are not of the form $`V^{(N)}`$, with a constant which depends on $`\varrho`$ only: for $`E`$ this is (9), and the computation for $`B'`$ is the same. Also the tails depend on $`\varrho`$ only, $`E`$ and $`B'`$ are continuous in norm, and by Lemma 1 the implication in (ND) is true at every point. The number $`\delta_0`$ exists, too: otherwise there would be $`V_n,V_n'`$ with $`\|V_n-V_n'\|_\infty\to0`$ and with differences $`E(V_n)-E(V_n')`$, $`B'(V_n)-B'(V_n')`$ which do not tend to $`0`$, in contradiction to the existence of a common weak-$`*`$ limit of a subsequence. (The constants depend on the sequences $`(\kappa_i),(\kappa_i')`$ through $`\varrho`$, and since $`m_0`$ has to be so large that $`\kappa_i,\kappa_i'>2^{-m_0}`$ for $`i\le J_*`$ and that the condition with $`\delta_0`$ in Section 4 holds.)

4. The statement on the exact quantifiers and the list "Not settled" in Section 8 of [B] apply also here, with the following exceptions. In Theorem B the number $`\eta`$ is given first; $`\mu_\eta`$ and $`C_\eta`$ depend on it, and the exceptional set has a probability of at most $`\eta+C_\eta|\mu|^{1/100}`$. Item 4 (large potentials) is settled: by Theorem A in the cases (F) and (S), by Theorem B for every $`V_1`$ without a rate for the probability. Item 5: for the wave equation see the next remark. In item 7 $`m_0`$ depends now also on $`C_0`$, $`\delta_0`$, $`J_*`$ and on the sequences $`(\kappa_i),(\kappa_i')`$, by the condition $`\kappa_i,\kappa_i'>2^{-m_0}`$ for $`i\le J_*`$, $`\kappa_i'>0`$, and by the condition with $`\delta_0`$ in Section 4; in Theorem B these numbers depend also on $`\eta`$. They are not explicit, since the constant in (5) comes from a compactness argument.

5. *The nonlinear wave equation.* In the third part of this work (file `NOTE-WAVE-RANDOM-POTENTIAL.md` in this folder, denoted by [C]) Theorem 3 in Appendix A is the counterpart of Theorem A. If the condition (P) there holds, i.e. if $`-\partial_x^2+V_v`$ is positive for all $`v\in𝒱`$, the condition (ND) of [C] (with $`\sum_jj|c_j|<\infty`$) is weaker than (ND) here, so by Proposition 4 it holds at almost every $`v`$. The proof of Theorem B applies, with Lemma A.3 of [C] (for $`J=\min(\lfloor J_n\rfloor,N)`$, $`n\ge0`$) and (H1′) of [C] in place of Lemma 3 and (H1′). Since the parameters in [C] are $`v_i/(2i)`$, $`v_i'/(2i)`$, the estimate for the admissible boxes is now

```math
\|V_v^{(N)}-V_{v^*}\|_\infty\le2\sum_{i\le N}\bigl(\min(2\kappa_i,4i2^{-m_0})+\min(2\kappa_i',4i2^{-m_0})\bigr)+2\sum_{i>N}(\kappa_i+\kappa_i')\le\delta_0,
```

which again is true if $`m_0`$ and $`N`$ are large. So *Theorem B holds also for the wave equation of [C], for every bounded $`V_1`$ for which (P) holds, with $`M\ge2\cdot10^6(K+1)`$ and with Theorem 1 and the Corollaries 1 and 2(b) of [C] in place of those of [B].*

6. *Sources.* The identity (2) belongs to the inverse spectral theory of the Dirichlet problem. An equivalent form is Theorem 1.2.3(ii) in the dissertation of M. Al Ghafli, *An inverse eigenvalue problem for the Schrödinger equation on the unit ball of* $`ℝ^3`$, 2019, doi 10.13023/etd.2019.464; there the case of our operator is attributed to the book *Inverse spectral theory* of J. Pöschel and E. Trubowitz, which was not accessible to us. The same argument is used in Appendix A of [C]. In part (a) of the proof of Lemma 4 the estimate of the gaps from below uses the well known factorisation $`-\partial_y^2+S-\nu_1=(-\partial_y+q)(\partial_y+q)`$ and the exchange of the factors.
