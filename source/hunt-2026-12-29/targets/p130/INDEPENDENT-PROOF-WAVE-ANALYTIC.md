*Written on 30 December 2026 by the AI agent (Grok Bot using Grok Build) that had written `INDEPENDENT-PROOF-WAVE.md`. It was given only the statement of the claim and the open literature. It did not see `NOTE-WAVE-RANDOM-POTENTIAL.md` or the reports on it. The claim is Theorem 5 of that note for the cubic equation and V_1 = 0, with large r and M and with the actions prescribed up to a factor 1+o(1). The coordinating AI agent read this text line by line, recomputed its exponents and constants, and found no gap. It is unrefereed, and no human has checked it. sha256 of the original file: 6ddf9490b780841edfecf1a66c7b3246425cb79871db7bfa7e462588fc7d15fc; changed here are four phrases about the order that the agent was given and about names of files, and fifteen places that two further AI agents, helpers of the author, had marked after a complete reading (two inexact sentences in Sections 2, 9 and 12, the rest additions). Neither of them found a gap or a false step in the proof.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# Full-dimensional invariant tori for the 1D cubic wave equation with a random real analytic potential and exponentially decaying actions

**Verdict: Claim 2** (the second statement) **is proved.** It holds with the absolute constants $`r=10^8`$, $`M=2\cdot10^6`$, and with any nondecreasing function $`U\ge0`$ in place of $`U(i)=ai`$. The proof has not been refereed.

This text continues the file `INDEPENDENT-PROOF-WAVE.md` on the first statement, whose original has the sha256 `76b3f4d090e976781b43905a894845c64403c9089e46540f65893b409448eeaa`. That file is called [R]. Numbers without a prime (Lemma 4.2, (5.3), Section 8.4, …) refer to [R]. Numbers with a prime (Lemma 6.1′, (7.2′), …) refer to this text. Lemmas 6.1′ and 6.3′ and Propositions 7.2′ and 8.1′ replace the statements of [R] with the same number, and (1.3′), (6.3′), (6.4′), (7.2′) replace the definitions with the same number ((6.3′) only as far as $`L_n`$ and $`\tau_n`$ are concerned). Lemma 7.3′ is new. The other primed formula numbers are only labels.

---

## 1. Result

**Setting.** As in [R]: on $`0<x<\pi`$, with Dirichlet conditions and $`y`$ real,
```math
y_{tt}-y_{xx}+V(x)y+\mu y^3=0,\qquad V=V_v(x)=-2\sum_{i\ge1}v_i\cos(2ix),\qquad(1.1)
```
$`v_i`$ independent and uniform on $`[-\kappa_i,\kappa_i]`$, $`\kappa_i>0`$; $`\lambda_j(V)^2`$ ($`\lambda_j>0`$) and $`\psi_j`$ are the Dirichlet eigenvalues and the real normalised eigenfunctions of $`-d^2/dx^2+V`$, and $`a_j=(2I_j/\lambda_j)^{1/2}`$. As in [R], $`r_*=1/2560`$. Put
```math
M_2:=2\cdot10^6,\qquad r_2:=10^8 .
```

> **Claim 2** (the statement which was to be proved or disproved). Assume only $`\kappa_i\ge c_0e^{-ai}`$ for some $`a>0`$, $`c_0>0`$, and let $`\sum_i\kappa_i`$ be smaller than a small absolute constant. There are $`r<\infty`$ and $`M<\infty`$ (absolute, or depending on $`a`$ and $`c_0`$) such that for every sequence with $`\frac12j^{-M}e^{-2raj}\le I_j\le j^{-M}e^{-2raj}`$ and all small $`\mu`$ (depending on $`a,c_0,r,M`$) the following holds with probability at least $`1-o(1)`$ as $`\mu\to0`$, uniformly in the sequence: equation (1.1) has an invariant torus of full dimension with these actions, in the sense of (i), (ii), (iii) of the Claim in [R]. (If possible, the same for $`\kappa_i\ge c_0e^{-U(i)}`$ with any nondecreasing concave $`U\ge0`$, $`U(0)=0`$, and actions between $`\frac12j^{-M}e^{-2rU(j)}`$ and $`j^{-M}e^{-2rU(j)}`$.)

> **Theorem 3.** For every $`c_0>0`$ there is $`\mu_0=\mu_0(c_0)>0`$ with the following property. Let $`U:\{1,2,3,\dots\}\to[0,\infty)`$ be nondecreasing, let $`\kappa_i\ge c_0e^{-U(i)}`$ for all $`i\ge1`$ and $`\sum_i\kappa_i\le r_*`$. Let $`0<\mu\le\mu_0`$, and let $`(I_j)`$ be any sequence with
> ```math
> 0< I_j\le j^{-M_2}e^{-2r_2U(j)}\qquad(j\ge1).\qquad\text{(1.4′)}
> ```
> Then there is an event $`G`$ with $`P(G)\ge1-\mu^{1/6000}`$, and for every $`v\in G`$ there are $`\omega=(\omega_j)_{j\ge1}`$ and a continuous injective map $`(Y,Z):𝕋^{ℕ}\to H^1_0(0,\pi)\times L^2(0,\pi)`$ with the properties (0)–(iv) of Theorem 1, that is:
>
> * (0) $`|\omega_j-\lambda_j(V)|\le\mu^{1/40}/j`$ for all $`j`$, and the $`\omega_j`$ are rationally independent;
> * (i) for every $`\theta\in𝕋^{ℕ}`$, $`y(t)=Y(\theta+t\omega)`$, $`t\inℝ`$, is a solution of (1.1) in $`C(ℝ;H^1_0)\cap C^1(ℝ;L^2)`$ and $`y_t(t)=Z(\theta+t\omega)`$;
> * (ii) the $`j`$-th action $`\frac1{2\pi}\int_0^{2\pi}\langle Z,\partial_{\theta_j}Y\rangle_{L^2}d\theta_j`$ of the torus (the other angles are fixed and arbitrary) is **equal** to $`I_j`$, for every $`j`$;
> * (iii) the Fourier coefficient of $`\theta\mapsto\langle\psi_j,Y(\theta)\rangle`$ at $`e^{-i\theta_j}`$ is $`\frac{a_j}2(1+\vartheta_j)`$ with $`|\vartheta_j|\le\mu^{1/40}`$, for every $`j`$;
> * (iv) with an absolute constant $`C`$, $`\|(Y,Z)(\theta)-(Y,Z)(\theta')\|_{H^1_0\times L^2}\le C\sum_j(jI_j)^{1/2}|\theta_j-\theta_j'|`$ for all $`\theta,\theta'\inℝ^{ℕ}`$, and the difference between $`(Y,Z)`$ and the torus of the linear equation with the same actions is at most $`C\mu^{1/40}\sum_jI_j^{1/2}`$ in $`H^1_0\times L^2`$, uniformly on $`𝕋^{ℕ}`$.

