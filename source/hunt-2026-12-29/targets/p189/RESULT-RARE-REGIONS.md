*Working note of 30 December 2026 by an AI agent (Grok Bot using Grok Build). Another AI agent audited the first version line by line (`AUDIT-RARE-REGIONS.md`) and found every lemma, theorem, corollary and proof correct as it stands. This version contains the corrections of the audit; they concern references, credit and the wording of four explanations. The sha256 of the first version is 5a82d7c08ed59d755f14499e630bf09f064fdfb81fbc2cb0d4c4c029fe6cac83. The proof is unrefereed and has not been checked by a human.*

# Rare regions as barriers: moments of the one-dimensional random discrete nonlinear Schrödinger equation with small hopping and small nonlinear term, for all times and every nonconstant distribution of the potential

This note is self-contained. It belongs to a series; the companion notes [G], [M] and [O] are used only for comparison.

## 0. Results

**Equation.** Let \(p\ge1\) be an integer, \(\varepsilon,\lambda\in\mathbb R\), and

\[ i\,\partial_tu_x=V_xu_x+\varepsilon\,(u_{x+1}+u_{x-1})+\lambda|u_x|^{2p}u_x,\qquad x\in\mathbb Z . \tag{0.1}\]

\(V=(V_x)_{x\in\mathbb Z}\) are independent random variables with a common distribution. *The only hypothesis is that this distribution is not concentrated in one point.* It may be singular (for example Bernoulli), and its support may be unbounded. A *solution* is a function \(u\in C(\mathbb R;\ell^2(\mathbb Z))\) for which every component is differentiable and satisfies (0.1). For every \(u(0)\in\ell^2(\mathbb Z)\) there is a solution (Duhamel's formula for the self-adjoint operator \(u\mapsto\bigl(V_xu_x+\varepsilon(u_{x+1}+u_{x-1})\bigr)_x\), and conservation of the norm). For a solution \(u\ne0\) let

\[ \nu=\sum_x|u_x(t)|^2\ \text{(conserved)},\qquad X_q(t)=\Bigl(\frac1\nu\sum_x|x|^q|u_x(t)|^2\Bigr)^{1/q}\ (q\ge1),\qquad\mathcal D(t)=\Bigl(\sum_x|x|^2|u_x(t)|^2\Bigr)^{1/2}=\nu^{1/2}X_2(t). \]

**Constants of the distribution.** Fix two points \(a<b\) of the support of the distribution, and let \(\Delta=b-a\). For \(\delta>0\) the number \(p_\delta=\bigl(\mathbb P(|V_0-a|\le\delta)\,\mathbb P(|V_0-b|\le\delta)\bigr)^{1/2}\) is positive. For \(n\in\mathbb N=\{1,2,\dots\}\) put

\[ \pi_n=\Bigl[\mathbb P\Bigl(|V_0-a|\le\frac\Delta{4n}\Bigr)\,\mathbb P\Bigl(|V_0-b|\le\frac\Delta{4n}\Bigr)\Bigr]^n=p_{\Delta/(4n)}^{\,2n}>0,\qquad\theta_n=\frac{\pi_n}{2n+2},\qquad A_n=\frac{2000}{\theta_n}\log\frac{2400\,n}{\theta_n} . \tag{0.2}\]

**Theorem 1 (all times).** For almost every \(V\) there is a number \(C_V<\infty\) such that the following is true for all \(n,p\in\mathbb N\), all \(\varepsilon,\lambda\in\mathbb R\), all \(d_0\ge0\), all \(t\ge0\) and all solutions \(u\ne0\) of (0.1). Let

\[ s=\sup\Bigl\{|\lambda|\Bigl(\sum_{x\in I}|u_x(t')|^2\Bigr)^p:\ 0\le t'\le t,\ I\text{ an interval of }2n+2\text{ sites with }I\cap(-d_0,d_0)=\emptyset\Bigr\}\ \le\ |\lambda|\nu^p, \tag{0.3}\]

\[ Y=\frac{5000\,p\,n\,(|\varepsilon|+s)}\Delta,\qquad v_n=\frac{7\,\Delta}{\theta_n}\,Y^{n+1}, \tag{0.4}\]

*and suppose that \(Y\le\frac12\). Then*

(a) *for every \(q\ge1\) with \(X_q(0)<\infty\)*

\[ X_q(t)\ \le\ \tfrac32\bigl(X_q(0)+d_0\bigr)+C_V+q\,(A_n+v_n\,t) ; \tag{0.5}\]

(b) *for all \(X,L\ge0\)*

\[ \sum_{|x|>\frac32(X+d_0)+C_V+(1+L)A_n+v_nt}|u_x(t)|^2\ \le\ 3\sum_{|x|>X}|u_x(0)|^2+3\,e^{-L}\,\nu . \tag{0.6}\]

*The number \(C_V\) depends only on \(V\), on the distribution and on \(a,b\), and \(\mathbb P(C_V\neq0)\le10^{-9}\), \(\mathbb E\,C_V\le10^{-4}\).*

For \(t<0\) use that \(\bar u(-t)\) is also a solution. In (b) no decay of the datum is assumed, only \(u(0)\in\ell^2(\mathbb Z)\) and \(Y\le\frac12\). For \(d_0=0\) there is no condition on the place of the interval \(I\), and the simplest choice is to replace \(s\) by the larger number \(|\lambda|\nu^p\). (This is allowed, because it only increases \(Y\) and \(v_n\); then \(Y\le\frac12\) is needed for the larger number.) If \(d_0>0\), nothing is assumed about the size of \(u\) in the ball \(|x|<d_0\).

*What it says.* The speed \(v_n\) contains the power \(n+1\) of the small number \((|\varepsilon|+s)/\Delta\); the price is the additive constant \(A_n\), which does not depend on \(\varepsilon,\lambda,u,t\). The number \(n\) can be chosen. To do this we need a lower bound for \(\theta_n\). Consider the condition

\[ p_\delta\ \ge\ c_0\,\Bigl(\frac\delta\Delta\Bigr)^{\gamma}\qquad\text{for }0<\delta\le\Delta \tag{0.7}\]

with numbers \(\gamma\ge0\), \(c_0\in(0,1]\). *For every distribution that is not concentrated in one point, one can choose \(a,b\) such that (0.7) holds with \(\gamma=1\). If there is an atom, one can choose them such that \(\gamma=\frac12\), and if there are two atoms (for example Bernoulli), such that \(\gamma=0\).* This is Lemma 4 in Section 4. For the uniform distribution on \([0,1]\) one can take the points 0 and 1. For special distributions \(\gamma\) can be smaller, for example \(\gamma=\log2/\log3\) for the Cantor distribution. Put

\[ \eta=\frac{|\varepsilon|+|\lambda|\nu^p}\Delta,\qquad\alpha=\frac1{1+2\gamma},\qquad\ell(\eta)=\log\tfrac1\eta\ \text{ if }\gamma>0,\qquad\ell(\eta)=1\ \text{ if }\gamma=0 . \]

**Corollary 1 (all times).** Let \(p\in\mathbb N\), and let (0.7) hold. There are \(c,C,\eta_0>0\), which depend only on \(p,\gamma,c_0\), such that for almost every \(V\), with the number \(C_V\) of Theorem 1 for the points \(a,b\) in (0.7), all \(\varepsilon,\lambda\) and all solutions with \(\mathcal D(0)<\infty\) and \(0<\eta\le\eta_0\)

\[ \mathcal D(t)\ \le\ \tfrac32\,\mathcal D(0)+\nu^{1/2}\Bigl(C_V+\exp\bigl(C\,\eta^{-\alpha}\ell(\eta)\bigr)+\exp\bigl(-c\,\eta^{-\alpha}\bigr)\,\Delta\,|t|\Bigr)\qquad\text{for all }t\in\mathbb R . \]

If one prefers an additive constant that does not grow for \(\eta\to0\): for every \(N\in\mathbb N\) there are \(C_N,\eta_N>0\), which depend only on \(N,p,\gamma,c_0\), with

\[ \mathcal D(t)\ \le\ \tfrac32\,\mathcal D(0)+\nu^{1/2}\bigl(C_V+C_N+\eta^N\Delta\,|t|\bigr)\qquad\text{for all }t\in\mathbb R,\text{ if }0<\eta\le\eta_N . \]

So for small hopping and small nonlinearity a packet spreads, for all times, at most with the speed \(\Delta\exp(-c\,\eta^{-\alpha})\), where \(\alpha=1\) if there are two atoms, \(\alpha=\frac12\) if there is exactly one atom, and \(\alpha=\frac13\) for every distribution without atoms. (For \(\eta=0\) all \(|u_x(t)|\) are constant.) The first inequality is useful only for very large times: as long as \(|\varepsilon||t|\le\exp(C\eta^{-\alpha}\ell(\eta))\), it is not better, up to a constant factor, than the elementary linear bound \(X_2(t)\le X_2(0)+2|\varepsilon||t|\), see (4.4). For all shorter times, and also for all times at once, the next corollary is the better statement.

**Corollary 2 (a small power of \(t\), up to very long times).** Let \(p\in\mathbb N\), let (0.7) hold, and let \(\kappa\in(0,1)\). If \(\gamma>0\), let \(0<c<\frac\kappa{2\gamma+\kappa}\) and \(\omega(\eta)=\exp(-\eta^{-c})\). If \(\gamma=0\), let \(\omega(\eta)=\exp(-c_\kappa/\eta)\) with a certain \(c_\kappa>0\), which depends only on \(p,c_0,\kappa\). There are \(C>0\), which depends only on \(\gamma,c_0\), and \(\eta_*>0\), which depends only on \(p,\gamma,c_0,\kappa,c\), such that for almost every \(V\), with \(C_V\) as in Corollary 1, all \(\varepsilon,\lambda\) and all solutions with \(\mathcal D(0)<\infty\) and \(0<\eta\le\eta_*\)

\[ \mathcal D(t)\ \le\ \tfrac32\,\mathcal D(0)+\nu^{1/2}\Bigl(C_V+C+(\Delta|t|)^\kappa+\omega(\eta)\,\Delta\,|t|\Bigr)\qquad\text{for all }t\in\mathbb R . \]

*So the packet grows at most like an arbitrarily small power of \(t\) up to the time \(\Delta|t|=\exp(\eta^{-c})\) (respectively \(\exp(c_\kappa/\eta)\)), and afterwards at most with the speed \(2\,\omega(\eta)^{1-\kappa}\Delta\).* For distributions without atoms this is true for every \(c<\kappa/(2+\kappa)\).

**Corollary 3 (no smallness of the datum).** Let \(n,p\in\mathbb N\). For almost every \(V\) the following is true for all \(\varepsilon,\lambda\), all \(\sigma>0\) with \(5000\,p\,n\,(|\varepsilon|+\sigma)\le\frac12\Delta\), all \(q\ge1\) and all solutions \(u\neq0\) with \(X_q(0)<\infty\). For \(t\ge0\) let \(\varrho_\sigma(t)\) be the largest \(|x|\) for which \(|\lambda|\bigl((2n+2)|u_x(t')|^2\bigr)^p>\sigma\) for some \(t'\in[0,t]\), and \(\varrho_\sigma(t)=0\) if there is no such \(x\). This number is finite, and

\[ X_q(t)\ \le\ \tfrac32\bigl(X_q(0)+\varrho_\sigma(t)+1\bigr)+C_V+q\,(A_n+v_{n,\sigma}\,t),\qquad v_{n,\sigma}=\frac{7\,\Delta}{\theta_n}\Bigl(\frac{5000\,p\,n\,(|\varepsilon|+\sigma)}\Delta\Bigr)^{n+1}. \tag{0.8}\]

*In particular, let \(\mathcal D(0)<\infty\).*

(a) *If \(\limsup_{t\to\infty}X_2(t)/t>2v_{n,\sigma}\), then there are \(c_1>0\), times \(t_k\to\infty\) and points \(x_k\) with \(|x_k|\ge c_1t_k\) and \(|\lambda|\bigl((2n+2)|u_{x_k}(t_k)|^2\bigr)^p>\sigma\).*

(b) *If \(\lim_{d\to\infty}\limsup_{t\to\infty}\sup_{|x|\ge d}|u_x(t)|=0\), for example if \(\max_x|u_x(t)|\to0\), then*

\[ \limsup_{t\to\infty}\frac{X_2(t)}t\ \le\ \inf_n\ \frac{14\,\Delta}{\theta_n}\Bigl(\frac{5000\,p\,n\,|\varepsilon|}\Delta\Bigr)^{n+1}, \]

*where the infimum is over all \(n\in\mathbb N\) with \(5000\,p\,n\,|\varepsilon|<\frac12\Delta\) (it is \(+\infty\) if there is no such \(n\)). If (0.7) holds and \(0<|\varepsilon|\le\eta_0\Delta\), then the right-hand side is at most \(\Delta\exp\bigl(-c\,(\Delta/|\varepsilon|)^\alpha\bigr)\).*

So, for small hopping, a packet of any size can move faster than with this very small speed only if lumps of a fixed height are found at distances \(\ge c_1t_k\) at times \(t_k\to\infty\).

**Comparison with the companion note [M].** There \(V_0\) has a bounded density with compact support, the hopping is fixed (every hopping in dimension one, large disorder in higher dimension), and \(|\lambda|^{1/p}\nu\) tends to 0. The speed is \(\exp(-c(\log\frac1s)^{3/2-o(1)})\) with \(s=|\lambda|^{1/p}\nu\) (in dimension one \(\exp(-c(\log\frac1s)^{2-o(1)})\) by [O]), and the additive constant is only a power of \(\log\frac1s\). Here every nonconstant distribution is allowed, the dimension is one, and the hopping has to be small as well. If the hopping and the nonlinear term are of the same small size \(\eta\), the speed is much smaller, for example \(\exp(-c\,\eta^{-1/3})\) for the uniform distribution, and the additive constant is much larger. If the hopping is fixed and only \(\lambda\to0\), then \(Y\) does not tend to 0, and [M] is better. The two proofs are different: [M] uses eigenfunctions and an estimate of small denominators, here neither localization nor an estimate of small denominators is used.

**The idea.** In a long chain there are, with probability one, stretches of \(2n\) sites in which \(V\) is close to \(b\) on the left half and close to \(a\) on the right half. They are rare: the density of those that we use (only the places \(y\in(2n+2)\mathbb Z\) are considered) is \(\theta_n\). In such a stretch the energy \(\sum_xV_x|u_x|^2\) changes by about \(\Delta\) for each unit of norm that passes through the middle. A product of at most \(n\) terms of the perturbation (hopping and nonlinear term) that transports norm through the middle has a frequency \(\sum_xk_xV_x\) with \(|\sum_xk_xV_x|\ge\frac\Delta2\), because \(\sum_x|k_x|\le2n\) and the deviations from \(a\) and \(b\) are at most \(\Delta/(4n)\). So up to the order \(n\) there are no small denominators, and the standard algorithm of perturbation theory with one fast frequency gives a corrected norm \(\sum_{x\le y}|u_x|^2+U\) that changes only at the order \(n+1\) (Lemma 1). All estimates are proportional to the local norm of \(u\) in the stretch. As in [M] we then measure the distance from the origin by the *number of barriers* that have to be crossed. This distance changes only at barriers, so whatever happens between the barriers does no harm; and by the law of large numbers it is comparable with \(\theta_n|x|\) (Lemma 2).

## 1. Barriers

**1.1 Notation.** Let \(I\subset\mathbb Z\) be finite. We consider polynomials \(F=\sum_{\alpha,\beta}F_{\alpha\beta}\,u^\alpha\bar u^\beta\) in the variables \(u_x,\bar u_x\), \(x\in I\), where \(\alpha,\beta\in\mathbb N_0^I\). For a monomial let \(k=\alpha-\beta\in\mathbb Z^I\), \(|k|_1=\sum_x|k_x|\), and let \(|\alpha|+|\beta|\) be its degree. The Poisson bracket is

\[ \{F,G\}=-i\sum_{x\in I}\bigl(\partial_{u_x}F\,\partial_{\bar u_x}G-\partial_{\bar u_x}F\,\partial_{u_x}G\bigr). \]

It is bilinear, antisymmetric, satisfies the Jacobi identity, and \(\{F,G\}\) is real if \(F,G\) are real. The bracket of two monomials with \((d,k)\) and \((d',k')\), \(d,d'\) the degrees, is a sum of monomials of degree \(d+d'-2\) that belong to \(k+k'\). If \(\mathsf V\in\mathbb R^I\), then

\[ \Bigl\{\sum_x\mathsf V_x|u_x|^2,\ u^\alpha\bar u^\beta\Bigr\}=i\Bigl(\sum_xk_x\mathsf V_x\Bigr)u^\alpha\bar u^\beta . \tag{1.1}\]

Equation (0.1) is \(\partial_tu_x=-i\,\partial_{\bar u_x}H\) with the (formal) Hamiltonian

\[ H=\sum_xV_x|u_x|^2+\varepsilon\sum_x\bigl(\bar u_xu_{x+1}+\bar u_{x+1}u_x\bigr)+\frac\lambda{p+1}\sum_x|u_x|^{2p+2}, \]

so \(\frac d{dt}F(u(t))=\{F,H\}(u(t))\) for every polynomial \(F\) in finitely many variables; only finitely many terms of \(H\) contribute.

For \(y\in\mathbb Z\) let \(N_y(u)=\sum_{x\le y}|u_x|^2\). By (0.1), \(\frac d{dt}|u_x|^2=2\varepsilon\,\mathrm{Im}\bigl(\bar u_x(u_{x+1}+u_{x-1})\bigr)\). We sum over \(-m\le x\le y\) and integrate in time; the terms inside cancel in pairs, and the term at the left end, \(2\varepsilon\,\mathrm{Im}(\bar u_{-m}u_{-m-1})\), is bounded by \(|\varepsilon|\sum_x|u_x(t)|^2\), which is bounded on bounded time intervals because \(u\in C(\mathbb R;\ell^2(\mathbb Z))\), and for every \(t\) it tends to 0 as \(m\to\infty\). So \(N_y(u(t))\) is continuously differentiable and

\[ \tfrac d{dt}N_y(u(t))=2\varepsilon\,\mathrm{Im}\bigl(\bar u_y(t)u_{y+1}(t)\bigr) . \tag{1.2}\]

In the same way one sees that \(\nu\) is conserved.

**1.2 The norm.** For \(F\) as above let \(\lceil F\rceil(z)=\sum_{\alpha,\beta}|F_{\alpha\beta}|\,z^{\alpha+\beta}\), \(z\in[0,\infty)^I\). This is a polynomial with non-negative coefficients. We consider only polynomials whose monomials all have degree \(\ge2\). For \(\rho>0\) let

\[ \|F\|=\|F\|_\rho=\frac1\rho\,\sup\bigl\{|\nabla\lceil F\rceil(z)|:\ z\in[0,\infty)^I,\ |z|\le\rho\bigr\} \]

(Euclidean norms). Obviously \(\|F+G\|\le\|F\|+\|G\|\), and \(\|F'\|\le c\,\|F\|\) if \(F'\) is obtained from \(F\) by multiplying the coefficients with numbers of modulus at most \(c\).

(N1) *If \(F,G\) have degrees at most \(d_F,d_G\), then \(\|\{F,G\}\|\le e\,(d_F+d_G-2)\,\|F\|\,\|G\|\).*

(N2) *If \(F\) depends only on \(u_x,\bar u_x\), \(x\in I\), and \(\sum_{x\in I}|u_x|^2\le\rho^2\), then \(|F(u)|\le\frac12\|F\|\sum_{x\in I}|u_x|^2\).*

*Proof.* Let \(f=\lceil F\rceil\), \(g=\lceil G\rceil\). We write \(\le\) between polynomials with real coefficients if it holds for every coefficient; this is preserved by sums, by products with polynomials that have non-negative coefficients, and by derivatives. As \(\lceil\partial_{u_x}F\rceil+\lceil\partial_{\bar u_x}F\rceil=\partial_xf\), we have \(\lceil\{F,G\}\rceil\le\sum_x\partial_xf\,\partial_xg=\nabla f\cdot\nabla g\), hence, for each component,

\[ \nabla\lceil\{F,G\}\rceil(z)\le D^2f(z)\,\nabla g(z)+D^2g(z)\,\nabla f(z)\qquad(z\in[0,\infty)^I) . \]

For \(z,h\in[0,\infty)^I\) and \(\tau>0\) Taylor's formula and the positivity of the coefficients give \(\tau D^2f(z)h\le\nabla f(z+\tau h)\) (each component). Moreover \(\nabla f(\sigma z)\le\sigma^{d_F-1}\nabla f(z)\) for \(\sigma\ge1\), so \(|\nabla f(z')|\le\sigma^{d_F-1}\rho\|F\|\) for \(|z'|\le\sigma\rho\). Let \(|z|\le\rho\) and \(h=\nabla g(z)\), so \(|h|\le\rho\|G\|\); we may assume \(\|G\|>0\). With \(\tau=1/((d_F-1)\|G\|)\) we have \(|z+\tau h|\le(1+\frac1{d_F-1})\rho\), hence

\[ |D^2f(z)h|\le(d_F-1)\,\|G\|\,\Bigl(1+\frac1{d_F-1}\Bigr)^{d_F-1}\rho\,\|F\|\le e\,(d_F-1)\,\rho\,\|F\|\,\|G\| . \]

The other term is estimated in the same way. This proves (N1).

For (N2) let \(z=(|u_x|)_{x\in I}\neq0\). Since all monomials of \(f\) have degree \(\ge2\), \(\nabla f(\sigma z')\le\sigma\nabla f(z')\) for \(0\le\sigma\le1\), \(z'\ge0\). With \(z=\frac{|z|}\rho z'\), \(|z'|=\rho\), we get \(|\nabla f(z)|\le\frac{|z|}\rho\,\rho\,\|F\|\), and \(|F(u)|\le f(z)=\int_0^1\nabla f(\sigma z)\cdot z\,d\sigma\le\int_0^1\sigma\,d\sigma\,|\nabla f(z)|\,|z|\le\frac12\|F\|\,|z|^2\). \(\square\)

**1.3 The barrier lemma.** (In this section \(s\) is the order of a polynomial, not the number in (0.3), \(N\) is the polynomial defined below, and \(\alpha,\beta\) are multi-indices.) Let \(n\in\mathbb N\). We call \(y\in\mathbb Z\) an *\(n\)-barrier* if

\[ |V_x-b|\le\frac\Delta{4n}\ \text{ for }y-n+1\le x\le y\qquad\text{and}\qquad|V_x-a|\le\frac\Delta{4n}\ \text{ for }y+1\le x\le y+n . \tag{1.3}\]

Let \(J_s=J_s(y)=\{y-s+1,\dots,y+s\}\), \(I_n(y)=J_{n+1}(y)=\{y-n,\dots,y+n+1\}\), and \(m_y(u)=\sum_{x\in I_n(y)}|u_x|^2\).

**Lemma 1.** *Let \(y\) be an \(n\)-barrier. There are real polynomials \(U,\mathcal R\) in \(u_x,\bar u_x\), \(x\in I_n(y)\), such that for every solution \(u\) of (0.1)*

\[ \tfrac d{dt}\bigl[N_y(u(t))+U(u(t))\bigr]=\mathcal R(u(t)) , \tag{1.4}\]

*and with the following property. If \(\rho>0\) and \(Y:=5000\,p\,n\,(|\varepsilon|+|\lambda|\rho^{2p})/\Delta\le\frac12\), then for all \(u\) with \(m_y(u)\le\rho^2\)*

\[ |U(u)|\le\tfrac18\,Y\,m_y(u),\qquad|\mathcal R(u)|\le\Delta\,Y^{n+1}\,m_y(u) . \tag{1.5}\]

*\(U\) and \(\mathcal R\) depend on \(V,\varepsilon,\lambda,p,n,y\), but not on \(\rho\).*

*Proof.* We fix \(I=I_n(y)\), and all polynomials are polynomials in \(u_x,\bar u_x\), \(x\in I\). Let

\[ H_0=\sum_{x\in I}V_x|u_x|^2,\qquad P=\varepsilon\sum_{x,\,x+1\in I}\bigl(\bar u_xu_{x+1}+\bar u_{x+1}u_x\bigr)+\frac\lambda{p+1}\sum_{x\in I}|u_x|^{2p+2},\qquad N=\sum_{x\in I,\,x\le y}|u_x|^2 . \]

The *charge* of a monomial is \(\chi=\sum_{x\le y}k_x\). By (1.1), \(\{N,u^\alpha\bar u^\beta\}=i\chi\,u^\alpha\bar u^\beta\). We say that a polynomial has *order* \(s\in\mathbb N_0\) if for each of its monomials the degree is at least 2 and at most \(2ps+2\), \(|k|_1\le2s\) and \(\sum_xk_x=0\). So \(H_0,N\) have order 0 and \(P\) has order 1. If \(F\) has order \(s\) and \(G\) has order \(s'\), then \(\{F,G\}\) has order \(s+s'\).

**(a) The algorithm.** For given polynomials \(\Gamma_1,\Gamma_2,\dots\) let \(L_jF=\{F,\Gamma_j\}\), \(E_0F=F\) and

\[ E_sF=\sum_{j=1}^s\frac js\,L_jE_{s-j}F\qquad(s\ge1). \]

We define \(\Psi_s,Z_s,\Gamma_s\) for \(1\le s\le n\) by recursion: \(\Psi_1=P\),

\[ \Psi_s=-\frac{s-1}s\,L_{s-1}P-\sum_{i=1}^{s-1}\frac is\,E_{s-i}Z_i\qquad(2\le s\le n), \tag{1.6}\]

\(Z_s\) is the sum of all monomials of \(\Psi_s\) (with their coefficients) that have charge 0, and \(\Gamma_s\) is obtained from the monomials of \(\Psi_s\) with charge \(\ne0\) by dividing the coefficient of \(u^\alpha\bar u^\beta\) by \(if_k\), \(f_k=\sum_xk_xV_x\). By (1.1)

\[ \{H_0,\Gamma_s\}+Z_s=\Psi_s . \tag{1.7}\]

*Claim 1. For \(1\le s\le n\): \(\Psi_s,Z_s,\Gamma_s\) have order \(s\) and are real; \(\Gamma_s\) depends only on the sites in \(J_s\); for \(s\ge2\) also \(\Psi_s\) and \(Z_s\) depend only on the sites in \(J_s\); and \(|f_k|\ge\frac\Delta2\) for every monomial of \(\Psi_s\) with charge \(\neq0\).*

Proof by induction. For \(s=1\) the monomials of \(P\) with charge \(\ne0\) are \(\varepsilon\bar u_yu_{y+1}\) and \(\varepsilon\bar u_{y+1}u_y\), and \(J_1=\{y,y+1\}\). Let \(s\ge2\), and let the claim be true for smaller numbers. The order of \(\Psi_s\) is clear. A monomial \(F\) of \(P\) contains one site or two neighbouring sites. So if \(\{F,\Gamma_j\}\ne0\), then \(F\) contains a site of \(J_j\), and \(\{F,\Gamma_j\}\) depends only on sites in \(J_{j+1}\). If \(F\) depends only on sites in \(J_i\), then \(\{F,\Gamma_j\}\) depends only on sites in \(J_{\max\{i,j\}}\). The monomials of \(Z_1\) are monomials of \(P\). So \(L_{s-1}P\) and \(E_{s-i}Z_i\), \(1\le i\le s-1\), which are linear combinations of \(L_{j_1}\cdots L_{j_l}Z_i\) with \(j_1+\dots+j_l=s-i\ge1\), depend only on sites in \(J_s\). Now let a monomial of \(\Psi_s\), \(1\le s\le n\), have the charge \(\chi\ne0\). Its sites are in \(J_s\subset J_n\), \(|k|_1\le2n\) and \(\sum_{x>y}k_x=-\chi\). So by (1.3)

\[ |f_k-\Delta\chi|=\Bigl|\sum_{x\le y}k_x(V_x-b)+\sum_{x>y}k_x(V_x-a)\Bigr|\le2n\cdot\frac\Delta{4n}=\frac\Delta2 , \]

hence \(|f_k|\ge\frac\Delta2\). As \(f_{-k}=-f_k\) and the charge of \(\bar u^\alpha u^\beta\) is \(-\chi\), \(\Gamma_s\) and \(Z_s\) are real if \(\Psi_s\) is real. This proves Claim 1.

**(b) The identities.** *Claim 2. (i) \(E_m\{F,G\}=\sum_{i=0}^m\{E_iF,E_{m-i}G\}\) for all \(F,G\) and \(0\le m\le n\). (ii) \(E_sH_0+\sum_{i=1}^sE_{s-i}Z_i\) is equal to \(P\) for \(s=1\) and to 0 for \(2\le s\le n\).*

(i) By the Jacobi identity \(L_j\{F,G\}=\{L_jF,G\}+\{F,L_jG\}\). So by induction

\[ mE_m\{F,G\}=\sum_{j=1}^mj\,L_j\sum_{i+l=m-j}\{E_iF,E_lG\}=\sum_{i+l=m}\Bigl(\Bigl\{\sum_{j=1}^ijL_jE_{i-j}F,E_lG\Bigr\}+\Bigl\{E_iF,\sum_{j=1}^ljL_jE_{l-j}G\Bigr\}\Bigr)=\sum_{i+l=m}(i+l)\{E_iF,E_lG\}. \]

(ii) For \(s=1\) this is (1.7), as \(E_1H_0=\{H_0,\Gamma_1\}\). Let \(s\ge2\). By the definition of \(E_s\), and by induction for \(E_{s-j}H_0\), \(1\le j\le s-1\),

\[ E_sH_0=\{H_0,\Gamma_s\}+\sum_{j=1}^{s-1}\frac js\,L_jE_{s-j}H_0=\{H_0,\Gamma_s\}+\frac{s-1}s\,L_{s-1}P-\sum_{i=1}^{s-1}\ \sum_{j=1}^{s-i}\frac js\,L_jE_{s-i-j}Z_i . \]

The inner sum is \(\frac{s-i}sE_{s-i}Z_i\). So \(E_sH_0+\sum_{i=1}^sE_{s-i}Z_i=\{H_0,\Gamma_s\}+Z_s+\frac{s-1}sL_{s-1}P+\sum_{i=1}^{s-1}\frac isE_{s-i}Z_i\), and this is 0 by (1.7) and (1.6). This proves Claim 2.

Let \(U_m=E_mN\) for \(0\le m\le n\). For \(1\le m\le n\), by Claim 2,

\[ \{U_m,H_0\}+\{U_{m-1},P\}=\sum_{i=0}^m\{E_{m-i}N,E_iH_0\}+\sum_{i=1}^m\sum_{l=1}^i\{E_{m-i}N,E_{i-l}Z_l\}=E_m\{N,H_0\}+\sum_{l=1}^mE_{m-l}\{N,Z_l\}=0, \]

because \(\{N,H_0\}=0\), and \(\{N,Z_l\}=0\) since \(Z_l\) has only monomials of charge 0. We add these identities. With \(U=\sum_{m=1}^nU_m\)

\[ \{N+U,\,H_0+P\}=\sum_{m=1}^n\{U_m,H_0\}+\sum_{m=0}^n\{U_m,P\}=\{U_n,P\}=:\mathcal R . \tag{1.8}\]

\(U\) is real, and it depends only on the sites in \(J_n\), because \(\{N,\Gamma_j\}\) depends only on the sites in \(J_j\). All terms of \(H\) that contain a site of \(J_n\) are terms of \(H_0+P\). So \(\frac d{dt}U(u(t))=\{U,H_0+P\}(u(t))\). The only terms of \(H_0+P\) with charge \(\neq0\) are \(\varepsilon\bar u_yu_{y+1}\) (charge \(-1\)) and \(\varepsilon\bar u_{y+1}u_y\) (charge 1). So \(\{N,H_0+P\}=-i\varepsilon\bar u_yu_{y+1}+i\varepsilon\bar u_{y+1}u_y=2\varepsilon\,\mathrm{Im}(\bar u_yu_{y+1})\), and this is \(\frac d{dt}N_y(u(t))\) by (1.2). Together this is (1.4).

**(c) The estimates.** Let \(\rho\) and \(Y\le\frac12\) be as in the lemma, \(\|\cdot\|=\|\cdot\|_\rho\), and \(\mathsf g=4|\varepsilon|+2|\lambda|\rho^{2p}\). The gradient of \(\lceil P\rceil\) at \(z\) has the components \(2|\varepsilon|(z_{x+1}+z_{x-1})+2|\lambda|z_x^{2p+1}\) (with \(z_x=0\) for \(x\notin I\)), and \(\nabla\lceil N\rceil(z)=(2z_x1_{x\le y})_x\). So

\[ \|P\|\le\mathsf g,\qquad\|N\|\le2 . \]

If \(F,G\) have the orders \(s,s'\) with \(s+s'\le n+1\), then \(d_F+d_G-2\le2p(n+1)+2\le6pn\), and (N1) gives

\[ \|\{F,G\}\|\le\mathsf b\,\|F\|\,\|G\|,\qquad\mathsf b=6e\,p\,n,\qquad\frac{2\,\mathsf b\,\mathsf g}\Delta\le\frac{48e\,pn(|\varepsilon|+|\lambda|\rho^{2p})}\Delta\le\frac Y{32} . \tag{1.9}\]

*Claim 3. For \(1\le s\le n\): \(\|\Psi_s\|\le\mathsf g\,\dfrac{Y^{s-1}}{s^2}\), and \(\|E_sF\|\le\dfrac{Y^s}{16\,s^2}\|F\|\) for every \(F\) of order at most \(n-s\).*

Proof by induction. We use \(\sum_{j=1}^{s-1}\frac1{j^2(s-j)^2}\le\frac7{s^2}\); indeed \(\frac1{j(s-j)}=\frac1s\bigl(\frac1j+\frac1{s-j}\bigr)\), so the sum is at most \(\frac2{s^2}\cdot2\cdot\frac{\pi^2}6\). By Claim 1 and the estimate for \(\Psi_j\), \(\|\Gamma_j\|\le\frac2\Delta\|\Psi_j\|\), so \(\mathsf b\|\Gamma_j\|\le\frac Y{32}\frac{Y^{j-1}}{j^2}=\frac{Y^j}{32j^2}\).

*\(\Psi_s\).* \(\|\Psi_1\|\le\mathsf g\). For \(s\ge2\), by (1.6), (1.9), the estimates for smaller numbers and \((s-1)^2\ge\frac{s^2}4\),

\[ \|\Psi_s\|\le\frac{Y^{s-1}}{32(s-1)^2}\,\mathsf g+\sum_{i=1}^{s-1}\frac{Y^{s-i}}{16(s-i)^2}\cdot\mathsf g\,\frac{Y^{i-1}}{i^2}\le\mathsf g\,\frac{Y^{s-1}}{s^2}\Bigl(\frac4{32}+\frac7{16}\Bigr)\le\mathsf g\,\frac{Y^{s-1}}{s^2} . \]

*\(E_s\).* By the estimates for \(\Gamma_1,\dots,\Gamma_s\) and for \(E_1,\dots,E_{s-1}\),

\[ \|E_sF\|\le\sum_{j=1}^s\mathsf b\,\|\Gamma_j\|\,\|E_{s-j}F\|\le\frac{Y^s}{32s^2}\|F\|+\sum_{j=1}^{s-1}\frac{Y^j}{32j^2}\cdot\frac{Y^{s-j}}{16(s-j)^2}\|F\|\le\frac{Y^s}{32s^2}\Bigl(1+\frac7{16}\Bigr)\|F\|\le\frac{Y^s}{16s^2}\|F\| . \]

This proves Claim 3.

So \(\|U_m\|\le\frac{Y^m}{8m^2}\), and \(\|\mathcal R\|\le\mathsf b\,\|U_n\|\,\mathsf g\le\frac{\Delta Y}{64}\cdot\frac{Y^n}{8n^2}\le\Delta Y^{n+1}\). By (N2), for \(m_y(u)\le\rho^2\),

\[ |U(u)|\le\frac12\sum_{m=1}^n\frac{Y^m}{8m^2}\,m_y(u)\le\frac Y{16}\cdot\frac{\pi^2}6\,m_y(u)\le\frac Y8\,m_y(u),\qquad|\mathcal R(u)|\le\Delta\,Y^{n+1}\,m_y(u) . \qquad\square\]

*Remark.* (1.7), Claim 2, (1.8), the bounds \(|k|_1\le2s\) and \(|f_k|\ge\frac\Delta2\), and the statements about the sites were also checked by a computer on all \(2n+2\) sites of \(I_n(y)\), in exact arithmetic modulo the prime \(2^{61}-1\), for \((n,p)=(n,1)\) with \(n\le6\), \((n,2)\) with \(n\le5\), \((n,3)\) with \(n\le3\), and \((1,4)\). The proof does not use this.

## 2. The number of barriers between two points

Fix \(n\in\mathbb N\). The intervals \(I_n(y)\), \(y\in(2n+2)\mathbb Z\), are disjoint, and their union is \(\mathbb Z\). Only the \(n\)-barriers \(y\in(2n+2)\mathbb Z\) will be used. For different \(y\in(2n+2)\mathbb Z\) the events "\(y\) is an \(n\)-barrier" are independent, and each has the probability \(\pi_n\). As \(a\) and \(b\) are different points and \(\frac\Delta{4n}<\frac\Delta2\), \(\mathbb P(|V_0-a|\le\frac\Delta{4n})+\mathbb P(|V_0-b|\le\frac\Delta{4n})\le1\), so

\[ \pi_n\le4^{-n}\le\tfrac14,\qquad\frac1{\theta_n}=\frac{2n+2}{\pi_n}\ge8(n+1) . \tag{2.1}\]

For \(x\in\mathbb Z\) let \(\mathsf T^0(x)\) be the number of \(n\)-barriers \(y\in(2n+2)\mathbb Z\) with \(0\le y<x\) if \(x>0\), and with \(x\le y<0\) if \(x<0\); \(\mathsf T^0(0)=0\).

**Lemma 2.** *There are random variables \(X_*(n)\in\mathbb N_0\cup\{\infty\}\), \(n\in\mathbb N\), which depend only on \(V\), the distribution and \(a,b\), such that*

\[ \tfrac45\,\theta_n|x|\le\mathsf T^0(x)\le\tfrac65\,\theta_n|x|\qquad\text{for all }x\in\mathbb Z\text{ with }|x|\ge X_*(n), \tag{2.2}\]

*and \(C_V:=3\sup_{n\ge1}\bigl(X_*(n)-\frac{600}{\theta_n}\log\frac{2400n}{\theta_n}\bigr)_+\) is almost surely finite. More precisely \(\mathbb P(C_V>y)\le\min\{10^{-9},\frac1{24y^2}\}\) for \(y>0\), so \(\mathbb P(C_V\neq0)\le10^{-9}\) and \(\mathbb E\,C_V\le10^{-4}\).*

*Proof.* We write \(\theta=\theta_n\). Let \(X_*(n)\) be the smallest \(X\in\mathbb N_0\) for which the two inequalities in (2.2) hold for all \(|x|\ge X\) (\(X_*(n)=\infty\) if there is none). We show

\[ \mathbb P(X_*(n)>X)\le\frac{2400}\theta\,e^{-\theta X/200}\qquad\text{for all }X\ge0 . \tag{2.3}\]

If \(X<40(n+1)+1\), then \(\theta X/200\le1\) by (2.1), and the right-hand side is larger than 1. Let \(X\ge40(n+1)+1\). If \(X_*(n)>X\), then there is \(x\) with \(|x|\ge X-1\) that violates (2.2). Let \(|x|\ge X-1\ge40(n+1)=20(2n+2)\). \(\mathsf T^0(x)\) is a sum of \(\mathsf k\) independent Bernoulli variables with parameter \(\pi_n\), where \(|\mathsf k-\frac{|x|}{2n+2}|\le1\le\frac1{20}\frac{|x|}{2n+2}\). So its mean \(\mathsf m\) satisfies \(\frac{19}{20}\theta|x|\le\mathsf m\le\frac{21}{20}\theta|x|\), hence \(\frac65\theta|x|\ge\frac87\mathsf m\) and \(\frac45\theta|x|\le\frac{16}{19}\mathsf m\). The inequalities of Chernoff, \(\mathbb P(S\ge(1+\delta)\mathsf m)\le e^{-\delta^2\mathsf m/3}\) and \(\mathbb P(S\le(1-\delta)\mathsf m)\le e^{-\delta^2\mathsf m/2}\) for \(0<\delta\le1\), show that \(x\) violates (2.2) with a probability of at most \(e^{-\mathsf m/147}+e^{-9\mathsf m/722}\le2e^{-\theta|x|/160}\). The sum over all these \(x\) (both signs) is at most

\[ 4\sum_{j\ge X-1}e^{-\theta j/160}\le4\,e^{-\theta(X-1)/160}\Bigl(1+\frac{160}\theta\Bigr)\le\frac{2400}\theta\,e^{-\theta X/200} . \]

This proves (2.3). By (2.3), and since \(z^2e^{-zy/600}\le\bigl(\frac{1200}{ey}\bigr)^2\) for \(z>0\), we have for \(y>0\)

\[ \mathbb P\Bigl(X_*(n)>\frac{600}\theta\log\frac{2400n}\theta+\frac y3\Bigr)\le\frac{2400}\theta\Bigl(\frac\theta{2400n}\Bigr)^3e^{-\theta y/600}=\frac{\theta^2e^{-\theta y/600}}{2400^2\,n^3}\le\frac1{4e^2\,n^3\,y^2}, \]

and the sum over \(n\ge1\) is at most \(\frac1{24y^2}\), because \(\sum_nn^{-3}<1.203\). If we use only \(e^{-\theta y/600}\le1\) and \(\theta_n\le\frac1{16}\), see (2.1), the sum is at most \(\frac{1.203}{256\cdot2400^2}<10^{-9}\). Finally \(\mathbb E\,C_V\le\int_0^\infty\min\{10^{-9},\frac1{24y^2}\}\,dy=2\,(10^{-9}/24)^{1/2}<10^{-4}\). \(\square\)

**Counting only the barriers outside a ball.** Let \(d_0\ge0\). An \(n\)-barrier \(y\in(2n+2)\mathbb Z\) is called *admissible* if \(I_n(y)\cap(-d_0,d_0)=\emptyset\). (For \(d_0=0\) all are admissible.) Let \(\mathsf T(x)\) be defined as \(\mathsf T^0(x)\), but with admissible barriers only.

**Lemma 3.** *If \(X_*(n)<\infty\), then for all \(x\in\mathbb Z\)*

\[ \mathsf T(x)\le\tfrac65\,\theta_n\,\bigl(|x|+X_*(n)\bigr),\qquad|x|\le\frac5{4\theta_n}\,\mathsf T(x)+\tfrac32\,\bigl(d_0+n+1+X_*(n)\bigr) . \tag{2.4}\]

*Proof.* \(\mathsf T^0(x)\) and \(\mathsf T^0(-x)\) are non-decreasing in \(x\ge0\). So \(\mathsf T(x)\le\mathsf T^0(x)\le\frac65\theta_n\max\{|x|,X_*(n)\}\) for all \(x\). This is the first inequality. If \(|x|<X_*(n)\), the second one is trivial. Let \(|x|\ge X_*(n)\). If an \(n\)-barrier \(y\ge0\) is not admissible, then \(y-n<d_0\), so \(0\le y<z:=\lceil d_0\rceil+n\); if \(y<0\) and \(y\) is not admissible, then \(y+n+1>-d_0\), so \(-z\le y<0\). Hence, with the sign of \(x\), \(\mathsf T(x)\ge\mathsf T^0(x)-\mathsf T^0(\pm z)\ge\frac45\theta_n|x|-\frac65\theta_n(z+X_*(n))\), and \(z\le d_0+n+1\). \(\square\)

If \(X_*(n)<\infty\), then \(\mathsf T(x)\to\infty\) for \(x\to\pm\infty\). So we can number the admissible barriers, \(0\le y_1<y_2<\dots\) and \(0>y_{-1}>y_{-2}>\dots\). For \(k\ge1\)

\[ \{x\in\mathbb Z:\mathsf T(x)\ge k\}=\{x>y_k\}\cup\{x\le y_{-k}\} . \tag{2.5}\]

Moreover

\[ \mathsf T(x)\in\{k-1,k\}\qquad\text{for all }x\in I_n(y_k)\cup I_n(y_{-k}),\ k\ge1 . \tag{2.6}\]

Indeed, let \(x\in I_n(y_k)\). As the intervals \(I_n(y)\) are disjoint, \(x>y_{k-1}\) if \(k\ge2\), and \(x\le y_{k+1}\). If \(y_k>0\), then \(x\ge y_k-n>0\), and (2.6) follows from (2.5). If \(y_k=0\), then \(k=1\), and for \(x\in I_n(0)=\{-n,\dots,n+1\}\) we have \(x>y_{-1}\), because \(y_{-1}\le-(2n+2)\); so \(\mathsf T(x)\le1\). If \(x\in I_n(y_{-k})\), then \(x\le y_{-k}+n+1<0\), \(x>y_{-k-1}\), and \(x\le y_{-k+1}\) if \(k\ge2\). Again (2.6) follows from (2.5).

## 3. Proof of Theorem 1

We take \(V\) such that \(C_V<\infty\). Let \(n,p,\varepsilon,\lambda,d_0,t,u,s\) be as in Theorem 1, \(Y\le\frac12\), and put

\[ \omega=\Delta\,Y^{n+1},\qquad\theta=\theta_n,\qquad X_*=X_*(n)\le\frac{C_V}3+\frac{600}\theta\log\frac{2400n}\theta . \tag{3.1}\]

In 3.2 the sums over \(k\) are finite. In 3.3 the numbers \(\delta_k,\delta_k'\) decay exponentially in \(k\), uniformly for \(\tau\in[0,t]\), and \(B_k\), \(U_{y_{\pm k}}\) and their derivatives are bounded uniformly in \(k\) and \(\tau\). So all sums over \(k\) can be differentiated term by term.

**3.1 Lemma 1 at the admissible barriers.** For every admissible barrier \(y\), with the polynomials \(U_y,\mathcal R_y\) of Lemma 1, for all \(t'\in[0,t]\)

\[ |U_y(u(t'))|\le\tfrac18Y\,m_y(u(t')),\qquad|\mathcal R_y(u(t'))|\le\omega\,m_y(u(t')) . \tag{3.2}\]

If \(\lambda=0\), this is Lemma 1 with \(\rho^2=\nu\). If \(\lambda s\neq0\), take \(\rho>0\) with \(|\lambda|\rho^{2p}=s\); then \(m_y(u(t'))\le\rho^2\) by (0.3), because \(I_n(y)\) has \(2n+2\) sites and does not meet \((-d_0,d_0)\). If \(\lambda\ne0=s\), then \(m_y(u(t'))=0\), and both sides are 0.

Let \(w_0\le w_1\le w_2\le\dots\) be bounded real numbers, and \(\delta_k=w_k-w_{k-1}\ge0\) for \(k\ge1\). By (2.5)

\[ \sum_xw_{\mathsf T(x)}|u_x|^2=w_0\,\nu+\sum_{k\ge1}\delta_kB_k,\qquad B_k=\sum_{x>y_k}|u_x|^2+\sum_{x\le y_{-k}}|u_x|^2=\nu-N_{y_k}+N_{y_{-k}} . \tag{3.3}\]

By Lemma 1, \(\frac d{dt}\bigl(B_k-U_{y_k}+U_{y_{-k}}\bigr)=-\mathcal R_{y_k}+\mathcal R_{y_{-k}}\) along the solution. The intervals \(I_n(y_{\pm k})\) are disjoint. So by (3.2) and (2.6), for all numbers \(g_j\ge0\) with \(\delta_k\le g_j\) for \(j\in\{k-1,k\}\),

\[ \sum_{k\ge1}\delta_k\bigl(|U_{y_k}|+|U_{y_{-k}}|\bigr)\le\frac Y8\sum_xg_{\mathsf T(x)}|u_x|^2,\qquad\sum_{k\ge1}\delta_k\bigl(|\mathcal R_{y_k}|+|\mathcal R_{y_{-k}}|\bigr)\le\omega\sum_xg_{\mathsf T(x)}|u_x|^2 . \tag{3.4}\]

**3.2 Part (a).** Let \(q\ge1\), \(X_q(0)<\infty\), and let \(N>q\) be an integer. Put \(w_k=\min\{k+q,N\}^q\). If \(j\in\{k-1,k\}\) and \(\delta_k\neq0\), then

\[ \delta_k\le q\,\min\{k+q,N\}^{q-1}\le q\,\bigl(\min\{j+q,N\}+1\bigr)^{q-1}\le q\,\bigl(1+\tfrac1q\bigr)^{q-1}\min\{j+q,N\}^{q-1}\le e\,q\,w_j^{(q-1)/q}=:g_j . \]

For a function \(W\ge0\) on \(\mathbb Z\) and \(\tau\in[0,t]\) let \(\|W\|_{(\tau)}=\bigl(\frac1\nu\sum_xW(x)^q|u_x(\tau)|^2\bigr)^{1/q}\). Let \(W_N(x)=\min\{\mathsf T(x)+q,N\}\) and \(G=\max_{0\le\tau\le t}\|W_N\|_{(\tau)}\). By Hölder's inequality \(\frac1\nu\sum_xg_{\mathsf T(x)}|u_x(\tau)|^2\le e\,q\,G^{q-1}\). Let \(\tau\in[0,t]\) be a point where the maximum \(G\) is attained. We integrate the derivative of \(\sum_k\delta_k(B_k-U_{y_k}+U_{y_{-k}})\) over \([0,\tau]\). By (3.3) and (3.4)

\[ G^q\le\|W_N\|_{(0)}^q+e\,q\,G^{q-1}\Bigl(\frac{2Y}8+\omega t\Bigr) . \]

We divide by \(G^{q-1}\) and use \(\|W_N\|_{(0)}\le G\) and \(Y\le\frac12\): \(\|W_N\|_{(t)}\le G\le\|W_N\|_{(0)}+q\bigl(\frac e8+e\,\omega t\bigr)\). For \(N\to\infty\) this gives the same inequality for \(\mathsf T+q\) in place of \(W_N\); the right-hand side is finite by (2.4). With Minkowski's inequality

\[ \|\mathsf T\|_{(t)}\le\|\mathsf T+q\|_{(t)}\le\|\mathsf T\|_{(0)}+q+q\Bigl(\frac e8+e\,\omega t\Bigr)\le\|\mathsf T\|_{(0)}+q\Bigl(\frac32+e\,\omega t\Bigr) . \]

By (2.4) and Minkowski's inequality again

\[ X_q(t)\le\frac5{4\theta}\|\mathsf T\|_{(t)}+\frac32(d_0+n+1+X_*)\le\frac5{4\theta}\Bigl[\frac{6\theta}5\bigl(X_q(0)+X_*\bigr)+q\Bigl(\frac32+e\,\omega t\Bigr)\Bigr]+\frac32(d_0+n+1+X_*) \]

\[ =\frac32\bigl(X_q(0)+d_0\bigr)+3X_*+\frac32(n+1)+\frac{15\,q}{8\,\theta}+\frac{5e}{4\theta}\,q\,\omega t . \]

Here \(\frac{5e}4<7\), \(\frac32(n+1)\le\frac3{16\,\theta}\) by (2.1), and \(3X_*\le C_V+\frac{1800}\theta\log\frac{2400n}\theta\). As \(\log\frac{2400n}\theta>1\), the terms without \(t\) and \(C_V\) are at most \(q\,\frac{1800+1+2}{\theta}\log\frac{2400n}\theta\le q\,A_n\). This is (0.5).

**3.3 Part (b).** Let \(F(z)=1/(1+e^{-z})\). Then \(F'=F(1-F)>0\) and \((\log F')'=1-2F\in(-1,1)\), so

\[ F'(z)\le e\,F'(z')\ \text{ if }|z-z'|\le1,\qquad F'\le F\le\min\{1,e^z\},\qquad F(z)\ge\tfrac12\ \text{ for }z\ge0 . \tag{3.5}\]

Let \(X,L\ge0\), \(v=2e\,\omega\), \(z_0=\frac65\theta(X+X_*)+L\), and for \(\tau\in[0,t]\)

\[ w_k(\tau)=F(k-z_0-v\tau),\qquad S(\tau)=\sum_xw_{\mathsf T(x)}(\tau)\,|u_x(\tau)|^2,\qquad\mathsf D(\tau)=\sum_xF'\bigl(\mathsf T(x)-z_0-v\tau\bigr)|u_x(\tau)|^2\le S(\tau) . \]

By (3.5), \(\delta_k(\tau)=w_k(\tau)-w_{k-1}(\tau)\le e\,F'(j-z_0-v\tau)\) for \(j\in\{k-1,k\}\). So (3.4) holds with \(e\,\mathsf D(\tau)\) in place of \(\sum_xg_{\mathsf T(x)}|u_x|^2\). Moreover \(\delta_k'(\tau)=-v\bigl[F'(k-z_0-v\tau)-F'(k-1-z_0-v\tau)\bigr]\). By (3.5) the larger one of the two values of \(F'\) is at most \(e\) times the smaller one, hence \(|\delta_k'(\tau)|\le(e-1)\,v\,F'(j-z_0-v\tau)\) for \(j\in\{k-1,k\}\). Now let

\[ \widetilde S(\tau)=S(\tau)-\sum_{k\ge1}\delta_k(\tau)\bigl(U_{y_k}-U_{y_{-k}}\bigr)(u(\tau)) . \]

By (3.3) the derivative of \(S\) consists of \(\sum_xw_{\mathsf T(x)}'(\tau)|u_x|^2=-v\,\mathsf D\) and of \(\sum_k\delta_k\frac d{d\tau}B_k\). So

\[ \frac{d\widetilde S}{d\tau}=-v\,\mathsf D+\sum_{k\ge1}\delta_k\bigl(-\mathcal R_{y_k}+\mathcal R_{y_{-k}}\bigr)-\sum_{k\ge1}\delta_k'\bigl(U_{y_k}-U_{y_{-k}}\bigr)\le\Bigl(-v+e\,\omega+(e-1)\,v\,\frac Y8\Bigr)\mathsf D\le\Bigl(-1+\frac12+\frac{e-1}{16}\Bigr)v\,\mathsf D\le0 . \]

Also \(|\widetilde S-S|\le\frac Y8e\,\mathsf D\le\frac e{16}S\). Therefore

\[ S(t)\le\frac{1+e/16}{1-e/16}\,S(0)\le\frac32\,S(0) . \]

*At time 0:* if \(|x|\le X\), then \(\mathsf T(x)\le\frac65\theta(X+X_*)=z_0-L\) by (2.4), so \(w_{\mathsf T(x)}(0)\le e^{-L}\). Hence \(S(0)\le e^{-L}\nu+\sum_{|x|>X}|u_x(0)|^2\).

*At time \(t\):* let

\[ |x|>\frac5{4\theta}(z_0+vt)+\frac32(d_0+n+1+X_*)=\frac32(X+d_0)+3X_*+\frac32(n+1)+\frac{5L}{4\theta}+\frac{5e\,\omega t}{2\theta} . \]

Then \(\mathsf T(x)>z_0+vt\) by (2.4), so \(w_{\mathsf T(x)}(t)\ge\frac12\). The sum of \(|u_x(t)|^2\) over these \(x\) is therefore at most \(2S(t)\le3S(0)\). Finally, as in 3.2, \(3X_*+\frac32(n+1)+\frac{5L}{4\theta}\le C_V+(1+L)A_n\), and \(\frac{5e}2<7\). This is (0.6). \(\square\)

## 4. Proof of the corollaries

**Lemma 4.** *Let \(\mathsf P\) be a probability measure on \(\mathbb R\) that is not concentrated in one point. There are points \(a<b\) of its support and \(c_0\in(0,1]\) such that (0.7) holds with \(\gamma=1\). If \(\mathsf P\) has an atom, this is also true for \(\gamma=\frac12\), and if \(\mathsf P\) has two atoms, for \(\gamma=0\).*

*Proof.* Let \(\mathsf B(x,\delta)=[x-\delta,x+\delta]\). We say that \(x\) has the exponent \(\mathsf h\ge0\) if there is \(c(x)\in(0,1]\) with \(\mathsf P(\mathsf B(x,\delta))\ge c(x)\,\delta^{\mathsf h}\) for \(0<\delta\le1\). Then \(x\) belongs to the support. If \(a<b\) have the exponents \(\mathsf h_1,\mathsf h_2\), then (0.7) holds with \(\gamma=\frac12(\mathsf h_1+\mathsf h_2)\) and \(c_0=(c(a)c(b))^{1/2}\min\{1,\Delta^\gamma\}\); for \(1<\delta\le\Delta\) use \(p_\delta\ge p_1\). An atom has the exponent 0. We show that \(\mathsf P\)-almost every \(x\) has the exponent 1. This proves the lemma: as \(\mathsf P\) is not concentrated in one point, there are two different points with the exponent 1, and if there is an atom, there is a point with the exponent 1 that is different from it.

Let \(R\in\mathbb N\), \(c\in(0,1)\), and let \(\mathcal B_c\) be the set of the \(x\in[-R,R)\) for which there is \(j\in\mathbb N_0\) with \(\mathsf P(\mathsf B(x,2^{-j}))<c\,2^{-j}\). The dyadic interval \(Q=[m2^{-j},(m+1)2^{-j})\) that contains \(x\) is contained in \(\mathsf B(x,2^{-j})\), so \(\mathsf P(Q)<c\,|Q|\). Hence \(\mathcal B_c\) is covered by dyadic intervals \(Q\subset[-R,R)\) with \(|Q|\le1\) and \(\mathsf P(Q)<c\,|Q|\). Two dyadic intervals are disjoint, or one contains the other. So the maximal ones among these intervals are disjoint and also cover \(\mathcal B_c\), and \(\mathsf P(\mathcal B_c)\le c\sum|Q|\le2Rc\). For \(c\to0\) it follows that for \(\mathsf P\)-almost every \(x\in[-R,R)\) there is \(c>0\) with \(\mathsf P(\mathsf B(x,2^{-j}))\ge c\,2^{-j}\) for all \(j\in\mathbb N_0\). For \(0<\delta\le1\) choose \(j\) with \(2^{-j}\le\delta<2^{1-j}\); then \(\mathsf P(\mathsf B(x,\delta))\ge\frac c2\,\delta\). \(\square\)

In Corollaries 1 and 2 we use Theorem 1(a) with \(q=2\), \(d_0=0\). By (0.3) \(|\varepsilon|+s\le\eta\Delta\), so \(Y\le5000\,p\,n\,\eta\). It is enough to consider \(t\ge0\), because \(\bar u(-t)\) is also a solution. Since \(\mathcal D=\nu^{1/2}X_2\), for all \(n\) with \(5000\,p\,n\,\eta\le\frac12\)

\[ \mathcal D(t)\le\tfrac32\,\mathcal D(0)+\nu^{1/2}\bigl(C_V+2A_n+2v_nt\bigr),\qquad v_n\le\frac{7\,\Delta}{\theta_n}(5000\,p\,n\,\eta)^{n+1} . \tag{4.1}\]

The number \(n\) can be chosen freely, also as a function of \(t\), because \(C_V\) does not depend on \(n\). In the following \(C_1,C_3\ge1\) depend only on \(\gamma,c_0\), and \(C_2\ge1\) only on \(p,\gamma,c_0\). By (0.7) with \(\delta=\frac\Delta{4n}\), \(\pi_n\ge\bigl[c_0(4n)^{-\gamma}\bigr]^{2n}\). Hence \(\log\frac1{\theta_n}\le2\gamma\,n\log n+C n\), and by (0.2) and (4.1)

\[ \log(2A_n)\le C_1n\,(1+\gamma\log n),\qquad\log\frac{2v_n}\Delta\le(n+1)\Bigl[(1+2\gamma)\log n+C_2-\log\frac1\eta\Bigr]\qquad(n\ge1), \tag{4.2}\]

if \(5000\,p\,n\,\eta\le\frac12\). We choose \(C_2\ge\log(10^4p)\); then this condition is satisfied as soon as \(\log n+C_2\le\log\frac1\eta\).

**Corollary 1.** *First inequality.* Let \(\beta=e^{-(C_2+1)}\) and \(n=\lfloor(\beta/\eta)^\alpha\rfloor\), which is \(\ge1\) if \(\eta\le\beta\). Then \((1+2\gamma)\log n\le\log\frac\beta\eta=\log\frac1\eta-C_2-1\). So (4.2) gives \(2v_n\le\Delta\,e^{-(n+1)}\le\Delta\exp(-(\beta/\eta)^\alpha)\). Moreover \(\log n\le\alpha\log\frac1\eta\), so \(2A_n\le\exp\bigl(C\eta^{-\alpha}\ell(\eta)\bigr)\), if \(\eta\le\frac1e\).

*Second inequality.* Take \(n=N\) and \(C_N=\exp(C_1N(1+\gamma\log N))\). By (4.2) \(2v_N/\Delta\le(e^{C_2}N^{1+2\gamma}\eta)^{N+1}\le\eta^N\), if \(\eta\) is small enough. \(\square\)

**Corollary 2.** Let \(\tau=\Delta t\) and \(\mathcal L=\log\frac1\eta\). "For small \(\eta\)" means: for \(0<\eta\le\eta_*\) with \(\eta_*\) as in the corollary.

*The case \(\gamma>0\).* From the bound for \(\frac1{\theta_n}\) above we also have

\[ \log(3A_n)\le n\,(2\gamma\log n+C_3)\qquad(n\ge1). \tag{4.3}\]

Let \(c<c'<\frac\kappa{2\gamma+\kappa}\), \(\tau_0=\exp(\eta^{-c'})\) and \(\mathcal L'=(1-c')\mathcal L-\log(5000p)\). First let \(\tau\le\tau_0\), and let \(n\) be the smallest natural number with \(\log\tau\le n\mathcal L'\). For small \(\eta\) we have \(n\le1+\eta^{-c'}/\mathcal L'\le\eta^{-c'}\), so \(5000\,p\,n\,\eta\le e^{-\mathcal L'}\le\frac12\), and by (4.1) \(2v_nt\le\frac{14}{\theta_n}e^{-(n+1)\mathcal L'}\tau\le\frac{14}{\theta_n}\le A_n\). So \(2A_n+2v_nt\le3A_n\). If \(n=1\), this is at most a constant \(C\) that depends only on \(\gamma,c_0\). If \(n\ge2\), then \((n-1)\mathcal L'<\log\tau\) and \(\log n\le c'\mathcal L\), so by (4.3)

\[ \log(3A_n)\le\frac n{n-1}\cdot\frac{2\gamma c'\mathcal L+C_3}{\mathcal L'}\,\log\tau . \]

For \(\eta\to0\) the second fraction tends to \(\frac{2\gamma c'}{1-c'}<\kappa\). So there is a number \(n_1\), which depends only on \(\gamma,\kappa,c'\), such that \(\log(3A_n)\le\kappa\log\tau\) if \(n\ge n_1\) and \(\eta\) is small. If \(2\le n<n_1\), then \(\log(3A_n)\) is bounded by (4.3), and \(\kappa\log\tau>\kappa\mathcal L'\) is larger than this bound for small \(\eta\). Together \(2A_n+2v_nt\le C+\tau^\kappa\) for all \(\tau\le\tau_0\).

Now let \(\tau>\tau_0\). We take the number \(n\) that belongs to \(\tau_0\). Then \(2A_n\le C+\tau_0^\kappa\le C+\tau^\kappa\), and \(2v_nt\le A_n\frac\tau{\tau_0}\le(C+\tau_0^\kappa)\frac\tau{\tau_0}\le2\exp\bigl(-(1-\kappa)\eta^{-c'}\bigr)\tau\le\exp(-\eta^{-c})\,\tau\) for small \(\eta\).

*The case \(\gamma=0\).* Let \(M=C_1/\kappa\), \(\beta'=e^{-C_2-M}\), \(c_\kappa=\beta'M\) and \(\tau_0=\exp(c_\kappa/\eta)\). First let \(\tau\le\tau_0\). If \(\log\tau\ge M\), take \(n=\lfloor\frac1M\log\tau\rfloor\ge1\). Then \(n\le\beta'/\eta\), hence \(\log n+C_2-\mathcal L\le-M\), and \(2v_nt\le\tau e^{-M(n+1)}\le1\) by (4.2). And \(\log(2A_n)\le C_1n\le\kappa\log\tau\). If \(\log\tau<M\), take \(n=1\): \(2A_1+2v_1t\le e^{C_1}+e^Me^{2(C_2-\mathcal L)}\le e^{C_1}+1\) for small \(\eta\). So \(2A_n+2v_nt\le\tau^\kappa+C\) with \(C=e^{C_1}+1\). If \(\tau>\tau_0\), take the number \(n\) that belongs to \(\tau_0\). Then \(2A_n\le\tau_0^\kappa\le\tau^\kappa\) and \(2v_nt\le\frac\tau{\tau_0}=\exp(-c_\kappa/\eta)\,\tau\). \(\square\)

**An elementary bound.** *For all solutions with \(X_2(0)<\infty\) and all \(\varepsilon,\lambda,t,V\)*

\[ X_2(t)\le X_2(0)+2|\varepsilon||t| . \tag{4.4}\]

Indeed, let \(t\ge0\), \(w(x)=\min\{|x|,Z\}\), \(Z\in\mathbb N\), and \(f(t)=\bigl(\sum_xw(x)^2|u_x(t)|^2\bigr)^{1/2}\). By the formula for \(\frac d{dt}|u_x|^2\) in Section 1.1, \(\frac d{dt}f^2=2\varepsilon\sum_x\bigl(w(x)^2-w(x+1)^2\bigr)\mathrm{Im}(\bar u_xu_{x+1})\), and \(|w(x)^2-w(x+1)^2|\le w(x)+w(x+1)\). With the inequality of Cauchy and Schwarz \(\frac d{dt}f^2\le4|\varepsilon|\nu^{1/2}f\), so \(f(t)\le f(0)+2|\varepsilon|\nu^{1/2}t\). Let \(Z\to\infty\).

**Corollary 3.** Let \(V\) be such that \(C_V<\infty\). The set \(\{u(t'):0\le t'\le t\}\) is compact in \(\ell^2(\mathbb Z)\), so \(\sup_{t'\le t}|u_x(t')|\to0\) for \(|x|\to\infty\), and \(\varrho_\sigma(t)<\infty\). Put \(d_0=\varrho_\sigma(t)+1\). If \(I\) is an interval of \(2n+2\) sites with \(I\cap(-d_0,d_0)=\emptyset\), then \(|x|>\varrho_\sigma(t)\) for \(x\in I\), so \(|\lambda|\bigl(\sum_{x\in I}|u_x(t')|^2\bigr)^p\le|\lambda|\bigl((2n+2)\max_{x\in I}|u_x(t')|^2\bigr)^p\le\sigma\) for \(t'\in[0,t]\). So \(s\le\sigma\) in (0.3), and (0.8) follows from (0.5). Here it is important that \(C_V\) does not depend on \(d_0\), because \(d_0\) depends on \(u\) and \(t\).

(a) There are \(\kappa>0\) and \(t_k'\to\infty\) with \(X_2(t_k')\ge(2v_{n,\sigma}+\kappa)\,t_k'\). By (0.8) with \(q=2\), \(\varrho_\sigma(t_k')\ge\frac\kappa2t_k'\) for large \(k\). By definition there are \(t_k\in[0,t_k']\) and \(x_k\) with \(|x_k|=\varrho_\sigma(t_k')\ge\frac\kappa2t_k\) and \(|\lambda|\bigl((2n+2)|u_{x_k}(t_k)|^2\bigr)^p>\sigma\). Since \(|x_k|\to\infty\) and \(\varrho_\sigma\) is bounded on bounded time intervals, \(t_k\to\infty\).

(b) Let \(n\) with \(5000\,p\,n|\varepsilon|<\frac12\Delta\) be given, and let \(\sigma>0\) be so small that (0.8) can be used. By hypothesis there are \(d_1,t_1\) such that \(|\lambda|\bigl((2n+2)|u_x(t')|^2\bigr)^p\le\sigma\) for \(|x|\ge d_1\), \(t'\ge t_1\). So \(\varrho_\sigma(t)\le\max\{d_1,\varrho_\sigma(t_1)\}\) for all \(t\), and (0.8) gives \(\limsup_{t\to\infty}X_2(t)/t\le2v_{n,\sigma}\). Let \(\sigma\to0\). The last assertion follows from the proof of Corollary 1 with \(|\varepsilon|/\Delta\) in place of \(\eta\): the \(n\) chosen there satisfies \(5000\,p\,n|\varepsilon|<\frac12\Delta\), and the bound for \(2v_n\) in (4.2) is a bound for \(\frac{14\Delta}{\theta_n}(5000\,p\,n|\varepsilon|/\Delta)^{n+1}\). \(\square\)

## 5. Scope, credits

**5.1 What this does and does not settle.** Bourgain [B06, problem (c)] asks what can be said about the growth of \(\mathcal D(t)\) in the nonlinear random model. For dimension one, *small* hopping and *small* \(|\lambda|\nu^p\), compared with the size \(\Delta\) of the disorder, and for every nonconstant distribution, Theorem 1 gives a bound for all times: at most linear growth, with a speed below every power of the small parameter \(\eta\), in fact below \(\Delta\exp(-c\,\eta^{-\alpha})\) with \(\alpha\ge\frac13\). Not settled are:

- whether \(\mathcal D(t)\) is bounded, or \(o(t)\), or smaller than every power of \(t\) for \(t\to\infty\) at fixed \(\eta\). (Corollary 2 gives \(|t|^\kappa\) only for finite, although very long, times. The proof uses barriers of a fixed length for all \(t\); the longest length that is useful in this proof is of the order \(\eta^{-\alpha}\), because the combinatorial factors of the perturbation series grow like \(n^n\), and because longer barriers become too rare: \(1/\theta_n\) can grow like \(n^{2\gamma n}\).)
- the behaviour for fixed hopping: if only \(\lambda\) tends to 0, then the speed in Theorem 1 does not tend to 0. For bounded densities this case is treated in [M] and [O], for every nonconstant distribution now in `RESULT-EVERY-LAW.md`;
- lower bounds for the maximum \(M(t)=\max_x|u_x(t)|^2\). The barriers are too rare for this: a wave packet with a maximum \(\mu\) can be so narrow that it meets no barrier with \(\theta_n\le\mu\) (a lower bound by another method is in `RESULT-EVERY-LAW.md`);
- dimension \(D\ge2\). There a wave packet can go around a rare region.

The constants (5000, 2000, …) were not optimised, and nothing is claimed for the parameters of numerical experiments.

*Two remarks.* (i) The coefficients may depend on the site: the proof does not change if \(\varepsilon u_{x+1}+\varepsilon u_{x-1}\) and \(\lambda\) are replaced by \(\varepsilon_xu_{x+1}+\bar\varepsilon_{x-1}u_{x-1}\) and \(\lambda_x\) with \(\varepsilon_x\in\mathbb C\), \(\lambda_x\in\mathbb R\), \(|\varepsilon_x|\le|\varepsilon|\), \(|\lambda_x|\le|\lambda|\). (ii) Let the support be unbounded, and fix countably many pairs \((a_j,b_j)\) of points of the support with \(b_j-a_j\to\infty\). For almost every \(V\) Theorem 1 holds for all these pairs, with a number \(C_V\) for each pair. For given \(n,p,\varepsilon,\lambda,u\) one can choose \(j\) such that \(Y\le\frac12\). So Theorem 1 can then be used for every hopping and every datum; but the speed is small only if \(\pi_n\) is not too small. For \(n=1\) it is \(v_1=28\,(5000p(|\varepsilon|+s))^2/(\Delta\,\pi_1)\), and this can be made arbitrarily small if \(\Delta\,\pi_1\) is unbounded for \(b\to\infty\) and fixed \(a\) (heavy tails; see [M, Section 6] for a better result of this kind).

**5.2 What was known.** *For all times* I found no other bound for general data and this equation that is better than a linear one with a speed of the order of the hopping, except those of [M] and [O] (see the discussion in [M, 7.3]). In another model, an anharmonic chain in equilibrium and in mean square, De Roeck, Huveneers and Prośniak [DHP, Theorem 2] show that the energy that passes through one bond up to the time \(t\) is at most a random constant times \(1+\lambda^nt\), for every \(n\); this bound has the same form. Bourgain and Wang proved \(\mathcal D(t)<t^\kappa\) for \(t\to\infty\) if the coefficient of the nonlinear term at the site \(x\) is at most \(\varepsilon|x|^{-\tau}\), \(\tau>0\), and the hopping \(\varepsilon\) is small, depending on \(\tau\) and \(\kappa\) [B06, Theorem 3.1]. A preprint that claimed such a bound without decay was withdrawn by its authors in 2023 (arXiv:2008.10171).

*For finite times*, small hopping, \(p=1\) and \(V_x\) uniform on \([0,1]\), let \(\epsilon\) be the sum of the hopping and of the coefficient of the nonlinear term. The norm outside a ball \(|x|\le j_0\) was controlled, for each datum in \(\ell^2\), by Wang and Zhang up to the time \((\delta/C)\epsilon^{-A}\), with a probability that is close to 1 if \(j_0\) is large [WZ, Theorem 1.1], and by Cong, Shi and Zhang up to \(\delta\exp\bigl(|\ln\epsilon|^2/(200\ln|\ln\epsilon|)\bigr)\), with a shell of the width \(\bigl(\ln\epsilon/(200\ln|\ln\epsilon|)\bigr)^2\) and with probability at least \(1-\epsilon^{\alpha/2}\), where \(\alpha<\frac1{100}\) is fixed [CSZ, Theorem 1.2]. Here \(\delta\) is a bound for \(\sum_{|x|>j_0}|u_x(0)|^2\). The second moment was controlled, for \(V\) outside a set of small probability, by Cong, Shi and Wu, in every dimension, up to \(\epsilon^{-A}\), if a weighted norm of the datum, of an order that depends on \(A\), is at most \(\epsilon\) [CSW, Theorem 1.1], and by Mi, Sun, Wang and Zhao up to \(\exp\bigl(|\ln\epsilon|^2/(6000\ln|\ln\epsilon|)\bigr)\) [MSWZ, Theorem 1.1]. In the last result the norm \(\bigl(\sum(1+x^2)|u_x|^2\bigr)^{1/2}\) stays below 11 times its initial value, with a probability close to 1 and at the same time for all data for which it is at most 1.

*Comparison.* Within their ranges of times [CSZ] and [MSWZ] are better than Theorem 1 and Corollary 2, which contain an additive constant. For \(\Delta|t|\le\exp\bigl(c|\ln\eta|^2/\ln|\ln\eta|\bigr)\) and the best \(n\), which is \((1+o(1))\,c|\ln\eta|/\ln|\ln\eta|\), this constant is \(A_n=\eta^{-2\gamma c-o(1)}\); for the uniform distribution this is \(\eta^{-1/100-o(1)}\) for the times of [CSZ] and \(\eta^{-1/3000-o(1)}\) for those of [MSWZ]. On the other hand, Corollary 2 holds for much longer times (with a small power of \(t\) up to \(\exp(\eta^{-c})\), and with a very small speed for all times), for almost every \(V\), for all nonconstant distributions, and the datum enters the condition of smallness only through \(|\lambda|\nu^p/\Delta\). These authors use barriers, too, but at *typical* places: the terms that transport norm are removed there by symplectic transformations, and the small denominators \(\sum_xk_xV_x\) have to be estimated.

**5.3 Credits.** *One large frequency.* That a quantity with equally spaced energies, which are large compared with the other terms, is conserved for exponentially long times, is a classical fact. For classical oscillators with equal frequencies it was proved by Benettin, Galgani and Giorgilli [BGG]; there, too, the reason is that there are no small denominators. A proof for quantum lattice systems, with estimates that are uniform in the volume and for quasi-exponentially long times, was given by Abanin, De Roeck, Ho and Huveneers [ADHH, Theorems 3.1 and 3.2]. Here the energy differences are only approximately equal, which limits the order to \(n\). The recursion (1.6) is the Lie transform in the form of Giorgilli, as it is described (without proof) in [GS]; [BGG, Section 6] contains an algorithm of the same kind with complete estimates. For systems with infinitely many degrees of freedom and finitely many different frequencies see also Bambusi and Giorgilli [BaG]. All that is needed is proved in Section 1.3. The norm in Section 1.2 and the estimates in (c) are standard in spirit.

*The form of Lemma 1.* That the current through one bond is the time derivative of a local function plus a small remainder, and that this bounds the transport, is the scheme of Huveneers [Huv]. It was used for a version of the discrete nonlinear Schrödinger chain in equilibrium by De Roeck and Huveneers [DH, Theorem 1] and for wave packets in disordered chains by De Roeck, Giacomin, Hannani and Huveneers [DGHH]; see [M, 7.4]. Lemma 1 is a statement of this type.

*Rare regions.* That rare regions can block the transport in one dimension is well known in physics ("Griffiths regions", "weak links", "breaks"). For equation (0.1) itself, with \(p=1\), a uniform distribution, small hopping and small nonlinear term, Basko [Bas, Sections 4.3, 4.4 and 9] describes, without a mathematical proof, how rare stretches of the disorder ("breaks"), which are rarely visited by chaotic spots, control the transport at positive density, because in one dimension they cannot be bypassed. For a wave packet his equations give the size \(\exp([C\ln t]^{1/3})\); he adds that strictly speaking they are no longer valid when the packet spreads, and that only the form of this law should persist [Bas, end of Section 3 and Appendix B]. The barriers used here have a simple explicit form, a step in the potential, and this makes a proof possible. A theorem for classical chains is due to De Roeck, Huveneers and Olla [DHO, Theorem 1]: if the anharmonic terms are present only at sufficiently sparse random sites, the long stretches without such terms make the transport of energy in equilibrium slower than diffusive. For generic anharmonic chains at positive temperature they explain, with a reference to Basko, that a rare region is not insulating for ever [DHO, Section 1.2]. There is no contradiction to Theorem 1: here \(|\varepsilon|\) and \(|\lambda|\) times the \(p\)-th power of the norm of \(u\) in the stretch are assumed to be small compared with \(\Delta\). For quantum spin chains with independent uniform fields and general local terms of a small strength \(\gamma\) De Roeck, Giacomin, Huveneers and Prośniak [DGHP, Theorem 2] prove that the long-time average of the heat current through a chain of length \(L\) between two heat baths is at most \(CL^{-c\log(1/\gamma)}\) with some \(C,c>0\), with a probability that tends to 1 for \(L\to\infty\). They, too, use rare regions: segments of a length of the order \(\log L\) that are free of resonances [DGHP, Sections 1.3 and 3]. For spin chains with random bonds Baldwin, Ehrenberg, Guo and Gorshkov [BEGG] study how weak links slow down the growth of operators, and Baldwin [Bal] treats random fields with heavy tails; [M, Section 6] contains a result of this kind for (0.1), if \(\mathbb E|V_0|=\infty\).

*The distance* that counts barriers is taken from [M]; the idea to measure distances by the number of good cuts is due to another AI agent of this project. The present form of Corollary 2, one statement for all times with an explicit exponent \(c\), and the bound for \(\mathbb E\,C_V\) were proposed by a referee of this note (another agent of this project). *New, as far as I could find:* Theorem 1 and its corollaries, that is, the use of rare stretches with a step in the potential as barriers for (0.1), with bounds for all times and for every nonconstant distribution.

**References.** All were read at the places cited, except [BaG], of which only the abstract was read, and [WZ], [DGHP] and [DHP], which were read by the auditor.

- [ADHH] D. Abanin, W. De Roeck, W. W. Ho, F. Huveneers, *A rigorous theory of many-body prethermalization for periodically driven and closed quantum systems*, arXiv:1509.05386v3 (9 July 2017); Comm. Math. Phys. 354 (2017) 809–827. Section 3.
- [B06] J. Bourgain, *Nonlinear Schrödinger equation with a random potential*, Illinois J. Math. 50 (2006) 183–188, doi:10.1215/ijm/1258059474. (1.1)–(1.3), problem (c), Theorem 3.1.
- [BaG] D. Bambusi, A. Giorgilli, *Exponential stability of states close to resonance in infinite-dimensional Hamiltonian systems*, J. Stat. Phys. 71 (1993) 569–606.
- [Bal] C. L. Baldwin, *Sub-ballistic operator growth in spin chains with heavy-tailed random fields*, arXiv:2409.17242v2 (28 July 2025); Phys. Rev. B 111 (2025) 184204.
- [Bas] D. M. Basko, *Weak chaos in the disordered nonlinear Schrödinger chain: destruction of Anderson localization by Arnold diffusion*, arXiv:1005.5033v3 (22 September 2011); Ann. Phys. 326 (2011) 1577–1655. Sections 3, 4.3, 4.4, 9, Appendix B.
- [BEGG] C. L. Baldwin, A. Ehrenberg, A. Y. Guo, A. V. Gorshkov, *Disordered Lieb–Robinson bounds in one dimension*, arXiv:2208.05509v1 (10 August 2022); PRX Quantum 4 (2023) 020349. Abstract and introduction.
- [BGG] G. Benettin, L. Galgani, A. Giorgilli, *Realization of holonomic constraints and freezing of high frequency degrees of freedom in the light of classical perturbation theory. Part II*, Comm. Math. Phys. 121 (1989) 557–601. Sections 1, 2, 6 and 11.
- [CSW] H. Cong, Y. Shi, X. Wu, *Long-time Anderson localization for the nonlinear random Schrödinger equation on \(\mathbb Z^d\)*, J. Stat. Phys. 191 (2024) 116, doi:10.1007/s10955-024-03333-5. Theorem 1.1.
- [CSZ] H. Cong, Y. Shi, Z. Zhang, *Long-time Anderson localization for the nonlinear Schrödinger equation revisited*, arXiv:2006.04332v2 (19 November 2020); J. Stat. Phys. 182 (2021) 10. Section 1, Theorem 1.2.
- [DGHH] W. De Roeck, L. Giacomin, A. Hannani, F. Huveneers, *Sub-power law decay of the wave packet maximum in disordered anharmonic chains*, arXiv:2502.02344v1 (4 February 2025); Nonlinearity 39 (2026) 045002. Sections 1 and 4.2.
- [DGHP] W. De Roeck, L. Giacomin, F. Huveneers, O. Prośniak, *Absence of normal heat conduction in strongly disordered interacting quantum chains*, arXiv:2408.04338v2 (18 July 2025). Sections 1.3 and 3, Theorem 2.
- [DH] W. De Roeck, F. Huveneers, *Asymptotic localization of energy in non-disordered oscillator chains*, arXiv:1305.5127v2 (20 November 2014); Comm. Pure Appl. Math. 68 (2015) 1532–1568. Theorem 1.
- [DHO] W. De Roeck, F. Huveneers, S. Olla, *Subdiffusion in one-dimensional Hamiltonian chains with sparse interactions*, arXiv:1909.07322v2; J. Stat. Phys. 180 (2020) 678–698. Section 1, Theorem 1.
- [DHP] W. De Roeck, F. Huveneers, O. A. Prośniak, *Long persistence of localization in a disordered anharmonic chain beyond the atomic limit*, arXiv:2308.11243v2 (2 January 2025). Theorem 2.
- [G] *The maximum does not decay like a power of time for the random discrete nonlinear Schrödinger equation: every dimension in the localized regime, and a better exponent in dimension one*, 30 December 2026 (companion note, file RESULT-GENERAL.md).
- [GS] A. Giorgilli, M. Sansottera, *Methods of algebraic manipulation in perturbation theory*, arXiv:1303.7398v1 (29 March 2013). Section 2.1.
- [Huv] F. Huveneers, *Drastic fall-off of the thermal conductivity for disordered lattices in the limit of weak anharmonic interactions*, arXiv:1203.3587v5 (16 April 2014); Nonlinearity 26 (2013) 837–854. Section 4.1.
- [M] *The random discrete nonlinear Schrödinger equation with small nonlinearity: moments grow at most with a very small speed, for all times*, 30 December 2026 (companion note, file RESULT-SECOND-MOMENT.md).
- [MSWZ] L. Mi, Y. Sun, P. Wang, J. Zhao, *Super power-law long time dynamical localization for nonlinear disordered Schrödinger equation*, arXiv:2612.26818v1 (16 December 2026). Section 1, Theorem 1.1.
- [O] *Small denominators for the one-dimensional Anderson model close to the counting bound, and the random discrete nonlinear Schrödinger equation in dimension one*, 30 December 2026 (companion note, file RESULT-ONE-DIMENSION.md).
- [WZ] W.-M. Wang, Z. Zhang, *Long time Anderson localization for the nonlinear random Schrödinger equation*, arXiv:0805.3520v1 (22 May 2008); J. Stat. Phys. 134 (2009) 953–968. Theorem 1.1.
