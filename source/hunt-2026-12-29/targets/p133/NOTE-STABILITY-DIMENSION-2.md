*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). Two other AI agents audited the preceding version in a hostile way: `AUDIT-A-STABILITY-DIMENSION-2.md` (Sections 0 to 4) and `AUDIT-B-STABILITY-DIMENSION-2.md` (Sections 0 and 5 to 8). They found no mathematical error; this version contains their corrections, which concern credit and wording. The document cited as [SP] is `spectral-property-2d/SPECTRAL-PROPERTY-2D.md`, with its programs; its audit is `AUDIT-SPECTRAL-PROPERTY-2D.md`. The note cited as [S1] is `NOTE-STABILITY-DIMENSION-1.md`. The addendum `NOTE-STABILITY-ADDENDUM.md` treats three points that are left open here, all of them for regular parts that are flat at the blow-up point: the set of all data with this blow-up behaviour, the symmetries of the equation, and regular parts that are not small. The text is unrefereed, and no human has checked it. sha256 of this version: c71f5cb153eb470fa2906974ec43978443618d2dfd8577103098c73fa4cf93c1.*

# Stability of the pseudo-conformal blow-up solution on a finite-codimensional manifold of initial data: the cubic NLS in the plane

*Corrected version, 30 December 2026. Written by an AI agent; not refereed by a human mathematician (see Section 8.4).*

**About this version.** This is the corrected version of a note which was audited on the same day. The audited version (version 1) has the sha256 `403d181a50a5e0fb7d93a7835838d4fa755863439e6260844bb1039f34bfd551`. Two external audits, one of Sections 0 to 4 and one of Sections 0 and 5 to 8, derived every statement again and found no mathematical error and no gap; no statement, no estimate and no exponent had to be changed. The corrections are: (1) *The quoted theorem.* There is now a separate document [SP] with a complete proof of the quoted Spectral Property in which all computations have rigorous error bounds; it was audited, too. The opening and Sections 1.2, 8.3, 8.4 and 9 say so. (2) *Credit and literature* (Section 8.2): Li; Chang–Gustafson–Nakanishi–Tsai; Erdoğan–Green and Murata; Röckner–Su–Zhang; Martel–Naumkin; the separate note [S1] on \(d=1\). (3) *Wording.* The norm in which \(u(t)-S(t)\) stays small is named (opening, Sections 0.5 and 8.2); three short reasons were added (Sections 5.2, 6.3 and 6.4); the place where the abbreviation \(\lambda\) is introduced (Section 5.2); the order of two sentences in Section 7.2; a direct reason why the data must be restricted (Section 8.2). (4) *Section 8.4* says what has been checked since version 1.

**What is proved.** For the equation \(iu_t+\Delta u+|u|^2u=0\) on \(\mathbb R^2\), without any symmetry assumption, we construct in one fixed Banach space \(X_N\) of initial data (the space used by Bourgain and Wang in 1997) a real-analytic submanifold \(\mathcal M\) of finite codimension that contains \(S(-1)\), where \(S\) is the explicit pseudo-conformal blow-up solution. Every datum on \(\mathcal M\) gives a solution that blows up at time \(t=0\) at the point \(x=0\) with the profile and the rate of \(S\): the difference \(u(t)-S(t)\) stays small in \(X_{N/2-1}\) up to the blow-up time and has a limit \(z^*\) in this space, and \(|u(t)|^2dx\rightharpoonup\|Q\|_{L^2}^2\delta_0+|z^*|^2dx\). The codimension of \(\mathcal M\) is computed exactly; it is \(N(N-1)+8\), where the even integer \(N\ge8\) is the order of the derivatives and of the weight in the norm of \(X_N\).

**What is quoted.** The proof uses one result from the research literature that is not proved here: the *Spectral Property* in dimension two, which is Theorem 2 (case of dimension two) of

> G. Fibich, F. Merle, P. Raphaël, *Proof of a Spectral Property related to the singularity formation for the \(L^2\) critical nonlinear Schrödinger equation*, Physica D 220 (2006), 1–13; cited as [FMR].

It says that an explicit quadratic form for pairs of real functions (in each component \(-\Delta\) plus an explicit, exponentially decaying potential) is positive definite under eight explicit linear conditions; the exact statement is Theorem 1.1 below. The paper is refereed. Its proof is computer-assisted: the statement is reduced to the numbers of zeros of finitely many solutions of ordinary differential equations and to the signs of finitely many scalar products, and these are determined with ordinary numerical methods, without rigorous bounds for the errors. Theorems A and B depend on this result. It is used at one place only, in the proof of Corollary 1.2. There is also a complete proof of Theorem 1.1, with the constant \(\delta_*=\frac1{20}\), in which all computations have rigorous error bounds. It is given in a separate document with programs, cited as [SP], which does not use [FMR] and was audited separately (Sections 8.3 and 8.4). So Theorems A and B can be based on [FMR] or on [SP], and in the second case they do not depend on any computation without rigorous error bounds. More about Theorem 1.1, also about an unpublished erratum to [FMR] and a later computation of some of these numbers, is said in Section 8.3.

**What is proved here.** All other spectral facts, the whole linear theory and the nonlinear estimates are proved in the text. The textbook facts that are used, among them the sharp Gagliardo–Nirenberg inequality of Weinstein and the uniqueness of \(Q\), are listed in Section 9. Section 8.4 names the five places which an auditor should check most carefully, and it says what has been checked by whom, and what only by the author.

**Contents.** 0 Results. 1 Spectral facts. 2 The resolvent on the continuous spectrum. 3 Flat profiles. 4 The space \(Y_0\) and its codimension. 5 The regular part. 6 The nonlinear problem. 7 Proof of Theorems A and B. 8 What is new, what is not, what is not proved; the Spectral Property; for the auditor. 9 Textbook facts and references.

---

## 0. Results

### 0.1 The equation and the two pictures

We consider

\[ iu_t+\Delta u+|u|^2u=0,\qquad u=u(t,x)\in\mathbb C,\ x\in\mathbb R^2. \tag{0.1}\]

Let \(Q\) be the positive radial solution of

\[ \Delta Q-Q+Q^3=0\ \text{ on }\mathbb R^2,\qquad Q(x)\to0\ (|x|\to\infty), \tag{0.2}\]

and

\[ S(t,x)=|t|^{-1}\,Q\Big(\frac x{|t|}\Big)\exp\Big(-\frac{i|x|^2}{4|t|}+\frac i{|t|}\Big),\qquad t<0. \tag{0.3}\]

*Pseudo-conformal transformation.* Let \(v=v(\tau,y)\) be defined for \(\tau\ge0\) and put for \(-1\le t<0\)

\[ u(t,x)=e^i\,|t|^{-1}\,v\Big(\frac1{|t|}-1,\frac x{|t|}\Big)e^{-i|x|^2/(4|t|)} . \tag{0.4}\]

With \(\lambda=|t|\), \(\tau=\lambda^{-1}-1\), \(y=x/\lambda\), \(E=e^i\lambda^{-1}e^{-i|x|^2/(4\lambda)}\) we have \(\lambda_t=-1\), \(\tau_t=\lambda^{-2}\), \(y_t=y/\lambda\), and

\[ iu_t=E\Big[\tfrac i{\lambda^2}v_\tau+\tfrac i\lambda y\cdot\nabla v+\tfrac i\lambda v+\tfrac{|y|^2}4v\Big],\qquad\Delta u=E\Big[\tfrac1{\lambda^2}\Delta v-\tfrac i\lambda y\cdot\nabla v-\tfrac i\lambda v-\tfrac{|y|^2}4v\Big], \]

so \(iu_t+\Delta u+|u|^2u=E\lambda^{-2}(iv_\tau+\Delta v+|v|^2v)\): \(u\) solves (0.1) on \([-1,0)\) if and only if \(v\) solves (0.1) on \([0,\infty)\). The soliton \(v=e^{i\tau}Q\) corresponds to \(u=S\), and

\[ u(-1)=\mathcal C\,v(0),\qquad(\mathcal Ch)(x):=e^{i-i|x|^2/4}h(x),\qquad S(-1)=\mathcal CQ. \tag{0.5}\]

### 0.2 The space of initial data

**\(N\) is a fixed even integer, \(N\ge8\)**, and \(\langle y\rangle=(1+|y|^2)^{1/2}\),

\[ X_N=\{f\in H^N(\mathbb R^2;\mathbb C):\langle y\rangle^Nf\in L^2\},\qquad\|f\|_{X_N}=\|f\|_{H^N}+\|\langle y\rangle^Nf\|_{L^2}, \tag{0.6}\]

regarded as a *real* Banach space. This is the space \(X_A\), \(A=N\), of [BW, (1.17)]. (\(X_m\) for other \(m\) is defined in the same way.) \(X_N\) is an algebra, \(\|f\|_{X_N}\) is equivalent to \(\sum_{a+b\le N}\||y|^a\nabla^bf\|_{L^2}\) (see (3.1)), and \(\mathcal C\) is an isomorphism of \(X_N\). We use the closed subspaces

\[ \mathcal P_N=\{z\in X_N:\partial^\alpha z(0)=0,\ |\alpha|\le N-2\},\qquad\mathbb F_N=\Big\{g\in X_N:\int y^\alpha g\,dy=0,\ |\alpha|\le N-2\Big\}. \]

\(\mathcal P_N\) is the space \(\mathcal P_A\), \(A=N\), of [BW, (1.19)] for \(d=2\). Put \(\kappa:=\frac{N+1}2\).

A map between real Banach spaces is *real-analytic* if near every point \(f_0\) of its (open) domain it is the sum of a series \(\sum_{j\ge0}P_j(f-f_0)\) of continuous homogeneous polynomials of degree \(j\) with \(\sum_j\|P_j\|\epsilon^j<\infty\) for some \(\epsilon>0\). A subset \(\mathcal M\) of a real Banach space \(X\) is a *real-analytic submanifold of codimension \(m\)* if every \(p\in\mathcal M\) has an open neighbourhood \(V\) such that for some decomposition \(X=Y\oplus Z\) into closed subspaces with \(\dim_{\mathbb R}Z=m\), some open set \(U\subset Y\), \(0\in U\), and some real-analytic \(G:U\to Z\) with \(G(0)=0\) we have \(\mathcal M\cap V=\{p+f+G(f):f\in U\}\).

### 0.3 The theorem in the variables \((\tau,y)\)

**Theorem A.** *There are a closed real subspace \(Y_0\subset X_N\) of codimension exactly \(N(N-1)+8\), numbers \(r,C>0\) and a real-analytic map \(\Psi:B_r:=\{f\in Y_0:\|f\|_{X_N}<r\}\to X_N\), \(\|\Psi(f)\|_{X_N}\le C\|f\|_{X_N}^2\), with the following properties.*

1. *(Solutions.) For \(f\in B_r\) the solution \(v\) of (0.1) with \(v(0)=Q+f+\Psi(f)\) exists for all \(\tau\ge0\), \(v\in C([0,\infty);X_N)\), and \(v(\tau)=e^{i\tau}(Q+\eta(\tau))\) with*
 \[ \|\eta(\tau)\|_{H^N}\le C\|f\|_{X_N},\qquad\|\eta(\tau)\|_{L^\infty}\le C\langle\tau\rangle^{-1}\|f\|_{X_N},\qquad\|e^{-\langle y\rangle/8}\eta(\tau)\|_{H^{N-2}}\le C\langle\tau\rangle^{-\kappa}\|f\|_{X_N}. \tag{0.7}\]
2. *(Scattering.) With \(g:=\Omega f\in\mathbb F_N\): \(\|v(\tau)-e^{i\tau}Q-e^{i\tau\Delta}g\|_{H^N}\to0\) as \(\tau\to\infty\). \(\Omega\) is an isomorphism of \(Y_0\) onto \(\mathbb F_N\) (it is a wave operator, see Lemma 2.4).*
3. *(Manifold.) \(\mathcal M_0:=\{Q+f+\Psi(f):f\in B_r\}\) is a real-analytic submanifold of \(X_N\) of codimension exactly \(N(N-1)+8\) with the tangent space \(Y_0\) at \(Q\). More precisely, let \(Z_0\) be any complement of \(Y_0\) in \(X_N\). After a further decrease of \(r\), which depends on \(Z_0\) (parts 1, 2 and 4 remain true), we have \(\mathcal M_0=\{Q+f+G(f):f\in U\}\) with an open neighbourhood \(U\) of \(0\) in \(Y_0\) and a real-analytic map \(G:U\to Z_0\), \(G(0)=0\), \(DG(0)=0\). So for every small \(f\in Y_0\) there is exactly one \(G(f)\in Z_0\) with \(Q+f+G(f)\in\mathcal M_0\).*
4. *(Uniqueness.) There is \(\varepsilon_1>0\), which does not depend on \(r\), such that the solutions in part 1 are exactly the solutions \(v\in C([0,\infty);X_N)\) of (0.1) of the form \(v=e^{i\tau}(Q+\zeta+\varpi+w)\) with \(\|w\|_{\mathbb W}<\varepsilon_1\) in the norm (6.4), where \(\zeta\), \(\varpi\) are the functions (6.1) that belong to some \(g\in\Omega(B_r)\) and to \(z=z[g]\), the solution of Lemma 5.2 with \(z(0)=\mathfrak Tg\) (Section 6.1). Here \(g=\Omega f\).*

\(Y_0\) is explicit (Proposition 4.3): it is the set of all \(f\in X_N\) that satisfy the \(8\) conditions \(\mathrm{Im}\int f\bar n\,dy=0\), \(n\in N_0\) (the generalised kernel of the linearised operator, Lemma 1.5), and the \(\frac{N(N-1)}2\) complex conditions \(\tilde h_\alpha(f)=0\), \(|\alpha|\le N-2\), where \(\tilde h_\alpha(f)/\alpha!\) are the coefficients of the Taylor polynomial of degree \(N-2\) at \(\vec k=0\) of the function (4.2), a modified distorted Fourier transform of \(f\).

### 0.4 The theorem in the variables \((t,x)\)

**Theorem B.** *Let \(\mathcal M:=\mathcal C\mathcal M_0=\{e^{i-i|x|^2/4}(Q+f+\Psi(f)):f\in B_r\}\), \(r\) small. \(\mathcal M\) is a real-analytic submanifold of \(X_N\) of codimension exactly \(N(N-1)+8\), it contains \(S(-1)\), and \(T_{S(-1)}\mathcal M=\mathcal CY_0\). For every \(u_0=\mathcal C(Q+f+\Psi(f))\in\mathcal M\) the solution \(u\) of (0.1) with \(u(-1)=u_0\) exists on \([-1,0)\), \(u\in C([-1,0);X_N)\), and it blows up at \(t=0\) in the following sense.*

1. *(Stability up to the blow-up time.) There is \(z^*\in\mathcal P_N\), \(\|z^*\|_{X_N}\le C\|f\|_{X_N}\), such that for the solution \(z\in C([-1,0];X_N)\) of (0.1) with \(z(0)=z^*\)*
 \[ \|u(t)-S(t)-z(t)\|_{X_{N/2-1}}\le C|t|\,\|f\|_{X_N}\qquad(-1\le t<0). \tag{0.8}\]
 *In particular \(u(t)-S(t)\to z^*\) in \(X_{N/2-1}\) as \(t\to0^-\), and \(\|u(t)-S(t)\|_{X_{N/2-1}}\le C\|u_0-S(-1)\|_{X_N}\) for \(-1\le t<0\).*
2. *(Rate.) \(\big||t|\,\|\nabla u(t)\|_{L^2}-\|\nabla Q\|_{L^2}\big|\le C|t|\) for \(-1\le t<0\).*
3. *(Concentration of mass.) \(|u(t,x)|^2dx\rightharpoonup\|Q\|_{L^2}^2\,\delta_0+|z^*(x)|^2dx\) weakly as measures (tested with bounded continuous functions) as \(t\to0^-\). In particular the blow-up point is \(x=0\), and the mass concentrated there is \(\|Q\|_{L^2}^2\).*
4. *(Parametrisation.) \(f\mapsto z^*\) is the restriction to \(B_r\) of an isomorphism of \(Y_0\) onto \(\mathcal P_N\), namely \(z^*(x)=e^i(4\pi i)^{-1}e^{i|x|^2/4}\,\widehat{\Omega f}(x/2)\). So \(\mathcal M\) is parametrised, analytically and one-to-one, by the regular parts \(z^*\) in a neighbourhood of \(0\) in the Bourgain–Wang space \(\mathcal P_N\).*

### 0.5 Remarks

* **The codimension** is exact for the manifold constructed here (\(64\) for \(N=8\)). The summand \(8\) comes from the generalised kernel, \(N(N-1)\) from the vanishing of \(z^*\) at the blow-up point to the order \(N-2\). It is not claimed that this codimension is optimal for the blow-up behaviour described in Theorem B; see Section 8.
* **Relation to the question of Bourgain and Wang.** They wrote [BW, p. 201], for \(d=1,2\): "There is no doubt that elaborating the techniques presented here and an appropriate scattering theory should also lead to general stability of solutions of (1.1) nearby \(\tilde R\), provided we restrict data to appropriate finite codimensional spaces." (\(\tilde R\) is the pseudo-conformal blow-up solution.) We read "data" as initial data. Then Theorem B is a statement of this type for \(d=2\): the data are \(S(-1)+\mathcal C(f+G(f))\), where \(f\) runs through a neighbourhood of \(0\) in the closed subspace \(Y_0\) of finite codimension and \(G(f)\) is a correction in a fixed finite-dimensional space. The correction is of second order, it depends analytically on \(f\), and it is uniquely determined by the condition that the datum lies in \(\mathcal M\). The solution stays close to \(S\) in the norm of \(X_{N/2-1}\) up to the blow-up time, see (0.8).
* **Radial data.** The construction commutes with rotations. So for radial data the same proof gives a manifold in the space of radial functions in \(X_N\); its codimension is \(N+4\): in (4.5) only the \(4\) radial elements \(iQ,Q_1,i|y|^2Q,\rho\) of \(N_0\) and the \(\frac N2\) complex conditions belonging to \(\Delta^ja_f(0)\), \(0\le j\le\frac N2-1\), remain. (For radial \(f\) the function \(\tilde h_f\) in (4.2) is radial, so the Taylor polynomial of degree \(N-2\) of \(a_f\) is a polynomial in \(|\vec k|^2\). The remaining conditions are independent on radial functions: the surjective map in Step 4 of the proof of Proposition 4.3 commutes with \(O(2)\), if the family \((\tilde h_\alpha(f))_\alpha\) is identified with the Taylor polynomial \(\sum_\alpha\tilde h_\alpha(f)\vec k^\alpha/\alpha!\) of \(\tilde h_f\); so by averaging over \(O(2)\) it maps the radial functions onto the \(O(2)\)-invariant elements of its target.)
* **Notation.** \(C\) denotes constants that depend only on \(N\) and on fixed auxiliary functions. \(\hat f(\xi)=\int e^{-i\xi\cdot y}f(y)dy\). \(\nabla^bf\) is the vector of all derivatives of order \(b\).

### 0.6 Plan of the proof

Write \(v=e^{i\tau}(Q+\eta)\), \(\partial_\tau\eta=A\eta+iF(\eta)\). The perturbation is decomposed as \(\eta=\zeta+\varpi+w\). \(\zeta\) is the image of the regular solution \(z\) of (0.1), \(z(0)=z^*\), under the pseudo-conformal transformation; it solves the free nonlinear equation exactly, so the cubic term causes no long-range effect. \(\varpi\) is the correction which the linear potential terms cause: \(U(\tau)\mathcal Wg=U_0(\tau)g+\varpi(\tau)\) with the wave operator \(\mathcal W\). Because \(z^*\) is flat at \(0\), \(\hat g\) is flat at \(\xi=0\), and \(\eta\) decays locally like \(\tau^{-\kappa}\); so the quadratic terms are \(O(\tau^{-N-1})\) near the soliton. The remainder \(w\) is found by a contraction *from \(\tau=\infty\)*, without modulation parameters. Three points are specific for \(d=2\).

* There is no explicit distorted Fourier transform. We use the limiting absorption principle in exponentially weighted spaces, with the logarithmic singularity of the resolvent at the threshold (Proposition 2.2). The absence of a threshold resonance and of non-zero eigenvalues follows from the Spectral Property (Lemma 1.4).
* The dispersive estimates that are needed are weighted \(L^2\)-estimates, and they all follow from Plancherel's theorem in the time variable (Lemmas 2.3 and 3.2, Proposition 3.3).
* The space \(Y_0=\mathcal W(\mathbb F_N)\) and its codimension are determined from an integral equation for \(\hat g\) near \(\xi=0\) (Section 4).

---

## 1. Spectral facts

### 1.1 Notation

\(Q\) is the positive radial solution of \(\Delta Q-Q+Q^3=0\) on \(\mathbb R^2\) (it is unique). It is smooth, and \(|\partial^\alpha Q(y)|\le C_\alpha e^{-|y|}\). Multiplying the equation by \(Q\) and by \(y\cdot\nabla Q\) one gets \(\|\nabla Q\|_{L^2}^2+\|Q\|_{L^2}^2=\int Q^4\) and \(\|Q\|_{L^2}^2=\frac12\int Q^4\), so

\[ \|\nabla Q\|_{L^2}^2=\|Q\|_{L^2}^2=\tfrac12\int Q^4 . \tag{1.1}\]

For real functions write \((f,g)=\int fg\,dy\). For complex functions \(\omega(f,g):=\mathrm{Im}\int f\bar g\,dy\). Put

\[ L_+=-\Delta+1-3Q^2,\qquad L_-=-\Delta+1-Q^2,\qquad \Lambda f=f+y\cdot\nabla f . \]

\(\Lambda\) is skew-symmetric, \((\Lambda f,g)=-(f,\Lambda g)\), because the dimension is two. Put \(Q_1:=\Lambda Q\), \(Q_2:=\Lambda Q_1\), \(q_1:=\|Q_1\|_{L^2}^2\). Then

\[ (Q,Q_1)=0,\qquad (Q,Q_2)=-q_1 . \tag{1.2}\]

If \(v=e^{i\tau}(Q+\eta)\), then \(iv_\tau+\Delta v+|v|^2v=0\) is equivalent to

\[ \partial_\tau\eta=A\eta+iF(\eta),\quad A\eta=i(\Delta\eta-\eta+\mathsf V\eta),\quad \mathsf V\eta=2Q^2\eta+Q^2\bar\eta,\quad F(\eta)=Q(2|\eta|^2+\eta^2)+|\eta|^2\eta . \tag{1.3}\]

\(A\) is real-linear. For real \(a,b\): \(A(a+ib)=L_-b-iL_+a\). Hence \(A=-i\mathfrak L\), \(\mathfrak L(a+ib):=L_+a+iL_-b\), and

\[ \omega(Af,g)=-\omega(f,Ag),\qquad f,g\in H^2 . \tag{1.4}\]

We write \(A_0:=i(\Delta-1)\), \(U_0(\tau):=e^{\tau A_0}\), \(U(\tau):=e^{\tau A}\); \(A-A_0=i\mathsf V\) is bounded, so \(U\) is a strongly continuous group on every \(H^m(\mathbb R^2)\).

**Elementary identities.** From the equation of \(Q\) (differentiate \(\lambda Q(\lambda y)\) in \(\lambda\) for the third one):

\[ L_-Q=0,\quad L_+\partial_jQ=0,\quad L_+Q_1=-2Q,\quad L_-(y_jQ)=-2\partial_jQ,\quad L_-(|y|^2Q)=-4Q_1 . \tag{1.5}\]

### 1.2 The Spectral Property

Let \(\mathsf L_1:=-\Delta+3Q\,y\cdot\nabla Q\), \(\mathsf L_2:=-\Delta+Q\,y\cdot\nabla Q\), and, for real functions \(\varepsilon_1,\varepsilon_2\) with \(\nabla\varepsilon_i\in L^2\), \(\varepsilon_i\in L^2(e^{-|y|}dy)\),

\[ H(\varepsilon,\varepsilon):=\sum_{i=1,2}\int\big(|\nabla\varepsilon_i|^2+W_i\varepsilon_i^2\big)dy,\qquad W_1=3Q\,y\cdot\nabla Q,\quad W_2=Q\,y\cdot\nabla Q . \]

**Theorem 1.1** (Fibich, Merle, Raphaël [FMR, Theorem 2] for \(d=2\)). *There is \(\delta_*>0\) such that \(H(\varepsilon,\varepsilon)\ge\delta_*\big(\int|\nabla\varepsilon|^2+\int|\varepsilon|^2e^{-|y|}\big)\) for all real \(\varepsilon_1,\varepsilon_2\in H^1(\mathbb R^2)\) with*

\[ (\varepsilon_1,Q)=(\varepsilon_1,Q_1)=(\varepsilon_1,y_jQ)=0,\qquad (\varepsilon_2,Q_1)=(\varepsilon_2,Q_2)=(\varepsilon_2,\partial_jQ)=0,\qquad j=1,2. \tag{1.6}\]

Apart from the textbook facts in Section 9, this is the only fact in this note that is used and not proved here. Its proof in [FMR] is computer-assisted, without rigorous bounds for the numerical errors. With rigorous error bounds for all computations, and with \(\delta_*=\frac1{20}\), it is proved in [SP, Corollary 2]; see Section 8.3.

**Corollary 1.2.** *Let \(\varepsilon_1,\varepsilon_2\) be real, bounded, with \(\nabla\varepsilon_i\in L^2\). If (1.6) holds and \(H(\varepsilon,\varepsilon)\le0\), then \(\varepsilon=0\).*

*Proof.* Let \(\chi_R(y)=1\) for \(|y|\le R\), \(\chi_R=2-\log|y|/\log R\) for \(R\le|y|\le R^2\), \(\chi_R=0\) for \(|y|\ge R^2\). Then \(\|\nabla\chi_R\|_{L^2}^2=2\pi/\log R\to0\), so \(\nabla(\chi_R\varepsilon_i)\to\nabla\varepsilon_i\) in \(L^2\) and \(\int W_i\chi_R^2\varepsilon_i^2\to\int W_i\varepsilon_i^2\). The numbers (1.6) for \(\chi_R\varepsilon\) tend to \(0\). The functions \(Q,Q_1,y_1Q,y_2Q\) are linearly independent, and so are \(Q_1,Q_2,\partial_1Q,\partial_2Q\); hence we can correct \(\chi_R\varepsilon_1\), \(\chi_R\varepsilon_2\) by linear combinations of fixed functions in \(C_c^\infty\) with coefficients that tend to \(0\), such that (1.6) holds exactly. Theorem 1.1 for the corrected functions gives in the limit \(0\ge H(\varepsilon,\varepsilon)\ge\delta_*(\int|\nabla\varepsilon|^2+\int|\varepsilon|^2e^{-|y|})\). \(\square\)

(Linear independence of \(Q_1,Q_2\): if \(Q_2=cQ_1\), then \(-q_1=(Q,Q_2)=c(Q,Q_1)=0\), which is false; the other statements follow from parity and from \((Q,Q_1)=0\).)

### 1.3 No eigenvalue except zero, no threshold resonance

We use the commutator identities \(\mathsf L_1=\frac12[L_+,\Lambda]\), \(\mathsf L_2=\frac12[L_-,\Lambda]\) (from \([\Delta,\Lambda]=2\Delta\)), that is, for functions for which the integrations by parts are justified,

\[ (\mathsf L_1f,g)=\tfrac12\big[(\Lambda f,L_+g)+(L_+f,\Lambda g)\big],\qquad (\mathsf L_2f,g)=\tfrac12\big[(\Lambda f,L_-g)+(L_-f,\Lambda g)\big]. \tag{1.7}\]

**Lemma 1.3.** *(a) \(L_-\ge0\) and \(\ker L_-=\mathbb CQ\). (b) \((L_+f,f)\ge0\) for real \(f\in H^1\) with \((f,Q)=0\). (c) \(\ker L_+=\mathrm{span}(\partial_1Q,\partial_2Q)\).*

*Proof.* (a) \(Q>0\) is an eigenfunction of \(L_-\) for the eigenvalue \(0\), so \(0\) is the lowest eigenvalue and it is simple.

