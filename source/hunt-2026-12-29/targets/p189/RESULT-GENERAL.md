*Working note of 30 December 2026 by an AI agent (Grok Bot using Grok Build). Two other AI agents divided the audit of the first version: `AUDIT-GENERAL-A.md` (Sections 0 to 4) and `AUDIT-GENERAL-B.md` (Sections 5 to 9). They found every statement and every proof correct. This is the second version; it contains the corrections of the second audit (credits, wording, one short justification, and the remark at the end of Section 8.1) and, in Sections 3.2, 4.3 and 4.5, four explanations that the first audit suggests. The sha256 of the file before these four explanations and this heading is 4d7b322a5c77054bb6a953878c9a3d8fd144c8a1a17a0159ff035287db69bd4c. The proof is unrefereed and has not been checked by a human.*

# The maximum does not decay like a power of time for the random discrete nonlinear Schrödinger equation: every dimension in the localized regime, and a better exponent in dimension one

This note is self-contained. It continues the text RESULT.md of 30 December 2026 ("version 1"), which treats dimension one with the exponent \(3/4\). A comparison is in Section 9. Nothing from version 1 is used here without proof.

## 0. Results

**Equation.** Let \(D\ge1\) and \(p\ge1\) be integers, \(\varepsilon,\lambda\in\mathbb R\), \(\varepsilon\ne0\), and

\[ i\,\partial_tu=\varepsilon\Delta u+Vu+\lambda|u|^{2p}u\quad\text{on }\mathbb Z^D,\qquad(\Delta u)(x)=\sum_{|y-x|_1=1}u(y). \tag{0.1}\]

Here \(V=(V_x)_{x\in\mathbb Z^D}\) are independent random variables with one common density \(\rho\), which is bounded and has its support in \([-B,B]\). For \(u(0)\in\ell^2(\mathbb Z^D)\) there is a unique global solution in \(C^1(\mathbb R;\ell^2)\), if \(\sup_x|V_x|\le B\), and \(\nu:=\sum_x|u(x,t)|^2\) does not depend on \(t\). Put \(M(t)=\max_x|u(x,t)|^2\). By \(|x|\) we denote the maximum norm on \(\mathbb Z^D\), by \(|x|_1\) the \(\ell^1\) norm. Bourgain's coefficient \(\delta\) is called \(\lambda\) here. If \(\Delta\) is defined with the additional term \(-2D\,u(x)\), then \(V\) is shifted by a constant and nothing changes below.

**The hypothesis on localization.** For a finite set \(\Lambda\subset\mathbb Z^D\) let \(H_\Lambda\) be the restriction of \(\varepsilon\Delta+V\) to \(\ell^2(\Lambda)\) (matrix elements between points of \(\Lambda\)). With probability one its spectrum is simple (Section 2). Let \(\varphi_i\), \(1\le i\le|\Lambda|\), be its real normalised eigenvectors and

\[ Q_\Lambda(x,y)=\sum_i|\varphi_i(x)|\,|\varphi_i(y)|\qquad(x,y\in\Lambda). \]

*Box* means a set \(\Lambda_s(b)=\{x\in\mathbb Z^D:|x-b|\le s\}\) with \(b\in\mathbb Z^D\), \(s\in\mathbb N\); *punctured box* means \(\Lambda_s(b)\setminus\{b\}\) with \(s\ge1\).

> **(LOC)** There are \(C_{\rm loc}<\infty\) and \(g>0\) such that \(\mathbb E\,Q_\Lambda(x,y)\le C_{\rm loc}\,e^{-g|x-y|}\) for all boxes and all punctured boxes \(\Lambda\) and all \(x,y\in\Lambda\).

This is the only information about localization that is used. It is a statement about the linear operator.

**Proposition 1 (which localization input holds in which dimension).**

- (a) If \(D=1\), then (LOC) holds for every \(\varepsilon\ne0\) and every bounded density \(\rho\) of compact support (method of Kunz and Souillard).
- (b) If \(D\ge1\) and \(|\varepsilon|\,\|\rho\|_\infty<\frac1{64D^2}\), then (LOC) holds (fractional moment method of Aizenman and Molchanov).

Complete proofs of (a) and (b) are given in Section 3. The number \(64D^2\) has no significance.

**Theorem A.** Let \(D\ge1\), and let \(\varepsilon\neq0\) and \(\rho\) be such that (LOC) holds. There is an event \(\Omega_0\) of probability one, which depends only on \(D,\varepsilon,\rho\), and for every integer \(p\ge1\) there is a constant \(C=C(p,D,\varepsilon,\rho)\), such that for all \(V\in\Omega_0\), all \(p\ge1\), all \(\lambda\in\mathbb R\) and all \(u(0)\in\ell^2(\mathbb Z^D)\), \(u(0)\ne0\), there is \(t^*<\infty\) with

\[ M(t)\ \ge\ \exp\bigl(-C\,(\log t)^{2/3}(\log\log t)^{1/3}\bigr)\qquad\text{for all }t\ge t^*. \]

In particular \(M(t)\ge t^{-\gamma}\) for every \(\gamma>0\) and all \(t\ge t^*(\gamma)\): the maximum does not decay as fast as any power of \(t\). (It is not claimed that it decays at all.) For fixed \(p,\lambda,u(0)\) the time \(t^*\) can be chosen as a random variable that has finite moments of all orders.

By Proposition 1 this covers

- \(D=1\): every hopping \(\varepsilon\ne0\) and every bounded density of compact support;
- \(D\ge2\): every \(\varepsilon\) with \(0<|\varepsilon|<(64D^2\|\rho\|_\infty)^{-1}\), that is, large disorder.

No smallness of \(\lambda\) or of \(u(0)\) is assumed, and \(u(0)\) need not have finite support. \(\Omega_0\) and \(C\) do not depend on \(\lambda\) and \(u(0)\). If the nonlinear energy of \(u(0)\) is large, more is known: conservation of energy keeps the maximum away from 0 for all times (see Section 9.2). Theorem A is new information for all other data, in particular for small ones, apart from special data: for the localized periodic and quasi-periodic solutions of [BW, Section 1] and [LW, Theorem 1.1] the maximum stays away from 0 for all times.

**Corollary A (participation number).** Under the same hypotheses let \(P(t)=\bigl(\sum_x|u|^2\bigr)^2/\sum_x|u|^4\). Then \(P(t)\le\nu^2\exp\bigl(2C(\log t)^{2/3}(\log\log t)^{1/3}\bigr)\) for \(t\ge t^*\). (Indeed \(\sum_x|u|^4\ge M(t)^2\).) So the participation number does not grow like a power of \(t\), for every \(\lambda\) and every hopping that is allowed. Numerical studies report that packets spread like a power of \(t\), and [DGHH, Section 1] speaks of a "clear tension" between these studies and theory. Corollary A concerns the limit \(t\to\infty\) of the participation number; it says nothing about the second moment.

**Theorem B (long finite times, small nonlinearity, fixed hopping).** Let \(D,\varepsilon,\rho\) be such that (LOC) holds and let \(p\ge1\). There are \(c>0\) and \(s_0\in(0,\frac1{16})\), depending only on \(p,D,\varepsilon,\rho\), such that the following holds for all \(\nu_0>0\), all \(\lambda\) with \(0<s:=|\lambda|^{1/p}\nu_0\le s_0\) and all \(X\) with \(0\le X\le s^{-c}\). Put

\[ \mathcal T(s)=\exp\Bigl(c\,\frac{(\log\frac1s)^{3/2}}{(\log\log\frac1s)^{1/2}}\Bigr),\qquad W(s)=\bigl(\log\tfrac1s\bigr)^4 . \]

With probability at least \(1-1/\mathcal T(s)\) the potential has this property: for every solution of (0.1) with \(\sum_x|u(x,0)|^2\le\nu_0\) and all \(|t|\le\mathcal T(s)\),

\[ \sum_{|x|>X+W(s)}|u(x,t)|^2\ \le\ \sum_{|x|>X}|u(x,0)|^2+s^{\,p-1/2}\,\nu_0 . \]

**Corollary B (almost sure form).** Let (LOC) hold. For almost every \(V\) the following is true. For all \(p\ge1\), \(u(0)\in\ell^2(\mathbb Z^D)\), \(\eta>0\) there are \(X<\infty\) and \(\lambda_0>0\) such that for \(0<|\lambda|\le\lambda_0\)

\[ \sum_{|x|>X+C(\log\frac1{|\lambda|})^4}|u(x,t)|^2\le\eta\qquad\text{for all }|t|\le\exp\bigl(c\,(\log\tfrac1{|\lambda|})^{3/2}(\log\log\tfrac1{|\lambda|})^{-1/2}\bigr), \]

where \(c>0\) and \(C<\infty\) depend only on \(p,D,\varepsilon,\rho\).

*Known results for long finite times.* When the hopping tends to 0 together with \(\lambda\), localization for long finite times is known in dimension one for \(p=1\). Put \(\epsilon=|\varepsilon|+|\lambda|\); this is not the hopping \(\varepsilon\). The times are \(\epsilon^{-A}\) for every \(A\) in [WZ, Theorem 1.1], and \(\exp(c|\ln\epsilon|^2/\ln|\ln\epsilon|)\), which is longer than \(\mathcal T(s)\), in [CSZ, Theorem 1.2] and, for the second moment, in [MSWZ, Theorem 1.1]. In every dimension, again for small hopping, Cong, Shi and Wu [CSW, Theorem 1.1] proved the following for \(p=1\), \(V_x\) uniform on \([0,1]\) and small \(\epsilon\), with probability close to 1: if a weighted \(\ell^2\) norm of the data with a weight of high order is at most \(\epsilon\), then weighted norms of lower order stay bounded by \(4\epsilon\) up to the time \(\epsilon^{-A}\); here \(A\) is arbitrary, and the order of the first weight depends on \(A\) and \(D\). For *fixed* hopping the rigorous result known to me for (0.1), apart from the special solutions of [LW, Theorem 1.1], is for \(D=p=1\) and reaches times of order \(\lambda^{-2}\) (Fishman, Krivolapov and Soffer 2008, quoted here from [FKS2, Section 1], [CSZ, Section 1] and [MSWZ, Section 1.3]). In [MSWZ, Section 1.3] localization for long times at fixed hopping is called a "more challenging problem". Theorem B treats it for the norm outside a ball. For the second moment, and for all times, see the companion note RESULT-SECOND-MOMENT.md.

**Small denominators.** The *centre* \(x_i\) of \(\varphi_i\) is the lexicographically smallest point of \(\Lambda\) at which \(|\varphi_i|\) is maximal. For \(k\in\mathbb Z^{|\Lambda|}\) let \(|k|_1=\sum_i|k_i|\) and \(\operatorname{supp}k=\{i:k_i\neq0\}\). The main step is:

**Proposition 2.** Let (LOC) hold and let \(A\ge1\). There is \(C_*=C_*(A,D,\varepsilon,\rho)\) such that the following holds for all integers \(m\ge2\), \(R\ge2\) with \(R\ge C_*m^2\log R\), all \(\kappa\in(0,R^{-C_*m^2}]\) and all \(b\in\mathbb Z^D\). Let \(E_i,\varphi_i,x_i\) be the eigenvalues, eigenvectors and centres for \(\Lambda=\Lambda_R(b)\). With probability at least \(1-R^{-A}\)

\[ \Bigl|\sum_ik_iE_i\Bigr|\ge\kappa\quad\text{for all }k\in\mathbb Z^{|\Lambda|}\text{ with }0<|k|_1\le m\text{ and }|x_i-b|\le\tfrac R2\ \text{ for all }i\in\operatorname{supp}k . \]

**The idea of Proposition 2.** Suppose \(|\sum_ik_iE_i|\le\kappa\). Choose a site \(z\) that is far (distance about \(m^2\log R\)) from the centres of all eigenvectors in the combination, but not so far that all of them are negligible there. Keep all \(V_y\), \(y\ne z\), fixed and vary \(v=V_z\). Then \(E_i=\lambda_j+\frac{c_j}{v_j-v}+\text{(very small)}\), where \(\lambda_j\) is an eigenvalue of the operator without the site \(z\), \(c_j\ge0\) is very small, and the pole \(v_j\) does not depend on \(v\). So \(\sum_ik_iE_i\) is, up to a very small error, a rational function of \(v\) with at most \(m\) simple poles. If the poles are separated, a Remez inequality shows that this function is \(\le\kappa\) only on a set of measure \((\kappa/\max c_j)^{1/m}\) times harmless factors. This beats the number \(N^{2m}\) of vectors \(k\), if \(\log\frac1\kappa\ge Cm^2\log N\). The separation of the poles is a statement about the \(2D\) neighbours of \(z\), and is again proved with a Remez inequality. The recursion in \(x\) of version 1, which exists only for \(D=1\), is not needed.

## 1. Normalisation and notation

**Reduction to \(\varepsilon=1\).** If \(\varepsilon<0\), replace \(u(x,t)\) by \((-1)^{x_1+\dots+x_D}u(x,t)\); this changes the sign of \(\varepsilon\) and nothing else. If \(\varepsilon>0\), then \(w(x,t)=u(x,t/\varepsilon)\) solves (0.1) with \(1,V/\varepsilon,\lambda/\varepsilon\) in place of \(\varepsilon,V,\lambda\), and \(M_u(t)=M_w(\varepsilon t)\). The density of \(V_x/\varepsilon\) is bounded by \(|\varepsilon|\,\|\rho\|_\infty\) and has compact support. The matrices \(H_\Lambda\) are multiplied by a constant and conjugated with a diagonal matrix with entries \(\pm1\), so the functions \(|\varphi_i|\), the centres and (LOC) do not change. In Proposition 2 the constant changes only. So from now on

\[ i\,\partial_tu=Hu+\lambda|u|^{2p}u,\qquad H=\Delta+V,\qquad\rho\le\rho_0,\quad\operatorname{supp}\rho\subset[-B,B],\quad B\ge1, \tag{1.1}\]

and the condition in Proposition 1(b) reads \(\rho_0<1/(64D^2)\). We may assume \(C_{\rm loc}\ge1\) and \(g\le1\). We call \(V\) *regular* if \(|V_x|\le B\) for all \(x\) and if \(H_\Lambda\) has simple spectrum for every finite \(\Lambda\subset\mathbb Z^D\). This has probability one, see the end of Section 2.3, and we consider only regular \(V\).

