*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). Two other AI agents audited the preceding version in a hostile way: `AUDIT-A-STABILITY-DIMENSION-2.md` (Sections 0 to 4) and `AUDIT-B-STABILITY-DIMENSION-2.md` (Sections 0 and 5 to 8). They found no mathematical error; this version contains their corrections, which concern credit and wording. The document cited as [SP] is `spectral-property-2d/SPECTRAL-PROPERTY-2D.md`, with its programs; its audit is `AUDIT-SPECTRAL-PROPERTY-2D.md`. The note cited as [S1] is `NOTE-STABILITY-DIMENSION-1.md`. The addendum `NOTE-STABILITY-ADDENDUM.md` treats three points that are left open here, all of them for regular parts that are flat at the blow-up point: the set of all data with this blow-up behaviour, the symmetries of the equation, and regular parts that are not small. The text is unrefereed, and no human has checked it. sha256 of this version: c71f5cb153eb470fa2906974ec43978443618d2dfd8577103098c73fa4cf93c1.*

*Display version of 31 December 2026: simple formulas are written as plain text, because GitHub renders only a limited number of formulas per page. The content is unchanged.*

# Stability of the pseudo-conformal blow-up solution on a finite-codimensional manifold of initial data: the cubic NLS in the plane

*Corrected version, 30 December 2026. Written by an AI agent; not refereed by a human mathematician (see Section 8.4).*

**About this version.** This is the corrected version of a note which was audited on the same day. The audited version (version 1) has the sha256 `403d181a50a5e0fb7d93a7835838d4fa755863439e6260844bb1039f34bfd551`. Two external audits, one of Sections 0 to 4 and one of Sections 0 and 5 to 8, derived every statement again and found no mathematical error and no gap; no statement, no estimate and no exponent had to be changed. The corrections are: (1) *The quoted theorem.* There is now a separate document [SP] with a complete proof of the quoted Spectral Property in which all computations have rigorous error bounds; it was audited, too. The opening and Sections 1.2, 8.3, 8.4 and 9 say so. (2) *Credit and literature* (Section 8.2): Li; Chang–Gustafson–Nakanishi–Tsai; Erdoğan–Green and Murata; Röckner–Su–Zhang; Martel–Naumkin; the separate note [S1] on d = 1. (3) *Wording.* The norm in which u(t)−S(t) stays small is named (opening, Sections 0.5 and 8.2); three short reasons were added (Sections 5.2, 6.3 and 6.4); the place where the abbreviation λ is introduced (Section 5.2); the order of two sentences in Section 7.2; a direct reason why the data must be restricted (Section 8.2). (4) *Section 8.4* says what has been checked since version 1.

**What is proved.** For the equation iu<sub>t</sub>+Δu+|u|<sup>2</sup>u = 0 on ℝ<sup>2</sup>, without any symmetry assumption, we construct in one fixed Banach space X<sub>N</sub> of initial data (the space used by Bourgain and Wang in 1997) a real-analytic submanifold ℳ of finite codimension that contains S(−1), where S is the explicit pseudo-conformal blow-up solution. Every datum on ℳ gives a solution that blows up at time t = 0 at the point x = 0 with the profile and the rate of S: the difference u(t)−S(t) stays small in X<sub>N/2−1</sub> up to the blow-up time and has a limit z<sup>\*</sup> in this space, and $`|u(t)|^2dx\rightharpoonup\|Q\|_{L^2}^2\delta_0+|z^*|^2dx`$. The codimension of ℳ is computed exactly; it is N(N−1)+8, where the even integer N ≥ 8 is the order of the derivatives and of the weight in the norm of X<sub>N</sub>.

**What is quoted.** The proof uses one result from the research literature that is not proved here: the *Spectral Property* in dimension two, which is Theorem 2 (case of dimension two) of

> G. Fibich, F. Merle, P. Raphaël, *Proof of a Spectral Property related to the singularity formation for the L<sup>2</sup> critical nonlinear Schrödinger equation*, Physica D 220 (2006), 1–13; cited as [FMR].

It says that an explicit quadratic form for pairs of real functions (in each component −Δ plus an explicit, exponentially decaying potential) is positive definite under eight explicit linear conditions; the exact statement is Theorem 1.1 below. The paper is refereed. Its proof is computer-assisted: the statement is reduced to the numbers of zeros of finitely many solutions of ordinary differential equations and to the signs of finitely many scalar products, and these are determined with ordinary numerical methods, without rigorous bounds for the errors. Theorems A and B depend on this result. It is used at one place only, in the proof of Corollary 1.2. There is also a complete proof of Theorem 1.1, with the constant δ<sub>\*</sub> = 1/20, in which all computations have rigorous error bounds. It is given in a separate document with programs, cited as [SP], which does not use [FMR] and was audited separately (Sections 8.3 and 8.4). So Theorems A and B can be based on [FMR] or on [SP], and in the second case they do not depend on any computation without rigorous error bounds. More about Theorem 1.1, also about an unpublished erratum to [FMR] and a later computation of some of these numbers, is said in Section 8.3.

**What is proved here.** All other spectral facts, the whole linear theory and the nonlinear estimates are proved in the text. The textbook facts that are used, among them the sharp Gagliardo–Nirenberg inequality of Weinstein and the uniqueness of Q, are listed in Section 9. Section 8.4 names the five places which an auditor should check most carefully, and it says what has been checked by whom, and what only by the author.

**Contents.** 0 Results. 1 Spectral facts. 2 The resolvent on the continuous spectrum. 3 Flat profiles. 4 The space Y<sub>0</sub> and its codimension. 5 The regular part. 6 The nonlinear problem. 7 Proof of Theorems A and B. 8 What is new, what is not, what is not proved; the Spectral Property; for the auditor. 9 Textbook facts and references.

---

## 0. Results

### 0.1 The equation and the two pictures

We consider

```math
iu_t+\Delta u+|u|^2u=0,\qquad u=u(t,x)\inℂ,\ x\inℝ^2.\qquad(0.1)
```

Let Q be the positive radial solution of

```math
\Delta Q-Q+Q^3=0\ \text{ on }ℝ^2,\qquad Q(x)\to0\ (|x|\to\infty),\qquad(0.2)
```

and

```math
S(t,x)=|t|^{-1}\,Q\Big(\frac x{|t|}\Big)\exp\Big(-\frac{i|x|^2}{4|t|}+\frac i{|t|}\Big),\qquad t<0.\qquad(0.3)
```

*Pseudo-conformal transformation.* Let v = v(τ,y) be defined for τ ≥ 0 and put for −1 ≤ t < 0

```math
u(t,x)=e^i\,|t|^{-1}\,v\Big(\frac1{|t|}-1,\frac x{|t|}\Big)e^{-i|x|^2/(4|t|)} .\qquad(0.4)
```

With λ = |t|, τ = λ<sup>−1</sup>−1, y = x/λ, $`E=e^i\lambda^{-1}e^{-i|x|^2/(4\lambda)}`$ we have λ<sub>t</sub> = −1, τ<sub>t</sub> = λ<sup>−2</sup>, y<sub>t</sub> = y/λ, and

```math
iu_t=E\Big[\tfrac i{\lambda^2}v_\tau+\tfrac i\lambda y\cdot\nabla v+\tfrac i\lambda v+\tfrac{|y|^2}4v\Big],\qquad\Delta u=E\Big[\tfrac1{\lambda^2}\Delta v-\tfrac i\lambda y\cdot\nabla v-\tfrac i\lambda v-\tfrac{|y|^2}4v\Big],
```

so $`iu_t+\Delta u+|u|^2u=E\lambda^{-2}(iv_\tau+\Delta v+|v|^2v)`$: u solves (0.1) on [−1,0) if and only if v solves (0.1) on [0,∞). The soliton v = e<sup>iτ</sup> Q corresponds to u = S, and

```math
u(-1)=𝒞\,v(0),\qquad(𝒞h)(x):=e^{i-i|x|^2/4}h(x),\qquad S(-1)=𝒞Q.\qquad(0.5)
```

### 0.2 The space of initial data

**N is a fixed even integer, N ≥ 8**, and ⟨y⟩ = (1+|y|<sup>2</sup>)<sup>1/2</sup>,

```math
X_N=\{f\in H^N(ℝ^2;ℂ):\langle y\rangle^Nf\in L^2\},\qquad\|f\|_{X_N}=\|f\|_{H^N}+\|\langle y\rangle^Nf\|_{L^2},\qquad(0.6)
```

regarded as a *real* Banach space. This is the space X<sub>A</sub>, A = N, of [BW, (1.17)]. (X<sub>m</sub> for other m is defined in the same way.) X<sub>N</sub> is an algebra, ‖f‖<sub>X<sub>N</sub></sub> is equivalent to $`\sum_{a+b\le N}\||y|^a\nabla^bf\|_{L^2}`$ (see (3.1)), and 𝒞 is an isomorphism of X<sub>N</sub>. We use the closed subspaces

```math
𝒫_N=\{z\in X_N:\partial^\alpha z(0)=0,\ |\alpha|\le N-2\},\qquad𝔽_N=\Big\{g\in X_N:\int y^\alpha g\,dy=0,\ |\alpha|\le N-2\Big\}.
```

𝒫<sub>N</sub> is the space 𝒫<sub>A</sub>, A = N, of [BW, (1.19)] for d = 2. Put $`\kappa:=\frac{N+1}2`$.

A map between real Banach spaces is *real-analytic* if near every point f<sub>0</sub> of its (open) domain it is the sum of a series ∑<sub>j≥0</sub> P<sub>j</sub>(f−f<sub>0</sub>) of continuous homogeneous polynomials of degree j with ∑<sub>j</sub> ‖P<sub>j</sub>‖ϵ<sup>j</sup> < ∞ for some ϵ > 0. A subset ℳ of a real Banach space X is a *real-analytic submanifold of codimension m* if every p ∈ ℳ has an open neighbourhood V such that for some decomposition X = Y⊕Z into closed subspaces with dim<sub>ℝ</sub> Z = m, some open set U ⊂ Y, 0 ∈ U, and some real-analytic G: U → Z with G(0) = 0 we have ℳ∩V = {p+f+G(f): f ∈ U}.

### 0.3 The theorem in the variables (τ,y)

**Theorem A.** *There are a closed real subspace Y<sub>0</sub> ⊂ X<sub>N</sub> of codimension exactly N(N−1)+8, numbers r, C > 0 and a real-analytic map $`\Psi:B_r:=\{f\in Y_0:\|f\|_{X_N}<r\}\to X_N`$, $`\|\Psi(f)\|_{X_N}\le C\|f\|_{X_N}^2`$, with the following properties.*

1. *(Solutions.) For f ∈ B<sub>r</sub> the solution v of (0.1) with v(0) = Q+f+Ψ(f) exists for all τ ≥ 0, v ∈ C([0,∞); X<sub>N</sub>), and v(τ) = e<sup>iτ</sup>(Q+η(τ)) with*

   $`\displaystyle \|\eta(\tau)\|_{H^N}\le C\|f\|_{X_N},\qquad\|\eta(\tau)\|_{L^\infty}\le C\langle\tau\rangle^{-1}\|f\|_{X_N},\qquad\|e^{-\langle y\rangle/8}\eta(\tau)\|_{H^{N-2}}\le C\langle\tau\rangle^{-\kappa}\|f\|_{X_N}.\qquad(0.7)`$
2. *(Scattering.) With g := Ωf ∈ 𝔽<sub>N</sub>: $`\|v(\tau)-e^{i\tau}Q-e^{i\tau\Delta}g\|_{H^N}\to0`$ as τ → ∞. Ω is an isomorphism of Y<sub>0</sub> onto 𝔽<sub>N</sub> (it is a wave operator, see Lemma 2.4).*
3. *(Manifold.) $`ℳ_0:=\{Q+f+\Psi(f):f\in B_r\}`$ is a real-analytic submanifold of X<sub>N</sub> of codimension exactly N(N−1)+8 with the tangent space Y<sub>0</sub> at Q. More precisely, let Z<sub>0</sub> be any complement of Y<sub>0</sub> in X<sub>N</sub>. After a further decrease of r, which depends on Z<sub>0</sub> (parts 1, 2 and 4 remain true), we have ℳ<sub>0</sub> = {Q+f+G(f): f ∈ U} with an open neighbourhood U of 0 in Y<sub>0</sub> and a real-analytic map G: U → Z<sub>0</sub>, G(0) = 0, DG(0) = 0. So for every small f ∈ Y<sub>0</sub> there is exactly one G(f) ∈ Z<sub>0</sub> with Q+f+G(f) ∈ ℳ<sub>0</sub>.*
4. *(Uniqueness.) There is ε<sub>1</sub> > 0, which does not depend on r, such that the solutions in part 1 are exactly the solutions v ∈ C([0,∞); X<sub>N</sub>) of (0.1) of the form v = e<sup>iτ</sup>(Q+ζ+ϖ+w) with ‖w‖<sub>𝕎</sub> < ε<sub>1</sub> in the norm (6.4), where ζ, ϖ are the functions (6.1) that belong to some g ∈ Ω(B<sub>r</sub>) and to z = z[g], the solution of Lemma 5.2 with z(0) = 𝔗g (Section 6.1). Here g = Ωf.*

Y<sub>0</sub> is explicit (Proposition 4.3): it is the set of all f ∈ X<sub>N</sub> that satisfy the 8 conditions Im ∫fn̄ dy = 0, n ∈ N<sub>0</sub> (the generalised kernel of the linearised operator, Lemma 1.5), and the $`\frac{N(N-1)}2`$ complex conditions h̃<sub>α</sub>(f) = 0, |α| ≤ N−2, where h̃<sub>α</sub>(f)/α! are the coefficients of the Taylor polynomial of degree N−2 at $`\vec k=0`$ of the function (4.2), a modified distorted Fourier transform of f.

### 0.4 The theorem in the variables (t,x)

**Theorem B.** *Let $`ℳ:=𝒞ℳ_0=\{e^{i-i|x|^2/4}(Q+f+\Psi(f)):f\in B_r\}`$, r small. ℳ is a real-analytic submanifold of X<sub>N</sub> of codimension exactly N(N−1)+8, it contains S(−1), and T<sub>S(−1)</sub> ℳ = 𝒞Y<sub>0</sub>. For every u<sub>0</sub> = 𝒞(Q+f+Ψ(f)) ∈ ℳ the solution u of (0.1) with u(−1) = u<sub>0</sub> exists on [−1,0), u ∈ C([−1,0); X<sub>N</sub>), and it blows up at t = 0 in the following sense.*

1. *(Stability up to the blow-up time.) There is z<sup>\*</sup> ∈ 𝒫<sub>N</sub>, $`\|z^*\|_{X_N}\le C\|f\|_{X_N}`$, such that for the solution z ∈ C([−1,0]; X<sub>N</sub>) of (0.1) with z(0) = z<sup>\*</sup>*

   $`\displaystyle \|u(t)-S(t)-z(t)\|_{X_{N/2-1}}\le C|t|\,\|f\|_{X_N}\qquad(-1\le t<0).\qquad(0.8)`$

   *In particular u(t)−S(t) → z<sup>\*</sup> in X<sub>N/2−1</sub> as t → 0<sup>−</sup>, and $`\|u(t)-S(t)\|_{X_{N/2-1}}\le C\|u_0-S(-1)\|_{X_N}`$ for −1 ≤ t < 0.*
2. *(Rate.) $`\big||t|\,\|\nabla u(t)\|_{L^2}-\|\nabla Q\|_{L^2}\big|\le C|t|`$ for −1 ≤ t < 0.*
3. *(Concentration of mass.) $`|u(t,x)|^2dx\rightharpoonup\|Q\|_{L^2}^2\,\delta_0+|z^*(x)|^2dx`$ weakly as measures (tested with bounded continuous functions) as t → 0<sup>−</sup>. In particular the blow-up point is x = 0, and the mass concentrated there is ‖Q‖<sub>L<sup>2</sup></sub><sup>2</sup>.*
4. *(Parametrisation.) f ↦ z<sup>\*</sup> is the restriction to B<sub>r</sub> of an isomorphism of Y<sub>0</sub> onto 𝒫<sub>N</sub>, namely $`z^*(x)=e^i(4\pi i)^{-1}e^{i|x|^2/4}\,\widehat{\Omega f}(x/2)`$. So ℳ is parametrised, analytically and one-to-one, by the regular parts z<sup>\*</sup> in a neighbourhood of 0 in the Bourgain–Wang space 𝒫<sub>N</sub>.*

### 0.5 Remarks

* **The codimension** is exact for the manifold constructed here (64 for N = 8). The summand 8 comes from the generalised kernel, N(N−1) from the vanishing of z<sup>\*</sup> at the blow-up point to the order N−2. It is not claimed that this codimension is optimal for the blow-up behaviour described in Theorem B; see Section 8.
* **Relation to the question of Bourgain and Wang.** They wrote [BW, p. 201], for d = 1, 2: "There is no doubt that elaborating the techniques presented here and an appropriate scattering theory should also lead to general stability of solutions of (1.1) nearby R̃, provided we restrict data to appropriate finite codimensional spaces." (R̃ is the pseudo-conformal blow-up solution.) We read "data" as initial data. Then Theorem B is a statement of this type for d = 2: the data are S(−1)+𝒞(f+G(f)), where f runs through a neighbourhood of 0 in the closed subspace Y<sub>0</sub> of finite codimension and G(f) is a correction in a fixed finite-dimensional space. The correction is of second order, it depends analytically on f, and it is uniquely determined by the condition that the datum lies in ℳ. The solution stays close to S in the norm of X<sub>N/2−1</sub> up to the blow-up time, see (0.8).
* **Radial data.** The construction commutes with rotations. So for radial data the same proof gives a manifold in the space of radial functions in X<sub>N</sub>; its codimension is N+4: in (4.5) only the 4 radial elements iQ, Q<sub>1</sub>, i|y|<sup>2</sup>Q, ρ of N<sub>0</sub> and the N/2 complex conditions belonging to Δ<sup>j</sup> a<sub>f</sub>(0), 0 ≤ j ≤ N/2−1, remain. (For radial f the function h̃<sub>f</sub> in (4.2) is radial, so the Taylor polynomial of degree N−2 of a<sub>f</sub> is a polynomial in $`|\vec k|^2`$. The remaining conditions are independent on radial functions: the surjective map in Step 4 of the proof of Proposition 4.3 commutes with O(2), if the family (h̃<sub>α</sub>(f))<sub>α</sub> is identified with the Taylor polynomial $`\sum_\alpha\tilde h_\alpha(f)\vec k^\alpha/\alpha!`$ of h̃<sub>f</sub>; so by averaging over O(2) it maps the radial functions onto the O(2)-invariant elements of its target.)
* **Notation.** C denotes constants that depend only on N and on fixed auxiliary functions. $`\hat f(\xi)=\int e^{-i\xi\cdot y}f(y)dy`$. ∇<sup>b</sup> f is the vector of all derivatives of order b.

### 0.6 Plan of the proof

Write v = e<sup>iτ</sup>(Q+η), ∂<sub>τ</sub> η = Aη+iF(η). The perturbation is decomposed as η = ζ+ϖ+w. ζ is the image of the regular solution z of (0.1), z(0) = z<sup>\*</sup>, under the pseudo-conformal transformation; it solves the free nonlinear equation exactly, so the cubic term causes no long-range effect. ϖ is the correction which the linear potential terms cause: U(τ)𝒲g = U<sub>0</sub>(τ)g+ϖ(τ) with the wave operator 𝒲. Because z<sup>\*</sup> is flat at 0, ĝ is flat at ξ = 0, and η decays locally like τ<sup>−κ</sup>; so the quadratic terms are O(τ<sup>−N−1</sup>) near the soliton. The remainder w is found by a contraction *from τ = ∞*, without modulation parameters. Three points are specific for d = 2.

* There is no explicit distorted Fourier transform. We use the limiting absorption principle in exponentially weighted spaces, with the logarithmic singularity of the resolvent at the threshold (Proposition 2.2). The absence of a threshold resonance and of non-zero eigenvalues follows from the Spectral Property (Lemma 1.4).
* The dispersive estimates that are needed are weighted L<sup>2</sup>-estimates, and they all follow from Plancherel's theorem in the time variable (Lemmas 2.3 and 3.2, Proposition 3.3).
* The space Y<sub>0</sub> = 𝒲(𝔽<sub>N</sub>) and its codimension are determined from an integral equation for ĝ near ξ = 0 (Section 4).

---

## 1. Spectral facts

### 1.1 Notation

Q is the positive radial solution of ΔQ−Q+Q<sup>3</sup> = 0 on ℝ<sup>2</sup> (it is unique). It is smooth, and $`|\partial^\alpha Q(y)|\le C_\alpha e^{-|y|}`$. Multiplying the equation by Q and by y·∇Q one gets $`\|\nabla Q\|_{L^2}^2+\|Q\|_{L^2}^2=\int Q^4`$ and $`\|Q\|_{L^2}^2=\frac12\int Q^4`$, so

```math
\|\nabla Q\|_{L^2}^2=\|Q\|_{L^2}^2=\tfrac12\int Q^4 .\qquad(1.1)
```

For real functions write (f,g) = ∫fg dy. For complex functions ω(f,g) := Im ∫fḡ dy. Put

```math
L_+=-\Delta+1-3Q^2,\qquad L_-=-\Delta+1-Q^2,\qquad \Lambda f=f+y\cdot\nabla f .
```

Λ is skew-symmetric, (Λf,g) = −(f,Λg), because the dimension is two. Put Q<sub>1</sub> := ΛQ, Q<sub>2</sub> := ΛQ<sub>1</sub>, q<sub>1</sub> := ‖Q<sub>1</sub>‖<sub>L<sup>2</sup></sub><sup>2</sup>. Then

```math
(Q,Q_1)=0,\qquad (Q,Q_2)=-q_1 .\qquad(1.2)
```

If v = e<sup>iτ</sup>(Q+η), then iv<sub>τ</sub>+Δv+|v|<sup>2</sup>v = 0 is equivalent to

```math
\partial_\tau\eta=A\eta+iF(\eta),\quad A\eta=i(\Delta\eta-\eta+𝖵\eta),\quad 𝖵\eta=2Q^2\eta+Q^2\bar\eta,\quad F(\eta)=Q(2|\eta|^2+\eta^2)+|\eta|^2\eta .\qquad(1.3)
```

A is real-linear. For real a, b: A(a+ib) = L<sub>−</sub> b − iL<sub>+</sub> a. Hence A = −i𝔏, 𝔏(a+ib) := L<sub>+</sub> a + iL<sub>−</sub> b, and

```math
\omega(Af,g)=-\omega(f,Ag),\qquad f,g\in H^2 .\qquad(1.4)
```

We write A<sub>0</sub> := i(Δ−1), U<sub>0</sub>(τ) := e<sup>τA<sub>0</sub></sup>, U(τ) := e<sup>τA</sup>; A−A<sub>0</sub> = i𝖵 is bounded, so U is a strongly continuous group on every H<sup>m</sup>(ℝ<sup>2</sup>).

**Elementary identities.** From the equation of Q (differentiate λQ(λy) in λ for the third one):

```math
L_-Q=0,\quad L_+\partial_jQ=0,\quad L_+Q_1=-2Q,\quad L_-(y_jQ)=-2\partial_jQ,\quad L_-(|y|^2Q)=-4Q_1 .\qquad(1.5)
```

### 1.2 The Spectral Property

Let 𝖫<sub>1</sub> := −Δ + 3Q y·∇Q, 𝖫<sub>2</sub> := −Δ + Q y·∇Q, and, for real functions ε<sub>1</sub>, ε<sub>2</sub> with ∇ε<sub>i</sub> ∈ L<sup>2</sup>, ε<sub>i</sub> ∈ L<sup>2</sup>(e<sup>−|y|</sup> dy),

```math
H(\varepsilon,\varepsilon):=\sum_{i=1,2}\int\big(|\nabla\varepsilon_i|^2+W_i\varepsilon_i^2\big)dy,\qquad W_1=3Q\,y\cdot\nabla Q,\quad W_2=Q\,y\cdot\nabla Q .
```

**Theorem 1.1** (Fibich, Merle, Raphaël [FMR, Theorem 2] for d = 2). *There is δ<sub>\*</sub> > 0 such that $`H(\varepsilon,\varepsilon)\ge\delta_*\big(\int|\nabla\varepsilon|^2+\int|\varepsilon|^2e^{-|y|}\big)`$ for all real ε<sub>1</sub>, ε<sub>2</sub> ∈ H<sup>1</sup>(ℝ<sup>2</sup>) with*

```math
(\varepsilon_1,Q)=(\varepsilon_1,Q_1)=(\varepsilon_1,y_jQ)=0,\qquad (\varepsilon_2,Q_1)=(\varepsilon_2,Q_2)=(\varepsilon_2,\partial_jQ)=0,\qquad j=1,2.\qquad(1.6)
```

Apart from the textbook facts in Section 9, this is the only fact in this note that is used and not proved here. Its proof in [FMR] is computer-assisted, without rigorous bounds for the numerical errors. With rigorous error bounds for all computations, and with δ<sub>\*</sub> = 1/20, it is proved in [SP, Corollary 2]; see Section 8.3.

**Corollary 1.2.** *Let ε<sub>1</sub>, ε<sub>2</sub> be real, bounded, with ∇ε<sub>i</sub> ∈ L<sup>2</sup>. If (1.6) holds and H(ε,ε) ≤ 0, then ε = 0.*

*Proof.* Let χ<sub>R</sub>(y) = 1 for |y| ≤ R, χ<sub>R</sub> = 2 − log|y|/log R for R ≤ |y| ≤ R<sup>2</sup>, χ<sub>R</sub> = 0 for |y| ≥ R<sup>2</sup>. Then $`\|\nabla\chi_R\|_{L^2}^2=2\pi/\log R\to0`$, so ∇(χ<sub>R</sub> ε<sub>i</sub>) → ∇ε<sub>i</sub> in L<sup>2</sup> and $`\int W_i\chi_R^2\varepsilon_i^2\to\int W_i\varepsilon_i^2`$. The numbers (1.6) for χ<sub>R</sub> ε tend to 0. The functions Q, Q<sub>1</sub>, y<sub>1</sub>Q, y<sub>2</sub>Q are linearly independent, and so are Q<sub>1</sub>, Q<sub>2</sub>, ∂<sub>1</sub>Q, ∂<sub>2</sub>Q; hence we can correct χ<sub>R</sub> ε<sub>1</sub>, χ<sub>R</sub> ε<sub>2</sub> by linear combinations of fixed functions in C<sub>c</sub><sup>∞</sup> with coefficients that tend to 0, such that (1.6) holds exactly. Theorem 1.1 for the corrected functions gives in the limit $`0\ge H(\varepsilon,\varepsilon)\ge\delta_*(\int|\nabla\varepsilon|^2+\int|\varepsilon|^2e^{-|y|})`$. □

(Linear independence of Q<sub>1</sub>, Q<sub>2</sub>: if Q<sub>2</sub> = cQ<sub>1</sub>, then $`-q_1=(Q,Q_2)=c(Q,Q_1)=0`$, which is false; the other statements follow from parity and from (Q,Q<sub>1</sub>) = 0.)

### 1.3 No eigenvalue except zero, no threshold resonance

We use the commutator identities 𝖫<sub>1</sub> = ½[L<sub>+</sub>,Λ], 𝖫<sub>2</sub> = ½[L<sub>−</sub>,Λ] (from [Δ,Λ] = 2Δ), that is, for functions for which the integrations by parts are justified,

```math
(𝖫_1f,g)=\tfrac12\big[(\Lambda f,L_+g)+(L_+f,\Lambda g)\big],\qquad (𝖫_2f,g)=\tfrac12\big[(\Lambda f,L_-g)+(L_-f,\Lambda g)\big].\qquad(1.7)
```

**Lemma 1.3.** *(a) L<sub>−</sub> ≥ 0 and ker L<sub>−</sub> = ℂQ. (b) (L<sub>+</sub> f,f) ≥ 0 for real f ∈ H<sup>1</sup> with (f,Q) = 0. (c) ker L<sub>+</sub> = span(∂<sub>1</sub>Q,∂<sub>2</sub>Q).*

*Proof.* (a) Q > 0 is an eigenfunction of L<sub>−</sub> for the eigenvalue 0, so 0 is the lowest eigenvalue and it is simple.

