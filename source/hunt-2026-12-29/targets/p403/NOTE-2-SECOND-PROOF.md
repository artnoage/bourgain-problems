*Working note of 30 December 2026 by another AI agent (Grok Bot using Grok Build), which was given only the statement. The paper `papers/p403-bourgain-spencer-finite-range.pdf` follows this proof. Only names of files are changed here; the hash in the reports is that of the original file. Unrefereed, not checked by a human.*

# The Bourgain–Spencer expansion on \(\mathbb Z^d\) at every ellipticity contrast, for every stationary law with finite range of dependence

Written by an AI agent, 29–30 December 2026. Only the statement was given to me, not the proof that exists in the project. The scheme of Sections 4–6 is that of [H]; Section 11 says what is due to others and what is new.

**Verdict: RECONSTRUCTED.** The statement is proved for all stationary laws with finite range of dependence (Theorem 1, Corollary 3; Sections 1–7). Beyond what was asked, \(|p|^{2d-\eta}\) is replaced by \(|p|^{2d}\log(2+1/|p|)\) (Theorem 2; Sections 8, 9), and this order is attained for the fields \(a=1-\delta\beta\) with any non-constant i.i.d. scalar field \(0\le\beta\le1\) and any \(0<\delta\le\delta_0(d,\operatorname{Var}\beta)\) (Theorem 4; Section 10).

## 0. Setting and results

### 0.1 Setting and conventions

Let \(d\ge2\), \(0<\lambda\le1\), \(\rho\ge0\). Let \(a=(a(x))_{x\in\mathbb Z^d}\) be a random field of real symmetric \(d\times d\) matrices, \(\lambda\le a(x)\le1\), whose law is invariant under translations and such that \(a|_E\), \(a|_F\) are independent if \(\operatorname{dist}(E,F)>\rho\) (Euclidean distance). By induction \(a|_{E_1},\dots,a|_{E_n}\) are independent if the mutual distances are \(>\rho\). For i.i.d. \(a(x)\) take \(\rho=0\). If \(\lambda=1\) there is nothing to prove, so let \(\lambda<1\) and
\[
q:=1-\lambda\in(0,1),\qquad b(x):=1-a(x),\qquad 0\le b(x)\le q .
\]
The field is realised on the product space \(\Omega\) of all such fields. \(\mathcal F_V=\sigma(a(x):x\in V)\), and \(\|X\|_{L^m}=(\mathbb E|X|^m)^{1/m}\) for random numbers, vectors, matrices.

* \(|\cdot|\): Euclidean norm of vectors, operator norm of matrices. \(B(x,R)\): closed ball in \(\mathbb Z^d\). \(\mathcal H=\ell^2(\mathbb Z^d;\mathbb C^d)\), inner product linear in the second entry, basis \(\delta_xe_k\). \(\|\cdot\|\): norm of \(\mathcal H\) and operator norm.
* \(\hat g(p)=\sum_xe^{-ip\cdot x}g(x)\), \(p\in\mathbb T=(-\pi,\pi]^d\). A bounded operator \(R\) on \(\mathcal H\) commuting with translations is called a *multiplier*. The same letter denotes the operator, its symbol, \(\widehat{Rg}(p)=R(p)\hat g(p)\), and its kernel, \((Rg)(x)=\sum_yR(x-y)g(y)\).
* \(\xi_i(p)=e^{ip_i}-1\) is the symbol of \(\nabla_i\), \(\overline{\xi_i(p)}\) that of \(\nabla_i^*\). \(\Delta:=-\nabla^*\nabla\) has the symbol \(-|\xi(p)|^2=-\sum_i(2-2\cos p_i)\), and \(\frac2\pi|p|\le|\xi(p)|\le|p|\).
* \(K\) is the orthogonal projection of \(\mathcal H\) onto the closure of the gradients: \(K(p)=n(p)n(p)^*\), \(n=\xi/|\xi|\), \(p\ne0\). A field \(F\in\mathcal H\) is in \(\operatorname{Ran}K\) iff \(\xi_i\hat F_j=\xi_j\hat F_i\), i.e. iff \(F=\nabla u\) for some function \(u\) on \(\mathbb Z^d\).
* \(C,c>0\) are constants depending only on \(d,\lambda,\rho\) and on parameters shown as indices; they may change from line to line. Operator inequalities are between self-adjoint operators.
* A *random operator* is a weakly measurable, essentially bounded family of operators on \(\mathcal H\); its expectation is defined weakly. All random operators below are norm convergent series of products of \(b\) (or \(1_Vb\)) and deterministic operators; if only \(1_Vb\) occurs, they are \(\mathcal F_V\)-measurable. On \(\mathcal G=L^2(\Omega;\mathcal H)\) random operators act pointwise in \(\omega\); \(\mathcal H\subset\mathcal G\) are the constants, \(P=\mathbb E\) is the projection onto them, \(Q=1-P\). Deterministic operators commute with \(P\) and \(Q\), and \(PRP=(\mathbb ER)P\).

### 0.2 The averaged operator

For \(f\in\mathcal H\) the solution of \(\nabla^*(a\nabla u)=\nabla^*f\) has the gradient \(F=\nabla u\in\operatorname{Ran}K\) determined by \(K(aF-f)=0\), i.e. \(F=(1-Kb)^{-1}Kf\). Since \(\|KQb\|\le q<1\), we can define on \(\mathcal H\)
\[
\mathcal B:=1-\mathcal A,\qquad \mathcal A:=P\,b\,(1-KQb)^{-1}P=\sum_{j\ge0}\mathbb E\,[\,b(KQb)^j\,]. \tag{0.1}
\]
This is the operator of [B, (2.5)] (up to the overall sign of that series, a misprint) and of [BL, (1.4)].

*On the definition.* The relation \(\mathbb E[a\nabla u]=\mathcal B\,\mathbb E[\nabla u]\) alone determines only \(\mathcal B(p)\xi(p)\), because \(\mathbb E[\nabla u]\) runs through \(\operatorname{Ran}K\) (for \(g\in\operatorname{Ran}K\) take \(f=\mathcal Bg\)); if \(\mathcal B\) is self-adjoint, the block \((1-K(p))\mathcal B(p)(1-K(p))\) remains free. It must be fixed by a definition (otherwise it could be any bounded measurable function and the statement would be false). (0.1) is the usual definition, and the theorem is proved for the full matrix (0.1). For any other choice one still gets the expansion of \(\mathcal B(p)\xi(p)\), and this is all that is used in Corollary 3.

**Lemma 0.1.** \(\mathcal B\) is a multiplier, \(\lambda\le\mathcal B\le1\), \(\mathcal B(-p)=\overline{\mathcal B(p)}\), and \(\mathbb E[a\nabla u]=\mathcal B\,\mathbb E[\nabla u]\) for all \(f\in\mathcal H\).

*Proof.* Let \((\theta_y\omega)(x)=\omega(x-y)\), \((\tau_yg)(x)=g(x-y)\), \((U_yh)(\omega)=\tau_yh(\theta_y^{-1}\omega)\). \(U_y\) is unitary on \(\mathcal G\), commutes with \(b\), \(P\) and all multipliers, and equals \(\tau_y\) on \(\mathcal H\). So every operator \(P(\cdots)P\) formed from \(b\), \(P\) and multipliers by sums, products, inverses and limits is a multiplier (used below without comment). \(KQ\) is an orthogonal projection, hence \(b(1-KQb)^{-1}=b^{1/2}(1-b^{1/2}KQb^{1/2})^{-1}b^{1/2}\ge0\) and \(\mathcal A=\mathcal A^*\ge0\). For \(g\in\mathcal H\) let \(w=(1-KQb)^{-1}g-g\). Then \(w=KQb(g+w)\), so \(Pw=0\), \(KQw=w\) and \(KQa(g+w)=w-KQb(g+w)=0\). Hence
\[
\langle g,\mathcal Bg\rangle=\langle g,a(g+w)\rangle=\langle g+w,a(g+w)\rangle\ge\lambda(\|g\|^2+\|w\|^2).
\]
\(K,b,P\) preserve real fields, so \(\mathcal B\) has a real kernel. Let \(F=\nabla u\), \(g=PF\), \(w=QF\). Applying \(Q\) to \(F-KbF=Kf\) gives \(w=KQb(g+w)\), so \(g+w=(1-KQb)^{-1}g\) and \(\mathbb E[aF]=g-Pb(g+w)=\mathcal Bg\). ∎

### 0.3 Results

**Theorem 1.** There are real matrices \(B_\alpha\), \(|\alpha|<2d\), determined by the law of \(a\), such that for every \(\eta\in(0,1)\), with \(C_\eta=C(d,\lambda,\rho,\eta)\),
\[
\Big|\mathcal B(p)-\sum_{|\alpha|<2d}B_\alpha\,\xi(p)^\alpha\Big|\le C_\eta|p|^{2d-\eta}\qquad\text{for a.e. }p\in\mathbb T .
\]
(For \(\eta\ge1\) use the bound for \(\eta=\frac12\).)

**Theorem 2.** With the same \(B_\alpha\) and \(C=C(d,\lambda,\rho)\), the left side is at most \(C|p|^{2d}\log(2+1/|p|)\) for a.e. \(p\).

**Corollary 3.** On \(\varepsilon\mathbb Z^d\), \(0<\varepsilon\le1\), let \(\nabla_{\varepsilon,i}u(x)=\varepsilon^{-1}(u(x+\varepsilon e_i)-u(x))\), \(\Delta_\varepsilon=-\nabla_\varepsilon^*\nabla_\varepsilon\), \(\|f\|_\varepsilon^2=\varepsilon^d\sum_{x\in\varepsilon\mathbb Z^d}|f(x)|^2\), and let \(\nabla_\varepsilon^*(a(\cdot/\varepsilon)\nabla_\varepsilon u_\varepsilon)=\nabla_\varepsilon^*f\), \(\nabla_\varepsilon u_\varepsilon\in\ell^2\), for a given \(f\in\ell^2(\varepsilon\mathbb Z^d;\mathbb C^d)\). Let \(v_0,\dots,v_{2d-1}\), \(\nabla_\varepsilon v_m\in\ell^2\), be the solutions of the constant coefficient equations
\[
\nabla_\varepsilon^*B_0\nabla_\varepsilon v_0=\nabla_\varepsilon^*f,\qquad \nabla_\varepsilon^*B_0\nabla_\varepsilon v_m=-\nabla_\varepsilon^*\sum_{1\le|\alpha|\le m}B_\alpha\nabla_\varepsilon^\alpha\nabla_\varepsilon v_{m-|\alpha|}\quad(1\le m<2d). \tag{0.2}
\]
Then \(\big\|\mathbb E[\nabla_\varepsilon u_\varepsilon]-\sum_{m<2d}\varepsilon^m\nabla_\varepsilon v_m\big\|_\varepsilon\le C_\eta\,\varepsilon^{2d-\eta}\|(1-\Delta_\varepsilon)^df\|_\varepsilon\). Here \(C_\eta\varepsilon^{2d-\eta}\) may be replaced by \(C\varepsilon^{2d}\log(2+1/\varepsilon)\).

In this generality the logarithms in Theorem 2 and Corollary 3 cannot be removed, for any \(\lambda<1\): see Theorem 4 in Section 10.

Theorem 1 is proved in Sections 1–7, Corollary 3 in Section 7, Theorem 2 in Sections 8 and 9. Theorem 1 and the first bound in Corollary 3 do not depend on Sections 8–10.

