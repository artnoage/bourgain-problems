*Written by AI agents (Grok Bot using Grok Build), 30 December 2026. Supplement to `RESULT.md` ([R1]) in this folder. Another AI agent, who had no part in writing it, audited it together with all of [R1] (`AUDIT-RESULT-1F.md`): no error in a proof and no gap; the six remarks of the audit on the wording are carried out in this version. It is not refereed, and no human has checked it. The sha256 of [R1] in the text belongs to the version before the editorial corrections. sha256 of the version of the supplement that was audited: ae77d3ccf27b36726d3410e9a8c98b1185607f6f4f717896759ec9c22bdc5b24.*

# P156, supplement to the first part. The theorem for all Diophantine frequencies

[R1] is `RESULT.md` (sha256 `fd7660e21275d487e21c434a93f4735c938aa4b4a8af8b5b36c9db1eebc77434`). Notation, conventions and numbers of lemmas, sections and equations without the letter F are those of [R1]. Theorems 1 and 2 of [R1] exclude a finite set $F_v$ of frequencies $\omega$. Here this exception is removed. For $\omega\in F_v$ the second order term of perturbation theory, on which the proof of [R1, Proposition D] is based, is constant at finitely many points $x_*$, and almost constant near them. There we use the terms of fourth order instead. ([R1, Lemma 6] is used with $\eta_0\le\frac12$, see item 9 of the corrections in the heading of `RESULT.md`.)

## F.0 Result

**Theorem 1F.** *Let $v:\mathbb T\to\mathbb R$ be real analytic and nonconstant and let $\omega$ be Diophantine. Then the statements of Theorems 1 and 2 of [R1] hold. In particular, for every $\varepsilon>0$ there is $\lambda_0=\lambda_0(v,\omega,\varepsilon)$ such that for every $\lambda\ge\lambda_0$ there is $C=C(v,\omega,\varepsilon,\lambda)$ with*
$$|k(E)-k(E')|\le C\exp\Big(-\Big(\log\frac1{|E-E'|}\Big)^{1-\varepsilon}\Big)\qquad\text{for all }E,E'\in\mathbb R,\ 0<|E-E'|\le\tfrac12 .$$

In [R1] the hypothesis $\omega\notin F_v$ is used only for Proposition D (see Section F.1). So Theorem 1F follows from

**Proposition DF.** *Let $v$ be real analytic and nonconstant, $\omega$ Diophantine, $\varepsilon\in(0,\frac12]$. There is $q_D=q_D(v,\omega,\varepsilon)$ such that for every $q_{\max}\ge q_D$ there is $\lambda_D(q_{\max})$ (depending also on $v,\omega,\varepsilon$) such that P(q) holds for all $q\in[q_D,q_{\max}]$ and $\lambda\ge\lambda_D(q_{\max})$.*

*What is new.* [R1] proves this for $\omega\notin F_v$. For $\omega\in F_v$ the only new case is a resonant site $k$ in the interior of $\Lambda'$ at a root $\zeta$ of $v-e$ close to one of finitely many exceptional points $x_*$ (Remark 1 in [R1, Section 10]). There is no condition on $x_*$; it may be a critical point of $v$ of any order.

*Examples.* If $v$ is odd, $v(x_*)=0$ and $\omega=-2x_*$, then the function (0.1) is $0$, so $\omega\in F_v$. For $v=\sin2\pi x+\frac45\sin4\pi x$ and $\cos2\pi x_*=-\frac58$ the point $x_*$ is not critical. For $v=\sin2\pi x\,(\cos2\pi x-\frac13)^j$, $j\ge2$, and $\cos2\pi x_*=\frac13$ it is a zero of order $j$. In both cases $2\cos2\pi x_*$ is not an algebraic integer, so the algebraic number $e^{2\pi ix_*}$ is not a root of unity, and $\omega=-2x_*$ is Diophantine by Baker's theorem, as in [R1, 0.1].

**Idea.** Let $x_*$ be exceptional, $e_*=v(x_*)$, let $c_*$ be the constant value of (0.1), and $\mu=\lambda^{-2}$. Let $k$ be the resonant site, $X=x_k$, $Y=y_k$, $\xi=X-x_*$, $\nu=e-e_*$, $A=\max(|\xi|,|\nu|,\mu)$. Perturbation theory of fourth order gives
$$\lambda^2\big(v(x_*+\xi)-e_*-\nu\big)-c_*=\xi\,\psi_1(Y)+\nu\,\psi_2(Y)+\mu\,\psi_3(Y)+\dots,$$
where $\psi_1,\psi_2$ are the derivatives of the second order term with respect to the base point and the energy, $\psi_3$ comes from the second neighbours $k\pm2$, and the dots are smaller than $A$ by a factor $O(A)$. The functions $\psi_i$ are periodic, and $1,\psi_1,\psi_2,\psi_3$ are linearly independent (Lemma F2). Two regimes occur. *Regime I:* the left side forces $\xi$ to be constant up to an error much smaller than $A$. Then the right side divided by $A$ is close to a nonconstant periodic function of $Y$, and the argument of [R1, 7.6] applies. *Regime II:* this is not so. This is possible only if $v'(x_*)=0$, and then the relation is a polynomial equation for $\xi/A$ whose coefficients are periodic functions of $Y$. If $\xi$ satisfied also $Q=0$ with a polynomial $Q$ of bounded degree, then by periodicity $\xi/A$ would be constant, which contradicts the linear independence. To make this quantitative we use resultants and Łojasiewicz's inequality for a polynomial in the parameters.

## F.1 What is used from [R1] without change

The hypothesis $\omega\notin F_v$ occurs in [R1] in Theorem 1 (and so in Theorem 2), in 3.1 (where $\omega$ is fixed), in the comment at the end of 3.3, in Lemma 13 and part (1) of its proof (and through part (1) in parts (2) and (3)), and in the discussions in 0.2, 0.3, 10 and 11. The statement of Lemma 13 is used only in the last paragraph of 7.6; its constants $r_0$ and $\rho_2$ occur also in (7.1) and in the last line of 7.5. In detail:

