*Working note of 30 December 2026 by another AI agent (Grok Bot using Grok Build), which was given only the statement. The paper `papers/p403-bourgain-spencer-finite-range.pdf` follows this proof. Only names of files are changed here; the hash in the reports is that of the original file. Unrefereed, not checked by a human.*

*Display version of 31 December 2026: simple formulas are written as plain text, because GitHub renders only a limited number of formulas per page. The content is unchanged.*

# The Bourgain–Spencer expansion on ℤ<sup>d</sup> at every ellipticity contrast, for every stationary law with finite range of dependence

Written by an AI agent, 29–30 December 2026. Only the statement was given to me, not the proof that exists in the project. The scheme of Sections 4–6 is that of [H]; Section 11 says what is due to others and what is new.

**Verdict: RECONSTRUCTED.** The statement is proved for all stationary laws with finite range of dependence (Theorem 1, Corollary 3; Sections 1–7). Beyond what was asked, |p|<sup>2d−η</sup> is replaced by $`|p|^{2d}\log(2+1/|p|)`$ (Theorem 2; Sections 8, 9), and this order is attained for the fields a = 1−δβ with any non-constant i.i.d. scalar field 0 ≤ β ≤ 1 and any 0 < δ ≤ δ<sub>0</sub>(d, Var β) (Theorem 4; Section 10).

## 0. Setting and results

### 0.1 Setting and conventions

Let d ≥ 2, 0 < λ ≤ 1, ρ ≥ 0. Let $`a=(a(x))_{x\inℤ^d}`$ be a random field of real symmetric d×d matrices, λ ≤ a(x) ≤ 1, whose law is invariant under translations and such that a|<sub>E</sub>, a|<sub>F</sub> are independent if dist(E,F) > ρ (Euclidean distance). By induction $`a|_{E_1},\dots,a|_{E_n}`$ are independent if the mutual distances are > ρ. For i.i.d. a(x) take ρ = 0. If λ = 1 there is nothing to prove, so let λ < 1 and
```math
q:=1-\lambda\in(0,1),\qquad b(x):=1-a(x),\qquad 0\le b(x)\le q .
```
The field is realised on the product space Ω of all such fields. $`ℱ_V=\sigma(a(x):x\in V)`$, and $`\|X\|_{L^m}=(𝔼|X|^m)^{1/m}`$ for random numbers, vectors, matrices.

* |·|: Euclidean norm of vectors, operator norm of matrices. B(x,R): closed ball in ℤ<sup>d</sup>. $`ℋ=\ell^2(ℤ^d;ℂ^d)`$, inner product linear in the second entry, basis δ<sub>x</sub> e<sub>k</sub>. ‖·‖: norm of ℋ and operator norm.
* $`\hat g(p)=\sum_xe^{-ip\cdot x}g(x)`$, p ∈ 𝕋 = (−π,π]<sup>d</sup>. A bounded operator R on ℋ commuting with translations is called a *multiplier*. The same letter denotes the operator, its symbol, $`\widehat{Rg}(p)=R(p)\hat g(p)`$, and its kernel, $`(Rg)(x)=\sum_yR(x-y)g(y)`$.
* $`\xi_i(p)=e^{ip_i}-1`$ is the symbol of ∇<sub>i</sub>, $`\overline{\xi_i(p)}`$ that of ∇<sub>i</sub><sup>\*</sup>. Δ := −∇<sup>\*</sup> ∇ has the symbol $`-|\xi(p)|^2=-\sum_i(2-2\cos p_i)`$, and $`\frac2\pi|p|\le|\xi(p)|\le|p|`$.
* K is the orthogonal projection of ℋ onto the closure of the gradients: K(p) = n(p)n(p)<sup>\*</sup>, n = ξ/|ξ|, p ≠ 0. A field F ∈ ℋ is in Ran K iff $`\xi_i\hat F_j=\xi_j\hat F_i`$, i.e. iff F = ∇u for some function u on ℤ<sup>d</sup>.
* C, c > 0 are constants depending only on d, λ, ρ and on parameters shown as indices; they may change from line to line. Operator inequalities are between self-adjoint operators.
* A *random operator* is a weakly measurable, essentially bounded family of operators on ℋ; its expectation is defined weakly. All random operators below are norm convergent series of products of b (or 1<sub>V</sub> b) and deterministic operators; if only 1<sub>V</sub> b occurs, they are ℱ<sub>V</sub>-measurable. On 𝒢 = L<sup>2</sup>(Ω; ℋ) random operators act pointwise in ω; ℋ ⊂ 𝒢 are the constants, P = 𝔼 is the projection onto them, Q = 1−P. Deterministic operators commute with P and Q, and PRP = (𝔼R)P.

### 0.2 The averaged operator

For f ∈ ℋ the solution of ∇<sup>\*</sup>(a∇u) = ∇<sup>\*</sup> f has the gradient F = ∇u ∈ Ran K determined by K(aF−f) = 0, i.e. F = (1−Kb)<sup>−1</sup>Kf. Since ‖KQb‖ ≤ q < 1, we can define on ℋ
```math
ℬ:=1-𝒜,\qquad 𝒜:=P\,b\,(1-KQb)^{-1}P=\sum_{j\ge0}𝔼\,[\,b(KQb)^j\,].\qquad(0.1)
```
This is the operator of [B, (2.5)] (up to the overall sign of that series, a misprint) and of [BL, (1.4)].

*On the definition.* The relation 𝔼[a∇u] = ℬ 𝔼[∇u] alone determines only ℬ(p)ξ(p), because 𝔼[∇u] runs through Ran K (for g ∈ Ran K take f = ℬg); if ℬ is self-adjoint, the block $`(1-K(p))ℬ(p)(1-K(p))`$ remains free. It must be fixed by a definition (otherwise it could be any bounded measurable function and the statement would be false). (0.1) is the usual definition, and the theorem is proved for the full matrix (0.1). For any other choice one still gets the expansion of ℬ(p)ξ(p), and this is all that is used in Corollary 3.

**Lemma 0.1.** ℬ is a multiplier, λ ≤ ℬ ≤ 1, $`ℬ(-p)=\overline{ℬ(p)}`$, and 𝔼[a∇u] = ℬ 𝔼[∇u] for all f ∈ ℋ.

*Proof.* Let $`(\theta_y\omega)(x)=\omega(x-y)`$, $`(\tau_yg)(x)=g(x-y)`$, $`(U_yh)(\omega)=\tau_yh(\theta_y^{-1}\omega)`$. U<sub>y</sub> is unitary on 𝒢, commutes with b, P and all multipliers, and equals τ<sub>y</sub> on ℋ. So every operator P(⋯)P formed from b, P and multipliers by sums, products, inverses and limits is a multiplier (used below without comment). KQ is an orthogonal projection, hence $`b(1-KQb)^{-1}=b^{1/2}(1-b^{1/2}KQb^{1/2})^{-1}b^{1/2}\ge0`$ and 𝒜 = 𝒜<sup>\*</sup> ≥ 0. For g ∈ ℋ let $`w=(1-KQb)^{-1}g-g`$. Then w = KQb(g+w), so Pw = 0, KQw = w and $`KQa(g+w)=w-KQb(g+w)=0`$. Hence
```math
\langle g,ℬg\rangle=\langle g,a(g+w)\rangle=\langle g+w,a(g+w)\rangle\ge\lambda(\|g\|^2+\|w\|^2).
```
K, b, P preserve real fields, so ℬ has a real kernel. Let F = ∇u, g = PF, w = QF. Applying Q to F−KbF = Kf gives w = KQb(g+w), so $`g+w=(1-KQb)^{-1}g`$ and $`𝔼[aF]=g-Pb(g+w)=ℬg`$. ∎

### 0.3 Results

**Theorem 1.** There are real matrices B<sub>α</sub>, |α| < 2d, determined by the law of a, such that for every η ∈ (0,1), with C<sub>η</sub> = C(d,λ,ρ,η),
```math
\Big|ℬ(p)-\sum_{|\alpha|<2d}B_\alpha\,\xi(p)^\alpha\Big|\le C_\eta|p|^{2d-\eta}\qquad\text{for a.e. }p\in𝕋 .
```
(For η ≥ 1 use the bound for η = ½.)

**Theorem 2.** With the same B<sub>α</sub> and C = C(d,λ,ρ), the left side is at most $`C|p|^{2d}\log(2+1/|p|)`$ for a.e. p.

**Corollary 3.** On εℤ<sup>d</sup>, 0 < ε ≤ 1, let $`\nabla_{\varepsilon,i}u(x)=\varepsilon^{-1}(u(x+\varepsilon e_i)-u(x))`$, $`\Delta_\varepsilon=-\nabla_\varepsilon^*\nabla_\varepsilon`$, $`\|f\|_\varepsilon^2=\varepsilon^d\sum_{x\in\varepsilonℤ^d}|f(x)|^2`$, and let $`\nabla_\varepsilon^*(a(\cdot/\varepsilon)\nabla_\varepsilon u_\varepsilon)=\nabla_\varepsilon^*f`$, ∇<sub>ε</sub> u<sub>ε</sub> ∈ ℓ<sup>2</sup>, for a given $`f\in\ell^2(\varepsilonℤ^d;ℂ^d)`$. Let $`v_0,\dots,v_{2d-1}`$, ∇<sub>ε</sub> v<sub>m</sub> ∈ ℓ<sup>2</sup>, be the solutions of the constant coefficient equations
```math
\nabla_\varepsilon^*B_0\nabla_\varepsilon v_0=\nabla_\varepsilon^*f,\qquad \nabla_\varepsilon^*B_0\nabla_\varepsilon v_m=-\nabla_\varepsilon^*\sum_{1\le|\alpha|\le m}B_\alpha\nabla_\varepsilon^\alpha\nabla_\varepsilon v_{m-|\alpha|}\quad(1\le m<2d).\qquad(0.2)
```
Then $`\big\|𝔼[\nabla_\varepsilon u_\varepsilon]-\sum_{m<2d}\varepsilon^m\nabla_\varepsilon v_m\big\|_\varepsilon\le C_\eta\,\varepsilon^{2d-\eta}\|(1-\Delta_\varepsilon)^df\|_\varepsilon`$. Here C<sub>η</sub> ε<sup>2d−η</sup> may be replaced by $`C\varepsilon^{2d}\log(2+1/\varepsilon)`$.

In this generality the logarithms in Theorem 2 and Corollary 3 cannot be removed, for any λ < 1: see Theorem 4 in Section 10.

Theorem 1 is proved in Sections 1–7, Corollary 3 in Section 7, Theorem 2 in Sections 8 and 9. Theorem 1 and the first bound in Corollary 3 do not depend on Sections 8–10.

**Plan.** For a length L split K = T<sub>L</sub>+KS<sub>L</sub><sup>2</sup>, $`S_L=e^{L^2\Delta}`$. The operator $`D_L=b(1-T_Lb)^{-1}`$ is a random operator localised on scale L; let $`W_L=D_L-𝔼D_L`$. An exact expansion of 𝒜 in W<sub>L</sub>, due to Y. Hu [H], has terms with two and three factors W<sub>L</sub>, which are localised on scale L by independence, and a remainder that contains four factors W<sub>L</sub> between smoothings on scale L (Sections 4, 5). In [H] the size of the smoothed W<sub>L</sub> is found from the Gaussian law of the medium. Here it is found for every stationary law with finite range of dependence (Section 3): an exact formula expresses W<sub>L′</sub> through W<sub>L</sub> for L′ > L (Lemma 2.3); independence makes the linear part of this formula small by the factor (L/L′)<sup>d/2</sup> and the quadratic part is of second order; the iteration is started by the monotonicity of L ↦ D<sub>L</sub>. Section 6 passes from the approximations at all scales to the expansion at p = 0. For Theorem 2 the loss L<sup>η</sup> is removed by telescoping over all dyadic scales (Section 8), and the approximations at the scales L and 2L are compared by an exact identity (Section 9). Section 10 is not used elsewhere.

## 1. The heat semigroup and local operators

For r ≥ 0 let $`S_r:=e^{r^2\Delta}`$, acting on each component. Then $`S_r(p)=e^{-r^2|\xi(p)|^2}`$ and $`S_rS_{r'}=S_{\sqrt{r^2+r'^2}}`$. As Δ+2d has a nonnegative kernel, so has S<sub>r</sub>, and ∑<sub>x</sub> S<sub>r</sub>(x) = 1.

**Lemma 1.1.** Let t > 0, τ = max(1,√t). With C = C(d):
(a) $`\sum_xe^{2|x|/\tau}S_{\sqrt t}(x)^2\le C\tau^{-d}`$; (b) $`\sum_xe^{|x|/(2\tau)}S_{\sqrt t}(x)\le C`$; (c) $`\sum_x|x|e^{|x|/(2\tau)}|(\nabla_i\nabla_j^*S_{\sqrt t})(x)|\le C/\tau`$.

*Proof.* Let k be the kernel of S<sub>√t</sub> (then put μ = 0) or of $`\nabla_i\nabla_j^*S_{\sqrt t}`$ (then μ = 2). Its symbol is a trigonometric polynomial times $`\exp(-t\sum_i(2-2\cos p_i))`$, entire and 2π-periodic in each variable. So k decays faster than every exponential, and e<sup>α·x</sup> k(x) has the Fourier transform k̂(p+iα), α ∈ ℝ<sup>d</sup>. Take $`\alpha\in\{-1/\tau,1/\tau\}^d`$. Since cosh s − 1 ≤ s<sup>2</sup> for |s| ≤ 1, $`\mathrm{Re}(2-2\cos(p_i+i\alpha_i))=2-2\cos p_i\cosh\alpha_i\ge2-2\cos p_i-2\alpha_i^2`$; so the exponential is at most $`e^{2td/\tau^2}e^{-t|\xi(p)|^2}\le e^{2d}e^{-4t|p|^2/\pi^2}`$. Also $`|e^{\pm i(p_i+i\alpha_i)}-1|\le e(|\xi_i(p)|+1/\tau)`$. By Parseval,
```math
\sum_xe^{2\alpha\cdot x}|k(x)|^2\le C\int_{𝕋}(|p|+1/\tau)^{2\mu}e^{-8t|p|^2/\pi^2}dp\le C\tau^{-2\mu-d}
```
(by scaling for t ≥ 1, trivially for t ≤ 1). Summing over the 2<sup>d</sup> vectors α, $`\sum_xe^{2|x|/\tau}|k(x)|^2\le C\tau^{-2\mu-d}`$. This contains (a); (b), (c) follow by Cauchy–Schwarz and $`\sum_x|x|^{2i}e^{-|x|/\tau}\le C\tau^{2i+d}`$, i = 0, 1. ∎

In particular, for L ≥ 1 and L/4 ≤ r ≤ L (so $`\frac L4\le\max(1,r)\le L`$),
```math
\sum_xe^{2|x|/L}S_r(x)^2\le CL^{-d},\qquad \sum_xe^{|x|/(2L)}S_r(x)\le C .\qquad(1.1)
```
For L ≥ 1 put
```math
T_L:=K(1-S_L^2),\qquad T_L(p)=\xi(p)\xi(p)^*\int_0^{2L^2}e^{-t|\xi(p)|^2}dt .\qquad(1.2)
```
So T<sub>L</sub>(p) is smooth on the torus, T<sub>L</sub>(0) = 0, 0 ≤ T<sub>L</sub> ≤ K, and T<sub>L</sub> ≤ T<sub>L′</sub> for L ≤ L′.

**Lemma 1.2.** There is C<sub>1</sub> = C<sub>1</sub>(d) with $`\|e^\varphi T_Le^{-\varphi}-T_L\|\le C_1\kappa`$ for all L ≥ 1, 0 ≤ κ ≤ ¼ and all bounded φ: ℤ<sup>d</sup> → ℝ with $`|\varphi(x)-\varphi(y)|\le\kappa|x-y|/L`$.

*Proof.* By (1.2) T<sub>L</sub> has the kernel $`T_L(x)_{ij}=\int_0^{2L^2}(\nabla_i\nabla_j^*S_{\sqrt t})(x)\,dt`$, and the operator in question has the kernel $`(e^{\varphi(x)-\varphi(y)}-1)T_L(x-y)`$, where $`|e^{\varphi(x)-\varphi(y)}-1|\le\frac\kappa L|x-y|e^{\kappa|x-y|/L}`$. For t ≤ 2L<sup>2</sup> we have $`\tau\le\sqrt2L`$, so κ/L ≤ 1/(2τ). By Schur's test and Lemma 1.1(c) the norm is at most $`C\frac\kappa L\int_0^{2L^2}\max(1,\sqrt t)^{-1}dt\le C_1\kappa`$. ∎

Fix $`c_1:=\min\{\frac14,\lambda/(2C_1)\}`$. A bounded function φ: ℤ<sup>d</sup> → ℝ is *L-admissible* if $`|\varphi(x)-\varphi(y)|\le c_1|x-y|/L`$. A bounded (deterministic or random) operator R on ℋ is *L-local with constant C<sub>0</sub>* if $`\|e^\varphi Re^{-\varphi}\|\le C_0`$ for all L-admissible φ (and every ω). Sums, products, adjoints (use −φ) and expectations of L-local operators are L-local; L-local operators are L′-local with the same constant if L′ ≥ L; multiplication by a bounded matrix function is L-local; T<sub>L</sub> is L-local with constant 1+C<sub>1</sub>c<sub>1</sub> ≤ 2. If 0 ≤ e(x) ≤ q are symmetric matrices, then $`\|e^\varphi T_Lee^{-\varphi}\|\le q(1+C_1c_1)\le1-\frac\lambda2`$, and therefore
```math
(1-T_Le)^{-1}\ \text{ and }\ (1-eT_L)^{-1}\ \text{ are }L\text{-local with constant }2/\lambda.\qquad(1.3)
```

