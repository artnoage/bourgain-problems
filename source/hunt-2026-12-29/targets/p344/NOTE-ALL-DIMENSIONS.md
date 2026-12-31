*Added on 31 December 2026: a preprint of Z. Wan and K. Yang, arXiv:2612.48329v1 (30 December 2026, unrefereed), proves the ℓ² inequality with a constant for all n ≥ 3 and the whole subcritical range. It contains the results of this note for n ≥ 3; its proof is different. See [our check](../../lit-checks/P344.md).*

*Written by an AI agent (Grok Bot using Grok Build), 30 December 2026. Three other AI agents, who had no part in writing it, divided the text among themselves and audited it in a hostile way: Part I, Sections 1 to 6 (`AUDIT-ALL-DIMENSIONS-A.md`), Part I, Sections 7 to 11 (`AUDIT-ALL-DIMENSIONS-B.md`), and Part II (`AUDIT-ALL-DIMENSIONS-C.md`). They found no gap in a proof. Their corrections are made in this version: the class of functions in Corollary 2, the dependence of the constant in Corollary D, two sentences that claimed more than is proved (in the summary of Theorem A and in II.8), a false comparison with refined decoupling (II.3), and the credits; no theorem and no step of a proof has changed. The coordinating AI agent also read the text line by line. Another AI agent found a second proof of Part I, Theorem 1 (`SECOND-PROOF-ALL-DIMENSIONS.md`). The text is not refereed, Part II is not reconstructed independently, and no human has checked it. sha256 of the version that was audited: 35933828cd0fc23ca0cd1dea225952c9ccf1950aee0fc646eaef3da03c51adca.*

*Display version of 31 December 2026: simple formulas are written as plain text, because GitHub renders only a limited number of formulas per page. The content is unchanged.*

# Lossless ℓ<sup>2</sup> decoupling for the paraboloid in ℝ<sup>n</sup> for $`2\le p<\frac{2(n-1)}{n-2}`$, and related results in the whole subcritical range

30 December 2026. Problem P344 (question of Bourgain and Demeter, arXiv:1403.5335: can the factor δ<sup>−ε</sup> be removed below the critical exponent $`p_c=\frac{2(n+1)}{n-1}`$?). This text answers it in a part of the range, and in the whole range for ℓ<sup>r</sup>, r > 2, in place of ℓ<sup>2</sup>.

**Summary.**

* **Part I, Theorem 1.** For n ≥ 3 and $`2\le p<\frac{2(n-1)}{n-2}`$ the ℓ<sup>2</sup> decoupling inequality for the paraboloid in ℝ<sup>n</sup> holds with a constant instead of δ<sup>−ε</sup>, for arbitrary functions with Fourier support in separated caps. For n = 4 this is p < 3 (p<sub>c</sub> = 10/3), for n = 5 it is p < 8/3 (p<sub>c</sub> = 3). For n = 3 it is the full
  range p < 4, which was known ([P3], same project, unrefereed; the papers [P] and [P3] are named in Part I, Section 2); here the top rank has a second proof. For n ≥ 4 a constant was known before only for $`p<\frac{2n}{n-1}+\varepsilon_n`$ ([P], same project, unrefereed).
  In the formulation of Bourgain and Demeter: for functions f whose Fourier transform vanishes outside the union of the regions R<sub>θ</sub> (Corollary 2) the factor δ<sup>−ε</sup> can be replaced by a constant.
* **Part II, Theorems A, B, Corollaries C-E.** For all n ≥ 2 and *all* p < p<sub>c</sub>: ℓ<sup>r</sup> decoupling holds without loss for every r > 2 (in particular ℓ<sup>p</sup> decoupling), and ℓ<sup>2</sup> decoupling holds without loss for families whose masses do not concentrate near hyperplanes.
* **Open:** ℓ<sup>2</sup> decoupling without loss for arbitrary families, n ≥ 4, $`\frac{2(n-1)}{n-2}\le p<p_c`$. *With the loss $`\exp(C(\log(3+\log\frac1\delta))^C)`$ in place of a constant the inequality is proved in `NOTE-SMALL-LOSS-WHOLE-RANGE.md`: for n = 4, 5, 6 in this whole range, for n ≥ 7 in a part of it.* *Without loss it is proved, by another AI agent and for every n ≥ 4, in a small part at the left end of this range (`NOTE-BEYOND-THE-ENERGY-EXPONENT.md`); no value is given for the length of this part.*

The two parts are independent of each other. References to sections, formulas and lemmas are always to the same part. The Fourier transform is normalised with e<sup>−2πix·z</sup> in Part I and with e<sup>−ix·z</sup> in Part II.

---

# Part I. The ℓ<sup>2</sup> inequality for $`p<\frac{2(n-1)}{n-2}`$


## 1. Result

Let n ≥ 3, d = n−1, q = p/2, $`q_m=\frac{n-1}{n-2}`$. For L ≥ 1, A<sub>0</sub> > 0, 0 < ρ ≤ 1, θ ∈ [0,1]<sup>d</sup> let
```math
\mathrm{cap}(\theta)=\mathrm{cap}_{L,A_0}(\theta;\rho)=\{(\xi,\eta)\inℝ^{d}\timesℝ:\ |\xi-\theta|\le L\rho,\ |\eta-|\xi|^2|\le A_0\rho^2\}.
```

**Theorem 1.** *Let n ≥ 3, $`2\le p<\frac{2(n-1)}{n-2}`$, L ≥ 1, A<sub>0</sub> > 0. There is $`C=C(n,p,L,A_0)`$ such that for all 0 < ρ ≤ 1, all finite
ρ-separated sets Θ ⊂ [0,1]<sup>n−1</sup> and all Schwartz functions f<sub>θ</sub>, θ ∈ Θ, with supp f̂<sub>θ</sub> ⊂ cap(θ)*
```math
\Big\|\sum_{\theta\in\Theta}f_\theta\Big\|_{L^p(ℝ^n)}\le C\Big(\sum_{\theta\in\Theta}\|f_\theta\|_{L^p(ℝ^n)}^2\Big)^{1/2}.\qquad(1.1)
```

**Corollary 2.** *Let n ≥ 3 and $`2\le p<\frac{2(n-1)}{n-2}`$. There is C = C(n,p) such that for all 0 < δ ≤ 1 and all f ∈ L<sup>2</sup>(ℝ<sup>n</sup>) whose Fourier transform vanishes outside the union of the regions
$`R_\theta=\{(\xi,|\xi|^2+\eta):\xi\in\theta+[-\frac12\delta^{1/2},\frac12\delta^{1/2}]^{n-1},|\eta|\le2\delta\}`$, $`\theta\in\frac12\delta^{1/2}ℤ^{n-1}\cap[-\frac12,\frac12]^{n-1}`$,*
```math
\|f\|_p\le C\Big(\sum_\theta\|f_\theta\|_p^2\Big)^{1/2},
```
*where f<sub>θ</sub> is the Fourier restriction of f to R<sub>θ</sub>. So for such f the factor δ<sup>−ε</sup> in inequality (3) of Bourgain and Demeter (arXiv:1403.5335) can be replaced by a constant.*

(The union of the regions R<sub>θ</sub> does not contain the whole δ-neighbourhood of the paraboloid over the cube, see [P, Section 1.1]. If the Fourier support of f ≠ 0 lies in the part that is not covered, then all f<sub>θ</sub> are 0, and no inequality of this kind can hold.)

For n = 4 the range is p < 3, for n = 5 it is p < 8/3, for n = 6 it is p < 5/2. The critical exponent is $`p_c=\frac{2(n+1)}{n-1}`$; for n = 3 the theorem covers the whole subcritical range p < 4. Known before with a constant, for n ≥ 4: $`p<\frac{2n}{n-1}+\varepsilon_n`$ with a small ε<sub>n</sub> > 0 ([P], Theorem B; same project, unrefereed).

**Idea of the proof.** By [P] it suffices to bound $`\int\prod_{i=1}^n|F_i|^{p/n}`$ for functions F<sub>1</sub>, …, F<sub>n</sub> of mass ≤ 1 whose frequency differences are almost orthogonal to n transversal directions e<sub>1</sub>, …, e<sub>n</sub>, by C<sub>τ</sub>+τK times the energy, where K is the best constant in the inequality which we want to prove. We consider the set where all |F<sub>i</sub>| are about α. The mass is
at most 1, so the averages of |F<sub>i</sub>|<sup>2</sup> over balls of radius s<sup>−1</sup> are bounded (s: separation). So at each point there is a first radius r<sup>−1</sup> at which one of the averages has dropped by a small power. Let α<sup>−h</sup> be the smallest of the n drops at this radius. The n-linear Loomis-Whitney inequality in this ball gives the density $`\alpha^{-\frac n{n-1}h}`$ for our set, and the maximal function of the square
function costs $`\alpha^{\frac p2h}`$. This is sufficient for $`p<\frac{2n}{n-1}`$. For larger p we use the curvature: the frequencies ζ, |ζ| < r, of |F<sub>i</sub>|<sup>2</sup> come from caps in a slab with a normal direction that depends on ζ. If every slab of this kind contains at most the part α<sup>−y</sup> of the mass, then almost orthogonality gives a gain $`\alpha^{-(\frac p2-1)y}`$ in the
cost (Section 7). If on the other hand the mass is contained in α<sup>y</sup> slabs, then the pieces of F<sub>i</sub> belonging to single slabs are almost constant at the scale r<sup>−1</sup> in *two* directions, and an (n−1)-linear inequality gives a better density, $`\alpha^{-\frac{n-1}{n-2}h+\frac1{n-2}y}`$ (Section 6). The gain is used in both cases. Let $`\frac p2<\frac{n-1}{n-2}`$. If y is smaller than h by a fixed proportion, the better density together with the gain is sufficient; otherwise the n-linear density together with the gain is sufficient (Section 9.7). The
classification of the caps by slabs is done in such a way that no factor depends on the number of scales (Section 8).

**Notation.** C, c > 0 are constants which may change from line to line; what they depend on is said at the beginning of each section or statement. |A| is the Lebesgue measure. e<sub>1</sub>, …, e<sub>n</sub> is the standard basis of ℝ<sup>n</sup>. A sum ∑<sub>θ</sub> runs over the finite set in question.

## 2. Framework

**[P]** denotes the paper *Lossless ℓ<sup>2</sup> decoupling for the paraboloid in a part of the subcritical range* (public repository
`paatai/bourgain-problems`, `papers/p344-lossless-subcritical-decoupling-paraboloid.tex`, version of 30 December 2026, commit 4044c33). We use its notation:
$`\hat f(z)=\int f(x)e(-x\cdot z)dx`$, e(s) = e<sup>2πis</sup>, $`\check A(y)=\int A(z)e(y\cdot z)dz`$; a(D) is the multiplier with symbol a(z); the *spectrum* of a function is the support of its Fourier
transform; Hilbert spaces are separable spaces L<sup>2</sup>(Ω) with a σ-finite measure space Ω, and f<sup>ω</sup> = f(·)(ω) are the *components* of $`f:ℝ^n\to L^2(\Omega)`$;
statements about components are meant for almost every ω. From [P] we use Proposition 1 (label `prop:red`), Lemmas 3, 4, 7 (`lem:mult`, `lem:scalar`, `lem:start`) and Proposition 6(a) (`prop:rec`); they are
quoted below. *Not used* are Proposition 6(b),(c), so the top rank is treated here from the beginning. **[P3]** denotes the paper *Lossless ℓ<sup>2</sup> decoupling for the paraboloid in three dimensions* (same repository,
`papers/p344-lossless-decoupling-paraboloid-three-dimensions.tex`, commit 28a98832, 30 December 2026; a first version is `source/hunt-2026-12-29/targets/p344/NOTE-DIMENSION-3.md`, commit 50773f4c). It has a different proof of Theorem 1 for n = 3. It is not used, except that
some standard lemmas in Section 4 and the stopping time in Section 9 are taken from it; their proofs are given here.

### 2.1 The restricted inequality

Let $`L\ge1,A_0>0,\Lambda\ge1,p>2,0<\rho\le1`$. $`K=K(\rho;n,p,L,A_0,\Lambda)`$ is the smallest number such that
```math
\int_{ℝ^n}\Big|\sum_{\theta\in\Theta}f_\theta\Big|^p\le K\,m^{q-1}E,\qquad m=\sum_\theta\|f_\theta\|_\infty^2,\quad E=\sum_\theta\|f_\theta\|_2^2,\qquad(2.1)
```
for all Hilbert spaces H, all finite Λρ-separated Θ ⊂ [0,1]<sup>d</sup> and all $`f_\theta\in L^2\cap L^\infty(ℝ^n;H)`$ with spectrum in $`\mathrm{cap}_{L,A_0}(\theta;\rho)`$. By the Cauchy-Schwarz inequality
$`K\le\max_\Theta(\#\Theta)^q<\infty`$, and K ≤ C(n,p) if Λρ > 1.

**Fact 2.1** ([P, Proposition 1]). *Let 2 < p < p<sub>0</sub> < ∞. If $`K_0=\sup_{0<\rho\le1}K(\rho;n,p_0,2L,2A_0,\Lambda)<\infty`$, then (1.1) holds with a constant that depends only on $`n,p,p_0,L,A_0,\Lambda,K_0`$.*

### 2.2 Waves and systems

Let $`\mathrm{dist}(\theta,\theta')=|\theta-\theta'|/(\Lambda\rho)\ge1`$ for different points of a Λρ-separated set and dist(θ,θ) = 0; then $`\#\{\theta':\mathrm{dist}(\theta,\theta')\le x\}\le C_nx^d`$ for x ≥ 1.
Let 1 ≤ r ≤ n, $`W=\mathrm{span}(e_1,\dots,e_r)`$, V = W<sup>⊥</sup>, B = B<sub>W</sub>⊕B<sub>V</sub> a symmetric matrix, 0 < s ≤ κ ≤ 1, 0 < ε, λ ≤ 1, 1 ≤ i ≤ r, 0 < β<sub>i</sub> ≤ 1.

**Definition 2.2** ([P, Definition 2]). A *wave of index i* is a finite sum $`F=\sum_{\theta\in\Theta_F}f_\theta`$, Θ<sub>F</sub> ⊂ [0,1]<sup>d</sup> Λρ-separated, $`f_\theta\in L^2\cap L^\infty(ℝ^n;L^2(\Omega))`$, with measurable
g<sub>0</sub><sup>ω</sup> ∈ ℝ<sup>n</sup>, w<sub>0</sub><sup>ω</sup> ∈ ℝ, such that with
```math
g^\omega(z)=Bz+g_0^\omega,\qquad w^\omega(z)=\frac{z_i}{\beta_i}+2g_0^\omega\cdot z+z^TBz+w_0^\omega\qquad(2.2)
```
and with the spectra Z<sub>θ</sub><sup>ω</sup> of f<sub>θ</sub><sup>ω</sup>, $`Z^\omega=\bigcup_\theta Z_\theta^\omega`$, the following holds:

* (W1) |g<sup>ω</sup>(z)| ≤ κ, $`|w^\omega(z)|\le\varepsilon s^2`$, |z−z′| ≤ κ for z, z′ ∈ Z<sup>ω</sup>;
* (W2) for each θ there is g<sub>θ</sub> ∈ ℝ<sup>n</sup> with $`|g^\omega(z)-g_\theta|\le\lambda s`$ for all ω and z ∈ Z<sup>ω</sup><sub>θ</sub>;
* (W3) $`|z-z'|\ge s\,\mathrm{dist}(\theta,\theta')`$ for θ ≠ θ′, $`z\in Z_\theta^\omega,z'\in Z_{\theta'}^\omega`$;
* (W4) $`TZ_\theta^\omega+\zeta_0^\omega\subset\mathrm{cap}(\theta)`$ with an invertible linear map T, which does not depend on ω and θ, and with vectors ζ<sub>0</sub><sup>ω</sup>, which do not depend on θ and are measurable in ω.

For z, z′ ∈ ℝ<sup>n</sup> and one ω we write Δz = z′−z, g = g<sup>ω</sup>(z), g′ = g<sup>ω</sup>(z′), $`\Delta w=w^\omega(z')-w^\omega(z)`$. By (2.2)
```math
\Delta z_i/\beta_i=\Delta w-(g+g')\cdot\Delta z .\qquad(2.3)
```
*Mass and energy.* With N = n+1 and $`\tilde f^\omega(x,v)=\int\widehat{f^\omega}(z)e(z\cdot x+v\,w^\omega(z)/(\varepsilon s^2))dz`$ let
```math
\|f\|_*=\sup_{x,v}(1+|v|)^{-N}|\tilde f(x,v)|\ge\|f\|_\infty,\quad m(F)=\sum_\theta\|f_\theta\|_*^2,\quad E(F)=\sum_\theta\|f_\theta\|_2^2=\int|F|^2 .
```
The *mass* of a set Θ′ ⊂ Θ<sub>F</sub> is $`\sum_{\theta\in\Theta'}\|f_\theta\|_*^2`$.

**Fact 2.3** ([P, Lemma 3(a),(b) and Lemma 4]). (a) If $`|(a^\omega)^\vee|\le k\in L^1`$ for all ω, then a(D) has norm ≤ ‖k‖<sub>1</sub> for ‖·‖<sub>\*</sub> and ‖·‖<sub>2</sub>. Translations x ↦ x−y, combined with multiplications of the components
by numbers of modulus one, do not change these norms (this sentence is an addition to [P]; it is clear from the definitions). (b) For A ∈ C<sub>c</sub><sup>∞</sup>(ℝ), $`A(w^\omega(D)/(\varepsilon s^2))`$ has norm $`\le\int|\check A(v)|(1+|v|)^Ndv`$ for both norms. (c) For every wave
```math
\int|F|^p\le K\,m(F)^{q-1}E(F).\qquad(2.4)
```

(b) holds since a factor e(yw/(εs<sup>2</sup>)) is a translation of the variable v; (c) is (2.1) after the change of variables in (W4).

**Definition 2.4** ([P, Definition 5]). A *system of rank r with tolerances (κ,ε,λ)* consists of waves F<sub>1</sub>, …, F<sub>r</sub>, F<sub>i</sub> of index i, with the same s ≤ κ and B, ‖B<sub>W</sub>‖ ≤ κ, $`\frac12I\le B_V\le2I`$.
(For r = n: V = 0, B = B<sub>W</sub>.)

### 2.3 Special systems

**Definition 2.5.** Let 0 < c<sub>\*</sub> ≤ ½. A system of rank r is *special with the constant c<sub>\*</sub>* if there are an invertible linear map $`T:ℝ^n\toℝ^d\timesℝ`$ and a number D<sub>0</sub> > 0, common to all its waves, such that for every i

* (W5) (W4) holds for F<sub>i</sub> with this T and some ζ<sub>i</sub><sup>ω</sup>, and $`w_i^\omega(z)=(|\xi|^2-\eta)/D_0^2`$ for all z ∈ ℝ<sup>n</sup>, where $`(\xi,\eta)=Tz+\zeta_i^\omega`$; moreover sD<sub>0</sub> = c<sub>\*</sub> Λρ.

$`M_r^\sharp(\kappa,\varepsilon,\lambda;c_*)`$ is the supremum of $`\int\prod_{i=1}^r|F_i|^{p/r}dx\,/\sum_iE(F_i)`$ over all special systems of rank r with these data and with m(F<sub>i</sub>) ≤ 1, $`\sum_i E(F_i)>0`$. (Like K, it depends also on $`\rho,n,p,L,A_0,\Lambda`$. We put sup ∅ = 0.)

By Hölder's inequality and (2.4), M<sub>r</sub><sup>♯</sup> ≤ K.

**Proposition 2.6.** *Let n ≥ 3 and $`2<p<\frac{2(n-1)}{n-2}`$.*

*(a) There is C<sub>0</sub> = C<sub>0</sub>(n) such that $`K\le C_0M_1^\sharp(\kappa_1,\varepsilon_1,\lambda_1;\frac12)`$ if Λρ ≤ 1, Λ ≥ 4L, Λ ≥ 2L/λ<sub>1</sub>, $`\Lambda^2\ge4(L^2+A_0)/\varepsilon_1`$.*

*(b) Let 1 ≤ r < n. For all tolerances $`(\kappa_{r+1},\varepsilon_{r+1},\lambda_{r+1})`$ there are tolerances $`(\kappa_r,\varepsilon_r,\lambda_r)`$, a number γ<sub>r</sub> ∈ (0,1], and for each τ ∈ (0,1] a constant C<sub>τ</sub>, such that for all c<sub>\*</sub> ∈ (0,½]*
```math
M_r^\sharp(\kappa_r,\varepsilon_r,\lambda_r;c_*)\le C_\tau+\tau K+C_\tau M_{r+1}^\sharp(\kappa_{r+1},\varepsilon_{r+1},\lambda_{r+1};\gamma_rc_*).
```
*$`(\kappa_r,\varepsilon_r,\lambda_r)`$ and γ<sub>r</sub> depend only on n, p and $`(\kappa_{r+1},\varepsilon_{r+1},\lambda_{r+1})`$, and C<sub>τ</sub> only on these data and τ; they do not depend on $`\rho,\Lambda,L,A_0,K,c_*`$.*

*Proof.* Without (W5) these are Lemma 7 and Proposition 6(a) of [P] (with I = {p}; for 2 ≤ r ≤ n−1 the condition (r−1)p < 2r there follows from $`p<\frac{2(n-1)}{n-2}\le\frac{2r}{r-1}`$, and p < 4). We only have to see that the proofs in [P] respect (W5).

(a) In the proof of Lemma 7 of [P] the function ∑f<sub>θ</sub> is regarded as a wave of index 1 in the frequency variable $`z=(-\eta/A_1^2,\xi/A_1)`$, with s = Λρ/(2A<sub>1</sub>), $`w(z)=(|\xi|^2-\eta)/A_1^2`$, and (W4) holds with Tz = (ξ,η), ζ = 0. So (W5) holds with
D<sub>0</sub> = A<sub>1</sub>, c<sub>\*</sub> = ½.

(b) In the proof of Proposition 6(a) of [P] one starts with one system F<sub>1</sub>, …, F<sub>r</sub>, and other systems, to which the definition of M<sub>r+1</sub> is applied, occur only at one place: Section 9 of [P], the proof of Lemma 14 (`lem:raise`). (The constant K enters through (2.4), which holds for all waves.) The waves
$`𝖠_h,𝖠_l,𝖠_{h_j}`$ of the new system are formed as follows. Every component of a new function is obtained from a component f<sub>θ</sub><sup>ω</sup> of a piece of one of the given F<sub>j</sub> (𝖠<sub>h</sub>, 𝖠<sub>l</sub> from F<sub>i</sub>, 𝖠<sub>h<sub>j</sub></sub> from F<sub>j</sub>) by finitely many operations of the following kinds:
a multiplier depending on ω and on additional parameters (the letters g<sub>ℓ</sub>(D)/μ, the modulations $`e(vw(D)/(\varepsilon s^2))`$, the windows in g, the localisation in z, the derivative ∂<sub>ν</sub>, the slots); a translation; the multiplication with a constant and with a character e(−z<sub>ref</sub>·x), z<sub>ref</sub> depending on
the component; and at the end the linear change of the frequency variable which is common to all r+1 functions. Altogether (Sections 9.1-9.4 of [P]) the frequency 𝐳 of a component of the new function corresponds to the frequency
```math
z=z_{\rm ref}+\alpha R\,𝖴\Gamma𝐳
```
of the component f<sub>θ</sub><sup>ω</sup>, with matrices 𝖴, Γ and numbers α, R > 0 that are the same for all components, all θ and all r+1 functions, and the new w is $`w_{\rm new}(𝐳)=w^\omega(z)/(\alpha R)^2`$, as an identity between polynomials in 𝐳.

