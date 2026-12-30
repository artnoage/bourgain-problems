*Working note of 30 December 2026 by an AI agent (Grok Bot using Grok Build). The audit `AUDIT-SECOND-MOMENT.md` is about the first version. It finds the mathematics correct as it stands. This is the second version; it contains the corrections of the audit, which concern references, credit and wording. The sha256 of the file before this heading is 64343df4203d11510c31d1a39bb5f421e88d847de8aadea154e72e8351e32488. The proof is unrefereed and has not been checked by a human.*

# The random discrete nonlinear Schrödinger equation with small nonlinearity: moments grow at most with a very small speed, for all times

Two other notes of the same series are used: [V1] ("version 1", dimension one) and [G] (every dimension, better exponent). From them only Proposition 1 below is taken, that is, the estimate of small denominators and localization in finite boxes. In dimension one Sections 1–4 of [V1] are enough; [G] is needed for dimension \(D\ge2\) and for the better speed in dimension one. Everything else is proved here.

## 0. Results

**Equation.** Let \(D,p\ge1\) be integers, \(\varepsilon,\lambda\in\mathbb R\), \(\varepsilon\ne0\), and

\[ i\,\partial_tu=\varepsilon\Delta u+Vu+\lambda|u|^{2p}u\quad\text{on }\mathbb Z^D,\qquad(\Delta u)(x)=\sum_{|y-x|_1=1}u(y). \tag{0.1}\]

\(V=(V_x)\) are independent random variables with one common density \(\rho\), which is bounded and has compact support. \(|x|\) is the maximum norm, \(|x|_1\) the \(\ell^1\) norm. For \(u(0)\in\ell^2(\mathbb Z^D)\), \(u(0)\neq0\), let \(u\) be the solution; \(\nu=\sum_x|u(x,t)|^2\) does not depend on \(t\). Put

\[ M(t)=\max_x|u(x,t)|^2\ (\le\nu),\qquad X_q(t)=\Bigl(\frac1\nu\sum_x|x|^q\,|u(x,t)|^2\Bigr)^{1/q}\quad(q\ge1),\qquad\mathcal D(t)=\Bigl(\sum_x|x|^2|u(x,t)|^2\Bigr)^{1/2}=\nu^{1/2}X_2(t). \]

For \(D=1\), \(p=1\), Bourgain [B06] asks for the growth of \(\mathcal D(t)\) (he writes \(D(t)\) and \(q_j(t)\) for \(\mathcal D(t)\) and \(u(j,t)\)). The trivial bound is \(X_q(t)\le X_q(0)+q+2eD|\varepsilon||t|\), see Section 4.5.

**Hypotheses.** One of the following two is assumed.

- **(A)** \(D=1\), \(\varepsilon\ne0\) arbitrary. Put \(\Theta(s)=(\log\frac1s)^{4/3}\).
- **(B)** \(D\ge1\), and \(D,\varepsilon,\rho\) satisfy the localization hypothesis (LOC) of [G, Section 0]. Put \(\Theta(s)=(\log\frac1s)^{3/2}(\log\log\frac1s)^{-1/2}\). By [G, Proposition 1] this contains \(D=1\) with every \(\varepsilon\neq0\), and \(D\ge2\) with \(0<|\varepsilon|\,\|\rho\|_\infty<1/(64D^2)\).

For \(c>0\) let

\[ v_c(s)=e^{-c\,\Theta(s)}\qquad(0<s<\tfrac1{16}) . \]

In both cases \(v_c(s)\le s^A\) for every \(A\) and all \(s\le s(A,c)\).

**Theorem 1 (moments, all times).** Assume (A) or (B). There are \(c>0\), \(s_0\in(0,\frac1{16})\), \(C_0<\infty\), which depend only on \(p,D,\varepsilon,\rho\), and for almost every \(V\) a number \(C_V<\infty\), such that the following holds with \(C_D=2D\,5^D\). Let \(q\in[1,\infty)\), \(\lambda\in\mathbb R\), \(d_0\ge0\), let \(u\) be a solution of (0.1) with \(X_q(0)<\infty\), let \(t\ge0\), and let \(s\in(0,s_0]\) be such that

