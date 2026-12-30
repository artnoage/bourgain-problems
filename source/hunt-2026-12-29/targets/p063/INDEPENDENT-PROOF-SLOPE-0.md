*Independent proof of Theorem C of `NOTE-SLOPE-0.md`, written on 30 December 2026 by an AI agent (Grok Bot using Grok Build) that was given only the statement. It did not see that text, its audit, or the sheet of Problem P063. Its plan turned out to be similar to the plan of the first proof: an extremal triple for a limit of the form, a sequence of scales, a relation between functions with values in a group of frequencies, and the proof that one of these functions is constant on a set of positive measure. The tools are different. This proof works with almost periodic components of the functions instead of frequency windows, and it obtains the relation from the theorems of Balog, Szemerédi and Gowers, of Plünnecke and Ruzsa, and of Freiman. A second AI agent read this proof line by line and found no gap. It is not refereed, and no human has checked it. By the change of variables in Section 5.1 of the paper `papers/p063-bilinear-averages-constant-slopes.pdf` the same proof gives the decay on the sets with α' = 1 (Theorem D there). sha256 of the original file: dd79e8e5a5ec3ee39af7576ad14ff7be57883a57d8fb0b79d8f073bf94a3d14a.*

# On the set where α' = 0 the condition (∗) is sufficient: an independent proof

## 0. Statement and strategy

### 0.1 Statement