**Lemma 1.3.** Let L ≥ 1, L/4 ≤ r ≤ L, $`s_x^k:=S_r\delta_xe_k`$, and let R, R′ be L-local with constant C<sub>0</sub>.
(i) $`\|1_ER1_F\|\le C_0e^{-c_1\,\mathrm{dist}(E,F)/L}`$ for E, F ⊂ ℤ<sup>d</sup>.
(ii) $`|\langle s_x^k,Rs_y^l\rangle|\le CC_0L^{-d}e^{-c_1|x-y|/L}`$.
(iii) If $`B(x,R_0)\subset V\subsetℤ^d`$, then $`|\langle s^k_x,R\,1_{V^c}R's_y^l\rangle|\le CC_0^2L^{-d}e^{-c_1(R_0+|x-y|)/(2L)}`$.
(iv) Let R be a multiplier with $`\|1_ER1_F\|\le C_0e^{-c_0\,\mathrm{dist}(E,F)/L}`$ for all E, F. Then its symbol is smooth on the torus, and $`\sup_p|\partial^\alpha R(p)|\le C'(C''L)^{|\alpha|}|\alpha|!`$ for all α, where C′, C″ depend only on d, C<sub>0</sub>, c<sub>0</sub>.

*Proof.* (i) Let $`\varphi=c_1\min(\mathrm{dist}(\cdot,E),N)/L`$. Then $`1_ER1_F=1_E(e^{-\varphi}Re^\varphi)e^{-\varphi}1_F`$. Let N → ∞.
(ii) By (1.1) $`\|e^{c_1|\cdot-x|/L}s_x^k\|\le CL^{-d/2}`$. Let $`\varphi=c_1\min(|\cdot-x|,N)/L`$, N ≥ |x−y|. Then $`\langle s_x^k,Rs_y^l\rangle=\langle e^\varphi s_x^k,(e^{-\varphi}Re^\varphi)e^{-\varphi}s_y^l\rangle`$, and $`\varphi(z)\ge c_1(|x-y|-|z-y|)/L`$ gives $`\|e^{-\varphi}s_y^l\|\le CL^{-d/2}e^{-c_1|x-y|/L}`$.
(iii) With the same φ, $`N\ge\max(R_0,|x-y|)`$, the quantity is $`\langle e^\varphi R^*s_x^k,1_{V^c}e^{-\varphi}R's_y^l\rangle`$. Here $`\|e^\varphi R^*s_x^k\|\le C_0\|e^\varphi s_x^k\|\le CC_0L^{-d/2}`$. On V<sup>c</sup>, $`e^{-\varphi}\le e^{-c_1R_0/(2L)}e^{-\varphi/2}`$, and $`\|e^{-\varphi/2}R's_y^l\|\le C_0\|e^{-\varphi/2}s_y^l\|\le CC_0L^{-d/2}e^{-c_1|x-y|/(2L)}`$.
(iv) The kernel decays exponentially, so $`R(p)=\sum_xR(x)e^{-ip\cdot x}`$ is smooth, and ∂<sup>α</sup> R(p) is the symbol of the operator R<sup>(α)</sup> with kernel $`(-i(x-y))^\alpha R(x-y)`$. Let $`Q_i=L(i+[0,1)^d)\capℤ^d`$, i ∈ ℤ<sup>d</sup>. For x ∈ Q<sub>i</sub>, y ∈ Q<sub>j</sub> write $`x_m-y_m=L(i_m-j_m)+x'_m-y'_m`$ with x′<sub>m</sub>, y′<sub>m</sub> ∈ [0,L). Multiplication by x<sub>m</sub>′ from the left and by y′<sub>m</sub> from the right has norm ≤ L. So $`\|1_{Q_i}R^{(\alpha)}1_{Q_j}\|\le(L(|i-j|+2))^{|\alpha|}C_0e^{-c_0(|i-j|/\sqrt d-1)}`$. With $`s^m\le m!(2/c)^me^{cs/2}`$ for s = |i−j|+2, c = c<sub>0</sub>/√d, and Schur's test for the blocks the claim follows. ∎

## 2. The operators D<sub>L</sub> and a moment inequality

For L ≥ 1, V ⊂ ℤ<sup>d</sup> let
```math
D_L:=b(1-T_Lb)^{-1}=(1-bT_L)^{-1}b,\quad D_{L,V}:=1_Vb(1-T_L1_Vb)^{-1},\quad M_L:=𝔼D_L,\quad W_L:=D_L-M_L .
```
By (1.3) they are L-local with constant 4/λ. D<sub>L,V</sub> is ℱ<sub>V</sub>-measurable, M<sub>L</sub> is a multiplier, and multiplying out one checks
```math
D_L-D_{L,V}=(1-bT_L)^{-1}\,1_{V^c}b\,(1-T_L1_Vb)^{-1}.\qquad(2.1)
```

**Lemma 2.1.** For every realisation 0 ≤ D<sub>L</sub> ≤ q/λ, 0 ≤ D<sub>L,V</sub> ≤ q/λ, $`0\le S_LKD_LKS_L\le qK`$. The first and third bound also hold for M<sub>L</sub>; in particular $`0\le S_L(p)^2\,n(p)^*M_L(p)n(p)\le q`$.

*Proof.* For symmetric 0 ≤ e(x) ≤ q let $`D(e)=e(1-T_Le)^{-1}=e^{1/2}(1-e^{1/2}T_Le^{1/2})^{-1}e^{1/2}\ge0`$. If e ≤ e′ and e<sub>s</sub> = e+s(e′−e), then $`\frac{d}{ds}D(e_s)=(1-e_sT_L)^{-1}(e'-e)(1-T_Le_s)^{-1}\ge0`$, since the outer factors are adjoint to each other. So $`0\le D(e)\le D(q)=q(1-qT_L)^{-1}`$, a multiplier with the symbol $`q(1-K)+\frac{q}{1-q+qS_L^2}K\le\frac q\lambda`$. Further $`S_LKD(q)KS_L=\frac{qS_L^2}{1-q+qS_L^2}K\le qK`$, because $`1-q+qS_L^2-S_L^2=(1-q)(1-S_L^2)\ge0`$. ∎

**The kernels Z<sub>L</sub>.** Let $`Z_L(x,y)\inℂ^{d\times d}`$ be the kernel of $`S_{L/2}W_LS_{L/2}`$, i.e. $`Z_L(x,y)_{kl}=\langle S_{L/2}\delta_xe_k,W_LS_{L/2}\delta_ye_l\rangle`$, and Z<sub>L,V</sub>(x,y) the kernel of $`S_{L/2}(D_{L,V}-M_L)S_{L/2}`$, which is ℱ<sub>V</sub>-measurable. (W<sub>L</sub> itself is not small. We shall see that Z<sub>L</sub> is.)

**Lemma 2.2.** There are C<sub>2</sub> ≥ 1, c<sub>2</sub> ∈ (0,⅛], depending on d, λ, such that for all L ≥ 1, x, y, V and every realisation
```math
|Z_L(x,y)|,|Z_{L,V}(x,y)|\le C_2L^{-d}e^{-c_2|x-y|/L};\quad |Z_L(x,y)-Z_{L,V}(x,y)|\le C_2L^{-d}e^{-c_2(R+|x-y|)/L}\ \text{ if }B(x,R)\subset V .
```
*Proof.* Lemma 1.3(ii), (iii) with r = L/2, and (2.1). ∎

**Lemma 2.3 (change of scale).** Let 1 ≤ L < L′, $`\Pi:=T_{L'}-T_L=(S_L^2-S_{L'}^2)K\ge0`$, and write D, M, W for D<sub>L</sub>, M<sub>L</sub>, W<sub>L</sub> and D′ = D<sub>L′</sub>. Then
```math
D'=D+D\Pi D'=D+D'\Pi D,\qquad D'\ge D+D\Pi D.\qquad(2.2)
```
The multiplier A := (1−MΠ)<sup>−1</sup> exists, ‖A‖ ≤ λ<sup>−2</sup>, $`|A(p)-1|\le\lambda^{-2}(S_L(p)^2-S_{L'}(p)^2)`$, and with Γ := Π+ΠD′Π
```math
D'=AM+AWA^*+AW\,\Gamma\,WA^*,\qquad 0\le\Gamma\le\lambda^{-1}\Pi\le\lambda^{-1}S_L^2,\qquad(2.3)
```
```math
W_{L'}=AWA^*+AW\Gamma WA^*-𝔼[AW\Gamma WA^*].\qquad(2.4)
```

*Proof.* $`(1-bT_L)(D'-D)(1-T_{L'}b)=(1-bT_L)b-b(1-T_{L'}b)=b\Pi b`$, so D′−D = DΠD′, and = D′ΠD by taking adjoints. Inserting the second formula into the first, $`D'=D+D\Pi D+D\Pi D'\Pi D\ge D+D\Pi D`$. Let $`\gamma(p):=\mathrm{tr}(\Pi(p)M(p))=(S_L^2-S_{L'}^2)n^*Mn\in[0,q]`$ (Lemma 2.1). As Π(p) has rank one, (MΠ)<sup>2</sup> = γMΠ, so $`A=1+(1-\gamma)^{-1}M\Pi`$, $`|A-1|\le\lambda^{-1}\frac q\lambda(S_L^2-S_{L'}^2)`$ and $`\|A\|\le1+q/\lambda^2\le\lambda^{-2}`$. Insert D = M+W into D′ = D+DΠD′: $`(1-M\Pi)D'=M+W(1+\Pi D')`$, i.e.
```math
D'=AM+AW(1+\Pi D'),\qquad\text{and, by adjoints, }\ D'=MA^*+(1+D'\Pi)WA^* .
```
Using the second formula in 1+ΠD′ we get $`1+\Pi D'=(1+\Pi MA^*)+(\Pi+\Pi D'\Pi)WA^*=A^*+\Gamma WA^*`$, since (1−ΠM)A<sup>\*</sup> = 1. This proves the formula in (2.3). As 0 ≤ D′ ≤ q/λ and ‖Π<sup>1/2</sup>‖ ≤ 1, $`0\le\Gamma=\Pi^{1/2}(1+\Pi^{1/2}D'\Pi^{1/2})\Pi^{1/2}\le(1+q/\lambda)\Pi=\lambda^{-1}\Pi`$. Finally subtract the expectation, using 𝔼[AWA<sup>\*</sup>] = 0. ∎

**Lemma 2.4.** Let L ≥ 1, L′ ≥ 2L, A as in Lemma 2.3, $`\frac{\sqrt3}4L'\le r\le L'`$, Ψ := A<sup>\*</sup> S<sub>r</sub>. Then $`|\Psi(p)|\le Ce^{-cL'^2|p|^2}`$, and $`|\Psi(x)|\le C_NL'^{-d}(1+|x|/L')^{-N}`$ for every N. Moreover $`|\partial^\alpha A(p)|\le C_\alpha L'^{|\alpha|}`$. The constants do not depend on L, L′.

*Proof.* By Lemma 1.3(i), (iv) the symbols M<sub>L</sub>, T<sub>L</sub>, T<sub>L′</sub> have derivatives of order α bounded by C<sub>α</sub> L′<sup>|α|</sup>; hence so have Π and $`\gamma=\mathrm{tr}(\Pi M_L)\in[0,q]`$, and also $`A^*=1+(1-\gamma)^{-1}\Pi M_L`$, because 1−γ ≥ λ. For h(p) := |ξ(p)|<sup>2</sup> we have $`|\partial_ih|=2|\sin p_i|\le2h^{1/2}`$, and the derivatives of order ≥ 2 are bounded by 2. As r ≥ √3/2, $`|\partial^\alpha e^{-r^2h}|\le C_\alpha r^{|\alpha|}(1+r^2h)^{|\alpha|}e^{-r^2h}\le C_\alpha L'^{|\alpha|}e^{-r^2h/2}`$. So $`|\partial^\alpha\Psi(p)|\le C_\alpha L'^{|\alpha|}e^{-cL'^2|p|^2}`$, and integration by parts on the torus gives $`|x^\alpha\Psi(x)|\le C_\alpha L'^{|\alpha|-d}`$. ∎

**Lemma 2.5 (moments of sums).** Let 2 ≤ m < ∞, L ≥ 1, 0 ≤ ϕ ≤ 1, 0 < θ < 1. Let $`(X_z)_{z\inℤ^d}`$ be complex random variables and α<sub>z</sub> ≥ 0 numbers such that
(1) 𝔼X<sub>z</sub> = 0 and $`\|X_z\|_{L^m}\le\phi\,\alpha_z`$;
(2) for every R ≥ 0 there is an ℱ<sub>B(z,R)</sub>-measurable X<sub>z,R</sub> with $`\|X_z-X_{z,R}\|_{L^m}\le\alpha_z(1+R/L)^{-d/\theta}`$.
Then for all (β<sub>z</sub>) with $`\sum_z|\beta_z|\alpha_z<\infty`$ (for instance if β, α ∈ ℓ<sup>2</sup>)
```math
\Big\|\sum_z\beta_zX_z\Big\|_{L^m}\le C\,\phi^{1-\theta}L^{d/2}\Big(\sum_z|\beta_z|^2\alpha_z^2\Big)^{1/2},\qquad C=C(d,\rho,m,\theta).
```
If the bound in (2) is $`\alpha_ze^{-c_0R/L}`$, c<sub>0</sub> > 0, the conclusion holds with $`C=C(d,\rho,m,\theta,c_0)`$: replace α<sub>z</sub> by Cα<sub>z</sub>.

*Proof.* By absolute convergence in L<sup>m</sup> we may assume that only finitely many β<sub>z</sub> are nonzero. If $`U_1,\dots,U_n\in L^m`$ are independent and centred, then
```math
\Big\|\sum_iU_i\Big\|_{L^m}\le C_m\Big(\sum_i\|U_i\|_{L^m}^2\Big)^{1/2}.\qquad(2.5)
```
Indeed, let the U<sub>i</sub> be real, let (U<sub>i</sub>′) be an independent copy and ϵ<sub>i</sub> independent signs. Then $`𝔼|\sum U_i|^m\le𝔼|\sum(U_i-U_i')|^m=𝔼|\sum\epsilon_i(U_i-U_i')|^m\le2^m𝔼|\sum\epsilon_iU_i|^m\le C_m𝔼(\sum U_i^2)^{m/2}`$ by Khinchine's inequality, and $`\|\sum U_i^2\|_{L^{m/2}}\le\sum\|U_i\|_{L^m}^2`$.

Let R<sub>n</sub> = 2<sup>n</sup> L, $`𝔼^z_n=𝔼[\,\cdot\,|ℱ_{B(z,R_n)}]`$, $`Y_{z,0}=𝔼_0^zX_z`$, $`Y_{z,n}=𝔼_n^zX_z-𝔼_{n-1}^zX_z`$ for n ≥ 1. By (2) $`\|X_z-𝔼_n^zX_z\|_{L^m}\le2\|X_z-X_{z,R_n}\|_{L^m}\le2\alpha_z2^{-nd/\theta}`$. So $`X_z=\sum_{n\ge0}Y_{z,n}`$ in L<sup>m</sup>, $`\|Y_{z,0}\|_{L^m}\le\phi\alpha_z`$ and, for n ≥ 1, $`\|Y_{z,n}\|_{L^m}\le\min(2\phi\alpha_z,4\alpha_z2^{-(n-1)d/\theta})`$; as $`\min(s,t)\le s^{1-\theta}t^\theta`$, $`\|Y_{z,n}\|_{L^m}\le C\phi^{1-\theta}\alpha_z2^{-nd}`$ for n ≥ 0.

Fix n. Divide ℤ<sup>d</sup> into the cells $`R_n(i+[0,1)^d)\capℤ^d`$, i ∈ ℤ<sup>d</sup>, which have at most (2R<sub>n</sub>)<sup>d</sup> points, and the indices i into the classes modulo N := ⌈ρ⌉+4. Different cells of one class have distance ≥ (N−1)R<sub>n</sub>; their R<sub>n</sub>-neighbourhoods have distance ≥ (N−3)R<sub>n</sub> > ρ. So for i in one class the variables $`U_i=\sum_{z\in\text{cell }i}\beta_zY_{z,n}`$ are independent and centred. By (2.5) and by Cauchy–Schwarz inside the cells and over the N<sup>d</sup> classes,
```math
\Big\|\sum_z\beta_zY_{z,n}\Big\|_{L^m}\le C(2^nL)^{d/2}\Big(\sum_z|\beta_z|^2\|Y_{z,n}\|_{L^m}^2\Big)^{1/2}\le C2^{-nd/2}\,\phi^{1-\theta}L^{d/2}\Big(\sum_z|\beta_z|^2\alpha_z^2\Big)^{1/2}.
```
Sum over n. ∎

## 3. The size of the fluctuations of D<sub>L</sub>

For 2 ≤ m < ∞, L ≥ 1 let
```math
f_m(L):=C_2^{-1}L^d\sup_{x,y}\|Z_L(x,y)\|_{L^m}\in[0,1].
```
Since $`\|X\|_{L^m}\le\|X\|_{L^m}^{1-\theta}\|X\|_{L^\infty}^\theta`$, Lemma 2.2 gives
```math
\|Z_L(x,y)\|_{L^m}\le C_2L^{-d}f_m(L)^{1-\theta}e^{-c_2\theta|x-y|/L}\qquad(0\le\theta\le1).\qquad(3.1)
```