We check that this polynomial is the function (2.2) of the new wave, with its new index and its new β; the letters are those of Sections 9.1 and 9.5 of [P]. The wave 𝖠<sub>h</sub> has the index i and comes from F<sub>i</sub>; 𝖠<sub>l</sub> has the index r+1 and comes from F<sub>i</sub>; 𝖠<sub>h<sub>j</sub></sub> has the index j and comes from F<sub>j</sub>.
Their sets Θ are subsets of the old ones, and ρ, Λ, L, A<sub>0</sub> and the caps are unchanged. Let 𝖰 = αR 𝖴Γ, let g<sub>•</sub> be the reference label of the window (g<sub>i</sub> for h, $`g_{r+1}=g_i+RBd_0`$ for l, g<sub>j</sub> for h<sub>j</sub>), and write $`g^\omega(z_{\rm ref})=g_\bullet+R\,𝗀`$. By (2.2), with the old index i<sub>0</sub>,
```math
w^\omega(z_{\rm ref}+𝖰𝐳)=w^\omega(z_{\rm ref})+\frac1{\beta_{i_0}}(e_{i_0}+2\beta_{i_0}g_\bullet)\cdot𝖰𝐳+2R\,𝗀\cdot𝖰𝐳+𝐳^T𝖰^TB𝖰𝐳 .
```
Divide by (αR)<sup>2</sup>. The last term becomes 𝐳<sup>T</sup> B<sub>new</sub> 𝐳, and the third one 2g<sub>0,new</sub>·𝐳 with $`g_{0,\rm new}=\alpha^{-1}\Gamma^T𝖴^T𝗀`$. For the second one use $`(e_i+2\beta_ig_i)^T𝖴=\beta_iR\,e_i^T`$, $`(e_i+2\beta_ig_{r+1})^T𝖴=\beta_iR\,𝐦_{r+1}^T`$, $`(e_j+2\beta_jg_j)^T𝖴=e_j^T`$ for j ≠ i,
and $`𝐦_k^T\Gamma=\alpha e_k^T`$ for k ≤ r+1 (𝐦<sub>k</sub> = e<sub>k</sub> for k ≤ r). It becomes 𝐳<sub>i</sub> for 𝖠<sub>h</sub>, 𝐳<sub>r+1</sub> for 𝖠<sub>l</sub>, and 𝐳<sub>j</sub>/(β<sub>j</sub> R) for 𝖠<sub>h<sub>j</sub></sub>, that is 𝐳<sub>k</sub>/β<sub>k</sub>′ with the new index k. So w<sup>ω</sup>(z)/(αR)<sup>2</sup> is the function (2.2) of the new wave.

If (W5) holds for the given system
with T, D<sub>0</sub>, ζ<sub>j</sub><sup>ω</sup>, then
```math
Tz+\zeta_j^\omega=T_{\rm new}𝐳+\zeta_{\rm new},\quad T_{\rm new}=\alpha R\,T\,𝖴\Gamma,\quad\zeta_{\rm new}=\zeta_j^\omega+Tz_{\rm ref},\qquad w_{\rm new}(𝐳)=\frac{|\xi|^2-\eta}{(\alpha RD_0)^2},\ (\xi,\eta)=T_{\rm new}𝐳+\zeta_{\rm new}.
```
T<sub>new</sub> is the map for which (W4) is verified in Section 9.5 of [P]. The new separation parameter is s′ = α<sub>1</sub>s/R. So (W5) holds for the new system with $`D_{0,\rm new}=\alpha RD_0`$, and $`s'D_{0,\rm new}=\alpha\alpha_1sD_0=\alpha\alpha_1c_*\Lambda\rho`$. (R, s′ and D<sub>0,new</sub> depend on the depth and on the windows, but the product s′D<sub>0,new</sub> does not.) The numbers α, α<sub>1</sub> ∈ (0,1] are chosen in [P, Section 9.6]
depending only on n, I and the tolerances of rank r+1; the conditions on them are in [P, Section 9.5]. They do not depend on τ, on the depth, on the windows, on the β<sub>j</sub>, or on δ and the tolerances of rank r, which are chosen later. Put γ<sub>r</sub> = αα<sub>1</sub>. □

### 2.4 The top rank

**Theorem 2.7.** *Let n ≥ 3, $`2<p<\frac{2(n-1)}{n-2}`$. There are tolerances (κ,ε,λ), depending only on n, p, and for every τ ∈ (0,1] a constant C<sub>τ</sub> = C(n,p,τ), such that*
```math
M_n^\sharp(\kappa,\varepsilon,\lambda;c_*)\le C_\tau+\tau K
```
*for all c<sub>\*</sub> ∈ (0,½], L ≥ 1, A<sub>0</sub> > 0, 0 < ρ ≤ 1 and all Λ ≥ 1 with Λρ ≤ 1 and Λ ≥ L/(c<sub>\*</sub> λ).*

*Proof of Theorem 1 from Theorem 2.7.* For p = 2 use Plancherel's theorem and the bounded overlap of the caps. Let $`2<p<\frac{2(n-1)}{n-2}`$ and let p<sub>0</sub> be the midpoint of p and $`\frac{2(n-1)}{n-2}`$. In what follows the exponent is p<sub>0</sub>, and 2L, 2A<sub>0</sub> take the place of L, A<sub>0</sub>.
Let $`(\kappa_n,\varepsilon_n,\lambda_n)`$ be the tolerances of Theorem 2.7, and for r = n−1, …, 1 let $`(\kappa_r,\varepsilon_r,\lambda_r)`$ and γ<sub>r</sub> be given by Proposition 2.6(b). Let c<sub>\*,1</sub> = ½, $`c_{*,r+1}=\gamma_rc_{*,r}`$. All these numbers depend only on n, p<sub>0</sub>. Now fix Λ, depending on n, p<sub>0</sub>, L, A<sub>0</sub>, so large
that the conditions of Proposition 2.6(a) and $`\Lambda\ge2L/(c_{*,n}\lambda_n)`$ hold. If Λρ > 1, then K ≤ C. If Λρ ≤ 1, then for all $`\tau_1,\dots,\tau_n\in(0,1]`$
```math
K\le C_0M_1^\sharp\le C_0\big(C_{\tau_1}+\tau_1K+C_{\tau_1}(C_{\tau_2}+\tau_2K+C_{\tau_2}(\cdots(C_{\tau_n}+\tau_nK)\cdots))\big).
```
Choose $`\tau_1,\tau_2,\dots,\tau_n`$ one after the other so that τ<sub>r</sub> times the product of the constants in front of it is at most $`\frac1{2n}`$. Then K ≤ C+½K, and K ≤ 2C, since K < ∞. Here C does not depend on ρ. Fact 2.1 gives (1.1). □

*Proof of Corollary 2.* This is the deduction of Corollary C from Theorems A and B in [P, Section 2.1]; it is valid for every exponent for which the statement of Theorem 1 is known. □

It remains to prove Theorem 2.7.


## 3. Coordinates in a special system of rank n

From here to the end of Section 10 we fix n ≥ 3, $`2<p<\frac{2(n-1)}{n-2}`$, i.e. $`1<q<q_m:=\frac{n-1}{n-2}\le2`$, and a special system F<sub>1</sub>, …, F<sub>n</sub> of rank n with tolerances (κ,ε,λ), m(F<sub>i</sub>) ≤ 1, with T, D<sub>0</sub>, c<sub>\*</sub> as in Definition 2.5, and with Λρ ≤ 1,
Λ ≥ L/(c<sub>\*</sub> λ). We assume that no f<sub>θ</sub> vanishes and that no Θ<sub>F<sub>i</sub></sub> is empty, and put $`E=\sum_iE(F_i)`$. **C, c > 0 denote constants that depend only on n, p** and on parameters which are chosen depending on n, p only (μ, C<sub>w</sub>, the exponents of Section 9.1, the tolerances). They never depend on $`\rho,\Lambda,L,A_0,s,\beta_i,c_*,K`$, on the matrix B,
the number of caps, the functions, or the level α below. In this section we need
```math
\kappa\le\frac1{64\sqrt n},\qquad\lambda\le\tfrac14 .
```

**3.1 The positions a.** Write $`Tz=(T_\xi z,T_\eta z)`$ with a d×n matrix T<sub>ξ</sub> and a row T<sub>η</sub>, and put $`ℒ=D_0^{-1}T_\xi^T`$ (an n×d matrix), $`c_\theta=\theta/D_0\inℝ^d`$, and for a component ω of F<sub>i</sub>
```math
a^\omega(z)=\xi/D_0=ℒ^Tz+a_0^\omega,\qquad(\xi,\eta)=Tz+\zeta_i^\omega .
```
By (W4), (W5) and the lower bound for Λ, for z ∈ Z<sub>θ</sub><sup>ω</sup> and θ ≠ θ′ in Θ<sub>F<sub>i</sub></sub>
```math
|a^\omega(z)-c_\theta|\le\frac{L\rho}{D_0}=\frac{Ls}{c_*\Lambda}\le\lambda s,\qquad|c_\theta-c_{\theta'}|=\frac{\Lambda\rho\,\mathrm{dist}(\theta,\theta')}{D_0}=\frac{s\,\mathrm{dist}(\theta,\theta')}{c_*}\ge2s .\qquad(3.1)
```
The function $`w_i^\omega(z)=|a^\omega(z)|^2-\eta/D_0^2`$ has the quadratic part z<sup>T</sup> Bz, hence B = ℒℒ<sup>T</sup> and ‖ℒ‖ ≤ κ<sup>1/2</sup>. Its gradient is $`e_i/\beta_i+2g^\omega(z)`$ by (2.2). Therefore
```math
\frac{e_i}{\beta_i}+2g^\omega(z)=2ℒa^\omega(z)+N_0,\qquad N_0:=-D_0^{-2}T_\eta^T,\qquad(3.2)
```
for all i, all components ω of F<sub>i</sub> and all z ∈ ℝ<sup>n</sup>, with one and the same vector N<sub>0</sub>.

**3.2 The vector ν.** Since T is invertible, there is exactly one ν ∈ ℝ<sup>n</sup> with ℒ<sup>T</sup> ν = 0 and N<sub>0</sub>·ν = 1, and ker ℒ<sup>T</sup> = ℝν. By (3.2)
```math
\Big(\frac{e_i}{\beta_i}+2g^\omega(z)\Big)\cdot\nu=1\quad\text{for all }i,\omega,z,\qquad|\nu|\le2\sqrt n .\qquad(3.3)
```
For the bound choose for each i a component and z in its spectrum, so that |g| ≤ κ. The matrix with the rows e<sub>i</sub> + 2β<sub>i</sub> g differs from I by a matrix of norm ≤ 2κ√n ≤ ½, and it maps ν to (β<sub>1</sub>,…,β<sub>n</sub>), a vector of length ≤ √n.

**3.3 The hyperplanes H<sub>i</sub> and the maps U<sub>i</sub>.** For each i fix $`\theta_i\in\Theta_{F_i}`$ and put
```math
n_i=2ℒc_{\theta_i}+N_0,\qquad g_i^*=\tfrac12(n_i-e_i/\beta_i),\qquad g_\theta=g_i^*+ℒ(c_\theta-c_{\theta_i})\ (\theta\in\Theta_{F_i}),\qquad H_i=n_i^\perp .
```
By (3.2) and (3.1), $`g^\omega(z)-g_\theta=ℒ(a^\omega(z)-c_\theta)`$ has length ≤ λs for z ∈ Z<sub>θ</sub><sup>ω</sup>. (From now on g<sub>θ</sub> is this vector.) So
```math
|g_\theta|\le2\kappa,\qquad|g_i^*|\le2\kappa,\qquad|\beta_in_i-e_i|\le4\kappa,\qquad n_i\cdot\nu=1 .\qquad(3.4)
```
As ν ∉ H<sub>i</sub>, the restriction of ℒ<sup>T</sup> to H<sub>i</sub> is a bijection onto ℝ<sup>d</sup>. Let
```math
U_i=(ℒ^T|_{H_i})^{-1}:ℝ^d\to H_i\subsetℝ^n .
```
There are an orthonormal basis 𝖺<sub>1</sub>, …, 𝖺<sub>d</sub> of ℝ<sup>d</sup>, an orthonormal basis 𝖻<sub>1</sub>, …, 𝖻<sub>d</sub> of H<sub>i</sub> and numbers u<sub>1</sub>, …, u<sub>d</sub> > 0 with $`U_i𝖺_j=u_j𝖻_j`$. (They depend on i. Since ‖ℒ‖ ≤ 1, u<sub>j</sub> ≥ 1. There is no upper bound for the u<sub>j</sub>, and none will be needed.)

**3.4 The main identity.** Let z, z′ ∈ ℝ<sup>n</sup> and let ω be a component of F<sub>i</sub>. With $`\Delta a=a^\omega(z')-a^\omega(z)=ℒ^T\Delta z`$ we have
```math
\Delta z=U_i\Delta a+\tau\nu,\qquad\tau=\Delta w-(g+g'-2g_i^*)\cdot\Delta z .\qquad(3.5)
```
Indeed $`ℒ^T(\Delta z-U_i\Delta a)=0`$, so $`\Delta z=U_i\Delta a+\tau\nu`$ with some τ, and multiplication by n<sub>i</sub> gives $`\tau=n_i\cdot\Delta z=\Delta z_i/\beta_i+2g_i^*\cdot\Delta z`$. Now use (2.3). If |g|, |g′| ≤ 2κ, then $`|\tau\nu|\le2\sqrt n(|\Delta w|+8\kappa|\Delta z|)\le2\sqrt n|\Delta w|+\frac14|\Delta z|`$, and so
```math
\tfrac34|\Delta z|\le|U_i\Delta a|+2\sqrt n\,|\Delta w|,\qquad|U_i\Delta a|\le\tfrac54|\Delta z|+2\sqrt n\,|\Delta w| .\qquad(3.6)
```
So the points U<sub>i</sub> a<sup>ω</sup>(z) of H<sub>i</sub> are, up to the error |Δw|, a bi-Lipschitz image of the frequencies z, uniformly in all parameters. This is why the following slabs are the right objects.

**3.5 Slabs.** Let D ∈ H<sub>i</sub> be a unit vector, b ∈ ℝ, r > 0. The set
```math
\mathrm{Sl}(D,b,r)=\{\theta\in\Theta_{F_i}:|D\cdot U_ic_\theta-b|\le r\}
```
is called a *slab of scale r* for the index i, and D its direction. It is **admissible** if s|U<sub>i</sub><sup>T</sup> D| ≤ r. For a slab and θ ∈ Sl(D,b,r), z ∈ Z<sub>θ</sub><sup>ω</sup>, by (3.1)
```math
D\cdot U_ia^\omega(z)-b=(D\cdot U_ic_\theta-b)+U_i^TD\cdot(a^\omega(z)-c_\theta),\qquad|U_i^TD\cdot(a^\omega(z)-c_\theta)|\le\lambda s|U_i^TD| .\qquad(3.7)
```
In terms of θ an admissible slab is the set of the points of Θ<sub>F<sub>i</sub></sub> between two parallel hyperplanes of ℝ<sup>d</sup>, whose distance is not smaller than 2c<sub>\*</sub> Λρ; this remark will not be used.

If a slab is admissible, then the slab with the same D, b and a larger r is also admissible. For all unit vectors D ∈ H<sub>i</sub>, by (3.4),
```math
|D\cdot e_i|\le4\kappa .\qquad(3.8)
```


## 4. Tools

**4.1 Heat kernel.** P<sub>t</sub> = e<sup>tΔ</sup> has the kernel $`p_t(x)=(4\pi t)^{-n/2}e^{-|x|^2/(4t)}`$. For f ≥ 0:

* (H1) $`P_{t'}f\ge(t/t')^{n/2}P_tf`$ for t′ ≥ t > 0;
* (H2) $`P_{2t}f(x+y)\ge c\,P_tf(x)`$ for |y| ≤ 4√t.

(H1) is clear. For (H2) use $`|x+y-z|^2\le2|x-z|^2+2|y|^2`$.

Let H = n+10 and $`J=\phi*(1+|\cdot|)^{-H}`$ with a Schwartz function ϕ ≥ 0, ϕ ≢ 0, such that ϕ̂ is supported in {|ζ| ≤ 1/100} (for instance ϕ = |ψ̌|<sup>2</sup> with ψ ∈ C<sub>c</sub><sup>∞</sup> supported in {|ζ| ≤ 1/200}). Then $`c(1+|y|)^{-H}\le J(y)\le C(1+|y|)^{-H}`$, and
Ĵ is supported in {|ζ| ≤ 1/100}. Let $`J_t(y)=t^{-n/2}J(y/\sqrt t)`$. The spectrum of J<sub>t</sub> lies in $`\{|\zeta|\le\frac1{100}t^{-1/2}\}`$, p<sub>t</sub> ≤ CJ<sub>t</sub>, and, splitting into |y| ∼ 2<sup>k</sup> √t,
```math
J_t*f\le C\sum_{k\ge0}2^{-(H-n)k}P_{4^kt}f\qquad(f\ge0).\qquad(4.1)
```
Let $`ℳf=\sup_{t>0}J_t*|f|`$. It dominates c sup<sub>t</sub> P<sub>t</sub>|f|, it is dominated by the Hardy-Littlewood maximal function, and so it is bounded on L<sup>r</sup>(ℝ<sup>n</sup>), 1 < r < ∞.

**4.2 Two facts about waves.**

**Lemma 4.1.** *Let F be a wave with the caps, T, s, B of one of the F<sub>i</sub>, and m(F) ≤ 2. (a) $`|F(x)|^2\le CJ_1*|F|^2(x)`$. (b) $`\|P_t|F|^2\|_\infty\le C`$ for $`t\ge\frac1{16}s^{-2}`$. (c) $`\int(ℳ|F|^2)^q\le CKE(F)`$.*

*Proof.* (a) By (W1) the spectrum of F<sup>ω</sup> lies in a ball of radius 1 with a centre z<sub>ω</sub>. So $`F^\omega=F^\omega*(e(z_\omega\cdot)\varphi)`$ with a fixed Schwartz function φ, and $`|F^\omega(x)|^2\le C\int|\varphi(y)||F^\omega(x-y)|^2dy`$. Integrate over ω and use |φ| ≤ CJ.

(b) $`|F|^2=\sum_{\theta,\theta'}\langle f_\theta,f_{\theta'}\rangle`$, and for θ ≠ θ′ the spectrum of ⟨f<sub>θ</sub>,f<sub>θ′</sub>⟩ lies in {|ζ| ≥ s dist(θ,θ′)} by (W3). On functions with spectrum in {|ζ| ≥ x} the operator P<sub>t</sub> has the norm $`\le Ce^{-ctx^2}`$ on L<sup>∞</sup>: one can multiply the symbol
$`e^{-4\pi^2t|\zeta|^2}`$ by a smooth cutoff that vanishes for |ζ| ≤ x/2. Since ts<sup>2</sup> ≥ 1/16, $`\|P_t|F|^2\|_\infty\le C\sum_{\theta,\theta'}e^{-c\,\mathrm{dist}(\theta,\theta')^2}\|f_\theta\|_\infty\|f_{\theta'}\|_\infty\le Cm(F)`$ by Schur's test and the bound for the number of θ′ with dist(θ,θ′) ≤ x.

(c) follows from the maximal theorem in L<sup>q</sup>, q > 1, and (2.4). □

**4.3 Multipliers.** Let σ be a bounded function on ℝ<sup>n</sup>, smooth on ℝ<sup>n</sup>∖{0}, with
```math
|y^\gamma\partial_y^\gamma\sigma(y)|\le A\qquad\text{for all }\gamma\in\{0,1\}^n,\ y\ne0 .\qquad(4.2)
```
Then the operator with the symbol σ is bounded on L<sup>r</sup>(ℝ<sup>n</sup>), 1 < r < ∞, with a norm ≤ C<sub>r,n</sub> A. This is the Marcinkiewicz multiplier theorem; see for instance Grafakos and Slavíková, *The Marcinkiewicz multiplier theorem revisited*, arXiv:1706.07201v1, Introduction, where it is stated with the
weaker hypothesis that the integrals of |∂<sup>γ</sup> σ| over dyadic rectangles in the variables y<sub>j</sub>, γ<sub>j</sub> = 1, are bounded by A, uniformly in the other variables. The norm of a multiplier operator on L<sup>r</sup> does not change if the symbol is composed with an invertible linear map. So it is enough to have (4.2) in *some* system of linear coordinates.

## 5. Enriched functions

Let μ ∈ (0,1) be a small constant, which is chosen in Section 6 depending on n, p only, and let C<sub>w</sub> ≥ 1 be a large constant depending on n only. Put
```math
w_0=C_ws^2 .
```
**5.1 Letters.** For the components ω of F<sub>i</sub> let
```math
𝔞_\ell^\omega(z)=\frac{g_\ell^\omega(z)}\mu\ (1\le\ell\le n),\qquad𝔞_{n+1}^\omega(z)=\frac{w^\omega(z)}{w_0} .
```
If Sl(D,b,r<sub>a</sub>) is an admissible slab for the index i and r<sub>a</sub> ≤ r<sub>−</sub>, we use for pieces f<sub>θ</sub> with θ in this slab one more letter
```math
𝔞_{n+2}^\omega(z)=\frac{D\cdot U_ia^\omega(z)-b}{C_wr_-} .
```

**Lemma 5.1.** *If C<sub>w</sub> is large (depending on n) and κ/μ is small (depending on n), then each operator 𝔞<sub>ℓ</sub>(D) has norm $`\le(2n+4)^{-1/2}`$, for ‖·‖<sub>\*</sub> and for ‖·‖<sub>2</sub>, on the functions whose components have their spectra in the sets Z<sub>θ</sub><sup>ω</sup>, θ fixed (and in the slab, if ℓ = n+2).*

*Proof.* Let χ ∈ C<sub>c</sub><sup>∞</sup> be a cutoff which is 1 on the unit ball. By (3.1), on Z<sub>θ</sub><sup>ω</sup> a linear form $`h\cdot(a^\omega(z)-c_\theta)`$, h ∈ ℝ<sup>d</sup>, is equal to $`\lambda s\,A((a^\omega(z)-c_\theta)/(\lambda s))`$ with A(x) = (h·x)χ(x). As $`a^\omega(z)=ℒ^Tz+a_0^\omega`$, the multiplier with this symbol is an integral, with the density
λsǍ(y), of translations of x by the vectors ℒy/(λs), y ∈ ℝ<sup>d</sup>, combined with unimodular factors that depend on ω and y. By Fact 2.3(a) its norms are ≤ Cλs|h|.
For ℓ ≤ n this gives, with $`g^\omega(z)=g_\theta+ℒ(a^\omega(z)-c_\theta)`$ and (3.4), a norm $`\le\mu^{-1}(2\kappa+C\lambda s)\le C\kappa/\mu`$. For ℓ = n+2 it gives with (3.7) a norm $`\le(r_a+C\lambda s|U_i^TD|)/(C_wr_-)\le C/C_w`$, because the slab is admissible and r<sub>a</sub> ≤ r<sub>−</sub>. For ℓ = n+1 we write $`w^\omega=\varepsilon s^2A(w^\omega/(\varepsilon s^2))`$, A(x) = xχ(x), and get
from Fact 2.3(b) a norm $`\le C\varepsilon s^2/w_0\le C/C_w`$. □

**5.2 Definition of F̂.** For a partial sum F of F<sub>i</sub> let
```math
\hat F=\big(𝔞_{\ell_1}(D)\cdots𝔞_{\ell_k}(D)F\big)_{(\ell_1,\dots,\ell_k)},
```
where (ℓ<sub>1</sub>,…,ℓ<sub>k</sub>) runs over all finite words, including the empty word, in the letters 1, …, n+1, or, for a partial sum over a subset of one slab, in the letters 1, …, n+2, if this is said. (The hat over a function in brackets or over F always has this meaning; Fourier transforms are written only for components.) Then |F| ≤ |F̂|, F ↦ F̂ is linear, and by
Lemma 5.1 and $`\sum_k(n+2)^k(2n+4)^{-k}=2`$
```math
\|\hat f_\theta\|_*^2\le2\|f_\theta\|_*^2,\qquad\|\hat f_\theta\|_2^2\le2\|f_\theta\|_2^2 .\qquad(5.1)
```
F̂ is again a wave of index i, with the same β<sub>i</sub>, caps, s, B, T, D<sub>0</sub> and labels; its Hilbert space is $`\ell^2(\text{words})\otimes L^2(\Omega_i)`$.

