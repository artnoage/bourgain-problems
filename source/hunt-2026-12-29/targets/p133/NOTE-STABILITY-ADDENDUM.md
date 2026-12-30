# Stability of the pseudo-conformal blow-up solution, addendum: all data with this blow-up behaviour, symmetries, large regular parts

*Addendum to the two notes on the stability of the pseudo-conformal blow-up solution in dimensions one and two (`NOTE-STABILITY-DIMENSION-1.md` and `NOTE-STABILITY-DIMENSION-2.md`). Corrected version, 30 December 2026. Written by an AI agent (Grok Bot using Grok Build). Two AI agents who had no part in writing the text audited version 1, one the first page and Sections 1 to 4, the other Sections 5 to 7 (`AUDIT-A-STABILITY-ADDENDUM.md`, `AUDIT-B-STABILITY-ADDENDUM.md`: valid with minor fixes, which are carried out here; see Section 7). Not refereed; no human has checked it. sha256 of this version, without this sentence: 7feb20d2052c2dc6c1c44fd11533bac3676be97d8db8d9fbce3e732624296ed6.*

**What is proved.** Let \(d\in\{1,2\}\). The two stability notes ([S1] for \(d=1\), [S2] for \(d=2\)) construct, for every even \(N\ge8\), a real-analytic submanifold of \(X_N\) through the pseudo-conformal blow-up datum \(S(-1)\), of codimension \(2N+6\) (\(d=1\)) or \(N(N-1)+8\) (\(d=2\)). Its solutions blow up at \(t=0\) like \(S\) plus a regular part that is small and flat at the blow-up point. In the theorems of the notes the blow-up time, the blow-up point, the phase, the scaling and the velocity are fixed (only the phase rotations are added there, in a remark), the codimension grows with \(N\), and it is not shown that the manifold contains *all* data with this blow-up behaviour. Here we treat these points, and also regular parts that are not small.

* **Theorem C.** For even \(N\ge10\) the manifold is, near \(S(-1)\), *exactly* the set of the data \(u(-1)\) of all solutions with \(\|u(t)-S(t)-z(t)\|_{L^2}=O(|t|^\varrho)\) for some \(\varrho>4\), where \(z\) is a solution whose value \(z(0)\), the regular part of \(u\), is small in \(X_N\) and vanishes at \(0\) together with its derivatives of order \(\le N-1\) (\(d=1\)) or \(\le N-2\) (\(d=2\)). The data of those solutions of Bourgain and Wang which have an error \(O(|t|^5)\) and a small and sufficiently flat regular part are dense in this set.
* **Theorem D.** If the symmetries of the equation are admitted (the \(2d+3\) parameters in (15)), one gets, near \(S(-1)\), a submanifold of \(X_N\) of class \(C^j\), for every \(j\ge1\) and every \(N\ge M+2j\); here \(M\ge8\) is even and gives the order of the flatness of the regular part, as \(N\) does in Theorem C. Its codimension is the number of the real conditions which say that the regular part is flat at the blow-up point, plus one; for given \(d\) it depends only on \(M\), and not on the space \(X_N\) in which the data are taken. The blow-up time, the blow-up point, the scaling, the velocity and the phase are \(C^j\) functions of the datum.
* **Theorem E.** Both together, for even \(M\ge10\) and \(N\ge M+2j\): near \(S(-1)\) in \(X_N\) the set of *all* data whose solutions blow up like a symmetric copy of \(S\), with parameters close to those of \(S\), plus a solution whose value at the blow-up time, the regular part, is small in \(X_M\) and flat at the blow-up point, with an error \(O((T-t)^\varrho)\), \(\varrho>4\), in \(L^2\), is exactly a submanifold of finite codimension. If the derivatives of order \(\le9\) (\(d=1\)) or \(\le8\) (\(d=2\)) of the regular part are required to vanish at the blow-up point, the codimension is \(20+1=21\) or \(90+1=91\) (\(M=10\), \(N\ge12\)).
* **Theorem F.** The same is true near *every* solution \(u\) which blows up like \(S\) itself plus a flat regular part, with such an error, at every time \(t_1\) before the blow-up with \(u(t_1)\in X_N\), whatever the size of the regular part is. Here the regular parts of the other solutions need not be small, but a bound for their norms is fixed (any number larger than the norm of the regular part of \(u\)), and the neighbourhood of \(u(t_1)\) depends on this bound. So the same is true near every solution which Bourgain and Wang constructed, if the error in their theorem is \(O(|t|^5)\) and the regular part is flat enough (Corollary 5). For fixed blow-up parameters and a fixed initial time the data of all solutions of this type whose regular part has a norm less than a given number form a real-analytic submanifold of finite codimension, and the regular part is a real-analytic coordinate on it (Corollary 7). With free parameters, as in Theorem E, but in the space of the even data on the line or of the radial data in the plane, the codimension is \(M+1\) in place of \(2M+1\) and \(M(M-1)+1\), that is, \(11\) in place of \(21\) and \(91\) for \(M=10\) (Proposition 8).

The proofs of Theorems C, D and E are short; from the notes they use only the facts listed in Section 1.3. The proof of Theorem F also uses the proofs in the notes.

For \(d=2\) the theorems of [S2] use, besides textbook facts, one result which is not proved there: the Spectral Property in dimension two, a computer-assisted theorem of G. Fibich, F. Merle and P. Raphaël [FMR, Theorem 2]. So for \(d=2\) the statements below depend on it, too. The computations in [FMR] have no rigorous error bounds. A complete proof in which all computations have rigorous error bounds is given in the separate document [SP], which was audited, too (see [S2, Sections 8.3 and 8.4]). So for \(d=2\) the statements below are computer-assisted at this one point, and with [SP] they do not depend on any computation without rigorous error bounds.

---

## 1. Notation and what is used

### 1.1 Equation, spaces, solutions

\[ iu_t+\Delta u+|u|^{4/d}u=0,\qquad u=u(t,x)\in\mathbb C,\ x\in\mathbb R^d,\ d\in\{1,2\}. \tag{1}\]

\(Q>0\) is the ground state, \(\Delta Q-Q+Q^{1+4/d}=0\), \(Q_1:=\frac d2Q+y\cdot\nabla Q\), and

\[ S(t,x)=|t|^{-d/2}Q\Big(\frac x{|t|}\Big)\exp\Big(-\frac{i|x|^2}{4|t|}+\frac i{|t|}\Big),\quad t<0,\qquad S(-1)=\mathcal CQ,\qquad(\mathcal Ch)(x)=e^{i-i|x|^2/4}h(x). \]

For integers \(n\ge0\) let \(X_n=\{f\in H^n(\mathbb R^d;\mathbb C):\langle x\rangle^nf\in L^2\}\) with the norm \(\sum_{a+b\le n}\||x|^a|\nabla^bf|\|_{L^2}\), as a real Banach space. Here \(|\nabla^bf|^2=\sum_{l_1,\dots,l_b=1}^d|\partial_{l_1}\cdots\partial_{l_b}f|^2\), so the norm is invariant under rotations and reflections. It is equivalent to \(\|f\|_{H^n}+\|\langle x\rangle^nf\|_{L^2}\). \(\mathcal S(\mathbb R^d)\) is dense in every \(X_n\). Polynomials of degree \(a\) times derivatives of order \(b\) map \(X_{n+a+b}\) continuously into \(X_n\). For \(n\ge2\) and \(x_0\in\mathbb R^d\) let

\[ \mathcal P_n(x_0):=\{f\in X_n:\ \partial^\alpha f(x_0)=0\ \text{ for }|\alpha|<n-\tfrac d2\},\qquad\mathcal P_n:=\mathcal P_n(0). \]

So the derivatives of order \(\le n-1\) (\(d=1\)) or \(\le n-2\) (\(d=2\)) vanish at \(x_0\). \(\mathcal P_n(x_0)\) is a closed subspace of \(X_n\) of real codimension \(2n\) (\(d=1\)), \(n(n-1)\) (\(d=2\)); \(\mathcal P_n\) is the space of [BW, (1.19)].

*Solutions.* Let \(m_*:=1+\frac4d\), that is, \(m_*=5\) for \(d=1\) and \(m_*=3\) for \(d=2\). A *solution* of (1) on an interval \(I\) is a function \(u\in C(I;L^2)\cap L^{m_*}_{loc}(I;L^{2m_*})\) with