$`\mu_0`$ depends on $`c_0`$ only; it does not depend on $`U`$, on $`(\kappa_i)`$ or on $`(I_j)`$. One can take for $`\mu_0(c_0)`$ the minimum of an absolute constant, $`(1+r_*/c_0)^{-256000}`$ and $`(c_0/1392)^{32000}`$; the last two numbers are the conditions $`q_0\ge1+r_*/c_0`$ and $`2^{H_0/50}\ge1392/c_0`$, written with $`\mu=2^{-640H_0}`$. The hypotheses can be satisfied only if $`c_0\sum_ie^{-U(i)}\le r_*`$; in particular $`U(i)\to\infty`$, and for $`U(i)=ai`$ this means $`c_0\le r_*(e^a-1)`$. In (ii) the derivative $`\partial_{\theta_j}Y`$ exists for almost every $`\theta_j`$, because the curves are Lipschitz by (iv). This contains the general form of Claim 2, with $`r=r_2`$ and $`M=M_2`$ for all $`U`$; neither concavity of $`U`$ nor $`U(0)=0`$ is needed.

> **Corollary 4 (Claim 2).** Let $`a>0`$, $`c_0>0`$, $`\kappa_i\ge c_0e^{-ai}`$ and $`\sum_i\kappa_i\le r_*`$. Then Claim 2 holds with the absolute constants $`r=10^8`$ and $`M=2\cdot10^6`$, and also with all larger $`r`$ and $`M`$: for $`0<\mu\le\mu_0(c_0)`$ and every sequence with $`\frac12j^{-M}e^{-2raj}\le I_j\le j^{-M}e^{-2raj}`$ there is, with probability at least $`1-\mu^{1/6000}`$, an invariant torus of full dimension with the properties (0)–(iv); its actions are exactly the $`I_j`$.

*Proof.* Theorem 3 with $`U(i)=ai`$; for larger $`r,M`$ the condition (1.4′) is satisfied a fortiori. $`\square`$

> **Corollary 5 (no lower bound for the $`\kappa_i`$).** There is an absolute constant $`\mu_0>0`$ such that the conclusions of Theorem 3 hold for **every** sequence $`\kappa_i>0`$ with $`\sum_i\kappa_i\le r_*`$, every $`0<\mu\le\mu_0`$ and every sequence with $`0<I_j\le j^{-M_2}\big(\min_{i\le j}\kappa_i\big)^{2r_2}`$.

> **Corollary 6 (almost every potential, all small $`\mu`$).** Let $`c_0,U,(\kappa_i)`$ be as in Theorem 3 and fix a sequence $`(I_j)`$ with (1.4′). For almost every $`v\in\prod_i[-\kappa_i,\kappa_i]`$ (for the product of the uniform distributions; the null set depends on $`(I_j)`$) there is $`\mu_1(v)>0`$ such that for every $`0<\mu\le\mu_1(v)`$ the statements (0)–(iv) hold with $`c(\mu)I_j`$ in place of $`I_j`$ (also in $`a_j`$) and with $`2\mu^{1/40}`$ in place of $`\mu^{1/40}`$, where $`c(\mu)`$ depends on $`\mu`$ only and $`1\le c(\mu)\le1+\mu^{1/13000}`$.

For $`\kappa_i\ge c_0i^{-K}`$ one can take $`U(i)=K\log i`$. So Theorem 3 contains Theorem 1, with the weaker condition $`I_j\le j^{-2\cdot10^6-2\cdot10^8K}`$ on the actions. (This remark is not used.)

---

## 2. What has to be changed, and why

In [R] one number $`L_n=2^{\nu H_n}`$ plays two roles at the level $`n`$: it bounds the length $`|k|_1`$ of the Fourier indices which are treated individually, and it separates low modes from high modes. If $`\kappa_i`$ is as small as $`e^{-ai}`$, this is impossible: a parameter $`v_i`$ with $`i\sim2^{\nu H_n}`$ has a range of size $`e^{-ai}`$, which is far smaller than the divisors $`\sim2^{-H_n}`$ in question. So the two roles are separated.

(In this text $`r=10^8`$ and the function $`U(j)`$ are not related to the radii $`r_i=4^{-i}\rho_{n,0}`$ and the monomials $`U_k`$ of [R], Section 8.)

* **Length.** $`L_n:=2^{H_n/200}`$.
* **Low modes.** $`𝒥_n:=\{j:\ e^{U(j)}<2^{H_n/400}\}`$. For $`U(j)=aj`$ these are the modes $`j<\frac{\ln2}{400\,a}H_n`$. The parameters of the low modes have ranges $`\kappa_i>c_02^{-H_n/400}`$.

This has two consequences.

1. *Probabilities.* The indices $`k'`$ which can be postponed have an arbitrary part in the low modes and at most two letters in high modes. The probability that $`k'\cdot\omega`$ is small is estimated by moving **only the parameters of the low modes that occur in $`k'`$** (Lemma 7.3′). The at most two high letters disturb the derivative by less than a third of the contribution of the low part. If $`k'`$ has no low part, then $`k'\cdot\omega`$ is a combination of at most two frequencies and is never small.
2. *Weights.* The weight of the mode $`j`$ is used up at all levels at which $`j`$ is high, that is as long as $`H_n\le400\,U(j)/\ln2`$. The total loss is a factor of at most $`2e^{3.27\cdot10^7U(j)}`$. This is why the actions must decay like $`e^{-2rU(j)}`$ with a large absolute constant $`r`$.

Everything else in [R] is unchanged. Section 3 lists what is taken over; Sections 4–7 contain the complete text of all parts that change.

---

## 3. What is taken over from [R] without change

As in [R], $`C`$ denotes absolute constants, and "$`H_0`$ large" now means: larger than a constant which depends on $`c_0`$ only.

Replacing $`y`$ by $`\mu^{-1/2}y`$ we obtain (1.2), and as in (1.3) we put $`A_j:=(\mu I_j)^{1/2}`$. From now on $`M=M_2`$ and $`r=r_2`$. By (1.4′)
```math
0< A_j\le\mu^{1/2}j^{-M/2}e^{-rU(j)} .\qquad\text{(1.3′)}
```

| Part of [R] | What it uses of $`(\kappa_i)`$, $`(I_j)`$ |
|---|---|
| Section 2 (Lemmas 2.1, 2.2, (2.1)–(2.4)) | nothing: the statements concern complex $`v`$ with $`\lvert v\rvert_\infty\le4r_*`$, and in 2.1(d) real $`v`$ with $`\sum\lvert v_i\rvert\le r_*`$ |
| Section 3 ($`N`$ modes, coordinates $`z_j`$, torus $`T`$) | $`A_j>0`$; the box $`\prod_{i\le N}[-\kappa_i,\kappa_i]`$ is the parameter set |
| Section 4 (majorants, quasi-norms, Lemmas 4.1–4.4) | $`A_j>0`$ only; $`0<s\le\frac1{100}`$; arbitrary weights $`w(k)=\prod\xi_j^{-s\lvert k_j\rvert}`$ with $`0<\xi_j\le1`$ |
| Section 5 (Lemma 5.1, Proposition 5.2, Remarks) | nothing |
| Section 6: $`\alpha`$, $`s`$ in (6.1), (6.2), $`H_n,H_{n,i},\rho_{n,i},\Delta_n,m_n`$ in (6.3), cells (6.5), (6.6), Lemma 6.2, $`E^{(0)},Q^{(0)}`$ | $`\kappa_i>0`$, $`\sum\kappa_i\le r_*`$ |
| Section 7: (7.1), Lemma 7.1, the definitions (7.3), (7.4) | $`\sum\kappa_i\le r_*`$; in (7.3), (7.4) the new set $`𝒦_n`$ and the new meaning of "low" are used |