**One step L → L′ ≥ 2L.** Let $`r=\frac12\sqrt{L'^2-L^2}\in[\frac{\sqrt3}4L',\frac12L']`$, so that $`S_{L'/2}=S_{L/2}S_r`$. Let A, Π, Γ be as in Lemma 2.3 and Ψ = A<sup>\*</sup> S<sub>r</sub> as in Lemma 2.4, so $`A^*S_{L'/2}=S_{L/2}\Psi`$. Let $`w(z)=(1+|z|/L')^{-d-1}`$; then $`\sum_zw(z)\le CL'^d`$. For y ∈ ℤ<sup>d</sup>, l ≤ d let
```math
\zeta^{y,l}:=S_{L/2}W_LS_{L/2}\Psi\delta_ye_l,\qquad \zeta_z^{y,l}=\sum_{z'}Z_L(z,z')\Psi(z'-y)e_l\inℂ^d .
```
By (2.4)
```math
Z_{L'}(x,y)_{kl}=\sum_z\langle\Psi(z-x)e_k,\zeta_z^{y,l}\rangle+\Theta-𝔼\Theta,\qquad \Theta=\Theta_{xy}^{kl}:=\langle W_LS_{L/2}\Psi\delta_xe_k,\,\Gamma\,W_LS_{L/2}\Psi\delta_ye_l\rangle .\qquad(3.2)
```
By (2.3) and $`S_L=S_{\sqrt3L/2}S_{L/2}`$,
```math
|\Theta_{xy}^{kl}|\le\tfrac1{2\lambda}\big(\bar\Theta^{x,k}+\bar\Theta^{y,l}\big),\quad \bar\Theta^{y,l}:=\langle W_LS_{L/2}\Psi\delta_ye_l,\Pi W_LS_{L/2}\Psi\delta_ye_l\rangle\le\|S_LW_LS_{L/2}\Psi\delta_ye_l\|^2\le\sum_z|\zeta_z^{y,l}|^2 .\qquad(3.3)
```
Let $`\zeta_{z,R}^{y,l}:=\sum_{z'}Z_{L,B(z,R)}(z,z')\Psi(z'-y)e_l`$, which is ℱ<sub>B(z,R)</sub>-measurable. Then 𝔼ζ<sub>z</sub><sup>y,l</sup> = 0 and
```math
|\zeta_z^{y,l}|,|\zeta_{z,R}^{y,l}|\le\frac{Cw(z-y)}{L'^d},\quad |\zeta^{y,l}_z-\zeta^{y,l}_{z,R}|\le\frac{Cw(z-y)}{L'^d}e^{-c_2R/L},\quad \|\zeta_z^{y,l}\|_{L^m}\le\frac{C_\theta w(z-y)}{L'^d}f_m(L)^{1-\theta}\ \ (0<\theta\le1).\qquad(3.4)
```
Indeed $`|\Psi(z'-y)|\le CL'^{-d}w(z'-y)\le CL'^{-d}w(z-y)(1+|z-z'|/L)^{d+1}`$, and $`\sum_{z'}L^{-d}e^{-\kappa|z-z'|/L}(1+|z-z'|/L)^{d+1}\le C_\kappa`$. Now use Lemma 2.2 and (3.1).

**Proposition 3.1.** For 2 ≤ m < ∞, θ ∈ (0,1) there is $`C_*=C_*(d,\lambda,\rho,m,\theta)\ge1`$ such that for all L ≥ 1, L′ ≥ 2L
```math
f_m(L')\le C_*\Big((L/L')^{d/2}f_m(L)^{1-\theta}+f_m(L)^{2-\theta}\Big).
```

*Proof.* Let θ′ = θ/2, ϕ = f<sub>m</sub>(L)<sup>1−θ′</sup>; as f<sub>m</sub> ≤ 1 and (1−θ′)<sup>2</sup> ≥ 1−θ, $`\phi^{1-\theta'}\le f_m(L)^{1-\theta}`$. Write ζ<sub>z</sub> = ζ<sub>z</sub><sup>y,l</sup>.
*Linear term.* By (3.4) with θ′ for θ, the components of ζ<sub>z</sub> satisfy the hypotheses of Lemma 2.5 with this ϕ, with $`\alpha_z=C_\theta L'^{-d}w(z-y)`$ and with θ′ for θ. So the first term in (3.2) has L<sup>m</sup> norm at most
```math
C_\theta\phi^{1-\theta'}L^{d/2}\Big(\sum_zL'^{-4d}w(z-x)^2w(z-y)^2\Big)^{1/2}\le C_\theta f_m(L)^{1-\theta}(L/L')^{d/2}L'^{-d}.
```
*Quadratic term.* By (3.3) $`\|\Theta-𝔼\Theta\|_{L^m}\le2\|\Theta\|_{L^m}\le\frac2\lambda\sup_{y,l}\|\sum_z|\zeta_z^{y,l}|^2\|_{L^m}`$. First, $`\sum_z𝔼|\zeta_z|^2\le C_\theta\phi^2L'^{-2d}\sum_zw(z-y)^2\le C_\theta f_m(L)^{2-\theta}L'^{-d}`$. Second, $`X_z:=|\zeta_z|^2-𝔼|\zeta_z|^2`$ is centred, $`\|X_z\|_{L^m}\le2\|\zeta_z\|_{L^\infty}\|\zeta_z\|_{L^m}\le C_\theta\phi\,(L'^{-d}w(z-y))^2`$, and $`X_{z,R}:=|\zeta_{z,R}|^2-𝔼|\zeta_z|^2`$ satisfies $`|X_z-X_{z,R}|\le C(L'^{-d}w(z-y))^2e^{-c_2R/L}`$. Lemma 2.5 with β<sub>z</sub> = 1, $`\alpha_z=C_\theta(L'^{-d}w(z-y))^2`$ gives
```math
\Big\|\sum_zX_z\Big\|_{L^m}\le C_\theta\phi^{1-\theta'}L^{d/2}\Big(\sum_zL'^{-4d}w(z-y)^4\Big)^{1/2}\le C_\theta f_m(L)^{1-\theta}(L/L')^{d/2}L'^{-d}. \qquad∎
```

**Proposition 3.2 (start).** For every δ ∈ (0,½] there is L<sub>0</sub> ∈ [1,C<sub>δ</sub>] with $`f_m(L_0)\le C_m\delta^{1/m}`$ for all 2 ≤ m < ∞.

*Proof.* Let Λ = 1/δ ≥ 2, J = ⌈1/δ⌉, ℓ<sub>j</sub> = Λ<sup>j</sup>. For 0 ≤ j < J let $`\Pi_j=T_{\ell_{j+1}}-T_{\ell_j}`$, and let 𝒦<sub>j</sub> ≥ 0 be the symbol of the multiplier $`𝔼[W_{\ell_j}\Pi_jW_{\ell_j}]`$. By (2.2)
```math
M_{\ell_{j+1}}-M_{\ell_j}\ge𝔼[D_{\ell_j}\Pi_jD_{\ell_j}]=M_{\ell_j}\Pi_jM_{\ell_j}+𝔼[W_{\ell_j}\Pi_jW_{\ell_j}].
```
All these symbols are continuous (Lemma 1.3), so the inequality holds at p = 0, where Π<sub>j</sub>(0) = 0. Summing the traces and using Lemma 2.1, $`\sum_{j<J}\,\mathrm{tr}\,𝒦_j(0)\le\mathrm{tr}\,M_{\ell_J}(0)\le dq/\lambda`$. So there is j < J with $`\mathrm{tr}\,𝒦_j(0)\le dq/(\lambda J)\le C\delta`$. Let
```math
L=\ell_j,\qquad L'=\Lambda L=\ell_{j+1},\qquad L''=\Lambda^2L\le\Lambda^{J+1}=:C_\delta .
```
W<sub>L</sub> Π<sub>j</sub> W<sub>L</sub> is L′-local with a constant C, so Lemma 1.3(i), (iv) gives |∂<sub>p</sub> 𝒦<sub>j</sub>| ≤ CL′ and
```math
|𝒦_j(p)|\le C\delta+CL'|p| .\qquad(3.5)
```
Now consider the step L → L″: in (3.2)–(3.4) replace L′ by L″; Ψ, w, ζ, Π = T<sub>L″</sub>−T<sub>L</sub> refer to this step. We estimate (3.2) in L<sup>1</sup>(Ω). The linear term is at most $`C(L/L'')^{d/2}L''^{-d}\le C\delta L''^{-d}`$, by Lemma 2.5 with m = 2, ϕ = 1, θ = ½, as in the last proof. For the quadratic term we need 𝔼Θ̄<sup>y,l</sup>. Since $`\Pi=\Pi_j+(S_{L'}^2-S_{L''}^2)K\le\Pi_j+S_{L'}^2`$, with the deterministic field $`G:=S_{L/2}\Psi\delta_ye_l`$
```math
𝔼\bar\Theta^{y,l}\le\langle G,𝔼[W_L\Pi_jW_L]G\rangle+𝔼\|S_{L'}W_LG\|^2 .
```
By Lemma 2.4 $`|\hat G(p)|\le Ce^{-cL''^2|p|^2}`$, so by (3.5) the first term is at most $`C\int(\delta+L'|p|)e^{-2cL''^2|p|^2}dp\le C(\delta+L'/L'')L''^{-d}\le C\delta L''^{-d}`$. In the second term $`S_{L'}W_LG=S_{r'}\zeta^{y,l}`$ with $`r'^2=L'^2-L^2/4\ge\frac{15}{16}L'^2`$. By (3.4) and Lemma 2.5 (m = 2, ϕ = 1), $`𝔼|(S_{r'}\zeta^{y,l})(x)|^2\le CL^d\sum_zS_{r'}(x-z)^2L''^{-2d}w(z-y)^2`$; summing over x and using (1.1), $`𝔼\|S_{L'}W_LG\|^2\le CL^dL'^{-d}L''^{-d}\le C\delta L''^{-d}`$. Altogether $`𝔼|Z_{L''}(x,y)|\le C\delta L''^{-d}`$. As $`|Z_{L''}|\le C_2L''^{-d}`$, it follows that $`\|Z_{L''}(x,y)\|_{L^m}\le C\delta^{1/m}L''^{-d}`$. So L<sub>0</sub> := L″ has the required property. ∎

**Proposition 3.3.** For 2 ≤ m < ∞ and η > 0 there is C = C(d,λ,ρ,m,η) with $`f_m(L)\le CL^{-d/2+\eta}`$ for all L ≥ 1.

*Proof.* Let θ ∈ (0,⅛], $`\frac{3d}2\theta\le\eta`$, C<sub>\*</sub> from Proposition 3.1, $`\delta_0:=\min\{2^{-d/2},(2C_*)^{-1/\theta}\}`$. By Proposition 3.2 there is L<sub>0</sub> ≤ C with f<sub>m</sub>(L<sub>0</sub>) ≤ δ<sub>0</sub>. Put ϕ<sub>0</sub> = δ<sub>0</sub> and for k ≥ 0
```math
\phi_{k+1}=2C_*\phi_k^{2-\theta},\qquad L_{k+1}=\phi_k^{-2/d}L_k .
```
By induction 2C<sub>\*</sub> ϕ<sub>k</sub><sup>θ</sup> ≤ 1, so $`\phi_{k+1}\le\phi_k^{2-2\theta}\le\phi_k\le\delta_0`$ and L<sub>k+1</sub> ≥ 2L<sub>k</sub>. Moreover f<sub>m</sub>(L<sub>k</sub>) ≤ ϕ<sub>k</sub>: since $`(L_k/L_{k+1})^{d/2}=\phi_k`$, Proposition 3.1 gives $`f_m(L_{k+1})\le C_*(\phi_k\phi_k^{1-\theta}+\phi_k^{2-\theta})=\phi_{k+1}`$. For ψ<sub>k</sub> = log(1/ϕ<sub>k</sub>) we have $`\psi_{k+1}\ge(2-2\theta)\psi_k`$, hence
```math
\log\frac{L_k}{L_0}=\frac2d\sum_{i< k}\psi_i\le\frac2d\psi_k\sum_{i\ge1}(2-2\theta)^{-i}=\frac{2\psi_k}{d(1-2\theta)},\qquad\text{i.e. }\ \phi_k\le(L_k/L_0)^{-\frac d2(1-2\theta)} .
```
Let L ≥ 2L<sub>0</sub> and choose k with $`2L_k\le L<2L_{k+1}`$. Then $`\phi_k=(L_k/L_{k+1})^{d/2}\le(2L_k/L)^{d/2}`$, and Proposition 3.1 gives
```math
f_m(L)\le C_*\big((L_k/L)^{d/2}+\phi_k\big)\phi_k^{1-\theta}\le C(L_k/L)^{d/2}(L_k/L_0)^{-\frac d2(1-2\theta)(1-\theta)}\le C(L/L_0)^{-\frac d2(1-3\theta)} .
```
For 1 ≤ L < 2L<sub>0</sub> use f<sub>m</sub> ≤ 1. ∎

## 4. The expansion with four fluctuation factors

Fix L ≥ 1 and write S, T, D, M, W for $`S_L,T_L,D_L,M_L,W_L`$. The algebra up to Lemma 4.1 is that of [H, Section 2]. On 𝒢 let X := KSQ = X<sup>\*</sup>. Since K = T+KS<sup>2</sup> and X<sup>2</sup> = KS<sup>2</sup>Q,
```math
KQ=T-TP+X^2 .\qquad(4.1)
```
By Lemma 2.1 0 ≤ XDX ≤ q, 0 ≤ XMX ≤ q. Let ℛ = (1−XDX)<sup>−1</sup>, $`ℛ_0=(1-XMX)^{-1}`$; so 1 ≤ ℛ ≤ λ<sup>−1</sup>. Define the multipliers
```math
U(p)=\frac{K(p)}{1-S(p)^2n(p)^*M(p)n(p)},\qquad H=SUS,\qquad 0\le U\le\lambda^{-1},
```
and on ℋ
```math
𝒞:=P(D+DXℛXD)P,\qquad \widetilde{𝒞}:=M+𝔼[WHW]+𝔼[WHWHW].
```
Both are self-adjoint multipliers, bounded by a constant independent of L.

**Lemma 4.1.** (a) 𝒜 = 𝒞(1−T𝒜). (b) For g ∈ ℋ, $`\langle g,(𝒞-\widetilde{𝒞})g\rangle=\langle Yg,ℛYg\rangle_{𝒢}`$ with Yg := XWQHWg.

*Proof.* (a) Let $`h=b(1-KQb)^{-1}g`$. Then Ph = 𝒜g and h = b(g+KQh). By (4.1) $`(1-bT)h=b(g-T𝒜g+X^2h)`$, so $`h=D(g-T𝒜g)+DX^2h`$. Applying X, $`Xh=XD(g-T𝒜g)+XDX\,Xh`$, so $`Xh=ℛXD(g-T𝒜g)`$. Insert this into the formula for h and apply P; note that g−T𝒜g ∈ ℋ.
(b) First, Xℛ<sub>0</sub>X = QH. Both sides vanish on Ran P; on Ran Q the left side is $`KS(1-KSMSK)^{-1}SK`$, and since KMK = (n<sup>\*</sup> Mn)K, its symbol is $`S^2K/(1-S^2n^*Mn)=H(p)`$. As PX = XP = 0 and M commutes with P, PDX = PWX and XDP = XWP; so 𝒞 = M+PWXℛXWP. Let $`𝒱=XWX=ℛ_0^{-1}-ℛ^{-1}`$. Then ℛ = ℛ<sub>0</sub>+ℛ<sub>0</sub>𝒱ℛ and ℛ = ℛ<sub>0</sub>+ℛ𝒱ℛ<sub>0</sub>, so
```math
ℛ=ℛ_0+ℛ_0𝒱ℛ_0+ℛ_0𝒱ℛ𝒱ℛ_0 .
```
Since PWP = 0, PWQ = PW on 𝒢 and $`QHWP=HQWP=HWP`$. So the first two terms contribute PWQHWP = 𝔼[WHW] and $`PWQHWQHWP=𝔼[WHWHW]`$. In the third term $`𝒱ℛ_0XWP=XW(Xℛ_0X)WP=XWQHWP=Y`$, and the term is Y<sup>\*</sup> ℛY. ∎

**Proposition 4.2.** For η ∈ (0,1) and L ≥ 1: $`0\le𝒞(p)-\widetilde{𝒞}(p)\le C_\eta L^{-2d+\eta}`$ for a.e. |p| ≤ 1/L.

*Proof.* Let g ∈ ℋ, ĝ supported in |p| ≤ 1/L. There S(p) ≥ e<sup>−1</sup>, so g = Sh with ‖h‖ ≤ e‖g‖. By Lemma 4.1 $`0\le\langle g,(𝒞-\widetilde{𝒞})g\rangle\le\lambda^{-1}\|Yg\|_{𝒢}^2`$. As $`𝒞-\widetilde{𝒞}`$ is a multiplier, it suffices to show $`\|Yg\|_{𝒢}\le C_\eta L^{-d+\eta/2}\|h\|`$. Put v := SWSh. Then 𝔼v = 0, $`QHWg=SUQv=SUv`$ and Yg = KQ(SWS)Uv, so
```math
\|Yg\|_{𝒢}\le\|(SWS)Uv\|_{𝒢}.\qquad(4.2)
```
Let f = f<sub>4</sub>(L), θ ∈ (0,1), and recall $`S=S_{L/2}S_{\sqrt3L/2}`$.