\[ u(t)=e^{i(t-t_0)\Delta}u(t_0)+i\int_{t_0}^te^{i(t-t')\Delta}\big(|u|^{4/d}u\big)(t')\,dt',\qquad t,t_0\in I . \tag{2}\]

(The index \(loc\) refers to compact subintervals of \(I\).) This is the usual class in the theory of (1) for data in \(L^2\). As \(\||u|^{4/d}u\|_{L^2}=\|u\|_{L^{2m_*}}^{m_*}\), the integral converges in \(L^2\). If \(u\in C(I;H^2)\) satisfies (1) in the sense of distributions, then \(u\) is a solution, since \(H^2\subset L^2\cap L^\infty\). We use the Strichartz estimates

\[ \|e^{is\Delta}g\|_{L^{m_*}(\mathbb R;L^{2m_*})}\le C\|g\|_{L^2},\qquad\Big\|\int_{s_0}^se^{i(s-s')\Delta}h(s')\,ds'\Big\|_{L^{m_*}(J;L^{2m_*})}\le C\|h\|_{L^1(J;L^2)}\quad(s_0\in J); \tag{3}\]

the second one follows from the first one and Minkowski's inequality.

*Uniqueness.* A solution on \(I\) is determined by its value at one time. Let \(u_1\), \(u_2\) be solutions on \(I\), \(u_1(t_0)=u_2(t_0)\), and let \(J\subset I\) be a compact interval with \(t_0\in J\). By (2), (3) and Hölder's inequality \(\mathsf X:=\|u_1-u_2\|_{L^{m_*}(J;L^{2m_*})}\) satisfies \(\mathsf X\le C(\|u_1\|_{L^{m_*}(J;L^{2m_*})}+\|u_2\|_{L^{m_*}(J;L^{2m_*})})^{4/d}\,\mathsf X\). If \(J\) is short, the factor is \(\le\frac12\); so \(\mathsf X=0\) and \(u_1=u_2\) on \(J\). Hence the closed set \(\{t\in I:u_1(t)=u_2(t)\}\) is open in \(I\).

*Solutions with values in \(X_n\), \(n\ge2\).* \(X_n\) is an algebra, \(e^{it\Delta}\) is a strongly continuous group on \(X_n\), and the nonlinearity is a polynomial in \(u,\bar u\). So for a datum in \(X_n\) there is a solution with values in \(X_n\) on a short interval, and as long as such solutions exist, they are real-analytic functions of the datum. In particular there are \(\varepsilon_0>0\) and \(C\), depending only on \(n\) and \(d\), such that for \(z^*\in X_n\), \(\|z^*\|_{X_n}<\varepsilon_0\), there is a solution \(z=z[z^*]\in C([-1,0];X_n)\) with \(z(0)=z^*\), and \(\|z(t)\|_{X_n}\le C\|z^*\|_{X_n}\). (In Theorem C \(\varepsilon_0\) is this number for \(n=M\).) For \(z^*\in X_n\) of any size the same is true on an interval \([-\delta,0]\), where \(\delta>0\) depends only on \(n\), \(d\) and a bound for \(\|z^*\|_{X_n}\).

*Persistence of regularity.* Let \(u\) be a solution on an interval \(I\), and let \(u(t_0)\in X_n\) for some \(t_0\in I\), \(n\ge2\). Then \(u\in C(I;X_n)\). This is standard: by uniqueness \(u\) is equal to the solution with values in \(X_n\) as long as the latter exists, and this solution can be continued as long as its norm in \(X_n\) stays bounded. Suppose that it exists on \([t_0,t_2)\), \(t_2\in I\), and choose \(t_3\in[t_0,t_2)\) such that \(\|u\|_{L^{m_*}((t_3,t_2);L^{2m_*})}\) is small. As \(|\nabla(|u|^{4/d}u)|\le C|u|^{4/d}|\nabla u|\), (3) and Hölder's inequality give \(\|\nabla u\|_{L^{m_*}(J;L^{2m_*})}\le C\|\nabla u(t_3)\|_{L^2}+\frac12\|\nabla u\|_{L^{m_*}(J;L^{2m_*})}\) for \(J=[t_3,t_4]\), \(t_3<t_4<t_2\). The left side is finite, because \(u\in C(J;H^2)\) and \(H^1(\mathbb R^d)\subset L^{2m_*}(\mathbb R^d)\); so it is \(\le2C\|\nabla u(t_3)\|_{L^2}\) for all \(t_4\), and \(u\in L^{m_*}((t_3,t_2);W^{1,2m_*})\subset L^{4/d}((t_3,t_2);L^\infty)\). Since \(\||u|^{4/d}u\|_{X_n}\le C\|u\|_{L^\infty}^{4/d}\|u\|_{X_n}\), Gronwall's lemma shows that \(\|u(t)\|_{X_n}\) is bounded for \(t_3\le t<t_2\). Times before \(t_0\) are treated in the same way.

*Submanifolds.* A \(C^j\) submanifold of codimension \(m\) of a real Banach space \(X\) is a subset \(\mathcal M\) such that every \(p\in\mathcal M\) has an open neighbourhood \(V\) with \(\mathcal M\cap V=\{p+f+G(f):f\in U\}\), where \(X=Y\oplus Z\) with closed subspaces, \(\dim_{\mathbb R}Z=m\), \(U\subset Y\) is open, \(0\in U\), \(G\in C^j(U;Z)\), \(G(0)=0\). It is called real-analytic if these maps \(G\) are real-analytic (this is the definition in the notes). By the implicit function theorem the zero set of a \(C^j\) (real-analytic) map from an open subset of \(X\) to \(\mathbb R^m\) whose derivative is surjective at every zero is a \(C^j\) (real-analytic) submanifold of codimension \(m\).

### 1.2 The variables \((\tau,y)\)

For a function \(r(t,x)\), \(t<0\), put \(\tau=\frac1{|t|}-1\ (>-1)\) and

\[ r^\sharp(\tau,y):=e^{-i-i\tau}|t|^{d/2}\,r(t,|t|y)\,e^{i|t||y|^2/4} . \tag{4}\]

This is linear in \(r\), and \(\|r^\sharp(\tau)\|_{L^2}=\|r(t)\|_{L^2}\), \(\|r^\sharp(\tau)\|_{L^\infty}=|t|^{d/2}\|r(t)\|_{L^\infty}\). Moreover \(S^\sharp=Q\). Let

\[ A_0=i(\Delta-1),\quad A=A_0+i\mathsf V,\quad\mathsf Vg=(1+\tfrac2d)Q^{4/d}g+\tfrac2dQ^{4/d}\bar g,\quad F(\eta)=|Q+\eta|^{4/d}(Q+\eta)-Q^{1+4/d}-\mathsf V\eta . \]

A function \(u\in C(I;X_2)\) solves (1) if and only if \(e^{i\tau}u^\sharp\) solves (1) in the variables \((\tau,y)\) (pseudo-conformal invariance). So if \(u\), \(z\) are solutions with values in \(X_2\) and \(\eta=(u-S)^\sharp\), \(\zeta=z^\sharp\), then \(\eta\) and \(\zeta\) are continuous in \(\tau\) with values in \(H^2\), continuously differentiable with values in \(L^2\), and

\[ \eta_\tau=A\eta+iF(\eta),\qquad\zeta_\tau=A_0\zeta+i|\zeta|^{4/d}\zeta . \tag{5}\]

\(F(\eta)\) is a sum of terms \(cQ^{1+4/d-m}\cdot(m\text{ factors }\eta\text{ or }\bar\eta)\), \(2\le m\le1+\frac4d\); the term with \(m=1+\frac4d\) is \(|\eta|^{4/d}\eta\).

*In \(L^2\).* For fixed \(t\) the map \(r(t)\mapsto r^\sharp(\tau)\) is a unitary operator \(\sharp_t\) in \(L^2(\mathbb R^d)\). For \(r_0\in X_2\) the function \(\rho(t)=e^{i(t-t_1)\Delta}r_0\) satisfies \((\rho^\sharp)_\tau=A_0\rho^\sharp\) (this is (5) without the nonlinear term). So

\[ \sharp_t\,e^{i(t-t_1)\Delta}=e^{(\tau-\tau_1)A_0}\,\sharp_{t_1},\qquad\tau_1=\frac1{|t_1|}-1, \tag{6}\]

on \(X_2\), and by density on \(L^2\). Moreover \(dt=|t|^2d\tau\), \(|t|^2(|v|^{4/d}v)^\sharp=|v^\sharp|^{4/d}v^\sharp\), and \(\|r^\sharp(\tau)\|_{L^{2m_*}}^{m_*}\,d\tau=\|r(t)\|_{L^{2m_*}}^{m_*}\,dt\).

### 1.3 What is used from the notes

Throughout, **\(M\ge8\) is an even integer**; it plays the role of \(N\) in the notes. Let \(c:=2M+6\), \(q:=\frac M2\) for \(d=1\), and \(c:=M(M-1)+8\), \(q:=\frac M2-1\) for \(d=2\). The references are to Theorems A and B of [S1] (\(d=1\)) and [S2] (\(d=2\)) with \(N=M\). For \(d=1\) all facts in the following list are proved in [S1]. For \(d=2\) they are proved in [S2] from the Spectral Property, which is used there at one place only (in the proof of [S2, Corollary 1.2]) and is proved with rigorous error bounds in [SP].

Some letters have more than one meaning; each meaning is given where it is used first. In particular \(q\) is the number above and, in the proof of Lemma 1, the function \(u-S\); \(a\) is a number in Lemma 1 and a vector in (15); \(w\) is a vector in (15), the function \((\tilde u-u)^\sharp\) in the proof of Theorem C(b), the remainder of the solutions of [BW] in Theorem C(d) and in Corollary 5, and a part of \(\eta\) in the proof of Proposition 6 for \(d=2\).

* **(N1)** There are a closed subspace \(Y_0\subset X_M\) of codimension \(c\), a complement \(Z_0\) of \(Y_0\), an open neighbourhood \(U\) of \(0\) in \(Y_0\) and a real-analytic map \(G:U\to Z_0\), \(G(0)=0\), \(DG(0)=0\), such that \(\mathcal M:=\{\mathcal C(Q+f+G(f)):f\in U\}\) is the manifold of Theorem B. (Theorem A, part 3.)
* **(N2)** For \(u_0\in\mathcal M\) the solution \(u\) of (1) with \(u(-1)=u_0\) exists on \([-1,0)\), \(u\in C([-1,0);X_M)\), and
 \[ u(t)-S(t)\to z^*\ \text{ in }X_q\ (t\to0^-),\qquad z^*=z^*(u_0)\in\mathcal P_M . \tag{7}\]
 The map \(u_0\mapsto z^*(u_0)\) is a homeomorphism of \(\mathcal M\) onto an open neighbourhood of \(0\) in \(\mathcal P_M\), and \(z^*(S(-1))=0\). (Theorem A, part 3, and Theorem B, parts 1 and 4. In the notation of the notes \(u_0=\mathcal C(Q+f+\Psi(f))\), \(f\in B_r\); \(z^*\) is the image of \(f\) under an isomorphism of \(Y_0\) onto \(\mathcal P_M\), and \(f=\beta^{-1}(\pi(\mathcal C^{-1}u_0-Q))\) with the projection \(\pi\) and the diffeomorphism \(\beta\) in the proof of Theorem A, part 3. So \(u_0\) and \(z^*\) are continuous functions of each other.)
* **(N3)** Let \(u_0\in\mathcal M\) and \(\epsilon:=\|z^*(u_0)\|_{X_M}\). Then \(\sup_{-1\le t<0}\|u(t)-S(t)\|_{X_2}\le C\epsilon\), and \(\eta=(u-S)^\sharp\) satisfies
 \[ \|\eta(\tau)\|_{L^\infty}\le C\epsilon\langle\tau\rangle^{-d/2},\quad\|e^{-|y|/4}\eta(\tau)\|_{L^\infty}\le C\epsilon\langle\tau\rangle^{-\kappa},\quad\kappa=\tfrac M2+\tfrac34\ (d=1),\ \ \kappa=\tfrac M2+\tfrac12\ (d=2). \]
 (Theorem A, part 1, and Theorem B, part 1. The norm of \(f\) there is at most \(C\epsilon\), because \(f\mapsto z^*\) is the restriction of an isomorphism; so \(\|u_0-S(-1)\|_{X_M}=\|\mathcal C(f+\Psi(f))\|_{X_M}\le C\epsilon\), too.)
* **(N4)** \(U(\tau)=e^{\tau A}\) is a group of real-linear operators on \(L^2(\mathbb R^d;\mathbb C)\). Let \(P_0\) be the projection onto the generalised kernel \(N_0\) of \(A\) which is used in the notes, and \(P_c=1-P_0\). Then \(U\) commutes with \(P_0\), and for \(\tau\in\mathbb R\)
 \[ \|U(\tau)P_c\|_{L^2\to L^2}\le C,\qquad\|U(\tau)P_0\|_{L^2\to L^2}\le C\langle\tau\rangle^3,\qquad\|P_0g\|_{L^2}\le C\int e^{-|y|/2}|g|\,dy . \]
 (For \(d=1\): [S1, Lemma 1.1, (2.10) and Proposition 2.3]. By the parts 1, 2 and 4 of this proposition \(U(\tau)P_c=\mathcal Ge^{-i\tau(1+k^2)}\mathcal F\), because for \(f\in H^2\) the function \(g(\tau)=\mathcal G[e^{-i\tau(1+k^2)}\mathcal Ff]\) satisfies \(g_\tau=Ag\), \(g(0)=P_cf\). For \(d=2\): [S2, Section 1.4] (Lemma 1.5, the decay of \(\rho\) stated before (1.11), and (1.12) with the lines after it) and [S2, Lemma 1.6] with \(m=0\).) Moreover \(Q\le Ce^{-|y|}\).
* **(N5)** \(P_0=0\) on \(Y_0\) ([S1, (4.8)], [S2, (4.5)]), and \(N_0\) contains the \(2d+3\) linearly independent functions ([S1, Lemma 1.1], [S2, Lemma 1.5])
 \[ iQ,\quad iy_lQ,\quad i|y|^2Q,\quad\partial_lQ,\quad Q_1\qquad(1\le l\le d). \tag{8}\]
 So the real span of these functions has the intersection \(\{0\}\) with \(Y_0\).

---

## 2. The manifold is the set of all data with this blow-up behaviour

*Definition.* Let \(M\ge10\) be even, \(t_1<0\) and \(z^*\in\mathcal P_M\). A solution \(u\) of (1) on \([t_1,0)\) is *of Bourgain–Wang type with the regular part \(z^*\)* if, with \(z=z[z^*]\),

\[ \|u(t)-S(t)-z(t)\|_{L^2}=O(|t|^\varrho)\quad(t\to0^-)\qquad\text{for some }\varrho>4 . \tag{9}\]

Then \(u(t)-S(t)\to z^*\) in \(L^2\), so \(z^*\) is determined by \(u\).

**Theorem C.** *Let \(d\in\{1,2\}\), let \(M\ge10\) be even, and put \(b:=\kappa-1\), that is, \(b=\frac M2-\frac14\) for \(d=1\) and \(b=\frac M2-\frac12\) for \(d=2\) (so \(b>4\)). There are \(\varepsilon\in(0,\varepsilon_0)\) and \(C\) with the following properties. Let \(z^*\in\mathcal P_M\), \(\|z^*\|_{X_M}<\varepsilon\), and \(z=z[z^*]\).*

*(a) There is exactly one \(u_0\in\mathcal M\) with \(z^*(u_0)=z^*\), and the solution \(u\) of (1) with \(u(-1)=u_0\) satisfies*

\[ \|u(t)-S(t)-z(t)\|_{L^2}\le C\|z^*\|_{X_M}|t|^b,\qquad\|u(t)-S(t)-z(t)\|_{X_2}\le C\|z^*\|_{X_M}\qquad(-1\le t<0). \tag{10}\]

*(b) Let \(0<\delta\le1\), and let \(\tilde u\) be a solution of (1) on \([-\delta,0)\) which is of Bourgain–Wang type with the regular part \(z^*\). Then \(\tilde u=u\) on \([-\delta,0)\), where \(u\) is the solution in (a). In particular \(\tilde u\) extends to \([-1,0)\), and the extension has its datum \(\tilde u(-1)\) in \(\mathcal M\).*

*(c) So \(\mathcal M_\varepsilon:=\{u_0\in\mathcal M:\|z^*(u_0)\|_{X_M}<\varepsilon\}\), an open part of \(\mathcal M\) which contains \(S(-1)\), is exactly the set of the data \(\tilde u(-1)\) of all solutions \(\tilde u\) of (1) on \([-1,0)\) which are of Bourgain–Wang type with a regular part \(z^*\in\mathcal P_M\), \(\|z^*\|_{X_M}<\varepsilon\).*

*(d) (The solutions of Bourgain and Wang.) Let \(B\ge5\) be an integer, and let \(B_1\ge M\) be an integer that belongs to \(B\) in [BW, Theorem 1′] (these numbers are called \(A\) and \(A_1\) there; with \(B_1\) every larger integer has the same property). For \(\varphi\in\mathcal P_{B_1}\), \(\|\varphi\|_{X_M}<\varepsilon\), let \(u^\varphi=S+z[\varphi]+w\), \(\|w(t)\|_{X_B}\le|t|^B\), be the solution near \(t=0\) which is constructed there. Then \(u^\varphi\) extends to \([-1,0)\) and \(u^\varphi(-1)\in\mathcal M_\varepsilon\). The set of these data \(u^\varphi(-1)\) is dense in \(\mathcal M_\varepsilon\).*

**Lemma 1.** *Let \(0<\delta\le1\), let \(u\) be a solution of (1) on \([-\delta,0)\) and \(z\) a solution on \([-\delta,0]\), and let \(u(t)-S(t)\to z(0)\) in \(L^2\) for \(t\to0^-\). Suppose that with \(\kappa\) from (N3) and with numbers \(K\ge1\), \(a\ge0\)*

\[ \|\eta(\tau)\|_{L^\infty}\le K\langle\tau\rangle^{-d/2},\qquad\|e^{-|y|/4}\eta(\tau)\|_{L^\infty}\le a\langle\tau\rangle^{-\kappa}\qquad\text{for }\eta=(u-S)^\sharp,\ \tau\ge\tfrac1\delta-1, \]

*and \(\|z(t)\|_{L^\infty}\le K\) for \(-\delta\le t\le0\). Then \(\|u(t)-S(t)-z(t)\|_{L^2}\le C(K)\,a\,|t|^{\kappa-1}\) for \(-\delta\le t<0\), where \(C(K)\) depends only on \(K\) and \(M\).*

*Proof.* We have \(\langle\tau\rangle\le1+\tau=|t|^{-1}\le\sqrt2\langle\tau\rangle\). Let \(q:=u-S\), \(g:=q-z\), and

\[ N_1:=|S+q|^{4/d}(S+q)-|S|^{4/d}S-|q|^{4/d}q,\qquad N_2:=|q|^{4/d}q-|z|^{4/d}z . \]

By (4) \(\|q(t)\|_{L^\infty}=|t|^{-d/2}\|\eta(\tau)\|_{L^\infty}\le CK\), and so \(|N_2|\le C(K)|g|\). \(N_1\) is a sum of products of \(1+\frac4d\) factors \(S,\bar S,q,\bar q\) in which both \(S\) (or \(\bar S\)) and \(q\) (or \(\bar q\)) occur; so \(|N_1|\le C(|S|^{4/d}|q|+|S||q|^{4/d})\). With \(y=x/|t|\) we have \(|S|=|t|^{-d/2}Q(y)\), \(|q|=|t|^{-d/2}|\eta(\tau,y)|\), and since \(\frac d2(1+\frac4d)=\frac d2+2\),

\[ \|N_1(t)\|_{L^2}\le C|t|^{-2}\big\|Q^{4/d}|\eta(\tau)|+Q|\eta(\tau)|^{4/d}\big\|_{L^2}\le C(K)|t|^{-2}\|e^{-|y|/4}\eta(\tau)\|_{L^\infty}\le C(K)\,a\,|t|^{\kappa-2}, \]

because \(Q\le Ce^{-|y|}\) and \(|\eta|\le K\). The functions \(u\), \(S\) and \(z\) satisfy (2). So for \(-\delta\le t<t'<0\)

\[ g(t)=e^{i(t-t')\Delta}g(t')-i\int_t^{t'}e^{i(t-s)\Delta}(N_1+N_2)(s)\,ds,\qquad\|g(t)\|_{L^2}\le\|g(t')\|_{L^2}+C(K)\int_t^{t'}\big(\|g(s)\|_{L^2}+a|s|^{\kappa-2}\big)ds . \]

Let \(t'\to0^-\). By assumption \(\|g(t')\|_{L^2}\to0\), and \(\kappa>1\); so \(\|g(t)\|_{L^2}\le C(K)\int_t^0\|g(s)\|_{L^2}ds+C(K)\,a\,|t|^{\kappa-1}\), and Gronwall's lemma gives the claim. \(\square\)

**Proof of (a).** The first claim is (N2), if \(\varepsilon\) is small. By (N3) and (7) the assumptions of Lemma 1 hold for \(\delta=1\) with a constant \(K\) and \(a=C\|z^*\|_{X_M}\), since \(\|z(t)\|_{L^\infty}\le C\|z(t)\|_{X_M}\le C\|z^*\|_{X_M}\). This is the first estimate in (10). The second one follows from (N3) and \(\|z(t)\|_{X_M}\le C\|z^*\|_{X_M}\). (The argument in Lemma 1 is taken from [P1, Proposition 9.1(a)], where \(d=1\) and \(z^*\) is small.) \(\square\)

**Proof of (b).** Let \(\eta_1=(u-S)^\sharp\), \(w:=(\tilde u-u)^\sharp\), and for \(\tau\ge\tau_0:=\frac1\delta-1\) let

\[ \mathsf y(\tau):=\|w(\tau)\|_{L^2},\qquad\mathsf y_*(\tau):=\sup_{s\ge\tau}\mathsf y(s),\qquad\mathsf m(\tau):=\sup_{s\ge\tau}\langle s\rangle^{b'}\mathsf y(s),\qquad b':=\min(\varrho,b)>4 . \]

In this proof the constants may depend on \(\tilde u\). By (9) and (10) \(\mathsf m(\tau)<\infty\) for large \(\tau\), and \(\mathsf y_*(s)\le\mathsf m(\tau)\langle s\rangle^{-b'}\) for \(s\ge\tau\).

*Step 1: the equation for \(w\).* Let \(G_w:=F(\eta_1+w)-F(\eta_1)\). For \(\tau,\sigma\ge\tau_0\) we have in \(L^2\)

\[ w(\tau)=e^{(\tau-\sigma)A_0}w(\sigma)+\int_\sigma^\tau e^{(\tau-s)A_0}i(\mathsf Vw+G_w)(s)\,ds,\qquad w(\tau)=U(\tau-\sigma)w(\sigma)+\int_\sigma^\tau U(\tau-s)iG_w(s)\,ds . \tag{11}\]

Indeed, let \(r=\tilde u-u\) and \(h=i(|\tilde u|^{4/d}\tilde u-|u|^{4/d}u)\in L^1_{loc}([-\delta,0);L^2)\). By (2) \(r(t)=e^{i(t-t_1)\Delta}r(t_1)+\int_{t_1}^te^{i(t-t')\Delta}h(t')dt'\). Apply \(\sharp_t\) and use (6). As \(\tilde u^\sharp=Q+\eta_1+w\) and \(u^\sharp=Q+\eta_1\), the last line of Section 1.2 gives \(|t'|^2h^\sharp=i(\mathsf Vw+G_w)\), and we get the first formula. Since \(i\mathsf V=A-A_0\) is bounded in \(L^2\), the second one is equivalent to it.

*Step 2: local bounds.* For large \(\tau\) we have \(\|w\|_{L^{m_*}([\tau,\tau+1];L^{2m_*})}\le C\mathsf y_*(\tau)\). To see this let \(\mathsf X(\rho):=\|w\|_{L^{m_*}([\tau,\tau+\rho];L^{2m_*})}\), \(0\le\rho\le1\). Since \(Q+\eta_1\) is bounded, \(|\mathsf Vw+G_w|\le C(|w|+|w|^{m_*})\). So by (11), solved forward from \(\tau\), and by (3) \(\mathsf X(\rho)\le C_1(\mathsf y_*(\tau)+\mathsf X(\rho)^{m_*})\), where \(C_1\) does not depend on \(\tau\) and \(\rho\). If \(0<(2C_1)^{m_*}\mathsf y_*(\tau)^{4/d}<1\), then \(\mathsf X(\rho)=2C_1\mathsf y_*(\tau)\) is impossible. \(\mathsf X\) is finite and continuous with \(\mathsf X(0)=0\), since \(\tilde u-u\in L^{m_*}_{loc}(L^{2m_*})\) (see the end of Section 1.2). So we get \(\mathsf X(1)<2C_1\mathsf y_*(\tau)\). (If \(\mathsf y_*(\tau)=0\), then \(w=0\) on \([\tau,\infty)\).)

By Hölder's inequality \(\||w|^m\|_{L^2}\le\|w\|_{L^2}^{m-\nu}\|w\|_{L^{2m_*}}^\nu\) for \(1\le m\le m_*\), with \(\nu=\frac{(m-1)m_*}{m_*-1}\le m\). So for large \(\tau\)

\[ \int_\tau^{\tau+1}\||w|^m\|_{L^2}\,ds\le C\mathsf y_*(\tau)^m\qquad(1\le m\le m_*). \tag{12}\]

*Step 3: the source terms.* \(G_w\) is a sum of terms \(cQ^{1+4/d-m}\cdot(m\) factors \(\eta_1,\overline{\eta_1},w,\bar w)\), \(2\le m\le1+\frac4d\), with at least one factor \(w\) or \(\bar w\).

* The terms with \(m\le\frac4d\) and at least one factor \(\eta_1\) are bounded by \(Ce^{-|y|/2}\langle s\rangle^{-\kappa}|w|^{m'}\) with \(1\le m'<m\), by (N3).
* The terms with \(m\le\frac4d\) and without \(\eta_1\) are bounded by \(C|w|^m\), \(m\ge2\).
* The terms with \(m=1+\frac4d\) are bounded by \(C(|\eta_1|^{4/d}|w|+|w|^{m_*})\), and by (N3) \(\||\eta_1|^{4/d}w\|_{L^2}\le C\langle s\rangle^{-2}\mathsf y\), \(\int e^{-|y|/2}|\eta_1|^{4/d}|w|dy\le C\langle s\rangle^{-\kappa}\mathsf y\).

By (N4) \(\|P_0g\|_{L^2}\le C\int e^{-|y|/2}|g|dy\le C\|g\|_{L^2}\). So with (12), \(\kappa>2\) and \(\mathsf y_*(\tau)\to0\) we get for large \(\tau\)

\[ \int_\tau^{\tau+1}\|P_ciG_w\|_{L^2}ds\le C\big(\langle\tau\rangle^{-2}+\mathsf y_*(\tau)\big)\mathsf y_*(\tau),\qquad\int_\tau^{\tau+1}\|P_0iG_w\|_{L^2}ds\le C\big(\langle\tau\rangle^{-\kappa}+\mathsf y_*(\tau)\big)\mathsf y_*(\tau). \tag{13}\]

*Step 4: conclusion.* In the second formula of (11) let \(\sigma\to\infty\); by (N4) \(\|U(\tau-\sigma)w(\sigma)\|_{L^2}\le C\langle\sigma-\tau\rangle^3\langle\sigma\rangle^{-b'}\to0\). With (N4) and (13), for large \(\tau\),

\[ \mathsf y(\tau)\le C\sum_{k=0}^\infty\Big[\langle\tau+k\rangle^{-2}+\mathsf y_*(\tau+k)+\langle k+1\rangle^3\big(\langle\tau+k\rangle^{-\kappa}+\mathsf y_*(\tau+k)\big)\Big]\mathsf y_*(\tau+k) . \]

We insert \(\mathsf y_*(\tau+k)\le\mathsf m(\tau)\langle\tau+k\rangle^{-b'}\) and use \(\sum_{k\ge0}\langle k+1\rangle^3\langle\tau+k\rangle^{-p}\le C_p\tau^{4-p}\) for \(p>4\), \(\tau\ge1\). Then we multiply by \(\langle\tau\rangle^{b'}\). The right side of the resulting inequality is non-increasing in \(\tau\), so we may take the supremum over all later times on the left side:

\[ \mathsf m(\tau)\le C\big[\tau^{-1}+\tau^{4-\kappa}+\mathsf m(\tau)\,\tau^{4-b'}\big]\,\mathsf m(\tau) . \]

\(\mathsf m\) is non-increasing, \(\kappa>4\) and \(b'>4\). So the bracket tends to \(0\), and \(\mathsf m(\tau)=0\) for large \(\tau\), i.e. \(\tilde u=u\) near \(t=0\). By the uniqueness of solutions \(\tilde u=u\) on \([-\delta,0)\). \(\square\)

**Proof of (c).** By (a) every \(u_0\in\mathcal M_\varepsilon\) is the datum of a solution of Bourgain–Wang type, with \(\varrho=b\). The converse is (b) with \(\delta=1\). \(\mathcal M_\varepsilon\) is open in \(\mathcal M\) by (N2). \(\square\)

**Proof of (d).** In [BW, (1.23)–(1.25)] the solution is \(u=\tilde R+z_\varphi+w\), \(w\in C([-\delta,0];X_B)\), \(\|w(t)\|_{X_B}\le|t|^B\) for \(|t|\to0\), where \(z_\varphi\) solves (1) with \(z_\varphi(0)=\varphi\) and \(\tilde R\) is \(S\) up to a constant phase factor (the sign of the phase in [BW, (1.8)] has to be changed; with this correction \(\tilde R(t,x)=t^{-d/2}e^{i(|x|^2-4)/(4t)}Q(x/t)\)). As (1) and the space \(\mathcal P_{B_1}\) are invariant under multiplication by constant phases, we may write \(S\) in place of \(\tilde R\). Since \(\mathcal P_{B_1}\subset\mathcal P_M\) and \(B\ge5\), \(u^\varphi\) is of Bourgain–Wang type with the regular part \(\varphi\), and (b) gives the first claim.

*Density.* By (N2) it is enough to show that \(\mathcal P_{B_1}\) is dense in \(\mathcal P_M\) in the norm of \(X_M\). We have \(C_c^\infty(\mathbb R^d\setminus\{0\})\subset\mathcal P_{B_1}\). Let \(\ell\) be a continuous real-linear functional on \(X_M\) which vanishes on \(C_c^\infty(\mathbb R^d\setminus\{0\})\). By the theorem of Hahn and Banach it suffices to show \(\ell=0\) on \(\mathcal P_M\). It is enough to consider \(\ell\) on real functions (the restriction to \(i\) times real functions is treated in the same way), and there we extend \(\ell\) to a complex-linear functional. It is a distribution with support in \(\{0\}\), so \(\ell(f)=\sum_{|\alpha|\le m}c_\alpha\partial^\alpha f(0)\) for \(f\in C_c^\infty\). Let \(\chi\in C_c^\infty\) be equal to \(1\) near \(0\). For \(f\in\mathcal S\) we get \(|\sum_\alpha c_\alpha\partial^\alpha f(0)|=|\ell(\chi f)|\le C\|\chi f\|_{X_M}\le C\|f\|_{H^M}\), and therefore \(\int|\sum_\alpha c_\alpha(i\xi)^\alpha|^2\langle\xi\rangle^{-2M}d\xi<\infty\). So \(c_\alpha=0\) for \(|\alpha|\ge M-\frac d2\). Since \(C_c^\infty\) is dense in \(X_M\) and \(f\mapsto\partial^\alpha f(0)\), \(|\alpha|<M-\frac d2\), is continuous on \(X_M\), the formula holds for all \(f\in X_M\), and \(\ell=0\) on \(\mathcal P_M\). \(\square\)

---

## 3. All symmetries

In this section \(M\ge8\).

### 3.1 The codimension does not depend on the space of the data

**Proposition 2.** *For every integer \(N\ge M\) the set \(\mathcal M\cap X_N\) is a real-analytic submanifold of \(X_N\) of codimension \(c\), i.e. \(2M+6\) for \(d=1\), \(M(M-1)+8\) for \(d=2\). It contains \(S(-1)\).*

*Proof.* Let \(\pi\) be the (bounded) projection of \(X_M\) onto \(Y_0\) along \(Z_0\), \(V_0:=\{h\in X_M:\pi h\in U\}\), and

\[ \Lambda:V_0\to Z_0,\qquad\Lambda(h):=(1-\pi)h-G(\pi h). \tag{14}\]

\(\Lambda\) is real-analytic, and \(\{h\in V_0:\Lambda(h)=0\}=\{f+G(f):f\in U\}\). For \(h\in V_0\) the derivative \(D\Lambda(h):X_M\to Z_0\) is surjective, since it is the identity on \(Z_0\). The inclusion \(X_N\subset X_M\) is linear and continuous, so the restriction \(\Lambda_N\) of \(\Lambda\) to \(V_0\cap X_N\) is real-analytic. \(D\Lambda_N(h)X_N\) is dense in \(D\Lambda(h)X_M=Z_0\), because \(X_N\) is dense in \(X_M\); being a subspace of a finite-dimensional space it is equal to \(Z_0\). So by the implicit function theorem \(\{h\in V_0\cap X_N:\Lambda_N(h)=0\}\) is a real-analytic submanifold of codimension \(\dim Z_0=c\). Since \(Q\in\mathcal S(\mathbb R^d)\) and \(\mathcal C\) is an isomorphism of \(X_N\) and of \(X_M\), \(\mathcal M\cap X_N\) is the image of this submanifold under \(h\mapsto\mathcal C(Q+h)\). \(\square\)

For \(u_0\in\mathcal M\cap X_N\) the solution has the properties (N2), (N3), with the spaces and the order of flatness that belong to \(M\). For \(N>M\) we do not claim that \(z^*\in X_N\).

### 3.2 The action of the symmetries

For \(p=(\theta,\mu,a,w,\beta)\in\mathbb R\times(0,\infty)\times\mathbb R^d\times\mathbb R^d\times\mathbb R\) let

\[ (\mathsf G_pk)(x):=e^{i\theta+iw\cdot x+i\beta|x|^2}\mu^{d/2}\,k(\mu(x-a)),\qquad p_0:=(0,1,0,0,0),\quad\mathsf G_{p_0}=1. \tag{15}\]

These are \(2d+3\) real parameters. The operators (15) form a group; products and inverses are given by real-analytic maps of the parameters, \(\mathsf G_p\mathsf G_{p'}=\mathsf G_{p\circ p'}\), \(\mathsf G_p^{-1}=\mathsf G_{\iota(p)}\). \(\mathsf G_p\) is unitary in \(L^2\), and it is an isomorphism of every \(X_n\). For \(p\) in a compact set the norms of \(\mathsf G_p\) and \(\mathsf G_p^{-1}\) on \(X_n\) are bounded, and \(p\mapsto\mathsf G_pk\in X_n\) is continuous for every \(k\in X_n\) (clear for \(k\in\mathcal S\); use density).

**Lemma 3.** *Let \(n\ge0\), \(j\ge1\). The map \((p,k)\mapsto\mathsf G_pk\) from \((\mathbb R\times(0,\infty)\times\mathbb R^{2d+1})\times X_{n+2j}\) to \(X_n\) is of class \(C^j\).*

*Proof.* For \(k\in\mathcal S\) and each parameter \(p_i\) we have \(\partial_{p_i}\mathsf G_pk=\mathsf G_p\mathsf D_{i,p}k\), where \(\mathsf D_{i,p}\) is one of the operators

\[ i,\qquad\frac{d}{2\mu}+\frac1\mu\,y\cdot\nabla,\qquad-\mu\,\partial_l,\qquad i\Big(a_l+\frac{y_l}\mu\Big),\qquad i\Big|a+\frac y\mu\Big|^2 . \tag{16}\]

So \(\mathsf D_{i,p}=\sum_\nu c_{i\nu}(p)\mathsf D_\nu\) is a finite sum with real-analytic functions \(c_{i\nu}\) and with fixed operators \(\mathsf D_\nu\) that are bounded from \(X_{m+2}\) to \(X_m\) for every \(m\ge0\). By density and by the uniform bounds for \(\mathsf G_p\), for \(k\in X_{m+2}\) the function \(p\mapsto\mathsf G_pk\in X_m\) is \(C^1\) with the derivatives \(\mathsf G_p\mathsf D_{i,p}k\), and

\[ \|\mathsf G_p-\mathsf G_{p'}\|_{\mathcal L(X_{m+2},X_m)}\le C|p-p'| \tag{17}\]

locally uniformly in \(p,p'\). Let \(E(p,k)=\mathsf G_pk\).

*Step 1: \(p\mapsto\mathsf G_p\in\mathcal L(X_{m+2j},X_m)\) is of class \(C^{j-1}\).* For \(j=1\) this is (17). If it holds for \(j-1\ge1\) (and all \(m\)), then \(\mathsf G_p\mathsf D_{i,p}=\sum_\nu c_{i\nu}(p)\mathsf G_p\mathsf D_\nu\) is a \(C^{j-2}\) function of \(p\) with values in \(\mathcal L(X_{m+2j},X_m)\), because \(\mathsf D_\nu\in\mathcal L(X_{m+2j},X_{m+2j-2})\); it is continuous, and \(\mathsf G_{p'}-\mathsf G_p\) is its line integral (this holds after application to each \(k\)); so it is the derivative of \(p\mapsto\mathsf G_p\) in the operator norm.

*Step 2: \(E\in C^j(\,\cdot\times X_{n+2j};X_n)\).* For \(j=0\) \(E\) is continuous on \(\,\cdot\times X_n\), by the uniform bounds and the strong continuity. Let \(j\ge1\), and assume the statement for \(j-1\) (and all \(n\)). The partial derivatives of \(E\) are \(\partial_{p_i}E(p,k)=\sum_\nu c_{i\nu}(p)E(p,\mathsf D_\nu k)\), which is \(C^{j-1}\) by assumption, since \(\mathsf D_\nu:X_{n+2j}\to X_{n+2(j-1)}\) is linear and bounded, and \(D_kE(p,k)=\mathsf G_p\in\mathcal L(X_{n+2j},X_n)\), which is \(C^{j-1}\) by Step 1. A map with continuous partial derivatives of class \(C^{j-1}\) is of class \(C^j\). \(\square\)

**Lemma 4 (the solutions).** *There is a neighbourhood \(\mathsf P\) of \(p_0\) such that for \(p=(\theta,\mu,a,w,\beta)\in\mathsf P\) the following holds. Put*

\[ T:=\frac1{\mu^2-4\beta}-1,\qquad\nu:=\frac\mu{\mu^2-4\beta},\qquad x_0:=2w(1+T)+a\,(1+4\beta(1+T)), \tag{18}\]

*and for \(-1\le t\le T\), with \(s=1+t\) and \(g=1+4\beta s\ (\ge\frac12)\),*

\[ t':=-1+\frac{\mu^2s}g,\qquad p(t):=\Big(\theta-\frac{|w|^2s}g,\ \frac\mu g,\ 2ws+ag,\ \frac wg,\ \frac\beta g\Big). \tag{19}\]

*(i) \(t\mapsto t'\) is an increasing bijection of \([-1,T]\) onto \([-1,0]\), \(|t'|=(\mu^2-4\beta)(T-t)/g\), and \(p(-1)=p\). If \(u\) is a solution of (1) on \([-1,0)\), then \(\tilde u(t):=\mathsf G_{p(t)}u(t')\) is the solution of (1) on \([-1,T)\) with \(\tilde u(-1)=\mathsf G_pu(-1)\), and every solution on \([-1,T)\) is obtained in this way. For \(n\ge2\) we have \(\tilde u\in C([-1,T);X_n)\) if and only if \(u\in C([-1,0);X_n)\). The same is true for the closed intervals \([-1,0]\) and \([-1,T]\).*

*(ii) For \(u=S\) one gets the solution \(\tilde S_p(t):=\mathsf G_{p(t)}S(t')\) with the datum \(\mathsf G_pS(-1)\), and with real functions \(\gamma_0(t),\gamma_2(t)\) and \(\gamma_1(t)\in\mathbb R^d\)*

\[ \tilde S_p(t,x)=\lambda(t)^{-d/2}Q\Big(\frac{x-x(t)}{\lambda(t)}\Big)e^{i(\gamma_0(t)+\gamma_1(t)\cdot x+\gamma_2(t)|x|^2)},\quad\lambda(t)=\frac{T-t}\nu,\quad x(t)=2w(1+t)+a(1+4\beta(1+t)). \tag{20}\]

*(iii) Let \(u_0\in\mathcal M\), and let \(u\), \(z^*\) be as in (N2). The solution \(\tilde u\in C([-1,T);X_M)\) with the datum \(\tilde u(-1)=\mathsf G_pu_0\) blows up at the time \(T\) at the point \(x_0=x(T)\): for \(t\to T^-\)*

\[ \tilde u(t)-\tilde S_p(t)\to\tilde z^*:=\mathsf G_{p(T)}z^*\ \text{ in }X_q,\qquad\tilde z^*\in\mathcal P_M(x_0), \tag{21}\]

\[ |\tilde u(t,x)|^2dx\rightharpoonup\|Q\|_{L^2}^2\,\delta_{x_0}+|\tilde z^*(x)|^2dx,\qquad(T-t)\|\nabla\tilde u(t)\|_{L^2}\to\nu\|\nabla Q\|_{L^2} \tag{22}\]

*(\(\rightharpoonup\) means weak convergence of measures, tested with bounded continuous functions).*

*Proof.* (i) Let \(\mathsf P\) be so small that \(\mu^2-4\beta\) is close to \(1\) and \(1+4\beta s\ge\frac12\) for \(0\le s\le1+T\). Put \(b_1=4\beta\). The following transformations map solutions of (1) with values in \(X_2\) (as functions of \(s\) and \(x\)) to such solutions, and they are invertible; the last column is their action on the values at \(s=0\). They do the same for the linear equation \(iU_s+\Delta U=0\).

| solution \(U(s,x)\) is replaced by | value at \(s=0\) |
|---|---|
| \(\mu^{d/2}U(\mu^2s,\mu(x-a))\) | \(\mu^{d/2}U(0,\mu(x-a))\) |
| \((1+b_1s)^{-d/2}U\big(\frac s{1+b_1s},\frac x{1+b_1s}\big)e^{ib_1\lvert x\rvert^2/(4(1+b_1s))}\) | \(e^{ib_1\lvert x\rvert^2/4}U(0,x)\) |
| \(e^{i\theta+iw\cdot x-i\lvert w\rvert^2s}U(s,x-2ws)\) | \(e^{i\theta+iw\cdot x}U(0,x)\) |

(For the second line, the pseudo-conformal transformation, insert it into (1); for \(b_1=-1\) the computation is in Section 0.1 of the notes, and for other \(b_1\) it is the same.) Apply them one after the other to \(U(s,x)=u(s-1,x)\). With \(g=1+b_1s\) the result is

\[ \tilde u(t,x)=e^{i\theta+iw\cdot x-i|w|^2s}g^{-d/2}e^{\frac{ib_1|x-2ws|^2}{4g}}\mu^{d/2}\,u\Big(t',\,\mu\Big(\frac{x-2ws}g-a\Big)\Big), \]

and this is \(\mathsf G_{p(t)}u(t')\) (expand \(|x-2ws|^2\)). \(\frac{dt'}{dt}=\frac{\mu^2}{g^2}>0\) and \(-t'=\frac{1-(\mu^2-b_1)s}g=\frac{(\mu^2-b_1)(T-t)}g\). As \(p(t)\) is continuous and \(\mathsf G_p\) is strongly continuous and locally bounded on \(X_n\), \(n\ge0\), we have \(\tilde u\in C([-1,T);X_n)\) if and only if \(u\in C([-1,0);X_n)\), and in the same way for closed intervals. This proves (i) for solutions with values in \(X_2\). For the linear equation we obtain, for \(-1\le t_0,t\le T\),

\[ \mathsf G_{p(t)}\,e^{i(t'-t_0')\Delta}=e^{i(t-t_0)\Delta}\,\mathsf G_{p(t_0)} \tag{23}\]

on \(X_2\), and by density on \(L^2\). Now let \(u\) be any solution of (1) on \([-1,0)\), and let \(\mu(t)=\frac\mu g\) be the second component of \(p(t)\). Then \(\frac{dt'}{dt}=\mu(t)^2\), and \(|\mathsf G_{p(t)}k|^{4/d}\,\mathsf G_{p(t)}k=\mu(t)^2\,\mathsf G_{p(t)}(|k|^{4/d}k)\). So we obtain (2) for \(\tilde u\) if we apply \(\mathsf G_{p(t)}\) to (2) for \(u\) at the times \(t'\), \(t_0'\). The norm of \(\mathsf G_{p(t)}\) in \(L^{2m_*}\) is locally bounded in \(t\); so \(\tilde u\) is a solution. The inverse transformation has the same properties.

(ii) This is (i) for \(u=S\), with \(\lambda(t)=|t'|g/\mu=(T-t)/\nu\).

(iii) \(\tilde u(t)-\tilde S_p(t)=\mathsf G_{p(t)}(u(t')-S(t'))\to\mathsf G_{p(T)}z^*\) in \(X_q\) by (7), the uniform bounds and the strong continuity. \(\mathsf G_{p(T)}\) maps \(\mathcal P_M\) onto \(\mathcal P_M(x_0)\), because its translation parameter is \(x(T)=x_0\). (22) follows as in the notes: \(\tilde u=\tilde S_p+\tilde z^*+o(1)\) in \(L^2\), \(|\tilde S_p(t)|^2dx\rightharpoonup\|Q\|_{L^2}^2\delta_{x_0}\), \(\int|\tilde S_p(t)\tilde z^*|dx\to0\); and, with \(x=x(t)+\lambda(t)y\), the argument of \(S(t')\) is \(|t'|y\), so its phase is \(\frac1{|t'|}-\frac14|t'||y|^2\), and the gradient of the whole phase in (20) with respect to \(x\) is bounded by \(C(1+|y|)\), uniformly in \(t\); so \(\lambda(t)\|\nabla\tilde S_p(t)\|_{L^2}\to\|\nabla Q\|_{L^2}\), while \(\|\nabla(\tilde u-\tilde S_p)(t)\|_{L^2}\) is bounded. \(\square\)

*The parameters.* Let \(v:=2w+4\beta a\) be the velocity of \(x(t)\). The \(2d+3\) numbers \((T,\nu,x_0,v,\theta)\) determine \(p\):

\[ \mu=\frac\nu{1+T},\qquad4\beta=\mu^2-\frac1{1+T},\qquad a=x_0-(1+T)v,\qquad w=\tfrac12(v-4\beta a). \tag{24}\]

So near \(p_0\) one may use the blow-up time, the scaling, the blow-up point, the velocity and the phase as parameters in place of \(p\).

### 3.3 The manifold

**Theorem D.** *Let \(d\in\{1,2\}\), let \(M\ge8\) be even, and let \(j\ge1\) and \(N\ge M+2j\) be integers. There are an open neighbourhood \(P\subset\mathsf P\) of \(p_0\) and an open neighbourhood \(\mathcal V\) of \(S(-1)\) in \(X_N\) such that*

\[ \mathcal M^{\mathrm{sym}}:=\mathcal V\cap\bigcup_{p\in P}\mathsf G_p\mathcal M \]

*is a \(C^j\) submanifold of \(X_N\) of codimension \(c-(2d+3)\), that is,*

\[ 2M+1\ \ (d=1),\qquad M(M-1)+1\ \ (d=2), \]

*and it contains \(S(-1)\). For every \(u_0\in\mathcal M^{\mathrm{sym}}\) there is exactly one \(p=p(u_0)\in P\) with \(u_0\in\mathsf G_p\mathcal M\), and \(p(\cdot)\) is the restriction of a \(C^j\) map \(\mathcal V\to P\). So the solution with the datum \(u_0\in\mathcal M^{\mathrm{sym}}\) at \(t=-1\) blows up as described in Lemma 4(iii), and its blow-up time \(T\), blow-up point \(x_0\), scaling \(\nu\), velocity and phase are \(C^j\) functions of \(u_0\). The same is true, with the same \(P\), for every smaller open neighbourhood \(\mathcal V\).*

For \(M=8\) the codimension is \(17\) (\(d=1\)) and \(57\) (\(d=2\)), and \(N\ge8+2j\).

*Proof.* Let \(\Lambda'(k):=\Lambda(\mathcal C^{-1}k-Q)\) with \(\Lambda\) from (14); \(\Lambda'\) is real-analytic on the open neighbourhood \(V':=\mathcal C(Q+V_0)\) of \(S(-1)\) in \(X_M\), and \(\mathcal M=\{k\in V':\Lambda'(k)=0\}\). Its derivative at \(S(-1)\) is \(\ell:=(1-\pi)\mathcal C^{-1}\), since \(DG(0)=0\). For \(p\) near \(p_0\) and \(k\in X_N\) near \(S(-1)\) put

\[ H(p,k):=\Lambda'(\mathsf G_p^{-1}k)\in Z_0 . \]

By Lemma 3 (with \(n=M\)) and \(\mathsf G_p^{-1}=\mathsf G_{\iota(p)}\) the map \(H\) is \(C^j\), and \(H(p_0,S(-1))=0\).

*The derivative in \(p\).* Since \(\mathsf G_p\mathsf G_p^{-1}=1\), \(\partial_{p_i}(\mathsf G_p^{-1}S(-1))|_{p_0}=-\mathsf D_iS(-1)\) with the operators \(\mathsf D_i=\mathsf D_{i,p_0}\) from (16), i.e. \(i\), \(\frac d2+x\cdot\nabla\), \(-\partial_l\), \(ix_l\), \(i|x|^2\). We have \(\mathcal C^{-1}\partial_l\mathcal C=\partial_l-\frac i2x_l\). So the functions \(e_i:=\mathcal C^{-1}\mathsf D_i\mathcal CQ\) are

\[ iQ,\qquad Q_1-\tfrac i2|y|^2Q,\qquad-\partial_lQ+\tfrac i2y_lQ,\qquad iy_lQ,\qquad i|y|^2Q, \]

and their real span \(E\) is the span of (8); \(\dim E=2d+3\). Hence \(\partial_pH(p_0,S(-1))\) maps the \(i\)-th unit vector to \(-(1-\pi)e_i\). As \(E\cap Y_0=\{0\}\), these vectors are linearly independent. Let \(E':=(1-\pi)E\subset Z_0\), \(Z_0=E'\oplus Z'\), with the projections \(\pi',\pi''\) onto \(E'\) and \(Z'\); \(\dim Z'=c-(2d+3)\).

*Elimination of \(p\).* \(\partial_p(\pi'H)(p_0,S(-1))\) is an isomorphism of \(\mathbb R^{2d+3}\) onto \(E'\). By the implicit function theorem there are open neighbourhoods \(P\) of \(p_0\) and \(\mathcal V\) of \(S(-1)\) in \(X_N\), and a \(C^j\) map \(\mathsf p:\mathcal V\to P\), such that for \((p,k)\in P\times\mathcal V\) we have \(\pi'H(p,k)=0\) if and only if \(p=\mathsf p(k)\). (\(P,\mathcal V\) are taken so small that \(P\subset\mathsf P\) and \(\mathsf G_p^{-1}k\in V'\).) Put \(H''(k):=\pi''H(\mathsf p(k),k)\in Z'\). For \(k\in\mathcal V\):

\[ k\in\bigcup_{p\in P}\mathsf G_p\mathcal M\iff H(p,k)=0\text{ for some }p\in P\iff H''(k)=0, \]

and then \(p=\mathsf p(k)\) is the only possibility. \(H''\) is \(C^j\), and

\[ DH''(S(-1))h=\pi''\partial_pH(p_0,S(-1))D\mathsf p(S(-1))h+\pi''\ell h=\pi''\ell h,\qquad h\in X_N, \]

because the range of \(\partial_pH(p_0,S(-1))\) is \(E'\). \(\ell:X_M\to Z_0\) is surjective and \(X_N\) is dense in \(X_M\); so \(\ell X_N=Z_0\), as in the proof of Proposition 2, and \(DH''(S(-1)):X_N\to Z'\) is surjective. If \(\mathcal V\) is small, \(DH''(k)\) is surjective for all \(k\in\mathcal V\), and by the implicit function theorem \(\{k\in\mathcal V:H''(k)=0\}=\mathcal M^{\mathrm{sym}}\) is a \(C^j\) submanifold of codimension \(\dim Z'\). The statements on the blow-up and on the parameters are Lemma 4 and (18). If \(\mathcal V_1\subset\mathcal V\) is an open neighbourhood of \(S(-1)\), then \(\mathcal V_1\cap\bigcup_{p\in P}\mathsf G_p\mathcal M=\mathcal M^{\mathrm{sym}}\cap\mathcal V_1\) is an open part of \(\mathcal M^{\mathrm{sym}}\), and \(\mathsf p\) can be restricted to \(\mathcal V_1\); this is the last claim. \(\square\)

*The tangent space, and the meaning of "plus one".* The tangent space of \(\mathcal M^{\mathrm{sym}}\) at \(S(-1)\) is \(\{k\in X_N:\pi''\ell k=0\}=X_N\cap\mathcal C(Y_0\oplus E)\). In the notes \(Y_0\) is defined by \(P_0h=0\) and by \(2M\) or \(M(M-1)\) further real linear conditions ([S1, (4.8)], [S2, (4.5)]), which correspond to the flatness of the regular part, and all functions in \(N_0\) satisfy them ([S1, after (4.7)], [S2, proof of Proposition 4.3, Step 4(i)]). So \(h\in Y_0\oplus E\) if and only if \(h\) satisfies these further conditions and \(P_0h\in E\). Moreover \(N_0=E\oplus\mathbb R\rho\) with a real function \(\rho\), \(\int Q\rho\,dy\ne0\) ([S1, proof of Lemma 1.1], [S2, (1.11)]), and \(\mathrm{Re}\int Q\bar e\,dy=0\) for \(e\in E\), since \(\int QQ_1=\int Q\,\partial_lQ=0\). As \(iQ\in N_0\) and \(P_0\) is the projection along the functions \(g\) with \(\mathrm{Im}\int g\bar n\,dy=0\) for all \(n\in N_0\) ([S1, after (4.9)], [S2, (1.12)]), we have \(\mathrm{Re}\int Q\bar h\,dy=\mathrm{Re}\int Q\,\overline{P_0h}\,dy\). Hence \(P_0h\in E\) if and only if \(\mathrm{Re}\int Q\bar h\,dy=0\), and for \(k=\mathcal Ch\) this is \(\mathrm{Re}\int S(-1)\,\bar k\,dx=0\): the derivative of the mass \(\|\cdot\|_{L^2}^2\) at \(S(-1)\) in the direction \(k\) is zero. So to first order the one condition besides the flatness is the equation \(\|u_0\|_{L^2}=\|Q\|_{L^2}\) for the mass of the datum \(u_0\). It is necessary because of the conservation of mass, which gives \(\|u_0\|_{L^2}^2=\|Q\|_{L^2}^2+\|\tilde z^*\|_{L^2}^2\) for \(u_0\in\mathcal M^{\mathrm{sym}}\) (see Section 6); the last term is of second order in \(u_0-S(-1)\).

---

## 4. All data with this blow-up behaviour, up to symmetries

Let \(M\ge10\) be even and \(\varepsilon>0\). We say that \(u_0\in L^2(\mathbb R^d)\) has the property \(\mathsf B(M,\varepsilon)\) if there are \(p\in\mathsf P\) with \(|p-p_0|<\varepsilon\) (Euclidean norm in \(\mathbb R^{2d+3}\)) and, with \(T,x_0\) from (18), a function \(\tilde z^*\in\mathcal P_M(x_0)\) with \(\|\tilde z^*\|_{X_M}<\varepsilon\), such that the solution \(\tilde u\) of (1) with \(\tilde u(-1)=u_0\) exists on \([-1,T)\) and

\[ \|\tilde u(t)-\tilde S_p(t)-\tilde z(t)\|_{L^2}=O((T-t)^\varrho)\quad(t\to T^-)\qquad\text{for some }\varrho>4, \tag{25}\]

where \(\tilde z\in C([-1,T];X_M)\) is the solution of (1) with \(\tilde z(T)=\tilde z^*\); by Section 1.1 and Lemma 4(i) it exists if \(\varepsilon\) is small, and we only consider such \(\varepsilon\). In words: \(\tilde u\) blows up at a time \(T\) near \(0\) and at a point \(x_0\) near \(0\) like a copy of \(S\) with a scaling, a velocity and a phase close to those of \(S\), plus a solution whose value at the blow-up time is small in \(X_M\) and flat at the blow-up point.

**Theorem E.** *Let \(d\in\{1,2\}\), let \(M\ge10\) be even, and let \(j\ge1\) and \(N\ge M+2j\) be integers. There are \(\varepsilon>0\) and an open neighbourhood \(\mathcal V\) of \(S(-1)\) in \(X_N\) with the following properties.*

1. *The set \(\mathcal B:=\{u_0\in\mathcal V:u_0\text{ has the property }\mathsf B(M,\varepsilon)\}\) is a \(C^j\) submanifold of \(X_N\) of codimension exactly*
 \[ 2M+1\ \ (d=1),\qquad M(M-1)+1\ \ (d=2). \]
 *It is the set \(\mathcal M^{\mathrm{sym}}\) of Theorem D for this \(\mathcal V\); in particular the parameters \(T,x_0,\nu,v,\theta\) in \(\mathsf B(M,\varepsilon)\) are unique and are \(C^j\) functions of \(u_0\in\mathcal B\).*
2. *\(\mathcal B\) is locally invariant under the flow of (1) and under the symmetries: if \(u_0\in\mathcal B\) and \(\tilde u\) is the solution with \(\tilde u(-1)=u_0\), there is \(\delta>0\) such that \(\tilde u(t_1)\in\mathcal B\) for \(|t_1+1|<\delta\) and \(\mathsf G_{p'}u_0\in\mathcal B\) for \(|p'-p_0|<\delta\). If \(\mathcal V\) is an open ball in \(X_N\) with the centre \(S(-1)\), then \(\mathcal B\) is invariant under the maps \(u_0\mapsto u_0(R^{-1}\,\cdot\,)\), \(R\in O(d)\).* (*\(\mathcal V\) may be replaced by every smaller open neighbourhood of \(S(-1)\), so it can be chosen as an open ball.*)

For \(M=10\), \(j=1\) and \(N\ge12\) the codimension is \(21\) for \(d=1\) and \(91\) for \(d=2\). The number of real conditions in \(\tilde z^*\in\mathcal P_M(x_0)\) is \(2M\) or \(M(M-1)\); so the codimension is this number plus one.

*Proof.* **1.** Let \(P\) and \(\mathcal V_0\) be the neighbourhoods of Theorem D, and let \(\varepsilon_C\) be the number \(\varepsilon\) of Theorem C. Choose \(\varepsilon>0\) so small that \(\{|p-p_0|<\varepsilon\}\subset P\) and \(\|\mathsf G_{p(T)}^{-1}\tilde z^*\|_{X_M}<\varepsilon_C\) whenever \(|p-p_0|<\varepsilon\), \(\|\tilde z^*\|_{X_M}<\varepsilon\).

*Step 1: if \(u_0\in L^2\) has the property \(\mathsf B(M,\varepsilon)\) with \(p\), then \(u_0\in\mathsf G_p\mathcal M\).* By Lemma 4(i) there is a solution \(u\) on \([-1,0)\) with \(\tilde u(t)=\mathsf G_{p(t)}u(t')\), \(u(-1)=\mathsf G_p^{-1}u_0\), and \(\tilde z(t)=\mathsf G_{p(t)}z(t')\), where \(z=z[z^*]\), \(z^*:=\mathsf G_{p(T)}^{-1}\tilde z^*\in\mathcal P_M\), \(\|z^*\|_{X_M}<\varepsilon_C\). So \((\tilde u-\tilde S_p-\tilde z)(t)=\mathsf G_{p(t)}(u-S-z)(t')\). \(T-t\) and \(|t'|\) are comparable, and \(\mathsf G_{p(t)}\) is unitary in \(L^2\). By (25) \(u\) is of Bourgain–Wang type with the regular part \(z^*\), and Theorem C(b) with \(\delta=1\) gives \(\mathsf G_p^{-1}u_0=u(-1)\in\mathcal M\).

*Step 2: if \(\mathcal V\subset\mathcal V_0\) is small enough, then every \(u_0\in\mathcal V\cap\bigcup_{p\in P}\mathsf G_p\mathcal M\) has the property \(\mathsf B(M,\varepsilon)\).* Let \(p=\mathsf p(u_0)\) and \(k:=\mathsf G_p^{-1}u_0\in\mathcal M\). If \(u_0\to S(-1)\) in \(X_N\), then \(p\to p_0\) and \(k\to S(-1)\) in \(X_M\), so \(z^*(k)\to0\) in \(X_M\) by (N2), and \(\tilde z^*:=\mathsf G_{p(T)}z^*(k)\to0\) in \(X_M\). So if \(\mathcal V\) is small, \(|p-p_0|<\varepsilon\), \(\|z^*(k)\|_{X_M}<\varepsilon_C\) and \(\|\tilde z^*\|_{X_M}<\varepsilon\). The solution \(u\) with the datum \(k\) satisfies (10) with \(z=z[z^*(k)]\). By Lemma 4 the solution with the datum \(u_0\) is \(\tilde u(t)=\mathsf G_{p(t)}u(t')\), \(\tilde z(t)=\mathsf G_{p(t)}z(t')\), and \((\tilde u-\tilde S_p-\tilde z)(t)=\mathsf G_{p(t)}(u-S-z)(t')\) is \(O((T-t)^b)\) in \(L^2\), \(b>4\). This is (25).

By Steps 1 and 2 \(\mathcal B=\mathcal V\cap\bigcup_{p\in P}\mathsf G_p\mathcal M\), and Theorem D applies. The uniqueness of the parameters also follows from Step 1 and Theorem D.

**2.** *The operators \(\mathsf G_{p'}\).* \(u_0\in\mathsf G_p\mathcal M\) implies \(\mathsf G_{p'}u_0\in\mathsf G_{p'\circ p}\mathcal M\). For \(p'\) near \(p_0\) we have \(p'\circ p\in P\), and \(\mathsf G_{p'}u_0\in\mathcal V\) by strong continuity.

*Time translations.* Let \(u_0\in\mathcal B\) have the property \(\mathsf B(M,\varepsilon)\) with \(p\) and \(\tilde z^*\), and let \(h\in\mathbb R\) be small. By the local theory in \(X_N\) there is \(\delta>0\) such that the solution \(\tilde u\) exists on \([-1-\delta,T)\) and is in \(C([-1-\delta,-1+\delta];X_N)\), and \(\tilde S_p\) and \(\tilde z\) also exist on \([-1-\delta,T)\) and \([-1-\delta,T]\). Consider \(\hat u(t):=\tilde u(t+h)\), \(-1\le t<T-h\), with the datum \(\tilde u(-1+h)\), which is in \(\mathcal V\) for small \(h\). For \(t_1<0\) near \(-1\)

\[ S(t_1)=\mathsf G_{\mathsf q(t_1)}S(-1),\qquad\mathsf q(t_1)=\Big(\frac1{|t_1|}-1,\ \frac1{|t_1|},\ 0,\ 0,\ \frac14\Big(\frac1{|t_1|^2}-\frac1{|t_1|}\Big)\Big). \]

The formulas in Lemma 4 also hold for \(t\) slightly smaller than \(-1\). So \(\tilde S_p(-1+h)=\mathsf G_{p(-1+h)}S(t'(-1+h))=\mathsf G_{\hat p}S(-1)\) with \(\hat p:=p(-1+h)\circ\mathsf q(t'(-1+h))\to p\) for \(h\to0\), and by uniqueness \(\tilde S_p(t+h)=\tilde S_{\hat p}(t)\). Comparing the blow-up time and the blow-up point we see that \(T(\hat p)=T(p)-h\), \(x_0(\hat p)=x_0(p)\). Therefore \(\hat u\) satisfies (25) with \(\hat p\), \(\tilde z(\cdot+h)\) and the same \(\tilde z^*\), and \(|\hat p-p_0|<\varepsilon\) for small \(h\). So \(\tilde u(-1+h)\in\mathcal B\).

*Rotations and reflections.* Let \(R\in O(d)\) and \((Rf)(x)=f(R^{-1}x)\). Then \(R\mathsf G_{(\theta,\mu,a,w,\beta)}=\mathsf G_{(\theta,\mu,Ra,Rw,\beta)}R\), \(RS(t)=S(t)\), so \(R\tilde S_p=\tilde S_{p'}\) with \(p'=(\theta,\mu,Ra,Rw,\beta)\), \(|p'-p_0|=|p-p_0|\), and \(R\mathcal P_M(x_0)=\mathcal P_M(Rx_0)\). The norms in \(\mathsf B(M,\varepsilon)\) and the norm of \(X_N\) are invariant. \(\square\)

*Remark on the choices of \(\varepsilon\), \(\mathcal V\) and \(j\).* Near \(S(-1)\) the set \(\mathcal B\) does not depend on them. For if \(u_0\in\mathcal B\) tends to \(S(-1)\) in \(X_N\), then \(p\to p_0\) and \(\tilde z^*\to0\) in \(X_M\) (Step 2 in the proof of part 1). So for every other number \(\varepsilon'\) for which Theorem E holds, \(u_0\) also has the property \(\mathsf B(M,\varepsilon')\), if it is close enough to \(S(-1)\), and the sets which belong to two choices coincide in a neighbourhood of \(S(-1)\). As in Section 5.6, it is not excluded that arbitrarily close to \(S(-1)\) there are data with (25) whose parameters are not close to \(p_0\) or whose regular parts are not small in \(X_M\).

---

## 5. Large regular parts: every solution of Bourgain and Wang

In Theorems C, D and E the regular part is small. The solutions of [BW, Theorem 1′] have regular parts \(\varphi\in\mathcal P_{B_1}\) of any size; they exist on \([-\delta,0)\), where \(\delta\) depends on \(\|\varphi\|\). In this section we show that near each of them, if \(\varphi\) is flat enough, the picture is the same. The construction of the solutions needs no new idea: for \(t\) close to \(0\), that is for large \(\tau\), the nonlinear terms in the fixed point argument of the notes gain a factor \(\langle\tau\rangle^{-1/2}\), and this replaces the smallness of the data. One step is new: the transversality of the symmetry directions in the proof of Theorem F(c). In Theorem D it follows from (N5), because \(S(-1)\) is explicit; here it is derived from the behaviour of the linearised flow for \(t\to0^-\). In this section we use estimates and proofs from the notes ([S1, Sections 2–5], [S2, Sections 1–7]), and not only the facts (N1)–(N5).

\(M\), \(c\), \(q\), \(\kappa\), \(Y_0\), \(Z_0\) are as in Section 1.3, and \(\pi\) is the projection of \(X_M\) onto \(Y_0\) along \(Z_0\). The formulas (4), (5) and (6) make sense and are true for all \(t<0\), \(\tau=\frac1{|t|}-1>-1\).

### 5.1 The theorem

*Symmetries for a general initial time.* Let \(t_1<0\) and \(L:=|t_1|\). For \(p=(\theta,\mu,a,w,\beta)\) near \(p_0\) put

\[ T:=t_1+\frac L{\mu^2-4\beta L},\qquad\nu:=\frac\mu{\mu^2-4\beta L},\qquad x_0:=2w(T-t_1)+a\,(1+4\beta(T-t_1)), \tag{26}\]

and for \(t_1\le t\le T\), with \(s:=t-t_1\) and \(g:=1+4\beta s\), let \(p(t)\) be as in (19), \(t':=t_1+\frac{\mu^2s}g\), \(\tilde S_p(t):=\mathsf G_{p(t)}S(t')\). For \(t_1=-1\) these are the formulas of Lemma 4. Since (1) is autonomous, Lemma 4(i) and its proof hold for every \(t_1<0\) in place of \(-1\): the three transformations there, applied to \(U_0(s,x)=u(t_1+s,x)\), give \(\mathsf G_{p(t)}u(t')\), and \(|t'|=\frac1g\big(L-(\mu^2-4\beta L)s\big)=(\mu^2-4\beta L)(T-t)/g\). The neighbourhood \(\mathsf P_{t_1}\) of \(p_0\) to which \(p\) has to belong depends on \(t_1\): \(\mu\) and \(\mu^2-4\beta L\) have to be close to \(1\), and then \(g\ge\frac12\) for \(t_1\le t\le T\). In particular \(\tilde S_p\) is a solution of (1) which blows up at the time \(T\) at the point \(x_0\), and it has the form (20) with \(1+t\) replaced by \(t-t_1\).

**Theorem F.** *Let \(d\in\{1,2\}\), let \(M\ge10\) be even, and \(b=\kappa-1\) as in Theorem C.*

*(a) For every \(z^*\in\mathcal P_M\) there is a solution of Bourgain–Wang type with the regular part \(z^*\), and two such solutions agree on the intersection of their intervals. If \(\|z^*\|_{X_M}<R\), this solution \(u\) exists on \([-\delta,0)\) with \(\delta=\delta(R)>0\), it is in \(C([-\delta,0);X_M)\), and with \(z=z[z^*]\)*

\[ \|u(t)-S(t)-z(t)\|_{L^2}\le C(R)|t|^b,\qquad\|u(t)-S(t)-z(t)\|_{X_2}\le C(R)\qquad(-\delta\le t<0). \tag{27}\]

*Every solution of Bourgain–Wang type on an interval \([t_1,0)\) with a regular part in \(\mathcal P_M\) is in \(C([t_1,0);X_M)\).*

*(b) Let \(t_1<0\), let \(N\ge M\) be an integer, and let \(u\) be a solution of (1) on \([t_1,0)\) of Bourgain–Wang type with the regular part \(z^*_0\in\mathcal P_M\) and with \(u(t_1)\in X_N\) (for \(N=M\) this is no restriction). For every \(R>\|z_0^*\|_{X_M}\) there is an open neighbourhood \(\mathcal V\) of \(u(t_1)\) in \(X_N\) such that the following set \(\mathcal A\) is a real-analytic submanifold of \(X_N\) of codimension \(c\), that is, \(2M+6\) for \(d=1\) and \(M(M-1)+8\) for \(d=2\): \(\mathcal A\) is the set of all \(k\in\mathcal V\) for which the solution \(\tilde u\) of (1) with \(\tilde u(t_1)=k\) exists on \([t_1,0)\) and is of Bourgain–Wang type with a regular part \(z^*\in\mathcal P_M\), \(\|z^*\|_{X_M}<R\). The map \(k\mapsto z^*\) is the restriction to \(\mathcal A\) of a real-analytic map \(\mathcal V\to\mathcal P_M\); in particular \(z^*\to z_0^*\) in \(X_M\) if \(k\to u(t_1)\).*

*(c) Let \(u\) and \(z_0^*\) be as in (b), and let \(N\ge M+2j\) with an integer \(j\ge1\). For every \(R>\|z_0^*\|_{X_M}\) and every sufficiently small \(\varepsilon>0\) (depending on \(R\)) there is an open neighbourhood \(\mathcal V\) of \(u(t_1)\) in \(X_N\) such that the following set \(\mathcal B_u\) is a \(C^j\) submanifold of \(X_N\) of codimension \(c-(2d+3)\), that is, \(2M+1\) for \(d=1\) and \(M(M-1)+1\) for \(d=2\): \(\mathcal B_u\) is the set of all \(k\in\mathcal V\) for which there are \(p\), \(|p-p_0|<\varepsilon\), and, with \(T,x_0\) from (26), \(\tilde z^*\in\mathcal P_M(x_0)\), \(\|\tilde z^*\|_{X_M}<R\), such that the solution \(\tilde u\) of (1) with \(\tilde u(t_1)=k\) exists on \([t_1,T)\) and*

\[ \|\tilde u(t)-\tilde S_p(t)-\tilde z(t)\|_{L^2}=O((T-t)^\varrho)\quad(t\to T^-)\qquad\text{for some }\varrho>4, \tag{28}\]

*where \(\tilde z\) is the solution of (1) near the time \(T\) with \(\tilde z(T)=\tilde z^*\). \(p\) and \(\tilde z^*\) are determined by \(k\in\mathcal B_u\). \(p\), and with it the blow-up time \(T\), the blow-up point \(x_0\), the scaling \(\nu\), the velocity and the phase, are \(C^j\) functions of \(k\in\mathcal B_u\), and \(\tilde z^*\in X_M\) is a continuous function of \(k\), with the value \(z_0^*\) at \(k=u(t_1)\).*

*In (b) and (c) \(\mathcal V\) may be replaced by every smaller open neighbourhood of \(u(t_1)\).*

For \(u=S\), \(t_1=-1\) (c) extends part 1 of Theorem E: there the regular part is small, here its norm is only bounded by a given number \(R\), on which \(\mathcal V\) depends. In (b) and (c) it is not assumed that the regular part is close to \(z_0^*\); this is a conclusion.

**Corollary 5.** *Let \(10\le M\le N\le M'\) be integers, \(M\) and \(M'\) even, and let \(u\) be a solution of Bourgain–Wang type on \([t_1,0)\) with a regular part \(z_0^*\in\mathcal P_{M'}\). Then \(u(t_1)\in X_{M'}\subset X_N\). So (b) holds for \(u\), and if \(N\ge M+2j\), (c) holds, too.*

*In particular this is true for the solutions of Bourgain and Wang: let \(B\ge5\), let \(B_1\ge M'\) be an integer that belongs to \(B\) in [BW, Theorem 1′], let \(\varphi\in\mathcal P_{B_1}\) be arbitrary, let \(u=u^\varphi=S+z[\varphi]+w\) be the solution on \([-\delta,0)\) that is constructed there, \(z_0^*=\varphi\) and \(t_1\in[-\delta,0)\).*

*Proof.* As \(\mathcal P_{M'}\subset\mathcal P_M\), the first statement follows from the last sentence of (a) with \(M'\) in place of \(M\). As in the proof of Theorem C(d), [BW, Theorem 1′] gives \(\|w(t)\|_{X_B}\le|t|^B\) for \(t\to0^-\), and \(B\ge5\). So (9) holds for \(u^\varphi\) with \(\varrho=5\), and \(\varphi\in\mathcal P_{B_1}\subset\mathcal P_{M'}\). \(\square\)

With \(M=10\), \(N=M'=12\), \(j=1\) all solutions of [BW, Theorem 1′] with \(B\ge5\) and \(B_1\ge12\) are covered. So each of them is stable in the following conditional sense: the data at the time \(t_1\) which lie on a certain submanifold of \(X_{12}\) of finite codimension and are close to \(u^\varphi(t_1)\) in \(X_{12}\) lead to a blow-up of the same kind, that is, to (28), and the parameters and the regular part change continuously; and all data near \(u^\varphi(t_1)\) with the property (28), with nearby parameters and with a flat regular part whose norm is bounded by a given number, are on the submanifold. Without the restriction to a submanifold one cannot expect stability: for \(d=2\), \(t_1=-1\) and small radial regular parts that vanish to high order at \(0\), F. Merle, P. Raphaël and J. Szeftel found a continuous curve of data through \(u^\varphi(-1)\), in the space \(\{v\in H^1:xv\in L^2\}\), such that the solutions on one side of \(u^\varphi(-1)\) are global and scatter, and those on the other side blow up with the log–log speed [MRS, Theorem 1.2].

### 5.2 Solutions with a large regular part near the blow-up time

Let \(\mathcal P_M^R:=\{z^*\in\mathcal P_M:\|z^*\|_{X_M}<R\}\). In this subsection \(M\ge8\).

**Proposition 6.** *For every \(R>0\) there are \(\delta_0=\delta_0(R)\in(0,\frac12]\) and \(C(R)\) such that the following holds for every \(\delta\in(0,\delta_0]\), with \(\tau_0:=\frac1\delta-1\ (\ge1)\).*

*(i) For \(z^*\in\mathcal P_M^R\) there is a solution \(u=u[z^*]\in C([-\delta,0);X_M)\) of (1) with \(u(t)-S(t)\to z^*\) in \(X_q\) for \(t\to0^-\), \(\|u(t)-S(t)\|_{X_2}\le C(R)\) for \(-\delta\le t<0\), and with \(\eta=(u-S)^\sharp\)*

\[ \|\eta(\tau)\|_{L^\infty}\le C(R)\langle\tau\rangle^{-d/2},\qquad\|e^{-|y|/4}\eta(\tau)\|_{L^\infty}\le C(R)\langle\tau\rangle^{-\kappa}\qquad(\tau\ge\tau_0). \tag{29}\]

*(ii) The map \(\Theta_\delta:\mathcal P_M^R\to X_M\), \(\Theta_\delta(z^*):=u[z^*](-\delta)\), is real-analytic. There are an open set \(V_1\subset X_M\) and real-analytic maps \(\Lambda_1:V_1\to Z_0\), \(\mathsf Z_1:V_1\to\mathcal P_M^R\) such that \(D\Lambda_1(k)\) is surjective for all \(k\in V_1\), \(\Theta_\delta(\mathcal P^R_M)=\{k\in V_1:\Lambda_1(k)=0\}\), \(\mathsf Z_1(\Theta_\delta(z^*))=z^*\) for all \(z^*\in\mathcal P_M^R\) (so \(\Theta_\delta\) is a homeomorphism onto its image), and the kernel of \(D\Lambda_1(\Theta_\delta(z^*))\) is the range of \(D\Theta_\delta(z^*)\) for all \(z^*\in\mathcal P_M^R\).*

*(iii) Let \(z^*\in\mathcal P_M^R\), \(h\in\mathcal P_M\) and \(V(t):=D_{z^*}u[z^*](t)\,h\in X_M\), \(-\delta\le t<0\). Then \(P_0V^\sharp(\tau)\to0\) for \(\tau\to\infty\).*

*Reduction of (ii) to an estimate.* Let \(u=u[z^*]\) and \(\eta\) be as in (i). We shall show: there is an isomorphism \(\mathfrak f\) of \(\mathcal P_M\) onto \(Y_0\) (which does not depend on \(R,\delta\)) such that for \(z^*\in\mathcal P_M^R\)

\[ U(-\tau_0)\eta(\tau_0)=\mathfrak fz^*+\mathcal E(z^*),\qquad\|\mathcal E(z^*)\|_{X_M}+\|D\mathcal E(z^*)\|_{\mathcal L(\mathcal P_M,X_M)}\le C(R)\langle\tau_0\rangle^{-1/2}, \tag{30}\]

with a real-analytic map \(\mathcal E:\mathcal P_M^R\to X_M\). (30) implies (ii), if \(\delta_0(R)\) is small enough: Let \(D_R:=\mathfrak f(\mathcal P_M^R)\), a convex open subset of \(Y_0\), \(\mathcal E_1:=\mathcal E\circ\mathfrak f^{-1}\) and \(\beta(f):=f+\pi\mathcal E_1(f)\), \(f\in D_R\). For small \(\delta\) we have \(\|D(\pi\mathcal E_1)\|\le\frac12\) on \(D_R\). So \(\beta\) is injective and \(D\beta(f)\) is an isomorphism of \(Y_0\) for \(f\in D_R\); hence \(\beta\) is a real-analytic diffeomorphism of \(D_R\) onto an open set \(U_R\subset Y_0\). With \(G_R:=(1-\pi)\mathcal E_1\circ\beta^{-1}:U_R\to Z_0\)

\[ \{f+\mathcal E_1(f):f\in D_R\}=\{f'+G_R(f'):f'\in U_R\}=\{h\in X_M:\pi h\in U_R,\ (1-\pi)h-G_R(\pi h)=0\}. \]

The derivative of \(h\mapsto(1-\pi)h-G_R(\pi h)\) is the identity on \(Z_0\), so it is surjective; its kernel at \(f'+G_R(f')\) is \(\{\phi+DG_R(f')\phi:\phi\in Y_0\}\), and this is the range of the derivative of \(f\mapsto f+\mathcal E_1(f)\) at \(f=\beta^{-1}(f')\), because \(D\beta(f)\) is an isomorphism. Moreover \(f=\beta^{-1}(\pi(f+\mathcal E_1(f)))\). Finally \(\Theta_\delta(z^*)=S(-\delta)+\mathcal C_\delta U(\tau_0)\big[\mathfrak fz^*+\mathcal E(z^*)\big]\), where \(\mathcal C_\delta\) is the inverse of the map \(r\mapsto r^\sharp\) at the time \(t=-\delta\); \(\mathcal C_\delta\) and \(U(\tau_0)\) are isomorphisms of \(X_M\) (for \(U\) see the proof of [S2, Lemma 6.1]; the argument is the same for \(d=1\)). So (ii) holds with \(V_1:=\{k\in X_M:\pi h_k\in U_R\}\), \(\Lambda_1(k):=(1-\pi)h_k-G_R(\pi h_k)\) and \(\mathsf Z_1(k):=\mathfrak f^{-1}\beta^{-1}(\pi h_k)\), where \(h_k:=U(-\tau_0)\mathcal C_\delta^{-1}(k-S(-\delta))\).

*Proof of Proposition 6 for \(d=1\).* We use the notation of [S1, Sections 2.6 and 4] with \(N=M\), but we write \(\mathsf x=(h,n)\) for the pairs which are called \(z\) there. By [S1, (4.11), (5.6)] there is an isomorphism \(\mathfrak I:\mathcal P_M\to\mathbb H_0\), the inverse of the map \(h_\infty\mapsto z^*\). Let \(\mathcal Z_{\tau_0}\) be the Banach space of all continuous \(\mathsf x=(h,n):[\tau_0,\infty)\to\mathbb H\times N_0\) with \(\|\mathsf x\|:=\sup_{\tau\ge\tau_0}|\mathsf x(\tau)|_\tau<\infty\). The integrals in [S1, (4.1)] run over \([\tau,\infty)\). So [S1, Lemma 4.1] and its proof give with constants independent of \(\tau_0\), for \(\tau\ge\tau_0\) and \((h,n)=\mathcal N_m(\mathsf x_1,\dots,\mathsf x_m)\),

\[ \|h(\tau)\|_{\mathcal B_{\langle\tau\rangle}}\le C\langle\tau\rangle^{-1/2}\prod_j\|\mathsf x_j\|,\qquad|n(\tau)|\le C\langle\tau\rangle^{4-2\kappa}\prod_j\|\mathsf x_j\|,\qquad\|\mathcal N_m(\mathsf x_1,\dots,\mathsf x_m)\|\le C\langle\tau_0\rangle^{-1/2}\prod_j\|\mathsf x_j\| . \tag{31}\]

By [S1, Lemma 2.6 (B2)] there is \(K=K(R)\) with \(\|\iota(\mathfrak Iz^*)\|\le\frac12K\) for \(z^*\in\mathcal P_M^R\). If \(\delta\) is small, then \(\|\mathcal N(\mathsf x)\|\le\frac12K\) and \(\|D\mathcal N(\mathsf x)\|\le\frac12\) for \(\|\mathsf x\|<2K\) by (31). So the right side of the equation \(\mathsf x=\iota(\mathfrak Iz^*)+\mathcal N(\mathsf x)\) maps the ball \(\|\mathsf x\|\le K\) into itself, and it is a contraction in the ball \(\|\mathsf x\|<2K\). Hence there is exactly one solution \(\mathsf x=\mathsf x[z^*]\) with \(\|\mathsf x\|<2K\), and \(\|\mathsf x[z^*]\|\le K\). As \(\mathcal N\) is a polynomial and \(1-D\mathcal N(\mathsf x)\) is invertible, it is a real-analytic function of \(z^*\) by the implicit function theorem, and \(\|D\mathsf x[z^*]\|\le C\).

(i) By [S1, Lemma 4.3(a)] \(\eta(\tau):=\eta_\tau[\mathsf x(\tau)]\in C([\tau_0,\infty);X_M)\) solves (5). (The lemma is stated for \(\tau_0=0\) and needs no smallness; in its proof the integral equation is differentiated with respect to \(\tau\), and this is possible on \([\tau_0,\infty)\), too.) Let \(u\) be the solution of (1) with \((u-S)^\sharp=\eta\). (29) is [S1, Proposition 2.9(a),(d)]. The proof of \(\|u(t)-S(t)\|_{X_{M/2}}\le C\), \(u(t)-S(t)\to z^*\) in \(X_{M/2}\) in [S1, Section 5] (Step 1 and part 1, for \(|t|\le\frac12\)) uses only the bound for \(|\mathsf x(\tau)|_\tau\) and \(h(\tau)\to h_\infty=\mathfrak Iz^*\) in \(X_M\), which follows from (31) and [S1, (2.13)].

(ii) Since \(U(\tau)\mathcal G[h]=\mathcal G[e^{-i\tau(1+k^2)}h]\), we get (30) with \(\mathfrak f:=\mathcal G\mathfrak I\), an isomorphism of \(\mathcal P_M\) onto \(Y_0=\mathcal G(\mathbb H_0)\), and

\[ \mathcal E(z^*)=\mathcal G[h(\tau_0)-\mathfrak Iz^*]+U(-\tau_0)n(\tau_0),\qquad(h(\tau_0)-\mathfrak Iz^*,\,n(\tau_0))=\mathcal N(\mathsf x[z^*])(\tau_0) . \]

By (31), [S1, (2.13) and Lemma 2.5(c)] the first term is \(\le C(R)\langle\tau_0\rangle^{-1/2}\) in \(X_M\). As \(\|U(-\tau_0)|_{N_0}\|\le C\langle\tau_0\rangle^3\), the second one is \(\le C(R)\langle\tau_0\rangle^{7-2\kappa}\), and \(2\kappa=M+\frac32\ge\frac{19}2\). The derivatives with respect to \(z^*\) are estimated in the same way.

(iii) For every \(\tau\ge\tau_0\) the map \(\mathsf x\mapsto\eta_\tau[\mathsf x(\tau)]\) from \(\mathcal Z_{\tau_0}\) to \(X_M\) is linear and bounded, by [S1, (2.13), Lemmas 2.4(c) and 2.5(c)]. So \(\eta(\tau)\in X_M\) is a real-analytic function of \(z^*\), and \(V^\sharp(\tau)=D_{z^*}\eta(\tau)h=\eta_\tau[\mathsf x'(\tau)]\) with \(\mathsf x'=(h',n')=D\mathsf x[z^*]h\in\mathcal Z_{\tau_0}\). As \(P_0\mathcal G=0\), we get \(P_0V^\sharp(\tau)=n'(\tau)=O(\langle\tau\rangle^{-\kappa})\). \(\square\)

*Proof of Proposition 6 for \(d=2\).* We use the notation of [S2, Sections 5–7] with \(N=M\). So \(\lambda=(1+\tau)^{-1}\) and \(T=\langle\tau\rangle\) in this proof; the weight \(e^{-\langle y\rangle/8}\), which is called \(\varrho\) there, is denoted by \(\mathsf e\). Let \(T_0:=\langle\tau_0\rangle\); so \(\delta\le\sqrt2T_0^{-1}\).

*Step 1: the regular part.* Let \(\mathcal Z_\delta\) be the space of all \(z\in C([-\delta,0];X_M)\) with \(\|z\|_{\mathcal Z_\delta}:=\sup_{-\delta\le t\le0}\|z(t)\|_{[|t|]}<\infty\). In the proof of [S2, Lemma 5.2] the integral (5.2) runs over an interval of the length \(|t|\le\delta\); so \(\|z_r[z]\|_{\mathcal Z_\delta}\le C\delta\|z\|_{\mathcal Z_\delta}^3\), and the same holds for the trilinear form that belongs to \(z_r\). By [S2, Lemma 5.1(a),(d)] \(\|e^{it\Delta}z^*\|_{\mathcal Z_\delta}\le C_1\|z^*\|_{X_M}\), where \(C_1\) does not depend on \(\delta\). So for small \(\delta\) and every \(z^*\in\mathcal P_M^R\) the map \(z\mapsto e^{it\Delta}z^*+z_r[z]\) is a contraction with the constant \(\frac12\) in the ball \(\|z\|_{\mathcal Z_\delta}\le2C_1R\). Its fixed point is the solution \(z=z[z^*]\) of Section 1.1, and \(\|z\|_{\mathcal Z_\delta}\le2C_1\|z^*\|_{X_M}\). By the implicit function theorem \(z[z^*]\in\mathcal Z_\delta\) is a real-analytic function of \(z^*\in\mathcal P_M^R\), and its derivative \((1-Dz_r[z])^{-1}e^{it\Delta}\) is bounded by \(2C_1\). [S2, Lemmas 5.3 and 5.4] are homogeneous statements for fixed \(\tau\), and \(\zeta[z](\tau)\), \(\zeta_r(\tau)\) depend only on \(z(t')\), \(-\lambda\le t'\le0\). If we put \(z(t):=z(-\delta)\) for \(-1\le t\le-\delta\), then \(z\in\mathcal Z\) with the same norm, because \(\|\cdot\|_{[s]}\) is decreasing in \(s\). So they hold for \(z\in\mathcal Z_\delta\) and \(\tau\ge\tau_0\), with the additional factors \(\|z\|_{\mathcal Z_\delta}\) and \(\|z\|^3_{\mathcal Z_\delta}\) (or \(\prod\|z_i\|_{\mathcal Z_\delta}\) for the trilinear form).

*Step 2: the space for \(w\).* Let \(\kappa_1:=M-3\), so \(\kappa_1\ge\kappa+\frac12\) and \(\kappa_1\ge5\), since \(M\ge8\). Let \(\mathbb W_{\tau_0}\) be the space of all \(w\in C([\tau_0,\infty);X_M)\) with

\[ \|w\|_{\mathbb W_{\tau_0}}:=\sup_{\tau\ge\tau_0}\Big(T^{M+\frac12}\|P_cw(\tau)\|_{H^M}+T^{\frac12}\big\||y|^MP_cw(\tau)\big\|_{L^2}+T^{\kappa_1}|P_0w(\tau)|\Big)<\infty . \]

[S2, Lemma 6.1] holds on \([\tau_0,\infty)\) with this norm, and with constants which do not depend on \(\tau_0\): all integrals in its proof run over subsets of \([\tau,\infty)\); for the part in \(N_0\) we have \(|P_0\mathcal I[\mathsf S](\tau)|\le CBT^{3-M}=CBT^{-\kappa_1}\), and the uniqueness needs \(\kappa_1>3\).

*Step 3: the source terms.* Let \(\mathsf S[g,z,w]\) be the sum of multilinear expressions in [S2, Section 6.3 and the proof of Proposition 6.3], and let \(\|g\|_{X_M}+\|z\|_{\mathcal Z_\delta}+\|w\|_{\mathbb W_{\tau_0}}\le K\), \(K\ge1\). *Claim: \(\mathsf S[g,z,0]\) satisfies the assumptions [S2, (6.5)] of Lemma 6.1 with \(B=C(K)\); every multilinear expression with at least one factor \(w\) satisfies them with \(B=C(K)T_0^{-1/2}\|w\|_{\mathbb W_{\tau_0}}\).* (Here and below different factors \(w\) may be different elements of the ball of radius \(K\), and \(\|w\|\) is the norm of any one of them, which we may choose; so the claim also bounds the derivative with respect to \(w\).) The bounds before [S2, Lemma 6.2] hold, because \(\kappa_1\ge\kappa\ge\frac M2\), with \(C(K)\) in place of \(C\gamma\). The first part of the claim is contained in the proof of Lemma 6.2: the expressions without \(w\) are \(\mathsf S_1\), \(Q(U\mathcal Wg+\zeta_r)^2\), \(\varpi\zeta^2\), \(\varpi^2\zeta\) and \(\varpi^3\) (with complex conjugates in some places), see the steps (1), (2), (5), (6), (7) there. In these steps \(\gamma\le1\) is used only to replace higher powers of \(\gamma\) by \(\gamma^2\); and \(\|g\|_{X_N}\le1\) in [S2, Lemma 3.2 and Proposition 3.3] is only a normalisation, because \(U\mathcal Wg\) and \(\varpi\) are linear in \(g\). As in the proof of [S2, Proposition 6.3], \(\mathsf S[g,z,w]\in C([\tau_0,\infty);X_M)\). For the second part let \(w_c=P_cw\), \(n=P_0w\).

* *Terms of \(\mathsf S_2\).* They are \(Qa_1a_2\) (with complex conjugates in some places), \(a_1\in\{w_c,n\}\), \(a_2\in\{U\mathcal Wg,\zeta_r,w_c,n\}\), and belong to \(\mathsf S_a\). We have \(\|\mathsf ea_1\|_{H^M}\le CT^{-\kappa_1}\|w\|\), and [S2, (6.10)] for \(a_2\). So \(\|\mathsf e^{-1}Qa_1a_2\|_{H^M}\le C\|\mathsf ea_1\|_{H^M}\|\mathsf ea_2\|_{H^M}\) has in \(L^2((\tau,\infty))\) the norm \(\le C(K)\|w\|T^{-\kappa_1-\frac M2}\), and \(\kappa_1+\frac M2=\frac{3M}2-3\ge M+1\). Moreover \(\||y|^MQa_1a_2\|_{L^2}+|P_0(Qa_1a_2)|\le C\|\mathsf ea_1\|_{L^\infty}\|\mathsf ea_2\|_{L^\infty}\le C(K)\|w\|T^{-\kappa_1-\kappa}\), and \(\kappa_1+\kappa=\frac{3M}2-\frac52\ge M+\frac32\).
* *Terms of \(\mathsf S_3\) with \(n\).* They belong to \(\mathsf S_a\), and as in step (3) there \(\|\mathsf e^{-1}nu_1u_2\|_{H^M}\le C|n|\,\|\mathsf eu_1\|_{H^M}\|\mathsf eu_2\|_{H^M}\le C(K)\|w\|T^{-\kappa_1-M}\). Since \(\kappa_1\ge5\), all conditions hold with the additional factor \(T^{-1/2}\).
* *Terms of \(\mathsf S_3\) with \(w_c\) and without \(n\).* These are \(w_cu_1u_2\), \(u_i\in\{\zeta,\varpi,w_c\}\); they belong to \(\mathsf S_b\), and we have to show \(\|w_cu_1u_2\|_{H^M}\le C(K)\|w\|T^{-M-2}\). If one of the \(u_i\) is \(\varpi\) or \(w_c\), then the norm is \(\le C(K)\|w_c\|_{H^M}T^{-\frac M2}\le C(K)\|w\|T^{-M-\frac12-\frac M2}\), because \(H^M\) is an algebra. For \(w_c\zeta\zeta\) consider \(\nabla^{b_1}w_c\nabla^{b_2}\zeta\nabla^{b_3}\zeta\) with \(b_1+b_2+b_3\le M\), \(b_2\ge b_3\). By [S2, (5.5)] \(|\nabla^b\zeta|\le C(K)\lambda\) for \(b\le M-2\). So if \(b_2\le M-2\), the \(L^2\)-norm is \(\le C(K)\lambda^2\|w_c\|_{H^M}\le C(K)\|w\|T^{-M-\frac52}\). If \(b_2\ge M-1\), then \(b_1,b_3\le1\), and by (5.5) \(|\nabla^{b_2}\zeta|\le C(K)\lambda\langle\lambda y\rangle^2+R_{b_2}\), \(\|R_{b_2}\|_{L^2}\le C(K)\lambda^{M-1}\). The term with \(R_{b_2}\) is \(\le C\|w_c\|_{H^M}\cdot C(K)\lambda\cdot\lambda^{M-1}\) in \(L^2\). The other one is \(\le C(K)\lambda^2\|\langle\lambda y\rangle^2\nabla^{b_1}w_c\|_{L^2}\). By Hölder's inequality \(\||y|^pw_c\|_{L^2}\le\|w_c\|_{L^2}^{1-p/M}\||y|^Mw_c\|_{L^2}^{p/M}\le\|w\|T^{p-M-\frac12}\) for \(0\le p\le M\), and an integration by parts gives
 \[ \||y|^2\nabla w_c\|_{L^2}^2\le2\||y|^4w_c\|_{L^2}\|\Delta w_c\|_{L^2}+16\||y|w_c\|_{L^2}^2\le C\|w\|^2T^{4-2M-1} . \]
 So \(\|\langle\lambda y\rangle^2\nabla^{b_1}w_c\|_{L^2}\le C\|w\|T^{-M-\frac12}\), and this term is \(\le C(K)\|w\|T^{-M-\frac52}\), too. For the weighted norm put the weight on \(w_c\): \(\||y|^Mw_cu_1u_2\|_{L^2}\le C(K)\|w\|T^{-\frac12-2}\). Finally \(|P_0(w_cu_1u_2)|\le C\|w_c\|_{L^2}\|\mathsf eu_1\|_{L^\infty}\|\mathsf eu_2\|_{L^2}\le C(K)\|w\|T^{-M-\frac12-M}\).

*Step 4: the solution.* Let \(\mathfrak T:\mathbb F_M\to\mathcal P_M\) be the isomorphism [S2, (5.4)], and \(g:=\mathfrak T^{-1}z^*\), \(z:=z[z^*]\) for \(z^*\in\mathcal P_M^R\). By Steps 2 and 3 there is \(K_1=K_1(R)\ge1\) with \(\|\mathcal I[\mathsf S[g,z,0]]\|_{\mathbb W_{\tau_0}}\le K_1\), and for small \(\delta\) the map \(w\mapsto\mathcal I[\mathsf S[g,z,w]]\) has a derivative with norm \(\le\frac12\) in the ball \(\|w\|_{\mathbb W_{\tau_0}}<3K_1\). It maps the ball \(\|w\|_{\mathbb W_{\tau_0}}\le2K_1\) into itself. So it has exactly one fixed point \(w=w[z^*]\) in this ball, and no other fixed point with \(\|w\|_{\mathbb W_{\tau_0}}<3K_1\). By the implicit function theorem \(w[z^*]\) is a real-analytic function of \(z^*\in\mathcal P_M^R\). With \(\mathsf J(g,z,w):=\mathcal I[\mathsf S[g,z,w]]\) its derivative is \((1-\partial_w\mathsf J)^{-1}\big(\partial_g\mathsf J\,\mathfrak T^{-1}+\partial_z\mathsf J\,Dz[z^*]\big)\), and this is \(\le C(R)\).

(i) By [S2, Section 6.1] \(\eta:=\zeta+\varpi+w=U(\tau)\mathcal Wg+\zeta_r+w\in C([\tau_0,\infty);X_M)\) solves (5). Let \(u\) be the solution of (1) with \((u-S)^\sharp=\eta\). (29) follows from the bounds before [S2, Lemma 6.2] and (6.10) there. The estimates (i)–(iv) in the proof of part 1 of [S2, Theorem B] (Section 7.2) are linear in \((\varpi,w)\) and hold for \(\lambda\le\frac12\); in the last one \(\kappa\) is replaced by \(\kappa_1\ge\kappa\). They give \(\|u(t)-S(t)-z(t)\|_{X_q}\le C(R)|t|\) for \(-\delta\le t<0\) (\(q=\frac M2-1\)). Since \(z(t)\to z^*\) in \(X_M\), \(\|z(t)\|_{X_M}\le C(R)\) and \(q\ge3\), the other statements in (i) follow.

(ii) \(\mathfrak f:=\mathcal W\mathfrak T^{-1}\) is an isomorphism of \(\mathcal P_M\) onto \(Y_0=\mathcal W(\mathbb F_M)\) [S2, Proposition 4.3], and \(U(-\tau_0)\eta(\tau_0)=\mathcal Wg+\mathcal E(z^*)\), \(\mathcal E(z^*):=U(-\tau_0)w(\tau_0)+U(-\tau_0)\zeta_r(\tau_0)\). We show

\[ \|U(-\tau_0)w(\tau_0)\|_{X_M}\le CT_0^{-1/2}\|w\|_{\mathbb W_{\tau_0}},\qquad\|U(-\tau_0)\zeta_r(\tau_0)\|_{X_M}\le CT_0^{-1/2}\prod_{i=1}^3\|z_i\|_{\mathcal Z_\delta}, \tag{32}\]

the first one for all \(w\in\mathbb W_{\tau_0}\), and the second one for the trilinear form \((z_1,z_2,z_3)\mapsto\zeta_r\). As both expressions are multilinear, and \(w[z^*]\), \(z[z^*]\) are real-analytic with bounded derivatives, (32) implies (30).

*First estimate in (32).* \(|U(-\tau_0)P_0w(\tau_0)|\le CT_0^{3-\kappa_1}\|w\|\le CT_0^{-2}\|w\|\). Let \(v(\sigma):=U(\sigma-\tau_0)P_cw(\tau_0)\), \(0\le\sigma\le\tau_0\), and \(M_1:=\sup_\sigma\||y|^Mv(\sigma)\|_{L^2}\). By [S2, Lemma 1.6] \(\|v(\sigma)\|_{H^M}\le CT_0^{-M-\frac12}\|w\|\), and by [S2, (6.8)] with \(G=0\)

\[ M_1\le T_0^{-\frac12}\|w\|+CT_0\Big(M_1^{1-\frac1M}\big(T_0^{-M-\frac12}\|w\|\big)^{\frac1M}+T_0^{-M-\frac12}\|w\|\Big)\le CT_0^{-\frac12}\|w\|+CM_1^{1-\frac1M}\big(T_0^{-\frac12}\|w\|\big)^{\frac1M} . \]

So \(M_1\le CT_0^{-1/2}\|w\|\), and with \(\sigma=0\) the first estimate follows. (This is the step "the limit \(\tau_1\to\infty\)" in the proof of [S2, Lemma 6.1].)

*Second estimate in (32).* We write it for \(z_1=z_2=z_3=z\), \(\|z\|_{\mathcal Z_\delta}=1\); the proof for the trilinear form is the same. Let \(\vartheta(s):=U_0(s-\tau_0)\zeta_r(\tau_0)\), \(0\le s\le\tau_0\). By [S2, Section 5.2] \(\vartheta=\zeta[Z]\) with the solution \(Z(t):=e^{i(t+\delta)\Delta}z_r(-\delta)\) of the free equation, that is, with \(G=|z|^2z\),

\[ Z(-\lambda)=i\int_0^{-\delta}e^{i(-\lambda-t')\Delta}G(t')\,dt',\qquad\delta\le\lambda\le1 . \]

So \(\|Z(-\lambda)\|_{X_M}\le C\delta\), and in particular \(\|\vartheta(0)\|_{X_M}\le C\delta\). *Local decay:* \(\|\mathsf e\vartheta(s)\|_{H^M}\le C\delta\langle s\rangle^{-M}\) for \(0\le s\le\tau_0\). For \(s\le1\) this is clear. For \(s\ge1\), \(\lambda=(1+s)^{-1}\le\frac12\), the points \(t'\in[-\delta,0]\) satisfy \(-\lambda\le t'\le0\) and \(|-\lambda-t'|\le\lambda\). So by the claim in the proof of [S2, Lemma 5.4] \(|\nabla^bZ(-\lambda,x)|\le C\delta\lambda^{M-1-b}\) for \(b\le M-2\), \(|x|\le\frac14\sqrt\lambda\). As in the last step of that proof (now the interval of integration has the length \(\delta\) in place of \(\lambda\), so that \(\|Z(-\lambda)\|_{H^M}\le C\delta\) and \(\|\nabla_y^M[Z(-\lambda,\lambda y)]\|_{L^2_y}=\lambda^{M-1}\|\nabla^MZ(-\lambda)\|_{L^2}\le C\delta\lambda^{M-1}\)), \(\|e^{-\langle y\rangle/16}Z(-\lambda,\lambda\,\cdot)\|_{H^M}\le C\delta\lambda^{M-1}\), and \(\|\mathsf e\vartheta(s)\|_{H^M}\le C\delta\lambda^M\).

By \(\frac d{ds}U(-s)\vartheta(s)=-U(-s)i\mathsf V\vartheta(s)\)

\[ U(-\tau_0)\zeta_r(\tau_0)=\vartheta(0)-\int_0^{\tau_0}U(-s)\,i\mathsf V\vartheta(s)\,ds . \]

The \(N_0\)-part of the integral is \(\le C\int_0^\infty\langle s\rangle^3\delta\langle s\rangle^{-M}ds\le C\delta\). Let \(v(\sigma):=-\int_\sigma^{\tau_0}U(\sigma-s)P_ci\mathsf V\vartheta(s)ds\), \(0\le\sigma\le\tau_0\); we need \(v(0)\). By [S2, (2.8)], applied to \(i\mathsf V\vartheta\) extended by \(0\) to \(s>\tau_0\), \(\|v(\sigma)\|_{H^M}\le C\big(\int_\sigma^{\tau_0}\|\mathsf e\vartheta\|_{H^M}^2ds\big)^{1/2}\le C\delta\langle\sigma\rangle^{-M+\frac12}\). We have \(v(\tau_0)=0\), \(\partial_\sigma v=Av+P_ci\mathsf V\vartheta\) and \(\||y|^MP_ci\mathsf V\vartheta(\sigma)\|_{L^2}\le C\|\mathsf e\vartheta(\sigma)\|_{L^2}\le C\delta\langle\sigma\rangle^{-M}\), so by [S2, (6.7)] and the first inequality in [S2, (6.8)], with \(G=P_ci\mathsf V\vartheta\), \(M_1:=\sup_\sigma\||y|^Mv(\sigma)\|_{L^2}\) satisfies

\[ M_1\le C\int_0^{\tau_0}\Big(M_1^{1-\frac1M}\big(\delta\langle s\rangle^{-M+\frac12}\big)^{\frac1M}+\delta\langle s\rangle^{-M+\frac12}\Big)ds\le CM_1^{1-\frac1M}\big(\delta T_0^{\frac12}\big)^{\frac1M}+C\delta . \]

So \(M_1\le C\delta T_0^{1/2}\le CT_0^{-1/2}\). This proves (32).

(iii) For every \(\tau\ge\tau_0\) \(\eta(\tau)\in X_M\) is a real-analytic function of \(z^*\in\mathcal P_M^R\), because \(z\mapsto\zeta_r(\tau)\) and \(w\mapsto w(\tau)\) are continuous polynomial maps of \(\mathcal Z_\delta\) and \(\mathbb W_{\tau_0}\) into \(X_M\). We have \(V^\sharp(\tau)=D_{z^*}\eta(\tau)h=U(\tau)\mathcal W\mathfrak T^{-1}h+\zeta_r'(\tau)+w'(\tau)\), where \(w'=Dw[z^*]h\in\mathbb W_{\tau_0}\), and \(\zeta_r'\) is a sum of three values of the trilinear form in Step 1 with the arguments \(z,z,Dz[z^*]h\). \(P_0\) commutes with \(U(\tau)\) and vanishes on \(Y_0\), so the first term does not contribute. By [S2, Lemma 5.4] \(|P_0\zeta_r'(\tau)|\le C\|\mathsf e\zeta_r'(\tau)\|_{L^2}=O(T^{-M-1})\), and \(|P_0w'(\tau)|=O(T^{-\kappa_1})\). \(\square\)

### 5.3 Proof of Theorem F

**(a)** Let \(z^*\in\mathcal P_M^R\) and \(u=u[z^*]\) as in Proposition 6, \(z=z[z^*]\), with \(\delta\le\delta_0(R)\) so small that \(z\) exists on \([-\delta,0]\). By Section 1.1 \(\|z(t)\|_{X_M}\le C(R)\). So by Proposition 6(i) the assumptions of Lemma 1 are satisfied with numbers \(K\), \(a\) which depend only on \(R\), and we get the first estimate in (27); the second one is clear. In particular \(u\) is of Bourgain–Wang type with the regular part \(z^*\). Let \(\tilde u\) be another solution of this type with the same \(z^*\). The proof of Theorem C(b) uses only large \(\tau\), (N4), the bounds (29) for \(\eta_1=(u-S)^\sharp\), (27) and (9). It shows \(\tilde u=u\) near \(t=0\), and so \(\tilde u=u\) where both are defined. In particular \(\tilde u(t)\in X_M\) for \(t<0\) near \(0\), and by persistence of regularity (Section 1.1) \(\tilde u(t)\in X_M\) depends continuously on \(t\) in the whole interval on which \(\tilde u\) is defined.

**(b)** By persistence of regularity \(u\in C([t_1,0);X_N)\), and \(X_N\subset X_M\). Let \(\delta\le\min(\delta_0(R),|t_1|)\) be as in (a), for the given \(R\). By (a) \(u=u[z_0^*]\) on \([-\delta,0)\). For \(k\) in a small open ball \(\mathcal V_M\subset X_M\) with the centre \(u(t_1)\) the solution of (1) with the value \(k\) at \(t_1\) exists in \(C([t_1,-\delta];X_M)\); let \(\Phi(k)\) be its value at \(-\delta\). Since the nonlinearity is a polynomial in \(u,\bar u\), and since one can also solve from \(-\delta\) to \(t_1\), \(\Phi\) is a real-analytic diffeomorphism of \(\mathcal V_M\) onto an open neighbourhood of \(u(-\delta)\), if \(\mathcal V_M\) is small.

Let \(k\in\mathcal V_M\). The solution \(\tilde u\) with \(\tilde u(t_1)=k\) exists on \([t_1,0)\) and is of Bourgain–Wang type with a regular part \(z^*\in\mathcal P_M^R\) if and only if \(\Phi(k)=\Theta_\delta(z^*)\): "only if" by (a), and if \(\Phi(k)=\Theta_\delta(z^*)\), then \(u[z^*]\) continues \(\tilde u\). By Proposition 6(ii) the set of these \(k\) is \(\{k\in\mathcal V_M:\Phi(k)\in V_1,\ \Lambda_1(\Phi(k))=0\}\). If the ball \(\mathcal V_M\) is small enough, then \(\Phi(\mathcal V_M)\subset V_1\), because \(\Phi(u(t_1))=\Theta_\delta(z_0^*)\in V_1\), and with \(\Lambda_2:=\Lambda_1\circ\Phi:\mathcal V_M\to Z_0\)

\[ \mathcal A_M:=\{k\in\mathcal V_M:\Lambda_2(k)=0\} \tag{33}\]

is the set of all \(k\in\mathcal V_M\) for which \(\tilde u\) exists on \([t_1,0)\) and is of Bourgain–Wang type with a regular part \(z^*\in\mathcal P_M^R\). On \(\mathcal A_M\) we have \(z^*=\mathsf Z_1(\Phi(k))\), and \(\mathsf Z_1\circ\Phi:\mathcal V_M\to\mathcal P_M\) is real-analytic with the value \(z_0^*\) at \(u(t_1)\). \(\Lambda_2\) is real-analytic, and \(D\Lambda_2(k)\) is surjective for all \(k\in\mathcal V_M\). Let \(\mathcal V:=\mathcal V_M\cap X_N\) (or a smaller open neighbourhood). As in the proof of Proposition 2, \(D\Lambda_2(k)X_N=Z_0\) for \(k\in\mathcal V\), since \(X_N\) is dense in \(X_M\). So \(\mathcal A=\mathcal A_M\cap\mathcal V\) is a real-analytic submanifold of \(X_N\) of codimension \(\dim Z_0=c\).

**(c)** Let \(\mathsf D_i\), \(1\le i\le2d+3\), be the operators \(i\), \(\frac d2+x\cdot\nabla\), \(-\partial_l\), \(ix_l\), \(i|x|^2\), so that \(\partial_{p_i}\mathsf G_pk|_{p=p_0}=\mathsf D_ik\). As \(p(T)\to p_0\) for \(p\to p_0\), there are a neighbourhood \(\mathsf P'\subset\mathsf P_{t_1}\) of \(p_0\) and a number \(C_{\mathsf G}\ge1\), which depend only on \(t_1\) and \(M\), such that \(\|\mathsf G_{p(T)}^{-1}\|_{\mathcal L(X_M)}\le C_{\mathsf G}\) for \(p\in\mathsf P'\). Let \(\mathcal V_M\), \(\Lambda_2\), \(\mathcal A_M\) be as in (33), but for \(R':=C_{\mathsf G}R\) in place of \(R\) (and with a number \(\delta\) that belongs to \(R'\)).

*Step 1: transversality. The \(2d+3\) vectors \(D\Lambda_2(u(t_1))\,\mathsf D_iu(t_1)\in Z_0\) are linearly independent.* Let \(\phi:=\sum_i\gamma_i\mathsf D_iu(t_1)\ (\in X_{N-2}\subset X_M)\), \(\gamma=(\theta,\mu_1,a,w,\beta)\in\mathbb R^{2d+3}\), and \(D\Lambda_2(u(t_1))\phi=0\). We have to show \(\gamma=0\).

For \(t\in[t_1,0)\) let \(V(t)\in X_M\) be the derivative at \(u(t_1)\) in the direction \(\phi\) of the map which takes the value of a solution at \(t_1\) to its value at \(t\). By assumption \(D\Lambda_1(u(-\delta))V(-\delta)=0\). So by Proposition 6(ii) there is \(h\in\mathcal P_M\) with \(V(-\delta)=D\Theta_\delta(z_0^*)h\), and applying the derivative of the flow from \(-\delta\) to \(t\) we get \(V(t)=D_{z^*}u[z_0^*](t)h\) for \(-\delta\le t<0\). By Proposition 6(iii)

\[ P_0V^\sharp(\tau)\to0\qquad(\tau\to\infty). \tag{34}\]

On the other hand let \(p_\epsilon:=p_0+\epsilon\gamma\). By Lemma 3 \(\epsilon\mapsto\mathsf G_{p_\epsilon}u(t_1)\in X_M\) is \(C^1\) with the derivative \(\phi\) at \(\epsilon=0\). By Lemma 4(i) (for \(t_1\) in place of \(-1\)) the solution with this initial value is \(\mathsf G_{p_\epsilon(t)}u(t'_\epsilon)\), where \(p_\epsilon(t)\), \(t'_\epsilon\) belong to \(p_\epsilon\). Hence for \(t_1\le t<0\)

\[ V(t)=\frac d{d\epsilon}\Big|_{\epsilon=0}\mathsf G_{p_\epsilon(t)}u(t'_\epsilon)=\mathsf L_tu(t),\qquad\mathsf L_t:=\sum_i\gamma_i(t)\,\mathsf D_i+\sigma(t)\,\partial_t, \tag{35}\]

\[ (\gamma_i(t))=(\theta,\ \mu_1-4\beta s,\ a+2sw,\ w,\ \beta),\qquad\sigma(t)=2\mu_1s-4\beta s^2,\qquad s=t-t_1 . \]

Here we write \(\mathsf G_{p_\epsilon(t)}u(t'_\epsilon)-u(t)=(\mathsf G_{p_\epsilon(t)}-1)u(t)+\mathsf G_{p_\epsilon(t)}(u(t'_\epsilon)-u(t))\). The first term is treated with Lemma 3. In the second one \(\epsilon^{-1}(u(t'_\epsilon)-u(t))\to\sigma(t)\partial_tu(t)\) in \(X_{N-2}\), because \(u\in C^1([t_1,0);X_{N-2})\) by (1), and \(\mathsf G_{p_\epsilon(t)}\to1\) strongly on \(X_{N-2}\). As \(N-2\ge M\), these are also limits in \(X_M\). We insert \(u=S+f\), \(f:=u-S\).

*The part of \(S\).* (35) holds for \(S\) in place of \(u\), too. So \(\mathsf L_tS(t)\) is the derivative with respect to \(\epsilon\) of a family of solutions of (1) which is equal to \(S\) for \(\epsilon=0\), and by (5) \((\mathsf L_tS)^\sharp\) is a solution of \(\partial_\tau\phi=A\phi\), because \(F\) has no linear terms. At \(t=t_1\), \(\tau=\tau_1:=\frac1L-1\), its value is \(e:=\sum_i\gamma_i(\mathsf D_iS(t_1))^\sharp\), and the functions \((\mathsf D_iS(t_1))^\sharp\) are

\[ iQ,\qquad Q_1-\tfrac{iL}2|y|^2Q,\qquad-\tfrac1L\partial_lQ+\tfrac i2y_lQ,\qquad iLy_lQ,\qquad iL^2|y|^2Q . \]

They are linearly independent elements of \(N_0\), see (8). So \((\mathsf L_tS)^\sharp(\tau)=U(\tau-\tau_1)e\), and since \(A\) is nilpotent on \(N_0\), this is a polynomial in \(\tau\) with values in \(N_0\) which is equal to \(e\) at \(\tau=\tau_1\).

*The part of \(f\).* We show \(P_0(\mathsf L_tf)^\sharp(\tau)\to0\). By the formula for \(P_0\) in the notes ([S1, (2.10)], [S2, (1.12)]) it is enough to show \(\omega((\mathsf L_tf)^\sharp,m)\to0\) for every \(m\in N_0\), where \(\omega(f_1,f_2)=\mathrm{Im}\int f_1\overline{f_2}\). Let \(m_t\) be the function with \((m_t)^\sharp=m\) at the time \(t\), that is, \(m_t(x)=e^{i+i\tau}|t|^{-d/2}m(y)e^{-i|t||y|^2/4}\), \(y=x/|t|\). By (4) \(\omega((\mathsf L_tf)^\sharp,m)=\omega(\mathsf L_tf,m_t)\). Since \(m\) and its derivatives are \(O(e^{-|y|/2})\), \(|\nabla_x^{b'}m_t(x)|\le C|t|^{-b'-\frac d2}\langle y\rangle^{b'}e^{-|y|/2}\) for \(b'\le2\), \(-\delta\le t<0\). With \(\eta=f^\sharp\), \(|f(t,x)|=|t|^{-d/2}|\eta(\tau,y)|\), we get for \(a',b'\le2\)

\[ \int|x|^{a'}|f(t,x)|\,|\nabla_x^{b'}m_t(x)|\,dx\le C|t|^{a'-b'}\int\langle y\rangle^{4}e^{-|y|/2}|\eta(\tau,y)|\,dy\le C|t|^{-2}\|e^{-|y|/4}\eta(\tau)\|_{L^\infty} . \tag{36}\]

In \(\omega(\mathsf D_if,m_t)\) we move the derivatives to \(m_t\); so \(|\omega(\mathsf D_if,m_t)|\) is bounded by the right side of (36). By (1) \(\partial_tf=i\Delta f+i(|u|^{4/d}u-|S|^{4/d}S)\), and \(\big||u|^{4/d}u-|S|^{4/d}S\big|\le C(|S|^{4/d}+|f|^{4/d})|f|\le C(R)|t|^{-2}|f|\), because \(|S|\) and \(|f|\) are \(\le C(R)|t|^{-d/2}\). Here we use (36) with \(a'=b'=0\), where the power \(|t|^{a'-b'}\) in the middle is \(1\). So \(|\omega(\partial_tf,m_t)|\le C(R)|t|^{-2}\|e^{-|y|/4}\eta(\tau)\|_{L^\infty}\). The coefficients of \(\mathsf L_t\) are bounded. By (29) \(|\omega((\mathsf L_tf)^\sharp,m)|\le C|t|^{-2}\langle\tau\rangle^{-\kappa}\to0\), since \(\kappa>2\).

Together with (34) \(U(\tau-\tau_1)e=P_0(\mathsf L_tS)^\sharp=P_0V^\sharp-P_0(\mathsf L_tf)^\sharp\to0\) for \(\tau\to\infty\). A polynomial which tends to \(0\) is \(0\). So \(e=0\) and \(\gamma=0\).

*Step 2: the manifold.* For \((p,k)\) near \((p_0,u(t_1))\) in \(\mathbb R^{2d+3}\times X_N\) let \(H(p,k):=\Lambda_2(\mathsf G_p^{-1}k)\in Z_0\). By Lemma 3 \(H\) is \(C^j\), \(H(p_0,u(t_1))=0\), and \(\partial_{p_i}H(p_0,u(t_1))=-D\Lambda_2(u(t_1))\mathsf D_iu(t_1)\). By Step 1 these vectors are linearly independent, and \(D\Lambda_2(u(t_1))X_N=Z_0\). Now the part "Elimination of \(p\)" in the proof of Theorem D applies word for word, with \(\Lambda_2\), \(D\Lambda_2(u(t_1))\), \(\mathcal V_M\), \(u(t_1)\), \(\mathcal A_M\) in place of \(\Lambda'\), \(\ell\), \(V'\), \(S(-1)\), \(\mathcal M\), and with the span of the vectors \(D\Lambda_2(u(t_1))\mathsf D_iu(t_1)\) as \(E'\); \(P\) is chosen as a subset of \(\mathsf P'\). So there are open neighbourhoods \(P\) of \(p_0\) and \(\mathcal V_0\) of \(u(t_1)\) in \(X_N\) and a \(C^j\) map \(\mathsf p:\mathcal V_0\to P\) such that for every open \(\mathcal V\subset\mathcal V_0\) with \(u(t_1)\in\mathcal V\) the set \(\mathcal V\cap\bigcup_{p\in P}\mathsf G_p\mathcal A_M\) is a \(C^j\) submanifold of \(X_N\) of codimension \(c-(2d+3)\), and for \(k\) in this set \(p=\mathsf p(k)\) is the only \(p\in P\) with \(k\in\mathsf G_p\mathcal A_M\).

*Step 3: this is the set \(\mathcal B_u\).* Let \(\varepsilon>0\) be small; how small, depends on \(P\), \(\mathcal V_M\) and \(u\). Let \(k\in\mathcal V\) have the property in (c) with \(p\), \(\tilde z^*\). As in Step 1 of the proof of Theorem E, \(\tilde u(t)=\mathsf G_{p(t)}u'(t')\) with a solution \(u'\) on \([t_1,0)\), \(u'(t_1)=\mathsf G_p^{-1}k\), and \(u'\) is of Bourgain–Wang type with the regular part \(z^*:=\mathsf G_{p(T)}^{-1}\tilde z^*\in\mathcal P_M\), \(\|z^*\|_{X_M}<C_{\mathsf G}R=R'\). (The solution \(\mathsf G_{p(t)}z[z^*](t')\) is defined for \(t\) near \(T\), and it is equal to \(\tilde z\).) If \(\varepsilon\) and \(\mathcal V\) are small, then \(p\in P\) and \(\mathsf G_p^{-1}k\in\mathcal V_M\). So \(\mathsf G_p^{-1}k\in\mathcal A_M\).

Conversely, let \(k\in\mathcal V\), \(p\in P\), \(k':=\mathsf G_p^{-1}k\in\mathcal A_M\). Then \(p=\mathsf p(k)\). Let \(u'\) be the solution with \(u'(t_1)=k'\), \(z^*\) its regular part, \(\tilde z^*:=\mathsf G_{p(T)}z^*\in\mathcal P_M(x_0)\). If \(k\to u(t_1)\) in \(X_N\), then \(p\to p_0\), \(k'\to u(t_1)\) in \(X_M\), and \(z^*\to z_0^*\), \(\tilde z^*\to z_0^*\) in \(X_M\) by (b). So if \(\mathcal V\) is small (depending on \(\varepsilon\)), then \(|p-p_0|<\varepsilon\) and \(\|\tilde z^*\|_{X_M}<R\), since \(\|z_0^*\|_{X_M}<R\). By Lemma 4(i) \(\tilde u(t)=\mathsf G_{p(t)}u'(t')\), and (28) follows from (27) for \(u'\), with \(\varrho=b\). So \(k\) has the property in (c).

Therefore \(\mathcal B_u=\mathcal V\cap\bigcup_{p\in P}\mathsf G_p\mathcal A_M\). The uniqueness of \(p\), and the regularity of \(p=\mathsf p(k)\), are in Step 2; \(\tilde z^*=\mathsf G_{p(T)}z^*(\mathsf G_p^{-1}k)\) is determined by \(k\) and continuous. \(\square\)

### 5.4 All solutions of this type: the regular part as parameter

**Corollary 7.** *Let \(d\in\{1,2\}\), let \(M\ge10\) be even and \(t_1<0\). Let \(\mathcal D\) be the set of all \(z^*\in\mathcal P_M\) for which there is a solution \(u\) of Bourgain–Wang type on \([t_1,0)\) with the regular part \(z^*\), and let \(\Theta(z^*):=u(t_1)\) for this solution; by Theorem F(a) it is unique, and \(\Theta(z^*)\in X_M\). Then \(\mathcal D\) is an open subset of \(\mathcal P_M\), \(0\in\mathcal D\), and \(\Theta:\mathcal D\to X_M\) is injective and real-analytic. For \(R>0\) let \(\mathcal D_R:=\{z^*\in\mathcal D:\|z^*\|_{X_M}<R\}\). So \(\Theta(\mathcal D_R)\) is the set of all \(k\in L^2(\mathbb R^d)\) for which the solution \(\tilde u\) of (1) with \(\tilde u(t_1)=k\) exists on \([t_1,0)\) and is of Bourgain–Wang type with a regular part \(z^*\in\mathcal P_M\), \(\|z^*\|_{X_M}<R\). This set is a real-analytic submanifold of \(X_M\) of codimension \(c\), and \(\Theta:\mathcal D_R\to\Theta(\mathcal D_R)\) is a real-analytic diffeomorphism.*

*Proof.* \(u(t_1)\) determines \(u\), and \(u\) determines \(z^*\); so \(\Theta\) is injective. For \(z^*=0\) we have \(u=S\).

*\(\mathcal D\) is open and \(\Theta\) is real-analytic.* Let \(z_0^*\in\mathcal D_R\), and let \(\delta\), \(\mathcal V_M\), \(\Phi\) be as in the proof of Theorem F(b) for \(N=M\) and this \(R\). \(\Phi(\mathcal V_M)\) is a neighbourhood of \(\Phi(\Theta(z_0^*))=\Theta_\delta(z_0^*)\), and \(\Theta_\delta\) is continuous. So for \(z^*\in\mathcal P_M\) near \(z_0^*\) the solution with the value \(\Phi^{-1}(\Theta_\delta(z^*))\) at \(t_1\) is in \(C([t_1,-\delta];X_M)\), and \(u[z^*]\) continues it. Hence \(z^*\in\mathcal D\) and \(\Theta(z^*)=\Phi^{-1}(\Theta_\delta(z^*))\).

*The image.* Let \(k_0=\Theta(z_0^*)\), \(z_0^*\in\mathcal D_R\). By Theorem F(b) with \(N=M\) and this \(R\) there is an open neighbourhood \(\mathcal V\) of \(k_0\) in \(X_M\) such that \(\Theta(\mathcal D_R)\cap\mathcal V\) is a real-analytic submanifold of codimension \(c\), on which \(\Theta^{-1}\) is the restriction of a real-analytic map \(\mathcal V\to\mathcal P_M\). As \(k_0\in\Theta(\mathcal D_R)\) is arbitrary, this proves the last statement. \(\square\)

So the solutions of this type on \([t_1,0)\), regular parts of any size included, are parametrised by their regular parts, and for every \(R\) the data with \(\|z^*\|_{X_M}<R\) form a submanifold of codimension \(c\). For the union \(\Theta(\mathcal D)\) of these submanifolds this is not claimed: we do not know whether data with larger and larger regular parts can accumulate at a point of \(\Theta(\mathcal D)\).

### 5.5 Radial data

Let \(K=O(d)\) act on functions by \((\mathsf sf)(x)=f(\mathsf s^{-1}x)\), \(\mathsf s\in K\); for \(d=1\) this is the reflection. For a space \(W\) on which \(K\) acts let \(W^K\) be the subspace of the fixed vectors. So \(X_n^K\) consists of the radial functions in \(X_n\) (\(d=2\)) or of the even ones (\(d=1\)). In the proof below and in the remarks on it *radial* means *even* if \(d=1\).

**Proposition 8.** *Let \(u\), \(z_0^*\), \(N\) and \(j\) be as in Theorem F(c), and let \(u(t_1)\in X_N^K\). For every \(R>\|z_0^*\|_{X_M}\) and every sufficiently small \(\varepsilon>0\) there is an open neighbourhood \(\mathcal V'\) of \(u(t_1)\) in \(X_N^K\) such that the set of all \(k\in\mathcal V'\) with the property in Theorem F(c) is a \(C^j\) submanifold of \(X_N^K\) of codimension \(M+1\).*

For \(M=10\) this is \(11\), for even data on the line and for radial data in the plane. Again it is the number of the flatness conditions plus one: for \(z^*\in X_M^K\) the Taylor polynomial at \(0\) is a polynomial in \(|x|^2\), so the flatness consists of \(\frac M2\) complex conditions, one for every even order \(\le M-2\). For \(u=S\), \(t_1=-1\) and small \(R\) this is the version of Theorem E for radial data. By the uniqueness of \(p\) the parameters \(a\), \(w\) of a radial datum are \(0\); so the blow-up point is \(0\), and only the blow-up time, the scaling and the phase are free.

*Proof.* \(K\) acts on \(X_N\) and \(X_M\) by linear isometries, and the action is strongly continuous. We shall use averages with respect to the Haar measure of \(K\) (total mass \(1\)). For closed \(K\)-invariant subspaces \(W_2\subset W_1\) with \(\dim W_1/W_2<\infty\) they give \((W_1/W_2)^K=W_1^K/W_2^K\). If \(\Pi\) is a bounded projection onto a \(K\)-invariant closed subspace, the average of \(\mathsf s\Pi\mathsf s^{-1}\), \(\mathsf s\in K\), is a bounded projection onto the same subspace which commutes with \(K\).

*Step 1: the submanifold.* Let \(k_0:=u(t_1)\). By uniqueness \(u(t)\) is radial for all \(t\); so \(z_0^*\) is radial. Let \(\mathcal V\) in Theorem F(c) be an open ball with the centre \(k_0\). Then \(\mathcal B_u\) is \(K\)-invariant: as in the proof of Theorem E, part 2, \(\mathsf s\in K\) maps a solution with (28), \(p\), \(\tilde z^*\) to a solution with (28), \(p'=(\theta,\mu,\mathsf sa,\mathsf sw,\beta)\), \(\mathsf s\tilde z^*\), and \(\|\mathsf s\tilde z^*\|_{X_M}=\|\tilde z^*\|_{X_M}\). Let \(T\subset X_N\) be the tangent space of \(\mathcal B_u\) at \(k_0\) (in this proof \(T\) is not the blow-up time). It is closed, \(K\)-invariant and of finite codimension. Let \(\pi_T\) be a bounded projection of \(X_N\) onto \(T\) which commutes with \(K\), and \(C_T:=\ker\pi_T\). By the implicit function theorem there are balls \(T_r\subset T\) and \(B'\subset C_T\) with the centre \(0\) and a \(C^j\) map \(g:T_r\to B'\) such that for \(f\in T_r\), \(v\in B'\) we have \(k_0+f+v\in\mathcal B_u\) if and only if \(v=g(f)\). Since \(\mathcal B_u\) is \(K\)-invariant, \(g(\mathsf sf)=\mathsf sg(f)\) for \(\mathsf s\in K\). So \(k_0+f+v\), \(f\in T_r\), \(v\in B'\), is a radial element of \(\mathcal B_u\) if and only if \(f\in T^K\) and \(v=g(f)\), and then \(v\in C_T^K\). As \(X_N^K=T^K\oplus C_T^K\), the radial elements of \(\mathcal B_u\) near \(k_0\) form a \(C^j\) submanifold of \(X_N^K\) of codimension \(\dim C_T^K=\dim(X_N/T)^K\).

*Step 2: \(\dim(X_N/T)^K=\dim(X_M/T_M)^K-3\), where \(T_M:=\ker D\Lambda_2(k_0)\subset X_M\).* In this step and in Step 3 \(\mathcal V_M\), \(\Phi\), \(\Lambda_2\), \(\mathcal A_M\), \(R'\ge R\) and \(\delta\) (which belongs to \(R'\)) are as in the proof of Theorem F(c), and \(\mathcal V_M\) is an open ball with the centre \(k_0\). Then \(\mathcal A_M\) is \(K\)-invariant, as in Step 1, and \(T_M\), its tangent space at \(k_0\), is \(K\)-invariant. Let \(E_u\) be the span of the \(2d+3\) vectors \(\mathsf D_ik_0\). By Steps 1 and 2 in the proof of Theorem F(c) they are linearly independent, \(E_u\cap T_M=\{0\}\), and \(T=X_N\cap(T_M\oplus E_u)\). As \(X_N\) is dense in \(X_M\), \(X_N/T\) and \(X_M/(T_M\oplus E_u)\) are isomorphic, and the isomorphism commutes with \(K\). We have \(\mathsf s\,\partial_{a}k_0=\partial_{\mathsf sa}k_0\) for the derivative \(\partial_a=\sum_la_l\partial_l\), and \(\mathsf s\,(a\cdot x)k_0=(\mathsf sa\cdot x)k_0\). So \(E_u^K\) is the span of \(ik_0\), \((\frac d2+x\cdot\nabla)k_0\) and \(i|x|^2k_0\), and \(\dim E_u^K=3\).

*Step 3: \(\dim(X_M/T_M)^K=\dim(X_M/Y_0)^K\).* For \(z^*\in\mathcal P_M^R\) let \(\mathsf R(z^*)\) be the range of \(D\Theta_\delta(z^*)\). By uniqueness \(\Theta_\delta(\mathsf sz^*)=\mathsf s\Theta_\delta(z^*)\), and the flow commutes with \(K\). So \(\mathsf R(z^*)\) is \(K\)-invariant for radial \(z^*\). As \(\Lambda_2=\Lambda_1\circ\Phi\), Proposition 6(ii) shows that \(D\Phi(k_0)\) maps \(T_M\) onto \(\mathsf R(z_0^*)\); so it induces an isomorphism of \(X_M/T_M\) onto \(X_M/\mathsf R(z_0^*)\), which commutes with \(K\). With the notation in the reduction after Proposition 6, \(\mathsf R(z^*)\) is the range of \(\mathcal C_\delta U(\tau_0)(1+D\mathcal E_1(\mathfrak fz^*))\) on \(Y_0\), and

\[ \Pi_{z^*}:=\mathcal C_\delta U(\tau_0)\,(1+D\mathcal E_1(f))\,D\beta(f)^{-1}\pi\,\big(\mathcal C_\delta U(\tau_0)\big)^{-1},\qquad f=\mathfrak fz^*, \]

is a bounded projection onto \(\mathsf R(z^*)\) which is continuous in \(z^*\) with respect to the operator norm. For \(z^*=rz_0^*\), \(0\le r\le1\), let \(\overline\Pi_r\) be the average of \(\mathsf s\Pi_{z^*}\mathsf s^{-1}\) over \(\mathsf s\in K\). The restrictions of \(1-\overline\Pi_r\) to \(X_M^K\) are projections of the finite rank \(\dim(X_M/\mathsf R(rz_0^*))^K\), and they are continuous in \(r\); so this rank does not depend on \(r\). For small \(z^*\) the solutions \(u[z^*]\) have their data at \(t=-1\) in \(\mathcal M\), near \(S(-1)\), by Theorem C(a), the uniqueness in Theorem F(a) and (N2). So \(\mathsf R(0)\) is contained in the image of the tangent space \(\mathcal CY_0\) of \(\mathcal M\) at \(S(-1)\) under the derivative of the flow from \(-1\) to \(-\delta\), which is an isomorphism of \(X_M\) and commutes with \(K\), as \(\mathcal C\) does. Both spaces have the codimension \(c\) (Proposition 6(ii)), so they are equal. Therefore \(\dim(X_M/\mathsf R(z_0^*))^K=\dim(X_M/Y_0)^K\). (There is a shorter way to find \(\mathsf R(0)\), which needs neither Theorem C(a) nor (N2) nor the flow from \(-1\) to \(-\delta\): the map \(\mathcal E\) in (30) has no terms of first order in \(z^*\). In the notation of the proof of Proposition 6: for \(d=1\) \(\mathcal N\) has only terms of degree \(\ge2\) [S1, (4.3)], and \(\mathsf x[0]=0\); for \(d=2\) \(\zeta_r\) is trilinear in \(z\), \(\mathsf S[g,z,w]\) has only terms of degree \(\ge2\) [S2, proof of Proposition 6.3], and \(z[0]=0\), \(w[0]=0\). So \(D\mathcal E(0)=0\) and \(\mathsf R(0)=\mathcal C_\delta U(\tau_0)Y_0\), and \(\mathcal C_\delta U(\tau_0)\) is an isomorphism of \(X_M\) which commutes with \(K\).)

*Step 4: \(\dim(X_M/Y_0)^K=M+4\).* For \(d=2\) this is the remark on radial data in [S2, Section 0.5]. For \(d=1\) the isomorphism \(f\mapsto(P_0f,\mathcal F_+[f],\mathcal F_-[f])\) in [S1, (4.7)] respects the parity, and by [S1, (4.8)] an even function \(f\) is in \(Y_0\) if and only if \(P_0f=0\) and \(\partial_k^j\mathcal F_+[f](0)=0\) for \(j=1,3,\dots,M-1\). The first condition consists of \(4\) real conditions, because \(N_0\) has the four even basis elements \(iQ\), \(Q_1\), \(iy^2Q\), \(\rho\) [S1, Lemma 1.1], and the second one of \(M\) independent real ones. By Steps 1 to 4 the codimension is \(M+4-3=M+1\). \(\square\)

The same proof with \(\{0\}\) in place of \(E_u\) in Step 2 gives the result for fixed parameters: if \(N\ge M\) and \(u(t_1)\in X_N^K\), then the radial elements of the set \(\mathcal A\) in Theorem F(b) form near \(u(t_1)\) a real-analytic submanifold of \(X_N^K\) of codimension \(M+4\). (Near \(S(-1)\) and for \(N=M\) this is noted in [S2, Section 0.5] for \(d=2\) and in [P1, Section 9.2] for \(d=1\).)

### 5.6 Remarks on Theorem F

* *What is not claimed.* Theorem F(b), (c) are local statements. It is not excluded that arbitrarily close to \(u(t_1)\) there are other data with a blow-up of this kind, but with parameters that are not close to those of \(u\), or with larger and larger regular parts. \(\varepsilon\) and \(\mathcal V\) depend on \(u\), \(t_1\), \(M\), \(N\), \(j\) and \(R\), and \(\mathcal V\) depends on \(\varepsilon\).
* *Invariance.* As in the proof of Theorem E, part 2, one sees that \(\mathcal B_u\) is locally invariant under the flow of (1) and under the operators \(\mathsf G_{p'}\) with \(p'\) near \(p_0\). (For the flow use \(S(t)=\mathsf G_{\mathsf q(t)}S(t_1)\), \(\mathsf q(t)=\big(\frac1{|t|}-\frac1L,\frac L{|t|},0,0,\frac14(\frac L{|t|^2}-\frac1{|t|})\big)\), \(L=|t_1|\). Here \(\tilde z\) need not exist on the whole interval \([t_1,T]\), but (28) uses it only near the time \(T\).)
* *What was known.* The solutions for all \(\varphi\in\mathcal P_{B_1}\) are the theorem of Bourgain and Wang. They also note that \(w=w_\varphi\) depends on \(\varphi\) in a Lipschitz way, as a map from \(\mathcal P_{B_1}\) to \(X_B\), where \(B_1\) is large compared with \(B\) [BW, (3.47)]. In Theorem F(a) \(z^*\) and the solution are in the same space \(X_M\); this, and the characterisation of the range of the linear map \(\mathfrak f\) in the notes, make the statements on submanifolds possible.

---

## 6. Remarks

* **What this adds to the notes.** In the notes the codimension is exact for the manifold which is constructed there, but it is not claimed that this manifold contains all data with the same blow-up behaviour. Theorem C says that it does, locally, if the derivatives of order \(\le9\) (\(d=1\)) or \(\le8\) (\(d=2\)), or more of them, are required to vanish; Theorems E and F say the same of the manifolds which one gets if the symmetries are added or if the regular part is not small. So the codimension belongs to the blow-up behaviour (9) or (25) with the prescribed flatness, and not to the method. (It depends on the flatness: for \(z^*\in\mathcal P_{M'}\), \(M'>M\), one gets a smaller set.) This is one way to make precise the remark of Bourgain and Wang [BW, p. 201] that there should be stability near the pseudo-conformal solution if the data are restricted to "appropriate finite codimensional spaces".
* **Only a rate in \(L^2\) is assumed.** In (9), (25) and (28) nothing is said about derivatives of the difference or about its decay in \(x\). That the data belong to \(X_M\) is a conclusion in Theorem C, in Theorem F(a) and in Step 1 of the proof of Theorem E.
* **The flatness is an assumption.** (9) and (25) contain the condition that the regular part is flat at the blow-up point, as in [BW]. (In Theorems C and E it is also small. This is not assumed in [BW], and by Theorem F it is not needed.) Theorem E counts \(2M\) or \(M(M-1)\) conditions for the flatness and *one* more. This is consistent with the conjecture, attributed to G. Perelman for \(d=1\) (see [S1, Section 6.2], [S2, Section 8.1]), that there is a manifold of codimension one of initial data with this blow-up behaviour. **This conjecture is not proved here**, and the theorems say nothing about regular parts that are not flat. (For \(d=1\) solutions with a regular part that is not flat are known: Y. Martel and I. Naumkin constructed solutions with \(u(t)-S(t)\to r^*\) in \(L^2\), where \(r^*(x)=|x|+i\kappa_*x^2\) near \(0\), see [S1, Section 6.5]. The theorem of [KS] has no flatness condition, see the item "Sets of data" below, but it does not describe the regular parts of the solutions.)
* **A condition besides the flatness is necessary.** Let \(u_0\in\mathcal M^{\mathrm{sym}}\). By conservation of mass and (22) \(\|u_0\|_{L^2}^2=\|Q\|_{L^2}^2+\|\tilde z^*\|_{L^2}^2\). So \(\|u_0\|_{L^2}=\|Q\|_{L^2}\) only if \(\tilde z^*=0\), that is, \(\tilde u=\tilde S_p\) by (N2). Data in \(H^1\) with \(\|u_0\|_{L^2}<\|Q\|_{L^2}\), for example \((1-\epsilon)S(-1)\), give global solutions (M. Weinstein, see [S1, Section 6.3]; this follows from the sharp Gagliardo–Nirenberg inequality and the conservation of mass and energy). This does not depend on the flatness: also without it the data with this blow-up behaviour do not fill a neighbourhood of \(S(-1)\). The argument gives only the inequality \(\|u_0\|_{L^2}\ge\|Q\|_{L^2}\); that the additional condition is one equation is proved here only for flat regular parts (Theorem D; for its first order see the end of Section 3.3).
* **Uniqueness was known.** That a solution is determined by its regular part under a condition similar to (9) is known. For \(z^*=0\) no rate is needed: let \(\|u(t)-S(t)\|_{L^2}\to0\) for \(t\to0^-\). Then \(u\) has the mass of \(Q\), and it blows up at the time \(0\), because \(S(t)\) has a constant norm and tends weakly to \(0\), so that \(u(t)\) has no limit in \(L^2\). By the classification of the blow-up solutions with this mass (F. Merle for data in \(H^1\), see [D2, Theorem 4]; B. Dodson [D1, Theorem 5], [D2, Theorem 3] for data in \(L^2\)) \(u\) is a soliton or a symmetric copy of \(S\); the solitons exist for all times, so \(u\) is a copy of \(S\) with the blow-up time \(0\). Since \(|u|-|S|\to0\) in \(L^2\), the scaling, the blow-up point and the velocity are those of \(S\), and since \(u-S\to0\), the phase is the same, too; so \(u=S\). For \(z^*\ne0\) all results that we know need a rate. For \(d=2\), for \(z^*\) of any size which is flat at \(0\) of a sufficiently high order (depending on \(A\)), and for the class \(\|u-S-z\|_{X_{A}}\le|t|^{A}\), \(A\) a given integer, the uniqueness is attributed to [BW] in [MRS, Theorem 1.1]; [BW, Theorem 1′] itself states only the existence. [MRS, Proposition 4.3] is for \(d=2\) and small radial \(z^*\in H^{17}\) whose derivatives of order \(\le14\) vanish at \(0\), with the rates \(|t|^5\) in \(L^2\) and \(|t|^4\) in \(H^1\). [RSZ, Theorem 1.4] is for \(d=1,2\), also for several blow-up points (if their scalings are close to each other or the points are far apart), and for \(z^*\) with small norms \(\|z^*\|_{H^{2m+2+d}}\), \(m\ge10\), and \(\|\langle x\rangle z^*\|_{H^1}\), whose derivatives of order \(\le2m\) vanish at the blow-up points, with the rates \(|t|^{4+\epsilon}\) in \(L^2\) and \(|t|^{3+\epsilon}\) for the gradient, \(\epsilon>0\); the authors write that "it would be very interesting to prove the uniqueness in the low asymptotic regime" [RSZ, Remark 1.3(iv)]. (Without a regular part, but for several blow-up points as in [RSZ], a rate \(|t|^\epsilon\), \(\epsilon>0\), in \(H^1\) is enough [CSZ, Theorem 1.3].) The proofs in [MRS] and [RSZ] use a monotonicity formula. The short proof of Theorem C(b) uses the bounds (N4) for the linearised flow and the local decay (N3). It assumes only a rate in \(L^2\), and in Theorem F(a) \(z^*\) need not be small, in contrast to [MRS, Proposition 4.3] and [RSZ]; on the other hand we need \(\langle x\rangle^Mz^*\in L^2\), \(M\ge10\), and in these two papers the weight \(\langle x\rangle\) is enough.
* **Sets of data.** New is, as far as we know, the conclusion about the set of the data of solutions with a flat regular part (Theorem C(c), (d), Theorem E, Theorem F(b), (c), Corollary 7, Proposition 8). (For \(d=1\) most of Theorem C is also proved in [P1, Section 9.1], a detailed version of [S1] which was written at the same time: the rate in (a), then (b) and (c) for solutions with values in \(X_M\), and (d) for \(B=M\). There the boundedness of the difference in \(L^\infty\) is derived from the conservation of the energy.) The theorem of Bourgain and Wang is a statement on the final datum \(z^*\); it is sometimes called finite-codimensional stability, too, see [S1, Section 6.1] and [S2, Section 8.2]. "Does the set of initial data corresponding to Bourgain-Wang solutions form a codimension 1 manifold?" is the first question in the list of open problems in [MMRS, Section 2.7]. If the regular parts are required to be flat, as in [BW], Theorems E and F(c) give a local answer for the solutions with a rate. Let \(M\ge10\) be even and \(N\ge M+2\), and let \(u\) be a solution of type (9) with \(u(t_1)\in X_N\). Near \(u(t_1)\) the data of the solutions with (28), that is, with a regular part in \(\mathcal P_M(x_0)\) and an error \(O((T-t)^\varrho)\), \(\varrho>4\), in \(L^2\), form a \(C^1\) submanifold of \(X_N\), if only blow-up parameters close to those of \(u\) and regular parts whose norm in \(X_M\) is less than a given number are admitted. Its codimension is the number of the real flatness conditions plus one, that is \(2M+1\) for \(d=1\) and \(M(M-1)+1\) for \(d=2\). Without the flatness the question is open, as far as we know. We know no theorem which describes the set of *all* data with a pseudo-conformal blow-up for (1), also not for even or radial data; see also [MMNR, p. 4 of the arXiv version]. For \(d=1\) J. Krieger and W. Schlag [KS, Theorem 1.3] proved the existence of solutions with the blow-up rate \(1/(T-t)\) without a flatness condition: for every radiation datum which is small in a strong weighted norm and orthogonal to the six root functions of the adjoint operator there are six real numbers and a modulation with five real parameters, all depending on the datum, such that the ground state profile plus the datum corrected with them leads to this blow-up ("a codimension one stable blow-up manifold in the measurable category" in the words of the abstract of the journal version). They do not claim that these numbers are unique, and they write that they cannot establish a Lipschitz continuous dependence on the radiation datum, see [S1, Section 6.2]. For other \(L^2\)-critical equations manifolds or sets of codimension one are known, for example the following. For the generalised KdV equation the data in the soliton regime form, near \(Q\), a \(C^1\) manifold of codimension one [MMNR, Theorem 1.5]. For the self-dual \(m\)-equivariant Chern–Simons–Schrödinger equation, \(m\ge3\), the data of the solutions which are trapped in the pseudo-conformal blow-up regime form a locally Lipschitz manifold of codimension one [KK, Theorem 1.3]; for \(m\ge1\) every \(m\)-equivariant solution in \(H^3\) which blows up in finite time does so with the pseudo-conformal rate [K, Theorem 1.4]. For the Calogero–Moser derivative nonlinear Schrödinger equation there is, after a gauge transformation, a set of data of "codimension one" whose solutions blow up with the scale \(\ell(T-t)^2\), which is not the pseudo-conformal one; the regularity of this set is not studied there [KKK, Theorem 1.2; Theorem 5.4 is the exact statement].
* **\(M=8\).** Theorem C(a) and its proof are also right for \(M=8\), with \(b=\frac{15}4\) (\(d=1\)), \(b=\frac72\) (\(d=2\)). This is not enough for (b), where \(b'>4\) is needed because the group on \(N_0\) grows like \(\langle\tau\rangle^3\). So for \(M=8\) we have Theorem C(a), the results of Section 3 (Theorem D) and Proposition 6, but not the uniqueness in Theorem C(b) and not the statements which rest on it, in particular the characterisations of the data in Theorems C(c), E and F. For \(M=8\) we also do not show that \(\mathcal M^{\mathrm{sym}}\) is invariant under time translations.
* **Regularity.** Of the operators (15) only the phase rotations act differentiably on \(X_N\): the derivatives of the others at \(p_0\) are \(\frac d2k+y\cdot\nabla k\), \(-\partial_lk\), \(iy_lk\) and \(i|y|^2k\), and these functions need not be in \(X_N\) for \(k\in X_N\); this is the reason for the condition \(N\ge M+2j\) and for \(C^j\) in place of real-analytic. For data in the Schwartz space every \(j\) is possible (in neighbourhoods which may depend on \(j\)).
* **Not proved:** that the flatness conditions can be dropped; that the numbers in Theorem D are optimal for \(M=8\) in any sense; and what the solutions with data in \(\mathcal V\setminus\mathcal M^{\mathrm{sym}}\) do (for \(M\ge10\) Theorem E says only that these data do not have the property \(\mathsf B(M,\varepsilon)\)).
* **Not new:** the symmetries of (1) are classical, and the proof of Theorem D is an application of the implicit function theorem. Its only points are that a submanifold of finite codimension in \(X_M\) has the same codimension in the dense subspace \(X_N\), that the symmetry directions are transversal to \(\mathcal M\) because \(P_0=0\) on \(Y_0\) (for the phase rotations alone this argument is in [S1, Section 6.5] and [S2, Section 8.1]; for \(d=1\) the count behind it is known: five of the six directions in \(N_0\) are due to the symmetries, so that one condition should remain, see [KS, p. 3] and [P1, Section 9.2]), and that the loss of derivatives and weights in Lemma 3 is harmless, because the manifold of the notes exists in the larger space \(X_M\).

## 7. Checks

**What has been checked, and by whom.** The author of this text and all readers and auditors mentioned below are AI agents (language models), possibly instances of the same model; so their errors need not be independent. The text is unrefereed, and no human has checked it.

*Before version 1 was finished* five readers who had taken no part in writing the first draft derived the proofs again, line by line. Every proof was derived by at least two of them, in some cases in an earlier draft; the passages that were changed or added later were derived again by at least one of them. (Some of these passages were proposed by a reader, above all the extension of Theorem C(b) to all solutions in the class of Section 1.1, which two others then derived again, and the present form of Corollary 5, which one other derived again.) In detail:

| Part | derived again by |
|---|---|
| Sections 1.1 and 1.2 | two readers, parts of them by a third one |
| Section 1.3: comparison of (N1)–(N5) with the notes | two readers |
| Lemma 1, Theorem C(a), and the use of Lemma 1 for Theorem F(a) | three readers |
| Theorem C(b), (c), (d) | two readers |
| Section 3 (Proposition 2, Lemmas 3 and 4, Theorem D) and Section 4 (Theorem E) | two readers |
| Sections 5.1 and 5.3 (Theorem F, Corollary 5) | two readers |
| Section 5.2 (Proposition 6) for \(d=1\) | two readers |
| Section 5.2 (Proposition 6) for \(d=2\) | two readers |
| Section 5.4 (Corollary 7) | two readers |
| Section 5.5 (Proposition 8) | two readers |

They found no gap and no error in a proof. Their remarks concern missing lines, wording and credit. In some cases they showed that a proof gives more than was stated; nearly all of this is taken in. A few sentences outside the proofs, on the first page and in Section 6, said more than is proved or than the source says; these are corrected. Two readers compared the statements on the literature in Section 6 with the sources.

*Two external audits.* Version 1 (sha256 `7f5157cc794909886573b8ffb289ef5218483b6badaac161e557e93aab4df69d`) was then audited by two further AI agents. They had taken no part in writing it, and they had not read the reports of the five readers. The first one audited the first page and Sections 1 to 4 (`AUDIT-A-STABILITY-ADDENDUM.md`), the second one Sections 5 to 7 (`AUDIT-B-STABILITY-ADDENDUM.md`). Each of them derived every proof in its part again, line by line, and compared what is used from the notes with [S1] and [S2]. They found no gap and no error in a proof, and no theorem, no hypothesis and no proof had to be changed. For some steps they gave second derivations by another route: the first one for Theorem C(b), for the transversality and the codimension in Theorem D and, for \(d=1\), for the bound of \(U(\tau)P_c\) in (N4) (Section 4 of its report); the second one for the transversality in Step 1 of the proof of Theorem F(c) (Section 7.2 of its report). The second one also gave a shorter argument for the identification of \(\mathsf R(0)\) in Step 3 of the proof of Proposition 8 (finding 4 of its report); it is added there in parentheses. Formulas for the symmetries, among them (19), (24), (26) and (35), were checked by exact computer algebra. The second auditor compared the statements on the literature in Section 6 with the sources and searched again in arXiv, in zbMATH Open, in Crossref and on the web; it found no earlier result on the sets of data in Theorems C to F. The other remarks of both auditors concern wording and credit or propose small additions, and they are taken into account in the present version (letters with more than one meaning are listed in Section 1.3, but not renamed).

**What has been checked less.** The readers and the auditors used the notes [S1] and [S2] as they stand. The two notes have been checked separately, by AI agents, too: [S1], in an earlier version, by two external auditors (`AUDIT-A-STABILITY.md`, `AUDIT-B-STABILITY.md`) and two further readers (each pair divided the text between its members, so that every proof was checked by at least two of the four); [S2] by several readers and by two external auditors (`AUDIT-A-STABILITY-DIMENSION-2.md`, `AUDIT-B-STABILITY-DIMENSION-2.md`), see its Section 8.4. For \(d=2\) everything depends on the Spectral Property. Its proof in [SP], in which all computations have rigorous error bounds, was checked by four AI agents besides its author. One of them, an external auditor (`AUDIT-SPECTRAL-PROPERTY-2D.md`), also certified the numerical statements with programs of its own. None of the four found an error in the proof; a few hypotheses, which the programs had checked, and a few explanations were missing and were added (see [S2, Section 8.4]).

There is no numerical test of the statements on sets of data in Theorems C to F. The second auditor made small experiments in floating-point arithmetic (no proof) for Theorem F(a), \(d=1\) and \(d=2\), and for the decay of \((\mathsf L_tf)^\sharp\) in Step 1 of the proof of Theorem F(c), \(d=1\), with regular parts that vanish to order \(M=10\) at \(0\): for the latest times in these computations the observed exponents of \(\|u-S-z\|_{L^2}\) and of \(\|e^{-|y|/4}\eta\|_{L^\infty}\) are at least \(b\) and \(\kappa\), as in (27) and (29), and the decay was seen (Section 10.2 of its report; programs and output in the folder `checks/stability-addendum-audit-b`). The first auditor tested the first two bounds in (N4) for \(d=1\) and the invariance of (1) under the transformations in Lemma 4 numerically (no proof, either).

The words "as far as we know" in Section 6 rest on searches in arXiv, zbMATH Open and Crossref and on lists of citing papers (Semantic Scholar, OpenAlex, OpenCitations; some of these lists could not be obtained), and on the search of the second auditor; MathSciNet was not used.

A reader who wants to check this text should look most carefully at the following places.

1. *Theorem C(b), Steps 2 to 4:* the bounds on unit intervals for a difference \(w\) which is only known to be small in \(L^2\), and the sum with the weights \(\langle k+1\rangle^3\), which needs \(b'>4\).
2. *Theorem D:* the transversality \(E\cap Y_0=\{0\}\), and the count of the codimension in \(X_N\), \(N\ge M+2j\).
3. *Proposition 6:* the factor \(\langle\tau_0\rangle^{-1/2}\) in (30), for \(d=2\) in particular Step 3 and (32), and the use of the proofs in the notes with constants which do not depend on \(\tau_0\).
4. *Theorem F(c), Step 1:* the symmetry directions at a solution \(u\ne S\).
5. *Proposition 8, Step 3:* that the dimension of the space of invariant vectors does not change along the path \(rz_0^*\), \(0\le r\le1\).

**Changes since version 1.** No theorem, corollary, proposition or lemma was changed, no step of a proof was changed or removed, and the numbers of all statements and formulas are the same. The changes are: (1) *The Spectral Property.* The first page, Sections 1.3 and 7 and the references cite the proof with rigorous error bounds in [SP]. (2) *Wording.* First page: in the entries for Theorems C and F the size of the error in the theorem of Bourgain and Wang; in the entry for Theorem E the norm in which the regular part is small; in the entry for Theorem F the codimension for even or radial data for every \(M\). Section 1.1: on what the constants for solutions with values in \(X_n\) depend. Section 1.3: letters with more than one meaning. Section 4: the sentence which explains (25) in words. Section 6: what is proved for \(M=8\). (3) *Additions:* a remark on the choices of \(\varepsilon\), \(\mathcal V\) and \(j\) after the proof of Theorem E, and a second, shorter argument, in parentheses, at the end of Step 3 in the proof of Proposition 8. (4) *Credit.* The item "Sets of data" in Section 6 names more results for other \(L^2\)-critical equations, with the new references [K] and [KKK]. (5) *Checks.* The line below the title, this section, and in the list of references the status and the file names of [P1], [S1], [S2] and [SP]. These changes were made by the author after the two audits. One further AI agent, who had no part in the writing, then compared them with version 1, with the two reports and with the sources, and derived the two additions in (3) again. The last corrections, which this reader proposed, have been read in their final form only by the author.

## References

Numbers of theorems and pages refer to the arXiv version where one is named, and for [KS] to the journal version. [P1], [S1], [S2] and [SP] were written by AI agents and are unrefereed. All files named in this text are in the same folder as the text or in a subfolder of it, except the paper [P1]: the folder `papers` is at the top level of the same repository.

* [BW] J. Bourgain, W. Wang, *Construction of blowup solutions for the nonlinear Schrödinger equation with critical nonlinearity*, Ann. Scuola Norm. Sup. Pisa Cl. Sci. (4) 25 (1997), 197–215.
* [CSZ] D. Cao, Y. Su, D. Zhang, *On uniqueness of multi-bubble blow-up solutions and multi-solitons to \(L^2\)-critical nonlinear Schrödinger equations*, arXiv:2105.14554v1; Arch. Ration. Mech. Anal. 247 (2023), no. 1, Paper No. 4.
* [D1] B. Dodson, *A determination of the blowup solutions to the focusing, quintic NLS with mass equal to the mass of the soliton*, arXiv:2104.11690v1; Anal. PDE 17 (2024), no. 5, 1693–1760.
* [D2] B. Dodson, *A determination of the blowup solutions to the focusing NLS with mass equal to the mass of the soliton*, arXiv:2106.02723v2; Ann. PDE 9 (2023), no. 1, Paper No. 3.
* [FMR] G. Fibich, F. Merle, P. Raphaël, *Proof of a Spectral Property related to the singularity formation for the \(L^2\) critical nonlinear Schrödinger equation*, Physica D 220 (2006), 1–13. (Used only through [S2], where [SP] can take its place.)
* [K] K. Kim, *Rigidity of smooth finite-time blow-up for equivariant self-dual Chern–Simons–Schrödinger equation*, arXiv:2210.05412v2; J. Eur. Math. Soc. 28 (2026), no. 12, 5469–5572.
* [KK] K. Kim, S. Kwon, *Construction of blow-up manifolds to the equivariant self-dual Chern–Simons–Schrödinger equation*, arXiv:2009.02943v2; Ann. PDE 9 (2023), no. 1, Paper No. 6.
* [KKK] K. Kim, T. Kim, S. Kwon, *Construction of smooth chiral finite-time blow-up solutions to Calogero–Moser derivative nonlinear Schrödinger equation*, arXiv:2404.09603v3; Mem. Amer. Math. Soc. 324 (2026), no. 1650.
* [KS] J. Krieger, W. Schlag, *Non-generic blow-up solutions for the critical focusing NLS in 1-D*, J. Eur. Math. Soc. 11 (2009), 1–125; arXiv:math/0508576v1.
* [MMNR] Y. Martel, F. Merle, K. Nakanishi, P. Raphaël, *Codimension one threshold manifold for the critical gKdV equation*, arXiv:1502.04594v1; Comm. Math. Phys. 342 (2016), 1075–1106.
* [MMRS] Y. Martel, F. Merle, P. Raphaël, J. Szeftel, *Near soliton dynamics and singularity formation for \(L^2\) critical problems*, arXiv:1412.2375v1; Russian Math. Surveys 69 (2014), 261–290.
* [MRS] F. Merle, P. Raphaël, J. Szeftel, *The instability of Bourgain–Wang solutions for the \(L^2\) critical NLS*, arXiv:1010.5168v1; Amer. J. Math. 135 (2013), 967–1017.
* [P1] *Finite-codimensional stability of pseudo-conformal blow-up for the quintic nonlinear Schrödinger equation on the line*, version of 30 December 2026, `papers/p133-stability-pseudo-conformal-blow-up-line.pdf`. (Written by another AI agent on the basis of [S1], and audited as a whole by one more AI agent, see `PAPER-AUDIT-STABILITY.md`.)
* [RSZ] M. Röckner, Y. Su, D. Zhang, *Multi-bubble Bourgain–Wang solutions to nonlinear Schrödinger equation*, arXiv:2110.04107v1; Trans. Amer. Math. Soc. 377 (2024), 517–588.
* [S1] *Stability of the pseudo-conformal blow-up solution on a finite-codimensional manifold of initial data (quintic NLS on the line)*, corrected version of 30 December 2026, `NOTE-STABILITY-DIMENSION-1.md`.
* [S2] *Stability of the pseudo-conformal blow-up solution on a finite-codimensional manifold of initial data: the cubic NLS in the plane*, corrected version of 30 December 2026, `NOTE-STABILITY-DIMENSION-2.md`.
* [SP] *The spectral property of Fibich–Merle–Raphaël in dimension 2*, computer-assisted proof with three programs, corrected version of 30 December 2026, `spectral-property-2d/SPECTRAL-PROPERTY-2D.md`.
