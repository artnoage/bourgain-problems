*Working note of 29 December 2026 (sha256 of the audited file: fd6b52a6a24fac28604879965b9dad3b53cc3f858f131a694488eaad8cd2f862; only names of files are changed here). It proves the inputs (I1) to (I5) of the first note. It is replaced by the paper `papers/p183-lipschitz-density-of-states-anderson-bernoulli.pdf`, in which the corrections of the audits are made. PLAN-2 and PLAN-3 are internal plans that are not needed for the proofs. The proofs were generated using Grok Bot using Grok Build. They are unrefereed and have not been checked by a human.*

# P183, input for the core theorem: hypotheses (H1)–(H4) for all energies \(|E|\le 2+|\lambda|\), edges and centre included

29 December 2026. **Verdict: SOLVED-CLAIM for the assigned part.** The hypotheses (H1)–(H4) of PLAN-3 hold for all \(|E|\le2+|\lambda|\) and all \(0<|\lambda|\le\lambda_0\), with absolute constants and an absolute \(\lambda_0\). This is not by itself a solution of P183: the core theorem, which turns (H1)–(H4) into the Lipschitz bound, is neither proved nor checked here. Written by an AI model (Claude Opus); no human has checked it.

## 0. Setting and results

**Setting.** \(E\in\mathbb R\), \(\lambda\in\mathbb R\setminus\{0\}\), and for \(v=\pm1\)
\[ A_v=A_v(E,\lambda)=\begin{pmatrix}E-\lambda v&-1\\1&0\end{pmatrix},\qquad A_\pm=A_{\pm1}. \]
\(v_1,v_2,\dots\) are independent, \(P(v_i=1)=P(v_i=-1)=\frac12\), and \(W_m=A_{v_1}A_{v_2}\cdots A_{v_m}\). \(\mathbb P^1=\mathbb P^1(\mathbb R)\) carries the angle \(\theta\in\mathbb R/\pi\mathbb Z\). \(|I|\) is the length of an arc \(I\) in the angle, so \(|\mathbb P^1|=\pi\), and \(d(x,y)=|\sin(\theta_x-\theta_y)|\) is the chordal metric. A ball \(\{y:d(x,y)\le r\}\), \(r\le1\), is an arc of length between \(2r\) and \(\pi r\), so it does not matter which of the two is used. \(\nu\) is any probability measure on \(\mathbb P^1\) with \(\nu=\frac12(A_+)_*\nu+\frac12(A_-)_*\nu\). (It is unique by a theorem of Furstenberg, but this is not used.) \(L(E)=\lim_n\frac1n\mathbb E\log\|W_n\|\). Matrix norms are operator norms. \(C,c>0\) are absolute constants that may change from line to line; dependence on parameters is written as \(C_K\) etc.

The change \(\lambda\to-\lambda\) exchanges the two letters and leaves the law of \((W_m)_m\) unchanged. So **\(\lambda>0\) from now on.**

**Theorem 1 (adapted coordinates and exponent; (H1)).** There are absolute constants \(C_0\ge1\), \(\lambda_0>0\) such that for \(0<\lambda\le\lambda_0\) and \(|E|\le2+\lambda\) there are \(g=g(E,\lambda)\in SL_2(\mathbb R)\), a rotation \(R\), a number \(\varepsilon\) and matrices \(X_\pm\) with
\[ gA_\pm g^{-1}=R(1+\varepsilon X_\pm),\qquad \|g\|=\|g^{-1}\|\le2\lambda^{-1/3},\quad \|X_\pm\|\le C_0,\quad \lambda\le\varepsilon\le\lambda^{1/3}. \]
For \(E\ge0\) one can take, with \(c=E/2\) and \(\kappa=\max(|1-c^2|^{1/2},\lambda^{2/3})\),
\[ g=\kappa^{-1/2}\begin{pmatrix}1&-c\\0&\kappa\end{pmatrix},\qquad \varepsilon=\lambda/\kappa\ \text{ if }1-c^2\ge\lambda^{4/3},\qquad \varepsilon=\lambda^{1/3},\ R=1\ \text{ otherwise.} \]
Moreover \(\lambda^2/20736\le L(E)\le C_0\lambda^{1/3}\). The lower bound holds for all real \(E\) and \(0<\lambda\le1\), in the stronger form \(\mathbb E\|W_n\|^{-1}\le\exp(-\lambda^2\lfloor n/2\rfloor/10368)\) for all \(n\ge1\).

**Theorem 2 (base bound, for every starting point and after finite time; (H4)).** There is an absolute \(\lambda_0>0\) such that for \(0<\lambda\le\lambda_0\), \(|E|\le2+\lambda\), every \(x\in\mathbb P^1\), every integer \(j\ge\lambda^{-1/3}\) and every arc \(I\) with \(|I|\ge\exp(-\lambda^{-1/100})\)
\[ P(W_jx\in I)\le\lambda^{-131}|I|,\qquad\text{hence}\qquad \nu(I)\le\lambda^{-131}|I| . \]
The same holds for \(gW_jg^{-1}\) and \(g_*\nu\) with \(g\) from Theorem 1. If \(0\le N\le\lambda^{-1/100}\) and \(f_N(x)=\int\varphi_N(\theta_x-\theta_y)\,d\nu(y)\) with a kernel \(|\varphi_N(t)|\le e^N(1+e^N|t|)^{-2}\) for \(|t|\le\pi/2\), then \(\sup|f_N|\le\lambda^{-132}\).

**Corollary 3 ((H3), and quadratic forms).** Let \(0<b_0<1\). There is \(\lambda_0(b_0)>0\) such that for \(0<\lambda\le\lambda_0(b_0)\), \(|E|\le2+\lambda\) and every arc \(I\)
\[ \nu(I)\ge b_0\ \Rightarrow\ |I|\ge\lambda^{132},\qquad\qquad \nu(I)\le1-b_0\ \Rightarrow\ |\mathbb P^1\setminus I|\ge\lambda^{132}. \]
The same holds with \(\nu\) replaced by \(g_*\nu\), or by the law of \(W_jx\) or of \(gW_jg^{-1}x\) for any \(x\in\mathbb P^1\) and \(j\ge\lambda^{-1/3}\). (If \(b_0\) depends on \(\lambda\), one still has \(|I|\ge b_0\lambda^{131}\) as long as \(b_0>\lambda^{-131}\exp(-\lambda^{-1/100})\).) If \(p\) is a quadratic form on \(\mathbb R^2\) with \(\max_{|w|=1}|p(w)|=1\) and \(w_j\) is a unit vector in \(W_jx\), then \(P(|p(w_j)|\le t)\le\lambda^{-132}t^{1/2}\) for \(t\ge\exp(-\lambda^{-1/100})\), \(0<\lambda\le\lambda_0\), and the same holds for a unit vector whose direction has one of the other laws above.

**Theorem 4 (entropy at polynomial depth; (H2)).** There are absolute constants \(c_0>0\) and \(m_0\) such that for all real \(E\), all \(0<\lambda\le1\) and all \(m\ge\max\big(m_0,\ \log\frac1\lambda,\ (\log(2+|E|))^{1/2}\big)\)
\[ \sup_{B}P\big(\|W_m-B\|\le e^{-m^{11/2}}\big)\le e^{-c_0m}, \]
where \(B\) runs over all real \(2\times2\) matrices.

**Theorem 5 (the same for directions).** In the same range of \(E,\lambda,m\), with absolute constants \(c_0,m_0\),
\[ \sup_{x,y\in\mathbb P^1}P\big(d(W_mx,y)\le e^{-m^{11/2}}\big)\le e^{-c_0m} . \]

**Variants.** (a) *Other metrics, conjugation: \(J=6\).* In the range of Theorem 4, \(\|W_m\|\le e^{2m^3}\) (see (9.1)). So the ball of radius \(e^{-m^6}\) around \(W\in SL_2(\mathbb R)\) for a fixed left-invariant Riemannian metric can meet the set of values of \(W_m\) only inside a norm ball of radius \(e^{-m^{11/2}}\), if \(m\ge m_0\) (where \(m_0\) now depends also on the metric). The same is true for \(gW_mg^{-1}\) with \(g\) from Theorem 1, because \(\|g\|^2\le4\lambda^{-2/3}\le4e^m\). So Theorems 4 and 5 hold with radius \(e^{-m^6}\) for \(W_m\) and for \(gW_mg^{-1}\), in all these metrics. (b) *Order of the factors.* For fixed \(m\) the products \(A_{v_1}\cdots A_{v_m}\) and \(A_{v_m}\cdots A_{v_1}\) have the same law. (c) *Inverse and transpose.* With \(\mathsf S=\begin{pmatrix}0&1\\1&0\end{pmatrix}\) and \(\mathsf D=\begin{pmatrix}1&0\\0&-1\end{pmatrix}\) we have \(A_v^{-1}=\mathsf SA_v\mathsf S\) and \(A_v^t=\mathsf DA_v\mathsf D\). So \(W_m^{-1}\), \(W_m^t\) and \(W_m^{-t}\) have the laws of \(\mathsf SW_m\mathsf S\), \(\mathsf DW_m\mathsf D\) and \(\mathsf S\mathsf DW_m\mathsf D\mathsf S\), and all theorems hold for them too.

**How this matches PLAN-3.** (H1): Theorem 1. (H2): Theorem 4 with \(J=6\) and all \(m\ge\log\frac1\lambda\) (which is \(\ge m_0\) for small \(\lambda\)). (H3): Corollary 3. (H4): Theorem 2 with \(N_1=\lambda^{-1/100}\). So one can take \(C_0=132\) (enlarged, if necessary, to the constant of Theorem 1), \(c_1=\frac1{100}\), \(J=6\). The numbers are not optimised.

**Why the edges cost nothing.** The unipotent matrices \(A_-A_+^{-1}=\begin{pmatrix}1&2\lambda\\0&1\end{pmatrix}\) and \(A_-^{-1}A_+=\begin{pmatrix}1&0\\2\lambda&1\end{pmatrix}\) do not depend on \(E\). They give, for every real \(E\), a spectral gap \(\lambda^{\tau}\) (up to logarithms, \(\tau\) as small as we like) for functions on the circle with frequencies between \(\lambda^{-C/\tau}\) and \(\exp(\lambda^{-c\tau})\). The averaging operator of the random walk differs from an average of unitary operators only by the size of the distortion of the letters, which is \(O(\lambda^{1/3})\) in the coordinates of Theorem 1, at every energy of the spectrum. Since \(\lambda^{2\tau}\gg\lambda^{1/3}\), the gap wins at every energy, and no analysis of the three regimes near \(|E|=2\) and no separate treatment of \(E=0\) is needed. In particular Theorem 2 gives a new proof of the base bound in the bulk.