(b) By Weinstein's sharp Gagliardo–Nirenberg inequality [W1], $`\Phi(u):=\|\nabla u\|_{L^2}^2\|u\|_{L^2}^2-\frac12\|Q\|_{L^2}^2\int|u|^4\ge0`$ for u ∈ H<sup>1</sup>, and Φ(Q) = 0 by (1.1). Let (f,Q) = 0, f real. The coefficient of ϵ<sup>2</sup> in Φ(Q+ϵf) is, by (1.1), $`\|Q\|_{L^2}^2\big(\|f\|_{L^2}^2+\|\nabla f\|_{L^2}^2-3\int Q^2f^2\big)=\|Q\|_{L^2}^2(L_+f,f)`$, so it is ≥ 0 (the coefficient of ϵ vanishes).

(c) Let L<sub>+</sub> a = 0, a ∈ H<sup>2</sup> real; a decays exponentially with its derivatives. Since $`(\partial_iQ,y_jQ)=-\frac12\delta_{ij}\|Q\|_{L^2}^2`$, we may subtract a combination of ∂<sub>1</sub>Q, ∂<sub>2</sub>Q and assume (a,y<sub>j</sub> Q) = 0. By (1.5) $`(a,Q)=-\frac12(a,L_+Q_1)=0`$. Let α := (a,Q<sub>1</sub>), $`\varepsilon_1:=a-\frac\alpha{q_1}Q_1`$, ε<sub>2</sub> := 0. By (1.2) and parity (1.6) holds. By (1.7) and (1.5), (𝖫<sub>1</sub>a,a) = 0, $`(𝖫_1a,Q_1)=\frac12(\Lambda a,-2Q)=(a,Q_1)=\alpha`$, $`(𝖫_1Q_1,Q_1)=(L_+Q_1,\Lambda Q_1)=-2(Q,Q_2)=2q_1`$. So $`H(\varepsilon,\varepsilon)=-2\frac{\alpha^2}{q_1}+2\frac{\alpha^2}{q_1}=0`$, ε<sub>1</sub> = 0 by Corollary 1.2, $`a=\frac\alpha{q_1}Q_1`$, and $`0=L_+a=-\frac{2\alpha}{q_1}Q`$ gives α = 0, a = 0. □

**Lemma 1.4.** *Let ν ∈ ℂ∖{0} and let p, q ∈ C<sup>∞</sup>(ℝ<sup>2</sup>; ℂ) satisfy*

```math
-\Delta p-(\nu-1)p=Q^2(2p+q),\qquad -\Delta q+(\nu+1)q=Q^2(p+2q).\qquad(1.8)
```

*Then p = q = 0 in each of the following cases:*

*(i) p, q ∈ L<sup>2</sup>;*

*(ii) ν = 1, p = c+O(|y|<sup>−1</sup>) with a constant c, ∇p = O(|y|<sup>−2</sup>), and q, ∇q = O(e<sup>−ϵ|y|</sup>) for some ϵ > 0.*

*Proof.* Put a = p+q, b = p−q. Then (1.8) is equivalent to

```math
L_-b=\nu a,\qquad L_+a=\nu b .\qquad(1.9)
```

*Step 1: we may assume that ν > 0 and that a, b are real.* Let (a,b) ≠ (0,0). In case (ii) ν = 1. In case (i) a, b ∈ H<sup>2</sup> by (1.8), and b ∉ ker L<sub>−</sub>, because otherwise a = ν<sup>−1</sup>L<sub>−</sub> b = 0 and then b = ν<sup>−1</sup>L<sub>+</sub> a = 0. With ⟨f,g⟩ = ∫fḡ: ⟨L<sub>−</sub> b,b⟩ = ν⟨a,b⟩, ⟨L<sub>+</sub> a,a⟩ = ν⟨b,a⟩. The first number is real and positive by Lemma 1.3(a). So $`\langle b,a\rangle=\overline{\langle a,b\rangle}=\langle L_-b,b\rangle/\bar\nu`$ and $`\langle L_+a,a\rangle=\frac\nu{\bar\nu}\langle L_-b,b\rangle`$. Since $`\nu\int aQ=\int(L_-b)Q=0`$, the real and the imaginary part of a are orthogonal to Q, and Lemma 1.3(b) gives ⟨L<sub>+</sub> a,a⟩ ≥ 0. Hence ν/ν̄ > 0, so ν/ν̄ = 1, ν ∈ ℝ. So ν is real in both cases. Then the real and the imaginary part of (a,b) solve (1.9) and satisfy the hypotheses of the lemma, and we may assume that a, b are real. In case (i) we may also assume ν > 0: replace (a,b,ν) by (a,−b,−ν) (this exchanges p and q).

*Step 2: behaviour at infinity.* We claim that in all cases q, ∇q = O(e<sup>−ϵ|y|</sup>) and

```math
\nabla p=O(|y|^{-3/2}),\quad \text{and}\quad p=O(|y|^{-3/2})\ \text{ if }\nu\ne1 .\qquad(1.10)
```

The functions f<sub>1</sub> = Q<sup>2</sup>(2p+q), f<sub>2</sub> = Q<sup>2</sup>(p+2q) are O(e<sup>−|y|</sup>) with their derivatives, since p, q and all their derivatives are bounded (in case (i) p, q ∈ H<sup>m</sup> for all m by (1.8) and induction; in case (ii) use interior elliptic estimates on discs of radius 1). So q = (−Δ+ν+1)<sup>−1</sup>f<sub>2</sub> decays exponentially, and also p if 0 < ν < 1. If ν = 1+k<sup>2</sup>, k > 0, in case (i), then p̂ ∈ L<sup>2</sup> and $`(|\xi|^2-k^2)\hat p=\hat f_1`$ with f̂<sub>1</sub> smooth; so f̂<sub>1</sub> = 0 on the circle |ξ| = k, and $`p=\lim_{\epsilon\downarrow0}(-\Delta-k^2-i\epsilon)^{-1}f_1=\frac i4\int H^{(1)}_0(k|y-y'|)f_1(y')dy'`$. From $`H_0^{(1)}(z)=(\frac2{\pi z})^{1/2}e^{i(z-\pi/4)}(1+O(z^{-1}))`$, which may be differentiated, $`p(y)=c_k|y|^{-1/2}e^{ik|y|}\hat f_1(ky/|y|)+O(|y|^{-3/2})=O(|y|^{-3/2})`$, and the same for ∇p. If ν = 1 in case (i), then −Δp = f<sub>1</sub>, |ξ|<sup>2</sup>p̂ = f̂<sub>1</sub> with p̂ ∈ L<sup>2</sup>; so f̂<sub>1</sub>(0) = 0, ∇f̂<sub>1</sub>(0) = 0 and $`p=-\frac1{2\pi}\int\log|y-y'|f_1(y')dy'=O(|y|^{-2})`$, ∇p = O(|y|<sup>−3</sup>). In case (ii) the claim is part of the hypothesis.

*Step 3: H(a,b) = 0.* (Here H(a,b) is H(ε,ε) for ε = (a,b); it is finite by (1.10).) Multiply L<sub>+</sub> a − νb = 0 by Λa and L<sub>−</sub> b − νa = 0 by Λb, add, and integrate over B<sub>R</sub> = {|y| < R}. For smooth real a

```math
\int_{B_R}(-\Delta a)\Lambda a=\int_{B_R}|\nabla a|^2+\frac R2\oint|\nabla a|^2-\oint a\,\partial_ra-R\oint(\partial_ra)^2,\qquad -\int_{B_R}3Q^2a\Lambda a=\int_{B_R}W_1a^2-\frac{3R}2\oint Q^2a^2,
```

where ∮ is the integral over |y| = R (for the second identity: aΛa = a<sup>2</sup>+½y·∇a<sup>2</sup> and $`\mathrm{div}(yQ^2)=2Q^2+2Q\,y\cdot\nabla Q`$). The same holds for b with Q<sup>2</sup> in place of 3Q<sup>2</sup> and W<sub>2</sub> in place of W<sub>1</sub>. Moreover

```math
a\Lambda a+b\Lambda b-\nu b\Lambda a-\nu a\Lambda b=\tfrac12\mathrm{div}\big(y(a^2+b^2-2\nu ab)\big),\qquad a^2+b^2-2\nu ab=2(1-\nu)p^2+2(1+\nu)q^2 .
```

So $`\int_{B_R}(|\nabla a|^2+W_1a^2+|\nabla b|^2+W_2b^2)`$ is a sum of boundary terms, which are bounded by $`C\big(R\oint|\nabla(a,b)|^2+\oint|(a,b)||\nabla(a,b)|+R|1-\nu|\oint p^2\big)+O(e^{-\epsilon'R})`$. By (1.10) (in case (ii): p bounded, ∇p = O(|y|<sup>−2</sup>), ν = 1) they tend to 0 as R → ∞.

*Step 4: conclusion.* By (1.9), (1.5), and integration by parts (one factor decays exponentially)

```math
(a,Q)=\tfrac1\nu(b,L_-Q)=0,\quad (a,y_jQ)=\tfrac1\nu(b,-2\partial_jQ)=-\tfrac2{\nu^2}(a,L_+\partial_jQ)=0,\quad (b,\partial_jQ)=0,\quad (b,Q_1)=\tfrac1\nu(a,-2Q)=0 .
```

Let α := (a,Q<sub>1</sub>), β := (b,Q<sub>2</sub>) and

```math
\varepsilon_1:=a-\frac\alpha{q_1}Q_1,\qquad \varepsilon_2:=b+\frac\beta{q_1}Q ,\qquad q_1=\|Q_1\|_{L^2}^2 .
```

By (1.2) and parity all conditions (1.6) hold: (ε<sub>1</sub>,Q<sub>1</sub>) = α−α = 0, $`(\varepsilon_2,Q_2)=\beta+\frac\beta{q_1}(-q_1)=0`$, and the others are clear. By (1.7) (one factor decays exponentially)

```math
(𝖫_1a,Q_1)=\tfrac12\big[(\Lambda a,-2Q)+\nu(b,Q_2)\big]=\alpha+\tfrac12\nu\beta,\quad (𝖫_1Q_1,Q_1)=2q_1,\quad (𝖫_2b,Q)=\tfrac12\nu(a,Q_1)=\tfrac12\nu\alpha,\quad (𝖫_2Q,Q)=0 .
```

Therefore, with Step 3,

```math
H(\varepsilon,\varepsilon)=0-\frac{2\alpha}{q_1}\Big(\alpha+\frac{\nu\beta}2\Big)+\frac{\alpha^2}{q_1^2}\,2q_1+\frac{2\beta}{q_1}\cdot\frac{\nu\alpha}2=0 .
```

ε<sub>i</sub> is bounded and ∇ε<sub>i</sub> ∈ L<sup>2</sup>. By Corollary 1.2 ε = 0, so $`b=-\frac\beta{q_1}Q`$. Then νa = L<sub>−</sub> b = 0 and νb = L<sub>+</sub> a = 0, so a = b = 0. □

### 1.4 The generalised kernel

Since |y|<sup>2</sup>Q is radial, it is orthogonal to ker L<sub>+</sub>, and there is a unique radial ρ ∈ H<sup>2</sup> with L<sub>+</sub> ρ = |y|<sup>2</sup>Q; ρ and its derivatives are O(e<sup>−|y|/2</sup>). By (1.5), and because $`(|y|^2Q,Q_1)=\int|y|^2Q^2+\frac12\int|y|^2y\cdot\nabla Q^2=-\int|y|^2Q^2`$,

```math
(Q,\rho)=-\tfrac12(L_+Q_1,\rho)=-\tfrac12(Q_1,|y|^2Q)=\tfrac12\int|y|^2Q^2\ne0 .\qquad(1.11)
```

**Lemma 1.5.** *The space $`N_0:=\bigcup_{j\ge1}\{f\in H^{2j}(ℝ^2;ℂ):A^jf=0\}`$ has real dimension 8; it is spanned by*

```math
iQ,\quad \partial_1Q,\ \partial_2Q,\quad Q_1,\quad iy_1Q,\ iy_2Q,\quad i|y|^2Q,\quad \rho,
```

*and A<sup>4</sup> = 0 on N<sub>0</sub>. The form ω is non-degenerate on N<sub>0</sub>×N<sub>0</sub>.*

*Proof.* By (1.5) and A(a+ib) = L<sub>−</sub> b − iL<sub>+</sub> a: A(iQ) = A(∂<sub>j</sub> Q) = 0, AQ<sub>1</sub> = 2iQ, A(iy<sub>j</sub> Q) = −2∂<sub>j</sub> Q, A(i|y|<sup>2</sup>Q) = −4Q<sub>1</sub>, Aρ = −i|y|<sup>2</sup>Q. So the span N<sub>\*</sub> of the eight functions satisfies AN<sub>\*</sub> ⊂ N<sub>\*</sub>, A<sup>4</sup>N<sub>\*</sub> = 0, N<sub>\*</sub> ⊂ N<sub>0</sub>. By Lemma 1.3 $`\ker A=\mathrm{span}(iQ,\partial_1Q,\partial_2Q)\subset N_*`$. Suppose f = a+ib ∈ H<sup>2</sup> and Af ∈ N<sub>\*</sub>; we show f ∈ N<sub>\*</sub>, which gives N<sub>0</sub> = N<sub>\*</sub> by induction. Write $`Af=c_1Q_1+\sum_jd_j\partial_jQ+c_2\rho+i(c_3Q+\sum_je_jy_jQ+c_4|y|^2Q)`$. Then $`L_-b=c_1Q_1+\sum d_j\partial_jQ+c_2\rho`$; taking the scalar product with Q we get c<sub>2</sub>(ρ,Q) = 0, so c<sub>2</sub> = 0. And $`-L_+a=c_3Q+\sum e_jy_jQ+c_4|y|^2Q`$; the scalar product with ∂<sub>i</sub> Q gives e<sub>i</sub> = 0. So Af is a combination of Q<sub>1</sub>, ∂<sub>j</sub> Q, iQ, i|y|<sup>2</sup>Q, which are images under A of elements of N<sub>\*</sub>, and f ∈ N<sub>\*</sub> + ker A = N<sub>\*</sub>.

The matrix of ω: $`\omega(a+ib,c+id)=\int(bc-ad)`$. By parity and (1.2) the only non-zero pairings of basis elements are ω(iQ,ρ) = (Q,ρ) ≠ 0, $`\omega(Q_1,i|y|^2Q)=-(Q_1,|y|^2Q)\ne0`$, $`\omega(\partial_jQ,iy_jQ)=-(\partial_jQ,y_jQ)=\frac12\|Q\|_{L^2}^2\ne0`$, and possibly ω(ρ,i|y|<sup>2</sup>Q). So ω is non-degenerate. □

Let (n<sub>j</sub>)<sub>j≤8</sub> be a basis of N<sub>0</sub> and (m<sub>j</sub>) the basis of N<sub>0</sub> with ω(n<sub>i</sub>,m<sub>j</sub>) = δ<sub>ij</sub>. Put

```math
P_0f:=\sum_{j=1}^8\omega(f,m_j)n_j,\qquad P_c:=I-P_0 .\qquad(1.12)
```

P<sub>0</sub> is the projection onto N<sub>0</sub> along {f: ω(f,n) = 0 ∀n ∈ N<sub>0</sub>}. By (1.4) P<sub>0</sub> commutes with A and with U(τ), and ω(P<sub>0</sub>f,g) = ω(f,P<sub>0</sub>g). On N<sub>0</sub> the group U(τ) is a polynomial in τ of degree ≤ 3.

### 1.5 Bounds in Sobolev spaces

**Lemma 1.6.** *For every m ∈ [0,∞) there is C<sub>m</sub> with $`\|U(\tau)P_cf\|_{H^m}\le C_m\|f\|_{H^m}`$ for all τ ∈ ℝ, f ∈ H<sup>m</sup>(ℝ<sup>2</sup>; ℂ).*

*Proof.* *Coercivity.* There is c<sub>0</sub> > 0 with

```math
\langle𝔏f,f\rangle:=(L_+a,a)+(L_-b,b)\ \ge\ c_0\|f\|_{H^1}^2,\qquad f=a+ib\in H^1,\ P_0f=0 .\qquad(1.13)
```

P<sub>0</sub>f = 0 means in particular $`(a,Q)=(a,|y|^2Q)=(a,y_jQ)=0`$ and $`(b,Q_1)=(b,\rho)=(b,\partial_jQ)=0`$. By Lemma 1.3 both forms are ≥ 0. If (1.13) fails, there is a sequence a<sub>n</sub> with these orthogonality properties, ‖a<sub>n</sub>‖<sub>H<sup>1</sup></sub> = 1, (L<sub>+</sub> a<sub>n</sub>,a<sub>n</sub>) → 0 (or a sequence b<sub>n</sub> for L<sub>−</sub>). Let a<sub>n</sub> ⇀ a in H<sup>1</sup>. Then $`3\int Q^2a^2=\lim3\int Q^2a_n^2=1`$, so a ≠ 0, and (L<sub>+</sub> a,a) ≤ 0. So a minimises the form (L<sub>+</sub> ·,·) on {(·,Q) = 0}, L<sub>+</sub> a = cQ, $`a=-\frac c2Q_1+\sum d_j\partial_jQ`$. From (a,|y|<sup>2</sup>Q) = 0 and (1.11) c = 0, and from (a,y<sub>j</sub> Q) = 0 d<sub>j</sub> = 0: a contradiction. For b<sub>n</sub>: the limit b ≠ 0 satisfies L<sub>−</sub> b = 0, b = cQ, and (b,ρ) = 0 gives c = 0, a contradiction.

*Odd m.* For f ∈ H<sup>3</sup>, P<sub>0</sub>f = 0, v = U(τ)f: $`\frac{d}{d\tau}\langle𝔏v,v\rangle=2\mathrm{Re}\langle𝔏v,Av\rangle=2\mathrm{Re}\langle𝔏v,-i𝔏v\rangle=0`$. With (1.13) and density $`\|U(\tau)P_cf\|_{H^1}\le C\|f\|_{H^1}`$. Since A<sup>j</sup> commutes with U(τ)P<sub>c</sub>, $`\|A^jU(\tau)P_cf\|_{H^1}\le C\|A^jP_cf\|_{H^1}\le C\|f\|_{H^{2j+1}}`$. As $`\|g\|_{H^{s+2}}\le C\|A_0g\|_{H^s}\le C(\|Ag\|_{H^s}+\|g\|_{H^s})`$, induction gives $`\|g\|_{H^{2j+1}}\le C(\|A^jg\|_{H^1}+\|g\|_{H^1})`$, and the claim holds for m = 2j+1.

*The other m.* By (1.4) $`\omega(U(\tau)P_cf,g)=\omega(f,U(-\tau)P_cg)`$. So the bound for m = 1 gives a bound in H<sup>−1</sup>, uniform in τ. Interpolate between H<sup>−1</sup> and H<sup>2j+1</sup>. (The operator B = U(τ)P<sub>c</sub> is only real-linear. It is the sum of the complex-linear operator f ↦ ½(Bf−iB(i f)) and the antilinear operator f ↦ ½(Bf+iB(i f)). Both satisfy the same bounds as B, and interpolation is applied to each of them.) □

---

## 2. The resolvent on the continuous spectrum

### 2.1 Vector notation, weighted spaces

For f: ℝ<sup>2</sup> → ℂ let $`\vec f:=(f,\bar f)^T`$. By (1.3) $`\overrightarrow{Af}=-iℋ\vec f`$ with

```math
ℋ=ℋ_0+V,\quad ℋ_0=\begin{pmatrix}-\Delta+1&0\\0&\Delta-1\end{pmatrix},\quad V=\begin{pmatrix}-2Q^2&-Q^2\\Q^2&2Q^2\end{pmatrix};\qquad \sigma_1=\begin{pmatrix}0&1\\1&0\end{pmatrix},\ \sigma_3=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
```

We have σ<sub>1</sub>ℋσ<sub>1</sub> = −ℋ, $`(𝖵f)=-(V\vec f)_1`$, and σ<sub>3</sub>V is real and symmetric. A function Ψ = (ψ<sub>1</sub>,ψ<sub>2</sub>)<sup>T</sup> satisfies (ℋ−ν)Ψ = 0 if and only if p = ψ<sub>1</sub>, q = ψ<sub>2</sub> satisfy (1.8). So Lemma 1.4 says: *ℋ has no eigenvalue in ℂ∖{0} (with eigenfunctions in L<sup>2</sup>), and no threshold resonance at ν = 1*, that is, no solution Ψ ≠ 0 of (ℋ−1)Ψ = 0 with the behaviour at infinity described in Lemma 1.4(ii). (Solutions with ψ<sub>1</sub> ∼ c log|y|, c ≠ 0, are not excluded. They exist, for example Ψ̃<sub>0</sub> in Proposition 2.2, and they do no harm.)

Fix the weight and the spaces

```math
\varrho(y):=e^{-\langle y\rangle/8},\qquad 𝔼:=\{u:\varrho u\in L^2(ℝ^2)\},\qquad 𝔼':=\{u:\varrho^{-1}u\in L^2(ℝ^2)\},\qquad(2.1)
```

with the norms ‖ϱu‖<sub>L<sup>2</sup></sub>, ‖ϱ<sup>−1</sup>u‖<sub>L<sup>2</sup></sub>; the same letters are used for vector valued functions. $`|\partial^\alpha\varrho^{\pm1}|\le C_\alpha\varrho^{\pm1}`$. For integers m ≥ 0 let 𝔼<sup>m</sup>, 𝔼′<sup>m</sup> be the spaces with norms ‖ϱu‖<sub>H<sup>m</sup></sub>, ‖ϱ<sup>−1</sup>u‖<sub>H<sup>m</sup></sub>. Multiplication by Q<sup>2</sup>, or by Qϱ<sup>−1</sup>, is bounded 𝔼<sup>m</sup> → 𝔼′<sup>m</sup>, since Qϱ<sup>−3</sup> is bounded with all derivatives.

**Free resolvents.** For k > 0 let $`R_0^\pm(k):=(-\Delta-k^2\mp i0)^{-1}`$, ℛ(k) := (−Δ+2+k<sup>2</sup>)<sup>−1</sup>, with the convolution kernels $`\frac i4H_0^{(1)}(k|x|)`$ (for R<sub>0</sub><sup>+</sup>), $`-\frac i4H_0^{(2)}(k|x|)`$ (for R<sub>0</sub><sup>−</sup>), and $`\frac1{2\pi}K_0((2+k^2)^{1/2}|x|)`$. Put

```math
𝐑_0^\pm(k):=\mathrm{diag}\big(R_0^\pm(k),-ℛ(k)\big)=\big(ℋ_0-(1+k^2)\mp i0\big)^{-1},\qquad D_\pm(k):=1+𝐑_0^\pm(k)V .
```

We use the following standard facts on Bessel functions: $`H_0^{(1)}=J_0+iY_0=\overline{H_0^{(2)}}`$ on (0,∞);

```math
H_0^{(1)}(z)=e^{iz}h(z),\quad |h^{(j)}(z)|\le C_jz^{-\frac12-j}\ (z\ge1),\quad h(z)=\big(\tfrac2{\pi z}\big)^{\frac12}e^{-i\pi/4}\big(1+O(z^{-1})\big),\qquad(2.2)
```

with an expansion that may be differentiated; and $`\frac\pi2Y_0(z)=(\log\frac z2+\gamma)J_0(z)+𝖥(z)`$ with an even entire function 𝖥, 𝖥(0) = 0. So for 0 < z ≤ 1: $`|H^{(1)}_0(z)|\le C(1+|\log z|)`$, $`|\partial_z^jH_0^{(1)}(z)|\le C_jz^{-j}`$ (j ≥ 1).

**Lemma 2.1.** *(a) 𝐑<sub>0</sub><sup>±</sup>(k): 𝔼′ → 𝔼 is a Hilbert–Schmidt operator which depends smoothly on k > 0, and for k ≥ k<sub>1</sub> > 0, j ≥ 0: $`\|\partial_k^j𝐑^\pm_0(k)\|_{𝔼'\to𝔼}\le C_{j,k_1}k^{-1/2}`$.*

*(b) Let c<sub>\*</sub> ∈ ℂ and $`\lambda_k:=-\frac1{2\pi}\log k+c_*`$. There is k<sub>0</sub> > 0 such that for 0 < k < k<sub>0</sub>*

```math
R_0^+(k)=\tilde R(k^2)+\lambda_k𝒥(k^2),\qquad R_0^-(k)=\tilde R(k^2)+(\lambda_k-\tfrac i2)𝒥(k^2),\qquad(2.3)
```

*where R̃(s), 𝒥(s) and ℛ (as a function of s = k<sup>2</sup>) are analytic functions of s, |s| < k<sub>0</sub><sup>2</sup>, with values in the Hilbert–Schmidt operators 𝔼′ → 𝔼. 𝒥(k<sup>2</sup>) has the kernel $`J_0(k|x-y|)=\frac1{2\pi}\int_{S^1}e^{ik\omega\cdot(x-y)}d\omega`$, and R̃(0) has the kernel $`-\frac1{2\pi}\log|x-y|+c'`$ with $`c'=\frac i4-\frac1{2\pi}(\gamma-\log2)-c_*`$.*

*Proof.* (a) A convolution operator with kernel G(x−y) has as an operator 𝔼′ → 𝔼 the Hilbert–Schmidt norm $`(\iint\varrho(x)^2|G(x-y)|^2\varrho(y)^2dxdy)^{1/2}`$. By (2.2), with r = |x−y|, $`|\partial_k^jH_0^{(1)}(kr)|\le C_jr^j(kr)^{-1/2}`$ for kr ≥ 1 and ≤ C<sub>j</sub>(k<sup>−j</sup>+|log kr|) for kr ≤ 1. The square integral over kr ≥ 1 is ≤ C<sub>j</sub> k<sup>−1</sup>, the one over kr ≤ 1 is ≤ C<sub>j,k<sub>1</sub></sub> k<sup>−2</sup>. For K<sub>0</sub>(μr), μ = (2+k<sup>2</sup>)<sup>1/2</sup>, use $`\int|\partial_\mu^jK_0(\mu|x|)|^2dx=C_j\mu^{-2-2j}`$.

(b) From the formula for Y<sub>0</sub>, $`\frac i4H_0^{(1)}(kr)-\lambda_kJ_0(kr)=J_0(kr)\big[\frac i4-\frac1{2\pi}(\log r+\gamma-\log2)-c_*\big]-\frac1{2\pi}𝖥(kr)`$, and $`-\frac i4H_0^{(2)}=\frac i4H_0^{(1)}-\frac i2J_0`$. The functions $`J_0(\sqrt sr)`$ and $`𝖥(\sqrt sr)`$ are entire in s and bounded by $`e^{2|s|^{1/2}r}\le e^{r/16}`$ for |s| ≤ k<sub>0</sub><sup>2</sup>, k<sub>0</sub> ≤ 1/32 (for 𝖥 use the power series: $`|𝖥(z)|\le\sum_{m\ge1}\frac{(|z|/2)^{2m}}{(m!)^2}(1+\frac12+\dots+\frac1m)\le\sum_m\frac{|z|^{2m}}{(m!)^2}\le e^{2|z|}`$). So the kernels are analytic in s with values in L<sup>2</sup>(ϱ(x)<sup>2</sup>ϱ(y)<sup>2</sup>dxdy). For ℛ this is clear. □

### 2.2 The inverse of D<sub>±</sub>(k)

Let P<sub>1</sub> be the projection onto the first component, 𝖾<sub>1</sub> = (1,0)<sup>T</sup> (as a constant function an element of 𝔼), and $`\tilde{𝐑}(s):=\mathrm{diag}(\tilde R(s),-ℛ)`$, $`\tilde D(s):=1+\tilde{𝐑}(s)V`$, s = k<sup>2</sup>. Define the functional φ(Ψ) := ∫(VΨ)<sub>1</sub>dy on 𝔼. By (2.3)

```math
D_+(k)=\tilde D(k^2)+\lambda_k𝒥(k^2)P_1V,\qquad 𝒥(0)P_1V\Psi=\varphi(\Psi)𝖾_1 .\qquad(2.4)
```

**Proposition 2.2.** *(a) For k > 0 the operators D<sub>±</sub>(k) are invertible in 𝔼. Let M<sub>±</sub>(k) := D<sub>±</sub>(k)<sup>−1</sup>.*

*(b) For a suitable choice of c<sub>\*</sub> the operator D̃(0) is invertible in 𝔼, and with Ψ̃<sub>0</sub> := D̃(0)<sup>−1</sup>𝖾<sub>1</sub>*

```math
t_0:=\varphi(\tilde\Psi_0)\ne0 .\qquad(2.5)
```

*(c) $`\|\partial_k^jM_\pm(k)\|_{𝔼\to𝔼}\le C_j\max(1,k^{-j})`$ for all k > 0, j ≥ 0.*