(b) By Weinstein's sharp Gagliardo–Nirenberg inequality [W1], \(\Phi(u):=\|\nabla u\|_{L^2}^2\|u\|_{L^2}^2-\frac12\|Q\|_{L^2}^2\int|u|^4\ge0\) for \(u\in H^1\), and \(\Phi(Q)=0\) by (1.1). Let \((f,Q)=0\), \(f\) real. The coefficient of \(\epsilon^2\) in \(\Phi(Q+\epsilon f)\) is, by (1.1), \(\|Q\|_{L^2}^2\big(\|f\|_{L^2}^2+\|\nabla f\|_{L^2}^2-3\int Q^2f^2\big)=\|Q\|_{L^2}^2(L_+f,f)\), so it is \(\ge0\) (the coefficient of \(\epsilon\) vanishes).

(c) Let \(L_+a=0\), \(a\in H^2\) real; \(a\) decays exponentially with its derivatives. Since \((\partial_iQ,y_jQ)=-\frac12\delta_{ij}\|Q\|_{L^2}^2\), we may subtract a combination of \(\partial_1Q,\partial_2Q\) and assume \((a,y_jQ)=0\). By (1.5) \((a,Q)=-\frac12(a,L_+Q_1)=0\). Let \(\alpha:=(a,Q_1)\), \(\varepsilon_1:=a-\frac\alpha{q_1}Q_1\), \(\varepsilon_2:=0\). By (1.2) and parity (1.6) holds. By (1.7) and (1.5), \((\mathsf L_1a,a)=0\), \((\mathsf L_1a,Q_1)=\frac12(\Lambda a,-2Q)=(a,Q_1)=\alpha\), \((\mathsf L_1Q_1,Q_1)=(L_+Q_1,\Lambda Q_1)=-2(Q,Q_2)=2q_1\). So \(H(\varepsilon,\varepsilon)=-2\frac{\alpha^2}{q_1}+2\frac{\alpha^2}{q_1}=0\), \(\varepsilon_1=0\) by Corollary 1.2, \(a=\frac\alpha{q_1}Q_1\), and \(0=L_+a=-\frac{2\alpha}{q_1}Q\) gives \(\alpha=0\), \(a=0\). \(\square\)

**Lemma 1.4.** *Let \(\nu\in\mathbb C\setminus\{0\}\) and let \(p,q\in C^\infty(\mathbb R^2;\mathbb C)\) satisfy*

\[ -\Delta p-(\nu-1)p=Q^2(2p+q),\qquad -\Delta q+(\nu+1)q=Q^2(p+2q). \tag{1.8}\]

*Then \(p=q=0\) in each of the following cases:*

*(i) \(p,q\in L^2\);*

*(ii) \(\nu=1\), \(p=c+O(|y|^{-1})\) with a constant \(c\), \(\nabla p=O(|y|^{-2})\), and \(q,\nabla q=O(e^{-\epsilon|y|})\) for some \(\epsilon>0\).*

*Proof.* Put \(a=p+q\), \(b=p-q\). Then (1.8) is equivalent to

\[ L_-b=\nu a,\qquad L_+a=\nu b . \tag{1.9}\]

*Step 1: we may assume that \(\nu>0\) and that \(a,b\) are real.* Let \((a,b)\ne(0,0)\). In case (ii) \(\nu=1\). In case (i) \(a,b\in H^2\) by (1.8), and \(b\notin\ker L_-\), because otherwise \(a=\nu^{-1}L_-b=0\) and then \(b=\nu^{-1}L_+a=0\). With \(\langle f,g\rangle=\int f\bar g\): \(\langle L_-b,b\rangle=\nu\langle a,b\rangle\), \(\langle L_+a,a\rangle=\nu\langle b,a\rangle\). The first number is real and positive by Lemma 1.3(a). So \(\langle b,a\rangle=\overline{\langle a,b\rangle}=\langle L_-b,b\rangle/\bar\nu\) and \(\langle L_+a,a\rangle=\frac\nu{\bar\nu}\langle L_-b,b\rangle\). Since \(\nu\int aQ=\int(L_-b)Q=0\), the real and the imaginary part of \(a\) are orthogonal to \(Q\), and Lemma 1.3(b) gives \(\langle L_+a,a\rangle\ge0\). Hence \(\nu/\bar\nu>0\), so \(\nu/\bar\nu=1\), \(\nu\in\mathbb R\). So \(\nu\) is real in both cases. Then the real and the imaginary part of \((a,b)\) solve (1.9) and satisfy the hypotheses of the lemma, and we may assume that \(a,b\) are real. In case (i) we may also assume \(\nu>0\): replace \((a,b,\nu)\) by \((a,-b,-\nu)\) (this exchanges \(p\) and \(q\)).

*Step 2: behaviour at infinity.* We claim that in all cases \(q,\nabla q=O(e^{-\epsilon|y|})\) and

\[ \nabla p=O(|y|^{-3/2}),\quad \text{and}\quad p=O(|y|^{-3/2})\ \text{ if }\nu\ne1 . \tag{1.10}\]