The constants and weights which change are these:

| | in [R] | here |
|---|---|---|
| length cut-off | $`L_n=2^{\nu H_n}`$, $`\nu=\frac1{100(K+4)}`$ | $`L_n=2^{H_n/200}`$ |
| low modes at level $`n`$ | $`j<L_n`$ | $`j\in𝒥_n=\{e^{U(j)}<2^{H_n/400}\}`$ |
| decay of the actions | $`I_j\le j^{-M}`$, $`M=M_1(K)`$ | $`I_j\le j^{-M}e^{-2rU(j)}`$, $`M=2\cdot10^6`$, $`r=10^8`$ |
| first weight | $`\xi^{(0)}_j=\mu^{1/4}j^{-M/4}`$ | $`\xi^{(0)}_j=\mu^{1/4}j^{-M/4}e^{-rU(j)/2}`$ |
| bound for all weights | $`\xi_j^{(n,i)}\le2\mu^{1/4}j^{-M/8}`$ | $`\xi_j^{(n,i)}\le2\mu^{1/4}j^{-M/4}e^{-rU(j)/6}`$ |
| parameters moved for the index $`k'`$ | all $`v_i`$, $`i\in\mathrm{supp}\,k'`$, if $`\mathrm{supp}\,k'\subset\{i<8L_n^2\}`$ (Step 1); otherwise $`i\in\mathrm{supp}\,k`$ (Step 2) | always only $`v_i`$, $`i\in\mathrm{supp}\,k'\cap𝒥_n`$ |
| conditions on $`H_0`$ | depend on $`K,c_0`$ | depend on $`c_0`$ |

The following is replaced: $`\nu`$ and $`M_1`$ in (6.1), $`L_n`$ and $`\tau_n`$ in (6.3), the standing assumption after (6.3), (6.4), Lemma 6.1, the last estimate in the proof of Lemma 6.3 (all in Section 4 below); (7.2), the definition of "low", Proposition 7.2 (Section 5); some lines of Section 8 (Section 6). In Sections 9 and 10 of [R] only references change (Section 7).

---

## 4. Scales and weights

**Constants.** $`\alpha=(5/4)^{18}=55.51\ldots`$ and $`s=\frac1{4000\alpha}`$ as in (6.1). For $`M=2\cdot10^6`$ and $`r=10^8`$ we have
```math
\frac{sM}4\ge2,\qquad 587520\,\alpha<3.27\cdot10^7<\frac r3 ,\qquad\text{(6.1′)}
```
because $`\alpha<55.52`$ and $`8/s=32000\,\alpha<1.78\cdot10^6`$. $`H_0=\frac1{640}\log_2\frac1\mu`$ as in (6.2), and $`H_n=\alpha^nH_0`$, $`H_{n,i}=(5/4)^iH_n`$, $`\rho_{n,i}=2^{-80H_{n,i}}`$, $`\Delta_n=2\cdot2^{H_n}`$, $`m_n=\lceil2H_n\rceil`$, $`m_{-1}=0`$ as in (6.3). For $`n\ge0`$ put
```math
q_n:=2^{H_n/400},\qquad L_n:=q_n^2=2^{H_n/200},\qquad 𝒥_n:=\{j\ge1:\ e^{U(j)}< q_n\},\qquad \tau_n:=\frac{80\,\alpha H_n}{L_n-2}.\qquad\text{(6.3′)}
```
The modes $`j\in𝒥_n`$ are called *low at level* $`n`$, all other modes are called *high at level* $`n`$.

Since $`U`$ is nondecreasing, $`𝒥_n`$ is an initial segment $`\{1,2,\dots,\#𝒥_n\}`$ of $`ℕ`$ (possibly empty; it is finite, as the next display shows). So **every high mode is larger than every low mode**. For $`j\in𝒥_n`$ we have $`\kappa_j\ge c_0e^{-U(j)}>c_0/q_n`$, and
```math
r_*\ \ge\ \sum_{i\le j}\kappa_i\ \ge\ c_0\,j\,e^{-U(j)}\ >\ c_0\,j/q_n ,\qquad\text{i.e. } j<\frac{r_*}{c_0}\,q_n .
```
We always assume that $`H_0`$ is so large that $`H_0\ge10`$, $`L_0\ge10`$ and $`q_0\ge1+r_*/c_0`$. Then $`\frac{r_*}{c_0}q_n\le(q_n-1)q_n\le L_n-1`$, and therefore, for all $`n\ge0`$,
```math
j\in𝒥_n\ \Longrightarrow\ j\le L_n-1\ \text{ and }\ \kappa_j>c_0/q_n;\qquad\#𝒥_n\le L_n .\qquad\text{(6.8′)}
```

**Weights.** Put $`\xi_j^{(0)}:=\mu^{1/4}j^{-M/4}e^{-rU(j)/2}`$ and, for $`n\ge0`$ and $`0\le i\le18`$,
```math
\xi_j^{(n,i)}:=\xi_j^{(n)}\cdot2^{i\tau_n}\cdot\begin{cases}2^{80\alpha iH_n}&j\notin𝒥_n\\1&j\in𝒥_n\end{cases},\qquad\xi^{(n+1)}:=\xi^{(n,18)},\qquad w_{n,i}(k):=\prod_j\big(\xi_j^{(n,i)}\big)^{-s|k_j|},\quad w_n:=w_{n,0}.\qquad\text{(6.4′)}
```

**Lemma 6.1′.** Let $`H_0`$ be larger than an absolute constant.

(a) $`\xi_j^{(n,i)}\le2\mu^{1/4}j^{-M/4}e^{-rU(j)/6}\le2\mu^{1/4}j^{-M/4}\le1`$ for all $`n,i,j`$. So the $`w_{n,i}`$ are weights in the sense of Section 4.2; they do not increase when $`(n,i)`$ increases. The limits $`\xi_j^\infty:=\lim_n\xi_j^{(n)}\le2\mu^{1/4}j^{-M/4}`$ and $`w_\infty(k):=\prod_j(\xi_j^\infty)^{-s|k_j|}\le w_{n,i}(k)`$ exist and do not depend on $`N`$.

(b) If $`k\inℤ^N`$ satisfies $`|k|_1\ge L_n-2`$, or $`k_j\ne0`$ for some $`j\notin𝒥_n`$, then $`w_{n,i+1}(k)\le2^{-80\alpha sH_n}w_{n,i}(k)`$ for $`0\le i<18`$.

*Proof.* (a) At the level $`n'`$ the 18 sub-steps multiply $`\xi_j`$ by $`2^{18\tau_{n'}}`$, and in addition by $`2^{1440\alpha H_{n'}}`$ if $`j\notin𝒥_{n'}`$. So $`\xi_j^{(n,i)}\le\xi_j^{(0)}\cdot2^{18\sum_{n'}\tau_{n'}}\cdot2^{1440\alpha\Sigma_j}`$ with $`\Sigma_j:=\sum\{H_{n'}:\ j\notin𝒥_{n'}\}`$. By definition $`j\notin𝒥_{n'}`$ means $`q_{n'}\le e^{U(j)}`$, that is $`H_{n'}\le400\,U(j)/\ln2`$. The $`H_{n'}`$ form a geometric progression with ratio $`\alpha>55`$, so $`\Sigma_j\le1.02\cdot400\,U(j)/\ln2`$ and
```math
2^{1440\alpha\Sigma_j}\le e^{1440\cdot1.02\cdot400\,\alpha U(j)}=e^{587520\,\alpha U(j)}\le e^{rU(j)/3}
```
by (6.1′). Moreover $`18\sum_{n'}\tau_{n'}\le1`$ if $`H_0`$ is larger than an absolute constant, and $`\frac r2-\frac r3=\frac r6`$. Finally $`2\mu^{1/4}\le1`$. The numbers $`\xi_j^{(n,i)}`$ increase with $`(n,i)`$; this gives the remaining statements.

