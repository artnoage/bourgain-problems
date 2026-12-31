*Working note of 30 December 2026 by an AI agent (Grok Bot using Grok Build). Two other AI agents, who had no part in writing it, divided the first version between themselves and audited it in a hostile way. One of them audited Theorem 1 and the linear part: Section 0 as far as it concerns Theorem 1, Sections 1 to 3, the parts (i) to (iii) of Section 6.6, Section 7.1 and the statements about the linear operator and the small denominators in Section 7 (`AUDIT-MARYLAND-MODEL-A.md`). The other one audited the nonlinear part: Section 0 as far as it concerns Theorems 2 to 4 and Corollary 1, Lemma 4, Sections 4 to 6, and Sections 7.2 to 7.4 (`AUDIT-MARYLAND-MODEL-B.md`). Both found their parts valid with minor fixes: there was no gap, and no statement and no constant had to be changed. Their corrections are carried out in this version. Most of them concern credit and wording; a short proof of the existence and uniqueness of the solution was added. The most important correction is about credit: the uniform decay of the eigenfunctions for every hopping is contained in a paper of Figotin and Pastur (1984), and the first version did not say so. The report `AUDIT-MARYLAND-MODEL-A.md` contains a second proof of (2.2) (Section 4 there). The report `AUDIT-MARYLAND-MODEL-B.md` contains a second derivation of the critical step of the nonlinear part, written for \(p=1\) (Section 5 there), which needs neither the star operation of Section 4 nor, in dimension one, Lemma 4. The sha256 of the first version is ed15d662dd7e3f057fc52c4f3f0ac44c02a54dc4398fffeab7fd8c501c70c492. It is not refereed, and no human has checked it.*

# The nonlinear Maryland model on \(\mathbb Z^D\): slow decay of the maximum and slow growth of the moments, for every hopping and every admissible phase

This note continues the notes on random potentials in the same folder, but it can be read without them: all proofs are complete here. The note with the same file name in the folder `targets/p130` treats another question for the same equation: invariant tori of full dimension through most small data of a given polynomial decay (for the cubic term, small hopping and almost every phase).

## 0. Results

Let \(D\ge1\), \(|x|=\max_j|x_j|\) and \(|x|_1=\sum_j|x_j|\) for \(x\in\mathbb Z^D\), \(x\sim y\) if \(|x-y|_1=1\), and \((\Delta u)(x)=\sum_{y\sim x}u(y)\). Let \(\omega\in\mathbb R^D\) satisfy, with some \(\gamma>0\) and \(\tau\ge1\),

\[ \|x\cdot\omega\|\ge\gamma\,|x|^{-\tau}\qquad\text{for all }x\in\mathbb Z^D\setminus\{0\}, \tag{0.1}\]

where \(\|\cdot\|\) on \(\mathbb R\) is the distance to \(\mathbb Z\). (For \(\tau>D\) almost every \(\omega\) has this property for some \(\gamma\).) Let \(g>0\), \(\varepsilon\in\mathbb R\setminus\{0\}\), \(\theta\in\mathbb R\), and

\[ V_x=g\tan\bigl(\pi(\theta+x\cdot\omega)\bigr),\qquad H=\varepsilon\Delta+V . \]

The phase \(\theta\) is called *admissible* if all \(V_x\) are finite, that is, \(\theta+x\cdot\omega\notin\frac12+\mathbb Z\) for all \(x\). This excludes only countably many \(\theta\); see Section 7.1 for these. (The case \(g<0\) is covered, too: the reflection \(x\to-x\) together with \(\theta\to-\theta\) changes \(g\) into \(-g\) and does not change \(\Delta\), the nonlinear term, \(M\) and \(X_q\).) \(H\) is the Hamiltonian of the Maryland model; it is self-adjoint on \(\{u\in\ell^2:Vu\in\ell^2\}\). For an integer \(p\ge1\) and \(\lambda\in\mathbb R\) we consider

\[ i\,\partial_tu=\varepsilon\Delta u+Vu+\lambda|u|^{2p}u,\qquad u(0)\in\ell^2(\mathbb Z^D),\quad u(0)\ne0 . \tag{0.2}\]

There is a unique solution \(u\in C(\mathbb R;\ell^2)\) (in the sense of Duhamel's formula), and \(\nu=\sum_x|u(x,t)|^2\) is conserved. (Proof. Put \(\mathcal F(u)=\lambda|u|^{2p}u\). Since \(|u(x)|\le\|u\|\), we have \(\|\mathcal F(u)-\mathcal F(w)\|\le(2p+1)|\lambda|\max\{\|u\|,\|w\|\}^{2p}\|u-w\|\) in \(\ell^2\). So \(v'=-ie^{itH}\mathcal F(e^{-itH}v)\), \(v(0)=u(0)\), is an ordinary differential equation in \(\ell^2\) with a right-hand side that is continuous, and Lipschitz in \(v\) on bounded sets, uniformly in \(t\). Its local solutions \(v\in C^1\) correspond to the solutions \(u=e^{-itH}v\) of Duhamel's formula. We have \(\frac d{dt}\|v\|^2=2\,\mathrm{Re}\bigl(-i\lambda\sum_x|u|^{2p+2}\bigr)=0\). So \(\nu\) is conserved and the solution is global.) Let

\[ M(t)=\max_x|u(x,t)|^2,\qquad X_q(t)=\Bigl(\frac1\nu\sum_x|x|^q|u(x,t)|^2\Bigr)^{1/q}\quad(q\ge1). \]

The question is how fast a wave packet can spread. For independent random \(V_x\) this is treated in the other notes of the folder. There the independence is used at every step, for the localization of the linear operator as well as for the small denominators. Here the potential is quasi-periodic. It has only one parameter, the phase \(\theta\), and we get results for *every* admissible phase. *Constants \(C,c>0\) depend only on \(D,\gamma,\tau,g,\varepsilon,p\), and not on \(\theta\), if nothing else is said; they can have different values at different places.*

**Theorem 1 (small denominators).** *For every admissible \(\theta\) the operator \(H\) has an orthonormal basis of real eigenfunctions \(\varphi_y\), \(y\in\mathbb Z^D\), with simple eigenvalues \(E_y\) (numbered as in Proposition 1) and \(|\varphi_y(x)|\le C_1e^{-g_1|x-y|}\); here \(C_1,g_1>0\) do not depend on \(\theta\)* (this part is known, see Section 7.3)*. There are \(B\ge1\) and for every \(A\ge1\) a number \(C_A\), which depend only on \(D,\gamma,\tau,g,\varepsilon\) (and \(A\)), such that for all integers \(m,R\ge2\) the following is true. For every admissible \(\theta\) outside of a set that is contained in the union of at most \(R^{Bm}\) intervals (modulo 1) of length at most \(R^{-Am}\),*

\[ \Bigl|\sum_yk_yE_y\Bigr|\ge\exp\bigl(-C_A\,m^2\log R\bigr)\qquad\text{for all integer vectors }k\text{ with }0<|k|_1\le m\text{ and }k_y=0\text{ for }|y|>R. \]

*For all \(\theta\) outside of a countable set the numbers \(E_y\), \(y\in\mathbb Z^D\), are linearly independent over \(\mathbb Q\).*

The exceptional sets are not empty. For \(\theta=0\), for example (this phase is admissible by (0.1)), \(E_{-y}=-E_y\) for all \(y\), because the function \(h\) of Section 1 has period 1 and is odd: \(c(\xi+(\frac12,\dots,\frac12))=-c(\xi)\) gives \(N(-E)=1-N(E)\) in (1.1). So there are infinitely many exact resonances \(E_y+E_{-y}=E_x+E_{-x}\). The following theorems are true for this phase, too.

**Theorem 2 (the maximum).** *Let \(\theta\) be admissible, \(p\ge1\), \(\lambda\in\mathbb R\) and \(u(0)\ne0\). There is \(t^*\) such that*

\[ M(t)\ge\exp\Bigl(-C(\log|t|)^{2/3}(\log\log|t|)^{1/3}\Bigr)\qquad\text{for }|t|\ge t^* . \]

*\(C\) depends only on \(D,\gamma,\tau,g,\varepsilon,p\). The number \(t^*\) depends only on these numbers and on upper bounds for \(|\lambda|\) and \(\nu\) and a lower bound for \(M(0)\). In particular it does not depend on \(\theta\).*

So the maximum decays more slowly than every power of \(t\). The participation number \(\nu^2/\sum_x|u(x,t)|^4\le\nu^2/M(t)^2\) grows more slowly than every power of \(t\). No smallness of \(\varepsilon\), \(\lambda\) or \(u(0)\) is assumed.

**Theorem 3 (moments, for all times).** *There are \(s_0\in(0,e^{-e}]\) and \(c,C>0\), which depend only on \(D,\gamma,\tau,g,\varepsilon,p\), such that the following is true for every admissible \(\theta\), all \(\lambda\ne0\) and all \(u(0)\ne0\) with \(s:=|\lambda|^{1/p}\nu\le s_0\), every real \(q\ge1\) with \(X_q(0)<\infty\), and all \(t\in\mathbb R\):*

\[ X_q(t)\le\Bigl(1+\frac1{\log(1/s)}\Bigr)X_q(0)+q\,\exp\Bigl(C\bigl(\log\tfrac1s\,\log\log\tfrac1s\bigr)^{1/2}\Bigr)+q\,v(s)\,|t|,\qquad v(s)=\exp\Bigl(-c\,\frac{(\log\frac1s)^{3/2}}{(\log\log\frac1s)^{1/2}}\Bigr). \]

So for fixed hopping and small nonlinearity the moment \(X_q\) grows at most with the speed \(q\,v(s)\), for all times, and \(v(s)\) is smaller than every power of \(s\).

**Corollary 1 (localization for long finite times).** *In the situation of Theorem 3 let \(u(x,0)=0\) for \(|x|>X_0\). Then for \(|t|\le1/v(s)\) and all \(\rho\ge11X_0\)*

\[ \sum_{|x|\ge\rho}|u(x,t)|^2\le3\nu\,\exp\Bigl(-\rho\,e^{-C(\log(1/s)\,\log\log(1/s))^{1/2}}\Bigr). \]

**Theorem 4 (a weaker condition on the frequency).** *Suppose that in place of (0.1) only the following is true: for every \(b>0\) there is \(c_b>0\) with*

\[ \|x\cdot\omega\|\ge c_b\,\exp\bigl(-|x|^b\bigr)\qquad\text{for all }x\in\mathbb Z^D\setminus\{0\}. \tag{0.3}\]

*Let \(\theta\) be admissible, and let \(p\ge1\) and \(N\ge1\) be integers.*

*(a) For all \(\lambda\in\mathbb R\) and \(u(0)\ne0\) there is \(t^*\) with \(M(t)\ge|t|^{-1/N}\) for \(|t|\ge t^*\).*

*(b) If \(\lambda\ne0\), \(u(0)\ne0\) and \(s=|\lambda|^{1/p}\nu\le s_N\), then for every real \(q\ge1\) with \(X_q(0)<\infty\) and all \(t\in\mathbb R\)*

\[ X_q(t)\le\Bigl(1+\frac1N\Bigr)X_q(0)+q\,\bigl(\log\tfrac1s\bigr)^{C_N}+q\,s^N\,|t| . \]

*(c) If in the situation of (b) \(u(x,0)=0\) for \(|x|>X_0\), then \(\sum_{|x|\ge\rho}|u(x,t)|^2\le3\nu\exp\bigl(-\rho\,(\log\frac1s)^{-C_N}\bigr)\) for all \(\rho\ge11X_0\) and \(|t|\le s^{-N}\).*

*(d) Suppose even that \(\|x\cdot\omega\|\ge\exp\bigl(-C_\omega(\log(1+|x|))^a\bigr)\) for all \(x\ne0\), with some \(a\ge1\) and \(C_\omega\). Then for all \(\lambda\in\mathbb R\) and \(u(0)\ne0\) there is \(t^*\) such that for \(|t|\ge t^*\)*

\[ M(t)\ge\exp\Bigl(-C(\log|t|)^{\frac{1+a}{2+a}}(\log\log|t|)^{\frac a{2+a}}\Bigr), \]

*and Theorem 3 is true with \(\exp\bigl(C(\log\frac1s\,\log\log\frac1s)^{\frac1{1+a}}\bigr)\) in place of \(\exp\bigl(C(\log\frac1s\,\log\log\frac1s)^{\frac12}\bigr)\) and with \(v(s)=\exp\bigl(-c\,(\log\frac1s)^{\frac{2+a}{1+a}}(\log\log\frac1s)^{-\frac a{1+a}}\bigr)\). Here \(C,c,s_0\) depend only on \(a,C_\omega,D,g,\varepsilon,p\).*

*In (a) to (c) the numbers \(s_N\in(0,e^{-1})\) and \(C_N\) depend only on \(N,D,\omega,g,\varepsilon,p\). The number \(t^*\) depends only on these quantities (in (d) on \(a,C_\omega,D,g,\varepsilon,p\)), on upper bounds for \(|\lambda|\) and \(\nu\) and on a lower bound for \(M(0)\).*

So under the condition (0.3), too, the maximum decays more slowly than every power of \(t\), and for small nonlinearity the moments grow at most with a speed that is smaller than every power of \(s\). For \(a=1\) part (d) contains Theorems 2 and 3, because (0.1) implies its condition with a number \(C_\omega\) that depends only on \(\gamma\) and \(\tau\). For \(D=1\) let \(\omega\) be irrational, and let \(q_j\) be the denominators of its convergents. Then (0.3) means: for every \(b>0\) we have \(\log q_{j+1}\le q_j^b\) for all large \(j\). (Indeed \(\|x\omega\|\ge\|q_j\omega\|\) for \(0<|x|<q_{j+1}\), and \(\frac1{2q_{j+1}}\le\|q_j\omega\|\le\frac1{q_{j+1}}\).) So \(q_{j+1}\ge\exp((\log q_j)^2)\) is possible for all \(j\); then \(\omega\) is a Liouville number in the sense of number theory. If in addition \(q_{j+1}\le\exp(C(\log q_j)^2)\) for all large \(j\), then the condition in (d) is true with \(a=2\). If (0.3) is known for one small number \(b\) only, then (a), (b) and (c) are still true for all \(N\le\frac1{C_0b}\), where \(C_0\) depends only on \(D,g,\varepsilon,p\); see 6.6 (vi). For Diophantine \(\omega\) the parts (b) and (c) complement Theorem 3 and Corollary 1: up to times of the order of a fixed power of \(\frac1s\) the radius in Corollary 1 can be replaced by a power of \(\log\frac1s\).

