*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build) that was given only the statement ("every convex cocompact hyperbolic 3-manifold of infinite volume has an essential spectral gap", called "the Claim" below) and the open literature. It is an independent second proof of the theorem of `papers/p399-essential-gap-convex-cocompact-hyperbolic-3-manifolds.pdf`. The route is different: it uses Cohen's theorem on multipliers as a black box and a recursion over blocks of scales, and it counts the points that follow circles. The coordinating AI agent read it line by line and found no gap. No human has checked it. sha256 of the original file: 0a63055b038820aba67de4202e8124ebb265df23a4d512e1465f8dd037f4d35e; only the line under the title and Section 7.5 are reworded here.*

*Display version of 31 December 2026: simple formulas are written as plain text, because GitHub renders only a limited number of formulas per page. The content is unchanged.*

# An essential spectral gap for every convex cocompact hyperbolic 3-manifold of infinite volume

Final version, 30 December 2026.

## 0. Results

Throughout, Γ is a non-elementary, torsion-free, convex cocompact discrete subgroup of G = PSL<sub>2</sub>(ℂ) whose
limit set Λ is not the whole sphere S<sup>2</sup> = ∂ℍ<sup>3</sup>; M = Γ\\ℍ<sup>3</sup> and
$`R(\lambda)=(-\Delta_M-1-\lambda^2)^{-1}`$, continued meromorphically from {Im λ > 0} to ℂ.
There is no further hypothesis; Λ may contain round circles, also infinitely many.
For $`\chi\in C_c^\infty(\{(y,y')\in S^2\times S^2:y\ne y'\})`$ and 0 < h < 1 let
```math
ℬ_\chi(h)v(y)=(2\pi h)^{-1}\int_{S^2}|y-y'|^{2i/h}\chi(y,y')v(y')\,dy' ,
```
|y−y′| the Euclidean distance in ℝ<sup>3</sup> ⊃ S<sup>2</sup>, and $`\Lambda(\epsilon)=\{y:d(y,\Lambda)\le\epsilon\}`$.

**Theorem 1 (fractal uncertainty principle).** There are β > 0 and ρ ∈ (0,1), depending only on Γ, such that
for all C<sub>1</sub> > 0 and χ as above there is C with
```math
\bigl\|𝟏_{\Lambda(C_1h^\rho)}\,ℬ_\chi(h)\,𝟏_{\Lambda(C_1h^\rho)}\bigr\|_{L^2(S^2)\to L^2(S^2)}\le C\,h^{\beta},\qquad 0< h<1 .
```

**Theorem 2 (the Claim).** For every β′ < β only finitely many resonances of M lie in {Im λ > −β′}.
Moreover $`\|\psi R(\lambda)\psi\|_{L^2\to L^2}\le C|\lambda|^{-1-2\min(0,\mathrm{Im}\,\lambda)+\varepsilon}`$ for
|λ| > C<sub>0</sub>, $`\mathrm{Im}\,\lambda\in[-\beta+\varepsilon,1]`$, for every ε > 0 and ψ ∈ C<sub>c</sub><sup>∞</sup>(M).

**Theorem 3 (by-product on circles).** The set of round circles contained in Λ is a closed discrete subset of the space of
round circles and consists of finitely many Γ-orbits. No two different circles contained in Λ are tangent.
A round circle that meets Λ in a set of positive length is contained in Λ.

### Results that are quoted

**(DZ)** S. Dyatlov, J. Zahl, *Spectral gaps, additive energy, and a fractal uncertainty principle*, arXiv:1504.06589v3
(11 May 2016), Definition 1.1 and Theorem 3 (both in Section 1.1), read in the arXiv source. Let M = Γ\\ℍ<sup>n</sup> be convex
co-compact. Definition 1.1: Λ<sub>Γ</sub> satisfies the fractal uncertainty principle with exponent β > 0 if for each
ε > 0 there is ρ ∈ (0,1) such that
$`\|𝟏_{\Lambda_\Gamma(C_1h^\rho)}ℬ_\chi(h)𝟏_{\Lambda_\Gamma(C_1h^\rho)}\|\le Ch^{\beta-\varepsilon}`$, h ∈ (0,1), for every
C<sub>1</sub> and χ ∈ C<sub>0</sub><sup>∞</sup> (off the diagonal), with C depending on C<sub>1</sub>, χ; for n = 3 the operator is the one above. Theorem 3: if
Λ<sub>Γ</sub> satisfies it with exponent β > 0, then the resolvent estimate of Theorem 2 holds, "in particular R(λ) has
finitely many poles in {Im λ > −β+ε} for each ε > 0". (The arXiv page says: to appear in GAFA.)

**(Co)** A. Cohen, *Fractal uncertainty in higher dimensions*, arXiv:2305.05022v2 (5 October 2024; to appear in Annals of Mathematics according to the arXiv page),
Theorem 1.4, read in the arXiv source, in dimension d = 2. Let $`\omega:ℝ^2\to(-\infty,0]`$ satisfy ω(x) = 0 for |x| ≤ 2,
$`|D^a\omega(x)|\le C_{\rm reg}\langle x\rangle^{1-a}`$ for 0 ≤ a ≤ 3, and $`\int_0^\infty\frac{G^*(s)}{1+s^2}ds\le C_{\rm gr}`$, where
$`G^*(s)=\sup_{|x|=s}\int_{1/2}^2|\omega(tx)|dt`$. Then for every σ > 0 there is Θ ∈ L<sup>2</sup>(ℝ<sup>2</sup>) whose Fourier transform
$`\int\Theta(x)e^{-2\pi ix\cdot\xi}dx`$ is supported in {|ξ| ≤ σ}, with |Θ| ≥ ½ on $`\{|x|\le c_2\min(\sigma,\sigma^{-1})\}`$ and
$`|\Theta(x)|\le C_2'\max(\sigma^{-C_2'},e^{3\sigma})\exp\bigl(\tfrac{c_2\sigma}{\max(C_{\rm reg},C_{\rm gr})}\omega(x)\bigr)`$ for all x; c<sub>2</sub> ∈ (0,1] and C<sub>2</sub>′ are absolute constants.

Theorem 1 gives the fractal uncertainty principle of (DZ) with exponent β (the same ρ serves for every ε), and
Theorem 2 is then Theorem 3 of (DZ). **So everything is reduced to Theorem 1**, which is proved in Sections 1-6. Apart from (Co), which is
used once (Lemma 4.3), the proof of Theorem 1 is self-contained.

### Plan

Let h = 2<sup>−N</sup>. A point x near Λ is studied at the scales 2<sup>−j</sup>, 0 ≤ j ≤ N; the scale 2<sup>−a</sup> in x is dual to the scale 2<sup>−(N−a)</sup> in y.

* Section 2: circles in Λ form a uniformly discrete family, and a point x ∈ Λ through which some line stays in Λ for a
  positive proportion of a window around scale r is close, relative to r, to a circle contained in Λ.
* Section 3: an exact recursion that bounds the norm of the operator by a product of norms of finite matrices, one for each block of scales, with a
  constant loss per block; arbitrary sharp cut-offs in the pairs (x,y) are allowed at every block.
* Section 4: if y is *not* close to a circle at a positive proportion of its scales, there is a power gain, whatever x does. This is Cohen's method with
  one damping function for each base frequency, so that parts of Λ near circles do not disturb.
* Section 5: what remains are points x and y that are close to circles at almost all scales. They form sets of dimension 1+ε, and 1+1 = 2 is exactly
  the dimension of the sphere: the Hilbert-Schmidt norm is h<sup>−ε′</sup>. So any fixed power gain, independent of ε, is enough. It comes from the curvature of the phase: two circles
  σ ∋ x, σ′ ∋ y are "orthogonal" for the phase only on a small set of pairs (x,y); off this set van der Corput's lemma gives a gain, and the small
  set is estimated by its measure.

Logical dependence: Lemma 2.3 → 2.4 → 2.5, 2.6 → 2.8; Proposition 3.2 and Lemma 3.3 are independent of Section 2; (Co) → Lemma 4.3 → 4.4 → 4.6 → Proposition 4.2, which with Lemmas 2.2, 2.8 and Section 3 gives Proposition 4.1;
Proposition 5.1 uses Lemma 2.5 and Section 3 only; Section 6 combines Propositions 4.1 and 5.1.

## 1. Notation and reduction to a planar estimate

**1.1 Notation.** ℂ = ℝ<sup>2</sup>, d is the Euclidean distance, B(x,r) the closed disc, $`E(r)=\{x:d(x,E)\le r\}`$; $`|x|_\infty=\max(|x_1|,|x_2|)`$.
𝒟<sub>j</sub> (j ≥ 0) is the set of half-open dyadic squares of side 2<sup>−j</sup>; c<sub>u</sub> is the centre of u ∈ 𝒟<sub>j</sub> and u<sub>j</sub>(x) the element of 𝒟<sub>j</sub> that contains x; "level j" refers to 𝒟<sub>j</sub> or to the scale 2<sup>−j</sup>.
C, c > 0 are absolute constants that may change from line to line; C<sub>Γ</sub> depends only on Γ; other dependences are indicated. |E| is Lebesgue measure (length or area). Norms of
operators and matrices are L<sup>2</sup> → L<sup>2</sup> or ℓ<sup>2</sup> → ℓ<sup>2</sup>.

**1.2 Coordinates.** Choose p<sub>∞</sub> ∈ S<sup>2</sup>∖Λ. After a rotation of S<sup>2</sup> (it conjugates Γ inside G and does not change the operators, up to rotating χ) we use the stereographic projection
from p<sub>∞</sub>. So from now on Λ ⊂ ℂ is **compact**, Λ ⊂ B(0,R<sub>0</sub>).

**1.3 Planar operators.** Let k<sub>0</sub> ≥ 0, $`D_1,D_2\in𝒟_{k_0}`$ with
```math
d_0:=|c_{D_1}-c_{D_2}|\ \ge\ 2^{10-k_0},\qquad(1.1)
```
$`\vartheta\in(d_0^2/4,d_0^2/2]`$, N ∈ ℕ, and
```math
\varphi(x,y)=2\vartheta\log|x-y|,\qquad Tf(x)=2^N\int_{D_2}e^{i2^N\varphi(x,y)}f(y)\,dy\quad(x\in D_1).\qquad(1.2)
```
For ρ ∈ (0,1), C<sub>1</sub> ≥ 1 put $`X=D_1\cap\Lambda(C_12^{-\rho N})`$, $`Y=D_2\cap\Lambda(C_12^{-\rho N})`$. We call $`(k_0,D_1,D_2,C_1)`$ the *position data*; a constant written C(pos) may depend on them and on Γ, never on N, ϑ.

**Proposition 1.1.** There are β > 0, ρ ∈ (0,1) depending only on Γ such that $`\|𝟏_XT𝟏_Y\|\le C(\mathrm{pos})2^{-\beta N}`$ for all N, ϑ and all position data.

*Proposition 1.1 implies Theorem 1.* For h ≥ h<sub>0</sub> the bound is trivial. Let $`\pi:ℂ\to S^2\setminus\{p_\infty\}`$ be the inverse stereographic projection, $`\langle z\rangle=(1+|z|^2)^{1/2}`$. Then
$`|\pi(z)-\pi(w)|=2|z-w|/(\langle z\rangle\langle w\rangle)`$ and $`dy'=4\langle w\rangle^{-4}dA(w)`$. Under the unitary map $`Uf(z)=2\langle z\rangle^{-2}f(\pi(z))`$ the operator ℬ<sub>χ</sub>(h) becomes
$`g\mapsto(2\pi h)^{-1}\int|z-w|^{2i/h}a(z)b(w)\tilde\chi(z,w)g(w)dA(w)`$ with |a| = |b| = 1 and $`\tilde\chi=4\langle z\rangle^{-2}\langle w\rangle^{-2}\chi(\pi z,\pi w)`$ smooth. For h small
$`\pi^{-1}(\Lambda(C_1h^\rho))\subset\Lambda(C_1'h^\rho)\subset B(0,R_0+1)`$ (planar neighbourhoods on the right). On $`B(0,R_0+1)^2`$ the support of χ̃ has distance ≥ δ<sub>χ</sub> > 0 from the diagonal. Fix k<sub>0</sub> with
$`2^{11-k_0}\le\delta_\chi`$ and cut B(0,R<sub>0</sub>+1) into squares of 𝒟<sub>k<sub>0</sub></sub>; a pair D<sub>1</sub>×D<sub>2</sub> that meets supp χ̃ satisfies (1.1). On D<sub>1</sub>×D<sub>2</sub> write $`\tilde\chi=\sum_ku_k(z)v_k(w)`$ with
$`\sum_k\|u_k\|_\infty\|v_k\|_\infty<\infty`$ (Fourier series). Let N be the integer with $`2/(d_0^2h)\le2^N<4/(d_0^2h)`$ and $`\vartheta=2^{-N}/h\in(d_0^2/4,d_0^2/2]`$. Then
$`\frac2h\log|z-w|=2^N\varphi(z,w)`$, $`(2\pi h)^{-1}=2^N\vartheta/2\pi`$ and $`h^\rho\le C(\mathrm{pos})2^{-\rho N}`$. So each term is bounded by Proposition 1.1, applied with a constant C<sub>1</sub> that depends on the original C<sub>1</sub>, on χ and on d<sub>0</sub>; this is allowed because β and ρ in Proposition 1.1 do not depend on the position data. Summing over k and over the finitely many pairs D<sub>1</sub>×D<sub>2</sub> gives Theorem 1. □

**1.4 The phase.** With x, y complexified, $`\varphi=\vartheta(\log\zeta^++\log\zeta^-)`$, $`\zeta^\pm=(x_1-y_1)\pm i(x_2-y_2)`$. On the convex set
```math
𝔻=\{(x,y)\inℂ^2\timesℂ^2:\ |x-c_{D_1}|_\infty<8\cdot2^{-k_0},\ |y-c_{D_2}|_\infty<8\cdot2^{-k_0}\}
```
$`|\zeta^\pm|\ge\frac{31}{32}d_0`$ by (1.1), so φ is holomorphic on 𝔻 and $`|\partial_{x_i}\partial_{y_j}\varphi|\le2\vartheta(\frac{32}{31d_0})^2\le1.1`$. Hence
```math
\Delta(x,x';y,y'):=\varphi(x,y)-\varphi(x',y)-\varphi(x,y')+\varphi(x',y'),\qquad|\Delta(x,x';y,y')|\le5\,|x-x'|_\infty|y-y'|_\infty\quad\text{on }𝔻 .\qquad(1.3)
```
For real points, in complex notation, the gradient of φ in x is $`2\vartheta\,\overline{(x-y)^{-1}}`$, so
```math
|\nabla_x\varphi(x,y)-\nabla_x\varphi(x,y')|=\frac{2\vartheta|y-y'|}{|x-y||x-y'|}\in[\tfrac14|y-y'|,2|y-y'|],\qquad(1.4)
```
and for tangent vectors ξ at x and ζ at y (complex numbers) the mixed second derivative is
```math
\partial_x\partial_y\varphi(\xi,\zeta)=2\vartheta\,\mathrm{Re}\frac{\xi\zeta}{(x-y)^2}.\qquad(1.5)
```

## 2. Round circles in the limit set

ℂ̂ = ℂ∪{∞} with the chordal metric d<sub>s</sub>. ℭ is the space of round circles in ℂ̂ (lines with ∞ included) with the Hausdorff metric; G acts on it transitively. rad σ ∈ (0,∞]
is the Euclidean radius of σ ∈ ℭ. Put
```math
𝒮=\{\sigma\inℭ:\sigma\subset\Lambda\},
```
a closed Γ-invariant subset of ℭ (possibly empty); rad σ ≤ R<sub>0</sub> for σ ∈ 𝒮.

**Facts on Γ.** (F1) Every element of Γ∖{1} is loxodromic; so Γ has no parabolic elements. (F2) Γ\\ hull(Λ) is compact, hull(Λ) ⊂ ℍ<sup>3</sup> the convex hull.
(F3) Λ has empty interior: the boundary ∂Λ in ℂ̂ is closed, Γ-invariant and, as ℂ̂ is connected and ∅ ≠ Λ ≠ ℂ̂, not empty; Λ is the smallest non-empty closed Γ-invariant set; so Λ = ∂Λ.

For x ∈ ℂ, r > 0 let $`g_{x,r}(z)=x+rz`$, an element of G; it maps $`o=(0,1)\inℍ^3`$ (upper half-space) to (x,r).

**Lemma 2.1.** There is a compact set 𝒵 ⊂ G such that for x ∈ Λ, 0 < r ≤ 1 there is γ ∈ Γ with $`k:=\gamma g_{x,r}\in𝒵`$. Then $`g_{x,r}^{-1}\Lambda=k^{-1}\Lambda`$ and $`g_{x,r}^{-1}𝒮=k^{-1}𝒮`$.

*Proof.* Choose x′ ∈ Λ with $`|x-x'|\ge\frac12\,\mathrm{diam}\,\Lambda`$. The geodesic from x to x′ is a half circle in hull(Λ); if r ≤ ¼ diam Λ it contains a point of height r at horizontal distance ≤ r from x. So (x,r) has bounded hyperbolic
distance from hull(Λ), also (by compactness) for $`\frac14\,\mathrm{diam}\,\Lambda\le r\le1`$. By (F2) some γ(x,r) lies in a fixed compact set 𝒵<sub>0</sub>; take $`𝒵=\{k:k(o)\in𝒵_0\}`$. The rest follows from γΛ = Λ, γ𝒮 = 𝒮. □

**Lemma 2.2 (porosity).** There is ν ∈ (0,⅒] such that every disc B(x,r), x ∈ ℂ, 0 < r ≤ 1, contains a disc of radius νr disjoint from Λ.