Let \(\alpha:\mathbb R\to\mathbb R\) be \(C^\infty\), let \(\tau\in C_c^\infty(\mathbb R)\) be real or complex valued, and suppose that \(E=\{y:\tau(y)\neq0,\ \alpha'(y)=0\}\) has positive measure. Put \(w=\tau 1_E\), \(e(t)=e^{2\pi i t}\) and
\[
T_w(f,g)(x)=\int f(x+\alpha(y))\,g(x+y)\,w(y)\,dy .
\]

**Theorem 1.** Suppose that
\[
(*)\qquad \lim_{|m|\to\infty}\ \sup_{\lambda\in\mathbb R}\Big|\int_E\tau(y)\,e\big(\lambda(\alpha(y)-y)+my\big)\,dy\Big|=0 .
\]
Then
\[
(0.1)\qquad \sup\{\|T_w(f,g)\|_{L^2(\mathbb R)}:\ \|f\|_2,\|g\|_2\le1,\ \widehat f=0\text{ on }(-N,N)\}\to0\qquad(N\to\infty),
\]
\[
(0.2)\qquad \sup\{\|T_w(f,g)\|_{L^2(\mathbb R)}:\ \|f\|_2,\|g\|_2\le1,\ \widehat g=0\text{ on }(-N,N)\}\to0\qquad(N\to\infty).
\]
In particular \(T_w\) has the following two properties.

* (D) For every compact interval \(Q\) the supremum of \(\|T_w(f,g)\|_{L^2(Q)}\) over all \(f,g\) with \(\|f\|_2,\|g\|_2\le1\) and \(\widehat f=0\) on \((-N,N)\) tends to \(0\) as \(N\to\infty\).
* (K) The set \(\{T_w(f,g)|_{[0,1]}:\|f\|_2,\|g\|_2\le1\}\) is relatively compact in \(L^2[0,1]\).

**Corollary 2.** For \(w=\tau1_E\) the four properties \((*)\), (0.1), (D), (K) are equivalent.

*Proof of the corollary.* \((*)\) implies (0.1) by Theorem 1, and (0.1) implies (D) trivially.

(D) implies (K). Let \(f_N\) be the part of \(f\) with frequencies in \((-N,N)\). On \([0,1]\) we have \(T_w(f,g)=T_w(f-f_N,g)+T_w(f_N,g)\). By (D) the first term is at most \(\varepsilon_N\) in \(L^2[0,1]\) for all \(f,g\) in the unit ball, with \(\varepsilon_N\to0\). The second term is \(\int k(x,v)g(v)\,dv\) with \(k(x,v)=f_N(x+\alpha(v-x))w(v-x)\). For fixed \(N\) the functions \(f_N\), \(\|f\|_2\le1\), are uniformly bounded and equicontinuous. So these kernels form a relatively compact set in \(L^2([0,1]\times\mathbb R)\), and the Hilbert–Schmidt operators with these kernels map the unit ball into a relatively compact subset of \(L^2[0,1]\). So the set in (K) is totally bounded.

(K) implies \((*)\). If \((*)\) is false, there are \(\delta>0\), \(|m_n|\to\infty\) and \(\lambda_n\in\mathbb R\) such that the integrals \(c_n=\int_E\tau(y)e(\lambda_n(\alpha(y)-y)+m_ny)\,dy\) satisfy \(|c_n|\ge\delta\). Choose \(C\) such that \([-C,C]\) contains \([0,1]+E\) and \([0,1]+\alpha(E)\), and put \(f_n(x)=e(\lambda_nx)1_{[-C,C]}(x)\), \(g_n(x)=e((m_n-\lambda_n)x)1_{[-C,C]}(x)\). Then \(T_w(f_n,g_n)(x)=c_n\,e(m_nx)\) on \([0,1]\). This sequence tends to \(0\) weakly in \(L^2[0,1]\), and its norms are at least \(\delta\). So it has no convergent subsequence, although \(\|f_n\|_2=\|g_n\|_2=(2C)^{1/2}\). \(\square\)

### 0.2 Strategy

The proof is by contradiction.

* **Section 1.** \((*)\) implies \(\int_E\psi(y)e(\xi\alpha(y)+\eta y)\,dy\to0\) at infinity in \(\mathbb R^2\) for every \(\psi\in L^1(E)\). One reduces to \(w=1_E\) with \(E\) in a short interval and localises. If the theorem is false, there are functions \(f_n,g_n,h_n\) in the unit ball of \(L^2\), supported in a fixed interval, with \(|\iint f_n(x+\alpha(y))g_n(x+y)h_n(x)1_E(y)\,dx\,dy|\ge\delta_1\), and \(f_n\to0\) or \(g_n\to0\) weakly.
* **Section 2.** One passes to the limit along an ultrafilter and obtains a trilinear form \(\Lambda\) on a Hilbert space \(\mathcal H\) of bounded sequences of functions.
* **Section 3.** For every infinitesimal scale \(s=(s_n)\) the space \(\mathcal H\) splits into an almost periodic part \(\mathcal K_s\), spanned by sequences that look like \(e(\theta_nx)\) times something constant at the scale \(s_n\), and a weakly mixing part. If one of the three functions is in \(\mathcal K_s\), only the \(\mathcal K_s\)-parts of the other two contribute to \(\Lambda\). Because \(\alpha\) varies on \(E\) only to second order, more is true: if \(f\in\mathcal K_s\), then only the \(\mathcal K_t\)-parts, \(t=s^{1/2}\), of all three functions contribute.
* **Section 4.** One takes an extremizer \((f,g,h)\) of \(|\Lambda|\) among the \(f\) without a "standard" component. For each \(s\) it lies either in \(\mathcal K_s\) or in \(\mathcal K_s^\perp\), and the set of the \(s\) of the first kind is closed under \(s\mapsto s^{1/2}\). From this one gets scales \(s_1\le s_2\le\dots\) at which \(f,g,h\) are almost periodic, while the largest single frequency component of \(f\) tends to \(0\).
* **Section 5.** The frequencies at the scales \(s_j\) form torsion free groups. The local distribution of the frequencies of \(f,g,h\) near \(x\) is described by measures \(a_x,b_x,c_x\) on the inverse limit \(\Xi\) of these groups, and the density of \(\Lambda\) at \((x,y)\) by a complex measure \(\lambda_{x,y}\) on \(\Xi^2\) that is dominated by the square root of each of the three products of two of the measures \(a_{x+\alpha(y)},b_{x+y},c_x\).
* **Section 6.** Such a triple domination forces atoms. Here the theorems of Balog–Szemerédi–Gowers and Freiman are used.
* **Section 7.** The atoms give measurable "frequency functions" with \(\xi(x+\alpha(y))+\eta(x+y)+\zeta(x)=0\) on a set of positive measure in \(\mathbb R\times E\). A bootstrap argument, based again on the second order contact, shows that \(\xi\) is constant on a set of positive measure.
* **Section 8.** This contradicts the smallness of the single frequency components.

Sections 6 and 7 are self-contained and can be read first.

Conventions: \(\widehat f(\xi)=\int f(x)e(-\xi x)\,dx\); \(\|\cdot\|\) is the norm of \(L^2(\mathbb R)\) (from Section 2 on also the norm of \(\mathcal H\)); \(|A|\) is the Lebesgue measure of \(A\); "measurable" means Lebesgue measurable, except for subsets of \(\Xi\), where it means Borel.

## 1. Reductions

By Cauchy–Schwarz, applied to the splitting \(|f(x+\alpha(y))w'(y)|\cdot|g(x+y)h(x)|\) of the integrand, we have for all \(w'\in L^2(\mathbb R)\)
\[
(1.1)\qquad \iint|f(x+\alpha(y))\,g(x+y)\,h(x)\,w'(y)|\,dx\,dy\le\|w'\|\,\|f\|\,\|g\|\,\|h\| .
\]
As \(\alpha'\) is continuous, \(\alpha'=0\) on the compact set \(\overline E\).

### 1.1 A Rajchman property for all densities

**Lemma 1.1.** Assume \((*)\). Then for every \(\psi\in L^1(E)\)
\[
(\mathrm R)\qquad m_\psi(\xi,\eta):=\int_E\psi(y)\,e(\xi\alpha(y)+\eta y)\,dy\to0\qquad\text{as }|\xi|+|\eta|\to\infty .
\]

*Proof.* First let \(\psi=\tau\). We have \(\xi\alpha(y)+\eta y=\xi(\alpha(y)-y)+(\xi+\eta)y\). So \((*)\) says: for every \(\varepsilon>0\) there is \(R\) with \(|m_\tau(\xi,\eta)|\le\varepsilon\) for all \((\xi,\eta)\) with \(|\xi+\eta|\ge R\). Now let \(c=\xi+\eta\in[-R,R]\); in this region \(|\xi|\to\infty\) when \(|\xi|+|\eta|\to\infty\). Put \(\beta(y)=\alpha(y)-y\). As \(\beta'=-1\) on \(\overline E\), this compact set is covered by finitely many compact intervals \(J_i\) with disjoint interiors on which \(\beta'\le-1/2\). On \(J_i\) we substitute \(u=\beta(y)\):
\[
\int_{E\cap J_i}\tau(y)e(cy)\,e(\xi\beta(y))\,dy=\int k_{i,c}(u)\,e(\xi u)\,du,\qquad k_{i,c}\in L^1(\mathbb R).
\]
The map \(c\mapsto k_{i,c}\) is continuous from \([-R,R]\) to \(L^1(\mathbb R)\). So \(\{k_{i,c}:|c|\le R\}\) is compact in \(L^1(\mathbb R)\), and by the Riemann–Lebesgue lemma the right side tends to \(0\) as \(|\xi|\to\infty\), uniformly in \(|c|\le R\). This proves (R) for \(\psi=\tau\).

For \(\psi(y)=\tau(y)e(ky)\) we have \(m_\psi(\xi,\eta)=m_\tau(\xi,\eta+k)\). So (R) holds for \(\psi=\tau P\) with every trigonometric polynomial \(P\). These functions are dense in \(L^1(E)\): if \(\psi\in L^1(E)\), then \(\psi/\tau\in L^1(E,|\tau|dy)\), and as \(E\) is bounded, trigonometric polynomials of a fixed large period are dense in \(L^1(E,|\tau|dy)\). Since \(|m_\psi-m_{\psi'}|\le\|\psi-\psi'\|_1\), (R) follows for all \(\psi\). \(\square\)

### 1.2 Reduction to \(w=1_E\) with \(E\) in a short interval

Call a function \(w'\in L^2(\mathbb R)\) with bounded support *good* if (0.1) and (0.2) hold with \(w'\) in place of \(w\). By (1.1) finite sums of good functions are good, and so are \(L^2\)-limits of good functions.

**Theorem 1'.** Let \(\alpha\in C^\infty(\mathbb R)\) be real valued, let \(J_0\) be a compact interval with \(|\alpha'|\le1/2\) on \(J_0\), let \(E\subset J_0\) be measurable with \(|E|>0\) and \(\alpha'=0\) on \(E\), and assume that (R) holds for all \(\psi\in L^1(E)\). Then \(1_E\) is good.

*Theorem 1' implies Theorem 1.* Let \(E\) be as in Theorem 1. Cover \(\overline E\) by finitely many compact intervals \(J_i\) with disjoint interiors such that \(|\alpha'|\le1/2\) on \(J_i\). Property (R) is inherited by \(E\cap J_i\). So by Theorem 1' each function \(1_{E\cap J_i}\) is good (this is trivial if \(|E\cap J_i|=0\)). Let \(L\) be larger than the length of an interval that contains \(\operatorname{supp}\tau\) in its interior. The \(L\)-periodic extension of \(\tau\) is smooth. So for each \(\varepsilon>0\) there is a trigonometric polynomial \(P(y)=\sum_kc_ke(ky/L)\) with \(|P-\tau|\le\varepsilon\) on \(E\). Now
\[
T_{e(k\cdot/L)1_{E\cap J_i}}(f,g)(x)=e(-kx/L)\,T_{1_{E\cap J_i}}\big(f,e(k\cdot/L)g\big)(x).
\]
The function \(e(k\cdot/L)g\) has the norm of \(g\), and if \(\widehat g=0\) on \((-N,N)\), then its Fourier transform vanishes on \((-N+|k|/L,\,N-|k|/L)\). So \(P1_E\) is good. It differs from \(w=\tau1_E\) by at most \(\varepsilon|E|^{1/2}\) in \(L^2\). Hence \(w\) is good, i.e. (0.1) and (0.2) hold. \(\square\)

*(D) and (K).* (D) follows trivially from (0.1), and (K) follows from (D), as was shown after Corollary 2.

**From now on \(\alpha,J_0,E\) are as in Theorem 1'.** Put \(C_0=\max(1,\frac12\sup_{J_0}|\alpha''|)\). By Taylor's formula
\[
(1.2)\qquad |\alpha(y')-\alpha(y)|\le C_0|y'-y|^2\qquad\text{for }y\in E,\ y'\in J_0 .
\]
The map \(y\mapsto y-\alpha(y)\) is injective on \(J_0\) and has derivative \(1\) at the points of \(E\). The map \((x,y)\mapsto(x+\alpha(y),x+y)\) is injective on \(\mathbb R\times J_0\), and its Jacobian determinant is \(1-\alpha'(y)\), which is \(1\) on \(\mathbb R\times E\). Hence for all measurable \(k\ge0\) on \(\mathbb R^2\) and \(q\ge0\) on \(\mathbb R\), and all \(v\in\mathbb R\),
\[
(1.3)\qquad \iint_{\mathbb R\times E}k(x+\alpha(y),x+y)\,dx\,dy\le\iint_{\mathbb R^2}k(u,v)\,du\,dv,\qquad \int_Eq(v-y+\alpha(y))\,dy\le\int_{\mathbb R}q(u)\,du .
\]
For \(f,g,h\in L^2(\mathbb R)\) we write
\[
\Lambda_0(f,g,h)=\iint_{\mathbb R\times E}f(x+\alpha(y))\,g(x+y)\,h(x)\,dx\,dy,\qquad|\Lambda_0(f,g,h)|\le|E|^{1/2}\|f\|\,\|g\|\,\|h\| .
\]

### 1.3 Localisation

**Lemma 1.2.** Suppose that \(1_E\) is not good. Then there are \(M<\infty\), \(\delta_1>0\) and functions \(f_n,g_n,h_n\in L^2(\mathbb R)\), \(n=1,2,\dots\), supported in \([-M,M]\) and of norm at most \(1\), such that \(|\Lambda_0(f_n,g_n,h_n)|\ge\delta_1\) for all \(n\), and such that \(f_n\to0\) weakly in \(L^2(\mathbb R)\) or \(g_n\to0\) weakly in \(L^2(\mathbb R)\).

*Proof.* Suppose that the condition with \(\widehat f=0\) on \((-N,N)\) is violated (the other case is treated in the same way). Let \(T=T_{1_E}\). There are \(\delta>0\), \(N_n\to\infty\) and \(F_n,G_n\) of norm \(1\) with \(\widehat{F_n}=0\) on \((-N_n,N_n)\) and \(\|T(F_n,G_n)\|\ge\delta\). Let \(C\) be such that \(E\) and \(\alpha(E)\) are contained in \([-C,C]\), and let \(J=[-C,1+C]\). There is a Schwartz function \(\rho\) such that \(\widehat\rho\) has compact support in \((-1,1)\) and \(|\rho|\ge1\) on \(J\): take \(\rho(x)=2\widehat\varphi(\varepsilon x)\) with \(\varphi\in C_c^\infty(-1,1)\), \(\int\varphi=1\) and small \(\varepsilon>0\). Put \(\rho_k=\rho(\cdot-k)\) and \(S=\sup_x\sum_{k\in\mathbb Z}|\rho(x-k)|^2<\infty\). Then \(\sum_k\|f\rho_k\|^2\le S\|f\|^2\) for all \(f\in L^2(\mathbb R)\). For \(x\in[k,k+1)\) the value \(T(f,g)(x)\) depends only on the restrictions of \(f\) and \(g\) to \(k+J\).

Let \(\delta_1=\delta/(2S)\). Suppose that \(\|T(F_n,G_n)\|_{L^2[k,k+1)}<\delta_1\|F_n\rho_k\|\,\|G_n\rho_k\|\) for all those \(k\) for which the left side is not \(0\). Then \(\delta^2\le\delta_1^2\sum_k\|F_n\rho_k\|^2\|G_n\rho_k\|^2\le\delta_1^2S^2\), a contradiction. So there is \(k=k_n\) such that the left side is positive and at least \(\delta_1\|F_n\rho_k\|\,\|G_n\rho_k\|\). Then \(F_n\rho_k\) and \(G_n\rho_k\) are not \(0\). Put
\[
\widetilde F_n(x)=\frac{(F_n\rho_k)(x+k)}{\|F_n\rho_k\|},\qquad\widetilde G_n(x)=\frac{(G_n\rho_k)(x+k)}{\|G_n\rho_k\|},\qquad f_n=\frac{1_J}{\rho}\widetilde F_n,\qquad g_n=\frac{1_J}{\rho}\widetilde G_n .
\]
The functions \(f_n,g_n\) are supported in \(J\) and have norm at most \(1\). For \(x\in[0,1)\) we have \(T(F_n,G_n)(x+k)=\|F_n\rho_k\|\,\|G_n\rho_k\|\,T(f_n,g_n)(x)\). So \(\|T(f_n,g_n)\|_{L^2[0,1)}\ge\delta_1\), and there is \(h_n\) of norm \(1\), supported in \([0,1]\), with \(|\Lambda_0(f_n,g_n,h_n)|=|\int T(f_n,g_n)h_n|\ge\delta_1\). The Fourier transform of \(F_n\rho_k\) vanishes on \((-N_n+1,N_n-1)\). So \(\widetilde F_n\to0\) weakly, and \(f_n\to0\) weakly, since \(1_J/\rho\) is a fixed bounded function. Take \(M=1+C\). \(\square\)

## 2. Limits of bounded sequences

Fix a nonprincipal ultrafilter \(\mathcal U\) on \(\mathbb N\). "For most \(n\)" means "for all \(n\) in some set belonging to \(\mathcal U\)". \(\lim_{\mathcal U}x_n\) denotes the limit along \(\mathcal U\) of a bounded sequence of complex numbers. Let \(\mathbb R^*\) be the ordered field of all sequences \(r=(r_n)\) of real numbers, where two sequences are identified if they agree for most \(n\). An element \(r\) is *finite* if \(|r_n|\le C\) for most \(n\) with some real \(C\), and then \(\operatorname{st}(r)=\lim_{\mathcal U}r_n\); it is *infinite* if it is not finite; it is *infinitesimal*, \(r\approx0\), if \(\lim_{\mathcal U}r_n=0\). Real numbers are regarded as constant sequences. For \(r,\theta\in\mathbb R^*\) we write \(e(\theta r)\) for the complex number \(\lim_{\mathcal U}e(\theta_nr_n)\). In all constructions below sequences may be changed for \(n\) outside a set of \(\mathcal U\); for example, if \(r\) is finite, we may assume that the sequence \((r_n)\) is bounded.

### 2.1 The space \(\mathcal H\)

Let \(\mathcal B_M^L\) be the set of all sequences \(f=(f_n)\) of measurable functions on \(\mathbb R\) with \(|f_n|\le L\) and \(f_n=0\) outside \([-M,M]\) for all \(n\). Let \(\mathcal B_M=\bigcup_L\mathcal B_M^L\) and \(\mathcal B=\bigcup_M\mathcal B_M\). On \(\mathcal B\) we have the positive semidefinite form
\[
\langle f,g\rangle=\lim_{\mathcal U}\int f_n(x)\overline{g_n(x)}\,dx .
\]
Let \(\mathcal H\) be the Hilbert space obtained from \(\mathcal B\) by dividing out the null space and completing, and let \(\mathcal H_M\) be the closure of \(\mathcal B_M\) in \(\mathcal H\). Bounded functions on \(\mathbb R\) with compact support are regarded as elements of \(\mathcal H\) (constant sequences). This embedding is isometric and extends to an isometric embedding of \(L^2(\mathbb R)\) in \(\mathcal H\).

**Lemma 2.1.** The image of \(\mathcal B_M^L\) in \(\mathcal H\) is closed.

*Proof.* Let \(f^{(k)}\in\mathcal B_M^L\), \(k=1,2,\dots\), converge in \(\mathcal H\) to \(f\). We may assume \(\|f^{(k+1)}-f^{(k)}\|<2^{-k}\). Let \(V_k\) be the set of all \(n\ge k\) with \(\|f^{(i+1)}_n-f^{(i)}_n\|_{L^2}<2^{-i}\) for all \(i<k\). Then \(V_k\in\mathcal U\), \(V_1\supset V_2\supset\dots\), and \(\bigcap_kV_k=\emptyset\). Put \(\tilde f_n=f_n^{(k)}\) if \(n\in V_k\setminus V_{k+1}\), and \(\tilde f_n=0\) if \(n\notin V_1\). If \(n\in V_k\), then \(\tilde f_n=f_n^{(k')}\) with some \(k'\ge k\) such that \(n\in V_{k'}\), so \(\|\tilde f_n-f_n^{(k)}\|_{L^2}\le2^{1-k}\). Hence \(\tilde f\in\mathcal B_M^L\) and \(\|\tilde f-f^{(k)}\|\le2^{1-k}\) for all \(k\), i.e. \(\tilde f=f\) in \(\mathcal H\). \(\square\)

**Operations.** The following maps are defined on \(\mathcal B\) and extend to \(\mathcal H\) by continuity.

* For finite \(r\in\mathbb R^*\): \(\mathsf U_rf=(f_n(\cdot+r_n))\). \(\mathsf U_r\) is unitary.
* For \(\theta\in\mathbb R^*\): \(\mathsf M_\theta f=(e(\theta_nx)f_n(x))\). \(\mathsf M_\theta\) is unitary and maps \(\mathcal H_M\) to \(\mathcal H_M\).
* For a bounded measurable function \(q\) on \(\mathbb R\): \(qf=(qf_n)\), and \(\|qf\|\le\sup|q|\,\|f\|\).
* For a function \(\phi:\mathbb C\to\mathbb C\) with \(\phi(0)=0\) and \(|\phi(z)-\phi(z')|\le|z-z'|\): \(\phi(f)=(\phi(f_n))\), and \(\|\phi(f)-\phi(g)\|\le\|f-g\|\).

Moreover, for \(F,G\in\mathcal B\) the classes of \(FG=(F_nG_n)\) and \(\overline F\) in \(\mathcal H\) depend only on the classes of \(F\) and \(G\), because \(F\) and \(G\) are bounded.

If \(r\approx0\) and \(q\) is a bounded measurable function on \(\mathbb R\), then
\[
(2.1)\qquad \mathsf U_r(qf)=q\,\mathsf U_rf\qquad(f\in\mathcal H).
\]
Indeed, for \(f\in\mathcal B_M^L\) the norm of \((q(\cdot+r_n)-q)f_n(\cdot+r_n)\) is for most \(n\) at most \(L\) times the norm of \(q(\cdot+r_n)-q\) in \(L^2([-M-1,M+1])\), which tends to \(0\) along \(\mathcal U\). In the same way \(\mathsf U_r\varphi=\varphi\) for \(\varphi\in L^2(\mathbb R)\) and \(r\approx0\).

### 2.2 Local inner products

For \(f,g\in\mathcal B\) the functional \(q\mapsto\lim_{\mathcal U}\int f_n\overline{g_n}\,q\,dx\) on \(L^1(\mathbb R)\) is bounded. So there is a bounded function \([f,g]\) with compact support such that \(\int[f,g]\,q=\lim_{\mathcal U}\int f_n\overline{g_n}\,q\) for all \(q\in L^1(\mathbb R)\), and then also for all \(q\in L^\infty(\mathbb R)\). As \(|\int[f,g]\,q|=|\langle qf,g\rangle|\le\sup|q|\,\|f\|\,\|g\|\), we have \(\|[f,g]\|_{L^1}\le\|f\|\,\|g\|\). Hence \([\cdot,\cdot]\) extends to a continuous sesquilinear map \(\mathcal H\times\mathcal H\to L^1(\mathbb R)\), and
\[
(2.2)\qquad \int[f,g]\,q\,dx=\langle qf,g\rangle\qquad(f,g\in\mathcal H,\ q\in L^\infty(\mathbb R)).
\]
In particular \([f,f]\ge0\) and \(\int[f,f]\,dx=\|f\|^2\).

### 2.3 The trilinear form

For \(f,g,h\in\mathcal B\) and \(\psi\in L^\infty(\mathbb R\times E)\) put
\[
\Lambda_\psi(f,g,h)=\lim_{\mathcal U}\iint_{\mathbb R\times E}\psi(x,y)\,f_n(x+\alpha(y))\,g_n(x+y)\,h_n(x)\,dx\,dy,\qquad\Lambda=\Lambda_1 .
\]
So \(\Lambda(f,g,h)=\lim_{\mathcal U}\Lambda_0(f_n,g_n,h_n)\). By (1.1), \(|\Lambda_\psi(f,g,h)|\le\sup|\psi|\,|E|^{1/2}\|f\|\,\|g\|\,\|h\|\). The functions \(f_n(x+\alpha(y))g_n(x+y)h_n(x)\) on \(\mathbb R\times E\) are uniformly bounded and vanish outside a common compact set. So they have a weak-\(*\) limit \(\lambda_{f,g,h}\) in \(L^\infty(\mathbb R\times E)\) along \(\mathcal U\), it has compact support, and
\[
(2.3)\qquad \Lambda_\psi(f,g,h)=\iint_{\mathbb R\times E}\psi\,\lambda_{f,g,h}\,dx\,dy,\qquad\|\lambda_{f,g,h}\|_{L^1(\mathbb R\times E)}\le|E|^{1/2}\|f\|\,\|g\|\,\|h\| .
\]
So \(\Lambda_\psi\) and \(\lambda\) extend to continuous trilinear maps on \(\mathcal H^3\) with values in \(\mathbb C\) and \(L^1(\mathbb R\times E)\), and (2.3) remains true for \(f,g,h\in\mathcal H\).

**Lemma 2.2.** Let \(r\approx0\). Then \(\Lambda_\psi(\mathsf U_rf,\mathsf U_rg,\mathsf U_rh)=\Lambda_\psi(f,g,h)\) for all \(f,g,h\in\mathcal H\) and all \(\psi\in L^\infty(\mathbb R\times E)\).

*Proof.* By continuity we may assume \(f,g,h\in\mathcal B\). The substitution \(x\mapsto x-r_n\) replaces \(\psi(x,y)\) by \(\psi(x-r_n,y)\), and \(\psi(x-r_n,y)-\psi(x,y)\) tends to \(0\) along \(\mathcal U\) in \(L^1\) of every bounded subset of \(\mathbb R\times E\). \(\square\)

**Lemma 2.3 (independence of pairs).** Let \(F_n,G_n\), \(n=1,2,\dots\), be measurable functions on \(\mathbb R\) with \(|F_n|,|G_n|\le L\) that vanish outside \([-M,M]\), and let \(F,G\) be their weak-\(*\) limits in \(L^\infty(\mathbb R)\) along \(\mathcal U\). Let \(\psi\in L^\infty(\mathbb R\times E)\). Then
\[
\begin{aligned}
(a)\quad&\lim_{\mathcal U}\iint_{\mathbb R\times E}\psi(x,y)F_n(x+\alpha(y))G_n(x+y)\,dx\,dy=\iint_{\mathbb R\times E}\psi(x,y)F(x+\alpha(y))G(x+y)\,dx\,dy;\\
(b)\quad&\lim_{\mathcal U}\iint_{\mathbb R\times E}\psi(x,y)F_n(x+y)G_n(x)\,dx\,dy=\iint_{\mathbb R\times E}\psi(x,y)F(x+y)G(x)\,dx\,dy;\\
(c)\quad&\lim_{\mathcal U}\iint_{\mathbb R\times E}\psi(x,y)F_n(x+\alpha(y))G_n(x)\,dx\,dy=\iint_{\mathbb R\times E}\psi(x,y)F(x+\alpha(y))G(x)\,dx\,dy .
\end{aligned}
\]

*Proof.* (a) We substitute \((u,v)=(x+\alpha(y),x+y)\). By the remarks before (1.3) the integral on the left is \(\iint k(u,v)F_n(u)G_n(v)\,du\,dv\) with a bounded measurable function \(k\) that does not depend on \(n\), and the integral on the right is \(\iint kF(u)G(v)\,du\,dv\). We approximate \(k\) in \(L^1([-M,M]^2)\) by finite sums of products \(p(u)q(v)\) of bounded functions. This changes the integrals by at most \(L^2\) times the \(L^1\)-error, and for products the assertion is clear. (b) is proved in the same way with \((u,v)=(x+y,x)\).

(c) We may replace \(\psi\) by \(0\) for \(|x|>M\) and then approximate it in \(L^1\) by finite sums of products \(p(x)q(y)\) of bounded functions. So let \(\psi(x,y)=p(x)q(y)\). For \(H\in L^2(\mathbb R)\) put \((\mathsf SH)(x)=\int_Eq(y)H(x+\alpha(y))\,dy\). Then \(\widehat{\mathsf SH}(\xi)=\mu(\xi)\widehat H(\xi)\) with \(\mu(\xi)=\int_Eq(y)e(\xi\alpha(y))\,dy\), and \(\mu(\xi)\to0\) as \(|\xi|\to\infty\) by (R). For \(R>0\)
\[
\|\mathsf SF_n-\mathsf SF\|^2\le\sup_{|\xi|\ge R}|\mu(\xi)|^2\,\|F_n-F\|^2+\sup|\mu|^2\int_{|\xi|\le R}|\widehat{F_n}(\xi)-\widehat F(\xi)|^2\,d\xi .
\]
The functions \(\widehat{F_n}\) are uniformly bounded and uniformly Lipschitz continuous, because all \(F_n\) vanish outside \([-M,M]\); and \(\widehat{F_n}(\xi)\to\widehat F(\xi)\) along \(\mathcal U\) for each \(\xi\). So the convergence along \(\mathcal U\) is uniform on \([-R,R]\), and the last integral tends to \(0\) along \(\mathcal U\). As \(\|F_n-F\|\) is bounded, \(\mathsf SF_n\to\mathsf SF\) in \(L^2(\mathbb R)\) along \(\mathcal U\). Since \(pG_n\to pG\) weakly in \(L^2(\mathbb R)\) along \(\mathcal U\), the integrals \(\int pG_n\,\mathsf SF_n\) converge to \(\int pG\,\mathsf SF\). \(\square\)

In this section the assumption (R) is used only for (c). Without it (c) can fail, for example if \(\alpha\) is constant on \(E\).

## 3. Almost periodicity at an infinitesimal scale

In this section \(s=(s_n)\) is a positive infinitesimal: \(s_n>0\) and \(\lim_{\mathcal U}s_n=0\). Let \(I_s\) be the set of all \(r\in\mathbb R^*\) with \(|r|\le Cs\) for some real \(C\).

### 3.1 The projections \(P_{s,\theta}\)

Let \(D(u)=\frac{\sin2\pi u}{2\pi u}\), \(D(0)=1\); so \(|D(u)|\le\min(1,\frac1{2\pi|u|})\). For \(\theta\in\mathbb R^*\), real \(C>0\) and \(f\in\mathcal B\) let
\[
A_C^\theta f=\Big(\frac1{2C}\int_{-C}^{C}e(-\theta_ncs_n)\,f_n(x+cs_n)\,dc\Big)_n .
\]
The \(n\)-th component is obtained from \(f_n\) by the Fourier multiplier \(D(Cs_n(\xi-\theta_n))\). So \(A_C^\theta\) extends to a self-adjoint contraction of \(\mathcal H\).

**Lemma 3.1.**

(a) For \(f\in\mathcal H\) the limit \(P_{s,\theta}f=\lim_{C\to\infty}A_C^\theta f\) exists in \(\mathcal H\). \(P_{s,\theta}\) is an orthogonal projection, and for \(f\in\mathcal B\)
\[
(3.1)\qquad \|P_{s,\theta}f\|^2=\lim_{\kappa\to0}\lim_{\mathcal U}\int_{|\xi-\theta_n|\le\kappa/s_n}|\widehat{f_n}(\xi)|^2\,d\xi .
\]

(b) \(f\in\mathcal H\) belongs to the range \(\mathcal H_{s,\theta}\) of \(P_{s,\theta}\) if and only if \(\mathsf U_rf=e(\theta r)f\) for all \(r\in I_s\). Moreover, if \(F\in\mathcal B\cap\mathcal H_{s,\theta}\), then for every real \(C\)
\[
(3.2)\qquad \lim_{\mathcal U}\ \sup_{|r|\le Cs_n}\|F_n(\cdot+r)-e(\theta_nr)F_n\|_{L^2(\mathbb R)}=0 .
\]

(c) \(P_{s,\theta}\) commutes with the multiplication by any \(q\in L^\infty(\mathbb R)\), and it maps \(\mathcal B_M^L\) into itself (as a subset of \(\mathcal H\)).

(d) If \((\theta-\theta')s\approx0\), then \(\mathcal H_{s,\theta}=\mathcal H_{s,\theta'}\). Otherwise \([f,f']=0\) for all \(f\in\mathcal H_{s,\theta}\), \(f'\in\mathcal H_{s,\theta'}\); in particular the two spaces are orthogonal.

(e) If \(F\in\mathcal B\cap\mathcal H_{s,\theta}\) and \(F'\in\mathcal B\cap\mathcal H_{s,\theta'}\), then \(FF'\in\mathcal H_{s,\theta+\theta'}\) and \(\overline F\in\mathcal H_{s,-\theta}\).

*Proof.* (a) Let \(f\in\mathcal B\). Let \(\mu_n\) be the image of the measure \(|\widehat{f_n}(\xi)|^2d\xi\) under \(\xi\mapsto s_n(\xi-\theta_n)\), regarded as a measure on the compact space \([-\infty,\infty]\), and let \(\mu\) be the weak limit of \(\mu_n\) along \(\mathcal U\). The functions \(u\mapsto D(Cu)\), \(C>0\), are continuous on \([-\infty,\infty]\) with value \(0\) at \(\pm\infty\). So
\[
\|A_C^\theta f-A_{C'}^\theta f\|^2=\int|D(Cu)-D(C'u)|^2\,d\mu(u).
\]
As \(D(Cu)\to1_{\{0\}}(u)\) boundedly for \(C\to\infty\), this tends to \(0\) as \(C,C'\to\infty\). So the limit exists for \(f\in\mathcal B\), and for all \(f\in\mathcal H\), since the \(A_C^\theta\) are contractions. \(P_{s,\theta}\) is a self-adjoint contraction, and \(\|P_{s,\theta}f\|^2=\lim_C\int D(Cu)^2d\mu=\mu(\{0\})\) for \(f\in\mathcal B\). This is (3.1), because \(\mu(\{0\})\le\mu((-\kappa,\kappa))\le\lim_{\mathcal U}\mu_n([-\kappa,\kappa])\le\mu([-\kappa,\kappa])\). Finally \(\|A_{C'}^\theta A_C^\theta f-A_C^\theta f\|^2=\int|D(C'u)-1|^2D(Cu)^2d\mu\to|D(0)-1|^2\mu(\{0\})=0\) as \(C\to\infty\). So \(A_{C'}^\theta P_{s,\theta}f=P_{s,\theta}f\) for all \(C'>0\), and \(P_{s,\theta}^2=P_{s,\theta}\).

(b) Let \(|r|\le C_1s\) with a real \(C_1\), and let \(f\in\mathcal B\). The substitution \(c\mapsto c-r_n/s_n\) in the integral shows \(\|\mathsf U_rA_C^\theta f-e(\theta r)A_C^\theta f\|\le\frac{C_1}{C}\|f\|\). For \(C\to\infty\) we get \(\mathsf U_rP_{s,\theta}f=e(\theta r)P_{s,\theta}f\), first for \(f\in\mathcal B\), then for all \(f\in\mathcal H\). Conversely, let \(\mathsf U_rf=e(\theta r)f\) for all \(r\in I_s\), and let \(f^{(k)}\in\mathcal B\), \(\|f-f^{(k)}\|\le\varepsilon_k\), \(0<\varepsilon_k\to0\). Then \(\|\mathsf U_rf^{(k)}-e(\theta r)f^{(k)}\|\le2\varepsilon_k\) for all \(r\in I_s\). Hence for every real \(C>0\)
\[
\sup_{|r|\le Cs_n}\|f^{(k)}_n(\cdot+r)-e(\theta_nr)f^{(k)}_n\|_{L^2}\le3\varepsilon_k\qquad\text{for most }n;
\]
otherwise we could choose for most \(n\) a number \(r_n\), \(|r_n|\le Cs_n\), violating the inequality, and \(r=(r_n)\in I_s\) would give a contradiction. Averaging over \(r=cs_n\), \(|c|\le C\), we get \(\|A_C^\theta f^{(k)}-f^{(k)}\|\le3\varepsilon_k\) and \(\|A_C^\theta f-f\|\le5\varepsilon_k\). Let \(k\to\infty\) and then \(C\to\infty\): \(P_{s,\theta}f=f\). If \(F\in\mathcal B\cap\mathcal H_{s,\theta}\), the same argument with \(f^{(k)}=F\) and arbitrary \(\varepsilon_k>0\) gives (3.2).

(c) For \(f\in\mathcal B_M^L\) the \(n\)-th component of \(A_C^\theta(qf)-qA_C^\theta f\) has for most \(n\) an \(L^2\)-norm of at most \(L\sup_{|c|\le C}\|q(\cdot+cs_n)-q\|_{L^2([-M-1,M+1])}\), which tends to \(0\) along \(\mathcal U\). So \(A_C^\theta\) commutes with \(q\) on \(\mathcal H\), and so does \(P_{s,\theta}\). With \(q=1_{[-M,M]}\) we see that \(A_C^\theta f=1_{[-M,M]}A_C^\theta f\) in \(\mathcal H\) for \(f\in\mathcal B_M^L\), and the right side is in \(\mathcal B_M^L\). By Lemma 2.1, \(P_{s,\theta}f\in\mathcal B_M^L\).

(d) If \((\theta-\theta')s\approx0\), then \(e(\theta r)=e(\theta'r)\) for all \(r\in I_s\), and the first assertion follows from (b). Otherwise \(|(\theta_n-\theta_n')s_n|\ge\kappa\) for most \(n\) with some real \(\kappa>0\). Then \(r=\frac1{2(\theta-\theta')}\) is in \(I_s\) and \(e(\theta r)=-e(\theta'r)\). So \(\langle f,f'\rangle=\langle\mathsf U_rf,\mathsf U_rf'\rangle=-\langle f,f'\rangle\), i.e. \(\langle f,f'\rangle=0\). By (c) we may replace \(f\) by \(qf\), \(q\in L^\infty(\mathbb R)\), and (2.2) gives \([f,f']=0\).

(e) follows from (b), since \(\mathsf U_r(FF')=(\mathsf U_rF)(\mathsf U_rF')\) and \(F,F'\) are bounded. \(\square\)

### 3.2 The space \(\mathcal K_s\)

By (d) the space \(\mathcal H_{s,\theta}\) and the projection \(P_{s,\theta}\) depend only on the class of \(\theta\) in the abelian group
\[
\Xi_s=\mathbb R^*/\{\theta\in\mathbb R^*:\theta s\approx0\}.
\]
**This group is torsion free**: if \(k\theta s\approx0\) with an integer \(k\ne0\), then \(\theta s\approx0\). We write \(\mathcal H_{s,\xi}\), \(P_{s,\xi}\) for \(\xi\in\Xi_s\). Let \(\mathcal K_s\) be the closed linear span of all \(\mathcal H_{s,\xi}\), \(\xi\in\Xi_s\). It is the orthogonal sum of the \(\mathcal H_{s,\xi}\), and \(P_s=\sum_\xi P_{s,\xi}\) is the orthogonal projection onto \(\mathcal K_s\). By Lemma 3.1(c), \(P_s\) commutes with the multiplication by bounded functions. In particular \(P_s\) and all \(P_{s,\xi}\) map \(\mathcal H_M\) to \(\mathcal H_M\). If \(s'\) is another positive infinitesimal and \(s'\le Cs\) with a real \(C\), then \(I_{s'}\subset I_s\), so by Lemma 3.1(b)
\[
(3.3)\qquad \mathcal H_{s,\theta}\subset\mathcal H_{s',\theta}\ \text{ for all }\theta\in\mathbb R^*,\qquad\mathcal K_s\subset\mathcal K_{s'}\qquad(s'\le Cs).
\]

**Lemma 3.2.** \(P_s\) maps \(\mathcal B_M^L\) into itself (as a subset of \(\mathcal H\)). Consequently \(\mathcal B_M\cap\mathcal K_s\) is dense in \(\mathcal H_M\cap\mathcal K_s\), and \(\mathcal B_M\cap\mathcal K_s^\perp\) is dense in \(\mathcal H_M\cap\mathcal K_s^\perp\).

*Proof.* Let \(\mathcal A\) be the set of all finite sums of elements of \(\mathcal B\cap\mathcal H_{s,\xi}\), \(\xi\in\Xi_s\). By Lemma 3.1(e), \(\mathcal A\) is an algebra, closed under conjugation. By Lemma 3.1(c) and the density of \(\mathcal B\) in \(\mathcal H\), \(\mathcal B\cap\mathcal H_{s,\xi}\) is dense in \(\mathcal H_{s,\xi}\); so \(\mathcal A\) is dense in \(\mathcal K_s\). Let \(\phi_L:\mathbb C\to\mathbb C\) be the radial retraction onto the disc \(\{|z|\le L\}\): \(\phi_L(z)=z\) for \(|z|\le L\) and \(\phi_L(z)=Lz/|z|\) for \(|z|>L\). It satisfies \(|\phi_L(z)-\phi_L(z')|\le|z-z'|\).

We claim that \(\phi_L(\mathcal K_s)\subset\mathcal K_s\). As \(\phi_L\) is continuous on \(\mathcal H\), it is enough to prove \(\phi_L(G)\in\mathcal K_s\) for \(G\in\mathcal A\). Let \(|G_n|\le L_1\), and \(G_n=0\) outside \([-M_1,M_1]\). By Weierstrass' theorem there is for every \(\varepsilon>0\) a polynomial \(p(z,\bar z)\) without constant term with \(|p-\phi_L|\le\varepsilon\) on \(\{|z|\le L_1\}\). Then \(p(G)\in\mathcal A\) and \(\|p(G)-\phi_L(G)\|\le\varepsilon(2M_1)^{1/2}\). This proves the claim.

Let \(f\in\mathcal B_M^L\). Then \(\phi_L(f)=f\), so \(\|f-\phi_L(P_sf)\|\le\|f-P_sf\|\), and \(\phi_L(P_sf)\in\mathcal K_s\). Since \(P_sf\) is the unique point of \(\mathcal K_s\) nearest to \(f\), \(\phi_L(P_sf)=P_sf\). Now \(P_sf\in\mathcal H_M\); choose \(G^{(k)}\in\mathcal B_M\) with \(G^{(k)}\to P_sf\). Then \(\phi_L(G^{(k)})\in\mathcal B_M^L\) converges to \(\phi_L(P_sf)=P_sf\). By Lemma 2.1, \(P_sf\in\mathcal B_M^L\). The last assertion follows, since \(\mathcal B_M\) is dense in \(\mathcal H_M\) and is mapped into itself by \(P_s\) and \(1-P_s\). \(\square\)

### 3.3 Weak mixing on the complement

**Lemma 3.3.** For \(f\in\mathcal B\) and real \(\kappa>0\) let \(\omega_n(\kappa)=\sup_{\theta\in\mathbb R}\int_{|\xi-\theta|\le\kappa/s_n}|\widehat{f_n}(\xi)|^2d\xi\). Then
\[
(3.4)\qquad \lim_{\kappa\to0}\lim_{\mathcal U}\omega_n(\kappa)=\max_{\xi\in\Xi_s}\|P_{s,\xi}f\|^2 .
\]
If \(f\in\mathcal B\cap\mathcal K_s^\perp\), then for every \(\varepsilon>0\) there is a real \(C\) such that for most \(n\) and all \(v\in L^2(\mathbb R)\)
\[
(3.5)\qquad \frac1{2C}\int_{-C}^{C}\Big|\int f_n(x+cs_n)\overline{v(x)}\,dx\Big|^2dc\le\varepsilon\|v\|^2 .
\]

*Proof.* Let \(\omega\) be the left side of (3.4), the limit of a monotone function of \(\kappa\). By (3.1), \(\|P_{s,\theta}f\|^2\le\omega\) for all \(\theta\). For \(j=1,2,\dots\) we have \(\lim_{\mathcal U}\omega_n(1/j)\ge\omega\). So there are sets \(V_1\supset V_2\supset\dots\) in \(\mathcal U\) with empty intersection such that \(\omega_n(1/j)>\omega-1/j\) for \(n\in V_j\). For \(n\in V_j\setminus V_{j+1}\) choose \(\theta_n\in\mathbb R\) with \(\int_{|\xi-\theta_n|\le1/(js_n)}|\widehat{f_n}|^2>\omega-1/j\). Then for every \(i\) and every \(n\in V_i\) we have \(\int_{|\xi-\theta_n|\le1/(is_n)}|\widehat{f_n}|^2>\omega-1/i\). By (3.1), \(\|P_{s,\theta}f\|^2\ge\omega\) for \(\theta=(\theta_n)\). This proves (3.4).

Let \(f\) be orthogonal to \(\mathcal K_s\). Then both sides of (3.4) are \(0\). With \(\Phi(\xi)=\widehat{f_n}(\xi)\overline{\widehat v(\xi)}\) the left side of (3.5) is
\[
\iint\Phi(\xi)\overline{\Phi(\xi')}\,D(Cs_n(\xi-\xi'))\,d\xi\,d\xi'\le\iint|\widehat{f_n}(\xi')|^2|\widehat v(\xi)|^2|D(Cs_n(\xi-\xi'))|\,d\xi\,d\xi'\le\|v\|^2\Big(\omega_n(\kappa)+\frac{\|f_n\|^2}{2\pi C\kappa}\Big)
\]
for each \(\kappa>0\); here we used \(2|\widehat{f_n}(\xi)\widehat v(\xi)\widehat{f_n}(\xi')\widehat v(\xi')|\le|\widehat{f_n}(\xi')\widehat v(\xi)|^2+|\widehat{f_n}(\xi)\widehat v(\xi')|^2\). First choose \(\kappa\) such that \(\lim_{\mathcal U}\omega_n(\kappa)<\varepsilon/2\), and then \(C\). \(\square\)

By Cauchy–Schwarz, (3.5) implies: for most \(n\), and for all families \(v_{c'}\in L^2(\mathbb R)\), \(|c'|\le C\), depending measurably on \(c'\),
\[
(3.6)\qquad \frac1{4C^2}\int_{-C}^{C}\int_{-C}^{C}\Big|\int f_n(x+cs_n)\overline{v_{c'}(x)}\,dx\Big|\,dc\,dc'\le\varepsilon^{1/2}\sup_{c'}\|v_{c'}\| .
\]

### 3.4 Characteristic subspaces

**Lemma 3.4.** Let \(s\) be a positive infinitesimal and \(f,g,h\in\mathcal H\).

(i) If \(h\in\mathcal K_s\), then \(\Lambda(f,g,h)=\Lambda(P_sf,P_sg,h)\).

(ii) If \(g\in\mathcal K_s\), then \(\Lambda(f,g,h)=\Lambda(P_sf,g,P_sh)\).

(iii) If \(f\in\mathcal K_s\) and \(t=s^{1/2}\), then \(\Lambda(f,g,h)=\Lambda(P_tf,P_tg,P_th)\).

*Proof.* \(\Lambda\) is trilinear and continuous, \(\mathcal B\cap\mathcal H_{s,\theta}\) is dense in \(\mathcal H_{s,\theta}\), and \(\mathcal B\cap\mathcal K_s^\perp\) is dense in \(\mathcal K_s^\perp\) (Lemmas 3.1(c) and 3.2). This is used below without further comment. We write \(f_{n,c}=f_n(\cdot+cs_n)\), \(g_{n,c}=g_n(\cdot+cs_n)\), \(h_{n,c}=h_n(\cdot+cs_n)\), and \(\langle\cdot,\cdot\rangle\) also for the inner product of \(L^2(\mathbb R)\).

(i) It is enough to show \(\Lambda(f,g,h)=0\) if \(h\in\mathcal B\cap\mathcal H_{s,\theta}\), \(f,g\in\mathcal B\), and \(f\) or \(g\) is orthogonal to \(\mathcal K_s\). Let \(C>0\). We translate \(x\) by \(cs_n\) in \(\Lambda_0(f_n,g_n,h_n)\), use (3.2) for \(h\), and average over \(|c|\le C\). This gives
\[
\Lambda(f,g,h)=\lim_{\mathcal U}\iint_{\mathbb R\times E}h_n(x)\,K_n(x+\alpha(y),x+y)\,dx\,dy,\qquad K_n(u,v)=\frac1{2C}\int_{-C}^{C}e(\theta_ncs_n)f_{n,c}(u)g_{n,c}(v)\,dc .
\]
By Cauchy–Schwarz and (1.3), \(|\Lambda(f,g,h)|^2\le|E|\,\|h\|^2\lim_{\mathcal U}\iint_{\mathbb R^2}|K_n(u,v)|^2\,du\,dv\), and
\[
\iint_{\mathbb R^2}|K_n|^2\,du\,dv=\frac1{4C^2}\iint_{[-C,C]^2}e(\theta_n(c-c')s_n)\,\langle f_{n,c},f_{n,c'}\rangle\,\langle g_{n,c},g_{n,c'}\rangle\,dc\,dc' .
\]
If \(f\) is orthogonal to \(\mathcal K_s\), let \(\varepsilon>0\) and choose \(C\) as in Lemma 3.3. By (3.6) the right side is at most \(\varepsilon^{1/2}\|f_n\|\,\|g_n\|^2\) for most \(n\). As \(\varepsilon\) is arbitrary, \(\Lambda(f,g,h)=0\). If \(g\) is orthogonal to \(\mathcal K_s\), exchange the roles of \(f\) and \(g\).

(ii) It is enough to show \(\Lambda(f,g,h)=0\) if \(g\in\mathcal B\cap\mathcal H_{s,\theta}\), \(f,h\in\mathcal B\), and \(f\) or \(h\) is orthogonal to \(\mathcal K_s\). As before,
\[
\Lambda(f,g,h)=\lim_{\mathcal U}\iint_{\mathbb R\times E}g_n(x+y)\,K_n(x,y)\,dx\,dy,\qquad K_n(x,y)=\frac1{2C}\int_{-C}^{C}e(\theta_ncs_n)f_{n,c}(x+\alpha(y))h_{n,c}(x)\,dc,
\]
and \(|\Lambda(f,g,h)|^2\le|E|\,\|g\|^2\lim_{\mathcal U}\iint_{\mathbb R\times E}|K_n|^2\,dx\,dy\). Put \(\Phi_{c,c'}=f_{n,c}\overline{f_{n,c'}}\), \(\Psi_{c,c'}=h_{n,c}\overline{h_{n,c'}}\) and \(\nu(\xi)=\int_Ee(\xi\alpha(y))\,dy\). Then
\[
\iint_{\mathbb R\times E}|K_n|^2\,dx\,dy=\frac1{4C^2}\iint_{[-C,C]^2}e(\theta_n(c-c')s_n)\Big[\int\widehat{\Phi_{c,c'}}(\xi)\,\widehat{\Psi_{c,c'}}(-\xi)\,\nu(\xi)\,d\xi\Big]dc\,dc' .
\]
By (R), \(\nu(\xi)\to0\) as \(|\xi|\to\infty\). For \(R>0\) the inner integral is in absolute value at most
\[
\sup_{|\xi|\ge R}|\nu(\xi)|\,\|\Phi_{c,c'}\|\,\|\Psi_{c,c'}\|+|E|\int_{|\xi|\le R}|\widehat{\Phi_{c,c'}}(\xi)|\,|\widehat{\Psi_{c,c'}}(-\xi)|\,d\xi .
\]
**Because \(f\) and \(h\) are bounded**, the norms \(\|\Phi_{c,c'}\|\), \(\|\Psi_{c,c'}\|\) are at most a constant \(C_1\) that depends only on \(f\) and \(h\). Let \(f\) be orthogonal to \(\mathcal K_s\). We have \(|\widehat{\Psi_{c,c'}}|\le\|h_n\|^2\) and \(|\widehat{\Phi_{c,c'}}(\xi)|=|\langle f_{n,c},e(\xi\,\cdot)f_{n,c'}\rangle|\). Given \(\varepsilon>0\), choose \(C\) as in Lemma 3.3. By (3.6), applied for each \(\xi\) with \(v_{c'}=e(\xi\,\cdot)f_{n,c'}\),
\[
\iint_{\mathbb R\times E}|K_n|^2\,dx\,dy\le C_1^2\sup_{|\xi|\ge R}|\nu(\xi)|+2R\,|E|\,\|h_n\|^2\,\varepsilon^{1/2}\|f_n\|\qquad\text{for most }n .
\]
Choose first \(R\), then \(\varepsilon\), then \(C\). It follows that \(\Lambda(f,g,h)=0\). If \(h\) is orthogonal to \(\mathcal K_s\), exchange the roles of \(f\) and \(h\).

(iii) It is enough to show \(\Lambda(f,g,h)=\Lambda(f,P_tg,h)\) for \(f\in\mathcal K_s\); then (ii), applied with \(t\) instead of \(s\) to \(P_tg\in\mathcal K_t\), gives the assertion. So let \(f\in\mathcal B\cap\mathcal H_{s,\theta}\), \(g\in\mathcal B\cap\mathcal K_t^\perp\), \(h\in\mathcal B\); we show \(\Lambda(f,g,h)=0\). Let \(C>0\) and \(|c|\le C\). The substitution \(y\mapsto y+ct_n\) gives
\[
\Lambda_0(f_n,g_n,h_n)=\iint f_n(x+\alpha(y+ct_n))\,g_n(x+y+ct_n)\,h_n(x)\,1_E(y+ct_n)\,dx\,dy .
\]
We may insert the factor \(1_E(y)\): by (1.1) the error is at most \(\|1_E(1-1_E(\cdot-ct_n))\|_{L^2}\|f_n\|\,\|g_n\|\,\|h_n\|\), which tends to \(0\) along \(\mathcal U\), uniformly for \(|c|\le C\). If \(y\) and \(y+ct_n\) are in \(E\), then \(r_n(y,c)=\alpha(y+ct_n)-\alpha(y)\) satisfies, by (1.2),
\[
|r_n(y,c)|\le C_0C^2t_n^2=C_0C^2s_n .
\]
**This is the point where \(\alpha'=0\) on \(E\) is used in an essential way.** By (3.2) for \(f\) we may replace \(f_n(x+\alpha(y)+r_n(y,c))\) by \(e(\theta_nr_n(y,c))f_n(x+\alpha(y))\): the error is at most \(|E|\sup|g_n|\,\|h_n\|\) times the supremum in (3.2), with \(C_0C^2\) instead of \(C\), and it tends to \(0\) along \(\mathcal U\), uniformly for \(|c|\le C\). Averaging over \(c\) we obtain
\[
\Lambda(f,g,h)=\lim_{\mathcal U}\iint_{\mathbb R\times E}f_n(x+\alpha(y))\,h_n(x)\,K_n(x,y)\,dx\,dy,\qquad K_n(x,y)=\frac1{2C}\int_{-C}^{C}b_n(y,c)\,g_n(x+y+ct_n)\,dc,
\]
with \(b_n(y,c)=e(\theta_nr_n(y,c))1_E(y+ct_n)\) for \(y\in E\), so \(|b_n|\le1\). As \(f\) is bounded, Cauchy–Schwarz gives \(|\Lambda(f,g,h)|^2\le\sup|f_n|^2\,|E|\,\|h\|^2\lim_{\mathcal U}\iint_{\mathbb R\times E}|K_n|^2\,dx\,dy\). For each \(y\in E\)
\[
\int_{\mathbb R}|K_n(x,y)|^2\,dx\le\frac1{4C^2}\iint_{[-C,C]^2}\Big|\int g_n(x+ct_n)\overline{g_n(x+c't_n)}\,dx\Big|\,dc\,dc' .
\]
Given \(\varepsilon>0\), choose \(C\) as in Lemma 3.3 for \(g\) and the infinitesimal \(t\). By (3.6) the right side is at most \(\varepsilon^{1/2}\|g_n\|\) for most \(n\). Hence \(\Lambda(f,g,h)=0\). \(\square\)

## 4. Extremizers

### 4.1 Standard functions with arbitrary modulations

Let \(\mathcal K_{\mathrm{st}}\) be the closed linear span in \(\mathcal H\) of all elements \(\mathsf M_\theta\varphi\), \(\theta\in\mathbb R^*\), \(\varphi\in L^2(\mathbb R)\). If \(r\approx0\), then \(\mathsf U_r\varphi=\varphi\) and \(\mathsf U_r\mathsf M_\theta\varphi=e(\theta r)\mathsf M_\theta\varphi\). So Lemma 3.1(b) gives
\[
(4.1)\qquad \mathcal K_{\mathrm{st}}\subset\mathcal K_s\qquad\text{for every positive infinitesimal }s .
\]
If \(\theta-\theta'\) is finite, then \(\mathsf M_\theta L^2(\mathbb R)=\mathsf M_{\theta'}L^2(\mathbb R)\), since \(e((\theta_n-\theta'_n)x)\varphi(x)\to e(\operatorname{st}(\theta-\theta')x)\varphi(x)\) in \(L^2(\mathbb R)\) along \(\mathcal U\). If \(\theta-\theta'\) is infinite, then \(\mathsf M_\theta L^2(\mathbb R)\) and \(\mathsf M_{\theta'}L^2(\mathbb R)\) are orthogonal by the Riemann–Lebesgue lemma. So \(\mathcal K_{\mathrm{st}}\) is the orthogonal sum of the closed spaces \(\mathsf M_\theta L^2(\mathbb R)\), where \(\theta\) runs through representatives of the classes of \(\mathbb R^*\) modulo the finite elements. \(\mathcal K_{\mathrm{st}}\) is invariant under multiplication by functions in \(L^\infty(\mathbb R)\); so the orthogonal projection onto \(\mathcal K_{\mathrm{st}}\) commutes with these multiplications and maps \(\mathcal H_M\) to \(\mathcal H_M\).

**Lemma 4.1.**

(a) If \(\theta\in\mathbb R^*\) is infinite and one of the three elements \(f,g,h\in\mathcal H\) is in \(\mathsf M_\theta L^2(\mathbb R)\), then \(\Lambda(f,g,h)=0\).

(b) If \(\varphi\in L^2(\mathbb R)\), and \(g\in\mathcal H\) is orthogonal to \(L^2(\mathbb R)\), then \(\Lambda(\varphi,g,h)=0\) for all \(h\in\mathcal H\).

*Proof.* (a) If \(f,g,h\in L^2(\mathbb R)\) and one of \(\widehat f,\widehat g,\widehat h\) is integrable, then Fourier inversion and Parseval's formula give
\[
(4.2)\qquad \Lambda_0(f,g,h)=\iint\widehat f(\xi)\,\widehat g(\eta)\,\widehat h(-\xi-\eta)\,m(\xi,\eta)\,d\xi\,d\eta,\qquad m(\xi,\eta)=\int_Ee(\xi\alpha(y)+\eta y)\,dy .
\]
If for instance \(\widehat f\) is integrable, the integral converges absolutely and is at most \(\|\widehat f\|_1\|g\|\,\|h\|\sup|m|\), where the supremum is taken over the support of the integrand; the other two cases are similar. By continuity we may assume that the distinguished element is \(\mathsf M_\theta\varphi\) with \(\widehat\varphi\in C_c(\mathbb R)\), \(\widehat\varphi(\xi)=0\) for \(|\xi|>R_0\), and that the other two are in \(\mathcal B\). (Approximating \(\varphi\) in \(L^2(\mathbb R)\) by bounded functions with compact support and using (1.1), one sees that \(\Lambda\) is still the limit along \(\mathcal U\) of the values of \(\Lambda_0\), with \(e(\theta_nx)\varphi(x)\) as the distinguished function.) The Fourier transform of \(e(\theta_nx)\varphi(x)\) vanishes outside \([\theta_n-R_0,\theta_n+R_0]\). So on the support of the integrand in (4.2) one of the numbers \(|\xi-\theta_n|\), \(|\eta-\theta_n|\), \(|\xi+\eta+\theta_n|\) is at most \(R_0\), hence \(|\xi|+|\eta|\ge|\theta_n|-R_0\). By (R) with \(\psi=1\) the supremum of \(|m|\) over this set tends to \(0\) along \(\mathcal U\).

(b) By continuity we may assume that \(\varphi\) is bounded with compact support and that \(h\in\mathcal B\). Let \(g^{(k)}\in\mathcal B\), \(g^{(k)}\to g\) in \(\mathcal H\), and let \(u^{(k)}\) be the weak limit of \(g^{(k)}_n\) in \(L^2(\mathbb R)\) along \(\mathcal U\). This is the orthogonal projection of \(g^{(k)}\) to \(L^2(\mathbb R)\), it is a bounded function with compact support, and \(u^{(k)}\to0\) in \(L^2(\mathbb R)\), since the projection of \(g\) is \(0\). So \(g^{(k)}-u^{(k)}\to g\), and we may assume that \(g\in\mathcal B\) and \(g_n\to0\) weakly along \(\mathcal U\). Then
\[
\Lambda_0(\varphi,g_n,h_n)=\int h_n(x)\Big[\int k(x,v)g_n(v)\,dv\Big]dx,\qquad k(x,v)=\varphi(x+\alpha(v-x))1_E(v-x) .
\]
Only values of \((x,v)\) in a fixed compact set are relevant, and \(k\) is bounded. So \(k\), restricted to this set, defines a Hilbert–Schmidt operator, the functions \(\int k(\cdot,v)g_n(v)\,dv\) tend to \(0\) in \(L^2\) along \(\mathcal U\), and \(\Lambda(\varphi,g,h)=0\). \(\square\)

### 4.2 Truncation

**Lemma 4.2.** Let \((f_n),(g_n),(h_n)\) be bounded sequences in \(L^2(\mathbb R)\) whose members vanish outside \([-M,M]\). For \(L\ge1\) let \(f^L=(f_n1_{\{|f_n|\le L\}})_n\in\mathcal B_M\). Then \(f^\flat=\lim_{L\to\infty}f^L\) exists in \(\mathcal H_M\), and \(\|f^\flat\|\le\lim_{\mathcal U}\|f_n\|\). With \(g^\flat,h^\flat\) defined in the same way,
\[
(4.3)\qquad \lim_{\mathcal U}\Lambda_0(f_n,g_n,h_n)=\Lambda(f^\flat,g^\flat,h^\flat) .
\]
If \(\varphi\) is a bounded function with compact support and \(\theta\in\mathbb R^*\), then
\[
(4.4)\qquad \langle f^\flat,\mathsf M_\theta\varphi\rangle=\lim_{\mathcal U}\int f_n(x)\,e(-\theta_nx)\,\overline{\varphi(x)}\,dx .
\]

*Proof.* We may assume that all norms are at most \(1\). For \(L<L'\) the functions \(f_n1_{\{|f_n|\le L\}}\) and \(f_n1_{\{L<|f_n|\le L'\}}\) have disjoint supports, so \(\|f^{L'}-f^L\|^2=\|f^{L'}\|^2-\|f^L\|^2\). Since \(\|f^L\|\) is monotone in \(L\) and bounded, \((f^L)\) is a Cauchy family. We have \(\|f_n1_{\{|f_n|>L\}}\|_{L^1}\le1/L\). This gives (4.4).

Let \(f,g,h\) be functions in the unit ball of \(L^2(\mathbb R)\) that vanish outside \([-M,M]\). With \(v=x+y\), Cauchy–Schwarz in \(y\) and (1.3),
\[
(4.5)\qquad |\Lambda_0(f,g,h)|\le\int|g(v)|\int_E|f(v-y+\alpha(y))|\,|h(v-y)|\,dy\,dv\le\|g\|_1 .
\]
If moreover \(|g|\le L\), then with \(\nu(\xi)=\int_Ee(\xi\alpha(y))\,dy\) we have for every \(R>0\)
\[
(4.6)\qquad |\Lambda_0(f,g,h)|\le L\iint_{\mathbb R\times E}|f(x+\alpha(y))|\,|h(x)|\,dx\,dy=L\int\widehat{|f|}(\xi)\,\widehat{|h|}(-\xi)\,\nu(\xi)\,d\xi\le L\Big(\sup_{|\xi|\ge R}|\nu(\xi)|+2R|E|\,\|f\|_1\|h\|_1\Big).
\]
Here \(\nu(\xi)\to0\) as \(|\xi|\to\infty\) by (R), and \(\|f\|_1,\|h\|_1\le(2M)^{1/2}\). Given \(\varepsilon>0\) we choose \(L\) with \(1/L\le\varepsilon\), then \(R\) with \(L\sup_{|\xi|\ge R}|\nu(\xi)|\le\varepsilon\), and then \(L_0\ge L\) such that \(2LR|E|(2M)^{1/2}/L_0\le\varepsilon\). By (4.5), replacing \(g_n\) by \(g_n1_{\{|g_n|\le L\}}\) changes \(\Lambda_0(f_n,g_n,h_n)\) by at most \(\varepsilon\). By (4.6), replacing after that \(f_n\) by \(f_n1_{\{|f_n|\le L'\}}\) and then \(h_n\) by \(h_n1_{\{|h_n|\le L'\}}\), \(L'\ge L_0\), changes the value by at most \(4\varepsilon\) in all. So \(|\lim_{\mathcal U}\Lambda_0(f_n,g_n,h_n)-\Lambda(f^{L'},g^L,h^{L'})|\le5\varepsilon\) for all \(L\ge1/\varepsilon\) and \(L'\ge L_0(\varepsilon,L)\). Let \(L'\to\infty\), then \(L\to\infty\), then \(\varepsilon\to0\). \(\square\)

### 4.3 Existence of an extremizer

**From now on we suppose, for a contradiction, that Theorem 1' is false, i.e. that \(1_E\) is not good.** We fix \(M\) as in Lemma 1.2. Let \(m_*\) be the supremum of \(|\Lambda(f,g,h)|\) over all \(f,g,h\in\mathcal H_M\) with \(\|f\|,\|g\|,\|h\|\le1\) and \(f\perp\mathcal K_{\mathrm{st}}\).

**Lemma 4.3.** We have \(0<m_*<\infty\), and there are \(f,g,h\in\mathcal H_M\) with \(\|f\|=\|g\|=\|h\|=1\), \(f\perp\mathcal K_{\mathrm{st}}\) and \(|\Lambda(f,g,h)|=m_*\).

*Proof.* Clearly \(m_*\le|E|^{1/2}\). Let \(f_n,g_n,h_n\) be as in Lemma 1.2, and \(f=f^\flat\), \(g=g^\flat\), \(h=h^\flat\) as in Lemma 4.2. By (4.3), \(|\Lambda(f,g,h)|\ge\delta_1\), and by (4.4) with \(\theta=0\), \(f\perp L^2(\mathbb R)\) or \(g\perp L^2(\mathbb R)\).

Suppose first that \(f\perp L^2(\mathbb R)\). Let \(f_1\) be the orthogonal projection of \(f\) to \(\mathcal K_{\mathrm{st}}\). Its components lie in spaces \(\mathsf M_\theta L^2(\mathbb R)\) with infinite \(\theta\). By Lemma 4.1(a), \(\Lambda(f_1,g,h)=0\), so \(|\Lambda(f-f_1,g,h)|\ge\delta_1\), and \(f-f_1\perp\mathcal K_{\mathrm{st}}\). Now suppose that \(g\perp L^2(\mathbb R)\), and let \(g_1\) be the projection of \(g\) to \(\mathcal K_{\mathrm{st}}\), \(g_2=g-g_1\). In the same way \(\Lambda(f,g_1,h)=0\), so \(|\Lambda(f,g_2,h)|\ge\delta_1\), and \(g_2\perp\mathcal K_{\mathrm{st}}\). Let \(f_1\) be the projection of \(f\) to \(\mathcal K_{\mathrm{st}}\). Its component in \(L^2(\mathbb R)\) contributes \(0\) to \(\Lambda(f_1,g_2,h)\) by Lemma 4.1(b), the other components contribute \(0\) by Lemma 4.1(a). So \(|\Lambda(f-f_1,g_2,h)|\ge\delta_1\). In both cases \(m_*\ge\delta_1>0\).

For \(k=1,2,\dots\) let \(f^{(k)},g^{(k)},h^{(k)}\) be admissible in the definition of \(m_*\) with \(|\Lambda(f^{(k)},g^{(k)},h^{(k)})|\ge m_*-1/k\). Choose \(F^{(k)},G^{(k)},H^{(k)}\in\mathcal B_M\) at distance at most \(1/k\) from \(f^{(k)},g^{(k)},h^{(k)}\) in \(\mathcal H\). For all \(\theta\in\mathbb R^*\) we have \(|\lim_{\mathcal U}\widehat{F^{(k)}_n}(\theta_n)|=|\langle F^{(k)},\mathsf M_\theta1_{[-M,M]}\rangle|\le(2M)^{1/2}/k\), because \(f^{(k)}\perp\mathcal K_{\mathrm{st}}\). Choosing \(\theta_n\) such that \(|\widehat{F^{(k)}_n}(\theta_n)|\) is at least half of the supremum of \(|\widehat{F_n^{(k)}}|\), we see that \(\lim_{\mathcal U}\sup_{\xi\in\mathbb R}|\widehat{F^{(k)}_n}(\xi)|\le2(2M)^{1/2}/k\). So there are a sequence \(\varepsilon_k\) decreasing to \(0\) and sets \(V_1\supset V_2\supset\dots\) in \(\mathcal U\) with empty intersection such that for \(n\in V_k\)
\[
\|F_n^{(k)}\|,\|G_n^{(k)}\|,\|H_n^{(k)}\|\le1+\varepsilon_k,\qquad\sup_\xi|\widehat{F_n^{(k)}}(\xi)|\le\varepsilon_k,\qquad|\Lambda_0(F_n^{(k)},G_n^{(k)},H_n^{(k)})|\ge m_*-\varepsilon_k .
\]
For \(n\in V_k\setminus V_{k+1}\) put \(f_n=F_n^{(k)}\), \(g_n=G_n^{(k)}\), \(h_n=H_n^{(k)}\), and for \(n\notin V_1\) let \(f_n=g_n=h_n=0\). These sequences are bounded in \(L^2(\mathbb R)\) (but perhaps not uniformly bounded). We have \(\lim_{\mathcal U}\|f_n\|\le1\), the same for \(g_n\) and \(h_n\), \(\lim_{\mathcal U}\sup_\xi|\widehat{f_n}(\xi)|=0\), and \(\lim_{\mathcal U}|\Lambda_0(f_n,g_n,h_n)|\ge m_*\). We apply Lemma 4.2. The elements \(f^\flat,g^\flat,h^\flat\) of \(\mathcal H_M\) have norm at most \(1\), and \(|\Lambda(f^\flat,g^\flat,h^\flat)|\ge m_*\). For \(\varphi\in C_c^\infty(\mathbb R)\) and \(\theta\in\mathbb R^*\) the integral in (4.4) equals \(\int\widehat{f_n}(\xi)\overline{\widehat\varphi(\xi-\theta_n)}\,d\xi\), whose absolute value is at most \(\sup|\widehat{f_n}|\,\|\widehat\varphi\|_1\). So \(f^\flat\perp\mathsf M_\theta\varphi\). Hence \(f^\flat\perp\mathcal K_{\mathrm{st}}\), and \((f^\flat,g^\flat,h^\flat)\) is an extremal triple. Its elements have norm \(1\); otherwise we could increase \(|\Lambda|\) by dividing by the norms. \(\square\)

**From now on \(f,g,h\) denote a fixed triple as in Lemma 4.3.**

### 4.4 A dichotomy

**Lemma 4.4.** For every positive infinitesimal \(s\), either \(f,g,h\) are all in \(\mathcal K_s\), or \(f,g,h\) are all orthogonal to \(\mathcal K_s\).

*Proof.* Let \(f_1=P_sf\), \(f_2=f-f_1\), and define \(g_i,h_i\) in the same way. We claim
\[
(4.7)\qquad \Lambda(f,g,h)=\Lambda(f_1,g_1,h_1)+\Lambda(f_2,g_2,h_2) .
\]
Expand \(\Lambda(f,g,h)\) in eight terms. By Lemma 3.4(i), \(\Lambda(f_i,g_j,h_1)=\Lambda(P_sf_i,P_sg_j,h_1)=0\) unless \(i=j=1\). By Lemma 3.4(ii), \(\Lambda(f_i,g_1,h_2)=\Lambda(P_sf_i,g_1,P_sh_2)=0\). Let \(t=s^{1/2}\). As \(s\le t\), (3.3) shows \(\mathcal K_t\subset\mathcal K_s\), so \(g_2\perp\mathcal K_t\); by Lemma 3.4(iii), \(\Lambda(f_1,g_2,h_2)=\Lambda(P_tf_1,P_tg_2,P_th_2)=0\). This proves (4.7).

The elements \(f_1,f_2\) are in \(\mathcal H_M\) and orthogonal to \(\mathcal K_{\mathrm{st}}\): \(f_2\) is orthogonal to \(\mathcal K_s\supset\mathcal K_{\mathrm{st}}\), and \(f_1=f-f_2\). So \(|\Lambda(f_i,g_i,h_i)|\le m_*\|f_i\|\,\|g_i\|\,\|h_i\|\), and (4.7) gives
\[
1\le\|f_1\|\,\|g_1\|\,\|h_1\|+\|f_2\|\,\|g_2\|\,\|h_2\| .
\]
Since \(\|f_1\|^2+\|f_2\|^2=1\), and the same holds for \(g\) and \(h\), the right side is at most \(\max(\|h_1\|,\|h_2\|)\) by Cauchy–Schwarz. So \(h_1=0\) or \(h_2=0\). If \(h_2=0\), then \(\|f_1\|\,\|g_1\|\ge1\), so \(f_2=g_2=0\). If \(h_1=0\), then in the same way \(f_1=g_1=0\). \(\square\)

### 4.5 The scales of an extremizer

For a positive infinitesimal \(s\) let \(\omega(s)=\max_{\xi\in\Xi_s}\|P_{s,\xi}f\|\); the maximum exists, since \(\sum_\xi\|P_{s,\xi}f\|^2\le1\).

**Proposition 4.5.** There are positive infinitesimals \(s_1\le s_2\le s_3\le\dots\) such that \(f,g,h\in\mathcal K_{s_j}\) for all \(j\), and \(\omega(s_j)\to0\) as \(j\to\infty\).

*Proof.* Let \(I\) be the set of all positive infinitesimals \(s\) with \(f\in\mathcal K_s\). By Lemma 4.4, \(g,h\in\mathcal K_s\) for all \(s\in I\).

(1) *\(I\) is not empty.* Let \(f^{(k)}\in\mathcal B_M\), \(f^{(k)}\to f\) in \(\mathcal H\). For all \(k,n\) choose \(s_n^{(k)}\in(0,1/n)\) such that \(\|f_n^{(k)}(\cdot+r)-f_n^{(k)}\|\le1/n\) for \(|r|\le ns_n^{(k)}\), and let \(s_n=\min(s_n^{(1)},\dots,s_n^{(n)})\). If \(r\in I_s\), then for each fixed \(k\) we have \(|r_n|\le ns_n^{(k)}\) for most \(n\), so \(\mathsf U_rf^{(k)}=f^{(k)}\). By Lemma 3.1(b), \(f^{(k)}\in\mathcal H_{s,0}\) for all \(k\). So \(f\in\mathcal H_{s,0}\subset\mathcal K_s\).

(2) *If \(s\in I\), then \(s^{1/2}\in I\).* Let \(t=s^{1/2}\). By Lemma 3.4(iii), \(0\ne\Lambda(f,g,h)=\Lambda(P_tf,P_tg,P_th)\). So \(P_tf\ne0\), and \(f\in\mathcal K_t\) by Lemma 4.4.

(3) *\(\inf_{s\in I}\omega(s)=0\).* Suppose that \(\omega(s)\ge c>0\) for all \(s\in I\). Choose \(f'\in\mathcal B_M\) with \(\|f'-f\|\le c/10\), and let for real \(t>0\)
\[
W_n(t)=\sup_{\theta\in\mathbb R}\int_{|\xi-\theta|\le1/t}|\widehat{f'_n}(\xi)|^2\,d\xi,
\]
a non-increasing function of \(t\). Let \(s\in I\). There is \(\xi\in\Xi_s\) with \(\|P_{s,\xi}f'\|\ge c-c/10\), so by (3.1) \(\lim_{\mathcal U}W_n(s_n)\ge(0.9c)^2>c^2/2\). Let \(t_n\) be the supremum of all \(t\in(0,1]\) with \(W_n(t)\ge c^2/2\) (and \(t_n=1\) if there is no such \(t\)), and \(t=(t_n)\in\mathbb R^*\). Then
\[
(4.8)\qquad s\le t\qquad\text{for all }s\in I .
\]
By (1) there are such \(t\) for most \(n\), and then \(W_n(t_n/2)\ge c^2/2\) by monotonicity. So for most \(n\) there is a real number \(\theta_n\) with \(\int_{|\xi-\theta_n|\le2/t_n}|\widehat{f'_n}(\xi)|^2d\xi\ge c^2/3\).

*Case 1: \(t\) is not infinitesimal.* Then \(2/t_n\le R\) for most \(n\) with some real \(R\). The functions \(u_n(x)=e(-\theta_nx)f'_n(x)\) form a bounded sequence in \(L^2(\mathbb R)\) and vanish outside \([-M,M]\). Let \(u\) be the weak limit of \(u_n\) along \(\mathcal U\). The functions \(\widehat{u_n}\) are uniformly bounded and uniformly Lipschitz continuous, so \(\widehat{u_n}\to\widehat u\) along \(\mathcal U\) uniformly on \([-R,R]\), and \(\|u\|^2\ge\int_{|\xi|\le R}|\widehat u|^2=\lim_{\mathcal U}\int_{|\xi|\le R}|\widehat{u_n}|^2\ge c^2/3\). On the other hand \(\langle f',\mathsf M_\theta u\rangle=\lim_{\mathcal U}\int u_n\overline u=\|u\|^2\), and \(\langle f,\mathsf M_\theta u\rangle=0\) because \(f\perp\mathcal K_{\mathrm{st}}\). So \(\|u\|^2=\langle f'-f,\mathsf M_\theta u\rangle\le\frac c{10}\|u\|\), i.e. \(\|u\|\le c/10\). This contradicts \(\|u\|\ge c/\sqrt3\).

*Case 2: \(t\) is infinitesimal.* Then for every real \(\kappa>0\) we have \(2/t_n\le\kappa/t_n^2\) for most \(n\). So (3.1) for the infinitesimal \(t^2\) gives \(\|P_{t^2,\theta}f'\|^2\ge c^2/3\), and \(\|P_{t^2,\theta}f\|\ge c/\sqrt3-c/10>0\). By Lemma 4.4, \(f\in\mathcal K_{t^2}\), i.e. \(t^2\in I\). By (2), \(t\in I\), and again by (2), \(t^{1/2}\in I\). Now (4.8) gives \(t^{1/2}\le t\), which is impossible for a positive infinitesimal \(t\).

This proves (3). By (3) there are \(s'_j\in I\) with \(\omega(s'_j)\le1/j\). Let \(s_j=\max(s'_1,\dots,s'_j)\). As \(\mathbb R^*\) is totally ordered, \(s_j\) is one of the \(s'_i\), so \(s_j\in I\). If \(s'\le s\), then \(\mathcal H_{s,\theta}\subset\mathcal H_{s',\theta}\) by (3.3), hence \(\|P_{s,\theta}f\|\le\|P_{s',\theta}f\|\) for all \(\theta\). So \(\omega(s_j)\le\omega(s'_j)\le1/j\). \(\square\)

*Remark.* Step (2) is where the second order contact (1.2) enters: an extremizer that is almost periodic at the scale \(s\) is almost periodic at the much larger scale \(s^{1/2}\). By (3) this excludes that single frequencies carry a fixed proportion of the mass at all scales in \(I\). What remains is the case in which the almost periodic structure is present at a whole sequence of scales, but without atoms in the limit. It is excluded in Sections 5–8.

## 5. Frequencies as measures

We keep the triple \((f,g,h)\) of Lemma 4.3 and the infinitesimals \(s_1\le s_2\le\dots\) of Proposition 4.5. We write \(f_\xi^{(j)}=P_{s_j,\xi}f\) for \(\xi\in\Xi_{s_j}\), and define \(g_\xi^{(j)},h_\xi^{(j)}\) in the same way.

### 5.1 The groups \(\Gamma_j\)

Let \(i\ge j\). As \(s_j\le s_i\), \(\theta s_i\approx0\) implies \(\theta s_j\approx0\). So there is a natural homomorphism \(\Xi_{s_i}\to\Xi_{s_j}\), and by (3.3) \(\mathcal H_{s_i,\xi'}\subset\mathcal H_{s_j,\xi}\) if \(\xi\) is the image of \(\xi'\). For each \(i\) only countably many of the elements \(f_\xi^{(i)},g_\xi^{(i)},h_\xi^{(i)}\) are not \(0\). Let \(\Gamma_j\) be the subgroup of \(\Xi_{s_j}\) generated by the images in \(\Xi_{s_j}\) of all those \(\xi\in\Xi_{s_i}\), \(i\ge j\), for which \(f_\xi^{(i)},g_\xi^{(i)},h_\xi^{(i)}\) are not all \(0\). **\(\Gamma_j\) is a countable torsion free group**, and the natural homomorphism maps \(\Gamma_{j+1}\) into \(\Gamma_j\); let \(\pi_j:\Gamma_{j+1}\to\Gamma_j\) be its restriction. As \(f\in\mathcal K_{s_j}\) for all \(j\),
\[
(5.1)\qquad f=\sum_{\xi\in\Gamma_j}f_\xi^{(j)},\qquad f_\xi^{(j)}=\sum_{\xi'\in\Gamma_{j+1},\ \pi_j(\xi')=\xi}f_{\xi'}^{(j+1)}\quad(\xi\in\Gamma_j),
\]
with convergence in \(\mathcal H\), and the same is true for \(g\) and \(h\). By Lemma 3.1(d)
\[
(5.2)\qquad [f_\xi^{(j)},f_\eta^{(j)}]=0\quad\text{for }\xi\ne\eta\text{ in }\Gamma_j,
\]
and similarly for \(g\) and \(h\).

Let \(\Xi=\varprojlim\Gamma_j\) be the inverse limit with respect to the homomorphisms \(\pi_j\), a closed subgroup of \(\prod\Gamma_j\) (each \(\Gamma_j\) with the discrete topology), hence a Polish group. Let \(p_j:\Xi\to\Gamma_j\) be the coordinate maps. The sets \(p_j^{-1}(\xi)\), \(\xi\in\Gamma_j\), are called cells of level \(j\), the sets \(p_j^{-1}(\xi)\times p_j^{-1}(\eta)\subset\Xi^2\) boxes of level \(j\).

### 5.2 The measures \(a_x,b_x,c_x\)

By (5.1), (5.2) and the continuity of \([\cdot,\cdot]\) we have in \(L^1(\mathbb R)\)
\[
[f,f]=\sum_{\xi\in\Gamma_j}[f_\xi^{(j)},f_\xi^{(j)}],\qquad[f_\xi^{(j)},f_\xi^{(j)}]=\sum_{\pi_j(\xi')=\xi}[f_{\xi'}^{(j+1)},f_{\xi'}^{(j+1)}] .
\]
All these functions are nonnegative. We choose representatives \(a_\xi^{(j)}\) of \([f_\xi^{(j)},f_\xi^{(j)}]\). Since there are only countably many of them, the two formulas hold pointwise and with finite values for all \(x\) outside a null set. For these \(x\), Kolmogorov's extension theorem (for countable discrete spaces) gives a unique finite Borel measure \(a_x\) on \(\Xi\) with
\[
(5.3)\qquad a_x(p_j^{-1}(\xi))=a_\xi^{(j)}(x)\qquad\text{for all }j\text{ and }\xi\in\Gamma_j,
\]
and \(a_x(\Xi)=[f,f](x)\). For \(x\) in the null set we put \(a_x=0\). The function \(x\mapsto a_x(B)\) is measurable for every Borel set \(B\subset\Xi\): this is true for cells, and the general case follows from the monotone class theorem. In the same way we define \(b_x,b_\xi^{(j)}\) with \(g\), and \(c_x,c_\xi^{(j)}\) with \(h\).

### 5.3 The densities \(\lambda_{\xi,\eta}\)

For \(\xi,\eta\in\Gamma_j\) let \(\lambda_{\xi,\eta}^{(j)}=\lambda_{f_\xi^{(j)},g_\eta^{(j)},h}\in L^1(\mathbb R\times E)\); see (2.3).

**Lemma 5.1.**

(a) With \(\zeta=-\xi-\eta\) we have in \(L^1(\mathbb R\times E)\)
\[
\lambda_{\xi,\eta}^{(j)}=\lambda_{f_\xi^{(j)},g_\eta^{(j)},h_\zeta^{(j)}}=\lambda_{f,g_\eta^{(j)},h_\zeta^{(j)}}=\lambda_{f_\xi^{(j)},g,h_\zeta^{(j)}} .
\]

(b) If finite sets \(A_k\) and \(B_k\) increase to \(\Gamma_j\), then \(\sum_{\xi\in A_k,\eta\in B_k}\lambda_{\xi,\eta}^{(j)}\to\lambda_{f,g,h}\) in \(L^1(\mathbb R\times E)\). If finite sets \(A_k\) and \(B_k\) increase to \(\Gamma_{j+1}\), then for \(\xi,\eta\in\Gamma_j\) the sums of \(\lambda_{\xi',\eta'}^{(j+1)}\) over all \(\xi'\in A_k\), \(\eta'\in B_k\) with \(\pi_j(\xi')=\xi\), \(\pi_j(\eta')=\eta\) converge to \(\lambda_{\xi,\eta}^{(j)}\) in \(L^1(\mathbb R\times E)\).

(c) For almost all \((x,y)\in\mathbb R\times E\) the following is true, with \(u=x+\alpha(y)\) and \(v=x+y\): for all \(j\) and all functions \(\sigma:\Gamma_j^2\to\mathbb C\) with finite support
\[
\begin{aligned}
(5.4)\quad&\Big|\sum_{\xi,\eta}\sigma(\xi,\eta)\lambda_{\xi,\eta}^{(j)}(x,y)\Big|^2\le[h,h](x)\sum_{\xi,\eta}|\sigma(\xi,\eta)|^2\,a_\xi^{(j)}(u)\,b_\eta^{(j)}(v),\\
(5.5)\quad&\Big|\sum_{\xi,\eta}\sigma(\xi,\eta)\lambda_{\xi,\eta}^{(j)}(x,y)\Big|^2\le[f,f](u)\sum_{\xi,\eta}|\sigma(\xi,\eta)|^2\,b_\eta^{(j)}(v)\,c_{-\xi-\eta}^{(j)}(x),\\
(5.6)\quad&\Big|\sum_{\xi,\eta}\sigma(\xi,\eta)\lambda_{\xi,\eta}^{(j)}(x,y)\Big|^2\le[g,g](v)\sum_{\xi,\eta}|\sigma(\xi,\eta)|^2\,a_\xi^{(j)}(u)\,c_{-\xi-\eta}^{(j)}(x) .
\end{aligned}
\]

*Proof.* (a) Let \(f'\in\mathcal H_{s_j,\xi}\), \(g'\in\mathcal H_{s_j,\eta}\), \(h'\in\mathcal H_{s_j,\zeta'}\) with \(\xi+\eta+\zeta'\ne0\) in \(\Xi_{s_j}\). Let \(\theta\) be a sum of representatives of \(\xi,\eta,\zeta'\). As in the proof of Lemma 3.1(d) there is \(r\in I_{s_j}\) with \(e(\theta r)=-1\). As \(r\) is infinitesimal, Lemma 2.2 gives for all \(\psi\in L^\infty(\mathbb R\times E)\)
\[
\Lambda_\psi(f',g',h')=\Lambda_\psi(\mathsf U_rf',\mathsf U_rg',\mathsf U_rh')=e(\theta r)\Lambda_\psi(f',g',h')=-\Lambda_\psi(f',g',h') .
\]
So \(\lambda_{f',g',h'}=0\). By (5.1) and the continuity of \(\lambda\), (a) follows. (b) follows from (5.1), since \(\lambda\) is trilinear and continuous: the first sum is \(\lambda_{f',g',h}\) with \(f'=\sum_{\xi\in A_k}f_\xi^{(j)}\) and \(g'=\sum_{\eta\in B_k}g_\eta^{(j)}\), and similarly for the second assertion.

(c) Fix \(j\) and \(\sigma\); we omit the index \(j\). We prove (5.4). Choose \(F^k,G^k,H^k\in\mathcal B_M\) converging in \(\mathcal H\) to \(f,g,h\) as \(k\to\infty\). By Lemma 3.1(c) the elements \(F_\xi^k=P_{s_j,\xi}F^k\) and \(G_\eta^k=P_{s_j,\eta}G^k\) are in \(\mathcal B_M\), and they converge to \(f_\xi\) and \(g_\eta\). Let \(\psi\in L^\infty(\mathbb R\times E)\) have compact support. By Cauchy–Schwarz
\[
\Big|\iint\psi\sum\sigma(\xi,\eta)\lambda_{F_\xi^k,G_\eta^k,H^k}\,dx\,dy\Big|^2\le\lim_{\mathcal U}\iint|\psi|\,|H_n^k(x)|^2\,dx\,dy\ \cdot\ \lim_{\mathcal U}\iint|\psi|\,\Big|\sum\sigma(\xi,\eta)F_{\xi,n}^k(x+\alpha(y))G_{\eta,n}^k(x+y)\Big|^2dx\,dy .
\]
The first limit is \(\iint|\psi|\,[H^k,H^k](x)\,dx\,dy\). In the second we expand the square and apply Lemma 2.3(a). Since \([F_\xi^k,F_{\xi'}^k]=0\) for \(\xi\ne\xi'\) and \([G_\eta^k,G_{\eta'}^k]=0\) for \(\eta\ne\eta'\) (Lemma 3.1(d)), the second limit is
\[
\iint|\psi(x,y)|\sum|\sigma(\xi,\eta)|^2\,[F_\xi^k,F_\xi^k](x+\alpha(y))\,[G_\eta^k,G_\eta^k](x+y)\,dx\,dy .
\]
Take for \(\psi\) the indicator functions of \((\mathbb R\times E)\cap Q\), where \(Q\) is a small square with centre \((x,y)\). By Lebesgue's differentiation theorem, for almost all \((x,y)\in\mathbb R\times E\)
\[
\Big|\sum\sigma(\xi,\eta)\lambda_{F_\xi^k,G_\eta^k,H^k}(x,y)\Big|^2\le[H^k,H^k](x)\sum|\sigma(\xi,\eta)|^2\,[F_\xi^k,F_\xi^k](u)\,[G_\eta^k,G_\eta^k](v) .
\]
If \(k\to\infty\), then \(\lambda_{F_\xi^k,G_\eta^k,H^k}\to\lambda_{f_\xi,g_\eta,h}\) in \(L^1(\mathbb R\times E)\), and \([H^k,H^k]\to[h,h]\), \([F_\xi^k,F_\xi^k]\to a_\xi\), \([G_\eta^k,G_\eta^k]\to b_\eta\) in \(L^1(\mathbb R)\). For a subsequence we have convergence almost everywhere. The maps \((x,y)\mapsto x+\alpha(y)\) and \((x,y)\mapsto x+y\) pull back null sets to null sets. So (5.4) holds for almost all \((x,y)\).

For (5.5) use \(\lambda_{\xi,\eta}=\lambda_{f,g_\eta,h_{-\xi-\eta}}\), Lemma 2.3(b), and the fact that \((\xi,\eta)\mapsto(\eta,-\xi-\eta)\) is injective, so that only the diagonal terms survive when the square is expanded. For (5.6) use \(\lambda_{\xi,\eta}=\lambda_{f_\xi,g,h_{-\xi-\eta}}\) and Lemma 2.3(c). Finally, there are only countably many functions \(\sigma\) with finite support and values in \(\mathbb Q+i\mathbb Q\), for all \(j\) together. So (5.4)–(5.6) hold for almost all \((x,y)\) for all these \(\sigma\), and by continuity for all \(\sigma\). \(\square\)

### 5.4 The complex measures \(\lambda_{x,y}\)

**Lemma 5.2.** For almost all \((x,y)\in\mathbb R\times E\) there is a complex Borel measure \(\lambda_{x,y}\) on \(\Xi^2\) such that
\[
(5.7)\qquad \lambda_{x,y}\big(p_j^{-1}(\xi)\times p_j^{-1}(\eta)\big)=\lambda_{\xi,\eta}^{(j)}(x,y)\ \text{ for all }j\text{ and }\xi,\eta\in\Gamma_j,\qquad\lambda_{x,y}(\Xi^2)=\lambda_{f,g,h}(x,y),
\]
and such that the inequalities (6.1), (6.2), (6.3) of Proposition F below hold for \(\lambda=\lambda_{x,y}\), \(a=a_{x+\alpha(y)}\), \(b=b_{x+y}\), \(c=c_x\) and a finite number \(\mathsf M=\mathsf M(x,y)\).

*Proof.* Let \((x,y)\) be outside a suitable null set, \(u=x+\alpha(y)\), \(v=x+y\), \(a=a_u\), \(b=b_v\), \(c=c_x\), and \(\mathsf M^2=\max([f,f](u),[g,g](v),[h,h](x))\). For \(A\subset\Gamma_j^2\) let \(\widetilde A\) be the union of the boxes \(p_j^{-1}(\xi)\times p_j^{-1}(\eta)\), \((\xi,\eta)\in A\). If \(A\) is finite, we choose \(\sigma\) with \(|\sigma|=1\) on \(A\), \(\sigma=0\) outside \(A\), and \(\sigma(\xi,\eta)\lambda_{\xi,\eta}^{(j)}(x,y)\ge0\). Then Lemma 5.1(c) gives
\[
(5.8)\qquad \sum_{(\xi,\eta)\in A}|\lambda_{\xi,\eta}^{(j)}(x,y)|\le\mathsf M\,\min\big\{(a\times b)(\widetilde A),\ (b\times c)(\sigma_2\widetilde A),\ (a\times c)(\sigma_3\widetilde A)\big\}^{1/2},
\]
where \(\sigma_2(\xi,\eta)=(\eta,-\xi-\eta)\) and \(\sigma_3(\xi,\eta)=(\xi,-\xi-\eta)\) are homeomorphisms of \(\Xi^2\); note that \(\sigma_2\) maps the box with the indices \((\xi,\eta)\) onto the box with the indices \((\eta,-\xi-\eta)\), and similarly for \(\sigma_3\). By monotone convergence (5.8) holds for all subsets \(A\) of \(\Gamma_j^2\). In particular the series \(\sum_{\Gamma_j^2}\lambda_{\xi,\eta}^{(j)}(x,y)\) is absolutely convergent. So Lemma 5.1(b) gives, for almost all \((x,y)\) and all \(j\),
\[
(5.9)\qquad \lambda_{\xi,\eta}^{(j)}(x,y)=\sum_{\pi_j(\xi')=\xi,\ \pi_j(\eta')=\eta}\lambda_{\xi',\eta'}^{(j+1)}(x,y),\qquad\sum_{\xi,\eta\in\Gamma_j}\lambda_{\xi,\eta}^{(j)}(x,y)=\lambda_{f,g,h}(x,y) .
\]

Let \(\mathsf P=a\times b\), a finite measure on \(\Xi^2\), and let \(\mathcal F_j\) be the \(\sigma\)-algebra whose elements are the sets \(\widetilde A\), \(A\subset\Gamma_j^2\). On a box of level \(j\) with positive \(\mathsf P\)-measure and indices \((\xi,\eta)\) let \(X_j=\lambda_{\xi,\eta}^{(j)}(x,y)/\mathsf P(\text{box})\); let \(X_j=0\) on the boxes of \(\mathsf P\)-measure \(0\). By (5.8) \(\lambda_{\xi,\eta}^{(j)}(x,y)=0\) in the last case. So (5.9) shows that \(X_1,X_2,\dots\) is a martingale with respect to \(\mathsf P\) and \(\mathcal F_1\subset\mathcal F_2\subset\dots\), and (5.8) says
\[
\int_{\widetilde A}|X_j|\,d\mathsf P\le\mathsf M\,\mathsf P(\widetilde A)^{1/2}\qquad\text{for all }\widetilde A\in\mathcal F_j .
\]
For \(\widetilde A=\{|X_j|>T\}\) we have \(\mathsf P(\widetilde A)\le T^{-1}\int|X_j|\,d\mathsf P\le T^{-1}\mathsf M\,\mathsf P(\Xi^2)^{1/2}\). So \(\int_{\{|X_j|>T\}}|X_j|\,d\mathsf P\) tends to \(0\) as \(T\to\infty\), uniformly in \(j\). Hence the martingale is uniformly integrable, it converges in \(L^1(\mathsf P)\) to a function \(X\), and \(\lambda_{x,y}=X\,\mathsf P\) satisfies (5.7).

If \(\widetilde A\in\mathcal F_j\), then \(\widetilde A\in\mathcal F_i\) for all \(i\ge j\), and \(|\lambda_{x,y}|(\widetilde A)=\int_{\widetilde A}|X|\,d\mathsf P=\lim_i\int_{\widetilde A}|X_i|\,d\mathsf P\). By (5.8), applied on the levels \(i\ge j\), this is at most the right side of (5.8). So (6.1)–(6.3) hold for all sets in the algebra \(\bigcup_j\mathcal F_j\), which generates the Borel \(\sigma\)-algebra of \(\Xi^2\). For an arbitrary Borel set they follow by approximation with respect to the finite measure \(|\lambda_{x,y}|+a\times b+(b\times c)\circ\sigma_2+(a\times c)\circ\sigma_3\). \(\square\)

## 6. Three measures with pairwise domination have atoms

In this section \(\Gamma_1\leftarrow\Gamma_2\leftarrow\cdots\) are countable **torsion free** abelian groups with homomorphisms \(\pi_j:\Gamma_{j+1}\to\Gamma_j\), \(\Xi=\varprojlim\Gamma_j\) is their inverse limit (a Polish group), \(p_j:\Xi\to\Gamma_j\) is the coordinate map, and \(p_{j,i}:\Gamma_j\to\Gamma_i\), \(j\ge i\), is the composition of the \(\pi\)'s, so that \(p_i=p_{j,i}\circ p_j\) on \(\Xi\). A cell of level \(j\) is a set \(p_j^{-1}(\gamma)\), \(\gamma\in\Gamma_j\).

**Proposition F.** Let \(a,b,c\) be finite Borel measures on \(\Xi\) and let \(\lambda\) be a complex Borel measure on \(\Xi^2\). Suppose there is \(\mathsf M<\infty\) such that for all Borel sets \(A\subset\Xi^2\)
\[
\begin{aligned}
(6.1)\quad&|\lambda|(A)\le\mathsf M\,\big((a\times b)(A)\big)^{1/2},\\
(6.2)\quad&|\lambda|(A)\le\mathsf M\,\big((b\times c)\{(\eta,-\xi-\eta):(\xi,\eta)\in A\}\big)^{1/2},\\
(6.3)\quad&|\lambda|(A)\le\mathsf M\,\big((a\times c)\{(\xi,-\xi-\eta):(\xi,\eta)\in A\}\big)^{1/2}.
\end{aligned}
\]
Then for \(|\lambda|\)-almost all \((\xi,\eta)\): \(a(\{\xi\})>0\), \(b(\{\eta\})>0\) and \(c(\{-\xi-\eta\})>0\).

### 6.1 The facts from additive combinatorics

For finite subsets \(A,B\) of an abelian group let \(E(A,B)=|\{(\alpha,\beta,\alpha',\beta')\in A\times B\times A\times B:\alpha+\beta=\alpha'+\beta'\}|\). We quote (specialised to abelian groups with the counting measure):

* **(BSG)** [T. Tao, *Product set estimates for non-commutative groups*, arXiv:math/0601431v3, Theorem 5.2, with Example 2.3 and Remark 4.2 there] There is an absolute constant \(C\) with the following property. If \(A,B\) are finite non-empty subsets of an abelian group, \(K\ge1\) and \(E(A,B)\ge|A|^{3/2}|B|^{3/2}/K\), then there are \(A'\subset A\), \(B'\subset B\) with \(|A'|\ge|A|/(8\sqrt2K)\), \(|B'|\ge|B|/(8K)\) and \(|A'+B'|\le CK^8|A|^{1/2}|B|^{1/2}\).
* **(Plünnecke–Ruzsa)** [G. Petridis, *New proofs of Plünnecke-type estimates for product sets in groups*, arXiv:1101.3507v3, Theorem 1.2] If \(A,B\) are finite sets in an abelian group and \(|A+B|\le\alpha|A|\), then \(|kB-lB|\le\alpha^{k+l}|A|\), provided that \(k+l>1\).
* **(Freiman)** [B. Green, I. Z. Ruzsa, *Freiman's theorem in an arbitrary abelian group*, arXiv:math/0505198v2, Theorem 1.1] If \(A\) is a finite subset of an abelian group \(G\) and \(|A+A|\le K|A|\), then \(A\) is contained in a coset progression \(P+H\) (\(H\) a subgroup of \(G\), \(P\) a proper progression, the sum \(P+H\) direct) of dimension at most \(d(K)\) and size at most \(f(K)|A|\).

If \(G\) is torsion free, the finite subgroup \(H\) is trivial. So in this case \(A\) lies in a proper progression \(P=\{v+k_1x_1+\dots+k_ex_e:0\le k_i<N_i\}\) with \(e\le d(K)\) and \(|P|=N_1\cdots N_e\le f(K)|A|\).

**Lemma 6.1.** For every \(c_0\in(0,1]\) there are \(d\in\mathbb N\) and \(C_3\ge1\) such that the following holds. Let \(\Gamma\) be a torsion free abelian group, \(n>0\) a real number, \(A,B\) finite subsets of \(\Gamma\) with \(|A|,|B|\le n\), and let \(G\subset A\times B\) satisfy \(|G|\ge c_0n^2\) and \(|\{\alpha+\beta:(\alpha,\beta)\in G\}|\le n\). Then there are \(A'\subset A\) with \(|A'|\ge n/C_3\) and a proper progression \(P\) of dimension at most \(d\) with \(A'\subset P\) and \(|P|\le C_3n\).

*Proof.* As \(|G|\le n|A|\) and \(|G|\le n|B|\), we have \(|A|,|B|\ge c_0n\). By Cauchy–Schwarz \(E(A,B)\ge|G|^2/|\{\alpha+\beta:(\alpha,\beta)\in G\}|\ge c_0^2n^3\ge c_0^2|A|^{3/2}|B|^{3/2}\). By (BSG) with \(K=c_0^{-2}\) we get \(A',B'\) with \(|A'|,|B'|\ge c_0^3n/12\) and \(|A'+B'|\le Cc_0^{-16}n\le\alpha|B'|\), \(\alpha=12Cc_0^{-19}\). By (Plünnecke–Ruzsa), \(|A'+A'|\le\alpha^2|B'|\le\alpha^2n\le12\alpha^2c_0^{-3}|A'|\). Now apply (Freiman) to \(A'\). \(\square\)

### 6.2 Reductions

The assumptions are symmetric: \((\xi,\eta,\zeta)\) with \(\zeta=-\xi-\eta\) runs through the triples with \(\xi+\eta+\zeta=0\), and a permutation of the three coordinates permutes (6.1)–(6.3). So it is enough to prove \(a(\{\xi\})>0\) for \(|\lambda|\)-almost all \((\xi,\eta)\). Let \(N_a\) be the Borel set of all \(\xi\) with \(a(\{\xi\})=0\), and suppose \(|\lambda|(N_a\times\Xi)>0\). Replacing \(a\) by its restriction to \(N_a\) and \(\lambda\) by its restriction to \(N_a\times\Xi\), we do not destroy (6.1)–(6.3). So, **arguing by contradiction, we may assume that \(a\) has no atoms and \(\lambda\ne0\)**. Multiplying \(a,b,c\) by positive constants (and changing \(\mathsf M\)), we may assume that \(a,b,c\) are probability measures.

For \(\xi\in\Xi\) let \(a_j(\xi)=a(p_j^{-1}(p_j(\xi)))\) be the mass of the cell of level \(j\) that contains \(\xi\); \(b_j,c_j\) are defined in the same way. \(a_j(\xi)\) decreases to \(a(\{\xi\})=0\) as \(j\to\infty\).

### 6.3 Step 1: comparable masses at all levels

For \(\theta\in(0,1)\) let \(Z_\theta\) be the set of all \((\xi,\eta)\in\Xi^2\) such that for every \(j\) the three numbers \(a_j(\xi),b_j(\eta),c_j(-\xi-\eta)\) are positive and any two of them have a ratio of at most \(1/\theta\). It is a Borel set. We claim
\[
(6.4)\qquad |\lambda|(\Xi^2\setminus Z_\theta)\le6\,\mathsf M\,\theta^{1/2} .
\]
The set of all \(\xi\) with \(a_j(\xi)=0\) for some \(j\) is a countable union of cells of \(a\)-measure \(0\); by (6.1) it contributes nothing, and similarly for \(b\) and \(c\). Now consider the set \(\mathcal D\) of all \((\xi,\eta)\) for which \(a_j(\xi)<\theta b_j(\eta)\) for some \(j\), and let \(\mathcal D_j\) be the subset where \(j\) is the smallest such index. With \(\zeta=-\xi-\eta\), membership in \(\mathcal D_j\) depends only on \((p_j(\xi),p_j(\eta))\), or equivalently only on \((p_j(\xi),p_j(\zeta))\). Let \(\Delta_j\) be the set of all pairs \((p_j(\xi),p_j(\zeta))\) with \((\xi,\eta)\in\mathcal D_j\). Then
\[
\begin{aligned}
(a\times c)\{(\xi,\zeta):(\xi,\eta)\in\mathcal D_j\}&=\sum_{(\alpha,\gamma)\in\Delta_j}a(p_j^{-1}\alpha)\,c(p_j^{-1}\gamma)\\
&\le\theta\sum_{(\alpha,\gamma)\in\Delta_j}b(p_j^{-1}(-\alpha-\gamma))\,c(p_j^{-1}\gamma)=\theta\,(b\times c)\{(\eta,\zeta):(\xi,\eta)\in\mathcal D_j\} .
\end{aligned}
\]
The \(\mathcal D_j\) are disjoint, so \((a\times c)\{(\xi,\zeta):(\xi,\eta)\in\mathcal D\}\le\theta\), and \(|\lambda|(\mathcal D)\le\mathsf M\theta^{1/2}\) by (6.3). The other five conditions are treated in the same way: for \(a_j<\theta c_j\) compare \(a\times b\) with \(c\times b\) and use (6.1); for \(b_j<\theta a_j\) compare \(b\times c\) with \(a\times c\) and use (6.2); for \(b_j<\theta c_j\) compare \(a\times b\) with \(a\times c\) and use (6.1); for \(c_j<\theta a_j\) compare \(b\times c\) with \(b\times a\) and use (6.2); for \(c_j<\theta b_j\) compare \(a\times c\) with \(a\times b\) and use (6.3). This proves (6.4).

Fix \(\theta\) with \(6\mathsf M\theta^{1/2}\le|\lambda|(\Xi^2)/2\), put \(Z=Z_\theta\), and let \(\lambda_Z\) be the restriction of \(|\lambda|\) to \(Z\). So \(\lambda_Z\ne0\).

### 6.4 Step 2: one common size at each level

For \(\xi_*\in\Xi\) let \(Z_{\xi_*}=\{\eta:(\xi_*,\eta)\in Z\}\), and for \(\eta\in\Xi\) let \(Z^\eta=\{\xi_*:(\xi_*,\eta)\in Z\}\). By Fubini's theorem
\[
\int\lambda_Z(\Xi\times Z_{\xi_*})\,da(\xi_*)=\int a(Z^\eta)\,d\lambda_Z(\xi,\eta) .
\]
The set \(\{(\xi,\eta)\in Z:a(Z^\eta)=0\}\) has \((a\times b)\)-measure \(0\), again by Fubini, so it has \(\lambda_Z\)-measure \(0\) by (6.1). So the right side is positive, and there is \(\xi_*\) with \(\lambda_Z(\Xi\times Z_{\xi_*})>0\). Fix it and put
\[
Z_*=Z\cap(\Xi\times Z_{\xi_*}),\qquad\kappa=|\lambda|(Z_*)>0,\qquad q_j=a_j(\xi_*) .
\]
For \((\xi,\eta)\in Z_*\) both \((\xi_*,\eta)\) and \((\xi,\eta)\) are in \(Z\). So \(q_j>0\) and \(\theta q_j\le b_j(\eta)\le q_j/\theta\), and then
\[
(6.5)\qquad \theta^2q_j\le a_j(\xi),\ b_j(\eta),\ c_j(-\xi-\eta)\le\theta^{-2}q_j\qquad\text{for all }j\text{ and all }(\xi,\eta)\in Z_* .
\]
Since \(a\) has no atoms, \(q_j\to0\). **The numbers \(\theta,\kappa,\mathsf M\) do not depend on \(j\).**

### 6.5 Step 3: finite sets with additive structure

Let \(G_j=\{(p_j(\xi),p_j(\eta)):(\xi,\eta)\in Z_*\}\), let \(A_j,B_j\) be its two projections, and \(n_j=\theta^{-2}/q_j\). By (6.5) every cell \(p_j^{-1}(\alpha)\), \(\alpha\in A_j\), has \(a\)-mass at least \(\theta^2q_j=1/n_j\). As \(a\) is a probability measure, \(|A_j|\le n_j\). In the same way \(|B_j|\le n_j\), and the set \(\{\alpha+\beta:(\alpha,\beta)\in G_j\}\) has at most \(n_j\) elements, since \(-(\alpha+\beta)\) is the index of a cell with \(c\)-mass at least \(1/n_j\). By (6.1) and (6.5)
\[
\kappa\le\mathsf M\Big(\sum_{(\alpha,\beta)\in G_j}a(p_j^{-1}\alpha)\,b(p_j^{-1}\beta)\Big)^{1/2}\le\mathsf M\big(|G_j|\,\theta^{-4}q_j^2\big)^{1/2},
\]
so \(|G_j|\ge c_0n_j^2\) with \(c_0=\min\{1,\kappa^2\mathsf M^{-2}\theta^8\}\), independent of \(j\). Let \(d,C_3\) be the constants of Lemma 6.1 for this \(c_0\). We get \(A'_j\subset A_j\) and proper progressions
\[
P_j=\{v^{(j)}+k_1x_1^{(j)}+\dots+k_ex_e^{(j)}:0\le k_i<N_i^{(j)}\}\subset\Gamma_j,\qquad e=e(j)\le d,
\]
with \(A'_j\subset P_j\), \(|A'_j|\ge n_j/C_3\) and \(|P_j|=\prod_iN_i^{(j)}\le C_3n_j\). By (6.5), \(a(p_j^{-1}(A'_j))\ge|A'_j|/n_j\ge c_1:=1/C_3\).

### 6.6 Step 4: long directions disappear at lower levels

Choose an infinite set \(\mathcal N\) of levels on which \(e(j)=e\) is constant and such that for each \(i\le e\) either \(N_i^{(j)}\to\infty\) as \(j\to\infty\) in \(\mathcal N\), or \(N_i^{(j)}\le C_4\) for all \(j\in\mathcal N\), with a constant \(C_4\ge1\).

*Claim: for every level \(j'\) there is \(\alpha\in\Gamma_{j'}\) with \(a(p_{j'}^{-1}(\alpha))\ge c_2:=c_1C_4^{-d}\).* Note that \(c_2\) does not depend on \(j'\).

Fix \(j'\) and a finite set \(F\subset\Gamma_{j'}\) with \(a(p_{j'}^{-1}(F))\ge1-c_1/2\). For \(j\in\mathcal N\), \(j\ge j'\), let \(A''_j=\{\alpha\in A'_j:p_{j,j'}(\alpha)\in F\}\). Then \(a(p_j^{-1}(A''_j))\ge c_1/2\), and as the cells with index in \(A_j\) have \(a\)-mass at most \(\theta^{-2}q_j=\theta^{-4}/n_j\), we get \(|A''_j|\ge c_1\theta^4n_j/2\). Let \(i\le e\) be such that \(p_{j,j'}(x_i^{(j)})\ne0\). The progression \(P_j\) is the disjoint union of \(|P_j|/N_i^{(j)}\) sets \(\{w+kx_i^{(j)}:0\le k<N_i^{(j)}\}\). On each of them \(p_{j,j'}\) is injective, **because \(\Gamma_{j'}\) is torsion free** and \(p_{j,j'}(x_i^{(j)})\ne0\); so each of them contains at most \(|F|\) elements of \(A''_j\). Hence \(|A''_j|\le|F|\,|P_j|/N_i^{(j)}\), and
\[
N_i^{(j)}\le\frac{|F|\,C_3n_j}{|A''_j|}\le2|F|\,C_3\,c_1^{-1}\theta^{-4} .
\]
The right side does not depend on \(j\). So for all sufficiently large \(j\in\mathcal N\) the following holds: if \(i\) is one of the indices with \(N_i^{(j)}\to\infty\), then \(p_{j,j'}(x_i^{(j)})=0\). For such \(j\) the set \(p_{j,j'}(P_j)\) has at most \(C_4^e\le C_4^d\) elements. The cells of level \(j'\) with index in \(p_{j,j'}(A'_j)\) cover \(p_j^{-1}(A'_j)\), a set of \(a\)-measure at least \(c_1\). So one of these at most \(C_4^d\) cells has \(a\)-mass at least \(c_1C_4^{-d}\). This proves the claim.

### 6.7 End of the proof

Let \(T_i=\{\alpha\in\Gamma_i:a(p_i^{-1}(\alpha))\ge c_2\}\). By the claim \(T_i\) is not empty; it is finite, and \(\pi_i(T_{i+1})\subset T_i\). The inverse limit of a sequence of non-empty finite sets is not empty. So there is \(\xi\in\Xi\) with \(p_i(\xi)\in T_i\) for all \(i\), and \(a(\{\xi\})=\lim_ia_i(\xi)\ge c_2>0\). This contradicts the assumption that \(a\) has no atoms. \(\square\)

*Remark.* Torsion freeness is essential: on the group of \(2\)-adic integers, the inverse limit of the groups \(\mathbb Z/2^j\), let \(a=b=c\) be the Haar measure and \(\lambda=a\times b\). Then (6.1)–(6.3) hold with \(\mathsf M=1\), and there are no atoms.

## 7. Rigidity: position dependent frequencies are constant on a set of positive measure

In this section only the following facts about \(\alpha\) and \(E\) are used.

* (7.a) \(J_0\) is a compact interval, \(E\subset J_0\) is measurable, \(|E|>0\), \(\alpha\) is \(C^1\) on \(J_0\), \(|\alpha'|\le1/2\) on \(J_0\), and there is \(C_0\ge1\) with \(|\alpha(y)-\alpha(y')|\le C_0|y-y'|^2\) for all \(y\in E\), \(y'\in J_0\).
* (7.b) For every measurable \(F\subset E\): \(\int_Fe(\xi\alpha(y))\,dy\to0\) as \(|\xi|\to\infty\).

Let \(\Gamma_1\leftarrow\Gamma_2\leftarrow\cdots\) be countable abelian groups with homomorphisms \(\pi_j:\Gamma_{j+1}\to\Gamma_j\), and let \(\Xi=\varprojlim\Gamma_j\) be their inverse limit (torsion freeness is not needed here). A map \(\xi:X\to\Xi\), \(X\subset\mathbb R\) measurable, is called measurable if all its coordinates \(\xi_j=p_j\circ\xi:X\to\Gamma_j\) are, i.e. if \(\{x:\xi_j(x)=\gamma\}\) is measurable for all \(\gamma\in\Gamma_j\).

**Proposition R.** Let \(X_1,X_2,X_3\subset\mathbb R\) be measurable and let \(\xi:X_1\to\Xi\), \(\eta:X_2\to\Xi\), \(\zeta:X_3\to\Xi\) be measurable. Suppose that the set
\[
\mathcal S=\{(x,y)\in\mathbb R\times E:\ x+\alpha(y)\in X_1,\ x+y\in X_2,\ x\in X_3,\ \xi(x+\alpha(y))+\eta(x+y)+\zeta(x)=0\}
\]
has positive two-dimensional Lebesgue measure. Then there is \(\gamma\in\Xi\) with \(|\{x\in X_1:\xi(x)=\gamma\}|>0\).

### 7.1 A lemma on approximate homomorphisms

**Lemma H.** Let \(\Gamma\) be a countable abelian group, \(\rho>0\), \(h:[-2\rho,2\rho]\to\Gamma\) measurable, \(0\le p\le1/100\), and suppose \(|\{(r,t)\in[-\rho,\rho]^2:h(r+t)\ne h(r)+h(t)\}|\le4p\rho^2\). Then \(|\{r\in[-\rho/2,\rho/2]:h(r)\ne0\}|\le12p\rho\).

*Proof.* Let \(I=[-\rho/2,\rho/2]\). We use the following fact: since \(h\) has countably many values, \(|\{r\in I:h(r+\tau)\ne h(r)\}|\to0\) as \(\tau\to0\). (Finitely many level sets \(A_1,\dots,A_k\) of \(h\) cover \([-2\rho,2\rho]\) up to a set of small measure, and \(|A_i\setminus(A_i-\tau)|\to0\).)

Let \(\tau\in I\). The pairs \((r,t)\in I^2\) with \(h(r+\tau+t)\ne h(r+\tau)+h(t)\) form a set of measure at most \(4p\rho^2\), because \(r+\tau\) and \(t\) are in \([-\rho,\rho]\). The same holds, with the roles of \(r\) and \(t\) exchanged, for \(h(t+\tau+r)\ne h(t+\tau)+h(r)\). So \(h(r+\tau)-h(r)=h(t+\tau)-h(t)\) for all \((r,t)\in I^2\) outside a set of measure at most \(8p|I|^2\). If \(q_\gamma\) is the proportion of the \(r\in I\) with \(h(r+\tau)-h(r)=\gamma\), then \(\sum q_\gamma=1\) and \(\sum q_\gamma^2\ge1-8p\), so \(\max q_\gamma\ge1-8p>1/2\). Hence there is exactly one \(H(\tau)\in\Gamma\) with
\[
(7.1)\qquad |\{r\in I:h(r+\tau)-h(r)\ne H(\tau)\}|\le8p|I| .
\]
Let \(|\tau|,|\tau'|\le\rho/4\). The set of all \(r\in I\) for which \(h(r+\tau+\tau')-h(r)\ne H(\tau+\tau')\), or \(h(r+\tau')-h(r)\ne H(\tau')\), or \(r+\tau'\notin I\), or \(r+\tau'\in I\) but \(h(r+\tau'+\tau)-h(r+\tau')\ne H(\tau)\), has measure at most \((24p+\frac14)|I|<|I|\). For any other \(r\in I\) we read off \(H(\tau+\tau')=H(\tau)+H(\tau')\). In particular \(H(\tau)=2H(\tau/2)\) for \(\tau\in I\), hence \(H(\tau)=2^kH(2^{-k}\tau)\) for all \(k\ge0\). By the fact quoted at the beginning, \(H(\tau')=0\) if \(|\tau'|\) is small enough. So \(H=0\) on \(I\). By (7.1), for \((r,\tau)\in I^2\) outside a set of measure at most \(8p\rho^2\) we have \(h(r+\tau)=h(r)\), and outside a set of measure at most \(4p\rho^2\) we have \(h(r+\tau)=h(r)+h(\tau)\). So \(h(\tau)=0\) for all \((r,\tau)\in I^2\) outside a set of measure at most \(12p\rho^2\). This is the assertion. \(\square\)

### 7.2 Choice of the box

Put \(\delta_0=10^{-6}\), \(\varepsilon=10^{-11}\). Fix a density point \((x_0,y_0)\in\mathcal S\) of \(\mathcal S\) with \(y_0\) in the interior of \(J_0\) (so \(y_0\in E\)), and then \(r_0\in(0,1]\) so small that \([y_0-4r_0,y_0+4r_0]\subset J_0\),
\[
(7.2)\qquad \big|\big([x_0-4r_0,x_0+4r_0]\times[y_0-4r_0,y_0+4r_0]\big)\setminus\mathcal S\big|\le\varepsilon r_0^2\qquad\text{and}\qquad16C_0r_0\le\varepsilon .
\]
**The number \(r_0\) is now fixed; it does not depend on any level \(j\).** Put \(a_0=\alpha(y_0)\) and
\[
B_1=[x_0-r_0,x_0+r_0],\quad B_2=[y_0-r_0,y_0+r_0],\quad J_1=B_1+a_0,\quad J_2=[x_0+y_0-2r_0,x_0+y_0+2r_0] .
\]
By (7.a), \(|\alpha(y)-a_0|\le16C_0r_0^2\le\varepsilon r_0\) for \(|y-y_0|\le4r_0\). Consequences, for measurable \(A\subset\mathbb R\):
\[
\begin{aligned}
(7.3)\quad&|\{x\in B_1:x+\alpha(y)\in A\}|\le|A\cap J_1|+\varepsilon r_0&&\text{for }|y-y_0|\le4r_0,\\
(7.4)\quad&|\{x\in B_1:x+\alpha(z-x)\in A\}|\le2|A\cap J_1|+4\varepsilon r_0&&\text{for }z\in J_2 .
\end{aligned}
\]
For (7.3): \(x+\alpha(y)\) runs through \(B_1+\alpha(y)\), which is \(J_1\) shifted by at most \(\varepsilon r_0\). For (7.4): if \(x\in B_1\), \(z\in J_2\), then \(|z-x-y_0|\le3r_0\), so \(x\mapsto x+\alpha(z-x)\) has derivative \(1-\alpha'(z-x)\ge1/2\) on \(B_1\), is injective there, and has values in \(J_1+[-\varepsilon r_0,\varepsilon r_0]\). Moreover \(B_1\times(B_2\setminus E)\) is disjoint from \(\mathcal S\), so \(|B_2\setminus E|\le\varepsilon r_0/2\) and \(|B_2\cap E|\ge r_0\).

Extend \(\xi,\eta,\zeta\) by the value \(0\) to all of \(\mathbb R\). On \(\mathcal S\) we still have \(\xi(x+\alpha(y))+\eta(x+y)+\zeta(x)=0\).

**From now on a level \(j\) is fixed**, and \(u=\xi_j\), \(v=\eta_j\), \(w=\zeta_j:\mathbb R\to\Gamma_j\). We write \(D_ru(z)=u(z+r)-u(z)\) and define for \(r\in\mathbb R\)
\[
U(r)=\frac{|\{z\in J_1:D_ru(z)\ne0\}|}{2r_0},\qquad V(r)=\frac{|\{z\in J_2:D_rv(z)\ne0\}|}{4r_0},\qquad W(r)=\frac{|\{x\in B_1:D_rw(x)\ne0\}|}{2r_0} .
\]
All constants below are independent of \(j\). As in the proof of Lemma H, \(U(r)\to0\) as \(r\to0\); this convergence need not be uniform in \(j\).

(7.5) If \(|r|\le\varepsilon r_0\), then by (7.2) each of the three conditions \((x,y)\in\mathcal S\), \((x+r,y)\in\mathcal S\), \((x,y+r)\in\mathcal S\) fails only on a set of measure at most \(\varepsilon r_0^2\) in \(\{|x-x_0|\le3r_0,|y-y_0|\le3r_0\}\).

### 7.3 Six claims

**Claim 1 (flatness).** Let \(|r|\le\varepsilon r_0\) and suppose \(U(r')\le\delta\) for all \(|r'|\le C_0r^2\). Then \(V(r)\le2\delta+\varepsilon\).

*Proof.* Let \(A_2=\{z\in J_2:D_rv(z)\ne0\}\). We estimate the measure of \(A_2\times B_1\). For \((z,x)\in A_2\times B_1\) put \(y=z-x\), so \(|y-y_0|\le3r_0\). Outside a set of measure at most \(2\varepsilon r_0^2\) the points \((x,y),(x,y+r)\) are in \(\mathcal S\). Then \(y,y+r\in E\), and the difference of the two equations gives \(v(x+y+r)-v(x+y)=u(x+\alpha(y))-u(x+\alpha(y+r))\). As \(z=x+y\in A_2\), we get \(D_{r'}u(x+\alpha(y))\ne0\) with \(r'=\alpha(y+r)-\alpha(y)\), \(|r'|\le C_0r^2\). For fixed \(y\) the set of all \(x\in B_1\) with this property has measure at most \(2r_0\delta+\varepsilon r_0\) by (7.3). As \(y\) runs through an interval of length \(6r_0\), \(2r_0|A_2|\le2\varepsilon r_0^2+6r_0(2r_0\delta+\varepsilon r_0)\). So \(|A_2|\le(6\delta+4\varepsilon)r_0\) and \(V(r)\le\frac32\delta+\varepsilon\). \(\square\)

**Claim 2.** Let \(|r|\le\varepsilon r_0\). Then \(|\{(x,y)\in B_1\times B_2:\ y\notin E\text{ or }D_ru(x+\alpha(y))+D_rw(x)\ne0\}|\le(8V(r)+2\varepsilon)r_0^2\).

*Proof.* If \((x,y)\) and \((x+r,y)\) are in \(\mathcal S\), subtracting the two equations gives
\[
(7.6)\qquad D_ru(x+\alpha(y))+D_rv(x+y)+D_rw(x)=0 .
\]
The set of all \((x,y)\in B_1\times B_2\) for which one of the two points is not in \(\mathcal S\) has measure at most \(2\varepsilon r_0^2\), and \(D_rv(x+y)\ne0\) holds on a set of measure at most \(|B_1|\cdot4r_0V(r)=8V(r)r_0^2\), since \(x+y\in J_2\). \(\square\)

**Claim 3.** Let \(|r|\le\varepsilon r_0\). Then \(W(r)\le U(r)+2V(r)+\varepsilon\).

*Proof.* Let \(A_3=\{x\in B_1:D_rw(x)\ne0\}\). For \((x,y)\in A_3\times B_2\) outside the exceptional set of Claim 2, \(D_ru(x+\alpha(y))\ne0\). By (7.3), \(2r_0|A_3|\le(8V(r)+2\varepsilon)r_0^2+2r_0(2r_0U(r)+\varepsilon r_0)\), i.e. \(4W(r)\le8V(r)+4U(r)+4\varepsilon\). \(\square\)

**Claim 4 (gap).** Let \(|r|\le\varepsilon r_0\), \(U(r)\le1/16\), \(W(r)\le1/8\). Then \(V(r)\le\varepsilon\).

*Proof.* Let \(z\in J_2\) with \(D_rv(z)\ne0\). For \(x\in B_1\) put \(y=z-x\). If \((x,y),(x+r,y)\in\mathcal S\), then (7.6) shows \(D_ru(x+\alpha(z-x))\ne0\) or \(D_rw(x)\ne0\). By (7.4) the set of all \(x\in B_1\) for which one of these two happens has measure at most \(4r_0U(r)+4\varepsilon r_0+2r_0W(r)\le r_0\). Since \(|B_1|=2r_0\), for a set of \(x\in B_1\) of measure at least \(r_0\) one of the points \((x,z-x),(x+r,z-x)\) is not in \(\mathcal S\). Integrating over \(z\) we get \(r_0\cdot4r_0V(r)\le2\varepsilon r_0^2\). \(\square\)

**Claim 5 (use of the Rajchman property).** There is \(t_*\in(0,\varepsilon r_0]\), depending on \(\varepsilon,r_0,y_0,\alpha,E\) but not on \(j\), with the following property. If \(|r|\le\varepsilon r_0\), and if \(D_ru(x+\alpha(y))+D_rw(x)=0\) and \(y\in E\) hold for all \((x,y)\in B_1\times B_2\) outside a set of measure at most \(\kappa r_0^2\), then for all \(|t|\le t_*\)
\[
|\{z\in J_1:D_ru(z+t)\ne D_ru(z)\}|\le(8\kappa+25\varepsilon)r_0 .
\]

*Proof.* Let \(\nu\) be the image of the normalised Lebesgue measure of \(B_2\cap E\) under \(y\mapsto\alpha(y)-a_0\). It is a probability measure on \([-\varepsilon r_0,\varepsilon r_0]\), and by (7.b) \(\widehat\nu(\xi)=\int e(-\xi s)\,d\nu(s)\to0\) as \(|\xi|\to\infty\). Choose \(R_*\ge1\) with \(|\widehat\nu(\xi)|^2\le1/2\) for \(|\xi|\ge R_*\), and \(t_*=\min\{\varepsilon r_0,\varepsilon^{1/2}/(12R_*)\}\).

Write \(K=D_ru\). For \(z=x+a_0\in J_1\) let \(\kappa(z)\) be the \(\nu\)-measure of the set of all \(s\) with \(K(z+s)\ne-D_rw(z-a_0)\). Since \(|B_2\cap E|\ge r_0\), \(\int_{J_1}\kappa(z)\,dz\le\kappa r_0\). So
\[
\int_{J_1}(\nu\times\nu)\{(s,s'):K(z+s)\ne K(z+s')\}\,dz\le2\kappa r_0 .
\]
Let \(J_1^*=J_1+[-2\varepsilon r_0,2\varepsilon r_0]\), \(|J_1^*|\le3r_0\), and for \(\gamma\in\Gamma_j\) let \(\phi_\gamma\) be the indicator function of \(\{z\in J_1^*:K(z)=\gamma\}\). For all real \(z_1,z_2\) we have \(\sum_\gamma|\phi_\gamma(z_1)-\phi_\gamma(z_2)|^2\le2\), with the value \(2\cdot1_{\{K(z_1)\ne K(z_2)\}}\) if \(z_1,z_2\in J_1^*\). Let
\[
Q=\sum_\gamma\int_{\mathbb R}\iint|\phi_\gamma(z+s)-\phi_\gamma(z+s')|^2\,d\nu(s)\,d\nu(s')\,dz .
\]
The \(z\in J_1\) contribute at most \(4\kappa r_0\). For \(z\notin J_1\) the integrand vanishes unless \(z\in J_1+[-3\varepsilon r_0,3\varepsilon r_0]\); these \(z\) contribute at most \(2\cdot6\varepsilon r_0\). So \(Q\le(4\kappa+12\varepsilon)r_0\). By Plancherel's theorem and \(\iint|e(\xi s)-e(\xi s')|^2d\nu(s)d\nu(s')=2(1-|\widehat\nu(\xi)|^2)\),
\[
Q=\sum_\gamma\int|\widehat{\phi_\gamma}(\xi)|^2\,2(1-|\widehat\nu(\xi)|^2)\,d\xi\ge\sum_\gamma\int_{|\xi|\ge R_*}|\widehat{\phi_\gamma}(\xi)|^2\,d\xi .
\]
Therefore, for \(|t|\le t_*\),
\[
\sum_\gamma\int|\phi_\gamma(z+t)-\phi_\gamma(z)|^2\,dz=\sum_\gamma\int|\widehat{\phi_\gamma}(\xi)|^2|e(\xi t)-1|^2\,d\xi\le4Q+(2\pi R_*t_*)^2\sum_\gamma\|\phi_\gamma\|_2^2\le4Q+\varepsilon r_0,
\]
because \(\sum_\gamma\|\phi_\gamma\|_2^2=|J_1^*|\le3r_0\) and \(3(2\pi/12)^2<1\). The left side is at least \(2|\{z\in J_1:K(z+t)\ne K(z)\}|\), since \(z,z+t\in J_1^*\) for \(z\in J_1\). So the measure in question is at most \(2Q+\varepsilon r_0/2\le(8\kappa+25\varepsilon)r_0\). \(\square\)

**Claim 6.** Let \(0<\rho_1\le t_*\) and \(\kappa_1\ge0\), and suppose that \(|\{z\in J_1:D_ru(z+t)\ne D_ru(z)\}|\le2r_0\kappa_1\) for all \(|r|,|t|\le\rho_1\). Then \(U(r)\le448\kappa_1+\varepsilon\) for all \(|r|\le\rho_1/2\).

*Proof.* For \(z\in J_1\) put \(h_z(r)=u(z+r)-u(z)\), and let \(p(z)\) be the proportion of the pairs \((r,t)\in[-\rho_1,\rho_1]^2\) with \(h_z(r+t)\ne h_z(r)+h_z(t)\). As \(h_z(r+t)-h_z(r)-h_z(t)=D_ru(z+t)-D_ru(z)\), the mean value of \(p(z)\) over \(J_1\) is at most \(\kappa_1\). If \(p(z)\le1/100\), Lemma H shows that the proportion of the \(r\in[-\rho_1/2,\rho_1/2]\) with \(u(z+r)\ne u(z)\) is at most \(12p(z)\). The \(z\) with \(p(z)>1/100\) form a proportion of at most \(100\kappa_1\) of \(J_1\). So the mean value of \(U(r)\) over \(|r|\le\rho_1/2\) is at most \(112\kappa_1\).

Let \(|r|\le\rho_1/2\). The numbers \(r_1\) with \(|r_1|\le\rho_1/2\) and \(|r-r_1|\le\rho_1/2\) form an interval of length at least \(\rho_1/2\). For such \(r_1\) we have \(U(r)\le U(r_1)+U(r-r_1)+|r_1|/(2r_0)\): if \(u(z+r)\ne u(z)\), then \(u(z+r_1)\ne u(z)\), or \(u(z'+(r-r_1))\ne u(z')\) with \(z'=z+r_1\in J_1+r_1\). The mean values of \(U(r_1)\) and of \(U(r-r_1)\) over this interval are at most \(224\kappa_1\) each, and \(|r_1|/(2r_0)\le\varepsilon\). \(\square\)

### 7.4 The bootstrap

Let \(\rho_*=\min\{1/(64C_0),t_*/4\}\); **it does not depend on \(j\)**. We claim
\[
(7.7)\qquad \sup_{|r|\le\rho_*}U(r)\le\delta_0 .
\]
Since \(U(r)\to0\) as \(r\to0\), there is \(\rho\in(0,\rho_*]\) with \(\sup_{|r|\le\rho}U(r)\le\delta_0\). It is enough to show that for each such \(\rho\) the same estimate holds with \(\min\{2\rho,\rho_*\}\) in place of \(\rho\), because then (7.7) follows after finitely many steps.

So let \(\rho\le\rho_*\), \(\sup_{|r|\le\rho}U(r)\le\delta_0\), and \(\rho_1=\min\{(\rho/C_0)^{1/2},t_*\}\). For \(|r|\le\rho_1\) we have \(C_0r^2\le\rho\) and \(|r|\le\varepsilon r_0\).

* By Claim 1, \(V(r)\le2\delta_0+\varepsilon\) for \(|r|\le\rho_1\). So by Claim 2 the hypothesis of Claim 5 holds with \(\kappa=8V(r)+2\varepsilon\le16\delta_0+10\varepsilon\), and the hypothesis of Claim 6 holds with \(\kappa_1=4\kappa+13\varepsilon\le64\delta_0+53\varepsilon\). Hence \(U(r)\le448(64\delta_0+53\varepsilon)+\varepsilon<0.03<1/16\) for \(|r|\le\rho_1/2\).
* By Claim 3, \(W(r)\le0.03+2(2\delta_0+\varepsilon)+\varepsilon<1/8\) for \(|r|\le\rho_1/2\).
* By Claim 4, \(V(r)\le\varepsilon\) for \(|r|\le\rho_1/2\).
* We use Claims 2, 5, 6 once more, now for \(|r|\le\rho_1/2\) and with \(V(r)\le\varepsilon\): \(\kappa=10\varepsilon\), \(\kappa_1=53\varepsilon\), and \(U(r)\le448\cdot53\varepsilon+\varepsilon<24000\,\varepsilon<\delta_0\) for \(|r|\le\rho_1/4\).

Finally \(\rho_1/4\ge\min\{2\rho,\rho_*\}\): indeed \((\rho/C_0)^{1/2}/4\ge2\rho\) is equivalent to \(\rho\le1/(64C_0)\), and \(t_*/4\ge\rho_*\). This proves (7.7).

### 7.5 End of the proof of Proposition R

By (7.2) there is \(y\in B_2\cap E\) such that \((x,y)\in\mathcal S\) for all \(x\in B_1\) outside a set of measure at most \(\varepsilon r_0^2/|B_2\cap E|\le\varepsilon r_0\). As \((x,y)\in\mathcal S\) requires \(x+\alpha(y)\in X_1\), and \(|\alpha(y)-a_0|\le\varepsilon r_0\), we get \(|J_1\setminus X_1|\le2\varepsilon r_0\).

Divide \(J_1\) into \(m=\lceil2r_0/\rho_*\rceil\) intervals \(J'\) of equal length \(\rho'=2r_0/m\le\rho_*\). By (7.7), for each \(j\),
\[
\sum_{J'}|\{(z,z')\in J'\times J':\xi_j(z)\ne\xi_j(z')\}|\le\int_{|r|\le\rho'}2r_0U(r)\,dr\le4r_0\rho'\delta_0=2m\rho'^2\delta_0,\qquad\sum_{J'}|J'\setminus X_1|\le2\varepsilon r_0=\varepsilon m\rho' .
\]
So for each \(j\) there is an interval \(J'=J'(j)\) with
\[
\rho'^{-2}|\{(z,z')\in J'\times J':\xi_j(z)\ne\xi_j(z')\}|+\rho'^{-1}|J'\setminus X_1|\le2\delta_0+\varepsilon<1/8 .
\]
As in the proof of Lemma H there is a value \(\gamma_j\in\Gamma_j\) taken by \(\xi_j\) on a subset of \(J'\) of measure at least \(\frac78\rho'\); hence \(|\{z\in J'\cap X_1:\xi_j(z)=\gamma_j\}|\ge\frac34\rho'\). **The number \(m\) does not depend on \(j\)**, so one and the same interval \(J'\) occurs for all \(j\) in an infinite set \(\mathcal N'\). For \(j<j'\) in \(\mathcal N'\) the sets \(\{z\in J'\cap X_1:\xi_j(z)=\gamma_j\}\) and \(\{z\in J'\cap X_1:\xi_{j'}(z)=\gamma_{j'}\}\) intersect, so \(\gamma_j\) is the image of \(\gamma_{j'}\) in \(\Gamma_j\). So there is \(\gamma\in\Xi\) with coordinates \(\gamma_j\) for \(j\in\mathcal N'\). The sets \(\{z\in J'\cap X_1:\xi_j(z)=\gamma_j\}\), \(j\in\mathcal N'\), decrease, each of them has measure at least \(\frac34\rho'\), and their intersection is \(\{z\in J'\cap X_1:\xi(z)=\gamma\}\). So this set has measure at least \(\frac34\rho'>0\). \(\square\)

## 8. End of the proof

### 8.1 Measurable enumeration of atoms

**Lemma 8.1.** Let \(\Gamma_1\leftarrow\Gamma_2\leftarrow\cdots\) and \(\Xi\) be as in Section 5. For \(x\in\mathbb R\) let \(a_x\) be a finite Borel measure on \(\Xi\) such that \(x\mapsto a_x(Z)\) is measurable for every cell \(Z\). Then there are measurable sets \(D_k\subset\mathbb R\) and measurable maps \(\xi_k:D_k\to\Xi\), \(k=1,2,\dots\), such that for all \(x\in\mathbb R\)
\[
\{\xi\in\Xi:a_x(\{\xi\})>0\}=\{\xi_k(x):k\ge1,\ x\in D_k\} .
\]

*Proof.* Fix \(m\in\mathbb N\) and let \(Q_m(x)=\{\xi:a_x(\{\xi\})\ge1/m\}\). This is a finite set. Let \(Z\) be a cell of level \(j\), and for \(i\ge j\) let \(T_i(x)\) be the set of all cells of level \(i\) that are contained in \(Z\) and have \(a_x\)-measure at least \(1/m\). We claim
\[
(8.1)\qquad Q_m(x)\cap Z\ne\emptyset\iff T_i(x)\ne\emptyset\ \text{ for all }i\ge j .
\]
"\(\Rightarrow\)" is clear. Suppose that \(T_i(x)\ne\emptyset\) for all \(i\ge j\). Each \(T_i(x)\) is finite, and the cell of level \(i\) that contains a given cell from \(T_{i+1}(x)\) belongs to \(T_i(x)\). So by König's lemma there are cells \(Z_i\in T_i(x)\), \(i\ge j\), with \(Z_{i+1}\subset Z_i\). The intersection of the \(Z_i\) consists of one point \(\xi\in\Xi\), and \(a_x(\{\xi\})=\lim a_x(Z_i)\ge1/m\). This proves (8.1). By (8.1) the set of all \(x\) for which \(Q_m(x)\) meets \(Z\) is measurable: it is a countable intersection of countable unions of sets \(\{x:a_x(Z')\ge1/m\}\).

Fix an enumeration of each \(\Gamma_j\). For \(x\in D=\{x:Q_m(x)\ne\emptyset\}\) we define \(\xi(x)\in\Xi\) as follows. \(p_1(\xi(x))\) is the first \(\gamma\in\Gamma_1\) such that \(p_1^{-1}(\gamma)\) meets \(Q_m(x)\); if \(p_j(\xi(x))\) is defined, then \(p_{j+1}(\xi(x))\) is the first \(\gamma\in\Gamma_{j+1}\) such that \(\pi_j(\gamma)=p_j(\xi(x))\) and \(p_{j+1}^{-1}(\gamma)\) meets \(Q_m(x)\). The map \(\xi:D\to\Xi\) is measurable. The cells of all levels that contain \(\xi(x)\) meet the finite set \(Q_m(x)\), and their intersection is \(\{\xi(x)\}\); so \(\xi(x)\in Q_m(x)\). For \(x\in D\) we now replace \(a_x\) by \(a_x-a_x(\{\xi(x)\})\delta_{\xi(x)}\). This is again a measurable family, because \(a_x(\{\xi(x)\})=\lim_ja_x\big(p_j^{-1}(p_j(\xi(x)))\big)\) is a measurable function of \(x\). The new set \(Q_m(x)\) is the old one without \(\xi(x)\). Repeating this, we obtain countably many measurable maps that enumerate the points of \(Q_m(x)\) for every \(x\). We do this for all \(m\). \(\square\)

### 8.2 Conclusion

Let \(f,g,h,s_j,\Gamma_j,\Xi,a_x,b_x,c_x,\lambda_{x,y}\) be as in Section 5. Since \(\iint_{\mathbb R\times E}\lambda_{f,g,h}\,dx\,dy=\Lambda(f,g,h)\ne0\), there is by Lemma 5.2 a measurable set \(\mathcal S_0\subset\mathbb R\times E\) of positive measure such that for all \((x,y)\in\mathcal S_0\) the complex measure \(\lambda_{x,y}\) exists, has the properties stated in Lemma 5.2, and \(\lambda_{x,y}(\Xi^2)=\lambda_{f,g,h}(x,y)\ne0\). In particular \(\lambda_{x,y}\ne0\). The groups \(\Gamma_j\) are countable and torsion free, so Proposition F applies and yields:

> for every \((x,y)\in\mathcal S_0\) there are \(\xi,\eta\in\Xi\) with \(a_{x+\alpha(y)}(\{\xi\})>0\), \(b_{x+y}(\{\eta\})>0\) and \(c_x(\{-\xi-\eta\})>0\).

Let \(\xi_k:D_k\to\Xi\), \(\eta_l:D'_l\to\Xi\), \(\zeta_m:D''_m\to\Xi\) be the maps that Lemma 8.1 gives for the families \((a_x)\), \((b_x)\), \((c_x)\). Then \(\mathcal S_0\) is contained in the union of the countably many measurable sets
\[
\mathcal S_{klm}=\{(x,y)\in\mathbb R\times E:x+\alpha(y)\in D_k,\ x+y\in D'_l,\ x\in D''_m,\ \xi_k(x+\alpha(y))+\eta_l(x+y)+\zeta_m(x)=0\} .
\]
So one of these sets has positive measure. The hypotheses of Section 7 are satisfied: (7.a) holds by (1.2) and the choice of \(J_0\), and (7.b) is property (R) with \(\psi=1_F\) and \(\eta=0\). By Proposition R there is \(\gamma\in\Xi\) such that \(X=\{x\in D_k:\xi_k(x)=\gamma\}\) has positive measure. For \(x\in X\) we have \(a_x(\{\gamma\})>0\). So
\[
\delta:=\int_Xa_x(\{\gamma\})\,dx>0 .
\]
For every \(j\) let \(\gamma_j=p_j(\gamma)\in\Gamma_j\subset\Xi_{s_j}\). By (5.3)
\[
\omega(s_j)^2\ge\|P_{s_j,\gamma_j}f\|^2=\int[f_{\gamma_j}^{(j)},f_{\gamma_j}^{(j)}]\,dx=\int a_x\big(p_j^{-1}(\gamma_j)\big)\,dx\ge\int_Xa_x(\{\gamma\})\,dx=\delta .
\]
This contradicts \(\omega(s_j)\to0\) (Proposition 4.5). So the assumption made in Section 4.3 is false, that is, \(1_E\) is good. This proves Theorem 1', and by Section 1.2 it proves Theorem 1. \(\blacksquare\)

## 9. What this does and does not settle

* The statement that was given is proved in full: for \(w=\tau1_E\), \(E=\{\tau\ne0,\ \alpha'=0\}\), the necessary condition \((*)\) is sufficient for the global decay (0.1), (0.2), and hence for (D) and (K). By Corollary 2 the conditions \((*)\), (0.1), (D), (K) are equivalent for this \(w\).
* The proof uses less than \(\alpha\in C^\infty\) and \(\tau\in C_c^\infty\): only that \(\alpha\) is \(C^1\), that \(\alpha'=0\) on \(E\), that \(|\alpha(y)-\alpha(y')|\le C_0|y-y'|^2\) for \(y\in E\) and \(y'\) near \(\overline E\), and that \(\tau\) is bounded, measurable, with compact support and \(\tau\ne0\) on \(E\). (In Section 1.2 one then approximates \(\tau1_E\) in \(L^2\) by trigonometric polynomials times \(1_E\).)
* There is no rate. The proof is by contradiction and uses an ultrafilter. It gives no bound for the speed of the decay in (0.1), (0.2) in terms of the speed of the decay in \((*)\).
* It says nothing about the part of \(T_\tau\) that comes from the set \(\{\alpha'\ne0\}\). So it does not by itself answer Bourgain's question for \(T_\tau\). It is also not discussed in general for which \(\alpha\) and \(\tau\) the condition \((*)\) holds; the Appendix gives one example with \(|E|>0\).
* (0.2) alone does not imply \((*)\). Let \(\alpha=c\) on an interval that contains \(\operatorname{supp}\tau\). Then \(T_w(f,g)(x)=f(x+c)\int g(x+y)\tau(y)\,dy\) satisfies (0.2), since the second factor is at most \(\|g\|\big(\int_{|\xi|\ge N}|\widehat\tau(-\xi)|^2d\xi\big)^{1/2}\) if \(\widehat g=0\) on \((-N,N)\). But \((*)\) fails: choose a real \(k\) with \(\int\tau(y)e(ky)\,dy\ne0\); for \(\lambda=m-k\) the integral in \((*)\) has the absolute value \(|\int\tau(y)e(ky)\,dy|>0\) for every \(m\).

## 10. Delicate steps

These are the points at which a reader should look first.

1. **Section 7.4 (bootstrap for Proposition R).** The constants \(\delta_0,\varepsilon\) are absolute; the box (that is, \(r_0\)), then \(R_*\) and \(t_*\), are chosen before the level \(j\); only the starting scale \(\rho\) depends on \(j\). The gain is Claim 4 (gap): once \(V(r)\le2\delta_0+\varepsilon\) is known, \(V(r)\) is in fact at most \(\varepsilon\), so that errors do not accumulate.
2. **Sections 6.3–6.6 (Proposition F).** All constants must be independent of the level \(j\). This is why the masses are compared at all levels at the same time (6.4), and why one passes to the fibre of a single point \(\xi_*\) (6.5). Torsion freeness is used in 6.6.
3. **Lemma 3.4(ii), Lemma 2.3(c), inequality (5.6).** The distribution of the pair \((x+\alpha(y),x)\), \((x,y)\in\mathbb R\times E\), need not be absolutely continuous. One needs bounded functions and the Rajchman property (R). Therefore Lemma 3.2 (\(P_s\) preserves sup bounds) is needed, and in Lemma 5.1(c) the inequality (5.6) is first proved for bounded approximations and then extended by almost everywhere convergence, not by convergence in \(L^1\).
4. **Lemma 4.3 (existence of an extremizer).** The diagonal sequence is bounded only in \(L^2\). Lemma 4.2 (truncation) repairs this, again by (R).
5. **Lemma 4.4 and Proposition 4.5** (dichotomy, and the step \(s\mapsto s^{1/2}\)).

## 11. What is new and what is due to others

* The problem and the operator are from J. Bourgain's paper (J. Anal. Math. 50 (1988), 169–181), which I know only through a quotation. The condition \((*)\) and the remark that it is necessary for (K) were given to me together with the statement.
* Quoted theorems:
  * T. Tao, *Product set estimates for non-commutative groups*, arXiv:math/0601431v3 (26 Oct 2011), Theorem 5.2 (Balog–Szemerédi–Gowers theorem);
  * G. Petridis, *New proofs of Plünnecke-type estimates for product sets in groups*, arXiv:1101.3507v3 (24 Jun 2011), Theorem 1.2 (Plünnecke–Ruzsa inequality, there attributed to Ruzsa);
  * B. Green and I. Z. Ruzsa, *Freiman's theorem in an arbitrary abelian group*, arXiv:math/0505198v2 (7 Feb 2006), Theorem 1.1 (for torsion free groups this is Freiman's theorem).

  I read the statements in these arXiv versions. According to Crossref the three papers have appeared in Combinatorica 28 (2008), 547–594, Combinatorica 32 (2012), 721–733, and J. London Math. Soc. 75 (2007), 163–175; I have not compared the journal versions. All three theorems are used only in Lemma 6.1. No unrefereed text is used.
* Standard facts used without reference: Banach–Alaoglu, Plancherel, Riemann–Lebesgue, Weierstrass approximation, Arzelà–Ascoli, Lebesgue differentiation, Kolmogorov's extension theorem for countable spaces, convergence of uniformly integrable martingales, König's lemma.
* The general scheme (van der Corput's inequality, reduction to almost periodic components, local analysis of their spectra) is that of the structure theory of multiple ergodic averages; no theorem from there is used. I have not found the lemmas of Sections 3–5, Proposition F and Proposition R in the literature, but I have not made a systematic search for them.

## Appendix. An example with \(|E|>0\) in which \((*)\) holds

The Appendix is not used in the proof of Theorem 1. It shows that Theorem 1 is not void, and that it applies to sets \(E\) without interior points on which \(\alpha\) is not locally constant.

**Proposition A.** There are \(\alpha\in C^\infty(\mathbb R)\) and \(\tau\in C_c^\infty(\mathbb R)\) such that \((*)\) holds, \(E=\{\tau\ne0,\ \alpha'=0\}\) is a compact set without interior points, \(|E|=2/3\), and \(\alpha\) is not constant on \(E\cap J\) for any open interval \(J\) that meets \(E\).

*Proof.* For \(k\ge1\) let \(N_k=2^k\), \(M_k=N_1N_2\cdots N_k=2^{k(k+1)/2}\), \(M_0=1\), \(g_k=4^{-k}/(M_{k-1}(N_k-1))\), and for \(k\ge0\) let \(\ell_k=M_{k+1}^{-(k+1)}\).

*The set \(E\).* Let \(E_0=[0,1]\). If \(E_{k-1}\) is a union of \(M_{k-1}\) disjoint compact intervals of equal length, we remove from each of them \(N_k-1\) open intervals of length \(g_k\) (the gaps of stage \(k\)) in such a way that \(N_k\) compact intervals of equal length remain. Let \(E_k\) be the union of the \(M_k\) remaining intervals (the intervals of stage \(k\)). Then \(|E_k|=|E_{k-1}|-4^{-k}\ge2/3\), so the construction can be continued, and the intervals of stage \(k\) have length at most \(1/M_k\). Let \(E=\bigcap_kE_k\). This is a compact set without interior points, and \(|E|=2/3\).

*The function \(\alpha\).* Let \(\chi:\mathbb R\to[0,1]\) be smooth with \(\chi=0\) on \((-\infty,0]\), \(\chi=1\) on \([1,\infty)\) and \(\chi'>0\) on \((0,1)\). Let \(U_I\), where \(I\) runs through the intervals of all stages \(k\ge1\), be independent random variables, uniformly distributed in \([0,1]\). Let \(\varphi_k:[0,1]\to[0,1]\) be equal to \(U_I\) on each interval \(I\) of stage \(k\), and let \(\varphi_k(y)=U_I+(U_{I'}-U_I)\,\chi((y-p)/g)\) on the component \((p,p+g)\) of \([0,1]\setminus E_k\) between two neighbouring intervals \(I\) (left) and \(I'\) (right) of stage \(k\). These components are gaps of stages at most \(k\), and \(g_1\ge g_2\ge\cdots\); so \(g\ge g_k\) and \(|\varphi_k^{(r)}|\le C_rg_k^{-r}\) for all \(r\ge0\). Put
\[
\alpha=\sum_{k\ge1}\ell_{k-1}\varphi_k\quad\text{on }[0,1],\qquad\alpha(y)=\alpha(0)+e^{1/y}\ (y<0),\qquad\alpha(y)=\alpha(1)+e^{-1/(y-1)}\ (y>1).
\]
As \(\ell_{k-1}=M_k^{-k}\) and \(g_k^{-1}\le4^kM_k\), we have \(\sum_k\ell_{k-1}g_k^{-r}\le\sum_k4^{kr}M_k^{r-k}<\infty\) for all \(r\). So \(\alpha\in C^\infty([0,1])\). All derivatives of \(\varphi_k\) vanish on \(E_k\), so all derivatives of \(\alpha\) vanish on \(E\), in particular at \(0\) and \(1\). Hence \(\alpha\in C^\infty(\mathbb R)\), and \(\alpha'\ne0\) outside \([0,1]\).

Let \((p,p+g)\) be a gap of stage \(k\). On it \(\varphi_i\) is constant for \(i<k\), so \(\alpha'(y)=g^{-1}\chi'((y-p)/g)\,Z\) with \(Z=\alpha(p+g)-\alpha(p)=\sum_{i\ge k}\ell_{i-1}(U_{I'_i}-U_{I_i})\), where \(I_i\) and \(I_i'\) are the intervals of stage \(i\) with right endpoint \(p\) and left endpoint \(p+g\). The distribution of \(Z\) has no atoms. So almost surely \(Z\ne0\) for all gaps. Then \(\{\alpha'=0\}=E\). Take \(\tau\in C_c^\infty(\mathbb R)\) with \(\tau=1\) on \([0,1]\); so \(E=\{\tau\ne0,\ \alpha'=0\}\). An open interval \(J\) that meets \(E\) contains an interval of some stage, hence both endpoints of some gap. So \(\alpha\) is not constant on \(E\cap J\).

*The condition \((*)\).* Let \(S(\xi,\eta)=\int_Ee(\xi\alpha(y)+\eta y)\,dy\). The integral in \((*)\) is \(S(\lambda,m-\lambda)\), and \(|\lambda|+|m-\lambda|\ge|m|\). So it is enough to show that almost surely \(S(\xi,\eta)\to0\) as \(|\xi|+|\eta|\to\infty\).

(a) *The region \(|\xi|\le|\eta|\).* Here \(\xi\alpha(y)+\eta y=\eta(y+c\,\alpha(y))\) with \(|c|\le1\). Let \(\varepsilon>0\) and choose \(F\in C_c^1\) with support in the open set \(\{|\alpha'|<1/2\}\supset E\) and \(\|F-1_E\|_{L^1}\le\varepsilon\). Integration by parts gives
\[
|S(\xi,\eta)|\le\varepsilon+\Big|\int F(y)\,e(\eta(y+c\,\alpha(y)))\,dy\Big|\le\varepsilon+\frac1{2\pi|\eta|}\int\Big|\Big(\frac{F}{1+c\,\alpha'}\Big)'\Big|\,dy\le\varepsilon+\frac{C(F,\alpha)}{|\eta|} .
\]

(b) *The region \(|\eta|\le|\xi|\).* For \(k\ge1\) let \(R_k\) be the set of all \((\xi,\eta)\) with \(k/\ell_{k-1}\le|\xi|\le(k+1)/\ell_k\) and \(|\eta|\le|\xi|\). These sets cover all \((\xi,\eta)\) with \(|\eta|\le|\xi|\) and \(|\xi|\ge1/\ell_0\). Let \((\xi,\eta)\in R_k\). For \(y\in E\cap I\), \(I\) an interval of stage \(k\), the number \(\alpha(y)-\ell_{k-1}U_I\) depends only on random variables of stages different from \(k\). So
\[
S(\xi,\eta)=\sum_{I}e(\xi\ell_{k-1}U_I)\,Y_I,\qquad|Y_I|\le1/M_k,
\]
where \(I\) runs through the \(M_k\) intervals of stage \(k\) and the \(Y_I\) depend only on random variables of stages different from \(k\). We fix the values of the latter. The conditional expectation of \(S(\xi,\eta)\) is at most \(|\int_0^1e(\xi\ell_{k-1}u)\,du|\le1/(\pi|\xi|\ell_{k-1})\le1/k\). By Hoeffding's inequality, applied to the real and to the imaginary part, \(S(\xi,\eta)\) differs from its conditional expectation by more than \(2/k\) with probability at most \(4\exp(-M_k/(2k^2))\).

Let \(G_k\) be a maximal subset of \(R_k\) whose points have mutual distances at least \(1/k\). It has at most \(C(k^2/\ell_k)^2\) elements, and \(\log(1/\ell_k)=(k+1)\log M_{k+1}=O(k^3)\), while \(M_k=2^{k(k+1)/2}\). So \(\sum_k|G_k|\cdot4\exp(-M_k/(2k^2))<\infty\). By the Borel–Cantelli lemma, almost surely \(|S|\le3/k\) on \(G_k\) for all large \(k\). Since \(0\le\alpha\le1\) on \(E\), both partial derivatives of \(S\) are at most \(2\pi\) in absolute value. So almost surely \(|S|\le(3+4\pi)/k\) on \(R_k\) for all large \(k\). \(\square\)