**Plan.** Section 1: conventions and two lemmas. Section 2: Theorem 1. Sections 3–6: Theorem 2 and Corollary 3. Sections 7–10: Theorems 4 and 5. Section 11: scope, sources, checks.

## 1. Conventions and two lemmas

**1.1 Matrices.** \(X=\begin{pmatrix}0&1\\0&0\end{pmatrix}\), \(Y=\begin{pmatrix}0&0\\1&0\end{pmatrix}\), \(H=\begin{pmatrix}1&0\\0&-1\end{pmatrix}\), so \([X,Y]=H\), \([H,X]=2X\), \([Y,H]=2Y\), where \([P,Q]=PQ-QP\) in \(\mathfrak{sl}_2(\mathbb R)\). For group elements \([a,b]=aba^{-1}b^{-1}\). \(J=Y-X\) generates the rotations: \(J(x_1,x_2)^t=(-x_2,x_1)^t\). Put \(s=2\lambda\). For every \(E\) one computes
\[ u:=A_-A_+^{-1}=\begin{pmatrix}1&s\\0&1\end{pmatrix}=e^{sX},\qquad v:=A_-^{-1}A_+=\begin{pmatrix}1&0\\s&1\end{pmatrix}=e^{sY}. \tag{1.1} \]
These identities are polynomial and hold for complex \(E,\lambda\) too. For \(g\in SL_2(\mathbb R)\): \(\|g^{-1}\|=\|g\|\ge1\).