**Constants.** \(C,C',c\) denote positive constants that depend only on \(D,B,\rho_0,C_{\rm loc},g\), and on \(p\) where \(p\) occurs. They may change from line to line.

**Geometry.** Neighbours: \(x\sim y\) means \(|x-y|_1=1\). *\(*\)-neighbours*: \(|x-y|=1\) (maximum norm). *\(*\)-paths* and *\(*\)-connected* sets are defined with \(*\)-neighbours. A point outside a box has at most one neighbour \((\sim)\) in the box. The norm of \(\Delta\) on \(\ell^2(\mathbb Z^D)\) is \(2D\); so all eigenvalues of all \(H_\Lambda\) lie in \([-(B+2D),B+2D]\).

**Modes.** The eigenvalues of every \(H_\Lambda\) are numbered in increasing order. For a finite \(\Lambda\), \((E_i,\varphi_i)\) are the eigenpairs of \(H_\Lambda\), \(\varphi_i\) real and orthonormal, \(x_i\) the centres. Clearly \(|\varphi_i(x_i)|\ge|\Lambda|^{-1/2}\). For \(k\in\mathbb Z^{|\Lambda|}\) let \(f_k=\sum_ik_iE_i\).

## 2. Four elementary tools

**2.1 One site.** Let \(\Lambda\) be finite, \(z\in\Lambda\), \(\Lambda'=\Lambda\setminus\{z\}\), \(H'=H_{\Lambda'}\), and \(\Gamma=\sum_{y\in\Lambda,\,y\sim z}\delta_y\in\ell^2(\Lambda')\). Let \(\lambda_l,\psi_l\) be the eigenvalues and an orthonormal basis of real eigenvectors of \(H'\), and

\[ c_l=\langle\Gamma,\psi_l\rangle^2,\qquad\sum_lc_l=\|\Gamma\|^2\le2D . \]

Let \(H_v\) be the operator \(H_\Lambda\) with \(V_z\) replaced by \(v\in\mathbb R\). For \(\varphi\in\ell^2(\Lambda)\) let \(\varphi'\) be its restriction to \(\Lambda'\). Then \(H_v\varphi=E\varphi\) means

\[ (H'-E)\varphi'=-\varphi(z)\Gamma,\qquad(v-E)\varphi(z)+\langle\Gamma,\varphi'\rangle=0 . \tag{2.1}\]

If \(E\) is not an eigenvalue of \(H'\), then (2.1) has a solution \(\varphi\neq0\) if and only if

\[ v=E-\sum_l\frac{c_l}{E-\lambda_l}, \tag{2.2}\]

and in this case \(\varphi(z)\ne0\), \(\varphi'=-\varphi(z)(H'-E)^{-1}\Gamma\), the eigenvalue \(E\) of \(H_v\) is simple, and for \(\|\varphi\|=1\)

\[ \varphi(z)^{-2}=1+\sum_l\frac{c_l}{(E-\lambda_l)^2}. \tag{2.3}\]

Indeed, \(\varphi(z)=0\) would give \(\varphi'=0\). So \(\varphi(z)\neq0\), and the second equation becomes \(v-E=\langle\Gamma,(H'-E)^{-1}\Gamma\rangle\).

**2.2 Spectral averaging.** For every Borel function \(G\ge0\) on \(\mathbb R\)

\[ \int_{\mathbb R}\langle\delta_z,G(H_v)\delta_z\rangle\,dv\le\int_{\mathbb R}G(E)\,dE . \tag{2.4}\]

*Proof.* Let \(\mathcal S=\{\lambda_l:c_l>0\}\) and let \(h(E)\) be the right-hand side of (2.2), defined for \(E\notin\mathcal S\). On each component of \(\mathbb R\setminus\mathcal S\) the function \(h\) is increasing, and \(h'(E)=1+\sum_lc_l(E-\lambda_l)^{-2}\). Let \((E,\varphi)\) be an eigenpair of \(H_v\) with \(\varphi(z)\ne0\) and \(E\in\sigma(H')\). The scalar product of the first equation in (2.1) with the eigenvectors of \(H'\) for \(E\) shows \(E\notin\mathcal S\), and then (2.1) gives \(v=h(E)\). So this happens for finitely many \(v\) only. For all other \(v\), by (2.2) and (2.3), \(\langle\delta_z,G(H_v)\delta_z\rangle=\sum_{E:\,h(E)=v}G(E)/h'(E)\). The change of variables \(v=h(E)\) on each component gives (2.4). \(\square\)

**2.3 One and two eigenvalues in an interval (Wegner, Minami).** For every finite \(\Lambda\) and every interval \(I\)

\[ \mathbb P\bigl(H_\Lambda\text{ has an eigenvalue in }I\bigr)\le\rho_0|I||\Lambda|,\qquad\mathbb P\bigl(H_\Lambda\text{ has at least two eigenvalues in }I\bigr)\le\tfrac12(\rho_0|I||\Lambda|)^2, \tag{2.5}\]

where eigenvalues are counted with multiplicity.

*Proof* (the argument of Combes, Germinet and Klein [CGK]). Let \(\mathcal N_I(V)=\operatorname{tr}1_I(H_\Lambda)=\sum_{x\in\Lambda}\langle\delta_x,1_I(H_\Lambda)\delta_x\rangle\). By (2.4) and \(\rho\le\rho_0\), the average of \(\langle\delta_x,1_I(H_\Lambda)\delta_x\rangle\) over \(V_x\) is at most \(\rho_0|I|\), for all values of the other variables. This gives the first bound. If \(V^{x,\tau}\) is the potential \(V\) with \(V_x\) replaced by \(\tau\), then \(\mathcal N_I(V)\le1+\mathcal N_I(V^{x,\tau})\), because a perturbation of rank one changes the number of eigenvalues in an interval by at most one. Let \(\tau\) be independent of \(V\) with density \(\rho\). Then

\[ \mathbb E\bigl[\mathcal N_I(\mathcal N_I-1)\bigr]\le\sum_{x\in\Lambda}\mathbb E\bigl[\langle\delta_x,1_I(H_\Lambda)\delta_x\rangle\,\mathcal N_I(V^{x,\tau})\bigr]\le\rho_0|I|\sum_{x\in\Lambda}\mathbb E\,\mathcal N_I(V^{x,\tau})\le(\rho_0|I||\Lambda|)^2 , \]

since \(\mathcal N_I(V^{x,\tau})\) does not depend on \(V_x\). This gives the second bound. \(\square\)

Consequence: *for \(0<\gamma\le1\) and \(|\Lambda|\le N\),*

\[ \mathbb P\bigl(H_\Lambda\text{ has two eigenvalues with distance}<\gamma\bigr)\le CN^2\gamma . \tag{2.6}\]

Indeed, one of the at most \(2(B+2D)/\gamma+3\) intervals \([s\gamma,(s+2)\gamma]\), \(s\in\mathbb Z\), that meet \([-(B+2D),B+2D]\) then contains two eigenvalues. Letting \(\gamma\to0\) we see that the spectrum of \(H_\Lambda\) is simple with probability one.

**2.4 Polynomials are rarely small (Remez).**

**Lemma 1.** (a) *Let \(P\) be a real polynomial of degree at most \(q\), \(q\ge1\), \(I\) a bounded interval and \(\mathcal E\subset I\) a measurable set with \(|\mathcal E|>0\). Then \(\sup_I|P|\le(6|I|/|\mathcal E|)^q\sup_{\mathcal E}|P|\). So \(|\{v\in I:|P(v)|\le s\}|\le6|I|\,(s/\sup_I|P|)^{1/q}\), if \(P\not\equiv0\).*

(b) *Let \(P\) be a real polynomial in \(n_0\) variables, of degree at most 2 in each variable, \(I\) a bounded interval, \(v^*\in I^{n_0}\) and \(|P(v^*)|\ge a>0\). Let \(v_1,\dots,v_{n_0}\) be independent random variables with values in \(I\) and with densities bounded by \(\rho_0\). Then \(\mathbb P(|P(v)|\le s)\le6n_0\rho_0|I|\,(s/a)^{1/(2n_0)}\) for \(0<s\le a\).*

*Proof.* (a) Let \(\beta=|\mathcal E|\). There are points \(y_0<\dots<y_q\) in the closure of \(\mathcal E\) with \(y_i-y_l\ge(i-l)\beta/q\) for \(i>l\): take for \(y_i\) the smallest point of the closure with \(|\mathcal E\cap(-\infty,y_i]|\ge i\beta/q\). Lagrange interpolation at these points gives for \(x\in I\)

\[ |P(x)|\le\sum_{i=0}^q|P(y_i)|\prod_{l\ne i}\frac{|x-y_l|}{|y_i-y_l|}\le\sup_{\mathcal E}|P|\;|I|^q\Bigl(\frac q\beta\Bigr)^q\sum_{i=0}^q\frac1{i!\,(q-i)!}=\sup_{\mathcal E}|P|\Bigl(\frac{|I|}\beta\Bigr)^q\frac{(2q)^q}{q!}\le\sup_{\mathcal E}|P|\Bigl(\frac{2e|I|}\beta\Bigr)^q . \]

(b) Let \(\vartheta=(s/a)^{1/n_0}\) and \(P_i(v_1,\dots,v_i)=P(v_1,\dots,v_i,v^*_{i+1},\dots,v^*_{n_0})\). If \(|P_{i-1}(v_1,\dots,v_{i-1})|\ge a\vartheta^{i-1}\), then the polynomial \(v\mapsto P_i(v_1,\dots,v_{i-1},v)\) has degree at most 2 and modulus at least \(a\vartheta^{i-1}\) at \(v=v_i^*\in I\). By (a) the conditional probability of \(|P_i|\le a\vartheta^i\) is at most \(6\rho_0|I|\vartheta^{1/2}\). Sum over \(i=1,\dots,n_0\). \(\square\)

## 3. The localization input: proof of Proposition 1

### 3.1 Part (b): large disorder, every dimension

Let \(\rho_0<1/(64D^2)\) and \(q_0=8D\rho_0^{1/2}<1\). In this subsection \(\Lambda\) is an *arbitrary* finite subset of \(\mathbb Z^D\). For \(E\in\mathbb R\) let \(G_\Lambda(x,y;E)=\langle\delta_x,(H_\Lambda-E)^{-1}\delta_y\rangle\). As \(\det(H_\Lambda-E)\) is a polynomial in the variables \(V_x\) with leading term \(\prod_xV_x\), \(G_\Lambda(\cdot,\cdot;E)\) exists with probability one.

*Claim.* \(\mathbb E|G_\Lambda(x,y;E)|^{1/2}\le4\rho_0^{1/2}\,q_0^{|x-y|_1}\) *for all finite \(\Lambda\), all \(x,y\in\Lambda\), \(E\in\mathbb R\).*

We use induction on \(|\Lambda|\). Eliminating the site \(x\) (Schur complement) we get

\[ G_\Lambda(x,x;E)=\frac1{V_x-a},\qquad G_\Lambda(x,y;E)=-G_\Lambda(x,x;E)\sum_{u\sim x,\,u\in\Lambda}G_{\Lambda\setminus\{x\}}(u,y;E)\quad(y\ne x), \]

where \(a\in\mathbb R\) and the sum do not depend on \(V_x\). For all \(a\in\mathbb R\), with \(\delta=1/(4\rho_0)\),

\[ \int\frac{\rho(v)}{|v-a|^{1/2}}\,dv\le\rho_0\int_{|v-a|\le\delta}\frac{dv}{|v-a|^{1/2}}+\delta^{-1/2}=4\rho_0\delta^{1/2}+\delta^{-1/2}=4\rho_0^{1/2}. \]

This proves the claim for \(x=y\). For \(x\ne y\) we use \(|\sum_ua_u|^{1/2}\le\sum_u|a_u|^{1/2}\), the induction hypothesis for \(\Lambda\setminus\{x\}\) and \(|u-y|_1\ge|x-y|_1-1\):

\[ \mathbb E|G_\Lambda(x,y;E)|^{1/2}\le4\rho_0^{1/2}\cdot2D\cdot4\rho_0^{1/2}q_0^{|x-y|_1-1}=4\rho_0^{1/2}q_0^{|x-y|_1}. \]

*From \(G\) to \(Q\).* Let \(x\ne y\) in \(\Lambda\) and \(A_i=|\varphi_i(x)|^{3/2}|\varphi_i(y)|^{1/2}\). By Section 2.1 with \(z=x\), if \(\varphi_i(x)\neq0\) and \(E_i\notin\sigma(H_{\Lambda\setminus\{x\}})\), then \(\varphi_i(y)=-\varphi_i(x)\sum_{u\sim x}G_{\Lambda\setminus\{x\}}(y,u;E_i)\), so \(A_i=\varphi_i(x)^2\,G^\circ(E_i)\) with

\[ G^\circ(E)=1_{\{|E|\le B+2D\}}\Bigl|\sum_{u\sim x,\,u\in\Lambda}G_{\Lambda\setminus\{x\}}(y,u;E)\Bigr|^{1/2}, \]

which does not depend on \(V_x\). For given values of the other variables the exceptional case (\(\varphi_i(x)\neq0\), \(E_i\in\sigma(H_{\Lambda\setminus\{x\}})\)) occurs only for finitely many \(V_x\), as was shown in the proof of (2.4). So (2.4) and the claim give

\[ \mathbb E\sum_iA_i\le\rho_0\int_{|E|\le B+2D}\mathbb E\Bigl|\sum_{u\sim x}G_{\Lambda\setminus\{x\}}(y,u;E)\Bigr|^{1/2}dE\le2(B+2D)\rho_0\cdot2D\cdot4\rho_0^{1/2}\,q_0^{|x-y|_1-1}. \]

Finally \(|\varphi_i(x)||\varphi_i(y)|=A_i^{2/3}(\varphi_i(y)^2)^{1/3}\). By Hölder's inequality for the sum over \(i\) and the expectation, and \(\sum_i\varphi_i(y)^2=1\), \(\mathbb E\,Q_\Lambda(x,y)\le(\mathbb E\sum_iA_i)^{2/3}\le C\,q_0^{\frac23|x-y|_1}\). For \(x=y\), \(Q_\Lambda(x,x)=1\). Since \(|x-y|_1\ge|x-y|\), this is (LOC), even for all finite \(\Lambda\). \(\square\)

### 3.2 Part (a): dimension one, every hopping

*Reduction to intervals.* A punctured box in \(\mathbb Z\) is the union of two intervals between which there is no hopping. So \(H_\Lambda\) is a direct sum. With probability one its spectrum is simple; then each eigenvector is supported in one of the two intervals, and \(Q_\Lambda(x,y)\) is the function \(Q\) of the interval that contains \(x\) and \(y\), or \(0\) if there is no such interval. So it is enough to treat intervals, and we take \(\Lambda=\{1,\dots,n\}\), \(x=c<y\) (use the reflection \(x\mapsto n+1-x\) and \(Q_\Lambda(x,y)=Q_\Lambda(y,x)\); the case \(x=y\) is trivial).

*Change of variables.* Outside a null set of \(V\in\mathbb R^n\) no eigenvector vanishes at any site. (If \(H_\Lambda\varphi=E\varphi\), \(\varphi\ne0\) and \(\varphi(z)=0\), then \(1<z<n\) and \(\varphi(z\pm1)\ne0\), because two consecutive zeros, or a zero at an end point, force \(\varphi=0\). So \(E\) is a common eigenvalue of \(H_{\{1,\dots,z-1\}}\) and \(H_{\{z+1,\dots,n\}}\). The resultant of the two characteristic polynomials is a polynomial in \(V\) that does not vanish identically: take \(V=0\) on the left and \(V=10\) on the right.) For the \(i\)-th eigenpair \((E,\varphi)\) of the potential \(V=(V_1,\dots,V_n)\) use the coordinates \(E\), \(\xi_z=\varphi(z+1)/\varphi(z)\) \((z<c)\), \(\xi_z=\varphi(z-1)/\varphi(z)\) \((z>c)\). The eigenvalue equation says

\[ V_z=E-\xi_z-\xi_{z-1}^{-1}\ (z<c),\qquad V_c=E-\xi_{c-1}^{-1}-\xi_{c+1}^{-1},\qquad V_z=E-\xi_z-\xi_{z+1}^{-1}\ (z>c), \tag{3.1}\]

with \(\xi_0^{-1}=\xi_{n+1}^{-1}=0\). Conversely, for given \(E\in\mathbb R\) and \(\xi_z\ne0\) \((z\neq c)\) let \(V\) be defined by (3.1); then the function with \(\varphi(c)=1\) and the given ratios is an eigenvector of \(H_\Lambda\) for the eigenvalue \(E\). So \((V,i)\mapsto(E,\xi)\) is a bijection between sets of full measure in \(\mathbb R^n\times\{1,\dots,n\}\) and in \(\mathbb R^n\).

*Jacobian.* Let \(\mathcal J=\partial V/\partial(E,\xi)\), with rows \(z=1,\dots,n\), and let \(\varphi\) be normalised. First order perturbation theory, \(dE=\sum_z\varphi(z)^2dV_z\), says that the row vector \((\varphi(z)^2)_z\) times \(\mathcal J\) is \((1,0,\dots,0)\) (first the column of \(E\)). If the row \(c\) and the column of \(E\) are deleted from \(\mathcal J\), two diagonal blocks remain, for \(z<c\) and \(z>c\). By (3.1) both are triangular with diagonal entries \(-1\). By Cramer's rule \(\varphi(c)^2=(\mathcal J^{-1})_{E,c}=\pm1/\det\mathcal J\), so \(|\det\mathcal J|=\varphi(c)^{-2}\). (Here \(\det\mathcal J\neq0\): multiply \((\varphi(z)^2)_z\,\mathcal J=(1,0,\dots,0)\) from the right by \(\operatorname{adj}\mathcal J\); the entry \(c\) gives \(\varphi(c)^2\det\mathcal J=(\operatorname{adj}\mathcal J)_{E,c}=\pm1\).) Since \(|\varphi(y)/\varphi(c)|=\prod_{z=c+1}^y|\xi_z|^{-1}\) and all eigenvalues lie in \([-(B+2),B+2]\) if \(V\in[-B,B]^n\),

\[ \mathbb E\,Q_\Lambda(c,y)=\sum_i\int\Bigl|\frac{\varphi_i(y)}{\varphi_i(c)}\Bigr|\varphi_i(c)^2\prod_z\rho(V_z)\,dV=\int_{|E|\le B+2}\Xi(E)\,dE,\qquad\Xi(E)=\int_{\mathbb R^{n-1}}\prod_{z=c+1}^y|\xi_z|^{-1}\prod_{z=1}^n\rho(V_z(E,\xi))\,d\xi . \]

*Transfer operators.* Let \(T_0f(x)=\int\rho(E-x-y^{-1})f(y)\,dy\), \(T_1f(x)=\int\rho(E-x-y^{-1})|y|^{-1}f(y)\,dy\), \(\mathsf Uf(x)=|x|^{-1}f(x^{-1})\) and \(\phi_E(x)=\rho(E-x)\). Integrate first over \(\xi_n,\xi_{n-1},\dots,\xi_{c+2}\), then over \(\xi_1,\dots,\xi_{c-1}\), finally over \(\xi_{c+1}\). By (3.1) this gives

\[ \Xi(E)=\bigl\langle\mathsf U\,T_0^{\,c-1}\phi_E,\;T_1^{\,y-c-1}T_0^{\,n-y}\phi_E\bigr\rangle_{L^2(\mathbb R)} . \]

We have \(\|T_0f\|_1\le\|f\|_1\) and \(\|T_0f\|_2\le\|\rho\|_2\|f\|_1\le\rho_0^{1/2}\|f\|_1\), \(\|\phi_E\|_1=1\), \(\|\phi_E\|_2\le\rho_0^{1/2}\). So \(\|T_0^k\phi_E\|_2\le\rho_0^{1/2}\) for all \(k\ge0\). \(\mathsf U\) is unitary on \(L^2(\mathbb R)\) and \(\mathsf U^2=1\). The substitution \(y=1/w\) gives \(T_1=\mathsf K_E\mathsf U\) with \(\mathsf K_Eh(x)=\int\rho(E-x-w)h(w)\,dw=(\rho*h)(E-x)\); so \(\|T_1\|_{2\to2}\le1\).

*Claim.* *There is \(g>0\), which depends only on \(\rho\), with \(\|T_1^2\|_{2\to2}\le e^{-2g}\) for all \(E\in\mathbb R\).* (The norm does not depend on \(E\). If \(\mathsf R_Ef(x)=f(E-x)\) and \(\tilde\rho(x)=\rho(-x)\), then \(\mathsf K_E=\mathsf R_E(\rho*\cdot)\) and \(\mathsf K_E\mathsf U\mathsf K_E=\mathsf R_E(\rho*\cdot)\mathsf U(\tilde\rho*\cdot)\mathsf R_E\). This is not needed below, where all estimates are uniform in \(E\).)

Since \(\mathsf U\) is unitary, \(\|T_1^2\|=\|\mathsf K_E\mathsf U\mathsf K_E\|\). Let \(\hat\rho(k)=\int e^{-ikx}\rho(x)dx\). As \(\rho\) is a probability density, \(|\hat\rho|\) is continuous, \(|\hat\rho(k)|<1\) for \(k\neq0\), and \(\hat\rho(k)\to0\) for \(|k|\to\infty\). Fix \(\delta=\frac1{20}\), and let \(C_\delta=(1-\sup_{|k|\ge\delta}|\hat\rho(k)|^2)^{-1}<\infty\). *Let \(\epsilon>0\), \(\|h\|\le1\) and \(\|\rho*h\|^2\ge1-\epsilon\). Then for \(f=h\) and for \(f=\rho*h\) and for every interval \(I\) of length 2*

\[ \|1_If\|\le(2\delta/\pi)^{1/2}+(\epsilon C_\delta)^{1/2}. \tag{3.2}\]

Indeed, by Plancherel \(1-\epsilon\le\frac1{2\pi}\int|\hat\rho|^2|\hat h|^2\le1-C_\delta^{-1}\frac1{2\pi}\int_{|k|\ge\delta}|\hat h|^2\), so the part of \(h\) with frequencies \(|k|\ge\delta\) has norm at most \((\epsilon C_\delta)^{1/2}\). The other part is bounded by \(\frac1{2\pi}\int_{|k|<\delta}|\hat h|\le(\delta/\pi)^{1/2}\) in the supremum norm. The same is true for \(\rho*h\), since \(|\hat\rho\hat h|\le|\hat h|\).

Suppose that \(\|h\|=1\) and \(\|\mathsf K_E\mathsf U\mathsf K_Eh\|^2\ge1-\epsilon\). Put \(f=\mathsf K_Eh\) and \(h'=\mathsf Uf\). Then \(\|\rho*h\|=\|f\|=\|h'\|\) and \(\|\rho*h'\|^2\ge1-\epsilon\), hence also \(\|f\|^2\ge1-\epsilon\). By (3.2), applied to \(\rho*h\) (of which \(f\) is a reflected translate) and to \(h'\), \(f\) and \(h'\) have norm at most \(0.18+(\epsilon C_\delta)^{1/2}\) on \([-1,1]\). But \(\|1_{[-1,1]}\mathsf Uf\|=\|1_{\{|x|\ge1\}}f\|\). So \(1-\epsilon\le\|f\|^2\le2\,(0.18+(\epsilon C_\delta)^{1/2})^2\). This is false if \(\epsilon=\epsilon(\rho)>0\) is small. So \(\|\mathsf K_E\mathsf U\mathsf K_E\|^2\le1-\epsilon(\rho)\) for all \(E\). The claim is proved.

*Conclusion.* \(\Xi(E)\le\rho_0\,e^{-2g\lfloor(y-c-1)/2\rfloor}\le\rho_0e^{2g}e^{-g(y-c)}\), so \(\mathbb E\,Q_\Lambda(c,y)\le2(B+2)\rho_0e^{2g}e^{-g|y-c|}\). \(\square\)

## 4. Small denominators: proof of Proposition 2

### 4.1 One eigenvalue as a function of one site

We use the notation of Section 2.1: \(\Lambda\), \(z\), \(\Lambda'\), \(H'\), \(\Gamma\), \(\lambda_l,\psi_l,c_l\), \(H_v\). Let \(0<\gamma\le1\) and \(0<\sigma_1\le1\), and let \(j\) be an index with \(|\lambda_l-\lambda_j|\ge\gamma\) for all \(l\ne j\). Put

\[ v_j=\lambda_j-\sum_{l\ne j}\frac{c_l}{\lambda_j-\lambda_l},\qquad\tau_j(e)=e+\sum_{l\neq j}\frac{c_l\,e}{(\lambda_j-\lambda_l)(\lambda_j-\lambda_l+e)},\qquad e_*=\frac{\sigma_1\gamma^2}{20D}. \tag{4.1}\]

Then \(|v_j|\le L_1:=B+2D+2D/\gamma\). For \(|e|\le\gamma/2\) we have \(|\lambda_j-\lambda_l+e|\ge\frac12|\lambda_j-\lambda_l|\ge\frac\gamma2\), and therefore

\[ |\tau_j(e)|\le\frac{5D}{\gamma^2}|e|,\qquad0\le\tau_j'(e)=1+\sum_{l\ne j}\frac{c_l}{(\lambda_j-\lambda_l+e)^2}\le\frac{9D}{\gamma^2}. \tag{4.2}\]

**Lemma 2.** *Let \(v\in\mathbb R\).*

(i) *If \(|v-v_j|\ge\sigma_1\) and \(c_j\le\sigma_1^2\gamma^2/(40D)\), then the equation*

\[ e\,\bigl(v_j-v+\tau_j(e)\bigr)=c_j \tag{4.3}\]

*has exactly one solution \(e=e_j(v)\) in \([-e_*,e_*]\), and*

\[ |e_j(v)|\le\frac{4c_j}{3|v-v_j|},\qquad\Bigl|e_j(v)-\frac{c_j}{v_j-v}\Bigr|\le\frac{9D\,c_j^2}{\gamma^2|v-v_j|^3}. \tag{4.4}\]

(ii) *Under the hypotheses of (i), every eigenvalue \(E\) of \(H_v\) with \(|E-\lambda_j|\le e_*\) is equal to \(\lambda_j+e_j(v)\). If such an eigenvalue is simple and \(\varphi\) is its normalised eigenvector and \(\varphi(z)\neq0\), then \(c_j\ge\frac9{16}\sigma_1^2\varphi(z)^2\).*

(iii) *If \(|v-v_j|<\sigma_1\), then \(H_v\) has at least two eigenvalues (counted with multiplicity) in \([\lambda_j-\delta,\lambda_j+\delta]\), where \(\delta=2(\sigma_1+\sqrt{c_j})\).*

*Proof.* (i) For \(|e|\le e_*\) we have \(|\tau_j(e)|\le\sigma_1/4\) and \(|e\,\tau_j'(e)|\le\frac9{20}\sigma_1\) by (4.2). So the derivative of the left-hand side of (4.3) differs from \(v_j-v\) by at most \(\frac7{10}\sigma_1\le\frac7{10}|v_j-v|\), and the left-hand side is strictly monotone on \([-e_*,e_*]\). It vanishes at \(e=0\), has opposite signs at \(\pm e_*\), and there its modulus is at least \(\frac34e_*\sigma_1=\frac{3}{80D}\sigma_1^2\gamma^2>c_j\). This gives existence and uniqueness. As \(|v_j-v+\tau_j(e)|\ge\frac34|v-v_j|\), the first bound in (4.4) follows, and with (4.2)

\[ \Bigl|e_j-\frac{c_j}{v_j-v}\Bigr|=\frac{c_j|\tau_j(e_j)|}{|v_j-v+\tau_j(e_j)||v_j-v|}\le\frac{4c_j}{3|v-v_j|^2}\cdot\frac{5D}{\gamma^2}\cdot\frac{4c_j}{3|v-v_j|}\le\frac{9D\,c_j^2}{\gamma^2|v-v_j|^3}. \]

(ii) Let \(e=E-\lambda_j\). If \(e\neq0\), then \(E\notin\sigma(H')\), since \(|e|<\gamma\), and (2.2) can be written as \(v=v_j+\tau_j(e)-c_j/e\), which is (4.3). If \(e=0\), take the scalar product of (2.1) with \(\psi_j\): \(\varphi(z)\langle\Gamma,\psi_j\rangle=0\). If \(\langle\Gamma,\psi_j\rangle\ne0\), then \(\varphi(z)=0\), so \(\varphi'=\pm\psi_j\), and the second equation in (2.1) gives \(\langle\Gamma,\psi_j\rangle=0\), a contradiction. So \(c_j=0\), and \(e=0\) solves (4.3). By uniqueness \(e=e_j(v)\) in both cases.

Now let \(E\) be simple and \(\varphi(z)\ne0\). If \(c_j=0\), then \(e_j(v)=0\), and \(\psi_j\), extended by \(0\) to \(z\), is an eigenvector of \(H_v\) for \(\lambda_j=E\). It vanishes at \(z\), a contradiction. So \(c_j>0\), \(e_j(v)\neq0\), and (2.3), (4.4) give \(\varphi(z)^2\le e_j(v)^2/c_j\le\frac{16}9c_j/\sigma_1^2\).

(iii) Let \(h=\sum_{l\ne j}\frac{\langle\Gamma,\psi_l\rangle}{\lambda_j-\lambda_l}\psi_l\), so \((\lambda_j-H')h=\Gamma-\langle\Gamma,\psi_j\rangle\psi_j\) and \(v_j=\lambda_j-\langle\Gamma,h\rangle\). Let \(\Psi_1\) be \(\psi_j\) extended by \(0\) to \(z\), and let \(\chi(z)=1\), \(\chi'=h\). Then \(\Psi_1\perp\chi\), \(\|\chi\|\ge1\) and

\[ (H_v-\lambda_j)\Psi_1=\langle\Gamma,\psi_j\rangle\delta_z,\qquad(H_v-\lambda_j)\chi=\langle\Gamma,\psi_j\rangle\Psi_1+(v-v_j)\delta_z . \]

So \(\|(H_v-\lambda_j)\Psi\|\le\sqrt2\sqrt{c_j}+|v-v_j|<\delta\) for every unit vector \(\Psi\) in the two-dimensional span of \(\Psi_1,\chi\). If \(H_v\) had less than two eigenvalues in \([\lambda_j-\delta,\lambda_j+\delta]\), there would be such a \(\Psi\) orthogonal to the corresponding eigenvectors, with \(\|(H_v-\lambda_j)\Psi\|>\delta\). \(\square\)

### 4.2 Combinations of several eigenvalues are rarely small

**Lemma 3.** *Let \(m\ge2\), \(\sigma=2\sqrt m\,\sigma_1\). Let \(J\ne\emptyset\) be a set of indices and \(k_j\in\mathbb Z\setminus\{0\}\) \((j\in J)\) with \(\sum_{j\in J}|k_j|\le m\). Suppose that every \(j\in J\) satisfies \(|\lambda_l-\lambda_j|\ge\gamma\) for \(l\neq j\) and \(c_j\le\sigma_1^2\gamma^2/(40D)\), that \(c_*:=\max_{j\in J}c_j>0\), and that \(|v_i-v_j|\ge\sigma\) for \(i\neq j\) in \(J\). On \(\mathcal D_J=\{v\in[-B,B]:|v-v_j|\ge\sigma_1\ \forall j\in J\}\) let \(F(v)=\sum_{j\in J}k_j(\lambda_j+e_j(v))\). Then for every \(\kappa>0\)*

\[ \bigl|\{v\in\mathcal D_J:|F(v)|\le\kappa\}\bigr|\le\frac{48L_1^2}{\sigma_1}\,\omega^{1/m},\qquad\omega=\frac{2\sigma_1\kappa}{c_*}+\frac{18mD\,c_*}{\gamma^2\sigma_1^2},\qquad\text{if }\omega\le1. \]

*Proof.* Let \(q=|J|\le m\), \(a_0=\sum_Jk_j\lambda_j\), \(\mathsf r(v)=\sum_J\frac{k_jc_j}{v_j-v}\) and \(P(v)=(a_0+\mathsf r(v))\prod_{j\in J}(v_j-v)\), a polynomial of degree at most \(q\). By (4.4), \(|F-a_0-\mathsf r|\le9mDc_*^2\gamma^{-2}\sigma_1^{-3}\) on \(\mathcal D_J\). So on the set \(\mathcal E\) on the left-hand side

\[ |P(v)|\le\Bigl(\kappa+\frac{9mDc_*^2}{\gamma^2\sigma_1^3}\Bigr)(2L_1)^q=\frac{c_*}{2\sigma_1}\,\omega\,(2L_1)^q, \]

because \(|v|\le B\le L_1\), \(|v_j|\le L_1\). Let \(c_{j_0}=c_*\) and \(v_\pm=v_{j_0}\pm\sigma_1\). For \(j\in J\), \(j\ne j_0\), let \(b_j=v_j-v_{j_0}\), \(|b_j|\ge\sigma\ge2\sigma_1\). Then

\[ \mathsf r(v_-)-\mathsf r(v_+)=\frac{2k_{j_0}c_*}{\sigma_1}-\sum_{j\ne j_0}k_jc_j\frac{2\sigma_1}{b_j^2-\sigma_1^2},\qquad\Bigl|\sum_{j\ne j_0}\dots\Bigr|\le mc_*\cdot\frac{8\sigma_1}{3\sigma^2}=\frac{2c_*}{3\sigma_1}. \]

So \(|a_0+\mathsf r|\ge\frac{c_*}{2\sigma_1}\) at one of the points \(v_\pm\). At both points \(|v_j-v_\pm|\ge\sigma_1\) for all \(j\in J\). So \(\sup_I|P|\ge\frac{c_*}{2\sigma_1}\sigma_1^q\) for \(I=[-L_1-1,L_1+1]\). Since \(\mathcal E\subset I\), Lemma 1(a) gives \(|\mathcal E|\le6|I|\,(2L_1/\sigma_1)\,\omega^{1/q}\le48L_1^2\sigma_1^{-1}\omega^{1/m}\), as \(|I|\le4L_1\). \(\square\)

### 4.3 Typical configurations

Let \(A\ge1\), \(m\ge2\), \(R\) be as in Proposition 2. We may take \(b=0\). Let \(\Lambda=\Lambda_R(0)\), \(N=|\Lambda|=(2R+1)^D\), with modes \((E_i,\varphi_i)\), \(x_i\). We use the parameters

\[ \gamma=N^{-a_1},\quad\sigma=N^{-a_2},\quad\sigma_1=\frac\sigma{2\sqrt m},\quad\eta=N^{-a_3m^2},\quad d=\lceil a_4m^2\log N\rceil,\qquad\kappa\le N^{-a_5m^2}. \tag{4.5}\]

The numbers \(a_1,\dots,a_5\ge1\) are chosen in this order; each \(a_i\) depends only on \(A,D,B,\rho_0,C_{\rm loc},g\) and on the previous ones, not on \(m\) and \(R\). At the end \(C_*\) is taken large with respect to all of them. Since \(R\ge C_*m^2\log R\), we have \(R\ge C_*\), \(m\le R^{1/2}\le N^{1/2}\), \(R\le N\le R^{2D}\) and

\[ R\ge8d+6 . \tag{4.6}\]

So "for large \(N\)" is no restriction in the following. Here and in the rest of Section 4, "for large \(N\)" means: for all \(N\ge N_0\), where \(N_0\) depends only on \(A,D,B,\rho_0,C_{\rm loc},g\) and \(a_1,\dots,a_5\), but not on \(m\) and \(k\). (The number \(m\) enters only through \(m\le N^{1/2}\) and through exponents that improve when \(m\) grows.)

Let \(\Lambda^0=\{z\in\Lambda:\Lambda_{d+1}(z)\subset\Lambda\}\). For \(z\in\Lambda^0\) let \(Y_z=\{y:y\sim z\}\), a set of \(2D\) points, no two of which are neighbours, and

\[ \mathcal B_z=\Lambda_d(z),\qquad\mathcal B_z'=\mathcal B_z\setminus\{z\},\qquad\mathcal B_z''=\mathcal B_z'\setminus Y_z,\qquad\Phi_z(E)=E-\bigl\langle\Gamma_z,(E-H_{\mathcal B_z'})^{-1}\Gamma_z\bigr\rangle,\qquad\Gamma_z=\sum_{y\in Y_z}\delta_y . \]

Let \(\mathcal A\) be the event that the following is true for all \(z\in\Lambda^0\):

- (E1) any two eigenvalues of \(H_\Lambda\) have distance at least \(\gamma\), and the same holds for \(H_{\Lambda\setminus\{z\}}\);
- (E2) \(\sigma(H_{\Lambda\setminus\mathcal B_z})\) has distance at least \(\gamma\) from \(\sigma(H_{\mathcal B_z'})\) and from \(\sigma(H_{\mathcal B_z''})\);
- (E3) \(|\Phi_z(E)-\Phi_z(E')|\ge2\sigma\) for all \(E,E'\in\sigma(H_{\Lambda\setminus\mathcal B_z})\) with \(|E-E'|\ge\gamma/2\);
- (E4) \(|\varphi_i(x)|\le\eta\) for all \(i\) and all \(x\in\Lambda\) with \(|x-x_i|\ge d\);
- (E5) \(Q_{\mathcal B_z'}(y,w)\le\eta\) for all \(y\in Y_z\) and all \(w\) with \(|w-z|=d\).

**Lemma 4.** *One can choose \(a_1\) depending on \(A\), \(a_2\) depending on \(A,D,a_1\), and, for every choice of \(a_3\), \(a_4\) depending on \(A,g,a_3\), such that \(\mathbb P(\mathcal A^c)\le N^{-A-1}\) for large \(N\).*

*Proof.* (E1) fails with probability at most \((N+1)CN^2\gamma\) by (2.6). For (E2) fix \(z\) and the variables outside \(\mathcal B_z\). Then \(\sigma(H_{\Lambda\setminus\mathcal B_z})\) is a fixed set of at most \(N\) numbers, and (2.5) gives the bound \(2\cdot N\cdot2\rho_0\gamma N\) for fixed \(z\). So (E1) and (E2) hold with probability at least \(1-CN^3\gamma\ge1-\frac14N^{-A-1}\), if \(a_1=A+5\).

(E4) and (E5) follow from (LOC). If (E4) fails, there are \(x\) and \(y=x_i\) in \(\Lambda\) with \(|x-y|\ge d\) and \(Q_\Lambda(x,y)>\eta N^{-1/2}\). By Chebyshev's inequality this has probability at most \(N^{5/2}C_{\rm loc}e^{-gd}/\eta\). In (E5) we have \(|y-w|\ge d-1\), so (E5) fails with probability at most \(2DN^2C_{\rm loc}e^{-g(d-1)}/\eta\). Both bounds are at most \(\frac14N^{-A-1}\), if \(a_4=(a_3+A+5)/g\) and \(N\) is large.

(E3). Fix \(z\) and all variables except \((V_y)_{y\in Y_z}\) and \(V_z\), such that the second part of (E2) holds, and let \(E,E'\in\sigma(H_{\Lambda\setminus\mathcal B_z})\) with \(|E-E'|\ge\gamma/2\). These are fixed numbers. Let \(\mathsf T:\ell^2(Y_z)\to\ell^2(\mathcal B_z'')\) be the corresponding block of \(\Delta\), \(\|\mathsf T\|\le2D\), and \(\Sigma(E)=\mathsf T^{t}(E-H_{\mathcal B_z''})^{-1}\mathsf T\), a real symmetric matrix of size \(2D\) with \(\|\Sigma(E)\|\le4D^2/\gamma\), which does not depend on \(V_Y:=\operatorname{diag}(V_y)_{y\in Y_z}\). By the Schur complement formula

\[ \bigl\langle\Gamma_z,(E-H_{\mathcal B_z'})^{-1}\Gamma_z\bigr\rangle=\bigl\langle\Gamma_z,(E-V_Y-\Sigma(E))^{-1}\Gamma_z\bigr\rangle=\frac{\mathcal P_E}{\mathcal D_E},\quad\mathcal D_E=\det(E-V_Y-\Sigma(E)),\quad\mathcal P_E=\langle\Gamma_z,\operatorname{adj}(E-V_Y-\Sigma(E))\Gamma_z\rangle . \]

\(\mathcal D_E\) and \(\mathcal P_E\) are polynomials in the \(2D\) variables \(V_y\), of degree at most 1 in each of them. So

\[ \mathcal N:=\mathcal D_E\mathcal D_{E'}\bigl(\Phi_z(E)-\Phi_z(E')\bigr)=(E-E')\mathcal D_E\mathcal D_{E'}-\mathcal P_E\mathcal D_{E'}+\mathcal P_{E'}\mathcal D_E \]

is a polynomial in the variables \(V_y\), \(y\in Y_z\), of degree at most 2 in each of them. Let \(\mathcal L=\max\{32D/\gamma,\;2(B+2D+4D^2/\gamma)\}\le C/\gamma\).

At the point \(V_y=\mathcal L\) for all \(y\in Y_z\), all eigenvalues of \(E-V_Y-\Sigma(E)\) are at most \(-(\mathcal L-(B+2D)-4D^2/\gamma)\le-\mathcal L/2\). So \(|\mathcal D_E|,|\mathcal D_{E'}|\ge(\mathcal L/2)^{2D}\ge1\), \(|\mathcal P_E/\mathcal D_E|,|\mathcal P_{E'}/\mathcal D_{E'}|\le2D\cdot2/\mathcal L\), and \(|\mathcal N|\ge\frac\gamma2-\frac{8D}{\mathcal L}\ge\frac\gamma4\) there. On the other hand, for \(|V_y|\le B\) we have \(\|E-V_Y-\Sigma(E)\|\le\mathcal L\), so \(|\mathcal D_E|,|\mathcal D_{E'}|\le\mathcal L^{2D}\). Hence \(|\Phi_z(E)-\Phi_z(E')|<2\sigma\) implies \(|\mathcal N|\le2\sigma\mathcal L^{4D}\). By Lemma 1(b) with \(n_0=2D\), \(I=[-\mathcal L,\mathcal L]\), \(a=\gamma/4\), the conditional probability of this is at most

\[ 24D\rho_0\mathcal L\,\bigl(8\sigma\mathcal L^{4D}/\gamma\bigr)^{1/(4D)}\le C\gamma^{-3}\sigma^{1/(4D)} \]

(this is trivial if \(2\sigma\mathcal L^{4D}>\gamma/4\) and \(C\) is large). There are at most \(N\) points \(z\) and \(N^2\) pairs \(E,E'\). So the probability that (E2) holds and (E3) fails is at most \(CN^3\gamma^{-3}\sigma^{1/(4D)}\le\frac14N^{-A-1}\), if \(a_2=4D(A+5+3a_1)\). \(\square\)

### 4.4 The choice of the site

**Lemma 5.** *For every sufficiently large \(a_3\) (the bound depends on \(D,a_1,a_2\)) and all large \(N\) the following holds. Let \(V\in\mathcal A\), let \(0<|k|_1\le m\), \(S=\operatorname{supp}k\), and \(|x_i|\le R/2\) for all \(i\in S\). Then there are \(z\in\Lambda^0\), an injective map \(i\mapsto j(i)\) from \(S\) to the indices of the eigenvalues of \(H'=H_{\Lambda\setminus\{z\}}\), and \(i_1\in S\), such that, with the notation of Section 4.1 for this \(z\) and \(\vartheta:=12D\eta/\gamma\), \(D_0:=2B+4D\),*

- (a) \(c_{j(i)}\le\vartheta^2\), \(|V_z-v_{j(i)}|\ge\sigma_1\) *and* \(E_i=\lambda_{j(i)}+e_{j(i)}(V_z)\) *for all \(i\in S\);*
- (b) \(|v_{j(i)}-v_{j(i')}|\ge\sigma\) *for \(i\neq i'\) in \(S\);*
- (c) \(c_{j(i_1)}\ge\xi:=\sigma_1^2D_0^{-6d}/(2N)\).

*Proof.* If \(a_3\) is large enough, depending on \(D,a_1,a_2\), then for large \(N\)

\[ C_1N^{1/2}\eta\le\sigma_1^2\gamma^4 \tag{4.7}\]

with a constant \(C_1=C_1(D)\) that is large enough for all the following steps. Note that \(\sigma_1\le\gamma/8\) for large \(N\), since \(a_2>a_1\).

*The site \(z\).* Let \(i_1\in S\) be an index for which the first coordinate of the centre is maximal; call this coordinate \(a\). Let \(\varphi=\varphi_{i_1}\), \(E=E_{i_1}\). Suppose \(y\in\Lambda\) and \(y^+=y+e_1\in\Lambda\), where \(e_1,\dots,e_D\) are the unit vectors. The eigenvalue equation at \(y^+\) says

\[ \varphi(y)=(E-V_{y^+})\varphi(y^+)-\sum_{w\sim y^+,\,w\in\Lambda\setminus\{y\}}\varphi(w), \]

and the points \(w\) in the sum are of the form \(y+2e_1\) or \(y+e_1\pm e_l\), \(l\ge2\). As \(|E|+B+2D-1\le D_0\), at least one of the points \(y^+\), \(w\) carries a value of \(|\varphi|\) that is at least \(D_0^{-1}|\varphi(y)|\). We go from \(y\) to such a point. Starting at \(x_{i_1}\) and repeating this step, we get a path along which the first coordinate increases by 1 or 2 in each step and the other coordinates change by at most 1. Let \(z\) be the first point of the path with first coordinate at least \(a+3d\). It is reached after at most \(3d\) steps, and all points that occur have distance at most \(3d+2\) from \(x_{i_1}\). Because of \(|x_{i_1}|\le R/2\) and (4.6) the path stays in \(\Lambda\), \(z\in\Lambda^0\), and

\[ |\varphi_{i_1}(z)|\ge D_0^{-3d}N^{-1/2}. \tag{4.8}\]

If \(|x-z|\le d+1\), then the first coordinate of \(x\) is at least \(a+2d-1\), so \(|x-x_i|\ge2d-1\ge d\) for *all* \(i\in S\), and by (E4)

\[ |\varphi_i(x)|\le\eta\qquad\text{for all }i\in S\text{ and all }x\text{ with }|x-z|\le d+1. \tag{4.9}\]

*The map \(j\) and (a).* Let \(i\in S\) and let \(\varphi_i'\) be the restriction of \(\varphi_i\) to \(\Lambda\setminus\{z\}\). By (2.1) and (4.9), \(\|(H'-E_i)\varphi_i'\|\le\sqrt{2D}\,\eta\), and \(\|\varphi_i'\|^2\ge1-\eta^2\ge\frac12\). So there is an eigenvalue \(\lambda_j\) of \(H'\) with \(|E_i-\lambda_j|\le2\sqrt D\,\eta<\gamma/4\). By (E1) it is unique; let \(j(i)\) be its index. All other eigenvalues of \(H'\) have distance at least \(\gamma/2\) from \(E_i\). If \(j(i)=j(i')\) for \(i\ne i'\), then \(|E_i-E_{i'}|<\gamma/2\), against (E1). So the map is injective.

Write \(j=j(i)\), and let \(\varphi_i'=\alpha\psi_j+r\) with \(r\perp\psi_j\). Then \(\|r\|\le\sqrt{2D}\,\eta\cdot\frac2\gamma\) and \(\alpha^2=\|\varphi_i'\|^2-\|r\|^2\ge\frac14\). By (4.9), \(|\langle\Gamma,\varphi_i'\rangle|\le2D\eta\). So \(\frac12\sqrt{c_j}\le|\alpha\langle\Gamma,\psi_j\rangle|\le2D\eta+\sqrt{2D}\|r\|\le6D\eta/\gamma\), that is, \(c_j\le\vartheta^2\).

If \(|V_z-v_j|<\sigma_1\), then by Lemma 2(iii) \(H_\Lambda\) has two eigenvalues with distance at most \(4(\sigma_1+\vartheta)<\gamma\), against (E1). So \(|V_z-v_j|\ge\sigma_1\). By (4.7) the hypotheses \(c_j\le\sigma_1^2\gamma^2/(40D)\) and \(|E_i-\lambda_j|\le2\sqrt D\,\eta\le e_*\) of Lemma 2(i), (ii) hold, and Lemma 2(ii) gives \(E_i=\lambda_j+e_j(V_z)\).

*(c)* \(E_{i_1}\) is simple by (E1), and \(\varphi_{i_1}(z)\ne0\) by (4.8). So Lemma 2(ii) and (4.8) give \(c_{j(i_1)}\ge\frac9{16}\sigma_1^2D_0^{-6d}N^{-1}\ge\xi\).

*(b)* Let \(\mathcal B=\mathcal B_z\), \(\mathcal B'=\mathcal B_z'\). *First step: \(\lambda_j\), \(j=j(i)\), is close to an eigenvalue \(\tilde\lambda_j\) of \(H_{\Lambda\setminus\mathcal B}\).* Every point of \(\Lambda\setminus\mathcal B\) has at most one neighbour in \(\mathcal B\). So by (4.9) the restriction of \(\varphi_i\) to \(\Lambda\setminus\mathcal B\) satisfies the eigenvalue equation of \(H_{\Lambda\setminus\mathcal B}\) with \(E_i\) up to an error of norm at most \(N^{1/2}\eta\), and its norm is at least \((1-N\eta^2)^{1/2}\ge2^{-1/2}\). So there is \(\tilde\lambda_j\in\sigma(H_{\Lambda\setminus\mathcal B})\) with \(|E_i-\tilde\lambda_j|\le\sqrt2N^{1/2}\eta\), hence

\[ |\lambda_j-\tilde\lambda_j|\le4DN^{1/2}\eta\le\gamma/4 . \]

By (E1) for \(H'\) we get \(|\tilde\lambda_{j(i)}-\tilde\lambda_{j(i')}|\ge\gamma/2\) for \(i\ne i'\).

*Second step: \(v_j\) is close to \(\Phi_z(\tilde\lambda_j)\).* By (E2) all points of the segment between \(\lambda_j\) and \(\tilde\lambda_j\) have distance at least \(\gamma/2\) from \(\sigma(H_{\mathcal B'})\). Let \(f=(\lambda_j-H_{\mathcal B'})^{-1}\Gamma\), extended by \(0\) to \(\Lambda\setminus\{z\}\). Then \(\|f\|\le2\sqrt{2D}/\gamma\) and \((\lambda_j-H')f=\Gamma-\beta\), where \(\beta\) lives on \(\Lambda\setminus\mathcal B\) and \(\beta(x)=f(w)\) if \(x\) has the neighbour \(w\in\mathcal B\) (then \(|w-z|=d\)). By (E5), for \(|w-z|=d\),

\[ |f(w)|\le\sum_{y\in Y_z}\bigl|(\lambda_j-H_{\mathcal B'})^{-1}(w,y)\bigr|\le\sum_{y\in Y_z}\frac2\gamma\,Q_{\mathcal B'}(w,y)\le\frac{4D\eta}\gamma,\qquad\text{so}\quad\|\beta\|\le\frac{4DN^{1/2}\eta}\gamma . \]

Let \(\mathsf P\) be the orthogonal projection onto the complement of \(\psi_j\), and \(h=\sum_{l\neq j}\frac{\langle\Gamma,\psi_l\rangle}{\lambda_j-\lambda_l}\psi_l\) as in Lemma 2, so that \(h=\mathsf Ph\), \((\lambda_j-H')h=\mathsf P\Gamma\) and \(v_j=\lambda_j-\langle\Gamma,h\rangle\). Then \((\lambda_j-H')(\mathsf Pf-h)=-\mathsf P\beta\), so \(\|\mathsf Pf-h\|\le\|\beta\|/\gamma\). As \(\langle\Gamma,\mathsf Pf\rangle=\langle\Gamma,f\rangle-\langle\Gamma,\psi_j\rangle\langle\psi_j,f\rangle\),

\[ |v_j-\Phi_z(\lambda_j)|=|\langle\Gamma,h\rangle-\langle\Gamma,f\rangle|\le\sqrt{2D}\,\frac{\|\beta\|}\gamma+\sqrt{c_j}\,\|f\|\le\frac{CN^{1/2}\eta}{\gamma^2}. \]

Moreover \(|\Phi_z'|=|1+\langle\Gamma,(E-H_{\mathcal B'})^{-2}\Gamma\rangle|\le1+8D/\gamma^2\) on the segment between \(\lambda_j\) and \(\tilde\lambda_j\). Altogether \(|v_j-\Phi_z(\tilde\lambda_j)|\le CN^{1/2}\eta/\gamma^2\le\sigma/2\) by (4.7), where \(C\) depends only on \(D\).

*Third step.* For \(i\neq i'\) in \(S\), (E3) gives \(|\Phi_z(\tilde\lambda_{j(i)})-\Phi_z(\tilde\lambda_{j(i')})|\ge2\sigma\), and so \(|v_{j(i)}-v_{j(i')}|\ge2\sigma-\sigma=\sigma\). \(\square\)

### 4.5 End of the proof of Proposition 2

Let \(V\in\mathcal A\) and suppose that there is \(k\) with \(0<|k|_1\le m\), \(|x_i|\le R/2\) for \(i\in\operatorname{supp}k\), and \(|\sum_ik_iE_i|\le\kappa\). Take \(z\) and the map \(j\) from Lemma 5, and let \(k'\) be the image of \(k\) (that is, \(k'_{j(i)}=k_i\), and \(k'_j=0\) for \(j\notin J:=j(\operatorname{supp}k)\)). Then \(0<|k'|_1\le m\), and

- the numbers \(\lambda_j,c_j,v_j\) for \(z\), which are functions of \((V_y)_{y\ne z}\) alone (the \(\lambda_j\) are numbered in increasing order), have the properties: all gaps of \(H'\) are at least \(\gamma\); \(c_j\le\vartheta^2\) for \(j\in J\); \(\max_{j\in J}c_j\ge\xi\); \(|v_i-v_j|\ge\sigma\) for \(i\ne j\) in \(J\);
- \(V_z\) lies in the set \(\{v\in\mathcal D_J:|F(v)|\le\kappa\}\) of Lemma 3, formed with \(k'\), because \(\sum_ik_iE_i=\sum_{j\in J}k'_j(\lambda_j+e_j(V_z))=F(V_z)\).

(More precisely: for \(z\in\Lambda^0\) and \(k'\in\mathbb Z^{N-1}\) with \(0<|k'|_1\le m\) let \(F_{z,k'}\) be the event that \((V_y)_{y\ne z}\) has the properties in the first item, with \(J=\operatorname{supp}k'\), and that \(V_z\in\{v\in\mathcal D_J:|F(v)|\le\kappa\}\). We have shown that the assertion of Proposition 2 can fail only on \(\mathcal A^c\cup\bigcup_{z,k'}F_{z,k'}\). The definition of \(F_{z,k'}\) contains neither the centres nor the rule by which \(z\) was found.) For fixed \(z\), \(k'\) and \((V_y)_{y\neq z}\) the conditional probability of this is at most \(\rho_0\cdot48L_1^2\sigma_1^{-1}\omega_0^{1/m}\) by Lemma 3, where

\[ \omega_0=\frac{2\sigma_1\kappa}\xi+\frac{18mD\,\vartheta^2}{\gamma^2\sigma_1^2}, \]

if \(\omega_0\le1\). There are at most \(N\) points \(z\) and at most \((2N-1)^m\le N^{2m}\) vectors \(k'\in\mathbb Z^{N-1}\) with \(|k'|_1\le m\) (each is a sum of \(m\) vectors from \(\{0,\pm\delta_1,\dots,\pm\delta_{N-1}\}\)). With \(L_1\le CN^{a_1}\) and \(\sigma_1^{-1}=2\sqrt m\,N^{a_2}\le2N^{a_2+1}\) we get

\[ \mathbb P\bigl(\text{the assertion of Proposition 2 fails}\bigr)\le\mathbb P(\mathcal A^c)+C\,N^{2m+2+2a_1+a_2}\,\omega_0^{1/m}. \tag{4.10}\]

Let \(b=A+4+2a_1+a_2\). As \(m\ge2\), \(m(2m+b)\le(2+b)m^2\). So the last term in (4.10) is at most \(CN^{-A-2}\), if \(\omega_0\le N^{-(2+b)m^2}\). This holds:

- \(\dfrac{18mD\vartheta^2}{\gamma^2\sigma_1^2}\le Cm^2\,N^{4a_1+2a_2}\,\eta^2\le CN^{4a_1+2a_2+1-2a_3m^2}\le\frac12N^{-(2+b)m^2}\), if \(a_3\) is large, depending on \(A,a_1,a_2\) (this and (4.7) are the two conditions on \(a_3\); \(a_4\) and \(a_5\) are chosen afterwards);
- \(\dfrac{2\sigma_1\kappa}\xi=\dfrac{4N\,D_0^{6d}\,\kappa}{\sigma_1}\le CN^{a_2+2}\,D_0^{6a_4m^2\log N}\,\kappa=CN^{a_2+2+6a_4(\log D_0)m^2}\,\kappa\le\frac12N^{-(2+b)m^2}\), if \(a_5\) is large, depending on \(A,B,D,a_1,a_2,a_4\).

So the probability in (4.10) is at most \(N^{-A-1}+CN^{-A-2}\le N^{-A}\le R^{-A}\) for large \(N\). It remains to choose \(C_*\) so large that \(R\ge C_*m^2\log R\) implies (4.6) and that \(N\) is large enough for all the steps above, and that \(\kappa\le R^{-C_*m^2}\) implies \(\kappa\le N^{-a_5m^2}\); recall \(R\le N\le R^{2D}\). \(\square\)

*Remark.* The proof gives \(\log\frac1\kappa\) of order \(m^2\log N\) for two reasons: the exponent \(1/m\) in Lemma 3 against the number \(N^{2m}\) of vectors \(k'\), and the distance \(d\) of order \(m^2\log N\) which makes the error of the rational approximation small enough.

## 5. Good points and inner sets

Let \(p,K,r\ge1\) be integers, \(\theta,\kappa,\gamma_0\in(0,1)\), and

\[ m=2pK+2,\qquad R=8(K+1)r . \]

**Definition.** The point \(b\in\mathbb Z^D\) is *good* if for the modes \((E_i^b,\varphi_i^b)\), \(x_i^b\) of \(H_{\Lambda_R(b)}\)

- (G1) any two eigenvalues \(E_i^b\) have distance at least \(\gamma_0\);
- (G2) \(|\sum_ik_iE_i^b|\ge\kappa\) for all \(k\) with \(0<|k|_1\le m\) and \(|x_i^b-b|\le R/2\) for all \(i\in\operatorname{supp}k\).

Otherwise \(b\) is *bad*. This depends only on \((V_x)_{x\in\Lambda_R(b)}\). So for points \(b\) with mutual distances at least \(2R+1\) these events are independent. The probability \(p_0=\mathbb P(b\text{ is bad})\) does not depend on \(b\).

**5.1 Good points and the modes of a larger box.** Let \(\Lambda\) be a box, \(n=|\Lambda|\), with modes \((E_i,\varphi_i)\), \(x_i\). We say that \(\Lambda\) is *localized* if

\[ |\varphi_i(x)|\le\theta\qquad\text{for all }i\text{ and all }x\in\Lambda\text{ with }|x-x_i|\ge r. \tag{5.1}\]

**Lemma 6.** *Let \(\Lambda\) be localized, \(b\) good, \(\Lambda_R(b)\subset\Lambda\), and \(12Dmn\theta\le\min\{\kappa,\gamma_0\}\). Then \(|\sum_ik_iE_i|\ge\kappa/2\) for all \(k\in\mathbb Z^n\) with \(0<|k|_1\le m\) and \(|x_i-b|\le2Kr\) for all \(i\in\operatorname{supp}k\).*

*Proof.* Let \(i\) be a mode of \(\Lambda\) with \(|x_i-b|\le2Kr\). For \(y\in\Lambda\setminus\Lambda_R(b)\) we have \(|y-x_i|>R-2Kr\ge r\), so \(|\varphi_i(y)|\le\theta\). Let \(\varphi_i^\circ\) be the restriction of \(\varphi_i\) to \(\Lambda_R(b)\). Then \(\|\varphi_i^\circ\|^2\ge1-n\theta^2\), and \((H_{\Lambda_R(b)}-E_i)\varphi_i^\circ\) is, up to the sign, the restriction to \(\Lambda_R(b)\) of \(\Delta(\varphi_i1_{\Lambda\setminus\Lambda_R(b)})\), so its norm is at most \(2Dn^{1/2}\theta\). Hence there is \(j\) with \(|E_i-E_j^b|\le3Dn^{1/2}\theta\le\gamma_0/4\), and by (G1) this \(j=:j(i)\) is unique. The other \(E_l^b\) have distance at least \(\frac34\gamma_0\) from \(E_i\). So

\[ \varphi_i^\circ=\alpha_i\varphi_j^b+r_i,\qquad r_i\perp\varphi_j^b,\qquad\|r_i\|\le\delta_0:=\frac{3Dn^{1/2}\theta}{\gamma_0}\le\frac1{4n^{1/2}},\qquad\alpha_i^2\ge1-n\theta^2-\delta_0^2\ge\tfrac12, \]

where we used \(12Dn\theta\le\gamma_0\).

*The map \(i\mapsto j(i)\) is injective:* if \(j(i)=j(i')=j\) and \(i\ne i'\), then \(0=\langle\varphi_i,\varphi_{i'}\rangle=\alpha_i\alpha_{i'}+\langle r_i,r_{i'}\rangle+\sum_{y\in\Lambda\setminus\Lambda_R(b)}\varphi_i(y)\varphi_{i'}(y)\). But \(|\alpha_i\alpha_{i'}|\ge\frac12\) and the other two terms are at most \(\delta_0^2+n\theta^2<\frac12\) in modulus.

*Centres:* for \(x\in\Lambda_R(b)\) with \(|x-x_i|\ge r\), \(|\varphi_j^b(x)|\le(\theta+\delta_0)/|\alpha_i|\le\sqrt2(\theta+\delta_0)<n^{-1/2}\le|\Lambda_R(b)|^{-1/2}\). So \(|x_j^b-x_i|<r\) and \(|x_j^b-b|<(2K+1)r\le R/2\).

Now let \(k\) be as in the lemma, and let \(k'\) be its image under the map \(j\). Then \(|k'|_1=|k|_1\), (G2) applies to \(k'\), and \(|\sum_ik_iE_i|\ge\kappa-m\cdot3Dn^{1/2}\theta\ge\kappa/2\). \(\square\)

**5.2 Clusters of bad points.** A *cluster* is a \(*\)-connected component of the set of bad points.

**Lemma 7.** *Let \(\ell\ge8(2R+1)\) be an integer and \(q=\lfloor\ell/(8(2R+1))\rfloor\). For every \(y_0\in\mathbb Z^D\) the probability that \(y_0\) is bad and that its cluster is not contained in \(\Lambda_{\lfloor\ell/8\rfloor}(y_0)\) is at most \(\bigl((\ell+1)^Dp_0\bigr)^q\).*

*Proof.* In this case there is a \(*\)-path of bad points which starts at \(y_0\) and leaves \(\Lambda_{\lfloor\ell/8\rfloor}(y_0)\). Along the path \(|y-y_0|\) changes by at most 1 in each step. So for \(1\le s\le q\) there is a bad point \(y_s\) with \(|y_s-y_0|=s(2R+1)\le\ell/8\). The points \(y_0,\dots,y_q\) have mutual distances at least \(2R+1\), because \(|y_s-y_{s'}|\ge\bigl||y_s-y_0|-|y_{s'}-y_0|\bigr|\). So for fixed \(y_1,\dots,y_q\) the probability that all are bad is \(p_0^q\), and there are at most \((\ell+1)^{Dq}\) choices. \(\square\)

**5.3 Inner sets.** Let \(x_0\in\mathbb Z^D\) and \(s_0\in\mathbb N\). Let \(\mathcal I=\mathcal I(x_0,s_0)\) be the union of the box \(\Lambda_{s_0}(x_0)\) and of all clusters that contain a point of \(\Lambda_{s_0+1}(x_0)\). For \(\mathcal I\subset\mathbb Z^D\) let

\[ \partial\mathcal I=\{b\in\mathbb Z^D\setminus\mathcal I:\ |b-y|=1\text{ for some }y\in\mathcal I\}. \]

*All points of \(\partial\mathcal I(x_0,s_0)\) are good.* Indeed, let \(b\notin\mathcal I\), \(|b-y|=1\), \(y\in\mathcal I\), and suppose that \(b\) is bad. If \(y\in\Lambda_{s_0}(x_0)\), then \(b\in\Lambda_{s_0+1}(x_0)\), so the cluster of \(b\) belongs to \(\mathcal I\). If \(y\) lies in a cluster that belongs to \(\mathcal I\), then \(b\) lies in the same cluster. Both contradict \(b\notin\mathcal I\).

The set \(\mathcal I\) plays the role of the two cuts of version 1: it is a neighbourhood of \(x_0\) whose whole boundary consists of good points. For \(D\ge2\) one cannot expect that a boundary of good points has a simple shape, because bad points have a positive density. But the clusters of bad points are small, and it is enough to walk around them. The same idea is used in [Huv, Section 4.2] and, for a quantum system, in [DH, Definition 6.1].

## 6. Almost no mass crosses a boundary of good points

Let \(\Lambda\) be a box with modes \((E_i,\varphi_i)\), \(x_i\), \(n=|\Lambda|\), and let \(\mathcal I\subset\Lambda\). For \(u\in\ell^2(\mathbb Z^D)\) put

\[ a_i=\sum_{x\in\Lambda}\varphi_i(x)u(x),\qquad u(x)=\sum_ia_i\varphi_i(x)\ \ (x\in\Lambda),\qquad N_{\mathcal I}(u)=\sum_{i:\,x_i\in\mathcal I}|a_i|^2 . \]

\(N_{\mathcal I}(u)\) is a version of the mass of \(u\) in \(\mathcal I\). As in Section 5, \(m=2pK+2\) and \(R=8(K+1)r\).

**Lemma 8.** *Assume that \(\Lambda\) is localized (5.1), and that every \(b\in\partial\mathcal I\) satisfies \(\Lambda_R(b)\subset\Lambda\) and*

\[ |f_k|\ge\tfrac\kappa2\quad\text{for all }k\in\mathbb Z^n\text{ with }0<|k|_1\le m\text{ and }|x_i-b|\le2Kr\ \text{for all }i\in\operatorname{supp}k,\qquad f_k=\sum_ik_iE_i . \tag{6.1}\]

*Let \(u\) solve (1.1), \(\nu=\sum_x|u|^2\), \(t_1<t_2\), and let \(|u(x,t)|^2\le\mu\) for \(x\in\Lambda\), \(t\in[t_1,t_2]\), where \(n\mu\le1\). Assume*

\[ \varpi:=4(pK+1)\,|\lambda|\,n^{2p+1}\mu^p/\kappa\ \le\ \tfrac12 . \]

*Then, with a constant \(C_2=C_2(D,p)\),*

\[ |N_{\mathcal I}(u(t_2))-N_{\mathcal I}(u(t_1))|\le4n^2\mu\varpi+(t_2-t_1)\Bigl[2|\lambda|n^{p+3}\mu\,\varpi^K+C_2(1+|\lambda|)(1+\nu)Kn^{p+3}\theta\Bigr]. \]

*Proof.* *Step 1: equations of motion.* By (1.1), on \([t_1,t_2]\),

\[ i\,a_i'=E_ia_i+\lambda h_i+e_i,\qquad h_i=\sum_{x\in\Lambda}\varphi_i(x)|u(x)|^{2p}u(x),\qquad e_i=\sum_{(y,y')}\varphi_i(y)u(y'), \tag{6.2}\]

where the last sum is over the pairs \(y\in\Lambda\), \(y'\notin\Lambda\), \(y\sim y'\). There are at most \(2Dn\) such pairs, and each \(y'\) occurs in at most one of them.

*For which \(i\) is \(e_i\) small?* If \(b\in\partial\mathcal I\) and \((y,y')\) is such a pair, then \(|y-b|\ge R\), because \(\Lambda_R(b)\subset\Lambda\) and \(y'\notin\Lambda\). So \(|y-x_i|\ge R-2Kr\ge r\) if \(|x_i-b|\le2Kr\) for some \(b\in\partial\mathcal I\). The same is true if \(x_i\in\mathcal I\): otherwise \(|y'-x_i|\le r\), and on a shortest \(*\)-path from \(x_i\in\mathcal I\) to \(y'\notin\mathcal I\) there is a point \(b\in\partial\mathcal I\) with \(|b-x_i|\le r\), so \(|y-x_i|\ge R-r\ge r\), a contradiction. By (5.1) and the Cauchy–Schwarz inequality

\[ |e_i|\le\theta\sum_{(y,y')}|u(y')|\le\theta\,(2Dn\nu)^{1/2}\qquad\text{if }x_i\in\mathcal I\text{ or }|x_i-b|\le2Kr\text{ for some }b\in\partial\mathcal I. \tag{6.3}\]

Let \(u_{\mathcal I}=\sum_{x_i\in\mathcal I}a_i\varphi_i\) and \(u_{\mathcal O}=u-u_{\mathcal I}\) on \(\Lambda\). From (6.2), \(\frac d{dt}|a_i|^2=2\,\mathrm{Im}\bigl(\bar a_i(\lambda h_i+e_i)\bigr)\). Since \(\mathrm{Im}(\bar u_{\mathcal I}u)=\mathrm{Im}(\bar u_{\mathcal I}u_{\mathcal O})\), summation over \(x_i\in\mathcal I\) gives

\[ \tfrac d{dt}N_{\mathcal I}(u)=J+\mathcal E_0,\qquad J=-i\lambda\sum_{x\in\Lambda}|u|^{2p}\bigl(\bar u_{\mathcal I}u_{\mathcal O}-u_{\mathcal I}\bar u_{\mathcal O}\bigr),\qquad\mathcal E_0=2\,\mathrm{Im}\sum_{x_i\in\mathcal I}\bar a_ie_i . \tag{6.4}\]

By (6.3) and \(\sum_i|a_i|\le(n\nu)^{1/2}\), \(|\mathcal E_0|\le2(2D)^{1/2}n\nu\theta\).

*Step 2: polynomials.* We use polynomials \(F=\sum F_{\alpha\beta}a^\alpha\bar a^\beta\), \(\alpha,\beta\in\mathbb N^n\), in \(2n\) independent variables \(a_i,\bar a_i\), which are afterwards evaluated at \(a_i(t)\) and the complex conjugates. \(F\) has *bidegree* \((q,q')\) if \(|\alpha|_1=q\), \(|\beta|_1=q'\) for all its monomials. Put \(\|F\|=\sum|F_{\alpha\beta}|\). Then \(\|FG\|\le\|F\|\|G\|\), \(\sum_i\|\partial_{a_i}F\|\le q\|F\|\), \(\sum_i\|\partial_{\bar a_i}F\|\le q'\|F\|\), and on \([t_1,t_2]\)

\[ |F(a,\bar a)|\le\|F\|\,\mathsf a^{q+q'},\qquad\mathsf a:=(n\mu)^{1/2}\le1, \tag{6.5}\]

because \(\sum_i|a_i|^2=\sum_{x\in\Lambda}|u(x)|^2\le n\mu\). For fixed \(x\) the linear forms \(u(x),u_{\mathcal I}(x),u_{\mathcal O}(x)\) have norm at most \(\sum_i|\varphi_i(x)|\le n^{1/2}\). Expand \(h_i\) and \(J\) by inserting these linear forms for every factor. The sum of the absolute values of all terms that arise is at most

\[ n^{p+1}\ \text{ for }h_i\quad\Bigl(\text{since }\sum_x|\varphi_i(x)|\le n^{1/2}\Bigr),\qquad 2|\lambda|n^{p+2}\ \text{ for }J. \tag{6.6}\]

The *swap* \(F\mapsto F^*\) exchanges \(a_i\) and \(\bar a_i\) for all \(i\). The \(\varphi_i\) are real. So \(h_i\) has real coefficients and \(\bar h_i=h_i^*\); and \(J^*=-J\). By (6.2), along the solution

\[ \tfrac d{dt}F=-i\sum_{\alpha,\beta}f_{\alpha-\beta}F_{\alpha\beta}a^\alpha\bar a^\beta-i\sum_i\bigl[\partial_{a_i}F\,(\lambda h_i+e_i)-\partial_{\bar a_i}F\,(\lambda\bar h_i+\bar e_i)\bigr]. \tag{6.7}\]

*Step 3: local monomials.* Let \(j\ge1\). A monomial \(a^\alpha\bar a^\beta\) is called *\(j\)-local* if there is **one** point \(b\in\partial\mathcal I\) with \(|x_i-b|<2jr\) for all \(i\) that occur in it (\(\alpha_i+\beta_i>0\)). Let \(J_1\) be the part of \(J\) that consists of the 1-local monomials. For a mode \(i\) let \(h_i^\bullet\) be the part of \(h_i\) in which all \(2p+1\) modes \(i'\) satisfy \(|x_{i'}-x_i|<2r\). We claim

\[ \|J-J_1\|\le4(p+1)|\lambda|n^{p+3}\theta,\qquad\|h_i-h_i^\bullet\|\le(2p+2)n^{p+2}\theta . \tag{6.8}\]

*First bound.* Consider a term in the expansion of \(J\) at the point \(x\in\Lambda\), and suppose that all \(2p+2\) eigenfunctions in it exceed \(\theta\) in modulus at \(x\). By (5.1) all their centres have distance less than \(r\) from \(x\). One of the centres lies in \(\mathcal I\) and one does not. The ball \(\{y:|y-x|<r\}\) is \(*\)-connected. So there is \(b\in\partial\mathcal I\) with \(|b-x|<r\), all the centres have distance less than \(2r\) from \(b\), and the term is 1-local. Hence in every term at \(x\) that is not 1-local one of the \(2p+2\) eigenfunctions is at most \(\theta\) in modulus at \(x\). The sum of the absolute values of these terms is at most \(2|\lambda|\sum_x(2p+2)\,(\theta n)\,(n^{1/2})^{2p+1}\le4(p+1)|\lambda|n^{p+3}\theta\).

*Second bound.* If \(|x_{i'}-x_i|\ge2r\), then every \(x\) has distance at least \(r\) from \(x_i\) or from \(x_{i'}\), so \(|\varphi_i(x)|\le\theta\) or \(|\varphi_{i'}(x)|\le\theta\). The sum of the absolute values of the terms in \(h_i-h_i^\bullet\) is at most \(\sum_x\bigl[\theta n^{p+1/2}+|\varphi_i(x)|(2p+1)(\theta n)n^p\bigr]\le(2p+2)n^{p+2}\theta\).

*Step 4: the scheme.* Let \(q_j=pj+1\). We define polynomials \(J_j\) \((1\le j\le K+1)\) and \(U_j\) \((1\le j\le K)\) of bidegree \((q_j,q_j)\) which consist of \(j\)-local monomials and satisfy \(J_j^*=-J_j\), \(U_j^*=U_j\). \(J_1\) was defined in Step 3 and has these properties. Given \(J_j\), \(j\le K\), put

\[ (U_j)_{\alpha\beta}=-i\,\frac{(J_j)_{\alpha\beta}}{f_{\alpha-\beta}}\ (\alpha\neq\beta),\quad(U_j)_{\alpha\alpha}=0,\qquad J_{j+1}=-i\lambda\sum_i\bigl[\partial_{a_i}U_j\,h_i^\bullet-\partial_{\bar a_i}U_j\,\overline{h_i^\bullet}\bigr]. \tag{6.9}\]

If \((J_j)_{\alpha\beta}\ne0\) and \(\alpha\ne\beta\), then \(0<|\alpha-\beta|_1\le2q_j\le m\), and for some \(b\in\partial\mathcal I\) all \(i\in\operatorname{supp}(\alpha-\beta)\) satisfy \(|x_i-b|<2jr\le2Kr\). So \(|f_{\alpha-\beta}|\ge\kappa/2\) by (6.1). Since \(J_j^*=-J_j\), the coefficients \((J_j)_{\alpha\alpha}\) vanish: *there are no resonant monomials.* As \(f_{-k}=-f_k\), we have \(U_j^*=U_j\), and then \(J_{j+1}^*=-J_{j+1}\). If a monomial of \(U_j\) is \(j\)-local with the point \(b\) and contains the mode \(i\), then the modes \(i'\) in \(h_i^\bullet\) satisfy \(|x_{i'}-b|<2r+2jr\). So \(J_{j+1}\) consists of \((j+1)\)-local monomials. Its bidegree is \((q_j+p,q_j+p)\). By (6.6)

\[ \|U_j\|\le\frac2\kappa\|J_j\|,\qquad\|J_{j+1}\|\le2q_j|\lambda|n^{p+1}\|U_j\|\le\mathsf\Gamma\,\|J_j\|,\qquad\mathsf\Gamma:=4(pK+1)|\lambda|n^{p+1}/\kappa . \tag{6.10}\]

By (6.7), \(\frac d{dt}U_j=-J_j+J_{j+1}+\mathcal F_j+\mathcal G_j\) with

\[ \mathcal F_j=-i\lambda\sum_i\bigl[\partial_{a_i}U_j(h_i-h_i^\bullet)-\partial_{\bar a_i}U_j\overline{(h_i-h_i^\bullet)}\bigr],\qquad\mathcal G_j=-i\sum_i\bigl[\partial_{a_i}U_j\,e_i-\partial_{\bar a_i}U_j\,\bar e_i\bigr], \]

and together with (6.4) we get the exact identity

\[ \tfrac d{dt}\Bigl(N_{\mathcal I}+\sum_{j=1}^KU_j\Bigr)=J_{K+1}+(J-J_1)+\sum_{j=1}^K(\mathcal F_j+\mathcal G_j)+\mathcal E_0 . \tag{6.11}\]

*Step 5: bounds on \([t_1,t_2]\).* By (6.6) and (6.10), \(\|J_j\|\le2|\lambda|n^{p+2}\mathsf\Gamma^{j-1}\) and \(\|U_j\|\le4|\lambda|n^{p+2}\kappa^{-1}\mathsf\Gamma^{j-1}\le n\mathsf\Gamma^j\). Note \(\mathsf\Gamma\mathsf a^{2p}=\varpi\le\frac12\). By (6.5)

\[ |U_j|\le n\mathsf\Gamma^j\mathsf a^{2pj+2}=n^2\mu\,\varpi^j,\quad\sum_{j=1}^K|U_j|\le2n^2\mu\varpi,\qquad|J_{K+1}|\le2|\lambda|n^{p+2}\mathsf\Gamma^K\mathsf a^{2p(K+1)+2}\le2|\lambda|n^{p+3}\mu\,\varpi^K. \]

Modes \(i\) that occur in \(U_j\), \(j\le K\), satisfy (6.3). So, with \(\mathsf a\le1\), (6.8) and \(\|U_j\|\mathsf a^{2q_j-1}\le n\mathsf\Gamma^j\mathsf a^{2pj}=n\varpi^j\),

\[ |J-J_1|\le4(p+1)|\lambda|n^{p+3}\theta,\qquad|\mathcal F_j|\le2q_j|\lambda|(2p+2)n^{p+2}\theta\cdot n\varpi^j,\qquad|\mathcal G_j|\le2q_j\,\theta(2Dn\nu)^{1/2}\cdot n\varpi^j . \]

As \(q_j\le(p+1)K\), \(\sum_j\varpi^j\le1\) and \(\nu^{1/2}\le1+\nu\), the sum of these terms and of \(|\mathcal E_0|\) is at most \(C_2(1+|\lambda|)(1+\nu)Kn^{p+3}\theta\). Integrating (6.11) over \([t_1,t_2]\) gives the lemma. \(\square\)

## 7. Proof of Theorem A

### 7.1 Parameters

Let \(p\ge1\). For small \(\mu\in(0,1)\) put \(L=\log\frac1\mu\) and

\[ \begin{gathered} K=\Bigl\lfloor c_0\Bigl(\frac L{\log L}\Bigr)^{1/2}\Bigr\rfloor,\quad m=2pK+2,\quad\kappa=\mu^{1/4},\quad\theta=\mu^{K\lceil\log L\rceil},\quad r=\Bigl\lceil\frac2g\log\frac1\theta\Bigr\rceil,\\ R=8(K+1)r,\quad\gamma_0=R^{-10D},\quad\ell=40R\lceil L^2\rceil,\quad T=\tfrac18\mu^{-K/4}. \end{gathered} \tag{7.1}\]

Here \(c_0^2=\min\{1/(128p^2C_*),\,g/200\}\), where \(C_*\) is the constant of Proposition 2 for \(A=5D\). All statements "for small \(\mu\)" mean: for \(0<\mu\le\mu_0\), where \(\mu_0\) depends only on \(p,D,B,\rho_0,C_{\rm loc},g\), unless something else is said. For small \(\mu\) we have \(K\ge9\) and, since \(K^2\lceil\log L\rceil\le(1+o(1))c_0^2L\),

\[ \tfrac L4\le R\le(1+o(1))\frac{16c_0^2}gL^2\le\tfrac1{10}L^2,\qquad \frac\ell8+2r+R+2\le L^4,\qquad C_*m^2\log R\le\tfrac L4 . \tag{7.2}\]

For the last inequality note that \(m\le4pK\) and \(\log R\le2\log L\), so \(C_*m^2\log R\le32C_*p^2c_0^2L\).

**Lemma 9.** *For small \(\mu\), with "good", "bad", "cluster" and "localized" as in Section 5 for the parameters (7.1):*

(i) *\(\mathbb P(b\text{ is bad})\le2R^{-5D}\) for every \(b\in\mathbb Z^D\);*

(ii) *for every \(y_0\), the probability that \(y_0\) is bad and its cluster is not contained in \(\Lambda_{\lfloor\ell/8\rfloor}(y_0)\) is at most \(e^{-L^2}\);*

(iii) *a box with \(n\) points is not localized with probability at most \(C_{\rm loc}\,n^{5/2}\theta\).*

*Proof.* (i) By (7.2), \(R\ge\frac L4\ge C_*m^2\log R\) and \(\kappa=e^{-L/4}\le R^{-C_*m^2}\). So Proposition 2 with \(A=5D\) shows that (G2) fails with probability at most \(R^{-5D}\). By (2.6), (G1) fails with probability at most \(C(2R+1)^{2D}R^{-10D}\le R^{-5D}\).

(ii) We use Lemma 7. Here \(q\ge\frac{40R\,L^2}{24R}-1\ge L^2\). By (7.2), \(L^2\le16R^2\), so \(\ell+1\le CR^3\) and \((\ell+1)^Dp_0\le CR^{3D-5D}\le e^{-1}\).

(iii) If the box \(\Lambda\) is not localized, there are \(x,y\in\Lambda\) with \(|x-y|\ge r\) and \(Q_\Lambda(x,y)>\theta n^{-1/2}\) (take \(y=x_i\)). By (LOC) and Chebyshev's inequality the probability is at most \(n^2\cdot n^{1/2}\theta^{-1}C_{\rm loc}e^{-gr}\), and \(e^{-gr}\le\theta^2\). \(\square\)

**Lemma 10.** *Let \(\lambda_*,\nu_*>0\). There is \(\mu_1>0\), which depends on \(p,D,B,\rho_0,C_{\rm loc},g,\lambda_*,\nu_*\), such that the following holds for \(0<\mu\le\mu_1\), \(|\lambda|\le\lambda_*\), with the parameters (7.1). Let \(\Lambda\) be a localized box with \(n\le\mu^{-1/(32(p+1))}\) points, let \(\mathcal I\subset\Lambda\) be such that every \(b\in\partial\mathcal I\) is good and \(\Lambda_R(b)\subset\Lambda\). Let \(u\) be a solution of (1.1) with \(\sum_x|u|^2\le\nu_*\) and \(|u|^2\le\mu\) on \(\Lambda\times[t_1,t_2]\), where \(0\le t_2-t_1\le T\). Then*

\[ |N_{\mathcal I}(u(t_2))-N_{\mathcal I}(u(t_1))|\le\tfrac14\,\mu^{p+1/2} . \]

*Proof.* As \(\theta\le\mu^K\) with \(K\ge9\), and \(\gamma_0\ge L^{-20D}\), \(m\le L\), Lemma 6 can be applied at every \(b\in\partial\mathcal I\) and gives (6.1). Obviously \(n\mu\le1\). Moreover \(n^{2p+1}\le\mu^{-1/16}\), \(n^2\le\mu^{-1/32}\) and \(n^{p+3}\le\mu^{-1/16}\). So

\[ \varpi\le4(pK+1)\lambda_*\,\mu^{p-\frac14-\frac1{16}}\le\mu^{p-\frac38}\le\tfrac12,\qquad4n^2\mu\varpi\le4\mu^{p+\frac58-\frac1{32}}\le\tfrac1{12}\mu^{p+\frac12} \]

for small \(\mu\), and

\[ T\cdot2|\lambda|n^{p+3}\mu\,\varpi^K\le\lambda_*\,\mu^{\frac{15}{16}+K(p-\frac38-\frac14)}\le\tfrac1{12}\mu^{p+\frac12}, \]

because \(\frac{15}{16}+K(p-\frac58)\ge2p-\frac5{16}\ge p+\frac{11}{16}\) for \(K\ge2\), \(p\ge1\). Finally \(T\,C_2(1+\lambda_*)(1+\nu_*)Kn^{p+3}\theta\le C(\lambda_*,\nu_*)K\,\mu^{-\frac K4-\frac1{16}+K\lceil\log L\rceil}\le\frac1{12}\mu^{p+\frac12}\). Now use Lemma 8. \(\square\)

### 7.2 The exceptional events and the set \(\Omega_0\)

Let \(\mu_j=2^{-j}\), and let \(L_j,K_j,\theta_j,r_j,R_j,\ell_j,T_j,\dots\) be the numbers (7.1) for \(\mu=\mu_j\); they are defined for \(j\ge j_0(p)\). \(K_j\) is non-decreasing in \(j\), so \(T_{j+1}\ge2T_j\) for \(j\ge j_0(p)\), and \(T_j\ge\mu_j^{-2}\) for large \(j\). For \(j\ge j_0(p)\) let \(\mathfrak B_j=\mathfrak B_j^{(p)}\) be the event that at least one of the following two things happens (with the parameters for \(\mu_j\)):

- (α) there is \(x^*\in\mathbb Z^D\) with \(|x^*|\le T_j^4\) such that the box \(\Lambda_{\ell_j}(x^*)\) is not localized;
- (β) there is a bad point \(y_0\) with \(|y_0|\le2T_j^4\) whose cluster is not contained in \(\Lambda_{\lfloor\ell_j/8\rfloor}(y_0)\).

By Lemma 9, \(\mathbb P(\mathfrak B_j)\le C\,T_j^{4D}\bigl(\ell_j^{5D/2}\theta_j+e^{-L_j^2}\bigr)\). Here \(\log T_j\le\frac14K_jL_j\le CL_j^{3/2}\), whereas \(\log\frac1{\theta_j}=K_jL_j\lceil\log L_j\rceil\ge4\lceil\log L_j\rceil\log T_j\), and \(\ell_j\le8L_j^4\). So

\[ \text{for every }q\ge1\text{ there is }j(q,p)\text{ with}\quad\mathbb P(\mathfrak B_j)\le T_j^{-q}\le2^{-j}\quad\text{for }j\ge j(q,p). \tag{7.3}\]

Let \(\Omega_0\) be the event that \(V\) is regular in the sense of Section 1 and that for every \(p\ge1\) only finitely many of the events \(\mathfrak B_j^{(p)}\) occur. By the Borel–Cantelli lemma \(\mathbb P(\Omega_0)=1\). \(\Omega_0\) does not depend on \(\lambda\) and \(u(0)\).

### 7.3 The main step

**Lemma 11.** *Let \(p\ge1\), \(\lambda\in\mathbb R\), \(u(0)\in\ell^2(\mathbb Z^D)\), \(u(0)\neq0\). There is a (non-random) number \(j_1\ge j_0(p)\), which depends on \(p,\lambda,u(0),D,B,\rho_0,C_{\rm loc},g\), with the following property. If \(j\ge j_1\), \(V\) is regular, and \(\mathfrak B_j\) does not occur, then \(M(t)\ge\mu_j^2\) for all \(t\in[0,T_j]\).*

*Proof.* Let \(\nu=\sum_x|u|^2\). We write \(\mu=\mu_j\), \(T=T_j\) and so on. \(j_1\) is chosen so large that all the inequalities below hold for \(j\ge j_1\), that \(\mu\le\mu_1\) in Lemma 10 for \(\lambda_*=|\lambda|+1\), \(\nu_*=\nu\), and that

\[ \max_x|u(x,0)|^2=\max_{|x|\le T}|u(x,0)|^2\ge\mu . \tag{7.4}\]

*(a) A quiet shell.* Let \(L_0=\lceil T^2\rceil\). The sets \(\{x:2sL_0\le|x|<(2s+2)L_0\}\), \(1\le s\le\lceil T\rceil\), are disjoint. So for one of them \(\sum|u(x,0)|^2\le\nu/T\), where the sum is over this set. Let \(X=(2s+1)L_0\) for this \(s\); \(X\le T^4\). Let \(\chi(x)=\max\{0,1-||x|-X|/L_0\}\). It vanishes outside of the chosen set, \(0\le\chi\le1\), and \(|\chi(x)^2-\chi(y)^2|\le2/L_0\) for \(x\sim y\). By (1.1), \(\partial_t|u(x)|^2=2\sum_{y\sim x}\mathrm{Im}\bigl(\bar u(x)u(y)\bigr)\), so

\[ \Bigl|\tfrac d{dt}\sum_x\chi(x)^2|u(x)|^2\Bigr|=\Bigl|\sum_x\sum_{y\sim x}(\chi(x)^2-\chi(y)^2)\,\mathrm{Im}\bigl(\bar u(x)u(y)\bigr)\Bigr|\le\frac2{L_0}\sum_x\sum_{y\sim x}|u(x)||u(y)|\le\frac{4D\nu}{L_0}. \]

Hence \(\sum_x\chi^2|u(x,t)|^2\le(1+4D)\nu/T\) for \(0\le t\le T\). As \(\chi\ge\frac12\) for \(||x|-X|\le L_0/2\), and \(\mu^2T\ge\mu^{2-9/4}/8\to\infty\) (recall \(K\ge9\)),

\[ |u(x,t)|^2\le4(1+4D)\nu/T<\mu^2\qquad\text{if }\bigl||x|-X\bigr|\le L_0/2,\ 0\le t\le T. \tag{7.5}\]

*(b) The last time with maximum \(\mu\).* Suppose that \(M(t_2)<\mu^2\) for some \(t_2\in[0,T]\). The function \(\mathsf M(t)=\max_{|x|\le X}|u(x,t)|^2\) is continuous. By (7.4), \(\mathsf M(0)\ge\mu\), and \(\mathsf M(t_2)<\mu^2<\mu\). Let \(t_1\) be the last time in \([0,t_2]\) with \(\mathsf M(t_1)=\mu\). Then

\[ |u(x,t)|^2\le\mu\quad\text{for }|x|\le X,\ t_1\le t\le t_2,\qquad|u(x^*,t_1)|^2=\mu\ \text{ for some }x^*\text{ with }|x^*|\le X, \]

and \(|x^*|<X-L_0/2\) by (7.5).

*(c) The box and the inner set.* Let \(\Lambda=\Lambda_\ell(x^*)\), \(n=|\Lambda|\), and \(\mathcal I=\mathcal I(x^*,r)\) as in Section 5.3. As \(\ell\le L_0/2\), \(\Lambda\subset\{|x|\le X\}\), so \(|u|^2\le\mu\) on \(\Lambda\times[t_1,t_2]\). As \(|x^*|\le T^4\) and (α) does not happen, \(\Lambda\) is localized. Every cluster that belongs to \(\mathcal I\) contains a bad point \(y_0\) with \(|y_0-x^*|\le r+1\), so \(|y_0|\le2T^4\), and because (β) does not happen, the cluster lies in \(\Lambda_{\lfloor\ell/8\rfloor}(y_0)\). So

\[ \mathcal I\subset\Lambda_{r+1+\lfloor\ell/8\rfloor}(x^*),\qquad\Lambda_R(b)\subset\Lambda_{r+2+\lfloor\ell/8\rfloor+R}(x^*)\subset\Lambda\quad\text{for }b\in\partial\mathcal I. \]

All \(b\in\partial\mathcal I\) are good (Section 5.3). Finally \(n=(2\ell+1)^D\le CL^{4D}\le\mu^{-1/(32(p+1))}\). So Lemma 10 can be applied, and since \(p+\frac12\ge1\),

\[ N_{\mathcal I}(u(t_1))-N_{\mathcal I}(u(t_2))\le\tfrac14\mu . \tag{7.6}\]

*(d) The contradiction.* At time \(t_2\), \(N_{\mathcal I}\le\sum_{x\in\Lambda}|u(x,t_2)|^2\le n\mu^2\le\frac\mu8\). At time \(t_1\), if \(x_i\notin\mathcal I\), then \(|x_i-x^*|>r\) and \(|\varphi_i(x^*)|\le\theta\). So

\[ \mu^{1/2}=|u(x^*,t_1)|\le\sum_{x_i\in\mathcal I}|a_i||\varphi_i(x^*)|+\theta\sum_i|a_i|\le N_{\mathcal I}(u(t_1))^{1/2}+\theta(n\nu)^{1/2}, \]

hence \(N_{\mathcal I}(u(t_1))\ge\frac\mu2\). But \(\frac\mu2-\frac\mu8>\frac\mu4\), a contradiction to (7.6). \(\square\)

### 7.4 End of the proof

Let \(V\in\Omega_0\), and let \(p,\lambda,u(0)\) and \(j_1\) be as in Lemma 11. Let \(j_2\ge j_1\) be the smallest number such that none of the events \(\mathfrak B_j\), \(j\ge j_2\), occurs, and let \(t^*=T_{j_2}\). For \(t\ge t^*\) let \(j\ge j_2\) be the smallest number with \(T_j\ge t\). By Lemma 11, \(M(t)\ge2^{-2j}\). If \(j=j_2\), then \(t=T_j\); otherwise \(t>T_{j-1}\). So in both cases

\[ \log t\ge\log T_{j-1}\ge c\,j^{3/2}(\log j)^{-1/2} \]

(we may assume \(j_1\ge j_0(p)+1\)). If \(j_0(p)\) is large enough, the right-hand side is at least \(j\), so \(\log j\le\log\log t\) and \(j^{3/2}\le C\log t\,(\log\log t)^{1/2}\), that is, \(j\le C(\log t)^{2/3}(\log\log t)^{1/3}\). Hence

\[ M(t)\ge\exp\bigl(-C(\log t)^{2/3}(\log\log t)^{1/3}\bigr)\qquad(t\ge t^*), \]

where \(C\) depends only on \(p,D,B,\rho_0,C_{\rm loc},g\).

*Moments of \(t^*\).* Let \(p,\lambda,u(0)\) be fixed. For \(i\ge j_1\), \(\mathbb P(t^*>T_i)=\mathbb P(j_2>i)\le\sum_{j\ge i}\mathbb P(\mathfrak B_j)\le2T_i^{-q}\) for \(i\ge j(q,p)\), by (7.3) and \(T_{j+1}\ge2T_j\). For large \(i\), \(T_{i+1}\le T_i^2\). So for \(a\ge1\), with \(q=2a+1\),

\[ \mathbb E\,(t^*)^a\le C(a)+\sum_{i\ge i_0(a)}T_{i+1}^a\,\mathbb P(t^*>T_i)\le C(a)+2\sum_iT_i^{2a-q}<\infty . \]

The original equation (0.1) differs from (1.1) by the change of variables of Section 1. It multiplies \(t\) by a constant, and this changes only \(C\) and \(t^*\). Theorem A is proved. \(\square\)

## 8. Proof of Theorem B and Corollary B

### 8.1 Theorem B

*Scaling.* If \(\varepsilon<0\), we replace \(u\) by \((-1)^{x_1+\dots+x_D}u\); so let \(\varepsilon>0\). Let \(u\) solve (0.1) with \(\sum_x|u(x,0)|^2\le\nu_0\), and put

\[ v(x,t)=|\lambda|^{1/(2p)}\,u(x,t/\varepsilon),\qquad i\,\partial_tv=(\Delta+V/\varepsilon)v+\frac{\operatorname{sgn}\lambda}\varepsilon|v|^{2p}v,\qquad\sum_x|v(x,t)|^2\le|\lambda|^{1/p}\nu_0=s . \]

So \(v\) solves (1.1), with the potential \(V/\varepsilon\) and with a coefficient of modulus \(\lambda_*:=1/\varepsilon\), and

\[ |v(x,t)|^2\le\mu:=s\qquad\text{for all }x\in\mathbb Z^D,\ t\in\mathbb R . \tag{8.1}\]

We use the parameters (7.1) for this \(\mu\), and \(\nu_*=1\). "For small \(s\)" now means for \(s\le s_0(p,D,\varepsilon,\rho)\).

*The event.* Let \(X_0=\lfloor X\rfloor\), \(\Lambda=\Lambda_{X_0+\ell}(0)\), \(n=|\Lambda|\), and \(\mathcal I=\mathcal I(0,X_0+r)\) as in Section 5.3. Let \(\mathfrak G(X_0,s)\) be the event that \(\Lambda\) is localized and that no \(y_0\in\Lambda_{X_0+r+1}(0)\) is a bad point whose cluster is not contained in \(\Lambda_{\lfloor\ell/8\rfloor}(y_0)\). It depends only on \(p\), \(X_0\), \(s\) and \(V/\varepsilon\), not on \(\nu_0\), \(\lambda\) and \(u(0)\). Let \(c<1/(64D(p+1))\). Then \(n\le(2s^{-c}+2\ell+1)^D\le\mu^{-1/(32(p+1))}\) for small \(s\), and by Lemma 9

\[ \mathbb P(\mathfrak G(X_0,s)^c)\le C_{\rm loc}n^{5/2}\theta+n\,e^{-L^2}\le\mu^{-1}\bigl(C_{\rm loc}e^{-KL\log L}+e^{-L^2}\bigr)\le\frac1{\mathcal T(s)}, \]

if \(c\) is small, because \(KL\log L\ge\frac{c_0}2L^{3/2}(\log L)^{1/2}\) for small \(s\).

*The flux.* Suppose that \(\mathfrak G(X_0,s)\) happens. As in Section 7.3(c) we have

\[ \mathcal I\subset\Lambda_{X_0+r+1+\lfloor\ell/8\rfloor}(0),\qquad\Lambda_R(b)\subset\Lambda\ \text{ for }b\in\partial\mathcal I, \]

and all \(b\in\partial\mathcal I\) are good. By (8.1) and Lemma 10, for \(0\le t\le T\)

\[ |N_{\mathcal I}(v(t))-N_{\mathcal I}(v(0))|\le\tfrac14\mu^{p+1/2}. \tag{8.2}\]

*\(N_{\mathcal I}\) and the mass in boxes.* Let \(W'=\lfloor\ell/8\rfloor+2r+1\) and \(\delta_0=\theta n^{1/2}\). For every \(w\in\ell^2(\mathbb Z^D)\) with \(\sum_x|w|^2\le1\)

\[ \sum_{|x|\le X_0}|w(x)|^2-3n\delta_0\ \le\ N_{\mathcal I}(w)\ \le\sum_{|x|\le X_0+W'}|w(x)|^2+3n\delta_0 . \tag{8.3}\]

To see this, let \(a_i=\sum_{x\in\Lambda}\varphi_i(x)w(x)\) and \(w_{\mathcal I}=\sum_{x_i\in\mathcal I}a_i\varphi_i\); so \(\|w_{\mathcal I}\|^2=N_{\mathcal I}(w)\le1\) and \(\sum_i|a_i|\le n^{1/2}\). If \(|x|\le X_0\) and \(x_i\notin\mathcal I\), then \(|x-x_i|>r\) and \(|\varphi_i(x)|\le\theta\); so \(|w(x)-w_{\mathcal I}(x)|\le\delta_0\) for \(|x|\le X_0\). By the triangle inequality in \(\ell^2(\Lambda_{X_0}(0))\) the first sum in (8.3) is at most \((N_{\mathcal I}(w)^{1/2}+n^{1/2}\delta_0)^2\le N_{\mathcal I}(w)+2n^{1/2}\delta_0+n\delta_0^2\). This gives the first inequality. If \(x\in\Lambda\), \(|x|>X_0+W'\) and \(x_i\in\mathcal I\), then \(|x-x_i|>r\); so \(|w_{\mathcal I}(x)|\le\delta_0\) for these \(x\). Hence, with \(\mathsf b^2=\sum_{|x|\le X_0+W'}|w|^2\),

\[ N_{\mathcal I}(w)=\sum_{x\in\Lambda}\overline{w_{\mathcal I}(x)}\,w(x)\le N_{\mathcal I}(w)^{1/2}\,\mathsf b+\delta_0n^{1/2}\le\tfrac12N_{\mathcal I}(w)+\tfrac12\mathsf b^2+\delta_0n^{1/2}, \]

which gives the second inequality.

*Conclusion.* Since \(\sum_x|v(x,t)|^2\) does not depend on \(t\), (8.2) and (8.3) give for \(0\le t\le T\)

\[ \sum_{|x|>X_0+W'}|v(x,t)|^2\le\sum_{|x|>X_0}|v(x,0)|^2+\tfrac14\mu^{p+1/2}+6n\delta_0\le\sum_{|x|>X}|v(x,0)|^2+\mu^{p+1/2}, \]

because \(6n\delta_0\le6\mu^{K-1/8}\le\frac34\mu^{p+1/2}\) for small \(s\); note that \(K\to\infty\) as \(s\to0\). By (7.2), \(W'\le L^4=W(s)\), so \(|x|>X+W(s)\) implies \(|x|>X_0+W'\). Divide by \(|\lambda|^{1/p}\): since \(\mu^{p+1/2}|\lambda|^{-1/p}=s^{p-1/2}\nu_0\), this is the assertion of Theorem B for \(0\le t\le T/\varepsilon\). For small \(c\) and small \(s\) we have \(\varepsilon\mathcal T(s)\le T\), because \(\log T=\frac14KL-\log8\ge\frac{c_0}8L^{3/2}(\log L)^{-1/2}\). For negative times apply this to the solution \(\overline{u(x,-t)}\), on the same event. \(\square\)

*Remark (one event for all \(X\)).* The event \(\mathfrak G(X_0,s)\) depends on \(X\) only through the integer \(X_0\le s^{-c}\). There are at most \(s^{-c}+1\) such integers, and \(\mathcal T(s)\) is larger than every power of \(\frac1s\). So, if \(c\) is made smaller, then with probability at least \(1-1/\mathcal T(s)\) the potential has the property in Theorem B for all \(X\in[0,s^{-c}]\) at the same time.

### 8.2 Corollary B

The event \(\mathfrak G(X_0,s)\) in the proof of Theorem B does not depend on \(\nu_0,\lambda\) and \(u(0)\). By the Borel–Cantelli lemma, for almost every \(V\) the following is true for all \(p\ge1\) and all \(X\in\mathbb N\): the event \(\mathfrak G(X,2^{-j})\) happens for all \(j\ge j(p,X,V)\), and \(X\le2^{cj}\) for these \(j\).

Let \(u(0)\neq0\) and \(\eta>0\) be given, \(\nu=\sum_x|u(x,0)|^2\). Choose \(X\in\mathbb N\) with \(\sum_{|x|>X}|u(x,0)|^2\le\eta/2\). For \(\lambda\ne0\) let \(j\) be the integer with \(2^{-j-1}<|\lambda|^{1/p}\nu\le2^{-j}\), and let \(\nu_0=2^{-j}|\lambda|^{-1/p}\), so \(\nu\le\nu_0<2\nu\). If \(|\lambda|\) is small, then \(j\ge j(p,X,V)\), and we can use Theorem B with \(s=2^{-j}\) and this \(\nu_0\). For \(|t|\le\mathcal T(2^{-j})\) we get

\[ \sum_{|x|>X+W(2^{-j})}|u(x,t)|^2\le\frac\eta2+2^{-j(p-1/2)}\cdot2\nu\le\eta , \]

if \(|\lambda|\) is small. Finally \(\log2^j=\frac1p\log\frac1{|\lambda|}+O(1)\), where \(O(1)\) depends on \(\nu\). So for small \(|\lambda|\) we have \(W(2^{-j})\le16(\log\frac1{|\lambda|})^4\), and \(\mathcal T(2^{-j})\ge\exp\bigl(c'(\log\frac1{|\lambda|})^{3/2}(\log\log\frac1{|\lambda|})^{-1/2}\bigr)\) with \(c'>0\) that depends only on \(p,D,\varepsilon,\rho\). \(\square\)

## 9. Comparison with version 1, scope, credits

### 9.1 Comparison with version 1 (RESULT.md of 30 December 2026, dimension one)

| | version 1 | this note |
|---|---|---|
| dimension | \(D=1\), every hopping | every \(D\) for which (LOC) holds: \(D=1\), every hopping; \(D\ge2\), \(\lvert\varepsilon\rvert\,\lVert\rho\rVert_\infty<1/(64D^2)\) |
| lower bound for \(M(t)\), \(t\ge t^*\) | \(\exp(-C(\log t)^{3/4})\) | \(\exp(-C(\log t)^{2/3}(\log\log t)^{1/3})\) |
| small denominators: size | \(\log\frac1\kappa\ge C(m^3+m\log n)\) | \(\log\frac1\kappa\ge Cm^2\log R\) |
| small denominators: which \(k\) | all \(k\) with \(\lvert k\rvert_1\le m\) | centres in the inner half of the box |
| small denominators: method | recursion for eigenfunctions in \(x\), counting | variation of one site, Remez inequality |
| geometry | two cuts, one mode sum for each cut | one box, one set \(\mathcal I\) whose whole boundary is good |
| finite times (\(s\) small) | \(\exp(c(\log\frac1s)^{4/3})\), width \(C(\log\frac1s)^{5/3}\), every \(X\) | \(\exp(c(\log\frac1s)^{3/2}(\log\log\frac1s)^{-1/2})\), width \((\log\frac1s)^4\), \(X\le s^{-c}\) |
| finite times: exceptional probability | \(\exp(-c(\log\frac1s)^{2/3})\) | \(\exp(-c(\log\frac1s)^{3/2}(\log\log\frac1s)^{-1/2})\) |

So Theorem 1 of version 1 is contained in Theorem A. Proposition 3 of version 1 is not contained in Proposition 2 (it needs no condition on the centres), and Theorem 2 of version 1 is not contained in Theorem B (it allows every \(X\) and a smaller width). The two proofs have in common the perturbative scheme (Section 6 here), which works with any lower bound for the small denominators.

*Where the exponent \(2/3\) comes from.* If the maximum is \(\mu=e^{-L}\), then the scheme can be used up to an order \(K\) for which the small denominators, \(e^{-CK^2\log L}\), are still large compared with \(\mu\). So \(K\approx(L/\log L)^{1/2}\), and the maximum stays above \(\mu^2\) for a time \(\mu^{-K/4}\), whose logarithm is about \(L^{3/2}(\log L)^{-1/2}\).

### 9.2 What this does and does not settle

**Settled here**, for almost every \(V\), for every \(\lambda\), every integer \(p\ge1\) and every datum \(u(0)\in\ell^2(\mathbb Z^D)\), \(u(0)\neq0\), under the hypothesis (LOC), in particular in the two cases of Proposition 1:

- the maximum of the solution of Bourgain's equation [B, (3.15)] does not decay as fast as any power of \(t\), with an explicit rate (Theorem A); the participation number grows more slowly than every power of \(t\) (Corollary A);
- for small \(\lambda\) and fixed hopping, all but a small part of the mass stays within a distance \((\log\frac1s)^4\) of the ball \(|x|\le X\) in which it started (\(X\le s^{-c}\)), for times longer than every power of \(1/|\lambda|\) (Theorem B, Corollary B).

**Not settled:**

- Whether the maximum stays away from 0 for all times. For data with large nonlinear energy this is known (Kopidakis, Komineas, Flach and Aubry [KKFA], for \(p=1\)): the energy \(\mathcal H=\langle u,(\varepsilon\Delta+V)u\rangle+\frac\lambda{p+1}\sum_x|u|^{2p+2}\) is conserved, the first term is at most \((2D|\varepsilon|+B)\nu\) in modulus and \(\sum_x|u|^{2p+2}\le M(t)^p\nu\), so \(M(t)^p\ge(p+1)\bigl(|\mathcal H|-(2D|\varepsilon|+B)\nu\bigr)/(|\lambda|\nu)\) for all \(t\). This is positive for example if \(u(0)\) lives on one site and \(|\lambda|\nu^p>2(p+1)(D|\varepsilon|+B)\). For general data, in particular if \(|\lambda|\nu^p\) is small, it is not proved. It is known for special data, namely for the localized quasi-periodic solutions of [BW, Section 1] (small hopping) and [LW, Theorem 1.1] (\(D=1\), fixed hopping). For small data there are numerical and heuristic arguments that the maximum does not tend to 0 [JKA], [Aub]. Theorem A says how fast the maximum can decay, if it decays.
- Theorem A does not say where the maximum is. This note contains no upper bound for \(\sum_x|x|^2|u(x,t)|^2\) and no bound for the mass outside a ball for all times. For small \(|\lambda|^{1/p}\nu\) such bounds are proved in the companion note RESULT-SECOND-MOMENT.md, which uses Propositions 1 and 2 of this note: \(\bigl(\sum_x|x|^2|u(x,t)|^2\bigr)^{1/2}\) and the radius of the ball grow at most linearly in \(t\), with a speed that is smaller than every power of \(\lambda\).
- The question (1.4) of Bourgain and Wang [BW]: given \(u(0)\in\ell^2(\mathbb Z^D)\) and \(\kappa>0\), is there \(R\) such that \(\|u(t)\|_{\ell^2(\{x:|x|>R\})}<\kappa\) *for all* \(t\)? (This is the sense of the question; in the original the set is written \(\{\mathbb Z\setminus[-R,R]\}^d\), which for \(d\ge2\), read literally, is smaller.) This stays open. Corollary B gives such an \(R\), of size \((\log\frac1{|\lambda|})^4\), only up to the finite time stated there.
- Dimension \(D\ge2\) at small disorder is not treated. (LOC) is a statement about all energies. At small disorder it is, as far as I know, not proved for \(D=2\), and for \(D=3\) one expects extended states (see [Stolz, Section 9]), so that (LOC) should be false there.
- Potentials without a bounded density (for example Bernoulli), potentials with unbounded support (for example Gaussian) and quasi-periodic potentials are not treated. (For dimension one and every nonconstant distribution, with weaker rates, see now `RESULT-EVERY-LAW.md`; for every dimension and Hölder continuous distributions with some finite moment, for example Gaussian, see `RESULT-HOELDER-LAWS.md`.) (For quasi-periodic potentials, small hopping and long finite times see Cong, Shi and Wang, arXiv:2309.15706v1; for the quasi-periodic tangent potential, every hopping and all times see now `NOTE-MARYLAND-MODEL.md`.)
- The size of \(t^*\) is controlled only through its moments, which depend on \(\lambda\) and \(u(0)\) in a way that is not made explicit.

### 9.3 What is due to others, and what is new

*The scheme.* The strategy for Theorem A (a local perturbative scheme for the current through a boundary, whose order grows as the maximum decreases, and the contradiction with the last time at which the maximum has the size \(\mu\)) is that of De Roeck, Giacomin, Hannani and Huveneers [DGHH]. They prove the analogous statement, \(M(t)\ge\exp(-2(\log t)^{3/4})\) for the largest local energy \(M(t)\), in dimension one for a chain with random on-site energies in which neighbours are coupled by a quartic term and not by linear hopping, and they leave more general systems for future work. Giacomin [Gia] writes the equation with hopping in the basis of the eigenvectors of the Anderson operator and explains that the same scheme applies, if one has "probabilistic estimates on linear combinations of Anderson eigenvalues", which are "crucial to proving slow spreading in the DNLS". She suggests to derive them with the method of Imbrie and Mavi [IM] and writes that this work is in progress. Proposition 2 is such an estimate. The absence of resonant monomials by antisymmetry is also taken from [DGHH, Section 4.2]. The scheme goes back to Huveneers [Huv], who treats \(\mathbb Z^d\) for every \(d\ge1\), for thermal states and without fixed linear hopping. There the currents inside clusters of resonant bonds are replaced, by conservation of energy, by currents through the boundaries of the clusters [Huv, Section 4.2, Lemma 3]. De Roeck and Huveneers [DH, Section 3 and Definition 6.1] use for a quantum system, in every dimension, a surface that "slaloms" between the resonances. Approximate integrals whose order grows when the amplitude tends to 0, and the absence of resonant terms by parity, are already in Benettin, Fröhlich and Giorgilli [BFG], for oscillators on \(\mathbb Z^d\) without linear hopping. The scheme was carried out in the basis of the eigenmodes of a chain with fixed linear hopping (Klein–Gordon, small anharmonicity, thermal states, with a version for other states in their Theorem 4) by De Roeck, Huveneers and Prośniak [DHP, Sections 4.1–4.2]; there, centres of modes are used in estimates (Section 6.1), while the current is defined in real space.

*Combinations of eigenvalues.* The question how often an integer combination of eigenvalues of the Anderson model is small was raised by Aizenman and Warzel [AW, Section 1] and by Fishman, Krivolapov and Soffer [FKS1], in both cases because of nonlinear equations such as (0.1). [AW, Theorem 3.1] treats eigenvalues whose eigenfunctions have sufficiently different profiles; "[r]egrettably, the results presented here do not address the corresponding question for eigenvalues with overlapping eigenfunctions". [FKS1, Theorem 7] bounds a fractional moment of \(1/|\sum c_kE_{i_k}|\) outside a set of probability \(\delta\), with a constant whose dependence on \(\delta\) is not specified. In [FKS2] the bound that is needed is a conjecture (Conjecture 3, Corollary 4), and its proof is named as an open problem; see also the review [FKS3, Section 3.3]. For two eigenvalues in dimension one, Klopp [Kl, Lemma 2.4(2)] shows that a small gradient of the difference forces many independent conditions on the potential; this is the idea behind the proof in version 1. The variation of one site, together with the Minami estimate, was used by Liu and Wang [LW, Theorems 2.1, 2.5] for integer combinations of a fixed number of eigenvalues with far separated eigenfunctions, together with at most two further eigenvalues of the box. De Roeck, Huveneers and Prośniak [DHP, Theorem 5] treat integer combinations of the *square roots* of the eigenvalues, by a method which, as they remark, would not have worked for the nonlinear Schrödinger equation. For one fixed box in dimension one, Li, Pham, Pham and Shen [LPPS, Theorem 1.10] prove that \(\sum_jc_jE_j\) has an absolutely continuous distribution if the \(c_j\) are not all equal, without a rate. For non-interacting particles the two-volume bounds of Chulaevsky and Suhov [CS, Theorem 2.2] concern sums \(\sum_iE_i-\sum_iE_i'\) for two configurations in distant places. New in Proposition 2 is that all integer combinations of the eigenvalues themselves with centres in the inner half of a box are treated, in every dimension in which (LOC) holds, with an explicit dependence on \(m\) and \(R\). That such a combination is controlled by its derivative at a site far from the centres, where one eigenfunction dominates and a lower bound for it is available, is for \(D=1\) already in [FKS1, (10), Corollary 3, Proposition 4 and the proof of Theorem 7]. New in the proof, as far as I could find, are the observation that there the combination is, as a function of the potential at this site, nearly a rational function with few well separated poles, and the separation of the poles (Lemmas 3 to 5). (Corrected on 30 December 2026.)

*Long finite times.* See the text after Corollary B: [WZ], [CSZ], [MSWZ] for small hopping; Fishman, Krivolapov and Soffer (2008) for times of order \(\lambda^{-2}\) at fixed hopping, continued in [FKS2] to every order in \(\lambda\), in part under conjectures; [DHP] for the Klein–Gordon chain with fixed hopping. Wang and Zhang [WZ, Section 1] explain that they need small hopping because of the small denominators: with the basis of eigenfunctions they "would have needed precise information on how the eigenfunctions vary as the potential varies". Mi, Sun, Wang and Zhao [MSWZ, Section 1.3] name fixed hopping, and also the geometry of barriers in higher dimension, as problems for further work.

*Heuristic theory.* Basko [Bas, (3.8) and the text around it] predicts that the size of a packet grows like \(\exp([C\ln t]^{1/3})\), "slower than any power law". This agrees with Corollary A and is not used.

*Standard tools.* Sections 2.1 to 2.3: rank-one perturbation and spectral averaging are standard; the two-eigenvalue estimate is due to Minami, and the proof given here is that of Combes, Germinet and Klein [CGK]. Lemma 1(a) is a weak form of the Remez inequality. Section 3.1 is the fractional moment method of Aizenman and Molchanov, and the passage from the Green function to \(Q_\Lambda\) by Hölder's inequality is the one in Section 6 of [Stolz]. Section 3.2 is the method of Kunz and Souillard; I used the presentation of [Dam]. The percolation argument in Lemma 7 is standard; a similar one is in [Huv, Section 4.2].

*New, as far as I could find:* Proposition 2 and its proof; the definition of the norm in an inner set \(\mathcal I\) by the centres of the modes of one box, which makes it possible to go around clusters of bad points, as in [Huv, Section 4.2] and [DH, Definition 6.1], also for fixed linear hopping and for single solutions; Theorems A and B with linear hopping. The literature was searched on 30 December 2026 (arXiv, citation lists in Semantic Scholar and OpenAlex, HAL, Zenodo, Crossref). Papers that are not openly available could be seen only as abstracts.

**References.** All were read at the place cited, except [B], which is quoted from the problem sheet, [BFG] and [IM] (see there), and one paper that is not openly available: S. Fishman, Y. Krivolapov, A. Soffer, *On the problem of dynamical localization in the nonlinear Schrödinger equation with a random potential*, J. Stat. Phys. 131 (2008) 843–865, quoted from [FKS2], [CSZ] and [MSWZ].

- [AW] M. Aizenman, S. Warzel, *On the joint distribution of energy levels of random Schrödinger operators*, arXiv:0804.4231v2 (4 November 2008); J. Phys. A 42 (2009) 045201. Sections 1 and 3.
- [Aub] S. Aubry, *Diffusion without spreading of a wave packet in nonlinear random models*, arXiv:2212.05771v1 (12 December 2022). Abstract.
- [B] J. Bourgain, *Recent progress on quasi-periodic lattice Schrödinger operators and Hamiltonian PDEs*, Russian Math. Surveys 59:2 (2004) 231–246, Section 3, after (3.15).
- [Bas] D. M. Basko, *Weak chaos in the disordered nonlinear Schrödinger chain: destruction of Anderson localization by Arnold diffusion*, arXiv:1005.5033v3 (22 September 2011); Ann. Phys. 326 (2011) 1577–1655. Introduction and the text around (3.8).
- [BFG] G. Benettin, J. Fröhlich, A. Giorgilli, *A Nekhoroshev-type theorem for Hamiltonian systems with infinitely many degrees of freedom*, Comm. Math. Phys. 119 (1988) 95–108, doi:10.1007/BF01218262. Theorem in Section 1, Sections 2 and 4. Not open on the page of the journal; it was read by an auditor of this note, and it is quoted here from his report; see also [CSZ, Section 1].
- [BW] J. Bourgain, W.-M. Wang, *Quasi-periodic solutions of nonlinear random Schrödinger equations*, J. Eur. Math. Soc. 10 (2008) 1–45, arXiv:0805.4632. (1.4), and the Theorem, its Corollary and the Remark on periodic solutions in Section 1.
- [CGK] J.-M. Combes, F. Germinet, A. Klein, *Generalized eigenvalue-counting estimates for the Anderson model*, arXiv:0804.3202v3 (19 March 2009); J. Stat. Phys. 135 (2009) 201–216. Theorem 2.1 and Section 4.
- [CS] V. Chulaevsky, Y. Suhov, *Efficient Anderson localization bounds for large multi-particle systems*, arXiv:1404.3978v1 (15 April 2014); J. Spectr. Theory 7 (2017) 269–320. Theorem 2.2.
- [CSW] H. Cong, Y. Shi, X. Wu, *Long-time Anderson localization for the nonlinear random Schrödinger equation on \(\mathbb Z^d\)*, J. Stat. Phys. 191 (2024) 116, doi:10.1007/s10955-024-03333-5. Theorem 1.1.
- [CSZ] H. Cong, Y. Shi, Z. Zhang, *Long-time Anderson localization for the nonlinear Schrödinger equation revisited*, arXiv:2006.04332v2 (19 November 2020); J. Stat. Phys. 182 (2021) 10. Section 1, Theorem 1.2.
- [Dam] D. Damanik, *A short course on one-dimensional random Schrödinger operators*, arXiv:1107.1094v1 (6 July 2011), Section 4.1.
- [DGHH] W. De Roeck, L. Giacomin, A. Hannani, F. Huveneers, *Sub-power law decay of the wave packet maximum in disordered anharmonic chains*, arXiv:2502.02344v1 (4 February 2025); Nonlinearity 39 (2026) 045002. The arXiv version was read completely.
- [DH] W. De Roeck, F. Huveneers, *Asymptotic quantum many-body localization from thermal disorder*, arXiv:1308.6263v2 (15 May 2014); Comm. Math. Phys. 332 (2014) 1017–1082. Section 3, Definition 6.1.
- [DHP] W. De Roeck, F. Huveneers, O. A. Prośniak, *Long persistence of localization in a disordered anharmonic chain beyond the atomic limit*, arXiv:2308.11243v2 (2 January 2025); Comm. Math. Phys. 406 (2025) 155. Introduction, Theorems 4 and 5, Sections 4, 5 and 6.1.
- [FKS1] S. Fishman, Y. Krivolapov, A. Soffer, *On the distribution of linear combinations of eigenvalues of the Anderson model*, arXiv:0809.0121v1 (31 August 2008). (10), Corollary 3, Proposition 4, Theorem 7 and its proof.
- [FKS2] S. Fishman, Y. Krivolapov, A. Soffer, *Perturbation theory for the nonlinear Schrödinger equation with a random potential*, arXiv:0901.4951v2 (7 September 2009); Nonlinearity 22 (2009) 2861–2887. Conjecture 3 and Corollary 4, Section 8.
- [FKS3] S. Fishman, Y. Krivolapov, A. Soffer, *The nonlinear Schrödinger equation with a random potential: results and puzzles*, arXiv:1108.2956v1 (15 August 2011); Nonlinearity 25 (2012) R53–R72. End of Section 3.3.
- [Gia] L. Giacomin, *An approach to transport phenomena using the renormalization group*, thesis, 20 November 2025, doi:10.70675/a7f92461z115bz4952z8925z8dfa44ae878f. Section "Towards a proof of ultra-slow transport in the DNLS chain beyond the atomic limit".
- [Huv] F. Huveneers, *Drastic fall-off of the thermal conductivity for disordered lattices in the limit of weak anharmonic interactions*, arXiv:1203.3587v5 (16 April 2014); Nonlinearity 26 (2013) 837–854. Sections 2, 4.1, 4.2 and 5.1.
- [IM] J. Z. Imbrie, R. Mavi, *Level spacing for non-monotone Anderson models*, arXiv:1506.06692v3; J. Stat. Phys. 162 (2016) 1451–1484. Quoted from [Gia].
- [JKA] M. Johansson, G. Kopidakis, S. Aubry, *KAM tori in 1D random discrete nonlinear Schrödinger model?*, arXiv:1007.1912v1 (12 July 2010); EPL 91 (2010) 50001. Abstract.
- [KKFA] G. Kopidakis, S. Komineas, S. Flach, S. Aubry, *Absence of wave packet diffusion in disordered nonlinear systems*, arXiv:0710.2621v1 (13 October 2007); Phys. Rev. Lett. 100 (2008) 084103.
- [Kl] F. Klopp, *Decorrelation estimates for the eigenlevels of the discrete Anderson model in the localized regime*, arXiv:1004.1261v2 (5 September 2010); Comm. Math. Phys. 303 (2011) 233–260. Lemma 2.4 and its proof.
- [LPPS] J. Li, M.-Q. Pham, T. Pham, C.-Y. Shen, *Explicit dimension expansion for analytic maps and spectral averaging for Jacobi operators with singular site laws*, arXiv:2611.41745v1 (30 November 2026), Theorem 1.10.
- [LW] W. Liu, W.-M. Wang, *Nonlinear Anderson localized states at arbitrary disorder*, arXiv:2201.00173v1 (1 January 2022); Comm. Math. Phys. 405 (2024) 272. Theorem 1.1, Section 2.
- [MSWZ] L. Mi, Y. Sun, P. Wang, J. Zhao, *Super power-law long time dynamical localization for nonlinear disordered Schrödinger equation*, arXiv:2612.26818v1 (16 December 2026), Section 1, Theorem 1.1.
- [Stolz] G. Stolz, *An introduction to the mathematics of Anderson localization*, arXiv:1104.2317v1 (12 April 2011); Contemp. Math. 552 (2011) 71–108. Sections 4, 6 and 9.
- [WZ] W.-M. Wang, Z. Zhang, *Long time Anderson localization for nonlinear random Schrödinger equation*, arXiv:0805.3520v1 (22 May 2008); J. Stat. Phys. 134 (2009) 953–968. Section 1, Theorem 1.1.