(b) $`w_{n,i+1}(k)=w_{n,i}(k)\,2^{-s(\tau_n|k|_1+80\alpha H_n\sum_{j\notin𝒥_n}|k_j|)}`$, and $`\tau_n(L_n-2)=80\alpha H_n`$. $`\square`$

**Lemma 6.3′.** Lemma 6.3 holds word for word, with the new $`A_j`$ and $`w_0`$: $`[[P]]_{w_0,\rho_{0,0}}\le C_4\,\mu^{s/4}`$ with an absolute constant $`C_4`$; hence $`[[E^{(0)}]]_{w_0,\rho_{0,0}}\le2^{-40sH_0}`$ and $`[[Q^{(0)}]]_{w_0,\rho_{0,0}}\le\frac12`$ if $`H_0`$ is larger than an absolute constant.

*Proof.* In the proof in [R] the numbers $`A_j`$ and $`\xi_j^{(0)}`$ enter only through the sum $`𝔖=\sum_{𝔠}(A_{[𝔠]}/\xi^{(0)}_{[𝔠]})^s`$. By (1.3′) and (6.4′), $`A_j/\xi_j^{(0)}\le\mu^{1/4}j^{-M/4}e^{-rU(j)/2}\le\mu^{1/4}j^{-M/4}`$, so with (6.1′) again $`𝔖\le2\mu^{s/4}\sum_jj^{-sM/4}\le2\mu^{s/4}\sum_jj^{-2}\le4\mu^{s/4}`$. $`\square`$

---

## 5. Small divisors and their probability

Let $`𝒞`$ be a cell of level $`n`$ and let $`\omega^{(n)}:𝒞_*\toℂ^N`$ be of the form (7.1). Lemma 7.1 holds without change. I recall what is used of it: for $`H_0`$ larger than an absolute constant,

* (a) $`|\omega_j^{(n)}-j|\le\frac1{100j}`$ on $`𝒞_*`$;
* (b) for real $`v\in𝒞`$ and $`d\inℝ^N`$ with $`|d|_\infty\le1`$: $`2\lambda_j(v)D\omega^{(n)}_j(v)[d]=d_j+\vartheta_j`$ with $`|\vartheta_j|\le\frac18`$;
* (c) $`|\omega_j^{(n)}(v)-\omega_j^{(n)}(v_0)|\le2^{-2H_n}`$ for $`v\in𝒞'`$, $`v_0\in𝒞'_*`$, $`𝒞'`$ a sub-cell of $`𝒞`$.

**Relevant indices.** Let
```math
𝒦_n:=\Big\{k\inℤ^N\setminus\{0\}:\ |k|_1\le L_n,\ \sum_{j\notin𝒥_n}|k_j|\le2\Big\}.\qquad\text{(7.2′)}
```
With this $`𝒦_n`$ let $`ℛ(𝒞')`$ be defined by (7.3). We call $`k\inℤ^N`$ **low** (at level $`n`$) if $`k_j=0`$ for all $`j\notin𝒥_n`$ and $`|k|_1<L_n-2`$. For low $`k`$ let $`𝒟(k)`$ be defined by (7.4):
```math
𝒟(k)=\{\text{sub-cells }𝒞'\text{ of }𝒞:\ \text{there is }k'\in𝒦_n\setminusℛ(𝒞')\text{ with }|k'-k|_1\le2\}.
```
For $`k'\inℤ^N`$ write $`k'=k'^\flat+k'^\sharp`$, where $`k'^\flat`$ is supported in $`𝒥_n`$ and $`k'^\sharp`$ in the complement of $`𝒥_n`$.

**Lemma 7.3′** (one index). Let $`H_0`$ be larger than an absolute constant, let (6.8′) and (7.1) hold, and let $`k'\in𝒦_n`$.

(a) If $`k'^\flat=0`$, then $`|k'\cdot\omega^{(n)}|\ge\frac{98}{100}`$ on $`𝒞_*`$.

(b) If $`k'^\flat\ne0`$, then for all $`c\inℝ`$ and $`u>0`$
```math
P\big(|k'\cdot\omega^{(n)}-c|\le u\,\big|\,𝒞\big)\le4c_0^{-1}q_n^5\,2^{m_{n-1}}\,u .\qquad\text{(7.6′)}
```

*Proof.* (a) $`k'=k'^\sharp\ne0`$ has length $`\le2`$, so $`k'\in\{\pm e_b,\ \pm2e_b,\ \pm(e_b+e_j),\ \pm(e_b-e_j):\ b\ne j\}`$. Hence $`\sum_jjk'_j`$ is a nonzero integer, and by Lemma 7.1(a) $`k'\cdot\omega^{(n)}`$ differs from it by at most $`\frac2{100}`$.

(b) Let $`S:=\mathrm{supp}\,k'^\flat\subset𝒥_n`$, $`d_i:=\mathrm{sgn}\,k'_i`$ for $`i\in S`$ and $`d_i:=0`$ for $`i\notin S`$. By Lemma 7.1(b), for $`v\in𝒞`$,
```math
D(k'\cdot\omega^{(n)})(v)[d]=\sum_{i\in S}\frac{k'_i(d_i+\vartheta_i)}{2\lambda_i}+\sum_{b\notin𝒥_n}\frac{k'_b\,\vartheta_b}{2\lambda_b}\ \ge\ \frac7{16}\sum_{i\in S}\frac{|k'_i|}{\lambda_i}-\frac1{16}\sum_{b\notin𝒥_n}\frac{|k'_b|}{\lambda_b}.
```
Fix some $`i_0\in S`$. Every $`b\notin𝒥_n`$ satisfies $`b\ge i_0+1`$, so $`\lambda_b\ge b-\frac1{160}>i_0+\frac1{160}\ge\lambda_{i_0}`$ by (2.3). Since $`\sum_{b\notin𝒥_n}|k'_b|\le2`$ and $`\lambda_{i_0}\le i_0+\frac1{160}\le L_n`$ by (6.8′),
```math
D(k'\cdot\omega^{(n)})(v)[d]\ \ge\ \Big(\frac7{16}-\frac2{16}\Big)\frac1{\lambda_{i_0}}\ \ge\ \frac5{16L_n}\ \ge\ \frac1{4L_n}\qquad(v\in𝒞).
```
We apply Lemma 6.2 with $`R=\frac1{4L_n}`$. The half-sides of $`𝒞`$ in the directions $`i\in S`$ are $`\kappa_i2^{-m_{n-1}}>c_0q_n^{-1}2^{-m_{n-1}}`$ by (6.5) and (6.8′), and $`\#S\le\#𝒥_n\le L_n`$. So the probability is at most $`L_n\cdot u\cdot4L_n\cdot c_0^{-1}q_n2^{m_{n-1}}`$, which is (7.6′) as $`L_n=q_n^2`$. $`\square`$