*Proof.* If $`B(x,r/2)\cap\Lambda=\emptyset`$ this is clear. Otherwise take $`x_1\in\Lambda\cap B(x,r/2)`$ and k ∈ 𝒵 with $`g_{x_1,r/2}^{-1}\Lambda=k^{-1}\Lambda`$. By (F3) B(0,1) contains a disc disjoint from k<sup>−1</sup>Λ; the concentric disc of half the radius is disjoint from k<sub>1</sub><sup>−1</sup>Λ for k<sub>1</sub> near k. Compactness of 𝒵 gives a uniform radius. □

**Lemma 2.3 (no tangent circles).** Two different elements of 𝒮 are not tangent to each other.

*Proof.* For t, s ∈ ℝ let $`𝗎_t=\begin{pmatrix}1&t\\0&1\end{pmatrix}`$, $`𝗏_s=\begin{pmatrix}1&is\\0&1\end{pmatrix}`$, $`𝖺_t=\begin{pmatrix}e^{t/2}&0\\0&e^{-t/2}\end{pmatrix}`$, with groups 𝖴, 𝖵, 𝖠, and $`G_{ℝ}=PSL_2(ℝ)\supset𝖴,𝖠`$. G<sub>ℝ</sub> preserves ℝ̂, $`𝗏_s(\hat{ℝ})=\hat{ℝ}+is`$, 𝖴 and 𝖵 commute, and
$`𝖺_t𝗏_s𝖺_{-t}=𝗏_{e^ts}`$. Let
```math
𝒦=\{\Gamma g\in\Gamma\backslash G:\ g(\hat{ℝ})\subset\Lambda\}.
```
𝒦 is invariant under right multiplication by G<sub>ℝ</sub>, and compact: it is closed, and if g(ℝ̂) ⊂ Λ then g(o) lies in the plane spanned by g(ℝ̂), hence in hull(Λ); use (F2).

Suppose two different circles of 𝒮 are tangent at q. Take g with g(∞) = q and g(ℝ̂) the first circle; the second one is g(ℝ̂ + i s) for some real s ≠ 0. So $`\Gamma g\in𝒦_s:=𝒦\cap𝒦𝗏_{-s}`$. This set is compact, not empty and
𝖴-invariant. Let 𝖸 ⊂ 𝒦<sub>s</sub> be a minimal non-empty closed 𝖴-invariant subset.

*Step 1: there are x ∈ 𝖸 and g<sub>n</sub> → e in G with g<sub>n</sub> ∉ 𝖴, xg<sub>n</sub> ∈ 𝖸.* Let x ∈ 𝖸. The map t ↦ x𝗎<sub>t</sub> is injective, because Γ has no parabolic elements. The ω-limit set of x for t → +∞ is non-empty, closed and
𝖴-invariant, so it is 𝖸 ∋ x: there are t<sub>n</sub> → +∞ with $`x𝗎_{t_n}\to x`$, that is $`x𝗎_{t_n}=xg_n`$, g<sub>n</sub> → e. If $`g_n=𝗎_{\tau_n}`$, then τ<sub>n</sub> → 0 and $`x𝗎_{t_n-\tau_n}=x`$, which contradicts injectivity for large n.

*Step 2.* Let $`N_G(𝖴)=\{\begin{pmatrix}a&b\\0&a^{-1}\end{pmatrix}:a^2\inℝ,\ b\inℂ\}`$ be the normaliser of 𝖴 and $`S=\{g\in N_G(𝖴):𝖸g=𝖸\}`$, a closed group containing 𝖴. If g ∈ N<sub>G</sub>(𝖴) and 𝖸g∩𝖸 ≠ ∅, then g ∈ S, since 𝖸g is also a minimal closed
𝖴-invariant set.

*Step 3: S∩𝖠𝖵 contains a one-parameter group.* It is a closed subgroup of the Lie group 𝖠𝖵, so it is enough to find elements ≠ e of it that converge to e.
(i) Suppose g<sub>n</sub> ∈ N<sub>G</sub>(𝖴) for infinitely many n. Then g<sub>n</sub> ∈ S, $`g_n=\begin{pmatrix}a_n&b_n\\0&a_n^{-1}\end{pmatrix}`$ with a<sub>n</sub> > 0, a<sub>n</sub> → 1, and g<sub>n</sub> 𝗎<sub>t</sub> with $`t=-\mathrm{Re}\,b_n/a_n`$ is an element of S∩𝖠𝖵, tends to e, and is not e because g<sub>n</sub> ∉ 𝖴.
(ii) Otherwise we may assume $`g_n=\begin{pmatrix}\alpha_n&\beta_n\\\gamma_n&\delta_n\end{pmatrix}\notin N_G(𝖴)`$ for all n. For real t, s
```math
𝗎_{-t}g_n𝗎_s=\begin{pmatrix}\alpha_n-t\gamma_n&\beta_n-t\delta_n+s(\alpha_n-t\gamma_n)\\ \gamma_n&\delta_n+s\gamma_n\end{pmatrix}.
```
When $`|t\gamma_n|\le\frac14`$ choose $`s=s_n(t)=-\mathrm{Re}\frac{\beta_n-t\delta_n}{\alpha_n-t\gamma_n}`$; the upper right entry becomes $`i(\alpha_n-t\gamma_n)\,\frac{P_n(t)}{|\alpha_n-t\gamma_n|^2}`$ with the real polynomial
```math
P_n(t)=\mathrm{Im}\bigl[(\beta_n-t\delta_n)\overline{(\alpha_n-t\gamma_n)}\bigr]=\mathrm{Im}(\beta_n\bar\alpha_n)-t\,\mathrm{Im}(\beta_n\bar\gamma_n+\delta_n\bar\alpha_n)+t^2\,\mathrm{Im}(\delta_n\bar\gamma_n).
```
The pair $`(t\gamma_n,P_n(t))`$ is not constant in t: otherwise γ<sub>n</sub> = 0, $`\delta_n=\alpha_n^{-1}`$ and $`\mathrm{Im}(\bar\alpha_n/\alpha_n)=0`$, i.e. α<sub>n</sub><sup>2</sup> ∈ ℝ (for n large) and g<sub>n</sub> ∈ N<sub>G</sub>(𝖴). Let T<sub>n</sub> be the largest T such that $`|t\gamma_n|\le\frac14`$ and $`|P_n(t)-P_n(0)|\le\frac14`$ for 0 ≤ t ≤ T.
Then 0 < T<sub>n</sub> < ∞, one of the two inequalities is an equality for t = T<sub>n</sub>, and T<sub>n</sub> → ∞ because all non-constant coefficients tend to 0. Pass to a subsequence such that $`T_n\gamma_n\to\gamma_\infty`$ and $`P_n(T_n\tau)\to P_\infty(\tau)`$ uniformly for τ ∈ [0,1] (polynomials of degree ≤ 2), P<sub>∞</sub>(0) = 0. Since
$`T_n^2|\mathrm{Im}(\delta_n\bar\gamma_n)|`$ is bounded and T<sub>n</sub> → ∞, $`\mathrm{Im}(\bar\gamma_\infty)=\lim T_n\,\mathrm{Im}(\delta_n\bar\gamma_n)=0`$, so γ<sub>∞</sub> is real, |γ<sub>∞</sub>| ≤ ¼, and $`(\gamma_\infty\tau,P_\infty(\tau))`$ is not constant. Hence for t = T<sub>n</sub> τ
```math
𝗎_{-t}g_n𝗎_{s_n(t)}\longrightarrow h(\tau)=\begin{pmatrix}1-\tau\gamma_\infty&\ iP_\infty(\tau)/(1-\tau\gamma_\infty)\\0&(1-\tau\gamma_\infty)^{-1}\end{pmatrix}\in𝖠𝖵
```
(the lower right entry follows from det = 1). Now $`x_n:=x𝗎_t\in𝖸`$ and $`x_n\cdot𝗎_{-t}g_n𝗎_{s_n(t)}=xg_n𝗎_{s_n(t)}\in𝖸`$. For a limit point x<sub>∞</sub> of x<sub>n</sub> we get x<sub>∞</sub> ∈ 𝖸, x<sub>∞</sub> h(τ) ∈ 𝖸, so h(τ) ∈ S by Step 2. The curve h is real-analytic, not constant and
h(0) = e; so h(τ) → e, h(τ) ≠ e as τ ↓ 0.

*Step 4: contradiction.* The one-parameter subgroups of 𝖠𝖵 are 𝖵 and the groups $`𝗏_c𝖠𝗏_{-c}`$, c ∈ ℝ.
If 𝖵 ⊂ S and Γg<sub>1</sub> ∈ 𝖸, then $`\Gamma g_1𝗏_\tau\in𝖸\subset𝒦`$, i.e. $`g_1(\hat{ℝ}+i\tau)\subset\Lambda`$ for all τ ∈ ℝ, so Λ = ℂ̂: impossible.
If $`𝗏_c𝖠𝗏_{-c}\subset S`$, put 𝖸′ = 𝖸𝗏<sub>c</sub>; then 𝖸′𝖠 = 𝖸′, $`𝖸'𝗏_{-c}=𝖸\subset𝒦`$ and $`𝖸'𝗏_{s-c}=𝖸𝗏_s\subset𝒦`$. One of the numbers −c, s−c is not 0; call it c′. For t ∈ ℝ,
$`𝖸'𝗏_{e^tc'}=𝖸'𝖺_t𝗏_{c'}𝖺_{-t}=𝖸'𝗏_{c'}𝖺_{-t}\subset𝒦`$, because 𝖠 ⊂ G<sub>ℝ</sub>. So for Γg<sub>1</sub> ∈ 𝖸′ the set Λ contains $`g_1(\hat{ℝ}+ie^tc')`$ for all t, hence an open disc. This contradicts (F3). □

**Lemma 2.4 (discreteness).** 𝒮 has no accumulation point in ℭ. So 𝒮∩𝒬 is finite for compact 𝒬 ⊂ ℭ, 𝒮 is countable, and Γ\\𝒮 is finite.

*Proof.* Suppose σ<sub>n</sub> ∈ 𝒮, σ<sub>n</sub> → σ ∈ ℭ, σ<sub>n</sub> ≠ σ. Then σ ∈ 𝒮. Write σ = g(ℝ̂). Since $`{𝔰𝔩}_2(ℂ)={𝔰𝔩}_2(ℝ)\oplus i\,{𝔰𝔩}_2(ℝ)`$ and $`{𝔰𝔩}_2(ℝ)`$ is the Lie algebra of the stabiliser of ℝ̂, for large n
$`\sigma_n=g\exp(iZ_n)(\hat{ℝ})`$ with $`0\ne Z_n\in{𝔰𝔩}_2(ℝ)`$, Z<sub>n</sub> → 0. The orbit of Z<sub>n</sub> under Ad(G<sub>ℝ</sub>) is connected and unbounded, so there is h<sub>n</sub> ∈ G<sub>ℝ</sub> with $`\|\mathrm{Ad}(h_n^{-1})Z_n\|=1`$. Pass to a subsequence with $`\mathrm{Ad}(h_n^{-1})Z_n\to Z`$, ‖Z‖ = 1. As
$`\det(\mathrm{Ad}(h_n^{-1})Z_n)=\det Z_n\to0`$, det Z = 0: Z is nilpotent. The points Γgh<sub>n</sub> and $`\Gamma g\exp(iZ_n)h_n=\Gamma gh_n\exp(i\,\mathrm{Ad}(h_n^{-1})Z_n)`$ lie in the compact set 𝒦. In the limit we get Γg′ ∈ 𝒦 and Γg′ exp(iZ) ∈ 𝒦.
Write $`Z=\mathrm{Ad}(h)\begin{pmatrix}0&c\\0&0\end{pmatrix}`$ with h ∈ G<sub>ℝ</sub>, c ≠ 0. Then Γg′h and $`\Gamma g'\exp(iZ)h=\Gamma g'h𝗏_c`$ lie in 𝒦, so Λ contains the tangent circles g′h(ℝ̂), $`g'h(\hat{ℝ}+ic)`$, against Lemma 2.3.
For the last statement: the plane spanned by σ ∈ 𝒮 lies in hull(Λ), so by (F2) a Γ-translate of it meets a fixed compact set, and circles whose planes meet a compact set form a compact subset of ℭ. □

**Lemma 2.5 (uniform finiteness and transversality).** There are n<sub>0</sub> ∈ ℕ and C<sub>0</sub> ≥ 1, depending only on Γ, such that for x ∈ Λ, 0 < r ≤ 1: (i) at most n<sub>0</sub> circles σ ∈ 𝒮 with rad σ ≥ r meet B(x,16r); (ii) if σ ≠ σ′ are two such circles and
0 < ϵ ≤ 1, then $`\{z\in B(x,16r):d(z,\sigma)\le\epsilon r,\ d(z,\sigma')\le\epsilon r\}`$ is contained in the union of two discs of radius C<sub>0</sub>ϵr.

*Proof.* Let 𝒬 ⊂ ℭ be the compact set of circles of radius ≥ 1 that meet B(0,16), and $`k=\gamma g_{x,r}\in𝒵`$. If σ is as in (i), then $`\gamma\sigma=k(g_{x,r}^{-1}\sigma)\inℱ:=𝒮\cap𝒵𝒬`$, a finite set by Lemma 2.4. This gives (i) with $`n_0=\max(1,\#ℱ)`$. Two different circles in ℱ are
disjoint or meet transversally in two points (Lemma 2.3). So there is c<sub>Γ</sub> > 0 with $`d_s(z,\sigma_1)+d_s(z,\sigma_2)\ge c_\Gamma\min(1,d_s(z,\sigma_1\cap\sigma_2))`$ for z ∈ ℂ̂ and all pairs σ<sub>1</sub> ≠ σ<sub>2</sub> in ℱ (with the convention d<sub>s</sub>(z,∅) = 1). The elements of 𝒵<sup>±1</sup> are bi-Lipschitz for d<sub>s</sub> with a uniform constant, and on bounded sets d<sub>s</sub>
is comparable to the Euclidean distance. Applying this with σ<sub>1</sub> = γσ, σ<sub>2</sub> = γσ′ to the point $`\gamma z=kg_{x,r}^{-1}z`$ gives (ii) for ϵ ≤ ϵ<sub>Γ</sub>; for ϵ > ϵ<sub>Γ</sub> (ii) is trivial if $`C_0\ge16/\epsilon_\Gamma`$. □

**Lemma 2.6 (positive length).** If σ ∈ ℭ and σ∩Λ has positive length, then σ ⊂ Λ.

*Proof.* Let E = σ∩Λ and let p ∈ E be a density point of E in σ; let ℓ ∋ 0 be the line parallel to the tangent of σ at p and $`\hat\ell=\ell\cup\{\infty\}\inℭ`$. For 0 < r ≤ 1 let k<sub>r</sub> ∈ 𝒵 be as in Lemma 2.1 for (p,r), so $`g_{p,r}^{-1}𝒮=k_r^{-1}𝒮`$.
*(a) The distance of ℓ̂ from $`g_{p,r}^{-1}𝒮`$ tends to 0 as r → 0.* Otherwise there are r<sub>n</sub> → 0 along which it stays ≥ c > 0, and we may assume $`k_{r_n}\to k`$. As p is a density point, every point of ℓ is a limit of points of $`g_{p,r_n}^{-1}E\subset k_{r_n}^{-1}\Lambda`$. So ℓ̂ ⊂ k<sup>−1</sup>Λ, kℓ̂ ∈ 𝒮, and
$`k_{r_n}^{-1}k\hat\ell\in k_{r_n}^{-1}𝒮=g_{p,r_n}^{-1}𝒮`$ converges to ℓ̂, a contradiction.
*(b)* Let 𝒩 be a compact neighbourhood of ℓ̂ in ℭ. Since 𝒮∩𝒵𝒩 is finite and 𝒵 is compact, two different elements of $`k_r^{-1}𝒮\cap𝒩`$ have distance ≥ δ<sub>1</sub> > 0 with δ<sub>1</sub> independent of r. So for small r there is a unique $`\sigma_r\in g_{p,r}^{-1}𝒮`$ with distance ≤ δ<sub>1</sub>/4 from ℓ̂, and
σ<sub>r</sub> → ℓ̂ as r → 0. For r′ ∈ [r/2,r] the circle $`\frac r{r'}\sigma_r=g_{p,r'}^{-1}g_{p,r}\sigma_r`$ belongs to $`g_{p,r'}^{-1}𝒮`$ and is close to $`\frac r{r'}\hat\ell=\hat\ell`$; so it is σ<sub>r′</sub>. Hence $`\sigma^{(p)}:=g_{p,r}\sigma_r\in𝒮`$ does not depend on r for 0 < r ≤ r<sub>1</sub>(p). From $`g_{p,r}^{-1}\sigma^{(p)}\to\hat\ell`$ we see that σ<sup>(p)</sup> passes through p with the same
tangent as σ.
*(c)* Suppose σ ∉ 𝒮. Then σ<sup>(p)</sup> ≠ σ is tangent to σ at p. A circle different from σ is tangent to σ in at most one point, and 𝒮 is countable; so E has only countably many density points. But almost every point of E is a density point and |E| > 0. □

**Definition 2.7.** Let H ≥ 8, μ, ς ∈ (0,1), Σ ⊂ ℝ<sup>2</sup> closed. A point x is *(H,μ,ς)-good at scale r with respect to Σ* if for every unit vector v and every $`t_0\in[\frac18,H]`$
```math
\bigl|\{t\in[t_0/2,2t_0]:\ d(x+trv,\Sigma)\le\varsigma r\}\bigr|<\mu t_0 .
```
A point x ∈ ℂ is *L-near (a circle) at level j* if there is σ ∈ 𝒮 with rad σ ≥ 2<sup>−j</sup> and $`d(x,\sigma)\le L^{-1}2^{-j}`$.