*Step 1.* The kernel of $`SWS=S_{\sqrt3L/2}(S_{L/2}WS_{L/2})S_{\sqrt3L/2}`$ satisfies, by (3.1) and (1.1), $`\|(SWS)(x,y)\|_{L^4}\le\kappa(x-y)`$ with $`\kappa(x)=C_\theta L^{-d}f^{1-\theta}e^{-c_2\theta|x|/L}`$. For every random field h′, whether or not it depends on W, Hölder's inequality in Ω and Young's inequality give
```math
\|(SWS)h'\|_{𝒢}\le\Big\|\sum_y\kappa(\cdot-y)\|h'(y)\|_{L^4}\Big\|_{\ell^2}\le C_\theta f^{1-\theta}\Big(\sum_y\|h'(y)\|_{L^4}^2\Big)^{1/2}.\qquad(4.3)
```
*Step 2.* $`v=S_{\sqrt3L/2}\tilde v`$ with $`\tilde v=(S_{L/2}WS_{L/2})\tilde h`$, $`\tilde h=S_{\sqrt3L/2}h`$. So $`(Uv)(y)=\sum_zU_L(y-z)\tilde v(z)`$ with $`U_L:=US_{\sqrt3L/2}`$, and
```math
\sum_x|U_L(x)|^2\le C\int_{𝕋}|U(p)|^2e^{-\frac32L^2|\xi(p)|^2}dp\le CL^{-d}.\qquad(4.4)
```
Let $`\alpha_z=C_\theta\sum_{z'}L^{-d}e^{-c_2\theta|z-z'|/L}|\tilde h(z')|`$. By (3.1) and Lemma 2.2, $`\tilde v(z)=\sum_{z'}Z_L(z,z')\tilde h(z')`$ satisfies the hypotheses of Lemma 2.5 with m = 4, ϕ = f<sup>1−θ</sup> and the approximations $`\sum_{z'}Z_{L,B(z,R)}(z,z')\tilde h(z')`$. So $`\|(Uv)(y)\|_{L^4}\le C_\theta f^{(1-\theta)^2}L^{d/2}(\sum_z|U_L(y-z)|^2\alpha_z^2)^{1/2}`$. By (4.4) and $`\|\alpha\|_{\ell^2}\le C_\theta\|\tilde h\|\le C_\theta\|h\|`$,
```math
\Big(\sum_y\|(Uv)(y)\|_{L^4}^2\Big)^{1/2}\le C_\theta f^{(1-\theta)^2}L^{d/2}L^{-d/2}\|h\|=C_\theta f^{(1-\theta)^2}\|h\| .
```
With (4.2), (4.3), $`\|Yg\|_{𝒢}\le C_\theta f^{(1-\theta)(2-\theta)}\|h\|`$. By Proposition 3.3 (m = 4) with θ small this is at most $`C_\eta L^{-d+\eta/2}\|h\|`$. ∎

## 5. The terms with two and three fluctuation factors are local

**Lemma 5.1** (cf. [H, Lemma 3.2])**.** Let H′ be any bounded deterministic operator on ℋ. For L ≥ 1, E, F ⊂ ℤ<sup>d</sup>
```math
\|1_E\,𝔼[W_LH'W_L]\,1_F\|+\|1_E\,𝔼[W_LH'W_LH'W_L]\,1_F\|\le C(1+\|H'\|)^2e^{-c\,\mathrm{dist}(E,F)/L}.
```

*Proof.* No decay of the kernel of H′ is assumed; the point is independence. Let ℓ = dist(E,F). If ℓ ≤ 4ρ, the bound is trivial, as L ≥ 1 and ‖W<sub>L</sub>‖ ≤ 2q/λ. Let ℓ > 4ρ, t = ℓ/8, $`E_t=\{x:\mathrm{dist}(x,E)\le t\}`$, and $`W_V=D_{L,V}-𝔼D_{L,V}`$ for V ⊂ ℤ<sup>d</sup>; W<sub>V</sub> is ℱ<sub>V</sub>-measurable, centred, self-adjoint, ‖W<sub>V</sub>‖ ≤ 2q/λ. By (2.1), (1.3) and Lemma 1.3(i) $`\|1_G(D_L-D_{L,G_t})\|\le Ce^{-c_1t/L}`$ for every set G, so
```math
\|1_G(W_L-W_{G_t})\|+\|(W_L-W_{G_t})1_G\|\le Ce^{-c_1t/L}.\qquad(5.1)
```
*Two factors.* Up to an error $`C\|H'\|e^{-c_1t/L}`$ we may replace $`1_EW_LH'W_L1_F`$ by $`1_EW_{E_t}H'W_{F_t}1_F`$. For g, h ∈ ℋ the ℋ-valued variables W<sub>E<sub>t</sub></sub> 1<sub>E</sub> g and W<sub>F<sub>t</sub></sub> 1<sub>F</sub> h are centred, and independent because $`\mathrm{dist}(E_t,F_t)\ge\frac34\ell>\rho`$. So $`𝔼\langle W_{E_t}1_Eg,H'W_{F_t}1_Fh\rangle=0`$.
*Three factors.* Let d<sub>E</sub> = dist(·,E), G = {d<sub>E</sub> ≤ ℓ/2}. Up to an error $`C\|H'\|^2e^{-c_1t/L}`$ we may replace the outer factors as before and the middle factor $`1_GW_L+1_{G^c}W_L`$ by $`1_GW_{G_t}+1_{G^c}W_{(G^c)_t}`$. On E<sub>t</sub>∪G<sub>t</sub> we have d<sub>E</sub> ≤ ℓ/2+t, and on F<sub>t</sub> d<sub>E</sub> ≥ ℓ−t; on E<sub>t</sub> d<sub>E</sub> ≤ t, and on F<sub>t</sub>∪(G<sup>c</sup>)<sub>t</sub> d<sub>E</sub> ≥ ℓ/2−t. So
```math
\mathrm{dist}(E_t\cup G_t,F_t)\ge\ell/4>\rho,\qquad\mathrm{dist}(E_t,F_t\cup(G^c)_t)\ge\ell/4>\rho .
```
In $`𝔼\langle W_{E_t}1_Eg,H'1_GW_{G_t}H'W_{F_t}1_Fh\rangle=𝔼\langle W_{G_t}1_GH'^*W_{E_t}1_Eg,H'W_{F_t}1_Fh\rangle`$ the left vector is $`ℱ_{E_t\cup G_t}`$-measurable and W<sub>F<sub>t</sub></sub> 1<sub>F</sub> h is centred and independent of it; the expectation is 0. In $`𝔼\langle W_{E_t}1_Eg,H'1_{G^c}W_{(G^c)_t}H'W_{F_t}1_Fh\rangle`$ the right vector is $`ℱ_{F_t\cup(G^c)_t}`$-measurable and W<sub>E<sub>t</sub></sub> 1<sub>E</sub> g is centred and independent of it; this is 0 as well. ∎

As M<sub>L</sub> and T<sub>L</sub> are L-local and ‖H‖ ≤ λ<sup>−1</sup>, Lemma 5.1 and Lemma 1.3(i), (iv) give with constants independent of L
```math
\sup_p|\partial^\alpha\widetilde{𝒞}_L(p)|+\sup_p|\partial^\alpha T_L(p)|\le C'(C''L)^{|\alpha|}|\alpha|!\qquad\text{for all }\alpha.\qquad(5.2)
```

## 6. From all scales to the expansion at p = 0

This section follows [H, Section 5].

**Lemma 6.1.** Let ψ be a matrix valued holomorphic function on {|t| < 2} ⊂ ℂ, |ψ| ≤ C<sub>0</sub>, and |ψ(t)| ≤ ϵ for t ∈ [−1,1], 0 < ϵ ≤ C<sub>0</sub>. Let $`N=\lceil\log_2(2C_0/\epsilon)\rceil`$. Then $`|\psi^{(\ell)}(t)|\le C_\ell\,\epsilon N^\ell`$ for t ∈ [−½,½], ℓ ≥ 0.

*Proof.* Consider scalar ψ. Let 𝗍 be its Taylor polynomial of degree N at 0. By Cauchy's estimates $`|\psi-𝗍|\le\sum_{i>N}C_02^{-i}\le\epsilon`$ on |t| ≤ 1. So |𝗍| ≤ 2ϵ on [−1,1], and $`|(\psi-𝗍)^{(\ell)}|\le\ell!2^\ell\epsilon`$ on [−½,½]. The polynomial $`w\mapsto w^N𝗍(\frac12(w+w^{-1}))`$ is bounded by 2ϵ on |w| = 1, hence on |w| ≤ 1. Taking w = e<sup>±iζ</sup>, we see that the entire function h(ζ) = 𝗍(cos ζ) satisfies $`|h(\zeta)|\le2\epsilon e^{N|\mathrm{Im}\,\zeta|}`$. Cauchy's estimate on circles of radius 1/N gives $`|h^{(\ell)}|\le2e\,\ell!N^\ell\epsilon`$ on ℝ. On [−½,½] 𝗍(t) = h(arccos t), and arccos has bounded derivatives there; the chain rule gives $`|𝗍^{(\ell)}|\le C_\ell N^\ell\epsilon`$. ∎

**Lemma 6.2.** Let k ≥ 1 be an integer, k−1 < s ≤ k, 0 < γ<sub>0</sub> ≤ ½, C<sub>0</sub> ≥ 1. Let ℬ be a measurable matrix function on {|p| ≤ 2γ<sub>0</sub>}, |ℬ| ≤ C<sub>0</sub>, and for j ≥ 0 let F<sub>j</sub> be a smooth matrix function on $`\{|p|\le2\gamma_02^{-j}\}`$ such that
(H1) $`|ℬ(p)-F_j(p)|\le C_02^{-sj}`$ for a.e. $`|p|\le2\gamma_02^{-j}`$;
(H2) for every unit vector ν ∈ ℝ<sup>d</sup> the function $`t\mapsto F_j(2^{-j}t\nu)`$ has a holomorphic extension to {|t| < 4γ<sub>0</sub>} bounded by C<sub>0</sub>.
Then there are homogeneous matrix polynomials 𝒫<sub>ℓ</sub> of degree ℓ, 0 ≤ ℓ < k, with $`|ℬ(p)-\sum_{\ell<k}𝒫_\ell(p)|\le C|p|^s(\log(2+1/|p|))^{k+1}`$ for a.e. |p| ≤ 2γ<sub>0</sub>. C and the coefficients of the 𝒫<sub>ℓ</sub> are bounded in terms of d, k, s, γ<sub>0</sub>, C<sub>0</sub>.

*Proof.* Let $`\Phi_j:=F_{j+1}-F_j`$ on |p| ≤ γ<sub>0</sub> 2<sup>−j</sup>. By (H1) and continuity $`|\Phi_j|\le2C_02^{-sj}`$. For a unit vector ν the function $`\psi(t)=\Phi_j(\gamma_02^{-j}t\nu)`$ extends holomorphically to |t| < 2 with the bound 2C<sub>0</sub>, by (H2) (the variable in (H2) is 2γ<sub>0</sub>t for F<sub>j+1</sub> and γ<sub>0</sub>t for F<sub>j</sub>). Lemma 6.1 with ϵ = 2C<sub>0</sub> 2<sup>−sj</sup> and 2C<sub>0</sub> in place of C<sub>0</sub>, so N ≤ C(1+j), gives
```math
\Big|\frac{d^\ell}{d\sigma^\ell}\Phi_j(\sigma\nu)\Big|\le C(1+j)^\ell2^{(\ell-s)j},\qquad|\sigma|\le\gamma_02^{-j-1},\ 0\le\ell\le k.\qquad(6.1)
```
Let [F]<sub>ℓ</sub> be the homogeneous part of degree ℓ of the Taylor series of F at 0. By (6.1) $`\sup_{|\nu|=1}|[\Phi_j]_\ell(\nu)|\le C(1+j)^\ell2^{(\ell-s)j}`$, which is summable over j for ℓ ≤ k−1 < s. So the limits $`𝒫_\ell:=\lim_J[F_J]_\ell=[F_0]_\ell+\sum_j[\Phi_j]_\ell`$ exist and are homogeneous polynomials; [F<sub>0</sub>]<sub>ℓ</sub> is bounded by (H2) and Cauchy's estimate. Let p = σν be outside the null sets in (H1), $`\gamma_02^{-J-2}<\sigma\le\gamma_02^{-J-1}`$, J ≥ 0. Then $`|ℬ(p)-F_J(p)|\le C_02^{-sJ}\le C|p|^s`$. For $`F_J=F_0+\sum_{j<J}\Phi_j`$, Taylor's formula on the segment [0,p], (6.1) with ℓ = k, and (H2) for F<sub>0</sub> give
```math
\Big|F_J(p)-\sum_{\ell< k}[F_J]_\ell(p)\Big|\le C|p|^k\Big(1+\sum_{j< J}(1+j)^k2^{(k-s)j}\Big)\le C|p|^k(1+J)^{k+1}2^{(k-s)J}\le C|p|^s(1+J)^{k+1}.
```
Finally $`\sum_{\ell<k}|[F_J]_\ell(p)-𝒫_\ell(p)|\le C\sum_{\ell<k}|p|^\ell\sum_{j\ge J}(1+j)^\ell2^{(\ell-s)j}\le C|p|^s(1+J)^k`$. For $`\gamma_0/2\le|p|\le2\gamma_0`$ the claim is trivial. ∎

**Proposition 6.3.** Let 2d−1 < s ≤ 2d, and suppose $`|𝒞_L(p)-\widetilde{𝒞}_L(p)|\le C_0L^{-s}`$ for a.e. |p| ≤ 1/L, for all L = 2<sup>j</sup>, j ≥ 0. Then there are homogeneous polynomials 𝒫<sub>ℓ</sub>, ℓ < 2d, with $`|ℬ(p)-\sum_{\ell<2d}𝒫_\ell(p)|\le C|p|^s(\log(2+1/|p|))^{2d+1}`$ for a.e. p ∈ 𝕋. C and the coefficients of 𝒫<sub>ℓ</sub> are bounded in terms of d, λ, ρ, s, C<sub>0</sub>.

*Proof.* Let |ν| = 1. By (5.2) the functions $`t\mapsto\widetilde{𝒞}_L(t\nu/L)`$, t ↦ T<sub>L</sub>(tν/L) on ℝ have i-th derivatives bounded by C′(C″√d)<sup>i</sup> i!. So for real |t| < (C″√d)<sup>−1</sup> they are equal to their Taylor series at 0, and these series define holomorphic extensions bounded by 2C′ on $`|t|\le t_0:=(2C''\sqrt d)^{-1}`$; as T<sub>L</sub>(0) = 0, the second one is bounded by C|t|. Hence there is γ<sub>0</sub> ∈ (0,½], independent of L and ν, with 4γ<sub>0</sub> ≤ t<sub>0</sub> and $`|\widetilde{𝒞}_LT_L|\le\frac12`$ at tν/L for all complex |t| < 4γ<sub>0</sub>. For L = 2<sup>j</sup> let
```math
F_j:=1-(1+\widetilde{𝒞}_LT_L)^{-1}\widetilde{𝒞}_L\qquad\text{on }|p|\le2\gamma_0/L .
```
F<sub>j</sub> is smooth and satisfies (H2) with the bound 1+4C′. By Lemma 4.1(a) 𝒜 = 𝒞−𝒞T𝒜, so
```math
(1+\widetilde{𝒞}T)(F_j-ℬ)=(1+\widetilde{𝒞}T)𝒜-\widetilde{𝒞}=(𝒞-\widetilde{𝒞})(1-T𝒜),
```
and |1−T𝒜| ≤ 2; so $`|F_j-ℬ|\le4|𝒞-\widetilde{𝒞}|\le4C_02^{-sj}`$ a.e. on $`|p|\le2\gamma_02^{-j}\le1/L`$. Lemma 6.2 with k = 2d (and max(4C<sub>0</sub>,1+4C′) in place of the C<sub>0</sub> there) proves the claim for |p| ≤ 2γ<sub>0</sub>. For larger |p| the left side is bounded and the right side is bounded from below. ∎

## 7. Proof of Theorem 1 and Corollary 3

**Theorem 1.** Let η ∈ (0,1). By Proposition 4.2 the hypothesis of Proposition 6.3 holds with s = 2d−η/2. So $`|ℬ(p)-𝒫(p)|\le C_\eta|p|^{2d-\eta}`$ a.e., where $`𝒫=\sum_{\ell<2d}𝒫_\ell`$. For |p| ≤ ½ we have $`p_i=-i\log(1+\xi_i(p))`$ with the principal branch and |ξ(p)| ≤ ½, so 𝒫(p) is a function of ξ = ξ(p) which is holomorphic for |ξ<sub>i</sub>| < 1. Let $`\sum_{|\alpha|<2d}B_\alpha\xi^\alpha`$ be its Taylor polynomial of degree < 2d. Then $`|𝒫(p)-\sum_{|\alpha|<2d}B_\alpha\xi(p)^\alpha|\le C_\eta|p|^{2d}`$ for |p| ≤ ½, and for |p| ≥ ½ all terms are bounded. This proves the estimate.

*Uniqueness.* Let $`R(p)=\sum_{|\alpha|<2d}R_\alpha\xi(p)^\alpha=O(|p|^{2d-\eta})`$ for a.e. small p and some η < 1; by continuity this holds for all small p. If not all R<sub>α</sub> vanish, let m be the least |α| with R<sub>α</sub> ≠ 0. As $`\xi(p)^\alpha=(ip)^\alpha+O(|p|^{|\alpha|+1})`$ and m ≤ 2d−1 < 2d−η, $`\sum_{|\alpha|=m}R_\alpha(ip)^\alpha=o(|p|^m)`$. So this homogeneous polynomial vanishes, a contradiction. Hence the B<sub>α</sub> do not depend on η (so they are bounded by a constant C(d,λ,ρ)) and are determined by ℬ, i.e. by the law of a.

*Reality.* As $`ℬ(-p)=\overline{ℬ(p)}`$ and $`\xi(-p)=\overline{\xi(p)}`$, the matrices $`\overline{B_\alpha}`$ also satisfy the estimate. By uniqueness $`\overline{B_\alpha}=B_\alpha`$. ∎

