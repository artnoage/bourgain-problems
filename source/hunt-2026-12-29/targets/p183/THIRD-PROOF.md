*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build) that was given only the statement, the open literature and the public repository as it was before the paper on this problem was added to it. It is a third independent proof of the theorem of `papers/p183-lipschitz-density-of-states-anderson-bernoulli.pdf`. It claims more than the paper: the density of states is continuous, and inside the band it is bounded by C(2-|E|)^(-1/2) with a constant that does not depend on the disorder (Theorem B). This text was not audited, and these additional statements were not checked by another agent. No human has checked it. sha256 of the original file: 2cdd3d58f75c0efa430274d5ec8719642b5acb8885d86e29a71ccd6f45c94761; only names of files are changed here.*

# The integrated density of states of the one-dimensional Anderson–Bernoulli model at small disorder is continuously differentiable

30 December 2026. Problem P183 of https://github.com/paatai/bourgain-problems. Written by an AI model; not refereed.

## 0. Results, background, plan

### 0.1 Results

Let $v_n$, $n\in\mathbb Z$, be independent with $\mathbb P(v_n=1)=\mathbb P(v_n=-1)=\frac12$, let $\lambda\in\mathbb R\setminus\{0\}$, $(H_\lambda\psi)(n)=\psi(n+1)+\psi(n-1)+\lambda v_n\psi(n)$ on $\ell^2(\mathbb Z)$, and let $N_\lambda$ be the integrated density of states: $N_\lambda(E)$ is the almost sure limit of $\frac1n\#\{\text{eigenvalues}\le E\text{ of }H_\lambda\text{ restricted to }[1,n]\}$ at the continuity points $E$. Let $\mathbb T=\mathbb R/\pi\mathbb Z$ be the space of directions $e_x=(\cos x,\sin x)$ in the plane, and let $\nu_E=\nu_{E,\lambda}$ be the stationary (Furstenberg) measure on $\mathbb T$ of the random matrix which takes the two values $\begin{pmatrix}E\pm\lambda&-1\\1&0\end{pmatrix}$ with probability $\frac12$ each. It is unique (Lemma 2.1).

**Theorem A.** There are absolute constants $\lambda_0>0$ and $C$ such that the following holds for every real $\lambda$ with $0<|\lambda|\le\lambda_0$.

(i) For every $E$ with $|E|\le2+|\lambda|$ the measure $\nu_E$ has a density $f_E\in L^2(\mathbb T)$ with $\int f_E^2\,dz\le C|\lambda|^{-3/4}$, and $E\mapsto f_E\in L^2(\mathbb T)$ is continuous on $[-2-|\lambda|,2+|\lambda|]$.

