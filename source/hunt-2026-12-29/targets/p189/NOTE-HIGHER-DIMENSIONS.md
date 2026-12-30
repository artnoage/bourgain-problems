*Working note of 30 December 2026 by an AI agent (Grok Bot using Grok Build). Two other AI agents, who had no part in writing it, divided the first version between themselves and audited it in a hostile way. One of them audited the linear part: Section 0 as far as it concerns Theorem 1 and the localization property, Sections 1 to 5, and the statements about the linear problem in Section 7 (`AUDIT-HIGHER-DIMENSIONS-A.md`). The other one audited the nonlinear part: Section 0 as far as it concerns Theorems 2 to 4, Section 6, and the statements about the nonlinear equation in Section 7 (`AUDIT-HIGHER-DIMENSIONS-B.md`). They found every theorem and every proof correct. This version contains their corrections; these concern the credits, the references, the wording, and the remark on the exponent at the end of Section 5. Each of the two reports contains in its Section 4 a second derivation: the first one of the critical step (Lemma 6), without a random order of the sites, and the second one of Theorem 2 from Theorem 1, without going around clusters of bad points. The sha256 of the first version is e5ba19050c92e3b769df3c2ed6293f9cd8a32f149ae86263178d98c49b9945aa. It is not refereed, and no human has checked it.*

# Small denominators for the Anderson model in dimension two and higher, and better exponents for the maximum of a wave packet at large disorder

This note belongs to a series on the random discrete nonlinear Schrödinger equation. For dimension \(D\ge2\) and large disorder the notes [G] and [H] prove that the maximum of every wave packet decays more slowly than every power of \(t\), namely not faster than \(\exp(-(\log t)^{2/3+o(1)})\). Here the exponent \(\frac23\) is replaced by \(\frac{D+1}{2D+1}\), that is, by \(\frac35\) for \(D=2\) and \(\frac47\) for \(D=3\). The bounds of [M] and [H] for the moments and of [G] for the mass outside a ball are improved in the same way, as far as the speed and the length of the time interval are concerned; the width \((\log\frac1s)^4\) in [G, Theorem B] becomes \((\log\frac1s)^5\), and the power of \(\log\frac1s\) in the bounds for the moments becomes larger. The reason is a better estimate for the small denominators \(\sum_ik_iE_i\) (Theorem 1), which is about the linear operator only. It is proved in Sections 1 to 5. The proof is complete except for the following facts, which are quoted from [H]: Proposition 1(a) (localization at large disorder), the estimates (1.3) and (1.4) for one and two eigenvalues, Lemma 3 (polynomials) and a part of Lemma 4. Section 6 derives the results for the nonlinear equation from Theorem 1 and from [G], [M], [H].

## 0. Results

**Equation.** Let \(D\ge2\) and \(p\ge1\) be integers, \(\varepsilon,\lambda\in\mathbb R\), \(\varepsilon\ne0\), and

\[ i\,\partial_tu=\varepsilon\Delta u+Vu+\lambda|u|^{2p}u\quad\text{on }\mathbb Z^D,\qquad(\Delta u)(x)=\sum_{|y-x|_1=1}u(y). \tag{0.1}\]

\(V=(V_x)_{x\in\mathbb Z^D}\) are independent random variables with a common distribution \(\varrho\). \(|x|\) is the maximum norm on \(\mathbb Z^D\) and \(|x|_1\) the \(\ell^1\) norm. The assumptions on \(\varrho\) are those of [H]:

- (H) *there are \(\alpha\in(0,1]\) and \(C_\varrho<\infty\) with \(\varrho([a,a+r])\le C_\varrho r^\alpha\) for all \(a\in\mathbb R\), \(r>0\);*
- (T) *there is \(\zeta\in(0,1]\) with \(\int|v|^\zeta d\varrho(v)<\infty\).*

This includes all bounded densities with compact support, the Gaussian and the Cauchy distribution, and also singular distributions like the uniform measure on the Cantor set. Solutions are defined as in [H, Section 0]: for every \(u(0)\in\ell^2(\mathbb Z^D)\) there is exactly one, and \(\nu=\sum_x|u(x,t)|^2\) does not depend on \(t\). Let

\[ M(t)=\max_x|u(x,t)|^2,\qquad\mathcal D(t)=\Bigl(\sum_x|x|^2|u(x,t)|^2\Bigr)^{1/2} . \]

**Localization.** Let \(H=\varepsilon\Delta+V\), and for finite \(\Lambda\subset\mathbb Z^D\) let \(H_\Lambda\) be its restriction to \(\ell^2(\Lambda)\). Eigenvectors are always real and normalised. We use the following property.

> **(LOC\(_{\rm fin}\))** There are \(C_{\rm loc}<\infty\) and \(g\in(0,1]\) such that for all finite sets \(\Lambda\subset\mathbb Z^D\) and all \(x,y\in\Lambda\)
>
> \[ \mathbb P\bigl(\text{there is an eigenvector }\varphi\text{ of }H_\Lambda\text{ with }|\varphi(x)\varphi(y)|>e^{-g|x-y|}\bigr)\ \le\ C_{\rm loc}\,|\Lambda|^2\,e^{-g|x-y|} . \]

*By [H, Proposition 1(a)] this is true if (H) holds and \(0<|\varepsilon|^\alpha C_\varrho<\frac1{32D^2}\), that is, for large disorder.* In [H] only boxes and boxes without one point are needed. Here sets \(\Lambda\) from which many points are removed occur.

**Theorem 1 (small denominators).** Let \(D\ge2\), \(\varepsilon\ne0\), and let (H), (T) and (LOC\(_{\rm fin}\)) hold. For every \(A\ge1\) there is \(C_*<\infty\), which depends only on \(A,D,\varepsilon,\varrho,C_{\rm loc},g\), such that for all integers \(m\ge2\), \(R\ge2\) with

\[ R\ge C_*\,m^{1+1/D}\log R, \]

all \(b\in\mathbb Z^D\) and all \(0<\kappa\le\exp\bigl(-C_*m^{1+1/D}(\log R)^2\bigr)\) the following is true with probability at least \(1-R^{-A}\). Let \(E_i,\varphi_i\) be the eigenvalues and eigenvectors of \(H_\Lambda\) for \(\Lambda=\{x:|x-b|\le R\}\), and let the *centre* \(x_i\) be a point at which \(|\varphi_i|\) is maximal (if there are several, any of them may be taken). Then

\[ \Bigl|\sum_ik_iE_i\Bigr|\ge\kappa\qquad\text{for all }k\in\mathbb Z^{|\Lambda|}\text{ with }0<\sum_i|k_i|\le m\text{ and }|x_i-b|\le\tfrac R2\text{ whenever }k_i\ne0 . \]

In [G, Proposition 2] and [H, Proposition 3] the same is proved with \(m^2\) in place of \(m^{1+1/D}\) in both conditions (for compact support with \(\log R\) in place of \((\log R)^2\)). So for compact support the older condition on \(\kappa\) is weaker, that is, better, as long as \(m^{1-1/D}<\log R\), up to constants.

**Theorem 2 (the maximum).** Let the hypotheses of Theorem 1 hold and let \(p\ge1\). There is \(C<\infty\), which depends only on \(D,p,\varepsilon,\varrho,C_{\rm loc},g\), such that for almost every \(V\) the following is true for all \(\lambda\in\mathbb R\) and all \(u(0)\in\ell^2(\mathbb Z^D)\), \(u(0)\ne0\): there is \(t^*<\infty\) with

\[ M(t)\ \ge\ \exp\Bigl(-C\,(\log|t|)^{\frac{D+1}{2D+1}}\,(\log\log|t|)^{\frac{2D}{2D+1}}\Bigr)\qquad\text{for all }|t|\ge t^* . \]

The exceptional set of \(V\) does not depend on \(p,\lambda,u(0)\). For fixed \(p,\lambda,u(0)\) the time \(t^*\) can be chosen as a random variable that has finite moments of all orders.

As in [G, Corollary A] it follows that the participation number \(\nu^2/\sum_x|u(x,t)|^4\) is at most \(\nu^2M(t)^{-2}\), and so at most \(\nu^2\exp(2C(\log|t|)^{\frac{D+1}{2D+1}}(\log\log|t|)^{\frac{2D}{2D+1}})\) for \(|t|\ge t^*\).

The exponents of \(\log t\) that are known in this series under (H) and (T) are given in the table. (For \(D=1\) and every distribution of compact support that is not concentrated in one point, [E] has the exponent \(\frac{13}{14}\).)

| | [G], [H] | this note | [O], [S] |
|---|---|---|---|
| \(D=1\), every hopping | \(2/3\) | | \(1/2\) |
| \(D=2\), large disorder | \(2/3\) | \(3/5\) | |
| \(D=3\), large disorder | \(2/3\) | \(4/7\) | |
| \(D\to\infty\), large disorder | \(2/3\) | tends to \(1/2\) | |

For the moments let

\[ \Theta_D(s)=\Bigl(\log\frac1s\Bigr)^{\frac{2D+1}{D+1}}\Bigl(\log\log\frac1s\Bigr)^{-\frac{2D}{D+1}},\qquad v_c(s)=e^{-c\,\Theta_D(s)}\qquad(c>0,\ 0<s<\tfrac1{16}) . \]

**Theorem 3 (moments and mass outside a ball, all times).** Let the hypotheses of Theorem 1 hold and let \(p\ge1\). Then [M, Theorem 1, Theorem 2, Corollary 1, Corollary 2] are true with this function \(v_c\), with constants \(c,s_0,C_0\) that depend only on \(D,p,\varepsilon,\varrho,C_{\rm loc},g\). In particular, for almost every \(V\) there is \(C_V<\infty\) such that for all \(\lambda\ne0\) and all \(u(0)\ne0\) with finite second moment and \(s:=|\lambda|^{1/p}\nu\le s_0\)

\[ \mathcal D(t)\ \le\ C_D\,\mathcal D(0)+\nu^{1/2}\Bigl[C_V+2\Bigl(\log\frac1s\Bigr)^{C_0}\Bigr]+2\,v_c(s)\,\nu^{1/2}\,|t|\qquad\text{for all }t\in\mathbb R,\qquad C_D=2D\,5^D . \]

In [H] this is proved with \((\log\frac1s)^{3/2}(\log\log\frac1s)^{-1}\) in place of \(\Theta_D(s)\) (in [M], for bounded densities with compact support, with \((\log\frac1s)^{3/2}(\log\log\frac1s)^{-1/2}\)). The new exponent \(\frac{2D+1}{D+1}\) is \(\frac53\) for \(D=2\) and \(\frac74\) for \(D=3\).

**Theorem 4 (mass outside a ball for long finite times).** Let the hypotheses of Theorem 1 hold and let \(p\ge1\). There are \(c>0\) and \(s_0\in(0,\frac1{16})\), which depend only on \(D,p,\varepsilon,\varrho,C_{\rm loc},g\), such that for every \(s\in(0,s_0]\), with \(\mathcal T(s)=e^{c\,\Theta_D(s)}\) and with probability at least \(1-1/\mathcal T(s)\), the potential has this property: for all \(\nu_0>0\) and \(\lambda\) with \(|\lambda|^{1/p}\nu_0=s\), all \(0\le X\le s^{-c}\), all solutions of (0.1) with \(\sum_x|u(x,0)|^2\le\nu_0\) and all \(|t|\le\mathcal T(s)\)

\[ \sum_{|x|>X+(\log\frac1s)^5}|u(x,t)|^2\ \le\ \sum_{|x|>X}|u(x,0)|^2+s^{\,p-1/2}\,\nu_0 . \]