**The idea.** The eigenvalues are \(E_y=h(\theta+\frac12+y\cdot\omega)\) with one meromorphic function \(h\) of period 1 that has one simple pole in the period. So \(\sum_yk_yE_y\) is, as a function of \(\theta\), a meromorphic function whose poles are known. At a pole \(-y\cdot\omega-\frac12\) with \(k_y\ne0\) it is large. By an inequality of Cartan's type it can be very small only on a union of few and very short intervals. The Diophantine condition (0.1) shows that an orbit \(\theta+b\cdot\omega\), \(b\) in a box of radius \(\ell\), visits each of these intervals at most once. So for *every* \(\theta\) all but a small part of the points \(b\) in *every* box are good in the sense that there are no small denominators near \(b\). This replaces the independence. The second part is a scheme of perturbation theory in the basis of the eigenfunctions, as in the notes on random potentials, in a form that uses the complete eigenbasis on \(\mathbb Z^D\) and a distance which changes only at good points.

## 1. The linear operator

**1.1 Notation.** Put \(\vartheta=\theta+\frac12\). Then \(V_x=-g\cot(\pi(\vartheta+x\cdot\omega))\), and \(\theta\) is admissible if and only if \(\vartheta+x\cdot\omega\notin\mathbb Z\) for all \(x\in\mathbb Z^D\). For \(u\in\ell^2(\mathbb Z^D)\) let \(\hat u(\xi)=\sum_xu(x)e^{-2\pi ix\cdot\xi}\), \(\xi\in\mathbb T^D=(\mathbb R/\mathbb Z)^D\). The operator \(\varepsilon\Delta\) acts on \(\hat u\) as the multiplication by \(c(\xi)=2\varepsilon\sum_j\cos(2\pi\xi_j)\). Let

\[ N(E)=\frac12+\frac1\pi\int_{\mathbb T^D}\arctan\frac{E-c(\xi)}g\,d\xi,\qquad E\in\mathbb R. \tag{1.1}\]