**Lemma 5.2.** (a) *Let F be a partial sum of F<sub>i</sub> and v = |F̂|<sup>2</sup> (words in n+1 or in n+2 letters). There are functions H<sub>ℓ</sub>, J<sub>0</sub> with |H<sub>ℓ</sub>| ≤ 2v, |J<sub>0</sub>| ≤ 4πv and*
```math
\partial_iv=\mu\sum_{\ell=1}^n\partial_\ell H_\ell+w_0J_0 .
```
(b) *Let κ ≤ μ/(8√n). For a in a finite set 𝒞 let $`\mathrm{Sl}(D_a,b_a,r_a)`$ be admissible slabs for the index i with r<sub>a</sub> ≤ r<sub>−</sub>, F<sub>a</sub> partial sums of F<sub>i</sub> over subsets of these slabs, and F̂<sub>a</sub> the enriched functions with n+2 letters. Let D<sub>\*</sub> be a unit vector with |D<sub>a</sub>−D<sub>\*</sub>| ≤ μ for all a ∈ 𝒞, and
$`S=\sum_{a\in𝒞}|\hat F_a|^2`$. There are functions H<sub>ℓ</sub>, J<sub>0</sub> with |H<sub>ℓ</sub>| ≤ C<sub>1</sub>S, |J<sub>0</sub>| ≤ CS, C<sub>1</sub> = 4√n+2, and*
```math
D_*\cdot\nabla S=\mu\sum_{\ell=1}^n\partial_\ell H_\ell+(r_-+w_0)J_0 .
```
*Part (a) holds for S as well (sum over a).*

*Proof.* Let G<sub>W</sub> denote the entry of F̂ with the word W, so $`v=\sum_W\langle G_W,G_W\rangle`$. On the Fourier side ⟨G<sub>W</sub>,G<sub>W</sub>⟩ is a superposition of products of the components at two frequencies z, z′ of the same component ω, and a derivative h·∇ gives the factor 2πi h·(z−z′). If this factor is multiplied by a sum
$`𝔞_\ell(z)+𝔞_\ell(z')`$ or by $`𝔞_\ell(z)-𝔞_\ell(z')`$, then we get $`2\,\mathrm{Re}\,\sum_W\langle G_{\ell W},G_W\rangle`$ or $`2i\,\mathrm{Im}\,\sum_W\langle G_{\ell W},G_W\rangle`$ in place of $`\sum_W\langle G_W,G_W\rangle`$, where ℓW is the word W with the letter ℓ in front. By the Cauchy-Schwarz inequality and since W ↦ ℓW is injective, $`|\sum_W\langle G_{\ell W},G_W\rangle|\le v`$.

(a) By (2.3), $`z_i-z_i'=-\beta_i\mu\sum_{\ell\le n}(𝔞_\ell(z)+𝔞_\ell(z'))(z-z')_\ell+\beta_iw_0(𝔞_{n+1}(z)-𝔞_{n+1}(z'))`$. So
```math
\partial_iv=-2\beta_i\mu\sum_{\ell\le n}\partial_\ell\,\mathrm{Re}\,\sum_W\langle G_{\ell W},G_W\rangle-4\pi\beta_iw_0\,\mathrm{Im}\,\sum_W\langle G_{(n+1)W},G_W\rangle .
```
(b) For one a, (3.5) gives for two frequencies of one component
```math
D_a\cdot(z-z')=C_wr_-(𝔞_{n+2}(z)-𝔞_{n+2}(z'))+(D_a\cdot\nu)\Big[w_0(𝔞_{n+1}(z)-𝔞_{n+1}(z'))-\mu\sum_{\ell\le n}(𝔞_\ell(z)+𝔞_\ell(z'))(z-z')_\ell+2g_i^*\cdot(z-z')\Big].
```
Hence, with $`v_a=|\hat F_a|^2`$ and the entries G<sub>W</sub> of F̂<sub>a</sub>,
```math
D_a\cdot\nabla v_a=-4\pi C_wr_-\mathrm{Im}\,\sum_W\langle G_{(n+2)W},G_W\rangle-4\pi(D_a\cdot\nu)w_0\,\mathrm{Im}\,\sum_W\langle G_{(n+1)W},G_W\rangle-2(D_a\cdot\nu)\mu\sum_{\ell\le n}\partial_\ell\,\mathrm{Re}\,\sum_W\langle G_{\ell W},G_W\rangle+2(D_a\cdot\nu)\sum_{\ell\le n}\partial_\ell\big((g_i^*)_\ell v_a\big).
```
By (3.3) and (3.4), $`2|D_a\cdot\nu|\le4\sqrt n`$ and $`2|D_a\cdot\nu||g_i^*|\le8\sqrt n\,\kappa\le\mu`$. Finally $`D_*\cdot\nabla v_a=D_a\cdot\nabla v_a+\sum_\ell\partial_\ell((D_*-D_a)_\ell v_a)`$, and |D<sub>\*</sub> − D<sub>a</sub>| ≤ μ. Add over a ∈ 𝒞. □

All functions v, H<sub>ℓ</sub>, J<sub>0</sub> here are bounded, integrable and smooth, because the spectra of the components lie in bounded sets.


## 6. Local inequalities at one scale

**Lemma 6.1.** *Let k ≥ 2, $`0<𝖺<\frac1{k-1}`$, C<sub>1</sub>, C<sub>2</sub> ≥ 1. There is $`\mu_0=\mu_0(n,k,𝖺,C_1,C_2)\in(0,1)`$ with the following property. Let h<sub>1</sub>, …, h<sub>n</sub> be a basis of ℝ<sup>n</sup>, such that the matrix 𝖧 with the columns h<sub>j</sub> satisfies $`\|𝖧\|+\|𝖧^{-1}\|\le C_2`$, and let
$`\Delta'=\sum_j(h_j\cdot\nabla)^2`$, P′<sub>σ</sub> = e<sup>σΔ′</sup>. Let v<sub>1</sub>, …, v<sub>k</sub> ≥ 0 be bounded, integrable and smooth functions on ℝ<sup>n</sup>, v<sub>l</sub> ≢ 0. Suppose that for every j ∈ {1,…,n} there is an index ι(j) ∈ {1,…,k} (the map ι need not be injective or surjective) with*
```math
h_j\cdot\nabla v_{\iota(j)}=\mu\sum_{\ell=1}^n\partial_\ell H_{j\ell}+\varpi J_j,\qquad|H_{j\ell}|\le C_1v_{\iota(j)},\ |J_j|\le C_3v_{\iota(j)},\qquad(6.1)
```
*where 0 < μ ≤ μ<sub>0</sub>, ϖ ≥ 0, and H<sub>jℓ</sub>, J<sub>j</sub> are bounded and smooth. Then for all t > 0 and x ∈ ℝ<sup>n</sup>*
```math
P'_t\Big(\prod_{l=1}^kv_l^{𝖺}\Big)(x)\le2e^{C\varpi^2t}\prod_{l=1}^k\big(P_t'v_l(x)\big)^{𝖺},\qquad C=C(n,k,𝖺,C_1,C_2,C_3).
```

So the exponent may be larger than the exponent 1/k of Hölder's inequality, because in each of the n directions one of the k functions is almost constant.

*Proof.* Constants in this proof depend on $`n,k,𝖺,C_1,C_2,C_3`$. Let $`\nabla'=(h_1\cdot\nabla,\dots,h_n\cdot\nabla)`$, so Δ′ = ∇′·∇′. For σ > 0 let $`v_l(\sigma)=P'_\sigma v_l>0`$, $`𝗁_{j\ell}(\sigma)=P'_\sigma H_{j\ell}`$, $`𝗁_{j0}(\sigma)=P'_\sigma J_j`$. Then $`|𝗁_{j\ell}|\le C_1v_{\iota(j)}`$, $`|𝗁_{j0}|\le C_3v_{\iota(j)}`$, and (6.1) holds for the evolutions. Put
```math
X_l=\nabla'\log v_l=(X_{l1},\dots,X_{ln}),\qquad V=\prod_lv_l^{𝖺},\qquad\varphi_{j\ell}=𝗁_{j\ell}/v_{\iota(j)}\ (1\le j,\ell\le n),\qquad\Psi=V\Big(1-\eta\sum_{j,\ell}\varphi_{j\ell}^2\Big)
```
with $`0<\eta\le(2n^2C_1^2)^{-1}`$, so that ½V ≤ Ψ ≤ V.

*The function V.* Since $`\partial_\sigma\log v_l=\Delta'\log v_l+|X_l|^2`$,
```math
(\partial_\sigma-\Delta')V=V\sum_{j=1}^nQ(X_{1j},\dots,X_{kj}),\qquad Q(x_1,\dots,x_k)=𝖺\sum_lx_l^2-𝖺^2\Big(\sum_lx_l\Big)^2 .
```
For any index l<sub>0</sub>, $`(\sum_{l\ne l_0}x_l)^2\le(k-1)\sum_{l\ne l_0}x_l^2`$, and 𝖺(k−1) < 1. Hence there are c<sub>Q</sub>, C<sub>Q</sub> > 0, depending on k, 𝖺, with $`Q(x)\ge c_Q\sum_lx_l^2-C_Qx_{l_0}^2`$. We use this in the direction j with l<sub>0</sub> = ι(j).