**Corollary 3.** By Lemma 0.1 and Theorem 1 $`B_0=\lim_{p\to0}ℬ(p)`$ (along a set of full measure) is symmetric, λ ≤ B<sub>0</sub> ≤ 1. For h on εℤ<sup>d</sup> let (𝒰h)(x) = h(εx), x ∈ ℤ<sup>d</sup>. Then ε 𝒰∇<sub>ε</sub> = ∇ 𝒰, $`\|h\|_\varepsilon=\varepsilon^{d/2}\|𝒰h\|`$. Let f<sub>1</sub> = 𝒰f, F = 𝒰∇<sub>ε</sub> u<sub>ε</sub>, $`G_m=\varepsilon^m𝒰\nabla_\varepsilon v_m`$, all in Ran K except f<sub>1</sub>. Then K(aF−f<sub>1</sub>) = 0, so by Lemma 0.1 K(ℬ 𝔼F − f<sub>1</sub>) = 0. Equations (0.2), multiplied by ε<sup>m</sup>, read
```math
KB_0G_0=Kf_1,\qquad \sum_{|\alpha|\le m}KB_\alpha\nabla^\alpha G_{m-|\alpha|}=0\quad(1\le m<2d).
```
On Ran K(p) the matrix K(p)B<sub>0</sub> acts as the number n<sup>\*</sup> B<sub>0</sub>n ≥ λ. So the G<sub>m</sub> exist, are unique, and by induction $`|\hat G_m(p)|\le C|\xi(p)|^m|\hat f_1(p)|`$. Let $`ℰ_m(p)=ℬ(p)-\sum_{|\alpha|<2d-m}B_\alpha\xi(p)^\alpha`$; by Theorem 1 and the boundedness of ξ and of the B<sub>α</sub> $`|ℰ_m(p)|\le C_\eta|\xi(p)|^{2d-m-\eta}`$, 0 ≤ m < 2d. Summing the equations for the G<sub>m</sub>,
```math
Kℬ\sum_{m<2d}G_m=\sum_{m<2d}\ \sum_{|\alpha|<2d-m}KB_\alpha\nabla^\alpha G_m+K\sum_{m<2d}ℰ_mG_m=Kf_1+K\sum_{m<2d}ℰ_mG_m .
```
Hence $`Kℬ(\sum_mG_m-𝔼F)=K\sum_mℰ_mG_m`$, and since n<sup>\*</sup> ℬ(p)n ≥ λ,
```math
\Big|\sum_m\hat G_m(p)-\widehat{𝔼F}(p)\Big|\le C_\eta|\xi(p)|^{2d-\eta}|\hat f_1(p)|\le C_\eta\varepsilon^{2d-\eta}(1+\varepsilon^{-2}|\xi(p)|^2)^d|\hat f_1(p)| .
```
1+ε<sup>−2</sup>|ξ|<sup>2</sup> is the symbol of 𝒰(1−Δ<sub>ε</sub>)𝒰<sup>−1</sup>, so Plancherel's theorem gives the first claim. If Theorem 2 is used instead of Theorem 1, the bound for ℰ<sub>m</sub> becomes $`C|\xi|^{2d-m}\log(2+1/|\xi|)`$, and |ξ|<sup>2d−η</sup> is replaced by $`|\xi|^{2d}\log(2+1/|\xi|)`$. With σ = |ξ|/ε and $`\log(2+\frac1{\varepsilon\sigma})\le\log(2+\frac1\varepsilon)+\log(2+\frac1\sigma)`$ this is at most $`C\varepsilon^{2d}\log(2+\frac1\varepsilon)(1+\sigma^2)^d`$. ∎

*Remark.* The single equation $`\nabla_\varepsilon^*\sum_{|\alpha|<2d}\varepsilon^{|\alpha|}B_\alpha\nabla_\varepsilon^\alpha\nabla_\varepsilon v=\nabla_\varepsilon^*f`$ need not be solvable, because its symbol may degenerate at frequencies of order 1/ε; (0.2) is the usual well-posed form, see [DGL, Remark 2.2]. On frequencies |ξ(p)| ≤ c with a small c = c(d,λ,ρ) the single equation is uniformly elliptic, by Theorem 1, and there the computation above (with ℰ<sub>0</sub> only) gives the same error bound for its solution v. The part of f on |ξ(p)| > c contributes at most $`C\varepsilon^{2d}\|(1-\Delta_\varepsilon)^df\|_\varepsilon`$ to 𝔼[∇<sub>ε</sub> u<sub>ε</sub>] and may be dropped. So the single equation, with f cut off at frequencies of order 1/ε, gives the same accuracy as (0.2).

## 8. The estimates without loss

Let L<sub>j</sub> = 2<sup>j</sup>, j ≥ 0, and write D<sub>j</sub>, M<sub>j</sub>, W<sub>j</sub> for $`D_{L_j},M_{L_j},W_{L_j}`$. Let $`\Pi_j=T_{L_{j+1}}-T_{L_j}`$, $`A_j=(1-M_j\Pi_j)^{-1}`$, $`\Gamma_j=\Pi_j+\Pi_jD_{j+1}\Pi_j`$, $`N_j=W_j\Gamma_jW_j`$, and $`𝔸_{J,j}=A_{J-1}A_{J-2}\cdots A_j`$ for 0 ≤ j < J. By (2.4) and induction on J ≥ 1
```math
W_J=𝔸_{J,0}W_0𝔸_{J,0}^*+\sum_{j=0}^{J-1}𝔸_{J,j}\,(N_j-𝔼N_j)\,𝔸_{J,j}^* .\qquad(8.1)
```

**Lemma 8.1.** Let 0 ≤ j < J, $`\frac{\sqrt3}4L_J\le r\le L_J`$, $`\Psi=𝔸_{J,j}^*S_r`$. Then $`|\Psi(p)|\le Ce^{-cL_J^2|p|^2}`$ and $`|\Psi(x)|\le C_nL_J^{-d}(1+|x|/L_J)^{-n}`$ for every n, with constants independent of j, J.

*Proof.* By Lemma 2.3 $`|A_i(p)-1|\le\lambda^{-2}(S_{L_i}(p)^2-S_{L_{i+1}}(p)^2)`$, so $`\sum_{i\ge0}|A_i(p)-1|\le\lambda^{-2}`$ and $`\prod_{i\in I}|A_i(p)|\le e^{\lambda^{-2}}`$ for every finite set I of indices. By Lemma 2.4 $`|\partial^\alpha A_i|\le C_\alpha L_i^{|\alpha|}`$. In $`\partial^\alpha(A_{J-1}\cdots A_j)`$, |α| ≥ 1, distribute the derivatives by the Leibniz rule: at most |α| factors are differentiated, the product of the norms of the others is at most e<sup>λ<sup>−2</sup></sup>, and the sums over the indices of the differentiated factors are controlled by $`\sum_{i<J}L_i^\mu\le L_J^\mu`$, μ ≥ 1. So $`|\partial^\alpha𝔸_{J,j}|\le C_\alpha L_J^{|\alpha|}`$. Conclude as in Lemma 2.4. ∎

Let Y<sub>j</sub>(x,y), j ≥ 0, be the kernel of $`S_{L_j/2}(N_j-𝔼N_j)S_{L_j/2}`$. To treat the first term of (8.1) in the same way put L<sub>−1</sub> := 1, $`𝔸_{J,-1}:=𝔸_{J,0}`$ and let $`Y_{-1}(x,y):=Z_1(x,y)`$, i.e. Z<sub>L</sub>(x,y) for L = 1, be the kernel of $`S_{1/2}W_0S_{1/2}`$. Let θ = 1/16, ϕ<sub>−1</sub> := 1 and $`\phi_j:=L_j^{-(d-\theta)(1-\theta)}`$ for j ≥ 0.

**Lemma 8.2.** For j ≥ −1, 2 ≤ m < ∞ and all x, y:
(a) $`|Y_j(x,y)|\le CL_j^{-d}e^{-c|x-y|/L_j}`$;
(b) $`\|Y_j(x,y)\|_{L^m}\le C_m\phi_jL_j^{-d}e^{-c|x-y|/L_j}`$;
(c) if B(x,R) ⊂ V, there is an ℱ<sub>V</sub>-measurable Y<sub>j,V</sub>(x,y) with $`|Y_j(x,y)-Y_{j,V}(x,y)|\le CL_j^{-d}e^{-c(R+|x-y|)/L_j}`$.

*Proof.* For j = −1 this is Lemma 2.2. Let j ≥ 0. $`W_j,\Pi_j,D_{j+1}`$ are L<sub>j+1</sub>-local, hence so are N<sub>j</sub> and 𝔼N<sub>j</sub>, and (a) is Lemma 1.3(ii) with L<sub>j+1</sub> in place of L and $`r=L_j/2=L_{j+1}/4`$.
(c) Let $`W_{j,V}=D_{L_j,V}-M_j`$, $`\Gamma_{j,V}=\Pi_j+\Pi_jD_{L_{j+1},V}\Pi_j`$, $`N_{j,V}=W_{j,V}\Gamma_{j,V}W_{j,V}`$, and let Y<sub>j,V</sub> be the kernel of $`S_{L_j/2}(N_{j,V}-𝔼N_j)S_{L_j/2}`$. By telescoping, N<sub>j</sub>−N<sub>j,V</sub> is a sum of three products, each containing exactly one factor $`D_{L_j}-D_{L_j,V}`$ or $`D_{L_{j+1}}-D_{L_{j+1},V}`$. By (2.1) each product has the form R 1<sub>V<sup>c</sup></sub> R′ with L<sub>j+1</sub>-local R, R′, and Lemma 1.3(iii) applies.
(b) By $`0\le\Gamma_j\le\lambda^{-1}S_{L_j}^2`$, $`S_{L_j}=S_{\sqrt3L_j/2}S_{L_j/2}`$ and the Cauchy–Schwarz inequality
```math
|\langle S_{L_j/2}\delta_xe_k,N_jS_{L_j/2}\delta_ye_l\rangle|\le\lambda^{-1}\Big(\sum_z|Z_{L_j}(z,x)|^2\Big)^{1/2}\Big(\sum_z|Z_{L_j}(z,y)|^2\Big)^{1/2}.
```
By (3.1) with 2m in place of m and $`\theta'=\frac1{32d}`$ in place of θ, and by Proposition 3.3 with η = 1/64,
```math
\Big\|\sum_z|Z_{L_j}(z,x)|^2\Big\|_{L^m}\le\sum_z\|Z_{L_j}(z,x)\|_{L^{2m}}^2\le CL_j^{-d}f_{2m}(L_j)^{2-2\theta'}\le C_mL_j^{-d}L_j^{-d+\theta}.
```
So $`\|Y_j(x,y)\|_{L^m}\le C_mL_j^{-d}L_j^{-d+\theta}`$. Interpolate with (a), taking the power 1−θ of this bound and the power θ of (a). ∎

Since $`(d-\theta)(1-\theta)^3>\frac d2`$ for d ≥ 2,
```math
\sum_{j\ge-1}\phi_j^{(1-\theta)^2}L_j^{d/2}\le1+\sum_{j\ge0}2^{-j[(d-\theta)(1-\theta)^3-d/2]}\le C.\qquad(8.2)
```

**Kernels of order κ.** For L ≥ 1, n ∈ ℕ let $`w_n(x)=(1+|x|/L)^{-n}`$. Then
```math
w_n(x)w_n(y)\le w_n(x+y),\qquad\sum_xw_{d+1}(x)\le CL^d.\qquad(8.3)
```
Let κ ≥ 0. A random kernel $`Z=(Z(x,y))_{x,y\inℤ^d}`$ with values in ℂ<sup>d×d</sup> has *order κ at scale L* if for all 2 ≤ m < ∞, n ∈ ℕ, x, y ∈ ℤ<sup>d</sup>, R ≥ 0
```math
\begin{aligned} \|Z(x,y)\|_{L^m}&\le C_{m,n}L^{-d-\kappa d/2}w_n(x-y),\\ \big\|Z(x,y)-𝔼[Z(x,y)|ℱ_{B(x,R)}]\big\|_{L^m}&\le C_{m,n}L^{-d-\kappa d/2}w_n(x-y)(1+R/L)^{-n}. \end{aligned}\qquad(8.4)
```
The C<sub>m,n</sub> are called the constants of Z. For the second line it suffices to find some ℱ<sub>B(x,R)</sub>-measurable Z<sub>R</sub>(x,y) such that $`\|Z(x,y)-Z_R(x,y)\|_{L^m}`$ has this bound, since $`\|Z-𝔼[Z|ℱ]\|_{L^m}\le2\|Z-Z_R\|_{L^m}`$ if Z<sub>R</sub> is ℱ-measurable. In all statements below about orders the constants of the new kernels depend only on d, λ, ρ, κ, m, n and on the constants of the given kernels, never on L.

**Proposition 8.3.** For L = 2<sup>J</sup>, J ≥ 0:
(a) Z<sub>L</sub> has order 1 at scale L, with constants depending only on d, λ, ρ, m, n;
(b) $`0\le𝒞_L(p)-\widetilde{𝒞}_L(p)\le CL^{-2d}`$ for a.e. |p| ≤ 1/L.

*Proof.* The lower bound in (b) is Lemma 4.1(b). For J = 0, (a) is Lemma 2.2, and (b) holds because $`𝒞_L,\widetilde{𝒞}_L`$ are bounded. Let J ≥ 1; so L<sub>j</sub> ≤ L/2 for −1 ≤ j < J.

(a) It suffices to consider n ≥ d+1. Fix x, y, k, l. Write $`S_{L/2}=S_{L_j/2}S_{r_j}`$, $`r_j=\frac12\sqrt{L^2-L_j^2}\ge\frac{\sqrt3}4L`$, and $`\Psi_j=𝔸_{J,j}^*S_{r_j}`$. By (8.1)
```math
Z_L(x,y)_{kl}=\sum_{j=-1}^{J-1}\sum_z\langle\Psi_j(z-x)e_k,X_z\rangle,\qquad X_z=X^{(j)}_z:=\sum_{z'}Y_j(z,z')\Psi_j(z'-y)e_l .\qquad(8.5)
```
Fix j. By Lemma 8.1 $`|\Psi_j|\le C_iL^{-d}w_i`$ for every i ∈ ℕ. As in (3.4), Lemma 8.2 shows that 𝔼X<sub>z</sub> = 0, $`\|X_z\|_{L^m}\le\phi_j\alpha_z`$, and that the ℱ<sub>B(z,R)</sub>-measurable variables $`X_{z,R}:=\sum_{z'}Y_{j,B(z,R)}(z,z')\Psi_j(z'-y)e_l`$ satisfy $`|X_z-X_{z,R}|\le\alpha_ze^{-cR/L_j}`$, where $`\alpha_z=CL^{-d}w_{2n}(z-y)`$ with C = C(d,λ,ρ,m,n). We use Lemma 2.5 at the scale L<sub>j</sub>. If $`|\beta_z|\le CL^{-d}w_{2n}(z-x)`$, then by (8.3) $`\sum_z|\beta_z|^2\alpha_z^2\le CL^{-3d}w_n(x-y)^2`$, so
```math
\Big\|\sum_z\langle\beta_z,X_z\rangle\Big\|_{L^m}\le C\phi_j^{1-\theta}L_j^{d/2}L^{-3d/2}w_n(x-y)\qquad(\beta_z\inℂ^d).\qquad(8.6)
```
With $`\beta_z=\Psi_j(z-x)e_k`$ and (8.2) this gives the first line of (8.4). For the second line let R ≥ 0. We approximate the j-th term of (8.5) by $`\sum_{|z-x|\le R/2}\langle\beta_z,𝔼[X_z|ℱ_{B(z,R/2)}]\rangle`$, which is ℱ<sub>B(x,R)</sub>-measurable. The error is the sum of
```math
\sum_{|z-x|>R/2}\langle\beta_z,X_z\rangle\qquad\text{and}\qquad\sum_{|z-x|\le R/2}\langle\beta_z,X_z''\rangle,\quad X_z'':=X_z-𝔼[X_z|ℱ_{B(z,R/2)}] .
```
For |z−x| > R/2 we have $`|\beta_z|\le CL^{-d}w_{2n}(z-x)(1+R/L)^{-n}`$, so the first sum is bounded by (8.6) times (1+R/L)<sup>−n</sup>. For the second one, $`\|X_z''\|_{L^m}\le2\min(\phi_j\alpha_z,\alpha_ze^{-cR/(2L_j)})\le2\phi_j^{1-\theta}\alpha_ze^{-c\theta R/(2L_j)}`$. As approximations of X″<sub>z</sub> take $`𝔼[X_z|ℱ_{B(z,\varrho)}]-𝔼[X_z|ℱ_{B(z,R/2)}]`$ if ϱ ≥ R/2, and 0 if ϱ < R/2; they are ℱ<sub>B(z,ϱ)</sub>-measurable, with an error at most $`2\alpha_ze^{-c\max(\varrho,R/2)/L_j}\le2\alpha_ze^{-cR/(4L_j)}e^{-c\varrho/(2L_j)}`$. So X″<sub>z</sub> satisfies the hypotheses of Lemma 2.5 at scale L<sub>j</sub> with ϕ<sub>j</sub><sup>1−θ</sup> in place of ϕ and $`2\alpha_ze^{-c\theta R/(4L_j)}`$ in place of α<sub>z</sub>, and the second sum is at most
```math
C\phi_j^{(1-\theta)^2}L_j^{d/2}e^{-c\theta R/(4L_j)}L^{-3d/2}w_n(x-y),\qquad e^{-c\theta R/(4L_j)}\le e^{-c\theta R/(4L)}\le C_n(1+R/L)^{-n}.
```
Sum over j with (8.2).

(b) We use the notation of the proof of Proposition 4.2. By that proof it suffices to show $`\|(SWS)Uv\|_{𝒢}\le CL^{-d}\|h\|`$ for h ∈ ℋ, v = SWSh, S = S<sub>L</sub>, W = W<sub>L</sub>. We repeat its two steps with (a) in place of (3.1).
*Step 1.* By (a), (8.3) and (1.1) the kernel of $`SWS=S_{\sqrt3L/2}(S_{L/2}WS_{L/2})S_{\sqrt3L/2}`$ satisfies $`\|(SWS)(x,y)\|_{L^4}\le CL^{-3d/2}w_{d+1}(x-y)`$. So, as in (4.3), $`\|(SWS)h'\|_{𝒢}\le CL^{-d/2}(\sum_y\|h'(y)\|_{L^4}^2)^{1/2}`$ for every random field h′.
*Step 2.* We have $`(Uv)(y)=\sum_zU_L(y-z)\tilde v(z)`$, $`\tilde v(z)=\sum_{z'}Z_L(z,z')\tilde h(z')`$, $`\tilde h=S_{\sqrt3L/2}h`$, $`U_L=US_{\sqrt3L/2}`$. By (a) with n = 2d, ṽ satisfies the hypotheses of Lemma 2.5 with m = 4, ϕ = 1, θ = ½, $`\alpha_z=C\sum_{z'}L^{-3d/2}w_{2d}(z-z')|\tilde h(z')|`$ and the approximations $`𝔼[\tilde v(z)|ℱ_{B(z,R)}]`$. By (8.3) $`\|\alpha\|_{\ell^2}\le CL^{-d/2}\|h\|`$. So by (4.4)
```math
\Big(\sum_y\|(Uv)(y)\|_{L^4}^2\Big)^{1/2}\le CL^{d/2}\Big(\sum_{y,z}|U_L(y-z)|^2\alpha_z^2\Big)^{1/2}\le C\|\alpha\|_{\ell^2}\le CL^{-d/2}\|h\| .\qquad(8.7)
```
Step 1 with h′ = Uv and (8.7) prove the claim. ∎

