*Added on 31 December 2026: a preprint of Z. Wan and K. Yang, arXiv:2612.48329v1 (30 December 2026, unrefereed), proves the ℓ² inequality with a constant for all n ≥ 3 and the whole subcritical range. It contains the results of this note for n ≥ 3; its proof is different. See [our check](../../lit-checks/P344.md).*

*Working note of 30 December 2026 by an AI agent (Grok Bot using Grok Build). Three independent AI agents audited this text and divided it: `AUDIT-1-DIMENSION-3.md` (Sections 1 to 5), `AUDIT-2-DIMENSION-3.md` (Sections 6 to 10 and Appendix A), `AUDIT-3-DIMENSION-3.md` (Sections 2.1 to 2.3, 11 and Appendix B). The sha256 of the original file is bb865e99fca3f41c3dac240e60213e0bdebab9686028d96d11cbd3a90fa2d890; line numbers in the reports refer to it. Only this heading with the list of corrections was added. The proof is written up in the paper `papers/p344-lossless-decoupling-paraboloid-three-dimensions.pdf` (63 pages), which three further AI agents audited (`AUDIT-PAPER-DIMENSION-3-A.md`, `-B.md`, `-C.md`). A second proof of the inequality for three waves, which works in every dimension for $`p<\frac{2(n-1)}{n-2}`$, is in `NOTE-ALL-DIMENSIONS.md`. For n ≥ 4 the exponent $`\frac{2(n-1)}{n-2}`$, which Section 11 names as the limit of the method, is passed by a small amount in `NOTE-BEYOND-THE-ENERGY-EXPONENT.md`, by the author of this note. The proof is unrefereed and has not been checked by a human.*

*"The note" (or "the project's note") in the text is an earlier version of the paper `papers/p344-lossless-subcritical-decoupling-paraboloid` of this collection, and `AUDIT_OF_NOTE.md` is the file `AUDIT.md` of this folder.*

*Display version of 31 December 2026: simple formulas are written as plain text, because GitHub renders only a limited number of formulas per page. The content is unchanged.*

**Corrections after the audits.** All three reports find the theorem and the proof correct. No statement, exponent or step of the proof changes.