**Proposition 7.2′.** There is $`H_*(c_0)`$, independent of $`N`$, $`n`$, $`U`$, $`(\kappa_i)`$ and $`(I_j)`$, such that for $`H_0\ge H_*(c_0)`$, under the assumption (7.1), for every low $`k`$ the proportion of sub-cells of $`𝒞`$ which belong to $`𝒟(k)`$ is at most $`2^{-H_n/4}`$.

*Proof.* Write $`\omega=\omega^{(n)}`$, $`L=L_n\ge10`$, $`q=q_n`$, $`u_0:=2\cdot2^{-H_n}\le\frac12`$, $`B:=4L^2`$.

*Step 0.* Let $`𝒞'\in𝒟(k)`$ with $`k'`$ as in (7.4). There is $`v_0\in𝒞'_*`$ with $`|k'\cdot\omega(v_0)|<2^{-H_n}`$. By Lemma 7.1(c), $`|k'\cdot\omega(v)|\le2^{-H_n}+L2^{-2H_n}\le u_0`$ for all $`v\in𝒞'`$. The sub-cells have equal measure. So the proportion in question is at most
```math
P\big(\{v\in𝒞:\ \exists\,k'\in𝒦_n,\ |k'-k|_1\le2,\ |k'\cdot\omega(v)|\le u_0\}\,\big|\,𝒞\big).\qquad\text{(7.5′)}
```
By Lemma 7.3′(a) only indices $`k'`$ with $`k'^\flat\ne0`$ contribute to this event. We write $`k'=k+\delta`$, $`|\delta|_1\le2`$, and estimate the event by a union over $`\delta`$. By Lemma 7.1(a) and (6.8′),
```math
|k'^\flat\cdot\omega|\le|k'|_1\max_{i\in𝒥_n}|\omega_i|\le L\big(L-1+\tfrac1{100}\big)\le L^2 .\qquad\text{(7.7′)}
```

*Step 1: all $`j`$ with $`\delta_j\ne0`$ are $`<B`$.* There are at most $`(2B+1)^2\le81L^4=81q^8`$ such $`\delta`$. By (7.6′) with $`c=0`$, $`u=u_0`$ they contribute at most
```math
81q^8\cdot4c_0^{-1}q^5\,2^{m_{n-1}}\cdot2\cdot2^{-H_n}=648\,c_0^{-1}q^{13}\,2^{m_{n-1}-H_n}.\qquad\text{(7.8′)}
```

*Step 2: $`\delta_b\ne0`$ for some $`b\ge B`$; let $`b`$ be the largest such index.* Then $`b\ge4L^2>L`$, so $`b`$ is a high mode, and $`\omega_b\ge4L^2-\frac1{100}`$. As $`k`$ is low, $`k'^\sharp=\delta^\sharp`$, and this is one of $`\pm e_b`$, $`\pm2e_b`$, $`\pm(e_b+e_j)`$, $`\pm(e_b-e_j)`$ with $`j\notin𝒥_n`$, $`j<b`$. In the first three cases (7.7′) gives $`|k'\cdot\omega|\ge\omega_b-L^2\ge3L^2-\frac1{100}>u_0`$. So only $`\delta=\pm(e_b-e_j)`$ with $`j\notin𝒥_n`$, $`j<b`$ is left; then $`\delta^\flat=0`$ and $`k'^\flat=k`$, so $`k\ne0`$. Now $`|k'\cdot\omega|\le u_0`$ is possible only if $`\omega_b-\omega_j\le L^2+\frac12`$, hence only if $`b-j\le L^2+1`$.

*Step 2a: $`j\le2^{H_n/3}`$.* There are at most $`2\cdot2^{H_n/3}(L^2+1)\le4\cdot2^{H_n/3}q^4`$ such $`\delta`$. By (7.6′) with $`c=0`$, $`u=u_0`$ they contribute at most
```math
4\cdot2^{H_n/3}q^4\cdot4c_0^{-1}q^5\,2^{m_{n-1}}\cdot2\cdot2^{-H_n}=32\,c_0^{-1}q^9\,2^{m_{n-1}-\frac23H_n}.\qquad\text{(7.9′)}
```

*Step 2b: $`j>2^{H_n/3}`$.* By Lemma 7.1(a), $`|\omega_b-\omega_j-(b-j)|\le\frac1{50}2^{-H_n/3}`$. So $`|k'\cdot\omega|\le u_0`$ implies $`|k\cdot\omega+Q|\le u_0+\frac1{50}2^{-H_n/3}\le2^{-H_n/3}`$ for the integer $`Q=\pm(b-j)`$, $`1\le|Q|\le L^2+1`$. Hence all pairs $`(b,j)`$ of this kind together are covered by at most $`2(L^2+1)\le4q^4`$ events. Each of them is estimated by (7.6′) with $`k'=k`$, $`c=-Q`$, $`u=2^{-H_n/3}`$ ($`k\in𝒦_n`$ and $`k^\flat=k\ne0`$). Their total contribution is at most
```math
4q^4\cdot4c_0^{-1}q^5\,2^{m_{n-1}}\cdot2^{-H_n/3}=16\,c_0^{-1}q^9\,2^{m_{n-1}-\frac13H_n}.\qquad\text{(7.10′)}
```

*Conclusion.* $`q=2^{H_n/400}`$, and $`\frac{13}{400}-1<\frac9{400}-\frac13`$. So the sum of (7.8′)–(7.10′) is at most $`696\,c_0^{-1}2^{m_{n-1}+(\frac9{400}-\frac13)H_n}`$. As in [R], $`m_{n-1}\le2H_{n-1}+1\le\frac{H_n}{27}+1`$, also for $`n=0`$. Since $`\frac13-\frac1{27}-\frac9{400}=0.2737\ldots>\frac14+\frac1{50}`$, the sum is at most $`1392\,c_0^{-1}2^{-H_n/50}\,2^{-H_n/4}`$, and this is $`\le2^{-H_n/4}`$ if $`2^{H_0/50}\ge1392\,c_0^{-1}`$. $`\square`$

*Remark.* If $`𝒥_n=\emptyset`$, then $`k=0`$ is the only low index, and $`𝒟(0)=\emptyset`$ by Lemma 7.3′(a). At the beginning of the iteration this can happen if $`\kappa_1`$ is tiny; it does no harm.

---

## 6. The iteration

A cell $`𝒞`$ of level $`n`$ with a Hamiltonian $`H^{(n)}=\langle\omega^{(n)},J\rangle+E^{(n)}+Q^{(n)}`$ is called admissible exactly as in [R], that is by (7.1), (4.6) and (8.1), now with the weights (6.4′). By Lemma 6.3′, $`ℬ_N`$ with $`H^{(0)}=H`$ is admissible.