*Remark.* Proposition 8.3(b) and Proposition 6.3 with s = 2d already give Theorem 2 with log<sup>2d+1</sup> instead of log.

## 9. Comparison of the scales L and 2L, and proof of Theorem 2

The additional logarithms come from Lemma 6.1, i.e. from estimating the derivatives of F<sub>j+1</sub>−F<sub>j</sub> by interpolation. We now estimate them directly. In Lemmas 9.1 and 9.2 L ≥ 1 is fixed and "order" means order at scale L.

**Lemma 9.1.** (a) Let Z, Z̃ have orders κ, κ̃. Then Z has every order ≤ κ; Z−𝔼Z and $`Z^*(x,y):=Z(y,x)^*`$ have order κ; Z+Z̃ has order min(κ,κ̃); and $`(Z\circ\widetilde Z)(x,y):=\sum_zZ(x,z)\widetilde Z(z,y)`$ has order κ+κ̃.
(b) For R ≥ 0 let $`Z^{[R]}(x,y):=𝔼[Z(x,y)|ℱ_{B(x,R/2)}]`$ if |x−y| ≤ R/2, and := 0 if |x−y| > R/2. Then Z<sup>[R]</sup>(x,y) is ℱ<sub>B(x,R/2)</sub>-measurable and also ℱ<sub>B(y,R)</sub>-measurable. If Z has order κ, then so have Z<sup>[R]</sup> and, for every n<sub>0</sub> ∈ ℕ, $`(1+R/L)^{n_0}(Z-Z^{[R]})`$, with constants independent of R.

*Proof.* (a) The claims on smaller orders, on Z−𝔼Z and on Z+Z̃ are clear. *Adjoint:* if |x−y| ≤ R/2, then $`B(y,\frac R2)\subset B(x,R)`$, and $`𝔼[Z(y,x)|ℱ_{B(y,R/2)}]^*`$ is an approximation as required; if |x−y| > R/2, approximate by 0 and use $`w_{2n}(x-y)\le w_n(x-y)(1+\frac R{2L})^{-n}`$. *Composition:* by Hölder's inequality the L<sup>m</sup> norm of Z(x,z)Z̃(z,y) is at most the product of the L<sup>2m</sup> norms, and $`\sum_zw_{n+d+1}(x-z)w_{n+d+1}(z-y)\le CL^dw_n(x-y)`$ by (8.3); this gives the first line of (8.4). For the second line approximate by $`\sum_{|z-x|\le R/2}𝔼[Z(x,z)|ℱ_{B(x,R)}]\,𝔼[\widetilde Z(z,y)|ℱ_{B(z,R/2)}]`$, use (8.4) for the terms with |z−x| ≤ R/2 and $`w_{2n+d+1}(x-z)\le w_{n+d+1}(x-z)(1+\frac R{2L})^{-n}`$ for the others.
(b) If |x−y| ≤ R/2, then $`B(x,\frac R2)\subset B(y,R)`$; so the measurability is clear. For |x−y| > R/2 we have Z−Z<sup>[R]</sup> = Z, and the claims follow from $`w_{n+n_0}(x-y)\le w_n(x-y)(1+\frac R{2L})^{-n_0}`$. Let |x−y| ≤ R/2, $`𝔼_\varrho=𝔼[\,\cdot\,|ℱ_{B(x,\varrho)}]`$, Z = Z(x,y), $`Z^{[R]}=𝔼_{R/2}Z`$. For ϱ ≥ R/2 $`𝔼_\varrho Z^{[R]}=Z^{[R]}`$, and for ϱ < R/2 $`\|Z^{[R]}-𝔼_\varrho Z^{[R]}\|_{L^m}=\|𝔼_{R/2}(Z-𝔼_\varrho Z)\|_{L^m}\le\|Z-𝔼_\varrho Z\|_{L^m}`$. So Z<sup>[R]</sup> has order κ. Let Z″ = Z − 𝔼<sub>R/2</sub> Z. Then 𝔼<sub>ϱ</sub> Z″ = 0 for ϱ ≤ R/2, and $`Z''-𝔼_\varrho Z''=Z-𝔼_{\max(\varrho,R/2)}Z`$ for all ϱ ≥ 0. So (8.4) for Z with n+n<sub>0</sub> in place of n gives both lines of (8.4) for $`(1+R/L)^{n_0}Z''`$, since $`(1+\frac{\max(\varrho,R/2)}L)^{-n-n_0}\le(1+\frac\varrho L)^{-n}(1+\frac R{2L})^{-n_0}`$. ∎

In the rest of this section V, V<sub>i</sub> are random operators, not subsets of ℤ<sup>d</sup>. For a random operator V let V<sup>♮</sup> be the kernel of $`S_{L/2}VS_{L/2}`$; so W<sub>L</sub><sup>♮</sup> = Z<sub>L</sub>. For kernels of order κ without randomness only the first line of (8.4) matters.

**Lemma 9.2.** Let V<sub>1</sub>, V<sub>2</sub>, V<sub>3</sub> be bounded random operators with 𝔼V<sub>i</sub> = 0 such that V<sub>i</sub><sup>♮</sup> has order κ<sub>i</sub>, and let H<sub>1</sub>, H<sub>2</sub> be multipliers with $`|H_i(p)|\le h_iS_L(p)^2`$. Then for all n ∈ ℕ and x, y
```math
\begin{aligned} \big|𝔼[V_1H_1V_2]^\natural(x,y)\big|&\le C_nh_1\,L^{-d-(\kappa_1+\kappa_2)d/2}\,w_n(x-y),\\ \big|𝔼[V_1H_1V_2H_2V_3]^\natural(x,y)\big|&\le C_nh_1h_2\,L^{-d-(\kappa_1+\kappa_2+\kappa_3)d/2}\,w_n(x-y), \end{aligned}
```
where C<sub>n</sub> depends only on d, ρ, n and on the constants of the V<sub>i</sub><sup>♮</sup>.

*Proof.* As in Lemma 5.1, no decay of the kernels of the H<sub>i</sub> is assumed. We have $`H_i=S_{L/2}\widetilde H_iS_{L/2}`$ with $`|\widetilde H_i(p)|\le h_ie^{-\frac32L^2|\xi(p)|^2}`$. So ‖H̃<sub>i</sub>‖ ≤ h<sub>i</sub> and $`\sum_x|\widetilde H_i(x)|^2\le Ch_i^2L^{-d}`$. For kernels Z<sub>i</sub> of order κ<sub>i</sub> with 𝔼Z<sub>i</sub> = 0 consider
```math
𝒯_2=𝔼\langle Z_1^*\delta_xe_k,\widetilde H_1Z_2\delta_ye_l\rangle,\qquad𝒯_3=𝔼\langle Z_1^*\delta_xe_k,\widetilde H_1Z_2\widetilde H_2Z_3\delta_ye_l\rangle .
```
For Z<sub>i</sub> = V<sub>i</sub><sup>♮</sup> these are the entries to be estimated.
*Size.* By the first line of (8.4) $`\|Z_1^*\delta_xe_k\|_{𝒢}\le CL^{-(1+\kappa_1)d/2}`$ and $`\|Z_2\delta_ye_l\|_{𝒢}\le CL^{-(1+\kappa_2)d/2}`$. So $`|𝒯_2|\le Ch_1L^{-d-(\kappa_1+\kappa_2)d/2}`$. Let $`h'=\widetilde H_2Z_3\delta_ye_l`$, i.e. $`h'(u)=\sum_z\widetilde H_2(u-z)Z_3(z,y)e_l`$. By Young's inequality
```math
\Big(\sum_u\|h'(u)\|_{L^4}^2\Big)^{1/2}\le\Big(\sum_x|\widetilde H_2(x)|^2\Big)^{1/2}\sum_z\|Z_3(z,y)\|_{L^4}\le Ch_2L^{-d/2}L^{-\kappa_3d/2}.
```
As in (4.3), $`\|Z_2h'\|_{𝒢}\le CL^{-\kappa_2d/2}(\sum_u\|h'(u)\|_{L^4}^2)^{1/2}`$. So $`|𝒯_3|\le Ch_1h_2L^{-d-(\kappa_1+\kappa_2+\kappa_3)d/2}`$. These bounds are linear in the constants of each Z<sub>i</sub>.
*Decay.* Let ℓ = |x−y|. If ℓ ≤ 8ρ, then $`w_n(x-y)\ge(1+8\rho)^{-n}`$ and the bound on the size suffices. Let ℓ > 8ρ, R = ℓ/8. Replace the Z<sub>i</sub> one after the other by Z<sub>i</sub><sup>[R]</sup>, which are also centred. By Lemma 9.1(b) with n<sub>0</sub> = n and the bound on the size, each replacement changes 𝒯<sub>2</sub>, 𝒯<sub>3</sub> by at most $`C_n(1+R/L)^{-n}\le C_nw_n(x-y)`$ times the bound on the size. After the replacements both expectations vanish:
𝒯<sub>2</sub>: the random fields $`Z_1^{[R]*}\delta_xe_k`$ and $`Z_2^{[R]}\delta_ye_l`$ are ℱ<sub>B(x,R/2)</sub>- and ℱ<sub>B(y,R)</sub>-measurable, centred, and independent, since $`\ell-\frac32R>\rho`$.
𝒯<sub>3</sub>: let G = B(x,ℓ/2) and $`Z_2^{[R]}=1_GZ_2^{[R]}+1_{G^c}Z_2^{[R]}`$. The kernel 1<sub>G</sub> Z<sub>2</sub><sup>[R]</sup> and the field $`Z_1^{[R]*}\delta_xe_k`$ are $`ℱ_{B(x,(\ell+R)/2)}`$-measurable, while $`Z_3^{[R]}\delta_ye_l`$ is ℱ<sub>B(y,R)</sub>-measurable and centred, and independent of them, since $`\ell-R-\frac{\ell+R}2=\frac5{16}\ell>\rho`$. (This part of 𝒯<sub>3</sub> is $`𝔼\sum_u\langle\psi(u),h'(u)\rangle`$ with $`\psi=(1_GZ_2^{[R]})^*\widetilde H_1^*Z_1^{[R]*}\delta_xe_k`$, $`h'=\widetilde H_2Z_3^{[R]}\delta_ye_l`$. As in (4.3) $`\sum_u\|\psi(u)\|_{L^{4/3}}^2<\infty`$, so $`\sum_u𝔼|\psi(u)||h'(u)|<\infty`$ and the independence can be used in each term.) The kernel $`1_{G^c}Z_2^{[R]}`$ and the field $`Z_3^{[R]}\delta_ye_l`$ are measurable with respect to $`a|_{\{z:|z-x|\ge(\ell-R)/2\}}`$, while $`Z_1^{[R]*}\delta_xe_k`$ is ℱ<sub>B(x,R/2)</sub>-measurable and centred, and independent of them, since $`\frac{\ell-R}2-\frac R2=\frac38\ell>\rho`$. So both parts of 𝒯<sub>3</sub> are 0. ∎

**Notation.** Let L ≥ 1, L′ = 2L. We write $`S,T,D,M,W,H,\widetilde{𝒞}`$ for the objects of Section 4 at scale L, and $`S',T',D',M',W',H',\widetilde{𝒞}'`$ for those at scale L′. Π = T′−T, A, Γ are as in Lemma 2.3. For a random operator R let R<sup>∘</sup> = R−𝔼R. Let
```math
N:=W\Gamma W,\quad V:=W+N^\circ,\quad\widehat\Pi:=\Pi A,\quad H'':=A^*H'A,\quad \widehat H:=\widehat\Pi+H'',\quad\Sigma:=\widetilde{𝒞}-M=𝔼[WHW]+𝔼[WHWHW],
```
```math
𝒟:=\widetilde{𝒞}'-\widetilde{𝒞}-\widetilde{𝒞}'\,\Pi\,\widetilde{𝒞},\qquad𝒮:=𝔼[N]+𝔼[VH''V]+𝔼[VH''VH''V].
```
(If $`\widetilde{𝒞},\widetilde{𝒞}'`$ are replaced by the exact 𝒞<sub>L</sub>, 𝒞<sub>L′</sub>, then 𝒟 becomes 0: by Lemma 4.1(a) $`𝒞_L=𝒜(1-T_L𝒜)^{-1}`$, where ‖T<sub>L</sub> 𝒜‖ ≤ q.)

**Lemma 9.3.** (a) $`N=W\widehat\Pi W+N_{(3)}`$, $`N_{(3)}=W\widehat\Pi(W+N)\widehat\Pi W=W\widehat\Pi W\widehat\Pi W+N_{(4)}`$, where $`N_{(4)}:=W\widehat\Pi N\widehat\Pi W`$.
(b) $`𝒟=A\,(𝒮-\Sigma-𝒮\,\widehat\Pi\,\Sigma)`$.
(c) With $`E_*:=𝔼[VH''VH''V]-𝔼[WH''WH''W]`$,
```math
\begin{aligned} 𝒮-\Sigma={}&𝔼[W(\widehat H-H)W]+𝔼[W(\widehat H-H)W\widehat H W]+𝔼[WHW(\widehat H-H)W]\\ &+𝔼[N_{(4)}]+𝔼[N_{(3)}^\circ H''W]+𝔼[WH''N_{(3)}^\circ]+𝔼[N^\circ H''N^\circ]+E_* . \end{aligned}
```
(d) Ĥ−H = gK with $`0\le g(p)\le\lambda^{-6}S'(p)^4\,|(𝔼N)(p)|`$.

*Proof.* (a) We have $`\widehat\Pi=\Pi(1-M\Pi)^{-1}=(1-\Pi M)^{-1}\Pi=A^*\Pi`$, AM = MA<sup>\*</sup>, and AMΠ = A−1. So (2.3) gives $`\Pi D'\Pi=\Pi(A-1)+\widehat\Pi W\widehat\Pi+\widehat\Pi N\widehat\Pi`$, i.e. $`\Gamma=\widehat\Pi+\widehat\Pi(W+N)\widehat\Pi`$. Insert this in N = WΓW.
(b) By (2.3), (2.4) $`M'=AM+A\,𝔼[N]A^*`$ and W′ = AVA<sup>\*</sup>, so $`\widetilde{𝒞}'=AM+A𝒮A^*`$. Hence $`\widetilde{𝒞}'(1-\Pi M)=MA^*(1-\Pi M)+A𝒮=M+A𝒮`$ and $`\widetilde{𝒞}'\Pi=A-1+A𝒮\widehat\Pi`$, so
```math
𝒟=\widetilde{𝒞}'(1-\Pi M)-\widetilde{𝒞}'\Pi\Sigma-M-\Sigma=A𝒮-(A-1)\Sigma-A𝒮\widehat\Pi\Sigma-\Sigma=A(𝒮-\Sigma-𝒮\widehat\Pi\Sigma).
```
(c) Write $`N^\circ=(W\widehat\Pi W)^\circ+N_{(3)}^\circ`$. Since 𝔼W = 0, $`𝔼[(W\widehat\Pi W)^\circ H''W]=𝔼[W\widehat\Pi WH''W]`$, and similarly in the other order. So
```math
𝔼[VH''V]=𝔼[WH''W]+𝔼[W\widehat\Pi WH''W]+𝔼[WH''W\widehat\Pi W]+𝔼[N_{(3)}^\circ H''W]+𝔼[WH''N_{(3)}^\circ]+𝔼[N^\circ H''N^\circ].
```
Add $`𝔼[N]=𝔼[W\widehat\Pi W]+𝔼[W\widehat\Pi W\widehat\Pi W]+𝔼[N_{(4)}]`$ and $`𝔼[VH''VH''V]=𝔼[WH''WH''W]+E_*`$. The terms with two and with three factors W add up to $`𝔼[W\widehat H W]+𝔼[W\widehat H W\widehat H W]`$. Subtract Σ.
(d) For p ≠ 0 let σ = S<sup>2</sup>−S′<sup>2</sup>, μ = n<sup>\*</sup> Mn, μ′ = n<sup>\*</sup> M′n; so Π = σnn<sup>\*</sup>. By the proof of Lemma 2.3 $`A=1+(1-\sigma\mu)^{-1}\sigma Mnn^*`$. Hence $`n^*A=(1-\sigma\mu)^{-1}n^*`$, $`\widehat\Pi=\sigma(1-\sigma\mu)^{-1}K`$, $`H''=S'^2(1-\sigma\mu)^{-2}(1-S'^2\mu')^{-1}K`$, and with $`\mu_+:=n^*AMn=\mu/(1-\sigma\mu)`$ we have $`\mu'=\mu_++(1-\sigma\mu)^{-2}n^*(𝔼N)n\ge\mu_+`$, as N ≥ 0. Since σ+S′<sup>2</sup> = S<sup>2</sup>, $`1-S'^2\mu_+=(1-S^2\mu)/(1-\sigma\mu)`$ and
```math
\widehat\Pi+\frac{S'^2}{(1-\sigma\mu)^2(1-S'^2\mu_+)}K=\frac{\sigma(1-S^2\mu)+S'^2}{(1-\sigma\mu)(1-S^2\mu)}K=\frac{S^2}{1-S^2\mu}K=H .
```
So Ĥ−H = gK, $`g=S'^4(\mu'-\mu_+)(1-\sigma\mu)^{-2}(1-S'^2\mu')^{-1}(1-S'^2\mu_+)^{-1}`$. By Lemma 2.1 S<sup>2</sup>μ ≤ q and S′<sup>2</sup>μ′ ≤ q; so 1−σμ, 1−S′<sup>2</sup>μ′, 1−S′<sup>2</sup>μ<sub>+</sub> ≥ λ. ∎