(ii) $N_\lambda$ is continuously differentiable on $\mathbb R$; $N_\lambda'(E)=0$ for $|E|\ge2+|\lambda|$ and
$$N_\lambda'(E)=\frac12\int_0^\pi f_E(z)\,f_E\big(\tfrac\pi2-z\big)\,dz\qquad(|E|\le2+|\lambda|).$$
Consequently $|N_\lambda(E)-N_\lambda(E')|\le C|\lambda|^{-3/4}\,|E-E'|$ for all real $E,E'$.

**Theorem B (inside the band, uniformly in $\lambda$).** Let $0<|\lambda|\le\lambda_0$ and $|E|\le2-|\lambda|^{1.3}$. Then $\int f_E^2\,dz\le C(2-|E|)^{-1/2}$ and $N_\lambda'(E)\le C(2-|E|)^{-1/2}$.

So the Claim of the problem is true. On $|E|\le2-\gamma$ the Lipschitz constant is at most $C\gamma^{-1/2}$, uniformly in $0<|\lambda|\le\min(\lambda_0,\gamma^{10/13})$; for comparison $N_0'(E)=\frac1\pi(4-E^2)^{-1/2}$. No arithmetic condition on $\lambda$ is imposed and no energy is excepted.

### 0.2 What was known

References are listed in Section 11.5, with the version which I read.

* Bourgain [B1]: for $\delta_0<|E|<2-\delta_0$ the dimension of $\nu_E$ tends to $1$ and $N_\lambda$ is Hölder with an exponent tending to $1$ as $\lambda\to0$ (Theorems 1 and 2). "Thus the result in this Note just falls short of establishing the conjectured Lipschitz regularity" (Section 0). Hart and Virág [HV, Theorem 1] have the exponent $1-C_\gamma|\lambda|$ on $\gamma<|E|<2-\gamma$.
* Bourgain [B2]: $N_\lambda\in C^k(-2+\delta,2-\delta)$ if $|\lambda|<\lambda_0(C,k)$ is an algebraic number of degree $<C$, with a minimal polynomial with coefficients at most $|\lambda|^{-C}$ and with a conjugate of modulus $\ge1$. The estimates degenerate as $\lambda\to0$, and the band edges are not treated.
* For fixed $\lambda$, $N_\lambda$ is not Hölder of any order larger than $2\log2/\operatorname{Arccosh}(1+\lambda)$ (Halperin; quoted from [B1, (0.1)] and [B2, (0.1)]). This order tends to infinity as $\lambda\to0$, so it does not contradict Theorem A; it shows that $\lambda$ must be small.
* Unrefereed, produced by AI systems: absolute continuity of $\nu_E$ for all small $\lambda\ne0$ and $|E|\le2+|\lambda|$, with a density in $L^{1+\tau}$, $\tau=\tau(E,\lambda)>0$ ([H1, Theorem 1.1] together with [P262]; according to [P262] the proof is machine-checked), and absolute continuity of the measure $dN_\lambda$ on $\mathbb R$ for all small $\lambda\neq0$ ([H2, Corollary 1.2]). [H2] states that boundedness of the density is not proved there.

### 0.3 Plan of the proof

1. *Reduction (Section 2).* An exact formula, (2.1), expresses the increments of $N_\lambda$ by the measures $\nu_E$. If $\nu_E$ has an $L^2$ density for all $E$, then $N_\lambda$ is Lipschitz; if the density depends continuously on $E$, then $N_\lambda\in C^1$. So we have to bound $\sum_k|\hat\nu_E(k)|^2$.
2. *Separation (Section 3).* No matrix is $2^{-Km^4}$-close to more than a proportion $2^{-2c_0m}$ of the $2^m$ words of length $m$. This holds for all $m\ge C\log\frac1\lambda$, uniformly in $E$ and $\lambda$. The reason is a gap estimate for the two unipotents $\begin{pmatrix}1&t\\0&1\end{pmatrix},\begin{pmatrix}1&0\\t&1\end{pmatrix}$ which is uniform in all *complex* $t\ne0$; the arithmetic Nullstellensatz of Krick, Pardo and Sombra turns exact coincidences at complex parameters into approximate coincidences at the given one.
3. *Propagation (Sections 4–8).* Theorem 8.1: if $2^{N_1}\nu(B(x,2^{-N_1}))\le\lambda^{-b}$ for all $x$ at the *single* scale given by $N_1=\lceil(\log\frac1\lambda)^{40}\rceil$, then $\nu$ has an $L^2$ density. One shows by induction on $N\ge N_1$ that the part of $\nu$ with frequencies of order $2^N$ has a very small $L^2$ norm. The random product is read at many levels of its norm. At each level the next $m$ letters are an *attempt*, which is successful if they carry at least $cm/\log m$ bits of information in a window of scales $[t,t+\frac t{2000}]$ which matches the level. After a success four further independent pieces of the product spread this information, and an oscillation estimate (Section 5) and a Cauchy–Schwarz argument (Section 6) give a gain $2^{-cm/\log m}$. The part of the product without success up to a certain level loses a factor $\lambda$ of its energy each time the expected number of successes grows by $C\log\frac1\lambda$. As words of length $m$ have norm at most $\lambda^{-1}2^{17\sqrt\lambda m}$, there is room for $c\lambda^{-1/2}\log N$ expected successes. All losses are powers of $N/\lambda$; the gains are $2^{-cN^{1/9}}$ and $N^{-c/\sqrt\lambda}$. This is why no exponent is lost.
4. *The single scale (Section 9).* At the scale $2^{-N_1}$, which is smaller than every power of $\lambda$ but larger than $\exp(-\lambda^{-0.01})$, perturbation theory applies. For every energy we give an explicit density which one step of the walk increases at most by a factor $1+\delta$, where $\delta$ is much smaller than the growth rate of the products divided by $N_1$.

Section 10 contains the proof of Theorems A and B, Section 11 the discussion.

## 1. Conventions and preliminaries

**Conventions.** $\log=\log_2$, $\ln$ is the natural logarithm. $C,c>0$ are absolute constants which may change from line to line (in Sections 4–8 they may depend on one extra parameter $b$, and this is said there). Since $v$ and $-v$ have the same law, $N_\lambda=N_{-\lambda}$, and we assume $0<\lambda\le 1/100$. Put
$$\mathcal L:=\log(1/\lambda)\ge 6 .$$
$\mathbb T=\mathbb R/\pi\mathbb Z$ is the projective line: $x\in\mathbb T$ stands for the direction $e_x=(\cos x,\sin x)^T$. $|x|\in[0,\pi/2]$ is the distance of $x$ to $0$ in $\mathbb T$, $B(x,r)=\{y:|y-x|\le r\}$, $x^\perp=x+\pi/2$, $dx$ is Lebesgue measure (total mass $\pi$). For a finite complex measure $\mu$ on $\mathbb T$, $\hat\mu(k)=\int e^{-2ikx}d\mu(x)$, $k\in\mathbb Z$, so that $\int_{\mathbb T}|f|^2dx=\pi^{-1}\sum_k|\hat f(k)|^2$.

$M(s)=\begin{pmatrix}s&-1\\1&0\end{pmatrix}$, $A_\pm=M(E\pm\lambda)$; $g_1,g_2,\dots$ are independent and uniform on $\{A_+,A_-\}$; $\mathcal F_n=\sigma(g_1,\dots,g_n)$, and
$$G_n=g_1g_2\cdots g_n .$$
A *word of length $m$* is a product of $m$ letters $A_\pm$; $\mathsf P_m$ is the law of $G_m$ (which is also the law of $g_m\cdots g_1$). A *stationary measure* is a probability measure $\nu$ on $\mathbb T$ with $\nu=\mathbb E\,(g_1)_*\nu$; it exists by compactness. $J=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ acts on $\mathbb T$ by the isometry $x\mapsto\pi/2-x$, and one checks
$$J\,M(s)\,J=M(s)^{-1}. \tag{1.1}$$

### 1.1 The action of $SL_2(\mathbb R)$ on $\mathbb T$

For $g\in SL_2(\mathbb R)$ write $\|g\|=2^{u(g)/2}$, $u(g)\ge0$. Let $\theta_g$ be a direction with $|ge_{\theta_g}|=\|g\|$ and $y_g=g\theta_g$ (if $\|g\|=1$ any choice is allowed; all choices are made measurably). By the singular value decomposition, with $u=u(g)$,
$$|ge_x|^2=2^u\cos^2(x-\theta_g)+2^{-u}\sin^2(x-\theta_g),\qquad g'(x)=|ge_x|^{-2}, \tag{1.2}$$
$$(g^{-1})'(y)=\big(2^u\sin^2(y-y_g)+2^{-u}\cos^2(y-y_g)\big)^{-1},\qquad \tan|gx-y_g|=2^{-u}/\tan|x-\theta_g^\perp| . \tag{1.3}$$
Moreover $u(g^{-1})=u(g)$, and $\theta_g^\perp=y_{g^{-1}}$ if $\|g\|>1$ (it is used only for such $g$). From (1.3),
$$(g^{-1})'(y)\le C\sum_{j\ge0}2^{u-2j}\mathbf 1\{|y-y_g|\le2^{-u+j}\},\qquad |gx-y_g|\le 2^{-u}/\rho\ \text{ if }|x-\theta_g^\perp|\ge\rho . \tag{1.4}$$

**Lemma 1.1 (upper growth).** Let $|E|\le2+\lambda$. Then every word $w$ of length $m\ge0$ satisfies
$$\|w\|\le\lambda^{-1}2^{\eta m},\qquad \eta:=17\sqrt\lambda .$$
Each letter satisfies $\|A_\pm\|^2\le 8$, so $|u(gA_\pm)-u(g)|\le3$ and $\frac18\le (A_\pm^{\pm1})'\le8$.

*Proof.* With $\mathsf D=\mathrm{diag}(1,-1)$ one has $M(-s)=-\mathsf DM(s)\mathsf D$, so we may assume $0\le E\le2+\lambda$. Put $E_*=\min(E,2-\lambda)$ and $Q(p,q)=p^2-E_*pq+q^2=(1-\frac{E_*}2)(p^2+q^2)+\frac{E_*}2(p-q)^2$. Then $\frac\lambda2|v|^2\le Q(v)\le2|v|^2$, $Q\circ M(E_*)=Q$, and $M(E\pm\lambda)=\begin{pmatrix}1&s\\0&1\end{pmatrix}M(E_*)$ with $s=E-E_*\pm\lambda$, $|s|\le3\lambda$. Now $Q(p+sq,q)=Q(p,q)+2sq(p-\frac{E_*}2q)+s^2q^2$ and $Q(p,q)=(p-\frac{E_*}2q)^2+(1-\frac{E_*^2}4)q^2$ with $1-\frac{E_*^2}4\ge\frac\lambda2$. Hence $Q(p+sq,q)\le(1+|s|\sqrt{2/\lambda}+2s^2/\lambda)Q(p,q)\le(1+23\sqrt\lambda)Q(p,q)$. So $\|w\|^2\le\frac{2}{\lambda/2}(1+23\sqrt\lambda)^m$, and $\|w\|\le2\lambda^{-1/2}2^{\frac{23}{2\ln2}\sqrt\lambda m}\le\lambda^{-1}2^{17\sqrt\lambda m}$. The last statement follows from $\|M(s)\|^2\le s^2+2$ and $|s|\le2+2\lambda$. $\square$

### 1.2 Lower growth (crude, valid for all energies)

**Lemma 1.2.** For all real $E$, all $0<\lambda\le1$ and $n\ge0$: $\ \mathbb E\|G_n\|^{-1}\le2e^{-c_1\lambda^2n}$, $c_1=1/8000$.

*Proof.* For $g\in SL_2(\mathbb R)$ let $(\mathsf U_g\varphi)(x)=(g^{-1})'(x)^{1/2}\varphi(g^{-1}x)$; this is a unitary representation on $L^2(\mathbb T)$. Put $\mathsf K=\frac12(\mathsf U_{A_+}+\mathsf U_{A_-})$, so $\mathsf K^n=\mathbb E\,\mathsf U_{G_n}$ and
$$\pi\,\mathbb E\|G_n\|^{-1}\le\mathbb E\int|G_n^{-1}e_x|^{-1}dx=\langle\mathsf K^n1,1\rangle\le\pi\|\mathsf K^n\| .$$
Let $\mathsf u=A_+A_-^{-1}=\begin{pmatrix}1&2\lambda\\0&1\end{pmatrix}$, $\mathsf l=A_-^{-1}A_+=\begin{pmatrix}1&0\\-2\lambda&1\end{pmatrix}$ and $k=\lceil1/\lambda\rceil+1\le3/\lambda$.

(i) *For all $\psi\in L^2(\mathbb T)$: $\|\psi\|^2\le50k^2(\|\psi-\mathsf U_{\mathsf u}\psi\|^2+\|\psi-\mathsf U_{\mathsf l}\psi\|^2)$.* Let $D_{\mathsf u}=\{(p:q):|p|\le|q|\}$. As $|p+2\lambda kq|\ge(2\lambda k-1)|q|>|q|$ on $D_{\mathsf u}$ (and the same with $2k$), the sets $D_{\mathsf u},\mathsf u^kD_{\mathsf u},\mathsf u^{2k}D_{\mathsf u}$ are pairwise disjoint. For $g\in SL_2(\mathbb R)$, $\int_{gD}|\psi|^2=\int_D|\mathsf U_g^{-1}\psi|^2$, and $a^2\le\frac54b^2+5(a-b)^2$, so $\int_D|\psi|^2\le\frac54\int_{gD}|\psi|^2+5\|\psi-\mathsf U_g\psi\|^2$. Adding this for $g=1,\mathsf u^k,\mathsf u^{2k}$ and using $\|\psi-\mathsf U_{\mathsf u}^j\psi\|\le j\|\psi-\mathsf U_{\mathsf u}\psi\|$ we get $3\int_{D_{\mathsf u}}|\psi|^2\le\frac54\|\psi\|^2+25k^2\|\psi-\mathsf U_{\mathsf u}\psi\|^2$. In the same way for $D_{\mathsf l}=\{|q|\le|p|\}$ and $\mathsf l$. Since $D_{\mathsf u}\cup D_{\mathsf l}=\mathbb T$, adding gives $3\|\psi\|^2\le\frac52\|\psi\|^2+25k^2(\dots)$, which is (i).

(ii) Let $\varphi_j=\mathsf K^j\varphi$, $N_j=\|\varphi_j\|^2$, $D_j=\|\mathsf U_{A_+}\varphi_j-\mathsf U_{A_-}\varphi_j\|^2$. By the parallelogram identity $D_j=4(N_j-N_{j+1})$. Clearly $\|\mathsf U_{\mathsf l}\varphi_j-\varphi_j\|^2=D_j$. Since $\mathsf U_{\mathsf u}\mathsf U_{A_-}=\mathsf U_{A_+}$, $\mathsf U_{\mathsf u}\varphi_{j+1}-\varphi_{j+1}=\frac12(\mathsf U_{\mathsf u}+1)(\mathsf U_{A_+}-\mathsf U_{A_-})\varphi_j$, so $\|\mathsf U_{\mathsf u}\varphi_{j+1}-\varphi_{j+1}\|^2\le D_j$. Now (i) with $\psi=\varphi_{j+1}$ gives $N_{j+2}\le N_{j+1}\le50k^2(D_j+D_{j+1})=200k^2(N_j-N_{j+2})$, i.e. $N_{j+2}\le(1-\frac1{1+200k^2})N_j\le(1-\frac{\lambda^2}{1801})N_j$. Hence $\|\mathsf K^n\|\le(1-\frac{\lambda^2}{1801})^{\lfloor n/2\rfloor/2}\le2e^{-c_1\lambda^2n}$. $\square$

For $h>0$ let
$$\tau(h)=\min\{n:u(G_n)\ge h\},\qquad \mathsf L_h=\text{law of }G_{\tau(h)} .$$
By Lemma 1.2 $\tau(h)<\infty$ almost surely, and by Lemma 1.1 $h\le u(G_{\tau(h)})\le h+3$. We call $G_{\tau(h)}$ a *level-$h$ word*.

**Lemma 1.3.** Let $\mathcal N_h=\#\{n\ge0:u(G_n)\le h+4\}$, $h\ge0$. Then $\mathbb P(\mathcal N_h>n)\le C2^{h/2}\lambda^{-2}e^{-c_1\lambda^2n}$ for all $n\ge0$.

*Proof.* If $\mathcal N_h>n$ then $u(G_{n'})\le h+4$ for some $n'\ge n$. By Lemma 1.2 and Markov's inequality the probability of this is at most $\sum_{n'\ge n}2^{(h+4)/2}\,2e^{-c_1\lambda^2n'}\le C2^{h/2}\lambda^{-2}e^{-c_1\lambda^2n}$. $\square$

### 1.3 The tail point

Fix a stationary measure $\nu$. *It has no atoms*: otherwise let $p>0$ be the largest mass of an atom and $\mathcal A$ the finite set of atoms of mass $p$; stationarity gives $A_\pm^{-1}\mathcal A\subset\mathcal A$, so $\mathcal A$ is invariant under the group generated by $A_\pm$, in particular under $\begin{pmatrix}1&2\lambda\\0&1\end{pmatrix}=A_+A_-^{-1}$ and $\begin{pmatrix}1&0\\-2\lambda&1\end{pmatrix}=A_-^{-1}A_+$; the only finite set invariant under the first is $\{0\}\subset\mathbb T$, under the second $\{\pi/2\}$, a contradiction.

The random measures $(G_n)_*\nu$ form a martingale, so almost surely they converge weakly to a random probability measure $\nu_\omega$. By Lemma 1.2 $\|G_n\|\to\infty$ almost surely, so by (1.4) and the absence of atoms $\nu_\omega$ is a Dirac mass at a point $y_\infty$, which is a function of the sequence $(g_n)_{n\ge1}$. Put $x'_n=G_n^{-1}y_\infty$. By the martingale property, conditionally on $\mathcal F_n$ the law of $y_\infty$ is $(G_n)_*\nu$, i.e. $x'_n$ has law $\nu$ and is independent of $\mathcal F_n$. Summing over $\{\tau=n\}$ the same holds for a stopping time $\tau$, on the event $\{\tau<\infty\}$:
$$\text{conditionally on }\mathcal F_\tau\text{ and on }\{\tau<\infty\}:\quad y_\infty=G_\tau x'_\tau,\quad x'_\tau\sim\nu . \tag{1.5}$$
In particular $\nu=\mathbb E(G_\tau)_*\nu$ if $\tau<\infty$ almost surely. After an almost surely finite stopping time the letters $g_{\tau+1},g_{\tau+2},\dots$ are again independent, uniform and independent of $\mathcal F_\tau$. So if $B_1,B_2,\dots,B_r$ are independent level-$\ell$ words and $x'\sim\nu$ is independent of them, $B_1B_2\cdots B_rx'\sim\nu$.

### 1.4 Energies

For a finite positive measure $\mu$ on $\mathbb T$ and real $n\ge0$ (and with the convention $\mathcal E_n:=\mathcal E_0$ for $n<0$) let
$$\mathcal E_n(\mu)=2^n(\mu\otimes\mu)\{(x,y):|x-y|\le2^{-n}\},\qquad F_n(\mu)=\sup_{x\in\mathbb T}2^n\mu(B(x,2^{-n})),\qquad F_n=F_n(\nu).$$
Fix an even $\mathsf b\in C_c^\infty(\mathbb R)$, $\mathsf b\ge0$, $\operatorname{supp}\mathsf b\subset[-\frac14,\frac14]$, $\int\mathsf b=1$, $\mathsf b\geq 1$ on $[-\frac18,\frac18]$, and let $\beta=\mathsf b'$. For $n\ge0$ put $\mathsf b_n(x)=2^n\mathsf b(2^nx)$, $\beta_n(x)=2^n\beta(2^nx)$, as functions on $\mathbb T$. For $|\xi|\le4$, $\int\mathsf b(s)e^{-i\xi s}ds=\int\mathsf b(s)\cos(\xi s)ds\ge\cos1>\frac12$, hence
$$|\hat{\mathsf b}_n(k)|\ge\tfrac12\ \ (|k|\le2^{n+1}),\qquad |\hat\beta_n(k)|=2^{1-n}|k||\hat{\mathsf b}_n(k)|\ge1\ \ (2^n\le|k|\le2^{n+1}). \tag{1.6}$$
For integers $n\ge0$ put
$$S_n=\sum_{|k|\le2^n}|\hat\nu(k)|^2,\qquad\Delta_n=\pi\|\nu*\beta_n\|_{L^2}^2,\qquad\text{so}\qquad S_{n+1}\le S_n+\Delta_n . \tag{1.7}$$

**Lemma 1.4.** Let $\mu$ be a finite positive measure on $\mathbb T$.
1. $\mathcal E_{n'}(\mu)\le C\mathcal E_n(\mu)$ for $0\le n'\le n$, $\ \mathcal E_n(\mu)\le2^{n-n'}\mathcal E_{n'}(\mu)$ for $n\ge n'$, $\ \mathcal E_n(\mu)\le\mu(\mathbb T)F_n(\mu)$.
2. $\mathcal E_n(\mu)\le5\sum_{|k|\le2^n}|\hat\mu(k)|^2$ and $\sum_{|k|\le2^{n+1}}|\hat\mu(k)|^2\le C\mathcal E_n(\mu)$.
3. If $\kappa$ is a complex measure, $|\kappa|\le\mu$, and $\phi_n(x)=2^n\phi(2^nx)$ with $|\phi|\le C\mathbf 1_{[-1,1]}$ (for instance $\phi=\mathsf b$ or $\phi=\beta$), then $\|\kappa*\phi_n\|_{L^2}^2\le C\mathcal E_n(\mu)$. Conversely $\mathcal E_n(\mu)\le C\|\mu*\mathsf b_{n}\|_{L^2}^2$. In particular $\mathcal E_n(\int\mu_\omega dP(\omega))^{1/2}\le C\int\mathcal E_n(\mu_\omega)^{1/2}dP(\omega)$.
4. Let $\mu\le\nu$, $p=\mu(\mathbb T)$, and let $0\le n_1\le n$ be integers. Then
$$\mathcal E_n(\mu)\le C\Big(p\,F_{n_1}+\sum_{n_1\le j<n}\Delta_j\Big).$$

*Proof.* 1. Cover $\mathbb T$ by $\le4\cdot2^n$ arcs $I_j$ of length $\le2^{-n}$, numbered cyclically, with $|I_j|\geq 2^{-n-1}$. Then $\mathcal E_{n'}(\mu)\le2^{n'}\sum_j\mu(I_j)\mu(\bigcup_{|i-j|\le C2^{n-n'}}I_i)\le C2^{n'}2^{n-n'}\sum_j\mu(I_j)^2\le C\mathcal E_n(\mu)$. The other two statements are trivial.

2. Let $K=\lfloor2^n\rfloor$ and let $\Phi_n(x)=\sum_{|k|\le K}(1-\frac{|k|}{K+1})e^{2ikx}=\frac{\sin^2((K+1)x)}{(K+1)\sin^2x}\ge0$. For $|x|\le2^{-n}$ one has $(K+1)|x|\le2$, so $\Phi_n(x)\ge(K+1)(\frac{\sin2}2)^2\ge2^n/5$. Hence
$$\mathcal E_n(\mu)\le5\iint\Phi_n(x-y)d\mu(x)d\mu(y)\le5\sum_{|k|\le2^n}|\hat\mu(k)|^2 . \tag{1.8}$$
By (1.6) $\sum_{|k|\le2^{n+1}}|\hat\mu(k)|^2\le4\pi\|\mu*\mathsf b_n\|_2^2$, and $\|\mu*\mathsf b_n\|_2^2=\iint(\mathsf b_n*\mathsf b_n)(x-y)d\mu d\mu\le C\mathcal E_n(\mu)$.

3. The first claim is the computation just made, with $|\phi_n|$ in place of $\mathsf b_n$, together with part 1. For the converse, $\mathsf b*\mathsf b\ge\frac18$ on $[-\frac18,\frac18]$, so $\|\mu*\mathsf b_n\|_2^2\ge c\,\mathcal E_{n+3}(\mu)\geq c'\mathcal E_n(\mu)$. The last claim is Minkowski's inequality.

4. Let $\mathsf v$ be the de la Vallée-Poussin kernel with $\hat{\mathsf v}(k)=1$ for $|k|\le2^{n_1}$, $\hat{\mathsf v}(k)=0$ for $|k|\ge2^{n_1+1}$, linear in between; $|\mathsf v(x)|\le C\min(2^{n_1},2^{-n_1}|x|^{-2})$. By (1.8), positivity of $\Phi_n$ and $\mu\le\nu$,
$$\mathcal E_n(\mu)\le5\int(\nu*\Phi_n)d\mu=5\int g_0d\mu+5\int g_1d\mu,\qquad g_0=\nu*\Phi_n*\mathsf v,\quad g_1=\nu*\Phi_n-g_0 .$$
Since $\|\Phi_n\|_{L^1}=\pi$, $\|g_0\|_\infty\le C\|\nu*|\mathsf v|\|_\infty\le C\sum_{j\ge0}2^{n_1-2j}\sup_x\nu(B(x,2^{j-n_1}))\le CF_{n_1}$, so $\int g_0d\mu\le CpF_{n_1}$. The function $g_1$ has frequencies in $2^{n_1}\le|k|\le2^n$ only and $|\hat g_1(k)|\le C|\hat\nu(k)|$, so by (1.6) and part 2
$$\Big|\int g_1d\mu\Big|\le C\Big(\sum_{2^{n_1}\le|k|\le2^n}|\hat\nu(k)|^2\Big)^{1/2}\Big(\sum_{|k|\le2^n}|\hat\mu(k)|^2\Big)^{1/2}\le C\Big(\sum_{n_1\le j<n}\Delta_j\Big)^{1/2}\mathcal E_n(\mu)^{1/2} .$$
So $\mathcal E_n(\mu)\le CpF_{n_1}+C\epsilon^{1/2}\mathcal E_n(\mu)^{1/2}$ with $\epsilon=\sum_{n_1\le j<n}\Delta_j$, and the claim follows. $\square$

## 2. The density of states in terms of the stationary measures

In this section $0<\lambda\le1$ and $E$ is any real number; we add $E$ to the notation where necessary. Lemma 1.2 and everything in 1.3 hold for these $E$ and $\lambda$. Let
$$(\mathsf L_Ef)(z)=\mathbb E\,(g_1^{-1})'(z)f(g_1^{-1}z)$$
be the action of a step on densities: if $x$ has density $f$ and is independent of $g_1$, then $g_1x$ has density $\mathsf L_Ef$.

**Lemma 2.1.** (a) For every $E$ there is exactly one stationary measure $\nu_E$. If $x$ is uniformly distributed on $\mathbb T$ and independent of $G_m$, then the law of $G_mx$ converges weakly to $\nu_E$ as $m\to\infty$. (b) $E\mapsto\nu_E$ is weakly continuous, and $\sup_{|E|\le E_0}\sup_x\nu_E(B(x,\delta))\to0$ as $\delta\to0$, for every $E_0$.

*Proof.* (a) Let $\nu$ be stationary and $y_\infty$ as in 1.3. If a random point $x$ is independent of the letters and its law has no atoms, then $\sup_z\mathbb P(|x-z|\le\delta)\to0$ as $\delta\to0$; as $u(G_n)\to\infty$ almost surely, (1.4) gives $|G_nx-y_{G_n}|\to0$ in probability. For $x=x'\sim\nu$ also $|G_nx'-y_\infty|\to0$ in probability, because $(G_n)_*\nu\to\delta_{y_\infty}$. So $y_{G_n}\to y_\infty$ in probability. Hence $y_\infty$ is a function of the letters which does not depend on $\nu$, and $\nu$ is its law. For uniform $x$ we get $G_nx\to y_\infty$ in probability.

(b) Let $E_j\to E$. The letters converge uniformly as maps of $\mathbb T$, so every weak limit point of $(\nu_{E_j})$ is stationary for $E$, i.e. equal to $\nu_E$. If the second claim were false, there would be $c>0$, $E_j\to E$, $x_j\to x$, $\delta_j\to0$ with $\nu_{E_j}(B(x_j,\delta_j))\ge c$, and $x$ would be an atom of $\nu_E$. $\square$

**Proposition 2.2.** Let $E_1<E_2<E_1+\pi$. For $x\in\mathbb T$ and $h=\pm1$ let $I_h(x)\subset\mathbb T$ be the arc $\{M(s+\lambda h)x:E_1\le s\le E_2\}$; its length is at most $E_2-E_1$. Then
$$N_\lambda(E_2)-N_\lambda(E_1)=\frac12\sum_{h=\pm1}\int\nu_{E_2}\big(J\,I_h(x)\big)\,d\nu_{E_1}(x) . \tag{2.1}$$

*Proof.* *Step 1: phases.* For $s\in\mathbb R$ let $\tilde M_s:\mathbb R\to\mathbb R$ be the lift of the action of $M(s)$ on $\mathbb T$ which is continuous in $(s,x)$ and satisfies $\tilde M_0(x)=x+\frac\pi2$. It is increasing in $x$, commutes with $x\mapsto x+\pi$, and since $\partial_sM(s)e_x=(\cos x,0)^T$ and the second coordinate of $M(s)e_x$ is $\cos x$,
$$\partial_s\tilde M_s(x)=\frac{\det(M(s)e_x,\partial_sM(s)e_x)}{|M(s)e_x|^2}=-\frac{\cos^2x}{|M(s)e_x|^2}=-\sin^2\big(\tilde M_s(x)\big). \tag{2.2}$$
In particular the length of $I_h(x)$ is at most $E_2-E_1$. Let $h_k=-v_k$; these are independent and uniform on $\{\pm1\}$. Let $\varphi^E_n=\tilde M_{E+\lambda h_n}\circ\dots\circ\tilde M_{E+\lambda h_1}$. If $\psi$ solves $H_\lambda\psi=E\psi$ on $[1,n]$ with $\psi(0)=0,\psi(1)=1$, then $(\psi(n+1),\psi(n))^T=M(E+\lambda h_n)\cdots M(E+\lambda h_1)e_0$. So $E$ is an eigenvalue of the restriction $H_{[1,n]}$ (Dirichlet conditions) iff $\varphi_n^E(0)\in\frac\pi2+\pi\mathbb Z$. As $E\mapsto\varphi_n^E(0)$ is continuous and strictly decreasing, the number of eigenvalues in $(E_1,E_2]$ differs from $\frac1\pi(\varphi_n^{E_1}(0)-\varphi_n^{E_2}(0))$ by at most $1$; and $|\varphi_n^E(x)-\varphi_n^E(0)|\le\pi$ for $x\in[0,\pi]$. By definition $\frac1n\#\{\text{eigenvalues of }H_{[1,n]}\text{ in }(E_1,E_2]\}\to N_\lambda(E_2)-N_\lambda(E_1)$ almost surely if $E_1,E_2$ are continuity points of $N_\lambda$. So for continuity points, and for any random $x\in[0,\pi)$ independent of the $h_k$,
$$N_\lambda(E_2)-N_\lambda(E_1)=\lim_{n\to\infty}\frac1{\pi n}\,\mathbb E\big[\varphi_n^{E_1}(x)-\varphi_n^{E_2}(x)\big] . \tag{2.3}$$

*Step 2: exchanging the letters one by one.* Let $x\in[0,\pi)$ have law $\nu_{E_1}$. Put $x_{k-1}=\varphi_{k-1}^{E_1}(x)$, $\Psi_k=\tilde M_{E_2+\lambda h_n}\circ\dots\circ\tilde M_{E_2+\lambda h_{k+1}}$ and let $I_k$ be the interval from $\tilde M_{E_2+\lambda h_k}(x_{k-1})$ to $\tilde M_{E_1+\lambda h_k}(x_{k-1})$. Then $\varphi_n^{E_1}(x)-\varphi_n^{E_2}(x)=\sum_{k=1}^n|\Psi_k(I_k)|$ (a telescoping sum: the $k$-th term is the difference of the products with energy $E_1$ in the first $k$, respectively $k-1$, letters and energy $E_2$ in the others). By stationarity $x_{k-1}$ has modulo $\pi$ the law $\nu_{E_1}$, and it is independent of $h_k,h_{k+1},\dots$; so the law of $I_k$ modulo $\pi$ does not depend on $k$ (it is the law of $I_h(x)$ for $x\sim\nu_{E_1}$ and an independent sign $h$), and $\Psi_k$ is independent of $I_k$.

*Step 3: the length of a long image.* Let $I$ be an interval of length $<\pi$, regarded also as an arc in $\mathbb T$, and let $\mathsf w=M(E_2+\lambda h_n)\cdots M(E_2+\lambda h_{k+1})$, $m=n-k$. Then $|\Psi_k(I)|=\int_I\mathsf w'(z)dz=|\{y\in\mathbb T:\mathsf w^{-1}y\in I\}|$. By (1.1) $\mathsf w^{-1}=JM(E_2+\lambda h_{k+1})\cdots M(E_2+\lambda h_n)J$, and $J$ is an isometry. So if $y$ is uniform on $\mathbb T$ and independent of $G_m=G_m^{(E_2)}$, then
$$\mathbb E|\Psi_k(I)|=\pi\,\mathbb P\big(G_my\in JI\big)\longrightarrow\pi\,\nu_{E_2}(JI)\qquad(m\to\infty)$$
by Lemma 2.1(a), since $\nu_{E_2}$ has no atoms. All these quantities are at most $\pi$; by dominated convergence and Cesàro's theorem $\frac1{\pi n}\mathbb E\sum_{k\le n}|\Psi_k(I_k)|\to\mathbb E\,\nu_{E_2}(JI_1)$. This is (2.1) for continuity points.

*Step 4.* By (2.1) for continuity points and Lemma 2.1(b), $N_\lambda$ is uniformly continuous on the dense set of its continuity points in any bounded interval. As $N_\lambda$ is monotone, it is continuous, and (2.1) holds for all $E_1<E_2<E_1+\pi$. $\square$

**Corollary 2.3.** Let $0<\lambda\le\frac1{100}$.

(a) Let $|E_1|,|E_2|\le2+\lambda$, $E_1<E_2<E_1+\pi$, and suppose that $\nu_{E_i}=f_idx$ with $f_i\in L^2(\mathbb T)$, $i=1,2$. Then
$$N_\lambda(E_2)-N_\lambda(E_1)=\int_{E_1}^{E_2}\!\int_{\mathbb T}\sin^2(z)\,(\mathsf L_sf_1)(z)\,f_2(Jz)\,dz\,ds\le3\,\|f_1\|_{L^2}\|f_2\|_{L^2}\,(E_2-E_1) .$$

(b) Let $I\subset[-2-\lambda,2+\lambda]$ be an interval such that $\nu_E=f_Edx$ with $f_E\in L^2(\mathbb T)$ for $E\in I$, and such that $E\mapsto f_E$ is continuous from $I$ to $L^2(\mathbb T)$. Then $N_\lambda\in C^1(I)$ and
$$N_\lambda'(E)=\frac12\int_{\mathbb T}f_E(z)\,f_E\big(\tfrac\pi2-z\big)\,dz\le\frac12\|f_E\|_{L^2}^2 . \tag{2.4}$$

*Proof.* (a) By (2.2) the point $z=M(s+\lambda h)x$ moves with speed $\sin^2z$ when $s$ increases, so $\nu_{E_2}(JI_h(x))=\int_{I_h(x)}f_2(Jz)dz=\int_{E_1}^{E_2}\sin^2(z)f_2(Jz)|_{z=M(s+\lambda h)x}ds$. If $x\sim\nu_{E_1}$ and $h$ is an independent sign, $M(s+\lambda h)x$ has the density $\mathsf L_sf_1$. This gives the identity. For $|s|\le2+\lambda$ the letters satisfy $(A_\pm^{-1})'\le8$ (Lemma 1.1), so $\int\big((A_\pm^{-1})'(z)f(A_\pm^{-1}z)\big)^2dz=\int(A_\pm^{-1})'(A_\pm x)f(x)^2dx\le8\|f\|_2^2$ and $\|\mathsf L_sf\|_2\le3\|f\|_2$.

(b) Let $E\in I$, and let $E_1\le E\le E_2$, $E_1<E_2$, tend to $E$ in $I$. Then, uniformly in $s\in[E_1,E_2]$, $\|\mathsf L_sf_{E_1}-f_E\|_2\le3\|f_{E_1}-f_E\|_2+\|\mathsf L_sf_E-\mathsf L_Ef_E\|_2\to0$; the last term tends to $0$ because $s\mapsto\mathsf L_s\phi$ is continuous for continuous $\phi$ and the operators $\mathsf L_s$ are uniformly bounded. Also $f_{E_2}\to f_E$. By (a) the difference quotients of $N_\lambda$ converge to $q(E)=\int\sin^2(z)f_E(z)f_E(Jz)dz$. The substitution $z\mapsto Jz=\frac\pi2-z$ gives $q(E)=\int\cos^2(z)f_E(z)f_E(Jz)dz$, and the half sum of the two expressions is (2.4). It is continuous in $E$. $\square$

## 3. Words are separated, uniformly in $E$ and $\lambda$

**Proposition 3.1.** There are absolute constants $K\ge1$, $c_0\in(0,1)$ such that for all real $|E|\le3$, $0<\lambda\le1$ and all integers $m\ge\max(2,\ln(1/\lambda))$,
$$\sup_{g\in M_2(\mathbb R)}\mathsf P_m\{V:\|V-g\|\le2^{-Km^4}\}\le2^{-2c_0m}.$$

The proof has three steps. The first two hold for complex parameters.

**Lemma 3.2 (gap).** Let $t\in\mathbb C\setminus\{0\}$, $\mathsf u=\begin{pmatrix}1&t\\0&1\end{pmatrix}$, $\mathsf l=\begin{pmatrix}1&0\\t&1\end{pmatrix}$, and let $f:SL_2(\mathbb C)\to\mathbb R$ have finite support. Then
$$\sum_gf(g)^2\le1250\Big(\sum_g(f(\mathsf ug)-f(g))^2+\sum_g(f(\mathsf lg)-f(g))^2\Big).$$

*Proof.* Let $(x,y)^T\neq0$ be the first column of $g$. Then $\mathsf u^kg$ has first column $(x+kty,y)^T$ and $\mathsf l^kg$ has $(x,y+ktx)^T$. *Claim: there are sets $D_{\mathsf u},D_{\mathsf l}$ with $D_{\mathsf u}\cup D_{\mathsf l}=SL_2(\mathbb C)$ and an integer $1\le k\le5$ such that $D_{\mathsf u},\mathsf u^kD_{\mathsf u},\mathsf u^{2k}D_{\mathsf u}$ are pairwise disjoint and so are $D_{\mathsf l},\mathsf l^kD_{\mathsf l},\mathsf l^{2k}D_{\mathsf l}$.*

*Case (a): $2t$ is not an algebraic integer.* Then there is a (Krull) valuation $\mathrm v$ of the field $\mathbb C$ with $\mathrm v\ge0$ on $\mathbb Z$ and $\mathrm v(2t)<0$. This is the standard fact that the integral closure of $\mathbb Z$ in a field is the intersection of the valuation rings of the field which contain $\mathbb Z$. (Proof: let $s=2t$. If $s^{-1}$ were a unit of the ring $\mathbb Z[s^{-1}]$, then $s\in\mathbb Z[s^{-1}]$, and multiplying by a power of $s$ we would get a monic equation for $s$ over $\mathbb Z$. So $s^{-1}$ lies in a maximal ideal $\mathfrak m$ of $\mathbb Z[s^{-1}]$, and there is a valuation ring of $\mathbb C$ which contains $\mathbb Z[s^{-1}]$ and whose maximal ideal contains $\mathfrak m$; so $\mathrm v(s^{-1})>0$.) Then also $\mathrm v(t)=\mathrm v(2t)-\mathrm v(2)<0$. Let $D_{\mathsf u}=\{\mathrm v(y)\le\mathrm v(x)\}$, $D_{\mathsf l}=\{\mathrm v(x)\le\mathrm v(y)\}$, $k=1$. On $D_{\mathsf u}$ we have $y\ne0$ and for $j=1,2$: $\mathrm v(jty)=\mathrm v(jt)+\mathrm v(y)<\mathrm v(y)\le\mathrm v(x)$, so $\mathrm v(x+jty)<\mathrm v(y)$ and $\mathsf u^jD_{\mathsf u}\cap D_{\mathsf u}=\emptyset$; also $\mathsf uD_{\mathsf u}\cap\mathsf u^2D_{\mathsf u}=\mathsf u(D_{\mathsf u}\cap\mathsf uD_{\mathsf u})=\emptyset$. The same for $\mathsf l$.

*Case (b): $2t$ is an algebraic integer.* Let $\mathsf F=\mathbb Q(2t)\ni t$. The norm of $2t\ne0$ is a nonzero integer, so there is an embedding $\sigma:\mathsf F\to\mathbb C$ with $|\sigma(2t)|\ge1$. For $g$ as above let $V_g=\mathsf Fx+\mathsf Fy\subset\mathbb C$, a nonzero $\mathsf F$-vector space of dimension $\leq 2$; it is the same for $g$, $\mathsf ug$ and $\mathsf lg$. For each such space $V$ fix a nonzero $\mathsf F$-linear map $\phi_V:V\to\mathsf F$ and put $X=\sigma(\phi_{V_g}(x))$, $Y=\sigma(\phi_{V_g}(y))$; $(X,Y)\ne(0,0)$ as $x,y$ span $V_g$. Passing from $g$ to $\mathsf u^jg$ changes $(X,Y)$ to $(X+j\sigma(t)Y,Y)$, and to $\mathsf l^jg$ changes it to $(X,Y+j\sigma(t)X)$. Let $D_{\mathsf u}=\{|X|\le|Y|\}$, $D_{\mathsf l}=\{|Y|\le|X|\}$, $k=5$. On $D_{\mathsf u}$, $Y\ne0$ and $|X+j\sigma(t)Y|\ge(\frac j2-1)|Y|>|Y|$ for $j=5,10$. This proves the claim.

Write $m(D)=\sum_{g\in D}f(g)^2$ and $\mathsf d_{\mathsf u}=\sum_g(f(\mathsf ug)-f(g))^2$. From $a^2\le\frac54b^2+5(a-b)^2$ and the triangle inequality $\sum_g(f(\mathsf u^jg)-f(g))^2\le j^2\mathsf d_{\mathsf u}$ we get $m(D_{\mathsf u})\le\frac54m(\mathsf u^jD_{\mathsf u})+5j^2\mathsf d_{\mathsf u}$. Adding over $j=0,k,2k$: $3m(D_{\mathsf u})\le\frac54\sum f^2+25k^2\mathsf d_{\mathsf u}\le\frac54\sum f^2+625\mathsf d_{\mathsf u}$. Adding the same bound for $\mathsf l$: $3\sum f^2\le\frac52\sum f^2+625(\mathsf d_{\mathsf u}+\mathsf d_{\mathsf l})$. $\square$

**Lemma 3.3 (collisions).** Let $E',\lambda'\in\mathbb C$, $\lambda'\ne0$, and let $f_n$ be the law of the product of $n$ independent uniform letters from $a=M(E'+\lambda')$, $b=M(E'-\lambda')$, as a function on $SL_2(\mathbb C)$. Then $\max_gf_m(g)\le e^{-(m-1)/20004}$ for $m\geq 1$.

*Proof.* We have $f_{n+1}(g)=\frac12(f_n(a^{-1}g)+f_n(b^{-1}g))$. Let $N_n=\sum f_n^2$ and $D_n=\sum_g(f_n(a^{-1}g)-f_n(b^{-1}g))^2$; then $D_n=4(N_n-N_{n+1})$. Moreover $ab^{-1}=\mathsf u$ with $t=2\lambda'$, and $b^{-1}a=\mathsf l^{-1}$ with $t=2\lambda'$. Substituting $g\to bg$, $D_n=\sum_g(f_n(\mathsf l g)-f_n(g))^2$ (up to replacing $\mathsf l$ by $\mathsf l^{-1}$, which does not change the sum). Next
$$f_{n+1}(\mathsf ug)-f_{n+1}(g)=\tfrac12\big[f_n(b^{-1}ab^{-1}g)-f_n(b^{-1}g)\big]+\tfrac12\big[f_n(b^{-1}g)-f_n(a^{-1}g)\big]$$
(note $a^{-1}\mathsf u=b^{-1}$), and each bracket has $\ell^2$ norm $D_n^{1/2}$. So the $\mathsf u$-displacement of $f_{n+1}$ is at most $D_n$ and its $\mathsf l$-displacement is $D_{n+1}$. By Lemma 3.2 $N_{n+1}\le1250(D_n+D_{n+1})=5000(N_n-N_{n+2})$, so $N_{n+2}\le\frac{5000}{5001}N_n$. Since $N_0=1$ and $\max f_m\le N_m^{1/2}$, the lemma follows from $\ln\frac{5001}{5000}\ge\frac1{5001}$. $\square$

**Arithmetic Nullstellensatz** (T. Krick, L. M. Pardo, M. Sombra, *Sharp estimates for the arithmetic Nullstellensatz*, arXiv:math/9911094v1, 14 Nov 1999, Theorem 1 of the Introduction). *Let $f_1,\dots,f_s\in\mathbb Z[x_1,\dots,x_n]$ have no common zero in $\mathbb C^n$, $d=\max\deg f_i$, $h=\max h(f_i)$, where $h(f)$ is the natural logarithm of the largest modulus of a coefficient. Then there are $a\in\mathbb Z\setminus\{0\}$ and $g_i\in\mathbb Z[x_1,\dots,x_n]$ with $a=\sum g_if_i$, $\deg g_i\le4nd^n$ and $h(a),h(g_i)\le4n(n+1)d^n(h+\ln s+(n+7)\ln(n+1)\,d)$.*

*Proof of Proposition 3.1.* Let $\delta=e^{-K_1m^4}$ and let $\mathcal S\subset\{\pm\}^m$ be the set of words $w$ whose value $w(E,\lambda)$ is within $\delta$ of $g$. We may assume $\mathcal S\ne\emptyset$. The entries of $w$ are polynomials in $\mathbb Z[X,Y]$ evaluated at $(E,\lambda)$, of degree $\le m$; the sum of the absolute values of the coefficients of an entry is $\le3^m$ (the maximal row sum of the matrices of coefficient sums of $M(X\pm Y)$ is $3$). Among the at most $4^{m+1}$ polynomials $(w-w')_{ij}$, $w,w'\in\mathcal S$, consider those which are not zero, together with $1-YZ$, in $\mathbb Z[X,Y,Z]$: $n=3$, $d\le m$, $h\le\ln2+m\ln3\le2m$, $\ln s\le(m+1)\ln 4+1\le4m$.

*If they have a common zero $(E',\lambda',z)$ in $\mathbb C^3$,* then $\lambda'\ne0$ and all words $w\in\mathcal S$ have the same value at $(E',\lambda')$. By Lemma 3.3 $2^{-m}\#\mathcal S\le e^{-(m-1)/20004}\le e^{-m/40008}$.

*If they have no common zero,* the theorem gives $a=\sum g_if_i$ with $a$ a nonzero integer, $\deg g_i\le12m^3$ and $h(g_i)\le48m^3(2m+4m+10m\ln4)\le960m^4$. Evaluate at $(E,\lambda,1/\lambda)$. There $1-YZ$ vanishes, and $|(w-w')_{ij}|\le2\delta$. Since $\max(3,1/\lambda)\le e^{\max(m,\ln3)}\le e^m$ for $m\ge2$, and there are at most $(12m^3+1)^3$ monomials of degree $\le12m^3$, $|g_i|\le(12m^3+1)^3e^{960m^4+12m^4}\le e^{1000m^4}$. So $1\le|a|\le e^{4m}e^{1000m^4}2\delta$, which is false if $K_1=1010$.

So only the first case occurs, and the proposition holds with $2c_0=\frac1{40008\ln2}$ and $K\ge K_1/\ln2$. $\square$

## 4. Consequences of a density bound at one scale

**Standing assumptions for Sections 4–8.** Fix $b\ge1$. In Sections 4–8 the constants $C,c>0$, $C_0,C_1,\dots$ and $\lambda_0$ depend only on $b$ (many are absolute), $0<\lambda\le\lambda_0$, $|E|\le2+\lambda$, $\nu$ is a stationary measure, $F_n=F_n(\nu)$,
$$N_1:=\lceil\mathcal L^{40}\rceil,\qquad \rho_0:=\lambda^{b+1},\qquad N\ge N_1\ \text{ is an integer},$$
and we assume
$$F_{N_1}\le\lambda^{-b},\qquad\sum_{N_1\le j<N}\Delta_j\le\varepsilon_1:=\lambda^{C_7}. \tag{4.1}$$
$C_7$ is a constant which depends only on $b$; it is fixed in Section 8, and until then we only use that it is larger than certain constants depending on $b$. Finitely many times we shall assume that $\lambda_0$ is small enough. We write
$$A\lesssim B\quad\text{if}\quad A\le(N/\lambda)^{C}B\ \text{ with a constant $C$ depending only on $b$.}$$

**First consequences.** Since a ball of radius $2^{-n}$ is covered by $C2^{N_1-n}$ balls of radius $2^{-N_1}$, $F_n\le C\lambda^{-b}$ for $n\le N_1$. Hence for small $\lambda$
$$\sup_z\nu(B(z,\rho_0))\le\tfrac12 . \tag{4.2}$$
By Lemma 1.4(1),(4) (with $n_1=N_1$, and $n=N$): if $\mu\le\nu$ has mass $p$ then for all $n\le N$
$$\mathcal E_n(\mu)\le C(p\lambda^{-b}+\varepsilon_1),\qquad\text{in particular }\ \mathcal E_n(\nu)\le\lambda^{-b-1}. \tag{4.3}$$
If $g\in SL_2(\mathbb R)$ and $x'\sim\nu$ then by (1.4) and (4.2)
$$\mathbb P\big(|gx'-y_g|\le2^{-u(g)}/\rho_0\big)\ge\tfrac12. \tag{4.4}$$
Let $(\Omega,P)$ be a finite measure space, $\omega\mapsto g_\omega\in SL_2(\mathbb R)$ with $u(g_\omega)\ge h_0$, and let $\rho_P$ be the law of $y_{g_\omega}$ under $P$. By (4.4), for every arc $I$, $\rho_P(I)\le2\,(\int(g_\omega)_*\nu\,dP)(I^+)$, where $I^+$ is the $2^{-h_0}/\rho_0$-neighbourhood of $I$. Take a partition of $\mathbb T$ into arcs $I_i$ of length between $2^{-n-1}$ and $2^{-n}$; then $\mathcal E_n(\mu)\le C2^n\sum_i\mu(I_i)^2\le C'\mathcal E_n(\mu)$ for all $\mu$. If $n\le h_0+10$, $I_i^+$ meets at most $C/\rho_0$ of these arcs, and every arc is met by at most $C/\rho_0$ of the $I_i^+$. By Cauchy–Schwarz
$$\mathcal E_n(\rho_P)\le C\rho_0^{-2}\,\mathcal E_n\Big(\int(g_\omega)_*\nu\,dP(\omega)\Big)\qquad(n\le h_0+10). \tag{4.5}$$

### 4.1 Occupation measures

For $h\ge5$ let
$$\mathsf K_h=\sum_{n\ge0}\text{law}\big(y_{G_n};\,|u(G_n)-h|\le4\big),\qquad\mathsf K_h^\perp=\sum_{n\ge0}\text{law}\big(\theta^\perp_{G_n};\,|u(G_n)-h|\le4\big)$$
(positive measures on $\mathbb T$; "$\text{law}(X;A)$" is the measure $\mathbb P(X\in\cdot,A)$).

**Lemma 4.1.** Let $5\le h\le 2N$. For $n\le\min(h,N)$, $\mathcal E_n(\mathsf K_h)+\mathcal E_n(\mathsf K_h^\perp)\lesssim1$. In particular $\mathsf K_h(I)+\mathsf K^\perp_h(I)\lesssim|I|^{1/2}$ for all arcs $I$ with $2^{-\min(h,N)}\le|I|\le1$.

*Proof.* By (1.1) $G_n^{-1}=J(g_n\cdots g_1)J$. As $J$ is orthogonal, $\theta^\perp_{G_n}=y_{G_n^{-1}}=Jy_{g_n\cdots g_1}$, and $g_n\cdots g_1$ has the law of $G_n$. So $\mathsf K_h^\perp=J_*\mathsf K_h$ and it suffices to treat $\mathsf K_h$. Let $I^+$ be the $2^{4-h}/\rho_0$-neighbourhood of the arc $I$ and $\mathcal N=\mathcal N_h$ (Lemma 1.3). By (4.4), applied conditionally on $\mathcal F_n$,
$$\mathsf K_h(I)\le2\sum_n\mathbb P(|u(G_n)-h|\le4,\ y_\infty\in I^+)\le2\,\mathbb E[\mathcal N\mathbf 1\{y_\infty\in I^+\}]\le2T_0\,\nu(I^+)+2\nu''(I^+),$$
$\nu''=\text{law of }y_\infty$ weighted by $\mathcal N\mathbf 1\{\mathcal N>T_0\}$. By Lemma 1.3, if $T_0=C(h+\mathcal L)\lambda^{-2}$ with $C$ large, $\nu''(\mathbb T)=\mathbb E[\mathcal N;\mathcal N>T_0]\le2^{-h}$. As in the proof of (4.5), $\mathcal E_n(\mathsf K_h)\le C\rho_0^{-2}(T_0^2\mathcal E_n(\nu)+\mathcal E_n(\nu''))\le C\rho_0^{-2}(T_0^2\lambda^{-b-1}+2^{n-2h})\lesssim1$. The last claim follows from $\mu(I)^2\le2^{-n}\mathcal E_n(\mu)$ if $2^{-n}=|I|$. $\square$

If $B$ is a level-$h$ word, then the laws of $y_B$ and of $\theta_B^\perp$ are bounded by $\mathsf K_h$ and $\mathsf K_h^\perp$.

### 4.2 From local to global: Minkowski's inequality on arcs

Fix $\vartheta\in C_c^\infty((\frac12,2))$, $\vartheta\ge0$, with $\sum_{k\in\mathbb Z}\vartheta(2^ks)=1$ for $s>0$. Let $h\ge1$, $k_h=\lceil h\rceil$. For $g$ with $h\le u(g)\le h+3$ and integers $-1\le k<k_h$ let $\chi_k^g(x)=\vartheta(2^k|x-\theta_g^\perp|)$, and let $\chi^g_{k_h}=1-\sum_{-1\le k<k_h}\chi^g_k$. So $\chi^g_k$ is supported in the *shell* $\{2^{-k-1}\le|x-\theta_g^\perp|\le2^{1-k}\}$ if $k<k_h$, and $\chi^g_{k_h}$ in $\{|x-\theta_g^\perp|\le2^{1-k_h}\}$. By (1.2), (1.3), on the support of $\chi_k^g$ (also for $k=k_h$)
$$c2^{-h+2k}\le g'(x)\le C2^{-h+2k},\qquad|gx-y_g|\le C2^{-h+k}. \tag{4.6}$$

**Lemma 4.2.** Let $h\ge1$, let $(\Omega,P)$ be a finite measure space, $\omega\mapsto g_\omega\in SL_2(\mathbb R)$ with $h\le u(g_\omega)\le h+3$, let $\mu_\omega$ be finite positive measures on $\mathbb T$, $\rho_P$ the law of $y_{g_\omega}$ under $P$, and $\chi_k^\omega=\chi_k^{g_\omega}$. Let $n\ge h$, $-1\le k\le k_h$.

(a) For $\phi\in\{\beta,\mathsf b\}$: $\displaystyle\Big\|\int(g_\omega)_*(\chi_k^\omega\mu_\omega)*\phi_n\,dP\Big\|_2^2\le C2^{-h+k}\,\mathcal E_h(\rho_P)\,\sup_\omega\big\|(g_\omega)_*(\chi_k^\omega\mu_\omega)*\phi_n\big\|_2^2.$

(b) $\mathcal E_n\big((g_\omega)_*(\chi_k^\omega\mu_\omega)\big)\le C2^{h-2k}\,\mathcal E_{n-h+2k}(\chi_k^\omega\mu_\omega)$ for every $\omega$.

(c) If $n\le N$ and $n-h+2k\le N$: $\displaystyle\mathcal E_n\Big(\int(g_\omega)_*(\chi^\omega_k\mu_\omega)dP\Big)\le C2^{-k}\,\mathcal E_h(\rho_P)\,\sup_\omega\mathcal E_N(\mu_\omega).$

(d) If $n\le N$ and $n-h+2k>N$: $\displaystyle\mathcal E_n\Big(\int(g_\omega)_*(\chi^\omega_k\mu_\omega)dP\Big)\le C\,P(\Omega)\int\mathcal E_N\big(\mu_\omega|_{B(\theta_{g_\omega}^\perp,2^{1-k})}\big)dP(\omega).$

*Proof.* (a) If $2^{-h+k}\ge1$ let $\{\mathsf A\}=\{\mathbb T\}$, otherwise a partition of $\mathbb T$ into arcs of length between $\frac12 2^{-h+k}$ and $2^{-h+k}$. By (4.6) and $2^{-n}\le2^{-h}\le 2\cdot 2^{-h+k}$, the function $\Phi_{\mathsf A}=\int_{\{y_{g_\omega}\in\mathsf A\}}(g_\omega)_*(\chi_k^\omega\mu_\omega)*\phi_ndP$ vanishes outside the $C2^{-h+k}$-neighbourhood of $\mathsf A$. So the supports have bounded overlap and
$$\Big\|\sum_{\mathsf A}\Phi_{\mathsf A}\Big\|_2^2\le C\sum_{\mathsf A}\|\Phi_{\mathsf A}\|_2^2\le C\sum_{\mathsf A}\rho_P(\mathsf A)^2\sup_\omega\|(g_\omega)_*(\chi_k^\omega\mu_\omega)*\phi_n\|_2^2$$
by Minkowski's inequality; and $\sum_{\mathsf A}\rho_P(\mathsf A)^2\le C2^{-h+k}\mathcal E_{h-k}(\rho_P)\le C2^{-h+k}\mathcal E_h(\rho_P)$.

(b) The points $\theta^\perp=\theta_{g_\omega}^\perp$ and $\theta=\theta_{g_\omega}$ divide $\mathbb T$ into two half circles. The part of the support of $\chi_k^\omega$ in each of them is an arc, and $g_\omega$ maps each half circle onto a half circle, i.e. an arc of length $\pi/2$, on which the distance of $\mathbb T$ is the distance along the arc. So if $x,\tilde x$ are in the same arc and $|g_\omega x-g_\omega\tilde x|\le2^{-n}$, then $|x-\tilde x|\le C2^{h-2k-n}$ by (4.6). Hence, with $\kappa$ the restriction of $\chi_k^\omega\mu_\omega$ to one of the arcs, $\mathcal E_n((g_\omega)_*\kappa)\le2^n(\kappa\otimes\kappa)\{|x-\tilde x|\le C2^{h-2k-n}\}\le C2^{h-2k}\mathcal E_{n-h+2k}(\kappa)$ by Lemma 1.4(1).

(c) By Lemma 1.4(3), (a) (with $\phi=\mathsf b$) and (b), the left side is at most $C2^{-h+k}\mathcal E_h(\rho_P)\sup_\omega C2^{h-2k}\mathcal E_{n-h+2k}(\mu_\omega)$; use Lemma 1.4(1).

(d) By Lemma 1.4(3) and Cauchy–Schwarz the left side is at most $CP(\Omega)\int\mathcal E_n((g_\omega)_*(\chi_k^\omega\mu_\omega))dP$; by (b) and Lemma 1.4(1) $\mathcal E_n((g_\omega)_*(\chi_k^\omega\mu_\omega))\le C2^{h-2k}2^{n-h+2k-N}\mathcal E_N(\chi_k^\omega\mu_\omega)\le C\,\mathcal E_N(\chi_k^\omega\mu_\omega)$. $\square$

### 4.3 Points of high concentration carry little energy

For $y\in\mathbb T$ let $m_j(y)=2^j\nu(B(y,2^{-j}))$, $m^*(y)=\max_{0\le j\le N}m_j(y)$ ($j$ integer), and for $Y\ge1$
$$H(Y)=\{y\in\mathbb T:m^*(y)>Y\},\qquad e(Y)=\mathcal E_N(\nu|_{H(Y)}).$$

**Lemma 4.3.** There is a constant $C_6=C_6(b)$ such that, if $C_7\ge C_6$ in (4.1), then $e(Y)\le\lambda^{-C}\,Y^{-1/4}$ for all $Y\ge1$.

*Proof.* *Step 1: first scales.* Let $Y\ge2$. For $y\in H(Y)$ let $j(y)$ be the least $j$ with $m_j(y)>Y$. As $m_j\le2^j$, $2^{j(y)}>Y$. For $r\ge2^{1-j(y)}$ we have
$$\nu(B(y,r))\le2Yr \tag{4.7}$$
(for $r\le1$ by the definition of $j(y)$, for $r\ge1$ trivially). Let $B_y=B(y,2^{-j(y)})$, so $\nu(B_y)>Y2^{-j(y)}$. For $y'\in B_y$, $B(y',2^{1-j(y)})\supset B_y$, so $m_{j(y)-1}(y')>Y/2$; hence $B_y\subset H(Y/2)$. Finally, by Lemma 1.4(1),
$$\mathcal E_N(\nu|_{B_y})\ge c\,\mathcal E_{j(y)-1}(\nu|_{B_y})\ge c'2^{j(y)}\nu(B_y)^2\ge c'Y\nu(B_y)\ge c'Y^22^{-j(y)} . \tag{4.8}$$

*Step 2: two covering estimates.* Let $\mathcal Y\subset H(Y)$ be any subset. By the Vitali covering argument (the radii $2^{-j(y)}$ take finitely many values) there are finitely many $y_i\in\mathcal Y$ with pairwise disjoint $B_{y_i}$ such that $\bigcup_{y\in\mathcal Y}B_y\subset\bigcup_iB(y_i,3\cdot2^{-j(y_i)})$. For positive measures with disjoint supports $\sum\mathcal E_N(\mu_i)\le\mathcal E_N(\sum\mu_i)$; so by (4.8) and (4.7)
$$\nu(H(Y))\le C\sum_iY2^{-j(y_i)}\le\frac CY\,e(Y/2),\qquad\Big|\bigcup_{y\in\mathcal Y}B_y\Big|\le C\sum_i2^{-j(y_i)}\le\frac C{Y^2}\,e(Y/2). \tag{4.9}$$

*Step 3: stopping arcs.* Let $Y\ge Y_1:=16/\rho_0$ and $Y_*\ge2$. Dyadic arcs of generation $i$ are the $2^i$ arcs $[\pi l2^{-i},\pi(l+1)2^{-i})$. For $y\in H(Y)$ let $I(y)$ be the dyadic arc of generation $j(y)+2$ which contains $y$, and let $\mathcal I$ be the set of maximal elements of $\{I(y):y\in H(Y)\}$: disjoint arcs which cover $H(Y)$. For $I\in\mathcal I$ choose $y_I\in H(Y)$ with $I=I(y_I)$, put $j_I=j(y_I)$ and $\hat I=B(y_I,2^{1-j_I})$. Then $|I|=\frac\pi42^{-j_I}$, $I\subset B_{y_I}$, the distance of $I$ to the end points of $\hat I$ is at least $2^{-j_I}=|\hat I|/4$, and $|\hat I|<4/Y\le\rho_0/4$. Define the stopping time
$$\sigma=\sigma_I=\min\{n:|G_n^{-1}\hat I|\ge\rho_0\}\in[1,\infty],\qquad\text{so }\rho_0\le|G_\sigma^{-1}\hat I|\le8\rho_0\le1\ \text{ if }\sigma<\infty .$$

*(i) $\{y_\infty\in I\}\subset\{\sigma_I<\infty\}$ up to a null set.* $\mathbb P(y_\infty\in\hat I|\mathcal F_n)=\nu(G_n^{-1}\hat I)\to\mathbf 1\{y_\infty\in\hat I\}$ almost surely, while $\nu(G_n^{-1}\hat I)\le\frac12$ for all $n$ if $\sigma_I=\infty$, by (4.2).

*(ii) $\mathbb P(\sigma_I<\infty)\le\lambda^{-C}Y|I|$.* If $\sigma<\infty$, let $g=G_\sigma$, $u=u(g)$. There is $z\in\hat I$ with $(g^{-1})'(z)\ge\rho_0/|\hat I|$. By (1.3) $2^u\ge\rho_0/|\hat I|$ and $2^u\sin^2(z-y_g)\le|\hat I|/\rho_0$, so $|z-y_g|\le2(2^{-u}|\hat I|/\rho_0)^{1/2}\le2|\hat I|/\rho_0$. By (4.4) and (1.5), with conditional probability at least $\frac12$, $|y_\infty-y_g|\le2^{-u}/\rho_0\le|\hat I|\rho_0^{-2}$, and then $|y_\infty-y_I|\le4|\hat I|\rho_0^{-2}$. So $\mathbb P(\sigma<\infty)\le2\nu(B(y_I,4|\hat I|\rho_0^{-2}))\le C\rho_0^{-2}Y|\hat I|$ by (4.7).

*(iii) If $\sigma<\infty$, $g=G_\sigma$, then $(g^{-1})'\le C\rho_0/|I|$ on $I$.* From $\det(ge_x,ge_y)=\det(e_x,e_y)$ and (1.2), $|\sin(gx-gy)|=|\sin(x-y)|(g'(x)g'(y))^{1/2}$ for all $g$. Let $p,q$ be the end points of $\hat I$, $z\in I$, and let primes denote images under $g^{-1}$. Three applications of this formula to $g^{-1}$ give
$$(g^{-1})'(z)=\frac{|\sin(z'-p')||\sin(z'-q')|}{|\sin(p'-q')|}\cdot\frac{|\sin(p-q)|}{|\sin(z-p)||\sin(z-q)|} .$$
The first factor is $\le C|g^{-1}\hat I|\le C\rho_0$, the second is $\le C|\hat I|/|\hat I|^2$.

*Step 4: recursion.* Let $S=I\cap H(Y_*Y)$. By (i) and (1.5), $\nu|_S=\mathbb E\big[\mathbf 1_{\sigma<\infty}(G_\sigma)_*(\nu|_{G_\sigma^{-1}S})\big]$. By (iii), if $G_\sigma x,G_\sigma\tilde x\in I$ are at distance $\le2^{-N}$, then $|x-\tilde x|\le C(\rho_0/|I|)2^{-N}$; as $\rho_0/|I|\ge1$, Lemma 1.4(1) gives $\mathcal E_N((G_\sigma)_*(\nu|_{G_\sigma^{-1}S}))\le C\frac{\rho_0}{|I|}\mathcal E_N(\nu|_{G_\sigma^{-1}S})\le\frac C{|I|}(\lambda^{-b}\nu(G_\sigma^{-1}S)+\varepsilon_1)$, using (4.3). By Lemma 1.4(3), Cauchy–Schwarz, $\mathbb E[\mathbf 1_{\sigma<\infty}\nu(G_\sigma^{-1}S)]=\nu(S)$ and (ii),
$$\mathcal E_N(\nu|_S)\le\frac C{|I|}\Big(\mathbb P(\sigma<\infty)\lambda^{-b}\nu(S)+\mathbb P(\sigma<\infty)^2\varepsilon_1\Big)\le\lambda^{-C}\big(Y\nu(S)+\varepsilon_1Y^2|I|\big).$$
The arcs in $\mathcal I$ are disjoint and of length $\ge\frac\pi42^{-N}$, so each is at distance $\le2^{-N}$ from at most $C$ others, and therefore $\mathcal E_N(\nu|_{H(Y_*Y)})\le C\sum_{I\in\mathcal I}\mathcal E_N(\nu|_{I\cap H(Y_*Y)})$. (For positive measures $\mu,\mu'$, $2^N\mu\otimes\mu'\{|x-y|\le2^{-N}\}\le C\mathcal E_N(\mu)^{1/2}\mathcal E_N(\mu')^{1/2}$.) Summing, and using (4.9) for $\nu(H(Y_*Y))$ and for $\sum|I|=|\bigcup I|\le|\bigcup B_{y_I}|$,
$$e(Y_*Y)\le\lambda^{-C}\Big(Y\cdot\frac{e(Y_*Y/2)}{Y_*Y}+\varepsilon_1e(Y/2)\Big)\le\lambda^{-C_8}\big(Y_*^{-1}+\varepsilon_1\big)e(Y/2),$$
with some $C_8\ge1$ depending only on $b$. Choose $Y_*=\lambda^{-2C_8-1}$ and $C_6=2C_8+1$. Then $\varepsilon_1\le\lambda^{2C_8+1}$ and $e(Y_*Y)\le2\lambda^{C_8+1}e(Y/2)\le\lambda^{C_8}e(Y/2)$ for $Y\ge Y_1$. Iterating,
$$e(Y)\le\lambda^{C_8\left(\frac{\log(Y/Y_1)}{\log(2Y_*)}-1\right)}e(Y_1/2)\qquad(Y\ge Y_1).$$
Since $\log(2Y_*)=1+(2C_8+1)\mathcal L\le4C_8\mathcal L$, the first factor is at most $\lambda^{-C_8}(Y/Y_1)^{-1/4}$; and $e(Y_1/2)\le\mathcal E_N(\nu)\le\lambda^{-b-1}$. For $1\le Y\le Y_1$ the claim is trivial. $\square$

**Lemma 4.4.** Let $5\le\ell\le N/8$ be an integer, let $B=B_1B_2B_3B_4$ be a product of four independent level-$\ell$ words, and $W(z)=\mathbb E(B^{-1})'(z)$. Then $W(z)\le\lambda^{-C}\ell\,\max(1,m^*(z))$ for all $z\in\mathbb T$. Consequently $\mathcal E_N(\nu|_{\{W>Y\}})\lesssim Y^{-1/4}$ for all $Y\ge1$ if $C_7\ge C_6$. Moreover $|(\ln W)'|\le2^{4\ell+12}$.

*Proof.* Let $u=u(B)\in[0,4\ell+12]$. By (1.4) $(B^{-1})'(z)\le C\sum_{j\ge0}2^{u-2j}\mathbf 1\{|z-y_B|\le2^{j-u}\}$. Let $x'\sim\nu$ be independent of $B$; then $Bx'\sim\nu$, and by (4.4) $\mathbf 1\{|z-y_B|\le2^{j-u}\}\le2\,\mathbb P(|z-Bx'|\le r_{j,u}\,|\,B)$ with $r_{j,u}=2^{j-u}+2^{-u}/\rho_0$. Summing over the integer parts $i$ of $u$, $W(z)\le C\sum_{0\le i\le4\ell+12}\sum_{j\ge0}2^{i-2j}\nu(B(z,r_{j,i}))$, and $\nu(B(z,r))\le2r\max(1,m^*(z))$ for $r\ge2^{-N}$. Since $2^{i-2j}r_{j,i}\le2^{1-j}/\rho_0$, this gives $W(z)\le C\ell\rho_0^{-1}\max(1,m^*(z))$. The second statement follows from Lemma 4.3 (it is trivial if $Y\le\ell\lambda^{-C}$). For the last one, (1.2) gives $|(\ln g')'(x)|\le\frac{(2^u-2^{-u})|\sin2s|}{2^u\sin^2s+2^{-u}\cos^2s}\le2^{u(g)}$ ($s=x-\theta_g^\perp$) for every $g$; apply this to $B^{-1}$ and average. $\square$

## 5. An oscillation estimate for products of independent level words

For a real $2\times2$ matrix $w$ and $y\in\mathbb T$ put $p_w(y)=\det(e_y,we_y)$. It does not depend on the trace of $w$. For $0<\rho\le\frac1{10}$ let $\kappa=\kappa_\rho:\mathbb R\to[0,1]$ be an even smooth function, $\kappa=0$ on $[-\rho,\rho]$, $\kappa=1$ outside $(-2\rho,2\rho)$, nondecreasing on $[0,\infty)$, $|\kappa'|\le C/\rho$. For independent level-$\ell$ words $B_1,\dots,B_4$ write $y_i=y_{B_i}$, $\theta_i=\theta_{B_i}$, $u_i=u(B_i)\in[\ell,\ell+3]$, $B=B_1B_2B_3B_4$ and for $x\in\mathbb T$
$$\Xi(B,x)=\kappa(\cos(\theta_1-y_2))\,\kappa(\cos(\theta_2-y_3))\,\kappa(\cos(\theta_3-y_4))\,\kappa(\cos(\theta_4-x)). \tag{5.1}$$

**Lemma 5.1.** Let $5\le\ell\le N$, $\rho\ge2^{-\ell/500}$, $\ell\ge C$, $x\in\mathbb T$, and suppose $|\cos(\theta_i-y_{i+1})|\ge\rho/2$ for $i=1,2,3$ and $|\cos(\theta_4-x)|\ge\rho/2$. Put $y_5:=x$. Then
$$|Be_x|^2=2^{u_1+\dots+u_4}\prod_{i=1}^4\cos^2(\theta_i-y_{i+1})\,(1+O(2^{-\ell}\rho^{-3})),\qquad |Bx-y_1|\le C2^{-\ell}/\rho .$$
In particular $2^{4\ell}(\rho/4)^8\le|Be_x|^2\le2^{4\ell+12}$.

*Proof.* Let $x_4=x$, $x_{i-1}=B_ix_i$, so $x_0=Bx$. Since $|\cos(\theta_4-x_4)|=|\sin(x_4-\theta_4^\perp)|\ge\rho/2$, (1.4) gives $|x_3-y_4|\le2\cdot2^{-\ell}/\rho$. Hence $|\cos(\theta_3-x_3)|\ge\rho/2-2\cdot2^{-\ell}/\rho\ge\rho/4$, so $|x_2-y_3|\le4\cdot2^{-\ell}/\rho$, and in the same way $|x_{i-1}-y_i|\le4\cdot2^{-\ell}/\rho$ for all $i$. By (1.2) $|B_ie_{x_i}|^2=2^{u_i}\cos^2(\theta_i-x_i)+2^{-u_i}\sin^2(\theta_i-x_i)=2^{u_i}\cos^2(\theta_i-y_{i+1})(1+O(2^{-\ell}\rho^{-3}))$, and $|Be_x|^2=\prod_i|B_ie_{x_i}|^2$. $\square$

**Proposition 5.2.** Let $\ell\le N$ and let $B_1,\dots,B_4$ be independent level-$\ell$ words. Let $w$ be a real traceless matrix with $\|w\|=1$, $x\in\mathbb T$, $Z\in\mathbb R\setminus\{0\}$, $S=\log|Z|+4\ell$. If $C\le S\le\ell/10$ and $2^{-S/100}\le\rho\le\frac1{10}$, then
$$\Big|\mathbb E\big[\Xi(B,x)^2e^{iZ|Be_x|^2p_w(Bx)}\big]\Big|\lesssim\rho^{1/4}.$$

*Proof.* *Step 1: reduction to a product phase.* Note $|p_w|\le1$, $|p_w'|\le2$. By Lemma 5.1, on $\{\Xi(B,x)\ne0\}$
$$Z|Be_x|^2p_w(Bx)=X+O\big(|Z|2^{4\ell+12}2^{-\ell}\rho^{-3}\big),\qquad X:=Z\,2^{u_1+\dots+u_4}\prod_{i=1}^4\cos^2(\theta_i-y_{i+1})\,p_w(y_1),\quad y_5:=x,$$
and the error is $\le C2^{S-\ell+3S/100}\le C2^{-\ell/2}\le C\rho$. Next, $p_w(y)=c_0+A\cos(2y-\varphi)$ with $c_0^2+A^2=\frac12\|w\|_{HS}^2\ge\frac12$. If $|A|\le\frac14$ then $|p_w|>\frac25$; if $|A|>\frac14$ then $\{|p_w|\le2\rho\}$ is contained in two arcs of length $C\sqrt\rho$. So by Lemma 4.1 $\mathbb P(|p_w(y_1)|\le2\rho)\lesssim\rho^{1/4}$. Therefore it suffices to bound, for both choices of the sign,
$$\mathsf T_\pm=\mathbb E\big[\Xi(B,x)^2\kappa(p_w(y_1))\mathbf 1\{\pm p_w(y_1)>0\}e^{iX}\big].$$
On the support, $X$ has a constant sign $\sigma\in\{1,-1\}$ and $2^{0.91S}\le2^S\rho^9\le|X|\le2^{S+12}$.

*Step 2: Mellin transform.* Let $a=0.9S\ln2$, $b_*=(S+13)\ln2$, and let $\chi\in C_c^\infty((a,b_*))$, $0\le\chi\le1$, $\chi=1$ on $[0.91S\ln2,(S+12)\ln2]$, $\chi$ monotone on both sides, $|\chi'|+|\chi''|\le C$. Put $\mathsf g(s)=e^{i\sigma e^s}\chi(s)$, $\hat{\mathsf g}(\omega)=\int\mathsf g(s)e^{-i\omega s}ds$. Then $e^{iX}=\mathsf g(\ln|X|)$ on the support, so
$$\mathsf T_\pm=\frac1{2\pi}\int_{\mathbb R}\hat{\mathsf g}(\omega)\mathsf T_\pm(\omega)d\omega,\qquad\mathsf T_\pm(\omega)=\mathbb E\big[\Xi(B,x)^2\kappa(p_w(y_1))\mathbf 1\{\pm p_w(y_1)>0\}|X|^{i\omega}\big].$$
The phase $\varphi(s)=\sigma e^s-\omega s$ of $\hat{\mathsf g}(\omega)$ has $\varphi'=\sigma e^s-\omega$, $|\varphi''|=|\varphi'''|=e^s$. We have
$$|\hat{\mathsf g}(\omega)|\le\begin{cases}Ce^{-a/2}&\text{for all }\omega,\\ Ce^{-a}&\text{if }|\omega|\le\frac12e^a,\\ CS\,\omega^{-2}&\text{if }|\omega|\ge2e^{b_*}.\end{cases} \tag{5.2}$$
The first line is van der Corput's second derivative test ($|\varphi''|\ge e^a$). In the second case $|\varphi'|\ge\frac12e^s$, and one integration by parts gives $|\hat{\mathsf g}|\le\int|(\chi/\varphi')'|ds\le\int(2|\chi'|e^{-s}+4\chi e^{-s})ds\le Ce^{-a}$. In the third case $|\varphi'|\ge\frac12|\omega|\ge e^s$, and two integrations by parts give $C(b_*-a)\omega^{-2}$, since every derivative which falls on $1/\varphi'$ costs at most a constant factor.

*Step 3: $|\mathsf T_\pm(\omega)|\lesssim|\omega|^{-1}$ for $1\le|\omega|\le2^{\ell/2}$.* Let $k_\omega(s)=\kappa(\cos s)^2|\cos s|^{2i\omega}$, a smooth function on $\mathbb T$. Its Fourier coefficients are $\int_{-\pi/2}^{\pi/2}\kappa(\cos s)^2e^{i(2\omega\ln\cos s-2ks)}ds$; the second derivative of the phase is $-2\omega/\cos^2s$, of modulus $\ge2|\omega|$, and the amplitude is bounded by 1 and has total variation $2$. By van der Corput's test
$$\sup_{k\in\mathbb Z}|\hat k_\omega(k)|\le C|\omega|^{-1/2} . \tag{5.3}$$
Let $\kappa_1,\kappa_2$ be complex measures on $\mathbb T$ dominated in modulus by $\delta\,\text{law}(\theta_{B_1})$ and $\text{law}(y_{B_1})$, $\delta\le1$. We claim that for $1\le|\omega|\le2^{\ell/2}$
$$\Big|\iint k_\omega(\theta-y)d\kappa_1(\theta)d\kappa_2(y)\Big|\lesssim\delta|\omega|^{-1/2}. \tag{5.4}$$
Indeed, as $|k_\omega'|\le C(1+|\omega|)/\rho$, replacing $\kappa_i$ by $\kappa_i*\mathsf b_\ell$ changes the integral by at most $C\delta(1+|\omega|)2^{-\ell}/\rho\le C\delta2^{-\ell/2}/\rho\le C\delta|\omega|^{-1/2}\,2^{-\ell/4}/\rho\leq C\delta|\omega|^{-1/2}$, and by Plancherel and (5.3) the new integral is at most $\sup_k|\hat k_\omega(k)|\,\|\kappa_1*\mathsf b_\ell\|_2\|\kappa_2*\mathsf b_\ell\|_2$, where $\|\kappa_1*\mathsf b_\ell\|_2^2\le C\delta^2\mathcal E_\ell(\text{law}(\theta_{B_1}))\lesssim\delta^2$ and $\|\kappa_2*\mathsf b_\ell\|_2^2\lesssim1$ by Lemma 1.4(3) and Lemma 4.1.

Now write
$$\mathsf T_\pm(\omega)=\mathbb E\big[\phi_1(B_1)k_\omega(\theta_1-y_2)\phi_2(B_2)k_\omega(\theta_2-y_3)\phi_3(B_3)k_\omega(\theta_3-y_4)\phi_4(B_4)\big],\qquad|\phi_i|\le1,$$
with $\phi_1(B_1)=|Z|^{i\omega}2^{i\omega u_1}\kappa(p_w(y_1))\mathbf 1\{\pm p_w(y_1)>0\}|p_w(y_1)|^{i\omega}$, $\phi_2=2^{i\omega u_2}$, $\phi_3=2^{i\omega u_3}$, $\phi_4=2^{i\omega u_4}k_\omega(\theta_4-x)$. Fix $B_3,B_4$ and integrate over $B_1,B_2$: this is an integral as in (5.4), where $\kappa_1$ is the law of $\theta_1$ weighted by $\phi_1(B_1)$, $\kappa_2$ is the law of $y_2$ weighted by $\phi_2(B_2)k_\omega(\theta_2-y_3)$, and $\delta=1$. So the partial expectation is a function $\Theta(y_3)$ with $\sup|\Theta|\lesssim|\omega|^{-1/2}$. Then $\mathsf T_\pm(\omega)=\mathbb E[\Theta(y_3)\phi_3(B_3)k_\omega(\theta_3-y_4)\phi_4(B_4)]$ is again of the form (5.4) with $\delta=\sup|\Theta|$ (if $\sup|\Theta|\le1$; note $|\Theta|\le1$ always). Hence $|\mathsf T_\pm(\omega)|\lesssim|\omega|^{-1}$.

*Step 4: conclusion.* $|\mathsf T_\pm(\omega)|\le1$ for all $\omega$, and $2e^{b_*}=2^{S+14}\le2^{\ell/2}$. By (5.2) and Step 3
$$|\mathsf T_\pm|\lesssim\int_{|\omega|\le1}e^{-a}d\omega+\int_{1\le|\omega|\le\frac12e^a}\frac{e^{-a}}{|\omega|}d\omega+\int_{\frac12e^a\le|\omega|\le2e^{b_*}}\frac{e^{-a/2}}{|\omega|}d\omega+\int_{|\omega|\ge2e^{b_*}}\frac S{\omega^2}d\omega\lesssim S\,2^{-0.45S}\lesssim\rho .\qquad\square$$

## 6. Local smoothing

Let $C_2:=2000$. For an integer $t\ge1$ put $D=\lceil t/C_2\rceil$ and $\ell=\lfloor t/8\rfloor$.

**Proposition 6.1.** Assume $C_7\ge C_6$ in (4.1). Let $t$ be an integer with $C\le t\le N/2$, and let $R\ge1$, $\Lambda\ge0$, $\log R\le D/1000$. Let $h_1$ be such that $h_1\ge D$ and $N-h_1\in[t+1.9D,\,t+2.6D]$, and let $g\in SL_2(\mathbb R)$, $h_1\le u(g)\le h_1+3$. Let $\Delta,B,x'$ be independent, where $x'\sim\nu$, $B=B_1B_2B_3B_4$ is a product of four independent level-$\ell$ words and $\Delta$ is a random real $2\times2$ matrix with
$$\det(1+\Delta)=1,\qquad\|\Delta\|\le2R2^{-t},\qquad\sup_{\Delta_0}\mathbb P\big(\|\Delta-\Delta_0\|\le2^{-t-D}/R\big)\le2^{8-\Lambda} . \tag{6.1}$$
Let $\mu$ be the law of $(1+\Delta)Bx'$. Then for all integers $-1\le k\le D/40$
$$\big\|g_*(\chi_k^g\mu)*\beta_N\big\|_2^2\lesssim2^{h_1-2k}\,2^{-c\min(\Lambda,D)} .$$

The rest of this section is the proof. "$t\ge C$" allows us to assume $D\ge C$. We fix $\rho:=2^{-D/1000}$ in (5.1), write $\theta^\perp=\theta_g^\perp$, $\chi=\chi_k^g$, $\mathsf A=\{2^{-k-1}\le|x-\theta^\perp|\le2^{1-k}\}$ and $\mathsf A^+=\{2^{-k-2}\le|x-\theta^\perp|\leq 2^{2-k}\}$. On $\mathsf A^+$
$$c2^{-h_1+2k}\le g'\le C2^{-h_1+2k},\qquad|(\ln g')'|\le C2^k . \tag{6.2}$$
For $\|\Delta\|$ as in (6.1) and $z\in\mathbb T$, $|(1+\Delta)z-z|\le4\|\Delta\|\le2^{-t+D/400}$, much less than $2^{-k}$. If $\kappa\geq 0$ is a measure supported in $\mathsf A$, then, for each fixed $\Delta$,
$$\mathcal E_N\big((g(1+\Delta))_*\kappa\big)\le C2^{h_1-2k}\mathcal E_{N-h_1+2k}(\kappa),\qquad N-h_1+2k\le t+2.7D\le\tfrac34N . \tag{6.3}$$
This is proved as Lemma 4.2(b): $1+\Delta$ maps $\mathsf A$ into $\mathsf A^+$ and changes distances at most by a constant factor. If $k\ge2$, the two arcs of $\mathsf A^+$ lie in different half circles bounded by $\theta^\perp$ and $\theta_g$, and each of them is treated separately. If $k\le1$, then $g'\ge c2^{-h_1}$ on the whole arc $\{|x-\theta^\perp|\ge2^{-k-2}\}\supset\mathsf A^+$, which $g$ maps onto an arc of length $\le C2^{-h_1}<\frac\pi2$ (recall $h_1\ge D\ge C$), so no splitting is necessary.

### 6.1 Decomposition

With $z=Bx'$, $z\sim\nu$ is independent of $\Delta$. Let $W$ be as in Lemma 4.4, let $\Psi\in C^\infty([0,\infty))$, $\Psi=1$ on $[0,1]$, $\Psi=0$ on $[2,\infty)$, $0\le\Psi\le1$, and let $Y\ge1$ be a parameter. Write
$$\chi((1+\Delta)z)=\underbrace{\chi((1+\Delta)z)-\chi(z)}_{\text{(o)}}+\underbrace{\chi(z)\big(1-\Psi(\tfrac{W(z)}Y)\big)}_{\text{(irr)}}+\underbrace{\chi(z)\Psi(\tfrac{W(z)}Y)(1-\Xi(B,x'))}_{\text{(bad)}}+\underbrace{\chi(z)\Psi(\tfrac{W(z)}Y)\Xi(B,x')}_{\text{(main)}}$$
and let $\varpi_{o},\varpi_{irr},\varpi_{bad},\varpi_{main}$ be the corresponding parts of $g_*(\chi\mu)$, i.e. the laws of $g(1+\Delta)z$ with these weights.

**(o)** The weight is at most $C2^k2^{-t+D/400}\le2^{-t/2}$ in modulus and vanishes unless $z\in\mathsf A^+$. By Lemma 1.4(3), (6.3) for $\mathsf A^+$ in place of $\mathsf A$ (same proof, with the shell $\{2^{-k-3}\le|x-\theta^\perp|\le2^{3-k}\}$ in place of $\mathsf A^+$ and the cases $k\ge3$, $k\le2$) and (4.3), $\|\varpi_o*\beta_N\|_2^2\lesssim2^{-t}2^{h_1-2k}$.

**(irr)** $\varpi_{irr}$ is dominated by the law of $g(1+\Delta)z$ restricted to $\{z\in\mathsf A,W(z)>Y\}$. By Lemma 1.4(3), (6.3), Lemma 1.4(1) and Lemma 4.4, $\|\varpi_{irr}*\beta_N\|_2^2\lesssim2^{h_1-2k}Y^{-1/4}$.

**(bad)** We claim $\|\varpi_{bad}*\beta_N\|_2^2\lesssim2^{h_1-2k}\rho$. By (6.3) this follows from

**Lemma 6.2.** Let $\mathrm{bad}=\{\Xi(B,x')<1\}$. If $n+6\ell\le N$, then $\mathcal E_n(\text{law}(Bx';\mathrm{bad}))\lesssim\rho$.

(Here $n=N-h_1+2k\le t+2.7D$ and $6\ell\le\frac34t$, so $n+6\ell\le2t\le N$.)

*Proof.* We first note two consequences of Lemma 4.2(c), applied to $g_\omega=$ a level-$\ell$ word $B_*$, $h=\ell$: then $\mathcal E_\ell(\rho_P)\lesssim1$ by Lemma 4.1. Let $\mu_{B_*}$ be measures depending on $B_*$ with $\mathcal E_{n''}(\mu_{B_*})\le M$, $n''=\max(n',\ell)+\ell\le N$. All shells $k\le k_\ell=\ell$ satisfy $\max(n',\ell)-\ell+2k\le n''$. Summing the square roots of the bounds in Lemma 4.2(c) over $k$ (its proof gives the statement with $n''$ in place of $N$ on the right side),
$$\mathcal E_{n'}\Big(\mathbb E\,(B_*)_*\mu_{B_*}\Big)\lesssim M,\qquad\text{and}\qquad\mathcal E_{n'}\Big(\mathbb E\,(B_*)_*\mu_{B_*}\Big)\lesssim rM\ \text{ if }\operatorname{supp}\mu_{B_*}\subset B(\theta_{B_*}^\perp,r)\ \text{for all }B_*, \tag{6.4}$$
for $r\ge2^{-\ell}$, because then only the shells with $2^{-k}\le Cr$ occur.

The event bad is contained in the union of $\mathrm{bad}_i=\{|\cos(\theta_i-y_{i+1})|<2\rho\}$, $i=1,2,3$, and $\mathrm{bad}_4=\{|\cos(\theta_4-x')|<2\rho\}$. On $\mathrm{bad}_4$, $|x'-\theta_4^\perp|\le4\rho$. By the second part of (6.4) for $B_*=B_4$, and then by the first part for $B_*=B_3,B_2,B_1$, $\mathcal E_n(\text{law}(Bx';\mathrm{bad}_4))\lesssim\rho\,\mathcal E_N(\nu)\lesssim\rho$. Let $i\le3$, let $x''=B_{i+2}\cdots B_4x'\sim\nu$ ($x''=x'$ if $i=3$), $z'=B_{i+1}x''\sim\nu$ and $\mathsf R=\{|x''-\theta_{i+1}^\perp|\le2^{-\ell}/\rho\}$. Outside $\mathsf R$, $|z'-y_{i+1}|\le\rho$ by (1.4), so on $\mathrm{bad}_i\setminus\mathsf R$ we have $|z'-\theta_i^\perp|\le5\rho$; since $z'\sim\nu$ is independent of $B_i$, (6.4) for $B_*=B_i$ gives $\mathcal E(\text{law}(B_iz';\mathrm{bad}_i\setminus\mathsf R))\lesssim\rho$. On $\mathsf R$, the second part of (6.4) for $B_*=B_{i+1}$ gives $\mathcal E(\text{law}(z';\mathsf R))\lesssim2^{-\ell}/\rho$, and the first part for $B_i$ gives the same for $B_iz'$. Applying the first part of (6.4) for $B_{i-1},\dots,B_1$, and since $2^{-\ell}/\rho\le\rho$, we get the claim. At most five steps are made, and each raises the scale from $n'$ to $\max(n',\ell)+\ell$. $\square$

### 6.2 The main part: Cauchy–Schwarz

Let $Q=gB$, $\Gamma=\Gamma_{\Delta,B}=B^{-1}(1+\Delta)B$, so $g(1+\Delta)Bx'=Q\Gamma x'$, and
$$\omega_B(x')=\chi(Bx')\Psi(W(Bx')/Y)\,\Xi(B,x'),\qquad U_B(x)=Q'(x)\,\mathbb E_\Delta\int\omega_B(x')\beta_N(Qx-Q\Gamma x')d\nu(x') .$$
Then $(\varpi_{main}*\beta_N)(y)=\mathbb E_B\big[(Q^{-1})'(y)\,U_B(Q^{-1}y)\big]$, and by the Cauchy–Schwarz inequality
$$\|\varpi_{main}*\beta_N\|_2^2\le\sup_{y}\big\{\mathbb E_B(Q^{-1})'(y):U_{B}(Q^{-1}y)\ne0\text{ for some }B\big\}\cdot\mathbb E_B\int|U_B|^2dx . \tag{6.5}$$

*The supremum.* Let $U_B(Q^{-1}y)\ne0$. Then there are $\Delta$ and $z'=Bx'\in\mathsf A$ with $W(z')\le2Y$ and $|y-g(1+\Delta)z'|\le2^{-N}$. Let $z=g^{-1}y$. By (6.2), and since $2^{-N}\le2^{-t-1.9D-h_1}$ is much less than $2^{-h_1+k}$, $|z-(1+\Delta)z'|\le C2^{-N+h_1-2k}\le2^{-t}$; so $|z-z'|\le2^{-t+D/200}$ and by Lemma 4.4 $W(z)\le W(z')\exp(2^{4\ell+12}2^{-t+D/200})\le4Y$. Since $\mathbb E_B(Q^{-1})'(y)=(g^{-1})'(y)W(z)$, the supremum in (6.5) is at most $C2^{h_1-2k}Y$.

### 6.3 The main part: linearisation

Let $\mathcal J$ be a partition of $\mathbb T$ into arcs $J$ of length between $\frac122^{-4D}$ and $2^{-4D}$, $x_J\in J$, and $J^*$ the $2^{-4D}$-neighbourhood of $J$; $\mathcal J$ and the points $x_J$ do not depend on $B$. Now fix $B$ and let $\mathcal J_B=\{J:\omega_B\not\equiv0\text{ on }J\}$. Let $J\in\mathcal J_B$.

*(i) Derivatives.* For $x\in J^*$ we have $|\cos(\theta_4-x)|\ge\rho/2$, so Lemma 5.1 gives $2^{4\ell-D/100}\le|Be_x|^2\le2^{4\ell+12}$. Hence $2^{-4\ell-12}\le B'\le2^{-4\ell+D/100}$ and $|(\ln B')'|\le2\|B\|/|Be_x|\le2^{D/90}$ on $J^*$. Also $Bx\in\mathsf A^+$ for $x\in J^*$, and by (6.2)
$$c2^{-h_1+2k-4\ell-12}\le Q'\le C2^{-h_1+2k-4\ell+D/100},\qquad|(\ln Q')'|\le2^{D/80}\qquad\text{on }J^* .$$
Put $r_J=2^{-N}/Q'(x_J)$ and $r_*=2^{-(N-h_1)-2k+4\ell}$. So $c2^{-D/100}r_*\le r_J\le Cr_*$, and $r_*\le2^{-t/2}$.

*(ii) Displacements.* Let $a(x')=a_{\Delta,B}(x')=\Gamma x'-x'$. One has $(1+\Delta)z-z=p_\Delta(z)+O(\|\Delta\|^2)$ and, by Taylor's formula and $|(B^{-1})''|\le2^{u(B)}(B^{-1})'\le2^{2(4\ell+12)}$, for all $x'$
$$a(x')=|Be_{x'}|^2\,p_\Delta(Bx')+O\big(2^{8\ell}\|\Delta\|^2\big)=|Be_{x'}|^2p_\Delta(Bx')+O(R^22^{-t}),\qquad|a(x')|\le2^{-t/2+D/400}, \tag{6.6}$$
because $8\ell\le t$. Moreover $\ln\Gamma'(x')=\ln(1+\Delta)'(Bx')+\ln(B^{-1})'((1+\Delta)Bx')-\ln(B^{-1})'(Bx')$, so $|a'|=|\Gamma'-1|\le C2^{4\ell}\|\Delta\|\le C2^{4\ell-t}R$.

*(iii) Freezing at $x_J$.* Let $x'\in J$ with $\omega_B(x')\neq0$. If $|Qx-Q\Gamma x'|\le2^{-N}$ or $|x-x'-a(x_J)|\le r_J$, then $x\in J^*$ by (i) and (ii), and by the mean value theorem $2^N(Qx-Q\Gamma x')=(1+O(2^{-3.9D}))\,(x-x'-a(x'))/r_J$. Further
$$\frac{|a(x')-a(x_J)|}{r_J}\le C2^{-4D}2^{4\ell-t}R\cdot2^{D/100}2^{(N-h_1)+2k-4\ell}\le C2^{-4D+2.6D+D/20+D/100+D/1000}\le2^{-1.3D} .$$
On $J$ also $Q'=Q'(x_J)(1+O(2^{-3.9D}))$ and $\omega_B(x')=\omega_B(x_J)+O(2^{-3.9D})$: the derivatives of $\chi(Bx')$, $\Psi(W(Bx')/Y)$, $\kappa(\cos(\theta_4-x'))$ are at most $C2^{k-4\ell+D/100}$, $C2^{4\ell+12}\cdot2^{-4\ell+D/100}$ (Lemma 4.4) and $C/\rho$. Since $2^N Q'(x_J)=1/r_J$, we get for the part $U_{B,J}$ of $U_B$ which comes from $x'\in J$
$$U_{B,J}(x)=\omega_B(x_J)\,\mathbb E_\Delta\int_J\frac1{r_J}\beta\Big(\frac{x-x'-a_{\Delta,B}(x_J)}{r_J}\Big)d\nu(x')+O\Big(2^{-1.2D}\,\mathbb E_\Delta\int_J\frac1{r_J}\mathbf 1\{|x-x'-a_{\Delta,B}(x_J)|\le r_J\}d\nu(x')\Big),$$
and $U_{B,J}$ is supported in $J^*$. By Minkowski's inequality (in $\Delta$), translation invariance and Lemma 1.4(3), the square of the $L^2$ norm of the error term is $\le C2^{-2.4D}\mathcal E_{\log(1/r_J)}(\nu|_J)\le C2^{-2.4D}\mathcal E_N(\nu|_J)$, as $\log(1/r_J)\le t+2.7D+C\le N$. The sum over $J$ is at most $C2^{-2.4D}\mathcal E_N(\nu)\lesssim2^{-2.4D}$. Since the arcs $J^*$ have bounded overlap, Plancherel's formula on $\mathbb R$ gives, with $\hat\nu_J(\zeta)=\int_Je^{-i\zeta x}d\nu(x)$ and $\hat\beta(\xi)=\int\beta(s)e^{-i\xi s}ds$,
$$\mathbb E_B\int|U_B|^2dx\lesssim2^{-2.4D}+\mathbb E_B\sum_{J\in\mathcal J_B}\omega_B(x_J)^2\int_{\mathbb R}|\hat\beta(r_J\zeta)|^2\,\big|\mathbb E_\Delta e^{-i\zeta a_{\Delta,B}(x_J)}\big|^2\,|\hat\nu_J(\zeta)|^2d\zeta . \tag{6.7}$$

### 6.4 The main part: frequencies

By (1.6) (in its form on $\mathbb R$) $\mathbf 1\{|\zeta|\le Z_0\}\le4|\hat{\mathsf b}(\zeta/Z_0)|^2$; so for $Z_0\ge1$
$$\sum_J\int_{|\zeta|\le Z_0}|\hat\nu_J(\zeta)|^2d\zeta\le C\sum_J\mathcal E_{\log Z_0}(\nu|_J)\le C\mathcal E_{\log Z_0}(\nu)\lesssim\max(1,Z_02^{-N}) . \tag{6.8}$$
Moreover $|\hat\beta(\xi)|\le C\min(|\xi|,|\xi|^{-2})$. Let $Z_\pm=r_*^{-1}2^{\pm D/5}$. Then $\log Z_+=(N-h_1)+2k-4\ell+\frac D5\leq N$.

*Low frequencies $|\zeta|\le Z_-$:* $|\hat\beta(r_J\zeta)|^2\le C(r_*Z_-)^2=C2^{-2D/5}$, contribution $\lesssim2^{-2D/5}$. *High frequencies:* for $2^iZ_+\le|\zeta|\le2^{i+1}Z_+$, $i\ge0$, $|\hat\beta(r_J\zeta)|^2\le C(2^{-D/100}2^{D/5+i})^{-4}$; by (6.8) the sum over $i$ is $\lesssim2^{-D/2}$. *Middle frequencies $Z_-\le|\zeta|\le Z_+$:* as $\omega_B(x_J)^2\le\Xi(B,x_J)^2$, the contribution is
$$\lesssim\mathsf S:=\sup_{x\in\mathbb T,\ Z_-\le|\zeta|\le Z_+}\mathbb E_B\Big[\Xi(B,x)^2\big|\mathbb E_\Delta e^{-i\zeta a_{\Delta,B}(x)}\big|^2\Big] .$$
Let $\Delta'$ be an independent copy of $\Delta$ and $w=\Delta-\Delta'$. By (6.6) $a_{\Delta,B}(x)-a_{\Delta',B}(x)=|Be_x|^2p_w(Bx)+O(R^22^{-t})$ and $Z_+R^22^{-t}\le2^{-t/4}$. Hence
$$\mathsf S\le\sup_{x,\zeta}\mathbb E_{\Delta,\Delta'}\Big|\mathbb E_B\big[\Xi(B,x)^2e^{-i\zeta|Be_x|^2p_w(Bx)}\big]\Big|+C2^{-t/4} .$$
By (6.1) $\|w\|\le2^{-t-D}/R$ has probability at most $2^{8-\Lambda}$. Suppose $\|w\|>2^{-t-D}/R$. From $\det(1+\Delta)=1$ we get $|\operatorname{tr}\Delta|=|\det\Delta|\le\|\Delta\|^2$, so $|\operatorname{tr}w|\le8R^22^{-2t}\le\frac14\|w\|$, and $w_0=w-\frac12(\operatorname{tr}w)1$ satisfies $\frac12\|w\|\le\|w_0\|\le2\|w\|$ and $p_w=p_{w_0}$. We apply Proposition 5.2 with $w_0/\|w_0\|$ and $Z=-\zeta\|w_0\|$. Here $S=\log|\zeta|+\log\|w_0\|+4\ell$, and
$$S\ge(N-h_1)+2k-\tfrac D5-t-D-\log R-1\ge0.6D,\qquad S\le(N-h_1)+2k+\tfrac D5-t+\log R+4\le3D ;$$
since $D\le t/2000+1$, $3D\le\ell/10$, and $\rho=2^{-D/1000}\ge2^{-S/100}$. So the inner expectation is $\lesssim\rho^{1/4}$. Altogether $\mathsf S\lesssim2^{-\Lambda}+2^{-D/4000}$, and
$$\mathbb E_B\int|U_B|^2dx\lesssim2^{-\min(\Lambda,D)/4000},\qquad\|\varpi_{main}*\beta_N\|_2^2\lesssim2^{h_1-2k}\,Y\,2^{-\min(\Lambda,D)/4000}.$$
With $Y=2^{\min(\Lambda,D)/8000}$ and the bounds for the parts (o), (irr), (bad), Proposition 6.1 follows with $c=1/32000$. $\square$

## 7. Windows in which words carry information, and repeated attempts

In this section $c_0,K$ are the constants of Proposition 3.1, $\eta=17\sqrt\lambda$ (Lemma 1.1), $C_2=2000$, and all constants are absolute.

### 7.1 Good blocks

For $j\in\mathbb Z$ let $\mathcal D_j$ be the partition of $\mathbb R^{2\times2}=\mathbb R^4$ into half-open cubes of side $2^{-j}$ (nested partitions), $\mathcal D_j(V)$ the cube containing $V$. For a word $V$ of length $m$ let $I_j(V)=-\log\mathsf P_m(\mathcal D_j(V))$, a nondecreasing function of $j$. Let $\mathsf R_m=\lambda^{-1}2^{\eta m}$, so $\|V\|\le\mathsf R_m$ for words of length $m$. Let $c_2=c_0/32$, let $K'\ge K+1$ be an integer, and $j_m=\lceil c_2m\rceil$, $T_m=K'm^4$.

There is an absolute constant $C_4$ such that if $\eta\le1/C_4$ and $m\ge C_4\mathcal L$, then:

* $I_{T_m}(V)\ge2c_0m$ for all words $V$ of length $m$ (Proposition 3.1: a cube of side $2^{-T_m}$ lies in a ball of radius $2^{-Km^4}$);
* $\mathsf P_m\{I_{j_m}\ge c_0m\}\le2^{-c_0m/2}$, because the ball of radius $\mathsf R_m$ is met by at most $(4\mathsf R_m2^{j_m}+2)^4\le2^{4(c_2m+\eta m+\mathcal L+4)}\le2^{c_0m/2}$ cubes of $\mathcal D_{j_m}$, and those with $\mathsf P_m\le2^{-c_0m}$ have total mass at most $2^{c_0m/2-c_0m}$.

*Windows.* Let $t_0=1$, $D_a=\lceil t_a/C_2\rceil$, $t_{a+1}=t_a+D_a$ ($a\ge0$). For $m\geq C_4\mathcal L$ let $\mathcal A_m$ be the set of $a$ with $[t_a,t_{a+1}]\cap[j_m,T_m]\ne\emptyset$ and $t_a<T_m$. The windows with $a\in\mathcal A_m$ cover $[j_m,T_m]$; since $t_{a+1}\ge(1+\frac1{C_2})t_a$ and $T_m/j_m\le Cm^3$, $|\mathcal A_m|\le C_3\log m$; and for $a\in\mathcal A_m$
$$\tfrac12c_2m\le t_a\le K'm^4 . \tag{7.1}$$
Put
$$\Lambda_m=\frac{c_0m}{2C_3\log m},\qquad\mathcal G_{m,a}=\{V:I_{t_a+D_a}(V)-I_{t_a}(V)\ge2\Lambda_m\},$$
$$\mathrm{Succ}_{m,a}=\{V\in\mathcal G_{m,a}:\ \mathsf P_m(\mathcal G_{m,a}|\mathcal D_{t_a}(V))\ge2^{-\Lambda_m}\},\qquad\pi_{m,a}=\mathsf P_m(\mathrm{Succ}_{m,a}).$$

**Lemma 7.1.** Let $\eta\le1/C_4$, $m\ge C_4\mathcal L$, $m\geq C_4$. (a) $\sum_{a\in\mathcal A_m}\pi_{m,a}\ge\frac12$. (b) Let $\mathsf C\in\mathcal D_{t_a}$ with $\mathsf P_m(\mathsf C\cap\mathrm{Succ}_{m,a})>0$. Then $\mathsf C\cap\mathrm{Succ}_{m,a}=\mathsf C\cap\mathcal G_{m,a}$ and $\mathsf P_m(\mathsf q\,|\,\mathsf C\cap\mathrm{Succ}_{m,a})\le2^{-\Lambda_m}$ for all $\mathsf q\in\mathcal D_{t_a+D_a}$.

*Proof.* (a) If $I_{j_m}(V)<c_0m$, then $\sum_{a\in\mathcal A_m}(I_{t_{a+1}}(V)-I_{t_a}(V))\ge I_{T_m}(V)-I_{j_m}(V)>c_0m$, so $V\in\mathcal G_{m,a}$ for some $a\in\mathcal A_m$. Moreover $\mathsf P_m(\mathcal G_{m,a}\setminus\mathrm{Succ}_{m,a})\le2^{-\Lambda_m}$. So $\sum_a\pi_{m,a}\ge1-2^{-c_0m/2}-C_3(\log m)2^{-\Lambda_m}\ge\frac12$ for $m\geq C_4$. (b) The first claim is clear. If $\mathsf q\subset\mathsf C$ contains a word of $\mathcal G_{m,a}$, then $\mathsf P_m(\mathsf q)\le2^{-2\Lambda_m}\mathsf P_m(\mathsf C)$, while $\mathsf P_m(\mathsf C\cap\mathcal G_{m,a})\ge2^{-\Lambda_m}\mathsf P_m(\mathsf C)$. $\square$

### 7.2 The attempts

Let $N\ge N_1=\lceil\mathcal L^{40}\rceil$. Let $l_+$ be the largest integer with $3K'2^{4l_+}\le N$ and $l_-=\lceil l_+/2\rceil$. We use block lengths $m\in\mathcal M=\{2^l:l_-\le l\le l_+\}$; so $m\ge cN^{1/8}\ge c\mathcal L^5$, and for small $\lambda$ Lemma 7.1 applies to all $m\in\mathcal M$. By (7.1), if $m\in\mathcal M$ and $a\in\mathcal A_m$,
$$t_a\le N/3,\qquad t_a+2.5D_a\le N/2,\qquad D_a\ge t_a/C_2\ge\frac{c_2m}{2C_2} . \tag{7.2}$$
Let $\mathrm{cost}(m)=2\eta m+2\mathcal L+10$. For small $\lambda$ (as $\eta\to0$ and $m\ge c\mathcal L^5$)
$$\mathrm{cost}(m)\le10^{-5}D_a\qquad(m\in\mathcal M,\ a\in\mathcal A_m). \tag{7.3}$$
For every $a\in\bigcup_{m\in\mathcal M}\mathcal A_m$ choose $m(a)\in\mathcal M$ with $a\in\mathcal A_{m(a)}$ which maximises $\pi_{m,a}/\mathrm{cost}(m)$. The intervals
$$\mathsf H_a=[N-t_a-2.5D_a,\,N-t_a-2D_a]\subset[N/2,N]$$
are pairwise disjoint, because $t_{a+1}+2D_{a+1}\ge t_a+3D_a$. In $\mathsf H_a$ we place $q_a=\lfloor\frac12D_a/\mathrm{cost}(m(a))\rfloor$ consecutive intervals $[h,h+\mathrm{cost}(m(a))]$. Let $h_1<h_2<\dots<h_{\mathsf Q}$ be the left end points of all these intervals for all $a$, $a_i$ the index of the window to which $h_i$ belongs, $m_i=m(a_i)$, and $h_{\mathsf Q+1}=h_{\mathsf Q}+\mathrm{cost}(m_{\mathsf Q})$. Then $\mathsf Q\le N$, $h_{i+1}\ge h_i+\mathrm{cost}(m_i)$ and all $h_i\in[N/2,N]$.

*The $i$-th attempt* uses the block $V_i=g_{\tau(h_i)+1}\cdots g_{\tau(h_i)+m_i}$; it is *successful* if $V_i\in\mathrm{Succ}_{m_i,a_i}$. By Lemma 1.1, for every initial piece $V'$ of $V_i$, $u(G_{\tau(h_i)}V')\le h_i+3+2\log\mathsf R_{m_i}<h_i+\mathrm{cost}(m_i)\le h_{i+1}$. Hence
$$\tau(h_{i+1})>\tau(h_i)+m_i\quad\text{surely,} \tag{7.4}$$
the success of the $i$-th attempt is an event in $\mathcal F_{\tau(h_{i+1})}$, and conditionally on $\mathcal F_{\tau(h_i)}$ it has probability $\pi_i:=\pi_{m_i,a_i}$.

**Lemma 7.2.** $\displaystyle\sum_{i=1}^{\mathsf Q}\pi_i\ge c\,\min\Big(\frac{\log N}\eta,\ \frac{N^{3/16}}{\mathcal L}\Big).$

*Proof.* By (7.3) $q_a\ge\frac14D_a/\mathrm{cost}(m(a))$. Let $c_4=c_2/(4C_2)$ and $w_m(a)=c_4m/D_a$ if $m\in\mathcal M$, $a\in\mathcal A_m$, and $w_m(a)=0$ otherwise. By (7.2) $m\le2C_2D_a/c_2$ if $a\in\mathcal A_m$, and since the elements of $\mathcal M$ are different powers of 2, $\sum_mw_m(a)\le1$. Therefore, by the choice of $m(a)$ and Lemma 7.1(a),
$$\sum_i\pi_i=\sum_aq_a\pi_{m(a),a}\ge\sum_a\frac{D_a}4\sum_{m}w_m(a)\frac{\pi_{m,a}}{\mathrm{cost}(m)}=\frac{c_4}4\sum_{m\in\mathcal M}\frac m{\mathrm{cost}(m)}\sum_{a\in\mathcal A_m}\pi_{m,a}\ge\frac{c_4}8\sum_{m\in\mathcal M}\frac m{\mathrm{cost}(m)} .$$
Since $\mathrm{cost}(m)\le2\eta m+4\mathcal L$, $m/\mathrm{cost}(m)\ge\min(\frac1{4\eta},\frac m{8\mathcal L})$. Let $m_*=2^{\lceil3l_+/4\rceil}\ge cN^{3/16}$. If $m_*/(8\mathcal L)\ge1/(4\eta)$ then the at least $l_+/4-1\ge c\log N$ values $m\ge m_*$ in $\mathcal M$ contribute $\ge c\log N/\eta$. Otherwise $m_*$ alone contributes $\ge m_*/(8\mathcal L)$. $\square$

## 8. The propagation theorem

**Theorem 8.1.** For every $b\ge1$ there is $\lambda_0(b)>0$ such that the following holds. Let $0<\lambda\le\lambda_0(b)$, $|E|\le2+\lambda$, $N_1=\lceil(\log(1/\lambda))^{40}\rceil$, and let $\nu$ be a stationary measure with
$$F_{N_1}(\nu)=\sup_x2^{N_1}\nu\big(B(x,2^{-N_1})\big)\le\lambda^{-b}.$$
Then $\nu$ has a density $f\in L^2(\mathbb T)$, $\|f\|_2^2\le C(F_{N_1}(\nu)+1)$ with an absolute constant $C$, and
$$\sum_{|k|>2^n}|\hat\nu(k)|^2\le\frac2n\qquad\text{for all integers }n\ge N_1 .$$

*Proof.* We show by induction that
$$\Delta_N\le\varepsilon_1N^{-2}\qquad\text{for all integers }N\ge N_1,\qquad\varepsilon_1=\lambda^{C_7}. \tag{8.1}$$
Let $N\ge N_1$ and suppose that $\Delta_j\le\varepsilon_1j^{-2}$ for $N_1\le j<N$. Then (4.1) holds, and with it all results of Sections 4–6, provided $C_7\ge C_6$. We use the attempts of Section 7.2. Let $\nu_i$ be the law of $y_\infty$ restricted to the event that the $i$-th attempt is successful and no earlier attempt is, and $\nu_{fail}$ the law of $y_\infty$ restricted to the event that no attempt is successful. So $\nu=\sum_{i\le\mathsf Q}\nu_i+\nu_{fail}$.

### 8.1 The successful part

Fix $i$ and write $h=h_i$, $t=t_{a_i}$, $D=D_{a_i}$, $m=m_i$, $\Lambda=\Lambda_m$, $R=\mathsf R_m$, $\mathrm{Succ}=\mathrm{Succ}_{m,a_i}$, $\ell=\lfloor t/8\rfloor$. Then $N-h\in[t+2D,t+2.5D]$ and by (7.3) $2\log R+10\le10^{-4}D$. Put $P=G_{\tau(h)}$ and $V=V_i$. After the time $\tau(h)+m$ we read four consecutive level-$\ell$ words $B_1,\dots,B_4$. By the strong Markov property and (1.5)
$$y_\infty=P\,V\,B\,x',\qquad B=B_1B_2B_3B_4,$$
where $P,V,B_1,\dots,B_4,x'$ are independent, $V\sim\mathsf P_m$, $x'\sim\nu$; and by (7.4) the event that no attempt before the $i$-th is successful depends on $\mathcal F_{\tau(h)}$ only. Let $P'$ be the law of $P$ restricted to this event.

For each cube $\mathsf C\in\mathcal D_t$ which meets $\mathrm{Succ}$ fix a word $V_{\mathsf C}\in\mathsf C\cap\mathrm{Succ}$, let $p_{\mathsf C}=\mathsf P_m(\mathsf C\cap\mathrm{Succ})$, and for $V\in\mathsf C\cap\mathrm{Succ}$ let $V=V_{\mathsf C}(1+\Delta_V)$. Let $\Omega$ be the set of pairs $\omega=(P,\mathsf C)$ with the measure $P'\otimes p$, $g_\omega=PV_{\mathsf C}$, and let $\mu_\omega=\mu_{\mathsf C}$ be the law of $(1+\Delta_V)Bx'$, where $V\sim\mathsf P_m(\cdot|\mathsf C\cap\mathrm{Succ})$, $B$, $x'$ are independent. Then
$$\nu_i=\int_\Omega(g_\omega)_*\mu_\omega\,d(P'\otimes p)(\omega).$$
*Condition (6.1) holds for $\Delta_V$:* $\det(1+\Delta_V)=1$; $\|\Delta_V\|\le\|V_{\mathsf C}^{-1}\|\|V-V_{\mathsf C}\|\le2R2^{-t}$; and if $\|\Delta_V-\Delta_0\|\le2^{-t-D}/R$ then $\|V-V_{\mathsf C}(1+\Delta_0)\|\le2^{-t-D}$, so $V$ lies in one of at most $3^4$ cubes of $\mathcal D_{t+D}$, and Lemma 7.1(b) applies.

Since $|u(PV_{\mathsf C})-u(P)|\le2\log R$, $\lfloor u(g_\omega)\rfloor$ takes at most $N$ values. Fix one of them and call it $h_1$ (up to (8.4) this letter has the meaning of Proposition 6.1, not that of Section 7.2), and let $\Omega_1=\{\omega:\lfloor u(g_\omega)\rfloor=h_1\}$. Then $|h_1-h|\le D/100$, hence $N-h_1\in[t+1.9D,t+2.6D]$ and $h_1\ge N/3$.

*Comparison of $PV$ and $PV_{\mathsf C}$.* Let $g=PV_{\mathsf C}$, $\mathsf M=1+\Delta_V$, so $PV=g\mathsf M$, $\|\mathsf M^{\pm1}\|\le2$, and $|u(PV)-u(g)|\le2$. Let $x=\theta_{g\mathsf M}$. Then $|ge_{\mathsf Mx}|\ge\|g\mathsf M\|/2\ge\|g\|/4$, so by (1.2) and (1.4) $|\mathsf Mx-\theta_g^\perp|\ge c$ and $|y_{PV}-y_g|=|g(\mathsf Mx)-y_g|\le C2^{-h_1}$. The same argument for the inverse matrices, $(PV)^{-1}=\mathsf M^{-1}g^{-1}$, gives
$$|y_{PV}-y_{PV_{\mathsf C}}|\le C2^{-h_1},\qquad|\theta_{PV}^\perp-\mathsf M^{-1}\theta_{PV_{\mathsf C}}^\perp|\le C2^{-h_1}. \tag{8.2}$$

*The law $\rho_1$ of $y_{g_\omega}$ on $\Omega_1$ satisfies $\mathcal E_{h_1}(\rho_1)\le\lambda^{-C}$.* By (8.2), $\mathcal E_{h_1}(\rho_1)\le C\mathcal E_{h_1}(\rho_1')$, where $\rho_1'$ is the law of $y_{PV}$ for $(P,V)\sim P'\otimes\mathsf P_m|_{\mathrm{Succ}}$, restricted to $\lfloor u(PV_{\mathsf C})\rfloor=h_1$. As $u(PV)\ge h_1-2$, (4.5) gives $\mathcal E_{h_1}(\rho'_1)\le C\rho_0^{-2}\mathcal E_{h_1}(\int(PV)_*\nu)\le C\rho_0^{-2}\mathcal E_{h_1}(\nu)\le\lambda^{-C}$, because $\int(PV)_*\nu\,d(P'\otimes\mathsf P_m)\le\mathbb E(G_{\tau(h)+m})_*\nu=\nu$.

Now decompose $\int_{\Omega_1}(g_\omega)_*\mu_\omega=\sum_{k=-1}^{k_{h_1}}\nu_i^{(k)}$ according to the shells of $g_\omega$, as in Section 4.2 (with $h_1$ for $h$).

*Shells $k\le D/40$.* By Lemma 4.2(a) with $\phi=\beta$, $n=N$, and Proposition 6.1 (its hypotheses hold: $D/1000\ge\log R$, $C\leq t\le N/3$, $h_1\ge N/3\ge D$),
$$\|\nu_i^{(k)}*\beta_N\|_2^2\lesssim2^{-h_1+k}\cdot2^{h_1-2k}2^{-c\min(\Lambda,D)}\le2\cdot2^{-c\min(\Lambda,D)} .$$
*Shells $D/40<k\le h_1/2$.* By Lemma 1.4(3), Lemma 4.2(c) (with $n=N$) and $\mathcal E_N(\mu_\omega)\le C\mathcal E_N(\nu)$ we get $\|\nu_i^{(k)}*\beta_N\|_2^2\lesssim2^{-k}\le2^{-D/40}$.

*Shells $h_1/2<k\le k_{h_1}$.* Let $r=2^{1-k}$, so $r\ge2^{-h_1}$. By Lemma 4.2(d), $\mathcal E_N(\nu_i^{(k)})\le C\int_{\Omega_1}\mathcal E_N(\mu_\omega|_{B(\theta_{g_\omega}^\perp,r)})$. Here $\mu_\omega$ is an average of the measures $(\mathsf M_V)_*\nu$, $\mathsf M_V=1+\Delta_V$, and $\mathsf M_V^{-1}B(\theta_{g_\omega}^\perp,r)\subset B(\theta_{PV}^\perp,Cr)$ by (8.2). So by Lemma 1.4(3), since $\text{law}(\theta^\perp_{PV};|u(PV)-h_1|\le4)\le\mathsf K^\perp_{h_1}$ ($PV=G_{\tau(h)+m}$), and by Lemma 4.1,
$$\mathcal E_N(\nu_i^{(k)})\le C\int\mathcal E_N\big(\nu|_{B(\theta,Cr)}\big)d\mathsf K_{h_1}^\perp(\theta)\le C2^N\iint_{|x-\tilde x|\le2^{-N}}\mathsf K_{h_1}^\perp(B(x,Cr))\,d\nu(x)d\nu(\tilde x)\lesssim r^{1/2}\,\mathcal E_N(\nu)\lesssim2^{-N/12}. \tag{8.3}$$

We have $D\ge cm$, $\Lambda\ge cm/\log m$, $m\ge cN^{1/8}$, so $\min(\Lambda,D)\ge cN^{1/9}$ (for small $\lambda$, as $N\ge N_1$). Summing over the at most $N+3$ values of $k$, over $h_1$ and over $i\le\mathsf Q\le N$, by Minkowski's inequality
$$\Big\|\sum_i\nu_i*\beta_N\Big\|_2^2\lesssim2^{-cN^{1/9}} . \tag{8.4}$$

### 8.2 The part without success

Let $C_5=3b+4$. We divide the attempts, in their order, into consecutive groups $\Gamma_1,\Gamma_2,\dots$: $\Gamma_s$ is the shortest block of attempts following $\Gamma_{s-1}$ with $\sum_{i\in\Gamma_s}\pi_i\ge C_5\mathcal L$. Let $s_*$ be the number of complete groups. As $\pi_i\le1$, each group has $\sum\pi_i\le C_5\mathcal L+1$, so by Lemma 7.2
$$s_*\ge\frac{\sum_i\pi_i}{C_5\mathcal L+1}-1\ge c\min\Big(\frac{\log N}{\eta\mathcal L},\frac{N^{3/16}}{\mathcal L^2}\Big)-1 . \tag{8.5}$$
Let $h^{(s)}$ be the level $h_i$ of the first attempt of $\Gamma_s$ ($s\le s_*$), and $h^{(s_*+1)}=h_{i+1}$, where $i$ is the last attempt of $\Gamma_{s_*}$. All these levels lie in $[N/2,N]$. Let $\mathsf Z_s$ be the event that all attempts in $\Gamma_1,\dots,\Gamma_{s-1}$ fail; by (7.4) $\mathsf Z_s\in\mathcal F_{\tau(h^{(s)})}$. Let $P_s$ be the law of $G_{\tau(h^{(s)})}$ restricted to $\mathsf Z_s$ and
$$\Theta_s=\mathcal E_{h^{(s)}}\big(\text{law of }y_g\text{ under }P_s(dg)\big).$$
The success of the attempts in $\Gamma_s$ is determined by $g=G_{\tau(h^{(s)})}$ and by the letters after $\tau(h^{(s)})$. Let $\mu_g^{(s)}$ be the law of $x'_{\tau(h^{(s)})}$ restricted to the event that all attempts in $\Gamma_s$ fail, conditionally on $G_{\tau(h^{(s)})}=g$. By (1.5) $\mu^{(s)}_g\le\nu$, and its mass is $\prod_{i\in\Gamma_s}(1-\pi_i)\le e^{-C_5\mathcal L}\le\lambda^{C_5}$. So by (4.3) $\mathcal E_n(\mu_g^{(s)})\le C(\lambda^{C_5-b}+\varepsilon_1)$ for $n\le N$. Moreover
$$\text{law}(y_\infty;\mathsf Z_{s+1})=\int g_*\mu_g^{(s)}dP_s(g)=\int g_*\nu\,dP_{s+1}(g) . \tag{8.6}$$

*Claim.* Let $h=h^{(s)}$, $h\le n\le N$, and let $\mu_g\le\nu$ be measures with $\mathcal E_N(\mu_g)\le M$. Then
$$\mathcal E_n\Big(\int g_*\mu_g\,dP_s(g)\Big)\le C\,\Theta_sM+(N/\lambda)^C2^{-N/8} . \tag{8.7}$$
Indeed, decompose into shells. For $n-h+2k\le N$ Lemma 4.2(c) gives $C2^{-k}\Theta_sM$. If $n-h+2k>N$ then $k>h/2\ge N/4$, and Lemma 4.2(d) and $P_s\le\text{law}(G_{\tau(h)})$ give, as in (8.3), a bound $\lesssim2^{-k/2}\le2^{-N/8}$. Sum the square roots over $k$.

By (4.5) (with $h_0=n=h^{(s+1)}$), (8.6) and (8.7) with $\mu_g=\mu_g^{(s)}$,
$$\Theta_{s+1}\le C\rho_0^{-2}\,\mathcal E_{h^{(s+1)}}\big(\text{law}(y_\infty;\mathsf Z_{s+1})\big)\le C\lambda^{-2b-2}\big(\lambda^{C_5-b}+\lambda^{C_7}\big)\Theta_s+(N/\lambda)^C2^{-N/8} .$$
If $C_7\ge2b+4$, the factor of $\Theta_s$ is at most $2C\lambda^2\le\lambda$. In the same way $\Theta_1\le C\rho_0^{-2}\mathcal E_{h^{(1)}}(\nu)\le\lambda^{-C}$. Hence $\Theta_{s_*+1}\le\lambda^{s_*-C}+(N/\lambda)^C2^{-N/8}$ (for $s_*\ge0$; in fact $s_*$ is large by (8.5)). Since $\nu_{fail}\le\text{law}(y_\infty;\mathsf Z_{s_*+1})=\int g_*\nu\,dP_{s_*+1}(g)$, (8.7) with $s=s_*+1$, $n=N$, $\mu_g=\nu$ and Lemma 1.4(3) give
$$\|\nu_{fail}*\beta_N\|_2^2\le C\mathcal E_N(\nu_{fail})\le\lambda^{s_*-C}+(N/\lambda)^C2^{-N/8} . \tag{8.8}$$

### 8.3 End of the proof

We fix $C_7=\max(C_6,2b+4)$; the constants in (8.4), (8.5), (8.8) depend only on $b$. By (8.5) $\lambda^{s_*}\le\lambda^{-1}\big(N^{-c/\eta}+2^{-cN^{3/16}/\mathcal L}\big)$. So
$$\Delta_N=\pi\|\nu*\beta_N\|_2^2\le(N/\lambda)^C\big(2^{-cN^{1/9}}+2^{-N/8}\big)+\lambda^{-C}\big(N^{-c/\eta}+2^{-cN^{3/16}/\mathcal L}\big). \tag{8.9}$$
Recall $N\ge N_1\ge\mathcal L^{40}$ and $\eta=17\sqrt\lambda$. The right side is at most $\lambda^{C_7}N^{-2}$ if $\lambda\le\lambda_0(b)$: indeed $N^{1/9}\ge\mathcal L^{4}$ and $N^{3/16}/\mathcal L\ge N^{1/9}$ dominate $C(\log N+\mathcal L)$, and $N^{-c/\eta}\le N^{-2}2^{-(c/\eta-2)}$, where $c/\eta=c2^{\mathcal L/2}/17$ dominates $C\mathcal L$. This proves (8.1).

By (1.7) and (8.1), $\sum_{|k|>2^n}|\hat\nu(k)|^2\le\sum_{j\ge n}\Delta_j\le\varepsilon_1\sum_{j\ge n}j^{-2}\le\frac2n$ for $n\ge N_1$, and $S_n\le S_{N_1}+1\le C\mathcal E_{N_1}(\nu)+1\le CF_{N_1}(\nu)+1$ for all $n$ (Lemma 1.4(1),(2)). So $\sum_k|\hat\nu(k)|^2<\infty$, $\nu$ has a density $f\in L^2$ and $\|f\|_2^2=\pi^{-1}\sum_k|\hat\nu(k)|^2$. $\square$

**Remark 8.2.** The hypothesis concerns the single scale $2^{-N_1}=\exp(-c(\log\frac1\lambda)^{40})$. This is smaller than every power of $\lambda$, but large enough for perturbation theory: the next section verifies the hypothesis by comparing $\nu$ with an explicit density over at most $\lambda^{-C}$ steps of the walk.

## 9. The density bound at the scale $2^{-N_1}$

In this section all constants are absolute, $N_1=\lceil\mathcal L^{40}\rceil$ and $0<\lambda\le\lambda_0$ with an absolute, sufficiently small $\lambda_0$. Notation is local to this section where it differs from Sections 1–8 (for instance $\mathsf b$, $\beta_x$, $\vartheta$, $\sigma$).

**Proposition 9.1.** Let $0<\lambda\le\lambda_0$ and $|E|\le2+\lambda$. The stationary measure $\nu$ satisfies $F_{N_1}(\nu)\le C\lambda^{-3/4}$. If moreover $|E|\le2-\lambda^{1.3}$, then $F_{N_1}(\nu)\le C(2-|E|)^{-1/2}$.

Since $M(-s)=-\mathsf DM(s)\mathsf D$ with $\mathsf D=\mathrm{diag}(1,-1)$, the letters for $-E$ are conjugate to the letters for $E$ by an isometry of $\mathbb T$. So we may assume $E\ge0$. Let $\mathsf L=\mathsf L_E$ be the operator on densities of Section 2 and
$$(\mathsf L_{1/2}f)(x)=\mathbb E\,\big((g_1^{-1})'(x)\big)^{1/2}f(g_1^{-1}x) .$$
If $x_0$ has density $f$ and is independent of $G_n$, then $G_nx_0$ has density $\mathsf L^nf$. The operator $\mathsf L$ is defined on densities; the function $\mathsf Lf/f$ does not depend on the coordinate on the circle $\mathbb T$ in which the density is expressed. $\mathsf L$ and $\mathsf L_{1/2}$ preserve positivity.

**Lemma 9.2 (reduction).** Let $n_1\ge1$, $W=G_{n_1}$, and let $x_0$ be independent of $W$ with a density $f_0\le M_0$ on $\mathbb T$, where $M_0\ge1$, $4M_0\le2^{N_1}$. Suppose that
$$\mathbb P(Wx_0\in I)\le3M_0|I|+2^{-N_1}\ \text{ for all arcs }I,\qquad\mathbb P(u(W)\le2N_1)\le2^{-N_1}. \tag{9.1}$$
Then $F_{N_1}(\nu)\le CM_0$. The first condition holds if $\mathsf L^{n_1}f_0\le3M_0$.

*Proof.* Let $\mathsf E=\{u(W)>2N_1\}$, $I_k=B(z,k2^{-N_1})$. Given $W$ with $u(W)>2N_1$, the conditional probability of $|x_0-\theta_W^\perp|<1/(4M_0)$ is at most $\frac12$; otherwise $|Wx_0-y_W|\le4M_02^{-u(W)}\le2^{-N_1}$ by (1.4). Hence
$$\mathbb P(\mathsf E,\,y_W\in I_2)\le2\,\mathbb P(Wx_0\in I_3)\le CM_02^{-N_1}. \tag{9.2}$$
As in the proof of Lemma 4.1, $(\theta_W^\perp,u(W))$ has the law of $(Jy_W,u(W))$, so (9.2) also gives $\sup_x\mathbb P(\mathsf E,|x-\theta_W^\perp|\le2^{-N_1})\le CM_02^{-N_1}$. Let $x'\sim\nu$ be independent of $W$, so $Wx'\sim\nu$. If $\mathsf E$ holds, $|x'-\theta_W^\perp|>2^{-N_1}$ and $Wx'\in I_1$, then $|Wx'-y_W|\le2^{N_1-u(W)}\le2^{-N_1}$ and $y_W\in I_2$. So $\nu(I_1)=\mathbb P(Wx'\in I_1)\le\mathbb P(\mathsf E^c)+CM_02^{-N_1}+CM_02^{-N_1}$. $\square$

### 9.1 Energies with $\sin\theta_0\ge\lambda^{0.66}$ and $E\ge\lambda^{1.9}$

Let $0\le E<2$, $E=2\cos\theta_0$, $\theta_0\in(0,\frac\pi2]$, $\varsigma=\sin\theta_0$, and
$$\mathsf S=\varsigma^{-1/2}\begin{pmatrix}\cos\frac{\theta_0}2&-\sin\frac{\theta_0}2\\\cos\frac{\theta_0}2&\sin\frac{\theta_0}2\end{pmatrix}\in SL_2(\mathbb R),\qquad\mathsf Se_\varphi=\varsigma^{-1/2}\Big(\cos(\varphi+\tfrac{\theta_0}2),\cos(\varphi-\tfrac{\theta_0}2)\Big)^T .$$
Then $M(E)\mathsf Se_\varphi=\mathsf Se_{\varphi+\theta_0}$ and $\|\mathsf S\|^2\le2/\varsigma$. We use the coordinate $\varphi$ on $\mathbb T$ ($e_x\parallel\mathsf Se_\varphi$). Moreover $M(E\pm\lambda)=\exp(\pm\lambda\mathsf e)M(E)$, $\mathsf e=\begin{pmatrix}0&1\\0&0\end{pmatrix}$, and since $\det(\mathsf Se_\varphi,\mathsf e\,\mathsf Se_\varphi)=-w(\varphi)/\varsigma$ with $w(\varphi)=\cos^2(\varphi-\frac{\theta_0}2)$, $\exp(t\mathsf e)$ acts in the coordinate $\varphi$ as the flow of the vector field $-\frac w\varsigma\partial_\varphi$. So in this coordinate, with $s=1$ for $\mathsf L$ and $s=\frac12$ for $\mathsf L_{1/2}$ (write $\mathsf L_1=\mathsf L$; the energy $E$ is fixed here, and the index of $\mathsf L$ is the exponent of the derivative),
$$\mathsf L_s=\cosh(\lambda\mathcal X_s)\mathcal R,\qquad\mathcal X_sf=\varsigma^{-1}(wf'+s\,w'f),\qquad(\mathcal Rf)(\varphi)=f(\varphi-\theta_0). \tag{9.3}$$
As $|w'|\le1$, $\|e^{t\mathcal X_s}f\|_\infty\le e^{|t|/\varsigma}\|f\|_\infty$. For $\lambda\le\varsigma$ Taylor's formula $\cosh(\lambda\mathcal X)f-f-\frac{\lambda^2}2\mathcal X^2f=\int_0^\lambda\frac{(\lambda-t)^3}6\cosh(t\mathcal X)\mathcal X^4f\,dt$ gives
$$\Big\|\cosh(\lambda\mathcal X_s)f-f-\frac{\lambda^2}2\mathcal X_s^2f\Big\|_\infty\le C\lambda^4\varsigma^{-4}\|f\|_{C^4}. \tag{9.4}$$

Assume $\varsigma\ge\lambda^{0.66}$ and $E\ge\lambda^{1.9}$. Then
$$\lambda^2\varsigma^{-3}E^{-1}\le C\lambda^{0.02} \tag{9.5}$$
(if $E<1$ then $\varsigma\ge\frac12$). With $\psi=\varphi-\frac{\theta_0}2$, $w=\cos^2\psi$, a computation gives
$$\mathcal X_s^21=\frac s{\varsigma^2}(ww''+sw'^2)=\frac s{\varsigma^2}\Big(-\frac{1-s}2-\cos2\psi-\frac{1+s}2\cos4\psi\Big).$$
On $e^{2ik\psi}$ the operator $1-\mathcal R$ is multiplication by $1-e^{-2ik\theta_0}$, and $|1-e^{-2i\theta_0}|=2\varsigma$, $|1-e^{-4i\theta_0}|=2\sin2\theta_0=2\varsigma E$. So there is a trigonometric polynomial $\mathsf h_s$ (frequencies $\pm2,\pm4$ in $\psi$) with
$$\mathsf h_s-\mathcal R\mathsf h_s=\frac12\mathcal X_s^21+\frac{s(1-s)}{4\varsigma^2},\qquad\|\mathsf h_s\|_{C^4}\le C\varsigma^{-3}E^{-1} .$$
Let $f_s=1+\lambda^2\mathsf h_s$; by (9.5) $f_s\in[\frac12,\frac32]$. By (9.3), (9.4), (9.5)
$$\mathsf L_sf_s=1+\lambda^2\mathcal R\mathsf h_s+\frac{\lambda^2}2\mathcal X_s^21+O\big(\lambda^4\varsigma^{-2}\|\mathsf h_s\|_{C^2}+\lambda^4\varsigma^{-4}\big)=f_s-\frac{s(1-s)\lambda^2}{4\varsigma^2}+O\big(\lambda^4\varsigma^{-5}E^{-1}\big),$$
and the last error is $O(\lambda^{2.02}\varsigma^{-2})$. For small $\lambda$ this gives
$$\mathsf Lf_1\le(1+\delta)f_1,\quad\delta=C\lambda^{2.02}\varsigma^{-2},\qquad\qquad\mathsf L_{1/2}f_{1/2}\le\Big(1-\frac{\lambda^2}{32\varsigma^2}\Big)f_{1/2} .$$
*Growth.* Let $\tilde G_n=\mathsf S^{-1}G_n\mathsf S$. Then $\pi\,\mathbb E\|\tilde G_n\|^{-1}\le\int\mathbb E|\tilde G_n^{-1}e_\varphi|^{-1}d\varphi=\int\mathsf L_{1/2}^n1\,d\varphi\le2\int\mathsf L_{1/2}^nf_{1/2}\,d\varphi\le3\pi e^{-n\lambda^2/(32\varsigma^2)}$ and $\|\tilde G_n\|\le\|\mathsf S\|^2\|G_n\|$. So $\mathbb E\|G_n\|^{-1}\le\frac6\varsigma e^{-n\lambda^2/(32\varsigma^2)}$. Let $n_1=\lfloor1/\delta\rfloor\ge c\varsigma^2\lambda^{-2.02}$. By Markov's inequality $\mathbb P(u(G_{n_1})\le2N_1)\le2^{N_1}\frac6\varsigma\exp(-c\lambda^{-0.02})\le2^{-N_1}$ for small $\lambda$. *Density.* Let $f_0(x)=(\mathsf S^{-1})'(x)f_1(\mathsf S^{-1}x)/\int f_1d\varphi$, a probability density in the original coordinate; $f_0\le M_0:=C/\varsigma$ and $\mathsf L^{n_1}f_0\le(1+\delta)^{n_1}f_0\le3M_0$. Lemma 9.2 gives
$$F_{N_1}(\nu)\le C/\varsigma . \tag{9.6}$$

### 9.2 Energies $0\le E\le\lambda^{1.9}$

We keep the notation of 9.1 with $s=1$, $\mathcal X=\mathcal X_1$, $\mathcal Xf=\varsigma^{-1}(wf)'$. Now $\varsigma\ge\frac12$, $\vartheta:=2\theta_0-\pi\in[-C\lambda^{1.9},0]$, and $\mathcal R^2$ is the translation by $\vartheta$ on $\mathbb T=\mathbb R/\pi\mathbb Z$. So
$$\mathsf L^2=\cosh(\lambda\mathcal X)\cosh(\lambda\mathcal X')\,e^{-\vartheta\partial},\qquad\mathcal X'f=\mathcal R\mathcal X\mathcal R^{-1}f=\varsigma^{-1}(w_1f)',\quad w_1(\varphi)=w(\varphi-\theta_0).$$
Let $\mathsf a=w^2+w_1^2=\cos^4\psi+\sin^4(\psi-\frac\vartheta2)\in[\frac14,2]$ and $\epsilon=\vartheta\varsigma^2/\lambda^2$, $|\epsilon|\le C\lambda^{-0.1}$. If $\epsilon\ne0$ let $\mathsf k$ be the unique $\pi$-periodic solution of
$$\mathsf k'=\frac{2\epsilon}{\mathsf a}\mathsf k-\frac{2\epsilon}{\sqrt{\mathsf a}} ;$$
if $\epsilon=0$ let $\mathsf k=1$. Where $\mathsf k$ is maximal or minimal, $\mathsf k=\sqrt{\mathsf a}$; hence $\frac12\le\mathsf k\le\sqrt2$, and by the equation $|\mathsf k^{(j)}|\le C(1+|\epsilon|)^j$, $j\le4$. Put $f=\mathsf k/\sqrt{\mathsf a}$. Then $c\le f\le C$, $\|f\|_{C^4}\le C\lambda^{-0.4}$ and
$$w(wf)'+w_1(w_1f)'=\mathsf af'+\tfrac12\mathsf a'f=\sqrt{\mathsf a}(\sqrt{\mathsf a}f)'=\sqrt{\mathsf a}\,\mathsf k'=2\epsilon f-2\epsilon .$$
Differentiating, $\frac{\lambda^2}2(\mathcal X^2+\mathcal X'^2)f=\vartheta f'$. The operators $e^{t\mathcal X},e^{t\mathcal X'}$, $|t|\le\lambda$, are bounded on $C(\mathbb T)$. By Taylor's formula
$$\mathsf L^2f=f-\vartheta f'+\frac{\lambda^2}2(\mathcal X^2+\mathcal X'^2)f+O\big((\lambda^4+\vartheta^2+\lambda^2|\vartheta|)\|f\|_{C^4}\big)=f+O(\lambda^{3.4})\le(1+\lambda^3)f$$
for small $\lambda$. Let $n_1=2\lfloor\lambda^{-3}\rfloor$. Then $\mathsf L^{n_1}f\le ef$, and by Lemma 1.2 and Markov's inequality $\mathbb P(u(G_{n_1})\le2N_1)\le2^{N_1+1}e^{-c_1\lambda^2n_1}\le2^{-N_1}$. Lemma 9.2 (with the density $f/\int f$, transported to the coordinate $x$) gives $F_{N_1}(\nu)\le C$.

### 9.3 The window $|E-2|\le\lambda^{1.3}$

**Lemma 9.3 (growth near the edge).** There are absolute constants $c_5>0$, $\lambda_5>0$ such that $\mathbb E\|G_n\|^{-1}\le2e^{-c_5\lambda n}$ for $0<\lambda\le\lambda_5$, $|E-2|\le\lambda$, $n\ge0$.

*Proof.* We use the notation of the proof of Lemma 1.2: $\mathsf U$, $\mathsf K$, $\varphi_j=\mathsf K^j\varphi$, $N_j=\|\varphi_j\|^2$, $D_j=4(N_j-N_{j+1})$. Since $\|\mathsf U_{A_\pm}\varphi_j-\varphi_{j+1}\|=\frac12\sqrt{D_j}$ and $\mathsf U$ is unitary, for a word $\mathsf w$ of length $n$ we get inductively $\|\mathsf U_{\mathsf w}\varphi_j-\varphi_{j+n}\|\le\frac12\sum_{i<n}\sqrt{D_{j+i}}$. So for two words $\mathsf w,\mathsf w'$ of the same length $n$
$$\|\mathsf U_{\mathsf w^{-1}\mathsf w'}\varphi_j-\varphi_j\|\le\sum_{i<n}\sqrt{D_{j+i}}\le2\big(n(N_j-N_{j+n})\big)^{1/2} . \tag{9.7}$$
Let $\varepsilon=\sqrt\lambda$, $E=2+\xi\lambda$, $\xi\in[-1,1]$, $\sigma_\pm=\xi\pm1$. In the coordinates $(P,q)=((p-q)/\varepsilon,q)$ of $\mathbb R^2\ni(p,q)$ the letters are $A_\pm=1+\varepsilon\begin{pmatrix}\varepsilon\sigma_\pm&\sigma_\pm\\1&0\end{pmatrix}$. Hence, for $n\le C'/\varepsilon$, $A_\pm^n=\exp(n\varepsilon X_{\sigma_\pm})+O_{C'}(\varepsilon)$ with $X_\sigma=\begin{pmatrix}0&\sigma\\1&0\end{pmatrix}$, uniformly in $\xi$. We use the projective coordinate $\zeta=P/q$. Let $\tau\in(0,1)$, $n_a=\lfloor\tau/\varepsilon\rfloor$, $n_b=\lfloor1/\varepsilon\rfloor$, let $k$ be an integer and
$$\mathsf g_1=\big(A_-^{-n_a}A_+^{n_a}\big)^k,\qquad\mathsf g_2=A_-^{-n_b}\,\mathsf g_1\,A_-^{n_b}=\Big(\big(A_-^{n_a}A_-^{n_b}\big)^{-1}\big(A_+^{n_a}A_-^{n_b}\big)\Big)^k .$$
As $\varepsilon\to0$, $\mathsf g_1\to(\exp(-\tau X_{\sigma_-})\exp(\tau X_{\sigma_+}))^k=\big(\exp(2\tau\mathsf e+O(\tau^2))\big)^k=\exp(2k\tau\mathsf e+O(k\tau^2))$. Let $K_3\ge1$ and $k\tau=2K_3$. If $\tau$ is small depending on $K_3$ and then $\varepsilon$ is small depending on $\tau,K_3$, $\mathsf g_1$ is as close as we wish to the translation $\zeta\mapsto\zeta+4K_3$, uniformly in $\xi$. Let $D_1=\{|\zeta|\le K_3\}$, $D_2=A_-^{-n_b}D_1$. Then $D_1,\mathsf g_1D_1,\mathsf g_1^2D_1$ are pairwise disjoint, and so are $D_2,\mathsf g_2D_2,\mathsf g_2^2D_2$, being the images of the former under $A_-^{-n_b}$. For small $\varepsilon$ the complement of $D_2$ is contained in a neighbourhood of $\exp(-X_{\sigma_-})(\infty)$ of size $C/K_3$, and with $y=|\sigma_-|^{1/2}\in[0,\sqrt2]$, $\exp(-X_{\sigma_-})(\infty)=-\cos y\,(y/\sin y)$, a number of modulus $\le2$. So if $K_3$ is a large absolute constant, $D_1\cup D_2=\mathbb T$. Fix $K_3$, then $\tau$ and $k$. As in step (i) of the proof of Lemma 1.2 we get $\|\psi\|^2\le50\sum_{i=1,2}\|\psi-\mathsf U_{\mathsf g_i}\psi\|^2$ for all $\psi\in L^2(\mathbb T)$ if $\lambda\le\lambda_5$. For $\psi=\varphi_j$, (9.7) with $n=n_a+n_b\le2/\varepsilon$ gives $\|\varphi_j-\mathsf U_{\mathsf g_i}\varphi_j\|\le2k(n(N_j-N_{j+n}))^{1/2}$. So $N_j\le400k^2n(N_j-N_{j+n})$, i.e. $N_{j+n}\le(1-c\varepsilon)N_j$ with $n\le2/\varepsilon$. Hence $\|\mathsf K^l\|\le2e^{-c_5\varepsilon^2l}$, and $\mathbb E\|G_l\|^{-1}\le\|\mathsf K^l\|$ as in Lemma 1.2. $\square$

**The coordinate $r$.** Let $E=2+x$, $|x|\le\lambda^{1.3}$. For a direction $(p:q)$ let $\rho=p/q-1$. The letters act by
$$\rho\mapsto T(\rho)\pm\lambda,\qquad T(\rho)=x+\frac\rho{1+\rho} .$$
Let $\hat x=x+\frac{x^2}4$ and $r=\rho-\frac x2$. $M(E)$ is the time-one map of the one-parameter group generated by $\beta_x\,(M(E)-\frac E2)$, where $\beta_x$ is an analytic function of $x$ near $0$ with $\beta_x=1+O(|x|)$ ($\beta_x=\eta/\sinh\eta$ if $\cosh\eta=1+\frac x2$). In the coordinate $\rho$ this is the flow of $\beta_x(x+x\rho-\rho^2)\partial_\rho$; so $T$, in the coordinate $r$, is the time-one map of the flow $T_t$ of
$$\dot r=\mathsf b(r),\qquad\mathsf b(r)=\beta_x(\hat x-r^2) .$$
Let $\mathcal Df=-(\mathsf bf)'$, $\mathcal T_t=e^{t\mathcal D}$, i.e. $(\mathcal T_tf)(r)=S_t'(r)f(S_t(r))$ with $S_t=T_t^{-1}$. In the coordinate $r$
$$(\mathsf Lf)(r)=\tfrac12\sum_\pm(\mathcal T_1f)(r\mp\lambda) . \tag{9.8}$$

**The density.** For $X,z\in\mathbb R$ let
$$m_X(z)=2\int_0^\infty q_s(z)ds,\qquad q_s(z)=\exp\big(-2s(z^2-X)+2s^2z-\tfrac23s^3\big).$$
Then $\frac12\partial_zq_s-(X-z^2)q_s=((z-s)^2-X)q_s=-\frac12\partial_sq_s$, and integration over $s$ gives
$$\tfrac12m_X'-(X-z^2)m_X=1 . \tag{9.9}$$

**Lemma 9.4.** Let $\langle X\rangle=1+|X|$. For all $X,z\in\mathbb R$ and $0\le j\le4$: (i) $m_X(z)\ge c/(\langle X\rangle+z^2)$; (ii) if $z^2\ge8\langle X\rangle$, then $|m_X^{(j)}(z)|\le C|z|^{-j-2}\le C'|z|^{-j}m_X(z)$; (iii) if $z^2\le8\langle X\rangle$, then $|m_X^{(j)}(z)|\le C\langle X\rangle^jm_X(z)$. In all cases $|m_X^{(j)}(z)|\le C\langle X\rangle^{2j}(1+|z|)^{-j}m_X(z)$.

*Proof.* (i) For $0\le s\le(\langle X\rangle+z^2)^{-1}$ the exponent of $q_s$ is $\ge-5$. (ii) As $|X|\le z^2/8$, the exponent is at most $-s(\frac74z^2-2s|z|+\frac23s^2)\le-c\,s(z^2+s^2)$, because $\frac74\cdot\frac23>1$. The $j$-th derivative of $q_s$ in $z$ is a sum of terms $C(-4sz+2s^2)^{j-2i}(-4s)^iq_s$, $0\le i\le j/2$; since $s(|z|+s)\le C|z|^{-1}s(z^2+s^2)$ and $s\le z^{-2}s(z^2+s^2)$, each of them is bounded by $C|z|^{-j}(s(z^2+s^2))^{j-i}e^{-cs(z^2+s^2)}\le C'|z|^{-j}e^{-c'sz^2}$. Integrate over $s$, and use (i). (iii) By (i) $1\le C\langle X\rangle m_X$; so $|m_X'|=|2+2(X-z^2)m_X|\le C\langle X\rangle m_X$, and the bounds for $j\ge2$ follow by differentiating (9.9). $\square$

Let $a=(\lambda^2/\beta_x)^{1/3}$, $X=\hat x/a^2$ and $m(r)=m_X(r/a)$. Then $c\lambda^{2/3}\le a\le C\lambda^{2/3}$, $\langle X\rangle\le C\lambda^{-1/30}$, and since $\lambda^2/a=\beta_xa^2$, (9.9) becomes
$$\frac{\lambda^2}2m'-\mathsf bm=\mathsf j:=\beta_xa^2,\qquad\text{so}\qquad\frac{\lambda^2}2m''+\mathcal Dm=0 . \tag{9.10}$$

**Lemma 9.5.** For small $\lambda$, $\mathsf Lm\le(1+\lambda^{1.05})m$ on the whole circle $\mathbb R\cup\{\infty\}$.

*Proof.* *(I) $|r|\le\frac14$.* For $0\le t\le1$ let $\Phi_t=\frac12\sum_\pm\mathsf g_t(\cdot\pm\sqrt t\lambda)$, $\mathsf g_t=\mathcal T_tm$. So $\Phi_0=m$, $\Phi_1=\mathsf Lm$. The derivative of $\frac12\sum_\pm\mathsf g(r\pm\sqrt t\lambda)$ with respect to $t$ at fixed $\mathsf g$ is $\frac{\lambda^2}2$ times the average of $\mathsf g''$ over $[r-\sqrt t\lambda,r+\sqrt t\lambda]$, which differs from $\frac{\lambda^2}2\cdot\frac12\sum_\pm\mathsf g''(r\pm\sqrt t\lambda)$ by at most $C\lambda^4\sup_{|v|\le\lambda}|\mathsf g''''(r+v)|$. Hence
$$\partial_t\Phi_t=\frac12\sum_\pm\Big(\frac{\lambda^2}2\mathsf g_t''+\mathcal D\mathsf g_t\Big)(\cdot\pm\sqrt t\lambda)+O\Big(\lambda^4\sup_{|v|\le\lambda}|\mathsf g_t''''(\cdot+v)|\Big),$$
and by (9.10) $\frac{\lambda^2}2\mathsf g_t''+\mathcal D\mathsf g_t=\frac{\lambda^2}2\big((\mathcal T_tm)''-\mathcal T_t(m'')\big)$. For $|r|\le\frac13$ and $t\le1$ the Möbius maps $S_t$ satisfy $|S_t(r)-r|\le C(r^2+|x|)$, $|S_t'-1|\le C(|r|+|x|)$, and their derivatives up to order $5$ are bounded. With $r_1=S_t(r)$,
$$(\mathcal T_tm)''-\mathcal T_t(m'')=S_t'''m(r_1)+3S_t'S_t''m'(r_1)+S_t'(S_t'^2-1)m''(r_1),\qquad|(\mathcal T_tm)''''|\le C\sum_{j\le4}|m^{(j)}(r_1)| .$$
By Lemma 9.4 $|m^{(j)}(r_1)|\le Ca^{-j}\langle X\rangle^{2j}(1+|r_1|/a)^{-j}m(r_1)$. Since $(|r_1|+|x|)a^{-2}(1+|r_1|/a)^{-2}\le a^{-1}+C\langle X\rangle$, both error terms together are at most
$$C\big(\lambda^2a^{-1}\langle X\rangle^5+\lambda^4a^{-4}\langle X\rangle^8\big)m(r_1)\le C\lambda^{4/3}\langle X\rangle^8m(r_1) .$$
Finally $m(r_1)\le Cm(r)$ if $|r|\le\frac14$, $|v|\le\lambda$, $r_1=S_t(r+v)$: the distance of $r$ and $r_1$ is at most $C(\lambda+r^2+|x|)$. If $r^2\ge32a^2\langle X\rangle$, then all points $r_2$ between them satisfy $r_2^2\ge8a^2\langle X\rangle$ and $|r_2|\ge c|r|$, so $|(\ln m)'|\le C/|r|$ there by Lemma 9.4(ii), and $(\lambda+r^2+|x|)/|r|\le C$. If $r^2\le32a^2\langle X\rangle$, then $|(\ln m)'|\le Ca^{-1}\langle X\rangle$, the distance is $\le C(\lambda+a^2\langle X\rangle)$, and the product is $\leq 1$ for small $\lambda$. Altogether $|\mathsf Lm-m|\le C\lambda^{4/3}\langle X\rangle^8m\le C\lambda^{4/3-8/30}m\le\lambda^{1.05}m$ for $|r|\le\frac14$.

*(II) $|r|\ge\frac14$ (including $r=\infty$).* For $|r|\ge\frac16$ we have $r^2\geq 8a^2\langle X\rangle$ and $\mathsf b(r)<0$, and by (9.10) $m=-\frac{\mathsf j}{\mathsf b}(1+\mathsf q)$, $\mathsf q=-\frac{\lambda^2}{2\mathsf j}m'$; by Lemma 9.4(ii) $|\mathsf q|\le C\lambda^2a^{-2}\cdot a^{-1}(|r|/a)^{-3}\le C\lambda^2$. Since $S_1$ commutes with the flow, $\mathsf b(S_1(r))=S_1'(r)\mathsf b(r)$, i.e. $\mathcal T_1(1/\mathsf b)=1/\mathsf b$. If $|r|\ge\frac14$ then $|S_1(r\mp\lambda)|\ge\frac16$ ($S_1$ is a small perturbation of $r\mapsto\frac r{1-r}$). So (9.8) gives
$$(\mathsf Lm)(r)=\frac12\sum_\pm\frac{\mathsf j}{\beta_x((r\mp\lambda)^2-\hat x)}\big(1+O(\lambda^2)\big)=\frac{\mathsf j}{\beta_x(r^2-\hat x)}(1+O(\lambda^2))=(1+O(\lambda^2))m(r) .\qquad\square$$

**Conclusion for the window.** Let $n_1=\lfloor\lambda^{-1.05}\rfloor$ and let $f_0$ be the density of $m\,dr/\int m\,dr$ in the coordinate $x\in\mathbb T$ (the angle of $(p,q)$; here $\cot(\text{angle})=1+\rho$, so $|dr/d(\text{angle})|=1+(1+\rho)^2\le C(1+r^2)$). By Lemma 9.4 $|(\ln m)'|\le Ca^{-1}\langle X\rangle^2$, so $\int m\,dr\ge ca\langle X\rangle^{-2}\sup m$. For $|r|\ge1$, $r^2m(r)\le C\mathsf j\le Ca^2\le C\sup m$, since $\sup m\ge m(0)\ge c/\langle X\rangle$. Hence $f_0\le M_0:=Ca^{-1}\langle X\rangle^2\le C\lambda^{-\frac23-\frac1{15}}\le\lambda^{-3/4}$, and $\mathsf L^{n_1}f_0\le3f_0\le3M_0$ by Lemma 9.5. By Lemma 9.3 $\mathbb P(u(G_{n_1})\le2N_1)\le2^{N_1+1}e^{-c_5\lambda n_1}\le2^{-N_1}$. So Lemma 9.2 gives $F_{N_1}(\nu)\le C\lambda^{-3/4}$.

### 9.4 Energies $2+\lambda^{1.31}\le E\le2+\lambda$

Let $E=2+x$ and let $\rho$, $T$ be as in 9.3. $T$ has the fixed point $\rho_*=\frac x2+(x+\frac{x^2}4)^{1/2}\in[\sqrt x,2\sqrt x]$. With $y=\rho-\rho_*$ and $\mu=(1+\rho_*)^{-2}$ the letters act by $y\mapsto\frac{\mu y}{1+\sqrt\mu\,y}\pm\lambda$. The inverse of $y\mapsto\frac{\mu y}{1+\sqrt\mu y}$ is $\mathsf s(v)=\frac v{\mu-\sqrt\mu\,v}$; so in the coordinate $y$, $(\mathsf Lf)(y)=\frac12\sum_\pm\mathsf s'(y\mp\lambda)f(\mathsf s(y\mp\lambda))$. Put
$$\sigma^2=\frac{\lambda^2}{\mu^2(1-\mu^2)},\qquad\mathsf g(y)=e^{-y^2/(2\sigma^2)},\qquad\mathsf W=\{|y|\le Y_0\},\quad Y_0=\sigma\mathcal L^{30} .$$
As $1-\mu^2$ lies between $2\sqrt x$ and $8\sqrt x$, $c\lambda x^{-1/4}\le\sigma\le C\lambda x^{-1/4}$; so $\lambda\le\sigma$ and $Y_0/\rho_*\le C\lambda x^{-3/4}\mathcal L^{30}\le C\lambda^{0.0175}\mathcal L^{30}\le\frac1{10}$.

*Supersolution.* Let $|y|\le Y_0$, $v=y\mp\lambda$, so $|v|\le2Y_0$. Then $\mathsf s'(v)=\mu^{-1}(1+O(|v|))$, $\mathsf s(v)^2=v^2\mu^{-2}(1+O(|v|))$, hence $\mathsf g(\mathsf s(v))=\exp(-\frac{v^2}{2\mu^2\sigma^2})(1+O(|v|^3\sigma^{-2}))$. Using $\cosh t\le e^{t^2/2}$,
$$\frac12\sum_\pm e^{-\frac{(y\mp\lambda)^2}{2\mu^2\sigma^2}}\le\exp\Big(-\frac{\lambda^2}{2\mu^2\sigma^2}-\frac{y^2}2\Big[\frac1{\mu^2\sigma^2}-\frac{\lambda^2}{\mu^4\sigma^4}\Big]\Big)=e^{-(1-\mu^2)/2}\,\mathsf g(y),$$
because $\frac{\lambda^2}{\mu^2\sigma^2}=1-\mu^2$. Moreover $-\ln\mu-\frac{1-\mu^2}2\le C(1-\mu)^2\le Cx$. Therefore
$$\mathsf L\mathsf g\le(1+\delta)\mathsf g\quad\text{on }\mathsf W,\qquad\delta=C(x+\sigma\mathcal L^{90}) . \tag{9.11}$$

*The walk stays in $\mathsf W$.* Let $n_1=\lfloor1/\delta\rfloor\le\lambda^{-2}$ and let $x_0$ have the density $\mathsf g\mathbf 1_{\mathsf W}/Z$, $Z=\int_{\mathsf W}\mathsf g\ge c\sigma$, in the coordinate $y$. Let $y_0=x_0$ and $y_k=g_{n_1-k+1}y_{k-1}$, so $y_{n_1}=Wx_0$, $W=G_{n_1}$. By (9.11) and positivity, for $k\le n_1$ the law of $y_k$ on the event $\{y_0,\dots,y_k\in\mathsf W\}$ has a density $\le(1+\delta)^k\mathsf g/Z\le3\mathsf g/Z$. If $|y_k|\le Y_0/2$ then $|y_{k+1}|\le Y_0$. So the probability that some $y_k$, $k\le n_1$, is outside $\mathsf W$ is at most
$$n_1\int_{Y_0/2\le|y|\le Y_0}\frac{3\mathsf g}Zdy\le\lambda^{-2}\,C\mathcal L^{30}e^{-\mathcal L^{60}/8}\le2^{-2N_1} .$$
Consequently $\mathbb P(Wx_0\in I)\le3M_0|I|+2^{-2N_1}$ for all arcs $I$, where $M_0=C/\sigma\le C\lambda^{-1}x^{1/4}\le C\lambda^{-3/4}$ (on $\mathsf W$, $|\rho|\le1$ and the change to the angular coordinate has bounded derivative).

*Growth.* If all $y_k\in\mathsf W$, then $\rho_k=\rho_*+y_k\ge\rho_*/2$ and the vector with initial direction $x_0$ satisfies $q_{k+1}=p_k=(1+\rho_k)q_k$; so $\|W\|\ge c(1+\frac{\rho_*}2)^{n_1}\ge ce^{\sqrt x\,n_1/4}$. Here $\sqrt xn_1\ge c\min(x^{-1/2},\sqrt x\,\sigma^{-1}\mathcal L^{-90})\ge c\lambda^{-0.0175}\mathcal L^{-90}$, which exceeds $CN_1$ for small $\lambda$. So $u(W)>2N_1$ on this event, and $\mathbb P(u(W)\le2N_1)\le2^{-2N_1}$. Lemma 9.2 gives $F_{N_1}(\nu)\le C\lambda^{-3/4}$.

### 9.5 End of the proof of Proposition 9.1

Let $0\le E\le2+\lambda$. If $E<2$ then $\varsigma^2=1-\frac{E^2}4=\frac{2-E}2\cdot\frac{2+E}2\ge\frac{2-E}2$. So if $2-E\ge\lambda^{1.3}$ then $\varsigma\ge2^{-1/2}\lambda^{0.65}\ge\lambda^{0.66}$ and 9.1 or 9.2 applies: $F_{N_1}(\nu)\le C/\varsigma\le C(2-E)^{-1/2}\le C\lambda^{-0.65}$. The remaining energies are covered by 9.3 and 9.4. $\square$

## 10. Proof of Theorems A and B

The two values of the letters are the same for $\lambda$ and $-\lambda$, and $N_\lambda=N_{-\lambda}$; so let $0<\lambda\le\lambda_0$, where $\lambda_0\le\frac1{100}$ is so small that Proposition 9.1 and Theorem 8.1 with $b=1$ hold and that $C\lambda^{-3/4}\le\lambda^{-1}$ for the constant $C$ of Proposition 9.1. Let $|E|\le2+\lambda$. By Proposition 9.1 $F_{N_1}(\nu_E)\le C\lambda^{-3/4}\le\lambda^{-1}$. By Theorem 8.1 $\nu_E=f_Edz$, $\|f_E\|_2^2\le C(F_{N_1}(\nu_E)+1)$, and Proposition 9.1 gives the bounds for $\|f_E\|_2^2$ in Theorems A and B.

*Continuity of $E\mapsto f_E$.* Let $|E|,|E'|\le2+\lambda$ and $n\ge N_1$. By the last statement of Theorem 8.1
$$\|f_E-f_{E'}\|_2^2=\frac1\pi\sum_{k\in\mathbb Z}|\hat\nu_E(k)-\hat\nu_{E'}(k)|^2\le\frac1\pi\sum_{|k|\le2^n}|\hat\nu_E(k)-\hat\nu_{E'}(k)|^2+\frac8{\pi n} .$$
For fixed $n$ the sum on the right tends to $0$ as $E'\to E$, by Lemma 2.1(b). Since $n$ is arbitrary, $f_{E'}\to f_E$ in $L^2$.

*The density of states.* By Corollary 2.3(b) $N_\lambda$ is $C^1$ on $[-2-\lambda,2+\lambda]$ (one-sided derivatives at the end points) with derivative (2.4), which is at most $\frac12\|f_E\|_2^2$. Since $\|\Delta\|\le2$, the spectrum of $H_\lambda$ is contained in $[-2-\lambda,2+\lambda]$, and $N_\lambda$ is constant on the two components of the complement. It remains to see that (2.4) vanishes at $E=\pm(2+\lambda)$. Let $E=2+\lambda$. The letters are $M(s)$ with $s\in\{2,2+2\lambda\}$. If $p\ge q\ge0$, $(p,q)\ne0$, then $M(s)(p,q)^T=(sp-q,p)^T$ and $sp-q\ge p\ge0$. So both letters map the arc $[0,\frac\pi4]\subset\mathbb T$ into itself. Hence there is a stationary measure on this arc, and by uniqueness it is $\nu_E$. Then $f_E(z)f_E(\frac\pi2-z)=0$ for almost every $z$, and (2.4) is $0$. For $E=-2-\lambda$ use $M(-s)=-\mathsf DM(s)\mathsf D$, $\mathsf D=\mathrm{diag}(1,-1)$: it gives $f_{-E}(z)=f_E(-z)$, and (2.4) is even in $E$. So $N_\lambda\in C^1(\mathbb R)$. The bounds for $N_\lambda'$ follow from (2.4). $\square$

## 11. Discussion

### 11.1 What this does and does not settle

* It proves the Claim of the problem (Problem P183) for every real $\lambda$ with $0<|\lambda|\le\lambda_0$ and on the whole line, including the centre and the edges of the band. It gives more: $N_\lambda\in C^1(\mathbb R)$, the bound $C|\lambda|^{-3/4}$ for the density of states, and a bound independent of $\lambda$ inside the band. It also gives an $L^2$ density of the Furstenberg measure for all $|E|\le2+|\lambda|$.
* $\lambda_0$ is absolute, but it is not computed. It is extremely small: Section 9.4 uses $\lambda^{-0.0175}\ge C(\log\frac1\lambda)^{130}$, and already with $C=1$ this forces $\lambda<2^{-10^5}$.
* Nothing is proved for larger $\lambda$. For large $\lambda$ the statement is false by Halperin's bound.
* No higher smoothness is proved, and no modulus of continuity of $N_\lambda'$ is stated. The energy of $\nu_E$ in the frequencies $2^N\le|k|\le2^{N+1}$ is bounded only by (8.9), a negative power of $N$ and not of $2^N$. Whether $N_\lambda\in C^k$ for $|\lambda|\le\lambda_0(k)$ without arithmetic conditions remains open here. It is also not proved that $f_E$ is bounded or continuous.
* The power $|\lambda|^{-3/4}$ in Theorem A(ii) is not claimed to be optimal.
* Only the fair two-valued potential is treated. The symmetry is used in Lemmas 1.2, 3.3 and 9.3 (parallelogram identity), in (1.1) and in Section 9; the integrality of the entries as polynomials in $E,\lambda$ is used in Section 3.

### 11.2 What is new and what is due to others

*Due to others.* The question, the expectation that the answer is positive, and the use of $L^2$ methods for the projective action are Bourgain's [B1, B2]. The ping-pong estimates with two unipotents (Lemmas 1.2, 3.2, 9.3) belong to a known circle of ideas: [B2, (0.13)] quotes an estimate of this type for the letters from Shubin, Vakilian and Wolff, and [B2] uses a Galois conjugate of modulus $\ge1$. Lemmas 3.2 and 3.3 were proved for real parameters in the note [P262] of the public repository of the problem; I took the proof from there and extended it to complex parameters. The arithmetic Nullstellensatz is due to Krick, Pardo and Sombra [KPS]. Separation or entropy at depths polynomial in $m$, obtained from algebraic approximation, occurs in [H1] and, according to [H1], in a draft of Kittle and Kogler. The scheme "one increment which carries information, independent of the tail of the product, and about $\log N$ repeated attempts" is in Paik and Shmalo [PS]; [H1] uses a related scheme (information summed over disjoint intervals of scales, first success). I had read [H1] in full before I found the proof above, and its strategy influenced Sections 3, 7 and 8. These recent texts are not refereed. No step of the proof above rests on them; what is used is proved here in full.

*New, as far as I know.* (After this text was complete I was told that another independent proof exists in the project; I have not seen it.) Theorems A and B; the separation estimate uniform in $E$ and $\lambda$ (Proposition 3.1); the propagation theorem (Theorem 8.1) with its $L^2$ energy estimates (Lemma 1.4(4), Lemmas 4.2 and 4.3), the oscillation estimate (Proposition 5.2) and the local smoothing estimate (Proposition 6.1); the density bounds at the scale $2^{-N_1}$ for all energies (Section 9). I did not find formula (2.1) in the sources which I read, but formulas of this kind are natural and may be known.

### 11.3 Steps which I regard as delicate

1. Lemma 1.4(4) and (4.3): a part of $\nu$ of small mass has small energy at *all* scales up to $2^{-N}$. This uses that the kernel $\Phi_n$ is positive and band limited, and it is the reason why the induction hypothesis (4.1) needs the small number $\varepsilon_1$.
2. Lemma 4.3 (points of high concentration): the stopping times $\sigma_I$, and the recursion in which only the constant $\lambda^{-C_8}$ is lost.
3. Section 6: the choice of the cut-offs ($k\le D/40$, $\rho=2^{-D/1000}$, $J$ of length $2^{-4D}$, $Y$) and the freezing of the phase in 6.3.
4. Section 8.1: the joint law of $P$ and of the cell $\mathsf C$, the independence of $\Delta_V$, $B$, $x'$, and the comparison (8.2) of $PV$ with $PV_{\mathsf C}$. In 8.2: conditioning on $\mathcal F_{\tau(h^{(s)})}$, and a constant without powers of $N$ in the main term of (8.7).
5. The order of the choices: $C_2=2000$; $b$; $C_6(b)$; $C_7=\max(C_6,2b+4)$; $\lambda_0(b)$.
6. Section 9.3 (the transition window at the band edge: Lemmas 9.3–9.5) and Section 9.4.
7. Section 3 rests on one deep theorem from the literature, the arithmetic Nullstellensatz with polynomial dependence on the degree for a fixed number of variables.

### 11.4 Numerical observations (not used in the proof)

I made checks in floating point arithmetic. (a) Formulas (2.1) and (2.4) for $\lambda\in\{0.15,0.3\}$ and $E\in\{0.5,1.3,1.9\}$, with $\nu_E$ computed from a discretised transfer operator with $2^{14}$ cells: (2.1) agrees with the increments of $N_\lambda$ in all printed digits (4 significant digits); (2.4) agrees with difference quotients in 4 digits or better, except for a deviation of 1% at $\lambda=0.3$, $E=1.9$, where the density is rough. (b) The orders of the one-step errors in 9.1–9.4 for several small $\lambda$; for 9.1 and 9.2 also in multi-precision arithmetic, down to $\lambda=10^{-24}$ and $\lambda=10^{-12}$ respectively. The orders are as claimed. The final inequality for $\mathsf L_{1/2}$ in 9.1 is not yet true for $\lambda=10^{-24}$, $\varsigma=\lambda^{0.66}$; this is expected, since there the error is smaller than the main term only by the factor $C\lambda^{0.02}$. For $\lambda=0$ formula (2.4) gives $\frac1{2\pi\sin\theta_0}$, $E=2\cos\theta_0$, which is the exact value.

### 11.5 References

* [B1] J. Bourgain, *On the Furstenberg measure and density of states for the Anderson–Bernoulli model at small disorder*, J. Anal. Math. 117 (2012), 273–295; read: arXiv:1101.2148v1, 11 January 2011.
* [B2] J. Bourgain, *An application of group expansion to the Anderson–Bernoulli model*, Geom. Funct. Anal. 24 (2014), 49–62; read: arXiv:1307.6867v1, 25 July 2013.
* [HV] E. Hart, B. Virág, *Hölder continuity of the integrated density of states in the one-dimensional Anderson model*, Comm. Math. Phys. 355 (2017), 839–863; read: arXiv:1506.06385v1, 21 June 2015.
* [KPS] T. Krick, L. M. Pardo, M. Sombra, *Sharp estimates for the arithmetic Nullstellensatz*, read: arXiv:math/9911094v1, 14 November 1999, Theorem 1. (Journal version: Duke Math. J. 109 (2001); not seen, journal data from memory.)
* [PS] J. Paik, Y. Shmalo, *Absolute continuity of Furstenberg measures and barycentric subdivision*, arXiv:2612.37168v1, 22 December 2026 (announcement, unrefereed).
* [H1] S. Hokanson, *An entropy criterion for absolute continuity on the real projective line*, and [H2] S. Hokanson, *Site entropy and the regularity of the density of states in the one-dimensional Anderson model*: https://github.com/shok-ing/maths-2026, folders `papers/projective-line-criterion` and `papers/density-of-states-1d`, commit 1c5569b72d8e908de0c614c833179226c501b7ca, 23 December 2026 (UTC); unrefereed, produced by AI systems. [H1] was read in full, of [H2] the introduction and the last section.
* [KK] S. Kittle, C. Kogler, *On $L^p$ density of self similar measures and Bernoulli Convolutions*, arXiv:2611.17277v1, 12 November 2026 (introduction and Lemma 2.1 read; not used).
* [P262] File `source/hunt-2026-12-29/lit-checks/P262.md` of https://github.com/paatai/bourgain-problems, 29 December 2026 (written by an AI model).

### 11.6 Sources used, files opened, state of checking

*Used in the proof.* [KPS, Theorem 1], quoted with its hypotheses; I read the statement, not its proof. [P262, Section 5]: the proof of Lemmas 3.2 and 3.3 for real parameters; the version for complex parameters is proved in full above. Otherwise only textbook facts (van der Corput's test, Vitali's covering argument, martingale convergence, the strong Markov property, existence of valuation rings, Plancherel's formula).

*Read for background and ideas.* [B1] (Section 0, Theorems 1 and 2), [B2] (Section 0 and the comments in Section 4), [HV] (Theorem 1), [PS], [KK], [H1], [H2]. In the public repository of the problem: the sheets of P183, P263 and P311, the README of P262, and [P262]; besides these only single lines which text searches returned (README, bibliographies). The names of the files in the folders of P319 and P322 there were listed; none of these files was opened.

*Other files.* Of the project's working files, which are not public, the author opened only its instructions and the general rules, and compared this statement with the log of its session.

*State of checking.* I reread every part line by line, and then the assembled text once more. Four proof-reading sub-agents (the same AI model as the author; they worked on a local copy, were told not to open the store, and their logs show no access to it) made a first reading of all sections; they were stopped before a second pass. They reported no mathematical error, and the inaccuracies which they listed are corrected. No human and no other system has checked this text.