* *Sections 1, 2 (Lemmas 1–6).* Statements about fixed matrices and functions; no property of $\omega$ is used.
* *Section 3.* The parameters in 3.1 depend on $\varepsilon$ and on the Diophantine exponent $A$ only. Lemma 7 and 3.2 use no property of $\omega$.
* *Section 4.* Lemma 8 concerns $v$ only. Lemma 9 uses the Diophantine condition and nothing else about $\omega$. Lemma 10 and Proposition A use $\omega$ only through Lemma 9.
* *Section 5 (Lemmas 11, 12, Proposition B) and Section 6 (Proposition C).* The inputs are C, LDT, P at other scales and the fact that $T^j(x,y)=(x+t_j(y),y+j\omega)$ with $t_j(y)$ real for real $y$ and affine in $y$. No arithmetic or other property of $\omega$ is used.
* *7.3, 7.4 and 7.5 up to (7.7).* These steps use Lemmas 3, 5, 8, 10, the Neumann series and the arguments of [R1, Section 6, Steps 1–3] (choice of $\Lambda'$, zeros of $\varphi(\cdot,y)$, the function $R(y)$); nothing about $\omega$ is used beyond the Diophantine condition in Lemma 10. The constants $c_0,m,M_R$ enter only through inequalities; they are satisfied by the choice in Section F.4. The number $\rho_2$ of Lemma 13 in the last line of 7.5 is replaced by $\rho_*$ from Lemma F1.
* *7.6.* The linear algebra is used again, see Steps 1 and 3 in Section F.5. Lemma 13 is replaced by Lemmas F1(ii) and F4. In Regime II (Step 4) the whole of 7.6 is replaced by resultants and Lemma F5.
* *Section 8 (Lemmas 14–16, Proposition E).* It uses the Diophantine condition in (8.5), LDT(D) and P(q).
* *Section 9.* 9.1 uses Propositions A–E as black boxes, Proposition D with $q_{\max}=q_*$. 9.2 uses that $\omega$ is irrational.
* *Section 10.* Proposition G and its proof hold for all $\omega$. We use the finiteness of the set $\mathcal S_v$.

So Propositions A, B, C, E, F and the proofs of Theorems 1 and 2 in Section 9 hold for every Diophantine $\omega$, once Proposition D is known for it.

## F.2 Exceptional points and the expansion at an exceptional point

From now on $v$, the Diophantine number $\omega$ and $\varepsilon$ are fixed. Constants $C,c$ depend on $v,\omega,\varepsilon$ only. The letter $A$ denotes from now on a small size, not the Diophantine exponent, which does not occur any more.

**Lemma F1.** *(i) Let $\mathcal Z$ be the set of all $\zeta\in\mathbb C$, $|\operatorname{Im}\zeta|\le\rho_v$, for which the function $R_{(1,1)}(\zeta,\cdot)$ of 7.1 is constant. $\mathcal Z$ is invariant under $\mathbb Z$, and $\mathcal Z/\mathbb Z$ is finite. So there is $\rho_*\in(0,\rho_v)$ such that all $\zeta\in\mathcal Z$ with $|\operatorname{Im}\zeta|\le\rho_*$ are real.*

*(ii) Let $\eta>0$ and $d_3\in\mathbb N$. There are $r_0\ge1$, $c'>0$, depending on $v,\omega,\eta,d_3$ only, such that the functions of 7.1 (with this $d_3$) satisfy $\max_{0\le r\le r_0}|F^{(r)}_{\chi,c,\zeta,Y_0}(0)|\ge c'$ for all $c$ with $\max|c_{ij}|=1$, all $Y_0\in\mathbb R$ and all $(\chi,\zeta)$ with $|\operatorname{Im}\zeta|\le\rho_*$ for which $\chi\ne(1,1)$ or $\operatorname{dist}(\zeta,\mathcal Z\cap\mathbb R)\ge\eta$.*

*Proof.* (i) $v$ is not constant, so $f_\pm(\zeta,\cdot)\not\equiv0$ and $W(\zeta,\cdot)\not\equiv0$ for every $\zeta$. Therefore $\zeta\in\mathcal Z$ if and only if
$$h_{Y,Y'}(\zeta):=\mathcal N_{(1,1)}(\zeta,Y)W(\zeta,Y')-\mathcal N_{(1,1)}(\zeta,Y')W(\zeta,Y)=0\quad\text{for all }Y,Y'\in\mathbb R .$$
The functions $h_{Y,Y'}$ are 1-periodic and holomorphic in a neighbourhood of the strip $\{|\operatorname{Im}\zeta|\le\rho_v\}$. If $\mathcal Z/\mathbb Z$ were infinite, it would have an accumulation point, all $h_{Y,Y'}$ would vanish identically, and (0.1) would be constant for every $x_*\in\mathbb T$. But if (0.1) is constant for $x_*$, then $2x_*+\omega\in\mathcal S_v$ by (10.1), and $\mathcal S_v$ is finite by the proof of Proposition G. This is a contradiction. (ii) For these $(\chi,\zeta)$ the function $R_\chi(\zeta,\cdot)$ is not constant: for $\chi=(1,1)$ by (i), for $\chi=(1,0),(0,1)$ because $v$ is not constant. With this the parts (3) and (4) of the proof of Lemma 13 apply without change. They do not use the value of $d_3$, and the set of admissible $(\chi,\zeta)$ is compact modulo $\mathbb Z$. $\square$

If $\omega\notin F_v$, then $\mathcal Z\cap\mathbb R=\emptyset$ and (ii) is Lemma 13. The points of $\mathcal Z\cap\mathbb R$ are called *exceptional*; modulo $\mathbb Z$ there are finitely many.

**Notation at an exceptional point.** Let $x_*$ be exceptional, $e_*=v(x_*)$, let $c_*\in\mathbb R$ be the constant value of $R_{(1,1)}(x_*,\cdot)$, let $M_*\ge1$ be the multiplicity of the zero $x_*$ of $v-e_*$ (so $M_*\le M$ by Lemma 8, since $|e_*|\le\|v\|_\infty<e_0$), and $a_*=v^{(M_*)}(x_*)/M_*!\in\mathbb R\setminus\{0\}$. Put
$$\begin{aligned}f(Y)&=v(x_*+Y)-e_*,&\qquad g(Y)&=v(x_*-Y+\omega)-e_*,\\ f_2(Y)&=v(x_*+2Y+\omega)-e_*,&g_2(Y)&=v(x_*-2Y+3\omega)-e_* .\end{aligned}$$
These are real analytic 1-periodic functions, not identically $0$. As $\frac1f+\frac1g=c_*$ outside a discrete set, $f+g=c_*fg$ on $\mathbb R$. Hence the function $u:=c_*g-1$ satisfies
$$u\,(c_*f-1)=1,\qquad g=u f ;\tag{F.1}$$
so $u$ has no zeros, $u^{-1}=c_*f-1$ is analytic, and $f$ and $g$ have the same zeros.

For $\iota=(\iota_+,\iota_-)\in\{0,1\}^2\setminus\{(0,0)\}$ let $f_2^\iota=f_2$ if $\iota_+=1$, $f_2^\iota=1$ if $\iota_+=0$, and $g_2^\iota=g_2$ if $\iota_-=1$, $g_2^\iota=1$ if $\iota_-=0$. ($\iota_\pm=1$ will mean that the second neighbour $k\pm2$ of the resonant site is in the block.) Let
$$\Psi_0=f\,g\,f_2^\iota\,g_2^\iota,\quad\Psi_1=-2f'\,u\,f_2^\iota\,g_2^\iota,\quad\Psi_2=(u+u^{-1})\,f_2^\iota\,g_2^\iota,\quad\Psi_3=\iota_+\,u\,g_2^\iota+\iota_-\,u^{-1}f_2^\iota .\tag{F.2}$$
These are real analytic 1-periodic functions which depend on $x_*$ and $\iota$.

**Lemma F2 (independence).** *$\Psi_0,\Psi_1,\Psi_2,\Psi_3$ are linearly independent over $\mathbb C$.*

*Proof.* *(1) Zeros of $f_2$ and $g_2$.* Let $\mathcal L=\{x\in\mathbb R:v(x)=e_*\}$. This set is invariant under $\mathbb Z$, $\mathcal L/\mathbb Z$ is finite, and $x_*\in\mathcal L$. By (F.1) $f$ and $g$ have the same zeros, i.e. $x_*+Y\in\mathcal L$ iff $x_*-Y+\omega\in\mathcal L$; so $\mathcal L=2x_*+\omega-\mathcal L$. We have $f_2(Y)=0$ iff $2Y\in\mathcal L-x_*-\omega$. Further, $g_2(Y)=0$ iff $x_*-2Y+3\omega\in\mathcal L$, iff $2x_*+\omega-(x_*-2Y+3\omega)=x_*+2Y-2\omega\in\mathcal L$, iff $2Y\in\mathcal L-x_*+2\omega$. If every zero of $f_2$ were a zero of $g_2$, then $\mathcal L\subset\mathcal L+3\omega$, hence $\mathcal L=\mathcal L+3\omega$ because $\mathcal L/\mathbb Z$ is finite, and $\mathcal L\supset x_*+3\omega\mathbb Z$, which is infinite modulo $\mathbb Z$ since $\omega$ is irrational. So there is $Y_1\in\mathbb R$ with $f_2(Y_1)=0\ne g_2(Y_1)$. Moreover $g_2$ has a zero $Y_2\in\mathbb R$.

*(2)* Let $\sum_{i=0}^3\beta_i\Psi_i=0$, $\beta_i\in\mathbb C$. We divide by $u$ and use (F.1):
$$f_2^\iota g_2^\iota\Big(\beta_0f^2-2\beta_1f'+\beta_2\big(1+(c_*f-1)^2\big)\Big)=-\beta_3\Big(\iota_+g_2^\iota+\iota_-(c_*f-1)^2f_2^\iota\Big).\tag{F.3}$$
If $\iota_+=1$, take $Y=Y_1$. The left side is $0$ and the right side is $-\beta_3g_2^\iota(Y_1)$ with $g_2^\iota(Y_1)\ne0$. If $\iota_+=0$, then $\iota_-=1$, $f_2^\iota=1$, and for $Y=Y_2$ the left side is $0$ and the right side is $-\beta_3(c_*f(Y_2)-1)^2$, where $c_*f-1$ has no zeros. So $\beta_3=0$.

*(3)* As $f_2^\iota g_2^\iota\not\equiv0$, now $\beta_0f^2-2\beta_1f'+\beta_2(1+(c_*f-1)^2)=0$ on $\mathbb R$. If $\beta_1\ne0$, then $f'=p(f)$ with a polynomial $p$ of degree $\le2$. $f$ is real and periodic, so $f'(Y_3)=0$ for some $Y_3$, $p(f(Y_3))=0$, and by uniqueness for this differential equation $f\equiv f(Y_3)$, a contradiction. So $\beta_1=0$. As $f$ has infinitely many values, $\beta_0w^2+\beta_2(1+(c_*w-1)^2)$ is the zero polynomial in $w$. At $w=0$ this gives $\beta_2=0$, and then $\beta_0=0$. $\square$

**The expansion.** For $(\xi,\nu,\mu)\in\mathbb C\times\mathbb R\times\mathbb R$ with $|\xi|\le\rho_v$ and $Y\in\mathbb R$ put
$$p_1=v(x_*+\xi+Y)-e_*-\nu,\qquad q_1=v(x_*+\xi-Y+\omega)-e_*-\nu,$$
$p_2=v(x_*+\xi+2Y+\omega)-e_*-\nu$ if $\iota_+=1$ and $p_2=1$ if $\iota_+=0$, $q_2=v(x_*+\xi-2Y+3\omega)-e_*-\nu$ if $\iota_-=1$ and $q_2=1$ if $\iota_-=0$, and
$$W_\iota=(p_1p_2-\iota_+\mu)(q_1q_2-\iota_-\mu),\qquad N_\iota=p_2(q_1q_2-\iota_-\mu)+q_2(p_1p_2-\iota_+\mu).$$
If $W_\iota\ne0$, and $p_2\ne0$, $q_2\ne0$, then
$$\frac{N_\iota}{W_\iota}=\frac1{p_1-\iota_+\mu/p_2}+\frac1{q_1-\iota_-\mu/q_2}=:R_\iota(\xi,\nu,\mu;Y).\tag{F.4}$$

**Lemma F3.** *$W_\iota(0,0,0;Y)=\Psi_0(Y)$. For $A\in[0,1]$ and $\theta=(\theta_1,\theta_2,\theta_3)\in\mathbb C\times\mathbb R\times\mathbb R$ with $A|\theta_1|\le\rho_v$ we have*
$$N_\iota(A\theta;Y)-c_*W_\iota(A\theta;Y)=A\,P_\iota(A,\theta,Y),\qquad P_\iota(0,\theta,Y)=\theta_1\Psi_1(Y)+\theta_2\Psi_2(Y)+\theta_3\Psi_3(Y),\tag{F.5}$$
*with a function $P_\iota$ which is real analytic in all real variables $A,\operatorname{Re}\theta_1,\operatorname{Im}\theta_1,\theta_2,\theta_3,Y$ and 1-periodic in $Y$.*

*Proof.* At $(\xi,\nu,\mu)=(0,0,0)$ we have $p_1=f$, $q_1=g$, $p_2=f_2^\iota$, $q_2=g_2^\iota$. So $W_\iota=\Psi_0$ and $N_\iota=(f+g)f_2^\iota g_2^\iota=c_*\Psi_0$. Hence $S_\iota:=N_\iota-c_*W_\iota$ vanishes at $(0,0,0;Y)$ for all $Y$, and (F.5) holds with $P_\iota(A,\theta,Y)=\int_0^1\sum_i\theta_i\,(\partial_iS_\iota)(tA\theta;Y)\,dt$, where $\partial_1,\partial_2,\partial_3$ are the derivatives with respect to $\xi,\nu,\mu$ ($S_\iota$ is holomorphic in $\xi$). It remains to compute $\partial_iS_\iota(0,0,0;Y)$. If $\Psi_0(Y)\ne0$, then $S_\iota=W_\iota(R_\iota-c_*)$ near $(0,0,0;Y)$ and $R_\iota(0,0,0;Y)=c_*$, so $\partial_iS_\iota=\Psi_0\,\partial_iR_\iota$ there. Differentiating $\frac1f+\frac1g=c_*$ we get $\frac{f'}{f^2}+\frac{g'}{g^2}=0$, and $g'(Y)=-v'(x_*-Y+\omega)$. So at $(0,0,0;Y)$
$$\partial_\xi R_\iota=-\frac{f'}{f^2}+\frac{g'}{g^2}=-\frac{2f'}{f^2},\qquad\partial_\nu R_\iota=\frac1{f^2}+\frac1{g^2},\qquad\partial_\mu R_\iota=\frac{\iota_+}{f^2f_2}+\frac{\iota_-}{g^2g_2}.$$
Multiplying by $\Psi_0=fgf_2^\iota g_2^\iota$ and using $g/f=u$ we obtain $\Psi_1,\Psi_2,\Psi_3$. By continuity this holds for all $Y$. $\square$

## F.3 Two quantitative lemmas

There are finitely many exceptional points modulo $\mathbb Z$ and three possible $\iota$. The functions of Section F.2 do not change if $x_*$ is replaced by $x_*+n$, $n\in\mathbb Z$. So in the following lemmas it suffices to consider one $x_*$ and one $\iota$, and to take the worst constants at the end.

**Lemma F4 (for Regime I).** *There is $\eta_2\in(0,1]$, $2\eta_2\le\rho_v$, depending on $v,\omega$ only, such that for every $d_3\in\mathbb N$ there are $r_1\ge1$, $c''>0$, depending on $v,\omega,d_3$ only, with the following property. For all exceptional $x_*$, all $\iota\ne(0,0)$, all $A\in[0,\eta_2]$, all $\theta\in\Theta:=\{\theta\in\mathbb C\times\mathbb R\times\mathbb R:\frac14\le\max_i|\theta_i|\le2\}$, all $Y_0\in\mathbb R$ and all $c=(c_{ij})_{0\le i,j\le d_3}$ with $\max|c_{ij}|=1$ the function*
$$F(Y')=\sum_{i,j=0}^{d_3}c_{ij}\,Y'^{\,i}\,P_\iota(A,\theta,Y_0+Y')^j\,W_\iota(A\theta;Y_0+Y')^{d_3-j}$$
*satisfies $\max_{0\le r\le r_1}|F^{(r)}(0)|\ge c''$.*

*Proof.* Let $\mathcal C$ be the set of all $(A,\theta)\in[0,\min(1,\frac{\rho_v}2)]\times\Theta$ with
$$P_\iota(A,\theta,Y)\,W_\iota(A\theta;Y')=P_\iota(A,\theta,Y')\,W_\iota(A\theta;Y)\qquad\text{for all }Y,Y'\in\mathbb R .$$
$\mathcal C$ is compact. It contains no point with $A=0$: otherwise choose $Y'$ with $\Psi_0(Y')\ne0$; by Lemma F3 $\theta_1\Psi_1+\theta_2\Psi_2+\theta_3\Psi_3$ is a multiple of $\Psi_0$, and $\theta=0$ by Lemma F2. So there is $\eta_2\in(0,\min(1,\frac{\rho_v}2)]$ such that $A>\eta_2$ on $\mathcal C$. For $A\le\eta_2$, $\theta\in\Theta$ we have $W_\iota(A\theta;\cdot)\not\equiv0$, and the periodic function $w=P_\iota(A,\theta,\cdot)/W_\iota(A\theta;\cdot)$ is not constant, since otherwise $(A,\theta)\in\mathcal C$. Now $F\not\equiv0$ follows as in part (3) of the proof of Lemma 13: if $F\equiv0$, then $\sum_i\big(\sum_jc_{ij}w(Y)^j\big)(Y+p-Y_0)^i=0$ for all $p\in\mathbb Z$ and all real $Y$ outside a discrete set, so $\sum_jc_{ij}w(Y)^j=0$ for all $i$, $w$ has only finitely many values and is constant. The derivatives $F^{(r)}(0)$ depend continuously on $(c,A,\theta,Y_0)$ and are 1-periodic in $Y_0$. As $F$ is analytic and not $\equiv0$, for each parameter one of them is not $0$, and the claim follows by compactness of the parameter set. $\square$

**Resultants.** Let $n_1,n_2\ge1$ and let $Q=\sum_{j\le n_1}Q_j\xi^j$ and $\mathfrak E=\sum_{j\le n_2}E_j\xi^j$ be polynomials in $\xi$; the leading coefficients may be $0$. $\operatorname{Res}_{n_1,n_2}(Q,\mathfrak E)$ denotes the determinant of the Sylvester matrix of size $n_1+n_2$ for the *formal* degrees $n_1,n_2$. It is a polynomial with integer coefficients in the $Q_j$ and $E_j$, homogeneous of degree $n_2$ in $(Q_j)$ and of degree $n_1$ in $(E_j)$. We use two facts.

* (R1) $\operatorname{Res}_{n_1,n_2}(Q,\mathfrak E)=U\,Q+V\,\mathfrak E$, where $U,V$ are polynomials in $\xi$ of degree $<n_2$, $<n_1$ whose coefficients are polynomials with integer coefficients in the $Q_j,E_j$. (Multiply the matrix by the column $(\xi^{n_1+n_2-1},\dots,\xi,1)^{\mathsf T}$ and then by the last row of the adjugate.)
* (R2) If $E_{n_2}\ne0$ and $\xi_1,\dots,\xi_{n_2}$ are the zeros of $\mathfrak E$, then $\operatorname{Res}_{n_1,n_2}(Q,\mathfrak E)=\pm E_{n_2}^{n_1}\prod_iQ(\xi_i)$. This holds also if $Q_{n_1}=0$, because both sides are polynomials in the $Q_j$.

**Three families.** Let $x_*$ be exceptional. For $\gamma=(\gamma_{ij})_{i,j\ge0,\,i+j\le d}$, $\gamma_{ij}\in\mathbb C$, let $Q_\gamma(Y,\xi)=\sum\gamma_{ij}Y^i\xi^j$; we consider it as a polynomial in $\xi$ of formal degree $d$. The letter $\pi$ denotes in this section and in Step 4 below a vector of real parameters. Let
$$\begin{aligned}
\mathfrak E^1_\pi(\xi,Y)&=\Psi_0(Y)\,(\tau\xi^{M_*}+t)-s\,\xi\,\Psi_1(Y)-\alpha\Psi_2(Y)-\beta\Psi_3(Y),&\pi&=(\tau,t,s,\alpha,\beta)\in\mathbb R^5,\\
\mathfrak E^2_\pi(\xi,Y)&=\Psi_0(Y)\,t-s\,\xi\,\Psi_1(Y)-\alpha\Psi_2(Y)-\beta\Psi_3(Y),&\pi&=(t,s,\alpha,\beta)\in\mathbb R^4,\\
\mathfrak E^3_\pi(\xi,Y)&=\Psi_0(Y)\,\tau\xi^{M_*-1}-s\,\Psi_1(Y),&\pi&=(\tau,s)\in\mathbb R^2,\end{aligned}$$
of formal degrees $n=M_*$, $1$, $M_*-1$ in $\xi$; the first and the third family are considered only if $M_*\ge2$. With $|\cdot|$ for the maximum norm of $\gamma$ and $\pi$ let
$$\begin{gathered}\varrho_1(\gamma,\pi)=\min\big(|\gamma|,|\tau|,|s|,\max(|t|,|\alpha|,|\beta|)\big),\qquad\varrho_2(\gamma,\pi)=\min\big(|\gamma|,|s|,\max(|t|,|\alpha|,|\beta|)\big),\\ \varrho_3(\gamma,\pi)=\min(|\gamma|,|\tau|,|s|),\qquad\quad F^l_{\gamma,\pi}(Y)=\operatorname{Res}_{d,n}\big(Q_\gamma(Y,\cdot),\mathfrak E^l_\pi(\cdot,Y)\big)\quad(l=1,2,3).\end{gathered}$$

**Lemma F5 (for Regime II).** *There are $L\ge1$, $r_2\in\mathbb N$, $\eta_4\in(0,1]$, $C_2\ge1$, depending on $v,\omega,d$ only, such that for all exceptional $x_*$, all $\iota\neq(0,0)$, $l\in\{1,2,3\}$, all $(\gamma,\pi)$ with $|\gamma|\le1$, $|\pi|\le1$, $\varrho_l(\gamma,\pi)>0$, all $Y_0\in[0,1]$ and all $\delta>0$*
$$\big|\{Y\in\mathbb R:|Y-Y_0|\le\eta_4,\ |F^l_{\gamma,\pi}(Y)|\le\delta\}\big|\le C_2\big(\delta\,\varrho_l(\gamma,\pi)^{-L}\big)^{1/r_2}.$$
*Moreover $|\{Y\in\mathbb R:|Y-Y_0|\le\eta_4,\ |\Psi_1(Y)|\le\delta\}|\le C_2\delta^{1/r_2}$.*

*Proof.* *(1) If $\varrho_l(\gamma,\pi)>0$, then $F^l_{\gamma,\pi}\not\equiv0$.* Suppose $F^l_{\gamma,\pi}\equiv0$. The coefficient of $\xi^n$ in $\mathfrak E^l_\pi$ is $\tau\Psi_0$, $-s\Psi_1$, $\tau\Psi_0$ for $l=1,2,3$. (For $l=1$ this uses $M_*\ge2$.) As $\varrho_l>0$, it is not $0$ for $Y$ outside a discrete set $\mathcal Y\subset\mathbb R$, $\mathcal Y+\mathbb Z=\mathcal Y$. Let $Y\in\mathbb R\setminus\mathcal Y$. For every $p\in\mathbb Z$ (R2) gives a zero $\xi^{(p)}$ of $\mathfrak E^l_\pi(\cdot,Y+p)=\mathfrak E^l_\pi(\cdot,Y)$ with $Q_\gamma(Y+p,\xi^{(p)})=0$. The polynomial $\mathfrak E^l_\pi(\cdot,Y)$ has at most $n$ zeros. So one zero $\xi$ is equal to $\xi^{(p)}$ for infinitely many $p$; then the polynomial $Q_\gamma(\cdot,\xi)$ has infinitely many zeros and is $0$. Now $\gamma\ne0$, so for some $i$ the polynomial $\sum_j\gamma_{ij}\xi^j$ is not $0$, and there are at most $d$ numbers $w\in\mathbb C$ with $Q_\gamma(\cdot,w)=0$. Hence $\mathbb R\setminus\mathcal Y$ is the union of the at most $d$ sets $\{Y\in\mathbb R\setminus\mathcal Y:\mathfrak E^l_\pi(w,Y)=0\}$. One of them has infinitely many elements in $[0,1]$, and by analyticity $\mathfrak E^l_\pi(w,\cdot)\equiv0$ for this $w$. This is a linear relation between $\Psi_0,\dots,\Psi_3$, and by Lemma F2 all its coefficients vanish:

* $l=1$: $\tau w^{M_*}+t=0$, $sw=0$, $\alpha=\beta=0$. As $s\ne0$, we get $w=0$ and $t=0$. This contradicts $\max(|t|,|\alpha|,|\beta|)>0$.
* $l=2$: $t=\alpha=\beta=0$, the same contradiction.
* $l=3$: $s=0$, a contradiction.

*(2) A finite dimensional space.* The coefficients of $Q_\gamma(Y,\cdot)$ are polynomials in $Y$ of degree $\le d$, those of $\mathfrak E^l_\pi(\cdot,Y)$ are linear combinations of $\Psi_0,\dots,\Psi_3$. So all functions $F^l_{\gamma,\pi}$ and the function $\Psi_1$ belong to the finite dimensional space $\mathcal V$ which is spanned by $\Psi_1$ and by the functions $Y^i\Psi_0^{j_0}\Psi_1^{j_1}\Psi_2^{j_2}\Psi_3^{j_3}$ with $i\le dM_*$, $j_0+j_1+j_2+j_3=d$. The elements of $\mathcal V$ are real analytic (complex valued) on $\mathbb R$, so $\|F\|:=(\int_{-1}^2|F|^2dY)^{1/2}$ is a norm on $\mathcal V$. By compactness of $\{F\in\mathcal V:\|F\|=1\}\times[0,1]$ and analyticity there are $r_2\ge1$ and $c>0$ with
$$\max_{0\le r\le r_2}|F^{(r)}(Y_0)|\ge c\|F\|\qquad(F\in\mathcal V,\ Y_0\in[0,1]),$$
and the derivatives of $F$ up to the order $r_2+1$ are $\le C\|F\|$ on $[-1,2]$. Lemma 6, applied to $F(Y_0+\cdot)/\|F\|$, gives $\eta_4\in(0,1]$ and $C$ with
$$|\{|Y-Y_0|\le\eta_4:|F(Y)|\le\delta\}|\le C(\delta/\|F\|)^{1/r_2}\qquad(0\ne F\in\mathcal V,\ Y_0\in[0,1],\ \delta>0).$$
For $F=\Psi_1$ (which is not $0$ by Lemma F2) this is the last claim.

*(3) The dependence on the parameters.* The coefficients of $F^l_{\gamma,\pi}$ with respect to the functions above are polynomials in $(\gamma,\pi)$. So $\mathsf S(\gamma,\pi):=\|F^l_{\gamma,\pi}\|^2$ is a polynomial in $\operatorname{Re}\gamma,\operatorname{Im}\gamma,\pi$. On the compact set $\{|\gamma|\le1,|\pi|\le1\}$ its zeros are zeros of the continuous semialgebraic function $\varrho_l$, by (1). Łojasiewicz's inequality gives $\mathsf S\ge c\,\varrho_l^{2L}$ on this set with some $L\ge1$, $c>0$. So $\|F^l_{\gamma,\pi}\|\ge c\,\varrho_l(\gamma,\pi)^L$. $\square$

*Remark.* For $l=2,3$ and $|\gamma|=1$, the only case that is used below, the exponent $L=d$ can also be obtained by scaling and compactness. Also for the first family a direct argument with an explicit $L$ can replace Łojasiewicz's inequality (`AUDIT-RESULT-1F.md`, Section 8). Here the inequality is used in the following form: *if $f_1,f_2:K\to\mathbb R$ are subanalytic functions with compact graphs and $f_1^{-1}(0)\subset f_2^{-1}(0)$, then $|f_1|\ge c|f_2|^r$ on $K$ with some $c,r>0$*; see E. Bierstone, P. D. Milman, *Semianalytic and subanalytic sets*, Publ. Math. IHES 67 (1988), 5–42, Theorem 6.4. Here $f_1=\mathsf S$, $f_2=\varrho_l$; as $\varrho_l\le1$, $r$ may be increased. The functions $\varrho_l$ do not describe the zero set of $\mathsf S$ exactly (the zero set may be smaller than $\{\varrho_l=0\}$), but this is not needed. The coefficients of $Q_\gamma$ at the highest powers of $\xi$ may be small or $0$, and the leading coefficient of $\mathfrak E^l_\pi(\cdot,Y)$ may vanish at single points $Y$; nothing is divided by them. If $\tau\to0$ in the first family, a zero of $\mathfrak E^1_\pi$ tends to infinity; this is the reason for the factor $|\tau|$ in $\varrho_1$ and for the second family.

## F.4 Choice of the constants

$M$ is the number of Lemma 8 and $d=4d_1^2$, as in [R1]. The constants are chosen in the following order. All of them depend on $v,\omega,\varepsilon$ only.

1. *Neighbourhoods.* Let $\rho_*$ be as in Lemma F1 and $\eta_2$ as in Lemma F4. For an exceptional point $x_*$ let $v_*(\xi)=v(x_*+\xi)-e_*$. Choose $\rho_3\in(0,\frac12\rho_v]$ such that for all exceptional points $v_*$ has no zero in $0<|\xi|\le\rho_3$, and let $\kappa_3>0$ be the minimum of $|v_*|$ on the circles $|\xi|=\rho_3$. Let $\eta_3\in(0,\frac14]$ be so small that $4C_v\eta_3\le\eta_2$, $4\eta_3\le\rho_3$ and $4C_v\eta_3\le\kappa_3$.
2. *Exponents for Regime II.* Let $L,r_2,\eta_4$ be as in Lemma F5, and
$$c_{12}=\frac1{2M},\qquad c_{11}=\frac{c_{12}}{4L},\qquad c_{10}=\frac{c_{11}}{4L},\qquad c_9=\frac{c_{10}}{4L}.$$
3. *Degrees.* $J=\lceil10M/c_9\rceil$, $d_3=d(J+1)$, $m=4d_3+3$, $M_R=2M^2m$. (In [R1] $J=3M$ and $m=2d_3+3$.)
4. *Orders of vanishing.* Let $r_0$ be as in Lemma F1(ii) for $\eta=\eta_3$ and this $d_3$, and $r_1$ as in Lemma F4 for this $d_3$.
5. *$c_0$ and $c_2$.* Let $c_0>0$ be so small that
$$\begin{gathered}5Mc_0\le\tfrac14,\quad c_0\le\tfrac1{16M},\quad c_2:=20M^2c_0\le\min\Big(\tfrac12,\tfrac1{8M},\tfrac{c_9}{100Md_3}\Big),\\ 8Mc_0<\tfrac1{8Mr_0},\qquad10Mc_0\le\tfrac{c_9}{8Mr_1},\qquad10Mc_0\le\tfrac{c_9}{4r_2}.\end{gathered}\tag{F.6}$$
6. $q_D$ is large depending on these constants, and $\lambda$ is large depending on them and on $q_{\max}$.

So $c_0<c_2<c_9<c_{10}<c_{11}<c_{12}$, each constant being small compared with the next one in the sense of (F.6) and item 2; and (F.6) contains (7.1) for the present $d_3$ and $r_0$. The meaning is: $\lambda^{-c_{12}}$ is the error in the relation of Regime II, $\lambda^{c_9}$ is the border between the two regimes, and $\lambda^{-c_{11}},\lambda^{-c_{10}},\lambda^{-c_9}$ are thresholds for the parameters in Regime II.

## F.5 Proof of Proposition DF

Let $q\in[q_D,q_{\max}]$, $b=b(q)$, and suppose that $(z_0,\mathcal E,Q)$, $z_0=(x_0,y_0)$, is a $q$-datum at the energy $\lambda e$, $|e|\le e_0$. We derive a contradiction if $q_D$ and $\lambda$ are large. As in Section 7 "$\lambda$ large" means: larger than a constant that depends on $v,\omega,\varepsilon$ and $q_{\max}$. The constants $C,c$ do not depend on $q_{\max}$.

### Step 0: the first three steps of [R1, Section 7]

7.3, 7.4 and 7.5 apply literally, with the constants of Section F.4. Their result is the following. There are an interval $\Lambda'\subset[0,b-1]$ with $|\Lambda'|\ge\sqrt b\ge4$, a site $k\in\Lambda'$, a zero $\zeta$ of $v-e$ with $|\operatorname{Im}\zeta|\le\rho_*$, and a compact set $\mathcal D\subset\mathbb C\times\mathbb R$ of *data points* $(x,y)$ such that for all $(x,y)\in\mathcal D$, with $X:=x_k(x,y)$ and $Y:=y+k\omega\in\mathbb R$,
$$|x-x_0|\le r_x\le\lambda^{-3c_0},\quad|y-y_0|\le r_y=b^{-1}\lambda^{-5Mc_0},\quad|Q(y,x)|\le\lambda^{-m},\quad|X-\zeta|\le\lambda^{-1/M},\tag{F.7}$$
$$|v(x_l)-e|\ge\lambda^{-c_2}\quad\text{for all }l\in[0,b-1],\ l\ne k,\tag{F.8}$$
$$\lambda(v(X)-e)=\sum_\pm\chi_\pm\,G_{\Lambda'\setminus\{k\}}(x,y)(k\pm1,k\pm1),\tag{F.9}$$
and (7.6) hold, where $\chi_\pm=1$ if $k\pm1\in\Lambda'$, $\chi_\pm=0$ otherwise, $\chi\ne(0,0)$; and the projection $\mathcal E_2=\{y:\exists x,\ (x,y)\in\mathcal D\}$ satisfies $|\mathcal E_2|\ge\lambda^{-8Mc_0}$. Indeed, $\mathcal D$ is the set of all $(x,y)$ with $y\in I_0\setminus\mathcal X$ which satisfy (F.7), $\varphi(x,y)=0$ and $|v(X)-e|\le3/\lambda$ for the fixed $k$ and $\zeta$, see (7.7); it is compact, because $\mathcal X$ is relatively open in $I_0$ and $\varphi$ is continuous. Moreover $|X-x_k(z_0)|\le r_x+br_y\le2\lambda^{-3c_0}$ on $\mathcal D$.

*Selections.* If a compact set of data points is a union of $p$ closed subsets, then the projection to the $y$-axis of one of them is a compact set whose measure is at least $\frac1p$ times the measure of the whole projection. All choices below (site, root, dyadic class) are made in this way. For a given $y$ there may be several $x$ with $(x,y)\in\mathcal D$; it is never necessary to choose $x$ as a measurable function of $y$.

### Step 1: the regular case

Suppose that $\chi\ne(1,1)$ or $\operatorname{dist}(\zeta,\mathcal Z\cap\mathbb R)\ge\eta_3$. Then 7.6 applies with the present $J,d_3,m$: we have $|X-\zeta|\le\lambda^{-1/M}$ and $J\ge3M$, so the Taylor remainder is $\le C\lambda^2\lambda^{-(J+1)/M}\le C\lambda^{-1}$; the dimension count uses only $d_3=d(J+1)$; the left side of the polynomial identity at the data points is $\le C\lambda^{2d_3+1-m}\le\lambda^{-1}$; and the inequalities of (7.1) are contained in (F.6). In the last paragraph of 7.6 we use Lemma F1(ii) with $\eta=\eta_3$ instead of Lemma 13. This gives a contradiction. If $\omega\notin F_v$, only this case occurs.

From now on
$$\chi=(1,1),\qquad|\zeta-x_*|<\eta_3\quad\text{for an exceptional point }x_*\in\mathbb R .\tag{F.10}$$

### Step 2: perturbation theory of fourth order, normalisation

The sites $k-1,k,k+1$ belong to $\Lambda'$ and $|\Lambda'|\ge4$. So at least one of $k+2,k-2$ belongs to $\Lambda'$. Let $\iota_\pm=1$ if $k\pm2\in\Lambda'$ and $\iota_\pm=0$ otherwise; $\iota\ne(0,0)$. For $(x,y)\in\mathcal D$ put
$$\xi=X-x_*,\qquad\nu=e-e_*,\qquad\mu=\lambda^{-2}.$$
$\nu$ and $\mu$ do not depend on $(x,y)$. By (F.7), (F.10) $|\xi|\le2\eta_3$, and $|\nu|=|v(\zeta)-v(x_*)|\le C_v\eta_3$. We have
$$x_{k+1}=X+Y,\quad x_{k-1}=X-Y+\omega,\quad x_{k+2}=X+2Y+\omega,\quad x_{k-2}=X-2Y+3\omega .$$
So the numbers $p_1,q_1$, and $p_2$ if $\iota_+=1$, $q_2$ if $\iota_-=1$, of Section F.2 at $(\xi,\nu,\mu;Y)$ are the numbers $v(x_l)-e$ for $l=k+1,k-1,k+2,k-2$, and they have modulus $\ge\lambda^{-c_2}$ by (F.8).

*Claim. For all $(x,y)\in\mathcal D$*
$$\lambda^2(v(X)-e)=R_\iota(\xi,\nu,\mu;Y)+O(\lambda^{-4+5c_2}),\qquad|W_\iota(\xi,\nu,\mu;Y)|\ge\tfrac14\lambda^{-4c_2}.\tag{F.11}$$
As $|p_1p_2|,|q_1q_2|\ge\lambda^{-2c_2}$ and $\mu=\lambda^{-2}\le\frac12\lambda^{-2c_2}$, the second inequality is clear. Let $\Lambda_+=\{l\in\Lambda':l>k\}$. This is the component of $\Lambda'\setminus\{k\}$ that contains $k+1$. If $\iota_+=1$, then by the Schur complement with respect to the site $k+1$ (Lemma 3 for $\Lambda_+$, $V=\{k+1\}$) and by the Neumann series, as in 7.5,
$$G_{\Lambda'\setminus\{k\}}(k+1,k+1)^{-1}=\lambda p_1-G_{\Lambda_+\setminus\{k+1\}}(k+2,k+2)=\lambda p_1-\frac1{\lambda p_2}+O(\lambda^{-3+3c_2})=\lambda\Big(p_1-\frac\mu{p_2}+O(\lambda^{-4+3c_2})\Big).$$
Since $|p_1-\mu/p_2|\ge\lambda^{-c_2}-\lambda^{-2+c_2}\ge\frac12\lambda^{-c_2}$, this gives $\lambda G_{\Lambda'\setminus\{k\}}(k+1,k+1)=(p_1-\mu/p_2)^{-1}+O(\lambda^{-4+5c_2})$. If $\iota_+=0$, then $\Lambda_+=\{k+1\}$ and $\lambda G_{\Lambda'\setminus\{k\}}(k+1,k+1)=1/p_1$. The same holds for $k-1$, and (F.9) and (F.4) give the claim.

*Dyadic classes.* Let $i_1$ be the smallest integer with $2^{i_1}\mu\ge2\eta_3$; then $i_1+1\le4\log\lambda$. $\mathcal D$ is the union of the closed sets $\mathcal D_0=\{|\xi|\le\mu\}$ and $\mathcal D_i=\{2^{i-1}\mu\le|\xi|\le2^i\mu\}$, $1\le i\le i_1$. We **fix** $i$ such that the projection $\mathcal E_3$ of $\mathcal D_i$ satisfies
$$|\mathcal E_3|\ge\frac{|\mathcal E_2|}{4\log\lambda}\ge\lambda^{-9Mc_0},\tag{F.12}$$
and put $A'=2^i\mu$, $A=\max(A',|\nu|)$. These numbers do not depend on $(x,y)\in\mathcal D_i$. We have $A\ge A'\ge\mu=\lambda^{-2}$, and $A\le\max(4\eta_3,C_v\eta_3)\le\eta_2$ (as $A'<4\eta_3$; $\lambda$ is large). For $(x,y)\in\mathcal D_i$ let
$$\theta=(\xi,\nu,\mu)/A .$$
Then $\frac12\le\max_j|\theta_j|\le1$: this is clear if $A=|\nu|$ or $i=0$, and if $A=A'$, $i\ge1$, then $|\xi|\ge A/2$. Since $v(X)-e=v_*(\xi)-\nu$, (F.11), (F.4) and (F.5) give, after division by $A\ge\lambda^{-2}$,
$$\frac{\lambda^2(v_*(\xi)-\nu)-c_*}A=\frac{P_\iota(A,\theta,Y)}{W_\iota(A\theta;Y)}+O(\lambda^{-2+5c_2})\qquad((x,y)\in\mathcal D_i).\tag{F.13}$$
$P_\iota$ is bounded, so both sides have modulus $\le C\lambda^{4c_2}$.

We are in *Regime I* if $A^{M_*-1}\ge\mu\lambda^{c_9}$, and in *Regime II* if $A^{M_*-1}<\mu\lambda^{c_9}$. The regime is the same for all $(x,y)\in\mathcal D_i$. If $M_*=1$, i.e. if $x_*$ is not a critical point of $v$, we are in Regime I.

### Step 3: Regime I

*$X$ is almost constant.* Multiplying (F.13) by $\mu A$ and using $\lambda^2\mu=1$ we get
$$|v_*(\xi)-\nu-\mu c_*|\le C\mu A\lambda^{4c_2}\qquad((x,y)\in\mathcal D_i).$$
By item 1 of Section F.4 and since $\lambda$ is large, $|\nu+\mu c_*|\le\frac12\kappa_3$. By Rouché's theorem $v_*-\nu-\mu c_*$ has exactly $M_*$ zeros $\xi_1,\dots,\xi_{M_*}$ (with multiplicity) in $|\xi|<\rho_3$. They do not depend on $(x,y)$. The quotient of $v_*-\nu-\mu c_*$ and $\prod_j(\xi-\xi_j)$ has no zeros in $|\xi|\le\rho_3$, and on the boundary its modulus is $\ge\frac12\kappa_3(2\rho_3)^{-M_*}$. So by the minimum principle
$$|v_*(\xi)-\nu-\mu c_*|\ge c\prod_{j=1}^{M_*}|\xi-\xi_j|\qquad(|\xi|\le\rho_3).$$
In Regime I $\mu\le\lambda^{-c_9}A^{M_*-1}$. Hence for every $(x,y)\in\mathcal D_i$ there is $j$ with
$$|\xi-\xi_j|\le\big(C\lambda^{4c_2-c_9}A^{M_*}\big)^{1/M_*}\le A\,\lambda^{-c_9/(2M)},$$
because $4c_2\le\frac{c_9}{25}$ and $M_*\le M$. We **fix** $j$ such that the compact set $\mathcal D^{\rm I}$ of all $(x,y)\in\mathcal D_i$ with this inequality has a projection $\mathcal E_4$ with
$$|\mathcal E_4|\ge\tfrac1M|\mathcal E_3|\ge\lambda^{-10Mc_0},\tag{F.14}$$
and put $\bar\xi=\xi_j$, $\bar X=x_*+\bar\xi$, $\bar\theta=(\bar\xi,\nu,\mu)/A$. On $\mathcal D^{\rm I}$ we have $|\theta-\bar\theta|\le\lambda^{-c_9/(2M)}$; so $\bar\theta\in\Theta$. Moreover $v(\bar X)=e_*+\nu+\mu c_*=e+\mu c_*$.

*The relation.* For $(x,y)\in\mathcal D^{\rm I}$ we have $|W_\iota(A\theta;Y)-W_\iota(A\bar\theta;Y)|\le C\lambda^{-c_9/(2M)}\le\frac18\lambda^{-4c_2}$, so $|W_\iota(A\bar\theta;Y)|\ge\frac18\lambda^{-4c_2}$ by (F.11). Let
$$\hat r(Y)=\frac{P_\iota(A,\bar\theta,Y)}{W_\iota(A\bar\theta;Y)} .$$
As $P_\iota$ is bounded and Lipschitz continuous in $\theta$, replacing $\theta$ by $\bar\theta$ on the right side of (F.13) costs $O(\lambda^{8c_2-c_9/(2M)})$; the error $O(\lambda^{-2+5c_2})$ in (F.13) is not larger, since $\frac{c_9}{2M}<1$. The left side of (F.13) is $\lambda^2(v(X)-v(\bar X))/A$, because $v(X)-v(\bar X)=v_*(\xi)-\nu-\mu c_*$. So
$$\Big|\frac{\lambda^2(v(X)-v(\bar X))}A-\hat r(Y)\Big|\le C\lambda^{8c_2-c_9/(2M)},\qquad|\hat r(Y)|\le C\lambda^{4c_2}\qquad((x,y)\in\mathcal D^{\rm I}).\tag{F.15}$$

*Elimination.* We repeat 7.6. Write $X=\bar X+X'$, $Y=Y_0+Y'$ with $Y_0=y_0+k\omega$; so $|X'|=|\xi-\bar\xi|\le\lambda^{-c_9/(2M)}$ and $|Y'|\le r_y$. Let $\mathcal T(X')$ be the Taylor polynomial of degree $J$ at $X'=0$ of $\lambda^2(v(\bar X+X')-v(\bar X))/A$. As $A\ge\lambda^{-2}$, its coefficients are $\le C\lambda^4$ and the remainder is $\le C\lambda^{4-(J+1)c_9/(2M)}\le C\lambda^{-1}$, by the choice of $J$. Let $\hat Q(Y',X')$ be the polynomial $Q(y,x)$ in the variables $(Y',X')$, divided by the maximal modulus of its coefficients. As in 7.6 this maximum is $\ge\lambda^{-1}$ (now $s=\bar X-x_k(z_0)$, $|s|\le1$), so $|\hat Q(Y',X')|\le\lambda^{1-m}$ for $(x,y)\in\mathcal D^{\rm I}$. The linear algebra in 7.6 uses only $\deg\mathcal T\le J$ and $d_3=d(J+1)$. It gives $c_{ij}\in\mathbb C$, $\max|c_{ij}|=1$, and a polynomial $G$ of degree $\le d_3(J+1)$ with
$$\sum_{i,j=0}^{d_3}c_{ij}Y'^i\mathcal T(X')^j=\hat Q(Y',X')\,G(Y',X').$$
The coefficients of the left side, and so those of $G$, are $\le C\lambda^{4d_3}$. Hence for $(x,y)\in\mathcal D^{\rm I}$ both sides are $\le C\lambda^{4d_3+1-m}=C\lambda^{-2}$. By (F.15) and the bound $C\lambda^{-1}$ for the remainder $|\mathcal T(X')-\hat r(Y)|\le C\lambda^{8c_2-c_9/(2M)}$ (again because $\frac{c_9}{2M}<1$), and both numbers are $\le C\lambda^{4c_2}$. So we may replace $\mathcal T(X')$ by $\hat r(Y)$:
$$\Big|\sum_{i,j}c_{ij}Y'^i\,\hat r(Y_0+Y')^j\Big|\le C\lambda^{-2}+C\lambda^{4c_2d_3+8c_2-c_9/(2M)}\le C\lambda^{-c_9/(4M)}\qquad(y_0+Y'\in\mathcal E_4),$$
since $(4d_3+8)c_2\le12d_3c_2\le\frac{c_9}{4M}$. Multiplying by the bounded function $W_\iota(A\bar\theta;Y_0+Y')^{d_3}$ we see that the function $F$ of Lemma F4, with the parameters $A,\bar\theta,Y_0,(c_{ij})$, satisfies $|F(Y')|\le C\lambda^{-c_9/(4M)}$ for $Y'\in\mathcal E_4-y_0\subset[-r_y,r_y]$. By Lemma F4 and Lemma 6 (the derivatives of $F$ up to the order $r_1+1$ are bounded by a constant and $r_y$ is small for large $\lambda$) $|\mathcal E_4|\le C\lambda^{-c_9/(4Mr_1)}$. By (F.14) and (F.6) $|\mathcal E_4|\ge\lambda^{-10Mc_0}\ge\lambda^{-c_9/(8Mr_1)}$. This is a contradiction for large $\lambda$.

### Step 4: Regime II

Now $M_*\ge2$ and $A^{M_*-1}<\lambda^{-2+c_9}$. As $\frac{2-c_9}{M_*-1}\ge\frac1{M-1}$, we have
$$\lambda^{-2}\le A\le\lambda^{-1/M}.\tag{F.16}$$

*The relation.* Let $\hat\xi=\xi/A$, $\hat\nu=\nu/A$, $\hat\mu=\mu/A$, i.e. $\theta=(\hat\xi,\hat\nu,\hat\mu)$, and
$$\tau=\lambda^2a_*A^{M_*-1},\qquad t_0=-\frac{\lambda^2\nu+c_*}A .$$
$\tau,t_0,\hat\nu,\hat\mu$ are real numbers which do not depend on $(x,y)\in\mathcal D_i$, and $|\tau|\le|a_*|\lambda^{c_9}$. Let $\ell$ be the left side of (F.13). Since $v_*(\xi)=a_*\xi^{M_*}(1+O(|\xi|))$ and $|\xi|\le A$, we have $\ell=\tau\hat\xi^{M_*}+t_0+O(A\lambda^{c_9})$. By (F.13) $|\ell|\le C\lambda^{4c_2}$, and so
$$|t_0|\le C\lambda^{4c_2}+C\lambda^{c_9}\le\lambda^{2c_9}.\tag{F.17}$$
By Lemma F3 $W_\iota(A\theta;Y)=\Psi_0(Y)+O(A)$ and $P_\iota(A,\theta,Y)=\hat\xi\Psi_1(Y)+\hat\nu\Psi_2(Y)+\hat\mu\Psi_3(Y)+O(A)$. We multiply (F.13) by the bounded function $W_\iota(A\theta;Y)$ and get
$$\Psi_0(Y)\big(\tau\hat\xi^{M_*}+t_0\big)=\hat\xi\Psi_1(Y)+\hat\nu\Psi_2(Y)+\hat\mu\Psi_3(Y)+O\big(A\lambda^{c_9}+A\lambda^{4c_2}+\lambda^{-2+5c_2}\big).$$
By (F.16) and $4c_2\le c_9\le\frac1{2M}=c_{12}$ the error is $O(\lambda^{-c_{12}})$. So for all $(x,y)\in\mathcal D_i$
$$\big|\Psi_0(Y)(\tau\hat\xi^{M_*}+t_0)-\hat\xi\Psi_1(Y)-\hat\nu\Psi_2(Y)-\hat\mu\Psi_3(Y)\big|\le C\lambda^{-c_{12}},\qquad|\hat\xi|\le1 .\tag{F.18}$$
Here no division by $\Psi_0(Y)$ is made; the small denominators $f,g,f_2,g_2$ have disappeared.

*The polynomial.* Let $Y_0=y_0+k\omega$ and $s_1=x_*-x_k(z_0)$; so $|s_1|\le1$. As $X-x_k(z_0)=(x-x_0)+k(y-y_0)$, we have $x-x_0=A\hat\xi+s_1-k(Y-Y_0)$. Let
$$Q_1(Y',\hat\xi)=Q\big(y_0+Y',\ x_0+A\hat\xi+s_1-kY'\big),$$
and let $K_1$ be the maximal modulus of its coefficients. Conversely $Q(y_0+Y',x_0+X_1)=Q_1\big(Y',(X_1-s_1+kY')/A\big)$. So by (D1) $1=\|Q\|_{z_0}\le C(2+b)^dA^{-d}K_1$, and
$$K_1\ge c(2+b)^{-d}\lambda^{-2d}\ge\lambda^{-2d-1}.$$
Let $p_0\in\mathbb Z$ be such that $\tilde Y_0:=Y_0-p_0\in[0,1)$, and $\tilde Y:=Y-p_0$. As $|\tilde Y_0|\le1$, we have $Q_1(\tilde Y-\tilde Y_0,\hat\xi)=K_2\,Q_\gamma(\tilde Y,\hat\xi)$ with $\gamma\in\mathbb C^{\{(i,j):i+j\le d\}}$, $|\gamma|=1$ and $K_2\ge cK_1$. Therefore by (F.7), and since $m\ge2d+3$,
$$|Q_\gamma(\tilde Y,\hat\xi)|\le C\lambda^{2d+1-m}\le\lambda^{-1}\qquad((x,y)\in\mathcal D_i).\tag{F.19}$$
By periodicity (F.18) holds with $\tilde Y$ in place of $Y$. Let $\tilde{\mathcal E}=\mathcal E_3+k\omega-p_0$. This is a compact subset of $[\tilde Y_0-r_y,\tilde Y_0+r_y]$, $|\tilde{\mathcal E}|\ge\lambda^{-9Mc_0}$ by (F.12), and for every $\tilde Y\in\tilde{\mathcal E}$ there is $\hat\xi\in\mathbb C$, $|\hat\xi|\le1$, with (F.18) and (F.19).

*Consequence of Lemma F5.* Let $l\in\{1,2,3\}$, $|\pi|\le1$, $\varrho_l(\gamma,\pi)>0$ and $\delta\in[\lambda^{-1},1]$ be such that $|\mathfrak E^l_\pi(\hat\xi,\tilde Y)|\le C\delta$ for all these pairs $(\tilde Y,\hat\xi)$. All coefficients of $Q_\gamma(\tilde Y,\cdot)$ and $\mathfrak E^l_\pi(\cdot,\tilde Y)$ are bounded by a constant. So by (R1) and (F.19) $|F^l_{\gamma,\pi}|\le C\delta$ on $\tilde{\mathcal E}$, and Lemma F5 gives (as $r_y\le\eta_4$)
$$\lambda^{-9Mc_0}\le|\tilde{\mathcal E}|\le C\big(\delta\,\varrho_l(\gamma,\pi)^{-L}\big)^{1/r_2}.\tag{F.20}$$

*Four cases.* Let $\kappa_0=\max(|t_0|,|\hat\nu|,\hat\mu)$. Recall $|\tau|,|t_0|\le\lambda^{2c_9}$ (see (F.17)), $|\hat\nu|,\hat\mu\le1$ and $4Lc_{11}=c_{12}$, $4Lc_{10}=c_{11}$, $4Lc_9=c_{10}$.

(1) *$\kappa_0\ge\lambda^{-c_{10}}$ and $|\tau|\ge\lambda^{-c_{11}}$.* Let $B=\max(1,|\tau|,|t_0|)\le\lambda^{2c_9}$ and $\pi=(\tau,t_0,1,\hat\nu,\hat\mu)/B$. By (F.18) $|\mathfrak E^1_\pi(\hat\xi,\tilde Y)|\le C\lambda^{-c_{12}}$, and $\varrho_1(\gamma,\pi)\ge\lambda^{-c_{11}-2c_9}$. As $L(c_{11}+2c_9)\le\frac12c_{12}$, (F.20) with $\delta=\lambda^{-c_{12}}$ gives $\lambda^{-9Mc_0}\le C\lambda^{-c_{12}/(2r_2)}$.

(2) *$\kappa_0\ge\lambda^{-c_{10}}$ and $|\tau|<\lambda^{-c_{11}}$.* Let $B=\max(1,|t_0|)\le\lambda^{2c_9}$ and $\pi=(t_0,1,\hat\nu,\hat\mu)/B$. By (F.18) $|\mathfrak E^2_\pi(\hat\xi,\tilde Y)|\le C(\lambda^{-c_{12}}+|\tau|)\le C\lambda^{-c_{11}}$, and $\varrho_2(\gamma,\pi)\ge\lambda^{-c_{10}-2c_9}$. As $L(c_{10}+2c_9)\le\frac12c_{11}$, (F.20) with $\delta=\lambda^{-c_{11}}$ gives $\lambda^{-9Mc_0}\le C\lambda^{-c_{11}/(2r_2)}$.

In the remaining cases $\kappa_0<\lambda^{-c_{10}}$. Then $|\hat\nu|<1$ and $\hat\mu<1$. So $A=A'$ and $i\ge1$, and $|\hat\xi|\ge\frac12$ for all $(x,y)\in\mathcal D_i$. We divide (F.18) by $\hat\xi$:
$$|\Psi_0(\tilde Y)\,\tau\hat\xi^{M_*-1}-\Psi_1(\tilde Y)|\le C(\lambda^{-c_{12}}+\kappa_0)\le C\lambda^{-c_{10}} .$$

(3) *$\kappa_0<\lambda^{-c_{10}}$ and $|\tau|\ge\lambda^{-c_9}$.* Let $B=\max(1,|\tau|)\le\lambda^{2c_9}$ and $\pi=(\tau,1)/B$. Then $|\mathfrak E^3_\pi(\hat\xi,\tilde Y)|\le C\lambda^{-c_{10}}$ and $\varrho_3(\gamma,\pi)=\min(|\tau|,1)/B\ge\lambda^{-2c_9}$. As $2Lc_9=\frac12c_{10}$, (F.20) with $\delta=\lambda^{-c_{10}}$ gives $\lambda^{-9Mc_0}\le C\lambda^{-c_{10}/(2r_2)}$.

(4) *$\kappa_0<\lambda^{-c_{10}}$ and $|\tau|<\lambda^{-c_9}$.* Then $|\Psi_1|\le C(\lambda^{-c_{10}}+|\tau|)\le C\lambda^{-c_9}$ on $\tilde{\mathcal E}$, and the last claim of Lemma F5 gives $\lambda^{-9Mc_0}\le C\lambda^{-c_9/r_2}$.

As $c_9\le c_{10}\le c_{11}\le c_{12}$, in all four cases $\lambda^{-9Mc_0}\le C\lambda^{-c_9/(2r_2)}$. But $9Mc_0\le\frac{c_9}{4r_2}$ by (F.6). This is a contradiction for large $\lambda$. So there is no $q$-datum. This proves Proposition DF, and with Section F.1 Theorem 1F. $\square$

*Remark (the order of the critical point).* If no exceptional point is critical, only Regime I occurs, and Lemma F5 and Step 4 are not needed. If $M_*=2$, then $A<\lambda^{-2+c_9}$ in Regime II, so $\hat\mu>\lambda^{-c_9}$, and $|\tau|\ge|a_*|$; hence only case (1) occurs. The cases (2), (3), (4) are needed for $M_*\ge3$ only.

## F.6 Scope

*Settled.* For every nonconstant real analytic $v$ on $\mathbb T$ and every Diophantine $\omega$ (any exponent) the statements of Theorems 1 and 2 of [R1] hold. So item 3 of the list *Not settled* in [R1, 11.1] is removed.

*Not settled.*

1. *Hölder continuity, and $\lambda_0$ independent of $\varepsilon$.* Items 1 and 2 of the list in [R1, 11.1] are untouched.
2. *Uniformity in $\omega$.* With fixed Diophantine constants $\lambda_0$ can be chosen uniformly for all $\omega$ in a compact set that does not meet $F_v$ (remark on uniformity in the paper version of [R1], `papers/p156-skew-shift-integrated-density-of-states.pdf`). Neither [R1] nor this text gives a bound for $\lambda_0(v,\omega,\varepsilon)$ in terms of $v$, $\varepsilon$ and the Diophantine constants of $\omega$. If $\omega\notin F_v$ tends to a point of $F_v$, the constants of [R1, Lemma 13] degenerate (for fixed $r_0$ the best possible $c'$ tends to $0$); and the proof above treats each single $\omega\in F_v$, not a neighbourhood of it. For a uniform statement near $\omega_*\in F_v$ one would have to treat $\omega-\omega_*$ as a further small parameter besides $\xi$, $\nu$ and $\mu$. I have not done this.
3. *Potentials on $\mathbb T^2$.* The conditions (N1), (N2) in `RESULT-2S.md` exclude lines on which the second order term does not decide. If (N2) fails, terms of higher order together with Lemmas of the type F4 and F5 may help, but a substitute for Lemma F2 (independence) would be needed. If (N1) fails, two sites are resonant at the same time, which is a different problem. I have not worked on either case.
4. The constants are not effective: Lemmas F1(ii), F4 and F5 use compactness. (An explicit exponent $L$ in Lemma F5 is given in `AUDIT-RESULT-1F.md`, Section 8.)

*New here:* Lemmas F1–F5, Proposition DF, Theorem 1F. The method for a nonconstant periodic function (elimination and compactness) is that of [R1, Section 7]; Łojasiewicz's inequality was used for a similar purpose in `RESULT-2S.md`, Lemma 13S. The text was written by two agents of this project: the author of [R1] proposed the plan (terms of fourth order, normalisation by the size $A$, two regimes, resultants with Łojasiewicz's inequality), the second one worked out the proof and wrote this text.

*Checks (not part of the proof).* Before the audit another AI agent of the project derived all formulas and inequalities again and found no gap. The scripts and logs are in `checks/part-1f/`. They use four potentials with $\omega=-2x_*\in F_v$: $v_1=\sin2\pi x+\frac45\sin4\pi x$ ($M_*=1$, $c_*=0$); $v_2=\sin2\pi x\,(\cos2\pi x-\frac13)^2$ ($M_*=2$, $c_*=0$); $v_3=v_2/(1+\frac12v_2)$ ($M_*=2$, $c_*=1$); $v_4=\sin2\pi x\,(\cos2\pi x-\frac13)^3$ ($M_*=3$, $c_*=0$); here $\cos2\pi x_*=-\frac58$ for $v_1$ and $\cos2\pi x_*=\frac13$ for the others.

* `check1`: the three derivatives in the proof of Lemma F3 agree with numerical differentiation up to a relative error $<10^{-19}$, the identities (F.1) and (F.2) up to $10^{-45}$. The smallest singular value of the matrix of the values of $\Psi_0,\dots,\Psi_3$ at 400 points (columns of length 1) is between $0.36$ and $0.61$ for all four potentials and all $\iota$.
* `check2`: for the exact zeros $X$ of $\det(H_{\Lambda'}(\cdot,y)-\lambda e)$ near $x_*$, $\lambda=10^2,10^3,10^4$, blocks with $\iota=(1,1),(1,0),(0,1)$: $\lambda^4$ times the error in (F.11) is bounded and changes by less than $1\%$ from $\lambda=10^3$ to $\lambda=10^4$; the same holds for $A^{-1}$ times the error of the relation before (F.18) if $A=\mu$. For $v_4$ and $A=\lambda^{-1}$ this quotient decreases.
* `check3` (exact arithmetic): all inequalities between exponents that are used in Section F.5 hold for $20000$ random values of $(M,M_*,d,L,r_0,r_1,r_2)$ and the largest $c_0$ allowed by (F.6). The facts (R1), (R2) hold for $400$ random pairs of polynomials, among them $149$ with leading coefficient $0$ of $Q$.
* `check4` ($d=1,2$; all three families for $v_2$, $v_3$, the second family for $v_4$): at the tested parameters with $\varrho_l>0$ the minimum of $\|F^l_{\gamma,\pi}\|$ over $|\gamma|=1$ is positive. Along the tested paths (one parameter tends to $0$, the others are fixed and $(\alpha,\beta)\ne(0,0)$) it decays like a power, with exponent $1.0$ for $d=1$ and between $1.8$ and $2.2$ for $d=2$; only for $s\to0$ in the first family it does not decay along the tested path. If several parameters tend to $0$ together, larger exponents occur (for $l=1$ at least $d(2-\frac1{M_*})$, by an example of that agent; compare the test t5 in `AUDIT-RESULT-1F.md`).
* `check5`: on the exact resonance curve of a block of length $10$, in the normalised variable ($\hat\xi$ for $v_2,v_3,v_4$, the left side of (F.13) for $v_1$), the quadratic mean over 60 points of every polynomial of degree $\le2$ in the two variables (each scaled to $[-1,1]$) with coefficient vector of length 1 is at least $2.2\cdot10^{-3}$, $1.3\cdot10^{-3}$, $1.1\cdot10^{-4}$, $4.1\cdot10^{-3}$ for $v_1,\dots,v_4$, for $\lambda=10^3$ and for $\lambda=10^4$. So in these examples the curves do not approach an algebraic curve of degree $\le2$ as $\lambda$ grows.