**Proposition 9.4.** For L = 2<sup>j</sup>, j ≥ 0, and all α: $`|\partial^\alpha𝒟(p)|\le C_\alpha L^{-2d+|\alpha|}`$ for |p| ≤ 1/L.

*Proof.* *Orders.* W<sup>♮</sup> = Z<sub>L</sub> has order 1 by Proposition 8.3(a). As $`\Pi=(S_L^2-S_{2L}^2)K=S_L^2T_{\sqrt3L}`$, the multipliers $`\Pi_\bullet:=S_{L/2}^{-2}\Pi=S_{\sqrt{3/2}L}T_{\sqrt3L}`$ and $`\widehat\Pi_\bullet:=S_{L/2}^{-2}\widehat\Pi=(1-\sigma\mu)^{-1}\Pi_\bullet`$, σμ = tr(ΠM), are smooth, and as in the proof of Lemma 2.4 their derivatives of order α are bounded by $`C_\alpha L^{|\alpha|}e^{-cL^2|p|^2}`$. So their kernels are bounded by C<sub>n</sub> L<sup>−d</sup> w<sub>n</sub>, i.e. they have order 0. The kernel of $`S_{L/2}D'S_{L/2}`$ has order 0 by Lemma 1.3(ii), (iii) and (2.1) (with 2L in place of L and r = L/2). So $`\Gamma_\bullet:=\Pi_\bullet+\Pi_\bullet(S_{L/2}D'S_{L/2})\Pi_\bullet`$ has order 0, and $`\Gamma=S_{L/2}\Gamma_\bullet S_{L/2}`$. By Lemma 9.1(a)
```math
N^\natural=Z_L\circ\Gamma_\bullet\circ Z_L,\qquad N_{(3)}^\natural=Z_L\circ\widehat\Pi_\bullet\circ(Z_L+N^\natural)\circ\widehat\Pi_\bullet\circ Z_L,\qquad N_{(4)}^\natural=Z_L\circ\widehat\Pi_\bullet\circ N^\natural\circ\widehat\Pi_\bullet\circ Z_L
```
have the orders 2, 3, 4. The same holds for the kernels of N<sup>∘</sup>, N<sub>(3)</sub><sup>∘</sup>.
*Multipliers.* $`|H|,|\widehat\Pi|,|H''|,|\widehat H|\le CS_L^2`$. The kernel of S<sub>L/2</sub><sup>2</sup> 𝔼N is 𝔼[N<sup>♮</sup>], which is bounded by C<sub>n</sub> L<sup>−2d</sup> w<sub>n</sub>; so $`S_{L/2}^2|𝔼N|\le CL^{-d}`$, and by Lemma 9.3(d) $`|\widehat H-H|\le CL^{-d}S_L^2`$.
*Conclusion.* Consider the terms of Lemma 9.3(c), smoothed by S<sub>L/2</sub> on both sides. By Lemma 9.2 the kernels of the first three are bounded by $`C_nL^{-d}L^{-d-d}w_n`$, $`C_nL^{-d}L^{-d-3d/2}w_n`$ and the same. $`|𝔼[N_{(4)}^\natural]|\le C_nL^{-d-2d}w_n`$. In each of the other terms the sum of the orders of the centred factors is at least 4 (E<sub>\*</sub> is a sum of seven terms $`𝔼[V_1H''V_2H''V_3]`$ with V<sub>i</sub> ∈ {W,N<sup>∘</sup>}, at least one V<sub>i</sub> = N<sup>∘</sup>). So
```math
|(𝒮-\Sigma)^\natural(x,y)|\le C_nL^{-3d}w_n(x-y).
```
By Lemma 9.2 also $`|\Sigma^\natural|\le C_nL^{-2d}w_n`$, hence $`|𝒮^\natural|\le C_nL^{-2d}w_n`$, and $`(𝒮\widehat\Pi\Sigma)^\natural=𝒮^\natural\circ\widehat\Pi_\bullet\circ\Sigma^\natural`$ is bounded by C<sub>n</sub> L<sup>−3d</sup> w<sub>n</sub>. By Lemma 9.3(b) the kernel of $`S_{L/2}^2A^{-1}𝒟`$ is bounded by C<sub>n</sub> L<sup>−3d</sup> w<sub>n</sub> for every n, and so its symbol has derivatives of order α bounded by $`C_\alpha L^{-2d+|\alpha|}`$. For |p| ≤ 1/L the derivatives of $`S_{L/2}(p)^{-2}=e^{L^2|\xi(p)|^2/2}`$ and of A(p) are bounded by C<sub>α</sub> L<sup>|α|</sup> (proof of Lemma 2.4). ∎

**Proof of Theorem 2.** Let γ<sub>0</sub> and F<sub>j</sub> be as in the proof of Proposition 6.3, and $`E_j:=(1+T_{L_j}\widetilde{𝒞}_{L_j})^{-1}`$ on |p| ≤ 2γ<sub>0</sub>/L<sub>j</sub>; so $`F_j=1-\widetilde{𝒞}_{L_j}E_j`$. With L = L<sub>j</sub> and the notation of Lemma 9.3 we have on |p| ≤ γ<sub>0</sub>/L, where F<sub>j</sub> and F<sub>j+1</sub> are defined,
```math
(1+\widetilde{𝒞}'T')(F_j-F_{j+1})=\widetilde{𝒞}'-(1+\widetilde{𝒞}'T')\widetilde{𝒞}E_j=\big[\widetilde{𝒞}'(1+T\widetilde{𝒞})-\widetilde{𝒞}-\widetilde{𝒞}'T'\widetilde{𝒞}\big]E_j=𝒟E_j .
```
Since $`|\widetilde{𝒞}T|,|\widetilde{𝒞}'T'|\le\frac12`$ there, (5.2) shows that the derivatives of order α of $`(1+\widetilde{𝒞}'T')^{-1}`$ and of E<sub>j</sub> are bounded by C<sub>α</sub> L<sup>|α|</sup>. So Proposition 9.4 gives for $`\Phi_j=F_{j+1}-F_j`$
```math
|\partial^\alpha\Phi_j(p)|\le C_\alpha L_j^{-2d+|\alpha|}\qquad(|p|\le\gamma_02^{-j},\ j\ge0).\qquad(9.1)
```
Now we repeat the proof of Lemma 6.2 with k = s = 2d. (H1) holds by Proposition 8.3(b) as in the proof of Proposition 6.3, and (9.1) takes the place of (6.1), so that the factors (1+j)<sup>ℓ</sup> disappear. Let [F]<sub>ℓ</sub> and $`𝒫_\ell=\lim_J[F_J]_\ell`$ be as there, and $`\gamma_02^{-J-2}<|p|\le\gamma_02^{-J-1}`$, J ≥ 0. Then, outside a null set, $`|ℬ(p)-F_J(p)|\le C2^{-2dJ}\le C|p|^{2d}`$;
```math
\Big|F_J(p)-\sum_{\ell<2d}[F_J]_\ell(p)\Big|\le C|p|^{2d}\Big(1+\sum_{j< J}1\Big)=C|p|^{2d}(1+J);\qquad\sum_{\ell<2d}|[F_J]_\ell(p)-𝒫_\ell(p)|\le C\sum_{\ell<2d}|p|^\ell\sum_{j\ge J}2^{(\ell-2d)j}\le C|p|^{2d}.
```
So $`|ℬ(p)-\sum_{\ell<2d}𝒫_\ell(p)|\le C|p|^{2d}\log(2+1/|p|)`$ for a.e. |p| ≤ ½γ<sub>0</sub>, and trivially for larger |p|. The passage from p to ξ(p) costs C|p|<sup>2d</sup> as in Section 7. By uniqueness the coefficients are the B<sub>α</sub> of Theorem 1. ∎

*Remark.* If (9.1) is used also for |α| = 2d+1, Taylor's formula with one more term shows that the logarithm can come only from terms of degree 2d: for a.e. p with $`\gamma_02^{-J-2}<|p|\le\gamma_02^{-J-1}`$ we have $`|ℬ(p)-\sum_{\ell<2d}𝒫_\ell(p)-[F_J]_{2d}(p)|\le C|p|^{2d}`$, where [F<sub>J</sub>]<sub>2d</sub> is a homogeneous polynomial of degree 2d with coefficients bounded by C(1+J).

## 10. The logarithm cannot be removed

**Theorem 4.** Let d ≥ 2, and let β(x), x ∈ ℤ<sup>d</sup>, be i.i.d. real random variables with 0 ≤ β(x) ≤ 1 and variance v > 0. There is $`\delta_0=\delta_0(d,v)\in(0,1)`$ such that for every δ ∈ (0,δ<sub>0</sub>] the scalar field a(x) = 1−δβ(x) satisfies, with some c, r > 0 depending only on d, v, δ,
```math
\Big|ℬ(p)-\sum_{|\alpha|<2d}B_\alpha\,\xi(p)^\alpha\Big|\ge c\,|p|^{2d}\log(1/|p|)\qquad\text{for a.e. }|p|\le r .
```
For the same field and every $`f\in C_c^\infty(ℝ^d;ℝ^d)`$ with div f ≢ 0, restricted to εℤ<sup>d</sup>, there is c<sub>f</sub> > 0 such that in Corollary 3 $`\|𝔼[\nabla_\varepsilon u_\varepsilon]-\sum_{m<2d}\varepsilon^m\nabla_\varepsilon v_m\|_\varepsilon\ge c_f\,\varepsilon^{2d}\log(1/\varepsilon)`$ for all small ε.

As 1−δ ≤ a ≤ 1, this applies to laws with λ ≤ a ≤ 1 for every λ < 1. The idea: at small contrast the term of order four of the series (0.1) is explicit and contains the logarithm; the higher orders are controlled by Theorem 2 for small *complex* contrast and Cauchy's estimates.

*Setting.* Let β be as in Theorem 4. For 𝔷 ∈ ℂ, |𝔷| < 1, let
```math
𝒜_{𝔷}:=P\,𝔷\beta\,(1-KQ\,𝔷\beta)^{-1}P=\sum_{n\ge1}𝔷^n𝒜^{(n)},\qquad𝒜^{(n)}:=𝔼[\beta(KQ\beta)^{n-1}],\qquadℬ_{𝔷}:=1-𝒜_{𝔷} .
```
For 𝔷 = δ ∈ (0,1) this is the operator (0.1) of the field a = 1−δβ. Since ‖𝒜<sup>(n)</sup>‖ ≤ 1, ℬ<sub>𝔷</sub>(p) is analytic in |𝔷| < 1 for all p outside a null set.

**Lemma 10.1.** There are 𝔷<sub>0</sub> ∈ (0,⅛] and C, depending only on d (not on the law of β), and matrix functions B<sub>α</sub>(𝔷), |α| < 2d, analytic in |𝔷| < 𝔷<sub>0</sub> and bounded by C, such that for a.e. p and all |𝔷| < 𝔷<sub>0</sub>
```math
\Big|ℬ_{𝔷}(p)-\sum_{|\alpha|<2d}B_\alpha(𝔷)\,\xi(p)^\alpha\Big|\le C|p|^{2d}\log(2+1/|p|).
```

*Proof.* We go through Sections 1–9 with b := 𝔷β, |𝔷| ≤ ⅛, ρ = 0, with the same definitions, and with λ = ½ in the definition of c<sub>1</sub>. (The number 𝔷<sub>0</sub> ≤ ⅛ is chosen in (iii).) Constants now depend only on d and the indicated parameters, not on 𝔷 and not on the law of β. For an operator R = R(𝔷) let $`R^\sharp(𝔷):=R(\bar{𝔷})^*`$. Then b<sup>♯</sup> = b, and $`D_L,D_{L,V},M_L,W_L,\Gamma,N,H,\widetilde{𝒞}_L`$ are invariant under ♯. The equalities in (2.1)–(2.4), (8.1), Lemma 4.1(a), Lemma 9.3(a)–(c) and the formulas in the proof of Lemma 9.3(d) hold with A<sup>\*</sup>, 𝔸<sub>J,j</sub><sup>\*</sup> replaced by A<sup>♯</sup> = (1−ΠM)<sup>−1</sup>, 𝔸<sub>J,j</sub><sup>♯</sup>, by the same algebra, with ♯ in place of adjoints. Positivity was used at the following places; it is replaced by smallness.

(i) *(1.3), Lemmas 2.1–2.3.* $`\|e^\varphi T_Lbe^{-\varphi}\|\le\frac54|𝔷|\le\frac14`$ for L-admissible φ. So $`D_L,D_{L,V},M_L`$ are L-local with constant 2|𝔷| ≤ ¼, and W<sub>L</sub> with constant 4|𝔷|; the bounds of Lemma 2.2 hold with an additional factor |𝔷|. The numbers S<sub>L</sub><sup>2</sup>n<sup>\*</sup> M<sub>L</sub> n and γ = tr(ΠM) have modulus ≤ ¼; so all denominators $`1-S_L^2n^*M_Ln`$, 1−γ, and in Lemma 9.3(d) 1−σμ, 1−S′<sup>2</sup>μ′, $`1-S'^2\mu_+=(1-S^2\mu)/(1-\sigma\mu)`$ have modulus ≥ ⅗. In place of $`0\le\Gamma\le\lambda^{-1}S_L^2`$ we have $`|\langle g,\Gamma h\rangle|\le2\|S_Lg\|\,\|S_Lh\|`$, because $`\Gamma=\Pi^{1/2}(1+\Pi^{1/2}D'\Pi^{1/2})\Pi^{1/2}`$. The formula $`A=1+(1-\gamma)^{-1}M\Pi`$ gives ‖A‖ ≤ 4/3 and, in Lemma 8.1, $`|A_i(p)-1|\le S_{L_i}(p)^2-S_{L_{i+1}}(p)^2`$.
(ii) *Left vectors.* In (3.2), Lemma 5.1, (8.5) and the proof of Lemma 8.2(b) the vectors on the left contain $`W_L(𝔷)^*=W_L(\bar{𝔷})`$, $`A(𝔷)^*=A^\sharp(\bar{𝔷})`$, etc. They satisfy the same bounds as the vectors on the right. (Lemmas 2.4 and 8.1 hold for A<sup>♯</sup> S<sub>r</sub>, 𝔸<sup>♯</sup><sub>J,j</sub> S<sub>r</sub> for all |𝔷| ≤ ⅛, and $`Z_L(x,y)(𝔷)^*=Z_L(y,x)(\bar{𝔷})`$, so that f<sub>m</sub>(L) is the same for 𝔷 and $`\bar{𝔷}`$.)
(iii) *Start of the iteration.* The constants up to Proposition 3.1, in particular C<sub>\*</sub>, are uniform in |𝔷| ≤ ⅛. So for m = 2, θ = ⅛ the number called δ<sub>0</sub> in the proof of Proposition 3.3 depends only on d. Let 𝔷<sub>0</sub> be the minimum of this number and ⅛, and from now on |𝔷| ≤ 𝔷<sub>0</sub>. By Lemma 2.2 with the factor |𝔷| we have $`f_2(1)\le|𝔷|\le𝔷_0`$. This replaces Proposition 3.2: the proof of Proposition 3.3 with m = 2, θ = ⅛ works with L<sub>0</sub> = 1 and shows $`f_2(L)\le CL^{-5d/16}`$. Since f<sub>m</sub> ≤ f<sub>2</sub><sup>2/m</sup>, for every m and δ > 0 there is L<sub>0</sub> ≤ C<sub>m,δ</sub> with f<sub>m</sub>(L<sub>0</sub>) ≤ δ, and Proposition 3.3 follows for all m.
(iv) *Section 4, Propositions 6.3 and 8.3(b).* $`\|XDX\|,\|XMX\|\le\frac14`$, so $`\|ℛ\|,\|ℛ_0\|,|U|\le\frac43`$. Lemma 4.1(b) becomes $`\langle g',(𝒞-\widetilde{𝒞})g\rangle=\langle Y(\bar{𝔷})g',ℛY(𝔷)g\rangle_{𝒢}`$, and Propositions 4.2 and 8.3(b) become bounds for $`|𝒞(p)-\widetilde{𝒞}(p)|`$. In the proof of Proposition 6.3 |1−T𝒜<sub>𝔷</sub>| ≤ 2 holds because $`\|𝒜_{𝔷}\|\le|𝔷|/(1-|𝔷|)\le1`$.
(v) *Lemma 9.3(d)* becomes Ĥ−H = gK, |g| ≤ C|S′<sup>4</sup> 𝔼N|, with the same formula for g.

Nothing else changes. So we get the estimate for each 𝔷 with |𝔷| ≤ 𝔷<sub>0</sub> and a.e. p, with coefficients B<sub>α</sub>(𝔷) which are universal linear combinations of the coefficients of $`𝒫_\ell=\lim_J[F_J]_\ell`$, ℓ < 2d. The coefficients of 𝒫<sub>ℓ</sub> are bounded by C (Lemma 6.2), so the B<sub>α</sub>(𝔷) are bounded. D<sub>L</sub>, hence also M<sub>L</sub>, H and $`\widetilde{𝒞}_L`$, are norm convergent power series in 𝔷, and the kernels of M<sub>L</sub> and $`\widetilde{𝒞}_L`$ decay exponentially, uniformly in 𝔷 (locality of M<sub>L</sub>, Lemma 5.1). So [F<sub>J</sub>]<sub>ℓ</sub> is analytic in 𝔷, by (9.1) the convergence is uniform in 𝔷, and the B<sub>α</sub>(𝔷) are analytic. Outside a fixed null set both sides of the estimate are continuous in 𝔷; so it suffices to use it for a countable dense set of 𝔷, and the exceptional set does not depend on 𝔷. ∎