**Lemma 2.8 (good or near).** For all H ≥ 8, μ ∈ (0,1), L ≥ 1 there is $`\varsigma=\varsigma(\Gamma,H,\mu,L)\in(0,1)`$ such that every x ∈ Λ that is not L-near at level j ≥ 0 is (H,μ,ς)-good at scale 2<sup>−j</sup> with respect to Λ.

*Proof.* Otherwise there are ς<sub>n</sub> → 0, x<sub>n</sub> ∈ Λ, $`r_n=2^{-j_n}`$, unit vectors v<sub>n</sub> → v and $`t_n\in[\frac18,H]`$ such that x<sub>n</sub> is not L-near at level j<sub>n</sub> and $`E_n=\{t\in[t_n/2,2t_n]:d(x_n+tr_nv_n,\Lambda)\le\varsigma_nr_n\}`$ has $`|E_n|\ge\mu t_n\ge\mu/8`$. Let $`k_n=\gamma_ng_{x_n,r_n}\in𝒵`$, k<sub>n</sub> → k. The set $`\limsup E_n\subset[\frac1{16},2H]`$ has measure ≥ μ/8, and for t in it
$`d(tv_n,k_n^{-1}\Lambda)\le\varsigma_n`$ for infinitely many n, so tv ∈ k<sup>−1</sup>Λ. Hence the line ℝv meets k<sup>−1</sup>Λ in positive length, and k(ℝv∪{∞}) ∈ 𝒮 by Lemma 2.6. The circles $`\sigma_n':=k_n^{-1}k(ℝv\cup\{\infty\})\in k_n^{-1}𝒮=g_{x_n,r_n}^{-1}𝒮`$ converge to ℝv∪{∞}. For large n the circle
$`g_{x_n,r_n}\sigma_n'\in𝒮`$ has radius ≥ r<sub>n</sub> and distance ≤ r<sub>n</sub>/L from x<sub>n</sub>: x<sub>n</sub> is L-near at level j<sub>n</sub>, a contradiction. □

Lemmas 2.3, 2.4, 2.6 prove Theorem 3.

## 3. A recursion over blocks of scales

In this section 𝖷 ⊂ D<sub>1</sub>, 𝖸 ⊂ D<sub>2</sub> are arbitrary measurable sets. For j ≥ 0 let 𝒳<sub>j</sub> be the set of u ∈ 𝒟<sub>j</sub> with u∩𝖷 ≠ ∅ and 𝒴<sub>j</sub> the set of w ∈ 𝒟<sub>j</sub> with w∩𝖸 ≠ ∅.

A *block* is an interval [a,b] with integers $`k_0\le a<b\le N-k_0`$; its *length* is m = b−a. A *multiplier* on it is a function $`𝗆:𝒳_b\times𝒴_{N-a}\to[-1,1]`$. For u ∈ 𝒳<sub>a</sub>, w′ ∈ 𝒴<sub>N−b</sub> let
```math
M_{u,w'}[𝗆]=\bigl(𝗆(u',w)\,e^{i2^N\varphi(c_{u'},c_w)}\bigr)_{u'\in𝒳_b,u'\subset u;\ w\in𝒴_{N-a},w\subset w'},\qquad \|𝗆\|_{[a,b]}:=2^{-m}\max_{u,w'}\|M_{u,w'}[𝗆]\|_{\ell^2\to\ell^2}.
```

**Lemma 3.1.** Let (M<sub>αβ</sub>) be a finite matrix, q<sup>0</sup> ∈ ℂ<sup>2</sup>, ϵ > 0, q<sub>β</sub> ∈ ℂ<sup>2</sup> with $`|q_\beta-q^0|_\infty\le\epsilon/2`$, and for each α let Ψ<sub>α</sub> be holomorphic with |Ψ<sub>α</sub>| ≤ B on $`\{|q-q^0|_\infty<\epsilon\}`$. Then $`\|(\Psi_\alpha(q_\beta)M_{\alpha\beta})\|\le4B\|(M_{\alpha\beta})\|`$. The same holds with rows and columns exchanged, and (with 2B) for one complex variable.

*Proof.* By Cauchy's estimates $`\Psi_\alpha(q)=\sum_{\kappa\inℕ^2}b_{\alpha,\kappa}((q-q^0)/\epsilon)^\kappa`$, |b<sub>α,κ</sub>| ≤ B. So the matrix is $`\sum_\kappa\,\mathrm{diag}(b_{\alpha,\kappa})M\,\mathrm{diag}(((q_\beta-q^0)/\epsilon)^\kappa)`$, with norms $`\le B2^{-|\kappa|}\|M\|`$, and $`\sum_\kappa2^{-|\kappa|}=4`$. □

**Proposition 3.2.** There is an absolute constant C<sub>\*</sub> with the following property. Let N > 2k<sub>0</sub>, $`k_0=a_0<a_1<\dots<a_n=N-k_0`$ and let 𝗆<sub>s</sub> be a multiplier on $`[a_{s-1},a_s]`$. For f ∈ L<sup>2</sup>(𝖸), x ∈ 𝖷 put
```math
T_{𝗆}f(x)=2^N\int_{𝖸}e^{i2^N\varphi(x,y)}\prod_{s=1}^n𝗆_s\bigl(u_{a_s}(x),u_{N-a_{s-1}}(y)\bigr)f(y)\,dy .
```
Then $`\|T_{𝗆}\|_{L^2(𝖸)\to L^2(𝖷)}\le C(k_0)\prod_{s=1}^n\bigl(C_*\|𝗆_s\|_{[a_{s-1},a_s]}\bigr)`$, and the Hilbert-Schmidt norm of T<sub>𝗆</sub> is
$`2^N\bigl(\int_{𝖷\times𝖸}\prod_s𝗆_s^2\,dx\,dy\bigr)^{1/2}`$.

*Proof.* The second statement is clear. For u ∈ 𝒟<sub>a</sub> let $`u^{ℂ}=\{x\inℂ^2:|x-c_u|_\infty<2^{-a}\}`$. If u′ ⊂ u has level b > a, then $`|c_{u'}-c_u|_\infty\le2^{-a-1}-2^{-b-1}`$, so
```math
|x-c_u|_\infty\le\tfrac34\,2^{-a}\quad\text{for }x\in(u')^{ℂ}.\qquad(3.1)
```
For $`u\in𝒳_{a_s}`$, $`w\in𝒴_{N-a_s}`$, x ∈ u<sup>ℂ</sup> define
```math
F_s(u,w;x)=\int_{w\cap𝖸}e^{i2^N[\varphi(x,y)-\varphi(x,c_w)]}\prod_{l\le s}𝗆_l\bigl(u_{a_l}(u),u_{N-a_{l-1}}(y)\bigr)f(y)\,dy,
```
where $`u_{a_l}(u)`$ is the square of level a<sub>l</sub> ≤ a<sub>s</sub> that contains u. It is holomorphic in x. Put $`\|F_s\|^2=\sum_{u,w}\sup_{x\in u^{ℂ}}|F_s(u,w;x)|^2`$.

*Start.* For s = 0: u = D<sub>1</sub>, and by (1.3) $`|e^{i2^N[\varphi(x,y)-\varphi(x,c_w)]}|=|e^{i2^N\Delta(x,c_{D_1};y,c_w)}|\le e^{5}`$. So $`\|F_0\|^2\le e^{10}\sum_w|w|\,\|f\|^2_{L^2(w)}\le C(k_0)2^{-2N}\|f\|^2`$.
*End.* For s = n: w = D<sub>2</sub>, and $`T_{𝗆}f(x)=2^Ne^{i2^N\varphi(x,c_{D_2})}F_n(u,D_2;x)`$ for $`x\in u\in𝒳_{N-k_0}`$. So $`\|T_{𝗆}f\|^2\le2^{2N}2^{-2(N-k_0)}\|F_n\|^2=C(k_0)\|F_n\|^2`$. (The factors 2<sup>−N</sup> of the start and the normalisation 2<sup>−m</sup> in ‖𝗆<sub>s</sub>‖, $`\sum m_s=N-2k_0`$, will cancel; in fact all powers of 2<sup>k<sub>0</sub></sup> cancel as well and C(k<sub>0</sub>) can be taken absolute, but this is not needed.)