*The correction.* For solutions 𝗁, v > 0 of the heat equation $`(\partial_\sigma-\Delta')(𝗁/v)=2\nabla'(𝗁/v)\cdot\nabla'\log v`$. Therefore
```math
(\partial_\sigma-\Delta')\Psi=\Big(1-\eta\sum\varphi_{j\ell}^2\Big)(\partial_\sigma-\Delta')V+\eta V\sum_{j,\ell}\Big(2|\nabla'\varphi_{j\ell}|^2-4\varphi_{j\ell}\nabla'\varphi_{j\ell}\cdot X_{\iota(j)}+4\varphi_{j\ell}\nabla'\varphi_{j\ell}\cdot\nabla'\log V\Big),
```
and with |φ<sub>jℓ</sub>| ≤ C<sub>1</sub>, $`|\nabla'\log V|\le𝖺\sum|X_l|`$,
```math
(\partial_\sigma-\Delta')\Psi\ge V\Big[\tfrac12c_Q\sum_l|X_l|^2-C_Q\sum_jX_{\iota(j)j}^2+\eta\sum_{j,\ell}|\nabla'\varphi_{j\ell}|^2-C\eta\sum_l|X_l|^2\Big].\qquad(6.2)
```
*The almost constant directions.* By (6.1) for the evolutions
```math
X_{\iota(j)j}=\frac{h_j\cdot\nabla v_{\iota(j)}}{v_{\iota(j)}}=\mu\sum_\ell\big(\partial_\ell\varphi_{j\ell}+\varphi_{j\ell}\,\partial_\ell\log v_{\iota(j)}\big)+\varpi\varphi_{j0},\qquad|\varphi_{j0}|\le C_3 .
```
As |∇f| ≤ C|∇′f|, $`X_{\iota(j)j}^2\le C\mu^2\big(\sum_\ell|\nabla'\varphi_{j\ell}|^2+|X_{\iota(j)}|^2\big)+C\varpi^2`$. Choose first η so small that the last term in (6.2) is at most $`\frac18c_Q\sum|X_l|^2`$, and then μ<sub>0</sub> so small that for μ ≤ μ<sub>0</sub> the terms with μ<sup>2</sup> are at most $`\frac12\eta\sum|\nabla'\varphi_{j\ell}|^2+\frac18c_Q\sum|X_l|^2`$. (These choices do not depend on C<sub>3</sub>.) Then
```math
(\partial_\sigma-\Delta')\Psi\ge-C\varpi^2V\ge-2C\varpi^2\Psi .
```
*Conclusion.* So $`\sigma\mapsto e^{2C\varpi^2\sigma}P'_{t-\sigma}\Psi(\sigma)(x)`$ is non-decreasing on (0,t). (Differentiate $`\int p'_{t-\sigma}(x-y)\Psi(\sigma,y)\chi(y/\varrho)dy`$ with a cutoff χ ≥ 0; Ψ is bounded, and the terms with derivatives of χ tend to 0 for ϱ → ∞, locally uniformly in σ ∈ (0,t).) For σ → t the limit is
$`e^{2C\varpi^2t}\Psi(t,x)\le e^{2C\varpi^2t}\prod(P'_tv_l(x))^{𝖺}`$. For σ → 0 Fatou's lemma and Ψ ≥ ½V give the lower bound $`\frac12P'_t(\prod v_l^{𝖺})(x)`$. □

**Remark (the hypothesis $`𝖺<\frac1{k-1}`$ and the order of the choices).** This remark is taken from the audit of Sections 1 to 6 (`AUDIT-ALL-DIMENSIONS-A.md`); it is not used in the proofs. Let $`v_l(y)=\exp(-|\pi_l(y-y_0)|^2/w^2)`$ with orthogonal projections π<sub>l</sub> and w > 0. Let m<sub>1</sub>, …, m<sub>n</sub> be the eigenvalues of 𝖺 ∑<sub>l</sub> π<sub>l</sub>, and z<sub>1</sub>, …, z<sub>n</sub> the coordinates of y<sub>0</sub> in an orthonormal basis of eigenvectors.
Gaussian integrals give
```math
\frac{P_1\big(\prod_lv_l^{𝖺}\big)(0)}{\prod_l\big(P_1v_l(0)\big)^{𝖺}}=c\,\exp\Big(\sum_{j=1}^n\frac{4m_j(m_j-1)}{(4+w^2)(4m_j+w^2)}\,z_j^2\Big),
```
where c > 0 does not depend on y<sub>0</sub>. This is bounded in y<sub>0</sub> only if m<sub>j</sub> ≤ 1 for all j. (These v<sub>l</sub> are not integrable, but the proof above uses only that the v<sub>l</sub> are bounded; one can also multiply them by $`\exp(-\epsilon(1+|y|^2)^{1/2})`$, take ϖ = ϵ, and let ϵ → 0.)
Let k = n, h<sub>j</sub> = e<sub>j</sub>, ι(j) = j. If π<sub>l</sub> is the projection along e<sub>l</sub>, then (6.1) holds with right side 0, and $`\sum_l\pi_l=(k-1)I`$; so $`𝖺\le\frac1{k-1}`$ is necessary. If we replace π<sub>2</sub> by the projection along the unit vector in the plane of e<sub>1</sub>, e<sub>2</sub> that has the angle μ with e<sub>2</sub>, then (6.1) still holds with this μ, and the largest eigenvalue of ∑<sub>l</sub> π<sub>l</sub> is k − 1 + sin μ.
So $`\sin\mu_0\le\frac1{𝖺}-(k-1)`$, and μ<sub>0</sub> has to tend to 0 when $`𝖺\to\frac1{k-1}`$. This is why μ is chosen after the number ω<sub>0</sub> in the next paragraph.

**Exponents.** Let $`\omega_0\in(0,\frac1{2n})`$ be a number depending on n, p only (chosen in Section 9.1) and
```math
𝖺'=\frac1{n-1}-\omega_0,\qquad𝖺''=\frac1{n-2}-\omega_0 .
```
Now μ is fixed: it is the smaller one of the two numbers μ<sub>0</sub> which Lemma 6.1 gives for k = n, 𝖺 = 𝖺′ and for k = n−1, 𝖺 = 𝖺″, both with C<sub>1</sub> = 4√n+2 and with a constant C<sub>2</sub> = C<sub>2</sub>(n) for which the bases in the proofs below are admitted. (For n = 3 and k = 2: 𝖺″ < 1.) We have w<sub>0</sub><sup>2</sup>t ≤ C and r<sub>−</sub><sup>2</sup>t ≤ C in the applications.

**Corollary 6.2** (n waves). *Let G<sub>i</sub> be a partial sum of F<sub>i</sub>, 1 ≤ i ≤ n, and Ĝ<sub>i</sub> the enriched functions with n+1 letters. Let C<sub>3</sub>′ ≥ 1 and t > 0 with w<sub>0</sub><sup>2</sup>t ≤ C<sub>3</sub>′. Then for every x ∈ ℝ<sup>n</sup>*
```math
P_t\Big(\prod_{i=1}^n|G_i|^{2𝖺'}\Big)(x)\le C\prod_{i=1}^n\big(P_t|\hat G_i|^2(x)\big)^{𝖺'},\qquad C=C(n,p,C_3') .\qquad(6.3)
```
*Proof.* We may assume that no G<sub>i</sub> vanishes. Apply Lemma 6.1 with h<sub>j</sub> = e<sub>j</sub>, $`v_j=|\hat G_j|^2`$, ι(j) = j, ϖ = w<sub>0</sub>; (6.1) is Lemma 5.2(a). □

**Corollary 6.3** (one wave cut into slabs, and n−2 other waves). *Let 1 ≤ i ≤ n, and let $`F_a,D_a,r_-,D_*`$ (a ∈ 𝒞) and $`S=\sum_{a\in𝒞}|\hat F_a|^2`$ be as in Lemma 5.2(b), D<sub>\*</sub> being one of the D<sub>a</sub>. There is an index j<sub>0</sub> ≠ i, depending on D<sub>\*</sub> only, such that for all partial sums G<sub>l</sub> of F<sub>l</sub>, l ≠ i, j<sub>0</sub>, for t > 0 with $`(r_-^2+w_0^2)t\le C_3'`$, and for all
x ∈ ℝ<sup>n</sup> and measurable sets A ⊂ B(x,2√t)*
```math
\frac1{|B(x,\sqrt t)|}\int_AS^{𝖺''}\prod_{l\ne i,j_0}|G_l|^{2𝖺''}\le C\big(P_tS(x)\big)^{𝖺''}\prod_{l\ne i,j_0}\big(P_t|\hat G_l|^2(x)\big)^{𝖺''},\qquad C=C(n,p,C_3') .\qquad(6.4)
```
*Proof.* As D<sub>\*</sub> ∈ H<sub>i</sub>, $`|D_*\cdot e_i|\le4\kappa\le\frac1{16}`$ by (3.8). So there is j<sub>0</sub> ≠ i with $`|D_*\cdot e_{j_0}|\ge\frac1{2\sqrt n}`$. The vectors h<sub>l</sub> = e<sub>l</sub> (l ≠ j<sub>0</sub>) and $`h_{j_0}=D_*`$ form a basis, and $`\|𝖧\|+\|𝖧^{-1}\|\le C_2(n)`$. We apply Lemma 6.1 to the k = n−1 functions S and |Ĝ<sub>l</sub>|<sup>2</sup>, l ≠ i, j<sub>0</sub>. In the direction e<sub>l</sub>, l ≠ i, j<sub>0</sub>, the function
|Ĝ<sub>l</sub>|<sup>2</sup> satisfies (6.1) by Lemma 5.2(a), with ϖ = w<sub>0</sub>; in the direction e<sub>i</sub> the function S does, by the last statement of Lemma 5.2; and in the direction D<sub>\*</sub> again S, by Lemma 5.2(b), with ϖ = r<sub>−</sub> + w<sub>0</sub>. (Lemma 6.1 has only one number ϖ: take ϖ = r<sub>−</sub> + w<sub>0</sub> in all directions, and in the directions e<sub>l</sub>, e<sub>i</sub> the function $`\frac{w_0}{r_-+w_0}J_j`$ in place of J<sub>j</sub>.) (If one of the functions is zero, there is nothing to prove.) So for all t′ ≤ t
```math
P'_{t'}\Big(S^{𝖺''}\prod_{l\ne i,j_0}|\hat G_l|^{2𝖺''}\Big)(x)\le C\big(P'_{t'}S(x)\big)^{𝖺''}\prod_{l\ne i,j_0}\big(P'_{t'}|\hat G_l|^2(x)\big)^{𝖺''} .
```
The kernel of P′<sub>t′</sub> is $`(4\pi t')^{-n/2}|\det𝖧|^{-1}e^{-|𝖧^{-1}x|^2/(4t')}`$. With t′ = t/‖𝖧‖<sup>2</sup>, which is ≤ t because ‖𝖧‖ ≥ 1, we have $`|𝖧^{-1}x|^2/t'\ge|x|^2/t`$, so the kernel is ≤ Cp<sub>t</sub>, and it is ≥ ct<sup>−n/2</sup> for |x| ≤ 2√t. □


## 7. Waves that are light in all slabs

The following proposition contains the gain. It is the only place where the curvature is used at all smaller frequencies at once.

**Proposition 7.1.** *Let ε′ ∈ (0,q−1), β ∈ (0,2], r<sub>+</sub> ∈ [2s,1]. There are ε<sub>0</sub> = ε<sub>0</sub>(n) > 0 and constants C, α<sub>0</sub>, depending on n, p, ε′ only, with the following property. Let $`\kappa\le\frac1{64\sqrt n}`$, λ ≤ ¼, ε ≤ ε<sub>0</sub>, Λ ≥ L/(c<sub>\*</sub> λ). Let F be a wave of index i with $`\Theta_F\subset\Theta_{F_i}`$, with the same $`\beta_i,s,B,T,D_0`$ as F<sub>i</sub>, satisfying (W5), and with m(F) ≤ 2. Suppose that
every admissible slab of scale r<sub>+</sub> (for the index i) has mass ≤ β with respect to F. Let 0 ≤ k ≤ 1, α ≥ α<sub>0</sub>, and let $`B_l=B(x_l,\sqrt{t_l})`$, l = 1, 2, …, be disjoint balls with*
```math
t_l\ge r_+^{-2},\qquad P_{t_l}|F|^2(x_l)\ge\alpha^{2-k}.
```
*Then*
```math
\sum_l|B_l|\le C\,\alpha^{-p+qk}\,\beta^{\,q-1-\varepsilon'}(K+1)E(F).\qquad(7.1)
```

The values of F lie in a Hilbert space L<sup>2</sup>(Ω) which may be different from the one of F<sub>i</sub>; (3.1)-(3.7) hold for F with the same $`ℒ,N_0,\nu,g_i^*,U_i,c_\theta`$.

*Proof.* In the proof there are constants $`C_4,C_5,C_6\ge1`$ that depend on n only. They are chosen in the order $`C_5\to C_6\to C_4\to\varepsilon_0`$; one can take $`C_5=4\sqrt d+\frac3{20}d^{3/2}`$, $`C_6=C_5+d+2dC_5`$, C<sub>4</sub> = C<sub>6</sub>, $`\varepsilon_0=(160\sqrt n\,C_4)^{-1}`$. Let R = r<sub>+</sub> / C<sub>4</sub>. We write $`U,𝖺_j,𝖻_j,u_j`$ for the objects of Section 3.3 with the index i, x<sub>j</sub> = x·𝖺<sub>j</sub> for x ∈ ℝ<sup>d</sup>, and $`J_{(R)}=J_{R^{-2}}`$; the spectrum of J<sub>(R)</sub> lies in {|ζ| ≤ R/100}.

**Step 1. Cells.** Let $`\ell_j=\max(R/u_j,s)`$, and divide ℝ<sup>d</sup> into the boxes (*cells*) $`Q=\{x:\ell_jk_j\le x_j<\ell_j(k_j+1),\ j=1,\dots,d\}`$, k ∈ ℤ<sup>d</sup>. Let F<sub>Q</sub> be the partial sum of F over the θ with c<sub>θ</sub> ∈ Q, m<sub>Q</sub> = m(F<sub>Q</sub>), E<sub>Q</sub> = E(F<sub>Q</sub>). Only the finitely many cells with F<sub>Q</sub> ≠ 0 are considered.

*If Q and Q′ are not neighbours (i.e. |k<sub>j</sub>−k<sub>j</sub>′| ≥ 2 for some j), then $`J_{(R)}*\langle F_Q,F_{Q'}\rangle=0`$.* Let z ∈ Z<sub>θ</sub><sup>ω</sup>, z′ ∈ Z<sub>θ′</sub><sup>ω</sup>, c<sub>θ</sub> ∈ Q, c<sub>θ′</sub> ∈ Q′. By (3.1), $`|\Delta a\cdot𝖺_j|\ge\ell_j-2\lambda s\ge\frac12\ell_j`$ for this j, so $`|U\Delta a|\ge\frac12u_j\ell_j\ge\frac12R`$. By (3.6) and (W1),
$`\frac54|\Delta z|\ge\frac12R-4\sqrt n\,\varepsilon s^2`$. As $`s\le\frac12r_+=\frac12C_4R`$ and s ≤ 1, the last term is at most $`2\sqrt nC_4\varepsilon R\le\frac14R`$, as ε ≤ ε<sub>0</sub>. So |Δz| ≥ ⅕R, and the spectrum of ⟨F<sub>Q</sub>,F<sub>Q′</sub>⟩ does not meet the one of J<sub>(R)</sub>.

Since each cell has at most 3<sup>d</sup> neighbours (including itself) and J ≥ 0,
```math
J_{(R)}*|F|^2\le3^d\sum_QJ_{(R)}*|F_Q|^2=3^d\sum_Q(h_Q^0+h_Q),\qquad h_Q^0=J_{(R)}*\sum_{c_\theta\in Q}|f_\theta|^2,\quad h_Q=J_{(R)}*\sum_{\theta\ne\theta';\,c_\theta,c_{\theta'}\in Q}\langle f_\theta,f_{\theta'}\rangle .\qquad(7.2)
```
The diagonal part is harmless:
```math
0\le h^0_Q\le Cm_Q,\qquad\sum_Qh_Q^0\le Cm(F)\le C .\qquad(7.3)
```
For the other part we have
```math
\int|h_Q|^q\le C(K+1)m_Q^{q-1}E_Q .\qquad(7.4)
```
Indeed $`h_Q=J_{(R)}*|F_Q|^2-h_Q^0`$; by Young's inequality and (2.4) $`\int(J_{(R)}*|F_Q|^2)^q\le C\int|F_Q|^p\le CKm_Q^{q-1}E_Q`$, and $`\int(h_Q^0)^q\le(Cm_Q)^{q-1}\int h_Q^0\le Cm_Q^{q-1}E_Q`$.

**Step 2. The frequencies of h<sub>Q</sub>.** Let ĥ<sub>Q</sub>(ζ) ≠ 0. Then |ζ| ≤ R/100 and ζ = z−z′ with $`z\in Z_\theta^\omega,z'\in Z_{\theta'}^\omega`$ for some ω, and θ ≠ θ′, c<sub>θ</sub>, c<sub>θ′</sub> ∈ Q. Put
```math
a_\zeta=ℒ^T\zeta=a^\omega(z)-a^\omega(z')\inℝ^d,\qquad𝒜\zeta=\sum_{j=1}^du_j^{-1}(a_\zeta)_j\,𝖻_j\in H_i,\qquad|𝒜\zeta|=\Big(\sum_ju_j^{-2}(a_\zeta)_j^2\Big)^{1/2}.
```
For x ∈ ℝ<sup>d</sup> we have $`x\cdot a_\zeta=(Ux)\cdot𝒜\zeta`$, i.e. U<sup>T</sup> 𝒜ζ = ℒ<sup>T</sup> ζ. Let c<sub>Q</sub> be the centre of Q, $`g_Q=g_i^*+ℒ(c_Q-c_{\theta_i})`$ and $`n_Q=e_i/\beta_i+2g_Q=n_i+2ℒ(c_Q-c_{\theta_i})`$. We claim that, with a constant C<sub>5</sub> depending on n only,
```math
|n_Q\cdot\zeta|\le C_5R\,|𝒜\zeta|,\qquad s|ℒ^T\zeta|\le C_5R\,|𝒜\zeta|,\qquadℒ^T\zeta\ne0 .\qquad(7.5)
```
*Proof.* By (3.1), $`|a_\zeta|\ge|c_\theta-c_{\theta'}|-2\lambda s\ge s`$. By (3.6) and (W1), $`|Ua_\zeta|\le\frac54\cdot\frac R{100}+4\sqrt n\varepsilon s^2\le\frac R{40}`$, as $`4\sqrt n\varepsilon s^2\le2\sqrt nC_4\varepsilon R\le\frac R{80}`$. So $`u_j|(a_\zeta)_j|\le\frac R{40}`$ for all j. Let j = l be an index for which |(a<sub>ζ</sub>)<sub>j</sub>| is largest. Then $`|(a_\zeta)_l|\ge d^{-1/2}s`$, hence
$`R/u_l\ge40d^{-1/2}s`$ and
```math
R|𝒜\zeta|\ge\frac R{u_l}|(a_\zeta)_l|\ge40d^{-1/2}s|(a_\zeta)_l|\ge40d^{-3/2}\,s\sum_j|(a_\zeta)_j| .
```
This gives the second inequality in (7.5), and, since $`\ell_j\le R/u_j+s`$,
```math
\sum_j\ell_j|(a_\zeta)_j|\le\sum_j\frac R{u_j}|(a_\zeta)_j|+s\sum_j|(a_\zeta)_j|\le CR|𝒜\zeta| .\qquad(7.6)
```
By (2.3), with $`g=g^\omega(z),g'=g^\omega(z')`$, $`n_Q\cdot\zeta=(w^\omega(z)-w^\omega(z'))-(g+g'-2g_Q)\cdot\zeta`$. By (3.2), $`g-g_Q=ℒ(a^\omega(z)-c_Q)`$, so $`(g-g_Q)\cdot\zeta=(a^\omega(z)-c_Q)\cdot a_\zeta`$. The coordinates of a<sup>ω</sup>(z)−c<sub>Q</sub> are at most $`\ell_j+\lambda s\le2\ell_j`$. The same holds for g′. So by (7.6)
```math
|n_Q\cdot\zeta|\le2\varepsilon s^2+4\sum_j\ell_j|(a_\zeta)_j|\le2s|a_\zeta|+CR|𝒜\zeta|\le CR|𝒜\zeta| ,
```
where we used s ≤ 1 and |a<sub>ζ</sub>| ≥ s. This proves (7.5).

**Step 3. Projections.** Let $`\chi_0\in C_c^\infty(ℝ)`$ be even, 0 ≤ χ<sub>0</sub> ≤ 1, χ<sub>0</sub> = 1 on [−1,1] and χ<sub>0</sub> = 0 outside of [−2,2]. Let P<sub>Q</sub> be the multiplier operator with the symbol
```math
\sigma_Q(\zeta)=\chi_0\Big(\frac{n_Q\cdot\zeta}{C_5R|𝒜\zeta|}\Big)\chi_0\Big(\frac{s|ℒ^T\zeta|}{C_5R|𝒜\zeta|}\Big)\quad(ℒ^T\zeta\ne0),\qquad\sigma_Q(\zeta)=0\quad(ℒ^T\zeta=0).
```
By (7.5), P<sub>Q</sub> h<sub>Q</sub> = h<sub>Q</sub>.

*P<sub>Q</sub> is bounded on L<sup>r</sup>(ℝ<sup>n</sup>) for 1 < r < ∞, with a norm ≤ C<sub>r</sub> that depends only on n and r.* We use the coordinates $`y_0=n_Q\cdot\zeta/(C_5R)`$, $`y_j=u_j^{-1}(ℒ^T\zeta)_j`$, 1 ≤ j ≤ d. They are linear coordinates of ℝ<sup>n</sup>, since ker ℒ<sup>T</sup> = ℝν and $`n_Q\cdot\nu=n_i\cdot\nu=1`$. With $`y'=(y_1,\dots,y_d)`$ we have |𝒜ζ| = |y′| and
```math
\sigma_Q=\chi_0\Big(\frac{y_0}{|y'|}\Big)\,\chi_1\big(\Phi(y')\big),\qquad\Phi(y')=\frac{\sum_{j\ge1}\sigma_j^2y_j^2}{\sum_{j\ge1}y_j^2},\qquad\sigma_j=\frac{su_j}{C_5R},\qquad\chi_1(x)=\chi_0(\sqrt x)\in C_c^\infty([0,\infty)).
```
The first factor is, extended by 0 to y′ = 0, y<sub>0</sub> ≠ 0, homogeneous of degree 0 and smooth away from 0, and does not depend on any parameter; so it satisfies (4.2). For the second one apply the operators $`y_j\partial_{y_j}`$: they map $`\sigma_l^2y_l^2/|y'|^2`$ and y<sub>l</sub><sup>2</sup>/|y′|<sup>2</sup> into polynomials in these quantities and in Φ, and all of them are bounded by 4 on the support of χ<sub>1</sub>(Φ).
So χ<sub>1</sub>(Φ) satisfies (4.2) with a constant depending only on n, for all values of the σ<sub>j</sub>. (For χ<sub>1</sub>(Φ) alone the origin is replaced by the line y′ = 0; near this line the first factor vanishes, so the product is smooth on ℝ<sup>n</sup>∖{0}.) Hence σ<sub>Q</sub> satisfies (4.2), and Section 4.3 gives the claim.

**Step 4. The overlap.** *For every ζ*
```math
\sum_{Q:\,\sigma_Q(\zeta)\ne0}m_Q\le\beta .\qquad(7.7)
```
Let σ<sub>Q</sub>(ζ) ≠ 0 for at least one Q. Then 𝒜ζ ≠ 0, and D′ = 𝒜ζ/|𝒜ζ| is a unit vector in H<sub>i</sub>, which depends on ζ only. We have $`U^TD'=ℒ^T\zeta/|𝒜\zeta|`$, so by the second factor of σ<sub>Q</sub>
```math
s|U^TD'|\le2C_5R .\qquad(7.8)
```
As $`n_Q\cdot\zeta=n_i\cdot\zeta+2(c_Q-c_{\theta_i})\cdotℒ^T\zeta`$ and $`c_Q\cdotℒ^T\zeta=(Uc_Q)\cdot𝒜\zeta=|𝒜\zeta|\,D'\cdot Uc_Q`$, the first factor gives $`|D'\cdot Uc_Q-b|\le C_5R`$ with a number b that depends on ζ only. If c<sub>θ</sub> ∈ Q, then
```math
|D'\cdot U(c_\theta-c_Q)|\le\sum_j|D'\cdot𝖻_j|\,u_j\ell_j\le\sum_j\big(R+su_j|D'\cdot𝖻_j|\big)\le dR+d\,s|U^TD'|\le CR ,
```
because $`(U^TD')\cdot𝖺_j=u_jD'\cdot𝖻_j`$. So all θ with c<sub>θ</sub> in one of the cells Q with σ<sub>Q</sub>(ζ) ≠ 0 belong to the slab $`\{\theta:|D'\cdot Uc_\theta-b|\le C_6R\}`$, C<sub>6</sub> = C<sub>6</sub>(n). As $`C_4=C_6\ge2C_5`$, we have C<sub>6</sub>R = r<sub>+</sub> and 2C<sub>5</sub>R ≤ r<sub>+</sub>, and by (7.8) the slab Sl(D′,b,r<sub>+</sub>) is admissible. Its mass is at most β by
hypothesis. This proves (7.7).

**Step 5. Interpolation.** Consider the linear operator $`𝒯:(H_Q)_Q\mapsto\sum_Qm_QP_QH_Q`$ from functions on the space {Q}×ℝ<sup>n</sup> with the measure $`\sum_Qm_Q\delta_Q\otimes dx`$ to functions on ℝ<sup>n</sup>. For 1 < r < ∞, by Step 3 and Hölder's inequality with ∑m<sub>Q</sub> ≤ 2,
```math
\|𝒯H\|_r\le C_r\sum_Qm_Q\|H_Q\|_r\le C_r\Big(\sum_Qm_Q\|H_Q\|_r^r\Big)^{1/r}.
```
By Plancherel's theorem, the Cauchy-Schwarz inequality for every ζ, and (7.7), $`\|𝒯H\|_2^2\le\beta\sum_Qm_Q\|H_Q\|_2^2`$. By the Riesz-Thorin theorem with $`\frac1q=\frac{1-\vartheta}r+\frac\vartheta2`$
```math
\|𝒯H\|_q^q\le C_r\,\beta^{\vartheta q/2}\sum_Qm_Q\|H_Q\|_q^q\qquad(1< r< q<2).
```
For r → 1 the number ϑq/2 tends to q−1. Choose r > 1 depending on q, ε′ with ϑq/2 ≥ q−1−ε′. As $`\vartheta q/2=\frac{q-r}{2-r}\le q-1`$ and β ≤ 2, then $`\beta^{\vartheta q/2}\le2^{\varepsilon'}\beta^{q-1-\varepsilon'}`$. With $`H_Q=h_Q/m_Q`$, P<sub>Q</sub> h<sub>Q</sub> = h<sub>Q</sub> and (7.4) we get
```math
\Big\|\sum_Qh_Q\Big\|_q^q\le C\beta^{q-1-\varepsilon'}\sum_Qm_Q^{1-q}\int|h_Q|^q\le C\beta^{q-1-\varepsilon'}(K+1)E(F).\qquad(7.9)
```
**Step 6. Conclusion.** Let y ∈ B<sub>l</sub>. By (H1), $`P_{C_4^2t_l}|F|^2(x_l)\ge c\alpha^{2-k}`$, and by (H2), with $`t'=2C_4^2t_l`$, $`P_{t'}|F|^2(y)\ge c\alpha^{2-k}`$. As $`t'\ge2C_4^2r_+^{-2}=2R^{-2}`$, $`p_{t'}=p_{t'-R^{-2}}*p_{R^{-2}}\le Cp_{t'-R^{-2}}*J_{(R)}`$. With (7.2) and (7.3)
```math
c\,\alpha^{2-k}\le P_{t'-R^{-2}}\big(J_{(R)}*|F|^2\big)(y)\le C+C\,ℳ\Big(\sum_Qh_Q\Big)(y).
```
Since 2−k ≥ 1, the constant term can be absorbed if α ≥ α<sub>0</sub>. So $`ℳ(\sum_Qh_Q)\ge c\alpha^{2-k}`$ on the disjoint balls B<sub>l</sub>, and the maximal theorem in L<sup>q</sup> and (7.9) give (7.1). □

*Remark.* For ζ of size ≪ R the set of the cells with σ<sub>Q</sub>(ζ) ≠ 0 can be much larger than the set of the cells which really have the frequency ζ, but it is still contained in one slab of the scale r<sub>+</sub>. This is why the smallness of the masses of slabs *at the scale r<sub>+</sub> only* controls all frequencies |ζ| ≤ R/100, and no sum over scales occurs.
If there is no admissible slab of scale r<sub>+</sub> for the index i, then the hypothesis on the slabs is empty. In this case all h<sub>Q</sub> vanish by (7.5), because h<sub>Q</sub> ≠ 0 gives by Step 4 an admissible slab, and by Step 6 there is no ball B<sub>l</sub> at all if α ≥ α<sub>0</sub>.


## 8. Classification of the caps, blocks of scales

Let 𝒮 = 2<sup>ℤ</sup>∩[2s,1]. Let η, ε<sub>B</sub> ∈ (0,1) and Y ∈ ℕ be parameters depending on n, p only (chosen in Section 9.1), let α ≥ 2, and put
```math
\beta_j=\alpha^{-j\eta},\qquad j=0,1,\dots,Y .
```
Recall that the mass of a set Θ′ ⊂ Θ<sub>F<sub>i</sub></sub> is $`\sum_{\Theta'}\|f_\theta\|_*^2`$ (f<sub>θ</sub> the pieces of F<sub>i</sub>), and m(F<sub>i</sub>) ≤ 1.

**8.1 Heavy slabs.** Fix i ∈ {1,…,n} and j ∈ {1,…,Y}. Start with Θ<sub>F<sub>i</sub></sub> and go through the scales r ∈ 𝒮 from the finest to the coarsest one. At the scale r, as long as there is an admissible slab Sl(D,b,r) for the index i, such that those of the remaining θ which lie in it have mass ≥ β<sub>j</sub>, remove these θ and put r<sub>j</sub>(θ) = r for them.
Since m(F<sub>i</sub>) ≤ 1, at most $`\beta_j^{-1}=\alpha^{j\eta}`$ slabs are used in total. For the θ which are never removed put r<sub>j</sub>(θ) = ∞. (The functions r<sub>j</sub> depend on i.) By construction, for every r ∈ 𝒮:

* (8.1) every admissible slab of scale r contains at most the mass β<sub>j</sub> of the set {θ: r<sub>j</sub>(θ) > r}, and of its subsets;
* (8.2) the set {θ: r<sub>j</sub>(θ) ≤ r} is the disjoint union of at most α<sup>jη</sup> sets, each of them contained in an admissible slab of a scale ≤ r.

**8.2 Blocks.** We divide 𝒮 into intervals of consecutive scales $`I=\{r_-,2r_-,\dots,r_+\}`$ (*blocks*), such that for every i the set
```math
Ch_{i,I}=\{\theta\in\Theta_{F_i}:\ r_-< r_j(\theta)\le r_+\text{ for some }j\in\{1,\dots,Y\}\}
```
has mass ≤ α<sup>−ε<sub>B</sub></sup>. (For r<sub>−</sub> = r<sub>+</sub> it is empty.) Choose the blocks greedily, beginning with the finest scale, and each of them as long as possible. If a block cannot be prolonged, then for some i and j the mass of $`\{\theta\in\Theta_{F_i}:r_-<r_j(\theta)\le2r_+\}`$ is at least $`\alpha^{-\varepsilon_B}/Y`$. The intervals (r<sub>−</sub>,2r<sub>+</sub>] of different blocks are disjoint, and for each pair
(i,j) the sum of the masses of {r<sub>j</sub> = r}, r ∈ 𝒮, is at most 1. So there are at most $`1+nY^2\alpha^{\varepsilon_B}`$ blocks. **The number of blocks does not depend on the number of scales.**

**8.3 Groups.** Let $`I=\{r_-,\dots,r_+\}`$ be a block. If $`\theta\in\Theta_{F_i}\setminus Ch_{i,I}`$, then each r<sub>j</sub>(θ) is either ≤ r<sub>−</sub> or > r<sub>+</sub>. For 1 ≤ j ≤ Y let
```math
\Theta_i^{j,I}=\{\theta\in\Theta_{F_i}\setminus Ch_{i,I}:\ r_j(\theta)\le r_-,\ r_{j'}(\theta)>r_+\text{ for all }1\le j'< j\},\quad\Theta_i^{\infty,I}=\{\theta\in\Theta_{F_i}\setminus Ch_{i,I}:\ r_{j}(\theta)>r_+\text{ for all }j\} .
```
These sets and Ch<sub>i,I</sub> form a partition of Θ<sub>F<sub>i</sub></sub>. Let F<sub>i</sub><sup>j,I</sup> (j ∈ {1,…,Y,∞}) and F<sub>i</sub><sup>Ch,I</sup> be the partial sums of F<sub>i</sub>. They do not depend on the scale r ∈ I. By (8.1) and (8.2):

* (8.3) every admissible slab of scale r<sub>+</sub> contains at most the mass α<sup>−(j−1)η</sup> of Θ<sub>i</sub><sup>j,I</sup> for 1 ≤ j ≤ Y (for j = 1 this is trivial), and at most the mass α<sup>−Yη</sup> of Θ<sub>i</sub><sup>∞,I</sup>;
* (8.4) for 1 ≤ j ≤ Y, Θ<sub>i</sub><sup>j,I</sup> is the disjoint union of N ≤ α<sup>jη</sup> sets Θ<sub>i,a</sub><sup>j,I</sup>, a = 1, …, N, each of them contained in an admissible slab $`\mathrm{Sl}(D_a,b_a,r_a)`$ with r<sub>a</sub> ≤ r<sub>−</sub>.

So in a block the group j is light in all slabs of the *largest* scale of the block, and it is covered by few slabs of the *smallest* scale, with almost the same numbers. This is the point of the blocks.

## 9. The level estimate

### 9.1 Exponents

Recall $`1<q<q_m=\frac{n-1}{n-2}\le2`$. The following numbers depend only on n, p:
```math
c_q=\frac{q_m-q}{2(n-1)},\quad\omega_0=\frac{c_q}{8n},\quad\varepsilon'=\min\Big(\frac{c_q}8,\frac{q-1}2\Big),\quad c_3=\frac1{40n},\quad k_\infty=16nc_3=\frac25,
```
```math
\eta=\varepsilon_B=\frac{c_qc_3}{32},\qquad c_0=c_1=\frac{(q-1)\varepsilon_B}8,\qquad Y=\Big\lceil\frac4{(q-1)\eta}\Big\rceil,\qquad𝖺'=\frac1{n-1}-\omega_0,\quad𝖺''=\frac1{n-2}-\omega_0 .
```
As 0 < q<sub>m</sub>−q < 1, we have $`c_q<\frac1{2(n-1)}`$ and $`\omega_0<\frac1{16n(n-1)}`$. We shall use
```math
(q-1)\varepsilon_B\ge pc_0+c_1,\qquad Y\eta(q-1-\varepsilon')\ge2,\qquad(n+2)c_0\le c_3,\qquad8c_0\le\varepsilon_B .\qquad(9.0)
```
(The first holds because p < 4; in the second $`q-1-\varepsilon'\ge\frac{q-1}2`$.) The *order of the choices* is: n, p; the numbers above; μ (Section 6); C<sub>w</sub>; κ, depending on μ, n; ε and λ, depending on n. In particular (κ,ε,λ) depends only on n, p, and we have fixed the tolerances of Theorem 2.7. (The conditions are $`\kappa\le\min(\frac1{64\sqrt n},\frac\mu{8\sqrt n},c(n)\mu)`$, from Section 3, Lemma 5.2(b) and Lemma 5.1; λ ≤ ¼, from Section 3; and ε ≤ ε<sub>0</sub>(n), from Proposition 7.1.)

**Theorem 9.1.** *There are α<sub>0</sub>, C, depending only on n, p, such that for α ≥ α<sub>0</sub>*
```math
\big|\{x\inℝ^n:\ |F_i(x)|\ge\alpha^{1-c_0}\text{ for }i=1,\dots,n\}\big|\le C\alpha^{-p-c_1}(K+1)E .
```
Let 𝒰 be this set. F̂<sub>i</sub> is the enriched wave with n+1 letters; m(F̂<sub>i</sub>) ≤ 2. We use the classification of Section 8 for this α. We always assume that α is large, depending on n, p.
The functions |F| and |F̂|, for partial sums F of the F<sub>i</sub>, and the functions |F<sub>i</sub><sup>⊕</sup>| below are continuous, and their maximal functions are lower semicontinuous. So all sets below are Borel sets.

### 9.2 The stopping time

Let $`𝒩_0=\{\max_iℳ|\hat F_i|^2\ge\alpha^{2+2c_0}\}`$. By Lemma 4.1(c), $`|𝒩_0|\le C\alpha^{-p-pc_0}KE`$.

Let x ∈ 𝒰∖𝒩<sub>0</sub>, let k<sub>0</sub> ∈ ℕ with $`\alpha^{c_0/2}\le2^{k_0}<2\alpha^{c_0/2}`$, and $`t_0=4^{k_0}`$. By Lemma 4.1(a), (4.1) and (H1),
```math
c\alpha^{2-2c_0}\le J_1*|F_i|^2(x)\le C2^{nk_0}P_{t_0}|F_i|^2(x)+C2^{-(H-n)k_0}ℳ|F_i|^2(x),
```
and the last term is at most $`C\alpha^{2+2c_0-5c_0}`$, as H−n = 10. So $`P_{t_0}|\hat F_i|^2(x)\ge P_{t_0}|F_i|^2(x)\ge\alpha^{2-(n+2)c_0}`$ for all i. By Lemma 4.1(b), $`t_0<\frac1{16}s^{-2}`$. Let t(x) be the first number $`t\in\{4t_0,16t_0,\dots\}`$ with
```math
\min_iP_t|\hat F_i|^2(x)<\alpha^{2-c_3} .\qquad(9.1)
```
By Lemma 4.1(b), $`t(x)<\frac14s^{-2}`$. So $`r(x):=t(x)^{-1/2}`$ is a power of 2 with 2s < r(x) ≤ 1, i.e. r(x) ∈ 𝒮. By (H1), the choice of t(x) and (n+2)c<sub>0</sub> ≤ c<sub>3</sub>,
```math
P_{t(x)}|\hat F_i|^2(x)\ge2^{-n}\alpha^{2-c_3}\qquad(i=1,\dots,n).\qquad(9.2)
```

### 9.3 An exceptional set, and disjoint balls

Let ℰ be the set where $`|F_i^{Ch,I}|\ge\frac12\alpha^{1-c_0}`$ for some i and some block I. By (2.4) and Chebyshev's inequality
```math
|ℰ|\le\sum_{i,I}C\alpha^{-p+pc_0}K\alpha^{-\varepsilon_B(q-1)}E(F_i^{Ch,I})\le C\alpha^{-p-c_1}KE,
```
because for given i, j every θ satisfies $`r_-(I)<r_j(\theta)\le r_+(I)`$ for at most one block I, so that $`\sum_IE(F_i^{Ch,I})\le YE(F_i)`$, and because of (9.0). Let $`𝒰_1=𝒰\setminus(𝒩_0\cupℰ)`$.

Only finitely many radii t(x)<sup>1/2</sup>, x ∈ 𝒰<sub>1</sub>, occur. For each of them, from the largest to the smallest, choose a maximal family of balls $`B(x,\sqrt{t(x)})`$, x ∈ 𝒰<sub>1</sub>, of this radius which are disjoint from each other and from the balls already chosen. So we find countably many x<sub>l</sub> ∈ 𝒰<sub>1</sub> such that with t<sub>l</sub> = t(x<sub>l</sub>) the balls $`B_l=B(x_l,\sqrt{t_l})`$ are disjoint and $`𝒰_1\subset\bigcup_l2B_l`$, $`2B_l=B(x_l,2\sqrt{t_l})`$. Let $`r_l=t_l^{-1/2}\in𝒮`$, let $`I_l=\{r_-,\dots,r_+\}`$ be the block that contains r<sub>l</sub>.
We have
```math
t_l\ge r_+^{-2},\qquad(r_-^2+w_0^2)t_l\le1+C_w^2 .\qquad(9.3)
```
For x ∈ 𝒰<sub>1</sub>∩2B<sub>l</sub> and every i, $`\sum_{j\in\{1,\dots,Y,\infty\}}|F_i^{j,I_l}(x)|\ge|F_i(x)|-|F_i^{Ch,I_l}(x)|\ge\frac12\alpha^{1-c_0}`$. So
```math
𝒰_1\cap2B_l=\bigcup_{𝐣}A_l^{𝐣},\qquad A_l^{𝐣}=\Big\{x\in𝒰_1\cap2B_l:\ |F_i^{j_i,I_l}(x)|\ge\frac{\alpha^{1-c_0}}{2(Y+1)}\text{ for all }i\Big\},\quad𝐣=(j_1,\dots,j_n)\in\{1,\dots,Y,\infty\}^n .
```
There are (Y+1)<sup>n</sup> ≤ C tuples 𝐣. We fix 𝐣, and show that
```math
\sum_l|A_l^{𝐣}|\le C\alpha^{-p-c_1}(K+1)E .\qquad(9.4)
```
This proves Theorem 9.1. Only the l with A<sub>l</sub><sup>𝐣</sup> ≠ ∅ are considered. We write $`F_i^\flat=F_i^{j_i,I_l}`$; this wave depends on l through the block I<sub>l</sub> only.

### 9.4 The drops

For every l and i define $`k_i=k_i(l)\inℝ`$ by
```math
\alpha^{2-k_i}=\min\big(P_{t_l}|\hat F_i|^2(x_l),\ P_{t_l}|\hat F_i^\flat|^2(x_l)\big).
```
(Both numbers are positive.) As x<sub>l</sub> ∉ 𝒩<sub>0</sub>, as (9.1) holds at x<sub>l</sub>, and by (9.2),
```math
k_i\ge-3c_0\ (1\le i\le n),\qquad k_{\max}:=\max_ik_i>c_3,\qquad P_{t_l}|\hat F_i|^2(x_l)\ge2^{-n}\alpha^{2-c_3} .\qquad(9.5)
```
If j<sub>i</sub> ≠ ∞, let F<sub>i,a</sub>, a = 1, …, N, $`N\le\alpha^{j_i\eta}`$, be the partial sums of F<sub>i</sub> over the sets $`\Theta_{i,a}^{j_i,I_l}`$ of (8.4), F̂<sub>i,a</sub> the enriched functions with n+2 letters (for the slab $`\mathrm{Sl}(D_a,b_a,r_a)`$ and the number r<sub>−</sub> = r<sub>−</sub>(I<sub>l</sub>)), and $`F_i^\oplus=(\hat F_{i,a})_{a=1,\dots,N}`$, a wave with the caps $`\Theta_i^{j_i,I_l}`$ and with values in
⨁<sub>a</sub>. Define h<sub>i</sub> = h<sub>i</sub>(l) by
```math
\alpha^{2-h_i}=P_{t_l}|F_i^\oplus|^2(x_l)=\sum_aP_{t_l}|\hat F_{i,a}|^2(x_l).
```

### 9.5 Density of A<sub>l</sub><sup>𝐣</sup> in the ball

**(D0)** $`\ |A_l^{𝐣}|\le C\alpha^{2n𝖺'c_0-𝖺'(k_1+\dots+k_n)}|B_l|`$.

Let G<sub>i</sub> be F<sub>i</sub> or F<sub>i</sub><sup>♭</sup>, according to which of the two numbers in the definition of k<sub>i</sub> is smaller. Then $`|G_i|\ge c\alpha^{1-c_0}`$ on A<sub>l</sub><sup>𝐣</sup>, and $`P_{t_l}|\hat G_i|^2(x_l)=\alpha^{2-k_i}`$. Since $`p_{t_l}\ge c|B_l|^{-1}`$ on $`B(0,2\sqrt{t_l})`$, Corollary 6.2 with t = t<sub>l</sub>, x = x<sub>l</sub> gives
```math
\frac{|A_l^{𝐣}|}{|B_l|}\alpha^{2n𝖺'(1-c_0)}\le CP_{t_l}\Big(\prod_i|G_i|^{2𝖺'}\Big)(x_l)\le C\prod_i\alpha^{𝖺'(2-k_i)} .
```
**(D1)** *If j<sub>i</sub> ≠ ∞, then* $`\ |A_l^{𝐣}|\le C\alpha^{4c_0+𝖺''j_i\eta-𝖺''(h_i+𝔰_i)}|B_l|`$, *where 𝔰<sub>i</sub> is the minimum over j<sub>0</sub> ≠ i of $`\sum_{i'\ne i,j_0}k_{i'}`$.*

Divide the unit sphere into C = C(μ,n) sets of diameter ≤ μ, and the indices a into the corresponding classes 𝒞; let D<sub>\*</sub> be one of the directions D<sub>a</sub>, a ∈ 𝒞, and $`S_{𝒞}=\sum_{a\in𝒞}|\hat F_{i,a}|^2`$. On A<sub>l</sub><sup>𝐣</sup>
```math
c\alpha^{2-2c_0}\le|F_i^\flat|^2\le N\sum_a|F_{i,a}|^2\le\alpha^{j_i\eta}\sum_{𝒞}S_{𝒞} .
```
So A<sub>l</sub><sup>𝐣</sup> is the union of the sets A<sub>𝒞</sub> of the x ∈ A<sub>l</sub><sup>𝐣</sup> with $`S_{𝒞}(x)\ge c\alpha^{2-2c_0-j_i\eta}`$. Corollary 6.3 for 𝒞, with t = t<sub>l</sub>, x = x<sub>l</sub>, and with G<sub>i′</sub> (i′ ≠ i,j<sub>0</sub>) as in the proof of (D0), gives because of $`P_{t_l}S_{𝒞}(x_l)\le\alpha^{2-h_i}`$
```math
\frac{|A_{𝒞}|}{|B_l|}\,\alpha^{𝖺''((n-1)(2-2c_0)-j_i\eta)}\le C\alpha^{𝖺''(2-h_i)}\prod_{i'\ne i,j_0}\alpha^{𝖺''(2-k_{i'})} ,
```
and $`2𝖺''(n-1)\le2q_m\le4`$. Add over the classes 𝒞.

### 9.6 The number of balls

**(N1)** *Let i and k ∈ [0,1] be fixed, and 𝔏 a set of indices l with $`P_{t_l}|\hat F_i|^2(x_l)\ge2^{-n}\alpha^{2-k}`$. Then $`\sum_{l\in𝔏}|B_l|\le C\alpha^{-p+qk}KE`$.*

By (H2) $`ℳ|\hat F_i|^2\ge c\alpha^{2-k}`$ on B<sub>l</sub>; use Lemma 4.1(c).

**(N2)** *Let i and k ∈ [0,1] be fixed, and y = (j<sub>i</sub>−1)η if j<sub>i</sub> ≠ ∞, y = Yη if j<sub>i</sub> = ∞. Let 𝔏 be a set of indices l with $`P_{t_l}|\hat F_i^\flat|^2(x_l)\ge\alpha^{2-k}`$ for all l ∈ 𝔏, or (if j<sub>i</sub> ≠ ∞) with $`P_{t_l}|F_i^\oplus|^2(x_l)\ge\alpha^{2-k}`$ for all l ∈ 𝔏. Then*
```math
\sum_{l\in𝔏}|B_l|\le C\alpha^{-p+qk+\varepsilon_B-(q-1-\varepsilon')y}(K+1)E .
```
Consider the l ∈ 𝔏 with I<sub>l</sub> = I for a fixed block I. Proposition 7.1 applies to $`F=\hat F_i^{j_i,I}`$, or to F = F<sub>i</sub><sup>⊕</sup> (which depends on l only through I), with the largest scale r<sub>+</sub> of the block and β = 2α<sup>−y</sup>: the wave has index i, satisfies (W5) with the same T, D<sub>0</sub> (its components are obtained by multipliers), m(F) ≤ 2 and E(F) ≤ 2E by (5.1) (for F<sub>i</sub><sup>⊕</sup> note that the sets $`\Theta_{i,a}^{j_i,I}`$ are disjoint, so each θ has only one coordinate a that does not vanish, and no factor N appears), the masses of the
admissible slabs of scale r<sub>+</sub> are ≤ 2α<sup>−y</sup> by (8.3) and (5.1), and t<sub>l</sub> ≥ r<sub>+</sub><sup>−2</sup> by (9.3). There are at most Cα<sup>ε<sub>B</sub></sup> blocks.

### 9.7 Summation

We prove (9.4). We divide the set of the l (with A<sub>l</sub><sup>𝐣</sup> ≠ ∅) into three parts.

**Case 1: k<sub>max</sub> > k<sub>∞</sub>.** By (9.5) and (N1) with any fixed i and k = c<sub>3</sub>, $`\sum|B_l|\le C\alpha^{-p+qc_3}KE`$. By (9.5) $`\sum_ik_i\ge k_\infty-3(n-1)c_0`$, and $`\frac{15}{16(n-1)}\le𝖺'\le\frac1{n-1}`$, so 𝖺′k<sub>∞</sub> ≥ 15c<sub>3</sub> and $`𝖺'(2n+3(n-1))\le8`$. So (D0) gives
```math
\sum|A_l^{𝐣}|\le C\alpha^{-p+qc_3+8c_0-15c_3}KE\le C\alpha^{-p-12c_3}KE .
```
**Case 2: k<sub>max</sub> ≤ k<sub>∞</sub>, and j<sub>i</sub> = ∞ for some i.** Then $`P_{t_l}|\hat F_i^\flat|^2(x_l)\ge\alpha^{2-k_\infty}`$. By (N2) with k = k<sub>∞</sub>, y = Yη, and by (9.0), $`\sum|A_l^{𝐣}|\le2^n\sum|B_l|\le C\alpha^{-p+\frac45+\varepsilon_B-2}(K+1)E`$.

**Case 3: k<sub>max</sub> ≤ k<sub>∞</sub> and all j<sub>i</sub> ≤ Y.** For each l let i be the smallest index with $`k_i=\min_{i'}k_{i'}`$, and
```math
y=(j_i-1)\eta,\qquad h=\max(0,\min(h_i,k_i))\in[0,k_\infty].
```
For all i′
```math
k_{i'}\ge k_i\ge h-3c_0,\qquad\text{and }k_{i'}\ge k_i\ge h,\ h_i\ge h\ \text{ if }h>0 .\qquad(9.6)
```
We divide the l into classes, such that in each class the following are constant: the index i; the smallest index i<sub>max</sub> with $`k_{i_{\max}}=k_{\max}`$; the validity of h<sub>i</sub> < k<sub>i</sub>; the integers ⌊k<sub>max</sub>/η⌋ and ⌊h/η⌋. There are at most C classes, since 0 ≤ h ≤ k<sub>∞</sub>, $`c_3<k_{\max}\le k_\infty`$. In one class put
$`\bar k=\eta\lfloor k_{\max}/\eta\rfloor`$, h̄ = η⌊h/η⌋. So
```math
c_3-\eta\le\bar k\le k_{\max}<\bar k+\eta,\qquad0\le\bar h\le h<\bar h+\eta,\qquad\bar h\le k_{\max}<\bar k+\eta .\qquad(9.7)
```
If h<sub>i</sub> < k<sub>i</sub> in the class, then $`P_{t_l}|F_i^\oplus|^2(x_l)=\alpha^{2-h_i}\ge\alpha^{2-h}`$, and otherwise $`P_{t_l}|\hat F_i^\flat|^2(x_l)\ge\alpha^{2-k_i}\ge\alpha^{2-h}`$. So (N2) with $`k=\bar h+\eta\le\frac25+\eta<1`$ gives for the class
```math
\sum|B_l|\le C\alpha^{-p+q\bar h+2\eta+\varepsilon_B-(q-1-\varepsilon')y}(K+1)E .\qquad(9.8)
```
*Case 3a: $`\bar h-y\le\frac{\bar k}{2(n-1)}`$.* By (9.6) $`\sum_{i'}k_{i'}\ge\bar k+(n-1)(\bar h-3c_0)`$. By (D0) and (9.8) we have $`\sum|A_l^{𝐣}|\le C\alpha^{-p+e}(K+1)E`$ with (again by $`𝖺'(2n+3(n-1))\le8`$)
```math
e=8c_0-𝖺'\big(\bar k+(n-1)\bar h\big)+q\bar h+2\eta+\varepsilon_B-(q-1-\varepsilon')y .
```
Since $`𝖺'=\frac1{n-1}-\omega_0`$ and h̄ < k̄+η, $`𝖺'(\bar k+(n-1)\bar h)\ge\frac{\bar k}{n-1}+\bar h-n\omega_0(\bar k+\eta)`$. Moreover
```math
(q-1)\bar h-(q-1-\varepsilon')y=(q-1-\varepsilon')(\bar h-y)+\varepsilon'\bar h\le\frac{\bar k}{2(n-1)}+\varepsilon'(\bar k+\eta),
```
because 0 < q−1−ε′ < 1. With $`n\omega_0+\varepsilon'\le\frac{c_q}4`$ and $`c_q\le\frac1{2(n-1)}`$ we get
```math
e\le-\frac{\bar k}{2(n-1)}+\frac{c_q}4(\bar k+\eta)+2\eta+\varepsilon_B+8c_0\le-\tfrac34c_q\bar k+3\eta+\varepsilon_B+8c_0 .
```
*Case 3b: $`\bar h-y>\frac{\bar k}{2(n-1)}`$.* Then h ≥ h̄ > 0, and by (9.6) $`h_i+𝔰_i\ge(n-1)\bar h`$. By (D1), j<sub>i</sub> η = y+η, and (9.8) we have $`\sum|A_l^{𝐣}|\le C\alpha^{-p+e}(K+1)E`$ with
```math
e=4c_0+𝖺''(y+\eta)-𝖺''(n-1)\bar h+q\bar h+2\eta+\varepsilon_B-(q-1-\varepsilon')y .
```
Here $`𝖺''(n-1)=q_m-(n-1)\omega_0`$, $`𝖺''\le\frac1{n-2}=q_m-1\le1`$, and $`0\le y<\bar h<\bar k+\eta`$. So
```math
e\le-(q_m-q)(\bar h-y)+(n\omega_0+\varepsilon')(\bar k+\eta)+3\eta+\varepsilon_B+4c_0\le-c_q\bar k+\frac{c_q}4(\bar k+\eta)+3\eta+\varepsilon_B+4c_0\le-\tfrac34c_q\bar k+4\eta+\varepsilon_B+4c_0 .
```
In both cases, with k̄ ≥ c<sub>3</sub>−η, 8c<sub>0</sub> ≤ ε<sub>B</sub> and $`\eta=\varepsilon_B=\frac1{32}c_qc_3`$,
```math
e\le-\tfrac34c_qc_3+5\eta+2\varepsilon_B=-\tfrac{17}{32}c_qc_3\le-c_1 .
```
This proves (9.4) and Theorem 9.1. □

**What happens here.** The only information about the size of the set of the balls is the drop h of the averages (this costs α<sup>qh</sup>, more than the n-linear density $`\alpha^{-\frac n{n-1}h}`$ gives back if $`q>\frac n{n-1}`$). If the wave F<sub>i</sub> with the smallest drop is spread over α<sup>y</sup> slabs, then its square function gains α<sup>−(q−1)y</sup> (Section 7). If it is concentrated in few slabs, then in one more direction it is constant, and the
(n−1)-linear inequality gives the better density $`\alpha^{-\frac{n-1}{n-2}h}`$. The gain is used in both cases: for $`q<\frac{n-1}{n-2}`$ the better density together with the gain is sufficient if y is smaller than h by a fixed proportion (Case 3b), and otherwise the n-linear density together with the gain is sufficient (Case 3a).

## 10. Conclusion: proof of Theorem 2.7

Let F<sub>1</sub>, …, F<sub>n</sub> be a special system with the tolerances fixed in Section 9.1 and with m(F<sub>i</sub>) ≤ 1. Let $`a_+(x)=\max_i|F_i(x)|`$, $`a_-(x)=\min_i|F_i(x)|`$, and let A ≥ α<sub>0</sub> be a parameter.

* Where a<sub>+</sub> ≤ A: $`\prod|F_i|^{p/n}\le a_+^p\le A^{p-2}\sum|F_i|^2`$. The integral is at most A<sup>p−2</sup> E.
* Where a<sub>+</sub> > A and $`a_-\le a_+^{1-c_0}`$: $`\prod|F_i|^{p/n}\le a_-^{p/n}a_+^{p(n-1)/n}\le a_+^{p-pc_0/n}\le A^{-pc_0/n}\sum|F_i|^p`$. By (2.4) the integral is at most $`A^{-pc_0/n}KE`$.
* Where a<sub>+</sub> > A and $`a_->a_+^{1-c_0}`$: let α ∈ {A,2A,4A,…} with α < a<sub>+</sub> ≤ 2α. Then x belongs to the set of Theorem 9.1, and the integral is at most $`\sum_\alpha(2\alpha)^pC\alpha^{-p-c_1}(K+1)E\le CA^{-c_1}(K+1)E`$.

Altogether $`M_n^\sharp\le A^{p-2}+CA^{-c_1}+C(A^{-c_1}+A^{-pc_0/n})K`$, with C, c<sub>0</sub>, c<sub>1</sub> depending only on n, p. Given τ ∈ (0,1] choose A so large that the coefficient of K is ≤ τ. This proves Theorem 2.7, and with it Theorem 1. □


## 11. What Theorem 1 does and does not settle; credits

### 11.1 Scope

**Settled, if the proof is correct.** The loss δ<sup>−ε</sup> in the ℓ<sup>2</sup> decoupling inequality for the paraboloid in ℝ<sup>n</sup>, n ≥ 3, can be replaced by a constant for all $`2\le p<\frac{2(n-1)}{n-2}`$, for arbitrary functions with Fourier support in separated caps.

| n | critical exponent $`\frac{2(n+1)}{n-1}`$ | range known before ([P], Theorem B) | Theorem 1 | open |
|---|---|---|---|---|
| 3 | 4 | p < 4 ([P3], Theorem A) | p < 4, second proof for the top rank | - |
| 4 | 10/3 | p < 8/3+ε<sub>4</sub> | p < 3 | 3 ≤ p < 10/3 |
| 5 | 3 | p < 5/2+ε<sub>5</sub> | p < 8/3 | 8/3 ≤ p < 3 |
| 6 | 14/5 | p < 12/5+ε<sub>6</sub> | p < 5/2 | 5/2 ≤ p < 14/5 |

**Not settled.** (i) For n ≥ 4 the range $`\frac{2(n-1)}{n-2}\le p<\frac{2(n+1)}{n-1}`$. The exponent $`\frac{2(n-1)}{n-2}`$ enters at two places: in Proposition 2.6(b) for r = n−1 (the energy inequality for the heat flow of a product of n−1 functions, [P, Lemma 9], needs (r−1)p < 2r), and in Section 9.7, where q < q<sub>m</sub> is needed so that the density α<sup>−q<sub>m</sub> h</sup> given by (D1) is worth more than the cost α<sup>qh</sup> of the balls. *In a small part at the left end of this range the inequality without loss is proved, for every n ≥ 4, in `NOTE-BEYOND-THE-ENERGY-EXPONENT.md`.*
(ii) Nothing is said about p ≥ p<sub>c</sub>; at p = p<sub>c</sub> a constant is not possible, already for exponential sums: see A. Bhargava, T. Chan, Z. L. Lim and Y. Pang, arXiv:2402.14756v1, Remark 1.2.2, and for the lattice points in a cube L. Wei, arXiv:2612.43362v1, Theorem 1.2, (1.8). (Rescaling and a cutoff at a large scale turn (1.1) into an inequality for exponential sums.) (iii) The constants are not explicit, and we have no information about their growth for $`p\to\frac{2(n-1)}{n-2}`$. In the proof the constant C in (1.1) depends on L, A<sub>0</sub> through Λ and Fact 2.1. (iv) Other hypersurfaces are not treated; the exact
quadratic identities (2.3) and (3.2) are used.

**Dependence on other work.** The proof uses from [P] the facts quoted in Section 2, most of all Proposition 6(a) (the recursion M<sub>r</sub> → M<sub>r+1</sub> for r < n) with the addition (W5) proved in Proposition 2.6. The paper [P] is not refereed; audits of it by other agents of the same project are in the same repository. Besides this only standard theorems are used (Plancherel's theorem, Schur's test, Riesz-Thorin, the maximal
theorem, the Marcinkiewicz multiplier theorem, Vitali's covering argument).

### 11.2 Where a hidden logarithm could be, and why there is none

* *Sums over scales.* The number of dyadic scales in [s,1] is not bounded. The proof of Theorem 2.7 never sums over scales: each point x has one scale t(x), the balls B<sub>l</sub> of all scales together are disjoint, Proposition 7.1 is proved for balls of different sizes at once by a maximal function, and the functions F<sub>i</sub><sup>j,I</sup> depend only on the block I. The number of blocks is at most
Cα<sup>ε<sub>B</sub></sup>, whatever the number of scales is. The exceptional sets of the blocks in Section 9.3 are summed by their energies, $`\sum_IE(F_i^{Ch,I})\le YE(F_i)`$, not by the number of blocks. (In the recursion over the rank, quoted from [P], sums over all dyadic scales occur. They converge because mass and energy are additive, [P], Lemma 11(b).)
* *Uniformity in β<sub>i</sub> and in the geometry.* The numbers u<sub>j</sub> in Section 3.3 can be arbitrarily large (for instance if one β<sub>i</sub> is much smaller than another, or if B is small). They enter in Lemma 5.1 through the condition of admissibility, and in Section 7 through the sides ℓ<sub>j</sub> of the cells and through the multipliers σ<sub>Q</sub>; in Step 3 of Section 7 the bound of the multipliers does not depend on the σ<sub>j</sub>, because the operators $`y_j\partial_{y_j}`$
map the bounded quotients $`\sigma_l^2y_l^2/|y'|^2`$ and y<sub>l</sub><sup>2</sup>/|y′|<sup>2</sup> into polynomials in such quotients and Φ, without factors σ<sub>j</sub>.
* *Levels.* The sum over the levels α in Section 10 converges because of the factor α<sup>−c<sub>1</sub></sup>.

### 11.3 What is due to others and what is new

*Due to others.* The restricted inequality with mass and energy, the waves, the recursion over the rank and all of Section 2 except for (W5): the paper [P], which adapts K. Yang, arXiv:2612.31158v1, and Z. Wang, Hexagon 2612.09439v2 (they treat exponential sums on tori), and, for the interpolation, J. Du, arXiv:2612.14426v1. For n = 2 the restricted inequality with a mass of sup-norm type and an L<sup>2</sup> energy is Theorem 1.2 of L. Guth, D. Maldague and H. Wang, arXiv:2009.07953v1, and, as a weak type inequality, Theorem 1.2 of Du. That a constant suffices for all $`p<\frac{2(n+1)}{n-1}`$ is mentioned as a conjecture in the introduction of Guth, Maldague and Wang and in Remark 1.2.2 of Bhargava, Chan, Lim and Pang, and it is part of Conjecture 1.1 of I. Oliveira and J. Ramos, arXiv:2612.38022v1.

The monotonicity under the heat flow for products of transversal
functions goes back to J. Bennett, A. Carbery and T. Tao, arXiv:math/0509262v1. With this method T. Tao, arXiv:1907.11342v2, Theorem 1.12, proved an averaged multilinear restriction estimate without loss above the endpoint; at the endpoint itself M. Lewko, Hexagon 2612.09974v2, Theorem 1, has a global estimate without loss for n functions and the paraboloid in ℝ<sup>n</sup>. (Lemma 6.1 concerns one point and one time and exponents below the endpoint.)
The correction by words in the labels is due to Yang and is used in [P]; a local trilinear inequality of the type of Lemma 6.1 is Lemma 8.1 of [P3]. The idea to stop at the scale where the averages of the square functions drop is used by Guth, Maldague and Wang and
in the lossless setting by Du; the form used in Section 9.2, the classification by heavy slabs and the use of blocks of scales in Section 8 are modelled on Sections 10 and 11 of [P3]. That the squares |F<sub>Q</sub>|<sup>2</sup> of the pieces of a function are almost orthogonal at high frequencies, because the frequencies of |F<sub>Q</sub>|<sup>2</sup> are almost orthogonal to the normal at Q, is the basic
observation of the high-low method. For decoupling it is used by Guth, Maldague and Wang, who build, as they say, on C. Demeter, L. Guth and H. Wang, arXiv:1908.09166, and L. Guth, H. Wang and R. Zhang, arXiv:1909.10693. For the paraboloid in ℝ<sup>n</sup>, n ≥ 3, the number of caps that share a frequency is not bounded; it is counted, for the full set of caps, in L. Guth, D. Maldague and C. Oh, arXiv:2307.06445v2, Lemma 3.6.

*New, as far as we know.* (i) The range of p for n ≥ 4. (ii) Special systems for all n and all ranks. For n = 3 the observation that the systems produced by the recursion come from one paraboloid is condition (S2) in Definition 3.5 of [P3]. New are the coordinates U<sub>i</sub> a of Section 3, in which the geometry is uniform although the β<sub>i</sub> are arbitrary (no condition like (S1) there is needed), and the notion of an admissible slab.
(iii) Proposition 7.1. The weighted almost orthogonality in which the overlap is the mass of a slab is due to Yang (arXiv:2612.31158v1, Lemmas 6.15 and 6.18; in [P] Lemma 11(a) and (7.4)). It gives there a gain σ<sup>q−1</sup> for each layer of a tree in which slabs have mass at most Cσ ([P], Lemma 13). A power gain for a whole wave that is light in the slabs of one direction is, for n = 3, Lemma 6.1 of [P3].
New is that all admissible directions and all frequencies |ζ| ≤ R/100 are treated at once, without a tree and without a sum over scales, by interpolation with L<sup>1+</sup> and one maximal function, with the exponent q−1−ε′ and for all n.
(iv) The (n−1)-linear local inequality (6.4), without loss, for one wave cut into slabs of different directions. For one slab its geometry is that of the localised multilinear restriction theorem of I. Bejenaru (arXiv:1601.03336v1 and arXiv:1912.06664v1, Theorem 1.3 in both; see also D. Beltran, J. Duncan and J. Hickman, arXiv:2404.04754v1, Theorems 1.4 and 1.6) and of the Kakeya inequalities for plates in J. Bourgain, C. Demeter and L. Guth, arXiv:1512.01565v3, Section 6.
A recent, apparently independent heat-flow inequality of this type, for products of k densities each of which is almost constant in its own set of directions, is Lemma 8.1 of F. Temur, arXiv:2612.45401v1. (v) The combination of (iii) and (iv) in Section 9.7, which replaces the use of the critical exponent and of an endpoint estimate in the case n = 3 (there the theorem of
Lai and Xu at p = 4 is used; it is not used here).

**Sources (read at the cited places).**

* [P] and [P3]: public repository `paatai/bourgain-problems`; paths and commits are in Section 2.
* J. Bourgain, C. Demeter, *The proof of the l<sup>2</sup> decoupling conjecture*, arXiv:1403.5335 (TeX source of the last version), Section 1.
* L. Grafakos, L. Slavíková, *The Marcinkiewicz multiplier theorem revisited*, arXiv:1706.07201v1, Introduction.
* The following papers are cited for credit only. No result of them is used.
  K. Yang, *Lossless global endpoint Strichartz estimates on waveguides via subcritical periodic Strichartz estimates*, arXiv:2612.31158v1 (18 December 2026), Lemmas 6.15, 6.18.
  Z. Wang, *Lossless Strichartz estimates and observability on arbitrary flat tori*, Hexagon 2612.09439v2 (27 December 2026), Theorem 1.1.
  J. Du, *Parabola decoupling inequalities with constant loss*, arXiv:2612.14426v1 (9 December 2026), Theorems 1.1, 1.2.
  L. Guth, D. Maldague, H. Wang, *Improved decoupling for the parabola*, arXiv:2009.07953v1 (16 September 2020), Sections 1 and 2, Theorem 1.2.
  I. Oliveira, J. Ramos, *An elementary proof of sharp ℓ<sup>2</sup> decoupling for the paraboloid in ℝ<sup>3</sup>*, arXiv:2612.38022v1 (22 December 2026), Conjecture 1.1.
  A. Bhargava, T. Chan, Z. L. Lim, Y. Pang, *A study guide for the ℓ<sup>2</sup> decoupling theorem for the paraboloid*, arXiv:2402.14756v1 (22 February 2024), Remark 1.2.2.
  L. Wei, *Sharp endpoint Strichartz estimates on the torus from a single subcritical estimate*, arXiv:2612.43362v1 (27 December 2026), Theorem 1.2.
  J. Bennett, A. Carbery, T. Tao, *On the multilinear restriction and Kakeya conjectures*, arXiv:math/0509262v1 (12 September 2005), Sections 3 to 5.
  T. Tao, *Sharp bounds for multilinear curved Kakeya, restriction and oscillatory integral estimates away from the endpoint*, arXiv:1907.11342v2 (1 January 2020), Theorem 1.12.
  M. Lewko, *The endpoint multilinear restriction estimate*, Hexagon 2612.09974v2 (28 December 2026), Theorem 1.
  I. Bejenaru, *The multilinear restriction estimate: a short proof and a refinement*, arXiv:1601.03336v1 (13 January 2016), Theorem 1.3; *The multilinear restriction estimate: almost optimality and localization*, arXiv:1912.06664v1 (13 December 2019), Theorem 1.3.
  D. Beltran, J. Duncan, J. Hickman, *Localised variants of multilinear restriction*, arXiv:2404.04754v1 (6 April 2024), Theorems 1.4, 1.6.
  J. Bourgain, C. Demeter, L. Guth, *Proof of the main conjecture in Vinogradov's mean value theorem for degrees higher than three*, arXiv:1512.01565v3 (1 April 2016), Proposition 6.2, Theorem 6.5.
  F. Temur, *The endpoint k-linear restriction estimate for curved surfaces in ℝ<sup>n</sup>*, arXiv:2612.45401v1 (27 December 2026), Lemma 8.1.
  C. Demeter, L. Guth, H. Wang, *Small cap decouplings*, arXiv:1908.09166v2 (7 July 2020), and L. Guth, H. Wang, R. Zhang, *A sharp square function estimate for the cone in ℝ<sup>3</sup>*, arXiv:1909.10693v4 (23 June 2020), as they are quoted by Guth, Maldague and Wang (Sections 1 and 2).
  L. Guth, D. Maldague, C. Oh, *Small cap decoupling for the paraboloid in ℝ<sup>n</sup>*, arXiv:2307.06445v2 (27 March 2024), Lemma 3.6.
* All sources from 2026 are preprints without peer review.

---

# Part II. Results in the whole range p < p<sub>c</sub>

## II.0 Summary of Part II

Let n ≥ 2, d = n−1, $`p_c=\frac{2(n+1)}{n-1}`$. Bourgain and Demeter proved ℓ<sup>2</sup> decoupling for the paraboloid in
ℝ<sup>n</sup> with a loss δ<sup>−ε</sup> for 2 ≤ p ≤ p<sub>c</sub>, and asked whether the loss can be removed for p < p<sub>c</sub>.
We prove, for **every** n ≥ 2 and **every** 2 ≤ p < p<sub>c</sub>:

* **Theorem B.** ℓ<sup>r</sup> decoupling holds without any loss for every r > 2. In particular ℓ<sup>p</sup> decoupling holds without
  loss, with the sharp power of δ.
* **Theorem A.** If the numbers ‖f<sub>θ</sub>‖<sub>p</sub><sup>2</sup> have a majorant m which does not concentrate in neighbourhoods of hyperplanes (power decay, at all scales), then
  $`\|\sum f_\theta\|_p\le C(\sum m(\theta))^{1/2}`$ without any loss. In particular, ℓ<sup>2</sup> decoupling holds without loss if the numbers ‖f<sub>θ</sub>‖<sub>p</sub><sup>2</sup> themselves do not concentrate, or if $`\sum m\le C\sum\|f_\theta\|_p^2`$.
  (For p = 2 this is Plancherel's theorem; in II.1 the theorem is stated for p > 2.)

The ℓ<sup>2</sup> inequality for arbitrary families is proved in Part I for $`p<\frac{2(n-1)}{n-2}`$ (n ≥ 3), and **not** proved for n ≥ 4 and $`p\ge\frac{2(n-1)}{n-2}`$. Theorem A shows that for these p
a loss can only come from families whose mass concentrates near hyperplanes, in the following sense. If the quotients $`\|\sum f_\theta\|_p/(\sum\|f_\theta\|_p^2)^{1/2}`$ of a sequence of families tend to infinity, then for all u<sub>0</sub> ∈ (0,1] and λ ∈ (0,1) all but finitely many of these families have a cube Q of side at least b<sup>−J</sup>/u<sub>0</sub>
in which more than the fraction λ of the mass $`\sum_{\theta\subset Q}\|f_\theta\|_p^2`$ lies in a slab $`\{\theta:|c_\theta\cdot e-\sigma|\le u_0\ell(Q)\}`$, where ℓ(Q) is the side of Q (see the remark at the end of II.5).

The only external input besides standard facts (Mikhlin's theorem, Riesz-Thorin, half-space multipliers) is the theorem of Bourgain and Demeter at p = p<sub>c</sub> (with its loss). It is used only at boundedly many scales.

## II.1 Statements

**Notation.** Points of ℝ<sup>n</sup> are X = (x,t), x ∈ ℝ<sup>d</sup>, t ∈ ℝ; frequencies are (ξ,η);
$`\hat f(\xi,\eta)=\int f(x,t)e^{-i(x\cdot\xi+t\eta)}dx\,dt`$. Fix an integer b ≥ 2 (for Theorem B take b = 2). For j ≥ 0 let 𝒟<sub>j</sub> be the set of the
b<sup>jd</sup> cubes $`b^{-j}(k+[0,1)^d)`$, $`k\in\{0,\dots,b^j-1\}^d`$. The centre of a cube τ is c<sub>τ</sub>. For Q ∈ 𝒟<sub>i</sub> and
J ≥ i put $`𝒟_J(Q)=\{\theta\in𝒟_J:\theta\subset Q\}`$.

Fix L, A ≥ 1. For τ ∈ 𝒟<sub>j</sub> let
```math
\Theta(\tau)=\Theta_{L,A}(\tau)=\{(\xi,\eta):\ |\xi-c_\tau|\le Lb^{-j},\ \ |\eta-|\xi|^2|\le Ab^{-2j}\}.
```
A **J-family** is a family of Schwartz functions f<sub>θ</sub> on ℝ<sup>n</sup>, θ ∈ 𝒟<sub>J</sub> (some may be zero), with
supp f̂<sub>θ</sub> ⊂ Θ(θ). So b<sup>−J</sup> is the size of the caps, δ = b<sup>−2J</sup>.

**Definition (no concentration near hyperplanes).** Let C<sub>0</sub> ≥ 1, 0 < γ ≤ 1. A function m: 𝒟<sub>J</sub> → [0,∞) satisfies
NC(C<sub>0</sub>,γ) if for all 0 ≤ i ≤ J, Q ∈ 𝒟<sub>i</sub>, unit vectors e ∈ ℝ<sup>d</sup>, σ ∈ ℝ and $`b^{-(J-i)}\le u\le1`$
```math
\sum_{\theta\in𝒟_J(Q),\ |c_\theta\cdot e-\sigma|\le u b^{-i}} m(\theta)\ \le\ C_0u^\gamma\sum_{\theta\in𝒟_J(Q)}m(\theta).\qquad\text{(NC)}
```
This is the discrete form of a known condition. For measures it is called "absolutely decaying" (Kleinbock, Lindenstrauss and Weiss; see T. Das, L. Fishman, D. Simmons, M. Urbański, arXiv:1504.04778v5, Definition 1.1) or "uniformly affinely non-concentrated"
(O. Khalil, arXiv:2305.00527v3, Section 1.2; S. Baker, O. Khalil, T. Sahlsten, arXiv:2407.16699v3, Definition 1.1 and Remark 1.2). Khalil notes there that a large class of dynamically defined measures is known to have this property; this is the background of Corollary E.

**Theorem A.** Let n ≥ 2, 2 < p < p<sub>c</sub>. There is a constant $`C=C(n,p,b,L,A,C_0,\gamma)`$ such that for all J ≥ 0, all J-families
(f<sub>θ</sub>) and all m with NC(C<sub>0</sub>,γ) and $`\|f_\theta\|_p^2\le m(\theta)`$ for all θ
```math
\Big\|\sum_\theta f_\theta\Big\|_p\le C\Big(\sum_\theta m(\theta)\Big)^{1/2}.
```
In particular, if $`m(\theta)=\|f_\theta\|_p^2`$ satisfies NC(C<sub>0</sub>,γ), then $`\|\sum f_\theta\|_p\le C(\sum\|f_\theta\|_p^2)^{1/2}`$.

**Theorem B.** Let n ≥ 2, 2 ≤ p < p<sub>c</sub>, 2 < r ≤ ∞. There is $`C=C(n,p,r,L,A)`$ such that for all J ≥ 0, with b = 2, ρ = 2<sup>−J</sup>, and all
J-families
```math
\Big\|\sum_\theta f_\theta\Big\|_p\le C\rho^{-d(\frac12-\frac1r)}\Big(\sum_\theta\|f_\theta\|_p^r\Big)^{1/r}\qquad(1.1)
```
(for r = ∞ the last factor is max<sub>θ</sub> ‖f<sub>θ</sub>‖<sub>p</sub>).

The power of ρ is sharp for every r (II.7). With an additional factor δ<sup>−ε</sup>, Theorem B and the sharpness of its exponent up to δ<sup>−ε</sup> are known: T. Yang, arXiv:2404.17748v3, Theorems 4 and 8; more generally S. Guo, C. Oh, R. Zhang, P. Zorin-Kranich, arXiv:2011.09451v2, Theorem 1.1.

**Corollary C (ℓ<sup>p</sup> decoupling).** Let 2 ≤ p < p<sub>c</sub>, 0 < δ ≤ 1, let f ∈ L<sup>p</sup>(ℝ<sup>n</sup>), and let f̂ be supported in the δ-neighbourhood of
$`\{(\xi,|\xi|^2):|\xi_i|\le1/2\}`$. Let f = ∑<sub>θ</sub> f<sub>θ</sub> be the decomposition into caps of side δ<sup>1/2</sup>: the f<sub>θ</sub> are the Fourier restrictions of f to the parts of this neighbourhood over the cubes of a partition of ℝ<sup>d</sup> into cubes of side δ<sup>1/2</sup>. Then
$`\|f\|_p\le C_{n,p}\,\delta^{-\frac{n-1}4+\frac{n-1}{2p}}(\sum_\theta\|f_\theta\|_p^p)^{1/p}`$. The same holds for the finitely overlapping cover of Bourgain and Demeter (2.4).

**Corollary D (exponential sums).** Let 2 ≤ p < p<sub>c</sub>, 2 < r ≤ ∞. There is C = C(d,p,r) such that for all 0 < ρ ≤ 1, all ρ-separated sets Λ ⊂ [0,1]<sup>d</sup>, all R ≥ ρ<sup>−2</sup>,
every ball B of radius R and all a<sub>ξ</sub> ∈ ℂ
```math
\Big(\frac1{|B|}\int_B\Big|\sum_{\xi\in\Lambda}a_\xi e^{i(x\cdot\xi+t|\xi|^2)}\Big|^pdx\,dt\Big)^{1/p}\le C\rho^{-d(\frac12-\frac1r)}\|a\|_{\ell^r}.
```
For instance, for |a<sub>k</sub>| ≤ 1 and $`p<\frac{2(d+2)}d`$, $`\big\|\sum_{k\inℤ^d,|k|\le N}a_ke^{i(k\cdot x+|k|^2t)}\big\|_{L^p(𝕋^{d+1})}\le C_{d,p}N^{d/2}`$. For the phases $`k\cdot x+t\sum_i\beta_ik_i^2`$, β<sub>i</sub> > 0, the same bound holds in $`L^p(𝕋^d\times[0,1])`$ with a constant that also depends on β.
(On tori ℓ<sup>2</sup> estimates without loss are known, and they contain these bounds: for d = 1 and 2 < p < 6 by Y. Deng, C. Fan, S. Guo, Z. Guo and Y. Luo, arXiv:2609.18670v2, Corollary 1.2; for the square torus with d = 2 and p < 4 and for rational tori with d ≥ 2 and $`p\le2+\frac2d+\varepsilon_d`$ by K. Yang, arXiv:2612.31158v1, Theorems 1.5 and 1.7;
for all flat tori with d ≥ 2 and p < 2+2/d by Z. Wang, Hexagon 2612.09439v2, Theorem 1.1; for all flat tori with d = 2 and p < 4 in [P3], Corollary D. In the same way Theorem 1 of Part I gives them for d ≥ 3 and $`p<2+\frac2{d-1}`$. So the displayed bound is new, as far as we know, for d ≥ 3 and $`2+\frac2{d-1}\le p<2+\frac4d`$.)

**Corollary E (fractal sets of caps).** Let $`D\subset\{0,\dots,b-1\}^d`$ be not contained in an affine hyperplane, H ≥ 1, and
let 𝒞<sub>J</sub> ⊂ 𝒟<sub>J</sub> be the set of the cubes $`\sum_{i=1}^Jb^{-i}v_i+[0,b^{-J})^d`$ with v<sub>1</sub>, …, v<sub>J</sub> ∈ D. If f<sub>θ</sub> = 0 for θ ∉ 𝒞<sub>J</sub> and
$`\max_{𝒞_J}\|f_\theta\|_p\le H\min_{𝒞_J}\|f_\theta\|_p`$, then for 2 ≤ p < p<sub>c</sub>
$`\|\sum f_\theta\|_p\le C(n,p,b,L,A,H)\,(\sum\|f_\theta\|_p^2)^{1/2}`$.
(For sets of caps of this kind on the parabola, estimates with a loss δ<sup>−ε</sup> and exponents p ≥ 6 = p<sub>c</sub> are in A. Chang, J. de Dios Pont, R. Greenfeld, A. Jamneshan, Z. K. Li, J. Madrid, arXiv:2012.11458v2, Theorem 1.1, and C. Demeter, Y. Fu, arXiv:2605.24109v1, Theorem 1.)

**Remark (general functions).** The theorems are stated for Schwartz functions. They hold with the same constants (for slightly larger
L, A) for f<sub>θ</sub> ∈ L<sup>p</sup> with $`\mathrm{supp}\,\hat f_\theta\subset\Theta_{L,A}(\theta)`$: such f<sub>θ</sub> is smooth with bounded derivatives; apply the
theorem to f<sub>θ</sub>(X)φ(ϵX), where φ is Schwartz, φ(0) = 1, φ̂ ∈ C<sub>c</sub><sup>∞</sup>, φ̂ ≥ 0, so that ‖φ‖<sub>∞</sub> = 1, and let ϵ → 0 (Fatou on the left, $`\|f_\theta\varphi(\epsilon\,\cdot)\|_p\le\|f_\theta\|_p`$ on the
right).

**Constants.** C denotes constants that depend only on n, p, b, L, A (and on further parameters if indicated). They may change from line to line. They never
depend on j, J, on the functions, or on m.

## II.2 Tools

**2.1 Sub-sums.** Let (f<sub>θ</sub>) be a J-family, 0 ≤ j ≤ J, τ ∈ 𝒟<sub>j</sub>, $`F_\tau=\sum_{\theta\in𝒟_J(\tau)}f_\theta`$. Since $`|c_\theta-c_\tau|\le\sqrt d\,b^{-j}`$,
```math
\mathrm{supp}\,\hat F_\tau\subset\Theta_{L_1,A}(\tau),\qquad L_1=L+\sqrt d.\qquad(2.1)
```

**2.2 Parabolic rescaling.** Let $`\tau=a+[0,s)^d\in𝒟_i`$, s = b<sup>−i</sup>, and $`𝒜(x,t)=(s(x+2ta),s^2t)`$. Given G, define G̃ by
$`G(x,t)=e^{i(a\cdot x+|a|^2t)}\tilde G(𝒜(x,t))`$. A frequency (ξ̃,η̃) of G̃ corresponds to the frequency
ξ = a+sξ̃, $`\eta=|a|^2+2sa\cdot\tilde\xi+s^2\tilde\eta`$ of G, and $`\eta-|\xi|^2=s^2(\tilde\eta-|\tilde\xi|^2)`$. Hence, for θ ∈ 𝒟<sub>J</sub>(τ) and
$`\tilde\theta=s^{-1}(\theta-a)\in𝒟_{J-i}`$: $`\mathrm{supp}\,\hat G\subset\Theta_{L,A}(\theta)`$ if and only if $`\mathrm{supp}\,\hat{\tilde G}\subset\Theta_{L,A}(\tilde\theta)`$, with the same L, A.
All p-th powers of L<sup>p</sup> norms are multiplied by the same factor: $`\|G\|_p^p=s^{-(d+2)}\|\tilde G\|_p^p`$.

**2.3 Weights.** Let N<sub>0</sub> = n+1. For τ ∈ 𝒟<sub>j</sub> put
```math
w_\tau(x,t)=b^{-j(d+2)}\big(1+b^{-j}|x+2tc_\tau|+b^{-2j}|t|\big)^{-N_0}.
```
Then $`\int w_\tau=C_n<\infty`$, and:

(i) $`w_\tau(X+Z)\le C(1+b^{-j}|Z|)^{N_0}w_\tau(X)`$ for all X, Z ∈ ℝ<sup>n</sup>, because the function $`|(x,t)|_\tau=b^{-j}|x+2tc_\tau|+b^{-2j}|t|`$ is subadditive and even and $`|Z|_\tau\le Cb^{-j}|Z|`$.

(ii) If supp Ĝ ⊂ Θ(τ), then $`|G|^2\le C|G|^2*w_\tau`$ pointwise. Indeed Θ(τ) is contained in the set of the points
$`(c_\tau+\xi',|c_\tau|^2+2c_\tau\cdot\xi'+\eta')`$ with |ξ′| ≤ Lb<sup>−j</sup>, $`|\eta'|\le(A+L^2)b^{-2j}`$. Take a Schwartz function φ with φ̂ = 1 on
$`\{|\xi'|\le L,|\eta'|\le A+L^2\}`$ and $`\Phi(x,t)=e^{i(c_\tau\cdot x+|c_\tau|^2t)}b^{-j(d+2)}\varphi(b^{-j}(x+2tc_\tau),b^{-2j}t)`$. Then G = G\*Φ, |Φ| ≤ Cw<sub>τ</sub>, and by Cauchy-Schwarz
$`|G|^2\le\|\Phi\|_1\,|G|^2*|\Phi|`$.

(iii) In the situation of 2.2, for θ ∈ 𝒟<sub>J</sub>(τ): $`|(x,t)|_\theta=|𝒜(x,t)|_{\tilde\theta}`$, since $`x+2tc_\theta=s^{-1}(\tilde x+2\tilde tc_{\tilde\theta})`$ for $`(\tilde x,\tilde t)=𝒜(x,t)`$. Therefore
$`|G|^2*w_\theta=(|\tilde G|^2*w_{\tilde\theta})\circ𝒜`$.

**2.4 The theorem of Bourgain and Demeter.** We use [BD, Theorem 1.1] at p = p<sub>c</sub>: *if f̂ is supported in the δ-neighbourhood of
$`P^{n-1}=\{(\xi,|\xi|^2):|\xi_i|\le1/2\}`$, then for every ε > 0,* $`\|f\|_{p_c}\le C_\varepsilon\delta^{-\varepsilon}(\sum_{\theta\in𝒫_\delta}\|f_\theta\|_{p_c}^2)^{1/2}`$; here 𝒫<sub>δ</sub> is a
finitely overlapping cover by the regions $`\{(\xi,\eta+|\xi|^2):\xi\in C_\theta,|\eta|\le2\delta\}`$, C<sub>θ</sub> runs over cubes of side δ<sup>1/2</sup> with centres in
$`\frac{\delta^{1/2}}2ℤ^{d}\cap[-\frac12,\frac12]^{d}`$, and f<sub>θ</sub> is the Fourier restriction of f to θ.

**Lemma 2.1.** Let L′, A′ ≥ 1, ε > 0. There is $`C=C(n,b,L',A',\varepsilon)`$ such that for all i ≥ 0 and Schwartz functions G<sub>κ</sub>, κ ∈ 𝒟<sub>i</sub>, with
$`\mathrm{supp}\,\hat G_\kappa\subset\Theta_{L',A'}(\kappa)`$: $`\ \|\sum_\kappa G_\kappa\|_{p_c}\le Cb^{i\varepsilon}(\sum_\kappa\|G_\kappa\|_{p_c}^2)^{1/2}`$.

*Proof.* If b<sup>i</sup> < 8(L′+A′) use Cauchy-Schwarz. Let b<sup>i</sup> ≥ 8(L′+A′). Split [0,1)<sup>d</sup> into 4<sup>d</sup> cubes of side 1/4 and 𝒟<sub>i</sub> into 4<sup>d</sup> classes according to the position of c<sub>κ</sub>; it
suffices to treat one class. By 2.2 with s = 1 (with a the centre of the cube of side 1/4) we may assume $`c_\kappa\in[-\frac18,\frac18]^d`$ for all κ of the class. Let
$`\delta=A'b^{-2i}<1`$. The function f = ∑G<sub>κ</sub> has Fourier support in $`\{|\xi_l|\le\frac18+L'b^{-i}\le\frac14,\ |\eta-|\xi|^2|\le\delta\}`$, which is contained in the δ-neighbourhood of P<sup>n−1</sup>, and
$`f_\theta=\sum_\kappa1_{C_\theta}(D_x)G_\kappa`$, where $`1_{C_\theta}(D_x)`$ is the multiplier operator with symbol 1<sub>C<sub>θ</sub></sub>(ξ). It is bounded on L<sup>p<sub>c</sub></sup> with norm ≤ C (composition of 2d
half-space multipliers). For each θ at most C of the cubes κ contribute, and each κ contributes to at most C of the θ, because
the side of C<sub>θ</sub> is $`A'^{1/2}b^{-i}`$. Hence $`\sum_\theta\|f_\theta\|_{p_c}^2\le C\sum_\kappa\|G_\kappa\|_{p_c}^2`$, and [BD] gives the claim (with 2ε for ε). □

## II.3 Refined decoupling with the square function as a weight

For functions G<sub>τ</sub>, τ ∈ 𝒟<sub>j</sub>, with supp Ĝ<sub>τ</sub> ⊂ Θ(τ) put G = ∑<sub>τ</sub> G<sub>τ</sub> and
```math
S=\Big(\sum_{\tau\in𝒟_j}|G_\tau|^2*w_\tau\Big)^{1/2}.
```
If not all G<sub>τ</sub> vanish, then S > 0 everywhere.

**Proposition 3.1.** Let 2 ≤ p ≤ p<sub>c</sub>, ε > 0. There is $`C_\varepsilon=C(n,p,b,L,A,\varepsilon)`$ such that for all j ≥ 0 and all Schwartz functions G<sub>τ</sub> as above
```math
\int_{ℝ^n}|G|^{p_c}S^{-(p_c-p)}\,dX\ \le\ C_\varepsilon b^{j\varepsilon}\Big(\sum_{\tau\in𝒟_j}\|G_\tau\|_p^2\Big)^{p/2}.\qquad(3.1)
```

For p = p<sub>c</sub> this is Lemma 2.1. For p = 2 the inequality is, up to rapidly decreasing tails, the dual form of a known one; this and the relation to refined decoupling are explained in the remark at the end of this section, which is not used later.
The induction in the following proof (decoupling at the scale R<sup>1/2</sup> on small cubes, parabolic rescaling, R → R<sup>1/2</sup>, where R = b<sup>2j</sup>) is the one of Guth, Iosevich, Ou and Wang in [GIOW, Section 4]. It goes back to the refined Strichartz estimates of Du, Guth and Li and of Du, Guth, Li and Zhang, as C. Demeter explains in arXiv:2002.09525v1, Section 1.

*Proof.* Let 𝔇(j) be the best constant in (3.1), that is, with 𝔇(j) in place of C<sub>ε</sub> b<sup>jε</sup>. It is finite: by Cauchy-Schwarz and 2.3(ii), $`|G|^2\le b^{jd}\sum|G_\tau|^2\le Cb^{jd}S^2`$, so
$`|G|^{p_c}S^{-(p_c-p)}\le(Cb^{jd})^{(p_c-p)/2}|G|^p`$, and $`\|G\|_p\le b^{jd/2}(\sum\|G_\tau\|_p^2)^{1/2}`$.

We claim that for j ≥ 2 and i = ⌈j/2⌉
```math
𝔇(j)\le C_\varepsilon b^{i\varepsilon}\,𝔇(j-i).\qquad(3.2)
```
Iterating (3.2) down to j = 1 takes at most 1 + log<sub>2</sub> j steps, and the sum of the numbers i is j−1. So $`𝔇(j)\le C_\varepsilon^{1+\log_2j}b^{j\varepsilon}𝔇(1)\le C'_\varepsilon b^{2j\varepsilon}`$, which is (3.1).

*Proof of (3.2).* Let $`\lambda=b^{2i}\in\{b^j,b^{j+1}\}`$. For κ ∈ 𝒟<sub>i</sub> put $`G_\kappa=\sum_{\tau\in𝒟_j(\kappa)}G_\tau`$ and $`S_\kappa^2=\sum_{\tau\in𝒟_j(\kappa)}|G_\tau|^2*w_\tau`$. Then
G = ∑<sub>κ</sub> G<sub>κ</sub>, $`S^2=\sum_\kappa S_\kappa^2`$, and $`\mathrm{supp}\,\hat G_\kappa\subset\Theta_{L_1,A}(\kappa)`$ by (2.1). We omit the κ with G<sub>τ</sub> = 0 for all τ ⊂ κ.

Tile ℝ<sup>n</sup> by cubes Q of side λ with centres X<sub>Q</sub>. By 2.3(i), for all Y ∈ ℝ<sup>n</sup>
```math
C^{-1}h_Q(Y)^{-N_0}\,S_\kappa(X_Q)^2\le S_\kappa(Y)^2\le Ch_Q(Y)^{N_0}\,S_\kappa(X_Q)^2,\qquad h_Q(Y)=1+\lambda^{-1}\,\mathrm{dist}(Y,Q),\qquad(3.3)
```
and the same for S. Let ψ be a Schwartz function with |ψ| ≥ 1 on $`[-\frac12,\frac12]^n`$ and supp ψ̂ ⊂ B(0,1), and $`\psi_Q(X)=\psi(\lambda^{-1}(X-X_Q))`$. The function G<sub>κ</sub> ψ<sub>Q</sub> has its Fourier
support in the b<sup>−2i</sup>-neighbourhood of $`\Theta_{L_1,A}(\kappa)`$, which is contained in Θ<sub>L′,A′</sub>(κ) with L′, A′ depending only on n, L, A. By Lemma 2.1
```math
\int_Q|G|^{p_c}\le\int\Big|\sum_\kappa G_\kappa\psi_Q\Big|^{p_c}\le C_\varepsilon b^{i\varepsilon}\Big(\sum_\kappa a_\kappa^{2/p_c}\Big)^{p_c/2},\qquad a_\kappa=\int|G_\kappa\psi_Q|^{p_c}.\qquad(3.4)
```
Write $`s_\kappa=S_\kappa(X_Q)>0`$ and $`a_\kappa=s_\kappa^{p_c-p}b_\kappa`$. By Hoelder's inequality with the exponents $`\frac{p_c}{p_c-p}`$ and $`\frac{p_c}p`$ (nothing to do if p = p<sub>c</sub>)
```math
\Big(\sum_\kappa a_\kappa^{2/p_c}\Big)^{p_c/2}=\Big(\sum_\kappa s_\kappa^{2\frac{p_c-p}{p_c}}\,b_\kappa^{2/p_c}\Big)^{p_c/2}\le\Big(\sum_\kappa s_\kappa^2\Big)^{\frac{p_c-p}2}\Big(\sum_\kappa b_\kappa^{2/p}\Big)^{p/2} =S(X_Q)^{p_c-p}\Big(\sum_\kappa b_\kappa^{2/p}\Big)^{p/2}.
```
On Q we have $`S^{-(p_c-p)}\le CS(X_Q)^{-(p_c-p)}`$. Therefore
```math
\int_Q|G|^{p_c}S^{-(p_c-p)}\le C_\varepsilon b^{i\varepsilon}\Big(\sum_\kappa b_{\kappa,Q}^{2/p}\Big)^{p/2},\qquad b_{\kappa,Q}=s_\kappa^{-(p_c-p)}\int|G_\kappa\psi_Q|^{p_c}\le C\int|G_\kappa|^{p_c}S_\kappa^{-(p_c-p)}h_Q^{-n-1}.\qquad(3.5)
```
In the last step we used (3.3), $`s_\kappa^{-(p_c-p)}\le Ch_Q(Y)^{N_0(p_c-p)/2}S_\kappa(Y)^{-(p_c-p)}`$, and the rapid decay of ψ. Now sum over Q. Since p/2 ≥ 1, Minkowski's inequality in ℓ<sup>p/2</sup> and $`\sum_Qh_Q^{-n-1}\le C`$ give
```math
\int|G|^{p_c}S^{-(p_c-p)}\le C_\varepsilon b^{i\varepsilon}\Big(\sum_\kappa\Big(\sum_Qb_{\kappa,Q}\Big)^{2/p}\Big)^{p/2}\le C_\varepsilon b^{i\varepsilon}\Big(\sum_\kappa\Big(\int|G_\kappa|^{p_c}S_\kappa^{-(p_c-p)}\Big)^{2/p}\Big)^{p/2}.\qquad(3.6)
```
For fixed κ the rescaling 2.2 maps (G<sub>τ</sub>)<sub>τ⊂κ</sub> to a family of the same type indexed by 𝒟<sub>j−i</sub>; by 2.3(iii) it maps S<sub>κ</sub> to the function S of the new family. The integral of $`|G_\kappa|^{p_c}S_\kappa^{-(p_c-p)}`$ and the numbers
‖G<sub>τ</sub>‖<sub>p</sub><sup>p</sup> are multiplied by the same factor b<sup>i(d+2)</sup>. Hence $`\int|G_\kappa|^{p_c}S_\kappa^{-(p_c-p)}\le𝔇(j-i)(\sum_{\tau\subset\kappa}\|G_\tau\|_p^2)^{p/2}`$. Insert this into (3.6): the right-hand side is
$`C_\varepsilon b^{i\varepsilon}𝔇(j-i)(\sum_\tau\|G_\tau\|_p^2)^{p/2}`$. □

**Corollary 3.2.** Let 2 ≤ p < p<sub>c</sub>, η > 0. There is $`C_\eta=C(n,p,b,L,A,\eta)`$ such that for all j and $`(G_\tau)_{\tau\in𝒟_j}`$ as above
```math
\int|G|^p\le b^{j\eta p}\int S^p+C_\eta b^{-j\eta(p_c-p)/2}\Big(\sum_\tau\|G_\tau\|_p^2\Big)^{p/2}.
```
*Proof.* Where |G| ≤ b<sup>jη</sup> S, use $`|G|^p\le b^{j\eta p}S^p`$. Where |G| > b<sup>jη</sup> S, use $`|G|^p\le|G|^{p_c}(b^{j\eta}S)^{-(p_c-p)}`$ and (3.1) with ε = η(p<sub>c</sub>−p)/2. □

**Remark (comparison for p = 2).** (a) Put R = b<sup>2j</sup>, $`\varkappa=\frac{n+1}2=(\frac{p_c}2)'`$. In the present notation and up to tails, Theorem 4.1 of A. Carbery, M. Iliopoulou and H. Wang, arXiv:2302.11877v3, reads
```math
\int|G|^2w\le C_\varepsilon R^\varepsilon\Big(\int S^2w^\varkappa\Big)^{\frac1\varkappa}\big(\|G\|_2^2\big)^{1-\frac1\varkappa}\qquad(w\ge0).
```
They call it essentially a reformulation of the refined decoupling theorem. For $`w=(|G|/S)^{p_c-2}`$ both integrals are equal to $`I=\int|G|^{p_c}S^{-(p_c-2)}`$, so $`I\le C_\varepsilon R^\varepsilon I^{1/\varkappa}(\|G\|_2^2)^{1-1/\varkappa}`$, which is (3.1) for p = 2; conversely, (3.1) for p = 2 and Hölder's inequality give the displayed estimate.
See also A. Carbery, Z. K. Li, Y. Pang and P.-L. Yung, arXiv:2510.04345v2, Theorems 2.1 and 2.2, for curves.

(b) Let δ<sub>0</sub> > 0 and take $`N_0\ge n+\frac{n-1}{2\delta_0}`$ in 2.3 (the proofs of II.2 and II.3 work for every N<sub>0</sub> ≥ n+1, with constants that depend on N<sub>0</sub>). Then (3.1) for p = 2 implies refined decoupling in the form in which the multiplicity is counted with tubes fattened by R<sup>δ<sub>0</sub></sup> (C. Demeter, arXiv:2002.09525v1, Theorem 1.4; cf. [GIOW, Theorem 4.2]).
Indeed, let G = ∑<sub>T</sub> G<sub>T</sub> be a sum of wave packets of height about h. On a cube of side R<sup>1/2</sup> which meets at most M ≥ 1 fat tubes, $`S^2\le C(M+R^{\frac{n-1}2-\delta_0(N_0-n)})h^2\le C'Mh^2`$. So on the union of these cubes $`\int|G|^{p_c}\le C(Mh^2)^{\frac{p_c}2-1}R^\varepsilon\sum_\tau\|G_\tau\|_2^2\le CR^\varepsilon M^{\frac{p_c}2-1}\sum_T\|G_T\|_{p_c}^{p_c}`$.
Some fattening is necessary: if packets may be essentially supported in 2T while the multiplicity is counted with T, the estimate is false (S. Singh, V. P. Singh Parmar, arXiv:2608.28711v1, Theorem 1.1).
Conversely, (3.1) for 2 < p < p<sub>c</sub> can be deduced from refined decoupling with fattened tubes by dyadic pigeonholing, as the audit of Part II points out.

## II.4 Almost orthogonality of the squares |F<sub>τ</sub>|<sup>2</sup>

Let $`(f_\theta)_{\theta\in𝒟_J}`$ be a J-family, 0 ≤ j ≤ J, $`F_\tau=\sum_{\theta\in𝒟_J(\tau)}f_\theta`$ for τ ∈ 𝒟<sub>j</sub>, and $`C_1=2(L+\sqrt d+A)`$.

**Proposition 4.1.** Let 2 < p < ∞, q = p/2, $`\alpha_q=\frac12\min(\frac1q,1-\frac1q)>0`$. Let ρ<sub>τ</sub> ≥ 0 (τ ∈ 𝒟<sub>j</sub>) with ∑ρ<sub>τ</sub> ≤ 1 and F<sub>τ</sub> = 0 whenever ρ<sub>τ</sub> = 0. Put
```math
\mu=\sup_{|e|=1,\ \sigma\inℝ}\ \sum_{\tau\in𝒟_j:\ |c_\tau\cdot e-\sigma|\le C_1b^{-j}}\rho_\tau .
```
Then, with $`C=C(n,p,b,L,A)`$,
```math
\Big\|\sum_{\tau\in𝒟_j}|F_\tau|^2*w_\tau\Big\|_q\le C\sum_{\theta\in𝒟_J}\|f_\theta\|_p^2+C\mu^{\alpha_q}\max_{\rho_\tau>0}\frac{\|F_\tau\|_p^2}{\rho_\tau}.
```

*Proof.* Let $`\zeta\in C_c^\infty(ℝ^d)`$, ζ = 1 on {|ω| ≤ 1}, supp ζ ⊂ {|ω| ≤ 2}, and let P be the multiplier operator with symbol ζ(b<sup>J</sup> ω), where (ω,σ) are the frequency
variables. It is bounded on every L<sup>s</sup>, 1 ≤ s ≤ ∞, with norm ‖ζ̌‖<sub>1</sub>. Write $`|F_\tau|^2=N_\tau+O_\tau`$, $`N_\tau=P(|F_\tau|^2)`$.

*The part N<sub>τ</sub>.* $`|F_\tau|^2=\sum_{\theta,\theta'\subset\tau}f_\theta\bar f_{\theta'}`$, and the frequencies (ω,σ) of f<sub>θ</sub> f̄<sub>θ′</sub> satisfy $`|\omega-(c_\theta-c_{\theta'})|\le2Lb^{-J}`$. So only pairs with
$`|c_\theta-c_{\theta'}|\le(2+2L)b^{-J}`$ contribute to N<sub>τ</sub>; for each θ there are at most C such θ′. Hence $`\|N_\tau\|_q\le C\sum_{\theta\subset\tau}\|f_\theta\|_p^2`$, and
$`\|\sum_\tau N_\tau*w_\tau\|_q\le C\sum_\theta\|f_\theta\|_p^2`$.

*The part O<sub>τ</sub>: location of the frequencies.* Let $`(\omega,\sigma)=(\xi-\xi',\eta-\eta')`$ with (ξ,η) ∈ Θ(θ), (ξ′,η′) ∈ Θ(θ′), θ, θ′ ⊂ τ, |ω| ≥ b<sup>−J</sup>. Then
$`|\sigma-(|\xi|^2-|\xi'|^2)|\le2Ab^{-2J}\le2Ab^{-j}|\omega|`$, and
$`|\xi|^2-|\xi'|^2=2c_\tau\cdot\omega+\omega\cdot((\xi-c_\tau)+(\xi'-c_\tau))`$, where $`|\xi-c_\tau|,|\xi'-c_\tau|\le(L+\sqrt d)b^{-j}`$. So the Fourier transform of O<sub>τ</sub> (a Schwartz function) is supported in
```math
\Gamma_\tau=\{(\omega,\sigma):\ |\sigma-2c_\tau\cdot\omega|\le C_1b^{-j}|\omega|,\ |\omega|\ge b^{-J}\}.\qquad(4.1)
```
Let χ ∈ C<sub>c</sub><sup>∞</sup>(ℝ), 0 ≤ χ ≤ 1, χ = 1 on [−1,1], supp χ ⊂ [−2,2], and
```math
m_\tau(\omega,\sigma)=\chi\Big(\frac{b^j(\sigma-2c_\tau\cdot\omega)}{C_1|\omega|}\Big)\quad(\omega\ne0).
```
In the variables (ω,σ′), $`\sigma'=b^j(\sigma-2c_\tau\cdot\omega)`$, this is the function χ(σ′/(C<sub>1</sub>|ω|)), which is homogeneous of degree 0 and smooth on ℝ<sup>n</sup>∖{0} (it vanishes near
ω = 0, σ′ ≠ 0). By the Mikhlin multiplier theorem and the invariance of multiplier norms under linear changes of variables, the operator P<sub>τ</sub> with symbol m<sub>τ</sub> satisfies
$`\|P_\tau\|_{L^s\to L^s}\le C_s`$ for 1 < s < ∞, uniformly in τ and j. By (4.1), $`P_\tau(O_\tau*w_\tau)=O_\tau*w_\tau`$.

*An operator.* Let 𝒳 be the disjoint union of copies ℝ<sup>n</sup><sub>τ</sub> of ℝ<sup>n</sup>, one for each τ with ρ<sub>τ</sub> > 0, with the measure ρ<sub>τ</sub> dX on ℝ<sup>n</sup><sub>τ</sub>. For g = (g<sub>τ</sub>) put $`Tg=\sum_\tau\rho_\tau P_\tau g_\tau`$.
For 1 < s < ∞, by Hoelder and ∑ρ<sub>τ</sub> ≤ 1,
$`\|Tg\|_s\le C_s\sum\rho_\tau\|g_\tau\|_s\le C_s(\sum\rho_\tau\|g_\tau\|_s^s)^{1/s}=C_s\|g\|_{L^s(𝒳)}`$. For s = 2, by Plancherel and Cauchy-Schwarz,
```math
\|Tg\|_2^2=c_n\int\Big|\sum_\tau\rho_\tau m_\tau\hat g_\tau\Big|^2\le c_n\int\Big(\sum_{\tau:\,m_\tau(\omega,\sigma)\ne0}\rho_\tau\Big)\Big(\sum_\tau\rho_\tau|\hat g_\tau|^2\Big)\le\mu\,\|g\|_{L^2(𝒳)}^2 ,
```
because m<sub>τ</sub>(ω,σ) ≠ 0 implies $`|c_\tau\cdot e-\frac{\sigma}{2|\omega|}|\le C_1b^{-j}`$ with e = ω/|ω|. By the Riesz-Thorin theorem (between s = 2 and some s close to 1 or large) and μ ≤ 1, $`\|T\|_{L^q(𝒳)\to L^q}\le C\mu^{\alpha_q}`$.

*Conclusion.* Apply this to $`g_\tau=\rho_\tau^{-1}O_\tau*w_\tau`$. Since $`Tg=\sum_\tau O_\tau*w_\tau`$ and $`\|O_\tau\|_q\le C\|F_\tau\|_p^2`$,
```math
\Big\|\sum_\tau O_\tau*w_\tau\Big\|_q\le C\mu^{\alpha_q}\Big(\sum_\tau\rho_\tau\frac{\|O_\tau*w_\tau\|_q^q}{\rho_\tau^q}\Big)^{1/q}\le C\mu^{\alpha_q}\max_{\rho_\tau>0}\frac{\|F_\tau\|_p^2}{\rho_\tau}.\qquad\square
```

## II.5 Proof of Theorem A

Fix $`n,p,b,L,A,C_0,\gamma`$ and put q = p/2 > 1. For J ≥ 0 let B<sub>J</sub> be the smallest number such that
```math
\Big\|\sum_\theta f_\theta\Big\|_p^2\le B_J^2\sum_\theta m(\theta)\qquad(5.1)
```
for all J-families (f<sub>θ</sub>) and all m with NC(C<sub>0</sub>,γ) and $`\|f_\theta\|_p^2\le m(\theta)`$. By Cauchy-Schwarz $`B_J\le b^{Jd/2}<\infty`$.

*Rescaling.* Let (f<sub>θ</sub>), m be admissible in (5.1), 0 ≤ j ≤ J, τ ∈ 𝒟<sub>j</sub>, $`m(\tau):=\sum_{\theta\in𝒟_J(\tau)}m(\theta)`$. By 2.2 the functions f̃<sub>θ</sub>, θ ⊂ τ, form a (J−j)-family with the same L, A, and
$`\tilde m(\tilde\theta)=b^{-2j(d+2)/p}m(\theta)`$ is an admissible majorant for it: the condition NC for m̃ and a cube Q̃ ∈ 𝒟<sub>i</sub> is the condition NC for m and the cube Q ∈ 𝒟<sub>i+j</sub> that corresponds to
Q̃, with the same u. Hence
```math
\|F_\tau\|_p^2\le B_{J-j}^2\,m(\tau),\qquad\tau\in𝒟_j.\qquad(5.2)
```

*One step.* Let m be normalised by ∑<sub>θ</sub> m(θ) = 1, let 1 ≤ j ≤ J with $`b^j\ge C_1+\sqrt d`$, and ρ<sub>τ</sub> = m(τ). If ρ<sub>τ</sub> = 0 then F<sub>τ</sub> = 0. If $`|c_\tau\cdot e-\sigma|\le C_1b^{-j}`$, then $`|c_\theta\cdot e-\sigma|\le(C_1+\sqrt d)b^{-j}`$ for all θ ⊂ τ.
So NC with Q = [0,1)<sup>d</sup> and $`u=(C_1+\sqrt d)b^{-j}\in[b^{-J},1]`$ gives μ ≤ Cb<sup>−jγ</sup>, where C depends also on C<sub>0</sub>. Let η > 0. By (2.1) we can apply Corollary 3.2 to G<sub>τ</sub> = F<sub>τ</sub> (with L<sub>1</sub> in place of L); then Proposition 4.1, (5.2), and
$`\sum\|f_\theta\|_p^2\le1`$ give
```math
\|F\|_p^p\le b^{j\eta p}\Big\|\sum_\tau|F_\tau|^2*w_\tau\Big\|_q^q+C_\eta b^{-j\eta(p_c-p)/2}\Big(\sum_\tau\|F_\tau\|_p^2\Big)^q \le b^{j\eta p}\,C\big(1+b^{-j\gamma\alpha_qq}B_{J-j}^{p}\big)+C_\eta b^{-j\eta(p_c-p)/2}B_{J-j}^p .
```
Choose η = γα<sub>q</sub>/4; then $`\eta p=\frac12\gamma\alpha_qq`$, and
```math
B_J^p\le Cb^{j\gamma\alpha_qq/2}+\big(Cb^{-j\gamma\alpha_qq/2}+C_\eta b^{-j\eta(p_c-p)/2}\big)B_{J-j}^p .
```
Now fix j = j<sub>0</sub>, depending only on $`n,p,b,L,A,C_0,\gamma`$, so large that the bracket is at most ½ and $`b^{j_0}\ge C_1+\sqrt d`$. Then $`B_J^p\le C_*+\frac12B_{J-j_0}^p`$ for all J ≥ j<sub>0</sub>, with C<sub>\*</sub> independent of J, and $`B_J\le b^{j_0d/2}`$ for J < j<sub>0</sub>. By induction
$`B_J^p\le2C_*+b^{j_0dp/2}`$ for all J. □

**Remark (which families can have a loss).** We prove the statement on sequences of families in II.0. Let $`m(\theta)=\|f_\theta\|_p^2`$, $`m(Q)=\sum_{\theta\in𝒟_J(Q)}m(\theta)`$, and for Q ∈ 𝒟<sub>i</sub> let κ<sub>Q</sub>(u) be the largest fraction of m(Q) which lies in a slab of relative width u, that is in a set $`\{\theta\in𝒟_J(Q):|c_\theta\cdot e-\sigma|\le ub^{-i}\}`$.
Let u<sub>0</sub> ∈ (0,1], λ ∈ (0,1), and suppose that κ<sub>Q</sub>(u<sub>0</sub>) ≤ λ for all cubes Q of side at least b<sup>−J</sup>/u<sub>0</sub>. Let Q ∈ 𝒟<sub>i</sub> and $`b^{-(J-i)}\le u\le u_0`$, and let l ≥ 0 be the largest integer with b<sup>l</sup> u ≤ u<sub>0</sub>; then i+l ≤ J. In each Q′ ∈ 𝒟<sub>i+l</sub>, Q′ ⊂ Q, the slab has the relative width b<sup>l</sup> u ≤ u<sub>0</sub>, and the side of Q′ is at least b<sup>−J</sup>/u<sub>0</sub>;
so the slab contains at most λm(Q′) of the mass of Q′. The cubes Q′ that it meets lie in the slab of relative width Mu with the same e, σ, $`M=1+\sqrt d\,b/u_0`$, because $`b^{-l}<bu/u_0`$. Hence $`\kappa_Q(u)\le\lambda\,\kappa_Q(Mu)`$. Iteration gives NC(C<sub>0</sub>,γ) with C<sub>0</sub>, γ depending only on u<sub>0</sub>, λ, b, d (for u > u<sub>0</sub> take C<sub>0</sub> ≥ u<sub>0</sub><sup>−1</sup>),
and Theorem A bounds the quotient $`\|\sum f_\theta\|_p/(\sum\|f_\theta\|_p^2)^{1/2}`$ by a constant that does not depend on the family. So a sequence of families whose quotients tend to infinity has only finitely many members with this property. (For measures this self-improvement is Remark 1.2 of Baker, Khalil and Sahlsten, arXiv:2407.16699v3.)

## II.6 Proof of Theorem B

For p = 2 the supports Θ(θ) have bounded overlap, so $`\|\sum f_\theta\|_2\le C(\sum\|f_\theta\|_2^2)^{1/2}`$, and (1.1) follows from Hoelder's inequality. Let 2 < p < p<sub>c</sub>, b = 2, $`N=2^{Jd}=|𝒟_J|`$, $`a(\theta)=\|f_\theta\|_p^2`$.

If r = ∞, take m ≡ max a. It satisfies NC with γ = 1 and C<sub>0</sub> = C<sub>0</sub>(d), because for $`2^{-(J-i)}\le u\le1`$ at most Cu|𝒟<sub>J</sub>(Q)| of the cubes θ ∈ 𝒟<sub>J</sub>(Q), Q ∈ 𝒟<sub>i</sub>, have $`|c_\theta\cdot e-\sigma|\le u2^{-i}`$ (their union lies in the intersection of
Q with a slab of width ≤ Cu2<sup>−i</sup>). Theorem A gives (1.1).

Let 2 < r < ∞, s = r/2 > 1, g = a<sup>s</sup>. For a dyadic cube Q write $`|Q|_J=|𝒟_J(Q)|`$ and $`\langle g\rangle_Q=|Q|_J^{-1}\sum_{\theta\subset Q}g(\theta)`$. Let
```math
Mg(\theta)=\sup_{Q\supset\theta}\langle g\rangle_Q\quad(Q\in\textstyle\bigcup_{i\le J}𝒟_i),\qquad m=(Mg)^{1/s}.
```
(1) m(θ) ≥ a(θ) (take Q = θ).

(2) $`\sum_\theta m(\theta)\le C_sN^{1-1/s}(\sum_\theta g(\theta))^{1/s}`$ with $`C_s=\frac s{s-1}`$. Indeed, for t > 0, {Mg > t} is the disjoint union of the maximal dyadic cubes with ⟨g⟩<sub>Q</sub> > t, so $`|\{Mg>t\}|\le t^{-1}\sum g`$, and
$`\sum m=\int_0^\infty|\{Mg>\lambda^s\}|d\lambda\le\int_0^\infty\min(N,\lambda^{-s}\textstyle\sum g)\,d\lambda=C_sN^{1-1/s}(\sum g)^{1/s}`$.

(3) m satisfies NC with $`\gamma=1-\frac1s=1-\frac2r`$ and C<sub>0</sub> = C<sub>0</sub>(d,r). Let Q ∈ 𝒟<sub>i</sub> and E ⊂ 𝒟<sub>J</sub>(Q). For θ ⊂ Q, $`Mg(\theta)=\max(M_Qg(\theta),h_Q)`$, where M<sub>Q</sub> uses only the cubes contained in Q and $`h_Q=\sup_{Q'\supsetneq Q}\langle g\rangle_{Q'}`$ (h<sub>Q</sub> = 0 for Q = [0,1)<sup>d</sup>) does not depend on θ. As in (2),
```math
\sum_{\theta\in E}m(\theta)\le\int_0^\infty\min\Big(|E|,\lambda^{-s}\sum_{\theta\subset Q}g\Big)d\lambda+|E|h_Q^{1/s}=C_s|E|^{1-\frac1s}|Q|_J^{\frac1s}\langle g\rangle_Q^{1/s}+|E|h_Q^{1/s}\le(C_s+1)\Big(\frac{|E|}{|Q|_J}\Big)^{1-\frac1s}\sum_{\theta\subset Q}m(\theta),
```
since $`\sum_{\theta\subset Q}m(\theta)\ge|Q|_J\max(\langle g\rangle_Q,h_Q)^{1/s}`$. For $`E=\{\theta\in𝒟_J(Q):|c_\theta\cdot e-\sigma|\le u2^{-i}\}`$ we have |E| ≤ Cu|Q|<sub>J</sub>, as for r = ∞.

By Theorem A, (1)-(3), $`\|\sum f_\theta\|_p\le C(\sum m)^{1/2}\le CN^{\frac12-\frac1r}(\sum_\theta\|f_\theta\|_p^r)^{1/r}`$, and $`N^{\frac12-\frac1r}=\rho^{-d(\frac12-\frac1r)}`$. □

## II.7 Sharpness and proofs of the corollaries

**Sharpness of the power in Theorem B.** Let ψ be Schwartz, |ψ| ≥ 1 on the unit ball, supp ψ̂ ⊂ B(0,1), and $`f_\theta(X)=e^{i(x\cdot c_\theta+t|c_\theta|^2)}\psi(\rho^2X)`$. This is a J-family for suitable L, A depending on d. Let B = B(0,ρ<sup>−2</sup>).
The frequencies are ρ-separated and ρ<sup>−2</sup> ≥ Cρ<sup>−1</sup> for small ρ, so $`\int_B|\sum f_\theta|^2\ge cN|B|`$, and by Hoelder's inequality $`\|\sum f_\theta\|_p\ge|B|^{\frac1p-\frac12}\|\sum f_\theta\|_{L^2(B)}\ge cN^{1/2}|B|^{1/p}`$. The right-hand side
of (1.1) is $`\sim\rho^{-d(\frac12-\frac1r)}N^{1/r}|B|^{1/p}=N^{1/2}|B|^{1/p}`$.

**Corollary C.** For p = 2 this is Plancherel's theorem. Let p > 2. For the cover in 2.4 choose a partition of the union of the cubes C<sub>θ</sub> into boxes C<sub>θ</sub>′ ⊂ C<sub>θ</sub>; then $`f=\sum_\theta1_{C'_\theta}(D_x)f_\theta`$, and the operators $`1_{C'_\theta}(D_x)`$ are bounded on L<sup>p</sup> uniformly in θ (half-space multipliers, as in the proof of Lemma 2.1). So it suffices to consider partitions.
After a translation in the sense of 2.2 (s = 1) the cube {|ξ<sub>i</sub>| ≤ ½} becomes [0,1]<sup>d</sup>. Let $`2^{-J}\le\delta^{1/2}<2^{-J+1}`$. Assign to every cap of the decomposition a cube of 𝒟<sub>J</sub> at distance ≤ Cδ<sup>1/2</sup> from its centre, such that
each cube is used at most C<sub>d</sub> times, and add the f<sub>θ</sub> that are assigned to the same cube. This gives a J-family with L, A depending only on d (functions in L<sup>p</sup>; see the remark in II.1). Apply Theorem B with r = p: $`\rho^{-d(\frac12-\frac1p)}\sim\delta^{-\frac{n-1}4+\frac{n-1}{2p}}`$.

**Corollary D.** Let $`2^{-J}\le\rho<2^{-J+1}`$. Assign to each ξ ∈ Λ a cube θ(ξ) ∈ 𝒟<sub>J</sub> whose closure contains ξ; at most C<sub>d</sub> points are assigned to a cube. With ψ as above put
$`f_\theta(X)=\sum_{\theta(\xi)=\theta}a_\xi e^{i(x\cdot\xi+t|\xi|^2)}\psi(R^{-1}(X-X_B))`$. The Fourier support lies in the R<sup>−1</sup>-neighbourhood, R<sup>−1</sup> ≤ ρ<sup>2</sup>, of the points (ξ,|ξ|<sup>2</sup>), so this is a J-family with L, A depending on d, and
$`\|f_\theta\|_p\le CR^{n/p}\sum_{\theta(\xi)=\theta}|a_\xi|`$. Now (1.1) gives the claim. For the torus put ξ = (k+N𝟏)/(2N), $`\rho=\frac1{2N}`$: then $`k\cdot x+|k|^2t=\xi\cdot x'+|\xi|^2t'+\phi(x,t)`$ with $`x'=2Nx-4N^2t𝟏`$, t′ = 4N<sup>2</sup>t and ϕ independent of k; let R → ∞ and use the periodicity.
For $`\sum_i\beta_ik_i^2`$ in place of |k|<sup>2</sup>, β<sub>i</sub> > 0, use $`\xi_i=(\beta_i/\max\beta)^{1/2}(k_i+N)/(2N)`$; the bound holds on 𝕋<sup>d</sup>×[0,1] with constants depending on β (take R ∼ N<sup>2</sup> and use the periodicity in x).

**Corollary E.** For p = 2 use orthogonality. Let p > 2 and $`m(\theta)=\|f_\theta\|_p^2`$. For Q ∈ 𝒟<sub>i</sub> the set 𝒞<sub>J</sub>∩𝒟<sub>J</sub>(Q) is empty or a translate of $`b^{-i}𝒞_{J-i}`$. So it suffices to prove
$`\#\{\theta\in𝒞_J:|c_\theta\cdot e-\sigma|\le u\}\le Cu^\gamma|D|^J`$ for b<sup>−J</sup> ≤ u ≤ 1, with C, γ depending only on b, D; there are finitely many sets D for given b, d. Let V<sub>1</sub>, V<sub>2</sub>, … be independent and uniformly distributed in D, $`Y=\sum_{i\ge1}b^{-i}V_i`$, and
$`\kappa(u)=\sup_{e,\sigma}ℙ(|Y\cdot e-\sigma|\le u)`$. If the cube with the digits V<sub>1</sub>, …, V<sub>J</sub> is counted, then $`|Y\cdot e-\sigma|\le u+\sqrt db^{-J}`$; so the number is at most $`|D|^J\kappa((1+\sqrt d)u)`$, and we need κ(u) ≤ Cu<sup>γ</sup>. The support E of the law of Y is compact and not contained
in a hyperplane (vary V<sub>1</sub>). By compactness there is u<sub>0</sub> ∈ (0,1) such that for all e, σ there is y ∈ E with $`|y\cdot e-\sigma|>2u_0`$. Let $`\sqrt db^{-k}\le u_0`$. Then for every slab $`\{|y\cdot e-\sigma|\le u_0\}`$ there is a word $`(v_1,\dots,v_k)\in D^k`$ such that no Y with these first digits lies in the slab.
Conditioning on the first k digits we get $`\kappa(u)\le(1-|D|^{-k})\kappa(b^ku)`$ for u ≤ u<sub>0</sub>, and iteration gives κ(u) ≤ Cu<sup>γ</sup> for some γ ∈ (0,1]. □

## II.8 What this does and does not settle

* **Settled:** for every n ≥ 2 and the whole range 2 ≤ p < p<sub>c</sub>, the factor δ<sup>−ε</sup> can be removed in ℓ<sup>r</sup> decoupling for every r > 2, in particular in ℓ<sup>p</sup> decoupling, and in ℓ<sup>2</sup> decoupling for families that satisfy the non-concentration condition.
* **Not settled:** the question of Bourgain and Demeter itself (ℓ<sup>2</sup>, arbitrary families) for n ≥ 4 and $`p\ge\frac{2(n-1)}{n-2}`$. *In a small part at the left end of this range the inequality without loss is proved, for every n ≥ 4, in `NOTE-BEYOND-THE-ENERGY-EXPONENT.md`.* The constant given by the proof of Theorem B tends to infinity as r → 2. Whether the best constant stays bounded is exactly the ℓ<sup>2</sup> question (let r → 2 for fixed J; conversely use Hölder's inequality). The proof gives no information when, at most scales b<sup>−j</sup>, the mass in some Cb<sup>−j</sup>-neighbourhood of a hyperplane is at least b<sup>−o(j)</sup> times the total mass: at such a scale
  Proposition 4.1 gives no gain, and Corollary 3.2 loses b<sup>jηp</sup>.
* The endpoint p = p<sub>c</sub> is not touched. No explicit constants are given; they depend on the constant C<sub>ε</sub> of Bourgain and Demeter for one small ε.
* For n = 2, Theorems A and B are contained in the lossless ℓ<sup>2</sup> theorem of Du (arXiv:2612.14426) for all p < 6; for n = 3 they are contained in the ℓ<sup>2</sup> result for p < 4 ([P3], Theorem A, see Part I, Section 2; or Theorem 1); for $`p<\frac{2(n-1)}{n-2}`$, n ≥ 4, they are contained in Theorem 1. New range: n ≥ 4,
  $`\frac{2(n-1)}{n-2}\le p<p_c`$. The proof given here is the same for all n and is independent of those results.

## II.9 What is new and what is due to others

* Due to others: the ℓ<sup>2</sup> decoupling theorem [BD]; refined decoupling ([GIOW, Theorem 4.2]; found independently by Du and Zhang, as stated there), its proof by induction on scales, and its weighted form for p = 2 (Carbery, Iliopoulou and Wang; see the remark in II.3); Theorem B with a factor δ<sup>−ε</sup>, and the sharpness of its exponent up to δ<sup>−ε</sup> (T. Yang; Guo, Oh, Zhang and Zorin-Kranich; see II.1).
  The idea to split ∑|F<sub>τ</sub>|<sup>2</sup> into a part with low frequencies and a part whose pieces are almost orthogonal is the high-low method. It is used by L. Guth, N. Solomon and H. Wang, arXiv:1904.05468v1, for incidences of tubes, and for n = 2 by L. Guth, D. Maldague and H. Wang, arXiv:2009.07953v1, for decoupling with a logarithmic loss; for n = 2 and p < 6 Du removed the loss with pruning ideas from that paper and a telescoping argument inspired by Z. K. Li and P.-L. Yung, arXiv:2609.33949v1.
  The fact that (Mg)<sup>1/s</sup> is an A<sub>1</sub> weight is due to Coifman and Rochberg (the short dyadic argument is included).
* New here, as far as we know: Theorems A and B with their complete proof; the majorant form of Theorem A and the deduction of Theorem B from it; Corollary E; a short proof of (3.1) without wave packets and pigeonholing. We did not find Theorem A or Theorem B in the literature that we could search; this is not a proof of novelty.

**References (read at the cited places).**
[BD] J. Bourgain, C. Demeter, *The proof of the l<sup>2</sup> decoupling conjecture*, arXiv:1403.5335 (TeX source of the last arXiv version, file dated July 2015), Theorem 1.1 and the definitions before it.
[GIOW] L. Guth, A. Iosevich, Y. Ou, H. Wang, *On Falconer's distance set problem in the plane*, arXiv:1808.09346v1 (August 2018), Section 4, Theorem 4.2 (used only for comparison).
The following papers are cited only for comparison and credit; no result of them is used.
J. Du, *Parabola decoupling inequalities with constant loss*, arXiv:2612.14426v1 (9 December 2026), Theorem 1.1 and Section 1.2.
A. Carbery, M. Iliopoulou, H. Wang, *Some sharp inequalities of Mizohata-Takeuchi-type*, arXiv:2302.11877v3 (19 August 2024), Theorem 4.1.
A. Carbery, Z. K. Li, Y. Pang, P.-L. Yung, *A weighted formulation of refined decoupling and inequalities of Mizohata-Takeuchi-type for the moment curve*, arXiv:2510.04345v2 (13 December 2026), Theorems 2.1, 2.2.
C. Demeter, *On the refined Strichartz estimates*, arXiv:2002.09525v1 (21 February 2020), Section 1.
S. Singh, V. P. Singh Parmar, *Repairing the refined-decoupling proof of the 5/4 planar pinned Falconer theorem*, arXiv:2608.28711v1 (28 August 2026), Theorem 1.1.
T. Yang, *Sharp ℓ<sup>q</sup>(L<sup>p</sup>) decoupling for paraboloids*, arXiv:2404.17748v3 (3 May 2024), Theorems 4, 8.
S. Guo, C. Oh, R. Zhang, P. Zorin-Kranich, *Decoupling inequalities for quadratic forms*, arXiv:2011.09451v2 (5 February 2022), Theorem 1.1.
L. Guth, N. Solomon, H. Wang, *Incidence estimates for well spaced tubes*, arXiv:1904.05468v1 (10 April 2019), proof of Proposition 2.1.
L. Guth, D. Maldague, H. Wang, *Improved decoupling for the parabola*, arXiv:2009.07953v1 (16 September 2020), Sections 1, 2.
Z. K. Li, P.-L. Yung, *An improved high-low method for the parabola*, arXiv:2609.33949v1 (27 September 2026), as quoted by Du.
T. Das, L. Fishman, D. Simmons, M. Urbański, *Extremality and dynamically defined measures, part I*, arXiv:1504.04778v5 (15 February 2017), Definition 1.1.
O. Khalil, *Exponential mixing via additive combinatorics*, arXiv:2305.00527v3 (28 December 2024), Section 1.2.
S. Baker, O. Khalil, T. Sahlsten, *Fourier decay from L<sup>2</sup>-flattening*, arXiv:2407.16699v3 (20 December 2024), Definition 1.1, Remark 1.2.
Y. Deng, C. Fan, S. Guo, Z. Guo, Y. Luo, *Sharp Strichartz estimates on the one-dimensional torus*, arXiv:2609.18670v2 (28 October 2026), Corollary 1.2.
K. Yang, arXiv:2612.31158v1 (18 December 2026), Theorems 1.5, 1.7; Z. Wang, Hexagon 2612.09439v2 (27 December 2026), Theorem 1.1 (titles in Part I, Section 11).
A. Chang, J. de Dios Pont, R. Greenfeld, A. Jamneshan, Z. K. Li, J. Madrid, *Decoupling for fractal subsets of the parabola*, arXiv:2012.11458v2 (8 December 2021), Theorem 1.1.
C. Demeter, Y. Fu, *Decoupling for AD-regular sets on the parabola*, arXiv:2605.24109v1 (22 May 2026), Theorem 1.
The papers of Kleinbock, Lindenstrauss and Weiss and of Coifman and Rochberg were not read.