**1.2 The action on the circle.** \(S^1=\mathbb R/2\pi\mathbb Z\), \(e(\theta)=(\cos\theta,\sin\theta)\), \(e^\perp(\theta)=(-\sin\theta,\cos\theta)\). For \(g\in SL_2(\mathbb R)\) define \(\tau_g:S^1\to S^1\) by \(g\,e(\theta)=|g\,e(\theta)|\,e(\tau_g\theta)\). Then \(\tau_{gh}=\tau_g\tau_h\), and \(\det g=1\) gives \(\tau_g'(\theta)=|g\,e(\theta)|^{-2}\in[\|g\|^{-2},\|g\|^2]\). All norms of functions are those of \(L^2(S^1,d\theta/2\pi)\). The formula
\[ \rho_gf(\theta)=\tau_{g^{-1}}'(\theta)^{1/2}f(\tau_{g^{-1}}\theta)=|g^{-1}e(\theta)|^{-1}f(\tau_{g^{-1}}\theta) \tag{1.2} \]
defines a unitary representation, \(\rho_g\rho_h=\rho_{gh}\), and \(|\rho_gf|^2d\theta\) is the image of \(|f|^2d\theta\) under \(\tau_g\). \(e_n(\theta)=e^{in\theta}\). We say that \(f\) *has spectrum in* \(M\subset\mathbb Z\) if \(\hat f(n)=0\) for \(n\notin M\). \(\Pi_{\le M}\) is the orthogonal projection onto the functions with spectrum in \(|n|\le M\), and \(\Pi_{>M}=1-\Pi_{\le M}\).

**1.3 Derivations.** For \(M\in\mathfrak{sl}_2(\mathbb R)\) and smooth \(f\) let \(\delta_Mf=\frac{d}{dt}\big|_{t=0}\rho_{e^{tM}}f\). Expanding (1.2) with \(g^{-1}e=e-tMe+O(t^2)\) gives
\[ \delta_Mf=-\xi_Mf'-\tfrac12\xi_M'f,\qquad \xi_M=\langle Me,e^\perp\rangle,\quad \xi_M'=-2\langle Me,e\rangle . \tag{1.3} \]
\(\xi_M\) is a trigonometric polynomial with spectrum in \(\{-2,0,2\}\), \(|\xi_M|\le\|M\|\), \(|\xi_M'|\le2\|M\|\), and \(M\mapsto\delta_M\) is linear. Hence, if \(f\) has spectrum in \(|n|\le N\), then
\[ \delta_Mf\text{ has spectrum in }|n|\le N+2,\qquad \|\delta_Mf\|\le\|M\|(N+1)\|f\| . \tag{1.4} \]
Since \(\langle Je,e^\perp\rangle=1\), \(\delta_J=-\partial\) with \(\partial=d/d\theta\). From \(\rho_q\rho_{e^{tM}}\rho_q^{-1}=\rho_{\exp(tqMq^{-1})}\),
\[ \rho_q\delta_M\rho_q^{-1}=\delta_{qMq^{-1}}\qquad(q\in SL_2(\mathbb R)). \tag{1.5} \]
Finally \(\frac d{dt}\rho_{e^{tM}}f=\rho_{e^{tM}}\delta_Mf\) for smooth \(f\), and Taylor's formula with the unitarity of \(\rho\) gives
\[ \|\rho_{e^M}f-f\|\le\|\delta_Mf\|,\qquad \|\rho_{e^M}f-f-\delta_Mf\|\le\tfrac12\|\delta_M^2f\| . \tag{1.6} \]

**Lemma 1.1 (two steps).** Let \(\pi\) be a unitary representation of a group, \(a,b\) two group elements, \(T=\frac12(\pi(a)+\pi(b))\), and \(D(h)=\|h-\pi(ba^{-1})h\|+\|h-\pi(a^{-1}b)h\|\). Then \(\|T^2f\|^2\le\|f\|^2-\frac1{36}D(\pi(a)f)^2\) for all \(f\).

*Proof.* Let \(h=\pi(a)f\), \(\alpha=\|\pi(a)f-\pi(b)f\|=\|h-\pi(ba^{-1})h\|\) and \(\beta=\|h-\pi(a^{-1}b)h\|\). By the parallelogram law \(\|Tf\|^2=\|f\|^2-\frac14\alpha^2\). Since \(Tf-h=\frac12(\pi(b)f-\pi(a)f)\) has norm \(\alpha/2\), \(\|Tf-\pi(a^{-1}b)Tf\|\ge\beta-\alpha\). The left side is \(\|\pi(a)Tf-\pi(b)Tf\|\), so the parallelogram law for \(Tf\) gives \(\|T^2f\|^2\le\|f\|^2-\frac14\alpha^2-\frac14\big((\beta-\alpha)_+\big)^2\). If \(\beta\le2\alpha\), then \(\alpha\ge\frac13(\alpha+\beta)\). If \(\beta>2\alpha\), then \(\beta-\alpha>\frac13(\alpha+\beta)\). In both cases \(\frac14\alpha^2+\frac14((\beta-\alpha)_+)^2\ge\frac1{36}(\alpha+\beta)^2\). \(\square\)

**Lemma 1.2 (ping-pong).** Let \(\mathbb K\) be a field with an absolute value and \(z\in\mathbb K\). Suppose either that \(\mathbb K\subset\mathbb C\) with the usual absolute value and \(|z|>2\), or that the absolute value is non-archimedean and \(|2z|>1\). Let \(\Delta\) be a group generated by \(a_1,a_2\), \(\iota:\Delta\to SL_2(\mathbb K)\) a homomorphism with \(\iota(a_1)=\begin{pmatrix}1&z\\0&1\end{pmatrix}\), \(\iota(a_2)=\begin{pmatrix}1&0\\z&1\end{pmatrix}\), and \(\pi\) a unitary representation of \(\Delta\). Suppose that to every unit vector \(f\) there is a probability measure \(\eta_f\) on \(\mathbb P^1(\mathbb K)\) such that \(\eta_{\pi(\delta)f}(\Omega)=\eta_f(\iota(\delta)^{-1}\Omega)\) and \(|\eta_f(\Omega)-\eta_{f'}(\Omega)|\le2\|f-f'\|\) for all \(\delta\in\Delta\), all unit vectors \(f,f'\) and all sets \(\Omega\) that are images of \(\Omega_1,\Omega_2\) (defined below) under \(\iota(\Delta)\). Then \(\|f-\pi(a_1)f\|+\|f-\pi(a_2)f\|\ge\frac16\) for all unit vectors \(f\).

*Proof.* On \(\mathbb P^1(\mathbb K)\) use \(t=x_1/x_2\in\mathbb K\cup\{\infty\}\). Then \(\iota(a_1)\) acts by \(t\mapsto t+z\) and \(\iota(a_2)\) by \(\frac1t\mapsto\frac1t+z\). Let \(\Omega_1=\{|t|\le1\}\) and \(\Omega_2=\{|\frac1t|\le1\}\), so \(\Omega_1\cup\Omega_2=\mathbb P^1(\mathbb K)\). The sets \(\iota(a_1)^j\Omega_1=\{|t-jz|\le1\}\), \(j=0,1,2\), are pairwise disjoint: a common point of two of them would give \(|z|\le2\) or \(|2z|\le2\) in the first case, and \(|z|\le1\) or \(|2z|\le1\) in the second case; but in the second case \(|z|\ge|2z|>1\), because \(|2|\le1\). In the same way \(\iota(a_2)^j\Omega_2\), \(j=0,1,2\), are pairwise disjoint. For a unit vector \(f\) put \(\alpha_i=\|f-\pi(a_i)f\|\). Then \(\eta_f(\iota(a_i)^j\Omega_i)=\eta_{\pi(a_i^{-j})f}(\Omega_i)\ge\eta_f(\Omega_i)-2j\alpha_i\). Summing over \(j=0,1,2\) we get \(1\ge3\eta_f(\Omega_i)-6\alpha_i\). Adding \(i=1,2\) and using \(\eta_f(\Omega_1)+\eta_f(\Omega_2)\ge1\) we get \(2\ge3-6(\alpha_1+\alpha_2)\). \(\square\)

The second condition on \(\eta_f\) holds whenever \(\eta_f\) is the image of a measure \(|f|^2dm\), because \(\int\big||f|^2-|f'|^2\big|dm\le\||f|-|f'|\|\,\||f|+|f'|\|\le2\|f-f'\|\).

## 2. Adapted coordinates and the Lyapunov exponent: proof of Theorem 1

**2.1 Coordinates.** Let first \(E\ge0\), \(c=E/2\in[0,1+\frac\lambda2]\), \(\kappa=\max(|1-c^2|^{1/2},\lambda^{2/3})\) and \(g=\kappa^{-1/2}\begin{pmatrix}1&-c\\0&\kappa\end{pmatrix}\). For \(\lambda\le\lambda_0\) we have \(|1-c^2|\le1\), so \(\lambda^{2/3}\le\kappa\le1\), \(\det g=1\) and \(\|g\|\le\kappa^{-1/2}(1+c^2+\kappa^2)^{1/2}\le2\kappa^{-1/2}\le2\lambda^{-1/3}\). A direct computation gives, for \(v=\pm1\),
\[ gA_vg^{-1}=\begin{pmatrix}c-\lambda v&(c^2-1-\lambda vc)/\kappa\\ \kappa&c\end{pmatrix}. \tag{2.1} \]

*Case 1: \(1-c^2\ge\lambda^{4/3}\).* Then \(\kappa=(1-c^2)^{1/2}\), and \(R=\begin{pmatrix}c&-\kappa\\\kappa&c\end{pmatrix}\) is a rotation. By (2.1) \(gA_vg^{-1}=R-\lambda v\begin{pmatrix}1&c/\kappa\\0&0\end{pmatrix}\), and the last matrix has norm \((1+c^2/\kappa^2)^{1/2}=1/\kappa\). So \(gA_vg^{-1}=R(1+\varepsilon X_v)\) with \(\varepsilon=\lambda/\kappa\in[\lambda,\lambda^{1/3}]\) and \(\|X_v\|=1\).

*Case 2: \(1-c^2<\lambda^{4/3}\).* Then \(c>0\), \(c^2-1\le\lambda+\frac14\lambda^2\), and \(\kappa^2=\max(|1-c^2|,\lambda^{4/3})\le2\lambda\). Hence \(|c-1|\le|c^2-1|\le2\lambda\), \(|c^2-1|/\kappa\le\kappa\le(2\lambda)^{1/2}\) and \(\lambda c/\kappa\le2\lambda^{1/3}\). By (2.1) all entries of \(gA_vg^{-1}-1\) are \(O(\lambda^{1/3})\). So \(gA_vg^{-1}=1+\varepsilon X_v\) with \(\varepsilon=\lambda^{1/3}\), \(\|X_v\|\le C_0\), and \(R=1\).

The two cases cover all \(E\in[0,2+\lambda]\). For \(E<0\) use \(A_v(E)=-\mathsf DA_{-v}(-E)\mathsf D\). With \(g(E):=\mathsf Dg(-E)\mathsf D\) and \(gA_{\pm}g^{-1}=R(1+\varepsilon X_\pm)\) at the energy \(-E\) we get \(g(E)A_v(E)g(E)^{-1}=(-\mathsf DR\mathsf D)(1+\varepsilon\mathsf DX_{-v}\mathsf D)\), and \(-\mathsf DR\mathsf D\) is a rotation.

**2.2 Upper bound for \(L\).** \(\|W_n\|\le\|g\|^2\|gW_ng^{-1}\|\le\|g\|^2(1+C_0\varepsilon)^n\), so \(L(E)\le C_0\varepsilon\le C_0\lambda^{1/3}\).

**2.3 Lower bound for \(L\), for all real \(E\) and \(0<\lambda\le1\).** Let \(D(h)=\|h-\rho_uh\|+\|h-\rho_vh\|\) for \(h\in L^2(S^1)\), with \(u,v\) from (1.1). We claim that \(D(h)\ge\frac\lambda{12}\|h\|\). Let \(\|h\|=1\) and \(n_1=\lfloor1/\lambda\rfloor+1\le2/\lambda\), so that \(z:=n_1s>2\). Apply Lemma 1.2 with \(\mathbb K=\mathbb R\), \(a_1=u^{n_1}\), \(a_2=v^{n_1}\), \(\iota\) the inclusion, \(\pi=\rho\), and \(\eta_f\) the image of \(|f|^2d\theta/2\pi\) under \(S^1\to\mathbb P^1(\mathbb R)\). We get \(\|h-\rho_u^{n_1}h\|+\|h-\rho_v^{n_1}h\|\ge\frac16\). The left side is at most \(n_1D(h)\), which proves the claim.

Let \(Q_0=\frac12(\rho_{A_+}^{-1}+\rho_{A_-}^{-1})\). Apply Lemma 1.1 with \(a=A_+^{-1}\), \(b=A_-^{-1}\). Here \(ba^{-1}=v\) and \(a^{-1}b=u^{-1}\), so the functional in the lemma is \(D\), and \(\|Q_0^2f\|^2\le(1-\frac{\lambda^2}{36\cdot144})\|f\|^2\). Hence \(\|Q_0^n\|\le(1-\frac{\lambda^2}{5184})^{\frac12\lfloor n/2\rfloor}\le\exp(-\lambda^2\lfloor n/2\rfloor/10368)\). Now \(Q_0^n1=\mathbb E\,\rho_{G^{-1}}1\) with \(G=A_{v_n}\cdots A_{v_1}\), which has the law of \(W_n\), and \(\langle\rho_{G^{-1}}1,1\rangle=\int|Ge(\theta)|^{-1}\frac{d\theta}{2\pi}\ge\|G\|^{-1}\). Therefore \(\mathbb E\|W_n\|^{-1}\le\langle Q_0^n1,1\rangle\le\|Q_0^n\|\le\exp(-\lambda^2\lfloor n/2\rfloor/10368)\). By Jensen's inequality \(\mathbb E\log\|W_n\|\ge-\log\mathbb E\|W_n\|^{-1}\ge\lambda^2\lfloor n/2\rfloor/10368\), and \(n\to\infty\) gives \(L(E)\ge\lambda^2/20736\). \(\square\)

## 3. Short words close to small unipotent matrices

In this section \(0<s<1\), \(u=e^{sX}\), \(v=e^{sY}\).

**Lemma 3.1.** There is an absolute constant \(C_1\) such that for \(P,Q\in\mathfrak{sl}_2(\mathbb R)\) with \(\|P\|,\|Q\|\le\frac1{C_1}\) we have \([e^P,e^Q]=e^Z\) with \(Z\in\mathfrak{sl}_2(\mathbb R)\) and \(\|Z-[P,Q]\|\le C_1(\|P\|+\|Q\|)\|P\|\|Q\|\).

*Proof.* Expand \(F=e^Pe^Qe^{-P}e^{-Q}-1\) in monomials in \(P,Q\). \(F\) vanishes if \(P=0\) or \(Q=0\), so only monomials that contain both letters remain; those of degree 2 sum up to \(PQ-QP\). With \(p=\|P\|\), \(q=\|Q\|\) the monomials with both letters have total norm at most \((e^{2p}-1)(e^{2q}-1)\), where those of degree 2 are counted with \(4pq\). So \(\|F-[P,Q]\|\le(e^{2p}-1)(e^{2q}-1)-4pq\le C(p+q)pq\). For small \(p,q\) the logarithm \(Z=\log(1+F)=F+O(\|F\|^2)=F+O(p^2q^2)\) is defined, and \(\operatorname{tr}Z=0\) because \(e^{\operatorname{tr}Z}=\det e^Z=1\) and \(\operatorname{tr}Z\) is real. \(\square\)

**Words.** Let \(n\in\mathbb N\) and \(\sigma=ns<1\). Put \(X_1=u^n=e^{\sigma X}\), \(Y_1=v^n=e^{\sigma Y}\), \(c_1=1\), and define words \(H_k\) for even \(k\) and \(X_k,Y_k\) for odd \(k\) recursively.

- \(k\) even: \(k=i+j\) with \(i=j=k/2\) if \(k\equiv2\) mod 4, and \(i=\frac k2-1\), \(j=\frac k2+1\) if \(k\equiv0\) mod 4. Here \(i,j\) are odd. \(H_k=[X_i,Y_j]\), \(c_k=c_ic_j\).
- \(k\ge3\) odd: \(k=i+j\), where \(i\) is the even and \(j\) the odd element of \(\{\frac{k-1}2,\frac{k+1}2\}\). \(X_k=[H_i,X_j]\), \(Y_k=[Y_j,H_i]\), \(c_k=2c_ic_j\).

By induction \(1\le c_k\le2^{k-1}\). Write \(\Xi_k\) for any of these words and \(\Xi\in\{X,Y,H\}\) for its type.

**Lemma 3.2.** (a) The length of \(\Xi_k\) in \(u^{\pm1},v^{\pm1}\) is at most \(10nk^2\). (b) There is an absolute constant \(C_2\) such that, if \(C_2k^3\sigma\le1\), then \(\Xi_k=\exp\big(c_k\sigma^k(\Xi+\mathcal E_k)\big)\) with \(\mathcal E_k\in\mathfrak{sl}_2(\mathbb R)\), \(\|\mathcal E_k\|\le C_2k^3\sigma\).

*Proof.* (a) Let \(n\ell_k\) be the length. \(\ell_1=1\), \(\ell_2=4\), \(\ell_3=10\), \(\ell_4=22\), \(\ell_5=28\), and \(\ell_k=2(\ell_i+\ell_j)\). We show \(\ell_k\le10(k-2)^2\) for \(k\ge3\). This is true for \(k=3,4,5\). For \(k\ge6\) we have \(i,j\ge3\) and \(|i-j|\le2\), so by induction \(\ell_k\le20((i-2)^2+(j-2)^2)\le10((k-4)^2+4)\le10(k-2)^2\).

(b) Let \(\epsilon_k\) be the maximum of \(\|\mathcal E_k\|\) over the types that occur for \(k\); \(\epsilon_1=0\). Suppose that \(\epsilon_i,\epsilon_j\le1\) and that \(\sigma\) is small. Then \(\Xi_i=e^P\), \(\Xi_j'=e^Q\) with \(\|P\|\le2c_i\sigma^i\le(2\sigma)^i\le2\sigma\) and \(\|Q\|\le2c_j\sigma^j\le2\sigma\). The bracket \([P,Q]\) is \(c_ic_j\sigma^k\) times the bracket of the types, up to an error of norm at most \(c_ic_j\sigma^k\cdot6\max(\epsilon_i,\epsilon_j)\). The error in Lemma 3.1 is at most \(C_1\cdot4\sigma\cdot4c_ic_j\sigma^k\). Since the brackets of the types are \([X,Y]=H\), \([H,X]=2X\), \([Y,H]=2Y\), we get \(\epsilon_k\le6\max(\epsilon_i,\epsilon_j)+C\sigma\) with \(i,j\le\frac k2+1\). For \(k\le30\) this gives \(\epsilon_k\le C\sigma\). For \(k>30\) and \(\epsilon_i\le C_2i^3\sigma\), \(\epsilon_j\le C_2j^3\sigma\) it gives \(\epsilon_k\le\big(\frac68(1+\frac2k)^3C_2+Ck^{-3}\big)k^3\sigma\le C_2k^3\sigma\), because \(\frac68(1+\frac2{30})^3<0.92\), if \(C_2\) is large. As long as \(C_2k^3\sigma\le1\) all quantities that were assumed to be small are small (for \(C_2\) large). \(\square\)

**Proposition 3.3.** Let \(0<\tau\le\frac12\) and \(c_2>0\). There is \(s_0=s_0(\tau,c_2)>0\) such that for \(0<s<s_0\) and every \(d\) with \(\exp(-s^{-\tau/4})\le d\le s^{4/\tau}\) there are words \(w_X,w_Y\) in \(u^{\pm1},v^{\pm1}\) of length at most \(80s^{-\tau}(\log\frac1d)^2\) with \(\|w_X-e^{dX}\|\le c_2d\) and \(\|w_Y-e^{dY}\|\le c_2d\).

*Proof.* Let \(y=\log\frac1d/\log\frac1s\ge\frac4\tau\). The interval \([\frac y{1-\tau/2},\frac y{1-\tau}]\) has length \(\frac{y\tau/2}{(1-\tau)(1-\tau/2)}\ge\frac{y\tau}2\ge2\), so it contains an odd integer \(k\). Then \(k\le2y\) and \(d^{1/k}=s^{y/k}\in[s^{1-\tau/2},s^{1-\tau}]\). Let \(\sigma_*=(d/c_k)^{1/k}\). Since \(1\le c_k^{1/k}<2\), \(\frac12d^{1/k}<\sigma_*\le d^{1/k}\). Let \(n=\lceil\sigma_*/s\rceil\) and \(\sigma=ns\). For small \(s\), \(\sigma_*/s\ge\frac12s^{-\tau/2}\ge1\), so \(n\le2\sigma_*/s\le2s^{-\tau}\) and \(\sigma_*\le\sigma\le\sigma_*+s\le\sigma_*(1+2s^{\tau/2})\). For \(s<1/e\) we have \(k\le2y\le2\log\frac1d\le2s^{-\tau/4}\). Hence
\[ 1\le\frac{c_k\sigma^k}d=\Big(\frac\sigma{\sigma_*}\Big)^k\le(1+2s^{\tau/2})^{2s^{-\tau/4}}\le1+Cs^{\tau/4},\qquad C_2k^3\sigma\le Cs^{-3\tau/4}s^{1-\tau}\le Cs^{1/8}. \]
By Lemma 3.2(b) \(\log X_k=dX+O(d(s^{\tau/4}+s^{1/8}))\), and the same with \(Y\). So \(\|X_k-e^{dX}\|\) and \(\|Y_k-e^{dY}\|\) are at most \(c_2d\) if \(s\) is small. By Lemma 3.2(a) the length is at most \(10nk^2\le10\cdot2s^{-\tau}\cdot4y^2\le80s^{-\tau}(\log\frac1d)^2\). \(\square\)

## 4. A spectral gap in a window of frequencies

Fix \(c_3=\frac1{70}\) and \(c_2=\frac1{120}\).

**Lemma 4.1 (one scale).** Let \(N\ge1\), \(d=c_3/N\), and let \(f\) have spectrum in \(N\le|n|\le4N\). If \(g_X,g_Y\in SL_2(\mathbb R)\) satisfy \(\|g_X-e^{dX}\|\le c_2d\) and \(\|g_Y-e^{dY}\|\le c_2d\), then \(\|f-\rho_{g_X}f\|+\|f-\rho_{g_Y}f\|\ge\frac1{280}\|f\|\).

*Proof.* \(\delta_Y-\delta_X=\delta_J=-\partial\), so \(\|\delta_Xf\|+\|\delta_Yf\|\ge\|f'\|\ge N\|f\|\). By (1.4) \(\|\delta_\Xi^2f\|\le(4N+3)(4N+1)\|f\|\le35N^2\|f\|\) for \(\Xi=X,Y\). By (1.6), \(\|f-\rho_{e^{dX}}f\|+\|f-\rho_{e^{dY}}f\|\ge dN\|f\|-35d^2N^2\|f\|=c_3(1-35c_3)\|f\|=\frac1{140}\|f\|\). Write \(g_\Xi=e^{d\Xi}h\). Then \(\|h-1\|\le(1+d)c_2d\), so \(h=e^M\) with \(\|M\|\le1.2\,c_2d\), and \(\|\rho_{g_\Xi}f-\rho_{e^{d\Xi}}f\|=\|\rho_hf-f\|\le\|M\|(4N+1)\|f\|\le6c_2c_3\|f\|\). The two errors together are at most \(12c_2c_3\|f\|=\frac1{700}\|f\|\), and \(\frac1{140}-\frac1{700}>\frac1{280}\). \(\square\)

**Cut-offs.** Fix a real \(\chi\in C_c^\infty((1,4))\) with \(\sum_{l\in\mathbb Z}\chi(2^{-l}t)^2=1\) for all \(t>0\). For \(l\ge0\) let \(\chi_l\) be the Fourier multiplier \(\chi_le_n=\chi(2^{-l}|n|)e_n\).

**Lemma 4.2.** \(\|\rho_{e^M}\chi_l-\chi_l\rho_{e^M}\|\le C\|M\|\) for \(M\in\mathfrak{sl}_2(\mathbb R)\) and \(l\ge0\), with \(C\) depending only on \(\chi\).

*Proof.* On smooth functions the difference is \(\int_0^1\rho_{e^{tM}}[\delta_M,\chi_l]\rho_{e^{(1-t)M}}dt\). By (1.3) \(\delta_Me_n=\sum_{i\in\{-2,0,2\}}b_i(n)e_{n+i}\) with \(|b_i(n)|\le C\|M\|(|n|+1)\), so \([\delta_M,\chi_l]e_n=\sum_ib_i(n)\big(\chi(2^{-l}|n|)-\chi(2^{-l}|n+i|)\big)e_{n+i}\). The difference of the two values of \(\chi\) is at most \(C2^{-l}\), and it vanishes unless \(|n|\le4\cdot2^l+2\). So \(\|[\delta_M,\chi_l]\|\le C\|M\|\). \(\square\)

**Proposition 4.3 (gap in a window).** Let \(0<\tau\le\frac12\). There are \(s_0(\tau)>0\) and an absolute \(c>0\) such that for \(0<s<s_0(\tau)\), \(s^{-4/\tau}\le N_1\le N_2\le c_3\exp(s^{-\tau/4})\) and all \(f\) with spectrum in \(N_1\le|n|\le N_2\)
\[ \|f-\rho_uf\|+\|f-\rho_vf\|\ge c\,s^\tau(\log N_2)^{-5/2}\|f\| ,\qquad u=e^{sX},\ v=e^{sY}. \]

*Proof.* Let \(D\) be the left side. If \(w\) is a word of length \(\ell\) in \(u^{\pm1},v^{\pm1}\), then \(\|f-\rho_wf\|\le\ell D\). Let \(l\) be such that \(\chi_lf\ne0\). Then \(\frac14N_1<2^l<N_2\), in particular \(l\ge0\). Put \(d_l=c_32^{-l}\). Then \(\exp(-s^{-\tau/4})\le c_3/N_2\le d_l\le4c_3/N_1\le s^{4/\tau}\), so Proposition 3.3 gives words \(w_X,w_Y\) of length at most \(\mathcal W:=80s^{-\tau}(\log(N_2/c_3))^2\) with \(\|w_\Xi-e^{d_l\Xi}\|\le c_2d_l\). In particular \(w_\Xi=e^M\) with \(\|M\|\le Cd_l\). By Lemma 4.1 for \(\chi_lf\) with \(N=2^l\), and Lemma 4.2,
\[ \tfrac1{280}\|\chi_lf\|\le\sum_{\Xi}\|\chi_lf-\rho_{w_\Xi}\chi_lf\|\le\sum_\Xi\big(\|\chi_l(f-\rho_{w_\Xi}f)\|+Cd_l\|f\|\big)\le2\mathcal WD+Cd_l\|f\| . \]
There are at most \(C\log N_2\) such \(l\), and \(\sum_ld_l^2\le CN_1^{-2}\). Since \(\sum_l\|\chi_lf\|^2=\|f\|^2\), squaring and summing gives \(\|f\|^2\le C\mathcal W^2D^2\log N_2+CN_1^{-2}\|f\|^2\). For small \(s\) the last term is at most \(\frac12\|f\|^2\), and \(\log(N_2/c_3)\le2\log N_2\). This is the claim. \(\square\)

## 5. Localisation of frequencies

**Lemma 5.1.** Let \(q\in SL_2(\mathbb R)\), \(\|q\|\le B\), \(K\in\mathbb N\), \(1\le N_1\le N_2\), and let \(F\) have spectrum in \(N_1\le|n|\le N_2\). Let \(U\) be \(\rho_q\) or the composition operator \(U_qF=F\circ\tau_q\). Then for \(M\ge0\) and \(M'\ge1\)
\[ \|\Pi_{\le M}UF\|\le\Big(\frac{B^2(M+2K+1)}{N_1}\Big)^KB\|F\|,\qquad \|\Pi_{>M'}UF\|\le\Big(\frac{B^2(N_2+2K+1)}{M'}\Big)^KB\|F\| . \]

*Proof.* Write \(F=\partial^KG\), where \(G\) has the same spectrum and \(\|G\|\le N_1^{-K}\|F\|\).

*\(U=\rho_q\).* By (1.5) and \(\partial=-\delta_J\), \(\rho_q\partial=\delta'\rho_q\) and \(\partial\rho_q=\rho_q\delta''\) with \(\delta'=-\delta_{qJq^{-1}}\), \(\delta''=-\delta_{q^{-1}Jq}\), and both matrices have norm at most \(B^2\). By (1.4) \(\Pi_{\le M}\delta'=\Pi_{\le M}\delta'\Pi_{\le M+2}\) and \(\|\delta'\Pi_{\le M}\|\le B^2(M+1)\). So
\[ \Pi_{\le M}\rho_qF=\Pi_{\le M}(\delta')^K\rho_qG=\Pi_{\le M}\delta'\Pi_{\le M+2}\,\delta'\Pi_{\le M+4}\cdots\delta'\Pi_{\le M+2K}\,\rho_qG \]
has norm at most \((B^2(M+2K+1))^K\|G\|\). Also \(\|\Pi_{>M'}\rho_qF\|\le M'^{-K}\|\partial^K\rho_qF\|=M'^{-K}\|(\delta'')^KF\|\le M'^{-K}(B^2(N_2+2K+1))^K\|F\|\) by (1.4).

*\(U=U_q\).* Let \(\psi_q(\theta)=|q\,e(\theta)|^2\), a trigonometric polynomial with spectrum in \(\{-2,0,2\}\) and \(0<\psi_q\le B^2\). Since \(\tau_q'=1/\psi_q\), \((F\circ\tau_q)'=\psi_q^{-1}F'\circ\tau_q\), that is \(U_q\partial=\psi_q\partial U_q\). Since \(\tau_q'(\theta)=1/\tau_{q^{-1}}'(\tau_q\theta)=\psi_{q^{-1}}(\tau_q\theta)\), also \(\partial U_q=U_q\psi_{q^{-1}}\partial\). The operators \(\psi\partial\) with \(\psi=\psi_{q^{\pm1}}\) change frequencies by at most 2, and \(\|\psi\partial\Pi_{\le M}\|\le B^2M\). Finally \(\|U_q\|\le B\), because \(\int|F\circ\tau_q|^2d\theta=\int|F|^2\tau_{q^{-1}}'d\theta\). So the same two computations work, with \(\delta',\delta''\) replaced by \(\psi_q\partial\), \(\psi_{q^{-1}}\partial\) and an additional factor \(B\). \(\square\)

## 6. The base bound: proof of Theorem 2 and Corollary 3

**6.1 Set-up.** Let \(0<\lambda\le\lambda_0\), \(|E|\le2+\lambda\). Take \(g\) from Theorem 1, and let \(\tilde A_\pm=gA_\pm g^{-1}\), \(\bar\varepsilon=\lambda^{1/3}\). Since \(R\) is a rotation, \(\|\tilde A_\pm\|\le1+C_0\bar\varepsilon\). For functions on \(S^1\) let
\[ \mathcal PF=\tfrac12\big(F\circ\tau_{\tilde A_+}+F\circ\tau_{\tilde A_-}\big),\qquad \mathcal QF=\tfrac12\big(\rho_{\tilde A_+}^{-1}F+\rho_{\tilde A_-}^{-1}F\big)=\tfrac12\sum_\pm|\tilde A_\pm e(\cdot)|^{-1}F\circ\tau_{\tilde A_\pm}. \]
\(|\tilde A_\pm e|^{-1}\) lies between \(\|\tilde A_\pm\|^{-1}\) and \(\|\tilde A_\pm\|\), so \(\big|1-|\tilde A_\pm e|^{-1}\big|\le C_0\bar\varepsilon\). With \(\|F\circ\tau_{\tilde A_\pm}\|\le\|\tilde A_\pm\|\|F\|\) we get \(\|\mathcal P-\mathcal Q\|\le2C_0\bar\varepsilon\), \(\|\mathcal P\|\le2\), \(\|\mathcal Q\|\le1\), and
\[ \|\mathcal P^2-\mathcal Q^2\|\le(\|\mathcal P\|+\|\mathcal Q\|)\|\mathcal P-\mathcal Q\|\le6C_0\bar\varepsilon . \tag{6.1} \]
\(\mathcal P\) is a contraction for the sup norm. For \(\theta\in S^1\), \(\mathcal P^jF(\theta)=\mathbb E\,F(\tau_G\theta)\) with \(G=\tilde A_{v_j}\cdots\tilde A_{v_1}\), and \(G\) has the law of \(gW_jg^{-1}\).

**Proposition 6.1.** For \(0<\lambda\le\lambda_0\), \(|E|\le2+\lambda\), \(\lambda^{-130}\le|n|\le\exp(\lambda^{-1/100})\) and all integers \(j\ge\lambda^{-1/3}\):
\(\ \|\mathcal P^je_n\|_\infty\le|n|^{-2}\).

*Proof.* Let \(j_1=\lfloor\lambda^{-1/3}\rfloor\), \(F_j=\mathcal P^je_n\) and \(K=20\).

*Step 1: \(F_j\) lives on frequencies between \(|n|^{1/2}\) and \(|n|^2\).* Let \(0\le j\le j_1\). \(F_j\) is an average of functions \(e_n\circ\tau_G\) with \(\|G\|\le(1+C_0\bar\varepsilon)^{j}\le e^{C_0}\). Let \(\Pi\) be the projection onto the frequencies \(|n|^{1/2}<|k|\le|n|^2\), \(F_j'=\Pi F_j\), \(F_j''=F_j-F_j'\). By Lemma 5.1 for \(U_G\) with \(N_1=N_2=|n|\), \(M=|n|^{1/2}\), \(M'=|n|^2\),
\[ \|F_j''\|\le C|n|^{-K/2}=C|n|^{-10}. \tag{6.2} \]

*Step 2: gain in two steps.* Lemma 1.1 with \(\pi=\rho\), \(a=\tilde A_+^{-1}\), \(b=\tilde A_-^{-1}\) gives \(\|\mathcal Q^2F_j'\|^2\le\|F_j'\|^2-\frac1{36}\tilde D(\rho_{\tilde A_+}^{-1}F_j')^2\). Here \(ba^{-1}=gvg^{-1}\) and \(a^{-1}b=gu^{-1}g^{-1}\), so \(\tilde D(h)=\|h-\rho_{gvg^{-1}}h\|+\|h-\rho_{gu^{-1}g^{-1}}h\|=D(\rho_g^{-1}h)\) with
\[ D(h)=\|h-\rho_uh\|+\|h-\rho_vh\|. \]
Since \(\rho_g^{-1}\rho_{\tilde A_+}^{-1}=\rho_q\) with \(q=(\tilde A_+g)^{-1}=A_+^{-1}g^{-1}\),
\[ \|\mathcal Q^2F_j'\|^2\le\|F_j'\|^2-\tfrac1{36}D(\rho_qF_j')^2,\qquad \|q\|\le\|A_+\|\|g\|\le C\lambda^{-1/3}. \tag{6.3} \]
Let \(h=\rho_qF_j'\), so \(\|h\|=\|F_j'\|\). Let \(h'\) be the part of \(h\) with frequencies in \(|n|^{1/4}<|k|\le|n|^4\) and \(h''=h-h'\). By Lemma 5.1 for \(\rho_q\) with \(N_1=|n|^{1/2}\), \(N_2=|n|^2\), \(M=|n|^{1/4}\), \(M'=|n|^4\), and because \(\|q\|^2\le C\lambda^{-2/3}\le C|n|^{1/195}\) and \(\|q\|\le C|n|\),
\[ \|h''\|\le\big(C\lambda^{-2/3}|n|^{-1/4}\big)^K C|n|\,\|F_j'\|\le C|n|^{-3}\|F_j'\| . \tag{6.4} \]
Apply Proposition 4.3 to \(h'\) with \(s=2\lambda\), \(\tau=\frac18\), \(N_1=|n|^{1/4}\), \(N_2=|n|^4\). This is allowed: \(|n|^{1/4}\ge\lambda^{-32.5}\ge s^{-32}=s^{-4/\tau}\), and \(|n|^4\le\exp(4\lambda^{-1/100})\le c_3\exp((2\lambda)^{-1/32})=c_3\exp(s^{-\tau/4})\) for small \(\lambda\). We get
\[ D(h)\ge D(h')-4\|h''\|\ge c\lambda^{1/8}(\log|n|)^{-5/2}\|h'\|-4\|h''\|\ge c'\lambda^{1/8}(\log|n|)^{-5/2}\|F_j'\| , \]
because \(\|h'\|\ge\|F_j'\|-\|h''\|\), and \(|n|^{-3}\) is much smaller than \(\lambda^{1/8}(\log|n|)^{-5/2}\ge\lambda^{1/8+1/40}\). With (6.3): \(\|\mathcal Q^2F_j'\|\le(1-\gamma)\|F_j'\|\), where
\[ \gamma=c''\lambda^{1/4}(\log|n|)^{-5}\ge c''\lambda^{\frac14+\frac1{20}}=c''\lambda^{3/10}. \]

*Step 3: iteration.* \(F_{j+2}=\mathcal P^2F_j=\mathcal Q^2F_j'+(\mathcal P^2-\mathcal Q^2)F_j'+\mathcal P^2F_j''\). Since \(\frac3{10}<\frac13\), \(6C_0\bar\varepsilon\le\frac\gamma2\) for small \(\lambda\). So (6.1) and (6.2) give
\[ \|F_{j+2}\|\le\big(1-\tfrac\gamma2\big)\|F_j\|+C|n|^{-10}\qquad(0\le j\le j_1-2). \]
Let \(j_2=2\lfloor j_1/2\rfloor\ge\frac12\lambda^{-1/3}\). Then
\[ \|F_{j_2}\|\le e^{-\gamma j_2/4}+\tfrac{C}{\gamma}|n|^{-10}\le\exp(-c\lambda^{\frac3{10}-\frac13})+C\lambda^{-3/10}|n|^{-10}\le2|n|^{-6}, \]
because \(\lambda^{\frac3{10}-\frac13}=\lambda^{-1/30}\) is much larger than \(6\log|n|\le6\lambda^{-1/100}\).

*Step 4: sup norm.* \(\|(e_n\circ\tau_G)'\|_\infty\le|n|\|G\|^2\), so \(\|F_{j_2}'\|_\infty\le C|n|\) (here \('\) is the derivative). For \(F\in C^1(S^1)\) we have \(\|F\|_\infty^2\le\|F\|^2+4\pi\|F\|\|F'\|\): integrate \((|F|^2)'\) from \(\theta'\) to \(\theta\) and average over \(\theta'\). So \(\|F_{j_2}\|_\infty^2\le4|n|^{-12}+C|n|^{-6}|n|\le C|n|^{-5}\) and \(\|F_{j_2}\|_\infty\le C|n|^{-5/2}\le|n|^{-2}\). Since \(\mathcal P\) is a contraction for the sup norm and \(j_2\le\lambda^{-1/3}\), the bound holds for all \(j\ge\lambda^{-1/3}\). \(\square\)

**6.2 Proof of Theorem 2.** Let \(j\ge\lambda^{-1/3}\), \(x\in\mathbb P^1\), let \(\theta\in S^1\) represent \(x\), and let \(\zeta\) be the law on \(S^1\) of \(\tau_G\theta\), where \(G\) has the law of \(gW_jg^{-1}\). By Proposition 6.1 \(|\int e_{-n}d\zeta|\le|n|^{-2}\) for \(\lambda^{-130}\le|n|\le\exp(\lambda^{-1/100})\), and always \(|\int e_{-n}d\zeta|\le1\). Let \(I\subset\mathbb P^1\) be an arc with \(|I|\ge\exp(-\lambda^{-1/100})\) and \(N=\max(1,\lfloor1/|I|\rfloor)\). Then \(N\le\exp(\lambda^{-1/100})\), \(\frac1N\le2|I|\) and \(\frac{|I|}2\le\frac\pi N\) (recall \(|I|\le\pi\)). The Fejér kernel \(\Phi_N(t)=\sum_{|k|<N}(1-\frac{|k|}N)e^{ikt}=\frac1N\big(\frac{\sin(Nt/2)}{\sin(t/2)}\big)^2\) is \(\ge0\), and \(\Phi_N(t)\ge\frac4{\pi^2}N\) for \(|t|\le\frac\pi N\), because then \(|\sin\frac{Nt}2|\ge\frac{N|t|}\pi\). The preimage of \(I\) in \(S^1\) consists of two arcs \(I_1,I_2\) of length \(|I|\). If \(\theta_i\) is the centre of \(I_i\), then \(1_{I_i}\le\frac{\pi^2}{4N}\Phi_N(\cdot-\theta_i)\), hence
\[ P(gW_jg^{-1}x\in I)=\zeta(I_1)+\zeta(I_2)\le\frac{\pi^2}{2N}\sum_{|k|<N}\Big|\int e_{-k}d\zeta\Big|\le\frac CN\Big(\lambda^{-130}+\sum_{k\ge1}k^{-2}\Big)\le C\lambda^{-130}|I| . \tag{6.5} \]
For \(W_j\) itself: \(P(W_jx\in I)=P(gW_jg^{-1}(gx)\in gI)\) and \(|gI|\le\|g\|^2|I|\le4\lambda^{-2/3}|I|\). If \(|gI|<\exp(-\lambda^{-1/100})\), replace \(gI\) by a larger arc of this length, which is at most \(|I|\). So (6.5) gives \(P(W_jx\in I)\le C\lambda^{-130-2/3}|I|\le\lambda^{-131}|I|\) for small \(\lambda\). Integrating over \(x\) with respect to \(\nu\) (or \(g_*\nu\)) gives the bound for the stationary measures, because \(\nu=\int P(W_jx\in\cdot)\,d\nu(x)\).

For \(f_N\) put \(r=e^{-N}\ge\exp(-\lambda^{-1/100})\) and cover \(\{y:kr\le|\theta_x-\theta_y|<(k+1)r\}\) by two arcs of length \(r\). Then \(|f_N(x)|\le\sum_{k\ge0}r^{-1}(1+k)^{-2}\cdot2\lambda^{-131}r\le4\lambda^{-131}\le\lambda^{-132}\). \(\square\)

**6.3 Proof of Corollary 3.** Let \(\eta\) be one of the measures \(\nu\), \(g_*\nu\), or the law of \(W_jx\) or \(gW_jg^{-1}x\) with \(j\ge\lambda^{-1/3}\). Theorem 2 gives \(\eta(I)\le\lambda^{-131}\max(|I|,\exp(-\lambda^{-1/100}))\) for every arc. If \(\eta(I)\ge b_0>\lambda^{-131}\exp(-\lambda^{-1/100})\), then \(|I|\ge b_0\lambda^{131}\), and this is at least \(\lambda^{132}\) if \(\lambda\le b_0\). For fixed \(b_0\) both conditions hold for small \(\lambda\). The second statement is the first one for the arc \(\mathbb P^1\setminus I\).

Let \(p\) be a quadratic form, \(p(e(\theta))=\alpha+\beta\cos(2\theta-\varphi)\), \(\max(|\alpha+\beta|,|\alpha-\beta|)=|\alpha|+|\beta|=1\). We may assume \(t\le\frac14\), because for \(t>\frac14\) the bound is larger than 1. If \(|\beta|\le\frac14\), then \(|p(e(\theta))|\ge\frac12>t\) for all \(\theta\). If \(|\beta|>\frac14\), then \(|p(e(\theta))|\le t\) implies \(|\cos\psi-a|\le4t\) with \(\psi=2\theta-\varphi\), \(a=-\alpha/\beta\). On \([0,\pi]\) the set of such \(\psi\) is empty or an interval \([\psi_1,\psi_2]\), and with \(\ell=\psi_2-\psi_1\) we have \(8t\ge\cos\psi_1-\cos\psi_2=2\sin\frac{\psi_1+\psi_2}2\sin\frac\ell2\ge2\sin^2\frac\ell2\), so \(\ell\le\pi\sin\frac\ell2\le2\pi\sqrt t\). The same holds on \([-\pi,0]\). So \(\{|p|\le t\}\subset\mathbb P^1\) is contained in two arcs of length at most \(\pi\sqrt t\), and \(\pi\sqrt t\ge\exp(-\lambda^{-1/100})\). By Theorem 2, \(\eta(|p|\le t)\le2\pi\lambda^{-131}t^{1/2}\le\lambda^{-132}t^{1/2}\). \(\square\)

## 7. Exact coincidences at arbitrary complex parameters

For \((E_*,\lambda_*)\in\mathbb C^2\) with \(\lambda_*\ne0\) let \(A_v^*=A_v(E_*,\lambda_*)\in SL_2(\mathbb C)\), \(W_m^*=A_{v_1}^*\cdots A_{v_m}^*\) and \(\Gamma=\langle A_+^*,A_-^*\rangle\). Groups are regarded as discrete groups.

**Proposition 7.1.** There is an absolute \(c_0>0\) such that for all \((E_*,\lambda_*)\in\mathbb C^2\) with \(\lambda_*\ne0\), all \(m\ge2\), all \(g\in SL_2(\mathbb C)\) and every amenable subgroup \(\Theta\subset SL_2(\mathbb C)\)
\[ P(W_m^*\in g\Theta)\le e^{-2c_0m}. \]
In particular (\(\Theta=\{1\}\)) \(P(W_m^*=g)\le e^{-2c_0m}\).

*Proof.* *Step 1: almost invariant vectors.* Let \(\Lambda\) be the left regular representation of \(\Gamma\) on \(\ell^2(\Gamma)\), \((\Lambda(\gamma)f)(h)=f(\gamma^{-1}h)\). Let \(z=2\lambda_*\), \(u_*=A_-^*(A_+^*)^{-1}=\begin{pmatrix}1&z\\0&1\end{pmatrix}\), \(v_*=(A_-^*)^{-1}A_+^*=\begin{pmatrix}1&0\\z&1\end{pmatrix}\) (see (1.1)). We claim that
\[ \|f-\Lambda(u_*)f\|+\|f-\Lambda(v_*)f\|\ge\tfrac1{30}\|f\|\qquad(f\in\ell^2(\Gamma)). \tag{7.1} \]
Let \(\iota:\mathbb Z[z]\to\mathbb K\) be a ring homomorphism into a field with an absolute value. It induces a homomorphism \(\iota:SL_2(\mathbb Z[z])\to SL_2(\mathbb K)\). Let \(k\ge1\) and \(\Delta=\langle u_*^k,v_*^k\rangle\subset\Gamma\cap SL_2(\mathbb Z[z])\). Choose representatives \(\gamma_i\) with \(\Gamma=\bigsqcup_i\Delta\gamma_i\) and a point \(o\in\mathbb P^1(\mathbb K)\), and put \(\Psi(\delta\gamma_i)=\iota(\delta)o\) for \(\delta\in\Delta\). Then \(\Psi(\delta h)=\iota(\delta)\Psi(h)\) for \(\delta\in\Delta\), \(h\in\Gamma\). For a unit vector \(f\in\ell^2(\Gamma)\) let \(\eta_f\) be the image of the probability measure \(|f|^2\) under \(\Psi\); it is defined on all subsets of \(\mathbb P^1(\mathbb K)\). Then \(\eta_{\Lambda(\delta)f}(\Omega)=\eta_f(\iota(\delta)^{-1}\Omega)\), and \(|\eta_f(\Omega)-\eta_{f'}(\Omega)|\le2\|f-f'\|\) by the remark after Lemma 1.2. So Lemma 1.2, with \(\iota(kz)\) in place of \(z\), gives \(\|f-\Lambda(u_*^k)f\|+\|f-\Lambda(v_*^k)f\|\ge\frac16\), and therefore
\[ \|f-\Lambda(u_*)f\|+\|f-\Lambda(v_*)f\|\ge\tfrac1{6k}, \tag{7.2} \]
provided that \(\mathbb K\subset\mathbb C\) and \(|\iota(kz)|>2\), or that \(\mathbb K\) is non-archimedean and \(|\iota(2kz)|>1\). We choose \(\iota\) and \(k\le5\) as follows.

- *\(z\) transcendental.* \(\mathbb Z[z]\) is a polynomial ring. Take \(\mathbb K=\mathbb R\), \(\iota(z)=3\), \(k=1\).
- *\(z\) algebraic, and \(|2z|_w>1\) for some finite place \(w\) of the number field \(\mathbb Q(z)\).* Take the completion \(\mathbb K=\mathbb Q(z)_w\), \(\iota\) the inclusion, \(k=1\).
- *\(z\) algebraic, and \(|2z|_w\le1\) for all finite places \(w\).* Then \(2z\) is an algebraic integer, and \(2z\ne0\). The product of its conjugates \(\sigma(2z)\) over the embeddings \(\sigma:\mathbb Q(z)\to\mathbb C\) is a nonzero integer, so \(|\sigma(2z)|\ge1\) for some \(\sigma\). Take \(\mathbb K=\mathbb C\), \(\iota=\sigma\), \(k=5\): \(|\sigma(5z)|\ge\frac52>2\).

This proves (7.1).

*Step 2: spectral radius.* Let \(T=\frac12(\Lambda(A_+^*)+\Lambda(A_-^*))\). In Lemma 1.1 with \(a=A_+^*\), \(b=A_-^*\) we have \(ba^{-1}=u_*\) and \(a^{-1}b=v_*^{-1}\), so \(D(h)\ge\frac1{30}\|h\|\) and \(\|T^2\|^2\le1-\frac1{36\cdot900}\). Hence, for \(m\ge2\),
\[ \|T^m\|\le\|T^2\|^{\lfloor m/2\rfloor}\le\big(1-\tfrac1{32400}\big)^{\frac12\lfloor m/2\rfloor}\le e^{-2c_0m},\qquad c_0:=\tfrac1{388800}. \]

*Step 3: cosets of amenable subgroups.* If \(g\Theta\cap\Gamma=\varnothing\), the probability is 0. Otherwise we may take \(g\in\Gamma\), and then \(g\Theta\cap\Gamma=g(\Theta\cap\Gamma)\). Subgroups of amenable groups are amenable, so we may assume \(\Theta\subset\Gamma\), \(g\in\Gamma\). Let \(F\subset\Theta\) be finite and not empty. Since \(T^m=\sum_hP(W_m^*=h)\Lambda(h)\),
\[ \|T^m\|\ge\Big\langle T^m\frac{1_F}{|F|^{1/2}},\frac{1_{gF}}{|F|^{1/2}}\Big\rangle=\sum_{h\in\Gamma}P(W_m^*=h)\frac{|hF\cap gF|}{|F|}\ge\sum_{t\in\Theta}P(W_m^*=gt)\frac{|tF\cap F|}{|F|}. \]
Only finitely many \(t\) contribute. By Følner's condition for \(\Theta\) we can choose \(F\) such that \(|tF\cap F|/|F|\) is as close to 1 as we like for all these \(t\). So \(P(W_m^*\in g\Theta)\le\|T^m\|\). \(\square\)

## 8. A planar effective Nullstellensatz

**Lemma 8.1.** Let \(m\ge1\), \(H_0\ge1\), and let \(P_1,\dots,P_M\in\mathbb Z[E,\lambda]\) have total degree at most \(m\) and coefficients of absolute value at most \(H_0\). Suppose that they have no common zero \((E_*,\lambda_*)\in\mathbb C^2\) with \(\lambda_*\ne0\). Then for all \(E,\lambda\in\mathbb C\) with \(0<|\lambda|\le1\)
\[ \max_l|P_l(E,\lambda)|\ge|\lambda|^{3m^2}\max(1,|E|)^{-8m^2}\exp\big(-Cm^4\log(2mH_0)\big). \]

*Proof.* *Step 1: the common factor.* Not all \(P_l\) are zero. Let \(\Delta_0\) be their greatest common divisor in \(\mathbb Q[E,\lambda]\). It has no zero with \(\lambda\ne0\). By the Nullstellensatz every irreducible factor of \(\Delta_0\) over \(\mathbb C\) divides a power of \(\lambda\), so \(\Delta_0\) is a constant times \(\lambda^{k_0}\), \(k_0\le m\). Put \(\tilde P_l=\lambda^{-k_0}P_l\in\mathbb Z[E,\lambda]\). These polynomials have degree at most \(m\), coefficients bounded by \(H_0\), and greatest common divisor 1. Let \(\mathcal I\) be the ideal of \(\mathbb Q[E,\lambda]\) that they generate. All its zeros in \(\mathbb C^2\) have \(\lambda=0\).

*Step 2: elimination.* We may assume \(F:=\tilde P_1\ne0\). If \(F\) is constant, then \(|P_1(E,\lambda)|\ge|\lambda|^{k_0}\) and we are done. Otherwise, for each of the finitely many irreducible factors \(p\) of \(F\) in \(\mathbb Q[E,\lambda]\), the \((r_2,\dots,r_M)\in\mathbb Q^{M-1}\) for which \(p\) divides \(\sum_{l\ge2}r_l\tilde P_l\) form a proper subspace. So there are rational \(r_l\) for which \(G=\sum_{l\ge2}r_l\tilde P_l\) and \(F\) are coprime; in particular \(G\ne0\). We claim that there is a polynomial \(r\in\mathbb Q[\lambda]\setminus\{0\}\) with \(\deg r\le2m^2\) and \(r=aF+bG\), \(\deg a,\deg b\le3m^2\). If \(\deg_EF=0\) take \(r=F\), and if \(\deg_EG=0\) take \(r=G\). Otherwise let \(r\) be the resultant of \(F\) and \(G\) with respect to \(E\). It is not zero, because \(F\) and \(G\) are coprime in \(\mathbb Q(\lambda)[E]\) by Gauss's lemma. It is a determinant of size at most \(2m\) with entries of degree at most \(m\) in \(\lambda\), and the coefficients of \(a\) and \(b\) as polynomials in \(E\) of degree less than \(m\) are minors of this determinant. In the same way there is \(r'\in\mathbb Q[E]\setminus\{0\}\) with \(\deg r'\le2m^2\) and \(r'=a'F+b'G\), \(\deg a',\deg b'\le3m^2\).

*Step 3: a power of \(\lambda\) in \(\mathcal I\).* Since \(r,r'\in\mathcal I\), \(\mathcal B=\mathbb Q[E,\lambda]/\mathcal I\) has finite dimension. For \(\mu\in\mathbb C\setminus\{0\}\) the polynomials in \(\mathcal I\) and \(\lambda-\mu\) have no common zero, so \(\lambda-\mu\) is invertible in \(\mathcal B\otimes\mathbb C\). Hence multiplication by \(\lambda\) on \(\mathcal B\) has no eigenvalue except possibly 0. It is nilpotent, and its minimal polynomial \(\lambda^{k_1}\) divides \(r(\lambda)\). So \(k_1\le2m^2\) and
\[ \lambda^{k_1}=\sum_lb_l\tilde P_l,\qquad b_l\in\mathbb Q[E,\lambda]. \tag{8.1} \]

*Step 4: bounded degrees.* We show that in (8.1) one can take \(\deg b_l\le8m^2\). Dividing by \(r(\lambda)\) and then by \(r'(E)\), write \(b_l=b_l^0+r\beta_l+r'\beta_l'\) with \(\deg_\lambda b_l^0<\deg r\), \(\deg_Eb_l^0<\deg r'\). Then \(\deg b_l^0\le4m^2\), and \(S:=\lambda^{k_1}-\sum_lb_l^0\tilde P_l\) has degree at most \(4m^2+m\) and lies in the ideal generated by \(r\) and \(r'\). Divide \(S\) by \(r(\lambda)\) and the remainder by \(r'(E)\): \(S=r\beta+r'\beta'+S_2\) with \(\deg_\lambda S_2<\deg r\), \(\deg_ES_2<\deg r'\). Because \(r\) and \(r'\) are polynomials in one variable, these divisions do not increase the total degree, so \(\deg(r\beta),\deg(r'\beta')\le4m^2+m\). The monomials \(E^i\lambda^j\) with \(i<\deg r'\), \(j<\deg r\) are linearly independent modulo \((r,r')\), because \(\mathbb Q[E,\lambda]/(r,r')=\mathbb Q[E]/(r')\otimes\mathbb Q[\lambda]/(r)\). So \(S_2=0\). Insert \(r=aF+bG\), \(r'=a'F+b'G\), \(F=\tilde P_1\), \(G=\sum r_l\tilde P_l\). This gives \(S=\sum_lb_l^1\tilde P_l\) with \(\deg b_l^1\le4m^2+m+3m^2\le8m^2\), and \(b_l^0+b_l^1\) are the desired new coefficients.

*Step 5: Cramer's rule.* Let \(\mathcal V\) be the space of polynomials in \(\mathbb Q[E,\lambda]\) of degree at most \(9m^2\), with the basis of monomials. Its dimension \(N_0\) is at most \(Cm^4\). By Step 4, \(\lambda^{k_1}\) is in the span of the finitely many elements \(E^i\lambda^j\tilde P_l\), \(i+j\le8m^2\), of \(\mathcal V\), whose coordinates are integers of absolute value at most \(H_0\). Choose a maximal linearly independent subset \(q_1,\dots,q_\rho\) of these elements, \(\rho\le N_0\), and write \(\lambda^{k_1}=\sum_ix_iq_i\). Choose \(\rho\) coordinates for which the \(\rho\times\rho\) determinant of the \(q_i\) is not zero. It is an integer, so its absolute value is at least 1, and Cramer's rule gives \(|x_i|\le\rho!H_0^{\rho}\le N_0!H_0^{N_0}\). For \(0<|\lambda|\le1\) it follows that
\[ |\lambda|^{k_1}\le N_0\cdot N_0!H_0^{N_0}\max(1,|E|)^{8m^2}\max_l|\tilde P_l(E,\lambda)| . \]
Since \(\tilde P_l=\lambda^{-k_0}P_l\), \(k_0+k_1\le m+2m^2\le3m^2\) and \(\log(N_0\cdot N_0!H_0^{N_0})\le Cm^4\log(2mH_0)\), the lemma follows. \(\square\)

## 9. Proof of Theorem 4

Let \(0<\lambda\le1\) and \(m\ge\max(m_0,\log\frac1\lambda,(\log(2+|E|))^{1/2})\), with an absolute constant \(m_0\) that is chosen below. Then
\[ \lambda\ge e^{-m},\qquad 2+|E|\le e^{m^2},\qquad \|A_v^{\pm1}\|\le|E|+3\le2e^{m^2},\qquad \|W_m\|\le(2e^{m^2})^m\le e^{2m^3}. \tag{9.1} \]
For a word \(\omega\in\{1,-1\}^m\) let \(W_\omega=A_{\omega_1}\cdots A_{\omega_m}\). Let \(r=e^{-m^{11/2}}\), let \(B\) be a real matrix, and let \(\mathcal S=\{\omega:\|W_\omega-B\|\le r\}\). We may assume that \(\mathcal S\) is not empty.

The entries of \(W_\omega\) are polynomials in \(\mathbb Z[E,\lambda]\) of degree at most \(m\), and the absolute values of the coefficients of one entry sum up to at most \(3^m\) (the corresponding norm is submultiplicative, and the row sums of the letters are at most 3). For \(\omega,\omega'\in\mathcal S\) the four entries of \(W_\omega-W_{\omega'}\) are polynomials of degree at most \(m\) with coefficients bounded by \(H_0=2\cdot3^m\), and at the given real point \((E,\lambda)\) their absolute values are at most \(2r\). Suppose that all these polynomials, for all pairs \(\omega,\omega'\in\mathcal S\), have no common zero \((E_*,\lambda_*)\) with \(\lambda_*\ne0\). Then Lemma 8.1 and (9.1) give
\[ 2e^{-m^{11/2}}\ge\exp\big(-3m^3-8m^4-Cm^4\log(4m3^m)\big)\ge\exp(-C'm^5), \]
which is false for \(m\ge m_0\). So there is a point \((E_*,\lambda_*)\in\mathbb C^2\), \(\lambda_*\ne0\), at which the products \(W_\omega^*\), \(\omega\in\mathcal S\), all coincide. By Proposition 7.1, \(P(\mathcal S)\le e^{-2c_0m}\). \(\square\)

## 10. Proof of Theorem 5

Let \(E,\lambda,m\) be as in Section 9, \(r=e^{-m^{11/2}}\), \(x,y\in\mathbb P^1\), and \(\mathcal S=\{\omega\in\{1,-1\}^m:d(W_\omega x,y)\le r\}\). We may assume that \(\mathcal S\) is not empty. Put \(G_{\omega\omega'}=W_\omega^{-1}W_{\omega'}\) and \(\mathcal G=\{G_{\omega\omega'}:\omega,\omega'\in\mathcal S\}\).

*Step 1: the elements of \(\mathcal G\) are almost triangular.* For \(h\in SL_2(\mathbb R)\) and unit vectors \(w,w'\) in the directions \(p,p'\) we have \(d(hp,hp')=\frac{|\det(hw,hw')|}{|hw||hw'|}\le\|h\|^2d(p,p')\). Since \(d(W_{\omega'}x,W_\omega x)\le2r\), (9.1) gives \(d(G_{\omega\omega'}x,x)\le2e^{4m^3}r\). Let \(x_1\) be a unit vector in \(x\) and \(x_2\perp x_1\) a unit vector. In the basis \((x_1,x_2)\) the lower left entry of \(G\in\mathcal G\) has absolute value \(|\langle Gx_1,x_2\rangle|=|Gx_1|\,d(Gx,x)\le2e^{8m^3}r\). Let \(T_G\) be the upper triangular matrix that we get if we replace this entry by 0. Then \(\|G-T_G\|\le2e^{8m^3}r\), \(|\det T_G-1|\le2e^{12m^3}r\le\frac12\), so \(T_G\) is invertible, \(\|T_G^{\pm1}\|\le e^{Cm^3}\), and \(\|G^{-1}-T_G^{-1}\|\le e^{Cm^3}r\).

*Step 2: double commutators.* If \(a,b,h\) are invertible upper triangular \(2\times2\) matrices, then \([a,b]\) and \(h[a,b]h^{-1}\) are upper triangular with diagonal entries 1, so they commute. Hence for \(a,b,h\in\mathcal G\) the matrix
\[ Q_{a,b,h}=\big[h[a,b]h^{-1},[a,b]\big]-1, \]
in which \([\cdot,\cdot]\) are commutators in the group, satisfies \(\|Q_{a,b,h}\|\le e^{Cm^3}r\): replace the 20 factors \(a^{\pm1},b^{\pm1},h^{\pm1}\) one after the other by \(T_a^{\pm1},T_b^{\pm1},T_h^{\pm1}\). On the other hand \(Q_{a,b,h}+1\) is a product of \(40m\) letters \(A_\pm^{\pm1}\). The entries of \(A_\pm^{\pm1}\) are polynomials in \(\mathbb Z[E,\lambda]\) of degree at most 1, so the entries of \(Q_{a,b,h}\) are polynomials in \(\mathbb Z[E,\lambda]\) of degree at most \(40m\) with coefficients bounded by \(3^{40m}+1\). If these polynomials, for all \(a,b,h\in\mathcal G\), had no common zero with \(\lambda_*\ne0\), then Lemma 8.1 (with \(40m\) in place of \(m\)) and (9.1) would give \(e^{Cm^3}r\ge\exp(-C'm^5)\), which is false for \(m\ge m_0\). So there is \((E_*,\lambda_*)\in\mathbb C^2\) with \(\lambda_*\ne0\) such that, with \(\mathcal G^*=\{(W_\omega^*)^{-1}W_{\omega'}^*:\omega,\omega'\in\mathcal S\}\subset SL_2(\mathbb C)\),
\[ h[a,b]h^{-1}\ \text{ commutes with }\ [a,b]\qquad\text{for all }a,b,h\in\mathcal G^*. \tag{10.1} \]

*Step 3: \(\Theta=\langle\mathcal G^*\rangle\) is solvable.* If \([a,b]\in\{1,-1\}\) for all \(a,b\in\mathcal G^*\), then the image of \(\Theta\) in \(PSL_2(\mathbb C)\) is abelian, and \(\Theta\) is solvable. Otherwise there are \(a_0,b_0\in\mathcal G^*\) with \(n_0=[a_0,b_0]\ne\pm1\). The centraliser \(Z(n)\) in \(SL_2(\mathbb C)\) of a matrix \(n\ne\pm1\) consists of the elements of determinant 1 of the commutative algebra \(\mathbb C1+\mathbb Cn\), and \(Z(n')=Z(n)\) for all \(n'\in Z(n)\setminus\{1,-1\}\). For \(h\in\mathcal G^*\) the matrix \(n'=hn_0h^{-1}\) is in \(Z(n_0)\) by (10.1), so \(hZ(n_0)h^{-1}=Z(hn_0h^{-1})=Z(n_0)\). So \(\Theta\) is contained in the normaliser of \(Z(n_0)\). If \(n_0\) is diagonalisable, \(Z(n_0)\) is conjugate to the group of diagonal matrices, which has index 2 in its normaliser. If not, \(Z(n_0)\) is conjugate to the group of matrices \(\pm\begin{pmatrix}1&t\\0&1\end{pmatrix}\), whose normaliser consists of upper triangular matrices. In both cases the normaliser is solvable, and so is \(\Theta\).

*Step 4: conclusion.* Solvable groups are amenable. Fix \(\omega_0\in\mathcal S\). For \(\omega\in\mathcal S\) we have \(W_\omega^*=W_{\omega_0}^*\cdot(W_{\omega_0}^*)^{-1}W_\omega^*\in W_{\omega_0}^*\Theta\). By Proposition 7.1, \(P(\mathcal S)\le P(W_m^*\in W_{\omega_0}^*\Theta)\le e^{-2c_0m}\). \(\square\)

## 11. Scope, sources, checks

**What this settles.** (H1)–(H4) of PLAN-3 hold uniformly for all \(|E|\le2+|\lambda|\), \(0<|\lambda|\le\lambda_0\), with \(C_0=\max(132,\text{constant of Theorem 1})\), \(c_0\) absolute, \(J=6\), \(c_1=\frac1{100}\). There is no exceptional energy: \(E=0\), \(E=\pm2\), the critical window \(||E|-2|\lesssim\lambda^{4/3}\) and the hyperbolic range up to \(2+|\lambda|\) are included. For the core theorem four additions may be useful. The base bound holds for every starting point and every time \(j\ge\lambda^{-1/3}\), so it can be used conditionally on the past. Theorem 5 is the version of (H2) for \(W_mx\), uniformly in \(x\). Corollary 3 bounds the probability that a quadratic form is small in the direction \(W_jx\). And \(L(E)\ge c\lambda^2\) holds for all real \(E\).

**What this does not settle.**

- It does not prove the Lipschitz bound. The core theorem (from (H1)–(H4) to an \(L^2\) density of \(\nu_E\)) is a separate part, and nothing here checks it.
- Theorem 2 says nothing about scales below \(\exp(-\lambda^{-1/100})\), and its constant \(\lambda^{-131}\) is not sharp.
- \(\lambda_0\), \(m_0\), \(C_0\) are absolute, but their values are not computed. \(\lambda_0\) is extremely small.
- For \(|E|>2+|\lambda|\) there is no spectrum. There only Theorems 4 and 5 and the lower bound for \(L\) are proved.

**On the plan.** The supersolution of PLAN-1, Section 3, is not needed, and I did not check it. In PLAN-2 (A) no common *real* zero *close* to the given point is needed. It is enough to exclude \(\lambda=0\) algebraically (Lemma 8.1), because Proposition 7.1 holds at all complex parameters with \(\lambda_*\ne0\). So no Łojasiewicz inequality and no uniform Tits alternative is quoted, and special parameters such as \(E_*=0\) need no separate treatment.

**Sources, and what is due to others.** No theorem of the following papers is used in the proofs above. The proofs use only textbook facts: Hilbert's Nullstellensatz, resultants, Gauss's lemma, absolute values of number fields, Følner's condition, amenability of solvable groups. The ideas come from these sources, each read at the place cited.

- [P311] *The Anderson–Bernoulli model at small coupling: a spectral gap in a window of frequencies and the density of states at finite scales*, file `p311-gap-window-anderson-bernoulli.tex`, 22 December 2026, unrefereed. From it I take the scheme of Sections 3–6: words in the two unipotent matrices, a lower bound for one dyadic scale, a gap in a window for all \(E\in\mathbb R\) (Theorem 1 there, with \(\lambda^\tau(\log N)^{-5}\) on the right), the two-step inequality (Lemma 1.1 here), and the comparison of the averaging operator with a unitary average. Its Theorem 3 and the remark after it contain the base bound for \(|E|\le2-\delta\), with \(\lambda_0\) depending on \(\delta\).
- J. Bourgain, *An application of group expansion to the Anderson–Bernoulli model*, arXiv:1307.6867v1, 25 July 2013, Section 0. The identities (1.1) are (0.11) there, the coordinates of Theorem 1 in the elliptic case are the Figotin–Pastur transformation (0.16)–(0.17), and the way from a restricted spectral gap to the stationary measure is his. The lower bound \(\|f-\rho_{A_+}f\|+\|f-\rho_{A_-}f\|>c|\lambda|\) for all \(f\), which is behind Section 2.3, is (0.13) there and is attributed to Shubin, Vakilian and Wolff. He assumes \(|E|<2-\delta\) and writes: "We did not explore here how to handle the edges of the spectrum."
- S. Hokanson, with GPT 6.3 Astra, Gemini Neon and Claude, *An entropy criterion for absolute continuity on the real projective line*, `projective-line-criterion/body.tex`, unrefereed, section "Product entropy at polynomial depth": products that are close at depth \(m^J\) coincide at a nearby algebraic parameter. The proof there is for a fixed measure, finds the common zero by minimisation, and uses Breuillard's height gap.
- E. Breuillard, A. Gamburd, *Strong uniform expansion in SL(2,p)*, arXiv:0911.3022v1, 16 November 2009, Sections 2.1 and 2.2: vanishing of commutators \([[w_1,w_2],[w_3,w_4]]\), an effective Nullstellensatz, and the variety of pairs that generate a virtually solvable group. The proof of Theorem 5 is in this spirit.

*New here, as far as I know* (I made only a short search on 29 December 2026): the base bound at all energies of the spectrum, with one choice of coordinates and no separation of regimes, for every starting point after \(\lambda^{-1/3}\) steps; (H2) uniformly for all real \(E\) and \(0<|\lambda|\le1\), with an elementary proof (Lemma 8.1 and Proposition 7.1), and its version for directions; the shorter proof of the gap (balanced commutators instead of the Solovay–Kitaev iteration, \(\delta_Y-\delta_X=-\partial\) for one scale, Lemma 5.1 for the localisation). The known Hölder bounds for the integrated density of states with exponent close to 1 exclude neighbourhoods of \(0\) and \(\pm2\): J. Bourgain, arXiv:1101.2148v1 (11 January 2011), Section 0, and E. Hart, B. Virág, arXiv:1506.06385v1 (21 June 2015), Theorem 1.

**Checks (not part of the proof).** The scripts are next to this file. `check_identities.py`: symbolic verification of (1.1), (1.3), (2.1), of the two cases in Section 2.1 and of the symmetries. `check_words.py`: the words of Section 3 up to \(k=55\) in 400-digit arithmetic (relative error at most \(k\sigma\), length at most \(1.4\,nk^2\)). `check_lemmas.py`: Lemma 1.1 on random unitary matrices, Lemma 4.1 for \(N\le64\), examples for Lemma 5.1, decay of \(\mathcal P^je_n\) at \(\lambda=0.05,\,0.02\) for energies from 0 to \(2+\lambda\). `check_density.py`: for \(\lambda=0.1,\,0.03,\,0.01\) and ten energies between 0 and \(2+\lambda\) the density of \(g_*\nu\) on a grid of \(2^{13}\) cells is at most 8. `check_coincidences.py`: exact atoms of \(W_m\), \(m\le14\), at eleven degenerate parameters, among them parameters where \(\Gamma\) is \(SL_2(\mathbb Z)\) or is generated by elements of finite order.
