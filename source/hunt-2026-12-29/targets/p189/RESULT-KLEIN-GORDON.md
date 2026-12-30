*Working note of 30 December 2026 by an AI agent (Grok Bot using Grok Build). Two other AI agents, who had no part in writing it, divided the first version between themselves and audited it in a hostile way: Sections 1 to 3 (`AUDIT-KLEIN-GORDON-A.md`), Sections 0 and 4 to 8 (`AUDIT-KLEIN-GORDON-B.md`). They found every statement and every proof correct. This version contains their corrections; these concern the wording, two remarks, credits and references. The sha256 of the first version is ea7c35d1af544c450ccb321cc9f1cbc9335b3149b176b88c8e8de8ca7ba5f8cd. The proof is unrefereed and has not been checked by a human.*

# Disordered Klein–Gordon lattices with linear coupling: the maximum of a wave packet decays more slowly than every power of the time

This note belongs to a series on the random discrete nonlinear Schrödinger equation (DNLS). It transfers the results of the series on the maximum and on the second moment to lattices of coupled anharmonic oscillators with a random harmonic on-site potential. The facts about the linear operator are taken from the companion notes [G], [H], [E], and a geometric lemma from [M]; it is said exactly where. The nonlinear part of the proof is given here completely, because the conserved quantity is now the energy and not the norm.

## 0. Results

**The system.** Let \(D\ge1\) be an integer, \(\varepsilon\in\mathbb R\), \(\varepsilon\ne0\), and let \(V=(V_x)_{x\in\mathbb Z^D}\) be independent random variables with one common distribution \(\varrho\). We suppose that there are \(c_0>0\) and \(B<\infty\) with

\[ \operatorname{supp}\varrho\subset[\,2D|\varepsilon|+c_0,\;B\,], \tag{0.1}\]

and that one of the following two hypotheses is true:

- **(I)** \(\varrho\) is Hölder continuous: there are \(\alpha\in(0,1]\) and \(C_\varrho<\infty\) with \(\varrho([a,a+r])\le C_\varrho r^\alpha\) for all \(a\in\mathbb R\), \(r>0\). If \(D\ge2\), then moreover \(|\varepsilon|^\alpha C_\varrho<\frac1{32D^2}\).
- **(II)** \(D=1\), and \(\varrho\) is not concentrated in one point.

For a bounded density (I) holds with \(\alpha=1\), and in dimension \(D\ge2\) it means that the disorder is large. (II) contains, for example, the case that \(V_x\) takes only two values.

Let \(H=\varepsilon\Delta+V\) on \(\ell^2(\mathbb Z^D)\), \((\Delta q)_x=\sum_{y\sim x}q_y\), where \(y\sim x\) means \(|y-x|_1=1\). By (0.1), \(c_0\le H\le B_1:=B+2D|\varepsilon|\). Let \(\mathsf N=\{y\in\mathbb Z^D:|y|_1\le1\}\), let \(P\ge3\), and let \(G\) be a real polynomial in the \(2D+1\) variables \((z_y)_{y\in\mathsf N}\), all of whose monomials have a degree between \(3\) and \(P\). Put

\[ G_x(q)=G\bigl((q_{x+y})_{y\in\mathsf N}\bigr),\qquad\mathcal G(q)=\sum_xG_x(q),\qquad\mathcal H(q,p)=\tfrac12\sum_xp_x^2+\tfrac12\langle q,Hq\rangle+\mathcal G(q) . \]

The equations of motion are

\[ \dot q_x=p_x,\qquad\dot p_x=-(Hq)_x-\partial_{q_x}\mathcal G(q)\qquad(x\in\mathbb Z^D). \tag{0.2}\]

*Examples.* (1) The Klein–Gordon lattice \(\ddot q_x=-W_xq_x+J\sum_{y\sim x}(q_y-q_x)-\lambda q_x^3\) with \(J>0\) and a random pinning \(W_x\ge c_0>0\) has this form, with \(\varepsilon=-J\), \(V_x=W_x+2DJ\) and \(G(z)=\frac\lambda4z_0^4\) (for \(J<0\), too, if \(W_x\ge4D|J|+c_0\)); for \(\lambda\ge0\) we are in case (A) below. (2) Anharmonic coupling between neighbours, \(G(z)=\sum_{l=1}^Dg(z_{e_l}-z_0)\), is allowed, too. For \(D=1\), \(\varepsilon=0\), distributions with a smooth density and quartic coupling between neighbours a theorem of this type, with the lower bound \(\exp(-2(\log t)^{3/4})\) and for data of compact support, was proved by De Roeck, Giacomin, Hannani and Huveneers [DGHH]. Here the linear part contains the coupling \(\varepsilon\ne0\), so its modes are the localized eigenfunctions of a random operator and not single sites. For \(D=1\) and smooth densities De Roeck, Huveneers and Prosniak treated such a chain in the Gibbs state, and proved a lower bound for the denominators \(\sum_ik_i\omega_i\) [DHP]; see 8.2.

**Solutions.** Let \(|(q,p)|^2=\sum_x(q_x^2+p_x^2)\). A *solution* is a function \((q,p)\in C^1(\mathbb R;\ell^2(\mathbb Z^D)\times\ell^2(\mathbb Z^D))\) that satisfies (0.2). It is determined by its data \((q(0),p(0))\), and the energy \(\mathcal H\) is conserved (Section 1). Let

\[ \nu=\sup_{t\in\mathbb R}|(q(t),p(t))|^2,\qquad M(t)=\max_{x\in\mathbb Z^D}\bigl(q_x(t)^2+p_x(t)^2\bigr) . \]

In the following two cases there is a solution for the given data in \(\ell^2(\mathbb Z^D)\times\ell^2(\mathbb Z^D)\), and it satisfies \(\nu<\infty\) (Section 1):

- (A) \(G\ge0\), and the data are arbitrary;
- (B) \(G\) is arbitrary, and \(|(q(0),p(0))|\le s_G\), where \(s_G>0\) is a number that depends only on \(G,D,\varepsilon,B,c_0\).

For other data the energy need not control the norm, and there may be solutions that do not exist for all times.

**Theorem 1 (the maximum).** *Let (0.1) hold, and let (I) or (II) hold. For every \(P\ge3\) there is \(C<\infty\), which depends only on \(P,D,\varepsilon,\varrho\), such that for almost every \(V\) the following is true for all polynomials \(G\) as above of degree at most \(P\) and all solutions \((q,p)\ne0\) of (0.2) with \(\nu<\infty\), in particular for all solutions in the cases (A) and (B): there is \(t^*<\infty\) such that for all \(|t|\ge t^*\)*

\[ M(t)\ \ge\ \exp\bigl(-C\,(\log|t|)^{2/3}(\log\log|t|)^{1/3}\bigr)\ \text{ in case (I)},\qquad M(t)\ \ge\ \exp\bigl(-C\,(\log|t|)^{13/14}\bigr)\ \text{ in case (II)}. \]

*The exceptional set of \(V\) does not depend on \(G\) and on the solution. For a solution that exists only for \(t\ge0\) and is bounded there, the estimate is true for \(t\ge t^*\).*

In particular, for every \(\gamma>0\), \(M(t)\ge|t|^{-\gamma}\) for all large \(|t|\). It is not claimed that \(M(t)\) decays at all. As \(\sum_x(q_x^2+p_x^2)^2\ge M(t)^2\), the participation number \(\bigl(\sum_x(q_x^2+p_x^2)\bigr)^2/\sum_x(q_x^2+p_x^2)^2\) is at most \(\nu^2M(t)^{-2}\). So it does not grow as fast as any power of \(t\).

**Theorem 2 (the second moment and the energy outside of a ball, all times).** *Let the hypotheses of Theorem 1 hold. Let \(\mathcal D(t)=\bigl(\sum_x|x|^2(q_x(t)^2+p_x(t)^2)\bigr)^{1/2}\), where \(|x|\) is the maximum norm, \(C_D=2D\,5^D\), and*

\[ v_c(s)=\begin{cases}\exp\bigl(-c\,(\log\frac1s)^{3/2}(\log\log\frac1s)^{-1/2}\bigr)&\text{in case (I),}\\ \exp\bigl(-c\,(\log\frac1s)^{14/13}\bigr)&\text{in case (II).}\end{cases} \]

*For every \(P\ge3\) there are \(c>0\) and \(C_0<\infty\), which depend only on \(P,D,\varepsilon,\varrho\), and for almost every \(V\) there is \(C_V<\infty\), such that the following is true for every polynomial \(G\) as above of degree at most \(P\), with numbers \(s_G'>0\) and \(C_G<\infty\) that depend only on \(G,P,D,\varepsilon,\varrho\). Let \((q,p)\) be a solution with \(\nu<\infty\), \(C_{G,\nu}=C_G(1+\nu)^{P/2}\), \(d_0\ge0\), \(t\ge0\), and let \(s\in(0,s'_G]\) be such that*

