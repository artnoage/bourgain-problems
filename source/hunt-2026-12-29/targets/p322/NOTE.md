*Working note of 30 December 2026 (sha256 of the audited file: 9d8315e214e4b19fb00f9e39d44d59319f6c2068dfa7410c16c927de1fb9eb3f; only names of files are changed here). It is replaced by the paper `papers/p319-p322-eigenvalue-statistics-anderson-bernoulli.pdf`, in which the corrections of the audits are made, above all in the credits. Its input, the theorem (T) of Section 0.2, is the theorem of `papers/p183-lipschitz-density-of-states-anderson-bernoulli.pdf`. The proofs were generated using Grok Bot using Grok Build. They are unrefereed and have not been checked by a human.*

# P322 and P319 for every small coupling: the two-eigenvalue estimate on the whole real line and Poisson statistics for the one-dimensional Anderson–Bernoulli model

Worker `p322-p319-conditional`, 30 December 2026. Written by an AI model (Claude Opus). No human has checked this file.

**Verdict: SOLVED-CLAIM for P322 and for P319, given one input**, the theorem of problem P183 (Section 0.2; also written by an AI model, judged VALID by two AI auditors, not checked by a human). From the literature I use Furstenberg's theorem in the form of [BDF] and standard facts of linear algebra, Lie theory and probability. Everything else is proved here. In particular nothing is used from the earlier file `RESULT.md` of this worker, although Sections 1–3 and 7 follow it.

## 0. Results

### 0.1 Model

Let \(\lambda\ne0\), \(v_j=\lambda V_j\) (\(j\in\mathbb Z\)) with independent fair signs \(V_j=\pm1\), and \((Hu)_j=u_{j+1}+u_{j-1}+v_ju_j\). A box \(\Omega\) is a set of \(|\Omega|\ge1\) consecutive integers, \(H_\Omega\) is \(H\) on \(\Omega\) with \(u=0\) outside \(\Omega\), and \(X_\Omega(I)\) is the number of eigenvalues of \(H_\Omega\) in \(I\) (all eigenvalues are simple). The law of \(X_\Omega(I)\) depends only on \(n=|\Omega|\); for \(\Omega=\{1,\dots,n\}\) I write \(H_n,X_n\). \(N(E)=\lim_nn^{-1}\mathbb E X_n((-\infty,E])\) is the integrated density of states. Put
\[ E_*=2+|\lambda|,\qquad K_*=[-E_*,E_*]. \]
Since \(\|H_\Omega\|\le E_*\), all eigenvalues of all \(H_\Omega\) lie in \(K_*\).

\(\mathbb P^1=\mathbb R/\pi\mathbb Z\), \(e_t=(\cos t,\sin t)\), \(A_{v,E}=\begin{pmatrix}E-v&-1\\1&0\end{pmatrix}\), and \(T_{v,E}\) is the action of \(A_{v,E}\) on \(\mathbb P^1\). A probability measure \(\nu\) on \(\mathbb P^1\) is *stationary for* \(E\) if \(\nu=\frac12\sum_{v=\pm\lambda}(T_{v,E})_*\nu\).

### 0.2 The input

**(T)** [P183, Theorems 1–3]. *There is an absolute constant \(\lambda_0>0\), which we may take \(\le\frac14\), such that for \(0<|\lambda|\le\lambda_0\):*

