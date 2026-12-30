*Working note of 29 December 2026 (sha256 of the audited file: 257282131a6390e6aeb51eb83ffaeac206325472d5eccbf498bc85fcde82df7e; only names of files are changed here). It is replaced by the paper `papers/p183-lipschitz-density-of-states-anderson-bernoulli.pdf`, in which the corrections of the audits are made, above all a correction of the credits: the surplus argument of Section 5 is due to Paik and Shmalo and to Kittle and Kogler. The proofs were generated using Grok Bot using Grok Build. They are unrefereed and have not been checked by a human.*

# P183: at every small coupling the integrated density of states of the one-dimensional Anderson–Bernoulli model is Lipschitz, and even \(C^1\)

**Verdict: SOLVED-CLAIM, given one unaudited input.** The proof below is complete except for five statements, (I1)–(I5) in Section 1.3, which are quoted from the file `NOTE-2-WINDOW-GAP.md` (called [Ed], sha256 `fd6b52a6a24fac28604879965b9dad3b53cc3f858f131a694488eaad8cd2f862`). [Ed] contains proofs of them, which have not been audited; I did not check them. Written by an AI model (Claude Opus), 29 December 2026; no human has checked it.

## 0. Results

**Setting.** \(V=(V_n)_{n\in\mathbb Z}\) independent, \(P(V_n=1)=P(V_n=-1)=\frac12\), \(H=\Delta+\lambda V\) on \(\ell^2(\mathbb Z)\), \((\Delta\psi)_n=\psi_{n+1}+\psi_{n-1}\), \(N(E)=\mathbb E\langle\delta_0,1_{(-\infty,E]}(H)\delta_0\rangle\). For \(v=\pm1\) let \(A_v=A_v(E)=\begin{pmatrix}E-\lambda v&-1\\1&0\end{pmatrix}\), and let \(\nu=\nu_E\) be the stationary probability measure for the projective action of \(A_{+1},A_{-1}\), each with probability \(\frac12\) (it is unique, Lemma 1.1(c)). \(V\) and \(-V\) have the same law, so we assume \(\lambda>0\). \(\Lambda:=1/\lambda\).

There is an absolute constant \(\lambda_0>0\) such that the following holds for \(0<|\lambda|\le\lambda_0\).

**Theorem 1.** For every \(|E|\le2+|\lambda|\) the measure \(\nu_E\) has a density \(f_E\) with respect to the angle, and \(\|f_E\|_{L^2}\le|\lambda|^{-2400}\), \(\|f_E\|_{L^4}\le|\lambda|^{-4800}\).

