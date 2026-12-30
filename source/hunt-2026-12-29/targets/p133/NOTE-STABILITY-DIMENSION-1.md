*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). Two other AI agents audited the preceding version in a hostile way and divided it: `AUDIT-A-STABILITY.md` (Sections 0, 1, 2, 7) and `AUDIT-B-STABILITY.md` (Sections 3 to 6). They found no mathematical error; this version contains the corrections. The paper `papers/p133-stability-pseudo-conformal-blow-up-line.pdf` presents the result with all proofs and some additions; it was audited again (`PAPER-AUDIT-STABILITY.md`). The addendum `NOTE-STABILITY-ADDENDUM.md` treats three points that are left open here, all of them for regular parts that are flat at the blow-up point: the set of all data with this blow-up behaviour, the symmetries of the equation, and regular parts that are not small. The text is unrefereed, and no human has checked it. After the audits only the credit to G. Perelman (2001) and to Buslaev and Perelman (1992) was corrected once more: the preceding version said that Perelman's paper had not been consulted. sha256 of this version: a474bfb002c29d01b77bf8c08ffe641140c157594153763e9111ead2df271188.*

# Stability of the pseudo-conformal blow-up solution on a finite-codimensional manifold of initial data (quintic NLS on the line)

**About this version (30 December 2026).** This is the corrected version of a note which was audited on the same day. The audited version has the sha256 `cfa8c37c4f387a38d283cd71f11d0cc7d460b941e13d746664067b3fdf07639f`. Two external audits (one of Sections 0, 1, 2 and 7, one of Sections 3 to 6) and two further independent readings found no mathematical error and no gap; no statement of a theorem, proposition or lemma had to be changed (Lemma 2.6 now says which functions are admitted). The present text is the audited text with the corrections which resulted from these reports, and with this paragraph. The corrections are: (1) *Credit and literature.* Known results on the spectral facts (S3), (S4) and on the strategy of their proof (end of Section 1.2, Section 6.4); the origin of the distorted Fourier transform (beginning of Section 2); more exact descriptions of the results of Bourgain–Wang, Krieger–Lenzmann–Raphaël, Krieger–Schlag and Merle–Raphaël–Szeftel (Sections 6.1 to 6.3); codimension one as a published open problem, and the known results for two other equations (Section 6.5); twelve new references, and journal data. (2) *Two places in proofs, without a change of the method.* In part 4(b) of the proof of Proposition 2.3 the regularity of \(\mathrm{Ran}P_0\) is now proved (one sentence); at the beginning of the proof of Lemma 2.8 the approximation argument no longer uses weak compactness. (3) *Wording.* In which sense the correction of the datum is unique (Section 0.5); the definition of \(\mathsf D\) (Section 1.2); the notation in Lemma 2.6; a second meaning of the letter \(\kappa\), the list of the symmetries which do not act differentiably, and the places where \(N\) even is used (Section 6.5); three small additions to the list of textbook facts (Section 7). (4) *One remark* was added at the end of the proof of Theorem B, part 1: the convergence holds for more pairs \((a,b)\). (5) *Credit, second correction.* The first corrected version, with the changes (1) to (4), has the sha256 `2416e1867278e493dbb5e7f27635ad13824ec863983876d39984c8efc4ac5d3c`. It said that the paper [P] of G. Perelman had not been consulted. The present version says that (S3) and (S4) were proved in that paper, and what the author knows about the proofs there (Sections 1.2 and 6.4). The beginning of Section 2 names two more places in the work of V. S. Buslaev and G. S. Perelman; the entries [BP] and [P] in the list of references were changed, and [BP2] and [P0] were added. Nothing else was changed.

**What is proved.** For the equation \(iu_t+u_{xx}+|u|^4u=0\) on \(\mathbb R\) we construct, in one fixed Banach space \(X_N\) of initial data (the space used by Bourgain and Wang in 1997), a real-analytic submanifold \(\mathcal M\) of finite codimension that contains \(S(-1)\), where \(S\) is the explicit pseudo-conformal blow-up solution. Every datum on \(\mathcal M\) gives a solution that blows up at time \(t=0\) at the point \(x=0\), with the profile and with the rate of \(S\): the difference \(u(t)-S(t)\) stays small up to the blow-up time and has a limit \(z^*\) at \(t=0\), and \(|u(t)|^2dx\rightharpoonup\|Q\|_{L^2}^2\delta_0+|z^*|^2dx\). The codimension of \(\mathcal M\) is computed exactly. The note is self-contained: all spectral facts are proved in Section 1, all linear estimates in Section 2, the nonlinear estimates in Section 3. Only textbook facts are used without proof; they are listed in Section 7.

**Contents.** 0 Results. 1 Spectral facts. 2 Linear theory. 3 Nonlinear estimates. 4 Fixed point and manifold (proof of Theorem A). 5 Back to the blow-up solution (proof of Theorem B). 6 What is new and what is not; what is not proved. 7 Textbook facts and references.

---

## 0. Results

### 0.1 The equation and the two pictures

We consider

\[ iu_t+u_{xx}+|u|^4u=0,\qquad u=u(t,x)\in\mathbb C,\ x\in\mathbb R. \tag{0.1}\]

The ground state and the explicit blow-up solution are

\[ Q(x)=3^{1/4}(\cosh 2x)^{-1/2},\qquad Q''-Q+Q^5=0,\qquad Q^4=3\,\mathrm{sech}^2(2x), \tag{0.2}\]

\[ S(t,x)=|t|^{-1/2}\,Q\!\left(\frac{x}{|t|}\right)\exp\!\left(-\frac{ix^2}{4|t|}+\frac{i}{|t|}\right),\qquad t<0. \tag{0.3}\]

*Pseudo-conformal transformation.* Let \(v=v(\tau,y)\) be defined for \(\tau\ge0\) and put, for \(-1\le t<0\),

\[ u(t,x)=e^{i}\,|t|^{-1/2}\,v\!\left(\frac1{|t|}-1,\ \frac{x}{|t|}\right)e^{-ix^2/(4|t|)} . \tag{0.4}\]

Write \(\lambda=|t|=-t\), \(\tau=\lambda^{-1}-1\), \(y=x/\lambda\), and \(E=e^{i}\lambda^{-1/2}e^{-ix^2/(4\lambda)}\). Since \(\lambda_t=-1\), we have \(\tau_t=\lambda^{-2}\), \(y_t=y/\lambda\), and

\[ iu_t=E\Big[\tfrac{i}{2\lambda}v+\tfrac{i}{\lambda^2}v_\tau+\tfrac{iy}{\lambda}v_y+\tfrac{y^2}{4}v\Big],\qquad
 u_{xx}=E\Big[\tfrac1{\lambda^2}v_{yy}-\tfrac{iy}{\lambda}v_y-\tfrac{i}{2\lambda}v-\tfrac{y^2}{4}v\Big]. \]

Hence \(iu_t+u_{xx}+|u|^4u=E\lambda^{-2}\,(iv_\tau+v_{yy}+|v|^4v)\): the function \(u\) solves (0.1) on \([-1,0)\) if and only if \(v\) solves (0.1) on \([0,\infty)\). The soliton \(v=e^{i\tau}Q\) is mapped to \(u=S\), and at \(t=-1\) the transformation is the multiplication operator

\[ u(-1)=\mathcal C\,v(0),\qquad (\mathcal Cg)(x):=e^{i-ix^2/4}g(x),\qquad S(-1)=\mathcal CQ. \tag{0.5}\]

### 0.2 The space of initial data

**Throughout, \(N\) is a fixed even integer, \(N\ge 8\)**, and

\[ X_N=\{f\in H^N(\mathbb R;\mathbb C):\ \langle x\rangle^Nf\in L^2\},\qquad \|f\|_{X_N}=\sum_{a+b\le N}\|x^a\partial_x^bf\|_{L^2},\qquad \langle x\rangle=(1+x^2)^{1/2}, \tag{0.6}\]

regarded as a **real** Banach space. By Lemma 2.4 below the norm is equivalent to \(\|f\|_{H^N}+\|\langle x\rangle^Nf\|_{L^2}\); so \(X_N\) is the space \(X_A\), \(A=N\), of Bourgain–Wang [BW, (1.17), (1.18)]. The operator \(\mathcal C\) is an isomorphism of \(X_N\), because \(\partial_x(e^{\mp ix^2/4}f)=e^{\mp ix^2/4}(\partial_x\mp\frac{ix}{2})f\). We also use the closed subspaces

\[ X_N^\flat=\Big\{g\in X_N:\ \int y^jg\,dy=0,\ 0\le j\le N-1\Big\},\qquad
 \mathcal P_N=\{z\in X_N:\ \partial_x^jz(0)=0,\ 0\le j\le N-1\}. \tag{0.7}\]

(The integrals exist since \(\langle y\rangle^{N}g\in L^2\).) \(\mathcal P_N\) is the space [BW, (1.19)] for \(d=1\), \(A=N\). We put

\[ \kappa:=\frac N2+\frac34 . \tag{0.8}\]

*Submanifold.* A subset \(\mathcal M\) of a real Banach space \(X\) is called a real-analytic submanifold of codimension \(m\) if every \(p\in\mathcal M\) has an open neighbourhood \(V\) in \(X\) such that, for some decomposition \(X=Y\oplus Z\) into closed subspaces with \(\dim_{\mathbb R}Z=m\), some open set \(U\subset Y\) with \(0\in U\) and some real-analytic map \(G:U\to Z\) with \(G(0)=0\), we have \(\mathcal M\cap V=\{p+f+G(f):f\in U\}\). Here a map between real Banach spaces is called *real-analytic* if near every point \(f_0\) of its domain it is the sum of a series \(\sum_{j\ge0}P_j(f-f_0)\) of continuous homogeneous polynomials \(P_j\) of degree \(j\) with \(\sum_j\|P_j\|\varrho^j<\infty\) for some \(\varrho>0\). Real-analytic maps are \(C^\infty\); so \(\mathcal M\) is in particular a \(C^1\) submanifold.

### 0.3 The theorem in the variables \((\tau,y)\)

**Theorem A.** *There are a closed real subspace \(Y_0\subset X_N\) of codimension exactly \(2N+6\), numbers \(r,C>0\) and a real-analytic map*

\[ \Psi:\ B_r:=\{f\in Y_0:\|f\|_{X_N}<r\}\ \to\ X_N,\qquad \|\Psi(f)\|_{X_N}\le C\|f\|_{X_N}^2 , \]

*(hence \(\Psi(0)=0\), \(D\Psi(0)=0\)) with the following properties.*

1. *(Solutions.) For \(f\in B_r\) the solution \(v\) of (0.1) with \(v(0)=Q+f+\Psi(f)\) exists for all \(\tau\ge0\), \(v\in C([0,\infty);X_N)\), and \(v(\tau)=e^{i\tau}(Q+\eta(\tau))\) with*
 \[ \|\eta(\tau)\|_{H^N}\le C\|f\|_{X_N},\quad \|\eta(\tau)\|_{L^\infty}\le C\langle\tau\rangle^{-1/2}\|f\|_{X_N},\quad \|e^{-c\langle y\rangle}\eta(\tau)\|_{H^N}\le C_c\langle\tau\rangle^{-N/2-3/4}\|f\|_{X_N}\ \ (c>0). \tag{0.9}\]
2. *(Scattering.) There is \(v_+\in X_N^\flat\) with*
 \[ \big\|v(\tau)-e^{i\tau}Q-e^{i\tau\partial_y^2}v_+\big\|_{H^N}\to0\qquad(\tau\to\infty). \tag{0.10}\]
 *The map \(f\mapsto v_+\) is the restriction to \(B_r\) of a real-linear isomorphism of \(Y_0\) onto \(X_N^\flat\).*
3. *(Manifold.) \(\mathcal M_0:=\{Q+f+\Psi(f):f\in B_r\}\) is a real-analytic submanifold of \(X_N\) of codimension exactly \(2N+6\), with tangent space \(Y_0\) at \(Q\). More precisely, let \(Z_0\) be any complement of \(Y_0\) in \(X_N\) (\(\dim_{\mathbb R}Z_0=2N+6\)). If \(r\) is small enough (depending on \(Z_0\)), then \(\mathcal M_0=\{Q+f+G(f):f\in U\}\) with an open set \(U\ni0\) in \(Y_0\) and a real-analytic map \(G:U\to Z_0\), \(G(0)=0\), \(DG(0)=0\). In words: for every small \(f\in Y_0\) there is exactly one correction \(G(f)\in Z_0\) with \(Q+f+G(f)\in\mathcal M_0\), and it depends analytically on \(f\).*
4. *(Uniqueness.) There is \(\varepsilon_1>0\) such that every solution \(v\in C([0,\infty);X_N)\) of (0.1) whose perturbation \(\eta=e^{-i\tau}v-Q\) satisfies \(\sup_{\tau\ge0}|z(\tau)|_\tau<\varepsilon_1\) has \(v(0)\in\mathcal M_0\). Here \(z(\tau)\) is the profile of \(\eta(\tau)\) and \(|\cdot|_\tau\) is the norm, defined in (4.5) and (2.15). Conversely, the solutions of part 1 satisfy \(\sup_\tau|z(\tau)|_\tau\le C\|f\|_{X_N}\).*

The space \(Y_0\) is explicit: \(Y_0\) is the set of all \(f\in X_N\) that satisfy the \(6\) conditions \(\mathrm{Im}\int f\bar n\,dy=0\), \(n\in N_0\) (\(N_0\) = six-dimensional generalised kernel of the linearised operator, Lemma 1.1), and the \(2N\) real conditions \(\partial_k^j\mathcal F_\pm[f](0)=0\), \(j=1,3,\dots,N-1\), where \(\mathcal F_\pm\) is the distorted Fourier transform (2.8) in the even and in the odd sector.

### 0.4 The theorem in the variables \((t,x)\)

**Theorem B.** *Let \(\mathcal M:=\mathcal C\mathcal M_0=\{e^{i-ix^2/4}(Q+f+\Psi(f)):f\in B_r\}\). Then \(\mathcal M\) is a real-analytic submanifold of \(X_N\) of codimension exactly \(2N+6\), it contains \(S(-1)\), and \(T_{S(-1)}\mathcal M=\mathcal CY_0\). For every \(u_0=\mathcal C(Q+f+\Psi(f))\in\mathcal M\) the solution \(u\) of (0.1) with \(u(-1)=u_0\) exists on \([-1,0)\), \(u\in C([-1,0);X_N)\), and it blows up at \(t=0\) in the following sense (\(X_{N/2}\) is defined by (0.6) with \(\frac N2\) in place of \(N\)).*