- (T1) *for \(|E|\le E_*\) the stationary measure \(\nu_E\) is unique and has a density \(f_E\) with respect to \(d\theta\), and \(\|f_E\|_{L^4(d\theta)}\le C_0\);*
- (T2) *\(|N(E)-N(E')|\le D|E-E'|\) for all \(E,E'\in\mathbb R\);*
- (T3) *\(N\in C^1(\mathbb R)\), \(N'(E)=0\) for \(|E|\ge E_*\), and \(N'(E)=\frac12\sum_{v=\pm\lambda}\int_{\mathbb R}F_E(t)F_E(E-v-t)\,dt\) for \(|E|\le E_*\), where \(F_E(t)=f_E(\arctan t)/(1+t^2)\).*

In the source \(C_0=D=|\lambda|^{-4800}\); I only use that \(C_0,D\) depend on \(\lambda\) alone. Source: `../p183/NOTE-1-MAIN-PROOF.md` (sha256 `257282131a63…`), which uses five statements proved in `../p183/NOTE-2-WINDOW-GAP.md` (sha256 `fd6b52a6a24f…`). Audits: `../p183/AUDIT-1-MAIN-PROOF.md` and `../p183/AUDIT-2-WINDOW-GAP.md`, both VALID.

\(C,c>0\) denote constants that depend only on \(\lambda\) and may change from line to line.

### 0.3 Theorems

**Theorem 1 (P322, all intervals).** Let \(0<|\lambda|\le\lambda_0\). There is \(C=C(\lambda)\) such that for every box \(\Omega\) and **every** interval \(I\subset\mathbb R\) with \(0<|I|<\frac12\)
\[ \mathbb P(X_\Omega(I)\ge2)\le C\Big(|\Omega||I|+|I|^{3/4}\log\tfrac1{|I|}\Big)^2 . \tag{0.1} \]
Consequently, for every \(\beta\in(0,\frac12)\), with \(C=C(\lambda,\beta)\),
\[ \mathbb P(H_\Omega\text{ has at least two eigenvalues in }I)\le C|\Omega|^2|I|^2+C|I|^{1+\beta}. \tag{0.2} \]

*Bourgain's form.* As \(|\Omega|\ge1\) and \(\log\frac1{|I|}\le\log(|\Omega|+\frac1{|I|})\), (0.1) gives \(\mathbb P(X_\Omega(I)\ge2)\le2C|\Omega|^2|I|^2+2C|\Omega|\log^2(|\Omega|+\frac1{|I|})\,|I|^{1+\beta}\) with \(\beta=\frac12\), which is [B1, (1.14)]; (0.1) is stronger, because its second term has no factor \(|\Omega|\). (In [B1] the Bernoulli potential takes the values \(0\) and \(\lambda\); this is the present model with \(\lambda/2\) in place of \(\lambda\), after a shift of the energy by \(\lambda/2\).)

**Theorem 2 (P319).** Let \(0<|\lambda|\le\lambda_0\), \(E_0\in\mathbb R\), and let \(E_{1,n}<\dots<E_{n,n}\) be the eigenvalues of \(H_n\).

- (a) \(N'(E_0)>0\) if \(|E_0|<2+|\lambda|\), and \(N'(E_0)=0\) if \(|E_0|\ge2+|\lambda|\).
- (b) \(\zeta_n=\sum_j\delta_{n(E_{j,n}-E_0)}\) converges in law (vague topology) to the Poisson process on \(\mathbb R\) with intensity \(N'(E_0)\,dx\). In particular, for every \(L>0\) the points \(n(E_{j,n}-E_0)\) with \(E_{j,n}\in[E_0,E_0+\frac Ln]\) converge in law, as \(n\to\infty\), to the Poisson process on \([0,L]\) with intensity \(N'(E_0)\), and this tends to the Poisson process on \([0,\infty)\) with the same intensity as \(L\to\infty\).

For \(|E_0|\ge2+|\lambda|\) the limit is the empty configuration. For \(0<\gamma<2\) and \(E_0\in[-2+\gamma,2-\gamma]\) Theorem 2 is the statement asked for in P319; the threshold \(\lambda_0\) does not depend on \(\gamma\).

### 0.4 Idea

Let \(\theta_j(E)\) be the direction of \((u_{j+1},u_j)\) for the solution of \(Hu=Eu\) that vanishes at the left end, and let \(I=[a,b]\). (1) If \(H_n\) has two eigenvalues in \(I\), then at the first site \(j\) where the left gap \(\theta_j(a)-\theta_j(b)\) is at least \(\frac14\), the corresponding gap from the right is at least \(\frac14\) too. The two gaps depend on disjoint parts of the potential, so \(\mathbb P(X_n(I)\ge2)\le\mathbb P(\text{the left gap reaches }\frac14)^2\). (2) \(E\mapsto\cot\theta_j(E)\) maps the upper half-plane into itself. So if the gap for \(I\) is at least \(\frac14\), the gap for the interval \(I'\) that is longer by a large *constant* factor is almost \(\pi\), and then its mass for the stationary measure is at least \(\frac12\). (3) By optional stopping for a process of Han, whose drift is exactly \(N(b')-N(a')\) for \(I'=[a',b']\), this happens with probability at most \(2(n(N(b')-N(a'))+\text{error})\). (4) Intervals at the edges of the spectrum are treated by interlacing.

## 1. Phases

**1.1 Lifted maps.** For \(t\in[-\frac\pi2,\frac\pi2]\) let \(F_{v,E}(t)\in[0,\pi]\) be the argument of \(A_{v,E}e_t=((E-v)\cos t-\sin t,\cos t)\), and let \(F_{v,E}(t+\pi)=F_{v,E}(t)+\pi\). This is a lift of \(T_{v,E}\) to \(\mathbb R\) with \(F_{v,E}(-\frac\pi2)=0\), \(F_{v,E}(\frac\pi2)=\pi\). From \(d\arg(x,y)=(x\,dy-y\,dx)/(x^2+y^2)\),
\[ \partial_tF_{v,E}(t)=\frac1{|A_{v,E}e_t|^2},\qquad\partial_EF_{v,E}(t)=-\frac{\cos^2t}{|A_{v,E}e_t|^2}\in[-1,0],\qquad\cot F_{v,E}(t)=E-v-\tan t. \tag{1.1} \]
So \(F_{v,E}\) is increasing, and
\[ 0\le F_{v,a}(t)-F_{v,b}(t)\le b-a\qquad(a<b). \tag{1.2} \]
For \(v=\pm\lambda\), \(E\in K_*\), \(|\lambda|\le\frac14\) we have \(|E-v|\le\frac52\), so \(\|A_{v,E}^{-1}\|^2=\|A_{v,E}\|^2\le(\frac52)^2+2<9\), and \(F_{v,E}\) is Lipschitz with constant \(9\).

**1.2 Left and right phases.** Given \(v_1,\dots,v_n\), let
\[ \theta_0(E)=0,\quad\theta_j(E)=F_{v_j,E}(\theta_{j-1}(E));\qquad\varphi_n(E)=\tfrac\pi2,\quad\varphi_{j-1}(E)=F^{-1}_{v_j,E}(\varphi_j(E))\qquad(1\le j\le n). \]
If \(Hu=Eu\) on \(\{1,\dots,n\}\), \(u_0=0\), \(u_1=1\), then \((u_{j+1},u_j)\) has direction \(\theta_j(E)\). So \(E\) is an eigenvalue of \(H_n\) iff \(\theta_n(E)\in\frac\pi2+\pi\mathbb Z\), and, applying the maps \(F^{-1}_{v_j,E}\), iff \(\varphi_j(E)-\theta_j(E)\in\pi\mathbb Z\) for one \(j\in\{0,\dots,n\}\), equivalently for all of them. By (1.1) and (1.2) \(\theta_j\) is strictly decreasing in \(E\) for \(j\ge1\), and \(\varphi_j\) is nondecreasing, strictly increasing for \(j\le n-1\). As \(E\to+\infty\), \(\theta_j(E)\to0^+\) by (1.1) and induction. As \(E\) decreases from \(+\infty\), \(\theta_n(E)\) passes the points \(\frac\pi2,\frac{3\pi}2,\dots\) exactly at the eigenvalues, so
\[ X_n((E,\infty))=\Big\lceil\frac{\theta_n(E)}\pi-\frac12\Big\rceil . \tag{1.3} \]

**1.3 Reflection.** Let \(S(t)=\frac\pi2-t\). \(A_{v,E}^{-1}=\begin{pmatrix}0&1\\1&0\end{pmatrix}A_{v,E}\begin{pmatrix}0&1\\1&0\end{pmatrix}\), so \(F_{v,E}^{-1}=S\circ F_{v,E}\circ S\) (two lifts of one map that send \(0\) to \(-\frac\pi2\)). By induction \(\varphi_j(E)=S(\theta'_{n-j}(E))\), where \(\theta'\) are the left phases of the reversed potential \(v_n,\dots,v_1\).

**1.4 Gaps.** For \(a<b\) let \(\Delta_j=\theta_j(a)-\theta_j(b)\ge0\) and \(\Delta_j^+=\varphi_j(b)-\varphi_j(a)\ge0\). \(\Delta_j\) is a function of \(v_1,\dots,v_j\). By 1.3, \(\Delta_j^+\) is a function of \(v_{j+1},\dots,v_n\) and has the law of \(\Delta_{n-j}\). By (1.2), for \(a,b\in K_*\),
\[ \Delta_{j+1}=[F_{v_{j+1},a}(\theta_j(a))-F_{v_{j+1},a}(\theta_j(b))]+[F_{v_{j+1},a}(\theta_j(b))-F_{v_{j+1},b}(\theta_j(b))]\le9\Delta_j+(b-a). \tag{1.4} \]

**Lemma 1.** (i) If \(X_n([a,b])\ge2\), then \(\Delta_j+\Delta_j^+\ge\pi\) for \(0\le j\le n\). (ii) If \(X_n([a,b])\ge k+1\), then \(\Delta_n\ge k\pi\).

*Proof.* (i) Let \(E_1<E_2\) be eigenvalues in \([a,b]\). \(\varphi_j-\theta_j\) is strictly increasing in \(E\), and its values at \(E_1,E_2\) are in \(\pi\mathbb Z\). So \([\theta_j(E_1)-\theta_j(E_2)]+[\varphi_j(E_2)-\varphi_j(E_1)]\ge\pi\), and by monotonicity the brackets are at most \(\Delta_j\) and \(\Delta_j^+\). (ii) \(\theta_n\) is strictly decreasing with values in \(\frac\pi2+\pi\mathbb Z\) at the eigenvalues. \(\square\)

## 2. Stationary measures

From now on \(0<|\lambda|\le\lambda_0\). Let \(\kappa(t)=\sup\{\nu_E(J):E\in K_*,\ J\subset\mathbb P^1\text{ an arc},\ |J|\le t\}\). By (T1) and Hölder's inequality
\[ \kappa(t)\le C_0t^{3/4}. \tag{2.1} \]
Moreover \(\kappa(mt)\le m\kappa(t)\) for integers \(m\ge1\), and \(\kappa(t)\ge\frac t5\) for \(0<t\le1\), because \(\mathbb P^1\) is a union of at most \(\frac\pi t+1\le\frac5t\) arcs of length \(\le t\).

Let \(\sigma_E=S_*\nu_E\). As \(T_{v,E}^{-1}S=ST_{v,E}\), stationarity gives \(\sigma_E(J)=\frac12\sum_v\sigma_E(T_{v,E}J)\) for Borel sets \(J\), and \(\sigma_E(J)\le\kappa(|J|)\) for arcs. Let \(h_E:\mathbb R\to\mathbb R\) be the continuous nondecreasing function with \(h_E(0)=0\) and \(h_E(y)-h_E(x)=\sigma_E([x,y])\) for \(x\le y\le x+\pi\); so \(h_E(x+\pi)=h_E(x)+1\) and \(|h_E(x)-\frac x\pi|\le1\).

**Lemma 2 ([Han, Lemma 2.3]).** For \(E\in K_*\) and \(x\in\mathbb R\): \(\frac12\sum_{v=\pm\lambda}h_E(F_{v,E}(x))-h_E(x)=1-N(E)\).

*Proof.* For \(x\le y\le x+\pi\) stationarity gives \(h_E(y)-h_E(x)=\frac12\sum_v[h_E(F_{v,E}(y))-h_E(F_{v,E}(x))]\). So the left side is a constant \(D_E\). Since \(\theta_{j-1}(E)\) is independent of \(v_j\), \(\mathbb E h_E(\theta_n(E))=nD_E\). By (1.3), \(|X_n((E,\infty))-h_E(\theta_n(E))|\le2\). Divide by \(n\) and let \(n\to\infty\). \(\square\)

**Lemma 3 (contraction up to the edges).** Let \(M_k(E)=A_{v_k,E}\cdots A_{v_1,E}\) and \(d(x,y)=|\sin(x-y)|\) on \(\mathbb P^1\). There are \(s\in(0,\frac12]\) and \(C,c>0\) with \(\mathbb E\,d(M_k(E)x,M_k(E)y)^s\le Ce^{-ck}\) for all \(E\in K_*\), \(x,y\in\mathbb P^1\), \(k\ge0\).

*Proof.* Let \(E\in K_*\). By Furstenberg's theorem the Lyapunov exponent \(L(E)\) is positive, and \(\frac1m\log|M_m(E)e_x|\to L(E)\) in probability as \(m\to\infty\), uniformly in \(x\) [BDF, Theorem 2.3 and Proposition 3.2; stated there for site laws with compact support containing at least two points and for \(|E|\le2+\max|\operatorname{supp}|\), which is \(E\in K_*\) here]. As \(\|A_{v,E}^{\pm1}\|\le3\), \(|\log|M_m(E)e_x||\le m\log3\). So there is \(m(E)\) with \(\mathbb E\log|M_{m(E)}(E)e_x|\ge\frac12m(E)L(E)\) for all \(x\). The left side is continuous in \(E\), uniformly in \(x\). So \(\mathbb E\log|M_{m(E)}(E')e_x|\ge\eta_E>0\) for all \(x\) and all \(E'\in K_*\) near \(E\). By independence \(\inf_x\mathbb E\log|M_{lm}(E')e_x|\ge l\inf_x\mathbb E\log|M_m(E')e_x|\). As \(K_*\) is compact, there is one \(k_0\) (a large common multiple of finitely many \(m(E)\)) with \(\mathbb E\log|M_{k_0}(E)e_x|\ge1\) for all \(E\in K_*\) and all \(x\).

Let \(B=k_0\log3\). From \(e^{-2st}\le1-2st+2s^2t^2e^{2s|t|}\) we get \(\mathbb E|M_{k_0}(E)e_x|^{-2s}\le1-2s+2s^2B^2e^{2sB}=:\varrho<1\) for a small \(s\in(0,\frac12]\). For \(M\in SL_2(\mathbb R)\), \(d(Mx,My)=d(x,y)/(|Me_x||Me_y|)\). By Cauchy–Schwarz \(\mathbb E\,d(M_{k_0}(E)x,M_{k_0}(E)y)^s\le\varrho\,d(x,y)^s\). Iterating this over the last \(\lfloor k/k_0\rfloor k_0\) steps gives \(\mathbb E\,d(M_kx,M_ky)^s\le\varrho^{\lfloor k/k_0\rfloor}\). \(\square\)

**Lemma 4 (dependence on \(E\)).** For \(0<\delta\le\frac12\) let \(\omega(\delta)=\sup\{|h_a(x)-h_b(x)|:x\in\mathbb R,\ a,b\in K_*,\ |a-b|\le\delta\}\). Then \(\omega(\delta)\le C\kappa(\delta)\log\frac1\delta\).

*Proof.* Let \(a<b\le a+\delta\). \(h_a-h_b\) has period \(\pi\) and vanishes at \(0\); let \(0<x<\pi\). Put \(x_0=x\), \(y_0=0\), \(x_i=F_{v_i,b}(x_{i-1})\), \(y_i=F_{v_i,b}(y_{i-1})\); so \(0\le x_i-y_i\le\pi\). By Lemma 2 at the energy \(b\), \(\mathbb E[h_b(x_k)-h_b(y_k)]=h_b(x)\). By (1.2), \(h_a(F_{v,a}(t))-h_a(F_{v,b}(t))\in[0,\kappa(\delta)]\) for all \(t\). So by Lemma 2 at the energy \(a\) both \(\mathbb E h_a(x_i)\) and \(\mathbb E h_a(y_i)\) change in each step by \(1-N(a)\) minus a number in \([0,\kappa(\delta)]\), and \(|\mathbb E[h_a(x_k)-h_a(y_k)]-h_a(x)|\le k\kappa(\delta)\). By Lemma 3 and Markov's inequality \(|\sin(x_k-y_k)|\le\frac\delta2\) outside an event of probability at most \(C\delta^{-s}e^{-ck}\). If this holds, then \(x_k-y_k\in[0,\delta]\cup[\pi-\delta,\pi]\), and \(h_a(x_k)-h_a(y_k)\), \(h_b(x_k)-h_b(y_k)\) are both in \([0,\kappa(\delta)]\) or both in \([1-\kappa(\delta),1]\). Altogether \(|h_a(x)-h_b(x)|\le(k+1)\kappa(\delta)+C\delta^{-s}e^{-ck}\). Take \(k=\lceil C'\log\frac1\delta\rceil\) with \(C'\) so large that the last term is \(\le\delta\le5\kappa(\delta)\). \(\square\)

## 3. A stopping argument

Let \([a,b]\subset K_*\), \(0<\delta=b-a\le\frac12\), \(\Delta N=N(b)-N(a)\), and for \(j\ge0\)
\[ m_j=h_a(\theta_j(a))-h_a(\theta_j(b)),\qquad W_j=h_a(\theta_j(a))-h_b(\theta_j(b)) \]
(\(W_j\) is the process of [Han, Definition 2.2]). \(m_j\) is the \(\sigma_a\)-mass, with multiplicity, of a path of length \(\Delta_j\). By Lemma 2, with \(\mathcal F_j=\sigma(v_1,\dots,v_j)\),
\[ m_0=W_0=0,\qquad m_j\ge0,\qquad\mathbb E[W_{j+1}-W_j\mid\mathcal F_j]=\Delta N,\qquad|W_j-m_j|\le\omega(\delta). \tag{3.1} \]

**Lemma 5.** For all \(n\ge1\): (a) \(\mathbb P(\max_{j\le n}m_j\ge\frac12)\le2(n\Delta N+\omega(\delta))\). (b) \(\mathbb P(X_n([a,b])\ge k+1)\le\eta_n^k\) for all \(k\ge1\), where \(\eta_n=n\Delta N+2\omega(\delta)+\kappa(\delta)\).

*Proof.* (a) Let \(\tau\) be the minimum of \(n\) and of the first \(j\) with \(m_j\ge\frac12\). By (3.1) and optional stopping \(\frac12\mathbb P(\max_{j\le n}m_j\ge\frac12)\le\mathbb E m_\tau\le\mathbb E W_\tau+\omega(\delta)=\Delta N\,\mathbb E\tau+\omega(\delta)\).

(b) Let \(T_r=\min\{j\ge0:\Delta_j\ge r\pi\}\) (\(r\ge0\)), so \(T_0=0\). If \(\theta_i(a)\ge\theta_i(b)+r\pi\), then \(\theta_{i+1}(a)\ge F_{v_{i+1},a}(\theta_i(b))+r\pi\ge\theta_{i+1}(b)+r\pi\) by (1.2). So \(\Delta_j\ge r\pi\) and \(m_j\ge r\) for all \(j\ge T_r\). If \(r\ge1\) and \(T_r=i+1<\infty\), then \(\theta_i(a)<\theta_i(b)+r\pi\), so \(\theta_{i+1}(a)<F_{v_{i+1},a}(\theta_i(b))+r\pi\le\theta_{i+1}(b)+\delta+r\pi\). Hence \(m_{T_r}\le r+\kappa(\delta)\), also for \(r=0\). On \(\{T_r\le n\}\) let \(\tau=\min(T_{r+1},n)\ge T_r\). By optional stopping
\[ r+\mathbb P(T_{r+1}\le n\mid\mathcal F_{T_r})\le\mathbb E[m_\tau\mid\mathcal F_{T_r}]\le W_{T_r}+n\Delta N+\omega(\delta)\le r+\kappa(\delta)+n\Delta N+2\omega(\delta). \]
So \(\mathbb P(T_{r+1}\le n)\le\eta_n\mathbb P(T_r\le n)\), and \(\mathbb P(T_k\le n)\le\eta_n^k\). By Lemma 1(ii), \(X_n([a,b])\ge k+1\) implies \(T_k\le n\). \(\square\)

## 4. A distortion inequality

**Lemma 6.** Let \(j\ge1\), \(v_1,\dots,v_j\in\mathbb R\) and \(a'<a<b<b'\) with \(\theta_j(a')-\theta_j(b')<\pi\). Then
\[ \sin(\theta_j(a)-\theta_j(b))\cdot\sin(\theta_j(a')-\theta_j(b'))\le\frac{(b-a)(b'-a')}{(a-a')(b'-b)} . \]

*Proof.* Let \(A=\theta_j(b')\) and \(G(E)=\cot(\theta_j(E)-A)\). By (1.1) \(\cot\theta_1=E-v_1\) and \(\cot\theta_i=E-v_i-1/\cot\theta_{i-1}\). So \(\cot\theta_j(E)\) is a rational function of \(E\), real on \(\mathbb R\), that maps the upper half-plane \(\mathbb C_+\) into itself (induction). \(G\) has the same properties, because \(G=\frac{g\cos A+\sin A}{\cos A-g\sin A}\) with \(g=\cot\theta_j\), a real Möbius map of determinant \(1\). Hence
\[ G(E)=\alpha E+\beta+\sum_i\frac{\gamma_i}{p_i-E},\qquad\alpha\ge0,\ \gamma_i>0,\ p_i\in\mathbb R . \]
For \(a'\le E<b'\) we have \(\theta_j(E)-A\in(0,\pi)\), so no \(p_i\) lies in \([a',b')\). Let \(Q\) be the right side of the lemma. I claim \(G(b)-G(a)\le Q\,(G(a)-G(a'))\). For the term \(\alpha E\) the quotient of the two increments is \(\frac{b-a}{a-a'}\le Q\). For the term \(\frac{\gamma_i}{p_i-E}\) both increments are positive, and their quotient is \(\frac{b-a}{a-a'}\cdot\frac{p_i-a'}{p_i-b}\). If \(p_i\ge b'\), then \(\frac{p_i-a'}{p_i-b}=1+\frac{b-a'}{p_i-b}\le\frac{b'-a'}{b'-b}\), so the quotient is \(\le Q\). If \(p_i<a'\), then \(0<\frac{p_i-a'}{p_i-b}<1\). Adding up gives the claim. Now let \(B=\theta_j(b)-A\), \(C=\theta_j(a)-A\), \(D=\theta_j(a')-A\), so \(0<B<C<D<\pi\). As \(\cot x-\cot y=\frac{\sin(y-x)}{\sin x\sin y}\), the claim says
\[ \sin(C-B)\,\sin D\le Q\,\sin B\,\sin(D-C)\le Q. \qquad\square \]

**Corollary 7.** Let \(I=[a,b]\), \(\delta=b-a>0\), \(C_1\ge80\), \(I'=[a',b']\) with \(a'=a-C_1\delta\), \(b'=b+C_1\delta\), and \(j\ge1\). If \(\theta_j(a)-\theta_j(b)\ge\frac14\), then \(\theta_j(a')-\theta_j(b')\ge\pi-\frac{20}{C_1}\).

*Proof.* Let \(\Delta'=\theta_j(a')-\theta_j(b')\); we may assume \(\Delta'<\pi\). By continuity there is \(b_0\in(a,b]\) with \(\theta_j(a)-\theta_j(b_0)=\frac14\). Lemma 6 for \(a'<a<b_0<b'\) gives
\[ \sin\tfrac14\,\sin\Delta'\le\frac{\delta\,(2C_1+1)\delta}{C_1\delta\cdot C_1\delta}\le\frac3{C_1}. \]
Since \(\sin\frac14>0.247\) and \(C_1\ge80\), \(\sin\Delta'\le\frac{12.2}{C_1}<\sin\frac14\). As \(\Delta'\ge\frac14\), it follows that \(\Delta'>\pi-\frac14\) and \(\pi-\Delta'\le\frac\pi2\sin\Delta'\le\frac{20}{C_1}\). \(\square\)

## 5. Proof of Theorem 1

**Lemma 8 (one-sided intervals).** For \(a\in\mathbb R\) and \(n\ge1\): \(\mathbb P(X_n([a,\infty))\ge2)\le\mathbb P(X_n([a,\infty))\ge1)^2\le[(n+1)(1-N(a))]^2\).

*Proof.* Write \(X_{[i,j]}\) for the number of eigenvalues \(\ge a\) of \(H\) restricted to \(\{i,\dots,j\}\) (\(0\) if this is empty). Restricting a box to a part of it is a compression, so by Cauchy's interlacing theorem it does not increase this number, and removing one site lowers it by at most \(1\). Let \(\tau\) be the least \(j\) with \(X_{[1,j]}\ge1\). If \(X_{[1,n]}\ge2\), then \(\tau\le n\), and removing the site \(\tau\) gives \(X_{[1,\tau-1]}+X_{[\tau+1,n]}\ge1\), so \(X_{[\tau+1,n]}\ge1\). By independence \(\mathbb P(X_{[1,n]}\ge2)\le\sum_{j\le n}\mathbb P(\tau=j)\,\mathbb P(X_{[j+1,n]}\ge1)\le\mathbb P(\tau\le n)\,\mathbb P(X_{[1,n]}\ge1)\), and \(\{\tau\le n\}=\{X_{[1,n]}\ge1\}\). This is the first inequality. For the second let \(u_n=\mathbb E X_{[1,n]}\). Removing the site \(n+1\) from a box of \(n+1+l\) sites gives \(u_{n+1+l}\ge u_n+u_l\), so \(u_{m(n+1)}\ge mu_n\) for all \(m\ge1\). Divide by \(m(n+1)\) and let \(m\to\infty\): \(1-N(a)\ge\frac{u_n}{n+1}\), since \(N\) is continuous. \(\square\)

**Proof of Theorem 1.** Taking the closure of \(I\) does not change \(|I|\). So let \(I=[a,b]\), \(\delta=b-a\in(0,\frac12)\), \(n=|\Omega|\). By (2.1) we can fix \(C_1\ge80\), depending only on \(\lambda\), with \(\kappa(20/C_1)\le\frac12\). Let \(a'=a-C_1\delta\), \(b'=b+C_1\delta\), \(\delta'=b'-a'=(2C_1+1)\delta\).

*Case 1: \(\delta'>\frac12\).* Then \(\delta\) is bounded below, and (0.1) is trivial if \(C\) is large.

*Case 2: \(\delta'\le\frac12\) and \(b'>E_*\) or \(a'<-E_*\).* Let \(b'>E_*\). If \(a>E_*\), then \(X_n(I)=0\). If \(a\le E_*\), then \(0\le E_*-a<(C_1+1)\delta\), and \(N(E_*)=1\), so \(1-N(a)\le D(C_1+1)\delta\) by (T2). By Lemma 8 \(\mathbb P(X_n(I)\ge2)\le[2nD(C_1+1)\delta]^2\). The case \(a'<-E_*\) follows by symmetry: the unitary map \(u_j\mapsto(-1)^ju_j\) turns \(H_\Omega\) into \(-H_\Omega\) with \(V\) replaced by \(-V\), and \(-V\) has the law of \(V\). So \(X_n([a,b])\) has the law of \(X_n([-b,-a])\).

*Case 3: \(\delta'\le\frac12\) and \([a',b']\subset K_*\).* Let \(X_n(I)\ge2\), and let \(\tau\) be the least \(j\) with \(\Delta_j\ge\frac14\). By Lemma 1(ii) \(\Delta_n\ge\pi\), so \(1\le\tau\le n\). By (1.4) \(\Delta_\tau\le9\cdot\frac14+\delta<2.75<\pi-\frac14\). So \(\Delta_\tau^+\ge\frac14\) by Lemma 1(i). As \(\{\tau=j\}\in\sigma(v_1,\dots,v_j)\), and \(\Delta_j^+\) depends only on \(v_{j+1},\dots,v_n\) and has the law of \(\Delta_{n-j}\),
\[ \mathbb P(X_n(I)\ge2)\le\sum_{j=1}^n\mathbb P(\tau=j)\,\mathbb P(\Delta_{n-j}\ge\tfrac14)\le\mathbb P\big(\max_{j\le n}\Delta_j\ge\tfrac14\big)^2 . \tag{5.1} \]
Let \(m'_j\) be the quantity \(m_j\) of Section 3 for the interval \([a',b']\), that is, the \(\sigma_{a'}\)-mass of the path \([\theta_j(b'),\theta_j(a')]\). If \(\Delta_j\ge\frac14\), then by Corollary 7 this path has length at least \(\pi-\frac{20}{C_1}\). So either \(m'_j\ge1\), or the path is an arc whose complement has length at most \(\frac{20}{C_1}\), and \(m'_j\ge1-\kappa(\frac{20}{C_1})\ge\frac12\). By Lemma 5(a) for \([a',b']\), (T2), Lemma 4 and (2.1)
\[ \mathbb P\big(\max_{j\le n}\Delta_j\ge\tfrac14\big)\le\mathbb P\big(\max_{j\le n}m'_j\ge\tfrac12\big)\le2\big(n(N(b')-N(a'))+\omega(\delta')\big)\le C\big(n\delta+\delta^{3/4}\log\tfrac1\delta\big). \]
Insert this in (5.1). (0.2) follows from \((x+y)^2\le2x^2+2y^2\) and \(\delta^{3/2}\log^2\frac1\delta\le C_\beta\delta^{1+\beta}\). \(\square\)

## 6. Proof of Theorem 2(a)

For \(|E_0|\ge E_*\) see (T3). Let \(|E|<E_*\) and let \(f_E\) be a fixed Borel version of the density.

**Lemma 9.** \(f_E>0\) almost everywhere on \(\mathbb P^1\).

*Proof.* Let \(Z=\{f_E=0\}\). Since \(0=\nu_E(Z)=\frac12\sum_v\nu_E(T_{v,E}^{-1}Z)\), we have \(|T_{v,E}^{-1}Z\setminus Z|=0\) for \(v=\pm\lambda\). Let \(\mathcal S\) be the set of all \(g\in SL_2(\mathbb R)\) with \(|g^{-1}Z\setminus Z|=0\). It is a semigroup, since \((gh)^{-1}Z=h^{-1}(g^{-1}Z)\) and \(h\) preserves null sets. It is closed, since \(1_Z\circ g_i\to1_Z\circ g\) in \(L^1(\mathbb P^1)\) if \(g_i\to g\). If \(g\in\mathcal S\) is elliptic (\(|\operatorname{tr}g|<2\)), then \(g^{-1}\in\mathcal S\), because \(g\) is conjugate to a rotation and so \(g^{-1}\) is a limit of positive powers of \(g\).

*Step 1: \(\mathcal S\) contains a group.* \(\min_{v=\pm\lambda}|E-v|=\big||E|-|\lambda|\big|<2\). So one of the two letters, say \(A=A_{v,E}\), is elliptic. Let \(A'=A_{-v,E}\) be the other one. Then \(A^{-1}\in\mathcal S\), and with \(t=2v\)
\[ U:=A'A^{-1}=\begin{pmatrix}1&t\\0&1\end{pmatrix}\in\mathcal S,\qquad Y:=A^{-1}A'=\begin{pmatrix}1&0\\-t&1\end{pmatrix}\in\mathcal S,\qquad\operatorname{tr}UY=2-t^2 . \]
As \(0<|t|\le\frac12\), \(UY\) is elliptic, so \((UY)^{-1}\in\mathcal S\), and \(Y^{-1}=(UY)^{-1}U\in\mathcal S\), \(U^{-1}=Y(UY)^{-1}\in\mathcal S\). So \(\mathcal S\) contains the closed group \(\Gamma\) generated by \(U\) and \(Y\).

*Step 2: \(\Gamma=SL_2(\mathbb R)\).* Let \(B_0=Y\), \(B_{i+1}=B_iUB_i^{-1}\in\Gamma\). If \((a_i,c_i)\) is the first column of \(B_i\), then
\[ B_{i+1}=\begin{pmatrix}1-ta_ic_i&ta_i^2\\-tc_i^2&1+ta_ic_i\end{pmatrix},\qquad\text{so}\quad c_{i+1}=-tc_i^2,\quad a_{i+1}=1-ta_ic_i,\quad a_0=1,\ c_0=-t. \]
So \(|c_i|=|t|^{2^{i+1}-1}\), hence \(c_i\neq0\) and \(c_i\to0\); \(|a_{i+1}|\le1+t^2|a_i|\), so \((a_i)\) is bounded and \(a_i\to1\); and \(B_i\to U\) with \(B_i\ne U\). Hence \(\Gamma\) is not discrete. By Cartan's theorem it is a Lie group with a Lie algebra \(\mathfrak g\ne0\), which is invariant under \(\operatorname{Ad}U=\exp(t\operatorname{ad}E_{12})\) and \(\operatorname{Ad}Y=\exp(-t\operatorname{ad}E_{21})\), hence under their logarithms, which are polynomials in \(\operatorname{Ad}U-1\) and \(\operatorname{Ad}Y-1\). On \(\mathfrak{sl}_2(\mathbb R)\) the maps \(\operatorname{ad}E_{12}\), \(\operatorname{ad}E_{21}\) are nilpotent with kernels \(\mathbb RE_{12}\), \(\mathbb RE_{21}\), and a nilpotent map has a non-zero kernel on every non-zero invariant subspace. So \(\mathfrak g\) contains \(E_{12}\), \(E_{21}\) and \([E_{12},E_{21}]\), that is \(\mathfrak g=\mathfrak{sl}_2(\mathbb R)\), and \(\Gamma=SL_2(\mathbb R)\), which is connected.

*Step 3.* \(\mathcal S\) contains all rotations \(R_\alpha\), so \(0=\int_0^\pi|R_\alpha^{-1}Z\setminus Z|\,d\alpha=|Z|\cdot|\mathbb P^1\setminus Z|\). As \(\int f_E=1\), \(|\mathbb P^1\setminus Z|>0\). So \(|Z|=0\). \(\square\)

By Lemma 9 \(F_E>0\) almost everywhere on \(\mathbb R\), and the formula in (T3) gives \(N'(E)>0\) for \(|E|<E_*\). \(\square\)

## 7. Proof of Theorem 2(b)

**Lemma 10.** Uniformly for \(a<b\) in \(K_*\):

- (i) \(\mathbb E X_n((a,b])-n(N(b)-N(a))\to0\) as \(n\to\infty\) and \(b-a\to0\);
- (ii) for \(1\le c<n\) let \(X^{(1)},X^{(2)}\) be the numbers of eigenvalues in \((a,b]\) of the restrictions of \(H\) to \(\{1,\dots,c\}\) and \(\{c+1,\dots,n\}\); then \(\mathbb P(X_n((a,b])\ne X^{(1)}+X^{(2)})\to0\) as \(\min(c,n-c)\to\infty\) and \(b-a\to0\).

*Proof.* Fix \(0<\epsilon<\frac1{10}\), and let \(\operatorname{dist}\) be the distance in \(\mathbb R\). For \(1\le c\le n\) consider

- (g1) \(\operatorname{dist}(\theta_c(a)-\theta_c(b),\pi\mathbb Z)\le2\epsilon\),
- (g2) \(\operatorname{dist}(\theta_c(a),y_0+\pi\mathbb Z)>5\epsilon\), where \(y_0\in\mathbb R\) is fixed or random and independent of \(v_1,\dots,v_c\).

*(g1) fails with small probability.* Let \(1\le\ell\le c\) and \((b-a)9^\ell\le\frac\epsilon4\), and let \(y\) be the image of \(\theta_{c-\ell}(b)\) under \(F_{v_c,a}\circ\dots\circ F_{v_{c-\ell+1},a}\). As in (1.4), \(|y-\theta_c(b)|\le(b-a)9^\ell\le\frac\epsilon4\). By Lemma 3 \(\operatorname{dist}(\theta_c(a)-y,\pi\mathbb Z)\le\frac\pi2\epsilon\) outside an event of probability \(\le C\epsilon^{-s}e^{-c'\ell}\) (\(c'\) is the rate in Lemma 3). *(g2) fails with small probability.* \(\theta_c(a)\) mod \(\pi\) is the direction \(M_c(a)[e_0]\). Let \(x\) have the law \(\nu_a\), independent of the potential and of \(y_0\). Then \(M_c(a)x\) has the law \(\nu_a\), and it is at arc distance \(\le\frac\pi2\epsilon\) from \(\theta_c(a)\) outside an event of probability \(\le C\epsilon^{-s}e^{-c'c}\). So (g2) fails with probability at most \(\kappa(14\epsilon)+C\epsilon^{-s}e^{-c'c}\). Hence (g1) and (g2) hold with a probability whose lower limit is at least \(1-\kappa(14\epsilon)\) as \(c\to\infty\), \(b-a\to0\), uniformly in \(a,b\) and \(y_0\).

(i) Take \(c=n\), \(y_0=\frac\pi2\). The function \(r_E(x)=\lceil\frac x\pi-\frac12\rceil-h_E(x)\) has period \(\pi\) and equals \(-h_E\) on \((-\frac\pi2,\frac\pi2]\). So \(|r_E|\le1\), and \(|r_a-r_b|\le\omega(b-a)\). By (1.3) \(X_n((a,b])=W_n+r_a(\theta_n(a))-r_b(\theta_n(b))\) with \(W_n\) from Section 3, and \(\mathbb E W_n=n(N(b)-N(a))\). If (g1), (g2) hold, then \(\theta_n(b)\) is congruent mod \(\pi\) to a point at distance \(\le2\epsilon\) from \(\theta_n(a)\), and there is no discontinuity of \(r_a\) between them; so \(|r_a(\theta_n(a))-r_a(\theta_n(b))|\le\kappa(2\epsilon)\). Therefore \(|\mathbb E X_n((a,b])-n(N(b)-N(a))|\le\omega(b-a)+\kappa(2\epsilon)+2\,\mathbb P((g1)\text{ or }(g2)\text{ fails})\). Let \(n\to\infty\), \(b-a\to0\), and then \(\epsilon\to0\).

(ii) By 1.2, applied to the three boxes, \(X^{(1)}\), \(X^{(2)}\), \(X_n((a,b])\) are the numbers of \(E\in(a,b]\) with \(\theta_c(E)\in\frac\pi2+\pi\mathbb Z\), with \(\varphi_c(E)\in\pi\mathbb Z\), and with \(\varphi_c(E)-\theta_c(E)\in\pi\mathbb Z\). The three functions \(-\theta_c\), \(\varphi_c\), \(\varphi_c-\theta_c\) are continuous and strictly increasing. By the estimates above, applied to \(\theta_c\) with \(y_0=\frac\pi2\) and with \(y_0=\varphi_c(a)\) (which is independent of \(v_1,\dots,v_c\)), and by 1.3 to \(\varphi_c\), the following holds outside an event whose probability has upper limit at most \(3\kappa(14\epsilon)\): \(\theta_c(a)-\theta_c(b)\) and \(\varphi_c(b)-\varphi_c(a)\) differ by at most \(2\epsilon\) from \(k_1\pi\) and \(k_2\pi\) with integers \(k_1,k_2\ge0\), and at \(E=a\) each of the three functions has distance \(>5\epsilon\) from the lattice where it is counted. So their increments over \((a,b]\) are \(k_1\pi\), \(k_2\pi\), \((k_1+k_2)\pi\) up to \(2\epsilon,2\epsilon,4\epsilon\), and the numbers are \(k_1,k_2,k_1+k_2\). Let \(\epsilon\to0\). \(\square\)

**Proof of Theorem 2(b).** *Let \(|E_0|\ge E_*\).* By symmetry let \(E_0\ge E_*\). By Lemma 8, \(\mathbb P(\zeta_n([-r,\infty))\ge1)\le(n+1)(1-N(E_0-\frac rn))\to0\) for every \(r>0\), because \(N(E_0)=1\) and \(N'(E_0)=0\). So \(\zeta_n\) converges to the empty configuration.

*Let \(|E_0|<E_*\)* and \(\rho=N'(E_0)\in(0,\infty)\). Let \(U_1,\dots,U_q\) be disjoint bounded intervals \((\alpha_l,\beta_l]\subset(\alpha,\beta]\), \(I_l=E_0+\frac1nU_l\), \(I=E_0+\frac1n[\alpha,\beta]\); for large \(n\) these are in \(K_*\). Fix \(m\ge1\) and divide \(\{1,\dots,n\}\) into \(m\) consecutive boxes \(\Omega_i\) with \(n_i=\frac nm+O(1)\) sites. By \(m-1\) applications of Lemma 10(ii) for each \(l\), \(X_n(I_l)=\sum_iX_{\Omega_i}(I_l)\) for all \(l\) with probability tending to \(1\) as \(n\to\infty\). The vectors \(Z_i=(X_{\Omega_i}(I_l))_{l\le q}\), \(i\le m\), are independent. By Lemma 10(i) and the definition of \(\rho\)
\[ \mathbb E X_{\Omega_i}(I_l)=n_i\big[N(E_0+\tfrac{\beta_l}n)-N(E_0+\tfrac{\alpha_l}n)\big]+o(1)=\frac{\rho|U_l|}m+o(1)\qquad(n\to\infty). \]
Let \(Y_i=X_{\Omega_i}(I)\), so \(|Z_i|:=\sum_lX_{\Omega_i}(I_l)\le Y_i\). By Theorem 1 \(\limsup_n\mathbb P(Y_i\ge2)\le C(\beta-\alpha)^2m^{-2}\). By Lemma 5(b) \(\mathbb P(Y_i\ge k+1)\le\eta^k\) with \(\eta\to\rho(\beta-\alpha)/m\) as \(n\to\infty\). So for \(m>2\rho(\beta-\alpha)\)
\[ \limsup_n\mathbb E[Y_i;Y_i\ge2]=\limsup_n\Big(2\,\mathbb P(Y_i\ge2)+\sum_{k\ge2}\mathbb P(Y_i\ge k+1)\Big)\le\frac{C'}{m^2}, \]
where \(C'\) does not depend on \(m\). For \(t\in\mathbb R^q\) and \(z\in\mathbb Z_{\ge0}^q\) with \(|z|=\sum z_l\), the number \(e^{it\cdot z}-1-\sum_lz_l(e^{it_l}-1)\) is \(0\) if \(|z|\le1\) and at most \(2+2|z|\le3|z|\) in modulus otherwise. With \(w=\rho\sum_l|U_l|(e^{it_l}-1)\) it follows that
\[ \limsup_n\Big|\mathbb E e^{it\cdot Z_i}-1-\frac wm\Big|\le\frac{3C'}{m^2}. \]
As \(\operatorname{Re}w\le0\), \(|e^{w/m}|\le1\), and \(|e^{w/m}-1-\frac wm|\le\frac{|w|^2}{m^2}\) for \(m\ge|w|\). Comparing the products of \(m\) factors of modulus \(\le1\), \(\limsup_n|\mathbb E e^{i\sum_lt_lX_n(I_l)}-e^w|\le(3C'+|w|^2)/m\). Let \(m\to\infty\): \((\zeta_n(U_1),\dots,\zeta_n(U_q))\) converges in law to independent Poisson variables with means \(\rho|U_l|\). A function \(\psi\in C_c(\mathbb R)\) is uniformly approximated by step functions, and \(\zeta_n((\alpha,\beta])\) is tight. So \(\int\psi\,d\zeta_n\) converges in law to \(\int\psi\,d\Pi\), \(\Pi\) the Poisson process with intensity \(\rho\,dx\), for every \(\psi\); this is convergence in law in the vague topology. \(\Pi\) has almost surely no point at \(0\) and at \(L\), so the restrictions to \([0,L]\) converge as well. \(\square\)

## 8. Remarks (not used above)

1. *Constants.* If [P183, Lemma 1.1(b)] is used instead of Lemma 3 (contraction with rate \(\lambda^6\) and exponent \(|\lambda|^3\) and an absolute \(C\)), then \(\omega(\delta)\le C|\lambda|^{-6}\kappa(\delta)\log\frac1\delta\) with an absolute \(C\), one can take \(C_1=80|\lambda|^{-4800}\) (use \(\|f_E\|_{L^2}\le|\lambda|^{-2400}\) for \(\kappa(20/C_1)\le\frac12\)), and the constant in (0.1) is at most \(|\lambda|^{-C}\) with an absolute \(C\).
2. *Larger \(\beta\).* If \(\sup_{E\in K_*}\|f_E\|_{L^q}<\infty\) for one \(q>4\), the same proof gives (0.1) with \(|I|^{1-1/q}\) in place of \(|I|^{3/4}\), hence (0.2) for \(\beta<1-\frac2q\). [P183, Proposition 2.1] is stated for every \(q\ge2\), and used as in Step 3 of the proof of Proposition 2.2 there it gives such a bound for \(0<|\lambda|\le\lambda_0(q)\). So every \(\beta<1\) is reached for small \(\lambda\) (depending on \(\beta\)).
3. *Short boxes.* By (1.4) \(\Delta_n<9^n|I|\). So \(X_\Omega(I)\le1\) if \(9^{|\Omega|}|I|\le\pi\) (this is known: [RKFS, Theorem 1]).
4. *Other site laws.* The proof gives, for every site law \(\mu\) with compact support that is not a point mass and every compact \(K\subset\mathbb R\), \(\mathbb P(X_n([a,b])\ge2)\le4\big(n(N(b')-N(a'))+\omega_K(b'-a')\big)^2\) whenever \([a',b']=[a-C_1(b-a),b+C_1(b-a)]\subset K\) and \(b-a\le\delta_0\), with \(C_1,\delta_0\) depending on \(\mu,K\) (write \(A_{v,E}=A_{v-E,0}\) to get Lemma 3 at every real \(E\)). So condition (K) of `RESULT.md` is not needed for such an estimate.
5. *What is needed, and why \(\lambda\) must be small* (`RESULT.md`, Theorems E and F). Let \(\lambda\neq0\) be arbitrary and let \(K\) be a compact interval with interior points and \(\big||E|-|\lambda|\big|<2\) on \(K\). If an estimate of the form [B1, (1.14)] with some \(\beta>0\) holds for all boxes and all \(I\subset K\), then \(N\) is Lipschitz on \(K\). If \(N\) is Lipschitz on \(K\), then \(|E|+|\lambda|\le\frac52\) on \(K\). For \(|\lambda|>\frac14\) one can take \(K\) with \(|E|+|\lambda|>\frac52\) (near \(2+|\lambda|\) if \(|\lambda|<2\), near \(|\lambda|\) otherwise). So for every \(|\lambda|>\frac14\) the estimate of P322 is false for some intervals \(I\subset\mathbb R\), whatever the constants, and Theorem 1 cannot hold with a \(\lambda_0>\frac14\). The Poisson statement at an \(E_0\) with \(\big||E_0|-|\lambda|\big|<2\), with some intensity \(\rho\in(0,\infty)\), is equivalent to \(N'(E_0)=\rho\).
6. *The edges.* The covering Lemma 7.1 of `RESULT.md`, which was the main step there, is false at \(|E|=2+|\lambda|\). For \(\lambda>0\), \(E=2+\lambda\), \(v=\lambda\) take \(J=[\frac\pi2,\frac{5\pi}4]\), \(J'=[\frac\pi4,\pi]\): \(\nu_E\) lives on \(\{\tan x\in[0,1]\}\), \(\sigma_E\) on \([\frac\pi4,\frac\pi2]\), and \(\tan(T_{v,E}x)=1/(2-\tan x)\); so \(T_{v,E}J=[0,\frac\pi4]\), \(T_{v,E}J\cup J'=\mathbb P^1\), but \(\sigma_E(J)=\nu_E(J')=0\). Lemma 6 replaces it.
7. *A second proof.* An unpublished note of this project (sha256 `eba6e73b23dd…`) proves the estimate asked for in P322, for all intervals, by another argument: it keeps the interval \(I\), stops one step before the \(\sigma_a\)-mass reaches \(\frac14\), and bounds the probability that both gaps are macroscopic at one fixed site. The second term is there \(C|\Omega||I|^{1+\beta}\), \(\beta<\frac12\). I checked it line by line and found it correct (`CHECK-EDGE-NOTE.md`).

## 9. What this does and does not settle

**Settled, if (T) is correct.** P322: the estimate that Bourgain conjectured in [B1, Section 5] holds for all \(0<|\lambda|\le\lambda_0\), with \(\beta=\frac12\), for all boxes and all intervals of length \(<\frac12\), at the band edges and across them. P319: for all \(0<|\lambda|\le\lambda_0\) the rescaled eigenvalues near every real \(E_0\) converge to a Poisson process with intensity \(N'(E_0)\), which is positive exactly on \((-2-|\lambda|,2+|\lambda|)\).

**Not settled.** \(\lambda_0\) is absolute but not explicit; it comes from (T). For \(\lambda_0<|\lambda|\le\frac14\) nothing is claimed. The second term in (0.1) is not claimed to be optimal. The input (T) and this file have been checked only by AI models.

## 10. Due to others, and new

**Due to others.** Problems and form of the estimates: Bourgain [B1, B2]. The input (T): the authors of the P183 texts of this project; for the sources of their method see the credits there and in the audit (finding F1). The function \(h_E\), Lemma 2, the process \(W_j\) and its constant drift, and stopping times at phase crossings: Han [Han, Lemma 2.3, Definition 2.2, Section 3]. The formula behind (T3), \(N(b)-N(a)=\mathbb P(a\le v+\tan x+\tan y\le b)\) with independent \(x\sim\nu_a\), \(y\sim\nu_b\), \(v\): Duarte, Gorodetski and Kleptsyn [DGK, Theorem 2.4, Corollary 2.5]. Lemma 3 is due to Le Page in general; the proof is close to [Han, Lemma 3.3]. The minimal distance of two eigenvalues (Remark 3): Rivkind, Krivolapov, Fishman, Soffer [RKFS]. That two eigenvalues in \(I\) force events on two disjoint parts of the box, whose probabilities multiply, is a known principle: [B2, Lemma 3], [Kl, Theorem 2.1], [Sh, Theorem 3.1], [HN, Appendix D]; there \(I\) is enlarged by a power of the length of the box, or a power is lost in the probability. Han [Han, Theorem 1.1] proved, for every \(\lambda\neq0\), the Poisson limit in the scale unfolded by \(N\), and in the linear scale wherever \(N'(E_0)\in(0,\infty)\) exists; so P319 also follows from (T3), Lemma 9 and [Han], and Section 7 is an independent proof of this step. The function theory in Lemma 6 (rational functions preserving \(\mathbb C_+\), a case of the Schwarz–Pick lemma) and the interlacing in Lemma 8 are standard. The division into \(m\) blocks with \(n\to\infty\) before \(m\to\infty\) is standard.

**New, as far as I know.** Theorem 1, its proof by (5.1) and Corollary 7 (an enlargement of \(I\) by a constant factor is enough, and no localization, no box-length restriction and no compactness argument for pairs of arcs is needed); positivity of \(N'\) on the whole open spectrum, also where one of the two letters is not elliptic (Lemma 9); Lemma 10 and the proof of the Poisson limit from two moments.

## 11. Numerical checks (evidence only, not part of any proof)

Lemma 6: \(9\cdot10^5\) random cases (\(j\le40\), \(|\lambda|\le1\), energies inside and outside the spectrum), no violation, largest quotient of the two sides \(0.99\); Corollary 7: \(2.4\cdot10^5\) cases with \(C_1=200\), no violation. The inclusion \(\{X_n(I)\ge2\}\subset\bigcup_j\{\Delta_j\ge\frac14,\Delta_j^+\ge\frac14\}\): \(2.5\cdot10^4\) random potentials, no violation. The decomposition in Lemma 8: \(3000\) cases. \(U\), \(Y\) and \(\operatorname{tr}UY\) in Lemma 9 were computed symbolically. (`num2/u1_distortion.py`, `num2/u2_covering.py`.)

## References (read at the places cited)

- [P183] `../p183/NOTE-1-MAIN-PROOF.md` of this project, 29 December 2026, sha256 `257282131a6390e6aeb51eb83ffaeac206325472d5eccbf498bc85fcde82df7e`; its input `../p183/NOTE-2-WINDOW-GAP.md`, sha256 `fd6b52a6a24fac28604879965b9dad3b53cc3f858f131a694488eaad8cd2f862`; audits in `../p183/`.
- [B1] J. Bourgain, *On eigenvalue spacings for the 1-D Anderson model with singular site distribution*, arXiv:1308.4905v1 (22 August 2013). Proposition 4, Section 5.
- [B2] J. Bourgain, *On the local eigenvalue spacings for certain Anderson–Bernoulli Hamiltonians*, arXiv:1308.4562v1 (21 August 2013). Proposition 2, Lemma 3.
- [BDF] V. Bucaj, D. Damanik, J. Fillman, V. Gerbuz, T. VandenBoom, F. Wang, Z. Zhang, *Localization for the one-dimensional Anderson model via positivity and large deviations for the Lyapunov exponent*, arXiv:1706.06135v2 (3 August 2017). Theorem 2.3, Proposition 3.2.
- [DGK] P. Duarte, A. Gorodetski, V. Kleptsyn, *The fibered rotation number*, arXiv:2512.00195v1 (28 November 2025). Theorem 2.4, Corollary 2.5.
- [Han] Y. Han, *Poisson statistics for one-dimensional Anderson–Bernoulli Schrödinger operators*, arXiv:2610.21268v2 (3 November 2026). Theorem 1.1, Lemma 2.3, Definition 2.2, Section 3. Unrefereed.
- [HN] P. D. Hislop, F. Nakano, *Eigenvalue statistics for random polymer models: localization and delocalization*, arXiv:2508.21215v1 (28 August 2025). Appendix D.
- [Kl] F. Klopp, *Inverse tunneling estimates and applications to the study of spectral statistics of random operators on the real line*, arXiv:1101.0900v4 (22 January 2012). Theorem 2.1.
- [RKFS] A. Rivkind, Y. Krivolapov, S. Fishman, A. Soffer, *Eigenvalue repulsion estimates and some applications for the one-dimensional Anderson model*, arXiv:1102.2109v1 (10 February 2011). Theorem 1.
- [Sh] C. Shirley, *Decorrelation estimates for random discrete Schrödinger operators in dimension one and applications to spectral statistics*, arXiv:1311.6036v1 (23 November 2013). Theorem 3.1.