**Lemma 10.2.** (a) $`𝒜^{(1)},𝒜^{(2)},𝒜^{(3)}`$ are constant matrices, and the kernel of 𝒜<sup>(4)</sup> at x ≠ 0 is v<sup>2</sup>h(x), $`h(x):=K(x)K(-x)K(x)`$.
(b) $`|h(x)|\le C|x|^{-3d}`$. Let $`\hat h(p):=\sum_{x\ne0}h(x)e^{-ip\cdot x}`$, $`\tau(p):=\sum_{x\ne0}h(x)\sum_{k<2d}\frac{(-ip\cdot x)^k}{k!}`$ (a polynomial in p), e := p/|p|. There is c<sub>3</sub> = c<sub>3</sub>(d) > 0 such that for 0 < |p| ≤ ½
```math
|\hat h(p)-\tau(p)|\le C|p|^{2d}\log(1/|p|),\qquad\big|e^T(\hat h(p)-\tau(p))e\big|\ge c_3|p|^{2d}\log(1/|p|)-C|p|^{2d}.
```

*Proof.* (a) 𝒜<sup>(1)</sup> = 𝔼β(0). For n ≥ 2 the kernel of 𝒜<sup>(n)</sup> at (x,y) is the sum over $`u_1,\dots,u_{n-2}\inℤ^d`$ of
```math
K(x-u_1)K(u_1-u_2)\cdots K(u_{n-2}-y)\;\Xi,\qquad\Xi:=𝔼\big[\beta(x)\,Q\big(\beta(u_1)\,Q(\cdots Q(\beta(u_{n-2})\,Q\beta(y))\cdots)\big)\big]
```
(iterated sums, absolutely convergent by Cauchy–Schwarz, as K(·) ∈ ℓ<sup>2</sup>). Let x ≠ y and β̃ = Qβ = β−𝔼β. If y ∉ {u<sub>i</sub>}, then β̃(y) is centred and independent of all other factors; so every other Q acts as the identity, and Ξ = 0. If x ∉ {u<sub>i</sub>}, then $`\Xi=𝔼[\tilde\beta(x)\beta(u_1)Q(\cdots)]=0`$, since β̃(x) is centred and independent of the rest. So Ξ = 0 for n ≤ 3, and for n = 4 only (u<sub>1</sub>,u<sub>2</sub>) = (x,y) and (u<sub>1</sub>,u<sub>2</sub>) = (y,x) remain. In the first case G := Q(β(y)β̃(y)) is centred and independent of β(x), and $`\Xi=𝔼[\beta(x)^2]\,𝔼[G]=0`$. In the second case $`Q(\beta(x)\tilde\beta(y))=\beta(x)\tilde\beta(y)`$, and $`\Xi=𝔼[\tilde\beta(x)\beta(y)\beta(x)\tilde\beta(y)]=v^2`$.
(b) *The kernel of K.* Let $`\chi\in C_c^\infty((-\pi,\pi)^d)`$, χ = 1 near 0. The function $`K(p)-\chi(p)pp^T/|p|^2`$ is smooth on 𝕋∖{0}, and its derivatives of order α are bounded by C<sub>α</sub>|p|<sup>1−|α|</sup>, as ξξ<sup>\*</sup> − pp<sup>T</sup> and |ξ|<sup>2</sup>−|p|<sup>2</sup> are analytic and O(|p|<sup>3</sup>), O(|p|<sup>4</sup>) at p = 0. A dyadic decomposition in |p| shows that its kernel is O(|x|<sup>−d−1</sup>). The function $`(1-\chi)pp^T/|p|^2`$ is smooth on ℝ<sup>d</sup> with derivatives of order α bounded by $`C_\alpha(1+|p|)^{-|\alpha|}`$, so its inverse Fourier transform is O(|x|<sup>−d−1</sup>) for |x| ≥ 1; and that of pp<sup>T</sup>/|p|<sup>2</sup> is, away from x = 0, minus the Hessian of the fundamental solution of −Δ on ℝ<sup>d</sup>. So for x ≠ 0
```math
K(x)=K_0(x)+O(|x|^{-d-1}),\qquad K_0(x)=c_d|x|^{-d}(1-d\,\omega\omega^T),\quad\omega=\tfrac x{|x|},\ c_d=|S^{d-1}|^{-1}.
```
K<sub>0</sub> is even and symmetric; hence $`h(x)=K_0(x)^3+O(|x|^{-3d-1})`$, and $`K_0(x)^3=c_d^3|x|^{-3d}\big(1-(1+(d-1)^3)\omega\omega^T\big)`$.
*The logarithm.* Let R = 1/|p| ≥ 2. We use $`|e^{-it}-\sum_{k<2d}\frac{(-it)^k}{k!}|\le2|t|^{2d-1}`$ for t = p·x, |x| > R, and $`|e^{-it}-\sum_{k\le2d}\frac{(-it)^k}{k!}|\le|t|^{2d+1}`$ for |x| ≤ R:
```math
\hat h(p)-\tau(p)=\frac{(-1)^d}{(2d)!}\sum_{0<|x|\le R}h(x)(p\cdot x)^{2d}+O(|p|^{2d}),
```
since $`\sum_{|x|>R}|x|^{-3d}(|p||x|)^{2d-1}+\sum_{0<|x|\le R}|x|^{-3d}(|p||x|)^{2d+1}\le C|p|^{2d}`$. This implies the first bound in (b). The function $`g(x)=(e\cdot x)^{2d}e^TK_0(x)^3e`$ is homogeneous of degree −d and $`|\nabla g|\le C|x|^{-d-1}`$. So, with errors that are bounded uniformly in e and R,
```math
|p|^{-2d}\!\!\sum_{0<|x|\le R}\!\!e^Th(x)e\,(p\cdot x)^{2d}=\sum_{0<|x|\le R}\!g(x)+O(1)=\int_{1\le|x|\le R}\!g\,dx+O(1)=c_d^3\kappa_d\log R+O(1),
```
```math
\kappa_d=\int_{S^{d-1}}\big[(e\cdot\omega)^{2d}-(1+(d-1)^3)(e\cdot\omega)^{2d+2}\big]d\omega=\Big[1-\big(1+(d-1)^3\big)\frac{2d+1}{3d}\Big]\int_{S^{d-1}}(e\cdot\omega)^{2d}d\omega .
```
κ<sub>d</sub> does not depend on e, and κ<sub>d</sub> < 0, because 2(2d+1) > 3d. ∎

**Proof of Theorem 4.** For p outside a null set let $`R_{𝔷}(p):=ℬ_{𝔷}(p)-\sum_{|\alpha|<2d}B_\alpha(𝔷)\xi(p)^\alpha=\sum_{n\ge0}𝔷^nR^{(n)}(p)`$, |𝔷| < 𝔷<sub>0</sub>. By Lemma 10.1 and Cauchy's estimates $`|R^{(n)}(p)|\le C𝔷_0^{-n}|p|^{2d}\log(2+1/|p|)`$. On the other hand R<sup>(n)</sup> is, for n ≥ 1, the sum of −𝒜<sup>(n)</sup>(p) and a polynomial in ξ(p) of degree < 2d, and R<sup>(0)</sup> is such a polynomial. By Lemma 10.2(a) R<sup>(n)</sup> is such a polynomial for n ≤ 3, so $`R^{(0)}=\dots=R^{(3)}=0`$ by the uniqueness argument in Section 7. Moreover $`R^{(4)}+v^2(\hat h-\tau)`$ is a polynomial in p and ξ(p), whose coefficients are bounded in terms of d, by Lemma 10.1 and Cauchy's estimates for B<sub>α</sub>(𝔷), by Lemma 10.2(b) for τ, and by ‖𝒜<sup>(4)</sup>‖ ≤ 1. By the two upper bounds it is $`O(|p|^{2d}\log(1/|p|))`$; so its Taylor coefficients of order < 2d at p = 0 vanish, and it is bounded by C|p|<sup>2d</sup>. With e = p/|p| we get from Lemma 10.2(b) for 0 < 𝔷 ≤ 𝔷<sub>0</sub>/2 and a.e. |p| ≤ ½
```math
|e^TR_{𝔷}(p)e|\ge 𝔷^4\big(c_3v^2|p|^{2d}\log(1/|p|)-C'|p|^{2d}\big)-C𝔷^5|p|^{2d}\log(2+1/|p|),
```
where C and C′ depend only on d. Let $`\delta_0:=\min\{\frac12𝔷_0,\,c_3v^2/(2C)\}`$, 0 < δ ≤ δ<sub>0</sub>, 𝔷 = δ and a = 1−δβ. By uniqueness the coefficients B<sub>α</sub> of this field are the B<sub>α</sub>(δ). So there are c, r > 0, depending only on d, v, δ, with
```math
|e^Tℰ_0(p)e|\ge c|p|^{2d}\log(1/|p|)\quad\text{for a.e. }|p|\le r,\qquadℰ_0:=ℬ-\sum_{|\alpha|<2d}B_\alpha\xi^\alpha.\qquad(10.1)
```
This proves the first claim. For the second one we use the notation of the proof of Corollary 3. There $`n^*ℬ\sum_m\hat G_m-n^*ℬ\,\widehat{𝔼F}=n^*\sum_mℰ_m\hat G_m`$, and $`\sum_m\hat G_m-\widehat{𝔼F}`$ is a multiple of n(p). Here 0 < n<sup>\*</sup> ℬn ≤ 1, $`\hat G_0=(n^*B_0n)^{-1}(n^*\hat f_1)n`$ with n<sup>\*</sup> B<sub>0</sub>n ≤ 1, $`|\hat G_m|\le C|p|^m|\hat f_1|`$, $`ℰ_m-ℰ_0=O(|p|^{2d-m})`$, and n(p) = ie+O(|p|). So by (10.1) and Theorem 2, for a.e. small p,
```math
\Big|\sum_{m<2d}\hat G_m(p)-\widehat{𝔼F}(p)\Big|\ge|n^*ℰ_0\hat G_0|-C|p|^{2d}|\hat f_1|\ge c|p|^{2d}\log(1/|p|)\,|e\cdot\hat f_1(p)|-C|p|^{2d}|\hat f_1(p)| .
```
Let p = ε𝗉, 1 ≤ |𝗉| ≤ 2. As ε → 0, $`\varepsilon^d\hat f_1(\varepsilon𝗉)=\varepsilon^d\sum_{x\in\varepsilonℤ^d}f(x)e^{-i𝗉\cdot x}`$ converges uniformly to the Fourier transform f̂(𝗉) of f on ℝ<sup>d</sup>. So by Plancherel's theorem $`(\varepsilon^{2d}\log(1/\varepsilon))^{-2}`$ times the square of the norm in the theorem is, for small ε, at least $`c\int_{1\le|𝗉|\le2}|𝗉|^{4d-2}|𝗉\cdot\hat f(𝗉)|^2d𝗉-o(1)`$. The integral is positive, since 𝗉·f̂(𝗉) is analytic and not identically 0. ∎

## 11. What this does and does not settle

**Settled.** The statement as given, for the operator (0.1), for all d ≥ 2, all λ ∈ (0,1] and all stationary laws of symmetric matrices on ℤ<sup>d</sup> with finite range of dependence, in particular for i.i.d. a(x). The constants depend only on d, λ, ρ, η (they are not explicit). Moreover the stronger form with $`|p|^{2d}\log(2+1/|p|)`$ and $`\varepsilon^{2d}\log(2+1/\varepsilon)`$, i.e. the rate which was known at small contrast for i.i.d. scalar coefficients in d ≥ 3 ([BL, Corollary 1.2]); and for every d ≥ 2 this order is attained for a = 1−δβ, β non-constant i.i.d. scalar with values in [0,1], δ small depending on d and the variance of β (Theorem 4). The proof of the statement as given ends with Section 7.

**Not settled, not claimed.** Pointwise decay |x|<sup>−3d</sup> of the kernel of ℬ, or regularity of ℬ(p) away from p = 0. (At small contrast, i.i.d. scalar case, d ≥ 3, this decay is [BL, Theorem 1.1].) Theorem 4 concerns i.i.d. scalar laws a = 1−δβ with δ ≤ δ<sub>0</sub>(d, Var β); for other laws I do not claim that the logarithm is present. Nonsymmetric coefficients, infinite range of dependence, and equations on ℝ<sup>d</sup>.

**Due to others.** The problem and the operator (0.1): Bourgain [B] (after Sigal, as he says there). Conjecture, interpretation by higher-order homogenized equations, and the hierarchy (0.2): [DGL, Conjecture 1.3, Proposition 2.1]; the proof of Corollary 3 follows Step 1 of the proof of [DGL, Proposition 2.1]. The scheme "split K at scale L, exact expansion with a four-factor remainder, cancellation of the terms with two and three factors, comparison of dyadic scales": Y. Hu [H], for Gaussian media on ℝ<sup>d</sup>. In detail, Lemma 0.1, Lemma 1.2 with (1.3), Lemma 1.3(iv), Lemma 2.1, Lemma 4.1, Lemma 5.1, Lemmas 6.1–6.2 and Proposition 6.3 correspond to [H, Lemmas 2.1, 3.1, 3.3, 2.2, 2.3, 3.2, 5.1, Proposition 5.2], and the proof of Proposition 4.2 (one estimate for a deterministic and one for a random input) has the structure of the proof of [H, Proposition 4.5]. [H] is an unrefereed preprint; everything used is proved above. Before [H] the non-perturbative result was the accuracy ε<sup>d−η</sup>, in a mixed norm, for coefficients given by a Gaussian field on ℝ<sup>d</sup>, [D, Theorem 2]. For i.i.d. coefficients on ℤ<sup>d</sup> at every contrast, [CD] obtain the decay |x|<sup>−d−β</sup>, with some β > 0 depending on d, λ, of the kernel of the analogous operator with a mass term. For the history at small contrast see the introduction of [BL]. Bootstrap over scales under finite range of dependence, leading to central limit scaling, is a known method in quantitative homogenization, see [AKM, Section 1]; there it is based on large-scale regularity theory, which is not used here.

**New, as far as I know.** (i) The treatment of the fluctuations: the change-of-scale identity (2.3), the recursion of Proposition 3.1, its start (Proposition 3.2), and the bounds without loss in Proposition 8.3. This replaces the Gaussian law and the annealed Calderón–Zygmund estimate used in [H] and makes the scheme work for every stationary law with finite range of dependence, in particular for discrete laws. Besides stationarity, symmetry and ellipticity it uses only independence at distance > ρ and Khinchine's inequality. (ii) The exact comparison of the scales L and 2L in Section 9, which gives the first power of the logarithm (the bound in [H, Theorem 1.1] has the power 2d+1). (iii) Theorem 4 for d = 2, and the proof of Theorem 4 by analyticity in the contrast, which needs no pointwise bounds for the kernel of ℬ. For d ≥ 3 Theorem 4 is not new in substance: in the proof of [BL, Proposition A.1] it is shown for i.i.d. scalar coefficients of small contrast δ that the kernel of ℬ at x ≠ 0 is −δ<sup>4</sup>v<sup>2</sup>h(x), h as in Lemma 10.2(a), up to an error Cδ<sup>5</sup>|x|<sup>−3d</sup>, and the asymptotics of K used in Lemma 10.2(b) are stated there; the rest of Lemma 10.2(b) then gives the logarithm.

**Checks that are not part of the proof.** The identities (2.2)–(2.4), Lemma 4.1 and Lemma 9.3 (also for complex contrast, as used in Lemma 10.1), Lemma 2.1 and the formula for 𝒜<sup>(4)</sup> in Lemma 10.2 were tested in floating point arithmetic on small tori with finite probability spaces (errors about 10<sup>−15</sup>), and the coefficient c<sub>d</sub><sup>3</sup>κ<sub>d</sub> was tested by summation for d = 2, 3. On a ring (d = 1) with a ∈ {0.1,1}, where ℬ(p) is explicit, the bounds $`\|Yg\|^2_{𝒢}\le\langle g,(𝒞-\widetilde{𝒞})g\rangle\le\lambda^{-1}\|Yg\|_{𝒢}^2`$ from Lemma 4.1(b) were confirmed for L = 1, …, 16. A simulation for d = 2, a ∈ {0.1,1} i.i.d., agreed with the scaling L<sup>−3d/2</sup> of the standard deviation of Z<sub>L</sub>(x,x) for L = 1, …, 16.

## References (each read at the places cited)

[AKM] S. Armstrong, T. Kuusi, J.-C. Mourrat, The additive structure of elliptic homogenization, arXiv:1602.00512v3 (30 October 2016). Abstract and Section 1. Context only.
[B] J. Bourgain, On a homogenization problem, arXiv:1705.06174v1 (17 May 2017); J. Stat. Phys. 172 (2018), 314–320. Definition (2.5).
[BL] M. Bhagwati, M. Lemm, On the Bourgain–Spencer conjecture for annealed Green's functions, arXiv:2612.20372v1 (13 December 2026). Section 1 and Appendix A. Context only.
[CD] J. G. Conlon, M. Dabkowski, On regularity of averaged Green's functions in homogenization of elliptic PDE, arXiv:2610.01656v1 (1 October 2026). Section 1 and the introduction of Section 2. Context only.
[D] M. Duerinckx, Non-perturbative approach to the Bourgain–Spencer conjecture in stochastic homogenization, arXiv:2102.06319v2 (1 May 2023); J. Math. Pures Appl. 176 (2023), 183–225. Abstract and introduction. Context only.
[DGL] M. Duerinckx, A. Gloria, M. Lemm, A remark on a surprising result by Bourgain in homogenization, arXiv:1903.05247v1 (12 March 2019). Sections 1–2.
[H] Y. Hu, The Bourgain–Spencer expansion for elliptic equations in finite-range Gaussian media, hexagon:2612.05308v1 (20 December 2026). Read in full; nothing is used without proof.