*Proof.* (a) 𝐑<sub>0</sub><sup>±</sup>(k)V is compact in 𝔼, so it is enough to show that Ψ = −𝐑<sub>0</sub><sup>±</sup>(k)VΨ, Ψ ∈ 𝔼, implies Ψ = 0. By elliptic regularity Ψ is smooth, |∂<sup>α</sup> Ψ| ≤ C<sub>α</sub> e<sup>|y|/4</sup>, f := VΨ = O(e<sup>−|y|</sup>) with all derivatives, and (ℋ−1−k<sup>2</sup>)Ψ = 0. Since σ<sub>3</sub>V is real and symmetric, $`\int f\cdot\overline{\sigma_3\Psi}=\int\sigma_3V\Psi\cdot\overline\Psi`$ is real. On the other hand it is $`-\int f\cdot\overline{\sigma_3𝐑_0^\pm(k)f}=-\int f_1\overline{R_0^\pm(k)f_1}-\int f_2\overline{ℛ(k)f_2}`$, with imaginary part $`\pm c\int_{S^1}|\hat f_1(k\omega)|^2d\omega`$, c > 0. So f̂<sub>1</sub> = 0 on |ξ| = k. As in Step 2 of the proof of Lemma 1.4 $`\psi_1=-R_0^\pm(k)f_1=O(|y|^{-3/2})`$, and ψ<sub>2</sub> decays exponentially. So Ψ ∈ L<sup>2</sup>, and Ψ = 0 by Lemma 1.4(i) with ν = 1+k<sup>2</sup>.

(b) *Claim: if Ψ ∈ 𝔼, D̃(0)Ψ = β𝖾<sub>1</sub> with β ∈ ℂ, and φ(Ψ) = 0, then Ψ = 0* (for every choice of c<sub>\*</sub>). Indeed $`\Psi=\beta𝖾_1-\tilde{𝐑}(0)f`$, f = VΨ = O(e<sup>−|y|</sup>) with derivatives, (ℋ−1)Ψ = 0, and as ∫f<sub>1</sub> = φ(Ψ) = 0, $`\psi_1=\beta+\frac1{2\pi}\int\log|x-y|f_1(y)dy=\beta+O(|x|^{-1})`$, ∇ψ<sub>1</sub> = O(|x|<sup>−2</sup>), while $`\psi_2=ℛ(0)f_2=O(e^{-\epsilon|x|})`$ with ∇ψ<sub>2</sub>. By Lemma 1.4(ii) Ψ = 0.

Let D̃<sup>(1)</sup>, D̃<sup>(2)</sup> be the operators D̃(0) for two different values of c<sub>\*</sub>; by Lemma 2.1(b) $`\tilde D^{(1)}-\tilde D^{(2)}=\kappa'𝖾_1\varphi(\cdot)`$ with κ′ ≠ 0. Suppose that both are not injective: D̃<sup>(i)</sup> Ψ<sup>(i)</sup> = 0, Ψ<sup>(i)</sup> ≠ 0. By the claim φ(Ψ<sup>(i)</sup>) ≠ 0, and we may assume φ(Ψ<sup>(i)</sup>) = 1. Then $`\tilde D^{(1)}(\Psi^{(1)}-\Psi^{(2)})=-\kappa'𝖾_1`$ and φ(Ψ<sup>(1)</sup>−Ψ<sup>(2)</sup>) = 0. By the claim Ψ<sup>(1)</sup> = Ψ<sup>(2)</sup>, so κ′ = 0, a contradiction. So D̃(0), which is 1 plus a compact operator, is invertible for all c<sub>\*</sub> with at most one exception. If t<sub>0</sub> = 0, then the claim, applied to Ψ̃<sub>0</sub>, gives Ψ̃<sub>0</sub> = 0, which is impossible since D̃(0)Ψ̃<sub>0</sub> = 𝖾<sub>1</sub>.

*From now on c<sub>\*</sub> is fixed such that D̃(0) is invertible.*

(c) *Large k.* By Lemma 2.1(a) ‖𝐑<sub>0</sub><sup>±</sup>(k)V‖<sub>𝔼→𝔼</sub> → 0 for k → ∞; with (a) and continuity ‖M<sub>±</sub>(k)‖ ≤ C for k ≥ k<sub>1</sub>, for every k<sub>1</sub> > 0. Since ∂<sub>k</sub> M = −M(∂<sub>k</sub> 𝐑<sub>0</sub>)VM, all derivatives are bounded on [k<sub>1</sub>,∞).

*Small k.* We treat M<sub>+</sub>; for M<sub>−</sub> replace λ<sub>k</sub> by λ<sub>k</sub>−i/2. By (2.4) and Lemma 2.1(b), D<sub>+</sub>(k) = B(λ<sub>k</sub>)+ℰ<sub>k</sub> with

```math
B(\lambda):=\tilde D(0)+\lambda\,𝖾_1\varphi(\cdot),\qquad ℰ_k:=\tilde D(k^2)-\tilde D(0)+\lambda_k(𝒥(k^2)-𝒥(0))P_1V,\qquad \|\partial_k^jℰ_k\|\le C_jk^{2-j}(1+|\log k|).
```

If 1+λt<sub>0</sub> ≠ 0, then B(λ) is invertible and

```math
B(\lambda)^{-1}=\tilde D(0)^{-1}-\frac\lambda{1+\lambda t_0}\,\tilde\Psi_0\,\varphi(\tilde D(0)^{-1}\cdot) .\qquad(2.6)
```

Since |λ<sub>k</sub>| → ∞ for k → 0 and $`\partial_k\lambda_k=-\frac1{2\pi k}`$, the functions (1 + λ<sub>k</sub> t<sub>0</sub>)<sup>−1</sup> and $`\lambda_k(1+\lambda_kt_0)^{-1}=\frac1{t_0}(1-(1+\lambda_kt_0)^{-1})`$ are bounded for small k, and their j-th derivatives are O(k<sup>−j</sup>). So $`\|\partial_k^jB(\lambda_k)^{-1}\|\le C_jk^{-j}`$, and $`M_+(k)=(1+B(\lambda_k)^{-1}ℰ_k)^{-1}B(\lambda_k)^{-1}`$ satisfies the same bounds for 0 < k ≤ k<sub>1</sub>, if k<sub>1</sub> is small. □

### 2.3 Local smoothing and the wave operators

**Lemma 2.3.** *For every even m ≥ 0 there is C<sub>m</sub> with*

```math
\int_0^\infty\|\varrho U_0(\tau)f\|_{H^m}^2d\tau+\int_0^\infty\|\varrho U(\tau)P_cf\|_{H^m}^2d\tau\le C_m\|f\|_{H^m}^2,\qquad f\in H^m,\qquad(2.7)
```

*and, for G ∈ L<sup>2</sup>((τ,∞); 𝔼′<sup>m</sup>),*

```math
\Big\|\int_\tau^\infty U(\tau-s)P_cG(s)\,ds\Big\|_{H^m}+\Big\|\int_\tau^\infty U_0(\tau-s)G(s)\,ds\Big\|_{H^m}\le C_m\Big(\int_\tau^\infty\|\varrho^{-1}G(s)\|_{H^m}^2ds\Big)^{1/2},\qquad(2.8)
```

*where the integrals in (2.8) are the limits in H<sup>m</sup> of the integrals over (τ,τ′) for τ′ → ∞; they converge absolutely if also G ∈ L<sup>1</sup>((τ,∞); 𝔼′<sup>m</sup>). For the free group and m = 0 every bounded weight in L<sup>2</sup> is allowed: if ϱ<sub>1</sub> > 0 and ϱ<sub>1</sub> ∈ L<sup>2</sup>∩L<sup>∞</sup>(ℝ<sup>2</sup>), then for f ∈ L<sup>2</sup> and for G with $`\varrho_1^{-1}G\in L^2((\tau,\infty);L^2)`$ (with the same meaning of the integral)*

```math
\int_0^\infty\|\varrho_1U_0(\tau)f\|_{L^2}^2d\tau\le C\|\varrho_1\|_{L^2}^2\|f\|_{L^2}^2,\qquad\Big\|\int_\tau^\infty U_0(\tau-s)G(s)\,ds\Big\|_{L^2}\le C\|\varrho_1\|_{L^2}\Big(\int_\tau^\infty\|\varrho_1^{-1}G(s)\|_{L^2}^2ds\Big)^{1/2}.
```

*Proof.* *Reduction to m = 0.* Since ϱ has bounded logarithmic derivatives, $`\|\varrho u\|_{H^{s+2}}\le C(\|\varrho A_0u\|_{H^s}+\|\varrho u\|_{H^s})`$, hence $`\|\varrho u\|_{H^{2j}}\le C\sum_{i\le j}\|\varrho A^iu\|_{L^2}`$, and the same without weight and with A<sub>0</sub> in place of A. A<sup>i</sup> commutes with U(τ)P<sub>c</sub>, and $`\|A^if\|_{L^2}\le C\|f\|_{H^{2i}}`$, $`\|\varrho^{-1}A^iG\|_{L^2}\le C\|\varrho^{-1}G\|_{H^{2i}}`$. So m = 0 suffices.