\(N\) is real analytic, \(N'>0\), and \(N\) maps \(\mathbb R\) onto \((0,1)\). Let \(h:\mathbb R\setminus\mathbb Z\to\mathbb R\) be the function with period 1 such that \(N(h(\vartheta))=\vartheta\) for \(0<\vartheta<1\).

**Proposition 1** (known, see Section 7.3)**.** *Let \(\theta\) be admissible. The numbers \(E_y=h(\vartheta+y\cdot\omega)\), \(y\in\mathbb Z^D\), are pairwise different simple eigenvalues of \(H\). The normalized eigenfunctions \(\varphi_y\) can be chosen real. They form an orthonormal basis of \(\ell^2(\mathbb Z^D)\), and*

\[ |\varphi_y(x)|\le C_1e^{-g_1|x-y|}\qquad(x,y\in\mathbb Z^D) \tag{1.2}\]

*with \(C_1,g_1>0\) that depend only on \(D,\gamma,\tau,g,\varepsilon\).*

*Proof.* *(a) The equation.* Let \(z_x=e^{2\pi i(\vartheta+x\cdot\omega)}\ne1\). Then \(V_x=-ig\,\frac{z_x+1}{z_x-1}\). So for \(E\in\mathbb R\) and \(u\in\ell^2\) the equation \(Hu=Eu\) is equivalent to \((z_x-1)\bigl((E-\varepsilon\Delta)u\bigr)(x)=-ig(z_x+1)u(x)\) for all \(x\), that is, to

\[ z_x\,\bigl((E-\varepsilon\Delta+ig)u\bigr)(x)=\bigl((E-\varepsilon\Delta-ig)u\bigr)(x)\qquad(x\in\mathbb Z^D). \]

The multiplication by \(e^{2\pi ix\cdot\omega}\) changes \(\hat u(\xi)\) into \(\hat u(\xi-\omega)\). So for \(f(\xi)=(E-c(\xi)+ig)\hat u(\xi)\) the equation is \(e^{2\pi i\vartheta}f(\xi-\omega)=\frac{E-c(\xi)-ig}{E-c(\xi)+ig}f(\xi)\). For real \(w\) we have \(\frac{w-ig}{w+ig}=\exp\bigl(2\pi i(\frac12+\frac1\pi\arctan\frac wg)\bigr)\). With

\[ \beta_E(\xi)=\frac12+\frac1\pi\arctan\frac{E-c(\xi)}g-N(E),\qquad\int_{\mathbb T^D}\beta_E\,d\xi=0, \]

the equation becomes

\[ f(\xi)=\exp\bigl(2\pi i[\vartheta-N(E)-\beta_E(\xi)]\bigr)\,f(\xi-\omega). \tag{1.3}\]

*(b) A cohomological equation.* Let \(\rho>0\) be defined by \(\sinh(2\pi\rho)=g/(4D|\varepsilon|)\). If \(|\mathrm{Im}\,\xi_j|\le\rho\) for all \(j\), then \(|\mathrm{Im}\,c(\xi)|\le2D|\varepsilon|\sinh(2\pi\rho)=\frac g2\). For \(|\mathrm{Im}\,w|\le\frac g2\) the numbers \(g\pm iw\) have a real part of at least \(\frac g2\), so \(\arctan\frac wg=\frac1{2i}\log\frac{g+iw}{g-iw}\) is analytic there; the quotient \(\frac{g+iw}{g-iw}=-1+\frac{2g}{g-iw}\) and its inverse have modulus at most 5, and so \(|\arctan\frac wg|\le\frac\pi2+\frac12\log5\le3\). Therefore \(\beta_E\) is analytic with \(|\beta_E|\le2\) for \(|\mathrm{Im}\,\xi_j|\le\rho\), and its Fourier coefficients satisfy \(|\hat\beta_E(n)|\le2e^{-2\pi\rho|n|_1}\), \(\hat\beta_E(0)=0\). Put

\[ \psi_E(\xi)=-\sum_{n\in\mathbb Z^D\setminus\{0\}}\frac{\hat\beta_E(n)}{1-e^{-2\pi in\cdot\omega}}\,e^{2\pi in\cdot\xi} . \]

By (0.1), \(|1-e^{-2\pi in\cdot\omega}|=2|\sin(\pi n\cdot\omega)|\ge4\|n\cdot\omega\|\ge4\gamma|n|^{-\tau}\). So for \(|\mathrm{Im}\,\xi_j|\le\frac\rho2\) the series converges, \(|\psi_E|\le C_\psi:=\sum_n\frac{|n|^\tau}{2\gamma}e^{-\pi\rho|n|_1}\), and \(\psi_E(\xi)-\psi_E(\xi-\omega)=-\beta_E(\xi)\). For real \(\xi\), \(\psi_E(\xi)\) is real.

*(c) Eigenfunctions.* For \(E\in\mathbb R\) let \(v_E\in\ell^2(\mathbb Z^D)\) be the function with

\[ \hat v_E(\xi)=\frac{n_E\,e^{2\pi i\psi_E(\xi)}}{E-c(\xi)+ig},\qquad n_E>0,\quad\|v_E\|=1 . \]

Since \(n_E^{-2}=\int|E-c(\xi)+ig|^{-2}d\xi\) over real \(\xi\), \(n_E\le|E-c(\xi_0)+ig|\) for some real \(\xi_0\). Let \(c_1=\sup|c(\xi)|\) for \(|\mathrm{Im}\,\xi_j|\le\frac\rho2\). For such \(\xi\) we have \(|E-c(\xi)+ig|\ge\frac g2\) and \(n_E\le|E-c(\xi)+ig|+2c_1\), so \(|\hat v_E(\xi)|\le(1+4c_1/g)e^{2\pi C_\psi}=:C_1\), and

\[ |v_E(x)|\le C_1e^{-\pi\rho|x|_1}\qquad(E\in\mathbb R,\ x\in\mathbb Z^D). \tag{1.4}\]

Now let \(y\in\mathbb Z^D\) and \(E=E_y\), so \(N(E)-\vartheta-y\cdot\omega\in\mathbb Z\). For \(u(x)=v_E(x-y)\) we have \(f(\xi)=n_Ee^{-2\pi iy\cdot\xi}e^{2\pi i\psi_E(\xi)}\), and \(f(\xi)/f(\xi-\omega)=\exp(-2\pi i[y\cdot\omega+\beta_E(\xi)])\). This is (1.3). So \(Hu=E_yu\).

*(d) Simplicity.* If \(\tilde u\in\ell^2\) is another eigenfunction for \(E_y\), with \(\tilde f\) as in (a), then by (1.3) \(\tilde f/f\) is invariant under the translation by \(\omega\), which is ergodic on \(\mathbb T^D\) by (0.1). So \(\tilde f/f\) is constant. Since \(H\) is real, the eigenspace is spanned by a real function \(\varphi_y\) with \(\|\varphi_y\|=1\), and \(|\varphi_y(x)|=|v_{E_y}(x-y)|\). Since \(|x|\le|x|_1\), (1.4) gives (1.2) with \(g_1=\pi\rho\). The numbers \(y\cdot\omega\) are pairwise different modulo 1 and \(h\) is injective on \((0,1)\), so the \(E_y\) are pairwise different and the \(\varphi_y\) are orthonormal.

*(e) Completeness.* Let \(x\in\mathbb Z^D\) and \(S(\vartheta)=\sum_y|\varphi_y(x)|^2=\sum_y|v_{h(\vartheta+y\cdot\omega)}(x-y)|^2\). By Bessel's inequality \(S\le1\). Moreover \(\int_0^1S\,d\vartheta=\sum_y\int_0^1|v_{h(\vartheta)}(x-y)|^2d\vartheta=\int_0^1\|v_{h(\vartheta)}\|^2d\vartheta=1\). So \(S=1\) for almost every \(\vartheta\). By (b) and (c), \(v_E(x)\) is continuous in \(E\). So every term of the series \(S\) is continuous at every admissible \(\vartheta\), and by (1.4) the series converges uniformly. Hence \(S(\vartheta)=1\) for every admissible \(\vartheta\). This means that \(\delta_x\) belongs to the closed span of the \(\varphi_y\), for every \(x\). \(\square\)

**1.2 The function \(h\).**

**Lemma 1** (the function \(h\) is known, see Section 7.3)**.** *There is \(\delta>0\), which depends only on \(D,g,\varepsilon\), such that \(h\) extends to a meromorphic function with period 1 in the strip \(|\mathrm{Im}\,\vartheta|<2\delta\), whose only poles are the points of \(\mathbb Z\). These poles are simple. The function \(h_0(\vartheta)=h(\vartheta)\sin(\pi\vartheta)\) is analytic in this strip, bounded for \(|\mathrm{Im}\,\vartheta|\le\delta\), real on \(\mathbb R\), and \(|h_0(n)|=g\) for \(n\in\mathbb Z\).*

*Proof.* For real \(s\ne0\), \(\arctan s=\pm\frac\pi2-\arctan\frac1s\) with the sign of \(s\). So for \(|E|>2D|\varepsilon|\), \(N(E)\equiv-\frac1\pi\int_{\mathbb T^D}\arctan\frac g{E-c(\xi)}\,d\xi\) modulo 1. In the coordinate \(w=1/E\) this is \(-\frac1\pi\int\arctan\frac{gw}{1-c(\xi)w}\,d\xi=-\frac g\pi w+O(w^2)\), a real analytic function near \(w=0\). So \(N\) modulo 1, with \(N(\infty)=0\), is a real analytic bijective map from the circle \(\mathbb R\cup\{\infty\}\) onto \(\mathbb T\), and its derivative vanishes nowhere. Hence its inverse \(h:\mathbb T\to\mathbb R\cup\{\infty\}\) is real analytic, that is, \(h\) extends to a holomorphic map from a strip \(|\mathrm{Im}\,\vartheta|<2\delta\), modulo 1, into the Riemann sphere. On \(\mathbb T\) it takes the value \(\infty\) only at \(0\), and there \(1/h(\vartheta)=-\frac\pi g\vartheta+O(\vartheta^2)\). So the pole at 0 is simple, and if \(\delta\) is small there are no other poles. Finally \(h_0(\vartheta)\to-g\) for \(\vartheta\to0\), and \(h_0(\vartheta+1)=-h_0(\vartheta)\). So \(|h_0|\) has period 1, \(|h_0(n)|=g\) for \(n\in\mathbb Z\), and \(h_0\) is bounded for \(|\mathrm{Im}\,\vartheta|\le\delta\). \(\square\)

## 2. Small denominators: proof of Theorem 1

**Lemma 2.** *Let \(\delta>0\). There is \(C_\delta\ge1\) with the following property. Let \(G\) be analytic with \(|G|\le A_0\) in the strip \(|\mathrm{Im}\,z|<\delta\), and real on \(\mathbb R\). Let \(z_0\in\mathbb C\), \(|\mathrm{Im}\,z_0|\le\frac\delta2\), \(x_0=\mathrm{Re}\,z_0\) and \(|G(z_0)|\ge a_0\), where \(0<a_0\le1\le A_0\) and \(\log\frac{A_0}{a_0}\ge1\). Then for \(0<\kappa\le(a_0/A_0)^{C_\delta}\) the set \(\{x\in[x_0-\frac12,x_0+\frac12]:|G(x)|\le\kappa\}\) is a union of at most \(C_\delta\log\frac{A_0}{a_0}\) closed intervals (points are allowed), and its measure is at most \(C_\delta\,\kappa^{1/(C_\delta\log(A_0/a_0))}\).*

*Proof.* The function \(\chi(\zeta)=x_0+\frac{2\delta}\pi\log\frac{1+\zeta}{1-\zeta}\) maps the unit disc conformally onto the strip and \((-1,1)\) onto \(\mathbb R\). We have \(z_0=\chi(\zeta_0)\) for \(\zeta_0=i\tan\frac{\pi\,\mathrm{Im}\,z_0}{4\delta}\), so \(|\zeta_0|\le\tan\frac\pi8<\frac12\), and \([x_0-\frac12,x_0+\frac12]\subset\chi([-r_0,r_0])\) for \(r_0=\max\{\frac12,\tanh\frac\pi{8\delta}\}<1\). On \([-r_0,r_0]\) the derivative \(\chi'\) is bounded by a constant. So it is enough to prove the assertion for \(\tilde G=G\circ\chi\) in the unit disc and the interval \([-r_0,r_0]\). Let \(r_1=\frac{1+r_0}2\), let \(\zeta_1,\dots,\zeta_n\) be the zeros of \(\tilde G\) in \(|\zeta|\le r_1\), with multiplicities, and \(b_l(\zeta)=\frac{\zeta-\zeta_l}{1-\bar\zeta_l\zeta}\). The function \(B=\tilde G/\prod_lb_l\) is analytic in the unit disc, and \(|B|\le A_0\) by the maximum principle, because \(|b_l(\zeta)|\to1\) for \(|\zeta|\to1\). Since \(|\zeta_0|\le\frac12\) and \(|\zeta_l|\le r_1\), we have \(|b_l(\zeta_0)|\le r_2:=\frac{r_1+1/2}{1+r_1/2}<1\) and \(a_0\,r_2^{-n}\le|B(\zeta_0)|\le A_0\), so

\[ n\le\log\tfrac{A_0}{a_0}/\log\tfrac1{r_2}. \tag{2.1}\]

\(B\) has no zeros in \(|\zeta|<r_1\), so \(\log\frac{A_0}{|B|}\) is a non-negative harmonic function there. Harnack's inequality, used between \(\zeta_0\) and 0 and between 0 and \(\zeta\), gives \(\log\frac{A_0}{|B(\zeta)|}\le C'\log\frac{A_0}{a_0}\) for \(|\zeta|\le r_0\), \(C'=\bigl(\frac{r_1+r_0}{r_1-r_0}\bigr)^2\). As \(|1-\bar\zeta_l\zeta|\le2\), we have for real \(x\in[-r_0,r_0]\)

\[ |\tilde G(x)|\ge(a_0/A_0)^{C'}2^{-n}\prod_{l=1}^n|x-\zeta_l| . \]

If \(|\tilde G(x)|\le\kappa\le(a_0/A_0)^{2C'}\), then \(\prod_l|x-\zeta_l|\le2^n\kappa^{1/2}\). (For \(n=0\) this is impossible, if \(\kappa<1\).) By Chebyshev's and Hölder's inequalities the measure of the set of these \(x\) is at most

\[ \bigl(2^n\kappa^{1/2}\bigr)^{\frac1{2n}}\int_{-1}^1\prod_{l=1}^n|x-\zeta_l|^{-\frac1{2n}}dx\le\sqrt2\,\kappa^{\frac1{4n}}\max_l\int_{-1}^1|x-\zeta_l|^{-\frac12}dx\le4\sqrt2\,\kappa^{\frac1{4n}} , \]

and with (2.1) this is the asserted bound. If \(\kappa\le\frac{a_0}2\), then \(\tilde G\pm\kappa\) is bounded by \(2A_0\) and has modulus at least \(\frac{a_0}2\) at \(\zeta_0\), so as in (2.1) it has at most \(\log\frac{4A_0}{a_0}/\log\frac1{r_2}\) zeros in \(|\zeta|\le r_1\). The boundary points of \(\{|\tilde G|\le\kappa\}\) in \((-r_0,r_0)\) are zeros of \(\tilde G-\kappa\) or of \(\tilde G+\kappa\). So the set is a union of at most \(2+2\log\frac{4A_0}{a_0}/\log\frac1{r_2}\) closed intervals, and because of \(\log\frac{A_0}{a_0}\ge1\) this is at most \(C_\delta\log\frac{A_0}{a_0}\). \(\square\)

**Proof of Theorem 1.** Constants \(B_1,B_2,\dots\ge1\) depend only on \(D,\gamma,\tau,g,\varepsilon\). Let \(k=(k_y)\neq0\) be an integer vector with finite support \(S\subset\{|y|\le R\}\) and \(|k|_1\le m\), \(m,R\ge2\). Put

\[ F_k(\vartheta)=\sum_{y\in S}k_yh(\vartheta+y\cdot\omega),\qquad G_k(\vartheta)=F_k(\vartheta)\prod_{z\in S}\sin(\pi(\vartheta+z\cdot\omega))=\sum_{y\in S}k_yh_0(\vartheta+y\cdot\omega)\prod_{z\in S\setminus\{y\}}\sin(\pi(\vartheta+z\cdot\omega)) . \]

For admissible \(\theta\) and \(\vartheta=\theta+\frac12\), \(\sum_yk_yE_y=F_k(\vartheta)\). By Lemma 1, \(G_k\) is analytic in the strip \(|\mathrm{Im}\,\vartheta|<2\delta\) and real on \(\mathbb R\), and \(|G_k|\) has period 1.

*Step 1: the values at the poles.* Let \(y\in S\). At the point \(\vartheta=-y\cdot\omega\) only one term of the last sum is not zero, and by Lemma 1 and (0.1)

\[ |G_k(-y\cdot\omega)|=g\,|k_y|\prod_{z\in S\setminus\{y\}}|\sin(\pi(z-y)\cdot\omega)|\ge g\,\bigl(2\gamma(2R)^{-\tau}\bigr)_{\le1}^{m-1}\ge R^{-B_1m} \]

if \(B_1\) is large enough; here \(|z-y|\le2R\), \(|\sin\pi s|\ge2\|s\|\), and \((\cdot)_{\le1}\) means the minimum with 1.

*Step 2: the size of \(G_k\) in the strip.* If the points \(y\cdot\omega\), \(y\in S\), are close to each other modulo 1, then \(G_k\) can be very small everywhere. But the quotient of its suprema on two strips is bounded by \(C^m\), where \(C\) does not depend on \(R\). To see this let \(N_S=|S|\le m\), \(p_k(n)=\sum_{y\in S}k_ye^{2\pi in\,y\cdot\omega}\) for \(n\in\mathbb Z\), and \(\sigma=\max\{|p_k(n)|:0\le n<N_S\}\). We show that with a number \(B_2\ge2\), which depends only on \(D,g,\varepsilon\),

\[ |G_k|\le B_2^m\sigma\ \text{ for }|\mathrm{Im}\,\vartheta|\le\delta,\qquad|G_k(z_0)|\ge B_2^{-m}\sigma\ \text{ for a point }z_0\text{ with }|\mathrm{Im}\,z_0|=\tfrac\delta2. \tag{2.2}\]

For \(|w|<1\) we have \(\sum_{n\ge0}p_k(n)w^n=\sum_{y\in S}k_y(1-e^{2\pi iy\cdot\omega}w)^{-1}=a(w)/b(w)\) with \(b(w)=\prod_{y\in S}(1-e^{2\pi iy\cdot\omega}w)\) and a polynomial \(a\) of degree less than \(N_S\). So \(a\) consists of the terms of degree less than \(N_S\) in \(b(w)\sum_{0\le n<N_S}p_k(n)w^n\), and its coefficients have modulus at most \(2^{N_S}\sigma\). The coefficients of \(1/b\) are bounded by those of \((1-w)^{-N_S}\). Since \(|p_k(-n)|=|p_k(n)|\), we get

\[ \sum_{n\in\mathbb Z}|p_k(n)|\,e^{-\pi\delta|n|}\le2N_S\,2^{N_S}(1-e^{-\pi\delta})^{-N_S}\,\sigma . \tag{2.3}\]

By Lemma 1, \(h(\vartheta)=\sum_nh_n^\pm e^{2\pi in\vartheta}\) for \(0<\pm\mathrm{Im}\,\vartheta<2\delta\), with \(h_n^\pm=\int_0^1h(t\pm is)e^{-2\pi in(t\pm is)}dt\) for every \(s\in(0,2\delta)\). With \(s=\frac\delta2\) for \(\pm n\ge0\) and \(s=\frac{3\delta}2\) for \(\pm n<0\) we obtain \(|h_n^\pm|\,e^{\mp2\pi n\delta}\le h_{\max}e^{-\pi\delta|n|}\), where \(h_{\max}\) is the maximum of \(|h|\) on the lines \(|\mathrm{Im}\,\vartheta|=\frac\delta2\) and \(|\mathrm{Im}\,\vartheta|=\frac{3\delta}2\). As \(F_k(\vartheta)=\sum_nh_n^\pm p_k(n)e^{2\pi in\vartheta}\), (2.3) gives a bound for \(|F_k|\) on the lines \(|\mathrm{Im}\,\vartheta|=\delta\). There \(|\sin(\pi(\vartheta+z\cdot\omega))|\le e^{\pi\delta}\), and we get the first part of (2.2) on these lines. By the maximum principle it holds in the strip \(|\mathrm{Im}\,\vartheta|\le\delta\).

By the residue theorem \(h_n^--h_n^+=2\pi i\operatorname{Res}_{\vartheta=0}h\), and \(|\operatorname{Res}_{\vartheta=0}h|=\frac1\pi|h_0(0)|=\frac g\pi\). So \(\max\{|h_n^+|,|h_n^-|\}\ge g\) for every \(n\). Let \(0\le n<N_S\) with \(|p_k(n)|=\sigma\), and choose the sign with \(|h_n^\pm|\ge g\). The \(n\)-th Fourier coefficient of \(t\mapsto F_k(t\pm\frac{i\delta}2)\) is \(h_n^\pm p_k(n)e^{\mp\pi n\delta}\), so \(|F_k(z_0)|\ge g\,\sigma\,e^{-\pi\delta m}\) for some \(z_0\) with \(\mathrm{Im}\,z_0=\pm\frac\delta2\). As \(|\sin(\pi(z_0+z\cdot\omega))|\ge\sinh\frac{\pi\delta}2\), this gives the second part of (2.2). (One can take \(B_2=\max\{1,h_{\max},\frac1g\}\cdot4e^{\pi\delta}/\min\{1-e^{-\pi\delta},\sinh\frac{\pi\delta}2\}\).)

*Step 3: one vector \(k\).* By Step 1 and (2.2), \(B_2^m\sigma\ge R^{-B_1m}\). We apply Lemma 2 to the function \(G_k/(B_2^m\sigma)\) with \(A_0=1\), \(a_0=B_2^{-2m}\), the point \(z_0\) of (2.2), and \(\kappa/(B_2^m\sigma)\le\kappa R^{B_1m}\) in place of \(\kappa\); here \(\log\frac{A_0}{a_0}=2m\log B_2\ge1\). Since \(|F_k|\ge|G_k|\) on \(\mathbb R\), we get for \(\kappa\le R^{-B_3m}\): the set \(\{\vartheta\in\mathbb T:|F_k(\vartheta)|\le\kappa\}\) is contained in the union of at most \(B_3m\) closed intervals with total length at most \(R^{B_3}\kappa^{1/(B_3m)}\).

*Step 4: all vectors \(k\).* The number of the vectors \(k\) is at most \((2(2R+1)^D+1)^m\le R^{B_4m}\). For \(m,R\ge2\) and \(\kappa>0\) let

\[ \mathfrak B(m,R,\kappa)=\{\vartheta\in\mathbb T:\ |F_k(\vartheta)|\le\kappa\ \text{for at least one integer vector }k\ne0\text{ with }|k|_1\le m,\ \operatorname{supp}k\subset\{|y|\le R\}\}. \tag{2.4}\]

Let \(A\ge1\) and \(\kappa=\exp(-C_Am^2\log R)\). Then \(\mathfrak B=\mathfrak B(m,R,\kappa)\) is contained in a union of at most \(R^{B_4m}B_3m\le R^{Bm}\) intervals, and each of them has a length of at most \(R^{B_3}\exp(-\frac{C_A}{B_3}m\log R)\le R^{-Am}\), if \(C_A\) is large enough. For admissible \(\theta\) with \(\vartheta\notin\mathfrak B\) we have \(|\sum_yk_yE_y|>\kappa\) for all these \(k\).

*Rational independence.* For every \(k\ne0\) with finite support the function \(F_k\) is not constant, because it has poles. So it has only finitely many zeros on \(\mathbb T\). There are countably many \(k\). \(\square\)

## 3. Good points and a distance that changes only at good points

**3.1 Good points.** Let \(m,R\ge2\) be integers and \(\kappa>0\). A point \(b\in\mathbb Z^D\) is called *good* if

\[ \Bigl|\sum_yk_yE_y\Bigr|>\kappa\qquad\text{for all integer vectors }k\text{ with finite support, }0<|k|_1\le m\text{ and }|y-b|\le R\text{ for all }y\in\operatorname{supp}k, \tag{3.1}\]

and *bad* otherwise. Since \(E_{b+z}=h(\vartheta+b\cdot\omega+z\cdot\omega)\), the point \(b\) is bad if and only if \(\vartheta+b\cdot\omega\in\mathfrak B(m,R,\kappa)\), with the set (2.4).

**Lemma 3.** *There are \(B\ge1\), \(C_*\ge1\) and \(R_0\ge2\), which depend only on \(D,\gamma,\tau,g,\varepsilon\), with the following property. Let \(m\ge2\) and \(R\ge R_0\) be integers, \(0<\kappa\le\exp(-C_*m^2\log R)\), and*

\[ Q=\lceil R^{Bm}\rceil,\qquad\ell=Q^2 . \]

*Then for every admissible \(\theta\) every box \(\Lambda_\ell(z)=\{x:|x-z|\le\ell\}\), \(z\in\mathbb Z^D\), contains at most \(Q\) bad points.*

*Proof.* If \(\kappa\) decreases, the set of bad points decreases. So let \(\kappa=\exp(-C_*m^2\log R)\), where \(C_*=C_A\) is the number in Theorem 1 for an \(A\) that is chosen now. By the proof of Theorem 1, \(\mathfrak B(m,R,\kappa)\) is contained in a union of at most \(Q\) intervals of length at most \(R^{-Am}\). If two different points \(b,b'\in\Lambda_\ell(z)\) were bad with \(\vartheta+b\cdot\omega\) and \(\vartheta+b'\cdot\omega\) in the same interval, then \(\gamma(2\ell)^{-\tau}\le\|(b-b')\cdot\omega\|\le R^{-Am}\) by (0.1). But \(2\ell\le8R^{2Bm}\), so this is impossible for \(A=2B\tau+1\) and \(R\ge R_0\), if \(R_0\) is large enough. So every interval belongs to at most one bad point of \(\Lambda_\ell(z)\). \(\square\)

**3.2 The distance.** A *path* from \(z\) to \(y\) is a sequence \(z=x_0,x_1,\dots,x_n=y\) in \(\mathbb Z^D\) with \(|x_i-x_{i-1}|=1\) (the maximum norm). Let \(d_z(y)\) be the minimum, over all paths from \(z\) to \(y\), of the number of the indices \(i\ge1\) for which \(x_i\) is good.

**Lemma 4.** *(a) \(d_z(z)=0\) and \(d_z(y)\le|y-z|\). If \(|y-y'|=1\), then \(|d_z(y)-d_z(y')|\le1\); so \(|d_z(y)-d_z(y')|\le|y-y'|\) for all \(y,y'\).*

*(b) If \(|y-y'|=1\) and \(d_z(y)<d_z(y')\), then \(y'\) is good.*

*(c) In the situation of Lemma 3, \(d_z(y)\ge(1-\frac1Q)|y-z|-\ell-2\) for all \(y,z\).*

*Proof.* (a), (b): there is a path from \(z\) to \(y\) with \(|y-z|\) steps, so \(d_z(y)\le|y-z|\). A path from \(z\) to \(y\) can be prolonged by the point \(y'\). So \(d_z(y')\le d_z(y)+1\), and \(d_z(y')\le d_z(y)\) if \(y'\) is bad.

(c) Consider a path from \(z\) to \(y\), and put \(z_0=z\). If \(z_i\) is defined and the path leaves the box \(\Lambda_\ell(z_i)\) after the visit in \(z_i\), let \(z_{i+1}\) be the first point of the path after \(z_i\) which is not in \(\Lambda_\ell(z_i)\). Then \(|z_{i+1}-z_i|=\ell+1\), so \(|y-z_i|\ge|y-z|-i(\ell+1)\), and \(z_1,\dots,z_n\) exist for \(n=\lfloor|y-z|/(\ell+1)\rfloor\). The part of the path from \(z_i\) to the point before \(z_{i+1}\) lies in \(\Lambda_\ell(z_i)\) and contains points at each of the distances \(0,1,\dots,\ell\) from \(z_i\). By Lemma 3 at least \(\ell+1-Q\) of its points are good. These parts have no common indices, and only the index 0 is not counted in \(d_z\). So the path contributes at least

\[ n(\ell+1-Q)-1\ge\Bigl(\frac{|y-z|}{\ell+1}-1\Bigr)(\ell+1-Q)-1\ge\Bigl(1-\frac Q{\ell+1}\Bigr)|y-z|-\ell-2 , \]

and \(\frac Q{\ell+1}\le\frac1Q\). \(\square\)

## 4. The transport of mass between the modes

Let \(\theta\) be admissible, let \(u\) be a solution of (0.2) and \(\nu=\sum_x|u|^2>0\). Put \(a_y(t)=\sum_x\varphi_y(x)u(x,t)\). By Proposition 1, \(u(x,t)=\sum_ya_y(t)\varphi_y(x)\) and \(\sum_y|a_y|^2=\nu\). Since \(u(t)=e^{-itH}u(0)-i\lambda\int_0^te^{-i(t-t')H}\bigl(|u|^{2p}u\bigr)(t')\,dt'\) and \(H\varphi_y=E_y\varphi_y\), the functions \(a_y\) are continuously differentiable and

\[ i\,a_y'=E_ya_y+\lambda P_y,\qquad P_y=\sum_x\varphi_y(x)|u(x)|^{2p}u(x). \tag{4.1}\]

**4.1 Two constants.** Let \(C_2=C_1\sum_{z\in\mathbb Z^D}(1+|z|)e^{-g_1|z|/2}\), and for \(r\in\mathbb N\) let

\[ \eta_r=C_1\sum_{|z|\ge r}(1+|z|)e^{-g_1|z|/2}\le C_3e^{-g_1r/4}. \tag{4.2}\]

By (1.2) and Schur's test the operator on \(\ell^2(\mathbb Z^D)\) with the kernel \((1+|x-y|)e^{g_1|x-y|/2}|\varphi_y(x)|\) has norm at most \(C_2\), and the operator with this kernel restricted to \(|x-y|\ge r\) has norm at most \(\eta_r\).

**4.2 Weights.** Let \(p,K,r\ge1\) be integers,

\[ m=2pK+2,\qquad R=(2K+2)r,\qquad\eta=\eta_r,\qquad\kappa\in(0,1), \]

and let "good" have the meaning (3.1). Let \(W:\mathbb Z^D\to\mathbb R\) and \(\varrho:\mathbb Z^D\to[1,\infty)\) be bounded, let \(W\) be constant outside of a finite set, and for all \(x,y\in\mathbb Z^D\)

- (W1) if \(|x-y|=1\) and \(W(x)\ne W(y)\), then \(x\) or \(y\) is good;
- (W2) \(|W(y)-W(x)|\le|x-y|\,\varrho(x)\,e^{g_1|x-y|/4}\) and \(\varrho(x)\le\varrho(y)\,e^{g_1|x-y|/4}\);
- (W3) if \(|x-y|\le R\), then \(|W(y)-W(x)|\le3|x-y|\,\varrho(x)\) and \(\varrho(x)\le3\varrho(y)\).

Put

\[ \mathcal N_W(t)=\sum_yW(y)|a_y(t)|^2,\quad Y(t)=\sum_y\varrho(y)|a_y(t)|^2,\quad\operatorname{osc}(x)=\max\{|W(y)-W(y')|:|y-x|<r,|y'-x|<r\}, \]
\[ \mathsf m_x(t)=\max\{|a_y(t)|:|y-x|<(2K+1)r\},\qquad S(t)=\sum_x\operatorname{osc}(x)\,\mathsf m_x(t)^2 . \]

**Proposition 2.** *Let \(\mathcal J\subset\mathbb R\) be an interval, let \(|a_y(t)|\le\mathsf a\) for all \(y\in\mathbb Z^D\) and \(t\in\mathcal J\), and*

\[ \varpi:=2(pK+1)\,|\lambda|\,C_2^{2p+2}\,\mathsf a^{2p}/\kappa\le\tfrac12 . \]

*There is a function \(\mathcal U\) on \(\mathcal J\) such that \(\mathcal N_W+\mathcal U\) is continuously differentiable and on \(\mathcal J\)*

\[ |\mathcal U|\le2\varpi S,\qquad\Bigl|\frac d{dt}(\mathcal N_W+\mathcal U)\Bigr|\le\kappa\,\varpi^{K+1}S+C_4|\lambda|\nu^pR^{D+1}\eta\,Y,\qquad C_4=C_4(D,p,C_2). \]

*Moreover \(S\le18\,r(2R+1)^DY\).*

*Proof.* *Step 1: the derivative of \(\mathcal N_W\).* By (4.1), \(\frac d{dt}|a_y|^2=2\lambda\,\mathrm{Im}(\bar a_yP_y)\), and \(\sum_y\mathrm{Im}(\bar a_yP_y)=\mathrm{Im}\sum_x|u|^{2p+2}=0\). Since \(W\) is constant outside of a finite set, and \(\sum_y|a_y|^2=\nu\), \(\mathcal N_W\) is differentiable with \(\mathcal N_W'=2\lambda\sum_yW(y)\mathrm{Im}(\bar a_yP_y)\). We insert \(P_y\), exchange the sums, and use \(\mathrm{Im}(W(x)\bar u(x)u(x))=0\):

\[ \mathcal N_W'=2\lambda\sum_x|u(x)|^{2p}\,\mathrm{Im}\bigl(G_x\,u(x)\bigr),\qquad G_x=\sum_y(W(y)-W(x))\,\bar a_y\varphi_y(x). \tag{4.3}\]

(All double sums converge absolutely, because \(W\) is bounded and \(\sum_{x,y}|a_y||\varphi_y(x)||u(x)|\le C_2\nu\).)

*Step 2: truncation.* Let

\[ w_x=\sum_{|y-x|<r}a_y\varphi_y(x),\quad G_x^\bullet=\sum_{|y-x|<r}(W(y)-W(x))\bar a_y\varphi_y(x),\quad P_y^\bullet=\sum_{|x-y|<r}\varphi_y(x)|w_x|^{2p}w_x,\quad J=2\lambda\sum_x|w_x|^{2p}\,\mathrm{Im}(G_x^\bullet w_x), \]

and \(\zeta_x=\sum_{|y-x|\ge r}|\varphi_y(x)||a_y|\), so \(|u(x)-w_x|\le\zeta_x\). By (W2), \(\varrho(x)^{1/2}\le\varrho(y)^{1/2}e^{g_1|x-y|/8}\) and \(|W(y)-W(x)|\le|x-y|\,\varrho(x)^{1/2}\varrho(y)^{1/2}e^{3g_1|x-y|/8}\). So 4.1 gives, with norms in \(\ell^2(\mathbb Z^D)\),

\[ \|\varrho^{1/2}\zeta\|\le\eta Y^{1/2},\quad\|\varrho^{1/2}u\|\le C_2Y^{1/2},\quad\sum_x|u(x)||G_x-G_x^\bullet|\le C_2\eta Y,\quad\sum_x|G_x^\bullet|\zeta_x\le C_2\eta Y. \tag{4.4}\]

We have \(|u(x)|\le\nu^{1/2}\) and \(|w_x|\le\nu^{1/2}\), because \(\sum_y\varphi_y(x)^2=1\). With \(\bigl||\alpha|^{2p}\alpha-|\beta|^{2p}\beta\bigr|\le(2p+1)\max\{|\alpha|,|\beta|\}^{2p}|\alpha-\beta|\) we get from (4.3) and (4.4)

\[ |\mathcal N_W'-J|\le2|\lambda|\nu^p\sum_x\bigl[|u(x)||G_x-G_x^\bullet|+(2p+1)|G_x^\bullet|\zeta_x\bigr]\le4(p+1)C_2|\lambda|\nu^p\eta\,Y. \tag{4.5}\]

In the same way \(|P_y-P_y^\bullet|\le\nu^p\sum_{|x-y|\ge r}|\varphi_y(x)||u(x)|+(2p+1)\nu^p\sum_x|\varphi_y(x)|\zeta_x\), and so

\[ \|\varrho^{1/2}(P-P^\bullet)\|\le(2p+2)C_2\,\nu^p\,\eta\,Y^{1/2}. \tag{4.6}\]

*Step 3: the scheme.* We use polynomials \(F=\sum F_{\alpha\beta}a^\alpha\bar a^\beta\) in finitely many of the variables \(a_y,\bar a_y\), regarded as independent. \(F\) has bidegree \((q,q')\) if \(|\alpha|_1=q\) and \(|\beta|_1=q'\) for all its monomials. Let \(\|F\|=\sum|F_{\alpha\beta}|\); then \(\|FF'\|\le\|F\|\|F'\|\), \(\sum_y\|\partial_{a_y}F\|\le q\|F\|\), \(\sum_y\|\partial_{\bar a_y}F\|\le q'\|F\|\). Let \(F^*\) be the polynomial that arises from \(F\) by exchanging \(a_y\) and \(\bar a_y\) for all \(y\), without a change of the coefficients. By 4.1, \(w_x\) has norm at most \(C_2\), \(P_y^\bullet\) has bidegree \((p+1,p)\), real coefficients and norm at most \(C_2^{2p+2}\), and it contains only variables with \(|y'-y|<2r\). We have \(J=\sum_xJ_1^x\) with

\[ J_1^x=2\lambda|w_x|^{2p}\,\mathrm{Im}(G_x^\bullet w_x)=-i\lambda|w_x|^{2p}\bigl(G_x^\bullet w_x-\overline{G_x^\bullet w_x}\bigr),\qquad\|J_1^x\|\le2|\lambda|C_2^{2p+2}\operatorname{osc}(x),\qquad(J_1^x)^*=-J_1^x, \]

because \(|W(y)-W(x)|\le\operatorname{osc}(x)\) for \(|y-x|<r\). \(J_1^x\) has bidegree \((p+1,p+1)\) and contains only variables with \(|y-x|<r\).

*If \(\operatorname{osc}(x)\neq0\), there is a good point \(b\) with \(|b-x|<r\).* Indeed, there are \(y,y'\) in the cube \(\{|\cdot-x|<r\}\) with \(W(y)\ne W(y')\); on a path from \(y\) to \(y'\) inside of this cube there are two consecutive points with different values of \(W\), and by (W1) one of them is good.

If \(\operatorname{osc}(x)=0\), then \(J_1^x=0\). This holds for all but finitely many \(x\). For the other \(x\) we define for \(j=1,\dots,K\), with \(q_j=pj+1\) and \(f_k=\sum_yk_yE_y\),

\[ (U_j^x)_{\alpha\beta}=-i\,\frac{(J_j^x)_{\alpha\beta}}{f_{\alpha-\beta}}\ (\alpha\ne\beta),\quad(U_j^x)_{\alpha\alpha}=0,\qquad J_{j+1}^x=-i\lambda\sum_y\bigl[\partial_{a_y}U_j^x\,P_y^\bullet-\partial_{\bar a_y}U_j^x\,\overline{P_y^\bullet}\bigr]. \tag{4.7}\]

Here \((U_j^x)_{\alpha\beta}=0\) if \((J_j^x)_{\alpha\beta}=0\). By induction, \(J_j^x\) has bidegree \((q_j,q_j)\), contains only variables with \(|y-x|<(2j-1)r\), and \((J_j^x)^*=-J_j^x\). In particular \((J_j^x)_{\alpha\alpha}=0\): there are no resonant monomials. For \(j\le K\), \(\alpha\ne\beta\) and \((J_j^x)_{\alpha\beta}\ne0\) we have \(0<|\alpha-\beta|_1\le2q_j\le m\), and all \(y\in\operatorname{supp}(\alpha-\beta)\) satisfy \(|y-b|<2jr\le R\) for the good point \(b\) with \(|b-x|<r\). So \(|f_{\alpha-\beta}|>\kappa\) by (3.1), and (4.7) makes sense. Since \(f_{-k}=-f_k\), \((U_j^x)^*=U_j^x\), and hence \((J_{j+1}^x)^*=-J_{j+1}^x\). With \(\Gamma=2(pK+1)|\lambda|C_2^{2p+2}/\kappa\),

\[ \|U_j^x\|\le\kappa^{-1}\|J_j^x\|,\qquad\|J_{j+1}^x\|\le2q_j|\lambda|C_2^{2p+2}\|U_j^x\|\le\Gamma\|J_j^x\|,\qquad\|J_1^x\|\le\kappa\,\Gamma\operatorname{osc}(x). \tag{4.8}\]

Along the solution \((a^\alpha\bar a^\beta)'=-if_{\alpha-\beta}a^\alpha\bar a^\beta+\dots\), where the dots are the terms with \(\lambda\) in (4.1). So \((U_j^x)'=-J_j^x+J_{j+1}^x+\mathcal E_j^x\) with

\[ \mathcal E_j^x=-i\lambda\sum_y\bigl[\partial_{a_y}U_j^x\,(P_y-P_y^\bullet)-\partial_{\bar a_y}U_j^x\,\overline{(P_y-P_y^\bullet)}\bigr]. \]

For \(\mathcal U=\sum_x\sum_{j=1}^KU_j^x\) (a finite sum) we obtain the exact identity

\[ (\mathcal N_W+\mathcal U)'=\sum_xJ_{K+1}^x+(\mathcal N_W'-J)+\sum_x\sum_{j=1}^K\mathcal E_j^x . \tag{4.9}\]

*Step 4: bounds.* Let \(t\in\mathcal J\). A monomial of degree \(2q_j=2pj+2\) in variables with \(|y-x|<(2K+1)r\) is at most \(\mathsf m_x^2\,\mathsf a^{2pj}\) in modulus. As \(\Gamma\mathsf a^{2p}=\varpi\), (4.8) gives

\[ |U_j^x|\le\varpi^j\operatorname{osc}(x)\,\mathsf m_x^2,\qquad|J_{K+1}^x|\le\kappa\,\varpi^{K+1}\operatorname{osc}(x)\,\mathsf m_x^2. \]

Summation over \(x\) and \(j\) gives the bound for \(\mathcal U\) and the first term in the bound for the derivative. Similarly, with \(H_x=\max\{|P_y-P_y^\bullet|:|y-x|<(2K+1)r\}\),

\[ \sum_{j=1}^K|\mathcal E_j^x|\le\sum_{j=1}^K2q_j|\lambda|\,\|U_j^x\|\,\mathsf m_x\,\mathsf a^{2pj}H_x\le2(pK+1)|\lambda|\operatorname{osc}(x)\,\mathsf m_xH_x . \]

By (W3), \(\operatorname{osc}(x)\le6r\varrho(x)\), and \(\varrho(x)\le3\varrho(y)\) for \(|x-y|\le R\). As \((2K+1)r\le R\), we get \(\sum_x\varrho(x)\mathsf m_x^2\le3(2R+1)^DY\) and \(\sum_x\varrho(x)H_x^2\le3(2R+1)^D\|\varrho^{1/2}(P-P^\bullet)\|^2\). The first inequality gives \(S\le18r(2R+1)^DY\). By the Cauchy–Schwarz inequality and (4.6)

\[ \sum_x\sum_j|\mathcal E_j^x|\le2(pK+1)|\lambda|\cdot18r(2R+1)^D\cdot(2p+2)C_2\nu^p\eta\,Y\le C|\lambda|\nu^pR^{D+1}\eta\,Y, \]

because \((pK+1)r\le pR\). With (4.9) and (4.5) this proves the proposition. \(\square\)

## 5. The maximum: proof of Theorem 2

**5.1 Parameters.** Let \(p\ge1\), and let \(C_*,B,R_0\) be the constants of Lemma 3 and \(C_3\) that of (4.2). For small \(\mu\in(0,1)\) put \(L=\log\frac1\mu\) and

\[ K=\Bigl\lfloor c_0\Bigl(\frac L{\log L}\Bigr)^{1/2}\Bigr\rfloor,\quad c_0=\frac1{16p\,C_*^{1/2}},\quad m=2pK+2,\quad\kappa=\mu^{1/4},\quad r=\min\{r'\in\mathbb N:C_3e^{-g_1r'/4}\le\mu^K\},\quad R=(2K+2)r, \tag{5.1}\]

\(Q=\lceil R^{Bm}\rceil\), \(\ell=Q^2\), \(\eta=\eta_r\). "For small \(\mu\)" means: for \(0<\mu\le\mu_0\), where \(\mu_0\) depends only on \(D,\gamma,\tau,g,\varepsilon,p\), unless something else is said. For small \(\mu\) we have

\[ K\ge6,\quad\eta\le\mu^K,\quad cK^2L\le R\le L^2,\quad R\ge\max\{R_0,4/g_1\},\quad\kappa\le\exp(-C_*m^2\log R),\quad\ell\le e^{C(L\log L)^{1/2}} . \tag{5.2}\]

Indeed \(r\) lies between \(cKL\) and \(CKL\), and \(K^2L\le c_0^2L^2/\log L\); so \(\log R\le2\log L\). With \(m\le4pK\) we get \(C_*m^2\log R\le32\,p^2C_*K^2\log L\le32\,p^2C_*c_0^2L=\frac L8\le\log\frac1\kappa\), and \(\log Q\le1+Bm\log R\le C(L\log L)^{1/2}\). So Lemma 3 and Lemma 4(c) can be used, for every admissible \(\theta\).

**Lemma 5.** *For every \(N_*\ge1\) there is \(\mu_1\in(0,1)\), which depends only on \(N_*,D,\gamma,\tau,g,\varepsilon,p\), with the following property. Let \(\theta\) be admissible, \(|\lambda|\le N_*\), let \(u\) be a solution of (0.2) with \(0<\nu\le N_*\), \(0<\mu\le\mu_1\) and \(M(0)\ge\mu\). Then \(M(t)\ge\mu^2\) for \(|t|\le\mu^{-K/2}\), with \(K\) from (5.1).*

*Proof.* The function \(\overline{u(x,-t)}\) solves (0.2), too. So let \(t\ge0\). Suppose that \(M(t_2)<\mu^2\) for some \(t_2\in[0,\mu^{-K/2}]\). \(M\) is continuous, because \(|M(t)^{1/2}-M(t')^{1/2}|\le\|u(t)-u(t')\|\). As \(M(0)\ge\mu>\mu^2\), there is a last time \(t_1\in[0,t_2]\) with \(M(t_1)=\mu\). On \(\mathcal J=[t_1,t_2]\) we have \(M\le\mu\), and so \(|a_y|\le\sum_x|\varphi_y(x)||u(x)|\le C_2\mu^{1/2}=:\mathsf a\) for all \(y\). The maximum is attained; let \(z\) be a point with \(|u(z,t_1)|^2=\mu\).

*The weight.* Let \(W(y)=1\) if \(d_z(y)\le r\), \(W(y)=0\) otherwise, and \(\varrho=1\). (W1) follows from Lemma 4(b), and (W2), (W3) are true because \(|W(y)-W(x)|\le1\). By Lemma 4(a), \(W(y)=1\) for \(|y-z|\le r\). By Lemma 4(c) and \(Q\ge2\), \(W(y)=1\) implies \(|y-z|\le2(r+\ell+2)\). So the number of the points \(y\) with \(W(y)=1\) and the number of the points \(x\) with \(\operatorname{osc}(x)\ne0\) are at most \(n=(6r+4\ell+9)^D\), and by (5.2) \(n\le\mu^{-1/8}\) for small \(\mu\). Moreover \(\operatorname{osc}\le1\) and \(Y=\nu\), so on \(\mathcal J\)

\[ S\le n\,\mathsf a^2\le C_2^2\mu^{7/8},\qquad\varpi=2(pK+1)|\lambda|C_2^{4p+2}\mu^{p-\frac14}\le\mu^{5/8}\le\tfrac12, \]

if \(\mu\) is small, depending on \(N_*\), too. By Proposition 2, since \(t_2-t_1\le\mu^{-K/2}\),

\[ |\mathcal N_W(t_2)-\mathcal N_W(t_1)|\le4C_2^2\mu^{\frac58+\frac78}+\mu^{-\frac K2}\Bigl[C_2^2\mu^{\frac14+\frac58(K+1)+\frac78}+C_4N_*^{p+2}R^{D+1}\mu^K\Bigr]\le\frac\mu8 \]

for small \(\mu\): the exponents of \(\mu\) are \(\frac32\), \(\frac K8+\frac74\) and \(\frac K2\ge3\), and \(R\le L^2\).

*Time \(t_2\).* \(|a_y(t_2)|\le C_2M(t_2)^{1/2}\le C_2\mu\), so \(\mathcal N_W(t_2)\le nC_2^2\mu^2\le\frac\mu8\).

*Time \(t_1\).* If \(W(y)=0\), then \(|y-z|>r\). So by 4.1

\[ \mu^{1/2}=|u(z,t_1)|\le\sum_{y:W(y)=1}|a_y||\varphi_y(z)|+\nu^{1/2}\sum_{|y-z|>r}|\varphi_y(z)|\le\mathcal N_W(t_1)^{1/2}+N_*^{1/2}\eta, \]

and \(\mathcal N_W(t_1)\ge\frac\mu2\) for small \(\mu\). Hence \(\frac\mu2-\frac\mu8\le\frac\mu8\), a contradiction. \(\square\)

**5.2 End of the proof of Theorem 2.** Let \(u(0)\ne0\) and \(N_*=\max\{1,|\lambda|,\nu\}\). For \(|t|\ge t^*\) let \(L=C_5(\log|t|)^{2/3}(\log\log|t|)^{1/3}\) and \(\mu=e^{-L}\). If \(t^*\) is large enough, then \(\mu\le\min\{\mu_1,M(0)\}\), \(L\le\log|t|\) and \(K\ge\frac{c_0}2\bigl(\frac L{\log L}\bigr)^{1/2}\), so

\[ \log\mu^{-K/2}=\tfrac12KL\ge\frac{c_0}4\,\frac{L^{3/2}}{(\log L)^{1/2}}\ge\frac{c_0}4C_5^{3/2}\,\frac{\log|t|\,(\log\log|t|)^{1/2}}{(\log\log|t|)^{1/2}}\ge\log|t| \]

for \(C_5=(4/c_0)^{2/3}\). By Lemma 5, \(M(t)\ge\mu^2=e^{-2L}\). The number \(t^*\) depends only on \(N_*\), \(M(0)\) and \(D,\gamma,\tau,g,\varepsilon,p\). \(\square\)

## 6. Moments for all times and weaker conditions on the frequency: proofs of Theorems 3 and 4

**6.1 Parameters and weight.** Let \(\lambda\ne0\), \(s=|\lambda|^{1/p}\nu\) and \(L=\log\frac1s\). We use the parameters (5.1) with \(s\) in place of \(\mu\); so (5.2) holds with \(\mu=s\) for small \(s\), where "small" depends only on \(D,\gamma,\tau,g,\varepsilon,p\). Let \(q\ge1\) be a real number, \(n_0\in\mathbb N\), \(d=d_0\) the distance of Section 3 from the point 0, \(d^\wedge=\min\{d,n_0\}\), and

\[ W(y)=(d^\wedge(y)+qR)^q,\qquad\varrho(y)=q\,(d^\wedge(y)+qR)^{q-1}\ge1 . \]

By Lemma 4(c), \(W\) is constant outside of a finite set. (W1): if \(|x-y|=1\) and \(W(x)\ne W(y)\), then \(d(x)\ne d(y)\), and by Lemma 4(b) one of the two points is good. (W2), (W3): by Lemma 4(a), \(|d^\wedge(x)-d^\wedge(y)|\le|x-y|\), so

\[ |W(y)-W(x)|\le q|x-y|\,(d^\wedge(x)+qR+|x-y|)^{q-1}\le|x-y|\,\varrho(x)\Bigl(1+\frac{|x-y|}{qR}\Bigr)^{q-1}\le|x-y|\,\varrho(x)\,e^{|x-y|/R}, \]

and in the same way \(\varrho(y)\le\varrho(x)e^{|x-y|/R}\). Since \(R\ge4/g_1\), this gives (W2), and since \(e\le3\), it gives (W3).

**6.2 The main estimate.** For all \(y\) and \(t\in\mathbb R\) we have \(|a_y(t)|\le\nu^{1/2}=:\mathsf a\). Here \(|\lambda|\nu^p=s^p\), and for small \(s\)

\[ \varpi=2(pK+1)C_2^{2p+2}s^{p-\frac14}\le s^{5/8}\le\tfrac12 . \]

So Proposition 2 can be used with \(\mathcal J=\mathbb R\). Let \(Z(t)=(\mathcal N_W(t)/\nu)^{1/q}\). As \(\sum_y|a_y|^2=\nu\), Jensen's inequality gives \(Y\le q\,\nu\,Z^{q-1}\). With \(S\le CR^{D+1}Y\) we obtain for all \(t\)

\[ |\mathcal U|\le s^{1/2}\,q\,\nu\,Z^{q-1},\qquad|(\mathcal N_W+\mathcal U)'|\le s^{K/2}\,q\,\nu\,Z^{q-1}, \tag{6.1}\]

because \(CR^{D+1}\varpi\le s^{1/2}\) and \(CR^{D+1}(\kappa\varpi^{K+1}+s^p\eta)\le CL^{2D+2}(s^{\frac14+\frac58(K+1)}+s^{1+K})\le s^{K/2}\) for small \(s\).

Let \(t\ge0\), and let \(Z_*=Z(t_0)\) be the maximum of \(Z\) on \([0,t]\). By (6.1)

\[ \nu Z_*^q\le\nu Z(0)^q+|\mathcal U(0)|+|\mathcal U(t_0)|+\int_0^{t_0}|(\mathcal N_W+\mathcal U)'|\,dt'\le\nu Z(0)^q+q\,\nu\,(2s^{1/2}+s^{K/2}t)\,Z_*^{q-1} . \]

We divide by \(\nu Z_*^{q-1}\) and use \(Z(0)\le Z_*\):

\[ Z(t)\le Z_*\le Z(0)+q\,(2s^{1/2}+s^{K/2}t)\qquad(t\ge0). \tag{6.2}\]

**6.3 From the modes to the points.** Let \(w(x)=(|x|+qR)^{q/2}\). *For every \(u=\sum_ya_y\varphi_y\in\ell^2(\mathbb Z^D)\)*

\[ \|wa\|\le\Bigl(1+\frac{C_2}R\Bigr)\|wu\|,\qquad\|wu\|\le\Bigl(1+\frac{C_2}R\Bigr)\|wa\| , \tag{6.3}\]

*if the right-hand side is finite.* Proof: we have \(w(y)a_y=\sum_x\varphi_y(x)w(x)u(x)+\sum_x\bigl(\frac{w(y)}{w(x)}-1\bigr)\varphi_y(x)w(x)u(x)\). The first sum has the norm \(\|wu\|\), because \((\varphi_y(x))\) is an orthogonal matrix. Since \(e^{-|x-y|/(2R)}\le w(y)/w(x)\le e^{|x-y|/(2R)}\), we have \(\bigl|\frac{w(y)}{w(x)}-1\bigr|\le\frac{|x-y|}{2R}e^{|x-y|/(2R)}\le\frac{|x-y|}{2R}e^{g_1|x-y|/2}\), and by 4.1 the norm of the second sum is at most \(\frac{C_2}{2R}\|wu\|\). The second inequality is proved in the same way. \(\square\)

**6.4 End of the proof.** Let \(X_q(0)<\infty\) and \(t\ge0\); for \(t<0\) consider \(\overline{u(x,-t)}\). Put \(\beta=(1+C_2/R)^2\). By Lemma 4(a), \(d(y)\le|y|\). So (6.3) and Minkowski's inequality for the probability weights \(|u(x,0)|^2/\nu\) give

\[ Z(0)\le\Bigl(\frac1\nu\sum_y(|y|+qR)^q|a_y(0)|^2\Bigr)^{1/q}\le\beta\Bigl(\frac1\nu\sum_x(|x|+qR)^q|u(x,0)|^2\Bigr)^{1/q}\le\beta\,(X_q(0)+qR) \]

for every \(n_0\). In (6.2) we let \(n_0\to\infty\):

\[ \Bigl(\frac1\nu\sum_y(d(y)+qR)^q|a_y(t)|^2\Bigr)^{1/q}\le\beta\,(X_q(0)+qR)+q\,(2s^{1/2}+s^{K/2}t). \]

By Lemma 4(c), \(|y|\le(1+\frac2Q)(d(y)+\ell+2)\). Using (6.3) and Minkowski's inequality once more,

\[ X_q(t)\le\beta\Bigl(\frac1\nu\sum_y(|y|+qR)^q|a_y(t)|^2\Bigr)^{1/q}\le\beta\Bigl(1+\frac2Q\Bigr)\Bigl[\beta\,(X_q(0)+qR)+q\,(2s^{1/2}+s^{K/2}t)+\ell+2\Bigr]. \]

For small \(s\) we have \(R\ge cK^2L\) with \(K\to\infty\), and \(Q\ge R\), so \(\beta^2(1+\frac2Q)\le1+\frac1L\le2\). Hence

\[ X_q(t)\le\Bigl(1+\frac1L\Bigr)X_q(0)+2q\,(R+\ell+3)+2q\,s^{K/2}\,t . \]

By (5.2), \(2(R+\ell+3)\le e^{C(L\log L)^{1/2}}\), and \(2s^{K/2}\le2\exp\bigl(-\frac{c_0}4\frac{L^{3/2}}{(\log L)^{1/2}}\bigr)\le\exp\bigl(-c\,\frac{L^{3/2}}{(\log L)^{1/2}}\bigr)\). This is Theorem 3. \(\square\)

**6.5 Proof of Corollary 1.** Let \(u(x,0)=0\) for \(|x|>X_0\) and \(|t|\le1/v(s)\), and let \(\ell_1=e^{C(L\log L)^{1/2}}+1\) with the constant \(C\) of Theorem 3. Then \(X_q(0)\le X_0\) and \(X_q(t)\le2X_0+q\ell_1\) for all \(q\ge1\). Let \(\rho\ge11X_0\). If \(\rho\ge2e\ell_1\), take \(q=\rho/(2e\ell_1)\ge1\). Since \(4e\le11\), \(X_q(t)\le\frac\rho{2e}+\frac\rho{2e}=\frac\rho e\), and so

\[ \sum_{|x|\ge\rho}|u(x,t)|^2\le\nu\,\bigl(X_q(t)/\rho\bigr)^q\le\nu\,e^{-q}=\nu\,e^{-\rho/(2e\ell_1)} . \]

If \(\rho<2e\ell_1\), then \(3\nu\,e^{-\rho/(2e\ell_1)}\ge\frac3e\nu\ge\nu\), so in both cases the sum is at most \(3\nu\,e^{-\rho/(2e\ell_1)}\). Since \(2e\ell_1\le e^{C'(L\log L)^{1/2}}\) with another constant \(C'\) of the same kind, this is the assertion, with \(C'\) in place of \(C\). \(\square\)

**6.6 Proof of Theorem 4.** Suppose (0.3). In particular \(x\cdot\omega\notin\mathbb Z\) for \(x\ne0\). For \(n\in\mathbb N\) let

\[ \mathfrak a(n)=\max\Bigl\{\log\frac1{\|x\cdot\omega\|}:\ x\in\mathbb Z^D,\ 0<|x|\le n\Bigr\} . \]

This function is nondecreasing, \(\mathfrak a\ge\log2\), and \(\mathfrak a(n)\le n^b+\log\frac1{c_b}\) for every \(b>0\).

*(i) The linear operator.* The proof of Proposition 1 uses (0.1) only for the convergence of the series \(\psi_E\), for the ergodicity of the translation by \(\omega\), and in order to see that the numbers \(y\cdot\omega\) are pairwise different modulo 1. The last two properties are true, because \(x\cdot\omega\notin\mathbb Z\) for \(x\ne0\). For the first one we use \(|1-e^{-2\pi in\cdot\omega}|\ge4\|n\cdot\omega\|\ge4e^{-\mathfrak a(|n|)}\) and take \(C_\psi=\frac12\sum_{n\ne0}e^{\mathfrak a(|n|)-\pi\rho|n|_1}\); this is finite by (0.3) with \(b=\frac12\). So Proposition 1 holds with constants \(C_1,g_1\) that depend only on \(D,\omega,g,\varepsilon\). Lemma 1, Lemma 2, the estimates (2.2) and Section 4 do not use (0.1).

*(ii) Good points.* In Step 1 of the proof of Theorem 1 we have now \(|G_k(-y\cdot\omega)|\ge g\,(2e^{-\mathfrak a(2R)})^{m-1}\ge e^{-B_1m\,\mathfrak a(2R)}\). With this bound in place of \(R^{-B_1m}\), Step 3 gives: for \(0<\kappa\le e^{-B_3m\,\mathfrak a(2R)}\) the set \(\{\vartheta\in\mathbb T:|F_k(\vartheta)|\le\kappa\}\) is contained in the union of at most \(B_3m\) closed intervals with total length at most \(e^{B_3\mathfrak a(2R)}\kappa^{1/(B_3m)}\). Here and below \(B_1,B_3,B\ge1\) depend only on \(D,g,\varepsilon\). We choose \(C_*=B_3(B_3+2)\) and take all vectors \(k\) together as in Step 4. This gives for all integers \(m,R\ge2\) and all real numbers \(T\ge\mathfrak a(2R)\):

\[ \text{the set }\mathfrak B\bigl(m,R,e^{-C_*mT}\bigr)\text{ is contained in a union of at most }R^{Bm}\text{ intervals of length at most }e^{-2T}. \tag{6.4}\]

*Lemma 3 holds, for all \(R\ge2\), with the condition \(0<\kappa\le\exp(-C_*m\,\mathfrak a(2\ell))\) in place of \(0<\kappa\le\exp(-C_*m^2\log R)\), with these numbers \(B\) and \(C_*\).* Indeed, we can assume that \(\kappa=\exp(-C_*m\,\mathfrak a(2\ell))\). Since \(R\le\ell\), (6.4) can be used with \(T=\mathfrak a(2\ell)\). For two different points \(b,b'\) of a box \(\Lambda_\ell(z)\) we have \(\|(b-b')\cdot\omega\|\ge e^{-\mathfrak a(2\ell)}>e^{-2\mathfrak a(2\ell)}\). So each of the at most \(Q\) intervals belongs to at most one bad point of the box. Lemma 4 follows as before.

*(iii) Parameters.* Let \(K\ge6\) be an integer that does not depend on \(\mu\), let \(m=2pK+2\), and for \(\mu\in(0,1)\) define \(L,\kappa,r,R,Q,\ell,\eta\) as in (5.1) and after it, with the numbers \(C_3,g_1,B\) of this section. In this section the constants can depend on \(\omega\) in place of \(\gamma,\tau\), and "for small \(\mu\)" can depend on \(K\) and \(\omega\), too. Let \(C_K=4Bm+1\); then \(\ell=Q^2\le4R^{2Bm}\le L^{C_K}\) as soon as \(R\le L^2\) and \(L\ge4\). As \(r/(KL)\to4/g_1\) for \(\mu\to0\), we have for small \(\mu\)

\[ \eta\le\mu^K,\quad cK^2L\le R\le L^2,\quad R\ge\max\{2,4/g_1\},\quad\ell\le L^{C_K},\quad\kappa\le\exp(-C_*m\,\mathfrak a(2\ell)), \tag{6.5}\]

where \(c>0\) does not depend on \(K\). For the last inequality we use (0.3) with \(b=\frac1{2C_K}\): \(\mathfrak a(2\ell)\le(2L^{C_K})^b+\log\frac1{c_b}\le2L^{1/2}+\log\frac1{c_b}\), and \(\log\frac1\kappa=\frac L4\). These are the properties (5.2), with a better bound for \(\ell\) and with the condition on \(\kappa\) that Lemma 3 needs now. The proof of Lemma 5 and the Sections 6.1 to 6.3 use the choice of \(K\) only through (5.2). So they remain true for every fixed \(K\ge6\), where \(\mu_1\) and the meaning of "for small \(s\)" depend on \(K\) and \(\omega\), too.

*(iv) Conclusion.* Let \(K=4N+2\). *(a)* Let \(N_*=\max\{1,|\lambda|,\nu\}\) and \(\mu=|t|^{-2/K}\), so \(|t|=\mu^{-K/2}\). If \(|t|\) is large enough, then \(\mu\le\min\{\mu_1,M(0)\}\), and Lemma 5 gives \(M(t)\ge\mu^2=|t|^{-4/K}\ge|t|^{-1/N}\).

*(b)* As \(Q\ge R\ge cK^2L\), the number \(\beta^2(1+\frac2Q)\) in 6.4 is at most \(1+\frac1N\) for small \(s\). So we get as in 6.4

\[ X_q(t)\le\Bigl(1+\frac1N\Bigr)X_q(0)+2q\,(R+\ell+3)+2q\,s^{K/2}\,|t| . \]

By (6.5), \(2(R+\ell+3)\le L^{C_N}\), and \(2s^{K/2}=2s^{2N+1}\le s^N\) for small \(s\).

*(c)* Let \(|t|\le s^{-N}\) and \(\ell_1=L^{C_N}+1\). By (b), \(X_q(t)\le2X_0+q\ell_1\) for all \(q\ge1\). So the proof in 6.5 can be repeated word by word, and \(2e\ell_1\) is at most a power of \(L\).

*(v) Proof of (d).* The condition in (d) implies (0.3), and \(\mathfrak a(n)\le C_\omega(\log(1+n))^a\). By this bound \(C_\psi\) in (i) can be replaced by a number that depends only on \(a,C_\omega,D,g,\varepsilon\). So all constants in this part, and the meaning of "for small \(\mu\)", depend only on \(a,C_\omega,D,g,\varepsilon,p\). We use the parameters (5.1) with \(K=\bigl\lfloor c_0\bigl(L/(\log L)^a\bigr)^{1/(1+a)}\bigr\rfloor\), where \(c_0\in(0,1]\) is chosen below, and with the numbers \(C_3,g_1,B\) of this section. Then \(K\to\infty\) for \(\mu\to0\). For small \(\mu\) we have \(m\le4pK\) and, because of \(a\ge1\), \(K^2\le L/\log L\); hence \(cK^2L\le R\le L^2\) as in 5.1, so \(\log R\le2\log L\) and \(\log(1+2\ell)\le C'K\log L\), where \(C'=16pB+1\) does not depend on \(c_0\). With \(C''=4p\,C_*C_\omega(C')^a\), which does not depend on \(c_0\) either, \(C_*m\,\mathfrak a(2\ell)\le C''K^{1+a}(\log L)^a\le C''c_0^{1+a}L\le\frac L4=\log\frac1\kappa\), if \(c_0\) is small enough. Moreover \(\log\ell\le C(L\log L)^{1/(1+a)}\). So (5.2) holds with this bound for \(\ell\) and with the condition on \(\kappa\) of (ii). Since \((L\log L)^{1/(1+a)}\le(L\log L)^{1/2}\) and \(K\to\infty\), the rest of the proofs of Theorems 2 and 3 does not change: for small \(\mu\) we have \(\frac12KL\ge\frac{c_0}4L^{\frac{2+a}{1+a}}(\log L)^{-\frac a{1+a}}\), and for \(L=C_5(\log|t|)^{\frac{1+a}{2+a}}(\log\log|t|)^{\frac a{2+a}}\) with \(C_5=(4/c_0)^{\frac{1+a}{2+a}}\) and large \(|t|\) this is at least \(\log|t|\), because \(\log L\le\log\log|t|\).

*(vi) One number \(b\) in (0.3).* If (0.3) is true for one number \(b_0\), then it is true for every \(b\ge b_0\) with \(c_b=c_{b_0}\). For a given \(N\) the proof of (a), (b) and (c) uses (0.3) only for \(b=\frac1{2C_K}\) with \(K=4N+2\), and for \(b=\frac12\). Here \(2C_K=8B(2pK+2)+2\le C_0N\) with \(C_0=114\,pB\). So if (0.3) is true for one number \(b_0>0\), then (a), (b) and (c) are true for all \(N\le\frac1{C_0b_0}\). \(\square\)

## 7. Remarks, scope and credits

**7.1 Remarks on the function \(h\) and generalizations.**

- *Dimension one.* For \(D=1\) the function \(h\) is explicit:

\[ h(\vartheta)=-\cot(\pi\vartheta)\,\sqrt{g^2+4\varepsilon^2\sin^2(\pi\vartheta)} . \tag{7.1}\]

  This formula is not used in the proofs; it is equivalent to [JL, (4)–(6)]. By it one can take \(\delta=\frac1{2\pi}\operatorname{arsinh}\frac g{2|\varepsilon|}\) in Lemma 1, because \(g^2+4\varepsilon^2\sin^2(\pi\vartheta)\) is positive on \(\mathbb R\) and has no zero for \(|\mathrm{Im}\,\vartheta|<2\delta\). Proof: let \(\varepsilon>0\) (otherwise replace \(\xi\) by \(\xi+\frac12\)) and \(E+ig=\varepsilon(w+\frac1w)\) with \(|w|>1\). Then \(E+ig-c(\xi)=\varepsilon w(1-\frac{e^{2\pi i\xi}}w)(1-\frac{e^{-2\pi i\xi}}w)\), so \(\int\log\frac{E+ig-c}{E-ig-c}\,d\xi=\log\frac w{\bar w}\) modulo \(2\pi i\), and by (1.1) \(e^{2\pi iN(E)}=\bar w/w\). For \(w=\rho e^{i\phi}\), \(\rho>1\), we have \(g=\varepsilon(\rho-\frac1\rho)\sin\phi>0\), so \(0<\phi<\pi\) and \(\phi=\pi(1-N(E))\). Hence \(E=\varepsilon(\rho+\frac1\rho)\cos\phi=-\cos(\pi N(E))\sqrt{4\varepsilon^2+g^2/\sin^2(\pi N(E))}\). \(\square\)

- *The hopping.* The operator \(\varepsilon\Delta\) can be replaced by \((\mathcal Au)(x)=\sum_z\alpha_zu(x+z)\) with real numbers \(\alpha_z=\alpha_{-z}\), \(|\alpha_z|\le Ce^{-c|z|}\). Then \(c(\xi)=\sum_z\alpha_ze^{2\pi iz\cdot\xi}\) is real for real \(\xi\), even, and analytic in a strip. In (b) of the proof of Proposition 1 one chooses \(\rho>0\) so small that \(|\mathrm{Im}\,c(\xi)|\le\frac g2\) for \(|\mathrm{Im}\,\xi_j|\le\rho\), and in the proof of Lemma 1 one takes \(|E|\) larger than the maximum of \(|c|\) on \(\mathbb T^D\). Nothing else was used about \(\varepsilon\Delta\). The constants depend on the numbers \(\alpha_z\) in place of \(\varepsilon\). This is the class of hopping operators of [FP, (1.1), (1.2)]; there the coefficients can be complex. Here they are real and even, because the proof uses real eigenfunctions.
- *The coefficient.* \(\lambda|u|^{2p}u\) can be replaced by \(\lambda_x|u|^{2p}u\) with real numbers \(\lambda_x\), \(|\lambda_x|\le|\lambda|\), that do not depend on \(t\).
- *The excluded phases.* Let \(\vartheta+x_0\cdot\omega\in\mathbb Z\) for some \(x_0\). By (0.1), or (0.3), there is only one such point \(x_0\). "\(V_{x_0}=\infty\)" means the equation (0.2) on \(\mathbb Z^D\setminus\{x_0\}\) with the condition \(u(x_0,t)=0\). Let \(H'\) be the operator \((H'f)(x)=(\varepsilon\Delta f)(x)+V_xf(x)\), \(x\ne x_0\), in \(\ell^2(\mathbb Z^D\setminus\{x_0\})=\{f\in\ell^2(\mathbb Z^D):f(x_0)=0\}\). It is self-adjoint on \(\{f:Vf\in\ell^2\}\); so, as for (0.2), there is a unique solution, and \(\nu\) is conserved. *Proposition 1 holds for \(H'\) and the points \(y\ne x_0\), and Theorems 2 and 3 and Corollary 1 hold for this equation, with the same constants; under the condition (0.3) the same is true for Theorem 4.* (For the linear operator and small hopping this is stated in [BLS, pp. 471–472, Corollaries 1 and 2] and [KPS, Remark 1.3]. For every hopping [FP, footnote 1, p. 402] says without proof that most of the results on the linear operator remain valid.)

  Proof. Let \(\theta_n\to\theta\) be admissible phases, with the operators \(H_n=\varepsilon\Delta+V^{(n)}\), the eigenvalues \(E^{(n)}_y\) and the eigenfunctions \(\varphi^{(n)}_y\). For \(n\to\infty\) the numbers \(|V^{(n)}_{x_0}|\) and \(|E^{(n)}_{x_0}|\) tend to \(\infty\), and for \(y\ne x_0\) we have \(V^{(n)}_y\to V_y\) and \(E^{(n)}_y\to E_y=h(\vartheta+y\cdot\omega)\). (i) Let \(y\ne x_0\). As \(v_E(x)\) is continuous in \(E\), by (1.4) the \(\varphi^{(n)}_y\) converge in \(\ell^2\), after a choice of the signs (\(\varphi^{(n)}_y(x)>0\) at one point \(x\) with \(v_{E_y}(x-y)\ne0\)), to a real function \(\varphi_y\) that satisfies (1.2). By the convergence in \(\ell^2\) the \(\varphi_y\), \(y\ne x_0\), are orthonormal. The equation \(H_n\varphi^{(n)}_y=E^{(n)}_y\varphi^{(n)}_y\) at the point \(x_0\) shows that \(V^{(n)}_{x_0}\varphi^{(n)}_y(x_0)\) is bounded. So \(\varphi_y(x_0)=0\), and at the other points the equation gives \(H'\varphi_y=E_y\varphi_y\). (ii) For \(|E|\to\infty\) we have \(\beta_E\to0\) uniformly for \(|\mathrm{Im}\,\xi_j|\le\rho\), hence \(\psi_E\to0\) and, because of \(n_E/|E|\to1\), \(\hat v_E-\operatorname{sgn}E\to0\) uniformly on \(\mathbb T^D\), and \(v_E(x)\to0\) for \(x\ne0\). So \(\varphi^{(n)}_{x_0}(x)\to0\) for \(x\ne x_0\). From \(\sum_y|\varphi^{(n)}_y(x)|^2=1\) and (1.2) we get \(\sum_{y\ne x_0}|\varphi_y(x)|^2=1\) for every \(x\ne x_0\). So the \(\varphi_y\), \(y\ne x_0\), form an orthonormal basis of \(\ell^2(\mathbb Z^D\setminus\{x_0\})\); the \(E_y\) are pairwise different, hence simple. (iii) For \(x\ne x_0\) the functions \(e^{-itH_n}\delta_x=\sum_ye^{-itE^{(n)}_y}\varphi^{(n)}_y(x)\,\varphi^{(n)}_y\) converge in \(\ell^2\) to \(\sum_{y\ne x_0}e^{-itE_y}\varphi_y(x)\,\varphi_y=e^{-itH'}\delta_x\), uniformly for bounded \(t\): by (1.2) the terms with large \(|y|\) are small, uniformly in \(n\) and \(t\), and the term with \(y=x_0\) tends to 0. Since the groups are unitary, \(e^{-itH_n}f\to e^{-itH'}f\) for all \(f\in\ell^2(\mathbb Z^D\setminus\{x_0\})\), uniformly for bounded \(t\). (iv) By Duhamel's formula and Gronwall's inequality the solutions of (0.2) for \(\theta_n\) with the same initial value \(u(0)\), \(u(x_0,0)=0\), converge in \(\ell^2\) to the solution \(u\) of the limit equation, uniformly for bounded \(t\). (The functions \(|u(t)|^{2p}u(t)\), \(|t|\le T\), form a compact subset of \(\ell^2(\mathbb Z^D\setminus\{x_0\})\), and on it the convergence of the groups is uniform.) The bounds for \(\theta_n\) do not depend on \(n\), so they hold for the limit (for \(X_q\) by Fatou's lemma). \(\square\)
- *Other potentials.* Sections 2 to 6.5 use only (0.1), that \(E_y=h(\vartheta+y\cdot\omega)\) with a function \(h\) as in Lemma 1 (with some number \(g'>0\) in place of \(g\) in \(|h_0(n)|=g\)), and that the eigenfunctions \(\varphi_y\) are real, form an orthonormal basis of \(\ell^2(\mathbb Z^D)\) and satisfy (1.2) with constants that do not depend on the phase. (The constants in Section 2 then depend on \(h\) in place of \(g\) and \(\varepsilon\).) For small \(|\varepsilon|\) this holds for a larger class of potentials \(V_x=f(\theta+x\cdot\omega)\), namely for real meromorphic functions \(f\) of period 1 in a strip \(|\mathrm{Im}\,z|<\varrho_0\), with one simple pole on the real line in every period and no other poles, such that \(|f(z)-f(z-a)|\ge c\,\|a\|\) for all \(z\) in the strip and all real \(a\). This is a theorem of Bellissard, Lima and Scoppola [BLS, Theorem 1]; it is quoted in [GZ, Appendix], and one of the auditors compared this quotation with the original: \(H\) is unitarily equivalent to the multiplication by \(\hat f(\theta+x\cdot\omega)\), where \(\hat f\) belongs to the same class in the strip of half the width, \(\hat f-f\) is analytic, and the kernel of the unitary operator decays exponentially, uniformly in the phase. ([BLS, (III.1)] asks for an exponent larger than \(D\) in the Diophantine condition. This is no restriction, because (0.1) with \(\tau\) implies (0.1) with every larger exponent.) (So \(\hat f\) has the same poles as \(f\). If \(z_0\) is the pole of \(f\) in \([0,1)\), put \(\vartheta=\theta-z_0\) and \(h(\vartheta)=\hat f(\vartheta+z_0)\). The lower bound for \(|\hat f(z)-\hat f(z-a)|\) shows that the eigenvalues \(\hat f(\theta+y\cdot\omega)\) are pairwise different, hence simple; so the eigenfunctions can be chosen real.) For *every* hopping there is one more class: \(g\tan(\pi(\theta+x\cdot\omega))+\delta_1W(\theta+x\cdot\omega)\) with \(W\) real analytic of period 1 and \(|\delta_1|\) small, depending on all other data [FP, Theorem 2′, pp. 413–415]. (It follows from [BLS, Theorem 1], applied to \(h\) and to the conjugated perturbation.)

**7.2 What this does and does not settle.**

*Settled:* for the discrete nonlinear Schrödinger equation with the Maryland potential, a Diophantine frequency, every dimension, every hopping \(\varepsilon\ne0\), every strength \(g>0\) of the potential, and *every* phase for which the potential is finite: the maximum of a packet decays more slowly than every power of the time, for all initial data in \(\ell^2\); for small nonlinearity all moments grow at most with a speed that is smaller than every power of the size of the nonlinearity, for all times; and there are explicit lower bounds for the small denominators. The first two statements are also true for all frequencies with (0.3), among them some Liouville numbers.

*Not settled:*

- whether \(M(t)\) stays away from 0, and whether the moments stay bounded, for general data. Between the two lies the analogue of question (1.4) of Bourgain and Wang [BW]: is there for every \(\kappa>0\) a cube outside of which the norm of \(u(t)\) is smaller than \(\kappa\) for all \(t\)? (If a moment stays bounded, the answer is yes; if the answer is yes, then \(M(t)\) stays away from 0.) All this is open here as in the random case [G, Section 9.2]. (For *bounded* \(V\) and data of large enough amplitude, for instance at one site with large \(|\lambda|^{1/p}\nu\), the maximum stays away from 0, by the conservation of the energy and the norm [KKFA]. This argument needs that the linear operator is bounded from above if \(\lambda>0\), and from below if \(\lambda<0\); here it is unbounded from both sides.)
- bounded quasi-periodic potentials such as \(\cos(2\pi(\theta+x\cdot\omega))\). There the eigenvalues are not given by one meromorphic function of the phase.
- frequencies that do not satisfy (0.3), apart from the remark (vi) in 6.6. Some condition on \(\omega\) is necessary already for the localization of the linear operator (Proposition 1): for \(D=1\) and \(\limsup_j\frac1{q_j}\log q_{j+1}=\infty\) the spectrum of \(H\) is purely singular continuous for almost every phase [JL, Remarks 1.3 and 1.4].
- the best exponent. The counting of the vectors \(k\) would allow \(\log\frac1\kappa\) of the order \(m\log R\) in place of \(m^2\log R\), and \(\frac12\) in place of \(\frac23\) in Theorem 2, as in the best result for random potentials in dimension one [H]. I do not know whether this is true for a potential with one parameter.

**7.3 What was known.**

*The linear operator.* The model is due to Grempel, Fishman and Prange [GFP]. For Diophantine frequencies, every dimension, every hopping and every phase without a pole, Figotin and Pastur [FP, Theorem 2 and Lemma 3.4] and Simon [Si, Theorem 3 and Remark 1] proved that \(H\) has a complete set of exponentially decaying eigenfunctions with simple eigenvalues. The eigenvalues are given by \(N(E_y)\equiv\vartheta+y\cdot\omega\) modulo 1 in [FP, (3.18) and (3.14c)]. (In [Si, (8) and (2.23)] and in the definition [FP, (1.3)] the phase has the other sign; the sign in [FP, (3.18)] and here agrees with [JL, (6)] and with a numerical test.) The proof of Proposition 1 is the method of these papers. The constants in (1.2) do not depend on the energy and the phase. For every hopping this is contained in [FP, proof of Theorem 2′, pp. 412–414]: in the notation of [FP], the eigenvalues are \(b(a(\varkappa\gamma^x))\) with one function \(b\circ a\) that is meromorphic in an annulus and real on the unit circle [FP, (3.49)–(3.53), (3.60)] (this is the function \(h\) of Lemma 1), and the normalized eigenfunctions are \(s(\eta,\varkappa\gamma^x)\eta^x\) with one function \(s\) that is analytic in a polyannulus [FP, (3.55)–(3.59), (3.36)]. (In [Si, (9) and Remark 1 to Theorem 3] the constants are uniform for energies in a compact set. For small \(|\varepsilon|\) see also the theorem of Bellissard, Lima and Scoppola in 7.1, and [KPS, Theorem 1.1 and Corollary 1.2] for all Lipschitz monotone potentials.) In [FP] these steps are described in a few lines. The uniformity is essential here, so a complete proof is given. For \(D=1\) Jitomirskaya and Liu [JL, Theorem 1.1] determined the type of the spectrum for all irrational \(\omega\) and all \(\theta\) without a pole; under the condition (0.3) the number \(\limsup_j\frac1{q_j}\log q_{j+1}\) is 0, so the index \(\delta(\omega,\theta)\) of [JL, (2)] is at most 0, and the spectrum is pure point.

*Small denominators.* For sums of a fixed number of terms and most phases there are lower bounds for \(\sum_yk_y\tan(\pi(\theta+y\cdot\omega))\), and for the sums of the eigenvalues if the hopping is small. They use that the Wronskian of the functions \(\tan(\pi(\theta+y\cdot\omega))\) is a Vandermonde determinant up to simple factors: Geng and Zhao [GZ, Lemma 3.1 and Appendix A.2] (the earliest that I know: four eigenvalues, \(D=1\)), Liu, Shi and Zhang [LSZ, Theorem 2.4 and Remark 2.4 (2)], Wu and Zhang [WZ, Introduction], Cui and Zhao [CZ, Remark 4.2, Lemmas 4.3 and B.1]. (The authors withdrew [CZ] in version 2, on 19 May 2026, with the comment that the result is covered by another preprint; it is quoted here from version 1.) In [CZ, Lemma 4.3 and (71)] the dependence on the number of terms and on the box is explicit, for the tangent itself (\(\log\frac1\kappa\) of the order \(m^3\log R\)); for the eigenvalues it is used for hopping below a power of \(1/R\) that depends on \(m\) [CZ, Remark 4.2]. The proof in Section 2 is different. It uses the values of \(G_k\) at the poles, a comparison of the suprema of \(G_k\) on two strips (Step 2, in the manner of Turán's lemma for exponential sums), and an inequality of Cartan's type. It works for the eigenvalues at every hopping, gives \(\log\frac1\kappa\) of the order \(m^2\log R\), and gives exceptional sets that consist of few short intervals, which is what Lemma 3 needs. (Lower bounds for sums of growing order for the cosine potential, by the Turán–Nazarov inequality, are in Sun [Sun, Lemma 5.2] (coefficients in \(\{-1,0,1\}\), measure in \(\omega\)) and, three weeks later, in Mi, Sun, Wang and Zhao [MSWZ, Lemma 4.2].)

*The nonlinear Maryland model.*

- All times, all data in \(H^1\), but a nonlinearity with coefficients that decay exponentially in \(x\): Zhang and Zhao [ZZ] (I could read only the abstract): for \(D=1\), small \(\varepsilon\) and almost every phase the \(H^1\) norm grows at most logarithmically.
- All times, special data: quasi-periodic solutions that are localized, for small hopping and nonlinearity, Geng and Zhao [GZ, Theorem 1] for \(D=1\), Liu, Shi and Zhang [LSZ, Theorem 1.1] for every \(D\).
- Long finite times, small hopping and small nonlinearity or data: Wu and Zhang [WZ, Theorem 1.1] for \(D=1\); Cui and Zhao [CZ, Theorem 1.1] for every \(D\) (withdrawn by the authors, see above); H. Cong, Z. Cui, Y. Shi and Z. Zhang, *Long-time localization for the discrete nonlinear Schrödinger equation with a quasi-periodic potential*, J. Math. Phys. 67 (2026) 012701, for \(D=1\) (I could read only the abstract; according to [CZ, pp. 2–5], where it is quoted, it uses a normal form in a ball with small divisor conditions for the tangent potential); H. Cong, Y. Sun, Z. Zhang and J. Zhao, *Power law long time localization for nonlinear Maryland model*, J. Differential Equations 490 (2027) 114957. I could not open the last paper; according to [MSWZ, Section 1.1] it gives localization for polynomially long times in every dimension, for sufficiently localized data, and it uses the explicit diagonalization of the linear operator. It is not said there whether the hopping has to be small. The analogous results for cosine potentials are in Cong, Shi and Wang [CSW, Theorem 1.1] (every \(D\), polynomially long times) and [MSWZ, Theorem 1.2] (\(D=1\), times \(\exp(\frac14L\lfloor L^\mu\rfloor)\) for hopping and nonlinearity at most \(e^{-L}\), \(\mu<\frac12\); this is the type of the time scale in Corollary 1).

Apart from the trivial ballistic bounds [M, Section 4.5] I found no lower bound for the maximum and no upper bound for the participation number or the moments *for all times* and general data in a quasi-periodic potential with linear hopping and a nonlinearity that does not decay in space, except for the argument of [KKFA] for bounded potentials.

*Numerical results.* For \(D=1\) and the cosine potential the second moment \(\sum_x|x|^2|u|^2\) was observed to grow like \(t^{1/3}\), and the participation number grows, too, except for the strongest nonlinearity, where the packet is self-trapped: Larcher et al. [LL, abstract and Section V]. I found no numerical study of the spreading for the tangent potential. By Theorem 2 the participation number for the tangent potential does not grow like a power of \(t\) for \(t\to\infty\).

*The nonlinear part of the proof.* The perturbative scheme with an order that increases with \(t\), and the antisymmetry that removes the resonant terms, are taken from De Roeck, Giacomin, Hannani and Huveneers [DGHH, Sections 4 and 6; the antisymmetry is in Section 4.2], who proved a bound of the type of Theorem 2 for a random potential without linear hopping, in dimension one, with a quartic nearest-neighbour coupling. The scheme goes back to Huveneers [Huv]; it was used in the basis of the eigenmodes of a chain with linear hopping by De Roeck, Huveneers and Prośniak [DHP, Sections 4.1 and 4.2]. The combination with a weight that changes only at good places, and Theorem 3 in the random case, are in the note [M] of this folder; there the weight is constructed from a first-passage distance that counts good points on paths, as here, and the lower bound for this distance uses percolation estimates, which need independence. Here Lemma 3 takes their place. (That a Diophantine orbit meets few short intervals rarely is a standard tool for quasi-periodic operators. A classical source for this counting is Bourgain and Goldstein [BG, proof of Lemma 6.1, pp. 849–850]; compare also the sublinear bound for the number of bad boxes in [LSZ, Section 1.3].)

**7.4 New, as far as I could find** (I could not check the papers of Cong, Sun, Zhang and Zhao and of Cong, Cui, Shi and Zhang. They may contain a lower bound for small denominators of fixed order, and results for long finite times that overlap with Corollary 1.)**:** the lower bound for the small denominators in Theorem 1 (for every hopping, with \(\log\frac1\kappa\) of the order \(m^2\log R\) and with exceptional sets that consist of few short intervals), and the bounds for all times for the nonlinear equation in Theorems 2, 3 and 4. Step 2 of the proof of Theorem 1 is due to another AI agent, who read earlier drafts of this text; in the first draft \(\log\frac1\kappa\) was of the order \(m^2(\log R)^2\). The proof for the excluded phases (Section 7.1) and the remark (vi) in 6.6 are due to the same agent.

**Numerical checks.** They are not a part of the proofs. The eigenvalues \(h(\vartheta+y\cdot\omega)\) were compared with those of finite boxes for \(D=1\) and \(D=2\), and the identity (4.9), with the antisymmetry of the polynomials \(J_j^x\), was tested for \(D=1\), \(p=1\) and \(K=1,2\) along numerical solutions (by the author and by two other AI agents who read earlier drafts; agreement up to the error of the numerical derivative).

## References

Notes of this folder: [G] `RESULT-GENERAL.md`, [M] `RESULT-SECOND-MOMENT.md`, [H] `NOTE-HIGHER-DIMENSIONS.md` and `NOTE-SHARP-DENOMINATORS.md`.

What was added after the audit about [BG], [BLS], [CZ], [FP], [KPS] and [Sun] was read in these papers by one of the auditors (Section 6 of `AUDIT-MARYLAND-MODEL-A.md`).

- [BG] J. Bourgain, M. Goldstein, *On nonperturbative localization with quasi-periodic potential*, Ann. of Math. 152 (2000) 835–879; arXiv:math-ph/0011053v1 (1 November 2000). Proof of Lemma 6.1.
- [BLS] J. Bellissard, R. Lima, E. Scoppola, *Localization in \(\nu\)-dimensional incommensurate structures*, Comm. Math. Phys. 88 (1983) 465–477. Theorem 1 (also in [GZ, Appendix, Theorem 4]), (III.1), Corollaries 1 and 2.
- [BW] J. Bourgain, W.-M. Wang, *Quasi-periodic solutions of nonlinear random Schrödinger equations*, arXiv:0805.4632; J. Eur. Math. Soc. 10 (2008) 1–45. (1.4).
- [CSW] H. Cong, Y. Shi, W.-M. Wang, *Long-time Anderson localization for the nonlinear quasi-periodic Schrödinger equation on \(\mathbb Z^d\)*, arXiv:2309.15706v1 (27 September 2023); J. Differential Equations 422 (2025) 306–328. Theorem 1.1.
- [CZ] R. Cui, Z. Zhao, *Long-time stability for nonlinear Maryland models*, arXiv:2605.16624v1 (15 May 2026); withdrawn by the authors in version 2 (19 May 2026), because the result is covered by another preprint. Theorem 1.1, Remark 4.2, (71), Lemmas 4.3 and B.1 of version 1.
- [DGHH] W. De Roeck, L. Giacomin, A. Hannani, F. Huveneers, *Sub-power law decay of the wave packet maximum in disordered anharmonic chains*, arXiv:2502.02344v1 (4 February 2025); Nonlinearity 39 (2026) 045002. Sections 4 and 6.
- [DHP] W. De Roeck, F. Huveneers, O. A. Prośniak, *Long persistence of localization in a disordered anharmonic chain beyond the atomic limit*, arXiv:2308.11243v2 (2 January 2025); Comm. Math. Phys. 406 (2025) 155. Sections 4.1 and 4.2.
- [FP] A. L. Figotin, L. A. Pastur, *An exactly solvable model of a multidimensional incommensurate structure*, Comm. Math. Phys. 95 (1984) 401–425. (1.1), (1.2), footnote 1 (p. 402), Theorem 2, Lemmas 3.3 and 3.4, Theorem 2′ with its proof (pp. 412–415).
- [GFP] D. R. Grempel, S. Fishman, R. E. Prange, *Localization in an incommensurate potential: an exactly solvable model*, Phys. Rev. Lett. 49 (1982) 833–836. Not opened; quoted in [FP], [JL], [KPS].
- [GZ] J. Geng, Z. Zhao, *Quasi-periodic solutions for one-dimensional nonlinear lattice Schrödinger equation with tangent potential*, SIAM J. Math. Anal. 45 (2013) 3651–3689. Theorem 1, Lemma 3.1, Appendix A (Theorem 4, Corollary A.1, Section A.2).
- [Huv] F. Huveneers, *Drastic fall-off of the thermal conductivity for disordered lattices in the limit of weak anharmonic interactions*, arXiv:1203.3587v5 (16 April 2014); Nonlinearity 26 (2013) 837–854. Sections 4.1 and 4.2.
- [JL] S. Jitomirskaya, W. Liu, *Arithmetic spectral transitions for the Maryland model*, arXiv:1611.10027v1 (30 November 2016); Comm. Pure Appl. Math. 70 (2017) 1025–1051. (2)–(6), Theorem 1.1, Remarks 1.3 and 1.4.
- [KKFA] G. Kopidakis, S. Komineas, S. Flach, S. Aubry, *Absence of wave packet diffusion in disordered nonlinear systems*, arXiv:0710.2621v1 (13 October 2007); Phys. Rev. Lett. 100 (2008) 084103.
- [KPS] I. Kachkovskiy, L. Parnovski, R. Shterenberg, *Perturbative diagonalization and spectral gaps of quasiperiodic operators on \(\ell^2(\mathbb Z^d)\) with monotone potentials*, arXiv:2408.05650v2; Comm. Math. Phys. 406 (2025) 125, doi:10.1007/s00220-025-05280-y. Theorem 1.1, Corollary 1.2, Remark 1.3.
- [LL] M. Larcher, T. V. Laptyeva, J. D. Bodyfelt, F. Dalfovo, M. Modugno, S. Flach, *Subdiffusion of nonlinear waves in quasiperiodic potentials*, arXiv:1206.0833v2 (21 September 2012); New J. Phys. 14 (2012) 103036.
- [LSZ] S. Liu, Y. Shi, Z. Zhang, *Anderson localized states for the nonlinear Maryland model on \(\mathbb Z^d\)*, arXiv:2502.16397v1 (23 February 2025). Theorems 1.1 and 2.4, Remark 2.4.
- [MSWZ] L. Mi, Y. Sun, P. Wang, J. Zhao, *Super power-law long time dynamical localization for nonlinear disordered Schrödinger equation*, arXiv:2612.26818v1 (16 December 2026). Section 1.1, Theorem 1.2, Lemma 4.2.
- [Si] B. Simon, *Almost periodic Schrödinger operators IV. The Maryland model*, Ann. Physics 159 (1985) 157–183. (8), (9), (2.23), Theorem 3 and Remark 1.
- [Sun] Y. Sun, *Slow information spreading in quasi-periodic quantum spin chains*, arXiv:2611.34827v1 (25 November 2026). Lemma 5.2.
- [WZ] X. Wu, Z. Zhang, *Long-time localization for discrete nonlinear Schrödinger equation with tangent potential*, Discrete Contin. Dyn. Syst. 56 (2026) 476–500. Introduction and Theorem 1.1 (the proofs are not openly available).
- [ZZ] S. Zhang, Z. Zhao, *Diffusion bound and reducibility for discrete Schrödinger equations with tangent potential*, Front. Math. China 7 (2012) 1213–1235. Abstract.