**Theorem 2.** \(|N(E)-N(E')|\le|\lambda|^{-4800}|E-E'|\) for all \(E,E'\in\mathbb R\).

**Theorem 3.** \(N\in C^1(\mathbb R)\). For \(|E|\le2+|\lambda|\), \(N'(E)=\frac12\sum_{v=\pm1}\int_{\mathbb R}F_E(t)F_E(E-\lambda v-t)\,dt\), where \(F_E\) is the density of \(\tan x\), \(x\sim\nu_E\). \(N'(E)=0\) for \(|E|\ge2+|\lambda|\).

There is no arithmetic condition on \(\lambda\), and no energy is excluded (\(E=0\) and the band edges are included).

**Plan.** \(\nu\) is decomposed into frequency bands \(\Delta_N\nu\), \(|k|\approx e^N\). Section 1: input, contraction, and \(\nu(I)\le\Lambda^C|I|\) for \(|I|\ge\exp(-\Lambda^{C_3})\), for any given \(C_3\). Section 2: Theorem A says that for \(N\ge\Lambda^{C_3}\) the band \(N\) has \(L^1\)-norm at most \(\exp(-N^{c})\), *provided that the energy of \(\nu\) is bounded at scales \(\ge\exp(-N^{1/2})\)*. A reverse Hölder inequality turns the \(L^1\)-bounds for the bands into an \(L^2\)-bound with a constant that does not deteriorate, so an induction over the scales closes. Sections 3–5: proof of Theorem A. The word \(W\) that acts on \(\nu\) is stopped when its law has information at least \(b\approx N^{1/32}\) between the scales \(e^{-j}\) and \(e^{-j-D}\) around \(W\). Such a time exists: otherwise the *surplus* (information minus \(2\log\|W\|\)), which is at least \(c_0l_0\) after \(l_0\approx N^{1/16}\) letters by (I4), would survive along about \(\Lambda^{12}\log N\) stopping times down to scales so coarse that there is no room for it. Section 6: density of states.

## 1. Setting, input, and first consequences

**1.1 Projective line.** \(\mathbb P=\mathbb P^1(\mathbb R)=\mathbb R/\pi\mathbb Z\) (angle), \(|x-y|\in[0,\frac\pi2]\) is the angular distance, \(B(x,r)\) the closed ball for it (an arc of length \(2r\)), \(d(x,y)=|\sin(x-y)|\), so \(\frac2\pi|x-y|\le d\le|x-y|\). \(e_x\) is a unit vector in the direction \(x\), \(x^\perp=x+\frac\pi2\). For \(g\in SL_2(\mathbb R)\), \(gx\) is the direction of \(ge_x\), and
\[ d(gx,gy)=\frac{d(x,y)}{|ge_x||ge_y|},\qquad g'(x)=|ge_x|^{-2}. \tag{1.1} \]
\(u(g)=2\log\|g\|\ge0\) is the *depth* of \(g\). If \(\|g\|>1\), \(x_g\) is the direction that \(g\) contracts most and \(y_g=g(x_g^\perp)\). By the singular value decomposition \(ge_x=\pm\|g\|\sin(x-x_g)e_{y_g}\pm\|g\|^{-1}\cos(x-x_g)e_{y_g^\perp}\). So
\[ |ge_x|\ge\|g\|d(x,x_g),\qquad d(gx,y_g)\le\frac{\|g\|^{-2}}{d(x,x_g)},\qquad y_{g^{-1}}=x_g,\ \ y_{g^t}=x_g^\perp. \tag{1.2} \]

**1.2 The walk.** \(v_1,v_2,\dots\) are independent fair signs, \(A_\pm=A_{\pm1}(E)\) with \(|E|\le2+\lambda\) are the *letters*, \(\|A_\pm^{\pm1}\|\le3\), \(W_n=A_{v_1}\cdots A_{v_n}\), \(\hat W_n=A_{v_n}\cdots A_{v_1}\). For fixed \(n\) both have the same law. \(\nu\) is the stationary measure: \(\nu=\frac12\sum_\pm(A_\pm)_*\nu\). Because of \(A_v^{-1}=\mathsf SA_v\mathsf S\), \(A_v^t=\mathsf DA_v\mathsf D\) with the orthogonal matrices \(\mathsf S=\begin{pmatrix}0&1\\1&0\end{pmatrix}\), \(\mathsf D=\begin{pmatrix}1&0\\0&-1\end{pmatrix}\), the letters \(A_v^{-1},A_v^t,A_v^{-t}\) are conjugate to \(A_v\) by isometries of \(\mathbb P\). *All statements below about the walk and about \(\nu\) hold for these three other families too, with the image of \(\nu\) under the isometry.* Stationarity gives, for every Borel set \(J\) and every bounded stopping time \(T\) of the sequence \((v_i)\),
\[ \nu(J)=\mathbb E\,\nu(W_T^{-1}J),\qquad \nu(A_v^{-1}J)\le2\nu(J). \tag{1.3} \]

**1.3 Input.** From [Ed] (file `edges/RESULT.md`) I use exactly the following statements. There are absolute \(\lambda_0,c_0,m_0,C_0\) such that for \(0<\lambda\le\lambda_0\), \(|E|\le2+\lambda\):

- (I1) \(\mathbb E\|W_n\|^{-1}\le\exp(-\lambda^2\lfloor n/2\rfloor/10368)\) for \(n\ge1\). There is \(\mathsf g\in SL_2(\mathbb R)\), \(\|\mathsf g\|\le2\Lambda^{1/3}\), with \(\|\mathsf gA_\pm\mathsf g^{-1}\|\le1+C_0\lambda^{1/3}\). The Lyapunov exponent \(L=\lim\frac1n\mathbb E\log\|W_n\|\) satisfies \(\lambda^2/20736\le L\le C_0\lambda^{1/3}\). [Ed, Theorem 1]
- (I2) \(P(W_jx\in I)\le\Lambda^{131}|I|\) for every \(x\in\mathbb P\), every \(j\ge\Lambda^{1/3}\) and every arc \(I\) with \(|I|\ge\exp(-\Lambda^{1/100})\). [Ed, Theorem 2]
- (I3) If \(I\) is an arc and \(\nu(I)\ge\frac14\) or \(\mathsf g_*\nu(I)\ge\frac14\), then \(|I|\ge\lambda^{132}\). [Ed, Corollary 3]
- (I4) \(\sup_BP(\|W_m-B\|\le\exp(-m^{11/2}))\le e^{-c_0m}\) for \(m\ge\max(m_0,\log\Lambda)\), \(B\) over all real \(2\times2\) matrices. [Ed, Theorem 4]
- (I5) For \(\Lambda^{130}\le|n|\le\exp(\Lambda^{1/100})\) and \(j\ge\Lambda^{1/3}\): \(|\mathbb E\exp(in\,\tau_G(\theta))|\le|n|^{-2}\) for all \(\theta\in\mathbb R/2\pi\mathbb Z\), where \(G\) has the law of \(\mathsf gW_j\mathsf g^{-1}\) and \(\tau_G\) is the action of \(G\) on the circle of unit vectors. [Ed, Proposition 6.1]

**Conventions on constants.** \(C,c>0\) are absolute and may change from line to line. "\(\lambda\) small" means \(\lambda\le\lambda_0\), where \(\lambda_0\) depends only on the absolute constants that have been fixed. An absolute constant \(C_3\) is fixed in Section 5 (\(C_3=2000\)); then \(N_1=\lfloor\Lambda^{C_3}\rfloor\), \(A_0=\Lambda^{C_3+275}\), \(M=\Lambda^{C_3+400}\). It is important that the *time* constants (rates in the number of letters, Lemma 1.1 and Sections 3–5) are powers of \(\Lambda\) with exponents independent of \(C_3\).

**Lemma 1.1.** Let \(\alpha=\lambda^3\), and let \(\lambda\) be small. For all \(n\ge0\), \(x,y\in\mathbb P\):

(a) \(\mathbb E|W_ne_x|^{-2\alpha}\le Ce^{-\lambda^6n}\).

(b) \(\mathbb E\,d(W_nx,W_ny)^\alpha\le Ce^{-\lambda^6n}d(x,y)^\alpha\). This also holds with \(\mathsf gW_n\mathsf g^{-1}\) in place of \(W_n\).

(c) \(|\mathbb Ef(W_nx)-\nu(f)|\le C\|f\|_{\rm Lip}e^{-\lambda^6n}\), where \(\|f\|_{\rm Lip}=\|f\|_\infty+\sup_{x\neq y}|f(x)-f(y)|/|x-y|\).

(d) If \(n\ge1\) and \(s\ge\Lambda^7\), then \(P(|\log|W_ne_x|-nL|\ge s)\le2\exp(-\lambda^{13}s^2/n)\) and \(P(|\log\|W_n\|-nL|\ge s)\le4\exp(-\lambda^{13}s^2/n)\).

*Proof.* (a) Let \(n_0=\lceil\Lambda^3\rceil\), \(\rho_0=\exp(-\Lambda^{1/100})\). By (I1) \(\mathbb E\|W_{n_0}\|^{-1}\le e^{-2c_1\Lambda}\) with an absolute \(c_1\), so \(P(\|W_{n_0}\|\le e^{c_1\Lambda})\le e^{-c_1\Lambda}\). Write \(W=W_{n_0}\). One of the two directions \(y\in\{0,\frac\pi2\}\) has \(d(y,y_W)\ge2^{-1/2}\), and then \(d(W^{-1}y,x_W)\le2\|W\|^{-2}\) by (1.2) for \(W^{-1}\). If \(\|W\|>e^{c_1\Lambda}\) and \(d(x,x_W)\le\rho_0\), then \(|x-W^{-1}y|\le4\rho_0\) for one of these two \(y\), and by (I2) for the inverse letters this has probability at most \(C\Lambda^{131}\rho_0\). So, outside an event of probability \(p_0\le C\Lambda^{131}\rho_0+e^{-c_1\Lambda}\), (1.2) gives \(|We_x|\ge\rho_0e^{c_1\Lambda}\ge e^{c_1\Lambda/2}\). On the exceptional event \(|We_x|\ge\|W\|^{-1}\ge3^{-n_0}\). Hence
\[ \mathbb E|W_{n_0}e_x|^{-2\alpha}\le e^{-\alpha c_1\Lambda}+p_0\,3^{2\alpha n_0}\le1-\tfrac12c_1\lambda^2+Cp_0\le1-\tfrac14c_1\lambda^2 . \]
The quantity \(\sup_x\mathbb E|W_ne_x|^{-2\alpha}=\sup_x\mathbb E|\hat W_ne_x|^{-2\alpha}\) is submultiplicative in \(n\), and it is at most \(3^{2\alpha n_0}\le C\) for \(n\le n_0\). This gives (a) with rate \(\frac14c_1\lambda^2/n_0\ge\lambda^6\).

(b) By (1.1), Cauchy–Schwarz and (a). For the conjugated walk note \(\|\mathsf g\|^{-2}d(x,y)\le d(\mathsf gx,\mathsf gy)\le\|\mathsf g\|^2d(x,y)\) and \(\|\mathsf g\|^{4\alpha}\le2\).

(c) \(|\mathbb Ef(W_nx)-\nu(f)|\le\int\mathbb E|f(W_nx)-f(W_ny)|d\nu(y)\), and \(|f(p)-f(q)|\le4\|f\|_{\rm Lip}\,d(p,q)^\alpha\). (In particular \(\nu\) is unique.)

(d) Let \(\varphi(v,x)=\log|A_ve_x|\), \(\bar\varphi=\frac12\sum_v\varphi(v,\cdot)\), \(x_0=x\), \(x_k=A_{v_k}x_{k-1}\). Then \(\log|\hat W_ne_x|=\sum_{k\le n}\varphi(v_k,x_{k-1})\), \(|\varphi|\le2\), \(\|\bar\varphi\|_{\rm Lip}\le C\). By (c) the series \(\psi=\sum_{k\ge0}(P^k\bar\varphi-\nu(\bar\varphi))\), \(P^kf(x)=\mathbb Ef(W_kx)\), converges uniformly, \(\|\psi\|_\infty\le C\Lambda^6\), and \(\psi-P\psi=\bar\varphi-\nu(\bar\varphi)\). So \(\log|\hat W_ne_x|-n\nu(\bar\varphi)=\mathcal M_n+\psi(x_0)-\psi(x_n)\) with a martingale \(\mathcal M_n\) whose increments are at most \(C\Lambda^6\). For \(s\ge\Lambda^7\) Azuma's inequality gives the first bound with \(\nu(\bar\varphi)\) in place of \(L\). The bound for \(\|W_n\|\) follows, because \(|W_ne_0|\le\|W_n\|\le\sqrt2\max(|W_ne_0|,|W_ne_{\pi/2}|)\) (apply the first bound with \(s-1\); the constants leave room for this). Therefore \(L=\nu(\bar\varphi)\). \(\square\)

**Proposition 1.2 (base bound on a longer range of scales).** For every \(C_3\ge1\) and all small \(\lambda\) (depending on \(C_3\)): \(\nu(I)\le\Lambda^{C_3+275}|I|\) for all arcs \(I\) with \(|I|\ge\exp(-\Lambda^{C_3})\).

*Proof.* We work on the circle \(S^1=\mathbb R/2\pi\mathbb Z\) of unit vectors with the conjugated letters \(\tilde A_\pm=\mathsf gA_\pm\mathsf g^{-1}\), \(\tilde W_n=\mathsf gW_n\mathsf g^{-1}\), \(\tilde\nu=\mathsf g_*\nu\). Let \(q=\lceil\Lambda^{1/3}\rceil\). For a function \(h\) on \(S^1\) let
\[ \mathcal Lh(\theta)=\mathbb E\,h(\tau_{\tilde W_q}^{-1}\theta)\,(\tau_{\tilde W_q}^{-1})'(\theta). \]
If \(h\ge0\) is a density with respect to \(d\theta/2\pi\), then \(\mathcal Lh\) is the density of the image after \(q\) steps of the walk.

*Step 1: a smooth almost invariant function.* Let \(n_2=\lfloor\exp(\frac12\Lambda^{1/100})\rfloor\) and let \(K\ge0\) be a trigonometric polynomial of degree at most \(n_2\) with \(\int K\frac{d\theta}{2\pi}=1\) and \(\int K(t)|t|^{1/2}dt\le Cn_2^{-1/2}\) (Jackson kernel). Put \(g_0=1\), \(g_{k+1}=K*\mathcal Lg_k\). Then \(g_k\ge0\), \(\int g_k\frac{d\theta}{2\pi}=1\). The \(n\)-th Fourier coefficient of \(g_{k+1}\) is at most \(1\) in absolute value, it is \(0\) for \(|n|>n_2\), and for \(\Lambda^{130}\le|n|\le n_2\) it is at most \(\sup_\theta|\mathbb Ee^{-in\tau_{\tilde W_q}\theta}|\le|n|^{-2}\) by (I5). Hence \(\|g_k\|_\infty\le C\Lambda^{130}\), and \(|g_k(\theta)-g_k(\theta')|\le C\Lambda^{195}|\theta-\theta'|^{1/2}\) (because \(\sum_n|n|^{1/2}|\hat g_k(n)|\le C\Lambda^{195}\)). Since \(\|\tilde W_q\|\le(1+C_0\lambda^{1/3})^q\le C\), the function \(\mathcal Lg_k\) has the same Hölder bound with another \(C\). So
\[ |g_{k+1}-\mathcal Lg_k|\le\varepsilon_2:=C\Lambda^{195}n_2^{-1/2}. \]
Let \(\delta=\lambda^{C_3+7}\) and \(\bar g=\sum_{k\ge0}(1-\delta)^kg_k\). Then \(1\le\bar g\le C\Lambda^{130}/\delta\), and
\[ \mathcal L\bar g\le\sum_k(1-\delta)^k(g_{k+1}+\varepsilon_2)\le\frac{\bar g}{1-\delta}+\frac{\varepsilon_2}\delta\le(1+2\delta)\bar g, \tag{1.4} \]
because \(\bar g\ge1\) and \(\varepsilon_2\delta^{-2}\to0\) as \(\lambda\to0\).

*Step 2: a supermartingale.* Let \(\tilde W_{kq}\) be the forward products and \(\mathcal X_k(\theta)=\bar g(\tau_{\tilde W_{kq}}^{-1}\theta)(\tau_{\tilde W_{kq}}^{-1})'(\theta)\). Write \(\tilde W_{(k+1)q}=\tilde W_{kq}V\), where \(V\) has the law of \(\tilde W_q\) and is independent of the past. By (1.4) and the chain rule \(\mathbb E(\mathcal X_{k+1}|v_1,\dots,v_{kq})\le(1+2\delta)\mathcal X_k\). Since \(\bar g\ge1\), for every \(\mathbb N_0\)-valued stopping time \(T\) of the filtration \(\sigma(v_1,\dots,v_{kq})\), \(k\ge0\), and every \(K_0\in\mathbb N\)
\[ \mathbb E(\tau^{-1}_{\tilde W_{q(T\wedge K_0)}})'(\theta)\le(1+2\delta)^{K_0}\bar g(\theta)\le(1+2\delta)^{K_0}C\Lambda^{137+C_3}. \tag{1.5} \]
All functions here have period \(\pi\), so (1.5) can be read on \(\mathbb P\).

*Step 3: stopping.* Let \(I\subset\mathbb P\) be an arc, \(\exp(-\Lambda^{C_3})\le|I|\le\frac12\) (for \(|I|>\frac12\) there is nothing to prove), and let \(2I\) be the concentric arc of length \(2|I|\). Let \(T\) be the first \(k\ge0\) with \(\tilde\nu(\tilde W_{kq}^{-1}(2I))\ge\frac12\), and \(K_0=\lceil\Lambda^{C_3+7}\rceil\). By stationarity, as in (1.3),
\[ \tilde\nu(I)=\mathbb E\,\tilde\nu(\tilde W_{q(T\wedge K_0)}^{-1}I)\le P(T\le K_0)+\mathbb E\big[\tilde\nu(\tilde W_{qK_0}^{-1}I);T>K_0\big]. \]
On \(\{T>K_0\}\) we have \(1\le2(1-\tilde\nu(\tilde W_{qK_0}^{-1}(2I)))\). So, if \(X,X'\) are independent with law \(\tilde\nu\) and independent of \(\tilde W\), the last term is at most
\[ 2P(\tilde W_{qK_0}X\in I,\ \tilde W_{qK_0}X'\notin2I)\le2P\big(d(\tilde W_{qK_0}X,\tilde W_{qK_0}X')\ge|I|/\pi\big)\le C|I|^{-1}e^{-\lambda^6qK_0}\le|I| \]
by Lemma 1.1(b), since \(\lambda^6qK_0\ge\Lambda^{C_3+1}\). On \(\{T\le K_0\}\) (I3) gives \(|\tilde W_{qT}^{-1}(2I)|\ge\lambda^{132}\), hence by (1.5)
\[ \lambda^{132}P(T\le K_0)\le\int_{2I}\mathbb E(\tilde W_{q(T\wedge K_0)}^{-1})'(\theta)d\theta\le C|I|\Lambda^{137+C_3}, \]
because \((1+2\delta)^{K_0}\le C\). So \(\tilde\nu(I)\le C\Lambda^{269+C_3}|I|+|I|\). Finally \(\nu(I)=\tilde\nu(\mathsf gI)\) and \(|\mathsf gI|\le4\Lambda^{2/3}|I|\). (If \(|\mathsf gI|<\exp(-\Lambda^{C_3})\), replace \(\mathsf gI\) by a larger arc of this length.) \(\square\)

## 2. Reduction to one estimate for frequency bands

**2.1 Notation.** For \(0<r\le1\) let \(f_r(x)=\nu(B(x,r))/(2r)\), so \(\int_{\mathbb P}f_rdx=1\). By Proposition 1.2 \(f_r\le A_0\) for \(e^{-N_1}\le r\le1\).

*Bands.* The characters of \(\mathbb P=\mathbb R/\pi\mathbb Z\) are \(e^{2ikx}\), \(k\in\mathbb Z\). Fix an even \(\Psi\in C_c^\infty((-2,2))\) with \(0\le\Psi\le1\), \(\Psi=1\) on \([-1,1]\). \(S_R\) is the Fourier multiplier \(\Psi(k/R)\); its kernel is at most \(CR(1+R|x|)^{-2}\). \(\Delta_N:=S_{e^{N+1}}-S_{e^N}\) and \(b_N:=\|\Delta_N\nu\|_{L^1(dx)}\).

*Energy hypothesis* \(\mathrm H(R)\), \(R\ge0\): \((\nu\times\nu)\{|x-y|\le r\}\le M^2r\) for all \(r\in[e^{-R},1]\).

\(\mathrm H(N_1)\) is true, because \(M^2\ge2A_0\). \(\mathrm H(R)\) implies
\[ \nu(B(x,r))\le2Mr^{1/2}\qquad(x\in\mathbb P,\ e^{-R}\le r\le1), \tag{2.1} \]
because \(\nu(B(x,r))^2\le(\nu\times\nu)\{|y-y'|\le2r\}\).

**Theorem A (band estimate).** *There are absolute constants \(C_3\ge1\), \(c_5\in(0,1)\) such that for all small \(\lambda\), all \(|E|\le2+\lambda\) and all integers \(N\ge N_1\): if \(\mathrm H(N^{1/2})\) holds, then \(b_N\le\exp(-N^{c_5})\).*

This is the core of the proof (Sections 3–5). In this section we show that it implies the \(L^2\) bound.

**Proposition 2.1 (reverse Hölder inequality at a finite scale).** *Let \(\lambda\) be small, and let \(0<r\le1\), \(K_0\ge A_0\), \(\delta>0\) be such that \(\int_{\mathbb P}(f_{r'}-K_0)_+dx\le\delta\) for all \(r'\in[r^3,1]\), and let \(\varepsilon_3=\sup_z\nu(B(z,r^2))\). Let \(q\ge2\). There is an absolute \(C\) such that, if \((C\Lambda^{133}K_0)^q(\delta+\varepsilon_3)\le1\), then \(\|f_r\|_{L^q}^q\le(C\Lambda^{133}K_0A_0)^{q-1}\).*

*Proof.* Put \(D_0=\Lambda^{133}\), \(A'=160D_0K_0\), and let \(t\ge12A_0\), \(\mathcal E_t=\{f_r>A't\}\), \(F(s)=\int_{\{f_r>s\}}f_rdx\).

*Step 1: covering.* For \(x\in\mathcal E_t\) let \(\rho(x)\) be the largest \(\rho\in[r,1]\) with \(\nu(B(x,\rho))\ge2\rho t\). It exists because \(\rho=r\) is admissible. If \(r\le\rho\le A'r\), then \(\nu(B(x,\rho))\ge\nu(B(x,r))>2rA't\ge2\rho t\); so \(\rho(x)\ge A'r\) (and \(A'r<1\), because \(2rA't<1\)). For \(\rho>\rho(x)\) we have \(\nu(B(x,\rho))\le2\rho t\) (trivially if \(\rho\ge1\)). Since \(f_\rho\le A_0<t\) for \(\rho\ge e^{-N_1}\), \(\rho(x)<e^{-N_1}\). By Vitali's lemma there are finitely many \(x_i\in\mathcal E_t\), \(\rho_i=\rho(x_i)\), such that the balls \(B(x_i,\rho_i)\) are disjoint and \(\mathcal E_t\subset\bigcup_iB(x_i,5\rho_i)\). Since \(\rho_i\ge r\),
\[ \int_{B(x_i,\rho_i)}f_rdx=\int\frac{|B(x_i,\rho_i)\cap B(y,r)|}{2r}d\nu(y)\ge\tfrac12\nu(B(x_i,\rho_i))\ge\rho_it, \]
and the part of the integral where \(f_r\le t/4\) is at most \(\rho_it/2\). Summing over \(i\) we get \(t\sum_i\rho_i\le2F(t/4)\).

We claim that
\[ \int_{B(x_i,5\rho_i)\cap\mathcal E_t}f_rdx\le\varepsilon\rho_it,\qquad\varepsilon:=CD_0(\delta+\varepsilon_3). \tag{2.2} \]
Then \(F(A't)\le\varepsilon t\sum\rho_i\le2\varepsilon F(t/4)\), that is \(F(4A's)\le2\varepsilon F(s)\) for all \(s\ge s_0:=3A_0\). Hence \(F((4A')^ks_0)\le(2\varepsilon)^k\) and
\[ \int f_r^q\le s_0^{q-1}+\sum_{k\ge0}\big((4A')^{k+1}s_0\big)^{q-1}F((4A')^ks_0)\le3(4A's_0)^{q-1}, \]
provided that \(2\varepsilon(4A')^{q-1}\le\frac12\). This is the proposition.

*Step 2: stopping.* Fix \(i\), \(\rho=\rho_i\), \(I=B(x_i,5\rho)\), \(2I=B(x_i,10\rho)\). Then \(\nu(2I)\le20\rho t\), and \(\nu(2I)\le CA_0e^{-N_1}<\frac14\) by Proposition 1.2. Let \(T\ge1\) be the first \(n\) with \(\nu(W_n^{-1}(2I))\ge\frac14\) (\(T=\infty\) if there is none). By (1.3) \(\nu(W_T^{-1}(2I))<\frac12\) if \(T<\infty\), and \(\frac14P(T<\infty)\le\nu(2I)\), so
\[ P(T<\infty)\le80\rho t. \tag{2.3} \]
For every Borel set \(J\subset B(x_i,8\rho)\) we have \(\nu(J)=\mathbb E[\nu(W_T^{-1}J);T<\infty]\). Indeed \(\nu(J)-\mathbb E[\nu(W_T^{-1}J);T\le n]=\mathbb E[\nu(W_n^{-1}J);T>n]\), and on \(\{T>n\}\) \(1\le\frac43(1-\nu(W_n^{-1}(2I)))\). So this is at most \(\frac43P(W_nX\in J,W_nX'\notin2I)\le\frac43P(|W_nX-W_nX'|\ge2\rho)\) with independent \(X,X'\sim\nu\), which tends to 0 by Lemma 1.1(b).

*Step 3: distortion.* Let \(T<\infty\) and \(g=W_T^{-1}\). The arc \(g(\mathbb P\setminus2I)\) has \(\nu\)-measure at least \(\frac12\), hence length at least \(\lambda^{132}\) by (I3). For \(x\in B(x_i,8\rho)\) and \(y\notin2I\), (1.1) gives \(g'(x)g'(y)=d(gx,gy)^2d(x,y)^{-2}\le d(x,y)^{-2}\). Hence \(\lambda^{132}\le\int_{\mathbb P\setminus2I}g'(y)dy\le g'(x)^{-1}C\rho^{-1}\), and
\[ g'(x)\le D_0/\rho\qquad(x\in B(x_i,8\rho)). \tag{2.4} \]
Next, \(|(\log g')'(x)|\le2\|g\|/|ge_x|\le2D_0/\rho\) for \(x\in B(x_i,7\rho)\): if the most contracted direction \(x_g\) is in \(B(x_i,8\rho)\), then \(\|g\|^2=g'(x_g)\le D_0/\rho\) by (2.4) and \(|ge_x|\ge\|g\|^{-1}\). If not, then \(|ge_x|\ge\|g\|d(x,x_g)\ge\frac2\pi\rho\|g\|\). So on every arc of length at most \(\rho/(4D_0)\) in \(B(x_i,7\rho)\) the function \(g'\) is constant up to a factor 2.

Divide \(I\) into at most \(100D_0\) arcs \(I_k\) of length at most \(\rho/(8D_0)\), let \(I_k^+\) be the \(r\)-neighbourhood of \(I_k\) (note \(r\le\rho/A'\le\rho/(16D_0)\)), and let \(\gamma_k=\sup_{I_k^+}g'\le D_0/\rho\). Then \(g'\ge\frac12\gamma_k\) on \(I_k^+\), and \(gB(x,r)\subset B(gx,\gamma_kr)\) for \(x\in I_k\).

*Step 4: two cases.* If \(\gamma_k\ge r^2\), then \(r_k:=\gamma_kr\in[r^3,1]\) (because \(\gamma_kr\le D_0/A'\le1\)), and for \(x\in I_k\)
\[ \frac{\nu(gB(x,r))}{2r}\le\gamma_kf_{r_k}(gx)\le\frac{D_0K_0}\rho+\gamma_k(f_{r_k}(gx)-K_0)_+,\qquad\int_{I_k}\gamma_k(f_{r_k}(gx)-K_0)_+dx\le2\int_{\mathbb P}(f_{r_k}(z)-K_0)_+dz\le2\delta . \]
If \(\gamma_k<r^2\), then \(gI_k^+\) is an arc of length at most \(r^2\), and
\[ \int_{I_k}\frac{\nu(gB(x,r))}{2r}dx=\int\frac{|\{x\in I_k:g^{-1}y\in B(x,r)\}|}{2r}d\nu(y)\le\nu(gI_k^+)\le\varepsilon_3 . \]
Since \(f_r(x)=\mathbb E[\nu(W_T^{-1}B(x,r))/(2r);T<\infty]\) for \(x\in I\) (Step 2), we get with (2.3): \(f_r(x)\le80D_0K_0t+\mathcal R(x)\) on \(I\) with \(\int_I\mathcal R\,dx\le100D_0\cdot80\rho t(2\delta+\varepsilon_3)\). On \(I\cap\mathcal E_t\) we have \(f_r>A't=2\cdot80D_0K_0t\), so \(f_r\le2\mathcal R\) there. This proves (2.2). \(\square\)

**Proposition 2.2.** *Theorem A implies: for all small \(\lambda\) and all \(|E|\le2+\lambda\), \(\mathrm H(R)\) holds for all \(R\ge0\), \(b_N\le\exp(-N^{c_5})\) for all \(N\ge N_1\), and \(\nu\) has a density \(f\) with \(\|f\|_{L^2}\le M\), \(\|f\|_{L^4}\le M^2\).*

*Proof.* *Step 1.* Let \(0<r'\le1\). If \(r'\ge e^{-N_1}\), then \(f_{r'}\le A_0\). Let \(r'<e^{-N_1}\), \(n=\lfloor1/r'\rfloor\), and let \(\Phi_n(x)=\frac1n\big(\frac{\sin nx}{\sin x}\big)^2=\sum_{|k|<n}(1-\frac{|k|}n)e^{2ikx}\) be the Fejér kernel. It is \(\ge0\), \(\int_{\mathbb P}\Phi_ndx=\pi\), and \(\Phi_n\ge cn\) on \(|x|\le r'\). So \(f_{r'}\le C\,\Phi_n*\nu\). Let \(N''=\lceil\log n\rceil\ge N_1\). Since \(S_{e^{N''}}\) acts as the identity on the frequencies of \(\Phi_n\), \(\Phi_n*\nu=\Phi_n*S_{e^{N_1}}\nu+\sum_{N_1\le N<N''}\Phi_n*\Delta_N\nu\). By the kernel bound and Proposition 1.2 \(\|S_{e^{N_1}}\nu\|_\infty\le CA_0\). Therefore, with an absolute constant \(C_4\),
\[ \int_{\mathbb P}(f_{r'}-C_4A_0)_+dx\le C_4\sum_{N_1\le N<N''}b_N . \tag{2.5} \]

*Step 2: induction.* Suppose that \(\mathrm H(R)\) holds for some integer \(R\ge N_1\). Let \(r=e^{-R'}\), \(R\le R'\le R^2/4\). For \(r'\in[r^3,1]\) the integers \(N<N''\) in (2.5) are at most \(3R'+1\le R^2\). So \(\mathrm H(N^{1/2})\) holds, and Theorem A gives \(b_N\le\exp(-N^{c_5})\). The assumptions of Proposition 2.1 hold with \(K_0=C_4A_0\), \(q=2\) and
\[ \delta=C_4\sum_{N\ge N_1}\exp(-N^{c_5})\le\exp(-\tfrac12N_1^{c_5}),\qquad\varepsilon_3\le\sup_z\nu(B(z,e^{-R}))\le2Me^{-R/2}\le2Me^{-N_1/2}, \]
because \(N_1=\lfloor\Lambda^{C_3}\rfloor\) and \(A_0,M\) are powers of \(\Lambda\), and \(\lambda\) is small. So \(\|f_r\|_2^2\le C\Lambda^{133}A_0^2=C\Lambda^{2C_3+683}\). Since
\[ \int f_r^2dx=\frac1{4r^2}\iint|B(y,r)\cap B(y',r)|d\nu(y)d\nu(y')\ge\frac1{4r}(\nu\times\nu)\{|y-y'|\le r\}, \]
\((\nu\times\nu)\{|y-y'|\le r\}\le4r\|f_r\|_2^2\le M^2r\). So \(\mathrm H(R^2/4)\) holds, in particular \(\mathrm H(R+1)\). By induction \(\mathrm H(R)\) holds for all \(R\), hence \(b_N\le\exp(-N^{c_5})\) for all \(N\ge N_1\).

*Step 3.* Now Proposition 2.1 can be applied for every \(r\le e^{-N_1}\) with \(q=2\) and \(q=4\) and gives \(\|f_r\|_2\le M\), \(\|f_r\|_4\le M^2\). As \(r\to0\), \(f_rdx\to\nu\) weakly, so \(\nu=f\,dx\) with the same bounds. \(\square\)

## 3. Twisted averages and an oscillation estimate

The energy hypothesis \(\mathrm H(R)\) and (2.1) are invariant under isometries, so they also hold for the stationary measures of the inverse and the transposed letters. \(\nu^*\) and \(\nu^t\) denote these measures. The constants \(C,c\) are independent of \(C_3\) and \(M\); "\(\lambda\) small" may depend on \(C_3\).

**3.1 The twisted operator.** For \(\zeta\in\mathbb R\) let \(\mathcal T_\zeta F(x)=\mathbb E\big[|A_{v_1}e_x|^{i\zeta}F(A_{v_1}x)\big]\). Then \(\mathcal T_\zeta^nF(x)=\mathbb E\big[|\hat W_ne_x|^{i\zeta}F(\hat W_nx)\big]\). As in Lemma 1.1 let \(\alpha=\lambda^3\), \([F]_\alpha=\sup_{x\ne y}|F(x)-F(y)|/d(x,y)^\alpha\), and for \(|\zeta|\ge1\)
\[ \|F\|_\zeta=\|F\|_\infty+(\Lambda^7|\zeta|^\alpha)^{-1}[F]_\alpha . \]

**Lemma 3.1.** For \(|\zeta|\ge1\), \(m\ge0\): \(\|\mathcal T_\zeta^mF\|_\infty\le\|F\|_\infty\) and \([\mathcal T_\zeta^mF]_\alpha\le C\Lambda^6|\zeta|^\alpha\|F\|_\infty+Ce^{-\lambda^6m}[F]_\alpha\).

*Proof.* Let \(x_j=\hat W_jx\), \(y_j=\hat W_jy\) with the same letters. The function \(\log|A_\pm e_x|\) has Lipschitz constant at most 9, so \(\big|\log|\hat W_me_x|-\log|\hat W_me_y|\big|\le C\sum_{j<m}d(x_j,y_j)\). Since \(|e^{i\zeta s}-1|\le2|\zeta s|^\alpha\) and \((\sum s_j)^\alpha\le\sum s_j^\alpha\), Lemma 1.1(b) bounds the expected difference of the phases by \(C|\zeta|^\alpha\sum_je^{-\lambda^6j}d(x,y)^\alpha\le C\Lambda^6|\zeta|^\alpha d(x,y)^\alpha\). The difference of the values of \(F\) is estimated by \([F]_\alpha\mathbb Ed(x_m,y_m)^\alpha\). \(\square\)

**Proposition 3.2.** Let \(\lambda\) be small, \(|\zeta|\ge M^{20}\), and suppose \(\mathrm H(2\log|\zeta|)\). Then for all \(n\ge0\) and Lipschitz \(F\): \(\|\mathcal T_\zeta^nF\|_\infty\le|\zeta|e^{-\lambda^8n}\|F\|_{\rm Lip}\).

*Proof.* The scheme is that of [H2, Section 7]. Put \(Z=|\zeta|\), \(m_0=\lceil\Lambda^7\log Z\rceil\), and let \(\|F\|_\zeta\le1\).

*Step 1: the contracted direction.* Let \(g=\hat W_{m_0}\) and \(\mathcal G=\{\|g\|\ge Z^{10\Lambda^3}\}\). By Lemma 1.1(a) \(P(\mathcal G^c)\le Z^{20}\,\mathbb E\|g\|^{-2\alpha}\le CZ^{20}e^{-\lambda^6m_0}\le Z^{-1}\). Let \(X\sim\nu^*\) be independent of \(g\). As \(g^{-1}\) is a product of \(m_0\) inverse letters, \(g^{-1}X\sim\nu^*\). By (2.1), \(P(d(X,y_g)<\frac1{32M^2}\,|\,g)\le\frac12\). If \(d(X,y_g)\ge\frac1{32M^2}\) and \(g\in\mathcal G\), then \(d(g^{-1}X,x_g)\le32M^2\|g\|^{-2}\le\frac14Z^{-2}\) by (1.2) for \(g^{-1}\). Consequently, for \(Z^{-2}\le\rho\le1\),
\[ P(\mathcal G,|x_g-x|\le\rho)\le2\nu^*(B(x,2\rho))\le8M\rho^{1/2}. \tag{3.1} \]
Let \(\omega\) be the law of \(x_g\) restricted to \(\mathcal G\), \(t=Z^{-2}\), and \(\rho_t\) the uniform probability on \([-t,t]\). Taking two independent copies of \((g,X)\) we get in the same way \((\omega\times\omega)\{|x-y|\le2t\}\le4(\nu^*\times\nu^*)\{|x-y|\le4t\}\le16M^2t\), hence
\[ \|\omega*\rho_t\|_{L^2}^2\le\tfrac1{2t}(\omega\times\omega)\{|x-y|\le2t\}\le8M^2. \tag{3.2} \]

*Step 2: convolution structure.* Let \(K(x)=|\sin x|^{i\zeta}\) and \(\theta=\mathbb E[1_{\mathcal G}\|g\|^{i\zeta}F(y_g)\delta_{x_g}]\), a complex measure with \(|\theta|\le\omega\). Let \(g\in\mathcal G\) and \(d(x,x_g)\ge Z^{-1/2}\). By the formula before (1.2), \(|ge_x|^2=\|g\|^2\sin^2(x-x_g)(1+\varepsilon')\) with \(0\le\varepsilon'\le Z\|g\|^{-4}\), so \(\big||ge_x|^{i\zeta}-\|g\|^{i\zeta}K(x-x_g)\big|\le Z^2\|g\|^{-4}\le Z^{-1}\). Also \(d(gx,y_g)\le\|g\|^{-2}Z^{1/2}\) and \(\|g\|^{-2\alpha}\le Z^{-20}\), so \(|F(gx)-F(y_g)|\le\Lambda^7Z^\alpha Z^{-20}Z^{\alpha/2}\le Z^{-1}\). With (3.1) for \(\rho=2Z^{-1/2}\) we get
\[ |\mathcal T_\zeta^{m_0}F(x)-K*\theta(x)|\le CMZ^{-1/4}\qquad(x\in\mathbb P). \]
Let \(\theta_t=\theta*\rho_t\). For \(|v|\le t\) also \(|K*\theta(x)-K*\theta_t(x+v)|\le CMZ^{-1/4}\): the points \(p\) of \(\theta\) with \(|p-x|\le2Z^{-1/2}\) contribute at most \(CMZ^{-1/4}\) by (3.1), and for the other points the arguments of \(K\) differ by at most \(2t\), where \(|K'|\le CZ\cdot Z^{1/2}\); this costs \(CZ^{3/2}t=CZ^{-1/2}\).

*Step 3: \(L^1(\nu)\).* Averaging over \(v\) with respect to \(\rho_t\) and using \(\int\!\!\int h(x+v)d\rho_t(v)d\nu(x)=\int hf_tdx\) with \(f_t\) as in 2.1,
\[ \int|\mathcal T_\zeta^{m_0}F|d\nu\le CMZ^{-1/4}+\|K*\theta_t\|_{L^2}\|f_t\|_{L^2}. \]
\(\|f_t\|_2^2\le\frac1{2t}(\nu\times\nu)\{|y-y'|\le2t\}\le M^2\). By Plancherel \(\|K*\theta_t\|_2\le\sup_k\big|\int_0^\pi K(x)e^{-2ikx}dx\big|\,\|\theta_t\|_2\). The phase \(\zeta\log\sin x-2kx\) has second derivative \(-\zeta/\sin^2x\), of constant sign and modulus at least \(Z\), so by van der Corput's lemma the supremum is at most \(CZ^{-1/2}\). With (3.2) the last product is at most \(CM^2Z^{-1/2}\). Since \(Z\ge M^{20}\), \(\nu(|\mathcal T_\zeta^{m_0}F|)\le CMZ^{-1/4}\).

*Step 4: iteration.* Let \(h=|\mathcal T_\zeta^{m_0}F|\). By Lemma 3.1 \([h]_\alpha\le C\Lambda^7Z^\alpha\). By Lemma 1.1(b) and stationarity
\[ |\mathcal T_\zeta^{2m_0}F(x)|\le\mathbb Eh(\hat W_{m_0}x)\le\nu(h)+C[h]_\alpha e^{-\lambda^6m_0}\le CMZ^{-1/4}, \]
because \(e^{-\lambda^6m_0}\le Z^{-\Lambda}\). Another \(m_0\) steps and Lemma 3.1 give \(\|\mathcal T_\zeta^{3m_0}F\|_\zeta\le CMZ^{-1/4}\le Z^{-1/8}\). So \(\|\mathcal T_\zeta^{3m_0k}F\|_\zeta\le Z^{-k/8}\|F\|_\zeta\) for \(k\in\mathbb N\). Since \(m_0\le2\Lambda^7\log Z\), this gives \(\|\mathcal T_\zeta^nF\|_\infty\le Z^{1/8}\exp(-n\lambda^7/48)\|F\|_\zeta\), and \(\|F\|_\zeta\le C\|F\|_{\rm Lip}\). \(\square\)

**3.2 Oscillation.** For \(w\in\mathfrak{sl}_2(\mathbb R)\) let \(p_w(y)=\det(e_y,we_y)\). This is the derivative at \(s=0\) of the angle of \(\exp(sw)y\). For \(w=\begin{pmatrix}a&b\\c&-a\end{pmatrix}\), \(p_w(y)=\frac{c-b}2+\frac{c+b}2\cos2y-a\sin2y\). So \(\sup|p_w|\ge c\|w\|\), and if \(\|w\|=1\), then for \(0<\tau\le1\) the set \(\{|p_w|\le\tau\}\) is contained in two arcs of length \(C\tau^{1/2}\).

**Lemma 3.3.** Let \(\lambda\) be small, \(D\ge\Lambda^{26}\), \(n=\lceil\Lambda^{10}D\rceil\), and suppose \(\mathrm H(80D)\). Then for all \(x\in\mathbb P\), \(w\in\mathfrak{sl}_2(\mathbb R)\) with \(\|w\|=1\), and \(Q\in\mathbb R\) with \(e^D\le|Q|\le e^{12D}\)
\[ \Big|\mathbb E\exp\big(iQe^{2T_n}p_w(\hat W_nx)\big)\Big|\le\exp(-\lambda^{25}D),\qquad T_n:=\log|\hat W_ne_x|-nL . \]

*Proof.* Note that \(M\) is a power of \(\Lambda\), so \(M^{100}\le e^{D/100}\).

*Cut-offs.* Let \(\chi\in C_c^\infty((-2,2))\), \(\chi=1\) on \([-1,1]\), \(\chi_1(T)=\chi(20T/D)\), \(\chi_2(y)=1-\chi(e^{D/8}p_w(y))\), and
\[ F(T,y)=\chi_1(T)\chi_2(y)\exp(iQe^{2T}p_w(y)). \]
On the support of \(F\): \(|T|\le\frac D{10}\), \(|p_w(y)|\ge e^{-D/8}\). By Lemma 1.1(d), with \(n\le2\Lambda^{10}D\), \(P(|T_n|>\frac D{20})\le2\exp(-\lambda^{24}D)\). By Lemma 1.1(c) applied to a cut-off function and (2.1), \(P(|p_w(\hat W_nx)|<2e^{-D/8})\le CMe^{-D/32}+Ce^{D/8}e^{-\lambda^6n}\le e^{-D/40}\). So the expectation in the lemma differs from \(\mathbb EF(T_n,\hat W_nx)\) by at most \(2\exp(-\lambda^{24}D)+e^{-D/40}\).

*Fourier inversion in \(T\).* Let \(\hat F(\zeta,y)=\frac1{2\pi}\int F(T,y)e^{-i\zeta T}dT\). Then
\[ \mathbb EF(T_n,\hat W_nx)=\int_{\mathbb R}e^{-i\zeta nL}\,\mathcal T_\zeta^n[\hat F(\zeta,\cdot)](x)\,d\zeta . \]

*\(|\zeta|\le M^{20}\).* The phase \(\Phi(T)=Qe^{2T}p_w(y)-\zeta T\) satisfies \(|2Qe^{2T}p_w(y)|\ge2e^{D-D/5-D/8}\ge2e^{D/2}\) on the support, and \(|\zeta|\le e^{D/2}\). So \(|\Phi'|\ge\frac12|2Qe^{2T}p_w|\ge e^{D/2}\), \(|\Phi''|\le4|\Phi'|\), and one integration by parts gives \(|\hat F(\zeta,y)|\le CDe^{-D/2}\). This range contributes at most \(CDM^{20}e^{-D/2}\le e^{-D/4}\).

*\(M^{20}<|\zeta|\le e^{40D}\).* Three integrations by parts in \(T\) give \(\|\hat F(\zeta,\cdot)\|_{\rm Lip}\le|\zeta|^{-3}CDe^{60D}\), because each derivative in \(T\) or \(y\) costs a factor of at most \(C|Q|e^{D/5}+Ce^{D/8}\le Ce^{13D}\). Since \(2\log|\zeta|\le80D\), Proposition 3.2 applies, and the contribution of this range is at most \(\int|\zeta|e^{-\lambda^8n}|\zeta|^{-3}CDe^{60D}d\zeta\le CDe^{60D-\Lambda^2D}\le e^{-D}\).

*\(|\zeta|>e^{40D}\).* Here \(|\hat F(\zeta,y)|\le|\zeta|^{-3}CDe^{39D}\), and the contribution is at most \(CDe^{39D-80D}\le e^{-D}\).

Altogether the expectation is at most \(2\exp(-\lambda^{24}D)+e^{-D/40}+e^{-D/4}+2e^{-D}\le\exp(-\lambda^{25}D)\), since \(\lambda^{24}D\ge\Lambda^2\). \(\square\)

## 4. A smoothing lemma

**Lemma 4.1.** Let \(\lambda\) be small, \(D\ge\Lambda^{26}\), \(j\ge2\Lambda^{10}D\), \(N\in\mathbb N\), \(\beta\in[0,1]\), \(G\in SL_2(\mathbb R)\), \(u(G)>0\), and let \(\omega\) be a probability measure on \(\mathfrak{sl}_2(\mathbb R)\) with
\[ \|v\|\le e^{-j}\ \ (\omega\text{-a.s.}),\qquad\sup_y\omega\big(\{v:\|v-y\|\le e^{-j-D-2}\}\big)\le\beta,\qquad j+4D\le N-u(G)\le j+6D. \tag{4.1} \]
Suppose \(\mathrm H(j)\). Then \(\ \big\|\Delta_N\int(G\exp v)_*\nu\,d\omega(v)\big\|_{L^1}\le CM\big(\beta^{1/2}+\exp(-\lambda^{26}D)\big).\)

*Proof.* The scheme is that of [H1, Section "Cancellation in one frequency band"]; the difference is that the input is cut into arcs whose length is adapted to \(j\), so that only the energy of \(\nu\) is lost.

*Set-up.* Let \(n=\lceil\Lambda^{10}D\rceil\) and \(s=2nL\). Since \(c\lambda^2\le L\le C_0\lambda^{1/3}\), we have \(10D\le s\le\Lambda^{10}D\), so \(j-s\ge\Lambda^{10}D\). Let \(B=W_n\) and \(X\sim\nu\) be independent of each other and of \(v\sim\omega\). By stationarity the measure in the lemma is the law of \(x=G\exp(v)BX\). Divide \(\mathbb P\) into \(m_1\) arcs \(Q_q\) of equal length \(r_1=\pi/m_1\) with centres \(x_q\), where
\[ \tfrac12e^{-(j+7D-s)/2}\le r_1\le e^{-(j+7D-s)/2}. \]
Fix \(q\), let \(z=Bx_q\), \(T=\log|Be_{x_q}|-nL\), and let \(\mathcal G_q\) be the event
\[ |T|\le\tfrac D{100},\qquad\log\|B\|\le nL+\tfrac D{100},\qquad d(z,x_G)\ge e^{-D/100}. \]
By Lemma 1.1(c),(d) and (2.1), \(P(\mathcal G_q^c)\le6\exp(-\lambda^{13}(\frac D{100})^2/n)+CMe^{-D/200}+Ce^{D/100-\lambda^6n}\le\exp(-\lambda^{25}D)\).

*Linearisation on \(\mathcal G_q\).* Let \(X=x_q+u'\), \(|u'|\le\frac12r_1\). We have \(B'(x_q)=e^{-s-2T}\). From \(|Be_{x_q}|\le\|B\|d(x_q,x_B)+\|B\|^{-1}\) we get \(d(x_q,x_B)\ge\frac12e^{-D/50}\), so on \(Q_q\) \(|(\log B')'|\le2\|B\|/|Be_X|\le2/d(X,x_B)\le8e^{D/50}\). Hence \(BX=z+B'(x_q)u'+O(e^{-s+D/25}r_1^2)\). Further \(\exp(v)y=y+p_v(y)+O(\|v\|^2)\) and \(|p_v'|\le4\|v\|\). So \(\exp(v)BX=z+h\) with
\[ h=B'(x_q)u'+p_v(z)+O\big(e^{-s+D/25}r_1^2+e^{-2j}+e^{-j-s+D/50}r_1\big),\qquad|h|\le C(e^{-s+D/50}r_1+e^{-j}). \]
For \(|y-z|\le|h|\) we have \(d(y,x_G)\ge\frac12e^{-D/100}\), so \(|(\log G')'(y)|\le2/d(y,x_G)\le4e^{D/100}\), and \(e^{-u(G)}\le G'(z)\le e^{-u(G)+D/50}\). With \(U:=G'(z)B'(x_q)\) we obtain
\[ x=G(z)+U\Big(u'+\frac{p_v(z)}{B'(x_q)}\Big)+{\rm Err},\qquad|{\rm Err}|\le Ce^{-u(G)+D/10}\big(e^{-s}r_1^2+e^{-2j}+e^{-j-s}r_1\big)\le Ce^{-u(G)-j-6.9D}\le Ce^{-N-0.9D}, \]
because \(r_1^2\le e^{-(j+7D-s)}\), \(j\ge7D\), \(s\ge7D\). The kernel of \(\Delta_N\) has \(L^1\)-norm at most \(C\) and its derivative has \(L^1\)-norm at most \(Ce^N\). So, if we omit the complement of \(\mathcal G_q\) for every \(q\) and drop Err, the \(L^1\)-norm in the lemma changes by at most \(C\exp(-\lambda^{25}D)+Ce^{-0.9D}\).

*Passage to the line.* For \(B\in\mathcal G_q\) let \(\eta_{B,q}\) be the law of \(G(z)+U(u'+p_v(z)/B'(x_q))\) on \(\mathbb R\), where \(v\sim\omega\) and \(X=x_q+u'\) has the law \(\nu|_{Q_q}\); its mass is \(\nu(Q_q)\). Since \(|p_v(z)|/B'(x_q)\le e^{-j+s+D/50}\le r_1\), \(\eta_{B,q}\) is carried by an interval of length \(3Ur_1\) with centre \(G(z)\). \(\Delta_N\eta_{B,q}\) is the periodisation of \(K_N*\eta_{B,q}\), \(K_N(x)=\frac1\pi\int\varphi(e^{-N}\xi)e^{2i\xi x}d\xi\), \(\varphi(\xi)=\Psi(\xi/e)-\Psi(\xi)\), \(|K_N(x)|\le Ce^N(1+e^N|x|)^{-3}\). We have
\[ \log(Ue^N)=N+\log G'(z)-s-2T\in[j-s+3.9D,\ j-s+6.1D]. \tag{4.2} \]
So \(e^NUr_1\ge e^D\), and outside the interval \(J\) of length \(10Ur_1\) with centre \(G(z)\) the \(L^1\)-norm of \(K_N*\eta_{B,q}\) is at most \(Ce^{-2D}\nu(Q_q)\). On \(J\) we use the Cauchy–Schwarz inequality and Plancherel's formula. The Fourier transform of \(\eta_{B,q}\) is
\[ \int e^{-2i\xi x}d\eta_{B,q}(x)=e^{-2i\xi G(z)}\,\hat\nu_q(U\xi)\,\Omega_{B,q}(U\xi),\qquad\hat\nu_q(\eta)=\int_{Q_q}e^{-2i\eta(X-x_q)}d\nu(X),\quad\Omega_{B,q}(\eta)=\int e^{-2i\eta p_v(z)/B'(x_q)}d\omega(v). \]
\(\varphi\) is bounded and supported in \(1\le|\xi|\le2e\). Substituting \(\eta=U\xi\) and using (4.2) we get
\[ \|K_N*\eta_{B,q}\|_{L^1(J)}^2\le10Ur_1\cdot\frac C U\int_{\mathcal I}|\hat\nu_q(\eta)|^2|\Omega_{B,q}(\eta)|^2d\eta,\qquad\mathcal I=\{e^{j-s+3.9D}\le|\eta|\le e^{j-s+6.1D+2}\}. \]
The range \(\mathcal I\) does not depend on \(B\) and \(q\). Now sum over \(q\) and average over \(B\), using the Cauchy–Schwarz inequality twice, \(\sum_qr_1=\pi\), and dropping the restriction to \(\mathcal G_q\) in the last step:
\[ \mathbb E_B\sum_q1_{\mathcal G_q}\|K_N*\eta_{B,q}\|_{L^1(J)}\le C\Big(\sum_q\int_{\mathcal I}|\hat\nu_q(\eta)|^2\,\mathbb E_B|\Omega_{B,q}(\eta)|^2\,d\eta\Big)^{1/2}. \tag{4.3} \]

*The gain.* Since \(1/B'(x_q)=e^{s+2T}\) and \(p_v-p_{v'}=p_{v-v'}\),
\[ \mathbb E_B|\Omega_{B,q}(\eta)|^2=\iint\mathbb E_B\exp\big(-2i\eta e^s\|v-v'\|\,e^{2T}p_w(Bx_q)\big)d\omega(v)d\omega(v'),\qquad w=\frac{v-v'}{\|v-v'\|}. \]
The pairs with \(\|v-v'\|\le e^{-j-D-2}\) contribute at most \(\beta\). For the others and \(\eta\in\mathcal I\) the number \(Q=-2\eta e^s\|v-v'\|\) satisfies \(e^D\le2e^{2.9D-2}\le|Q|\le4e^{6.1D+2}\le e^{12D}\), and Lemma 3.3 applies (\(B=W_n\) has the law of \(\hat W_n\), and \(\mathrm H(80D)\) follows from \(\mathrm H(j)\)). So \(\mathbb E_B|\Omega_{B,q}(\eta)|^2\le\beta+\exp(-\lambda^{25}D)\) for all \(\eta\in\mathcal I\) and all \(q\).

*The loss.* Let \(\mathcal K=e^{j-s+6.1D+2}\). Then
\[ \sum_q\int_{\mathcal I}|\hat\nu_q|^2d\eta\le e\sum_q\int e^{-\eta^2/\mathcal K^2}|\hat\nu_q(\eta)|^2d\eta\le C\mathcal K\iint e^{-\mathcal K^2|X-X'|^2}d\nu(X)d\nu(X')\le C\mathcal K\sum_{k\ge0}e^{-k^2}(\nu\times\nu)\Big\{|X-X'|\le\frac{k+1}{\mathcal K}\Big\}\le CM^2, \]
because \(\log\mathcal K\le j\) (as \(s\ge10D\)) and \(\mathrm H(j)\) holds. So (4.3) is at most \(CM(\beta+\exp(-\lambda^{25}D))^{1/2}\). Together with the errors above this proves the lemma. \(\square\)

## 5. Proof of Theorem A

We take \(C_3=2000\), so \(N_1=\lfloor\Lambda^{2000}\rfloor\), \(M=\Lambda^{2400}\), and \(c_5=1/33\). Let \(N\ge N_1\) and suppose \(\mathrm H(N^{1/2})\).

**5.1 Parameters.** \(\mathsf a=\Lambda^{11}\), \(l_0=\lfloor N^{1/16}\rfloor\), \(b=l_0^{1/2}\), \(l_{\max}=N^2\), \(t_0=2l_0^6\), and for \(i\ge0\)
\[ D_i=t_i/\mathsf a,\qquad j_i=t_i-5D_i,\qquad U_i=D_i/2,\qquad t_{i+1}=t_i-D_i/4 . \]
\(i_*\) is the first \(i\) with \(t_i\le c_0l_0/100\) (\(c_0\) from (I4)). For small \(\lambda\) and \(0\le i\le i_*\):
\[ b\ge\Lambda^{61},\qquad e^{b/1000}\ge M^{10}N^{10},\qquad i_*\le\Lambda^{12}\log N\le\lambda\,b,\qquad D_i\ge\lambda^{12}l_0\ge\Lambda^{49}b,\qquad t_0\le N^{1/2}. \tag{5.1} \]
Indeed \(b\ge\frac12N^{1/32}\) and \(N\ge\frac12\Lambda^{2000}\); \(t_i\ge c_0l_0/200\) for \(i\le i_*\); \(l_0=b^2\).

*Balls in the group.* \(B_j=\{h\in SL_2(\mathbb R):\|h-1\|\le e^{-j}\}\). For \(j\ge1\): \(B_j^{-1}=B_j\), \(B_{j+1}B_{j+1}\subset B_j\), \(hB_jh^{-1}\subset B_{j-u(h)}\), and the Haar measure of \(B_j\) is between \(ce^{-3j}\) and \(Ce^{-3j}\). The Haar measure of \(\{u\le k\}\) is at most \(Ce^k\). For \(h\in B_1\): \(|u(gh)-u(g)|\le1\). If \((g_k)\) is a maximal family in a set \(\mathcal X\subset SL_2(\mathbb R)\) such that the \(g_kB_{j+3}\) are disjoint, then \(\mathcal X\subset\bigcup_kg_kB_{j+2}\), and (volume) every point lies in at most \(C\) of the sets \(g_kB_{j-1}\). We call this a *\(j\)-net* of \(\mathcal X\).

**5.2 Stopping times.** Let \(\Pi\) be the forward product of independent letters, stopped at the first time when its depth is at least \(N-t_0\); this time is finite a.s. Then \(u(\Pi)\in[N-t_0,N-t_0+3]\). Let \(W_l=A_{v_1}\cdots A_{v_l}\) with new letters independent of \(\Pi\). *From now on \(\Pi\) is fixed, and \(P,\mathbb E\) are conditional on \(\Pi\).* All estimates are uniform in \(\Pi\). Let
\[ \tau_0=l_0,\qquad\tau_i=\min\{l\ge l_0:u(\Pi W_l)\ge N-t_i\}\quad(i\ge1), \]
let \(\eta_i\) be the law of \(W_{\tau_i}\) on the event \(\{\tau_i\le l_{\max}\}\) (a finite sum of point masses), and \(I^{(i)}_j(g)=-\log\eta_i(gB_j)\).

By (I1) \(u(W_{l_0})\le2\log(4\Lambda^{2/3})+2C_0\lambda^{1/3}l_0\le c_0l_0/100\). Since \(D_0/4\) is much larger than \(l_0\), it follows that \(\tau_0<\tau_1\le\tau_2\le\dots\) and
\[ |u(\Pi W_{\tau_i})-(N-t_i)|\le D_i/100\qquad(i\ge0). \tag{5.2} \]
\(P(\tau_{i_*}>l_{\max})\le e^{-N}\): on this event \(\|\Pi W_{l_{\max}}\|\le e^{N/2}\). But \(\|\Pi W_l\|=\|W_l^t\Pi^t\|\ge|W_l^te|\) for a unit vector \(e\) depending on \(\Pi\), and \(P(|W_l^te|\le e^{N/2})\le e^{\alpha N}Ce^{-\lambda^6N^2}\) for \(l=N^2\) by Lemma 1.1(a).

*Success at \(i\)* (\(0\le i\le i_*\)): \(\tau_i\le l_{\max}\) and \(I^{(i)}_{j_i+D_i}(W_{\tau_i})-I^{(i)}_{j_i}(W_{\tau_i})\ge b\). Given \(\Pi\), this event is determined by the walk up to the time \(\tau_i\).

**Proposition 5.1.** \(P(\text{there is no success at any }i\le i_*)\le e^{-b/22}\).

*Surplus.* On \(\{\tau_i\le l_{\max}\}\) let \(\mathcal S_i=I^{(i)}_{j_i}(W_{\tau_i})-u(W_{\tau_i})\). Since \(j_0\ge l_0^6\) and \(\|W_{l_0}\|\le3^{l_0}\), \(gB_{j_0}\subset\{B:\|B-g\|\le\exp(-l_0^{11/2})\}\) for all \(g\) in the support of \(\eta_0\). So (I4) gives
\[ \mathcal S_0\ge c_0l_0-u(W_{l_0})\ge0.99\,c_0l_0 . \tag{5.3} \]

**Lemma 5.2 (propagation of the surplus).** Let \(0\le i<i_*\), \(\Gamma\in\mathbb R\), \(j'=j_{i+1}+D_{i+1}\). Then
\[ P\Big(\tau_{i+1}\le l_{\max},\ \mathcal S_i\ge\Gamma,\ I^{(i+1)}_{j'}(W_{\tau_{i+1}})<\Gamma+u(W_{\tau_{i+1}})-2b\Big)\le e^{-b/20}. \]

*Proof of Proposition 5.1 from Lemma 5.2.* Let \(\Gamma_i=0.99c_0l_0-3bi\) and \(\mathcal A_i=\{\tau_i\le l_{\max}\), no success at \(0,\dots,i\}\). Then \(P(\mathcal A_i,\mathcal S_i<\Gamma_i)\le ie^{-b/20}\). For \(i=0\) this is (5.3). On \(\mathcal A_{i+1}\), if \(\mathcal S_i\ge\Gamma_i\) and the event of Lemma 5.2 (with \(\Gamma=\Gamma_i\)) does not happen, then, as there is no success at \(i+1\), \(I^{(i+1)}_{j_{i+1}}>I^{(i+1)}_{j'}-b\ge\Gamma_i+u-3b\) at \(W_{\tau_{i+1}}\), that is \(\mathcal S_{i+1}\ge\Gamma_{i+1}\).

By (5.1) \(\Gamma_{i_*}\ge0.7c_0l_0\). We bound \(P(\tau_{i_*}\le l_{\max},\mathcal S_{i_*}\ge0.7c_0l_0)\). Let \(W=W_{\tau_{i_*}}\), \(j=j_{i_*}\le c_0l_0/100\). Let \(q\in SL_2(\mathbb R)\), \(\Gamma\in\mathbb R\). If \(W\in qB_{j+2}\) and \(\mathcal S_{i_*}\ge\Gamma\) can happen together, say with \(W=w_0\), then \(qB_{j+2}\subset w_0B_j\). So in all cases
\[ P(\tau_{i_*}\le l_{\max},\ W\in qB_{j+2},\ \mathcal S_{i_*}\ge\Gamma)\le\eta_{i_*}(w_0B_j)\le e^{-\Gamma-u(w_0)}\le e^{1-\Gamma-u(q)}. \tag{5.4} \]
A \(j\)-net of \(\{k\le u<k+1\}\) has at most \(Ce^{k+3j}\) elements. So \(P(k\le u(W)<k+1,\mathcal S_{i_*}\ge0.7c_0l_0)\le Ce^{3j-0.7c_0l_0}\le Ce^{-0.6c_0l_0}\). Since \(u(W)\le u(\Pi)+u(\Pi W)\le2N\), summation over \(k\) gives at most \(e^{-b}\). Altogether the probability in the proposition is at most \(e^{-N}+i_*e^{-b/20}+e^{-b}\le e^{-b/22}\). \(\square\)

**5.3 Proof of Lemma 5.2.** Write \(W=W_{\tau_i}\), \(W^+=W_{\tau_{i+1}}=W\mathcal W_\sigma\), where \(\mathcal W_s=A_{v_{\tau_i+1}}\cdots A_{v_{\tau_i+s}}\) is independent of \((\tau_i,W)\) for fixed \(s\), and \(\sigma=\tau_{i+1}-\tau_i\). For \(g\in SL_2(\mathbb R)\) let \(w(g)=y_{g^t}=x_g^\perp\), so that \(|g^te|=\|g\|\) for a unit vector \(e\) with \(g^te=\pm\|g\|e_{w(g)}\).

*(α) The increment has depth at most \(U_i\).* We show \(P(u(\mathcal W_\sigma)>U_i)\le e^{-b}\). Let \(H_i=\Pi W\) and \(s_2=\lceil0.14D_i/L\rceil\le C\Lambda^2D_i\). By the choice of \(w(H_i)\), \(\|H_i\mathcal W_s\|\ge\|H_i\||\mathcal W_s^te_{w(H_i)}|\). By Lemma 1.1(d) for the transposed letters, \(\log|\mathcal W_{s_2}^te_{w(H_i)}|\ge s_2L-0.01D_i\) outside an event of probability \(2\exp(-c\lambda^{15}D_i)\), and then by (5.2)
\[ u(H_i\mathcal W_{s_2})\ge N-t_i-0.01D_i+0.28D_i-0.02D_i\ge N-t_{i+1},\qquad\text{so }\sigma\le s_2 . \]
Also \(\log\|\mathcal W_s\|\le sL+0.1D_i\le0.25D_i\) for all \(s\le s_2\), outside an event of probability \(4s_2\exp(-c\lambda^{15}D_i)\). By (5.1) the sum of these probabilities is at most \(e^{-b}\).

*(β) A net.* Let \(\mathcal K=\{g:\eta_{i+1}(gB_{j'})>e^{-\Gamma-u(g)+2b}\}\). We must bound the probability of \(\{W^+\in\mathcal K,\ \mathcal S_i\ge\Gamma,\ \tau_{i+1}\le l_{\max}\}\). Let \((g_k)\) be a \(j'\)-net of \(\mathcal K\). As \(g_k\in\mathcal K\) and the sets \(g_kB_{j'}\) have bounded overlap,
\[ \sum_ke^{-u(g_k)}\le Ce^{\Gamma-2b}. \tag{5.5} \]
Fix \(k\) and \(s\le l_{\max}\). If \(W\mathcal W_s\in g_kB_{j'+2}\) and \(u(\mathcal W_s)\le U_i\), then \(W\in g_k\mathcal W_s^{-1}\,\mathcal W_sB_{j'+2}\mathcal W_s^{-1}\subset g_k\mathcal W_s^{-1}B_{j_i+2}\), because \(j'=t_{i+1}-4D_{i+1}\ge t_i-4.25D_i\) and so \(j'-U_i\ge j_i\). \(W\) is independent of \(\mathcal W_s\), and (5.4) holds for \(i\) in place of \(i_*\) (with \(j=j_i\)). Hence
\[ P\big(W^+\in g_kB_{j'+2},\mathcal S_i\ge\Gamma,\tau_{i+1}\le l_{\max},u(\mathcal W_\sigma)\le U_i\big)\le\sum_{s\le l_{\max}}\mathbb E\big[e^{1-\Gamma-u(g_k\mathcal W_s^{-1})};u(\mathcal W_s)\le U_i\big]. \tag{5.6} \]

*(γ) Depth of a product.* For \(g,h\in SL_2(\mathbb R)\) let \(\delta=d(w(g),y_{h^t})\). Then
\[ e^{-u(gh^{-1})}\le\frac{Ce^{-u(g)}e^{-u(h)}}{\delta^2+e^{-2u(g)}+e^{-2u(h)}} . \tag{5.7} \]
Indeed \(\|gh^{-1}\|^2\ge\frac12\|gh^{-1}\|_{HS}^2=\frac12\|g\|^2|h^{-t}e_{w(g)}|^2+\frac12\|g\|^{-2}|h^{-t}e_{x_g}|^2\), and \(|h^{-t}e_y|^2=\|h\|^2d(y,y_{h^t})^2+\|h\|^{-2}(1-d(y,y_{h^t})^2)\), \(d(x_g,y_{h^t})^2=1-\delta^2\). If \(\delta^2\ge\frac12\), the first term alone suffices. If \(\delta^2<\frac12\), the two terms are at least \(\frac14\|g\|^2(\|h\|^2\delta^2+\|h\|^{-2})\) and \(\frac14\|g\|^{-2}\|h\|^2\). (If \(\|g\|=1\) or \(\|h\|=1\), any choice of the directions is allowed.)

For \(0<\kappa\le1\) and \(w\in\mathbb P\) let
\[ F_\kappa(w)=\max_{s\le l_{\max}}\mathbb E\Big[\frac{e^{-u(\mathcal W_s)}}{d(w,y_{\mathcal W_s^t})^2+\kappa^2+e^{-2u(\mathcal W_s)}};\,u(\mathcal W_s)\le U_i\Big],\qquad\mathsf M_\kappa(w)=\max\Big(1,\sup_{\max(\kappa,e^{-U_i})\le\rho\le1}\frac{\nu^t(B(w,\rho))}{2\rho}\Big). \]
We claim \(F_\kappa(w)\le C(U_i+1)M^2\mathsf M_\kappa(w)\). Fix \(s\) and an integer \(0\le k\le U_i\), let \(h=\mathcal W_s^t\) and let \(Y\sim\nu^t\) be independent of \(h\); then \(hY\sim\nu^t\). By (2.1), \(d(Y,x_h)\ge\frac1{32M^2}\) with conditional probability at least \(\frac12\) given \(h\), and then \(d(hY,y_h)\le32M^2e^{-u(h)}\). So for \(\rho\ge\rho_0:=\max(\kappa,e^{-k})\)
\[ P\big(d(w,y_h)\le\rho,\ k\le u(h)<k+1\big)\le2\nu^t(B(w,2\rho+51M^2e^{-k}))\le CM^2\rho\,\mathsf M_\kappa(w). \]
On \(\{k\le u(h)<k+1\}\) the fraction in \(F_\kappa\) is at most \(Ce^{-k}\max(d(w,y_h),\rho_0)^{-2}\). Summing over the ranges \(e^{m-1}\rho_0<d(w,y_h)\le e^m\rho_0\) we get for the part \(k\le u(h)<k+1\) of the expectation the bound \(\sum_{m\ge0}Ce^{-k}(e^m\rho_0)^{-2}M^2e^m\rho_0\mathsf M_\kappa(w)\le CM^2\mathsf M_\kappa(w)\), since \(e^{-k}\le\rho_0\). Summation over \(k\) proves the claim.

*(δ) Net points with \(F_{\kappa}(w(g_k))\le e^b\), \(\kappa=e^{-u(g_k)}\).* By (5.6), (5.7) and (5.5) the probability that \(W^+\) is in one of the corresponding sets \(g_kB_{j'+2}\) (and the other conditions in (5.6) hold) is at most
\[ \sum_k(l_{\max}+1)Ce^{-\Gamma-u(g_k)}e^b\le CN^2e^{-b}. \]

*(ε) Net points with \(F_\kappa(w(g_k))>e^b\).* Suppose \(W^+\in g_kB_{j'+2}\) for such a \(k\). By (γ) and (5.1) \(\mathsf M_\kappa(w(g_k))>e^{b/2}\), so there is \(\rho\in[\max(e^{-u(g_k)},e^{-U_i}),1]\) with \(\nu^t(B(w(g_k),\rho))>2\rho e^{b/2}\); in particular \(\rho<e^{-b/2}\). We have \(W^+=g_kh\), \(h\in B_{j'+2}\). Choose \(x\) with \(d(x,x_{g_k^t})\ge\frac14\) and \(d(x,x_{(W^+)^t})\ge\frac14\). By (1.2) \(g_k^tx\) and \((W^+)^tx=h^tg_k^tx\) have distance at most \(Ce^{-u(g_k)}\) from \(w(g_k)\) and \(w(W^+)\), respectively, and their mutual distance is at most \(Ce^{-j'}\le Ce^{-U_i}\). So \(|w(g_k)-w(W^+)|\le C\rho\), and
\[ \nu^t(B(w(W^+),C\rho))>2\rho e^{b/2},\qquad\rho\ge\max(e^{-u(W^+)-1},e^{-U_i}). \tag{5.8} \]
We bound the probability that (5.8) holds for some \(\rho\) and \(\tau_{i+1}\le l_{\max}\). Let \(Y_0\sim\nu^t\) be independent of the walk. For every fixed \(l\), \(Y_l:=W_l^tY_0=A_{v_l}^t\cdots A_{v_1}^tY_0\sim\nu^t\). Let \(\tau=\tau_{i+1}\). By (1.2) \(d(Y_\tau,w(W^+))\le e^{-u(W^+)}/d(Y_0,x_{(W^+)^t})\), and by (2.1) \(d(Y_0,x_{(W^+)^t})\ge e^{-b/8}\) outside an event of probability \(CMe^{-b/16}\). Outside this event (5.8) implies \(B(w(W^+),C\rho)\subset B(Y_\tau,\rho')\) with \(\rho'=5e^{b/8}\rho\), hence \(\nu^t(B(Y_\tau,\rho'))>2\rho'e^{b/4}\), that is
\[ Y_\tau\in\mathcal B:=\{y:\nu^t(B(y,\rho'))>2\rho'e^{b/4}\text{ for some }\rho'\in[e^{-U_i},1]\}. \]
If \(y\in\mathcal B\), then \(\nu^t(B(y,e^{-m}))\ge\frac2ee^{-m}e^{b/4}\) for an integer \(0\le m\le U_i\). By \(\mathrm H(U_i)\) and Chebyshev's inequality \(\nu^t(\mathcal B)\le(U_i+1)2M^2e^{-b/4}\). Since \(\tau\le l_{\max}\),
\[ P(Y_\tau\in\mathcal B,\tau\le l_{\max})\le\sum_{l\le l_{\max}}P(Y_l\in\mathcal B)\le(N^2+1)(U_i+1)2M^2e^{-b/4}\le e^{-b/5}. \]

Adding (α), (δ), (ε) we get the bound \(e^{-b}+CN^2e^{-b}+CMe^{-b/16}+e^{-b/5}\le e^{-b/20}\). \(\square\)

**5.4 Use of the first success.** Let \(i^\circ\) be the first \(i\le i_*\) with success (\(i^\circ=\infty\) if there is none), \(\tau^\circ=\tau_{i^\circ}\), and \(\tau^\circ=l_{\max}\) if \(i^\circ=\infty\). Given \(\Pi\), \(\tau^\circ\) is a bounded stopping time of the walk \((W_l)\). By stationarity \(\nu=\mathbb E(\Pi W_{\tau^\circ})_*\nu\), where now the expectation is also over \(\Pi\) (the stopping time in the definition of \(\Pi\) is a.s. finite, so (1.3) extends to it). Let \(\eta_i^\circ\) be the law of \(W_{\tau_i}\) on \(\{i^\circ=i\}\). By Proposition 5.1
\[ b_N\le Ce^{-b/22}+\sup_\Pi\sum_{i\le i_*}\Big\|\Delta_N\int(\Pi g)_*\nu\,d\eta_i^\circ(g)\Big\|_{L^1}. \tag{5.9} \]
Fix \(\Pi\), \(i\), and write \(D=D_i\), \(j=j_i\). \(\eta_i^\circ\le\eta_i\), and \(\eta_i^\circ\) is carried by the finite set \(\mathcal X=\{g\in\operatorname{supp}\eta_i:\eta_i(gB_{j+D})\le e^{-b}\eta_i(gB_j)\}\). Let \((g_k)\) be a \(j\)-net of \(\mathcal X\) with \(g_k\in\mathcal X\), and \(\mathcal X_k=(\mathcal X\cap g_kB_{j+2})\setminus\bigcup_{k'<k}g_{k'}B_{j+2}\). These sets form a partition of \(\mathcal X\).

The \(k\) with \(\eta_i^\circ(\mathcal X_k)<e^{-b/2}\eta_i(g_kB_{j-1})\) have total mass at most \(Ce^{-b/2}\) and contribute at most \(Ce^{-b/2}\) to the norm in (5.9). For any other \(k\) with \(\eta^\circ_i(\mathcal X_k)>0\), every \(g\in\mathcal X_k\) is \(g=g_k\exp v\) with \(v\in\mathfrak{sl}_2(\mathbb R)\), \(\|v\|\le e^{-j}\). Let \(\omega_k\) be the law of \(v\) under the normalised measure \(\eta_i^\circ|_{\mathcal X_k}\). Let \(B(y,e^{-j-D-2})\) be a ball in \(\mathfrak{sl}_2(\mathbb R)\) with positive \(\omega_k\)-measure, and \(v_0\) an atom of \(\omega_k\) in it, \(h_0=g_k\exp v_0\in\mathcal X\). For every \(v\) in the ball, \(\|\exp(-v_0)\exp(v)-1\|\le3e^{-j-D-2}\le e^{-j-D}\), so \(g_k\exp v\in h_0B_{j+D}\). Therefore
\[ \omega_k(B(y,e^{-j-D-2}))\le\frac{\eta_i(h_0B_{j+D})}{\eta_i^\circ(\mathcal X_k)}\le\frac{e^{-b}\eta_i(h_0B_j)}{\eta_i^\circ(\mathcal X_k)}\le\frac{e^{-b}\eta_i(g_kB_{j-1})}{\eta_i^\circ(\mathcal X_k)}\le e^{-b/2}=:\beta . \]
Let \(G=\Pi g_k\). By (5.2) \(|u(G)-(N-t_i)|\le D/100\), and \(t_i=j+5D\), so \(j+4D\le N-u(G)\le j+6D\). Further \(D\ge\Lambda^{26}\), \(j=(\Lambda^{11}-5)D\ge2\Lambda^{10}D\), and \(j\le t_0\le N^{1/2}\), so \(\mathrm H(j)\) holds. By Lemma 4.1
\[ \Big\|\Delta_N\int(\Pi g_k\exp v)_*\nu\,d\omega_k(v)\Big\|_{L^1}\le CM\big(e^{-b/4}+\exp(-\lambda^{26}D_i)\big)\le CMe^{-b/4}, \]
because \(\lambda^{26}D_i\ge b\) by (5.1). Since \(\sum_{i,k}\eta_i^\circ(\mathcal X_k)\le1\), (5.9) gives \(b_N\le Ce^{-b/22}+C(i_*+1)e^{-b/2}+CMe^{-b/4}\le e^{-b/23}\). Finally \(b/23\ge\frac1{46}N^{1/32}\ge N^{1/33}\) for \(N\ge N_1\) and small \(\lambda\). This proves Theorem A. \(\square\)

## 6. The density of states

By Theorem A (Section 5) and Proposition 2.2, for \(0<\lambda\le\lambda_0\) and \(|E|\le2+\lambda\) the stationary measure is \(\nu_E=f_E\,dx\) with \(\|f_E\|_{L^2}\le M\), \(\|f_E\|_{L^4}\le M^2\), \(M=\Lambda^{2400}\), and \(b_N(E)\le\exp(-N^{1/33})\) for all \(N\ge N_1\). This is Theorem 1. Let \(F_E(t)=f_E(\arctan t)/(1+t^2)\), the density of \(\tan x\) for \(x\sim\nu_E\). Then
\[ \|F_E\|_{L^2(\mathbb R,dt)}^2=\int_{\mathbb P}f_E(x)^2\cos^2x\,dx\le M^2. \tag{6.1} \]

**6.1 An exact formula for the increments.** Let \(H_\ell\) be the restriction of \(H\) to \(\{1,\dots,\ell\}\) (Dirichlet conditions) and \(n_\ell(E)\) the number of its eigenvalues below \(E\). The measures \(\frac1\ell\mathbb E\,dn_\ell\) converge weakly to \(dN\), so \(\frac1\ell\mathbb En_\ell(E)\to N(E)\) at the continuity points of \(N\). Let \(\mathcal Z\) be the countable set of the eigenvalues of all finite Dirichlet blocks for all configurations.

**Lemma 6.1.** If \(E<E'=E+h\) are in \([-2-\lambda,2+\lambda]\setminus\mathcal Z\) and are continuity points of \(N\), then
\[ N(E')-N(E)=\tfrac12\sum_{v=\pm1}\int_{E-\lambda v}^{E-\lambda v+h}(F_{E'}*F_E)(s)\,ds. \tag{6.2} \]

*Proof.* Let \(Z_j\) be the matrix \(H_\ell\) minus the diagonal matrix with entries \(E'\) at the sites \(1,\dots,j\) and \(E\) at the sites \(j+1,\dots,\ell\), and let \(n_-\) denote the number of negative eigenvalues. Then \(n_\ell(E')-n_\ell(E)=\sum_{j=1}^\ell(n_-(Z_j)-n_-(Z_{j-1}))\). \(Z_j\) and \(Z_{j-1}\) differ only in the diagonal entry at \(j\). Without the site \(j\), both matrices are the direct sum of \(H_{[1,j-1]}-E'\) and \(H_{[j+1,\ell]}-E\), which are invertible. By the additivity of inertia for Schur complements
\[ n_-(Z_j)-n_-(Z_{j-1})=1[\lambda V_j-E'+a_j+a_j'<0]-1[\lambda V_j-E+a_j+a_j'<0]=1[0\le\lambda V_j-E+a_j+a'_j<h], \]
\[ a_j=\langle\delta_{j-1},(E'-H_{[1,j-1]})^{-1}\delta_{j-1}\rangle,\qquad a_j'=\langle\delta_{j+1},(E-H_{[j+1,\ell]})^{-1}\delta_{j+1}\rangle\qquad(a_1=a'_\ell=0). \]
Again by Schur complements \(a_j=(E'-\lambda V_{j-1}-a_{j-1})^{-1}\). The projective action of \(A_v(E)\) in the coordinate \(t=\tan x\) is \(t\mapsto(E-\lambda v-t)^{-1}\). So \(a_j=\tan\theta_j\) with \(\theta_j=A_{V_{j-1}}(E')\cdots A_{V_1}(E')0\), and in the same way \(a_j'=\tan\theta_j'\), \(\theta_j'=A_{V_{j+1}}(E)\cdots A_{V_\ell}(E)0\). The three variables \(V_j,\theta_j,\theta_j'\) are independent. By Lemma 1.1(c) the law of \((V_j,\theta_j,\theta'_j)\) converges weakly to that of \((V,\theta,\theta')\), \(\theta\sim\nu_{E'}\), \(\theta'\sim\nu_E\), independent, as \(j\to\infty\), \(\ell-j\to\infty\). The set \(\{0\le\lambda V-E+\tan\theta+\tan\theta'<h\}\) has a boundary of measure zero for the limit law, because \(\nu_E,\nu_{E'}\) have no atoms. Dividing by \(\ell\) and letting \(\ell\to\infty\) (the \(j\) with \(j\) or \(\ell-j\) bounded do not matter) we get \(N(E')-N(E)=P(E-\lambda V\le\tan\theta+\tan\theta'<E-\lambda V+h)\), which is (6.2). \(\square\)

**6.2 Proof of Theorem 2.** By (6.1), (6.2) and Cauchy–Schwarz \(0\le N(E')-N(E)\le h\|F_{E'}\|_2\|F_E\|_2\le M^2h\) for a dense set of pairs \(E<E'\) in \([-2-\lambda,2+\lambda]\). \(N\) is monotone, so this holds for all \(E<E'\) in the open interval. \(N\) is constant on both components of \(\{|E|>2+\lambda\}\), because \(\|H\|\le2+\lambda\). It has no jump at \(\pm(2+\lambda)\): a jump would give, with positive probability, an eigenvector \(\psi\in\ell^2(\mathbb Z)\) with \(H\psi=\pm(2+\lambda)\psi\); as \(\|\lambda V\|\le\lambda\), \(\|\Delta\|\le2\), this forces \(\langle\psi,\Delta\psi\rangle=\pm2\|\psi\|^2\), so \(\Delta\psi=\pm2\psi\), which has no solution in \(\ell^2\setminus\{0\}\). Hence \(N\) is Lipschitz on \(\mathbb R\) with constant \(M^2=\Lambda^{4800}\). \(\square\)

**6.3 Proof of Theorem 3.** Interpolation gives \(\|\Delta_Nf_E\|_2\le\|\Delta_Nf_E\|_1^{1/3}\|\Delta_Nf_E\|_4^{2/3}\le CM^{4/3}\exp(-\frac13N^{1/33})\) for \(N\ge N_1\). So \(\|f_E-S_{e^{N}}f_E\|_2\to0\) as \(N\to\infty\), uniformly for \(|E|\le2+\lambda\). The Fourier coefficients of \(\nu_E\) are continuous functions of \(E\in[-2-\lambda,2+\lambda]\), because weak limits of stationary measures are stationary and \(\nu_E\) is unique. Therefore \(E\mapsto f_E\in L^2(\mathbb P)\) and \(E\mapsto F_E\in L^2(\mathbb R)\) are continuous. It follows that \((E,E',s)\mapsto(F_{E'}*F_E)(s)\) is continuous. As \(N\) is continuous, (6.2) now holds for all \(E<E'\) in \([-2-\lambda,2+\lambda]\), and dividing by \(h\) and letting \(E\) or \(E'\) tend to the other point gives
\[ N'(E)=\tfrac12\sum_{v=\pm1}(F_E*F_E)(E-\lambda v)\qquad(|E|\le2+\lambda), \tag{6.3} \]
with one-sided derivatives at the ends. The right side is continuous.

*The ends.* Let \(E=2+\lambda\). The maps \(t\mapsto(2-t)^{-1}\) and \(t\mapsto(2+2\lambda-t)^{-1}\) map \([0,1]\) into itself. So there is a stationary measure on \(\{\tan x\in[0,1]\}\), and by uniqueness it is \(\nu_E\). Hence \(F_E*F_E\) is continuous and supported in \([0,2]\), and it vanishes at \(E-\lambda v\in\{2,2+2\lambda\}\). So \(N'(2+\lambda)=0\). The unitary map \(\psi_n\mapsto(-1)^n\psi_n\) and \(V\mapsto-V\) show that \(N(-E)=1-N(E)\) (\(N\) is continuous), so \(N'(-2-\lambda)=0\). Since \(N\) is constant outside \([-2-\lambda,2+\lambda]\), \(N\in C^1(\mathbb R)\). \(\square\)

## 7. What this does and does not settle

**Settled, if [Ed] is correct.** Bourgain's question whether \(N\) is Lipschitz for all small \(\lambda\ne0\), without arithmetic conditions: yes, on all of \(\mathbb R\), with constant \(|\lambda|^{-C}\); moreover \(N\in C^1(\mathbb R)\).

**Not settled.**

- The proof depends on (I1)–(I5). (I4) is its only information about coincidences of products. (I5) is used only in Proposition 1.2.
- Higher smoothness. Bourgain also expects that \(N\) becomes arbitrarily smooth as \(\lambda\to0\). The bound \(\exp(-N^{1/33})\) for the band \(|k|\approx e^N\) is far from the decay \(e^{-mN}\) that \(m\) derivatives need.
- \(\lambda_0\) is absolute, but it is not computed, and it is extremely small. The exponents 2400, 4800, 1/33 have no meaning. Only fair signs are treated.

**What is due to others.**

- [H1] S. Hokanson, with GPT 6.3 Astra, Gemini Neon and Claude, *An entropy criterion for absolute continuity on the real projective line* (December 2026, unrefereed; read in the file `body.tex` of its folder in the GitHub archive shok-ing/maths-2026). For one fixed measure with entropy above twice the exponent it proves absolute continuity with a density in \(L^{1+\tau}\). The scheme of Sections 2, 4 and 5 comes from it: entropy at polynomial depth, extension of a prefix until a first success (Section "Locating the gain at a prescribed frequency"), cancellation in one frequency band (section of this name), reverse Hölder argument (Section "Absolute continuity and higher integrability", credited there to S. Kittle and C. Kogler, arXiv:2611.17277, which I have not read). Its constants come from compactness and from proofs by contradiction, so it gives no uniformity in \(E\). No statement of [H1] or [H2] is used without proof.
- [H2] S. Hokanson, *Site entropy and the regularity of the density of states in the one-dimensional Anderson model* (2026, unrefereed; read in the GitHub archive shok-ing/maths-2026). It proves that \(N\) is absolutely continuous for every small \(\lambda\ne0\). The method of Proposition 3.2 is that of its Section 7.
- Bourgain's question and the earlier results (Hölder exponent close to 1 away from \(0,\pm2\): Bourgain, arXiv:1101.2148, and Hart–Virág, arXiv:1506.06385; \(C^k\) for special algebraic \(\lambda\): Bourgain, arXiv:1307.6867) are known to me from the problem file of this collection, which quotes them. The formula (6.2) is also in an earlier sketch of this project.

**New here, as far as I know.** Theorems 1–3. In the proof: the pathwise surplus argument (Lemma 5.2) in place of asymptotic entropy arguments; Lemma 4.1, which loses only the energy of \(\nu\) at scales \(\ge e^{-j}\); Proposition 1.2; the closed induction in Proposition 2.2.

**Checks (not part of the proof).** `checks/check_formula.py`: (6.2) agrees with Sturm counting (\(\ell=2000\), 4000 samples) up to 0.005 at four pairs \((\lambda,E)\) with \(\lambda=0.2,0.3\); this is the size of the boundary effect and the sampling error. (5.7) was tested on 20000 random pairs of matrices (largest ratio of the two sides without \(C\): 2.9). Two other AI agents read Sections 1, 2, 6 and Sections 3–5 as referees, taking (I1)–(I5) as given. They found no error; their small corrections are included.