*The free group.* For every y we have $`e^{i\tau\Delta}f(y)=\frac12(2\pi)^{-2}\int_0^\infty e^{-i\tau s}G_y(s)ds`$, $`G_y(k^2)=\int_{S^1}e^{ik\omega\cdot y}\hat f(k\omega)d\omega`$. By Plancherel's theorem in τ and the Cauchy–Schwarz inequality on S<sup>1</sup>, $`\int_{ℝ}|e^{i\tau\Delta}f(y)|^2d\tau\le C\int_0^\infty\int_{S^1}|\hat f(k\omega)|^2d\omega\,k\,dk=C'\|f\|_{L^2}^2`$ for every y. Multiply by ϱ(y)<sup>2</sup>, or by ϱ<sub>1</sub>(y)<sup>2</sup>, and integrate.

*The perturbed group.* Let f ∈ L<sup>2</sup>, P<sub>0</sub>f = 0, ϵ ∈ (0,1]. By Lemma 1.6 and Plancherel's theorem

```math
\int_0^\infty e^{-2\epsilon\tau}\|\varrho\overrightarrow{U(\tau)f}\|_{L^2}^2d\tau=\frac1{2\pi}\int_{ℝ}\|\varrho(ℋ-\nu-i\epsilon)^{-1}\vec f\|_{L^2}^2d\nu .\qquad(2.9)
```

(i) |ν| ≤ ¾. ℋ is a relatively compact perturbation of ℋ<sub>0</sub>, and σ(ℋ<sub>0</sub>) = (−∞,−1]∪[1,∞); so in the complement of this set the spectrum of ℋ in L<sup>2</sup>(ℝ<sup>2</sup>; ℂ<sup>2</sup>) consists of isolated eigenvalues, and by Lemma 1.4 there is none except 0. The generalised kernel of ℋ is the complex span of $`\{\vec n:n\in N_0\}`$ (if ℋ<sup>j</sup> F = 0 then also ℋ<sup>j</sup> σ<sub>1</sub>F̅ = 0, and F+σ<sub>1</sub>F̅, i(F−σ<sub>1</sub>F̅) are of the form $`\vec n`$). Let $`𝖪:=\{F:\int F\cdot\sigma_3\overline{\vec n}\,dy=0\ \forall n\in N_0\}`$. Since ℋ<sup>\*</sup> = σ<sub>3</sub>ℋσ<sub>3</sub>, 𝖪 is the orthogonal complement of the generalised kernel of ℋ<sup>\*</sup>, and this is the kernel of the Riesz projection of ℋ belonging to the eigenvalue 0. So 𝖪 is closed and invariant, and ℋ restricted to 𝖪 has no spectrum in {|Re z| < 1}; the resolvent on 𝖪 is analytic there, and therefore bounded for |Re z| ≤ ¾, 0 ≤ Im z ≤ 1. Finally $`\vec f\in𝖪`$, because $`\int\vec f\cdot\sigma_3\overline{\vec n}\,dy=2i\,\omega(f,n)=0`$. So the part |ν| ≤ ¾ of (2.9) is ≤ C‖f‖<sub>L<sup>2</sup></sub><sup>2</sup>.

(ii) ν ≥ ¾. For z = ν+iϵ let k ∈ ℂ, k<sup>2</sup> = z−1, Im k > 0, Re k ≥ 0 (the choice with 0 ≤ arg k ≤ π/2), 𝐑<sub>0</sub>(z) = (ℋ<sub>0</sub>−z)<sup>−1</sup>. *Claim:* 1+𝐑<sub>0</sub>(z)V is invertible in 𝔼 and M(z) = (1+𝐑<sub>0</sub>(z)V)<sup>−1</sup> is bounded in 𝔼, uniformly for Re z ≥ ¾, 0 < Im z ≤ 1. The first component of 𝐑<sub>0</sub>(z) has the kernel $`\frac i4H_0^{(1)}(k|x-y|)`$, and (2.2) and the statements after it hold for complex arguments in {0 ≤ arg z ≤ π/2}. So, as in Lemma 2.1, 𝐑<sub>0</sub>(z) has a continuous extension to the closed strip without the point z = 1, its norm tends to 0 as |z| → ∞, and (2.3) (with the branch of the logarithm which is real on (0,∞)) holds for small |k|. If z is in the closed strip, z ∉ [1,∞), and Ψ = −𝐑<sub>0</sub>(z)VΨ, Ψ ∈ 𝔼, then Ψ ∈ L<sup>2</sup>, (ℋ−z)Ψ = 0, so Ψ = 0 by Lemma 1.4; for z ∈ (1,∞) use Proposition 2.2(a). As 𝐑<sub>0</sub>(z)V is compact, 1+𝐑<sub>0</sub>(z)V is invertible. Near z = 1 the formula (2.6) and the argument after it give a uniform bound, since |λ<sub>k</sub>| → ∞ as k → 0. The claim follows by continuity and compactness.

If $`u=(ℋ-z)^{-1}\vec f`$, then $`u+𝐑_0(z)Vu=𝐑_0(z)\vec f`$, so $`u=M(z)𝐑_0(z)\vec f`$ and $`\|\varrho u\|_{L^2}\le C\|\varrho𝐑_0(z)\vec f\|_{L^2}`$. By (2.9) for ℋ<sub>0</sub> and by the free estimate the part ν ≥ ¾ of (2.9) is ≤ C‖f‖<sub>L<sup>2</sup></sub><sup>2</sup>.

(iii) ν ≤ −¾. Since ℋ is real, σ<sub>1</sub>ℋσ<sub>1</sub> = −ℋ and $`\sigma_1\overline{\vec f}=\vec f`$, we have $`(ℋ-z)^{-1}\vec f=-\sigma_1\overline{(ℋ+\bar z)^{-1}\vec f}`$, and −z̄ = −ν+iϵ. So this part is equal to a part of case (ii). Let ϵ → 0 in (2.9).

*Proof of (2.8) for m = 0.* Let first G(s) = 0 for large s. For h ∈ L<sup>2</sup>, by (1.4) and (2.7), $`|\omega(\int_\tau^\infty U(\tau-s)P_cG(s)ds,h)|=|\int_\tau^\infty\omega(G(s),U(s-\tau)P_ch)ds|\le C\|\varrho^{-1}G\|_{L^2((\tau,\infty);L^2)}\|h\|_{L^2}`$. The same for U<sub>0</sub>, also with ϱ<sub>1</sub> in place of ϱ. For general G apply this to G1<sub>(τ′,τ″)</sub>: the integrals over (τ′,τ″) tend to 0 for τ′, τ″ → ∞, so the limit exists, and it satisfies the same bound. □

**Lemma 2.4.** *The strong limits in L<sup>2</sup>(ℝ<sup>2</sup>; ℂ)*

```math
𝒲=\lim_{\tau\to\infty}U(-\tau)P_cU_0(\tau),\qquad \Omega=\lim_{\tau\to\infty}U_0(-\tau)U(\tau)P_c
```

*exist. They are bounded real-linear operators in H<sup>m</sup> for every even m ≥ 0, and*

```math
\Omega𝒲=1,\qquad 𝒲\Omega=P_c,\qquad U(\tau)𝒲=𝒲U_0(\tau),\qquad \lim_{\tau\to\infty}\|U(\tau)𝒲g-U_0(\tau)g\|_{L^2}=0,\qquad \omega(\Omega f,g)=\omega(f,𝒲g) .\qquad(2.10)
```

*Moreover, for g ∈ L<sup>2</sup>, v(τ) = U(τ)𝒲g: $`v(\tau)=U_0(\tau)g-i\int_\tau^\infty U_0(\tau-s)𝖵v(s)ds`$ (the integral converges in L<sup>2</sup>).*

*Proof.* $`\frac d{d\tau}U(-\tau)P_cU_0(\tau)g=-U(-\tau)P_c\big(i𝖵U_0(\tau)g\big)`$ for g ∈ H<sup>m+2</sup>; the integrated formula holds for all g ∈ H<sup>m</sup>, because both sides are continuous in g. By (2.8) and (2.7) the integral of the right side over (τ<sub>1</sub>,τ<sub>2</sub>) has H<sup>m</sup>-norm $`\le C\big(\int_{\tau_1}^{\tau_2}\|\varrho^{-1}𝖵U_0(s)g\|_{H^m}^2ds\big)^{1/2}\le C\big(\int_{\tau_1}^{\tau_2}\|\varrho U_0(s)g\|_{H^m}^2ds\big)^{1/2}\to0`$ for τ<sub>1</sub>, τ<sub>2</sub> → ∞. So the first limit exists in H<sup>m</sup>. The second one is treated in the same way with $`\frac d{d\tau}U_0(-\tau)U(\tau)P_cf=iU_0(-\tau)𝖵U(\tau)P_cf`$. As ‖U(τ)P<sub>c</sub>‖ is bounded, $`\|U(\tau)𝒲g-P_cU_0(\tau)g\|_{L^2}\to0`$, and P<sub>0</sub>U<sub>0</sub>(τ)g → 0, because U<sub>0</sub>(τ)g ⇀ 0 weakly and P<sub>0</sub> has finite rank. This gives the limit in (2.10). Then $`\Omega𝒲g=\lim U_0(-\tau)U(\tau)𝒲g=g`$. Similarly $`\|U_0(\tau)\Omega f-U(\tau)P_cf\|\to0`$, and $`𝒲\Omega f=\lim U(-\tau)P_cU_0(\tau)\Omega f=P_cf`$. The relation U(σ)𝒲 = 𝒲U<sub>0</sub>(σ) follows from the definition. By (1.4) $`\omega(U_0(-\tau)U(\tau)P_cf,g)=\omega(f,U(-\tau)P_cU_0(\tau)g)`$; let τ → ∞. Finally $`\frac d{ds}U_0(-s)v(s)=iU_0(-s)𝖵v(s)`$ and U<sub>0</sub>(−s)v(s) → g. □

### 2.4 Stationary representation

For $`\vec k=k\omega`$, k > 0, ω ∈ S<sup>1</sup>, let $`\Psi_\pm(\cdot;\vec k):=M_\pm(k)(e^{i\vec k\cdot y}𝖾_1)\in𝔼`$. Then (ℋ−1−k<sup>2</sup>)Ψ<sub>±</sub> = 0, and since V is real and $`\overline{R_0^-(k)}=R_0^+(k)`$,

```math
\overline{\Psi_-(y;\vec k)}=\Psi_+(y;-\vec k).\qquad(2.11)
```

We use $`\hat f(\xi)=\int e^{-i\xi\cdot y}f(y)dy`$. For g ∈ H<sup>2</sup> put, for almost every k > 0,

```math
\Phi_g(y;k):=(2\pi)^{-2}\int_{S^1}e^{ik\omega\cdot y}\hat g(k\omega)d\omega,\qquad \Upsilon_g(k):=M_-(k)\big(\Phi_g(k)𝖾_1\big)=(2\pi)^{-2}\int_{S^1}\Psi_-(\cdot;k\omega)\hat g(k\omega)d\omega .\qquad(2.12)
```

In the following, *c.s.* means σ<sub>1</sub> times the complex conjugate of the preceding term.

**Lemma 2.5.** *For g ∈ H<sup>2</sup> and τ ≥ 0, as absolutely convergent integrals in 𝔼:*

```math
\overrightarrow{U(\tau)𝒲g}=\int_0^\infty e^{-i\tau(1+k^2)}\Upsilon_g(k)\,k\,dk+c.s.,\qquad(2.13)
```

```math
\overrightarrow{U(\tau)𝒲g-U_0(\tau)g}=-\int_0^\infty e^{-i\tau(1+k^2)}𝐑_0^-(k)V\Upsilon_g(k)\,k\,dk+c.s.\qquad(2.14)
```

*For f with ⟨y⟩<sup>2</sup>f ∈ L<sup>2</sup> and almost every* $`\vec k`$

```math
\widehat{\Omega f}(\vec k)=\int\vec f\cdot\sigma_3\Psi_+(y;-\vec k)\,dy=\hat f(\vec k)-\big[(VM_+(k)𝐑_0^+(k)\vec f\,)_1\big]^\wedge(\vec k),\qquad k=|\vec k| .\qquad(2.15)
```

*Proof.* *Step 1: ĝ ∈ C<sub>c</sub><sup>∞</sup>(ℝ<sup>2</sup>∖0).* Let 𝐯(τ) be the integral in (2.13) and $`\vec v:=𝐯+\sigma_1\overline{𝐯}`$. Since ℋ is real and σ<sub>1</sub>ℋσ<sub>1</sub> = −ℋ, $`i\partial_\tau\vec v=ℋ\vec v`$, and $`\vec v`$ has the form (v,v̄). By $`\Upsilon_g=\Phi_g𝖾_1-𝐑_0^-V\Upsilon_g`$ and $`\int e^{-i\tau(1+k^2)}\Phi_gk\,dk=U_0(\tau)g`$, $`\vec v-\overrightarrow{U_0(\tau)g}`$ is the right side of (2.14). F(k) := VΥ<sub>g</sub>(k) is a C<sub>c</sub><sup>∞</sup>-function of k ∈ (0,∞) with values in 𝔼′ ⊂ L<sup>2</sup>, so $`h(s):=\int e^{-is(1+k^2)}F(k)k\,dk`$ and its analogue with ℛ(k)F<sub>2</sub>(k) decay in L<sup>2</sup> faster than any power of s. Moreover

```math
-\int_0^\infty e^{-i\tau(1+k^2)}R_0^-(k)F_1(k)k\,dk=i\int_\tau^\infty U_0(\tau-s)h_1(s)ds .
```

(Insert the factor e<sup>−ϵ(s−τ)</sup> and use $`\int_0^\infty e^{i\sigma(-\Delta-k^2+i\epsilon)}d\sigma=i(-\Delta-k^2+i\epsilon)^{-1}`$; for ϵ → 0 the resolvents converge to R<sub>0</sub><sup>−</sup>(k) in ℒ(𝔼′,𝔼), uniformly for k in compact sets.) So $`\|v(\tau)-U_0(\tau)g\|_{L^2}\to0`$ for τ → ∞. By elliptic regularity ((ℋ−1−k<sup>2</sup>)Υ<sub>g</sub>(k) = 0, and similar equations for the derivatives in k) F is a C<sub>c</sub><sup>∞</sup>-function of k with values in every H<sup>m</sup>. So v is a C<sup>1</sup>-function of τ with values in H<sup>2</sup> that solves ∂<sub>τ</sub> v = Av, and v(τ) = U(τ)v(0). P<sub>0</sub>v(τ) is a polynomial in τ which tends to 0 (Lemma 2.4 and its proof), so P<sub>0</sub>v = 0, and $`\|U(\tau)(v(0)-𝒲g)\|_{L^2}\to0`$ by (2.10); by Lemma 1.6 for −τ v(0) = 𝒲g. This proves (2.13) and (2.14).

*Step 2: general g ∈ H<sup>2</sup>.* We have $`\|\Phi_g(k)\|_{𝔼}^2\le C\int_{S^1}|\hat g(k\omega)|^2d\omega`$, $`\|\Upsilon_g(k)\|_{𝔼}\le C\|\Phi_g(k)\|_{𝔼}`$, and $`\|𝐑_0^-(k)V\|_{𝔼\to𝔼}\le C(1+|\log k|)`$. So the integrals in (2.13), (2.14) converge absolutely in 𝔼, and their norms are ≤ C‖g‖<sub>H<sup>2</sup></sub> (Cauchy–Schwarz, $`\int(1+|\log k|)^2\langle k\rangle^{-4}k\,dk<\infty`$). Functions with ĝ ∈ C<sub>c</sub><sup>∞</sup>(ℝ<sup>2</sup>∖0) are dense in H<sup>2</sup>, and both sides are continuous in g.

*Step 3: (2.15).* Let ĝ ∈ C<sub>c</sub><sup>∞</sup>(ℝ<sup>2</sup>∖0). By (2.13) with τ = 0, $`𝒲g=(2\pi)^{-2}\int\big[(\Psi_-)_1\hat g+\overline{(\Psi_-)_2\hat g}\big]d\vec k`$. Insert this in $`\omega(f,𝒲g)=\mathrm{Im}\int f\overline{𝒲g}`$ and use $`\mathrm{Im}(\hat g\int f(\Psi_-)_2)=-\mathrm{Im}(\overline{\hat g}\int\bar f\,\overline{(\Psi_-)_2})`$:

```math
\omega(\Omega f,g)=\omega(f,𝒲g)=(2\pi)^{-2}\mathrm{Im}\int\overline{\hat g(\vec k)}\Big(\int\vec f\cdot\sigma_3\overline{\Psi_-(y;\vec k)}dy\Big)d\vec k .
```

The integrals converge absolutely, since $`𝐑_0^\pm(k)V\Psi_\pm=O(\langle y\rangle^{-1/2})`$, locally uniformly in k ∈ (0,∞). The left side is $`(2\pi)^{-2}\mathrm{Im}\int\widehat{\Omega f}\,\overline{\hat g}\,d\vec k`$. As g and ig are allowed, the first equality in (2.15) follows with (2.11). For the second one insert $`\Psi_+(y;-\vec k)=e^{-i\vec k\cdot y}𝖾_1-𝐑_0^+(k)V\Psi_+(y;-\vec k)`$; 𝐑<sub>0</sub><sup>+</sup>(k) is symmetric with respect to the bilinear form ∫F·σ<sub>3</sub>G, and so is $`VM_+(k)=V(1+𝐑_0^+V)^{-1}=(1+V𝐑_0^+)^{-1}V`$, because σ<sub>3</sub>V is symmetric. So $`\int\vec f\cdot\sigma_3𝐑_0^+VM_+(e^{-i\vec k\cdot y}𝖾_1)dy=\int(VM_+𝐑_0^+\vec f)\cdot\sigma_3𝖾_1e^{-i\vec k\cdot y}dy`$. □

---

## 3. Flat profiles

From now on N is a fixed even integer, N ≥ 8, $`\kappa=\frac{N+1}2`$ and T = ⟨τ⟩ = (1+τ<sup>2</sup>)<sup>1/2</sup>. Recall $`X_N=\{f\in H^N(ℝ^2;ℂ):\langle y\rangle^Nf\in L^2\}`$, with the norm $`\|f\|_{H^N}+\|\langle y\rangle^Nf\|_{L^2}`$. We use the interpolation inequality

```math
\sum_{b\le N}\|\langle y\rangle^{N-b}\nabla^bf\|_{L^2}\le C\|f\|_{X_N}\qquad(3.1)
```

(integrate by parts in $`\int\langle y\rangle^{2N-2b}|\nabla^bf|^2`$ and use induction). By (3.1) the Fourier transform is an isomorphism of X<sub>N</sub>. H<sup>N</sup>(ℝ<sup>2</sup>) ⊂ C<sup>N−2</sup>, and we put

```math
𝔽_N:=\{g\in X_N:\ \partial^\alpha\hat g(0)=0,\ |\alpha|\le N-2\}=\Big\{g\in X_N:\ \int y^\alpha g\,dy=0,\ |\alpha|\le N-2\Big\}.\qquad(3.2)
```

This is a closed subspace, of real codimension $`2\cdot\frac{N(N-1)}2=N(N-1)`$.

### 3.1 The norm 𝒦

For a Hilbert space 𝖧 and Φ: (0,∞) → 𝖧 let

```math
\|\Phi\|_{𝒦(𝖧)}:=\sum_{l=0}^N\big\|(k^{l-N}+k^{N-l})\,\partial_k^l\Phi\big\|_{L^2((0,\infty),k\,dk;𝖧)} .\qquad(3.3)
```

*Multipliers.* If 𝔪(k): 𝖧 → 𝖧′ satisfies $`\|\partial_k^j𝔪(k)\|\le B\max(1,k^{-j})`$ for j ≤ N, then $`\|𝔪\Phi\|_{𝒦(𝖧')}\le CB\|\Phi\|_{𝒦(𝖧)}`$: for k ≤ 1 use $`k^{l-N}k^{-j}=k^{(l-j)-N}`$, for k ≥ 1 use k<sup>N−l</sup> ≤ k<sup>N−(l−j)</sup>.

**Lemma 3.1.** *(a) Let G ∈ H<sup>N</sup>(ℝ<sup>2</sup>), ∂<sup>α</sup> G(0) = 0 for |α| ≤ N−2, and let $`\overline G(\xi):=\frac1{2\pi}\int_{S^1}G(|\xi|\omega)d\omega`$. Then*

```math
\sum_{b\le N-1}\big\||\xi|^{-(N-1-b)}\nabla^bG\big\|_{L^2(|\xi|\le1)}+\sum_{b\le N}\big\||\xi|^{-(N-b)}\nabla^b\overline G\big\|_{L^2(ℝ^2)}\le C\|G\|_{H^N}.
```

*(b) If g ∈ 𝔽<sub>N</sub>, then $`\|\Phi_g(y;\cdot)\|_{𝒦(ℂ)}\le C\langle y\rangle^N\|g\|_{X_N}`$ for all y ∈ ℝ<sup>2</sup>, and $`\|\Phi_g\|_{𝒦(𝔼)}+\|\Upsilon_g\|_{𝒦(𝔼)}\le C\|g\|_{X_N}`$ (see (2.12)).*

*Proof.* (a) By Taylor's formula and H<sup>2</sup>(ℝ<sup>2</sup>) ⊂ C<sup>0,1/2</sup>, $`|\nabla^bG(\xi)|\le C|\xi|^{N-2-b+\frac12}\|G\|_{H^N}`$ for b ≤ N−2, |ξ| ≤ 1. So $`|\xi|^{-(N-1-b)}|\nabla^bG|\le C|\xi|^{-1/2}\|G\|_{H^N}`$, which is in L<sup>2</sup>(|ξ| ≤ 1). For b = N−1 there is nothing to prove.

G̅ is a mean of rotated copies of G; so G̅ ∈ H<sup>N</sup>, $`\|\overline G\|_{H^N}\le C\|G\|_{H^N}`$, and G̅ is radial and flat at 0 to the order N−2. Let |α| = N−1. As N−1 is odd, ∂<sup>α</sup> G̅ is an odd function, its mean over the circle |ξ| = k vanishes, and by Wirtinger's inequality $`\int_{S^1}|\partial^\alpha\overline G(k\omega)|^2d\omega\le k^2\int_{S^1}|\nabla\partial^\alpha\overline G(k\omega)|^2d\omega`$. Hence $`\||\xi|^{-1}\nabla^{N-1}\overline G\|_{L^2}\le C\|\nabla^N\overline G\|_{L^2}`$. If b ≤ N−2, |α| = b, then u(k) = ∂<sup>α</sup> G̅(kω) vanishes at k = 0, and Hardy's inequality $`\int_0^\infty|u|^2k^{1-2s}dk\le(s-1)^{-2}\int_0^\infty|u'|^2k^{3-2s}dk`$ with s = N−b ≥ 2 gives $`\||\xi|^{-(N-b)}\nabla^b\overline G\|_{L^2}\le C\||\xi|^{-(N-b-1)}\nabla^{b+1}\overline G\|_{L^2}`$. Use descending induction in b.

(b) Let G = ĝ. ∂<sub>k</sub><sup>l</sup> Φ<sub>g</sub>(y; k) is a linear combination of the integrals $`I_{b,c}=\int_{S^1}(\omega\cdot y)^be^{ik\omega\cdot y}(\partial_k^cG)(k\omega)d\omega`$, b+c = l, and $`|\partial_k^cG(k\omega)|\le|\nabla^cG(k\omega)|`$. For k ≥ 1: $`k^{N-l}|I_{b,c}|\le C\langle y\rangle^N\int k^{N-c}|\nabla^cG(k\omega)|d\omega`$, and $`\||\xi|^{N-c}\nabla^cG\|_{L^2}\le C\|g\|_{X_N}`$ by (3.1) for G. For k ≤ 1 and b ≥ 1: $`k^{l-N}|I_{b,c}|\le\langle y\rangle^N\int k^{-(N-1-c)}|\nabla^cG(k\omega)|d\omega`$; use (a). For k ≤ 1, b = 0, c = l, write e<sup>ikω·y</sup> = 1+O(k|y|). The second part is treated as before (for l = N it is trivial); the first part gives 2πk<sup>l−N</sup> ∂<sub>k</sub><sup>l</sup> G̅, and $`|\partial_k^l\overline G|\le|\nabla^l\overline G|`$; use (a). This proves the first inequality. Multiply its square by ϱ(y)<sup>2</sup> and integrate. For Υ<sub>g</sub> = M<sub>−</sub>(Φ<sub>g</sub> 𝖾<sub>1</sub>) use Proposition 2.2(c) and the remark on multipliers. □

### 3.2 Local decay

For g ∈ 𝔽<sub>N</sub> let v(s) := U(s)𝒲g and $`h(s):=\int_0^\infty e^{-isk^2}\Upsilon_g(k)\,k\,dk\in𝔼`$, s ≥ 0. By (2.13)

```math
v(s)=e^{-is}h_1(s)+e^{is}\overline{h_2(s)},\qquad h=(h_1,h_2)^T .\qquad(3.4)
```

**Lemma 3.2.** *Let g ∈ 𝔽<sub>N</sub>, ‖g‖<sub>X<sub>N</sub></sub> ≤ 1. Then*

```math
\sum_{j\le N/2}\|s^{\frac N2+j}\partial_s^jh\|_{L^2((0,\infty);𝔼)}+\|\partial_s^{N/2}h\|_{L^2((0,\infty);𝔼)}\le C,\qquad(3.5)
```

```math
\|\partial_s^jh(s)\|_{𝔼^{2i}}\le C\langle s\rangle^{-\kappa}\qquad(s\ge0,\ i+j\le\tfrac N2-1),\qquad(3.6)
```

```math
\|\varrho v(s)\|_{H^{N-2}}\le C\langle s\rangle^{-\kappa},\qquad \Big(\int_\tau^\infty\|\varrho v(s)\|_{H^N}^2ds\Big)^{1/2}\le CT^{-N/2}\qquad(s,\tau\ge0).\qquad(3.7)
```

*Proof.* Put f(ρ) = ½Υ<sub>g</sub>(√ρ) for ρ > 0 and f = 0 for ρ < 0. Then $`h(s)=\int e^{-is\rho}f(\rho)d\rho`$. From ∂<sub>ρ</sub> = (2k)<sup>−1</sup>∂<sub>k</sub>, $`\partial_\rho^af=\sum_{l\le a}c_{a,l}k^{l-2a}\partial_k^l\Upsilon_g`$, and $`k^{2p+l-2a}\le k^{l-N}+k^{N-l}`$ if l ≤ a and a−N/2 ≤ p ≤ N/2. So by Lemma 3.1(b)

```math
\|\rho^p\partial_\rho^af\|_{L^2((0,\infty),d\rho;𝔼)}\le C\qquad\text{if }0\le a\le N,\ a-\tfrac N2\le p\le\tfrac N2 .\qquad(3.8)
```

*Extension by zero.* Let u(ρ) = ρ<sup>m</sup> f(ρ), m ≥ 0, and let M be an order with M ≤ N, M ≤ N/2+m, and m ≤ N/2. By Leibniz' rule and (3.8) ∂<sub>ρ</sub><sup>M</sup> u ∈ L<sup>2</sup>(0,∞) and $`\rho^{i-M}\partial_\rho^iu\in L^2(0,1)`$ for i < M: the terms are ρ<sup>m−q</sup> ∂<sub>ρ</sub><sup>M−q</sup> f, with a = M−q, p = m−q ≥ a−N/2, and $`\rho^{i-M+m-q}\partial_\rho^{i-q}f`$, with a = i−q, p = a+m−M ≥ a−N/2. Multiplying u by χ(ρ/ϵ), where χ ∈ C<sup>∞</sup>(ℝ), χ = 0 on (−∞,1], χ = 1 on [2,∞), and letting ϵ → 0 we see that ∂<sub>ρ</sub><sup>M</sup> u ∈ L<sup>2</sup>(ℝ) in the sense of distributions, without contributions at ρ = 0. So by Plancherel's theorem in s

```math
\Big\|s^M\int e^{-is\rho}\rho^mf(\rho)d\rho\Big\|_{L^2(ℝ;𝔼)}\le C\qquad\text{if }m\le\tfrac N2,\ M\le\min(N,\tfrac N2+m).\qquad(3.9)
```

(3.9) with m = j, M = N/2+j, and with m = N/2, M = 0, is (3.5).

Since $`(ℋ_0-1-k^2)\Phi_g(k)𝖾_1=0`$, we have (ℋ−1−k<sup>2</sup>)Υ<sub>g</sub>(k) = 0. So $`ℋ^i\partial_s^jh(s)=\int e^{-is\rho}(1+\rho)^i(-i\rho)^jf(\rho)d\rho`$, and, as in the proof of Lemma 2.3, $`\|u\|_{𝔼^{2i}}\le C\sum_{i'\le i}\|ℋ^{i'}u\|_{𝔼}`$. Let i+j ≤ N/2−1 and u = ℋ<sup>i</sup> ∂<sub>s</sub><sup>j</sup> h. By (3.9) with m ≤ N/2−1, M = N/2, and with m+1, M = N/2+1, we get $`\|s^{N/2}u\|_{L^2(𝔼)}+\|s^{N/2+1}\partial_su\|_{L^2(𝔼)}\le C`$. For s ≥ 1, $`\|u(s)\|_{𝔼}^2\le\frac Cs\int_s^{2s}\|u\|_{𝔼}^2+Cs\int_s^{2s}\|\partial_su\|_{𝔼}^2\le Cs^{-N-1}`$. For s ≤ 1, $`\|u(s)\|_{𝔼}\le C\int(1+\rho)^{\frac N2-1}\|f\|_{𝔼}d\rho\le C`$ by (3.8) with a = 0, p = 0, N/2. This proves (3.6), and with j = 0, i = N/2−1 and (3.4) the first part of (3.7). By (3.9) with M = N/2, m ≤ N/2, $`\|s^{N/2}h\|_{L^2((0,\infty);𝔼^N)}\le C`$; this gives the second part for τ ≥ 1. For τ ≤ 1 use (2.7) and Lemma 2.4. □

### 3.3 The incoming wave

**Proposition 3.3.** *Let g ∈ 𝔽<sub>N</sub>, ‖g‖<sub>X<sub>N</sub></sub> ≤ 1, and ϖ(τ) := U(τ)𝒲g−U<sub>0</sub>(τ)g. Then for τ ≥ 0*

```math
\|\varpi(\tau)\|_{H^N}\le CT^{-N/2},\qquad \||y|^N\varpi(\tau)\|_{L^2}\le C,\qquad(3.10)
```

```math
\||y|^{N-b}\nabla^b\varpi(\tau)\|_{L^2(|y|\ge\sqrt\tau)}\le C\tau^{-b}\qquad(\tau\ge1,\ 0\le b\le N).\qquad(3.11)
```

*In particular 𝒲 maps 𝔽<sub>N</sub> into X<sub>N</sub>, and $`\|𝒲g\|_{X_N}\le C\|g\|_{X_N}`$ for g ∈ 𝔽<sub>N</sub>.*

*Proof.* By Lemma 2.4, with v = U𝒲g,

```math
\varpi(\tau)=-i\int_\tau^\infty U_0(\tau-s)𝖵v(s)\,ds .\qquad(3.12)
```

So the first bound in (3.10) follows from (2.8), $`\|\varrho^{-1}𝖵v\|_{H^N}\le C\|\varrho v\|_{H^N}`$ and (3.7). By (3.4) $`𝖵v(s)=e^{-is}G_1(s)+e^{is}G_2(s)`$, $`G_1=2Q^2h_1+Q^2h_2`$, $`G_2=2Q^2\overline{h_2}+Q^2\overline{h_1}`$, and by Lemma 3.2, for ℓ = 1, 2,

```math
\sum_{j\le N/2}\|s^{\frac N2+j}\partial_s^jG_\ell\|_{L^2((0,\infty);𝔼')}+\|\partial_s^{N/2}G_\ell\|_{L^2((0,\infty);𝔼')}\le C,\quad \|\partial_s^jG_\ell(s)\|_{𝔼'^{2i}}\le C\langle s\rangle^{-\kappa}\ \ (i+j\le\tfrac N2-1).\qquad(3.13)
```

With s = τ+t and $`U_0(-t)=e^{it}e^{-it\Delta}`$, (3.12) becomes $`\varpi(\tau)=-ie^{-i\tau}W_1(\tau)-ie^{i\tau}W_2(\tau)`$,

```math
W_1(\tau)=\int_0^\infty e^{-it\Delta}G_1(\tau+t)\,dt,\qquad W_2(\tau)=\int_0^\infty e^{it(2-\Delta)}G_2(\tau+t)\,dt .
```

*Step 1: the weight |y|<sup>N</sup> on W<sub>1</sub>.* For H ∈ L<sup>2</sup>(0,∞) let J[H] ∈ L<sup>2</sup>(ℝ<sup>2</sup>) be defined by $`\widehat{J[H]}(\xi)=\tilde H(|\xi|^2)`$, $`\tilde H(\sigma)=\int_0^\infty e^{it\sigma}H(t)dt`$ (formally $`J[H]=\int_0^\infty e^{-it\Delta}\delta_0H(t)dt`$). By Plancherel's theorem in t, $`\|J[H]\|_{L^2}^2=(2\pi)^{-2}\pi\int_0^\infty|\tilde H(\sigma)|^2d\sigma\le\|H\|_{L^2}^2`$. *Claim:*

```math
\||y|^NJ[H]\|_{L^2}\le C\sum_{j\le N/2}\|t^{\frac N2+j}\partial_t^jH\|_{L^2(0,\infty)} .\qquad(3.14)
```

Let the right side be finite, let χ be the function from the proof of Lemma 3.2, and put $`H_\epsilon(t):=\chi(t/\epsilon)(1-\chi(\epsilon t))H(t)`$. The j-th derivatives of the cut-offs are ≤ C<sub>j</sub> t<sup>−j</sup>, uniformly in ϵ; so the right side of (3.14) for H<sub>ϵ</sub> is at most C times the right side for H. As H<sub>ϵ</sub> → H in L<sup>2</sup>, we have J[H<sub>ϵ</sub>] → J[H] in L<sup>2</sup>, and by Fatou's lemma it is enough to prove (3.14) for H<sub>ϵ</sub>. So we may assume that H has compact support in (0,∞); then there are no boundary terms in the following integration by parts. Since

```math
-\Delta_\xi\big(\tilde H(|\xi|^2)\big)=-4(\sigma\tilde H''+\tilde H')(|\xi|^2),\qquad \sigma\tilde H''+\tilde H'=\int_0^\infty\big(-t^2\sigma+it\big)e^{it\sigma}H\,dt=-i\int_0^\infty e^{it\sigma}\,t\,\partial_t(tH)\,dt,
```

we have $`|y|^2J[H]=J[4it\partial_t(tH)]`$, so $`|y|^NJ[H]=(4i)^{N/2}J[(t\partial_tt)^{N/2}H]`$, and $`(t\partial_tt)^{N/2}H=\sum_{j\le N/2}c_jt^{\frac N2+j}\partial_t^jH`$. This proves the claim.

Now $`W_1(\tau)=\int J[H_{y'}](\cdot-y')dy'`$ with H<sub>y′</sub>(t) = G<sub>1</sub>(τ+t,y′), and $`|y|^N\le C(|y-y'|^N+|y'|^N)`$. By Minkowski's inequality, (3.14) and the Cauchy–Schwarz inequality in y′ (⟨y′⟩<sup>N</sup> ϱ(y′) ∈ L<sup>2</sup>)

```math
\||y|^NW_1(\tau)\|_{L^2}\le C\sum_{j\le N/2}\|t^{\frac N2+j}\partial_s^jG_1(\tau+t)\|_{L^2_t𝔼'}+C\|G_1(\tau+t)\|_{L^2_t𝔼'}\le C,
```

because 0 ≤ t ≤ τ+t = s.

*Step 2: the weight |y|<sup>N</sup> on W<sub>2</sub>.* Let 𝖡 = (2−Δ)<sup>−1</sup>. From $`e^{it(2-\Delta)}=-i𝖡\,\partial_te^{it(2-\Delta)}`$ we get by N/2 integrations by parts

```math
W_2(\tau)=\sum_{j< N/2}(i𝖡)^{j+1}\partial_s^jG_2(\tau)+(i𝖡)^{N/2}\int_0^\infty e^{it(2-\Delta)}\partial_s^{N/2}G_2(\tau+t)\,dt .\qquad(3.15)
```

𝖡 is bounded in 𝔼′, since its kernel is $`O(e^{-|y-y'|}(1+|\log|y-y'||))`$. So the sum is bounded in 𝔼′ by (3.13). For the last term put $`G(t):=\partial_s^{N/2}G_2(\tau+t)`$ and let |α| = N. y<sup>α</sup> 𝖡<sup>N/2</sup> is a finite sum of operators 𝖡″y<sup>α′</sup>, α′ ≤ α, with Fourier multipliers 𝖡″ that are O(⟨ξ⟩<sup>−N</sup>), and $`e^{it\Delta}ye^{-it\Delta}=y+2it\nabla`$. So $`y^\alpha𝖡^{N/2}e^{it(2-\Delta)}G(t)`$ is a finite sum of terms $`𝖡'e^{it(2-\Delta)}t^cy^\beta G(t)`$ with c, |β| ≤ N and Fourier multipliers 𝖡′ that are bounded in L<sup>2</sup> and do not depend on t. Since $`e^{it(2-\Delta)}=e^{it}U_0(-t)`$, by the last statement of Lemma 2.3 with the weight ϱ<sub>1</sub> = ⟨y⟩<sup>N</sup> ϱ the contribution of the integral to ‖|y|<sup>N</sup> W<sub>2</sub>‖<sub>L<sup>2</sup></sub> is $`\le C\sum\|\varrho_1^{-1}t^cy^\beta G(t)\|_{L^2_tL^2}\le C\|(1+t)^NG(t)\|_{L^2_t𝔼'}\le C`$ by (3.13) (consider first the integral over 0 < t < t<sub>1</sub>, and let t<sub>1</sub> → ∞). This completes the proof of (3.10).

*Step 3: Δ<sup>N/2</sup> ϖ for τ ≥ 1.* From $`\Delta e^{-it\Delta}=i\partial_te^{-it\Delta}`$

```math
\Delta^{N/2}W_1(\tau)=\sum_{j< N/2}(-i)^{j+1}\Delta^{\frac N2-1-j}\partial_s^jG_1(\tau)+(-i)^{N/2}\int_0^\infty e^{-it\Delta}\partial_s^{N/2}G_1(\tau+t)\,dt .
```

The last term is $`\le C\|\partial_s^{N/2}G_1\|_{L^2((\tau,\infty);𝔼')}\le C\tau^{-N}`$ in L<sup>2</sup>, by (2.8) and (3.13) with j = N/2. The sum is ≤ C in 𝔼′ by (3.13), so its L<sup>2</sup>-norm over |y| ≥ ½√τ is $`\le Ce^{-\sqrt\tau/16}`$. The same holds for W<sub>2</sub>: apply Δ<sup>N/2</sup> to (3.15) and use Δ𝖡 = 2𝖡−1; the sum becomes a combination of terms Δ<sup>b</sup> ∂<sub>s</sub><sup>j</sup> G<sub>2</sub>(τ), b+j ≤ N/2−1, and 𝖡<sup>a</sup> ∂<sub>s</sub><sup>j</sup> G<sub>2</sub>(τ), j ≤ N/2−1, and Δ<sup>N/2</sup> 𝖡<sup>N/2</sup> is bounded in L<sup>2</sup>. Hence

```math
\|\Delta^{N/2}\varpi(\tau)\|_{L^2(|y|\ge\frac12\sqrt\tau)}\le C\tau^{-N},\qquad\tau\ge1 .\qquad(3.16)
```

*Step 4: proof of (3.11).* Let $`\varpi'(y'):=\tau^\kappa\varpi(\tau,\sqrt\tau y')`$. Since κ = N/2+½, (3.10) and (3.16) say that ‖|y′|<sup>N</sup> ϖ′‖<sub>L<sup>2</sup></sub> ≤ C and $`\|\Delta^{N/2}\varpi'\|_{L^2(|y'|\ge\frac12)}\le C`$. By interior elliptic regularity ϖ′ is bounded in H<sup>N</sup>(¾ ≤ |y′| ≤ 1). Let χ<sub>1</sub> be smooth, χ<sub>1</sub> = 0 for |y′| ≤ ¾, χ<sub>1</sub> = 1 for |y′| ≥ 1. Then Δ<sup>N/2</sup>(χ<sub>1</sub>ϖ′) and |y′|<sup>N</sup> χ<sub>1</sub>ϖ′ are bounded in L<sup>2</sup>, so χ<sub>1</sub>ϖ′ is bounded in X<sub>N</sub>, and (3.1) gives $`\||y'|^{N-b}\nabla^b\varpi'\|_{L^2(|y'|\ge1)}\le C`$. In the variable $`y=\sqrt\tau y'`$ this is (3.11).

The last statement follows from (3.10) with τ = 0: 𝒲g = g+ϖ(0). □

---

## 4. The space Y<sub>0</sub> = 𝒲(𝔽<sub>N</sub>) and its codimension

### 4.1 The free resolvent on X<sub>N</sub>

For f with ⟨y⟩<sup>N</sup> f ∈ L<sup>2</sup> and k > 0 the integral $`R_0^+(k)f(y)=\frac i4\int H_0^{(1)}(k|y-y'|)f(y')dy'`$ converges absolutely.

**Lemma 4.1.** *(a) If f ∈ 𝔽<sub>N</sub>, then there are functions p<sub>i</sub> ∈ 𝔼, 0 ≤ i < N/2, such that for 0 < k < 1*

```math
R_0^+(k)f=\sum_{i< N/2}k^{2i}p_i+r(k),\qquad \sum_i\|p_i\|_{𝔼}+\sum_{l\le N}\|k^{l-N}\partial_k^lr\|_{L^2((0,1),k\,dk;𝔼)}\le C\|f\|_{X_N}.
```

*(b) If f ∈ X<sub>N</sub> and k<sub>3</sub> > 0, then $`\sum_{l\le N}\|\partial_k^lR_0^+(k)f\|_{L^2((k_3,\infty),k\,dk;𝔼)}\le C_{k_3}\|f\|_{X_N}`$.*

*Proof.* *Two facts on integral operators.* (F1) If ∫<sub>0</sub><sup>∞</sup> |K(z)|dz < ∞, then $`u\mapsto\int_0^\infty K(kr)u(r)r\,dr`$ is bounded from L<sup>2</sup>(r dr) to L<sup>2</sup>(k dk): the integral is $`\int_0^\infty K(z)\,u(\frac zk)\frac z{k^2}\,dz`$, and $`\|u(\frac zk)\frac z{k^2}\|_{L^2(k\,dk)}=\|u\|_{L^2(r\,dr)}`$ for every z > 0. (F2) The same holds for K(z) = e<sup>iz</sup> z<sup>−1/2</sup>, because $`\int e^{ikr}(kr)^{-1/2}u\,r\,dr=k^{-1/2}\int e^{ikr}r^{1/2}u(r)dr`$ (Plancherel).

For y ∈ ℝ<sup>2</sup> let $`f_y(r)=\frac1{2\pi}\int_{S^1}f(y+r\omega)d\omega`$. Then $`\|\langle r\rangle^Nf_y\|_{L^2(r\,dr)}\le C\langle y\rangle^N\|\langle\cdot\rangle^Nf\|_{L^2}`$ and $`R_0^+(k)f(y)=\frac{\pi i}2\int_0^\infty H_0^{(1)}(kr)f_y(r)r\,dr`$. We prove the estimates for fixed y with the constant C⟨y⟩<sup>N</sup>; multiplying with ϱ(y) and integrating one gets the lemma. By density we may assume that f ∈ C<sub>c</sub><sup>∞</sup> (in (a): f ∈ C<sub>c</sub><sup>∞</sup>∩𝔽<sub>N</sub>, which is dense in 𝔽<sub>N</sub>, because 𝔽<sub>N</sub> has finite codimension and is defined by continuous functionals). The bounds pass to the limit, since for fixed k and y the numbers R<sub>0</sub><sup>+</sup>(k)f(y) and p<sub>i</sub>(y) depend continuously on f ∈ X<sub>N</sub>.

(a) Near 0 $`H_0^{(1)}(z)=\sum_{i\ge0}z^{2i}(a_i+b_i\log z)`$. Let $`𝗁(z):=H_0^{(1)}(z)-\sum_{i<N/2}z^{2i}(a_i+b_i\log z)`$. Since $`\int_0^\infty r^{2i}f_y(r)r\,dr=\frac1{2\pi}\int|y'-y|^{2i}f(y')dy'=0`$ for 2i ≤ N−2, we get the formula of the lemma with $`p_i(y)=\frac{\pi i}2b_i\int_0^\infty r^{2i}\log r\,f_y(r)r\,dr`$, $`|p_i(y)|\le C\langle y\rangle^N\|f\|_{X_N}`$, and $`r(y;k)=\frac{\pi i}2\int_0^\infty𝗁(kr)f_y(r)r\,dr`$. So

```math
k^{l-N}\partial_k^lr(y;k)=\frac{\pi i}2\int_0^\infty K_l(kr)\,r^Nf_y(r)\,r\,dr,\qquad K_l(z)=z^{l-N}𝗁^{(l)}(z).
```

For z ≤ 1, $`𝗁^{(l)}(z)=O(z^{N-l}(1+|\log z|))`$ (l ≤ N), so K<sub>l</sub> = O(1+|log z|). For z ≥ 1, the terms z<sup>2i</sup>(a<sub>i</sub> + b<sub>i</sub> log z), 2i ≤ N−2, contribute O(z<sup>−2</sup>(1 + log z)) to K<sub>l</sub>, and by (2.2) H<sub>0</sub><sup>(1)</sup> contributes O(z<sup>l−N−1/2</sup>), which is integrable if l ≤ N−1, and $`c\,e^{iz}z^{-1/2}+O(z^{-3/2})`$ if l = N. So K<sub>l</sub> is integrable for l ≤ N−1, and K<sub>N</sub> − c e<sup>iz</sup> z<sup>−1/2</sup> is integrable. Use (F1), (F2).

(b) $`\partial_k^lR_0^+(k)f(y)=\frac{\pi i}2\int_0^\infty r^l(H_0^{(1)})^{(l)}(kr)f_y(r)r\,dr`$, and $`(H_0^{(1)})^{(l)}(z)=c_le^{iz}z^{-1/2}+K'_l(z)`$, where K′<sub>l</sub> = O(z<sup>−3/2</sup>) for z ≥ 1, $`K'_l=O(z^{-l}(1+|\log z|)+z^{-1/2})`$ for z ≤ 1. The first term and the part z ≥ 1 of the second one are bounded by $`C\|r^lf_y\|_{L^2(r\,dr)}`$ by (F2), (F1). For kr ≤ 1 write $`r^lK'_l(kr)=k^{-l}(kr)^lK'_l(kr)`$, k<sup>−l</sup> ≤ k<sub>3</sub><sup>−l</sup>, and $`z^lK_l'(z)=O(1+|\log z|+z^{-1/2})`$ is integrable on (0,1). □

### 4.2 An equation for ĝ at low frequencies

There is k<sub>2</sub> ∈ (0,1) such that for $`\vec k\inℝ^2`$, $`|\vec k|<k_2`$, the function $`\tilde\Psi(\vec k):=\tilde D(|\vec k|^2)^{-1}(e^{i\vec k\cdot y}𝖾_1)\in𝔼`$ is defined (Proposition 2.2(b)), and it is a real-analytic function of the *vector* $`\vec k`$ with values in 𝔼. Put

```math
t(\vec k,\vec k'):=\int e^{-i\vec k\cdot y}(V\tilde\Psi(\vec k'))_1dy ,\qquad t(0,0)=\varphi(\tilde\Psi_0)=t_0\ne0 .
```

t is real-analytic near 0, and $`t(𝖮\vec k,𝖮\vec k')=t(\vec k,\vec k')`$ for 𝖮 ∈ O(2), since Q is radial. So there are no terms of first order in its Taylor expansion, and

```math
t(k\omega,k\omega')=t_0+k^2t_1(k,\omega,\omega'),\qquad t_1\in C^\infty([0,k_2)\times S^1\times S^1).\qquad(4.1)
```

For f ∈ X<sub>N</sub> and 0 < k < k<sub>2</sub> let $`\Pi_f(y;k):=\frac1{2\pi}\int_{S^1}e^{ik\omega\cdot y}\hat f(k\omega)d\omega=2\pi\Phi_f(y;k)`$ (this is 𝒥(k<sup>2</sup>)f) and

```math
\tilde{𝐑}_f(k):=\begin{pmatrix}R_0^+(k)f-\lambda_k\Pi_f(k)\\-ℛ(k)\bar f\end{pmatrix}\in𝔼,\qquad \tilde h_f(\vec k):=\hat f(\vec k)-\big[(V\tilde D(k^2)^{-1}\tilde{𝐑}_f(k))_1\big]^\wedge(\vec k),\quad k=|\vec k|.\qquad(4.2)
```

**Lemma 4.2.** *Let f ∈ X<sub>N</sub>, g = Ωf. For almost every k ∈ (0,k<sub>2</sub>)*

```math
\hat g(k\omega)+\frac{\lambda_k}{2\pi}\int_{S^1}t(k\omega,k\omega')\,\hat g(k\omega')\,d\omega'=\tilde h_f(k\omega).\qquad(4.3)
```

*Proof.* Let $`u=M_+(k)𝐑_0^+(k)\vec f\in𝔼`$. By (2.15) $`\hat g(k\omega)=[(\vec f-Vu)_1]^\wedge(k\omega)`$. By (2.4) $`\tilde D(k^2)u=𝐑_0^+(k)\vec f-\lambda_k𝒥(k^2)P_1Vu=\tilde{𝐑}_f(k)+\lambda_k𝒥(k^2)P_1(\vec f-Vu)=\tilde{𝐑}_f(k)+\frac{\lambda_k}{2\pi}\int_{S^1}e^{ik\omega'\cdot y}𝖾_1\hat g(k\omega')d\omega'`$. Apply D̃(k<sup>2</sup>)<sup>−1</sup> and insert u in $`\hat g(k\omega)=\hat f(k\omega)-[(Vu)_1]^\wedge(k\omega)`$. □

**Structure of h̃<sub>f</sub>.** Fix real functions φ<sub>α</sub> ∈ C<sub>c</sub><sup>∞</sup>(ℝ<sup>2</sup>), |α| ≤ N−2, with ∫y<sup>β</sup> φ<sub>α</sub> = δ<sub>αβ</sub> for |β| ≤ N−2. For f ∈ X<sub>N</sub> let $`f_0:=\sum_\alpha(\int y^\alpha f)\varphi_\alpha`$, f<sub>1</sub> := f−f<sub>0</sub> ∈ 𝔽<sub>N</sub>. For f<sub>0</sub>, $`\tilde{𝐑}_{f_0}(k)=\tilde{𝐑}(k^2)\vec f_0`$ is an analytic function of k<sup>2</sup>. For f<sub>1</sub> use Lemma 4.1(a), $`\|\Pi_{f_1}\|_{𝒦(𝔼)}\le C\|f_1\|_{X_N}`$ (Lemma 3.1(b)), and the fact that ℛ(k)f̄<sub>1</sub> is an analytic function of k<sup>2</sup> with values in L<sup>2</sup>. Let M̃(s) := VD̃(s)<sup>−1</sup>; this is an analytic function of s = k<sup>2</sup> with values in the bounded operators 𝔼 → 𝔼′. With p<sub>i</sub>, r from Lemma 4.1(a) for f<sub>1</sub> put

```math
b_f(k):=\Big(\tilde M(k^2)\Big[\tilde{𝐑}(k^2)\vec f_0+\Big(\sum_{i< N/2}k^{2i}p_i\,,\,-ℛ(k)\bar f_1\Big)^T\Big]\Big)_1,\quad\phi_1(k):=-\big(\tilde M(k^2)(r(k)𝖾_1)\big)_1,\quad\phi_2(k):=\big(\tilde M(k^2)(\Pi_{f_1}(k)𝖾_1)\big)_1 .
```

b<sub>f</sub> is an analytic function of k<sup>2</sup> with values in 𝔼′, and the Fourier transform of an element of 𝔼′ is analytic for |Im ξ| < ⅛. So $`a_f(\vec k):=\hat f_0(\vec k)-[b_f(k)]^\wedge(\vec k)`$ is analytic near 0, and (4.2) gives for $`|\vec k|<k_2`$ (k<sub>2</sub> small)

```math
\tilde h_f(\vec k)=a_f(\vec k)+\hat f_1(\vec k)+\Gamma_1(\vec k)+\lambda_k\Gamma_2(\vec k),\qquad \Gamma_\ell(\vec k)=[\phi_\ell(k)]^\wedge(\vec k),\quad \sum_{l\le N}\|k^{l-N}\partial_k^l\phi_\ell\|_{L^2((0,k_2),k\,dk;𝔼')}\le C\|f\|_{X_N},\qquad(4.4)
```

where a<sub>f</sub> is real-analytic, with derivatives bounded by C<sub>α</sub>‖f‖<sub>X<sub>N</sub></sub> on $`|\vec k|<k_2`$, and depends real-linearly on f. (4.4) implies $`\|\phi_\ell(k)\|_{𝔼'}\le Ck^{N-1}\|f\|_{X_N}`$, and $`|\hat f_1(\vec k)|\le Ck^{N-\frac32}\|f\|_{X_N}`$ by the proof of Lemma 3.1(a). So $`\tilde h_f=a_f+o(k^{N-2})`$; in particular the numbers

```math
\tilde h_\alpha(f):=\partial^\alpha a_f(0)\inℂ,\qquad|\alpha|\le N-2,
```

are determined by h̃<sub>f</sub> alone. They are continuous real-linear functionals of f ∈ X<sub>N</sub>.

### 4.3 The codimension

**Proposition 4.3.** *Let Y<sub>0</sub> := 𝒲(𝔽<sub>N</sub>). Then*

```math
Y_0=\{f\in X_N:\ P_0f=0,\ \tilde h_\alpha(f)=0\ \text{for } |\alpha|\le N-2\},\qquad(4.5)
```

*Y<sub>0</sub> is a closed subspace of X<sub>N</sub> of real codimension exactly N(N−1)+8, and 𝒲: 𝔽<sub>N</sub> → Y<sub>0</sub> is an isomorphism with the inverse Ω|<sub>Y<sub>0</sub></sub>.*

*Proof.* *Step 1: "⊂".* Let f = 𝒲g, g ∈ 𝔽<sub>N</sub>. By Proposition 3.3 f ∈ X<sub>N</sub>, and by (2.10) P<sub>0</sub>f = P<sub>0</sub>𝒲g = 0, Ωf = g. Since $`|\hat g(\vec k)|\le Ck^{N-\frac32}`$, (4.3) gives $`\tilde h_f=O(k^{N-\frac32}(1+|\log k|))=o(k^{N-2})`$ (in the mean over ω, for almost all k); so a<sub>f</sub> = o(k<sup>N−2</sup>) and h̃<sub>α</sub>(f) = 0.

*Step 2: "⊃", low frequencies.* Let f be in the right side of (4.5), ‖f‖<sub>X<sub>N</sub></sub> ≤ 1, g := Ωf. By (2.10) 𝒲g = P<sub>c</sub> f = f. We show g ∈ 𝔽<sub>N</sub>, ‖g‖<sub>X<sub>N</sub></sub> ≤ C. For small k<sub>3</sub> ∈ (0,½k<sub>2</sub>) let 𝒢 be the space of functions Γ on 0 < |ξ| < k<sub>3</sub> with $`\sum_{|\alpha|\le N}\||\xi|^{|\alpha|-N}\partial^\alpha\Gamma\|_{L^2}<\infty`$, or, equivalently, in polar coordinates ξ = kω,

```math
\sum_{l+m\le N}\|k^{l-N}\partial_k^l\partial_\omega^m\Gamma\|_{L^2(k\,dk\,d\omega)}<\infty .\qquad(4.6)
```

A function in 𝒢 is in H<sup>N</sup>(|ξ| < k<sub>3</sub>) (multiply it by χ(|ξ|/ϵ) and let ϵ → 0), and its derivatives of order ≤ N−2 vanish at 0, since they are continuous and |ξ|<sup>|α|−N</sup> ∂<sup>α</sup> Γ ∈ L<sup>2</sup>. We use:

(G1) If $`\sum_{l\le N}\|k^{l-N}\partial_k^l\phi\|_{L^2((0,k_3),k\,dk;𝔼')}<\infty`$, then [ϕ(|ξ|)]<sup>∧</sup>(ξ) ∈ 𝒢. Indeed the ξ-derivatives fall on e<sup>−iξ·y</sup>, which gives powers of y, or on ϕ(|ξ|), $`|\partial_\xi^\beta\phi(|\xi|)|\le C\sum_{l\le|\beta|}|\xi|^{l-|\beta|}|\partial_k^l\phi|`$.

(G2) If |∂<sub>k</sub><sup>j</sup> a(k)| ≤ Ck<sup>−j</sup> for j ≤ N, then a(|ξ|)Γ ∈ 𝒢 for Γ ∈ 𝒢. The circle mean Γ̅ of Γ ∈ 𝒢 is in 𝒢.

(G3) If Γ ∈ H<sup>N</sup>(|ξ| < 2k<sub>3</sub>) and ∂<sup>α</sup> Γ(0) = 0 for |α| ≤ N−2, then Γ̅ ∈ 𝒢, and $`\sum_{l\le N}\|k^{l-N+1}\partial_k^l\Gamma\|_{L^2(k\,dk\,d\omega)}<\infty`$. This is Lemma 3.1(a) for a cut-off of Γ.

Let c(k) := (1 + λ<sub>k</sub> t<sub>0</sub>)<sup>−1</sup>. For small k the functions c and λ<sub>k</sub> c satisfy the condition in (G2), see the proof of Proposition 2.2(c). Let Π<sub>0</sub>F = F̅ be the circle mean. By (4.1) equation (4.3) is

```math
(1+\lambda_kt_0\Pi_0)\hat g+k^2\lambda_k𝒯_k\hat g=\tilde h_f,\qquad (𝒯_kF)(\omega)=\tfrac1{2\pi}\int_{S^1}t_1(k,\omega,\omega')F(\omega')d\omega' .
```

As $`(1+\lambda_kt_0\Pi_0)^{-1}=1-(1-c)\Pi_0=(1-\Pi_0)+c\,\Pi_0`$ and 1−c = t<sub>0</sub>λ<sub>k</sub> c, we get

```math
(1+𝒮_k)\hat g=F:=(1-(1-c)\Pi_0)\tilde h_f,\qquad 𝒮_k:=k^2\lambda_k(1-(1-c)\Pi_0)𝒯_k .\qquad(4.7)
```

*The right side F.* Let 𝖠 := a<sub>f</sub>+f̂<sub>1</sub>. By assumption ∂<sup>α</sup> a<sub>f</sub>(0) = 0 for |α| ≤ N−2; so 𝖠 is as in (G3), and (1−(1−c)Π<sub>0</sub>)𝖠 ∈ 𝖠+𝒢. By (G1), (G2) (1−(1−c)Π<sub>0</sub>)Γ<sub>1</sub> ∈ 𝒢. Next,

```math
(1-(1-c)\Pi_0)\lambda_k\Gamma_2=\lambda_kc\,\overline{\Gamma_2}+\lambda_k(\Gamma_2-\overline{\Gamma_2}),\qquad (\Gamma_2-\overline{\Gamma_2})(\xi)=\int\big(e^{-i\xi\cdot y}-J_0(|\xi||y|)\big)\phi_2(y;|\xi|)dy .
```

The first term is in 𝒢. The function $`e^{-i\xi\cdot y}-J_0(|\xi||y|)`$ is smooth in ξ, vanishes at ξ = 0, and its derivatives of order j are O(⟨y⟩<sup>j+1</sup>). So, as in (G1), $`|\xi|^{-1}(\Gamma_2-\overline{\Gamma_2})\in𝒢`$, and since $`\partial_k^j(k\lambda_k)=O(k^{-j})`$, the second term is in 𝒢. Hence F ∈ 𝖠+𝒢.

*Inversion of 1+𝒮<sub>k</sub>.* On L<sup>2</sup>(S<sup>1</sup>) we have $`\|\partial_k^j𝒮_k\|\le C_jk^{\frac32-j}`$. For small k<sub>3</sub> (1+𝒮<sub>k</sub>)<sup>−1</sup> exists for k < k<sub>3</sub> and its j-th derivative is O(k<sup>−j</sup>). By (G3) F, hence also $`\tilde F:=(1+𝒮_k)^{-1}F=\hat g`$, satisfies $`\sum_{l\le N}\|k^{l-N+1}\partial_k^l\tilde F\|_{L^2(k\,dk;L^2(S^1))}<\infty`$. As the kernel of 𝒮<sub>k</sub> is k<sup>2</sup>λ<sub>k</sub> times a function that is smooth in ω, with ∂<sub>k</sub><sup>j</sup> ∂<sub>ω</sub><sup>m</sup> of it O(k<sup>−j</sup>), and as k<sup>2</sup>λ<sub>k</sub> = k·kλ<sub>k</sub>, (4.6) shows 𝒮<sub>k</sub> F̃ ∈ 𝒢. So

```math
\hat g=F-𝒮_k\hat g\in𝖠+𝒢\subset H^N(|\xi|< k_3),\qquad\partial^\alpha\hat g(0)=0\quad(|\alpha|\le N-2).
```

*Step 3: "⊃", other frequencies.* For |ξ| ≥ k<sub>3</sub>/2, by (2.15) ĝ = f̂−[ϕ(|ξ|)]<sup>∧</sup>(ξ) with $`\phi(k)=(VM_+(k)𝐑_0^+(k)\vec f)_1`$. By Lemma 4.1(b), Proposition 2.2(c), and $`\|\partial_k^lℛ(k)\bar f\|_{L^2}\le C\langle k\rangle^{-2}`$, $`\sum_{l\le N}\|\partial_k^l\phi\|_{L^2((k_3/2,\infty),k\,dk;𝔼')}\le C`$. As in (G1) $`\hat g\in H^N(|\xi|>\frac{k_3}2)`$. Finally Ω is bounded in H<sup>N</sup> (Lemma 2.4), so ⟨ξ⟩<sup>N</sup> ĝ ∈ L<sup>2</sup>. Altogether g ∈ X<sub>N</sub>, and g ∈ 𝔽<sub>N</sub> by Step 2. All steps give bounds, $`\|g\|_{X_N}\le C\|f\|_{X_N}`$. This proves (4.5) and the last statement of the proposition; Y<sub>0</sub> is closed because the functionals in (4.5) are continuous.

*Step 4: the codimension.* We show that the real-linear map $`f\mapsto\big(P_0f,(\tilde h_\alpha(f))_{|\alpha|\le N-2}\big)`$ from X<sub>N</sub> to N<sub>0</sub>×ℂ<sup>N(N−1)/2</sup> is onto; the real dimension of the target is 8+N(N−1). If it is not, there are n<sub>0</sub> ∈ N<sub>0</sub> and c<sub>α</sub> ∈ ℂ, not all zero, with

```math
\omega(f,n_0)+\mathrm{Re}\sum_\alpha c_\alpha\tilde h_\alpha(f)=0\qquad\text{for all }f\in X_N .\qquad(4.8)
```

For f ∈ 𝔼′∩X<sub>N</sub> the decomposition f = f<sub>0</sub>+f<sub>1</sub> is not needed: by (2.3) $`R_0^+(k)f-\lambda_k\Pi_f(k)=\tilde R(k^2)f`$, so $`\tilde{𝐑}_f(k)=\tilde{𝐑}(k^2)\vec f`$ in (4.2). The kernels of $`\tilde{𝐑}(k^2)`$ depend only on |x−y|, and σ<sub>3</sub>V is symmetric; so by the symmetry used at the end of the proof of Lemma 2.5

```math
\tilde h_f(\vec k)=\int\vec f\cdot\sigma_3\tilde\Psi(-\vec k)\,dy,\qquad (ℋ-1-k^2)\tilde\Psi(\vec k)=0 ;\qquad(4.9)
```

here we used (−Δ−k<sup>2</sup>)R̃(k<sup>2</sup>) = 1 on 𝔼′, which follows from (2.3). So h̃<sub>f</sub> is analytic near 0 and $`\tilde h_\alpha(f)=\partial^\alpha\tilde h_f(0)`$.

(i) Let f = n ∈ N<sub>0</sub> (N<sub>0</sub> ⊂ 𝔼′). As $`ℋ^4\vec n=0`$ and ℋ is symmetric with respect to ∫F·σ<sub>3</sub>G, (4.9) gives $`(1+k^2)^4\tilde h_n(\vec k)=\intℋ^4\vec n\cdot\sigma_3\tilde\Psi(-\vec k)dy=0`$. So h̃<sub>α</sub> = 0 on N<sub>0</sub>, (4.8) gives ω(n,n<sub>0</sub>) = 0 for all n ∈ N<sub>0</sub>, and n<sub>0</sub> = 0 by Lemma 1.5.

(ii) Let $`\Theta:=\sum_\alpha c_\alpha\partial_{\vec k}^\alpha[\tilde\Psi(-\vec k)]_{\vec k=0}`$. For f ∈ C<sub>c</sub><sup>∞</sup>, (4.8) and (4.9) give $`0=\mathrm{Re}\int(f\Theta_1-\bar f\Theta_2)=\mathrm{Re}\int f(\Theta_1-\overline{\Theta_2})`$. So $`\Theta_1=\overline{\Theta_2}`$. The second component of $`\tilde\Psi(\vec k)`$ is $`ℛ(k)(V\tilde\Psi(\vec k))_2`$, so Θ<sub>2</sub>, and therefore Θ, decays exponentially. From $`(ℋ-1)^M\tilde\Psi(-\vec k)=|\vec k|^{2M}\tilde\Psi(-\vec k)`$ we get (ℋ−1)<sup>M</sup> Θ = 0 for 2M > N−2. This equation is elliptic with smooth bounded coefficients, and Θ ∈ L<sup>2</sup>; so Θ ∈ H<sup>m</sup> for all m, and Θ<sup>(j)</sup> := (ℋ−1)<sup>j</sup> Θ ∈ L<sup>2</sup> for j ≤ M. We have Θ<sup>(M)</sup> = 0 and (ℋ−1)Θ<sup>(j)</sup> = Θ<sup>(j+1)</sup>. As ℋ has no eigenvalue 1 (Lemma 1.4(i)), we get one after the other $`\Theta^{(M-1)}=0,\dots,\Theta^{(0)}=\Theta=0`$.

(iii) So $`𝒫(\partial_{\vec k})\tilde\Psi|_{\vec k=0}=0`$ for the polynomial 𝒫(p) = ∑<sub>α</sub> c<sub>α</sub>(−p)<sup>α</sup>. For a polynomial 𝒫 and a smooth u, $`[𝒫(\partial)(|\vec k|^{2i}u)](0)=[(\Delta^i𝒫)(\partial)u](0)`$. Therefore $`(\Delta^i𝒫)(\partial)\tilde\Psi|_0=𝒫(\partial)(|\vec k|^{2i}\tilde\Psi)|_0=(ℋ-1)^i\,𝒫(\partial)\tilde\Psi|_0=0`$ for all i ≥ 0. Apply $`𝒫(\partial_{\vec k})`$ at $`\vec k=0`$ to $`\tilde D(|\vec k|^2)\tilde\Psi(\vec k)=e^{i\vec k\cdot y}𝖾_1`$, with $`\tilde D(s)=\sum_i\tilde D_is^i`$:

```math
𝒫(iy)𝖾_1=\sum_i\tilde D_i\,\big[(\Delta^i𝒫)(\partial)\tilde\Psi\big](0)=0 .
```

So 𝒫 = 0 and all c<sub>α</sub> = 0, a contradiction. □

---

## 5. The regular part

### 5.1 The solution z and its flatness

For 0 ≤ s ≤ 1 let $`𝗆_s(x):=\big(\frac{|x|^2+s}{1+|x|^2}\big)^{1/2}`$ (comparable to min(1,|x|+√s)). Then √s ≤ 𝗆<sub>s</sub> ≤ 1 and |∇𝗆<sub>s</sub>| ≤ C. Put

```math
\|u\|_{[s]}:=\sum_{b\le N-1}\big\|𝗆_s^{-(N-1-b)}\nabla^bu\big\|_{L^2}+\|u\|_{X_N},\qquad 𝒫_N:=\{u\in X_N:\partial^\alpha u(0)=0,\ |\alpha|\le N-2\}.\qquad(5.1)
```

‖u‖<sub>[s]</sub> is decreasing in s.

**Lemma 5.1.** *Let 0 ≤ s ≤ 1. (a) $`\|u\|_{[0]}\le C\|u\|_{X_N}`$ for u ∈ 𝒫<sub>N</sub>. (b) $`|\nabla^bu(x)|\le C\,𝗆_s(x)^{N-2-b}\|u\|_{[s]}`$ for b ≤ N−2. (c) $`\|u_1u_2\overline{u_3}\|_{[s]}\le C\prod\|u_i\|_{[s]}`$. (d) $`\|e^{i\sigma\Delta}u\|_{[s]}\le C\|u\|_{[s]}`$ if |σ| ≤ s.*

*Proof.* (a) is Lemma 3.1(a). (b) For b ≤ N−3 use on the disc with centre x and radius cr, r = 𝗆<sub>s</sub>(x), where 𝗆<sub>s</sub> is comparable to r, the Sobolev inequality $`|w(x)|\le C(r^{-1}\|w\|_{L^2}+r\|\nabla^2w\|_{L^2})`$ for w = ∇<sup>b</sup> u: both terms are ≤ Cr<sup>N−2−b</sup>‖u‖<sub>[s]</sub>. For b = N−2 use H<sup>2</sup> ⊂ L<sup>∞</sup>. (c) Let b<sub>1</sub>+b<sub>2</sub>+b<sub>3</sub> = b ≤ N−1, b<sub>1</sub> ≥ b<sub>2</sub>, b<sub>3</sub>; so b<sub>2</sub>, b<sub>3</sub> ≤ N−2. By (b) $`𝗆_s^{-(N-1-b)}|\nabla^{b_1}u_1||\nabla^{b_2}u_2||\nabla^{b_3}u_3|\le C𝗆_s^{-(N-1-b_1)}|\nabla^{b_1}u_1|\,𝗆_s^{2(N-2)}\|u_2\|_{[s]}\|u_3\|_{[s]}`$, and 𝗆<sub>s</sub> ≤ 1. X<sub>N</sub> is an algebra. (d) Let $`A_b(\sigma)=\|𝗆_s^{-(N-1-b)}\nabla^be^{i\sigma\Delta}u\|_{L^2}`$. A<sub>N−1</sub> is constant. For b ≤ N−2, an integration by parts and |∇𝗆<sub>s</sub>| ≤ C give $`|A_b'|\le C\|𝗆_s^{-(N-b)}\nabla^{b+1}e^{i\sigma\Delta}u\|_{L^2}\le Cs^{-1}A_{b+1}`$, since $`𝗆_s^{-(N-b)}=𝗆_s^{-2}𝗆_s^{-(N-2-b)}`$ and 𝗆<sub>s</sub><sup>−2</sup> ≤ s<sup>−1</sup>. Integrate over |σ| ≤ s and use descending induction in b. In X<sub>N</sub> e<sup>iσΔ</sup>, |σ| ≤ 1, is bounded (Fourier transform). □

Let 𝒵 be the Banach space of all z ∈ C([−1,0]; X<sub>N</sub>) with $`\|z\|_{𝒵}:=\sup_t\|z(t)\|_{[|t|]}<\infty`$.

**Lemma 5.2.** *There is δ<sub>1</sub> > 0 such that for z<sup>\*</sup> ∈ 𝒫<sub>N</sub>, δ := ‖z<sup>\*</sup>‖<sub>X<sub>N</sub></sub> < δ<sub>1</sub>, the equation iz<sub>t</sub>+Δz+|z|<sup>2</sup>z = 0, z(0) = z<sup>\*</sup>, has a solution z ∈ 𝒵, ‖z‖<sub>𝒵</sub> ≤ Cδ; it is the only one in C([−1,0]; H<sup>2</sup>), and z<sup>\*</sup> ↦ z ∈ 𝒵 is real-analytic.*

*Proof.* The equation is $`z(t)=e^{it\Delta}z^*+z_r[z](t)`$ with

```math
z_r[z](t):=i\int_0^te^{i(t-t')\Delta}(|z|^2z)(t')\,dt' .\qquad(5.2)
```

For t ≤ t′ ≤ 0 we have |t−t′| ≤ |t|, so by Lemma 5.1 $`\|e^{i(t-t')\Delta}(|z|^2z)(t')\|_{[|t|]}\le C\|(|z|^2z)(t')\|_{[|t|]}\le C\|(|z|^2z)(t')\|_{[|t'|]}\le C\|z\|_{𝒵}^3`$, and $`\|e^{it\Delta}z^*\|_{[|t|]}\le C\|z^*\|_{[0]}\le C\delta`$. So the right side is a contraction on a small ball of 𝒵; it is a continuous polynomial in (z<sup>\*</sup>,z), and the implicit function theorem gives the analyticity. □

### 5.2 The variables (τ,y)

From now on λ := (1+τ)<sup>−1</sup>; so ½T<sup>−1</sup> ≤ λ ≤ √2 T<sup>−1</sup>. For z ∈ 𝒵 put

```math
\zeta(\tau,y)=\zeta[z](\tau,y):=e^{-i-i\tau}\lambda\,z(-\lambda,\lambda y)\,e^{i\lambda|y|^2/4},\qquad\tau\ge0.\qquad(5.3)
```

This is the pseudo-conformal transformation (Section 0). ζ depends linearly on z; if iz<sub>t</sub>+Δz+|z|<sup>2</sup>z = 0, then ∂<sub>τ</sub> ζ = A<sub>0</sub>ζ+i|ζ|<sup>2</sup>ζ, and if iz<sub>t</sub>+Δz = 0, then ∂<sub>τ</sub> ζ = A<sub>0</sub>ζ. In the latter case ζ(τ) = U<sub>0</sub>(τ)g with g = ζ(0). From $`e^{i\tau\Delta}g(y)=(4\pi i\tau)^{-1}\int e^{i|y-y'|^2/(4\tau)}g(y')dy'`$, x = λy, λτ = 1−λ, $`\frac1{\lambda(1-\lambda)}=\frac1\lambda+\frac1{1-\lambda}`$ one gets

```math
z(-\lambda,x)=\frac{e^i}{4\pi i(1-\lambda)}\,e^{\frac{i|x|^2}{4(1-\lambda)}}\,\big[e^{i|\cdot|^2/(4\tau)}g\big]^\wedge\Big(\frac x{2(1-\lambda)}\Big),\qquad\text{so}\quad z(0,x)=(𝔗g)(x):=\frac{e^i}{4\pi i}e^{i|x|^2/4}\,\hat g\Big(\frac x2\Big).\qquad(5.4)
```

𝔗 is an isomorphism of 𝔽<sub>N</sub> onto 𝒫<sub>N</sub>: the Fourier transform, dilations and the multiplication by e<sup>i|x|<sup>2</sup>/4</sup> are isomorphisms of X<sub>N</sub>, and the last two and their inverses preserve the vanishing of the derivatives of order ≤ N−2 at 0.

**Lemma 5.3.** *Let z ∈ 𝒵, ‖z‖<sub>𝒵</sub> ≤ 1, ζ = ζ[z], 𝗆 := 𝗆<sub>λ</sub>(λy). Then ‖ζ(τ)‖<sub>H<sup>N</sup></sub> ≤ C, ‖ζ(τ)‖<sub>L<sup>∞</sup></sub> ≤ CT<sup>−1</sup>, and*

```math
|\nabla_y^b\zeta(\tau,y)|\le C\lambda\,𝗆^{N-2+b}\quad(b\le N-2),\qquad |\nabla_y^b\zeta(\tau,y)|\le C\lambda\,𝗆^{N-2+b}\langle\lambda y\rangle^2+R_b(\tau,y)\quad(b=N-1,N),\qquad(5.5)
```

*with $`\|R_b(\tau)\|_{L^2}\le C\lambda^{N-1}`$.*

*Proof.* Put x = λy. We have $`|\nabla_y^ce^{i\lambda|y|^2/4}|\le C(|x|+\sqrt\lambda)^c`$, so $`|\nabla_y^b\zeta|\le C\lambda\sum_{b'\le b}\lambda^{b'}(|x|+\sqrt\lambda)^{b-b'}|\nabla_x^{b'}z(-\lambda,x)|`$. Taking L<sup>2</sup>-norms, $`\|\cdot\|_{L^2_y}=\lambda^{-1}\|\cdot\|_{L^2_x}`$, we get $`\|\zeta\|_{H^N}\le C\|z(-\lambda)\|_{X_N}`$. The terms with b′ ≥ N−1 (and so b−b′ ≤ 1) define R<sub>b</sub>; $`\|R_b\|_{L^2}\le C\lambda^{N-1}\|z(-\lambda)\|_{X_N}`$. For b′ ≤ N−2, Lemma 5.1(b) and (3.1) with Sobolev's inequality give $`|\nabla^{b'}z(-\lambda,x)|\le C\min(𝗆^{N-2-b'},\langle x\rangle^{-(N-2-b')})`$. If |x| ≤ 1, use λ ≤ 𝗆<sup>2</sup>, |x|+√λ ≤ C𝗆: the term is $`\le C\lambda\,𝗆^{2b'+(b-b')+(N-2-b')}=C\lambda\,𝗆^{N-2+b}`$. If |x| ≥ 1, 𝗆 ≥ c and the term is $`\le C\lambda\langle x\rangle^{b-b'-(N-2-b')}=C\lambda\langle x\rangle^{b-N+2}`$. □

### 5.3 The nonlinear part of ζ near the soliton

**Lemma 5.4.** *Let z ∈ 𝒵, ‖z‖<sub>𝒵</sub> ≤ 1, and let ζ<sub>r</sub> := ζ[z<sub>r</sub>[z]], with z<sub>r</sub> from (5.2). Then $`\|\varrho\zeta_r(\tau)\|_{H^N}\le CT^{-N-1}`$ for τ ≥ 0. The same estimate holds for the trilinear form belonging to ζ<sub>r</sub>.*

*Proof.* We write the proof for ζ<sub>r</sub>; it uses only bounds for the three factors separately. Let G = |z|<sup>2</sup>z and z<sub>r</sub> = z<sub>r</sub>[z]. For λ ≥ ½ the estimate follows from ‖z<sub>r</sub>(t)‖<sub>X<sub>N</sub></sub> ≤ C. Let λ < ½, r<sub>0</sub> := √λ.

*Claim: if |x| ≤ r<sub>0</sub>/4, b ≤ N−2, −λ ≤ t′ ≤ 0, |σ| ≤ λ, then $`|\nabla^be^{i\sigma\Delta}G(t')(x)|\le C\lambda^{N-1-b}`$.*

Let χ ∈ C<sub>c</sub><sup>∞</sup>(|x′| < 1), χ = 1 for |x′| ≤ ½, G<sub>1</sub> := χ(·/r<sub>0</sub>)G(t′), G<sub>2</sub> := G(t′)−G<sub>1</sub>.

*Near part.* For |x′| ≤ r<sub>0</sub> we have 𝗆<sub>|t′|</sub>(x′) ≤ 2r<sub>0</sub>, so $`|\nabla^bz(t',x')|\le Cr_0^{N-2-b}`$, b ≤ N−2, by Lemma 5.1(b), and ‖∇<sup>b</sup> z(t′)‖<sub>L<sup>2</sup></sub> ≤ 1 for b = N−1, N. By Leibniz' rule $`\|\nabla^bG_1\|_{L^2}\le Cr_0^{3(N-2)-b+1}`$ for b ≤ N−2, and ≤ Cr<sub>0</sub><sup>2N−5</sup> for b = N−1, N. With $`\|w\|_{L^\infty}\le C\|w\|_{L^2}^{1/2}\|\nabla^2w\|_{L^2}^{1/2}`$ and the conservation of L<sup>2</sup>-norms we get $`\|\nabla^be^{i\sigma\Delta}G_1\|_{L^\infty}\le Cr_0^{3N-6-b}`$ for b ≤ N−4, and ≤ Cr<sub>0</sub><sup>2N−5</sup> for b = N−3, N−2. Both are ≤ Cr<sub>0</sub><sup>2(N−1−b)</sup>, since N ≥ 8.

*Far part.* G<sub>2</sub> = 0 for |x′| ≤ r<sub>0</sub>/2, and |x′−x| ≥ ½|x′| on its support. For σ ≠ 0, $`\nabla^be^{i\sigma\Delta}G_2(x)=(4\pi i\sigma)^{-1}\int e^{i|x-x'|^2/(4\sigma)}\nabla^bG_2(x')dx'`$. Integrate by parts N−b times with the operator $`\frac{2\sigma}i\frac{x'-x}{|x'-x|^2}\cdot\nabla_{x'}`$, which reproduces the exponential (there are no boundary terms at infinity: insert a cut-off χ(x′/R) and let R → ∞; ∇<sup>b</sup> G<sub>2</sub> ∈ L<sup>1</sup>, because $`\langle x'\rangle^{N-b}\nabla^bG_2\in L^2`$ by (3.1) and N−b ≥ 2, and the integrals in the next formula converge, as is shown below):

```math
|\nabla^be^{i\sigma\Delta}G_2(x)|\le C|\sigma|^{N-b-1}\sum_{c\le N-b}\int_{|x'|\ge r_0/2}|x'|^{-2(N-b)+c}\,|\nabla^{b+c}G_2(x')|\,dx' .
```

As N−b−1 ≥ 1 and |σ| ≤ λ, it remains to bound the integrals. For |x′| ≥ 1 the weight is ≤ |x′|<sup>−2</sup>, which is in L<sup>2</sup>(|x′| ≥ 1), and ‖G‖<sub>H<sup>N</sup></sub> ≤ C. For r<sub>0</sub>/2 ≤ |x′| ≤ 1 we have 𝗆<sub>|t′|</sub>(x′) ≤ C|x′|, so $`|\nabla^bz(t',x')|\le C|x'|^{N-2-b}`$ for b ≤ N−2. So ∇<sup>b+c</sup> G<sub>2</sub> is a sum of terms which are O(|x′|<sup>3(N−2)−b−c</sup>), and, if b+c ≥ N−1, of terms $`O(|x'|^{2(N-2)-1})\,(|\nabla^{N-1}z|+|\nabla^Nz|)`$ (derivatives of the cut-off are O(|x′|<sup>−1</sup>) each). The first ones contribute $`\int_{|x'|\le1}|x'|^{N-6+b}dx'\le C`$. For the second ones the weight is ≤ |x′|<sup>−2(N−b)+c</sup> with c ≥ N−1−b, so ≤ |x′|<sup>−(N−b)−1</sup>, the product of the weight and the power is ≤ |x′|<sup>N−6+b</sup> ≤ 1, and $`\|\nabla^{N-1}z\|_{L^2}+\|\nabla^Nz\|_{L^2}\le1`$. This proves the claim. (For σ = 0, ∇<sup>b</sup> G<sub>2</sub>(x) = 0.)

*Conclusion.* Let Z(y) := z<sub>r</sub>(−λ,λy) and ϱ′(y) := e<sup>−⟨y⟩/16</sup>. By (5.2) and the claim $`|\nabla_y^bZ(y)|\le C\lambda^b\cdot\lambda\cdot\lambda^{N-1-b}=C\lambda^N`$ for b ≤ N−2, $`|y|\le\frac1{4\sqrt\lambda}`$. For other y, ϱ′(y) ≤ Ce<sup>−c/√λ</sup>, and $`|\nabla_y^bZ|\le C\|z_r\|_{H^N}\le C`$. Moreover $`\|\nabla_y^NZ\|_{L^2_y}=\lambda^{N-1}\|\nabla_x^Nz_r(-\lambda)\|_{L^2}\le\lambda^{N-1}\int_{-\lambda}^0\|G(t')\|_{H^N}dt'\le C\lambda^N`$. By interpolation (for ∇<sup>N−1</sup> Z) ‖ϱ′Z‖<sub>H<sup>N</sup></sub> ≤ Cλ<sup>N</sup>. Since $`\zeta_r=e^{-i-i\tau}\lambda Ze^{i\lambda|y|^2/4}`$ and $`|\nabla_y^ce^{i\lambda|y|^2/4}|\le C\langle y\rangle^c`$, $`\|\varrho\zeta_r\|_{H^N}\le C\lambda\|\varrho'Z\|_{H^N}\le C\lambda^{N+1}`$. □

---

## 6. The nonlinear problem

### 6.1 The equation for w

Let g ∈ 𝔽<sub>N</sub>, z ∈ 𝒵, and let w ∈ C([0,∞); X<sub>N</sub>). Put

```math
\varpi=\varpi[g]:=U(\tau)𝒲g-U_0(\tau)g,\qquad\zeta=\zeta[z],\qquad\zeta_r:=\zeta[z_r[z]]\qquad(6.1)
```

(Proposition 3.3, (5.3), (5.2)). If z = z[g] is the solution of Lemma 5.2 with z(0) = 𝔗g, then ζ = U<sub>0</sub>(τ)g+ζ<sub>r</sub> by (5.4), so

```math
\zeta+\varpi=U(\tau)𝒲g+\zeta_r,\qquad\partial_\tau\zeta=A_0\zeta+i|\zeta|^2\zeta,\qquad\partial_\tau\varpi=A\varpi+i𝖵U_0(\tau)g .
```

Hence η := ζ+ϖ+w is a solution of (1.3) if and only if

```math
\partial_\tau w=Aw+𝖲,\qquad 𝖲=𝖲_1+𝖲_2+𝖲_3,\qquad 𝖲_1=i𝖵\zeta_r,\quad 𝖲_2=iQ(2|\eta|^2+\eta^2),\quad 𝖲_3=i(|\eta|^2\eta-|\zeta|^2\zeta).\qquad(6.2)
```

We look for the solution of (6.2) that vanishes at τ = ∞:

```math
w=ℐ[𝖲],\qquadℐ[𝖲](\tau):=-\int_\tau^\infty U(\tau-s)𝖲(s)\,ds .\qquad(6.3)
```

Let 𝕎 be the Banach space of all w ∈ C([0,∞); X<sub>N</sub>) with (|·| is a norm on N<sub>0</sub>)

```math
\|w\|_{𝕎}:=\sup_{\tau\ge0}\Big(T^{N+\frac12}\|P_cw(\tau)\|_{H^N}+T^{\frac12}\big\||y|^NP_cw(\tau)\big\|_{L^2}+T^\kappa|P_0w(\tau)|\Big)<\infty .\qquad(6.4)
```

### 6.2 The operator ℐ

**Lemma 6.1.** *Let 𝖲 ∈ C([0,∞); X<sub>N</sub>) be a sum 𝖲 = 𝖲<sub>a</sub>+𝖲<sub>b</sub> such that for all τ ≥ 0*

```math
\Big(\int_\tau^\infty\|\varrho^{-1}𝖲_a\|_{H^N}^2ds\Big)^{\frac12}\le BT^{-N-\frac12},\quad\|𝖲_b(\tau)\|_{H^N}\le BT^{-N-\frac32},\quad\||y|^N𝖲(\tau)\|_{L^2}\le BT^{-2},\quad|P_0𝖲(\tau)|\le BT^{-N-1}.\qquad(6.5)
```

*Then ℐ[𝖲] ∈ 𝕎 is well defined, ‖ℐ[𝖲]‖<sub>𝕎</sub> ≤ CB, and w = ℐ[𝖲] solves ∂<sub>τ</sub> w = Aw+𝖲 (in the integrated form). It is the only solution in 𝕎.*

*Proof.* *The part in N<sub>0</sub>.* On N<sub>0</sub> U is a polynomial of degree ≤ 3, so $`|P_0ℐ[𝖲](\tau)|\le CB\int_\tau^\infty\langle s-\tau\rangle^3\langle s\rangle^{-N-1}ds\le CBT^{3-N}\le CBT^{-\kappa}`$, because N ≥ 7.

*The norm in H<sup>N</sup>.* By the Cauchy–Schwarz inequality on the intervals 2<sup>j</sup> T ≤ ⟨s⟩ ≤ 2<sup>j+1</sup> T, j ≥ 0, the first condition in (6.5) implies $`\int_\tau^\infty\|\varrho^{-1}𝖲_a\|_{H^N}ds\le CBT^{-N}`$; so all integrals in this proof converge absolutely in H<sup>N</sup>. For 0 ≤ τ ≤ τ<sub>1</sub> ≤ ∞ let $`v^{\tau_1}(\tau):=-\int_\tau^{\tau_1}U(\tau-s)P_c𝖲(s)ds`$. By (2.8), applied to 𝖲<sub>a</sub> 1<sub>{s\<τ<sub>1</sub>}</sub>, and by Lemma 1.6,

```math
\|v^{\tau_1}(\tau)\|_{H^N}\le CBT^{-N-\frac12}+C\int_\tau^\infty B\langle s\rangle^{-N-\frac32}ds\le CBT^{-N-\frac12}.\qquad(6.6)
```

The same estimate for the integral from τ<sub>1</sub> to ∞ shows that $`v^{\tau_1}\to v^\infty=P_cℐ[𝖲]`$ in H<sup>N</sup>, uniformly in τ ≤ τ<sub>1</sub>, i.e. $`\sup_{\tau\le\tau_1}\|v^{\tau_1}(\tau)-v^\infty(\tau)\|_{H^N}\to0`$.

*An interpolation inequality.* For v ∈ X<sub>N</sub>

```math
\||y|^{N-1}\nabla v\|_{L^2}\le C\||y|^Nv\|_{L^2}^{1-\frac1N}\|\nabla^Nv\|_{L^2}^{\frac1N}.\qquad(6.7)
```

Indeed $`\|v\|_{L^2(|y|\le1)}\le C(\|\nabla^Nv\|_{L^2(|y|\le2)}+\|v\|_{L^2(1\le|y|\le2)})`$ (by compactness: a polynomial which vanishes on 1 ≤ |y| ≤ 2 is 0), so $`\|v\|_{L^2}\le C(\|\nabla^Nv\|_{L^2}+\||y|^Nv\|_{L^2})`$, and (3.1) gives $`\||y|^{N-1}\nabla v\|_{L^2}\le C(\|\nabla^Nv\|_{L^2}+\||y|^Nv\|_{L^2})`$. Apply this to v(μ·): $`\||y|^{N-1}\nabla v\|_{L^2}\le C(\mu^{2N-2}\|\nabla^Nv\|_{L^2}+\mu^{-2}\||y|^Nv\|_{L^2})`$ for all μ > 0, and choose $`\mu^{2N}=\||y|^Nv\|_{L^2}/\|\nabla^Nv\|_{L^2}`$.

*The weighted norm.* U is a strongly continuous group on X<sub>N</sub> (for U<sub>0</sub> use $`ye^{i\tau\Delta}=e^{i\tau\Delta}(y-2i\tau\nabla)`$; 𝖵 is bounded on X<sub>N</sub>). Let τ<sub>1</sub> < ∞, v := v<sup>τ<sub>1</sub></sup>, G := P<sub>c</sub> 𝖲. Then v ∈ C([0,τ<sub>1</sub>]; X<sub>N</sub>), ∂<sub>τ</sub> v = Av+G, v(τ<sub>1</sub>) = 0. Let $`Y(\tau):=\||y|^Nv(\tau)\|_{L^2}`$. As $`\mathrm{Re}\int𝗐\bar v\,i\Delta v=-\mathrm{Re}\,i\int\bar v\,\nabla𝗐\cdot\nabla v`$ for a real weight 𝗐, we get with 𝗐 = |y|<sup>2N</sup> almost everywhere

```math
|Y'|\le C\||y|^{N-1}\nabla v\|_{L^2}+\||y|^N𝖵v\|_{L^2}+\||y|^NG\|_{L^2}\le C\big(Y^{1-\frac1N}\|v\|_{H^N}^{\frac1N}+\|v\|_{L^2}+BT^{-2}\big);\qquad(6.8)
```

($`\||y|^NP_0𝖲\|_{L^2}\le C|P_0𝖲|`$). To justify (6.8), take first the weights $`𝗐_\epsilon=|y|^{2N}(1+\epsilon|y|^2)^{-1}`$, ϵ > 0. For them all integrals converge, because 𝗐<sub>ϵ</sub> ≤ ϵ<sup>−1</sup>|y|<sup>2N−2</sup> and |y|<sup>N−2</sup> Δv ∈ L<sup>2</sup>, and $`|\nabla𝗐_\epsilon|\le(2N+2)|y|^{-1}𝗐_\epsilon`$. Since $`v\in C([0,\tau_1];X_N)\cap C^1([0,\tau_1];X_{N-2})`$, the function (∫𝗐<sub>ϵ</sub>|v|<sup>2</sup>)<sup>1/2</sup> can be differentiated in τ where it is not 0, and its increment over any interval is at most the integral of the right side of (6.8) (with Y itself, which is finite and continuous), with constants that do not depend on ϵ; let ϵ → 0. In particular Y is Lipschitz continuous. Let $`M:=\sup_{\tau\le\tau_1}T^{\frac12}Y(\tau)<\infty`$. By (6.6) the right side is $`\le C(M^{1-\frac1N}B^{\frac1N}+B)T^{-\frac32}`$, because $`-\frac12(1-\frac1N)-\frac1N(N+\frac12)=-\frac32`$. Integrate from τ to τ<sub>1</sub>: $`M\le C(M^{1-\frac1N}B^{\frac1N}+B)`$, so M ≤ C′B with C′ independent of τ<sub>1</sub>.

*The limit τ<sub>1</sub> → ∞.* For τ<sub>1</sub> < τ<sub>2</sub> the function v<sup>τ<sub>2</sub></sup>−v<sup>τ<sub>1</sub></sup> is on [0,τ<sub>1</sub>] the solution of ∂<sub>τ</sub> v = Av with the value v<sup>τ<sub>2</sub></sup>(τ<sub>1</sub>) at τ<sub>1</sub>. Let T<sub>1</sub> = ⟨τ<sub>1</sub>⟩. Its H<sup>N</sup>-norm is ≤ CBT<sub>1</sub><sup>−N−1/2</sup> by Lemma 1.6, and $`Y(\tau_1)\le C'BT_1^{-\frac12}`$. By (6.8) with G = 0, M<sub>1</sub> := sup<sub>τ≤τ<sub>1</sub></sub> Y satisfies $`M_1\le C'BT_1^{-\frac12}+CT_1\big(M_1^{1-\frac1N}(BT_1^{-N-\frac12})^{\frac1N}+BT_1^{-N-\frac12}\big)\le CBT_1^{-\frac12}+CM_1^{1-\frac1N}(BT_1^{-\frac12})^{\frac1N}`$, so $`M_1\le CBT_1^{-\frac12}\to0`$. So v<sup>τ<sub>1</sub></sup> → v<sup>∞</sup> in X<sub>N</sub>, locally uniformly in τ; v<sup>∞</sup> ∈ C([0,∞); X<sub>N</sub>), $`\||y|^Nv^\infty(\tau)\|_{L^2}\le C'BT^{-\frac12}`$, and ℐ[𝖲] = v<sup>∞</sup>+P<sub>0</sub>ℐ[𝖲] solves the equation.

*Uniqueness.* Let w ∈ 𝕎, ∂<sub>τ</sub> w = Aw. Then $`\|P_cw(\tau)\|_{H^N}\le C\|P_cw(\tau_1)\|_{H^N}\to0`$ and $`|P_0w(\tau)|\le C\langle\tau_1-\tau\rangle^3T_1^{-\kappa}\to0`$ for τ<sub>1</sub> → ∞, since κ > 3. □

### 6.3 Estimates for the source terms

Let $`\gamma:=\|g\|_{X_N}+\|z\|_{𝒵}+\|w\|_{𝕎}`$, where now g ∈ 𝔽<sub>N</sub>, z ∈ 𝒵 and w ∈ 𝕎 are arbitrary, with γ ≤ 1. Put w<sub>c</sub> := P<sub>c</sub> w, n := P<sub>0</sub>w, and define 𝖲<sub>1</sub> = i𝖵ζ<sub>r</sub>, $`𝖲_2=iQ(2|\eta_2|^2+\eta_2^2)`$, $`𝖲_3=i(|\eta_3|^2\eta_3-|\zeta|^2\zeta)`$ with

```math
\eta_2:=U(\tau)𝒲g+\zeta_r+w_c+n,\qquad\eta_3:=\zeta+\varpi+w_c+n\qquad(6.9)
```

(if z = z[g], then η<sub>2</sub> = η<sub>3</sub> = η). We use the following estimates, which are homogeneous in each of the functions g, z, w.

* *Global:* for u ∈ {ζ,ϖ,w<sub>c</sub>,n}: ‖u‖<sub>H<sup>N</sup></sub> ≤ Cγ, ‖u‖<sub>L<sup>∞</sup></sub> ≤ CγT<sup>−1</sup> (Lemma 5.3, (3.10), (6.4)); and $`\||y|^N\varpi\|_{L^2}+\||y|^Nw_c\|_{L^2}\le C\gamma`$.
* *Local:* $`\|\varrho u\|_{H^N}\le C\gamma T^{-N/2}`$ for u ∈ {ζ,ϖ,w<sub>c</sub>,n}. For ϖ, w<sub>c</sub>, n this follows from (3.10), (6.4) and κ ≥ N/2, for ζ from (5.5), because 𝗆<sub>λ</sub>(λy) ≤ √λ ⟨y⟩, so that $`|\nabla^b\zeta|\le C\gamma\lambda^{N/2}\langle y\rangle^{2N}`$ for b ≤ N−2, and for b = N−1, N up to R<sub>b</sub>.
* *Local, for η<sub>2</sub>:*

```math
\|\varrho\eta_2(\tau)\|_{H^{N-2}}\le C\gamma T^{-\kappa},\qquad\Big(\int_\tau^\infty\|\varrho\eta_2\|_{H^N}^2ds\Big)^{1/2}\le C\gamma T^{-N/2}.\qquad(6.10)
```

For U𝒲g this is (3.7); for ζ<sub>r</sub> use Lemma 5.4; for w<sub>c</sub>, n use (6.4) and κ−½ = N/2.

**Lemma 6.2.** *𝖲 = 𝖲<sub>1</sub>+𝖲<sub>2</sub>+𝖲<sub>3</sub> satisfies the assumptions of Lemma 6.1 with B = Cγ<sup>2</sup>.*

*Proof.* *(1) 𝖲<sub>1</sub>* belongs to 𝖲<sub>a</sub>: $`\|\varrho^{-1}𝖲_1\|_{H^N}\le C\|\varrho\zeta_r\|_{H^N}\le C\gamma^3T^{-N-1}`$.

*(2) 𝖲<sub>2</sub>* belongs to 𝖲<sub>a</sub>. As Qϱ<sup>−3</sup> is bounded with all derivatives and H<sup>N−2</sup> ⊂ L<sup>∞</sup>, $`\|\varrho^{-1}𝖲_2\|_{H^N}\le C\|(\varrho\eta_2)(\varrho\eta_2)\|_{H^N}\le C\|\varrho\eta_2\|_{H^{N-2}}\|\varrho\eta_2\|_{H^N}`$ (the same with η̄<sub>2</sub>). By (6.10) its norm in L<sup>2</sup>((τ,∞)) is $`\le C\gamma^2T^{-\kappa-\frac N2}=C\gamma^2T^{-N-\frac12}`$.

*(3) The terms of 𝖲<sub>3</sub> that contain n* belong to 𝖲<sub>a</sub>. Let 𝗎 = n u<sub>1</sub>u<sub>2</sub>, u<sub>i</sub> ∈ {ζ,ϖ,w<sub>c</sub>,n} (complex conjugates play no role). The elements of N<sub>0</sub> are O(e<sup>−|y|/2</sup>) with their derivatives, so ϱ<sup>−3</sup>n is bounded with its derivatives by C|n|, and $`\|\varrho^{-1}𝗎\|_{H^N}\le C|n|\,\|\varrho u_1\|_{H^N}\|\varrho u_2\|_{H^N}\le C\gamma^3T^{-\kappa-N}`$, with L<sup>2</sup>((τ,∞))-norm ≤ Cγ<sup>3</sup>T<sup>−3N/2</sup>, and 3N/2 ≥ N+½.

*(4) The terms with w<sub>c</sub> and without n* belong to 𝖲<sub>b</sub>. For u<sub>1</sub>, u<sub>2</sub> ∈ {ζ,ϖ,w<sub>c</sub>}

```math
\|w_cu_1u_2\|_{H^N}\le C\big(\|w_c\|_{H^N}\|u_1\|_{L^\infty}\|u_2\|_{L^\infty}+\|w_c\|_{L^\infty}(\|u_1\|_{H^N}\|u_2\|_{L^\infty}+\|u_1\|_{L^\infty}\|u_2\|_{H^N})\big)\le C\gamma^3T^{-N-\frac12-1}.
```

*(5) The other terms*, ϖζ<sup>2</sup>, ϖ<sup>2</sup>ζ, ϖ<sup>3</sup> (with complex conjugates in some places), belong to 𝖲<sub>b</sub>; we show that their H<sup>N</sup>-norms are ≤ Cγ<sup>3</sup>T<sup>−N−2</sup>. For τ ≤ 1 this is clear. Let τ ≥ 1, so λ ≤ ½ and $`\frac12\lambda^{-1/2}\le\sqrt\tau\le\lambda^{-1/2}`$. First, $`\|\varpi^3\|_{H^N}\le C\|\varpi\|_{H^N}^3\le C\gamma^3\lambda^{3N/2}`$, and 3N/2 ≥ N+2. For the other two let b<sub>1</sub>+b<sub>2</sub>+b<sub>3</sub> = b ≤ N. By (5.5), with x = λy,

```math
|\nabla^c\zeta|\le C\gamma\lambda^{N/2}+R_c\quad(|y|\le\sqrt\tau),\qquad|\nabla^c\zeta|\le C\gamma\lambda\,𝗆^{N-2+c}\langle x\rangle^{2}+R_c,\quad𝗆\le C\min(1,|x|)\quad(|y|\ge\sqrt\tau),\qquad(6.11)
```

where R<sub>c</sub> = 0 and the factor ⟨x⟩<sup>2</sup> is absent for c ≤ N−2, and $`\|R_c\|_{L^2}\le C\gamma\lambda^{N-1}`$.

*$`\nabla^{b_1}\varpi\nabla^{b_2}\zeta\nabla^{b_3}\zeta`$, b<sub>2</sub> ≥ b<sub>3</sub>.* If b<sub>2</sub> ≥ N−1, then b<sub>1</sub>, b<sub>3</sub> ≤ 1, and the term with R<sub>b<sub>2</sub></sub> is $`\le\|\nabla^{b_1}\varpi\|_{L^\infty}\|\nabla^{b_3}\zeta\|_{L^\infty}\|R_{b_2}\|_{L^2}\le C\gamma^3\lambda^{\frac N2+1+N-1}`$ in L<sup>2</sup>. The other parts: over |y| ≤ √τ the L<sup>2</sup>-norm is $`\le C\gamma^2\lambda^N\|\varpi\|_{H^N}\le C\gamma^3\lambda^{3N/2}`$. Over |y| ≥ √τ we use (3.11), $`\||y|^{N-b_1}\nabla^{b_1}\varpi\|_{L^2(|y|\ge\sqrt\tau)}\le C\gamma\lambda^{b_1}`$, and

```math
|y|^{-(N-b_1)}|\nabla^{b_2}\zeta\nabla^{b_3}\zeta|\le C\gamma^2\lambda^{N-b_1}|x|^{-(N-b_1)}\cdot\lambda^2\,𝗆^{2N-4+b_2+b_3}\langle x\rangle^2\le C\gamma^2\lambda^{N-b_1+2},
```

since the exponent $`2N-4+b_2+b_3-N+b_1`$ is ≥ 0, and for |x| ≥ 1 the factor ⟨x⟩<sup>2</sup> occurs only if b<sub>1</sub> ≤ 1. So the L<sup>2</sup>-norm is ≤ Cγ<sup>3</sup>λ<sup>N+2</sup>.

*$`\nabla^{b_1}\varpi\nabla^{b_2}\varpi\nabla^{b_3}\zeta`$, b<sub>1</sub> ≥ b<sub>2</sub>.* So b<sub>2</sub> ≤ N/2 and $`\|\nabla^{b_2}\varpi\|_{L^\infty}\le C\|\varpi\|_{H^N}\le C\gamma\lambda^{N/2}`$. The term with R<sub>b<sub>3</sub></sub> (b<sub>3</sub> ≥ N−1, b<sub>1</sub> ≤ 1) is ≤ Cγ<sup>3</sup>λ<sup>N+N−1</sup>. The other part is over |y| ≤ √τ $`\le C\gamma\lambda^{N/2}\|\varpi\|_{H^N}^2\le C\gamma^3\lambda^{3N/2}`$, and over |y| ≥ √τ

```math
\le C\gamma\lambda^{b_1}\cdot C\gamma\lambda^{N/2}\cdot\sup_{|x|\ge\frac12\sqrt\lambda}C\gamma\lambda^{N-b_1}|x|^{-(N-b_1)}\lambda\,𝗆^{N-2+b_3}\langle x\rangle^2\le C\gamma^3\lambda^{\frac{3N}2+1}\sup_{|x|\ge\frac12\sqrt\lambda}\big(1+|x|^{b_1+b_3-2}\big)\le C\gamma^3\lambda^{\frac{3N}2} .
```

*(6) The weighted norm.* $`\||y|^N𝖲_1\|_{L^2}+\||y|^N𝖲_2\|_{L^2}\le C\|\varrho\zeta_r\|_{L^2}+C\|\varrho\eta_2\|_{H^{N-2}}^2\le C\gamma^2T^{-N-1}`$, and the terms in (3) are ≤ Cγ<sup>3</sup>T<sup>−κ−N</sup> in 𝔼′. Every other term of 𝖲<sub>3</sub> contains a factor ϖ or w<sub>c</sub>. Put the weight on this factor and estimate the two other ones in L<sup>∞</sup>: $`\||y|^N𝖲_3\|_{L^2}\le C\gamma^3T^{-2}`$.

*(7) The part in N<sub>0</sub>.* $`|P_0𝖲|\le C\|e^{-|y|/2}𝖲\|_{L^1}`$ by (1.12). So $`|P_0𝖲_1|\le C\|\varrho\zeta_r\|_{L^2}\le C\gamma^3T^{-N-1}`$, $`|P_0𝖲_2|\le C\|\varrho\eta_2\|_{H^{N-2}}^2\le C\gamma^2T^{-2\kappa}=C\gamma^2T^{-N-1}`$, and, by the local bounds, $`|P_0𝖲_3|\le C\gamma^3T^{-3N/2}\le C\gamma^3T^{-N-1}`$. □

### 6.4 Solution

**Proposition 6.3.** *There are γ<sub>0</sub>, γ<sub>1</sub>, C > 0 such that for every g ∈ 𝔽<sub>N</sub> with ‖g‖<sub>X<sub>N</sub></sub> < γ<sub>0</sub> the equation (6.2), (6.3), with z = z[g], has exactly one solution w = w[g] ∈ 𝕎 with ‖w‖<sub>𝕎</sub> < γ<sub>1</sub>. The map g ↦ w[g] ∈ 𝕎 is real-analytic, and $`\|w[g]\|_{𝕎}\le C\|g\|_{X_N}^2`$. The function η[g] := ζ+ϖ+w is in C([0,∞); X<sub>N</sub>), solves (1.3), and*

```math
\|\eta(\tau)\|_{H^N}\le C\|g\|_{X_N},\qquad\|\eta(\tau)\|_{L^\infty}\le CT^{-1}\|g\|_{X_N},\qquad\|\varrho\eta(\tau)\|_{H^{N-2}}\le CT^{-\kappa}\|g\|_{X_N}.\qquad(6.12)
```

*Proof.* Insert (6.9) and expand: since ζ, ϖ, w<sub>c</sub>, n are linear and ζ<sub>r</sub> is trilinear in z, 𝖲 = 𝖲[g,z,w] is a finite sum of real-multilinear expressions of degrees between 2 and 6 in (g,z,w). The estimates in the proof of Lemma 6.2 hold for each of these expressions, with the product of the norms of its arguments in place of the power of γ, since they were obtained factor by factor. So by Lemma 6.1 ℐ∘𝖲: 𝔽<sub>N</sub>×𝒵×𝕎 → 𝕎 is a continuous polynomial map without terms of degree 0 and 1. (𝖲 ∈ C([0,∞); X<sub>N</sub>), because ζ, ζ<sub>r</sub>, ϖ, w are in this space, and X<sub>N</sub> is an algebra; for ζ, ζ<sub>r</sub> use (5.3), z, z<sub>r</sub>[z] ∈ C([−1,0]; X<sub>N</sub>), and that dilations and multiplications by e<sup>is|y|<sup>2</sup></sup> are strongly continuous in X<sub>N</sub>; for ϖ = U(τ)𝒲g−U<sub>0</sub>(τ)g note that g, 𝒲g ∈ X<sub>N</sub> and that U, U<sub>0</sub> are strongly continuous groups on X<sub>N</sub>.) By Lemma 5.2 g ↦ z[g] ∈ 𝒵 is real-analytic near 0, $`\|z[g]\|_{𝒵}\le C\|g\|_{X_N}`$. So the equation w = ℐ[𝖲[g,z[g],w]] has, for small g, exactly one small solution, and it depends real-analytically on g (contraction principle and implicit function theorem). $`\|w\|_{𝕎}\le C(\|g\|_{X_N}+\|w\|_{𝕎})^2`$ gives the quadratic bound. By Section 6.1 η solves (1.3), and (6.12) follows from the global estimates and (6.10). □

---

## 7. Proof of Theorems A and B

### 7.1 Theorem A

For g ∈ 𝔽<sub>N</sub>, ‖g‖<sub>X<sub>N</sub></sub> < γ<sub>0</sub>, let η[g] be the function of Proposition 6.3 and

```math
𝔉(g):=\eta[g](0)=𝒲g+\zeta_r(0)+w[g](0)\in X_N .\qquad(7.1)
```

𝔉 is real-analytic, because $`z\mapsto\zeta_r(0)=\zeta[z_r[z]](0)\in X_N`$ is a continuous polynomial map on 𝒵, w ↦ w(0) is continuous on 𝕎, and by Lemma 5.2 and Proposition 6.3. Moreover $`\|𝔉(g)-𝒲g\|_{X_N}\le C\|g\|_{X_N}^2`$. By Proposition 4.3 𝒲: 𝔽<sub>N</sub> → Y<sub>0</sub> is an isomorphism with inverse Ω. For f ∈ B<sub>r</sub> ⊂ Y<sub>0</sub>, r small, put

```math
\Psi(f):=𝔉(\Omega f)-f ,\qquad\text{so}\quad\|\Psi(f)\|_{X_N}\le C\|f\|_{X_N}^2.\qquad(7.2)
```

*Part 1.* Let g = Ωf, η = η[g]. Then $`v=e^{i\tau}(Q+\eta)\in C([0,\infty);X_N)`$ solves (0.1), v(0) = Q+f+Ψ(f), and (0.7) is (6.12). It is the solution with these data, since solutions in C([0,τ<sub>0</sub>]; H<sup>2</sup>) are unique.

*Part 2.* By (5.4) $`e^{-i\tau}\big(v-e^{i\tau}Q-e^{i\tau\Delta}g\big)=\eta-U_0(\tau)g=\zeta_r+\varpi+w`$. By (3.10) and (6.4) $`\|\varpi\|_{H^N}+\|w\|_{H^N}\to0`$. In the proof of Lemma 5.3 we saw that $`\|\zeta[z'](\tau)\|_{H^N}\le C\|z'(-\lambda)\|_{X_N}`$; for $`z'=z_r[z]\in C([-1,0];X_N)`$, z′(0) = 0, this tends to 0 as τ → ∞.

*Part 3.* Let X<sub>N</sub> = Y<sub>0</sub>⊕Z<sub>0</sub>, and let π be the projection onto Y<sub>0</sub> along Z<sub>0</sub>; it is bounded, because Y<sub>0</sub> is closed and dim Z<sub>0</sub> < ∞. The map β(f) := f+πΨ(f) from B<sub>r</sub> to Y<sub>0</sub> is real-analytic and Dβ(0) = 1. If r is small, it is a real-analytic diffeomorphism of B<sub>r</sub> onto an open neighbourhood U of 0 in Y<sub>0</sub>. Put $`G:=(1-\pi)\Psi\circ\beta^{-1}:U\to Z_0`$. Then

```math
ℳ_0=\{Q+\beta(f)+(1-\pi)\Psi(f):f\in B_r\}=\{Q+f'+G(f'):f'\in U\},\qquad G(0)=0,\ DG(0)=0 .
```

ℳ<sub>0</sub> is the graph of G in the open subset {Q+f′+𝗓: f′ ∈ U,𝗓 ∈ Z<sub>0</sub>} of X<sub>N</sub>. So the condition in the definition of a submanifold (Section 0.2) holds at Q, and at another point Q+f<sub>0</sub>+G(f<sub>0</sub>) with the map f′ ↦ G(f<sub>0</sub>+f′)−G(f<sub>0</sub>). The codimension is dim Z<sub>0</sub> = N(N−1)+8 by Proposition 4.3.

*Part 4.* Let ε<sub>1</sub> := γ<sub>1</sub>, the number in Proposition 6.3; r is so small that ‖Ωf‖<sub>X<sub>N</sub></sub> < γ<sub>0</sub> for f ∈ B<sub>r</sub>. If f ∈ B<sub>r</sub>, then the solution in part 1 has the stated form with g = Ωf and w = w[g]. Conversely, let g ∈ Ω(B<sub>r</sub>), and let v ∈ C([0,∞); X<sub>N</sub>) be a solution of (0.1) such that w := e<sup>−iτ</sup> v − Q − ζ − ϖ satisfies ‖w‖<sub>𝕎</sub> < ε<sub>1</sub>, where ζ, ϖ belong to g and z = z[g]. By Section 6.1 w solves (6.2). By Lemma 6.2 and Lemma 6.1 ℐ[𝖲] ∈ 𝕎 solves the same linear equation with the same 𝖲; so w = ℐ[𝖲] by the uniqueness statement in Lemma 6.1, and w = w[g] by Proposition 6.3. So v(0) = Q+𝔉(g) = Q+f+Ψ(f) with f = 𝒲g ∈ B<sub>r</sub>, and v is the solution in part 1 that belongs to f. □

### 7.2 Theorem B

*The manifold and the solution.* 𝒞 is an isomorphism of X<sub>N</sub> and 𝒞Q = S(−1). So ℳ = 𝒞ℳ<sub>0</sub> is a real-analytic submanifold of codimension N(N−1)+8 which contains S(−1), with the tangent space 𝒞Y<sub>0</sub> there. Let u<sub>0</sub> = 𝒞(Q+f+Ψ(f)), f ∈ B<sub>r</sub>, g = Ωf, let v be the solution of Theorem A and u the function (0.4). By Section 0.1 u solves (0.1) on [−1,0), u(−1) = u<sub>0</sub>. Dilations and multiplications with e<sup>is|x|<sup>2</sup></sup> are strongly continuous in X<sub>N</sub>, so u ∈ C([−1,0); X<sub>N</sub>). u is the only solution with u(−1) = u<sub>0</sub>. Moreover $`\|f\|_{X_N}\le C\|u_0-S(-1)\|_{X_N}`$, because $`𝒞^{-1}(u_0-S(-1))=f+\Psi(f)`$, ‖Ψ(f)‖ ≤ ½‖f‖ for small r. Let γ = ‖f‖<sub>X<sub>N</sub></sub> and z = z[g], z<sup>\*</sup> = z(0) = 𝔗g. By (0.4) and (5.3), with λ = |t|, τ = λ<sup>−1</sup>−1,

```math
u(t,x)-S(t,x)-z(t,x)=\big(𝒬_\lambda(\varpi+w)(\tau)\big)(x),\qquad(𝒬_\lambda h)(x):=e^{i+i\tau}\lambda^{-1}e^{-i|x|^2/(4\lambda)}h(x/\lambda) .\qquad(7.3)
```

*Part 1.* We show $`\|𝒬_\lambda(\varpi+w)\|_{X_{N/2-1}}\le C\gamma\lambda`$. For λ ≥ ½ this is clear from (6.4) and (3.10), because the operators 𝒬<sub>λ</sub>, ½ ≤ λ ≤ 1, are uniformly bounded in X<sub>N</sub>. Let λ ≤ ½ and a+b ≤ N/2−1. As $`|\nabla^ce^{-i\lambda|y|^2/4}|\le C(\lambda|y|+\sqrt\lambda)^c`$,

```math
\||x|^a\nabla^b𝒬_\lambda h\|_{L^2}\le C\lambda^{a-b}\sum_{b'\le b}\Big(\lambda^{\frac{b-b'}2}\||y|^a\nabla^{b'}h\|_{L^2}+\lambda^{b-b'}\||y|^{a+b-b'}\nabla^{b'}h\|_{L^2}\Big).\qquad(7.4)
```

(i) h = ϖ1<sub>{|y|≤√τ}</sub> (that is, the norms on the right side of (7.4) are taken over |y| ≤ √τ). As |y| ≤ λ<sup>−1/2</sup> and $`\|\varpi\|_{H^N}\le C\gamma\lambda^{N/2}`$, both terms in (7.4) are $`\le C\gamma\lambda^{\frac{a-b-b'+N}2}\le C\gamma\lambda^{\frac N2-b}\le C\gamma\lambda`$.

(ii) h = ϖ1<sub>{|y|≥√τ}</sub>. By (3.11) $`\||y|^p\nabla^{b'}\varpi\|_{L^2(|y|\ge\sqrt\tau)}\le C\gamma\lambda^{\frac{N-b'-p}2+b'}`$ for p ≤ N−b′. With p = a and with p = a+b−b′ both terms in (7.4) are $`\le C\gamma\lambda^{\frac{N+a-b}2}\le C\gamma\lambda`$.

(iii) h = P<sub>c</sub> w. For μ = T<sup>1/2</sup> the function h<sub>μ</sub> := h(μ·) satisfies $`\|\nabla^Nh_\mu\|_{L^2}=\mu^{N-1}\|\nabla^Nh\|_{L^2}`$, $`\||y|^Nh_\mu\|_{L^2}=\mu^{-N-1}\||y|^Nh\|_{L^2}`$, $`\|h_\mu\|_{L^2}=\mu^{-1}\|h\|_{L^2}`$; so (6.4) gives $`\|h_\mu\|_{X_N}\le C\gamma T^{-\frac N2-1}`$, and (3.1) for h<sub>μ</sub> gives $`\||y|^p\nabla^{b'}h\|_{L^2}\le C\gamma T^{\frac{p-b'-N-1}2}`$ for p+b′ ≤ N. So both terms in (7.4) are $`\le C\gamma\lambda^{\frac{N+1+a-b}2}\le C\gamma\lambda`$.

(iv) h = P<sub>0</sub>w: $`\||y|^p\nabla^{b'}h\|_{L^2}\le C\gamma\lambda^\kappa`$, and (7.4) is $`\le C\gamma\lambda^{a-b+\kappa}\le C\gamma\lambda^{3/2}`$.

This proves (0.8). By Lemma 5.2 ‖z(t)‖<sub>X<sub>N</sub></sub> ≤ Cγ and z(t) → z<sup>\*</sup> in X<sub>N</sub>; so $`\|u(t)-S(t)\|_{X_{N/2-1}}\le C\gamma\le C\|u_0-S(-1)\|_{X_N}`$ and u(t)−S(t) → z<sup>\*</sup> in X<sub>N/2−1</sub>.

*Part 2.* $`|\nabla S(t,x)|=\lambda^{-2}\big|\nabla Q(y)-\frac{i\lambda}2yQ(y)\big|`$, y = x/λ, and Q is real; so $`\lambda^2\|\nabla S(t)\|_{L^2}^2=\|\nabla Q\|_{L^2}^2+\frac{\lambda^2}4\|yQ\|_{L^2}^2`$, and $`\big|\lambda\|\nabla S(t)\|_{L^2}-\|\nabla Q\|_{L^2}\big|\le C\lambda^2`$. By part 1 $`\lambda\|\nabla(u-S)(t)\|_{L^2}\le C\lambda`$.

*Part 3.* Let φ be a bounded continuous function. By part 1 u = S + z<sup>\*</sup> + o(1) in L<sup>2</sup>, and $`\|S(t)\|_{L^2}=\|Q\|_{L^2}`$; so |u|<sup>2</sup>−|S+z<sup>\*</sup>|<sup>2</sup> → 0 in L<sup>1</sup>. We have $`\int|S(t)|^2\varphi\,dx=\int Q(y)^2\varphi(\lambda y)dy\to\|Q\|_{L^2}^2\varphi(0)`$, and $`\int S\overline{z^*}\varphi\,dx\to0`$, because $`\int|S\overline{z^*}|\le\|Q\|_{L^2}\|z^*\|_{L^2(|x|<\sqrt\lambda)}+\|Q\|_{L^2(|y|>\lambda^{-1/2})}\|z^*\|_{L^2}`$.

*Part 4.* f ↦ z<sup>\*</sup> = 𝔗Ωf is the composition of the isomorphisms Ω: Y<sub>0</sub> → 𝔽<sub>N</sub> (Proposition 4.3) and 𝔗: 𝔽<sub>N</sub> → 𝒫<sub>N</sub> (Section 5.2). □

---

## 8. What is new, what is not, and what is not proved

Statements about novelty describe our knowledge of the literature at the end of December 2026. They are not part of the theorems.

### 8.1 What is not proved

* **Codimension one.** It is conjectured that there is a manifold of codimension one of initial data whose solutions blow up like S ([KS, Conjecture 1.2] for d = 1, where it is attributed to G. Perelman; compare [MRS, p. 3]). Whether the initial data of the Bourgain–Wang solutions form such a manifold is an open problem in [MMRS, Section 2.7]. Neither is proved here. The number N(N−1)+8 is exact for ℳ, but it depends on N, and ℳ is not the set of all data near S(−1) that lead to blow-up like S: for small real θ ≠ 0 the datum e<sup>iθ</sup> S(−1) is close to S(−1) and gives the solution e<sup>iθ</sup> S, but it is not in ℳ, because e<sup>iθ</sup> S(t) − S(t) has a constant norm in L<sup>2</sup> and tends weakly to 0, so it does not converge in L<sup>2</sup>. We fix all symmetry parameters and we require that the regular part z<sup>\*</sup> is flat at the blow-up point.
* **Phase rotations** can be added: *if θ<sub>0</sub> > 0 and r > 0 are small enough, then $`\bigcup_{|\theta|<\theta_0}e^{i\theta}ℳ`$ is a real-analytic submanifold of X<sub>N</sub> of codimension N(N−1)+7.* Proof: the map $`\Theta(\theta,f):=e^{i\theta}(Q+f+\Psi(f))-Q`$ on (−θ<sub>0</sub>,θ<sub>0</sub>)×B<sub>r</sub> is real-analytic, Θ(0,0) = 0, and its derivative at (0,0) is (a,f) ↦ iaQ+f. This is an isomorphism of ℝ×Y<sub>0</sub> onto Y<sub>1</sub> := ℝ iQ⊕Y<sub>0</sub>; the sum is direct, since P<sub>0</sub>(iQ) = iQ ≠ 0 and P<sub>0</sub> = 0 on Y<sub>0</sub>. Let π<sub>1</sub> be the projection onto Y<sub>1</sub> along a complement Z<sub>1</sub>. By the inverse function theorem π<sub>1</sub>Θ is, for small θ<sub>0</sub>, r, a real-analytic diffeomorphism onto an open neighbourhood of 0 in Y<sub>1</sub>, and the set of all Q+Θ(θ,f) is the graph over it of the real-analytic map (1−π<sub>1</sub>)Θ∘(π<sub>1</sub>Θ)<sup>−1</sup> with values in Z<sub>1</sub>. Finally 𝒞 commutes with e<sup>iθ</sup>. The solution with the datum e<sup>iθ</sup> u<sub>0</sub>, u<sub>0</sub> ∈ ℳ, is e<sup>iθ</sup> u, so Theorem B holds for it with e<sup>iθ</sup> S, e<sup>iθ</sup> z, e<sup>iθ</sup> z<sup>\*</sup>.
* **Uniqueness** is proved in the class of Theorem A, part 4, and not in a larger class such as "u−S → z<sup>\*</sup> in L<sup>2</sup>". The correction G(f) is unique under the condition that the datum lies in ℳ<sub>0</sub>.
* **Non-flat regular parts**, the optimal space, and the smallest possible N are not treated. N is even because H<sup>m</sup>-estimates for the linearised flow are reduced to powers of A (Lemma 2.3), and because the parity argument in Lemma 3.1 needs that N−1 is odd. N ≥ 8 is used in the proof of Lemma 6.1 (3−N ≤ −κ and κ > 3).
* **Dimension d ≥ 3** is not treated. There the nonlinearity |u|<sup>4/d</sup> u is not a polynomial in u, ū.

### 8.2 Relation to the literature

**The solutions of Bourgain and Wang.** [BW] treats d = 1, 2. (For d = 1, theorems that correspond to Theorems A and B are proved in the separate note [S1]; it is not used here.) Theorem 1′ (p. 200) says: given A there is A<sub>1</sub> such that for every ϕ ∈ 𝒫<sub>A<sub>1</sub></sub> the equation $`iu_t+\Delta u+|u|^{4/d}u=0`$ has a solution u = R̃+z<sub>ϕ</sub>+w on a time interval [−δ,0), where R̃ is the pseudo-conformal blow-up solution, z<sub>ϕ</sub> is the regular solution with z<sub>ϕ</sub>(0) = ϕ, and ‖w(t)‖<sub>X<sub>A</sub></sub> ≤ |t|<sup>A</sup> for |t| → 0. The remark on p. 209, (3.47), adds Lipschitz dependence on the final datum: $`\|w_\phi(t)-w_\psi(t)\|_{X_A}\le C|t|^A\|\phi-\psi\|_{X_{A_1}}`$. Here A<sub>1</sub> is "sufficiently large depending on A" (p. 209).

So the following is **not new** here: the existence of a blow-up solution of the type of S with prescribed flat regular part z<sup>\*</sup>, its Lipschitz dependence on z<sup>\*</sup>, and its uniqueness in suitable classes ([MRS, Theorem 1.1], [RSZ, Theorem 1.4]; [RSZ] assumes that z<sup>\*</sup> is small, names the order of flatness (for d = 2 all derivatives up to order 6 for existence and up to order 20 for uniqueness), and allows several blow-up points); for prescribed z<sup>\*</sup> as in [RSZ] also the weak convergence of |u|<sup>2</sup>dx in Theorem B, part 3 ([RSZ, Remark 1.5]) and, in the variables (τ,y), the existence of solutions that behave like a soliton plus a dispersive wave with a prescribed profile ([RSZ, Theorem 1.6]); the pseudo-conformal change of variables; the principle to solve from τ = ∞, and to use that the flatness of z<sup>\*</sup> at the blow-up point gives local decay in τ; the fact that the linearised flow grows only polynomially (M. Weinstein, for d = 2 with a theorem of M. K. Kwong [Kw]; see [BW, pp. 200–201 and Section 2]).

These are statements on the *final* datum z<sup>\*</sup>. In this sense one sometimes speaks of finite-codimensional stability: J. Krieger, E. Lenzmann and P. Raphaël [KLR, p. 4] speak of "the analysis of Bourgain and Wang [BW97] who proved some finite codimensional stability of the S(t) dynamics for the local (NLS) in space dimension d = 1, 2", and K. Nakanishi and W. Schlag [NS, p. 6] write that Bourgain and Wang "studied the conditional stability of the pseudo-conformal blowup on a submanifold of large codimension". These are informal descriptions. (The theorem of [KLR] with the title "Finite codimensional stability of the S(t) dynamics", Theorem 2, for a Hartree equation in ℝ<sup>4</sup> and radial functions, is again a statement on the final datum.) No manifold of initial data is stated or proved in [BW]; the authors expect a result on data in the last paragraph of their introduction (p. 201, quoted in Section 0.5). Theorem 1′ and (3.47) give a Lipschitz map from a ball of 𝒫<sub>A<sub>1</sub></sub> into the space X<sub>A</sub> of data at time −δ. Because of the loss A<sub>1</sub> > A one cannot conclude from this that the image is a submanifold, or a graph over a subspace of finite codimension, in one fixed space of initial data.

**New here (for d = 2):** there is no loss between the regular part and the initial data. Both are taken in the same space X<sub>N</sub> (the convergence u(t)−S(t) → z<sup>\*</sup> for t → 0<sup>−</sup> is proved in the weaker norm of X<sub>N/2−1</sub>, see (0.8)); the map z<sup>\*</sup> ↦ u(−1) is a real-analytic parametrisation, by a neighbourhood of 0 in 𝒫<sub>N</sub>, of a real-analytic submanifold ℳ of X<sub>N</sub>; and the codimension of ℳ is computed. Equivalently: for data S(−1)+𝒞f, f small in the explicit closed subspace Y<sub>0</sub> of finite codimension, there is one and only one correction in a fixed finite-dimensional space such that the corrected datum is in ℳ, and the correction is analytic in f and of second order. No symmetry of the data is assumed. We have not found such a statement for d = 2 in the literature.

**Data without flatness.** For d = 1, J. Krieger and W. Schlag [KS, Theorem 1.3] construct for every small radiation datum in a suitable subspace six real numbers and a symmetry transformation with five real parameters, all depending on the datum, such that the datum corrected with them leads to blow-up with the rate 1/(T−t). They call this "a version of a conjecture of Perelman, establishing the existence of a codimension one stable blow-up manifold in the measurable category" (abstract of the printed version). No flatness is needed, but the numbers are found with the Schauder–Tikhonov theorem; their uniqueness is not claimed, and the authors say that they cannot establish a Lipschitz continuous dependence on the datum (p. 5 of the printed version; p. 4 of arXiv version 1). We have not found an analogue of this theorem for d = 2. Y. Martel and I. Naumkin [MN, Theorem 1] construct for d = 1 solutions with $`|t|\,\|\partial_xu(t)\|_{L^2}\to\|Q'\|_{L^2}`$ and u(t)−S(t) → r<sub>\*</sub> in L<sup>2</sup>, where r<sub>\*</sub>(x) = |x| + iκ<sub>\*</sub> x<sup>2</sup> near the blow-up point with a real constant κ<sub>\*</sub>. So the regular part need not be flat at the blow-up point. This is an existence theorem for single profiles.

**Instability, and the conjecture on codimension one.** F. Merle, P. Raphaël and J. Szeftel [MRS, Theorem 1.2] prove for d = 2 and small radial z<sup>\*</sup> ∈ X<sub>A</sub> satisfying the flatness condition that the Bourgain–Wang solution lies on a continuous curve of data in Σ such that the solutions on one side are global and scatter, and those on the other side blow up in the log–log regime. (They call the extension to non-radial z<sup>\*</sup> "straightforward", p. 6, without giving a proof.) So a restriction of the data, as in Theorem B, is necessary. In the norm of X<sub>N</sub> this can be seen directly: for ϵ → 0<sup>+</sup> the data (1−ϵ)S(−1) tend to S(−1) in X<sub>N</sub>, but their L<sup>2</sup>-norm is smaller than ‖Q‖<sub>L<sup>2</sup></sub>, so that by the sharp Gagliardo–Nirenberg inequality (Section 9) and the conservation of mass and energy their solutions stay bounded in H<sup>1</sup> and exist for all times. The authors of [MRS] mention the conjecture that solutions with the pseudo-conformal blow-up speed "live on a codimension one manifold" (p. 3). Whether the set of initial data corresponding to the solutions of Bourgain and Wang is a manifold of codimension one is problem (1) in the list of open problems of [MMRS, Section 2.7]. For two other L<sup>2</sup>-critical equations manifolds of codimension one are known: [MMNR, Theorem 1.5] (critical gKdV equation: the data near Q whose solutions behave like a soliton plus a linear wave as t → ∞) and [KK, Theorem 1.3] (self-dual Chern–Simons–Schrödinger equation in the plane, equivariance index m ≥ 3, pseudo-conformal blow-up).

**Spectral facts.** Lemma 1.3 and Lemma 1.5 are well known (M. Weinstein; for d = 2 the kernel of L<sub>+</sub> was determined with a theorem of M. K. Kwong [Kw], see [CGNT, p. 11]; [CGNT, Lemma 2.1] gives a direct proof without it; for the generalised kernel see [CGNT, Section 2.1]). The content of Lemma 1.4 is essentially known:

* Z. Li [Li, Theorem 1.1] states for the mass-critical equation in dimensions 1 ≤ d ≤ 10 that zero is the only eigenvalue outside the essential spectrum, that there are no embedded eigenvalues, and that the edges ±1 are not resonances. His proof uses the Spectral Property, too, together with what he calls a linear Liouville argument. The corrections by multiples of Q<sub>1</sub> and Q in Step 4 of the proof of Lemma 1.4, the eight conditions which they produce, and the use of the virial identity for Λ are also in his proof ([Li, (3.7)–(3.9) and (3.12)–(3.17), pp. 11–12]). For d = 2 his Definition 3.1 requires of a resonance function f that ⟨x⟩<sup>−1/2−ϵ</sup> f ∈ L<sup>2</sup> for all ϵ > 0. A solution that tends to a non-zero constant at infinity does not satisfy this condition. Such solutions are excluded in case (ii) of Lemma 1.4, and this is needed in Proposition 2.2.
* That the positivity of the virial form excludes embedded eigenvalues is an observation of G. Perelman, see [MS, Theorem 1, p. 4].
* T. Kim [TK, Theorem 1.1] gives an analytic proof that there are no eigenvalues ±i(1+k<sup>2</sup>), k > 0, of A, for all energy-subcritical powers in all dimensions.

The proof of Lemma 1.4 given here is a direct one; it treats all ν and the edge at the same time. Its Step 1 (ν is real) is the argument of the lemma in [CGNT, p. 13].

**Linear theory.** The expansion of the resolvent at the edge of the continuous spectrum in dimension two, with its logarithm, is known: W. Schlag [Sch, Section 3] (following A. Jensen and G. Nenciu) for −Δ+V, and M. B. Erdoğan and W. R. Green [EG, Section 4] for the matrix operators that arise by linearisation at a ground state. [EG, Theorem 1.1] proves dispersive estimates L<sup>1</sup> → L<sup>∞</sup> for these operators under assumptions A1)–A5), which include the absence of embedded eigenvalues and the regularity of the edges; for the cubic equation these two assumptions are consequences of Lemma 1.4. The same theorem gives, with logarithmic weights, the faster decay |t|<sup>−1</sup>(log|t|)<sup>−2</sup> ([EG, (7)]); for −Δ+V and in weighted L<sup>2</sup>-spaces this effect of a regular edge was found by M. Murata (see [EG, p. 2]; his paper was not consulted). Lemma 3.2 rests on the same mechanism, for flat data. We do not use these estimates. S. Cuccagna and M. Tarulli [CT, Proposition 1.2, Lemmas 3.2 and 3.3] prove for the linearisation at a ground state in dimension two that the wave operators exist and are bounded in L<sup>p</sup>, 1 < p < ∞, and they prove local smoothing estimates with the weights ⟨x⟩<sup>−s</sup>, s > 1. Their hypotheses exclude the cubic equation: (H4) requires that the mass of the ground state increases strictly with the frequency, and (H7) requires a simple positive eigenvalue. The proofs in Section 2 are given in full, because we need exponential weights, bounds for all derivatives in k with the correct powers of k, and the real-linear structure. We have not found the results of Sections 3 and 4 in the literature (the behaviour of the wave operator on flat functions in the space X<sub>N</sub>, and the exact codimension of the image).