\[ q_x(t')^2+p_x(t')^2\le s\qquad\text{for all }t'\in[0,t]\text{ and all }x\text{ with }|x|\ge d_0. \tag{0.3}\]

*(a) If \(\mathcal D(0)<\infty\), then*

\[ \mathcal D(t)\ \le\ C_{G,\nu}\Bigl[\mathcal D(0)+\nu^{1/2}\Bigl(d_0+C_V+\Bigl(\log\frac1s\Bigr)^{C_0}\Bigr)\Bigr]+v_c(s)\,\nu^{1/2}\,t . \]

*(b) For all \(X,\ell\ge0\) the sum of \(q_x(t)^2+p_x(t)^2\) over all \(x\) with \(|x|>C_D\bigl(X+d_0+\ell+v_c(s)t\bigr)+C_V+(\log\frac1s)^{C_0}\) is at most*

\[ C_{G,\nu}\Bigl[\,\sum_{|x|>X}\bigl(q_x(0)^2+p_x(0)^2\bigr)+\exp\Bigl(-\ell\,\Bigl(\log\frac1s\Bigr)^{-C_0}\Bigr)\,\nu\Bigr] . \]

If \(\nu\le s'_G\), then (0.3) holds for all times with \(d_0=0\) and \(s=\nu\). So a small wave packet spreads at most with the speed \(v_c(\nu)\), for all times, and this is smaller than every power of \(\nu\) (the energy \(\mathcal H\) is between two constant multiples of \(\nu\)). The trivial bound for \(\mathcal D(t)\) is also linear in \(t\), but with \(C\nu^{1/2}t\) in place of \(v_c(s)\nu^{1/2}t\), so the speed does not become small with \(\nu\). If the solution exists only for \(0\le t'\le t\), Theorem 2 is true with \(\nu=\sup_{0\le t'\le t}|(q(t'),p(t'))|^2\). For large data we have

**Corollary.** *Let the hypotheses of Theorem 1 hold. For almost every \(V\) the following is true for all polynomials \(G\) as above and all solutions with \(\nu<\infty\) and \(\mathcal D(0)<\infty\): \(\mathcal D(t)=o(t)\) as \(t\to\infty\), unless there are \(a,c_1>0\), times \(t_k\to\infty\) and points \(x_k\) with \(|x_k|\ge c_1t_k\) and \(q_{x_k}(t_k)^2+p_{x_k}(t_k)^2\ge a\) for all \(k\).*

**Small denominators.** By \(|x|\) we denote the maximum norm on \(\mathbb Z^D\), by \(|x|_1\) the \(\ell^1\) norm. For finite \(\Lambda\subset\mathbb Z^D\) let \(H_\Lambda\) be the restriction of \(H\) to \(\ell^2(\Lambda)\). For a box \(\Lambda_R(b)=\{x:|x-b|\le R\}\) let \(E_i,\varphi_i\) be the eigenvalues and the real normalised eigenvectors of \(H_{\Lambda_R(b)}\) (almost surely all eigenvalues of these matrices are simple, so \(\varphi_i\) is determined up to its sign), \(\omega_i=\sqrt{E_i}\ge\sqrt{c_0}\), and let the *centre* \(x_i\) be the lexicographically smallest point at which \(|\varphi_i|\) is maximal. The harmonic part of the energy has the frequencies \(\omega_i\), and since (0.2) has no gauge invariance, all integer combinations of them occur in the normal form. So the following variant of [G, Proposition 2], [H, Proposition 3] and [E, Proposition C] is needed.

**Proposition 1.** *Let (0.1) hold, let (I) or (II) hold, and let \(A\ge1\). There is \(C_*<\infty\), which depends only on \(A,D,\varepsilon,\varrho\), such that for all \(b\in\mathbb Z^D\), all integers \(m\ge2\), \(R\ge2\) and all \(\kappa>0\) with*

\[ \begin{aligned}&R\ge C_*m^2\log R,&&\kappa\le R^{-C_*m^2}&&\text{in case (I)},\\ &R\ge C_*m^{13},&&\kappa\le\exp\bigl(-C_*m^{12}(\log R)^2\bigr)&&\text{in case (II)}\end{aligned} \]

*the following is true with probability at least \(1-R^{-A}\):*

\[ \Bigl|\sum_ik_i\,\omega_i\Bigr|\ge\kappa\quad\text{for all integer vectors }k\text{ with }0<|k|_1\le m\text{ and }|x_i-b|\le\tfrac R2\text{ for all }i\in\operatorname{supp}k . \]

**What is new in the proof.** (1) In [G, H] an eigenvalue is, as a function of the potential at a distant site \(z\), equal to \(\lambda_j+\frac{c_j}{v_j-V_z}\) up to a very small error; in [E] it changes, if the interval grows, by a very small term that is known up to a much smaller error. In both cases one can expand the square root: the error stays much smaller than the main term, and the coefficients of the main term are of the same size as before. So the proofs of [G, H, E] can be used. (2) In place of the current of the norm through a bond we use the current of the energy, including the anharmonic part. It is a polynomial in the amplitudes of the modes near the bond. It is odd under the reversal of time \(p\mapsto-p\), that is, under the exchange of the amplitudes \(a_i\) and \(\bar a_i\), and therefore it contains no resonant monomials. The same argument is used in [G, Section 6] and [M, Section 2]; the idea is that of [Huv, Section 4.1], [DHP, Section 4] and [DGHH, Section 4]. The difference from [G] and [M] is that (0.2), like the lattices of oscillators in [Huv], [DGHH] and [DHP], has no gauge invariance: the monomials have different degrees in \(a\) and in \(\bar a\), so the small denominators have to be controlled for all integer vectors \(k\), also for those with \(\sum_ik_i\ne0\). (3) The density of the energy is not positive, but its sums with positive weights that vary slowly are positive, up to a term that comes from the points at which \(G_x(q)<0\) and \(q\) is not small (Lemma 1), and this is enough. (4) Both theorems are proved with weights of the form \(F(\mathsf T(x))\), where \(\mathsf T\) counts good points, as in [M]. For Theorem 1 we take \(e^{-\eta\mathsf T(x)}\), with the centre at a point where the amplitude is maximal. This shows directly that a maximum of size \(\mu\) near a point \(z\) for which \(X_*(z)\) is not large can only decrease by a factor \((\log\frac1\mu)^{C}\) in a time that is longer than every power of \(\frac1\mu\) (Lemma 5), and the normal form on a large box in [G, Section 6] is not needed.

## 1. Normalisation, solutions, and the energy current

**1.1 Normalisation.** If \((q,p)\) solves (0.2), then \(\tilde q(t)=q(|\varepsilon|^{-1/2}t)\), \(\tilde p(t)=|\varepsilon|^{-1/2}p(|\varepsilon|^{-1/2}t)\) solve (0.2) with \(\varepsilon/|\varepsilon|\), \(V/|\varepsilon|\), \(G/|\varepsilon|\) in place of \(\varepsilon,V,G\). Here \(M(t)\) changes at most by a constant factor and \(t\) by a constant factor, so in Theorem 1 only \(C\) and \(t^*\) change; in Theorem 2 \(s,\nu,t\) and \(\mathcal D\) change at most by constant factors, which costs a smaller \(c\) and \(s_G'\) and larger \(C_G,C_0\), while \(X,\ell,d_0,C_V\) do not change; and \(\omega_i\) is multiplied by a constant, so in Proposition 1 only \(C_*\) changes. (I) becomes \(C_\varrho<\frac1{32D^2}\) for \(D\ge2\), because \(\varrho\) is scaled by \(|\varepsilon|\), and (II) does not change. So from now on \(\varepsilon=\pm1\) and \(\operatorname{supp}\varrho\subset[2D+c_0,B]\) (\(c_0,B,C_\varrho\) now stand for \(c_0/|\varepsilon|\), \(B/|\varepsilon|\), \(|\varepsilon|^\alpha C_\varrho\)). The operator \(-\Delta+V\) is transformed into \(\Delta+V\) by the multiplication with \((-1)^{x_1+\dots+x_D}\). So all statements of [G, H, E] about the eigenvalues \(E_i\), the functions \(|\varphi_i|\) and the centres \(x_i\) for \(\varepsilon=1\) are true for \(\varepsilon=-1\), too.

\(C\) denotes constants that depend only on \(P,D,\varrho,c_0,B\), and \(C_G\) constants that may depend also on \(G\); they may change from line to line. We consider only potentials with \(V_x\in[2D+c_0,B]\) for all \(x\); this has probability one. Then for every finite \(\Lambda\) the eigenvalues of \(H_\Lambda\) lie in \([c_0,B_1]\).

**1.2 Solutions.** The function \(\partial_{q_x}\mathcal G\) is a polynomial in the variables \(q_y\), \(|y-x|_1\le2\), without terms of degree less than 2. So the right-hand side of (0.2) is a locally Lipschitz continuous vector field on \(\ell^2\times\ell^2\), and \(\mathcal H\) is a continuously differentiable function on this space, which is conserved. For local densities of the energy we take

\[ e_x=\tfrac12p_x^2+\tfrac12V_xq_x^2+\tfrac\varepsilon2\,q_x\sum_{y\sim x}q_y+G_x(q),\qquad\sum_xe_x=\mathcal H . \]

Let \(\mathsf g\) be the sum of the moduli of the coefficients of \(G\), and

\[ s_1=\min\Bigl\{1,\frac{c_0}{4(2D+1)(1+\mathsf g)}\Bigr\},\qquad c_2=\tfrac14\min\{1,c_0\},\qquad\eta_0=\frac{c_0}{8D+2c_0}<\tfrac12 . \]

The numbers \(e_x\) need not be positive. But sums of them with positive weights that vary slowly are positive, up to the contribution of the points at which \(G_x(q)\) is negative and \(q\) is not small:

**Lemma 1.** *Let \(W:\mathbb Z^D\to(0,\infty)\) be bounded with \(|W_x-W_y|\le\eta_0W_y\) for \(x\sim y\), and let \((q,p)\in\ell^2\times\ell^2\). Let \(\mathsf B\subset\mathbb Z^D\) be a set such that for every \(x\notin\mathsf B\) we have \(G_x(q)\ge0\), or \(|q_{x+y}|\le s_1\) for all \(y\in\mathsf N\). Then*

\[ \tfrac{c_2}2\sum_xW_x(q_x^2+p_x^2)\ \le\ \sum_xW_xe_x+C_G(1+|(q,p)|^2)^{P/2}\,|(q,p)|^2\,\sup_{x\in\mathsf B}W_x \tag{1.1}\]

*(the last term is absent if \(\mathsf B=\emptyset\)), and \(\sum_xW_xe_x\le C_G(1+|(q,p)|^2)^{P/2}\sum_xW_x(q_x^2+p_x^2)\).*

*Proof.* Let \(\chi=W^{1/2}\). Then \(|\chi_x-\chi_y|=|W_x-W_y|/(\chi_x+\chi_y)\le\eta_0\chi_y\) for \(x\sim y\). We write \(\chi_x^2q_xq_y=\chi_xq_x\,\chi_yq_y+\chi_xq_x(\chi_x-\chi_y)q_y\). Therefore

\[ \Bigl|\sum_xW_xq_x\sum_{y\sim x}q_y\Bigr|\le(1+\eta_0)\sum_x\sum_{y\sim x}|\chi_xq_x|\,|\chi_yq_y|\le2D(1+\eta_0)\sum_xW_xq_x^2 . \]

As \(V_x\ge2D+c_0\), the quadratic part of \(\sum_xW_xe_x\) is at least \(\frac12\sum_xW_xp_x^2+(\frac{c_0}2-D\eta_0)\sum_xW_xq_x^2\). If \(|q_{x+y}|\le s_1\) for all \(y\in\mathsf N\), then \(|G_x(q)|\le\mathsf g\,s_1\sum_{y\in\mathsf N}q_{x+y}^2\), because every monomial has degree at least 3 and \(s_1\le1\). The sum of \(W_x|G_x(q)|\) over these \(x\) is at most \((2D+1)(1+\eta_0)\,\mathsf g\,s_1\sum_xW_xq_x^2\le\frac{c_0}4(1+\eta_0)\sum_xW_xq_x^2\). The sum of \(W_x|G_x(q)|\) over \(x\in\mathsf B\) is at most the last term in (1.1), since \(\sum_x|G_x(q)|\le C_G(1+|(q,p)|^2)^{P/2}|(q,p)|^2\). So the right-hand side of (1.1) is at least

\[ \tfrac12\sum_xW_xp_x^2+\Bigl[\frac{c_0}2-D\eta_0-\frac{c_0}4(1+\eta_0)\Bigr]\sum_xW_xq_x^2 , \]

and the bracket is equal to \(\frac{c_0}4-\eta_0(D+\frac{c_0}4)=\frac{c_0}8\). The last assertion follows from \(|e_x|\le C_G(1+|(q,p)|^2)^{P/2}\sum_{y\in\mathsf N}(q_{x+y}^2+p_{x+y}^2)\) and \(W_x\le2W_{x+y}\) for \(y\in\mathsf N\). \(\square\)

*Global solutions.* Let \(W=1\) and \(\mathsf B=\emptyset\). If \(G\ge0\) or \(\sup_x|q_x|\le s_1\), Lemma 1 gives \(\frac{c_2}2|(q,p)|^2\le\mathcal H\). In case (A) this shows that every solution is global and \(\nu\le2\mathcal H/c_2<\infty\). In case (B) let \(C'\ge c_2\) be a number that depends only on \(G,D,B\) with \(|\mathcal H(q,p)|\le C'|(q,p)|^2\) for \(|(q,p)|\le1\), and let \(s_G=\frac{s_1}2\bigl(\frac{c_2}{2C'}\bigr)^{1/2}\). Let \(|(q(0),p(0))|\le s_G\). As long as \(|(q(t),p(t))|<s_1\) we have \(\frac{c_2}2|(q(t),p(t))|^2\le\mathcal H\le C'|(q(0),p(0))|^2\), so

\[ |(q(t),p(t))|^2\le\frac{2C'}{c_2}\,|(q(0),p(0))|^2\le\frac{s_1^2}4 . \tag{1.2}\]

By continuity this is true for all times, and the solution is global.

**1.3 The energy current.** Let \((q,p)\) be a solution and \(F\) a bounded real function on \(\mathbb Z^D\). Then

\[ \frac d{dt}\sum_xF_xe_x=\sum_x\sum_{y\sim x}(F_x-F_y)\Bigl[\frac\varepsilon2\,q_xp_y+\partial_{q_y}G_x(q)\,p_y\Bigr]. \tag{1.3}\]

*Proof.* By (0.2), \(\dot e_x=p_x\bigl(-\frac\varepsilon2\sum_{y\sim x}q_y-\partial_{q_x}\mathcal G\bigr)+\frac\varepsilon2q_x\sum_{y\sim x}p_y+\sum_y\partial_{q_y}G_x\,p_y\). We multiply with \(F_x\), sum over \(x\) (all sums converge absolutely, because \(|\partial_{q_y}G_x(q)|\le C_G(1+\nu)^{P/2}\sum_{w\in\mathsf N}|q_{x+w}|\)), exchange the names of \(x,y\) in the first term in the bracket and use \(\partial_{q_x}\mathcal G=\sum_y\partial_{q_x}G_y\). The terms with \(y=x\) cancel. \(\square\)

## 2. Small denominators: proof of Proposition 1

As explained in 1.1, we may assume \(\varepsilon=1\), and also \(b=0\). In this section the constants \(C\) may depend on \(A\), too, but not on \(m,R,\kappa,k\). *Taylor's formula* gives for \(\lambda,\lambda'\ge\frac{c_0}2\)

\[ |\sqrt{\lambda'}-\sqrt\lambda|\le C|\lambda'-\lambda|,\qquad\Bigl|\sqrt{\lambda'}-\sqrt\lambda-\frac{\lambda'-\lambda}{2\sqrt\lambda}\Bigr|\le C(\lambda'-\lambda)^2 . \tag{2.1}\]

**2.1 Case (I).** By [H, Proposition 1] the hypothesis (LOC') of [H] is true. We follow [H, Section 3] in the case of a distribution with compact support, and use its notation. There \(\Lambda=\Lambda_R(0)\), \(N=|\Lambda|\),

\[ \gamma=N^{-a_1},\quad\sigma=N^{-a_2},\quad\sigma_1=\frac\sigma{2\sqrt m},\quad\eta=N^{-a_3m^2},\quad d=\lceil a_4m^2\log N\rceil,\quad\kappa\le N^{-a_5m^2} ; \]

the constants \(a_1,\dots,a_5\) are chosen in this order, "for large \(N\)" is no restriction if \(C_*\) is large, and \(\mathcal A\) is an event with \(\mathbb P(\mathcal A^c)\le N^{-A-1}\) for large \(N\) [H, Lemma 4]. For a site \(z\) of \(\Lambda\) let \(\lambda_l\) be the eigenvalues of \(H'=H_{\Lambda\setminus\{z\}}\), \(c_l\ge0\) the numbers with \(\sum_lc_l\le2D\) that belong to them, and \(v_j\) the poles; if all gaps of \(H'\) are at least \(\gamma\), then \(|v_j|\le L_1:=B+2D+2D/\gamma\) [H, Section 3.3]. All of them are functions of \((V_y)_{y\ne z}\). If all gaps of \(H'\) are at least \(\gamma\) and \(c_j\le\sigma_1^2\gamma^2/(40D)\), then [G, Lemma 2] defines for \(|v-v_j|\ge\sigma_1\) a function \(e_j(v)\) with

\[ |e_j(v)|\le\frac{4c_j}{3|v-v_j|},\qquad\Bigl|e_j(v)-\frac{c_j}{v_j-v}\Bigr|\le\frac{9D\,c_j^2}{\gamma^2|v-v_j|^3} . \tag{2.2}\]

By [H, Lemma 5] the following is true for large \(N\), if \(V\in\mathcal A\) and \(k\) is as in Proposition 1: there are a site \(z\) and an injective map \(i\mapsto j(i)\) on \(\operatorname{supp}k\) with

\[ E_i=\lambda_{j(i)}+e_{j(i)}(V_z)\qquad(i\in\operatorname{supp}k), \tag{2.3}\]

such that for \(J=j(\operatorname{supp}k)\): the gaps of \(H'\) are at least \(\gamma\), \(c_j\le\vartheta^2\le\sigma_1^2\gamma^2/(40D)\) and \(|V_z-v_j|\ge\sigma_1\) for \(j\in J\), \(c_*:=\max_{j\in J}c_j\ge\xi\), and \(|v_i-v_j|\ge\sigma\) for \(i\ne j\) in \(J\). Here \(\vartheta=12D\eta/\gamma\) and \(\xi=\sigma_1^2D_0^{-6d}/(2N)\) with a constant \(D_0\). All this is about the eigenvalues \(E_i\) and is used without a change. Only the last step [H, Section 3.4] has to be adapted.

**Lemma 2.** *Let (I) hold, let \(\gamma,\sigma_1\in(0,1]\), let \(z\) and \((V_y)_{y\ne z}\) be such that all gaps of \(H'\) are at least \(\gamma\), and let \(\sigma_1\gamma^2\le c_0\). Let \(J\ne\emptyset\) be a set of indices with \(c_j\le\sigma_1^2\gamma^2/(40D)\) for \(j\in J\), \(c_*:=\max_{j\in J}c_j>0\), and \(|v_i-v_j|\ge\sigma=2\sqrt m\,\sigma_1\) for \(i\ne j\) in \(J\), and let \(k_j\), \(j\in J\), be integers different from 0 with \(\sum_J|k_j|\le m\). For \(v\in\mathcal D_J=\{v\in[-B,B]:|v-v_j|\ge\sigma_1\ \forall j\in J\}\) let \(\hat F(v)=\sum_{j\in J}k_j(\lambda_j+e_j(v))^{1/2}\). There is \(C<\infty\), which depends only on \(D,c_0,B\) and not on \(z,(V_y)_{y\ne z},\gamma,\sigma_1,m,J,(k_j)\), such that for every \(\kappa>0\)*

\[ \varrho\bigl(\{v\in\mathcal D_J:|\hat F(v)|\le\kappa\}\bigr)\le m\,C_\varrho\Bigl(\frac{48L_1^2}{\sigma_1}\Bigr)^\alpha\omega^{\alpha/m},\qquad\omega=C\Bigl(\frac{\sigma_1\kappa}{c_*}+\frac{m\,c_*}{\gamma^2\sigma_1^2}\Bigr),\qquad\text{if }\omega\le1 . \]

*Proof.* By (2.2), \(|e_j(v)|\le\frac{4c_j}{3\sigma_1}\le\frac{\sigma_1\gamma^2}{30D}\le\frac{c_0}2\) on \(\mathcal D_J\), and \(\lambda_j\in[c_0,B_1]\). So with \(\hat c_j=c_j/(2\lambda_j^{1/2})\), (2.1) and (2.2)

\[ \Bigl|\bigl(\lambda_j+e_j(v)\bigr)^{1/2}-\lambda_j^{1/2}-\frac{\hat c_j}{v_j-v}\Bigr|\le\frac{C\,c_j^2}{\gamma^2\sigma_1^3}\qquad(v\in\mathcal D_J,\ j\in J). \]

Let \(\hat c_*=\max_{j\in J}\hat c_j\). Then \(\frac{c_*}{2B_1^{1/2}}\le\hat c_*\le\frac{c_*}{2c_0^{1/2}}\). Now we argue as in [H, Section 3.4], with \(\hat c_j\) in place of \(c_j\). Let \(q=|J|\le m\), \(a_0'=\sum_Jk_j\lambda_j^{1/2}\), \(\mathsf r(v)=\sum_J\frac{k_j\hat c_j}{v_j-v}\), and \(\hat P(v)=(a_0'+\mathsf r(v))\prod_{j\in J}(v_j-v)\), a polynomial of degree at most \(q\). On the set on the left-hand side of the assertion

\[ |\hat P(v)|\le\Bigl(\kappa+\frac{C\,m\,c_*^2}{\gamma^2\sigma_1^3}\Bigr)(2L_1)^q\le\frac{\hat c_*}{2\sigma_1}\,\omega\,(2L_1)^q, \]

if the constant in the definition of \(\omega\) is large enough. Let \(\hat c_{j_0}=\hat c_*\) and \(v_\pm=v_{j_0}\pm\sigma_1\). For \(j\in J\), \(j\ne j_0\), let \(b_j=v_j-v_{j_0}\), \(|b_j|\ge\sigma\ge2\sigma_1\). Then

\[ \mathsf r(v_-)-\mathsf r(v_+)=\frac{2k_{j_0}\hat c_*}{\sigma_1}-\sum_{j\ne j_0}k_j\hat c_j\frac{2\sigma_1}{b_j^2-\sigma_1^2},\qquad\Bigl|\sum_{j\ne j_0}\dots\Bigr|\le m\hat c_*\cdot\frac{8\sigma_1}{3\sigma^2}=\frac{2\hat c_*}{3\sigma_1} . \]

So \(|a_0'+\mathsf r|\ge\frac{\hat c_*}{2\sigma_1}\) at one of the points \(v_\pm\), and there \(|\hat P|\ge\frac{\hat c_*}{2\sigma_1}\sigma_1^q\), because \(|v_j-v_\pm|\ge\sigma_1\) for all \(j\in J\). Both points and \(\mathcal D_J\) lie in \(I=[-L_1-1,L_1+1]\), \(|I|\le4L_1\). By [H, Lemma 3(a)] the \(\varrho\)-measure of the set is at most \(q\,C_\varrho(24L_1)^\alpha\bigl((2L_1/\sigma_1)^q\,\omega\bigr)^{\alpha/q}\). \(\square\)

*End of the proof in case (I).* For large \(N\) we have \(\sigma_1\gamma^2\le c_0\). Let \(V\in\mathcal A\), and suppose that \(|\sum_ik_i\omega_i|<\kappa\) for some \(k\) as in Proposition 1. Let \(k'\) be the image of \(k\) under the map in (2.3). By (2.3), \(\sum_ik_i\omega_i=\sum_{j\in J}k_j'(\lambda_j+e_j(V_z))^{1/2}\). So \((V_y)_{y\ne z}\) satisfies the hypotheses of Lemma 2 for \(J\) and \(k'\), with \(\xi\le c_*\le\vartheta^2\), and \(V_z\) lies in the set that is estimated there. \(V_z\) is independent of \((V_y)_{y\ne z}\), and there are at most \(N\cdot N^{2m}\) pairs \((z,k')\). With \(m\le N\), \(L_1\le CN^{a_1}\) and \(\sigma_1^{-1}\le2N^{a_2+1}\) we get, if \(\omega_0\le1\),

\[ \mathbb P\bigl(\text{the assertion fails}\bigr)\le N^{-A-1}+C\,N^{2m+3+2a_1+a_2}\,\omega_0^{\alpha/m},\qquad\omega_0=C\Bigl(\frac{\sigma_1\kappa}\xi+\frac{m\,\vartheta^2}{\gamma^2\sigma_1^2}\Bigr) . \]

This is the estimate in [H, Section 3.4] (with the exponent \(a_0=0\) there, because the support is compact), up to constant factors in \(\omega_0\). So the condition \(\omega_0\le N^{-(2+\mathsf b)m^2/\alpha}\), \(\mathsf b=A+5+2a_1+a_2\), under which the last term is at most \(CN^{-A-2}\), can be satisfied in the same way: for the second term of \(\omega_0\) by the choice of \(a_3\), and for the first one, because \(\sigma_1/\xi\le N^{Cm^2}\), by the choice of \(a_5\). Finally \(N^{-A-1}+CN^{-A-2}\le N^{-A}\le R^{-A}\), and \(R^{-C_*m^2}\le N^{-a_5m^2}\), if \(C_*\) is large. \(\square\)

*Remark (bounded densities).* If \(\varrho\) has a bounded density \(\rho\), and \(D=1\) or \(|\varepsilon|\,\|\rho\|_\infty<\frac1{64D^2}\), one can use [G, Sections 3 and 4] in place of [H] in the same way: [G, Proposition 1] for the localization, the event \(\mathcal A\) of [G, Section 4.3], [G, Lemma 5] for (2.3), and [G, Lemma 1(a)] for the last step of Lemma 2 with \(\alpha=1\). If one also replaces [H] in the proof of Lemma 3, that is, (LOC') in (G0) by (LOC) and Chebyshev's inequality, as in the proof of [G, Lemma 9(iii)], and [H, Proposition 2] in (G1) by [G, (2.6)], then nothing in case (I) depends on [H]. (The number \(g\) in (3.1) is then the rate in (LOC), and we may take \(g\le1\).)

**2.2 Case (II).** Let \(D=1\), and let \(\varrho\) be not concentrated in one point. Then the hypothesis (S\(_c\)) of [E] is satisfied. We follow [E, Sections 5.4 to 5.6] and use the notation introduced there: the constants \(\mathsf a_1,\mathsf a_2,\mathsf a_3,\mathsf a_4\), \(N=2R+1\), \(\gamma=N^{-\mathsf a_1}\), the small number \(\eta\), the cuts \(z_1<\dots<z_{J+1}\), the intervals \(\Lambda_j=[-R,z_j]\), \(\Lambda_j^+=[z_j+1,z_{j+1}]\), the normalised eigenvectors \(\psi^{(j)}_\lambda\) of \(H_{\Lambda_j}\), the typical potentials and the combinations \(\mathbf k^{(j)}\). For a typical potential and a vector \(k\) as in Proposition 1, \(\lambda_i^{(j)}\) is the eigenvalue of \(H_{\Lambda_j}\) next to \(E_i\), \(i\in\operatorname{supp}k\). We write

\[ \mathsf w_j=\max_{i\in\operatorname{supp}k}\bigl|\psi^{(j)}_{\lambda_i^{(j)}}(z_j)\bigr|^2 \]

for the number that is called \(\omega_j\) in [E]. The statements (i) to (iv) in [E, Section 5.5] are about eigenvalues and eigenvectors and are used without a change. By [E, Lemma 5(a), (b)], as in (v) there and in the proof of Claim 2 in [E, Section 5.6], for \(\lambda=\lambda_i^{(j)}\) (the first estimate for \(1\le j\le J+1\), the other two for \(1\le j\le J\))

\[ |\lambda_i^{(j)}-E_i|\le\frac2\gamma\,\mathsf w_j,\qquad|\lambda_i^{(j+1)}-\lambda|\le\frac2\gamma\,\mathsf w_j,\qquad\Bigl|\lambda_i^{(j+1)}-\lambda-\psi^{(j)}_\lambda(z_j)^2\frac{u_\lambda^+}{u_\lambda^0+\mathfrak g_\lambda u_\lambda^+}\Bigr|\le\frac8{\gamma^3}\,\mathsf w_j^2 . \tag{2.4}\]

All these eigenvalues lie in \([c_0,B_1]\). Three definitions in [E] are changed. In place of \(F_j,F_\infty\) we take \(\hat F_j=\sum_ik_i(\lambda_i^{(j)})^{1/2}\), \(\hat F_\infty=\sum_ik_i\omega_i\). By (2.1) and (2.4), in place of (v),

\[ |\hat F_j-\hat F_\infty|\le\frac{Cm}\gamma\,\mathsf w_j\qquad(1\le j\le J+1). \tag{2.5}\]

In place of \(X_j\) in [E, (5.19)] we take

\[ \hat X_j=\sum_{\lambda\in\mathcal S}\mathbf k^{(j)}(\lambda)\sqrt\lambda+\sum_{\lambda\in\mathcal S}\frac{\hat\beta_\lambda\,u_\lambda^+}{u_\lambda^0+\mathfrak g_\lambda u_\lambda^+},\qquad\hat\beta_\lambda=\frac{\mathbf k^{(j)}(\lambda)\,\psi^{(j)}_\lambda(z_j)^2}{2\sqrt\lambda},\qquad\mathcal S=\operatorname{supp}\mathbf k^{(j)}, \]

with \(\hat X_j=\infty\) if a denominator is 0, and \(\mathcal B_j\) is the event that \(\mathcal E_j\) occurs and \(|\hat X_j|<N^{-\mathsf a_2}\max_{\lambda\in\mathcal S}|\hat\beta_\lambda|\). As in [E], \(\mathcal B_j\in\mathfrak F_{j+1}\).

*Claim 1*, \(\mathbb P(\mathcal B_j\mid\mathfrak F_j)\le1-\frac{c_{10}}m\), is true with the same proof, because [E, Lemma 8] holds for arbitrary real numbers \(\mathcal L\) and \(\beta_i\) with \(\max_i|\beta_i|>0\).

*Claim 2*, that \(\mathcal B_j\) occurs for \(1\le j\le J\), if the potential is typical and \(|\hat F_\infty|<\kappa\): By (2.1) and (2.4)

\[ \Bigl|\sqrt{\lambda_i^{(j+1)}}-\sqrt\lambda-\frac{\lambda_i^{(j+1)}-\lambda}{2\sqrt\lambda}\Bigr|\le\frac C{\gamma^2}\,\mathsf w_j^2\quad(\lambda=\lambda_i^{(j)}),\qquad\text{so}\quad|\hat F_{j+1}-\hat X_j|\le\frac{Cm}{\gamma^3}\,\mathsf w_j^2 . \]

By (2.5) and (iii), \(|\hat F_{j+1}|\le\kappa+\frac{Cm}\gamma\mathsf w_{j+1}\le\kappa+\frac{Cm}\gamma N^{-2\mathsf a_3}\mathsf w_j\). By (iv) and [E, (5.18)] \(\kappa\le N^{-\mathsf a_2-1}\mathsf w_j\), and by (i) and [E, (5.17)] \(\frac m{\gamma^3}\mathsf w_j\le\frac{36m\,\eta^2}{\gamma^5}\le N^{-\mathsf a_2-1}\). By the definition of \(\mathsf a_3\) also \(\frac m\gamma N^{-2\mathsf a_3}\le N^{-\mathsf a_2-1}\). Altogether

\[ |\hat X_j|\le C\,N^{-\mathsf a_2-1}\,\mathsf w_j<N^{-\mathsf a_2}\,\frac{\mathsf w_j}{2B_1^{1/2}}\le N^{-\mathsf a_2}\max_{\lambda\in\mathcal S}|\hat\beta_\lambda| \]

for large \(N\), and this is no restriction if \(C_*\) is large. The end of the proof is that of [E, Proposition C], without a change. \(\square\)

*Remark.* The same proofs work for the numbers \(\mathsf h(E_i)\) in place of \(\sqrt{E_i}\), if \(\mathsf h\) is real and twice continuously differentiable and \(\mathsf h'\ne0\) on \([c_0,B_1]\); the constants then depend on \(\mathsf h\), too. (In Lemma 2 take only \(v\in\mathcal D_J\cap[2D+c_0,B]\). This does not change the \(\varrho\)-measure, and then \(\lambda_j+e_j(v)\) is an eigenvalue of \(H_\Lambda\) with \(V_z=v\) and lies in \([c_0,B_1]\). Put \(\hat c_j=\mathsf h'(\lambda_j)c_j\); if \(\mathsf h'<0\), replace \(\mathsf h\) by \(-\mathsf h\).)

## 3. Good points

For small \(s\in(0,1)\) let \(L=\log\frac1s\),

\[ K=\Bigl\lfloor c_1\Bigl(\frac L{\log L}\Bigr)^{1/2}\Bigr\rfloor\ \text{ in case (I)},\qquad K=\bigl\lfloor c_1L^{1/13}\bigr\rfloor\ \text{ in case (II)}, \]

\[ \begin{gathered}m=PK,\quad\kappa=s^{1/8},\quad\theta=s^{K+2},\quad r=\Bigl\lceil\frac2g\log\frac1\theta\Bigr\rceil+1,\quad R=8(K+1)r,\\ n=(2R+1)^D,\qquad n_1=(2R+5)^D,\qquad\gamma_0=n^{-a} .\end{gathered} \tag{3.1}\]

Here \(g\in(0,1]\) is the number in the hypothesis (LOC') of [H] in case (I), and the number in [E, Proposition A] in case (II). In case (I) \(a=4/\alpha\); in case (II) \(a\) is the constant \(a_1\) of [E, Proposition B] for \(A=2\). The small number \(c_1>0\) is chosen in Lemma 3. All these numbers depend only on \(s,P,D,\varrho\), and not on \(G\). "For small \(s\)" means: for \(0<s\le s_*\), where \(s_*>0\) depends only on \(P,D,\varrho\), unless something else is said.

For \(b\in\mathbb Z^D\) let \(E_i,\varphi_i,x_i,\omega_i=\sqrt{E_i}\), \(1\le i\le n\), be the eigenvalues, eigenvectors, centres and frequencies for the box \(\Lambda_R(b)\); we call them the *modes* of the box. The point \(b\) is *good* if

- (G0) \(|\varphi_i(x)|\le\theta\) for all \(i\) and all \(x\in\Lambda_R(b)\) with \(|x-x_i|\ge r-1\);
- (G1) \(|E_i-E_l|\ge\gamma_0\) for all \(i\ne l\);
- (G2) \(|\sum_ik_i\omega_i|\ge\kappa\) for all \(k\in\mathbb Z^n\) with \(0<|k|_1\le m\) and \(|x_i-b|\le\frac R2\) for all \(i\in\operatorname{supp}k\).

This depends only on \((V_x)_{x\in\Lambda_R(b)}\), and the probability \(p_0\) that \(b\) is not good does not depend on \(b\).

**Lemma 3.** *If \(c_1>0\) is small enough, depending only on \(P,D,\varrho\), then for small \(s\)*

\[ L\le R\le L^2\qquad\text{and}\qquad p_0\le CR^{-2D} . \]

*Proof.* We have \(L\le r\le\frac2g(K+2)L+2\), so \(L\le R\le C(K+2)^2L\). In case (I) this is at most \(CL^2/\log L\), in case (II) at most \(CL^{15/13}\). This gives the first assertion.

*(G0).* In case (I) we use (LOC'). Outside an event of probability at most \(n^2\cdot C_{\rm loc}n^2e^{-g(r-1)}\le Cn^4\theta^2\) we have \(|\varphi_i(x)\varphi_i(y)|\le e^{-g(r-1)}\le\theta^2\) for all \(i\) and all \(x,y\) in the box with \(|x-y|\ge r-1\). With \(y=x_i\) and \(|\varphi_i(x_i)|\ge n^{-1/2}\) this gives \(|\varphi_i(x)|\le n^{1/2}\theta^2\le\theta\). In case (II), by [E, Proposition A(b)], outside an event of probability at most \(Ce^{-\sqrt n/C}\) we have \(|\varphi_i(x)|\le e^{-\frac g2|x-x_i|}\) for \(|x-x_i|\ge C\sqrt n\). As \(n\le17(K+1)r\) and \(r\ge(K+2)L\), \(C\sqrt n\le r-1\) for small \(s\), and \(e^{-\frac g2(r-1)}\le\theta\). In both cases (G0) fails with probability at most \(R^{-2D}\) for small \(s\).

*(G1).* In case (I), by [H, Proposition 2], (G1) fails with probability at most \(6C_\varrho n^2\gamma_0^\alpha=6C_\varrho n^{-2}\le CR^{-2D}\). In case (II) it fails with probability at most \(n^{-2}\le R^{-2}\) by [E, Proposition B].

*(G2).* We use Proposition 1 with \(A=2D\); let \(C_*\ge1\) be the constant for this \(A\). In case (I), \(m^2\le P^2c_1^2L/\log L\) and \(\log R\le2\log L\). So \(C_*m^2\log R\le2C_*P^2c_1^2L\le\frac L8\), if \(c_1^2\le1/(16C_*P^2)\). In case (II), \(C_*m^{13}\le C_*P^{13}c_1^{13}L\le L\), if \(c_1\) is small, and \(C_*m^{12}(\log R)^2\le CL^{12/13}(\log L)^2\le\frac L8\) for small \(s\). As \(R\ge L\) and \(\kappa=e^{-L/8}\), the hypotheses of Proposition 1 are satisfied in both cases, and (G2) fails with probability at most \(R^{-2D}\). \(\square\)

## 4. The energy current through a bond at a good point

For \(x\sim b\) let

\[ j_{x\to b}=\tfrac\varepsilon2(q_bp_x-q_xp_b)+p_x\,\partial_{q_x}G_b(q)-p_b\,\partial_{q_b}G_x(q),\qquad m_b=\sum_{|y-b|\le R+2}(q_y^2+p_y^2) . \]

Then \(j_{b\to x}=-j_{x\to b}\), and (1.3) says that for every bounded function \(F\) on \(\mathbb Z^D\)

\[ \frac d{dt}\sum_xF_xe_x=\sum_{\{x,b\}:\,x\sim b}(F_b-F_x)\,j_{x\to b}, \tag{4.1}\]

where every bond occurs once. Let \(C_\omega=\max\{1,B_1^{1/2},c_0^{-1/2}\}\).

**Lemma 4.** *There is \(C_G\ge1\) with the following property. Let \(b\) be good, \(x\sim b\), and let \((q,p)\) be a solution with \(q_y^2+p_y^2\le\mu\) for \(|y-b|\le R+2\) and \(t\) in a time interval \(I\). Let \(\mathsf a=(C_\omega n_1\mu)^{1/2}\) and*

\[ C_Gn_1^2\mu\le1,\qquad\varpi:=C_G\,K\,n_1^{3/2}\,\mathsf a\,\kappa^{-1}\le\tfrac12 . \]

*There is a real polynomial \(U_{x,b}\) in the variables \(q_y,p_y\), \(y\in\Lambda_R(b)\), such that on \(I\)*

\[ |U_{x,b}|\le C_U\,m_b,\quad\Bigl|j_{x\to b}+\frac d{dt}U_{x,b}\Bigr|\le\delta\,m_b,\qquad C_U=\frac{C_Gn}{\gamma_0},\quad\delta=\frac{C_G}{\gamma_0}\bigl(n\,\varpi^K+K\,n_1^3\,\theta\bigr) . \]

*Proof.* The time \(t\) is always in \(I\).

*Step 1: the modes.* Let \(\Lambda=\Lambda_R(b)\), \(\Lambda^-=\{w\in\Lambda:w+\mathsf N\subset\Lambda\}\) and \(\mathcal G_\Lambda=\sum_{w\in\Lambda^-}G_w\), a polynomial in \((q_y)_{y\in\Lambda}\). Let \(Q_i=\sum_{y\in\Lambda}\varphi_i(y)q_y\), \(P_i=\sum_{y\in\Lambda}\varphi_i(y)p_y\), and

\[ a_i=2^{-1/2}\bigl(\omega_i^{1/2}Q_i+i\,\omega_i^{-1/2}P_i\bigr),\qquad Q_i=(2\omega_i)^{-1/2}(a_i+\bar a_i),\qquad P_i=-i\,(\tfrac{\omega_i}2)^{1/2}(a_i-\bar a_i) . \]

(The index \(i\) and the imaginary unit cannot be confused.) So \(q_y=\sum_iQ_i\varphi_i(y)\), \(p_y=\sum_iP_i\varphi_i(y)\) for \(y\in\Lambda\). From (0.2) we get \(\dot Q_i=P_i\) and \(\dot P_i=-E_iQ_i-h_i-e_i\) with

\[ h_i=\sum_{y\in\Lambda}\varphi_i(y)\,\partial_{q_y}\mathcal G_\Lambda(q),\qquad e_i=\varepsilon\sum_{\substack{y\in\Lambda,\,y'\notin\Lambda\\y\sim y'}}\varphi_i(y)\,q_{y'}+\sum_{y\in\Lambda}\varphi_i(y)\sum_{\substack{w\notin\Lambda^-\\w\in y+\mathsf N}}\partial_{q_y}G_w(q), \]

that is,

\[ i\,\dot a_i=\omega_ia_i+(2\omega_i)^{-1/2}(h_i+e_i) . \tag{4.2}\]

In \(e_i\) only values \(\varphi_i(y)\) with \(|y-b|\ge R-1\) occur, and only the \(q_{y'}\) with \(|y'-b|\le R+2\). If \(|x_i-b|\le2Kr\), then \(|y-x_i|\ge R-1-2Kr\ge r\) for these \(y\), so \(|\varphi_i(y)|\le\theta\) by (G0). As \(|q_{y'}|\le\min\{1,m_b^{1/2}\}\) for these \(y'\), and the monomials of \(\partial_{q_y}G_w\) have degree at least 2, we have

\[ |e_i|\le C_G\,n\,\theta\,m_b^{1/2}\qquad\text{if }|x_i-b|\le2Kr . \tag{4.3}\]

*Step 2: polynomials.* We have \(m_b\le n_1\mu\), so

\[ \sum_i|a_i|^2=\tfrac12\sum_i(\omega_iQ_i^2+\omega_i^{-1}P_i^2)\le\tfrac12C_\omega\sum_{y\in\Lambda}(q_y^2+p_y^2)\le C_\omega m_b\le\mathsf a^2 . \]

We consider polynomials \(F=\sum F_{\alpha\beta}a^\alpha\bar a^\beta\) in \(2n\) independent variables \(a_i,\bar a_i\), which are afterwards evaluated at \(a_i(t)\) and the complex conjugates. By the formulas for \(Q_i,P_i\) also \(q_y,p_y,h_i\) and \(j_{x\to b}\) are such polynomials. Let \(\deg F\) be the total degree, and

\[ \|F\|=\sum_{\alpha,\beta}|F_{\alpha\beta}|\,\mathsf a^{|\alpha|_1+|\beta|_1} . \]

Then \(\|FF'\|\le\|F\|\|F'\|\) and \(\sum_i(\|\partial_{a_i}F\|+\|\partial_{\bar a_i}F\|)\le\mathsf a^{-1}\deg F\,\|F\|\). If all monomials of \(F\) have degree at least 2, then

\[ |F|\le\sum_{\alpha,\beta}|F_{\alpha\beta}|(C_\omega m_b)^{(|\alpha|_1+|\beta|_1)/2}\le\frac{C_\omega m_b}{\mathsf a^2}\,\|F\|=\frac{m_b}{n_1\mu}\,\|F\| . \tag{4.4}\]

Since \(\sum_i|\varphi_i(y)|\le n^{1/2}\) and \(\sum_y|\varphi_i(y)|\le n^{1/2}\),

\[ \|q_y\|,\ \|p_y\|\le Cn^{1/2}\mathsf a\le1,\qquad\|h_i\|\le C_Gn^{3/2}\mathsf a^2 . \tag{4.5}\]

(For the second inequality we use \(C_Gn_1^2\mu\le1\) with a large \(C_G\); for the last one we use that the monomials of \(\partial_{q_y}G_w\) have degree at least 2.) These bounds are obtained by inserting the linear forms \(q_y,p_y\) for every factor and adding the absolute values of all terms; so they hold for every part of these polynomials that consists of some of the terms.

The *swap* \(F\mapsto F^*\) exchanges \(a_i\) and \(\bar a_i\) for all \(i\). It corresponds to the reversal of time: \(Q_i^*=Q_i\), \(P_i^*=-P_i\). So \(h_i^*=h_i\). With \(f_k=\sum_ik_i\omega_i\) for \(k\in\mathbb Z^n\), (4.2) gives along the solution, since \(h_i,e_i\) are real,

\[ \tfrac d{dt}F=-i\sum_{\alpha,\beta}f_{\alpha-\beta}F_{\alpha\beta}\,a^\alpha\bar a^\beta-i\sum_i\bigl(\partial_{a_i}F-\partial_{\bar a_i}F\bigr)(2\omega_i)^{-1/2}(h_i+e_i) . \tag{4.6}\]

For a mode \(i\) let \(h_i^\bullet\) be the part of \(h_i\) in which all modes \(i'\) satisfy \(|x_{i'}-x_i|<2r\). Then

\[ \|h_i-h_i^\bullet\|\le C_G\,n^2\mathsf a^2\theta . \tag{4.7}\]

Indeed, a term of \(h_i\) belongs to a point \(w\in\Lambda^-\), and contains \(\varphi_i(y)\) with \(y\in w+\mathsf N\) and at least two values \(\varphi_{i'}(y')\), \(y'\in w+\mathsf N\). If \(|x_{i'}-x_i|\ge2r\), then \(|x_i-w|\ge r\) or \(|x_{i'}-w|\ge r\), and so \(|\varphi_i(y)|\le\theta\) or \(|\varphi_{i'}(y')|\le\theta\) by (G0). The terms of the first kind contribute at most \(C_G\,n\,\theta\,(n^{1/2}\mathsf a)^2\), the others at most \(C_G\,n^{1/2}\,(\theta n\mathsf a)(n^{1/2}\mathsf a)\).

*Step 3: the first polynomial.* \(j_{x\to b}\) is a polynomial in the values of \(q\) and \(p\) at points \(y\) with \(|y-b|\le2\), every term of which has exactly one factor \(p\). So its swap is \(-j_{x\to b}\). Let \(J_1\) be the part of \(j_{x\to b}\) that consists of the monomials in which all modes satisfy \(|x_i-b|<2r\). If \(|x_i-b|\ge2r\), then \(|\varphi_i(y)|\le\theta\) for \(|y-b|\le2\) by (G0), since \(2r-2\ge r-1\). Therefore, as in the proof of (4.7), and since every term has at least two factors,

\[ \|j_{x\to b}-J_1\|\le C_G\,n^{3/2}\,\mathsf a^2\,\theta . \tag{4.8}\]

Let \(J_1=J_1'+J_1''\), where \(J_1'\) contains the monomials of degree 2, and \(J_1''\) those of degree at least 3. By (4.5) \(\|J_1'\|\le Cn\mathsf a^2\) and \(\|J_1''\|\le C_Gn^{3/2}\mathsf a^3\). Moreover

\[ \tfrac\varepsilon2(q_bp_x-q_xp_b)=\tfrac\varepsilon2\sum_{i,l}\bigl[\varphi_i(b)\varphi_l(x)-\varphi_i(x)\varphi_l(b)\bigr]Q_iP_l , \]

and the bracket vanishes for \(i=l\). So the monomials of \(J_1'\) are \(a_ia_l,\ a_i\bar a_l,\ \bar a_i\bar a_l\) with \(i\ne l\). They belong to the denominators \(\pm(\omega_i+\omega_l)\) and \(\pm(\omega_i-\omega_l)\), whose modulus is at least \(c\gamma_0\), because \(\omega_i\ge c_0^{1/2}\) and \(|\omega_i-\omega_l|=|E_i-E_l|/(\omega_i+\omega_l)\ge\gamma_0/(2B_1^{1/2})\) by (G1).

*Step 4: the scheme.* We define polynomials \(J_j\) \((1\le j\le K+1)\) and \(U_j\) \((1\le j\le K)\) with

\[ J_j^*=-J_j,\qquad U_j^*=U_j,\qquad2\le\text{degree of every monomial of }J_j\text{ and }U_j\le P+(j-1)(P-2), \]

which contain only modes with \(|x_i-b|<2jr\). \(J_1\) has these properties. Given \(J_j\), \(j\le K\), put

\[ (U_j)_{\alpha\beta}=-i\,\frac{(J_j)_{\alpha\beta}}{f_{\alpha-\beta}}\ (\alpha\ne\beta),\quad(U_j)_{\alpha\alpha}=0,\qquad J_{j+1}=-i\sum_i\bigl(\partial_{a_i}U_j-\partial_{\bar a_i}U_j\bigr)(2\omega_i)^{-1/2}h_i^\bullet . \tag{4.9}\]

Since \(J_j^*=-J_j\), the coefficients \((J_j)_{\alpha\alpha}\) vanish: *there are no resonant monomials.* If \((J_j)_{\alpha\beta}\ne0\), then \(0<|\alpha-\beta|_1\le P+(K-1)(P-2)\le PK=m\), and all \(i\in\operatorname{supp}(\alpha-\beta)\) satisfy \(|x_i-b|<2Kr\le\frac R2\). So \(|f_{\alpha-\beta}|\ge\kappa\) by (G2). As \(f_{-k}=-f_k\), we have \(U_j^*=U_j\). The swap exchanges \(\partial_{a_i}U_j\) and \(\partial_{\bar a_i}U_j\) and does not change \(h_i^\bullet\); so \(J_{j+1}^*=-J_{j+1}\). If \(U_j\) contains the mode \(i\), then the modes \(i'\) in \(h_i^\bullet\) satisfy \(|x_{i'}-b|<2r+2jr\). The degree increases by at least 1 and at most \(P-2\). For the monomials in \(J_1'\) we use the better bound for the denominators. By (4.5) and \(C_Gn^{1/2}\mathsf a\gamma_0\le\kappa\), which follows from \(\varpi\le\frac12\),

\[ \|U_1\|\le C\,\frac{n\mathsf a^2}{\gamma_0}+\frac{C_Gn^{3/2}\mathsf a^3}\kappa\le C_G\frac{n\mathsf a^2}{\gamma_0},\qquad\|J_{j+1}\|\le C\,\frac m{\mathsf a}\|U_j\|\cdot C_Gn^{3/2}\mathsf a^2\le\varpi\kappa\,\|U_j\|,\qquad\|U_{j+1}\|\le\varpi\,\|U_j\|, \]

if the constant in the definition of \(\varpi\) is large enough. Hence \(\|U_j\|\le C_G\frac{n\mathsf a^2}{\gamma_0}\varpi^{j-1}\) and \(\|J_{K+1}\|\le C_G\frac{n\mathsf a^2}{\gamma_0}\varpi^K\). Let \(U_{x,b}=\sum_{j=1}^KU_j\). It is real: the coefficients of \(j_{x\to b}\) are purely imaginary, because every term has exactly one factor \(P_i\); by (4.9) those of all \(U_j\) are real and those of all \(J_j\) purely imaginary; and \(U_j^*=U_j\).

*Step 5: the end.* By (4.6) and (4.9), \(\frac d{dt}U_j=-J_j+J_{j+1}+\mathcal F_j+\mathcal R_j\), where \(\mathcal F_j\) and \(\mathcal R_j\) are the expressions for \(J_{j+1}\) in (4.9) with \(h_i-h_i^\bullet\) and with \(e_i\) in place of \(h_i^\bullet\). So

\[ j_{x\to b}+\frac d{dt}U_{x,b}=(j_{x\to b}-J_1)+J_{K+1}+\sum_{j=1}^K(\mathcal F_j+\mathcal R_j) . \]

By (4.4) and \(\sum_j\varpi^{j-1}\le2\) we get \(|U_{x,b}|\le C_G\frac n{\gamma_0}m_b\), \(|J_{K+1}|\le C_G\frac n{\gamma_0}\varpi^Km_b\) and, with (4.8), \(|j_{x\to b}-J_1|\le C_Gn^{3/2}\theta m_b\). By (4.7), \(\|\mathcal F_j\|\le C\frac m{\mathsf a}\|U_j\|\,C_Gn^2\mathsf a^2\theta\), and all monomials of \(\mathcal F_j\) have degree at least 3; so \(|\mathcal F_j|\le C_GK\frac{n^3}{\gamma_0}\theta\,\varpi^{j-1}m_b\). Finally, by (4.3) and as in (4.4), since \(U_j\) contains only modes with \(|x_i-b|<2Kr\),

\[ |\mathcal R_j|\le C\sum_{\alpha,\beta}|(U_j)_{\alpha\beta}|\,m\,(C_\omega m_b)^{(|\alpha|_1+|\beta|_1-1)/2}\cdot C_Gn\theta\,m_b^{1/2}\le C_GK\,n\,\theta\,\|U_j\|\,\frac{m_b}{n_1\mu}\le C_GK\,\frac{n^2}{\gamma_0}\,\theta\,\varpi^{j-1}m_b . \]

The sum of these bounds is at most \(\delta m_b\). \(\square\)

*The size of the constants.* Let \(s\) be small, depending on \(G\), too, and let \(b\) be good for the parameters (3.1). By Lemma 3, \(n_1\) is bounded by a power of \(\log\frac1s\). So Lemma 4 can be applied with \(\mu=s\), and

\[ \varpi\le C_GK\,n_1^2\,s^{\frac12-\frac18}\le s^{1/4},\qquad\delta\le C_GK\,n_1^{3+a}\,(s^{K/4}+s^{K+2})\le s^{K/5},\qquad C_U\le C_Gn_1^{1+a} . \tag{4.10}\]

## 5. A distance that changes only at good points

Let \(s\) be small, and let the parameters be as in (3.1). Let \(z\in\mathbb Z^D\), and let \(\mathsf A\) be a set of good points; its elements are called *active*. As in [M, Section 3], let \(\mathsf T(x)\) be the smallest number of active points among \(y_1,\dots,y_N\) for paths \(z=y_0\sim y_1\sim\dots\sim y_N=x\). A path to \(x\) can be continued to a neighbour. So \(|\mathsf T(x)-\mathsf T(y)|\le|x-y|_1\le D|x-y|\) for all \(x,y\), and

\[ \text{if }x\sim b\text{ and }\mathsf T(b)>\mathsf T(x),\text{ then }\mathsf T(b)=\mathsf T(x)+1\text{ and }b\text{ is active.} \tag{5.1}\]

Let \(\mathsf T_z^0\) be this function in the case that all good points are active. By Lemma 3, \((6R+3)^Dp_0\le CR^{-D}\) is small. The proof of [M, Lemma 2] uses only this, and that the event "\(b\) is not good" depends only on \((V_x)_{x\in\Lambda_R(b)}\) and has a probability that does not depend on \(b\). So there are random variables \(X_*(z)\ge0\), almost surely finite, with

\[ |x-z|\le2\cdot5^D\,\mathsf T_z^0(x)+X_*(z)\ \text{ for all }x\in\mathbb Z^D,\qquad\mathbb P\bigl(X_*(z)>(k+3)(2R+1)\bigr)\le e^{-k}\quad(k\in\mathbb N). \tag{5.2}\]

They depend on \(V\) and on the parameters (3.1), but not on \(G\) and on the solution. We use two choices of \(z\) and \(\mathsf A\).

*(a) Outside of a ball.* Let \(z=0\), \(d_0\ge0\), and let \(b\) be active if it is good and \(|b|\ge d_0+R+2\). As in [M, (3.3), (3.4)],

\[ |x|\le2\cdot5^D\,\mathsf T(x)+C_D(d_0+R+2)+X_*(0),\qquad C_D=2D\,5^D . \tag{5.3}\]

*(b) Inside of a ball.* Let \(z\in\mathbb Z^D\), \(Z\in\mathbb N\), and let \(b\) be active if it is good and \(|b-z|\le Z\). Then

\[ \min\{|x-z|,Z\}\le2\cdot5^D\,\mathsf T(x)+X_*(z) . \tag{5.4}\]

Indeed, consider a path from \(z\) to \(x\) with \(\mathsf T(x)\) active points among \(y_1,\dots,y_N\). If it stays in \(\Lambda_Z(z)\), all its good points are active, so \(\mathsf T_z^0(x)\le\mathsf T(x)\). Otherwise let \(y\) be its last point before it leaves \(\Lambda_Z(z)\) for the first time. Then \(|y-z|=Z\) and \(\mathsf T_z^0(y)\le\mathsf T(x)\). In both cases (5.4) follows from (5.2).

Let \(\mathcal P=\{(x,b):x\sim b,\ \mathsf T(b)=\mathsf T(x)+1\}\). By (4.1) and (5.1) we have for every bounded function \(F\) on \(\mathbb N_0\)

\[ \frac d{dt}\sum_xF(\mathsf T(x))\,e_x=\sum_{(x,b)\in\mathcal P}\bigl[F(\mathsf T(b))-F(\mathsf T(x))\bigr]\,j_{x\to b},\qquad\text{and }b\text{ is active for }(x,b)\in\mathcal P . \tag{5.5}\]

*So only currents into good points occur.* For every \(y\in\mathbb Z^D\)

\[ \#\{(x,b)\in\mathcal P:|y-b|\le R+2\}\le2D\,n_1,\qquad|\mathsf T(b)-\mathsf T(y)|\le D(R+2)\ \text{ if }|y-b|\le R+2 . \tag{5.6}\]

## 6. The maximum: proof of Theorem 1

**6.1 A maximum lives long.** For small \(\mu\) we use the parameters (3.1) with \(s=\mu\), and

\[ T=\mu^{-K/10} . \]

**Lemma 5.** *Let \(G\) be as in Section 0 with \(\deg G\le P\), and let \(\nu_*<\infty\). There are \(C_G\), which depends only on \(G,P,D,\varrho\), and \(\mu_1>0\), which depends only on \(G,P,D,\varrho,\nu_*\), such that the following is true for \(0<\mu\le\mu_1\). Let \(Z\ge T\) be an integer, and let \(z\in\mathbb Z^D\) with \(X_*(z)\le\frac Z2\). Let \((q,p)\) be a solution with \(\nu\le\nu_*\), let \(t_1\le t_2\le t_1+T\), \(q_z(t_1)^2+p_z(t_1)^2=\mu\), and \(q_x(t)^2+p_x(t)^2\le\mu\) for \(|x-z|\le Z+R+2\), \(t_1\le t\le t_2\). Then*

\[ \max_{|x-z|\le Z}\bigl(q_x(t_2)^2+p_x(t_2)^2\bigr)\ \ge\ \frac\mu{C_G\,\bigl(X_*(z)+n_1^{2+a}\bigr)^D} . \]

*Proof.* In this proof "for small \(\mu\)" means: for \(0<\mu\le\mu_1\). We use \(\mathsf T\) for the choice (b) in Section 5, and

\[ W_x=e^{-\eta\mathsf T(x)},\qquad\eta=\frac{c_2}{192\,D\,n_1\,C_U},\qquad S(t)=\sum_xW_xe_x(t),\qquad Y(t)=\sum_xW_x\bigl(q_x(t)^2+p_x(t)^2\bigr) . \]

By (4.10), \(\frac1\eta\le C_Gn_1^{2+a}\) and \(\delta T\le\mu^{K/10}\le1\le C_U\).

*Positivity.* For \(x\sim y\), \(|W_x-W_y|\le(e^\eta-1)W_y\le\eta_0W_y\) for small \(\mu\). Let \(\mathsf B=\{x:|x-z|\ge Z\}\). For \(x\notin\mathsf B\) and \(y\in\mathsf N\), \(|q_{x+y}|\le\mu^{1/2}\le s_1\) on \([t_1,t_2]\). By (5.4) and \(X_*(z)\le\frac Z2\), \(W_x\le w_\infty:=\exp\bigl(-\frac{\eta Z}{4\cdot5^D}\bigr)\) for \(x\in\mathsf B\). So Lemma 1 gives on \([t_1,t_2]\)

\[ \tfrac{c_2}2\,Y\le S+\mathcal E,\qquad\sum_{x\in\mathsf B}W_x|e_x|\le\mathcal E,\qquad\mathcal E:=C_G(1+\nu_*)^{P/2}\,\nu_*\,w_\infty\le\tfrac{c_2}{100}\,\mu ; \tag{6.1}\]

the last inequality is true for small \(\mu\), because \(\eta Z\ge\eta T\) is larger than \(\mu^{-K/20}\).

*The change of \(S\).* Let \(t'\in[t_1,t_2]\). We integrate (5.5) with \(F(k)=e^{-\eta k}\) over \([t_1,t']\). If \(b\) is active and \(|y-b|\le R+2\), then \(|y-z|\le Z+R+2\). So we can use Lemma 4 with \(\mu\), and get

\[ |S(t')-S(t_1)|\le\sum_{(x,b)\in\mathcal P}|W_b-W_x|\Bigl[C_Um_b(t_1)+C_Um_b(t')+\delta\int_{t_1}^{t'}m_b(\tau)\,d\tau\Bigr] . \]

For \((x,b)\in\mathcal P\) we have \(|W_b-W_x|=(e^\eta-1)W_b\le2\eta W_b\), and if \(|y-b|\le R+2\), then \(W_b\le e^{\eta D(R+2)}W_y\le2W_y\). With (5.6)

\[ \sum_{(x,b)\in\mathcal P}|W_b-W_x|\,m_b(\tau)\le4\eta\sum_y\ \sum_{\substack{(x,b)\in\mathcal P\\|y-b|\le R+2}}W_y\bigl(q_y(\tau)^2+p_y(\tau)^2\bigr)\le8D\,n_1\,\eta\,Y(\tau) . \]

Let \(Y_*\) be the maximum of \(Y\) on \([t_1,t_2]\). Then \(|S(t')-S(t_1)|\le8Dn_1\eta\,(2C_U+\delta T)\,Y_*\le24Dn_1\eta\,C_U\,Y_*=\frac{c_2}8Y_*\) for all \(t'\in[t_1,t_2]\). If \(t'\) is a point with \(Y(t')=Y_*\), (6.1) gives \(\frac{c_2}2Y_*\le S(t_1)+\frac{c_2}8Y_*+\mathcal E\), so \(\frac{c_2}8Y_*\le\frac13(S(t_1)+\mathcal E)\). Hence

\[ S(t_2)\ge S(t_1)-\tfrac13\bigl(S(t_1)+\mathcal E\bigr)\ge\tfrac23S(t_1)-\mathcal E . \]

As \(\mathsf T(z)=0\) and \(W_z=1\), \(S(t_1)\ge\frac{c_2}2Y(t_1)-\mathcal E\ge\frac{c_2}2\mu-\mathcal E\). So \(S(t_2)\ge\frac{c_2}3\mu-2\mathcal E\).

*The end.* Let \(M_2\le\mu\) be the maximum on the left-hand side of the assertion. For \(|x-z|<Z\) we have \(|e_x(t_2)|\le C_GM_2\). With (6.1) and (5.4)

\[ \tfrac{c_2}3\mu-3\mathcal E\le\sum_{|x-z|<Z}W_x|e_x(t_2)|\le C_GM_2\sum_{x\in\mathbb Z^D}\exp\Bigl(-\frac{\eta\,(|x-z|-X_*(z))_+}{2\cdot5^D}\Bigr)\le C_GM_2\Bigl(X_*(z)+\frac1\eta\Bigr)^D . \]

The left-hand side is at least \(\frac{c_2}4\mu\). \(\square\)

So a maximum of size \(\mu\) decreases at most by a factor \((\log\frac1\mu)^{C}\) during the time \(\mu^{-K/10}\), which is longer than every power of \(\frac1\mu\), as long as \(X_*(z)\) is not large. The next step shows that \(X_*(z)\) is not large at the points that we need.

**6.2 The exceptional events.** Let \(\mu_j=2^{-j}\), and let \(L_j,K_j,R_j,T_j\) be the numbers \(L,K,R,T\) for \(\mu=\mu_j\), \(j\ge j_0(P)\), and \(X_*^{(j)}(z)\) the random variables in (5.2). Here \(j_0(P)\), which depends also on \(D\) and \(\varrho\), is so large that for \(j\ge j_0(P)\) we have \(K_j\ge1\), \(K_j\) does not decrease, and (5.2) holds. Since \(K_j\) does not decrease, \(T_{j+1}>T_j\). Let \(\mathfrak B_j=\mathfrak B_j^{(P)}\) be the event that \(X_*^{(j)}(z)>L_j^5\) for some \(z\in\mathbb Z^D\) with \(|z|\le T_j^4\). As \(R_j\le L_j^2\), (5.2) gives

\[ \mathbb P(\mathfrak B_j)\le(2T_j^4+1)^D\,e^{-L_j^{5/2}}\le2^{-j}\qquad\text{for large }j, \]

because \(\log T_j=\frac1{10}K_jL_j\le L_j^{3/2}\). Let \(\Omega_0\) be the event that for every \(P\ge3\) only finitely many of the events \(\mathfrak B_j^{(P)}\) occur. By the Borel–Cantelli lemma \(\mathbb P(\Omega_0)=1\). The event \(\Omega_0\) does not depend on \(G\) and on the solution.

**Lemma 6.** *Let \(G\) be as in Theorem 1, and let \((q,p)\ne0\) be a solution of (0.2) with \(\nu<\infty\). There is a number \(j_1\ge j_0(P)\), which depends on \(P,D,\varrho,G,\nu\) and on the data \((q(0),p(0))\), and on \(V\) only through \(\nu\), with the following property. If \(j\ge j_1\), and \(\mathfrak B_j\) does not occur, then \(M(t)\ge\mu_j^2\) for all \(t\in[0,T_j]\).*

*Proof.* We write \(\mu=\mu_j\), \(T=T_j\) and so on. \(C_\nu\) denotes constants that depend on \(P,D,\varrho,G,\nu\). \(j_1\) is chosen so large that all inequalities below hold for \(j\ge j_1\), that \(\mu\le\mu_1\) in Lemma 5 with \(\nu_*=\nu\), and that \(\max_{|x|\le T}(q_x(0)^2+p_x(0)^2)=\max_x(q_x(0)^2+p_x(0)^2)\ge\mu\).

*(a) A quiet shell.* Let \(L_0=\lceil T^2\rceil\). Every point \(x\) lies in at most two of the closed shells \(\{x:2lL_0\le|x|\le(2l+2)L_0\}\), \(1\le l\le\lceil T\rceil\). So for one of them, which we call \(\mathcal S\), \(\sum_{x\in\mathcal S}(q_x(0)^2+p_x(0)^2)\le2\nu/T\). Let \(X=(2l+1)L_0\) for this \(l\); \(X\le T^4\). Let \((\tilde q,\tilde p)\) be the solution of (0.2) whose data are \((q_x(0),p_x(0))\) for \(x\in\mathcal S\) and \(0\) for \(x\notin\mathcal S\). As \(2\nu/T\le s_G^2\) for large \(j\), it is in case (B); so it is global, and \(|(\tilde q(t),\tilde p(t))|^2\le C_\nu/T\) for all \(t\) by (1.2). Near the middle of the shell the two solutions are almost equal, because the speed of propagation is finite: fix \(x_0\) with \(||x_0|-X|\le\frac{L_0}2\), and let

\[ \mathsf h(t)=\sum_xe^{-|x-x_0|_1}\bigl[(q_x(t)-\tilde q_x(t))^2+(p_x(t)-\tilde p_x(t))^2\bigr] . \]

The right-hand side of (0.2) at the point \(x\) depends only on the values at the points \(y\) with \(|y-x|_1\le2\), and for \(|q_y|,|\tilde q_y|\le C_\nu\) it is Lipschitz continuous in these values with a constant \(C_\nu\). Since \(e^{-|x-x_0|_1}\le e^2e^{-|y-x_0|_1}\) for these \(y\), \(|\mathsf h'(t)|\le C_\nu\,\mathsf h(t)\). If \(x\notin\mathcal S\), then \(|x-x_0|\ge\frac{L_0}2\). So \(\mathsf h(0)\le\nu e^{-L_0/2}\), and \(\mathsf h(t)\le\nu\,e^{C_\nu T-T^2/2}\le1/T\) for \(0\le t\le T\) and large \(j\). As \(\mu^2T=\mu^{2-K/10}\to\infty\) for \(\mu\to0\), we get \(q_{x_0}(t)^2+p_{x_0}(t)^2\le2\mathsf h(t)+2C_\nu/T<\mu^2\), that is

\[ q_x(t)^2+p_x(t)^2<\mu^2\qquad\text{if }\bigl||x|-X\bigr|\le\tfrac{L_0}2,\ 0\le t\le T . \tag{6.2}\]

*(b) The last time with maximum \(\mu\).* Suppose that \(M(t_2)<\mu^2\) for some \(t_2\in[0,T]\). The function \(\mathsf M(t)=\max_{|x|\le X}(q_x(t)^2+p_x(t)^2)\) is continuous, \(\mathsf M(0)\ge\mu\), and \(\mathsf M(t_2)<\mu^2<\mu\). Let \(t_1\) be the last time in \([0,t_2]\) with \(\mathsf M(t_1)=\mu\). Then \(q_x^2+p_x^2\le\mu\) for \(|x|\le X\), \(t_1\le t\le t_2\), and there is \(z\) with \(|z|\le X\) and \(q_z(t_1)^2+p_z(t_1)^2=\mu\). By (6.2), \(|z|<X-\frac{L_0}2\).

*(c) The contradiction.* Let \(Z=\lceil T\rceil\). For large \(j\), \(Z+R+2\le\frac{L_0}2\), so \(|x-z|\le Z+R+2\) implies \(|x|\le X\). As \(|z|\le T^4\) and \(\mathfrak B_j\) does not occur, \(X_*(z)\le L^5\le\frac Z2\). So Lemma 5 can be applied, and gives \(M(t_2)\ge\mu/\bigl(C_G(L^5+n_1^{2+a})^D\bigr)\). For large \(j\) this is larger than \(\mu^2\), because \(n_1\) is bounded by a power of \(L\). This is a contradiction. \(\square\)

**6.3 End of the proof.** Let \(V\in\Omega_0\), and let \(G,(q,p)\) and \(j_1\) be as in Lemma 6. Let \(j_2\ge j_1+1\) be such that no \(\mathfrak B_j\), \(j\ge j_2\), occurs, and let \(t^*=T_{j_2}\). For \(t\ge t^*\) let \(j\ge j_2\) be the smallest number with \(T_j\ge t\). By Lemma 6, \(M(t)\ge2^{-2j}\). If \(j>j_2\), then \(t\ge T_{j-1}\), and this is true for \(j=j_2\), too. So \(\log t\ge\frac1{10}K_{j-1}L_{j-1}\). In case (I) this is at least \(c\,j^{3/2}(\log j)^{-1/2}\), hence \(j\le C(\log t)^{2/3}(\log\log t)^{1/3}\). In case (II) it is at least \(c\,j^{14/13}\), hence \(j\le C(\log t)^{13/14}\). Here \(c,C\) depend only on \(P,D,\varrho\). So Theorem 1 is proved for \(t>0\); only times \(t\ge0\) have been used. For \(t<0\) note that \((q(-t),-p(-t))\) is also a solution of (0.2), with the same function \(G\). \(\square\)

*Remark.* Let \(G\) and the data be fixed, in case (A) or (B). Then \(\nu\) has a bound that does not depend on \(V\), so \(j_1\) can be chosen independent of \(V\), and \(\mathbb P(t^*>T_i)\le\sum_{j\ge i}\mathbb P(\mathfrak B_j)\le C\exp(-\tfrac12L_i^{5/2})\) for \(i>j_1\). As \(\log T_{i+1}\le L_{i+1}^{3/2}\), all moments of \(t^*\) are finite, as in [DGHH, Theorem 1].

## 7. The second moment: proof of Theorem 2

We follow [M, Sections 4 and 5], with the choice (a) in Section 5. Let first \(\varepsilon=\pm1\). For small \(s\) we use the parameters (3.1).

**7.1 One scale.** Let \(G\), a solution with \(\nu<\infty\), and \(t\ge0\), \(d_0\ge0\), \(s\le s_1^2\) with (0.3) be given, and let \(C_{G,\nu}=C_G(1+\nu)^{P/2}\). "For small \(s\)" means now: for \(0<s\le s_*\), where \(s_*\) depends on \(G,P,D,\varrho\). If \(b\) is active and \(|y-b|\le R+2\), then \(|y|\ge d_0\). So by (0.3) Lemma 4 can be applied with \(\mu=s\) on \([0,t]\) for every active point \(b\), and (4.10) holds. By (0.3), Lemma 1 can be applied at all times in \([0,t]\) with \(\mathsf B=\{x:|x|<d_0+1\}\). *On \(\mathsf B\) we have \(\mathsf T=0\)*, because \(|b|\ge d_0+R+2\) for all active points \(b\).

**7.2 Proof of (a).** Let \(a_R=2D(R+2)\), \(N\ge a_R\), \(W_x=\min\{\mathsf T(x)+a_R,N\}\), \(S(\tau)=\sum_xW_x^2e_x(\tau)\) and \(Y(\tau)=\bigl(\sum_xW_x^2(q_x(\tau)^2+p_x(\tau)^2)\bigr)^{1/2}\). For \(x\sim y\), \(|W_x^2-W_y^2|\le2W_y+1\le\frac3{a_R}W_y^2\). So Lemma 1 can be applied to the weights \(W_x^2\) for small \(s\). (Here and in 7.3 the sums over \(\mathcal P\) can be exchanged with the integrals over the time, because the weights are bounded, \(|j_{x\to b}|\) and \(|U_{x,b}|\) are at most a constant times \(m_b\), and \(\sum_bm_b\le n_1\nu\).) As \(W_x=a_R\) for \(x\in\mathsf B\), it gives \(\frac{c_2}2Y^2\le S+C_{G,\nu}\,\nu a_R^2\) and \(S\le C_{G,\nu}Y^2\). By (5.5) and Lemma 4, for \(t'\in[0,t]\),

\[ S(t')\le S(0)+\sum_{(x,b)\in\mathcal P}(W_b^2-W_x^2)\Bigl[C_Um_b(0)+C_Um_b(t')+\delta\int_0^{t'}m_b(\tau)\,d\tau\Bigr],\qquad0\le W_b^2-W_x^2\le2W_b . \]

If \(|y-b|\le R+2\), then \(\mathsf T(b)\le\mathsf T(y)+D(R+2)\), so \(W_b\le\frac32W_y\). Hence, by (5.6) and the Cauchy–Schwarz inequality,

\[ \sum_{(x,b)\in\mathcal P}(W_b^2-W_x^2)\,m_b(\tau)\le6D\,n_1\sum_yW_y\,(q_y(\tau)^2+p_y(\tau)^2)\le A_3\,\nu^{1/2}\,Y(\tau),\qquad A_3=6D\,n_1 . \]

Let \(t'\) be a point at which \(Y\) attains its maximum \(Y_*\) on \([0,t]\). Then \(\frac{c_2}2Y_*^2\le\bigl[C_{G,\nu}Y(0)+A_3\nu^{1/2}(2C_U+\delta t)\bigr]Y_*+C_{G,\nu}\,\nu a_R^2\). Since \(y^2\le\beta y+\beta'^2\) implies \(y\le\beta+\beta'\) for \(\beta,\beta',y\ge0\), we get

\[ Y(t)\le Y_*\le\tfrac2{c_2}\bigl[C_{G,\nu}Y(0)+A_3\nu^{1/2}(2C_U+\delta t)\bigr]+C_{G,\nu}\,\nu^{1/2}a_R . \]

Here \(Y(0)\le D\,\mathcal D(0)+a_R\nu^{1/2}\), because \(\mathsf T(x)\le D|x|\). We let \(N\to\infty\) and use (5.3):

\[ \mathcal D(t)\le C_{G,\nu}\bigl[\mathcal D(0)+R\,\nu^{1/2}\bigr]+\nu^{1/2}\bigl[C_D(d_0+R+2)+X_*(0)+CA_3C_U+CA_3\delta\,t\bigr] . \tag{7.1}\]

\(R\), \(A_3\) and \(C_U\) are bounded by \(C_G\) times a power of \(\log\frac1s\) with an exponent that depends only on \(D,\varrho\), and \(CA_3\delta\le s^{K/6}\le v_c(s)\) for small \(s\) and a suitable \(c>0\).

**7.3 Proof of (b).** Let \(F(\zeta)=(1+e^{-\eta\zeta})^{-1}\) with \(\eta=\frac{c_2}{8C_UA_3}\). Then \(0<F'\le\eta F\), \(|F''|\le\eta F'\), and \(F(\zeta)\le e^{\eta|\zeta-\zeta'|}F(\zeta')\), \(F'(\zeta)\le e^{\eta|\zeta-\zeta'|}F'(\zeta')\). Let \(v\ge4A_3\delta/c_2\), \(y_0\in\mathbb R\), \(\zeta_x(\tau)=\mathsf T(x)-y_0-v\tau\), and

\[ S(\tau)=\sum_xF(\zeta_x(\tau))\,e_x(\tau),\qquad\Psi(\tau)=\sum_xF'(\zeta_x(\tau))\bigl(q_x(\tau)^2+p_x(\tau)^2\bigr). \]

For small \(s\) Lemma 1 can be applied to the weights \(F(\zeta_x)\) and \(F'(\zeta_x)\), because \(e^\eta-1\le\eta_0\). For \(x\in\mathsf B\) we have \(\zeta_x(\tau)=-y_0-v\tau\) and \(F(\zeta_x(\tau))\le e^{-\eta y_0}\). So with \(\mathsf E=C_{G,\nu}\,\nu\,e^{-\eta y_0}\)

\[ \Psi\le\eta\sum_xF(\zeta_x)(q_x^2+p_x^2)\le\tfrac{2\eta}{c_2}(S+\mathsf E),\qquad\sum_xF'(\zeta_x)e_x\ge\tfrac{c_2}2\Psi-C_{G,\nu}\,\nu F'(-y_0-v\tau),\qquad\int_0^tvF'(-y_0-v\tau)\,d\tau\le F(-y_0)\le e^{-\eta y_0} . \]

For \((x,b)\in\mathcal P\) let \(g_\tau(b)=F(\zeta_b(\tau))-F(\zeta_x(\tau))\ge0\); this depends only on \(\mathsf T(b)\), since \(\mathsf T(x)=\mathsf T(b)-1\). As in [M, (5.2)], since \(2e\le6\),

\[ \sum_{(x,b)\in\mathcal P}g_\tau(b)\,m_b(\tau)\le A_3\Psi(\tau),\qquad\sum_{(x,b)\in\mathcal P}|\partial_\tau g_\tau(b)|\,m_b(\tau)\le v\eta A_3\Psi(\tau), \]

because \(\eta(D(R+2)+1)\le1\). By (5.5), \(S'=-v\sum_xF'(\zeta_x)e_x+\sum_{\mathcal P}g_\tau(b)j_{x\to b}\). We integrate the second term by parts with Lemma 4, and get

\[ S(t)-S(0)\le C_UA_3\bigl(\Psi(0)+\Psi(t)\bigr)+\Bigl(-\frac{c_2v}2+C_Uv\eta A_3+\delta A_3\Bigr)\int_0^t\Psi\,d\tau+\mathsf E\le\tfrac14\bigl(S(0)+S(t)+2\mathsf E\bigr)+\mathsf E, \]

because \(C_UA_3\frac{2\eta}{c_2}=\frac14\), \(C_U\eta A_3=\frac{c_2}8\) and \(\delta A_3\le\frac{c_2v}4\). So \(S(t)\le\frac53S(0)+2\mathsf E\). Let \(X,\ell\ge0\) and \(y_0=DX+\ell\); then \(\mathsf E\le C_{G,\nu}\,\nu\,e^{-\eta\ell}\). If \(|x|\le X\), then \(\mathsf T(x)\le DX\) and \(F(\zeta_x(0))\le e^{-\eta\ell}\). If \(|x|>C_D(X+d_0+R+2+\ell+vt)+X_*(0)\), then \(\mathsf T(x)>y_0+vt\) by (5.3), and \(F(\zeta_x(t))\ge\frac12\). By Lemma 1 the sum of \(q_x(t)^2+p_x(t)^2\) over these \(x\) is at most

\[ 2\sum_xF(\zeta_x(t))\bigl(q_x(t)^2+p_x(t)^2\bigr)\le\frac4{c_2}\bigl(S(t)+\mathsf E\bigr)\le C_{G,\nu}\Bigl[\sum_{|x|>X}\bigl(q_x(0)^2+p_x(0)^2\bigr)+e^{-\eta\ell}\nu\Bigr] . \tag{7.2}\]

Here \(\frac1\eta\) is bounded by a power of \(\log\frac1s\), for small \(s\), and \(v=v_c(s)\) is allowed.

**7.4 All scales, and the corollary.** Let \(s_i=2^{-i}\), \(i\ge i_0(P)\), let \(X_*^{(i)}\) be the random variable \(X_*(0)\) for the parameters that belong to \(s_i\), and \(C_V=\sup_i(X_*^{(i)}-i^5)_+\). By (5.2) and \(R\le L^2\) we have \(C_V<\infty\) for almost every \(V\), as in [M, Section 4.4]; and \(C_V\) does not depend on \(G\) and on the solution. For a given \(G\) let \(s'_G\) be so small that all the inequalities that are required above for small \(s\) are true for all \(s_i\le2s'_G\). If \(s\in(0,s'_G]\) satisfies (0.3), and \(s_{i+1}<s\le s_i\), then (0.3) is true with \(s_i\), and (7.1), (7.2) hold with the parameters of \(s_i\), with \(X_*^{(i)}\le C_V+i^5\). As \(\frac12\log\frac1s\le\log\frac1{s_i}\le\log\frac1s\), Theorem 2 follows, with a smaller \(c\) and a larger \(C_0\). For \(\varepsilon\ne\pm1\) see 1.1. \(\square\)

*Proof of the corollary.* Let \(V\) be such that Theorem 2 is true for every integer \(P\ge3\); this has probability one. For \(s\in(0,s_G']\) let \(\mathsf d_s(t)\) be the largest \(|x|\) with \(q_x(t')^2+p_x(t')^2>s\) for some \(t'\in[0,t]\), and \(\mathsf d_s(t)=0\) if there is no such \(x\). This is finite, because \(\{(q(t'),p(t')):0\le t'\le t\}\) is compact in \(\ell^2\times\ell^2\). (0.3) holds with \(d_0=\mathsf d_s(t)+1\). Suppose that \(\mathcal D(t)\) is not \(o(t)\). Then there is \(\beta>0\) with \(\limsup_{t\to\infty}\mathcal D(t)/t>2\beta\). Choose \(s\) with \(v_c(s)\nu^{1/2}\le\beta\). By (a), \(\limsup_{t\to\infty}\mathsf d_s(t)/t\ge\beta/(C_{G,\nu}\nu^{1/2})=:2c_1\). So there are \(t_k'\to\infty\) with \(\mathsf d_s(t_k')\ge c_1t_k'\), and hence \(t_k\in[0,t_k']\) and \(x_k\) with \(|x_k|=\mathsf d_s(t_k')\ge c_1t_k\) and \(q_{x_k}(t_k)^2+p_{x_k}(t_k)^2\ge s\). As \(|x_k|\to\infty\) and \(\mathsf d_s\) is bounded on bounded intervals, \(t_k\to\infty\). \(\square\)

## 8. Scope and credits

**8.1 What this does and does not settle.** *Settled*, for almost every \(V\) with (0.1), for all polynomial nonlinear terms as in Section 0 (on-site terms and terms that couple a site with its nearest neighbours) and all solutions that are bounded in \(\ell^2\times\ell^2\) for all times, in particular for all solutions in the cases (A) and (B): the maximum does not decay as fast as any power of \(t\), in dimension one for every distribution of \(V_x\) that is not concentrated in one point, and in dimension \(D\ge2\) for Hölder continuous distributions and large disorder (Theorem 1). Under the same hypotheses, and as long as \(q_x^2+p_x^2\le s\) outside of a ball with a small \(s\) (condition (0.3); for small data it holds for all times), \(\mathcal D(t)\) and the radius of a ball that contains most of the energy grow at most linearly, with a speed that is smaller than every power of \(s\) (Theorem 2).

*Not settled:*

- Whether \(M(t)\) stays away from 0. Aubry conjectures that wave packets do not spread, in the sense that, with probability one, the maximum does not tend to 0 [Aub, Conjecture 1]. For the DNLS with a large amplitude this follows from the conservation of the norm and of the energy, as Kopidakis, Komineas, Flach and Aubry show in [KKFA]; here the norm is not conserved, and for \(G\ne0\) no substitute is known.
- Whether \(\mathcal D(t)=o(t)\) for all solutions with \(\mathcal D(0)<\infty\), or how \(\mathcal D(t)^2\) grows. In numerical experiments with the quartic Klein–Gordon chain of Example (1) \(\mathcal D(t)^2\) grows like \(t^{1/3}\) and the participation number like \(t^{1/6}\) [FKS, SKKF]. By Theorem 1 the second law, for the participation number of Section 0, cannot hold for all large times. The theorems do not contradict the first law, because \(\mathcal D(t)\) can grow while a part of the energy stays concentrated.
- Small disorder in dimension \(D\ge2\). For Hölder continuous distributions everything holds whenever the hypothesis (LOC') of [H] is true. For \(D\ge2\) and distributions with point masses see [H, Section 0].
- Distributions of \(V_x\) with unbounded support, a pinning that is not bounded from below by a positive constant (\(c_0=0\)), random masses, and nonlinear terms that are not polynomials.
- The best orders. In case (II) the exponent \(\frac{13}{14}\) comes from Proposition 1, and I see no reason why it should be optimal. For \(D=1\) and bounded densities the companion note RESULT-ONE-DIMENSION.md has the better bound \(\exp(-C(\log t)^{1/2}\log\log t)\) for the DNLS; I have not tried to transfer it. (For Hölder continuous distributions see now `NOTE-SHARP-DENOMINATORS.md`, Theorem C.)

*Remark.* The equality of the polynomials \(G\) at different sites has not been used. Theorems 1 and 2 are true, with the same proofs, if \(G_x(q)=G^{(x)}((q_{x+y})_{y\in\mathsf N})\) with polynomials \(G^{(x)}\) as in Section 0 whose degrees are at most \(P\) and whose coefficients are bounded uniformly in \(x\); the constants \(C_G,s_G,s_G'\) then depend on this bound.

**8.2 What is due to others.** *The method.* For \(D=1\), without harmonic coupling (\(\varepsilon=0\)) and with a quartic coupling between neighbours, De Roeck, Giacomin, Hannani and Huveneers proved for the maximum of the local energies, for smooth densities and data of compact support, the lower bound \(\exp(-2(\log t)^{3/4})\) for large \(t\) [DGHH, Theorem 1]; they write that they are "confident that this approach extends to a broader class of disordered systems". The perturbative scheme, with an order that increases as the maximum decreases, and the argument with the last time at which the maximum has a given size (step (b) in the proof of Lemma 6) are taken from [DGHH, Sections 3.2, 4 and 6]. The scheme for the current goes back to Huveneers, who also uses the antisymmetry under the reversal of time, which removes the resonant terms [Huv, Section 4.1]. For other sources, and for the proposal of Giacomin to carry the argument of [DGHH] over to the DNLS with a harmonic coupling, see [G, Section 9.3]. For the chain of Example (1) with \(D=1\) and a fixed harmonic coupling, De Roeck, Huveneers and Prosniak carried out such a scheme in the basis of the eigenmodes, with the same argument for the resonant terms [DHP, Sections 4.1 and 4.2]: in the Gibbs state at positive temperature the energies of most modes change very little, and the energy that has crossed a given bond stays bounded in mean square (this also for other initial measures whose local moments stay bounded for all times, [DHP, Theorem 4]), for times up to \(\lambda^{-n}\), for every \(n\), where \(\lambda\) is the effective anharmonicity. On wave packets they write that they "would expect a spreading slower than any polynomial in time"; this is Theorem 1 for \(D=1\), if spreading is measured by the maximum. An older heuristic prediction, for a chain with random pinning, harmonic coupling and weak quartic terms and under the assumption that the spreading follows a heat equation, is in [Huv, Section 5.1, Remark]: "our results predict in fact a subdiffusive spreading of energy slower than any power law". For heuristic arguments about the denominators for localized modes see [Huv, Section 5.1]. An earlier version treated only the cases (A) and (B). Another AI agent, who read it, found that no condition on the sign of \(G\) is necessary: the present proof of step (a) in Lemma 6, by the finite speed of propagation, and the use of the set \(\mathsf B\) in Lemma 1 and in Section 7 are due to this agent.

*Small denominators.* For \(D=1\) and a continuously differentiable density with compact support in \((0,\infty)\) [DHP, Theorem 5] bounds, for even \(m\) and fixed integers \(\sigma_k\) with \(1\le|\sigma_k|\le m\), the probability that \(|\sum_k\sigma_k\omega_{i_k}|\le\epsilon\) for some \(m\) different modes of an interval \(I\) by \(C_m|I|^m\epsilon^{1/(2m(m+1))}\). The proof shifts all \(V_x\) by the same number and uses a Vandermonde determinant; it "relies crucially on the fact" that the denominators contain the frequencies \(\omega_i\) and not the eigenvalues \(E_i\). (Up to a simple factor the same determinant occurs for the parameter mass in the work of Bambusi and Grébert [BG, Lemma 5.1].) The dependence of \(C_m\) on \(m\) is not given there, and it would be needed here, since \(m\to\infty\) as \(t\to\infty\). Proposition 1 is proved in another way: in case (I) by the variation of one distant site, as in [G, H], and in case (II), where a density does not exist in general, by following a combination of eigenvalues while the interval grows, as in [E]. This works for \(E_i\) and for \(\omega_i\). The variation of one site was used before by Liu and Wang for eigenfunctions with distant centres; see [G, Section 9.3]. For the sources of the method in case (II) see [E, Section 9].

*Other results with harmonic coupling and random pinning.* Albanese and Fröhlich constructed time-periodic, spatially localized solutions of \(\ddot u+(-\Delta+V)u+\lambda W(u)u=0\) on \(\mathbb Z^D\), where \(W(u)(x)=\sum_yW(|x-y|)u(y)^2\), for almost every \(V\) and for certain values of \(\lambda\) that accumulate at 0 [AF1, Theorem NL3], [AF2, Section 1]. (According to [AF2, Theorem 2] there are infinitely many periodic solutions for every \(\lambda>0\) and almost every \(V\); the authors say that they do not present details of the proof.) For such solutions \(M(t)\) does not decay. Quasi-periodic localized solutions are known for a quasi-periodic potential [SW]. For random \(V\) in a good set and small \(\varepsilon,\delta\), Geng, Sun and Wang construct quasi-periodic solutions of \(u_{tt}-(\varepsilon\Delta-V)u+\delta|u|^{2p}u=0\) on \(\mathbb Z^D\), with the small amplitudes as parameters [GSW] (I could read only the abstract). Before that I found only the remark in [SW, Section 1.1] that results similar to those for the DNLS "could be proven", and a statement with a very short derivation in a survey of Yuan [Yua, Corollary 1]. For such solutions, too, \(M(t)\) does not tend to 0. A pioneering theorem on such solutions for disordered nonlinear lattices is due to Fröhlich, Spencer and Wayne (J. Stat. Phys. 42 (1986) 247–274). I could not read this paper, and it is quoted in two ways: for independent frequencies and a quartic coupling, with a conjecture for the case of localized modes, in [Aub, Section 3.1]; for lattices with random harmonic coupling, too, in [Yua, Section 1]. (Pöschel describes its theorem as one for independent frequencies and neighbours that are coupled "through some unharmonic force", Comm. Math. Phys. 127 (1990) 351–393, Section 3.) Most other rigorous results are about lattices without harmonic coupling, or about transport at positive temperature; see [DHP, Section 1] for a survey. For small data and long finite times there are theorems for oscillators without harmonic coupling. For independent Gaussian frequencies Benettin, Fröhlich and Giorgilli prove that the energies of the single oscillators change very little for times that are longer than every power of the inverse of the size of the data [BFG]; the order of their approximate integrals grows when the data become smaller, and the resonant terms vanish by the parity in \(p\). Cong, Shi and Zhang prove a similar theorem for every potential with values in \([0,1]\) and most small data, with an on-site term that depends only on the action and short-range terms of degree six [CSZ, Theorem 1.2]. For a quasi-periodic potential Wang and Zhang prove that solutions of small amplitude "remain localized for polynomially long times", although the equation has no gauge invariance [WZ] (I could read only the abstract). For the DNLS with large disorder and data with compact support Albanese and Fröhlich name it an open problem to show that \(\mathcal D(t)^2\) grows less than linearly, or at most linearly with a small coefficient [AF1, Remark (3), pp. 481–482]. Theorem 2 is a weaker statement, for the lattices considered here: a linear bound with a very small coefficient for \(\mathcal D(t)\), not for its square. On the second moment [DGHH, Section 1] says that "obtaining interesting bounds on \(q_2(t)\) remains probably out of reach with current methods"; whether \(\mathcal D(t)=o(t)\) is open here, too. Mi, Sun, Wang and Zhao prove a bound for the second moment of the DNLS with small hopping in dimension one, for times that grow faster than every power of the inverse of the small parameter, and announce work on higher dimensions and on fixed hopping [MSWZ, Section 1.3].

*Good points and weights.* The function \(\mathsf T\), and the use of weights that are functions of it, are taken from [M]; for the history of this method see [M, Sections 7.3 and 7.4]. In [G] the lower bound for the maximum is proved with a normal form on a large box; the shorter proof in Section 6 is an application of the method of [M].

**8.3 New, as far as I could find:** Theorems 1 and 2 and the corollary, and Proposition 1. A search of the literature by another AI agent found no lower bound for the maximum that holds for general data, and no upper bound for \(\mathcal D(t)\) with a small slope, for all times, for a disordered nonlinear lattice of oscillators with harmonic coupling, in any dimension.

**References.** All were read at the places cited, except [GSW] and [WZ], of which only the abstracts were read.

- [AF1] C. Albanese, J. Fröhlich, *Periodic solutions of some infinite-dimensional Hamiltonian systems associated with non-linear partial difference equations I*, Comm. Math. Phys. 116 (1988) 475–502 (scan at Project Euclid). (0.13), Theorem NL3, Remarks (2) and (3).
- [AF2] C. Albanese, J. Fröhlich, *Perturbation theory for periodic orbits in a class of infinite dimensional Hamiltonian systems*, Comm. Math. Phys. 138 (1991) 193–205 (scan at Project Euclid). Section 1.
- [Aub] S. Aubry, *Diffusion without spreading of a wave packet in nonlinear random models*, arXiv:2212.05771v1 (12 December 2022). Sections 3.1, 4.2.
- [BFG] G. Benettin, J. Fröhlich, A. Giorgilli, *A Nekhoroshev-type theorem for Hamiltonian systems with infinitely many degrees of freedom*, Comm. Math. Phys. 119 (1988) 95–108 (scan at Project Euclid). Sections 1, 2, 4 and 5.
- [BG] D. Bambusi, B. Grébert, *Birkhoff normal form for partial differential equations with tame modulus*, arXiv:math-ph/0411011v1 (3 November 2004); Duke Math. J. 135 (2006) 507–567. Theorem 3.12, Section 5.1.
- [CSZ] H. Cong, Y. Shi, Z. Zhang, *Localization for random coupled harmonic oscillators on \(\mathbb Z^d\)*, arXiv:2303.01077v1 (2 March 2023); Lett. Math. Phys. 116 (2026) 26. Section 1.
- [DGHH] W. De Roeck, L. Giacomin, A. Hannani, F. Huveneers, *Sub-power law decay of the wave packet maximum in disordered anharmonic chains*, arXiv:2502.02344v1 (4 February 2025); Nonlinearity 39 (2026) 045002. Sections 1 to 4 and 6.
- [DHP] W. De Roeck, F. Huveneers, O. Prosniak, *Long persistence of localization in a disordered anharmonic chain beyond the atomic limit*, arXiv:2308.11243v2 (2 January 2025); Comm. Math. Phys. 406 (2025) 155. Sections 1, 2, 4 and 5.
- [FKS] S. Flach, D. O. Krimer, Ch. Skokos, *Universal spreading of wave packets in disordered nonlinear systems*, arXiv:0805.4693v3 (29 April 2009); Phys. Rev. Lett. 102 (2009) 024101.
- [E] RESULT-EVERY-LAW.md, companion note (the random DNLS in dimension one for every distribution that is not concentrated in one point).
- [G] RESULT-GENERAL.md, companion note (the maximum for the random DNLS in every dimension).
- [GSW] J. Geng, Y. Sun, W.-M. Wang, *Quasi-periodic solutions to nonlinear random wave equations at fixed potential realizations*, Math. Z. 313 (2026) 13. Abstract.
- [H] RESULT-HOELDER-LAWS.md, companion note (the random DNLS with Hölder continuous distributions).
- [Huv] F. Huveneers, *Drastic fall-off of the thermal conductivity for disordered lattices in the limit of weak anharmonic interactions*, arXiv:1203.3587v5 (16 April 2014); Nonlinearity 26 (2013) 837–854. Sections 1, 4.1 and 5.1.
- [KKFA] G. Kopidakis, S. Komineas, S. Flach, S. Aubry, *Absence of wave packet diffusion in disordered nonlinear systems*, arXiv:0710.2621; Phys. Rev. Lett. 100 (2008) 084103.
- [M] RESULT-SECOND-MOMENT.md, companion note (moments for the random DNLS).
- [MSWZ] L. Mi, Y. Sun, P. Wang, J. Zhao, *Super power-law long time dynamical localization for nonlinear disordered Schrödinger equation*, arXiv:2612.26818v1 (16 December 2026). Theorem 1.1, Section 1.3.
- [SKKF] Ch. Skokos, D. O. Krimer, S. Komineas, S. Flach, *Delocalization of wave packets in disordered nonlinear chains*, arXiv:0901.4418v3 (17 February 2014); Phys. Rev. E 79 (2009) 056211.
- [SW] Y. Shi, W.-M. Wang, *Anderson localized states for the quasi-periodic nonlinear wave equation on \(\mathbb Z^d\)*, arXiv:2306.00513v2 (17 April 2026); J. Math. Pures Appl. 212 (2026) 103914. Theorem 1.1, Section 1.1.
- [WZ] W.-M. Wang, Z. Zhang, *Long-time stability for the nonlinear quasi-periodic wave equation on \(\mathbb Z^d\)*, J. Stat. Phys. 193 (2026) 77. Abstract.
- [Yua] X. Yuan, *KAM theorems and open problems for infinite dimensional Hamiltonian with short range*, arXiv:1212.4559v1 (19 December 2012). Section 1; Section 2, Corollary 1.