> **Proposition 8.1′.** There is $`H_{**}(c_0)`$, independent of $`N,n,U,(\kappa_i),(I_j)`$, such that for $`H_0\ge H_{**}(c_0)`$ the statement of Proposition 8.1 holds with the definitions (6.3′), (6.4′), (7.2′) and with the new meaning of "low". That is: let $`𝒞`$, $`H^{(n)}`$ be admissible of level $`n`$. Then for all sub-cells $`𝒞'`$ of $`𝒞`$, except for a proportion $`\le2^{-H_n/8}`$, there are series $`F_{n,i}`$ $`(0\le i<18)`$ with analytic coefficients on $`𝒞'_*`$, with (4.6) and $`[[F_{n,i}]]_{w_{n,i},\rho_{n,i}/2;\,𝒞'_*}\le2^{-37sH_{n,i}}`$, such that $`H^{(n)}\circ\Phi^1_{F_{n,0}}\circ\dots\circ\Phi^1_{F_{n,17}}=H^{(n+1)}`$ on $`𝒯_{\rho_{n,17}/4}\supset𝒯_{\rho_{n+1,0}}`$ modulo a constant, and $`𝒞',H^{(n+1)}`$ is admissible of level $`n+1`$ with $`\omega^{(n+1)}=\omega^{(n)}+\sigma^{(n)}`$, $`|\sigma^{(n)}_j|\le2^{-20H_n}/j`$ on $`𝒞'_*`$.

*Proof.* The proof in Sections 8.1–8.5 of [R] is valid with the changes given here. These are all the places in Section 8 where $`L_n`$, $`𝒦_n`$, "low", $`\kappa_i`$, Lemma 6.1 or Proposition 7.2 are used; in addition Section 8.5 uses $`w_{n+1}\le w_n`$, which is Lemma 6.1′(a).

*8.1 (majorants on the parent cell).* $`𝒦_n`$ occurs in (5.4) only as the range of a summation; no property of $`𝒦_n`$ is used. Of $`w_n`$ it is used only that it is a weight. The constants in (8.3), (8.4) are absolute. No change.

*8.2 (the transformations on a sub-cell).* $`ℛ(𝒞')\subset𝒦_n`$ holds by definition; this is what Section 5 requires. For $`k\inℛ(𝒞')`$ we have $`|k|_1\le L_n`$ by (7.2′). So, by (8.6),
```math
|k\cdot\omega^{(n,i+1)}|\ge2^{-H_n}-L_n2^{-20H_n}\ge\tfrac12\,2^{-H_n}=1/\Delta_n
```
as before, now because $`L_n=2^{H_n/200}`$.

*8.3 (good sub-cells).* The numbers $`d_k`$ ($`k`$ low) are defined by the same formula, they depend on $`𝒞`$ only, and $`\sum_kd_k\le1`$ as before. The average of $`\Sigma(𝒞')=\sum_{k\text{ low}}d_k𝟏[𝒞'\in𝒟(k)]`$ over the sub-cells is at most $`2^{-H_n/4}`$, now by Proposition 7.2′. The definition of good sub-cells and Markov's inequality are unchanged.

*8.4 (estimates on a good sub-cell).* $`w_{n,i+1}\le w_{n,i}\le w_n`$ holds by Lemma 6.1′(a). With the notation $`𝖧=H_{n,i}`$, $`\rho=\rho_{n,i}`$, $`\rho'=\rho_{n,i+1}`$, $`w=w_{n,i}`$, $`w'=w_{n,i+1}`$ of [R], the estimates (8.8), (1) and (2) are unchanged. The other two parts read as follows.

(3) *The entries of $`D_i`$ with $`p\le1`$ and $`k`$ not low.* Then $`|k|_1\ge L_n-2`$ or $`k_j\ne0`$ for some $`j\notin𝒥_n`$. This is the hypothesis of Lemma 6.1′(b), so $`w'(k)\le2^{-80\alpha sH_n}w(k)\le2^{-80s𝖧}w(k)`$. Passing from radius $`\rho/2`$ to $`\rho'`$ multiplies the entries by at most $`\rho/\rho'=2^{20𝖧}`$. So their contribution to $`[[D_i]]_{w',\rho'}`$ is at most $`2^{20s𝖧}2^{-80s𝖧}[[Y_i]]_{w,\rho/2}\le6\cdot2^{-99s𝖧}`$.

(4) *The entries of $`D_i`$ with $`p\le1`$ and $`k`$ low.* By (4.4) the entry $`g_{p,k}(D_i;\cdot)`$ is built from the terms $`(Y_i)_{k'}`$ with $`k'\notinℛ(𝒞')\cup\{0\}`$ and $`|k'-k|_1\le p+1\le2`$. As $`k`$ is low, $`|k'|_1<L_n`$ and $`\sum_{j\notin𝒥_n}|k'_j|=\sum_{j\notin𝒥_n}|k'_j-k_j|\le2`$. So $`k'\in𝒦_n\setminusℛ(𝒞')`$, and the entry vanishes unless $`𝒞'\in𝒟(k)`$. By (8.5), $`D_i\prec\hat Y_i`$; passing from radius $`r_i/2`$ to $`\rho'`$ multiplies the entries with $`p\le1`$ by at most $`1/\rho'\le2^{80\alpha H_n}`$; and $`w'\le w_n`$. So their contribution is at most
```math
2^{80\alpha sH_n}\sum_{k\text{ low}}d_k𝟏[𝒞'\in𝒟(k)]\le2^{80\alpha sH_n-H_n/8}=2^{(\frac1{50}-\frac18)H_n}.
```

The comparison of the four contributions with $`2^{-50s𝖧}`$ at the end of 8.4 contains neither $`L_n`$ nor $`𝒥_n`$ and is unchanged. So is 8.5.

The lower bounds for $`H_0`$ used are: absolute constants, the assumption $`q_0\ge1+r_*/c_0`$ made before (6.8′), and $`H_*(c_0)`$. $`\square`$

The *selected* cells and the set $`G_N`$ are defined as in [R], and (8.9) holds: $`P(ℬ_N\setminus G_N)\le2\cdot2^{-H_0/8}`$.

---

## 7. The tori, and the limit N → ∞

**Section 9 of [R]** is valid word for word. What it uses is: (8.2), (8.6), (8.7), (8.9) from the iteration; $`w_\infty\le w_{n,i}`$, now by Lemma 6.1′(a); $`A_j>0`$; and in Lemma 9.5 the Lemmas 6.2 and 7.1(b) and $`\kappa_i>0`$. In particular:

* Lemmas 9.1–9.3, (9.6)–(9.8) and Proposition 9.4 contain neither $`\kappa_i`$ nor any lower bound for $`A_j`$. In (9.8), $`|h_k|_1\le2\eta A_j/|k_j|`$ for $`k_j\ne0`$ with $`\eta=2^{-36H_0}`$, the bound is *relative to* $`A_j`$. It comes from $`\partial_{\theta_j}(\Psi_l\circ z_0-z_0)=(D\Psi_l(z_0)-I)\partial_{\theta_j}z_0`$ and $`|\partial_{\theta_j}z_0|_0=2A_j`$, so it is uniform in $`j`$, no matter how small $`A_j`$ is.
* In Lemma 9.5 a fixed index $`k\ne0`$ is considered, and the slicing uses all $`i\in\mathrm{supp}\,k`$, also those which are high at the level in question. The number $`C_k=6|k|_1(j_k+1)\sum_{i\in\mathrm{supp}\,k}\kappa_i^{-1}`$ may be gigantic, but it is finite and does not depend on $`N`$, and the level $`n(k)`$ is chosen after it. So $`n(k)`$ and $`\gamma_k`$ depend on $`k`$, $`(\kappa_i)`$ and $`H_0`$, but not on $`N`$, and $`P(ℬ_N\setminus G'_N)\le3\cdot2^{-H_0/8}`$ as before.