### 8.3 The Spectral Property for d = 2

Apart from the textbook facts in Section 9, Theorem 1.1 is the only result which is used in this note and not proved in it. It is a theorem from the literature [FMR]; a complete proof in which all computations have rigorous error bounds is given in the separate document [SP]. What we know about it is this.

* G. Fibich, F. Merle and P. Raphaël formulate the property for all dimensions ([FMR, p. 3], "Spectral Property") and prove it for d = 2, 3, 4 ([FMR, Theorem 2]); for d = 1 it was proved by F. Merle and P. Raphaël (Ann. of Math. 161 (2005), 157–222; see [FMR, p. 3]). The paper [FMR] is refereed. The proof reduces the property to the numbers of zeros of finitely many solutions of ordinary differential equations, which give the numbers of negative directions of the quadratic forms ([FMR, Propositions 1 and 3]), and to the signs of finitely many scalar products ([FMR, Lemmas 2 and 4]). Both are determined from numerical solutions. The authors call the proof "computer assisted" and write that they "reduce the check of this type of coercivity property to accessible and robust numerical results" (abstract). The accuracy is tested with symmetry relations between the computed numbers ([FMR, Section 2.3]); there are no rigorous enclosures of the errors.
* K. Yang, S. Roudenko and Y. Zhao [YRZ] computed some of these numbers again. They mention an unpublished erratum to [FMR] (their reference [12], "personal communication", which was not available to us) and write that the authors of [FMR] "were able to check it in dimensions d = 2, 3, 4 (up to some corrections in [12])" (p. 18). One of the corrections seems to be this: by [YRZ, Remark 3.7], with reference to [FMR] and to the erratum, the index of 𝖫<sub>1</sub> on radial functions is 1 for d = 2 and 2 for d = 3, whereas [FMR, Proposition 1] has 1 in both cases. So for d = 2 this index is not changed. For d = 2 they print the scalar products that belong to radial functions: K<sub>11</sub> = −0.65343, J<sub>11</sub> = 1.0058, J<sub>22</sub> = 12.7804, J<sub>12</sub> = −4.4705; those of [FMR] are −0.65, 0.9969, 12.4211, −4.4095 ([YRZ, Table 27]). All signs are the same. They write: "We do see some differences between our results and the results in [11], even when using the same boundary condition (however, this does not influence the outcome for the Spectral Property 1)" (pp. 36–37; their reference [11] is [FMR]). For d ≥ 3 they criticise the boundary condition u′(L) = 0 at a large radius L, which is used in [FMR]; for d = 2 they use it, too, because there u tends to a constant that need not be zero (pp. 19 and 37). For d = 5, 6 the two papers contradict each other: by [FMR, Remark 1] the property is false, by [YRZ, Theorem 1.1] it is true. The theorems of [YRZ] concern the same property for 5 ≤ d ≤ 10, and a modified property with other orthogonality conditions for 2 ≤ d ≤ 10 (and in both cases radial functions for d = 11, 12) ([YRZ, Theorems 1.1 and 1.2]).
* Two deposits of December 2026 ([Ano] and [Per]; not refereed, not checked by us) announce proofs for 2 ≤ d ≤ 10 with ball or interval arithmetic. We do not claim that rigorous enclosures for d = 2 are new.
* The separate document [SP] contains a complete proof of Theorem 1.1 with δ<sub>\*</sub> = 1/20 ([SP, Corollary 2]; the operators, the eight conditions, the weight and the class of functions are the same). It quotes textbook facts only. All its computations have rigorous error bounds: one program uses ball arithmetic, a second one, with a different argument, exact integer arithmetic, and a third one proves the uniqueness of Q. It also shows that fewer conditions are enough, namely (ε<sub>1</sub>,Q) = (ε<sub>1</sub>,y<sub>j</sub> Q) = 0, j = 1, 2, and $`(\varepsilon_2,Q_1+\frac7{20}Q_2)=0`$. It was written by another AI agent, and Section 8.4 says who has checked it. A reader who accepts [FMR] needs only the present note; for a reader who wants rigorous enclosures [SP] takes the place of [FMR].