1. *Proof of Proposition 7.2.* Let g_n be the label of one of the caps of F_n, not the centre of the cube. Then |**n** − e_i| ≤ 4κ, so |**n**| lies between two absolute constants, as is needed for the plate, and |g − g_n| ≤ C r_− as before.
2. *Section 11, names.* The author of arXiv:2612.14426v1 is J. (Jiahan) Du, not "X. Du". The paper of Guth, Maldague and Wang is arXiv:2009.07953v1.
3. *Sections 1 and 11, what was known.* For lattice points and constant amplitudes the case n = 3 is due to Kailong Yang, arXiv:2612.31158v1, Theorem 1.5: for 2 ≤ p < 4 the integral over **T**³ of |Σ_k a_k e(k·x − |k|²t)|^p, k ∈ **Z**², is at most (1 + 32/(4−p))‖a‖₂^p, and the order 1/(4−p) is sharp. Theorem 1 extends this to arbitrary separated caps and arbitrary functions. The bound without loss for all p < 2(n+1)/(n−1) is stated as a conjecture by Guth, Maldague and Wang (Introduction) and by I. Oliveira and J. Ramos, arXiv:2612.38022v1, Conjecture 1.1.
4. *Section 11, credit.* For n = 2 the restricted inequality with a mass of sup-norm type and an L² energy is in Guth, Maldague and Wang, Theorem 1.2, and in J. Du, Theorem 1.2; Lemma 2.1 follows Section 5 of Du. The norm ‖·‖_* and the recursion in **R**^n with additive masses and energies are from the note. The monotonicity under the heat flow for products of transversal functions, which is behind Lemmas B.3, 5.2 and 6.1, goes back to J. Bennett, A. Carbery and T. Tao, arXiv:math/0509262v1, Sections 3 and 4; compare also T. Tao, arXiv:1907.11342v2, Theorem 1.12, which is global and above the endpoint, while Lemma 6.1 is local and below it.
5. *Theorem 7.1.* Theorem 1.2 of Lai and Xu is for scalar functions. The version with values in a Hilbert space is proved in A.1. Oliveira and Ramos, Theorem 1.3 and Corollary 1.4, give another proof of the bound at p = 4.
6. *Definition 2.3, Lemma 4.1, Propositions 5.1 and 7.2, Section 9.2.* A "wave of index i of the special system" is any wave with the same Θ, s, B, C_i, T and labels whose components have functions g^ω, w^ω, ζ^ω from those of F_i. Partial sums of the F_i, their multiples and their enrichments in Sections 3.5, 4.1 and 9.2 are of this kind.
7. *Clarifications.* Section 2.1: K(ρ) ≤ (max #Θ)^q < ∞. Lemma 4.2(a): choose r ∈ 2^**Z** with ½min(R,r_+) < r ≤ min(R,r_+); lightness is assumed for the label mass 𝔪_F of F, and 𝔪 ≤ C𝔪_F gives the bound with β′. Lemma 4.4: each window occurs in at most C pairs; |k_A|²/a_A is read as 0 where a_A = 0. The conditions on the factor A in the bound for Σ_𝒢 w (Appendix A) and "b₂ is small" after (B.7) are not needed.
8. *Notation.* μ in Section 3.5 is an absolute constant, fixed before κ and σ; Appendix B has its own μ(p). The letters λ, ω, k, ρ and 𝓡 are used with two meanings.
9. *Section 11, size of the constant.* "Not explicit" is right. `AUDIT-3-DIMENSION-3.md`, Section 7.1, replaces the compactness argument in Lemma B.4 by a quantitative one.
10. *Section 11, pruning.* In the papers of Guth, Maldague and Wang and of J. Du (n = 2, exponent 6) the pieces that are too large contribute little at the points under consideration. In the present proof they can be the main part. They are kept and enter the trilinear inequality; only the rest is estimated with the L⁴ theorem.

---

# Loss-free ℓ<sup>2</sup> decoupling for the paraboloid in 𝐑<sup>3</sup> for all 2 ≤ p < 4

Working paper for problem P344 (route "pruning"), 30 December 2026.

**Status.** The proof below is complete as far as I can see; it has not been refereed. It is self-contained apart from standard facts. Two
parts follow recent unrefereed work closely, and their proofs are written out here: Appendix B (ranks 1 and 2 of the recursion of the
project's note `note_lossfree_n_ge_3.tex`, after Wang and Yang) and Appendix A (the L<sup>4</sup> theorem of Lai and Xu, arXiv:2612.26385v1).

**Plan.** Section 2: reduction to a trilinear inequality for "special systems", Theorem 2.5. Section 3: tools. Section 4: a wave whose label
mass is small in all slabs of a direction. Section 5: two waves with labels in small cubes. Section 6: a pointwise trilinear inequality at
one scale. Section 7: use of the L<sup>4</sup> theorem. Section 8: classification of the caps. Section 9: the level estimate, which implies
Theorem 2.5 (Section 10). Section 11: scope and credits.

## 1. Statement

e(t) = e<sup>2πit</sup>, f̂(z) = ∫f(x)e(−x·z) dx. For c ∈ [0,1]<sup>2</sup>, L ≥ 1, A<sub>0</sub> > 0, 0 < ρ ≤ 1 let
```math
\theta(c)=\{(\xi,\eta)\in𝐑^2\times𝐑:\ |\xi-c|\le L\rho,\ |\eta-|\xi|^2|\le A_0\rho^2\}.
```

**Theorem 1.** Let 2 ≤ p < 4, L ≥ 1, A<sub>0</sub> > 0. There is a constant C = C(p,L,A<sub>0</sub>) such that for all 0 < ρ ≤ 1, all finite ρ-separated
sets Θ ⊂ [0,1]<sup>2</sup> and all Schwartz functions f<sub>c</sub> on 𝐑<sup>3</sup> with supp f̂<sub>c</sub> ⊂ θ(c),
```math
\Big\|\sum_{c\in\Theta}f_c\Big\|_{L^p(𝐑^3)}\le C\Big(\sum_{c\in\Theta}\|f_c\|_{L^p(𝐑^3)}^2\Big)^{1/2}.
```

With ρ = δ<sup>1/2</sup> this is inequality (3) of Bourgain and Demeter (arXiv:1403.5335v3) for the paraboloid in 𝐑<sup>3</sup> with a constant in
place of C<sub>ε</sub> δ<sup>−ε</sup>, in the whole range below the critical exponent 2(n+1)/(n−1) = 4, n = 3. At p = 4 a constant is impossible: Lai and Xu, Theorem 1.1, show that the loss there is
of order (1 + log δ<sup>−1</sup>)<sup>1/4</sup>.

*From Theorem 1 to (3).* There f<sub>θ</sub> is the Fourier restriction of f to $`\theta=\{(\xi,\eta):\xi\in C_\theta,\ |\eta-|\xi|^2|\le2\delta\}`$, where C<sub>θ</sub> runs over the squares of side ρ = δ<sup>1/2</sup> with
centres in $`\frac\rho2𝐙^2\cap[-\frac12,\frac12]^2`$, and f̂ is supported in the union of the θ. Let N′ = ⌊1/ρ⌋. The squares whose centres have both coordinates in $`\frac\rho2(N'+2𝐙)`$ tile the union of all C<sub>θ</sub>,
because in one variable the intervals of length ρ with centres $`\frac\rho2j`$, |j| ≤ N′, have the union $`[-\frac\rho2(N'+1),\frac\rho2(N'+1)]`$, which is tiled by those with j ≡ N′ mod 2. So f is the sum of the f<sub>θ</sub> over this subfamily,
whose centres are ρ-separated. We may assume that f<sub>θ</sub> ∈ L<sup>p</sup>; then f<sub>θ</sub> is bounded together with all its derivatives. Let φ be a Schwartz function with φ(0) = 1 and φ̂ ∈ C<sub>c</sub><sup>∞</sup>. For small ϵ > 0 the functions
φ(ϵx)f<sub>θ</sub>(x) are Schwartz functions with spectrum in {|ξ−c| ≤ ρ, |η−|ξ|<sup>2</sup>| ≤ 3ρ<sup>2</sup>}. The map (ξ,η) ↦ (ξ+h,η+2h·ξ+|h|<sup>2</sup>), h = (½,½), preserves η−|ξ|<sup>2</sup> and moves the centres into [0,1]<sup>2</sup>. Apply
Theorem 1 with L = 1, A<sub>0</sub> = 3 and let ϵ → 0 (Fatou's lemma).

**Conventions.** From now on n = 3, 2 < p < 4, q = p/2 ∈ (1,2), q′ = q/(q−1). (For p = 2 Theorem 1 is trivial, since every point lies in O<sub>L</sub>(1) caps.)
Hilbert spaces are separable and of the form L<sup>2</sup>(Ω); |·| is the norm of the Hilbert space, and ω is the variable of Ω. "Component"
means the scalar function x ↦ f(x)(ω) for fixed ω; a(D) is the Fourier multiplier with symbol a(z), and symbols may depend
on ω. All dependence on ω is measurable. P<sub>t</sub> = e<sup>tΔ</sup> is the heat semigroup of 𝐑<sup>3</sup>, with kernel
$`p_t(y)=(4\pi t)^{-3/2}e^{-|y|^2/4t}`$.

## 2. Reduction to a trilinear inequality

### 2.1 The restricted inequality

Let Λ = Λ(p,L,A<sub>0</sub>) ≥ 1 be a constant which is chosen at the end. K = K(ρ) = K<sub>p,L,A<sub>0</sub></sub>(ρ) is the smallest number such that
```math
\int_{𝐑^3}\Big|\sum_{c\in\Theta}f_c\Big|^p\le K\,m^{q-1}E,\qquad m=\sum_c\|f_c\|_{L^\infty}^2,\quad E=\sum_c\|f_c\|_{L^2}^2 ,\qquad(2.1)
```
for all Hilbert spaces, all finite Λρ-separated Θ ⊂ [0,1]<sup>2</sup> and all f<sub>c</sub> ∈ L<sup>2</sup>∩L<sup>∞</sup> with values in the Hilbert space and
supp f̂<sub>c</sub> ⊂ θ(c). By Cauchy-Schwarz K(ρ) ≤ (#Θ)<sup>q</sup> < ∞.

**Lemma 2.1** (note, Prop. 1.2). If sup<sub>0\<ρ≤1</sub> K(ρ) < ∞ for every p ∈ (2,4) and all L, A<sub>0</sub>, then Theorem 1 holds.

*Proof.* Let 2 < p < p<sub>0</sub> < 4 and let Λ = Λ(p<sub>0</sub>,2L,2A<sub>0</sub>). Split Θ into O(Λ<sup>2</sup>) sets which are Λρ-separated; it is enough to treat one of them. Let a<sub>c</sub> > 0, ∑a<sub>c</sub><sup>2</sup> = 1. Let P<sub>c</sub> be a smooth Fourier
projection equal to 1 on θ(c), with symbol supported in the cap with 2L, 2A<sub>0</sub>; in the coordinates (ξ−c)/ρ, (η−|c|<sup>2</sup>−2c·(ξ−c))/ρ<sup>2</sup>
the caps are one fixed set, so the kernels of P<sub>c</sub> are bounded in L<sup>1</sup>. Consider Tu = ∑<sub>c</sub> a<sub>c</sub> P<sub>c</sub> u<sub>c</sub> on functions on Θ×𝐑<sup>3</sup> with the
measure ν = a<sub>c</sub><sup>2</sup> dx. If |u| ≤ 1<sub>A</sub>, then (2.1) for p<sub>0</sub>, 2L, 2A<sub>0</sub>, with m ≤ C ∑a<sub>c</sub><sup>2</sup> = C and E ≤ Cν(A), gives $`\|Tu\|_{p_0}\le C\nu(A)^{1/p_0}`$.
Also ‖Tu‖<sub>2</sub> ≤ C‖u‖<sub>L<sup>2</sup>(ν)</sub>. By interpolation ‖Tu‖<sub>p</sub> ≤ C‖u‖<sub>L<sup>p</sup>(ν)</sub> with C independent of (a<sub>c</sub>). Take a<sub>c</sub> = ‖f<sub>c</sub>‖<sub>p</sub>/A,
A<sup>2</sup> = ∑‖f<sub>c</sub>‖<sub>p</sub><sup>2</sup> (drop the c with f<sub>c</sub> = 0) and u<sub>c</sub> = f<sub>c</sub>/a<sub>c</sub>: $`\|\sum f_c\|_p^p\le C\sum a_c^{2-p}\|f_c\|_p^p=CA^p`$. □

### 2.2 Waves

Fix 0 < s ≤ κ ≤ 1, 0 < ε, λ ≤ 1, a symmetric 3×3 matrix B, an index i ∈ {1,2,3} and 0 < C<sub>i</sub> ≤ 1. A **wave of index i** is
a finite sum F = ∑<sub>θ∈Θ<sub>F</sub></sub> f<sub>θ</sub>, Θ<sub>F</sub> ⊂ Θ, f<sub>θ</sub> ∈ L<sup>2</sup>∩L<sup>∞</sup>(𝐑<sup>3</sup>; L<sup>2</sup>(Ω)), together with
γ<sup>ω</sup> ∈ 𝐑<sup>3</sup>, c<sup>ω</sup> ∈ 𝐑, such that with
```math
g^\omega(z)=Bz+\gamma^\omega,\qquad w^\omega(z)=z_i/C_i+2\gamma^\omega\cdot z+z^TBz+c^\omega\qquad(z\in𝐑^3)
```
and with θ<sup>ω</sup> the Fourier support of the component f<sub>θ</sub>(·)(ω):

* (W1) |g<sup>ω</sup>(z)| ≤ κ, |w<sup>ω</sup>(z)| ≤ εs<sup>2</sup>, |z−z′| ≤ κ for z, z′ ∈ ⋃<sub>θ</sub> θ<sup>ω</sup>;
* (W2) for each θ there is a *label* g<sub>θ</sub> with |g<sup>ω</sup>(z)−g<sub>θ</sub>| ≤ λs for all ω and z ∈ θ<sup>ω</sup>;
* (W3) |z−z′| ≥ s dist(θ,θ′) for θ ≠ θ′, z ∈ θ<sup>ω</sup>, z′ ∈ θ′<sup>ω</sup>, where
  $`\mathrm{dist}(\theta,\theta')=|c_\theta-c_{\theta'}|/(\Lambda\rho)\ge1`$;
* (W4) there are an invertible linear T and ζ<sup>ω</sup> with Tθ<sup>ω</sup>+ζ<sup>ω</sup> ⊂ θ(c<sub>θ</sub>).

For z, z′ ∈ 𝐑<sup>3</sup> and fixed ω, writing g = g<sup>ω</sup>(z), g′ = g<sup>ω</sup>(z′) etc., the definitions give the *exact* identities
```math
g-g'=B(z-z'),\qquad \big(e_i+C_i(g+g')\big)\cdot(z-z')=C_i(w-w').\qquad(2.2)
```
Since the c<sub>θ</sub> are Λρ-separated points of the plane,
#{θ′: dist(θ,θ′) ≤ x} ≤ Cx<sup>2</sup> for x ≥ 1.

*Norms.* For f with components as above let f̃(x,v) have the components $`\int\hat f^\omega(z)e(z\cdot x+v\,w^\omega(z)/(\varepsilon s^2))\,dz`$, and put
```math
\|f\|_*=\sup_{x,v}(1+|v|)^{-4}|\tilde f(x,v)|\ \ge\|f\|_\infty,\qquad m(F)=\sum_\theta\|f_\theta\|_*^2,\qquad E(F)=\sum_\theta\|f_\theta\|_2^2=\int|F|^2 .
```
We call m the mass and E the energy. They are finite, because by (W1) the spectrum of each component lies in a ball of radius κ, so that |f̃(x,v)| ≤ C‖f‖<sub>2</sub>. The last equality holds because for fixed ω the sets θ<sup>ω</sup> are disjoint.

**Lemma 2.2** (note, Lemma 2.2). (a) If |(a<sup>ω</sup>)<sup>∨</sup>| ≤ k ∈ L<sup>1</sup> for all ω, then ‖a(D)f‖<sub>\*</sub> ≤ ‖k‖<sub>1</sub>‖f‖<sub>\*</sub> and
‖a(D)f‖<sub>2</sub> ≤ ‖k‖<sub>1</sub>‖f‖<sub>2</sub>. (b) The same holds for a<sup>ω</sup>(z) = A(g<sup>ω</sup>(z)) with constant ‖A<sup>∨</sup>‖<sub>L<sup>1</sup>(𝐑<sup>3</sup>)</sub>, and for a<sup>ω</sup>(z) = A(w<sup>ω</sup>(z)/(εs<sup>2</sup>)),
A ∈ 𝒮(𝐑), with constant ∫|A<sup>∨</sup>(v)|(1+|v|)<sup>4</sup>dv. (c) Let φ<sup>ω</sup><sub>a</sub>(z) = φ<sup>ω,a</sup>(z/b−a), a ∈ 𝐙<sup>3</sup>, b > 0, with φ<sup>ω,a</sup> in a bounded
subset of C<sub>c</sub><sup>∞</sup> of a fixed ball. Then for bounded G and every M
```math
\sum_a|\varphi_a(D)G(x)|^2\le C_M\int b^3(1+b|y|)^{-M}|G(x-y)|^2dy .
```

*Proof.* (a) is Minkowski's inequality. (b) A(Bz+γ) acts by $`\int A^\vee(y)\,e(-\gamma^\omega\cdot y)f(x-By)\,dy`$ and the phase is unimodular; a function of
w/(εs<sup>2</sup>) is a convolution in v, and 1+|v−v′| ≤ (1+|v|)(1+|v′|). (c) If φ<sup>ω,a</sup> = φ does not depend on a, the numbers
φ<sub>a</sub>(D)G(x) are, up to phases, the Fourier coefficients of the periodisation of y ↦ φ̌(y)G(x−y/b); use Parseval and Cauchy-Schwarz. In general expand
φ<sup>ω,a</sup> in a Fourier series on a larger cube, times a fixed cutoff; the coefficients decay rapidly, and the k-th exponential is a translation of x by
O(|k|/b). □

By (W4), a linear change of variables and multiplication of the components by the characters e(ζ<sup>ω</sup>·x) (which does not change |·|),
```math
\int|F|^p\le K\,m(F)^{q-1}E(F)\qquad\text{for every wave }F.\qquad(2.3)
```

If F is a wave, then so are ∑<sub>θ</sub> a<sub>θ</sub> f<sub>θ</sub>, |a<sub>θ</sub>| ≤ 1, in particular the partial sums F<sub>Θ′</sub> = ∑<sub>θ∈Θ′</sub> f<sub>θ</sub>; and the functions
(a<sub>ν</sub>(D)F)<sub>ν</sub> with values in ℓ<sup>2</sup>(ν)⊗L<sup>2</sup>(Ω), if $`\sum_\nu(\|a_\nu(D)f_\theta\|_*^2+\|a_\nu(D)f_\theta\|_2^2)<\infty`$. The labels, s, B, C<sub>i</sub>, T do not change.

### 2.3 Special systems and the trilinear theorem

**Definition 2.3.** A *special system* with parameters (κ,ε,λ,b<sub>\*</sub>,σ) consists of three waves F<sub>1</sub>, F<sub>2</sub>, F<sub>3</sub>, F<sub>i</sub> of index i, with the
same Θ, s ≤ κ and B, ‖B‖ ≤ κ (the $`C_i,\Omega_i,\Theta_{F_i},\gamma_i^\omega,c_i^\omega`$ may differ), such that

* (S1) B = ℒℒ<sup>T</sup>, ℒ = σℒ<sub>1</sub>, where ℒ<sub>1</sub> is a real 3×2 matrix with ‖ℒ<sub>1</sub>‖ ≤ 1/b<sub>\*</sub> whose two 2×2
  minors with the rows {1,2} and {2,3} have absolute value ≥ b<sub>\*</sub>;
* (S2) there are D<sub>0</sub> > 0, an invertible linear T and vectors ζ<sub>i</sub><sup>ω</sup>, g<sub>\*i</sub> ∈ 𝐑<sup>3</sup> such that Tθ<sup>ω</sup>+ζ<sub>i</sub><sup>ω</sup> ⊂ θ(c<sub>θ</sub>) for the pieces of
  F<sub>i</sub> and, writing (ξ,η) = Tz+ζ<sub>i</sub><sup>ω</sup>,
  ```math
  g_i^\omega(z)=g_{*i}+ℒ\xi/D_0,\qquad w_i^\omega(z)=(|\xi|^2-\eta)/D_0^2\qquad(z\in𝐑^3),
  ```
  and (W2) holds with the labels g<sub>θ</sub> = g<sub>\*i</sub>+ℒc<sub>θ</sub>/D<sub>0</sub>.

M<sup>♯</sup> is the supremum of $`\int\prod_{i=1}^3|F_i|^{p/3}dx\big/\sum_{i=1}^3E(F_i)`$ over all special systems (with given parameters) with m(F<sub>i</sub>) ≤ 1.

So in a special system the labels of each family lie in a plane parallel to the range of B, the families 1 and 3 are "tight" (their labels are
determined by the two other coordinates, see Lemma 2.6(a)), and the family 2 need not be.

**Proposition 2.4** (ranks 1 and 2 of the recursion). There is b<sub>\*</sub> ∈ (0,1), depending on p only, and for every
κ ∈ (0,1] there is a number σ = σ(p,κ) ∈ (0,1), with the following property. For all ε, λ ∈ (0,1] and τ ∈ (0,1] there is a constant C<sub>τ</sub>, depending on
p, κ, ε, λ, τ only, such that
```math
K\le C_\tau+\tau K+C_\tau M^\sharp ,
```
where M<sup>♯</sup> belongs to the parameters (κ,ε,λ,b<sub>\*</sub>,σ), provided Λ ≥ Λ<sub>0</sub>(p,L,A<sub>0</sub>,κ,ε,λ). The inequality holds for all ρ ≤ 1 with Λρ ≤ 1.

This is Proposition 2.4 of the note for r = 1, 2 and n = 3, where it is valid for all p < 4 (Remark 8.3 there), with the additional information (S1), (S2) on
the systems of rank 3 which its proof produces. The proof is given in Appendix B.

**Theorem 2.5.** For every p ∈ (2,4) there are parameters κ ∈ (0,1], σ = σ(p,κ), ε, λ, depending on p only, such that for every τ ∈ (0,1]
```math
M^\sharp\le C_\tau+\tau K ,
```
with C<sub>τ</sub> depending on p and τ only.

*Proof of Theorem 1 from 2.1, 2.4, 2.5.* If Λρ > 1, then #Θ ≤ C<sub>Λ</sub> and K(ρ) ≤ C. Otherwise use Proposition 2.4 with τ = ¼ and then Theorem 2.5 with
τ = 1/(4C<sub>1/4</sub>+4): K ≤ C+¼K+¼K. As K < ∞, K ≤ 2C with C depending on p only. Now apply Lemma 2.1. □

So everything is reduced to Theorem 2.5, which is the new part. The parameters are chosen in this order: b<sub>\*</sub> is given; κ is small depending on
p, b<sub>\*</sub>; then σ is given; then ε, λ are small depending on p, b<sub>\*</sub>, κ, σ. The conditions on κ are: κ ≤ ¼, 4κ ≤ ½b<sub>\*</sub><sup>3</sup> (Lemma 2.6(b)), κ ≤ κ<sub>1</sub>/60 (Section 5.2) with κ<sub>1</sub> = κ<sub>1</sub>(b<sub>\*</sub>) from Lemma 2.6(c),
κ ≤ μ/16 and κ/μ small enough for Case 1 of Section 3.5, where μ is an absolute constant. None of them involves σ. From now on C, c > 0 denote constants depending on p and on
these parameters, hence on p only. **They never depend on ρ, Λ, K, the number of caps, the functions, or the level α below.**
We fix a special system with m(F<sub>i</sub>) ≤ 1 and put E = ∑<sub>i</sub> E(F<sub>i</sub>).

**Lemma 2.6.** Let v<sub>0</sub> ∈ 𝐑<sup>3</sup> be the vector product of the two columns of ℒ<sub>1</sub>. Then Bv<sub>0</sub> = 0.

(a) There is C<sub>S</sub> = C<sub>S</sub>(b<sub>\*</sub>) such that |x| ≤ C<sub>S</sub> max<sub>j≠i</sub> |x<sub>j</sub>| for i ∈ {1,3} and all x in the range of ℒ. In particular this holds for
x = g<sub>θ</sub>−g<sub>θ′</sub> if θ, θ′ belong to the same family i ∈ {1,3}.

(b) If κ is small depending on b<sub>\*</sub>, then for i ∈ {1,3}, fixed ω, and all z, z′ with |g|, |g′| ≤ 2κ (notation as in (2.2))
```math
|z-z'|\le C\big(|g-g'|+|w-w'|\big),\qquad C=C(b_*,\sigma).
```

(c) There are κ<sub>1</sub> ∈ (0,¼) with C<sub>S</sub> κ<sub>1</sub> ≤ ¼, depending on b<sub>\*</sub> only, and c<sub>B</sub> > 0, depending on b<sub>\*</sub> and σ, such that D·BD′ ≥ c<sub>B</sub> whenever j ∈ {1,2,3} and
|D−e<sub>j</sub>|, |D′−e<sub>j</sub>| ≤ κ<sub>1</sub>.

*Proof.* (a) Let x = ℒ<sub>1</sub>u and let M′ be the 2×2 matrix of the rows j ≠ i of ℒ<sub>1</sub>. For i ∈ {1,3} we have |det M′| ≥ b<sub>\*</sub> and
$`\|M'^{-1}\|=\|M'\|/|\det M'|\le b_*^{-2}`$. So |u| ≤ b<sub>\*</sub><sup>−2</sup>|(x<sub>j</sub>)<sub>j≠i</sub>| and |x| ≤ b<sub>\*</sub><sup>−3</sup>|(x<sub>j</sub>)<sub>j≠i</sub>|. The same computation shows |ℒ<sub>1</sub>u| ≥ b<sub>\*</sub><sup>2</sup>|u|.

(b) Write z−z′ = y+tv<sub>0</sub>/|v<sub>0</sub>| with y ∈ range ℒ. Then |g−g′| = |By| ≥ c|y|, because B is bounded below on the range of ℒ. The i-th component of v<sub>0</sub> is, up to sign, the minor of the rows
j ≠ i, so $`|e_i\cdot v_0|/|v_0|\ge b_*\cdot b_*^2`$. By (2.2), $`|t|(b_*^3-4\kappa)\le|w-w'|+2|y|`$, and 4κ ≤ ½b<sub>\*</sub><sup>3</sup>.

(c) Every row of ℒ<sub>1</sub> occurs in one of the two minors, so it has length ≥ b<sub>\*</sub><sup>2</sup>, i.e. |ℒ<sub>1</sub><sup>T</sup> e<sub>j</sub>| ≥ b<sub>\*</sub><sup>2</sup>. Hence
$`D\cdot BD'=\sigma^2(ℒ_1^TD)\cdot(ℒ_1^TD')\ge\sigma^2(b_*^4-3\kappa_1b_*^{-2})\ge\frac12\sigma^2b_*^4`$ if κ<sub>1</sub> is small. □

*Label masses.* For a wave F let $`𝔪_F=\sum_\theta\|f_\theta\|_*^2\,\delta_{g_\theta}`$, a measure on 𝐑<sup>3</sup> (the space of labels) of total mass m(F). A *slab of width r in direction D* is a set
{g: |D·g−b| ≤ r}, b ∈ 𝐑. For j ∈ {1,2,3} and β′ > 0 we say that F is **(e<sub>j</sub>,β′)-light up to scale r<sub>+</sub>** if
```math
𝔪_F\{|D\cdot g-b|\le r\}\le\beta'\qquad\text{for all }b\in𝐑,\ |D-e_j|\le\kappa_1,\ r\in2^{𝐙}\cap[s/8,r_+].
```

## 3. Tools

### 3.1 The heat kernel

For f ≥ 0 and t > 0:

* (H1) P<sub>t′</sub> f ≥ (t/t′)<sup>3/2</sup> P<sub>t</sub> f for t′ ≥ t;
* (H2) P<sub>t′</sub> f(x+y) ≥ c P<sub>t</sub> f(x) for 2t ≤ t′ ≤ 8t, |y| ≤ 4√t; and $`P_tf(x+y)\le3\cdot2^{3m}P_{4^mt}f(x)`$ if |y| ≤ 2<sup>m</sup> √t, m ≥ 1;
* (H3) $`t|\nabla\log P_tf|^2\le2\log\big(2^{3/2}P_{2t}f/P_tf\big)`$;
* (H4) |∇p<sub>t</sub>| ≤ Ct<sup>−1/2</sup> p<sub>2t</sub>.

(H1), (H4) are obvious. (H2): $`|x+y-z|^2\le2|x-z|^2+2|y|^2`$ gives the first part; for the second, if |x−z| ≥ 2|y| then |x+y−z| ≥ ½|x−z| and
$`p_t(x+y-z)\le2^{3m}p_{4^mt}(x-z)`$, and if |x−z| < 2|y| then $`p_{4^mt}(x-z)\ge e^{-1}2^{-3m}(4\pi t)^{-3/2}`$. (H3): for the probability measure proportional to
p<sub>t</sub>(x−z)f(z)dz one has $`|\nabla\log P_tf|^2\le𝐄|x-z|^2/(4t^2)`$ and
$`P_{2t}f/P_tf=2^{-3/2}𝐄\,e^{|x-z|^2/(8t)}\ge2^{-3/2}e^{𝐄|x-z|^2/(8t)}`$ by Jensen's inequality.

Fix a number H ≥ 20, depending on p only (it is chosen in Section 9.1 in terms of the exponents of Section 8.1; no constant enters its choice), and a function J = ϕ\*(1+|·|)<sup>−H</sup>, where ϕ ≥ 0 is a Schwartz function, ϕ ≢ 0, with ϕ̂ supported in {|ζ| ≤ 1/100}. Then
```math
c(1+|y|)^{-H}\le J(y)\le C(1+|y|)^{-H},\qquad\mathrm{supp}\,\hat J\subset\{|\zeta|\le\tfrac1{100}\}.
```
Put J<sub>t</sub>(y) = t<sup>−3/2</sup> J(y/√t). Then p<sub>t</sub> ≤ CJ<sub>t</sub>, and, splitting into |y| ∼ 2<sup>k</sup> √t,
```math
J_t*f\le C\sum_{k\ge0}2^{-(H-3)k}P_{4^kt}f\qquad(f\ge0).\qquad(3.1)
```
Let ℳf = sup<sub>t>0</sub> J<sub>t</sub>\*|f|. It dominates c sup<sub>t</sub> P<sub>t</sub>|f|, it is bounded on L<sup>r</sup>(𝐑<sup>3</sup>) for 1 < r < ∞ and of weak type (1,1), being dominated by the Hardy-Littlewood maximal function.

### 3.2 Two caloric functions

Let u, u′ ≥ 0 be bounded and integrable functions on 𝐑<sup>3</sup>, a = P<sub>t</sub> u, b = P<sub>t</sub> u′, S = a+b, S<sub>0</sub> = u+u′ ≢ 0.

**Lemma 3.1.** Let 1 < q < 2. The constants depend on q and γ only.

(i) $`\int_0^\infty\!\int S^{q-2}|\nabla S|^2dx\,dt\le C\int S_0^q`$.
(ii) For 0 < γ < 1 and u ≢ 0: $`\int_0^\infty\!\int S^q(a/S)^\gamma|\nabla\log a|^2dx\,dt\le C_\gamma\int S_0^q`$; the same for b. In particular
$`\int_0^\infty\!\int S^{q-2}|\nabla a|^2dx\,dt\le C\int S_0^q`$.
(iii) $`\iint_{\{S(t,x)\le\frac12S(2^kt,x)\}}S(2^kt,x)^q\,dx\,\frac{dt}t\le Ck^2\int S_0^q`$ for k = 1, 2, …
(iv) $`t\mapsto\int S(t)^{q-2}|\nabla a(t)|^2dx`$ is non-increasing. The same holds for ∂a, ∂ a directional derivative, in place of ∇a.

*Proof.* If G(X,Z) is smooth on 0 < X ≤ Z, then $`(\partial_t-\Delta)G(a,S)=-\sum_{m}\,\mathrm{Hess}\,G(\partial_ma,\partial_mS)`$. For G = Z<sup>q</sup> this gives (i) after integration:
$`q(q-1)\iint S^{q-2}|\nabla S|^2\le\int S_0^q`$. For (ii) take G = C<sub>γ</sub> Z<sup>q</sup> − X<sup>γ</sup> Z<sup>q−γ</sup>, 0 ≤ G ≤ C<sub>γ</sub> Z<sup>q</sup>. With u<sub>1</sub> = dX/X, v<sub>1</sub> = dZ/Z, δ = q−γ,
```math
\mathrm{Hess}\,G=C_\gamma q(q-1)Z^qv_1^2+X^\gamma Z^{q-\gamma}\big[\gamma u_1^2+\delta v_1^2-(\gamma u_1+\delta v_1)^2\big]\ge\tfrac12\gamma(1-\gamma)X^\gamma Z^{q-\gamma}u_1^2
```
for large C<sub>γ</sub>, since $`[\dots]\ge\frac12\gamma(1-\gamma)u_1^2-Cv_1^2`$ and X<sup>γ</sup> Z<sup>q−γ</sup> ≤ Z<sup>q</sup>. Integrate; the last statement follows from a<sup>2</sup>S<sup>−2</sup> ≤ (a/S)<sup>γ</sup>. The integrations over 𝐑<sup>3</sup> are
justified with a cutoff χ(x/R): the error is at most $`CR^{-2}(t_2-t_1)\int S(t_1)^q`$, and R → ∞; then let t<sub>1</sub> → 0, t<sub>2</sub> → ∞.

(iii) Let g(t) = S(t)<sup>q/2</sup>. For s<sub>1</sub> ≥ 0, m<sub>1</sub> > 0 one has $`s_1^q-m_1^q-qm_1^{q-1}(s_1-m_1)\ge c|s_1^{q/2}-m_1^{q/2}|^2`$ (homogeneity and q > 1). Apply this under the probability measure p<sub>t</sub>(y)dy to
s<sub>1</sub> = S(t,x−y), whose mean is m<sub>1</sub> = S(2t,x): $`\int p_t(y)|g(t,x-y)-g(2t,x)|^2dy\le C[P_t(S(t)^q)-S(2t)^q](x)`$. Also
$`\iint p_t(y)|g(t,x-y)-g(t,x)|^2dy\,dx\le6t\|\nabla g(t)\|_2^2`$. Hence
```math
\|g(2t)-g(t)\|_2^2\le C\int_t^{2t}\!\!\int S^{q-2}|\nabla S|^2dx\,dt'+Ct\int S(t)^{q-2}|\nabla S(t)|^2dx ,
```
and $`\int_0^\infty\|g(2t)-g(t)\|_2^2\frac{dt}t\le C\int S_0^q`$ by (i). By the triangle inequality in L<sup>2</sup>(dx dt/t) and the scale invariance of dt/t,
$`\int_0^\infty\|g(2^kt)-g(t)\|_2^2\frac{dt}t\le Ck^2\int S_0^q`$. On the set in (iii), $`|g(2^kt)-g(t)|\ge(1-2^{-q/2})g(2^kt)`$.

(iv) (X,v) ↦ X<sup>−β</sup>|v|<sup>2</sup> is convex on (0,∞)×𝐑<sup>m</sup> for 0 ≤ β ≤ 1 (for m = 1 the Hessian determinant is 2β(1−β)v<sup>2</sup>X<sup>−2β−2</sup>; in general the function is the supremum over unit vectors e of X<sup>−β</sup>(e·v)<sup>2</sup>).
As (S,∇a)(t′) = P<sub>t′−t</sub>(S,∇a)(t), Jensen's inequality gives $`S(t')^{q-2}|\nabla a(t')|^2\le P_{t'-t}(S(t)^{q-2}|\nabla a(t)|^2)`$. Integrate in x. □

### 3.3 A hitting lemma

**Lemma 3.2.** Let 0 < t<sub>−</sub> < t<sub>\*</sub> and let Ψ ≥ 0 be a smooth function on [t<sub>−</sub>,t<sub>\*</sub>]×𝐑<sup>3</sup> with sup<sub>t</sub> ∫Ψ(t,x)dx < ∞ and
(∂<sub>t</sub>−Δ)Ψ ≥ −𝖤, 𝖤 ≥ 0 measurable. Let B<sub>1</sub>, …, B<sub>M</sub> be disjoint balls whose radii ρ<sub>l</sub> are powers of 2, let τ<sub>l</sub> = 8ρ<sub>l</sub><sup>2</sup> ∈ [t<sub>−</sub>,t<sub>\*</sub>] and suppose Ψ(τ<sub>l</sub>,·) ≥ ψ<sub>0</sub> on B<sub>l</sub>. Then
```math
\psi_0\sum_l|B_l|\le3\Big(\int\Psi(t_*,x)\,dx+\int_{t_-}^{t_*}\!\!\int𝖤\,dx\,dt\Big).
```

*Proof.* We may assume that ∬𝖤 < ∞. Let τ<sup>(1)</sup> > τ<sup>(2)</sup> > … be the different values of τ<sub>l</sub>. We let t decrease from t<sub>\*</sub>, start with the density w = 1, let it move by the heat flow, and at each time τ<sup>(ν)</sup> we remove the mass which lies in the balls with
τ<sub>l</sub> = τ<sup>(ν)</sup>. So w(t<sub>\*</sub>) = 1, between two removal times $`w(t_1)=P_{t_2-t_1}w(t_2^-)`$ for t<sub>1</sub> < t<sub>2</sub>, and $`w(\tau_l^-)=w(\tau_l)1_{(\bigcup B)^c}`$, the union over the balls with this time; 0 ≤ w ≤ 1. Between two removal times ∂<sub>t</sub> w = −Δw and |∇w(t)| ≤ C(t<sub>2</sub>−t)<sup>−1/2</sup>. With a cutoff χ<sub>ϱ</sub> = χ(x/ϱ),
```math
\frac d{dt}\int w\Psi\chi_\varrho\ge-\int w\,𝖤\,\chi_\varrho+\int\Psi\big(2\nabla w\cdot\nabla\chi_\varrho+w\Delta\chi_\varrho\big),
```
and the last integral tends to 0 in L<sup>1</sup>(dt) as ϱ → ∞. Hence
```math
\int w(t_1)\Psi(t_1)\le\int w(t_2^-)\Psi(t_2)+\int_{t_1}^{t_2}\!\!\int w\,𝖤\,dx\,dt .
```
At a removal time $`\int w(\tau^-)\Psi(\tau)\le\int w(\tau)\Psi(\tau)-\psi_0\cdot(\text{removed mass})`$. Adding up, ψ<sub>0</sub>Q ≤ ∫Ψ(t<sub>\*</sub>)+∬𝖤, where Q is the total removed mass.

Let k<sub>l</sub> = w(τ<sub>l</sub>)1<sub>B<sub>l</sub></sub> be the density removed at B<sub>l</sub>, so ∑<sub>l</sub> ∫k<sub>l</sub> = Q. Since the constant 1 is invariant under the heat flow, just before the removal at time τ<sub>l</sub> we have $`1=w(\tau_l)+\sum_{m:\tau_m>\tau_l}P_{\tau_m-\tau_l}k_m`$. Integrate over B<sub>l</sub> and sum:
```math
\sum_l|B_l|=Q+\sum_m\sum_{l:\tau_l<\tau_m}\int_{B_l}P_{\tau_m-\tau_l}k_m .
```
If τ<sub>l</sub> < τ<sub>m</sub> then ρ<sub>l</sub> ≤ ρ<sub>m</sub>/2, so ¾τ<sub>m</sub> ≤ τ<sub>m</sub>−τ<sub>l</sub> ≤ τ<sub>m</sub> and $`p_{\tau_m-\tau_l}\le(4/3)^{3/2}p_{\tau_m}`$. As the B<sub>l</sub> are disjoint, the sum over l is at most $`(4/3)^{3/2}\int P_{\tau_m}k_m=(4/3)^{3/2}\int k_m`$.
So $`\sum|B_l|\le(1+(4/3)^{3/2})Q\le3Q`$. □

As the bound does not depend on M, the lemma also holds for countably many balls.

### 3.4 Chains of partial sums

**Lemma 3.3.** Let F be a wave and Θ<sub>1</sub> ⊃ Θ<sub>2</sub> ⊃ … ⊃ Θ<sub>J</sub> a chain of subsets of Θ<sub>F</sub>. Then
```math
\int\sup_j|F_{\Theta_j}|^p\,dx\le CK\,m(F_{\Theta_1})^{q-1}E(F_{\Theta_1}).
```

*Proof.* Drop the θ with f<sub>θ</sub> = 0. Put m<sub>1</sub> = m(F<sub>Θ<sub>1</sub></sub>), E<sub>1</sub> = E(F<sub>Θ<sub>1</sub></sub>) and $`\nu(\theta)=\|f_\theta\|_*^2/m_1+\|f_\theta\|_2^2/E_1`$, so ∑<sub>Θ<sub>1</sub></sub> ν(θ) = 2. Order Θ<sub>1</sub> = {θ<sub>1</sub>,θ<sub>2</sub>,…} so that every Θ<sub>j</sub> is a final segment, and let
I<sub>l</sub> = [x<sub>l</sub>,x<sub>l</sub>+ν(θ<sub>l</sub>)), l = 1, 2, …, be consecutive intervals which fill [0,2). For an interval I ⊂ [0,2) put $`F_I=\sum_l\frac{|I_l\cap I|}{|I_l|}f_{\theta_l}`$. This is a wave, and since $`\|f_{\theta_l}\|_*^2\le m_1|I_l|`$, $`\|f_{\theta_l}\|_2^2\le E_1|I_l|`$ and the
coefficients are ≤ 1, m(F<sub>I</sub>) ≤ m<sub>1</sub>|I| and E(F<sub>I</sub>) ≤ E<sub>1</sub>|I|. By (2.3), $`\int|F_I|^p\le K|I|^qm_1^{q-1}E_1`$. The final segment starting with θ<sub>l</sub> has the sum F<sub>[x<sub>l</sub>,2)</sub>, and [x<sub>l</sub>,2) is, up to a null set, a disjoint union of dyadic
intervals of lengths 2<sup>1−k</sup>, k ≥ 0, at most one for each k. So $`\sup_j|F_{\Theta_j}|\le\sum_{k\ge0}\max_I|F_I|`$, I dyadic of length 2<sup>1−k</sup>, and
```math
\Big\|\sup_j|F_{\Theta_j}|\Big\|_p\le\sum_k\Big(\sum_{|I|=2^{1-k}}\int|F_I|^p\Big)^{1/p}\le\sum_k\big(2^k2^{(1-k)q}Km_1^{q-1}E_1\big)^{1/p}\le C\big(Km_1^{q-1}E_1\big)^{1/p}.\ \square
```

### 3.5 Enriched functions

Let μ ∈ (0,1) be a small constant depending on p only (chosen in Section 6), and κ ≤ μ/16. For a function G: 𝐑<sup>3</sup> → L<sup>2</sup>(Ω) attached to an index i and to γ<sup>ω</sup>, c<sup>ω</sup> as in Section 2.2, and a number w<sub>0</sub> > 0, let
```math
a_\ell(z)=g_\ell(z)/\mu\ (\ell=1,2,3),\qquad a_4(z)=w(z)/w_0,\qquad\hat G=\hat G[w_0]=\big(a_{\ell_1}(D)\cdots a_{\ell_n}(D)G\big)_{(\ell_1,\dots,\ell_n)},
```
where (ℓ<sub>1</sub>,…,ℓ<sub>n</sub>) runs over all finite words in {1,2,3,4}, including the empty word. So |G| ≤ |Ĝ|. (The hat with a function in brackets always has this meaning; the Fourier transform is only written on scalar components.) Ĝ will be used in the following cases.

*Case 1.* G = F is a wave of the special system and w<sub>0</sub> ≥ C<sub>w</sub> s<sup>2</sup>. By Lemma 2.2(b), a<sub>ℓ</sub>(D) has norm ≤ Cκ/μ for ℓ ≤ 3 and ≤ Cεs<sup>2</sup>/w<sub>0</sub> for ℓ = 4, for ‖·‖<sub>\*</sub> and for the L<sup>2</sup> norm. If κ/μ is small and C<sub>w</sub> is large, all four norms
are ≤ ⅛. As ∑<sub>n</sub> 4<sup>n</sup> 8<sup>−2n</sup> ≤ 2, F̂ is a wave with the same labels, with
```math
\|\hat f_\theta\|_*^2\le2\|f_\theta\|_*^2,\qquad m(\hat F)\le2m(F),\qquad E(\hat F)\le2E(F).\qquad(3.2)
```

*Case 2.* G ∈ L<sup>2</sup>, the spectrum of every component of G lies in a ball of radius 1, and |g<sub>ℓ</sub>| ≤ μ/8, |w| ≤ w<sub>0</sub>/8 on it. Then ∫|Ĝ|<sup>2</sup> ≤ 2 ∫|G|<sup>2</sup> by Plancherel's theorem, and |Ĝ|<sup>2</sup> ≤ C ∫|Ĝ|<sup>2</sup> pointwise by Bernstein's inequality for the components.

*Case 3.* A finite sum of functions as in Cases 1 and 2 with the same γ<sup>ω</sup>, c<sup>ω</sup> and the same w<sub>0</sub>.

If w<sub>0</sub>′ ≥ w<sub>0</sub>, then |Ĝ[w<sub>0</sub>′]| ≤ |Ĝ[w<sub>0</sub>]| pointwise. G ↦ Ĝ is linear.

**Lemma 3.4.** In all three cases v = |Ĝ|<sup>2</sup> satisfies $`\partial_iv=\mu\sum_{\ell=1}^3\partial_\ell H_\ell+w_0J`$ with |H<sub>ℓ</sub>| ≤ 2v and |J| ≤ 4πv.

*Proof.* Write Ĝ = (G<sub>W</sub>)<sub>W</sub>, W the words. The function $`\partial_iv=\sum_W\partial_i\langle G_W,G_W\rangle`$ has on the frequency side the factor 2πi(z<sub>i</sub>−z<sub>i</sub>′), and by (2.2) $`z_i-z_i'=-C_i(g+g')\cdot(z-z')+C_i(w-w')`$. Hence
```math
\partial_iv=-2C_i\mu\sum_{\ell\le3}\partial_\ell\,\mathrm{Re}\,\sum_W\langle G_{\ell W},G_W\rangle-4\pi C_iw_0\,\mathrm{Im}\,\sum_W\langle G_{4W},G_W\rangle ,
```
and ∑<sub>W</sub> |G<sub>ℓW</sub>|<sup>2</sup> ≤ v. □

### 3.6 Almost orthogonality of label cubes

Dyadic cubes are the cubes 2<sup>−l</sup>(k+[0,1)<sup>3</sup>), k ∈ 𝐙<sup>3</sup>, in the space of labels.

**Lemma 3.5.** Let G = ∑<sub>Q</sub> G<sub>Q</sub>, Q running over dyadic cubes of side R, and suppose that on the spectrum of each component of G<sub>Q</sub> the label g<sup>ω</sup>(z) has distance at most R/4 from Q. If t<sup>−1/2</sup> ≤ R, then $`J_t*|G|^2\le27\,J_t*\sum_Q|G_Q|^2`$.

*Proof.* If z, z′ are in the spectra of the ω-components of G<sub>Q</sub>, G<sub>Q′</sub> and $`|z-z'|\le\frac1{100}t^{-1/2}`$, then |g−g′| ≤ ‖B‖|z−z′| ≤ R/100, so Q′ is one of the 27 cubes which touch Q. For all other pairs J<sub>t</sub>\*⟨G<sub>Q</sub>,G<sub>Q′</sub>⟩ = 0. Use $`2|\langle G_Q,G_{Q'}\rangle|\le|G_Q|^2+|G_{Q'}|^2`$. □

For a wave F and F<sub>Q</sub> = F<sub>{θ:g<sub>θ</sub>∈Q}</sub> the hypothesis holds if R ≥ s/8 and λ ≤ 1/32, by (W2). We always assume λ ≤ 1/100.

### 3.7 Two facts about waves

**Lemma 3.6.** Let F be a wave with m(F) ≤ 1 of the special system (for m(F) ≤ C use scaling). (a) |F(x)|<sup>2</sup> ≤ C J<sub>1</sub>\*|F|<sup>2</sup>(x). (b) ‖P<sub>t</sub>|F|<sup>2</sup>‖<sub>∞</sub> ≤ C for $`t\ge\frac1{16}s^{-2}`$; more generally this holds for ‖e<sup>t𝒜</sup>|F|<sup>2</sup>‖<sub>∞</sub> if 𝒜 = ∑<sub>m</sub> (ℓ<sub>m</sub>·∇)<sup>2</sup> with vectors
ℓ<sub>m</sub> such that $`\sum_m(\ell_m\cdot\zeta)^2\ge\frac12|\zeta|^2`$ for all ζ.

*Proof.* (a) For fixed ω the spectrum of F lies in a ball of radius κ ≤ 1, so F<sup>ω</sup> is, up to a character, reproduced by a fixed Schwartz kernel; use Cauchy-Schwarz and sum over ω. (b) $`|F|^2=\sum_{\theta,\theta'}\langle f_\theta,f_{\theta'}\rangle`$, and for θ ≠ θ′ the spectrum of
⟨f<sub>θ</sub>,f<sub>θ′</sub>⟩ lies in {|ζ| ≥ s dist(θ,θ′)} by (W3). In the coordinates in which 𝒜 is the Laplacian, e<sup>t𝒜</sup> acts on functions with spectrum in {|ζ| ≥ x} with norm ≤ Ce<sup>−ctx<sup>2</sup></sup> on L<sup>∞</sup>. So
$`\|e^{t𝒜}|F|^2\|_\infty\le C\sum_{\theta,\theta'}e^{-c\,\mathrm{dist}(\theta,\theta')^2}\|f_\theta\|_\infty\|f_{\theta'}\|_\infty\le Cm(F)`$, by the packing bound and Schur's test (dist(θ,θ) := 0). □

## 4. Light waves

This section contains the only place where infinitely many scales have to be summed for one wave. The argument is that of Sections 4 and 5 of the note (tree of label cubes, layers); the new point is the factor β′<sup>(q−1)/2</sup> for light waves.

### 4.1 Enrichment with modulations

Let F be a wave of index i, g<sub>0</sub> ∈ 𝐑<sup>3</sup> and μ′ ∈ (0,1) such that |g<sup>ω</sup>(z)−g<sub>0</sub>| ≤ c<sub>1</sub>μ′ on the spectra of F, where c<sub>1</sub> is a small absolute constant. Let β(v) = c(1+v<sup>2</sup>)<sup>−5</sup> be a probability density on
𝐑. U = U(F; g<sub>0</sub>,μ′) is the function with the components
```math
\prod_{\ell\in W}\frac{g_\ell(D)-g_{0,\ell}}{\mu'}\;e\Big(\frac{v\,w(D)}{\varepsilon s^2}\Big)F,\qquad W\text{ a finite word in }\{1,2,3\},\ v\in𝐑,
```
and |U|<sup>2</sup> is the sum over W and the integral against β(v)dv. By Lemma 2.2(b) each letter has norm ≤ ⅛, and $`\|e(vw(D)/(\varepsilon s^2))f\|_*\le(1+|v|)^4\|f\|_*`$. So U is a wave with the same labels, U = ∑<sub>θ</sub> u<sub>θ</sub> with
‖u<sub>θ</sub>‖<sub>\*</sub><sup>2</sup> ≤ C‖f<sub>θ</sub>‖<sub>\*</sub><sup>2</sup>, E(U) ≤ CE(F). For P: 𝐑 → Hilbert space with spectrum in [−1,1],
```math
|P(0)|^2\le C\int|P|^2\beta,\qquad\int|P(v+h)|^2\beta(v)dv\le C(1+|h|)^{10}\int|P|^2\beta .\qquad(4.1)
```
Hence |F|<sup>2</sup> ≤ C|U|<sup>2</sup>. If n = e<sub>i</sub> + 2C<sub>i</sub> g<sub>0</sub>, then (2.2) gives $`n\cdot(z-z')=-C_i\big((g-g_0)+(g'-g_0)\big)\cdot(z-z')+C_i(w-w')`$, and as in Lemma 3.4 (now w−w′ becomes εs<sup>2</sup>∂<sub>v</sub>, and one integrates by parts in v, |β′| ≤ Cβ)
```math
n\cdot\nabla|U|^2=\mu'\sum_{\ell=1}^3\partial_\ell H_\ell+s^2J',\qquad|H_\ell|\le2|U|^2,\quad|J'|\le C|U|^2.\qquad(4.2)
```

### 4.2 The lemma

W<sub>R</sub>(y) = R<sup>3</sup>(1+R|y|)<sup>−H</sup>, M<sub>R</sub>(y) = R<sup>3</sup>M(Ry).

**Lemma 4.1.** Let F be a wave of index i ∈ {1,3} of the special system, m(F) ≤ 1, let j ≠ i and suppose that F is (e<sub>j</sub>,β′)-light up to scale r<sub>+</sub> ∈ 2<sup>𝐙</sup>, s/8 ≤ r<sub>+</sub> ≤ 1, β′ ≤ 1. Let U be as in 4.1 and u = |U|<sup>2</sup>. Let M be a Schwartz function with M̂ ∈ C<sub>c</sub><sup>∞</sup>
supported in $`\{\frac12\le|\zeta|\le2,\ |\zeta/|\zeta|-e_j|\le\kappa_1/4\}`$. For R ∈ ℛ := {s,2s,4s,…} let Σ<sub>R</sub>: 𝐑<sup>3</sup> → (0,∞) be a measurable function with Σ<sub>R</sub> ≥ W<sub>R</sub>\*u. Then for every c<sub>2</sub> > 0
```math
\sum_{R\inℛ}e^{-c_2(R/r_+)^2}\int_{𝐑^3}\Sigma_R^{q-2}\,|M_R*u|^2\,dx\le C\,\beta'^{(q-1)/2}\,K\,E(F).
```
C depends on p, the parameters, H, c<sub>2</sub> and finitely many derivatives of M̂.

*Proof.* δ, L<sub>1</sub> are small powers of 2 and L<sub>0</sub> is a large power of 2, chosen in the order L<sub>0</sub>, L<sub>1</sub>, δ and depending on c<sub>B</sub> only; λ, ε ≤ δ. 𝒟<sub>0</sub> is the set of unit vectors D with |D−e<sub>j</sub>| ≤ κ<sub>1</sub>/4. R ∈ ℛ, so R ≥ s; only finitely many R matter, because M<sub>R</sub>\*u = 0 if R ≥ 1 (the spectrum of u lies in {|ζ| ≤ κ}, κ ≤ ¼). Points of the spectra (z<sub>h</sub>, z<sub>0</sub> below) are chosen for
each component separately; they are used only in inequalities for this component, which are integrated over the components afterwards.

**Step 1: windows.** Let χ ∈ C<sub>c</sub><sup>∞</sup>((−1,1)<sup>3</sup>) with ∑<sub>h∈𝐙<sup>3</sup></sub> χ(·−h) = 1. For h ∈ δR𝐙<sup>3</sup> let U<sub>h</sub> = χ((g(D)−h)/(δR))U, Θ<sub>h</sub> = {θ: |g<sub>θ</sub>−h|<sub>∞</sub> ≤ 2δR}, $`m_h=\sum_{\theta\in\Theta_h}\|u_\theta\|_*^2`$, $`E_h=\sum_{\theta\in\Theta_h}\|u_\theta\|_2^2`$.
By (W2) only θ ∈ Θ<sub>h</sub> contribute to U<sub>h</sub>; windows with Θ<sub>h</sub> = ∅ are dropped. By Lemma 2.2(b) and (2.3)
```math
\int|U_h|^p\le CKm_h^{q-1}E_h.\qquad(4.3)
```
If z, z′ are in the spectrum of the same component of U<sub>h</sub>, then |g−g′| ≤ 4δR, |w−w′| ≤ 2εs<sup>2</sup> ≤ 2δR, and Lemma 2.6(b) gives
```math
|z-z'|\le C_4\delta R.\qquad(4.4)
```
Moreover
```math
\sum_h|U_h|^2\le C\,W_R*u.\qquad(4.5)
```
Indeed, fix a component of U and for each h (for which this component of U<sub>h</sub> is not 0) a point z<sub>h</sub> of its spectrum in the window h. By (4.4) the symbol of the window may be multiplied by φ((z−z<sub>h</sub>)/b), b = C<sub>4</sub>δR, φ ∈ C<sub>c</sub><sup>∞</sup>, φ = 1 on the unit ball. The product is φ<sup>h</sup>(z/b−a<sub>h</sub>) where a<sub>h</sub> ∈ 𝐙<sup>3</sup> is next to z<sub>h</sub>/b and the φ<sup>h</sup> are bounded in C<sub>c</sub><sup>∞</sup> (note g = Bz+γ,
‖B‖ ≤ 1). As $`|z_h-z_{h'}|\ge|g(z_h)-g(z_{h'})|\ge|h-h'|-4\delta R`$, each value a<sub>h</sub> occurs at most C times. Now apply Lemma 2.2(c) and sum over the components.

**Step 2: pairs.** $`M_R*u=\sum_{(h,l)}M_R*\langle U_h,U_l\rangle`$, and only those pairs matter for which there are ω and z, z′ in the spectra of U<sub>h</sub><sup>ω</sup>, U<sub>l</sub><sup>ω</sup> with ζ = z−z′ ∈ R supp M̂. Then g−g′ = Bζ has length ≤ 2R, and $`D\cdot(g-g')=|\zeta|D\cdot B(\zeta/|\zeta|)\ge\frac12c_BR`$ for all D ∈ 𝒟<sub>0</sub> by Lemma 2.6(c). If δ ≤ c<sub>B</sub>/100,
```math
D\cdot(y-y')\ge\tfrac14c_BR\qquad(D\in𝒟_0,\ |y-h|_\infty\le2\delta R,\ |y'-l|_\infty\le2\delta R).\qquad(4.6)
```
Each window occurs in at most C pairs.

**Step 3: the tree.** Let $`𝔪=\sum_\theta\|u_\theta\|_*^2\delta_{g_\theta}`$, $`𝔢=\sum_\theta\|u_\theta\|_2^2\delta_{g_\theta}`$. Per coordinate use the five nested families of grids with end points ℓ<sub>0</sub>(2<sup>−k</sup> 𝐙 + ι/5), k ≥ 0, ι ∈ {0,…,4}, where ℓ<sub>0</sub> ∈ s2<sup>𝐙</sup> exceeds all sides in use. At each scale the end points of two different
families have distance at least ⅕ of the scale, because 2<sup>k</sup> is invertible modulo 5. Consider a pair (h,l) at scale R and one coordinate. Each of the three conditions "the labels of Θ<sub>h</sub> lie in one interval of length L<sub>1</sub>R", "those of Θ<sub>l</sub> lie in one interval of length L<sub>1</sub>R", "both lie in one interval of length L<sub>0</sub>R" fails for at most one ι, if 20δ < L<sub>1</sub> and L<sub>0</sub> ≥ 32. So the pairs of all scales split into finitely many *colours* such that within one
colour the following holds: a product of three of the families is fixed; the numbers log<sub>2</sub>(R/s) lie in one residue class modulo log<sub>2</sub>(L<sub>0</sub>/L<sub>1</sub>); the cubes of side L<sub>0</sub>R are called the *parents* at scale R, their subcubes of side L<sub>1</sub>R the *children*, so the children are the parents of the next finer scale of the class; each pair (h,l) is assigned to a parent A with two children A′, A″ which contain the labels of Θ<sub>h</sub> and of Θ<sub>l</sub>; and the
positions of A′, A″ in A depend only on the colour. We say that A *carries a group* if a pair is assigned to it. If L<sub>1</sub> ≤ c<sub>B</sub>/32, then (4.6) implies for such A
```math
D\cdot(y-y')\ge\tfrac18c_BR\qquad\text{for }y\in A',\ y'\in A'',\ D\in𝒟_0;\qquad(4.7)
```
in particular A′ ≠ A″. Let {A<sub>+</sub>,A<sub>−</sub>} = {A′,A″} with 𝔪(A<sub>+</sub>) ≥ 𝔪(A<sub>−</sub>) and $`x_A=𝔪(A_-)/(𝔪(A_+)+𝔪(A_-))\le\frac12`$. (Groups with 𝔪(A<sub>+</sub>) = 0 do not contribute and are dropped.)

Let Q<sub>A</sub> be the product, over all parents $`A_1\supsetneq A`$ of the colour which carry a group and satisfy A ⊂ A<sub>1,+</sub>∪A<sub>1,−</sub>, of the factors 1−x<sub>A<sub>1</sub></sub> if A ⊂ A<sub>1,+</sub> and x<sub>A<sub>1</sub></sub> if A ⊂ A<sub>1,−</sub>. The *layer* of A is the number ω ∈ {1,½,¼,…} with ω/2 < Q<sub>A</sub> ≤ ω.

**Lemma 4.2.** Fix a colour and a layer ω; all sums are over the parents A of this colour and layer which carry a group.

(a) For each R, D ∈ 𝒟<sub>0</sub>, b ∈ 𝐑 and C<sub>\*</sub> ≥ 1: the sum of 𝔪(A) over the A at scale R with |D·g−b| ≤ C<sub>\*</sub> R for some g ∈ A is at most Cω<sub>R</sub><sup>\*</sup>, ω<sub>R</sub><sup>\*</sup> = min(ω,(1+R/r<sub>+</sub>)β′), C = C(C<sub>\*</sub>).

(b) Over all scales, ∑<sub>A</sub> 𝔪(A<sub>−</sub>) ≤ C, ∑<sub>A</sub> 𝔢(A<sub>−</sub>) ≤ CE(F) and ∑<sub>A</sub> x<sub>A</sub> 𝔢(A<sub>+</sub>) ≤ CE(F).

*Proof.* (a) These A are disjoint and contained in a slab of width CR in direction D. It is covered by C(1+R/r<sub>+</sub>) slabs of width r ∈ 2<sup>𝐙</sup>, r ≤ min(R,r<sub>+</sub>), r ≥ s/8, and F is light; this gives the bound with β′. For the other bound write $`𝔪(A)=𝔪(A_0)\prod𝔪(A_{\nu+1})/𝔪(A_\nu)`$ along the chain of parents from the root
A<sub>0</sub> to A. If A<sub>ν</sub> carries a group and A<sub>ν+1</sub> = (A<sub>ν</sub>)<sub>±</sub>, then 𝔪(A<sub>ν+1</sub>)/𝔪(A<sub>ν</sub>) is the factor 1−x<sub>A<sub>ν</sub></sub> or x<sub>A<sub>ν</sub></sub> of Q<sub>A</sub> times $`\rho_\nu=\big(𝔪(A_{\nu,+})+𝔪(A_{\nu,-})\big)/𝔪(A_\nu)\le1`$. So $`𝔪(A)=Q_A\tilde{𝔪}(A)`$, where $`\tilde{𝔪}`$ is 𝔪(A<sub>0</sub>) times the product of the modified ratios. All ancestors of
the A in question meet the slab {|D·g−b| ≤ C<sub>\*</sub> R}. An ancestor A<sub>1</sub> at a scale R<sub>1</sub> ≥ C′R carrying a group cannot have both A<sub>1,+</sub> and A<sub>1,−</sub> meeting it, by (4.7); so the sum of the modified ratios over the children of A<sub>1</sub> which meet the slab is ≤ 1. In the last O(1) generations it is ≤ 2. Hence $`\sum\tilde{𝔪}(A)\le C𝔪(𝐑^3)\le C`$, and Q<sub>A</sub> ≤ ω.

(b) Follow, for a given label g, the chain of parents containing g from coarse to fine. If g ∈ A<sub>−</sub> with A in the layer ω, then all later products are ≤ x<sub>A</sub> ω ≤ ω/2 and the chain has left the layer for ever. So this happens at most once, and integration against 𝔪 and 𝔢 gives the first two bounds. For the A in the layer with g ∈ A<sub>+</sub>, the product of the factors 1−x<sub>A</sub> over all of them but the last is ≥ ½; hence ∑x<sub>A</sub> ≤ log 2 + ½. Integrate against
𝔢. □

**Step 4: long kernels.** Let A carry a group at scale R, g<sub>A</sub> ∈ A fixed, n<sub>A</sub> = e<sub>i</sub> + 2C<sub>i</sub> g<sub>A</sub>. If ζ = z−z′ ∈ R supp M̂ is a frequency of ⟨U<sub>h</sub>,U<sub>l</sub>⟩ for a pair of A, then |g−g<sub>A</sub>|, |g′−g<sub>A</sub>| ≤ CR and by (2.2) |n<sub>A</sub>·ζ| ≤ C<sub>5</sub>C<sub>i</sub> R<sup>2</sup> (as s ≤ R). Let ψ ∈ C<sub>c</sub><sup>∞</sup>(𝐑), ψ = 1 on [−C<sub>5</sub>,C<sub>5</sub>], and
$`\hat K_A(\zeta)=\hat M(\zeta/R)\psi(n_A\cdot\zeta/(C_iR^2))`$, L<sub>A</sub> = |K<sub>A</sub>|. Then $`M_R*\langle U_h,U_l\rangle=K_A*\langle U_h,U_l\rangle`$ for these pairs, and ‖L<sub>A</sub>‖<sub>1</sub> ≤ C.

**Lemma 4.3.** $`L_A*|U_h|^2\le C\,W_R*|U_h|^2`$ for every window h occurring in A, with C independent of C<sub>i</sub>.

*Proof.* $`K_A(x)=\int M_R(x-\alpha n_A/(C_iR^2))\check\psi(\alpha)d\alpha`$. So we need to bound |U<sub>h</sub>(x−αn<sub>A</sub>/(C<sub>i</sub> R<sup>2</sup>))|<sup>2</sup>. Fix a component of U<sub>h</sub> (ω, W, v) and a point z<sub>0</sub> in its spectrum, with g<sub>0</sub> = g(z<sub>0</sub>), w<sub>0</sub> = w(z<sub>0</sub>), and put ζ = (z−z<sub>0</sub>)/R, |ζ| ≤ C<sub>4</sub>δ. The identity (2.2), in the form $`(e_i+2C_ig_0)\cdot(z-z_0)+C_i(z-z_0)^TB(z-z_0)=C_i(w-w_0)`$, gives
```math
\frac{n_A\cdot(z-z_0)}{C_iR^2}=2\,\frac{g_A-g_0}R\cdot\zeta-\zeta^TB\zeta+\frac{w-w_0}{R^2}.
```
So the translation by −αn<sub>A</sub>/(C<sub>i</sub> R<sup>2</sup>) is, up to a unimodular constant, the composition of a multiplier e(−α(…)) of a function of ζ with bounded derivatives, which may be multiplied by a cutoff and then has a kernel $`\le C(1+|\alpha|)^{C}R^3(1+R|y|)^{-H-4}`$, and of e(−αw/R<sup>2</sup>), which replaces v by v−αεs<sup>2</sup>/R<sup>2</sup>. By Cauchy-Schwarz, (4.1) and summation
over the components, $`|U_h(x-\alpha n_A/(C_iR^2))|^2\le C(1+|\alpha|)^{C}\int R^3(1+R|y|)^{-H-4}|U_h(x-y)|^2dy`$. Integrate against |M<sub>R</sub>| and |ψ̌|. □

**Step 5: weighted orthogonality.** Fix a colour, a layer ω and R. For a parent A carrying a group let d<sub>A</sub> = ∑⟨U<sub>h</sub>,U<sub>l</sub>⟩ over the pairs assigned to A, and a<sub>A</sub> = ∑|U<sub>h</sub>|<sup>2</sup> over the windows occurring in them. |d<sub>A</sub>| ≤ Ca<sub>A</sub>. The part of M<sub>R</sub>\*u belonging to this colour and layer is T<sub>R</sub> = ∑<sub>A</sub> K<sub>A</sub>\*d<sub>A</sub>.

**Lemma 4.4.** $`\displaystyle\int\Sigma_R^{q-2}|T_R|^2dx\le C(\omega_R^*)^{q-1}\sum_A𝔪(A)^{1-q}\int a_A^{q-2}|d_A|^2dx.`$

*Proof.* If K̂<sub>A</sub>(ζ) ≠ 0 and D = ζ/|ζ|, then D ∈ 𝒟<sub>0</sub> and |D·g<sub>A</sub>+D<sub>i</sub>/(2C<sub>i</sub>)| ≤ CR. So by Lemma 4.2(a), Cauchy-Schwarz at each frequency and Plancherel, $`\int|\sum_AK_A*b_A|^2\le C\sum_AY_A^{-1}\int|b_A|^2`$ with Y<sub>A</sub> = 𝔪(A)/ω<sub>R</sub><sup>\*</sup>, for arbitrary b<sub>A</sub> ∈ L<sup>2</sup>. By Lemma 4.3, (4.5) and W<sub>R</sub>\*W<sub>R</sub> ≤ CW<sub>R</sub>,
```math
\sum_AL_A*a_A\le C\sum_hW_R*|U_h|^2\le CW_R*u\le C\Sigma_R .
```
For v > 0 let $`d_A=\frac{vY_A}{vY_A+a_A}d_A+\frac{a_A}{vY_A+a_A}d_A=:l_A+k_A`$. Then
```math
\frac{|T_R|^2}{v+\Sigma_R}\le\frac2v\Big|\sum K_A*l_A\Big|^2+\frac2{\Sigma_R}\Big|\sum K_A*k_A\Big|^2,\qquad\Big|\sum K_A*k_A\Big|^2\le\Big(\sum L_A*a_A\Big)\Big(\sum L_A*\frac{|k_A|^2}{a_A}\Big).
```
Integration in x gives $`\int\frac{|T_R|^2}{v+\Sigma_R}\le C\sum_A\int\big(\frac{|l_A|^2}{vY_A}+\frac{|k_A|^2}{a_A}\big)\le C\sum_A\int\frac{|d_A|^2}{vY_A+a_A}`$. Multiply by v<sup>q−2</sup> and integrate over v ∈ (0,∞); since 1 < q < 2, $`\int_0^\infty\frac{v^{q-2}dv}{vY+a}=c_qY^{1-q}a^{q-2}`$. □

**Step 6: cost of one pair and summation.** Let (h,l) be assigned to A, say with the labels of Θ<sub>h</sub> in A<sub>+</sub> and those of Θ<sub>l</sub> in A<sub>−</sub> (otherwise exchange the roles). As q < 2, $`a_A^{q-2}|U_h|^2|U_l|^2\le|U_h|^{p-2}|U_l|^2`$, and by Hölder's inequality and (4.3)
```math
𝔪(A)^{1-q}\!\int|U_h|^{p-2}|U_l|^2\le CK\,𝔪(A)^{1-q}(m_h^{q-1}E_h)^{1/q'}(m_l^{q-1}E_l)^{1/q}\le CK\Big(\frac{m_l}{𝔪(A)}E_h\Big)^{1/q'}E_l^{1/q}\le CK\big(x_A𝔢(A_+)\big)^{1/q'}𝔢(A_-)^{1/q}.
```
Here we used (q−1)/q = 1/q′, m<sub>h</sub> ≤ 𝔪(A) and m<sub>l</sub>/𝔪(A) ≤ x<sub>A</sub>. Each A has at most C pairs. By Hölder's inequality and Lemma 4.2(b) the sum over all A of all scales (fixed colour and layer) is at most CKE(F). As ω<sub>R</sub><sup>\*</sup> ≤ (1+R/r<sub>+</sub>) min(ω,β′), Lemma 4.4 gives for each colour and layer
```math
\sum_{R}e^{-c_2(R/r_+)^2}\int\Sigma_R^{q-2}|T_R|^2\le C\min(\omega,\beta')^{q-1}KE(F).
```
Finally sum over the finitely many colours and over the layers, with the weights η<sub>ω</sub> = min(1,ω/β′)<sup>(q−1)/2</sup>, ∑<sub>ω</sub> η<sub>ω</sub> ≤ C log(2/β′): by Cauchy-Schwarz the left side of the lemma is at most
```math
C\log(2/\beta')\sum_\omega\eta_\omega^{-1}\min(\omega,\beta')^{q-1}KE(F)\le C\beta'^{q-1}\log^2(2/\beta')KE(F)\le C\beta'^{(q-1)/2}KE(F).\ \square
```

## 5. Two waves in small label cubes

### 5.1 Statement

Fix numbers depending on p only:
```math
c_\nu=\frac{2-q}{100},\qquad c_b=\frac{c_\nu}{64},\qquad0< c_5\le\frac{c_\nu}{2^{8}},\qquad c'\ge\frac{28c_\nu}{q-1}.
```

**Proposition 5.1.** There are α<sub>0</sub>, C such that the following holds for α ≥ α<sub>0</sub>. Let F, G be waves of the indices i ∈ {1,3} and k ≠ i of the special system, m(F), m(G) ≤ 1, and let j be the third index. Suppose that the
labels of F lie in a cube of side 4α<sup>−1</sup> and those of G in a (possibly different) cube of side 4α<sup>−1</sup>. Let r<sub>+</sub> ∈ 2<sup>𝐙</sup>, s/8 ≤ r<sub>+</sub> ≤ α<sup>−1</sup>, let F be (e<sub>j</sub>,β′)-light up to scale r<sub>+</sub> with β′ ≤ α<sup>−c′</sup>, and let α<sup>2−2c<sub>5</sub></sup> ≤ λ ≤ α<sup>2</sup>. Then
```math
\big|\{x:\ \text{there is }t\ge r_+^{-2}\text{ with }P_t|F|^2(x)\ge\lambda,\ P_t|G|^2(x)\ge\lambda\}\big|\le C\alpha^{-p-c_b}(K+1)\big(E(F)+E(G)\big).
```

*Notation.* ν = α<sup>−c<sub>ν</sub></sup>, L = ν<sup>−10</sup>, ν<sub>1</sub> = ν<sup>1/16</sup>, E = E(F)+E(G). g<sub>0</sub>, g<sub>0</sub>′ are the centres of the two cubes, |g<sub>0</sub>|, |g<sub>0</sub>′| ≤ 2κ. As s ≤ 8α<sup>−1</sup>, there is μ′ = Cα<sup>−1</sup> such that
U = U(F; g<sub>0</sub>,μ′) and U′ = U(G; g<sub>0</sub>′,μ′) are defined (Section 4.1). u = |U|<sup>2</sup>, u′ = |U′|<sup>2</sup>. So |F|<sup>2</sup> ≤ Cu, |G|<sup>2</sup> ≤ Cu′. We may assume that u, u′ ≢ 0. By (2.3)
```math
\int(u+u')^q\le CKE,\qquad\int(u+u')\le CE.\qquad(5.1)
```
Put n<sub>i</sub> = e<sub>i</sub> + 2C<sub>i</sub> g<sub>0</sub>, n<sub>k</sub> = e<sub>k</sub> + 2C<sub>k</sub> g<sub>0</sub>′ and introduce coordinates y by $`x=y_in_i+y_je_j+Ly_kn_k`$. Then ∂<sub>y<sub>i</sub></sub> = n<sub>i</sub>·∇, ∂<sub>y<sub>j</sub></sub> = ∂<sub>j</sub>, ∂<sub>y<sub>k</sub></sub> = L n<sub>k</sub>·∇, and |x| ≥ c|y|. In this section ∇ without
index, Δ<sub>y</sub>, "ball" and the results of Sections 3.1-3.3 refer to the coordinates y when they are applied to the functions
```math
a=e^{t\Delta_y}u,\qquad b=e^{t\Delta_y}u',\qquad S=a+b,
```
while P<sub>t</sub> is still the heat semigroup in the coordinates x. All integrals and measures of sets are with respect to dx = c<sub>g<sub>0</sub>,g<sub>0</sub>′</sub> L dy; since both sides of the inequalities in Section 3 contain the same Jacobian, this makes no difference. All constants C are independent of L.

By (4.2), written in y-derivatives ($`\partial_\ell=\sum_mc_{\ell m}\partial_{y_m}`$ with |c<sub>ℓm</sub>| ≤ 2), and s ≤ Cμ′, with μ<sub>1</sub> := CLμ′ ≤ Cα<sup>−1/2</sup> and with new functions H<sub>m</sub>, H<sub>m</sub>′ (linear combinations of the functions in (4.2)),
```math
\partial_{y_i}u=\mu_1\Big(\sum_m\partial_{y_m}H_m+sH_0\Big),\quad|H_m|\le u;\qquad\partial_{y_k}u'=\mu_1\Big(\sum_m\partial_{y_m}H'_m+sH'_0\Big),\quad|H'_m|\le u'.\qquad(5.2)
```

### 5.2 A functional and its error term

Let A = α<sup>2</sup>, q<sub>1</sub> = (q+2)/2 ∈ (q,2), $`\psi(z)=z^{q_1/2}(A+z)^{-(q_1-q)/2}`$, Θ = ψ(a)ψ(b). Then $`e(z):=z\psi'(z)/\psi(z)\in[\frac q2,\frac{q_1}2]`$, z<sup>2</sup>ψ″/ψ ≤ −e(1−e) (because the function e is non-increasing), and
```math
\Theta\le(ab)^{q/2}\le S^q,\qquad\Theta\le A^{-(q_1-q)}S^{q_1}=\alpha^{-(2-q)}S^{q_1}.\qquad(5.3)
```
Let h<sub>m</sub> = e<sup>tΔ<sub>y</sub></sup> H<sub>m</sub>, h′<sub>m</sub> = e<sup>tΔ<sub>y</sub></sup> H′<sub>m</sub> (m = 0,…,3), so |h<sub>m</sub>| ≤ a, |h<sub>m</sub>′| ≤ b, and for a small η = η(p) > 0
```math
\Psi=\Theta\,N,\qquad N=1-\eta\sum_m(h_m/a)^2-\eta\sum_m(h'_m/b)^2\in[\tfrac12,1].
```

**Lemma 5.2.** For α ≥ α<sub>0</sub> and t > 0, (∂<sub>t</sub>−Δ<sub>y</sub>)Ψ ≥ −𝖤 with $`𝖤=C\Theta\min\big((\partial_j\log a)^2,(\partial_j\log b)^2\big)+C\mu_1^2s^2\Theta`$.

*Proof.* Let X = ∇ log a, Y = ∇ log b, e = e(a), e′ = e(b). Then
```math
(\partial_t-\Delta_y)\Theta\ge\Theta\sum_mQ(X_m,Y_m),\qquad Q(X,Y)=e(1-e)X^2-2ee'XY+e'(1-e')Y^2 .
```
As e, e′ lie in a compact part of (0,1), $`Q(X,Y)\ge c(X^2+Y^2)-C\min(X^2,Y^2)`$. For v = h<sub>m</sub>/a one has (∂<sub>t</sub>−Δ<sub>y</sub>)v = 2X·∇v, hence $`(\partial_t-\Delta_y)v^2=4vX\cdot\nabla v-2|\nabla v|^2`$; similarly for v′ = h<sub>m</sub>′/b. Since ∇Θ = Θ(eX+e′Y) and |v|, |v′| ≤ 1,
```math
(\partial_t-\Delta_y)\Psi\ge\Theta\Big[N\sum_mQ(X_m,Y_m)+\eta\sum\big(|\nabla v|^2+|\nabla v'|^2\big)-C\eta(|X|^2+|Y|^2)\Big].
```
By (5.2), $`X_i=\mu_1\sum_m\partial_{y_m}h_m/a+\mu_1sh_0/a`$ and $`\partial_{y_m}h_m/a=\partial_{y_m}v+vX_m`$, so $`X_i^2\le C\mu_1^2\big(\sum|\nabla v|^2+|X|^2+s^2\big)`$; the same holds for Y<sub>k</sub><sup>2</sup>. For the direction i we use $`Q\ge c(X_i^2+Y_i^2)-CX_i^2`$, for k the bound with −CY<sub>k</sub><sup>2</sup>, and for j the bound with the
minimum. If η is small and then μ<sub>1</sub> is small compared with η, everything is absorbed except 𝖤. □

**Lemma 5.3.** Let t<sub>1</sub> = (log α)<sup>2</sup>s<sup>−2</sup>, t<sub>\*</sub> = 8t<sub>1</sub>. For α ≥ α<sub>0</sub>
```math
\int\Psi(t_*)\,dx+\int_{r_+^{-2}}^{t_*}\!\!\int𝖤\,dx\,dt\le C\nu^{1/4}(K+1)E.
```

*Proof.* **(0)** By Lemma 3.6(b), S(t) ≤ C for $`t\ge\frac1{16}s^{-2}`$. By (5.3) $`\int\Psi(t_*)\le C\alpha^{-(2-q)}\int S(t_*)\le C\alpha^{-(2-q)}E`$. The second term of 𝖤 contributes at most $`C\mu_1^2s^2t_*KE\le C\alpha^{-1/2}KE`$, because ∫S(t)<sup>q</sup> ≤ ∫(u+u′)<sup>q</sup>. It remains to
estimate the integral of $`\Theta\min((\partial_j\log a)^2,(\partial_j\log b)^2)`$.

**(1) a ≤ νS or b ≤ νS.** If a ≤ νS, the integrand is at most $`S^q(a/S)^{q/2}|\nabla\log a|^2\le\nu^{1/4}S^q(a/S)^{1/4}|\nabla\log a|^2`$, and Lemma 3.1(ii) with (5.1) gives Cν<sup>1/4</sup> KE. The same for b. From now on a > νS and b > νS, and we use
```math
\Theta\,(\partial_j\log a)^2\le\nu^{-2}\min\big(S^{q-2},\alpha^{-(2-q)}S^{q_1-2}\big)|\partial_ja|^2.\qquad(5.4)
```

**(2) Atypical points.** Let ϵ = ⅒. We call (t,y) atypical if $`S(4^mt,y)>\nu^{-1}2^{\epsilon m}S(t,y)`$ for some m ≥ 1; let m be the smallest such number. By (H3), (H1) and a > νS, $`t|\nabla\log a|^2\le2\log\big(8\nu^{-1}S(4t)/S(t)\big)`$. If m ≥ 2, the logarithm is $`\le C\log\frac1\nu`$, and
$`S(t)^q\le(\nu2^{-\epsilon m})^qS(4^mt)^q`$. If m = 1, then ϱ = S(t)/S(4t) < ν and $`\varrho^q\log(8/(\nu\varrho))\le C\nu^q\log\frac1\nu`$. So in all cases $`S(t)^qt|\nabla\log a|^2\le C\nu^q\log\frac1\nu\,2^{-\epsilon m}S(4^mt)^q`$, and S(t) ≤ ½S(4<sup>m</sup> t). By Lemma 3.1(iii) (with 2m for k) the atypical points contribute at most
$`C\sum_m\nu^q\log\frac1\nu\,2^{-\epsilon m}m^2KE\le C\nu KE`$.

**(3) Typical points: weights.** For T > 0 let
```math
\tilde S(T,y)=\sup_{y'}S(T,y+y')(1+|y'|/\sqrt T)^{-10}.
```
Then $`\tilde S(T,y+y')\le(1+|y'|/\sqrt T)^{10}\tilde S(T,y)`$. At a typical point (t,y) (a point that is not atypical)
```math
\tilde S(T,y)\le C\nu^{-1}\Gamma(T/t)\,S(t,y),\qquad\Gamma(x)=\max(x^{\epsilon/2},x^{-3/2}).\qquad(5.5)
```
Indeed, by (H2) $`S(T,y+y')\le C2^{3m}S(4^mT,y)`$ if 2<sup>m</sup> ∼ 1+|y′|/√T, and $`S(T',y)\le C\nu^{-1}(T'/t)^{\epsilon/2}S(t,y)`$ for T′ ≥ t by typicality and (H1), S(T′,y) ≤ (t/T′)<sup>3/2</sup> S(t,y) for T′ ≤ t; the factor 2<sup>(3−10)m</sup> makes the supremum over m harmless. So for 0 ≤ ς ≤ 1
```math
S(t,y)^{-\varsigma}\le C\nu^{-1}\Gamma(T/t)\,\tilde S(T,y)^{-\varsigma}\quad\text{at typical points}.\qquad(5.6)
```
Moreover for R > 0, T = R<sup>−2</sup>, N<sub>0</sub> ≥ 14 and 0 ≤ t<sub>0</sub> ≤ T
```math
\int R^3(1+R|x'|)^{-N_0}\,S(t_0,x-x')\,dx'\le C_6L\,\tilde S(T,x).\qquad(5.7)
```
Here S(t<sub>0</sub>,x−x′) means S at the point with these x-coordinates. Since |x′| ≥ c|y′| and dx′ = cL dy′, the left side is at most $`CL\int R^3(1+R|y'|)^{-N_0}S(t_0,y-y')dy'`$; replacing the kernel by its convolution with p<sub>T</sub>, which is larger up to a constant, and using $`p_T*S(t_0)=S(T+t_0)\le CS(2T)=Cp_T*S(T)`$, we get (5.7).

**(4) Decomposition of u.** Let ℛ = {2s,4s,8s,…} and take a smooth partition of unity $`1=\varphi(\zeta/s)+\sum_{R\inℛ}\eta_0(\zeta/R)`$ with φ supported in |ζ| ≤ 2 and η<sub>0</sub> in ½ ≤ |ζ| ≤ 2. For a frequency ζ = z−z′ of u with |ζ| ≥ s, (2.2) gives
$`|n_i\cdot\zeta|=C_i|-((g-g_0)+(g'-g_0))\cdot\zeta+(w-w')|\le C\alpha^{-1}|\zeta|`$. Let κ′ = κ<sub>1</sub>/32, κ ≤ κ<sub>1</sub>/60. If a unit vector D satisfies |D·n<sub>i</sub>| < 2κ′ and |D·n<sub>k</sub>| < 2κ′, then $`|D_i|,|D_k|\le2\kappa'+4\kappa<\kappa_1/7`$, and so |D−e<sub>j</sub>| < κ<sub>1</sub>/4 or |D+e<sub>j</sub>| < κ<sub>1</sub>/4. So η<sub>0</sub>(ζ) can be split, by a smooth partition of unity in ζ/|ζ| taken from a bounded set of functions, into
η<sub>gen</sub> + η<sub>+</sub> + η<sub>−</sub> + η′, where |n<sub>k</sub>·ζ| ≥ κ′|ζ| on supp η<sub>gen</sub>, |ζ/|ζ|∓e<sub>j</sub>| ≤ κ<sub>1</sub>/4 on supp η<sub>±</sub>, and |n<sub>i</sub>·ζ| ≥ κ′|ζ| on supp η′. For large α the last part does not meet the spectrum of u. Accordingly
```math
u=u_{low}+\sum_{R\inℛ}\big(u_R^{gen}+u_R^++u_R^-\big),\qquad\partial_ja=\partial_ja_{low}+\sum_R\big(\partial_ja_R^{gen}+\partial_ja_R^++\partial_ja_R^-\big),
```
where a<sub>•</sub> = e<sup>tΔ<sub>y</sub></sup> u<sub>•</sub>. The sums are finite, since the spectrum of u is bounded.

**(5) Low part.** Let T = s<sup>−2</sup>. ∂<sub>j</sub> u<sub>low</sub> is the convolution of u with a kernel bounded by C<sub>N</sub> s·s<sup>3</sup>(1+s|x|)<sup>−N</sup>, so |∂<sub>j</sub> u<sub>low</sub>| ≤ CsLS̃(T) by (5.7) with t<sub>0</sub> = 0, and $`|\partial_ja_{low}(t)|\le CsL(1+t/T)^5\tilde S(T)`$. By the second bound in (5.4), and (5.6) with ς = 2−q<sub>1</sub>, the contribution of a<sub>low</sub> is at most
```math
C\alpha^{-(2-q)}\nu^{-3}L^2s^2\int_0^{t_*}(1+t/T)^{10}\Gamma(T/t)\,dt\int\tilde S(T)^{q_1}dx\le C\alpha^{-(2-q)}\nu^{-3}L^2(\log\alpha)^{C}E\le C\nu E .
```
Here S̃(T) ≤ sup S(T) ≤ C and ∫S̃(T) dx ≤ CE (by (H2), $`\tilde S(T,y)\le C\int T^{-3/2}(1+|y'|/\sqrt T)^{-10}S(2T,y-y')dy'`$), and $`\nu^{-3}L^2=\nu^{-23}=\alpha^{23(2-q)/100}`$.

**(6) Generic part.** Let t<sub>R</sub> = (LR)<sup>−2</sup>. On supp η<sub>gen</sub>(·/R) the vector ζ<sup>y</sup> = (n<sub>i</sub>·ζ,ζ<sub>j</sub>,Ln<sub>k</sub>·ζ) satisfies cLR ≤ |ζ<sup>y</sup>| ≤ CLR. We have $`\partial_ja_R^{gen}(t)=𝒦*\partial_{y_k}a(t_R)`$ with
```math
\hat{𝒦}(\zeta)=\frac{\zeta_j}{L\,n_k\cdot\zeta}\,\eta_{gen}(\zeta/R)\,e^{-4\pi^2(t-t_R)|\zeta^y|^2}.
```
As a function of ζ/R this is L<sup>−1</sup>e<sup>−ctL<sup>2</sup>R<sup>2</sup></sup> times a function from a bounded subset of C<sub>c</sub><sup>∞</sup> (for t ≤ t<sub>R</sub> the exponential is bounded with its derivatives). So $`|\partial_ja_R^{gen}(t)|\le CL^{-1}e^{-ctL^2R^2}K_R*|\partial_{y_k}a(t_R)|`$, K<sub>R</sub>(x) = R<sup>3</sup>(1+R|x|)<sup>−20</sup>. Let T = R<sup>−2</sup>. By (5.7), S̃(T) ≥ cL<sup>−1</sup>K<sub>R</sub>\*S(t<sub>R</sub>), and since
(X,v) ↦ X<sup>q−2</sup> v<sup>2</sup> is convex and homogeneous (Lemma 3.1(iv)), Jensen's inequality gives
```math
\int\tilde S(T)^{q-2}\big(K_R*|\partial_{y_k}a(t_R)|\big)^2dx\le CL^{2-q}\int S(t_R)^{q-2}|\nabla a(t_R)|^2dx .
```
With (5.4) and (5.6), ς = 2−q, and with τ = tL<sup>2</sup>R<sup>2</sup>, $`\Gamma(T/t)=\Gamma(L^2/\tau)\le L^{\epsilon}\Gamma(1/\tau)`$, the contribution of a<sub>R</sub><sup>gen</sup> alone would be at most
```math
C\nu^{-3}L^{-2}L^{2-q}L^\epsilon\,t_R\!\int S(t_R)^{q-2}|\nabla a(t_R)|^2dx\cdot\int_0^\infty e^{-2c\tau}\Gamma(1/\tau)d\tau .
```
By Lemma 3.1(iv), $`t_R\int S(t_R)^{q-2}|\nabla a(t_R)|^2dx\le\frac43\int_{t_R/4}^{t_R}\int S^{q-2}|\nabla a|^2dx\,dt`$, and the intervals [t<sub>R</sub>/4,t<sub>R</sub>], R ∈ ℛ, do not overlap. To sum over R before squaring we use the Cauchy-Schwarz inequality with the weights min(τ,1/τ)<sup>1/10</sup>, whose sum over R is bounded for each t; this only
changes the integrand in τ by the factor max(τ,1/τ)<sup>1/10</sup>. So by Lemma 3.1(ii) the generic part contributes at most Cν<sup>−3</sup>L<sup>−q+ϵ</sup> KE ≤ CνKE.

**(7) Light part.** Let M<sup>±</sup> be the function with Fourier transform η<sub>±</sub>, so u<sub>R</sub><sup>±</sup> = M<sub>R</sub><sup>±</sup> \* u. On supp η<sub>±</sub>(·/R) we have |ζ<sub>j</sub>| ≥ R/4. We factor $`e^{t\Delta_y}=e^{t\partial_{y_k}^2}e^{t(\partial_{y_i}^2+\partial_{y_j}^2)}`$. The symbol $`2\pi i\zeta_je^{-4\pi^2t((n_i\cdot\zeta)^2+\zeta_j^2)}`$, multiplied by a cutoff which is 1 on the support, is
R e<sup>−ctR<sup>2</sup></sup> times a function of ζ/R from a bounded subset of C<sub>c</sub><sup>∞</sup>. Hence $`|\partial_ja_R^\pm(t)|\le CRe^{-ctR^2}k*|M_R^\pm*u|`$, where k is the convolution of K<sub>R</sub> with the Gaussian of e<sup>t∂<sub>y<sub>k</sub></sub><sup>2</sup></sup>, and $`\int k(x')(1+R|y'|)^{10}dx'\le C(1+tR^2)^5`$. With T = R<sup>−2</sup> and the slow variation of S̃(T) (and Cauchy-Schwarz),
```math
\int\tilde S(T)^{q-2}\big(k*|M_R^\pm*u|\big)^2dx\le C(1+tR^2)^{10}\int\tilde S(T)^{q-2}|M_R^\pm*u|^2dx .
```
By (5.4), (5.6), Γ(T/t) = Γ(1/(tR<sup>2</sup>)), integration over t ≥ r<sub>+</sub><sup>−2</sup> (with τ = tR<sup>2</sup> ≥ (R/r<sub>+</sub>)<sup>2</sup>), and Cauchy-Schwarz over R as in (6), the light part contributes at most
```math
C\nu^{-3}\sum_\pm\sum_{R\inℛ}e^{-c(R/r_+)^2}\int\tilde S(R^{-2})^{q-2}|M_R^\pm*u|^2dx .
```
By (5.7), $`\Sigma_R=C_6L\tilde S(R^{-2})\ge W_R*u`$. So Lemma 4.1 (applied to M<sup>+</sup> and to the complex conjugate of M<sup>−</sup>) bounds this by $`C\nu^{-3}L^{2-q}\beta'^{(q-1)/2}KE\le C\nu^{-13}\alpha^{-c'(q-1)/2}KE\le C\nu KE`$. □

### 5.3 Proof of Proposition 5.1

Let 𝒳 be the set in the proposition. By Lemma 3.6(b) only $`t\le\frac1{16}s^{-2}`$ occur, if α ≥ α<sub>0</sub>. For x ∈ 𝒳 there is thus $`t\in[r_+^{-2},\frac1{16}s^{-2}]`$ with
```math
P_tu(x)\ge c_2\lambda,\qquad P_tu'(x)\ge c_2\lambda.\qquad(5.8)
```
We choose one such t and call it T(x). Put 𝒩 = {ℳu+ℳu′ > α<sup>2+c<sub>ν</sub></sup>} (ℳ in the coordinates x). By (5.1) |𝒩| ≤ Cα<sup>−p−qc<sub>ν</sub></sup> KE.

**Stage 1.** Let $`𝒵=\{x:\exists t\in[r_+^{-2},t_1]:a(t,x)\ge\nu_1\lambda,\ b(t,x)\ge\nu_1\lambda\}`$. For x ∈ 𝒵 let ϱ ∈ 2<sup>𝐙</sup> with ½√t < ϱ ≤ √t and τ = 8ϱ<sup>2</sup> ∈ (2t,8t]. By (H2), a(τ,·), b(τ,·) ≥ cν<sub>1</sub>λ on the ball B(x,ϱ) (in the coordinates y). ψ is increasing and
$`\psi(c\nu_1\lambda)\ge c\nu_1\lambda^{q_1/2}\alpha^{-(q_1-q)}\ge c\nu_1\alpha^{q-2c_5}`$. So $`\Psi(\tau,\cdot)\ge\psi_0:=c\nu_1^2\alpha^{p-4c_5}`$ there. By Vitali's lemma there are disjoint balls B<sub>l</sub> of this kind with |𝒵| ≤ C ∑|B<sub>l</sub>|, and Lemma 3.2 with t<sub>−</sub> = r<sub>+</sub><sup>−2</sup> and Lemma 5.3 give
```math
|𝒵|\le C\nu_1^{-2}\alpha^{-p+4c_5}\nu^{1/4}(K+1)E=C\alpha^{-p+4c_5-c_\nu/8}(K+1)E .
```

**Stage 2.** Let x ∈ 𝒳∖𝒩, T = T(x). By (4.2) $`n_k\cdot\nabla P_Tu'=P_T(\mu'\sum\partial_\ell H_\ell+s^2J')`$, and T ≤ s<sup>−2</sup>, so with (H4), (H2) and x ∉ 𝒩, for |v| ≤ L<sup>2</sup>√T,
```math
|P_Tu'(x+vn_k)-P_Tu'(x)|\le CL^2\mu'\sup_{|v'|\le L^2\sqrt T}P_{2T}u'(x+v'n_k)\le CL^2\mu'L^6ℳu'(x)\le CL^8\alpha^{1+c_\nu}\le\tfrac12c_2\lambda .
```
The last step holds for α ≥ α<sub>0</sub> since $`L^8\alpha^{c_\nu}=\alpha^{81c_\nu}`$, 81c<sub>ν</sub> < 0.81 and λ ≥ α<sup>2−2c<sub>5</sub></sup>. Hence, by (H2), P<sub>2T</sub> u′ ≥ cλ at all points x+v′n<sub>k</sub>+x′, |v′| ≤ L<sup>2</sup>√T, |x′| ≤ 4√T; these contain the ball B(x,2√T) in the coordinates y. Now 4TΔ<sub>y</sub>−2TΔ<sub>x</sub> is elliptic, so b(4T) = e<sup>4TΔ<sub>y</sub></sup> u′ is the convolution of P<sub>2T</sub> u′ with a Gaussian probability density which
in the coordinates y has the size of p<sub>T</sub> up to constants. We conclude
```math
b(4T(x),\cdot)\ge c_1\lambda\quad\text{on the ball }B(x,\sqrt{T(x)})\text{ in the coordinates }y.\qquad(5.9)
```
Let C<sub>α</sub><sup>2</sup> = C<sub>3</sub> log α with a large constant C<sub>3</sub>. By (H1), $`b(C_\alpha^2T,x)\ge cC_\alpha^{-3}\lambda\ge\nu_1\lambda`$, and C<sub>α</sub><sup>2</sup>T ≤ t<sub>1</sub>. So
```math
a(C_\alpha^2T(x),x)<\nu_1\lambda\qquad\text{for }x\in𝒳':=𝒳\setminus(𝒩\cup𝒵).\qquad(5.10)
```
By Vitali's lemma there are x<sub>l</sub> ∈ 𝒳′ such that the balls $`B_l=B(x_l,\sqrt{T_l})`$, T<sub>l</sub> = T(x<sub>l</sub>) (coordinates y), are disjoint and each x ∈ 𝒳′ lies in some 5B<sub>l</sub> with T(x) ≤ 4T<sub>l</sub>. By (5.9), the maximal theorem in the coordinates y and (5.1), ∑|B<sub>l</sub>| ≤ Cλ<sup>−q</sup> KE.

Let x ∈ 𝒳′∩5B<sub>l</sub>, T(x) ≤ 4T<sub>l</sub>, and let $`V_l=B(x_l,C_\alpha\sqrt{T_l})`$ in the coordinates y. For x′ ∉ V<sub>l</sub> we have $`|x-x'|\ge cC_\alpha\sqrt{T_l}`$, so $`P_{T(x)}(u1_{V_l^c})(x)\le C\alpha^{-cC_3}P_{2T(x)}u(x)\le C\alpha^{-cC_3+2+c_\nu}\le\frac12c_2\lambda`$. Thus ℳ(u1<sub>V<sub>l</sub></sub>)(x) ≥ cλ, and by the weak type (1,1) inequality and (5.10)
```math
|𝒳'\cap5B_l|\le\frac C\lambda\int_{V_l}u\,dx\le\frac C\lambda|V_l|\,a(C_\alpha^2T_l,x_l)\le CC_\alpha^3\nu_1|B_l| .
```
Summing over l, $`|𝒳'|\le C(\log\alpha)^{3/2}\nu_1\lambda^{-q}KE\le C(\log\alpha)^{3/2}\alpha^{-p-c_\nu/16+2qc_5}KE`$. Since c<sub>5</sub> ≤ c<sub>ν</sub>/2<sup>8</sup>, each of the three bounds is at most Cα<sup>−p−c<sub>ν</sub>/64</sup>(K+1)E. □

## 6. A local trilinear inequality

Let a′ = ½−2<sup>−12</sup>. (Any fixed a′ < ½ is possible here.)

**Lemma 6.1.** There is an absolute constant μ ∈ (0,1) with the following property. For i = 1, 2, 3 let G<sub>i</sub> be a function with the index i as in one of the cases of Section 3.5, with numbers w<sub>0,i</sub>, and let t > 0 with w<sub>0,i</sub><sup>2</sup>t ≤ C<sub>7</sub>. Then for *every* x ∈ 𝐑<sup>3</sup>
```math
P_t\Big(\prod_{i=1}^3|G_i|^{2a'}\Big)(x)\le C\prod_{i=1}^3\Big(P_t|\hat G_i|^2(x)\Big)^{a'},\qquad\hat G_i=\hat G_i[w_{0,i}],
```
where C depends on C<sub>7</sub> only.

*Proof.* We may assume G<sub>i</sub> ≢ 0. Let v<sub>i</sub>(σ) = P<sub>σ</sub>|Ĝ<sub>i</sub>|<sup>2</sup> > 0 for σ > 0, and h<sub>iℓ</sub>(σ) = P<sub>σ</sub> H<sub>iℓ</sub>, h<sub>i0</sub>(σ) = P<sub>σ</sub> J<sub>i</sub> with the functions of Lemma 3.4, so |h<sub>iℓ</sub>| ≤ 2v<sub>i</sub>, |h<sub>i0</sub>| ≤ 4πv<sub>i</sub> and $`\partial_iv_i=\mu\sum_\ell\partial_\ell h_{i\ell}+w_{0,i}h_{i0}`$. Put
X<sub>i</sub> = ∇ log v<sub>i</sub>, V = ∏v<sub>i</sub><sup>a′</sup>, φ<sub>iℓ</sub> = h<sub>iℓ</sub>/v<sub>i</sub> and (sums over i, ℓ ∈ {1,2,3})
```math
\Psi=V\Big(1-\eta\sum_{i,\ell}\varphi_{i\ell}^2\Big),\qquad\tfrac12V\le\Psi\le V.
```
As in the proof of Lemma 5.2,
```math
(\partial_\sigma-\Delta)V=V\sum_{m=1}^3Q(X_{1m},X_{2m},X_{3m}),\qquad Q(X,Y,Z)=a'(X^2+Y^2+Z^2)-a'^2(X+Y+Z)^2,
```
```math
(\partial_\sigma-\Delta)\Psi\ge V\Big[\Big(1-\eta\sum\varphi_{i\ell}^2\Big)\sum_mQ(X_{1m},X_{2m},X_{3m})+\eta\sum|\nabla\varphi_{i\ell}|^2-C\eta\sum|X_i|^2\Big].
```
For Z = 0 we have Q ≥ a′(1−2a′)(X<sup>2</sup>+Y<sup>2</sup>). So $`Q(X_{1m},X_{2m},X_{3m})\ge c\sum_iX_{im}^2-CX_{mm}^2`$: in the direction m the function v<sub>m</sub> takes the role of Z. Moreover $`\partial_mv_m/v_m=\mu\sum_\ell(\partial_\ell\varphi_{m\ell}+\varphi_{m\ell}X_{m\ell})+w_{0,m}\varphi_{m0}`$, so
$`X_{mm}^2\le C\mu^2\big(\sum_\ell|\nabla\varphi_{m\ell}|^2+|X_m|^2\big)+Cw_{0,m}^2`$. Choose first η and then μ small. Then with w<sup>2</sup> = ∑w<sub>0,i</sub><sup>2</sup>
```math
(\partial_\sigma-\Delta)\Psi\ge-Cw^2V\ge-2Cw^2\Psi .
```
Hence $`\sigma\mapsto e^{2Cw^2\sigma}P_{t-\sigma}\Psi(\sigma)(x)`$ is non-decreasing on (0,t). (Differentiate $`\int p_{t-\sigma}(x-y)\Psi(\sigma,y)\chi(y/\varrho)dy`$; Ψ is bounded, and the terms with derivatives of χ tend to 0 for ϱ → ∞.) As σ → t it tends to $`e^{2Cw^2t}\Psi(t,x)\le C\prod(P_t|\hat G_i|^2(x))^{a'}`$.
As σ → 0, Fatou's lemma and Ψ ≥ ½V give the lower bound $`\frac12P_t(\prod|\hat G_i|^{2a'})(x)\ge\frac12P_t(\prod|G_i|^{2a'})(x)`$. □

This is the place where three different directions are used. It is a pointwise version, at one scale, of the trilinear Kakeya inequality; μ is now fixed, and we assume κ ≤ μ/16 and that κ/μ is so small that Case 1 of Section 3.5 applies.

## 7. The L<sup>4</sup> theorem at one scale

**Theorem 7.1** (Lai and Xu, arXiv:2612.26385v1, Theorem 1.2; proof in Appendix A). Let A<sub>1</sub>, M<sub>1</sub> ≥ 1. Let I be a finite set, b<sub>ι</sub> ∈ 𝐑<sup>2</sup> for ι ∈ I, and suppose that every disc of radius 64A<sub>1</sub> contains at most M<sub>1</sub> of the points b<sub>ι</sub> (counted with multiplicity). Let g<sub>ι</sub> ∈ L<sup>4</sup>(𝐑<sup>3</sup>) have values in a Hilbert space and
```math
\mathrm{supp}\,\hat g_\iota\subset\{(\xi,\eta):|\xi-b_\iota|\le\tfrac12A_1,\ |\eta-|\xi|^2|\le\tfrac12A_1\}.
```
Then $`\|\sum_\iota g_\iota\|_4^4\le C(A_1,M_1)\,(1+\log\#I)\,\big(\sum_\iota\|g_\iota\|_4^2\big)^2`$.

We use it for the pieces of a wave with labels in small cubes, after removing the places where a single piece is too large.

Let F be a wave of index i ∈ {1,3} of the special system with m(F) ≤ 1, let r<sub>−</sub> ∈ 2<sup>𝐙</sup>, s/8 ≤ r<sub>−</sub> ≤ 1, and let ϰ<sub>1</sub>, …, ϰ<sub>N</sub> be different dyadic label cubes of side r<sub>−</sub>, N ≤ α<sup>C</sup> with α as below. Let F<sub>n</sub> be the partial sum of F over some set of θ with labels in ϰ<sub>n</sub>,
m<sub>n</sub> = m(F<sub>n</sub>), E<sub>n</sub> = E(F<sub>n</sub>), so ∑m<sub>n</sub> ≤ 1, ∑E<sub>n</sub> ≤ E(F). Let α ≥ 2 be a parameter and 0 < c<sub>cut</sub> < 1. (The constant in (a) depends also on the constant C in N ≤ α<sup>C</sup>.)

**Proposition 7.2.** There are functions c<sub>n</sub>: 𝐑<sup>3</sup> → [0,1] such that

(a) $`\int|\sum_n(1-c_n)F_n|^4dx\le C\log\alpha\;\alpha^{(1-c_{\rm cut})(4-p)}KE(F)`$ for α ≥ 2;

(b) $`\sum_n\int|c_nF_n|^2dx\le C\alpha^{-(1-c_{\rm cut})(p-2)}KE(F)`$;

(c) the spectrum of each component of c<sub>n</sub> F<sub>n</sub> lies in a ball of radius 1, and on it we have |g| ≤ 2κ, |w| ≤ C<sub>8</sub>r<sub>−</sub><sup>2</sup>, and g has distance at most ⅛r<sub>−</sub> from ϰ<sub>n</sub> (recall λ ≤ 1/100).

*Proof.* Let g<sub>n</sub> be the centre of ϰ<sub>n</sub>, 𝐧 = e<sub>i</sub> + 2C<sub>i</sub> g<sub>n</sub>. Let z, z′ be in the spectrum of F<sub>n</sub><sup>ω</sup>. Then |g−g<sub>n</sub>| ≤ Cr<sub>−</sub>, |w| ≤ εs<sup>2</sup> ≤ Cr<sub>−</sub><sup>2</sup>, hence |z−z′| ≤ Cr<sub>−</sub> by Lemma 2.6(b) and |𝐧·(z−z′)| ≤ CC<sub>i</sub> r<sub>−</sub><sup>2</sup> by (2.2). So the spectrum is contained in a translate of the plate
$`𝒫_n=\{|\zeta|\le C_9r_-,\ |𝐧\cdot\zeta|\le C_9C_ir_-^2\}`$. For y = y<sup>⊥</sup>+τ𝐧/|𝐧|, y<sup>⊥</sup>·𝐧 = 0, put $`|y|_n=r_-|y^\perp|+C_ir_-^2|\tau|`$ and
```math
F_n^*(x)^2=C|𝒫_n|\int(1+|y|_n)^{-8}|F_n(x-y)|^2dy .
```
For fixed ω the function F<sub>n</sub><sup>ω</sup> is reproduced, up to a character, by a kernel which is ≤ C<sub>M</sub>|𝒫<sub>n</sub>|(1+|y|<sub>n</sub>)<sup>−M</sup>. Hence |F<sub>n</sub>| ≤ F<sub>n</sub><sup>\*</sup>. Also $`F_n^*(x+y)\le(1+|y|_n)^4F_n^*(x)`$, and $`\int(F_n^*)^p\le C\int|F_n|^p\le CKm_n^{q-1}E_n`$ by Jensen's inequality and (2.3).

Let $`T_n=\alpha^{1-c_{\rm cut}}m_n^{1/2}`$ (we drop the n with m<sub>n</sub> = 0), A<sub>n</sub> = {F<sub>n</sub><sup>\*</sup> ≥ T<sub>n</sub>} and c<sub>n</sub> = 1<sub>A<sub>n</sub></sub>\*w<sub>n</sub>, where w<sub>n</sub> ≥ 0, ∫w<sub>n</sub> = 1, $`w_n(y)\le C|𝒫_n|(1+|y|_n)^{-20}`$ and ŵ<sub>n</sub> is supported in $`\{|\zeta|\le c_{10}r_-,\ |𝐧\cdot\zeta|\le c_{10}C_ir_-^2\}`$ with a small c<sub>10</sub>.

*First claim:* |(1−c<sub>n</sub>)F<sub>n</sub>| ≤ CT<sub>n</sub>. This is clear where F<sub>n</sub><sup>\*</sup> ≤ T<sub>n</sub>. Let Λ<sub>1</sub> = F<sub>n</sub><sup>\*</sup>(x)/T<sub>n</sub> > 1. If x−y ∉ A<sub>n</sub>, then F<sub>n</sub><sup>\*</sup>(x) ≤ (1+|y|<sub>n</sub>)<sup>4</sup>T<sub>n</sub>, so 1+|y|<sub>n</sub> ≥ Λ<sub>1</sub><sup>1/4</sup>, and $`1-c_n(x)\le\int_{1+|y|_n\ge\Lambda_1^{1/4}}w_n\le C\Lambda_1^{-17/4}\le C/\Lambda_1`$.

*Second claim:* (b). By the slow variation of F<sub>n</sub><sup>\*</sup>, $`\int c_n^2|F_n|^2\le\int c_n(F_n^*)^2\le C\int_{A_n}(F_n^*)^2\le CT_n^{2-p}\int(F_n^*)^p\le C\alpha^{-(1-c_{\rm cut})(p-2)}m_n^{1-q}Km_n^{q-1}E_n`$.

*Spectrum.* A<sub>n</sub> has finite measure, so the spectrum of c<sub>n</sub> lies in supp ŵ<sub>n</sub>. If z is in the spectrum of F<sub>n</sub><sup>ω</sup> (which lies in a ball of radius κ) and z′ = z+ζ, ζ ∈ supp ŵ<sub>n</sub>, then $`|g(z')-g(z)|\le\|B\|c_{10}r_-\le c_{10}\kappa r_-`$, and by (2.2)
```math
C_i|w(z')-w(z)|=\big|𝐧\cdot\zeta+C_i\big((g(z)-g_n)+(g(z')-g_n)\big)\cdot\zeta\big|\le CC_ir_-^2 .
```
As |g(z)| ≤ κ and g(z) has distance at most λs ≤ 8λr<sub>−</sub> from ϰ<sub>n</sub>, this gives (c), and the same statement for the spectrum of (1−c<sub>n</sub>)F<sub>n</sub>.

*Third claim:* (a). For each n choose θ<sub>n</sub> with label in ϰ<sub>n</sub> among the caps of F<sub>n</sub> and let b<sub>n</sub> = c<sub>θ<sub>n</sub></sub>/(D<sub>0</sub>r<sub>−</sub>). By (S2), for z in the spectrum of (1−c<sub>n</sub>)F<sub>n</sub><sup>ω</sup> and (ξ,η) = Tz+ζ<sub>i</sub><sup>ω</sup> we have $`||\xi|^2-\eta|=D_0^2|w(z)|\le C(D_0r_-)^2`$ and
$`|ℒ(\xi-c_{\theta_n})|=D_0|g(z)-g_{\theta_n}|\le CD_0r_-`$, so |ξ−c<sub>θ<sub>n</sub></sub>| ≤ CD<sub>0</sub>r<sub>−</sub>, since |ℒu| ≥ σb<sub>\*</sub><sup>2</sup>|u|. Similarly, if |b<sub>n</sub>−b<sub>n′</sub>| ≤ C, then $`|g_{\theta_n}-g_{\theta_{n'}}|\le Cr_-`$, and so each disc of radius C contains at most C′ of the b<sub>n</sub>. After multiplication of the
components with the characters e(ζ<sub>i</sub><sup>ω</sup>·x), the linear change of variables T, and the scaling $`(\xi,\eta)\mapsto(\xi/(D_0r_-),\eta/(D_0r_-)^2)`$ (both sides of Theorem 7.1 scale in the same way), Theorem 7.1 applies with constants A<sub>1</sub>, M<sub>1</sub> depending on p only. By the first claim,
```math
\|(1-c_n)F_n\|_4^4\le CT_n^{4-p}\int|F_n|^p\le C\alpha^{(1-c_{\rm cut})(4-p)}m_n^{2-q}Km_n^{q-1}E_n=C\alpha^{(1-c_{\rm cut})(4-p)}Km_nE_n .
```
As $`\sum_n(m_nE_n)^{1/2}\le(\sum m_n)^{1/2}(\sum E_n)^{1/2}\le E(F)^{1/2}`$ and log N ≤ C log α, (a) follows. □

The gain is in (a): for c<sub>cut</sub> > 0 Chebyshev's inequality at a level close to α gives $`\alpha^{-4}\alpha^{(1-c_{\rm cut})(4-p)}=\alpha^{-p-c_{\rm cut}(4-p)}`$, so a loss of powers of log α is harmless. This is where p < 4 enters.

## 8. Classification of the caps, blocks of scales

### 8.1 Exponents

All exponents depend on p only. With c<sub>ν</sub> = (2−q)/100, c<sub>b</sub> = c<sub>ν</sub>/64, c′ = 28c<sub>ν</sub>/(q−1) as in Section 5 we put
```math
c_6=\frac{c_b}8,\quad\varepsilon_I=\frac{q-1}4c_6,\quad c_5=\frac{q-1}8\varepsilon_I,\quad c_3=\frac{c_5}8,\quad c_4=\frac{c_3}{16},\quad c_{\rm cut}=\frac{c_4}{16},\quad\varepsilon_B=\frac{4-p}4c_{\rm cut},\quad c_0=\frac{q-1}{16}\varepsilon_B .
```
Since 0 < q−1 < 1 and 4−p < 2, each of these numbers is smaller than the preceding one. The following inequalities will be used; a′ = ½−2<sup>−12</sup> as in Section 6.
```math
c_5\le c_\nu/2^8,\qquad\varepsilon_I+2c_5+2c_6< c_b,\qquad c_6(q-1)>c_5+\varepsilon_I,\qquad\varepsilon_I(q-1)>qc_5;\qquad(8.1)
```
```math
c_{\rm cut}(4-p)>4c_0+2\varepsilon_B,\qquad\varepsilon_B(q-1)>pc_0,\qquad2(q-1)>\varepsilon_B+pc_0;\qquad(8.2)
```
```math
a'c_4>c_5(1-2a')+3c_0+2\varepsilon_B+c_{\rm cut}(p-2),\qquad2a'c_5>qc_3+3c_0,\qquad a'c_3>qc_4+5c_0 .\qquad(8.3)
```
(Proof of the first inequality in (8.3): $`c_5(1-2a')=128c_4\cdot2^{-11}=c_4/16`$, $`c_{\rm cut}(p-2)\le2c_{\rm cut}=c_4/8`$, 2ε<sub>B</sub> ≤ c<sub>cut</sub> = c<sub>4</sub>/16, 3c<sub>0</sub> ≤ ε<sub>B</sub> ≤ c<sub>4</sub>/32, and a′ > 7/16. The others are obvious.) All these inequalities hold with a margin of 4c<sub>1</sub>, where c<sub>1</sub> := c<sub>0</sub>/3.
We also put β = α<sup>−c′−5</sup> and C<sub>10</sub> = 2c′+13.

### 8.2 The classification

Let F<sub>1</sub>, F<sub>2</sub>, F<sub>3</sub> be a special system with m(F<sub>i</sub>) ≤ 1, α ≥ α<sub>0</sub>, r<sub>0</sub> ∈ 2<sup>𝐙</sup> with ½α<sup>−1</sup> < r<sub>0</sub> ≤ α<sup>−1</sup> and
```math
𝒮=\{r\in2^{𝐙}:\ s/8\le r\le1\}.
```
Let i ∈ {1,3}, Θ<sub>i</sub> = Θ<sub>F<sub>i</sub></sub>, and let 𝔪<sub>i</sub> be the label mass of F<sub>i</sub>. The mass of a set Θ′ ⊂ Θ<sub>i</sub> is ∑<sub>Θ′</sub> ‖f<sub>θ</sub>‖<sub>\*</sub><sup>2</sup>.

*Heavy slabs.* Let j ≠ i. Start with Θ<sub>i</sub> and go through the scales r ∈ 𝒮, r ≤ r<sub>0</sub>, from the finest to the coarsest. At the scale r, as long as there is a slab {g: |D·g−b| ≤ r}, |D−e<sub>j</sub>| ≤ κ<sub>1</sub>, b ∈ 𝐑, such that the remaining caps with labels in it have mass ≥ β, remove these caps, and put
r<sub>ij</sub>(θ) = r for them. At most β<sup>−1</sup> slabs are used in total. For the caps which are never removed let r<sub>ij</sub>(θ) = ∞. By construction, for r ∈ 𝒮, r ≤ r<sub>0</sub>:
```math
\{\theta:r_{ij}(\theta)>r\}\ \text{is }(e_j,\beta)\text{-light up to scale }r,\ \text{and so are its subsets}.\qquad(8.4)
```

*Doubly heavy caps.* Let j < k be the two indices different from i. For r ∈ 𝒮 let
```math
\Theta_i^{dh}(r)=\{\theta\in\Theta_i:\max(r_{ij}(\theta),r_{ik}(\theta))\le r\}\ \ (r\le r_0),\qquad\Theta^{dh}_i(r)=\Theta_i\ \ (r>r_0).
```
These sets increase with r. *The labels of Θ<sub>i</sub><sup>dh</sup>(r) lie in at most Cα<sup>2c′+10</sup> dyadic cubes of side r.* For r > r<sub>0</sub> this is clear since the labels are bounded. Let r ≤ r<sub>0</sub>. Every θ ∈ Θ<sub>i</sub><sup>dh</sup>(r) has its label in one of the at most β<sup>−2</sup> intersections of a slab of width ≤ r in a direction D with |D−e<sub>j</sub>| ≤ κ<sub>1</sub> and a
slab of width ≤ r in a direction D′ with |D′−e<sub>k</sub>| ≤ κ<sub>1</sub>. If x is the difference of two labels in the same intersection, then |x<sub>j</sub>|, |x<sub>k</sub>| ≤ 2r+κ<sub>1</sub>|x|, and Lemma 2.6(a) gives $`|x|\le C_S(2r+\kappa_1|x|)\le2C_Sr+\frac14|x|`$. So each intersection contains only labels in a ball of radius Cr.

*Stopped caps.* For r ≤ r<sub>0</sub> the complement of Θ<sub>i</sub><sup>dh</sup>(r) is the union of
```math
\Theta_i^{st,1}(r)=\{r_{ij}>r\},\qquad\Theta_i^{st,2}(r)=\{r_{ij}\le r< r_{ik}\}.
```
By (8.4) the first set is e<sub>j</sub>-light and the second one e<sub>k</sub>-light up to scale r. For r > r<sub>0</sub> let Θ<sub>i</sub><sup>st,τ</sup>(r) = ∅. F<sub>i</sub><sup>dh,r</sup> and F<sub>i</sub><sup>st,τ,r</sup> are the corresponding partial sums, so $`F_i=F_i^{dh,r}+F_i^{st,1,r}+F_i^{st,2,r}`$ for all r ∈ 𝒮.

### 8.3 Blocks for the stopped parts (I-blocks)

Divide {r ∈ 𝒮: r ≤ r<sub>0</sub>} into intervals of consecutive scales I = {r<sub>−</sub>,2r<sub>−</sub>,…,r<sub>+</sub>} such that for both i ∈ {1,3} the set
```math
Ch_{i,I}=\{\theta\in\Theta_i:\ r_{ij}(\theta)\in(r_-,r_+]\ \text{or}\ r_{ik}(\theta)\in(r_-,r_+]\}
```
has mass ≤ α<sup>−ε<sub>I</sub></sup> (this set is empty if r<sub>−</sub> = r<sub>+</sub>). Choose the blocks greedily, starting at the finest scale and each as long as possible. If a block (r<sub>−</sub>,…,r<sub>+</sub>) cannot be prolonged, then for some i, j the mass of {r<sub>−</sub> < r<sub>ij</sub> ≤ 2r<sub>+</sub>} is at least ½α<sup>−ε<sub>I</sub></sup>; the intervals (r<sub>−</sub>,2r<sub>+</sub>] of different blocks are disjoint, and for each of the four pairs (i,j) the masses of {r<sub>ij</sub> = r}, r ∈ 𝒮, have sum ≤ 1. So there are at most Cα<sup>ε<sub>I</sub></sup> blocks. For r ∈ I we have $`F_i^{st,\tau,r}=F_i^{st,\tau,I}+F_i^{ch,\tau,r}`$, where F<sub>i</sub><sup>st,τ,I</sup> is the partial sum over
```math
\{r_{ij}>r_+\}\ (\tau=1),\qquad\{r_{ij}\le r_-,\ r_{ik}>r_+\}\ (\tau=2),
```
which is independent of r and light, in the direction e<sub>j</sub> resp. e<sub>k</sub>, up to scale r<sub>+</sub>; and F<sub>i</sub><sup>ch,τ,r</sup> is the partial sum over $`\{\theta\in Ch_{i,I}:r<r_{ij}\leq r_+\}`$ for τ = 1, and for τ = 2 over
$`\{\theta\in Ch_{i,I}:r_{ij}\le r\}\setminus\{\theta\in Ch_{i,I}:\max(r_{ij},r_{ik})\le r\}`$. All these sets are monotone in r. So Lemma 3.3 gives, also for the enriched functions,
```math
\int\sup_{r\in I}|\hat F_i^{ch,\tau,r}|^pdx\le CK\alpha^{-\varepsilon_I(q-1)}E(F_{i,Ch_{i,I}}),\qquad\sum_IE(F_{i,Ch_{i,I}})\le2E(F_i).\qquad(8.5)
```

### 8.4 Blocks for the doubly heavy parts (B-blocks)

For a dyadic label cube Q of side r ∈ 𝒮, r/2 ∈ 𝒮, let ch<sub>i</sub>(Q) be a dyadic subcube of side r/2 which contains the largest mass of Θ<sub>i</sub><sup>dh</sup>(r/2) among the 8 subcubes (any fixed choice, if there are several). Q<sub>r</sub>(θ) is the dyadic cube of side r containing g<sub>θ</sub>. We say that θ has a *side event* at r if θ ∈ Θ<sub>i</sub><sup>dh</sup>(r/2) and
Q<sub>r/2</sub>(θ) ≠ ch<sub>i</sub>(Q<sub>r</sub>(θ)). For θ ∈ Θ<sub>i</sub><sup>dh</sup>(r) let M<sub>r</sub>(θ) be the mass of $`\{\theta'\in\Theta_i^{dh}(r):g_{\theta'}\in Q_r(\theta)\}`$. This decreases if r decreases, and at a side event M<sub>r/2</sub>(θ) ≤ ½M<sub>r</sub>(θ), because the selected subcube carries at least as much mass of Θ<sub>i</sub><sup>dh</sup>(r/2). As M<sub>r</sub> ≤ 1, each θ
has at most C log α *proper* side events, i.e. side events with M<sub>r/2</sub>(θ) ≥ α<sup>−C<sub>10</sub></sup>.

Divide 𝒮 into intervals of consecutive scales b = {r<sub>−</sub>,…,r<sub>+</sub>}, each contained in {r ≤ r<sub>0</sub>} or in {r > r<sub>0</sub>}, such that for i ∈ {1,3} the set Ps<sub>i,b</sub> of the θ with a proper side event at some r ∈ b, r > r<sub>−</sub>, and the set $`Ch_{i,b}=\{\theta:r_-<\max(r_{ij},r_{ik})\le r_+\}`$ (for r<sub>+</sub> ≤ r<sub>0</sub>; empty otherwise) have mass
≤ α<sup>−ε<sub>B</sub></sup>. This is possible with at most Cα<sup>ε<sub>B</sub></sup> log α blocks.

Let b be a block and i ∈ {1,3}. For a dyadic cube Q of side r<sub>+</sub> let ϰ<sub>Q</sub> be the cube of side r<sub>−</sub> which is obtained from Q by repeated application of ch<sub>i</sub>, and let F<sub>i,Q</sub> be the partial sum of F<sub>i</sub> over the θ ∈ Θ<sub>i</sub><sup>dh</sup>(r<sub>−</sub>) with labels in ϰ<sub>Q</sub>. If θ ∈ Θ<sub>i</sub><sup>dh</sup>(r<sub>−</sub>), g<sub>θ</sub> ∈ Q, is not of this kind, then θ has
a side event at some r ∈ b, r > r<sub>−</sub>; so θ ∈ Ps<sub>i,b</sub> or M<sub>r<sub>−</sub></sub>(θ) < α<sup>−C<sub>10</sub></sup>. The set Ti<sub>i,b</sub> of the θ ∈ Θ<sub>i</sub><sup>dh</sup>(r<sub>−</sub>) with M<sub>r<sub>−</sub></sub>(θ) < α<sup>−C<sub>10</sub></sup> has mass at most $`C\alpha^{2c'+10}\alpha^{-C_{10}}\le\alpha^{-2}`$. Therefore, for all r ∈ b,
```math
F_i=\sum_QF_{i,Q}+F_i^{sd,b}+F_i^{ch,b,r}+F_i^{st,1,r}+F_i^{st,2,r},\qquad(8.6)
```
where F<sub>i</sub><sup>sd,b</sup> is a partial sum over a subset of Ps<sub>i,b</sub>∪Ti<sub>i,b</sub> and F<sub>i</sub><sup>ch,b,r</sup> the partial sum over $`\{\theta\in Ch_{i,b}:\max(r_{ij},r_{ik})\le r\}`$. The number of the cubes Q with F<sub>i,Q</sub> ≠ 0 is at most α<sup>C</sup>. We apply Proposition 7.2 with the exponent c<sub>cut</sub> to the F<sub>i,Q</sub> and denote the functions c<sub>n</sub> there by c<sub>i,Q</sub>. Put
```math
G_i^r=\sum_Qc_{i,Q}F_{i,Q}+F_i^{st,1,r}+F_i^{st,2,r}\qquad(r\in b).
```

**Lemma 8.1.** There is a set ℰ with |ℰ| ≤ Cα<sup>−p−c<sub>1</sub></sup> KE such that $`|G_i^r(x)|\ge\frac12\alpha^{1-c_0}`$ for i ∈ {1,3} and *all* r ∈ 𝒮, whenever |F<sub>i</sub>(x)| ≥ α<sup>1−c<sub>0</sub></sup> and x ∉ ℰ.

*Proof.* Let ℰ be the set where for some i, b one of the functions |∑<sub>Q</sub> (1−c<sub>i,Q</sub>)F<sub>i,Q</sub>|, |F<sub>i</sub><sup>Ps</sup>|, |F<sub>i</sub><sup>Ti</sup>|, sup<sub>r∈b</sub> |F<sub>i</sub><sup>ch,b,r</sup>| is at least ⅛α<sup>1−c<sub>0</sub></sup>, where $`F_i^{sd,b}=F_i^{Ps}+F_i^{Ti}`$ according to the two sets. By Proposition 7.2(a), (2.3), Lemma 3.3 and Chebyshev's inequality the measure for one block is at most
```math
CK\alpha^{-p}\Big[\alpha^{4c_0-c_{\rm cut}(4-p)}\log\alpha\,E+\alpha^{pc_0-\varepsilon_B(q-1)}\big(E(F_{i,Ps_{i,b}})+E(F_{i,Ch_{i,b}})\big)+\alpha^{pc_0-2(q-1)}E\Big].
```
Sum over the Cα<sup>ε<sub>B</sub></sup> log α blocks. As each θ lies in at most C log α of the sets Ps<sub>i,b</sub> and in at most one Ch<sub>i,b</sub>, the claim follows from (8.2). □

## 9. The level estimate

**Theorem 9.1.** Let c<sub>1</sub> = c<sub>0</sub>/3 as in Section 8.1. There are α<sub>0</sub>, C, depending on p only, such that for every special system with m(F<sub>i</sub>) ≤ 1 and all α ≥ α<sub>0</sub>
```math
\big|\{x:|F_i(x)|\ge\alpha^{1-c_0},\ i=1,2,3\}\big|\le C\alpha^{-p-c_1}(K+1)E .
```

Let 𝒰 be this set. F̂<sub>i</sub> denotes the enriched wave with w<sub>0</sub> = C<sub>w</sub> s<sup>2</sup>. The functions F̂<sub>i</sub><sup>st,τ,r</sup> etc. are the corresponding partial sums of F̂<sub>i</sub>.

### 9.1 The stopping time

Let $`𝒩_0=\{\max_iℳ|\hat F_i|^2\ge\alpha^{2+2c_0}\}`$. By (2.3), |𝒩<sub>0</sub>| ≤ Cα<sup>−p−pc<sub>0</sub></sup> KE. The number H of Section 3.1 is now fixed so that H ≥ 20 and H−3 ≥ 6(c<sub>5</sub>+c<sub>6</sub>)/c<sub>5</sub>.

Let x ∈ 𝒰∖𝒩<sub>0</sub> and let k<sub>0</sub> ∈ 𝐍 with $`\alpha^{c_0/2}\le2^{k_0}<2\alpha^{c_0/2}`$, t<sub>0</sub> = 4<sup>k<sub>0</sub></sup>. By Lemma 3.6(a), (3.1) and (H1),
```math
c\alpha^{2-2c_0}\le J_1*|F_i|^2(x)\le C2^{3k_0}P_{t_0}|F_i|^2(x)+C2^{-(H-3)k_0}ℳ|F_i|^2(x),
```
and the last term is $`\le C\alpha^{2+2c_0-17c_0/2}`$. So $`P_{t_0}|\hat F_i|^2(x)\ge P_{t_0}|F_i|^2(x)\ge\alpha^{2-4c_0}`$ for i = 1, 2, 3. In particular $`t_0<\frac1{16}s^{-2}`$ by Lemma 3.6(b). Let t(x) be the first t ∈ {4t<sub>0</sub>,16t<sub>0</sub>,…} with
```math
\min_iP_t|\hat F_i|^2(x)<\alpha^{2-c_3}.\qquad(9.1)
```
By Lemma 3.6(b), t(x) ≤ ¼s<sup>−2</sup>, so r(x) := t(x)<sup>−1/2</sup> ∈ 𝒮. By (H1) and the choice of t(x) (and 4c<sub>0</sub> < c<sub>3</sub>)
```math
P_{t(x)}|\hat F_i|^2(x)\ge\tfrac18\alpha^{2-c_3}\qquad(i=1,2,3).\qquad(9.2)
```

**Case I**: r(x) ≤ r<sub>0</sub> and there are i ∈ {1,3} and τ ∈ {1,2} with $`P_{t(x)}|\hat F_i^{st,\tau,r(x)}|^2(x)\ge\alpha^{2-c_5}`$. **Case II**: all other x ∈ 𝒰∖𝒩<sub>0</sub>. Let 𝒰<sub>I</sub>, 𝒰<sub>II</sub> be the corresponding sets.

### 9.2 Case I

Fix i and τ; let e<sub>j</sub> be the direction in which F<sub>i</sub><sup>st,τ,r</sup> is light, and k the third index. (So for τ = 2 the letters j, k of Section 8.2 are exchanged.) Fix an I-block I = {r<sub>−</sub>,…,r<sub>+</sub>} and consider the x ∈ 𝒰<sub>I</sub> with these data and r(x) ∈ I. By (8.5) the set where
$`\sup_{r\in I}ℳ|\hat F_i^{ch,\tau,r}|^2\ge c\alpha^{2-c_5}`$ has measure at most $`C\alpha^{-p+qc_5-\varepsilon_I(q-1)}KE(F_{i,Ch_{i,I}})`$, and the sum over I is admissible by (8.1). For the other x the waves
```math
F:=\hat F_i^{st,\tau,I},\qquad G:=\hat F_k
```
satisfy, by (9.2) and c<sub>3</sub> < c<sub>5</sub>, with t = t(x),
```math
P_t|F|^2(x)\ge c\alpha^{2-c_5},\qquad P_t|G|^2(x)\ge c\alpha^{2-c_5}.\qquad(9.3)
```
F is (e<sub>j</sub>,2β)-light up to scale r<sub>+</sub> ≤ r<sub>0</sub>, and m(F), m(G) ≤ 2.

Let 𝗐, 𝗐′ run over the dyadic label cubes of side r<sub>0</sub>, let F<sub>𝗐</sub>, G<sub>𝗐′</sub> be the partial sums, and m<sub>𝗐</sub> = m(F<sub>𝗐</sub>), m<sub>𝗐′</sub> = m(G<sub>𝗐′</sub>). As t<sup>−1/2</sup> ≤ r<sub>0</sub>, Lemma 3.5 gives $`P_t|F|^2\le C\sum_{𝗐}J_t*|F_{𝗐}|^2`$, and similarly for G. We call 𝗐 *good for (x,t)* if
```math
J_t*|F_{𝗐}|^2(x)\ge c_7m_{𝗐}\alpha^{2-c_5},\qquadℳ|F_{𝗐}|^2(x)\le m_{𝗐}\alpha^{2+c_6},\qquad m_{𝗐}\ge\alpha^{-4}.
```
The windows which violate the first condition contribute at most 2c<sub>7</sub>α<sup>2−c<sub>5</sub></sup> to the sum. Those which violate the second one contribute at most
```math
V_{ex}(x)=\sum_{𝗐}ℳ|F_{𝗐}|^2(x)\,1\{ℳ|F_{𝗐}|^2(x)>m_{𝗐}\alpha^{2+c_6}\},\qquad\int V_{ex}\le\sum_{𝗐}(m_{𝗐}\alpha^{2+c_6})^{1-q}CKm_{𝗐}^{q-1}E(F_{𝗐}),
```
so $`|\{V_{ex}\ge c\alpha^{2-c_5}\}|\le C\alpha^{-2q+c_5-c_6(q-1)}KE`$. The windows with m<sub>𝗐</sub> < α<sup>−4</sup> satisfying the second condition contribute at most $`C\alpha^3\cdot\alpha^{-4}\alpha^{2+c_6}\le\alpha^{3/2}`$, because there are at most Cα<sup>3</sup> windows. So outside of a set of measure $`C\alpha^{-p+c_5-c_6(q-1)}KE`$ (which is admissible after summation over the
Cα<sup>ε<sub>I</sub></sup> blocks, by (8.1)) the good windows contribute at least cα<sup>2−c<sub>5</sub></sup>, and by the second condition their masses add up to at least cα<sup>−c<sub>5</sub>−c<sub>6</sub></sup>. The same holds for G. Consequently, up to admissible sets,
```math
1_{\{x\in𝒰_I:\,r(x)\in I\}}\le C\alpha^{2(c_5+c_6)}\sum_{𝗐,𝗐'}m_{𝗐}m_{𝗐'}1_{𝒴_{𝗐,𝗐'}},\qquad(9.4)
```
where 𝒴<sub>𝗐,𝗐′</sub> is the set of the x for which there is t ≥ r<sub>+</sub><sup>−2</sup> such that 𝗐 and 𝗐′ are good for (x,t) (with respect to F and G).

Let F′ = m<sub>𝗐</sub><sup>−1/2</sup> F<sub>𝗐</sub>, G′ = m<sub>𝗐′</sub><sup>−1/2</sup> G<sub>𝗐′</sub>, waves of mass 1, and x ∈ 𝒴<sub>𝗐,𝗐′</sub>. Let k<sub>1</sub> ∈ 𝐍 be minimal with $`2^{(H-3)k_1}\ge C_{11}\alpha^{c_5+c_6}`$. By (3.1) and (H1)
```math
c_7\alpha^{2-c_5}\le J_t*|F'|^2(x)\le C8^{k_1}P_{4^{k_1}t}|F'|^2(x)+C2^{-(H-3)k_1}\alpha^{2+c_6},
```
so for large C<sub>11</sub>, $`P_{4^{k_1}t}|F'|^2(x)\ge c8^{-k_1}\alpha^{2-c_5}\ge c\alpha^{2-c_5-3(c_5+c_6)/(H-3)}\ge\alpha^{2-2c_5}=:\lambda`$. The same holds for G′ with the same k<sub>1</sub>. F′ is (e<sub>j</sub>,β′)-light up to scale r<sub>+</sub> with $`\beta'=2\beta/m_{𝗐}\le2\alpha^{-c'-1}\le\alpha^{-c'}`$. By Proposition 5.1
```math
|𝒴_{𝗐,𝗐'}|\le C\alpha^{-p-c_b}(K+1)\Big(\frac{E(F_{𝗐})}{m_{𝗐}}+\frac{E(G_{𝗐'})}{m_{𝗐'}}\Big).
```
Insert this into (9.4) and use ∑m<sub>𝗐</sub> ≤ 2, ∑m<sub>𝗐′</sub> ≤ 2. For each block we get $`C\alpha^{-p-c_b+2(c_5+c_6)}(K+1)E`$, and after summation over the blocks, (8.1) yields $`|𝒰_I|\le C\alpha^{-p-c_1}(K+1)E`$.

### 9.3 Case II

Only finitely many radii t(x)<sup>1/2</sup> occur, and they are powers of 2. Choosing disjoint balls greedily, from the largest radius to the smallest, we find x<sub>l</sub> ∈ 𝒰<sub>II</sub> such that with t<sub>l</sub> = t(x<sub>l</sub>) the balls $`B_l=B(x_l,\sqrt{t_l})`$ are disjoint and 𝒰<sub>II</sub> ⊂ ⋃<sub>l</sub> 2B<sub>l</sub>. Let r<sub>l</sub> = t<sub>l</sub><sup>−1/2</sup> ∈ 𝒮, and let b = b(l) be the B-block of r<sub>l</sub>, with the smallest scale r<sub>−</sub> = r<sub>−</sub>(b) and the largest r<sub>+</sub>.

*Choice of functions.* For i ∈ {1,3} let w<sub>b</sub> = C<sub>12</sub>r<sub>−</sub><sup>2</sup> with C<sub>12</sub> ≥ max(8C<sub>8</sub>,64C<sub>w</sub>); as r<sub>−</sub> ≥ s/8, w<sub>b</sub> ≥ C<sub>w</sub> s<sup>2</sup>. The function G<sub>i</sub><sup>r<sub>l</sub></sup> of Section 8.4 belongs to Case 3 of Section 3.5 with w<sub>0</sub> = w<sub>b</sub>: the parts F<sub>i</sub><sup>st,τ,r<sub>l</sub></sup> are as in Case 1, and the c<sub>i,Q</sub> F<sub>i,Q</sub> as in Case 2, by Proposition 7.2(c) and 2κ ≤ μ/8. Let $`V_{b,i}=\sum_Q|(c_{i,Q}F_{i,Q})^\wedge[w_b]|^2`$. The labels on the spectrum of c<sub>i,Q</sub> F<sub>i,Q</sub> have distance ≤ ⅛r<sub>−</sub> from
ϰ<sub>Q</sub> ⊂ Q, and t<sub>l</sub><sup>−1/2</sup> = r<sub>l</sub> ≤ r<sub>+</sub>, the side of Q. So Lemma 3.5 and the definition of Case II give
```math
P_{t_l}|\hat G_i^{r_l}[w_b]|^2(x_l)\le C\big(J_{t_l}*V_{b,i}(x_l)+\alpha^{2-c_5}\big),\qquad\int V_{b,i}\le C\alpha^{-(1-c_{\rm cut})(p-2)}KE ,\qquad(9.5)
```
the last inequality by Proposition 7.2(b). Now define K<sub>i</sub> = K<sub>i,l</sub> by
```math
K_2^{-1}=\alpha^{-2}P_{t_l}|\hat F_2|^2(x_l),\qquad K_i^{-1}=\alpha^{-2}\min\Big(P_{t_l}|\hat F_i|^2(x_l),\ J_{t_l}*V_{b,i}(x_l)+\alpha^{2-c_5}\Big)\quad(i=1,3).
```
Let G̃<sub>2</sub> = F<sub>2</sub>, and for i ∈ {1,3} let G̃<sub>i</sub> = F<sub>i</sub> or G̃<sub>i</sub> = G<sub>i</sub><sup>r<sub>l</sub></sup>, according to which of the two terms in the minimum is smaller. We apply Lemma 6.1 to G̃<sub>1</sub>, G̃<sub>2</sub>, G̃<sub>3</sub> with t = t<sub>l</sub>, x = x<sub>l</sub>; the condition holds because $`w_b^2t_l=C_{12}^2r_-^4r_l^{-2}\le C`$ and s<sup>4</sup>t<sub>l</sub> ≤ 1. By Lemma 8.1, |G̃<sub>i</sub>| ≥ ½α<sup>1−c<sub>0</sub></sup> on 𝒰∖ℰ, so
```math
\frac{|2B_l\cap𝒰\setminusℰ|}{|B_l|}\,\alpha^{6a'(1-c_0)}\le CP_{t_l}\Big(\prod_i|\tilde G_i|^{2a'}\Big)(x_l)\le C\prod_i\big(\alpha^2K_i^{-1}\big)^{a'},
```
```math
|2B_l\cap𝒰\setminusℰ|\le C\alpha^{3c_0}(K_1K_2K_3)^{-a'}|B_l|.\qquad(9.6)
```

*Size of the K<sub>i</sub>.* As x<sub>l</sub> ∉ 𝒩<sub>0</sub>, K<sub>i</sub> ≥ cα<sup>−2c<sub>0</sub></sup> for i = 1, 2, 3. By (9.2), K<sub>2</sub> ≤ 8α<sup>c<sub>3</sub></sup> and K<sub>1</sub>, K<sub>3</sub> ≤ α<sup>c<sub>5</sub></sup>. By (9.1), K<sub>i</sub> > α<sup>c<sub>3</sub></sup> for at least one i. So there are at most C log<sup>3</sup> α dyadic classes for (K<sub>1</sub>,K<sub>2</sub>,K<sub>3</sub>). We subdivide each class according to the validity of the inequalities K<sub>2</sub> ≥ α<sup>c<sub>4</sub></sup>, K<sub>1</sub> < ½α<sup>c<sub>5</sub></sup>, K<sub>3</sub> < ½α<sup>c<sub>5</sub></sup>, K<sub>1</sub> > α<sup>c<sub>3</sub></sup>, K<sub>3</sub> > α<sup>c<sub>3</sub></sup>, K<sub>1</sub> ≤ K<sub>3</sub>, and consider the l in one class. For these

* (C1) $`\sum|B_l|\le C\alpha^{-p+qc_3}KE`$;
* (C2) $`\sum|B_l|\le CK_2^q\alpha^{-p}KE`$;
* (C3) $`\sum|B_l|\le CK_i\alpha^{-p+c_{\rm cut}(p-2)+2\varepsilon_B}KE`$ if i ∈ {1,3} and K<sub>i</sub> < ½α<sup>c<sub>5</sub></sup> in this class.

(C1) and (C2): by (H2), $`ℳ|\hat F_2|^2\ge cP_{t_l}|\hat F_2|^2(x_l)`$ on B<sub>l</sub>; use (9.2) resp. the definition of K<sub>2</sub>, and ∫(ℳ|F̂<sub>2</sub>|<sup>2</sup>)<sup>q</sup> ≤ CKE. (C3): K<sub>i</sub><sup>−1</sup> > 2α<sup>−c<sub>5</sub></sup> implies $`J_{t_l}*V_{b,i}(x_l)\ge\frac12\alpha^2K_i^{-1}`$, hence ℳV<sub>b,i</sub> ≥ cα<sup>2</sup>K<sub>i</sub><sup>−1</sup> on B<sub>l</sub>. For each block b the weak type
(1,1) inequality and (9.5) bound the sum over the l with b(l) = b by $`CK_i\alpha^{-2-(1-c_{\rm cut})(p-2)}KE=CK_i\alpha^{-p+c_{\rm cut}(p-2)}KE`$. There are at most Cα<sup>ε<sub>B</sub></sup> log α blocks.

*Conclusion.* Let S<sub>cl</sub> be the sum of $`\alpha^{3c_0}(K_1K_2K_3)^{-a'}|B_l|`$ over one class.

(A1) K<sub>2</sub> ≥ α<sup>c<sub>4</sub></sup> and $`\min(K_1,K_3)<\frac12\alpha^{c_5}`$. Let K<sub>i</sub>, i ∈ {1,3}, be the smaller one of K<sub>1</sub>, K<sub>3</sub>. By (C3) and $`(K_1K_3)^{-a'}K_i\le K_i^{1-2a'}\le\alpha^{c_5(1-2a')}`$,
```math
S_{cl}\le C\alpha^{-p+3c_0+c_5(1-2a')-a'c_4+c_{\rm cut}(p-2)+2\varepsilon_B}KE .
```
(A2) K<sub>2</sub> ≥ α<sup>c<sub>4</sub></sup> and K<sub>1</sub>, K<sub>3</sub> ≥ ½α<sup>c<sub>5</sub></sup>. By (C1), $`S_{cl}\le C\alpha^{-p+3c_0-2a'c_5+qc_3}KE`$.

(B) K<sub>2</sub> < α<sup>c<sub>4</sub></sup>. Then one of K<sub>1</sub>, K<sub>3</sub> is > α<sup>c<sub>3</sub></sup>, and by (C2), $`S_{cl}\le C\alpha^{-p+3c_0-a'c_3+2a'c_0+qc_4}KE`$.

By (8.3) each of the exponents is ≤ −p−2c<sub>1</sub>. With (9.6) and Lemma 8.1, $`|𝒰_{II}|\le|ℰ|+\sum_l|2B_l\cap𝒰\setminusℰ|\le C\alpha^{-p-c_1}KE`$. Together with 𝒩<sub>0</sub> and Case I this proves Theorem 9.1. □

## 10. Conclusion

*Proof of Theorem 2.5.* Let F<sub>1</sub>, F<sub>2</sub>, F<sub>3</sub> be a special system with m(F<sub>i</sub>) ≤ 1, E = ∑E(F<sub>i</sub>). Let a<sub>+</sub>(x) = max<sub>i</sub> |F<sub>i</sub>(x)|, a<sub>−</sub>(x) = min<sub>i</sub> |F<sub>i</sub>(x)| and let A<sub>0</sub>′ ≥ α<sub>0</sub> be a parameter.

* Where a<sub>+</sub> ≤ A<sub>0</sub>′: $`\prod|F_i|^{p/3}\le a_+^p\le A_0'^{\,p-2}\sum|F_i|^2`$. The integral is at most A<sub>0</sub>′<sup>p−2</sup> E.
* Where a<sub>+</sub> > A<sub>0</sub>′ and a<sub>−</sub> ≤ a<sub>+</sub><sup>1−c<sub>0</sub></sup>: $`\prod|F_i|^{p/3}\le a_-^{p/3}a_+^{2p/3}\le a_+^{p-pc_0/3}\le A_0'^{-pc_0/3}\sum|F_i|^p`$. By (2.3) the integral is at most A<sub>0</sub>′<sup>−pc<sub>0</sub>/3</sup> KE.
* Where a<sub>+</sub> > A<sub>0</sub>′ and a<sub>−</sub> > a<sub>+</sub><sup>1−c<sub>0</sub></sup>: let α = 2<sup>ν</sup> A<sub>0</sub>′, ν = 0, 1, … with α < a<sub>+</sub> ≤ 2α. Then x is in the set of Theorem 9.1, and the integral is at most $`\sum_\alpha(2\alpha)^pC\alpha^{-p-c_1}(K+1)E\le CA_0'^{-c_1}(K+1)E`$.

So $`M^\sharp\le A_0'^{\,p-2}+C A_0'^{-c_1}+CA_0'^{-c_1}K`$ (as c<sub>1</sub> ≤ pc<sub>0</sub>/3), and given τ we choose A<sub>0</sub>′ so large that the last coefficient is ≤ τ. □

With Proposition 2.4 and Lemma 2.1 this proves Theorem 1.

## 11. What this does and does not settle

**Settled, if the proof is correct.** For n = 3 the ℓ<sup>2</sup> decoupling inequality (3) of Bourgain and Demeter (arXiv:1403.5335v3) for the paraboloid holds without the factor δ<sup>−ε</sup> for every $`2\le p<4=\frac{2(n+1)}{n-1}`$. This is the full open range below the critical exponent in 𝐑<sup>3</sup>. The
theorem holds for all ρ-separated sets of caps and for functions with values in a Hilbert space (the constant K(ρ) is defined for these).

**Not settled.**

* *The critical exponent and beyond.* At p = 4 a constant is false; by Lai and Xu (arXiv:2612.26385v1, Theorem 1.1) the sharp loss is of order (1 + log δ<sup>−1</sup>)<sup>1/4</sup>. Nothing is said here about p > 4.
* *The size of the constant.* C(p,L,A<sub>0</sub>) is not explicit (Lemma B.4 is proved by compactness), and the proof gives no information on its growth as p → 4. It must tend to infinity.
* *Dimensions n ≥ 4.* The proof does not cover them. In the recursion for general n (note, Proposition 2.4) rank r is reduced to rank r+1 under the condition $`(r-1)\frac pr<2`$. For r = n−1 this is $`p<\frac{2(n-1)}{n-2}`$, and for n ≥ 4 this number is smaller than the critical exponent $`\frac{2(n+1)}{n-1}`$. For n = 3 it is equal to 4, which is
  the reason why the ranks 1 and 2 cause no difficulty here. For n ≥ 4 even a complete analogue of Theorem 2.5 would therefore give at most the range $`p<\frac{2(n-1)}{n-2}`$.
* *Other surfaces.* The exact quadratic identities (2.2) are used everywhere. Perturbations of the paraboloid, or hyperbolic paraboloids, are not treated.

**Dependence on other work.** The proof is self-contained apart from standard facts (Hausdorff-Young and Plancherel, Vitali's covering lemma, maximal theorems, interpolation, interior estimates for the heat equation). In particular the note and the paper of Lai and Xu are not used as black boxes: Appendix B contains the ranks 1 and 2 of the recursion for n = 3, and
Appendix A the L<sup>4</sup> theorem. Both appendices follow the sources closely.

### What is new and what is due to others

*Due to others.* The restricted inequality with masses and energies, the reduction Lemma 2.1, the recursion over the rank and all of Appendix B: the project's note, which adapts Z. Wang, *Hexagon* 2612.09439v2, and Kailong Yang, arXiv:2612.31158v1 (these treat the tori), with the corrections of the referee report `AUDIT_OF_NOTE.md`. The L<sup>4</sup> theorem of Appendix A and its
proof by a maximum principle on the simplex: Lai and Xu, arXiv:2612.26385v1. The idea that below the critical exponent one may stop at each point at a scale where the averages of the square function drop, remove the pieces which are too large there ("pruning"), and use the critical estimate only for the rest: Guth, Maldague and Wang; in the loss-free setting X. Du,
arXiv:2612.14426v1, for the parabola. All December 2026 sources are preprints without peer review.

*New here, as far as I know.* (i) Theorem 2.5, the top rank inequality for n = 3 in the whole range p < 4; the note had it for p < 3+ε. (ii) The observation that the systems of rank 3 produced by the recursion are degenerate in a useful way: the labels of each family lie in a plane, and for two of the three families they are determined by the two other coordinates
(Definition 2.3, Lemma 2.6). (iii) The estimate for light waves with a power gain (Lemma 4.1). (iv) The estimate for two waves with labels in small cubes (Proposition 5.1), with the anisotropic heat flow and the hitting lemma, Lemma 3.2. (v) The classification of the caps by heavy slabs, and the two kinds of blocks of scales, which avoid any sum over all scales (Section 8). (vi) The pointwise
trilinear inequality at one scale, Lemma 6.1, applied to pruned functions (Section 9.3).

### Why no scale is lost

For the reader who looks for the hidden logarithm: scales are summed only (a) in Lemma 4.1 and in Appendix B, where the tree lemma (Lemma 4.2) makes the sums over all scales convergent by mass and energy; (b) in the integrals ∫∫(…)dx dt in Lemma 3.1, 5.3, which are bounded by ∫S<sub>0</sub><sup>q</sup>; (c) over at most Cα<sup>ε<sub>I</sub></sup> or Cα<sup>ε<sub>B</sub></sup> log α
blocks of scales in Sections 8 and 9, where the number of blocks is controlled by the mass, not by the number of scales, and is compensated by a power of the level α; and (d) over dyadic levels α, where Theorem 9.1 gives α<sup>−c<sub>1</sub></sup>. The stopping time t(x) in Section 9.1 depends on the point; the sum over its values is controlled by disjoint balls.

## Appendix A. Proof of Theorem 7.1

The theorem and the idea of its proof are due to Lai and Xu (arXiv:2612.26385v1, Theorem 1.2 and Sections 2-4; read in the TeX source of 16 December 2026). They work with finite Gram matrices; the version below uses the integrals directly. C denotes absolute constants in this appendix, A, M stand for A<sub>1</sub>, M<sub>1</sub>.

For b ∈ 𝐑<sup>2</sup> let $`𝒞(b)=\{(\xi,\eta):|\xi-b|\le\frac A2,\ |\eta-|\xi|^2|\le\frac A2\}`$.

**A.1 Reductions.** *Hilbert space values.* Let ℋ be finite-dimensional (the general case follows by projecting to finitely many coordinates and passing to the limit) with orthonormal basis (e<sub>m</sub>), and let γ<sub>m</sub> be independent complex Gaussian variables with 𝐄|γ<sub>m</sub>|<sup>2</sup> = 1. For v ∈ ℋ, $`𝐄|\sum\gamma_m\langle v,e_m\rangle|^4=2|v|^4`$. Let
$`g_\iota^\gamma=\sum_m\gamma_m\langle g_\iota,e_m\rangle`$. If the theorem holds for scalar functions, then
```math
2\Big\|\sum_\iota g_\iota\Big\|_4^4=𝐄\Big\|\sum_\iota g_\iota^\gamma\Big\|_4^4\le C_*\,𝐄\Big(\sum_\iota\|g_\iota^\gamma\|_4^2\Big)^2\le C_*\Big(\sum_\iota\big(𝐄\|g_\iota^\gamma\|_4^4\big)^{1/2}\Big)^2=2C_*\Big(\sum_\iota\|g_\iota\|_4^2\Big)^2
```
by Minkowski's inequality in L<sup>2</sup>(d𝐏). *Schwartz functions.* A scalar g<sub>ι</sub> ∈ L<sup>4</sup> with bounded spectrum is bounded with all derivatives. Multiply all g<sub>ι</sub> with η(x/n), where η̂ ∈ C<sub>c</sub><sup>∞</sup>, η(0) = 1 = ‖η‖<sub>∞</sub>. The products are Schwartz functions, converge in L<sup>4</sup>, have no larger norms, and for large n their spectra lie in the sets 𝒞(b<sub>ι</sub>) with
2A in place of A; discs of radius 128A contain at most CM of the points. So let the g<sub>ι</sub> be scalar Schwartz functions, and g<sub>ι</sub> ≠ 0.

From now on the letters A, M stand for 2A<sub>1</sub> and CM<sub>1</sub>.

**A.2 A functional on the simplex.** Let I = {1,…,N}. By homogeneity, and writing g<sub>ι</sub> as $`\sqrt{q_\iota}`$ times a function of norm 1, q<sub>ι</sub> = ‖g<sub>ι</sub>‖<sub>4</sub><sup>2</sup>, we may assume that ∑<sub>ι</sub> ‖g<sub>ι</sub>‖<sub>4</sub><sup>2</sup> = 1, and we have to show the following for functions with ‖g<sub>ι</sub>‖<sub>4</sub> = 1 (these are now called g<sub>ι</sub>):
F(q) ≤ CA<sup>3</sup>M<sup>2</sup>(1 + log N) for all q in the simplex Δ = {q<sub>ι</sub> ≥ 0, ∑q<sub>ι</sub> = 1}, where
```math
F(q)=\Big\|\sum_\iota\sqrt{q_\iota}\,g_\iota\Big\|_4^4=\sum_{i,j,k,l}w_{ijkl}G_{ijkl},\qquad w_{ijkl}=\sqrt{q_iq_jq_kq_l},\quad G_{ijkl}=\mathrm{Re}\int g_i\bar g_j\bar g_kg_l\,dx .
```
For q ∈ Δ let $`x_i=b_i-\sum_jq_jb_j\in𝐑^2`$, V(q) = ∑q<sub>i</sub>|x<sub>i</sub>|<sup>2</sup>, $`𝖧(q)=-\sum q_i\log q_i\in[0,\log N]`$. For a function Φ on Δ let
```math
𝖣\Phi(q)=\sum_{\nu=1,2}\frac{d^2}{ds^2}\Big|_{s=0}\Phi\big((q_i(1+sx_{i,\nu}))_i\big),\qquad x_i=(x_{i,1},x_{i,2}).
```
The curves stay in Δ for small |s|, because ∑q<sub>i</sub> x<sub>i</sub> = 0, and coordinates q<sub>i</sub> = 0 remain 0, so F and 𝖧 are smooth along them. One computes 𝖣𝖧 = −V.

**Lemma A.1.** If F ≤ U<sub>0</sub>(1+V) and 𝖣F ≥ −U<sub>0</sub>(1+V) on Δ with a constant U<sub>0</sub>, then F ≤ 2U<sub>0</sub>(1+𝖧) ≤ 2U<sub>0</sub>(1 + log N).

*Proof.* Let q be a maximum point of Φ = F−2U<sub>0</sub>𝖧 on Δ. Then $`0\ge𝖣\Phi=𝖣F+2U_0V\ge U_0(V-1)`$, so V ≤ 1 and Φ(q) ≤ F(q) ≤ 2U<sub>0</sub>. □

We verify the two hypotheses with U<sub>0</sub> = CA<sup>3</sup>M<sup>2</sup>.

**A.3 The second derivative.** With w = w<sub>ijkl</sub>,
```math
𝖣w=w\Big[\tfrac14|x_i+x_j+x_k+x_l|^2-\tfrac12(|x_i|^2+|x_j|^2+|x_k|^2+|x_l|^2)\Big]=w\Big[x_i\cdot x_l+x_j\cdot x_k-\tfrac14|b_i-b_j-b_k+b_l|^2\Big].
```
Let u<sub>ij</sub> = (g<sub>i</sub> ḡ<sub>j</sub>)<sup>∧</sup>. By Plancherel's theorem
```math
G_{ijkl}=\mathrm{Re}\int u_{ij}\bar u_{kl}\,dz=\mathrm{Re}\int u_{ik}\bar u_{jl}\,dz,\qquad\int|u_{ij}u_{kl}|\,dz\le\|g_ig_j\|_2\|g_kg_l\|_2\le1,\qquad\text{(A.1)}
```
and G<sub>ijkl</sub> = G<sub>jilk</sub> (complex conjugation). Therefore
```math
𝖣F=2\sum wG_{ijkl}\,x_i\cdot x_l-\tfrac14\sum wG_{ijkl}|b_i-b_j-b_k+b_l|^2 .
```
Let h = h(z) ∈ 𝐑<sup>2</sup> be the horizontal part of z = (h,·) ∈ 𝐑<sup>3</sup>. For h ≠ 0 let n<sub>h</sub> be a unit vector orthogonal to h, and S<sub>h</sub> = 1 − 2n<sub>h</sub> n<sub>h</sub><sup>T</sup>, the reflection which fixes h (for h = 0 take n<sub>h</sub> = (0,1)). Then $`x_i\cdot x_l=x_i\cdot S_hx_l+2(n_h\cdot x_i)(n_h\cdot x_l)`$. Insert this into the first sum, once with each of the two
representations in (A.1). (The second one arises from the first by exchanging the names j, k.) With
```math
T_{ijkl}=\mathrm{Re}\int u_{ij}\bar u_{kl}\;x_i\cdot S_{h(z)}x_l\,dz,\quad𝒰(z)=\sum_{i,j}\sqrt{q_iq_j}\,(n_h\cdot x_i)u_{ij}(z),\quad𝒲(z)=\sum_{i,j}\sqrt{q_iq_j}\,(n_h\cdot x_j)u_{ij}(z)
```
we get
```math
2\sum wG_{ijkl}x_i\cdot x_l=\sum w\,(T_{ijkl}+T_{ikjl})+4\,\mathrm{Re}\int𝒰\bar{𝒲}\,dz,\qquad4\,\mathrm{Re}\,𝒰\bar{𝒲}=|𝒰+𝒲|^2-|𝒰-𝒲|^2 .\qquad\text{(A.2)}
```

**A.4 Geometry.** Let 𝒢 be the set of the (i,j,k,l) for which there are ζ<sub>a</sub> = (ξ<sub>a</sub>,η<sub>a</sub>) ∈ 𝒞(b<sub>a</sub>), a = i, j, k, l, with ζ<sub>i</sub>−ζ<sub>j</sub>−ζ<sub>k</sub>+ζ<sub>l</sub> = 0. It is invariant under $`j\leftrightarrow k`$ and under $`(i,j)\leftrightarrow(k,l)`$. For such points put h = ξ<sub>i</sub>−ξ<sub>j</sub> = ξ<sub>k</sub>−ξ<sub>l</sub>, v = ξ<sub>i</sub>−ξ<sub>k</sub> = ξ<sub>j</sub>−ξ<sub>l</sub>. The last coordinates give
$`|\,|\xi_i|^2-|\xi_j|^2-|\xi_k|^2+|\xi_l|^2|\le2A`$, and the left side is 2|h·v|. So with
```math
d=b_i-b_j,\quad d'=b_k-b_l,\quad e=b_i-b_k,\quad e'=b_j-b_l
```
```math
|h-d|,\ |h-d'|,\ |v-e|,\ |v-e'|\le A,\qquad|h\cdot v|\le A,\qquad|d-d'|=|e-e'|\le2A.\qquad\text{(A.3)}
```
If z ∈ supp u<sub>ij</sub>∩supp u<sub>kl</sub>, then z = ζ<sub>i</sub>−ζ<sub>j</sub> = ζ<sub>k</sub>−ζ<sub>l</sub> with such points, and h(z) = h; if z ∈ supp u<sub>ik</sub>∩supp u<sub>jl</sub>, then h(z) = v for such points. So for (i,j,k,l) ∉ 𝒢 the numbers $`G_{ijkl},T_{ijkl},T_{ikjl}`$ vanish.

*The last term of (A.2).* $`𝒰-𝒲=\sum\sqrt{q_iq_j}\,(n_h\cdot d)\,u_{ij}`$ and |n<sub>h</sub>·d| = |n<sub>h</sub>·(d−h)| ≤ A on supp u<sub>ij</sub>. Hence $`\int|𝒰-𝒲|^2=\sum w\,\mathrm{Re}\int u_{ij}\bar u_{kl}(n_h\cdot d)(n_h\cdot d')\le A^2\sum_{𝒢}w`$. Also ¼|d−d′|<sup>2</sup> ≤ A<sup>2</sup> on 𝒢. So
```math
𝖣F\ge-\sum_{𝒢}w\,|T_{ijkl}+T_{ikjl}|-2A^2\sum_{𝒢}w,\qquad F\le\sum_{𝒢}w.\qquad\text{(A.4)}
```

**Lemma A.2.** Let (i,j,k,l) ∈ 𝒢 and $`\max(|d|,|d'|)\ge\max(|e|,|e'|)=:r`$, D = |d|. Then
```math
|T_{ijkl}+T_{ikjl}|\le CA\Big(1_{\{r\le4A\}}+\frac1{1+D}\Big)|x_i||x_l| .
```

*Proof.* By (A.1), $`|T_{ijkl}|,|T_{ikjl}|\le|x_i||x_l|`$, which settles the case r ≤ 4A. Let r > 4A. Then max(|d|,|d′|) > 4A, so D > 2A, and all the vectors h, v in (A.3) satisfy |h| ≥ D−A ≥ D/2, |v| ≥ r−A ≥ 3A. For non-zero h, h′, v ∈ 𝐑<sup>2</sup>
```math
\|S_h-S_{h'}\|\le\frac{2|h-h'|}{|h'|},\qquad\|S_h+S_v\|=\frac{2|h\cdot v|}{|h||v|}.\qquad\text{(A.5)}
```
(Let ϕ be the angle between the two vectors. S<sub>h</sub> is the reflection in the line 𝐑h; S<sub>h</sub>−S<sub>h′</sub> has norm 2|sin ϕ|, and the distance of h′ to 𝐑h is |h′||sin ϕ| ≤ |h−h′|. S<sub>h</sub>+S<sub>v</sub> has norm 2|cos ϕ|.) Since the two integrals in (A.1) are equal,
```math
T_{ijkl}+T_{ikjl}=\mathrm{Re}\int u_{ij}\bar u_{kl}\,x_i\cdot(S_{h(z)}-S_d)x_l\,dz+\mathrm{Re}\int u_{ik}\bar u_{jl}\,x_i\cdot(S_{h(z)}+S_d)x_l\,dz .
```
In the first integral |h(z)−d| ≤ A, so ‖S<sub>h(z)</sub>−S<sub>d</sub>‖ ≤ 2A/D. In the second one h(z) = v, where v belongs to a quadruple of points with the vector h as in (A.3), and $`\|S_v+S_d\|\le\|S_v+S_h\|+\|S_h-S_d\|\le\frac{2A}{|h||v|}+\frac{2A}D\le\frac{CA}D`$. □

**A.5 Counting.** For fixed i, j, with D = |b<sub>i</sub>−b<sub>j</sub>|, let 𝒢<sub>ij</sub> be the set of the (k,l) with (i,j,k,l) ∈ 𝒢 and max(|d|,|d′|) ≥ max(|e|,|e′|). Then
```math
\#𝒢_{ij}\le CM^2(1+D),\qquad\sum_{(k,l)\in𝒢_{ij}}\Big(1_{\{r\le4A\}}+\frac1{1+D}\Big)\le CM^2 .\qquad\text{(A.6)}
```
Given k, b<sub>l</sub> lies in the disc of radius 2A around b<sub>k</sub>−d, so there are at most M possible l. We have |e| ≤ D+2A. If D ≤ 10A, b<sub>k</sub> is in a disc of radius 12A around b<sub>i</sub> and there are at most M possible k. If D > 10A, then by (A.3) $`|d\cdot e|\le|h\cdot v|+|d-h||e|+|h||e-v|\le A(1+|e|+D+A)\le CAD`$, so e lies in a rectangle with sides CA
and CD, which is covered by CD/A discs of radius 64A. This gives the first bound, and the second one follows, because for r ≤ 4A there are at most M possible k.

By the symmetry $`j\leftrightarrow k`$ (which exchanges d, d′ and e, e′) the sums in (A.4) are at most twice the sums over (i,j,k,l) with (k,l) ∈ 𝒢<sub>ij</sub>. By $`2\sqrt{q_iq_jq_kq_l}\le q_iq_j+q_kq_l`$, the symmetry $`(i,j)\leftrightarrow(k,l)`$ (which changes D = |d| into |d′|; since |d−d′| ≤ 2A this changes 1+D at most by a factor 3A) and (A.6)
```math
\sum_{𝒢}w\le CM^2A\sum_{i,j}q_iq_j(1+|b_i-b_j|)\le CM^2A\Big(2+\sum_{i,j}q_iq_j|b_i-b_j|^2\Big)=CM^2A(2+2V).
```
In the same way, with $`2\sqrt{q_iq_jq_kq_l}|x_i||x_l|\le q_iq_j|x_i|^2+q_kq_l|x_l|^2`$, Lemma A.2 and (A.6),
```math
\sum_{𝒢}w|T_{ijkl}+T_{ikjl}|\le CA^2M^2\sum_{i,j}q_iq_j(|x_i|^2+|x_j|^2)=2CA^2M^2V .
```
So F ≤ CA<sup>3</sup>M<sup>2</sup>(1+V) and 𝖣F ≥ −CA<sup>3</sup>M<sup>2</sup>(1+V), and Lemma A.1 gives Theorem 7.1 with the constant CA<sup>3</sup>M<sup>2</sup>. □

## Appendix B. Ranks one and two: proof of Proposition 2.4

This appendix is the recursion of the note (its Sections 3-7) for n = 3 and the ranks 1 and 2, with the corrections of the audit, and with the additional information on the matrices which we need. The method (energy inequality, detection, mass layers, raising the rank) is due to Z. Wang (Hexagon 2612.09439v2)
and Kailong Yang (arXiv:2612.31158v1), the adaptation to 𝐑<sup>n</sup>, with sup-norm masses, to the note. In this appendix C, c > 0 denote constants which depend on p only, unless something else is said; in particular they do not depend on the tolerances κ<sub>r</sub>, ε<sub>r</sub>, λ<sub>r</sub>, which are chosen at the end in terms of such constants.

### B.1 Systems of rank one and two

Let r ∈ {1,2}. A *system of rank r* with tolerances (κ<sub>r</sub>,ε<sub>r</sub>,λ<sub>r</sub>) consists of waves F<sub>1</sub>, …, F<sub>r</sub>, F<sub>i</sub> of index i and with C<sub>i</sub> = 1, with common Θ, s ≤ κ<sub>r</sub> and B, which satisfy (W1), (W2) with these tolerances and (S2) (for i ≤ r, with common D<sub>0</sub> and T) with a real 3×2 matrix ℒ such that B = ℒℒ<sup>T</sup>, and

* for r = 1: the rows of ℒ are 0, (1,0), (0,1), so B = diag(0,1,1), and the first component of g<sub>\*1</sub> is 0 (so the first component of g<sup>ω</sup>(z) and of all labels is 0);
* for r = 2: the rows of ℒ are $`-b^{1/2}\hat e,\ b^{1/2}\hat e,\ \hat e^\perp`$, where ê ∈ 𝐑<sup>2</sup> is a unit vector, ê<sup>⊥</sup> a unit vector orthogonal to ê, and b<sub>1</sub> ≤ b ≤ b<sub>2</sub>. So $`B=\begin{pmatrix}b&-b&0\\-b&b&0\\0&0&1\end{pmatrix}`$.

M<sub>r</sub> is the supremum of $`\int\prod_{i\le r}|F_i|^{p/r}dx\big/\sum_{i\le r}E(F_i)`$ over these systems with m(F<sub>i</sub>) ≤ 1. We write V = span(e<sub>2</sub>,e<sub>3</sub>) for r = 1, V = span(e<sub>3</sub>) for r = 2, and D<sub>V</sub> for the V-part of a vector. On V the form B is the identity. By Hölder's inequality and (2.3) M<sub>r</sub> ≤ K < ∞.

**Lemma B.1.** There is C<sub>0</sub>, depending on p only, such that K ≤ C<sub>0</sub>M<sub>1</sub> if $`\Lambda\ge\Lambda_0(L,A_0,\kappa_1,\varepsilon_1,\lambda_1)`$ and Λρ ≤ 1.

*Proof.* Let F = ∑f<sub>c</sub> be as in (2.1). Let A = A(L,A<sub>0</sub>,κ<sub>1</sub>) be large, z = (−η/A<sup>2</sup>,ξ/A), C<sub>1</sub> = 1, γ = 0, c = 0. Then w(z) = (|ξ|<sup>2</sup>−η)/A<sup>2</sup>, g(z) = (0,ξ/A), so (S2) holds with D<sub>0</sub> = A, g<sub>\*1</sub> = 0. Let s = Λρ/(2A) and g<sub>c</sub> = (0,c/A). If Λ is large, |w| ≤ A<sub>0</sub>ρ<sup>2</sup>/A<sup>2</sup> ≤ ε<sub>1</sub>s<sup>2</sup>, |g−g<sub>c</sub>| ≤ Lρ/A ≤ λ<sub>1</sub>s and
$`|z-z'|\ge(|c-c'|-2L\rho)/A\ge s|c-c'|/(\Lambda\rho)`$. In the coordinates u = (ξ−c)/ρ, $`\tau_0=(\eta-|c|^2-2c\cdot(\xi-c))/\rho^2`$ we have $`w/(\varepsilon_1s^2)=4(|u|^2-\tau_0)/(\varepsilon_1\Lambda^2)`$, and the cap is contained in the box |u| ≤ L, |τ<sub>0</sub>| ≤ L<sup>2</sup>+A<sub>0</sub>. Take a smooth cutoff which is 1 on this box and is a fixed function of u/L and
τ<sub>0</sub>/(L<sup>2</sup>+A<sub>0</sub>). If Λ<sup>2</sup> ≥ 4(L<sup>2</sup>+A<sub>0</sub>)/ε<sub>1</sub>, then the symbol e(vw/(ε<sub>1</sub>s<sup>2</sup>)) times this cutoff, as a function of u/L and τ<sub>0</sub>/(L<sup>2</sup>+A<sub>0</sub>), has derivatives of order ≤ 4 bounded by C(1+|v|)<sup>4</sup>. So its kernel has L<sup>1</sup> norm ≤ C(1+|v|)<sup>4</sup> with an absolute constant, and ‖f<sub>c</sub>‖<sub>\*</sub> ≤ C‖f<sub>c</sub>‖<sub>∞</sub>. □

**Proposition B.2.** The constants C<sub>τ</sub> depend on τ, p and on all the parameters named.

(a) There is c(p) > 0 with the following property. Let b<sub>2</sub> ∈ (0,1] and b<sub>1</sub> = c(p)b<sub>2</sub>. For all κ<sub>2</sub>, ε<sub>2</sub>, λ<sub>2</sub> ∈ (0,1] there are κ<sub>1</sub>, ε<sub>1</sub>, λ<sub>1</sub> such that M<sub>1</sub> ≤ C<sub>τ</sub> + τK + C<sub>τ</sub> M<sub>2</sub> for all τ ∈ (0,1], where M<sub>2</sub> belongs to (κ<sub>2</sub>,ε<sub>2</sub>,λ<sub>2</sub>,b<sub>1</sub>,b<sub>2</sub>).

(b) There is b<sub>2</sub><sup>0</sup> > 0 depending on p only, for b<sub>1</sub> ≤ b<sub>2</sub> ≤ b<sub>2</sub><sup>0</sup> there is b<sub>\*</sub> depending on p, b<sub>1</sub>, and for κ ∈ (0,1] there is σ = σ(p,b<sub>1</sub>,κ), such that for all ε, λ ∈ (0,1] there are κ<sub>2</sub>, ε<sub>2</sub>, λ<sub>2</sub> with M<sub>2</sub> ≤ C<sub>τ</sub> + τK + C<sub>τ</sub> M<sup>♯</sup> for all τ ∈ (0,1], where M<sup>♯</sup> belongs to
(κ,ε,λ,b<sub>\*</sub>,σ).

*Proof of Proposition 2.4.* Fix b<sub>2</sub> = b<sub>2</sub><sup>0</sup> and b<sub>1</sub> = c(p)b<sub>2</sub>; this gives b<sub>\*</sub>. Given κ, ε, λ, take the tolerances of rank 2 from (b), those of rank 1 from (a), and Λ<sub>0</sub> from Lemma B.1. Combine the three inequalities with suitable values of τ. □

In B.2-B.6 we fix r ∈ {1,2} and a system of rank r with m(F<sub>i</sub>) ≤ 1, E = ∑E(F<sub>i</sub>), a = q/r. Since q < 2,
```math
(r-1)a<1.\qquad\text{(B.1)}
```

### B.2 The energy inequality

Let μ ∈ (0,1) be small, depending on p, and κ<sub>r</sub> ≤ c<sub>1</sub>μ with c<sub>1</sub> from Section 4.1. Let U<sub>i</sub> = U(F<sub>i</sub>; 0,μ) be the enriched waves of Section 4.1, u<sub>i</sub> = |U<sub>i</sub>|<sup>2</sup>. So |F<sub>i</sub>|<sup>2</sup> ≤ Cu<sub>i</sub>, m(U<sub>i</sub>) ≤ C, E(U<sub>i</sub>) ≤ CE(F<sub>i</sub>), and by (4.2)
```math
\partial_iu_i=\mu\sum_\ell\partial_\ell H_{i\ell}+s^2J_i,\qquad|H_{i\ell}|\le2u_i,\ |J_i|\le Cu_i.\qquad\text{(B.2)}
```
Let f<sub>i</sub> = P<sub>t</sub> u<sub>i</sub> > 0, h<sub>iℓ</sub> = P<sub>t</sub> H<sub>iℓ</sub>, Φ = ∏<sub>i</sub> f<sub>i</sub><sup>a</sup>, S = ∑<sub>i</sub> f<sub>i</sub>, $`D=\big(t\sum_i|\nabla\log f_i|^2\big)^{1/2}`$ and $`ℰ=\int_0^\infty\int\Phi D^2dx\frac{dt}t`$. Lemma 3.1 holds for r functions instead of two. For 0 < γ < min(a,1), Φ ≤ S<sup>q</sup>(f<sub>i</sub>/S)<sup>γ</sup> for each i, so ℰ ≤ CKE < ∞. More precisely, if f<sub>l</sub> < νS for some l, then Φ ≤ ν<sup>a−γ</sup> S<sup>q</sup>(f<sub>i</sub>/S)<sup>γ</sup> for *each* i
(for i = l from Φ ≤ S<sup>q</sup>(f<sub>l</sub>/S)<sup>a</sup>, for i ≠ l from Φ ≤ S<sup>q</sup>(f<sub>l</sub>/S)<sup>a</sup>(f<sub>i</sub>/S)<sup>a</sup>), and so
```math
\iint_{\{\min_lf_l<\nu S\}}\Phi D^2dx\frac{dt}t\le C\nu^{a-\gamma}KE.\qquad\text{(B.3)}
```
Let 0 < ϑ ≤ 1, t<sub>\*</sub> = ϑs<sup>−2</sup>. As in Lemma 3.6(b), whose proof uses only (W3), ‖S(t<sub>\*</sub>)‖<sub>∞</sub> ≤ C<sub>ϑ</sub>. So ∫S(t<sub>\*</sub>)<sup>q</sup> ≤ C<sub>ϑ</sub> E, and by Lemma 3.1 with t<sub>\*</sub> as initial time the part t ≥ t<sub>\*</sub> of ℰ is ≤ C<sub>ϑ</sub> E.

**Lemma B.3.** If μ is small, there are c<sub>1</sub>′, c<sub>2</sub> > 0 and C, depending on p only, such that
```math
\int\Phi(0)dx+c_2ℰ\le C_\vartheta E+C\vartheta KE+C\sum_{e_j\in V}\iint_{ℬ_j,\,t\le t_*}\Phi D^2dx\frac{dt}t,\qquadℬ_j=\{\sqrt t\,|\partial_j\log f_i|\ge c_1'D\ \text{for all }i\le r\}.
```

*Proof.* Let φ<sub>iℓ</sub> = h<sub>iℓ</sub>/f<sub>i</sub> and $`\Psi=\Phi(1-\eta\sum\varphi_{i\ell}^2)\in[\frac12\Phi,\Phi]`$. With X<sub>i</sub> = ∇ log f<sub>i</sub> and $`Q(\xi)=a\sum\xi_i^2-a^2(\sum\xi_i)^2`$ we get as in the proof of Lemma 6.1
```math
(\partial_t-\Delta)\Psi\ge\Phi\Big[\Big(1-\eta\sum\varphi_{i\ell}^2\Big)\sum_{m=1}^3Q(X_{1m},..,X_{rm})+\eta\sum|\nabla\varphi_{i\ell}|^2-C\eta\sum|X_i|^2\Big].
```
By (B.1) and the Cauchy-Schwarz inequality, $`Q(\xi)\ge c\sum\xi_i^2-C\xi_{i_0}^2`$ for each i<sub>0</sub>. For m ≤ r take i<sub>0</sub> = m; by (B.2) $`X_{mm}^2\le C\mu^2(\sum_\ell|\nabla\varphi_{m\ell}|^2+|X_m|^2)+Cs^4`$. For m > r: if √t|X<sub>i<sub>0</sub>m</sub>| < c<sub>1</sub>′D for some i<sub>0</sub>, use this i<sub>0</sub>; the error is ≤ Cc<sub>1</sub>′<sup>2</sup> ∑|X<sub>i</sub>|<sup>2</sup>. Otherwise the point is in ℬ<sub>m</sub>. Choosing η, then μ
and c<sub>1</sub>′ small, we get $`(\partial_t-\Delta)\Psi\ge\Phi\big[c_2D^2/t-Cs^4-C\sum_{e_j\in V}1_{ℬ_j}D^2/t\big]`$. Integrate over 0 < t < t<sub>\*</sub>. (Use a cutoff χ(x/ϱ), ϱ → ∞, as in Lemma 3.1; Φ ≤ S<sup>q</sup> is integrable. For t → 0 use Fatou's lemma, as Φ(t) → Φ(0) pointwise.) The error Cs<sup>4</sup> ∫<sub>0</sub><sup>t<sub>\*</sub></sup> ∫Φ is ≤ Cs<sup>4</sup>t<sub>\*</sub> KE ≤ CϑKE, and $`\int\Psi(t_*)\le\int S(t_*)^q\le C_\vartheta E`$. □

### B.3 Detection

**Lemma B.4.** Let e<sub>j</sub> ∈ V and ζ<sub>0</sub> > 0. There are a finite list of Schwartz functions M with M̂ ∈ C<sub>c</sub><sup>∞</sup>({ξ<sub>j</sub> ≠ 0}) and constants C, c, G > 0, depending on p, ζ<sub>0</sub>, c<sub>1</sub>′ only, such that outside a subset of ℬ<sub>j</sub> of $`\Phi D^2dx\frac{dt}t`$-measure ≤ ζ<sub>0</sub>ℰ one has, where D > 0,
```math
f_i(2^kt,x)\le C2^{Gk}f_i(t,x)\ \ (k\ge1,\ i\le r),\qquad|M_t*u_i(x)|\ge c\,f_i(t,x)D(t,x)\ \text{ for some }i\text{ and some }M,\qquad\text{(B.4)}
```
M<sub>t</sub>(y) = t<sup>−3/2</sup> M(y/√t).

This is Lemma 3.1 of Wang (after Yang, Proposition 6.11), stated there for tori; the following proof on 𝐑<sup>n</sup> is that of the note.

*Proof.* Only u<sub>i</sub> ≥ 0 bounded, integrable and smooth, a > 0 and ℰ < ∞ are used. Let $`e_0=\Phi\sum|\nabla\log f_i|^2=\Phi D^2/t`$, so ℰ = ∬e<sub>0</sub>dxdt, and let $`𝒢=\sqrt\Phi\,(1,(e^{i\upsilon\log f_i})_{i\le r,\upsilon\in[0,1]})`$ with values in 𝐂⊕L<sup>2</sup>([0,1]; 𝐂<sup>r</sup>). Then |∇𝒢|<sup>2</sup> ≤ Ce<sub>0</sub>, |(∂<sub>t</sub>−Δ)Φ| ≤ Ce<sub>0</sub>.

*Step 1.* $`\|𝒢(2t)-𝒢(t)\|_2^2\le C\big(t\int e_0(t)dx+\int_{t/2}^{4t}\int e_0dxdt'\big)`$. Let $`G_0=\sqrt{\Phi(t)}`$, 0 ≤ τ ≤ 3t. By the triangle inequality in L<sup>2</sup>(p<sub>τ</sub>(y)dy), $`|\sqrt{P_\tau(G_0^2)}-G_0|^2(x)\le\int p_\tau(y)|G_0(x-y)-G_0(x)|^2dy`$, so $`\|\sqrt{P_\tau(G_0^2)}-G_0\|_2^2\le C\tau\|\nabla G_0\|_2^2`$. By (H3) e<sub>0</sub> is
bounded on [t,4t]×𝐑<sup>3</sup>, so Duhamel's formula holds for the bounded function Φ and $`\|\Phi(t+\tau)-P_\tau\Phi(t)\|_1\le C\int_t^{4t}\int e_0`$. With (√x−√y)<sup>2</sup> ≤ |x−y| we see that $`\|\sqrt{\Phi(t+\tau)}-\sqrt{\Phi(t)}\|_2^2`$ is bounded by the right side of the claim. Where Φ(4t) > 4Φ(t) we have
$`|𝒢(2t)-𝒢(t)|^2\le C(\Phi(2t)+\Phi(t))\le C|\sqrt{\Phi(4t)}-\sqrt{\Phi(t)}|^2+C|\sqrt{\Phi(2t)}-\sqrt{\Phi(t)}|^2`$. Let Φ(4t,x) ≤ 4Φ(t,x). By (H1), f<sub>i</sub>(4t,x) ≤ Cf<sub>i</sub>(t,x) for all i. Then f<sub>i</sub>(t′,y) is comparable with f<sub>i</sub>(t,x) on $`𝒬=\{|x-y|\le\sqrt t,\frac34t\le t'\le2t\}`$: the upper bound follows from
p<sub>t′</sub>(y−z) ≤ Cp<sub>4t</sub>(x−z); for the lower bound note that the part |z−x| > R<sub>0</sub>√t of ∫p<sub>t</sub>(x−z)u<sub>i</sub>(z)dz is at most $`Ce^{-cR_0^2}f_i(4t,x)\le\frac12f_i(t,x)`$ for a large constant R<sub>0</sub>. The interior estimate for the caloric functions ∇f<sub>i</sub> gives $`|\Delta f_i(t',x)|^2\le Ct^{-1}\,\mathrm{avg}_{𝒬}|\nabla f_i|^2`$ for t ≤ t′ ≤ 2t. Hence
$`|𝒢(2t,x)-𝒢(t,x)|^2\le C\Phi(t,x)\sum|\log f_i(2t,x)-\log f_i(t,x)|^2\le Ct\,\mathrm{avg}_{𝒬}\,e_0`$. Integrate in x.

*Step 2.* Let R<sub>1</sub> ≥ 1 be dyadic, |y| ≤ R<sub>1</sub>, ς ∈ {t,t/2}. Then $`\int_0^\infty\int|𝒢(\varsigma,x+\sqrt ty)-𝒢(t,x)|^2dx\frac{dt}t\le C\log^2(2R_1)ℰ`$. To see this go from time ς to t′ = R<sub>1</sub><sup>2</sup>t by O(log 2R<sub>1</sub>) doublings, translate at time t′, where $`\|𝒢(t',\cdot+\sqrt ty)-𝒢(t')\|_2^2\le R_1^2t\|\nabla𝒢(t')\|_2^2\le Ct'\int e_0(t')`$, and go back
to t; use Step 1 and the triangle inequality in L<sup>2</sup>(dx dt/t). By Chebyshev's inequality and ∑<sub>ν</sub> (ν+1)<sup>−2</sup> < ∞, off a set of $`\Phi D^2dx\frac{dt}t`$-measure ≤ ½ζ<sub>0</sub>ℰ one has for all dyadic R<sub>1</sub> ≥ 1
```math
\mathop{\mathrm{avg}}_{|y|\le R_1}|𝒢(\tfrac t2,x+\sqrt ty)-𝒢(t,x)|^2+\mathop{\mathrm{avg}}_{|\upsilon|\le R_1}|𝒢(t,x+\sqrt t\upsilon e_j)-𝒢(t,x)|^2\le C_{\zeta_0}\Phi D^2\log^4(2R_1).\qquad\text{(B.5)}
```

*Step 3.* Suppose $`f_i(2^kt,x)>C2^{Gk}f_i(t,x)`$ for some i and k ≥ 1, with large G, C. By (H1), ϱ := Φ(2<sup>k</sup> t,x)/Φ(t,x) ≥ A2<sup>k</sup>, where A is large if C is. By (H3) and (H1), D<sup>2</sup> ≤ C′(log ϱ + k) ≤ C′ϱ<sup>1/2</sup>. So
$`\Phi D^2\le C'\varrho^{-1/2}\Phi(2^kt,x)\le C'(A2^k)^{-1/2}|\sqrt{\Phi(2^kt,x)}-\sqrt{\Phi(t,x)}|^2`$, and by Step 1 the measure of these points is at most $`C'\sum_k(A2^k)^{-1/2}k^2ℰ\le\frac12\zeta_0ℰ`$ for large A. At all other points the first part of (B.4) holds, and there D ≤ C by (H3).

*Step 4: compactness.* The points of ℬ<sub>j</sub> with D > 0 which remain are called retained. Let M<sub>1</sub>, M<sub>2</sub>, … be Schwartz functions with M̂<sub>ν</sub> ∈ C<sub>c</sub><sup>∞</sup>({ξ<sub>j</sub> ≠ 0}), dense in this space. If no finite list works, there are for every ν a system and a retained point (t,x) with $`|(M_{\nu'})_t*u_i(x)|<\nu^{-1}f_i(t,x)D`$ for all i and ν′ ≤ ν. Let
$`X_i(y)=\log\big(f_i(\frac t2,x+\sqrt ty)/f_i(t,x)\big)`$, H<sub>i</sub> = (e<sup>X<sub>i</sub></sup>−1)/D. With $`\sigma_0=\frac a2\sum X_i`$,
```math
|𝒢(\tfrac t2,x+\sqrt ty)-𝒢(t,x)|^2=\Phi(t,x)\Big(|e^{\sigma_0}-1|^2+\sum_i\int_0^1|e^{\sigma_0+i\upsilon X_i}-1|^2d\upsilon\Big)\ge c\,\Phi(t,x)\min\Big(1,\sum_iX_i^2\Big),
```
and e<sup>X<sub>i</sub></sup> ≤ C(1+|y|)<sup>C</sup> by the growth bound and (H2). So $`|H_i|^2\le C(1+|y|)^C\min(1,X_i^2)/D^2`$, and by (B.5) the norms of H<sub>i</sub> in L<sup>2</sup>(|y| ≤ R<sub>1</sub>) are bounded by a fixed power of R<sub>1</sub>. Along a subsequence H<sub>i</sub> → H<sub>i</sub><sup>∞</sup> weakly in L<sup>2</sup><sub>loc</sub> and D → D<sub>∞</sub> ∈ [0,C]. If M̂ ∈ C<sub>c</sub><sup>∞</sup>({ξ<sub>j</sub> ≠ 0}), then
$`M_t*u_i(x)/(f_i(t,x)D)=\int\tilde M(y)H_i(-y)dy`$, where M̃ is M with the heat flow of time ½ undone (∫M̃ = 0). Hence H<sub>i</sub><sup>∞</sup> has its spectrum in {ξ<sub>j</sub> = 0}. The functions L<sub>i</sub> = P<sub>1/2</sub> H<sub>i</sub><sup>∞</sup> are the limits, locally uniform with derivatives, of $`(f_i(t,x+\sqrt ty)/f_i(t,x)-1)/D`$. So L<sub>i</sub>(0) = 0, |∂<sub>j</sub> L<sub>i</sub>(0)| ≥ c<sub>1</sub>′ for *every* i by the
definition of ℬ<sub>j</sub>, and υ ↦ L<sub>i</sub>(υe<sub>j</sub>) is a polynomial, because L<sub>i</sub> has polynomial growth and spectrum in {ξ<sub>j</sub> = 0}. Pass to the limit in the second average in (B.5). If D<sub>∞</sub> = 0, then $`\mathrm{avg}_{|\upsilon|\le R_1}\,\sum_iL_i(\upsilon e_j)^2\le C\log^4(2R_1)`$ for all R<sub>1</sub>, which is false for non-constant polynomials. If D<sub>∞</sub> > 0, then
$`q_i(\upsilon)=1+D_\infty L_i(\upsilon e_j)\ge0`$ are non-constant polynomials for every i, and $`\mathrm{avg}_{|\upsilon|\le R_1}(\prod_iq_i^{a/2}-1)^2\le C\log^4(2R_1)`$, which is false since ∏<sub>i</sub> q<sub>i</sub><sup>a/2</sup> grows like a positive power of |υ|. □

### B.4 What has to be shown

Choose ζ<sub>0</sub> so small that the exceptional parts in Lemma B.3 are absorbed by c<sub>2</sub>ℰ. This fixes the list of the M and G. Fix ν ∈ (0,1/r) and let Ω<sub>t</sub> be the set of the x with f<sub>i</sub>(t,x) ≥ νS(t,x) for all i and with the growth bound in (B.4). The other points of ℬ<sub>j</sub> are estimated by (B.3). On Ω<sub>t</sub> the retained points satisfy $`\Phi D^2\le C_\nu S^{q-2}\sum_{i,M}|M_t*u_i|^2`$. As
$`\int\prod|F_i|^{p/r}\le C\int\Phi(0)`$, we have shown
```math
\int\prod_{i\le r}|F_i|^{p/r}\le\big(C_\vartheta+C\vartheta K+C\nu^{a-\gamma}K\big)E+C_\nu\sum_{i,M}\int_0^{t_*}\!\!\int_{\Omega_t}S^{q-2}|M_t*u_i|^2dx\frac{dt}t .
```
Since t ≤ t<sub>\*</sub> gives t<sup>−1/2</sup> ≥ s, Proposition B.2 follows if for all i, M, τ′ > 0, uniformly in u ∈ [1,2),
```math
\sum_{R\inℛ_u}\int_{\Omega_t}S^{q-2}|M_t*u_i|^2dx\le(\tau'K+C_{\nu,\tau'}M_{r+1})E,\qquadℛ_u=\{u2^{-\nu'}\ge s:\nu'\in𝐙\},\ t=R^{-2},\qquad\text{(B.6)}
```
with M<sub>3</sub> := M<sup>♯</sup>. (Choose ϑ, ν, τ′ in this order.) Fix i, M, u. After a finite smooth partition of M̂ we may assume that M̂ is supported in a small ball 𝒟 with
```math
|D|\le C,\quad|D_V|\ge c,\quad D\cdot BD'\ge c\qquad(D,D'\in𝒟);\qquad\text{(B.7)}
```
for r = 2 this requires that b<sub>2</sub> is small. If M<sub>t</sub>\*u<sub>i</sub> ≠ 0, there are z, z′ in the spectrum of one component with |z−z′| ≥ cR, so
```math
R\le C\kappa_r.\qquad\text{(B.8)}
```
So only finitely many R matter in (B.6).

### B.5 Windows, layers, negligible pairs

We follow Section 4.2, with 𝒟 instead of 𝒟<sub>0</sub>, and without lightness (β′ = 1, ω<sub>R</sub><sup>\*</sup> replaced by ω). H is now a number with H ≥ 2G+20; W<sub>R</sub>(y) = R<sup>3</sup>(1+R|y|)<sup>−H</sup> and the function J of Section 3.1 are defined with this H. δ is a small constant (chosen in B.7), ε<sub>r</sub>, λ<sub>r</sub> ≤ δ; in B.5 and B.6 the constants C may depend also on δ. Since now a label window does not control the diameter of the spectrum, we refine: for h, 𝖺 ∈ δR𝐙<sup>3</sup> let
```math
U_h=\chi\Big(\frac{g(D)-h}{\delta R}\Big)U_i,\quad U_{h,𝖺}=\chi\Big(\frac{z-𝖺}{\delta R}\Big)(D)\,U_h,\quad U_h^\sharp=(U_{h,𝖺})_{𝖺},\quad(U_h^\sharp)^{\tau_0}=(U_{h,𝖺-\tau_0})_{𝖺} .
```
The index 𝖺 is a coordinate of the Hilbert space. Θ<sub>h</sub>, m<sub>h</sub>, E<sub>h</sub> are defined as in Section 4.2. By (W2) and Lemma 2.2(b),(c) U<sub>h</sub><sup>♯</sup> is a wave with mass ≤ Cm<sub>h</sub> and energy ≤ CE<sub>h</sub>, so
```math
\int|U_h^\sharp|^p\le CKm_h^{q-1}E_h.\qquad\text{(B.9)}
```
For given ω, 𝖺 only boundedly many h matter, since g<sup>ω</sup> = Bz+γ<sup>ω</sup>. So by Lemma 2.2(c), (3.1) and the growth bound
```math
\sum_h|U_h^\sharp|^2\le CW_R*u_i\ \text{ on }𝐑^3,\qquad W_R*u_i\le Cf_i(t,\cdot)\le CS(t,\cdot)\ \text{ on }\Omega_t .\qquad\text{(B.10)}
```
We have $`M_t*u_i=\sum_{(h,l)}\sum_{\tau_0}M_t*\langle U_h^\sharp,(U_l^\sharp)^{\tau_0}\rangle`$, where τ<sub>0</sub> runs over O<sub>δ</sub>(1) lattice points and (h,l) over the pairs for which there are ω and z, z′ in the spectra of U<sub>h</sub><sup>ω</sup>, U<sub>l</sub><sup>ω</sup> with z−z′ ∈ R𝒟; for all other pairs and shifts the convolution with M<sub>t</sub> vanishes. Let C<sub>𝒟</sub> ≥ 1 ≥ c<sub>𝒟</sub> > 0 be the constants in (B.7), so |D| ≤ C<sub>𝒟</sub> and D·BD′ ≥ c<sub>𝒟</sub> on 𝒟. For such z, z′ we have g−g′ = B(z−z′), hence
|g−g′| ≤ C<sub>𝒟</sub> R (as ‖B‖ ≤ 1; for r = 2 we take b<sub>2</sub><sup>0</sup> ≤ ½) and D·(g−g′) ≥ c<sub>𝒟</sub> R for D ∈ 𝒟. Therefore, if δ ≤ c<sub>𝒟</sub>/(100C<sub>𝒟</sub>), then as in (4.6) D·(y−y′) ≥ ½c<sub>𝒟</sub> R for D ∈ 𝒟 and labels y, y′ of Θ<sub>h</sub>, Θ<sub>l</sub>; and Step 3 of Section 4.2 works with L<sub>0</sub> ≥ 16C<sub>𝒟</sub>, L<sub>1</sub> ≤ c<sub>𝒟</sub>/(32C<sub>𝒟</sub>) and 20δ < L<sub>1</sub>, because the labels of Θ<sub>h</sub>∪Θ<sub>l</sub> lie in a cube of side (C<sub>𝒟</sub>+6δ)R < ⅕L<sub>0</sub>R. The
tree, the colours, the children A<sub>±</sub>, the numbers x<sub>A</sub>, Q<sub>A</sub> and the layers are defined as in Section 4.2 (with ℓ<sub>0</sub> ∈ u2<sup>𝐙</sup>), and Lemma 4.2 holds with ω<sub>R</sub><sup>\*</sup> = ω: this is the second bound in its proof. The functions K<sub>A</sub>, L<sub>A</sub> are defined as there, and Lemma 4.3 holds for U<sub>h</sub><sup>♯</sup>, because the spectrum of each component of U<sub>h,𝖺</sub> has diameter ≤ CδR. For a set of pairs in one colour, layer ω and scale R let d<sub>A</sub> be the sum of the
⟨U<sub>h</sub><sup>♯</sup>,(U<sub>l</sub><sup>♯</sup>)<sup>τ<sub>0</sub></sup>⟩ over the pairs of the set assigned to A, and a<sub>A</sub> the sum of the |U<sub>h</sub><sup>♯</sup>|<sup>2</sup> over the windows in these pairs (windows with m<sub>h</sub> = 0 are dropped). As ∑<sub>A</sub> L<sub>A</sub>\*a<sub>A</sub> ≤ CS on Ω<sub>t</sub> by (B.10), the proof of Lemma 4.4 gives (with D = ζ/R ∈ 𝒟; now K̂<sub>A</sub>(ζ) ≠ 0 implies |2D·g<sub>A</sub>+D<sub>i</sub>| ≤ CR)
```math
\int_{\Omega_t}S^{q-2}\Big|\sum_AK_A*d_A\Big|^2dx\le C\omega^{q-1}\sum_A𝔪(A)^{1-q}\int a_A^{q-2}|d_A|^2dx .
```
We now denote by h the window of a pair with labels in A<sub>+</sub> and by l the one with labels in A<sub>−</sub> (this may change the order in the pair). As in Step 6 of Section 4.2
```math
𝔪(A)^{1-q}\int|U_h^\sharp|^{p-2}|U_l^\sharp|^2\le CK\Big(\frac{m_h}{𝔪(A)}\Big)^{(q-1)/q'}X^{1/q'}E_l^{1/q},\qquad X:=\frac{m_l}{𝔪(A)}E_h\le x_A𝔢(A_+),\qquad\text{(B.11)}
```
and for each layer ∑X<sup>1/q′</sup> E<sub>l</sub><sup>1/q</sup> ≤ CE (all pairs of all scales). By the triangle inequality over colours and layers the following pairs contribute at most τ′KE to (B.6), if ω<sub>\*</sub>, then α<sub>1</sub>, and 1/Y are small:

(a) the pairs in layers ω < ω<sub>\*</sub> (cost ≤ CKω<sub>\*</sub><sup>q−1</sup> E);
(b) the pairs in layers ω ≥ ω<sub>\*</sub> with m<sub>h</sub> ≤ α<sub>1</sub>𝔪(A) (cost $`\le C_{\omega_*}K\alpha_1^{(q-1)/q'}E`$);
(c) the pairs in layers ω ≥ ω<sub>\*</sub> with E<sub>l</sub> ≥ YX or X ≥ YE<sub>l</sub>; here $`X^{1/q'}E_l^{1/q}\le Y^{-1/q'}E_l`$ or ≤ Y<sup>−1/q</sup> X, so the cost is $`\le C_{\omega_*}KY^{-\min(1/q,1/q')}E`$.

### B.6 The retained pairs

Let 𝒫<sub>R</sub> be the set of the other pairs at the scale R. For them ω ≥ ω<sub>\*</sub>, m<sub>h</sub> > α<sub>1</sub>𝔪(A), Y<sup>−1</sup>X < E<sub>l</sub> < YX, hence
```math
\frac{E_l}{m_l}\le Y\frac{E_h}{m_h},\qquad\frac{m_l}{m_h}E_h\le\alpha_1^{-1}YE_l,\qquad m_l\le\alpha_1^{-1}m_h.\qquad\text{(B.12)}
```
C′ denotes constants which may depend on ω<sub>\*</sub>, α<sub>1</sub>, Y. Let a<sub>R</sub> = ∑<sub>𝒫<sub>R</sub></sub> m<sub>l</sub>, e<sub>R</sub> = ∑<sub>𝒫<sub>R</sub></sub> E<sub>l</sub>, $`c_{hl}=\sqrt{m_hm_l}`$, $`V_h=|U_h^\sharp|/\sqrt{m_h}`$, $`V_l=|U_l^\sharp|/\sqrt{m_l}`$. By Lemma 4.2(b), and since there are at most C′ layers ≥ ω<sub>\*</sub>,
```math
\sum_Ra_R\le C',\qquad\sum_Re_R\le C'E,\qquad\sum_{𝒫_R}c_{hl}\le C\sqrt{a_R}.\qquad\text{(B.13)}
```
Let T<sub>R</sub> be the sum of the $`K_A*\langle U_h^\sharp,(U_l^\sharp)^{\tau_0}\rangle`$ over 𝒫<sub>R</sub> and τ<sub>0</sub>, and T<sub>R</sub><sup>0</sup>(x) the same sum of integrals over y, restricted to the y with $`V_h(x-y),V_l(x-y)\le H_0\sqrt{S(t,x)}`$ ("kept").

*Discarded part.* On Ω<sub>t</sub>, by Cauchy-Schwarz and (B.10), $`|T_R-T_R^0|^2\le CS\sum_{𝒫_R}\int L_A(y)|U_l^\sharp(x-y)|^21_{disc}dy`$, and on the discarded set $`S^{q-1}\le H_0^{2-p}(V_h^{p-2}+V_l^{p-2})(x-y)`$. By Hölder's inequality, (B.9) and (B.12)
```math
\int_{\Omega_t}S^{q-2}|T_R-T_R^0|^2\le CKH_0^{2-p}\sum_{𝒫_R}\Big[\Big(\frac{m_l}{m_h}E_h\Big)^{1/q'}E_l^{1/q}+E_l\Big]\le C'KH_0^{2-p}e_R .
```
Moreover $`|T_R^0|\le CH_0^2S\sum c_{hl}\le CH_0^2S\sqrt{a_R}`$ on Ω<sub>t</sub>.

*The other family* (only for r = 2). Let k ≠ i, k ≤ r. We use the same windows for U<sub>k</sub> at the scale R and write h<sub>k</sub> for them; U<sub>h<sub>k</sub>,𝖺</sub>, U<sub>h<sub>k</sub></sub><sup>♯</sup>, m<sub>h<sub>k</sub></sub>, E<sub>h<sub>k</sub></sub> are defined with U<sub>k</sub> in place of U<sub>i</sub>. The function J<sub>t</sub> of Section 3.1 satisfies J<sub>t</sub> ≥ cp<sub>t</sub> and has spectrum in {|ζ| ≤ R/100}, so for each ω it couples each (h<sub>k</sub>,𝖺) with O<sub>δ</sub>(1) others, and
```math
f_k(t,\cdot)\le CJ_t*u_k\le C_{13}\sum_{h_k}m_{h_k}W_{h_k}^2,\qquad W_{h_k}^2=m_{h_k}^{-1}J_t*|U_{h_k}^\sharp|^2,\qquad\int W_{h_k}^p\le CKE_{h_k}/m_{h_k}.
```
Let Exc = Exc<sub>R</sub> ⊂ Ω<sub>t</sub> be the set where $`\sum_{h_k}m_{h_k}W_{h_k}^21_{\{W_{h_k}>H_1\sqrt S\}}>\frac\nu{2C_{13}}S`$. There $`S^q\le C_\nu H_1^{2-p}\sum_{h_k}m_{h_k}W_{h_k}^p`$, so $`\int_{\rm Exc}S^q\le C_\nu H_1^{2-p}KE`$ and $`\sum_R\int_{\rm Exc}S^{q-2}|T^0_R|^2\le C'C_\nu H_0^4H_1^{2-p}KE`$. Let $`𝗉=\frac p{r+1}\le2`$. On Ω<sub>t</sub>∖Exc, since f<sub>k</sub> ≥ νS, the terms with W<sub>h<sub>k</sub></sub> ≤ H<sub>1</sub>√S have a sum $`\ge\frac\nu{2C_{13}}S`$, and so
```math
1\le C_{\nu,H_1}S^{-𝗉/2}\sum_{h_k}m_{h_k}W_{h_k}^{𝗉}.
```
(For r = 1 let Exc = ∅.) Also $`|T_R^0(x)|^2\le C\sqrt{a_R}\sum_{𝒫_R}c_{hl}\int L_A(y)V_h^2V_l^2(x-y)1_{kept}dy`$, and $`V_h^2V_l^2\le(H_0^2S)^{2-𝗉}V_h^{𝗉}V_l^{𝗉}`$ on the kept set. The total power of S is $`q-2+2-𝗉-(r-1)\frac{𝗉}2=0`$. Hence
(with C″ depending on δ, ν, ω<sub>\*</sub>, α<sub>1</sub>, Y, H<sub>0</sub>, H<sub>1</sub>)
```math
\int_{\Omega_t\setminus\mathrm{Exc}}S^{q-2}|T_R^0|^2\le C''\sqrt{a_R}\sum_{𝒫_R}c_{hl}\sum_{h_k}m_{h_k}\sup_y\int V_h^{𝗉}(x-y)V_l^{𝗉}(x-y)W_{h_k}^{𝗉}(x)dx,
```
where for r = 1 the sum over h<sub>k</sub> and the factors m<sub>h<sub>k</sub></sub>, W<sub>h<sub>k</sub></sub><sup>𝗉</sup> are absent.

**Lemma B.5** (raising the rank). There is σ<sub>r</sub> ∈ (0,1), depending for r = 1 on p, b<sub>2</sub>, for r = 2 on p, b<sub>1</sub>, κ (see B.8), such that the following holds if δ, κ<sub>r</sub>, ε<sub>r</sub>, λ<sub>r</sub> are small enough, depending on p, σ<sub>r</sub>, the tolerances of rank r+1 and, for r = 2, on b<sub>1</sub>. For all windows h, l of the family i at the scale R for which there are ω and z, z′ in the spectra of
U<sub>h</sub><sup>ω</sup>, U<sub>l</sub><sup>ω</sup> with z−z′ ∈ R𝒟 or z′−z ∈ R𝒟, all windows h<sub>k</sub> of the family k at the same scale, and all y
```math
\int V_h^{𝗉}(x-y)V_l^{𝗉}(x-y)W_{h_k}^{𝗉}(x)dx\le C_\delta M_{r+1}\Big(\frac{E_h}{m_h}+\frac{E_l}{m_l}+\frac{E_{h_k}}{m_{h_k}}\Big).
```
For r = 1 the factor W<sub>h<sub>k</sub></sub><sup>𝗉</sup> and the last term are absent.

We finish the proof of (B.6) with this lemma. By (B.12), $`c_{hl}\big(\frac{E_h}{m_h}+\frac{E_l}{m_l}\big)=\sqrt{\tfrac{m_l}{m_h}E_h}\sqrt{E_h}+\sqrt{\tfrac{m_h}{m_l}E_l}\sqrt{E_l}\le C'\sqrt{E_hE_l}`$, and $`\sum_{𝒫_R}\sqrt{E_hE_l}\le C(Ee_R)^{1/2}`$; also ∑<sub>h<sub>k</sub></sub> m<sub>h<sub>k</sub></sub> ≤ C and $`\sum_{h_k}E_{h_k}\le CE`$. So the sum over R is at most
```math
C''M_{r+1}\sum_R\big(\sqrt{a_Re_RE}+a_RE\big)\le C''M_{r+1}E .
```
Choose H<sub>0</sub> large, then H<sub>1</sub> large, to make the coefficients of KE in the discarded and exceptional parts ≤ τ′. □

### B.7 Proof of Lemma B.5

In B.7 and B.8 the constants C, c depend on p only again (they do not depend on δ, on the tolerances, or on σ<sub>r</sub>), and C<sub>δ</sub> depends on p and δ.

*1. Coordinates.* By the definition of the pairs there are ω and z, z′ in the spectra of U<sub>h</sub><sup>ω</sup> and U<sub>l</sub><sup>ω</sup> with z−z′ ∈ R𝒟 or z′−z ∈ R𝒟. Put g<sub>i</sub> = g<sup>ω</sup>(z), g<sub>r+1</sub> = g<sup>ω</sup>(z′), so
```math
g_{r+1}-g_i=RBd_0,\qquad d_0=(z'-z)/R,\quad|d_0|\le C,\ |(d_0)_V|\ge c.
```
(g<sub>i</sub> and g<sub>r+1</sub> are labels of the *same* family i; the window l will get the new index r+1.) If r = 2, let g<sub>k</sub> = h<sub>k</sub>. By the definition of the windows, on the spectra of *all* components of U<sub>h</sub>, U<sub>l</sub>, U<sub>h<sub>k</sub></sub> the label g<sup>ω′</sup>(·) has distance ≤ CδR from g<sub>i</sub>, g<sub>r+1</sub>, g<sub>k</sub> respectively. Let 𝐧<sub>ι</sub> = e<sub>ι</sub>+2g<sub>ι</sub> for ι ≤ r, let N<sub>0</sub> be the 3×3 matrix with the rows 𝐧<sub>1</sub>,.., 𝐧<sub>r</sub>, completed by the rows e<sub>ι</sub>, ι > r, and
```math
𝒰=N_0^{-1}\,\mathrm{diag}(1,..,R,..,1)\quad(\text{entry }R\text{ at the place }i),\qquad𝐧=𝐧_i/R^2 .
```
By (W1) and (B.8), N<sub>0</sub> = 1+O(κ<sub>r</sub>), so ‖N<sub>0</sub><sup>−1</sup>‖ ≤ 2 for small κ<sub>r</sub>, and we also assume R ≤ 1. All constants below are independent of h, l, h<sub>k</sub>, R, ω.

*2. The two principal windows.* The integral in the lemma does not change if x is replaced by x+v𝐧; we average over v ∈ [0,1]. Let 𝖺 ∈ δR𝐙<sup>3</sup>. The identity (2.2), which holds for all pairs of points of 𝐑<sup>3</sup>, gives for z ∈ 𝐑<sup>3</sup>
```math
𝐧\cdot(z-𝖺)=\frac{w(z)-w(𝖺)}{R^2}-\frac{\big((g(z)-g_i)+(g(𝖺)-g_i)\big)\cdot(z-𝖺)}{R^2}.\qquad\text{(B.14)}
```
Hence U<sub>h,𝖺</sub>(x+v𝐧) is, up to the unimodular constant e(v𝐧·𝖺−vw<sup>ω</sup>(𝖺)/R<sup>2</sup>) (for each component), obtained from U<sub>h,𝖺</sub>(x) by the multiplier e(vς(D)),
```math
\varsigma(z)=\frac{w(z)}{R^2}-\frac{\big((g(z)-g_i)+(g(𝖺)-g_i)\big)\cdot(z-𝖺)}{R^2}.\qquad\text{(B.15)}
```
On the spectrum of U<sub>h,𝖺</sub> we have |w|/R<sup>2</sup> ≤ ε<sub>r</sub> and $`|z-𝖺|,|g(z)-g_i|,|g(𝖺)-g_i|\le C\delta R`$, so |ς| ≤ C(δ+ε<sub>r</sub>). For the window l the same formulas hold (with the same g<sub>i</sub> and 𝐧), now with |g(z)−g<sub>i</sub>|, |g(𝖺)−g<sub>i</sub>| ≤ CR, and again |ς| ≤ C(δ+ε<sub>r</sub>). The second part of ς is a smooth function of (z−𝖺)/(δR) with bounded derivatives (it depends also on 𝖺 and ω, through g(𝖺)); multiplied by a cutoff in (z−𝖺)/(δR) it gives symbols as in the general form of Lemma 2.2(c).
e(vw/R<sup>2</sup>) is a modulation as in Lemma 2.2(b), as ε<sub>r</sub> s<sup>2</sup> ≤ R<sup>2</sup>. By $`\sup_{[0,1]}|P|^2\le2\int_0^1(|P|^2+|P'|^2)`$,
```math
\sup_{0\le v\le1}|U_h^\sharp(x+v𝐧)|^2\le C|U_h^\flat(x)|^2,\qquad\sup_{0\le v\le1}|U_l^\sharp(x+v𝐧)|^2\le C|U_l^\flat(x)|^2,
```
where U<sub>h</sub><sup>♭</sup> has the components e(vς(D))U<sub>h,𝖺</sub> and ς(D)e(vς(D))U<sub>h,𝖺</sub>, 𝖺 ∈ δR𝐙<sup>3</sup>, v ∈ [0,1]. By Lemma 2.2, U<sub>h</sub><sup>♭</sup> is a wave with mass ≤ Cm<sub>h</sub> and energy ≤ CE<sub>h</sub>; similarly for l. If z<sub>1</sub>, z<sub>2</sub> belong to the spectrum of the same component of U<sub>h</sub><sup>♭</sup> or of U<sub>l</sub><sup>♭</sup>, then
```math
|z_1-z_2|\le C\delta R,\qquad|𝐧\cdot(z_1-z_2)|\le C(\delta+\varepsilon_r).\qquad\text{(B.16)}
```

*3. The window h<sub>k</sub>* (r = 2). After taking the two suprema we have to bound $`\int_0^1W_{h_k}^{𝗉}(x+v𝐧)dv\le\big(\int_0^1W_{h_k}^2(x+v𝐧)dv\big)^{𝗉/2}`$. Let Ξ ≥ 1<sub>[0,1]</sub> be a Schwartz function on 𝐑 with Ξ̂ supported in (−δ,δ) (its integral depends on δ), and let φ<sub>ν</sub>(z) = φ(𝐧·z/δ−ν), ν ∈ 𝐙, be a smooth partition of unity.
As a function of v, φ<sub>ν</sub>(D)U<sub>h<sub>k</sub>,𝖺</sub>(x+v𝐧) has frequencies in {|·−δν| ≤ Cδ}, so the functions with |ν−ν′| ≥ C are orthogonal with respect to Ξdv. Hence
```math
\int_0^1W^2_{h_k}(x+v𝐧)dv\le\frac C{m_{h_k}}\sum_{\nu,𝖺}\int\!\!\int|\varphi_\nu(D)U_{h_k,𝖺}(x+v𝐧-y')|^2J_t(y')dy'\,\Xi(v)dv=:\frac C{m_{h_k}}|U_{h_k}^\flat(x)|^2 ,
```
where the components of U<sub>h<sub>k</sub></sub><sup>♭</sup> are indexed by ν, 𝖺, y′, v (and the old variables). For fixed x, y′, 𝖺 and θ, the one-dimensional case of Lemma 2.2(c), applied in the variable v, bounds the sum over ν by an average over v of the values without the φ<sub>ν</sub>. So the pieces of U<sub>h<sub>k</sub></sub><sup>♭</sup> have ‖·‖<sub>\*</sub>≤ C<sub>δ</sub>‖u<sub>θ</sub>‖<sub>\*</sub> and L<sup>2</sup> norms ≤ C<sub>δ</sub>‖u<sub>θ</sub>‖<sub>2</sub>, and U<sub>h<sub>k</sub></sub><sup>♭</sup> is a wave
of index k with mass ≤ C<sub>δ</sub> m<sub>h<sub>k</sub></sub>, energy ≤ C<sub>δ</sub> E<sub>h<sub>k</sub></sub>. (Here it is important that the ν are coordinates of the Hilbert space; as separate waves they would not have additive masses.) (B.16) holds for the components of U<sub>h<sub>k</sub></sub><sup>♭</sup> too.

So the integral in the lemma is at most $`C\int(m_h^{-1/2}|U_h^\flat|)^{𝗉}(m_l^{-1/2}|U_l^\flat|)^{𝗉}(m_{h_k}^{-1/2}|U_{h_k}^\flat|)^{𝗉}`$, where the first two functions are translated by y.

*4. The new system.* For k ≠ i, k ≤ r let 𝖧<sub>k</sub> = e<sub>k</sub>, and
```math
𝖧_i=e_i,\qquad𝖧_{r+1}=e_i+2\,𝒰^TBd_0 .
```
Let 𝖧 be the (r+1)×3 matrix with the rows 𝖧<sub>1</sub>,.., 𝖧<sub>r+1</sub>. We shall see in B.8 that there is a matrix Γ, ‖Γ‖ ≤ C, ‖Γ<sup>−1</sup>‖ ≤ C/σ<sub>r</sub>, with
```math
𝖧\,\Gamma=\sigma_r\,(\delta_{\iota\iota'})_{\iota\le r+1,\iota'\le3},\qquad\text{(B.17)}
```
where σ<sub>r</sub> ∈ (0,1) is a small constant. Put
```math
𝖯=R\sigma_r\,𝒰\,\Gamma,\qquad z=𝖯Z,\qquad g_{new}=\frac{𝖯^T(g-g_\iota)}{R^2\sigma_r^2}=\frac{\Gamma^T𝒰^T(g-g_\iota)}{R\sigma_r},\qquad w_{new}=\frac w{R^2\sigma_r^2},\qquad\text{(B.18)}
```
with g<sub>ι</sub> = g<sub>i</sub>, g<sub>r+1</sub>, g<sub>k</sub> for the functions $`U_h^\flat,U_l^\flat,U_{h_k}^\flat`$, which get the new indices ι = i, r+1, k. With x′ = 𝖯<sup>T</sup> x we have z·x = Z·x′; so in terms of x′ the functions have the frequencies Z. We verify that they form a system of rank r+1 up to normalisation.

*Form of g<sub>new</sub>, w<sub>new</sub>.* $`g_{new}(Z)=B_{new}Z+const`$ with B<sub>new</sub> = Γ<sup>T</sup> 𝒰<sup>T</sup> B 𝒰Γ. The function $`w(z)=z_\iota/C_\iota+2\gamma\cdot z+z^TBz+c`$ of a wave of index ι is the quadratic polynomial with gradient e<sub>ι</sub>/C<sub>ι</sub>+2g(z). (In the present system all C<sub>ι</sub> = 1.) The gradient of w<sub>new</sub> with respect to Z is
```math
\frac{𝖯^T(e_{\iota_0}+2g)}{R^2\sigma_r^2}=2g_{new}+\frac{𝖯^T(e_{\iota_0}+2g_\iota)}{R^2\sigma_r^2},\qquad\iota_0=\iota\ \text{for }\iota\le r,\quad\iota_0=i\ \text{for }\iota=r+1.
```
Since N<sub>0</sub> 𝒰 = diag(..), 𝒰<sup>T</sup> 𝐧<sub>k</sub> = e<sub>k</sub> for k ≠ i and 𝒰<sup>T</sup> 𝐧<sub>i</sub> = R e<sub>i</sub>; and $`𝒰^T(e_i+2g_{r+1})=𝒰^T(𝐧_i+2RBd_0)=R𝖧_{r+1}`$. So by (B.17) the last term is
```math
\frac{\sigma_rR\,\Gamma^TR𝖧_\iota}{R^2\sigma_r^2}=e_\iota\ \ (\iota\in\{i,r+1\}),\qquad\frac{\sigma_rR\,\Gamma^Te_k}{R^2\sigma_r^2}=\frac{e_k}R\ \ (\iota=k).
```
Therefore the new functions have the form required for waves of the indices ι, with the constants $`C_i^{new}=C_{r+1}^{new}=1`$, C<sub>k</sub><sup>new</sup> = R ≤ 1.

*(W1).* |g<sub>new</sub>| ≤ Cδ/σ<sub>r</sub>. By (B.16), if Z<sub>1</sub>, Z<sub>2</sub> belong to one component and Δy = (z<sub>1</sub>−z<sub>2</sub>)/R, then Δy = 𝒰σ<sub>r</sub> ΓΔZ and the i-th component of 𝒰<sup>−1</sup>Δy is $`𝐧_i\cdot\Delta y/R=𝐧\cdot(z_1-z_2)=O(\delta+\varepsilon_r)`$, while the other components are O(|Δy|) = O(δ); so |ΔZ| ≤ C(δ+ε<sub>r</sub>)/σ<sub>r</sub><sup>2</sup>. Let
s′ = β<sub>0</sub>s/R with a small constant β<sub>0</sub>. As s ≤ R, s′ ≤ β<sub>0</sub>. $`|w_{new}|\le\varepsilon_rs^2/(R\sigma_r)^2=\varepsilon_r(\beta_0\sigma_r)^{-2}s'^2`$. So (W1) and s′ ≤ κ<sub>r+1</sub> hold with the tolerances of rank r+1 (for r = 2 these are κ, ε, λ), if δ ≤ c κ<sub>r+1</sub> σ<sub>r</sub><sup>2</sup>, β<sub>0</sub> ≤ min(κ<sub>r+1</sub>,c) and $`\varepsilon_r\le\min(\delta,\varepsilon_{r+1}\beta_0^2\sigma_r^2)`$.

*(W2).* With the labels $`g_{new,\theta}=𝖯^T(g_\theta-g_\iota)/(R^2\sigma_r^2)`$ the error is $`\le C\lambda_rs/(R\sigma_r)=C\lambda_r(\beta_0\sigma_r)^{-1}s'\le\lambda_{r+1}s'`$, if λ<sub>r</sub> ≤ cβ<sub>0</sub>σ<sub>r</sub> λ<sub>r+1</sub>. *(W3).* |Δz| ≤ CRσ<sub>r</sub>|ΔZ|, so $`|\Delta Z|\ge s\,\mathrm{dist}(\theta,\theta')/(CR\sigma_r)\ge s'\mathrm{dist}(\theta,\theta')`$ if β<sub>0</sub> is small. *Norms.* w<sub>new</sub>/(ε<sub>r+1</sub> s′<sup>2</sup>) is w/(ε<sub>r</sub> s<sup>2</sup>) times
$`\varepsilon_r/(\varepsilon_{r+1}\beta_0^2\sigma_r^2)\le1`$, so ‖·‖<sub>\*</sub> does not increase.

*(S2) and (W4).* By (S2) for the given system, g−g<sub>ι</sub> = g<sub>\*</sub> − g<sub>ι</sub> + ℒξ/D<sub>0</sub> and w = (|ξ|<sup>2</sup>−η)/D<sub>0</sub><sup>2</sup>, where (ξ,η) = Tz+ζ<sup>ω</sup>, and g<sub>\*</sub>, ζ<sup>ω</sup> belong to the old family i for ι ∈ {i,r+1}, to the family k for ι = k. So
```math
g_{new}=g_{*,new}+\frac{ℒ_{new}\xi}{D_{0,new}},\quad w_{new}=\frac{|\xi|^2-\eta}{D_{0,new}^2},\qquadℒ_{new}=\Gamma^T𝒰^Tℒ,\quad D_{0,new}=D_0R\sigma_r,\quad T_{new}=T𝖯,\qquad\text{(B.19)}
```
with the same ζ<sup>ω</sup> and $`g_{*,new}=\Gamma^T𝒰^T(g_*-g_\iota)/(R\sigma_r)`$; the labels are $`g_{*,new}+ℒ_{new}c_\theta/D_{0,new}`$. The spectra of the new pieces are contained in the old ones, so (W4) holds. Also $`B_{new}=ℒ_{new}ℒ_{new}^T`$.

The change of variables x ↦ x′ multiplies the integral and all energies by the same Jacobian. Hence, if the matrices ℒ<sub>new</sub> are as required in the definition of the systems of rank r+1 (which is shown in B.8), Lemma B.5 follows from the definition of M<sub>r+1</sub>, applied to $`U_h^\flat/\sqrt{Cm_h}`$, $`U_l^\flat/\sqrt{Cm_l}`$, $`U_{h_k}^\flat/\sqrt{C_\delta m_{h_k}}`$. For r = 1 there are only the first two functions.

### B.8 The matrices

**From rank 1 to rank 2.** Here i = 1, B = diag(0,1,1), and g<sub>1</sub> = (0,g<sub>1</sub>′), g<sub>1</sub>′ ∈ 𝐑<sup>2</sup>. Write d<sub>0</sub> = (d<sub>0,1</sub>,d<sub>0</sub>′) with d<sub>0</sub>′ ∈ 𝐑<sup>2</sup>, c ≤ |d<sub>0</sub>′| ≤ C, and ê = d<sub>0</sub>′/|d<sub>0</sub>′|. We have
```math
N_0=\begin{pmatrix}1&2g_1'^T\\0&1\end{pmatrix},\quad𝒰=\begin{pmatrix}R&-2g_1'^T\\0&1\end{pmatrix},\quad𝒰^Tℒ=\begin{pmatrix}0\\1\end{pmatrix}=ℒ,\quad𝒰^TBd_0=\begin{pmatrix}0\\d_0'\end{pmatrix},\quad𝖧=\begin{pmatrix}1&0\\1&2d_0'^T\end{pmatrix}.
```
Let Γ have the columns
```math
\sigma_1\begin{pmatrix}1\\-\hat e/(2|d_0'|)\end{pmatrix},\qquad\sigma_1\begin{pmatrix}0\\\hat e/(2|d_0'|)\end{pmatrix},\qquad\begin{pmatrix}0\\\hat e^\perp\end{pmatrix}.
```
Then (B.17) holds, ‖Γ‖ ≤ C, ‖Γ<sup>−1</sup>‖ ≤ C/σ<sub>1</sub>, and ℒ<sub>new</sub> = Γ<sup>T</sup> ℒ has the rows
```math
-b^{1/2}\hat e,\quad b^{1/2}\hat e,\quad\hat e^\perp,\qquad b=\frac{\sigma_1^2}{4|d_0'|^2}.
```
This is the form required for rank 2. Since |d<sub>0</sub>′| lies in a compact subset of (0,∞) depending on p only, for given b<sub>2</sub> we can choose σ<sub>1</sub> = cb<sub>2</sub><sup>1/2</sup> such that always c(p)b<sub>2</sub> ≤ b ≤ b<sub>2</sub>. The new constants are C<sub>1</sub> = C<sub>2</sub> = 1.

**From rank 2 to rank 3.** Now V = span(e<sub>3</sub>), i ∈ {1,2}, {i,k} = {1,2}, d<sub>0</sub> = (d<sub>1</sub>,d<sub>2</sub>,d<sub>3</sub>) with c ≤ |d<sub>3</sub>| ≤ C. 𝖧 is a 3×3 matrix with the rows e<sub>1</sub>, e<sub>2</sub>, 𝗁, 𝗁 = e<sub>i</sub> + 2 𝒰<sup>T</sup> Bd<sub>0</sub>. As $`Bd_0=\big(b(d_1-d_2),-b(d_1-d_2),d_3\big)`$ and N<sub>0</sub><sup>−T</sup> = 1+O(κ<sub>2</sub>), and since R ≤ Cκ<sub>2</sub> by (B.8),
```math
𝗁_i=1+O(\kappa_2),\qquad𝗁_k=2b(d_k-d_i)+O(\kappa_2),\qquad𝗁_3=2d_3+O(\kappa_2).
```
So for small κ<sub>2</sub>, 𝖧 is invertible with ‖𝖧<sup>−1</sup>‖ ≤ C, and (B.17) holds with Γ = σ<sub>2</sub>𝖧<sup>−1</sup>. Then ℒ<sub>new</sub> = σ<sub>2</sub>ℒ<sub>1</sub> with ℒ<sub>1</sub> = 𝖧<sup>−T</sup> 𝒰<sup>T</sup> ℒ. The rows of 𝒰<sup>T</sup> ℒ = diag(..R..)N<sub>0</sub><sup>−T</sup> ℒ are
```math
\text{row }i:\ O(\kappa_2),\qquad\text{row }k:\ \pm b^{1/2}\hat e+O(\kappa_2),\qquad\text{row }3:\ \hat e^\perp+O(\kappa_2),
```
and 𝖧<sup>−T</sup> maps a matrix with the rows ℓ<sub>1</sub>, ℓ<sub>2</sub>, ℓ<sub>3</sub> to the one with the rows $`\ell_1-\frac{𝗁_1}{𝗁_3}\ell_3`$, $`\ell_2-\frac{𝗁_2}{𝗁_3}\ell_3`$, $`\frac1{𝗁_3}\ell_3`$. Hence the rows of ℒ<sub>1</sub> are
```math
\text{row }i:\ -\frac1{𝗁_3}\hat e^\perp+O(\kappa_2),\qquad\text{row }k:\ \pm b^{1/2}\hat e-\frac{𝗁_k}{𝗁_3}\hat e^\perp+O(\kappa_2),\qquad\text{row }3:\ \frac1{𝗁_3}\hat e^\perp+O(\kappa_2).
```
The minors with the rows {i,k} and {k,3} have absolute value b<sup>1/2</sup>/|𝗁<sub>3</sub>|+O(κ<sub>2</sub>). Let b<sub>\*</sub> = b<sub>\*</sub>(p,b<sub>1</sub>) be so small that ‖ℒ<sub>1</sub>‖ ≤ 1/b<sub>\*</sub> always holds and that b<sub>1</sub><sup>1/2</sup>/|𝗁<sub>3</sub>| ≥ 2b<sub>\*</sub>, and then κ<sub>2</sub> ≤ cb<sub>\*</sub> so small that these two minors are ≥ b<sub>\*</sub> in absolute value. Rename the indices: i → 1, k → 2, 3 → 3 (a permutation of the coordinates Z and
x′; the families 1 and 3 have then the constants C<sub>1</sub> = C<sub>3</sub> = 1, and the family 2 has C<sub>2</sub> = R). Then (S1) holds with σ = σ<sub>2</sub>, and (S2) is (B.19). Finally $`\|B_{new}\|\le\sigma_2^2b_*^{-2}\le\kappa`$, if σ<sub>2</sub> = σ(p,b<sub>1</sub>,κ) is small. So the new system is a special system with the parameters (κ,ε,λ,b<sub>\*</sub>,σ). □

*Order of the constants.* Rank 2: η, then μ and c<sub>1</sub>′, then ζ<sub>0</sub>, the list of the kernels M and G, H, the balls 𝒟 with C<sub>𝒟</sub>, c<sub>𝒟</sub> and b<sub>2</sub><sup>0</sup>, and L<sub>0</sub>, L<sub>1</sub> (all depending on p only); given b<sub>1</sub>, b<sub>2</sub>: b<sub>\*</sub>, then for given κ: σ<sub>2</sub>; for given ε, λ: δ, β<sub>0</sub>, then κ<sub>2</sub>, ε<sub>2</sub>, λ<sub>2</sub>. Rank 1: the same, with σ<sub>1</sub> determined by b<sub>2</sub>, and δ, β<sub>0</sub>, κ<sub>1</sub>, ε<sub>1</sub>, λ<sub>1</sub> depending also on
κ<sub>2</sub>, ε<sub>2</sub>, λ<sub>2</sub>. None of these constants depends on τ. For given τ one chooses in both ranks $`\vartheta,\nu,\tau',\omega_*,(\alpha_1,Y),H_0,H_1`$ in this order. This completes the proof of Proposition B.2 and of Proposition 2.4.