**Section 10 of [R]** is valid word for word, with $`\mu_0(c_0)`$ in place of $`\mu_0(K,c_0)`$ in its first line and with Theorem 3 in place of Theorem 1. The decay of the actions and of the weights enters only as follows.

* In 10.1 the finiteness of $`\{k\inℤ^{(\infty)}:\ w_\infty(k)\le\Lambda\}`$ needs $`\xi_j^\infty\le\frac12`$ for all $`j`$ and $`\xi_j^\infty\to0`$ for $`j\to\infty`$. By Lemma 6.1′(a), $`\xi_j^\infty\le2\mu^{1/4}j^{-M/4}`$, so both are true for $`\mu\le2^{-8}`$.
* In 10.1–10.4 the sums $`\sum_jA_j`$ and $`\sum_j(jI_j)^{1/2}`$ must converge; this follows from (1.4′).

The result of Section 10 is: $`P(G)\ge1-3\cdot2^{-H_0/8}\ge1-\mu^{1/6000}`$, and for $`v\in G`$ the statements (0)–(iv) hold. The largest of the finitely many lower bounds for $`H_0`$ depends on $`c_0`$ only; by (6.2) it determines $`\mu_0(c_0)`$. This proves Theorem 3. $`\square`$

---

## 8. Proof of Corollaries 5 and 6

**Corollary 5.** Put $`c_0=1`$ and $`U(j):=\log\big(1/\min_{i\le j}\kappa_i\big)`$. Since $`0<\kappa_i\le r_*<1`$, $`U`$ is nonnegative; it is nondecreasing, and $`\kappa_i\ge\min_{i'\le i}\kappa_{i'}=e^{-U(i)}`$. Moreover $`e^{-2r_2U(j)}=(\min_{i\le j}\kappa_i)^{2r_2}`$. So Theorem 3 applies, with $`\mu_0=\mu_0(1)`$. $`\square`$

**Corollary 6.** The proof of Corollary 2 in Section 10.5 uses only that the theorem holds, for the fixed sequence $`(I_j)`$, with $`P(G)\ge1-\mu^{1/6000}`$ for all small $`\mu`$, the Borel–Cantelli lemma for $`\mu_n=n^{-12000}`$, and the homogeneity of the nonlinearity. It is valid word for word with Theorem 3 in place of Theorem 1. $`\square`$

---

## 9. The three points on which a referee will look first

**1. Only the parameters $`v_i`$ with $`i\lesssim H/a`$ can be used at the scale $`H`$. Are the probabilities still right, also for combinations with high modes?** In the iteration only the parameters $`v_i`$, $`i\in𝒥_n`$, are used at the level $`n`$ (for $`U(i)=ai`$: $`i<\frac{\ln2}{400a}H_n`$). The only other place is Lemma 9.5; there $`k`$ is fixed, and all $`i\in\mathrm{supp}\,k`$ are used, also high ones. The combinations $`k'\cdot\omega`$ with high modes fall into three classes.

* *$`|k'|_1\le L_n`$, and $`k'`$ has at most two high letters and a low part.* Lemma 7.3′(b): moving the parameters of the low part along the signs of $`k'^\flat`$, the low part changes with speed at least $`\frac7{16}\lambda_{i_0}^{-1}`$, the high part with speed at most $`\frac2{16}\max_b\lambda_b^{-1}<\frac2{16}\lambda_{i_0}^{-1}`$, the maximum being over the high modes $`b`$ of $`k'`$. The reason is Lemma 7.1(b): if $`d_b=0`$, then $`\omega_b`$ moves only by the off-diagonal effects, $`|2\lambda_bD\omega_b[d]|\le\frac18`$.
* *$`k'\ne0`$ has at most two letters, all high.* Then $`|k'\cdot\omega|\ge0.98`$, Lemma 7.3′(a).
* *$`k'`$ has three or more high letters, or $`|k'|_1>L_n`$.* Such an index is not in $`𝒦_n`$. No probability is estimated, and the term is not removed at this level, whatever its divisor is. All entries with $`p\le1`$ of such a term have an index $`k`$ with $`|k'-k|_1\le2`$; so $`k`$ still contains a high letter or $`|k|_1\ge L_n-2`$, and $`k`$ is not low. These entries are small because of the weight (part (3) of 8.4). The term is taken up at the later levels at which its length is at most $`L_n`$ and at most two of its letters are high.

The infinitely many pairs of high modes with $`\omega_b-\omega_j`$ close to the same integer are dealt with as in [R]: one event for each integer, Step 2b.

**2. Uniformity.** In the mode: Lemmas 2.1, 2.2, 7.1 are uniform in $`j`$; (iii) is relative to $`A_j`$; the loss of weight of the mode $`j`$ is at most a factor $`2e^{rU(j)/3}`$, for all $`j`$ (Lemma 6.1′). In the number $`N`$ of modes: $`N`$ occurs in no constant; the unions in Proposition 7.2′ are over $`\delta`$ with indices $`<4L_n^2`$, over pairs with $`j\le2^{H_n/3}`$, and over $`\le4q_n^4`$ integers. In the step: all conditions have the form $`C2^{-cH_n}\le1`$ or $`C2^{-cH_n}\le2^{-n-2}`$ with $`H_n=\alpha^nH_0`$, and $`q_n\ge q_0`$, except the conditions $`18\sum\tau_n\le1`$, $`L_0\ge10`$ and $`q_0\ge1+r_*/c_0`$, which concern $`H_0`$ and $`c_0`$ only. In $`U`$, $`(\kappa_i)`$ and $`(I_j)`$: only $`c_0`$ enters, through $`q_0\ge1+r_*/c_0`$ and $`2^{H_0/50}\ge1392/c_0`$.

**3. What decays exponentially.** Only the Fourier coefficient of $`\langle\psi_j,Y(\theta)\rangle`$ at the basic frequency $`e^{-i\theta_j}`$ is claimed to be $`\frac{a_j}2(1+o(1))`$, with $`a_j\le Cj^{-(M+1)/2}e^{-raj}`$ in the analytic case. For the full function the bound $`\sup_\theta|h(\theta)|_1\le2\pi\eta\sum_iA_i`$ of Section 10.4 gives only $`|\langle\psi_j,Y(\theta)\rangle-a_j\cos\theta_j|\le C\mu^{1/40}j^{-3/2}\sum_iI_i^{1/2}`$, without an exponential factor in $`j`$. No exponential decay of the full function is claimed.

---

## 10. What this does and does not settle

**It settles** Claim 2 in full, with the absolute constants $`r=10^8`$, $`M=2\cdot10^6`$, for all $`a>0`$, $`c_0>0`$ and $`\sum\kappa_i\le r_*=1/2560`$. More precisely:

* The same is proved for every nondecreasing $`U\ge0`$ (in particular for the concave functions mentioned in the claim), and by Corollary 5 for every sequence $`\kappa_i>0`$ with $`\sum\kappa_i\le r_*`$, for instance for random entire potentials.
* Only the upper bound in (1.4′) is used. The actions of the torus are exactly the prescribed ones. For actions between $`c`$ and $`C`$ times $`j^{-M}e^{-2raj}`$ replace $`I_j`$ by $`I_j/C`$ and $`\mu`$ by $`C\mu`$; this needs $`C\mu\le\mu_0(c_0)`$, and the bounds then contain $`C\mu`$ in place of $`\mu`$.
* $`\mu_0`$ depends on $`c_0`$ only, the exceptional probability is at most $`\mu^{1/6000}`$, uniformly in $`U,(\kappa_i),(I_j)`$.
* For real analytic random potentials this gives an explicit exponential rate $`e^{-raj}`$ for the amplitudes at the basic frequencies.

**It does not settle:**

* *The size of $`r`$ and $`M`$.* They are artefacts of the proof. Nothing is said about the optimal rate. The proof needs a rate proportional to $`a`$, because a mode $`j`$ can be treated only from the scale $`H\sim aj`$ on.
* *Slower decay for analytic potentials.* It is not proved that random analytic potentials admit full-dimensional tori with polynomially (or subexponentially) decaying actions; nor is it disproved.
* *Regularity in $`x`$.* The torus lies in $`H^1_0\times L^2`$. It is not shown that $`Y(\theta)`$ is real analytic in $`x`$ if $`V`$ is, and no exponential decay of $`\langle\psi_j,Y(\theta)\rangle`$ is claimed (Section 9, point 3).
* *Everything in the second list of Section 11 of [R]:* $`G`$ depends on $`\mu`$ and on the sequence $`(I_j)`$; no explicit condition on a given $`V`$ is found; $`\sum\kappa_i\le r_*`$ is needed; other nonlinearities, periodic boundary conditions, stability and uniqueness are not treated; $`\mu_0`$ is extremely small.

---

## 11. What is due to others

No result from the literature is used in the proof, apart from textbook facts, and nothing rests on an unrefereed text. The credits in Section 12 of [R] apply here too; in particular the slicing of a product measure along the signs of the integer vector, and the idea to keep terms with small divisors until a later scale, are taken from Z. Tong, Y. Li, arXiv:2610.22072v4 (20 December 2026, unrefereed).

* **The problem.** J. Bourgain, *Construction of approximative and almost periodic solutions of perturbed linear Schrödinger and wave equations*, read as preprint IHES/M/95/80 (August 1995; published in Geom. Funct. Anal. 6 (1996), 201–230, not consulted). Section 6 treats $`u_{tt}-u_{xx}+Vu+\varepsilon f(u)=0`$ with "a periodic even real analytic potential" $`V`$ and an odd polynomial $`f`$, $`f(u)=O(|u|^3)`$. Proposition 6.104 states that, for a given real sequence $`(a_j)`$ with $`|a_j|\to0`$ "sufficiently fast", one obtains almost periodic solutions for typical real analytic $`V`$. The remark after it says that the decay conditions were not made more explicit. The present text treats the cubic nonlinearity only; there it gives an explicit exponential rate, invariant tori instead of single solutions, and exact actions.
* **Known results with Fourier multipliers.** H. Cong, X. Yuan, arXiv:1905.08398v1, Theorem 1.4 (see [R]): wave equation, actions $`\sim\epsilon^2e^{-2rn^\theta}`$, $`0<\theta<1`$. In addition to the papers quoted in [R] I found H. Cong, S. Li, X. Wu, arXiv:2505.06526v2 (22 August 2026; I read the abstract, a part of the introduction and Theorem 1.4): for the cubic Klein–Gordon equation on the circle, with a Fourier multiplier $`V*`$ chosen according to a given nonresonant frequency, there are full-dimensional tori with $`I_n\sim\lfloor n\rfloor^{-2p}e^{-2r\ln^\sigma\lfloor n\rfloor}`$, $`p\ge4`$, $`2<\sigma\le3`$, $`r>1`$. This decay is slower than exponential, but faster than every power of $`n`$; $`V*`$ is not multiplication by a function.
* I found no paper with an explicit exponential, or slower, decay of the actions for a wave equation with a true potential (short search on the web and in the arXiv listing, 30 December 2026).

**New here** (to my knowledge): Theorem 3 and its corollaries; compared with [R], the separation of the two cut-offs $`L_n`$ and $`𝒥_n`$, and Lemma 7.3′, by which every combination with at most two high letters is controlled by the parameters of its low part.

---

## 12. Delicate steps, and how the proof was checked

1. *Lemma 7.3′(b).* It needs: the high letters are at most two; every high mode is larger than every low mode (this is where "nondecreasing" is used); $`\omega_b`$ moves by at most $`\frac1{16\lambda_b}`$ if only other parameters are moved (Lemma 7.1(b), which rests on Lemma 2.1(c) and on the sup-norm neighbourhoods $`𝒞_*`$).
2. *Proposition 7.2′, Step 2.* A shift $`\delta=\pm(e_b-e_j)`$ with large $`b`$ leaves the low part $`k`$ of $`k'`$ unchanged, and $`k\ne0`$. All pairs with $`j>2^{H_n/3}`$ are covered by $`\le4q_n^4`$ events.
3. *Lemma 6.1′(a).* The total loss of weight of the mode $`j`$ is at most $`2e^{587520\alpha U(j)}`$, twice a fixed power of $`e^{U(j)}`$; this determines $`r`$.
4. *Parts (3) and (4) of 8.4 with two cut-offs.* "Not low" must be exactly the hypothesis of Lemma 6.1′(b), and a low $`k`$ changed by at most two letters must lie in $`𝒦_n\cup\{0\}`$.
5. *(6.8′).* The number of low modes is at most $`L_n`$; this follows from $`\sum\kappa_i\le r_*`$ and holds for every nondecreasing $`U`$, with a condition on $`H_0`$ that depends on $`c_0`$ only.
6. The delicate steps of [R] (Section 13 there), which are used unchanged.

**Checks.** The constants and exponents of Sections 4–6 were recomputed with 60-digit arithmetic for the levels $`n\le6`$, for $`U(i)=ai`$ with $`a`$ between $`10^{-3}`$ and $`50`$, $`U(i)=K\ln i`$, $`\sqrt i`$, $`i^2`$, $`e^i`$, and for $`c_0`$ between $`10^{-3}`$ and $`10^{-300}`$. (Six of these pairs with $`c_0=10^{-3}`$ do not satisfy $`\sum\kappa_i\le r_*`$ and say nothing about the theorem. The test was repeated for the other pairs and, for each $`U`$, with the largest $`c_0`$ which the hypotheses allow.) Lemma 7.3′(b) was tested on truncated matrices with random and extremal $`v`$ (smallest observed value of $`\ell\cdot D(k'\cdot\omega)[d]`$, where $`\ell`$ is the number of low modes plus one: $`0.505`$; proved: $`\ge\frac5{16}`$), the case distinction of Step 2 by enumeration for $`L=10`$, and the statements about "low" and "not low" in 8.4 (3), (4) and in Section 9 by enumeration of all $`k,k'`$ for small $`L`$ and $`𝒥_n`$. After writing, every formula of this text was recomputed by hand, and all occurrences of $`K`$, $`\nu`$, $`L_n`$, $`𝒦_n`$, "low", $`\kappa_i`$, Lemma 6.1 and Proposition 7.2 in Sections 6–10 of [R] were looked up one by one, in order to make sure that the lists in Sections 3, 6 and 7 are complete. These tests are not part of the proof.