The functions \(f_1=Q^2(2p+q)\), \(f_2=Q^2(p+2q)\) are \(O(e^{-|y|})\) with their derivatives, since \(p,q\) and all their derivatives are bounded (in case (i) \(p,q\in H^m\) for all \(m\) by (1.8) and induction; in case (ii) use interior elliptic estimates on discs of radius \(1\)). So \(q=(-\Delta+\nu+1)^{-1}f_2\) decays exponentially, and also \(p\) if \(0<\nu<1\). If \(\nu=1+k^2\), \(k>0\), in case (i), then \(\hat p\in L^2\) and \((|\xi|^2-k^2)\hat p=\hat f_1\) with \(\hat f_1\) smooth; so \(\hat f_1=0\) on the circle \(|\xi|=k\), and \(p=\lim_{\epsilon\downarrow0}(-\Delta-k^2-i\epsilon)^{-1}f_1=\frac i4\int H^{(1)}_0(k|y-y'|)f_1(y')dy'\). From \(H_0^{(1)}(z)=(\frac2{\pi z})^{1/2}e^{i(z-\pi/4)}(1+O(z^{-1}))\), which may be differentiated, \(p(y)=c_k|y|^{-1/2}e^{ik|y|}\hat f_1(ky/|y|)+O(|y|^{-3/2})=O(|y|^{-3/2})\), and the same for \(\nabla p\). If \(\nu=1\) in case (i), then \(-\Delta p=f_1\), \(|\xi|^2\hat p=\hat f_1\) with \(\hat p\in L^2\); so \(\hat f_1(0)=0\), \(\nabla\hat f_1(0)=0\) and \(p=-\frac1{2\pi}\int\log|y-y'|f_1(y')dy'=O(|y|^{-2})\), \(\nabla p=O(|y|^{-3})\). In case (ii) the claim is part of the hypothesis.

*Step 3: \(H(a,b)=0\).* (Here \(H(a,b)\) is \(H(\varepsilon,\varepsilon)\) for \(\varepsilon=(a,b)\); it is finite by (1.10).) Multiply \(L_+a-\nu b=0\) by \(\Lambda a\) and \(L_-b-\nu a=0\) by \(\Lambda b\), add, and integrate over \(B_R=\{|y|<R\}\). For smooth real \(a\)

\[ \int_{B_R}(-\Delta a)\Lambda a=\int_{B_R}|\nabla a|^2+\frac R2\oint|\nabla a|^2-\oint a\,\partial_ra-R\oint(\partial_ra)^2,\qquad
 -\int_{B_R}3Q^2a\Lambda a=\int_{B_R}W_1a^2-\frac{3R}2\oint Q^2a^2, \]

where \(\oint\) is the integral over \(|y|=R\) (for the second identity: \(a\Lambda a=a^2+\frac12y\cdot\nabla a^2\) and \(\mathrm{div}(yQ^2)=2Q^2+2Q\,y\cdot\nabla Q\)). The same holds for \(b\) with \(Q^2\) in place of \(3Q^2\) and \(W_2\) in place of \(W_1\). Moreover

\[ a\Lambda a+b\Lambda b-\nu b\Lambda a-\nu a\Lambda b=\tfrac12\mathrm{div}\big(y(a^2+b^2-2\nu ab)\big),\qquad a^2+b^2-2\nu ab=2(1-\nu)p^2+2(1+\nu)q^2 . \]

So \(\int_{B_R}(|\nabla a|^2+W_1a^2+|\nabla b|^2+W_2b^2)\) is a sum of boundary terms, which are bounded by \(C\big(R\oint|\nabla(a,b)|^2+\oint|(a,b)||\nabla(a,b)|+R|1-\nu|\oint p^2\big)+O(e^{-\epsilon'R})\). By (1.10) (in case (ii): \(p\) bounded, \(\nabla p=O(|y|^{-2})\), \(\nu=1\)) they tend to \(0\) as \(R\to\infty\).

*Step 4: conclusion.* By (1.9), (1.5), and integration by parts (one factor decays exponentially)

\[ (a,Q)=\tfrac1\nu(b,L_-Q)=0,\quad (a,y_jQ)=\tfrac1\nu(b,-2\partial_jQ)=-\tfrac2{\nu^2}(a,L_+\partial_jQ)=0,\quad (b,\partial_jQ)=0,\quad (b,Q_1)=\tfrac1\nu(a,-2Q)=0 . \]

Let \(\alpha:=(a,Q_1)\), \(\beta:=(b,Q_2)\) and

\[ \varepsilon_1:=a-\frac\alpha{q_1}Q_1,\qquad \varepsilon_2:=b+\frac\beta{q_1}Q ,\qquad q_1=\|Q_1\|_{L^2}^2 . \]

By (1.2) and parity all conditions (1.6) hold: \((\varepsilon_1,Q_1)=\alpha-\alpha=0\), \((\varepsilon_2,Q_2)=\beta+\frac\beta{q_1}(-q_1)=0\), and the others are clear. By (1.7) (one factor decays exponentially)

\[ (\mathsf L_1a,Q_1)=\tfrac12\big[(\Lambda a,-2Q)+\nu(b,Q_2)\big]=\alpha+\tfrac12\nu\beta,\quad (\mathsf L_1Q_1,Q_1)=2q_1,\quad (\mathsf L_2b,Q)=\tfrac12\nu(a,Q_1)=\tfrac12\nu\alpha,\quad (\mathsf L_2Q,Q)=0 . \]

Therefore, with Step 3,

\[ H(\varepsilon,\varepsilon)=0-\frac{2\alpha}{q_1}\Big(\alpha+\frac{\nu\beta}2\Big)+\frac{\alpha^2}{q_1^2}\,2q_1+\frac{2\beta}{q_1}\cdot\frac{\nu\alpha}2=0 . \]

\(\varepsilon_i\) is bounded and \(\nabla\varepsilon_i\in L^2\). By Corollary 1.2 \(\varepsilon=0\), so \(b=-\frac\beta{q_1}Q\). Then \(\nu a=L_-b=0\) and \(\nu b=L_+a=0\), so \(a=b=0\). \(\square\)

### 1.4 The generalised kernel

Since \(|y|^2Q\) is radial, it is orthogonal to \(\ker L_+\), and there is a unique radial \(\rho\in H^2\) with \(L_+\rho=|y|^2Q\); \(\rho\) and its derivatives are \(O(e^{-|y|/2})\). By (1.5), and because \((|y|^2Q,Q_1)=\int|y|^2Q^2+\frac12\int|y|^2y\cdot\nabla Q^2=-\int|y|^2Q^2\),

\[ (Q,\rho)=-\tfrac12(L_+Q_1,\rho)=-\tfrac12(Q_1,|y|^2Q)=\tfrac12\int|y|^2Q^2\ne0 . \tag{1.11}\]

**Lemma 1.5.** *The space \(N_0:=\bigcup_{j\ge1}\{f\in H^{2j}(\mathbb R^2;\mathbb C):A^jf=0\}\) has real dimension \(8\); it is spanned by*

\[ iQ,\quad \partial_1Q,\ \partial_2Q,\quad Q_1,\quad iy_1Q,\ iy_2Q,\quad i|y|^2Q,\quad \rho, \]

*and \(A^4=0\) on \(N_0\). The form \(\omega\) is non-degenerate on \(N_0\times N_0\).*

*Proof.* By (1.5) and \(A(a+ib)=L_-b-iL_+a\): \(A(iQ)=A(\partial_jQ)=0\), \(AQ_1=2iQ\), \(A(iy_jQ)=-2\partial_jQ\), \(A(i|y|^2Q)=-4Q_1\), \(A\rho=-i|y|^2Q\). So the span \(N_*\) of the eight functions satisfies \(AN_*\subset N_*\), \(A^4N_*=0\), \(N_*\subset N_0\). By Lemma 1.3 \(\ker A=\mathrm{span}(iQ,\partial_1Q,\partial_2Q)\subset N_*\). Suppose \(f=a+ib\in H^2\) and \(Af\in N_*\); we show \(f\in N_*\), which gives \(N_0=N_*\) by induction. Write \(Af=c_1Q_1+\sum_jd_j\partial_jQ+c_2\rho+i(c_3Q+\sum_je_jy_jQ+c_4|y|^2Q)\). Then \(L_-b=c_1Q_1+\sum d_j\partial_jQ+c_2\rho\); taking the scalar product with \(Q\) we get \(c_2(\rho,Q)=0\), so \(c_2=0\). And \(-L_+a=c_3Q+\sum e_jy_jQ+c_4|y|^2Q\); the scalar product with \(\partial_iQ\) gives \(e_i=0\). So \(Af\) is a combination of \(Q_1,\partial_jQ,iQ,i|y|^2Q\), which are images under \(A\) of elements of \(N_*\), and \(f\in N_*+\ker A=N_*\).

The matrix of \(\omega\): \(\omega(a+ib,c+id)=\int(bc-ad)\). By parity and (1.2) the only non-zero pairings of basis elements are \(\omega(iQ,\rho)=(Q,\rho)\ne0\), \(\omega(Q_1,i|y|^2Q)=-(Q_1,|y|^2Q)\ne0\), \(\omega(\partial_jQ,iy_jQ)=-(\partial_jQ,y_jQ)=\frac12\|Q\|_{L^2}^2\ne0\), and possibly \(\omega(\rho,i|y|^2Q)\). So \(\omega\) is non-degenerate. \(\square\)

Let \((n_j)_{j\le8}\) be a basis of \(N_0\) and \((m_j)\) the basis of \(N_0\) with \(\omega(n_i,m_j)=\delta_{ij}\). Put

\[ P_0f:=\sum_{j=1}^8\omega(f,m_j)n_j,\qquad P_c:=I-P_0 . \tag{1.12}\]

\(P_0\) is the projection onto \(N_0\) along \(\{f:\omega(f,n)=0\ \forall n\in N_0\}\). By (1.4) \(P_0\) commutes with \(A\) and with \(U(\tau)\), and \(\omega(P_0f,g)=\omega(f,P_0g)\). On \(N_0\) the group \(U(\tau)\) is a polynomial in \(\tau\) of degree \(\le3\).

### 1.5 Bounds in Sobolev spaces

**Lemma 1.6.** *For every \(m\in[0,\infty)\) there is \(C_m\) with \(\|U(\tau)P_cf\|_{H^m}\le C_m\|f\|_{H^m}\) for all \(\tau\in\mathbb R\), \(f\in H^m(\mathbb R^2;\mathbb C)\).*

*Proof.* *Coercivity.* There is \(c_0>0\) with

\[ \langle\mathfrak Lf,f\rangle:=(L_+a,a)+(L_-b,b)\ \ge\ c_0\|f\|_{H^1}^2,\qquad f=a+ib\in H^1,\ P_0f=0 . \tag{1.13}\]

\(P_0f=0\) means in particular \((a,Q)=(a,|y|^2Q)=(a,y_jQ)=0\) and \((b,Q_1)=(b,\rho)=(b,\partial_jQ)=0\). By Lemma 1.3 both forms are \(\ge0\). If (1.13) fails, there is a sequence \(a_n\) with these orthogonality properties, \(\|a_n\|_{H^1}=1\), \((L_+a_n,a_n)\to0\) (or a sequence \(b_n\) for \(L_-\)). Let \(a_n\rightharpoonup a\) in \(H^1\). Then \(3\int Q^2a^2=\lim3\int Q^2a_n^2=1\), so \(a\ne0\), and \((L_+a,a)\le0\). So \(a\) minimises the form \((L_+\cdot,\cdot)\) on \(\{(\cdot,Q)=0\}\), \(L_+a=cQ\), \(a=-\frac c2Q_1+\sum d_j\partial_jQ\). From \((a,|y|^2Q)=0\) and (1.11) \(c=0\), and from \((a,y_jQ)=0\) \(d_j=0\): a contradiction. For \(b_n\): the limit \(b\ne0\) satisfies \(L_-b=0\), \(b=cQ\), and \((b,\rho)=0\) gives \(c=0\), a contradiction.

*Odd \(m\).* For \(f\in H^3\), \(P_0f=0\), \(v=U(\tau)f\): \(\frac{d}{d\tau}\langle\mathfrak Lv,v\rangle=2\mathrm{Re}\langle\mathfrak Lv,Av\rangle=2\mathrm{Re}\langle\mathfrak Lv,-i\mathfrak Lv\rangle=0\). With (1.13) and density \(\|U(\tau)P_cf\|_{H^1}\le C\|f\|_{H^1}\). Since \(A^j\) commutes with \(U(\tau)P_c\), \(\|A^jU(\tau)P_cf\|_{H^1}\le C\|A^jP_cf\|_{H^1}\le C\|f\|_{H^{2j+1}}\). As \(\|g\|_{H^{s+2}}\le C\|A_0g\|_{H^s}\le C(\|Ag\|_{H^s}+\|g\|_{H^s})\), induction gives \(\|g\|_{H^{2j+1}}\le C(\|A^jg\|_{H^1}+\|g\|_{H^1})\), and the claim holds for \(m=2j+1\).

*The other \(m\).* By (1.4) \(\omega(U(\tau)P_cf,g)=\omega(f,U(-\tau)P_cg)\). So the bound for \(m=1\) gives a bound in \(H^{-1}\), uniform in \(\tau\). Interpolate between \(H^{-1}\) and \(H^{2j+1}\). (The operator \(B=U(\tau)P_c\) is only real-linear. It is the sum of the complex-linear operator \(f\mapsto\frac12(Bf-iB(if))\) and the antilinear operator \(f\mapsto\frac12(Bf+iB(if))\). Both satisfy the same bounds as \(B\), and interpolation is applied to each of them.) \(\square\)

---

## 2. The resolvent on the continuous spectrum

### 2.1 Vector notation, weighted spaces

For \(f:\mathbb R^2\to\mathbb C\) let \(\vec f:=(f,\bar f)^T\). By (1.3) \(\overrightarrow{Af}=-i\mathcal H\vec f\) with

\[ \mathcal H=\mathcal H_0+V,\quad \mathcal H_0=\begin{pmatrix}-\Delta+1&0\\0&\Delta-1\end{pmatrix},\quad V=\begin{pmatrix}-2Q^2&-Q^2\\Q^2&2Q^2\end{pmatrix};\qquad \sigma_1=\begin{pmatrix}0&1\\1&0\end{pmatrix},\ \sigma_3=\begin{pmatrix}1&0\\0&-1\end{pmatrix}. \]

We have \(\sigma_1\mathcal H\sigma_1=-\mathcal H\), \((\mathsf Vf)=-(V\vec f)_1\), and \(\sigma_3V\) is real and symmetric. A function \(\Psi=(\psi_1,\psi_2)^T\) satisfies \((\mathcal H-\nu)\Psi=0\) if and only if \(p=\psi_1\), \(q=\psi_2\) satisfy (1.8). So Lemma 1.4 says: *\(\mathcal H\) has no eigenvalue in \(\mathbb C\setminus\{0\}\) (with eigenfunctions in \(L^2\)), and no threshold resonance at \(\nu=1\)*, that is, no solution \(\Psi\ne0\) of \((\mathcal H-1)\Psi=0\) with the behaviour at infinity described in Lemma 1.4(ii). (Solutions with \(\psi_1\sim c\log|y|\), \(c\ne0\), are not excluded. They exist, for example \(\tilde\Psi_0\) in Proposition 2.2, and they do no harm.)

Fix the weight and the spaces

\[ \varrho(y):=e^{-\langle y\rangle/8},\qquad \mathbb E:=\{u:\varrho u\in L^2(\mathbb R^2)\},\qquad \mathbb E':=\{u:\varrho^{-1}u\in L^2(\mathbb R^2)\}, \tag{2.1}\]

with the norms \(\|\varrho u\|_{L^2}\), \(\|\varrho^{-1}u\|_{L^2}\); the same letters are used for vector valued functions. \(|\partial^\alpha\varrho^{\pm1}|\le C_\alpha\varrho^{\pm1}\). For integers \(m\ge0\) let \(\mathbb E^m,\mathbb E'^m\) be the spaces with norms \(\|\varrho u\|_{H^m}\), \(\|\varrho^{-1}u\|_{H^m}\). Multiplication by \(Q^2\), or by \(Q\varrho^{-1}\), is bounded \(\mathbb E^m\to\mathbb E'^m\), since \(Q\varrho^{-3}\) is bounded with all derivatives.

**Free resolvents.** For \(k>0\) let \(R_0^\pm(k):=(-\Delta-k^2\mp i0)^{-1}\), \(\mathcal R(k):=(-\Delta+2+k^2)^{-1}\), with the convolution kernels \(\frac i4H_0^{(1)}(k|x|)\) (for \(R_0^+\)), \(-\frac i4H_0^{(2)}(k|x|)\) (for \(R_0^-\)), and \(\frac1{2\pi}K_0((2+k^2)^{1/2}|x|)\). Put

\[ \mathbf R_0^\pm(k):=\mathrm{diag}\big(R_0^\pm(k),-\mathcal R(k)\big)=\big(\mathcal H_0-(1+k^2)\mp i0\big)^{-1},\qquad D_\pm(k):=1+\mathbf R_0^\pm(k)V . \]

We use the following standard facts on Bessel functions: \(H_0^{(1)}=J_0+iY_0=\overline{H_0^{(2)}}\) on \((0,\infty)\);

\[ H_0^{(1)}(z)=e^{iz}h(z),\quad |h^{(j)}(z)|\le C_jz^{-\frac12-j}\ (z\ge1),\quad h(z)=\big(\tfrac2{\pi z}\big)^{\frac12}e^{-i\pi/4}\big(1+O(z^{-1})\big), \tag{2.2}\]

with an expansion that may be differentiated; and \(\frac\pi2Y_0(z)=(\log\frac z2+\gamma)J_0(z)+\mathsf F(z)\) with an even entire function \(\mathsf F\), \(\mathsf F(0)=0\). So for \(0<z\le1\): \(|H^{(1)}_0(z)|\le C(1+|\log z|)\), \(|\partial_z^jH_0^{(1)}(z)|\le C_jz^{-j}\) \((j\ge1)\).

**Lemma 2.1.** *(a) \(\mathbf R_0^\pm(k):\mathbb E'\to\mathbb E\) is a Hilbert–Schmidt operator which depends smoothly on \(k>0\), and for \(k\ge k_1>0\), \(j\ge0\): \(\|\partial_k^j\mathbf R^\pm_0(k)\|_{\mathbb E'\to\mathbb E}\le C_{j,k_1}k^{-1/2}\).*

*(b) Let \(c_*\in\mathbb C\) and \(\lambda_k:=-\frac1{2\pi}\log k+c_*\). There is \(k_0>0\) such that for \(0<k<k_0\)*

\[ R_0^+(k)=\tilde R(k^2)+\lambda_k\mathcal J(k^2),\qquad R_0^-(k)=\tilde R(k^2)+(\lambda_k-\tfrac i2)\mathcal J(k^2), \tag{2.3}\]

*where \(\tilde R(s)\), \(\mathcal J(s)\) and \(\mathcal R\) (as a function of \(s=k^2\)) are analytic functions of \(s\), \(|s|<k_0^2\), with values in the Hilbert–Schmidt operators \(\mathbb E'\to\mathbb E\). \(\mathcal J(k^2)\) has the kernel \(J_0(k|x-y|)=\frac1{2\pi}\int_{S^1}e^{ik\omega\cdot(x-y)}d\omega\), and \(\tilde R(0)\) has the kernel \(-\frac1{2\pi}\log|x-y|+c'\) with \(c'=\frac i4-\frac1{2\pi}(\gamma-\log2)-c_*\).*

*Proof.* (a) A convolution operator with kernel \(G(x-y)\) has as an operator \(\mathbb E'\to\mathbb E\) the Hilbert–Schmidt norm \((\iint\varrho(x)^2|G(x-y)|^2\varrho(y)^2dxdy)^{1/2}\). By (2.2), with \(r=|x-y|\), \(|\partial_k^jH_0^{(1)}(kr)|\le C_jr^j(kr)^{-1/2}\) for \(kr\ge1\) and \(\le C_j(k^{-j}+|\log kr|)\) for \(kr\le1\). The square integral over \(kr\ge1\) is \(\le C_jk^{-1}\), the one over \(kr\le1\) is \(\le C_{j,k_1}k^{-2}\). For \(K_0(\mu r)\), \(\mu=(2+k^2)^{1/2}\), use \(\int|\partial_\mu^jK_0(\mu|x|)|^2dx=C_j\mu^{-2-2j}\).

(b) From the formula for \(Y_0\), \(\frac i4H_0^{(1)}(kr)-\lambda_kJ_0(kr)=J_0(kr)\big[\frac i4-\frac1{2\pi}(\log r+\gamma-\log2)-c_*\big]-\frac1{2\pi}\mathsf F(kr)\), and \(-\frac i4H_0^{(2)}=\frac i4H_0^{(1)}-\frac i2J_0\). The functions \(J_0(\sqrt sr)\) and \(\mathsf F(\sqrt sr)\) are entire in \(s\) and bounded by \(e^{2|s|^{1/2}r}\le e^{r/16}\) for \(|s|\le k_0^2\), \(k_0\le\frac1{32}\) (for \(\mathsf F\) use the power series: \(|\mathsf F(z)|\le\sum_{m\ge1}\frac{(|z|/2)^{2m}}{(m!)^2}(1+\frac12+\dots+\frac1m)\le\sum_m\frac{|z|^{2m}}{(m!)^2}\le e^{2|z|}\)). So the kernels are analytic in \(s\) with values in \(L^2(\varrho(x)^2\varrho(y)^2dxdy)\). For \(\mathcal R\) this is clear. \(\square\)

### 2.2 The inverse of \(D_\pm(k)\)

Let \(P_1\) be the projection onto the first component, \(\mathsf e_1=(1,0)^T\) (as a constant function an element of \(\mathbb E\)), and \(\tilde{\mathbf R}(s):=\mathrm{diag}(\tilde R(s),-\mathcal R)\), \(\tilde D(s):=1+\tilde{\mathbf R}(s)V\), \(s=k^2\). Define the functional \(\varphi(\Psi):=\int(V\Psi)_1dy\) on \(\mathbb E\). By (2.3)

\[ D_+(k)=\tilde D(k^2)+\lambda_k\mathcal J(k^2)P_1V,\qquad \mathcal J(0)P_1V\Psi=\varphi(\Psi)\mathsf e_1 . \tag{2.4}\]

**Proposition 2.2.** *(a) For \(k>0\) the operators \(D_\pm(k)\) are invertible in \(\mathbb E\). Let \(M_\pm(k):=D_\pm(k)^{-1}\).*

*(b) For a suitable choice of \(c_*\) the operator \(\tilde D(0)\) is invertible in \(\mathbb E\), and with \(\tilde\Psi_0:=\tilde D(0)^{-1}\mathsf e_1\)*

\[ t_0:=\varphi(\tilde\Psi_0)\ne0 . \tag{2.5}\]

*(c) \(\|\partial_k^jM_\pm(k)\|_{\mathbb E\to\mathbb E}\le C_j\max(1,k^{-j})\) for all \(k>0\), \(j\ge0\).*

*Proof.* (a) \(\mathbf R_0^\pm(k)V\) is compact in \(\mathbb E\), so it is enough to show that \(\Psi=-\mathbf R_0^\pm(k)V\Psi\), \(\Psi\in\mathbb E\), implies \(\Psi=0\). By elliptic regularity \(\Psi\) is smooth, \(|\partial^\alpha\Psi|\le C_\alpha e^{|y|/4}\), \(f:=V\Psi=O(e^{-|y|})\) with all derivatives, and \((\mathcal H-1-k^2)\Psi=0\). Since \(\sigma_3V\) is real and symmetric, \(\int f\cdot\overline{\sigma_3\Psi}=\int\sigma_3V\Psi\cdot\overline\Psi\) is real. On the other hand it is \(-\int f\cdot\overline{\sigma_3\mathbf R_0^\pm(k)f}=-\int f_1\overline{R_0^\pm(k)f_1}-\int f_2\overline{\mathcal R(k)f_2}\), with imaginary part \(\pm c\int_{S^1}|\hat f_1(k\omega)|^2d\omega\), \(c>0\). So \(\hat f_1=0\) on \(|\xi|=k\). As in Step 2 of the proof of Lemma 1.4 \(\psi_1=-R_0^\pm(k)f_1=O(|y|^{-3/2})\), and \(\psi_2\) decays exponentially. So \(\Psi\in L^2\), and \(\Psi=0\) by Lemma 1.4(i) with \(\nu=1+k^2\).

(b) *Claim: if \(\Psi\in\mathbb E\), \(\tilde D(0)\Psi=\beta\mathsf e_1\) with \(\beta\in\mathbb C\), and \(\varphi(\Psi)=0\), then \(\Psi=0\)* (for every choice of \(c_*\)). Indeed \(\Psi=\beta\mathsf e_1-\tilde{\mathbf R}(0)f\), \(f=V\Psi=O(e^{-|y|})\) with derivatives, \((\mathcal H-1)\Psi=0\), and as \(\int f_1=\varphi(\Psi)=0\), \(\psi_1=\beta+\frac1{2\pi}\int\log|x-y|f_1(y)dy=\beta+O(|x|^{-1})\), \(\nabla\psi_1=O(|x|^{-2})\), while \(\psi_2=\mathcal R(0)f_2=O(e^{-\epsilon|x|})\) with \(\nabla\psi_2\). By Lemma 1.4(ii) \(\Psi=0\).

Let \(\tilde D^{(1)},\tilde D^{(2)}\) be the operators \(\tilde D(0)\) for two different values of \(c_*\); by Lemma 2.1(b) \(\tilde D^{(1)}-\tilde D^{(2)}=\kappa'\mathsf e_1\varphi(\cdot)\) with \(\kappa'\ne0\). Suppose that both are not injective: \(\tilde D^{(i)}\Psi^{(i)}=0\), \(\Psi^{(i)}\ne0\). By the claim \(\varphi(\Psi^{(i)})\ne0\), and we may assume \(\varphi(\Psi^{(i)})=1\). Then \(\tilde D^{(1)}(\Psi^{(1)}-\Psi^{(2)})=-\kappa'\mathsf e_1\) and \(\varphi(\Psi^{(1)}-\Psi^{(2)})=0\). By the claim \(\Psi^{(1)}=\Psi^{(2)}\), so \(\kappa'=0\), a contradiction. So \(\tilde D(0)\), which is \(1\) plus a compact operator, is invertible for all \(c_*\) with at most one exception. If \(t_0=0\), then the claim, applied to \(\tilde\Psi_0\), gives \(\tilde\Psi_0=0\), which is impossible since \(\tilde D(0)\tilde\Psi_0=\mathsf e_1\).

*From now on \(c_*\) is fixed such that \(\tilde D(0)\) is invertible.*

(c) *Large \(k\).* By Lemma 2.1(a) \(\|\mathbf R_0^\pm(k)V\|_{\mathbb E\to\mathbb E}\to0\) for \(k\to\infty\); with (a) and continuity \(\|M_\pm(k)\|\le C\) for \(k\ge k_1\), for every \(k_1>0\). Since \(\partial_kM=-M(\partial_k\mathbf R_0)VM\), all derivatives are bounded on \([k_1,\infty)\).

*Small \(k\).* We treat \(M_+\); for \(M_-\) replace \(\lambda_k\) by \(\lambda_k-\frac i2\). By (2.4) and Lemma 2.1(b), \(D_+(k)=B(\lambda_k)+\mathcal E_k\) with

\[ B(\lambda):=\tilde D(0)+\lambda\,\mathsf e_1\varphi(\cdot),\qquad \mathcal E_k:=\tilde D(k^2)-\tilde D(0)+\lambda_k(\mathcal J(k^2)-\mathcal J(0))P_1V,\qquad \|\partial_k^j\mathcal E_k\|\le C_jk^{2-j}(1+|\log k|). \]

If \(1+\lambda t_0\ne0\), then \(B(\lambda)\) is invertible and

\[ B(\lambda)^{-1}=\tilde D(0)^{-1}-\frac\lambda{1+\lambda t_0}\,\tilde\Psi_0\,\varphi(\tilde D(0)^{-1}\cdot) . \tag{2.6}\]

Since \(|\lambda_k|\to\infty\) for \(k\to0\) and \(\partial_k\lambda_k=-\frac1{2\pi k}\), the functions \((1+\lambda_kt_0)^{-1}\) and \(\lambda_k(1+\lambda_kt_0)^{-1}=\frac1{t_0}(1-(1+\lambda_kt_0)^{-1})\) are bounded for small \(k\), and their \(j\)-th derivatives are \(O(k^{-j})\). So \(\|\partial_k^jB(\lambda_k)^{-1}\|\le C_jk^{-j}\), and \(M_+(k)=(1+B(\lambda_k)^{-1}\mathcal E_k)^{-1}B(\lambda_k)^{-1}\) satisfies the same bounds for \(0<k\le k_1\), if \(k_1\) is small. \(\square\)

### 2.3 Local smoothing and the wave operators

**Lemma 2.3.** *For every even \(m\ge0\) there is \(C_m\) with*

\[ \int_0^\infty\|\varrho U_0(\tau)f\|_{H^m}^2d\tau+\int_0^\infty\|\varrho U(\tau)P_cf\|_{H^m}^2d\tau\le C_m\|f\|_{H^m}^2,\qquad f\in H^m, \tag{2.7}\]

*and, for \(G\in L^2\big((\tau,\infty);\mathbb E'^m\big)\),*

\[ \Big\|\int_\tau^\infty U(\tau-s)P_cG(s)\,ds\Big\|_{H^m}+\Big\|\int_\tau^\infty U_0(\tau-s)G(s)\,ds\Big\|_{H^m}\le C_m\Big(\int_\tau^\infty\|\varrho^{-1}G(s)\|_{H^m}^2ds\Big)^{1/2}, \tag{2.8}\]

*where the integrals in (2.8) are the limits in \(H^m\) of the integrals over \((\tau,\tau')\) for \(\tau'\to\infty\); they converge absolutely if also \(G\in L^1((\tau,\infty);\mathbb E'^m)\). For the free group and \(m=0\) every bounded weight in \(L^2\) is allowed: if \(\varrho_1>0\) and \(\varrho_1\in L^2\cap L^\infty(\mathbb R^2)\), then for \(f\in L^2\) and for \(G\) with \(\varrho_1^{-1}G\in L^2((\tau,\infty);L^2)\) (with the same meaning of the integral)*

\[ \int_0^\infty\|\varrho_1U_0(\tau)f\|_{L^2}^2d\tau\le C\|\varrho_1\|_{L^2}^2\|f\|_{L^2}^2,\qquad\Big\|\int_\tau^\infty U_0(\tau-s)G(s)\,ds\Big\|_{L^2}\le C\|\varrho_1\|_{L^2}\Big(\int_\tau^\infty\|\varrho_1^{-1}G(s)\|_{L^2}^2ds\Big)^{1/2}. \]

*Proof.* *Reduction to \(m=0\).* Since \(\varrho\) has bounded logarithmic derivatives, \(\|\varrho u\|_{H^{s+2}}\le C(\|\varrho A_0u\|_{H^s}+\|\varrho u\|_{H^s})\), hence \(\|\varrho u\|_{H^{2j}}\le C\sum_{i\le j}\|\varrho A^iu\|_{L^2}\), and the same without weight and with \(A_0\) in place of \(A\). \(A^i\) commutes with \(U(\tau)P_c\), and \(\|A^if\|_{L^2}\le C\|f\|_{H^{2i}}\), \(\|\varrho^{-1}A^iG\|_{L^2}\le C\|\varrho^{-1}G\|_{H^{2i}}\). So \(m=0\) suffices.

*The free group.* For every \(y\) we have \(e^{i\tau\Delta}f(y)=\frac12(2\pi)^{-2}\int_0^\infty e^{-i\tau s}G_y(s)ds\), \(G_y(k^2)=\int_{S^1}e^{ik\omega\cdot y}\hat f(k\omega)d\omega\). By Plancherel's theorem in \(\tau\) and the Cauchy–Schwarz inequality on \(S^1\), \(\int_{\mathbb R}|e^{i\tau\Delta}f(y)|^2d\tau\le C\int_0^\infty\int_{S^1}|\hat f(k\omega)|^2d\omega\,k\,dk=C'\|f\|_{L^2}^2\) for every \(y\). Multiply by \(\varrho(y)^2\), or by \(\varrho_1(y)^2\), and integrate.

*The perturbed group.* Let \(f\in L^2\), \(P_0f=0\), \(\epsilon\in(0,1]\). By Lemma 1.6 and Plancherel's theorem

\[ \int_0^\infty e^{-2\epsilon\tau}\|\varrho\overrightarrow{U(\tau)f}\|_{L^2}^2d\tau=\frac1{2\pi}\int_{\mathbb R}\|\varrho(\mathcal H-\nu-i\epsilon)^{-1}\vec f\|_{L^2}^2d\nu . \tag{2.9}\]

(i) \(|\nu|\le\frac34\). \(\mathcal H\) is a relatively compact perturbation of \(\mathcal H_0\), and \(\sigma(\mathcal H_0)=(-\infty,-1]\cup[1,\infty)\); so in the complement of this set the spectrum of \(\mathcal H\) in \(L^2(\mathbb R^2;\mathbb C^2)\) consists of isolated eigenvalues, and by Lemma 1.4 there is none except \(0\). The generalised kernel of \(\mathcal H\) is the complex span of \(\{\vec n:n\in N_0\}\) (if \(\mathcal H^jF=0\) then also \(\mathcal H^j\sigma_1\overline F=0\), and \(F+\sigma_1\overline F\), \(i(F-\sigma_1\overline F)\) are of the form \(\vec n\)). Let \(\mathsf K:=\{F:\int F\cdot\sigma_3\overline{\vec n}\,dy=0\ \forall n\in N_0\}\). Since \(\mathcal H^*=\sigma_3\mathcal H\sigma_3\), \(\mathsf K\) is the orthogonal complement of the generalised kernel of \(\mathcal H^*\), and this is the kernel of the Riesz projection of \(\mathcal H\) belonging to the eigenvalue \(0\). So \(\mathsf K\) is closed and invariant, and \(\mathcal H\) restricted to \(\mathsf K\) has no spectrum in \(\{|\mathrm{Re}z|<1\}\); the resolvent on \(\mathsf K\) is analytic there, and therefore bounded for \(|\mathrm{Re}z|\le\frac34\), \(0\le\mathrm{Im}z\le1\). Finally \(\vec f\in\mathsf K\), because \(\int\vec f\cdot\sigma_3\overline{\vec n}\,dy=2i\,\omega(f,n)=0\). So the part \(|\nu|\le\frac34\) of (2.9) is \(\le C\|f\|_{L^2}^2\).

(ii) \(\nu\ge\frac34\). For \(z=\nu+i\epsilon\) let \(k\in\mathbb C\), \(k^2=z-1\), \(\mathrm{Im}k>0\), \(\mathrm{Re}\,k\ge0\) (the choice with \(0\le\arg k\le\frac\pi2\)), \(\mathbf R_0(z)=(\mathcal H_0-z)^{-1}\). *Claim:* \(1+\mathbf R_0(z)V\) is invertible in \(\mathbb E\) and \(M(z)=(1+\mathbf R_0(z)V)^{-1}\) is bounded in \(\mathbb E\), uniformly for \(\mathrm{Re}z\ge\frac34\), \(0<\mathrm{Im}z\le1\). The first component of \(\mathbf R_0(z)\) has the kernel \(\frac i4H_0^{(1)}(k|x-y|)\), and (2.2) and the statements after it hold for complex arguments in \(\{0\le\arg z\le\frac\pi2\}\). So, as in Lemma 2.1, \(\mathbf R_0(z)\) has a continuous extension to the closed strip without the point \(z=1\), its norm tends to \(0\) as \(|z|\to\infty\), and (2.3) (with the branch of the logarithm which is real on \((0,\infty)\)) holds for small \(|k|\). If \(z\) is in the closed strip, \(z\notin[1,\infty)\), and \(\Psi=-\mathbf R_0(z)V\Psi\), \(\Psi\in\mathbb E\), then \(\Psi\in L^2\), \((\mathcal H-z)\Psi=0\), so \(\Psi=0\) by Lemma 1.4; for \(z\in(1,\infty)\) use Proposition 2.2(a). As \(\mathbf R_0(z)V\) is compact, \(1+\mathbf R_0(z)V\) is invertible. Near \(z=1\) the formula (2.6) and the argument after it give a uniform bound, since \(|\lambda_k|\to\infty\) as \(k\to0\). The claim follows by continuity and compactness.

If \(u=(\mathcal H-z)^{-1}\vec f\), then \(u+\mathbf R_0(z)Vu=\mathbf R_0(z)\vec f\), so \(u=M(z)\mathbf R_0(z)\vec f\) and \(\|\varrho u\|_{L^2}\le C\|\varrho\mathbf R_0(z)\vec f\|_{L^2}\). By (2.9) for \(\mathcal H_0\) and by the free estimate the part \(\nu\ge\frac34\) of (2.9) is \(\le C\|f\|_{L^2}^2\).

(iii) \(\nu\le-\frac34\). Since \(\mathcal H\) is real, \(\sigma_1\mathcal H\sigma_1=-\mathcal H\) and \(\sigma_1\overline{\vec f}=\vec f\), we have \((\mathcal H-z)^{-1}\vec f=-\sigma_1\overline{(\mathcal H+\bar z)^{-1}\vec f}\), and \(-\bar z=-\nu+i\epsilon\). So this part is equal to a part of case (ii). Let \(\epsilon\to0\) in (2.9).

*Proof of (2.8) for \(m=0\).* Let first \(G(s)=0\) for large \(s\). For \(h\in L^2\), by (1.4) and (2.7), \(|\omega(\int_\tau^\infty U(\tau-s)P_cG(s)ds,h)|=|\int_\tau^\infty\omega(G(s),U(s-\tau)P_ch)ds|\le C\|\varrho^{-1}G\|_{L^2((\tau,\infty);L^2)}\|h\|_{L^2}\). The same for \(U_0\), also with \(\varrho_1\) in place of \(\varrho\). For general \(G\) apply this to \(G1_{(\tau',\tau'')}\): the integrals over \((\tau',\tau'')\) tend to \(0\) for \(\tau',\tau''\to\infty\), so the limit exists, and it satisfies the same bound. \(\square\)

**Lemma 2.4.** *The strong limits in \(L^2(\mathbb R^2;\mathbb C)\)*

\[ \mathcal W=\lim_{\tau\to\infty}U(-\tau)P_cU_0(\tau),\qquad \Omega=\lim_{\tau\to\infty}U_0(-\tau)U(\tau)P_c \]

*exist. They are bounded real-linear operators in \(H^m\) for every even \(m\ge0\), and*

\[ \Omega\mathcal W=1,\qquad \mathcal W\Omega=P_c,\qquad U(\tau)\mathcal W=\mathcal WU_0(\tau),\qquad \lim_{\tau\to\infty}\|U(\tau)\mathcal Wg-U_0(\tau)g\|_{L^2}=0,\qquad \omega(\Omega f,g)=\omega(f,\mathcal Wg) . \tag{2.10}\]

*Moreover, for \(g\in L^2\), \(v(\tau)=U(\tau)\mathcal Wg\): \(v(\tau)=U_0(\tau)g-i\int_\tau^\infty U_0(\tau-s)\mathsf Vv(s)ds\) (the integral converges in \(L^2\)).*

*Proof.* \(\frac d{d\tau}U(-\tau)P_cU_0(\tau)g=-U(-\tau)P_c\big(i\mathsf VU_0(\tau)g\big)\) for \(g\in H^{m+2}\); the integrated formula holds for all \(g\in H^m\), because both sides are continuous in \(g\). By (2.8) and (2.7) the integral of the right side over \((\tau_1,\tau_2)\) has \(H^m\)-norm \(\le C\big(\int_{\tau_1}^{\tau_2}\|\varrho^{-1}\mathsf VU_0(s)g\|_{H^m}^2ds\big)^{1/2}\le C\big(\int_{\tau_1}^{\tau_2}\|\varrho U_0(s)g\|_{H^m}^2ds\big)^{1/2}\to0\) for \(\tau_1,\tau_2\to\infty\). So the first limit exists in \(H^m\). The second one is treated in the same way with \(\frac d{d\tau}U_0(-\tau)U(\tau)P_cf=iU_0(-\tau)\mathsf VU(\tau)P_cf\). As \(\|U(\tau)P_c\|\) is bounded, \(\|U(\tau)\mathcal Wg-P_cU_0(\tau)g\|_{L^2}\to0\), and \(P_0U_0(\tau)g\to0\), because \(U_0(\tau)g\rightharpoonup0\) weakly and \(P_0\) has finite rank. This gives the limit in (2.10). Then \(\Omega\mathcal Wg=\lim U_0(-\tau)U(\tau)\mathcal Wg=g\). Similarly \(\|U_0(\tau)\Omega f-U(\tau)P_cf\|\to0\), and \(\mathcal W\Omega f=\lim U(-\tau)P_cU_0(\tau)\Omega f=P_cf\). The relation \(U(\sigma)\mathcal W=\mathcal WU_0(\sigma)\) follows from the definition. By (1.4) \(\omega(U_0(-\tau)U(\tau)P_cf,g)=\omega(f,U(-\tau)P_cU_0(\tau)g)\); let \(\tau\to\infty\). Finally \(\frac d{ds}U_0(-s)v(s)=iU_0(-s)\mathsf Vv(s)\) and \(U_0(-s)v(s)\to g\). \(\square\)

### 2.4 Stationary representation

For \(\vec k=k\omega\), \(k>0\), \(\omega\in S^1\), let \(\Psi_\pm(\cdot;\vec k):=M_\pm(k)(e^{i\vec k\cdot y}\mathsf e_1)\in\mathbb E\). Then \((\mathcal H-1-k^2)\Psi_\pm=0\), and since \(V\) is real and \(\overline{R_0^-(k)}=R_0^+(k)\),

\[ \overline{\Psi_-(y;\vec k)}=\Psi_+(y;-\vec k). \tag{2.11}\]

We use \(\hat f(\xi)=\int e^{-i\xi\cdot y}f(y)dy\). For \(g\in H^2\) put, for almost every \(k>0\),

\[ \Phi_g(y;k):=(2\pi)^{-2}\int_{S^1}e^{ik\omega\cdot y}\hat g(k\omega)d\omega,\qquad \Upsilon_g(k):=M_-(k)\big(\Phi_g(k)\mathsf e_1\big)=(2\pi)^{-2}\int_{S^1}\Psi_-(\cdot;k\omega)\hat g(k\omega)d\omega . \tag{2.12}\]

In the following, *c.s.* means \(\sigma_1\) times the complex conjugate of the preceding term.

**Lemma 2.5.** *For \(g\in H^2\) and \(\tau\ge0\), as absolutely convergent integrals in \(\mathbb E\):*

\[ \overrightarrow{U(\tau)\mathcal Wg}=\int_0^\infty e^{-i\tau(1+k^2)}\Upsilon_g(k)\,k\,dk+c.s., \tag{2.13}\]

\[ \overrightarrow{U(\tau)\mathcal Wg-U_0(\tau)g}=-\int_0^\infty e^{-i\tau(1+k^2)}\mathbf R_0^-(k)V\Upsilon_g(k)\,k\,dk+c.s. \tag{2.14}\]

*For \(f\) with \(\langle y\rangle^2f\in L^2\) and almost every \(\vec k\)*

\[ \widehat{\Omega f}(\vec k)=\int\vec f\cdot\sigma_3\Psi_+(y;-\vec k)\,dy=\hat f(\vec k)-\big[(VM_+(k)\mathbf R_0^+(k)\vec f\,)_1\big]^\wedge(\vec k),\qquad k=|\vec k| . \tag{2.15}\]

*Proof.* *Step 1: \(\hat g\in C_c^\infty(\mathbb R^2\setminus0)\).* Let \(\mathbf v(\tau)\) be the integral in (2.13) and \(\vec v:=\mathbf v+\sigma_1\overline{\mathbf v}\). Since \(\mathcal H\) is real and \(\sigma_1\mathcal H\sigma_1=-\mathcal H\), \(i\partial_\tau\vec v=\mathcal H\vec v\), and \(\vec v\) has the form \((v,\bar v)\). By \(\Upsilon_g=\Phi_g\mathsf e_1-\mathbf R_0^-V\Upsilon_g\) and \(\int e^{-i\tau(1+k^2)}\Phi_gk\,dk=U_0(\tau)g\), \(\vec v-\overrightarrow{U_0(\tau)g}\) is the right side of (2.14). \(F(k):=V\Upsilon_g(k)\) is a \(C_c^\infty\)-function of \(k\in(0,\infty)\) with values in \(\mathbb E'\subset L^2\), so \(h(s):=\int e^{-is(1+k^2)}F(k)k\,dk\) and its analogue with \(\mathcal R(k)F_2(k)\) decay in \(L^2\) faster than any power of \(s\). Moreover

\[ -\int_0^\infty e^{-i\tau(1+k^2)}R_0^-(k)F_1(k)k\,dk=i\int_\tau^\infty U_0(\tau-s)h_1(s)ds . \]

(Insert the factor \(e^{-\epsilon(s-\tau)}\) and use \(\int_0^\infty e^{i\sigma(-\Delta-k^2+i\epsilon)}d\sigma=i(-\Delta-k^2+i\epsilon)^{-1}\); for \(\epsilon\to0\) the resolvents converge to \(R_0^-(k)\) in \(\mathcal L(\mathbb E',\mathbb E)\), uniformly for \(k\) in compact sets.) So \(\|v(\tau)-U_0(\tau)g\|_{L^2}\to0\) for \(\tau\to\infty\). By elliptic regularity (\((\mathcal H-1-k^2)\Upsilon_g(k)=0\), and similar equations for the derivatives in \(k\)) \(F\) is a \(C_c^\infty\)-function of \(k\) with values in every \(H^m\). So \(v\) is a \(C^1\)-function of \(\tau\) with values in \(H^2\) that solves \(\partial_\tau v=Av\), and \(v(\tau)=U(\tau)v(0)\). \(P_0v(\tau)\) is a polynomial in \(\tau\) which tends to \(0\) (Lemma 2.4 and its proof), so \(P_0v=0\), and \(\|U(\tau)(v(0)-\mathcal Wg)\|_{L^2}\to0\) by (2.10); by Lemma 1.6 for \(-\tau\) \(v(0)=\mathcal Wg\). This proves (2.13) and (2.14).

*Step 2: general \(g\in H^2\).* We have \(\|\Phi_g(k)\|_{\mathbb E}^2\le C\int_{S^1}|\hat g(k\omega)|^2d\omega\), \(\|\Upsilon_g(k)\|_{\mathbb E}\le C\|\Phi_g(k)\|_{\mathbb E}\), and \(\|\mathbf R_0^-(k)V\|_{\mathbb E\to\mathbb E}\le C(1+|\log k|)\). So the integrals in (2.13), (2.14) converge absolutely in \(\mathbb E\), and their norms are \(\le C\|g\|_{H^2}\) (Cauchy–Schwarz, \(\int(1+|\log k|)^2\langle k\rangle^{-4}k\,dk<\infty\)). Functions with \(\hat g\in C_c^\infty(\mathbb R^2\setminus0)\) are dense in \(H^2\), and both sides are continuous in \(g\).

*Step 3: (2.15).* Let \(\hat g\in C_c^\infty(\mathbb R^2\setminus0)\). By (2.13) with \(\tau=0\), \(\mathcal Wg=(2\pi)^{-2}\int\big[(\Psi_-)_1\hat g+\overline{(\Psi_-)_2\hat g}\big]d\vec k\). Insert this in \(\omega(f,\mathcal Wg)=\mathrm{Im}\int f\overline{\mathcal Wg}\) and use \(\mathrm{Im}(\hat g\int f(\Psi_-)_2)=-\mathrm{Im}(\overline{\hat g}\int\bar f\,\overline{(\Psi_-)_2})\):

\[ \omega(\Omega f,g)=\omega(f,\mathcal Wg)=(2\pi)^{-2}\mathrm{Im}\int\overline{\hat g(\vec k)}\Big(\int\vec f\cdot\sigma_3\overline{\Psi_-(y;\vec k)}dy\Big)d\vec k . \]

The integrals converge absolutely, since \(\mathbf R_0^\pm(k)V\Psi_\pm=O(\langle y\rangle^{-1/2})\), locally uniformly in \(k\in(0,\infty)\). The left side is \((2\pi)^{-2}\mathrm{Im}\int\widehat{\Omega f}\,\overline{\hat g}\,d\vec k\). As \(g\) and \(ig\) are allowed, the first equality in (2.15) follows with (2.11). For the second one insert \(\Psi_+(y;-\vec k)=e^{-i\vec k\cdot y}\mathsf e_1-\mathbf R_0^+(k)V\Psi_+(y;-\vec k)\); \(\mathbf R_0^+(k)\) is symmetric with respect to the bilinear form \(\int F\cdot\sigma_3G\), and so is \(VM_+(k)=V(1+\mathbf R_0^+V)^{-1}=(1+V\mathbf R_0^+)^{-1}V\), because \(\sigma_3V\) is symmetric. So \(\int\vec f\cdot\sigma_3\mathbf R_0^+VM_+(e^{-i\vec k\cdot y}\mathsf e_1)dy=\int(VM_+\mathbf R_0^+\vec f)\cdot\sigma_3\mathsf e_1e^{-i\vec k\cdot y}dy\). \(\square\)

---

## 3. Flat profiles

From now on \(N\) is a fixed even integer, \(N\ge8\), \(\kappa=\frac{N+1}2\) and \(T=\langle\tau\rangle=(1+\tau^2)^{1/2}\). Recall \(X_N=\{f\in H^N(\mathbb R^2;\mathbb C):\langle y\rangle^Nf\in L^2\}\), with the norm \(\|f\|_{H^N}+\|\langle y\rangle^Nf\|_{L^2}\). We use the interpolation inequality

\[ \sum_{b\le N}\|\langle y\rangle^{N-b}\nabla^bf\|_{L^2}\le C\|f\|_{X_N} \tag{3.1}\]

(integrate by parts in \(\int\langle y\rangle^{2N-2b}|\nabla^bf|^2\) and use induction). By (3.1) the Fourier transform is an isomorphism of \(X_N\). \(H^N(\mathbb R^2)\subset C^{N-2}\), and we put

\[ \mathbb F_N:=\{g\in X_N:\ \partial^\alpha\hat g(0)=0,\ |\alpha|\le N-2\}=\Big\{g\in X_N:\ \int y^\alpha g\,dy=0,\ |\alpha|\le N-2\Big\}. \tag{3.2}\]

This is a closed subspace, of real codimension \(2\cdot\frac{N(N-1)}2=N(N-1)\).

### 3.1 The norm \(\mathcal K\)

For a Hilbert space \(\mathsf H\) and \(\Phi:(0,\infty)\to\mathsf H\) let

\[ \|\Phi\|_{\mathcal K(\mathsf H)}:=\sum_{l=0}^N\big\|(k^{l-N}+k^{N-l})\,\partial_k^l\Phi\big\|_{L^2((0,\infty),k\,dk;\mathsf H)} . \tag{3.3}\]

*Multipliers.* If \(\mathfrak m(k):\mathsf H\to\mathsf H'\) satisfies \(\|\partial_k^j\mathfrak m(k)\|\le B\max(1,k^{-j})\) for \(j\le N\), then \(\|\mathfrak m\Phi\|_{\mathcal K(\mathsf H')}\le CB\|\Phi\|_{\mathcal K(\mathsf H)}\): for \(k\le1\) use \(k^{l-N}k^{-j}=k^{(l-j)-N}\), for \(k\ge1\) use \(k^{N-l}\le k^{N-(l-j)}\).

**Lemma 3.1.** *(a) Let \(G\in H^N(\mathbb R^2)\), \(\partial^\alpha G(0)=0\) for \(|\alpha|\le N-2\), and let \(\overline G(\xi):=\frac1{2\pi}\int_{S^1}G(|\xi|\omega)d\omega\). Then*

\[ \sum_{b\le N-1}\big\||\xi|^{-(N-1-b)}\nabla^bG\big\|_{L^2(|\xi|\le1)}+\sum_{b\le N}\big\||\xi|^{-(N-b)}\nabla^b\overline G\big\|_{L^2(\mathbb R^2)}\le C\|G\|_{H^N}. \]

*(b) If \(g\in\mathbb F_N\), then \(\|\Phi_g(y;\cdot)\|_{\mathcal K(\mathbb C)}\le C\langle y\rangle^N\|g\|_{X_N}\) for all \(y\in\mathbb R^2\), and \(\|\Phi_g\|_{\mathcal K(\mathbb E)}+\|\Upsilon_g\|_{\mathcal K(\mathbb E)}\le C\|g\|_{X_N}\) (see (2.12)).*

*Proof.* (a) By Taylor's formula and \(H^2(\mathbb R^2)\subset C^{0,1/2}\), \(|\nabla^bG(\xi)|\le C|\xi|^{N-2-b+\frac12}\|G\|_{H^N}\) for \(b\le N-2\), \(|\xi|\le1\). So \(|\xi|^{-(N-1-b)}|\nabla^bG|\le C|\xi|^{-1/2}\|G\|_{H^N}\), which is in \(L^2(|\xi|\le1)\). For \(b=N-1\) there is nothing to prove.

\(\overline G\) is a mean of rotated copies of \(G\); so \(\overline G\in H^N\), \(\|\overline G\|_{H^N}\le C\|G\|_{H^N}\), and \(\overline G\) is radial and flat at \(0\) to the order \(N-2\). Let \(|\alpha|=N-1\). As \(N-1\) is odd, \(\partial^\alpha\overline G\) is an odd function, its mean over the circle \(|\xi|=k\) vanishes, and by Wirtinger's inequality \(\int_{S^1}|\partial^\alpha\overline G(k\omega)|^2d\omega\le k^2\int_{S^1}|\nabla\partial^\alpha\overline G(k\omega)|^2d\omega\). Hence \(\||\xi|^{-1}\nabla^{N-1}\overline G\|_{L^2}\le C\|\nabla^N\overline G\|_{L^2}\). If \(b\le N-2\), \(|\alpha|=b\), then \(u(k)=\partial^\alpha\overline G(k\omega)\) vanishes at \(k=0\), and Hardy's inequality \(\int_0^\infty|u|^2k^{1-2s}dk\le(s-1)^{-2}\int_0^\infty|u'|^2k^{3-2s}dk\) with \(s=N-b\ge2\) gives \(\||\xi|^{-(N-b)}\nabla^b\overline G\|_{L^2}\le C\||\xi|^{-(N-b-1)}\nabla^{b+1}\overline G\|_{L^2}\). Use descending induction in \(b\).

(b) Let \(G=\hat g\). \(\partial_k^l\Phi_g(y;k)\) is a linear combination of the integrals \(I_{b,c}=\int_{S^1}(\omega\cdot y)^be^{ik\omega\cdot y}(\partial_k^cG)(k\omega)d\omega\), \(b+c=l\), and \(|\partial_k^cG(k\omega)|\le|\nabla^cG(k\omega)|\). For \(k\ge1\): \(k^{N-l}|I_{b,c}|\le C\langle y\rangle^N\int k^{N-c}|\nabla^cG(k\omega)|d\omega\), and \(\||\xi|^{N-c}\nabla^cG\|_{L^2}\le C\|g\|_{X_N}\) by (3.1) for \(G\). For \(k\le1\) and \(b\ge1\): \(k^{l-N}|I_{b,c}|\le\langle y\rangle^N\int k^{-(N-1-c)}|\nabla^cG(k\omega)|d\omega\); use (a). For \(k\le1\), \(b=0\), \(c=l\), write \(e^{ik\omega\cdot y}=1+O(k|y|)\). The second part is treated as before (for \(l=N\) it is trivial); the first part gives \(2\pi k^{l-N}\partial_k^l\overline G\), and \(|\partial_k^l\overline G|\le|\nabla^l\overline G|\); use (a). This proves the first inequality. Multiply its square by \(\varrho(y)^2\) and integrate. For \(\Upsilon_g=M_-(\Phi_g\mathsf e_1)\) use Proposition 2.2(c) and the remark on multipliers. \(\square\)

### 3.2 Local decay

For \(g\in\mathbb F_N\) let \(v(s):=U(s)\mathcal Wg\) and \(h(s):=\int_0^\infty e^{-isk^2}\Upsilon_g(k)\,k\,dk\in\mathbb E\), \(s\ge0\). By (2.13)

\[ v(s)=e^{-is}h_1(s)+e^{is}\overline{h_2(s)},\qquad h=(h_1,h_2)^T . \tag{3.4}\]

**Lemma 3.2.** *Let \(g\in\mathbb F_N\), \(\|g\|_{X_N}\le1\). Then*

\[ \sum_{j\le N/2}\|s^{\frac N2+j}\partial_s^jh\|_{L^2((0,\infty);\mathbb E)}+\|\partial_s^{N/2}h\|_{L^2((0,\infty);\mathbb E)}\le C, \tag{3.5}\]

\[ \|\partial_s^jh(s)\|_{\mathbb E^{2i}}\le C\langle s\rangle^{-\kappa}\qquad(s\ge0,\ i+j\le\tfrac N2-1), \tag{3.6}\]

\[ \|\varrho v(s)\|_{H^{N-2}}\le C\langle s\rangle^{-\kappa},\qquad \Big(\int_\tau^\infty\|\varrho v(s)\|_{H^N}^2ds\Big)^{1/2}\le CT^{-N/2}\qquad(s,\tau\ge0). \tag{3.7}\]

*Proof.* Put \(f(\rho)=\frac12\Upsilon_g(\sqrt\rho)\) for \(\rho>0\) and \(f=0\) for \(\rho<0\). Then \(h(s)=\int e^{-is\rho}f(\rho)d\rho\). From \(\partial_\rho=(2k)^{-1}\partial_k\), \(\partial_\rho^af=\sum_{l\le a}c_{a,l}k^{l-2a}\partial_k^l\Upsilon_g\), and \(k^{2p+l-2a}\le k^{l-N}+k^{N-l}\) if \(l\le a\) and \(a-\frac N2\le p\le\frac N2\). So by Lemma 3.1(b)

\[ \|\rho^p\partial_\rho^af\|_{L^2((0,\infty),d\rho;\mathbb E)}\le C\qquad\text{if }0\le a\le N,\ a-\tfrac N2\le p\le\tfrac N2 . \tag{3.8}\]

*Extension by zero.* Let \(u(\rho)=\rho^mf(\rho)\), \(m\ge0\), and let \(M\) be an order with \(M\le N\), \(M\le\frac N2+m\), and \(m\le\frac N2\). By Leibniz' rule and (3.8) \(\partial_\rho^Mu\in L^2(0,\infty)\) and \(\rho^{i-M}\partial_\rho^iu\in L^2(0,1)\) for \(i<M\): the terms are \(\rho^{m-q}\partial_\rho^{M-q}f\), with \(a=M-q\), \(p=m-q\ge a-\frac N2\), and \(\rho^{i-M+m-q}\partial_\rho^{i-q}f\), with \(a=i-q\), \(p=a+m-M\ge a-\frac N2\). Multiplying \(u\) by \(\chi(\rho/\epsilon)\), where \(\chi\in C^\infty(\mathbb R)\), \(\chi=0\) on \((-\infty,1]\), \(\chi=1\) on \([2,\infty)\), and letting \(\epsilon\to0\) we see that \(\partial_\rho^Mu\in L^2(\mathbb R)\) in the sense of distributions, without contributions at \(\rho=0\). So by Plancherel's theorem in \(s\)

\[ \Big\|s^M\int e^{-is\rho}\rho^mf(\rho)d\rho\Big\|_{L^2(\mathbb R;\mathbb E)}\le C\qquad\text{if }m\le\tfrac N2,\ M\le\min(N,\tfrac N2+m). \tag{3.9}\]

(3.9) with \(m=j\), \(M=\frac N2+j\), and with \(m=\frac N2\), \(M=0\), is (3.5).

Since \((\mathcal H_0-1-k^2)\Phi_g(k)\mathsf e_1=0\), we have \((\mathcal H-1-k^2)\Upsilon_g(k)=0\). So \(\mathcal H^i\partial_s^jh(s)=\int e^{-is\rho}(1+\rho)^i(-i\rho)^jf(\rho)d\rho\), and, as in the proof of Lemma 2.3, \(\|u\|_{\mathbb E^{2i}}\le C\sum_{i'\le i}\|\mathcal H^{i'}u\|_{\mathbb E}\). Let \(i+j\le\frac N2-1\) and \(u=\mathcal H^i\partial_s^jh\). By (3.9) with \(m\le\frac N2-1\), \(M=\frac N2\), and with \(m+1\), \(M=\frac N2+1\), we get \(\|s^{N/2}u\|_{L^2(\mathbb E)}+\|s^{N/2+1}\partial_su\|_{L^2(\mathbb E)}\le C\). For \(s\ge1\), \(\|u(s)\|_{\mathbb E}^2\le\frac Cs\int_s^{2s}\|u\|_{\mathbb E}^2+Cs\int_s^{2s}\|\partial_su\|_{\mathbb E}^2\le Cs^{-N-1}\). For \(s\le1\), \(\|u(s)\|_{\mathbb E}\le C\int(1+\rho)^{\frac N2-1}\|f\|_{\mathbb E}d\rho\le C\) by (3.8) with \(a=0\), \(p=0,\frac N2\). This proves (3.6), and with \(j=0\), \(i=\frac N2-1\) and (3.4) the first part of (3.7). By (3.9) with \(M=\frac N2\), \(m\le\frac N2\), \(\|s^{N/2}h\|_{L^2((0,\infty);\mathbb E^N)}\le C\); this gives the second part for \(\tau\ge1\). For \(\tau\le1\) use (2.7) and Lemma 2.4. \(\square\)

### 3.3 The incoming wave

**Proposition 3.3.** *Let \(g\in\mathbb F_N\), \(\|g\|_{X_N}\le1\), and \(\varpi(\tau):=U(\tau)\mathcal Wg-U_0(\tau)g\). Then for \(\tau\ge0\)*

\[ \|\varpi(\tau)\|_{H^N}\le CT^{-N/2},\qquad \||y|^N\varpi(\tau)\|_{L^2}\le C, \tag{3.10}\]

\[ \||y|^{N-b}\nabla^b\varpi(\tau)\|_{L^2(|y|\ge\sqrt\tau)}\le C\tau^{-b}\qquad(\tau\ge1,\ 0\le b\le N). \tag{3.11}\]

*In particular \(\mathcal W\) maps \(\mathbb F_N\) into \(X_N\), and \(\|\mathcal Wg\|_{X_N}\le C\|g\|_{X_N}\) for \(g\in\mathbb F_N\).*

*Proof.* By Lemma 2.4, with \(v=U\mathcal Wg\),

\[ \varpi(\tau)=-i\int_\tau^\infty U_0(\tau-s)\mathsf Vv(s)\,ds . \tag{3.12}\]

So the first bound in (3.10) follows from (2.8), \(\|\varrho^{-1}\mathsf Vv\|_{H^N}\le C\|\varrho v\|_{H^N}\) and (3.7). By (3.4) \(\mathsf Vv(s)=e^{-is}G_1(s)+e^{is}G_2(s)\), \(G_1=2Q^2h_1+Q^2h_2\), \(G_2=2Q^2\overline{h_2}+Q^2\overline{h_1}\), and by Lemma 3.2, for \(\ell=1,2\),

\[ \sum_{j\le N/2}\|s^{\frac N2+j}\partial_s^jG_\ell\|_{L^2((0,\infty);\mathbb E')}+\|\partial_s^{N/2}G_\ell\|_{L^2((0,\infty);\mathbb E')}\le C,\quad \|\partial_s^jG_\ell(s)\|_{\mathbb E'^{2i}}\le C\langle s\rangle^{-\kappa}\ \ (i+j\le\tfrac N2-1). \tag{3.13}\]

With \(s=\tau+t\) and \(U_0(-t)=e^{it}e^{-it\Delta}\), (3.12) becomes \(\varpi(\tau)=-ie^{-i\tau}W_1(\tau)-ie^{i\tau}W_2(\tau)\),

\[ W_1(\tau)=\int_0^\infty e^{-it\Delta}G_1(\tau+t)\,dt,\qquad W_2(\tau)=\int_0^\infty e^{it(2-\Delta)}G_2(\tau+t)\,dt . \]

*Step 1: the weight \(|y|^N\) on \(W_1\).* For \(H\in L^2(0,\infty)\) let \(J[H]\in L^2(\mathbb R^2)\) be defined by \(\widehat{J[H]}(\xi)=\tilde H(|\xi|^2)\), \(\tilde H(\sigma)=\int_0^\infty e^{it\sigma}H(t)dt\) (formally \(J[H]=\int_0^\infty e^{-it\Delta}\delta_0H(t)dt\)). By Plancherel's theorem in \(t\), \(\|J[H]\|_{L^2}^2=(2\pi)^{-2}\pi\int_0^\infty|\tilde H(\sigma)|^2d\sigma\le\|H\|_{L^2}^2\). *Claim:*

\[ \||y|^NJ[H]\|_{L^2}\le C\sum_{j\le N/2}\|t^{\frac N2+j}\partial_t^jH\|_{L^2(0,\infty)} . \tag{3.14}\]

Let the right side be finite, let \(\chi\) be the function from the proof of Lemma 3.2, and put \(H_\epsilon(t):=\chi(t/\epsilon)(1-\chi(\epsilon t))H(t)\). The \(j\)-th derivatives of the cut-offs are \(\le C_jt^{-j}\), uniformly in \(\epsilon\); so the right side of (3.14) for \(H_\epsilon\) is at most \(C\) times the right side for \(H\). As \(H_\epsilon\to H\) in \(L^2\), we have \(J[H_\epsilon]\to J[H]\) in \(L^2\), and by Fatou's lemma it is enough to prove (3.14) for \(H_\epsilon\). So we may assume that \(H\) has compact support in \((0,\infty)\); then there are no boundary terms in the following integration by parts. Since

\[ -\Delta_\xi\big(\tilde H(|\xi|^2)\big)=-4(\sigma\tilde H''+\tilde H')(|\xi|^2),\qquad \sigma\tilde H''+\tilde H'=\int_0^\infty\big(-t^2\sigma+it\big)e^{it\sigma}H\,dt=-i\int_0^\infty e^{it\sigma}\,t\,\partial_t(tH)\,dt, \]

we have \(|y|^2J[H]=J[4it\partial_t(tH)]\), so \(|y|^NJ[H]=(4i)^{N/2}J[(t\partial_tt)^{N/2}H]\), and \((t\partial_tt)^{N/2}H=\sum_{j\le N/2}c_jt^{\frac N2+j}\partial_t^jH\). This proves the claim.

Now \(W_1(\tau)=\int J[H_{y'}](\cdot-y')dy'\) with \(H_{y'}(t)=G_1(\tau+t,y')\), and \(|y|^N\le C(|y-y'|^N+|y'|^N)\). By Minkowski's inequality, (3.14) and the Cauchy–Schwarz inequality in \(y'\) (\(\langle y'\rangle^N\varrho(y')\in L^2\))

\[ \||y|^NW_1(\tau)\|_{L^2}\le C\sum_{j\le N/2}\|t^{\frac N2+j}\partial_s^jG_1(\tau+t)\|_{L^2_t\mathbb E'}+C\|G_1(\tau+t)\|_{L^2_t\mathbb E'}\le C, \]

because \(0\le t\le\tau+t=s\).

*Step 2: the weight \(|y|^N\) on \(W_2\).* Let \(\mathsf B=(2-\Delta)^{-1}\). From \(e^{it(2-\Delta)}=-i\mathsf B\,\partial_te^{it(2-\Delta)}\) we get by \(\frac N2\) integrations by parts

\[ W_2(\tau)=\sum_{j<N/2}(i\mathsf B)^{j+1}\partial_s^jG_2(\tau)+(i\mathsf B)^{N/2}\int_0^\infty e^{it(2-\Delta)}\partial_s^{N/2}G_2(\tau+t)\,dt . \tag{3.15}\]

\(\mathsf B\) is bounded in \(\mathbb E'\), since its kernel is \(O(e^{-|y-y'|}(1+|\log|y-y'||))\). So the sum is bounded in \(\mathbb E'\) by (3.13). For the last term put \(G(t):=\partial_s^{N/2}G_2(\tau+t)\) and let \(|\alpha|=N\). \(y^\alpha\mathsf B^{N/2}\) is a finite sum of operators \(\mathsf B''y^{\alpha'}\), \(\alpha'\le\alpha\), with Fourier multipliers \(\mathsf B''\) that are \(O(\langle\xi\rangle^{-N})\), and \(e^{it\Delta}ye^{-it\Delta}=y+2it\nabla\). So \(y^\alpha\mathsf B^{N/2}e^{it(2-\Delta)}G(t)\) is a finite sum of terms \(\mathsf B'e^{it(2-\Delta)}t^cy^\beta G(t)\) with \(c,|\beta|\le N\) and Fourier multipliers \(\mathsf B'\) that are bounded in \(L^2\) and do not depend on \(t\). Since \(e^{it(2-\Delta)}=e^{it}U_0(-t)\), by the last statement of Lemma 2.3 with the weight \(\varrho_1=\langle y\rangle^N\varrho\) the contribution of the integral to \(\||y|^NW_2\|_{L^2}\) is \(\le C\sum\|\varrho_1^{-1}t^cy^\beta G(t)\|_{L^2_tL^2}\le C\|(1+t)^NG(t)\|_{L^2_t\mathbb E'}\le C\) by (3.13) (consider first the integral over \(0<t<t_1\), and let \(t_1\to\infty\)). This completes the proof of (3.10).

*Step 3: \(\Delta^{N/2}\varpi\) for \(\tau\ge1\).* From \(\Delta e^{-it\Delta}=i\partial_te^{-it\Delta}\)

\[ \Delta^{N/2}W_1(\tau)=\sum_{j<N/2}(-i)^{j+1}\Delta^{\frac N2-1-j}\partial_s^jG_1(\tau)+(-i)^{N/2}\int_0^\infty e^{-it\Delta}\partial_s^{N/2}G_1(\tau+t)\,dt . \]

The last term is \(\le C\|\partial_s^{N/2}G_1\|_{L^2((\tau,\infty);\mathbb E')}\le C\tau^{-N}\) in \(L^2\), by (2.8) and (3.13) with \(j=\frac N2\). The sum is \(\le C\) in \(\mathbb E'\) by (3.13), so its \(L^2\)-norm over \(|y|\ge\frac12\sqrt\tau\) is \(\le Ce^{-\sqrt\tau/16}\). The same holds for \(W_2\): apply \(\Delta^{N/2}\) to (3.15) and use \(\Delta\mathsf B=2\mathsf B-1\); the sum becomes a combination of terms \(\Delta^b\partial_s^jG_2(\tau)\), \(b+j\le\frac N2-1\), and \(\mathsf B^a\partial_s^jG_2(\tau)\), \(j\le\frac N2-1\), and \(\Delta^{N/2}\mathsf B^{N/2}\) is bounded in \(L^2\). Hence

\[ \|\Delta^{N/2}\varpi(\tau)\|_{L^2(|y|\ge\frac12\sqrt\tau)}\le C\tau^{-N},\qquad\tau\ge1 . \tag{3.16}\]

*Step 4: proof of (3.11).* Let \(\varpi'(y'):=\tau^\kappa\varpi(\tau,\sqrt\tau y')\). Since \(\kappa=\frac N2+\frac12\), (3.10) and (3.16) say that \(\||y'|^N\varpi'\|_{L^2}\le C\) and \(\|\Delta^{N/2}\varpi'\|_{L^2(|y'|\ge\frac12)}\le C\). By interior elliptic regularity \(\varpi'\) is bounded in \(H^N(\frac34\le|y'|\le1)\). Let \(\chi_1\) be smooth, \(\chi_1=0\) for \(|y'|\le\frac34\), \(\chi_1=1\) for \(|y'|\ge1\). Then \(\Delta^{N/2}(\chi_1\varpi')\) and \(|y'|^N\chi_1\varpi'\) are bounded in \(L^2\), so \(\chi_1\varpi'\) is bounded in \(X_N\), and (3.1) gives \(\||y'|^{N-b}\nabla^b\varpi'\|_{L^2(|y'|\ge1)}\le C\). In the variable \(y=\sqrt\tau y'\) this is (3.11).

The last statement follows from (3.10) with \(\tau=0\): \(\mathcal Wg=g+\varpi(0)\). \(\square\)

---

## 4. The space \(Y_0=\mathcal W(\mathbb F_N)\) and its codimension

### 4.1 The free resolvent on \(X_N\)

For \(f\) with \(\langle y\rangle^Nf\in L^2\) and \(k>0\) the integral \(R_0^+(k)f(y)=\frac i4\int H_0^{(1)}(k|y-y'|)f(y')dy'\) converges absolutely.

**Lemma 4.1.** *(a) If \(f\in\mathbb F_N\), then there are functions \(p_i\in\mathbb E\), \(0\le i<\frac N2\), such that for \(0<k<1\)*

\[ R_0^+(k)f=\sum_{i<N/2}k^{2i}p_i+r(k),\qquad \sum_i\|p_i\|_{\mathbb E}+\sum_{l\le N}\|k^{l-N}\partial_k^lr\|_{L^2((0,1),k\,dk;\mathbb E)}\le C\|f\|_{X_N}. \]

*(b) If \(f\in X_N\) and \(k_3>0\), then \(\sum_{l\le N}\|\partial_k^lR_0^+(k)f\|_{L^2((k_3,\infty),k\,dk;\mathbb E)}\le C_{k_3}\|f\|_{X_N}\).*

*Proof.* *Two facts on integral operators.* (F1) If \(\int_0^\infty|K(z)|dz<\infty\), then \(u\mapsto\int_0^\infty K(kr)u(r)r\,dr\) is bounded from \(L^2(r\,dr)\) to \(L^2(k\,dk)\): the integral is \(\int_0^\infty K(z)\,u(\frac zk)\frac z{k^2}\,dz\), and \(\|u(\frac zk)\frac z{k^2}\|_{L^2(k\,dk)}=\|u\|_{L^2(r\,dr)}\) for every \(z>0\). (F2) The same holds for \(K(z)=e^{iz}z^{-1/2}\), because \(\int e^{ikr}(kr)^{-1/2}u\,r\,dr=k^{-1/2}\int e^{ikr}r^{1/2}u(r)dr\) (Plancherel).

For \(y\in\mathbb R^2\) let \(f_y(r)=\frac1{2\pi}\int_{S^1}f(y+r\omega)d\omega\). Then \(\|\langle r\rangle^Nf_y\|_{L^2(r\,dr)}\le C\langle y\rangle^N\|\langle\cdot\rangle^Nf\|_{L^2}\) and \(R_0^+(k)f(y)=\frac{\pi i}2\int_0^\infty H_0^{(1)}(kr)f_y(r)r\,dr\). We prove the estimates for fixed \(y\) with the constant \(C\langle y\rangle^N\); multiplying with \(\varrho(y)\) and integrating one gets the lemma. By density we may assume that \(f\in C_c^\infty\) (in (a): \(f\in C_c^\infty\cap\mathbb F_N\), which is dense in \(\mathbb F_N\), because \(\mathbb F_N\) has finite codimension and is defined by continuous functionals). The bounds pass to the limit, since for fixed \(k\) and \(y\) the numbers \(R_0^+(k)f(y)\) and \(p_i(y)\) depend continuously on \(f\in X_N\).

(a) Near \(0\) \(H_0^{(1)}(z)=\sum_{i\ge0}z^{2i}(a_i+b_i\log z)\). Let \(\mathsf h(z):=H_0^{(1)}(z)-\sum_{i<N/2}z^{2i}(a_i+b_i\log z)\). Since \(\int_0^\infty r^{2i}f_y(r)r\,dr=\frac1{2\pi}\int|y'-y|^{2i}f(y')dy'=0\) for \(2i\le N-2\), we get the formula of the lemma with \(p_i(y)=\frac{\pi i}2b_i\int_0^\infty r^{2i}\log r\,f_y(r)r\,dr\), \(|p_i(y)|\le C\langle y\rangle^N\|f\|_{X_N}\), and \(r(y;k)=\frac{\pi i}2\int_0^\infty\mathsf h(kr)f_y(r)r\,dr\). So

\[ k^{l-N}\partial_k^lr(y;k)=\frac{\pi i}2\int_0^\infty K_l(kr)\,r^Nf_y(r)\,r\,dr,\qquad K_l(z)=z^{l-N}\mathsf h^{(l)}(z). \]

For \(z\le1\), \(\mathsf h^{(l)}(z)=O(z^{N-l}(1+|\log z|))\) \((l\le N)\), so \(K_l=O(1+|\log z|)\). For \(z\ge1\), the terms \(z^{2i}(a_i+b_i\log z)\), \(2i\le N-2\), contribute \(O(z^{-2}(1+\log z))\) to \(K_l\), and by (2.2) \(H_0^{(1)}\) contributes \(O(z^{l-N-\frac12})\), which is integrable if \(l\le N-1\), and \(c\,e^{iz}z^{-1/2}+O(z^{-3/2})\) if \(l=N\). So \(K_l\) is integrable for \(l\le N-1\), and \(K_N-c\,e^{iz}z^{-1/2}\) is integrable. Use (F1), (F2).

(b) \(\partial_k^lR_0^+(k)f(y)=\frac{\pi i}2\int_0^\infty r^l(H_0^{(1)})^{(l)}(kr)f_y(r)r\,dr\), and \((H_0^{(1)})^{(l)}(z)=c_le^{iz}z^{-1/2}+K'_l(z)\), where \(K'_l=O(z^{-3/2})\) for \(z\ge1\), \(K'_l=O(z^{-l}(1+|\log z|)+z^{-1/2})\) for \(z\le1\). The first term and the part \(z\ge1\) of the second one are bounded by \(C\|r^lf_y\|_{L^2(r\,dr)}\) by (F2), (F1). For \(kr\le1\) write \(r^lK'_l(kr)=k^{-l}(kr)^lK'_l(kr)\), \(k^{-l}\le k_3^{-l}\), and \(z^lK_l'(z)=O(1+|\log z|+z^{-1/2})\) is integrable on \((0,1)\). \(\square\)

### 4.2 An equation for \(\hat g\) at low frequencies

There is \(k_2\in(0,1)\) such that for \(\vec k\in\mathbb R^2\), \(|\vec k|<k_2\), the function \(\tilde\Psi(\vec k):=\tilde D(|\vec k|^2)^{-1}(e^{i\vec k\cdot y}\mathsf e_1)\in\mathbb E\) is defined (Proposition 2.2(b)), and it is a real-analytic function of the *vector* \(\vec k\) with values in \(\mathbb E\). Put

\[ t(\vec k,\vec k'):=\int e^{-i\vec k\cdot y}(V\tilde\Psi(\vec k'))_1dy ,\qquad t(0,0)=\varphi(\tilde\Psi_0)=t_0\ne0 . \]

\(t\) is real-analytic near \(0\), and \(t(\mathsf O\vec k,\mathsf O\vec k')=t(\vec k,\vec k')\) for \(\mathsf O\in O(2)\), since \(Q\) is radial. So there are no terms of first order in its Taylor expansion, and

\[ t(k\omega,k\omega')=t_0+k^2t_1(k,\omega,\omega'),\qquad t_1\in C^\infty([0,k_2)\times S^1\times S^1). \tag{4.1}\]

For \(f\in X_N\) and \(0<k<k_2\) let \(\Pi_f(y;k):=\frac1{2\pi}\int_{S^1}e^{ik\omega\cdot y}\hat f(k\omega)d\omega=2\pi\Phi_f(y;k)\) (this is \(\mathcal J(k^2)f\)) and

\[ \tilde{\mathbf R}_f(k):=\begin{pmatrix}R_0^+(k)f-\lambda_k\Pi_f(k)\\-\mathcal R(k)\bar f\end{pmatrix}\in\mathbb E,\qquad \tilde h_f(\vec k):=\hat f(\vec k)-\big[(V\tilde D(k^2)^{-1}\tilde{\mathbf R}_f(k))_1\big]^\wedge(\vec k),\quad k=|\vec k|. \tag{4.2}\]

**Lemma 4.2.** *Let \(f\in X_N\), \(g=\Omega f\). For almost every \(k\in(0,k_2)\)*

\[ \hat g(k\omega)+\frac{\lambda_k}{2\pi}\int_{S^1}t(k\omega,k\omega')\,\hat g(k\omega')\,d\omega'=\tilde h_f(k\omega). \tag{4.3}\]

*Proof.* Let \(u=M_+(k)\mathbf R_0^+(k)\vec f\in\mathbb E\). By (2.15) \(\hat g(k\omega)=[(\vec f-Vu)_1]^\wedge(k\omega)\). By (2.4) \(\tilde D(k^2)u=\mathbf R_0^+(k)\vec f-\lambda_k\mathcal J(k^2)P_1Vu=\tilde{\mathbf R}_f(k)+\lambda_k\mathcal J(k^2)P_1(\vec f-Vu)=\tilde{\mathbf R}_f(k)+\frac{\lambda_k}{2\pi}\int_{S^1}e^{ik\omega'\cdot y}\mathsf e_1\hat g(k\omega')d\omega'\). Apply \(\tilde D(k^2)^{-1}\) and insert \(u\) in \(\hat g(k\omega)=\hat f(k\omega)-[(Vu)_1]^\wedge(k\omega)\). \(\square\)

**Structure of \(\tilde h_f\).** Fix real functions \(\varphi_\alpha\in C_c^\infty(\mathbb R^2)\), \(|\alpha|\le N-2\), with \(\int y^\beta\varphi_\alpha=\delta_{\alpha\beta}\) for \(|\beta|\le N-2\). For \(f\in X_N\) let \(f_0:=\sum_\alpha(\int y^\alpha f)\varphi_\alpha\), \(f_1:=f-f_0\in\mathbb F_N\). For \(f_0\), \(\tilde{\mathbf R}_{f_0}(k)=\tilde{\mathbf R}(k^2)\vec f_0\) is an analytic function of \(k^2\). For \(f_1\) use Lemma 4.1(a), \(\|\Pi_{f_1}\|_{\mathcal K(\mathbb E)}\le C\|f_1\|_{X_N}\) (Lemma 3.1(b)), and the fact that \(\mathcal R(k)\bar f_1\) is an analytic function of \(k^2\) with values in \(L^2\). Let \(\tilde M(s):=V\tilde D(s)^{-1}\); this is an analytic function of \(s=k^2\) with values in the bounded operators \(\mathbb E\to\mathbb E'\). With \(p_i,r\) from Lemma 4.1(a) for \(f_1\) put

\[ b_f(k):=\Big(\tilde M(k^2)\Big[\tilde{\mathbf R}(k^2)\vec f_0+\Big(\sum_{i<N/2}k^{2i}p_i\,,\,-\mathcal R(k)\bar f_1\Big)^T\Big]\Big)_1,\quad\phi_1(k):=-\big(\tilde M(k^2)(r(k)\mathsf e_1)\big)_1,\quad\phi_2(k):=\big(\tilde M(k^2)(\Pi_{f_1}(k)\mathsf e_1)\big)_1 . \]

\(b_f\) is an analytic function of \(k^2\) with values in \(\mathbb E'\), and the Fourier transform of an element of \(\mathbb E'\) is analytic for \(|\mathrm{Im}\,\xi|<\frac18\). So \(a_f(\vec k):=\hat f_0(\vec k)-[b_f(k)]^\wedge(\vec k)\) is analytic near \(0\), and (4.2) gives for \(|\vec k|<k_2\) (\(k_2\) small)

\[ \tilde h_f(\vec k)=a_f(\vec k)+\hat f_1(\vec k)+\Gamma_1(\vec k)+\lambda_k\Gamma_2(\vec k),\qquad \Gamma_\ell(\vec k)=[\phi_\ell(k)]^\wedge(\vec k),\quad \sum_{l\le N}\|k^{l-N}\partial_k^l\phi_\ell\|_{L^2((0,k_2),k\,dk;\mathbb E')}\le C\|f\|_{X_N}, \tag{4.4}\]

where \(a_f\) is real-analytic, with derivatives bounded by \(C_\alpha\|f\|_{X_N}\) on \(|\vec k|<k_2\), and depends real-linearly on \(f\). (4.4) implies \(\|\phi_\ell(k)\|_{\mathbb E'}\le Ck^{N-1}\|f\|_{X_N}\), and \(|\hat f_1(\vec k)|\le Ck^{N-\frac32}\|f\|_{X_N}\) by the proof of Lemma 3.1(a). So \(\tilde h_f=a_f+o(k^{N-2})\); in particular the numbers

\[ \tilde h_\alpha(f):=\partial^\alpha a_f(0)\in\mathbb C,\qquad|\alpha|\le N-2, \]

are determined by \(\tilde h_f\) alone. They are continuous real-linear functionals of \(f\in X_N\).

### 4.3 The codimension

**Proposition 4.3.** *Let \(Y_0:=\mathcal W(\mathbb F_N)\). Then*

\[ Y_0=\{f\in X_N:\ P_0f=0,\ \tilde h_\alpha(f)=0\ \text{for } |\alpha|\le N-2\}, \tag{4.5}\]

*\(Y_0\) is a closed subspace of \(X_N\) of real codimension exactly \(N(N-1)+8\), and \(\mathcal W:\mathbb F_N\to Y_0\) is an isomorphism with the inverse \(\Omega|_{Y_0}\).*

*Proof.* *Step 1: "\(\subset\)".* Let \(f=\mathcal Wg\), \(g\in\mathbb F_N\). By Proposition 3.3 \(f\in X_N\), and by (2.10) \(P_0f=P_0\mathcal Wg=0\), \(\Omega f=g\). Since \(|\hat g(\vec k)|\le Ck^{N-\frac32}\), (4.3) gives \(\tilde h_f=O(k^{N-\frac32}(1+|\log k|))=o(k^{N-2})\) (in the mean over \(\omega\), for almost all \(k\)); so \(a_f=o(k^{N-2})\) and \(\tilde h_\alpha(f)=0\).

*Step 2: "\(\supset\)", low frequencies.* Let \(f\) be in the right side of (4.5), \(\|f\|_{X_N}\le1\), \(g:=\Omega f\). By (2.10) \(\mathcal Wg=P_cf=f\). We show \(g\in\mathbb F_N\), \(\|g\|_{X_N}\le C\). For small \(k_3\in(0,\frac12k_2)\) let \(\mathcal G\) be the space of functions \(\Gamma\) on \(0<|\xi|<k_3\) with \(\sum_{|\alpha|\le N}\||\xi|^{|\alpha|-N}\partial^\alpha\Gamma\|_{L^2}<\infty\), or, equivalently, in polar coordinates \(\xi=k\omega\),

\[ \sum_{l+m\le N}\|k^{l-N}\partial_k^l\partial_\omega^m\Gamma\|_{L^2(k\,dk\,d\omega)}<\infty . \tag{4.6}\]

A function in \(\mathcal G\) is in \(H^N(|\xi|<k_3)\) (multiply it by \(\chi(|\xi|/\epsilon)\) and let \(\epsilon\to0\)), and its derivatives of order \(\le N-2\) vanish at \(0\), since they are continuous and \(|\xi|^{|\alpha|-N}\partial^\alpha\Gamma\in L^2\). We use:

(G1) If \(\sum_{l\le N}\|k^{l-N}\partial_k^l\phi\|_{L^2((0,k_3),k\,dk;\mathbb E')}<\infty\), then \([\phi(|\xi|)]^\wedge(\xi)\in\mathcal G\). Indeed the \(\xi\)-derivatives fall on \(e^{-i\xi\cdot y}\), which gives powers of \(y\), or on \(\phi(|\xi|)\), \(|\partial_\xi^\beta\phi(|\xi|)|\le C\sum_{l\le|\beta|}|\xi|^{l-|\beta|}|\partial_k^l\phi|\).

(G2) If \(|\partial_k^ja(k)|\le Ck^{-j}\) for \(j\le N\), then \(a(|\xi|)\Gamma\in\mathcal G\) for \(\Gamma\in\mathcal G\). The circle mean \(\overline\Gamma\) of \(\Gamma\in\mathcal G\) is in \(\mathcal G\).

(G3) If \(\Gamma\in H^N(|\xi|<2k_3)\) and \(\partial^\alpha\Gamma(0)=0\) for \(|\alpha|\le N-2\), then \(\overline\Gamma\in\mathcal G\), and \(\sum_{l\le N}\|k^{l-N+1}\partial_k^l\Gamma\|_{L^2(k\,dk\,d\omega)}<\infty\). This is Lemma 3.1(a) for a cut-off of \(\Gamma\).

Let \(c(k):=(1+\lambda_kt_0)^{-1}\). For small \(k\) the functions \(c\) and \(\lambda_kc\) satisfy the condition in (G2), see the proof of Proposition 2.2(c). Let \(\Pi_0F=\overline F\) be the circle mean. By (4.1) equation (4.3) is

\[ (1+\lambda_kt_0\Pi_0)\hat g+k^2\lambda_k\mathcal T_k\hat g=\tilde h_f,\qquad (\mathcal T_kF)(\omega)=\tfrac1{2\pi}\int_{S^1}t_1(k,\omega,\omega')F(\omega')d\omega' . \]

As \((1+\lambda_kt_0\Pi_0)^{-1}=1-(1-c)\Pi_0=(1-\Pi_0)+c\,\Pi_0\) and \(1-c=t_0\lambda_kc\), we get

\[ (1+\mathcal S_k)\hat g=F:=(1-(1-c)\Pi_0)\tilde h_f,\qquad \mathcal S_k:=k^2\lambda_k(1-(1-c)\Pi_0)\mathcal T_k . \tag{4.7}\]

*The right side \(F\).* Let \(\mathsf A:=a_f+\hat f_1\). By assumption \(\partial^\alpha a_f(0)=0\) for \(|\alpha|\le N-2\); so \(\mathsf A\) is as in (G3), and \((1-(1-c)\Pi_0)\mathsf A\in\mathsf A+\mathcal G\). By (G1), (G2) \((1-(1-c)\Pi_0)\Gamma_1\in\mathcal G\). Next,

\[ (1-(1-c)\Pi_0)\lambda_k\Gamma_2=\lambda_kc\,\overline{\Gamma_2}+\lambda_k(\Gamma_2-\overline{\Gamma_2}),\qquad (\Gamma_2-\overline{\Gamma_2})(\xi)=\int\big(e^{-i\xi\cdot y}-J_0(|\xi||y|)\big)\phi_2(y;|\xi|)dy . \]

The first term is in \(\mathcal G\). The function \(e^{-i\xi\cdot y}-J_0(|\xi||y|)\) is smooth in \(\xi\), vanishes at \(\xi=0\), and its derivatives of order \(j\) are \(O(\langle y\rangle^{j+1})\). So, as in (G1), \(|\xi|^{-1}(\Gamma_2-\overline{\Gamma_2})\in\mathcal G\), and since \(\partial_k^j(k\lambda_k)=O(k^{-j})\), the second term is in \(\mathcal G\). Hence \(F\in\mathsf A+\mathcal G\).

*Inversion of \(1+\mathcal S_k\).* On \(L^2(S^1)\) we have \(\|\partial_k^j\mathcal S_k\|\le C_jk^{\frac32-j}\). For small \(k_3\) \((1+\mathcal S_k)^{-1}\) exists for \(k<k_3\) and its \(j\)-th derivative is \(O(k^{-j})\). By (G3) \(F\), hence also \(\tilde F:=(1+\mathcal S_k)^{-1}F=\hat g\), satisfies \(\sum_{l\le N}\|k^{l-N+1}\partial_k^l\tilde F\|_{L^2(k\,dk;L^2(S^1))}<\infty\). As the kernel of \(\mathcal S_k\) is \(k^2\lambda_k\) times a function that is smooth in \(\omega\), with \(\partial_k^j\partial_\omega^m\) of it \(O(k^{-j})\), and as \(k^2\lambda_k=k\cdot k\lambda_k\), (4.6) shows \(\mathcal S_k\tilde F\in\mathcal G\). So

\[ \hat g=F-\mathcal S_k\hat g\in\mathsf A+\mathcal G\subset H^N(|\xi|<k_3),\qquad\partial^\alpha\hat g(0)=0\quad(|\alpha|\le N-2). \]

*Step 3: "\(\supset\)", other frequencies.* For \(|\xi|\ge\frac{k_3}2\), by (2.15) \(\hat g=\hat f-[\phi(|\xi|)]^\wedge(\xi)\) with \(\phi(k)=(VM_+(k)\mathbf R_0^+(k)\vec f)_1\). By Lemma 4.1(b), Proposition 2.2(c), and \(\|\partial_k^l\mathcal R(k)\bar f\|_{L^2}\le C\langle k\rangle^{-2}\), \(\sum_{l\le N}\|\partial_k^l\phi\|_{L^2((k_3/2,\infty),k\,dk;\mathbb E')}\le C\). As in (G1) \(\hat g\in H^N(|\xi|>\frac{k_3}2)\). Finally \(\Omega\) is bounded in \(H^N\) (Lemma 2.4), so \(\langle\xi\rangle^N\hat g\in L^2\). Altogether \(g\in X_N\), and \(g\in\mathbb F_N\) by Step 2. All steps give bounds, \(\|g\|_{X_N}\le C\|f\|_{X_N}\). This proves (4.5) and the last statement of the proposition; \(Y_0\) is closed because the functionals in (4.5) are continuous.

*Step 4: the codimension.* We show that the real-linear map \(f\mapsto\big(P_0f,(\tilde h_\alpha(f))_{|\alpha|\le N-2}\big)\) from \(X_N\) to \(N_0\times\mathbb C^{N(N-1)/2}\) is onto; the real dimension of the target is \(8+N(N-1)\). If it is not, there are \(n_0\in N_0\) and \(c_\alpha\in\mathbb C\), not all zero, with

\[ \omega(f,n_0)+\mathrm{Re}\sum_\alpha c_\alpha\tilde h_\alpha(f)=0\qquad\text{for all }f\in X_N . \tag{4.8}\]

For \(f\in\mathbb E'\cap X_N\) the decomposition \(f=f_0+f_1\) is not needed: by (2.3) \(R_0^+(k)f-\lambda_k\Pi_f(k)=\tilde R(k^2)f\), so \(\tilde{\mathbf R}_f(k)=\tilde{\mathbf R}(k^2)\vec f\) in (4.2). The kernels of \(\tilde{\mathbf R}(k^2)\) depend only on \(|x-y|\), and \(\sigma_3V\) is symmetric; so by the symmetry used at the end of the proof of Lemma 2.5

\[ \tilde h_f(\vec k)=\int\vec f\cdot\sigma_3\tilde\Psi(-\vec k)\,dy,\qquad (\mathcal H-1-k^2)\tilde\Psi(\vec k)=0 ; \tag{4.9}\]

here we used \((-\Delta-k^2)\tilde R(k^2)=1\) on \(\mathbb E'\), which follows from (2.3). So \(\tilde h_f\) is analytic near \(0\) and \(\tilde h_\alpha(f)=\partial^\alpha\tilde h_f(0)\).

(i) Let \(f=n\in N_0\) (\(N_0\subset\mathbb E'\)). As \(\mathcal H^4\vec n=0\) and \(\mathcal H\) is symmetric with respect to \(\int F\cdot\sigma_3G\), (4.9) gives \((1+k^2)^4\tilde h_n(\vec k)=\int\mathcal H^4\vec n\cdot\sigma_3\tilde\Psi(-\vec k)dy=0\). So \(\tilde h_\alpha=0\) on \(N_0\), (4.8) gives \(\omega(n,n_0)=0\) for all \(n\in N_0\), and \(n_0=0\) by Lemma 1.5.

(ii) Let \(\Theta:=\sum_\alpha c_\alpha\partial_{\vec k}^\alpha[\tilde\Psi(-\vec k)]_{\vec k=0}\). For \(f\in C_c^\infty\), (4.8) and (4.9) give \(0=\mathrm{Re}\int(f\Theta_1-\bar f\Theta_2)=\mathrm{Re}\int f(\Theta_1-\overline{\Theta_2})\). So \(\Theta_1=\overline{\Theta_2}\). The second component of \(\tilde\Psi(\vec k)\) is \(\mathcal R(k)(V\tilde\Psi(\vec k))_2\), so \(\Theta_2\), and therefore \(\Theta\), decays exponentially. From \((\mathcal H-1)^M\tilde\Psi(-\vec k)=|\vec k|^{2M}\tilde\Psi(-\vec k)\) we get \((\mathcal H-1)^M\Theta=0\) for \(2M>N-2\). This equation is elliptic with smooth bounded coefficients, and \(\Theta\in L^2\); so \(\Theta\in H^m\) for all \(m\), and \(\Theta^{(j)}:=(\mathcal H-1)^j\Theta\in L^2\) for \(j\le M\). We have \(\Theta^{(M)}=0\) and \((\mathcal H-1)\Theta^{(j)}=\Theta^{(j+1)}\). As \(\mathcal H\) has no eigenvalue \(1\) (Lemma 1.4(i)), we get one after the other \(\Theta^{(M-1)}=0,\dots,\Theta^{(0)}=\Theta=0\).

(iii) So \(\mathcal P(\partial_{\vec k})\tilde\Psi|_{\vec k=0}=0\) for the polynomial \(\mathcal P(p)=\sum_\alpha c_\alpha(-p)^\alpha\). For a polynomial \(\mathcal P\) and a smooth \(u\), \([\mathcal P(\partial)(|\vec k|^{2i}u)](0)=[(\Delta^i\mathcal P)(\partial)u](0)\). Therefore \((\Delta^i\mathcal P)(\partial)\tilde\Psi|_0=\mathcal P(\partial)(|\vec k|^{2i}\tilde\Psi)|_0=(\mathcal H-1)^i\,\mathcal P(\partial)\tilde\Psi|_0=0\) for all \(i\ge0\). Apply \(\mathcal P(\partial_{\vec k})\) at \(\vec k=0\) to \(\tilde D(|\vec k|^2)\tilde\Psi(\vec k)=e^{i\vec k\cdot y}\mathsf e_1\), with \(\tilde D(s)=\sum_i\tilde D_is^i\):

\[ \mathcal P(iy)\mathsf e_1=\sum_i\tilde D_i\,\big[(\Delta^i\mathcal P)(\partial)\tilde\Psi\big](0)=0 . \]

So \(\mathcal P=0\) and all \(c_\alpha=0\), a contradiction. \(\square\)

---

## 5. The regular part

### 5.1 The solution \(z\) and its flatness

For \(0\le s\le1\) let \(\mathsf m_s(x):=\big(\frac{|x|^2+s}{1+|x|^2}\big)^{1/2}\) (comparable to \(\min(1,|x|+\sqrt s)\)). Then \(\sqrt s\le\mathsf m_s\le1\) and \(|\nabla\mathsf m_s|\le C\). Put

\[ \|u\|_{[s]}:=\sum_{b\le N-1}\big\|\mathsf m_s^{-(N-1-b)}\nabla^bu\big\|_{L^2}+\|u\|_{X_N},\qquad \mathcal P_N:=\{u\in X_N:\partial^\alpha u(0)=0,\ |\alpha|\le N-2\}. \tag{5.1}\]

\(\|u\|_{[s]}\) is decreasing in \(s\).

**Lemma 5.1.** *Let \(0\le s\le1\). (a) \(\|u\|_{[0]}\le C\|u\|_{X_N}\) for \(u\in\mathcal P_N\). (b) \(|\nabla^bu(x)|\le C\,\mathsf m_s(x)^{N-2-b}\|u\|_{[s]}\) for \(b\le N-2\). (c) \(\|u_1u_2\overline{u_3}\|_{[s]}\le C\prod\|u_i\|_{[s]}\). (d) \(\|e^{i\sigma\Delta}u\|_{[s]}\le C\|u\|_{[s]}\) if \(|\sigma|\le s\).*

*Proof.* (a) is Lemma 3.1(a). (b) For \(b\le N-3\) use on the disc with centre \(x\) and radius \(cr\), \(r=\mathsf m_s(x)\), where \(\mathsf m_s\) is comparable to \(r\), the Sobolev inequality \(|w(x)|\le C(r^{-1}\|w\|_{L^2}+r\|\nabla^2w\|_{L^2})\) for \(w=\nabla^bu\): both terms are \(\le Cr^{N-2-b}\|u\|_{[s]}\). For \(b=N-2\) use \(H^2\subset L^\infty\). (c) Let \(b_1+b_2+b_3=b\le N-1\), \(b_1\ge b_2,b_3\); so \(b_2,b_3\le N-2\). By (b) \(\mathsf m_s^{-(N-1-b)}|\nabla^{b_1}u_1||\nabla^{b_2}u_2||\nabla^{b_3}u_3|\le C\mathsf m_s^{-(N-1-b_1)}|\nabla^{b_1}u_1|\,\mathsf m_s^{2(N-2)}\|u_2\|_{[s]}\|u_3\|_{[s]}\), and \(\mathsf m_s\le1\). \(X_N\) is an algebra. (d) Let \(A_b(\sigma)=\|\mathsf m_s^{-(N-1-b)}\nabla^be^{i\sigma\Delta}u\|_{L^2}\). \(A_{N-1}\) is constant. For \(b\le N-2\), an integration by parts and \(|\nabla\mathsf m_s|\le C\) give \(|A_b'|\le C\|\mathsf m_s^{-(N-b)}\nabla^{b+1}e^{i\sigma\Delta}u\|_{L^2}\le Cs^{-1}A_{b+1}\), since \(\mathsf m_s^{-(N-b)}=\mathsf m_s^{-2}\mathsf m_s^{-(N-2-b)}\) and \(\mathsf m_s^{-2}\le s^{-1}\). Integrate over \(|\sigma|\le s\) and use descending induction in \(b\). In \(X_N\) \(e^{i\sigma\Delta}\), \(|\sigma|\le1\), is bounded (Fourier transform). \(\square\)

Let \(\mathcal Z\) be the Banach space of all \(z\in C([-1,0];X_N)\) with \(\|z\|_{\mathcal Z}:=\sup_t\|z(t)\|_{[|t|]}<\infty\).

**Lemma 5.2.** *There is \(\delta_1>0\) such that for \(z^*\in\mathcal P_N\), \(\delta:=\|z^*\|_{X_N}<\delta_1\), the equation \(iz_t+\Delta z+|z|^2z=0\), \(z(0)=z^*\), has a solution \(z\in\mathcal Z\), \(\|z\|_{\mathcal Z}\le C\delta\); it is the only one in \(C([-1,0];H^2)\), and \(z^*\mapsto z\in\mathcal Z\) is real-analytic.*

*Proof.* The equation is \(z(t)=e^{it\Delta}z^*+z_r[z](t)\) with

\[ z_r[z](t):=i\int_0^te^{i(t-t')\Delta}(|z|^2z)(t')\,dt' . \tag{5.2}\]

For \(t\le t'\le0\) we have \(|t-t'|\le|t|\), so by Lemma 5.1 \(\|e^{i(t-t')\Delta}(|z|^2z)(t')\|_{[|t|]}\le C\|(|z|^2z)(t')\|_{[|t|]}\le C\|(|z|^2z)(t')\|_{[|t'|]}\le C\|z\|_{\mathcal Z}^3\), and \(\|e^{it\Delta}z^*\|_{[|t|]}\le C\|z^*\|_{[0]}\le C\delta\). So the right side is a contraction on a small ball of \(\mathcal Z\); it is a continuous polynomial in \((z^*,z)\), and the implicit function theorem gives the analyticity. \(\square\)

### 5.2 The variables \((\tau,y)\)

From now on \(\lambda:=(1+\tau)^{-1}\); so \(\frac12T^{-1}\le\lambda\le\sqrt2\,T^{-1}\). For \(z\in\mathcal Z\) put

\[ \zeta(\tau,y)=\zeta[z](\tau,y):=e^{-i-i\tau}\lambda\,z(-\lambda,\lambda y)\,e^{i\lambda|y|^2/4},\qquad\tau\ge0. \tag{5.3}\]

This is the pseudo-conformal transformation (Section 0). \(\zeta\) depends linearly on \(z\); if \(iz_t+\Delta z+|z|^2z=0\), then \(\partial_\tau\zeta=A_0\zeta+i|\zeta|^2\zeta\), and if \(iz_t+\Delta z=0\), then \(\partial_\tau\zeta=A_0\zeta\). In the latter case \(\zeta(\tau)=U_0(\tau)g\) with \(g=\zeta(0)\). From \(e^{i\tau\Delta}g(y)=(4\pi i\tau)^{-1}\int e^{i|y-y'|^2/(4\tau)}g(y')dy'\), \(x=\lambda y\), \(\lambda\tau=1-\lambda\), \(\frac1{\lambda(1-\lambda)}=\frac1\lambda+\frac1{1-\lambda}\) one gets

\[ z(-\lambda,x)=\frac{e^i}{4\pi i(1-\lambda)}\,e^{\frac{i|x|^2}{4(1-\lambda)}}\,\big[e^{i|\cdot|^2/(4\tau)}g\big]^\wedge\Big(\frac x{2(1-\lambda)}\Big),\qquad\text{so}\quad z(0,x)=(\mathfrak Tg)(x):=\frac{e^i}{4\pi i}e^{i|x|^2/4}\,\hat g\Big(\frac x2\Big). \tag{5.4}\]

\(\mathfrak T\) is an isomorphism of \(\mathbb F_N\) onto \(\mathcal P_N\): the Fourier transform, dilations and the multiplication by \(e^{i|x|^2/4}\) are isomorphisms of \(X_N\), and the last two and their inverses preserve the vanishing of the derivatives of order \(\le N-2\) at \(0\).

**Lemma 5.3.** *Let \(z\in\mathcal Z\), \(\|z\|_{\mathcal Z}\le1\), \(\zeta=\zeta[z]\), \(\mathsf m:=\mathsf m_\lambda(\lambda y)\). Then \(\|\zeta(\tau)\|_{H^N}\le C\), \(\|\zeta(\tau)\|_{L^\infty}\le CT^{-1}\), and*

\[ |\nabla_y^b\zeta(\tau,y)|\le C\lambda\,\mathsf m^{N-2+b}\quad(b\le N-2),\qquad |\nabla_y^b\zeta(\tau,y)|\le C\lambda\,\mathsf m^{N-2+b}\langle\lambda y\rangle^2+R_b(\tau,y)\quad(b=N-1,N), \tag{5.5}\]

*with \(\|R_b(\tau)\|_{L^2}\le C\lambda^{N-1}\).*

*Proof.* Put \(x=\lambda y\). We have \(|\nabla_y^ce^{i\lambda|y|^2/4}|\le C(|x|+\sqrt\lambda)^c\), so \(|\nabla_y^b\zeta|\le C\lambda\sum_{b'\le b}\lambda^{b'}(|x|+\sqrt\lambda)^{b-b'}|\nabla_x^{b'}z(-\lambda,x)|\). Taking \(L^2\)-norms, \(\|\cdot\|_{L^2_y}=\lambda^{-1}\|\cdot\|_{L^2_x}\), we get \(\|\zeta\|_{H^N}\le C\|z(-\lambda)\|_{X_N}\). The terms with \(b'\ge N-1\) (and so \(b-b'\le1\)) define \(R_b\); \(\|R_b\|_{L^2}\le C\lambda^{N-1}\|z(-\lambda)\|_{X_N}\). For \(b'\le N-2\), Lemma 5.1(b) and (3.1) with Sobolev's inequality give \(|\nabla^{b'}z(-\lambda,x)|\le C\min(\mathsf m^{N-2-b'},\langle x\rangle^{-(N-2-b')})\). If \(|x|\le1\), use \(\lambda\le\mathsf m^2\), \(|x|+\sqrt\lambda\le C\mathsf m\): the term is \(\le C\lambda\,\mathsf m^{2b'+(b-b')+(N-2-b')}=C\lambda\,\mathsf m^{N-2+b}\). If \(|x|\ge1\), \(\mathsf m\ge c\) and the term is \(\le C\lambda\langle x\rangle^{b-b'-(N-2-b')}=C\lambda\langle x\rangle^{b-N+2}\). \(\square\)

### 5.3 The nonlinear part of \(\zeta\) near the soliton

**Lemma 5.4.** *Let \(z\in\mathcal Z\), \(\|z\|_{\mathcal Z}\le1\), and let \(\zeta_r:=\zeta[z_r[z]]\), with \(z_r\) from (5.2). Then \(\|\varrho\zeta_r(\tau)\|_{H^N}\le CT^{-N-1}\) for \(\tau\ge0\). The same estimate holds for the trilinear form belonging to \(\zeta_r\).*

*Proof.* We write the proof for \(\zeta_r\); it uses only bounds for the three factors separately. Let \(G=|z|^2z\) and \(z_r=z_r[z]\). For \(\lambda\ge\frac12\) the estimate follows from \(\|z_r(t)\|_{X_N}\le C\). Let \(\lambda<\frac12\), \(r_0:=\sqrt\lambda\).

*Claim: if \(|x|\le\frac{r_0}4\), \(b\le N-2\), \(-\lambda\le t'\le0\), \(|\sigma|\le\lambda\), then \(|\nabla^be^{i\sigma\Delta}G(t')(x)|\le C\lambda^{N-1-b}\).*

Let \(\chi\in C_c^\infty(|x'|<1)\), \(\chi=1\) for \(|x'|\le\frac12\), \(G_1:=\chi(\cdot/r_0)G(t')\), \(G_2:=G(t')-G_1\).

*Near part.* For \(|x'|\le r_0\) we have \(\mathsf m_{|t'|}(x')\le2r_0\), so \(|\nabla^bz(t',x')|\le Cr_0^{N-2-b}\), \(b\le N-2\), by Lemma 5.1(b), and \(\|\nabla^bz(t')\|_{L^2}\le1\) for \(b=N-1,N\). By Leibniz' rule \(\|\nabla^bG_1\|_{L^2}\le Cr_0^{3(N-2)-b+1}\) for \(b\le N-2\), and \(\le Cr_0^{2N-5}\) for \(b=N-1,N\). With \(\|w\|_{L^\infty}\le C\|w\|_{L^2}^{1/2}\|\nabla^2w\|_{L^2}^{1/2}\) and the conservation of \(L^2\)-norms we get \(\|\nabla^be^{i\sigma\Delta}G_1\|_{L^\infty}\le Cr_0^{3N-6-b}\) for \(b\le N-4\), and \(\le Cr_0^{2N-5}\) for \(b=N-3,N-2\). Both are \(\le Cr_0^{2(N-1-b)}\), since \(N\ge8\).

*Far part.* \(G_2=0\) for \(|x'|\le\frac{r_0}2\), and \(|x'-x|\ge\frac12|x'|\) on its support. For \(\sigma\ne0\), \(\nabla^be^{i\sigma\Delta}G_2(x)=(4\pi i\sigma)^{-1}\int e^{i|x-x'|^2/(4\sigma)}\nabla^bG_2(x')dx'\). Integrate by parts \(N-b\) times with the operator \(\frac{2\sigma}i\frac{x'-x}{|x'-x|^2}\cdot\nabla_{x'}\), which reproduces the exponential (there are no boundary terms at infinity: insert a cut-off \(\chi(x'/R)\) and let \(R\to\infty\); \(\nabla^bG_2\in L^1\), because \(\langle x'\rangle^{N-b}\nabla^bG_2\in L^2\) by (3.1) and \(N-b\ge2\), and the integrals in the next formula converge, as is shown below):

\[ |\nabla^be^{i\sigma\Delta}G_2(x)|\le C|\sigma|^{N-b-1}\sum_{c\le N-b}\int_{|x'|\ge r_0/2}|x'|^{-2(N-b)+c}\,|\nabla^{b+c}G_2(x')|\,dx' . \]

As \(N-b-1\ge1\) and \(|\sigma|\le\lambda\), it remains to bound the integrals. For \(|x'|\ge1\) the weight is \(\le|x'|^{-2}\), which is in \(L^2(|x'|\ge1)\), and \(\|G\|_{H^N}\le C\). For \(\frac{r_0}2\le|x'|\le1\) we have \(\mathsf m_{|t'|}(x')\le C|x'|\), so \(|\nabla^bz(t',x')|\le C|x'|^{N-2-b}\) for \(b\le N-2\). So \(\nabla^{b+c}G_2\) is a sum of terms which are \(O(|x'|^{3(N-2)-b-c})\), and, if \(b+c\ge N-1\), of terms \(O(|x'|^{2(N-2)-1})\,(|\nabla^{N-1}z|+|\nabla^Nz|)\) (derivatives of the cut-off are \(O(|x'|^{-1})\) each). The first ones contribute \(\int_{|x'|\le1}|x'|^{N-6+b}dx'\le C\). For the second ones the weight is \(\le|x'|^{-2(N-b)+c}\) with \(c\ge N-1-b\), so \(\le|x'|^{-(N-b)-1}\), the product of the weight and the power is \(\le|x'|^{N-6+b}\le1\), and \(\|\nabla^{N-1}z\|_{L^2}+\|\nabla^Nz\|_{L^2}\le1\). This proves the claim. (For \(\sigma=0\), \(\nabla^bG_2(x)=0\).)

*Conclusion.* Let \(Z(y):=z_r(-\lambda,\lambda y)\) and \(\varrho'(y):=e^{-\langle y\rangle/16}\). By (5.2) and the claim \(|\nabla_y^bZ(y)|\le C\lambda^b\cdot\lambda\cdot\lambda^{N-1-b}=C\lambda^N\) for \(b\le N-2\), \(|y|\le\frac1{4\sqrt\lambda}\). For other \(y\), \(\varrho'(y)\le Ce^{-c/\sqrt\lambda}\), and \(|\nabla_y^bZ|\le C\|z_r\|_{H^N}\le C\). Moreover \(\|\nabla_y^NZ\|_{L^2_y}=\lambda^{N-1}\|\nabla_x^Nz_r(-\lambda)\|_{L^2}\le\lambda^{N-1}\int_{-\lambda}^0\|G(t')\|_{H^N}dt'\le C\lambda^N\). By interpolation (for \(\nabla^{N-1}Z\)) \(\|\varrho'Z\|_{H^N}\le C\lambda^N\). Since \(\zeta_r=e^{-i-i\tau}\lambda Ze^{i\lambda|y|^2/4}\) and \(|\nabla_y^ce^{i\lambda|y|^2/4}|\le C\langle y\rangle^c\), \(\|\varrho\zeta_r\|_{H^N}\le C\lambda\|\varrho'Z\|_{H^N}\le C\lambda^{N+1}\). \(\square\)

---

## 6. The nonlinear problem

### 6.1 The equation for \(w\)

Let \(g\in\mathbb F_N\), \(z\in\mathcal Z\), and let \(w\in C([0,\infty);X_N)\). Put

\[ \varpi=\varpi[g]:=U(\tau)\mathcal Wg-U_0(\tau)g,\qquad\zeta=\zeta[z],\qquad\zeta_r:=\zeta[z_r[z]] \tag{6.1}\]

(Proposition 3.3, (5.3), (5.2)). If \(z=z[g]\) is the solution of Lemma 5.2 with \(z(0)=\mathfrak Tg\), then \(\zeta=U_0(\tau)g+\zeta_r\) by (5.4), so

\[ \zeta+\varpi=U(\tau)\mathcal Wg+\zeta_r,\qquad\partial_\tau\zeta=A_0\zeta+i|\zeta|^2\zeta,\qquad\partial_\tau\varpi=A\varpi+i\mathsf VU_0(\tau)g . \]

Hence \(\eta:=\zeta+\varpi+w\) is a solution of (1.3) if and only if

\[ \partial_\tau w=Aw+\mathsf S,\qquad \mathsf S=\mathsf S_1+\mathsf S_2+\mathsf S_3,\qquad \mathsf S_1=i\mathsf V\zeta_r,\quad \mathsf S_2=iQ(2|\eta|^2+\eta^2),\quad \mathsf S_3=i(|\eta|^2\eta-|\zeta|^2\zeta). \tag{6.2}\]

We look for the solution of (6.2) that vanishes at \(\tau=\infty\):

\[ w=\mathcal I[\mathsf S],\qquad\mathcal I[\mathsf S](\tau):=-\int_\tau^\infty U(\tau-s)\mathsf S(s)\,ds . \tag{6.3}\]

Let \(\mathbb W\) be the Banach space of all \(w\in C([0,\infty);X_N)\) with (\(|\cdot|\) is a norm on \(N_0\))

\[ \|w\|_{\mathbb W}:=\sup_{\tau\ge0}\Big(T^{N+\frac12}\|P_cw(\tau)\|_{H^N}+T^{\frac12}\big\||y|^NP_cw(\tau)\big\|_{L^2}+T^\kappa|P_0w(\tau)|\Big)<\infty . \tag{6.4}\]

### 6.2 The operator \(\mathcal I\)

**Lemma 6.1.** *Let \(\mathsf S\in C([0,\infty);X_N)\) be a sum \(\mathsf S=\mathsf S_a+\mathsf S_b\) such that for all \(\tau\ge0\)*

\[ \Big(\int_\tau^\infty\|\varrho^{-1}\mathsf S_a\|_{H^N}^2ds\Big)^{\frac12}\le BT^{-N-\frac12},\quad\|\mathsf S_b(\tau)\|_{H^N}\le BT^{-N-\frac32},\quad\||y|^N\mathsf S(\tau)\|_{L^2}\le BT^{-2},\quad|P_0\mathsf S(\tau)|\le BT^{-N-1}. \tag{6.5}\]

*Then \(\mathcal I[\mathsf S]\in\mathbb W\) is well defined, \(\|\mathcal I[\mathsf S]\|_{\mathbb W}\le CB\), and \(w=\mathcal I[\mathsf S]\) solves \(\partial_\tau w=Aw+\mathsf S\) (in the integrated form). It is the only solution in \(\mathbb W\).*

*Proof.* *The part in \(N_0\).* On \(N_0\) \(U\) is a polynomial of degree \(\le3\), so \(|P_0\mathcal I[\mathsf S](\tau)|\le CB\int_\tau^\infty\langle s-\tau\rangle^3\langle s\rangle^{-N-1}ds\le CBT^{3-N}\le CBT^{-\kappa}\), because \(N\ge7\).

*The norm in \(H^N\).* By the Cauchy–Schwarz inequality on the intervals \(2^jT\le\langle s\rangle\le2^{j+1}T\), \(j\ge0\), the first condition in (6.5) implies \(\int_\tau^\infty\|\varrho^{-1}\mathsf S_a\|_{H^N}ds\le CBT^{-N}\); so all integrals in this proof converge absolutely in \(H^N\). For \(0\le\tau\le\tau_1\le\infty\) let \(v^{\tau_1}(\tau):=-\int_\tau^{\tau_1}U(\tau-s)P_c\mathsf S(s)ds\). By (2.8), applied to \(\mathsf S_a1_{\{s<\tau_1\}}\), and by Lemma 1.6,

\[ \|v^{\tau_1}(\tau)\|_{H^N}\le CBT^{-N-\frac12}+C\int_\tau^\infty B\langle s\rangle^{-N-\frac32}ds\le CBT^{-N-\frac12}. \tag{6.6}\]

The same estimate for the integral from \(\tau_1\) to \(\infty\) shows that \(v^{\tau_1}\to v^\infty=P_c\mathcal I[\mathsf S]\) in \(H^N\), uniformly in \(\tau\le\tau_1\), i.e. \(\sup_{\tau\le\tau_1}\|v^{\tau_1}(\tau)-v^\infty(\tau)\|_{H^N}\to0\).

*An interpolation inequality.* For \(v\in X_N\)

\[ \||y|^{N-1}\nabla v\|_{L^2}\le C\||y|^Nv\|_{L^2}^{1-\frac1N}\|\nabla^Nv\|_{L^2}^{\frac1N}. \tag{6.7}\]

Indeed \(\|v\|_{L^2(|y|\le1)}\le C(\|\nabla^Nv\|_{L^2(|y|\le2)}+\|v\|_{L^2(1\le|y|\le2)})\) (by compactness: a polynomial which vanishes on \(1\le|y|\le2\) is \(0\)), so \(\|v\|_{L^2}\le C(\|\nabla^Nv\|_{L^2}+\||y|^Nv\|_{L^2})\), and (3.1) gives \(\||y|^{N-1}\nabla v\|_{L^2}\le C(\|\nabla^Nv\|_{L^2}+\||y|^Nv\|_{L^2})\). Apply this to \(v(\mu\,\cdot)\): \(\||y|^{N-1}\nabla v\|_{L^2}\le C(\mu^{2N-2}\|\nabla^Nv\|_{L^2}+\mu^{-2}\||y|^Nv\|_{L^2})\) for all \(\mu>0\), and choose \(\mu^{2N}=\||y|^Nv\|_{L^2}/\|\nabla^Nv\|_{L^2}\).

*The weighted norm.* \(U\) is a strongly continuous group on \(X_N\) (for \(U_0\) use \(ye^{i\tau\Delta}=e^{i\tau\Delta}(y-2i\tau\nabla)\); \(\mathsf V\) is bounded on \(X_N\)). Let \(\tau_1<\infty\), \(v:=v^{\tau_1}\), \(G:=P_c\mathsf S\). Then \(v\in C([0,\tau_1];X_N)\), \(\partial_\tau v=Av+G\), \(v(\tau_1)=0\). Let \(Y(\tau):=\||y|^Nv(\tau)\|_{L^2}\). As \(\mathrm{Re}\int\mathsf w\bar v\,i\Delta v=-\mathrm{Re}\,i\int\bar v\,\nabla\mathsf w\cdot\nabla v\) for a real weight \(\mathsf w\), we get with \(\mathsf w=|y|^{2N}\) almost everywhere

\[ |Y'|\le C\||y|^{N-1}\nabla v\|_{L^2}+\||y|^N\mathsf Vv\|_{L^2}+\||y|^NG\|_{L^2}\le C\big(Y^{1-\frac1N}\|v\|_{H^N}^{\frac1N}+\|v\|_{L^2}+BT^{-2}\big); \tag{6.8}\]

(\(\||y|^NP_0\mathsf S\|_{L^2}\le C|P_0\mathsf S|\)). To justify (6.8), take first the weights \(\mathsf w_\epsilon=|y|^{2N}(1+\epsilon|y|^2)^{-1}\), \(\epsilon>0\). For them all integrals converge, because \(\mathsf w_\epsilon\le\epsilon^{-1}|y|^{2N-2}\) and \(|y|^{N-2}\Delta v\in L^2\), and \(|\nabla\mathsf w_\epsilon|\le(2N+2)|y|^{-1}\mathsf w_\epsilon\). Since \(v\in C([0,\tau_1];X_N)\cap C^1([0,\tau_1];X_{N-2})\), the function \((\int\mathsf w_\epsilon|v|^2)^{1/2}\) can be differentiated in \(\tau\) where it is not \(0\), and its increment over any interval is at most the integral of the right side of (6.8) (with \(Y\) itself, which is finite and continuous), with constants that do not depend on \(\epsilon\); let \(\epsilon\to0\). In particular \(Y\) is Lipschitz continuous. Let \(M:=\sup_{\tau\le\tau_1}T^{\frac12}Y(\tau)<\infty\). By (6.6) the right side is \(\le C(M^{1-\frac1N}B^{\frac1N}+B)T^{-\frac32}\), because \(-\frac12(1-\frac1N)-\frac1N(N+\frac12)=-\frac32\). Integrate from \(\tau\) to \(\tau_1\): \(M\le C(M^{1-\frac1N}B^{\frac1N}+B)\), so \(M\le C'B\) with \(C'\) independent of \(\tau_1\).

*The limit \(\tau_1\to\infty\).* For \(\tau_1<\tau_2\) the function \(v^{\tau_2}-v^{\tau_1}\) is on \([0,\tau_1]\) the solution of \(\partial_\tau v=Av\) with the value \(v^{\tau_2}(\tau_1)\) at \(\tau_1\). Let \(T_1=\langle\tau_1\rangle\). Its \(H^N\)-norm is \(\le CBT_1^{-N-\frac12}\) by Lemma 1.6, and \(Y(\tau_1)\le C'BT_1^{-\frac12}\). By (6.8) with \(G=0\), \(M_1:=\sup_{\tau\le\tau_1}Y\) satisfies \(M_1\le C'BT_1^{-\frac12}+CT_1\big(M_1^{1-\frac1N}(BT_1^{-N-\frac12})^{\frac1N}+BT_1^{-N-\frac12}\big)\le CBT_1^{-\frac12}+CM_1^{1-\frac1N}(BT_1^{-\frac12})^{\frac1N}\), so \(M_1\le CBT_1^{-\frac12}\to0\). So \(v^{\tau_1}\to v^\infty\) in \(X_N\), locally uniformly in \(\tau\); \(v^\infty\in C([0,\infty);X_N)\), \(\||y|^Nv^\infty(\tau)\|_{L^2}\le C'BT^{-\frac12}\), and \(\mathcal I[\mathsf S]=v^\infty+P_0\mathcal I[\mathsf S]\) solves the equation.

*Uniqueness.* Let \(w\in\mathbb W\), \(\partial_\tau w=Aw\). Then \(\|P_cw(\tau)\|_{H^N}\le C\|P_cw(\tau_1)\|_{H^N}\to0\) and \(|P_0w(\tau)|\le C\langle\tau_1-\tau\rangle^3T_1^{-\kappa}\to0\) for \(\tau_1\to\infty\), since \(\kappa>3\). \(\square\)

### 6.3 Estimates for the source terms

Let \(\gamma:=\|g\|_{X_N}+\|z\|_{\mathcal Z}+\|w\|_{\mathbb W}\), where now \(g\in\mathbb F_N\), \(z\in\mathcal Z\) and \(w\in\mathbb W\) are arbitrary, with \(\gamma\le1\). Put \(w_c:=P_cw\), \(n:=P_0w\), and define \(\mathsf S_1=i\mathsf V\zeta_r\), \(\mathsf S_2=iQ(2|\eta_2|^2+\eta_2^2)\), \(\mathsf S_3=i(|\eta_3|^2\eta_3-|\zeta|^2\zeta)\) with

\[ \eta_2:=U(\tau)\mathcal Wg+\zeta_r+w_c+n,\qquad\eta_3:=\zeta+\varpi+w_c+n \tag{6.9}\]

(if \(z=z[g]\), then \(\eta_2=\eta_3=\eta\)). We use the following estimates, which are homogeneous in each of the functions \(g,z,w\).

* *Global:* for \(u\in\{\zeta,\varpi,w_c,n\}\): \(\|u\|_{H^N}\le C\gamma\), \(\|u\|_{L^\infty}\le C\gamma T^{-1}\) (Lemma 5.3, (3.10), (6.4)); and \(\||y|^N\varpi\|_{L^2}+\||y|^Nw_c\|_{L^2}\le C\gamma\).
* *Local:* \(\|\varrho u\|_{H^N}\le C\gamma T^{-N/2}\) for \(u\in\{\zeta,\varpi,w_c,n\}\). For \(\varpi,w_c,n\) this follows from (3.10), (6.4) and \(\kappa\ge\frac N2\), for \(\zeta\) from (5.5), because \(\mathsf m_\lambda(\lambda y)\le\sqrt\lambda\,\langle y\rangle\), so that \(|\nabla^b\zeta|\le C\gamma\lambda^{N/2}\langle y\rangle^{2N}\) for \(b\le N-2\), and for \(b=N-1,N\) up to \(R_b\).
* *Local, for \(\eta_2\):*

\[ \|\varrho\eta_2(\tau)\|_{H^{N-2}}\le C\gamma T^{-\kappa},\qquad\Big(\int_\tau^\infty\|\varrho\eta_2\|_{H^N}^2ds\Big)^{1/2}\le C\gamma T^{-N/2}. \tag{6.10}\]

For \(U\mathcal Wg\) this is (3.7); for \(\zeta_r\) use Lemma 5.4; for \(w_c\), \(n\) use (6.4) and \(\kappa-\frac12=\frac N2\).

**Lemma 6.2.** *\(\mathsf S=\mathsf S_1+\mathsf S_2+\mathsf S_3\) satisfies the assumptions of Lemma 6.1 with \(B=C\gamma^2\).*

*Proof.* *(1) \(\mathsf S_1\)* belongs to \(\mathsf S_a\): \(\|\varrho^{-1}\mathsf S_1\|_{H^N}\le C\|\varrho\zeta_r\|_{H^N}\le C\gamma^3T^{-N-1}\).

*(2) \(\mathsf S_2\)* belongs to \(\mathsf S_a\). As \(Q\varrho^{-3}\) is bounded with all derivatives and \(H^{N-2}\subset L^\infty\), \(\|\varrho^{-1}\mathsf S_2\|_{H^N}\le C\|(\varrho\eta_2)(\varrho\eta_2)\|_{H^N}\le C\|\varrho\eta_2\|_{H^{N-2}}\|\varrho\eta_2\|_{H^N}\) (the same with \(\bar\eta_2\)). By (6.10) its norm in \(L^2((\tau,\infty))\) is \(\le C\gamma^2T^{-\kappa-\frac N2}=C\gamma^2T^{-N-\frac12}\).

*(3) The terms of \(\mathsf S_3\) that contain \(n\)* belong to \(\mathsf S_a\). Let \(\mathsf u=n\,u_1u_2\), \(u_i\in\{\zeta,\varpi,w_c,n\}\) (complex conjugates play no role). The elements of \(N_0\) are \(O(e^{-|y|/2})\) with their derivatives, so \(\varrho^{-3}n\) is bounded with its derivatives by \(C|n|\), and \(\|\varrho^{-1}\mathsf u\|_{H^N}\le C|n|\,\|\varrho u_1\|_{H^N}\|\varrho u_2\|_{H^N}\le C\gamma^3T^{-\kappa-N}\), with \(L^2((\tau,\infty))\)-norm \(\le C\gamma^3T^{-\frac{3N}2}\), and \(\frac{3N}2\ge N+\frac12\).

*(4) The terms with \(w_c\) and without \(n\)* belong to \(\mathsf S_b\). For \(u_1,u_2\in\{\zeta,\varpi,w_c\}\)

\[ \|w_cu_1u_2\|_{H^N}\le C\big(\|w_c\|_{H^N}\|u_1\|_{L^\infty}\|u_2\|_{L^\infty}+\|w_c\|_{L^\infty}(\|u_1\|_{H^N}\|u_2\|_{L^\infty}+\|u_1\|_{L^\infty}\|u_2\|_{H^N})\big)\le C\gamma^3T^{-N-\frac12-1}. \]

*(5) The other terms*, \(\varpi\zeta^2,\varpi^2\zeta,\varpi^3\) (with complex conjugates in some places), belong to \(\mathsf S_b\); we show that their \(H^N\)-norms are \(\le C\gamma^3T^{-N-2}\). For \(\tau\le1\) this is clear. Let \(\tau\ge1\), so \(\lambda\le\frac12\) and \(\frac12\lambda^{-1/2}\le\sqrt\tau\le\lambda^{-1/2}\). First, \(\|\varpi^3\|_{H^N}\le C\|\varpi\|_{H^N}^3\le C\gamma^3\lambda^{3N/2}\), and \(\frac{3N}2\ge N+2\). For the other two let \(b_1+b_2+b_3=b\le N\). By (5.5), with \(x=\lambda y\),

\[ |\nabla^c\zeta|\le C\gamma\lambda^{N/2}+R_c\quad(|y|\le\sqrt\tau),\qquad|\nabla^c\zeta|\le C\gamma\lambda\,\mathsf m^{N-2+c}\langle x\rangle^{2}+R_c,\quad\mathsf m\le C\min(1,|x|)\quad(|y|\ge\sqrt\tau), \tag{6.11}\]

where \(R_c=0\) and the factor \(\langle x\rangle^2\) is absent for \(c\le N-2\), and \(\|R_c\|_{L^2}\le C\gamma\lambda^{N-1}\).

*\(\nabla^{b_1}\varpi\nabla^{b_2}\zeta\nabla^{b_3}\zeta\), \(b_2\ge b_3\).* If \(b_2\ge N-1\), then \(b_1,b_3\le1\), and the term with \(R_{b_2}\) is \(\le\|\nabla^{b_1}\varpi\|_{L^\infty}\|\nabla^{b_3}\zeta\|_{L^\infty}\|R_{b_2}\|_{L^2}\le C\gamma^3\lambda^{\frac N2+1+N-1}\) in \(L^2\). The other parts: over \(|y|\le\sqrt\tau\) the \(L^2\)-norm is \(\le C\gamma^2\lambda^N\|\varpi\|_{H^N}\le C\gamma^3\lambda^{3N/2}\). Over \(|y|\ge\sqrt\tau\) we use (3.11), \(\||y|^{N-b_1}\nabla^{b_1}\varpi\|_{L^2(|y|\ge\sqrt\tau)}\le C\gamma\lambda^{b_1}\), and

\[ |y|^{-(N-b_1)}|\nabla^{b_2}\zeta\nabla^{b_3}\zeta|\le C\gamma^2\lambda^{N-b_1}|x|^{-(N-b_1)}\cdot\lambda^2\,\mathsf m^{2N-4+b_2+b_3}\langle x\rangle^2\le C\gamma^2\lambda^{N-b_1+2}, \]

since the exponent \(2N-4+b_2+b_3-N+b_1\) is \(\ge0\), and for \(|x|\ge1\) the factor \(\langle x\rangle^2\) occurs only if \(b_1\le1\). So the \(L^2\)-norm is \(\le C\gamma^3\lambda^{N+2}\).

*\(\nabla^{b_1}\varpi\nabla^{b_2}\varpi\nabla^{b_3}\zeta\), \(b_1\ge b_2\).* So \(b_2\le\frac N2\) and \(\|\nabla^{b_2}\varpi\|_{L^\infty}\le C\|\varpi\|_{H^N}\le C\gamma\lambda^{N/2}\). The term with \(R_{b_3}\) (\(b_3\ge N-1\), \(b_1\le1\)) is \(\le C\gamma^3\lambda^{N+N-1}\). The other part is over \(|y|\le\sqrt\tau\) \(\le C\gamma\lambda^{N/2}\|\varpi\|_{H^N}^2\le C\gamma^3\lambda^{3N/2}\), and over \(|y|\ge\sqrt\tau\)

\[ \le C\gamma\lambda^{b_1}\cdot C\gamma\lambda^{N/2}\cdot\sup_{|x|\ge\frac12\sqrt\lambda}C\gamma\lambda^{N-b_1}|x|^{-(N-b_1)}\lambda\,\mathsf m^{N-2+b_3}\langle x\rangle^2\le C\gamma^3\lambda^{\frac{3N}2+1}\sup_{|x|\ge\frac12\sqrt\lambda}\big(1+|x|^{b_1+b_3-2}\big)\le C\gamma^3\lambda^{\frac{3N}2} . \]

*(6) The weighted norm.* \(\||y|^N\mathsf S_1\|_{L^2}+\||y|^N\mathsf S_2\|_{L^2}\le C\|\varrho\zeta_r\|_{L^2}+C\|\varrho\eta_2\|_{H^{N-2}}^2\le C\gamma^2T^{-N-1}\), and the terms in (3) are \(\le C\gamma^3T^{-\kappa-N}\) in \(\mathbb E'\). Every other term of \(\mathsf S_3\) contains a factor \(\varpi\) or \(w_c\). Put the weight on this factor and estimate the two other ones in \(L^\infty\): \(\||y|^N\mathsf S_3\|_{L^2}\le C\gamma^3T^{-2}\).

*(7) The part in \(N_0\).* \(|P_0\mathsf S|\le C\|e^{-|y|/2}\mathsf S\|_{L^1}\) by (1.12). So \(|P_0\mathsf S_1|\le C\|\varrho\zeta_r\|_{L^2}\le C\gamma^3T^{-N-1}\), \(|P_0\mathsf S_2|\le C\|\varrho\eta_2\|_{H^{N-2}}^2\le C\gamma^2T^{-2\kappa}=C\gamma^2T^{-N-1}\), and, by the local bounds, \(|P_0\mathsf S_3|\le C\gamma^3T^{-3N/2}\le C\gamma^3T^{-N-1}\). \(\square\)

### 6.4 Solution

**Proposition 6.3.** *There are \(\gamma_0,\gamma_1,C>0\) such that for every \(g\in\mathbb F_N\) with \(\|g\|_{X_N}<\gamma_0\) the equation (6.2), (6.3), with \(z=z[g]\), has exactly one solution \(w=w[g]\in\mathbb W\) with \(\|w\|_{\mathbb W}<\gamma_1\). The map \(g\mapsto w[g]\in\mathbb W\) is real-analytic, and \(\|w[g]\|_{\mathbb W}\le C\|g\|_{X_N}^2\). The function \(\eta[g]:=\zeta+\varpi+w\) is in \(C([0,\infty);X_N)\), solves (1.3), and*

\[ \|\eta(\tau)\|_{H^N}\le C\|g\|_{X_N},\qquad\|\eta(\tau)\|_{L^\infty}\le CT^{-1}\|g\|_{X_N},\qquad\|\varrho\eta(\tau)\|_{H^{N-2}}\le CT^{-\kappa}\|g\|_{X_N}. \tag{6.12}\]

*Proof.* Insert (6.9) and expand: since \(\zeta,\varpi,w_c,n\) are linear and \(\zeta_r\) is trilinear in \(z\), \(\mathsf S=\mathsf S[g,z,w]\) is a finite sum of real-multilinear expressions of degrees between \(2\) and \(6\) in \((g,z,w)\). The estimates in the proof of Lemma 6.2 hold for each of these expressions, with the product of the norms of its arguments in place of the power of \(\gamma\), since they were obtained factor by factor. So by Lemma 6.1 \(\mathcal I\circ \mathsf S:\mathbb F_N\times\mathcal Z\times\mathbb W\to\mathbb W\) is a continuous polynomial map without terms of degree \(0\) and \(1\). (\(\mathsf S\in C([0,\infty);X_N)\), because \(\zeta,\zeta_r,\varpi,w\) are in this space, and \(X_N\) is an algebra; for \(\zeta,\zeta_r\) use (5.3), \(z,z_r[z]\in C([-1,0];X_N)\), and that dilations and multiplications by \(e^{is|y|^2}\) are strongly continuous in \(X_N\); for \(\varpi=U(\tau)\mathcal Wg-U_0(\tau)g\) note that \(g,\mathcal Wg\in X_N\) and that \(U,U_0\) are strongly continuous groups on \(X_N\).) By Lemma 5.2 \(g\mapsto z[g]\in\mathcal Z\) is real-analytic near \(0\), \(\|z[g]\|_{\mathcal Z}\le C\|g\|_{X_N}\). So the equation \(w=\mathcal I[\mathsf S[g,z[g],w]]\) has, for small \(g\), exactly one small solution, and it depends real-analytically on \(g\) (contraction principle and implicit function theorem). \(\|w\|_{\mathbb W}\le C(\|g\|_{X_N}+\|w\|_{\mathbb W})^2\) gives the quadratic bound. By Section 6.1 \(\eta\) solves (1.3), and (6.12) follows from the global estimates and (6.10). \(\square\)

---

## 7. Proof of Theorems A and B

### 7.1 Theorem A

For \(g\in\mathbb F_N\), \(\|g\|_{X_N}<\gamma_0\), let \(\eta[g]\) be the function of Proposition 6.3 and

\[ \mathfrak F(g):=\eta[g](0)=\mathcal Wg+\zeta_r(0)+w[g](0)\in X_N . \tag{7.1}\]

\(\mathfrak F\) is real-analytic, because \(z\mapsto\zeta_r(0)=\zeta[z_r[z]](0)\in X_N\) is a continuous polynomial map on \(\mathcal Z\), \(w\mapsto w(0)\) is continuous on \(\mathbb W\), and by Lemma 5.2 and Proposition 6.3. Moreover \(\|\mathfrak F(g)-\mathcal Wg\|_{X_N}\le C\|g\|_{X_N}^2\). By Proposition 4.3 \(\mathcal W:\mathbb F_N\to Y_0\) is an isomorphism with inverse \(\Omega\). For \(f\in B_r\subset Y_0\), \(r\) small, put

\[ \Psi(f):=\mathfrak F(\Omega f)-f ,\qquad\text{so}\quad\|\Psi(f)\|_{X_N}\le C\|f\|_{X_N}^2. \tag{7.2}\]

*Part 1.* Let \(g=\Omega f\), \(\eta=\eta[g]\). Then \(v=e^{i\tau}(Q+\eta)\in C([0,\infty);X_N)\) solves (0.1), \(v(0)=Q+f+\Psi(f)\), and (0.7) is (6.12). It is the solution with these data, since solutions in \(C([0,\tau_0];H^2)\) are unique.

*Part 2.* By (5.4) \(e^{-i\tau}\big(v-e^{i\tau}Q-e^{i\tau\Delta}g\big)=\eta-U_0(\tau)g=\zeta_r+\varpi+w\). By (3.10) and (6.4) \(\|\varpi\|_{H^N}+\|w\|_{H^N}\to0\). In the proof of Lemma 5.3 we saw that \(\|\zeta[z'](\tau)\|_{H^N}\le C\|z'(-\lambda)\|_{X_N}\); for \(z'=z_r[z]\in C([-1,0];X_N)\), \(z'(0)=0\), this tends to \(0\) as \(\tau\to\infty\).

*Part 3.* Let \(X_N=Y_0\oplus Z_0\), and let \(\pi\) be the projection onto \(Y_0\) along \(Z_0\); it is bounded, because \(Y_0\) is closed and \(\dim Z_0<\infty\). The map \(\beta(f):=f+\pi\Psi(f)\) from \(B_r\) to \(Y_0\) is real-analytic and \(D\beta(0)=1\). If \(r\) is small, it is a real-analytic diffeomorphism of \(B_r\) onto an open neighbourhood \(U\) of \(0\) in \(Y_0\). Put \(G:=(1-\pi)\Psi\circ\beta^{-1}:U\to Z_0\). Then

\[ \mathcal M_0=\{Q+\beta(f)+(1-\pi)\Psi(f):f\in B_r\}=\{Q+f'+G(f'):f'\in U\},\qquad G(0)=0,\ DG(0)=0 . \]

\(\mathcal M_0\) is the graph of \(G\) in the open subset \(\{Q+f'+\mathsf z:f'\in U,\mathsf z\in Z_0\}\) of \(X_N\). So the condition in the definition of a submanifold (Section 0.2) holds at \(Q\), and at another point \(Q+f_0+G(f_0)\) with the map \(f'\mapsto G(f_0+f')-G(f_0)\). The codimension is \(\dim Z_0=N(N-1)+8\) by Proposition 4.3.

*Part 4.* Let \(\varepsilon_1:=\gamma_1\), the number in Proposition 6.3; \(r\) is so small that \(\|\Omega f\|_{X_N}<\gamma_0\) for \(f\in B_r\). If \(f\in B_r\), then the solution in part 1 has the stated form with \(g=\Omega f\) and \(w=w[g]\). Conversely, let \(g\in\Omega(B_r)\), and let \(v\in C([0,\infty);X_N)\) be a solution of (0.1) such that \(w:=e^{-i\tau}v-Q-\zeta-\varpi\) satisfies \(\|w\|_{\mathbb W}<\varepsilon_1\), where \(\zeta,\varpi\) belong to \(g\) and \(z=z[g]\). By Section 6.1 \(w\) solves (6.2). By Lemma 6.2 and Lemma 6.1 \(\mathcal I[\mathsf S]\in\mathbb W\) solves the same linear equation with the same \(\mathsf S\); so \(w=\mathcal I[\mathsf S]\) by the uniqueness statement in Lemma 6.1, and \(w=w[g]\) by Proposition 6.3. So \(v(0)=Q+\mathfrak F(g)=Q+f+\Psi(f)\) with \(f=\mathcal Wg\in B_r\), and \(v\) is the solution in part 1 that belongs to \(f\). \(\square\)

### 7.2 Theorem B

*The manifold and the solution.* \(\mathcal C\) is an isomorphism of \(X_N\) and \(\mathcal CQ=S(-1)\). So \(\mathcal M=\mathcal C\mathcal M_0\) is a real-analytic submanifold of codimension \(N(N-1)+8\) which contains \(S(-1)\), with the tangent space \(\mathcal CY_0\) there. Let \(u_0=\mathcal C(Q+f+\Psi(f))\), \(f\in B_r\), \(g=\Omega f\), let \(v\) be the solution of Theorem A and \(u\) the function (0.4). By Section 0.1 \(u\) solves (0.1) on \([-1,0)\), \(u(-1)=u_0\). Dilations and multiplications with \(e^{is|x|^2}\) are strongly continuous in \(X_N\), so \(u\in C([-1,0);X_N)\). \(u\) is the only solution with \(u(-1)=u_0\). Moreover \(\|f\|_{X_N}\le C\|u_0-S(-1)\|_{X_N}\), because \(\mathcal C^{-1}(u_0-S(-1))=f+\Psi(f)\), \(\|\Psi(f)\|\le\frac12\|f\|\) for small \(r\). Let \(\gamma=\|f\|_{X_N}\) and \(z=z[g]\), \(z^*=z(0)=\mathfrak Tg\). By (0.4) and (5.3), with \(\lambda=|t|\), \(\tau=\lambda^{-1}-1\),

\[ u(t,x)-S(t,x)-z(t,x)=\big(\mathcal Q_\lambda(\varpi+w)(\tau)\big)(x),\qquad(\mathcal Q_\lambda h)(x):=e^{i+i\tau}\lambda^{-1}e^{-i|x|^2/(4\lambda)}h(x/\lambda) . \tag{7.3}\]

*Part 1.* We show \(\|\mathcal Q_\lambda(\varpi+w)\|_{X_{N/2-1}}\le C\gamma\lambda\). For \(\lambda\ge\frac12\) this is clear from (6.4) and (3.10), because the operators \(\mathcal Q_\lambda\), \(\frac12\le\lambda\le1\), are uniformly bounded in \(X_N\). Let \(\lambda\le\frac12\) and \(a+b\le\frac N2-1\). As \(|\nabla^ce^{-i\lambda|y|^2/4}|\le C(\lambda|y|+\sqrt\lambda)^c\),

\[ \||x|^a\nabla^b\mathcal Q_\lambda h\|_{L^2}\le C\lambda^{a-b}\sum_{b'\le b}\Big(\lambda^{\frac{b-b'}2}\||y|^a\nabla^{b'}h\|_{L^2}+\lambda^{b-b'}\||y|^{a+b-b'}\nabla^{b'}h\|_{L^2}\Big). \tag{7.4}\]

(i) \(h=\varpi1_{\{|y|\le\sqrt\tau\}}\) (that is, the norms on the right side of (7.4) are taken over \(|y|\le\sqrt\tau\)). As \(|y|\le\lambda^{-1/2}\) and \(\|\varpi\|_{H^N}\le C\gamma\lambda^{N/2}\), both terms in (7.4) are \(\le C\gamma\lambda^{\frac{a-b-b'+N}2}\le C\gamma\lambda^{\frac N2-b}\le C\gamma\lambda\).

(ii) \(h=\varpi1_{\{|y|\ge\sqrt\tau\}}\). By (3.11) \(\||y|^p\nabla^{b'}\varpi\|_{L^2(|y|\ge\sqrt\tau)}\le C\gamma\lambda^{\frac{N-b'-p}2+b'}\) for \(p\le N-b'\). With \(p=a\) and with \(p=a+b-b'\) both terms in (7.4) are \(\le C\gamma\lambda^{\frac{N+a-b}2}\le C\gamma\lambda\).

(iii) \(h=P_cw\). For \(\mu=T^{1/2}\) the function \(h_\mu:=h(\mu\,\cdot)\) satisfies \(\|\nabla^Nh_\mu\|_{L^2}=\mu^{N-1}\|\nabla^Nh\|_{L^2}\), \(\||y|^Nh_\mu\|_{L^2}=\mu^{-N-1}\||y|^Nh\|_{L^2}\), \(\|h_\mu\|_{L^2}=\mu^{-1}\|h\|_{L^2}\); so (6.4) gives \(\|h_\mu\|_{X_N}\le C\gamma T^{-\frac N2-1}\), and (3.1) for \(h_\mu\) gives \(\||y|^p\nabla^{b'}h\|_{L^2}\le C\gamma T^{\frac{p-b'-N-1}2}\) for \(p+b'\le N\). So both terms in (7.4) are \(\le C\gamma\lambda^{\frac{N+1+a-b}2}\le C\gamma\lambda\).

(iv) \(h=P_0w\): \(\||y|^p\nabla^{b'}h\|_{L^2}\le C\gamma\lambda^\kappa\), and (7.4) is \(\le C\gamma\lambda^{a-b+\kappa}\le C\gamma\lambda^{3/2}\).

This proves (0.8). By Lemma 5.2 \(\|z(t)\|_{X_N}\le C\gamma\) and \(z(t)\to z^*\) in \(X_N\); so \(\|u(t)-S(t)\|_{X_{N/2-1}}\le C\gamma\le C\|u_0-S(-1)\|_{X_N}\) and \(u(t)-S(t)\to z^*\) in \(X_{N/2-1}\).

*Part 2.* \(|\nabla S(t,x)|=\lambda^{-2}\big|\nabla Q(y)-\frac{i\lambda}2yQ(y)\big|\), \(y=x/\lambda\), and \(Q\) is real; so \(\lambda^2\|\nabla S(t)\|_{L^2}^2=\|\nabla Q\|_{L^2}^2+\frac{\lambda^2}4\|yQ\|_{L^2}^2\), and \(\big|\lambda\|\nabla S(t)\|_{L^2}-\|\nabla Q\|_{L^2}\big|\le C\lambda^2\). By part 1 \(\lambda\|\nabla(u-S)(t)\|_{L^2}\le C\lambda\).

*Part 3.* Let \(\varphi\) be a bounded continuous function. By part 1 \(u=S+z^*+o(1)\) in \(L^2\), and \(\|S(t)\|_{L^2}=\|Q\|_{L^2}\); so \(|u|^2-|S+z^*|^2\to0\) in \(L^1\). We have \(\int|S(t)|^2\varphi\,dx=\int Q(y)^2\varphi(\lambda y)dy\to\|Q\|_{L^2}^2\varphi(0)\), and \(\int S\overline{z^*}\varphi\,dx\to0\), because \(\int|S\overline{z^*}|\le\|Q\|_{L^2}\|z^*\|_{L^2(|x|<\sqrt\lambda)}+\|Q\|_{L^2(|y|>\lambda^{-1/2})}\|z^*\|_{L^2}\).

*Part 4.* \(f\mapsto z^*=\mathfrak T\Omega f\) is the composition of the isomorphisms \(\Omega:Y_0\to\mathbb F_N\) (Proposition 4.3) and \(\mathfrak T:\mathbb F_N\to\mathcal P_N\) (Section 5.2). \(\square\)

---

## 8. What is new, what is not, and what is not proved

Statements about novelty describe our knowledge of the literature at the end of December 2026. They are not part of the theorems.

### 8.1 What is not proved

* **Codimension one.** It is conjectured that there is a manifold of codimension one of initial data whose solutions blow up like \(S\) ([KS, Conjecture 1.2] for \(d=1\), where it is attributed to G. Perelman; compare [MRS, p. 3]). Whether the initial data of the Bourgain–Wang solutions form such a manifold is an open problem in [MMRS, Section 2.7]. Neither is proved here. The number \(N(N-1)+8\) is exact for \(\mathcal M\), but it depends on \(N\), and \(\mathcal M\) is not the set of all data near \(S(-1)\) that lead to blow-up like \(S\): for small real \(\theta\ne0\) the datum \(e^{i\theta}S(-1)\) is close to \(S(-1)\) and gives the solution \(e^{i\theta}S\), but it is not in \(\mathcal M\), because \(e^{i\theta}S(t)-S(t)\) has a constant norm in \(L^2\) and tends weakly to \(0\), so it does not converge in \(L^2\). We fix all symmetry parameters and we require that the regular part \(z^*\) is flat at the blow-up point.
* **Phase rotations** can be added: *if \(\theta_0>0\) and \(r>0\) are small enough, then \(\bigcup_{|\theta|<\theta_0}e^{i\theta}\mathcal M\) is a real-analytic submanifold of \(X_N\) of codimension \(N(N-1)+7\).* Proof: the map \(\Theta(\theta,f):=e^{i\theta}(Q+f+\Psi(f))-Q\) on \((-\theta_0,\theta_0)\times B_r\) is real-analytic, \(\Theta(0,0)=0\), and its derivative at \((0,0)\) is \((a,f)\mapsto iaQ+f\). This is an isomorphism of \(\mathbb R\times Y_0\) onto \(Y_1:=\mathbb R\,iQ\oplus Y_0\); the sum is direct, since \(P_0(iQ)=iQ\ne0\) and \(P_0=0\) on \(Y_0\). Let \(\pi_1\) be the projection onto \(Y_1\) along a complement \(Z_1\). By the inverse function theorem \(\pi_1\Theta\) is, for small \(\theta_0,r\), a real-analytic diffeomorphism onto an open neighbourhood of \(0\) in \(Y_1\), and the set of all \(Q+\Theta(\theta,f)\) is the graph over it of the real-analytic map \((1-\pi_1)\Theta\circ(\pi_1\Theta)^{-1}\) with values in \(Z_1\). Finally \(\mathcal C\) commutes with \(e^{i\theta}\). The solution with the datum \(e^{i\theta}u_0\), \(u_0\in\mathcal M\), is \(e^{i\theta}u\), so Theorem B holds for it with \(e^{i\theta}S\), \(e^{i\theta}z\), \(e^{i\theta}z^*\).
* **Uniqueness** is proved in the class of Theorem A, part 4, and not in a larger class such as "\(u-S\to z^*\) in \(L^2\)". The correction \(G(f)\) is unique under the condition that the datum lies in \(\mathcal M_0\).
* **Non-flat regular parts**, the optimal space, and the smallest possible \(N\) are not treated. \(N\) is even because \(H^m\)-estimates for the linearised flow are reduced to powers of \(A\) (Lemma 2.3), and because the parity argument in Lemma 3.1 needs that \(N-1\) is odd. \(N\ge8\) is used in the proof of Lemma 6.1 (\(3-N\le-\kappa\) and \(\kappa>3\)).
* **Dimension \(d\ge3\)** is not treated. There the nonlinearity \(|u|^{4/d}u\) is not a polynomial in \(u,\bar u\).

### 8.2 Relation to the literature

**The solutions of Bourgain and Wang.** [BW] treats \(d=1,2\). (For \(d=1\), theorems that correspond to Theorems A and B are proved in the separate note [S1]; it is not used here.) Theorem 1′ (p. 200) says: given \(A\) there is \(A_1\) such that for every \(\phi\in\mathcal P_{A_1}\) the equation \(iu_t+\Delta u+|u|^{4/d}u=0\) has a solution \(u=\tilde R+z_\phi+w\) on a time interval \([-\delta,0)\), where \(\tilde R\) is the pseudo-conformal blow-up solution, \(z_\phi\) is the regular solution with \(z_\phi(0)=\phi\), and \(\|w(t)\|_{X_A}\le|t|^A\) for \(|t|\to0\). The remark on p. 209, (3.47), adds Lipschitz dependence on the final datum: \(\|w_\phi(t)-w_\psi(t)\|_{X_A}\le C|t|^A\|\phi-\psi\|_{X_{A_1}}\). Here \(A_1\) is "sufficiently large depending on \(A\)" (p. 209).

So the following is **not new** here: the existence of a blow-up solution of the type of \(S\) with prescribed flat regular part \(z^*\), its Lipschitz dependence on \(z^*\), and its uniqueness in suitable classes ([MRS, Theorem 1.1], [RSZ, Theorem 1.4]; [RSZ] assumes that \(z^*\) is small, names the order of flatness (for \(d=2\) all derivatives up to order \(6\) for existence and up to order \(20\) for uniqueness), and allows several blow-up points); for prescribed \(z^*\) as in [RSZ] also the weak convergence of \(|u|^2dx\) in Theorem B, part 3 ([RSZ, Remark 1.5]) and, in the variables \((\tau,y)\), the existence of solutions that behave like a soliton plus a dispersive wave with a prescribed profile ([RSZ, Theorem 1.6]); the pseudo-conformal change of variables; the principle to solve from \(\tau=\infty\), and to use that the flatness of \(z^*\) at the blow-up point gives local decay in \(\tau\); the fact that the linearised flow grows only polynomially (M. Weinstein, for \(d=2\) with a theorem of M. K. Kwong [Kw]; see [BW, pp. 200–201 and Section 2]).

These are statements on the *final* datum \(z^*\). In this sense one sometimes speaks of finite-codimensional stability: J. Krieger, E. Lenzmann and P. Raphaël [KLR, p. 4] speak of "the analysis of Bourgain and Wang [BW97] who proved some finite codimensional stability of the \(S(t)\) dynamics for the local (NLS) in space dimension \(d=1,2\)", and K. Nakanishi and W. Schlag [NS, p. 6] write that Bourgain and Wang "studied the conditional stability of the pseudo-conformal blowup on a submanifold of large codimension". These are informal descriptions. (The theorem of [KLR] with the title "Finite codimensional stability of the \(S(t)\) dynamics", Theorem 2, for a Hartree equation in \(\mathbb R^4\) and radial functions, is again a statement on the final datum.) No manifold of initial data is stated or proved in [BW]; the authors expect a result on data in the last paragraph of their introduction (p. 201, quoted in Section 0.5). Theorem 1′ and (3.47) give a Lipschitz map from a ball of \(\mathcal P_{A_1}\) into the space \(X_A\) of data at time \(-\delta\). Because of the loss \(A_1>A\) one cannot conclude from this that the image is a submanifold, or a graph over a subspace of finite codimension, in one fixed space of initial data.

**New here (for \(d=2\)):** there is no loss between the regular part and the initial data. Both are taken in the same space \(X_N\) (the convergence \(u(t)-S(t)\to z^*\) for \(t\to0^-\) is proved in the weaker norm of \(X_{N/2-1}\), see (0.8)); the map \(z^*\mapsto u(-1)\) is a real-analytic parametrisation, by a neighbourhood of \(0\) in \(\mathcal P_N\), of a real-analytic submanifold \(\mathcal M\) of \(X_N\); and the codimension of \(\mathcal M\) is computed. Equivalently: for data \(S(-1)+\mathcal Cf\), \(f\) small in the explicit closed subspace \(Y_0\) of finite codimension, there is one and only one correction in a fixed finite-dimensional space such that the corrected datum is in \(\mathcal M\), and the correction is analytic in \(f\) and of second order. No symmetry of the data is assumed. We have not found such a statement for \(d=2\) in the literature.

**Data without flatness.** For \(d=1\), J. Krieger and W. Schlag [KS, Theorem 1.3] construct for every small radiation datum in a suitable subspace six real numbers and a symmetry transformation with five real parameters, all depending on the datum, such that the datum corrected with them leads to blow-up with the rate \(1/(T-t)\). They call this "a version of a conjecture of Perelman, establishing the existence of a codimension one stable blow-up manifold in the measurable category" (abstract of the printed version). No flatness is needed, but the numbers are found with the Schauder–Tikhonov theorem; their uniqueness is not claimed, and the authors say that they cannot establish a Lipschitz continuous dependence on the datum (p. 5 of the printed version; p. 4 of arXiv version 1). We have not found an analogue of this theorem for \(d=2\). Y. Martel and I. Naumkin [MN, Theorem 1] construct for \(d=1\) solutions with \(|t|\,\|\partial_xu(t)\|_{L^2}\to\|Q'\|_{L^2}\) and \(u(t)-S(t)\to r_*\) in \(L^2\), where \(r_*(x)=|x|+i\kappa_*x^2\) near the blow-up point with a real constant \(\kappa_*\). So the regular part need not be flat at the blow-up point. This is an existence theorem for single profiles.

**Instability, and the conjecture on codimension one.** F. Merle, P. Raphaël and J. Szeftel [MRS, Theorem 1.2] prove for \(d=2\) and small radial \(z^*\in X_A\) satisfying the flatness condition that the Bourgain–Wang solution lies on a continuous curve of data in \(\Sigma\) such that the solutions on one side are global and scatter, and those on the other side blow up in the log–log regime. (They call the extension to non-radial \(z^*\) "straightforward", p. 6, without giving a proof.) So a restriction of the data, as in Theorem B, is necessary. In the norm of \(X_N\) this can be seen directly: for \(\epsilon\to0^+\) the data \((1-\epsilon)S(-1)\) tend to \(S(-1)\) in \(X_N\), but their \(L^2\)-norm is smaller than \(\|Q\|_{L^2}\), so that by the sharp Gagliardo–Nirenberg inequality (Section 9) and the conservation of mass and energy their solutions stay bounded in \(H^1\) and exist for all times. The authors of [MRS] mention the conjecture that solutions with the pseudo-conformal blow-up speed "live on a codimension one manifold" (p. 3). Whether the set of initial data corresponding to the solutions of Bourgain and Wang is a manifold of codimension one is problem (1) in the list of open problems of [MMRS, Section 2.7]. For two other \(L^2\)-critical equations manifolds of codimension one are known: [MMNR, Theorem 1.5] (critical gKdV equation: the data near \(Q\) whose solutions behave like a soliton plus a linear wave as \(t\to\infty\)) and [KK, Theorem 1.3] (self-dual Chern–Simons–Schrödinger equation in the plane, equivariance index \(m\ge3\), pseudo-conformal blow-up).

**Spectral facts.** Lemma 1.3 and Lemma 1.5 are well known (M. Weinstein; for \(d=2\) the kernel of \(L_+\) was determined with a theorem of M. K. Kwong [Kw], see [CGNT, p. 11]; [CGNT, Lemma 2.1] gives a direct proof without it; for the generalised kernel see [CGNT, Section 2.1]). The content of Lemma 1.4 is essentially known:

* Z. Li [Li, Theorem 1.1] states for the mass-critical equation in dimensions \(1\le d\le10\) that zero is the only eigenvalue outside the essential spectrum, that there are no embedded eigenvalues, and that the edges \(\pm1\) are not resonances. His proof uses the Spectral Property, too, together with what he calls a linear Liouville argument. The corrections by multiples of \(Q_1\) and \(Q\) in Step 4 of the proof of Lemma 1.4, the eight conditions which they produce, and the use of the virial identity for \(\Lambda\) are also in his proof ([Li, (3.7)–(3.9) and (3.12)–(3.17), pp. 11–12]). For \(d=2\) his Definition 3.1 requires of a resonance function \(f\) that \(\langle x\rangle^{-\frac12-\epsilon}f\in L^2\) for all \(\epsilon>0\). A solution that tends to a non-zero constant at infinity does not satisfy this condition. Such solutions are excluded in case (ii) of Lemma 1.4, and this is needed in Proposition 2.2.
* That the positivity of the virial form excludes embedded eigenvalues is an observation of G. Perelman, see [MS, Theorem 1, p. 4].
* T. Kim [TK, Theorem 1.1] gives an analytic proof that there are no eigenvalues \(\pm i(1+k^2)\), \(k>0\), of \(A\), for all energy-subcritical powers in all dimensions.

The proof of Lemma 1.4 given here is a direct one; it treats all \(\nu\) and the edge at the same time. Its Step 1 (\(\nu\) is real) is the argument of the lemma in [CGNT, p. 13].

**Linear theory.** The expansion of the resolvent at the edge of the continuous spectrum in dimension two, with its logarithm, is known: W. Schlag [Sch, Section 3] (following A. Jensen and G. Nenciu) for \(-\Delta+V\), and M. B. Erdoğan and W. R. Green [EG, Section 4] for the matrix operators that arise by linearisation at a ground state. [EG, Theorem 1.1] proves dispersive estimates \(L^1\to L^\infty\) for these operators under assumptions A1)–A5), which include the absence of embedded eigenvalues and the regularity of the edges; for the cubic equation these two assumptions are consequences of Lemma 1.4. The same theorem gives, with logarithmic weights, the faster decay \(|t|^{-1}(\log|t|)^{-2}\) ([EG, (7)]); for \(-\Delta+V\) and in weighted \(L^2\)-spaces this effect of a regular edge was found by M. Murata (see [EG, p. 2]; his paper was not consulted). Lemma 3.2 rests on the same mechanism, for flat data. We do not use these estimates. S. Cuccagna and M. Tarulli [CT, Proposition 1.2, Lemmas 3.2 and 3.3] prove for the linearisation at a ground state in dimension two that the wave operators exist and are bounded in \(L^p\), \(1<p<\infty\), and they prove local smoothing estimates with the weights \(\langle x\rangle^{-s}\), \(s>1\). Their hypotheses exclude the cubic equation: (H4) requires that the mass of the ground state increases strictly with the frequency, and (H7) requires a simple positive eigenvalue. The proofs in Section 2 are given in full, because we need exponential weights, bounds for all derivatives in \(k\) with the correct powers of \(k\), and the real-linear structure. We have not found the results of Sections 3 and 4 in the literature (the behaviour of the wave operator on flat functions in the space \(X_N\), and the exact codimension of the image).

### 8.3 The Spectral Property for \(d=2\)

Apart from the textbook facts in Section 9, Theorem 1.1 is the only result which is used in this note and not proved in it. It is a theorem from the literature [FMR]; a complete proof in which all computations have rigorous error bounds is given in the separate document [SP]. What we know about it is this.

* G. Fibich, F. Merle and P. Raphaël formulate the property for all dimensions ([FMR, p. 3], "Spectral Property") and prove it for \(d=2,3,4\) ([FMR, Theorem 2]); for \(d=1\) it was proved by F. Merle and P. Raphaël (Ann. of Math. 161 (2005), 157–222; see [FMR, p. 3]). The paper [FMR] is refereed. The proof reduces the property to the numbers of zeros of finitely many solutions of ordinary differential equations, which give the numbers of negative directions of the quadratic forms ([FMR, Propositions 1 and 3]), and to the signs of finitely many scalar products ([FMR, Lemmas 2 and 4]). Both are determined from numerical solutions. The authors call the proof "computer assisted" and write that they "reduce the check of this type of coercivity property to accessible and robust numerical results" (abstract). The accuracy is tested with symmetry relations between the computed numbers ([FMR, Section 2.3]); there are no rigorous enclosures of the errors.
* K. Yang, S. Roudenko and Y. Zhao [YRZ] computed some of these numbers again. They mention an unpublished erratum to [FMR] (their reference [12], "personal communication", which was not available to us) and write that the authors of [FMR] "were able to check it in dimensions \(d=2,3,4\) (up to some corrections in [12])" (p. 18). One of the corrections seems to be this: by [YRZ, Remark 3.7], with reference to [FMR] and to the erratum, the index of \(\mathsf L_1\) on radial functions is \(1\) for \(d=2\) and \(2\) for \(d=3\), whereas [FMR, Proposition 1] has \(1\) in both cases. So for \(d=2\) this index is not changed. For \(d=2\) they print the scalar products that belong to radial functions: \(K_{11}=-0.65343\), \(J_{11}=1.0058\), \(J_{22}=12.7804\), \(J_{12}=-4.4705\); those of [FMR] are \(-0.65\), \(0.9969\), \(12.4211\), \(-4.4095\) ([YRZ, Table 27]). All signs are the same. They write: "We do see some differences between our results and the results in [11], even when using the same boundary condition (however, this does not influence the outcome for the Spectral Property 1)" (pp. 36–37; their reference [11] is [FMR]). For \(d\ge3\) they criticise the boundary condition \(u'(L)=0\) at a large radius \(L\), which is used in [FMR]; for \(d=2\) they use it, too, because there \(u\) tends to a constant that need not be zero (pp. 19 and 37). For \(d=5,6\) the two papers contradict each other: by [FMR, Remark 1] the property is false, by [YRZ, Theorem 1.1] it is true. The theorems of [YRZ] concern the same property for \(5\le d\le10\), and a modified property with other orthogonality conditions for \(2\le d\le10\) (and in both cases radial functions for \(d=11,12\)) ([YRZ, Theorems 1.1 and 1.2]).
* Two deposits of December 2026 ([Ano] and [Per]; not refereed, not checked by us) announce proofs for \(2\le d\le10\) with ball or interval arithmetic. We do not claim that rigorous enclosures for \(d=2\) are new.
* The separate document [SP] contains a complete proof of Theorem 1.1 with \(\delta_*=\frac1{20}\) ([SP, Corollary 2]; the operators, the eight conditions, the weight and the class of functions are the same). It quotes textbook facts only. All its computations have rigorous error bounds: one program uses ball arithmetic, a second one, with a different argument, exact integer arithmetic, and a third one proves the uniqueness of \(Q\). It also shows that fewer conditions are enough, namely \((\varepsilon_1,Q)=(\varepsilon_1,y_jQ)=0\), \(j=1,2\), and \((\varepsilon_2,Q_1+\frac7{20}Q_2)=0\). It was written by another AI agent, and Section 8.4 says who has checked it. A reader who accepts [FMR] needs only the present note; for a reader who wants rigorous enclosures [SP] takes the place of [FMR].

Theorem 1.1 is used at exactly one place, the proof of Corollary 1.2. Corollary 1.2 is used in the proofs of Lemma 1.3(c) and Lemma 1.4, and nowhere else. Everything after Section 1.3 uses only the *statements* of Lemmas 1.3 and 1.4, with one exception: the proof of Proposition 2.2(a) repeats Step 2 of the proof of Lemma 1.4 (behaviour at infinity), and this step does not use Theorem 1.1. Lemma 1.3(c) is known without computer assistance ([CGNT, Lemma 2.1]). So a proof of Lemma 1.4 that does not use the Spectral Property would make this note independent of Theorem 1.1. (The proof in [Li] uses it. For real \(\nu\) with \(|\nu|>1\) a proof without it is given in the preprint [TK, Theorem 1.1], and for non-real \(\nu\) Step 1 of the proof of Lemma 1.4 does not use it; so only the real \(\nu\) with \(0<|\nu|\le1\) remain.)

### 8.4 For the auditor

**Five places that deserve the most careful check**, in the order of the text.

1. **Corollary 1.2, Lemma 1.3(c) and Lemma 1.4** (the kernel of \(L_+\); no eigenvalue except zero, no embedded eigenvalue, no resonance at the edge). Sections 1.4 and 1.5 rest on Lemma 1.3, the linear theory from Section 2.2 on, and with it Sections 6 and 7, rests on Lemma 1.4 as well, and the quoted Theorem 1.1 is used only here. Points to check: the passage from \(H^1\) to bounded functions that need not be in \(L^2\) (logarithmic cut-off, Corollary 1.2); the decay (1.10) for \(\nu>1\), which follows from \(\hat f_1=0\) on the circle \(|\xi|=k\); the boundary terms in Step 3, above all for \(\nu=1\), where \(p\) is only bounded; and in Step 4, that all eight conditions (1.6) hold after the two corrections and that the value of the form is exactly \(0\).
2. **Proposition 2.2, Lemma 2.3 and Lemma 2.5** (the resolvent up to the edge, and the stationary formulas). Points to check: in Lemma 2.5 that \(M_-\) belongs to (2.13) and \(M_+\) to (2.15), with the factor \((2\pi)^{-2}\) and all complex conjugates, because Sections 3 and 4 start from these formulas; the logarithm and the rank-one term in (2.3), (2.4), (2.6); the role of \(c_*\) and the proof of \(t_0\ne0\); that the bounds \(\|\partial_k^jM_\pm(k)\|\le C_jk^{-j}\) hold down to \(k=0\) without logarithmic losses; the uniform bound for \(M(z)\) for complex \(z\) near \(1\); and that \(U(\tau)\), \(P_c\), \(\mathcal W\), \(\Omega\) are only real-linear, so that every formula has to be read for the pair \((f,\bar f)\).
3. **Lemmas 3.1 and 3.2, and Proposition 3.3** (the rate \(\kappa=\frac{N+1}2\), the weight \(|y|^N\) and the bound (3.11) for the incoming wave). Points to check: in Lemma 3.1(a) the order \(b=N-1\), where Hardy's inequality is critical in dimension two and is replaced by the parity of \(N-1\) and Wirtinger's inequality; in the proof of Lemma 3.2 the extension by zero up to the end point \(M=\frac N2+m\) in (3.9) (the rate \(T^{-\kappa}\) is used without loss in steps (2) and (7) of the proof of Lemma 6.2); the claim (3.14), with the identity \(|y|^2J[H]=J[4it\partial_t(tH)]\) and no boundary term at \(t=0\); in Step 2 the balance between the factor \(t^N\) and the decay of \(\partial_s^{N/2}G_2\); Steps 3 and 4, where (3.11) is obtained from two bounds by scaling.
4. **Proposition 4.3** (the exact codimension). Points to check: that \(\hat g\) is in \(H^N\) across \(\xi=0\) in spite of the factors \(\lambda_k\) (Step 2, with the circle means and (G1)–(G3)), and that the real functionals in (4.5) are linearly independent (Step 4, where Lemma 1.4(i) for \(\nu=1\) is used once more).
5. **Lemma 5.4, Lemma 6.1 and step (5) in the proof of Lemma 6.2** (the borderline exponents). Points to check: the rate \(T^{-N-1}\) in Lemma 5.4; that (6.8) closes with the exponent \(-\frac32\), so that the weighted norm decays like \(T^{-1/2}\) and no better; and the cubic terms \(\varpi\zeta^2,\varpi^2\zeta,\varpi^3\) in \(H^N\), where the derivatives of order \(N-1\) and \(N\) of \(\zeta\) are only in \(L^2\).

**What has been checked, and by whom.** The author of this text and all readers mentioned below are AI agents (language models), possibly instances of the same model; so their errors need not be independent. No human mathematician has refereed the text so far.

Three readers who had taken no part in writing it derived an earlier version again, line by line: the first one Sections 0–2 and 9 and what the later sections use from them; the second one Sections 3 and 4 and the remark on radial data; the third one Sections 0, 5, 6, 7 and 8.1, and also the proofs of Lemmas 1.3–1.6, Proposition 2.2, Lemmas 2.3–2.5 and all proofs in Sections 3 and 4. They found no gap in the proofs. At two places an argument was used outside its hypotheses: the estimate (2.8) in Section 3.3 (with the weight \(|y|^N\), and for functions that are square integrable, but not integrable, in time), and the integration by parts behind (6.8) for functions that are only in \(X_N\); the present version of Lemma 2.3 and the weights \(\mathsf w_\epsilon\) in the proof of Lemma 6.1 repair this. One printed statement was wrong as it stood (Theorem A, part 4, where two small constants depended on each other in a circular way), and so was one formula inside a proof (in Lemma 2.4, where a factor \(i\) had been taken out of an operator that is only real-linear); both are corrected here, together with their other remarks, which concern missing explanations and misprints. The readers also made numerical tests (of (2.3), (2.15), (4.3), of the exponents in (3.10) and (3.11) for a model source, of the estimate of Lemma 5.4 in one example, and of the number \(64\) of independent conditions for \(N=8\)). Theorems A and B themselves were tested by the second reader for \(N=8\) in four examples, three with a radial \(z^*\) and one without symmetry (the latter only for Theorem A). The datum \(Q+f+\Psi(f)\) was computed as in the proof, by solving backwards from a large time. The \(8\) conditions \(P_0f=0\) were satisfied up to about \(10^{-7}\) times the amplitude of \(z^*\), and \(P_0\Psi(f)\) was quadratic in this amplitude. In the radial examples \(\|Q+f+\Psi(f)\|_{L^2}^2-\|Q\|_{L^2}^2\) and the energy of \(Q+f+\Psi(f)\) agreed, up to a relative error of \(10^{-6}\), with \(\|\Omega f\|_{L^2}^2\) and \(\frac12\|\nabla\Omega f\|_{L^2}^2\), as they must by Theorem A and the conservation laws, and \(T^\kappa\|\varrho\eta\|_{H^{N-2}}\), \(T^{N/2}\|\varpi\|_{H^N}\), \(T^\kappa|P_0w|\) and \(T^{N+\frac12}\|P_cw\|_{H^2}\) stayed bounded, as far as rounding errors allowed to see it. Then (0.1) was solved in the variables \((t,x)\) from \(t=-1\) to \(t=-\frac1{10}\): the left side of (0.8), divided by \(|t|\), stayed bounded, and at \(t=-\frac1{10}\) it was more than \(1000\) times larger if \(\Psi(f)\) was omitted. These tests are no part of any proof.

The changed passages were then derived again crosswise, each by one of the three who had not reported the point in question (with one exception: the use of (2.8) in Section 3.3 had been reported by all three, and the new form of Lemma 2.3 was derived again by two of them), and the first reader compared Sections 8.1–8.3 with the sources. A fourth reader compared all quotations, all statements about the literature and the list of references with the sources. This second round found no gap; its remarks concern credit, wording, the completeness of the list in Section 9 and one hypothesis (the weight \(\varrho_1\) in Lemma 2.3 has to be bounded, as it is in the only application). The changes made after the second round were read once more, each by one of the three who had not proposed it. This gave only corrections of wording, in the opening and in Sections 0.5, 8 and 9.

**Two external audits.** When version 1 of this note was finished, two further AI agents audited it. They had taken no part in writing it and had not read the reports of the readers. The first one audited Sections 0–4 and compared every use of their results in Sections 5–8 with what is proved there. The second one audited Sections 0 and 5–8 and also derived all proofs in Sections 1–4 again. Both worked from the text alone. For the steps which they considered most critical they gave second derivations by another route: the first one for \(\hat g\in H^N\) across \(\xi=0\) and for the independence of the functionals in Proposition 4.3, for Step 3 of the proof of Lemma 1.4 and for the assignment of \(M_\pm\) in Lemma 2.5; the second one for the weighted bound in Lemma 6.1 and for the rate in Lemma 5.4. They found no error and no gap. The second one also made numerical tests for \(N=8\) and one radial profile \(z^*\) in three sizes: of the rates in (0.8), (3.7), (3.10), (3.11), in Lemma 5.4 and in (6.4) (for the norm with the weight \(|y|^N\) in (6.4) the test is not conclusive); of four identities for the mass, the energy, the virial and the second moment of a datum on \(\mathcal M\), which follow from Theorem B and the conservation laws (they were satisfied up to relative errors below \(10^{-7}\)); and of the solution of (1.3) that starts from the computed datum. (Without symmetry there is no numerical test except the one example of the second reader for Theorem A, see above.) These tests are no part of any proof. The remarks of both auditors concern credit (Section 8.2) and wording, and they are taken into account in the present version. So every proof in Sections 1–7 has been derived again by at least three AI agents besides the author.

**What only the author has checked, and what has been checked less.**

* *In this note.* No proof in Sections 1–7 has been checked by the author alone. The last corrections of wording, those before version 1 was finished and those after the audits, were proposed by the readers and by the auditors and change no argument in a proof (three short explanations were added in Sections 5.2, 6.3 and 6.4); in their final form only the author has read them.
* *How many readers.* The proofs of Lemmas 1.3–1.6, Proposition 2.2, Lemmas 2.3–2.5 and all proofs in Sections 3–7 have been derived again by two readers besides the author. For Sections 5–7 the second one was the reader of Sections 3 and 4; this reader derived the present version line by line, knowing the remarks of the other reader on these sections, and had only remarks on wording. The other proofs in Sections 1 and 2 have been derived again by one reader. A mistake that the author and the readers overlooked is possible everywhere, and it is most likely at the five places above.
* *The separate document [SP] on Theorem 1.1* was written by another AI agent. Four AI agents have checked it since: the author of this note, one reader for its text, one reader for its programs, and an external auditor. The auditor derived every statement again, read the three programs line by line, ran them with other parameters and with an arithmetic of its own in place of the library python-flint, and certified the five problems on which the proof rests, and the uniqueness of \(Q\), with programs of its own. None of the four found an error in the proof. A few hypotheses, which the programs had checked, and a few explanations were missing; they were added, and one rounded number was corrected. (The first of the three readers above computed the numbers of zeros and the scalar products that enter for \(d=2\) again, in ordinary floating-point arithmetic. The numbers of zeros are those of [FMR], the scalar products for radial functions agree with [YRZ, Table 27] up to one unit in the last printed digit, and all signs are those of [FMR]. The same reader found about \(0.28\) for the smallest quotient of the two sides of the inequality in Theorem 1.1 under the conditions (1.6), for angular momenta \(0\) to \(4\). This is no proof.)
* *What is not in the literature.* The sentences "we have not found …" in Section 8.2 rest on searches of the author and of the fourth reader in arXiv, zbMATH Open, Crossref, Zenodo and lists of citing papers. MathSciNet was not used, and for the results of Sections 3 and 4 the search of the fourth reader was short.
* *What is quoted.* The numerical computations in [FMR] (apart from the floating-point computation just mentioned) and the proofs in the other papers cited in Section 8 were not checked. The textbook facts in Section 9 were checked as statements only.

---

## 9. Textbook facts and references

The following standard facts are used without proof.

* *The ground state.* Equation (0.2) has exactly one positive radial solution \(Q\); it is smooth and \(|\partial^\alpha Q(y)|\le C_\alpha e^{-|y|}\). It is an extremal of the sharp Gagliardo–Nirenberg inequality \(\int|u|^4\le2\|Q\|_{L^2}^{-2}\|\nabla u\|_{L^2}^2\|u\|_{L^2}^2\) on \(\mathbb R^2\) (M. Weinstein [W1]; uniqueness: M. K. Kwong [Kw]).
* *Bessel functions:* the formulas for \(J_0,Y_0,H_0^{(1)},K_0\) stated in Section 2.1, those for \(H_0^{(1)}(z)\) also for complex \(z\ne0\) with \(0\le\arg z\le\frac\pi2\); the bounds \(K_0(z)\le Ce^{-z}(1+|\log z|)\) and \(|K_0^{(j)}(z)|\le C_je^{-z}(1+z^{-j})\) for \(z>0\), \(j\ge1\); the fundamental solution \(-\frac1{2\pi}\log|y|\) of \(-\Delta\) on \(\mathbb R^2\); and \(R_0^\pm(k)\) as limits of \((-\Delta-k^2\mp i\epsilon)^{-1}\) in \(\mathcal L(\mathbb E',\mathbb E)\), with \(\mathrm{Im}\int\bar f\,R_0^\pm(k)f\,dy=\pm\frac1{8\pi}\int_{S^1}|\hat f(k\omega)|^2d\omega\).
* *Schrödinger operators* \(-\Delta+1-W\) with a real, smooth function \(W\), exponentially decaying with its derivatives: they are self-adjoint with domain \(H^2\) and essential spectrum \([1,\infty)\), so their range is the orthogonal complement of their kernel; an eigenvalue with a positive eigenfunction is the lowest point of the spectrum, and it is simple; if \(u\in L^2\) and \((-\Delta+1-W)u=O(e^{-\epsilon|y|})\) with all derivatives, \(0<\epsilon<1\), then \(u=O(e^{-\epsilon|y|})\) with all derivatives.
* *Groups and projections:* a bounded perturbation of the generator of a strongly continuous group generates a strongly continuous group; the resolvent of the generator is the Laplace transform of the group; the integral kernel \((4\pi i\tau)^{-1}e^{i|y-y'|^2/(4\tau)}\) of \(e^{i\tau\Delta}\), and \(e^{i\tau\Delta}g\rightharpoonup0\) weakly in \(L^2\) as \(\tau\to\infty\); the Riesz projection of an isolated eigenvalue of finite multiplicity; interpolation of complex-linear operators between the spaces \(H^s(\mathbb R^2)\).
* *Functional analysis:* the contraction principle; bounded sequences in a Hilbert space have weakly convergent subsequences; the Fredholm alternative for \(1+K\), \(K\) compact; operators with square integrable kernels are compact; relatively compact perturbations do not change the essential spectrum, and outside it there are only isolated eigenvalues of finite multiplicity (in connected components of the complement that contain resolvent points); the projections belonging to a decomposition of a Banach space into a closed subspace and a finite-dimensional one are bounded.
* *Real-analytic maps* between real Banach spaces (definition in Section 0.2): continuous polynomials are real-analytic, compositions are real-analytic, and the inverse and the implicit function theorem hold in this class.
* *Function spaces:* Plancherel's theorem, also for functions with values in a Hilbert space; Rellich's compactness theorem and the weak lower semicontinuity of norms; Sobolev embeddings and Gagliardo–Nirenberg inequalities on \(\mathbb R^2\) and on discs; \(H^m(\mathbb R^2)\), \(m\ge2\), is an algebra; the product estimate \(\|uv\|_{H^m}\le C(\|u\|_{L^\infty}\|v\|_{H^m}+\|v\|_{L^\infty}\|u\|_{H^m})\); Hardy's inequality in one variable (stated in the proof of Lemma 3.1); Wirtinger's inequality on the circle; elliptic regularity, in the interior and on \(\mathbb R^2\), for powers of \(\Delta\), also with additional terms of lower order whose coefficients are bounded together with all their derivatives, and for the corresponding \(2\times2\) systems.
* Two solutions of (0.1) in \(C([0,\tau_0];H^2(\mathbb R^2))\) with the same initial value coincide (Gronwall's inequality in \(L^2\)).

**References.** Page numbers refer to the version that is named first, unless stated otherwise.

* [BW] J. Bourgain, W. Wang, *Construction of blowup solutions for the nonlinear Schrödinger equation with critical nonlinearity*, Ann. Scuola Norm. Sup. Pisa Cl. Sci. (4) 25 (1997), 197–215.
* [FMR] G. Fibich, F. Merle, P. Raphaël, *Proof of a Spectral Property related to the singularity formation for the \(L^2\) critical nonlinear Schrödinger equation*, Physica D 220 (2006), 1–13.
* [SP] *The spectral property of Fibich–Merle–Raphaël in dimension 2*, computer-assisted proof with three programs, 30 December 2026, corrected version. (A separate document, written by an AI agent; not refereed by a human mathematician, see Section 8.4.)
* [YRZ] K. Yang, S. Roudenko, Y. Zhao, *Blow-up dynamics and spectral property in the \(L^2\)-critical nonlinear Schrödinger equation in high dimensions*, arXiv:1712.07647v2; Nonlinearity 31 (2018), 4354–4392.
* [Ano] Anonymous, *The Merle–Raphaël spectral property for mass-critical NLS holds exactly in dimensions \(d\le10\)*, version 0.1.0-candidate, 23 December 2026, doi:10.5281/zenodo.25575538. (Not refereed; read only in part, not checked.)
* [Per] M. Perreault, *The radial Merle–Raphaël Spectral Property holds exactly up to dimension 12*, version 1.0.1, 25 December 2026, doi:10.5281/zenodo.25619397. (Not refereed; read only in part, not checked.)
* [W1] M. I. Weinstein, *Nonlinear Schrödinger equations and sharp interpolation estimates*, Comm. Math. Phys. 87 (1983), 567–576. (Not consulted; the inequality is standard, see also [FMR, p. 2].)
* [Kw] M. K. Kwong, *Uniqueness of positive solutions of \(\Delta u-u+u^p=0\) in \(\mathbb R^n\)*, Arch. Rational Mech. Anal. 105 (1989), 243–266. (Not consulted; the uniqueness theorem is standard, see also [FMR, p. 2]; for the kernel of \(L_+\) see [CGNT, p. 11].)
* [CGNT] S.-M. Chang, S. Gustafson, K. Nakanishi, T.-P. Tsai, *Spectra of linearized operators for NLS solitary waves*, arXiv:math/0611483v1; SIAM J. Math. Anal. 39 (2007/08), 1070–1111.
* [CT] S. Cuccagna, M. Tarulli, *On asymptotic stability in energy space of ground states of NLS in 2D*, arXiv:0801.1277v1; Ann. Inst. H. Poincaré Anal. Non Linéaire 26 (2009), 1361–1386.
* [EG] M. B. Erdoğan, W. R. Green, *Dispersive estimates for matrix Schrödinger operators in dimension two*, arXiv:1211.4036v1; Discrete Contin. Dyn. Syst. 33 (2013), 4473–4495.
* [KK] K. Kim, S. Kwon, *Construction of blow-up manifolds to the equivariant self-dual Chern–Simons–Schrödinger equation*, arXiv:2009.02943v2; Ann. PDE 9 (2023), no. 1, Paper No. 6.
* [KLR] J. Krieger, E. Lenzmann, P. Raphaël, *On stability of pseudo-conformal blowup for \(L^2\)-critical Hartree NLS*, arXiv:0808.2324v1; Ann. Henri Poincaré 10 (2009), 1159–1205.
* [KS] J. Krieger, W. Schlag, *Non-generic blow-up solutions for the critical focusing NLS in 1-D*, J. Eur. Math. Soc. 11 (2009), 1–125; arXiv:math/0508576v1.
* [Li] Z. Li, *Mode stability for self-similar blowup of slightly supercritical NLS: II. High-energy spectrum*, arXiv:2507.11259v1.
* [MMNR] Y. Martel, F. Merle, K. Nakanishi, P. Raphaël, *Codimension one threshold manifold for the critical gKdV equation*, arXiv:1502.04594v1; Comm. Math. Phys. 342 (2016), 1075–1106.
* [MMRS] Y. Martel, F. Merle, P. Raphaël, J. Szeftel, *Near soliton dynamics and singularity formation for \(L^2\) critical problems*, arXiv:1412.2375v1; Russian Math. Surveys 69 (2014), 261–290.
* [MN] Y. Martel, I. Naumkin, *Non-flat conformal blow-up profiles for the 1D critical nonlinear Schrödinger equation*, arXiv:2212.00064v1; Tunis. J. Math. 5 (2023), 505–572.
* [MRS] F. Merle, P. Raphaël, J. Szeftel, *The instability of Bourgain–Wang solutions for the \(L^2\) critical NLS*, arXiv:1010.5168v1; Amer. J. Math. 135 (2013), 967–1017.
* [MS] J. L. Marzuola, G. Simpson, *Spectral analysis for matrix Hamiltonian operators*, arXiv:1003.2474v2; Nonlinearity 24 (2011), 389–429.
* [NS] K. Nakanishi, W. Schlag, *Global dynamics above the ground state energy for the cubic NLS equation in 3D*, arXiv:1007.4025v2; Calc. Var. Partial Differential Equations 44 (2012), 1–45.
* [RSZ] M. Röckner, Y. Su, D. Zhang, *Multi-bubble Bourgain–Wang solutions to nonlinear Schrödinger equation*, arXiv:2110.04107v1; Trans. Amer. Math. Soc. 377 (2024), 517–588.
* [S1] *Stability of the pseudo-conformal blow-up solution on a finite-codimensional manifold of initial data (quintic NLS on the line)*, corrected version of 30 December 2026. (A separate note, written by an AI agent; not refereed by a human mathematician.)
* [Sch] W. Schlag, *Dispersive estimates for Schrödinger operators in dimension two*, arXiv:math/0405437v2; Comm. Math. Phys. 257 (2005), 87–117.
* [TK] T. Kim, *Absence of non-threshold embedded eigenvalues for nonlinear Schrödinger equations*, arXiv:2610.26111v1.