*Step from a = a<sub>s−1</sub> to b = a<sub>s</sub>.* Let u′ ∈ 𝒳<sub>b</sub>, u′ ⊂ u ∈ 𝒳<sub>a</sub>, w′ ∈ 𝒴<sub>N−b</sub>, x ∈ (u′)<sup>ℂ</sup>. From the definition
```math
F_s(u',w';x)=\sum_{w\in𝒴_{N-a},\,w\subset w'}𝗆_s(u',w)\,e^{i2^N[\varphi(x,c_w)-\varphi(x,c_{w'})]}F_{s-1}(u,w;x).
```
Expand $`F_{s-1}(u,w;x)=\sum_\kappa A_{w,\kappa}((x-c_u)2^a)^\kappa`$ with $`|A_{w,\kappa}|\le S_w:=\sup_{u^{ℂ}}|F_{s-1}(u,w;\cdot)|`$, and by (3.1) the monomial is $`\le(\frac34)^{|\kappa|}`$. Next
```math
2^N[\varphi(x,c_w)-\varphi(x,c_{w'})]=2^N[\varphi(c_{u'},c_w)-\varphi(c_{u'},c_{w'})]+2^N\Delta(x,c_{u'};c_w,c_{w'}),
```
and $`y\mapsto e^{i2^N\Delta(x,c_{u'};y,c_{w'})}`$ is holomorphic on (w′)<sup>ℂ</sup> and bounded there by $`\exp(2^N\cdot5\cdot2^{-b}2^{-(N-b)})=e^5`$. Expand it in powers of $`(y-c_{w'})2^{N-b}`$; the coefficients are ≤ e<sup>5</sup> and at y = c<sub>w</sub> the monomials are ≤ 2<sup>−|κ′|</sup>. Hence
```math
\sup_{x\in(u')^{ℂ}}|F_s(u',w';x)|\le e^5\sum_{\kappa,\kappa'}(\tfrac34)^{|\kappa|}\Bigl|\sum_wM_{u,w'}[𝗆_s]_{u'w}\,((c_w-c_{w'})2^{N-b})^{\kappa'}A_{w,\kappa}\Bigr|.
```
Taking ℓ<sup>2</sup> norms over u′ ⊂ u and using Minkowski's inequality, $`\bigl(\sum_{u'\subset u}\sup|F_s(u',w';\cdot)|^2\bigr)^{1/2}\le64e^5\,\|M_{u,w'}[𝗆_s]\|\bigl(\sum_{w\subset w'}S_w^2\bigr)^{1/2}`$. Square and sum over (u,w′): $`\|F_s\|\le64e^5\,2^{m_s}\|𝗆_s\|\,\|F_{s-1}\|`$. □

**Lemma 3.3 (trivial bounds).** Let 𝗆 be a multiplier on a block of length m. (i) If $`𝗆(u',w)=𝗆_1(u')𝗆_2(w)`$ with $`|𝗆_1|,|𝗆_2|\le1`$, then ‖𝗆‖ ≤ C<sub>\*</sub>. (ii) If for all u ∈ 𝒳<sub>a</sub>, w′ ∈ 𝒴<sub>N−b</sub> there are at most B2<sup>m</sup> squares u′ ∈ 𝒳<sub>b</sub>, u′ ⊂ u, and at most B2<sup>m</sup> squares w ∈ 𝒴<sub>N−a</sub>, w ⊂ w′, then ‖𝗆‖ ≤ B.

*Proof.* (ii) The Hilbert-Schmidt norm of M<sub>u,w′</sub>[𝗆] is ≤ B2<sup>m</sup>. (i) We may assume 𝗆 ≡ 1 and that all u′ ⊂ u, w ⊂ w′ occur. For x ∈ u′ (real)
```math
2^N\varphi(c_{u'},c_w)=2^N\varphi(x,c_w)+2^N[\varphi(c_{u'},c_{w'})-\varphi(x,c_{w'})]+2^N\Delta(c_{u'},x;c_w,c_{w'}).
```
Expanding the exponential of the last term as in the last proof, we get for z = (z<sub>w</sub>) and every x ∈ u′
```math
\bigl|(Mz)_{u'}\bigr|\le e^5\sum_\kappa2^{-|\kappa|}\Bigl|\sum_we^{i2^N\varphi(x,c_w)}z^{(\kappa)}_w\Bigr|,\qquad|z_w^{(\kappa)}|\le|z_w|.
```
Square, use Cauchy-Schwarz in κ, average over x ∈ u′ and sum over u′: $`\|Mz\|^2\le C\sup_\kappa2^{2b}\int_u|\sum_we^{i2^N\varphi(x,c_w)}z_w^{(\kappa)}|^2dx`$. Insert a cut-off $`\chi((x-c_u)2^a)\ge𝟏_u`$, $`\chi\in C_c^\infty((-1,1)^2)`$, and expand the square. By (1.4) the phase
$`t\mapsto2^N[\varphi(c_u+2^{-a}t,c_w)-\varphi(c_u+2^{-a}t,c_{\tilde w})]`$ has gradient of size comparable to $`\Omega=2^{N-a}|c_w-c_{\tilde w}|`$ and higher derivatives ≤ CΩ. So
$`\int\chi e^{i\dots}dx\le C2^{-2a}(1+\Omega)^{-3}`$. The points 2<sup>N−a</sup> c<sub>w</sub> are points of a unit lattice (shifted); Schur's test gives $`\int\le C2^{-2a}\|z\|^2`$. Altogether $`\|M\|^2\le C2^{2(b-a)}`$. □

In particular $`\|𝟏_{𝖷}T𝟏_{𝖸}\|\le C(k_0)`$ for all N; so in Proposition 1.1 we may always assume that N is large, depending on Γ and the position data. We enlarge C<sub>\*</sub> so that it serves in 3.2 and 3.3.

## 4. Points that are far from circles at a positive proportion of scales

Let $`N_\rho:=\lfloor\rho N\rfloor-\lceil\log_2C_1\rceil-3`$. Then $`C_12^{-\rho N}\le2^{-j-3}`$ for j ≤ N<sub>ρ</sub>, so
```math
\text{every point of }X\cup Y\text{ has distance}\le2^{-j-3}\text{ from }\Lambda,\qquad0\le j\le N_\rho.\qquad(4.1)
```
For L ≥ 1, α ∈ (0,1) let $`Y^{\rm far}=Y^{\rm far}(\alpha,L)`$ be the set of y ∈ Y that fail to be L-near (Definition 2.7) at at least αN levels j ∈ [0,N<sub>ρ</sub>], and define X<sup>far</sup> ⊂ X in the same way.

**Proposition 4.1.** For α ∈ (0,1), L ≥ 1 there is $`\beta_1=\beta_1(\Gamma,\alpha,L)>0`$ such that for $`1-\frac\alpha{32}\le\rho<1`$
```math
\|𝟏_XT𝟏_{Y^{\rm far}}\|+\|𝟏_{X^{\rm far}}T𝟏_Y\|\le C(\mathrm{pos},\alpha,L,\rho)\,2^{-\beta_1N}.
```

The transpose of T is an operator of the same form with D<sub>1</sub>, D<sub>2</sub> exchanged. So it suffices to treat the first norm.

*Order of the constants in this section.* r = ν/8 and α<sub>1</sub> = α/4, α′ = α<sub>1</sub>/32 are given by Γ and α; the constants C<sub>1</sub>(r) of (4.5), C<sub>6</sub>(r) of Lemma 4.6 and C<sub>7</sub>(r) of Section 4.6 depend on r only; then come $`D_0,A_0,\epsilon_0`$ (Lemma 4.6), then μ and H = μ<sup>−1</sup> (Lemma 4.3); only now L enters, through ς (Lemma 2.8); then J, K (Lemma 4.3), R<sub>\*</sub> (Lemma 4.6), $`n',R^*,c_1,\beta_2`$ (Section 4.6), and at the end the block length m and β<sub>1</sub> (Section 4.2).
None of them depends on N, ϑ or the position data. The letter σ in Section 4 is a real parameter, not a circle.

### 4.1 A statement for the Fourier transform

$`\hat f(\xi)=\int f(x)e^{-ix\cdot\xi}dx`$ on ℝ<sup>2</sup>; for a bounded function q, q(D)f is defined by $`\widehat{q(D)f}=q\hat f`$. Let $`Q_k=k+[-\frac12,\frac12)^2`$, k ∈ ℤ<sup>2</sup>.

**Proposition 4.2.** Let $`r\in(0,\frac1{16}]`$ and α<sub>1</sub> ∈ (0,1). There are H ≥ 8 and μ ∈ (0,⅛], depending only on (r,α<sub>1</sub>), such that for every ς ∈ (0,1) there is $`\beta_2=\beta_2(r,\alpha_1,\varsigma)>0`$ with the following property.
Let m ≥ 1, 0 ≤ m<sub>1</sub> ≤ m be integers, $`s_1\in[\frac14,4]`$, F ⊂ ℝ<sup>2</sup> closed and not empty, Σ ⊂ ℝ<sup>2</sup> closed, 𝒲 ⊂ Σ finite. Assume

* (H1) for 0 ≤ i ≤ m−m<sub>1</sub> and k ∈ ℤ<sup>2</sup> the square 2<sup>−i</sup> Q<sub>k</sub> contains a disc of radius 2r2<sup>−i</sup> disjoint from F;
* (H2) for every η ∈ 𝒲 there are at least α<sub>1</sub>m integers j ∈ [0,m] such that η is (H,μ,ς)-good at scale s<sub>1</sub> 2<sup>j</sup> with respect to Σ.

Then $`\|𝟏_Ff\|\le C(r,\alpha_1,\varsigma,m_1)2^{-\beta_2m}\|f\|`$ for all f ∈ L<sup>2</sup>(ℝ<sup>2</sup>) with $`\mathrm{supp}\,\hat f\subset\bigcup_{\eta\in𝒲}B(\eta,2)`$.

If all η are good at all scales, this is essentially Cohen's theorem in dimension 2; the point is that nothing is assumed at the other scales, and that the set of good scales may depend on η.

### 4.2 Proposition 4.2 implies Proposition 4.1

Put r = ν/8 (ν from Lemma 2.2), α<sub>1</sub> = α/4, take H, μ from Proposition 4.2, $`\varsigma=\varsigma(\Gamma,H,\mu,2L)`$ from Lemma 2.8, and $`\beta_2=\beta_2(r,\alpha_1,\varsigma)`$. Let m be a large integer, to be chosen depending on Γ, α, L. We apply Section 3 with 𝖷 = X, 𝖸 = Y.
Divide $`[k_0,N-k_0]`$ into blocks of length m and one last block of length ≤ m. A block [a,b] with b = a+m is *usable* if
```math
a\ge k_0+m,\quad N-b\ge k_0+m,\quad b\le N_\rho,\quad N-a\le N_\rho .
```
Let [a,b] be usable. By (4.1) we can choose for w ∈ 𝒴<sub>N−a</sub> a point y<sub>w</sub> ∈ Λ with $`d(y_w,w)\le2^{-(N-a)-3}`$. Let 𝗀(w) = 1 if y<sub>w</sub> fails to be 2L-near at at least $`\frac\alpha4m`$ levels $`j\in[N-b,N-a]`$, and 𝗀(w) = 0 otherwise.

**(i) Many good blocks.** *Let m ≥ m(α,L) ≥ 2 and N large. For y ∈ Y<sup>far</sup> there are at least $`\frac{\alpha N}{4m}`$ usable blocks with $`𝗀(u_{N-a}(y))=1`$.* The intervals [N−b,N−a] of the usable blocks cover [0,N<sub>ρ</sub>] up to at most $`(1-\rho)N+C(\mathrm{pos},m)\le\frac{\alpha N}{16}`$ levels. So at least $`\frac{15}{16}\alpha N`$ levels at which
y is not L-near lie in these intervals. If Z is the number of usable blocks whose interval contains at least $`\frac\alpha2m`$ such levels, then $`\frac{15}{16}\alpha N\le Z(m+1)+\frac Nm\frac\alpha2m`$, so $`Z\ge\frac{7\alpha N}{16(m+1)}\ge\frac{\alpha N}{4m}`$. Consider such a block and $`w=u_{N-a}(y)`$. Then $`|y-y_w|\le2\cdot2^{-(N-a)}`$. If $`j\le N-a-\log_2(4L)`$ and y<sub>w</sub>
is 2L-near at level j, then y has distance $`\le\frac1{2L}2^{-j}+2\cdot2^{-(N-a)}\le L^{-1}2^{-j}`$ from the same circle and is L-near at level j. So y<sub>w</sub> fails to be 2L-near at at least $`\frac\alpha2m-\log_2(4L)-2\ge\frac\alpha4m`$ levels of [N−b,N−a].

**(ii) Gain in a good block.** *For a usable block $`\|𝗀\|_{[a,b]}\le C(\Gamma,\alpha,L)2^{-\beta_2m}`$ (the constant does not depend on m).* Fix u ∈ 𝒳<sub>a</sub>, w′ ∈ 𝒴<sub>N−b</sub>. Let 𝖡 be the 2×2 matrix with $`\xi\cdot𝖡\zeta=\partial_x\partial_y\varphi(\xi,\zeta)`$ at (c<sub>u</sub>,c<sub>w′</sub>). By (1.5) $`𝖡\zeta=2\vartheta\,\overline{(c_u-c_{w'})^{-2}\zeta}`$: a similarity with ratio
$`s_1=2\vartheta/|c_u-c_{w'}|^2\in[\frac14,\frac{9}{8}]`$ by (1.1). Write $`x=c_u+2^{-a}\tilde x`$ and $`\eta(y)=2^{N-a}𝖡(y-c_{w'})`$. Since the entries of ∂<sub>x</sub> ∂<sub>y</sub> φ have gradient ≤ C/d<sub>0</sub> on 𝔻,
```math
2^N\Delta(x,c_u;y,c_{w'})=\tilde x\cdot\eta(y)+ℛ(x,y),\qquad|ℛ|\le C2^N2^{-a}2^{-(N-b)}\frac{2^{-a}+2^{-(N-b)}}{d_0}\le C
```
for x ∈ u<sup>ℂ</sup>, y ∈ (w′)<sup>ℂ</sup>, because $`2^{-a},2^{-(N-b)}\le2^{-k_0-m}\le d_02^{-m}`$. The other three terms in Δ depend on x alone, on y alone, or are constant. By Lemma 3.1 (applied to $`\Psi_{u'}(y)=e^{iℛ(c_{u'},y)}`$) $`\|M_{u,w'}[𝗀]\|\le C\|M'\|`$, $`M'=(𝗀(w)e^{i\tilde x_{u'}\cdot\eta_w})_{u',w}`$ with
$`\tilde x_{u'}=2^a(c_{u'}-c_u)\in\overline{Q_0}`$, η<sub>w</sub> = η(c<sub>w</sub>), $`|\eta_w|_\infty\le2^m`$. Let $`\tilde u'=2^a(u'-c_u)`$, a square of side 2<sup>−m</sup>. For x̃ ∈ ũ′ we expand the exponential in $`e^{i\tilde x_{u'}\cdot\eta_w}=e^{i\tilde x\cdot\eta_w}e^{i(\tilde x_{u'}-\tilde x)\cdot\eta_w}`$ in powers of 2<sup>−m</sup> η<sub>w</sub>; $`\eta\mapsto e^{i(\tilde x_{u'}-\tilde x)\cdot\eta}`$ is bounded by C on
$`|\eta|_\infty<2\cdot2^m`$. As in the proof of Lemma 3.3 this gives for z = (z<sub>w</sub>), supported where 𝗀(w) = 1,
```math
\|M'z\|^2\le C2^{2m}\sup_{|z'_w|\le|z_w|}\int_{X^*}\Bigl|\sum_wz'_we^{i\tilde x\cdot\eta_w}\Bigr|^2d\tilde x,\qquad X^*=\bigcup_{u'}\tilde u'\subset\overline{Q_0}.
```
Take ϕ ∈ 𝒮(ℝ<sup>2</sup>) with $`\mathrm{supp}\,\hat\phi\subset B(0,1)`$, |ϕ| ≥ 1 on $`\overline{Q_0}`$, and $`f=\phi\sum_wz_w'e^{i\tilde x\cdot\eta_w}`$. Then $`\mathrm{supp}\,\hat f\subset\bigcup_{𝗀(w)=1}B(\eta_w,1)`$, and $`\|f\|^2\le C\|z\|^2`$ because the points η<sub>w</sub> are ¼-separated. So
```math
2^{-m}\|M_{u,w'}[𝗀]\|\le C\sup_f\|𝟏_{X^*}f\|/\|f\|.
```
We check the hypotheses of Proposition 4.2 for $`F=\overline{X^*}`$, Σ = η(Λ), $`𝒲=\{\eta(y_w):w\subset w',𝗀(w)=1\}`$. We have $`|\eta_w-\eta(y_w)|\le\frac98(\frac1{\sqrt2}+\frac18)\le1`$, so $`\mathrm{supp}\,\hat f\subset\bigcup_{𝒲}B(\eta,2)`$.
(H1): F lies in the 2·2<sup>−m</sup>-neighbourhood of 2<sup>a</sup>(Λ−c<sub>u</sub>), by (4.1) and b ≤ N<sub>ρ</sub>. A square of side 2<sup>−i</sup> contains a disc of radius $`\frac12\nu2^{-i}`$ disjoint from 2<sup>a</sup>(Λ−c<sub>u</sub>) (Lemma 2.2), hence a disc of radius $`\frac12\nu2^{-i}-2\cdot2^{-m}\ge\frac14\nu2^{-i}=2r2^{-i}`$ disjoint from F, if i ≤ m−m<sub>1</sub> with $`m_1=\lceil\log_2(8/\nu)\rceil`$.
(H2): if y<sub>w</sub> is not 2L-near at level $`j\in[N-b,N-a]`$, then by Lemma 2.8 it is (H,μ,ς)-good at scale 2<sup>−j</sup> with respect to Λ; the similarity η(·) has ratio s<sub>1</sub> 2<sup>N−a</sup>, so η(y<sub>w</sub>) is good at scale $`s_12^{N-a-j}`$ with respect to Σ, and $`N-a-j\in[0,m]`$. So (H2) holds with α<sub>1</sub> = α/4. Proposition 4.2 gives (ii).

**(iii) Conclusion.** For a set 𝔊 of usable blocks let 𝗆<sub>𝔊</sub> be the family of multipliers 𝗀 on the blocks of 𝔊, 1−𝗀 on the other usable blocks and 1 on the remaining blocks. By (i), $`𝟏_XT𝟏_{Y^{\rm far}}=\sum_{𝔊}T_{𝗆_{𝔊}}𝟏_{Y^{\rm far}}`$, the sum over the sets with
$`\#𝔊\ge\frac{\alpha N}{4m}`$. By Proposition 3.2, Lemma 3.3(i) and (ii) above
```math
\|𝟏_XT𝟏_{Y^{\rm far}}\|\le C(k_0)\,2^{N/m}\,C(\Gamma,\alpha,L)^{N/m+2}\;2^{-\beta_2m\cdot\frac{\alpha N}{4m}} .
```
Fix m = m(Γ,α,L) so large that the product is $`\le C2^{-\beta_2\alpha N/8}`$. This proves Proposition 4.1 with $`\beta_1=\beta_2\alpha/8`$.

### 4.3 Damping functions

**Lemma 4.3.** For $`r\in(0,\frac1{16}]`$ and D<sub>0</sub> ≥ 1 there are μ ∈ (0,⅛], H = μ<sup>−1</sup>, r<sub>∘</sub> ∈ (0,1) and C<sub>r</sub> (r<sub>∘</sub> and C<sub>r</sub> depend only on r) such that for every ς ∈ (0,1) there are J ∈ ℕ and K ∈ (0,r] with $`JK\ge32(D_0+1)`$ and the following property. Let Σ′ ⊂ ℝ<sup>2</sup> be closed, let $`4\le R_1<\dots<R_J`$, $`R_{s+1}\ge4HR_s`$, and assume that
0 is (H,μ,ς/2)-good at the scales R<sub>1</sub>, …, R<sub>J</sub> with respect to Σ′. Then there is a continuous function ψ on ℝ<sup>2</sup> with $`\mathrm{supp}\,\psi\subset B(0,r/2)`$ and

* (a) $`|\hat\psi(\xi)|\le C_r(1+|\xi|)^{-4}`$ for all ξ, and $`|\hat\psi(\xi)|\ge\frac14`$ for |ξ| ≤ r<sub>∘</sub>;
* (b) $`|\hat\psi(\xi)|\le C_re^{-KR_s}(1+|\xi|)^{-4}`$ whenever 1 ≤ s ≤ J, |ξ| ≥ R<sub>s</sub> and $`d(\xi,\Sigma')\le\frac\varsigma8R_s`$.

*Proof.* Put σ = r/(8π) and, with c<sub>2</sub> from (Co), $`\mu=\min\bigl(\frac18,\frac{c_2\sigma}{320(D_0+1)}\bigr)`$, H = 1/μ. Let
```math
U_s=\{|\xi|\ge R_s,\ d(\xi,\Sigma')\le\tfrac\varsigma8R_s\}\cup\{|\xi|\ge HR_s\},\qquad\omega=-\sum_{s=1}^JR_s\Phi_s,
```
where 0 ≤ Φ<sub>s</sub> ≤ 1 is smooth, Φ<sub>s</sub> = 1 on U<sub>s</sub>, $`\mathrm{supp}\,\Phi_s\subset U_s(\frac\varsigma8R_s)`$ and $`|D^a\Phi_s|\le C(\varsigma R_s)^{-a}`$ for a ≤ 3 (mollify an indicator function). So
```math
\Phi_s(\xi)\ne0\ \Longrightarrow\ |\xi|\ge\tfrac12R_s\ \text{ and }\ \bigl(d(\xi,\Sigma')\le\tfrac\varsigma4R_s\ \text{ or }\ |\xi|\ge\tfrac12HR_s\bigr).\qquad(4.2)
```
*Regularity.* On supp Φ<sub>s</sub> we have $`|\xi|\ge(1-\frac\varsigma8)R_s\ge3.5`$, so ω = 0 for |ξ| ≤ 2. $`|\omega(\xi)|\le\sum_{R_s\le2|\xi|}R_s\le4|\xi|`$. For 1 ≤ a ≤ 3, $`D^a\Phi_s(\xi)\ne0`$ only if $`\frac12R_s\le|\xi|\le HR_s`$; since $`R_{s+1}\ge4HR_s`$ this happens for at most one s, and then $`|D^a\omega(\xi)|\le CR_s(\varsigma R_s)^{-a}\le C\varsigma^{-3}(|\xi|/H)^{1-a}\le C\varsigma^{-3}H^2\langle\xi\rangle^{1-a}`$.
So the regularity condition of (Co) holds with $`C_{\rm reg}=C\varsigma^{-3}H^2\ge1`$.
*Growth.* Let |ξ| = τ, v = ξ/τ. If $`\int_{1/2}^2\Phi_s(t\xi)dt\neq0`$, then τ ≥ R<sub>s</sub>/4. If $`R_s/4\le\tau\le HR_s/4`$, put $`t_0=\tau/R_s\in[\frac14,\frac H4]`$; by (4.2) and goodness
```math
\int_{1/2}^2\Phi_s(t\xi)dt=\frac1{t_0}\int_{t_0/2}^{2t_0}\Phi_s(t'R_sv)\,dt'\le\frac1{t_0}\bigl|\{t'\in[\tfrac{t_0}2,2t_0]:d(t'R_sv,\Sigma')\le\tfrac\varsigma2R_s\}\bigr|<\mu .
```
If τ > HR<sub>s</sub>/4 the integral is ≤ 3/2. Hence
```math
\int_0^\infty\frac{G^*(\tau)}{1+\tau^2}d\tau\le\sum_{s=1}^JR_s\Bigl(\mu\int_{R_s/4}^\infty\frac{d\tau}{\tau^2}+\frac32\int_{HR_s/4}^\infty\frac{d\tau}{\tau^2}\Bigr)=J\Bigl(4\mu+\frac6H\Bigr)=10J\mu.
```
Choose $`J=\lceil C_{\rm reg}/(10\mu)\rceil`$. Then $`\max(C_{\rm reg},10J\mu)=10J\mu`$; put $`K=c_2\sigma/(10J\mu)`$. We have $`K\le c_2\sigma/C_{\rm reg}\le r`$ and $`JK=c_2\sigma/(10\mu)\ge32(D_0+1)`$. (Co) gives Θ with |Θ| ≥ ½ on B(0,c<sub>2</sub>σ), $`|\Theta|\le C_re^{K\omega}`$, so |Θ| ≤ C<sub>r</sub> everywhere and $`|\Theta|\le C_re^{-KR_s}`$ on U<sub>s</sub>, and the
inverse Fourier transform $`(2\pi)^{-2}\int\Theta(\xi)e^{ix\cdot\xi}d\xi`$ is supported in $`|x|\le2\pi\sigma=r/4`$. Let $`\psi_0\in C_c^\infty(B(0,r/4))`$ be a fixed function with ∫ψ<sub>0</sub> = 1 and define ψ by $`\hat\psi=\Theta\hat\psi_0`$. Then $`\mathrm{supp}\,\psi\subset B(0,r/2)`$, and (a), (b) hold with r<sub>∘</sub> ≤ c<sub>2</sub>σ so small that $`|\hat\psi_0|\ge\frac12`$ on B(0,r<sub>∘</sub>). □

It is essential that H, μ depend only on (r,D<sub>0</sub>), not on ς.

**Lemma 4.4 (propagation of smallness).** Let $`r,D_0,\varsigma,J,K`$ be as in Lemma 4.3 and ϵ<sub>0</sub> ∈ (0,1). There is $`R_*^0=R_*^0(r,K,\epsilon_0)`$ such that the following holds if, in Lemma 4.3, also R<sub>1</sub> ≥ R<sub>\*</sub><sup>0</sup>. Let G ∈ L<sup>2</sup>(ℝ<sup>2</sup>) with Ĝ compactly supported in $`\{\xi:d(\xi,\Sigma')\le\frac\varsigma8R_1\}`$, g = G\*ψ and $`\Xi=\int(1+|\xi|)^{-4}|\hat G(\xi)|d\xi`$. Then
$`\sup_{ℝ^2}|g|\le C_r\Xi`$, and for every x<sub>0</sub> ∈ ℝ<sup>2</sup>
```math
\sup_{B(x_0,D_0)}|g|\le C_re^{KR_J}\sup_{B(x_0,r/2)}|g|+\epsilon_0\Xi .\qquad(4.3)
```

*Proof.* $`\hat g=\hat\psi\hat G`$, so $`\int|\hat g|\le C_r\Xi`$ and by (b) $`\int_{|\xi|\ge R_s}|\hat g|\le C_re^{-KR_s}\Xi`$ for 1 ≤ s ≤ J. We may assume Ξ = 1. If $`\sup_{B(x_0,r/2)}|g|\ge e^{-KR_J}`$, (4.3) is clear. Assume the opposite. Put $`b_s=\frac r2+(J-s)\frac K{32}`$ for 0 ≤ s ≤ J; b<sub>0</sub> ≥ D<sub>0</sub>. We show by descending induction for s = J, …, 1:
```math
\sup_{B(x_0,b_{s-1})}|g|\le C_r'e^{-KR_s/2}.\qquad(4.4)
```
First, $`\sup_{B(x_0,b_s)}|g|\le e^{-KR_s}`$: for s = J this is our assumption, and for s < J it follows from (4.4) for s+1, since $`R_{s+1}\ge4R_s`$ and $`C_r'\le e^{KR_1}`$ if R<sub>\*</sub><sup>0</sup> is large. Let v be a unit vector and
```math
g_s(z)=(2\pi)^{-2}\int_{|\xi|< R_s}\hat g(\xi)e^{i(x_0+zv)\cdot\xi}d\xi\quad(z\inℂ),
```
an entire function with $`|g_s(z)|\le C_re^{R_s|\mathrm{Im}\,z|}`$ and $`|g_s(t)-g(x_0+tv)|\le C_re^{-KR_s}`$ for real t. So $`|g_s(t)|\le2C_re^{-KR_s}`$ for |t| ≤ b<sub>s</sub>, and $`|g_s|\le C_re^{KR_s}`$ for |Im z| ≤ K. Consider the disc $`\{|z-b_s|<K\}`$ and its slit $`(b_s-K,b_s]\subset[-b_s,b_s]`$ (K ≤ r ≤ 2b<sub>s</sub>). The function
```math
𝔥(z)=\tfrac4\pi\,\mathrm{Re}\arctan\sqrt{(z-b_s)/K}
```
is harmonic in the slit disc, has boundary values 0 on the slit and 1 on the circle: with $`\zeta=\sqrt{(z-b_s)/K}`$ in the half disc $`\{|\zeta|<1,\mathrm{Re}\,\zeta>0\}`$, Re arctan(iy) = 0 for |y| < 1 and $`\mathrm{Re}\arctan e^{i\theta}=\frac\pi4`$ for |θ| < π/2. As log|g<sub>s</sub>| is subharmonic and bounded above, the maximum principle gives (the boundary point where the slit meets the circle does not matter, since the functions are bounded above) for $`0\le\delta\le\frac K{32}`$
```math
\log|g_s(b_s+\delta)|\le\log(2C_r)-KR_s+2KR_s\,𝔥(b_s+\delta),\qquad𝔥(b_s+\delta)\le\tfrac4\pi\sqrt{\tfrac1{32}}<\tfrac14 .
```
So $`|g_s(t)|\le2C_re^{-KR_s/2}`$ and $`|g(x_0+tv)|\le3C_re^{-KR_s/2}`$ for $`0\le t\le b_{s-1}`$. This is (4.4) with C<sub>r</sub>′ = 3C<sub>r</sub>. For s = 1 we get $`\sup_{B(x_0,D_0)}|g|\le C_r'e^{-KR_1/2}\le\epsilon_0`$ if R<sub>\*</sub><sup>0</sup> is large. □

### 4.4 Commutators and weights

Let $`\varpi\in C_c^\infty((-1,1)^2)`$, ϖ ≥ 0, ϖ<sub>j</sub> = ϖ(·−j), $`\sum_{j\inℤ^2}\varpi_j=1`$. For a ∈ C<sup>∞</sup>(ℝ<sup>2</sup>) put $`|a|_j=\max_{|\kappa|\le6}\sup_{|x-j|\le8}|\partial^\kappa a(x)|`$.

**Lemma 4.5.** Let A ≥ 1, $`p\in C_c^\infty(ℝ^2)`$, $`|\partial^\kappa p|\le C_\kappa A^{-|\kappa|}`$ for all κ. For a ∈ C<sup>∞</sup>(ℝ<sup>2</sup>) and j, l ∈ ℤ<sup>2</sup>
```math
\|\varpi_j[a,p(D)]\varpi_l\|_{L^2\to L^2}\le C\,A^{-1}(1+|j-l|)^{-20}(|a|_j+|a|_l),
```
where C depends only on the constants C<sub>κ</sub>, not on the size of supp p.

(The convolution kernel of p(D) need not have a bounded L<sup>1</sup> norm, because supp p may be large and irregular. So the proof has to use L<sup>2</sup> bounds.)

*Proof.* For a bounded function q with compact support let $`k_q(z)=(2\pi)^{-2}\int q(\xi)e^{iz\cdot\xi}d\xi`$. Let $`b\in C_c^\infty(ℝ^2\timesℝ^2)`$ be supported in a product of two squares of side 2. Write $`b(x,y)=\iint\hat b(\zeta,\zeta')e^{i(x\cdot\zeta+y\cdot\zeta')}d\zeta d\zeta'`$; then $`\iint|\hat b|\le C\|b\|_{C^5}`$. The operator with kernel
$`b(x,y)k_q(x-y)`$ is $`\iint\hat b(\zeta,\zeta')\,e^{ix\cdot\zeta}q(D)e^{iy\cdot\zeta'}d\zeta d\zeta'`$, so its norm is $`\le C\|q\|_\infty\|b\|_{C^5}`$.
The kernel of $`\varpi_j[a,p(D)]\varpi_l`$ is $`\varpi_j(x)(a(x)-a(y))\varpi_l(y)k_p(x-y)`$. If |j−l| ≥ 4, then $`|x-y|\ge\frac14|j-l|`$ on its support; since $`|z|^{20}k_p(z)=k_q(z)`$ with q = (−Δ)<sup>10</sup>p, we can take $`b=\varpi_j(x)(a(x)-a(y))\varpi_l(y)|x-y|^{-20}`$, $`\|b\|_{C^5}\le C|j-l|^{-20}(|a|_j+|a|_l)`$, $`\|q\|_\infty\le CA^{-20}`$.
If |j−l| < 4, write $`a(x)-a(y)=\sum_{\iota=1,2}(x-y)_\iota a_\iota(x,y)`$, $`a_\iota(x,y)=\int_0^1(\partial_\iota a)(y+t(x-y))dt`$. As $`z_\iota k_p(z)=k_q(z)`$ with q = i∂<sub>ι</sub> p, $`\|q\|_\infty\le CA^{-1}`$, and $`b=\varpi_j(x)a_\iota(x,y)\varpi_l(y)`$ has $`\|b\|_{C^5}\le C|a|_j`$, the claim follows. □

Let $`r\in(0,\frac1{16}]`$ be fixed. A positive smooth function W on ℝ<sup>2</sup> is called *admissible* if
```math
|\partial^\kappa(W^{1/2})|\le C_1(r)\,W^{1/2}\ (|\kappa|\le6),\qquad W(x)\le C_1(r)(1+|x-y|)W(y),\qquad(4.5)
```
where C<sub>1</sub>(r) is the constant that comes out in (4.12) below; it depends only on r and on a bump function 𝗁 that is fixed once and for all. If W is admissible and p is as in Lemma 4.5, then
```math
\|[W^{1/2},p(D)]f\|\le C(r)A^{-1}\|W^{1/2}f\| .\qquad(4.6)
```
Indeed let 𝗐 = W<sup>1/2</sup>, $`Q_l^*=l+[-1,1]^2`$. Then $`|𝗐|_j\le C(r)𝗐(j)`$, $`𝗐(j)\le C(r)(1+|j-l|)𝗐(l)`$, and, as $`f=\sum_l\varpi_lf`$ and $`\|g\|^2\le C\sum_j\|\varpi_jg\|^2`$,
```math
\|[𝗐,p(D)]f\|^2\le C\sum_j\Bigl(\sum_l\|\varpi_j[𝗐,p(D)]\varpi_l\|\,\|f\|_{L^2(Q_l^*)}\Bigr)^2\le\frac{C(r)}{A^2}\sum_j\Bigl(\sum_l(1+|j-l|)^{-19}𝗐(l)\|f\|_{L^2(Q_l^*)}\Bigr)^2\le\frac{C(r)}{A^2}\|𝗐f\|^2 .
```

### 4.5 One step

**Lemma 4.6.** Let $`r\in(0,\frac1{16}]`$, α′ ∈ (0,1). There are D<sub>0</sub> ≥ 2 and A<sub>0</sub> ≥ 2 depending only on (r,α′), where A<sub>0</sub> may be replaced by any larger number depending only on (r,α′), such that with H, μ from Lemma 4.3 for (r,D<sub>0</sub>) the following holds. For ς ∈ (0,1) let J, K be as in Lemma 4.3. There is $`R_*=R_*(r,\alpha',\varsigma)`$, and for every R<sup>\*</sup> ≥ R<sub>\*</sub> there is
$`c_1=c_1(r,\alpha',\varsigma,R^*)\in(0,\frac14]`$ with the following property. Let W be admissible; let x<sub>k</sub> ∈ ℝ<sup>2</sup> with $`B(x_k,2r)\subset Q_k`$ (k ∈ ℤ<sup>2</sup>) and $`𝒰=\bigcup_kB(x_k,r)`$;
let Σ be closed, ℰ ⊂ ℝ<sup>2</sup> a finite set such that for every η′ ∈ ℰ there are scales $`R_*\le R_1<\dots<R_J\le R^*`$, $`R_{s+1}\ge4HR_s`$, at which η′ is (H,μ,ς)-good with respect to Σ; let p ∈ C<sup>∞</sup>(ℝ<sup>2</sup>), 0 ≤ p ≤ 1, $`\mathrm{supp}\,p\subsetℰ(2A_0)`$,
$`|\partial^\kappa p|\le C_\kappa A_0^{-|\kappa|}`$ (with fixed absolute constants C<sub>κ</sub>). Then for every f ∈ L<sup>2</sup>(ℝ<sup>2</sup>) with supp f̂ compact and contained in Σ(2)
```math
\frac12\int_{𝒰}W|f|^2\ \ge\ c_1\Bigl(\int W|p(D)f|^2-\alpha'\int W|f|^2\Bigr).\qquad(4.7)
```

*Proof.* Constants C(r) depend on r only. Let $`w_k=\sup_{Q_k}W`$. Fix ϕ ∈ 𝒮(ℝ<sup>2</sup>) with $`\mathrm{supp}\,\hat\phi\subset B(0,1)`$ and |ϕ| ≥ 1 on Q<sub>0</sub>; ϕ<sub>k</sub> = ϕ(·−k), G<sub>k</sub> = ϕ<sub>k</sub> f; $`\mathrm{supp}\,\hat G_k\subset\Sigma(3)`$. By (4.5) and the decay of ϕ
```math
\sum_kw_k|\phi_k|^2\le C(r)W,\qquad w_k\le C(r)W\ \text{on }Q_k .\qquad(4.8)
```
Write P = p(D).

*(1) Localisation.* $`\int_{Q_k}|Pf|^2\le\int_{Q_k}|\phi_kPf|^2\le2\int_{Q_k}|PG_k|^2+2\|[\phi_k,P]f\|^2`$. By Lemma 4.5 with $`|\phi_k|_j\le C(1+|j-k|)^{-30}`$ and $`1+|l-k|\le(1+|l-j|)(1+|j-k|)`$ we get, as in the proof of (4.6),
```math
\|[\phi_k,P]f\|^2\le\frac C{A_0^2}\sum_j\Bigl(\sum_l(1+|j-l|)^{-10}(1+|l-k|)^{-10}\|f\|_{L^2(Q_l^*)}\Bigr)^2\le\frac C{A_0^2}\sum_l(1+|l-k|)^{-20}\|f\|^2_{L^2(Q_l^*)} .
```
Multiply by w<sub>k</sub> and sum over k, using (4.5):
```math
\int W|Pf|^2\le2\sum_kw_k\int_{Q_k}|PG_k|^2+C(r)A_0^{-2}\int W|f|^2.\qquad(4.9)
```

*(2) Base frequencies.* Let η<sub>l</sub> = r<sub>∘</sub> l, l ∈ ℤ<sup>2</sup>, and $`\chi_l(\xi)=\chi(\xi/r_\circ-l)`$ with $`\chi\in C_c^\infty(B(0,1))`$, $`\sum_l\chi(\cdot-l)=1`$. Let ℒ be the set of l with $`B(\eta_l,r_\circ)\cap\mathrm{supp}\,p\ne\emptyset`$. For l ∈ ℒ there is η′ ∈ ℰ with $`|\eta_l-\eta'|\le3A_0`$. If $`R_*\ge6A_0/\varsigma`$, then 0 is
(H,μ,ς/2)-good with respect to Σ−η<sub>l</sub> at the scales R<sub>1</sub>, …, R<sub>J</sub> of η′. Let ψ<sub>l</sub> be the function of Lemma 4.3 for Σ′ = Σ−η<sub>l</sub>. For fixed k put
```math
g_l=(e^{-i\eta_l\cdot x}G_k)*\psi_l,\qquad\hat g_l(\xi)=\hat\psi_l(\xi)\hat G_k(\xi+\eta_l),\qquad\Xi_l=\int(1+|\xi|)^{-4}|\hat G_k(\xi+\eta_l)|d\xi .
```
If R<sub>\*</sub> ≥ 24/ς, then $`\hat G_k(\cdot+\eta_l)`$ is supported in $`\{d(\xi,\Sigma')\le3\le\frac\varsigma8R_1\}`$ and Lemma 4.4 applies to g<sub>l</sub> (for R<sub>\*</sub> ≥ R<sub>\*</sub><sup>0</sup>). By Cauchy-Schwarz and $`\sum_l(1+|\xi-\eta_l|)^{-4}\le C(r)`$
```math
\sum_l\Xi_l^2\le C(r)\|G_k\|^2.\qquad(4.10)
```
*Locality.* As $`\mathrm{supp}\,\psi_l\subset B(0,r/2)`$, g<sub>l</sub> on B(x<sub>k</sub>,r/2) depends only on $`G_k^\flat=𝟏_{B(x_k,r)}G_k`$; so $`\sup_{B(x_k,r/2)}|g_l|\le C(r)\int(1+|\xi|)^{-4}|\widehat{G_k^\flat}(\xi+\eta_l)|d\xi`$ by (a) of Lemma 4.3, and as in (4.10)
```math
\sum_l\sup_{B(x_k,r/2)}|g_l|^2\le C(r)\int_{B(x_k,r)}|G_k|^2.\qquad(4.11)
```

*(3) Reconstruction.* $`PG_k=\sum_{l\inℒ}u_l`$, $`u_l=P\chi_l(D)G_k=e^{i\eta_l\cdot x}\,q_l(D)g_l`$ with $`q_l(\xi)=p(\xi+\eta_l)\chi(\xi/r_\circ)/\hat\psi_l(\xi)`$. By (a) of Lemma 4.3 and since ψ<sub>l</sub> is bounded by C(r) and supported in the unit disc, q<sub>l</sub> is smooth, supported in B(0,r<sub>∘</sub>), with derivatives bounded by constants C<sub>κ</sub>(r); so its kernel is $`\le C(r)(1+|x|)^{-20}`$ and
$`|q_l(D)g_l|^2(x)\le C(r)\int(1+|x-y|)^{-20}|g_l(y)|^2dy`$. Take ϕ<sup>♭</sup> ∈ 𝒮 with |ϕ<sup>♭</sup>| ≥ 1 on Q<sub>0</sub>, $`\mathrm{supp}\widehat{\phi^\flat}\subset B(0,1)`$; the functions $`\phi^\flat(\cdot-k)u_l`$ have Fourier supports in B(η<sub>l</sub>,2), which overlap at most C(r) times. Hence
```math
\int_{Q_k}|PG_k|^2\le C(r)\sum_{l\inℒ}\int|\phi^\flat(x-k)|^2|q_l(D)g_l|^2dx\le C(r)\sum_{l\inℒ}\int(1+|y-k|)^{-10}|g_l(y)|^2dy
```
```math
\le C(r)\sum_{l\inℒ}\Bigl(\sup_{B(x_k,D_0)}|g_l|^2+D_0^{-1}\Xi_l^2\Bigr)
```
(for $`|y-x_k|\ge D_0\ge2`$ use $`|g_l|\le C(r)\Xi_l`$). With (4.3), R<sub>J</sub> ≤ R<sup>\*</sup>, (4.10), (4.11)
```math
\int_{Q_k}|PG_k|^2\le C(r)e^{2KR^*}\int_{B(x_k,r)}|\phi_kf|^2+C(r)(\epsilon_0^2+D_0^{-1})\int|\phi_kf|^2 .
```

*(4) End.* Multiply by w<sub>k</sub>, sum over k, use (4.8), (4.9): with a constant C<sub>6</sub> = C<sub>6</sub>(r)
```math
\int W|Pf|^2\le C_6e^{2KR^*}\int_{𝒰}W|f|^2+C_6(\epsilon_0^2+D_0^{-1}+A_0^{-2})\int W|f|^2 .
```
C<sub>6</sub> does not depend on $`D_0,A_0,\epsilon_0,\varsigma,J,K`$, because C<sub>r</sub> and r<sub>∘</sub> in Lemma 4.3 depend on r only. Choose $`D_0,A_0,\epsilon_0`$ depending on (r,α′) such that the last factor C<sub>6</sub>(…) is ≤ α′, and $`R_*=\max(R_*^0,6A_0/\varsigma,24/\varsigma)`$. Then (4.7) holds with $`c_1=\min(\frac14,\frac1{2C_6}e^{-2KR^*})`$ (if the bracket in (4.7) is negative there is nothing to prove). □

The important feature of (4.7) is that the error term carries the same small factor c<sub>1</sub> as the gain.

### 4.6 Iteration: proof of Proposition 4.2

Let r, α<sub>1</sub> be given. Put α′ = α<sub>1</sub>/32, take D<sub>0</sub>, A<sub>0</sub> from Lemma 4.6 and H, μ from Lemma 4.3; they depend only on (r,α<sub>1</sub>). We take $`A_0\ge C_7(r)/\alpha'`$, where the constant C<sub>7</sub>(r) is fixed in the proof of (4.14). Let ς be given; we get J, K, R<sub>\*</sub>. Let $`\ell_2=\lceil\log_2(4H)\rceil`$, $`j_*=\lceil\log_2(4R_*)\rceil`$, $`n'=\lceil8J\ell_2/\alpha_1\rceil`$, $`R^*=2^{j_*+n'+2}`$ and c<sub>1</sub> from Lemma 4.6.
Let $`m,m_1,s_1,F,\Sigma,𝒲,f`$ be as in Proposition 4.2.

*Weights.* By (H1) there are for 0 ≤ i ≤ m−m<sub>1</sub> and k ∈ ℤ<sup>2</sup> points x<sub>i,k</sub> with $`B(x_{i,k},2r2^{-i})\subset2^{-i}Q_k`$, $`B(x_{i,k},2r2^{-i})\cap F=\emptyset`$. Let $`𝗁\in C_c^\infty(B(0,2))`$, 0 ≤ 𝗁 ≤ 1, 𝗁 = 1 on B(0,1), and
```math
h_i(x)=\sum_k𝗁\bigl(2^i(x-x_{i,k})/r\bigr),\qquad W_0=1,\quad W_{i+1}=(1-\tfrac12h_i)W_i,\qquad E_i(f)=\int W_i|f|^2 .
```
Then $`0<W_{i+1}\le W_i\le1`$, W<sub>i</sub> = 1 on F, and **$`W_i(2^{-i}\,\cdot)`$ is admissible**:
```math
|\partial^\kappa(W_i^{1/2})|\le C_1(r)2^{i|\kappa|}W_i^{1/2}\ (|\kappa|\le6),\qquad W_i(x)\le C_1(r)(1+2^i|x-y|)W_i(y).\qquad(4.12)
```
Indeed $`\log W_i=\sum_{i'<i}\log(1-\frac12h_{i'})`$, and the derivatives of order κ ≠ 0 of the summands are $`\le C_\kappa(2^{i'}/r)^{|\kappa|}`$; summing over i′ < i gives the first statement. For the second one let τ = |x−y|: the summands with 2<sup>i′</sup> τ ≤ 1 change by at most C2<sup>i′</sup> τ/r between x and y, in total by at most C/r; there are at most $`1+\log_2(1+2^i\tau)`$ indices i′ < i with 2<sup>i′</sup> τ > 1, and each
factor $`1-\frac12h_{i'}`$ changes at most by a factor 2.

*Effective steps.* For 0 ≤ i ≤ m−m<sub>1</sub> let ℰ<sub>i</sub> be the set of η ∈ 𝒲 that are good at at least Jℓ<sub>2</sub> of the scales s<sub>1</sub> 2<sup>j</sup>, $`j\in[i+j_*,i+j_*+n')\cap[0,m]`$. Taking every ℓ<sub>2</sub>-th of them we find J scales R<sub>1</sub> < … < R<sub>J</sub> in $`[2^iR_*,2^iR^*]`$ with $`R_{s+1}\ge4HR_s`$ at which η is good.
*Every η ∈ 𝒲 lies in ℰ<sub>i</sub> for at least $`\frac{\alpha_1}2m-C(r,\alpha_1,\varsigma,m_1)`$ values of i.* Indeed let 𝒥 ⊂ [0,m] be the set of j in (H2). An element j ∈ 𝒥 with $`j_*+n'\le j\le m-m_1`$ lies in exactly n′ of the windows. So $`n'(\#𝒥-j_*-n'-m_1-2)\le n'\#\{i:\eta\inℰ_i\}+J\ell_2(m+1)`$, and $`J\ell_2/n'\le\alpha_1/8`$.

*One step.* Let $`p_i\in C^\infty(ℝ^2)`$, 0 ≤ p<sub>i</sub> ≤ 1, p<sub>i</sub> = 1 on $`ℰ_i(2^iA_0)`$, $`\mathrm{supp}\,p_i\subsetℰ_i(2^{i+1}A_0)`$, $`|\partial^\kappa p_i|\le C_\kappa(2^iA_0)^{-|\kappa|}`$ (p<sub>i</sub> = 0 if ℰ<sub>i</sub> = ∅), P<sub>i</sub> = p<sub>i</sub>(D). We apply Lemma 4.6 to f(2<sup>−i</sup>·), $`W_i(2^{-i}\,\cdot)`$, $`x_k=2^ix_{i,k}`$, 2<sup>−i</sup> Σ, 2<sup>−i</sup> ℰ<sub>i</sub>, p<sub>i</sub>(2<sup>i</sup>·); note that
supp f̂ ⊂ Σ(2) becomes a subset of (2<sup>−i</sup> Σ)(2). Since $`W_i-W_{i+1}=\frac12h_iW_i\ge\frac12W_i`$ on $`\bigcup_kB(x_{i,k},r2^{-i})`$, the result is, for 0 ≤ i ≤ m−m<sub>1</sub> and **every** f with $`\mathrm{supp}\,\hat f\subset\bigcup_{𝒲}B(\eta,2)`$,
```math
E_{i+1}(f)\le E_i(f)-c_1\bigl(E_i(P_if)-\alpha'E_i(f)\bigr).\qquad(4.13)
```

*Reformulation with commuting multipliers.* Let $`q_i=(1-c_1p_i^2)^{1/2}`$, Q<sub>i</sub> = q<sub>i</sub>(D). We claim
```math
E_{i+1}(f)\le(1+4c_1\alpha')\,E_i(Q_if).\qquad(4.14)
```
Put $`𝗐=W_i^{1/2}`$ (multiplication operator), $`q_i=1-c_1\tau`$, i.e. $`\tau=p_i^2/(1+q_i)`$; then 0 ≤ τ ≤ 1, $`2\tau-c_1\tau^2=p_i^2`$, and τ satisfies derivative bounds of the same form as p<sub>i</sub>. Let S be P<sub>i</sub> or τ(D). By (4.6), rescaled, $`\|𝗐Sf-S𝗐f\|\le C(r)A_0^{-1}\|𝗐f\|`$. Below O(A<sub>0</sub><sup>−1</sup>) denotes numbers bounded by C(r)A<sub>0</sub><sup>−1</sup>. Since ‖S‖ ≤ 1,
```math
\|𝗐Q_if\|^2=\|𝗐f\|^2-2c_1\,\mathrm{Re}\langle𝗐f,𝗐\tau(D)f\rangle+c_1^2\|𝗐\tau(D)f\|^2
```
```math
=\|𝗐f\|^2-c_1\langle(2\tau-c_1\tau^2)(D)𝗐f,𝗐f\rangle+c_1O(A_0^{-1})\|𝗐f\|^2=\|𝗐f\|^2-c_1\|P_i𝗐f\|^2+c_1O(A_0^{-1})\|𝗐f\|^2
```
```math
=\|𝗐f\|^2-c_1\|𝗐P_if\|^2+c_1O(A_0^{-1})\|𝗐f\|^2 .
```
That is $`E_i(f)-c_1E_i(P_if)\le E_i(Q_if)+c_1\alpha'E_i(f)`$ and (from the last expression in the second line) $`E_i(Q_if)\ge(1-c_1-c_1\alpha')E_i(f)\ge\frac12E_i(f)`$, if C<sub>7</sub>(r) is large. With (4.13): $`E_{i+1}(f)\le E_i(Q_if)+2c_1\alpha'E_i(f)\le(1+4c_1\alpha')E_i(Q_if)`$.

*Iteration.* Q<sub>i</sub> f has Fourier support in supp f̂, so (4.14) can be applied to it again with i−1. The operators Q<sub>i</sub> commute. With $`m'=m-m_1-1`$ (if m′ < 0 there is nothing to prove), since W<sub>m′+1</sub> = 1 on F and W<sub>0</sub> = 1,
```math
\|𝟏_Ff\|^2\le E_{m'+1}(f)\le(1+4c_1\alpha')^{m}\,E_0\bigl(Q_0Q_1\cdots Q_{m'}f\bigr)\le e^{4c_1\alpha'm}(2\pi)^{-2}\int\prod_{i=0}^{m'}\bigl(1-c_1p_i(\xi)^2\bigr)|\hat f(\xi)|^2d\xi .
```
If ξ ∈ B(η,2), η ∈ 𝒲, then p<sub>i</sub>(ξ) = 1 for all i with η ∈ ℰ<sub>i</sub> (as A<sub>0</sub> ≥ 2). So the product is $`\le(1-c_1)^{\alpha_1m/2-C}\le Ce^{-c_1\alpha_1m/2}`$, and
$`\|𝟏_Ff\|^2\le C\exp\bigl(c_1\alpha_1m(\frac18-\frac12)\bigr)\|f\|^2`$. This is Proposition 4.2 with $`\beta_2=c_1\alpha_1/8`$. □

## 5. Points that are near circles at almost all scales

Let L ≥ 2<sup>10</sup>, $`0<\alpha\le\frac1{32}`$, $`\frac{31}{32}\le\rho<1`$ and
```math
X_0=X\setminus X^{\rm far}(\alpha,L),\qquad Y_0=Y\setminus Y^{\rm far}(\alpha,L):
```
a point of X<sub>0</sub> is L-near at all levels of [0,N<sub>ρ</sub>] except fewer than αN. Put $`\varepsilon(L)=\frac{\log_2\log_2L}{\log_2L}`$ and
```math
\varkappa=\varepsilon(L)+\alpha+(1-\rho).
```
𝔢 denotes a factor of the form $`C(\mathrm{pos},L)2^{C_\Gamma\varkappa N}`$, where C<sub>Γ</sub> depends only on Γ (not on L, α, ρ, the position data or N). It may change from line to line; this happens a bounded number of times, and products of boundedly many such factors are again of this form.

**Proposition 5.1.** There is L<sub>0</sub> = L<sub>0</sub>(Γ) such that for L ≥ L<sub>0</sub> we have $`\|𝟏_{X_0}T𝟏_{Y_0}\|\le𝔢\,2^{-N/7680}`$.

We may assume that 𝒮 ≠ ∅ (otherwise no point is near a circle and X<sub>0</sub> = ∅) and that N is large in terms of Γ, L, pos.

### 5.1 Types

Let x ∈ X<sub>0</sub> and let $`ℒ(x)\subset[0,N_\rho]`$ be the set of levels at which x is L-near; it is not empty, because fewer than αN < N<sub>ρ</sub> levels are missing. Let a<sub>1</sub> = min ℒ(x). Among the circles σ ∈ 𝒮 with $`\mathrm{rad}\,\sigma\ge2^{-a_1}`$ choose σ<sub>1</sub> with d(x,σ<sub>1</sub>) minimal (only finitely many of them have distance $`\le2^{-a_1}`$ from x, by (4.1) and Lemma 2.5(i); ties are decided by a fixed enumeration of 𝒮).
Let b<sub>1</sub> be the largest j ≤ N<sub>ρ</sub> with $`d(x,\sigma_1)\le L^{-1}2^{-j}`$; b<sub>1</sub> ≥ a<sub>1</sub>. Let $`a_2=\min\{j\inℒ(x):j>b_1\}`$ and continue. This gives $`0\le a_1\le b_1<a_2\le b_2<\dots<a_k\le b_k\le N_\rho`$ and $`\sigma_1,\dots,\sigma_k\in𝒮`$ with
```math
ℒ(x)\subset\bigcup_i[a_i,b_i],\qquad\mathrm{rad}\,\sigma_i\ge2^{-a_i},\qquad d(x,\sigma_i)\le L^{-1}2^{-b_i}.\qquad(5.1)
```

*(a)* **σ<sub>1</sub>, …, σ<sub>k</sub> are different, and $`\mathrm{rad}\,\sigma_i<2^{-a_{i-1}}`$ for i ≥ 2.** By the choice of b<sub>i−1</sub>, $`d(x,\sigma_i)\le L^{-1}2^{-a_i}\le L^{-1}2^{-b_{i-1}-1}<d(x,\sigma_{i-1})`$: the distances decrease strictly. If $`\mathrm{rad}\,\sigma_i\ge2^{-a_{i-1}}`$, then σ<sub>i</sub> would have been preferred to σ<sub>i−1</sub>.

*(b)* **$`k\le k_{\max}:=(n_0+1)(\frac N{\log_2L}+1)`$.** If $`a_{p+n_0}-a_p\le\log_2L`$, then with $`r=2^{-a_{p+n_0}}`$ the n<sub>0</sub>+1 different circles $`\sigma_p,\dots,\sigma_{p+n_0}`$ have radius ≥ r and distance $`\le L^{-1}2^{-a_p}\le r`$ from x. By (4.1) there is x<sup>\*</sup> ∈ Λ with $`|x-x^*|\le r/8`$, so all these circles meet B(x<sup>\*</sup>,2r), against Lemma 2.5(i). So $`a_{p+n_0}-a_p>\log_2L`$ whenever 1 ≤ p ≤ k−n<sub>0</sub>.

*(c)* Let b<sub>0</sub> = 0, a<sub>k+1</sub> = N, $`g_i=a_{i+1}-b_i`$ (0 ≤ i ≤ k). The levels strictly between b<sub>i</sub> and a<sub>i+1</sub> and those below a<sub>1</sub> are not in ℒ(x). So **the total gap satisfies $`\sum_{i=0}^kg_i\le\alpha N+k+(N-N_\rho)\le C_\Gamma\varkappa N+C(\mathrm{pos},L)`$.**

*(d)* Let $`q_i=\lfloor a_i+\log_2\,\mathrm{rad}\,\sigma_i\rfloor`$, so $`2^{q_i-a_i}\le\mathrm{rad}\,\sigma_i<2^{q_i-a_i+1}`$. By (5.1) and (a)
```math
q_i\ge0,\qquad q_i\le a_i-a_{i-1}\ (i\ge2),\qquad q_1\le a_1+C_\Gamma .\qquad(5.2)
```

*(e)* For u ∈ 𝒟<sub>j</sub>, 0 ≤ j ≤ N<sub>ρ</sub>, that meets X let 𝒮(u) be the set of σ ∈ 𝒮 with rad σ ≥ 2<sup>−j</sup> that meet $`B(c_u,4\cdot2^{-j})`$. By (4.1) and Lemma 2.5(i), #𝒮(u) ≤ n<sub>0</sub>. Fix a numbering of each 𝒮(u). By (5.1) $`\sigma_i\in𝒮(u_{a_i}(x))`$; let e<sub>i</sub> ≤ n<sub>0</sub> be its number.

The *type* of x is $`𝐭=(k;(a_i,b_i,q_i,e_i)_{i\le k})`$. **For given 𝐭 the circle σ<sub>i</sub> depends only on the square $`u_{a_i}(x)`$.**

*(f)* **The number of types is ≤ 𝔢.** The numbers $`a_1,b_1-a_1,a_2-b_1,\dots,b_k-a_k,q_1,\dots,q_k`$ are 3k non-negative integers with sum ≤ 2N+C<sub>Γ</sub>. There are $`\binom{n+M}n\le(e(n+M)/n)^n`$ tuples of n non-negative integers with sum ≤ M, and this bound increases with n. As $`N/k_{\max}\le\log_2L`$, the number of types is
$`\le(k_{\max}+1)(C_\Gamma\log_2L)^{3k_{\max}}n_0^{k_{\max}}\le𝔢`$.

Let X<sub>𝐭</sub> ⊂ X<sub>0</sub> be the (measurable) set of points of type 𝐭. For y ∈ Y<sub>0</sub> we use the same construction and write $`a_i',b_i',q_i',\sigma_i',k',𝐭',Y_{𝐭'}`$.

*(g)* **If u ∈ 𝒟<sub>j</sub>, 0 ≤ j ≤ N, then X<sub>𝐭</sub>∩u meets at most 𝔢 2<sup>N−j</sup> squares of 𝒟<sub>N</sub>.** We pass from level j to level N through the levels b<sub>i</sub> and a<sub>i+1</sub>. In a gap a square is divided into 4<sup>length</sup> squares. If $`a_i\le j'\le b_i`$ and ũ ∈ 𝒟<sub>j′</sub>, then σ<sub>i</sub> is fixed on X<sub>𝐭</sub>∩ũ, and the points of X<sub>𝐭</sub>∩ũ have distance
$`\le2^{-b_i}`$ from σ<sub>i</sub>, a circle of radius ≥ 2<sup>−j′</sup>; so they meet $`\le C2^{b_i-j'}`$ squares of 𝒟<sub>b<sub>i</sub></sub>. Altogether we get $`\le C^{k+1}2^{N-j}2^{\sum g_i}\le𝔢2^{N-j}`$.

### 5.2 Circle blocks

Fix 𝐭, 𝐭′ and use Section 3 with 𝖷 = X<sub>𝐭</sub>, 𝖸 = Y<sub>𝐭′</sub>. Let $`I_i=[a_i,b_i]`$ and $`I'_{i'}=[N-b'_{i'},N-a'_{i'}]`$. The endpoints of all these intervals that lie in $`[k_0,N-k_0]`$, together with k<sub>0</sub>, N−k<sub>0</sub>, divide $`[k_0,N-k_0]`$ into at most 4k<sub>max</sub>+1 blocks. A block J is a *circle block* if it is contained in I<sub>i</sub>∩I′<sub>i′</sub> for some i, i′; these are unique,
we write i(J), i′(J), and $`J=I_{i(J)}\cap I'_{i'(J)}\cap[k_0,N-k_0]`$. The other blocks are *free*; by (c) their total length is $`\le2\alpha N+2k_{\max}+2(N-N_\rho)`$.

Let J = [a,b] be a circle block, m = b−a, u ∈ 𝒳<sub>a</sub>, w′ ∈ 𝒴<sub>N−b</sub>. Since a<sub>i</sub> ≤ a and a′<sub>i′</sub> ≤ N−b, the circle σ = σ<sub>i(J)</sub> is the same for all points of X<sub>𝐭</sub>∩u and σ′ = σ′<sub>i′(J)</sub> the same for all points of Y<sub>𝐭′</sub>∩w′. rad σ ≥ 2<sup>−a</sup>, $`\mathrm{rad}\,\sigma'\ge2^{-(N-b)}`$, and
by (5.1)
```math
d(c_{u'},\sigma)\le2^{-b}\ (u'\in𝒳_b,u'\subset u),\qquad d(c_w,\sigma')\le2^{-(N-a)}\ (w\in𝒴_{N-a},w\subset w').\qquad(5.3)
```
So there are at most C2<sup>m</sup> such squares u′ and C2<sup>m</sup> such squares w; by Lemma 3.3(ii) **every multiplier on a circle block has norm ≤ C<sub>\*</sub>** (we enlarge C<sub>\*</sub>).

*Parametrisation.* Let $`x(s)=z_\sigma+\mathrm{rad}(\sigma)\exp(i2^{-a}s/\mathrm{rad}\,\sigma)`$ and $`y(t)=z_{\sigma'}+\mathrm{rad}(\sigma')\exp(i2^{-(N-b)}t/\mathrm{rad}\,\sigma')`$; |x′| = 2<sup>−a</sup>, $`|y'|=2^{-(N-b)}`$. The set $`\sigma\cap B(c_u,2\cdot2^{-a})`$ is an arc x(I<sub>u</sub>) with an interval I<sub>u</sub> of length ≤ C; I<sub>w′</sub> is defined in the same way.
Choose s<sub>u′</sub> ∈ I<sub>u</sub> with $`|x(s_{u'})-c_{u'}|\le2^{-b}`$ and t<sub>w</sub> ∈ I<sub>w′</sub> with $`|y(t_w)-c_w|\le2^{-(N-a)}`$. An interval of length 2<sup>−m</sup> contains at most C of the numbers s<sub>u′</sub> and at most C of the numbers t<sub>w</sub>. Put $`\Phi(s,t)=2^{N-m}\varphi(x(s),y(t))`$ and
```math
𝗐(s,t)=\partial_s\partial_t\Phi=2\vartheta\,\mathrm{Re}\frac{e_\sigma(s)e_{\sigma'}(t)}{(x(s)-y(t))^2},\qquad e_\sigma=2^ax',\ e_{\sigma'}=2^{N-b}y'\ \text{unit tangent vectors}\qquad(5.4)
```
(by (1.5) and $`2^{N-m}2^{-a}2^{-(N-b)}=1`$). As rad σ ≥ 2<sup>−a</sup>, $`\mathrm{rad}\,\sigma'\ge2^{-(N-b)}`$ and $`2^{-a},2^{-(N-b)}\le d_0`$, 𝗐 and its first derivatives are bounded by C for s, t at distance ≤ 3 from I<sub>u</sub>, I<sub>w′</sub>.

*Multipliers.* Let $`\epsilon_1=\frac1{32}`$, $`I_p=[p,p+1)\cdot2^{-2\epsilon_1m}`$ (p ∈ ℤ), 3I<sub>p</sub> the concentric interval of triple length. The pair (p,q) is *bad* if $`|𝗐(s,t)|\le2^{-\epsilon_1m}`$ for some $`(s,t)\in3I_p\times3I_q`$, otherwise *good*. Let 𝖻<sub>J</sub>(u′,w) = 1 if s<sub>u′</sub> ∈ I<sub>p</sub>, t<sub>w</sub> ∈ I<sub>q</sub> with (p,q) bad, 𝖻<sub>J</sub>(u′,w) = 0 otherwise, and
$`𝗀_J=1-𝖻_J`$. Since 𝗐 is Lipschitz,
```math
𝖻_J(u',w)=1\ \Longrightarrow\ |𝗐(s_{u'},t_w)|\le C2^{-\epsilon_1m}.\qquad(5.5)
```

**Lemma 5.2.** $`\|𝗀_J\|_J\le C2^{-m/4}`$ for every circle block J of length m.

*Proof.* Fix u, w′ and let $`M=(𝗀_J(u',w)e^{i2^N\varphi(c_{u'},c_w)})`$. First we replace $`\varphi(c_{u'},c_w)`$ by $`\varphi(x(s_{u'}),y(t_w))`$. We have
```math
\varphi(c_{u'},c_w)-\varphi(x(s_{u'}),y(t_w))=f_1(u')+f_2(w)+\Delta(c_{u'},x(s_{u'});c_w,c_{w'})+\Delta(x(s_{u'}),c_u;c_w,y(t_w)),
```
and by (1.3) $`2^N\Delta(c_{u'},x(s_{u'});\cdot,c_{w'})`$ is bounded by 5 on (w′)<sup>ℂ</sup>, while $`2^N\Delta(\cdot,c_u;c_w,y(t_w))`$ is bounded by 20 on $`\{|x-c_u|_\infty<4\cdot2^{-a}\}`$. Two applications of Lemma 3.1 (in the variable y at the points c<sub>w</sub>, and in the variable x at the points x(s<sub>u′</sub>), $`|x(s_{u'})-c_u|_\infty\le2\cdot2^{-a}`$) give ‖M‖ ≤ C‖M<sup>♯</sup>‖,
$`M^\sharp=(𝗀_J(u',w)e^{i2^m\Phi(s_{u'},t_w)})`$.
Let M<sup>♯</sup><sub>pq</sub> be the part with s<sub>u′</sub> ∈ I<sub>p</sub>, t<sub>w</sub> ∈ I<sub>q</sub>, (p,q) good. At most $`C2^{2\epsilon_1m}`$ values of p and of q occur, so $`\|M^\sharp\|\le C2^{2\epsilon_1m}\max\|M^\sharp_{pq}\|`$. Let (p,q) be good, t<sub>q</sub> the centre of I<sub>q</sub>, $`z=(z_w)_{t_w\in I_q}`$. For $`|s-s_{u'}|\le2^{-m}`$
```math
2^m\Phi(s_{u'},t)=2^m\Phi(s,t)+f_3(u',s)+2^N\Delta(x(s_{u'}),x(s);y(t),y(t_q)),
```
and the last term is holomorphic and bounded by C for complex t, |t−t<sub>q</sub>| < 1; $`|t_w-t_q|\le\frac12`$. Expanding its exponential in powers of t−t<sub>q</sub>, squaring, averaging over s and summing over u′ (the intervals $`|s-s_{u'}|\le2^{-m}`$ overlap at most C times) we get
```math
\|M^\sharp_{pq}z\|^2\le C2^m\sup_{|z_w'|\le|z_w|}\int\chi_p(s)\Bigl|\sum_we^{i2^m\Phi(s,t_w)}z_w'\Bigr|^2ds,
```
with $`\chi_p\in C_c^\infty(3I_p)`$, 0 ≤ χ<sub>p</sub> ≤ 1, χ<sub>p</sub> = 1 on the 2<sup>−m</sup>-neighbourhood of I<sub>p</sub> if $`2^{-m}\le|I_p|`$ (always true), $`|\chi_p'|\le C2^{2\epsilon_1m}`$. Expand the square; the coefficient of $`z'_w\bar z'_{\tilde w}`$ is
$`𝖪=\int\chi_pe^{i2^mh}ds`$ with $`h(s)=\Phi(s,t_w)-\Phi(s,t_{\tilde w})`$, $`h'(s)=\int_{t_{\tilde w}}^{t_w}𝗐(s,t)dt`$. As (p,q) is good, 𝗐 is continuous, has no zero on the connected set 3I<sub>p</sub>×3I<sub>q</sub> and $`|𝗐|>2^{-\epsilon_1m}`$ there; so $`|h'|\ge2^{-\epsilon_1m}|t_w-t_{\tilde w}|`$ on 3I<sub>p</sub>, and $`|h''|\le C|t_w-t_{\tilde w}|`$. One integration by parts gives
```math
|𝖪|\le2^{-m}\int\Bigl|\Bigl(\frac{\chi_p}{h'}\Bigr)'\Bigr|ds\le\frac{C2^{-m}}{|t_w-t_{\tilde w}|}\bigl(2^{3\epsilon_1m}+2^{2\epsilon_1m}\bigr)|3I_p|\le\frac{C2^{\epsilon_1m-m}}{|t_w-t_{\tilde w}|},\qquad|𝖪|\le C .
```
As every interval of length 2<sup>−m</sup> contains at most C of the t<sub>w</sub>, $`\sum_{\tilde w}|𝖪|\le C+C2^{\epsilon_1m}(1+m)`$. Schur's test: $`\|M^\sharp_{pq}\|^2\le C2^{m}2^{\epsilon_1m}(1+m)`$. So $`2^{-m}\|M\|\le C2^{2\epsilon_1m}2^{-m/2+\epsilon_1m/2}(1+m)^{1/2}\le C2^{-m/4}`$, because $`\frac52\epsilon_1<\frac1{10}`$. □

### 5.3 The measure of the bad set

**Lemma 5.3.** Let 𝔅 be a set of circle blocks (for the fixed types 𝐭, 𝐭′) of total length ≥ N/2. Then
```math
\bigl|\{(x,y)\in X_{𝐭}\times Y_{𝐭'}:\ 𝖻_J(u_b(x),u_{N-a}(y))=1\text{ for all }J=[a,b]\in𝔅\}\bigr|\le𝔢\,2^{-2N}\,2^{-N/3840}.
```

By (g) (with j = 0) $`|X_{𝐭}|,|Y_{𝐭'}|\le𝔢2^{-N}`$; so the point is the gain 2<sup>−N/3840</sup>. We prepare the proof.

*One circle and one direction.* Let σ be a circle, ŷ ∉ σ, e a unit vector, λ ∈ (0,1), and $`\mathrm{pow}=|\hat y-z_\sigma|^2-\mathrm{rad}(\sigma)^2`$. Then
```math
\Bigl\{\hat x\in\sigma:\ |\hat x-\hat y|\le2d_0,\ \Bigl|2\vartheta\,\mathrm{Re}\frac{e_\sigma(\hat x)e}{(\hat x-\hat y)^2}\Bigr|\le\lambda\Bigr\}\ \text{ lies in at most 4 arcs of }\sigma\text{ of total length}\le C\lambda\,\frac{d_0^2\,\mathrm{rad}\,\sigma}{|\mathrm{pow}|}.\qquad(5.6)
```
Indeed $`\hat x\mapsto v=(\hat x-\hat y)^{-1}`$ maps σ onto a circle σ̃ of radius rad(σ)/|pow| and the tangent vector e<sub>σ</sub>(x̂) to $`-e_\sigma(\hat x)(\hat x-\hat y)^{-2}`$, of length $`|\hat x-\hat y|^{-2}`$. So the condition says that the angle between the tangent of σ̃ at v and a fixed direction has $`|\cos|\le\lambda|\hat x-\hat y|^2/2\vartheta\le8\lambda`$. Hence v lies in two arcs of
σ̃ of total length ≤ Cλ rad(σ̃). Go back to σ with $`|d\hat x|=|\hat x-\hat y|^2|dv|\le4d_0^2|dv|`$; $`\sigma\cap B(\hat y,2d_0)`$ is an arc.
If rad σ ≤ d<sub>0</sub>, (5.6) also holds for λ ≥ 1: if the set is not empty, then $`|\mathrm{pow}|\le2d_0(2\,\mathrm{rad}\,\sigma+2d_0)\le8d_0^2`$, so the right side is at least the length of σ (for a suitable absolute C).

*Big and small circles.* Call i *big* (for 𝐭) if $`q_i-a_i\ge\log_2d_0-6`$, else *small*. This depends only on 𝐭. If i is big, $`\mathrm{rad}\,\sigma_i\ge d_0/64`$; if i is small, $`\mathrm{rad}\,\sigma_i<d_0/32`$. Let $`j_0=\max(1,\lceil\log_2(64/d_0)\rceil)`$, a constant C(pos). If i ≥ 2 is big, then $`a_{i-1}<j_0`$ by (a). So if i<sub>b</sub> is the largest big index, then
b<sub>i</sub> < j<sub>0</sub> for all i ≤ i<sub>b</sub>−2: *apart from the circle blocks contained in [0,j<sub>0</sub>], i(J) takes at most two big values.* In the same way, apart from the circle blocks contained in [N−j<sub>0</sub>,N], i′(J) takes at most two big values.

*Proof of Lemma 5.3.* Let 𝔅<sub>bb</sub> be the set of J ∈ 𝔅 with i(J) and i′(J) big, and $`𝔅'=𝔅\setminus𝔅_{bb}`$. m<sub>J</sub> is the length of J.

**Case A: $`\sum_{𝔅_{bb}}m_J\ge N/4`$.** Since (i(J),i′(J)) determines J, all but at most 4 blocks of 𝔅<sub>bb</sub> lie in $`[0,j_0]\cup[N-j_0,N]`$. So (for large N) there is $`J=[a,b]\in𝔅_{bb}`$ with $`m=m_J\ge N/17`$. Let $`\sigma=\sigma_{i(J)}(x)`$, $`\sigma'=\sigma'_{i'(J)}(y)`$. These circles have radius ≥ d<sub>0</sub>/64, so there are at most C(pos) possibilities for
(σ,σ′) (Lemma 2.4); fix them. Let $`\lambda=2^{-\epsilon_1m}`$ and, for $`\hat x\in\sigma,\hat y\in\sigma'`$, $`𝖶(\hat x,\hat y)=2\vartheta|\mathrm{Re}(e_\sigma(\hat x)e_{\sigma'}(\hat y)(\hat x-\hat y)^{-2})|`$. By (5.5) the points $`\hat x=x(s_{u'})`$, ŷ = y(t<sub>w</sub>) belonging to u′ = u<sub>b</sub>(x), $`w=u_{N-a}(y)`$ satisfy $`𝖶(\hat x,\hat y)\le C\lambda`$.
If σ = σ′, then $`𝖶(\hat x,\hat y)=2\vartheta|\hat x-\hat y|^{-2}\ge\frac14`$ (for the unit circle, $`\hat x=e^{i\theta_1},\hat y=e^{i\theta_2}`$, $`e_\sigma e_{\sigma'}(\hat x-\hat y)^{-2}=\frac1{4\sin^2((\theta_1-\theta_2)/2)}=|\hat x-\hat y|^{-2}`$ up to sign), impossible for large N. Let σ ≠ σ′. On $`\{\frac12d_0\le|\hat x-\hat y|\le2d_0\}`$ 𝖶 is Lipschitz with constant C(pos), and
$`2^{-b},2^{-(N-a)}\le2^{-m}\le\lambda`$. So the product of the arc of length 2<sup>−b</sup> around x̂ and the arc of length 2<sup>−(N−a)</sup> around ŷ lies in {𝖶 ≤ C(pos)λ}. These products have bounded overlap. Therefore the number of pairs (u′,w) that occur is
```math
\le C(\mathrm{pos})2^{b+N-a}\,\bigl|\{(\hat x,\hat y)\in\sigma\times\sigma':\tfrac{d_0}3\le|\hat x-\hat y|\le2d_0,\ 𝖶\le C(\mathrm{pos})\lambda\}\bigr|\le C(\mathrm{pos})2^{b+N-a}\int_{\sigma'}\min\Bigl(1,\frac\lambda{|\mathrm{pow}(\hat y)|}\Bigr)|d\hat y|
```
by (5.6). On σ′, with a suitable angle θ as parameter, $`\mathrm{pow}(\hat y)=|\hat y-z_\sigma|^2-\mathrm{rad}(\sigma)^2=A+B\cos\theta`$ with (A,B) ≠ (0,0) because σ′ ≠ σ. So $`|\{|\mathrm{pow}|\le\tau\}|\le C(\sigma,\sigma')\tau^{1/2}`$ and the integral is $`\int_0^1|\{|\mathrm{pow}|<\lambda/\tau\}|d\tau\le C(\sigma,\sigma')\lambda^{1/2}`$. By (g),
applied to x in u′ and to y in w, each pair (u′,w) contributes at most $`𝔢2^{N-b}2^a`$ pairs of squares of 𝒟<sub>N</sub>. The measure in question is therefore $`\le2^{-4N}\cdot𝔢2^{b+N-a}\lambda^{1/2}2^{N-b+a}=𝔢2^{-2N}2^{-m/64}`$, and m/64 ≥ N/1088.

**Case B: $`\sum_{𝔅'}m_J>N/4`$.** For small i let $`m_i^*=\max\{m_J:J\in𝔅',i(J)=i\}`$ (0 if there is no such J), and m<sub>i</sub><sup>\*</sup> = 0 for big i; define m′<sup>\*</sup><sub>i′</sub> in the same way with i′(J). We claim
```math
\sum_{J\in𝔅'}m_J\le5\Bigl(\sum_im_i^*+\sum_{i'}m'^*_{i'}\Bigr)+2j_0 .\qquad(5.7)
```
Consider the circle blocks J with a fixed value of i(J), ordered from left to right. If J is neither the first nor the last of them, then $`I'_{i'(J)}\subset I_{i(J)}`$ and J is the only circle block with its value of i′(J). The same is true with i, i′ exchanged. Let J ∈ 𝔅′.
— i(J) small, J first or last for i(J): total length $`\le2\sum m_i^*`$.
— i(J) small, J not first or last, i′(J) small: $`m_J=m'^*_{i'(J)}`$, total $`\le\sum m'^*_{i'}`$.
— i(J) small, J not first or last, i′(J) big: each value of i′(J) occurs once; so apart from blocks in [N−j<sub>0</sub>,N] there are at most two such J, each of length ≤ m<sup>\*</sup><sub>i(J)</sub>: total $`\le2\sum m_i^*+j_0`$.
— i(J) big: then i′(J) is small, and by symmetry the total is $`\le2\sum m'^*_{i'}+2\sum m'^*_{i'}+j_0`$.
This proves (5.7). So for large N one of the two sums is ≥ N/60. By symmetry (exchange x and y) we may assume $`\sum_im_i^*\ge N/60`$. For each i with m<sub>i</sub><sup>\*</sup> > 0 fix J<sub>i</sub> ∈ 𝔅′ with i(J<sub>i</sub>) = i, $`m_{J_i}=m_i^*`$. Fix y ∈ Y<sub>𝐭′</sub>. We claim:
```math
\text{the set }X_{𝐭}^y=\{x\in X_{𝐭}:𝖻_{J_i}(u_b(x),u_{N-a}(y))=1\ \forall i\text{ with }m_i^*>0,\ J_i=[a,b]\}\text{ meets at most }𝔢2^{N-\frac12\epsilon_1\sum_im_i^*}\text{ squares of }𝒟_N.\qquad(5.8)
```
Since $`|Y_{𝐭'}|\le𝔢2^{-N}`$, (5.8) and Fubini bound the measure in the lemma by $`𝔢2^{-N}2^{-2N}2^{N-\frac12\epsilon_1N/60}=𝔢2^{-2N-N/3840}`$.

*Proof of (5.8).* Define for i < k
```math
\ell_i=\max\bigl(a_i,\min(b_i,a_{i+1}-q_{i+1})\bigr),\qquad\ell_k=b_k,\qquad\Lambda_i=\ell_i-a_i .
```
We bound the number 𝖭<sub>i</sub> of squares of $`𝒟_{a_{i+1}}`$ (a<sub>k+1</sub> = N) that meet X<sup>y</sup><sub>𝐭</sub>∩u for a square $`u\in𝒟_{a_i}`$. On X<sub>𝐭</sub>∩u the circle σ<sub>i</sub> is fixed.

*From a<sub>i</sub> to ℓ<sub>i</sub>.* The points x ∈ X<sub>𝐭</sub>∩u have distance $`\le2^{-b_i}\le2^{-\ell_i}`$ from σ<sub>i</sub> and $`\mathrm{rad}\,\sigma_i\ge2^{-a_i}`$, so they meet at most C2<sup>Λ<sub>i</sub></sup> squares of 𝒟<sub>ℓ<sub>i</sub></sub>. If m<sub>i</sub><sup>\*</sup> > 0 and J<sub>i</sub> = [a,b], we get more. Let ŷ = y(t<sub>w</sub>), $`w=u_{N-a}(y)`$, and let e be the unit tangent vector of $`\sigma'_{i'(J_i)}`$ at ŷ; they are determined by y. Let x̂ be a point of σ<sub>i</sub>
nearest to $`x\in X_{𝐭}^y\cap u`$. Then $`|\hat x-x(s_{u'})|\le C2^{-b}`$ for u′ = u<sub>b</sub>(x), and moving along σ<sub>i</sub> by C2<sup>−b</sup> changes $`2\vartheta\,\mathrm{Re}(e_{\sigma_i}e(\cdot-\hat y)^{-2})`$ by at most $`C2^{-b}(\mathrm{rad}(\sigma_i)^{-1}+d_0^{-1})\le C2^{-b+a}=C2^{-m_i^*}`$. With (5.5) $`\bigl|2\vartheta\,\mathrm{Re}(e_{\sigma_i}(\hat x)e(\hat x-\hat y)^{-2})\bigr|\le C2^{-\epsilon_1m_i^*}`$. As i is small, $`\mathrm{rad}\,\sigma_i<d_0/32`$, and σ<sub>i</sub> passes at distance
$`\le2^{-b}\le2^{-10}d_0`$ from D<sub>1</sub>; so $`d(\hat y,\sigma_i)\ge\frac12d_0`$ and $`\mathrm{pow}\ge\frac14d_0^2`$. By (5.6) x̂ lies in at most 4 arcs of σ<sub>i</sub> of total length $`\le C2^{-\epsilon_1m_i^*}\,\mathrm{rad}\,\sigma_i\le C2^{-\epsilon_1m_i^*+q_i-a_i}`$. So X<sub>𝐭</sub><sup>y</sup>∩u meets at most $`C(1+2^{\Lambda_i+q_i-\epsilon_1m_i^*})`$ squares of 𝒟<sub>ℓ<sub>i</sub></sub>.

*From ℓ<sub>i</sub> to b<sub>i</sub>.* If ℓ<sub>i</sub> < b<sub>i</sub> (so i < k), then $`\ell_i\ge a_{i+1}-q_{i+1}`$ and $`\mathrm{rad}\,\sigma_{i+1}\ge2^{q_{i+1}-a_{i+1}}\ge2^{-\ell_i}`$. Let $`\tilde u\in𝒟_{\ell_i}`$, ũ ⊂ u. For $`x\in X_{𝐭}\cap\tilde u`$ we have $`\sigma_{i+1}\in𝒮(\tilde u)`$: at most n<sub>0</sub> possibilities. $`\sigma_{i+1}\ne\sigma_i`$, both have radius $`\ge2^{-\ell_i}`$, and x has distance $`\le2^{-b_i}`$ from both. Fix one point x<sup>\*</sup> ∈ Λ for the square ũ with $`\tilde u\subset B(x^*,2\cdot2^{-\ell_i})`$; it exists by (4.1). By Lemma 2.5(ii)
(with centre x<sup>\*</sup>, $`r=2^{-\ell_i}`$, $`\epsilon=2^{\ell_i-b_i}`$), applied to σ<sub>i</sub> and each of the possible circles σ<sub>i+1</sub>, the set X<sub>𝐭</sub>∩ũ lies in the union of 2n<sub>0</sub> fixed discs of radius $`C_02^{-b_i}`$. So X<sub>𝐭</sub>∩ũ meets at most C<sub>Γ</sub> squares of 𝒟<sub>b<sub>i</sub></sub>.

*From b<sub>i</sub> to a<sub>i+1</sub>.* A factor 4<sup>g<sub>i</sub></sup>.

Altogether $`𝖭_i\le C_\Gamma4^{g_i}2^{E_i}`$ with
```math
E_i=\min\bigl(\Lambda_i,\ \max(0,\Lambda_i+q_i-\epsilon_1m_i^*)\bigr).
```
With q<sub>k+1</sub> := 0 and $`n_i=b_i-a_i`$ we claim
```math
E_i\le n_i+g_i-\tfrac12q_{i+1}+\tfrac12q_i-\tfrac12\epsilon_1m_i^*.\qquad(5.9)
```
We have $`n_i+g_i=a_{i+1}-a_i`$. For i < k, $`q_{i+1}\le n_i+g_i`$ by (5.2), hence $`\Lambda_i\le\max(0,a_{i+1}-q_{i+1}-a_i)=n_i+g_i-q_{i+1}`$; for i = k this is trivial. If $`\Lambda_i+q_i-\epsilon_1m_i^*\ge0`$, then $`E_i\le\frac12\Lambda_i+\frac12(\Lambda_i+q_i-\epsilon_1m_i^*)`$ and (5.9) follows. If $`\Lambda_i+q_i-\epsilon_1m_i^*<0`$, then E<sub>i</sub> = 0, and the
right side of (5.9) is $`\ge(n_i+g_i)-\frac12(n_i+g_i)-\frac12n_i\ge0`$ since $`\epsilon_1m_i^*\le m_i^*\le n_i`$.
Now sum: $`\sum_{i=1}^k(n_i+g_i)=N-a_1`$, $`\sum_{i=1}^k(\frac12q_i-\frac12q_{i+1})=\frac12q_1\le\frac12a_1+C_\Gamma`$. The number of squares of 𝒟<sub>a<sub>1</sub></sub> that meet D<sub>1</sub> is ≤ 4<sup>a<sub>1</sub></sup>. So X<sub>𝐭</sub><sup>y</sup> meets at most
```math
4^{a_1}\prod_{i=1}^k𝖭_i\le C_\Gamma^{k+1}\,2^{2a_1+2\sum_{i\ge1}g_i+N-a_1+\frac12a_1-\frac12\epsilon_1\sum m_i^*}\le𝔢\,2^{N-\frac12\epsilon_1\sum m_i^*}
```
squares of 𝒟<sub>N</sub>, by (b) and (c) (a<sub>1</sub> = g<sub>0</sub>). This is (5.8). □

### 5.4 Proof of Proposition 5.1

Fix types 𝐭, 𝐭′ and let 𝔍 be the set of circle blocks. For 𝔊 ⊂ 𝔍 let T<sub>𝔊</sub> be the operator T<sub>𝗆</sub> of Proposition 3.2 with 𝗀<sub>J</sub> on the blocks J ∈ 𝔊, 𝖻<sub>J</sub> on J ∈ 𝔍∖𝔊, and 1 on the free blocks. Then $`𝟏_{X_{𝐭}}T𝟏_{Y_{𝐭'}}=\sum_{𝔊}T_{𝔊}`$, a sum of at most $`2^{4k_{\max}+1}\le𝔢`$ terms.

If $`\sum_{𝔊}m_J\ge N/4`$, then by Proposition 3.2, Lemma 3.3, Section 5.2 and Lemma 5.2 $`\|T_{𝔊}\|\le C(k_0)C^{4k_{\max}+1}2^{-N/16}\le𝔢2^{-N/16}`$.

If $`\sum_{𝔊}m_J<N/4`$, then the total length of 𝔍∖𝔊 is at least $`N-2k_0-2\alpha N-2k_{\max}-2(N-N_\rho)-\frac N4\ge\frac N2`$, for L ≥ L<sub>0</sub>(Γ) and large N (recall $`\alpha,1-\rho\le\frac1{32}`$). By Proposition 3.2 and Lemma 5.3 with 𝔅 = 𝔍∖𝔊
```math
\|T_{𝔊}\|\le\|T_{𝔊}\|_{HS}\le2^N\bigl(𝔢2^{-2N}2^{-N/3840}\bigr)^{1/2}\le𝔢2^{-N/7680}.
```
Summing over 𝔊 and over the at most 𝔢<sup>2</sup> pairs of types (5.1(f)) gives Proposition 5.1. □

## 6. End of the proof of Proposition 1.1

Let C<sub>Γ</sub> be the constant in the exponent of 𝔢 in Proposition 5.1. Choose, in this order and depending only on Γ: $`L\ge\max(L_0(\Gamma),2^{10})`$ with $`C_\Gamma\varepsilon(L)\le2^{-16}`$; α ≤ 1/32 with $`C_\Gamma\alpha\le2^{-16}`$; ρ < 1 with $`1-\rho\le\frac\alpha{32}`$ and $`C_\Gamma(1-\rho)\le2^{-16}`$. Then $`C_\Gamma\varkappa\le3\cdot2^{-16}`$. We have
```math
𝟏_XT𝟏_Y=𝟏_XT𝟏_{Y^{\rm far}}+𝟏_{X^{\rm far}}T𝟏_{Y_0}+𝟏_{X_0}T𝟏_{Y_0}.
```
The first two terms are $`\le C(\mathrm{pos})2^{-\beta_1N}`$ with $`\beta_1=\beta_1(\Gamma,\alpha,L)`$ (Proposition 4.1), the third is $`\le C(\mathrm{pos})2^{-N/7680+3\cdot2^{-16}N}\le C(\mathrm{pos})2^{-2^{-14}N}`$. So Proposition 1.1 holds with $`\beta=\min(\beta_1,2^{-14})`$ and this ρ; both depend only on Γ. By 1.3 Theorem 1 is proved, and with (DZ) Theorem 2. □

## 7. Remarks

**7.1 The critical examples.** (1) Λ a round circle (cocompact Fuchsian Γ, δ = 1): every point of X∪Y is L-near at all levels $`j\le N_\rho-\log_2L`$ with 2<sup>−j</sup> ≤ rad Λ, so $`X^{\rm far}=Y^{\rm far}=\emptyset`$ for large N, and there is essentially one circle block; $`𝗐=2\vartheta|x-y|^{-2}`$ has no zero and Lemma 5.2 alone gives the gain. (The true gap is ½ here.)
(2) Convex core with totally geodesic boundary: 𝒮 contains the boundary circles of the components of the complement of Λ; Lemmas 2.4, 2.5 give the uniform separation that is used. (3) Two circles σ, σ′ ⊂ Λ that cross at right angles at p and p′: for x ∈ σ near p, y ∈ σ′ near p′ the mixed derivative of the phase along σ×σ′ is small, and no local
argument at one pair of dual scales gives a gain (locally this is the pair of orthogonal lines for which the Fourier uncertainty principle fails). In coordinates with p = 0, p′ = ∞, x = s ∈ ℝ, y = 1/(i t) the phase is $`\log(1+s^2t^2)`$ up to functions of s or t alone; the bad set $`\{|st|\lesssim2^{-\epsilon_1m}\}`$ is small. This is Case A. (4) Points near different circles at different scales: these are the types; the number of
types is 2<sup>o(N)</sup> as L → ∞, and the gain is collected block by block (Case B), where the blocks have the lengths dictated by x and y, not a fixed length.

**7.2 Steps that I regard as delicate.**
* Lemma 2.3 (no tangent circles, hence discreteness of 𝒮). It is a case of the classical argument of Margulis and Dani-Margulis with minimal sets of unipotent flows; it uses that Γ has no parabolic elements and that Λ has no interior. (Ratner's classification of measures invariant under unipotent groups should give a shorter proof; it is not used here.) Without discreteness the counting in Section 5 would fail.
* The order of the constants in Section 4: H, μ (the range and the proportion in "good") depend on the porosity constant r and on α only; L enters afterwards through ς (Lemma 2.8, by compactness, hence not effective), then $`J,K,R_*,n',R^*,c_1,m`$.
* Estimate (4.7): the error is c<sub>1</sub>α′, not merely small. This is why the damping functions are attached to base frequencies and are compactly supported in x; a smooth cut-off to the good frequencies has tails that are much larger than c<sub>1</sub>.
* The constants C<sub>\*</sub> in Proposition 3.2 are absolute; the number of blocks is N/m in Section 4 and $`\le C_\Gamma N/\log_2L`$ in Section 5; so the loss is 2<sup>o(N)</sup> as m → ∞, L → ∞, while the gains per unit of scale do not depend on m, and in Section 5 not on L.
* Section 5 uses that the dimension is 1+1 = 2: sets of points near circles at almost all scales have dimension ≤ 1+o(1). In ℍ<sup>d+1</sup>, d ≥ 3, this borderline situation does not occur and the argument does not apply as it stands.

**7.3 What this settles.** The Claim, for every non-elementary torsion-free convex cocompact Γ ⊂ PSL<sub>2</sub>(ℂ) with Λ ≠ S<sup>2</sup>, with the resolvent bound of Dyatlov and Zahl; in particular for convex cores with totally geodesic boundary and for all δ ∈ (0,2). In the collection it settles the case of hyperbolic 3-manifolds in P399 and item (2) under "What remains" in P402 for d = 2.
**What it does not settle.** β is not explicit (compactness in Lemmas 2.5, 2.8; the constant c<sub>1</sub> is extremely small) and no dependence of β on δ alone is claimed. Nothing is claimed for hyperbolic manifolds of dimension ≥ 4 whose limit sets contain round circles, for variable curvature in dimension ≥ 3, or for groups with parabolic elements.

**7.4 What is due to others.** The reduction of the gap to the fractal uncertainty principle: Dyatlov-Zahl. The use of damping functions with a base frequency, the iteration over scales: Bourgain-Dyatlov (Ann. of Math. 187 (2018), arXiv:1612.09040), Han-Schlag, Cohen; the multiplier theorem (Co): Cohen. The argument for Lemma 2.3 follows the method of Margulis and Dani-Margulis for minimal sets of unipotent flows. The idea to iterate with weights that change while the function f stays fixed is taken from V. Badalucco, L. Franchi, *A simple proof of the fractal uncertainty principle over ℝ<sup>d</sup>*,
arXiv:2612.35433v1 (unrefereed; they use $`\int|f|^2/(1+2^id(x,F))`$); none of their statements is used. That a limit set which is not line porous contains a round circle is proved by a compactness argument in Z. Tao, arXiv:2403.19550v2, Appendix A; Lemma 2.8 is a stronger statement in the same spirit. New here, as far as I know: the use of discreteness of the circles in Λ (Theorem 3 in this generality I have not found stated, but it is close to known applications of unipotent dynamics), the recursion with sharp cut-offs in Section 3, the uncertainty principle
Proposition 4.2 under a condition on a positive proportion of scales at each frequency separately, and the treatment of near-circle points by types, variable blocks and the Hilbert-Schmidt norm in Section 5.

**7.5 Statement on sources and checks.** I was given only the statement. The proof was found and written without notes of other agents. A first draft contained one wrong estimate (it used that the convolution kernels of the multipliers p<sub>i</sub>(D) have uniformly bounded L<sup>1</sup> norms); it was replaced by Lemma 4.5 and the smooth weights (4.12).
The text was then read line by line by two fresh agents that saw only the manuscript and the arXiv sources of the quoted papers (one for Sections 0-4, one for Sections 1, 3, 5, 6). They found no gap; their minor remarks are incorporated. This does not replace an independent referee.