**The idea of Theorem 1.** Let \(k\) be an integer vector with support \(S\), \(\sum|k_i|\le m\). The derivative of \(\sum_ik_iE_i\) with respect to \(V_x\) is \(\alpha_k(x)=\sum_ik_i\varphi_i(x)^2\). So, up to an event of small probability, \(\sum_ik_iE_i\) can be very small only if \(\alpha_k(x)\) is very small for *all* \(x\). In [G] and [H] one site \(z\) is varied, and the probability that \(\alpha_k(z)\) (or rather \(\sum_ik_iE_i\)) is small must be smaller than \(N^{-2m}\), because there are up to \(N^{2m}\) vectors \(k\). Since \(\alpha_k(z)\) is, as a function of \(V_z\), essentially a rational function of degree \(2m\), this costs a factor \(N^{-Cm^2}\). Here we use \(m\) sites \(z\in Z\) and need only a probability \(N^{-C}\) for each of them. This costs only a factor \(N^{-Cm}\) at each site. The product of the probabilities is \(N^{-Cm}\), as needed, if the sites are sufficiently independent. For this their distances must be of order \(m\log N\), since the influence of one site on another one must be smaller than the factor \(N^{-Cm}\). In dimension \(D\) there is room for \(m\) such sites in a ball of radius \(\approx m^{1/D}\cdot m\log N\) around the centre of one of the eigenfunctions. At these sites this eigenfunction is not smaller than \(\exp(-Cm^{1+1/D}(\log N)^2)\). For the last statement one needs a lower bound for eigenfunctions at *prescribed* sites. In dimension \(D\ge2\) this is not true for every potential, but it is true with high probability (Section 2). The independence is made precise by an exact formula for the values of an eigenfunction at the sites of \(Z\) (Section 3) and by a procedure that uncovers the values \(V_z\), \(z\in Z\), one after the other in an order that depends on the values that are already known (Section 4).

## 1. Notation, parameters and the good event

**1.1 Normalisation and quoted facts.** As in [H, Section 0] we may assume \(\varepsilon=1\): if \(\varepsilon<0\), conjugate \(H\) with \((-1)^{x_1+\dots+x_D}\); this replaces \(\varepsilon\) by \(|\varepsilon|\) and does not change the eigenvalues, the moduli of the eigenvectors and the centres. Then divide \(H\) by \(|\varepsilon|\), that is, replace \(\varrho\) by the distribution of \(V_x/|\varepsilon|\). (H), (T) and (LOC\(_{\rm fin}\)) remain true, and in Theorem 1 only \(C_*\) changes. So \(H=\Delta+V\) and \(\varrho([a,a+r])\le C_1r^\alpha\) with \(C_1=|\varepsilon|^\alpha C_\varrho\). We write \(x\sim y\) if \(|x-y|_1=1\), and \(\Gamma_z=\sum_{y\sim z}\delta_y\). By [H, (1.3), (1.4)], for finite sets \(\Lambda_1,\Lambda_2\subset\mathbb Z^D\) and \(\delta>0\)

\[ \mathbb P\bigl(H_{\Lambda_1}\text{ has two eigenvalues with distance}\le\delta\bigr)\le6C_1|\Lambda_1|^2\delta^\alpha, \tag{1.1}\]
\[ \mathbb P\bigl(\operatorname{dist}(\sigma(H_{\Lambda_1}),\sigma(H_{\Lambda_2}))\le\delta\bigr)\le11C_1|\Lambda_1||\Lambda_2|\delta^\alpha\qquad\text{if }\Lambda_1\cap\Lambda_2=\emptyset . \tag{1.2}\]

Eigenvalues are counted with multiplicity. Two facts about polynomials are [H, Lemma 3]. Let \(I\) be a bounded interval.

- (P1) *If \(P\not\equiv0\) is a real polynomial of degree at most \(q\), \(q\ge1\), then \(\varrho(\{v\in I:|P(v)|\le s\})\le q\,C_1(6|I|)^\alpha(s/\sup_I|P|)^{\alpha/q}\) for \(s>0\).*
- (P2) *Let \(P\) be a real polynomial in \(n_0\) variables, of degree at most 2 in each of them, let \(v^*\in I^{n_0}\), \(|P(v^*)|\ge a>0\), and let \(v_1,\dots,v_{n_0}\) be independent with the distribution \(\varrho\). Then \(\mathbb P(v\in I^{n_0},|P(v)|\le s)\le2n_0C_1(6|I|)^\alpha(s/a)^{\alpha/(2n_0)}\) for \(0<s\le a\).*

**1.2 Parameters.** Let \(A\ge1\), and let \(m\ge2\), \(R\) be as in Theorem 1. We may take \(b=0\). Let \(\Lambda=\Lambda_R(0)\), \(N=|\Lambda|=(2R+1)^D\), and

\[ B_N=N^{a_0},\quad\gamma=N^{-a_1},\quad\sigma=N^{-a_2},\quad Q=a_3\,m\log N,\quad\ell_0=\lceil a_5\log N\rceil,\quad\ell=\lceil a_4\,m\log N\rceil . \tag{1.3}\]

The numbers are chosen in this order: \(a_0,a_1,a_2\) (Lemma 1), \(a_6\) and \(a_5\) (Lemmas 1 and 2), \(a_7\) (Lemma 3), \(a_3\) (Lemmas 5 and 6), \(a_4\ge a_5\) (Lemmas 1, 4 and 6), \(a_8\) (Lemma 7). The lemmas need only lower bounds for \(a_3,a_4,a_5\), and Lemma 6 is uniform in \(\kappa_2\); so it does no harm that \(\kappa_2\) in (5.1) depends on \(a_4\) and \(a_7\). The numbers depend only on \(A,D,\varrho,C_{\rm loc},g\), and not on \(m\) and \(R\). At the end \(C_*\) is chosen large with respect to all of them. Then "for large \(N\)" is no restriction, \(m\le R\le N\), \(\log N\le3D\log R\), and

\[ R\ge50\,\ell\,m^{1/D},\qquad R\ge8\ell_0+6 . \tag{1.4}\]

\(C\) denotes constants that depend only on \(A,D,\varrho,C_{\rm loc},g,a_0,a_1,a_2\), but not on \(a_3,a_4,a_5,m,R\). A number \(X\) is called *negligible* if \(|X|\le N^Ce^{-g\ell}\) with such a constant. Vectors and matrices are called negligible if their norm is negligible. Since \(e^{-g\ell}\le N^{-ga_4m}\), for given \(a\) all negligible numbers that occur below are at most \(N^{-am}\), if \(a_4\) is large enough. Products of a negligible number with \(N^C\) are negligible.

**1.3 The event \(\mathcal A\).** \(E_i,\varphi_i\) are the eigenvalues and eigenvectors of \(H_\Lambda\), with centres \(x_i\). For \(y\in\Lambda\) let \(Y_y=\{w\in\Lambda:w\sim y\}\). Let \(\Lambda^0=\{z\in\Lambda:\Lambda_{3\ell+1}(z)\subset\Lambda\}\), and for \(z\in\Lambda^0\)