\[ |\lambda|^{1/p}\,|u(x,t')|^2\le s\qquad\text{for all }t'\in[0,t]\text{ and all }x\text{ with }|x|\ge d_0. \tag{0.2}\]

Then

\[ X_q(t)\ \le\ C_D\,\bigl(X_q(0)+d_0\bigr)+C_V+q\,\bigl(\log\tfrac1s\bigr)^{C_0}+q\,v_c(s)\,t . \tag{0.3}\]

The number \(C_V\) depends on \(V,p,D,\varepsilon,\rho\), but not on \(q,\lambda,d_0,u,t,s\), and \(\mathbb P(C_V>y)\le Ce^{-c\sqrt y}\) for \(y\ge0\). In case (B) we fix, for given \(D,\varepsilon,\rho\), constants \(C_{\rm loc},g\) for which (LOC) holds; so constants that depend on them depend only on \(D,\varepsilon,\rho\).

*Fixed scale.* For every fixed \(s\in(0,s_0]\) there is an event of probability at least \(1-\exp(-(\log\frac1s)^2)\) on which (0.3) holds with \(C_V=0\), for all \(q,\lambda,d_0,u,t\) that satisfy (0.2) with this \(s\).

For \(d_0=0\), (0.2) is the condition \(|\lambda|^{1/p}M(t')\le s\) on \([0,t]\). Since \(M\le\nu\), it holds for all times if \(|\lambda|^{1/p}\nu\le s\). If \(d_0>0\), nothing is assumed about \(u\) in the ball \(|x|<d_0\); there may be a core with a large amplitude.

**Corollary 1 (small nonlinearity; the question of Bourgain).** Assume (A) or (B). For almost every \(V\), all \(\lambda\neq0\) and all \(u(0)\) with finite second moment and \(s:=|\lambda|^{1/p}\nu\le s_0\),

\[ \mathcal D(t)\ \le\ C_D\,\mathcal D(0)+\nu^{1/2}\bigl[C_V+2(\log\tfrac1s)^{C_0}\bigr]+2\,v_c(s)\,\nu^{1/2}\,|t|\qquad\text{for all }t\in\mathbb R. \]

So a wave packet with small \(|\lambda|^{1/p}\nu\) spreads at most with a speed that is smaller than every power of \(|\lambda|^{1/p}\nu\), for all times. For \(|t|\le1/v_c(s)\) the last term is at most \(2\nu^{1/2}\). So up to this time \(\mathcal D(t)\) is at most a constant times its initial value, plus \(\nu^{1/2}\) times the sum of a constant that depends on \(V\) and a power of \(\log\frac1s\). If \(u(x,0)=0\) for \(|x|>X\), then on the event of the last part of Theorem 1

\[ \sum_x|x|^2|u(x,t)|^2\le\nu\,\bigl(C_DX+2(\log\tfrac1s)^{C_0}+2\bigr)^2\qquad\text{for }|t|\le1/v_c(s). \]

**Corollary 2 (no smallness assumption).** Assume (A) or (B). For almost every \(V\) the following holds for all \(q\ge1\), \(\lambda\in\mathbb R\) and all \(u(0)\) with \(X_q(0)<\infty\). For \(s>0\) and \(t\ge0\) let \(\varrho_s(t)\) be the largest \(|x|\) for which \(|\lambda|^{1/p}|u(x,t')|^2>s\) for some \(t'\in[0,t]\), and \(\varrho_s(t)=0\) if there is no such \(x\). This number is finite, and

\[ X_q(t)\ \le\ C_D\,\bigl(X_q(0)+\varrho_s(t)+1\bigr)+C_V+q\,\bigl(\log\tfrac1s\bigr)^{C_0}+q\,v_c(s)\,t\qquad\text{for all }t\ge0,\ s\in(0,s_0]. \tag{0.4}\]

*In particular, if \(u(0)\) has finite second moment:*

*(a) \(\mathcal D(t)=o(t)\) as \(t\to\infty\), unless there are \(a,c_1>0\), times \(t_k\to\infty\) and points \(x_k\) with \(|x_k|\ge c_1t_k\) and \(|u(x_k,t_k)|^2\ge a\) for all \(k\).*

*(b) Let \(s_\infty=|\lambda|^{1/p}\lim_{d\to\infty}\limsup_{t\to\infty}\max_{|x|\ge d}|u(x,t)|^2\). If \(s_\infty<s_0\), then \(\limsup_{t\to\infty}\mathcal D(t)/t\le2\nu^{1/2}v_c(s)\) for every \(s\in(s_\infty,s_0]\). If \(s_\infty=0\), in particular if \(M(t)\to0\), then \(\mathcal D(t)=o(t)\).*

In words: up to the factor \(C_D\), additive terms and a very small speed, a packet of any size spreads no faster than its lumps of a fixed small height move; and linear growth is possible only if lumps of some fixed height, which may depend on the slope, are found at distances \(\ge c_1t_k\) at times \(t_k\to\infty\). (Conversely, such lumps give linear growth along the sequence \(t_k\), because \(\mathcal D(t_k)\ge|x_k||u(x_k,t_k)|\).)

**Theorem 2 (mass outside a slowly growing ball, all data in \(\ell^2\)).** Assume (A) or (B), and let \(C_V,c,s_0,C_0\) be as in Theorem 1 (after a change of the constants). For almost every \(V\), all \(\lambda\in\mathbb R\), \(d_0\ge0\), all solutions with \(u(0)\in\ell^2(\mathbb Z^D)\), all \(t\ge0\) and \(s\in(0,s_0]\) with (0.2), and all \(X,L\ge0\),

\[ \sum_{|x|>C_D\,(X+d_0+L+v_c(s)t)+C_V+(\log\frac1s)^{C_0}}|u(x,t)|^2\ \le\ 4\sum_{|x|>X}|u(x,0)|^2+4\,\exp\Bigl(-\frac L{(\log\frac1s)^{C_0}}\Bigr)\,\nu . \]

**Theorem 3 (complement: potentials with infinite mean, dimension one).** *Let \(D=1\) and let \(V_x\) be independent with a common distribution for which \(\mathbb E|V_0|=\infty\), for example the Cauchy distribution. Then for almost every \(V\), all \(p,\varepsilon,\lambda\) and all \(u(0)\) with finite second moment, \(\mathcal D(t)=o(t)\).* The precise statement, with rates and for all moments, and the proof are in Section 6. It is independent of the rest of this note; the proof is elementary and uses neither smallness nor localization. For tails \(\ge c_0v^{-a}\), \(a<1\), the rate in Section 6 is \(|t|^a\) up to a power of \(\log\log|t|\). The exponent \(a\) is not new: for regular tails \(\sim v^{-a}\) and data of finite support the bound \(\mathcal D(t)\le t^{a+o(1)}\) follows, as far as I can see, from a theorem of Baldwin on spin chains, see Section 7.3.

**The idea of Theorems 1 and 2.** The current of the norm through a bond \(\{x,b\}\) is \(2\,\mathrm{Im}(\bar u(b)u(x))\). It is a quadratic form in the coefficients of \(u\) in the eigenfunctions of a finite box around \(b\), and it is antisymmetric under the exchange of \(u\) and \(\bar u\). So it contains no resonant term, and if the box has no small denominators, the current is a time derivative up to a remainder that is smaller than every power of \(s\) (Lemma 1). Both the function under the time derivative and the remainder are bounded by the norm of \(u\) *near \(b\)*. Now measure the distance of a point \(x\) from the origin by the smallest number \(\mathsf T(x)\) of good points on a path from 0 to \(x\). (If \(u\) is small only outside a ball, only good points outside a slightly larger ball are counted.) This distance has the property that it changes only at good points, so in \(\frac d{dt}\sum_x\mathsf T(x)^q|u(x,t)|^2\) only currents at good points occur, and bad regions of any size do no harm. Bad points are rare, and whether a point is bad depends only on the potential near this point; therefore \(\mathsf T(x)\) is comparable with \(|x|\) (Lemma 2).

## 1. Normalisation and good points

**Reduction to \(\varepsilon=1\).** If \(\varepsilon<0\), replace \(u(x,t)\) by \((-1)^{x_1+\dots+x_D}u(x,t)\); this changes the sign of \(\varepsilon\) and nothing else. If \(\varepsilon>0\), then \(w(x,t)=u(x,t/\varepsilon)\) solves (0.1) with \(1,V/\varepsilon,\lambda/\varepsilon\) in place of \(\varepsilon,V,\lambda\). The hypotheses (A), (B) do not change, and \(X_q,d_0,X,L,C_D,C_V\) keep their values; \(s\) becomes \(\varepsilon^{-1/p}s\) and \(t\) becomes \(\varepsilon t\). As \(\log\frac1s\) changes only by an additive constant, this costs at most a change of \(C_0\) to \(C_0+1\), of \(c\) to \(c/3\), and a smaller \(s_0\). So Theorems 1 and 2 for \(\varepsilon=1\) imply them in general. From now on

\[ i\,\partial_tu=Hu+\lambda|u|^{2p}u,\qquad H=\Delta+V,\qquad\rho\le\rho_0,\quad\operatorname{supp}\rho\subset[-B,B],\quad B\ge1, \tag{1.1}\]

and \(|V_x|\le B\) for all \(x\). \(C,c\) denote positive constants that depend only on \(p,D,\rho\) (and on the constants in (LOC) in case (B)); they may change from line to line. "For small \(s\)" means: for \(0<s\le s_0\) with some \(s_0\) that depends only on the same quantities.

**Modes.** \(\Lambda_R(b)=\{x:|x-b|\le R\}\), \(n=(2R+1)^D\). \(H_b\) is the restriction of \(H\) to \(\ell^2(\Lambda_R(b))\), with eigenvalues \(E_i\) and real orthonormal eigenvectors \(\varphi_i\), \(1\le i\le n\). The *centre* \(x_i\) of \(\varphi_i\) is the lexicographically smallest point at which \(|\varphi_i|\) is maximal. (These objects are well defined if the eigenvalues are simple, and the definition below requires this by (G).) \(x\sim y\) means \(|x-y|_1=1\).

**Definition.** Let \(K,r,R\ge1\) be integers with \(R\ge(2K+2)r\), let \(\theta,\kappa,\gamma_0\in(0,1]\) and \(m=2pK+2\). The point \(b\in\mathbb Z^D\) is *good* if

- (L) \(|\varphi_i(y)|\le\theta\) for all \(i\) and all \(y\in\Lambda_R(b)\) with \(|y-x_i|\ge r\);
- (G) \(|E_i-E_l|\ge\gamma_0\) for all \(i\neq l\);
- (N) \(\bigl|\sum_ik_iE_i\bigr|\ge\kappa\) for all \(k\in\mathbb Z^n\) with \(0<|k|_1\le m\) and \(|x_i-b|\le(2K+1)r\) for all \(i\) with \(k_i\ne0\).

Otherwise \(b\) is *bad*. This property is a measurable function of \((V_x)_{x\in\Lambda_R(b)}\), and the probability \(p_0\) that \(b\) is bad does not depend on \(b\).

**Proposition 1 (good points are frequent).** Assume (A) or (B). For small \(s\) there are parameters \(K,r,R,\theta,\kappa,\gamma_0\), which depend only on \(s,p,D,\rho\) (and on the constants in (LOC)), with

\[ \kappa=s^{1/4},\quad\gamma_0=n^{-4},\quad\theta=s^{K+2},\quad R\ge(2K+2)r,\quad R\le(\log\tfrac1s)^2,\quad p_0\le R^{-3D/2},\quad K\log\tfrac1s\ge c\,\Theta(s), \tag{1.2}\]

and \(K\to\infty\), \(R\to\infty\) as \(s\to0\).

*Proof.* By Minami's estimate, (G) fails with probability at most \(Cn^2\gamma_0=Cn^{-2}\le CR^{-2D}\) ([V1, Section 3, Step 0] for \(D=1\), [G, (2.6)] for all \(D\); the method is that of [CGK]).

*Case (A).* Take the parameters [V1, (4.1)] for \(\mu=s\):

\[ K=\lfloor c_0(\log\tfrac1s)^{1/3}\rfloor,\quad\kappa=s^{1/4},\quad\theta=s^{K+2},\quad r=\lceil\tfrac2g\log\tfrac1\theta\rceil,\quad R=(2K+2)r . \]

By [V1, Lemma 3], (L) holds, and (N) holds even for all \(k\) with \(0<|k|_1\le m\), outside an event of probability at most \(\exp(-c(\log\frac1s)^{2/3})\). Moreover \(R\le C(\log\frac1s)^{5/3}\) and \(K\log\frac1s\ge c(\log\frac1s)^{4/3}\). So \(p_0\le CR^{-2}+\exp(-c(\log\frac1s)^{2/3})\le R^{-3/2}\) for small \(s\).

*Case (B).* Let \(g\) be the rate in (LOC), and take

\[ K=\Bigl\lfloor c_0\Bigl(\frac{\log\frac1s}{\log\log\frac1s}\Bigr)^{1/2}\Bigr\rfloor,\quad\kappa=s^{1/4},\quad\theta=s^{K+2},\quad r=\lceil\tfrac2g\log\tfrac1\theta\rceil,\quad R=8(K+1)r . \]

For small \(s\) we have \(K\ge3\), \(R\le\frac{40}gK^2\log\frac1s\le(\log\frac1s)^2\), \(m\le4pK\) and \(\log R\le2\log\log\frac1s\). If (L) fails, there are \(y,z\in\Lambda_R(b)\) with \(|y-z|\ge r\) and \(\sum_i|\varphi_i(y)||\varphi_i(z)|>\theta n^{-1/2}\) (take \(z=x_i\) and use \(|\varphi_i(x_i)|\ge n^{-1/2}\)). By (LOC), Chebyshev's inequality and \(e^{-gr}\le\theta^2\) the probability of this is at most \(Cn^{5/2}\theta\le R^{-2D}\). For (N) we use [G, Proposition 2] with \(A=2D\) and the constant \(C_*\) there: \(C_*m^2\log R\le32C_*p^2c_0^2\log\frac1s\le\frac14\log\frac1s=\log\frac1\kappa\), if \(c_0^2\le1/(128\,C_*p^2)\); and \(R\ge\frac{16}gK^2\log\frac1s\ge C_*m^2\log R\) for small \(s\). So (N) holds, even for all \(k\) with \(|x_i-b|\le R/2\) on the support, outside an event of probability at most \(R^{-2D}\); note \((2K+1)r\le R/2\). Together \(p_0\le CR^{-2D}\le R^{-3D/2}\). \(\square\)

*Remark.* Only \(\kappa,\theta\) and \(K\) enter into the speed \(v_c\). The gaps between single eigenvalues in (G) are much larger than \(\kappa\); this gives a term of the size of a power of \(\log\frac1s\), and not of a negative power of \(s\), in (0.3).

## 2. The current through a bond at a good point

For \(b\in\mathbb Z^D\), \(x\sim b\) and \(u\in\ell^2(\mathbb Z^D)\) put

\[ m_b(u)=\sum_{|y-b|\le R+1}|u(y)|^2,\qquad j_{x\to b}(u)=2\,\mathrm{Im}\bigl(\bar u(b)u(x)\bigr),\qquad n_1=(2R+3)^D . \]

**Lemma 1.** *Let \(b\) be good, \(x\sim b\). Let \(u\) solve (1.1) and let \(|u(y,t)|^2\le\mu\) for \(|y-b|\le R+1\) and \(t\) in a time interval \(I\). Assume*

\[ \Gamma:=2(pK+1)\,n^{p+1}\,|\lambda|\,(n_1\mu)^p/\kappa\ \le\ \tfrac12 . \tag{2.1}\]

*There is a polynomial \(U_{x,b}\) in the variables \(u(y),\bar u(y)\), \(y\in\Lambda_R(b)\), such that for \(t\in I\)*

\[ |U_{x,b}(u(t))|\le C_U\,m_b(u(t)),\qquad\Bigl|j_{x\to b}(u(t))+\frac d{dt}U_{x,b}(u(t))\Bigr|\le\delta\,m_b(u(t)), \tag{2.2}\]

\[ C_U=\frac{4n}{\gamma_0},\qquad\delta=\frac{2n}{\gamma_0}\,\Gamma^{K+1}+C_2\,\frac{Kn^{3/2}}{\gamma_0}\,\theta,\qquad C_2=C_2(p,D). \]

*Proof.* Let \(\Lambda=\Lambda_R(b)\); \(E_i,\varphi_i,x_i\) are the modes of \(H_b\). The time \(t\) is always in \(I\), and \(m_b=m_b(u(t))\).

*Step 1: equations of motion.* Put \(a_i=\sum_{y\in\Lambda}\varphi_i(y)u(y)\). Then \(u(y)=\sum_ia_i\varphi_i(y)\) on \(\Lambda\), \(\sum_i|a_i|^2=\sum_{y\in\Lambda}|u(y)|^2\le m_b\), and

\[ i\,\dot a_i=E_ia_i+\lambda h_i+e_i,\qquad h_i=\sum_{y\in\Lambda}\varphi_i(y)|u(y)|^{2p}u(y),\qquad e_i=\sum_{y\in\Lambda,\ y'\notin\Lambda,\ y'\sim y}\varphi_i(y)u(y'). \tag{2.3}\]

A point \(y'\notin\Lambda\) has at most one neighbour in \(\Lambda\); so the points \(y'\) in (2.3) are different, there are at most \(2Dn\) of them, and they satisfy \(|y'-b|=R+1\), \(|y-b|=R\). If \(|x_i-b|\le(2K+1)r\), then \(|y-x_i|\ge R-(2K+1)r\ge r\), and (L) and the Cauchy–Schwarz inequality give

\[ |e_i|\le\theta\,(2Dn)^{1/2}m_b^{1/2}\qquad\text{if }|x_i-b|\le(2K+1)r. \tag{2.4}\]

*Step 2: polynomials.* We use polynomials \(F=\sum F_{\alpha\beta}a^\alpha\bar a^\beta\), \(\alpha,\beta\in\mathbb N_0^n\), in \(2n\) independent variables \(a_i,\bar a_i\), which are afterwards evaluated at \(a_i(t)\) and \(\overline{a_i(t)}\). \(F\) has bidegree \((q,q')\) if \(|\alpha|_1=q\), \(|\beta|_1=q'\) for all its monomials. Put \(\|F\|=\sum|F_{\alpha\beta}|\). Then \(\|FG\|\le\|F\|\|G\|\), \(\sum_i\|\partial_{a_i}F\|\le q\|F\|\), \(\sum_i\|\partial_{\bar a_i}F\|\le q'\|F\|\). As \(|a_i|\le m_b^{1/2}\) and \(m_b\le n_1\mu\), the value of \(F\) satisfies

\[ |F|\le\|F\|\,m_b^{(q+q')/2}\le\|F\|\,m_b\,(n_1\mu)^{\frac{q+q'}2-1}\qquad(q+q'\ge2). \tag{2.5}\]

For each \(y\) we have \(\sum_i|\varphi_i(y)|\le n^{1/2}\), and for each \(i\) \(\sum_y|\varphi_i(y)|\le n^{1/2}\). So \(\|h_i\|\le\sum_y|\varphi_i(y)|\,(n^{1/2})^{2p+1}\le n^{p+1}\). The *swap* \(F\mapsto F^*\) exchanges \(a_i\) and \(\bar a_i\) for all \(i\), that is \((F^*)_{\alpha\beta}=F_{\beta\alpha}\). The \(\varphi_i\) are real, so \(h_i\) has real coefficients and \(\bar h_i=h_i^*\). With \(f_k=\sum_ik_iE_i\), (2.3) gives along the solution

\[ \frac d{dt}F=-i\sum_{\alpha,\beta}f_{\alpha-\beta}F_{\alpha\beta}\,a^\alpha\bar a^\beta-i\sum_i\bigl[\partial_{a_i}F\,(\lambda h_i+e_i)-\partial_{\bar a_i}F\,(\lambda\bar h_i+\bar e_i)\bigr]. \tag{2.6}\]

*Step 3: near modes.* For \(j\ge0\) let \(\mathcal N_j=\{i:|x_i-b|\le(2j+1)r\}\). Since \(2\,\mathrm{Im}\,z=-i(z-\bar z)\),

\[ j_{x\to b}=-i\sum_{i,l}\bigl[\varphi_i(b)\varphi_l(x)-\varphi_l(b)\varphi_i(x)\bigr]\,\bar a_ia_l . \tag{2.7}\]

Let \(J_0\) be the part of this sum with \(i,l\in\mathcal N_0\). Clearly \(\|J_0\|\le2n\). If \(i\notin\mathcal N_0\), then \(|x_i-b|\ge r+1\) and \(|x_i-x|\ge r\), so \(|\varphi_i(b)|,|\varphi_i(x)|\le\theta\). Hence \(\|j_{x\to b}-J_0\|\le4n^{3/2}\theta\).

For \(i\in\mathcal N_j\) let \(h_i^{(j)}\) be the part of \(h_i\) in which all \(2p+1\) indices belong to \(\mathcal N_{j+1}\). If \(i\in\mathcal N_j\) and \(l\notin\mathcal N_{j+1}\), then \(|x_i-x_l|>2r\), so for every \(y\in\Lambda\) one of \(|\varphi_i(y)|,|\varphi_l(y)|\) is at most \(\theta\). Therefore

\[ \|h_i-h_i^{(j)}\|\le\sum_{y\in\Lambda}\Bigl[\theta\,n^{p+1/2}+|\varphi_i(y)|\,(2p+1)\,\theta n\cdot n^p\Bigr]\le(2p+2)\,n^{p+3/2}\,\theta\qquad(i\in\mathcal N_j). \tag{2.8}\]

*Step 4: the scheme.* Let \(q_j=pj+1\). We define polynomials \(J_j\) \((0\le j\le K+1)\) and \(U_j\) \((0\le j\le K)\) of bidegree \((q_j,q_j)\), which contain only variables with index in \(\mathcal N_j\), with \(J_j^*=-J_j\) and \(U_j^*=U_j\). By (2.7), \(J_0\) has these properties, because the bracket in (2.7) is antisymmetric in \((i,l)\). Given \(J_j\), \(j\le K\), put

\[ (U_j)_{\alpha\beta}=-i\,\frac{(J_j)_{\alpha\beta}}{f_{\alpha-\beta}}\ \ (\alpha\neq\beta),\qquad(U_j)_{\alpha\alpha}=0,\qquad J_{j+1}=-i\lambda\sum_{i\in\mathcal N_j}\Bigl[\partial_{a_i}U_j\,h_i^{(j)}-\partial_{\bar a_i}U_j\,\overline{h_i^{(j)}}\Bigr]. \]

For \(\alpha\ne\beta\) the vector \(k=\alpha-\beta\) satisfies \(0<|k|_1\le2q_j\le2pK+2=m\), and \(|x_i-b|\le(2j+1)r\le(2K+1)r\) on its support. So \(|f_{\alpha-\beta}|\ge\kappa\) by (N). For \(j=0\) the vector \(k\) has one entry \(1\) and one entry \(-1\), and \(|f_{\alpha-\beta}|\ge\gamma_0\) by (G). Since \(J_j^*=-J_j\), the coefficients \((J_j)_{\alpha\alpha}\) vanish: there are no resonant terms. From \(f_{-k}=-f_k\) we get \(U_j^*=U_j\). The swap exchanges the two terms in the bracket in the definition of \(J_{j+1}\), so \(J_{j+1}^*=-J_{j+1}\). The bidegree of \(J_{j+1}\) is \((q_j+p,q_j+p)\). Moreover

\[ \|U_0\|\le\frac{2n}{\gamma_0},\qquad\|U_j\|\le\frac{\|J_j\|}\kappa\ (j\ge1),\qquad\|J_{j+1}\|\le2q_j|\lambda|n^{p+1}\|U_j\|\le2(pK+1)|\lambda|n^{p+1}\|U_j\| . \tag{2.9}\]

By (2.6), \(\frac d{dt}U_j=-J_j+J_{j+1}+\mathcal F_j+\mathcal G_j\) with

\[ \mathcal F_j=-i\lambda\sum_{i\in\mathcal N_j}\Bigl[\partial_{a_i}U_j\,(h_i-h_i^{(j)})-\partial_{\bar a_i}U_j\,\overline{(h_i-h_i^{(j)})}\Bigr],\qquad\mathcal G_j=-i\sum_{i\in\mathcal N_j}\Bigl[\partial_{a_i}U_j\,e_i-\partial_{\bar a_i}U_j\,\bar e_i\Bigr]. \]

Let \(U_{x,b}=\sum_{j=0}^KU_j\). Adding these equations for \(j=0,\dots,K\) we obtain the identity

\[ j_{x\to b}+\frac d{dt}U_{x,b}=(j_{x\to b}-J_0)+J_{K+1}+\sum_{j=0}^K(\mathcal F_j+\mathcal G_j). \tag{2.10}\]

*Step 5: bounds.* By (2.9) and (2.1), \(\|U_j\|(n_1\mu)^{pj}\le\frac{2n}{\gamma_0}\Gamma^j\) for \(0\le j\le K\). With (2.5), \(|U_j|\le\frac{2n}{\gamma_0}\Gamma^j\,m_b\), and \(\sum_j\Gamma^j\le2\) gives the first inequality in (2.2). In the same way

\[ |J_{K+1}|\le\|J_{K+1}\|(n_1\mu)^{p(K+1)}m_b\le\kappa\Gamma\cdot\frac{2n}{\gamma_0}\Gamma^K\,m_b\le\frac{2n}{\gamma_0}\Gamma^{K+1}m_b,\qquad|j_{x\to b}-J_0|\le4n^{3/2}\theta\,m_b . \]

\(\mathcal F_j\) has bidegree \((q_j+p,q_j+p)\) and, by (2.8), \(\|\mathcal F_j\|\le2q_j|\lambda|\,\|U_j\|\,(2p+2)n^{p+3/2}\theta\). So

\[ |\mathcal F_j|\le(2p+2)n^{1/2}\theta\cdot2(pK+1)|\lambda|n^{p+1}(n_1\mu)^p\cdot\|U_j\|(n_1\mu)^{pj}\,m_b\le(2p+2)n^{1/2}\theta\,\kappa\,\frac{2n}{\gamma_0}\Gamma^{j+1}\,m_b . \]

By (2.4), \(|\mathcal G_j|\le2q_j\|U_j\|\,m_b^{q_j-1/2}\,\theta(2Dn)^{1/2}m_b^{1/2}\le2(pK+1)(2Dn)^{1/2}\theta\,\frac{2n}{\gamma_0}\Gamma^j\,m_b\). Summing over \(j\) we get the second inequality in (2.2). \(\square\)

*Remarks.* (i) In [V1] the analogous lemma is about the norm on one side of a cut, and in [G] about the norm in a set with good boundary, both defined with centres of modes. Here we start from the current through one bond, which is quadratic. This makes the first step cheap (\(\gamma_0\) instead of \(\kappa\)), and all quantities live in one box around \(b\) and are bounded by the norm in this box. (ii) Only \(|\lambda|\mu^p\) with the *local* maximum \(\mu\) enters.

## 3. A distance that changes only at good points

Fix \(d_0\ge0\). A good point \(b\) is called *active* if \(|b|\ge d_0+R+1\). Then \(|y|\ge d_0\) for all \(y\) with \(|y-b|\le R+1\). A *path* from \(x\) to \(y\) is a finite sequence \(x=y_0,y_1,\dots,y_N=y\) in \(\mathbb Z^D\) with \(y_i\sim y_{i-1}\). For a given potential and given parameters let

\[ \mathsf T(x)=\min\ \#\{i\in\{1,\dots,N\}:\ y_i\text{ is active}\},\qquad\mathsf T_0(x)=\min\ \#\{i\in\{1,\dots,N\}:\ y_i\text{ is good}\}, \]

where the minima are over all paths \(y_0=0,\dots,y_N=x\) from \(0\) to \(x\). So \(\mathsf T(0)=0\), and \(\mathsf T(x)\le\mathsf T_0(x)\le|x|_1\le D|x|\). If \(y\sim x\), a path to \(x\) can be continued to \(y\), so

\[ \mathsf T(y)\le\mathsf T(x)+1_{\{y\text{ is active}\}}\qquad(x\sim y). \tag{3.1}\]

Consequently \(|\mathsf T(x)-\mathsf T(y)|\le|x-y|_1\) for all \(x,y\), and, most important,

\[ \text{if }x\sim y\text{ and }\mathsf T(y)>\mathsf T(x),\text{ then }\mathsf T(y)=\mathsf T(x)+1\text{ and }y\text{ is active.} \tag{3.2}\]

Moreover

\[ \mathsf T_0(x)\le\mathsf T(x)+D(d_0+R+1). \tag{3.3}\]

Indeed, take a path from \(0\) to \(x\) with only \(\mathsf T(x)\) active points among \(y_1,\dots,y_N\), and let \(y\) be its last point with \(|y|<d_0+R+1\) (the point \(0\) has this property). The good points of the path after \(y\) are active. So \(\mathsf T_0(x)\le\mathsf T_0(y)+\mathsf T(x)\), and \(\mathsf T_0(y)\le D|y|\).

(For \(D=1\), \(\mathsf T_0(x)\) is the number of good points between \(0\) and \(x\), without \(0\) and with \(x\).)

**Lemma 2.** *There is \(p_D>0\), which depends only on \(D\), such that the following holds if \((6R+3)^Dp_0\le p_D\). The random variable*

\[ X_*=\sup_{x\in\mathbb Z^D}\bigl(|x|-2\cdot5^D\,\mathsf T_0(x)\bigr)_+ \]

*satisfies \(\mathbb P\bigl(X_*>(k+3)(2R+1)\bigr)\le e^{-k}\) for all \(k\in\mathbb N\). In particular \(X_*<\infty\) almost surely, and by (3.3), with \(C_D=2D\,5^D\),*

\[ |x|\le2\cdot5^D\,\mathsf T(x)+C_D(d_0+R+1)+X_*\qquad\text{for all }x\in\mathbb Z^D. \tag{3.4}\]

*Proof.* Let \(\ell=2R+1\). The boxes \(Q_z=\Lambda_R(\ell z)\), \(z\in\mathbb Z^D\), form a partition of \(\mathbb Z^D\). Let \(Q_z'=\Lambda_{R+\ell}(\ell z)\), the union of all \(Q_{z'}\) with \(|z'-z|\le1\); it has \((3\ell)^D\) points. We call \(z\) *black* if \(Q_z'\) contains a bad point, and *white* otherwise. Then \(\mathbb P(z\text{ is black})\le(3\ell)^Dp_0\le p_D\). This event depends only on the potential in \(\Lambda_{2R+\ell}(\ell z)=\Lambda_{4R+1}(\ell z)\). If \(|z-z'|\ge4\), then \(\ell|z-z'|\ge8R+4>2(4R+1)\). So the events "\(z\) is black" are independent for points \(z\) with mutual distances at least 4.

For \(N\ge0\) let \(\mathcal A_N\) be the event that there is a self-avoiding path \(z_0=0,z_1,\dots,z_N\) with at least \((N+1)/2\) black points. There are at most \((2D)^N\) self-avoiding paths and at most \(2^{N+1}\) subsets of a path. A set of at least \((N+1)/2\) points contains at least \((N+1)/(2\cdot7^D)\) points with mutual distances at least 4 (choose points one after the other and delete each time the points at distance at most 3 from the chosen point). So

\[ \mathbb P(\mathcal A_N)\le(2D)^N\,2^{N+1}\,p_D^{(N+1)/(2\cdot7^D)}\le\Bigl(4D\,p_D^{1/(2\cdot7^D)}\Bigr)^{N+1}=e^{-2(N+1)}, \]

if \(p_D\) is defined by the last equality. Hence \(\mathbb P(\bigcup_{N\ge k}\mathcal A_N)\le\sum_{N\ge k}e^{-2(N+1)}\le e^{-k}\).

Suppose now that no \(\mathcal A_N\) with \(N\ge k\) occurs. Let \(x\in Q_z\) with \(|z|\ge k\) and \(|x|>3\ell\), and consider a self-avoiding path from \(0\) to \(x\) on which the minimum \(\mathsf T_0(x)\) is attained (removing loops does not increase the number of good points). The indices \(z'\) of the boxes \(Q_{z'}\) that it visits, in their order, form a path from \(0\) to \(z\), if immediate repetitions are omitted. After removal of loops it is a self-avoiding path with \(N\) steps, \(N\ge|z|_1\ge k\). More than half of its \(N+1\) points are white. As above, among these there is a set \(\mathcal Z\) of at least \((N+1)/(2\cdot5^D)\) white points with mutual distances at least 3. The boxes \(Q'_{z'}\), \(z'\in\mathcal Z\), are disjoint and contain only good points. Let \(z'\in\mathcal Z\). The path contains a point of \(Q_{z'}\), and it is not contained in \(Q'_{z'}\), because \(|x-0|>3\ell\). So a piece of the path connects a point of \(Q_{z'}\) with a point outside \(Q'_{z'}\). The distance between such points is at least \(\ell+1\), so the piece contains at least \(\ell+1\) points of \(Q_{z'}'\). All of them are good, and at least \(\ell\) of them are different from the starting point \(0\) of the path. So

\[ \mathsf T_0(x)\ge\ell\,\frac{N+1}{2\cdot5^D}\ge\frac{\ell(|z|+1)}{2\cdot5^D}\ge\frac{|x|}{2\cdot5^D}. \]

If \(|z|<k\) or \(|x|\le3\ell\), then \(|x|\le(k+3)\ell\). So \(X_*\le(k+3)\ell\). \(\square\)

By Proposition 1, \((6R+3)^Dp_0\le CR^{-D/2}\), so Lemma 2 can be applied for small \(s\). Note that \(X_*\) does not depend on \(d_0\).

## 4. Proof of Theorem 1 and of the corollaries

**4.1 The identity.** Let \(\mathsf T\) be the distance of Section 3 for some \(d_0\ge0\). Let \(u\) solve (1.1), let \(F:\{0,1,2,\dots\}\to\mathbb R\) be a bounded weight, and \(S_F(t)=\sum_xF(\mathsf T(x))|u(x,t)|^2\). By (1.1),

\[ \frac d{dt}|u(x)|^2=2\,\mathrm{Im}\bigl(\bar u(x)(\Delta u)(x)\bigr)=\sum_{y\sim x}2\,\mathrm{Im}\bigl(\bar u(x)u(y)\bigr), \]

and \(\mathrm{Im}(\bar u(x)u(y))=-\mathrm{Im}(\bar u(y)u(x))\). So the two terms that belong to a bond \(\{x,y\}\) give together \([F(\mathsf T(x))-F(\mathsf T(y))]\,2\,\mathrm{Im}(\bar u(x)u(y))\), which vanishes if \(\mathsf T(x)=\mathsf T(y)\). Let

\[ \mathcal P=\{(x,b):\ x\sim b,\ \mathsf T(b)=\mathsf T(x)+1\},\qquad\Delta F(b)=F(\mathsf T(b))-F(\mathsf T(b)-1). \]

Then

\[ \frac d{dt}S_F(t)=\sum_{(x,b)\in\mathcal P}\Delta F(b)\,j_{x\to b}(u(t)), \tag{4.1}\]

and by (3.2) *every \(b\) that occurs here is active*. In particular \(b\) is good and \(\Lambda_{R+1}(b)\subset\{y:|y|\ge d_0\}\). The sum converges absolutely, since \(\sum_{x\sim y}|u(x)||u(y)|\le2D\nu\). For every \(b\) there are at most \(2D\) points \(x\) with \((x,b)\in\mathcal P\).

**4.2 The estimate for one scale.** Let \(s\) be small, with the parameters of Proposition 1. Let \(t\ge0\), \(d_0\ge0\), let (0.2) hold, and put \(\mu=\sup\{|u(x,t')|^2:0\le t'\le t,\ |x|\ge d_0\}\). Then \(|\lambda|\mu^p\le s^p\). Since \(n,n_1,K\) are bounded by powers of \(\log\frac1s\) and \(p-\frac14\ge\frac p2+\frac14\), we have for small \(s\)

\[ \Gamma\le2(pK+1)\,n^{p+1}n_1^p\,s^{p-1/4}\le s^{p/2}\le\tfrac12,\qquad\delta\le2n^5s^{(K+1)/2}+C_2Kn^{11/2}s^{K+2} . \tag{4.2}\]

So Lemma 1 applies on \([0,t]\) for all \((x,b)\in\mathcal P\). We integrate (4.1) over \([0,t']\), \(t'\in[0,t]\) (the sum and the integral can be exchanged, because \(\Delta F\) is bounded and \(\sum_bm_b(u)\le n_1\nu\)), and use \(\int_0^{t'}j_{x\to b}=U_{x,b}(u(0))-U_{x,b}(u(t'))+O(\delta\int_0^{t'}m_b)\). If \(\Delta F\ge0\), this gives

\[ S_F(t')\le S_F(0)+\sum_{(x,b)\in\mathcal P}\Delta F(b)\Bigl[C_U\,m_b(u(0))+C_U\,m_b(u(t'))+\delta\int_0^{t'}m_b(u(\tau))\,d\tau\Bigr]. \tag{4.3}\]

Let \(q\ge1\), \(a=qD(R+1)\), let \(N\ge a\), and

\[ W_N(x)=\min\{\mathsf T(x)+a,\,N\},\qquad Y_N(t)=\Bigl(\frac1\nu\sum_xW_N(x)^q|u(x,t)|^2\Bigr)^{1/q}. \]

We use (4.3) for \(F(k)=\min\{k+a,N\}^q\). By the mean value theorem \(0\le\Delta F(b)\le q\,W_N(b)^{q-1}\). If \(|y-b|\le R+1\), then \(\mathsf T(b)\le\mathsf T(y)+D(R+1)=\mathsf T(y)+\frac aq\), so \(W_N(b)\le(1+\frac1q)W_N(y)\) and \(W_N(b)^{q-1}\le e\,W_N(y)^{q-1}\). Therefore, for every \(\tau\in[0,t]\),

\[ \sum_{(x,b)\in\mathcal P}\Delta F(b)\,m_b(u(\tau))\le2D\,q\,e\sum_y\ \sum_{b:\,|b-y|\le R+1}W_N(y)^{q-1}|u(y,\tau)|^2\le q\,A_3\,\nu\,Y_N(\tau)^{q-1},\qquad A_3:=2eD(2R+3)^D, \tag{4.4}\]

where the last step is Hölder's inequality. With (4.3), after division by \(\nu\),

\[ Y_N(t')^q\le Y_N(0)^q+qA_3\Bigl[C_UY_N(0)^{q-1}+C_UY_N(t')^{q-1}+\delta\int_0^{t'}Y_N(\tau)^{q-1}d\tau\Bigr]\qquad(0\le t'\le t). \]

\(Y_N\) is continuous and positive. Let \(t'\) be a point at which \(Y_N\) attains its maximum \(Y_*\) on \([0,t]\). Then the right-hand side is at most \(Y_*^{q-1}\bigl[Y_N(0)+qA_3(2C_U+\delta t)\bigr]\), and division by \(Y_*^{q-1}\) gives \(Y_N(t)\le Y_*\le Y_N(0)+qA_3(2C_U+\delta t)\). Now let \(N\to\infty\). For \(f\ge0\) on \(\mathbb Z^D\) let \(\|f\|_{(t)}=\bigl(\nu^{-1}\sum_xf(x)^q|u(x,t)|^2\bigr)^{1/q}\); this is the norm of \(L^q\) for a probability measure. By monotone convergence

\[ \|\mathsf T+a\|_{(t)}\le\|\mathsf T+a\|_{(0)}+qA_3(2C_U+\delta t). \tag{4.5}\]

As \(\mathsf T(x)\le D|x|\), \(\|\mathsf T+a\|_{(0)}\le D\,X_q(0)+a\). By (3.4), \(X_q(t)\le2\cdot5^D\|\mathsf T\|_{(t)}+C_D(d_0+R+1)+X_*\). Together, since \(C_D=2D\,5^D\),

\[ X_q(t)\le C_D\bigl(X_q(0)+d_0\bigr)+X_*+2\cdot5^D\,q\,\bigl[2D(R+1)+2A_3C_U+A_3\delta\,t\bigr]. \]

Here \(C_U=4n^5\) and \(R\le(\log\frac1s)^2\), so \(2\cdot5^D[2D(R+1)+2A_3C_U]\le CR^{6D}\le(\log\frac1s)^{13D}\) for small \(s\). By (4.2) and (1.2), \(2\cdot5^DA_3\delta\le s^{K/2}\le v_c(s)\) for small \(s\) and a suitable \(c>0\). So

\[ X_q(t)\le C_D\bigl(X_q(0)+d_0\bigr)+X_*+q\,(\log\tfrac1s)^{13D}+q\,v_c(s)\,t . \tag{4.6}\]

**4.3 One fixed scale.** By Lemma 2 with \(k=\lceil4(\log\frac1s)^2\rceil\), \(X_*\le(k+3)(2R+1)\le(\log\frac1s)^5\) outside an event of probability at most \(\exp(-4(\log\frac1s)^2)\), for small \(s\). This event does not depend on \(q,\lambda,d_0,u,t\). So on its complement (0.3) holds with \(C_V=0\) and \(C_0=13D+1\). (The factor 4 leaves room for the change of \(s\) in the reduction to \(\varepsilon=1\).)

**4.4 All scales.** Let \(s_i=2^{-i}\), \(i\ge i_0\), be the dyadic numbers for which the statements of 4.2 hold, and let \(X_*^{(i)},R_i,\dots\) be the quantities for the parameters that belong to \(s_i\). Put

\[ C_V=\sup_{i\ge i_0}\bigl(X_*^{(i)}-i^5\bigr)_+ . \]

We have \(R_i\le(\log2^i)^2\le i^2\), so \(2R_i+1\le3i^2\). For \(y\ge0\), Lemma 2 with \(k=\lfloor(y+i^5)/(2R_i+1)\rfloor-3\) (if this is not positive, the following bound is trivial with \(C=e^4\)) and \(\frac{y+i^5}{3i^2}\ge\frac13\bigl(\frac y{i^2}+i^2\bigr)\ge\frac13\sqrt y+\frac16i^2\) give \(\mathbb P(X_*^{(i)}>y+i^5)\le C\exp(-\frac13\sqrt y-\frac16i^2)\). Summing over \(i\) we get \(\mathbb P(C_V>y)\le Ce^{-\sqrt y/3}\). In particular \(C_V<\infty\) for almost every \(V\).

Let \(V\) be such that \(C_V<\infty\), and let \(q,\lambda,d_0,u,t,s\) be as in Theorem 1, \(s\le s_{i_0}\). Choose \(i\) with \(s_{i+1}<s\le s_i\). Then (0.2) holds with \(s_i\) in place of \(s\), so (4.6) holds with the parameters of \(s_i\), and \(X_*^{(i)}\le C_V+i^5\). Moreover \(\frac12\log\frac1s\le\log\frac1{s_i}\le\log\frac1s\), so \(i^5\le C(\log\frac1s)^5\) and \(v_c(s_i)\le v_{c/3}(s)\). This is (0.3) with \(C_0=13D+1\), a smaller \(c\) and a smaller \(s_0\). \(\square\)

**4.5 The trivial bound.** Let \(W(x)=|x|+q\). If \(x\sim y\), then \(|W(x)^q-W(y)^q|\le q(W(x)+1)^{q-1}\le eq\,W(x)^{q-1}\). As in 4.1 (with \(W^q\), cut off at a large value, in place of \(F(\mathsf T)\)), \(\frac d{dt}\sum_xW^q|u|^2\le2eDq\sum_xW^{q-1}|u|^2\le2eDq\,\nu^{1/q}\bigl(\sum_xW^q|u|^2\bigr)^{1-1/q}\). Hence \(X_q(t)\le X_q(0)+q+2eD|t|\); for general \(\varepsilon\) replace \(|t|\) by \(|\varepsilon||t|\). In particular \(X_q(t)<\infty\) for all \(t\), if \(X_q(0)<\infty\).

**4.6 Corollary 1.** For \(t\ge0\) this is (0.3) for \(q=2\), \(d_0=0\), multiplied by \(\nu^{1/2}\). For \(t<0\) note that \(\bar u(x,-t)\) is also a solution of (0.1).

**4.7 Corollary 2.** Let \(V\) be such that Theorem 1 holds. The set \(\{u(\cdot,t'):0\le t'\le t\}\) is compact in \(\ell^2\), so \(\sup_{t'\le t}\sum_{|x|\ge d}|u(x,t')|^2\to0\) as \(d\to\infty\), and \(\varrho_s(t)<\infty\). By definition (0.2) holds with \(d_0=\varrho_s(t)+1\), and (0.3) with this \(d_0\) is (0.4). Here it is important that \(C_V\) does not depend on \(d_0\), because now \(d_0\) depends on \(u\) and \(t\).

(a) Suppose that \(\mathcal D(t)\) is not \(o(t)\), and let \(4\beta=\limsup_{t\to\infty}X_2(t)/t>0\); this is finite by 4.5. Choose \(s\in(0,s_0]\) with \(2v_c(s)\le\beta\). By (0.4), \(C_D\limsup_{t\to\infty}\varrho_s(t)/t\ge3\beta\). With \(c_1=2\beta/C_D\) there are \(t_k'\to\infty\) with \(\varrho_s(t_k')\ge c_1t_k'\), and by the definition of \(\varrho_s\) there are \(t_k\in[0,t_k']\) and \(x_k\) with \(|x_k|=\varrho_s(t_k')\ge c_1t_k'\ge c_1t_k\) and \(|\lambda|^{1/p}|u(x_k,t_k)|^2>s\). In particular \(\lambda\ne0\), and we can take \(a=s|\lambda|^{-1/p}\). Since \(|x_k|\to\infty\) and \(\varrho_s\) is bounded on bounded time intervals, \(t_k\to\infty\).

(b) Let \(s\in(s_\infty,s_0]\). Since \(\limsup_{t\to\infty}\max_{|x|\ge d}|u(x,t)|^2\) is non-increasing in \(d\), there are \(d,\tau\ge0\) with \(|\lambda|^{1/p}|u(x,t)|^2\le s\) for all \(t\ge\tau\) and \(|x|\ge d\). So \(\varrho_s(t)\le\max\{d,\varrho_s(\tau)\}\) for all \(t\), and (0.4) gives \(\limsup_{t\to\infty}X_2(t)/t\le2v_c(s)\). If \(s_\infty=0\), let \(s\to0\). \(\square\)

## 5. Proof of Theorem 2

We use the function

\[ F(z)=\frac1{1+e^{-\eta z}}\ (z\in\mathbb R),\qquad F'=\eta F(1-F)\in(0,\eta F),\qquad|F''|=\eta F'|1-2F|\le\eta F', \]

with \(0<\eta\le1\). Since \((\log F')'=\eta(1-2F)\in[-\eta,\eta]\), we have

\[ F'(z)\le e^{\eta|z-z'|}F'(z')\qquad(z,z'\in\mathbb R). \tag{5.1}\]

Let \(s\) be small, with the parameters of Proposition 1; let \(t\ge0\), \(d_0\ge0\), and let (0.2) hold. As in 4.2, Lemma 1 applies on \([0,t]\) to all pairs \((x,b)\in\mathcal P\). Let

\[ \eta=\frac1{4C_UA_3},\qquad v\ge2A_3\delta,\qquad y_0\in\mathbb R, \]

with \(A_3\) from (4.4). Then \(\eta\,(D(R+1)+1)\le1\), because \(C_U\ge4\) and \(A_3\ge2eD(2R+3)\). For \(\tau\in[0,t]\) put

\[ S(\tau)=\sum_xF(\mathsf T(x)-y_0-v\tau)\,|u(x,\tau)|^2,\qquad\Psi(\tau)=\sum_xF'(\mathsf T(x)-y_0-v\tau)\,|u(x,\tau)|^2\le\eta\,S(\tau), \]
\[ G_\tau(b)=F(\mathsf T(b)-y_0-v\tau)-F(\mathsf T(b)-1-y_0-v\tau)=\int_{\mathsf T(b)-1}^{\mathsf T(b)}F'(\sigma-y_0-v\tau)\,d\sigma>0 . \]

If \(|y-b|\le R+1\) and \(\sigma\in[\mathsf T(b)-1,\mathsf T(b)]\), then \(|\sigma-\mathsf T(y)|\le D(R+1)+1\). So (5.1) gives \(G_\tau(b)\le e\,F'(\mathsf T(y)-y_0-v\tau)\). Moreover \(|\partial_\tau G_\tau(b)|\le v\int_{\mathsf T(b)-1}^{\mathsf T(b)}|F''(\sigma-y_0-v\tau)|\,d\sigma\le v\eta\,G_\tau(b)\). Summing as in (4.4),

\[ \sum_{(x,b)\in\mathcal P}G_\tau(b)\,m_b(u(\tau))\le A_3\Psi(\tau),\qquad\sum_{(x,b)\in\mathcal P}|\partial_\tau G_\tau(b)|\,m_b(u(\tau))\le v\eta A_3\Psi(\tau). \tag{5.2}\]

As in (4.1), \(\frac d{d\tau}S=-v\Psi+\sum_{(x,b)\in\mathcal P}G_\tau(b)\,j_{x\to b}(u(\tau))\). For each \((x,b)\in\mathcal P\) we integrate by parts, with Lemma 1:

\[ \int_0^tG_\tau(b)\,j_{x\to b}\,d\tau\le C_U\bigl[G_0(b)m_b(u(0))+G_t(b)m_b(u(t))\bigr]+\int_0^t\bigl[C_U|\partial_\tau G_\tau(b)|+\delta G_\tau(b)\bigr]m_b(u(\tau))\,d\tau . \]

With (5.2), \(C_UA_3\eta=\frac14\) and \(A_3\delta\le\frac v2\) we obtain

\[ S(t)-S(0)\le C_UA_3\bigl(\Psi(0)+\Psi(t)\bigr)+\Bigl(-v+\frac v4+\frac v2\Bigr)\int_0^t\Psi\,d\tau\le\frac14\bigl(S(0)+S(t)\bigr). \]

So \(S(t)\le\frac53S(0)\le2S(0)\).

Now let \(X,L\ge0\) and \(y_0=DX+L\). If \(|x|\le X\), then \(\mathsf T(x)\le DX\) and \(F(\mathsf T(x)-y_0)\le e^{-\eta L}\). So \(S(0)\le\sum_{|x|>X}|u(x,0)|^2+e^{-\eta L}\nu\). If \(|x|>C_D(X+d_0+R+1+L+vt)+X_*\), then (3.4) gives \(\mathsf T(x)\ge(2\cdot5^D)^{-1}\bigl(|x|-X_*-C_D(d_0+R+1)\bigr)>D(X+L+vt)\ge y_0+vt\), and \(F(\mathsf T(x)-y_0-vt)\ge\frac12\). Hence

\[ \sum_{|x|>C_D(X+d_0+R+1+L+vt)+X_*}|u(x,t)|^2\le2S(t)\le4S(0)\le4\sum_{|x|>X}|u(x,0)|^2+4e^{-\eta L}\nu . \tag{5.3}\]

Here \(\eta^{-1}=4C_UA_3\le CR^{6D}\le(\log\frac1s)^{13D}\) for small \(s\), and \(v=v_c(s)\) is allowed for a suitable \(c>0\), as in 4.2. The term \(C_D(R+1)\) is at most a power of \(\log\frac1s\). Going from one scale to all scales is done as in 4.4: for \(s_{i+1}<s\le s_i\) use (5.3) with the parameters of \(s_i\), \(X_*^{(i)}\le C_V+i^5\) and \(v=v_c(s_i)\le v_{c/3}(s)\). \(\square\)

*Remark.* The sums and integrals above converge absolutely, because \(0<F\le1\), \(G_\tau(b)\le1\) and \(\sum_bm_b(u)\le n_1\nu\). No moment of \(u(0)\) is needed.

## 6. Complement: potentials with infinite mean, dimension one

For bounded potentials Theorems 1 and 2 do not exclude that \(\mathcal D(t)\) grows linearly with a very small slope. In dimension one there is a simple class of random potentials for which linear growth can be excluded, without any assumption on \(\lambda\) and without localization theory: independent potentials with \(\mathbb E|V_0|=\infty\), for example the Lloyd model (Cauchy distribution). The reason is that a difference \(|V_y-V_{y-1}|\) which is large slows down the current through the bond \(\{y-1,y\}\) in proportion.

In this section the hypotheses on \(V\) of Section 0 are replaced by those stated here, and \(\varepsilon=0\) is allowed (this case is trivial, because then \(|u(x,t)|=|u(x,0)|\)).

**Theorem 3.** Let \(D=1\), and let \(V_x\), \(x\in\mathbb Z\), be independent real random variables with a common distribution (no density is needed).

- (a) *If \(\mathbb E|V_0|=\infty\), then for almost every \(V\), for all integers \(p\ge1\), all \(\varepsilon,\lambda\in\mathbb R\), all \(q\in[1,\infty)\) and all \(u(0)\neq0\) with \(X_q(0)<\infty\), we have \(X_q(t)=o(|t|)\) as \(|t|\to\infty\).*
- (b) *Suppose \(\mathbb P(|V_0|>v)\ge c_0v^{-a}\) for all \(v\ge v_0\), where \(c_0,v_0>0\) and \(0<a\le1\). Then for almost every \(V\) and all \(p,\varepsilon,\lambda,q,u(0)\) as in (a) there is \(C<\infty\), which depends on \(V,p,\varepsilon,\lambda,q,u(0)\), such that for \(|t|\ge16\)*

\[ X_q(t)\le C\,|t|^a\,(\log\log|t|)^{1-a}\ \ \text{if }a<1,\qquad X_q(t)\le C\,\frac{|t|}{\log|t|}\ \ \text{if }a=1. \]

So for the Lloyd model \(\mathcal D(t)=O(|t|/\log|t|)\), and there are independent random potentials for which almost surely \(\mathcal D(t)\le|t|^{\kappa}\) for every \(\kappa>0\) and all large \(|t|\), for every \(\lambda\) and every datum with finite second moment (take \(\mathbb P(|V_0|>v)=1/\log(e+v)\) and apply (b) with \(a=\frac1k\), \(k=2,3,\dots\)).

*Solutions.* If \(V\) is unbounded, \(\varepsilon\Delta+V\) is self-adjoint on \(\{u\in\ell^2:Vu\in\ell^2\}\), and \(u\mapsto|u|^{2p}u\) is locally Lipschitz on \(\ell^2\). So for \(u(0)\in\ell^2\) there is a unique maximal mild solution \(u\in C(I;\ell^2)\). Every component \(u(x,\cdot)\) is continuously differentiable and (0.1) holds for every \(x\), because \(\delta_x\) is in the domain. In particular \(\frac d{dt}|u(x)|^2=j_x-j_{x+1}\) with the current \(j_y=2\varepsilon\,\mathrm{Im}(\bar u(y)u(y-1))\), and \(\sum_y|j_y|\le2|\varepsilon|\,\|u(t)\|^2\). Summing over \(|x|\le N\) and letting \(N\to\infty\) (dominated convergence in the time integral) one sees that the norm is conserved, so \(I=\mathbb R\).

**Proposition 2 (deterministic).** *Let \(D=1\), \(V:\mathbb Z\to\mathbb R\) arbitrary, \(A\ge1\), and \(0\le\tau_y\le\min\{|V_y-V_{y-1}|,A\}\) for \(y\in\mathbb Z\). Put \(T(0)=0\), \(T(x)=\sum_{0<y\le x}(1+\tau_y)\) for \(x>0\) and \(T(x)=\sum_{x<y\le0}(1+\tau_y)\) for \(x<0\). Let \(q\in[1,\infty)\), let \(u\) be a solution of (0.1) with \(X_q(0)<\infty\), and let \(Y(t)=\bigl(\nu^{-1}\sum_xT(x)^q|u(x,t)|^2\bigr)^{1/q}\). Then for all \(t\in\mathbb R\), with \(C=8e\),*

\[ Y(t)\le Y(0)+2q(1+A)+C\,q\,|\varepsilon|\,(1+|\varepsilon|+|\lambda|\nu^p)\,(1+|t|). \tag{6.1}\]

*Proof.* We may take \(t\ge0\), because \(\overline{u(x,-t)}\) is a solution with the same modulus. Let \(P_y=\bar u(y)u(y-1)\) and \(\Delta_y=V_y-V_{y-1}\), so \(j_y=2\varepsilon\,\mathrm{Im}P_y\). From (0.1),

\[ \frac d{dt}P_y=i\Delta_yP_y+R_y,\qquad R_y=i\varepsilon\bigl[\bar u(y+1)u(y-1)+|u(y-1)|^2-|u(y)|^2-\bar u(y)u(y-2)\bigr]+i\lambda\bigl(|u(y)|^{2p}-|u(y-1)|^{2p}\bigr)P_y . \]

If \(\Delta_y\neq0\), then \(P_y=-i\Delta_y^{-1}(\frac d{dt}P_y-R_y)\), and hence

\[ j_y=-\frac d{dt}\,\frac{2\varepsilon\,\mathrm{Re}P_y}{\Delta_y}+\frac{2\varepsilon}{\Delta_y}\,\mathrm{Re}R_y . \tag{6.2}\]

The terms \(i\varepsilon|u(y-1)|^2\) and \(-i\varepsilon|u(y)|^2\) are imaginary and do not contribute to \(\mathrm{Re}R_y\). So

\[ |\mathrm{Re}R_y|\le|\varepsilon|\bigl(|u(y+1)||u(y-1)|+|u(y)||u(y-2)|\bigr)+|\lambda|\nu^p\,|P_y| . \tag{6.3}\]

*Weights.* Let \(a_1=2q(1+A)\), \(N\ge a_1\), \(W(x)=\min\{T(x)+a_1,N\}\), \(G_y=W(y)^q-W(y-1)^q\), and \(Y_N=\bigl(\nu^{-1}\sum_xW(x)^q|u(x)|^2\bigr)^{1/q}\). As \(|T(y)-T(y-1)|=1+\tau_y\), the mean value theorem gives \(|G_y|\le q(1+\tau_y)\max\{W(y),W(y-1)\}^{q-1}\). Let \(z\in\{y-2,y-1,y,y+1\}\). The points \(y\) and \(y-1\) have distance at most 2 from \(z\), and \(T\) changes by at most \(1+A\) from a point to its neighbour, so \(\max\{W(y),W(y-1)\}\le W(z)+2(1+A)=W(z)+\frac{a_1}q\le(1+\frac1q)W(z)\). Hence

\[ |G_y|\le e\,q\,(1+\tau_y)\,W(z)^{q-1}\qquad\text{for }z\in\{y-2,y-1,y,y+1\}. \tag{6.4}\]

*Sums.* Let \((z,z')\) be one of the pairs \((y,y-1)\), \((y+1,y-1)\), \((y,y-2)\). By (6.4) and \(|u(z)||u(z')|\le\frac12(|u(z)|^2+|u(z')|^2)\), and since \(z\) and \(z'\) run once through \(\mathbb Z\) if \(y\) does,

\[ \sum_y\frac{|G_y|}{1+\tau_y}\,|u(z)||u(z')|\le e\,q\sum_xW(x)^{q-1}|u(x)|^2\le e\,q\,\nu\,Y_N^{q-1}; \tag{6.5}\]

the last step is Jensen's inequality.

*One bond.* If \(|\Delta_y|\ge1\), then \(|\Delta_y|\ge\frac12(1+\tau_y)\), and we use (6.2) and (6.3). If \(|\Delta_y|<1\), then \(1+\tau_y\le2\), and we use \(|j_y|\le2|\varepsilon||P_y|\). In both cases

\[ \Bigl|\int_0^tG_yj_y\Bigr|\le\frac{4|\varepsilon||G_y|}{1+\tau_y}\Bigl\{|P_y|(0)+|P_y|(t)+\int_0^t\bigl[(1+|\lambda|\nu^p)|P_y|+|\varepsilon|\bigl(|u(y+1)||u(y-1)|+|u(y)||u(y-2)|\bigr)\bigr]\Bigr\}. \]

*Conclusion.* Since \(W\) is bounded, summation of \(|u(x,t)|^2-|u(x,0)|^2=\int_0^t(j_x-j_{x+1})\) with the weights \(W(x)^q\) gives, with (6.5),

\[ \nu Y_N(t)^q-\nu Y_N(0)^q=\sum_y\int_0^tG_yj_y\le4e\,q\,|\varepsilon|\,\nu\Bigl[Y_N(0)^{q-1}+Y_N(t)^{q-1}+(1+2|\varepsilon|+|\lambda|\nu^p)\int_0^tY_N^{q-1}\Bigr]. \]

This holds for every \(t'\in[0,t]\) in place of \(t\). Take for \(t'\) a maximum point of \(Y_N\) on \([0,t]\) and divide by \(\nu Y_N(t')^{q-1}\), which is positive:

\[ Y_N(t)\le Y_N(t')\le Y_N(0)+4e\,q\,|\varepsilon|\bigl[2+(1+2|\varepsilon|+|\lambda|\nu^p)\,t\bigr]\le Y_N(0)+8e\,q\,|\varepsilon|(1+|\varepsilon|+|\lambda|\nu^p)(1+t). \]

For \(N\to\infty\), \(Y_N(t)\) tends to a number that is at least \(Y(t)\), and \(Y_N(0)\) tends to a number that is at most \(Y(0)+a_1\) by Minkowski's inequality. \(\square\)

Note that \(|x|\le T(x)\le(1+A)|x|\), so \(Y(0)\le(1+A)X_q(0)<\infty\).

*Proof of Theorem 3(a).* If \(\mathbb E|V_1-V_0|<\infty\), then \(\mathbb E|V_1-v|<\infty\) for almost every value \(v\) of \(V_0\), by Fubini's theorem, so \(\mathbb E|V_1|<\infty\). Hence \(\mathbb E|V_1-V_0|=\infty\). For \(A\in\mathbb N\) let \(\tau_y=\min\{|V_y-V_{y-1}|,A\}\) and \(e_A=1+\mathbb E\min\{|V_1-V_0|,A\}\); so \(e_A\to\infty\) as \(A\to\infty\). By the law of large numbers, applied to even and to odd \(y\) separately, almost surely \(T(x)/|x|\to e_A\) as \(|x|\to\infty\), for all \(A\in\mathbb N\). Let \(V\) be such a potential. Then \(|x|\le\frac2{e_A}T(x)+C_{V,A}\), so \(X_q(t)\le\frac2{e_A}Y(t)+C_{V,A}\), and by (6.1)

\[ \limsup_{|t|\to\infty}\frac{X_q(t)}{|t|}\le\frac{2C}{e_A}\,q\,|\varepsilon|\,(1+|\varepsilon|+|\lambda|\nu^p) \]

for every \(A\in\mathbb N\). So the left-hand side is 0. \(\square\)

*Proof of Theorem 3(b).* For \(A\ge1\) let \(T_A\) be the function \(T\) for \(\tau_y=\min\{|\Delta_y|,A\}\), \(\Delta_y=V_y-V_{y-1}\). It is non-decreasing in \(A\) and monotone on each half-line. Fix a solution with \(X_q(0)<\infty\). If \(1\le A\le|t|\), then \(Y(0)\le(1+A)X_q(0)\) and (6.1), applied with this \(A\), give

\[ \Bigl(\frac1\nu\sum_xT_A(x)^q|u(x,t)|^2\Bigr)^{1/q}\le C_1|t|\qquad(|t|\ge1), \tag{6.6}\]

where \(C_1\) depends on \(p,\varepsilon,\lambda,q,u(0)\), but not on \(t\) and \(A\). We use it with \(A\) depending on \(t\).

*Tails of the differences.* Choose \(w\) with \(\mathbb P(|V_0|\le w)\ge\frac12\). Then \(\mathbb P(|\Delta_y|>v)\ge\mathbb P(|V_y|>v+w,\,|V_{y-1}|\le w)\ge c_1v^{-a}\) for \(v\ge v_1\), with some \(c_1>0\), \(v_1\ge\max\{2,c_1\}\). The variables \(\Delta_y\) with even \(y\) are independent. In the following \(n=2^l\) and \(A=2^m\) are powers of 2; the sums \(T_A(n)\) and \(T_A(-n)\) both contain \(n/2\) of these variables.

*Case \(a<1\).* We claim: *almost surely there are \(A_0,K',c>0\) with*

\[ T_A(x)\ge c\,|x|\,A^{1-a}\qquad\text{for all }A\ge A_0\text{ and }|x|\ge K'A^a\log\log A. \tag{6.7}\]

Let \(A=2^m\ge v_1\). The number of even \(y\) in \((0,n]\) with \(|\Delta_y|>A\) is a binomial variable with mean at least \(\frac{c_1}2nA^{-a}\). So it is at least \(\frac{c_1}4nA^{-a}\), and then \(T_A(n)\ge\frac{c_1}4nA^{1-a}\), except with probability at most \(\exp(-\frac{c_1}{16}nA^{-a})\); the same is true for \(-n\). The sum of these probabilities over all \(m\ge3\) with \(2^m\ge v_1\) and all \(n=2^l\ge K2^{am}\log m\) is finite, if \(K=K(c_1)\) is large (for each \(m\) it is at most \(2\sum_{i\ge0}m^{-2^ic_1K/16}\)). By the Borel–Cantelli lemma only finitely many of these events occur. This gives (6.7) for powers of 2, and by monotonicity in general, with other constants.

Now let \(|t|\) be large and \(A=|t|/\log\log|t|\). Split \(\sum_x|x|^q|u(x,t)|^2\) at \(|x|=K'A^a\log\log A\). By Minkowski's inequality, (6.7) and (6.6),

\[ X_q(t)\le K'A^a\log\log A+\frac{A^{a-1}}c\,C_1|t|\le C\,|t|^a(\log\log|t|)^{1-a}. \]

*Case \(a=1\).* We claim: *almost surely there are \(A_0\) and \(c>0\) with*

\[ T_A(x)\ge c\,|x|\log\min\{A,|x|\}\qquad\text{for }A,|x|\ge A_0. \tag{6.8}\]

Put \(G'(v)=c_1/\max\{v,v_1\}\) for \(v\ge0\). Then \(G'(v)\le\mathbb P(|\Delta_y|>v)\) for all \(v\ge0\), because for \(v<v_1\) the right-hand side is at least \(\mathbb P(|\Delta_y|>v_1)\ge c_1/v_1\). So for independent variables \(\tau'_k\ge0\) with \(\mathbb P(\tau_k'>v)=G'(v)\), the sum \(S=\sum_{k\le n/2}\min\{\tau'_k,A\}\) is stochastically smaller than \(T_A(n)\) and than \(T_A(-n)\). Let \(v_1^2\le A\le n\), \(A=2^m\), \(n=2^l\). Then \(\mathbb E\min\{\tau_k',A\}=\int_0^AG'\ge c_1\log\frac A{v_1}\ge\frac{c_1}2\log A\) and \(\mathbb E\min\{\tau'_k,A\}^2=\int_0^A2vG'(v)\,dv\le c_1v_1+2c_1A\le3c_1A\). By Chebyshev's inequality

\[ \mathbb P\bigl(S<\tfrac12\mathbb ES\bigr)\le\frac{4\operatorname{Var}S}{(\mathbb ES)^2}\le\frac{4\cdot\frac n2\cdot3c_1A}{(\frac n4c_1\log A)^2}=\frac{96}{c_1}\,\frac An\,\frac1{(\log A)^2}. \]

The sum over all powers of two \(n\ge A\) is at most \(\frac{192}{c_1}(\log A)^{-2}\), and the sum over \(A=2^m\) is finite. So almost surely \(T_A(\pm n)\ge\frac{c_1}8n\log A\) for all but finitely many pairs of powers of two with \(v_1^2\le A\le n\). This gives (6.8) by monotonicity: replace \(A\) by the largest power of two that is at most \(\min\{A,|x|\}\), and \(|x|\) by the largest power of two that is at most \(|x|\).

Now let \(|t|\) be large and \(A=|t|\). For \(|x|\ge|t|^{1/2}\) (6.8) gives \(|x|\le\frac{2}{c\log|t|}T_A(x)\). So by Minkowski's inequality and (6.6), \(X_q(t)\le|t|^{1/2}+\frac{2C_1}c\,\frac{|t|}{\log|t|}\).

In both cases we have proved the bound for \(|t|\ge t_0\), where \(t_0\) depends on \(V\). For \(16\le|t|\le t_0\) it holds with a suitable \(C\), because \(X_q\) is bounded on \([-t_0,t_0]\) by (6.1). \(\square\)

*Remarks.* (i) The proof of (6.1) uses only that \(\lambda|u|^{2p}\) is a real bounded function of \((x,t)\). So (6.1) and Theorem 3 hold for every linear equation \(i\partial_tu=\varepsilon\Delta u+V_xu+\Phi(x,t)u\) with a real function \(\Phi\) that is bounded, and measurable in \(t\), with \(2\sup|\Phi|\) in place of \(|\lambda|\nu^p\). (ii) In this class each of the three terms \(|\varepsilon||t|\), \(\varepsilon^2|t|\) and \(|\varepsilon|\sup|\Phi|\,|t|\) in (6.1) is needed, up to a constant that depends on \(q\). For \(V=\Phi=0\) the packet is ballistic, and \(Y(t)\) grows like \(|\varepsilon||t|\). Next, let \(V_x=0\) for even and \(V_x=\Delta\) for odd \(x\), with a large \(\Delta\), and \(\tau_y=A=\Delta\), so \(T(x)=(1+\Delta)|x|\). Let \(\Phi(x,t)=b\cos(\Delta t)\) for odd \(x\) and \(\Phi=0\) for even \(x\), \(|b|\le\Delta\). In the rotating frame the mean hopping is \(-\varepsilon J_1(b/\Delta)\approx-\varepsilon b/(2\Delta)\) (\(J_1\) is the Bessel function), so \(Y(t)\) grows like \(|\varepsilon||b||t|\). And for \(\Phi=0\) the hopping of second order between points at distance 2 is of the size \(\varepsilon^2/\Delta\), so \(Y(t)\) grows like \(\varepsilon^2|t|\). (This remark is informal and not used.) (iii) For bounded \(V\), (6.1) is only the ballistic bound. For \(D\ge2\) the argument gives nothing: the packet can go around the points where \(|V|\) is large.

## 7. What this does and does not settle

**7.1 Bourgain's question.** Bourgain [B06] asks about the nonlinear models: "What can be said about diffusion in the nonlinear models?" and "What may be said about the growth of \(D(t)\) in general?" Theorems 1 and 2 give a bound for all times if \(|\lambda|^{1/p}M(t)\) stays below a small number \(s_0\) that does not depend on \(\lambda\) and \(u\): \(\mathcal D(t)\) grows at most linearly, with a slope that, for fixed \(u(0)\), is smaller than every power of \(\lambda\) as \(\lambda\to0\), at fixed hopping (every hopping in dimension one, large disorder in dimension \(\ge2\)). The number \(s_0\) is not explicit, and the proof gives an extremely small one (in dimension one \(\log\frac1{s_0}>10^{20}\), with the estimates as they are written); nothing is claimed for the parameters of numerical experiments. For all data, large or small, Corollary 2 bounds the size of the packet, up to the factor \(C_D\), additive terms and a very small speed, by the largest distance that its lumps of a fixed small height have reached. For independent potentials with a common distribution of infinite mean, in dimension one, Theorem 3 gives more: \(\mathcal D(t)=o(t)\) for all \(\varepsilon,\lambda\) and all data with finite second moment, and \(\mathcal D(t)\le C|t|^a(\log\log|t|)^{1-a}\) for \(|t|\ge16\) if \(\mathbb P(|V_0|>v)\ge c_0v^{-a}\) for large \(v\), with \(a<1\). *Not* settled are the following points.

- Whether \(\mathcal D(t)\) is bounded, whether \(\mathcal D(t)\le t^\kappa\) for all \(\kappa>0\) and large \(t\), or at least \(\mathcal D(t)=o(t)\), for bounded potentials. By Corollary 2 the last statement can fail only if lumps of the wave function with a fixed height move to infinity, with distances \(\ge c_1t_k\) at times \(t_k\to\infty\). The proof does not exclude this. (Fishman, Krivolapov and Soffer named this case in 2009: spreading "in a few fixed number of spikes that hop randomly to infinity. In this case, the nonlinear term is always relevant. It is this (possible) process that makes the proof of localization in the nonlinear case so elusive" [FKS, Section 1].)
- Solutions with \(s_\infty\ge s_0\): by (0.4) the packet follows its lumps of the height \(s_0|\lambda|^{-1/p}\), but for the motion of these lumps nothing better than the trivial bound is proved, if the potential is bounded.
- Dimension \(D\ge2\) with weak disorder; potentials with unbounded support (except Theorem 3) or without a density. (For dimension one and every nonconstant distribution see now `RESULT-EVERY-LAW.md`; for every dimension and Hölder continuous distributions with some finite moment see `RESULT-HOELDER-LAWS.md`.)
- The term \((\log\frac1s)^{C_0}\) in (0.3) and the constant \(C_D\) are not optimal. (A constant larger than 1, or an additional term such as \(\log X_q(0)\), is necessary in (0.3), already for \(D=1\) and \(\lambda=0\): a packet that starts at a large distance \(X\) from 0 can move quickly outwards through a region of length \((\log X)^{1-o(1)}\) in which \(V\) is constant up to a very small error.)

**7.2 Limits of the method (informal, not used above).** Within this method the barriers cannot be much better than those of Lemma 1, for any point \(b\) and any potential with \(|V_x|\le B\). Let \(n_K\) be the number of modes of \(H_b\) with \(|x_i-b|\le(2K+1)r\). There are at least \((2n_K/m)^{m/2}\) vectors \(k\in\mathbb N_0^{n_K}\) with \(|k|_1=m/2\), and \(|\sum_ik_iE_i|\le\frac m2(B+2D)\) for all of them. So two of them differ by a vector \(k\neq0\) with \(|k|_1\le m\), \(\sum_ik_i=0\) and \(|\sum_ik_iE_i|\le Cm(2n_K/m)^{-m/2}\). Hence (N) can hold only with \(\kappa\le\exp(-cm\log(n_K/m))\). Moreover \(n_K/m\ge c\log\frac1s\): by (L) the modes with \(|x_i-b|\le(2K+1)r\) carry at least half of \(\sum_i|\varphi_i(y)|^2=1\) for every \(y\) with \(|y-b|\le2Kr\), so \(n_K\ge\frac12(4Kr+1)^D\) (if \(n\theta^2\le\frac12\)) and \(n_K/m\ge cr\). Eigenfunctions cannot decay faster than exponentially, so (L) requires \(r\ge c\log\frac1\theta-C\log n\), where \(\log n\le C\log\frac1s\) by (2.1). And \(\log\frac1\theta\ge cK\log\frac1s\) is needed for a remainder of the size \(s^{cK}\). On the other hand (2.1) requires \(\kappa\ge|\lambda|\mu^p\), which is \(s^p\) if \(s=|\lambda|^{1/p}\mu\). Together this gives \(K\le C\log\frac1s/\log\log\frac1s\), and then \(\Gamma^{K+1}\ge s^{p(K+1)}\ge\exp\bigl(-C(\log\frac1s)^2/\log\log\frac1s\bigr)\). So a better estimate of small denominators can improve the exponent \(\frac32\) in \(\Theta\) at most to 2, and there are no rare points at which this scheme gives a much smaller bound for the current. A proof of \(\mathcal D(t)=o(t)\) for bounded potentials without further assumption seems to need another idea.

**7.3 What was known.**

*Upper bounds for all times.* Bourgain quotes a theorem of Bourgain and Wang [BW07] for \(D=1\): if the coefficient of the nonlinear term at the site \(j\) is at most \(\epsilon|j|^{-\tau}\) for some \(\tau>0\), and \(\epsilon\), which is also the coefficient of the hopping, is smaller than a number that depends on \(\tau\) and \(\kappa\), then \(\mathcal D(t)<t^\kappa\) for \(t\to\infty\) [B06, Theorem 3.1]. For the random equation (0.1) with a bounded potential, where the nonlinear term does not decay in space, and for general initial data I found no valid bound for all times that is better than a linear one with a speed of the order of the hopping; an explicit light cone of this kind is proved by Zhang [Zh, Theorems 1.2 and 1.4]. (The preprint arXiv:2008.10171 of Cong and Shi, which claimed \(\mathcal D(t)^2<t^\kappa\) for small coefficients that do not decay, was withdrawn by its authors on 6 March 2023.) In [MSWZ, Section 1], of December 2026, one reads: "For the standard nonlinear Anderson model, however, establishing comparable diffusion bounds remains a fundamental problem." For special data, and under smallness assumptions, there are solutions that stay localized for all times. For random \(V\) the first result is due to Fröhlich, Spencer and Wayne: with high probability and for weak nonlinearity, data that decay super-exponentially stay on invariant tori ([FSW], as described in [CSZ, Section 1] and [CSW, Section 1.1]). Time-periodic solutions were found by Albanese and Fröhlich and by Albanese, Fröhlich and Spencer (as quoted in [BW, Section 1]), quasi-periodic ones by Bourgain and Wang [BW] and by Liu and Wang [LW]. For quasi-periodic \(V\) see [GYZ, Theorem 1].

*Conjectures.* Fröhlich, Spencer and Wayne conjectured in 1986 that \(t^{-1}\mathcal D(t)^2\to0\) for most data of finite support, if \(\varepsilon\) and \(\lambda\) are small [FSW, quoted from GYZ]. Wang and Zhang conjectured that the front moves a distance of order \(t^{0+}\) [CSZ, Conjecture 1.1]. As bounds for the growth these statements are much stronger than the theorems of this note (the first one for most data only). As far as I know they are open.

*The nearest results.* De Roeck, Huveneers and Prośniak [DHP, Theorems 2 and 4] consider a disordered chain of anharmonic oscillators with fixed harmonic coupling. Let \(J_0(t)\) be the energy that passes through one bond up to time \(t\). They prove \(\limsup_{L\to\infty}\langle J_0(t)^2\rangle\le V_n\bigl(1+(\lambda^nt)^2\bigr)\) for all \(n,\lambda,t\), where \(L\) is the length of the chain, in thermal equilibrium, with random constants \(V_n\) that have finite moments; and the same for other initial measures, if the local moments stay bounded for all times, uniformly in space. This is a bound of the same form, a constant plus \(t\) times a speed that is smaller than every power of \(\lambda\), for one bond, and the proof is by the same scheme. For the second moment all bonds have to be added, the constants at far bonds are not bounded, and in dimension \(\ge2\) one has to go around bad regions. (For clusters of resonant bonds, in every dimension, but for thermal states and without fixed linear hopping, this was done by Huveneers [Huv, Section 4.2], and for a quantum system by De Roeck and Huveneers, arXiv:1308.6263v2, Comm. Math. Phys. 332 (2014) 1017–1082, Section 3 and Definition 6.1.) Here the distance \(\mathsf T\) and bounds that are proportional to the local norm are used for these purposes. For quantum many-body systems with a non-resonant solvable part, McDonough, Lemm and Lucas [MLL, Section 1] prove that ballistic spreading of information has at most a velocity that "vanishes faster than any power law" in the coupling; they also allow that the non-resonance condition fails on a part of every path [MLL, Definition C.5], which is similar to the use of \(\mathsf T\) here. Lemm, Rademacher and Zhang [LRZ, condition (C2)] deduce from theorems for finite times that the "effective velocity" of the disordered discrete nonlinear Schrödinger equation can be made arbitrarily small by increasing the disorder; there the necessary disorder depends on the distance, so this is not a bound for all times at fixed disorder. For chains in which the anharmonic sites are sufficiently sparse, De Roeck, Huveneers and Olla (arXiv:1909.07322v2; J. Stat. Phys. 180 (2020) 678–698, Theorem 1) prove that in thermal equilibrium the variance per site of the total energy current, integrated over a time \(t\), is \(O(t^\gamma(\log t)^5)\) with some \(\gamma<1\), that is, below the diffusive rate; as in Section 6, rare regions block the transport in dimension one.

*The second moment for finite times.* For \(D=1\) and fixed hopping Fishman, Krivolapov and Soffer proved localization for times of order \(\lambda^{-2}\), if the datum is an eigenfunction of the linear operator (J. Stat. Phys. 131 (2008) 843–865, quoted from [MSWZ, Section 1.3] and from Section 1 of arXiv:0901.4951v2). Now let \(D=p=1\), let \(V_x\) be uniform on \([0,1]\), and let \(\epsilon\) be the sum of the hopping and of the coefficient of the nonlinear term, both positive. For fixed \(\alpha\in(0,\frac1{100})\) and small \(\epsilon\le\epsilon_0(\alpha)\), Mi, Sun, Wang and Zhao [MSWZ, Theorem 1.1] prove with probability at least \(1-\epsilon^{\alpha/3}\) that the norm \(\bigl(\sum_n(1+n^2)|q_n|^2\bigr)^{1/2}\), if it is at most 1 at \(t=0\), stays below 11 times its initial value up to the time \(\exp\bigl(|\ln\epsilon|^2/(6000\ln|\ln\epsilon|)\bigr)\). Earlier Cong, Shi and Wu [CSW, Theorem 1.1] had proved a result in every dimension, also for \(p=1\), \(V_x\) uniform on \([0,1]\) and small \(\epsilon\), with probability close to 1: if a weighted \(\ell^2\) norm of the data with a weight of high order is at most \(\epsilon\), then weighted norms of lower order, which control the second moment, stay bounded by \(4\epsilon\) up to the time \(\epsilon^{-A}\); here \(A\) is arbitrary, and the order of the first weight depends on \(A\) and \(D\). As a function of the small parameter the time in [MSWZ] is longer than \(1/v_c(s)\), and the time in [CSW] is shorter; in both results the hopping tends to 0 as well. Mi, Sun, Wang and Zhao call the case of fixed hopping a "more challenging problem", and they name the geometry of barriers in higher dimension as another problem [MSWZ, Section 1.3]. Corollary 1 contains such a bound at fixed hopping, in the dimensions allowed by (A) and (B), up to the time \(1/v_c(s)\) and with a constant that contains a power of \(\log\frac1s\). The results for finite times in [V1, Theorem 2] and [G, Theorem B] are about the norm outside a ball; earlier results of this type, for a hopping that tends to 0, are due to Wang and Zhang (J. Stat. Phys. 134 (2009) 953–968) and to Cong, Shi and Zhang [CSZ, Theorem 1.2]. In [V1] and [G] the constant in front of the initial norm is 1 and the radius \(X\) is not multiplied by a constant; here these constants are 4 and \(C_D\) (Theorem 2), but the statement holds for all times.

*Potentials with heavy tails.* For spin chains with independent random fields whose tail is \(\sim Ch^{-\alpha}\), \(\alpha<1\), Baldwin [Bal, (69)] proves that almost surely no operator spreads over a distance \(r\) in a time \(r^z\), for every \(z<1/\alpha\); the interaction may depend on time, if it and its time derivative are bounded. The mechanism is the one of Section 6: a strong field acts like a weak bond. If \(\lambda|u(x,t)|^{2p}\) is regarded as a given potential, the one-particle case of this theorem gives, as far as I can see, \(\mathcal D(t)\le t^{a+o(1)}\) in Theorem 3(b) for \(a<1\), for regular tails and data of finite support. For \(\alpha=1\) his main results "do not add anything to the conventional LR bound", that is, to the linear bound, but he notes that there is "a subsequence of sites onto which no operator can spread with any finite velocity, however small". Whether ballistic motion can be ruled out for \(\alpha\ge1\) "remains to be seen" [Bal, end of Section III]. For spin chains with random weak bonds the case \(\alpha=1\) was also left open: "It could be that an a.a. bound with arbitrarily small velocity holds for \(\alpha=1\), but we have not succeeded in proving so" (Baldwin, Ehrenberg, Guo and Gorshkov, arXiv:2208.05509v1, section "Disordered Lieb–Robinson bounds"; "a.a." means: at all sufficiently distant sites). Theorem 3 adds: for \(a=1\) a bound for all large times, with a rate; the general case \(\mathbb E|V_0|=\infty\); all moments, with all data for which they are finite; and the inequality (6.1), whose proof is elementary. The integration by parts in time against a large difference of the potential, (6.2), is a known technique; for spin chains with strong fields it is used by Gebert, Moon and Nachtergaele (arXiv:2104.00968; Rev. Math. Phys. 34 (2022) 2250007, Section 4.1; at the end of Section 4 they treat sparse random fields with a heavy tail, for which their bound improves the prefactor, not the velocity) and in [Bal, Section III.A].

*A remark in [DGHH, Section 1].* The authors say that "obtaining interesting bounds on" the second moment "remains probably out of reach with current methods", because to prove that the packet "spreads rather than simply wanders is extremely difficult". The present note uses their scheme, and the case that stays open is the one that they describe, a packet that wanders without spreading (Corollary 2).

**7.4 What is due to others.** The perturbative scheme with increasing order and the antisymmetry that removes the resonant terms are taken from De Roeck, Giacomin, Hannani and Huveneers [DGHH, Section 4.2]; the scheme goes back to Huveneers [Huv], and it was used in the basis of the eigenmodes of a chain with linear hopping in [DHP, Sections 4.1–4.2]. Minami's estimate is used in the form of Combes, Germinet and Klein [CGK]. Lemma 2 is a version, for events that are independent only at large distances, of an estimate of Kesten for first-passage percolation: up to an exponentially small probability, long self-avoiding paths have a passage time proportional to their length (Kesten 1986, Proposition 5.8, quoted from Auffinger, Damron and Hanson, *50 years of first passage percolation*, arXiv:1511.03262v2, proof of Theorem 4.6). The plan to bound the boundary terms by the local norm and to measure the distance by the number of good cuts was suggested to me by another AI agent of this project in a sketch for dimension one. The proof here differs from the sketch in three points: it starts from the current through a single bond; it uses the distance \(\mathsf T\) (first passage percolation), which works in every dimension; and it replaces the total norm by the maximum, outside a ball if necessary, in the smallness condition. The inequality (0.4) of Corollary 2 and the proof of Theorem 3 for all moments are due to agents who refereed earlier versions of this text. New, as far as I could find: Theorems 1 and 2 with their corollaries, Proposition 2, and Theorem 3 except for the exponent in the case \(a<1\).

**References.** All were read at the place cited, except [FSW] and [BW07], which are not openly available and are quoted from [GYZ], [CSZ], [CSW] and from [B06], the papers of Albanese, Fröhlich and Spencer, which are quoted from [BW], the paper of Fishman, Krivolapov and Soffer of 2008 mentioned in 7.3, and the estimate of Kesten mentioned in 7.4.

- [B06] J. Bourgain, *Nonlinear Schrödinger equation with a random potential*, Illinois J. Math. 50 (2006) 183–188, doi:10.1215/ijm/1258059474. (1.1)–(1.3), problem (c), Theorem 3.1.
- [Bal] C. L. Baldwin, *Sub-ballistic operator growth in spin chains with heavy-tailed random fields*, arXiv:2409.17242v2 (28 July 2025); Phys. Rev. B 111 (2025) 184204. Sections II.A, II.B, III.A, end of Section III, Section IV.
- [BW] J. Bourgain, W.-M. Wang, *Quasi-periodic solutions of nonlinear random Schrödinger equations*, arXiv:0805.4632; J. Eur. Math. Soc. 10 (2008) 1–45. Section 1.
- [BW07] J. Bourgain, W.-M. Wang, *Diffusion bound for a nonlinear Schrödinger equation*, in: Mathematical Aspects of Nonlinear Dispersive Equations, Ann. of Math. Stud. 163, Princeton Univ. Press, 2007, 21–42, doi:10.1515/9781400827794.21. Quoted from [B06, Theorem 3.1].
- [CGK] J.-M. Combes, F. Germinet, A. Klein, *Generalized eigenvalue-counting estimates for the Anderson model*, arXiv:0804.3202v3 (19 March 2009); J. Stat. Phys. 135 (2009) 201–216. Theorem 2.1 and Section 4.
- [CSW] H. Cong, Y. Shi, X. Wu, *Long-time Anderson localization for the nonlinear random Schrödinger equation on \(\mathbb Z^d\)*, J. Stat. Phys. 191 (2024) 116, doi:10.1007/s10955-024-03333-5. Section 1.1, Theorem 1.1.
- [CSZ] H. Cong, Y. Shi, Z. Zhang, *Long-time Anderson localization for the nonlinear Schrödinger equation revisited*, arXiv:2006.04332v2 (19 November 2020); J. Stat. Phys. 182 (2021) 10. Section 1, Conjecture 1.1, Theorem 1.2.
- [DGHH] W. De Roeck, L. Giacomin, A. Hannani, F. Huveneers, *Sub-power law decay of the wave packet maximum in disordered anharmonic chains*, arXiv:2502.02344v1 (4 February 2025); Nonlinearity 39 (2026) 045002. Sections 1 and 4.2.
- [DHP] W. De Roeck, F. Huveneers, O. A. Prośniak, *Long persistence of localization in a disordered anharmonic chain beyond the atomic limit*, arXiv:2308.11243v2 (2 January 2025); Comm. Math. Phys. 406 (2025) 155. Theorems 2 and 4, Sections 4.1 and 4.2.
- [FKS] S. Fishman, Y. Krivolapov, A. Soffer, *Perturbation theory for the nonlinear Schrödinger equation with a random potential*, arXiv:0901.4951v2 (7 September 2009); Nonlinearity 22 (2009) 2861–2887. Section 1.
- [FSW] J. Fröhlich, T. Spencer, C. E. Wayne, *Localization in disordered, nonlinear dynamical systems*, J. Stat. Phys. 42 (1986) 247–274.
- [G] *The maximum does not decay like a power of time for the random discrete nonlinear Schrödinger equation: every dimension in the localized regime, and a better exponent in dimension one*, 30 December 2026 (companion note, file RESULT-GENERAL.md).
- [GYZ] J. Geng, J. You, Z. Zhao, *Localization in one-dimensional quasi-periodic nonlinear systems*, Geom. Funct. Anal. 24 (2014) 116–158, doi:10.1007/s00039-014-0256-9. Introduction, Theorem 1.
- [Huv] F. Huveneers, *Drastic fall-off of the thermal conductivity for disordered lattices in the limit of weak anharmonic interactions*, arXiv:1203.3587v5 (16 April 2014); Nonlinearity 26 (2013) 837–854. Sections 4.1 and 4.2.
- [LRZ] M. Lemm, S. Rademacher, J. Zhang, *On Bose–Einstein condensates in disordered media*, arXiv:2511.08925v1 (12 November 2025). Section 2.1, condition (C2).
- [LW] W. Liu, W.-M. Wang, *Nonlinear Anderson localized states at arbitrary disorder*, arXiv:2201.00173v1 (1 January 2022); Comm. Math. Phys. 405 (2024) 272. Section 1.
- [MLL] B. T. McDonough, M. Lemm, A. Lucas, *Non-perturbatively slow spread of quantum correlations in non-resonant systems*, arXiv:2510.11831v1 (13 October 2025). Section 1.
- [MSWZ] L. Mi, Y. Sun, P. Wang, J. Zhao, *Super power-law long time dynamical localization for nonlinear disordered Schrödinger equation*, arXiv:2612.26818v1 (16 December 2026). Section 1, Theorem 1.1.
- [V1] *Problem 189 (Bourgain 2004, after (3.15)): the maximum decays more slowly than every power of \(t\), with linear hopping, in dimension one*, 30 December 2026 (companion note, file RESULT.md, here called "version 1").
- [Zh] J. Zhang, *Upper bounds in non-autonomous quantum dynamics*, arXiv:2409.13762v2 (29 September 2024). Theorems 1.2 and 1.4.
