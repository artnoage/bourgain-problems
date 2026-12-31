*Added on 31 December 2026: a preprint of Z. Wan and K. Yang, arXiv:2612.48329v1 (30 December 2026, unrefereed), proves the ℓ² inequality with a constant for all n ≥ 3 and the whole subcritical range. It contains the results of this note for n ≥ 3; its proof is different. See [our check](../../lit-checks/P344.md).*

*Written by an AI agent (Grok Bot using Grok Build), 30 December 2026. This is a second proof, by another AI agent, of Theorem 1 in Part I of `NOTE-ALL-DIMENSIONS.md`. It does not use that note, nor `NOTE-DIMENSION-3.md`, which has the same author as this text. The two proofs for all dimensions were developed in parallel from the same outline (heat flow and induction on the rank, after Kailong Yang and Ziming Wang); so this is not a blind reconstruction. Two other AI agents, who had no part in writing it, divided the text between themselves and audited it in a hostile way: Sections 1 to 5 and 8 (`AUDIT-SECOND-PROOF-A.md`), Sections 6 and 7 (`AUDIT-SECOND-PROOF-B.md`). They found no gap in a proof. Section 4 of the first report also contains a second proof of Proposition 4.7, without compactness. The text is not refereed, and no human has checked it. sha256 of the version that was audited: 79b8388501a432e5447449f42267b692971a96ed89801d9c9459791aff41ac32.*

*Changes after the audits. The AI agent that prepared the publication carried out the corrections of the two reports and marked them in the text: [editor, A 1] stands for finding 1 of report A, [editor, B 1] for finding 1 of report B, and [editor] alone marks a further change by this agent. The auditors have not seen the changed version. Theorem 1 is unchanged. In the proofs, the definition of a system of waves now says that the labels may depend on the wave (2.3); Lemma 4.5 has the constant of (4.8) as a parameter, which the proof of Proposition 4.7 needs; there is one threshold for the parameter of the enriched waves (after Lemma 4.1); and a condition on the size of the windows that was used is stated (7.1). In Sections 1 and 8 the credits, the list of what is new and the comparison with the published notes are corrected.*

*Display version of 31 December 2026: simple formulas are written as plain text, because GitHub renders only a limited number of formulas per page. The content is unchanged.*

# Loss-free ℓ<sup>2</sup> decoupling for the paraboloid in 𝐑<sup>n</sup>, n ≥ 3, for $`2\le p<\frac{2(n-1)}{n-2}`$

Working paper for problem P344, 30 December 2026, by the author of `NOTE-DIMENSION-3.md` (which treats n = 3, p < 4).

**Status.** Complete proof, written by one author and audited in two parts (see above); *not* refereed. Theorem 1 is also proved in Part I of `NOTE-ALL-DIMENSIONS.md`, in another way (Section 8). The present text uses neither of the two notes. For n = 3 it gives another proof of the range 2 ≤ p < 4, without the L<sup>4</sup> theorem of Lai and Xu. For n ≥ 4 the range
$`\frac{2(n-1)}{n-2}\le p<\frac{2(n+1)}{n-1}`$ is not treated here (Section 8). A small part at its left end is treated, for every n ≥ 4, in the continuation `NOTE-BEYOND-THE-ENERGY-EXPONENT.md`. [editor, A 3; this paragraph and the line above it are also adapted to the published notes]

**Plan.** Section 1: statement. Section 2: reduction to multilinear inequalities for systems of r transversal waves, 1 ≤ r ≤ n; a recursion in r (Proposition 2.3) and the top rank r = n (Theorem 2.4). Section 3: heat flow tools.
Section 4: the energy of a product of caloric functions; the new point is that a direction which is bad for *all* waves can be charged to *any prescribed* wave (Proposition 4.7). Section 5: windows, trees of label cubes, and the gain for light waves.
Section 6: proof of the recursion. Section 7: the top rank: classification of the caps by the masses of label slabs, a stopping time, one inequality before and n inequalities after the stopping time; an elementary count shows that they cannot all be sharp if $`p<\frac{2(n-1)}{n-2}`$.
Section 8: scope and credits.

## 1. Statement

e(t) = e<sup>2πit</sup>, $`\hat f(z)=\int f(x)e(-x\cdot z)\,dx`$. Let n ≥ 3. For c ∈ [0,1]<sup>n−1</sup>, L ≥ 1, A<sub>0</sub> > 0, 0 < ρ ≤ 1 let
```math
\theta(c)=\{(\xi,\eta)\in𝐑^{n-1}\times𝐑:\ |\xi-c|\le L\rho,\ |\eta-|\xi|^2|\le A_0\rho^2\}.
```

**Theorem 1.** Let n ≥ 3, $`2\le p<\frac{2(n-1)}{n-2}`$, L ≥ 1, A<sub>0</sub> > 0. There is a constant C = C(n,p,L,A<sub>0</sub>) such that for all 0 < ρ ≤ 1, all finite ρ-separated sets Θ ⊂ [0,1]<sup>n−1</sup> and all Schwartz functions f<sub>c</sub> on 𝐑<sup>n</sup> with
supp f̂<sub>c</sub> ⊂ θ(c),
```math
\Big\|\sum_{c\in\Theta}f_c\Big\|_{L^p(𝐑^n)}\le C\Big(\sum_{c\in\Theta}\|f_c\|_{L^p(𝐑^n)}^2\Big)^{1/2}.
```

With ρ = δ<sup>1/2</sup> this is inequality (3) of Bourgain and Demeter (arXiv:1403.5335v3) for the paraboloid in 𝐑<sup>n</sup> with a constant in place of C<sub>ε</sub> δ<sup>−ε</sup>. For the subcritical range $`2\le p<\frac{2(n+1)}{n-1}`$ they write (Section 1): "It is reasonable to hope that in the subcritical regime (3) one may be able to replace δ<sup>−ϵ</sup> by a constant C<sub>p,n</sub> independent of δ. This is indeed known when n = 2 and p ≤ 4, but seems to be in general an extremely difficult question." [editor, A 11] For n = 3 the two exponents
$`\frac{2(n-1)}{n-2}`$ and $`\frac{2(n+1)}{n-1}`$ are both equal to 4, so Theorem 1 covers the whole range. For n = 4 it covers p < 3 (the critical exponent is 10/3), for n = 5 it covers p < 8/3 (critical: 3). In all dimensions $`\frac{2n}{n-1}<\frac{2(n-1)}{n-2}`$. So Theorem 1 goes beyond the range $`2\le p\le\frac{2n}{n-1}`$, in which (3) follows, with the loss, from the multilinear
restriction theorem and the Bourgain-Guth method (Bourgain; see the introduction of the paper of Bourgain and Demeter).