Theorem 1.1 is used at exactly one place, the proof of Corollary 1.2. Corollary 1.2 is used in the proofs of Lemma 1.3(c) and Lemma 1.4, and nowhere else. Everything after Section 1.3 uses only the *statements* of Lemmas 1.3 and 1.4, with one exception: the proof of Proposition 2.2(a) repeats Step 2 of the proof of Lemma 1.4 (behaviour at infinity), and this step does not use Theorem 1.1. Lemma 1.3(c) is known without computer assistance ([CGNT, Lemma 2.1]). So a proof of Lemma 1.4 that does not use the Spectral Property would make this note independent of Theorem 1.1. (The proof in [Li] uses it. For real ν with |ν| > 1 a proof without it is given in the preprint [TK, Theorem 1.1], and for non-real ν Step 1 of the proof of Lemma 1.4 does not use it; so only the real ν with 0 < |ν| ≤ 1 remain.)

### 8.4 For the auditor

**Five places that deserve the most careful check**, in the order of the text.

1. **Corollary 1.2, Lemma 1.3(c) and Lemma 1.4** (the kernel of L<sub>+</sub>; no eigenvalue except zero, no embedded eigenvalue, no resonance at the edge). Sections 1.4 and 1.5 rest on Lemma 1.3, the linear theory from Section 2.2 on, and with it Sections 6 and 7, rests on Lemma 1.4 as well, and the quoted Theorem 1.1 is used only here. Points to check: the passage from H<sup>1</sup> to bounded functions that need not be in L<sup>2</sup> (logarithmic cut-off, Corollary 1.2); the decay (1.10) for ν > 1, which follows from f̂<sub>1</sub> = 0 on the circle |ξ| = k; the boundary terms in Step 3, above all for ν = 1, where p is only bounded; and in Step 4, that all eight conditions (1.6) hold after the two corrections and that the value of the form is exactly 0.
2. **Proposition 2.2, Lemma 2.3 and Lemma 2.5** (the resolvent up to the edge, and the stationary formulas). Points to check: in Lemma 2.5 that M<sub>−</sub> belongs to (2.13) and M<sub>+</sub> to (2.15), with the factor (2π)<sup>−2</sup> and all complex conjugates, because Sections 3 and 4 start from these formulas; the logarithm and the rank-one term in (2.3), (2.4), (2.6); the role of c<sub>\*</sub> and the proof of t<sub>0</sub> ≠ 0; that the bounds $`\|\partial_k^jM_\pm(k)\|\le C_jk^{-j}`$ hold down to k = 0 without logarithmic losses; the uniform bound for M(z) for complex z near 1; and that U(τ), P<sub>c</sub>, 𝒲, Ω are only real-linear, so that every formula has to be read for the pair (f,f̄).
3. **Lemmas 3.1 and 3.2, and Proposition 3.3** (the rate $`\kappa=\frac{N+1}2`$, the weight |y|<sup>N</sup> and the bound (3.11) for the incoming wave). Points to check: in Lemma 3.1(a) the order b = N−1, where Hardy's inequality is critical in dimension two and is replaced by the parity of N−1 and Wirtinger's inequality; in the proof of Lemma 3.2 the extension by zero up to the end point M = N/2+m in (3.9) (the rate T<sup>−κ</sup> is used without loss in steps (2) and (7) of the proof of Lemma 6.2); the claim (3.14), with the identity $`|y|^2J[H]=J[4it\partial_t(tH)]`$ and no boundary term at t = 0; in Step 2 the balance between the factor t<sup>N</sup> and the decay of ∂<sub>s</sub><sup>N/2</sup> G<sub>2</sub>; Steps 3 and 4, where (3.11) is obtained from two bounds by scaling.
4. **Proposition 4.3** (the exact codimension). Points to check: that ĝ is in H<sup>N</sup> across ξ = 0 in spite of the factors λ<sub>k</sub> (Step 2, with the circle means and (G1)–(G3)), and that the real functionals in (4.5) are linearly independent (Step 4, where Lemma 1.4(i) for ν = 1 is used once more).
5. **Lemma 5.4, Lemma 6.1 and step (5) in the proof of Lemma 6.2** (the borderline exponents). Points to check: the rate T<sup>−N−1</sup> in Lemma 5.4; that (6.8) closes with the exponent −3/2, so that the weighted norm decays like T<sup>−1/2</sup> and no better; and the cubic terms ϖζ<sup>2</sup>, ϖ<sup>2</sup>ζ, ϖ<sup>3</sup> in H<sup>N</sup>, where the derivatives of order N−1 and N of ζ are only in L<sup>2</sup>.