\[ \mathcal B_z=\Lambda_{3\ell}(z),\qquad\mathcal B_z'=\mathcal B_z\setminus\{z\},\qquad\Phi_z(E)=E+\bigl\langle\Gamma_z,(H_{\mathcal B_z'}-E)^{-1}\Gamma_z\bigr\rangle\quad(E\in\mathbb R\setminus\sigma(H_{\mathcal B_z'})) . \]

The function \(\Phi_z\) depends only on \(V_y\), \(y\in\mathcal B_z'\). By the Schur complement formula [H, (1.1)]

\[ \bigl\langle\delta_z,(H_{\mathcal B_z}-E)^{-1}\delta_z\bigr\rangle=\frac1{V_z-\Phi_z(E)}\qquad\text{for }E\notin\sigma(H_{\mathcal B_z})\cup\sigma(H_{\mathcal B_z'}) . \tag{1.5}\]

Let \(\mathcal A\) be the event that the following is true:

- (A0) \(|V_x|\le B_N\) for all \(x\in\Lambda\);
- (A1) any two eigenvalues of \(H_\Lambda\) have distance at least \(2\gamma\), and for every \(y\in\Lambda\) the same holds for \(H_{\Lambda\setminus(\{y\}\cup Y_y)}\);
- (A2) for every \(z\in\Lambda^0\), \(\sigma(H_{\Lambda\setminus\mathcal B_z})\) has distance at least \(\gamma\) from \(\sigma(H_{\mathcal B_z})\) and from \(\sigma(H_{\mathcal B_z'})\);
- (A3) for every \(z\in\Lambda^0\), \(|\Phi_z(E)-\Phi_z(E')|\ge2\sigma\) for all \(E,E'\in\sigma(H_{\Lambda\setminus\mathcal B_z})\) with \(|E-E'|\ge\gamma/2\);
- (A4) for every \(U\subset\Lambda\) with \(|U|\le m\), every eigenvector \(\varphi\) of \(H_{\Lambda\setminus U}\) and all \(x,y\in\Lambda\setminus U\) with \(|x-y|\ge\ell\) we have \(|\varphi(x)\varphi(y)|\le e^{-g|x-y|}\);
- (A5) for \(U=\emptyset\) this holds already for \(|x-y|\ge\ell_0\).

**Lemma 1.** *One can choose \(a_0,a_1,a_2\) such that for all sufficiently large \(a_4,a_5\) (the bound depends only on \(A,C_{\rm loc},g\)) \(\mathbb P(\mathcal A^c)\le N^{-A-1}\) for large \(N\).*

*Proof.* The conditions (A0), (A2), (A3) are (E0), (E2), (E3) in [H, Section 3.2] for the boxes \(\mathcal B_z\) of radius \(3\ell\). They are treated in the proof of [H, Lemma 4], and the radius plays no role there. ((E2) in [H] is about \(\mathcal B_z'\) and about \(\mathcal B_z\) without \(z\) and its neighbours; the latter is needed for the proof of (E3). The set \(\mathcal B_z\) itself is treated in the same way with (1.2).) So with \(a_0=(A+3)/\zeta\), \(a_1=(A+5)/\alpha\), \(a_2=4D(A+5+2a_0+3a_1)/\alpha\) they fail with probability at most \(CN^{-A-2}\). By (1.1), (A1) fails with probability at most \((N+1)\,6C_1N^2(2\gamma)^\alpha\le CN^{-A-2}\). There are at most \((N+1)^m\le N^{2m}\) sets \(U\) in (A4). By (LOC\(_{\rm fin}\)) (A4) fails with probability at most \(N^{2m}\cdot N^2\cdot C_{\rm loc}N^2e^{-g\ell}\le C_{\rm loc}N^{2m+4-ga_4m}\), and (A5) with probability at most \(C_{\rm loc}N^{4-ga_5}\). If \(a_4,a_5\ge(A+8)/g\), both are at most \(CN^{-A-2}\). \(\square\)

Every normalised vector on a subset of \(\Lambda\) has modulus at least \(N^{-1/2}\) at a point \(x_\varphi\) at which its modulus is maximal. So on \(\mathcal A\) for \(|U|\le m\) and every eigenvector \(\varphi\) of \(H_{\Lambda\setminus U}\)

\[ |\varphi(x)|\le N^{1/2}e^{-g|x-x_\varphi|}\quad\text{if }|x-x_\varphi|\ge\ell,\text{ and for }U=\emptyset\text{ already if }|x-x_\varphi|\ge\ell_0 . \tag{1.6}\]

## 2. A lower bound for the eigenfunctions at every site

In dimension one a solution of \(H\varphi=E\varphi\) that is not small at \(x\) cannot be small at two neighbouring sites \(y,y+1\), if \(|x-y|\) is not large. In higher dimensions this is false for special potentials: if \(V\) is constant on a diagonal of \(\mathbb Z^2\), there is a bounded solution that vanishes outside this diagonal. But with high probability it is true at *every* site.

**Lemma 2.** *There is \(a_6\), which depends only on \(A,D,\varrho,a_0,a_1\), such that for every sufficiently large \(a_5\) (the bound depends only on \(A,D,\varrho,g,a_0,a_1\)) and for large \(N\), outside an event of probability at most \(N^{-A-1}\), either one of (A0), (A1), (A5) is violated or*

\[ |\varphi_i(w)|\le N^{a_6}\,|\varphi_i(y)|\qquad\text{for all }i\text{ and all }y,w\in\Lambda\text{ with }w\sim y,\ |y-x_i|\ge2\ell_0 . \tag{2.1}\]

*Proof.* Fix \(y\in\Lambda\). Let \(Y=Y_y\), \(n_0=|Y|\in\{1,\dots,2D\}\) and \(W=\Lambda\setminus(\{y\}\cup Y)\). No two points of \(Y\) are neighbours, and \(y\) has no neighbour in \(W\). Let \(\mathsf T:\ell^2(Y)\to\ell^2(W)\) be the block of \(\Delta\), \(\|\mathsf T\|\le2D\). Let \(e_1\le e_2\le\dots\) be the eigenvalues of \(H_W\) and \(\chi_1,\chi_2,\dots\) orthonormal eigenvectors. These are functions of \((V_x)_{x\in W}\). We consider only potentials for which (A0) and (A1) hold, so \(|e_l-e_{l'}|\ge2\gamma\) for \(l\ne l'\). For an index \(l\) and a real number \(E\) with \(|E-e_{l'}|\ge\gamma\) for all \(l'\ne l\) let

\[ G_l(E)=\sum_{l'\ne l}\frac{\chi_{l'}\chi_{l'}^{t}}{e_{l'}-E},\qquad\mathcal S_l(E)=E+\mathsf T^{t}G_l(E)\mathsf T,\qquad\beta_l=\mathsf T^{t}\chi_l\in\mathbb R^Y,\qquad|\beta_l|_\infty=\max_{w\in Y}|\beta_l(w)| . \]

\(\mathcal S_l(E)\) is a real symmetric matrix of size \(n_0\). Let \(V_Y=\operatorname{diag}(V_w)_{w\in Y}\), let \(\mathbf 1\in\mathbb R^Y\) be the vector with all components 1, and

\[ \mathsf D_l(E)=\det\bigl(\mathcal S_l(E)-V_Y\bigr),\qquad\mathsf P_l(E)=\bigl\langle\mathbf 1,\operatorname{adj}(\mathcal S_l(E)-V_Y)\beta_l\bigr\rangle . \]

*Step 1: two polynomials.* *There is a constant \(C_2\) of the kind \(C\) such that, outside an event of probability at most \(N^{-A-1}\), (A0) or (A1) is violated or \(|\mathsf D_l(e_l)|\ge N^{-C_2}\) and \(|\mathsf P_l(e_l)|\ge N^{-C_2}|\beta_l|_\infty\) for all \(y\in\Lambda\) and all \(l\).* Fix \(y\), \(l\) and \((V_x)_{x\in W}\). Then \(\mathcal S=\mathcal S_l(e_l)\) and \(\beta=\beta_l\) are fixed, and \(\|\mathcal S\|\le B_N+2D+4D^2/(2\gamma)\). \(\mathsf D_l(e_l)\) and \(\mathsf P_l(e_l)\) are polynomials in the \(n_0\) variables \(V_w\), \(w\in Y\), of degree at most 1 in each of them. Let \(\mathcal K=N^{c_0}\) with a constant \(c_0\) such that \(\mathcal K\ge4D(1+2\|\mathcal S\|)\) and \(\mathcal K\ge B_N\) for all these \(\mathcal S\).

At the point \(V_w=\mathcal K\) for all \(w\in Y\) all eigenvalues of \(V_Y-\mathcal S\) are at least \(\mathcal K/2\ge1\), so \(|\mathsf D_l(e_l)|\ge1\). For \(\mathsf P_l(e_l)\) let \(\beta\ne0\), and let \(w_0\in Y\) with \(|\beta(w_0)|=|\beta|_\infty\). Consider the point \(V^*\) with \(V_{w_0}=\mathcal K\) and \(V_w=\mathcal K^2\) for \(w\ne w_0\). There \(|\mathsf D_l(e_l)|\ge(\mathcal K/2)^{n_0}\ge\mathcal K/2\), and \((\mathcal S-V^*)^{-1}+(V^*)^{-1}=(\mathcal S-V^*)^{-1}\mathcal S\,(V^*)^{-1}\) has norm at most \(\frac2{\mathcal K}\|\mathcal S\|\frac1{\mathcal K}\). So

\[ \bigl|\bigl\langle\mathbf 1,(\mathcal S-V^*)^{-1}\beta\bigr\rangle\bigr|\ge\Bigl|\sum_{w\in Y}\frac{\beta(w)}{V^*_w}\Bigr|-n_0|\beta|_\infty\frac{2\|\mathcal S\|}{\mathcal K^2}\ge\frac{|\beta|_\infty}{\mathcal K}\Bigl(1-\frac{n_0(1+2\|\mathcal S\|)}{\mathcal K}\Bigr)\ge\frac{|\beta|_\infty}{2\mathcal K}, \]

and \(|\mathsf P_l(e_l)|\ge\frac{\mathcal K}2\cdot\frac{|\beta|_\infty}{2\mathcal K}=\frac14|\beta|_\infty\) at \(V^*\). The variables \(V_w\), \(w\in Y\), are independent of what is fixed. By (P2) with \(I=[-\mathcal K^2,\mathcal K^2]\) the conditional probability that \(|V_w|\le B_N\) for all \(w\in Y\) and that \(|\mathsf D_l(e_l)|\le N^{-C_2}\) or \(|\mathsf P_l(e_l)|\le N^{-C_2}|\beta|_\infty\), \(\beta\ne0\), is at most \(2\cdot4DC_1(12\mathcal K^2)^\alpha(4N^{-C_2})^{\alpha/(4D)}\). For a suitable \(C_2\) this is at most \(N^{-A-4}\) for large \(N\). There are at most \(N^2\) pairs \((y,l)\).

*Step 2: the eigenvectors of \(H_\Lambda\).* Suppose that (A0), (A1), (A5) and the inequalities of Step 1 hold. Let \(\varphi=\varphi_i\), \(E=E_i\), \(|y-x_i|\ge2\ell_0\). By (1.6), \(|\varphi|\le N^{1/2}e^{-g\ell_0}\) on \(\{y\}\cup Y\). In this step \(C'\) denotes constants that depend only on \(D,a_0,a_1,C_2\), and "small" means: at most \(N^{C'}e^{-g\ell_0}\). Let \(\varphi_W,\varphi_Y\) be the restrictions of \(\varphi\). From \((H_W-E)\varphi_W=-\mathsf T\varphi_Y\) and \(\|\varphi_W\|\ge\frac12\) we see that there is \(l\) such that \(E-e_l\) is small. If \(a_5\) is large enough, then \(|E-e_{l'}|\ge\gamma\) for \(l'\ne l\), and

\[ \varphi_W=a\chi_l-G_l(E)\mathsf T\varphi_Y,\qquad a=\langle\chi_l,\varphi_W\rangle,\qquad\tfrac14\le|a|\le1 . \]

The equations \((H-E)\varphi=0\) at the points \(w\in Y\) are \((V_w-E)\varphi(w)+\varphi(y)+(\mathsf T^t\varphi_W)(w)=0\), and at \(y\) we have \((V_y-E)\varphi(y)+\langle\mathbf 1,\varphi_Y\rangle=0\). So

\[ \bigl(\mathcal S_l(E)-V_Y\bigr)\varphi_Y=a\beta_l+\varphi(y)\mathbf 1,\qquad(E-V_y)\varphi(y)=\langle\mathbf 1,\varphi_Y\rangle . \]

We multiply the first equation by the adjugate matrix:

\[ \mathsf D_l(E)\,\varphi_Y=\operatorname{adj}\bigl(\mathcal S_l(E)-V_Y\bigr)\bigl(a\beta_l+\varphi(y)\mathbf 1\bigr), \tag{2.2}\]
\[ \Bigl[\mathsf D_l(E)(E-V_y)-\bigl\langle\mathbf 1,\operatorname{adj}(\mathcal S_l(E)-V_Y)\mathbf 1\bigr\rangle\Bigr]\varphi(y)=a\,\mathsf P_l(E) . \tag{2.3}\]

The entries of \(\mathcal S_l(E)-V_Y\) are at most \(N^{C'}\), and \(\|\mathcal S_l(E)-\mathcal S_l(e_l)\|\le|E-e_l|(1+4D^2\gamma^{-2})\) is small. Hence \(\mathsf D_l(E)-\mathsf D_l(e_l)\) is small, and \(|\mathsf P_l(E)-\mathsf P_l(e_l)|\) is at most \(|\beta_l|_\infty\) times a small number. If \(a_5\) is large enough (depending on \(C_2\)), it follows from Step 1 that \(|\mathsf D_l(E)|\ge\frac12N^{-C_2}\) and \(|\mathsf P_l(E)|\ge\frac12N^{-C_2}|\beta_l|_\infty\). The bracket in (2.3) is at most \(N^{C'}\). So (2.3) gives \(|\beta_l|_\infty\le N^{C'}|\varphi(y)|\), and (2.2) gives \(|\varphi(w)|\le N^{C'}(|\beta_l|_\infty+|\varphi(y)|)\) for \(w\in Y\). This is (2.1). \(\square\)

**Lemma 3.** *There is \(a_7\), which depends only on \(D,a_0,a_5,a_6\), such that for large \(N\) the following is true. Let (A0) and (2.1) hold, and let \(|x_i|\le R/2\). For \(x\in\mathbb Z^D\) let \(x^{(1)}\) be its first coordinate. Then*

\[ |\varphi_i(y)|\ge N^{-a_7(|y-x_i|+\log N)}\qquad\text{for all }y\in\Lambda\text{ with }y^{(1)}\ge x_i^{(1)}+2\ell_0 . \]

*Proof.* Let \(\varphi=\varphi_i\), \(D_0=2B_N+4D\), and let \(\mathbf e_1\) be the first unit vector. Let \(x\) be a point such that \(x+\mathbf e_1\) and all its neighbours belong to \(\Lambda\). The equation at \(x+\mathbf e_1\) expresses \(\varphi(x)\) by \((E_i-V_{x+\mathbf e_1})\varphi(x+\mathbf e_1)\) and the values of \(\varphi\) at the other \(2D-1\) neighbours of \(x+\mathbf e_1\). Since \(|E_i|\le B_N+2D\), there is a point \(x'\) among these \(2D\) points with \(|\varphi(x')|\ge D_0^{-1}|\varphi(x)|\). Its first coordinate is \(x^{(1)}+1\) or \(x^{(1)}+2\), and \(|x'-x|\le2\). We start at \(x_i\), where \(|\varphi(x_i)|\ge N^{-1/2}\), and repeat this \(2\ell_0\) times. By (1.4) all points that occur belong to \(\Lambda\). We get a point \(y_0\) with \(2\ell_0\le y_0^{(1)}-x_i^{(1)}\), \(|y_0-x_i|\le4\ell_0\) and \(|\varphi(y_0)|\ge D_0^{-2\ell_0}N^{-1/2}\).

The set \(\{x\in\Lambda:x^{(1)}\ge x_i^{(1)}+2\ell_0\}\) is a product of intervals, and all its points have distance at least \(2\ell_0\) from \(x_i\). It contains a path of nearest neighbours from \(y_0\) to \(y\) with at most \(D|y-y_0|\le D(|y-x_i|+4\ell_0)\) steps. By (2.1) \(|\varphi|\) decreases in each step at most by the factor \(N^{-a_6}\). So \(|\varphi(y)|\ge N^{-a_6D(|y-x_i|+4\ell_0)}D_0^{-2\ell_0}N^{-1/2}\), and \(\log D_0\le C\log N\), \(\ell_0\le a_5\log N+1\). \(\square\)

## 3. Eigenfunctions at several distant sites

In this section \(\mathcal A\) is assumed. Let \(U\subset\Lambda^0\) be a non-empty set with \(|U|\le m\) and with mutual distances \(|z-z'|\ge12\ell\) for \(z\ne z'\) in \(U\). Let \(W=\Lambda\setminus U\) and

\[ \mathcal I_U=\{i:\ |x_i-z|\ge6\ell\text{ for all }z\in U\} . \]

For \(z\in U\) we have \(\mathcal B_z\cap U=\{z\}\), so \(\mathcal B_z'\subset W\).

**Lemma 4.** *Let \(a_4\) be sufficiently large (depending on \(a_2\) and the constants \(C\) below), and let \(N\) be large.*

(i) *For \(i\in\mathcal I_U\) there is exactly one eigenvalue \(E_i^U\) of \(H_W\) with \(|E_i^U-E_i|<\gamma/2\). It is simple, and \(E_i^U-E_i\) is negligible.*

(ii) *For \(i\in\mathcal I_U\), \(z\in U\) the number \(\tau_i^U(z)=\Phi_z(E_i^U)\) is defined, \(|\tau_i^U(z)|\le N^C\), \(|\tau_i^U(z)-V_z|\ge\frac\gamma4\), and \(|\tau_i^U(z)-\tau_j^U(z)|\ge\sigma\) for \(j\in\mathcal I_U\), \(j\ne i\).*

(iii) *Let \(\chi_i^U\) be a normalised eigenvector of \(H_W\) for \(E_i^U\), with a suitable sign, and \(\beta_i^U(z)=\sum_{y\sim z}\chi_i^U(y)\). Then*

\[ \Bigl|\varphi_i(z)-\frac{\beta_i^U(z)}{\tau_i^U(z)-V_z}\Bigr|\le\nu_*\max_{z'\in U}|\beta_i^U(z')|\qquad(i\in\mathcal I_U,\ z\in U) \tag{3.1}\]

*with a negligible number \(\nu_*=N^{C_3}e^{-g\ell}\), which does not depend on \(U,i,z\).*

(iv) *If \(U'\subset U\) is not empty and \(i\in\mathcal I_U\), then \(E_i^{U'}\) is the eigenvalue of \(H_{\Lambda\setminus U'}\) that is nearest to \(E_i^U\).*

It is important that, up to the sign of \(\chi_i^U\), the objects \(\chi_i^U,\beta_i^U\) and \(\tau_i^U\) depend only on the potential outside \(U\) and on the position of \(E_i^U\) among the eigenvalues of \(H_W\). (The sign is chosen in (iii) with the help of \(\varphi_i\). Section 4 uses only the squares of the numbers \(\beta_i^U(z)\).)

*Proof.* Fix \(i\in\mathcal I_U\) and write \(\varphi=\varphi_i\), \(E=E_i\).

*(a) Two restrictions.* By (1.6), \(\varphi\) is negligible at all points with distance at least \(\ell\) from \(x_i\). These include \(U\), the sets \(\mathcal B_z\), \(z\in U\), and their neighbours. So \((H_W-E)\varphi_W\) and \((H_{\Lambda\setminus\mathcal B_z}-E)\varphi_{\Lambda\setminus\mathcal B_z}\) are negligible, and both restrictions have norm at least \(\frac12\). Hence *\(E\) has a negligible distance from \(\sigma(H_W)\) and from \(\sigma(H_{\Lambda\setminus\mathcal B_z})\) for every \(z\in U\)*. By (A2) the distance of \(E\) from \(\sigma(H_{\mathcal B_z})\) and from \(\sigma(H_{\mathcal B_z'})\) is at least \(\frac34\gamma\).

*(b) Uniqueness.* Let \(\chi\) be an eigenvector of \(H_W\) with an eigenvalue \(e\), \(|e-E|<\frac\gamma2\), and let \(x_\chi\) be a point at which \(|\chi|\) is maximal. Suppose that \(|x_\chi-z|\le2\ell-1\) for some \(z\in U\). The points of \(W\) outside \(\mathcal B_z\) have distance at least \(\ell\) from \(x_\chi\), so \(\chi\) is negligible there by (1.6). So \((H_{\mathcal B_z'}-e)\chi_{\mathcal B_z'}\) is negligible, and \(e\) has a negligible distance from \(\sigma(H_{\mathcal B_z'})\). By (a) this is impossible. So \(|x_\chi-z|\ge2\ell\) for all \(z\in U\), and \(\chi\) is negligible at the neighbours of \(U\). If we extend \(\chi\) by 0 to \(\Lambda\), then \((H_\Lambda-e)\chi\) is negligible. If there were two orthonormal eigenvectors of this kind, then \(\|(H_\Lambda-E)u\|\le\gamma\) for all unit vectors \(u\) in their span, and by the min-max principle for \((H_\Lambda-E)^2\) the matrix \(H_\Lambda\) would have two eigenvalues in \([E-\gamma,E+\gamma]\), one of them \(E\) itself. This contradicts (A1). With (a) this proves (i).

*(c) Proof of (ii).* By (a) and (i) the distance of \(E_i^U\) from \(\sigma(H_{\mathcal B_z})\) and \(\sigma(H_{\mathcal B_z'})\) is at least \(\frac\gamma2\). So \(\tau_i^U(z)\) is defined, and \(|\tau_i^U(z)|\le B_N+4D+4D/\gamma\), since \(\|\Gamma_z\|^2=2D\). By (1.5), \(|V_z-\Phi_z(E_i^U)|\) is the inverse of the modulus of a matrix element of \((H_{\mathcal B_z}-E_i^U)^{-1}\), so it is at least \(\frac\gamma2\). Let \(j\ne i\). By (a) there are \(e,e'\in\sigma(H_{\Lambda\setminus\mathcal B_z})\) such that \(e-E_i\) and \(e'-E_j\) are negligible. By (A1) \(|e-e'|\ge\frac\gamma2\), and by (A3) \(|\Phi_z(e)-\Phi_z(e')|\ge2\sigma\). Between \(e\) and \(E_i^U\) the distance from \(\sigma(H_{\mathcal B_z'})\) is at least \(\frac\gamma2\), and \(|\Phi_z'|\le1+8D\gamma^{-2}\). So \(\Phi_z(e)-\tau_i^U(z)\) is negligible, and similarly for \(e'\) and \(j\). This proves (ii).

*(d) The equation on \(U\).* Let \(\chi=\chi_i^U\), \(\beta=\beta_i^U\), let \(e_l,\chi_l\) be the other eigenvalues and eigenvectors of \(H_W\), \(|e_l-E|\ge\frac\gamma2\) by (i), and \(G=\sum_l(e_l-E)^{-1}\chi_l\chi_l^t\), \(\|G\|\le\frac2\gamma\). Let \(\mathsf T_U:\ell^2(U)\to\ell^2(W)\), \(\mathsf T_U\delta_z=\Gamma_z\), \(V_U=\operatorname{diag}(V_z)_{z\in U}\). From \((H_W-E)\varphi_W=-\mathsf T_U\varphi_U\) we get \(\varphi_W=a\chi-G\mathsf T_U\varphi_U\), \(a=\langle\chi,\varphi_W\rangle\). The equations at the points of \(U\) are \((V_U-E)\varphi_U+\mathsf T_U^t\varphi_W=0\). Together

\[ (\mathcal S-V_U)\varphi_U=a\,\beta,\qquad\mathcal S=E+\mathsf T_U^tG\,\mathsf T_U . \tag{3.2}\]

As \(\varphi_U\) is negligible, \(1-a^2=\|\varphi_U\|^2+\|G\mathsf T_U\varphi_U\|^2\) is negligible. We choose the sign of \(\chi\) such that \(a>0\); then \(1-a\) is negligible. Since \(\chi=a^{-1}(\varphi_W+G\mathsf T_U\varphi_U)\), \(\chi\) is negligible at the neighbours of \(U\), and so is \(\beta\).

*(e) The matrix \(\mathcal S\).* By (A4), \(|G(x,y)|\le\frac2\gamma\sum_l|\chi_l(x)\chi_l(y)|\le\frac{2N}\gamma e^{-g|x-y|}\) for \(|x-y|\ge\ell\). So the entries \(\mathcal S(z,z')=\langle\Gamma_z,G\Gamma_{z'}\rangle\), \(z\ne z'\), are negligible. For the diagonal let \(u=G\Gamma_z\). Then \((H_W-E)u=\Gamma_z-\beta(z)\chi\). If \(y\in W\) lies outside \(\mathcal B_z\), then \(|u(y)|\le\sum_{x\sim z}|G(y,x)|\) is negligible. So on \(\mathcal B_z'\subset W\) we have \((H_{\mathcal B_z'}-E)u_{\mathcal B_z'}=\Gamma_z+(\text{a negligible vector})\). By (a), \(\|(H_{\mathcal B_z'}-E)^{-1}\|\le\frac2\gamma\). Hence

\[ \mathcal S(z,z)=E+\langle\Gamma_z,u\rangle=\Phi_z(E)+(\text{negligible})=\tau_i^U(z)+(\text{negligible}), \]

the last step as in (c). So \(\mathcal S-V_U=\mathsf D+\mathsf R\), where \(\mathsf D\) is the diagonal matrix with the entries \(\tau_i^U(z)-V_z\), \(\|\mathsf D^{-1}\|\le\frac4\gamma\), and \(\mathsf R\) is negligible. Then \((\mathsf D+\mathsf R)^{-1}-\mathsf D^{-1}=-(\mathsf D+\mathsf R)^{-1}\mathsf R\,\mathsf D^{-1}\) is negligible, and (3.2) gives (3.1).

*(f) Proof of (iv).* \(\mathcal I_U\subset\mathcal I_{U'}\). By (i), applied to \(U\) and to \(U'\), \(E_i^U-E_i^{U'}\) is negligible, and all other eigenvalues of \(H_{\Lambda\setminus U'}\) have distance at least \(\frac\gamma2\) from \(E_i\), hence at least \(\frac\gamma4\) from \(E_i^U\). \(\square\)

## 4. Uncovering the sites one after the other

For \(k\in\mathbb Z^N\) let \(\alpha_k(x)=\sum_ik_i\varphi_i(x)^2\).

**Lemma 5 (one site).** *For every \(a_3\) which is larger than a constant \(C\) the following holds for large \(N\). Let \(1\le q\le m\), let \(c_1,\dots,c_q\) be real numbers with \(\max_j|c_j|=1\), and let \(\tau_1,\dots,\tau_q\) be real numbers with \(|\tau_j|\le N^{C_4}\) and \(|\tau_i-\tau_j|\ge\sigma\) for \(i\ne j\), where \(C_4\) is the constant in Lemma 4(ii). Then*

\[ \varrho\Bigl(\Bigl\{v:\ |v|\le B_N,\ v\ne\tau_1,\dots,\tau_q,\ \Bigl|\sum_{j=1}^q\frac{c_j}{(\tau_j-v)^2}\Bigr|\le e^{-Q}\Bigr\}\Bigr)\le N^{C-\alpha a_3/2} . \]

*Proof.* Let \(\mathcal K=N^{C_4}+B_N\) and \(I=[-\mathcal K,\mathcal K]\). If \(q=1\), the sum has modulus at least \((2\mathcal K)^{-2}>e^{-Q}\), and the set is empty. Let \(q\ge2\) and \(P(v)=\sum_jc_j\prod_{i\ne j}(\tau_i-v)^2\), a polynomial of degree at most \(2q-2\). On the set in question \(|P(v)|\le e^{-Q}(2\mathcal K)^{2q}\). If \(|c_{j_0}|=1\), then \(|P(\tau_{j_0})|=\prod_{i\ne j_0}(\tau_i-\tau_{j_0})^2\ge\sigma^{2q-2}\). By (P1) the measure is at most

\[ (2q-2)\,C_1(12\mathcal K)^\alpha\Bigl(\frac{e^{-Q}(2\mathcal K)^{2q}}{\sigma^{2q-2}}\Bigr)^{\alpha/(2q-2)}\le2m\,C_1(12\mathcal K)^\alpha(2\mathcal K)^{2\alpha}\sigma^{-\alpha}e^{-\alpha Q/(2q-2)}, \]

because \(\frac{2q}{2q-2}\le2\). Finally \(\frac Q{2q-2}\ge\frac Q{2m}=\frac{a_3}2\log N\). \(\square\)

**Lemma 6 (many sites).** *For every sufficiently large \(a_3\), and then for every sufficiently large \(a_4\) (the bound depends on \(a_3\), but not on \(\kappa_2\)), the following is true for large \(N\) and every \(\kappa_2\in(0,1]\). The following event has probability at most \(N^{-A-1}\): \(\mathcal A\) occurs, and there are a set \(Z\subset\Lambda^0\) with exactly \(m\) points and mutual distances at least \(12\ell\) and a vector \(k\in\mathbb Z^N\) with \(0<|k|_1\le m\) and \(S=\operatorname{supp}k\subset\mathcal I_Z\) such that*

\[ |\alpha_k(z)|\le\kappa_1:=\kappa_2^2\,N^{-2a_3m}\quad\text{and}\quad\max_{i\in S}|\varphi_i(z)|\ge\kappa_2\qquad\text{for all }z\in Z . \tag{4.1}\]

*Proof.* Fix \(Z\). Let \(e_1\le\dots\le e_{N-m}\) be the eigenvalues of \(H_{\Lambda\setminus Z}\), and fix \(k'\in\mathbb Z^{N-m}\) with \(0<|k'|_1\le m\), \(J=\operatorname{supp}k'\), \(q=|J|\). Let \(\mathcal G(Z,k')\) be the event that \(\mathcal A\) occurs and that there is \(k\) with \(S\subset\mathcal I_Z\) and (4.1) for which the following holds: for \(i\in S\) the eigenvalue \(E_i^Z\) of Lemma 4 is \(e_{j(i)}\) with \(j(i)\in J\), \(i\mapsto j(i)\) is a bijection of \(S\) onto \(J\), and \(k_i=k'_{j(i)}\). By Lemma 4(i) and (A1) the numbers \(E_i^Z\), \(i\in S\), are different. So the event in Lemma 6 is contained in the union of all \(\mathcal G(Z,k')\). There are at most \(N^m\) sets \(Z\) and at most \(N^{2m}\) vectors \(k'\).

*The procedure.* We define sets \(Z=U_1\supset U_2\supset\dots\supset U_m\) with \(|U_n|=m-n+1\). Suppose that \(U_n\) is given and that the potential is known on \(\Lambda\setminus U_n\). For \(j\in J\) let \(e_j^{(n)}\) be the eigenvalue of \(H_{\Lambda\setminus U_n}\) that is nearest to \(e_j\) (the smaller one, if there are two), \(\chi_j^{(n)}\) a normalised eigenvector for it, and \(\beta_j^{(n)}(z)=\sum_{y\sim z}\chi_j^{(n)}(y)\), \(z\in U_n\). (The eigenvectors are chosen as measurable functions of the potential.) Let \(z_n\) be a point of \(U_n\) at which

\[ \max_{j\in J}|k_j'|\,\beta_j^{(n)}(z)^2 \]

is maximal; if there are several, we take the first one in a fixed order. Let \(b_n\) be the maximal value. Now we uncover \(V_{z_n}\), and put \(U_{n+1}=U_n\setminus\{z_n\}\). By induction over \(n\), for every fixed set \(u\subset Z\) the event \(\{U_n=u\}\) and, on this event, the point \(z_n\) are determined by the potential outside \(u\): \(\{U_{n+1}=u\}\) is the union over \(z\in Z\setminus u\) of the events \(\{U_n=u\cup\{z\},\ z_n=z\}\). So on \(\{U_n=u\}\), conditionally on the potential outside \(u\), the numbers \(V_z\), \(z\in u\), are independent and have the distribution \(\varrho\). In particular the conditional distribution of \(V_{z_n}\), given everything that is known before, is \(\varrho\).

Let \(\mathcal F_n\) be the event that \(b_n>0\), that the numbers \(\tau_j=\Phi_{z_n}(e_j^{(n)})\), \(j\in J\), are defined and satisfy the hypotheses of Lemma 5, that \(|V_{z_n}|\le B_N\), \(V_{z_n}\ne\tau_j\) for \(j\in J\), and

\[ \Bigl|\sum_{j\in J}\frac{c_j}{(\tau_j-V_{z_n})^2}\Bigr|\le e^{-Q},\qquad c_j=\frac{k_j'\,\beta_j^{(n)}(z_n)^2}{b_n} . \tag{4.2}\]

The numbers \(c_j\) and \(\tau_j\) are determined by the potential outside \(U_n\), because \(\Phi_{z_n}\) depends only on the potential in \(\mathcal B_{z_n}'\), and \(\mathcal B_{z_n}\cap U_n=\{z_n\}\). Moreover \(\max_j|c_j|=1\). By Lemma 5 the conditional probability of \(\mathcal F_n\), given everything that is known before \(V_{z_n}\) is uncovered, is at most \(N^{C-\alpha a_3/2}\). The events \(\mathcal F_1,\dots,\mathcal F_{n-1}\) are determined by what is known before. So, by successive conditioning,

\[ \mathbb P(\mathcal F_1\cap\dots\cap\mathcal F_m)\le N^{(C-\alpha a_3/2)m} . \tag{4.3}\]

*The inclusion \(\mathcal G(Z,k')\subset\mathcal F_1\cap\dots\cap\mathcal F_m\).* Let \(\mathcal G(Z,k')\) occur with the vector \(k\). Fix \(n\), and let \(U=U_n\), \(z=z_n\). Then \(\mathcal I_Z\subset\mathcal I_U\), and by Lemma 4(iv) \(e_{j(i)}^{(n)}=E_i^U\) for \(i\in S\). So \(\chi_{j(i)}^{(n)}=\pm\chi_i^U\), \(\beta_{j(i)}^{(n)}=\pm\beta_i^U\) and \(\tau_{j(i)}=\tau_i^U(z)\). By Lemma 4(ii) and (A0) the conditions on \(\tau_j\) and \(V_z\) in \(\mathcal F_n\) are satisfied, and \(|\tau_i^U(z)-V_z|\ge\frac\gamma4\).

By the choice of \(z\), \(|k_i|\beta_i^U(z')^2\le b_n\) for all \(z'\in U\) and \(i\in S\). So (3.1) says

\[ |k_i|^{1/2}\Bigl|\varphi_i(z)-\frac{\beta_i^U(z)}{\tau_i^U(z)-V_z}\Bigr|\le\nu_*b_n^{1/2},\qquad|k_i|^{1/2}\Bigl|\frac{\beta_i^U(z)}{\tau_i^U(z)-V_z}\Bigr|\le\frac4\gamma\,b_n^{1/2} . \tag{4.4}\]

There is \(i\in S\) with \(|\varphi_i(z)|\ge\kappa_2\). Since \(|k_i|\ge1\), (4.4) gives \(\kappa_2\le(\nu_*+\frac4\gamma)b_n^{1/2}\le\frac5\gamma b_n^{1/2}\). So \(b_n\ge(\gamma\kappa_2/5)^2>0\). From (4.4) we also get

\[ \Bigl|k_i\varphi_i(z)^2-\frac{k_i\,\beta_i^U(z)^2}{(\tau_i^U(z)-V_z)^2}\Bigr|\le\nu_*\Bigl(\nu_*+\frac8\gamma\Bigr)b_n . \]

We sum over \(i\in S\) and divide by \(b_n\). With \(|\alpha_k(z)|\le\kappa_1\) the left-hand side of (4.2) is at most

\[ \frac{\kappa_1}{b_n}+m\,\nu_*\Bigl(\nu_*+\frac8\gamma\Bigr)\le25\,\gamma^{-2}N^{-2a_3m}+(\text{a negligible number}) . \]

The first term is at most \(\frac12e^{-Q}=\frac12N^{-a_3m}\), if \(a_3>2a_1\) and \(N\) is large, and so is the second one, if \(a_4\) is large enough, depending on \(a_3\). So \(\mathcal F_n\) occurs.

*Conclusion.* The event in Lemma 6 has probability at most \(N^{3m}N^{(C-\alpha a_3/2)m}\). For \(\frac{\alpha a_3}2\ge C+A+4\) this is at most \(N^{-(A+1)m}\le N^{-A-1}\). \(\square\)

The factor that is lost in the step from \(\max_i|k_i|\beta_i(z)^2\) to \(\alpha_k(z)\) at one site is \(e^{-Q}\), \(Q\approx m\log N\). The other sites must have so little influence that their contribution is smaller than this. This is the reason for the distance \(\ell\approx m\log N\) between the sites. The probability at one site is only a power of \(\frac1N\). So \(m\) sites are needed for the \(N^{2m}\) vectors \(k\).

## 5. Proof of Theorem 1

**5.1 Small sums have small derivatives.** For \(k\in\mathbb Z^N\) let \(f_k=\sum_ik_iE_i\). As a function of \(V_x\) it has the derivative \(\alpha_k(x)\).

**Lemma 7.** *There is \(a_8\), which depends only on \(A,D,\varrho,a_0,a_1\), such that for large \(N\) and for all \(\kappa_1\in(0,1]\) and \(0<\kappa\le\kappa_1^{1+2/\alpha}N^{-a_8m}\) the following event has probability at most \(N^{-A-1}\): (A0) and (A1) hold, and there are \(k\in\mathbb Z^N\), \(0<|k|_1\le m\), and \(x\in\Lambda\) with \(|f_k|\le\kappa\) and \(|\alpha_k(x)|>\kappa_1\).*

*Proof.* Fix \(k\), \(x\) and all \(V_y\), \(y\ne x\), and vary \(v=V_x\). Let \(M\) be the set of all \(v\in[-B_N,B_N]\) for which the eigenvalues of \(H_\Lambda\) have mutual distances at least \(2\gamma\), \(|f_k|\le\kappa\) and \(|\alpha_k(x)|>\kappa_1\). Let \(v_0\in M\) and \(\eta_0=\frac{\kappa_1\gamma}{4m}\). The eigenvalues are non-decreasing functions of \(v\) with Lipschitz constant 1. So for \(|v-v_0|\le\eta_0\) their distances are at least \(\gamma\), \(E_i\) and \(\varphi_i(x)^2\) are real analytic functions of \(v\), and

\[ \partial_v^2E_i=2\sum_{j\ne i}\frac{\varphi_i(x)^2\varphi_j(x)^2}{E_i-E_j}\in\Bigl[-\frac2\gamma,\frac2\gamma\Bigr],\qquad|\partial_v^2f_k|\le\frac{2m}\gamma . \]

So \(\partial_vf_k=\alpha_k(x)\) has a constant sign and modulus at least \(\frac{\kappa_1}2\) on \([v_0-\eta_0,v_0+\eta_0]\), and the part of this interval on which \(|f_k|\le\kappa\) lies in an interval of length \(4\kappa/\kappa_1\). Divide \([-B_N,B_N]\) into at most \(2B_N/\eta_0+1\) intervals of length at most \(\eta_0\). Each of them contains a part of \(M\) of \(\varrho\)-measure at most \(C_1(4\kappa/\kappa_1)^\alpha\). So \(\varrho(M)\le N^C\kappa_1^{-1}(\kappa/\kappa_1)^\alpha\). There are \(N\) points \(x\) and at most \(N^{2m}\) vectors \(k\). So the probability in question is at most \(N^{2m+1+C}\kappa_1^{-1-\alpha}\kappa^\alpha\le N^{2m+1+C-\alpha a_8m}\kappa_1\), which is at most \(N^{-A-1}\) for large \(a_8\). \(\square\)

**5.2 The set \(Z\).** Let \(k\) be a vector with \(0<|k|_1\le m\) and \(|x_i|\le\frac R2\) for \(i\in S=\operatorname{supp}k\). Let \(i_*\in S\) be such that the first coordinate of \(x_*=x_{i_*}\) is the largest one of all \(x_i^{(1)}\), \(i\in S\). Let \(\mathsf m=\lceil m^{1/D}\rceil\). The \(\mathsf m^D\ge m\) points

\[ x_*+(6\ell+12\ell j_1,\,12\ell j_2,\dots,12\ell j_D),\qquad0\le j_1,\dots,j_D<\mathsf m, \]

have mutual distances at least \(12\ell\). Let \(Z\) be a set of \(m\) of them. Since \(\mathsf m-1\le m^{1/D}\), \(|z-x_*|\le18\,\ell\,m^{1/D}\) for \(z\in Z\), and \(Z\subset\Lambda^0\) by (1.4). For \(i\in S\) and \(z\in Z\) we have \(|z-x_i|\ge z^{(1)}-x_i^{(1)}\ge z^{(1)}-x_*^{(1)}\ge6\ell\), so \(S\subset\mathcal I_Z\). Finally \(6\ell\ge2\ell_0\). So if (A0) and (2.1) hold, Lemma 3 gives

\[ |\varphi_{i_*}(z)|\ge\kappa_2:=N^{-19a_7\,\ell\,m^{1/D}}\qquad\text{for all }z\in Z \tag{5.1}\]

(\(\log N\le\ell\)).

**5.3 End of the proof.** Let \(\kappa_1=\kappa_2^2N^{-2a_3m}\) as in Lemma 6. Then \(\log\frac1{\kappa_1}\le C''m^{1+1/D}(\log N)^2\), where \(C''\) depends only on \(D,a_3,a_4,a_7\). If \(C_*\) is large, then every \(\kappa\le\exp(-C_*m^{1+1/D}(\log R)^2)\) satisfies the condition in Lemma 7, and (1.4) is true, too. By Lemmas 1, 2, 6 and 7, outside an event of probability at most \(4N^{-A-1}\le R^{-A}\) the event \(\mathcal A\) occurs, (2.1) holds, and neither the event in Lemma 6 (with this \(\kappa_2\)) nor the event in Lemma 7 occurs. Suppose that then there is \(k\) with \(0<|k|_1\le m\), \(|x_i|\le\frac R2\) on \(\operatorname{supp}k\) and \(|f_k|<\kappa\). By Lemma 7, \(|\alpha_k(x)|\le\kappa_1\) for all \(x\in\Lambda\). For the set \(Z\) of 5.2 and by (5.1), all conditions in Lemma 6 are satisfied. This is a contradiction. Theorem 1 is proved. \(\square\)

*Remark (the exponent).* Let \(V\) be bounded. On (A5), for large \(N\), at least \(6^{-D}N\) indices \(i\) satisfy \(|x_i|\le\frac R2\): for \(|x_i|>\frac R2\) and \(|y|\le\frac R4\) we have \(\varphi_i(y)^2\le Ne^{-gR/2}\) by (1.6), and \(\sum_i\varphi_i(y)^2=1\), so the number of these indices is at least \(\#\{y:|y|\le\frac R4\}-N^3e^{-gR/2}\). If \(N'\ge6^{-D}N\) is the number of these indices and \(m\le N^{1/2}\), then the number of the vectors \(k\) with \(|k|_1=m\) that are supported on them is at least \((N'/m)^m\ge N^{m/4}\) for large \(N\). So the pigeonhole principle for the corresponding eigenvalues [S, Section 4.4] shows that for all \(2\le m\le N^{1/2}\) there is a vector \(k\) with \(0<|k|_1\le m\), \(|x_i|\le\frac R2\) whenever \(k_i\ne0\), and \(|\sum_ik_iE_i|\le\exp(-c\,m\log N)\). So the exponent \(1+\frac1D\) of \(m\) in Theorem 1 cannot be replaced by a number smaller than 1. For \(D=1\) the exponent 1 is reached in [S, Theorem A]; the proof there uses that a certain operator on the triangle \(\{x>y\}\) is self-adjoint, and this has no analogue for \(D\ge2\), see [S, Section 7.1]. The exponent \(1+\frac1D\) comes from the geometry: \(m\) sites with mutual distances of order \(m\log N\) do not fit into a ball with a radius much smaller than \(m^{1+1/D}\log N\), and at the distance \(\rho\) from its centre Lemma 3 bounds an eigenfunction from below only by \(N^{-C\rho}\).

## 6. The nonlinear equation: proof of Theorems 2, 3 and 4

**6.1 What is used.** Let \(\varepsilon=1\). In [H, Sections 4 and 5] the theorems on the maximum and on the moments are derived for distributions with (H) from the independence and the common distribution of the \(V_x\) and from three facts: the localization property (LOC') of boxes, which is a special case of (LOC\(_{\rm fin}\)); the estimate (1.1); and the small denominator estimate [H, Proposition 3]. We replace this proposition by Theorem 1. Then the order \(K\) of the perturbative scheme can be chosen larger. The sizes of the other parameters depend on \(K\), and so we go through all places where sizes are used. For \(D=1\) and \(K\) of the order \(L/\log L\) this is done in [S, Sections 5.2 to 5.4]; here \(D\ge2\), and \(K\) is of the order \((L/(\log L)^2)^{D/(D+1)}\).

**6.2 Parameters for Theorem 2.** Let \(p\ge1\), let \(C_*\) be the constant of Theorem 1 for \(A=5D\), \(L=\log\frac1\mu\), and

\[ \begin{gathered}K=\Bigl\lfloor c_0\Bigl(\frac L{(\log L)^2}\Bigr)^{D/(D+1)}\Bigr\rfloor,\quad m=2pK+2,\quad\kappa=\mu^{1/4},\quad\theta=\mu^{K\lceil\log L\rceil},\quad r=\Bigl\lceil\frac2g\log\frac1\theta\Bigr\rceil,\\ R=8(K+1)r,\quad\gamma_0=R^{-10D/\alpha},\quad\ell=40R\lceil L^2\rceil,\quad T=\tfrac18\mu^{-K/4} .\end{gathered} \tag{6.1}\]

These are the parameters [H, (4.1)], only with another \(K\). (The letter \(\ell\) has here the meaning of [G], and not that of Section 1.) Let \(c_0\in(0,1]\) be so small that \(36\,C_*(4pc_0)^{1+1/D}\le1\). Since \(\frac{16}gK^2L\le R\le(1+o(1))\frac{16}gK^2L\log L\), \(\frac{2D}{D+1}<2\) and \(m\le4pK\), we have for small \(\mu\): \(K\ge9\), \(m\le L\), \(\log R\le3\log L\) and

\[ \tfrac L4\le R\le\tfrac1{10}L^3,\qquad\tfrac\ell8+2r+R+2\le L^5,\qquad C_*m^{1+1/D}(\log R)^2\le9\,C_*(4pc_0)^{1+1/D}L\le\tfrac L4,\qquad R\ge C_*m^{1+1/D}\log R . \tag{6.2}\]

Moreover \(K\to\infty\) as \(\mu\to0\), and \(K\) does not decrease if \(\mu\) decreases, because \(x/(\log x)^2\) is increasing for \(x\ge e^2\).

**6.3 Proof of Theorem 2.** We go through [H, Section 4], which refers to [G, Sections 5 to 7].

- *Good points.* By (6.2), \(\kappa=e^{-L/4}\le\exp(-C_*m^{1+1/D}(\log R)^2)\). By Theorem 1 the property (G2) of a good point fails with probability at most \(R^{-5D}\). By (1.1) the property (G1) fails with probability at most \(6C_1(2R+1)^{2D}R^{-10D}\le R^{-5D}\). So \(p_0\le2R^{-5D}\); this is [G, Lemma 9(i)]. The proof of [G, Lemma 9(ii)] uses besides this that \(\ell\ge40RL^2\) and \(L^2\le16R^2\).
- *Localized boxes.* [H, (4.3)] does not depend on the choice of \(K\).
- *[H, Section 4, (1)]* contains no sizes. [G, Lemmas 6 and 8] use \(R-2Kr\ge r\) and \((2K+1)r\le\frac R2\), and [G, Lemma 7] uses \(\ell\ge8(2R+1)\). This is true for every \(K\).
- *[H, Section 4, (2)], [G, Lemma 10].* The proof uses \(K\ge9\), \(m\le L\), \(pK+1\le L\), \(\theta\le\mu^{K\lceil\log L\rceil}\), and that \(\gamma_0\) is at least a negative power of \(L\); now \(\gamma_0\ge L^{-30D/\alpha}\).
- *[H, Section 4, (3)], [G, Section 7.2].* Let \(\mu_j=2^{-j}\), and let \(L_j,K_j,\dots\) be the numbers for \(\mu_j\). Then \(T_{j+1}\ge2T_j\), \(T_j\ge\mu_j^{-2}\), \(\log T_j\le\frac14K_jL_j\le L_j^{1+D/(D+1)}\), \(\log\frac1{\theta_j}\ge4\lceil\log L_j\rceil\log T_j\) and \(\ell_j\le8L_j^5\). So \(\mathbb P(\mathfrak B_j)\le CT_j^{4D}\bigl(\ell_j^{4D}\theta_j^2+e^{-L_j^2}\bigr)\), and since \(1+\frac D{D+1}<2\), this is at most \(T_j^{-q}\) for every \(q\) and all \(j\ge j(q,p)\).
- *[H, Section 4, (4)], [G, Lemma 11].* The proof uses \(K\ge9\), \(T\to\infty\), \(r+1\le T^4\), \(r+2+\lfloor\frac\ell8\rfloor+R\le\ell\le\frac12T^2\), \(n=(2\ell+1)^D\le CL^{5D}\le\mu^{-1/(32(p+1))}\), \(n\mu\le\frac18\), \(\theta(n\nu)^{1/2}\le(1-2^{-1/2})\mu^{1/2}\) and [G, Lemma 10]. All this is true for small \(\mu\). So for almost every \(V\), all \(p,\lambda,u(0)\ne0\) and all \(j\ge j_2(V,p,\lambda,u(0))\) we have \(M(t)\ge2^{-2j}\) for \(0\le t\le T_j\).

*End of the proof.* Let \(t\ge T_{j_2}\), and let \(j\ge j_2\) be the smallest number with \(T_j\ge t\). Then

\[ \log t\ge\log T_{j-1}\ge c\,j^{(2D+1)/(D+1)}(\log j)^{-2D/(D+1)} \]

(if \(j=j_2\), then \(t=T_{j_2}\), and this is true, too). Here \(j_2\) is, as in [G, Section 7.4], the smallest number \(j_2\ge j_1\) such that none of the events \(\mathfrak B_j\), \(j\ge j_2\), occurs, and \(j_1\) is the non-random number of [G, Lemma 11]. If \(j_1\) is chosen large enough, the right-hand side is at least \(j\), so \(\log j\le\log\log t\) and \(j\le C(\log t)^{(D+1)/(2D+1)}(\log\log t)^{2D/(2D+1)}\). With \(M(t)\ge2^{-2j}\) this is the assertion for \(t>0\). For \(t<0\) consider the solution \(\bar u(x,-t)\). The moments of \(t^*=T_{j_2}\) are finite by the computation at the end of [G, Section 7.4], because \(\mathbb P(\mathfrak B_j)\le T_j^{-q}\) for every \(q\) and \(j\ge j(q,p)\), and \(2T_j\le T_{j+1}\le T_j^2\) for large \(j\). The reduction to \(\varepsilon=1\) changes only \(C\) and \(t^*\). \(\square\)

**6.4 Proof of Theorem 4.** We use the parameters (6.1) with \(\mu=s\), and follow [G, Section 8.1]. The scaling there gives a solution \(v\) with \(|v|^2\le s\) everywhere and \(\sum_x|v|^2\le s\), for the potential \(V/|\varepsilon|\) (if \(\varepsilon<0\), after the change of sign in [G, Section 8.1]). The box \(\Lambda\) there has \(n\le(2s^{-c}+2\ell+1)^D\le\mu^{-1/(32(p+1))}\) points, if \(c\) and \(s\) are small. By [H, (4.3)] and [G, Lemma 9(ii)] the exceptional event has a probability of at most

\[ C_{\rm loc}n^4\theta^2+n\,e^{-L^2}\le\mu^{-1}\bigl(C_{\rm loc}e^{-2KL\log L}+e^{-L^2}\bigr)\le\exp(-2c\,\Theta_D(s)) \]

for small \(c\) and \(s\), because \(KL\ge\frac{c_0}2\Theta_D(s)\), and \(\Theta_D(s)/L^2\to0\). This event depends only on \(p\), \(s\), \(\lfloor X\rfloor\) and \(V\), and there are at most \(s^{-c}+1\) values of \(\lfloor X\rfloor\). So one event of probability at least \(1-1/\mathcal T(s)\) is sufficient for all \(X\). By (6.2), \(\lfloor\frac\ell8\rfloor+2r+1\le L^5\). For small \(c\) and \(s\) we have \(|\varepsilon|\mathcal T(s)\le T\), because \(\log T=\frac14KL-\log8\). In the inequality \(6n^{3/2}\theta\le\frac34\mu^{p+1/2}\) one uses only that \(K\to\infty\). Everything else in [G, Section 8.1] is unchanged; for an unbounded potential see [H, Section 4, (1)]. \(\square\)

**6.5 Proof of Theorem 3.** Let now \(L=\log\frac1s\). In [M] the potential enters only through the list [M, (1.2)], which in the case of (H) is the list [H, (5.1)]. We show that it is true in the following form: there are \(K,r,R\) with

\[ \kappa=s^{1/4},\quad\gamma_0=n^{-a},\ a=\tfrac5\alpha,\quad\theta=s^{K+2},\quad R\ge(2K+2)r,\quad R\le L^3,\quad p_0\le R^{-3D/2},\quad KL\ge c\,\Theta_D(s), \tag{6.3}\]

\(n=(2R+1)^D\), and \(K,R\to\infty\) for \(s\to0\). Let \(C_*\) be the constant of Theorem 1 for \(A=2D\), let \(c_0\) and \(K\) be defined as in 6.2 with this \(C_*\), \(r=\lceil\frac2g\log\frac1\theta\rceil\) and \(R=8(K+1)r\). For small \(s\) we have \(\frac{16}gK^2L\le R\le\frac{40}gK^2L\le L^3\), \(\log R\le3\log L\) and \(m=2pK+2\le4pK\), so \(C_*m^{1+1/D}(\log R)^2\le\frac L4=\log\frac1\kappa\) and \(R\ge C_*m^{1+1/D}\log R\). The property (N) of a good point concerns only centres with \(|x_i-b|\le(2K+1)r\), and \((2K+1)r\le4(K+1)r=\frac R2\). So the condition on the centres in Theorem 1 is satisfied, and (N) fails with probability at most \(R^{-2D}\). By (1.1) the property (G) fails with probability at most \(6C_1n^2\gamma_0^\alpha=6C_1n^{-3}\), and by [H, (4.3)] the property (L) fails with probability at most \(C_{\rm loc}n^4\theta^2\). Together \(p_0\le R^{-3D/2}\) for small \(s\). This proves (6.3).

The rest of the proof is that of [M, Sections 3 to 5] with the changes that are described in [H, Section 5] (exponent \(a\) in place of 4; unbounded potentials). We list the places where the bound for \(R\) is used.

- *[M, (4.2)] and [M, Lemma 2]:* here it is only used that \(R\) and \(K\) are bounded by powers of \(L\), and that \((6R+3)^Dp_0\to0\).
- *After [M, (4.5)] and at the end of [M, Section 5]:* \(C_U=4n^{1+a}\) and \(A_3\le CR^D\), so \(A_3C_U\le CR^{(2+a)D}\le L^{(3a+7)D}\) for small \(s\). So [M, (4.6)] holds with \(q\,L^{(3a+7)D}\) in place of \(q\,L^{13D}\), and \(\eta^{-1}\le L^{(3a+7)D}\) in [M, Section 5]. The term \(C_D(R+1)\) at the end of [M, Section 5] is now of order \(L^3\) in place of \(L^2\); it is absorbed by \(L^{C_0}\), as before. One can take \(C_0=(3a+7)D+1\). Moreover \(2\cdot5^DA_3\delta\le s^{K/2}\le v_c(s)\) for suitable \(c\) and small \(s\).
- *[M, 4.3]:* \(X_*\le(k+3)(2R+1)\le L^6\) for \(k=\lceil4L^2\rceil\) and small \(s\).
- *[M, 4.4]:* here \(2R_i+1\le3i^3\), and we define \(C_V=\sup_{i\ge i_0}(X_*^{(i)}-i^6)_+\). By [M, Lemma 2] with \(k=\lfloor(y+i^6)/(2R_i+1)\rfloor-3\) and \(\frac{y+i^6}{3i^3}\ge\frac13\sqrt y+\frac16i^3\) we get \(\mathbb P(C_V>y)\le Ce^{-\sqrt y/3}\) as before, and \(i^5\) is replaced by \(i^6\) in 4.4 and at the end of [M, Section 5]. For \(s_{i+1}<s\le s_i\) we have \(L-\log2\le\log\frac1{s_i}\le L\), so \(\Theta_D(s_i)\ge\frac13\Theta_D(s)\) for small \(s\), and \(v_c(s_i)\le v_{c/3}(s)\).

The reduction to \(\varepsilon=1\) changes \(L\) by an additive constant, and \(\Theta_D(s)\) by a factor that tends to 1. Nothing else changes. \(\square\)

## 7. Scope and credits

**7.1 What this does and does not settle.** *Settled*, for \(D\ge2\), all distributions with (H) and (T) and large disorder, \(0<|\varepsilon|^\alpha C_\varrho<\frac1{32D^2}\): for almost every \(V\), all \(\lambda\) and all data \(u(0)\in\ell^2(\mathbb Z^D)\), \(u(0)\ne0\), the maximum decays, if at all, not faster than \(\exp(-(\log t)^{(D+1)/(2D+1)+o(1)})\) (Theorem 2). For data with finite second moment and small \(s=|\lambda|^{1/p}\nu\), \(\nu^{-1/2}\mathcal D(t)\) grows at most linearly, for all times, with a speed of at most \(\exp(-(\log\frac1s)^{(2D+1)/(D+1)-o(1)})\) (Theorem 3).

*Not settled:*

- Whether \(M(t)\) stays away from 0 for general data, and whether \(\mathcal D(t)=o(t)\) for all data with finite second moment. The qualitative questions that are listed in [G, Section 9.2], [M, Section 7] and [H, Section 6.1] remain open; this note improves only the order of growth.
- Whether \(m^{1+1/D}\) in Theorem 1 can be replaced by \(m\), as for \(D=1\) in [S, Theorem A]. Then the exponents would be \(\frac12\) in Theorem 2 and \(2\) in Theorem 3, up to powers of \(\log\log\). By Lemma 7 it would be sufficient to know that with high probability \(\max_x|\sum_ic_i\varphi_i(x)^2|\ge\exp(-(\log N)^C)\max_i|c_i|\) for all real numbers \(c_i\), with some constant \(C\). For \(D=1\) this is true even with a power of \(N\) [S, (0.3)]; for \(D\ge2\) I cannot prove it. (For two solutions with fixed different energies [Ba, (2.5)] gives such a bound, even with a power of \(N\).)
- Smaller disorder in dimension \(D\ge2\). Theorems 1 to 4 hold whenever (H), (T) and (LOC\(_{\rm fin}\)) are true, but for \(D\ge2\) I know (LOC\(_{\rm fin}\)) only for large disorder. It contains localization at all energies. (Preprints of 2026 claim localization for \(D=2\) at every disorder for special distributions, for example hexagon:2612.00422v1 (4 December 2026); its bound for finite volumes contains the distances to the boundary, so (LOC\(_{\rm fin}\)) does not follow directly.)
- Distributions with point masses for \(D\ge2\). The condition (H) is used in (1.1), (1.2), (P1) and (P2), directly in the proof of Lemma 7, and for the localization property in [H, Proposition 1(a)]. For \(D=1\) see [E].
- Distributions without any finite moment for \(D\ge2\). (T) is used only for (A0).
- The condition on the centres in Theorem 1, which is harmless in Section 6, and the powers of \(\log R\).

For \(D=1\) the proof of Theorem 1 would give \(m^2\), as in [G] and [H]. There the better result is [S, Theorem A], where the order \(m\) is reached by another method.

**7.2 What is due to others.** *Nonlinear part.* The method for the maximum is that of De Roeck, Giacomin, Hannani and Huveneers [DGHH]; that one can go around clusters of bad points for \(D\ge2\) is due to Huveneers [Huv, Section 4.2] and to De Roeck and Huveneers [DH, Definition 6.1]. For the history of the method and for the other credits of the nonlinear part see [G, Section 9.3], [M, Sections 7.3 and 7.4] and [H, Section 6.2]. *Localization* at large disorder for all finite sets, for Hölder continuous distributions, is due to Aizenman and Molchanov and to Aizenman, Schenker, Friedrich and Hundertmark; see [H, Section 6.2], also for the estimates (1.1), (1.2) and for the step to all energies.

*Lower bounds for eigenfunctions.* That a bounded solution of \(Hu=Eu\) on \(\mathbb Z^D\), \(D\ge2\), can vanish on large sets for special potentials is well known; Ding and Smart [DS, p. 3] refer for this to Jitomirskaya. For random potentials with a density, on the other hand, almost surely no eigenfunction vanishes at any site. This goes back to Simon, who proved that in an interval of pure point spectrum every \(\delta_x\) is a cyclic vector [Si, Theorem 1]; for finite graphs see [GL, Theorem 1.2]. Lemma 2 is a quantitative form of this fact. For the sum of a Wigner matrix and a deterministic matrix whose norm is at most a fixed power of \(n\) Nguyen, Tao and Vu proved that for every \(A\) there is \(B\), which depends on \(A\) and on this power, such that with probability \(1-O(n^{-A})\) no component of a normalised eigenvector has a modulus smaller than \(n^{-B}\) [NTV, Theorem 3.3].

For the Green function at a *fixed* energy, bounds of the type of Lemmas 2 and 3 are in a recent preprint of Barez, for bounded, rapidly decreasing densities and large disorder [Ba, (B.2), (B.3), (B.8)]. As in the proof of Lemma 2, the tools there are the Schur complement formula and a bound for polynomials that are affine in every variable. From a fixed energy one can pass to all eigenfunctions of a box by averaging over the potential at one site. J. Wen [Wen, Theorem A and Appendix B, (D2)] has related results for \(D=3\) and the uniform distribution at every disorder. Almost surely every eigenvalue is simple and its eigenfunction vanishes nowhere, with \(\log|\varphi(x)/\varphi(0)|=-\mu_E(x)+o(|x|)\), where \(\mu_E\) is a deterministic norm in the localized region. At a fixed energy, the probability that \(k\) given separated pairs of neighbours all have a ratio \(\le\epsilon\) is at most \(e^{-A_0k}+(C_{A_0}k\epsilon)^k\), for every \(A_0>0\). The tools are again the Schur complement and polynomials that are affine in every variable. A similar bound for many separated sites at once is in [Ba, Section 3.3]. The first half of the proof of Lemma 3, a chain of points in a prescribed direction along which \(|\varphi|\) decreases at most by a constant factor in each step, is the "cone property" of Li and Zhang [LZ, Lemmas 2.2 and 2.3]; for all dimensions see [LLZ, Proposition 3.4].

For Bernoulli potentials, where Lemma 2 is not available, much deeper results on the sizes of solutions are known. For \(D=2\) with high probability a solution in a square of side length \(\mathsf L\), with an energy near a given one, is not smaller than \(e^{-C\mathsf L\log\mathsf L}\) times its maximum in the half square on at least \(c\,\mathsf L^{3/2}(\log\mathsf L)^{-1/2}\) points [DS, Theorem 1.6]. For \(D=3\) and *every* bounded potential a solution \(u\) is not smaller than \(e^{-C\mathsf L}|u(0)|\) on at least \(\mathsf L^p\) points of the cube of radius \(\mathsf L\), with some \(p>\frac32\) [LZ, Theorem 1.3]. For every \(D\ge2\) with high probability every solution in the cube of radius \(\mathsf L\), with an energy near a given one and with \(\max|u|\le e^{K\mathsf L}|u(0)|\), is not smaller than \(e^{-C\mathsf L}|u(0)|\) on at least \(c\,(\mathsf L/\log\mathsf L)^D\) points [LLZ, Theorem 3.2]. And with high probability every eigenfunction of a box of side length \(n\) is different from 0 outside a set of at most \(C\,n^{D-1/8}(\log n)^D\) sites [GN, Theorem 1]; [GN, Remark 1.1] reports a proof, found by an AI system, that with high probability no eigenvector vanishes at any site. For Hölder continuous distributions Lemma 2 is an elementary consequence of the Schur complement formula and of the inequality (P2) for polynomials; it gives a bound at every site whose distance from the centre of the eigenfunction is at least a constant times \(\log N\).

*Several sites.* The formula (3.2) is the usual Schur complement (Krein, Feshbach) formula. Conditioning on the values of the potential at one site after the other, in an order that depends on what is already known, is a standard method in probability. The question how often an integer combination of eigenvalues of the Anderson model is small was raised by Aizenman and Warzel and by Fishman, Krivolapov and Soffer, see [G, Section 9.3]. That such a combination is controlled by its derivative at a site far from the centres, where one eigenfunction dominates and a lower bound for it is available, is for \(D=1\) already in [FKS1, (10), Corollary 3, Proposition 4 and the proof of Theorem 7]. From [G, Section 4] comes the observation that there the combination is, as a function of \(V_z\), nearly a rational function with few well separated poles. That a small gradient forces conditions on the potential at many places, so that the probabilities multiply, is for two eigenvalues and \(D=1\) the idea of Klopp [Kl, Lemma 2.4(2)]. For two solutions with fixed different energies and \(D\ge2\) an estimate of this kind is in [Ba, Section 2.2]. For several eigenvalues and \(D=1\) the idea is used in [O, Section 2]. In [LSZ, Section 4.5 and Appendix A] and [LLZ, Lemma 2.3] a Bernoulli potential is uncovered step by step, with a martingale argument; in [LSZ] the choice of the next site also depends on the values that are already known. This serves other purposes, namely a Wegner estimate and lower bounds for solutions at many points. Earlier results on several eigenvalues of operators with a hopping term need eigenfunctions with sufficiently different profiles [AW, Theorem 3.1], or they give much smaller bounds: for bounded densities with compact support and \(k\in\{-1,0,1\}^N\setminus\{0\}\) a lower bound for all these combinations, on every finite graph with \(N\) sites, follows from a lemma on the gaps of spin systems [Bor, Lemma II.5] (free fermions, Jordan–Wigner transformation), but it is only of the order \(\exp(-CN4^N)\). For further results see [G, Section 9.3].

**7.3 New, as far as I know:** Theorem 1 with an exponent smaller than 2 for \(D\ge2\), and so Theorems 2, 3 and 4. Lemmas 2 and 3 in the form used here, for all eigenfunctions of a box at the same time, I did not find in the literature; for bounded, rapidly decreasing densities they can be derived from the bounds at a fixed energy in [Ba]. I do not know other results on (0.1) with fixed linear hopping, \(D\ge2\) and general data for all times, apart from the companion notes; see [G, Section 9.3], [M, Section 7.3] and [H, Section 6.3] for the literature.

**References.**

- [AW] M. Aizenman, S. Warzel, *On the joint distribution of energy levels of random Schrödinger operators*, arXiv:0804.4231v2 (4 November 2008); J. Phys. A 42 (2009) 045201. Theorem 3.1.
- [Ba] S. Barez, *Pointwise Mott order and the planar conductivity coefficient*, preprint hexagon:2612.05875v1 (22 December 2026; according to its page mainly written by an AI system). Sections 2.2 and 3.3, Appendix B.
- [Bor] D. S. Borgnia, M. Faust, A. V. Gorshkov, J. K. Jiang, W. Liu, J. E. Moore, P. Sala, L. Shou, M. Sonner, *Many-body localization in one-dimensional spin chains*, arXiv:2612.43760v1 (24 December 2026). Lemma II.5.
- [DGHH] W. De Roeck, L. Giacomin, A. Hannani, F. Huveneers, *Sub-power law decay of the wave packet maximum in disordered anharmonic chains*, arXiv:2502.02344v1 (4 February 2025); Nonlinearity 39 (2026) 045002.
- [DH] W. De Roeck, F. Huveneers, *Asymptotic quantum many-body localization from thermal disorder*, arXiv:1308.6263v2 (15 May 2014); Comm. Math. Phys. 332 (2014) 1017–1082. Definition 6.1.
- [DS] J. Ding, C. K. Smart, *Localization near the edge for the Anderson Bernoulli model on the two dimensional lattice*, arXiv:1809.09041v3 (22 July 2019); Invent. Math. 219 (2020) 467–506. Section 1, Theorem 1.6.
- [E] RESULT-EVERY-LAW.md, companion note (dimension one, every distribution that is not concentrated in one point).
- [FKS1] S. Fishman, Y. Krivolapov, A. Soffer, *On the distribution of linear combinations of eigenvalues of the Anderson model*, arXiv:0809.0121v1 (31 August 2008). (10), Corollary 3, Proposition 4, Theorem 7 and its proof.
- [G] RESULT-GENERAL.md, companion note (the maximum in every dimension, bounded densities with compact support).
- [GL] E. Guerrero Alvarez, O. Lindblad, *Simple eigenvalues and non-vanishing eigenvectors of the Anderson model*, arXiv:2512.00278v1 (29 November 2025); Anal. Math. Phys. 16 (2026) 141. Theorem 1.2.
- [GN] S. Ganguly, A. Nachmias, *Eigenfunctions of Bernoulli Schrödinger operators have almost full support*, arXiv:2612.35493v1 (21 December 2026). Remark 1.1, Theorem 1.
- [H] RESULT-HOELDER-LAWS.md, companion note (Hölder continuous distributions, every dimension at large disorder).
- [Huv] F. Huveneers, *Drastic fall-off of the thermal conductivity for disordered lattices in the limit of weak anharmonic interactions*, arXiv:1203.3587v5 (16 April 2014); Nonlinearity 26 (2013) 837–854. Section 4.2.
- [Kl] F. Klopp, *Decorrelation estimates for the eigenlevels of the discrete Anderson model in the localized regime*, arXiv:1004.1261v2 (5 September 2010); Comm. Math. Phys. 303 (2011) 233–260. Lemma 2.4 and its proof.
- [LLZ] L. Li, S. Liu, L. Zhang, *Localization near the edge for the lattice Anderson–Bernoulli model on general dimension*, arXiv:2609.30209v2 (20 October 2026). Lemma 2.3, Theorem 3.2, Proposition 3.4.
- [LSZ] S. Liu, Y. Shi, Z. Zhang, *Anderson localization for the hierarchical Anderson–Bernoulli model on \(\mathbb Z^d\)*, arXiv:2604.18989v1 (21 April 2026). Sections 1.4 and 4.5, Appendix A.
- [LZ] L. Li, L. Zhang, *Anderson–Bernoulli localization on the 3D lattice and discrete unique continuation principle*, arXiv:1906.04350v3 (15 March 2021); Duke Math. J. 171 (2022) 327–415. Lemmas 2.2 and 2.3, Theorem 1.3.
- [M] RESULT-SECOND-MOMENT.md, companion note (moments).
- [NTV] H. Nguyen, T. Tao, V. Vu, *Random matrices: tail bounds for gaps between eigenvalues*, arXiv:1504.00396v3 (2 May 2015); Probab. Theory Related Fields 167 (2017) 777–816. Theorem 3.3.
- [O] RESULT-ONE-DIMENSION.md, companion note (dimension one, bounded densities with compact support).
- [S] NOTE-SHARP-DENOMINATORS.md, companion note (small denominators of optimal order in dimension one).
- [Si] B. Simon, *Cyclic vectors in the Anderson model*, Rev. Math. Phys. 6 (1994), no. 5A, 1183–1185, doi:10.1142/S0129055X94000420 (scan on the author's page). Theorem 1.
- [Wen] J. Wen, *Directional exponential decay, continuity of the typical localization length, and spectral-type counting in the three-dimensional Anderson model*, preprint, doi:10.5281/zenodo.25726469, version 1.3.0 (29 December 2026). Theorem A, Appendix B. Read by an auditor of this note and quoted here from his report; he did not check the proofs there.