*From Theorem 1 to (3).* There f<sub>θ</sub> is the Fourier restriction of f to $`\theta=\{(\xi,\eta):\xi\in C_\theta,\ |\eta-|\xi|^2|\le2\delta\}`$, where C<sub>θ</sub> runs over the cubes of side ρ = δ<sup>1/2</sup> with centres in $`\frac\rho2𝐙^{n-1}\cap[-\frac12,\frac12]^{n-1}`$, and f̂ is supported in the union of the θ. Let N′ = ⌊1/ρ⌋. The
cubes whose centres have all coordinates in $`\frac\rho2(N'+2𝐙)`$ tile the union of all C<sub>θ</sub>, because in one variable the intervals of length ρ with centres $`\frac\rho2j`$, |j| ≤ N′, have the union $`[-\frac\rho2(N'+1),\frac\rho2(N'+1)]`$, which is tiled by those with j ≡ N′ mod 2. So f is the sum of the f<sub>θ</sub> over this subfamily, whose centres
are ρ-separated. We may assume that f<sub>θ</sub> ∈ L<sup>p</sup>; then f<sub>θ</sub> is bounded together with all its derivatives. Let φ be a Schwartz function with φ(0) = 1 and φ̂ ∈ C<sub>c</sub><sup>∞</sup>. For small ϵ > 0 the functions φ(ϵx)f<sub>θ</sub>(x) are Schwartz functions with spectrum in
$`\{|\xi-c|\le\sqrt n\rho,\ |\eta-|\xi|^2|\le3\rho^2\}`$, c the centre of C<sub>θ</sub>. The map $`(\xi,\eta)\mapsto(\xi+h,\eta+2h\cdot\xi+|h|^2)`$, h = (½,…,½), preserves η−|ξ|<sup>2</sup> and moves the centres into [0,1]<sup>n−1</sup>. Apply Theorem 1 with L = √n, A<sub>0</sub> = 3 and let ϵ → 0 (Fatou's lemma).

**Conventions.** From now on n ≥ 3, $`2<p<\frac{2(n-1)}{n-2}`$, q = p/2, q′ = q/(q−1). (For p = 2 Theorem 1 is trivial, since every point lies in O<sub>L</sub>(1) caps.) So
```math
1< q<\frac{n-1}{n-2}\le2,\qquad (r-1)\frac qr<1\quad(1\le r\le n-1).\qquad(1.1)
```
Hilbert spaces are separable and of the form L<sup>2</sup>(Ω); |·| is the norm of the Hilbert space, ω the variable of Ω. "Component" means the scalar function x ↦ f(x)(ω) for fixed ω; a(D) is the Fourier multiplier with symbol a(z), and symbols may depend
on ω. All dependence on ω is measurable. P<sub>t</sub> = e<sup>tΔ</sup> is the heat semigroup of 𝐑<sup>n</sup>, with kernel $`p_t(y)=(4\pi t)^{-n/2}e^{-|y|^2/4t}`$. e<sub>1</sub>, …, e<sub>n</sub> is the standard basis. C, c > 0 denote constants depending on n, p only, unless something else is said.

## 2. Reduction to systems of transversal waves

### 2.1 The restricted inequality

Let Λ = Λ(n,p,L,A<sub>0</sub>) ≥ 1 be a constant which is chosen at the end. $`K=K(\rho)=K_{n,p,L,A_0}(\rho)`$ is the smallest number such that
```math
\int_{𝐑^n}\Big|\sum_{c\in\Theta}f_c\Big|^p\le K\,m^{q-1}E,\qquad m=\sum_c\|f_c\|_{L^\infty}^2,\quad E=\sum_c\|f_c\|_{L^2}^2 ,\qquad(2.1)
```
for all Hilbert spaces, all finite Λρ-separated Θ ⊂ [0,1]<sup>n−1</sup> and all f<sub>c</sub> ∈ L<sup>2</sup>∩L<sup>∞</sup> with values in the Hilbert space and supp f̂<sub>c</sub> ⊂ θ(c). By Cauchy-Schwarz K(ρ) ≤ (max<sub>Θ</sub> #Θ)<sup>q</sup> < ∞.

**Lemma 2.1.** If sup<sub>0\<ρ≤1</sub> K(ρ) < ∞ for every $`p\in(2,\frac{2(n-1)}{n-2})`$ and all L, A<sub>0</sub>, then Theorem 1 holds.

*Proof.* Let $`2<p<p_0<\frac{2(n-1)}{n-2}`$ and let $`\Lambda=\Lambda(n,p_0,2L,2A_0)`$. Split Θ into O(Λ<sup>n−1</sup>) sets which are Λρ-separated; it is enough to treat one of them. Let a<sub>c</sub> > 0, ∑a<sub>c</sub><sup>2</sup> = 1. Let P<sub>c</sub> be a smooth Fourier
projection equal to 1 on θ(c), with symbol supported in the cap with 2L, 2A<sub>0</sub>; in the coordinates (ξ−c)/ρ, $`(\eta-|c|^2-2c\cdot(\xi-c))/\rho^2`$ the caps are one fixed set, so the kernels of P<sub>c</sub> are bounded in L<sup>1</sup>. Consider $`Tu=\sum_ca_cP_cu_c`$ on functions on Θ×𝐑<sup>n</sup>
with the measure ν = a<sub>c</sub><sup>2</sup> dx. If |u| ≤ 1<sub>A</sub>, then (2.1) for p<sub>0</sub>, 2L, 2A<sub>0</sub>, with m ≤ C ∑a<sub>c</sub><sup>2</sup> = C and E ≤ Cν(A), gives $`\|Tu\|_{p_0}\le C\nu(A)^{1/p_0}`$. Also $`\|Tu\|_2\le C\|u\|_{L^2(\nu)}`$. By interpolation $`\|Tu\|_p\le C\|u\|_{L^p(\nu)}`$ with C independent of
(a<sub>c</sub>). Take a<sub>c</sub> = ‖f<sub>c</sub>‖<sub>p</sub>/A, A<sup>2</sup> = ∑‖f<sub>c</sub>‖<sub>p</sub><sup>2</sup> (drop the c with f<sub>c</sub> = 0) and u<sub>c</sub> = f<sub>c</sub>/a<sub>c</sub>: $`\|\sum f_c\|_p^p\le C\sum a_c^{2-p}\|f_c\|_p^p=CA^p`$. □

### 2.2 Waves

Fix 0 < s ≤ κ ≤ 1, 0 < ε, λ ≤ 1, a symmetric n×n matrix B, an index i ∈ {1,…,n} and 0 < C<sub>i</sub> ≤ 1. A **wave of index i** is a finite sum $`F=\sum_{\theta\in\Theta_F}f_\theta`$, Θ<sub>F</sub> ⊂ Θ, $`f_\theta\in L^2\cap L^\infty(𝐑^n;L^2(\Omega))`$, together
with γ<sup>ω</sup> ∈ 𝐑<sup>n</sup>, c<sup>ω</sup> ∈ 𝐑, such that with
```math
g^\omega(z)=Bz+\gamma^\omega,\qquad w^\omega(z)=z_i/C_i+2\gamma^\omega\cdot z+z^TBz+c^\omega\qquad(z\in𝐑^n)
```
and with θ<sup>ω</sup> the Fourier support of the component f<sub>θ</sub>(·)(ω):

* (W1) |g<sup>ω</sup>(z)| ≤ κ, |w<sup>ω</sup>(z)| ≤ εs<sup>2</sup>, |z−z′| ≤ κ for z, z′ ∈ ⋃<sub>θ</sub> θ<sup>ω</sup>;
* (W2) for each θ there is a *label* g<sub>θ</sub> ∈ 𝐑<sup>n</sup> with |g<sup>ω</sup>(z)−g<sub>θ</sub>| ≤ λs for all ω and z ∈ θ<sup>ω</sup>;
* (W3) |z−z′| ≥ s dist(θ,θ′) for θ ≠ θ′, z ∈ θ<sup>ω</sup>, z′ ∈ θ′<sup>ω</sup>, where $`\mathrm{dist}(\theta,\theta')=|c_\theta-c_{\theta'}|/(\Lambda\rho)\ge1`$;
* (W4) there are an invertible linear T and ζ<sup>ω</sup> ∈ 𝐑<sup>n</sup> with Tθ<sup>ω</sup>+ζ<sup>ω</sup> ⊂ θ(c<sub>θ</sub>).

For z, z′ ∈ 𝐑<sup>n</sup> and fixed ω, writing g = g<sup>ω</sup>(z), g′ = g<sup>ω</sup>(z′) etc., the definitions give the *exact* identities
```math
g-g'=B(z-z'),\qquad \big(e_i+C_i(g+g')\big)\cdot(z-z')=C_i(w-w').\qquad(2.2)
```
(w<sup>ω</sup> is the quadratic polynomial with gradient e<sub>i</sub>/C<sub>i</sub>+2g<sup>ω</sup>(z).) Since the c<sub>θ</sub> are Λρ-separated points of 𝐑<sup>n−1</sup>, $`\#\{\theta':\mathrm{dist}(\theta,\theta')\le x\}\le Cx^{n-1}`$ for x ≥ 1.

*Norms.* For f with components as above let f̃(x,v) have the components $`\int\hat f^\omega(z)e(z\cdot x+v\,w^\omega(z)/(\varepsilon s^2))\,dz`$, and put
```math
\|f\|_*=\sup_{x,v}(1+|v|)^{-n}|\tilde f(x,v)|\ \ge\|f\|_\infty,\qquad m(F)=\sum_\theta\|f_\theta\|_*^2,\qquad E(F)=\sum_\theta\|f_\theta\|_2^2=\int|F|^2 .
```
We call m the mass and E the energy. They are finite, because by (W1) the spectrum of each component lies in a ball of radius κ. The last equality holds because for fixed ω the sets θ<sup>ω</sup> are disjoint.

**Lemma 2.2.** (a) If ‖(a<sup>ω</sup>)<sup>∨</sup>‖ ≤ k (total variation of a measure) for all ω, and |(a<sup>ω</sup>)<sup>∨</sup>| is dominated by a fixed measure of total mass k, then ‖a(D)f‖<sub>\*</sub> ≤ k‖f‖<sub>\*</sub> and ‖a(D)f‖<sub>2</sub> ≤ k‖f‖<sub>2</sub>.
(b) The same holds for a<sup>ω</sup>(z) = A(g<sup>ω</sup>(z)), if A<sup>∨</sup> is a finite measure on 𝐑<sup>n</sup>, with k its total variation; and for $`a^\omega(z)=A(w^\omega(z)/(\varepsilon s^2))`$, A ∈ 𝒮(𝐑), with $`k=\int|A^\vee(v)|(1+|v|)^ndv`$.
(c) Let $`\varphi^{\omega}_a(z)=\varphi^{\omega,a}(z/b-a)`$, a ∈ 𝐙<sup>n</sup>, b > 0, with φ<sup>ω,a</sup> in a bounded subset of C<sub>c</sub><sup>∞</sup> of a fixed ball. Then for bounded G and every M
```math
\sum_a|\varphi_a(D)G(x)|^2\le C_M\int b^n(1+b|y|)^{-M}|G(x-y)|^2dy .
```

*Proof.* (a) is Minkowski's inequality. (b) A(Bz+γ) acts by $`\int A^\vee(dy)\,e(-\gamma^\omega\cdot y)f(x-By)`$ up to signs, and the phase is unimodular; a function of w/(εs<sup>2</sup>) is a convolution in v, and $`1+|v-v'|\le(1+|v|)(1+|v'|)`$. (c) If φ<sup>ω,a</sup> = φ does not depend on
a, the numbers φ<sub>a</sub>(D)G(x) are, up to phases, the Fourier coefficients of the periodisation of y ↦ φ̌(y)G(x−y/b); use Parseval and Cauchy-Schwarz. In general expand φ<sup>ω,a</sup> in a Fourier series on a larger cube, times a fixed cutoff; the coefficients decay rapidly, and
the k-th exponential is a translation of x by O(|k|/b). □

By (W4), a linear change of variables and multiplication of the components by the characters e(ζ<sup>ω</sup>·x) (which does not change |·|),
```math
\int|F|^p\le K\,m(F)^{q-1}E(F)\qquad\text{for every wave }F.\qquad(2.3)
```

If F is a wave, then so are ∑<sub>θ</sub> a<sub>θ</sub> f<sub>θ</sub>, |a<sub>θ</sub>| ≤ 1, in particular the partial sums $`F_{\Theta'}=\sum_{\theta\in\Theta'}f_\theta`$; and the functions (a<sub>ν</sub>(D)F)<sub>ν</sub> with values in ℓ<sup>2</sup>(ν)⊗L<sup>2</sup>(Ω), if
$`\sum_\nu(\|a_\nu(D)f_\theta\|_*^2+\|a_\nu(D)f_\theta\|_2^2)<\infty`$. The labels, s, B, C<sub>i</sub>, T do not change. (The new variable ν is a part of ω.)

### 2.3 Systems of rank r

**Definition.** Let 1 ≤ r ≤ n and b ∈ (0,1]. A *system of rank r* with the constant b and the tolerances (κ,ε,λ) consists of waves F<sub>1</sub>, …, F<sub>r</sub>, F<sub>i</sub> of index i, with the same Θ, s ≤ κ, B, T (the $`\Omega_i,\Theta_{F_i},\gamma_i^\omega,c_i^\omega,\zeta_i^\omega`$ and the labels g<sub>θ</sub> = g<sub>i,θ</sub> may differ) [editor, B 1], which satisfy
(W1)-(W4) with these tolerances, such that with
```math
𝐯=(C_1,\dots,C_r,0,\dots,0)\in𝐑^n,\qquad V=\mathrm{span}(e_{r+1},\dots,e_n):
```

* (S1) C<sub>i</sub> = 1 for at least min(r,2) indices i ≤ r;
* (S2) B𝐯 = 0, Be<sub>ι</sub> = e<sub>ι</sub> for ι > r, and $`b|x|^2\le x^TBx\le b^{-1}|x|^2`$ for all x⊥𝐯;
* (S3) γ<sub>i</sub><sup>ω</sup> ⊥𝐯 and g<sub>i,θ</sub> ⊥𝐯 for all i, ω, θ [editor, B 1]. (So g<sub>i</sub><sup>ω</sup>(z)⊥𝐯 for all z ∈ 𝐑<sup>n</sup>.)

So B ≥ 0, ‖B‖ ≤ b<sup>−1</sup>, and the kernel of B is 𝐑𝐯; 1 ≤ |𝐯| ≤ √n. M<sub>r</sub>(κ,ε,λ) is the supremum of $`\int\prod_{i\le r}|F_i|^{p/r}dx\big/\sum_{i\le r}E(F_i)`$ over these systems with m(F<sub>i</sub>) ≤ 1, for the constants b = b<sub>r</sub> which are fixed in Section 6 (they
depend on n, p only). By Hoelder's inequality and (2.3) M<sub>r</sub> ≤ K < ∞.

**Proposition 2.3** (recursion). There are $`1=b_1\ge b_2\ge\dots\ge b_n>0`$, depending on n, p only, with the following properties.

(a) For all κ, ε, λ ∈ (0,1] there is $`\Lambda_0(n,p,L,A_0,\kappa,\varepsilon,\lambda)`$ such that K ≤ CM<sub>1</sub>(κ,ε,λ) if Λ ≥ Λ<sub>0</sub> and Λρ ≤ 1.

(b) Let 1 ≤ r < n. For all κ′, ε′, λ′ ∈ (0,1] there are κ, ε, λ ∈ (0,1] such that for every τ ∈ (0,1]
```math
M_r(\kappa,\varepsilon,\lambda)\le C_\tau+\tau K+C_\tau M_{r+1}(\kappa',\varepsilon',\lambda').
```
Here κ, ε, λ depend on n, p, κ′, ε′, λ′ only, and C<sub>τ</sub> on n, p, κ′, ε′, λ′, τ only.

**Theorem 2.4** (top rank). There are κ, ε, λ ∈ (0,1], depending on n, p only, such that M<sub>n</sub>(κ,ε,λ) ≤ C<sub>τ</sub>+τK for every τ ∈ (0,1], with C<sub>τ</sub> depending on n, p, τ only.

*Proof of Theorem 1 from 2.1, 2.3, 2.4.* Take the tolerances of rank n from Theorem 2.4, then those of the ranks n−1, …, 1 from Proposition 2.3(b), and Λ = Λ<sub>0</sub> from (a). All of them depend on n, p, L, A<sub>0</sub> only. If Λρ > 1, then #Θ ≤ C<sub>Λ</sub> and K(ρ) ≤ C. Otherwise we combine the
n+1 inequalities, choosing the numbers τ successively so small that the total coefficient of K on the right side is at most ½: K ≤ C+½K. As K < ∞, K ≤ 2C. Now apply Lemma 2.1. □

The rest of the paper is the proof of Proposition 2.3 (Section 6) and of Theorem 2.4 (Section 7).

**Lemma 2.5.** Consider a system of rank r with the constant b.

(a) If x⊥𝐯, i ≤ r, then $`C_i|x_i|\le\sum_{j\ne i}|x_j|`$.

(b) Let z, z′ ∈ 𝐑<sup>n</sup> and let g, g′, w, w′ be the values for a component of F<sub>i</sub>; suppose |g|, |g′| ≤ 1. Then $`|z-z'|\le C\big(|w-w'|+C_i^{-1}b^{-1}|g-g'|\big)`$.

(c) Let κ<sub>1</sub> = b<sup>2</sup>/16. If r ≥ 2, l ∈ {1,…,n} and $`|D-e_l|,|D'-e_l|\le\kappa_1`$, then D·BD′ ≥ b/4. For all D ∈ 𝐑<sup>n</sup>, D·BD ≥ |D<sub>V</sub>|<sup>2</sup>, where D<sub>V</sub> is the component of D in V.

*Proof.* (a) is ∑<sub>j</sub> C<sub>j</sub> x<sub>j</sub> = 0 with C<sub>j</sub> ≤ 1 (and no terms for j > r). (b) Write z−z′ = y+τ𝐯/|𝐯|, y⊥𝐯. Then |g−g′| = |By| ≥ b|y|. Since g, g′⊥𝐯 and e<sub>i</sub>·𝐯 = C<sub>i</sub>, (2.2) reads
$`\tau C_i/|𝐯|+(e_i+C_i(g+g'))\cdot y=C_i(w-w')`$, so $`|\tau|\le\sqrt n\,(|w-w'|+3C_i^{-1}|y|)`$. (c) For l > r we have e<sub>l</sub>·Be<sub>l</sub> = 1. Let l ≤ r. By (S1) there is l′ ≠ l with C<sub>l′</sub> = 1, so $`(e_l\cdot𝐯)^2/|𝐯|^2\le C_l^2/(C_l^2+1)\le\frac12`$, the component of e<sub>l</sub> orthogonal to 𝐯 has
length ≥ 2<sup>−1/2</sup>, and e<sub>l</sub>·Be<sub>l</sub> ≥ b/2. Changing e<sub>l</sub> to D, D′ changes the form by at most $`b^{-1}(2\kappa_1+\kappa_1^2)\le b/4`$. The last statement holds since B is the direct sum of a non-negative form on span(e<sub>1</sub>,..,e<sub>r</sub>) and the identity on V. □

## 3. Tools

### 3.1 The heat kernel

For f ≥ 0 and t > 0:

* (H1) $`P_{t'}f\ge(t/t')^{n/2}P_tf`$ for t′ ≥ t;
* (H2) $`P_{t'}f(x+y)\ge c\,(t/t')^{n/2}P_tf(x)`$ for t′ ≥ 2t, $`|y|\le4\sqrt{t'}`$;
* (H3) $`t|\nabla\log P_tf|^2\le2\log\big(2^{n/2}P_{2t}f/P_tf\big)`$;
* (H4) $`|\nabla p_t|\le Ct^{-1/2}p_{2t}`$.

(H1), (H4) are obvious. (H2): $`|x+y-z|^2\le2|x-z|^2+2|y|^2`$, so $`p_{t'}(x+y-z)\ge(4\pi t')^{-n/2}e^{-8}e^{-|x-z|^2/2t'}`$, and 2t′ ≥ 4t. (H3): for the probability measure proportional to p<sub>t</sub>(x−z)f(z)dz one has $`|\nabla\log P_tf|^2\le𝐄|x-z|^2/(4t^2)`$ and
$`P_{2t}f/P_tf=2^{-n/2}𝐄\,e^{|x-z|^2/(8t)}\ge2^{-n/2}e^{𝐄|x-z|^2/(8t)}`$ by Jensen's inequality.

For R > 0 and a number H ≥ n+10 put $`W_R(y)=R^n(1+R|y|)^{-H}`$. Splitting into |y| ∼ 2<sup>k</sup>/R we get
```math
W_R*f\le C_H\sum_{k\ge0}2^{-(H-n)k}P_{4^kR^{-2}}f\qquad(f\ge0).\qquad(3.1)
```
H is chosen in 6.2 (for the recursion) and in 7.1 (for the top rank), depending on n, p only. Let J be a function with $`c(1+|y|)^{-H}\le J(y)\le C(1+|y|)^{-H}`$ whose Fourier transform has compact support (for example $`J=(1+|\cdot|^2)^{-H/2}*|\check\eta|^2`$ with 0 ≠ η ∈ C<sub>c</sub><sup>∞</sup>), and $`J_t(y)=t^{-n/2}J(y/\sqrt t)`$. So J<sub>t</sub> ≥ c p<sub>t</sub> and J<sub>t</sub> ≈ W<sub>R</sub> for t = R<sup>−2</sup>. ℳf denotes the Hardy-Littlewood maximal function of |f|; sup<sub>t</sub> P<sub>t</sub>|f| ≤ Cℳf.

### 3.2 Sums of caloric functions

Let u<sub>1</sub>, …, u<sub>N</sub> ≥ 0 be bounded and integrable functions on 𝐑<sup>n</sup>, u<sub>j</sub> ≢ 0, f<sub>j</sub> = P<sub>t</sub> u<sub>j</sub>, S = ∑<sub>j</sub> f<sub>j</sub>, S<sub>0</sub> = ∑<sub>j</sub> u<sub>j</sub>.

**Lemma 3.1.** Let 1 < 𝗊 ≤ 2 and 0 < γ < 1. Then for each j
```math
\int_0^\infty\!\!\int S^{𝗊}(f_j/S)^\gamma|\nabla\log f_j|^2dx\,dt\le C_{𝗊,\gamma}\int S_0^{𝗊}.
```

*Proof.* If 𝖦(X,Z) is smooth on 0 < X ≤ Z, then $`(\partial_t-\Delta)𝖦(f_j,S)=-\sum_{m}\,\mathrm{Hess}\,𝖦(\partial_mf_j,\partial_mS)`$. Take $`𝖦=C_\gamma Z^{𝗊}-X^\gamma Z^{𝗊-\gamma}`$, 0 ≤ 𝖦 ≤ C<sub>γ</sub> Z<sup>𝗊</sup>. With u = dX/X, v = dZ/Z, δ = 𝗊−γ,
```math
\mathrm{Hess}\,𝖦=C_\gamma𝗊(𝗊-1)Z^{𝗊}v^2+X^\gamma Z^{𝗊-\gamma}\big[\gamma u^2+\delta v^2-(\gamma u+\delta v)^2\big]\ge\tfrac12\gamma(1-\gamma)X^\gamma Z^{𝗊-\gamma}u^2
```
for large C<sub>γ</sub>, since $`[\dots]\ge\frac12\gamma(1-\gamma)u^2-Cv^2`$ and X<sup>γ</sup> Z<sup>𝗊−γ</sup> ≤ Z<sup>𝗊</sup>. Integrate over 𝐑<sup>n</sup>×(t<sub>1</sub>,t<sub>2</sub>). The integration by parts is justified with a cutoff χ(x/ϱ): the error is at most $`C\varrho^{-2}(t_2-t_1)\int S(t_1)^{𝗊}`$, and
ϱ → ∞; then let t<sub>1</sub> → 0, t<sub>2</sub> → ∞. □

### 3.3 A hitting lemma

**Lemma 3.2.** Let 0 < t<sub>−</sub> < t<sub>\*</sub> and let Ψ ≥ 0 be a smooth function on [t<sub>−</sub>,t<sub>\*</sub>]×𝐑<sup>n</sup> with sup<sub>t</sub> ∫Ψ(t,x)dx < ∞ and (∂<sub>t</sub>−Δ)Ψ ≥ −𝖤, 𝖤 ≥ 0 measurable. Let B<sub>1</sub>, B<sub>2</sub>, … be disjoint balls whose radii ρ<sub>l</sub> belong to {2<sup>ν</sup> ρ<sub>0</sub>: ν ∈ 𝐙} for some ρ<sub>0</sub> > 0, let
$`\tau_l=8\rho_l^2\in[t_-,t_*]`$ and suppose Ψ(τ<sub>l</sub>,·) ≥ ψ<sub>0</sub> on B<sub>l</sub>. Then
```math
\psi_0\sum_l|B_l|\le C\Big(\int\Psi(t_*,x)\,dx+\int_{t_-}^{t_*}\!\!\int𝖤\,dx\,dt\Big).
```

*Proof.* We may assume that there are finitely many balls and that ∬𝖤 < ∞. Let τ<sup>(1)</sup> > τ<sup>(2)</sup> > … be the different values of τ<sub>l</sub>. We let t decrease from t<sub>\*</sub>, start with the density 𝗐 = 1, let it move by the heat flow, and at each time τ<sup>(ν)</sup> we remove the mass
which lies in the balls with τ<sub>l</sub> = τ<sup>(ν)</sup>. So 𝗐(t<sub>\*</sub>) = 1, between two removal times $`𝗐(t_1)=P_{t_2-t_1}𝗐(t_2^-)`$ for t<sub>1</sub> < t<sub>2</sub>, and $`𝗐(\tau_l^-)=𝗐(\tau_l)1_{(\bigcup B)^c}`$, the union over the balls with this time; 0 ≤ 𝗐 ≤ 1. Between two removal times
∂<sub>t</sub> 𝗐 = −Δ𝗐 and $`|\nabla𝗐(t)|\le C(t_2-t)^{-1/2}`$. With a cutoff χ<sub>ϱ</sub> = χ(x/ϱ),
```math
\frac d{dt}\int𝗐\Psi\chi_\varrho\ge-\int𝗐\,𝖤\,\chi_\varrho+\int\Psi\big(2\nabla𝗐\cdot\nabla\chi_\varrho+𝗐\Delta\chi_\varrho\big),
```
and the last integral tends to 0 in L<sup>1</sup>(dt) as ϱ → ∞. Hence $`\int𝗐(t_1)\Psi(t_1)\le\int𝗐(t_2^-)\Psi(t_2)+\int_{t_1}^{t_2}\!\int𝗐\,𝖤\,dx\,dt`$. At a removal time
$`\int𝗐(\tau^-)\Psi(\tau)\le\int𝗐(\tau)\Psi(\tau)-\psi_0\cdot(\text{removed mass})`$. Adding up, $`\psi_0Q\le\int\Psi(t_*)+\iint𝖤`$, where Q is the total removed mass.

Let $`k_l=𝗐(\tau_l)1_{B_l}`$ be the density removed at B<sub>l</sub>, so ∑<sub>l</sub> ∫k<sub>l</sub> = Q. Since the constant 1 is invariant under the heat flow, just before the removal at time τ<sub>l</sub> we have $`1=𝗐(\tau_l)+\sum_{m:\tau_m>\tau_l}P_{\tau_m-\tau_l}k_m`$. Integrate over B<sub>l</sub> and sum:
```math
\sum_l|B_l|=Q+\sum_m\sum_{l:\tau_l<\tau_m}\int_{B_l}P_{\tau_m-\tau_l}k_m .
```
If τ<sub>l</sub> < τ<sub>m</sub> then ρ<sub>l</sub> ≤ ρ<sub>m</sub>/2, so $`\frac34\tau_m\le\tau_m-\tau_l\le\tau_m`$ and $`p_{\tau_m-\tau_l}\le(4/3)^{n/2}p_{\tau_m}`$. As the B<sub>l</sub> are disjoint, the sum over l is at most $`(4/3)^{n/2}\int P_{\tau_m}k_m=(4/3)^{n/2}\int k_m`$. So $`\sum|B_l|\le(1+(4/3)^{n/2})Q`$. □

### 3.4 A local inequality

**Lemma 3.3.** Let τ > 0, let A be a symmetric matrix with a<sub>0</sub> ≤ A ≤ a<sub>0</sub><sup>−1</sup>, 𝒜 = ∇·A∇, let v<sub>1</sub>, …, v<sub>M</sub> ≥ 0 be bounded solutions of ∂<sub>σ</sub> v = 𝒜v in [0,τ]×𝐑<sup>n</sup> with continuous initial values, positive for σ > 0, let 0 < 𝗉<sub>j</sub> ≤ C<sub>0</sub> and let
N<sub>1</sub>, …, N<sub>M</sub> be linear subspaces of 𝐑<sup>n</sup>, π<sub>j</sub> the orthogonal projection onto N<sub>j</sub>. Suppose:

(i) for each j and each vector d of an orthonormal basis of N<sub>j</sub> there are bounded solutions h<sub>0</sub>, …, h<sub>n</sub> of the same equation, continuous up to σ = 0, with |h<sub>ℓ</sub>| ≤ C<sub>0</sub>v<sub>j</sub> and $`d\cdot\nabla v_j=\mu\sum_{\ell=1}^n\partial_\ell h_\ell+\tau^{-1/2}h_0`$;

(ii) $`\sum_j𝗉_j\,\xi_j\cdot A\xi_j-\big(\sum_j𝗉_j\xi_j\big)\cdot A\big(\sum_j𝗉_j\xi_j\big)\ge c_0\sum_j|\xi_j|^2-C_0\sum_j|\pi_j\xi_j|^2`$ for all ξ<sub>1</sub>, …, ξ<sub>M</sub> ∈ 𝐑<sup>n</sup>.

If $`\mu\le\mu_0(a_0,c_0,C_0,M,n)`$, then for every x ∈ 𝐑<sup>n</sup>
```math
e^{\tau𝒜}\Big(\prod_jv_j(0)^{𝗉_j}\Big)(x)\le C\prod_jv_j(\tau,x)^{𝗉_j},\qquad C=C(a_0,c_0,C_0,M,n).
```

*Proof.* Let X<sub>j</sub> = ∇ log v<sub>j</sub>, Y = ∑𝗉<sub>j</sub> X<sub>j</sub>, 𝖵 = ∏v<sub>j</sub><sup>𝗉<sub>j</sub></sup>, let φ run over the finitely many quotients h<sub>ℓ</sub>/v<sub>j</sub> of (i), and Ψ = 𝖵(1 − η ∑φ<sup>2</sup>) with η so small that ½𝖵 ≤ Ψ ≤ 𝖵. We have
```math
(\partial_\sigma-𝒜)𝖵=𝖵\Big[\sum𝗉_jX_j\cdot AX_j-Y\cdot AY\Big],\qquad(\partial_\sigma-𝒜)\varphi=2X_j\cdot A\nabla\varphi\quad(\varphi=h_\ell/v_j),
```
hence $`(\partial_\sigma-𝒜)\varphi^2=4\varphi X_j\cdot A\nabla\varphi-2\nabla\varphi\cdot A\nabla\varphi`$, and, since ∇𝖵 = 𝖵Y and |φ| ≤ C<sub>0</sub>,
```math
(\partial_\sigma-𝒜)\Psi\ge𝖵\Big[\tfrac12c_0\sum|X_j|^2-C_0\sum|\pi_jX_j|^2+\eta a_0\sum|\nabla\varphi|^2-C\eta\sum|X_j|^2\Big].
```
By (i), $`d\cdot X_j=\mu\sum_\ell(\partial_\ell\varphi_\ell+\varphi_\ell X_{j\ell})+\tau^{-1/2}\varphi_0`$, so $`|\pi_jX_j|^2\le C\mu^2(\sum|\nabla\varphi|^2+|X_j|^2)+C\tau^{-1}`$. Choose η and then μ<sub>0</sub> small. Then $`(\partial_\sigma-𝒜)\Psi\ge-C\tau^{-1}𝖵\ge-2C\tau^{-1}\Psi`$. Hence
$`\sigma\mapsto e^{2C\sigma/\tau}e^{(\tau-\sigma)𝒜}\Psi(\sigma)(x)`$ is non-decreasing on (0,τ). (Differentiate $`\int k_{\tau-\sigma}(x-y)\Psi(\sigma,y)\chi(y/\varrho)dy`$, k the kernel of e<sup>·𝒜</sup>; Ψ is bounded, and the terms with derivatives of χ tend to 0 for
ϱ → ∞.) As σ → τ it tends to $`e^{2C}\Psi(\tau,x)\le C𝖵(\tau,x)`$; as σ → 0, Fatou's lemma and Ψ ≥ ½𝖵 give the lower bound ½e<sup>τ𝒜</sup>(𝖵(0))(x). □

### 3.5 Enriched waves

Let μ ∈ (0,1) and let F be a wave of index i with tolerance κ ≤ c<sub>1</sub>μ, where c<sub>1</sub> is a small constant depending on n only. Let $`\beta(v)=c(1+v^2)^{-n-1}`$ be a probability density on 𝐑. U = U(F) = U(F; μ) is the function with the components
```math
\prod_{\ell\in W}\frac{g_\ell(D)}{\mu}\;e\Big(\frac{v\,w(D)}{\varepsilon s^2}\Big)F,\qquad W\text{ a finite word in }\{1,\dots,n\},\ v\in𝐑,
```
and |U|<sup>2</sup> is the sum over W and the integral against β(v)dv. By Lemma 2.2(b), applied with a cutoff of g, each letter g<sub>ℓ</sub>(D)/μ has norm $`\le\frac1{4\sqrt n}`$, and $`\|e(vw(D)/(\varepsilon s^2))f\|_*\le(1+|v|)^n\|f\|_*`$. So U is a wave with the same labels, U = ∑<sub>θ</sub> u<sub>θ</sub> with
$`\|u_\theta\|_*^2\le C\|f_\theta\|_*^2`$, E(U) ≤ CE(F). F ↦ U(F) is linear and commutes with the formation of partial sums. For P: 𝐑 → Hilbert space with spectrum in [−1,1],
```math
|P(0)|^2\le C\int|P|^2\beta,\qquad\int|P(v+h)|^2\beta(v)dv\le C(1+|h|)^{2n+2}\int|P|^2\beta .\qquad(3.2)
```
Hence |F|<sup>2</sup> ≤ C|U|<sup>2</sup>.

**Lemma 3.4.** u = |U|<sup>2</sup> satisfies $`\partial_iu=\mu\sum_{\ell=1}^n\partial_\ell H_\ell+s^2J`$ with |H<sub>ℓ</sub>| ≤ 2u and |J| ≤ Cu.

*Proof.* Write U = (U<sub>W,v</sub>). On the frequency side $`\partial_i\langle U_{W,v},U_{W,v}\rangle`$ has the factor 2πi(z<sub>i</sub>−z<sub>i</sub>′), and by (2.2) $`z_i-z_i'=-C_i(g+g')\cdot(z-z')+C_i(w-w')`$. Hence
```math
\partial_iu=-2C_i\mu\sum_\ell\partial_\ell\,\mathrm{Re}\,\sum_W\int\langle U_{\ell W,v},U_{W,v}\rangle\beta(v)dv+C_i\varepsilon s^2\sum_W\int\partial_v\langle U_{W,v},U_{W,v}\rangle\,\beta(v)dv .
```
$`\sum_W|U_{\ell W,v}|^2\le\sum_W|U_{W,v}|^2`$; in the last term integrate by parts in v and use |β′| ≤ Cβ. □

**Lemma 3.5.** Let F be a wave with m(F) ≤ 1 and spectra in a ball of radius κ ≤ 1. (a) $`|F(x)|^2\le C\,W_1*|F|^2(x)`$. (b) For 0 < ϑ ≤ 1 and t ≥ ϑs<sup>−2</sup>, ‖P<sub>t</sub>|F|<sup>2</sup>‖<sub>∞</sub> ≤ C<sub>ϑ</sub>.

*Proof.* (a) For fixed ω the function F<sup>ω</sup> is, up to a character, reproduced by a fixed Schwartz kernel; use Cauchy-Schwarz and sum over ω. (b) $`|F|^2=\sum_{\theta,\theta'}\langle f_\theta,f_{\theta'}\rangle`$, and for θ ≠ θ′ the spectrum of ⟨f<sub>θ</sub>,f<sub>θ′</sub>⟩ lies in
{|ζ| ≥ s dist(θ,θ′)} by (W3). P<sub>t</sub> acts on functions with spectrum in {|ζ| ≥ x} with norm ≤ Ce<sup>−ctx<sup>2</sup></sup> on L<sup>∞</sup>. So $`\|P_t|F|^2\|_\infty\le C\sum_{\theta,\theta'}e^{-c\vartheta\,\mathrm{dist}(\theta,\theta')^2}\|f_\theta\|_\infty\|f_{\theta'}\|_\infty\le C_\vartheta m(F)`$, by the packing
bound after (2.2) and Schur's test (dist(θ,θ) := 0). □

### 3.6 Linear algebra

**Lemma 3.6.** Let 𝗉<sub>1</sub>, …, 𝗉<sub>M</sub> > 0 and let 𝒦 be a compact set of M-tuples (E<sub>1</sub>,…,E<sub>M</sub>) of linear subspaces of 𝐑<sup>n</sup> (with fixed dimensions) such that for every tuple in 𝒦
```math
\sum_j𝗉_j\dim(E_j\cap Z)<\dim Z\qquad\text{for all linear subspaces }Z\ne0\text{ of }𝐑^n.\qquad(3.3)
```
Then there are a<sub>0</sub>, c<sub>0</sub>, C<sub>0</sub> > 0, depending on 𝒦 and the 𝗉<sub>j</sub> only, such that for every tuple in 𝒦 there is a symmetric matrix A with a<sub>0</sub> ≤ A ≤ 1 for which (ii) in Lemma 3.3 holds with N<sub>j</sub> = E<sub>j</sub><sup>⊥</sup> (Euclidean orthogonal complement).

*Proof.* Condition (3.3) is stable under small increases of the 𝗉<sub>j</sub>, as only finitely many values of dimensions occur; let 𝗉<sub>j</sub>′ = (1+η)𝗉<sub>j</sub> satisfy it for one given tuple. Let ι<sub>j</sub> be a matrix whose columns are an orthonormal basis of E<sub>j</sub>, and
```math
\Psi(A)=\log\det A-\sum_j𝗉_j'\log\det(\iota_j^TA\iota_j)\qquad(0< A\le1).
```
*Ψ(A) → −∞ if det A → 0.* Otherwise there is a sequence with bounded Ψ, whose eigenvalues λ<sub>1</sub> ≤ … ≤ λ<sub>n</sub> ≤ 1 satisfy λ<sub>1</sub> → 0 and whose orthonormal eigenvectors converge to a basis 𝗓<sub>1</sub>, …, 𝗓<sub>n</sub>. Let Z<sub>k</sub> = span(𝗓<sub>1</sub>,..,𝗓<sub>k</sub>) and $`I_j=\{k:\dim(E_j\cap Z_k)>\dim(E_j\cap Z_{k-1})\}`$. In
the coordinates with respect to (𝗓<sub>k</sub>), E<sub>j</sub> has a basis in echelon form with the leading coordinates I<sub>j</sub>, so the corresponding minor of ι<sub>j</sub> is not 0, and by the Cauchy-Binet formula $`\det(\iota_j^TA\iota_j)\ge c\prod_{k\in I_j}\lambda_k`$. With $`a_k=1-\sum_j𝗉_j'1_{k\in I_j}`$ and
$`S_k=\sum_{i\le k}a_i=k-\sum_j𝗉_j'\dim(E_j\cap Z_k)\ge c>0`$ we get by Abel summation
```math
\Psi(A)\le\sum_ka_k\log\lambda_k+C=\sum_{k< n}S_k\log\frac{\lambda_k}{\lambda_{k+1}}+S_n\log\lambda_n+C\le c\log\lambda_1+C\to-\infty,
```
a contradiction. So Ψ has a maximum on {0 < A ≤ 1} at some A. As A−ϵY is admissible for Y ≥ 0 and small ϵ > 0, the derivative there gives $`\mathrm{tr}\big[(A^{-1}-\sum_j𝗉_j'Q_j)Y\big]\ge0`$, $`Q_j=\iota_j(\iota_j^TA\iota_j)^{-1}\iota_j^T`$. Hence $`\sum_j𝗉_j'Q_j\le A^{-1}`$. Π<sub>j</sub> := Q<sub>j</sub> A is the
projection to E<sub>j</sub> which is orthogonal for the inner product ⟨x,y⟩<sub>A</sub> = x·Ay, and $`|\Pi_jy|_A^2=y\cdot AQ_jAy`$. So $`\sum_j𝗉_j|\Pi_jy|_A^2\le(1+\eta)^{-1}|y|_A^2`$. If ξ<sub>j</sub> ∈ E<sub>j</sub> and y = ∑<sub>j</sub> 𝗉<sub>j</sub> ξ<sub>j</sub>, then
```math
|y|_A^2=\sum_j𝗉_j\langle\Pi_jy,\xi_j\rangle_A\le(1+\eta)^{-1/2}|y|_A\Big(\sum_j𝗉_j|\xi_j|_A^2\Big)^{1/2} .
```
So the quadratic form on the left side of (ii) is positive definite on $`\{(\xi_j):\pi_j\xi_j=0\ \forall j\}`$, and therefore it is $`\ge c_0\sum|\xi_j|^2-C_0\sum|\pi_j\xi_j|^2`$ on all (ξ<sub>j</sub>). With the same A and with c<sub>0</sub>/2, 2C<sub>0</sub> this remains true for all tuples near the given one. Use the compactness of 𝒦. □

## 4. Products of caloric functions

### 4.1 Setting

In this section 1 ≤ N ≤ n−1 and $`V=\mathrm{span}(e_{N+1},\dots,e_n)`$; ∇<sub>V</sub> is the gradient in the directions of V. Let u<sub>1</sub>, …, u<sub>N</sub> ≥ 0 be bounded and integrable smooth functions on 𝐑<sup>n</sup> with bounded derivatives, u<sub>j</sub> ≢ 0, such that with C<sub>0</sub>, μ, w<sub>0</sub> > 0
```math
\partial_ju_j=\mu\sum_{\ell=1}^n\partial_\ell H_{j\ell}+w_0J_j,\qquad|H_{j\ell}|\le C_0u_j,\ |J_j|\le C_0u_j\qquad(1\le j\le N),\qquad(4.1)
```
H<sub>jℓ</sub>, J<sub>j</sub> smooth with bounded derivatives. So the direction e<sub>j</sub> is "good" for the function u<sub>j</sub>, and the directions of V are good for none of them. Let f<sub>j</sub> = P<sub>t</sub> u<sub>j</sub>, h<sub>jℓ</sub> = P<sub>t</sub> H<sub>jℓ</sub>, S = ∑<sub>j</sub> f<sub>j</sub>.

Let w > 0 with
```math
(N-1)w<1,\qquad q\le q_1:=Nw\le2,\qquad\kappa_0:=1-\frac q{q_1}\in[0,1),\qquad(4.2)
```
Θ<sub>0</sub> ∈ (0,∞) and $`G(z)=z(1+z/\Theta_0)^{-\kappa_0}`$ for z > 0. We consider
```math
\Phi=G\Big(\prod_{j\le N}f_j^w\Big),\qquad D=\Big(t\sum_{j\le N}|\nabla\log f_j|^2\Big)^{1/2},\qquadℰ(t_1)=\int_{t_1}^\infty\!\!\int\Phi D^2\,dx\,\frac{dt}t .
```
In the recursion we shall take q<sub>1</sub> = q, so that G(z) = z. In Section 4 the constants C, c depend on n, N, w, q, C<sub>0</sub> only, not on Θ<sub>0</sub>, μ, w<sub>0</sub> or the functions; C<sub>ζ</sub> etc. depend in addition on ζ. The *ΦD<sup>2</sup>-measure* is the measure $`\Phi D^2dx\frac{dt}t`$ on
(0,∞)×𝐑<sup>n</sup>.

*Properties of G.* $`zG'(z)/G(z)=1-\kappa_0\frac{z/\Theta_0}{1+z/\Theta_0}\in[1-\kappa_0,1]`$, G is concave, z<sup>2</sup>|G″| ≤ CG, and
```math
G(\lambda z)\le\lambda^{1-\kappa_0}G(z)\ (0<\lambda\le1),\qquad G(\lambda z)\le\lambda G(z)\ (\lambda\ge1),\qquad G(z)\le\min\big(z,\Theta_0^{\kappa_0}z^{q/q_1}\big).\qquad(4.3)
```
Hence $`\Phi\le\Theta_0^{\kappa_0}\prod_jf_j^{q/N}\le\Theta_0^{\kappa_0}S^q(f_i/S)^\gamma`$ for each i, with γ = min(q/N,½), and similarly $`\Phi\le S^{q_1}(f_i/S)^\gamma`$. By Lemma 3.1, with t<sub>1</sub> as initial time,
```math
\int\Phi(t_1)\,dx+ℰ(t_1)\le C\min\Big(\Theta_0^{\kappa_0}\int S(t_1)^q\,dx,\ \int S(t_1)^{q_1}dx\Big)\qquad(t_1\ge0).\qquad(4.4)
```
In particular ℰ(0) < ∞.

### 4.2 The energy inequality

**Lemma 4.1.** There are μ<sub>0</sub>, c<sub>1</sub>′, c<sub>2</sub>, η > 0 and C<sub>3</sub> such that the following holds if μ ≤ μ<sub>0</sub>. Let
```math
ℬ=\{(t,x):\sqrt t\,|\nabla_V\log f_j|\ge c_1'D\ \text{ for all }j\le N\},\qquad\Psi=e^{C_3w_0^2t}\,\Phi\Big(1-\eta\sum_{j,\ell}(h_{j\ell}/f_j)^2\Big).
```
Then for w<sub>0</sub><sup>2</sup>t ≤ 1 we have ½Φ ≤ Ψ ≤ CΦ and $`(\partial_t-\Delta)\Psi\ge c_2\Phi D^2/t-C\,1_{ℬ}\,\Phi D^2/t`$. Consequently, for 0 ≤ t<sub>1</sub> < t<sub>2</sub> with w<sub>0</sub><sup>2</sup>t<sub>2</sub> ≤ 1,
```math
\int\Phi(t_1)dx+ℰ(t_1)\le C\Big(\int\Phi(t_2)dx+ℰ(t_2)+\iint_{ℬ,\,t_1\le t\le t_2}\Phi D^2dx\frac{dt}t\Big).\qquad(4.5)
```

*Proof.* Let X<sub>j</sub> = ∇ log f<sub>j</sub>, z = ∏f<sub>j</sub><sup>w</sup>, and $`𝖰(\xi)=w\sum_j\xi_j^2-w^2(\sum_j\xi_j)^2`$ for ξ ∈ 𝐑<sup>N</sup>. Since G″ ≤ 0,
```math
(\partial_t-\Delta)\Phi=G'(z)(\partial_t-\Delta)z-G''(z)|\nabla z|^2\ge zG'(z)\sum_{m=1}^n𝖰(X_{1m},\dots,X_{Nm}).
```
By (N−1)w < 1 and the Cauchy-Schwarz inequality
```math
𝖰(\xi)\ge c\sum_j\xi_j^2-C\xi_{i_0}^2\qquad\text{for each }i_0\in\{1,\dots,N\}.\qquad(4.6)
```
Let φ run over the functions h<sub>jℓ</sub>/f<sub>j</sub>. As in the proof of Lemma 3.3,
```math
(\partial_t-\Delta)\Big[\Phi\Big(1-\eta\sum\varphi^2\Big)\Big]\ge\Phi\Big[\Big(1-\eta\sum\varphi^2\Big)\frac{zG'(z)}{G(z)}\sum_m𝖰(X_{1m},..,X_{Nm})+\eta\sum|\nabla\varphi|^2-C\eta\sum|X_j|^2\Big].
```
For m ≤ N take i<sub>0</sub> = m in (4.6); by (4.1), $`X_{mm}^2\le C\mu^2(\sum_\ell|\nabla\varphi_{m\ell}|^2+|X_m|^2)+Cw_0^2`$. For the m > N: if (t,x) ∉ ℬ, there is i<sub>0</sub> with $`\sqrt t|\nabla_V\log f_{i_0}|<c_1'D`$; use this i<sub>0</sub> for all m > N; the error is at most Cc<sub>1</sub>′<sup>2</sup>D<sup>2</sup>/t. If
(t,x) ∈ ℬ, use 𝖰(ξ) ≥ −C ∑ξ<sub>j</sub><sup>2</sup>. Choosing η, then μ<sub>0</sub> and c<sub>1</sub>′ small, we get the lower bound $`\Phi[2c_2D^2/t-Cw_0^2-C1_{ℬ}D^2/t]`$. The factor $`e^{C_3w_0^2t}\in[1,e^{C_3}]`$ removes the term Cw<sub>0</sub><sup>2</sup>Φ if C<sub>3</sub> is large. For (4.5) integrate over t<sub>1</sub> < t < t<sub>2</sub>
(with a cutoff χ(x/ϱ), ϱ → ∞, as in Lemma 3.1; Φ(t) is integrable by (4.4). For t<sub>1</sub> = 0 use Fatou's lemma, as Φ(t) → Φ(0) pointwise). □

From now on μ<sub>0</sub> is the minimum of the number μ<sub>0</sub> of Lemma 4.1 and of the threshold of Lemma 3.3 for M = N, a<sub>0</sub> = 1 and the constants which (4.6) gives in the proof of Lemma 4.4. [editor, A 2]

### 4.3 Comparison of scales

Let $`𝒢=\sqrt\Phi\,\big(1,(e^{i\upsilon\log f_j})_{j\le N,\,\upsilon\in[0,1]}\big)`$ with values in 𝐂⊕L<sup>2</sup>([0,1]; 𝐂<sup>N</sup>); |𝒢|<sup>2</sup> = (N+1)Φ.

**Lemma 4.2.** (a) If $`|\log f_j(t,x)-\log f_j(t',x')|\ge2`$ for some j, then $`|𝒢(t,x)-𝒢(t',x')|^2\ge\frac12\big(\Phi(t,x)+\Phi(t',x')\big)`$. In general, $`|𝒢(t,x)-𝒢(t',x')|^2\ge c\,\Phi(t,x)\min\big(1,|\log f_j(t,x)-\log f_j(t',x')|^2\big)`$ for each j.

(b) For k = 0, 1, 2, … and t<sub>1</sub> ≥ 0: $`\displaystyle\int_{t_1}^\infty\!\int|𝒢(2^kt,x)-𝒢(t,x)|^2dx\frac{dt}t\le Ck^2\,ℰ(t_1/2).`$

(c) For R ≥ 1, |y| ≤ R, ς ∈ {1,½} and t<sub>1</sub> ≥ 0: $`\displaystyle\int_{t_1}^\infty\!\int|𝒢(\varsigma t,x+\sqrt ty)-𝒢(t,x)|^2dx\frac{dt}t\le C\log^2(4R)\,ℰ(t_1/4).`$

*Proof.* (a) Let Φ<sub>1</sub>, Φ<sub>2</sub> be the two values of Φ and X the difference of the logarithms. $`\int_0^1|\sqrt{\Phi_1}e^{i\upsilon X}-\sqrt{\Phi_2}|^2d\upsilon=\Phi_1+\Phi_2-2\sqrt{\Phi_1\Phi_2}\,\frac{\sin X}X\ge\frac12(\Phi_1+\Phi_2)`$ if |X| ≥ 2. If |X| ≤ 2, the distance of
$`\sqrt{\Phi_1}`$ from the ray in direction e<sup>±iυX</sup> is at least $`\sqrt{\Phi_1}|\sin(\upsilon X)|\ge c\sqrt{\Phi_1}\,\upsilon|X|`$.

(b) Let $`e_0=\Phi\sum|\nabla\log f_j|^2=\Phi D^2/t`$. By the properties of G, |∇𝒢|<sup>2</sup> ≤ Ce<sub>0</sub> and |(∂<sub>t</sub>−Δ)Φ| ≤ Ce<sub>0</sub>. We claim
```math
\|𝒢(2t)-𝒢(t)\|_2^2\le C\Big(t\int e_0(t)dx+\int_{t/2}^{4t}\!\!\int e_0\,dx\,dt'\Big).\qquad(4.7)
```
Let $`G_0=\sqrt{\Phi(t)}`$, 0 ≤ τ ≤ 3t. By the triangle inequality in L<sup>2</sup>(p<sub>τ</sub>(y)dy), $`|\sqrt{P_\tau(G_0^2)}-G_0|^2(x)\le\int p_\tau(y)|G_0(x-y)-G_0(x)|^2dy`$, so $`\|\sqrt{P_\tau(G_0^2)}-G_0\|_2^2\le C\tau\|\nabla G_0\|_2^2`$. By (H3) and (4.3), e<sub>0</sub> is bounded on
[t,4t]×𝐑<sup>n</sup> (for each j, $`\Phi\log(2^{n/2}f_j(2t)/f_j(t))`$ is bounded, since $`\Phi\le C_{\Theta_0,u}f_j^{\gamma}`$ and f<sub>j</sub>(2t) is bounded), so Duhamel's formula holds for the bounded function Φ and $`\|\Phi(t+\tau)-P_\tau\Phi(t)\|_1\le C\int_t^{4t}\!\int e_0`$. With
(√x−√y)<sup>2</sup> ≤ |x−y| we see that $`\|\sqrt{\Phi(t+\tau)}-\sqrt{\Phi(t)}\|_2^2`$ is bounded by the right side of (4.7). Where Φ(4t) > 4Φ(t) we have
$`|𝒢(2t)-𝒢(t)|^2\le C(\Phi(2t)+\Phi(t))\le C|\sqrt{\Phi(4t)}-\sqrt{\Phi(t)}|^2+C|\sqrt{\Phi(2t)}-\sqrt{\Phi(t)}|^2`$. Now let Φ(4t,x) ≤ 4Φ(t,x). Then z(4t,x) ≤ Cz(t,x) by (4.3), and by (H1), $`f_j(4t,x)\le Cf_j(t,x)`$ for all j. So f<sub>j</sub>(t′,y) is comparable with
f<sub>j</sub>(t,x) on $`𝒬=\{|x-y|\le\sqrt t,\frac34t\le t'\le2t\}`$: the upper bound follows from $`p_{t'}(y-z)\le Cp_{4t}(x-z)`$; for the lower bound note that the part |z−x| > R<sub>0</sub>√t of $`\int p_t(x-z)u_j(z)dz`$ is at most $`Ce^{-cR_0^2}f_j(4t,x)\le\frac12f_j(t,x)`$ for a large constant R<sub>0</sub>. The
interior estimate for the caloric functions ∇f<sub>j</sub> gives $`|\Delta f_j(t',x)|^2\le Ct^{-1}\,\mathrm{avg}_{𝒬}|\nabla f_j|^2`$ for t ≤ t′ ≤ 2t. Hence $`|𝒢(2t,x)-𝒢(t,x)|^2\le C\Phi(t,x)\sum|\log f_j(2t,x)-\log f_j(t,x)|^2\le Ct\,\mathrm{avg}_{𝒬}\,e_0`$. Integrate
in x; this proves (4.7). Integrating (4.7) against dt/t over t ≥ t<sub>1</sub> gives (b) for k = 1; the general case follows from the triangle inequality in L<sup>2</sup>(dx dt/t).

(c) Go from time ςt to t′ = 4<sup>ν</sup> t, where R ≤ 2<sup>ν</sup> ≤ 2R, by O(log 4R) doublings, using (b). At time t′ translate: $`\|𝒢(t',\cdot+\sqrt ty)-𝒢(t')\|_2^2\le R^2t\|\nabla𝒢(t')\|_2^2\le Ct'\int e_0(t')`$. Then go back to t, and use the triangle
inequality in L<sup>2</sup>(dx dt/t). □

**Lemma 4.3** (fast growth is rare). There is G<sub>0</sub> ≥ 1, and for every ζ > 0 there is C<sub>ζ</sub> ≥ 1, such that for every t<sub>1</sub> ≥ 0, outside a subset of {t ≥ t<sub>1</sub>} of ΦD<sup>2</sup>-measure ≤ ζℰ(t<sub>1</sub>/2),
```math
f_j(2^kt,x)\le C_\zeta2^{G_0k}f_j(t,x)\quad(k=0,1,2,\dots;\ j\le N),\qquad D(t,x)^2\le C_\zeta.\qquad(4.8)
```

*Proof.* Suppose $`f_i(2^kt,x)>A_12^{G_0k}f_i(t,x)`$ for some i and k ≥ 1. By (H1) for the other functions, $`z(2^kt,x)/z(t,x)\ge A_1^w2^{(G_0-n(N-1)/2)wk}`$, so by (4.3) $`\varrho:=\Phi(2^kt,x)/\Phi(t,x)\ge A2^k`$ with $`A=A_1^{w(1-\kappa_0)}`$, if G<sub>0</sub> is large. Again by (H1) and (4.3), for every j
```math
\frac{f_j(2t,x)}{f_j(t,x)}\le C2^{Ck}\frac{f_j(2^kt,x)}{f_j(t,x)}\le C2^{Ck}\Big(\frac{z(2^kt,x)}{z(t,x)}\Big)^{1/w}\le C2^{Ck}\varrho^C .
```
So by (H3) $`D^2\le C(k+\log\varrho)+C\le C'\varrho^{1/2}`$, and if A ≥ 4
```math
\Phi D^2\le C'\varrho^{-1/2}\Phi(2^kt,x)\le4C'(A2^k)^{-1/2}\big|\sqrt{\Phi(2^kt,x)}-\sqrt{\Phi(t,x)}\big|^2 .
```
By Lemma 4.2(b) the ΦD<sup>2</sup>-measure of all these points with t ≥ t<sub>1</sub> is at most $`C\sum_k(A2^k)^{-1/2}k^2ℰ(t_1/2)\le CA^{-1/2}ℰ(t_1/2)`$. Take A<sub>1</sub> large. At the other points the first part of (4.8) holds, and the second one follows from (H3) (enlarge C<sub>ζ</sub>). □

### 4.4 Growth in the directions of V is rare

Let d = dim V = n−N, $`k(\upsilon)=c\,e^{-\sqrt{1+|\upsilon|^2}}`$ a probability density on V, $`k_T(\upsilon)=T^{-d/2}k(\upsilon/\sqrt T)`$, and $`k_T*_Vf(x)=\int_Vk_T(\upsilon)f(x-\upsilon)d\upsilon`$.

**Lemma 4.4.** If μ ≤ μ<sub>0</sub>, w<sub>0</sub><sup>2</sup>T ≤ 1, t ≥ 0 and m ≤ N, then for every x
```math
P_T\Big[\prod_{j\ne m}f_j(t)^w\,(k_T*_Vf_m(t))^w\Big](x)\le C\prod_{j\ne m}f_j(t+T,x)^w\,\big(k_T*_Vf_m(t+T)(x)\big)^w .
```

*Proof.* Lemma 3.3 with A = I, τ = T, v<sub>j</sub>(σ) = f<sub>j</sub>(t+σ) for j ≠ m, $`v_m(\sigma)=k_T*_Vf_m(t+\sigma)`$, 𝗉<sub>j</sub> = w, N<sub>j</sub> = 𝐑e<sub>j</sub> for j ≠ m and N<sub>m</sub> = 𝐑e<sub>m</sub>⊕V. (i) follows from (4.1) and w<sub>0</sub> ≤ T<sup>−1/2</sup>; for d ∈ V, |d| = 1, we have $`|d\cdot\nabla k_T|\le T^{-1/2}k_T`$, so
$`d\cdot\nabla v_m=T^{-1/2}h_0`$ with |h<sub>0</sub>| ≤ v<sub>m</sub>. (ii) is (4.6), applied for each coordinate m′ of the vectors ξ<sub>j</sub>, with i<sub>0</sub> = m′ if m′ ≤ N and i<sub>0</sub> = m if m′ > N. □

**Lemma 4.5.** Let m ≤ N. For every ζ ∈ (0,1] and every 𝖢 ≥ 1 there is H<sub>\*</sub>(ζ,𝖢) such that the following holds for each power H<sub>1</sub> ≥ H<sub>\*</sub>(ζ,𝖢) of 2, with K<sub>1</sub> = ⌈C<sub>\*</sub> log<sub>2</sub> H<sub>1</sub>⌉, C<sub>\*</sub> depending on n, N, w, q, C<sub>0</sub> only. Let 𝒵<sub>m</sub> be the set of the (t,x) which satisfy (4.8) with 𝖢 in the place of C<sub>ζ</sub>, w<sub>0</sub><sup>2</sup>H<sub>1</sub>t ≤ 1 and
```math
\big|\{\upsilon\in V:|\upsilon|\le\sqrt T,\ f_m(t,x+\upsilon)\ge(T/t)^{1/2}f_m(t,x)\}\big|\ge\tfrac12|B_V(\sqrt T)|\quad\text{for }T=H_1t\text{ and for }T=2^{K_1-4}t .
```
Then for t<sub>1</sub> ≥ 0 the ΦD<sup>2</sup>-measure of 𝒵<sub>m</sub>∩{t ≥ t<sub>1</sub>} is at most ζ ℰ(t<sub>1</sub>/2), if μ ≤ μ<sub>0</sub>. [editor, A 1; new is the parameter 𝖢, which stands in the proof where the audited version had C<sub>ζ</sub>]

*Proof.* Fix t, let T<sub>1</sub> = H<sub>1</sub>t and let B be a ball of radius $`\sqrt{T_1}`$ with centre x<sub>0</sub> which contains a point x of 𝒵 = {x: (t,x) ∈ 𝒵<sub>m</sub>}. Let γ<sub>1</sub> = ½w(1−κ<sub>0</sub>). The constants C, c do not depend on ζ or 𝖢.

*Step 1.* For x′ ∈ 𝒵, the condition with T = T<sub>1</sub> gives $`f_m(t,x')\le CH_1^{-1/2}\,k_{T_1}*_Vf_m(t)(x')`$. Put $`\tilde z=\prod_{j\ne m}f_j(t)^w(k_{T_1}*_Vf_m(t))^w`$. By (4.3) $`\Phi(t)\le CH_1^{-\gamma_1}G(\tilde z)`$ on 𝒵. Since G is concave and increasing, Jensen's inequality and Lemma 4.4 give
```math
\mathop{\mathrm{avg}}_B\,\Phi(t)1_{𝒵}\le CP_{T_1}[\Phi(t)1_{𝒵}](x_0)\le CH_1^{-\gamma_1}G\big(P_{T_1}\tilde z(x_0)\big)\le CH_1^{-\gamma_1}G\Big(\prod_{j\ne m}f_j(t+T_1,x_0)^w\big(k_{T_1}*_Vf_m(t+T_1)(x_0)\big)^w\Big).
```
By (H2) $`f_j(t+T_1,x_0)\le Cf_j(4T_1,x)`$, and $`f_m(t+T_1,x_0-\upsilon)\le C2^{Ci}f_m(4^{i+1}T_1,x)`$ for $`|\upsilon|\le2^i\sqrt{T_1}`$, i ≥ 0. Hence, with $`f^\sharp:=\max_{i\ge1}e^{-2^{i-3}}f_m(4^iT_1,x)`$,
```math
\mathop{\mathrm{avg}}_B\,\Phi(t)1_{𝒵}\le CH_1^{-\gamma_1}\varrho_B,\qquad\varrho_B:=G\Big(\prod_{j\ne m}f_j(4T_1,x)^w\,(f^\sharp)^w\Big).\qquad(4.9)
```

*Step 2.* We show: there are numbers $`T',T''\in\{2^at:0\le a\le K_1\}`$ and a set Q<sub>B</sub> such that
```math
|B|\,\varrho_B\le C\,\frac{|B|}{|Q_B|}\int_{Q_B}|𝒢(T',y)-𝒢(T'',y)|^2dy,\qquad(4.10)
```
where Q<sub>B</sub> is either the ball $`|y-x|\le\sqrt{T_1}`$ or the cylinder $`\{|(y-x)_V|\le2\sqrt{T''},\ |(y-x)_{V^\perp}|\le\sqrt{T_1}\}`$. Let A<sub>1</sub> be a large constant which does not depend on ζ or 𝖢. Below, H<sub>1</sub> ≥ H<sub>\*</sub>(ζ,𝖢) is used without mention, and y is a point with $`|y-x|\le\sqrt{T_1}`$ in the cases (a), (b).

(a) *$`f^\sharp>e^{A_1}f_m(4T_1,x)`$.* Let i be the index of the maximum, so $`f_m(4^iT_1,x)\ge e^{2^{i-3}}e^{A_1}f_m(4T_1,x)`$ and i ≥ 2. By (4.8) and (H1) $`f_m(4^iT_1,x)\le𝖢\,(4^iH_1)^{G_0}(4H_1)^{n/2}f_m(4T_1,x)`$; so 2<sup>i</sup> ≤ C log H<sub>1</sub>. By (H2) $`f_m(4^{i+1}T_1,y)\ge cf_m(4^iT_1,x)`$ and
$`f_m(T_1,y)\le Cf_m(4T_1,x)`$. So these numbers differ by a factor ≥ e<sup>2</sup>, and by Lemma 4.2(a) $`|𝒢(4^{i+1}T_1,y)-𝒢(T_1,y)|^2\ge\frac12\Phi(4^{i+1}T_1,y)`$. By (H2) again, $`\prod_jf_j(4^{i+1}T_1,y)^w\ge c4^{-Ci}e^{w2^{i-3}}\prod_{j\ne m}f_j(4T_1,x)^w(f^\sharp)^w`$, and
$`4^{-Ci}e^{w2^{i-3}}\ge c`$. So $`\Phi(4^{i+1}T_1,y)\ge c\varrho_B`$, and (4.10) holds with the ball.

In the other cases $`f^\sharp\le e^{A_1}f_m(4T_1,x)`$, so ϱ<sub>B</sub> ≤ C Φ(4T<sub>1</sub>,x), where C may depend on A<sub>1</sub>.

(b) *There are j ≤ N and T ∈ {2<sup>a</sup>·4T<sub>1</sub>: a ≥ 1}, T ≤ 2<sup>K<sub>1</sub>−2</sup> t, with $`|\log f_j(T,x)-\log f_j(4T_1,x)|\ge A_1`$.* Let T<sub>2</sub> be the smallest such T. All log f<sub>j′</sub> change by less than A<sub>1</sub> from 4T<sub>1</sub> to T<sub>2</sub>/2. If $`f_j(T_2,x)\ge e^{A_1}f_j(4T_1,x)`$, then by (H2)
$`f_j(4T_2,y)\ge cf_j(T_2,x)\ge ce^{A_1}f_j(T_1,y)`$, and $`f_{j'}(4T_2,y)\ge cf_{j'}(T_2/2,x)\ge ce^{-A_1}f_{j'}(4T_1,x)`$ for all j′; so $`|𝒢(4T_2,y)-𝒢(T_1,y)|^2\ge\frac12\Phi(4T_2,y)\ge c\,\Phi(4T_1,x)`$. If $`f_j(T_2,x)\le e^{-A_1}f_j(4T_1,x)`$, then
$`f_j(T_2/4,y)\le Cf_j(T_2,x)\le C'e^{-A_1}f_j(16T_1,y)`$, and $`|𝒢(16T_1,y)-𝒢(T_2/4,y)|^2\ge\frac12\Phi(16T_1,y)\ge c\,\Phi(4T_1,x)`$. So (4.10) holds with the ball.

(c) *There are no such j and T.* Let T″ = 2<sup>K<sub>1</sub>−4</sup> t and let Υ be the set of the υ in the definition of 𝒵<sub>m</sub> for T = T″. Let υ ∈ Υ and $`|y-x-\upsilon|\le\sqrt{T_1}`$. By (H2) and (4.8)
```math
f_m(4T_1,y)\ge c(4H_1)^{-n/2}f_m(t,x+\upsilon)\ge c\,𝖢^{-1}(4H_1)^{-n/2-G_0}2^{(K_1-4)/2}f_m(4T_1,x)\ge e^{3A_1}f_m(4T_1,x),
```
if C<sub>\*</sub> is large. On the other hand $`f_m(T'',y)\le Cf_m(4T'',x)\le Ce^{A_1}f_m(4T_1,x)`$. So $`|𝒢(4T_1,y)-𝒢(T'',y)|^2\ge\frac12\Phi(T'',y)`$, and since $`f_{j}(T'',y)\ge cf_{j}(T''/2,x)\ge ce^{-A_1}f_{j}(4T_1,x)`$ for all j, this is ≥ c Φ(4T<sub>1</sub>,x). The set of these y is contained in the
cylinder and has measure ≥ c|Q<sub>B</sub>|, since $`|\Upsilon|\ge\frac12|B_V(\sqrt{T''})|`$. This proves (4.10).

*Step 3.* Cover 𝐑<sup>n</sup> by balls B of radius $`\sqrt{T_1}`$ with bounded overlap. For given T′, T″ and a given type of Q<sub>B</sub> we have $`\sum_B\frac{|B|}{|Q_B|}1_{Q_B}(y)\le C`$, because the balls B with y ∈ Q<sub>B</sub> lie in a translate of CQ<sub>B</sub>. So by (4.9), (4.10)
```math
\int\Phi(t)1_{𝒵}dx\le CH_1^{-\gamma_1}\sum_{0\le a< a'\le K_1}\|𝒢(2^at)-𝒢(2^{a'}t)\|_2^2 .
```
On 𝒵<sub>m</sub>, D<sup>2</sup> ≤ 𝖢. Integrate over t ≥ t<sub>1</sub> and use Lemma 4.2(b): the ΦD<sup>2</sup>-measure is at most $`C\,𝖢\,H_1^{-\gamma_1}K_1^4\,ℰ(t_1/2)\le\zeta\,ℰ(t_1/2)`$, if H<sub>1</sub> ≥ H<sub>\*</sub>(ζ,𝖢). □

### 4.5 Polynomials

**Lemma 4.6.** Let 𝖯 be a polynomial on V of degree ≤ d<sub>0</sub> and let R ≥ 1. (a) If 𝖯(0) = 0, then $`\mathrm{avg}_{|\upsilon|\le R}\,𝖯^2\ge c(d_0)R^2|\nabla𝖯(0)|^2`$. (b) If 𝖯 ≥ 0, 𝖯(0) = 1 and |∇𝖯(0)| ≥ a > 0, then 𝖯(υ) ≥ 2R for at
least three quarters of the υ ∈ B<sub>V</sub>(R), provided that R ≥ R(d<sub>0</sub>,a).

*Proof.* (a) Scale to R = 1; on the space of polynomials of degree ≤ d<sub>0</sub> all norms are equivalent. (b) Let 𝗉(τ) = 𝖯(τe), e the unit vector in the direction of −∇𝖯(0), and 𝖲 = sup<sub>B<sub>V</sub>(R)</sub> 𝖯. By scaling |𝗉″| ≤ C𝖲R<sup>−2</sup> on [0,R/2]. If 2/a ≤ R/2, then
$`0\le𝗉(2/a)\le1-2+C𝖲R^{-2}a^{-2}`$, so 𝖲 ≥ ca<sup>2</sup>R<sup>2</sup>. By the well-known sublevel estimate $`|\{\upsilon\in B_V(R):|𝖯|\le\epsilon𝖲\}|\le C\epsilon^{1/d_0}|B_V(R)|`$; take ϵ = 2R/𝖲 ≤ C/(a<sup>2</sup>R). □

### 4.6 Detection of a prescribed function

**Proposition 4.7.** Let ζ, σ<sub>0</sub> ∈ (0,1]. There are a finite list ℒ of Schwartz functions M on 𝐑<sup>n</sup> with $`\hat M\in C_c^\infty(\{\xi:\xi_V\ne0\})`$ and constants C<sub>ζ</sub>, H<sub>1</sub> ≥ 1, c > 0, depending on n, N, w, q, C<sub>0</sub>, ζ, σ<sub>0</sub> only, such that the following holds if μ ≤ μ<sub>0</sub>. Let t<sub>1</sub> ≥ 0. Outside a subset of
$`\{(t,x):t\ge t_1,\ w_0^2H_1t\le1\}`$ of ΦD<sup>2</sup>-measure ≤ ζ ℰ(t<sub>1</sub>/4) we have (4.8), and for *every* j ≤ N with $`\sqrt t\,|\nabla_V\log f_j(t,x)|\ge\sigma_0D(t,x)>0`$ there is M ∈ ℒ with
```math
|M_t*u_j(x)|\ge c\,f_j(t,x)D(t,x),\qquad M_t(y)=t^{-n/2}M(y/\sqrt t).
```

(In Wang's Lemma 3.1, after Yang, *some* j is detected, and no structure is needed. A prescribed j can be undetected at points where f<sub>j</sub> looks like a non-negative polynomial such as 1+υ<sup>2</sup>, υ ∈ V. Without (4.1) such points can carry a fixed part of the energy, for example if
$`u_j=(1+\upsilon^2)1_{|y'|<1,|\upsilon|<R}`$, R large, and u<sub>m</sub> = 1<sub>B(0,1)</sub> for m ≠ j, for suitable n, N, q. Under (4.1) they do not, by Lemma 4.5.)

*Proof.* (a) *Averages.* By Lemma 4.2(b),(c), Chebyshev's inequality and ∑<sub>ν</sub> (ν+2)<sup>−2</sup> < ∞, outside a set of ΦD<sup>2</sup>-measure $`\le\frac\zeta4ℰ(t_1/4)`$ we have for all R ∈ {1,2,4,…}
```math
\mathop{\mathrm{avg}}_{y\in𝐑^n,|y|\le R}|𝒢(\tfrac t2,x+\sqrt ty)-𝒢(t,x)|^2+\mathop{\mathrm{avg}}_{\upsilon\in V,|\upsilon|\le R}|𝒢(t,x+\sqrt t\upsilon)-𝒢(t,x)|^2\le C_\zeta\Phi D^2\log^4(4R).\qquad(4.11)
```
By Lemma 4.3 we may also assume (4.8), up to a set of measure $`\le\frac\zeta4ℰ(t_1/4)`$.

(b) *Limits.* Let M<sub>1</sub>, M<sub>2</sub>, … be a sequence of functions with $`\hat M_\nu\in C_c^\infty(\{\xi_V\ne0\})`$ which is dense in this space (for the convergence with supports in a fixed compact set). Consider a sequence of families (u<sub>j</sub>) as in 4.1 and of points (t,x) with (4.8), (4.11), D > 0, and a fixed j with
```math
\sqrt t|\nabla_V\log f_j|\ge\sigma_0D,\qquad|(M_{\nu'})_t*u_j(x)|<\nu^{-1}f_j(t,x)D\quad(\nu'\le\nu)\qquad(4.12)
```
for the ν-th member. Let $`X(y)=\log\big(f_j(\frac t2,x+\sqrt ty)/f_j(t,x)\big)`$ and 𝖧 = (e<sup>X</sup>−1)/D. By (H2) and (4.8), e<sup>X</sup> ≤ C<sub>ζ</sub>(1+|y|)<sup>C</sup>, and by Lemma 4.2(a) $`|𝒢(\frac t2,x+\sqrt ty)-𝒢(t,x)|^2\ge c\Phi(t,x)\min(1,X^2)`$. So
$`𝖧^2\le C_\zeta(1+|y|)^C\min(1,X^2)/D^2`$, and by (4.11) $`\int_{|y|\le R}𝖧^2\le C_\zeta R^C`$ for R ≥ 1. Along a subsequence 𝖧 → 𝖧<sup>∞</sup> weakly in L<sup>2</sup><sub>loc</sub> and D → D<sub>∞</sub> ∈ [0,C<sub>ζ</sub>]. If $`\hat M\in C_c^\infty(\{\xi_V\ne0\})`$, then
$`M_t*u_j(x)/(f_j(t,x)D)=\int\tilde M(y)𝖧(-y)dy`$, where M̃ is M with the heat flow of time ½ undone; note ∫M̃ = 0. By (4.12) and the density, 𝖧<sup>∞</sup> has its spectrum in {ξ<sub>V</sub> = 0}. The functions $`P_{1/2}𝖧=(f_j(t,x+\sqrt t\,\cdot)/f_j(t,x)-1)/D`$ converge locally uniformly,
with their derivatives, to 𝖫 = P<sub>1/2</sub> 𝖧<sup>∞</sup>. So 𝖫(0) = 0, |∇<sub>V</sub> 𝖫(0)| ≥ σ<sub>0</sub>, and υ ↦ 𝖫(υ), υ ∈ V, is a polynomial of degree ≤ d<sub>0</sub>(ζ), because $`|𝖫(y)|\le C_\zeta(1+|y|)^{d_0}`$ and the spectrum of 𝖫 lies in {ξ<sub>V</sub> = 0}. The function
```math
𝖯(\upsilon):=1+D_\infty𝖫(\upsilon)=\lim f_j(t,x+\sqrt t\upsilon)/f_j(t,x)\qquad(\upsilon\in V)
```
(locally uniform limit) is a non-negative polynomial with 𝖯(0) = 1 and |∇𝖯(0)| ≥ σ<sub>0</sub>D<sub>∞</sub>.

(c) *A lower bound for D<sub>∞</sub>.* Since $`\min(1,\log^2x)\ge c\min(1,(x-1)^2)`$ for x > 0, Lemma 4.2(a) and the second average in (4.11), divided by ΦD<sup>2</sup>, give in the limit
```math
\mathop{\mathrm{avg}}_{|\upsilon|\le R}\min(D_\infty^{-2},𝖫(\upsilon)^2)\le C_\zeta\log^4(4R)\qquad(R=1,2,4,\dots).
```
If $`C_\zeta(1+R)^{d_0}\le D_\infty^{-1}`$ (all R, if D<sub>∞</sub> = 0), the minimum is 𝖫<sup>2</sup>, and Lemma 4.6(a) gives $`c\sigma_0^2R^2\le C_\zeta\log^4(4R)`$. So such R are bounded, and D<sub>∞</sub> ≥ D<sub>0</sub> with D<sub>0</sub> = D<sub>0</sub>(ζ,σ<sub>0</sub>) > 0.

(d) *Choice of H<sub>1</sub>.* By (c) and Lemma 4.6(b) there is R<sub>0</sub> = R<sub>0</sub>(ζ,σ<sub>0</sub>) such that for all these limits 𝖯(υ) ≥ 2R on three quarters of B<sub>V</sub>(R), for every R ≥ R<sub>0</sub>. Take a power $`H_1\ge\max(R_0^2,H_*(\zeta/2N,𝖢))`$ of 2 in Lemma 4.5, where 𝖢 is the constant of (4.8) in (a), with $`2^{K_1-4}\ge R_0^2`$ [editor, A 1]. We remove the sets 𝒵<sub>m</sub>, m ≤ N, whose total
measure is $`\le\frac\zeta2ℰ(t_1/2)`$. We claim that for the remaining points a finite list exists. If not, there is a sequence as in (b), consisting of points which are not in any 𝒵<sub>m</sub>. But for the limit, and hence for some member of the sequence, $`f_j(t,x+\sqrt t\upsilon)\ge Rf_j(t,x)`$ for at least half of the υ ∈ B<sub>V</sub>(R), for the two
numbers R = H<sub>1</sub><sup>1/2</sup> and R = 2<sup>(K<sub>1</sub>−4)/2</sup>. So this point is in 𝒵<sub>j</sub>, a contradiction. □

*Remark.* A second proof of Proposition 4.7, without compactness and with explicit functions M, is in Section 4 of `AUDIT-SECOND-PROOF-A.md`. [editor]

**Corollary 4.8.** Let μ ≤ μ<sub>0</sub>. For every ζ ∈ (0,1] there are a finite list ℒ and constants C<sub>ζ</sub>, H<sub>1</sub> as in Proposition 4.7 such that for 0 ≤ t<sub>1</sub> < t<sub>2</sub>, w<sub>0</sub><sup>2</sup>H<sub>1</sub>t<sub>2</sub> ≤ 1, every measurable function j = j(t,x) ∈ {1,…,N} and every measurable set 𝒴 ⊂ (0,∞)×𝐑<sup>n</sup>
```math
\int\Phi(t_1)dx+ℰ(t_1)\le C\Big(\int\Phi(t_2)dx+ℰ(t_2)+\iint_{ℬ\cap𝒴}\Phi D^2dx\frac{dt}t\Big)+\zeta\,ℰ(t_1/4)+C_\zeta\sum_{M\inℒ}\iint_{ℬ^*\setminus𝒴}\Phi\,\frac{|M_t*u_{j}|^2}{f_{j}^2}\,dx\frac{dt}t,
```
where the double integrals are restricted to t<sub>1</sub> ≤ t ≤ t<sub>2</sub>, ℬ<sup>\*</sup> is the set of the points of ℬ which satisfy (4.8), and C does not depend on ζ.

*Proof.* Lemma 4.1 and Proposition 4.7 with σ<sub>0</sub> = c<sub>1</sub>′ and ζ/C instead of ζ: on ℬ the hypothesis of the detection holds for every j. □

## 5. The square function estimate for light waves

### 5.1 Statement

In this section we consider one wave F = F<sub>i</sub> of a system of rank r with the constant b, m(F) ≤ 1, and U = U(F; μ), u = |U|<sup>2</sup> as in 3.5. Let 𝒟 ⊂ 𝐑<sup>n</sup> be a closed ball with
```math
|D|\le C_{𝒟},\qquad D\cdot BD'\ge c_{𝒟}>0\qquad(D,D'\in𝒟),\qquad(5.1)
```
M a Schwartz function with M̂ ∈ C<sub>c</sub><sup>∞</sup>(𝒟), M<sub>R</sub>(y) = R<sup>n</sup> M(Ry). For ϱ ∈ [1,2) let ℛ<sub>ϱ</sub> = {ϱ2<sup>ν</sup> ≥ s: ν ∈ 𝐙}.

**Definition.** Let 0 < β ≤ 1, r<sub>+</sub> ≥ s. F is *(𝒟,β)-light at scale r<sub>+</sub>* if $`\sum_{\theta:\,|D\cdot g_\theta-a|\le r_+}\|f_\theta\|_*^2\le\beta`$ for all D ∈ 𝒟 and a ∈ 𝐑. (Since m(F) ≤ 1, F is always (𝒟,1)-light at every scale.)

**Proposition 5.1.** There is δ<sub>0</sub> > 0 depending on n, b, C<sub>𝒟</sub>, c<sub>𝒟</sub> only, such that the following holds if δ ∈ (0,δ<sub>0</sub>] is a power of 2 and λ ≤ δ. Let F be (𝒟,β)-light at scale r<sub>+</sub>. For R ∈ ℛ<sub>ϱ</sub> let Σ<sub>R</sub>: 𝐑<sup>n</sup> → (0,∞) be a measurable function with Σ<sub>R</sub> ≥ W<sub>R</sub>\*u. Then
```math
\sum_{R\inℛ_\varrho,\,R\le r_+}\int_{𝐑^n}\Sigma_R^{q-2}|M_R*u|^2dx\le C_\delta\,\beta^{q-1}\log^2(2/\beta)\,K\,E(F).
```
C<sub>δ</sub> depends on δ, n, p, b, H, 𝒟, M only.

The constants C in this section depend on n, p, b, H, C<sub>𝒟</sub>, c<sub>𝒟</sub>, M, and C<sub>δ</sub> also on δ. They do not depend on C<sub>i</sub>, s, ϱ and the other data. By (5.1), |D| ≥ c on 𝒟.

### 5.2 Windows and pairs

Let χ ∈ C<sub>c</sub><sup>∞</sup>((−1,1)<sup>n</sup>) with $`\sum_{h\in𝐙^n}\chi(\cdot-h)=1`$. Fix R ∈ ℛ<sub>ϱ</sub>. For h, 𝖺 ∈ δR𝐙<sup>n</sup> let
```math
U_h=\chi\Big(\frac{g(D)-h}{\delta R}\Big)U,\qquad U_{h,𝖺}=\chi\Big(\frac{z-𝖺}{\delta R}\Big)(D)\,U_h,\qquad U_h^\sharp=(U_{h,𝖺})_{𝖺},\qquad(U_h^\sharp)^{\tau_0}=(U_{h,𝖺-\tau_0})_{𝖺}\ (\tau_0\in\delta R𝐙^n).
```
The index 𝖺 is a coordinate of the Hilbert space. Let $`\Theta_h=\{\theta\in\Theta_F:|g_\theta-h|_\infty\le2\delta R\}`$, $`m_h=\sum_{\Theta_h}\|u_\theta\|_*^2`$, $`E_h=\sum_{\Theta_h}\|u_\theta\|_2^2`$. By (W2) and λs ≤ δR, only the θ ∈ Θ<sub>h</sub> contribute to U<sub>h</sub>; windows with m<sub>h</sub> = 0 are dropped. By Lemma 2.2(b),(c),
U<sub>h</sub><sup>♯</sup> is a wave with mass ≤ Cm<sub>h</sub> and energy ≤ CE<sub>h</sub>, so by (2.3)
```math
\int|U_h^\sharp|^p\le CKm_h^{q-1}E_h.\qquad(5.2)
```
For given ω and 𝖺 at most C windows h matter, because g<sup>ω</sup> = Bz+γ<sup>ω</sup>, ‖B‖ ≤ b<sup>−1</sup>. So by Lemma 2.2(c)
```math
\sum_h|U_h^\sharp|^2\le C_\delta W_R*u,\qquad\sum_hm_h\le C,\qquad\sum_hE_h\le CE(F).\qquad(5.3)
```

Let 𝒫<sub>R</sub> be the set of the pairs (h,l) of windows for which there are ω and z, z′ in the spectra of U<sub>h</sub><sup>ω</sup>, U<sub>l</sub><sup>ω</sup> with z−z′ ∈ R𝒟. The function $`\langle U_{h,𝖺},U_{l,𝖺-\tau_0}\rangle`$ has its spectrum in $`|\zeta-\tau_0|\le2\sqrt n\delta R`$. Hence
```math
M_R*u=\sum_{(h,l)\in𝒫_R}\sum_{\tau_0}M_R*\langle U_h^\sharp,(U_l^\sharp)^{\tau_0}\rangle,\qquad(5.4)
```
where τ<sub>0</sub> runs over at most C<sub>δ</sub> points of δR𝐙<sup>n</sup>; for all other pairs and shifts the convolution with M<sub>R</sub> vanishes. For (h,l) ∈ 𝒫<sub>R</sub> and z, z′ as above, g−g′ = B(z−z′). So |g−g′| ≤ CR and D·(g−g′) ≥ c<sub>𝒟</sub> R for all D ∈ 𝒟, and if δ<sub>0</sub> is small,
```math
D\cdot(y-y')\ge\tfrac12c_{𝒟}R\qquad\text{for all }D\in𝒟\text{ and all labels }y\text{ of }\Theta_h,\ y'\text{ of }\Theta_l.\qquad(5.5)
```
Each window occurs in at most C<sub>δ</sub> pairs. If 𝒫<sub>R</sub> ≠ ∅, then R ≤ Cκ, because the spectra have diameter ≤ κ. So only finitely many R matter.

### 5.3 The tree

Let $`𝔪=\sum_\theta\|u_\theta\|_*^2\delta_{g_\theta}`$, $`𝔢=\sum_\theta\|u_\theta\|_2^2\delta_{g_\theta}`$, so 𝔪(𝐑<sup>n</sup>) ≤ C, 𝔢(𝐑<sup>n</sup>) ≤ CE(F). Let L<sub>0</sub> be a large and L<sub>1</sub> a small power of 2, depending on n, b, C<sub>𝒟</sub>, c<sub>𝒟</sub>, and δ<sub>0</sub> ≤ L<sub>1</sub>/40. Per coordinate use the five families of grids with end points
$`\ell_0(2^{-k}𝐙+\frac\iota5)`$, k ≥ 0, ι ∈ {0,..,4}, where ℓ<sub>0</sub> ∈ ϱ2<sup>𝐙</sup> exceeds all sides in use. For fixed ι the grids are nested, and at each scale the end points of two different families have distance at least ⅕ of the scale, because 2<sup>k</sup> is invertible modulo 5. Consider a pair (h,l) ∈ 𝒫<sub>R</sub> and one coordinate. Each of the three
conditions "the labels of Θ<sub>h</sub> lie in one interval of length L<sub>1</sub>R", "those of Θ<sub>l</sub> lie in one interval of length L<sub>1</sub>R", "both lie in one interval of length L<sub>0</sub>R" fails for at most one ι, if L<sub>0</sub> is large. So the pairs of all scales split into finitely many *colours* (at most C<sub>δ</sub>) such that within one colour the following holds: a product of n of the families is fixed;
the numbers log<sub>2</sub>(R/ϱ) lie in one residue class modulo log<sub>2</sub>(L<sub>0</sub>/L<sub>1</sub>); the cubes of side L<sub>0</sub>R are called the *parents* at scale R, their subcubes of side L<sub>1</sub>R the *children*, so the children are the parents of the next finer scale of the class; each pair is assigned to a parent A with two children A′, A″ which contain the labels of Θ<sub>h</sub> and of Θ<sub>l</sub>; and the positions of A′, A″ in A
depend only on the colour. We say that A *carries a group* if a pair is assigned to it; there are at most C<sub>δ</sub> such pairs. If L<sub>1</sub> is small, (5.5) implies for such A
```math
D\cdot(y-y')\ge\tfrac14c_{𝒟}R\qquad\text{for }y\in A',\ y'\in A'',\ D\in𝒟;\qquad(5.6)
```
in particular A′ ≠ A″. Let {A<sub>+</sub>,A<sub>−</sub>} = {A′,A″} with 𝔪(A<sub>+</sub>) ≥ 𝔪(A<sub>−</sub>) and $`x_A=𝔪(A_-)/(𝔪(A_+)+𝔪(A_-))\le\frac12`$.

Let Q<sub>A</sub> be the product, over all parents $`A_1\supsetneq A`$ of the colour which carry a group and satisfy A ⊂ A<sub>1,+</sub>∪A<sub>1,−</sub>, of the factors 1−x<sub>A<sub>1</sub></sub> if A ⊂ A<sub>1,+</sub> and x<sub>A<sub>1</sub></sub> if A ⊂ A<sub>1,−</sub>. The *layer* of A is the number ω ∈ {1,½,¼,…} with ω/2 < Q<sub>A</sub> ≤ ω.

**Lemma 5.2.** Fix a colour and a layer ω; all sums are over the parents A of this colour and layer which carry a group.

(a) For each scale R, D ∈ 𝒟, a ∈ 𝐑, C<sub>\*</sub> ≥ 1: the sum of 𝔪(A) over the A at scale R with |D·g−a| ≤ C<sub>\*</sub> R for some g ∈ A is at most C(C<sub>\*</sub>) ω; it is also at most C(C<sub>\*</sub>) β if R ≤ r<sub>+</sub> and F is (𝒟,β)-light at scale r<sub>+</sub>.

(b) Over all scales, ∑<sub>A</sub> 𝔪(A<sub>−</sub>) ≤ C, ∑<sub>A</sub> 𝔢(A<sub>−</sub>) ≤ CE(F) and $`\sum_Ax_A𝔢(A_+)\le CE(F)`$.

*Proof.* (a) These A are disjoint and contained in a slab of width CR in the direction D. If R ≤ r<sub>+</sub>, this slab is covered by C slabs of width r<sub>+</sub>; as $`\|u_\theta\|_*^2\le C\|f_\theta\|_*^2`$, this gives the second bound. For the first one write $`𝔪(A)=𝔪(A_0)\prod𝔪(A_{\nu+1})/𝔪(A_\nu)`$ along the chain of parents from the root A<sub>0</sub> to A. If A<sub>ν</sub> carries a group and
A<sub>ν+1</sub> = (A<sub>ν</sub>)<sub>±</sub>, then 𝔪(A<sub>ν+1</sub>)/𝔪(A<sub>ν</sub>) is the factor 1−x<sub>A<sub>ν</sub></sub> or x<sub>A<sub>ν</sub></sub> of Q<sub>A</sub> times $`\big(𝔪(A_{\nu,+})+𝔪(A_{\nu,-})\big)/𝔪(A_\nu)\le1`$. So $`𝔪(A)=Q_A\tilde{𝔪}(A)`$, where $`\tilde{𝔪}(A)`$ is 𝔪(A<sub>0</sub>) times the product of the modified ratios. All ancestors
of the A in question meet the slab {|D·g−a| ≤ C<sub>\*</sub> R}. An ancestor A<sub>1</sub> at a scale R<sub>1</sub> ≥ C′R carrying a group cannot have both A<sub>1,+</sub> and A<sub>1,−</sub> meeting it, by (5.6); so the sum of the modified ratios over the children of A<sub>1</sub> which meet the slab is ≤ 1. In the last O(1) generations it is ≤ 2. Hence $`\sum\tilde{𝔪}(A)\le C𝔪(𝐑^n)\le C`$, and
Q<sub>A</sub> ≤ ω.

(b) Follow, for a given label g, the chain of parents containing g from coarse to fine. If g ∈ A<sub>−</sub> with A in the layer ω, then all later products are ≤ x<sub>A</sub> ω ≤ ω/2 and the chain has left the layer for ever. So this happens at most once, and integration against 𝔪 and 𝔢 gives the first two bounds. For the A in the layer with g ∈ A<sub>+</sub>, the product of the factors 1−x<sub>A</sub> over
all of them but the last is ≥ ½; hence ∑x<sub>A</sub> ≤ log 2 + ½. Integrate against 𝔢. □

### 5.4 Long kernels

Let A carry a group at scale R, fix g<sub>A</sub> ∈ A, and let 𝐧<sub>A</sub> = e<sub>i</sub> + 2C<sub>i</sub> g<sub>A</sub>. If ζ = z−z′ ∈ R𝒟 is a frequency of $`\langle U_h^\sharp,(U_l^\sharp)^{\tau_0}\rangle`$ for a pair of A, then $`|g-g_A|,|g'-g_A|\le CR`$ and by (2.2) $`|𝐧_A\cdot\zeta|=C_i|(2g_A-g-g')\cdot\zeta+w-w'|\le C_5C_iR^2`$ (as s ≤ R). Let ψ ∈ C<sub>c</sub><sup>∞</sup>(𝐑), ψ = 1 on [−C<sub>5</sub>,C<sub>5</sub>],
```math
\hat K_A(\zeta)=\hat M(\zeta/R)\,\psi\big(𝐧_A\cdot\zeta/(C_iR^2)\big),\qquad L_A=|K_A|.
```
Then $`M_R*\langle U_h^\sharp,(U_l^\sharp)^{\tau_0}\rangle=K_A*\langle U_h^\sharp,(U_l^\sharp)^{\tau_0}\rangle`$ for these pairs, and ‖L<sub>A</sub>‖<sub>1</sub> ≤ C.

**Lemma 5.3.** $`L_A*|U_h^\sharp|^2\le C_\delta W_R*|U_h^\sharp|^2`$ for every window h occurring in A, with C<sub>δ</sub> independent of C<sub>i</sub>.

*Proof.* $`K_A(x)=\int M_R\big(x-\alpha𝐧_A/(C_iR^2)\big)\check\psi(\alpha)d\alpha`$. So we need to bound $`|U_{h,𝖺}(x-\alpha𝐧_A/(C_iR^2))|^2`$. Fix ω (the variable of F), 𝖺 and a word W, and consider the components of U<sub>h,𝖺</sub> with these data and all v ∈ 𝐑. Their spectra lie in the set of the z ∈ ⋃<sub>θ</sub> θ<sup>ω</sup> with |z−𝖺|<sub>∞</sub> ≤ δR, |g(z)−h|<sub>∞</sub> ≤ δR. Let z<sub>0</sub> be a point of this set, g<sub>0</sub> = g(z<sub>0</sub>), w<sub>0</sub> = w(z<sub>0</sub>), ζ = (z−z<sub>0</sub>)/R; so |ζ| ≤ Cδ on the spectra. The identity (2.2), in the form
$`(e_i+2C_ig_0)\cdot(z-z_0)+C_i(z-z_0)^TB(z-z_0)=C_i(w-w_0)`$, gives
```math
\frac{𝐧_A\cdot(z-z_0)}{C_iR^2}=2\,\frac{g_A-g_0}R\cdot\zeta-\zeta^TB\zeta+\frac{w-w_0}{R^2}.
```
So the translation by −α𝐧<sub>A</sub>/(C<sub>i</sub> R<sup>2</sup>) is, up to a unimodular constant, the composition of a multiplier e(−α(…)) of a function of ζ with bounded derivatives, which may be multiplied by a cutoff and then has a kernel $`\le C_\delta(1+|\alpha|)^CR^n(1+R|y|)^{-H-n-1}`$, and of e(−αw/R<sup>2</sup>), which replaces v by v−αεs<sup>2</sup>/R<sup>2</sup>. By Cauchy-Schwarz, (3.2) and summation over
the components and 𝖺, $`|U_h^\sharp(x-\alpha𝐧_A/(C_iR^2))|^2\le C_\delta(1+|\alpha|)^C\int R^n(1+R|y|)^{-H-n-1}|U_h^\sharp(x-y)|^2dy`$. Integrate against |M<sub>R</sub>| and |ψ̌|. □

### 5.5 Weighted orthogonality

Fix a colour, a layer ω, a scale R and an *arbitrary* set 𝒬 of pairs of 𝒫<sub>R</sub> which belong to this colour and layer. For a parent A let d<sub>A</sub> be the sum of the $`\langle U_h^\sharp,(U_l^\sharp)^{\tau_0}\rangle`$ over τ<sub>0</sub> and over the pairs of 𝒬 assigned to A, and a<sub>A</sub> the sum of the |U<sub>h</sub><sup>♯</sup>|<sup>2</sup> over the windows occurring in these pairs. So |d<sub>A</sub>| ≤ C<sub>δ</sub> a<sub>A</sub>. Let
$`T_{𝒬}=\sum_AK_A*d_A`$. By (5.4), M<sub>R</sub>\*u is the sum of the T<sub>𝒬</sub> over all colours and layers, if 𝒬 is always the full set.

**Lemma 5.4.** Let ω<sup>\*</sup> = ω, or ω<sup>\*</sup> = min(ω,β) if F is (𝒟,β)-light at a scale r<sub>+</sub> ≥ R. If Σ<sub>R</sub> ≥ W<sub>R</sub>\*u, then
```math
\int\Sigma_R^{q-2}|T_{𝒬}|^2dx\le C_\delta(\omega^*)^{q-1}\sum_A𝔪(A)^{1-q}\int a_A^{q-2}|d_A|^2dx .
```

*Proof.* If K̂<sub>A</sub>(ζ) ≠ 0 and D = ζ/R, then D ∈ 𝒟 and $`|2D\cdot g_A+D_i/C_i|\le CR`$. So by Lemma 5.2(a), Cauchy-Schwarz at each frequency and Plancherel, $`\int|\sum_AK_A*b_A|^2\le C\sum_AY_A^{-1}\int|b_A|^2`$ with Y<sub>A</sub> = 𝔪(A)/ω<sup>\*</sup>, for arbitrary b<sub>A</sub> ∈ L<sup>2</sup>. By Lemma 5.3, (5.3) and W<sub>R</sub>\*W<sub>R</sub> ≤ CW<sub>R</sub>,
```math
\sum_AL_A*a_A\le C_\delta\sum_hW_R*|U_h^\sharp|^2\le C_\delta W_R*u\le C_\delta\Sigma_R .
```
For v > 0 let $`d_A=\frac{vY_A}{vY_A+a_A}d_A+\frac{a_A}{vY_A+a_A}d_A=:l_A+k_A`$, and read |k<sub>A</sub>|<sup>2</sup>/a<sub>A</sub> as 0 where a<sub>A</sub> = 0 (there d<sub>A</sub> = 0). Then
```math
\frac{|T_{𝒬}|^2}{v+\Sigma_R}\le\frac2v\Big|\sum K_A*l_A\Big|^2+\frac2{\Sigma_R}\Big|\sum K_A*k_A\Big|^2,\qquad\Big|\sum K_A*k_A\Big|^2\le\Big(\sum L_A*a_A\Big)\Big(\sum L_A*\frac{|k_A|^2}{a_A}\Big).
```
Integration in x gives $`\int\frac{|T_{𝒬}|^2}{v+\Sigma_R}\le C_\delta\sum_A\int\big(\frac{|l_A|^2}{vY_A}+\frac{|k_A|^2}{a_A}\big)\le C_\delta\sum_A\int\frac{|d_A|^2}{vY_A+a_A}`$. Multiply by v<sup>q−2</sup> and integrate over v ∈ (0,∞); since 1 < q < 2, $`\int_0^\infty\frac{v^{q-2}dv}{v+a}=c_qa^{q-2}`$ and $`\int_0^\infty\frac{v^{q-2}dv}{vY+a}=c_qY^{1-q}a^{q-2}`$. □

### 5.6 The cost of a pair

Let (h,l) be assigned to A. We now denote by h the window of the pair with labels in A<sub>+</sub> and by l the one with labels in A<sub>−</sub> (this may change the order in the pair). As q < 2, $`a_A^{q-2}|U_h^\sharp|^2|U_l^\sharp|^2\le|U_h^\sharp|^{p-2}|U_l^\sharp|^2`$, and by Hoelder's inequality, (5.2) and (q−1)/q = 1/q′
```math
𝔪(A)^{1-q}\!\int|U_h^\sharp|^{p-2}|U_l^\sharp|^2\le CK\Big(\frac{m_h}{𝔪(A)}\Big)^{(q-1)/q'}X^{1/q'}E_l^{1/q},\qquad X:=\frac{m_l}{𝔪(A)}E_h\le x_A\,𝔢(A_+).\qquad(5.7)
```
Since each A has at most C<sub>δ</sub> pairs, Hoelder's inequality and Lemma 5.2(b) give for each colour and layer, for the sum over all pairs of all scales,
```math
\sum X\le C_\delta E(F),\qquad\sum E_l\le C_\delta E(F),\qquad\sum m_l\le C_\delta,\qquad\sum X^{1/q'}E_l^{1/q}\le C_\delta E(F).\qquad(5.8)
```

*Proof of Proposition 5.1.* By Lemma 5.4, (5.7) and (5.8) the part T<sub>R</sub><sup>ω</sup> of M<sub>R</sub>\*u which belongs to a colour and a layer ω satisfies $`\sum_{R\le r_+}\int\Sigma_R^{q-2}|T_R^\omega|^2\le C_\delta\min(\omega,\beta)^{q-1}KE(F)`$. Sum over the finitely many colours and over the layers, with the weights $`\eta_\omega=\min(1,\omega/\beta)^{(q-1)/2}`$, ∑<sub>ω</sub> η<sub>ω</sub> ≤ C log(2/β): by Cauchy-Schwarz
the left side of the proposition is at most $`C_\delta\log(2/\beta)\sum_\omega\eta_\omega^{-1}\min(\omega,\beta)^{q-1}KE(F)\le C_\delta\beta^{q-1}\log^2(2/\beta)KE(F)`$. □

## 6. Raising the rank: proof of Proposition 2.3

### 6.1 The first system

*Proof of Proposition 2.3(a).* Let F = ∑f<sub>c</sub> be as in (2.1). Let A = A(n,L,A<sub>0</sub>,κ) be large, $`z=(-\eta/A^2,\xi/A)\in𝐑\times𝐑^{n-1}`$, C<sub>1</sub> = 1, γ = 0, c = 0, B = diag(0,1,…,1). Then g(z) = (0,ξ/A), w(z) = (|ξ|<sup>2</sup>−η)/A<sup>2</sup>, and (S1)-(S3) hold with 𝐯 = e<sub>1</sub>, b<sub>1</sub> = 1. Let s = Λρ/(2A) and
g<sub>c</sub> = (0,c/A). Since Λρ ≤ 1 and A ≥ 1/(2κ), s ≤ κ [editor, B 4]. If Λ is large, then $`|w|\le A_0\rho^2/A^2\le\varepsilon s^2`$, |g−g<sub>c</sub>| ≤ Lρ/A ≤ λs and $`|z-z'|\ge(|c-c'|-2L\rho)/A\ge s|c-c'|/(\Lambda\rho)`$ on the caps, and the remaining parts of (W1)-(W4) are clear. In the coordinates u = (ξ−c)/ρ, $`\tau_0=(\eta-|c|^2-2c\cdot(\xi-c))/\rho^2`$ we have
$`w/(\varepsilon s^2)=4(|u|^2-\tau_0)/(\varepsilon\Lambda^2)`$, and the cap is contained in the box |u| ≤ L, |τ<sub>0</sub>| ≤ L<sup>2</sup>+A<sub>0</sub>. Take a smooth cutoff which is 1 on this box and is a fixed function of u/L and τ<sub>0</sub>/(L<sup>2</sup>+A<sub>0</sub>). If Λ<sup>2</sup> ≥ 4(L<sup>2</sup>+A<sub>0</sub>)/ε, then the symbol e(vw/(εs<sup>2</sup>)) times this cutoff, as a function of u/L and
τ<sub>0</sub>/(L<sup>2</sup>+A<sub>0</sub>), has derivatives of order j ≤ n bounded by C(1+|v|)<sup>j</sup>. By Plancherel and the Cauchy-Schwarz inequality with the weight (1+|x|/(1+|v|))<sup>n</sup> its kernel has L<sup>1</sup> norm ≤ C(1+|v|)<sup>n/2</sup>, where C depends on n only. Hence ‖f<sub>c</sub>‖<sub>\*</sub> ≤ C‖f<sub>c</sub>‖<sub>∞</sub>, and by the definition of M<sub>1</sub> and homogeneity
$`\int|F|^p\le M_1m(F)^{q-1}E(F)\le CM_1m^{q-1}E`$. □

From now on let 1 ≤ r < n and suppose that b<sub>r</sub> is already chosen. We fix a system of rank r with m(F<sub>i</sub>) ≤ 1; E = ∑E(F<sub>i</sub>), $`V=\mathrm{span}(e_{r+1},\dots,e_n)`$. By (S1) we may fix an index i ≤ r with C<sub>i</sub> = 1; it keeps this meaning until the end of Section 6. The letters k denote the other indices in {1,…,r} (for r = 1 there are none, and
all sums and products over k are to be dropped). R ≤ 1 always.

### 6.2 The energy argument

We use Section 4 with N = r, w = q/r, u<sub>j</sub> = |U(F<sub>j</sub>; μ)|<sup>2</sup>. (If some F<sub>j</sub> ≡ 0, there is nothing to prove; so let all F<sub>j</sub> ≢ 0 [editor, B 5].) By (1.1), (r−1)w < 1; q<sub>1</sub> = q and κ<sub>0</sub> = 0, so G(z) = z, Φ = ∏<sub>j</sub> f<sub>j</sub><sup>q/r</sup>. By Lemma 3.4, (4.1) holds with w<sub>0</sub> = s<sup>2</sup> and an absolute constant C<sub>0</sub>, if μ = μ<sub>0</sub> and κ ≤ c<sub>1</sub>μ. We have $`\int\prod_j|F_j|^{p/r}\le C\int\Phi(0)`$ and $`\int S_0^q\le C\sum_j\int|U(F_j)|^p\le CKE`$.
Apply Corollary 4.8 with ζ = ½, t<sub>1</sub> = 0, t<sub>2</sub> = s<sup>−2</sup>, j(t,x) = i; the condition H<sub>1</sub>s<sup>2</sup> ≤ 1 holds if κ is small. The numbers c<sub>1</sub>′, C<sub>ζ</sub>, G<sub>0</sub>, H<sub>1</sub> and the list ℒ depend on n, p only. For ν ∈ (0,1/r) let 𝒴 be the set where min<sub>j</sub> f<sub>j</sub> < νS.

By (4.4) and Lemma 3.5(b), $`\int\Phi(t_2)+ℰ(t_2)\le C\int S(t_2)^q\le C\int S(t_2)\le CE`$.

If f<sub>l</sub> < νS for some l, and 0 < γ < min(q/r,1), then $`\Phi\le\nu^{q/r-\gamma}S^q(f_j/S)^\gamma`$ for *each* j (for j = l from $`\Phi\le S^q(f_l/S)^{q/r}`$, for j ≠ l from $`\Phi\le S^q(f_l/S)^{q/r}(f_j/S)^{q/r}`$). So by Lemma 3.1 $`\iint_{𝒴}\Phi D^2dx\frac{dt}t\le C\nu^{q/r-\gamma}KE`$.

Let Ω<sub>t</sub> be the set of the x for which (4.8) holds and f<sub>j</sub>(t,x) ≥ νS(t,x) for all j. There $`\Phi f_i^{-2}\le\nu^{-2}S^{q-2}`$. As ℰ(0) < ∞, we have shown, with γ<sub>1</sub> = γ<sub>1</sub>(n,p) > 0,
```math
\int\prod_{j\le r}|F_j|^{p/r}dx\le(C+C\nu^{\gamma_1}K)E+C_\nu\sum_{M\inℒ}\int_0^{s^{-2}}\!\!\int_{\Omega_t}S^{q-2}|M_t*u_i|^2dx\frac{dt}t .
```
Write t = R<sup>−2</sup>, so M<sub>t</sub> = M<sub>R</sub> in the notation of Section 5, and $`\frac{dt}t=2\frac{dR}R`$. Proposition 2.3(b) follows if for all M ∈ ℒ and ν, τ′ ∈ (0,1), uniformly in ϱ ∈ [1,2),
```math
\sum_{R\inℛ_\varrho}\int_{\Omega_t}S(t,x)^{q-2}|M_R*u_i|^2dx\le(\tau'K+C_{\nu,\tau'}M_{r+1})E\qquad(t=R^{-2}),\qquad(6.1)
```
where M<sub>r+1</sub> belongs to the given tolerances. (Choose ν and then τ′.) Fix M and ϱ. After a finite smooth partition of M̂ we may assume that M̂ ∈ C<sub>c</sub><sup>∞</sup>(𝒟) for a closed ball 𝒟 with
```math
|D|\le C,\quad|D_V|\ge c,\quad D\cdot BD'\ge c\qquad(D,D'\in𝒟),\qquad(6.2)
```
because D·BD ≥ |D<sub>V</sub>|<sup>2</sup> (Lemma 2.5(c)) and ‖B‖ ≤ b<sup>−1</sup>. We use Section 5 for the wave F<sub>i</sub>, with β = 1. Let H ≥ n+2G<sub>0</sub>+1. By (3.1) and (4.8), and by (5.3)
```math
W_R*u_i\le Cf_i(t,\cdot)\le CS(t,\cdot),\qquad\sum_h|U_h^\sharp|^2\le C_\delta S(t,\cdot)\qquad\text{on }\Omega_t .\qquad(6.3)
```
So $`S^{q-2}\le C\Sigma_R^{q-2}`$ on Ω<sub>t</sub> for $`\Sigma_R:=S(t,\cdot)+W_R*u_i`$. δ ≤ δ<sub>0</sub> is a small constant, which will be chosen in 6.5 depending on n, p, b<sub>r</sub> and the tolerances of rank r+1. As in 5.6, h denotes the window of a pair with labels in A<sub>+</sub> and l the one with labels in A<sub>−</sub>. By Lemma 5.4, (5.7), (5.8) (and the triangle inequality over the colours and layers) the
following pairs contribute at most $`\frac{\tau'}2KE`$ to (6.1), if ω<sub>\*</sub>, then α<sub>1</sub> and 1/Y are small enough, depending on δ, τ′ and n, p, b<sub>r</sub>:

(a) the pairs in layers ω < ω<sub>\*</sub> (cost ≤ C<sub>δ</sub> ω<sub>\*</sub><sup>q−1</sup> KE);

(b) the pairs in layers ω ≥ ω<sub>\*</sub> with m<sub>h</sub> ≤ α<sub>1</sub>𝔪(A) (cost $`\le C_{\delta,\omega_*}\alpha_1^{(q-1)/q'}KE`$);

(c) the pairs in layers ω ≥ ω<sub>\*</sub> with E<sub>l</sub> ≥ YX or X ≥ YE<sub>l</sub>; here $`X^{1/q'}E_l^{1/q}\le Y^{-1/q'}E_l`$ or ≤ Y<sup>−1/q</sup> X, so the cost is $`\le C_{\delta,\omega_*}Y^{-\min(1/q,1/q')}KE`$.

### 6.3 The retained pairs

Let 𝒫<sub>R</sub>′ be the set of the other pairs at the scale R. For them ω ≥ ω<sub>\*</sub>, m<sub>h</sub> > α<sub>1</sub>𝔪(A) and Y<sup>−1</sup>X < E<sub>l</sub> < YX, where X = m<sub>l</sub> E<sub>h</sub>/𝔪(A). Since m<sub>h</sub>, m<sub>l</sub> ≤ 𝔪(A), this gives
```math
\frac{E_l}{m_l}\le Y\frac{E_h}{m_h},\qquad\frac{m_l}{m_h}E_h\le\alpha_1^{-1}YE_l,\qquad m_l\le\alpha_1^{-1}m_h.\qquad(6.4)
```
C′ denotes constants which may depend on δ, ω<sub>\*</sub>, α<sub>1</sub>, Y. Let $`a_R=\sum_{𝒫_R'}m_l`$, $`e_R=\sum_{𝒫_R'}E_l`$, $`c_{hl}=\sqrt{m_hm_l}`$, $`V_h=|U_h^\sharp|/\sqrt{m_h}`$, $`V_l=|U_l^\sharp|/\sqrt{m_l}`$. By (5.8), and since there are at most C′ colours and layers ≥ ω<sub>\*</sub>,
```math
\sum_Ra_R\le C',\qquad\sum_Re_R\le C'E,\qquad\sum_{𝒫_R'}c_{hl}\le C'\sqrt{a_R}.\qquad(6.5)
```
Let T<sub>R</sub> be the sum of the $`K_A*\langle U_h^\sharp,(U_l^\sharp)^{\tau_0}\rangle`$ (or of the $`K_A*\langle U_l^\sharp,(U_h^\sharp)^{\tau_0}\rangle`$, according to the order in the pair) over 𝒫<sub>R</sub>′ and τ<sub>0</sub>, and T<sub>R</sub><sup>0</sup>(x) the same sum of integrals over y, restricted to the y with $`V_h(x-y),V_l(x-y)\le H_0\sqrt{S(t,x)}`$ ("kept").

*Discarded part.* On Ω<sub>t</sub>, by Cauchy-Schwarz, Lemma 5.3 and (6.3), $`|T_R-T_R^0|^2\le C_\delta S\sum_{𝒫_R'}\int L_A(y)|U_l^\sharp(x-y)|^21_{disc}dy`$, and on the discarded set $`S^{q-1}\le H_0^{2-p}(V_h^{p-2}+V_l^{p-2})(x-y)`$. By Hoelder's inequality, (5.2) and (6.4)
```math
\int_{\Omega_t}S^{q-2}|T_R-T_R^0|^2\le C_\delta KH_0^{2-p}\sum_{𝒫_R'}\Big[\Big(\frac{m_l}{m_h}E_h\Big)^{1/q'}E_l^{1/q}+E_l\Big]\le C'KH_0^{2-p}e_R .
```
Moreover $`|T_R^0|\le C_\delta H_0^2S\sum c_{hl}\le C'H_0^2S\sqrt{a_R}`$ on Ω<sub>t</sub>.

*The other families.* For k ≠ i, k ≤ r, we use windows of the same size for U(F<sub>k</sub>; μ) at the scale R and write h<sub>k</sub> for them; U<sub>h<sub>k</sub>,𝖺</sub>, U<sub>h<sub>k</sub></sub><sup>♯</sup>, m<sub>h<sub>k</sub></sub>, E<sub>h<sub>k</sub></sub> are defined with U(F<sub>k</sub>; μ), and windows with m<sub>h<sub>k</sub></sub> = 0 are dropped. Let J<sub>t</sub> be as in 3.1, t = R<sup>−2</sup>; Ĵ<sub>t</sub> is supported in {|ζ| ≤ CR}. For each ω, the convolution with J<sub>t</sub> couples each (h<sub>k</sub>,𝖺) with at most C<sub>δ</sub> others, so
```math
f_k(t,\cdot)\le CJ_t*u_k\le C_{6}\sum_{h_k}m_{h_k}W_{h_k}^2,\qquad W_{h_k}^2:=m_{h_k}^{-1}J_t*|U_{h_k}^\sharp|^2,\qquad\int W_{h_k}^p\le CKE_{h_k}/m_{h_k},
```
C<sub>6</sub> = C<sub>6</sub>(δ). Let Exc = Exc<sub>R</sub> ⊂ Ω<sub>t</sub> be the set where $`\sum_{h_k}m_{h_k}W_{h_k}^21_{\{W_{h_k}>H_1'\sqrt S\}}>\frac\nu{2C_{6}}S`$ for some k. There $`S^q\le C_{\nu,\delta}H_1'^{2-p}\sum_k\sum_{h_k}m_{h_k}W_{h_k}^p`$, so $`\int_{\rm Exc}S^q\le C_{\nu,\delta}H_1'^{2-p}KE`$ and
```math
\sum_R\int_{\rm Exc}S^{q-2}|T^0_R|^2\le C'H_0^4\sum_Ra_R\int_{\mathrm{Exc}_R}S^q\le C'C_{\nu,\delta}H_0^4H_1'^{2-p}KE .
```
Let $`𝗉=\frac p{r+1}\le2`$. On Ω<sub>t</sub>∖Exc, since f<sub>k</sub> ≥ νS, the terms with W<sub>h<sub>k</sub></sub> ≤ H<sub>1</sub>′√S have a sum $`\ge\frac\nu{2C_{6}}S`$, and so $`1\le C_{\nu,\delta,H_1'}S^{-𝗉/2}\sum_{h_k}m_{h_k}W_{h_k}^{𝗉}`$ for each k.
Also $`|T_R^0(x)|^2\le C'\sqrt{a_R}\sum_{𝒫_R'}c_{hl}\int L_A(y)V_h^2V_l^2(x-y)1_{kept}dy`$, and $`V_h^2V_l^2\le(H_0^2S)^{2-𝗉}V_h^{𝗉}V_l^{𝗉}`$ on the kept set. The total power of S is $`q-2+2-𝗉-(r-1)\frac{𝗉}2=0`$. Hence (with C″ depending on $`\delta,\nu,\omega_*,\alpha_1,Y,H_0,H_1'`$)
```math
\int_{\Omega_t\setminus\mathrm{Exc}}S^{q-2}|T_R^0|^2\le C''\sqrt{a_R}\sum_{𝒫_R'}c_{hl}\sum_{(h_k)_{k}}\Big(\prod_{k}m_{h_k}\Big)\sup_y\int V_h^{𝗉}(x-y)V_l^{𝗉}(x-y)\prod_{k}W_{h_k}^{𝗉}(x)dx .\qquad(6.6)
```

**Lemma 6.1.** There is b<sub>r+1</sub> ∈ (0,b<sub>r</sub>], depending on n, p, b<sub>r</sub> only, such that the following holds for the systems of rank r+1 with this constant, if δ, κ, ε, λ are small enough, depending on n, p, b<sub>r</sub> and the tolerances κ′, ε′, λ′ of rank r+1. For all windows h, l of the family i at a scale R for which there are ω and z, z′ in the spectra
of U<sub>h</sub><sup>ω</sup>, U<sub>l</sub><sup>ω</sup> with z′−z ∈ R𝒟 or z−z′ ∈ R𝒟, all windows h<sub>k</sub> of the families k at the same scale, and all y
```math
\int V_h^{𝗉}(x-y)V_l^{𝗉}(x-y)\prod_{k}W_{h_k}^{𝗉}(x)dx\le C_\delta M_{r+1}(\kappa',\varepsilon',\lambda')\Big(\frac{E_h}{m_h}+\frac{E_l}{m_l}+\sum_{k}\frac{E_{h_k}}{m_{h_k}}\Big).
```

*Proof of (6.1) from Lemma 6.1.* By (6.4), $`c_{hl}\big(\frac{E_h}{m_h}+\frac{E_l}{m_l}\big)=\sqrt{\tfrac{m_l}{m_h}E_h}\sqrt{E_h}+\sqrt{\tfrac{m_h}{m_l}E_l}\sqrt{E_l}\le C'\sqrt{E_hE_l}`$, and $`\sum_{𝒫_R'}\sqrt{E_hE_l}\le C_\delta(Ee_R)^{1/2}`$; also $`\sum_{h_k}m_{h_k}\le C`$ and $`\sum_{h_k}E_{h_k}\le CE`$. So the sum of (6.6) over R is at most
```math
C''M_{r+1}\sum_R\big(\sqrt{a_Re_RE}+a_RE\big)\le C''M_{r+1}E .
```
Choose H<sub>0</sub> large, then H<sub>1</sub>′ large, to make the coefficients of KE in the discarded and exceptional parts small compared with τ′. □

### 6.4 Two principal windows and the others

It remains to prove Lemma 6.1. From now on the constants C, c depend on n, p, b<sub>r</sub> only (not on δ or the tolerances), C<sub>δ</sub> also on δ; δ, κ, ε, λ are small. If windows as in the lemma exist, then cR ≤ |z−z′| ≤ κ, so
```math
R\le C\kappa.\qquad(6.7)
```

*1. Coordinates.* Take ω, z, z′ as in the lemma and put g<sub>i</sub> = g<sup>ω</sup>(z), g<sub>r+1</sub> = g<sup>ω</sup>(z′), so
```math
g_{r+1}-g_i=RBd_0,\qquad d_0=(z'-z)/R,\quad|d_0|\le C,\ |(d_0)_V|\ge c.\qquad(6.8)
```
(g<sub>i</sub> and g<sub>r+1</sub> belong to the *same* family i; the window l will get the new index r+1.) For each k let g<sub>k</sub> be the label of some θ ∈ Θ<sub>h<sub>k</sub></sub>. By (S3) all g<sub>ι</sub>, ι ≤ r+1, are orthogonal to 𝐯, and |g<sub>ι</sub>| ≤ 2κ. By the definition of the windows, on the spectra of *all* components of U<sub>h</sub>, U<sub>l</sub>, U<sub>h<sub>k</sub></sub> the function g<sup>ω′</sup>(·) has distance
≤ CδR from g<sub>i</sub>, g<sub>r+1</sub>, g<sub>k</sub> respectively. Let 𝐧<sub>ι</sub> = e<sub>ι</sub> + 2C<sub>ι</sub> g<sub>ι</sub> for ι ≤ r, let N<sub>0</sub> be the n×n matrix with the rows $`𝐧_1,..,𝐧_r,e_{r+1},..,e_n`$, and
```math
𝒰=N_0^{-1}\,\mathrm{diag}(1,..,R,..,1)\quad(\text{entry }R\text{ at the place }i),\qquad𝐧=𝐧_i/R^2 .\qquad(6.9)
```
N<sub>0</sub> = 1+O(κ), so ‖N<sub>0</sub><sup>−1</sup>‖, ‖𝒰‖ ≤ 2. All constants are independent of h, l, h<sub>k</sub>, R, ω.

*2. The windows h, l.* The integral in the lemma does not change if x is replaced by x+v𝐧; we average over v ∈ [0,1]. Let 𝖺 ∈ δR𝐙<sup>n</sup>. The identity (2.2) with C<sub>i</sub> = 1, which holds for all pairs of points of 𝐑<sup>n</sup>, gives for z ∈ 𝐑<sup>n</sup>
```math
𝐧\cdot(z-𝖺)=\varsigma(z)-\frac{w(𝖺)}{R^2},\qquad\varsigma(z):=\frac{w(z)}{R^2}-\frac{\big((g(z)-g_i)+(g(𝖺)-g_i)\big)\cdot(z-𝖺)}{R^2}.\qquad(6.10)
```
Hence U<sub>h,𝖺</sub>(x+v𝐧) is, up to a unimodular constant for each component, obtained from U<sub>h,𝖺</sub>(x) by the multiplier e(vς(D)). On the spectrum of U<sub>h,𝖺</sub> we have |w|/R<sup>2</sup> ≤ ε and $`|z-𝖺|,|g(z)-g_i|,|g(𝖺)-g_i|\le C\delta R`$, so |ς| ≤ C(δ+ε). For the window l the same formulas hold (with the same g<sub>i</sub> and
𝐧), now with $`|g(z)-g_i|,|g(𝖺)-g_i|\le CR`$, and again |ς| ≤ C(δ+ε). The second part of ς is a smooth function of (z−𝖺)/(δR) with bounded derivatives (it depends also on 𝖺 and ω); multiplied by a cutoff in (z−𝖺)/(δR) it gives symbols as in the general form of Lemma 2.2(c). e(vw/R<sup>2</sup>) is a modulation as in
Lemma 2.2(b), as εs<sup>2</sup> ≤ R<sup>2</sup>. By $`\sup_{[0,1]}|P|^2\le2\int_0^1(|P|^2+|P'|^2)`$,
```math
\sup_{0\le v\le1}|U_h^\sharp(x+v𝐧)|^2\le C|U_h^\flat(x)|^2,\qquad\sup_{0\le v\le1}|U_l^\sharp(x+v𝐧)|^2\le C|U_l^\flat(x)|^2,
```
where U<sub>h</sub><sup>♭</sup> has the components e(vς(D))U<sub>h,𝖺</sub> and ς(D)e(vς(D))U<sub>h,𝖺</sub>, 𝖺 ∈ δR𝐙<sup>n</sup>, v ∈ [0,1]. By Lemma 2.2, U<sub>h</sub><sup>♭</sup> is a wave with mass ≤ Cm<sub>h</sub> and energy ≤ CE<sub>h</sub>; similarly for l. If z<sub>1</sub>, z<sub>2</sub> belong to the spectrum of the same component of U<sub>h</sub><sup>♭</sup> or of U<sub>l</sub><sup>♭</sup>, then
```math
|z_1-z_2|\le C\delta R,\qquad|𝐧\cdot(z_1-z_2)|\le C(\delta+\varepsilon).\qquad(6.11)
```

*3. The windows h<sub>k</sub>.* After taking the two suprema we have to bound $`\int_0^1\prod_kW_{h_k}^{𝗉}(x+v𝐧)dv`$. There are r−1 factors, and $`(r-1)\frac{𝗉}2=\frac{r-1}{r+1}q\le1`$, because $`q<\frac{n-1}{n-2}\le\frac{r+1}{r-1}`$ for 2 ≤ r ≤ n−1. So by Hoelder's inequality this is at most $`\prod_k\big(\int_0^1W_{h_k}^2(x+v𝐧)dv\big)^{𝗉/2}`$. Let Ξ ≥ 1<sub>[0,1]</sub> be a
Schwartz function on 𝐑 with Ξ̂ supported in (−δ,δ) (its integral depends on δ), and let φ<sub>ν</sub>(z) = φ(𝐧·z/δ−ν), ν ∈ 𝐙, be a smooth partition of unity. As a function of v, $`\varphi_\nu(D)U_{h_k,𝖺}(x+v𝐧)`$ has frequencies in {|·−δν| ≤ Cδ}, so the functions with |ν−ν′| ≥ C are orthogonal
with respect to Ξdv. Hence
```math
\int_0^1W^2_{h_k}(x+v𝐧)dv\le\frac C{m_{h_k}}\sum_{\nu,𝖺}\int\!\!\int|\varphi_\nu(D)U_{h_k,𝖺}(x+v𝐧-y')|^2J_t(y')dy'\,\Xi(v)dv=:\frac C{m_{h_k}}|U_{h_k}^\flat(x)|^2 ,
```
where the components of U<sub>h<sub>k</sub></sub><sup>♭</sup> are indexed by ν, 𝖺, y′, v (and the old variables). For fixed x, y′, 𝖺 and θ, the one-dimensional case of Lemma 2.2(c), applied in the variable v, bounds the sum over ν by an average over v of the values without the φ<sub>ν</sub>. So the pieces of U<sub>h<sub>k</sub></sub><sup>♭</sup> have ‖·‖<sub>\*</sub>≤ C<sub>δ</sub>‖u<sub>θ</sub>‖<sub>\*</sub> and L<sup>2</sup> norms
≤ C<sub>δ</sub>‖u<sub>θ</sub>‖<sub>2</sub>, and U<sub>h<sub>k</sub></sub><sup>♭</sup> is a wave of index k with mass ≤ C<sub>δ</sub> m<sub>h<sub>k</sub></sub>, energy ≤ C<sub>δ</sub> E<sub>h<sub>k</sub></sub>. (Here it is important that the ν are coordinates of the Hilbert space; as separate waves they would not have additive masses.) (6.11) holds for the components of U<sub>h<sub>k</sub></sub><sup>♭</sup> too.

So the integral in the lemma is at most $`C\int(m_h^{-1/2}|U_h^\flat|)^{𝗉}(m_l^{-1/2}|U_l^\flat|)^{𝗉}\prod_k(m_{h_k}^{-1/2}|U_{h_k}^\flat|)^{𝗉}`$, where the first two functions are translated by y.

### 6.5 The new system

*1. The matrix Γ.* Let B′ = 𝒰<sup>T</sup> B 𝒰 and
```math
𝖧_\iota=e_\iota\quad(\iota\le r),\qquad𝖧_{r+1}=e_i+2\,𝒰^TBd_0 .
```
For x ∈ V, $`𝒰x=N_0^{-1}x=x+O(\kappa|x|)`$, and B is the identity on V. So for small κ the form x<sup>T</sup> B′x is ≥ ½|x|<sup>2</sup> on V, and the V-component of 𝖧<sub>r+1</sub> is 2(d<sub>0</sub>)<sub>V</sub>+O(κ), of length ≥ c. Let Z<sub>0</sub> be the space of the x ∈ 𝐑<sup>n</sup> with 𝖧<sub>ι</sub>·x = 0 for all ι ≤ r+1. It is a subspace of V of dimension
n−r−1. Let Γ be the n×n matrix with the columns γ<sub>1</sub>, …, γ<sub>n</sub>, where γ<sub>r+2</sub>, …, γ<sub>n</sub> is a B′-orthonormal basis of Z<sub>0</sub> and, for ι ≤ r+1, γ<sub>ι</sub> is the vector with
```math
𝖧_{\iota'}\cdot\gamma_\iota=\delta_{\iota\iota'}\ (\iota'\le r+1),\qquad\gamma_\iota^TB'y=0\ \text{ for all }y\in Z_0.\qquad(6.12)
```
It exists and is unique, because B′ is positive definite on Z<sub>0</sub>. ‖Γ‖ ≤ C: for ι ≤ r+1 there is a solution of the first part of (6.12) with |x| ≤ C (take x = e<sub>ι</sub>+x<sub>V</sub> if ι ≤ r and x = x<sub>V</sub> if ι = r+1, with x<sub>V</sub> a multiple of the V-component of 𝖧<sub>r+1</sub>), and subtracting its B′-orthogonal projection to Z<sub>0</sub> gives γ<sub>ι</sub>. If x = ΓZ, then
```math
Z_\iota=𝖧_\iota\cdot x\quad(\iota\le r+1),\qquad Z_\iota=\gamma_\iota^TB'x\quad(\iota>r+1),\qquad(6.13)
```
so ‖Γ<sup>−1</sup>‖ ≤ C. By (6.12) Γ<sup>T</sup> 𝖧<sub>ι</sub> = e<sub>ι</sub> for ι ≤ r+1.

*2. The new coordinates.* Put
```math
𝖯=R\,𝒰\,\Gamma,\qquad z=𝖯Z,\qquad g_{new}=\frac{𝖯^T(g-g_\iota)}{R^2}=\frac{\Gamma^T𝒰^T(g-g_\iota)}R,\qquad w_{new}=\frac w{R^2},\qquad(6.14)
```
with $`g_\iota=g_i,g_{r+1},g_k`$ for the functions $`U_h^\flat,U_l^\flat,U_{h_k}^\flat`$, which get the new indices ι = i, r+1, k. With x′ = 𝖯<sup>T</sup> x we have z·x = Z·x′; so in terms of x′ the functions have the frequencies Z. We verify that they form a system of rank r+1, up to normalisation, with the constants
```math
C_i^{new}=C_{r+1}^{new}=1,\qquad C_k^{new}=C_kR,\qquad𝐯^{new}=(C_1^{new},\dots,C_{r+1}^{new},0,\dots,0).
```

*Form of g<sub>new</sub>, w<sub>new</sub>.* $`g_{new}(Z)=B_{new}Z+const`$ with B<sub>new</sub> = Γ<sup>T</sup> B′Γ. The function w of a wave of index ι is the quadratic polynomial with gradient e<sub>ι</sub>/C<sub>ι</sub>+2g(z). So the gradient of w<sub>new</sub> with respect to Z is $`2g_{new}+𝖯^T(e_{\iota_0}/C_{\iota_0}+2g_\iota)/R^2`$ with ι<sub>0</sub> = ι for ι ≤ r and ι<sub>0</sub> = i for ι = r+1. Since
N<sub>0</sub> 𝒰 = diag(..R..), we have 𝒰<sup>T</sup> 𝐧<sub>k</sub> = e<sub>k</sub>, 𝒰<sup>T</sup> 𝐧<sub>i</sub> = R e<sub>i</sub> and $`𝒰^T(e_i+2g_{r+1})=𝒰^T(𝐧_i+2RBd_0)=R\,𝖧_{r+1}`$. So the second summand of the gradient is
```math
\frac{R\,\Gamma^TR\,𝖧_\iota}{R^2}=e_\iota\ \ (\iota\in\{i,r+1\}),\qquad\frac{R\,\Gamma^Te_k}{C_kR^2}=\frac{e_k}{C_k^{new}}\ \ (\iota=k).
```
Therefore the new functions have the form required for waves of the indices ι with the constants C<sub>ι</sub><sup>new</sup>. (S1) holds, since $`C_i^{new}=C_{r+1}^{new}=1`$.

*(W1).* |g<sub>new</sub>| ≤ Cδ. By (6.11), if Z<sub>1</sub>, Z<sub>2</sub> belong to one component and Δz = z<sub>1</sub>−z<sub>2</sub>, then ΔZ = Γ<sup>−1</sup>𝒰<sup>−1</sup>Δz/R; the i-th component of 𝒰<sup>−1</sup>Δz/R is $`𝐧_i\cdot\Delta z/R^2=𝐧\cdot\Delta z=O(\delta+\varepsilon)`$, and the other components are O(|Δz|/R) = O(δ); so |ΔZ| ≤ C(δ+ε). Let
s′ = β<sub>0</sub>s/R with a small constant β<sub>0</sub>. As s ≤ R, s′ ≤ β<sub>0</sub>. $`|w_{new}|\le\varepsilon s^2/R^2=\varepsilon\beta_0^{-2}s'^2`$. So (W1) and s′ ≤ κ′ hold with the tolerances κ′, ε′, if δ ≤ c κ′, β<sub>0</sub> ≤ min(κ′,c) and ε ≤ min(δ,ε′β<sub>0</sub><sup>2</sup>).

*(W2).* With the labels $`g_{new,\theta}=𝖯^T(g_\theta-g_\iota)/R^2`$ the error is $`\le C\lambda s/R=C\lambda\beta_0^{-1}s'\le\lambda's'`$, if λ ≤ cβ<sub>0</sub>λ′. *(W3).* |Δz| ≤ CR|ΔZ|, so $`|\Delta Z|\ge s\,\mathrm{dist}(\theta,\theta')/(CR)\ge s'\mathrm{dist}(\theta,\theta')`$ if β<sub>0</sub> ≤ c. *(W4)* holds with T<sub>new</sub> = T𝖯, the same for all families, and with the old
ζ<sup>ω</sup>, because the spectra of the new pieces are contained in the old ones. *Norms.* w<sub>new</sub>/(ε′s′<sup>2</sup>) is w/(εs<sup>2</sup>) times ε/(ε′β<sub>0</sub><sup>2</sup>) ≤ 1, so ‖·‖<sub>\*</sub> does not increase.

*(S2).* By the choice of Γ, $`e_{\iota'}^TB_{new}e_\iota=\gamma_{\iota'}^TB'\gamma_\iota=\delta_{\iota\iota'}`$ if ι > r+1; so B<sub>new</sub> e<sub>ι</sub> = e<sub>ι</sub> for ι > r+1.

*The kernel.* Since g<sub>ι</sub> ⊥𝐯, we have 𝐧<sub>ι</sub>·𝐯 = C<sub>ι</sub> for ι ≤ r, so N<sub>0</sub>𝐯 = 𝐯, and $`x_0:=R\,𝒰^{-1}𝐯=R\,\mathrm{diag}(..R^{-1}..)𝐯`$ is the vector with the components C<sub>k</sub> R at the places k, 1 at the place i and 0 at the places > r. By (6.13) Z = Γ<sup>−1</sup>x<sub>0</sub> has the components Z<sub>ι</sub> = C<sub>ι</sub><sup>new</sup> for
ι ≤ r, $`Z_{r+1}=𝖧_{r+1}\cdot x_0=1+2d_0\cdot B\,𝒰x_0=1+2R\,d_0\cdot B𝐯=1`$, and $`Z_\iota=\gamma_\iota^T𝒰^TB\,𝒰x_0=0`$ for ι > r+1. So
```math
\Gamma^{-1}𝒰^{-1}𝐯=R^{-1}𝐯^{new},\qquad𝖯𝐯^{new}=R^2𝐯,\qquad B_{new}𝐯^{new}=0.\qquad(6.15)
```

*The bounds.* $`\|B_{new}\|\le\|\Gamma\|^2\|𝒰\|^2\|B\|\le C`$. Let Z⊥𝐯<sup>new</sup> and write 𝒰ΓZ = τ𝐯+e with e⊥𝐯. Then $`Z^TB_{new}Z=e^TBe\ge b_r|e|^2`$. By (6.15) $`Z=\tau R^{-1}𝐯^{new}+\Gamma^{-1}𝒰^{-1}e`$, so Z is the orthogonal projection of Γ<sup>−1</sup>𝒰<sup>−1</sup>e to (𝐯<sup>new</sup>)<sup>⊥</sup>.
By (6.9) $`𝒰^{-1}e=\frac{𝐧_i\cdot e}Re_i+O(|e|)`$. By (6.13), Γ<sup>−1</sup>e<sub>i</sub> has the components δ<sub>ιi</sub> for ι ≤ r, 1 + 2d<sub>0</sub>·B 𝒰e<sub>i</sub> for ι = r+1 and γ<sub>ι</sub><sup>T</sup> 𝒰<sup>T</sup> B 𝒰e<sub>i</sub> for ι > r+1; as $`𝒰e_i=RN_0^{-1}e_i=O(R)`$, we get $`\Gamma^{-1}e_i=e_i+e_{r+1}+O(R)=𝐯^{new}+O(R)`$. Therefore
$`\Gamma^{-1}𝒰^{-1}e=\frac{𝐧_i\cdot e}R𝐯^{new}+O(|e|)`$ and |Z| ≤ C|e|. So $`Z^TB_{new}Z\ge c|Z|^2`$. This proves (S2) with a constant b<sub>r+1</sub> ∈ (0,b<sub>r</sub>] which depends on n, p, b<sub>r</sub> only.

*(S3).* The constant term of g<sub>new</sub> is 𝖯<sup>T</sup>(γ<sup>ω</sup>−g<sub>ι</sub>)/R<sup>2</sup>, and by (6.15), for each vector a⊥𝐯, $`𝖯^Ta\cdot𝐯^{new}=a\cdot𝖯𝐯^{new}=R^2a\cdot𝐯=0`$. Apply this to a = γ<sup>ω</sup>−g<sub>ι</sub> and to a = g<sub>θ</sub>−g<sub>ι</sub>.

*Conclusion.* The change of variables x ↦ x′ multiplies the integral and all energies by the same Jacobian, and translations do not change the norms. So Lemma 6.1 follows from the definition of M<sub>r+1</sub>, applied to $`U_h^\flat/\sqrt{Cm_h}`$, $`U_l^\flat/\sqrt{Cm_l}`$, $`U_{h_k}^\flat/\sqrt{C_\delta m_{h_k}}`$. This completes the proof of Lemma 6.1 and of Proposition 2.3. □

*Order of the constants.* For r = 1, 2, …, n−1: μ, c<sub>1</sub>′, ℒ, G<sub>0</sub>, H<sub>1</sub>, H depend on n, p, r; then the balls 𝒟 and b<sub>r+1</sub>, depending also on b<sub>r</sub>. So b<sub>1</sub>, …, b<sub>n</sub> depend on n, p only. Given the tolerances of rank r+1 one chooses δ, β<sub>0</sub>, and then κ, ε, λ. For given τ one then chooses $`\nu,\tau',\omega_*,(\alpha_1,Y),H_0,H_1'`$ in this order.

## 7. The top rank

In this section r = n, b = b<sub>n</sub>, and F<sub>1</sub>, …, F<sub>n</sub> is a system of rank n with m(F<sub>m</sub>) ≤ 1; E = ∑E(F<sub>m</sub>), 𝐯 = (C<sub>1</sub>,…,C<sub>n</sub>). By (S1) at least two of the C<sub>m</sub> are equal to 1. All constants C, c depend on n, p only (in particular on b<sub>n</sub> and on all the parameters fixed in 7.1), if nothing else is said. log is the natural logarithm. α ≥ α<sub>0</sub>, where α<sub>0</sub> depends
on n, p and is as large as necessary.

**Theorem 7.1.** There are tolerances κ, ε, λ and numbers c<sub>0</sub>, c<sub>1</sub> > 0, α<sub>0</sub>, C, depending on n, p only, such that for these systems and all α ≥ α<sub>0</sub>
```math
\big|\{x\in𝐑^n:|F_m(x)|\ge\alpha^{1-c_0},\ m=1,\dots,n\}\big|\le C\alpha^{-p-c_1}(K+1)E .
```

*Proof of Theorem 2.4 from Theorem 7.1.* Let $`a_+(x)=\max_m|F_m(x)|`$, $`a_-(x)=\min_m|F_m(x)|`$ and let A′ ≥ α<sub>0</sub> be a parameter.

* Where a<sub>+</sub> ≤ A′: $`\prod|F_m|^{p/n}\le a_+^p\le A'^{\,p-2}\sum|F_m|^2`$. The integral is at most A′<sup>p−2</sup> E.
* Where a<sub>+</sub> > A′ and $`a_-\le a_+^{1-c_0}`$: $`\prod|F_m|^{p/n}\le a_-^{p/n}a_+^{p-p/n}\le a_+^{p-pc_0/n}\le A'^{-pc_0/n}\sum|F_m|^p`$. By (2.3) the integral is at most A′<sup>−pc<sub>0</sub>/n</sup> KE.
* Where a<sub>+</sub> > A′ and $`a_->a_+^{1-c_0}`$: let α = 2<sup>ν</sup> A′, ν = 0, 1, … with α < a<sub>+</sub> ≤ 2α. Then x is in the set of Theorem 7.1, and the integral is at most $`\sum_\alpha(2\alpha)^pC\alpha^{-p-c_1}(K+1)E\le CA'^{-c_1}(K+1)E`$.

Given τ we choose A′ so large that the sum of the coefficients of K is ≤ τ. □

### 7.1 Parameters

*The weight w.* As $`q<\frac{n-1}{n-2}`$, we can fix $`w=w(n,p)<\frac1{n-2}`$ with q<sub>1</sub> := (n−1)w > q. So $`q<q_1<\frac{n-1}{n-2}\le2`$.

*Exponents.* Let η ∈ (0,1) be a small number, depending on n, p only, and
```math
c_3=\eta,\quad\eta_0=\eta,\quad c_9=\eta^2,\quad\varepsilon'=\eta^3,\quad c_8=\eta^4,\quad\varepsilon_I=\eta^5,\quad c_0=\eta^6,\quad c_1=\eta^7,\quad C_1=4n^2,\quad N_0=\lceil C_1c_3/\varepsilon'\rceil .
```
η is chosen such that a finite number of inequalities hold, in each of which one of these exponents (or c<sub>3</sub> compared with a positive number depending on n, p) dominates a multiple of the smaller ones. We write O(ηc<sub>3</sub>) for quantities of absolute value ≤ Cηc<sub>3</sub> with C depending on n, p, but not on η; if α ≥ α<sub>0</sub>, this includes terms C′/log α and
C′ log log α/log α, where C′ may depend on all parameters. Note that $`c_9,\varepsilon',c_8,\varepsilon_I,c_0,\eta_0c_3`$ are all O(ηc<sub>3</sub>).
Some letters have a second meaning elsewhere: C<sub>1</sub> is also the coefficient C<sub>i</sub> for i = 1, c<sub>1</sub> also the constant of 3.5, ε′ also a tolerance (2.3 and Section 6), and in 6.4 N<sub>0</sub> and 𝒰 are matrices, while 𝒰 is a set from 7.3 on. [editor, B 3]

*Further parameters.* We choose in this order, each depending on n, p and the preceding ones only (recall that b = b<sub>n</sub> depends on n, p only):

1. The constants of Section 4 for N = n−1 and the weight w, with a constant C<sub>0</sub> = C<sub>0</sub>(n) in (4.1) and with ζ = ¼: μ<sub>0</sub>, c<sub>1</sub>′, G<sub>0</sub>, and the list ℒ and C<sub>ζ</sub>, H<sub>1</sub> of Corollary 4.8. Then H ≥ n+2G<sub>0</sub>+10, so large that 2nc<sub>10</sub> ≤ ηc<sub>9</sub> for $`c_{10}:=2n(C_1c_3+2c_8)/(H-n)`$.
2. c<sub>\*</sub> ∈ (0,1) and a finite set of matrices A (Lemma 7.5 below; add A = 1), and μ<sub>\*</sub> ∈ (0,1) such that Lemma 3.3 can be applied in 7.4 if μ ≤ μ<sub>\*</sub> and b<sup>−1</sup>κ<sub>1</sub> ≤ μ<sub>\*</sub>. An index m is called *tight* if C<sub>m</sub> ≥ c<sub>\*</sub>, and *far* if C<sub>m</sub> < c<sub>\*</sub>. There are at most n−2 far indices.
3. κ<sub>1</sub> ∈ (0,b<sup>2</sup>/16], a bound for the deviation of directions, with b<sup>−1</sup>κ<sub>1</sub> ≤ μ<sub>\*</sub> and as small as required in Lemma 7.4.
4. L ≥ 1 (Section 7.5), then μ ≤ min(μ<sub>\*</sub>,μ<sub>0</sub>/L), the parameter of the functions U(F<sub>m</sub>) = U(F<sub>m</sub>; μ), then δ (for the windows of Section 5; δ ≤ δ<sub>0</sub> for the finitely many balls 𝒟 of 7.5, and δ ≤ 1/(4√n) for the proof of Lemma 7.6 [editor, B 2]), and finally κ ≤ c<sub>1</sub>μ (c<sub>1</sub> is here the constant of 3.5 [editor, B 3]) with L<sup>2</sup>H<sub>1</sub>κ<sup>2</sup> ≤ 1, ε = 1 and λ ≤ δ.

We write U(·) for U(·; μ). For partial sums G of F<sub>m</sub>, U(G) is the corresponding partial sum of U(F<sub>m</sub>). Recall |G|<sup>2</sup> ≤ C|U(G)|<sup>2</sup>, and Lemma 3.4: with u = |U(G)|<sup>2</sup>
```math
\partial_mu=\mu\sum_\ell\partial_\ell H_\ell+s^2J,\qquad|H_\ell|\le2u,\quad|J|\le C_0u .\qquad(7.1)
```

### 7.2 Classification of the caps, blocks of scales

Let $`𝒮=\{2^\nu s:\nu=0,1,2,\dots\}\cap(0,1]`$. In this section the *mass* of a set Θ′ ⊂ Θ<sub>F<sub>m</sub></sub> is ∑<sub>Θ′</sub> ‖f<sub>θ</sub>‖<sub>\*</sub><sup>2</sup>. Let l ≠ m and β<sub>ν</sub> = α<sup>−νε′</sup>, ν = 0, …, N<sub>0</sub>.

*Removal scales.* Fix m, l and ν ∈ {1,…,N<sub>0</sub>}. Start with Θ<sub>F<sub>m</sub></sub> and go through the scales r ∈ 𝒮 from the finest to the coarsest. At the scale r, as long as there is a slab {g: |D·g−a| ≤ r} with |D−e<sub>l</sub>| ≤ κ<sub>1</sub>, a ∈ 𝐑, such that the remaining caps with labels in it have mass ≥ β<sub>ν</sub>, remove these caps, and put r<sup>ν</sup><sub>ml</sub>(θ) = r for them. In total
at most β<sub>ν</sub><sup>−1</sup> slabs are used. For the caps which are never removed let r<sup>ν</sup><sub>ml</sub>(θ) = ∞. By construction, for r ∈ 𝒮:
```math
\text{each slab }\{|D\cdot g-a|\le r\},\ |D-e_l|\le\kappa_1,\text{ contains the labels of a subset of }\{\theta:r^\nu_{ml}(\theta)>r\}\text{ of mass}<\beta_\nu\text{ only.}\qquad(7.2)
```

*Classes.* For r ∈ 𝒮 let $`\nu_{ml}(\theta,r)=\min\{\nu\le N_0:r^\nu_{ml}(\theta)\le r\}`$, and ν<sub>ml</sub>(θ,r) = N<sub>0</sub>+1 if there is no such ν.

*Blocks.* Divide 𝒮 into intervals of consecutive scales $`I=\{r_-,2r_-,\dots,r_+\}`$ such that for each m the set
```math
Ch_{m,I}=\{\theta\in\Theta_{F_m}:\ r_-< r^\nu_{ml}(\theta)\le r_+\text{ for some }l\ne m,\ \nu\le N_0\}
```
has mass ≤ α<sup>−ε<sub>I</sub></sup> (it is empty if r<sub>−</sub> = r<sub>+</sub>). Choose the blocks greedily, starting at the finest scale and each as long as possible. If a block cannot be prolonged, then for some m, l, ν the mass of $`\{r_-<r_{ml}^\nu\le2r_+\}`$ is at least cα<sup>−ε<sub>I</sub></sup>; the intervals (r<sub>−</sub>,2r<sub>+</sub>] of different blocks are disjoint, and for each of the finitely many triples
(m,l,ν) the masses of {r<sup>ν</sup><sub>ml</sub> = r}, r ∈ 𝒮, have sum ≤ 1. So there are at most Cα<sup>ε<sub>I</sub></sup> blocks. If θ ∉ Ch<sub>m,I</sub>, then ν<sub>ml</sub>(θ,r) is the same for all r ∈ I. So
```math
F_m=\sum_{𝐜}F_m^{𝐜,I}+F_m^{Ch,I},\qquad(7.3)
```
where $`𝐜=(𝐜_l)_{l\ne m}\in\{1,\dots,N_0+1\}^{n-1}`$ and F<sub>m</sub><sup>𝐜,I</sup> is the partial sum over the θ ∉ Ch<sub>m,I</sub> with ν<sub>ml</sub>(θ,r) = 𝐜<sub>l</sub> for r ∈ I, l ≠ m; F<sub>m</sub><sup>Ch,I</sup> is the partial sum over Ch<sub>m,I</sub>. Each θ is in at most C of the sets Ch<sub>m,I</sub>, so $`\sum_IE(F_m^{Ch,I})\le CE`$. For a class vector 𝐜 let
```math
M_{ml}=\varepsilon'(𝐜_l-1)\in[0,N_0\varepsilon'] .
```

**Lemma 7.2.** Let G = F<sub>m</sub><sup>𝐜,I</sup> and l ≠ m.

(a) Every slab {|D·g−a| ≤ r<sub>+</sub>} with |D−e<sub>l</sub>| ≤ κ<sub>1</sub> contains the labels of caps of G of total mass ≤ α<sup>−M<sub>ml</sub></sup> only.

(b) If 𝐜<sub>l</sub> ≤ N<sub>0</sub>, there are at most α<sup>M<sub>ml</sub>+ε′</sup> slabs {|D·g−a| ≤ r<sub>−</sub>}, |D−e<sub>l</sub>| ≤ κ<sub>1</sub>, such that every label of G lies in one of them.

*Proof.* (a) is trivial for 𝐜<sub>l</sub> = 1. If ν = 𝐜<sub>l</sub>−1 ≥ 1, then r<sub>ml</sub><sup>ν</sup>(θ) > r<sub>+</sub> for the caps of G, and β<sub>ν</sub> = α<sup>−M<sub>ml</sub></sup>; use (7.2). (b) For ν = 𝐜<sub>l</sub> we have r<sup>ν</sup><sub>ml</sub>(θ) ≤ r<sub>−</sub>, so the labels lie in the slabs which were used for (m,l,ν), whose number is at most β<sub>ν</sub><sup>−1</sup>. □

### 7.3 The stopping time

Let 𝒰 be the set in Theorem 7.1, and let 𝒩 be the set of the x for which one of the following holds:

* $`ℳ|U(F_m)|^2(x)\ge\alpha^{2+2c_0}`$ for some m;
* $`|F_m^{Ch,I}(x)|\ge\frac12\alpha^{1-c_0}`$ for some m, I;
* $`ℳ|U(F_m^{𝐜,I})|^2(x)\ge\alpha^{2+c_8}`$ for some m, 𝐜, I.

By (2.3) (note $`m(F_m^{Ch,I})\le\alpha^{-\varepsilon_I}`$ and $`\int(ℳ|U(G)|^2)^q\le CK\,m(G)^{q-1}E(G)`$)
```math
|𝒩|\le C\big(\alpha^{-p-pc_0}+\alpha^{-p+pc_0-(q-1)\varepsilon_I}+\alpha^{\varepsilon_I-p-qc_8}\big)KE\le C\alpha^{-p-c_1}KE .\qquad(7.4)
```

Let x ∈ 𝒰∖𝒩. Let $`t_0=4^{-\nu_0}s^{-2}`$, ν<sub>0</sub> ∈ 𝐙, with $`\alpha^{c_0}\le t_0<4\alpha^{c_0}`$. By Lemma 3.5(a), (3.1) and (H1), with $`4^{k_0}\le t_0<4^{k_0+1}`$,
```math
c\alpha^{2-2c_0}\le W_1*|U(F_m)|^2(x)\le C2^{nk_0}P_{t_0}|U(F_m)|^2(x)+C2^{-(H-n)k_0}ℳ|U(F_m)|^2(x),
```
and the last term is $`\le C\alpha^{2+2c_0-(H-n)c_0/2}\le\alpha^{2-3c_0}`$. So $`P_{t_0}|U(F_m)|^2(x)\ge\alpha^{2-2nc_0}`$ for all m. By Lemma 3.5(b), t<sub>0</sub> ≤ 2<sup>−10</sup>s<sup>−2</sup>. Let T(x) be the first t ∈ {4t<sub>0</sub>,16t<sub>0</sub>,…} with $`\min_mP_t|U(F_m)|^2(x)<\alpha^{2-c_3}`$. By Lemma 3.5(b) T(x) ≤ 2<sup>−8</sup>s<sup>−2</sup>, and by (H1) and the choice
of T(x)
```math
P_{T(x)}|U(F_m)|^2(x)\ge2^{-n}\alpha^{2-c_3}\ \ (m=1,\dots,n),\qquad P_{T(x)}|U(F_i)|^2(x)<\alpha^{2-c_3}\ \text{ for some }i.\qquad(7.5)
```
T(x)<sup>−1/2</sup> ∈ 𝒮. Only finitely many numbers T(x) occur. Choosing disjoint balls greedily, from the largest radius to the smallest, we find x<sub>λ</sub> ∈ 𝒰∖𝒩, λ ∈ {1,2,…}, such that with T<sub>λ</sub> = T(x<sub>λ</sub>) the balls $`B_\lambda=\{|x-x_\lambda|<\sqrt{T_\lambda}\}`$ are disjoint and
𝒰∖𝒩 ⊂ ⋃<sub>λ</sub> 2B<sub>λ</sub>. (The index λ has nothing to do with the tolerance.)

Fix λ. Let r = T<sub>λ</sub><sup>−1/2</sup> and let I be the block of r. By (7.3) and the definition of 𝒩, for each x ∈ (𝒰∖𝒩)∩2B<sub>λ</sub> and each m there is 𝐜 with $`|F_m^{𝐜,I}(x)|\ge c\alpha^{1-c_0}`$. We choose class vectors 𝐜<sup>(m)</sup> = 𝐜<sup>(m)</sup>(λ), m = 1, …, n, such that the set
```math
𝒰_\lambda=\{x\in(𝒰\setminus𝒩)\cap2B_\lambda:\ |G_m(x)|\ge c\alpha^{1-c_0}\ \text{for all }m\},\qquad G_m:=F_m^{𝐜^{(m)},I},
```
satisfies $`|(𝒰\setminus𝒩)\cap2B_\lambda|\le C|𝒰_\lambda|`$. If |𝒰<sub>λ</sub>| = 0 we drop λ. So
```math
|𝒰\setminus𝒩|\le C\sum_\lambda|𝒰_\lambda|.\qquad(7.6)
```
Define M<sub>ml</sub> = M<sub>ml</sub>(λ) as in 7.2 and the real numbers 𝖼, x<sub>m</sub>, X, 𝖽 (depending on λ) by
```math
|𝒰_\lambda|=\alpha^{-𝖼}|B_\lambda|,\qquad W_r*|U(G_m)|^2(x_\lambda)=\alpha^{2-x_m},\qquad X=\sum_mx_m,\qquad𝖽=(n-1)𝖼-X.
```

**The trivial bound.** By (7.5) and (H2) $`ℳ|U(F_1)|^2\ge c\alpha^{2-c_3}`$ on all B<sub>λ</sub>. Hence $`\sum_\lambda|B_\lambda|\le C\alpha^{-p+qc_3}KE`$, and
```math
\sum_{\lambda:\,𝖼(\lambda)\ge(q+1)c_3}|𝒰_\lambda|\le C\alpha^{-p-c_3}KE.\qquad(7.7)
```
So from now on we only consider λ with 𝖼 < (q+1)c<sub>3</sub> ≤ 3c<sub>3</sub>. Since x<sub>λ</sub> ∉ 𝒩 and |𝒰<sub>λ</sub>| ≤ 2<sup>n</sup>|B<sub>λ</sub>|,
```math
x_m\ge-2c_8=-O(\eta c_3),\qquad𝖼\ge-O(\eta c_3).\qquad(7.8)
```

### 7.4 Local inequalities before the stopping time

Let $`w_*=\frac{1-\eta_0}{n-1}`$. In this subsection λ is fixed (with 𝖼 < 3c<sub>3</sub>), r = T<sub>λ</sub><sup>−1/2</sup> ∈ I.

**Lemma 7.3.** (a) 𝖽 ≥ −O(ηc<sub>3</sub>). (b) x<sub>m</sub> ≤ C<sub>1</sub>c<sub>3</sub> for all m. (c) $`\max(X,𝖽)\ge\frac12c_3-O(\eta c_3)`$.

*Proof.* We apply Lemma 3.3 with A = 1, τ = T<sub>λ</sub>, 𝗉<sub>m</sub> = w<sub>\*</sub>, N<sub>m</sub> = 𝐑e<sub>m</sub> (m = 1,…,n) to $`v_m(\sigma)=P_\sigma|U(G_m^*)|^2`$, where G<sub>m</sub><sup>\*</sup> = G<sub>m</sub> or G<sub>m</sub><sup>\*</sup> = F<sub>m</sub>. (i) is (7.1), as s<sup>2</sup> ≤ T<sub>λ</sub><sup>−1/2</sup>. (ii) holds coordinate by coordinate: for ξ ∈ 𝐑<sup>n</sup> and each m
```math
w_*\sum_j\xi_j^2-w_*^2\Big(\sum_j\xi_j\Big)^2\ge c\sum_j\xi_j^2-C\xi_m^2,
```
because (n−1)w<sub>\*</sub> < 1. On 𝒰<sub>λ</sub> all $`|U(G_m^*)|^2\ge c\alpha^{2-2c_0}`$, and 𝒰<sub>λ</sub> ⊂ 2B<sub>λ</sub>. So
```math
c\,\alpha^{-𝖼+nw_*(2-2c_0)}\le P_{T_\lambda}\Big(\prod_m|U(G_m^*)|^{2w_*}\Big)(x_\lambda)\le C\prod_m\big(P_{T_\lambda}|U(G_m^*)|^2(x_\lambda)\big)^{w_*}.\qquad(7.9)
```
(a) Let G<sub>m</sub><sup>\*</sup> = G<sub>m</sub> for all m. As p<sub>T<sub>λ</sub></sub> ≤ CW<sub>r</sub>, (7.9) gives 𝖼 ≥ w<sub>\*</sub> X − O(ηc<sub>3</sub>). Therefore X ≤ 2(n−1)𝖼+O(ηc<sub>3</sub>) and |X| ≤ Cc<sub>3</sub>, so $`𝖼\ge\frac X{n-1}-O(\eta c_3)`$. (b) By (7.8), $`x_m\le X+O(\eta c_3)\le6(n-1)c_3+O(\eta c_3)\le C_1c_3`$. (c) Let i be an index as in (7.5) for x = x<sub>λ</sub>, G<sub>i</sub><sup>\*</sup> = F<sub>i</sub> and G<sub>m</sub><sup>\*</sup> = G<sub>m</sub> for
m ≠ i. Then $`𝖼\ge w_*(X-x_i+c_3)-O(\eta c_3)`$, so $`𝖽\ge c_3-x_i-O(\eta c_3)`$. If x<sub>i</sub> ≤ ½c<sub>3</sub>, then $`𝖽\ge\frac12c_3-O(\eta c_3)`$; otherwise $`X\ge x_i-O(\eta c_3)\ge\frac12c_3-O(\eta c_3)`$. □

*Windows.* We use the windows of 5.2 for the wave G<sub>m</sub> (with U(G<sub>m</sub>)) at the scale R = r; U<sub>h</sub>, U<sub>h,𝖺</sub>, U<sub>h</sub><sup>♯</sup> are defined with U(G<sub>m</sub>), and only windows for which Θ<sub>h</sub> contains a cap of G<sub>m</sub> are used. Then U(G<sub>m</sub>) = ∑<sub>h</sub> U<sub>h</sub>. By (5.3) and W<sub>r</sub>\*W<sub>r</sub> ≤ CW<sub>r</sub>
```math
\sum_hW_r*|U_h^\sharp|^2\le CW_r*|U(G_m)|^2.\qquad(7.10)
```

**Lemma 7.4** (tight indices). If κ<sub>1</sub> is small, depending on n, b, c<sub>\*</sub>, then $`x_m\le\sum_{l\ne m}M_{ml}+O(\eta c_3)`$ for every tight index m.

*Proof.* If 𝐜<sup>(m)</sup><sub>l</sub> = N<sub>0</sub>+1 for some l, then $`M_{ml}=N_0\varepsilon'\ge C_1c_3\ge x_m`$. Otherwise by Lemma 7.2(b) the labels of G<sub>m</sub> lie in at most $`\alpha^{\sum_l(M_{ml}+\varepsilon')}`$ sets, each of which is contained in the intersection of n−1 slabs {|D<sub>l</sub>·g−a<sub>l</sub>| ≤ r}, |D<sub>l</sub>−e<sub>l</sub>| ≤ κ<sub>1</sub>, l ≠ m. If x is the difference of two labels in such a set,
then |x<sub>l</sub>| ≤ 2r+κ<sub>1</sub>|x| for l ≠ m, and Lemma 2.5(a) gives $`|x|\le(1+c_*^{-1})\sum_{l\ne m}|x_l|\le C(c_*)(r+\kappa_1|x|)`$, so |x| ≤ C(c<sub>\*</sub>)r if κ<sub>1</sub> is small. So the number N of the windows h is at most $`C\alpha^{\sum_lM_{ml}+n\varepsilon'}`$. By Lemma 2.5(b) the spectrum of each component of U<sub>h</sub> has diameter ≤ Cr; so for given h, ω there are at
most C points 𝖺 with U<sub>h,𝖺</sub><sup>ω</sup> ≠ 0, and $`|U_h|^2\le C|U_h^\sharp|^2`$. The spectrum of each component of U<sub>h,𝖺</sub> lies in a ball of radius Cr, so $`|U_{h,𝖺}|^2\le CW_r*|U_{h,𝖺}|^2`$. Let x ∈ 𝒰<sub>λ</sub>. As |x−x<sub>λ</sub>| ≤ 2/r, we get with (7.10)
```math
c\alpha^{2-2c_0}\le|U(G_m)(x)|^2\le N\sum_h|U_h(x)|^2\le CN\sum_hW_r*|U_h^\sharp|^2(x)\le CN\,W_r*|U(G_m)|^2(x)\le C'N\,W_r*|U(G_m)|^2(x_\lambda)=C'N\alpha^{2-x_m}.
```
This is the claim. □

**Lemma 7.5** (linear algebra for far indices). There is c<sub>\*</sub> ∈ (0,1), depending on n, b, η<sub>0</sub> only, and there are a<sub>0</sub>, c<sub>0</sub>′, C<sub>0</sub>′ > 0 with the following property. Let k be an index with C<sub>k</sub> < c<sub>\*</sub>, and let l<sub>0</sub> be an index with C<sub>l<sub>0</sub></sub> = 1. Let
```math
N_m=𝐑e_m\ (m\ne k),\qquad N'=\mathrm{span}\big(\{e_k\}\cup\{Be_l:l\ne k,l_0\}\big),\qquad N''=\mathrm{span}(e_k,Be_{l_0}).
```
Then dim N′ = n−1, dim N″ = 2, the Gram determinants of the given spanning vectors are ≥ c<sub>0</sub>′, and there is a symmetric matrix A with a<sub>0</sub> ≤ A ≤ 1 such that (ii) of Lemma 3.3 holds with the constants c<sub>0</sub>′, C<sub>0</sub>′ for these n+1 subspaces, all with the weight w<sub>\*</sub>.

*Proof.* The set of the pairs (𝐯,B) with 𝐯 ∈ [0,1]<sup>n</sup>, at least two components equal to 1, B symmetric, B𝐯 = 0 and $`b|x|^2\le x^TBx\le b^{-1}|x|^2`$ on 𝐯<sup>⊥</sup> is compact. Consider first those with C<sub>k</sub> = 0. *Dimensions.* Let $`a_ke_k+\sum_{l\ne k,l_0}a_lBe_l=0`$. As e<sub>k</sub> ⊥𝐯, there is y<sub>0</sub>⊥𝐯 with By<sub>0</sub> = e<sub>k</sub>,
and $`e_k\cdot y_0=y_0^TBy_0>0`$. So $`a_ky_0+\sum_{l\ne k,l_0}a_le_l\in𝐑𝐯`$. The k-th component gives a<sub>k</sub> = 0, then the l<sub>0</sub>-th component shows that ∑a<sub>l</sub> e<sub>l</sub> = 0. In the same way, if $`a_ke_k+a_{l_0}Be_{l_0}=0`$, then a<sub>k</sub> = 0 and $`a_{l_0}e_{l_0}\in𝐑𝐯`$, so a<sub>l<sub>0</sub></sub> = 0, since 𝐯 has two components equal to 1. So N′, N″ have
the dimensions n−1, 2. Since 𝐯⊥e<sub>k</sub> and 𝐯⊥Be<sub>l</sub>, N′<sup>⊥</sup> = 𝐑𝐯.

*The condition (3.3)* for E<sub>m</sub> = e<sub>m</sub><sup>⊥</sup> (m ≠ k), E′ = N′<sup>⊥</sup>, E″ = N″<sup>⊥</sup> and the weights w<sub>\*</sub>. Let Z ≠ 0 be a subspace, d = dim Z, and let a be the number of the m ∈ {1,…,n} with Z ⊄ e<sub>m</sub><sup>⊥</sup>. Then $`\sum_{m=1}^n\dim(Z\cap e_m^\perp)=nd-a`$. We claim
```math
\sum_{m\ne k}\dim(Z\cap e_m^\perp)+\dim(Z\cap𝐑𝐯)+\dim(Z\cap E'')\le(n-1)d,
```
which means $`\dim(Z\cap𝐑𝐯)+\dim(Z\cap E'')-\dim(Z\cap e_k^\perp)\le a-d`$. Z is contained in the coordinate subspace Z<sup>\*</sup> of dimension a spanned by the e<sub>m</sub> with Z ⊄ e<sub>m</sub><sup>⊥</sup>, so a ≥ d; and E″ ⊂ e<sub>k</sub><sup>⊥</sup>, so the left side is ≤ dim(Z∩𝐑𝐯) ≤ 1. If a ≥ d+1 or 𝐯 ∉ Z, the claim holds. Let a = d
and 𝐯 ∈ Z. Then Z = Z<sup>\*</sup> is a coordinate subspace, and e<sub>l<sub>0</sub></sub> ∈ Z because C<sub>l<sub>0</sub></sub> ≠ 0. As e<sub>l<sub>0</sub></sub> ∈ e<sub>k</sub><sup>⊥</sup> and $`e_{l_0}\cdot Be_{l_0}>0`$ (e<sub>l<sub>0</sub></sub> ∉ 𝐑𝐯), e<sub>l<sub>0</sub></sub> is in Z∩e<sub>k</sub><sup>⊥</sup>, but not in E″. So $`\dim(Z\cap E'')\le\dim(Z\cap e_k^\perp)-1`$ and the left side is ≤ 0. This proves the claim. Multiplication with $`w_*=\frac{1-\eta_0}{n-1}`$ gives (3.3).

*Small C<sub>k</sub>.* dim N′ = n−1, dim N″ = 2 and (3.3) are open conditions on (𝐯,B): the dimension of an intersection is upper semicontinuous, and the unit spheres of the subspaces Z form a compact set. So there is c<sub>\*</sub> > 0 such that they hold for all (𝐯,B) with C<sub>k</sub> ∈ [0,c<sub>\*</sub>]. Apply Lemma 3.6 to this compact set. □

**Lemma 7.6** (far indices). If μ, b<sup>−1</sup>κ<sub>1</sub> ≤ μ<sub>\*</sub>, where μ<sub>\*</sub> depends on n, b, H and the constants of Lemma 7.5 only, then $`x_k\le\sum_{l\ne k}M_{kl}+𝖽+O(\eta c_3)`$ for every far index k.

*Proof.* As in Lemma 7.4 we may assume that 𝐜<sup>(k)</sup><sub>l</sub> ≤ N<sub>0</sub> for all l ≠ k (otherwise $`M_{kl}\ge C_1c_3\ge x_k`$ for some l; use Lemma 7.3(a)). Fix l<sub>0</sub> with C<sub>l<sub>0</sub></sub> = 1; l<sub>0</sub> ≠ k. For each l ≠ k take the at most α<sup>M<sub>kl</sub>+ε′</sup> slabs of Lemma 7.2(b), and assign to each window h of G<sub>k</sub> one of them which contains a label of a cap of G<sub>k</sub> in Θ<sub>h</sub>. If the slab
𝗌 = {|D·g−a| ≤ r<sub>−</sub>} is assigned to h, then |D·g−a| ≤ 2r in the window h. Let 𝗌 run over the slabs for l<sub>0</sub>, and let 𝗊 run over the (n−2)-tuples of slabs for the l ≠ k, l<sub>0</sub>. Let U<sub>𝗌</sub>, U<sub>𝗊</sub> be the sum of the U<sub>h</sub> over the windows to which 𝗌, resp. the components of 𝗊, are assigned. The number of the 𝗌 and
𝗊 is
```math
N_{𝗌}\le\alpha^{M_{kl_0}+\varepsilon'},\qquad N_{𝗊}\le\alpha^{\sum_{l\ne k,l_0}(M_{kl}+\varepsilon')},\qquad U(G_k)=\sum_{𝗌}U_{𝗌}=\sum_{𝗊}U_{𝗊}.
```
*Enrichment.* Let C<sub>2</sub> be a large constant, depending on n and H only. For a slab {|D·g−a| ≤ r<sub>−</sub>} let $`\ell(g)=(D\cdot g-a)/(C_2r)`$. Let Û<sub>𝗌</sub> have the components ℓ(g(D))<sup>j</sup> U<sub>𝗌</sub>, j = 0, 1, 2, …, and let Û<sub>𝗊</sub> have the components $`\prod_{l\ne k,l_0}\ell_l(g(D))^{j_l}U_{𝗊}`$, j<sub>l</sub> = 0, 1, 2, …. In a window to which the slab is assigned, |ℓ| ≤ 2/C<sub>2</sub>, and multiplied by a cutoff to the window
ℓ(g)<sup>j</sup> is a function of (g−h)/(δr) with derivatives bounded by those of a fixed function times 4<sup>−j</sup>, if C<sub>2</sub> is large. So $`|\ell(g(D))^jU_{h,𝖺}|^2\le C4^{-j}W_r*|U_{h,𝖺}|^2`$. The convolution with J<sub>T<sub>λ</sub></sub> (see 3.1; W<sub>r</sub> ≈ J<sub>T<sub>λ</sub></sub>) couples, for each ω, each (h,𝖺) with at most C others. With W<sub>r</sub>\*W<sub>r</sub> ≤ CW<sub>r</sub> and (7.10) it follows that
```math
\sum_{𝗌}W_r*|\hat U_{𝗌}|^2+\sum_{𝗊}W_r*|\hat U_{𝗊}|^2\le C\sum_hW_r*|U_h^\sharp|^2\le CW_r*|U(G_k)|^2.\qquad(7.11)
```
*Structure.* The functions Û<sub>𝗌</sub>, Û<sub>𝗊</sub> are of the form U(G′), where G′ is a wave of index k with the same labels as G<sub>k</sub>. So (7.1) holds for them, with m = k. Moreover D·(g−g′) = BD·(z−z′) for frequencies z, z′ of the same component. So BD·∇|Û<sub>𝗌</sub>|<sup>2</sup> corresponds to the factor 2πiC<sub>2</sub>r(ℓ(g)−ℓ(g′)), and
$`|BD\cdot\nabla|\hat U_{𝗌}|^2|\le Cr|\hat U_{𝗌}|^2`$. Since $`|Be_{l_0}-BD|\le b^{-1}\kappa_1`$, we see that
```math
Be_{l_0}\cdot\nabla\sum_{𝗌}|\hat U_{𝗌}|^2=b^{-1}\kappa_1\sum_{\ell=1}^n\partial_\ell H'_\ell+rJ',\qquad|H'_\ell|\le\sum_{𝗌}|\hat U_{𝗌}|^2,\quad|J'|\le C\sum_{𝗌}|\hat U_{𝗌}|^2,
```
and the same holds for ∑<sub>𝗊</sub> |Û<sub>𝗊</sub>|<sup>2</sup> and the vectors Be<sub>l</sub>, l ≠ k, l<sub>0</sub>.

*Conclusion.* Let A be the matrix of Lemma 7.5 for the given system and 𝒜 = ∇·A∇. We apply Lemma 3.3 with τ = T<sub>λ</sub> to the n+1 functions e<sup>σ𝒜</sup>|U(G<sub>m</sub>)|<sup>2</sup> (m ≠ k), $`e^{\sigma𝒜}\sum_{𝗊}|\hat U_{𝗊}|^2`$ and $`e^{\sigma𝒜}\sum_{𝗌}|\hat U_{𝗌}|^2`$, with the subspaces N<sub>m</sub>, N′, N″ and all weights equal to w<sub>\*</sub>. Condition (i) holds with a
multiple of max(μ,b<sup>−1</sup>κ<sub>1</sub>) in the place of μ, since τ<sup>−1/2</sup> = r ≥ s<sup>2</sup>; the constant C<sub>0</sub> there depends on n, b, H and the constants of Lemma 7.5 only. The kernel of e<sup>T<sub>λ</sub> 𝒜</sup> is ≥ cT<sub>λ</sub><sup>−n/2</sup> on $`|y|\le2\sqrt{T_\lambda}`$, and it is ≤ CW<sub>r</sub>. On 𝒰<sub>λ</sub> we have $`|U(G_m)|^2\ge c\alpha^{2-2c_0}`$ and, by Cauchy-Schwarz, $`\sum_{𝗌}|\hat U_{𝗌}|^2\ge N_{𝗌}^{-1}|U(G_k)|^2`$, and similarly for
𝗊. So with (7.11)
```math
c\,\alpha^{-𝖼}\,\alpha^{(n+1)w_*(2-2c_0)}(N_{𝗌}N_{𝗊})^{-w_*}\le C\,\alpha^{w_*\sum_{m\ne k}(2-x_m)}\,\alpha^{2w_*(2-x_k)},
```
that is $`𝖼/w_*\ge X+x_k-\sum_{l\ne k}M_{kl}-O(\eta c_3)`$. As |𝖼| ≤ 3c<sub>3</sub>, $`𝖼/w_*=(n-1)𝖼+O(\eta_0c_3)`$. □

*Summary.* There are at most n−2 far indices. So Lemmas 7.3(a), 7.4 and 7.6 give
```math
\sum_{l}\sum_{m\ne l}M_{ml}\ge X-(n-2)\,𝖽-O(\eta c_3).\qquad(7.12)
```

### 7.5 The flow after the stopping time

*Classes of λ.* We divide the remaining λ (those with 𝖼 < 3c<sub>3</sub>) into classes such that in one class the block I and the class vectors 𝐜<sup>(1)</sup>, …, 𝐜<sup>(n)</sup> are fixed and each of the numbers 𝖼, x<sub>1</sub>, …, x<sub>n</sub> varies in an interval of length 1/log α. By (7.8) and Lemma 7.3(b) these numbers are bounded, so for each block there
are at most C(log α)<sup>n+1</sup> classes. In one class the functions G<sub>m</sub> and the numbers M<sub>ml</sub> are fixed. We fix one λ of the class and denote its numbers by 𝖼, x<sub>m</sub>, X, 𝖽; for the other λ of the class α<sup>𝖼</sup>, α<sup>x<sub>m</sub></sup> change only by bounded factors.

**Proposition 7.7.** Let l ∈ {1,…,n}, X<sub>l</sub> = ∑<sub>m≠l</sub> x<sub>m</sub>. If a class satisfies
```math
(q-1)\sum_{m\ne l}M_{ml}\ge qX_l-(n-1)𝖼+(n-1)c_9,\qquad(7.13)
```
then
```math
\sum_{\lambda\text{ in the class}}|B_\lambda|\le C\alpha^{-p+𝖼-\frac34c_9}(K+1)E .
```

*Coordinates.* Let l be fixed. We introduce coordinates y by x = 𝖫y, x<sub>l</sub> = y<sub>l</sub>, x<sub>m</sub> = Ly<sub>m</sub> (m ≠ l). We use Section 4 in the space of the y, with the N = n−1 functions ũ<sub>m</sub>(y) = u<sub>m</sub>(𝖫y), u<sub>m</sub> = |U(G<sub>m</sub>)|<sup>2</sup>, m ≠ l, and V = 𝐑e<sub>l</sub>. (The indices m ≠ l play the role of 1, …, N. G<sub>m</sub> ≢ 0, because |𝒰<sub>λ</sub>| > 0 [editor, B 5].) Δ<sub>y</sub> is the Laplacian in y,
```math
f_m(t,\cdot)=e^{t\Delta_y}\tilde u_m,\quad S=\sum_{m\ne l}f_m,\quad\Phi=G\Big(\prod_{m\ne l}f_m^w\Big),\quad\Theta_0=\alpha^{2q_1-wX_l},\quad\kappa_0=1-\frac q{q_1},
```
and D, ℰ are defined with the y-gradient and dy. $`\int\tilde u_m\,dy=L^{-(n-1)}\int u_mdx`$. By (7.1), $`\partial_{y_m}\tilde u_m=L\mu\big(\sum_{\ell\ne l}L^{-1}\partial_{y_\ell}\tilde H_\ell+\partial_{y_l}\tilde H_l\big)+Ls^2\tilde J`$. So (4.1) holds with Lμ ≤ μ<sub>0</sub> in the place of μ and with w<sub>0</sub> = Ls<sup>2</sup>; (4.2) holds by the choice
of w. The constants of Section 4 do not depend on L. In what follows constants may depend on L.

*The choice of L and lightness.* Let M ∈ ℒ, so M̂ ∈ C<sub>c</sub><sup>∞</sup> is supported in $`\{|\zeta|\le C_{ℒ},|\zeta_l|\ge c_{ℒ}\}`$. In the coordinates x, M<sub>t</sub>\*ũ<sub>m</sub> is the function M<sup>(L)</sup><sub>R</sub>\*u<sub>m</sub>, R = t<sup>−1/2</sup>, with $`\hat M^{(L)}(\zeta)=\hat M(𝖫\zeta)`$. For D ∈ supp M̂<sup>(L)</sup> we have
c<sub>ℒ</sub> ≤ |D<sub>l</sub>| ≤ C<sub>ℒ</sub> and |D<sub>m</sub>| ≤ C<sub>ℒ</sub>/L for m ≠ l. We choose L so large that $`|D/D_l-e_l|\le\frac12\kappa_1`$. After a finite partition we may assume that M̂<sup>(L)</sup> ∈ C<sub>c</sub><sup>∞</sup>(𝒟) for a small ball 𝒟 with |D/D<sub>l</sub>−e<sub>l</sub>| ≤ κ<sub>1</sub> on 𝒟; by Lemma 2.5(c) (as κ<sub>1</sub> ≤ b<sup>2</sup>/16), 𝒟 satisfies (5.1).
A slab {|D·g−a| ≤ 2<sup>k</sup> r<sub>+</sub>}, D ∈ 𝒟, k ≥ 0, is covered by C2<sup>k</sup> slabs of width r<sub>+</sub> in the direction D/D<sub>l</sub>. So by Lemma 7.2(a)
```math
G_m\text{ is }(𝒟,\beta)\text{-light at scale }2^kr_+\text{ with }\beta=\min(1,C2^k\alpha^{-M_{ml}}).\qquad(7.14)
```

**Lemma 7.8.** Suppose (7.13). Let (t,y) be a point with t > 0. Then there is m ≠ l with
```math
\Phi\,f_m^{-q}\,\alpha^{-(q-1)M_{ml}}\le\Theta_0\,\alpha^{-p+𝖼-c_9}.
```

*Proof.* Let $`f_m(t,y)=\alpha^{2-y_m}`$, Y = ∑<sub>m≠l</sub> y<sub>m</sub>, and let ϕ = log<sub>α</sub> Φ(t,y). If the claim is false for all m ≠ l, then, as p = 2q, $`\phi+qy_m-(q-1)M_{ml}>2q_1-wX_l+𝖼-c_9`$ for all m ≠ l, and the sum over m is
```math
(n-1)\phi+qY-(q-1)\sum_{m\ne l}M_{ml}>(n-1)(2q_1-wX_l+𝖼-c_9).
```
We have $`\prod f_m^w=\alpha^{2q_1-wY}`$ and (n−1)w = q<sub>1</sub>. By (4.3), ϕ ≤ 2q<sub>1</sub>−wY and $`\phi\le\kappa_0(2q_1-wX_l)+\frac q{q_1}(2q_1-wY)`$. If Y ≥ X<sub>l</sub>, the first bound gives $`(n-1)\phi+qY\le2(n-1)q_1-(q_1-q)Y\le2(n-1)q_1-(q_1-q)X_l`$. If Y < X<sub>l</sub>, the second one gives
$`(n-1)\phi+qY\le2(n-1)q_1-(q_1-q)X_l-qY+qY`$, the same bound. Hence
```math
-(q_1-q)X_l-(q-1)\sum_{m\ne l}M_{ml}>-q_1X_l+(n-1)(𝖼-c_9),
```
which contradicts (7.13). □

**Lemma 7.9.** Suppose (7.13). Let t<sub>−</sub> = r<sub>+</sub><sup>−2</sup> and t<sub>\*</sub> = s<sup>−2</sup>. Then
```math
\int\Phi(t_*)\,dy+\int_{t_-}^{t_*}\!\!\int\Phi D^2\,dy\frac{dt}t\le C\Theta_0\,\alpha^{-p+𝖼-c_9}\log^2\alpha\,(K+1)E .
```

*Proof.* Let t<sup>(k)</sup> = 4<sup>−k</sup> t<sub>−</sub>, k = 0, 1, …, and let m(t,y) be the smallest index m ≠ l as in Lemma 7.8. Corollary 4.8 with t<sub>1</sub> = t<sup>(k)</sup>, t<sub>2</sub> = t<sub>\*</sub>, j(t,y) = m(t,y), 𝒴 = ∅ gives, if L<sup>2</sup>s<sup>4</sup>H<sub>1</sub>s<sup>−2</sup> ≤ 1 (which holds for small κ),
```math
ℰ(t^{(k)})\le C\Big(\int\Phi(t_*)dy+ℰ(t_*)\Big)+\zetaℰ(t^{(k+1)})+C_\zeta\sum_{M\inℒ}\iint_{ℬ^*,\,t^{(k)}\le t\le t_*}\Phi f_{m(t,y)}^{-2}|M_t*\tilde u_{m(t,y)}|^2dy\frac{dt}t .\qquad(7.15)
```
By Lemma 7.8 the last sum is at most
```math
\Theta_0\,\alpha^{-p+𝖼-c_9}\sum_{M\inℒ}\sum_{m\ne l}\alpha^{(q-1)M_{ml}}\iint_{ℬ^*,\,t^{(k)}\le t\le t_*}f_m^{q-2}|M_t*\tilde u_m|^2dy\frac{dt}t .
```
Let R = t<sup>−1/2</sup> and $`\Sigma_R(x)=f_m(t,y)+W_R*u_m(x)`$, x = 𝖫y, where the convolution is taken in x. As |𝖫y′| ≥ |y′|, (3.1) in the space of the y shows $`W_R*u_m(x)\le C\sum_{j\ge0}2^{-(H-n)j}f_m(4^jt,y)`$, and by (4.8) this is ≤ Cf<sub>m</sub>(t,y) on ℬ<sup>\*</sup>, since H ≥ n+2G<sub>0</sub>+1. So $`f_m^{q-2}\le C\Sigma_R^{q-2}`$ on ℬ<sup>\*</sup>.
With $`\frac{dt}t=2\frac{dR}R`$, s ≤ R ≤ 2<sup>k</sup> r<sub>+</sub>, (7.14) and Proposition 5.1 (integrated over ϱ ∈ [1,2)), the double integral is at most
```math
CK\,E(G_m)\,\beta^{q-1}\log^2(2/\beta)\le CKE\,2^{k(q-1)}\alpha^{-(q-1)M_{ml}}\log^2\alpha .
```
Next, ‖S(t<sub>\*</sub>)‖<sub>∞</sub> ≤ C: e<sup>tΔ<sub>y</sub></sup> is, in the coordinates x, the composition of P<sub>t</sub> and of the heat flow of time (L<sup>2</sup>−1)t in the variables x<sub>m</sub>, m ≠ l; use Lemma 3.5(b). So by (4.4) and 1 < q<sub>1</sub> ≤ 2
```math
\int\Phi(t_*)dy+ℰ(t_*)\le C\int S(t_*)^{q_1}dy\le C\int S(t_*)dy\le CE .
```
Moreover $`E\le\Theta_0\alpha^{-p+𝖼-c_9}E`$, because $`2q_1-wX_l-2q+𝖼-c_9\ge2(q_1-q)-Cc_3>0`$ for small η. So (7.15) reads
```math
ℰ(t^{(k)})\le\zetaℰ(t^{(k+1)})+C'_\zeta2^k\,𝖠,\qquad𝖠=\Theta_0\alpha^{-p+𝖼-c_9}\log^2\alpha\,(K+1)E .
```
As ζ = ¼, we can iterate. As ℰ(t<sup>(k)</sup>) ≤ ℰ(0) < ∞, we get $`ℰ(t_-)\le\sum_k4^{-k}C'2^k𝖠\le C𝖠`$. □

*Proof of Proposition 7.7.* *Levels.* Let λ be in the class and let k<sub>1</sub> ∈ 𝐍 be minimal with $`2^{(H-n)k_1}\ge\alpha^{C_1c_3+2c_8}`$. As x<sub>λ</sub> ∉ 𝒩, (3.1) and (H1) give for m ≠ l
```math
\alpha^{2-x_m}\le CW_r*u_m(x_\lambda)\le C2^{nk_1}P_{4^{k_1}T_\lambda}u_m(x_\lambda)+C2^{-(H-n)k_1}\alpha^{2+c_8},
```
and by Lemma 7.3(b) the last term is at most half of the left side for large α. So $`P_{4^{k_1}T_\lambda}u_m(x_\lambda)\ge c2^{-nk_1}\alpha^{2-x_m}\ge\alpha^{2-x_m-c_{10}}`$ with the number c<sub>10</sub> of 7.1. In particular $`P_{4^{k_1}T_\lambda}u_m(x_\lambda)>\alpha`$, and Lemma 3.5(b) shows
$`8\cdot4^{k_1}T_\lambda\le s^{-2}=t_*`$. Let $`\rho_\lambda=2^{k_1}\sqrt{T_\lambda}`$ and $`\tau_\lambda=8\rho_\lambda^2\in[t_-,t_*]`$. The kernel of e<sup>tΔ<sub>y</sub></sup> in the coordinates x is ≥ L<sup>−(n−1)</sup> p<sub>t</sub>. So with y<sub>λ</sub> = 𝖫<sup>−1</sup>x<sub>λ</sub> and (H2) (in the space of the y)
```math
f_m(\tau_\lambda,y)\ge cf_m(\rho_\lambda^2,y_\lambda)\ge c'\alpha^{2-x_m-c_{10}}\qquad(|y-y_\lambda|<\rho_\lambda,\ m\ne l).
```
Therefore $`\prod_{m\ne l}f_m^w\ge c\,\alpha^{-(n-1)wc_{10}}\Theta_0`$ and, by the definition of G, $`\Phi(\tau_\lambda,\cdot)\ge c\,\alpha^{-2nc_{10}}\Theta_0`$ on $`B'_\lambda:=\{y:|y-y_\lambda|<\rho_\lambda\}`$.

*Hitting.* In the coordinates y, B<sub>λ</sub> is contained in $`\{|y-y_\lambda|<\sqrt{T_\lambda}\}\subset B'_\lambda`$. By Vitali's lemma (the radii are bounded) there is a subset Λ of the class such that the B′<sub>λ</sub>, λ ∈ Λ, are disjoint and every B′<sub>λ</sub> of the class is contained in some 5B′<sub>λ′</sub>, λ′ ∈ Λ. As the B<sub>λ</sub> are disjoint, $`\sum|B_\lambda|\le L^{n-1}5^n\sum_{\lambda\in\Lambda}|B'_\lambda|`$
(with the measure dy on the right). By Lemma 4.1 the function Ψ there satisfies $`(\partial_t-\Delta_y)\Psi\ge-C\Phi D^2/t`$ and Ψ ≥ ½Φ for t ≤ t<sub>\*</sub>. The radii ρ<sub>λ</sub> are of the form 2<sup>ν</sup> ρ<sub>0</sub>. So Lemma 3.2 and Lemma 7.9 give
```math
c\,\alpha^{-2nc_{10}}\Theta_0\sum_{\lambda\in\Lambda}|B'_\lambda|\le C\Big(\int\Phi(t_*)dy+\int_{t_-}^{t_*}\!\!\int\Phi D^2dy\frac{dt}t\Big)\le C\Theta_0\,\alpha^{-p+𝖼-c_9}\log^2\alpha\,(K+1)E .
```
Since 2nc<sub>10</sub> ≤ ⅛c<sub>9</sub>, this proves the proposition. □

### 7.6 End of the proof of Theorem 7.1

**Lemma 7.10.** If η is small enough and α ≥ α<sub>0</sub>, then for every λ with 𝖼 < 3c<sub>3</sub> there is l ∈ {1,…,n} with (7.13).

*Proof.* If not, then $`(q-1)\sum_{m\ne l}M_{ml}<qX_l-(n-1)𝖼+(n-1)c_9`$ for all l. We sum over l. As ∑<sub>l</sub> X<sub>l</sub> = (n−1)X and (n−1)𝖼 = X+𝖽, (7.12) gives
```math
(q-1)\big(X-(n-2)𝖽\big)-O(\eta c_3)< q(n-1)X-n(X+𝖽)+n(n-1)c_9,
```
that is
```math
\big[(n-1)-q(n-2)\big]X+\big[n-(q-1)(n-2)\big]𝖽\le O(\eta c_3).
```
Both brackets are positive numbers depending on n, p only, because $`q<\frac{n-1}{n-2}`$. By (7.8) and Lemma 7.3(a), X, 𝖽 ≥ −O(ηc<sub>3</sub>), and by Lemma 7.3(c) one of them is ≥ ½c<sub>3</sub>−O(ηc<sub>3</sub>). This is a contradiction if η is small. □

By Lemma 7.10, applied to the fixed λ of a class, Proposition 7.7 can be applied to every class with a suitable l. So for each class
```math
\sum_{\lambda\text{ in the class}}|𝒰_\lambda|\le C\alpha^{-𝖼}\sum_{\lambda\text{ in the class}}|B_\lambda|\le C\alpha^{-p-\frac34c_9}(K+1)E .
```
There are at most $`C\alpha^{\varepsilon_I}(\log\alpha)^{n+1}`$ classes, and ε<sub>I</sub> ≤ ¼c<sub>9</sub>. Together with (7.4), (7.6), (7.7) we get $`|𝒰|\le C\alpha^{-p-c_1}(K+1)E`$. This proves Theorem 7.1, hence Theorem 2.4 and Theorem 1. □

## 8. What this does and does not settle

**Settled, if the proof is correct.** For every n ≥ 3 the ℓ<sup>2</sup> decoupling inequality (3) of Bourgain and Demeter (arXiv:1403.5335v3) for the paraboloid in 𝐑<sup>n</sup> holds without the factor δ<sup>−ε</sup> for $`2\le p<\frac{2(n-1)}{n-2}`$. For n = 3 this is the whole range below the critical exponent 4, and the proof does not use `NOTE-DIMENSION-3.md` [editor]. For
n ≥ 4 it is a part of the range asked for. The inequality holds for all ρ-separated sets of caps, and (2.1) for functions with values in a Hilbert space.

**Other proofs in this collection** [editor]. The same statement is Theorem 1 in Part I of `NOTE-ALL-DIMENSIONS.md`, by another AI agent; that text was finished a few hours earlier. For n = 3 there is also the proof in `NOTE-DIMENSION-3.md`. Both proofs for all n follow the same outline (heat flow and induction on the rank, after Kailong Yang and Z. Wang), and at the top rank both
remove heavy slabs of caps, divide the scales into blocks, and stop at the first time t at which P<sub>t</sub>|U(F<sub>m</sub>)|<sup>2</sup> is smaller than α<sup>2−c<sub>3</sub></sup> for some m, as in `NOTE-DIMENSION-3.md`. For the ranks r < n the other text quotes the recursion from the paper `papers/p344-lossless-subcritical-decoupling-paraboloid.pdf`; here it is proved, with another
normalisation of the systems and with the detection of a prescribed wave. At the top rank the other text uses an n-linear local inequality and, for a wave that is cut into slabs, an (n−1)-linear one, and it bounds the volume of the balls by almost orthogonality and a maximal function; here there is, besides the n-linear inequality (Lemma 7.3), one
local inequality for each wave (Lemmas 7.4 and 7.6), and the volume of the balls is bounded by a heat flow for the product of n−1 of the waves (Proposition 7.7).

**Not settled.**

* *n ≥ 4 and $`\frac{2(n-1)}{n-2}\le p<\frac{2(n+1)}{n-1}`$.* The exponent $`\frac{2(n-1)}{n-2}`$ enters at two places which are independent of each other. (1) In the recursion, the step from rank r to rank r+1 uses $`(r-1)\frac qr<1`$, that is $`p<\frac{2r}{r-1}`$, in (4.2) and Lemma 4.4; for r = n−1 this is $`p<\frac{2(n-1)}{n-2}`$. For r transversal waves
in 𝐑<sup>n</sup> this is the range in which the heat flow alone controls the product; beyond it one would have to use the curvature for n−1 transversal waves. (2) At the top rank, the first bracket at the end of the proof of Lemma 7.10 is (n−1)−q(n−2), and the weight w of 7.1 has to satisfy $`\frac q{n-1}<w<\frac1{n-2}`$. For larger p the inequalities of
Section 7 do not contradict each other. This can be seen in the simplest example: all caps are present with equal coefficients and all waves are focused at one point x<sub>λ</sub>. Then, up to small errors, $`T_\lambda=\alpha^{2c_3/(n-1)}`$, x<sub>m</sub> = c<sub>3</sub>, $`𝖼=\frac n{n-1}c_3`$, $`M_{ml}=\frac{c_3}{n-1}`$, so 𝖽 = 0, there is equality in Lemma 7.4 and (7.12), and
(7.13) becomes q−1 ≥ q(n−1)−n, that is $`q\le\frac{n-1}{n-2}`$. For larger q the method gives nothing for this example, although the inequality is true for it up to the critical exponent. So this is a limit of the method, not a sign that Theorem 1 fails. *With the loss $`\exp(C(\log(3+\log\frac1\delta))^C)`$ in place of a constant the inequality is proved in `NOTE-SMALL-LOSS-WHOLE-RANGE.md`: for n = 4, 5, 6 and all $`p<\frac{2(n+1)}{n-1}`$, for n ≥ 7 in a part of this range [editor].* *Without loss it is proved, for every n ≥ 4, in a small part at the left end of this range in the continuation `NOTE-BEYOND-THE-ENERGY-EXPONENT.md`, by the same author [editor].*
* *The critical exponent.* Nothing is said about $`p\ge\frac{2(n+1)}{n-1}`$.
* *The size of the constant.* C(n,p,L,A<sub>0</sub>) is not explicit (Proposition 4.7 and Lemmas 3.6 and 7.5 are proved by compactness; for Proposition 4.7 this is not necessary, see Section 4 of `AUDIT-SECOND-PROOF-A.md` [editor, A 7]), and the proof gives no information about its growth as $`p\to\frac{2(n-1)}{n-2}`$. For n = 3 it must tend to infinity as p → 4, because at p = 4 a constant is false (Lai and Xu, arXiv:2612.26385v1, Theorem 1.1).
* *Other surfaces.* The exact quadratic identities (2.2) are used everywhere. Perturbations of the paraboloid and hyperbolic paraboloids are not treated.

**Dependence on other work.** The proof is self-contained apart from standard facts: Plancherel's theorem, the Hardy-Littlewood maximal theorem, Vitali's covering lemma, real interpolation, interior estimates for the heat equation, Duhamel's formula, the Cauchy-Binet formula, the sublevel estimate for polynomials, the equivalence of norms on polynomials of bounded degree, weak compactness in L<sup>2</sup><sub>loc</sub>, the structure of functions of polynomial growth with spectrum in a linear subspace, and the inequalities of Jensen, Minkowski and Schur [editor, A 8]. It does not use `NOTE-DIMENSION-3.md`, `NOTE-ALL-DIMENSIONS.md`, the theorem of Lai and Xu, or any result with a loss [editor].

### What is due to others

* The restricted inequality with a sup-norm mass and an L<sup>2</sup> energy is the form used for n = 2 by Guth, Maldague and Wang (arXiv:2009.07953v1, Theorem 1.2) and J. Du (arXiv:2612.14426v1, Theorem 1.2). Lemma 2.1 follows J. Du, loc. cit., Section 5. The idea to stop at each point at a scale at which the averages of the square function change
is also due to these papers (for the parabola, there at the critical exponent p = 6). [editor, A 6]
* The monotonicity of averages of products under the heat flow (Lemmas 3.3, 4.1, 4.4): Bennett, Carbery and Tao (arXiv:math/0509262v1, Sections 3 and 4), Bennett, Carbery, Christ and Tao (arXiv:math/0505065v5), and before them Carlen, Lieb and Loss, as is said there. Condition (3.3) is the strict form of the finiteness criterion for localised Brascamp-Lieb
inequalities, Theorem 8.17 of arXiv:math/0505065v5 (Theorem 2.2 of Bennett, Carbery, Christ and Tao, arXiv:math/0505691v1); the proof of Lemma 3.6 uses the same linear algebra as Section 5 of arXiv:math/0505065v5 (Lemma 5.1, Proposition 5.2). [editor, A 9]
* The systems of rank r, the constants M<sub>r</sub> and the recursion, Lemma 3.1, the enriched waves of 3.5, the functional of Lemma 4.1, Lemmas 4.2 and 4.3 and the compactness argument in the proof of Proposition 4.7, the windows, the tree with five grids and its layers, Lemmas 5.2 to 5.4, the two truncations of 6.3 and the averages of 6.4 and 6.5 are adapted from Z. Wang, *Hexagon* 2612.09439v2, Sections 2 to 6, and from Kailong Yang, arXiv:2612.31158v1, Sections 5 and 6 (both for exponential sums on tori). [editor, A 4; the next two points give the places]
* From Yang: the systems of r functions with r approximate normals, the constants M<sub>r</sub> and the inequality $`M_r\le C_\tau+\tau K+C_\tau M_{r+1}`$ (Definitions 6.1 to 6.5, Proposition 6.7); the heat flow for the product, with a correction built from words in the labels (Section 6.2); the detection of a new frequency by compactness (Proposition 6.11); the convex function in the proof of Lemma 3.1 (Lemma 6.13); the layers of mass on a tree of cubes with five shifted grids (Lemma 6.15); the weighted square estimate (Lemmas 5.2 and 6.18); the averages along a line, the division of a window into slots and the change of variables which turn a pair of windows into a new normal (Section 6.7); the two truncations (Sections 6.6 and 6.8). [editor, A 4]
* From Wang, who carries this over to frequencies which satisfy the quadratic relation only up to an error: the error term w and the separation s; the variable v, which controls the error, also under long translations (Section 3.1, (4.6) to (4.8)); the stopping at a time of the size s<sup>−2</sup> (Section 3.2); the form of the proof of the detection (Lemma 3.1); the separation and the error when the rank is raised (Section 5). [editor, A 4]
* The norm ‖·‖<sub>\*</sub>, the transfer to decoupling and the idea of two measures, mass and energy, on one tree are from an earlier text of this collection, the paper `papers/p344-lossless-subcritical-decoupling-paraboloid.pdf` (30 December 2026). Its Theorem B has the range $`p<\frac{2n}{n-1}+\varepsilon_n`$, n ≥ 3. [editor, A 10]

All sources of December 2026 are preprints without peer review.

### What is new here, as far as I know

(i) A second proof of Theorem 1 for n ≥ 4, by way of Theorem 2.4. The first proof is in `NOTE-ALL-DIMENSIONS.md` (30 December 2026); Theorem 2.7 there has the form of Theorem 2.4 here, for another class of systems. (ii) The normal form (S1)-(S3), in which a vector 𝐯 spans the kernel of B and is orthogonal to all labels, for all n and r, and the proof that the recursion preserves it
exactly (Section 6.5). (iii) The detection of a prescribed wave (Lemmas 4.4, 4.5, Proposition 4.7), which allows one to charge the energy to the wave for which the charge is cheapest at the given point. (iv) The estimate for light waves in the form of Proposition 5.1: all n, all directions of a ball 𝒟, gain β<sup>q−1</sup> log<sup>2</sup>(2/β). (v) At the top rank, the flow after the
stopping time with a choice of the charged wave that depends on the point (Lemmas 7.8, 7.9), and the count in Lemma 7.10. [editor, A 3 and A 5]

The following points are in earlier texts of this collection [editor, A 5]. From the paper on n = 3, `papers/p344-lossless-decoupling-paraboloid-three-dimensions.pdf` (30 December 2026; it is the later version of `NOTE-DIMENSION-3.md`), are the hitting lemma (Lemma 4.2 there, Lemma 3.2 here), the classification of the caps by heavy slabs with blocks of scales (Section 10 there, 7.2 here), the heat flow that is stretched in one direction
(Proposition 7.1 there, 7.5 here), and a first form of (iv) (Lemma 6.1 there, for n = 3, with the exponent $`\frac{q-1}2`$ in place of q−1). That paper also has an inequality at one point and one time (Lemma 8.1 there) and the remark that the labels lie in a plane and two of the three waves are tight (Definition 3.5 and Lemma 3.9 there).
Part I of `NOTE-ALL-DIMENSIONS.md` has special systems for all n and all ranks in another normal form (2.3 and Section 3 there), an estimate for light waves for all n with the gain β<sup>q−1−ε′</sup> (Proposition 7.1 there), and the classification with blocks (Section 8 there).

### Why no scale is lost

For the reader who looks for a hidden logarithm of ρ: scales are summed only

* in the integrals $`\iint\Phi D^2dx\frac{dt}t`$ of Section 4, which are bounded by ∫S<sub>0</sub><sup>q</sup> or ∫S(t<sub>\*</sub>)<sup>q<sub>1</sub></sup> (Lemma 3.1);
* in Proposition 5.1 and in 6.3, where the tree lemma (Lemma 5.2) makes the sums over all scales convergent by mass and energy;
* over at most Cα<sup>ε<sub>I</sub></sup> blocks of scales in Section 7, where the number of blocks is controlled by the mass, not by the number of scales, and is compensated by a power of the level α;
* over the dyadic levels α, where Theorem 7.1 gives the factor α<sup>−c<sub>1</sub></sup>.

The stopping time T(x) in 7.3 depends on the point; the sum over its values is controlled by disjoint balls.