**What has been checked, and by whom.** The author of this text and all readers mentioned below are AI agents (language models), possibly instances of the same model; so their errors need not be independent. No human mathematician has refereed the text so far.

Three readers who had taken no part in writing it derived an earlier version again, line by line: the first one Sections 0–2 and 9 and what the later sections use from them; the second one Sections 3 and 4 and the remark on radial data; the third one Sections 0, 5, 6, 7 and 8.1, and also the proofs of Lemmas 1.3–1.6, Proposition 2.2, Lemmas 2.3–2.5 and all proofs in Sections 3 and 4. They found no gap in the proofs. At two places an argument was used outside its hypotheses: the estimate (2.8) in Section 3.3 (with the weight |y|<sup>N</sup>, and for functions that are square integrable, but not integrable, in time), and the integration by parts behind (6.8) for functions that are only in X<sub>N</sub>; the present version of Lemma 2.3 and the weights 𝗐<sub>ϵ</sub> in the proof of Lemma 6.1 repair this. One printed statement was wrong as it stood (Theorem A, part 4, where two small constants depended on each other in a circular way), and so was one formula inside a proof (in Lemma 2.4, where a factor i had been taken out of an operator that is only real-linear); both are corrected here, together with their other remarks, which concern missing explanations and misprints. The readers also made numerical tests (of (2.3), (2.15), (4.3), of the exponents in (3.10) and (3.11) for a model source, of the estimate of Lemma 5.4 in one example, and of the number 64 of independent conditions for N = 8). Theorems A and B themselves were tested by the second reader for N = 8 in four examples, three with a radial z<sup>\*</sup> and one without symmetry (the latter only for Theorem A). The datum Q+f+Ψ(f) was computed as in the proof, by solving backwards from a large time. The 8 conditions P<sub>0</sub>f = 0 were satisfied up to about 10<sup>−7</sup> times the amplitude of z<sup>\*</sup>, and P<sub>0</sub>Ψ(f) was quadratic in this amplitude. In the radial examples $`\|Q+f+\Psi(f)\|_{L^2}^2-\|Q\|_{L^2}^2`$ and the energy of Q+f+Ψ(f) agreed, up to a relative error of 10<sup>−6</sup>, with ‖Ωf‖<sub>L<sup>2</sup></sub><sup>2</sup> and ½‖∇Ωf‖<sub>L<sup>2</sup></sub><sup>2</sup>, as they must by Theorem A and the conservation laws, and T<sup>κ</sup>‖ϱη‖<sub>H<sup>N−2</sup></sub>, T<sup>N/2</sup>‖ϖ‖<sub>H<sup>N</sup></sub>, T<sup>κ</sup>|P<sub>0</sub>w| and $`T^{N+\frac12}\|P_cw\|_{H^2}`$ stayed bounded, as far as rounding errors allowed to see it. Then (0.1) was solved in the variables (t,x) from t = −1 to t = −⅒: the left side of (0.8), divided by |t|, stayed bounded, and at t = −⅒ it was more than 1000 times larger if Ψ(f) was omitted. These tests are no part of any proof.