**Plan.** For a length \(L\) split \(K=T_L+KS_L^2\), \(S_L=e^{L^2\Delta}\). The operator \(D_L=b(1-T_Lb)^{-1}\) is a random operator localised on scale \(L\); let \(W_L=D_L-\mathbb ED_L\). An exact expansion of \(\mathcal A\) in \(W_L\), due to Y. Hu [H], has terms with two and three factors \(W_L\), which are localised on scale \(L\) by independence, and a remainder that contains four factors \(W_L\) between smoothings on scale \(L\) (Sections 4, 5). In [H] the size of the smoothed \(W_L\) is found from the Gaussian law of the medium. Here it is found for every stationary law with finite range of dependence (Section 3): an exact formula expresses \(W_{L'}\) through \(W_L\) for \(L'>L\) (Lemma 2.3); independence makes the linear part of this formula small by the factor \((L/L')^{d/2}\) and the quadratic part is of second order; the iteration is started by the monotonicity of \(L\mapsto D_L\). Section 6 passes from the approximations at all scales to the expansion at \(p=0\). For Theorem 2 the loss \(L^\eta\) is removed by telescoping over all dyadic scales (Section 8), and the approximations at the scales \(L\) and \(2L\) are compared by an exact identity (Section 9). Section 10 is not used elsewhere.

## 1. The heat semigroup and local operators

For \(r\ge0\) let \(S_r:=e^{r^2\Delta}\), acting on each component. Then \(S_r(p)=e^{-r^2|\xi(p)|^2}\) and \(S_rS_{r'}=S_{\sqrt{r^2+r'^2}}\). As \(\Delta+2d\) has a nonnegative kernel, so has \(S_r\), and \(\sum_xS_r(x)=1\).

**Lemma 1.1.** Let \(t>0\), \(\tau=\max(1,\sqrt t)\). With \(C=C(d)\):
(a) \(\sum_xe^{2|x|/\tau}S_{\sqrt t}(x)^2\le C\tau^{-d}\); (b) \(\sum_xe^{|x|/(2\tau)}S_{\sqrt t}(x)\le C\); (c) \(\sum_x|x|e^{|x|/(2\tau)}|(\nabla_i\nabla_j^*S_{\sqrt t})(x)|\le C/\tau\).

*Proof.* Let \(k\) be the kernel of \(S_{\sqrt t}\) (then put \(\mu=0\)) or of \(\nabla_i\nabla_j^*S_{\sqrt t}\) (then \(\mu=2\)). Its symbol is a trigonometric polynomial times \(\exp(-t\sum_i(2-2\cos p_i))\), entire and \(2\pi\)-periodic in each variable. So \(k\) decays faster than every exponential, and \(e^{\alpha\cdot x}k(x)\) has the Fourier transform \(\hat k(p+i\alpha)\), \(\alpha\in\mathbb R^d\). Take \(\alpha\in\{-1/\tau,1/\tau\}^d\). Since \(\cosh s-1\le s^2\) for \(|s|\le1\), \(\operatorname{Re}(2-2\cos(p_i+i\alpha_i))=2-2\cos p_i\cosh\alpha_i\ge2-2\cos p_i-2\alpha_i^2\); so the exponential is at most \(e^{2td/\tau^2}e^{-t|\xi(p)|^2}\le e^{2d}e^{-4t|p|^2/\pi^2}\). Also \(|e^{\pm i(p_i+i\alpha_i)}-1|\le e(|\xi_i(p)|+1/\tau)\). By Parseval,
\[
\sum_xe^{2\alpha\cdot x}|k(x)|^2\le C\int_{\mathbb T}(|p|+1/\tau)^{2\mu}e^{-8t|p|^2/\pi^2}dp\le C\tau^{-2\mu-d}
\]
(by scaling for \(t\ge1\), trivially for \(t\le1\)). Summing over the \(2^d\) vectors \(\alpha\), \(\sum_xe^{2|x|/\tau}|k(x)|^2\le C\tau^{-2\mu-d}\). This contains (a); (b), (c) follow by Cauchy–Schwarz and \(\sum_x|x|^{2i}e^{-|x|/\tau}\le C\tau^{2i+d}\), \(i=0,1\). ∎

In particular, for \(L\ge1\) and \(\frac L4\le r\le L\) (so \(\frac L4\le\max(1,r)\le L\)),
\[
\sum_xe^{2|x|/L}S_r(x)^2\le CL^{-d},\qquad \sum_xe^{|x|/(2L)}S_r(x)\le C . \tag{1.1}
\]
For \(L\ge1\) put
\[
T_L:=K(1-S_L^2),\qquad T_L(p)=\xi(p)\xi(p)^*\int_0^{2L^2}e^{-t|\xi(p)|^2}dt . \tag{1.2}
\]
So \(T_L(p)\) is smooth on the torus, \(T_L(0)=0\), \(0\le T_L\le K\), and \(T_L\le T_{L'}\) for \(L\le L'\).

**Lemma 1.2.** There is \(C_1=C_1(d)\) with \(\|e^\varphi T_Le^{-\varphi}-T_L\|\le C_1\kappa\) for all \(L\ge1\), \(0\le\kappa\le\frac14\) and all bounded \(\varphi:\mathbb Z^d\to\mathbb R\) with \(|\varphi(x)-\varphi(y)|\le\kappa|x-y|/L\).

*Proof.* By (1.2) \(T_L\) has the kernel \(T_L(x)_{ij}=\int_0^{2L^2}(\nabla_i\nabla_j^*S_{\sqrt t})(x)\,dt\), and the operator in question has the kernel \((e^{\varphi(x)-\varphi(y)}-1)T_L(x-y)\), where \(|e^{\varphi(x)-\varphi(y)}-1|\le\frac\kappa L|x-y|e^{\kappa|x-y|/L}\). For \(t\le2L^2\) we have \(\tau\le\sqrt2L\), so \(\kappa/L\le1/(2\tau)\). By Schur's test and Lemma 1.1(c) the norm is at most \(C\frac\kappa L\int_0^{2L^2}\max(1,\sqrt t)^{-1}dt\le C_1\kappa\). ∎

Fix \(c_1:=\min\{\frac14,\lambda/(2C_1)\}\). A bounded function \(\varphi:\mathbb Z^d\to\mathbb R\) is *\(L\)-admissible* if \(|\varphi(x)-\varphi(y)|\le c_1|x-y|/L\). A bounded (deterministic or random) operator \(R\) on \(\mathcal H\) is *\(L\)-local with constant \(C_0\)* if \(\|e^\varphi Re^{-\varphi}\|\le C_0\) for all \(L\)-admissible \(\varphi\) (and every \(\omega\)). Sums, products, adjoints (use \(-\varphi\)) and expectations of \(L\)-local operators are \(L\)-local; \(L\)-local operators are \(L'\)-local with the same constant if \(L'\ge L\); multiplication by a bounded matrix function is \(L\)-local; \(T_L\) is \(L\)-local with constant \(1+C_1c_1\le2\). If \(0\le e(x)\le q\) are symmetric matrices, then \(\|e^\varphi T_Lee^{-\varphi}\|\le q(1+C_1c_1)\le1-\frac\lambda2\), and therefore
\[
(1-T_Le)^{-1}\ \text{ and }\ (1-eT_L)^{-1}\ \text{ are }L\text{-local with constant }2/\lambda. \tag{1.3}
\]

**Lemma 1.3.** Let \(L\ge1\), \(\frac L4\le r\le L\), \(s_x^k:=S_r\delta_xe_k\), and let \(R,R'\) be \(L\)-local with constant \(C_0\).
(i) \(\|1_ER1_F\|\le C_0e^{-c_1\operatorname{dist}(E,F)/L}\) for \(E,F\subset\mathbb Z^d\).
(ii) \(|\langle s_x^k,Rs_y^l\rangle|\le CC_0L^{-d}e^{-c_1|x-y|/L}\).
(iii) If \(B(x,R_0)\subset V\subset\mathbb Z^d\), then \(|\langle s^k_x,R\,1_{V^c}R's_y^l\rangle|\le CC_0^2L^{-d}e^{-c_1(R_0+|x-y|)/(2L)}\).
(iv) Let \(R\) be a multiplier with \(\|1_ER1_F\|\le C_0e^{-c_0\operatorname{dist}(E,F)/L}\) for all \(E,F\). Then its symbol is smooth on the torus, and \(\sup_p|\partial^\alpha R(p)|\le C'(C''L)^{|\alpha|}|\alpha|!\) for all \(\alpha\), where \(C',C''\) depend only on \(d,C_0,c_0\).

*Proof.* (i) Let \(\varphi=c_1\min(\operatorname{dist}(\cdot,E),N)/L\). Then \(1_ER1_F=1_E(e^{-\varphi}Re^\varphi)e^{-\varphi}1_F\). Let \(N\to\infty\).
(ii) By (1.1) \(\|e^{c_1|\cdot-x|/L}s_x^k\|\le CL^{-d/2}\). Let \(\varphi=c_1\min(|\cdot-x|,N)/L\), \(N\ge|x-y|\). Then \(\langle s_x^k,Rs_y^l\rangle=\langle e^\varphi s_x^k,(e^{-\varphi}Re^\varphi)e^{-\varphi}s_y^l\rangle\), and \(\varphi(z)\ge c_1(|x-y|-|z-y|)/L\) gives \(\|e^{-\varphi}s_y^l\|\le CL^{-d/2}e^{-c_1|x-y|/L}\).
(iii) With the same \(\varphi\), \(N\ge\max(R_0,|x-y|)\), the quantity is \(\langle e^\varphi R^*s_x^k,1_{V^c}e^{-\varphi}R's_y^l\rangle\). Here \(\|e^\varphi R^*s_x^k\|\le C_0\|e^\varphi s_x^k\|\le CC_0L^{-d/2}\). On \(V^c\), \(e^{-\varphi}\le e^{-c_1R_0/(2L)}e^{-\varphi/2}\), and \(\|e^{-\varphi/2}R's_y^l\|\le C_0\|e^{-\varphi/2}s_y^l\|\le CC_0L^{-d/2}e^{-c_1|x-y|/(2L)}\).
(iv) The kernel decays exponentially, so \(R(p)=\sum_xR(x)e^{-ip\cdot x}\) is smooth, and \(\partial^\alpha R(p)\) is the symbol of the operator \(R^{(\alpha)}\) with kernel \((-i(x-y))^\alpha R(x-y)\). Let \(Q_i=L(i+[0,1)^d)\cap\mathbb Z^d\), \(i\in\mathbb Z^d\). For \(x\in Q_i\), \(y\in Q_j\) write \(x_m-y_m=L(i_m-j_m)+x'_m-y'_m\) with \(x'_m,y'_m\in[0,L)\). Multiplication by \(x_m'\) from the left and by \(y'_m\) from the right has norm \(\le L\). So \(\|1_{Q_i}R^{(\alpha)}1_{Q_j}\|\le(L(|i-j|+2))^{|\alpha|}C_0e^{-c_0(|i-j|/\sqrt d-1)}\). With \(s^m\le m!(2/c)^me^{cs/2}\) for \(s=|i-j|+2\), \(c=c_0/\sqrt d\), and Schur's test for the blocks the claim follows. ∎

## 2. The operators \(D_L\) and a moment inequality

For \(L\ge1\), \(V\subset\mathbb Z^d\) let
\[
D_L:=b(1-T_Lb)^{-1}=(1-bT_L)^{-1}b,\quad D_{L,V}:=1_Vb(1-T_L1_Vb)^{-1},\quad M_L:=\mathbb ED_L,\quad W_L:=D_L-M_L .
\]
By (1.3) they are \(L\)-local with constant \(4/\lambda\). \(D_{L,V}\) is \(\mathcal F_V\)-measurable, \(M_L\) is a multiplier, and multiplying out one checks
\[
D_L-D_{L,V}=(1-bT_L)^{-1}\,1_{V^c}b\,(1-T_L1_Vb)^{-1}. \tag{2.1}
\]

**Lemma 2.1.** For every realisation \(0\le D_L\le q/\lambda\), \(0\le D_{L,V}\le q/\lambda\), \(0\le S_LKD_LKS_L\le qK\). The first and third bound also hold for \(M_L\); in particular \(0\le S_L(p)^2\,n(p)^*M_L(p)n(p)\le q\).

*Proof.* For symmetric \(0\le e(x)\le q\) let \(D(e)=e(1-T_Le)^{-1}=e^{1/2}(1-e^{1/2}T_Le^{1/2})^{-1}e^{1/2}\ge0\). If \(e\le e'\) and \(e_s=e+s(e'-e)\), then \(\frac{d}{ds}D(e_s)=(1-e_sT_L)^{-1}(e'-e)(1-T_Le_s)^{-1}\ge0\), since the outer factors are adjoint to each other. So \(0\le D(e)\le D(q)=q(1-qT_L)^{-1}\), a multiplier with the symbol \(q(1-K)+\frac{q}{1-q+qS_L^2}K\le\frac q\lambda\). Further \(S_LKD(q)KS_L=\frac{qS_L^2}{1-q+qS_L^2}K\le qK\), because \(1-q+qS_L^2-S_L^2=(1-q)(1-S_L^2)\ge0\). ∎

**The kernels \(Z_L\).** Let \(Z_L(x,y)\in\mathbb C^{d\times d}\) be the kernel of \(S_{L/2}W_LS_{L/2}\), i.e. \(Z_L(x,y)_{kl}=\langle S_{L/2}\delta_xe_k,W_LS_{L/2}\delta_ye_l\rangle\), and \(Z_{L,V}(x,y)\) the kernel of \(S_{L/2}(D_{L,V}-M_L)S_{L/2}\), which is \(\mathcal F_V\)-measurable. (\(W_L\) itself is not small. We shall see that \(Z_L\) is.)

**Lemma 2.2.** There are \(C_2\ge1\), \(c_2\in(0,\frac18]\), depending on \(d,\lambda\), such that for all \(L\ge1\), \(x,y,V\) and every realisation
\[
|Z_L(x,y)|,|Z_{L,V}(x,y)|\le C_2L^{-d}e^{-c_2|x-y|/L};\quad |Z_L(x,y)-Z_{L,V}(x,y)|\le C_2L^{-d}e^{-c_2(R+|x-y|)/L}\ \text{ if }B(x,R)\subset V .
\]
*Proof.* Lemma 1.3(ii), (iii) with \(r=L/2\), and (2.1). ∎

**Lemma 2.3 (change of scale).** Let \(1\le L<L'\), \(\Pi:=T_{L'}-T_L=(S_L^2-S_{L'}^2)K\ge0\), and write \(D,M,W\) for \(D_L,M_L,W_L\) and \(D'=D_{L'}\). Then
\[
D'=D+D\Pi D'=D+D'\Pi D,\qquad D'\ge D+D\Pi D. \tag{2.2}
\]
The multiplier \(A:=(1-M\Pi)^{-1}\) exists, \(\|A\|\le\lambda^{-2}\), \(|A(p)-1|\le\lambda^{-2}(S_L(p)^2-S_{L'}(p)^2)\), and with \(\Gamma:=\Pi+\Pi D'\Pi\)
\[
D'=AM+AWA^*+AW\,\Gamma\,WA^*,\qquad 0\le\Gamma\le\lambda^{-1}\Pi\le\lambda^{-1}S_L^2, \tag{2.3}
\]
\[
W_{L'}=AWA^*+AW\Gamma WA^*-\mathbb E[AW\Gamma WA^*]. \tag{2.4}
\]

*Proof.* \((1-bT_L)(D'-D)(1-T_{L'}b)=(1-bT_L)b-b(1-T_{L'}b)=b\Pi b\), so \(D'-D=D\Pi D'\), and \(=D'\Pi D\) by taking adjoints. Inserting the second formula into the first, \(D'=D+D\Pi D+D\Pi D'\Pi D\ge D+D\Pi D\). Let \(\gamma(p):=\operatorname{tr}(\Pi(p)M(p))=(S_L^2-S_{L'}^2)n^*Mn\in[0,q]\) (Lemma 2.1). As \(\Pi(p)\) has rank one, \((M\Pi)^2=\gamma M\Pi\), so \(A=1+(1-\gamma)^{-1}M\Pi\), \(|A-1|\le\lambda^{-1}\frac q\lambda(S_L^2-S_{L'}^2)\) and \(\|A\|\le1+q/\lambda^2\le\lambda^{-2}\). Insert \(D=M+W\) into \(D'=D+D\Pi D'\): \((1-M\Pi)D'=M+W(1+\Pi D')\), i.e.
\[
D'=AM+AW(1+\Pi D'),\qquad\text{and, by adjoints, }\ D'=MA^*+(1+D'\Pi)WA^* .
\]
Using the second formula in \(1+\Pi D'\) we get \(1+\Pi D'=(1+\Pi MA^*)+(\Pi+\Pi D'\Pi)WA^*=A^*+\Gamma WA^*\), since \((1-\Pi M)A^*=1\). This proves the formula in (2.3). As \(0\le D'\le q/\lambda\) and \(\|\Pi^{1/2}\|\le1\), \(0\le\Gamma=\Pi^{1/2}(1+\Pi^{1/2}D'\Pi^{1/2})\Pi^{1/2}\le(1+q/\lambda)\Pi=\lambda^{-1}\Pi\). Finally subtract the expectation, using \(\mathbb E[AWA^*]=0\). ∎

**Lemma 2.4.** Let \(L\ge1\), \(L'\ge2L\), \(A\) as in Lemma 2.3, \(\frac{\sqrt3}4L'\le r\le L'\), \(\Psi:=A^*S_r\). Then \(|\Psi(p)|\le Ce^{-cL'^2|p|^2}\), and \(|\Psi(x)|\le C_NL'^{-d}(1+|x|/L')^{-N}\) for every \(N\). Moreover \(|\partial^\alpha A(p)|\le C_\alpha L'^{|\alpha|}\). The constants do not depend on \(L,L'\).

*Proof.* By Lemma 1.3(i), (iv) the symbols \(M_L,T_L,T_{L'}\) have derivatives of order \(\alpha\) bounded by \(C_\alpha L'^{|\alpha|}\); hence so have \(\Pi\) and \(\gamma=\operatorname{tr}(\Pi M_L)\in[0,q]\), and also \(A^*=1+(1-\gamma)^{-1}\Pi M_L\), because \(1-\gamma\ge\lambda\). For \(h(p):=|\xi(p)|^2\) we have \(|\partial_ih|=2|\sin p_i|\le2h^{1/2}\), and the derivatives of order \(\ge2\) are bounded by 2. As \(r\ge\frac{\sqrt3}2\), \(|\partial^\alpha e^{-r^2h}|\le C_\alpha r^{|\alpha|}(1+r^2h)^{|\alpha|}e^{-r^2h}\le C_\alpha L'^{|\alpha|}e^{-r^2h/2}\). So \(|\partial^\alpha\Psi(p)|\le C_\alpha L'^{|\alpha|}e^{-cL'^2|p|^2}\), and integration by parts on the torus gives \(|x^\alpha\Psi(x)|\le C_\alpha L'^{|\alpha|-d}\). ∎

**Lemma 2.5 (moments of sums).** Let \(2\le m<\infty\), \(L\ge1\), \(0\le\phi\le1\), \(0<\theta<1\). Let \((X_z)_{z\in\mathbb Z^d}\) be complex random variables and \(\alpha_z\ge0\) numbers such that
(1) \(\mathbb EX_z=0\) and \(\|X_z\|_{L^m}\le\phi\,\alpha_z\);
(2) for every \(R\ge0\) there is an \(\mathcal F_{B(z,R)}\)-measurable \(X_{z,R}\) with \(\|X_z-X_{z,R}\|_{L^m}\le\alpha_z(1+R/L)^{-d/\theta}\).
Then for all \((\beta_z)\) with \(\sum_z|\beta_z|\alpha_z<\infty\) (for instance if \(\beta,\alpha\in\ell^2\))
\[
\Big\|\sum_z\beta_zX_z\Big\|_{L^m}\le C\,\phi^{1-\theta}L^{d/2}\Big(\sum_z|\beta_z|^2\alpha_z^2\Big)^{1/2},\qquad C=C(d,\rho,m,\theta).
\]
If the bound in (2) is \(\alpha_ze^{-c_0R/L}\), \(c_0>0\), the conclusion holds with \(C=C(d,\rho,m,\theta,c_0)\): replace \(\alpha_z\) by \(C\alpha_z\).

*Proof.* By absolute convergence in \(L^m\) we may assume that only finitely many \(\beta_z\) are nonzero. If \(U_1,\dots,U_n\in L^m\) are independent and centred, then
\[
\Big\|\sum_iU_i\Big\|_{L^m}\le C_m\Big(\sum_i\|U_i\|_{L^m}^2\Big)^{1/2}. \tag{2.5}
\]
Indeed, let the \(U_i\) be real, let \((U_i')\) be an independent copy and \(\epsilon_i\) independent signs. Then \(\mathbb E|\sum U_i|^m\le\mathbb E|\sum(U_i-U_i')|^m=\mathbb E|\sum\epsilon_i(U_i-U_i')|^m\le2^m\mathbb E|\sum\epsilon_iU_i|^m\le C_m\mathbb E(\sum U_i^2)^{m/2}\) by Khinchine's inequality, and \(\|\sum U_i^2\|_{L^{m/2}}\le\sum\|U_i\|_{L^m}^2\).

Let \(R_n=2^nL\), \(\mathbb E^z_n=\mathbb E[\,\cdot\,|\mathcal F_{B(z,R_n)}]\), \(Y_{z,0}=\mathbb E_0^zX_z\), \(Y_{z,n}=\mathbb E_n^zX_z-\mathbb E_{n-1}^zX_z\) for \(n\ge1\). By (2) \(\|X_z-\mathbb E_n^zX_z\|_{L^m}\le2\|X_z-X_{z,R_n}\|_{L^m}\le2\alpha_z2^{-nd/\theta}\). So \(X_z=\sum_{n\ge0}Y_{z,n}\) in \(L^m\), \(\|Y_{z,0}\|_{L^m}\le\phi\alpha_z\) and, for \(n\ge1\), \(\|Y_{z,n}\|_{L^m}\le\min(2\phi\alpha_z,4\alpha_z2^{-(n-1)d/\theta})\); as \(\min(s,t)\le s^{1-\theta}t^\theta\), \(\|Y_{z,n}\|_{L^m}\le C\phi^{1-\theta}\alpha_z2^{-nd}\) for \(n\ge0\).

Fix \(n\). Divide \(\mathbb Z^d\) into the cells \(R_n(i+[0,1)^d)\cap\mathbb Z^d\), \(i\in\mathbb Z^d\), which have at most \((2R_n)^d\) points, and the indices \(i\) into the classes modulo \(N:=\lceil\rho\rceil+4\). Different cells of one class have distance \(\ge(N-1)R_n\); their \(R_n\)-neighbourhoods have distance \(\ge(N-3)R_n>\rho\). So for \(i\) in one class the variables \(U_i=\sum_{z\in\text{cell }i}\beta_zY_{z,n}\) are independent and centred. By (2.5) and by Cauchy–Schwarz inside the cells and over the \(N^d\) classes,
\[
\Big\|\sum_z\beta_zY_{z,n}\Big\|_{L^m}\le C(2^nL)^{d/2}\Big(\sum_z|\beta_z|^2\|Y_{z,n}\|_{L^m}^2\Big)^{1/2}\le C2^{-nd/2}\,\phi^{1-\theta}L^{d/2}\Big(\sum_z|\beta_z|^2\alpha_z^2\Big)^{1/2}.
\]
Sum over \(n\). ∎

## 3. The size of the fluctuations of \(D_L\)

For \(2\le m<\infty\), \(L\ge1\) let
\[
f_m(L):=C_2^{-1}L^d\sup_{x,y}\|Z_L(x,y)\|_{L^m}\in[0,1].
\]
Since \(\|X\|_{L^m}\le\|X\|_{L^m}^{1-\theta}\|X\|_{L^\infty}^\theta\), Lemma 2.2 gives
\[
\|Z_L(x,y)\|_{L^m}\le C_2L^{-d}f_m(L)^{1-\theta}e^{-c_2\theta|x-y|/L}\qquad(0\le\theta\le1). \tag{3.1}
\]

**One step \(L\to L'\ge2L\).** Let \(r=\frac12\sqrt{L'^2-L^2}\in[\frac{\sqrt3}4L',\frac12L']\), so that \(S_{L'/2}=S_{L/2}S_r\). Let \(A,\Pi,\Gamma\) be as in Lemma 2.3 and \(\Psi=A^*S_r\) as in Lemma 2.4, so \(A^*S_{L'/2}=S_{L/2}\Psi\). Let \(w(z)=(1+|z|/L')^{-d-1}\); then \(\sum_zw(z)\le CL'^d\). For \(y\in\mathbb Z^d\), \(l\le d\) let
\[
\zeta^{y,l}:=S_{L/2}W_LS_{L/2}\Psi\delta_ye_l,\qquad \zeta_z^{y,l}=\sum_{z'}Z_L(z,z')\Psi(z'-y)e_l\in\mathbb C^d .
\]
By (2.4)
\[
Z_{L'}(x,y)_{kl}=\sum_z\langle\Psi(z-x)e_k,\zeta_z^{y,l}\rangle+\Theta-\mathbb E\Theta,\qquad \Theta=\Theta_{xy}^{kl}:=\langle W_LS_{L/2}\Psi\delta_xe_k,\,\Gamma\,W_LS_{L/2}\Psi\delta_ye_l\rangle . \tag{3.2}
\]
By (2.3) and \(S_L=S_{\sqrt3L/2}S_{L/2}\),
\[
|\Theta_{xy}^{kl}|\le\tfrac1{2\lambda}\big(\bar\Theta^{x,k}+\bar\Theta^{y,l}\big),\quad \bar\Theta^{y,l}:=\langle W_LS_{L/2}\Psi\delta_ye_l,\Pi W_LS_{L/2}\Psi\delta_ye_l\rangle\le\|S_LW_LS_{L/2}\Psi\delta_ye_l\|^2\le\sum_z|\zeta_z^{y,l}|^2 . \tag{3.3}
\]
Let \(\zeta_{z,R}^{y,l}:=\sum_{z'}Z_{L,B(z,R)}(z,z')\Psi(z'-y)e_l\), which is \(\mathcal F_{B(z,R)}\)-measurable. Then \(\mathbb E\zeta_z^{y,l}=0\) and
\[
|\zeta_z^{y,l}|,|\zeta_{z,R}^{y,l}|\le\frac{Cw(z-y)}{L'^d},\quad |\zeta^{y,l}_z-\zeta^{y,l}_{z,R}|\le\frac{Cw(z-y)}{L'^d}e^{-c_2R/L},\quad \|\zeta_z^{y,l}\|_{L^m}\le\frac{C_\theta w(z-y)}{L'^d}f_m(L)^{1-\theta}\ \ (0<\theta\le1). \tag{3.4}
\]
Indeed \(|\Psi(z'-y)|\le CL'^{-d}w(z'-y)\le CL'^{-d}w(z-y)(1+|z-z'|/L)^{d+1}\), and \(\sum_{z'}L^{-d}e^{-\kappa|z-z'|/L}(1+|z-z'|/L)^{d+1}\le C_\kappa\). Now use Lemma 2.2 and (3.1).

**Proposition 3.1.** For \(2\le m<\infty\), \(\theta\in(0,1)\) there is \(C_*=C_*(d,\lambda,\rho,m,\theta)\ge1\) such that for all \(L\ge1\), \(L'\ge2L\)
\[
f_m(L')\le C_*\Big((L/L')^{d/2}f_m(L)^{1-\theta}+f_m(L)^{2-\theta}\Big).
\]

*Proof.* Let \(\theta'=\theta/2\), \(\phi=f_m(L)^{1-\theta'}\); as \(f_m\le1\) and \((1-\theta')^2\ge1-\theta\), \(\phi^{1-\theta'}\le f_m(L)^{1-\theta}\). Write \(\zeta_z=\zeta_z^{y,l}\).
*Linear term.* By (3.4) with \(\theta'\) for \(\theta\), the components of \(\zeta_z\) satisfy the hypotheses of Lemma 2.5 with this \(\phi\), with \(\alpha_z=C_\theta L'^{-d}w(z-y)\) and with \(\theta'\) for \(\theta\). So the first term in (3.2) has \(L^m\) norm at most
\[
C_\theta\phi^{1-\theta'}L^{d/2}\Big(\sum_zL'^{-4d}w(z-x)^2w(z-y)^2\Big)^{1/2}\le C_\theta f_m(L)^{1-\theta}(L/L')^{d/2}L'^{-d}.
\]
*Quadratic term.* By (3.3) \(\|\Theta-\mathbb E\Theta\|_{L^m}\le2\|\Theta\|_{L^m}\le\frac2\lambda\sup_{y,l}\|\sum_z|\zeta_z^{y,l}|^2\|_{L^m}\). First, \(\sum_z\mathbb E|\zeta_z|^2\le C_\theta\phi^2L'^{-2d}\sum_zw(z-y)^2\le C_\theta f_m(L)^{2-\theta}L'^{-d}\). Second, \(X_z:=|\zeta_z|^2-\mathbb E|\zeta_z|^2\) is centred, \(\|X_z\|_{L^m}\le2\|\zeta_z\|_{L^\infty}\|\zeta_z\|_{L^m}\le C_\theta\phi\,(L'^{-d}w(z-y))^2\), and \(X_{z,R}:=|\zeta_{z,R}|^2-\mathbb E|\zeta_z|^2\) satisfies \(|X_z-X_{z,R}|\le C(L'^{-d}w(z-y))^2e^{-c_2R/L}\). Lemma 2.5 with \(\beta_z=1\), \(\alpha_z=C_\theta(L'^{-d}w(z-y))^2\) gives
\[
\Big\|\sum_zX_z\Big\|_{L^m}\le C_\theta\phi^{1-\theta'}L^{d/2}\Big(\sum_zL'^{-4d}w(z-y)^4\Big)^{1/2}\le C_\theta f_m(L)^{1-\theta}(L/L')^{d/2}L'^{-d}. \qquad∎
\]

**Proposition 3.2 (start).** For every \(\delta\in(0,\frac12]\) there is \(L_0\in[1,C_\delta]\) with \(f_m(L_0)\le C_m\delta^{1/m}\) for all \(2\le m<\infty\).

*Proof.* Let \(\Lambda=1/\delta\ge2\), \(J=\lceil1/\delta\rceil\), \(\ell_j=\Lambda^j\). For \(0\le j<J\) let \(\Pi_j=T_{\ell_{j+1}}-T_{\ell_j}\), and let \(\mathcal K_j\ge0\) be the symbol of the multiplier \(\mathbb E[W_{\ell_j}\Pi_jW_{\ell_j}]\). By (2.2)
\[
M_{\ell_{j+1}}-M_{\ell_j}\ge\mathbb E[D_{\ell_j}\Pi_jD_{\ell_j}]=M_{\ell_j}\Pi_jM_{\ell_j}+\mathbb E[W_{\ell_j}\Pi_jW_{\ell_j}].
\]
All these symbols are continuous (Lemma 1.3), so the inequality holds at \(p=0\), where \(\Pi_j(0)=0\). Summing the traces and using Lemma 2.1, \(\sum_{j<J}\operatorname{tr}\mathcal K_j(0)\le\operatorname{tr}M_{\ell_J}(0)\le dq/\lambda\). So there is \(j<J\) with \(\operatorname{tr}\mathcal K_j(0)\le dq/(\lambda J)\le C\delta\). Let
\[
L=\ell_j,\qquad L'=\Lambda L=\ell_{j+1},\qquad L''=\Lambda^2L\le\Lambda^{J+1}=:C_\delta .
\]
\(W_L\Pi_jW_L\) is \(L'\)-local with a constant \(C\), so Lemma 1.3(i), (iv) gives \(|\partial_p\mathcal K_j|\le CL'\) and
\[
|\mathcal K_j(p)|\le C\delta+CL'|p| . \tag{3.5}
\]
Now consider the step \(L\to L''\): in (3.2)–(3.4) replace \(L'\) by \(L''\); \(\Psi\), \(w\), \(\zeta\), \(\Pi=T_{L''}-T_L\) refer to this step. We estimate (3.2) in \(L^1(\Omega)\). The linear term is at most \(C(L/L'')^{d/2}L''^{-d}\le C\delta L''^{-d}\), by Lemma 2.5 with \(m=2\), \(\phi=1\), \(\theta=\frac12\), as in the last proof. For the quadratic term we need \(\mathbb E\bar\Theta^{y,l}\). Since \(\Pi=\Pi_j+(S_{L'}^2-S_{L''}^2)K\le\Pi_j+S_{L'}^2\), with the deterministic field \(G:=S_{L/2}\Psi\delta_ye_l\)
\[
\mathbb E\bar\Theta^{y,l}\le\langle G,\mathbb E[W_L\Pi_jW_L]G\rangle+\mathbb E\|S_{L'}W_LG\|^2 .
\]
By Lemma 2.4 \(|\hat G(p)|\le Ce^{-cL''^2|p|^2}\), so by (3.5) the first term is at most \(C\int(\delta+L'|p|)e^{-2cL''^2|p|^2}dp\le C(\delta+L'/L'')L''^{-d}\le C\delta L''^{-d}\). In the second term \(S_{L'}W_LG=S_{r'}\zeta^{y,l}\) with \(r'^2=L'^2-L^2/4\ge\frac{15}{16}L'^2\). By (3.4) and Lemma 2.5 (\(m=2\), \(\phi=1\)), \(\mathbb E|(S_{r'}\zeta^{y,l})(x)|^2\le CL^d\sum_zS_{r'}(x-z)^2L''^{-2d}w(z-y)^2\); summing over \(x\) and using (1.1), \(\mathbb E\|S_{L'}W_LG\|^2\le CL^dL'^{-d}L''^{-d}\le C\delta L''^{-d}\). Altogether \(\mathbb E|Z_{L''}(x,y)|\le C\delta L''^{-d}\). As \(|Z_{L''}|\le C_2L''^{-d}\), it follows that \(\|Z_{L''}(x,y)\|_{L^m}\le C\delta^{1/m}L''^{-d}\). So \(L_0:=L''\) has the required property. ∎

**Proposition 3.3.** For \(2\le m<\infty\) and \(\eta>0\) there is \(C=C(d,\lambda,\rho,m,\eta)\) with \(f_m(L)\le CL^{-d/2+\eta}\) for all \(L\ge1\).

*Proof.* Let \(\theta\in(0,\frac18]\), \(\frac{3d}2\theta\le\eta\), \(C_*\) from Proposition 3.1, \(\delta_0:=\min\{2^{-d/2},(2C_*)^{-1/\theta}\}\). By Proposition 3.2 there is \(L_0\le C\) with \(f_m(L_0)\le\delta_0\). Put \(\phi_0=\delta_0\) and for \(k\ge0\)
\[
\phi_{k+1}=2C_*\phi_k^{2-\theta},\qquad L_{k+1}=\phi_k^{-2/d}L_k .
\]
By induction \(2C_*\phi_k^\theta\le1\), so \(\phi_{k+1}\le\phi_k^{2-2\theta}\le\phi_k\le\delta_0\) and \(L_{k+1}\ge2L_k\). Moreover \(f_m(L_k)\le\phi_k\): since \((L_k/L_{k+1})^{d/2}=\phi_k\), Proposition 3.1 gives \(f_m(L_{k+1})\le C_*(\phi_k\phi_k^{1-\theta}+\phi_k^{2-\theta})=\phi_{k+1}\). For \(\psi_k=\log(1/\phi_k)\) we have \(\psi_{k+1}\ge(2-2\theta)\psi_k\), hence
\[
\log\frac{L_k}{L_0}=\frac2d\sum_{i<k}\psi_i\le\frac2d\psi_k\sum_{i\ge1}(2-2\theta)^{-i}=\frac{2\psi_k}{d(1-2\theta)},\qquad\text{i.e. }\ \phi_k\le(L_k/L_0)^{-\frac d2(1-2\theta)} .
\]
Let \(L\ge2L_0\) and choose \(k\) with \(2L_k\le L<2L_{k+1}\). Then \(\phi_k=(L_k/L_{k+1})^{d/2}\le(2L_k/L)^{d/2}\), and Proposition 3.1 gives
\[
f_m(L)\le C_*\big((L_k/L)^{d/2}+\phi_k\big)\phi_k^{1-\theta}\le C(L_k/L)^{d/2}(L_k/L_0)^{-\frac d2(1-2\theta)(1-\theta)}\le C(L/L_0)^{-\frac d2(1-3\theta)} .
\]
For \(1\le L<2L_0\) use \(f_m\le1\). ∎

## 4. The expansion with four fluctuation factors

Fix \(L\ge1\) and write \(S,T,D,M,W\) for \(S_L,T_L,D_L,M_L,W_L\). The algebra up to Lemma 4.1 is that of [H, Section 2]. On \(\mathcal G\) let \(X:=KSQ=X^*\). Since \(K=T+KS^2\) and \(X^2=KS^2Q\),
\[
KQ=T-TP+X^2 . \tag{4.1}
\]
By Lemma 2.1 \(0\le XDX\le q\), \(0\le XMX\le q\). Let \(\mathcal R=(1-XDX)^{-1}\), \(\mathcal R_0=(1-XMX)^{-1}\); so \(1\le\mathcal R\le\lambda^{-1}\). Define the multipliers
\[
U(p)=\frac{K(p)}{1-S(p)^2n(p)^*M(p)n(p)},\qquad H=SUS,\qquad 0\le U\le\lambda^{-1},
\]
and on \(\mathcal H\)
\[
\mathcal C:=P(D+DX\mathcal RXD)P,\qquad \widetilde{\mathcal C}:=M+\mathbb E[WHW]+\mathbb E[WHWHW].
\]
Both are self-adjoint multipliers, bounded by a constant independent of \(L\).

**Lemma 4.1.** (a) \(\mathcal A=\mathcal C(1-T\mathcal A)\). (b) For \(g\in\mathcal H\), \(\langle g,(\mathcal C-\widetilde{\mathcal C})g\rangle=\langle Yg,\mathcal RYg\rangle_{\mathcal G}\) with \(Yg:=XWQHWg\).

*Proof.* (a) Let \(h=b(1-KQb)^{-1}g\). Then \(Ph=\mathcal Ag\) and \(h=b(g+KQh)\). By (4.1) \((1-bT)h=b(g-T\mathcal Ag+X^2h)\), so \(h=D(g-T\mathcal Ag)+DX^2h\). Applying \(X\), \(Xh=XD(g-T\mathcal Ag)+XDX\,Xh\), so \(Xh=\mathcal RXD(g-T\mathcal Ag)\). Insert this into the formula for \(h\) and apply \(P\); note that \(g-T\mathcal Ag\in\mathcal H\).
(b) First, \(X\mathcal R_0X=QH\). Both sides vanish on \(\operatorname{Ran}P\); on \(\operatorname{Ran}Q\) the left side is \(KS(1-KSMSK)^{-1}SK\), and since \(KMK=(n^*Mn)K\), its symbol is \(S^2K/(1-S^2n^*Mn)=H(p)\). As \(PX=XP=0\) and \(M\) commutes with \(P\), \(PDX=PWX\) and \(XDP=XWP\); so \(\mathcal C=M+PWX\mathcal RXWP\). Let \(\mathcal V=XWX=\mathcal R_0^{-1}-\mathcal R^{-1}\). Then \(\mathcal R=\mathcal R_0+\mathcal R_0\mathcal V\mathcal R\) and \(\mathcal R=\mathcal R_0+\mathcal R\mathcal V\mathcal R_0\), so
\[
\mathcal R=\mathcal R_0+\mathcal R_0\mathcal V\mathcal R_0+\mathcal R_0\mathcal V\mathcal R\mathcal V\mathcal R_0 .
\]
Since \(PWP=0\), \(PWQ=PW\) on \(\mathcal G\) and \(QHWP=HQWP=HWP\). So the first two terms contribute \(PWQHWP=\mathbb E[WHW]\) and \(PWQHWQHWP=\mathbb E[WHWHW]\). In the third term \(\mathcal V\mathcal R_0XWP=XW(X\mathcal R_0X)WP=XWQHWP=Y\), and the term is \(Y^*\mathcal RY\). ∎

**Proposition 4.2.** For \(\eta\in(0,1)\) and \(L\ge1\): \(0\le\mathcal C(p)-\widetilde{\mathcal C}(p)\le C_\eta L^{-2d+\eta}\) for a.e. \(|p|\le1/L\).

*Proof.* Let \(g\in\mathcal H\), \(\hat g\) supported in \(|p|\le1/L\). There \(S(p)\ge e^{-1}\), so \(g=Sh\) with \(\|h\|\le e\|g\|\). By Lemma 4.1 \(0\le\langle g,(\mathcal C-\widetilde{\mathcal C})g\rangle\le\lambda^{-1}\|Yg\|_{\mathcal G}^2\). As \(\mathcal C-\widetilde{\mathcal C}\) is a multiplier, it suffices to show \(\|Yg\|_{\mathcal G}\le C_\eta L^{-d+\eta/2}\|h\|\). Put \(v:=SWSh\). Then \(\mathbb Ev=0\), \(QHWg=SUQv=SUv\) and \(Yg=KQ(SWS)Uv\), so
\[
\|Yg\|_{\mathcal G}\le\|(SWS)Uv\|_{\mathcal G}. \tag{4.2}
\]
Let \(f=f_4(L)\), \(\theta\in(0,1)\), and recall \(S=S_{L/2}S_{\sqrt3L/2}\).

*Step 1.* The kernel of \(SWS=S_{\sqrt3L/2}(S_{L/2}WS_{L/2})S_{\sqrt3L/2}\) satisfies, by (3.1) and (1.1), \(\|(SWS)(x,y)\|_{L^4}\le\kappa(x-y)\) with \(\kappa(x)=C_\theta L^{-d}f^{1-\theta}e^{-c_2\theta|x|/L}\). For every random field \(h'\), whether or not it depends on \(W\), Hölder's inequality in \(\Omega\) and Young's inequality give
\[
\|(SWS)h'\|_{\mathcal G}\le\Big\|\sum_y\kappa(\cdot-y)\|h'(y)\|_{L^4}\Big\|_{\ell^2}\le C_\theta f^{1-\theta}\Big(\sum_y\|h'(y)\|_{L^4}^2\Big)^{1/2}. \tag{4.3}
\]
*Step 2.* \(v=S_{\sqrt3L/2}\tilde v\) with \(\tilde v=(S_{L/2}WS_{L/2})\tilde h\), \(\tilde h=S_{\sqrt3L/2}h\). So \((Uv)(y)=\sum_zU_L(y-z)\tilde v(z)\) with \(U_L:=US_{\sqrt3L/2}\), and
\[
\sum_x|U_L(x)|^2\le C\int_{\mathbb T}|U(p)|^2e^{-\frac32L^2|\xi(p)|^2}dp\le CL^{-d}. \tag{4.4}
\]
Let \(\alpha_z=C_\theta\sum_{z'}L^{-d}e^{-c_2\theta|z-z'|/L}|\tilde h(z')|\). By (3.1) and Lemma 2.2, \(\tilde v(z)=\sum_{z'}Z_L(z,z')\tilde h(z')\) satisfies the hypotheses of Lemma 2.5 with \(m=4\), \(\phi=f^{1-\theta}\) and the approximations \(\sum_{z'}Z_{L,B(z,R)}(z,z')\tilde h(z')\). So \(\|(Uv)(y)\|_{L^4}\le C_\theta f^{(1-\theta)^2}L^{d/2}(\sum_z|U_L(y-z)|^2\alpha_z^2)^{1/2}\). By (4.4) and \(\|\alpha\|_{\ell^2}\le C_\theta\|\tilde h\|\le C_\theta\|h\|\),
\[
\Big(\sum_y\|(Uv)(y)\|_{L^4}^2\Big)^{1/2}\le C_\theta f^{(1-\theta)^2}L^{d/2}L^{-d/2}\|h\|=C_\theta f^{(1-\theta)^2}\|h\| .
\]
With (4.2), (4.3), \(\|Yg\|_{\mathcal G}\le C_\theta f^{(1-\theta)(2-\theta)}\|h\|\). By Proposition 3.3 (\(m=4\)) with \(\theta\) small this is at most \(C_\eta L^{-d+\eta/2}\|h\|\). ∎

## 5. The terms with two and three fluctuation factors are local

**Lemma 5.1** (cf. [H, Lemma 3.2])**.** Let \(H'\) be any bounded deterministic operator on \(\mathcal H\). For \(L\ge1\), \(E,F\subset\mathbb Z^d\)
\[
\|1_E\,\mathbb E[W_LH'W_L]\,1_F\|+\|1_E\,\mathbb E[W_LH'W_LH'W_L]\,1_F\|\le C(1+\|H'\|)^2e^{-c\operatorname{dist}(E,F)/L}.
\]

*Proof.* No decay of the kernel of \(H'\) is assumed; the point is independence. Let \(\ell=\operatorname{dist}(E,F)\). If \(\ell\le4\rho\), the bound is trivial, as \(L\ge1\) and \(\|W_L\|\le2q/\lambda\). Let \(\ell>4\rho\), \(t=\ell/8\), \(E_t=\{x:\operatorname{dist}(x,E)\le t\}\), and \(W_V=D_{L,V}-\mathbb ED_{L,V}\) for \(V\subset\mathbb Z^d\); \(W_V\) is \(\mathcal F_V\)-measurable, centred, self-adjoint, \(\|W_V\|\le2q/\lambda\). By (2.1), (1.3) and Lemma 1.3(i) \(\|1_G(D_L-D_{L,G_t})\|\le Ce^{-c_1t/L}\) for every set \(G\), so
\[
\|1_G(W_L-W_{G_t})\|+\|(W_L-W_{G_t})1_G\|\le Ce^{-c_1t/L}. \tag{5.1}
\]
*Two factors.* Up to an error \(C\|H'\|e^{-c_1t/L}\) we may replace \(1_EW_LH'W_L1_F\) by \(1_EW_{E_t}H'W_{F_t}1_F\). For \(g,h\in\mathcal H\) the \(\mathcal H\)-valued variables \(W_{E_t}1_Eg\) and \(W_{F_t}1_Fh\) are centred, and independent because \(\operatorname{dist}(E_t,F_t)\ge\frac34\ell>\rho\). So \(\mathbb E\langle W_{E_t}1_Eg,H'W_{F_t}1_Fh\rangle=0\).
*Three factors.* Let \(d_E=\operatorname{dist}(\cdot,E)\), \(G=\{d_E\le\ell/2\}\). Up to an error \(C\|H'\|^2e^{-c_1t/L}\) we may replace the outer factors as before and the middle factor \(1_GW_L+1_{G^c}W_L\) by \(1_GW_{G_t}+1_{G^c}W_{(G^c)_t}\). On \(E_t\cup G_t\) we have \(d_E\le\ell/2+t\), and on \(F_t\) \(d_E\ge\ell-t\); on \(E_t\) \(d_E\le t\), and on \(F_t\cup(G^c)_t\) \(d_E\ge\ell/2-t\). So
\[
\operatorname{dist}(E_t\cup G_t,F_t)\ge\ell/4>\rho,\qquad\operatorname{dist}(E_t,F_t\cup(G^c)_t)\ge\ell/4>\rho .
\]
In \(\mathbb E\langle W_{E_t}1_Eg,H'1_GW_{G_t}H'W_{F_t}1_Fh\rangle=\mathbb E\langle W_{G_t}1_GH'^*W_{E_t}1_Eg,H'W_{F_t}1_Fh\rangle\) the left vector is \(\mathcal F_{E_t\cup G_t}\)-measurable and \(W_{F_t}1_Fh\) is centred and independent of it; the expectation is 0. In \(\mathbb E\langle W_{E_t}1_Eg,H'1_{G^c}W_{(G^c)_t}H'W_{F_t}1_Fh\rangle\) the right vector is \(\mathcal F_{F_t\cup(G^c)_t}\)-measurable and \(W_{E_t}1_Eg\) is centred and independent of it; this is 0 as well. ∎

As \(M_L\) and \(T_L\) are \(L\)-local and \(\|H\|\le\lambda^{-1}\), Lemma 5.1 and Lemma 1.3(i), (iv) give with constants independent of \(L\)
\[
\sup_p|\partial^\alpha\widetilde{\mathcal C}_L(p)|+\sup_p|\partial^\alpha T_L(p)|\le C'(C''L)^{|\alpha|}|\alpha|!\qquad\text{for all }\alpha. \tag{5.2}
\]

## 6. From all scales to the expansion at \(p=0\)

This section follows [H, Section 5].

**Lemma 6.1.** Let \(\psi\) be a matrix valued holomorphic function on \(\{|t|<2\}\subset\mathbb C\), \(|\psi|\le C_0\), and \(|\psi(t)|\le\epsilon\) for \(t\in[-1,1]\), \(0<\epsilon\le C_0\). Let \(N=\lceil\log_2(2C_0/\epsilon)\rceil\). Then \(|\psi^{(\ell)}(t)|\le C_\ell\,\epsilon N^\ell\) for \(t\in[-\frac12,\frac12]\), \(\ell\ge0\).

*Proof.* Consider scalar \(\psi\). Let \(\mathsf t\) be its Taylor polynomial of degree \(N\) at 0. By Cauchy's estimates \(|\psi-\mathsf t|\le\sum_{i>N}C_02^{-i}\le\epsilon\) on \(|t|\le1\). So \(|\mathsf t|\le2\epsilon\) on \([-1,1]\), and \(|(\psi-\mathsf t)^{(\ell)}|\le\ell!2^\ell\epsilon\) on \([-\frac12,\frac12]\). The polynomial \(w\mapsto w^N\mathsf t(\frac12(w+w^{-1}))\) is bounded by \(2\epsilon\) on \(|w|=1\), hence on \(|w|\le1\). Taking \(w=e^{\pm i\zeta}\), we see that the entire function \(h(\zeta)=\mathsf t(\cos\zeta)\) satisfies \(|h(\zeta)|\le2\epsilon e^{N|\operatorname{Im}\zeta|}\). Cauchy's estimate on circles of radius \(1/N\) gives \(|h^{(\ell)}|\le2e\,\ell!N^\ell\epsilon\) on \(\mathbb R\). On \([-\frac12,\frac12]\) \(\mathsf t(t)=h(\arccos t)\), and \(\arccos\) has bounded derivatives there; the chain rule gives \(|\mathsf t^{(\ell)}|\le C_\ell N^\ell\epsilon\). ∎

**Lemma 6.2.** Let \(k\ge1\) be an integer, \(k-1<s\le k\), \(0<\gamma_0\le\frac12\), \(C_0\ge1\). Let \(\mathcal B\) be a measurable matrix function on \(\{|p|\le2\gamma_0\}\), \(|\mathcal B|\le C_0\), and for \(j\ge0\) let \(F_j\) be a smooth matrix function on \(\{|p|\le2\gamma_02^{-j}\}\) such that
(H1) \(|\mathcal B(p)-F_j(p)|\le C_02^{-sj}\) for a.e. \(|p|\le2\gamma_02^{-j}\);
(H2) for every unit vector \(\nu\in\mathbb R^d\) the function \(t\mapsto F_j(2^{-j}t\nu)\) has a holomorphic extension to \(\{|t|<4\gamma_0\}\) bounded by \(C_0\).
Then there are homogeneous matrix polynomials \(\mathcal P_\ell\) of degree \(\ell\), \(0\le\ell<k\), with \(|\mathcal B(p)-\sum_{\ell<k}\mathcal P_\ell(p)|\le C|p|^s(\log(2+1/|p|))^{k+1}\) for a.e. \(|p|\le2\gamma_0\). \(C\) and the coefficients of the \(\mathcal P_\ell\) are bounded in terms of \(d,k,s,\gamma_0,C_0\).

*Proof.* Let \(\Phi_j:=F_{j+1}-F_j\) on \(|p|\le\gamma_02^{-j}\). By (H1) and continuity \(|\Phi_j|\le2C_02^{-sj}\). For a unit vector \(\nu\) the function \(\psi(t)=\Phi_j(\gamma_02^{-j}t\nu)\) extends holomorphically to \(|t|<2\) with the bound \(2C_0\), by (H2) (the variable in (H2) is \(2\gamma_0t\) for \(F_{j+1}\) and \(\gamma_0t\) for \(F_j\)). Lemma 6.1 with \(\epsilon=2C_02^{-sj}\) and \(2C_0\) in place of \(C_0\), so \(N\le C(1+j)\), gives
\[
\Big|\frac{d^\ell}{d\sigma^\ell}\Phi_j(\sigma\nu)\Big|\le C(1+j)^\ell2^{(\ell-s)j},\qquad|\sigma|\le\gamma_02^{-j-1},\ 0\le\ell\le k. \tag{6.1}
\]
Let \([F]_\ell\) be the homogeneous part of degree \(\ell\) of the Taylor series of \(F\) at 0. By (6.1) \(\sup_{|\nu|=1}|[\Phi_j]_\ell(\nu)|\le C(1+j)^\ell2^{(\ell-s)j}\), which is summable over \(j\) for \(\ell\le k-1<s\). So the limits \(\mathcal P_\ell:=\lim_J[F_J]_\ell=[F_0]_\ell+\sum_j[\Phi_j]_\ell\) exist and are homogeneous polynomials; \([F_0]_\ell\) is bounded by (H2) and Cauchy's estimate. Let \(p=\sigma\nu\) be outside the null sets in (H1), \(\gamma_02^{-J-2}<\sigma\le\gamma_02^{-J-1}\), \(J\ge0\). Then \(|\mathcal B(p)-F_J(p)|\le C_02^{-sJ}\le C|p|^s\). For \(F_J=F_0+\sum_{j<J}\Phi_j\), Taylor's formula on the segment \([0,p]\), (6.1) with \(\ell=k\), and (H2) for \(F_0\) give
\[
\Big|F_J(p)-\sum_{\ell<k}[F_J]_\ell(p)\Big|\le C|p|^k\Big(1+\sum_{j<J}(1+j)^k2^{(k-s)j}\Big)\le C|p|^k(1+J)^{k+1}2^{(k-s)J}\le C|p|^s(1+J)^{k+1}.
\]
Finally \(\sum_{\ell<k}|[F_J]_\ell(p)-\mathcal P_\ell(p)|\le C\sum_{\ell<k}|p|^\ell\sum_{j\ge J}(1+j)^\ell2^{(\ell-s)j}\le C|p|^s(1+J)^k\). For \(\gamma_0/2\le|p|\le2\gamma_0\) the claim is trivial. ∎

**Proposition 6.3.** Let \(2d-1<s\le2d\), and suppose \(|\mathcal C_L(p)-\widetilde{\mathcal C}_L(p)|\le C_0L^{-s}\) for a.e. \(|p|\le1/L\), for all \(L=2^j\), \(j\ge0\). Then there are homogeneous polynomials \(\mathcal P_\ell\), \(\ell<2d\), with \(|\mathcal B(p)-\sum_{\ell<2d}\mathcal P_\ell(p)|\le C|p|^s(\log(2+1/|p|))^{2d+1}\) for a.e. \(p\in\mathbb T\). \(C\) and the coefficients of \(\mathcal P_\ell\) are bounded in terms of \(d,\lambda,\rho,s,C_0\).

*Proof.* Let \(|\nu|=1\). By (5.2) the functions \(t\mapsto\widetilde{\mathcal C}_L(t\nu/L)\), \(t\mapsto T_L(t\nu/L)\) on \(\mathbb R\) have \(i\)-th derivatives bounded by \(C'(C''\sqrt d)^ii!\). So for real \(|t|<(C''\sqrt d)^{-1}\) they are equal to their Taylor series at 0, and these series define holomorphic extensions bounded by \(2C'\) on \(|t|\le t_0:=(2C''\sqrt d)^{-1}\); as \(T_L(0)=0\), the second one is bounded by \(C|t|\). Hence there is \(\gamma_0\in(0,\frac12]\), independent of \(L\) and \(\nu\), with \(4\gamma_0\le t_0\) and \(|\widetilde{\mathcal C}_LT_L|\le\frac12\) at \(t\nu/L\) for all complex \(|t|<4\gamma_0\). For \(L=2^j\) let
\[
F_j:=1-(1+\widetilde{\mathcal C}_LT_L)^{-1}\widetilde{\mathcal C}_L\qquad\text{on }|p|\le2\gamma_0/L .
\]
\(F_j\) is smooth and satisfies (H2) with the bound \(1+4C'\). By Lemma 4.1(a) \(\mathcal A=\mathcal C-\mathcal CT\mathcal A\), so
\[
(1+\widetilde{\mathcal C}T)(F_j-\mathcal B)=(1+\widetilde{\mathcal C}T)\mathcal A-\widetilde{\mathcal C}=(\mathcal C-\widetilde{\mathcal C})(1-T\mathcal A),
\]
and \(|1-T\mathcal A|\le2\); so \(|F_j-\mathcal B|\le4|\mathcal C-\widetilde{\mathcal C}|\le4C_02^{-sj}\) a.e. on \(|p|\le2\gamma_02^{-j}\le1/L\). Lemma 6.2 with \(k=2d\) (and \(\max(4C_0,1+4C')\) in place of the \(C_0\) there) proves the claim for \(|p|\le2\gamma_0\). For larger \(|p|\) the left side is bounded and the right side is bounded from below. ∎

## 7. Proof of Theorem 1 and Corollary 3

**Theorem 1.** Let \(\eta\in(0,1)\). By Proposition 4.2 the hypothesis of Proposition 6.3 holds with \(s=2d-\eta/2\). So \(|\mathcal B(p)-\mathcal P(p)|\le C_\eta|p|^{2d-\eta}\) a.e., where \(\mathcal P=\sum_{\ell<2d}\mathcal P_\ell\). For \(|p|\le\frac12\) we have \(p_i=-i\log(1+\xi_i(p))\) with the principal branch and \(|\xi(p)|\le\frac12\), so \(\mathcal P(p)\) is a function of \(\xi=\xi(p)\) which is holomorphic for \(|\xi_i|<1\). Let \(\sum_{|\alpha|<2d}B_\alpha\xi^\alpha\) be its Taylor polynomial of degree \(<2d\). Then \(|\mathcal P(p)-\sum_{|\alpha|<2d}B_\alpha\xi(p)^\alpha|\le C_\eta|p|^{2d}\) for \(|p|\le\frac12\), and for \(|p|\ge\frac12\) all terms are bounded. This proves the estimate.

*Uniqueness.* Let \(R(p)=\sum_{|\alpha|<2d}R_\alpha\xi(p)^\alpha=O(|p|^{2d-\eta})\) for a.e. small \(p\) and some \(\eta<1\); by continuity this holds for all small \(p\). If not all \(R_\alpha\) vanish, let \(m\) be the least \(|\alpha|\) with \(R_\alpha\ne0\). As \(\xi(p)^\alpha=(ip)^\alpha+O(|p|^{|\alpha|+1})\) and \(m\le2d-1<2d-\eta\), \(\sum_{|\alpha|=m}R_\alpha(ip)^\alpha=o(|p|^m)\). So this homogeneous polynomial vanishes, a contradiction. Hence the \(B_\alpha\) do not depend on \(\eta\) (so they are bounded by a constant \(C(d,\lambda,\rho)\)) and are determined by \(\mathcal B\), i.e. by the law of \(a\).

*Reality.* As \(\mathcal B(-p)=\overline{\mathcal B(p)}\) and \(\xi(-p)=\overline{\xi(p)}\), the matrices \(\overline{B_\alpha}\) also satisfy the estimate. By uniqueness \(\overline{B_\alpha}=B_\alpha\). ∎

**Corollary 3.** By Lemma 0.1 and Theorem 1 \(B_0=\lim_{p\to0}\mathcal B(p)\) (along a set of full measure) is symmetric, \(\lambda\le B_0\le1\). For \(h\) on \(\varepsilon\mathbb Z^d\) let \((\mathcal Uh)(x)=h(\varepsilon x)\), \(x\in\mathbb Z^d\). Then \(\varepsilon\,\mathcal U\nabla_\varepsilon=\nabla\,\mathcal U\), \(\|h\|_\varepsilon=\varepsilon^{d/2}\|\mathcal Uh\|\). Let \(f_1=\mathcal Uf\), \(F=\mathcal U\nabla_\varepsilon u_\varepsilon\), \(G_m=\varepsilon^m\mathcal U\nabla_\varepsilon v_m\), all in \(\operatorname{Ran}K\) except \(f_1\). Then \(K(aF-f_1)=0\), so by Lemma 0.1 \(K(\mathcal B\,\mathbb EF-f_1)=0\). Equations (0.2), multiplied by \(\varepsilon^m\), read
\[
KB_0G_0=Kf_1,\qquad \sum_{|\alpha|\le m}KB_\alpha\nabla^\alpha G_{m-|\alpha|}=0\quad(1\le m<2d).
\]
On \(\operatorname{Ran}K(p)\) the matrix \(K(p)B_0\) acts as the number \(n^*B_0n\ge\lambda\). So the \(G_m\) exist, are unique, and by induction \(|\hat G_m(p)|\le C|\xi(p)|^m|\hat f_1(p)|\). Let \(\mathcal E_m(p)=\mathcal B(p)-\sum_{|\alpha|<2d-m}B_\alpha\xi(p)^\alpha\); by Theorem 1 and the boundedness of \(\xi\) and of the \(B_\alpha\) \(|\mathcal E_m(p)|\le C_\eta|\xi(p)|^{2d-m-\eta}\), \(0\le m<2d\). Summing the equations for the \(G_m\),
\[
K\mathcal B\sum_{m<2d}G_m=\sum_{m<2d}\ \sum_{|\alpha|<2d-m}KB_\alpha\nabla^\alpha G_m+K\sum_{m<2d}\mathcal E_mG_m=Kf_1+K\sum_{m<2d}\mathcal E_mG_m .
\]
Hence \(K\mathcal B(\sum_mG_m-\mathbb EF)=K\sum_m\mathcal E_mG_m\), and since \(n^*\mathcal B(p)n\ge\lambda\),
\[
\Big|\sum_m\hat G_m(p)-\widehat{\mathbb EF}(p)\Big|\le C_\eta|\xi(p)|^{2d-\eta}|\hat f_1(p)|\le C_\eta\varepsilon^{2d-\eta}(1+\varepsilon^{-2}|\xi(p)|^2)^d|\hat f_1(p)| .
\]
\(1+\varepsilon^{-2}|\xi|^2\) is the symbol of \(\mathcal U(1-\Delta_\varepsilon)\mathcal U^{-1}\), so Plancherel's theorem gives the first claim. If Theorem 2 is used instead of Theorem 1, the bound for \(\mathcal E_m\) becomes \(C|\xi|^{2d-m}\log(2+1/|\xi|)\), and \(|\xi|^{2d-\eta}\) is replaced by \(|\xi|^{2d}\log(2+1/|\xi|)\). With \(\sigma=|\xi|/\varepsilon\) and \(\log(2+\frac1{\varepsilon\sigma})\le\log(2+\frac1\varepsilon)+\log(2+\frac1\sigma)\) this is at most \(C\varepsilon^{2d}\log(2+\frac1\varepsilon)(1+\sigma^2)^d\). ∎

*Remark.* The single equation \(\nabla_\varepsilon^*\sum_{|\alpha|<2d}\varepsilon^{|\alpha|}B_\alpha\nabla_\varepsilon^\alpha\nabla_\varepsilon v=\nabla_\varepsilon^*f\) need not be solvable, because its symbol may degenerate at frequencies of order \(1/\varepsilon\); (0.2) is the usual well-posed form, see [DGL, Remark 2.2]. On frequencies \(|\xi(p)|\le c\) with a small \(c=c(d,\lambda,\rho)\) the single equation is uniformly elliptic, by Theorem 1, and there the computation above (with \(\mathcal E_0\) only) gives the same error bound for its solution \(v\). The part of \(f\) on \(|\xi(p)|>c\) contributes at most \(C\varepsilon^{2d}\|(1-\Delta_\varepsilon)^df\|_\varepsilon\) to \(\mathbb E[\nabla_\varepsilon u_\varepsilon]\) and may be dropped. So the single equation, with \(f\) cut off at frequencies of order \(1/\varepsilon\), gives the same accuracy as (0.2).

## 8. The estimates without loss

Let \(L_j=2^j\), \(j\ge0\), and write \(D_j,M_j,W_j\) for \(D_{L_j},M_{L_j},W_{L_j}\). Let \(\Pi_j=T_{L_{j+1}}-T_{L_j}\), \(A_j=(1-M_j\Pi_j)^{-1}\), \(\Gamma_j=\Pi_j+\Pi_jD_{j+1}\Pi_j\), \(N_j=W_j\Gamma_jW_j\), and \(\mathbb A_{J,j}=A_{J-1}A_{J-2}\cdots A_j\) for \(0\le j<J\). By (2.4) and induction on \(J\ge1\)
\[
W_J=\mathbb A_{J,0}W_0\mathbb A_{J,0}^*+\sum_{j=0}^{J-1}\mathbb A_{J,j}\,(N_j-\mathbb EN_j)\,\mathbb A_{J,j}^* . \tag{8.1}
\]

**Lemma 8.1.** Let \(0\le j<J\), \(\frac{\sqrt3}4L_J\le r\le L_J\), \(\Psi=\mathbb A_{J,j}^*S_r\). Then \(|\Psi(p)|\le Ce^{-cL_J^2|p|^2}\) and \(|\Psi(x)|\le C_nL_J^{-d}(1+|x|/L_J)^{-n}\) for every \(n\), with constants independent of \(j,J\).

*Proof.* By Lemma 2.3 \(|A_i(p)-1|\le\lambda^{-2}(S_{L_i}(p)^2-S_{L_{i+1}}(p)^2)\), so \(\sum_{i\ge0}|A_i(p)-1|\le\lambda^{-2}\) and \(\prod_{i\in I}|A_i(p)|\le e^{\lambda^{-2}}\) for every finite set \(I\) of indices. By Lemma 2.4 \(|\partial^\alpha A_i|\le C_\alpha L_i^{|\alpha|}\). In \(\partial^\alpha(A_{J-1}\cdots A_j)\), \(|\alpha|\ge1\), distribute the derivatives by the Leibniz rule: at most \(|\alpha|\) factors are differentiated, the product of the norms of the others is at most \(e^{\lambda^{-2}}\), and the sums over the indices of the differentiated factors are controlled by \(\sum_{i<J}L_i^\mu\le L_J^\mu\), \(\mu\ge1\). So \(|\partial^\alpha\mathbb A_{J,j}|\le C_\alpha L_J^{|\alpha|}\). Conclude as in Lemma 2.4. ∎

Let \(Y_j(x,y)\), \(j\ge0\), be the kernel of \(S_{L_j/2}(N_j-\mathbb EN_j)S_{L_j/2}\). To treat the first term of (8.1) in the same way put \(L_{-1}:=1\), \(\mathbb A_{J,-1}:=\mathbb A_{J,0}\) and let \(Y_{-1}(x,y):=Z_1(x,y)\), i.e. \(Z_L(x,y)\) for \(L=1\), be the kernel of \(S_{1/2}W_0S_{1/2}\). Let \(\theta=\frac1{16}\), \(\phi_{-1}:=1\) and \(\phi_j:=L_j^{-(d-\theta)(1-\theta)}\) for \(j\ge0\).

**Lemma 8.2.** For \(j\ge-1\), \(2\le m<\infty\) and all \(x,y\):
(a) \(|Y_j(x,y)|\le CL_j^{-d}e^{-c|x-y|/L_j}\);
(b) \(\|Y_j(x,y)\|_{L^m}\le C_m\phi_jL_j^{-d}e^{-c|x-y|/L_j}\);
(c) if \(B(x,R)\subset V\), there is an \(\mathcal F_V\)-measurable \(Y_{j,V}(x,y)\) with \(|Y_j(x,y)-Y_{j,V}(x,y)|\le CL_j^{-d}e^{-c(R+|x-y|)/L_j}\).

*Proof.* For \(j=-1\) this is Lemma 2.2. Let \(j\ge0\). \(W_j,\Pi_j,D_{j+1}\) are \(L_{j+1}\)-local, hence so are \(N_j\) and \(\mathbb EN_j\), and (a) is Lemma 1.3(ii) with \(L_{j+1}\) in place of \(L\) and \(r=L_j/2=L_{j+1}/4\).
(c) Let \(W_{j,V}=D_{L_j,V}-M_j\), \(\Gamma_{j,V}=\Pi_j+\Pi_jD_{L_{j+1},V}\Pi_j\), \(N_{j,V}=W_{j,V}\Gamma_{j,V}W_{j,V}\), and let \(Y_{j,V}\) be the kernel of \(S_{L_j/2}(N_{j,V}-\mathbb EN_j)S_{L_j/2}\). By telescoping, \(N_j-N_{j,V}\) is a sum of three products, each containing exactly one factor \(D_{L_j}-D_{L_j,V}\) or \(D_{L_{j+1}}-D_{L_{j+1},V}\). By (2.1) each product has the form \(R\,1_{V^c}R'\) with \(L_{j+1}\)-local \(R,R'\), and Lemma 1.3(iii) applies.
(b) By \(0\le\Gamma_j\le\lambda^{-1}S_{L_j}^2\), \(S_{L_j}=S_{\sqrt3L_j/2}S_{L_j/2}\) and the Cauchy–Schwarz inequality
\[
|\langle S_{L_j/2}\delta_xe_k,N_jS_{L_j/2}\delta_ye_l\rangle|\le\lambda^{-1}\Big(\sum_z|Z_{L_j}(z,x)|^2\Big)^{1/2}\Big(\sum_z|Z_{L_j}(z,y)|^2\Big)^{1/2}.
\]
By (3.1) with \(2m\) in place of \(m\) and \(\theta'=\frac1{32d}\) in place of \(\theta\), and by Proposition 3.3 with \(\eta=\frac1{64}\),
\[
\Big\|\sum_z|Z_{L_j}(z,x)|^2\Big\|_{L^m}\le\sum_z\|Z_{L_j}(z,x)\|_{L^{2m}}^2\le CL_j^{-d}f_{2m}(L_j)^{2-2\theta'}\le C_mL_j^{-d}L_j^{-d+\theta}.
\]
So \(\|Y_j(x,y)\|_{L^m}\le C_mL_j^{-d}L_j^{-d+\theta}\). Interpolate with (a), taking the power \(1-\theta\) of this bound and the power \(\theta\) of (a). ∎

Since \((d-\theta)(1-\theta)^3>\frac d2\) for \(d\ge2\),
\[
\sum_{j\ge-1}\phi_j^{(1-\theta)^2}L_j^{d/2}\le1+\sum_{j\ge0}2^{-j[(d-\theta)(1-\theta)^3-d/2]}\le C. \tag{8.2}
\]

**Kernels of order \(\kappa\).** For \(L\ge1\), \(n\in\mathbb N\) let \(w_n(x)=(1+|x|/L)^{-n}\). Then
\[
w_n(x)w_n(y)\le w_n(x+y),\qquad\sum_xw_{d+1}(x)\le CL^d. \tag{8.3}
\]
Let \(\kappa\ge0\). A random kernel \(Z=(Z(x,y))_{x,y\in\mathbb Z^d}\) with values in \(\mathbb C^{d\times d}\) has *order \(\kappa\) at scale \(L\)* if for all \(2\le m<\infty\), \(n\in\mathbb N\), \(x,y\in\mathbb Z^d\), \(R\ge0\)
\[
\begin{aligned}
\|Z(x,y)\|_{L^m}&\le C_{m,n}L^{-d-\kappa d/2}w_n(x-y),\\
\big\|Z(x,y)-\mathbb E[Z(x,y)|\mathcal F_{B(x,R)}]\big\|_{L^m}&\le C_{m,n}L^{-d-\kappa d/2}w_n(x-y)(1+R/L)^{-n}.
\end{aligned} \tag{8.4}
\]
The \(C_{m,n}\) are called the constants of \(Z\). For the second line it suffices to find some \(\mathcal F_{B(x,R)}\)-measurable \(Z_R(x,y)\) such that \(\|Z(x,y)-Z_R(x,y)\|_{L^m}\) has this bound, since \(\|Z-\mathbb E[Z|\mathcal F]\|_{L^m}\le2\|Z-Z_R\|_{L^m}\) if \(Z_R\) is \(\mathcal F\)-measurable. In all statements below about orders the constants of the new kernels depend only on \(d,\lambda,\rho,\kappa,m,n\) and on the constants of the given kernels, never on \(L\).

**Proposition 8.3.** For \(L=2^J\), \(J\ge0\):
(a) \(Z_L\) has order 1 at scale \(L\), with constants depending only on \(d,\lambda,\rho,m,n\);
(b) \(0\le\mathcal C_L(p)-\widetilde{\mathcal C}_L(p)\le CL^{-2d}\) for a.e. \(|p|\le1/L\).

*Proof.* The lower bound in (b) is Lemma 4.1(b). For \(J=0\), (a) is Lemma 2.2, and (b) holds because \(\mathcal C_L,\widetilde{\mathcal C}_L\) are bounded. Let \(J\ge1\); so \(L_j\le L/2\) for \(-1\le j<J\).

(a) It suffices to consider \(n\ge d+1\). Fix \(x,y,k,l\). Write \(S_{L/2}=S_{L_j/2}S_{r_j}\), \(r_j=\frac12\sqrt{L^2-L_j^2}\ge\frac{\sqrt3}4L\), and \(\Psi_j=\mathbb A_{J,j}^*S_{r_j}\). By (8.1)
\[
Z_L(x,y)_{kl}=\sum_{j=-1}^{J-1}\sum_z\langle\Psi_j(z-x)e_k,X_z\rangle,\qquad X_z=X^{(j)}_z:=\sum_{z'}Y_j(z,z')\Psi_j(z'-y)e_l . \tag{8.5}
\]
Fix \(j\). By Lemma 8.1 \(|\Psi_j|\le C_iL^{-d}w_i\) for every \(i\in\mathbb N\). As in (3.4), Lemma 8.2 shows that \(\mathbb EX_z=0\), \(\|X_z\|_{L^m}\le\phi_j\alpha_z\), and that the \(\mathcal F_{B(z,R)}\)-measurable variables \(X_{z,R}:=\sum_{z'}Y_{j,B(z,R)}(z,z')\Psi_j(z'-y)e_l\) satisfy \(|X_z-X_{z,R}|\le\alpha_ze^{-cR/L_j}\), where \(\alpha_z=CL^{-d}w_{2n}(z-y)\) with \(C=C(d,\lambda,\rho,m,n)\). We use Lemma 2.5 at the scale \(L_j\). If \(|\beta_z|\le CL^{-d}w_{2n}(z-x)\), then by (8.3) \(\sum_z|\beta_z|^2\alpha_z^2\le CL^{-3d}w_n(x-y)^2\), so
\[
\Big\|\sum_z\langle\beta_z,X_z\rangle\Big\|_{L^m}\le C\phi_j^{1-\theta}L_j^{d/2}L^{-3d/2}w_n(x-y)\qquad(\beta_z\in\mathbb C^d). \tag{8.6}
\]
With \(\beta_z=\Psi_j(z-x)e_k\) and (8.2) this gives the first line of (8.4). For the second line let \(R\ge0\). We approximate the \(j\)-th term of (8.5) by \(\sum_{|z-x|\le R/2}\langle\beta_z,\mathbb E[X_z|\mathcal F_{B(z,R/2)}]\rangle\), which is \(\mathcal F_{B(x,R)}\)-measurable. The error is the sum of
\[
\sum_{|z-x|>R/2}\langle\beta_z,X_z\rangle\qquad\text{and}\qquad\sum_{|z-x|\le R/2}\langle\beta_z,X_z''\rangle,\quad X_z'':=X_z-\mathbb E[X_z|\mathcal F_{B(z,R/2)}] .
\]
For \(|z-x|>R/2\) we have \(|\beta_z|\le CL^{-d}w_{2n}(z-x)(1+R/L)^{-n}\), so the first sum is bounded by (8.6) times \((1+R/L)^{-n}\). For the second one, \(\|X_z''\|_{L^m}\le2\min(\phi_j\alpha_z,\alpha_ze^{-cR/(2L_j)})\le2\phi_j^{1-\theta}\alpha_ze^{-c\theta R/(2L_j)}\). As approximations of \(X''_z\) take \(\mathbb E[X_z|\mathcal F_{B(z,\varrho)}]-\mathbb E[X_z|\mathcal F_{B(z,R/2)}]\) if \(\varrho\ge R/2\), and \(0\) if \(\varrho<R/2\); they are \(\mathcal F_{B(z,\varrho)}\)-measurable, with an error at most \(2\alpha_ze^{-c\max(\varrho,R/2)/L_j}\le2\alpha_ze^{-cR/(4L_j)}e^{-c\varrho/(2L_j)}\). So \(X''_z\) satisfies the hypotheses of Lemma 2.5 at scale \(L_j\) with \(\phi_j^{1-\theta}\) in place of \(\phi\) and \(2\alpha_ze^{-c\theta R/(4L_j)}\) in place of \(\alpha_z\), and the second sum is at most
\[
C\phi_j^{(1-\theta)^2}L_j^{d/2}e^{-c\theta R/(4L_j)}L^{-3d/2}w_n(x-y),\qquad e^{-c\theta R/(4L_j)}\le e^{-c\theta R/(4L)}\le C_n(1+R/L)^{-n}.
\]
Sum over \(j\) with (8.2).

(b) We use the notation of the proof of Proposition 4.2. By that proof it suffices to show \(\|(SWS)Uv\|_{\mathcal G}\le CL^{-d}\|h\|\) for \(h\in\mathcal H\), \(v=SWSh\), \(S=S_L\), \(W=W_L\). We repeat its two steps with (a) in place of (3.1).
*Step 1.* By (a), (8.3) and (1.1) the kernel of \(SWS=S_{\sqrt3L/2}(S_{L/2}WS_{L/2})S_{\sqrt3L/2}\) satisfies \(\|(SWS)(x,y)\|_{L^4}\le CL^{-3d/2}w_{d+1}(x-y)\). So, as in (4.3), \(\|(SWS)h'\|_{\mathcal G}\le CL^{-d/2}(\sum_y\|h'(y)\|_{L^4}^2)^{1/2}\) for every random field \(h'\).
*Step 2.* We have \((Uv)(y)=\sum_zU_L(y-z)\tilde v(z)\), \(\tilde v(z)=\sum_{z'}Z_L(z,z')\tilde h(z')\), \(\tilde h=S_{\sqrt3L/2}h\), \(U_L=US_{\sqrt3L/2}\). By (a) with \(n=2d\), \(\tilde v\) satisfies the hypotheses of Lemma 2.5 with \(m=4\), \(\phi=1\), \(\theta=\frac12\), \(\alpha_z=C\sum_{z'}L^{-3d/2}w_{2d}(z-z')|\tilde h(z')|\) and the approximations \(\mathbb E[\tilde v(z)|\mathcal F_{B(z,R)}]\). By (8.3) \(\|\alpha\|_{\ell^2}\le CL^{-d/2}\|h\|\). So by (4.4)
\[
\Big(\sum_y\|(Uv)(y)\|_{L^4}^2\Big)^{1/2}\le CL^{d/2}\Big(\sum_{y,z}|U_L(y-z)|^2\alpha_z^2\Big)^{1/2}\le C\|\alpha\|_{\ell^2}\le CL^{-d/2}\|h\| . \tag{8.7}
\]
Step 1 with \(h'=Uv\) and (8.7) prove the claim. ∎

*Remark.* Proposition 8.3(b) and Proposition 6.3 with \(s=2d\) already give Theorem 2 with \(\log^{2d+1}\) instead of \(\log\).

## 9. Comparison of the scales \(L\) and \(2L\), and proof of Theorem 2

The additional logarithms come from Lemma 6.1, i.e. from estimating the derivatives of \(F_{j+1}-F_j\) by interpolation. We now estimate them directly. In Lemmas 9.1 and 9.2 \(L\ge1\) is fixed and "order" means order at scale \(L\).

**Lemma 9.1.** (a) Let \(Z,\widetilde Z\) have orders \(\kappa,\tilde\kappa\). Then \(Z\) has every order \(\le\kappa\); \(Z-\mathbb EZ\) and \(Z^*(x,y):=Z(y,x)^*\) have order \(\kappa\); \(Z+\widetilde Z\) has order \(\min(\kappa,\tilde\kappa)\); and \((Z\circ\widetilde Z)(x,y):=\sum_zZ(x,z)\widetilde Z(z,y)\) has order \(\kappa+\tilde\kappa\).
(b) For \(R\ge0\) let \(Z^{[R]}(x,y):=\mathbb E[Z(x,y)|\mathcal F_{B(x,R/2)}]\) if \(|x-y|\le\frac R2\), and \(:=0\) if \(|x-y|>\frac R2\). Then \(Z^{[R]}(x,y)\) is \(\mathcal F_{B(x,R/2)}\)-measurable and also \(\mathcal F_{B(y,R)}\)-measurable. If \(Z\) has order \(\kappa\), then so have \(Z^{[R]}\) and, for every \(n_0\in\mathbb N\), \((1+R/L)^{n_0}(Z-Z^{[R]})\), with constants independent of \(R\).

*Proof.* (a) The claims on smaller orders, on \(Z-\mathbb EZ\) and on \(Z+\widetilde Z\) are clear. *Adjoint:* if \(|x-y|\le\frac R2\), then \(B(y,\frac R2)\subset B(x,R)\), and \(\mathbb E[Z(y,x)|\mathcal F_{B(y,R/2)}]^*\) is an approximation as required; if \(|x-y|>\frac R2\), approximate by 0 and use \(w_{2n}(x-y)\le w_n(x-y)(1+\frac R{2L})^{-n}\). *Composition:* by Hölder's inequality the \(L^m\) norm of \(Z(x,z)\widetilde Z(z,y)\) is at most the product of the \(L^{2m}\) norms, and \(\sum_zw_{n+d+1}(x-z)w_{n+d+1}(z-y)\le CL^dw_n(x-y)\) by (8.3); this gives the first line of (8.4). For the second line approximate by \(\sum_{|z-x|\le R/2}\mathbb E[Z(x,z)|\mathcal F_{B(x,R)}]\,\mathbb E[\widetilde Z(z,y)|\mathcal F_{B(z,R/2)}]\), use (8.4) for the terms with \(|z-x|\le\frac R2\) and \(w_{2n+d+1}(x-z)\le w_{n+d+1}(x-z)(1+\frac R{2L})^{-n}\) for the others.
(b) If \(|x-y|\le\frac R2\), then \(B(x,\frac R2)\subset B(y,R)\); so the measurability is clear. For \(|x-y|>\frac R2\) we have \(Z-Z^{[R]}=Z\), and the claims follow from \(w_{n+n_0}(x-y)\le w_n(x-y)(1+\frac R{2L})^{-n_0}\). Let \(|x-y|\le\frac R2\), \(\mathbb E_\varrho=\mathbb E[\,\cdot\,|\mathcal F_{B(x,\varrho)}]\), \(Z=Z(x,y)\), \(Z^{[R]}=\mathbb E_{R/2}Z\). For \(\varrho\ge\frac R2\) \(\mathbb E_\varrho Z^{[R]}=Z^{[R]}\), and for \(\varrho<\frac R2\) \(\|Z^{[R]}-\mathbb E_\varrho Z^{[R]}\|_{L^m}=\|\mathbb E_{R/2}(Z-\mathbb E_\varrho Z)\|_{L^m}\le\|Z-\mathbb E_\varrho Z\|_{L^m}\). So \(Z^{[R]}\) has order \(\kappa\). Let \(Z''=Z-\mathbb E_{R/2}Z\). Then \(\mathbb E_\varrho Z''=0\) for \(\varrho\le\frac R2\), and \(Z''-\mathbb E_\varrho Z''=Z-\mathbb E_{\max(\varrho,R/2)}Z\) for all \(\varrho\ge0\). So (8.4) for \(Z\) with \(n+n_0\) in place of \(n\) gives both lines of (8.4) for \((1+R/L)^{n_0}Z''\), since \((1+\frac{\max(\varrho,R/2)}L)^{-n-n_0}\le(1+\frac\varrho L)^{-n}(1+\frac R{2L})^{-n_0}\). ∎

In the rest of this section \(V,V_i\) are random operators, not subsets of \(\mathbb Z^d\). For a random operator \(V\) let \(V^\natural\) be the kernel of \(S_{L/2}VS_{L/2}\); so \(W_L^\natural=Z_L\). For kernels of order \(\kappa\) without randomness only the first line of (8.4) matters.

**Lemma 9.2.** Let \(V_1,V_2,V_3\) be bounded random operators with \(\mathbb EV_i=0\) such that \(V_i^\natural\) has order \(\kappa_i\), and let \(H_1,H_2\) be multipliers with \(|H_i(p)|\le h_iS_L(p)^2\). Then for all \(n\in\mathbb N\) and \(x,y\)
\[
\begin{aligned}
\big|\mathbb E[V_1H_1V_2]^\natural(x,y)\big|&\le C_nh_1\,L^{-d-(\kappa_1+\kappa_2)d/2}\,w_n(x-y),\\
\big|\mathbb E[V_1H_1V_2H_2V_3]^\natural(x,y)\big|&\le C_nh_1h_2\,L^{-d-(\kappa_1+\kappa_2+\kappa_3)d/2}\,w_n(x-y),
\end{aligned}
\]
where \(C_n\) depends only on \(d,\rho,n\) and on the constants of the \(V_i^\natural\).

*Proof.* As in Lemma 5.1, no decay of the kernels of the \(H_i\) is assumed. We have \(H_i=S_{L/2}\widetilde H_iS_{L/2}\) with \(|\widetilde H_i(p)|\le h_ie^{-\frac32L^2|\xi(p)|^2}\). So \(\|\widetilde H_i\|\le h_i\) and \(\sum_x|\widetilde H_i(x)|^2\le Ch_i^2L^{-d}\). For kernels \(Z_i\) of order \(\kappa_i\) with \(\mathbb EZ_i=0\) consider
\[
\mathcal T_2=\mathbb E\langle Z_1^*\delta_xe_k,\widetilde H_1Z_2\delta_ye_l\rangle,\qquad\mathcal T_3=\mathbb E\langle Z_1^*\delta_xe_k,\widetilde H_1Z_2\widetilde H_2Z_3\delta_ye_l\rangle .
\]
For \(Z_i=V_i^\natural\) these are the entries to be estimated.
*Size.* By the first line of (8.4) \(\|Z_1^*\delta_xe_k\|_{\mathcal G}\le CL^{-(1+\kappa_1)d/2}\) and \(\|Z_2\delta_ye_l\|_{\mathcal G}\le CL^{-(1+\kappa_2)d/2}\). So \(|\mathcal T_2|\le Ch_1L^{-d-(\kappa_1+\kappa_2)d/2}\). Let \(h'=\widetilde H_2Z_3\delta_ye_l\), i.e. \(h'(u)=\sum_z\widetilde H_2(u-z)Z_3(z,y)e_l\). By Young's inequality
\[
\Big(\sum_u\|h'(u)\|_{L^4}^2\Big)^{1/2}\le\Big(\sum_x|\widetilde H_2(x)|^2\Big)^{1/2}\sum_z\|Z_3(z,y)\|_{L^4}\le Ch_2L^{-d/2}L^{-\kappa_3d/2}.
\]
As in (4.3), \(\|Z_2h'\|_{\mathcal G}\le CL^{-\kappa_2d/2}(\sum_u\|h'(u)\|_{L^4}^2)^{1/2}\). So \(|\mathcal T_3|\le Ch_1h_2L^{-d-(\kappa_1+\kappa_2+\kappa_3)d/2}\). These bounds are linear in the constants of each \(Z_i\).
*Decay.* Let \(\ell=|x-y|\). If \(\ell\le8\rho\), then \(w_n(x-y)\ge(1+8\rho)^{-n}\) and the bound on the size suffices. Let \(\ell>8\rho\), \(R=\ell/8\). Replace the \(Z_i\) one after the other by \(Z_i^{[R]}\), which are also centred. By Lemma 9.1(b) with \(n_0=n\) and the bound on the size, each replacement changes \(\mathcal T_2\), \(\mathcal T_3\) by at most \(C_n(1+R/L)^{-n}\le C_nw_n(x-y)\) times the bound on the size. After the replacements both expectations vanish:
\(\mathcal T_2\): the random fields \(Z_1^{[R]*}\delta_xe_k\) and \(Z_2^{[R]}\delta_ye_l\) are \(\mathcal F_{B(x,R/2)}\)- and \(\mathcal F_{B(y,R)}\)-measurable, centred, and independent, since \(\ell-\frac32R>\rho\).
\(\mathcal T_3\): let \(G=B(x,\frac\ell2)\) and \(Z_2^{[R]}=1_GZ_2^{[R]}+1_{G^c}Z_2^{[R]}\). The kernel \(1_GZ_2^{[R]}\) and the field \(Z_1^{[R]*}\delta_xe_k\) are \(\mathcal F_{B(x,(\ell+R)/2)}\)-measurable, while \(Z_3^{[R]}\delta_ye_l\) is \(\mathcal F_{B(y,R)}\)-measurable and centred, and independent of them, since \(\ell-R-\frac{\ell+R}2=\frac5{16}\ell>\rho\). (This part of \(\mathcal T_3\) is \(\mathbb E\sum_u\langle\psi(u),h'(u)\rangle\) with \(\psi=(1_GZ_2^{[R]})^*\widetilde H_1^*Z_1^{[R]*}\delta_xe_k\), \(h'=\widetilde H_2Z_3^{[R]}\delta_ye_l\). As in (4.3) \(\sum_u\|\psi(u)\|_{L^{4/3}}^2<\infty\), so \(\sum_u\mathbb E|\psi(u)||h'(u)|<\infty\) and the independence can be used in each term.) The kernel \(1_{G^c}Z_2^{[R]}\) and the field \(Z_3^{[R]}\delta_ye_l\) are measurable with respect to \(a|_{\{z:|z-x|\ge(\ell-R)/2\}}\), while \(Z_1^{[R]*}\delta_xe_k\) is \(\mathcal F_{B(x,R/2)}\)-measurable and centred, and independent of them, since \(\frac{\ell-R}2-\frac R2=\frac38\ell>\rho\). So both parts of \(\mathcal T_3\) are 0. ∎

**Notation.** Let \(L\ge1\), \(L'=2L\). We write \(S,T,D,M,W,H,\widetilde{\mathcal C}\) for the objects of Section 4 at scale \(L\), and \(S',T',D',M',W',H',\widetilde{\mathcal C}'\) for those at scale \(L'\). \(\Pi=T'-T\), \(A\), \(\Gamma\) are as in Lemma 2.3. For a random operator \(R\) let \(R^\circ=R-\mathbb ER\). Let
\[
N:=W\Gamma W,\quad V:=W+N^\circ,\quad\widehat\Pi:=\Pi A,\quad H'':=A^*H'A,\quad \widehat H:=\widehat\Pi+H'',\quad\Sigma:=\widetilde{\mathcal C}-M=\mathbb E[WHW]+\mathbb E[WHWHW],
\]
\[
\mathcal D:=\widetilde{\mathcal C}'-\widetilde{\mathcal C}-\widetilde{\mathcal C}'\,\Pi\,\widetilde{\mathcal C},\qquad\mathcal S:=\mathbb E[N]+\mathbb E[VH''V]+\mathbb E[VH''VH''V].
\]
(If \(\widetilde{\mathcal C},\widetilde{\mathcal C}'\) are replaced by the exact \(\mathcal C_L,\mathcal C_{L'}\), then \(\mathcal D\) becomes 0: by Lemma 4.1(a) \(\mathcal C_L=\mathcal A(1-T_L\mathcal A)^{-1}\), where \(\|T_L\mathcal A\|\le q\).)

**Lemma 9.3.** (a) \(N=W\widehat\Pi W+N_{(3)}\), \(N_{(3)}=W\widehat\Pi(W+N)\widehat\Pi W=W\widehat\Pi W\widehat\Pi W+N_{(4)}\), where \(N_{(4)}:=W\widehat\Pi N\widehat\Pi W\).
(b) \(\mathcal D=A\,(\mathcal S-\Sigma-\mathcal S\,\widehat\Pi\,\Sigma)\).
(c) With \(E_*:=\mathbb E[VH''VH''V]-\mathbb E[WH''WH''W]\),
\[
\begin{aligned}
\mathcal S-\Sigma={}&\mathbb E[W(\widehat H-H)W]+\mathbb E[W(\widehat H-H)W\widehat H W]+\mathbb E[WHW(\widehat H-H)W]\\
&+\mathbb E[N_{(4)}]+\mathbb E[N_{(3)}^\circ H''W]+\mathbb E[WH''N_{(3)}^\circ]+\mathbb E[N^\circ H''N^\circ]+E_* .
\end{aligned}
\]
(d) \(\widehat H-H=gK\) with \(0\le g(p)\le\lambda^{-6}S'(p)^4\,|(\mathbb EN)(p)|\).

*Proof.* (a) We have \(\widehat\Pi=\Pi(1-M\Pi)^{-1}=(1-\Pi M)^{-1}\Pi=A^*\Pi\), \(AM=MA^*\), and \(AM\Pi=A-1\). So (2.3) gives \(\Pi D'\Pi=\Pi(A-1)+\widehat\Pi W\widehat\Pi+\widehat\Pi N\widehat\Pi\), i.e. \(\Gamma=\widehat\Pi+\widehat\Pi(W+N)\widehat\Pi\). Insert this in \(N=W\Gamma W\).
(b) By (2.3), (2.4) \(M'=AM+A\,\mathbb E[N]A^*\) and \(W'=AVA^*\), so \(\widetilde{\mathcal C}'=AM+A\mathcal SA^*\). Hence \(\widetilde{\mathcal C}'(1-\Pi M)=MA^*(1-\Pi M)+A\mathcal S=M+A\mathcal S\) and \(\widetilde{\mathcal C}'\Pi=A-1+A\mathcal S\widehat\Pi\), so
\[
\mathcal D=\widetilde{\mathcal C}'(1-\Pi M)-\widetilde{\mathcal C}'\Pi\Sigma-M-\Sigma=A\mathcal S-(A-1)\Sigma-A\mathcal S\widehat\Pi\Sigma-\Sigma=A(\mathcal S-\Sigma-\mathcal S\widehat\Pi\Sigma).
\]
(c) Write \(N^\circ=(W\widehat\Pi W)^\circ+N_{(3)}^\circ\). Since \(\mathbb EW=0\), \(\mathbb E[(W\widehat\Pi W)^\circ H''W]=\mathbb E[W\widehat\Pi WH''W]\), and similarly in the other order. So
\[
\mathbb E[VH''V]=\mathbb E[WH''W]+\mathbb E[W\widehat\Pi WH''W]+\mathbb E[WH''W\widehat\Pi W]+\mathbb E[N_{(3)}^\circ H''W]+\mathbb E[WH''N_{(3)}^\circ]+\mathbb E[N^\circ H''N^\circ].
\]
Add \(\mathbb E[N]=\mathbb E[W\widehat\Pi W]+\mathbb E[W\widehat\Pi W\widehat\Pi W]+\mathbb E[N_{(4)}]\) and \(\mathbb E[VH''VH''V]=\mathbb E[WH''WH''W]+E_*\). The terms with two and with three factors \(W\) add up to \(\mathbb E[W\widehat H W]+\mathbb E[W\widehat H W\widehat H W]\). Subtract \(\Sigma\).
(d) For \(p\ne0\) let \(\sigma=S^2-S'^2\), \(\mu=n^*Mn\), \(\mu'=n^*M'n\); so \(\Pi=\sigma nn^*\). By the proof of Lemma 2.3 \(A=1+(1-\sigma\mu)^{-1}\sigma Mnn^*\). Hence \(n^*A=(1-\sigma\mu)^{-1}n^*\), \(\widehat\Pi=\sigma(1-\sigma\mu)^{-1}K\), \(H''=S'^2(1-\sigma\mu)^{-2}(1-S'^2\mu')^{-1}K\), and with \(\mu_+:=n^*AMn=\mu/(1-\sigma\mu)\) we have \(\mu'=\mu_++(1-\sigma\mu)^{-2}n^*(\mathbb EN)n\ge\mu_+\), as \(N\ge0\). Since \(\sigma+S'^2=S^2\), \(1-S'^2\mu_+=(1-S^2\mu)/(1-\sigma\mu)\) and
\[
\widehat\Pi+\frac{S'^2}{(1-\sigma\mu)^2(1-S'^2\mu_+)}K=\frac{\sigma(1-S^2\mu)+S'^2}{(1-\sigma\mu)(1-S^2\mu)}K=\frac{S^2}{1-S^2\mu}K=H .
\]
So \(\widehat H-H=gK\), \(g=S'^4(\mu'-\mu_+)(1-\sigma\mu)^{-2}(1-S'^2\mu')^{-1}(1-S'^2\mu_+)^{-1}\). By Lemma 2.1 \(S^2\mu\le q\) and \(S'^2\mu'\le q\); so \(1-\sigma\mu\), \(1-S'^2\mu'\), \(1-S'^2\mu_+\ge\lambda\). ∎

**Proposition 9.4.** For \(L=2^j\), \(j\ge0\), and all \(\alpha\): \(|\partial^\alpha\mathcal D(p)|\le C_\alpha L^{-2d+|\alpha|}\) for \(|p|\le1/L\).

*Proof.* *Orders.* \(W^\natural=Z_L\) has order 1 by Proposition 8.3(a). As \(\Pi=(S_L^2-S_{2L}^2)K=S_L^2T_{\sqrt3L}\), the multipliers \(\Pi_\bullet:=S_{L/2}^{-2}\Pi=S_{\sqrt{3/2}L}T_{\sqrt3L}\) and \(\widehat\Pi_\bullet:=S_{L/2}^{-2}\widehat\Pi=(1-\sigma\mu)^{-1}\Pi_\bullet\), \(\sigma\mu=\operatorname{tr}(\Pi M)\), are smooth, and as in the proof of Lemma 2.4 their derivatives of order \(\alpha\) are bounded by \(C_\alpha L^{|\alpha|}e^{-cL^2|p|^2}\). So their kernels are bounded by \(C_nL^{-d}w_n\), i.e. they have order 0. The kernel of \(S_{L/2}D'S_{L/2}\) has order 0 by Lemma 1.3(ii), (iii) and (2.1) (with \(2L\) in place of \(L\) and \(r=\frac L2\)). So \(\Gamma_\bullet:=\Pi_\bullet+\Pi_\bullet(S_{L/2}D'S_{L/2})\Pi_\bullet\) has order 0, and \(\Gamma=S_{L/2}\Gamma_\bullet S_{L/2}\). By Lemma 9.1(a)
\[
N^\natural=Z_L\circ\Gamma_\bullet\circ Z_L,\qquad N_{(3)}^\natural=Z_L\circ\widehat\Pi_\bullet\circ(Z_L+N^\natural)\circ\widehat\Pi_\bullet\circ Z_L,\qquad N_{(4)}^\natural=Z_L\circ\widehat\Pi_\bullet\circ N^\natural\circ\widehat\Pi_\bullet\circ Z_L
\]
have the orders 2, 3, 4. The same holds for the kernels of \(N^\circ\), \(N_{(3)}^\circ\).
*Multipliers.* \(|H|,|\widehat\Pi|,|H''|,|\widehat H|\le CS_L^2\). The kernel of \(S_{L/2}^2\,\mathbb EN\) is \(\mathbb E[N^\natural]\), which is bounded by \(C_nL^{-2d}w_n\); so \(S_{L/2}^2|\mathbb EN|\le CL^{-d}\), and by Lemma 9.3(d) \(|\widehat H-H|\le CL^{-d}S_L^2\).
*Conclusion.* Consider the terms of Lemma 9.3(c), smoothed by \(S_{L/2}\) on both sides. By Lemma 9.2 the kernels of the first three are bounded by \(C_nL^{-d}L^{-d-d}w_n\), \(C_nL^{-d}L^{-d-3d/2}w_n\) and the same. \(|\mathbb E[N_{(4)}^\natural]|\le C_nL^{-d-2d}w_n\). In each of the other terms the sum of the orders of the centred factors is at least 4 (\(E_*\) is a sum of seven terms \(\mathbb E[V_1H''V_2H''V_3]\) with \(V_i\in\{W,N^\circ\}\), at least one \(V_i=N^\circ\)). So
\[
|(\mathcal S-\Sigma)^\natural(x,y)|\le C_nL^{-3d}w_n(x-y).
\]
By Lemma 9.2 also \(|\Sigma^\natural|\le C_nL^{-2d}w_n\), hence \(|\mathcal S^\natural|\le C_nL^{-2d}w_n\), and \((\mathcal S\widehat\Pi\Sigma)^\natural=\mathcal S^\natural\circ\widehat\Pi_\bullet\circ\Sigma^\natural\) is bounded by \(C_nL^{-3d}w_n\). By Lemma 9.3(b) the kernel of \(S_{L/2}^2A^{-1}\mathcal D\) is bounded by \(C_nL^{-3d}w_n\) for every \(n\), and so its symbol has derivatives of order \(\alpha\) bounded by \(C_\alpha L^{-2d+|\alpha|}\). For \(|p|\le1/L\) the derivatives of \(S_{L/2}(p)^{-2}=e^{L^2|\xi(p)|^2/2}\) and of \(A(p)\) are bounded by \(C_\alpha L^{|\alpha|}\) (proof of Lemma 2.4). ∎

**Proof of Theorem 2.** Let \(\gamma_0\) and \(F_j\) be as in the proof of Proposition 6.3, and \(E_j:=(1+T_{L_j}\widetilde{\mathcal C}_{L_j})^{-1}\) on \(|p|\le2\gamma_0/L_j\); so \(F_j=1-\widetilde{\mathcal C}_{L_j}E_j\). With \(L=L_j\) and the notation of Lemma 9.3 we have on \(|p|\le\gamma_0/L\), where \(F_j\) and \(F_{j+1}\) are defined,
\[
(1+\widetilde{\mathcal C}'T')(F_j-F_{j+1})=\widetilde{\mathcal C}'-(1+\widetilde{\mathcal C}'T')\widetilde{\mathcal C}E_j=\big[\widetilde{\mathcal C}'(1+T\widetilde{\mathcal C})-\widetilde{\mathcal C}-\widetilde{\mathcal C}'T'\widetilde{\mathcal C}\big]E_j=\mathcal DE_j .
\]
Since \(|\widetilde{\mathcal C}T|,|\widetilde{\mathcal C}'T'|\le\frac12\) there, (5.2) shows that the derivatives of order \(\alpha\) of \((1+\widetilde{\mathcal C}'T')^{-1}\) and of \(E_j\) are bounded by \(C_\alpha L^{|\alpha|}\). So Proposition 9.4 gives for \(\Phi_j=F_{j+1}-F_j\)
\[
|\partial^\alpha\Phi_j(p)|\le C_\alpha L_j^{-2d+|\alpha|}\qquad(|p|\le\gamma_02^{-j},\ j\ge0). \tag{9.1}
\]
Now we repeat the proof of Lemma 6.2 with \(k=s=2d\). (H1) holds by Proposition 8.3(b) as in the proof of Proposition 6.3, and (9.1) takes the place of (6.1), so that the factors \((1+j)^\ell\) disappear. Let \([F]_\ell\) and \(\mathcal P_\ell=\lim_J[F_J]_\ell\) be as there, and \(\gamma_02^{-J-2}<|p|\le\gamma_02^{-J-1}\), \(J\ge0\). Then, outside a null set, \(|\mathcal B(p)-F_J(p)|\le C2^{-2dJ}\le C|p|^{2d}\);
\[
\Big|F_J(p)-\sum_{\ell<2d}[F_J]_\ell(p)\Big|\le C|p|^{2d}\Big(1+\sum_{j<J}1\Big)=C|p|^{2d}(1+J);\qquad\sum_{\ell<2d}|[F_J]_\ell(p)-\mathcal P_\ell(p)|\le C\sum_{\ell<2d}|p|^\ell\sum_{j\ge J}2^{(\ell-2d)j}\le C|p|^{2d}.
\]
So \(|\mathcal B(p)-\sum_{\ell<2d}\mathcal P_\ell(p)|\le C|p|^{2d}\log(2+1/|p|)\) for a.e. \(|p|\le\frac12\gamma_0\), and trivially for larger \(|p|\). The passage from \(p\) to \(\xi(p)\) costs \(C|p|^{2d}\) as in Section 7. By uniqueness the coefficients are the \(B_\alpha\) of Theorem 1. ∎

*Remark.* If (9.1) is used also for \(|\alpha|=2d+1\), Taylor's formula with one more term shows that the logarithm can come only from terms of degree \(2d\): for a.e. \(p\) with \(\gamma_02^{-J-2}<|p|\le\gamma_02^{-J-1}\) we have \(|\mathcal B(p)-\sum_{\ell<2d}\mathcal P_\ell(p)-[F_J]_{2d}(p)|\le C|p|^{2d}\), where \([F_J]_{2d}\) is a homogeneous polynomial of degree \(2d\) with coefficients bounded by \(C(1+J)\).

## 10. The logarithm cannot be removed

**Theorem 4.** Let \(d\ge2\), and let \(\beta(x)\), \(x\in\mathbb Z^d\), be i.i.d. real random variables with \(0\le\beta(x)\le1\) and variance \(v>0\). There is \(\delta_0=\delta_0(d,v)\in(0,1)\) such that for every \(\delta\in(0,\delta_0]\) the scalar field \(a(x)=1-\delta\beta(x)\) satisfies, with some \(c,r>0\) depending only on \(d,v,\delta\),
\[
\Big|\mathcal B(p)-\sum_{|\alpha|<2d}B_\alpha\,\xi(p)^\alpha\Big|\ge c\,|p|^{2d}\log(1/|p|)\qquad\text{for a.e. }|p|\le r .
\]
For the same field and every \(f\in C_c^\infty(\mathbb R^d;\mathbb R^d)\) with \(\operatorname{div}f\not\equiv0\), restricted to \(\varepsilon\mathbb Z^d\), there is \(c_f>0\) such that in Corollary 3 \(\|\mathbb E[\nabla_\varepsilon u_\varepsilon]-\sum_{m<2d}\varepsilon^m\nabla_\varepsilon v_m\|_\varepsilon\ge c_f\,\varepsilon^{2d}\log(1/\varepsilon)\) for all small \(\varepsilon\).

As \(1-\delta\le a\le1\), this applies to laws with \(\lambda\le a\le1\) for every \(\lambda<1\). The idea: at small contrast the term of order four of the series (0.1) is explicit and contains the logarithm; the higher orders are controlled by Theorem 2 for small *complex* contrast and Cauchy's estimates.

*Setting.* Let \(\beta\) be as in Theorem 4. For \(\mathfrak z\in\mathbb C\), \(|\mathfrak z|<1\), let
\[
\mathcal A_{\mathfrak z}:=P\,\mathfrak z\beta\,(1-KQ\,\mathfrak z\beta)^{-1}P=\sum_{n\ge1}\mathfrak z^n\mathcal A^{(n)},\qquad\mathcal A^{(n)}:=\mathbb E[\beta(KQ\beta)^{n-1}],\qquad\mathcal B_{\mathfrak z}:=1-\mathcal A_{\mathfrak z} .
\]
For \(\mathfrak z=\delta\in(0,1)\) this is the operator (0.1) of the field \(a=1-\delta\beta\). Since \(\|\mathcal A^{(n)}\|\le1\), \(\mathcal B_{\mathfrak z}(p)\) is analytic in \(|\mathfrak z|<1\) for all \(p\) outside a null set.

**Lemma 10.1.** There are \(\mathfrak z_0\in(0,\frac18]\) and \(C\), depending only on \(d\) (not on the law of \(\beta\)), and matrix functions \(B_\alpha(\mathfrak z)\), \(|\alpha|<2d\), analytic in \(|\mathfrak z|<\mathfrak z_0\) and bounded by \(C\), such that for a.e. \(p\) and all \(|\mathfrak z|<\mathfrak z_0\)
\[
\Big|\mathcal B_{\mathfrak z}(p)-\sum_{|\alpha|<2d}B_\alpha(\mathfrak z)\,\xi(p)^\alpha\Big|\le C|p|^{2d}\log(2+1/|p|).
\]

*Proof.* We go through Sections 1–9 with \(b:=\mathfrak z\beta\), \(|\mathfrak z|\le\frac18\), \(\rho=0\), with the same definitions, and with \(\lambda=\frac12\) in the definition of \(c_1\). (The number \(\mathfrak z_0\le\frac18\) is chosen in (iii).) Constants now depend only on \(d\) and the indicated parameters, not on \(\mathfrak z\) and not on the law of \(\beta\). For an operator \(R=R(\mathfrak z)\) let \(R^\sharp(\mathfrak z):=R(\bar{\mathfrak z})^*\). Then \(b^\sharp=b\), and \(D_L,D_{L,V},M_L,W_L,\Gamma,N,H,\widetilde{\mathcal C}_L\) are invariant under \(\sharp\). The equalities in (2.1)–(2.4), (8.1), Lemma 4.1(a), Lemma 9.3(a)–(c) and the formulas in the proof of Lemma 9.3(d) hold with \(A^*\), \(\mathbb A_{J,j}^*\) replaced by \(A^\sharp=(1-\Pi M)^{-1}\), \(\mathbb A_{J,j}^\sharp\), by the same algebra, with \(\sharp\) in place of adjoints. Positivity was used at the following places; it is replaced by smallness.

(i) *(1.3), Lemmas 2.1–2.3.* \(\|e^\varphi T_Lbe^{-\varphi}\|\le\frac54|\mathfrak z|\le\frac14\) for \(L\)-admissible \(\varphi\). So \(D_L,D_{L,V},M_L\) are \(L\)-local with constant \(2|\mathfrak z|\le\frac14\), and \(W_L\) with constant \(4|\mathfrak z|\); the bounds of Lemma 2.2 hold with an additional factor \(|\mathfrak z|\). The numbers \(S_L^2n^*M_Ln\) and \(\gamma=\operatorname{tr}(\Pi M)\) have modulus \(\le\frac14\); so all denominators \(1-S_L^2n^*M_Ln\), \(1-\gamma\), and in Lemma 9.3(d) \(1-\sigma\mu\), \(1-S'^2\mu'\), \(1-S'^2\mu_+=(1-S^2\mu)/(1-\sigma\mu)\) have modulus \(\ge\frac35\). In place of \(0\le\Gamma\le\lambda^{-1}S_L^2\) we have \(|\langle g,\Gamma h\rangle|\le2\|S_Lg\|\,\|S_Lh\|\), because \(\Gamma=\Pi^{1/2}(1+\Pi^{1/2}D'\Pi^{1/2})\Pi^{1/2}\). The formula \(A=1+(1-\gamma)^{-1}M\Pi\) gives \(\|A\|\le\frac43\) and, in Lemma 8.1, \(|A_i(p)-1|\le S_{L_i}(p)^2-S_{L_{i+1}}(p)^2\).
(ii) *Left vectors.* In (3.2), Lemma 5.1, (8.5) and the proof of Lemma 8.2(b) the vectors on the left contain \(W_L(\mathfrak z)^*=W_L(\bar{\mathfrak z})\), \(A(\mathfrak z)^*=A^\sharp(\bar{\mathfrak z})\), etc. They satisfy the same bounds as the vectors on the right. (Lemmas 2.4 and 8.1 hold for \(A^\sharp S_r\), \(\mathbb A^\sharp_{J,j}S_r\) for all \(|\mathfrak z|\le\frac18\), and \(Z_L(x,y)(\mathfrak z)^*=Z_L(y,x)(\bar{\mathfrak z})\), so that \(f_m(L)\) is the same for \(\mathfrak z\) and \(\bar{\mathfrak z}\).)
(iii) *Start of the iteration.* The constants up to Proposition 3.1, in particular \(C_*\), are uniform in \(|\mathfrak z|\le\frac18\). So for \(m=2\), \(\theta=\frac18\) the number called \(\delta_0\) in the proof of Proposition 3.3 depends only on \(d\). Let \(\mathfrak z_0\) be the minimum of this number and \(\frac18\), and from now on \(|\mathfrak z|\le\mathfrak z_0\). By Lemma 2.2 with the factor \(|\mathfrak z|\) we have \(f_2(1)\le|\mathfrak z|\le\mathfrak z_0\). This replaces Proposition 3.2: the proof of Proposition 3.3 with \(m=2\), \(\theta=\frac18\) works with \(L_0=1\) and shows \(f_2(L)\le CL^{-5d/16}\). Since \(f_m\le f_2^{2/m}\), for every \(m\) and \(\delta>0\) there is \(L_0\le C_{m,\delta}\) with \(f_m(L_0)\le\delta\), and Proposition 3.3 follows for all \(m\).
(iv) *Section 4, Propositions 6.3 and 8.3(b).* \(\|XDX\|,\|XMX\|\le\frac14\), so \(\|\mathcal R\|,\|\mathcal R_0\|,|U|\le\frac43\). Lemma 4.1(b) becomes \(\langle g',(\mathcal C-\widetilde{\mathcal C})g\rangle=\langle Y(\bar{\mathfrak z})g',\mathcal RY(\mathfrak z)g\rangle_{\mathcal G}\), and Propositions 4.2 and 8.3(b) become bounds for \(|\mathcal C(p)-\widetilde{\mathcal C}(p)|\). In the proof of Proposition 6.3 \(|1-T\mathcal A_{\mathfrak z}|\le2\) holds because \(\|\mathcal A_{\mathfrak z}\|\le|\mathfrak z|/(1-|\mathfrak z|)\le1\).
(v) *Lemma 9.3(d)* becomes \(\widehat H-H=gK\), \(|g|\le C|S'^4\,\mathbb EN|\), with the same formula for \(g\).

Nothing else changes. So we get the estimate for each \(\mathfrak z\) with \(|\mathfrak z|\le \mathfrak z_0\) and a.e. \(p\), with coefficients \(B_\alpha(\mathfrak z)\) which are universal linear combinations of the coefficients of \(\mathcal P_\ell=\lim_J[F_J]_\ell\), \(\ell<2d\). The coefficients of \(\mathcal P_\ell\) are bounded by \(C\) (Lemma 6.2), so the \(B_\alpha(\mathfrak z)\) are bounded. \(D_L\), hence also \(M_L\), \(H\) and \(\widetilde{\mathcal C}_L\), are norm convergent power series in \(\mathfrak z\), and the kernels of \(M_L\) and \(\widetilde{\mathcal C}_L\) decay exponentially, uniformly in \(\mathfrak z\) (locality of \(M_L\), Lemma 5.1). So \([F_J]_\ell\) is analytic in \(\mathfrak z\), by (9.1) the convergence is uniform in \(\mathfrak z\), and the \(B_\alpha(\mathfrak z)\) are analytic. Outside a fixed null set both sides of the estimate are continuous in \(\mathfrak z\); so it suffices to use it for a countable dense set of \(\mathfrak z\), and the exceptional set does not depend on \(\mathfrak z\). ∎

**Lemma 10.2.** (a) \(\mathcal A^{(1)},\mathcal A^{(2)},\mathcal A^{(3)}\) are constant matrices, and the kernel of \(\mathcal A^{(4)}\) at \(x\ne0\) is \(v^2h(x)\), \(h(x):=K(x)K(-x)K(x)\).
(b) \(|h(x)|\le C|x|^{-3d}\). Let \(\hat h(p):=\sum_{x\ne0}h(x)e^{-ip\cdot x}\), \(\tau(p):=\sum_{x\ne0}h(x)\sum_{k<2d}\frac{(-ip\cdot x)^k}{k!}\) (a polynomial in \(p\)), \(e:=p/|p|\). There is \(c_3=c_3(d)>0\) such that for \(0<|p|\le\frac12\)
\[
|\hat h(p)-\tau(p)|\le C|p|^{2d}\log(1/|p|),\qquad\big|e^T(\hat h(p)-\tau(p))e\big|\ge c_3|p|^{2d}\log(1/|p|)-C|p|^{2d}.
\]

*Proof.* (a) \(\mathcal A^{(1)}=\mathbb E\beta(0)\). For \(n\ge2\) the kernel of \(\mathcal A^{(n)}\) at \((x,y)\) is the sum over \(u_1,\dots,u_{n-2}\in\mathbb Z^d\) of
\[
K(x-u_1)K(u_1-u_2)\cdots K(u_{n-2}-y)\;\Xi,\qquad\Xi:=\mathbb E\big[\beta(x)\,Q\big(\beta(u_1)\,Q(\cdots Q(\beta(u_{n-2})\,Q\beta(y))\cdots)\big)\big]
\]
(iterated sums, absolutely convergent by Cauchy–Schwarz, as \(K(\cdot)\in\ell^2\)). Let \(x\ne y\) and \(\tilde\beta=Q\beta=\beta-\mathbb E\beta\). If \(y\notin\{u_i\}\), then \(\tilde\beta(y)\) is centred and independent of all other factors; so every other \(Q\) acts as the identity, and \(\Xi=0\). If \(x\notin\{u_i\}\), then \(\Xi=\mathbb E[\tilde\beta(x)\beta(u_1)Q(\cdots)]=0\), since \(\tilde\beta(x)\) is centred and independent of the rest. So \(\Xi=0\) for \(n\le3\), and for \(n=4\) only \((u_1,u_2)=(x,y)\) and \((u_1,u_2)=(y,x)\) remain. In the first case \(G:=Q(\beta(y)\tilde\beta(y))\) is centred and independent of \(\beta(x)\), and \(\Xi=\mathbb E[\beta(x)^2]\,\mathbb E[G]=0\). In the second case \(Q(\beta(x)\tilde\beta(y))=\beta(x)\tilde\beta(y)\), and \(\Xi=\mathbb E[\tilde\beta(x)\beta(y)\beta(x)\tilde\beta(y)]=v^2\).
(b) *The kernel of \(K\).* Let \(\chi\in C_c^\infty((-\pi,\pi)^d)\), \(\chi=1\) near 0. The function \(K(p)-\chi(p)pp^T/|p|^2\) is smooth on \(\mathbb T\setminus\{0\}\), and its derivatives of order \(\alpha\) are bounded by \(C_\alpha|p|^{1-|\alpha|}\), as \(\xi\xi^*-pp^T\) and \(|\xi|^2-|p|^2\) are analytic and \(O(|p|^3)\), \(O(|p|^4)\) at \(p=0\). A dyadic decomposition in \(|p|\) shows that its kernel is \(O(|x|^{-d-1})\). The function \((1-\chi)pp^T/|p|^2\) is smooth on \(\mathbb R^d\) with derivatives of order \(\alpha\) bounded by \(C_\alpha(1+|p|)^{-|\alpha|}\), so its inverse Fourier transform is \(O(|x|^{-d-1})\) for \(|x|\ge1\); and that of \(pp^T/|p|^2\) is, away from \(x=0\), minus the Hessian of the fundamental solution of \(-\Delta\) on \(\mathbb R^d\). So for \(x\ne0\)
\[
K(x)=K_0(x)+O(|x|^{-d-1}),\qquad K_0(x)=c_d|x|^{-d}(1-d\,\omega\omega^T),\quad\omega=\tfrac x{|x|},\ c_d=|S^{d-1}|^{-1}.
\]
\(K_0\) is even and symmetric; hence \(h(x)=K_0(x)^3+O(|x|^{-3d-1})\), and \(K_0(x)^3=c_d^3|x|^{-3d}\big(1-(1+(d-1)^3)\omega\omega^T\big)\).
*The logarithm.* Let \(R=1/|p|\ge2\). We use \(|e^{-it}-\sum_{k<2d}\frac{(-it)^k}{k!}|\le2|t|^{2d-1}\) for \(t=p\cdot x\), \(|x|>R\), and \(|e^{-it}-\sum_{k\le2d}\frac{(-it)^k}{k!}|\le|t|^{2d+1}\) for \(|x|\le R\):
\[
\hat h(p)-\tau(p)=\frac{(-1)^d}{(2d)!}\sum_{0<|x|\le R}h(x)(p\cdot x)^{2d}+O(|p|^{2d}),
\]
since \(\sum_{|x|>R}|x|^{-3d}(|p||x|)^{2d-1}+\sum_{0<|x|\le R}|x|^{-3d}(|p||x|)^{2d+1}\le C|p|^{2d}\). This implies the first bound in (b). The function \(g(x)=(e\cdot x)^{2d}e^TK_0(x)^3e\) is homogeneous of degree \(-d\) and \(|\nabla g|\le C|x|^{-d-1}\). So, with errors that are bounded uniformly in \(e\) and \(R\),
\[
|p|^{-2d}\!\!\sum_{0<|x|\le R}\!\!e^Th(x)e\,(p\cdot x)^{2d}=\sum_{0<|x|\le R}\!g(x)+O(1)=\int_{1\le|x|\le R}\!g\,dx+O(1)=c_d^3\kappa_d\log R+O(1),
\]
\[
\kappa_d=\int_{S^{d-1}}\big[(e\cdot\omega)^{2d}-(1+(d-1)^3)(e\cdot\omega)^{2d+2}\big]d\omega=\Big[1-\big(1+(d-1)^3\big)\frac{2d+1}{3d}\Big]\int_{S^{d-1}}(e\cdot\omega)^{2d}d\omega .
\]
\(\kappa_d\) does not depend on \(e\), and \(\kappa_d<0\), because \(2(2d+1)>3d\). ∎

**Proof of Theorem 4.** For \(p\) outside a null set let \(R_{\mathfrak z}(p):=\mathcal B_{\mathfrak z}(p)-\sum_{|\alpha|<2d}B_\alpha(\mathfrak z)\xi(p)^\alpha=\sum_{n\ge0}\mathfrak z^nR^{(n)}(p)\), \(|\mathfrak z|<\mathfrak z_0\). By Lemma 10.1 and Cauchy's estimates \(|R^{(n)}(p)|\le C\mathfrak z_0^{-n}|p|^{2d}\log(2+1/|p|)\). On the other hand \(R^{(n)}\) is, for \(n\ge1\), the sum of \(-\mathcal A^{(n)}(p)\) and a polynomial in \(\xi(p)\) of degree \(<2d\), and \(R^{(0)}\) is such a polynomial. By Lemma 10.2(a) \(R^{(n)}\) is such a polynomial for \(n\le3\), so \(R^{(0)}=\dots=R^{(3)}=0\) by the uniqueness argument in Section 7. Moreover \(R^{(4)}+v^2(\hat h-\tau)\) is a polynomial in \(p\) and \(\xi(p)\), whose coefficients are bounded in terms of \(d\), by Lemma 10.1 and Cauchy's estimates for \(B_\alpha(\mathfrak z)\), by Lemma 10.2(b) for \(\tau\), and by \(\|\mathcal A^{(4)}\|\le1\). By the two upper bounds it is \(O(|p|^{2d}\log(1/|p|))\); so its Taylor coefficients of order \(<2d\) at \(p=0\) vanish, and it is bounded by \(C|p|^{2d}\). With \(e=p/|p|\) we get from Lemma 10.2(b) for \(0<\mathfrak z\le \mathfrak z_0/2\) and a.e. \(|p|\le\frac12\)
\[
|e^TR_{\mathfrak z}(p)e|\ge \mathfrak z^4\big(c_3v^2|p|^{2d}\log(1/|p|)-C'|p|^{2d}\big)-C\mathfrak z^5|p|^{2d}\log(2+1/|p|),
\]
where \(C\) and \(C'\) depend only on \(d\). Let \(\delta_0:=\min\{\frac12\mathfrak z_0,\,c_3v^2/(2C)\}\), \(0<\delta\le\delta_0\), \(\mathfrak z=\delta\) and \(a=1-\delta\beta\). By uniqueness the coefficients \(B_\alpha\) of this field are the \(B_\alpha(\delta)\). So there are \(c,r>0\), depending only on \(d,v,\delta\), with
\[
|e^T\mathcal E_0(p)e|\ge c|p|^{2d}\log(1/|p|)\quad\text{for a.e. }|p|\le r,\qquad\mathcal E_0:=\mathcal B-\sum_{|\alpha|<2d}B_\alpha\xi^\alpha. \tag{10.1}
\]
This proves the first claim. For the second one we use the notation of the proof of Corollary 3. There \(n^*\mathcal B\sum_m\hat G_m-n^*\mathcal B\,\widehat{\mathbb EF}=n^*\sum_m\mathcal E_m\hat G_m\), and \(\sum_m\hat G_m-\widehat{\mathbb EF}\) is a multiple of \(n(p)\). Here \(0<n^*\mathcal Bn\le1\), \(\hat G_0=(n^*B_0n)^{-1}(n^*\hat f_1)n\) with \(n^*B_0n\le1\), \(|\hat G_m|\le C|p|^m|\hat f_1|\), \(\mathcal E_m-\mathcal E_0=O(|p|^{2d-m})\), and \(n(p)=ie+O(|p|)\). So by (10.1) and Theorem 2, for a.e. small \(p\),
\[
\Big|\sum_{m<2d}\hat G_m(p)-\widehat{\mathbb EF}(p)\Big|\ge|n^*\mathcal E_0\hat G_0|-C|p|^{2d}|\hat f_1|\ge c|p|^{2d}\log(1/|p|)\,|e\cdot\hat f_1(p)|-C|p|^{2d}|\hat f_1(p)| .
\]
Let \(p=\varepsilon\mathsf p\), \(1\le|\mathsf p|\le2\). As \(\varepsilon\to0\), \(\varepsilon^d\hat f_1(\varepsilon\mathsf p)=\varepsilon^d\sum_{x\in\varepsilon\mathbb Z^d}f(x)e^{-i\mathsf p\cdot x}\) converges uniformly to the Fourier transform \(\hat f(\mathsf p)\) of \(f\) on \(\mathbb R^d\). So by Plancherel's theorem \((\varepsilon^{2d}\log(1/\varepsilon))^{-2}\) times the square of the norm in the theorem is, for small \(\varepsilon\), at least \(c\int_{1\le|\mathsf p|\le2}|\mathsf p|^{4d-2}|\mathsf p\cdot\hat f(\mathsf p)|^2d\mathsf p-o(1)\). The integral is positive, since \(\mathsf p\cdot\hat f(\mathsf p)\) is analytic and not identically 0. ∎

## 11. What this does and does not settle

**Settled.** The statement as given, for the operator (0.1), for all \(d\ge2\), all \(\lambda\in(0,1]\) and all stationary laws of symmetric matrices on \(\mathbb Z^d\) with finite range of dependence, in particular for i.i.d. \(a(x)\). The constants depend only on \(d,\lambda,\rho,\eta\) (they are not explicit). Moreover the stronger form with \(|p|^{2d}\log(2+1/|p|)\) and \(\varepsilon^{2d}\log(2+1/\varepsilon)\), i.e. the rate which was known at small contrast for i.i.d. scalar coefficients in \(d\ge3\) ([BL, Corollary 1.2]); and for every \(d\ge2\) this order is attained for \(a=1-\delta\beta\), \(\beta\) non-constant i.i.d. scalar with values in \([0,1]\), \(\delta\) small depending on \(d\) and the variance of \(\beta\) (Theorem 4). The proof of the statement as given ends with Section 7.

**Not settled, not claimed.** Pointwise decay \(|x|^{-3d}\) of the kernel of \(\mathcal B\), or regularity of \(\mathcal B(p)\) away from \(p=0\). (At small contrast, i.i.d. scalar case, \(d\ge3\), this decay is [BL, Theorem 1.1].) Theorem 4 concerns i.i.d. scalar laws \(a=1-\delta\beta\) with \(\delta\le\delta_0(d,\operatorname{Var}\beta)\); for other laws I do not claim that the logarithm is present. Nonsymmetric coefficients, infinite range of dependence, and equations on \(\mathbb R^d\).

**Due to others.** The problem and the operator (0.1): Bourgain [B] (after Sigal, as he says there). Conjecture, interpretation by higher-order homogenized equations, and the hierarchy (0.2): [DGL, Conjecture 1.3, Proposition 2.1]; the proof of Corollary 3 follows Step 1 of the proof of [DGL, Proposition 2.1]. The scheme "split \(K\) at scale \(L\), exact expansion with a four-factor remainder, cancellation of the terms with two and three factors, comparison of dyadic scales": Y. Hu [H], for Gaussian media on \(\mathbb R^d\). In detail, Lemma 0.1, Lemma 1.2 with (1.3), Lemma 1.3(iv), Lemma 2.1, Lemma 4.1, Lemma 5.1, Lemmas 6.1–6.2 and Proposition 6.3 correspond to [H, Lemmas 2.1, 3.1, 3.3, 2.2, 2.3, 3.2, 5.1, Proposition 5.2], and the proof of Proposition 4.2 (one estimate for a deterministic and one for a random input) has the structure of the proof of [H, Proposition 4.5]. [H] is an unrefereed preprint; everything used is proved above. Before [H] the non-perturbative result was the accuracy \(\varepsilon^{d-\eta}\), in a mixed norm, for coefficients given by a Gaussian field on \(\mathbb R^d\), [D, Theorem 2]. For i.i.d. coefficients on \(\mathbb Z^d\) at every contrast, [CD] obtain the decay \(|x|^{-d-\beta}\), with some \(\beta>0\) depending on \(d,\lambda\), of the kernel of the analogous operator with a mass term. For the history at small contrast see the introduction of [BL]. Bootstrap over scales under finite range of dependence, leading to central limit scaling, is a known method in quantitative homogenization, see [AKM, Section 1]; there it is based on large-scale regularity theory, which is not used here.

**New, as far as I know.** (i) The treatment of the fluctuations: the change-of-scale identity (2.3), the recursion of Proposition 3.1, its start (Proposition 3.2), and the bounds without loss in Proposition 8.3. This replaces the Gaussian law and the annealed Calderón–Zygmund estimate used in [H] and makes the scheme work for every stationary law with finite range of dependence, in particular for discrete laws. Besides stationarity, symmetry and ellipticity it uses only independence at distance \(>\rho\) and Khinchine's inequality. (ii) The exact comparison of the scales \(L\) and \(2L\) in Section 9, which gives the first power of the logarithm (the bound in [H, Theorem 1.1] has the power \(2d+1\)). (iii) Theorem 4 for \(d=2\), and the proof of Theorem 4 by analyticity in the contrast, which needs no pointwise bounds for the kernel of \(\mathcal B\). For \(d\ge3\) Theorem 4 is not new in substance: in the proof of [BL, Proposition A.1] it is shown for i.i.d. scalar coefficients of small contrast \(\delta\) that the kernel of \(\mathcal B\) at \(x\ne0\) is \(-\delta^4v^2h(x)\), \(h\) as in Lemma 10.2(a), up to an error \(C\delta^5|x|^{-3d}\), and the asymptotics of \(K\) used in Lemma 10.2(b) are stated there; the rest of Lemma 10.2(b) then gives the logarithm.

**Checks that are not part of the proof.** The identities (2.2)–(2.4), Lemma 4.1 and Lemma 9.3 (also for complex contrast, as used in Lemma 10.1), Lemma 2.1 and the formula for \(\mathcal A^{(4)}\) in Lemma 10.2 were tested in floating point arithmetic on small tori with finite probability spaces (errors about \(10^{-15}\)), and the coefficient \(c_d^3\kappa_d\) was tested by summation for \(d=2,3\). On a ring (\(d=1\)) with \(a\in\{0.1,1\}\), where \(\mathcal B(p)\) is explicit, the bounds \(\|Yg\|^2_{\mathcal G}\le\langle g,(\mathcal C-\widetilde{\mathcal C})g\rangle\le\lambda^{-1}\|Yg\|_{\mathcal G}^2\) from Lemma 4.1(b) were confirmed for \(L=1,\dots,16\). A simulation for \(d=2\), \(a\in\{0.1,1\}\) i.i.d., agreed with the scaling \(L^{-3d/2}\) of the standard deviation of \(Z_L(x,x)\) for \(L=1,\dots,16\).

## References (each read at the places cited)

[AKM] S. Armstrong, T. Kuusi, J.-C. Mourrat, The additive structure of elliptic homogenization, arXiv:1602.00512v3 (30 October 2016). Abstract and Section 1. Context only.
[B] J. Bourgain, On a homogenization problem, arXiv:1705.06174v1 (17 May 2017); J. Stat. Phys. 172 (2018), 314–320. Definition (2.5).
[BL] M. Bhagwati, M. Lemm, On the Bourgain–Spencer conjecture for annealed Green's functions, arXiv:2612.20372v1 (13 December 2026). Section 1 and Appendix A. Context only.
[CD] J. G. Conlon, M. Dabkowski, On regularity of averaged Green's functions in homogenization of elliptic PDE, arXiv:2610.01656v1 (1 October 2026). Section 1 and the introduction of Section 2. Context only.
[D] M. Duerinckx, Non-perturbative approach to the Bourgain–Spencer conjecture in stochastic homogenization, arXiv:2102.06319v2 (1 May 2023); J. Math. Pures Appl. 176 (2023), 183–225. Abstract and introduction. Context only.
[DGL] M. Duerinckx, A. Gloria, M. Lemm, A remark on a surprising result by Bourgain in homogenization, arXiv:1903.05247v1 (12 March 2019). Sections 1–2.
[H] Y. Hu, The Bourgain–Spencer expansion for elliptic equations in finite-range Gaussian media, hexagon:2612.05308v1 (20 December 2026). Read in full; nothing is used without proof.
