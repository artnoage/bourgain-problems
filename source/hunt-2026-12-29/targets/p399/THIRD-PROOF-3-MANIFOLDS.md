*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build) that was given only the statement ("every convex cocompact hyperbolic 3-manifold of infinite volume has an essential spectral gap", called "the Claim" below) and the open literature. It is a third proof of the theorem of `papers/p399-essential-gap-convex-cocompact-hyperbolic-3-manifolds.pdf`, independent of the paper and of `SECOND-PROOF-3-MANIFOLDS.md`. It proves a new unique continuation theorem with a weak porosity condition, a fractal uncertainty principle that needs porosity on lines only for a positive proportion of the scales, depending on the point, and a combinatorial lemma on the circles that two points follow. The facts on round circles in the limit set are proved in an elementary way. The coordinating AI agent read it line by line and found no gap. No human has checked it. sha256 of the original file: 8393177ab0d0724593792764051eba3a28883507e96366983688d9ecdb09b2e8; only the title and the line "Verdict" are changed here.*

# Every convex cocompact hyperbolic 3-manifold of infinite volume has an essential spectral gap

**Verdict.** Complete proof below; no journal has refereed it.

## 0. Results, sources, conventions

### 0.1 Results

Throughout, \(\Gamma\subset PSL_2(\mathbb C)\) is a non-elementary, torsion-free, convex cocompact discrete group with limit set \(\Lambda\subset\hat{\mathbb C}=\mathbb C\cup\{\infty\}\), \(\Lambda\neq\hat{\mathbb C}\), and \(M=\Gamma\backslash\mathbb H^3\). Nothing else is assumed; \(\Lambda\) may contain round circles. (The elementary and the non-orientable cases are easy, see Section 8.)