1. *(Stability up to the blow-up time.) \(\|u(t)-S(t)\|_{X_{N/2}}\le C\|u_0-S(-1)\|_{X_N}\) for \(-1\le t<0\), and there is \(z^*\in\mathcal P_N\) with \(u(t)-S(t)\to z^*\) in \(X_{N/2}\) as \(t\to0^-\).*
2. *(Rate.) \(\big|\,|t|\,\|\partial_xu(t)\|_{L^2}-\|Q'\|_{L^2}\big|\le C|t|\) for \(-1\le t<0\).*
3. *(Concentration of mass.) \(|u(t,x)|^2dx\rightharpoonup\|Q\|_{L^2}^2\,\delta_0+|z^*(x)|^2dx\) weakly as measures (tested with bounded continuous functions) as \(t\to0^-\); in particular the blow-up point is \(x=0\) and the mass concentrated there is \(\|Q\|_{L^2}^2\).*
4. *(Parametrisation.) The map \(f\mapsto z^*\) is the restriction to \(B_r\) of a real-linear isomorphism of \(Y_0\) onto \(\mathcal P_N\). Explicitly \(z^*(x)=(4\pi)^{-1/2}e^{i-i\pi/4}e^{ix^2/4}\,\widehat{v_+}(x/2)\). So \(\mathcal M\) is parametrised, analytically and one-to-one, by the regular parts \(z^*\) in a neighbourhood of \(0\) in the Bourgain–Wang space \(\mathcal P_N\); \(z^*=0\) only for \(u_0=S(-1)\).*

### 0.5 Remarks on the statement

* **Codimension.** "Finite" is not only qualitative: the number \(2N+6\) (real codimension; at least \(22\)) is exact for the manifold constructed here. The \(6\) comes from the generalised kernel, the \(2N\) from the vanishing of \(z^*\) at the blow-up point to order \(N\). It is not claimed that this codimension is optimal for the blow-up behaviour 1.–3.; see Section 6.
* **Relation to the question of Bourgain and Wang.** They wrote [BW, p. 201]: "There is no doubt that elaborating the techniques presented here and an appropriate scattering theory should also lead to general stability of solutions of (1.1) nearby \(\tilde R\), provided we restrict data to appropriate finite codimensional spaces." (\(\tilde R\) is the pseudo-conformal blow-up solution.) Theorem B is a statement of this type for \(d=1\): the data are restricted to a closed finite-codimensional subspace \(\mathcal CY_0\) up to a correction in a fixed finite-dimensional space, which is quadratically small and analytic in the datum; and then the solution stays close to \(S\) up to the blow-up time. The correction is uniquely determined by the condition that the corrected datum lies in \(\mathcal M\) (or, for small data, by the smallness condition of Theorem A, part 4). We do not claim that no other correction leads to blow-up like \(S\).
* **Notation.** \(\langle x\rangle=(1+x^2)^{1/2}\); \(\langle f,g\rangle=\int f\bar g\,dy\); \(C,C_a,C_{ab},\dots\) are constants that depend only on \(N\), on the indices and on fixed cut-off functions. Fourier transform: \(\hat g(k)=\int e^{-iky}g(y)\,dy\), \(g(y)=\frac1{2\pi}\int e^{iky}\hat g(k)\,dk\), \(\|g\|_{L^2}^2=\frac1{2\pi}\|\hat g\|_{L^2}^2\), \(e^{i\tau\partial_y^2}g=\frac1{2\pi}\int e^{iky-i\tau k^2}\hat g\,dk\).

### 0.6 Plan of the proof

Write \(v=e^{i\tau}(Q+\eta)\). Then \(\eta_\tau=A\eta+iF(\eta)\), \(F\) at least quadratic. We diagonalise the real-linear operator \(A\) by an explicit distorted Fourier transform \(\mathcal F\) with inverse \(\mathcal G\) and write \(\eta(\tau)=\mathcal G[e^{-i\tau(1+k^2)}h(\tau)]+n(\tau)\), \(n(\tau)\in N_0\). The profile \(h(\tau)\) and the root part \(n(\tau)\) are found by solving the integral equation *from \(\tau=\infty\)*, with prescribed \(h(\infty)=h_\infty\) and \(n(\infty)=0\). Two facts make this a contraction without any modulation theory:

* the distorted waves vanish at \(k=0\) (there is no threshold resonance). So if \(h_\infty\) vanishes at \(k=0\) to order \(N\), then \(\eta\) decays locally like \(\tau^{-N/2-3/4}\), and the localised quadratic terms decay like \(\tau^{-N-3/2}\), while \(N\) derivatives in \(k\) of \(e^{i\tau k^2}\) cost only \(\tau^N\);
* the quintic term, which is not localised, is regular on the profile side by the factorisation of the free Schrödinger group; this is the analytic form of the remark that it is harmless near \(t=0\) in the variables \((t,x)\).

The bookkeeping is done with norms \(\|h\|_{\mathcal B_T}\), \(T=\langle\tau\rangle\) (Section 2.5), which measure the vanishing at \(k=0\) at the scale \(|k|\sim T^{-1/2}\).

---

## 1. Spectral facts

### 1.1 Linearisation at the soliton

Put

\[ \vartheta:=\frac{Q'}{Q}=-\tanh 2y,\qquad w:=\mathrm{sech}^2(2y). \]

Then

\[ \vartheta'=-2w=2(\vartheta^2-1),\qquad \vartheta^2=1-w,\qquad w'=4\vartheta w,\qquad Q^4=3w. \tag{1.1}\]

Let \(L_+=-\partial_y^2+1-5Q^4=-\partial_y^2+1-15w\) and \(L_-=-\partial_y^2+1-Q^4=-\partial_y^2+1-3w\), self-adjoint in \(L^2(\mathbb R)\) with domain \(H^2(\mathbb R)\). If \(v=e^{i\tau}(Q+\eta)\), then (0.1) for \(v\) is equivalent to

\[ \partial_\tau\eta=A\eta+iF(\eta),\qquad A\eta:=i(\eta''-\eta+9w\eta+6w\bar\eta), \tag{1.2}\]

\[ F(\eta):=|Q+\eta|^4(Q+\eta)-Q^5-3Q^4\eta-2Q^4\bar\eta=\sum_{2\le i+j\le5}\binom3i\binom2j\,Q^{5-i-j}\eta^i\bar\eta^{\,j}. \tag{1.3}\]

(Expand \((Q+\eta)^3(Q+\bar\eta)^2\).) \(A\) is real-linear only. For real functions \(a,b\)

\[ A(a+ib)=L_-b-iL_+a . \tag{1.4}\]

With the real bilinear form \(\omega(f,g):=\mathrm{Im}\int f\bar g\,dy\) we have \(\omega(a+ib,c+id)=\int(bc-ad)\) and, as \(L_\pm\) are symmetric,

\[ \omega(Af,g)=-\omega(f,Ag),\qquad f,g\in H^2. \tag{1.5}\]

**Waves.** For \(k\in\mathbb R\) let \(\mu=\mu(k)=(k^2+2)^{1/2}\ge\sqrt2\). We say that a pair \((p,q)\) of functions solves \((E_k)\) if

\[ p''+k^2p=-(9w\,p+6w\,q),\qquad q''-\mu^2q=-(6w\,p+9w\,q). \tag{$E_k$}\]

If \((p,q)\) is real and solves \((E_k)\), then for all \(c\in\mathbb C\)

\[ A(cp+\bar cq)=-i(1+k^2)\,cp+i(1+k^2)\,\bar cq \tag{1.6}\]

(collect the terms with \(c\) and with \(\bar c\)). Moreover \((p,q)\) solves \((E_k)\) if and only if \(a=p+q\), \(b=p-q\) satisfy

\[ L_-b=(1+k^2)a,\qquad L_+a=(1+k^2)b. \tag{1.7}\]

### 1.2 List of all spectral facts that are used

| | Statement | Used in |
|---|---|---|
| **(S1)** | In \(H^2(\mathbb R)\): \(\ker L_-=\mathbb C Q\), \(\ker L_+=\mathbb C Q'\). | proof of (S2) |
| **(S2)** | The generalised kernel \(N_0=\bigcup_j\ker A^j\), \(\ker A^j=\{f\in H^{2j}(\mathbb R;\mathbb C):A^jf=0\}\), has real dimension \(6\), it is spanned by \(iQ,\ Q',\ \Lambda Q,\ iyQ,\ iy^2Q,\ \rho\) (see (1.8)), and \(A^4=0\) on \(N_0\). | Prop. 2.3, Section 4 |
| **(S3)** | \(A\) has no eigenvalue except \(0\): if \(\nu\in\mathbb C\setminus\{0\}\), \(a,b\in H^2(\mathbb R;\mathbb C)\), \(L_-b=\nu a\), \(-L_+a=\nu b\), then \(a=b=0\). This contains: no eigenvalue \(\nu\notin i\mathbb R\), no eigenvalue \(\nu\ne0\) in the gap \(i(-1,1)\) of the essential spectrum, and **no embedded eigenvalue** \(\nu=\pm i(1+k^2)\), \(k\ge0\). | Lemma 2.2 (\(k\ne0\)), Prop. 2.3 |
| **(S4)** | **No threshold resonance:** \((E_0)\) has no bounded solution \((p,q)\ne0\) on \(\mathbb R\). | Lemma 2.2 (\(k=0\)) |

All four are proved below, analytically and completely; no numerical computation is used. (S1)–(S2) are Lemma 1.1, (S3) is Lemma 1.3, (S4) is Lemma 1.4. For comparison, here are the places in the literature that we know; none of them is needed.

* **Credit.** For the operator considered here (S3) and (S4) were proved in 2001 by G. Perelman [P, Section 2.1]; (S2) goes back to M. Weinstein, see [KS, p. 3]. The author of this note had access only to the abstract of [P] and to Perelman's seminar report [P0]. The report says, without a proof, that \(0\) is the only eigenvalue on the space of even functions ([P0, p. 4]). Everything else that is said here about [P] is taken from [KriSch1] (see the next item) and from two other AI agents who had access to the text of [P]. According to them Section 2.1 of [P] contains proofs of (S2), (S3) and (S4), partly with reference to [BP], and these proofs use no computer. Perelman's arguments are different from those below: she excludes non-zero eigenvalues outside the essential spectrum and at its edges, and resonances at the edges, by a variational argument; for the embedded eigenvalues she uses that the eigenvalue equation has only regular singular points in the variable \(\tanh2y\). (Compare the adaptation of her arguments to \(\sigma>2\) in [KriSch1, p. 76–80].) So the proofs of (S3) and (S4) given below are new proofs of known facts.
* The corresponding statements for all nonlinearities \(|\psi|^{2\sigma}\psi\), \(\sigma\ge2\), \(d=1\) (here \(\sigma=2\)) are in J. Krieger, W. Schlag [KriSch1], Proposition 9.2 (p. 75–76 of arXiv:math/0501126v1): there are no embedded eigenvalues, zero is the only real eigenvalue in \([-1,1]\), its algebraic multiplicity is six for \(\sigma=2\), and the edges \(\pm1\) of the essential spectrum are not resonances; the spectrum is real for \(\sigma=2\). The proof there is analytic. For \(\sigma=2\) it refers for "the only real eigenvalue in \([-1,1]\) is zero", "the edges \(\pm1\) are not resonances" and "there are no embedded eigenvalues in the essential spectrum" to Sections 2.1.2 and 2.1.3 of G. Perelman [P] ("Perelman proved these statements for \(\sigma=2\)", p. 76).
* S.-M. Chang, S. Gustafson, K. Nakanishi, T.-P. Tsai [CGNT] contains the factorisation \(L_-=\mathsf D^*\mathsf D\), \(\mathsf D:=Q\,\partial_y\,Q^{-1}\) (Lemma 3.3) and the "mirror conjugate identity" (3.24); our identity (1.10) is its special case \(j=1\), \(p=5\) (there \(L_0=L_+\), \(\lambda_1=0\), and \(L_3=L_1=L_-\) for \(p=5\) by (3.16); analytic proof there and here). That paper does not exclude embedded eigenvalues ("We cannot exclude the possible existence of embedded eigenvalues", Introduction). What is known about the method by which (1.10) is used below is said in the last item.
* Z. Li [Li, Theorem 1.1] states for the mass-critical equation in dimensions \(1\le d\le10\): zero is the only eigenvalue outside the essential spectrum, there are no embedded eigenvalues, and the edges \(\pm1\) are not resonances. A coercivity estimate used there "is proven with numerical help" ([Li, p. 7]).
* C. Collot, P. Germain, E. Pacherie [CGP, Theorem 1.1] prove for a class of nonlinearities in dimension one, which contains the quintic one, that the linearised operator at a ground state has no eigenvalue in its essential spectrum, edges included. For the present \(Q\) this is the part \(\nu=\pm i(1+k^2)\), \(k\ge0\), of (S3). The proof is different from ours; (S4) and eigenvalues outside the essential spectrum are not treated there. T. Kim [TK, Theorem 1.1] excludes eigenvalues \(i\omega\), \(\omega\in\mathbb R\), \(|\omega|>1\), for all energy-subcritical powers in all dimensions.
* The strategy used below for (S3), first a conjugation identity and then a virial identity, is known for other nonlinearities. Y. Martel [Mar, Lemma 2] derived from [CGNT] the identity \(S^2L_+L_-=M_+M_-S^2\), \(S=\phi\,\partial_y\,\phi^{-1}\) (\(\phi\) the soliton), with two Schrödinger operators \(M_\pm\). For \(p=5\) it reads \(\mathsf D^2L_+L_-=\mathsf D\mathsf D^*L_-\mathsf D^2\), and one more factor \(\mathsf D\) gives (1.11). G. Rialland [Ria, Theorem 1, Corollary 2] used it together with a virial argument to exclude all non-zero eigenvalues and all resonances for small solitary waves of equations close to the cubic one. That positivity of a virial form excludes embedded eigenvalues is attributed to G. Perelman in [MS, p. 4]; for the operator considered here the numerical test of positivity in [MS, Section 6.2.3] was "inconclusive". We have not found in the literature the lower bound (1.13) for \(\mathcal T_0\), the virial identity (1.15) and the proof of (S4) by positivity.

### 1.3 Kernel and generalised kernel: (S1), (S2)

Let \(\Lambda Q:=\frac12Q+yQ'\). Differentiating \(Q''-Q+Q^5=0\) in \(y\), and \(-Q_\lambda''+\lambda^2Q_\lambda-Q_\lambda^5=0\), \(Q_\lambda(y)=\lambda^{1/2}Q(\lambda y)\), in \(\lambda\) at \(\lambda=1\), and by direct computation with \(L_-Q=0\), we get

\[ L_-Q=0,\quad L_+Q'=0,\quad L_+\Lambda Q=-2Q,\quad L_-(yQ)=-2Q',\quad L_-(y^2Q)=-4\Lambda Q . \tag{1.8a}\]

Integration by parts gives

\[ \langle\Lambda Q,Q\rangle=0,\qquad \langle yQ,Q'\rangle=-\tfrac12\|Q\|_{L^2}^2,\qquad \langle y^2Q,\Lambda Q\rangle=-\|yQ\|_{L^2}^2 . \tag{1.8b}\]

**Lemma 1.1.** *(S1) and (S2) hold, where \(\rho\in H^2(\mathbb R)\) is the unique even real solution of*

\[ L_+\rho=y^2Q . \tag{1.8}\]

*All elements of \(N_0\) are smooth and, together with all derivatives, \(O(e^{-3|y|/4})\). There is \(C\) with \(\|e^{sA}|_{N_0}\|\le C\langle s\rangle^3\), \(s\in\mathbb R\).*

*Proof.* Let \(\mathsf D:=\partial_y-\vartheta=Q\,\partial_y\,Q^{-1}\), so \(\mathsf D^*=-\partial_y-\vartheta=-Q^{-1}\partial_y\,Q\). By (1.1)

\[ \mathsf D^*\mathsf D=-\partial_y^2+\vartheta'+\vartheta^2=L_-,\qquad \mathsf D\mathsf D^*=-\partial_y^2-\vartheta'+\vartheta^2=-\partial_y^2+1+w . \tag{1.9}\]

If \(b\in H^2\) and \(L_-b=0\), then \(\|\mathsf Db\|_{L^2}^2=0\), so \((b/Q)'=0\) and \(b\in\mathbb CQ\). If \(a\in H^2\) and \(L_+a=0\), then the Wronskian \(aQ''-a'Q'\) is constant and tends to \(0\) at infinity, so it is \(0\) and \(a\in\mathbb CQ'\). This is (S1).

The equation \(L_+\rho=y^2Q\) is solvable: \(L_+=(1-\partial_y^2)\big(1-(1-\partial_y^2)^{-1}15w\big)\), the operator \((1-\partial_y^2)^{-1}15w\) is compact on even \(L^2\) functions, and \(L_+\) is injective on even functions by (S1), because \(Q'\) is odd. So \(L_+:H^2_{even}\to L^2_{even}\) is bijective. From (1.8a), (1.8b)

\[ \langle\rho,Q\rangle=-\tfrac12\langle\rho,L_+\Lambda Q\rangle=-\tfrac12\langle y^2Q,\Lambda Q\rangle=\tfrac12\|yQ\|_{L^2}^2\neq0. \]

By (1.4), \(A\) preserves parity, so we can determine \(\ker A^j\) in the odd and in the even sector separately. (Elements of \(\ker A^j\) are smooth by the differential equation.) We use that \(L_\mp f=g\) can hold only if \(g\perp\ker L_\mp\).

*Odd sector.* \(\ker A=\mathbb RQ'\). If \(A(a+ib)=\alpha Q'\), then \(L_+a=0\), \(L_-b=\alpha Q'\), so \(a\in\mathbb RQ'\), \(b=-\frac\alpha2yQ\): \(\ker A^2=\mathrm{span}(Q',iyQ)\). If \(A(a+ib)=\alpha Q'+\beta iyQ\), then \(-L_+a=\beta yQ\), and the scalar product with \(Q'\) gives \(\beta=0\). So \(\ker A^3=\ker A^2\).

*Even sector.* \(\ker A=\mathbb R\,iQ\). \(A(a+ib)=\alpha iQ\) gives \(a=\frac\alpha2\Lambda Q\), \(b\in\mathbb RQ\): \(\ker A^2=\mathrm{span}(iQ,\Lambda Q)\). \(A(a+ib)=\alpha iQ+\beta\Lambda Q\) gives \(b\in-\frac\beta4y^2Q+\mathbb RQ\): \(\ker A^3=\mathrm{span}(iQ,\Lambda Q,iy^2Q)\). \(A(a+ib)=\alpha iQ+\beta\Lambda Q+\gamma iy^2Q\) gives \(a=\frac\alpha2\Lambda Q-\gamma\rho\): \(\ker A^4=\mathrm{span}(iQ,\Lambda Q,iy^2Q,\rho)\). Finally, \(A(a+ib)=\alpha iQ+\beta\Lambda Q+\gamma iy^2Q+\delta\rho\) requires \(L_-b=\beta\Lambda Q+\delta\rho\), and the scalar product with \(Q\) gives \(\delta\langle\rho,Q\rangle=0\), \(\delta=0\). So \(\ker A^5=\ker A^4\).

This proves (S2), and \(e^{sA}|_{N_0}=\sum_{j\le3}s^jA^j/j!\) gives the last statement. The decay is clear for all functions except \(\rho\). For \(\rho\) we have \(\rho-\rho''=15w\rho+y^2Q\) with \(\rho\) bounded, so \(\rho=\frac12e^{-|\cdot|}*(15w\rho+y^2Q)=O(\langle y\rangle^3e^{-|y|})\); the derivatives follow from the formula and from the equation. \(\square\)

### 1.4 A conjugated, self-adjoint operator

**Lemma 1.2.** *Let \(\mathcal T_0:=\mathsf D^2(\mathsf D^*)^2\). As differential operators,*

\[ \mathsf D\,L_+\,\mathsf D^*=\mathsf D^*L_-\,\mathsf D, \tag{1.10}\]
\[ \mathsf D^3\,L_+L_-=\mathcal T_0\,\mathsf D^3, \tag{1.11}\]
\[ \mathcal T_0=\partial_y^4-\partial_y(2+6w)\partial_y+1-26w+45w^2 . \tag{1.12}\]

*For \(g\in H^4(\mathbb R;\mathbb C)\)*

\[ \langle\mathcal T_0g,g\rangle=\|(\mathsf D^*)^2g\|_{L^2}^2\ \ge\ \|g\|_{L^2}^2+\int w|g|^2dy . \tag{1.13}\]

*Finally, with \(c(y):=\cosh 2y\) and \(G:=Qg\): \(\ \mathcal T_0g=Eg\) if and only if \((c\,G'')''=E\,c\,G\).*

*Proof.* For a smooth function \(V\) (as multiplication operator)

\[ \mathsf DV\mathsf D^*=-\partial V\partial+V\vartheta^2-(V\vartheta)',\qquad \mathsf D^*V\mathsf D=-\partial V\partial+V\vartheta^2+(V\vartheta)', \]
\[ \mathsf D(-\partial^2)\mathsf D^*=(\partial-\vartheta)\partial^2(\partial+\vartheta)=\partial^4+[\partial^3,\vartheta]-\vartheta\partial^2\vartheta,\qquad \mathsf D^*(-\partial^2)\mathsf D=\partial^4-[\partial^3,\vartheta]-\vartheta\partial^2\vartheta, \]

and \([\partial^3,\vartheta]=3\partial\vartheta'\partial+\vartheta'''\). With \(V_+=1-15w\), \(V_-=1-3w\) we have \(V_+-V_-=-12w=6\vartheta'\), \(V_++V_-=2-18w=2+9\vartheta'\). Therefore

\[ \mathsf DL_+\mathsf D^*-\mathsf D^*L_-\mathsf D=6\partial\vartheta'\partial+2\vartheta'''-\partial(6\vartheta')\partial+6\vartheta'\vartheta^2-\big((2+9\vartheta')\vartheta\big)'
 =2\vartheta'''+6\vartheta^2\vartheta'-2\vartheta'-9\vartheta'^2-9\vartheta\vartheta''. \]

From \(\vartheta'=2(\vartheta^2-1)\): \(\vartheta''=4\vartheta\vartheta'\), \(\vartheta'''=4\vartheta'^2+16\vartheta^2\vartheta'\). So the right-hand side is \(-\vartheta'^2+2\vartheta^2\vartheta'-2\vartheta'=\vartheta'\big(2(\vartheta^2-1)-\vartheta'\big)=0\). This is (1.10). By (1.9) and (1.10)

\[ \mathsf D^3L_+L_-=\mathsf D^2(\mathsf DL_+\mathsf D^*)\mathsf D=\mathsf D^2\,\mathsf D^*L_-\mathsf D\,\mathsf D=\mathsf D^2\mathsf D^*\mathsf D^*\mathsf D\,\mathsf D^2=\mathcal T_0\mathsf D^3 , \]

which is (1.11). For (1.12) use \(\mathcal T_0=\mathsf D(\mathsf D\mathsf D^*)\mathsf D^*=\mathsf D(-\partial^2+1+w)\mathsf D^*\), \(\vartheta\partial^2\vartheta=\partial\vartheta^2\partial+\vartheta\vartheta''\) and the formulas above:

\[ \mathcal T_0=\partial^4-\partial\big(\vartheta^2+1+w-3\vartheta'\big)\partial+\vartheta'''-\vartheta\vartheta''+(1+w)\vartheta^2-\big((1+w)\vartheta\big)' . \]

By (1.1): \(\vartheta^2+1+w-3\vartheta'=2+6w\); \(\vartheta''=-8\vartheta w\), \(\vartheta\vartheta''=-8w+8w^2\), \(\vartheta'''=16w^2-32(1-w)w=48w^2-32w\), \((1+w)\vartheta^2=1-w^2\), \(((1+w)\vartheta)'=4\vartheta^2w-2w(1+w)=2w-6w^2\). The sum of the last four terms is \(1-26w+45w^2\).

By (1.9), \(\|\mathsf D^*f\|_{L^2}^2=\langle\mathsf D\mathsf D^*f,f\rangle=\|f'\|_{L^2}^2+\int(1+w)|f|^2\ge\|f\|_{L^2}^2+\int w|f|^2\). Applying this to \(f=\mathsf D^*g\) and to \(f=g\) we get (1.13). Finally \(\mathsf D^2=Q\partial^2Q^{-1}\), \((\mathsf D^*)^2=Q^{-1}\partial^2Q\), so \(\mathcal T_0=Q\,\partial^2Q^{-2}\partial^2\,Q\), and \(Q^{-2}=c/\sqrt3\). \(\square\)

### 1.5 No eigenvalues except zero: (S3)

**Lemma 1.3.** *(S3) holds.*

*Proof.* Let \(\nu\ne0\), \(a,b\in H^2(\mathbb R;\mathbb C)\), \(L_-b=\nu a\), \(L_+a=-\nu b\), \((a,b)\ne0\). Then \(a,b\in H^\infty\) by the equations, \(b\neq0\) (otherwise \(a=0\)), and \(L_+L_-b=Eb\) with \(E:=-\nu^2\ne0\).

*Step 1: \(g:=\mathsf D^3b\ne0\).* Since \(\mathsf D^3=Q\partial^3Q^{-1}\), \(g=0\) means \(b=(c_0+c_1y+c_2y^2)Q\). By (1.8a) then \(L_+L_-b=L_+(-2c_1Q'-4c_2\Lambda Q)=8c_2Q\). So \(Eb=8c_2Q\), hence \(c_1=c_2=0\), hence \(Eb=0\), a contradiction.

*Step 2: \(E\) is real and \(E>1\).* By (1.11), \(\mathcal T_0g=\mathsf D^3L_+L_-b=Eg\), \(g\in H^\infty\), and (1.13) gives \(E\|g\|_{L^2}^2\ge\|g\|_{L^2}^2+\int w|g|^2>\|g\|_{L^2}^2\).

So \(E=\lambda^2\) with \(\lambda=1+k^2\), \(k>0\), and \(\nu=\pm i\lambda\). Replacing \(b\) by \(\mp ib\) we obtain \(L_-b=\lambda a\), \(L_+a=\lambda b\), that is (1.7). This system has real coefficients, so we may take real or imaginary parts and assume that \(a,b\) are real, \((a,b)\ne0\). Again \(b\ne0\), \(L_+L_-b=\lambda^2b\), and by Step 1 \(g=\mathsf D^3b\ne0\), \(\mathcal T_0g=\lambda^2g\). The pair \(p=\frac{a+b}2\), \(q=\frac{a-b}2\) is a solution of \((E_k)\) in \(H^2(\mathbb R)\).

*Step 3: decay.* The functions \(N_1:=9wp+6wq\) and \(M_1:=6wp+9wq\) are \(O(e^{-4|y|})\). For \(y\ge0\) let \(P(y)=\int_y^\infty\frac{\sin k(s-y)}kN_1(s)ds\). Then \(P,P'=O(e^{-4y})\) and \(P''+k^2P=N_1\), so \(p+P\) solves \(u''+k^2u=0\) on \([0,\infty)\) and tends to \(0\); hence \(p=-P=O(e^{-4y})\), and the same for \(p'\) and for \(y\le0\). The function \(q-\frac1{2\mu}e^{-\mu|\cdot|}*M_1\) is a bounded solution of \(u''=\mu^2u\) on \(\mathbb R\), so it is \(0\); as \(\mu\ge\sqrt2\), \(q,q'=O(e^{-\sqrt2|y|})\). By \((E_k)\) all derivatives of \(p,q\), and therefore all derivatives of \(b\) and of \(g\), are \(O(e^{-\sqrt2|y|})\).

*Step 4: a virial identity.* Let \(G:=Qg\), \(Z:=\lambda^{-1}c\,G''\), \(X:=cG\), \(c=\cosh2y\). By Lemma 1.2

\[ G''=\lambda\,\frac Zc,\qquad Z''=\lambda\,cG . \tag{1.14}\]

Let \(\varphi\) be a smooth function and \(\mathsf t:=\tanh2y=c'/(2c)\). From (1.14) one checks by differentiation that

\[ \frac{d}{dy}\Big\{2\varphi G'Z'-\lambda\varphi\Big(\frac{Z^2}c+cG^2\Big)-\varphi'(GZ)'+\varphi''GZ\Big\}
=\varphi'''GZ-\lambda\Big[\frac{\varphi'}c+\Big(\frac\varphi c\Big)'\Big]Z^2-\lambda\big[\varphi'c+(\varphi c)'\big]G^2 \]
\[ =\frac1c\Big\{\varphi'''\,XZ-\lambda\,(2\varphi'-2\mathsf t\varphi)\,Z^2-\lambda\,(2\varphi'+2\mathsf t\varphi)\,X^2\Big\}. \tag{1.15}\]

(In detail: \((2\varphi G'Z')'=2\varphi'G'Z'+2\lambda\varphi(ZZ'/c+cGG')\); \((\lambda\varphi(Z^2/c+cG^2))'=\lambda(\varphi/c)'Z^2+\lambda(\varphi c)'G^2+2\lambda\varphi(ZZ'/c+cGG')\); \((\varphi'(GZ)')'=\varphi''(GZ)'+2\varphi'G'Z'+\lambda\varphi'(Z^2/c+cG^2)\); \((\varphi''GZ)'=\varphi'''GZ+\varphi''(GZ)'\).)

Choose \(\varphi(y)=\sinh(\sqrt2\,y)\). By Step 3, with all derivatives, \(G=O(e^{-(1+\sqrt2)|y|})\), \(Z=O(e^{(1-\sqrt2)|y|})\), \(\varphi=O(e^{\sqrt2|y|})\). So every term in the braces on the left-hand side of (1.15) is \(O(e^{-\sqrt2|y|})\), the right-hand side is integrable, and its integral over \(\mathbb R\) is \(0\). Now \(\varphi'''=2\varphi'\), \(\varphi'=\sqrt2\cosh(\sqrt2y)\ge\sqrt2|\varphi|\), \(|\mathsf t|\le1\). Hence \(\alpha_\pm:=2\varphi'\pm2\mathsf t\varphi>0\), \(\alpha_+\alpha_-=4\varphi'^2-4\mathsf t^2\varphi^2\ge2\varphi'^2\), and as \(\lambda\ge1\)

\[ \lambda\alpha_-Z^2+\lambda\alpha_+X^2-2\varphi'XZ\ \ge\ (\alpha_-Z^2+\alpha_+X^2)-\sqrt2\sqrt{\alpha_+\alpha_-}\,|XZ|\ \ge\ \Big(1-\frac1{\sqrt2}\Big)(\alpha_-Z^2+\alpha_+X^2)\ \ge0 . \]

So \(X=Z=0\) identically, \(g=0\), a contradiction. \(\square\)

### 1.6 No threshold resonance: (S4)

**Lemma 1.4.** *(S4) holds.*

*Proof.* Let \((p,q)\) be a bounded solution of \((E_0)\) on \(\mathbb R\); we may assume that it is real. As in Step 3 above, \(q=\frac1{2\sqrt2}e^{-\sqrt2|\cdot|}*(6wp+9wq)\), so \(q,q'=O(e^{-\sqrt2|y|})\). Next, \(p''=-(9wp+6wq)=O(e^{-4|y|})\), so \(p'\) has limits at \(\pm\infty\); they are \(0\) because \(p\) is bounded, and \(p'=O(e^{-4|y|})\). By \((E_0)\) all derivatives of order \(\ge1\) of \(p\) and \(q\) are \(O(e^{-\sqrt2|y|})\).

Let \(a=p+q\), \(b=p-q\), \(g:=\mathsf D^3b\). By (1.7) \(L_-b=a\), \(L_+a=b\), so \(L_+L_-b=b\), and \(\mathcal T_0g=g\) by (1.11). As \(\vartheta\to\mp1\) for \(y\to\pm\infty\) with errors \(O(e^{-4|y|})\) in all derivatives, \(g\) is bounded and \(g^{(j)}=O(e^{-\sqrt2|y|})\) for \(j\ge1\).

Let \(\chi_R(y)=\chi(y/R)\), \(R\ge1\), with \(\chi\in C_c^\infty(\mathbb R)\) even, \(\chi=1\) on \([-1,1]\), \(\chi=0\) outside \([-2,2]\). By (1.12)

\[ [\mathcal T_0,\chi_R]g=4\chi_R'g'''+6\chi_R''g''+4\chi_R'''g'+\chi_R''''g-(2+6w)(2\chi_R'g'+\chi_R''g)-6w'\chi_R'g . \]

Every term that contains the undifferentiated \(g\) has a factor \(\chi_R''\), \(\chi_R''''\) or \(w'\). So \(|[\mathcal T_0,\chi_R]g|\le CR^{-2}\), and this function vanishes outside \(R\le|y|\le2R\). Therefore

\[ \langle\mathcal T_0(\chi_Rg),\chi_Rg\rangle=\int\chi_R^2g\,\mathcal T_0g+\int\chi_Rg\,[\mathcal T_0,\chi_R]g=\|\chi_Rg\|_{L^2}^2+O(R^{-1}). \]

With (1.13) for \(\chi_Rg\) we get \(\int w\chi_R^2g^2\le CR^{-1}\), and \(R\to\infty\) gives \(g=0\). So \(b=(c_0+c_1y+c_2y^2)Q\), and \(b=L_+L_-b=8c_2Q\) as in Step 1 of Lemma 1.3. Hence \(c_1=c_2=0\), then \(b=8c_2Q=0\), and \(a=L_-b=0\). \(\square\)

---

## 2. Linear theory

The scattering theory for linearised Schrödinger operators on the line was developed by V. S. Buslaev and G. S. Perelman [BP]; detailed presentations of it and of the distorted Fourier transform are in [KriSch1, Sections 5 and 6] (arXiv version) and [CG, Sections 4 and 5]. It is also known that the generalised eigenfunctions vanish at zero frequency if the edge of the essential spectrum is neither an eigenvalue nor a resonance ([CG, Lemma 5.3]; according to the first external audit of this note, finding F10, this is already in [BP, (2.2.4)]). That the linearised flow then has the local decay \(t^{-3/2}\) is stated in [BP2, (9.3)] (there for a generalised kernel of dimension four). We give a self-contained proof in a real form, because the exact image of \(X_N\) is needed below.

Constants \(C,C_a,C_{ab},\dots\) never depend on \(y,k,\tau,T\). For \(j\in\mathbb Z\) let \(\mathcal O_j\) be the class of all smooth functions \(g\) of \(k\in\mathbb R\) (scalar or vector valued) with \(|g^{(a)}(k)|\le C_a\langle k\rangle^j\) for all \(a\ge0\). Then \(\mathcal O_i\mathcal O_j\subset\mathcal O_{i+j}\); \(k,\mu\in\mathcal O_1\); and if \(g\in\mathcal O_j\), \(|g|\ge c\langle k\rangle^j\), \(c>0\), then \(1/g\in\mathcal O_{-j}\). We fix an even function \(\chi_1\in C_c^\infty(\mathbb R;[0,1])\) with \(\chi_1=1\) on \([-1,1]\) and \(\chi_1=0\) outside \([-2,2]\). \(e_1=(1,0)^T\), \(e_2=(0,1)^T\). Upper indices \(1,2\) denote the two components of a solution \((p,q)\) of \((E_k)\).

### 2.1 Jost solutions

**Lemma 2.1.** *For every \(k\in\mathbb R\) the system \((E_k)\) has on \([0,\infty)\) a complex solution \(f_1(\cdot,k)\) and a real solution \(f_3(\cdot,k)\not\equiv0\), both \(C^\infty\) in \((y,k)\in[0,\infty)\times\mathbb R\), such that*

\[ f_1(y,-k)=\overline{f_1(y,k)},\qquad f_3(y,-k)=f_3(y,k), \tag{2.1}\]
\[ |\partial_k^a\partial_y^b(f_1-e^{iky}e_1)|\le C_{ab}\langle k\rangle^{b-1}e^{-y/2},\qquad |\partial_k^a\partial_y^bf_3|\le C_{ab}\langle k\rangle^{b}e^{-y/2}\qquad(a,b\ge0), \tag{2.2}\]
\[ f_1(0,\cdot)\in e_1+\mathcal O_{-1},\quad \partial_yf_1(0,\cdot)\in ik\,e_1+\mathcal O_0,\quad f_3(0,\cdot)\in e_2+\mathcal O_{-1},\quad \partial_yf_3(0,\cdot)\in-\mu e_2+\mathcal O_0. \tag{2.3}\]

*Proof.* *Kernels.* For \(z\ge0\) the functions \(\frac{\sin kz}k=\int_0^z\cos(kt)dt\) and \(\frac{e^{2ikz}-1}{2ik}=\int_0^ze^{2ikt}dt\) are smooth in \(k\in\mathbb R\), and

\[ \Big|\partial_k^a\frac{\sin kz}k\Big|+\Big|\partial_k^a\frac{e^{2ikz}-1}{2ik}\Big|\le C_a\langle k\rangle^{-1}\langle z\rangle^{a+1}. \tag{2.4}\]

(For \(|k|\le1\) differentiate the integrals, for \(|k|\ge1\) the quotients.) Since \(\partial_k^a\mu\) is bounded for \(a\ge1\) and \(\mu\ge\sqrt2\), also \(|\partial_k^ae^{-\mu z}|\le C_a\langle z\rangle^ae^{-\sqrt2z}\), and \(1/\mu\in\mathcal O_{-1}\). Recall \(w(s)\le4e^{-4|s|}\).

*The solution \(f_3\).* We look for \(f_3=e^{-\mu y}n\) with

\[ n^1(y)=-\int_y^\infty e^{-\mu(s-y)}\frac{\sin k(s-y)}k\,(9wn^1+6wn^2)\,ds,\qquad n^2(y)=1-\int_y^\infty\frac{1-e^{-2\mu(s-y)}}{2\mu}(6wn^1+9wn^2)\,ds . \]

Because \(u=\int_y^\infty\frac{\sin k(s-y)}kN(s)ds\) solves \(u''+k^2u=N\) and \(u=\int_y^\infty\frac{\sinh\mu(s-y)}\mu M(s)ds\) solves \(u''-\mu^2u=M\), a bounded solution \(n\) gives a solution \(f_3\) of \((E_k)\). Write the system as \(n=e_2-\mathsf V_kn\) in \(C_b([0,\infty);\mathbb C^2)\). By (2.4) the kernels of \(\mathsf V_k\) are bounded by \(C\langle k\rangle^{-1}\langle s-y\rangle w(s)\le C\langle k\rangle^{-1}e^{-3s}\); so the iterates satisfy \(\|\mathsf V_k^j\|\le C^j/j!\), and \((1+\mathsf V_k)^{-1}\) is bounded uniformly in \(k\). Also \(k\mapsto\mathsf V_k\) is smooth in operator norm with \(|(\partial_k^a\mathsf V_k)n(y)|\le C_a\langle k\rangle^{-1}e^{-3y}\|n\|_\infty\). Differentiating \(n=e_2-\mathsf V_kn\) with respect to \(k\) we get successively \(\|\partial_k^an\|_\infty\le C_a\) and then \(|\partial_k^a(n-e_2)|\le C_a\langle k\rangle^{-1}e^{-3y}\). The kernels vanish at \(s=y\), and their first \(y\)-derivatives (with \(a\) derivatives in \(k\)) are bounded by \(C_a\langle s-y\rangle^{a+1}w(s)\); so \(|\partial_k^a\partial_yn|\le C_ae^{-3y}\). This gives the statements on \(f_3\) with \(b\le1\), and (2.3); \(n\) is real, depends on \(k^2\) only, and \(n\to e_2\) as \(y\to\infty\), so \(f_3\not\equiv0\). For \(b\ge2\) use induction and \((E_k)\), which expresses \(\partial_y^2f_3\) by \((-k^2f_3^1,\mu^2f_3^2)\) and terms with the factor \(w\).

*The solution \(f_1\).* Let \(y_0\ge0\) and consider in \(C_b([y_0,\infty);\mathbb C^2)\) the equation \(m=e_1+\mathsf K_km\),

\[ (\mathsf K_km)^1(y)=-\int_y^\infty\frac{e^{2ik(s-y)}-1}{2ik}(9wm^1+6wm^2)\,ds,\qquad
 (\mathsf K_km)^2(y)=\frac1{2\mu}\int_{y_0}^\infty e^{-\mu|y-s|+ik(s-y)}(6wm^1+9wm^2)\,ds. \tag{2.5}\]

If \(m\) is a solution, then \(e^{iky}m\) solves \((E_k)\) on \([y_0,\infty)\). By (2.4), \(\|\mathsf K_k\|\le C\langle k\rangle^{-1}\int_{y_0}^\infty\langle s\rangle w(s)ds\). Hence there are \(Y_1>0\) and \(k_1\ge1\) such that \(\|\mathsf K_k\|\le\frac12\) in the two cases

* (I) \(y_0=Y_1\), \(k\in\mathbb R\) arbitrary; \(\qquad\) (II) \(y_0=0\), \(|k|\ge k_1\).

In both cases there is a unique solution \(m\). As above, \(|(\partial_k^a\mathsf K_k)m(y)|\le C_a\langle k\rangle^{-1}e^{-y}\|m\|_\infty\) (note \(\int_0^\infty\langle y-s\rangle^ae^{-\sqrt2|y-s|}e^{-4s}ds\le C_ae^{-y}\)), so

\[ |\partial_k^a(m-e_1)|\le C_a\langle k\rangle^{-1}e^{-y},\qquad |\partial_k^a\partial_ym|\le C_ae^{-y}; \tag{2.6}\]

for the second bound note that \(\partial_y\frac{e^{2ik(s-y)}-1}{2ik}=-e^{2ik(s-y)}\) and that \(\frac{\pm\mu-ik}{2\mu}\in\mathcal O_0\). By uniqueness \(m(\cdot,-k)=\overline{m(\cdot,k)}\).

Let \(f_1^{I}=e^{iky}m\) in case (I), extended from \([Y_1,\infty)\) to \([0,\infty)\) as a solution of the linear system \((E_k)\), and \(f_1^{II}=e^{iky}m\) in case (II). Define

\[ f_1(\cdot,k):=\chi_1(k/k_1)\,f_1^I(\cdot,k)+\big(1-\chi_1(k/k_1)\big)f_1^{II}(\cdot,k). \]

For fixed \(k\) this is a linear combination of solutions of \((E_k)\), so it is a solution. (Solutions with the asymptotics \(e^{iky}e_1\) are unique only up to multiples of \(f_3\); this is irrelevant in the sequel.) For \(|k|\le2k_1\) and \(0\le y\le Y_1\) all derivatives of \(f_1^I\) with respect to \((y,k)\) are bounded, by the smooth dependence of solutions of linear ODEs on parameters. So (2.6) gives (2.2) for \(f_1-e^{iky}e_1=e^{iky}(m-e_1)\) and \(b\le1\) (powers of \(y\) that come from \(\partial_ke^{iky}\) are absorbed by \(e^{-y/2}\)), and (2.3). For \(b\ge2\) one uses \((E_k)\) as before. \(\square\)

### 2.2 The real distorted waves

**Lemma 2.2.** *There are \(\theta_\sigma=(p_\sigma,q_\sigma)\in C^\infty(\mathbb R_y\times\mathbb R_k;\mathbb R^2)\) and \(\delta_\sigma\in C^\infty(\mathbb R;\mathbb R)\), \(\sigma\in\{+,-\}\), with the following properties.*

1. *\(\theta_\sigma(\cdot,k)\) solves \((E_k)\) on \(\mathbb R\); it is even in \(y\) for \(\sigma=+\) and odd in \(y\) for \(\sigma=-\).*
2. *\(\theta_\sigma(y,-k)=-\theta_\sigma(y,k)\) and \(\delta_\sigma(-k)=-\delta_\sigma(k)\). In particular \(\theta_\sigma(\cdot,0)=0\), \(\delta_\sigma(0)=0\).*
3. *For \(y\ge0\)*
 \[ p_\sigma(y,k)=\sin(ky+\delta_\sigma(k))+r_\sigma(y,k),\qquad |\partial_k^a\partial_y^br_\sigma|+|\partial_k^a\partial_y^bq_\sigma|\le C_{ab}\langle k\rangle^{b-1}e^{-y/2}, \tag{2.7}\]
 *and \(r_\sigma(y,0)=q_\sigma(y,0)=0\).*
4. *\(e^{\pm i\delta_\sigma}\in\mathcal O_0\), and \(e^{2i\delta_\sigma}-\varepsilon_\sigma\in\mathcal O_{-1}\) with \(\varepsilon_+=-1\), \(\varepsilon_-=+1\).*

*Proof.* For a solution \(f\) on \([0,\infty)\) put \(\ell_+[f]:=f'(0)\in\mathbb C^2\), \(\ell_-[f]:=f(0)\in\mathbb C^2\). Since \(w\) is even, a solution \(f\) with \(\ell_\sigma[f]=0\) extends to a smooth solution on \(\mathbb R\), even for \(\sigma=+\), odd for \(\sigma=-\). Let

\[ \Delta_\sigma(k):=\det\big(\ell_\sigma[f_1(\cdot,k)],\ \ell_\sigma[f_3(\cdot,k)]\big). \]

*(a) \(\Delta_\sigma(k)\ne0\) for all \(k\in\mathbb R\).* Suppose \(\Delta_\sigma(k)=0\). Then there is \((\alpha,\beta)\in\mathbb C^2\setminus\{0\}\) such that \(f=\alpha f_1+\beta f_3\) has \(\ell_\sigma[f]=0\). We extend \(f=(p,q)\) to a solution on \(\mathbb R\) by parity.

Let \(k\ne0\). As \((E_k)\) has a real symmetric coefficient matrix, the Wronskian \(p\bar p'-p'\bar p+q\bar q'-q'\bar q\) is constant in \(y\). It is \(0\) at \(y=0\), and by (2.2) it tends to \(-2ik|\alpha|^2\) as \(y\to\infty\). So \(\alpha=0\), and \(f_3\), extended by parity, is a non-trivial real solution of \((E_k)\) in \(H^2(\mathbb R)\). By (1.7), \(a=p+q\), \(b=p-q\) satisfy \(L_-b=\lambda a\), \(L_+a=\lambda b\), \(\lambda=1+k^2\). Then \(L_-(ib)=i\lambda a\) and \(-L_+a=i\lambda(ib)\). This contradicts (S3) with \(\nu=i\lambda\).

Let \(k=0\). Then \(f\) is a bounded solution of \((E_0)\) on \(\mathbb R\), so \(f=0\) by (S4). Since \(f_1^1\to1\) and \(f_3\to0\) as \(y\to\infty\), \(\alpha=0\); then \(\beta=0\), because \(f_3\not\equiv0\). Contradiction.

*(b) Size of \(\Delta_\sigma\).* By (2.3), \(\Delta_+\in-ik\mu+\mathcal O_1\) and \(\Delta_-\in1+\mathcal O_{-1}\). With (a) and continuity, \(|\Delta_+|\ge c\langle k\rangle^2\), \(|\Delta_-|\ge c>0\) on \(\mathbb R\). Hence \(1/\Delta_+\in\mathcal O_{-2}\), \(1/\Delta_-\in\mathcal O_0\). By (2.1), \(\Delta_\sigma(-k)=\overline{\Delta_\sigma(k)}\).

*(c) The phases.* The function \(\mathsf s_\sigma:=\overline{\Delta_\sigma}/\Delta_\sigma\) is smooth, \(|\mathsf s_\sigma|=1\), \(\mathsf s_\sigma(-k)=\overline{\mathsf s_\sigma(k)}\), and \(\mathsf s_\sigma(0)=1\) as \(\Delta_\sigma(0)\) is real. So there is a unique smooth real function \(\delta_\sigma\) with \(\mathsf s_\sigma=e^{2i\delta_\sigma}\), \(\delta_\sigma(0)=0\), and it is odd. We have \(\mathsf s_\sigma\in\mathcal O_0\), so \(\delta_\sigma'=\mathsf s_\sigma'/(2i\mathsf s_\sigma)\in\mathcal O_0\) and \(e^{\pm i\delta_\sigma}\in\mathcal O_0\). Write \(\Delta_+=-ik\mu+\varrho\), \(\varrho\in\mathcal O_1\). Then \(\mathsf s_++1=(\overline{\Delta_+}+\Delta_+)/\Delta_+=2\,\mathrm{Re}\varrho/\Delta_+\in\mathcal O_{-1}\). Similarly \(\mathsf s_--1=(\overline{\Delta_-}-\Delta_-)/\Delta_-\in\mathcal O_{-1}\).

*(d) The waves.* On \([0,\infty)\) let

\[ \theta_\sigma:=\mathrm{Im}\big(e^{i\delta_\sigma}f_1\big)+c_\sigma f_3,\qquad c_\sigma:=\frac{e^{-i\delta_\sigma}\det\big(\ell_\sigma[f_1],\overline{\ell_\sigma[f_1]}\big)}{2i\,\Delta_\sigma}. \]

Put \(A_1=\ell_\sigma[f_1]\), \(A_3=\ell_\sigma[f_3]\in\mathbb R^2\), \(x=\ell_\sigma[\theta_\sigma]=\frac1{2i}(e^{i\delta_\sigma}A_1-e^{-i\delta_\sigma}\overline{A_1})+c_\sigma A_3\). Then \(\det(x,A_3)=\frac1{2i}(e^{i\delta_\sigma}\Delta_\sigma-e^{-i\delta_\sigma}\overline{\Delta_\sigma})=0\) and \(\det(A_1,x)=-\frac{1}{2i}e^{-i\delta_\sigma}\det(A_1,\overline{A_1})+c_\sigma\Delta_\sigma=0\). As \(A_1,A_3\) are linearly independent by (a), \(x=0\). So \(\mathrm{Im}(e^{i\delta_\sigma}A_1)=-c_\sigma A_3\) with \(A_3\in\mathbb R^2\setminus\{0\}\), which shows that \(c_\sigma\) is real; replacing \(k\) by \(-k\) changes the sign of the left-hand side and not \(A_3\), so \(c_\sigma\) is odd. By (2.3), \(\det(A_1,\overline{A_1})\in\mathcal O_1\) for \(\sigma=+\) and \(\in\mathcal O_{-1}\) for \(\sigma=-\); with (b), \(c_\sigma\in\mathcal O_{-1}\) in both cases.

Extend \(\theta_\sigma\) to \(\mathbb R_y\) by parity. It is smooth in \((y,k)\), since it solves \((E_k)\) with data at \(y=0\) that are smooth in \(k\). By (2.1) and the oddness of \(\delta_\sigma,c_\sigma\), \(\theta_\sigma\) is odd in \(k\). Finally \(\mathrm{Im}(e^{i\delta_\sigma}e^{iky})=\sin(ky+\delta_\sigma)\), so \((r_\sigma,q_\sigma)=\mathrm{Im}\big(e^{i\delta_\sigma}(f_1-e^{iky}e_1)\big)+c_\sigma f_3\), and (2.7) follows from (2.2). \(r_\sigma(y,0)=p_\sigma(y,0)-\sin\delta_\sigma(0)=0\). \(\square\)

### 2.3 The distorted Fourier transform

Let \(L^2_{odd}=\{g\in L^2(\mathbb R_k;\mathbb C):g(-k)=-g(k)\}\). For \(f\in C_c^\infty(\mathbb R;\mathbb C)\) and for \(h=(h_+,h_-)\) with \(h_\pm\in C_c^\infty(\mathbb R;\mathbb C)\) odd, define

\[ \mathcal F_\sigma[f](k):=\int_{\mathbb R}\big(f(y)\,p_\sigma(y,k)-\overline{f(y)}\,q_\sigma(y,k)\big)dy,\qquad \mathcal F:=(\mathcal F_+,\mathcal F_-), \tag{2.8}\]
\[ \mathcal G[h](y):=\frac1{2\pi}\sum_{\sigma=\pm}\int_{\mathbb R}\big(p_\sigma(y,k)\,h_\sigma(k)+q_\sigma(y,k)\,\overline{h_\sigma(k)}\big)dk . \tag{2.9}\]

Both maps are real-linear; \(\mathcal F_\sigma[f]\) is odd in \(k\).

**Proposition 2.3.**

1. *\(\mathcal F\) and \(\mathcal G\) extend to bounded operators \(L^2(\mathbb R)\to(L^2_{odd})^2\) and \((L^2_{odd})^2\to L^2(\mathbb R)\).*
2. *\(\mathcal F[Af]=-i(1+k^2)\mathcal F[f]\) for \(f\in H^2\). If \(\langle k\rangle^2h\in L^2\), then \(\mathcal G[h]\in H^2\) and \(A\,\mathcal G[h]=\mathcal G[-i(1+k^2)h]\).*
3. *\(\mathcal F\mathcal G=I\) on \((L^2_{odd})^2\).*
4. *\(P_0:=I-\mathcal G\mathcal F\) is a projection in \(L^2(\mathbb R;\mathbb C)\) with range \(N_0\). If \((n_j)_{j\le6}\) is a basis of \(N_0\), there is a unique basis \((m_j)_{j\le6}\) of \(N_0\) with \(\omega(n_i,m_j)=\delta_{ij}\), and*
 \[ P_0f=\sum_{j=1}^6\omega(f,m_j)\,n_j . \tag{2.10}\]

*Proof.* **1.** The even part \(f_+\) and the odd part \(f_-\) of \(f\) satisfy \(\mathcal F_\sigma[f]=\mathcal F_\sigma[f_\sigma]\), and by (2.7)

\[ \mathcal F_\sigma[f](k)=2\int_0^\infty f_\sigma(y)\sin(ky+\delta_\sigma(k))\,dy+2\int_0^\infty\big(f_\sigma r_\sigma-\overline{f_\sigma}q_\sigma\big)dy . \]

If \(g\) denotes \(f_\sigma\) on \((0,\infty)\), extended by \(0\), the first term is \(-i\big(e^{i\delta_\sigma(k)}\hat g(-k)-e^{-i\delta_\sigma(k)}\hat g(k)\big)\); it is bounded in \(L^2\) by Plancherel's theorem. The second term is a Hilbert–Schmidt operator between the real Hilbert spaces \(L^2(\mathbb R;\mathbb C)\), because it is an integral operator in \(f_\sigma\) and \(\overline{f_\sigma}\) with kernels \(|r_\sigma|+|q_\sigma|\le C\langle k\rangle^{-1}e^{-y/2}\) that are square integrable in \((y,k)\). The same argument applies to \(\mathcal G\).

**2.** For \(f\in C_c^\infty\) integrate by parts and use \((E_k)\):

\[ \int(Af\,p_\sigma-\overline{Af}\,q_\sigma)=i\int f\,(p_\sigma''-p_\sigma+9wp_\sigma+6wq_\sigma)+i\int\bar f\,(q_\sigma''-q_\sigma+9wq_\sigma+6wp_\sigma)
=-i(1+k^2)\int(fp_\sigma-\bar fq_\sigma). \]

By density and part 1 this holds for \(f\in H^2\). If \(h\) is odd and in \(C_c^\infty\), then on \(y>0\) the leading part of \(\mathcal G[h]\) is \(\frac1{2\pi}\sum_\sigma\int\sin(ky+\delta_\sigma)h_\sigma dk\), a Schwartz function of \(y\), and the remainder is \(O(e^{-y/2})\) with all derivatives; since \(\theta_\sigma\) is smooth on \(\mathbb R_y\), \(\mathcal G[h]\in H^\infty(\mathbb R)\), and (1.6) under the integral gives \(A\mathcal G[h]=\mathcal G[-i(1+k^2)h]\). For general \(h\) approximate in the norm \(\|\langle k\rangle^2h\|_{L^2}\) and use \(\|f''\|_{L^2}\le\|Af\|_{L^2}+C\|f\|_{L^2}\).

**3.** \(\mathcal F_{\sigma'}\mathcal G[h]\) does not contain \(h_\sigma\) for \(\sigma\ne\sigma'\), by parity. Fix \(\sigma\) and drop it from the notation. Let \(h\in C_c^\infty((0,\infty))\), extended to an odd function; such \(h\) are dense in \(L^2_{odd}\). Then \(\mathcal G[h]=\frac1\pi\int_0^\infty(ph+q\bar h)dk\), and for \(\tilde k>0\), writing \(\tilde p=p(y,\tilde k)\) etc.,

\[ \mathcal F\mathcal G[h](\tilde k)=\lim_{X\to\infty}\frac1\pi\int_0^\infty\Big[h(k)J_X(k,\tilde k)+\overline{h(k)}J_X'(k,\tilde k)\Big]dk,\quad
 J_X=\int_{-X}^X(p\tilde p-q\tilde q)dy,\quad J'_X=\int_{-X}^X(q\tilde p-p\tilde q)dy . \]

From \((E_k)\) and \((E_{\tilde k})\):

\[ \partial_y\big[p\tilde p'-p'\tilde p+q\tilde q'-q'\tilde q\big]=(k^2-\tilde k^2)(p\tilde p-q\tilde q),\qquad
 \partial_y\big[p'\tilde q-p\tilde q'+q'\tilde p-q\tilde p'\big]=(k^2+\tilde k^2+2)(q\tilde p-p\tilde q). \]

The brackets are odd in \(y\). So \((k^2+\tilde k^2+2)J'_X=2[p'\tilde q-p\tilde q'+q'\tilde p-q\tilde p'](X)=O(e^{-X/2})\), uniformly for \(k,\tilde k\) in compact sets: this part does not contribute. Next, \((k^2-\tilde k^2)J_X=2B(k,\tilde k)\), \(B=[p\tilde p'-p'\tilde p+q\tilde q'-q'\tilde q](X)\). Let \(B_0\) be the same expression with \(p,\tilde p\) replaced by \(\mathfrak s=\sin(kX+\delta(k))\), \(\tilde{\mathfrak s}\) and with \(q,\tilde q\) replaced by \(0\). Then \(B-B_0\) vanishes for \(k=\tilde k\), and \(\partial_k(B-B_0)=O(Xe^{-X/2})\) by (2.7), so \((B-B_0)/(k-\tilde k)=O(Xe^{-X/2})\) uniformly on compact subsets of \((0,\infty)^2\). With \(\alpha=kX+\delta(k)\), \(\tilde\alpha=\tilde kX+\delta(\tilde k)\),

\[ B_0=\tilde k\sin\alpha\cos\tilde\alpha-k\cos\alpha\sin\tilde\alpha=\tfrac12(\tilde k-k)\sin(\alpha+\tilde\alpha)+\tfrac12(k+\tilde k)\sin(\alpha-\tilde\alpha), \]
\[ J_X(k,\tilde k)=\frac{\sin(\alpha-\tilde\alpha)}{k-\tilde k}-\frac{\sin(\alpha+\tilde\alpha)}{k+\tilde k}+O(Xe^{-X/2}). \]

The second term gives \(0\) in the limit by the Riemann–Lebesgue lemma. In the first term write \(\delta(k)-\delta(\tilde k)=(k-\tilde k)d(k,\tilde k)\) with \(d\) smooth; then

\[ \frac{\sin(\alpha-\tilde\alpha)}{k-\tilde k}=\frac{\sin((k-\tilde k)X)}{k-\tilde k}\cos((k-\tilde k)d)+\cos((k-\tilde k)X)\,\frac{\sin((k-\tilde k)d)}{k-\tilde k}. \]

The last term again gives \(0\), and the first one is the Dirichlet kernel times a smooth function which is \(1\) at \(k=\tilde k\): the limit is \(\pi h(\tilde k)\). So \(\mathcal F\mathcal G[h]=h\) on \((0,\infty)\), and everywhere by oddness; by density and part 1, \(\mathcal F\mathcal G=I\).

**4.** By part 3, \(P_0^2=P_0\).

*(a) \(P_0\) is a Hilbert–Schmidt operator on the real Hilbert space \(L^2(\mathbb R;\mathbb C)\).* It is enough to consider functions of parity \(\sigma\), which we identify with their restrictions to \((0,\infty)\); odd functions of \(k\) are also identified with their restrictions to \((0,\infty)\). Then \(\mathcal F_\sigma=\mathsf S+\mathsf R\), \(\mathcal G|_{h_\sigma}=\mathsf S'+\mathsf R'\) with

\[ \mathsf Sf(k)=2\int_0^\infty f(y)\sin(ky+\delta_\sigma(k))dy,\qquad \mathsf S'h(y)=\frac1\pi\int_0^\infty\sin(ky+\delta_\sigma(k))h(k)dk, \]

bounded operators, and \(\mathsf R,\mathsf R'\) Hilbert–Schmidt, by part 1. So \(\mathcal G\mathcal F-\mathsf S'\mathsf S\) is Hilbert–Schmidt. For \(f\in C_c^\infty((0,\infty))\), \(x>0\), and since \(\delta_\sigma\) is odd,

\[ \mathsf S'\mathsf Sf(x)=\frac1\pi\int_0^\infty\!\!dk\int_0^\infty\!\! f(y)\big[\cos k(x-y)-\cos(k(x+y)+2\delta_\sigma)\big]dy
=\frac1{2\pi}\int_{\mathbb R}dk\int_0^\infty\!\! f(y)\big[e^{ik(x-y)}-\mathsf s_\sigma(k)e^{ik(x+y)}\big]dy . \]

The first term is \(f(x)\). In the second write \(\mathsf s_\sigma=\varepsilon_\sigma+(\mathsf s_\sigma-\varepsilon_\sigma)\); the constant \(\varepsilon_\sigma\) contributes \(\varepsilon_\sigma f(-x)=0\). So

\[ \mathsf S'\mathsf Sf(x)=f(x)-\int_0^\infty\mathfrak h_\sigma(x+y)f(y)dy,\qquad \mathfrak h_\sigma(z)=\frac1{2\pi}\int_{\mathbb R}e^{ikz}(\mathsf s_\sigma(k)-\varepsilon_\sigma)dk . \]

By Lemma 2.2(4), \(\mathsf s_\sigma-\varepsilon_\sigma\in\mathcal O_{-1}\subset H^1(\mathbb R)\), so \(\mathfrak h_\sigma\) and \(z\mathfrak h_\sigma\) are in \(L^2\), and \(\int_0^\infty\!\int_0^\infty|\mathfrak h_\sigma(x+y)|^2dxdy=\int_0^\infty z|\mathfrak h_\sigma(z)|^2dz<\infty\). Hence \(I-\mathsf S'\mathsf S\), and with it \(P_0=I-\mathcal G\mathcal F\), is Hilbert–Schmidt.

*(b) \(\mathrm{Ran}P_0\subset N_0\).* A compact projection has finite-dimensional range. If \(f\in H^2\), then \((1+k^2)\mathcal F[f]=i\mathcal F[Af]\in L^2\), so \(P_0f\in H^2\) and \(AP_0f=P_0Af\) by part 2. Since \(P_0(H^2)\) is dense in the finite-dimensional space \(\mathrm{Ran}P_0\), it is equal to it: \(\mathrm{Ran}P_0\subset H^2\), and \(A\) maps \(\mathrm{Ran}P_0\) into itself. So \(f''=-iAf+f-9wf-6w\bar f\) for \(f\in\mathrm{Ran}P_0\), and induction gives \(\mathrm{Ran}P_0\subset H^{2j}\) for all \(j\). Let \(\nu\in\mathbb C\) be an eigenvalue of (the complexification of) the real-linear map \(A|_{\mathrm{Ran}P_0}\). Identifying \(a+ib\) (\(a,b\) real) with the pair \((a,b)\), the complexification consists of pairs of complex functions, and by (1.4) an eigenvector is a pair \((a,b)\ne0\), \(a,b\in H^2(\mathbb R;\mathbb C)\), with \(L_-b=\nu a\), \(-L_+a=\nu b\). By (S3) \(\nu=0\). So \(A|_{\mathrm{Ran}P_0}\) is nilpotent and \(\mathrm{Ran}P_0\subset\bigcup_j\ker A^j=N_0\).

*(c) \(N_0\subset\mathrm{Ran}P_0\).* For \(n\in N_0\), \((-i(1+k^2))^4\mathcal F[n]=\mathcal F[A^4n]=0\), so \(\mathcal F[n]=0\) and \(P_0n=n\).

*(d) Formula (2.10).* Let \(n\in N_0\) and \(h\) odd, \(h\in C_c^\infty\). With \(h'=(1+k^2)^{-4}h\) (note \((-i)^4=1\)) we have \(\mathcal G[h]=A^4\mathcal G[h']\), so by (1.5) \(\omega(\mathcal G[h],n)=\omega(\mathcal G[h'],A^4n)=0\). By density \(\omega(\mathrm{Ran}\,\mathcal G,N_0)=0\). Since \(L^2=N_0\oplus\mathrm{Ran}\,\mathcal G\) and \(\omega\) is non-degenerate on \(L^2\), \(\omega\) is non-degenerate on \(N_0\times N_0\). This gives the basis \((m_j)\), and (2.10) holds for \(f\in N_0\) and for \(f\in\mathrm{Ran}\,\mathcal G\). \(\square\)

### 2.4 The space \(X_N\) and the transform

**Lemma 2.4.** *Let \(M\ge1\) be an integer and define \(X_M\) by (0.6) with \(M\) in place of \(N\).*

*(a) \(\sum_{b=0}^M\|\langle x\rangle^{M-b}\partial_x^bf\|_{L^2}\le C\big(\|f\|_{H^M}+\|\langle x\rangle^Mf\|_{L^2}\big)\) for \(f\in X_M\); so both sides are norms equivalent to \(\|f\|_{X_M}\). \(C_c^\infty(\mathbb R)\) is dense in \(X_M\). The Fourier transform is an isomorphism of \(X_M\). If \(f\in X_M\), \(g\in\mathcal O_0\), then \(\|gf\|_{X_M}\le C\|f\|_{X_M}\).*

*(b) \(\|fg\|_{X_M}\le C\|f\|_{X_M}\|g\|_{X_M}\).*

*(c) For \(|s|\le1\) the operators \(e^{isx^2}\) and \(e^{is\partial_x^2}\) are bounded in \(X_M\), uniformly in \(s\), and strongly continuous in \(s\).*

*Proof.* (a) Let \(f\in C_c^\infty\), \(A_b:=\|\langle x\rangle^{M-b}\partial^bf\|_{L^2}\). For \(1\le b\le M-1\) one integration by parts gives

\[ A_b^2=-\int\langle x\rangle^{2M-2b}\,\partial^{b-1}f\,\overline{\partial^{b+1}f}-\int\big(\langle x\rangle^{2M-2b}\big)'\,\partial^{b-1}f\,\overline{\partial^bf}\ \le\ A_{b-1}A_{b+1}+C A_{b-1}A_b . \]

Hence \(A_b\le\epsilon A_{b+1}+C_\epsilon A_{b-1}\) for every \(\epsilon>0\). By induction on \(b=1,\dots,M-1\) this implies \(A_b\le\epsilon A_{b+1}+C_\epsilon'A_0\) for every \(\epsilon>0\) (insert \(A_{b-1}\le\epsilon'A_b+C_{\epsilon'}'A_0\) and absorb \(A_b\)). So \(A_{M-1}\le A_M+CA_0\), \(A_{M-2}\le A_{M-1}+CA_0\), and so on: \(\sum_bA_b\le C(A_0+A_M)\). Mollification and the cut-offs \(\chi_1(x/R)\) show that \(C_c^\infty\) is dense in \(X_M\) for the norm \(\|f\|_{H^M}+\|\langle x\rangle^Mf\|_{L^2}\), so the inequality holds in \(X_M\). The Fourier transform exchanges \(\|f\|_{H^M}\) and \(\|\langle x\rangle^Mf\|_{L^2}\) up to constants. The last statement is clear.

(b) \(H^M\) is an algebra, \(H^M\subset L^\infty\), and \(\|\langle x\rangle^Mfg\|_{L^2}\le\|f\|_{L^\infty}\|\langle x\rangle^Mg\|_{L^2}\).

(c) \(\partial^b(e^{isx^2}f)=e^{isx^2}\sum_{i\le b}P_{b,i}(s,x)\partial^{b-i}f\) with polynomials \(P_{b,i}\) of degree \(\le i\) in \(x\) and coefficients bounded for \(|s|\le1\). With (a) this gives the uniform bound; the strong continuity is clear on \(C_c^\infty\), and follows in general by density. For \(e^{is\partial_x^2}\) use the Fourier transform. \(\square\)

Let \(\mathbb H\) be the real Banach space of all pairs \(h=(h_+,h_-)\) of **odd** functions \(h_\pm\in X_N(\mathbb R_k)\), \(\|h\|_{X_N}:=\|h_+\|_{X_N}+\|h_-\|_{X_N}\).

**Lemma 2.5.** *(a) For even \(m\), \(0\le m\le N\): \(\|\langle k\rangle^m\mathcal F[f]\|_{L^2}\le C\|f\|_{H^m}\) and \(\|\mathcal G[h]\|_{H^m}\le C\|\langle k\rangle^mh\|_{L^2}\).*

*(b) For \(0\le b\le N\): \(\|\partial_k^b\mathcal F[f]\|_{L^2}\le C\|\langle y\rangle^bf\|_{L^2}\) and \(\|\langle y\rangle^b\mathcal G[h]\|_{L^2}\le C\|h\|_{H^b}\).*

*(c) The operators \(\mathcal F:X_N\to\mathbb H\), \(\mathcal G:\mathbb H\to X_N\), \(P_0:X_N\to N_0\) are bounded; \(\mathcal F\mathcal G=I\) on \(\mathbb H\), \(\mathcal G\mathcal F=I-P_0\) on \(X_N\).*

*Proof.* (a) By Proposition 2.3(2), \((-i(1+k^2))^{m/2}\mathcal F[f]=\mathcal F[A^{m/2}f]\), and \(\|A^{m/2}f\|_{L^2}\le C\|f\|_{H^m}\). For \(\mathcal G\) use induction on \(m\): the case \(m=0\) is Proposition 2.3(1). If the statement holds for \(m-2\) and \(\langle k\rangle^mh\in L^2\), then \(g:=\mathcal G[h]\) and \(Ag=\mathcal G[-i(1+k^2)h]\) are in \(H^{m-2}\) with norm \(\le C\|\langle k\rangle^mh\|_{L^2}\), and so is \(g''=-iAg+g-9wg-6w\bar g\).

(b) By density let \(f\in C_c^\infty\). By the proof of Proposition 2.3(1), with \(g=1_{(0,\infty)}f_\sigma\),

\[ \mathcal F_\sigma[f](k)=-i\big(e^{i\delta_\sigma(k)}\hat g(-k)-e^{-i\delta_\sigma(k)}\hat g(k)\big)+2\int_0^\infty(f_\sigma r_\sigma-\overline{f_\sigma}q_\sigma)dy . \]

Here \(e^{\pm i\delta_\sigma}\in\mathcal O_0\) and \(\partial_k^j\hat g\) is the transform of \((-iy)^jg\); the kernels \(\partial_k^br_\sigma,\partial_k^bq_\sigma=O(\langle k\rangle^{-1}e^{-y/2})\) are square integrable. For \(\mathcal G\), let \(h_\sigma\in C_c^\infty\) be odd. On \(y>0\) (the case \(y<0\) is the same up to signs)

\[ y^b\int\sin(ky+\delta_\sigma)h_\sigma dk=\frac1{2i}\sum_\pm\pm(\pm i)^b\int e^{\pm iky}\,\partial_k^b\big(e^{\pm i\delta_\sigma}h_\sigma\big)dk,\qquad
 \Big|\int(r_\sigma h_\sigma+q_\sigma\overline{h_\sigma})dk\Big|\le Ce^{-y/2}\|h_\sigma\|_{L^2}, \]

and Plancherel's theorem gives the claim.

(c) This follows from (a) with \(m=N\) (this is the reason why we take \(N\) even), (b) with \(b=0,N\), Lemma 2.4(a) and Proposition 2.3. \(\square\)

### 2.5 The norms \(\mathcal B_T\)

For \(T\ge1\) let

\[ \omega_T(k):=\frac{(k^2+T^{-1})^{1/2}}{1+k^2},\qquad \|h\|_{\mathcal B_T}:=\sum_{b=0}^N\big\|\omega_T^{-(N-b)}\,\partial_k^bh\big\|_{L^2(\mathbb R)} , \tag{2.11}\]

and for pairs, \(\|h\|_{\mathcal B_T}=\|h_+\|_{\mathcal B_T}+\|h_-\|_{\mathcal B_T}\). Elementary properties of \(\omega=\omega_T\):

\[ \langle k\rangle\le\omega_T^{-1}\le\min\big(T^{1/2},|k|^{-1}\big)+|k|,\qquad |\omega_T'|\le1,\qquad |(\omega_T^{-1})'|\le2T . \tag{2.12}\]

(With \(\epsilon=1/T\le1\): \((\omega^{-1})'=k(k^2+\epsilon)^{-3/2}(k^2+2\epsilon-1)\), \(-(k^2+\epsilon)\epsilon^{-1}\le k^2+2\epsilon-1\le2(k^2+\epsilon)\), which gives the last bound; and \(\omega'=-\omega^2(\omega^{-1})'=-k(k^2+\epsilon)^{-1/2}(1+k^2)^{-2}(k^2+2\epsilon-1)\) with \(|k^2+2\epsilon-1|\le1+k^2\).)

From (2.12) and Lemma 2.4(a), for \(h\in X_N\)

\[ C^{-1}\|h\|_{X_N}\le\|h\|_{\mathcal B_T}\le C\,T^{N/2}\|h\|_{X_N} . \tag{2.13}\]

**Lemma 2.6.** *The constants below do not depend on \(T\ge1\); \(h\) and \(u_1,\dots,u_5\) denote arbitrary functions in \(X_N\).*

* **(B1)** *\(\|h\|_{\mathcal B_T}\) is a non-decreasing function of \(T\).*
* **(B2)** *Let \(h\in X_N\). Then \(\sup_{T\ge1}\|h\|_{\mathcal B_T}<\infty\) if and only if \(\partial_k^jh(0)=0\) for \(0\le j\le N-1\). In this case \(\sup_T\|h\|_{\mathcal B_T}\le C\|h\|_{X_N}\).*
* **(B3)** *\(|\partial_k^bh(k)|\le C\,\omega_T(k)^{N-b-1/2}\,\|h\|_{\mathcal B_T}\) for \(0\le b\le N-1\), \(k\in\mathbb R\).*
* **(B4)** *If \(g\in\mathcal O_0\), then \(\|gh\|_{\mathcal B_T}\le C_g\|h\|_{\mathcal B_T}\). The reflection \(h\mapsto h(-\cdot)\) and the complex conjugation are isometries for \(\|\cdot\|_{\mathcal B_T}\).*
* **(B5)** *\(\|e^{is\partial_k^2}h\|_{\mathcal B_T}\le C\|h\|_{\mathcal B_T}\) for \(|s|\le1/T\).*
* **(B6)** *Let \(a\in C^\infty(\mathbb R;[0,1])\), \(a=0\) on \((-\infty,1]\), \(a=1\) on \([2,\infty)\); let \(\tau\ge1\), \(T=\langle\tau\rangle\), \(\tilde a(k):=a(2\tau k)\). Then \(\|\tilde a\,u_1u_2u_3u_4u_5\|_{\mathcal B_T}\le C\prod_{j=1}^5\|u_j\|_{\mathcal B_T}\).*
* **(B7)** *\(\|e^{isk^2}h\|_{\mathcal B_T}\le C\,T^N\|h\|_{X_N}\) for \(|s|\le T\).*

*Proof.* (B1): \(\omega_T\) is decreasing in \(T\).

(B2): Let \(\partial^jh(0)=0\) for \(j<N\). Hardy's inequality \(\||k|^{-m}g\|_{L^2}\le\frac2{2m-1}\||k|^{-m+1}g'\|_{L^2}\) (\(m\ge1\), \(g(0)=0\), \(g\) locally absolutely continuous), applied \(N-b\) times, gives \(\||k|^{-(N-b)}\partial^bh\|_{L^2}\le C\|\partial^Nh\|_{L^2}\). By (2.12) \(\omega_T^{-(N-b)}\le C(|k|^{-(N-b)}+|k|^{N-b})\), so \(\|h\|_{\mathcal B_T}\le C\|h\|_{X_N}\). Conversely, let \(\sup_T\|h\|_{\mathcal B_T}<\infty\), \(j\le N-1\). As \(\omega_T^{-1}\uparrow(1+k^2)/|k|\) for \(T\uparrow\infty\), monotone convergence gives \(|k|^{-(N-j)}\partial^jh\in L^2\). Since \(\partial^jh\) is continuous and \(N-j\ge1\), \(\partial^jh(0)=0\).

(B3): Let \(k_0\in\mathbb R\), \(\omega:=\omega_T(k_0)\), \(I=[k_0-\frac\omega2,k_0+\frac\omega2]\). By (2.12) \(\frac\omega2\le\omega_T\le\frac{3\omega}2\) on \(I\). With \(\sup_I|g|\le|I|^{-1/2}\|g\|_{L^2(I)}+|I|^{1/2}\|g'\|_{L^2(I)}\) for \(g=\partial^bh\),

\[ |\partial^bh(k_0)|\le C\big(\omega^{-1/2}\omega^{N-b}+\omega^{1/2}\omega^{N-b-1}\big)\|h\|_{\mathcal B_T}. \]

(B4) follows from Leibniz' rule and \(\omega_T\le1\); \(\omega_T\) is even.

(B5): By (2.13), Lemma 2.4 and density we may assume that \(h\) is a Schwartz function. Let \(n\ge1\), \(u=e^{is\partial^2}g\), \(g\) Schwartz. Then

\[ \frac{d}{ds}\|\omega_T^{-n}u\|_{L^2}^2=2\,\mathrm{Re}\int\omega_T^{-2n}\,i u''\,\bar u=2\,\mathrm{Im}\int(\omega_T^{-2n})'\,u'\,\bar u,\qquad |(\omega_T^{-2n})'|\le4nT\,\omega_T^{-2n+1}, \]

so \(\big|\frac d{ds}\|\omega_T^{-n}u\|_{L^2}\big|\le4nT\|\omega_T^{-(n-1)}u'\|_{L^2}\). For \(|s|\le1/T\), \(n=N-b\), \(g=\partial^bh\) this gives

\[ \sup_{|s|\le1/T}\|\omega_T^{-(N-b)}e^{is\partial^2}\partial^bh\|_{L^2}\le\|\omega_T^{-(N-b)}\partial^bh\|_{L^2}+4N\sup_{|s|\le1/T}\|\omega_T^{-(N-b-1)}e^{is\partial^2}\partial^{b+1}h\|_{L^2} . \]

Start with \(b=N\), where \(e^{is\partial^2}\) is an isometry, and go down to \(b=0\).

(B6): \(\partial^b(\tilde a\prod u_j)\), \(0\le b\le N\), is a linear combination of terms \(\tilde a^{(i)}\prod_j\partial^{b_j}u_j\), \(i+\sum b_j=b\).

*Terms with \(i=0\).* Let \(b_5\) be the largest of the \(b_j\). Then \(b_j\le N/2\le N-1\) for \(j\le4\), and by (B3)

\[ \omega_T^{-(N-b)}\prod_{j\le4}|\partial^{b_j}u_j|\,|\partial^{b_5}u_5|\le C\omega_T^{E}\,\omega_T^{-(N-b_5)}|\partial^{b_5}u_5|\prod_{j\le4}\|u_j\|_{\mathcal B_T},\quad E=-(N-b)+\sum_{j\le4}\big(N-b_j-\tfrac12\big)+(N-b_5)=4N-2\ge0 . \]

As \(\omega_T\le1\), the \(L^2\) norm is \(\le C\prod_j\|u_j\|_{\mathcal B_T}\).

*Terms with \(i\ge1\).* \(\tilde a^{(i)}\) is supported in \(\frac1{2\tau}\le k\le\frac1\tau\) and is \(O(\tau^i)\). There \(cT^{-1/2}\le\omega_T\le CT^{-1/2}\). All \(b_j\le b-i\le N-1\), so by (B3) the \(L^2\) norm of \(\omega_T^{-(N-b)}\tilde a^{(i)}\prod_j\partial^{b_j}u_j\) is at most

\[ C\,T^{i}\,T^{(N-b)/2}\,T^{-\frac12\left(5N-(b-i)-\frac52\right)}\,\tau^{-1/2}\prod_j\|u_j\|_{\mathcal B_T}\le C\,T^{\frac12\left(i-4N+\frac32\right)}\prod_j\|u_j\|_{\mathcal B_T}\le C\prod_j\|u_j\|_{\mathcal B_T}. \]

(B7): \(\partial^b(e^{isk^2}h)=e^{isk^2}\sum_{i\le b}P_i\,\partial^{b-i}h\) with \(|P_i|\le CT^i\langle k\rangle^i\) for \(|s|\le T\). Since \(\omega_T^{-(N-b)}\le C(T^{(N-b)/2}+|k|^{N-b})\), the norm is \(\le C\sum_{i\le b\le N}T^{i+(N-b)/2}\|\langle k\rangle^{i+N-b}\partial^{b-i}h\|_{L^2}\le CT^N\|h\|_{X_N}\), because \((i+N-b)+(b-i)=N\). \(\square\)

### 2.6 Profiles

Fix a norm \(|\cdot|\) on \(N_0\). For \(z=(h,n)\in\mathbb H\times N_0\) and \(\tau\ge0\), \(T:=\langle\tau\rangle\), put

\[ \eta_\tau[z]:=\mathcal G\big[e^{-i\tau(1+k^2)}h\big]+n, \tag{2.14}\]
\[ |z|_\tau:=\|h\|_{\mathcal B_T}+T^{\kappa}|n|,\qquad \kappa=\tfrac N2+\tfrac34 . \tag{2.15}\]

(\(h\in X_N\) is integrable, so (2.9) is an absolutely convergent integral.) For a function \(f\) on \(\mathbb R\) and \(\varsigma\in\{+,-\}\) let \(f^\varsigma(y):=f(\varsigma y)\), \(y>0\). Let \(\varepsilon_{+\varsigma}:=1\) and \(\varepsilon_{-\varsigma}:=\varsigma1=\pm1\), so \(p_\sigma(\varsigma y,k)=\varepsilon_{\sigma\varsigma}p_\sigma(y,k)\), and the same for \(q_\sigma\).

**Lemma 2.7.** *Let \(\tau>0\), \(z=(h,n)\in\mathbb H\times N_0\), \(\eta=\eta_\tau[z]\). For \(y>0\), \(\varsigma=\pm\),*

\[ \eta^\varsigma=e^{-i\tau}\zeta^\varsigma+\rho^\varsigma,\qquad
 \zeta^\varsigma(y)=\frac1{2\pi i}\int_{\mathbb R}e^{iky-i\tau k^2}H^\varsigma(k)\,dk,\qquad H^\varsigma:=e^{i\delta_+}h_++\varsigma\,e^{i\delta_-}h_-\in X_N, \tag{2.16}\]
\[ \rho^\varsigma=\frac1{2\pi}\sum_{\sigma=\pm}\varepsilon_{\sigma\varsigma}\int_{\mathbb R}\Big(r_\sigma e^{-i\tau(1+k^2)}h_\sigma+q_\sigma e^{i\tau(1+k^2)}\overline{h_\sigma}\Big)dk+n^\varsigma . \tag{2.17}\]

*The formula in (2.16) defines \(\zeta^\varsigma\) on all of \(\mathbb R\): \(\zeta^\varsigma=e^{i\tau\partial_y^2}\zeta_0^\varsigma\) with \(\widehat{\zeta_0^\varsigma}=-iH^\varsigma\). Moreover*

\[ \zeta^\varsigma(y)=(4\pi\tau)^{-1/2}e^{-3\pi i/4}\,e^{iy^2/4\tau}\,\Big(e^{-\frac i{4\tau}\partial_k^2}H^\varsigma\Big)\Big(\frac y{2\tau}\Big),\qquad y\in\mathbb R, \tag{2.18}\]

*and if \(G(y)=e^{iy^2/4\tau}\,b(y/2\tau)\) with \(b\in X_1(\mathbb R)\), then*

\[ e^{i\tau k^2}\,\widehat G(k)=2(\pi\tau)^{1/2}e^{i\pi/4}\Big(e^{\frac i{4\tau}\partial_k^2}b\Big)(k) . \tag{2.19}\]

*Proof.* Insert (2.7) into (2.9). In \(\int\sin(ky+\delta_\sigma)e^{-i\tau(1+k^2)}h_\sigma dk\) write \(\sin\) as a difference of exponentials and replace \(k\) by \(-k\) in the second one; as \(\delta_\sigma\) and \(h_\sigma\) are odd, both terms are equal, and the integral is \(\frac1i\int e^{iky}e^{-i\tau(1+k^2)}e^{i\delta_\sigma}h_\sigma dk\). This gives (2.16), (2.17). For (2.18) and (2.19) recall that \((e^{is\partial_k^2}g)(k)=(4\pi|s|)^{-1/2}e^{\mp i\pi/4}\int e^{i(k-l)^2/4s}g(l)dl\) for \(\pm s>0\). Since \(iky-i\tau k^2=\frac{iy^2}{4\tau}-i\tau(k-\frac y{2\tau})^2\), the choice \(s=-\frac1{4\tau}\) gives \(\int e^{iky-i\tau k^2}H\,dk=(\pi/\tau)^{1/2}e^{-i\pi/4}e^{iy^2/4\tau}(e^{-\frac i{4\tau}\partial^2}H)(\frac y{2\tau})\), and this is (2.18). Since \(\tau k^2-ky+\frac{y^2}{4\tau}=\tau(\frac y{2\tau}-k)^2\), \(e^{i\tau k^2}\widehat G(k)=2\tau\int e^{i\tau(l-k)^2}b(l)dl\), and \(s=\frac1{4\tau}\) gives (2.19). \(\square\)

We note a consequence of (2.18) for \(g\in L^2(\mathbb R)\) (take \(H=i\hat g\)):

\[ e^{i\tau\partial_y^2}g(y)=(4\pi\tau)^{-1/2}e^{-i\pi/4}e^{iy^2/4\tau}\Big(e^{-\frac i{4\tau}\partial_k^2}\hat g\Big)\Big(\frac y{2\tau}\Big),\qquad
 \lim_{\tau\to\infty}\|e^{i\tau\partial_y^2}g\|_{L^2(0,\infty)}=(2\pi)^{-1/2}\|\hat g\|_{L^2(0,\infty)} . \tag{2.20}\]

### 2.7 Local decay

**Lemma 2.8.** *Let \(K:[0,\infty)\times\mathbb R\to\mathbb C\) be smooth and bounded, \(|K|\le C_K\), and let \(c_0>0\) be such that*

* *(K1) \(K(y,0)=0\) for all \(y\), and \(|\partial_k^a\partial_y^\ell K(y,k)|\le C_Ke^{-c_0y}\) for \(y\ge0\), \(|k|\le2\), \(0\le a,\ell\le N\);*
* *(K2) for \(0\le a,\ell\le N\) and every measurable \(m\) with \(|m(k)|\le|k|^{-N}1_{\{|k|\ge1\}}\), the integral operator with kernel \(m(k)\,\partial_k^a\partial_y^\ell K(y,k)\) maps \(L^2(\mathbb R_k)\) to \(L^2((0,\infty)_y)\) with norm \(\le C_K\).*

*Then for \(\tau\ge1\), \(T=\langle\tau\rangle\), \(g\in X_N\), and for both signs*

\[ \Big\|\int_{\mathbb R}K(\cdot,k)\,e^{\mp i\tau k^2}g(k)\,dk\Big\|_{H^N(0,\infty)}\le C(N,c_0)\,C_K\,T^{-\kappa}\,\|g\|_{\mathcal B_T}. \tag{2.21}\]

*Proof.* Suppose that (2.21) holds for all functions in \(C_c^\infty(\mathbb R)\), and let \(g\in X_N\). By Lemma 2.4(a) there are \(g_j\in C_c^\infty(\mathbb R)\) with \(g_j\to g\) in \(X_N\). Then \(g_j\to g\) in \(L^1\), so the integrals converge uniformly in \(y\); by (2.21) for \(g_j-g_l\) and (2.13) they also form a Cauchy sequence in \(H^N(0,\infty)\), and (2.21) follows for \(g\). So let \(g\in C_c^\infty(\mathbb R)\); then we may differentiate under the integral. Let \(\ell\le N\) and split \(1=\varphi_{I}+\varphi_{II}+\varphi_{III}\),

\[ \varphi_I=\chi_1(T^{1/2}k),\quad \varphi_{II}=\chi_1(k)-\chi_1(T^{1/2}k),\quad \varphi_{III}=1-\chi_1(k), \]

with supports in \(|k|\le2T^{-1/2}\), \(T^{-1/2}\le|k|\le2\), \(|k|\ge1\) respectively.

*Region I.* By (K1), \(\partial_y^\ell K(y,0)=0\) and \(|\partial_y^\ell K(y,k)|\le C_K|k|e^{-c_0y}\) for \(|k|\le2\). As \(\omega_T\le(5/T)^{1/2}\) on the support of \(\varphi_I\),

\[ \Big|\int\partial_y^\ell K\,\varphi_Ie^{\mp i\tau k^2}g\,dk\Big|\le C_Ke^{-c_0y}\Big(\int_{|k|\le2T^{-1/2}}k^2\omega_T^{2N}dk\Big)^{1/2}\|\omega_T^{-N}g\|_{L^2}\le CC_Ke^{-c_0y}\,T^{-\frac34-\frac N2}\|g\|_{\mathcal B_T}. \]

*Integration by parts.* If \(\Phi\in C_c^\infty(\mathbb R\setminus\{0\})\), then \(\int e^{\mp i\tau k^2}\Phi\,dk=\int e^{\mp i\tau k^2}\mathsf L^N\Phi\,dk\), \(\mathsf L\Phi=\pm\frac1{2i\tau}\partial_k(\Phi/k)\), and by induction \(\mathsf L^N\Phi=\tau^{-N}\sum_{j=0}^Nc_j\,k^{-2N+j}\,\partial_k^j\Phi\) with constants \(c_j\).

*Region II.* Let \(\Phi=\partial_y^\ell K\,\varphi_{II}\,g\). On the support of \(\varphi_{II}\), \(|\partial_k^j\varphi_{II}|\le C|k|^{-j}\) and \(|\partial_k^j\partial_y^\ell K|\le CC_Ke^{-c_0y}|k|^{1-j}\), \(0\le j\le N\) (for \(j=0\) as above, for \(j\ge1\) because \(|k|\le2\)). So the coefficient of \(\partial_k^bg\) in \(\mathsf L^N\Phi\) is at most \(CC_K\tau^{-N}e^{-c_0y}|k|^{-2N+j}|k|^{1-(j-b)}=CC_K\tau^{-N}e^{-c_0y}|k|^{1-2N+b}\). Since \(\omega_T\le\sqrt2|k|\) for \(|k|\ge T^{-1/2}\),

\[ \Big|\int e^{\mp i\tau k^2}\Phi dk\Big|\le CC_K\tau^{-N}e^{-c_0y}\sum_{b\le N}\Big(\int_{T^{-1/2}\le|k|\le2}|k|^{2-4N+2b}\omega_T^{2(N-b)}dk\Big)^{1/2}\|\omega_T^{-(N-b)}\partial^bg\|_{L^2} \]
\[ \le CC_K\,T^{-N}e^{-c_0y}\Big(\int_{T^{-1/2}}^2k^{2-2N}dk\Big)^{1/2}\|g\|_{\mathcal B_T}\le CC_K\,e^{-c_0y}\,T^{-N+\frac{2N-3}4}\|g\|_{\mathcal B_T}=CC_Ke^{-c_0y}\,T^{-\kappa}\|g\|_{\mathcal B_T}. \]

*Region III.* Let \(\Phi=\partial_y^\ell K\,\varphi_{III}\,g\). Then \(\mathsf L^N\Phi=\tau^{-N}\sum_{a+b\le N}m_{ab}(k)\,\partial_k^a\partial_y^\ell K\,\partial_k^bg\) with \(|m_{ab}|\le C|k|^{-N}1_{\{|k|\ge1\}}\). By (K2) the \(L^2(0,\infty)\) norm of the integral is \(\le CC_K\tau^{-N}\|g\|_{H^N}\le CC_KT^{-\kappa}\|g\|_{\mathcal B_T}\), because \(N\ge\kappa\).

Adding the three regions and summing over \(\ell\le N\) we obtain (2.21). \(\square\)

**Proposition 2.9.** *Let \(z=(h,n)\in\mathbb H\times N_0\), \(\tau\ge0\), \(T=\langle\tau\rangle\), \(\eta=\eta_\tau[z]\).*

*(a) For \(\tau\ge1\), \(c>0\), \(\varsigma=\pm\): \(\ \|e^{-cy}\eta^\varsigma\|_{H^N(0,\infty)}+\|e^{-cy}\zeta^\varsigma\|_{H^N(0,\infty)}\le C_cT^{-\kappa}|z|_\tau\).*

*(b) For \(\tau\ge1\), \(\varsigma=\pm\): \(\ \|e^{y/4}\rho^\varsigma\|_{H^N(0,\infty)}\le CT^{-\kappa}|z|_\tau\).*

*(c) \(\|\eta\|_{H^N(\mathbb R)}\le C|z|_\tau\) for all \(\tau\ge0\), and \(\|\zeta^\varsigma\|_{H^N(\mathbb R)}\le C|z|_\tau\) for \(\tau>0\).*

*(d) \(\|\eta\|_{L^\infty(\mathbb R)}\le CT^{-1/2}|z|_\tau\) for all \(\tau\ge0\), and \(\|\eta\|_{X_N}\le C|z|_\tau\) for \(0\le\tau\le1\).*

*Proof.* (b) Apply Lemma 2.8 to \(K=e^{y/4}r_\sigma\) and \(K=e^{y/4}q_\sigma\), with \(g=h_\sigma\) and \(g=\overline{h_\sigma}\). (K1) holds with \(c_0=\frac14\) by (2.7) and \(r_\sigma(y,0)=q_\sigma(y,0)=0\). (K2): by (2.7), \(|m\,\partial_k^a\partial_y^\ell K|\le C|k|^{-N}\langle k\rangle^{\ell-1}e^{-y/4}1_{\{|k|\ge1\}}\le C\langle k\rangle^{-1}e^{-y/4}\) for \(\ell\le N\), so the operator is Hilbert–Schmidt. Finally \(\|e^{y/4}n^\varsigma\|_{H^N(0,\infty)}\le C|n|\le CT^{-\kappa}|z|_\tau\) by Lemma 1.1.

(a) For \(\eta^\varsigma\) apply Lemma 2.8 to \(K=e^{-cy}p_\sigma\) and \(K=e^{-cy}q_\sigma\). (K1) holds with \(c_0=c/2\), since \(p_\sigma(y,0)=0\) and \(|\partial_k^a\partial_y^\ell\sin(ky+\delta_\sigma)|\le C\langle y\rangle^a\) for \(|k|\le2\). (K2): the contributions of \(r_\sigma\) and \(q_\sigma\) are Hilbert–Schmidt as in (b). The function \(\partial_k^a\partial_y^\ell\big(e^{-cy}\sin(ky+\delta_\sigma(k))\big)\) is a finite sum of terms \(e^{-cy}y^{a'}k^{\ell'}\gamma(k)e^{\pm iky}\) with \(a'\le a\), \(\ell'\le\ell\le N\), \(\gamma\in\mathcal O_0\). Here \(e^{-cy}y^{a'}\) and \(m(k)k^{\ell'}\gamma(k)\) are bounded, and \(g\mapsto\int e^{\pm iky}g\,dk\) is bounded in \(L^2\). The term \(n^\varsigma\) is treated as in (b). The bound for \(\zeta^\varsigma=e^{i\tau}(\eta^\varsigma-\rho^\varsigma)\) follows from the one for \(\eta^\varsigma\) and from (b).

(c) By Lemma 2.5(a) \(\|\mathcal G[e^{-i\tau(1+k^2)}h]\|_{H^N}\le C\|\langle k\rangle^Nh\|_{L^2}\), and \(\|\zeta^\varsigma\|_{H^N}\le C\|\langle k\rangle^NH^\varsigma\|_{L^2}\). Use (2.13).

(d) Let \(\tau\ge1\). By (2.18) \(\|\zeta^\varsigma\|_{L^\infty}\le C\tau^{-1/2}\|e^{-\frac i{4\tau}\partial^2}H^\varsigma\|_{L^\infty}\le C\tau^{-1/2}\|H^\varsigma\|_{H^1}\le CT^{-1/2}\|h\|_{X_N}\), and \(\|\rho^\varsigma\|_{L^\infty(0,\infty)}\le C\|\rho^\varsigma\|_{H^1(0,\infty)}\le CT^{-\kappa}|z|_\tau\) by (b). For \(\tau\le1\) use Lemma 2.4(c), Lemma 2.5(c), (2.13), and \(X_N\subset L^\infty\). \(\square\)

---

## 3. Nonlinear estimates

Write \(F=\sum_{m=2}^5F^{(m)}\), where \(F^{(m)}(\eta)=Q^{5-m}\sum_{i+j=m}\binom3i\binom2j\eta^i\bar\eta^{\,j}\) is the part of (1.3) that is homogeneous of degree \(m\). We use the same letter for the symmetric real-\(m\)-linear form with \(F^{(m)}(\eta,\dots,\eta)=F^{(m)}(\eta)\). So \(F^{(m)}(\eta_1,\dots,\eta_m)\) is \(Q^{5-m}\) times a linear combination of products in which each \(\eta_j\) or \(\bar\eta_j\) occurs exactly once. In \(F^{(5)}(\eta_1,\dots,\eta_5)\) (polarisation of \(\eta^3\bar\eta^2\)) every product has three factors without and two factors with complex conjugation. Hence, for \(\alpha\in\mathbb R\),

\[ F^{(5)}(e^{i\alpha}\eta_1,\dots,e^{i\alpha}\eta_5)=e^{i\alpha}F^{(5)}(\eta_1,\dots,\eta_5). \tag{3.1}\]

### 3.1 The non-sinusoidal part of the transform

For a function \(g\) on \((0,\infty)\) let \(E_\sigma[g](k):=\int_0^\infty\big(g\,r_\sigma-\bar g\,q_\sigma\big)dy\).

**Lemma 3.1.** *If \(g=0\) on \((0,1)\) and \(e^{-y/4}g\in H^N(0,\infty)\), then \(E_\sigma[g]\) is odd in \(k\) and \(\|E_\sigma[g]\|_{X_N(\mathbb R_k)}\le C\|e^{-y/4}g\|_{H^N(0,\infty)}\).*

*Proof.* Let \(\Xi_m\) be the space of all \(g\) on \((0,\infty)\) with \(g=0\) on \((0,1)\) and \(\|g\|_{(m)}:=\|e^{-y/4}g\|_{H^m(0,\infty)}<\infty\). For \(g,\tilde g\in\Xi_0\) put \(E[g,\tilde g](k)=\int_0^\infty(g\,r_\sigma-\tilde g\,q_\sigma)dy\).

*Derivatives in \(k\).* By (2.7), \(|\partial_k^bE[g,\tilde g]|\le C\langle k\rangle^{-1}\int_0^\infty e^{-y/2}(|g|+|\tilde g|)dy\le C\langle k\rangle^{-1}(\|g\|_{(0)}+\|\tilde g\|_{(0)})\), so \(\|E[g,\tilde g]\|_{H^N(\mathbb R_k)}\le C(\|g\|_{(0)}+\|\tilde g\|_{(0)})\).

*Powers of \(k\).* Let \(\mathfrak s=\sin(ky+\delta_\sigma)\), so \(p_\sigma=\mathfrak s+r_\sigma\) and \(\mathfrak s''=-k^2\mathfrak s\) on \(y>0\). \((E_k)\) gives

\[ k^2r_\sigma=-r_\sigma''-9w(r_\sigma+\mathfrak s)-6wq_\sigma,\qquad k^2q_\sigma=q_\sigma''-2q_\sigma+6w(\mathfrak s+r_\sigma)+9wq_\sigma . \]

Let \(g,\tilde g\in\Xi_2\). Integrating by parts twice (there are no boundary terms: \(g=\tilde g=0\) near \(y=0\), and \(g,g'=O(e^{y/4})\), \(r_\sigma,r_\sigma',q_\sigma,q_\sigma'=O(e^{-y/2})\) at infinity) we get

\[ k^2E[g,\tilde g]=E[g_1,\tilde g_1]-\int_0^\infty w\,(9g+6\tilde g)\,\mathfrak s\,dy,\qquad
\begin{aligned} g_1&=-g''-9wg-6w\tilde g,\\ \tilde g_1&=\tilde g''-2\tilde g+9w\tilde g+6wg,\end{aligned} \]

and \(\|g_1\|_{(m-2)}+\|\tilde g_1\|_{(m-2)}\le C(\|g\|_{(m)}+\|\tilde g\|_{(m)})\). Let \(g,\tilde g\in\Xi_N\), \((g_0,\tilde g_0)=(g,\tilde g)\), and iterate \(N/2\) times:

\[ k^NE[g,\tilde g]=E[g_{N/2},\tilde g_{N/2}]-\sum_{j=0}^{N/2-1}k^{N-2-2j}\int_0^\infty w\,(9g_j+6\tilde g_j)\,\mathfrak s\,dy . \]

The first term is bounded in \(L^2(dk)\) by \(C(\|g\|_{(N)}+\|\tilde g\|_{(N)})\). In the \(j\)-th term of the sum write \(k^{N-2-2j}\mathfrak s=\pm\partial_y^{N-2-2j}\mathfrak s\) (the exponent is even) and integrate by parts \(N-2-2j\) times; there are no boundary terms. By Plancherel's theorem (\(\mathfrak s\) is a combination of \(e^{\pm iky}e^{\pm i\delta_\sigma(k)}\)) the \(L^2(dk)\) norm is at most \(C\|\partial_y^{N-2-2j}(w(9g_j+6\tilde g_j))\|_{L^2(0,\infty)}\le C(\|g\|_{(N)}+\|\tilde g\|_{(N)})\). So \(\|k^NE[g,\tilde g]\|_{L^2}\le C(\|g\|_{(N)}+\|\tilde g\|_{(N)})\). Take \(\tilde g=\bar g\). The oddness is clear, since \(r_\sigma,q_\sigma\) are odd in \(k\). \(\square\)

### 3.2 The main estimate

**Proposition 3.2.** *Let \(2\le m\le5\), \(z_1,\dots,z_m\in\mathbb H\times N_0\), \(\tau\ge0\), \(T=\langle\tau\rangle\), \(\eta_j=\eta_\tau[z_j]\). Then*

\[ \Big\|e^{i\tau(1+k^2)}\,\mathcal F\big[iF^{(m)}(\eta_1,\dots,\eta_m)\big]\Big\|_{\mathcal B_T}\le C\,T^{-3/2}\prod_{j=1}^m|z_j|_\tau, \tag{3.2}\]
\[ \Big|P_0\big[iF^{(m)}(\eta_1,\dots,\eta_m)\big]\Big|\le C\,T^{-2\kappa}\prod_{j=1}^m|z_j|_\tau . \tag{3.3}\]

*Proof.* *The case \(\tau\le1\).* By Proposition 2.9(d) \(\|\eta_j\|_{X_N}\le C|z_j|_\tau\). As \(X_N\) is an algebra and \(Q^{5-m}\) is bounded with all derivatives, \(\|F^{(m)}(\eta_1,\dots,\eta_m)\|_{X_N}\le C\prod|z_j|_\tau\). Both estimates follow from Lemma 2.5(c), Lemma 2.4(c) and (2.13), since \(T\le\sqrt2\).

Let \(\tau\ge1\) from now on, and write \(\Pi:=\prod_j|z_j|_\tau\).

*Proof of (3.3).* By (2.10) and Lemma 1.1 the left-hand side is at most \(C\int e^{-3|y|/4}|F^{(m)}(\eta_1,\dots,\eta_m)|dy\le C\|e^{-3|y|/8}\eta_1\|_{L^2}\|e^{-3|y|/8}\eta_2\|_{L^2}\prod_{j\ge3}\|\eta_j\|_{L^\infty}\le CT^{-2\kappa}\Pi\), by Proposition 2.9(a),(d).

*Decomposition for (3.2).* Let \(a\) be the function of (B6). Define \(F_{main}:=0\) if \(m\le4\), and if \(m=5\)

\[ F_{main}(\varsigma y):=ie^{-i\tau}G^\varsigma(y),\quad G^\varsigma(y):=a(y)\,F^{(5)}(\zeta_1^\varsigma,\dots,\zeta_5^\varsigma)(y),\qquad y>0,\ \varsigma=\pm, \]

where \(\zeta_j^\varsigma\) belongs to \(z_j\) by (2.16). Let \(F_{loc}:=iF^{(m)}(\eta_1,\dots,\eta_m)-F_{main}\). As \(F_{main}=0\) for \(|y|\le1\), both functions are in \(H^N(\mathbb R)\), and norms over \(\mathbb R\) can be computed on the two half-lines.

*Step 1: \(\|F_{loc}\|_{X_N}\le CT^{-2\kappa}\Pi\).* It is enough to estimate \(\langle y\rangle^NF_{loc}^\varsigma\) in \(H^N(0,\infty)\), which is an algebra. For \(m\le4\), \(\langle y\rangle^NF_{loc}^\varsigma\) is a linear combination of products

\[ \big[\langle y\rangle^Ne^{y/2}Q^{5-m}\big]\cdot\big[e^{-y/4}\eta_1^\varsigma\big]\cdot\big[e^{-y/4}\eta_2^\varsigma\big]\cdot\eta_3^\varsigma\cdots\eta_m^\varsigma \]

(some factors may be conjugated). The first factor is bounded with all derivatives on \([0,\infty)\), since \(Q^{5-m}=O(e^{-y})\) with all derivatives. The claim follows from Proposition 2.9(a),(c). For \(m=5\), using (3.1),

\[ F_{loc}^\varsigma=i(1-a)F^{(5)}(\eta_1^\varsigma,\dots,\eta_5^\varsigma)+ia\Big[F^{(5)}(\eta_1^\varsigma,\dots,\eta_5^\varsigma)-F^{(5)}(e^{-i\tau}\zeta_1^\varsigma,\dots,e^{-i\tau}\zeta_5^\varsigma)\Big]. \]

The first term is supported in \(y\le2\); we may insert \(\prod_je^{-y}\cdot e^{5y}\) and get the bound \(CT^{-5\kappa}\Pi\). By (2.16) the bracket is a sum of products of five factors, each of the form \(e^{-i\tau}\zeta_j^\varsigma\) or \(\rho_j^\varsigma\) (or conjugate), at least one of them being \(\rho_{j_0}^\varsigma\). Write \(\langle y\rangle^N\) times such a product as

\[ \big[\langle y\rangle^Ne^{-y/8}\big]\cdot\big[e^{y/4}\rho_{j_0}^\varsigma\big]\cdot\prod_{j\ne j_0}\big[e^{-y/32}\zeta_j^\varsigma\ \text{or}\ e^{-y/32}\rho_j^\varsigma\big]. \]

By Proposition 2.9(a),(b) this is \(\le CT^{-5\kappa}\Pi\le CT^{-2\kappa}\Pi\).

*Step 2: contribution of \(F_{loc}\).* By (B7), Lemma 2.5(c), Step 1 and \(2\kappa=N+\frac32\)

\[ \|e^{i\tau(1+k^2)}\mathcal F[F_{loc}]\|_{\mathcal B_T}\le CT^N\|\mathcal F[F_{loc}]\|_{X_N}\le CT^N\|F_{loc}\|_{X_N}\le CT^{N-2\kappa}\Pi=CT^{-3/2}\Pi . \]

For \(m\le4\) the proof is finished.

*Step 3: contribution of \(F_{main}\), \(m=5\).* By (2.8), the parity of \(p_\sigma,q_\sigma\), and (2.7)

\[ \mathcal F_\sigma[F_{main}]=\sum_{\varsigma=\pm}\varepsilon_{\sigma\varsigma}\Big\{\int_0^\infty ie^{-i\tau}G^\varsigma\sin(ky+\delta_\sigma)\,dy+E_\sigma\big[ie^{-i\tau}G^\varsigma\big](k)\Big\} . \tag{3.4}\]

*The sine part.* Extend \(G^\varsigma\) by \(0\) to \(y\le0\) and let \(\mathsf p^\varsigma(k):=e^{i\tau k^2}\widehat{G^\varsigma}(k)\). Then

\[ e^{i\tau(1+k^2)}\int_0^\infty ie^{-i\tau}G^\varsigma\sin(ky+\delta_\sigma)\,dy=\tfrac12\Big(e^{i\delta_\sigma(k)}\,\mathsf p^\varsigma(-k)-e^{-i\delta_\sigma(k)}\,\mathsf p^\varsigma(k)\Big). \]

Put \(u_j:=e^{-\frac i{4\tau}\partial_k^2}H_j^\varsigma\) (\(\varsigma\) is fixed). By (2.18) and (3.1)

\[ G^\varsigma(y)=e^{iy^2/4\tau}\,b\Big(\frac y{2\tau}\Big),\qquad b=(4\pi\tau)^{-5/2}e^{-3\pi i/4}\,\tilde a\,F^{(5)}(u_1,\dots,u_5),\qquad\tilde a(k)=a(2\tau k), \]

so by (2.19) \(\mathsf p^\varsigma=c\,\tau^{-2}\,e^{\frac i{4\tau}\partial_k^2}\big[\tilde a\,F^{(5)}(u_1,\dots,u_5)\big]\) with an absolute constant \(c\). Because \(\frac1{4\tau}\le\frac1T\), we can use (B5), (B6), (B5) and (B4):

\[ \|\mathsf p^\varsigma\|_{\mathcal B_T}\le C\tau^{-2}\big\|\tilde a\,F^{(5)}(u_1,\dots,u_5)\big\|_{\mathcal B_T}\le CT^{-2}\prod_j\|u_j\|_{\mathcal B_T}\le CT^{-2}\prod_j\|H^\varsigma_j\|_{\mathcal B_T}\le CT^{-2}\,\Pi . \]

By (B4) the sine part is \(\le CT^{-2}\Pi\) in \(\mathcal B_T\).

*The part with \(E_\sigma\).* \(G^\varsigma=0\) on \((0,1)\). By (B7), Lemma 3.1 and Proposition 2.9(a)

\[ \big\|e^{i\tau(1+k^2)}E_\sigma[ie^{-i\tau}G^\varsigma]\big\|_{\mathcal B_T}\le CT^N\|e^{-y/4}G^\varsigma\|_{H^N(0,\infty)}\le CT^N\prod_{j=1}^5\|e^{-y/20}\zeta_j^\varsigma\|_{H^N(0,\infty)}\cdot C\le CT^{N-5\kappa}\Pi , \]

and \(N-5\kappa\le N-2\kappa=-\frac32\). This proves (3.2). \(\square\)

---

## 4. Fixed point and manifold: proof of Theorem A

### 4.1 The integral equation

Let \(\mathcal Z\) be the space of all continuous \(z=(h,n):[0,\infty)\to\mathbb H\times N_0\) with

\[ \|z\|_{\mathcal Z}:=\sup_{\tau\ge0}|z(\tau)|_\tau<\infty . \]

\(\mathcal Z\) is a real Banach space: by (2.13), \(|\cdot|_\tau\) dominates the norm of \(\mathbb H\times N_0\) uniformly in \(\tau\), so Cauchy sequences converge uniformly, and for fixed \(\tau\) the norms are equivalent. For \(2\le m\le5\) and \(z_1,\dots,z_m\in\mathcal Z\) let \(\eta_j(\tau):=\eta_\tau[z_j(\tau)]\) and define \(\mathcal N_m(z_1,\dots,z_m)=(h,n)\) by

\[ h(\tau)=-\int_\tau^\infty e^{i\tau'(1+k^2)}\mathcal F\big[iF^{(m)}(\eta_1,\dots,\eta_m)(\tau')\big]d\tau',\qquad
 n(\tau)=-\int_\tau^\infty e^{(\tau-\tau')A}P_0\big[iF^{(m)}(\eta_1,\dots,\eta_m)(\tau')\big]d\tau' . \tag{4.1}\]

**Lemma 4.1.** *\(\mathcal N_m:\mathcal Z^m\to\mathcal Z\) is a bounded symmetric real-\(m\)-linear map. More precisely \(|\mathcal N_m(z_1,\dots,z_m)(\tau)|_\tau\le C\langle\tau\rangle^{-1/2}\prod_j\|z_j\|_{\mathcal Z}\).*

*Proof.* By Lemma 2.4(c) (and the group property) \(\tau\mapsto e^{\pm i\tau(1+k^2)}\) is strongly continuous and locally bounded on \(X_N(\mathbb R_k)\). With Lemma 2.5(c) and the algebra property of \(X_N\) the functions \(\eta_j:[0,\infty)\to X_N\) and the integrands in (4.1) are continuous with values in \(X_N\), \(\mathbb H\) and \(N_0\). Let \(T=\langle\tau\rangle\), \(\Pi=\prod\|z_j\|_{\mathcal Z}\). By (B1) and (3.2)

\[ \|h(\tau)\|_{\mathcal B_T}\le\int_\tau^\infty\big\|e^{i\tau'(1+k^2)}\mathcal F[iF^{(m)}(\tau')]\big\|_{\mathcal B_{\langle\tau'\rangle}}d\tau'\le C\Pi\int_\tau^\infty\langle\tau'\rangle^{-3/2}d\tau'\le C\langle\tau\rangle^{-1/2}\Pi, \]

in particular the integral converges in \(\mathbb H\) by (2.13). By (3.3) and Lemma 1.1

\[ |n(\tau)|\le C\Pi\int_\tau^\infty\langle\tau'-\tau\rangle^3\langle\tau'\rangle^{-2\kappa}d\tau'\le C\langle\tau\rangle^{4-2\kappa}\,\Pi, \]

and \(\langle\tau\rangle^{\kappa}\langle\tau\rangle^{4-2\kappa}=\langle\tau\rangle^{4-\kappa}\le\langle\tau\rangle^{-1/2}\), because \(\kappa=\frac N2+\frac34\ge\frac{19}4\). (This is where \(N\ge8\) is used.) The continuity in \(\tau\) is clear. \(\square\)

Let

\[ \mathbb H_0:=\{h\in\mathbb H:\ \partial_k^jh_\pm(0)=0,\ 0\le j\le N-1\}, \tag{4.2}\]

a closed subspace of \(\mathbb H\), and for \(h_\infty\in\mathbb H_0\) let \(\iota(h_\infty)\) be the constant function \(\tau\mapsto(h_\infty,0)\). By (B2) \(\iota:\mathbb H_0\to\mathcal Z\) is bounded. Consider the equation

\[ z=\iota(h_\infty)+\mathcal N(z),\qquad \mathcal N(z):=\sum_{m=2}^5\mathcal N_m(z,\dots,z). \tag{4.3}\]

**Lemma 4.2.** *There are \(\varepsilon_0,r_0>0\), \(C\), such that for \(h_\infty\in\mathbb H_0\), \(\|h_\infty\|_{X_N}<r_0\), (4.3) has exactly one solution \(z=\mathfrak z(h_\infty)\in\mathcal Z\) with \(\|z\|_{\mathcal Z}<\varepsilon_0\). The map \(\mathfrak z\) is real-analytic and*

\[ \|\mathfrak z(h_\infty)-\iota(h_\infty)\|_{\mathcal Z}\le C\|h_\infty\|_{X_N}^2 . \tag{4.4}\]

*Proof.* \(\Phi(z):=z-\mathcal N(z)\) is a continuous polynomial, hence a real-analytic map \(\mathcal Z\to\mathcal Z\), with \(\Phi(0)=0\), \(D\Phi(0)=I\). By the analytic inverse function theorem \(\Phi\) is a bijection of a ball \(\{\|z\|_{\mathcal Z}<\varepsilon_0\}\) onto an open neighbourhood of \(0\), with real-analytic inverse. (Here the inverse can be written down: the solution of \(z-\mathcal N(z)=\zeta\) is \(z=\sum_{j\ge1}P_j(\zeta)\), \(P_1(\zeta)=\zeta\), \(P_j(\zeta)=\sum_{m=2}^5\sum_{j_1+\dots+j_m=j}\mathcal N_m(P_{j_1}(\zeta),\dots,P_{j_m}(\zeta))\) for \(j\ge2\). By Lemma 4.1 this series is dominated by the power series at \(t=0\) of the small solution \(p(t)\) of the scalar equation \(p=t+C(p^2+p^3+p^4+p^5)\), \(t=\|\zeta\|_{\mathcal Z}\), which has a positive radius of convergence.) Put \(\mathfrak z=\Phi^{-1}\circ\iota\). (4.4) follows from \(\mathfrak z(h_\infty)-\iota(h_\infty)=\mathcal N(\mathfrak z(h_\infty))\) and \(\|\mathfrak z(h_\infty)\|_{\mathcal Z}\le C\|h_\infty\|_{X_N}\). \(\square\)

**Lemma 4.3.** *(a) Let \(z=(h,n)\in\mathcal Z\) solve (4.3) for some \(h_\infty\in\mathbb H_0\). Then \(\eta(\tau):=\eta_\tau[z(\tau)]\) satisfies \(\eta\in C([0,\infty);X_N)\cap C^1([0,\infty);H^{N-2})\) and \(\partial_\tau\eta=A\eta+iF(\eta)\).*

*(b) Conversely, let \(\eta\in C([0,\infty);X_N)\) solve \(\partial_\tau\eta=A\eta+iF(\eta)\) in the sense of distributions, and put*

\[ h(\tau):=e^{i\tau(1+k^2)}\mathcal F[\eta(\tau)],\qquad n(\tau):=P_0\eta(\tau),\qquad z(\tau):=(h(\tau),n(\tau)), \tag{4.5}\]

*so that \(\eta(\tau)=\eta_\tau[z(\tau)]\). If \(\sup_\tau|z(\tau)|_\tau<\infty\), then \(z\in\mathcal Z\), there is \(h_\infty\in\mathbb H_0\) with \(h(\tau)\to h_\infty\) in \(X_N\), and \(z\) solves (4.3). Moreover \(\|h_\infty\|_{X_N}\le C\|z\|_{\mathcal Z}\).*

*Proof.* (a) We know \(\eta\in C([0,\infty);X_N)\). By (4.1), (4.3), \(h\in C^1([0,\infty);\mathbb H)\), \(n\in C^1([0,\infty);N_0)\),

\[ h'(\tau)=e^{i\tau(1+k^2)}\mathcal F[iF(\eta(\tau))],\qquad n'(\tau)=An(\tau)+P_0[iF(\eta(\tau))]. \tag{4.6}\]

By Lemma 2.5(a) and Proposition 2.3(2) \(\mathcal G[e^{-i\tau(1+k^2)}h(\tau)]\) is differentiable in \(H^{N-2}\) with derivative \(A\,\mathcal G[e^{-i\tau(1+k^2)}h]+\mathcal G\mathcal F[iF(\eta)]\). Adding \(n'\) and using \(\mathcal G\mathcal F+P_0=I\) we get the equation.

(b) \(\mathcal G[e^{-i\tau(1+k^2)}h]+n=\mathcal G\mathcal F\eta+P_0\eta=\eta\). By the equation \(\eta\in C^1([0,\infty);H^{N-2})\), and Proposition 2.3(2) shows that (4.6) holds, at first in \(C([0,\infty);L^2)\) and in \(N_0\). As \(h\) and the right-hand sides are continuous with values in \(\mathbb H\), the integrated form of (4.6) holds in \(\mathbb H\times N_0\), and \(z\) is continuous, so \(z\in\mathcal Z\). By (3.2) (sum over \(m\)), \(\int_0^\infty\|h'(\tau)\|_{X_N}d\tau<\infty\), so \(h(\tau)\to h_\infty\) in \(\mathbb H\) and

\[ h(\tau)=h_\infty-\int_\tau^\infty e^{i\tau'(1+k^2)}\mathcal F[iF(\eta(\tau'))]d\tau' . \]

For fixed \(T_0\ge1\), by (2.13) and (B1), \(\|h_\infty\|_{\mathcal B_{T_0}}=\lim_{\tau\to\infty}\|h(\tau)\|_{\mathcal B_{T_0}}\le\limsup_{\tau\to\infty}\|h(\tau)\|_{\mathcal B_{\langle\tau\rangle}}\le\|z\|_{\mathcal Z}\). By (B2) \(h_\infty\in\mathbb H_0\), and with \(T_0=1\) we get \(\|h_\infty\|_{X_N}\le C\|z\|_{\mathcal Z}\). Finally, for \(\tau<\tau_1\)

\[ n(\tau)=e^{(\tau-\tau_1)A}n(\tau_1)-\int_\tau^{\tau_1}e^{(\tau-\tau')A}P_0[iF(\eta(\tau'))]d\tau',\qquad |e^{(\tau-\tau_1)A}n(\tau_1)|\le C\langle\tau_1-\tau\rangle^3\langle\tau_1\rangle^{-\kappa}\|z\|_{\mathcal Z}, \]

which tends to \(0\) for \(\tau_1\to\infty\), as \(\kappa>3\). So \(z\) solves (4.3). \(\square\)

### 4.2 The space \(Y_0\) and the map \(\Psi\)

By Lemma 2.5(c) the map

\[ X_N\to N_0\times\mathbb H,\qquad f\mapsto(P_0f,\mathcal F[f]), \tag{4.7}\]

is an isomorphism with inverse \((n,h)\mapsto n+\mathcal G[h]\) (use \(\mathcal F[n]=0\) for \(n\in N_0\) and \(P_0\mathcal G=0\)). Define

\[ Y_0:=\mathcal G(\mathbb H_0)=\{f\in X_N:\ P_0f=0,\ \partial_k^j\mathcal F_\pm[f](0)=0,\ 0\le j\le N-1\}. \tag{4.8}\]

This is a closed subspace. Since \(\mathcal F_\pm[f]\) is odd, the conditions with even \(j\) hold automatically. For \(j\in\{1,3,\dots,N-1\}\) the \(2N\) real-linear functionals \(h\mapsto\mathrm{Re}\,\partial_k^jh_\pm(0)\), \(\mathrm{Im}\,\partial_k^jh_\pm(0)\) on \(\mathbb H\) are continuous and linearly independent (consider \(h_\pm=k^{j}\chi_1(k)\), \(ik^j\chi_1(k)\)). So \(\mathbb H_0\) has codimension \(2N\) in \(\mathbb H\), and by (4.7) and \(\dim N_0=6\)

\[ \mathrm{codim}_{\mathbb R}\,Y_0=2N+6\quad\text{in }X_N . \tag{4.9}\]

By (2.10), \(P_0f=0\) is equivalent to \(\mathrm{Im}\int f\bar n\,dy=0\) for all \(n\in N_0\). This is the description of \(Y_0\) given after Theorem A. The operator \(\mathcal F:Y_0\to\mathbb H_0\) is an isomorphism with inverse \(\mathcal G\).

For \(f\in Y_0\) with \(\|f\|_{X_N}<r\) (\(r\) small) let \(h_\infty:=\mathcal F[f]\), \(z:=\mathfrak z(h_\infty)=(h,n)\), and

\[ \Psi(f):=\eta_0[z(0)]-f=\mathcal G[h(0)]+n(0)-f=\mathcal G[h(0)-h_\infty]+n(0). \tag{4.10}\]

The evaluation \(z\mapsto z(0)\) is a bounded linear map \(\mathcal Z\to\mathbb H\times N_0\). So \(\Psi:B_r\to X_N\) is real-analytic, and \(\|\Psi(f)\|_{X_N}\le C\|f\|_{X_N}^2\) by (4.4).

### 4.3 Proof of Theorem A

**Part 1.** Let \(\eta(\tau)=\eta_\tau[z(\tau)]\), \(z=\mathfrak z(\mathcal F[f])\). By Lemma 4.3(a), \(v:=e^{i\tau}(Q+\eta)\) is in \(C([0,\infty);X_N)\) and solves (0.1), \(v(0)=Q+f+\Psi(f)\); by the uniqueness of solutions in \(C([0,\tau_0];H^1)\) it is the solution with these data. We have \(\|z\|_{\mathcal Z}\le C\|f\|_{X_N}\). The first two estimates in (0.9) are Proposition 2.9(c),(d); the third one is Proposition 2.9(a) for \(\tau\ge1\) (on both half-lines; the function \(e^{-c\langle y\rangle+cy}\) is bounded with all derivatives on \([0,\infty)\)) and (c) for \(\tau\le1\).

**Part 2.** Let \(h_\infty=\mathcal F[f]\in\mathbb H_0\), \(H_\infty^\pm:=e^{i\delta_+}h_{\infty,+}\pm e^{i\delta_-}h_{\infty,-}\), and define \(v_+\) by

\[ \widehat{v_+}(k):=-iH_\infty^+(k)\ \ (k>0),\qquad \widehat{v_+}(k):=-iH_\infty^-(-k)\ \ (k<0). \tag{4.11}\]

Since \(\partial_k^jH_\infty^\pm(0)=0\) for \(j\le N-1\), the two pieces fit together to a function \(\widehat{v_+}\in X_N\) with \(\partial_k^j\widehat{v_+}(0)=0\) for \(j\le N-1\). So \(v_+\in X_N\), and \(\int y^jv_+dy=i^j\partial_k^j\widehat{v_+}(0)=0\), i.e. \(v_+\in X_N^\flat\).

To prove (0.10) it is enough to consider the half-lines \(\varsigma y>0\). By (2.16), \(e^{i\tau}\eta^\varsigma=\zeta^\varsigma+e^{i\tau}\rho^\varsigma\), and \(\|\rho^\varsigma\|_{H^N(0,\infty)}\to0\) by Proposition 2.9(b). By (4.1), (4.3) and Lemma 4.1, \(h(\tau)\to h_\infty\) in \(X_N\). Let \(\zeta_\infty^\varsigma:=e^{i\tau\partial_y^2}g^\varsigma\), \(\widehat{g^\varsigma}:=-iH_\infty^\varsigma\). Then \(\|\zeta^\varsigma-\zeta^\varsigma_\infty\|_{H^N}\le C\|\langle k\rangle^N(h(\tau)-h_\infty)\|_{L^2}\to0\). Finally \((e^{i\tau\partial_y^2}v_+)^\varsigma-\zeta_\infty^\varsigma=e^{i\tau\partial_y^2}w^\varsigma\) on \((0,\infty)\), where \(\widehat{w^\varsigma}(k)=\widehat{v_+}(\varsigma k)-\widehat{g^\varsigma}(k)\) vanishes for \(k>0\) by (4.11). By (2.20), applied to \(\partial_y^\ell w^\varsigma\), \(\ell\le N\), \(\|e^{i\tau\partial_y^2}w^\varsigma\|_{H^N(0,\infty)}\to0\). This proves (0.10).

The map \(f\mapsto h_\infty=\mathcal F[f]\) is an isomorphism \(Y_0\to\mathbb H_0\). The real-linear map \(h_\infty\mapsto\widehat{v_+}\) given by (4.11) is an isomorphism of \(\mathbb H_0\) onto \(\{g\in X_N(\mathbb R_k):\partial_k^jg(0)=0,\ j<N\}\): the inverse is \(h_{\infty,\pm}(k)=\frac i2e^{-i\delta_\pm(k)}\big(\widehat{v_+}(k)\pm\widehat{v_+}(-k)\big)\) for \(k>0\), extended as odd functions, which are in \(X_N\) because of the vanishing at \(0\). Hence \(f\mapsto v_+\) is (the restriction to \(B_r\) of) an isomorphism of \(Y_0\) onto \(X_N^\flat\).

**Part 3.** Let \(X_N=Y_0\oplus Z_0\), and let \(\pi\) be the projection onto \(Y_0\) along \(Z_0\); it is bounded because \(Y_0\) is closed and \(\dim Z_0<\infty\). The map \(\beta(f):=f+\pi\Psi(f)\) from \(B_r\) to \(Y_0\) is real-analytic with \(D\beta(0)=I\). If \(r\) is small, it is a real-analytic diffeomorphism of \(B_r\) onto an open neighbourhood \(U\) of \(0\) in \(Y_0\). With \(G:=(1-\pi)\Psi\circ\beta^{-1}:U\to Z_0\) we have

\[ \mathcal M_0=\{Q+f+\Psi(f):f\in B_r\}=\{Q+\beta(f)+(1-\pi)\Psi(f):f\in B_r\}=\{Q+f'+G(f'):f'\in U\}, \]

and \(G(0)=0\), \(DG(0)=0\). \(\mathcal M_0\) is contained in the open set \(V=\{Q+f'+\mathsf z:f'\in U,\mathsf z\in Z_0\}\) of \(X_N\) and is the graph of \(G\) there. So the condition in the definition of a submanifold is satisfied at \(Q\), and at any other point \(p=Q+f_0+G(f_0)\) with the map \(f'\mapsto G(f_0+f')-G(f_0)\). The tangent space at \(Q\) is \(Y_0\), and the codimension is \(\dim Z_0=2N+6\) by (4.9). The last sentence of part 3 is the statement that \(\mathcal M_0\cap V\) is a graph over \(U\).

**Part 4.** Let \(v\in C([0,\infty);X_N)\) solve (0.1), \(\eta=e^{-i\tau}v-Q\), and let \(z(\tau)\) be the profile (4.5) of \(\eta(\tau)\), with \(\sup_\tau|z(\tau)|_\tau<\varepsilon_1\). By Lemma 4.3(b), \(z\in\mathcal Z\) solves (4.3) with some \(h_\infty\in\mathbb H_0\), \(\|h_\infty\|_{X_N}\le C\varepsilon_1\). If \(\varepsilon_1\) is small, then \(\varepsilon_1\le\varepsilon_0\), \(\|h_\infty\|_{X_N}<r_0\), and \(f:=\mathcal G[h_\infty]\in B_r\). By the uniqueness in Lemma 4.2, \(z=\mathfrak z(h_\infty)\). So \(v(0)=Q+\eta_0[z(0)]=Q+f+\Psi(f)\in\mathcal M_0\). The converse statement is \(\|\mathfrak z(\mathcal F[f])\|_{\mathcal Z}\le C\|f\|_{X_N}\). \(\square\)

---

## 5. Back to the blow-up solution: proof of Theorem B

**The manifold.** \(\mathcal C\) is an isomorphism of the real Banach space \(X_N\) (Section 0.2) and \(\mathcal CQ=S(-1)\). So \(\mathcal M=\mathcal C\mathcal M_0\) is a real-analytic submanifold of the same codimension \(2N+6\), it contains \(S(-1)\), and its tangent space there is \(\mathcal CY_0\).

**The solution.** Let \(u_0=\mathcal C(Q+f+\Psi(f))\), \(f\in B_r\), let \(v=e^{i\tau}(Q+\eta)\) be the solution of Theorem A and let \(u\) be given by (0.4). By Section 0.1, \(u\) solves (0.1) on \([-1,0)\) and \(u(-1)=u_0\). For \(\lambda\) in a compact subset of \((0,1]\) the operators \(g\mapsto\lambda^{-1/2}g(\cdot/\lambda)\) and the multiplication by \(e^{-ix^2/(4\lambda)}\) are uniformly bounded and strongly continuous in \(X_N\) (Lemma 2.4(c) and the group property of \(e^{isx^2}\); for the dilations this is clear). Hence \(u\in C([-1,0);X_N)\). It is the solution with \(u(-1)=u_0\), by uniqueness in \(C([-1,t_0];H^1)\), \(t_0<0\).

Below, \(\lambda=|t|\), \(\tau=\lambda^{-1}-1\), \(T=\langle\tau\rangle\), so \(\lambda=(1+\tau)^{-1}\), \(\lambda\tau=1-\lambda\) and \(T^{-1}\le2\lambda\). Let \(z(\tau)=(h(\tau),n(\tau))\) be the profile of \(\eta(\tau)\) and \(h_\infty=\mathcal F[f]\), as in Section 4.3; recall \(|z(\tau)|_\tau\le C\|f\|_{X_N}\). The constants \(C\) depend on \(N\) only, if \(r\le1\). By (0.4), and since \(S\) corresponds to \(v=e^{i\tau}Q\),

\[ u(t,x)-S(t,x)=e^{i}\lambda^{-1/2}e^{-ix^2/(4\lambda)}\,e^{i\tau}\eta\Big(\tau,\frac x\lambda\Big). \tag{5.1}\]

**Step 1: the two parts of \(u-S\).** Let \(0<\lambda\le\frac12\), so \(\tau\ge1\). By (5.1) and (2.16), for \(\varsigma x>0\), \(\varsigma=\pm\), we have \(u(t,x)-S(t,x)=W_\lambda^\varsigma(|x|)+R_\lambda^\varsigma(|x|)\) with

\[ W_\lambda^\varsigma(x):=e^{i}\lambda^{-1/2}e^{-ix^2/(4\lambda)}\,\zeta^\varsigma\Big(\frac x\lambda\Big)\quad(x\in\mathbb R),\qquad R_\lambda^\varsigma(x):=e^{i}\lambda^{-1/2}e^{-ix^2/(4\lambda)}\,e^{i\tau}\rho^\varsigma\Big(\frac x\lambda\Big)\quad(x>0). \]

*The part \(W\).* Let \(H_\tau^\varsigma:=e^{i\delta_+}h_+(\tau)+\varsigma e^{i\delta_-}h_-(\tau)\). By (2.18)

\[ W_\lambda^\varsigma(x)=\frac{e^{i-3\pi i/4}}{(4\pi\lambda\tau)^{1/2}}\exp\Big(-\frac{ix^2}{4\lambda}+\frac{ix^2}{4\lambda^2\tau}\Big)\,U_\lambda^\varsigma\Big(\frac x{2\lambda\tau}\Big),\qquad U_\lambda^\varsigma:=e^{-\frac i{4\tau}\partial_k^2}H_\tau^\varsigma . \]

Because \(\lambda\tau=1-\lambda\), the exponent is \(\frac{ix^2}{4\lambda}\big(\frac1{1-\lambda}-1\big)=\frac{ix^2}{4(1-\lambda)}\), so

\[ W_\lambda^\varsigma(x)=\frac{e^{i-3\pi i/4}}{(4\pi(1-\lambda))^{1/2}}\,e^{ix^2/(4(1-\lambda))}\,U_\lambda^\varsigma\Big(\frac x{2(1-\lambda)}\Big),\qquad x\in\mathbb R. \tag{5.2}\]

Here \(\frac1{4\tau}\le1\), \(\frac1{4(1-\lambda)}\le1\) and \(\frac12\le\frac1{2(1-\lambda)}\le1\). By Lemma 2.4(a),(c)

\[ \|W_\lambda^\varsigma\|_{X_N}\le C\|H_\tau^\varsigma\|_{X_N}\le C\|h(\tau)\|_{X_N}\le C|z(\tau)|_\tau\le C\|f\|_{X_N}. \tag{5.3}\]

Let \(t\to0^-\). Then \(\tau\to\infty\) and \(h(\tau)\to h_\infty\) in \(X_N\) (Lemma 4.1), so \(H_\tau^\varsigma\to H_\infty^\varsigma\) in \(X_N\), where \(H_\infty^\varsigma\) is defined before (4.11). By the uniform boundedness and strong continuity of the operators in Lemma 2.4(c) and of the dilations, \(U_\lambda^\varsigma\to H_\infty^\varsigma\) and

\[ W_\lambda^\varsigma\ \to\ W_0^\varsigma\ \text{ in }X_N,\qquad W_0^\varsigma(x):=(4\pi)^{-1/2}e^{i-3\pi i/4}e^{ix^2/4}H_\infty^\varsigma(x/2). \tag{5.4}\]

*The part \(R\).* Let \(a+b\le\frac N2\). With \(y=x/\lambda\), Proposition 2.9(b) and \(T^{-1}\le2\lambda\),

\[ \|x^a\partial_x^bR_\lambda^\varsigma\|_{L^2(0,\infty)}=\lambda^{a-b}\big\|y^a\partial_y^b\big(e^{-i\lambda y^2/4}\rho^\varsigma\big)\big\|_{L^2(0,\infty)}\le C\lambda^{a-b}\|e^{y/4}\rho^\varsigma\|_{H^N(0,\infty)}\le C\lambda^{a-b+\kappa}\|f\|_{X_N}\le C\lambda^{3/4}\|f\|_{X_N}, \tag{5.5}\]

because \(b\le\frac N2=\kappa-\frac34\).

**Part 1.** For \(t<0\) the function \(u(t)-S(t)\) is in \(X_N\), so the \(L^2(\mathbb R)\) norms of \(x^a\partial_x^b(u-S)\), \(a+b\le\frac N2\), can be computed on the two half-lines. For \(0<\lambda\le\frac12\), (5.3) and (5.5) give \(\|u(t)-S(t)\|_{X_{N/2}}\le C\|f\|_{X_N}\). For \(\frac12\le\lambda\le1\) we have \(\tau\le1\), and the same bound follows from (5.1) and Proposition 2.9(d). Finally \(\mathcal C^{-1}(u_0-S(-1))=f+\Psi(f)\) and \(\|\Psi(f)\|_{X_N}\le C\|f\|_{X_N}^2\le\frac12\|f\|_{X_N}\) for small \(r\), so \(\|f\|_{X_N}\le C\|u_0-S(-1)\|_{X_N}\). This proves the first assertion.

Let \(z^*(x):=W_0^\varsigma(|x|)\) for \(\varsigma x>0\). By (4.11) \(H_\infty^\varsigma(|x|/2)=i\,\widehat{v_+}(x/2)\) for \(\varsigma x>0\), so

\[ z^*(x)=(4\pi)^{-1/2}e^{i-i\pi/4}\,e^{ix^2/4}\,\widehat{v_+}(x/2),\qquad x\in\mathbb R . \tag{5.6}\]

Since \(v_+\in X_N^\flat\), the function \(\widehat{v_+}\in X_N\) vanishes at \(0\) together with its derivatives of order \(\le N-1\). By Lemma 2.4(c) and Leibniz' rule the same holds for \(z^*\): \(z^*\in\mathcal P_N\). By (5.4) and (5.5), \(x^a\partial_x^b(u(t)-S(t)-z^*)\to0\) in \(L^2\) of both half-lines for \(a+b\le\frac N2\). So \(u(t)-S(t)\to z^*\) in \(X_{N/2}\). (The same two formulas give \(x^a\partial_x^b(u(t)-S(t)-z^*)\to0\) in \(L^2(\mathbb R)\) for all \(a+b\le N\) with \(b\le a+\frac N2\), because then the exponent \(a-b+\kappa\) in (5.5) is at least \(\frac34\).)

**Part 2.** From (0.3), \(|\partial_xS(t,x)|=\lambda^{-3/2}\big|Q'(y)-\frac{i\lambda}2yQ(y)\big|\), \(y=x/\lambda\). As \(Q\) is real,

\[ \lambda^2\|\partial_xS(t)\|_{L^2}^2=\|Q'\|_{L^2}^2+\tfrac{\lambda^2}4\|yQ\|_{L^2}^2,\qquad\text{so}\quad\big|\lambda\|\partial_xS(t)\|_{L^2}-\|Q'\|_{L^2}\big|\le C\lambda^2 . \]

By part 1, \(\big|\lambda\|\partial_xu(t)\|_{L^2}-\lambda\|\partial_xS(t)\|_{L^2}\big|\le\lambda\|\partial_x(u-S)(t)\|_{L^2}\le C\lambda\). This is part 2. In particular \(\|\partial_xu(t)\|_{L^2}\to\infty\) as \(t\to0^-\).

**Part 3.** Let \(\varphi\) be a bounded continuous function on \(\mathbb R\). By part 1, \(u=S+z^*+o(1)\) in \(L^2\), and \(\|S(t)\|_{L^2}=\|Q\|_{L^2}\); so \(|u|^2-|S+z^*|^2\to0\) in \(L^1\). We have \(\int|S(t)|^2\varphi\,dx=\int Q(y)^2\varphi(\lambda y)dy\to\|Q\|_{L^2}^2\varphi(0)\), and for the mixed term

\[ \Big|\int S\,\overline{z^*}\varphi\,dx\Big|\le\|\varphi\|_{L^\infty}\Big(\|Q\|_{L^2}\,\|z^*\|_{L^2(|x|<\lambda^{1/2})}+\|Q\|_{L^2(|y|>\lambda^{-1/2})}\,\|z^*\|_{L^2}\Big)\to0 . \]

So \(\int|u(t)|^2\varphi\,dx\to\|Q\|_{L^2}^2\varphi(0)+\int|z^*|^2\varphi\,dx\).

**Part 4.** By Theorem A, part 2, \(f\mapsto v_+\) is the restriction of an isomorphism \(Y_0\to X_N^\flat\). The Fourier transform is an isomorphism of \(X_N^\flat\) onto \(\mathcal P_N\) (as a space of functions of \(k\)), and the map \(\widehat{v_+}\mapsto z^*\) in (5.6) is an isomorphism of \(\mathcal P_N\). The composition is an isomorphism \(Y_0\to\mathcal P_N\). Since \(f\mapsto\mathcal C(Q+f+\Psi(f))\) is analytic, injective on \(B_r\) (\(r\) small), and a parametrisation of \(\mathcal M\), the last statement of part 4 follows. \(\square\)

---

## 6. What is new, what is not, and what is not proved

Statements about novelty in this section describe our knowledge of the literature at the end of December 2026; they are not part of the theorems.

### 6.1 Bourgain–Wang 1997

[BW] treats \(d=1,2\). Theorem 1′ (p. 200) says: given \(A\) there is \(A_1\) such that for every \(\phi\in\mathcal P_{A_1}\) the equation \(iu_t+\Delta u+|u|^{4/d}u=0\) (for \(d=1\) this is (0.1)) has a solution \(u=\tilde R+z_\phi+w\) on a time interval \([-\delta,0)\), where \(\tilde R\) is the pseudo-conformal blow-up solution, \(z_\phi\) is the regular solution with \(z_\phi(0)=\phi\), \(w\in C([-\delta,0];X_A)\), \(\|w(t)\|_{X_A}\le|t|^A\) for \(|t|\to0\). The remark on p. 209, (3.47), adds Lipschitz dependence on the final datum: \(\|w_\phi(t)-w_\psi(t)\|_{X_A}\le C|t|^A\|\phi-\psi\|_{X_{A_1}}\).

So the following is **not new** here: the existence of a blow-up solution of the type of \(S\) with prescribed flat regular part \(z^*\), its Lipschitz dependence on \(z^*\), and its uniqueness in suitable classes ([MRS, Theorem 1.1], [RSZ, Theorem 1.4]); the pseudo-conformal change of variables; the principle to solve from \(\tau=\infty\) and to exploit that the flatness of \(z^*\) at the blow-up point gives local decay in \(\tau\); the fact that the linearised flow grows only polynomially (M. Weinstein; see [BW, Section 2]).

In the sense of *final* data, i.e. as a statement about \(z^*\), a finite-codimensional result is therefore contained in [BW], and it is sometimes called finite-codimensional stability: Krieger, Lenzmann and Raphaël [KLR, p. 4] speak of "the analysis of Bourgain and Wang [BW97] who proved some finite codimensional stability of the \(S(t)\) dynamics for the local (NLS) in space dimension \(d=1,2\)". Theorem 2 of [KLR], with the title "Finite codimensional stability of the \(S(t)\) dynamics", is a statement of the same kind on final data, for the \(L^2\)-critical Hartree equation in \(\mathbb R^4\) and radial data. Stronger wordings are also in use: K. Nakanishi and W. Schlag [NS, p. 6] write that Bourgain and Wang "studied the conditional stability of the pseudo-conformal blowup on a submanifold of large codimension", and P. Raphaël (Proc. Int. Congr. Math. 2014, vol. III, p. 856) that they "could stabilize this blow up dynamic on a finite codimensional center stable manifold". These are informal descriptions; no manifold of initial data is stated or proved in [BW]. Röckner, Su and Zhang [RSZ, Theorem 1.4] improved the final-data statement (\(d=1,2\); less flatness, several blow-up points, conditional uniqueness).

The question answered here concerns the *initial* data; this is, as we read it, what the authors of [BW] expect in the last paragraph of their introduction (p. 201, quoted in Section 0.5: "provided we restrict data to appropriate finite codimensional spaces"). In [BW] \(A_1\) is "sufficiently large depending on \(A\)" (p. 209). So Theorem 1′ and (3.47) give a Lipschitz map from a ball of \(\mathcal P_{A_1}\) into the space \(X_A\) of data at time \(-\delta\). Because of the loss \(A_1>A\) one cannot conclude that the image is a submanifold, or a graph over a subspace of finite codimension, in one fixed space of initial data, and no such statement is made in [BW].

**New here (for \(d=1\)):** there is no loss. The regular part \(z^*\) and the initial data are taken in the same space \(X_N\), the map \(z^*\mapsto u(-1)\) is a real-analytic parametrisation, by a neighbourhood of \(0\) in \(\mathcal P_N\), of a real-analytic submanifold \(\mathcal M\) of \(X_N\), and the codimension of \(\mathcal M\) is computed (\(2N+6\)). Equivalently: for data \(S(-1)+\mathcal Cf\), \(f\) small in an explicit closed subspace \(Y_0\) of finite codimension, there is one and only one correction in a fixed finite-dimensional space such that the corrected datum is in \(\mathcal M\), and the correction is analytic in \(f\) and of second order. The tools are the distorted Fourier transform (known, see Section 2), used in place of the \(H^1\) bound for the linearised flow [BW, (2.6)], and the scale of norms \(\mathcal B_T\).

### 6.2 Krieger–Schlag 2009

[KS] (\(d=1\)), Theorem 1.3: for every radiation datum \(U\), small in a strong weighted norm (\(\langle x\rangle^{100}\) and many derivatives) and orthogonal to the six root functions of the adjoint operator, and for given values of five real parameters (scaling, conformal parameter, velocity, phase, position) there **exist** six real numbers \(\tilde\lambda_i=O(|||U|||^2)\) such that the datum \(W+\mathcal T_\infty^{-1}\big[U+\sum_{i=1}^6\tilde\lambda_i\eta_i^1\big]\) leads to blow-up with the rate \(1/(T-t)\). Here \(W\) is the modulated ground state with the given parameters, \(\eta_i^1\) is the first component of the \(i\)-th root function, and \(\mathcal T_\infty\) is a modulation whose parameters also depend on \(U\). No flatness of the radiation is assumed. The fixed point is found by the Schauder–Tikhonov theorem. In their abstract the authors describe the result as "establishing the existence of a codimension one stable blow-up manifold in the measurable category". Theorem 1.3 itself gives, for each \(U\), the existence of the numbers \(\tilde\lambda_i\); it claims neither their uniqueness nor continuity in \(U\), so it does not say that the set of these data is a manifold in the sense of Section 0.2. (Quotations and page numbers refer to the journal version.) The authors write (remark after Theorem 1.3): "We observe that this result would imply Conjecture 1.2 if we could show Lipschitz continuous dependence of the \(\tilde\lambda_i\), \(a_\infty\) etc. on \(U(0,x)\), along the lines of [KriSch1]. However, we cannot establish this. Indeed, even demonstrating the possibility or impossibility of choosing these parameters in continuous fashion appears extremely difficult." (Conjecture 1.2 there, due to G. Perelman: there is a codimension \(1\) manifold of initial data with this blow-up behaviour.) The reason is given on p. 10: a phase \(e^{i(\Psi-\Psi_\infty)(s,y)}\), "with \((\Psi-\Psi_\infty)(s,y)\) growing like \(s^{\frac12+}\) does not allow one to deduce good estimates for the differences of iterates. This is the fundamental obstacle to proving Conjecture 1.2."

Compared with this, Theorem B is weaker in one respect and stronger in another. It is weaker, because the codimension is \(2N+6\ge22\) and not \(1\): we require that the regular part vanishes to order \(N\) at the blow-up point, and we fix all symmetry parameters (blow-up time and point, phase, scaling, velocity). It is stronger, because uniqueness (in the class of Theorem A, part 4) and analytic dependence are proved, and so the set of data is a submanifold in the sense of Section 0.2. The obstacle described in [KS] does not occur for flat \(z^*\): by Proposition 2.9 all local interaction terms are \(O(\tau^{-N-3/2})\), so that no modulation parameters, and no corresponding phases, have to be introduced, and the contraction principle applies.

### 6.3 Merle–Raphaël–Szeftel 2013

[MRS] prove instability: Theorem 1.2 (\(d=2\), radial and small \(z^*\in X_A\) satisfying the flatness condition) says that every Bourgain–Wang solution lies on a continuous curve of data in \(\Sigma\), such that the solutions on one side are global and scatter, and those on the other side blow up in the log–log regime. (For \(d=1\) and for non-radial \(z^*\) the authors call the extension "straightforward", without giving a proof. For \(S\) itself the instability is well known (for \(d=2\) see [MRS, Section 1.2]): for \(0<\epsilon<1\) the datum \((1-\epsilon)S(-1)\) has \(L^2\) norm smaller than \(\|Q\|_{L^2}\), and the solution is global by a theorem of M. Weinstein, see [MN, Introduction].) So a restriction of the data, as in Theorem B, is necessary. [MRS] does not claim that a set of data is a manifold (Corollary 1.4 there has the title "Instability of the manifold of forward scattering to \(Q\)", but it is a statement on curves of data); that solutions with the pseudo-conformal blow-up speed "live on a codimension one manifold" is mentioned there as a conjecture. The present note proves nothing about solutions with data outside \(\mathcal M\).

### 6.4 Spectral facts

(S1)–(S4) are known for this operator. (S3) and (S4) were proved by G. Perelman [P] in 2001, by other arguments (see Section 1.2, also for what the author has read of [P]). The absence of embedded eigenvalues is also contained in [CGP], and the strategy for (S3) is that of [Mar] and [Ria] (see Section 1.2). So the proofs of (S3) and (S4) given here are new proofs of known facts; we have not found them in the literature. They use the commutation relation (1.11) with a fourth-order operator that is bounded from below by the edge of the continuous spectrum, and one virial identity.

### 6.5 What is not proved

* **Codimension one** (Perelman's conjecture, [KS, Conjecture 1.2]) is not proved. Whether the set of initial data corresponding to the solutions of Bourgain and Wang is a manifold of codimension one is problem (1) in the list of open problems of [MMRS, Section 2.7]. For two other \(L^2\)-critical equations manifolds of codimension one are known: [MMNR, Theorem 1.5] (critical gKdV equation: the data near \(Q\) whose solutions converge to a soliton plus a linear wave form a \(C^1\) manifold) and [KK, Theorem 1.3] (self-dual Chern–Simons–Schrödinger equation, equivariance index \(m\ge3\): the data whose solutions are trapped in the pseudo-conformal blow-up regime form a locally Lipschitz manifold). The number \(2N+6\) is exact for \(\mathcal M\), but it depends on \(N\), and \(\mathcal M\) is not the set of all data near \(S(-1)\) that lead to blow-up like \(S\). For example, for small real \(\theta\neq0\) the datum \(e^{i\theta}S(-1)\) is close to \(S(-1)\) in \(X_N\) and its solution \(e^{i\theta}S\) blows up like \(S\); but it is not in \(\mathcal M\), because \(e^{i\theta}S(t)-S(t)\) does not converge in \(L^2\) as \(t\to0^-\) (its norm is constant and it tends weakly to \(0\)). Nor is flatness of the regular part necessary: Martel and Naumkin [MN, Theorem 1] constructed solutions with \(u(t)-S(t)\to r^*\) in \(L^2\), \(|t|\|\partial_xu(t)\|_{L^2}\to\|Q'\|_{L^2}\) and \(r^*(x)=|x|+i\kappa_*x^2\) near \(0\), with a constant \(\kappa_*\in\mathbb R\) (it is called \(\kappa\) in [MN] and is not the number (0.8)).
* **Symmetries.** Let \(g\) be a phase rotation, a translation, a Galilei transformation, a scaling or a time translation, applied to solutions. Phase rotations, translations and Galilei transformations act on the data at \(t=-1\) as bounded invertible linear operators of \(X_N\); scalings and time translations act as such an operator combined with the flow of (0.1) between two negative times, which near \(S\) is a real-analytic local diffeomorphism of \(X_N\), since \(X_N\) is an algebra on which \(e^{is\partial_x^2}\) is bounded. So \(g\mathcal M\) (for \(g\) near the identity and \(r\) small) is again a manifold of the same kind, through \(gS(-1)\). We do not claim that the union over all \(g\) is a manifold (translations in space and in time, Galilei transformations and scalings do not act differentiably on \(X_N\): their generators contain \(\partial_xf\), \(\partial_x^2f\), \(xf\) or \(x\partial_xf\), and these functions need not be in \(X_N\) for \(f\in X_N\)).
* **Phase rotations.** For the phase rotations alone the union is a manifold: *if \(\theta_0>0\) and \(r>0\) are small enough, then \(\bigcup_{|\theta|<\theta_0}e^{i\theta}\mathcal M\) is a real-analytic submanifold of \(X_N\) of codimension \(2N+5\).* Proof: the map \(\Theta(\theta,f):=e^{i\theta}(Q+f+\Psi(f))-Q\), \(|\theta|<\theta_0\), \(f\in B_r\), is real-analytic with values in \(X_N\), \(\Theta(0,0)=0\), and its derivative at \((0,0)\) is \((a,f)\mapsto iaQ+f\). This is an isomorphism of \(\mathbb R\times Y_0\) onto \(Y_1:=\mathbb R\,iQ\oplus Y_0\); the sum is direct, because \(iQ\in N_0\) gives \(P_0(iQ)=iQ\neq0\), while \(P_0=0\) on \(Y_0\). So \(Y_1\) is closed and has codimension \(2N+5\). Let \(\pi_1\) be the projection onto \(Y_1\) along a complement \(Z_1\). By the inverse function theorem \(\pi_1\Theta\) is, for small \(\theta_0\) and \(r\), a real-analytic diffeomorphism onto an open neighbourhood \(U_1\) of \(0\) in \(Y_1\). Hence the set of all \(Q+\Theta(\theta,f)\) is the graph over \(U_1\) of the real-analytic map \((1-\pi_1)\Theta\circ(\pi_1\Theta)^{-1}:U_1\to Z_1\), and it is a submanifold as in Section 4.3, part 3. Now apply \(\mathcal C\), which commutes with \(e^{i\theta}\). The solution with the datum \(e^{i\theta}u_0\), \(u_0\in\mathcal M\), is \(e^{i\theta}u\); so Theorem B, parts 1–3, holds for it with \(e^{i\theta}S\), \(e^{i\theta}z^*\) in place of \(S\), \(z^*\).
* **Dimension \(d\ge2\)** is not treated. The proof uses explicit formulas and ODE theory for \(d=1\).
* **The space.** No attempt is made to find the largest space or the smallest \(N\). That \(N\) is even is used in Lemma 2.5, in Lemma 3.1, for the space \(X_{N/2}\) in Theorem B, and in the count that gives \(2N+6\) (for odd \(N\) the same count would give \(2N+4\), because the odd integers \(j\le N-1\) are then \(1,3,\dots,N-2\)). \(N\ge8\) is used in Lemma 4.1.
* **Uniqueness** is proved in the class of Theorem A, part 4, that is, among solutions with small profile in the norm \(\sup_\tau|z(\tau)|_\tau\), not in a larger class such as "\(u-S\to z^*\) in \(L^2\)".

---

## 7. Textbook facts and references

The following standard facts are used without proof.

* Real-analytic maps between real Banach spaces (definition in Section 0.2): continuous polynomial maps are real-analytic, compositions are real-analytic, and the inverse function theorem holds in this class (after composition with the inverse of the derivative the map has the form \(I-\sum_{m\ge2}\mathcal N_m\) near the given point, and the majorant argument in the proof of Lemma 4.2 applies).
* Plancherel's theorem, Riemann–Lebesgue lemma, the Dirichlet kernel; the explicit kernel of \(e^{is\partial_x^2}\).
* Integral operators with square-integrable kernel are Hilbert–Schmidt, hence compact; a compact projection has finite rank; the projection onto a closed subspace along a finite-dimensional complement is bounded; the Fredholm alternative for \(I-K\), \(K\) compact.
* Hardy's inequality \(\int_0^\infty x^{-2m}|g|^2dx\le\big(\frac2{2m-1}\big)^2\int_0^\infty x^{2-2m}|g'|^2dx\) for \(m\ge1\), \(g\) locally absolutely continuous, \(g(0)=0\).
* \(H^m(I)\), \(m\ge1\), is an algebra and is contained in \(L^\infty(I)\) for \(I=\mathbb R\) or \((0,\infty)\).
* Linear ODEs: existence, constancy of Wronskians, smooth dependence on parameters; Volterra integral equations.
* Two solutions of (0.1) in \(C([0,\tau_0];H^1(\mathbb R))\) with the same initial value coincide (Gronwall's inequality in \(L^2\)).

**References.**

* [BW] J. Bourgain, W. Wang, *Construction of blowup solutions for the nonlinear Schrödinger equation with critical nonlinearity*, Ann. Scuola Norm. Sup. Pisa Cl. Sci. (4) 25 (1997), 197–215.
* [CGNT] S.-M. Chang, S. Gustafson, K. Nakanishi, T.-P. Tsai, *Spectra of linearized operators for NLS solitary waves*, arXiv:math/0611483v1; SIAM J. Math. Anal. 39 (2007/08), 1070–1111. (Quoted from the arXiv version.)
* [KLR] J. Krieger, E. Lenzmann, P. Raphaël, *On stability of pseudo-conformal blowup for \(L^2\)-critical Hartree NLS*, arXiv:0808.2324v1; Ann. Henri Poincaré 10 (2009), 1159–1205. (Quoted from the arXiv version.)
* [KriSch1] J. Krieger, W. Schlag, *Stable manifolds for all monic supercritical focusing nonlinear Schrödinger equations in one dimension*, J. Amer. Math. Soc. 19 (2006), 815–920; arXiv:math/0501126v1.
* [KS] J. Krieger, W. Schlag, *Non-generic blow-up solutions for the critical focusing NLS in 1-D*, J. Eur. Math. Soc. 11 (2009), 1–125; arXiv:math/0508576v1. (Quoted from the journal version.)
* [BP] V. S. Buslaev, G. S. Perelman, *Scattering for the nonlinear Schrödinger equation: states that are close to a soliton*, Algebra i Analiz 4 (1992), no. 6, 63–102 (Russian); English translation in St. Petersburg Math. J. 4 (1993), no. 6, 1111–1142. (Not consulted by the author. Quoted from [KriSch1], from [CG] and from the first external audit of this note, whose author has read the Russian text.)
* [BP2] V. S. Buslaev, G. S. Perelman, *On nonlinear scattering of states which are close to a soliton*, Astérisque 210 (1992), 49–63. (Open at Numdam, item AST_1992__210__49_0.)
* [CG] C. Collot, P. Germain, *Asymptotic stability of solitary waves for one dimensional nonlinear Schrödinger equations*, arXiv:2306.03668v1.
* [CGP] C. Collot, P. Germain, E. Pacherie, *Absence of embedded spectrum for nonlinear Schrödinger equations linearized around one dimensional ground states*, arXiv:2503.02957v2; Proc. Amer. Math. Soc. 154 (2026), 3295–3301. (Quoted from the arXiv version.)
* [KK] K. Kim, S. Kwon, *Construction of blow-up manifolds to the equivariant self-dual Chern–Simons–Schrödinger equation*, arXiv:2009.02943v2; Ann. PDE 9 (2023), no. 1, Paper No. 6. (Quoted from the arXiv version.)
* [Li] Z. Li, *Mode stability for self-similar blowup of slightly supercritical NLS: II. High-energy spectrum*, arXiv:2507.11259v1.
* [Mar] Y. Martel, *Asymptotic stability of solitary waves for the 1D cubic-quintic Schrödinger equation with no internal mode*, arXiv:2110.01492v1; Probab. Math. Phys. 3 (2022), 839–867. (Quoted from the arXiv version.)
* [MMNR] Y. Martel, F. Merle, K. Nakanishi, P. Raphaël, *Codimension one threshold manifold for the critical gKdV equation*, arXiv:1502.04594v1; Comm. Math. Phys. 342 (2016), 1075–1106. (Quoted from the arXiv version.)
* [MMRS] Y. Martel, F. Merle, P. Raphaël, J. Szeftel, *Near soliton dynamics and singularity formation for \(L^2\) critical problems*, arXiv:1412.2375v1; Russian Math. Surveys 69 (2014), 261–290. (Quoted from the arXiv version.)
* [MS] J. L. Marzuola, G. Simpson, *Spectral analysis for matrix Hamiltonian operators*, arXiv:1003.2474v2; Nonlinearity 24 (2011), 389–429. (Quoted from the arXiv version.)
* [NS] K. Nakanishi, W. Schlag, *Global dynamics above the ground state energy for the cubic NLS equation in 3D*, arXiv:1007.4025v2; Calc. Var. Partial Differential Equations 44 (2012), 1–45. (Quoted from version 2 on arXiv.)
* [Ria] G. Rialland, *Asymptotic stability of solitary waves for the 1D near-cubic non-linear Schrödinger equation in the absence of internal modes*, arXiv:2310.01019v4; Nonlinear Anal. 241 (2024), 113474. (Quoted from the arXiv version.)
* [TK] T. Kim, *Absence of non-threshold embedded eigenvalues for nonlinear Schrödinger equations*, arXiv:2610.26111v1.
* [MN] Y. Martel, I. Naumkin, *Non-flat conformal blow-up profiles for the 1D critical nonlinear Schrödinger equation*, arXiv:2212.00064v1; Tunis. J. Math. 5 (2023), 505–572.
* [MRS] F. Merle, P. Raphaël, J. Szeftel, *The instability of Bourgain–Wang solutions for the \(L^2\) critical NLS*, arXiv:1010.5168v1; Amer. J. Math. 135 (2013), 967–1017. (Quoted from the arXiv version.)
* [RSZ] M. Röckner, Y. Su, D. Zhang, *Multi-bubble Bourgain–Wang solutions to nonlinear Schrödinger equation*, arXiv:2110.04107v1; Trans. Amer. Math. Soc. 377 (2024), 517–588 (title there: "… Schrödinger equations"). (Quoted from the arXiv version.)
* [P] G. Perelman, *On the formation of singularities in solutions of the critical nonlinear Schrödinger equation*, Ann. Henri Poincaré 2 (2001), 605–673. (The author has read only the abstract; see the first item of the list in Section 1.2.)
* [P0] G. Perelman, *On the blow up phenomenon for the critical nonlinear Schrödinger equation in 1D*, Séminaire Goulaouic–Schwartz (1999–2000), exposé no. 3, 14 pp. (Open at Numdam, item SEDP_1999-2000____A3_0.)