The changed passages were then derived again crosswise, each by one of the three who had not reported the point in question (with one exception: the use of (2.8) in Section 3.3 had been reported by all three, and the new form of Lemma 2.3 was derived again by two of them), and the first reader compared Sections 8.1–8.3 with the sources. A fourth reader compared all quotations, all statements about the literature and the list of references with the sources. This second round found no gap; its remarks concern credit, wording, the completeness of the list in Section 9 and one hypothesis (the weight ϱ<sub>1</sub> in Lemma 2.3 has to be bounded, as it is in the only application). The changes made after the second round were read once more, each by one of the three who had not proposed it. This gave only corrections of wording, in the opening and in Sections 0.5, 8 and 9.

**Two external audits.** When version 1 of this note was finished, two further AI agents audited it. They had taken no part in writing it and had not read the reports of the readers. The first one audited Sections 0–4 and compared every use of their results in Sections 5–8 with what is proved there. The second one audited Sections 0 and 5–8 and also derived all proofs in Sections 1–4 again. Both worked from the text alone. For the steps which they considered most critical they gave second derivations by another route: the first one for ĝ ∈ H<sup>N</sup> across ξ = 0 and for the independence of the functionals in Proposition 4.3, for Step 3 of the proof of Lemma 1.4 and for the assignment of M<sub>±</sub> in Lemma 2.5; the second one for the weighted bound in Lemma 6.1 and for the rate in Lemma 5.4. They found no error and no gap. The second one also made numerical tests for N = 8 and one radial profile z<sup>\*</sup> in three sizes: of the rates in (0.8), (3.7), (3.10), (3.11), in Lemma 5.4 and in (6.4) (for the norm with the weight |y|<sup>N</sup> in (6.4) the test is not conclusive); of four identities for the mass, the energy, the virial and the second moment of a datum on ℳ, which follow from Theorem B and the conservation laws (they were satisfied up to relative errors below 10<sup>−7</sup>); and of the solution of (1.3) that starts from the computed datum. (Without symmetry there is no numerical test except the one example of the second reader for Theorem A, see above.) These tests are no part of any proof. The remarks of both auditors concern credit (Section 8.2) and wording, and they are taken into account in the present version. So every proof in Sections 1–7 has been derived again by at least three AI agents besides the author.

**What only the author has checked, and what has been checked less.**

* *In this note.* No proof in Sections 1–7 has been checked by the author alone. The last corrections of wording, those before version 1 was finished and those after the audits, were proposed by the readers and by the auditors and change no argument in a proof (three short explanations were added in Sections 5.2, 6.3 and 6.4); in their final form only the author has read them.
* *How many readers.* The proofs of Lemmas 1.3–1.6, Proposition 2.2, Lemmas 2.3–2.5 and all proofs in Sections 3–7 have been derived again by two readers besides the author. For Sections 5–7 the second one was the reader of Sections 3 and 4; this reader derived the present version line by line, knowing the remarks of the other reader on these sections, and had only remarks on wording. The other proofs in Sections 1 and 2 have been derived again by one reader. A mistake that the author and the readers overlooked is possible everywhere, and it is most likely at the five places above.
* *The separate document [SP] on Theorem 1.1* was written by another AI agent. Four AI agents have checked it since: the author of this note, one reader for its text, one reader for its programs, and an external auditor. The auditor derived every statement again, read the three programs line by line, ran them with other parameters and with an arithmetic of its own in place of the library python-flint, and certified the five problems on which the proof rests, and the uniqueness of Q, with programs of its own. None of the four found an error in the proof. A few hypotheses, which the programs had checked, and a few explanations were missing; they were added, and one rounded number was corrected. (The first of the three readers above computed the numbers of zeros and the scalar products that enter for d = 2 again, in ordinary floating-point arithmetic. The numbers of zeros are those of [FMR], the scalar products for radial functions agree with [YRZ, Table 27] up to one unit in the last printed digit, and all signs are those of [FMR]. The same reader found about 0.28 for the smallest quotient of the two sides of the inequality in Theorem 1.1 under the conditions (1.6), for angular momenta 0 to 4. This is no proof.)
* *What is not in the literature.* The sentences "we have not found …" in Section 8.2 rest on searches of the author and of the fourth reader in arXiv, zbMATH Open, Crossref, Zenodo and lists of citing papers. MathSciNet was not used, and for the results of Sections 3 and 4 the search of the fourth reader was short.
* *What is quoted.* The numerical computations in [FMR] (apart from the floating-point computation just mentioned) and the proofs in the other papers cited in Section 8 were not checked. The textbook facts in Section 9 were checked as statements only.

---

## 9. Textbook facts and references

The following standard facts are used without proof.

* *The ground state.* Equation (0.2) has exactly one positive radial solution Q; it is smooth and $`|\partial^\alpha Q(y)|\le C_\alpha e^{-|y|}`$. It is an extremal of the sharp Gagliardo–Nirenberg inequality $`\int|u|^4\le2\|Q\|_{L^2}^{-2}\|\nabla u\|_{L^2}^2\|u\|_{L^2}^2`$ on ℝ<sup>2</sup> (M. Weinstein [W1]; uniqueness: M. K. Kwong [Kw]).
* *Bessel functions:* the formulas for $`J_0,Y_0,H_0^{(1)},K_0`$ stated in Section 2.1, those for H<sub>0</sub><sup>(1)</sup>(z) also for complex z ≠ 0 with 0 ≤ arg z ≤ π/2; the bounds $`K_0(z)\le Ce^{-z}(1+|\log z|)`$ and $`|K_0^{(j)}(z)|\le C_je^{-z}(1+z^{-j})`$ for z > 0, j ≥ 1; the fundamental solution $`-\frac1{2\pi}\log|y|`$ of −Δ on ℝ<sup>2</sup>; and R<sub>0</sub><sup>±</sup>(k) as limits of (−Δ−k<sup>2</sup>∓iϵ)<sup>−1</sup> in ℒ(𝔼′,𝔼), with $`\mathrm{Im}\int\bar f\,R_0^\pm(k)f\,dy=\pm\frac1{8\pi}\int_{S^1}|\hat f(k\omega)|^2d\omega`$.
* *Schrödinger operators* −Δ+1−W with a real, smooth function W, exponentially decaying with its derivatives: they are self-adjoint with domain H<sup>2</sup> and essential spectrum [1,∞), so their range is the orthogonal complement of their kernel; an eigenvalue with a positive eigenfunction is the lowest point of the spectrum, and it is simple; if u ∈ L<sup>2</sup> and $`(-\Delta+1-W)u=O(e^{-\epsilon|y|})`$ with all derivatives, 0 < ϵ < 1, then u = O(e<sup>−ϵ|y|</sup>) with all derivatives.
* *Groups and projections:* a bounded perturbation of the generator of a strongly continuous group generates a strongly continuous group; the resolvent of the generator is the Laplace transform of the group; the integral kernel $`(4\pi i\tau)^{-1}e^{i|y-y'|^2/(4\tau)}`$ of e<sup>iτΔ</sup>, and e<sup>iτΔ</sup> g ⇀ 0 weakly in L<sup>2</sup> as τ → ∞; the Riesz projection of an isolated eigenvalue of finite multiplicity; interpolation of complex-linear operators between the spaces H<sup>s</sup>(ℝ<sup>2</sup>).
* *Functional analysis:* the contraction principle; bounded sequences in a Hilbert space have weakly convergent subsequences; the Fredholm alternative for 1+K, K compact; operators with square integrable kernels are compact; relatively compact perturbations do not change the essential spectrum, and outside it there are only isolated eigenvalues of finite multiplicity (in connected components of the complement that contain resolvent points); the projections belonging to a decomposition of a Banach space into a closed subspace and a finite-dimensional one are bounded.
* *Real-analytic maps* between real Banach spaces (definition in Section 0.2): continuous polynomials are real-analytic, compositions are real-analytic, and the inverse and the implicit function theorem hold in this class.
* *Function spaces:* Plancherel's theorem, also for functions with values in a Hilbert space; Rellich's compactness theorem and the weak lower semicontinuity of norms; Sobolev embeddings and Gagliardo–Nirenberg inequalities on ℝ<sup>2</sup> and on discs; H<sup>m</sup>(ℝ<sup>2</sup>), m ≥ 2, is an algebra; the product estimate $`\|uv\|_{H^m}\le C(\|u\|_{L^\infty}\|v\|_{H^m}+\|v\|_{L^\infty}\|u\|_{H^m})`$; Hardy's inequality in one variable (stated in the proof of Lemma 3.1); Wirtinger's inequality on the circle; elliptic regularity, in the interior and on ℝ<sup>2</sup>, for powers of Δ, also with additional terms of lower order whose coefficients are bounded together with all their derivatives, and for the corresponding 2×2 systems.
* Two solutions of (0.1) in C([0,τ<sub>0</sub>]; H<sup>2</sup>(ℝ<sup>2</sup>)) with the same initial value coincide (Gronwall's inequality in L<sup>2</sup>).

**References.** Page numbers refer to the version that is named first, unless stated otherwise.

* [BW] J. Bourgain, W. Wang, *Construction of blowup solutions for the nonlinear Schrödinger equation with critical nonlinearity*, Ann. Scuola Norm. Sup. Pisa Cl. Sci. (4) 25 (1997), 197–215.
* [FMR] G. Fibich, F. Merle, P. Raphaël, *Proof of a Spectral Property related to the singularity formation for the L<sup>2</sup> critical nonlinear Schrödinger equation*, Physica D 220 (2006), 1–13.
* [SP] *The spectral property of Fibich–Merle–Raphaël in dimension 2*, computer-assisted proof with three programs, 30 December 2026, corrected version. (A separate document, written by an AI agent; not refereed by a human mathematician, see Section 8.4.)
* [YRZ] K. Yang, S. Roudenko, Y. Zhao, *Blow-up dynamics and spectral property in the L<sup>2</sup>-critical nonlinear Schrödinger equation in high dimensions*, arXiv:1712.07647v2; Nonlinearity 31 (2018), 4354–4392.
* [Ano] Anonymous, *The Merle–Raphaël spectral property for mass-critical NLS holds exactly in dimensions d ≤ 10*, version 0.1.0-candidate, 23 December 2026, doi:10.5281/zenodo.25575538. (Not refereed; read only in part, not checked.)
* [Per] M. Perreault, *The radial Merle–Raphaël Spectral Property holds exactly up to dimension 12*, version 1.0.1, 25 December 2026, doi:10.5281/zenodo.25619397. (Not refereed; read only in part, not checked.)
* [W1] M. I. Weinstein, *Nonlinear Schrödinger equations and sharp interpolation estimates*, Comm. Math. Phys. 87 (1983), 567–576. (Not consulted; the inequality is standard, see also [FMR, p. 2].)
* [Kw] M. K. Kwong, *Uniqueness of positive solutions of Δu−u+u<sup>p</sup> = 0 in ℝ<sup>n</sup>*, Arch. Rational Mech. Anal. 105 (1989), 243–266. (Not consulted; the uniqueness theorem is standard, see also [FMR, p. 2]; for the kernel of L<sub>+</sub> see [CGNT, p. 11].)
* [CGNT] S.-M. Chang, S. Gustafson, K. Nakanishi, T.-P. Tsai, *Spectra of linearized operators for NLS solitary waves*, arXiv:math/0611483v1; SIAM J. Math. Anal. 39 (2007/08), 1070–1111.
* [CT] S. Cuccagna, M. Tarulli, *On asymptotic stability in energy space of ground states of NLS in 2D*, arXiv:0801.1277v1; Ann. Inst. H. Poincaré Anal. Non Linéaire 26 (2009), 1361–1386.
* [EG] M. B. Erdoğan, W. R. Green, *Dispersive estimates for matrix Schrödinger operators in dimension two*, arXiv:1211.4036v1; Discrete Contin. Dyn. Syst. 33 (2013), 4473–4495.
* [KK] K. Kim, S. Kwon, *Construction of blow-up manifolds to the equivariant self-dual Chern–Simons–Schrödinger equation*, arXiv:2009.02943v2; Ann. PDE 9 (2023), no. 1, Paper No. 6.
* [KLR] J. Krieger, E. Lenzmann, P. Raphaël, *On stability of pseudo-conformal blowup for L<sup>2</sup>-critical Hartree NLS*, arXiv:0808.2324v1; Ann. Henri Poincaré 10 (2009), 1159–1205.
* [KS] J. Krieger, W. Schlag, *Non-generic blow-up solutions for the critical focusing NLS in 1-D*, J. Eur. Math. Soc. 11 (2009), 1–125; arXiv:math/0508576v1.
* [Li] Z. Li, *Mode stability for self-similar blowup of slightly supercritical NLS: II. High-energy spectrum*, arXiv:2507.11259v1.
* [MMNR] Y. Martel, F. Merle, K. Nakanishi, P. Raphaël, *Codimension one threshold manifold for the critical gKdV equation*, arXiv:1502.04594v1; Comm. Math. Phys. 342 (2016), 1075–1106.
* [MMRS] Y. Martel, F. Merle, P. Raphaël, J. Szeftel, *Near soliton dynamics and singularity formation for L<sup>2</sup> critical problems*, arXiv:1412.2375v1; Russian Math. Surveys 69 (2014), 261–290.
* [MN] Y. Martel, I. Naumkin, *Non-flat conformal blow-up profiles for the 1D critical nonlinear Schrödinger equation*, arXiv:2212.00064v1; Tunis. J. Math. 5 (2023), 505–572.
* [MRS] F. Merle, P. Raphaël, J. Szeftel, *The instability of Bourgain–Wang solutions for the L<sup>2</sup> critical NLS*, arXiv:1010.5168v1; Amer. J. Math. 135 (2013), 967–1017.
* [MS] J. L. Marzuola, G. Simpson, *Spectral analysis for matrix Hamiltonian operators*, arXiv:1003.2474v2; Nonlinearity 24 (2011), 389–429.
* [NS] K. Nakanishi, W. Schlag, *Global dynamics above the ground state energy for the cubic NLS equation in 3D*, arXiv:1007.4025v2; Calc. Var. Partial Differential Equations 44 (2012), 1–45.
* [RSZ] M. Röckner, Y. Su, D. Zhang, *Multi-bubble Bourgain–Wang solutions to nonlinear Schrödinger equation*, arXiv:2110.04107v1; Trans. Amer. Math. Soc. 377 (2024), 517–588.
* [S1] *Stability of the pseudo-conformal blow-up solution on a finite-codimensional manifold of initial data (quintic NLS on the line)*, corrected version of 30 December 2026. (A separate note, written by an AI agent; not refereed by a human mathematician.)
* [Sch] W. Schlag, *Dispersive estimates for Schrödinger operators in dimension two*, arXiv:math/0405437v2; Comm. Math. Phys. 257 (2005), 87–117.
* [TK] T. Kim, *Absence of non-threshold embedded eigenvalues for nonlinear Schrödinger equations*, arXiv:2610.26111v1.