**Theorem A.** There are \(\beta>0\) and \(\rho\in(0,1)\), depending only on \(\Gamma\), such that for every \(C_1\ge 1\) and \(\chi\in C_0^\infty(\{(y,y')\in\mathbb S^2\times\mathbb S^2:y\ne y'\})\) there is \(C\) with
\[ \|1_{\Lambda(C_1h^\rho)}\,B_\chi(h)\,1_{\Lambda(C_1h^\rho)}\|_{L^2(\mathbb S^2)\to L^2(\mathbb S^2)}\le C h^{\beta},\qquad 0<h<1, \]
\(B_\chi(h)v(y)=(2\pi h)^{-1}\int_{\mathbb S^2}|y-y'|^{2i/h}\chi(y,y')v(y')\,dy'\). In particular \(\Lambda\) satisfies the fractal uncertainty principle (FUP) of Dyatlov–Zahl with exponent \(\beta\).

**Corollary (the Claim).** \(M\) has an essential spectral gap: only finitely many resonances satisfy \(\operatorname{Im}\lambda>-\beta/2\). Here \(R(\lambda)=(-\Delta_M-1-\lambda^2)^{-1}:L^2_{comp}(M)\to H^2_{loc}(M)\) is the resolvent, continued meromorphically from \(\operatorname{Im}\lambda>0\), and the resonances are its poles. Moreover, for all \(\epsilon>0\) and \(\chi_0\in C_0^\infty(M)\), \(\|\chi_0R(\lambda)\chi_0\|_{L^2\to L^2}\le C|\lambda|^{-1-2\min(0,\operatorname{Im}\lambda)+\epsilon}\) for \(|\lambda|>C_\epsilon\), \(\operatorname{Im}\lambda\in[-\beta+\epsilon,1]\), with \(C=C(\epsilon,\chi_0)\).

The proof uses two statements of harmonic analysis that seem to be new and do not involve \(\Lambda\).

**Definition 0.1.** Let \(K\ge2\), \(0<\nu\le\frac14\), \(\xi\in\mathbb R^2\), \(D>0\). A closed set \(Y\subset\mathbb R^2\) is *\((K,\nu)\)-line-porous at \((\xi,D)\)* if every segment \(\sigma\subset B(\xi,2D)\) of length \(D/K\) contains a point \(\eta\) with \(\operatorname{dist}(\eta,Y)\ge\nu D/K\).

The pairs \((K,\nu)\) that we use satisfy
\[ K^2\nu\ \ge\ C_\#\,(1+\log(1/\nu))^3, \tag{0.1} \]
where \(C_\#\) is an absolute constant fixed in Section 1 (there: \(C_\#=2800\,(40C_K\log(4C_K))^3a_*^{-3/2}\)). (So \(\nu\) may be as small as \(K^{-2+o(1)}\); for a set that looks like circles of radius \(\approx D\) one has \(\nu\approx 1/K\), which is allowed for large \(K\). This is the point of the definition.)

**Theorem B (FUP for a positive proportion of line-porous scales).** Let \((K,\nu)\) satisfy (0.1), \(\alpha\in(0,1)\), \(r_0\in(0,\frac14]\). There are \(\beta>0\), \(C\ge1\), depending only on \(K,\nu,\alpha,r_0\), such that the following holds for all \(T\ge0\). Let \(A\subset\mathbb R^2\) be measurable and such that every disk of radius \(e^{-s}\), \(0\le s\le T\), contains a disk of radius \(r_0e^{-s}\) disjoint from \(A\). Let \(Y\subset\mathbb R^2\) be closed and \(Y_g\subset Y\) measurable such that for every \(\xi\in Y_g\)
\[ \#\{j\in\mathbb Z:\ 0\le j<T,\ Y\text{ is }(K,\nu)\text{-line-porous at }(\xi,e^j)\}\ \ge\ \alpha T . \tag{0.2}\]
Then \(\|1_Av\|_{L^2}\le Ce^{-\beta T}\|v\|_{L^2}\) for all \(v\in L^2(\mathbb R^2)\) with \(\hat v=0\) a.e. outside \(Y_g\).

(The set of good scales may depend on the point \(\xi\). Cohen's theorem in dimension 2 is contained in Theorem B: if \(Y\) is \(\nu_0\)-porous on lines from scales \(1\) to \(e^T\), \(\nu_0\le\frac14\), then \(Y\) is \((K,\nu_0)\)-line-porous at \((\xi,e^j)\) for all \(\xi\) and all \(j\) with \(K\le e^j\le e^T\); choose \(K=K(\nu_0)\) with (0.1).)

**Theorem C (unique continuation).** Let \((K,\nu)\) satisfy (0.1), let \(Y\subset\mathbb R^2\) be closed and \((K,\nu)\)-line-porous at \((0,D)\) for arbitrarily large \(D\). If a tempered distribution \(F\) has \(\operatorname{supp}\hat F\subset Y\) and vanishes on a non-empty open set, then \(F=0\).

### 0.2 What is used from the literature

* **[DZ]** S. Dyatlov, J. Zahl, *Spectral gaps, additive energy, and a fractal uncertainty principle*, arXiv:1504.06589v3 (11 May 2016; GAFA 26 (2016)). Definition 1.1: \(\Lambda_\Gamma\subset\mathbb S^{n-1}\) satisfies the FUP with exponent \(\beta>0\) if for each \(\epsilon>0\) there is \(\rho\in(0,1)\) such that \(\|1_{\Lambda_\Gamma(C_1h^\rho)}B_\chi(h)1_{\Lambda_\Gamma(C_1h^\rho)}\|\le Ch^{\beta-\epsilon}\), \(h\in(0,1)\), for every \(C_1\) and \(\chi\in C_0^\infty(\mathbb S^{n-1}_\Delta)\), with \(C\) depending on \(C_1,\chi\). Theorem 3: if \(M=\Gamma\backslash\mathbb H^n\) is convex cocompact and \(\Lambda_\Gamma\) satisfies the FUP with exponent \(\beta>0\), then for each \(\epsilon>0\) the resolvent bound quoted in the Corollary holds, "in particular \(R(\lambda)\) has finitely many poles in \(\{\operatorname{Im}\lambda>-\beta+\epsilon\}\)". (Read there, pp. 2–5.)
* **[Kov]** O. Kovrijkine, *Some results related to the Logvinenko–Sereda theorem*, arXiv:math/0012186v1 (Proc. AMS 129 (2001)), Theorem 1, case \(p=2\): there is an absolute constant \(C_K\ge2\) such that if \(E\subset\mathbb R\) is measurable with \(|E\cap I|\ge\gamma\ell\) for every interval \(I\) of length \(\ell\) (\(0<\gamma\le1\)), and \(q\in L^2(\mathbb R)\) has \(\hat q\) supported in an interval of length \(\lambda\), then
\[ \|q\|_{L^2(E)}\ \ge\ (\gamma/C_K)^{C_K(\ell\lambda+1)}\,\|q\|_{L^2(\mathbb R)}. \tag{LS}\]
* **[BF]** V. Badalucco, L. Franchi, arXiv:2612.35433v1 (21 Dec 2026, unrefereed), a short proof of Cohen's theorem. I use two of its *ideas* (Chebyshev weight + (LS) on a thin slab; the weights \((1+\operatorname{dist}(x,X)/t)^{-1}\) with a fixed function). Everything that is used is proved below, so nothing rests on this text.
* Standard facts: non-stationary phase, elementary facts on Kleinian groups and hyperbolic geometry.

Context (not used): Bourgain–Dyatlov (surfaces), A. Cohen arXiv:2305.05022 (line-porous sets), Z. Tao arXiv:2403.19550v2, Appendix A (limit sets without round circles; there the case with circles is called open).

### 0.3 Map of the proof

Let \(x,y\in\Lambda\) and let \(\gamma\) be the geodesic from \(y\) to \(x\); \(T=\log(1/h)\). The scale \(e^{-t}\) at \(x\) and the dual scale \(he^{t}=e^{-(T-t)}\) at \(y\), \(0\le t\le T\), correspond to two points of \(\gamma\) at distance \(\approx T\). At the time \(t\) nothing is gained in the FUP only if \(x\) is near a circle \(C\subset\Lambda\) and \(y\) is near a circle \(C'\subset\Lambda\) at these scales, and the planes \(P_C\), \(P_{C'}\) are orthogonal along \(\gamma\).
(1) Points \(x\) (or \(y\)) that are away from all circles for a positive proportion of the times are treated by Theorem B (Section 5). Theorem B follows from Theorem C by a compactness argument for one step in \(t\), and by an iteration with weights in physical space and in frequency (Section 2).
(2) For the other points the times at which \(x\) (or \(y\)) changes from one circle to the next are few, so there are only \(e^{o(1)T}\) possible itineraries ("words"). At such a transition the new circle has radius comparable to the current scale, so its tangent direction varies and orthogonality fails for most points; this gives a gain \(e^{-c\ell}\) on a time interval of length \(\ell\) (Lemma 4.3). A combinatorial lemma shows that these intervals fill a fixed proportion of \([0,T]\), unless \(x\) and \(y\) follow one circle each for almost the whole time. In this last case the curvature of the phase \(\log|x-y|\) on a pair of fixed circles gives the gain (Lemma 4.4).
The geometry of the circles in \(\Lambda\) that is needed (local finiteness, no tangent circles, stability) is proved in Section 3.

### 0.4 Conventions

\(\mathbb R^2=\mathbb C\). \(B(x,r)\) is the closed disk, \(A(r)=\{x:\operatorname{dist}(x,A)\le r\}\), \(1_A\) the indicator function (also the multiplication operator). \(\hat f(\xi)=\int e^{-ix\cdot\xi}f(x)dx\); \(\operatorname{spec}u=\operatorname{supp}\hat u\) for \(u\in\mathcal S'(\mathbb R^2)\); \(\widehat{m(D)u}=m\hat u\). \(F_h^\pm f(x)=(2\pi h)^{-1}\int e^{\pm ix\cdot y/h}f(y)dy\) is unitary on \(L^2(\mathbb R^2)\), \((F^+_h)^*=F^-_h\), and \(1_Q(D)=F_h^+1_{hQ}F_h^-\). \(\|\cdot\|\) without index is the \(L^2\) norm or the \(L^2\to L^2\) norm. \(\#\) counts elements. Sets are not assumed to be closed: if \(x\in A(r)\), there is \(a\in A\) with \(|x-a|\le1.01\,r\); in Sections 5 and 6 we write \(|x-a|\le r\) for this (all constants there leave room for the factor \(1.01\)).

---

## 1. Unique continuation: proof of Theorem C

The weight \(w\) and the cap \(E\) below are those of [BF, Section 2]; new are the Gaussian regularisation with \(\sigma=K/(\nu'r_0)\), the cut at \(|\xi|=D\), and hence a condition at a single scale \(D\) with the weak porosity (0.1).

**The weight.** Fix \(\psi\in\mathcal S(\mathbb R^2)\), \(\psi\ge0\), \(\operatorname{spec}\psi\subset B(0,1)\), \(a_*:=\inf_{B(0,1)}\psi>0\), \((1+|x|^2)\psi(x)\le1\) (e.g. a small multiple of \(|\check\kappa|^2\) with \(0\le\kappa\in C_0^\infty(B(0,\frac1{10}))\), \(\kappa\not\equiv0\)). Let \(\mathsf T_n\) be the \(n\)-th Chebyshev polynomial and, for a disk \(B(z,b)\),
\[ w(x)=\mathsf T_n\big(1+(1-|x'|^2)\psi(x')\big),\qquad x'=(x-z)/b . \]

(w1) \(|w|\le1\) outside \(B(z,b)\), because there \(0\le1+(1-|x'|^2)\psi(x')\le1\).
(w2) In \(B(z,b)\): \(|w|\le\exp(2n\sqrt{1-|x'|})\), and \(|w|\le4^n\) everywhere. Indeed \(\mathsf T_n(1+y)=\cosh(n\operatorname{arcosh}(1+y))\) with \(y=(1-|x'|^2)\psi\in[0,1]\), \(\operatorname{arcosh}(1+y)\le\sqrt{2y}\), \(y\le2(1-|x'|)\), \(\operatorname{arcosh}2<\log4\).
(w3) If \(1-|x'|\ge\tau\ge0\), then \(w(x)\ge\frac12\exp(n\sqrt{a_*\tau})\), because \(\operatorname{arcosh}(1+y)\ge\sqrt y\) on \([0,1]\) and \(y\ge a_*(1-|x'|)\).
(w4) \(w\) is a polynomial of degree \(n\) in the function \((1-|x'|^2)\psi(x')\), whose spectrum lies in \(B(0,1/b)\). So \(w\) is bounded and \(\operatorname{spec}w\subset B(0,n/b)\).

**Constants.** Given \((K,\nu)\) put \(\nu'=\nu/2\), \(b_\nu=C_K\log(2C_K/\nu')\), \(\delta=\big(\nu'\sqrt{a_*}/(40b_\nu)\big)^2\). Then \(\delta\le\frac1{16}\), and (LS) with \(\gamma=\nu'/2\) reads \(\|q\|_{L^2(\mathbb R)}\le e^{b_\nu(1+\ell\lambda)}\|q\|_{L^2(E)}\). Since \(\delta^{3/2}=\nu'^3a_*^{3/2}/(40b_\nu)^3\) and \(b_\nu\le C(1+\log(1/\nu))\), we can fix the absolute constant \(C_\#\) in (0.1) so that (0.1) implies
\[ K^2\delta^{3/2}\ \ge\ 1400\,\nu'^2 . \tag{1.1}\]

**Lemma 1.1.** Let \(Y\), \((K,\nu)\) be as in Theorem C. Let \(u\in H^{-m}(\mathbb R^2)\) for some integer \(m\ge0\), \(\operatorname{spec}u\subset Y(1)\), and \(u=0\) on \(\operatorname{int}B(y_0,r_0)\). Then \(u=0\) on \(\operatorname{int}B(y_0,(1+\frac\delta4)r_0)\).

*Proof.* Translate so that \(y_0=0\) (this does not change the spectrum). Let \(D\) be large and such that \(Y\) is \((K,\nu)\)-line-porous at \((0,D)\). Put \(\ell=D/K\), \(\sigma=K/(\nu'r_0)\), and
\[ \hat g(\xi)=e^{-|\xi|^2/(2\sigma D)}\hat u(\xi),\qquad g_1=1_{B(0,D)}(D)\,g,\qquad g_2=g-g_1 . \]
\(C\) denotes constants independent of \(D\). Since \(u\in H^{-m}\), for \(D\ge\max(1,m\sigma)\)
\[ \|g\|\le CD^m,\qquad \|g_2\|\le CD^m e^{-D/(2\sigma)}=CD^me^{-\nu'r_0\ell/2}. \tag{1.2}\]
Moreover \(g=u*G\), \(G(x)=\frac{\sigma D}{2\pi}e^{-\sigma D|x|^2/2}\). If \(|x|\le(1-\frac\delta{10})r_0\) and \(d_0=r_0-|x|\), then \(u=0\) near \(B(x,\frac34d_0)\), so \(g(x)=\langle u,\kappa_xG(x-\cdot)\rangle\) with a cutoff \(\kappa_x\) that vanishes on \(B(x,d_0/2)\) and equals 1 outside \(B(x,\frac34d_0)\); as \(|x''|^2/2\ge d_0^2/10+|x''|^2/10\) for \(|x''|\ge d_0/2\), estimating the \(H^m\) norm of \(\kappa_xG(x-\cdot)\) gives
\[ |g(x)|\le CD^{m+1}e^{-\sigma D(r_0-|x|)^2/10},\qquad |x|\le(1-\tfrac\delta{10})r_0. \tag{1.3}\]

*Porosity.* Let \(S=Y(1)\cap B(0,D)\); then \(\operatorname{spec}g_1\subset S\). *Every segment \(I\subset\mathbb R^2\) of length \(\ell\) contains a point \(\eta\) with \(\operatorname{dist}(\eta,S)\ge\nu'\ell\)* (if \(\nu\ell\ge2\)): if \(I\subset B(0,2D)\) use line porosity and \(\nu\ell-1\ge\nu'\ell\); otherwise \(|\eta|\ge2D-\ell\ge\frac32D\) for all \(\eta\in I\), and \(\frac12D\ge\nu'\ell\). Hence for \(\Omega:=\mathbb R^2\setminus S(\nu'\ell/2)\) and every line \(L\): \(|\Omega\cap L\cap I|\ge\frac{\nu'}2\ell\) for every segment \(I\subset L\) of length \(\ell\).

*The cap.* Fix a unit vector \(\theta\). Put \(r=(1-\frac\delta{10})r_0\), \(B=B(0,r)\), \(z=\frac r2\theta\), \(b=(\frac12+2\delta)r\), \(b'=(\frac12+\delta)r\), \(E=B(z,b)\setminus B\), \(E'=B(z,b')\setminus B\). If \(x\in E\), then \(r^2-r\,x\cdot\theta+\frac{r^2}4\le|x-z|^2\le b^2\), so \((1-3\delta)r\le x\cdot\theta\le(1+2\delta)r\): \(E\) lies in a slab of width \(5\delta r\) orthogonal to \(\theta\). Let \(n=\lfloor\nu'r\ell/4\rfloor\), \(w\) the weight for \(B(z,b)\), \(v=wg_1\in L^2\). As \(n/b\le2n/r\le\nu'\ell/2\), \(\operatorname{spec}v\subset S(\nu'\ell/2)\), i.e. \(\hat v=0\) on \(\Omega\). So \(\widehat{1_Ev}=-\widehat{1_{E^c}v}\) on \(\Omega\). On each line \(\{\tau\theta+\xi'\}\) the function \(\tau\mapsto\widehat{1_Ev}(\tau\theta+\xi')\) is the Fourier transform of a function supported in an interval of length \(5\delta r\); by (LS) on every such line, and Plancherel,
\[ \|v\|_{L^2(E)}\le e^{b_\nu(1+5\delta r\ell)}\,\|v\|_{L^2(E^c)} . \tag{1.4}\]

*The right-hand side.* \(E^c=B(z,b)^c\cup(B\cap B(z,b))\). By (w1) and (1.2), \(\|wg_1\|_{L^2(B(z,b)^c)}\le CD^m\). On \(B\cap B(z,b)\) we have \(|wg_1|\le|wg|+4^n|g_2|\), and \(4^n\|g_2\|\le CD^m\exp(\frac{\log4}4\nu'r\ell-\frac12\nu'r_0\ell)\le CD^m\). For \(x\in B\cap B(z,b)\) let \(d=r-|x|\ge0\) and \(q=d/r\). With \(x'=(x-z)/b\): \(1-|x'|=(b-|x-z|)/b\le(b+\frac r2-|x|)/b=(d+2\delta r)/b\le2q+4\delta\). By (w2) and (1.3) (\(r_0-|x|\ge r(q+\frac\delta{10})\))
\[ |w(x)g(x)|\le CD^{m+1}\exp\Big(2n\sqrt{2q+4\delta}-\tfrac1{10}\sigma Dr^2(q+\tfrac\delta{10})^2\Big). \]
The exponent is \(\le0\): since \(n\le\nu'rD/(4K)\), \(\sigma=K/(\nu'r_0)\), \(r/r_0\ge0.9\), it suffices that \(\nu'^2\sqrt{2q+4\delta}\le0.18K^2(q+\frac\delta{10})^2\). For \(q\le\delta\) the left side is \(\le2.45\,\nu'^2\sqrt\delta\) and the right side \(\ge0.0018K^2\delta^2\), so (1.1) suffices. For \(q\ge\delta\) the left side is \(\le2.45\nu'^2\sqrt q\), the right side \(\ge0.18K^2q^2\), and (1.1) suffices again. Altogether \(\|v\|_{L^2(E^c)}\le CD^{m+1}\).

*Conclusion.* On \(E'\): \(1-|x'|\ge1-b'/b\ge\delta\), so \(w\ge\frac12e^{n\sqrt{a_*\delta}}\) by (w3), and by (1.4)
\[ \|g_1\|_{L^2(E')}\le CD^{m+1}\exp\big(b_\nu+5b_\nu\delta r\ell-n\sqrt{a_*\delta}\big),\qquad 5b_\nu\delta=\tfrac18\nu'\sqrt{a_*\delta}. \]
Since \(n\ge\frac14\nu'r\ell-1\), the exponent is \(\le b_\nu+1-\frac18\nu'\sqrt{a_*\delta}\,rD/K\). Let \(D\to\infty\) along the scales at which \(Y\) is line-porous: \(\|g\|_{L^2(E')}\le\|g_1\|_{L^2(E')}+\|g_2\|\to0\), while \(g\to u\) in \(\mathcal S'\). So \(u=0\) on \(\operatorname{int}E'\); as \(B\subset\operatorname{int}B(0,r_0)\), \(u=0\) on \(\operatorname{int}B(\frac r2\theta,b')\). This holds for every \(\theta\). A point \(x\) with \(r\le|x|<(1+\delta)r\) lies in this open disk for \(\theta=x/|x|\). Hence \(u=0\) on \(\operatorname{int}B(0,(1+\delta)r)\), and \((1+\delta)(1-\frac\delta{10})\ge1+\frac\delta4\). \(\square\)

*Proof of Theorem C.* Let \(F=0\) on \(\operatorname{int}B(y_0,r_0)\), and \(R>0\). Choose \(\phi\in\mathcal S\) with \(\operatorname{spec}\phi\subset B(0,1)\) and without zeros in \(B(y_0,R)\): \(\phi(x)=\check\kappa((x-y_0)/R')\), \(R'=\max(R,1)\), \(\kappa\) as above (\(\operatorname{Re}\check\kappa>0\) on \(B(0,1)\)). Since \(F\) is tempered, it is a finite sum of derivatives of continuous functions of polynomial growth; so \(u=\phi F\in H^{-m}\) for some integer \(m\ge0\), and \(\operatorname{spec}u\subset Y(1)\). Apply Lemma 1.1 repeatedly to \(u\); \(\delta\) depends only on \(\nu\), not on the radius. So \(u=0\), \(F=0\) on \(\operatorname{int}B(y_0,R)\), and \(R\) is arbitrary. \(\square\)

---

## 2. Proof of Theorem B

### 2.1 Slowly varying weights

For \(N\in\mathbb N\) a function \(\rho:\mathbb R^2\to(0,1]\) is *\(N\)-slow* if \(\rho(x)\le(1+|x-y|)^N\rho(y)\) for all \(x,y\). Example: \((1+\operatorname{dist}(\cdot,A))^{-N}\). Put \(\|u\|_\rho^2=\int\rho|u|^2dx\).

**Lemma 2.1.** Let \(\mathcal H\) be a separable Hilbert space, \(P\) an even integer with \(2P\ge N+3\), and \(m:\mathbb R^2\to\mathcal H\) of class \(C^P\) with \(|\partial^am|_{\mathcal H}\le1\) for \(|a|\le P\). Then \(\int\rho\,|m(D)u|_{\mathcal H}^2dx\le C(N,P)\|u\|_\rho^2\) for all \(N\)-slow \(\rho\), \(u\in L^2\).

*Proof.* Let \(w_k(x)=(1+|x-k|^2)^{-P}\), \(k\in\mathbb Z^2\). First, \(\int w_k|m(D)u|^2_{\mathcal H}\le C\int w_k|u|^2\): by translation \(k=0\), and by duality this is equivalent to \(\|(1+|x|^2)^{P/2}m(D)^*g\|\le C\|(1+|x|^2)^{P/2}g\|\) for \(\mathcal H\)-valued \(g\), where \(\widehat{m(D)^*g}=\langle\hat g,m\rangle_{\mathcal H}\). On the Fourier side this is \(\|(1-\Delta)^{P/2}\langle\hat g,m\rangle\|\le C\|(1-\Delta)^{P/2}\hat g\|\), true by the Leibniz rule. Secondly \(\sum_k\rho(k)w_k(x)\) is comparable to \(\rho(x)\): keep one \(k\) with \(|x-k|\le1\) for the lower bound; for the upper bound use \(\rho(k)\le(1+|x-k|)^N\rho(x)\) and \(2P-N>2\). Multiply the first inequality by \(\rho(k)\) and sum. \(\square\) (If only \(|\partial^am|_{\mathcal H}\le C_a\) is known, apply the lemma to \(m/\max_aC_a\).)

Fix a real \(\phi\in\mathcal S(\mathbb R^2)\) with \(\operatorname{spec}\phi\subset B(0,1)\), \(\|\phi\|=1\), and \(\phi_k=\phi(\cdot-k)\). By Poisson summation (\(\operatorname{spec}\phi^2\subset B(0,2)\) contains no \(2\pi n\), \(0\ne n\in\mathbb Z^2\))
\[ \sum_{k\in\mathbb Z^2}\phi_k(x)^2=1\quad\text{for all }x . \tag{2.1}\]
For \(N\)-slow \(\rho\) this gives, with \(C=C(N)\) (for the lower bound keep the \(k\) with \(|x-k|\le R\), \(R\) so large that they contribute at least \(\frac12\) to (2.1)),
\[ C^{-1}\|u\|_\rho^2\le\sum_k\rho(k)\|\phi_ku\|^2\le C\|u\|_\rho^2 . \tag{2.2}\]

### 2.2 One step

**Lemma 2.2.** Let \((K,\nu)\) satisfy (0.1); let \(\alpha,p\in(0,1)\), \(r_0\in(0,\frac12)\), \(N\in\mathbb N\) and constants \(C_a\) (\(|a|\le N+4\)) be given. There are \(H\in\mathbb N\) and \(g_0\in(0,1)\), depending only on \(K,\nu,\alpha,p,r_0,N,(C_a)\), with the following property. Let \(A\subset\mathbb R^2\), \(A\neq\emptyset\), be such that each square \(k+[0,1]^2\), \(k\in\mathbb Z^2\), contains a disk of radius \(r_0\) disjoint from \(A\). Let \(Y\subset\mathbb R^2\) be closed and \(\mathcal G\subset Y\) such that
\[ \#\{i\in\{0,\dots,M-1\}:Y\text{ is }(K,\nu)\text{-line-porous at }(\xi,e^i)\}\ge\tfrac\alpha2M\quad\text{for all }\xi\in\mathcal G,\ 1\le M\le H. \tag{2.3}\]
Let \(m\in C^\infty(\mathbb R^2;[0,1])\), \(\operatorname{supp}m\subset\mathcal G(1)\), \(|\partial^am|\le C_a\). Let \(\rho=(1+\operatorname{dist}(\cdot,A))^{-N}\), \(\rho^+=(1+e\operatorname{dist}(\cdot,A))^{-N}\). If \(u\in L^2\), \(\operatorname{spec}u\subset Y\) and \(\|m(D)u\|_\rho\ge p\|u\|_\rho\), then \(\|u\|_{\rho^+}^2\le(1-g_0)\|u\|_\rho^2\).

*Proof.* Suppose not. Then for each \(n\in\mathbb N\) there are \(A_n,Y_n,\mathcal G_n,m_n,u_n\) as above with \(H=n\), \(\|u_n\|_{\rho_n}=1\), \(\|m_n(D)u_n\|_{\rho_n}\ge p\) and \(\|u_n\|_{\rho_n^+}^2>1-\frac1n\). Below \(c,C>0\) do not depend on \(n\); \(\psi_l\) is the indicator function of \(l+[0,1)^2\), \(l\in\mathbb Z^2\).

*Phase space energies.* Let \(a_n(k,l)=\|\psi_l(D)(\phi_ku_n)\|^2\). By (2.2), \(\sum_{k,l}\rho_n(k)a_n(k,l)\le C\).

*Good frequencies.* Let \(\mathcal L_n\) be the set of \(l\) with \(\operatorname{dist}(l,\operatorname{supp}m_n)\le3\). By (2.1) \(m_n(D)u_n=\sum_km_n(D)\phi_k(\phi_ku_n)\); since \(\operatorname{spec}\phi_k\subset B(0,1)\), nothing changes if \(\phi_ku_n\) is replaced by \(v_k=\sum_{l\in\mathcal L_n}\psi_l(D)(\phi_ku_n)\). So by Lemma 2.1, Cauchy–Schwarz (\(\sum_k|\phi_k|\le C\)) and slowness,
\[ p^2\le\Big\|m_n(D)\sum_k\phi_kv_k\Big\|_{\rho_n}^2\le C\int\rho_n\sum_k|\phi_k||v_k|^2\le C\sum_k\rho_n(k)\|v_k\|^2=C\sum_k\sum_{l\in\mathcal L_n}\rho_n(k)a_n(k,l). \]

*Holes.* Let \(B(x_k,r_0)\subset k+[0,1]^2\) be disjoint from \(A_n\), \(\eta\in C_0^\infty(B(0,\frac{r_0}2);[0,1])\), \(\eta=1\) on \(B(0,\frac{r_0}4)\), \(\eta_k=\eta(\cdot-x_k)\), \(b_n(k,l)=\|\psi_l(D)(\eta_ku_n)\|^2\). On \(B(x_k,\frac{r_0}2)\) we have \(\operatorname{dist}(\cdot,A_n)\ge\frac{r_0}2\), so \(\rho_n-\rho_n^+\ge c\rho_n\) there, and \(\sum_{k,l}\rho_n(k)b_n(k,l)=\sum_k\rho_n(k)\|\eta_ku_n\|^2\le C(\|u_n\|^2_{\rho_n}-\|u_n\|^2_{\rho_n^+})\le C/n\).

*Choice of a centre.* Let \(J=N+5\) and \(\langle k,l\rangle=1+|k|+|l|\). Put \(A^*_n(k,l)=\sum_{k',l'}\langle k-k',l-l'\rangle^{-J}a_n(k',l')\) and \(B^*_n\) likewise with \(b_n\). As \(\rho_n(k)\le(1+|k-k'|)^N\rho_n(k')\) and \(J-N>4\), \(\sum\rho_nA_n^*\le C\) and \(\sum\rho_nB_n^*\le C/n\). Hence for a small \(c>0\)
\[ \sum_k\sum_{l\in\mathcal L_n}\rho_n(k)\big(a_n(k,l)-cp^2A_n^*(k,l)-cp^2n\,B_n^*(k,l)\big)>0, \]
so there is \((k_n,l_n)\), \(l_n\in\mathcal L_n\), with \(a_n(k_n,l_n)>0\), \(A_n^*(k_n,l_n)\le(cp^2)^{-1}a_n(k_n,l_n)\), \(B^*_n(k_n,l_n)\le(cp^2n)^{-1}a_n(k_n,l_n)\).

*The limit.* Let \(F_n(x)=a_n(k_n,l_n)^{-1/2}e^{-il_n\cdot x}u_n(x+k_n)\). Then \(\|\psi_l(D)(\phi_kF_n)\|^2=a_n(k+k_n,l+l_n)/a_n(k_n,l_n)=:a'_n(k,l)\), so
\[ \sum_{k,l}\langle k,l\rangle^{-J}a_n'(k,l)\le(cp^2)^{-1},\qquad a_n'(0,0)=1. \]
Write \((f,g)=\int f\bar g\). For \(\chi\in\mathcal S\), by (2.1), \(|(F_n,\chi)|=|\sum_{k,l}(\psi_l(D)(\phi_kF_n),\psi_l(D)(\phi_k\chi))|\le(cp^2)^{-1/2}\big(\sum\langle k,l\rangle^J\|\psi_l(D)(\phi_k\chi)\|^2\big)^{1/2}\), a continuous seminorm on \(\mathcal S\). So a subsequence of \(F_n\) converges in \(\mathcal S'\) to some \(F\). The functions \(\widehat{\phi F_n}(\xi)=(F_n,\phi e^{i\xi\cdot x})\) converge uniformly on \([0,1]^2\) (equicontinuity), and \(\int_{[0,1]^2}|\widehat{\phi F_n}|^2=(2\pi)^2a'_n(0,0)=(2\pi)^2\); hence \(F\ne0\).

*Spectrum.* Pass to a subsequence such that the closed sets \(Y_n-l_n\) converge to a closed set \(Y_\infty\) (Kuratowski convergence; every sequence of closed sets has such a subsequence). Then \(\operatorname{spec}F\subset Y_\infty\). There is \(\xi_n\in\mathcal G_n\) with \(|\xi_n-l_n|\le5\); let \(\xi_n-l_n\to\xi_\infty\). If, for some \(i\ge0\), \(Y_n\) is \((K,\nu)\)-line-porous at \((\xi_n,e^i)\) for infinitely many \(n\), then \(Y_\infty\) is \((K,\nu)\)-line-porous at \((\xi_\infty,e^i)\): given \(\sigma\subset B(\xi_\infty,2e^i)\), apply the hypothesis to \(\sigma+\xi_n-l_n-\xi_\infty\) and take a limit point of the points obtained. By (2.3) with \(H=n\) therefore \(\#\{i<M:Y_\infty\text{ is line-porous at }(\xi_\infty,e^i)\}\ge\frac\alpha2M\) for every \(M\ge1\). So \(Y_\infty\) is \((K,\nu)\)-line-porous at \((\xi_\infty,e^i)\) for infinitely many \(i\).

*Vanishing.* Let \(\tilde x_n=x_{k_n}-k_n\in[0,1]^2\) converge to \(\tilde x\). For \(\chi\in C_0^\infty(\operatorname{int}B(\tilde x,\frac{r_0}8))\) and large \(n\), \((F_n,\chi)=(\eta(\cdot-\tilde x_n)F_n,\chi)\), and \(\sum_l\langle0,l\rangle^{-J}\|\psi_l(D)(\eta(\cdot-\tilde x_n)F_n)\|^2\le B_n^*(k_n,l_n)/a_n(k_n,l_n)\le(cp^2n)^{-1}\to0\). By Cauchy–Schwarz as above, \((F,\chi)=0\): \(F\) vanishes on a disk. By Theorem C, applied to \(e^{-i\xi_\infty\cdot x}F\) and \(Y_\infty-\xi_\infty\), \(F=0\). Contradiction. \(\square\)

### 2.3 Iteration with frequency weights

*Proof of Theorem B.* We may assume \(A\ne\emptyset\), \(T\ge2\). Let \(n=\lfloor T\rfloor\), \(p_1=\alpha/8\), and let \(H,g_0\) be the constants of Lemma 2.2 for \(\alpha\), \(p=p_1/4\), \(r_0/2\), \(N=1\) and the constants \(C_a\) below. For \(\xi\in Y_g\) let \(\Pi(\xi)\) be the set in (0.2), and
\[ \Pi^*(\xi)=\{j\in\{0,\dots,n-1\}:\ \#(\Pi(\xi)\cap[j,j+M))\ge\tfrac\alpha2M\ \text{ for }M=1,\dots,H\}. \]
*Then \(\#\Pi^*(\xi)\ge\frac\alpha2T-C_H\).* Call \(j\in\{0,\dots,n-1\}\setminus\Pi^*(\xi)\) weak; it has \(M(j)\le H\) with \(\#(\Pi\cap[j,j+M(j)))<\frac\alpha2M(j)\). Let \(j_1\) be the smallest weak number, \(j_2\) the smallest weak number \(\ge j_1+M(j_1)\), and so on. The intervals \([j_i,j_i+M(j_i))\) are disjoint, contain all weak numbers, and have total length \(\le n+H\). So \(\Pi(\xi)\) contains at most \(\frac\alpha2(n+H)\) weak numbers, and \(\#\Pi^*(\xi)\ge\alpha T-1-\frac\alpha2(n+H)\) (the \(1\) accounts for the possible element \(n\) of \(\Pi(\xi)\)).

For \(0\le j<n\) let \(\mathcal G_j=\{\xi\in Y_g:j\in\Pi^*(\xi)\}\) and let \(m_j\in C^\infty(\mathbb R^2;[0,1])\) be \(1\) on \(\mathcal G_j\), supported in \(\mathcal G_j(e^j)\), with \(|\partial^am_j|\le C_ae^{-j|a|}\), \(C_a\) absolute constants (mollify the indicator function of \(\mathcal G_j(\frac12e^j)\) at scale \(\frac14e^j\); the \(C_a\) do not depend on \(H\), although \(\mathcal G_j\) does). Let \(\rho_j(x)=(1+e^j\operatorname{dist}(x,A))^{-1}\), \(\|\cdot\|_j=\|\cdot\|_{\rho_j}\). After the dilation \(x\mapsto e^jx\), \(\xi\mapsto e^{-j}\xi\) Lemma 2.1 gives
\[ \|m_j(D)u\|_j\le C_4\|u\|_j,\qquad C_4\text{ absolute}, \tag{2.4}\]
and Lemma 2.2 applies to \(e^jA\), \(e^{-j}Y\), \(e^{-j}\mathcal G_j\): a square of side \(e^{-j}\) contains a disk of radius \(\frac12e^{-j}=e^{-s}\), \(s=j+\log2\le T\), hence a disk of radius \(\frac{r_0}2e^{-j}\) disjoint from \(A\).

Let \(0<\lambda\le1\), \(E_j=e^{-\lambda p_1}\big(1+(e^\lambda-1)m_j\big)\). **Claim:** if \(\lambda=\lambda(g_0,C_4)\) is small enough, then \(\|E_j(D)u\|_{j+1}\le\|u\|_j\) for all \(u\in L^2\) with \(\operatorname{spec}u\subset Y\), \(0\le j<n\). Indeed, \(\rho_{j+1}\le\rho_j\) and \(e^\lambda-1\le2\lambda\) give \(\|E_j(D)u\|_{j+1}\le e^{-\lambda p_1}(\|u\|_{j+1}+2\lambda\|m_j(D)u\|_j)\). If \(\|m_j(D)u\|_j<\frac{p_1}4\|u\|_j\), this is \(\le e^{-\lambda p_1}(1+\frac{\lambda p_1}2)\|u\|_j\le\|u\|_j\). Otherwise Lemma 2.2 and (2.4) bound it by \((1-\frac{g_0}2+2\lambda C_4)\|u\|_j\le\|u\|_j\), if \(\lambda\le g_0/(4C_4)\).

Let \(W=\prod_{j<n}E_j\), a smooth function bounded above and below by positive constants. For \(u\in L^2\) with \(\operatorname{spec}u\subset Y\), apply the claim to \(u\), \(E_0(D)u\), \(E_1(D)E_0(D)u\), …:
\[ \|1_AW(D)u\|\le\|W(D)u\|_n\le\|u\|_0\le\|u\| . \]
For \(\xi\in Y_g\): \(W(\xi)\ge e^{-\lambda p_1n+\lambda\#\Pi^*(\xi)}\ge e^{-\lambda C_H}e^{\lambda(\frac\alpha2-\frac\alpha8)T}\). Given \(v\) with \(\hat v=0\) a.e. outside \(Y_g\), take \(u=W(D)^{-1}v\) (\(\operatorname{spec}u\subset\overline{Y_g}\subset Y\)); then \(\|1_Av\|\le\|u\|\le e^{\lambda C_H}e^{-\frac38\lambda\alpha T}\|v\|\). \(\square\)

---
## 3. Round circles in the limit set

### 3.1 Notation and standard facts

\(\mathbb H^3=\mathbb C\times(0,\infty)\) with metric \((|dz|^2+dr^2)/r^2\) and distance \(d\). \(G=PSL_2(\mathbb C)\), \(G^\pm=\operatorname{Isom}(\mathbb H^3)\) (Möbius and anti-Möbius maps of \(\hat{\mathbb C}\)). For \(z\in\mathbb C\), \(t,u\in\mathbb R\): \(p_t(z)=(z,e^{-t})\), \(q_u=(0,e^u)\). A *circle* in \(\hat{\mathbb C}\) is a Euclidean circle or a line together with \(\infty\); \(\hat{\mathbb R}=\mathbb R\cup\{\infty\}\). \(P_C\) is the hyperbolic plane bounded by the circle \(C\). If \(C\) has centre \(c\) and radius \(R\), resp. is a line, then
\[ \sinh d((z,r),P_C)=\frac{\big||z-c|^2+r^2-R^2\big|}{2Rr},\qquad\text{resp.}\quad \sinh d((z,r),P_C)=\frac{\operatorname{dist}(z,C)}r. \tag{3.1}\]
\(\mathcal C\) is the set of all circles contained in \(\Lambda\). For \(g\in G^\pm\) the circles contained in \(g\Lambda\) are the circles \(gC\), \(C\in\mathcal C\). \(\operatorname{Hull}\) is the closed convex hull of \(\Lambda\) in \(\mathbb H^3\); if \(C\in\mathcal C\), then \(P_C\subset\operatorname{Hull}\).

(a) \(\Gamma\backslash\operatorname{Hull}\) is compact. (b) \(\Gamma\) has no parabolic element (a parabolic element would move points of \(\operatorname{Hull}\), on a geodesic ending at its fixed point, by arbitrarily small distances, which (a), discreteness and torsion-freeness exclude). (c) \(\operatorname{int}\Lambda=\emptyset\) (\(\hat{\mathbb C}\setminus\Lambda\) is non-empty, open, \(\Gamma\)-invariant and every orbit in it accumulates at every point of \(\Lambda\)). (d) *For every \(R\) there is a compact set \(\mathcal K_R\subset G^\pm\) such that for all \(g\in G^\pm\) with \(d(q_0,g\operatorname{Hull})\le R\) there is \(k\in\mathcal K_R\) with \(g\Lambda=k\Lambda\):* choose \(\gamma\in\Gamma\) moving \(g^{-1}q_0\) into a fixed compact set and \(k=g\gamma^{-1}\). If \(k_n\to k\) in \(G^\pm\), then \(k_n\Lambda\to k\Lambda\) in the Hausdorff metric of \(\hat{\mathbb C}\). (e) *There is an absolute \(R_*\) such that \(d(q_0,g\operatorname{Hull})\le R_*\) if \(g\Lambda\) contains a point \(z_1\) with \(|z_1|\le1\) and a point \(z_2\in\hat{\mathbb C}\) with \(|z_2|\ge2\)*: the geodesic with end points \(z_1,z_2\) meets the hemisphere \(|z|^2+r^2=\frac94\) at a point with \(r\ge\frac13\).

### 3.2 No tangent circles

**Lemma 3.1.** \(\Lambda\) does not contain two distinct circles that are tangent to each other.

*Proof.* Let \(u_s(z)=z+s\), \(U=\{u_s:s\in\mathbb R\}\subset G\), and
\[ \mathcal E=\{g\in G:\ g(\hat{\mathbb R})\subset\Lambda,\ g(\hat{\mathbb R}+i)\subset\Lambda\}. \]
If the lemma fails, then \(\mathcal E\neq\emptyset\) (move the point of tangency to \(\infty\), then use an affine map). \(\mathcal E\) is closed, \(\Gamma\mathcal E=\mathcal E=\mathcal EU\). For \(g\in\mathcal E\) we have \(g(q_0)\in gP_{\hat{\mathbb R}}\subset\operatorname{Hull}\); so by (a) \(\Gamma\backslash\mathcal E\) is a compact subset of \(\Gamma\backslash G\), invariant under right translation by \(U\). Let \(\mathcal Y\subset\Gamma\backslash\mathcal E\) be a minimal non-empty closed \(U\)-invariant subset. There are no periodic points: \(\Gamma gu_s=\Gamma g\), \(s\ne0\), would give the parabolic element \(gu_sg^{-1}\in\Gamma\).

Let \(Q=\{z\mapsto az+b:a>0,b\in\mathbb C\}\); \(Q\) normalises \(U\). If \(\varphi\in Q\), then \(\mathcal Y\varphi\) is again minimal, so \(\mathcal Y\varphi=\mathcal Y\) as soon as \(\mathcal Y\varphi\cap\mathcal Y\ne\emptyset\). Hence \(\mathcal S=\{\varphi\in Q:\mathcal Y\varphi=\mathcal Y\}\supset U\) is a closed subgroup of \(Q\).

*Claim: there are \(\varphi_k\in\mathcal S\setminus U\) with \(\varphi_k\to1\).* Fix \(y\in\mathcal Y\). The \(\omega\)-limit set of \(y\) under \(U\) is non-empty, closed and \(U\)-invariant, hence equal to \(\mathcal Y\). So there are \(s_n\to\infty\) with \(yu_{s_n}\to y\), i.e. \(yu_{s_n}=yg_n\) with \(g_n\in G\), \(g_n\to1\); \(g_n\notin U\) because \(y\) is not periodic; and \(yg_n\in\mathcal Y\). If \(g_n\in Q\) for infinitely many \(n\), then these \(g_n\) belong to \(\mathcal S\setminus U\) and the claim holds. Otherwise let \(g_n\notin Q\) for all \(n\), \(g_n(z)=(a_nz+b_n)/(c_nz+d_n)\), \(a_nd_n-b_nc_n=1\), \(a_n,d_n\to1\), \(b_n,c_n\to0\). Let \(0<\varsigma<\frac12\) and
\[ A_n(s)=|(c_ns+d_n)^{-2}-1|+|\operatorname{Im}g_n(s)|,\qquad s\ge0. \]
\(A_n\to0\) locally uniformly. On the other hand \(A_n\) exceeds \(\varsigma\) somewhere: if \(c_n\neq0\), either \(c_ns+d_n\) has a zero \(s>0\) or \((c_ns+d_n)^{-2}\to0\) for \(s\to\infty\); if \(c_n=0\), then \(g_n(z)=\frac{a_n}{d_n}z+\frac{b_n}{d_n}\) with \(\frac{a_n}{d_n}\notin\mathbb R\) (as \(g_n\notin Q\) and \(\frac{a_n}{d_n}\to1\)), and \(|\operatorname{Im}g_n(s)|\to\infty\). Let \(\sigma_n\) be the first \(s>0\) with \(A_n(s)=\varsigma\); then \(\sigma_n\to\infty\). Put \(r_n=\operatorname{Re}g_n(\sigma_n)\), \(\varphi^{(n)}=u_{-r_n}g_nu_{\sigma_n}\). From \(g(w)-g(w')=\frac{w-w'}{(cw+d)(cw'+d)}\)
\[ \varphi^{(n)}(z)=\frac z{(c_n\sigma_n+d_n)(c_nz+c_n\sigma_n+d_n)}+i\operatorname{Im}g_n(\sigma_n). \]
Along a subsequence \(c_n\sigma_n+d_n\to e\ne0\) (recall \(|(c_n\sigma_n+d_n)^{-2}-1|\le\varsigma\)), \(\operatorname{Im}g_n(\sigma_n)\to b\in\mathbb R\), so \(\varphi^{(n)}\to\varphi\), \(\varphi(z)=e^{-2}z+ib\). Moreover \(g_n(\sigma_n)/\sigma_n=(a_n+b_n/\sigma_n)/(c_n\sigma_n+d_n)\to1/e\), and its imaginary part tends to \(0\) because \(|\operatorname{Im}g_n(\sigma_n)|\le\varsigma\). So \(e\in\mathbb R\), \(e^{-2}>0\), \(\varphi\in Q\). Also \(|e^{-2}-1|+|b|=\varsigma\), so \(\varphi\notin U\). Finally \(yg_nu_{\sigma_n}=(yu_{r_n})\varphi^{(n)}\) with \(yg_nu_{\sigma_n},yu_{r_n}\in\mathcal Y\); passing to a limit, \(y''\varphi\in\mathcal Y\) for some \(y''\in\mathcal Y\). So \(\varphi\in\mathcal S\setminus U\), and \(\varphi\to1\) as \(\varsigma\to0\). This proves the claim.

By the claim the closed subgroup \(\mathcal S\) of the Lie group \(Q\) has dimension \(\ge2\), so it contains a one-parameter group \(\varphi^\tau(z)=a_\tau z+b_\tau\), \(\tau\in\mathbb R\), that is not contained in \(U\). Take \(g\) with \(\Gamma g\in\mathcal Y\). Then \(g\varphi^\tau\in\mathcal E\), so \(g^{-1}\Lambda\) contains \(\varphi^\tau(\mathbb R)=\mathbb R+i\operatorname{Im}b_\tau\) and \(\varphi^\tau(\mathbb R+i)=\mathbb R+i(a_\tau+\operatorname{Im}b_\tau)\) for all \(\tau\). The two functions \(\operatorname{Im}b_\tau\), \(a_\tau+\operatorname{Im}b_\tau\) are not both constant (otherwise \(\varphi^\tau\in U\)). By continuity \(g^{-1}\Lambda\) contains an open set, against (c). \(\square\)

### 3.3 Blow-up near a circle

**Lemma 3.2.** Let \(k\in G^\pm\), \(\hat{\mathbb R}\subset k\Lambda\). There are no \(e_n\in G\), \(\nu_n\ge0\) with \(e_n\to1\), \(e_n(\hat{\mathbb R})\ne\hat{\mathbb R}\), \(e_n([0,1])\subset(k\Lambda)(\nu_n)\), and \(\nu_n/\eta_n\to0\), where \(\eta_n=\max_{x\in[0,1]}|\operatorname{Im}e_n(x)|>0\).

*Proof.* Suppose there are. Write \(e_n(x)=(\alpha_nx+\beta_n)/(\gamma_nx+\delta_n)\) with \(\gamma_nx+\delta_n\to1\) on \([0,1]\). For real \(x\), \(\operatorname{Im}e_n(x)=q_n(x)/|\gamma_nx+\delta_n|^2\) with a real polynomial \(q_n\) of degree \(\le2\). Along a subsequence \(q_n/\eta_n\to q\not\equiv0\). Fix \(x_*\in(0,1)\) with \(q(x_*)\ne0\), so \(|\operatorname{Im}e_n(x_*)|\ge c\eta_n\), \(c>0\). Define \(t_n\to\infty\) by \(e^{t_n}|\operatorname{Im}e_n(x_*)|=1\) and \(\Delta_n(z)=e^{t_n}(z-\operatorname{Re}e_n(x_*))\). Since \(e_n'(x_*)\to1\), for every \(s\in\mathbb R\)
\[ \Delta_n\big(e_n(x_*+e^{-t_n}s)\big)=\pm i+e_n'(x_*)s+O(e^{-t_n}s^2)\ \longrightarrow\ s\pm i \]
(constant sign along a subsequence), and these points have distance \(\le e^{t_n}\nu_n\le\nu_n/(c\eta_n)\to0\) from \(\Delta_nk\Lambda\). Moreover \(\hat{\mathbb R}\subset\Delta_nk\Lambda\), so \(q_0\in\Delta_nk\operatorname{Hull}\), and by (d) \(\Delta_nk\Lambda=k_n'\Lambda\) with \(k_n'\) in a compact set; let \(k'_n\to k'\) along a subsequence. Then \(\hat{\mathbb R}\subset k'\Lambda\) and \(\hat{\mathbb R}\pm i\subset k'\Lambda\): two distinct circles, tangent at \(\infty\). This contradicts Lemma 3.1. \(\square\)

**Lemma 3.3.** (i) If \(g\in G^\pm\) and \(g\Lambda\) contains a non-degenerate arc of a circle \(S\), then \(S\subset g\Lambda\).
(ii) *(linear rate; \((g\Lambda)(r)\) is the Euclidean \(r\)-neighbourhood of \(g\Lambda\setminus\{\infty\}\), and \(g\Lambda\not\subset B(p,2\ell)\) holds in particular if \(\infty\in g\Lambda\))* There are \(c_0\in(0,\frac12]\), \(C_0\ge1\), depending only on \(\Lambda\), such that: if \(g\in G^\pm\), \(\sigma\subset\mathbb C\) is a segment of length \(\ell\) with end point \(p\), \(g\Lambda\not\subset B(p,2\ell)\), \(0\le\nu\le c_0\), and \(\sigma\subset(g\Lambda)(\nu\ell)\), then there is a circle \(C\subset g\Lambda\) with \(\sigma\subset C(C_0\nu\ell)\).
(iii) *(local finiteness)* Every compact subset of \(\mathbb H^3\) meets only finitely many of the planes \(P_C\), \(C\in\mathcal C\).

*Proof.* (i) We may assume \(S=\hat{\mathbb R}\), \([0,1]\subset g\Lambda\). Let \(\Delta_t(z)=e^t(z-\frac12)\), \(t\ge1\). Then \(\Delta_tg\Lambda\ni\pm1\), so \(q_0\in\Delta_tg\operatorname{Hull}\) and \(\Delta_tg\Lambda=k_t\Lambda\) with \(k_t\) in a compact set. Let \(k_{t_n}\to k\), \(t_n\to\infty\). As \([-\frac12e^{t_n},\frac12e^{t_n}]\subset k_{t_n}\Lambda\), \(\hat{\mathbb R}\subset k\Lambda\). Put \(e_n=kk_{t_n}^{-1}\to1\) (\(e_n\in G\) for large \(n\)). Then \(e_n([0,1])\subset k\Lambda\). By Lemma 3.2 with \(\nu_n=0\), \(e_n(\hat{\mathbb R})=\hat{\mathbb R}\) for large \(n\); so \(\hat{\mathbb R}=e_n^{-1}(\hat{\mathbb R})\subset k_{t_n}\Lambda=\Delta_{t_n}g\Lambda\), and \(\hat{\mathbb R}\subset g\Lambda\).

(ii) By an affine map we may assume \(p=0\), \(\sigma=[0,1]\), \(\ell=1\). Then \(g\Lambda\) has a point in \(B(0,1)\) (within distance \(\nu\le\frac12\) of \(\frac12\in\sigma\)) and one outside \(B(0,2)\), so by (e), (d) we may assume \(g\in\mathcal K_{R_*}\). Suppose (ii) fails for \(c_0=\frac1n\), \(C_0=n\), for every \(n\ge2\): there are \(k_n\in\mathcal K_{R_*}\), \(\nu_n\le\frac1n\), \([0,1]\subset(k_n\Lambda)(\nu_n)\), but \([0,1]\not\subset C(n\nu_n)\) for every circle \(C\subset k_n\Lambda\). Let \(k_n\to k\) (subsequence). Then \([0,1]\subset k\Lambda\), and \(\hat{\mathbb R}\subset k\Lambda\) by (i). Put \(e_n=kk_n^{-1}\to1\), \(S_n=e_n^{-1}(\hat{\mathbb R})\subset k_n\Lambda\). If \(e_n(\hat{\mathbb R})=\hat{\mathbb R}\), then \(S_n=\hat{\mathbb R}\supset[0,1]\), which was excluded. So \(\eta_n:=\max_{[0,1]}|\operatorname{Im}e_n|>0\). For large \(n\) the maps \(e_n^{\pm1}\) have Lipschitz constant \(\le2\) near \([0,1]\); hence \([0,1]\subset S_n(2\eta_n)\), so \(2\eta_n>n\nu_n\), and \(e_n([0,1])\subset(k\Lambda)(2\nu_n)\). This contradicts Lemma 3.2.

(iii) Suppose infinitely many distinct \(C_n\in\mathcal C\) have planes meeting a compact set. Along a subsequence \(C_n\to C\), a circle, \(C\subset\Lambda\), and \(C_n\ne C\) (omit one index if necessary). Let \(g\in G\), \(g(C)=\hat{\mathbb R}\). As \(G\) acts transitively on circles, with open orbit maps, there are \(e_n\in G\), \(e_n\to1\), \(e_n(\hat{\mathbb R})=g(C_n)\ne\hat{\mathbb R}\). Then \(e_n([0,1])\subset g\Lambda\) contradicts Lemma 3.2 (\(\nu_n=0\)). \(\square\)

(So the circles in \(\Lambda\) always form finitely many \(\Gamma\)-orbits: "finitely many classes" is no restriction.)

By (iii), (a) and \(\Gamma\)-invariance, for every \(R\)
\[ N(R):=\sup\big\{\#\{C\in\mathcal C:P_C\cap B_{\mathbb H^3}(p,R)\ne\emptyset\}:\ d(p,\operatorname{Hull})\le R\big\}<\infty . \tag{3.2}\]

**Lemma 3.4 (ball porosity).** There is \(r_\Lambda\in(0,\frac14)\) such that for every \(g\in G^\pm\) every disk of radius \(\varrho>0\) in \(\mathbb C\) contains a disk of radius \(r_\Lambda\varrho\) disjoint from \(g\Lambda\).

*Proof.* By affine maps we may consider \(B(0,1)\) only. If the lemma fails there are \(g_n\) such that \(g_n\Lambda\) meets every disk of radius \(\frac1n\) in \(B(0,1)\). For large \(n\), \(g_n\Lambda\) has points near \(\pm\frac12\), so \(d(q_0,g_n\operatorname{Hull})\) is bounded and \(g_n\Lambda=k_n\Lambda\), \(k_n\to k\) along a subsequence. Then \(B(0,1)\subset k\Lambda\), against (c). \(\square\)

### 3.4 Good times

From now on \(\infty\notin\Lambda\) (rotate \(\mathbb S^2=\hat{\mathbb C}\), i.e. conjugate \(\Gamma\) by a rotation), so \(\Lambda\subset\mathbb C\) is bounded and all \(C\in\mathcal C\) are Euclidean circles. Constants called "depending on \(\Lambda\)" may depend on \(\Gamma\) and this normalisation. Fix
\[ \varepsilon=\tfrac1{100}, \]
a compact \(\mathcal K_0\subset\mathbb H^3\) with \(\Gamma\mathcal K_0\supset\operatorname{Hull}\), and \(c_\Lambda\in(0,1)\) with \(\mathcal K_0\subset\{(z,r):r\ge c_\Lambda\}\).

**Lemma 3.5.** Let \(0<\varepsilon'\le\varepsilon\), \(L'\ge1\). There are \((K,\nu)\) satisfying (0.1) and \(c_3\in(0,1)\), depending only on \(\Lambda,\varepsilon',L'\), such that: if \(g\in G^\pm\), \(0\in g\Lambda\not\subset B(0,2)\), and there is no circle \(C\subset g\Lambda\) with \(d(q_u,P_C)\le\varepsilon'\) for all \(u\in[0,L']\), then for every \(D\in[c_3/e,c_3]\) every segment \(\sigma\subset B(0,3D)\) of length \(D/K\) contains a point \(\eta\) with \(\operatorname{dist}(\eta,g\Lambda)\ge2\nu D/K\).

*Proof.* Let \(c_3=\varepsilon'/40\), \(R_3=10e^{L'}/\varepsilon'\). *A circle \(C\subset g\Lambda\) that meets \(B(0,4c_3)\) is a Euclidean circle of radius \(R<R_3\).* Otherwise let \(z_0\in C\), \(|z_0|\le4c_3=\varepsilon'/10\). If \(C\) has centre \(c\) and radius \(R\ge R_3\), then \(\big||c|-R\big|\le|z_0|\), and by (3.1) for \(u\in[0,L']\)
\[ \sinh d(q_u,P_C)\le\frac{|z_0|(2R+|z_0|)+e^{2u}}{2Re^u}\le|z_0|\Big(1+\frac{|z_0|}{2R}\Big)+\frac{e^{L'}}{2R}<\varepsilon' ; \]
if \(C\) is a line, \(\sinh d(q_u,P_C)\le|z_0|e^{-u}<\varepsilon'\). Both contradict the hypothesis.

Let \(D\in[c_3/e,c_3]\), \(K\ge2\), \(\ell=D/K\), \(\sigma\subset B(0,3D)\) a segment of length \(\ell\) with end points \(p,p'\) and midpoint \(m\), and suppose \(\sigma\subset(g\Lambda)(2\nu\ell)\), \(2\nu\le c_0\), \(2C_0\nu\le\frac18\). As \(g\Lambda\not\subset B(0,2)\supset B(p,2\ell)\), Lemma 3.3(ii) gives a circle \(C\subset g\Lambda\) with \(\sigma\subset C(\omega)\), \(\omega=2C_0\nu\ell\). \(C\) meets \(B(0,3D+\omega)\subset B(0,4c_3)\), so its radius \(R\) is \(<R_3\). If \(\omega>R\), then \(\sigma\subset B(c,2\omega)\), \(\ell\le4\omega\le\frac12\ell\), impossible. If \(\omega\le R\), then \(|p-c|^2+|p'-c|^2=2|m-c|^2+\frac12\ell^2\) gives \(2(R+\omega)^2\ge2(R-\omega)^2+\frac12\ell^2\), so \(\omega\ge\ell^2/(16R)\), i.e. \(2C_0\nu\ge\ell/(16R_3)\ge c_3/(16eKR_3)\). So with \(\nu:=c_1/K\), \(c_1:=c_3/(64eC_0R_3)\), the supposition is impossible for all \(K\ge K_0(\Lambda,\varepsilon',L')\). Since \(K^2\nu=c_1K\), (0.1) holds if \(K\) is large. Fix such a \(K\). \(\square\)

For \(x\in\Lambda\) and \(C\in\mathcal C\) let \(I_C(x)=\{t\in\mathbb R:d(p_t(x),P_C)\le\varepsilon\}\). By (3.1) this is \(\{t:|ae^t+e^{-t}|\le2R\sinh\varepsilon\}\), \(a=|x-c|^2-R^2\): *a closed interval or empty* (\(ae^t+e^{-t}\) is convex and positive if \(a\ge0\), decreasing if \(a<0\)).

**Definition 3.6.** Let \(L\in\mathbb N\), \(x\in\Lambda\). An integer \(t\ge L\) is *\(L\)-good for \(x\)* if there is no \(C\in\mathcal C\) with \([t-L,t]\subset I_C(x)\).

**Lemma 3.7 (change of base point).** For \(y_0\in\Lambda\) let \(G_{y_0}(x)=2(y_0-x)/|y_0-x|^2\), an element of \(G^\pm\) with \(G_{y_0}(y_0)=\infty\). There is \(t_1=t_1(\Lambda,L)\) such that: if \(x,y_0\in\Lambda\), \(|x-y_0|\ge c_\Lambda/5\), \(t\ge t_1\) is \(L\)-good for \(x\), \(z=G_{y_0}(x)\), \(\theta=\log(|x-y_0|^2/2)\) and \(t^*=\lceil t+\theta\rceil\), then there is no circle \(C'\subset G_{y_0}\Lambda\) with \(d(p_s(z),P_{C'})\le\varepsilon/2\) for all \(s\in[t^*-L-1,t^*]\).

*Proof.* The isometry of \(\mathbb H^3\) that extends \(G_{y_0}\) is \((x,r)\mapsto2(y_0-x,r)/(|y_0-x|^2+r^2)\). From this, \(d(G_{y_0}(p_s(x)),p_{s+\theta}(z))=2\operatorname{arsinh}\frac{e^{-s}}{2|x-y_0|}\le\frac5{c_\Lambda}e^{-s}\) for all \(s\). If \(C'=G_{y_0}(C)\) were as excluded, then, since \([t-L,t]+\theta\subset[t^*-L-1,t^*]\), \(d(p_s(x),P_C)\le\frac\varepsilon2+\frac5{c_\Lambda}e^{-(t-L)}\le\varepsilon\) for \(s\in[t-L,t]\), \(t\ge t_1\): \(t\) would not be good. \(\square\)

### 3.5 Planar intervals

**Lemma 3.8.** Let \(C\) be a Euclidean circle of radius \(R\), \(x\in\mathbb C\), \(I=\{t:d(p_t(x),P_C)\le\varepsilon\}\), and \(u,v\in I\), \(v\ge u+1\). Then \(R\ge20e^{-u}\) and \(\operatorname{dist}(x,C)\le e^{-v}\). If moreover \(u-1\notin I\), then \(R\le200e^{-u}\).

*Proof.* Let \(c\) be the centre, \(a=|x-c|^2-R^2\), \(s=\sinh\varepsilon\in(0.01,0.0101)\). From \(v\in I\): \(|a|e^v\le2Rs+e^{-v}\). From \(u\in I\): \(e^{-u}\le2Rs+|a|e^u\le2Rs+e^{u-v}(2Rs+e^{-v})\), so \(e^{-u}(1-e^{-2})\le2Rs(1+e^{-1})\) and \(R\ge30e^{-u}\). Next \(\operatorname{dist}(x,C)=|a|/(|x-c|+R)\le|a|/R\le2se^{-v}+e^{-2v}/R\le e^{-v}\). If \(u-1\notin I\), then \(2Rs<|a|e^{u-1}+e^{1-u}\le e^{u-1-v}(2Rs+e^{-v})+e^{1-u}\), so \(2Rs(1-e^{-2})\le e^{-u}(e^{-3}+e)\) and \(R\le200e^{-u}\). \(\square\)

---
## 4. Tools for \(B_\chi(h)\)

\(T:=\log(1/h)\). \(\Lambda\subset\mathbb C\) is bounded. For \(\chi\in C_0^\infty(\{(x,y)\in\mathbb C^2:x\ne y\})\) let now
\[ B_\chi v(x)=(2\pi h)^{-1}\int_{\mathbb C}e^{i\Phi(x,y)/h}\chi(x,y)v(y)\,dy,\qquad \Phi(x,y)=\log|x-y|^2 . \]
Transposition: with \(\chi^\top(x,y)=\chi(y,x)\) and measurable \(X,Y\subset\mathbb C\)
\[ \|1_XB_\chi1_Y\|=\|1_YB_{\chi^\top}1_X\| , \tag{4.1}\]
because \(B_\chi^*\) has the kernel \((2\pi h)^{-1}e^{-i\Phi(x,y)/h}\overline{\chi(y,x)}\), the complex conjugate of the kernel of \(B_{\chi^\top}\).

### 4.1 Reduction to the plane and to a fixed distance from the diagonal

**Lemma 4.1.** Suppose there are \(\beta>0\), \(\rho\in(0,1)\) such that for all \(C_1\ge1\), \(\chi\in C_0^\infty(\{(x,y)\in\mathbb C^2:|x-y|>c_\Lambda\})\) there is \(C\) with \(\|1_{\Lambda(C_1h^\rho)}B_\chi1_{\Lambda(C_1h^\rho)}\|_{L^2(\mathbb C)\to L^2(\mathbb C)}\le Ch^\beta\) for \(0<h<1\). Then Theorem A holds with the same \(\beta,\rho\).

*Proof.* *From \(\mathbb S^2\) to \(\mathbb C\).* Under the stereographic projection \(|y-y'|^2=4|x-x'|^2/((1+|x|^2)(1+|x'|^2))\), \(dy=4(1+|x|^2)^{-2}dx\), so \(B_\chi\) on \(L^2(\mathbb S^2)\) is unitarily equivalent to \(M_1B_{\chi'}M_2\) on \(L^2(\mathbb C)\), with multiplication operators \(M_i\) by functions of modulus 1 and \(\chi'\) smooth, supported off the diagonal; small neighbourhoods of \(\Lambda\) are bounded in \(\mathbb C\), so for small \(h\) we may cut \(\chi'\) off to compact support, and the \(r\)-neighbourhoods of \(\Lambda\) in \(\mathbb S^2\) and in \(\mathbb C\) are comparable (this only changes \(C_1\)).

*Distance to the diagonal.* Let \(\chi\in C_0^\infty(\{x\neq y\})\), \((x_0,y_0)\in\operatorname{supp}\chi\cap(\Lambda\times\Lambda)\). The geodesic with end points \(x_0,y_0\) lies in \(\operatorname{Hull}\); for a suitable \(\gamma\in\Gamma\) its image meets \(\mathcal K_0\), so its maximal height \(\frac12|\gamma x_0-\gamma y_0|\) is \(\ge c_\Lambda\). Hence a neighbourhood \(U\times V\) of \((x_0,y_0)\) is mapped by \(\gamma\times\gamma\) to a bounded subset of \(\{|x-y|>c_\Lambda\}\). By compactness \(\chi=\sum_{i\le q}\chi_i+\chi_\infty\), \(\chi_i\) supported in such neighbourhoods, \(\gamma=\gamma_i\), and \(\chi_\infty=0\) near \(\Lambda\times\Lambda\) (it does not contribute for small \(h\)). With the unitary operator \(U_\gamma v(x)=|\gamma'(x)|v(\gamma x)\) and \(|\gamma x-\gamma y|^2=|\gamma'(x)||\gamma'(y)||x-y|^2\) one finds \(B_{\chi_i}=U_{\gamma}M_1B_{\tilde\chi_i}M_2U_\gamma^{-1}\), \(|M_1|=|M_2|=1\), \(\tilde\chi_i(\gamma x,\gamma y)=\chi_i(x,y)|\gamma'(x)|^{-1}|\gamma'(y)|^{-1}\). As \(\gamma_i\) maps \(\Lambda(r)\cap(U\cup V)\) into \(\Lambda(C_ir)\), \(\|1_{\Lambda(r)}B_{\chi_i}1_{\Lambda(r)}\|\le\|1_{\Lambda(C_ir)}B_{\tilde\chi_i}1_{\Lambda(C_ir)}\|\). For \(h\) bounded below all norms are bounded. \(\square\)

**From now on \(\chi\in C_0^\infty(\{|x-y|>c_\Lambda\})\), \(c_9:=c_\Lambda/10\).** This normalisation makes all constants that enter the exponents independent of \(\chi\).

### 4.2 Localisation and linearisation

For \(y_0\in\mathbb C\) let \(G_{y_0}(x)=\nabla_y\Phi(x,y_0)=2(y_0-x)/|y_0-x|^2\), as in Lemma 3.7. On \(\{c_\Lambda/5\le|x-y_0|\le C\}\) the map \(G_{y_0}\) and its inverse are smooth with uniform bounds; \(|\det DG_{y_0}(x)|=4|x-y_0|^{-4}\).

**Lemma 4.2.** Let \(\eta\in(0,\frac1{10})\), \(M_0\ge1\), \(0\le a<b\le\frac{T+a}2\), \(b-a\ge2\eta T\). Let \(X,Y\) be measurable subsets of a fixed disk \(B(0,R_0)\), and \(Y_*\subset\mathbb C\) closed such that \(Y':=Y(h^{-\eta}e^{-(T-a)})\subset Y_*(c_9e^{-(T-b)})\). Let \(X'=X(h^{-\eta}e^{-b})\). Then
\[ \|1_XB_\chi1_Y\|\le C\sup_{x_0,y_0}\big\|1_{G_{y_0}(X'\cap B(x_0,c_9e^{-a}))}\,F_h^+\,1_{Y'\cap B(y_0,3c_9e^{-(T-b)})}\big\|+Ch^{M_0}, \]
where the supremum is over \(x_0\in\mathbb C\), \(y_0\in Y_*\) such that \(c_\Lambda/4\le|x-y|\le4R_0+4\) for all \(x\in B(x_0,c_9e^{-a})\), \(y\in B(y_0,3c_9e^{-(T-b)})\), and \(C=C(\chi,\Lambda,R_0,\eta,M_0)\).

*Proof.* *Non-stationary phase:* if \(\varphi\) is real, \(|\nabla\varphi|\ge\mu\) and \(|\partial^\alpha\varphi|\le C_\alpha\mu\) (\(|\alpha|\ge1\)) on the support (in a fixed ball) of \(\kappa\), \(|\partial^\alpha\kappa|\le C_\alpha\varrho^{-|\alpha|}\), \(\varrho\le1\), then \(|\int e^{i\varphi/h}\kappa|\le C_M(h/(\mu\varrho))^M\) for all \(M\). It is used for \(\varphi(x)=\Phi(x,y)-\Phi(x,y')\) with \(\mu=c|y-y'|\) (and the same with \(x,y\) exchanged): \(|\nabla\varphi|=2|y-y'|/(|x-y||x-y'|)\), and \(\frac1{x-y}-\frac1{x-y'}=\frac{y-y'}{(x-y)(x-y')}\) gives the upper bounds for the derivatives.

Take \(\psi_X\in C^\infty(\mathbb C;[0,1])\), \(\psi_X=1\) on \(X\), \(\operatorname{supp}\psi_X\subset X'\), \(|\partial^\alpha\psi_X|\le C_\alpha(h^{-\eta}e^{-b})^{-|\alpha|}\), and \(\psi_Y\) for \(Y,Y'\) at scale \(h^{-\eta}e^{-(T-a)}\). Take partitions of unity \(\sum_j\theta_j(x)=1\), \(\sum_k\omega_k(y)=1\) with values in \([0,1]\), \(\operatorname{supp}\theta_j\subset B(x_j,c_9e^{-a})\), \(\operatorname{supp}\omega_k\subset B(y_k,c_9e^{-(T-b)})\), bounded overlap, natural derivative bounds. Let \(B_{jk}=\theta_j\psi_XB_\chi\psi_Y\omega_k\). Only \(O(h^{-4})\) indices matter.

If \(|y_k-y_{k'}|\ge4c_9e^{-(T-b)}\), the kernel of \(\omega_k\psi_YB_\chi^*\psi_X^2B_\chi\psi_Y\omega_{k'}\) is \(O(h^\infty)\): \(\mu\ge ce^{-(T-b)}\), \(\varrho=ch^{-\eta}e^{-b}\), \(h/(\mu\varrho)\le Ch^\eta\). If \(|x_j-x_{j'}|\ge4c_9e^{-a}\), then \(B_{jk}B_{j'k}^*=O(h^\infty)\): \(\mu\ge ce^{-a}\), \(\varrho=c\min(h^{-\eta}e^{-(T-a)},e^{-(T-b)})=ch^{-\eta}e^{-(T-a)}\), again \(h/(\mu\varrho)\le Ch^\eta\). Therefore
\[ \|\psi_XB_\chi\psi_Yf\|^2\le C\sum_k\|\psi_XB_\chi\psi_Y\omega_kf\|^2+O(h^\infty)\|f\|^2\le C\sum_k\sum_j\|B_{jk}f\|^2+O(h^\infty)\|f\|^2 . \]
For fixed \(k\) let \(V_kf=(B_{jk}f)_j\). \(V_kV_k^*\) is the operator matrix \((B_{jk}B_{j'k}^*)_{j,j'}\) with a bounded number of entries per row that are not \(O(h^\infty)\); so \(\|V_k\|^2\le C\sup_j\|B_{jk}\|^2+O(h^\infty)\). As \(V_kf=V_k1_{\operatorname{supp}\omega_k}f\), summation over \(k\) gives \(\|1_XB_\chi1_Y\|\le C\sup_{jk}\|B_{jk}\|+O(h^\infty)\).

Let \(B_{jk}\neq0\). There is \((x,y)\in\operatorname{supp}\chi\), \(x\in B(x_j,c_9e^{-a})\), \(y\in Y'\cap B(y_k,c_9e^{-(T-b)})\), and \(y_0\in Y_*\) with \(B(y_k,c_9e^{-(T-b)})\subset B(y_0,3c_9e^{-(T-b)})\). Put \(x_0=x_j\); all \(x'\in B(x_0,c_9e^{-a})\), \(y'\in B(y_0,3c_9e^{-(T-b)})\) satisfy \(|x'-y'|\ge c_\Lambda-2c_9-4c_9\ge c_\Lambda/4\). On this set write \(y=y_0+e^{-(T-b)}y'\), \(|y'|\le3c_9<1\), and
\[ \Phi(x,y)=\Phi(x,y_0)+G_{y_0}(x)\cdot(y-y_0)+r(x_0,y)+hR(x,y'),\qquad hR=r(x,y)-r(x_0,y), \]
\(r\) the second order Taylor remainder in \(y\). Since \(\nabla_xr\) vanishes to second order at \(y=y_0\) and \(b\le\frac{T+a}2\), all \(y'\)-derivatives of \(R\) are bounded by \(Ch^{-1}e^{-a}e^{-2(T-b)}\le C\). This holds also for \(|y'|\le4c_9\), where \(|x-y|\ge c_\Lambda-2c_9-5c_9>0\). So \(\chi(x,y)e^{iR(x,y')}\), multiplied by a fixed cutoff in \(y'\) that is 1 for \(|y'|\le3c_9\) and 0 for \(|y'|\ge4c_9\), is smooth in \(y'\) with bounds uniform in \(x,h,a,b\), and has a Fourier expansion \(\sum_{n\in\mathbb Z^2}\kappa_n(x)e^{in\cdot y'}\) for \(|y'|\le3c_9\) with \(|\kappa_n(x)|\le C_M(1+|n|)^{-M}\). Thus, for \(f\) supported in \(Y'\cap B(y_0,3c_9e^{-(T-b)})\) and \(x\in X'\cap B(x_0,c_9e^{-a})\), \(B_\chi f(x)\) is a sum over \(n\) of functions \(\kappa_n(x)e^{i(\Phi(x,y_0)-G_{y_0}(x)\cdot y_0)/h}(F_h^+f_n)(G_{y_0}(x))\), \(|f_n|=|f|\). The change of variables \(z=G_{y_0}(x)\) has Jacobian bounded above and below. This gives the lemma. \(\square\)

### 4.3 A curved circle against an arbitrary circle or line

**Lemma 4.3.** Let \(0<r_1\le1\le r_2\). There is \(C=C(r_1,r_2)\) such that for \(0<h\le1\), \(M\ge1\), every circle \(S\subset\mathbb C\) of radius in \([r_1,r_2]\), every \(S'\) that is a line or a circle of radius \(\ge r_1\), and all disks \(B,B'\) of radius \(r_2\),
\[ \|1_{S(Mh)\cap B}F_h^\pm1_{S'(Mh^{7/8})\cap B'}\|\le CMh^{1/16},\qquad \|1_{S'(Mh^{7/8})\cap B'}F_h^\pm1_{S(Mh)\cap B}\|\le CMh^{1/16}. \]

*Proof.* The second estimate is the adjoint of the first. We may assume \(M\le h^{-1/16}\). Arcs of \(S'\) of length \(h^{1/2}\) deviate from their tangents by \(O(h)\), and \(S'\cap B'(1)\) has length \(\le C\). So \(S'(Mh^{7/8})\cap B'\) is covered by \(\le Ch^{-1/2}\) rectangles with centres \(y_i\), side \(Ch^{1/2}\) in the direction \(v_i\) and side \(CMh^{7/8}\) in the direction \(v_i^\perp\). With a suitable \(0\le\Theta\in C_0^\infty(\mathbb R^2)\) the function \(\vartheta=\sum_i\vartheta_i\), \(\vartheta_i(y)=\Theta(h^{-1/2}(y-y_i)\cdot v_i,M^{-1}h^{-7/8}(y-y_i)\cdot v_i^\perp)\), is \(\ge1\) on \(S'(Mh^{7/8})\cap B'\), and \(|\hat\vartheta_i(\zeta)|\le CMh^{11/8}(1+h^{1/2}|\zeta\cdot v_i|)^{-2}\). Let \(A=S(Mh)\cap B\). Then \(\|1_AF_h^\pm1_{S'(Mh^{7/8})\cap B'}\|^2\le\|1_AF_h^\pm\vartheta F_h^\mp1_A\|\), and the last operator has a kernel bounded by \((2\pi h)^{-2}\sum_i|\hat\vartheta_i(\pm(x-x')/h)|\). By Schur's test
\[ \|\cdot\|^2\le Ch^{-2}\,h^{-1/2}\,Mh^{11/8}\,\sup_{x,i}\int_A\big(1+h^{-1/2}|(x-x')\cdot v_i|\big)^{-2}dx' . \]
A strip of width \(w\) meets \(S\) in a set of length \(\le C w^{1/2}\) (radius \(\le r_2\)), and \(A\) in a set of area \(\le CMh(w+Mh)^{1/2}\). Summing over \(w=2^ih^{1/2}\), \(i\ge0\), and using \(Mh\le h^{1/2}\), the integral is \(\le CMh\cdot h^{1/4}\). So \(\|\cdot\|^2\le CM^2h^{-2-\frac12+\frac{11}8+\frac54}=CM^2h^{1/8}\). \(\square\)

### 4.4 Two fixed circles

**Lemma 4.4.** Let \(\eta_E=10^{-3}\) and let \(S_1,S_2\subset\mathbb C\) be two circles, equal or distinct and not tangent. Then \(\|1_{S_1(h^{1-\eta_E})}B_\chi1_{S_2(h^{1-\eta_E})}\|\le Ch^{1/40}\), \(C=C(S_1,S_2,\chi,\Lambda)\).

*Proof.* Write \(\eta=\eta_E\); we use Lemma 4.2 with \(a=0\), \(b=T/2\), this \(\eta\), \(M_0=1\); \(h\) is small. Let \(y_0\in S_2\) with unit tangent vector \(v\). The set \(S_2(2h^{1-\eta})\cap B(y_0,3c_9h^{1/2})\) lies in a rectangle with centre \(y_0\), side \(Ch^{1/2}\) in direction \(v\) and side \(Ch^{1-\eta}\) in direction \(v^\perp\). As in the last proof (one rectangle), for \(A\subset\mathbb C\)
\[ \|1_AF_h^+1_{S_2(2h^{1-\eta})\cap B(y_0,3c_9h^{1/2})}\|^2\le Ch^{-\frac12-\eta}\sup_{z\in A}\int_A\big(1+h^{-1/2}|(z-z')\cdot v|\big)^{-2}dz' . \tag{4.2}\]
Here \(A=G_{y_0}(S_1(2h^{1/2-\eta})\cap B(x_0,c_9))\subset\tilde C(Ch^{1/2-\eta})\cap B(0,C)\), \(\tilde C=G_{y_0}(S_1)\).

*Case 1: \(S_1=S_2\).* \(\tilde C\) is a line parallel to \(v\) (an inversion maps a circle through its centre \(y_0\) to a line parallel to the tangent at \(y_0\)). So \(|(z-z')\cdot v|\ge|z-z'|-Ch^{1/2-\eta}\), the integral in (4.2) is \(\le Ch^{1/2-\eta}h^{1/2-\eta}\), and the norm is \(\le Ch^{1/4-2\eta}\). Lemma 4.2 with \(Y_*=S_2\) gives the claim.

*Case 2: \(S_1\ne S_2\), \(Y_{far}=S_2(h^{1-\eta})\cap\{\operatorname{dist}(\cdot,S_1)\ge2h^{1/16}\}\).* Take \(Y_*=\{y\in S_2:\operatorname{dist}(y,S_1)\ge h^{1/16}\}\). \(\tilde C\) is a circle whose radius \(2R_1/\big||c_1-y_0|^2-R_1^2\big|\) is at least \(c\) and at most \(2/\operatorname{dist}(y_0,S_1)\le2h^{-1/16}\) (\(c_1,R_1\): centre and radius of \(S_1\)). A strip of width \(w\) meets a circle of radius \(R\) in a set of length \(\le C(Rw)^{1/2}\) (trivial for \(w\ge R\)), so the integral in (4.2) is \(\le Ch^{1/2-\eta}(h^{-1/16}h^{1/2-\eta})^{1/2}\), and the norm is \(\le Ch^{\frac18-\frac1{64}-2\eta}\).

*Case 3: \(S_1\neq S_2\), \(Y_{near}=S_2(h^{1-\eta})\cap\{\operatorname{dist}(\cdot,S_1)<2h^{1/16}\}\).* Since \(S_1\neq S_2\) are not tangent, \(Y_{near}\) lies in at most two disks of radius \(Ch^{1/16}\) for small \(h\). By (4.1) and Lemma 4.2 for \(\chi^\top\), \(X=Y_{near}\), \(Y=S_1(h^{1-\eta})\), \(Y_*=S_1\), we have to bound \(\|1_{A}F_h^+1_{A'}\|\) with \(|A|\le C|Y_{near}(h^{1/2-\eta})|\le Ch^{1/2-\eta}h^{1/16}\), \(A'=S_1(2h^{1-\eta})\cap B(y_0,3c_9h^{1/2})\), \(|A'|\le Ch^{1-\eta}h^{1/2}\). The Hilbert–Schmidt norm is \((2\pi h)^{-1}(|A||A'|)^{1/2}\le Ch^{\frac1{32}-\eta}\le Ch^{1/40}\). \(\square\)

### 4.5 Composition of scales

**Lemma 4.5.** Let \(N_2\in\mathbb N\), \(N=2N_2+1\). There is \(C_7=C_7(N_2)\ge1\) such that: let \(A\subset\mathbb R^2\), \(A\neq\emptyset\), \(Y\subset\mathbb R^2\) closed, \(0\le a<b\), \(\kappa>0\), and suppose that for all disks \(B\) of radius \(2e^{-a}\), \(Q\) of radius \(4e^b\) and all \(M\ge1\)
\[ \|1_{A(Me^{-b})\cap B}\,1_{Y(e^a)\cap Q}(D)\|\le M^{N_2}\kappa . \tag{4.3}\]
Let \(\rho_s(x)=(1+e^s\operatorname{dist}(x,A))^{-N}\). Then \(\int\rho_b|u|^2\le C_7(\kappa^2+e^{-N(b-a)})\int\rho_a|u|^2\) for all \(u\in L^2\) with \(\operatorname{spec}u\subset Y\).

*Proof.* By dilation \(a=0\); let \(\ell=b\). Let \(\chi_\sharp\in C_0^\infty(B(0,1))\), \(\sum_{n\in\mathbb Z^2}\chi_\sharp(\cdot-n)=1\), \(\chi_n(\xi)=\chi_\sharp(e^{-\ell}\xi-n)\), \(u_n=\chi_n(D)u\).

(i) \(\int\rho_\ell|u|^2\le C\sum_n\int\rho_\ell|u_n|^2\). Use (2.1), (2.2) dilated by \(e^{-\ell}\): \(\phi_k^\ell(x)=\phi(e^\ell x-k)\) has spectrum in \(B(0,e^\ell)\), so the functions \(\phi^\ell_ku_n\), \(n\in\mathbb Z^2\), have spectra in \(B(e^\ell n,2e^\ell)\), with bounded overlap, and \(\|\phi_k^\ell u\|^2\le C\sum_n\|\phi_k^\ell u_n\|^2\).

(ii) \(\int\rho_\ell|u_n|^2\le C(\kappa^2+e^{-N\ell})\int\rho_0|u_n|^2\). Let \(\phi^\natural\in\mathcal S\), \(\operatorname{spec}\phi^\natural\subset B(0,1)\), \(|\phi^\natural|\ge1\) on \([0,1]^2\), \(Q_k=k+[0,1]^2\). If \(\operatorname{dist}(k,A)\le4\), put \(g=\phi^\natural(\cdot-k)u_n\); \(\operatorname{spec}g\subset Y(1)\cap B(e^\ell n,2e^\ell)\). Since \(\rho_\ell\le\sum_{i\ge0}2^{-iN}1_{A(2^{i+1}e^{-\ell})}\), (4.3) gives \(\int_{Q_k}\rho_\ell|u_n|^2\le\sum_i2^{-iN}2^{2(i+1)N_2}\kappa^2\|g\|^2\le C\kappa^2\rho_0(k)\|\phi^\natural(\cdot-k)u_n\|^2\). If \(\operatorname{dist}(k,A)>4\), then \(\operatorname{dist}(\cdot,A)\ge2\) on \(Q_k\) and \(\rho_\ell\le Ce^{-N\ell}\rho_0\) there. Sum over \(k\).

(iii) \(\sum_n\int\rho_0|\chi_n(D)u|^2\le C\int\rho_0|u|^2\) by Lemma 2.1 with \(\mathcal H=\ell^2(\mathbb Z^2)\), \(m=(\chi_n)_n\). \(\square\)

---

## 5. Points with many good times

For \(C_1\ge1\), \(\rho_1\in(0,1)\) let \(W=\Lambda(C_1h^{\rho_1})\). Fix a finite partition \(W=\bigsqcup_iE_i\) into measurable sets with \(E_i\subset B(x_i',2C_1h^{\rho_1})\), \(x_i'\in\Lambda\). For \(x\in E_i\) we write \(x'=x_i'\).

**Proposition 5.1.** Let \(L\in\mathbb N\), \(\alpha\in(0,1)\), \(\rho_1=1-\frac\alpha{100}\). There is \(\beta_1>0\), depending only on \(\Lambda,L,\alpha\), such that for all \(\chi\), \(C_1\ge1\) there is \(C\) (independent of \(h\) and of the partition) with the following property. Let \(Z\) be a union of sets \(E_i\) for which at least \(\alpha T\) integers \(t\in[L,T]\) are \(L\)-good for \(x_i'\). Then
\[ \|1_ZB_\chi1_W\|\le Ch^{\beta_1},\qquad\|1_WB_\chi1_Z\|\le Ch^{\beta_1}. \]

*Proof.* By (4.1) it is enough to prove the first estimate (for all \(\chi\)). Let \(h\) be small, \(\eta=\frac\alpha{100}\). \(C\) denotes constants independent of \(h\). For each \(E_i\subset Z\) at least \(\frac\alpha3T\) of the good integers lie in \(\mathcal T_1=[\frac{\alpha T}{20},\frac T2-\frac{\alpha T}{20}]\) or at least \(\frac\alpha3T\) lie in \(\mathcal T_2=[\frac T2+\frac{\alpha T}{20},T-\frac{\alpha T}{20}]\). So \(Z=Z_1\cup Z_2\) accordingly, \(Z_1,Z_2\) unions of sets \(E_i\).

Let \((K,\nu)\), \(c_3\) be the constants of Lemma 3.5 for \(\varepsilon'=\varepsilon/2\), \(L'=L+1\) (depending on \(\Lambda,L\)). Let \(C_{10}\ge2+2C_1\) and \(C_{11}\) be large constants depending on \(\Lambda\) and \(C_1\) (they influence \(C\), but not \(\beta_1\)), \(e^{s_0}=C_{10}h^{-\eta}\), \(T'=\frac T2-2s_0-C_{11}\).

*The set \(Z_1\).* Use Lemma 4.2 with \(X=Z_1\), \(Y=W\), \(Y_*=\Lambda\), \(a=0\), \(b=\frac T2\). For \(y_0\in\Lambda\) we have to bound (take the adjoint) \(\|1_{\mathbf W}F_h^-1_{\mathbf Z}\|\), where
\[ \mathbf Z=G_{y_0}\big(Z_1(h^{1/2-\eta})\cap B(x_0,c_9)\big),\qquad\mathbf W=W(h^{1-\eta})\cap B(y_0,3c_9h^{1/2}). \]
Let \(f\) be supported in \(\mathbf Z\), \(v=F_h^-f\), and \(V(\hat y)=v(y_0+h^{1/2}e^{-s_0}\hat y)\). Then \(\hat V\) is supported in \(Y_g:=-h^{-1/2}e^{-s_0}\mathbf Z\). We apply Theorem B to \(V\) with \(T'\) in place of \(T\) and
\[ \hat A=\{\hat y:y_0+h^{1/2}e^{-s_0}\hat y\in\mathbf W\},\qquad Y=\big(-h^{-1/2}e^{-s_0}(G_{y_0}\Lambda\cap\mathbb C)\big)(1). \]
*Holes of \(\hat A\).* For \(0\le s\le T'\) a disk of radius \(h^{1/2}e^{-s_0-s}\) in the \(y\)-plane contains a disk of radius \(r_\Lambda h^{1/2}e^{-s_0-s}\) disjoint from \(\Lambda\) (Lemma 3.4), hence one of half this radius disjoint from \(W(h^{1-\eta})\subset\Lambda(2C_1h^{1-\eta})\), since \(2C_1h^{1-\eta}\le\frac12r_\Lambda h^{1/2}e^{-s_0-T'}\) if \(C_{11}\) is large. So \(r_0=r_\Lambda/2\).
*Spectrum.* Let \(z\in\mathbf Z\), \(z=G_{y_0}(x)\). There is \(x_1\in Z_1\), \(|x-x_1|\le h^{1/2-\eta}\); let \(x_1'\in\Lambda\) belong to \(x_1\). Put \(z'=G_{y_0}(x_1')\), so \(|z-z'|\le C_{10}h^{1/2-\eta}\) if \(C_{10}\) is large, and \(\xi=-h^{-1/2}e^{-s_0}z\), \(\xi'=-h^{-1/2}e^{-s_0}z'\) satisfy \(|\xi-\xi'|\le1\). So \(Y_g\subset Y\).
*Good scales.* Let \(t\in\mathcal T_1\) be \(L\)-good for \(x_1'\), \(\theta=\log(\frac12|x_1'-y_0|^2)\), \(t^*=\lceil t+\theta\rceil\). By Lemma 3.7 (\(t\ge\frac{\alpha T}{20}\ge t_1\)) the hypothesis of Lemma 3.5 holds for \(g(\cdot)=e^{t^*}(G_{y_0}(\cdot)-z')\) (note \(q_u\leftrightarrow p_{t^*-u}(z')\), and \(0,\infty\in g\Lambda\)). Hence for every \(D_1\in[c_3e^{-t^*-1},c_3e^{-t^*}]\) every segment in \(B(z',3D_1)\) of length \(D_1/K\) contains a point at distance \(\ge2\nu D_1/K\) from \(G_{y_0}\Lambda\). Let \(j\) be the unique integer with \(e^j\in[c_3e^{-t^*-1},c_3e^{-t^*})\cdot h^{-1/2}e^{-s_0}\). Then every segment in \(B(\xi,2e^j)\subset B(\xi',3e^j)\) of length \(e^j/K\) contains a point at distance \(\ge2\nu e^j/K-1\ge\nu e^j/K\) from \(Y\), if \(e^j\ge K/\nu\): \(Y\) is \((K,\nu)\)-line-porous at \((\xi,e^j)\). Different \(t\) give different \(j\). Finally \(|j-(\frac T2-s_0-t)|\le C\), so \(j\ge\frac{\alpha T}{20}-s_0-C\ge\log(K/\nu)\) and \(j\le\frac T2-\frac{\alpha T}{20}-s_0+C<T'\) for small \(h\), because \(s_0=\frac{\alpha T}{100}+\log C_{10}\). So (0.2) holds with \(\alpha T\) replaced by \(\frac\alpha3T\ge\frac\alpha2T'\).
Theorem B gives \(\|1_{\hat A}V\|\le Ce^{-\beta'T'}\|V\|\) with \(\beta'=\beta'(K,\nu,\frac\alpha2,\frac{r_\Lambda}2)\), and \(T'\ge\frac T3\).

*The set \(Z_2\).* By (4.1) \(\|1_{Z_2}B_\chi1_W\|=\|1_WB_{\chi^\top}1_{Z_2}\|\). Use Lemma 4.2 with \(X=W\), \(Y=Z_2\), \(Y_*=\Lambda\), \(a=0\), \(b=\frac T2\). For \(y_0\in\Lambda\) we have to bound \(\|1_{\mathbf W'}F_h^+1_{\mathbf Z'}\|\), \(\mathbf W'=G_{y_0}(W(h^{1/2-\eta})\cap B(x_0,c_9))\), \(\mathbf Z'=Z_2(h^{1-\eta})\cap B(y_0,3c_9h^{1/2})\). For \(f\) supported in \(\mathbf Z'\) let \(V(\hat z)=(F_h^+f)(e^{-s_0}\hat z)\); \(\hat V\) is supported in \(Y_g=e^{-s_0}h^{-1}\mathbf Z'\). Let \(\hat A=e^{s_0}\mathbf W'\), \(Y=(e^{-s_0}h^{-1}\Lambda)(1)\). As \(\mathbf W'\subset(G_{y_0}\Lambda)(Ch^{1/2-\eta})\), Lemma 3.4 for \(G_{y_0}\Lambda\) gives the holes for \(0\le s\le T'\) if \(C_{11}\) is large. For \(x\in\mathbf Z'\) there is \(x_1'\in\Lambda\) belonging to a point \(x_1\in Z_2\), \(|x-x_1|\le h^{1-\eta}\), so \(|x-x_1'|\le C_{10}h^{1-\eta}\) and \(|\xi-\xi'|\le1\) for \(\xi=e^{-s_0}h^{-1}x\), \(\xi'=e^{-s_0}h^{-1}x_1'\). If \(t\in\mathcal T_2\) is \(L\)-good for \(x_1'\), Lemma 3.5 applies to \(g(\cdot)=e^t(\cdot-x_1')\) (\(g\Lambda\not\subset B(0,2)\) as \(t\) is large); as before \(Y\) is \((K,\nu)\)-line-porous at \((\xi,e^j)\) with \(j=T-s_0-t+O(1)\), and \(j\) lies in the same range as before. Theorem B gives the same bound. \(\square\)

---
## 6. Points with few good times

### 6.1 Constants

Absolute constants: \(\varepsilon_2=\frac12\eta_E=\frac1{2000}\), \(\gamma=\frac{\varepsilon_2}{100}\), \(\varepsilon_0=\frac{\varepsilon_2}{12}\), \(\varepsilon_3=\frac{\varepsilon_0}{50}\), \(\eta_1=\frac{\varepsilon_3}{200}\), \(c_*=\frac{\varepsilon_3}{50}\).

Constants depending only on \(\Lambda\): an integer \(a_0\ge1\) with \(200e^{-a_0}\le c_\Lambda/100\); \(R_\Lambda\) with \(d(p_t(x),\operatorname{Hull})\le R_\Lambda\) for \(x\in\Lambda\), \(t\ge0\); \(N_0=N(R_\Lambda+1)\), see (3.2); \(N_1\): *for \(x_*\in\mathbb C\), \(t\ge0\), at most \(N_1\) circles \(C\in\mathcal C\) satisfy \(d(p_t(x'),P_C)\le\varepsilon\) for some \(x'\in\Lambda\cap B(x_*,C_\Lambda e^{-t})\)* (all these \(p_t(x')\) lie in one ball of bounded radius). Here and below \(C_\Lambda\ge5\) is a constant that depends only on \(c_\Lambda\) and \(\operatorname{diam}\Lambda\), through the Lipschitz constants of \(G_{y_0}\) and \(G_{y_0}^{-1}\) for \(|x-y_0|\ge c_\Lambda/5\); it is fixed before \(N_1\).

Let \(\alpha=50\eta_1\), an absolute constant (note \(\alpha\le\frac\gamma3\)). The parameter \(L\ge3\), depending on \(\Lambda\), is chosen at the end. As in Section 5, \(\rho_1=1-\frac\alpha{100}\), \(W=\Lambda(C_1h^{\rho_1})\). So \(1-\rho_1=\frac12\eta_1\). \(h\) is small, depending on all these and on \(C_1,\chi\).

### 6.2 Words

Let \(W=\bigsqcup_iE_i\) and \(x'=x_i'\) for \(x\in E_i\) be as in Section 5. Let \(W_g\) be the union of those \(E_i\) for which at least \(\alpha T\) integers \(t\in[L,T]\) are \(L\)-good for \(x_i'\), and \(W_b=W\setminus W_g\).

Let \(T_1=\lfloor T\rfloor-a_0\). For \(x'\in\Lambda\) consider all \(C\in\mathcal C\) such that \(I_C(x')\cap[a_0,T_1]=[u,v]\) has length \(\ge L\), and let \(w(x')\) be the multiset of the pairs \((\bar u,\bar v)=(\lceil u\rceil,\lfloor v\rfloor)\). Then:

(6.1) \([\bar u,\bar v]\subset I_C(x')\), \(\bar v-\bar u\ge L-2\ge1\), and \(\bar u-1\notin I_C(x')\) if \(\bar u>a_0\).

(6.2) \(w(x')\) has at most \(N_0T/L\) elements, because at each time \(t\in[0,T]\) at most \(N_0\) planes \(P_C\) are \(\varepsilon\)-close to \(p_t(x')\).

(6.3) *At most \(e^{\kappa(L)T}\) multisets occur as words, with \(\kappa(L)\to0\) as \(L\to\infty\), if \(T\ge T_0(\Lambda,L)\).* A word with \(m\) elements is determined by the multiset of its left end points, the multiset of its right end points and the pairing. Different elements of \(w(x')\) belong to different circles, so at most \(N_0\) of the closed intervals \([\bar u,\bar v]\) contain a given time. Go through the right end points \(\bar v\) in increasing order; each time one has to select one of the intervals that have not been closed yet and that contain \(\bar v\), so there are at most \(N_0\) choices. So the number is at most \(\sum_{m\le N_0T/L}\binom{\lfloor T\rfloor+m}{m}^2N_0^m\), and \(\binom{n+m}m\le(e(n+m)/m)^m\).

(6.4) *If \(x'=x_i'\) with \(E_i\subset W_b\), then the intervals \([\bar u,\bar v]\) of \(w(x')\) cover \([0,T]\) up to measure \(\alpha T+L+2a_0+2N_0T/L\).* If an integer \(t\in[L+a_0,T_1]\) is not \(L\)-good, then \([t-1,t]\subset[t-L,t]\subset I_C(x')\cap[a_0,T_1]\) for some \(C\); so at most \(L+a_0-1\) is lost at the beginning, \(a_0+1\) at the end, \(\alpha T\) from the intervals \([t-1,t]\) with \(t\) good, and \(2\) per interval by rounding.

Different planes may be close to \(p_t(x')\) during the same long time interval (near \(P_C\cap P_{C'}\)); this is why \(w\) is a multiset of possibly overlapping intervals.

### 6.3 A combinatorial lemma

**Lemma 6.1.** Let \(1\le a_0\le\frac14\varepsilon_2T\). Let \(\mathcal I,\mathcal I'\) be finite families of non-degenerate closed intervals in \([a_0,T-a_0]\), each covering \([0,T]\) up to a set of measure \(\le\gamma T\). Call \(J=[a,b]\), \(\ell=b-a>0\), *good* if one of the following holds.

(A) There are \([u,v]\in\mathcal I\) with \(u=a>a_0\), \(v\ge b\), and \([u',v']\in\mathcal I'\) with \(u'\le a+\frac\ell{16}\), \(v'\ge b\).
(B) There are \([u',v']\in\mathcal I'\) with \(v'=b<T-a_0\), \(u'\le a\), and \([u,v]\in\mathcal I\) with \(u\le a\), \(v\ge b-\frac\ell{16}\).

Then one of the following is true.
(I) There are good intervals \(J_1,\dots,J_q\) with pairwise disjoint interiors, \(q\le\#\mathcal I+\#\mathcal I'\), \(\sum|J_i|\ge\varepsilon_0T\).
(II) There are \([a_0,v]\in\mathcal I\) with \(v\ge(1-\varepsilon_2)T\) and \([u',T-a_0]\in\mathcal I'\) with \(u'\le\varepsilon_2T\).

*Proof.* *Disjoint pieces.* There are intervals \(\tilde I_j=[a_j,b_j]\) with disjoint interiors, at most \(\#\mathcal I\) of them, with the same union as \(\mathcal I\), such that each \(\tilde I_j\) lies in a member of \(\mathcal I\) with the same left end point \(a_j\): let \([u_1,v_1]\) be the longest member with the smallest left end point; given \([u_i,v_i]\), consider the members with right end point \(>v_i\), among them those with the smallest left end point, and let \([u_{i+1},v_{i+1}]\) be the longest of these. Then \(u_i<u_{i+1}\), \(v_i<v_{i+1}\), every member \([u,v]\) with \(u_i\le u<u_{i+1}\) has \(v\le v_i\), and \(\tilde I_i=[u_i,\min(v_i,u_{i+1})]\) works (for the last index \(\tilde I_i=[u_i,v_i]\)). By reflection there are intervals \(\tilde I'_i=[a_i',b_i']\) with disjoint interiors, the same union as \(\mathcal I'\), each contained in a member of \(\mathcal I'\) with the same right end point \(b_i'\).

Consider the pairs \((j,i)\) for which \(J_{ji}=\tilde I_j\cap\tilde I_i'=[\max(a_j,a_i'),\min(b_j,b_i')]\) is non-degenerate. There are at most \(\#\mathcal I+\#\mathcal I'\) of them, the \(J_{ji}\) have disjoint interiors, and \(\sum|J_{ji}|\ge(1-2\gamma)T\). To some pairs we associate one good interval.

* If \(a_j\ge a_i'\), \(a_j>a_0\): \(J_{ji}\) is good by (A).
* Otherwise, if \(b_i'\le b_j\), \(b_i'<T-a_0\): \(J_{ji}\) is good by (B).
* Otherwise [\(a_j<a_i'\) or \(a_j=a_0\)] and [\(b_i'>b_j\) or \(b_i'=T-a_0\)]; so \(J=J_{ji}=[a_i',b_j]\), and \(\lambda=a_i'-a_j\ge0\), \(\mu=b_i'-b_j\ge0\).
 – If \(a_j>a_0\), \(15\lambda\le|J|\): \([a_j,b_j]\) is good by (A), since \(\lambda\le\frac1{16}(|J|+\lambda)\).
 – Otherwise, if \(b_i'<T-a_0\), \(15\mu\le|J|\): \([a_i',b_i']\) is good by (B).
 – Otherwise, if \(15\lambda>|J|\), call the pair *left-bad*; otherwise, if \(15\mu>|J|\), *right-bad*.
 – In the remaining case \(a_j=a_0\), \(b_i'=T-a_0\), \(15\lambda\le|J|\), \(15\mu\le|J|\); call the pair *exceptional*. Then \(|J|\ge\frac{15}{17}(T-2a_0)>\frac T2\), so there is at most one exceptional pair.

Let \(V\) be the union of the good intervals found. *If \((j,i)\) is left-bad, then \(|[a_j,a_i']\cap V|\ge\lambda-|[a_j,a_i']\setminus\bigcup\mathcal I'|\).* Indeed \([a_j,a_i']\subset\tilde I_j\), and a piece \(\tilde I'_{i_1}\) that meets \([a_j,a_i']\) in a non-degenerate interval has \(b'_{i_1}\le a_i'<b_j\), so \(b'_{i_1}<T-a_0\) and \(J_{ji_1}\) is good by (A) or (B). For given \(j\) there is at most one left-bad pair (\(J_{ji}\) contains the right end of \(\tilde I_j\)), so the intervals \([a_j,a_i']\) belonging to different left-bad pairs do not overlap, and
\[ \sum_{\text{left-bad}}|J_{ji}|\le15\sum\lambda\le15(|V|+\gamma T). \]
In the same way \(|[b_j,b_i']\cap V|\ge\mu-|[b_j,b_i']\setminus\bigcup\mathcal I|\) for right-bad pairs: \([b_j,b_i']\subset\tilde I_i'\), and a piece \(\tilde I_{j_1}\) that meets it non-degenerately has \(a_{j_1}\ge b_j>a_i'\ge a_0\). So the right-bad pairs satisfy the same bound.

*No exceptional pair:* \((1-2\gamma)T\le|V|+30(|V|+\gamma T)\), so \(|V|\ge\frac T{40}\). *Exceptional pair with \(\max(\lambda,\mu)\ge\frac{\varepsilon_2}2T\):* as before \(|V|\ge(\frac{\varepsilon_2}2-\gamma)T\) (for \(\lambda\) consider \([a_0,a_i']\subset\tilde I_j\), for \(\mu\) \([b_j,T-a_0]\subset\tilde I_i'\)). In both cases \(|V|\ge\frac{\varepsilon_2}4T\). Choosing greedily the longest remaining good interval that does not overlap the chosen ones we get a disjoint subfamily of total length \(\ge\frac13|V|\ge\varepsilon_0T\): (I). *Exceptional pair with \(\lambda,\mu<\frac{\varepsilon_2}2T\):* \(\tilde I_j=[a_0,b_j]\) lies in a member \([a_0,v]\) of \(\mathcal I\), \(v\ge b_j=T-a_0-\mu\ge(1-\varepsilon_2)T\); \(\tilde I_i'=[a_i',T-a_0]\) lies in a member \([u',T-a_0]\), \(u'\le a_i'=a_0+\lambda\le\varepsilon_2T\): (II). \(\square\)

### 6.4 One pair of words

For words \(w,w'\) let \(X_w\) be the union of the \(E_i\subset W_b\) with \(w(x_i')=w\), and \(Y_{w'}\) the union of those with \(w(x_i')=w'\).

**Proposition 6.2.** Suppose \(L\ge L_0(\Lambda)\). There are \(C_9=C_9(\Lambda)\) and \(C\) (independent of \(h,w,w'\)) such that \(\|1_{X_w}B_\chi1_{Y_{w'}}\|\le C\exp(C_9T/L-c_*T)\) for all words \(w,w'\).

*Proof.* Let \(\mathcal I\) be the family of the intervals \([\bar u,\bar v]\), \((\bar u,\bar v)\in w\), and \(\mathcal I'\) the family of the intervals \([T-\bar v,T-\bar u]\), \((\bar u,\bar v)\in w'\). They lie in \([a_0,T-a_0]\); if \(X_w,Y_{w'}\ne\emptyset\), (6.4) shows that the hypotheses of Lemma 6.1 hold for \(L\ge L_0:=\max(3,6N_0/\gamma)\) and small \(h\). (If \(\Lambda\) contains no circle, then \(W_b=\emptyset\) and nothing has to be proved.) From (6.1) and Lemma 3.8:

(6.5) *If \(x\in X_w\) and \([u,v]\in\mathcal I\), there is \(C\in\mathcal C\) with \([u,v]\subset I_C(x')\). If \(u\le u_1\le v_1-1\), \(v_1\le v\), then the radius \(R_C\) of \(C\) is \(\ge20e^{-u_1}\) and \(\operatorname{dist}(x',C)\le e^{-v_1}\). If \(u>a_0\), then \(R_C\le200e^{-u}\).*

(6.6) *If \(y\in Y_{w'}\) and \([u',v']\in\mathcal I'\), there is \(C'\in\mathcal C\) with \([T-v',T-u']\subset I_{C'}(y')\). If \(u'\le u_1\le v_1-1\), \(v_1\le v'\), then \(R_{C'}\ge20e^{-(T-v_1)}\) and \(\operatorname{dist}(y',C')\le e^{-(T-u_1)}\). If \(v'<T-a_0\), then \(R_{C'}\le200e^{-(T-v')}\).*

Recall \(|x-x'|,|y-y'|\le2C_1h^{\rho_1}\le h^{1-\eta_1}\).

**Case (II) of Lemma 6.1.** By (6.5), (6.6) every \(x\in X_w\) lies in \(C(h^{1-\varepsilon_2}+h^{1-\eta_1})\subset C(h^{1-\eta_E})\) for some \(C\in\mathcal C\) of radius \(\ge20e^{-a_0}\), and the same is true for \(Y_{w'}\). By Lemma 3.3(iii) there are only finitely many such circles, and by Lemma 3.1 no two of them are tangent. Lemma 4.4, summed over the pairs, gives \(\|1_{X_w}B_\chi1_{Y_{w'}}\|\le Ch^{1/40}\).

**Case (I).** Let \(J_1,\dots,J_q\) be as in Lemma 6.1; \(q\le2N_0T/L\). *Symmetry:* by (4.1) we may exchange \((X_w,\chi)\) and \((Y_{w'},\chi^\top)\); in the time \(T-t\) the families \(\mathcal I,\mathcal I'\) and the types (A), (B) are exchanged.

**(I-a) Some \(J=[a,b]\) among them has \(\ell=b-a\ge\varepsilon_3T\).** By symmetry let it be of type (A). Let \(b'=\min(b,\frac{T+a}2)\), \(\ell'=b'-a\ge\frac\ell2\). Apply Lemma 4.2 to \(X_w,Y_{w'}\) with \((a,b')\), \(\eta=\eta_1\), \(Y_*=\Lambda\), \(M_0=1\). (The hypotheses hold: \(\ell'\ge\frac12\varepsilon_3T\ge2\eta_1T\), and \(h^{1-\eta_1}+h^{-\eta_1}e^{-(T-a)}\le c_9e^{-(T-b')}\).) We have to bound \(\|1_{\mathbf X}F_h^+1_{\mathbf Y}\|\),
\[ \mathbf X=G_{y_0}\big(X_w(h^{-\eta_1}e^{-b'})\cap B(x_0,c_9e^{-a})\big),\qquad\mathbf Y=Y_{w'}(h^{-\eta_1}e^{-(T-a)})\cap B(y_0,3c_9e^{-(T-b')}),\quad y_0\in\Lambda. \]
Let \(x\in X_w(h^{-\eta_1}e^{-b'})\cap B(x_0,c_9e^{-a})\), \(x_1\in X_w\), \(|x-x_1|\le h^{-\eta_1}e^{-b'}\). By (6.5), with the member of \(\mathcal I\) in (A), there is \(C\in\mathcal C\) with \(20e^{-a}\le R_C\le200e^{-a}\), \(\operatorname{dist}(x_1',C)\le e^{-b'}\), so \(\operatorname{dist}(x,C)\le3h^{-\eta_1}e^{-b'}\). As \(d(p_a(x_1'),P_C)\le\varepsilon\) and \(x_1'\in B(x_0,e^{-a})\), at most \(N_1\) circles \(C\) occur. Since \(R_C\le c_\Lambda/100\) and \(C\) has distance \(\ge c_\Lambda/10\) from \(y_0\), \(G_{y_0}(C)\) is a circle of radius between \(C_\Lambda^{-1}e^{-a}\) and \(C_\Lambda e^{-a}\). So \(\mathbf X\) lies in a disk of radius \(C_\Lambda e^{-a}\) and in the union of at most \(N_1\) sets \(S(C_\Lambda h^{-\eta_1}e^{-b'})\), \(S\) such a circle.
Let \(y\in\mathbf Y\), \(y_1\in Y_{w'}\), \(|y-y_1|\le h^{-\eta_1}e^{-(T-a)}\). By (6.6), with the member of \(\mathcal I'\) in (A), \(u_1=a+\frac\ell{16}\le a+\frac{\ell'}8\), \(v_1=b'\), there is \(C'\in\mathcal C\), \(R_{C'}\ge20e^{-(T-b')}\), \(\operatorname{dist}(y,C')\le3h^{-\eta_1}e^{-(T-a)+\ell'/8}\), and at most \(N_1\) circles \(C'\) occur.
Now rescale \(z=z_0+e^{-a}\tilde z\), \(y=y_0+e^{-(T-b')}\tilde y\). Up to factors of modulus 1, \(F_h^+\) becomes \(F^+_{h''}\), \(h''=e^{-\ell'}\). The sets become subsets of bounded disks and of at most \(N_1\) sets \(S(C_\Lambda h^{-\eta_1}h'')\) with radius of \(S\) in \([C_\Lambda^{-1},C_\Lambda]\), resp. \(S'(3h^{-\eta_1}h''^{7/8})\) with radius of \(S'\) \(\ge20\). Lemma 4.3 with \(M=C_\Lambda h^{-\eta_1}\) gives
\[ \|1_{X_w}B_\chi1_{Y_{w'}}\|\le Ch^{-\eta_1}e^{-\ell'/16}+Ch\le Ch^{\frac{\varepsilon_3}{32}-\frac{\varepsilon_3}{200}}+Ch\le Ch^{c_*} . \]

**(I-b) All \(|J_i|<\varepsilon_3T\).** The \(J_i\) that are contained neither in \([\eta_1T,\frac T2-\eta_1T]\) nor in \([\frac T2+\eta_1T,T-\eta_1T]\) meet one of three intervals of total length \(4\eta_1T\); so their total length is \(\le4\eta_1T+6\varepsilon_3T\le7\varepsilon_3T\le\frac{\varepsilon_0}7T\). By symmetry we may assume that the \(J_i\subset[\eta_1T,\frac T2-\eta_1T]\) have total length \(\ge\frac{\varepsilon_0}3T\); keep only these. Apply Lemma 4.2 with \(a=0\), \(b=\frac T2\), \(\eta=\eta_1\), \(Y_*=\Lambda\), \(M_0=1\): we have to bound \(\|1_AF_h^+1_{\mathbf Y}\|\), where, with \(y_0\in\Lambda\),
\[ A=G_{y_0}\big(X_w(h^{\frac12-\eta_1})\cap B(x_0,c_9)\big),\qquad\mathbf Y=Y_{w'}(h^{1-\eta_1})\cap B(y_0,3c_9h^{1/2}). \]
We may assume \(A\ne\emptyset\). Let \(u=F_h^+f\), \(\operatorname{supp}f\subset\mathbf Y\); \(\operatorname{spec}u\subset Y:=\overline{h^{-1}\mathbf Y}\). Let \(\rho_s=(1+e^s\operatorname{dist}(\cdot,A))^{-3}\).

(6.7) *For every good \(J=[a,b]\subset[\eta_1T,\frac T2-\eta_1T]\), (4.3) holds with \(N_2=1\), \(\kappa=C_8e^{-(b-a)/16}\), \(C_8=C_8(\Lambda)\).*

Given (6.7), Lemma 4.5 yields \(\int\rho_b|u|^2\le2C_7C_8^2e^{-(b-a)/8}\int\rho_a|u|^2\) for each \(J=J_i\). Since \(\rho_s\) decreases in \(s\), going through the \(J_i\) in increasing order,
\[ \|1_Au\|^2\le\int\rho_{T/2}|u|^2\le(2C_7C_8^2)^q\,e^{-\frac18\cdot\frac{\varepsilon_0}3T}\,\|u\|^2 , \]
so \(\|1_{X_w}B_\chi1_{Y_{w'}}\|\le C(2C_7C_8^2)^{N_0T/L}h^{\varepsilon_0/48}+Ch\), which is the assertion with \(C_9=N_0\log(2C_7C_8^2)\).

*Proof of (6.7).* Let \(\ell=b-a\). If \(\ell<2\) or \(M\ge e^\ell\), then \(M\kappa\ge1\) (take \(C_8\ge e\)) and (4.3) is trivial. Let \(\ell\ge2\), \(1\le M\le e^\ell\). Since \(1_{Q_1}(D)=F_h^+1_{hQ_1}F_h^-\), the norm in (4.3) is that of \(1_{A(Me^{-b})\cap B}F_h^+1_{h(Y(e^a)\cap Q)}\).
*The set \(A(Me^{-b})\cap B\).* Let \(z\) belong to it. There are \(x\in X_w(h^{\frac12-\eta_1})\cap B(x_0,c_9)\), \(|z-G_{y_0}(x)|\le2Me^{-b}\), and \(x_1\in X_w\) with \(|x-x_1'|\le h^{\frac12-\eta_1}+h^{1-\eta_1}\le2e^{-b}\), because \(b\le\frac T2-\eta_1T\). By (6.5) there is \(C\in\mathcal C\) with: type (A): \(20e^{-a}\le R_C\le200e^{-a}\), \(\operatorname{dist}(x_1',C)\le e^{-b}\); type (B): \(R_C\ge20e^{-a}\), \(\operatorname{dist}(x_1',C)\le e^{-b+\ell/16}\). In both cases \(d(p_a(x_1'),P_C)\le\varepsilon\), and \(x_1'\) lies in a disk of radius \(\le C_\Lambda e^{-a}\) that depends only on \(B\) and \(y_0\); so at most \(N_1\) circles occur. \(S=G_{y_0}(C)\) is, in type (A), a circle of radius between \(C_\Lambda^{-1}e^{-a}\) and \(C_\Lambda e^{-a}\) as in (I-a), in type (B) a line or a circle of radius
\[ \frac{2R_C}{\operatorname{dist}(y_0,C)\,(|c-y_0|+R_C)}\ge C_\Lambda^{-1}\min(R_C,1)\ge C_\Lambda^{-1}e^{-a} \]
(\(c\) the centre of \(C\); \(\operatorname{dist}(y_0,C)\) is bounded). Hence \(z\in S(C_\Lambda Me^{-b})\) in type (A), \(z\in S(C_\Lambda Me^{-b+\ell/16})\) in type (B).
*The set \(h(Y(e^a)\cap Q)\).* Let \(y\) belong to it. It lies in a disk of radius \(4e^{-(T-b)}\), and there is \(y_1\in Y_{w'}\) with \(|y-y_1'|\le2e^{-(T-a)}+2h^{1-\eta_1}\le4e^{-(T-a)}\), because \(a\ge\eta_1T\). By (6.6) there is \(C'\in\mathcal C\) with: type (A): \(R_{C'}\ge20e^{-(T-b)}\), \(\operatorname{dist}(y,C')\le5e^{-(T-a)+\ell/16}\); type (B): \(20e^{-(T-b)}\le R_{C'}\le200e^{-(T-b)}\), \(\operatorname{dist}(y,C')\le5e^{-(T-a)}\). As \(d(p_{T-b}(y_1'),P_{C'})\le\varepsilon\), at most \(N_1\) circles \(C'\) occur.
Rescale \(z\) by \(e^a\), \(y\) by \(e^{T-b}\); \(F_h^+\) becomes \(F_{h''}^+\), \(h''=e^{-\ell}\). We use Lemma 4.3 with \(C_\Lambda M\) in place of \(M\). In type (A) its first estimate applies (thickness \(C_\Lambda Mh''\) around a circle with radius in \([r_1,r_2]\), and \(5h''^{15/16}\le5h''^{7/8}\) around a circle of radius \(\ge20\)); in type (B) the second one (thickness \(C_\Lambda Mh''^{15/16}\) around a line or a circle of radius \(\ge r_1\), and \(5h''\) around a circle with radius in \([20,200]\)). Summing over at most \(N_1^2\) pairs we get the bound \(C_8Mh''^{1/16}\). All constants depend only on \(\Lambda\). \(\square\)

---

## 7. End of the proof

*Proof of Theorem A.* By Lemma 4.1 we may work with \(\chi\in C_0^\infty(\{|x-y|>c_\Lambda\})\) on \(\mathbb C\). Let \(\alpha=50\eta_1\), \(\rho_1=1-\frac\alpha{100}\), and choose \(L=L(\Lambda)\ge L_0\) so large that \(2\kappa(L)+C_9/L\le\frac12c_*\). Let \(W=\Lambda(C_1h^{\rho_1})=W_g\sqcup W_b\) as in 6.2. Then
\[ 1_WB_\chi1_W=1_{W_g}B_\chi1_W+1_{W_b}B_\chi1_{W_g}+1_{W_b}B_\chi1_{W_b}. \]
By Proposition 5.1 the first two terms have norm \(\le Ch^{\beta_1}\), \(\beta_1=\beta_1(\Lambda,L,\alpha)>0\). By (6.3) and Proposition 6.2 the third one has norm
\[ \le\sum_{w,w'}\|1_{X_w}B_\chi1_{Y_{w'}}\|\le Ce^{2\kappa(L)T+C_9T/L-c_*T}\le Ch^{c_*/2}. \]
So the hypothesis of Lemma 4.1 holds with \(\beta=\min(\beta_1,\frac12c_*)\), \(\rho=\rho_1\), which depend only on \(\Gamma\). \(\square\)

*Proof of the Corollary.* Theorem A is the FUP of [DZ, Definition 1.1] with exponent \(\beta\) (one \(\rho\) serves all \(\epsilon\)). Apply [DZ, Theorem 3] for every \(\epsilon>0\); \(\epsilon=\beta/2\) gives the strip \(\operatorname{Im}\lambda>-\beta/2\). \(\square\)

---

## 8. What this does and does not settle

* It proves the Claim for all non-elementary torsion-free convex cocompact \(\Gamma\subset PSL_2(\mathbb C)\) with \(\Lambda\ne\hat{\mathbb C}\), without a condition on \(\delta\) or on circles in \(\Lambda\): in particular for convex cores with totally geodesic boundary. It answers, for real hyperbolic 3-manifolds, the question that Tao (arXiv:2403.19550v2, Appendix A) calls open.
* The cases that the Claim does not mention are easy: if \(M\) is orientable and \(\Gamma\) is trivial or cyclic, then \(\Lambda\) has at most two points, \(\delta=0\), and the Patterson–Sullivan bound [DZ, (1.2)] gives a gap; if \(M\) is non-orientable, pass to the orientation cover (the resolvent of \(M\) is the restriction to invariant functions).
* \(\beta\) is positive but not explicit: Lemma 2.2 is proved by compactness. No statement is made about the dependence of \(\beta\) on \(\Gamma\) or \(\delta\), nor about an improvement over \(\max(0,1-\delta)\).
* It does not treat dimensions \(\ge4\) (there totally geodesic pieces of several dimensions occur), variable curvature, or complex hyperbolic manifolds. The proofs of Theorems B and C work in \(\mathbb R^d\) with obvious changes; this is not used.

**New here** (as far as I know): Theorems B and C (positive proportion of good scales depending on the point; porosity \(\nu\gg K^{-2}\log^3K\) at one scale); Lemma 3.3(ii); Section 6 (gain from circles in \(\Lambda\) at transition times); Theorem A.
**Due to others:** reduction of the gap to the FUP (Dyatlov–Zahl); the FUP for line-porous sets (Bourgain–Dyatlov, Han–Schlag, Cohen); the two ideas from Badalucco–Franchi named in 0.2; the inequality (LS) (Logvinenko–Sereda, Kovrijkine); the unipotent argument in Lemma 3.1 is the standard one of Margulis, Dani–Margulis and Ratner; line porosity of limit sets without circles by compactness (Tao).

**Steps that I regard as delicate.** (1) Lemma 1.1: the choice \(\sigma=K/(\nu'r_0)\), i.e. that the loss near the boundary of the disk (profile \(\sqrt{\cdot}\) of the Chebyshev weight against the Gaussian) and the loss from frequencies \(>D\) can be balanced exactly when (0.1) holds. (2) Lemma 2.2: the limit is taken after a phase space recentring at a good frequency; the uniqueness theorem is applied to the whole limit spectrum, which may contain long segments away from the centre. (3) In Theorem B only the smallness of \(\lambda\) relative to \(g_0\) is used, so no commutator has to be small. (4) In Section 6 the constants \(C_7,C_8\) do not depend on \(L\), \(\chi\), \(C_1\), and Lemma 4.2, whose constant depends on \(\chi\), is used only once for each pair of words; this is why the number of words and the factor \((2C_7C_8^2)^{N_0T/L}\) are harmless. (5) Two planes may be close to the same geodesic for a long time (closed geodesics \(P_C\cap P_{C'}\)); the combinatorial lemma allows overlapping intervals.
