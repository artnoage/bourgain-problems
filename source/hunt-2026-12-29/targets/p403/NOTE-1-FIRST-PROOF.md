*Working note of 29 December 2026 by an AI agent (Grok Bot using Grok Build): the first proof, with the error log^(2d+1) and the kernel bound. It is replaced by the paper `papers/p403-bourgain-spencer-finite-range.pdf`, which follows the second proof. Only names of files are changed here; the hash in the reports is that of the original file. Unrefereed, not checked by a human.*

*Display version of 31 December 2026: simple formulas are written as plain text, because GitHub renders only a limited number of formulas per page. The content is unchanged.*

# P403 on the lattice: the averaged equation for i.i.d. coefficients on ℤ<sup>d</sup> to order 2d, at every ellipticity ratio

29 December 2026. **Verdict: SOLVED-CLAIM** for symmetric i.i.d. coefficients on ℤ<sup>d</sup> (more generally finite-range functions of i.i.d. variables), d ≥ 2, any law, no smallness of 1−λ (Theorems 1-3). The same proof covers media on ℝ<sup>d</sup> whose law is invariant under all translations of ℝ<sup>d</sup> and which are finite-range functions of i.i.d. variables attached to the points of ℤ<sup>d</sup>, for instance of a Poisson process or of a white noise (Theorem 4, Section 10). A second, shorter argument gives the expansion and the homogenized equations, with the same error bounds, for every stationary symmetric medium with finite range of dependence, on ℤ<sup>d</sup> and on ℝ<sup>d</sup> (Theorem 5, Section 11). Non-symmetric coefficients are not covered.

## 0. Setting and results

**Setting.** d ≥ 2, λ ∈ (0,1], q = 1−λ, ρ ∈ {0,1,2,…}. $`(\omega_j)_{j\inℤ^d}`$ are i.i.d. random elements of a measurable space, and
```math
a(x)=\Phi\big((\omega_{x+j})_{|j|_\infty\le\rho}\big),\qquad \lambda I\le\Phi=\Phi^t\le I ,
```
Φ measurable with values in the real d×d matrices. For ρ = 0 the a(x) are i.i.d.: scalar (Bourgain's model), diagonal (independent conductances, a<sub>ii</sub>(x) sitting on the edge {x,x+e<sub>i</sub>}), or full symmetric matrices. Nothing else is assumed on the law; atoms are allowed.

$`(\nabla u)_i(x)=u(x+e_i)-u(x)`$, ∇<sup>\*</sup> is the adjoint, Δ = −∇<sup>\*</sup> ∇. $`\hat g(p)=\sum_xe^{-ip\cdot x}g(x)`$, p ∈ 𝕋 = (−π,π]<sup>d</sup>. $`\xi_i(p)=e^{ip_i}-1`$ is the symbol of ∇<sub>i</sub>, $`\xi^\alpha=\prod\xi_i^{\alpha_i}`$ that of ∇<sup>α</sup>, and $`\mu=|\xi|^2=\sum_i2(1-\cos p_i)`$, so $`\frac4{\pi^2}|p|^2\le\mu(p)\le|p|^2`$ on 𝕋. $`ℋ=\ell^2(ℤ^d;ℂ^d)`$; K is the orthogonal projection of ℋ onto gradient fields, with symbol nn<sup>\*</sup>, n = ξ/|ξ|. For f ∈ ℋ let u be the solution (unique up to a constant) of ∇<sup>\*</sup>(a∇u) = ∇<sup>\*</sup> f with ∇u ∈ Ran K. ⟨x⟩ = 1+|x|. C, c > 0 depend only on (d,λ,ρ) and may change from line to line; C<sub>p</sub> may also depend on p. For a random matrix or vector $`\|Y\|_p=(𝔼|Y|^p)^{1/p}`$. (The letter p is a frequency or such an exponent; the context tells which.) B(x,y) is the matrix kernel of an operator B on ℋ, and B(x) = B(x,0) if B is translation invariant.

**Lemma 0** (known). On L<sup>2</sup>(Ω; ℋ) let P = 𝔼, Q = I−P, b = I−a. The operators $`𝒜=Pb(I-KQb)^{-1}P`$ and ℬ = I−𝒜 on ℋ are self-adjoint and translation invariant with real kernels, λ ≤ ℬ ≤ 1, and for all f ∈ ℋ: 𝔼[a∇u] = ℬ 𝔼∇u and Kℬ 𝔼∇u = Kf. So 𝔼∇u is given by the multiplier $`\widehat{𝔼\nabla u}=\dfrac{\xi\,\xi^*}{\xi^*ℬ(p)\xi}\hat f`$.

**Theorem 1 (expansion at frequency 0).** The symbol ℬ(p) is continuous, and there are real matrices B<sub>α</sub>, |α| ≤ 2d−1, determined by the law of a, with |B<sub>α</sub>| ≤ C and $`\lambda\le B_0=B_0^t\le1`$, such that
```math
\Big|ℬ(p)-\sum_{|\alpha|<2d}B_\alpha\,\xi(p)^\alpha\Big|\le C\,|p|^{2d}\log^{2d+1}\!\big(2+\tfrac1{|p|}\big),\qquad p\in𝕋\setminus\{0\}.
```
Consequently m(p) = ξ<sup>\*</sup> ℬ(p)ξ, which is real and even, satisfies $`m(p)=\sum_{j=1}^dm_{2j}(p)+O\big(|p|^{2d+2}\log^{2d+1}(2+1/|p|)\big)`$ with real homogeneous polynomials m<sub>2j</sub> of degree 2j, m<sub>2</sub>(p) = p·B<sub>0</sub>p.

**Theorem 2 (kernel).** $`|𝒜(x)|\le C\langle x\rangle^{-3d}\log^{4d+11}(2+|x|)`$ for all x ∈ ℤ<sup>d</sup>. Hence the kernel of ℬ is O(|x|<sup>−3d+η</sup>) and $`ℬ(\cdot)\in C^{2d-1,1-\eta}(𝕋)`$ for every η ∈ (0,1).

**Theorem 3 (homogenized equations).** For 0 < ε ≤ 1 let $`\|g\|_\varepsilon^2=\varepsilon^d\sum_{z\in\varepsilonℤ^d}|g(z)|^2`$, let ∇<sub>ε</sub> be ε<sup>−1</sup> times the forward difference on εℤ<sup>d</sup> and $`\Delta_\varepsilon=-\nabla_\varepsilon^*\nabla_\varepsilon`$. For $`f\in\ell^2(\varepsilonℤ^d;ℂ^d)`$ let $`\nabla_\varepsilon^*(a(\cdot/\varepsilon)\nabla_\varepsilon u_\varepsilon)=\nabla_\varepsilon^*f`$, and define v<sub>1</sub>, …, v<sub>2d</sub> (gradients in ℓ<sup>2</sup>) by $`\nabla_\varepsilon^*B_0\nabla_\varepsilon v_1=\nabla_\varepsilon^*f`$ and
```math
\nabla_\varepsilon^*B_0\nabla_\varepsilon v_n=-\sum_{j=1}^{n-1}\sum_{|\alpha|=j}\nabla_\varepsilon^*B_\alpha\nabla_\varepsilon^\alpha\nabla_\varepsilon v_{n-j}\qquad(2\le n\le2d).
```
Then $`\big\|𝔼\nabla_\varepsilon u_\varepsilon-\sum_{n=1}^{2d}\varepsilon^{n-1}\nabla_\varepsilon v_n\big\|_\varepsilon\le C\varepsilon^{2d}\log^{2d+1}(2/\varepsilon)\,\|(1-\Delta_\varepsilon)^df\|_\varepsilon`$. Equivalently, $`U_\varepsilon=\sum_{n=1}^{2d}\varepsilon^{n-1}v_n`$ solves the homogenized equation of order 2d up to a small error: $`\nabla_\varepsilon^*\sum_{|\alpha|<2d}\varepsilon^{|\alpha|}B_\alpha\nabla_\varepsilon^\alpha\nabla_\varepsilon U_\varepsilon=\nabla_\varepsilon^*(f+r_\varepsilon)`$ with $`\|r_\varepsilon\|_\varepsilon\le C\varepsilon^{2d}\|(1-\Delta_\varepsilon)^df\|_\varepsilon`$. If f is the restriction to εℤ<sup>d</sup> of $`F\in H^{2d+t}(ℝ^d)`$, t > d/2 (for instance a Schwartz function), the right side is at most $`C_t\,\varepsilon^{2d}\log^{2d+1}(2/\varepsilon)\|F\|_{H^{2d+t}(ℝ^d)}`$.

Theorem 1 does not use Theorem 2. (Theorem 2 gives a second proof of Theorem 1 with a larger power of the logarithm.) Theorem 4, the analogue on ℝ<sup>d</sup>, is stated in Section 10, and Theorem 5, for all finite-range laws, in Section 11.

**Plan.** Sections 1-3 give, from independence alone, moment bounds with the optimal scaling for the regularised operators at all scales L = 2<sup>k</sup>. Section 4 recalls an identity of Y. Hu, which writes the averaged operator at scale L as a localised operator plus a non-negative remainder ℰ. Section 5 bounds ℰ by L<sup>−2d</sup> log<sup>2</sup>(2L) on all frequencies. Sections 6-7 prove Theorem 1, Section 8 proves Theorem 2 by expanding ℰ to sixth order and counting clusters, Section 9 proves Theorem 3. Section 10 lists the changes for ℝ<sup>d</sup>. Section 11 replaces Sections 2, 3 and 5.2-5.4 by a corridor argument and an iteration over scales, which need no independent variables. So the shortest way to the expansion (for a.e. p) and to Theorem 3 is: Section 1 without 1.5, Lemma 4.1(i),(ii), Lemmas 5.1 and 6.1, the first sentence of the proof of Proposition 5.3, the identity (6.2) with its proof, Section 11 together with Lemma 7.1 and the part of Section 7 from the definition of 𝖳 on, and Section 9. The other parts are needed for the bound of ℰ on all frequencies, hence for the continuity of ℬ, and for Theorems 2 and 4(ii).

## 1. Preliminaries

**1.1 Proof of Lemma 0.** Let 𝒢 = L<sup>2</sup>(Ω; ℋ), P = 𝔼, Q = I−P on 𝒢, b = I−a, 0 ≤ b ≤ q. K commutes with P, Q. G = ∇u ∈ Ran K solves K(aG) = Kf iff G = KbG+Kf, which has a unique solution since ‖Kb‖ ≤ q < 1. Applying Q gives (I−KQb)G = PG, so PbG = 𝒜 PG with
```math
𝒜=Pb(I-KQb)^{-1}P.\qquad(1.1)
```
Applying P: PG = K𝒜PG+Kf, that is KℬPG = Kf, and 𝔼[aG] = ℬPG. $`𝒜=Pb^{1/2}(I-b^{1/2}KQb^{1/2})^{-1}b^{1/2}P`$ is self-adjoint and ≥ 0 because KQ is an orthogonal projection. For g ∈ ℋ put h = (I−KQb)<sup>−1</sup>g. Then h−g = KQbh ∈ Ran KQ, Ph = g, and $`KQah=KQ(g+(h-g))-KQbh=0`$ because Qg = 0. Also P(ah) = g−𝒜g. So $`\langle g,ℬg\rangle=\langle g,ah\rangle=\langle h,ah\rangle\ge\lambda\|h\|^2\ge\lambda\|g\|^2`$. Stationarity gives translation invariance, and all kernels are real. □

**1.2 Regularised operators.** P<sub>t</sub> = e<sup>tΔ</sup> (not to be confused with P) has symbol e<sup>−tμ</sup> and kernel p<sub>t</sub> ≥ 0, ∑p<sub>t</sub> = 1. For k ≥ 0: L<sub>k</sub> = 2<sup>k</sup>, $`S_k=P_{L_k^2/2}`$,
```math
T_k=K(I-S_k^2)=\int_0^{L_k^2}\nabla\nabla^*P_t\,dt,\qquad N_k=T_{k+1}-T_k=\int_{L_k^2}^{4L_k^2}\nabla\nabla^*P_t\,dt ,
```
where ∇∇<sup>\*</sup> has symbol ξξ<sup>\*</sup>. So T<sub>k</sub> has symbol τ<sub>k</sub> nn<sup>\*</sup>, $`\tau_k=1-e^{-L_k^2\mu}`$, and 0 ≤ T<sub>k</sub> ≤ 1. For a field β of real symmetric matrices with 0 ≤ β ≤ q put
```math
R_k[\beta]=(I-T_k\beta)^{-1},\qquad D_k[\beta]=\beta R_k[\beta]=(I-\beta T_k)^{-1}\beta ,
```
so ‖R<sub>k</sub>[β]‖ ≤ 1/λ. For β = b write R<sub>k</sub>, D<sub>k</sub>, and M<sub>k</sub> = 𝔼D<sub>k</sub>, W<sub>k</sub> = D<sub>k</sub>−M<sub>k</sub>. M<sub>k</sub> is translation invariant and self-adjoint. Directly from the definitions,
```math
D_k[\beta]-D_k[\beta']=R_k[\beta]^*(\beta-\beta')R_k[\beta'],\qquad(1.2)
```
```math
R_{k+1}-R_k=R_kN_kD_{k+1},\qquad D_{k+1}-D_k=D_kN_kD_{k+1}.\qquad(1.3)
```
Moreover $`0\le D_k[\beta]\le q(I-qT_k)^{-1}`$: (let q > 0) if β ≥ δ > 0 then $`D_k[\beta]=(\beta^{-1}-T_k)^{-1}`$ and β<sup>−1</sup> ≥ q<sup>−1</sup>; in general replace β by (1−δ)β+δq and let δ → 0. The same bounds hold for M<sub>k</sub>, hence $`n^*M_kn\le q/(1-q\tau_k)`$ and
```math
1-\nu\,n^*M_kn\ge\lambda\qquad\text{for }0\le\nu\le1-\tau_k .\qquad(1.4)
```

**Lemma 1.1.** For every A ≥ 1 and |α| ≤ 2: $`|\nabla^\alpha p_t(x)|\le C_A(1+t)^{-(d+|\alpha|)/2}e^{-A|x|/\sqrt{1+t}}`$, also with some ∇<sub>i</sub> replaced by ∇<sub>i</sub><sup>\*</sup>. Hence $`|T_k(x)|\le C_A\langle x\rangle^{-d}e^{-A|x|/L_k}`$, and $`\int_{L_l^2}^{4L_l^2}\nabla\nabla^*P_{t-s}\,dt`$ with 0 ≤ s ≤ ⅞L<sub>l</sub><sup>2</sup> has a kernel bounded by $`C_AL_l^{-d}e^{-A|x|/L_l}`$.

*Proof.* $`\mathrm{Re}\,\mu(p+i\eta)=\sum2(1-\cos p_j\cosh\eta_j)\ge\mu(p)-C_A|\eta|^2`$ and $`|\xi_j(p+i\eta)|\le C_A(|p|+|\eta|)`$ for |η| ≤ A. Shift the contour in $`p_t(x)=(2\pi)^{-d}\int_{𝕋}e^{ip\cdot x-t\mu}dp`$ by iη, $`\eta=\frac{A}{\sqrt{1+t}}\frac{x}{|x|}`$, and use $`\mu\ge\frac4{\pi^2}|p|^2`$. The other two bounds follow by integration in t (for T<sub>k</sub> use the first bound with 3A: $`e^{-3A|x|/\sqrt{1+t}}\le e^{-A|x|/L_k}e^{-A|x|/\sqrt{1+t}}`$ for t ≤ L<sub>k</sub><sup>2</sup>, and $`\int_0^\infty(1+t)^{-d/2-1}e^{-|x|/\sqrt{1+t}}dt\le C\langle x\rangle^{-d}`$). □

**1.3 Regular operators.** For L ≥ 1, 0 ≤ θ ≤ 1 let Λ(L,θ) be the set of bounded real φ on ℤ<sup>d</sup> with $`|\varphi(x)-\varphi(y)|\le\theta|x-y|/L`$. Call a (possibly random) operator B on ℋ *L-regular* if a.s. ‖B‖ ≤ C and $`\|e^\varphi Be^{-\varphi}-B\|\le C\theta`$ for all θ ≤ θ<sub>0</sub>, φ ∈ Λ(L,θ). Here $`\theta_0=\theta_0(d,\lambda)\in(0,1]`$ is a small constant that is decreased finitely many times in Sections 1 and 5 and is then fixed (Section 6 uses the same notion with a smaller constant θ<sub>1</sub>(d,λ,ρ)). Then:

- (a) Sums, products, adjoints and expectations of L-regular operators are L-regular; multiplication operators bounded by 1 are L-regular; if B is L-regular and ‖B<sup>−1</sup>‖ ≤ C, then B<sup>−1</sup> is L-regular (Neumann series, after decreasing θ<sub>0</sub>). L-regular implies L′-regular for L′ ≥ L.
- (b) If B is L-regular then $`|B(x,y)|\le Ce^{-\theta_0|x-y|/L}`$, more generally $`\|1_EB1_F\|\le Ce^{-\theta_0\,\mathrm{dist}(E,F)/L}`$. Take $`\varphi=\theta_0\min(\mathrm{dist}(\cdot,F),\mathrm{dist}(E,F))/L`$.
- (c) If 0 ≤ θ ≤ θ<sub>0</sub> then $`\|e^{\pm\theta|\cdot-z|/L}Bg\|\le C\|e^{\pm\theta|\cdot-z|/L}g\|`$ whenever the right side is finite (truncate the weight, then pass to the limit).
- (d) If B is deterministic, translation invariant and L-regular, its symbol extends holomorphically to |Im p| < θ<sub>0</sub>/L and is bounded by C there: by (b) the kernel e<sup>η·x</sup> B(x) is summable for |η| < θ<sub>0</sub>/L, and truncating η·x at height ±m and letting m → ∞ in the quadratic form on finitely supported functions shows that it defines an operator of norm ≤ C.
- (e) A kernel bounded by $`L^{-d}e^{-2|x-y|/L}`$ defines an L-regular operator (Young).

By Lemma 1.1, $`|e^s-1|\le|s|e^{|s|}`$ and Young, T<sub>k</sub> is L<sub>k</sub>-regular: the ℓ<sup>1</sup> norm of $`\theta\frac{|x|}{L_k}\langle x\rangle^{-d}e^{-|x|/L_k}`$ is ≤ Cθ. By (a), R<sub>k</sub>[β], D<sub>k</sub>[β] (uniformly in β), M<sub>k</sub>, W<sub>k</sub> are L<sub>k</sub>-regular. Finally (I + T<sub>k</sub> M<sub>k</sub>)<sup>−1</sup> has symbol $`I-\tau_knn^*M_k/(1+\tau_kn^*M_kn)`$, of norm $`\le1+\|M_k\|\le1+q/\lambda=1/\lambda`$, so it is L<sub>k</sub>-regular too.

**Lemma 1.2 (power weights).** For z ∈ ℤ<sup>d</sup>, m ≥ 1, 0 < γ ≤ ¼ let $`w(y)=\min(\langle y-z\rangle,m)^{-\gamma}`$. Then $`\|we^\varphi T_ke^{-\varphi}w^{-1}-T_k\|\le C(\gamma+\theta)`$ for φ ∈ Λ(L<sub>k</sub>,θ), θ ≤ 1, with C = C(d).

*Proof.* The part from e<sup>φ(x)−φ(y)</sup>−1 was treated above. By Lemma 1.1 the rest is bounded by the kernel $`\kappa(x,y)=C|r^\gamma-1|\langle x-y\rangle^{-d}`$, $`r=\frac{\min(\langle y-z\rangle,m)}{\min(\langle x-z\rangle,m)}`$. Put a<sub>x</sub> = ⟨x−z⟩, a<sub>y</sub> = ⟨y−z⟩, D = |x−y|. As r lies between 1 and a<sub>y</sub>/a<sub>x</sub>, $`|r^\gamma-1|\le\gamma|\log\frac{a_y}{a_x}|\max(\frac{a_x}{a_y},\frac{a_y}{a_x})^\gamma`$.
If D ≤ a<sub>x</sub>/2, then $`a_y\in[\frac12a_x,\frac32a_x]`$ and $`\kappa\le C\gamma\frac D{a_x}\langle D\rangle^{-d}`$, with row and column sums ≤ Cγ.
If D > a<sub>x</sub>/2, then D is comparable to 𝖬 = max(a<sub>x</sub>,a<sub>y</sub>) and, with 𝗆 = min(a<sub>x</sub>,a<sub>y</sub>), $`\kappa\le C\gamma𝖬^{-d}(𝖬/𝗆)^{1/2}`$. Schur's test with the weight a<sub>y</sub><sup>−d/2</sup> gives
```math
\sum_y𝖬^{-d+\frac12}𝗆^{-\frac12}a_y^{-\frac d2}\le a_x^{-d+\frac12}\sum_{a_y\le a_x}a_y^{-\frac{d+1}2}+a_x^{-\frac12}\sum_{a_y>a_x}a_y^{-\frac{3d}2+\frac12}\le Ca_x^{-\frac d2},
```
where both sums use d > 1. The bound is symmetric in x, y. □

Fix $`\gamma=\gamma(d,\lambda)\in(0,\frac14]`$ and decrease θ<sub>0</sub> so that C(d)(γ+θ<sub>0</sub>) ≤ λ/2. Then $`\|we^\varphi T_k\beta e^{-\varphi}w^{-1}\|\le(1-\lambda)(1+\lambda/2)\le1-\lambda/2`$, so $`\|we^\varphi R_k[\beta]e^{-\varphi}w^{-1}\|\le2/\lambda`$ for φ ∈ Λ(L<sub>k</sub>,θ<sub>0</sub>).

**Corollary 1.3.** Let $`|g(y)|\le L_k^{-d}e^{-2\theta_0|y-x|/L_k}`$ for all y. Then for every β as above and every z
```math
|(R_k[\beta]g)(z)|\le CL_k^{-\frac d2-\gamma}e^{-\theta_0|z-x|/L_k},\qquad \|e^{\theta_0|\cdot-x|/L_k}R_k[\beta]g\|\le CL_k^{-\frac d2}.
```

*Proof.* Take $`\varphi=\theta_0\min(|\cdot-x|,m')/L_k`$. Since w(z) = 1, $`e^{\varphi(z)}|(R_k[\beta]g)(z)|\le\frac2\lambda\|we^\varphi g\|`$. Let m, m′ → ∞ and use $`\sum_y\langle y-z\rangle^{-2\gamma}e^{-2\theta_0|y-x|/L}\le CL^{d-2\gamma}`$ (split at |y−z| = L; 2γ < d). The second bound is (c). □

**1.4 Moments and covariances.** Let Y be a bounded measurable function of independent variables (ω<sub>j</sub>) (they need not be identically distributed here), and Y<sup>(j)</sup> its value after replacing ω<sub>j</sub> by an independent copy.

**Lemma 1.4.** For p = 2<sup>r</sup>, r ≥ 1: (i) $`\|Y-𝔼Y\|_p^2\le C_p\sum_j\|Y-Y^{(j)}\|_p^2`$. (ii) If $`\sum_j|Y-Y^{(j)}|^2\le v`$ a.s. with a constant v, then $`\|Y-𝔼Y\|_p^2\le C_pv`$. (iii) For F, G ∈ L<sup>2</sup>: $`|\mathrm{Cov}(F,G)|\le\sum_j\|F-F^{(j)}\|_2\|G-G^{(j)}\|_2`$.

*Proof.* Enumerate the sites and let $`\delta_nF=𝔼[F|\omega_1..\omega_n]-𝔼[F|\omega_1..\omega_{n-1}]`$. Then $`\mathrm{Cov}(F,G)=\sum_n𝔼[\delta_nF\,\overline{\delta_nG}]`$ and $`\|\delta_nF\|_2^2\le\|F-𝔼_nF\|_2^2=\frac12\|F-F^{(n)}\|_2^2`$, where 𝔼<sub>n</sub> integrates out ω<sub>n</sub> only ($`\delta_nF=𝔼[F-𝔼_nF|\omega_1..\omega_n]`$). This is (iii), and $`\mathrm{Var}\,F\le\frac12\sum_j\|F-F^{(j)}\|_2^2`$, which is the case p = 2 of (i),(ii). Let Y be real (otherwise treat real and imaginary parts), Y<sub>0</sub> = Y−𝔼Y, p = 2h, h = 2<sup>r−1</sup>. By $`|s^h-t^h|^2\le h^2|s-t|^2(s^{2h-2}+t^{2h-2})`$ and the exchangeability of ω<sub>j</sub> and its copy,
```math
𝔼Y_0^{2h}=(𝔼Y_0^h)^2+\mathrm{Var}(Y_0^h)\le\|Y_0\|_h^{2h}+h^2\sum_j𝔼\big[|Y-Y^{(j)}|^2Y_0^{2h-2}\big]
```
(for h = 1 the first term is absent). The last sum is at most $`\sum_j\|Y-Y^{(j)}\|_{2h}^2\,\|Y_0\|_{2h}^{2h-2}`$ by Hölder, and at most $`v\|Y_0\|_{2h}^{2h-2}`$ in case (ii). Induction on r and Young's inequality conclude. □

**1.5 Resampling.** Let b<sup>(j)</sup> be b with ω<sub>j</sub> resampled, and $`R_k^{(j)}=R_k[b^{(j)}]`$, $`D_k^{(j)}=D_k[b^{(j)}]`$. b−b<sup>(j)</sup> is bounded by 1 and supported in $`𝒱_j=\{z:|z-j|_\infty\le\rho\}`$. By (1.2), for g, h ∈ ℋ with g real,
```math
\langle g,D_kh\rangle-\langle g,D_k^{(j)}h\rangle=\sum_{z\in𝒱_j}(R_kg)(z)\cdot(b-b^{(j)})(z)\,(R_k^{(j)}h)(z).\qquad(1.5)
```

## 2. Fluctuations at scale L<sub>l</sub> are small

Put θ<sub>2</sub> = θ<sub>0</sub>/4 and $`|g|_{k,z}=L_k^{-d/2}\|e^{-\theta_2|\cdot-z|/L_k}g\|`$. By 1.3(c), L<sub>k</sub>-regular operators are bounded on |·|<sub>k,z</sub>, uniformly in k, z. Moreover
```math
|P_tg|_{j,z}\le C|g|_{j,z}\ \ (0\le t\le4L_j^2),\qquad |P_tg|_{i,z}\le C|g|_{j,z}\ \ (i< j,\ \tfrac18L_j^2\le t\le4L_j^2).\qquad(2.1)
```
The first bound is Lemma 1.1 and Young. For the second, $`|P_tg(x)|^2\le\sum_yp_t(x-y)|g(y)|^2`$, $`p_t(x-y)\le CL_j^{-d}e^{-2\theta_2|x-y|/L_j}\le CL_j^{-d}e^{-2\theta_2|y-z|/L_j}e^{\theta_2|x-z|/L_i}`$ (as 2/L<sub>j</sub> ≤ 1/L<sub>i</sub>), and $`\sum_xe^{-\theta_2|x-z|/L_i}\le CL_i^d`$.

**Lemma 2.1.** Let $`V_l=P_{L_l^2/4}W_{l+1}P_{L_l^2/4}`$, l ≥ 0. Then $`\|V_l(x,y)\|_p\le C_pL_l^{-d-\gamma}e^{-2\theta_2|x-y|/L_l}`$ for all p < ∞.

*Proof.* An entry of V<sub>l</sub>(x,y) is Y−𝔼Y, $`Y=\langle s_x,D_{l+1}s_y\rangle`$, where $`s_x=P_{L_l^2/4}\delta_xe`$ and similarly s<sub>y</sub>, with unit vectors e, e′. Up to a constant, s<sub>x</sub> and s<sub>y</sub> satisfy the hypothesis of Corollary 1.3 at scale L<sub>l+1</sub> (centres x and y). By (1.5), the pointwise bound of Corollary 1.3 for $`R^{(j)}_{l+1}s_y`$ and its ℓ<sup>2</sup> bound for R<sub>l+1</sub> s<sub>x</sub>,
```math
\sum_j|Y-Y^{(j)}|^2\le CL_l^{-d-2\gamma}\sum_z|(R_{l+1}s_x)(z)|^2e^{-2\theta_0|z-y|/L_{l+1}}\le CL_l^{-2d-2\gamma}e^{-2\theta_0|x-y|/L_{l+1}}
```
almost surely. Lemma 1.4(ii) gives the claim, since $`\theta_0/L_{l+1}=2\theta_2/L_l`$. □

**Lemma 2.2.** Let $`𝒳_l(z)=\sup_{x,y}L_l^{d+\gamma/2}|V_l(x,y)|e^{\theta_2|x-y|/L_l}e^{-\theta_2|x-z|/(4L_l)}`$ and $`\Xi_l=𝔼[W_lN_lW_{l+1}]`$.
(i) $`ℙ(𝒳_l(z)>1)\le C_mL_l^{-m}`$ for every m.
(ii) If 𝒳<sub>l</sub>(z) ≤ 1, then $`|V_lg|_{l,z}\le CL_l^{-\gamma/2}|g|_{l+1,z}`$ for all g ∈ ℋ.
(iii) $`|\Xi_lP_{L_l^2/4}g|_{l,z}\le CL_l^{-\gamma}|g|_{l,z}`$ for all g ∈ ℋ.

*Proof.* (i) By Lemma 2.1 the probability is at most $`\sum_{x,y}𝔼[(\cdots)^p]\le C_pL_l^{-p\gamma/2}L_l^{2d}`$; take p large. (ii) By Cauchy-Schwarz, $`|V_lg(x)|^2\le CL_l^{-2d-\gamma}e^{\theta_2|x-z|/(2L_l)}L_l^d\sum_ye^{-\theta_2|x-y|/L_l}|g(y)|^2`$. Multiply by $`L_l^{-d}e^{-2\theta_2|x-z|/L_l}`$, sum over x, and use $`e^{-\frac32\theta_2|x-z|/L_l}e^{-\theta_2|x-y|/L_l}\le e^{-\theta_2|y-z|/L_l}e^{-\frac12\theta_2|x-z|/L_l}`$ and $`\theta_2/L_l=2\theta_2/L_{l+1}`$. (iii) $`N_l=N_l^\#P_{L_l^2/4}`$ with $`N_l^\#=\int_{L_l^2}^{4L_l^2}\nabla\nabla^*P_{t-L_l^2/4}dt`$, which is L<sub>l</sub>-regular by Lemma 1.1 and 1.3(e). So $`\Xi_lP_{L_l^2/4}g=𝔼[W_lN_l^\#V_lg]`$ and $`|\Xi_lP_{L_l^2/4}g|_{l,z}\le C(𝔼|V_lg|_{l,z}^2)^{1/2}`$. By Lemma 2.1 and Minkowski $`\|(V_lg)(x)\|_2\le CL_l^{-d-\gamma}\sum_ye^{-2\theta_2|x-y|/L_l}|g(y)|`$, and Young's inequality with the weight concludes. □

## 3. Quenched regularity and annealed kernel bounds

**Proposition 3.1.** There are random variables r<sub>\*</sub>(z) ≥ 1, z ∈ ℤ<sup>d</sup>, with $`\sup_z𝔼r_*(z)^p\le C_p`$ for all p < ∞, such that almost surely, for all k ≥ 0, z ∈ ℤ<sup>d</sup>, σ ∈ [1/32,4] and g ∈ ℋ (g may depend on ω),
```math
|(R_kP_{\sigma L_k^2}g)(z)|\le C\,r_*(z)^{d/2}\,|g|_{k,z}.\qquad(3.1)
```

*Proof.* *Step 1 (identities).* Taking expectations in (1.3), $`M_{i+1}=M_i+M_iN_iM_{i+1}+\Xi_i`$. Fix k, g, let h<sub>k</sub> = S<sub>k</sub> g and $`h_i=(I+N_iD_{i+1})h_{i+1}`$ for i < k. Since $`(I-T_ib)R_{i+1}=I+N_iD_{i+1}`$, we have $`R_ih_i=R_{i+1}h_{i+1}`$, so $`R_ih_i=R_kS_kg`$ for all i ≤ k. Let $`f_i=(I+T_iM_i)h_i`$. Then
```math
f_i-f_{i+1}=(I+T_iM_i)N_iW_{i+1}h_{i+1}-T_i\Xi_ih_{i+1}.\qquad(3.2)
```
Indeed the left side is $`(I+T_iM_i)N_iW_{i+1}h_{i+1}+[T_iM_i+N_iM_{i+1}+T_iM_iN_iM_{i+1}-T_{i+1}M_{i+1}]h_{i+1}`$, and the bracket is $`T_i(M_{i+1}-\Xi_i)+N_iM_{i+1}-T_{i+1}M_{i+1}=-T_i\Xi_i`$.

On the lattice μ ≤ 4d, so S<sub>i</sub><sup>−1</sup> is a bounded operator; it commutes with all translation-invariant operators. Let $`g_i=S_i^{-1}h_i`$, $`F_i=S_i^{-1}f_i=(I+T_iM_i)g_i`$, $`A_i=|F_i|_{i,z}`$. As $`(I+T_iM_i)^{\pm1}`$ are L<sub>i</sub>-regular, $`C^{-1}|g_i|_{i,z}\le A_i\le C|g_i|_{i,z}`$. Note g<sub>k</sub> = g.

*Step 2 (one scale).* We have $`S_l^{-1}N_l=N_l^\flat P_{L_l^2/4}`$ with $`N_l^\flat=\int_{L_l^2}^{4L_l^2}\nabla\nabla^*P_{t-3L_l^2/4}dt`$, which is L<sub>l</sub>-regular, and $`S_{l+1}=P_{2L_l^2}`$, $`S_l^{-1}S_{l+1}=P_{3L_l^2/2}`$. So (3.2) gives
```math
S_l^{-1}(f_l-f_{l+1})=(I+T_lM_l)N_l^\flat\,V_l\,P_{7L_l^2/4}\,g_{l+1}-T_l\,\Xi_lP_{L_l^2/4}\,P_{5L_l^2/4}\,g_{l+1}.
```
If 𝒳<sub>l</sub>(z) ≤ 1, Lemma 2.2 and (2.1) (note $`\frac54L_l^2=\frac5{16}L_{l+1}^2`$) give $`|S_l^{-1}(f_l-f_{l+1})|_{l,z}\le CL_l^{-\gamma/2}|g_{l+1}|_{l+1,z}\le CL_l^{-\gamma/2}A_{l+1}`$.

*Step 3 (all scales).* $`F_i=S_i^{-1}S_kF_k+\sum_{l=i}^{k-1}S_i^{-1}S_l\,[S_l^{-1}(f_l-f_{l+1})]`$, and $`S_i^{-1}S_l=P_{(L_l^2-L_i^2)/2}`$ with $`(L_l^2-L_i^2)/2\in[\frac38L_l^2,\frac12L_l^2]`$ for l > i. By (2.1), if 𝒳<sub>l</sub>(z) ≤ 1 for i ≤ l < k, then
```math
A_i\le C_0A_k+C_0\sum_{l=i}^{k-1}L_l^{-\gamma/2}A_{l+1},\qquad C_0=C_0(d,\lambda,\rho)\ge1.\qquad(3.3)
```
Fix i<sub>\*</sub> with $`C_0\sum_{l\ge i_*}L_l^{-\gamma/2}\le\frac12`$, let $`i_0(z)=\min\{i\ge i_*:𝒳_l(z)\le1\ \forall l\ge i\}`$ and $`r_*(z)=2^{i_0(z)}`$. By Lemma 2.2(i), $`ℙ(i_0(z)>i)\le C_mL_i^{-m}`$ for i ≥ i<sub>\*</sub> and all m, so i<sub>0</sub> < ∞ a.s. and all moments of r<sub>\*</sub> are bounded.
All A<sub>i</sub> are finite, because S<sub>i</sub><sup>−1</sup> is bounded (its norm is not used otherwise). If k ≥ i<sub>0</sub> = i<sub>0</sub>(z), (3.3) gives $`\max_{i_0\le i\le k}A_i\le C_0A_k+\frac12\max_{i_0\le i\le k}A_i`$, hence $`A_{i_0}\le2C_0A_k`$ and
```math
|(R_kS_kg)(z)|=|(R_{i_0}h_{i_0})(z)|\le L_{i_0}^{d/2}|R_{i_0}S_{i_0}g_{i_0}|_{i_0,z}\le CL_{i_0}^{d/2}A_{i_0}\le Cr_*(z)^{d/2}|g|_{k,z}.
```
If k < i<sub>0</sub>, then directly $`|(R_kS_kg)(z)|\le L_k^{d/2}|R_kS_kg|_{k,z}\le Cr_*(z)^{d/2}|g|_{k,z}`$. This is (3.1) for σ = ½.

*Step 4 (other σ).* As $`P_{\sigma L_k^2}=P_{L_k^2/32}P_{(\sigma-1/32)L_k^2}`$, (2.1) reduces to σ = 1/32. For k ≤ 1 use $`|(R_kh)(z)|\le L_k^{d/2}|R_kh|_{k,z}`$. For k ≥ 2, $`P_{L_k^2/32}=S_{k-2}`$ and $`R_k=R_{k-2}(I+(T_k-T_{k-2})D_k)`$, so $`R_kS_{k-2}g=R_{k-2}S_{k-2}\tilde g`$, $`\tilde g=g+[S_{k-2}^{-1}(T_k-T_{k-2})]D_kS_{k-2}g`$. The bracket is $`\int_{L_{k-2}^2}^{L_k^2}\nabla\nabla^*P_{t-L_{k-2}^2/2}dt`$, which is L<sub>k</sub>-regular, so $`|\tilde g|_{k-2,z}\le C|\tilde g|_{k,z}\le C|g|_{k,z}`$. Apply the case σ = ½ at scale k−2. □

**Corollary 3.2.** Let $`\kappa_k(x)=\langle x\rangle^{-d}e^{-c_1|x|/L_k}`$ with a small c<sub>1</sub> = c<sub>1</sub>(d,λ) > 0; so $`\sum_x\kappa_k(x)\le C\log(2L_k)`$. For all k ≥ 0 and p < ∞:
(a) $`\|R_k(z,x)\|_p+\|D_k(z,x)\|_p+\|W_k(z,x)\|_p\le C_p\kappa_k(z-x)`$;
(b) $`\|(D_k-D_k^{(j)})(z,x)\|_p\le C_p\kappa_k(z-j)\kappa_k(x-j)`$;
(c) $`Z_k:=P_{L_k^2/8}W_kP_{L_k^2/8}`$ satisfies $`\|Z_k(x,y)\|_p\le C_pL_k^{-3d/2}e^{-c_1|x-y|/L_k}`$.

*Proof.* (a) We show that a.s. $`|R_k(z,x)|\le Cr_*(z)^{d/2}r_*(x)^{d/2}\kappa_k(z-x)`$; (a) follows by Hölder. By (1.3), $`R_k=R_0+\sum_{i<k}R_iN_iD_{i+1}`$, and $`|R_0(z,x)|\le Ce^{-\theta_0|z-x|}`$ by 1.3(b). For i < k write $`N_i=P_{L_i^2/4}P_{L_i^2/4}n_i`$, $`n_i=\int_{L_i^2}^{4L_i^2}\nabla\nabla^*P_{t-L_i^2/2}dt`$, $`|n_i(x)|\le CL_i^{-d}e^{-2|x|/L_i}`$, and let $`𝗀=P_{L_i^2/4}n_iD_{i+1}\delta_xe`$. As D<sub>i+1</sub> is self-adjoint with real kernel, $`e'\cdot𝗀(y)=e\cdot(D_{i+1}P_{L_{i+1}^2/16}\,n_i\delta_ye')(x)`$, so (3.1) at scale i+1 gives
```math
|𝗀(y)|\le Cr_*(x)^{d/2}\max_{e'}|n_i\delta_ye'|_{i+1,x}\le Cr_*(x)^{d/2}L_i^{-d}e^{-\theta_2|x-y|/L_{i+1}} .
```
By (3.1) at scale i, $`|(R_iN_iD_{i+1}\delta_xe)(z)|=|(R_iP_{L_i^2/4}𝗀)(z)|\le Cr_*(z)^{d/2}|𝗀|_{i,z}\le Cr_*(z)^{d/2}r_*(x)^{d/2}L_i^{-d}e^{-\theta_2|x-z|/(2L_i)}`$. Sum over i < k.
(b) By (1.2), $`(D_k-D_k^{(j)})(z,x)=\sum_{w\in𝒱_j}R_k(w,z)^t(b-b^{(j)})(w)R_k^{(j)}(w,x)`$. R<sub>k</sub><sup>(j)</sup> has the law of R<sub>k</sub>. Use (a) and Hölder.
(c) An entry of Z<sub>k</sub>(x,y) is Y−𝔼Y, $`Y=\langle s_x,D_ks_y\rangle`$, $`s_x=P_{L_k^2/16}(P_{L_k^2/16}\delta_xe)`$. By (3.1), $`|(R_ks_x)(w)|\le Cr_*(w)^{d/2}L_k^{-d}e^{-\theta_2|x-w|/L_k}`$, and likewise for R<sub>k</sub><sup>(j)</sup> s<sub>y</sub>. By (1.5) and Hölder $`\|Y-Y^{(j)}\|_p\le C_pL_k^{-2d}e^{-\theta_2(|x-j|+|y-j|)/L_k}`$, and Lemma 1.4(i) gives $`\|Y-𝔼Y\|_p^2\le C_pL_k^{-4d}\cdot L_k^de^{-\theta_2|x-y|/L_k}`$. □

## 4. Hu's identity and its sixth-order version

Fix k and omit it: L, S, T, D, M, W. On 𝒢 let X = KSQ, so X = X<sup>\*</sup>, X<sup>2</sup> = KS<sup>2</sup>Q and
```math
KQ=T-TP+X^2 .
```
With τ = 1−s<sup>2</sup> (s the symbol of S), $`0\le D\le q(I-qT)^{-1}`$ gives 0 ≤ XDX ≤ q, because $`\frac{qs^2}{1-q\tau}\le q`$; the same holds for XMX. So 𝖱 = (I−XDX)<sup>−1</sup> and $`𝖱_0=(I-XMX)^{-1}`$ lie between 1 and 1/λ. Let H be the deterministic translation-invariant operator with symbol $`\frac{s^2\,nn^*}{1-s^2n^*Mn}`$. By (1.4) 0 ≤ H ≤ 1/λ, and X𝖱<sub>0</sub>X = QH. Define on ℋ
```math
𝒞=P(D+DX𝖱XD)P,\qquad \tilde{𝒞}=M+𝔼[WHW]+𝔼[WHWHW],\qquad ℰ=𝒞-\tilde{𝒞}.
```

**Lemma 4.1.** (i) 0 ≤ 𝒞 ≤ C and 𝒜 = 𝒞(I−T𝒜).
(ii) ℰ = Y<sup>\*</sup> 𝖱Y ≥ 0, where Y = XWQHWP.
(iii) $`ℰ=𝒯_4+𝒯_5+Y_3^*𝖱Y_3`$, where $`Y_3=XWQHWQHWP`$,
$`𝒯_4=𝔼[WHWHWHW]-𝔼[WHW]H\,𝔼[WHW]`$,
$`𝒯_5=𝔼[WHWHWHWHW]-𝔼[WHW]H\,𝔼[WHWHW]-𝔼[WHWHW]H\,𝔼[WHW]`$.

*Proof.* (i) Let Φ = b(I−KQb)<sup>−1</sup> and $`\Phi_0=D(I-X^2D)^{-1}=D+DX𝖱XD`$. Since KQ = T+(X<sup>2</sup>−TP), $`\Phi=D(I-(X^2-TP)D)^{-1}=\Phi_0-\Phi_0TP\Phi`$. Compress with P, which commutes with T, and use (1.1).
(ii) 𝔼W = 0 means PWP = 0, and PDP = MP, PDX = PWX, XDP = XWP. So 𝒞 = M+PWX𝖱XWP. With 𝖵 = XWX we have $`𝖱=(𝖱_0^{-1}-𝖵)^{-1}=𝖱_0+𝖱_0𝖵𝖱_0+(𝖱_0𝖵)𝖱(𝖵𝖱_0)`$. Insert this and use X𝖱<sub>0</sub>X = QH, PWQ = PW, QHWP = HWP: the first two terms give 𝔼[WHW] and 𝔼[WHWHW], and $`𝖵𝖱_0XWP=XWQHWP=Y`$.
(iii) Use instead $`𝖱=\sum_{n=0}^3𝖱_0(𝖵𝖱_0)^n+(𝖱_0𝖵)^2𝖱(𝖵𝖱_0)^2`$. The new terms are PWHWQHWHWP and $`PWHWQHWQHWHWP`$; write Q = I−P and use PWP = 0. Finally $`(𝖵𝖱_0)^2XWP=Y_3`$. □

(i), (ii) are due to Hu, who works on ℝ<sup>d</sup> with $`S=(1-L^2\Delta)^{-m}`$; (iii) is new.

## 5. The remainder on all frequencies

**Lemma 5.1.** For 0 ≤ σ ≤ 1 and all k: $`|(S_k^{-\sigma}H_k)(x)|\le CL_k^{-d}(1+|x|/L_k)^{-d}`$.

*Proof.* For l ≥ k, $`N_{k,l}=T_l-T_k`$ has symbol νnn<sup>\*</sup>, $`0\le\nu=\tau_l-\tau_k\le1-\tau_k`$. By (1.4), $`J_{k,l}=(I-M_kN_{k,l})^{-1}`$, with symbol $`I+\nu M_knn^*/(1-\nu n^*M_kn)`$, has norm ≤ C; since M<sub>k</sub>, N<sub>k,l</sub> are L<sub>l</sub>-regular, so is J<sub>k,l</sub> (here θ<sub>0</sub> is decreased for the last time). $`H_{k,l}=N_{k,l}J_{k,l}`$ has symbol $`\nu nn^*/(1-\nu n^*M_kn)`$, which converges boundedly a.e. to that of H<sub>k</sub> as l → ∞; so $`(S_k^{-\sigma}H_{k,l})(x)\to(S_k^{-\sigma}H_k)(x)`$. Moreover H<sub>k,k</sub> = 0 and, since $`N(I-MN)^{-1}=(I-NM)^{-1}N`$,
```math
H_{k,l+1}-H_{k,l}=J_{k,l}^*N_lJ_{k,l+1}.
```
Write $`S_k^{-\sigma}N_l=P_{L_l^2/8}B_lP_{L_l^2/8}`$, $`B_l=\int_{L_l^2}^{4L_l^2}\nabla\nabla^*P_{t-\sigma L_k^2/2-L_l^2/4}dt`$, which is L<sub>l</sub>-regular by Lemma 1.1. Then
```math
e\cdot(S_k^{-\sigma}(H_{k,l+1}-H_{k,l}))(x)e'=\langle J_{k,l}P_{L_l^2/8}\delta_xe,\;B_lJ_{k,l+1}P_{L_l^2/8}\delta_0e'\rangle .
```
By 1.3(c) at scale L<sub>l+1</sub>, the first factor weighted with $`e^{-\theta_0|\cdot|/L_{l+1}}`$ has norm $`\le CL_l^{-d/2}e^{-\theta_0|x|/L_{l+1}}`$, the second weighted with $`e^{\theta_0|\cdot|/L_{l+1}}`$ has norm ≤ CL<sub>l</sub><sup>−d/2</sup>. Sum $`CL_l^{-d}e^{-\theta_0|x|/L_{l+1}}`$ over l ≥ k. □

Let $`Z=Z_k=S^{1/4}WS^{1/4}`$ (Corollary 3.2(c); $`S^{1/4}=P_{L^2/8}`$) and H′ = S<sup>−1/2</sup> H. For deterministic g ∈ ℋ let $`𝖺=S^{-1/4}HWg\in𝒢`$; 𝔼𝖺 = 0.

**Lemma 5.2.** For p = 2<sup>r</sup>, r ≥ 1: $`\|𝖺(w)\|_p^2\le C_pL^{-2d}\sum_z(1+|z-w|/L)^{-2d}\,\|(R_kg)(z)\|_{2p}^2`$.

*Proof.* $`e\cdot𝖺(w)=Y_w-𝔼Y_w`$ with $`Y_w=\langle P_{L^2/8}G_w,Dg\rangle`$, G<sub>w</sub> = H′δ<sub>w</sub> e. By Lemma 5.1, $`|G_w|_{k,z}\le CL^{-d}(1+|z-w|/L)^{-d}`$, so by (3.1) $`\|(R_kP_{L^2/8}G_w)(z)\|_{2p}\le C_pL^{-d}(1+|z-w|/L)^{-d}`$. (R<sub>k</sub><sup>(j)</sup> g)(z) has the law of (R<sub>k</sub> g)(z). Use (1.5), Hölder and Lemma 1.4(i). □

**Proposition 5.3.** (i) $`0\leℰ_k\le CL_k^{-2d}\log^2(2L_k)`$ on ℋ. (ii) $`|ℰ_k(p)|\le CL_k^{-2d}`$ for a.e. |p| ≤ 1/L<sub>k</sub>.

*Proof.* As Q𝖺 = 𝖺, $`Yg=XWQHWg=KQS^{3/4}Z𝖺`$, so ‖Yg‖<sub>𝒢</sub> ≤ ‖Z𝖺‖<sub>𝒢</sub>. By Corollary 3.2(c), Minkowski and Cauchy-Schwarz, $`\|(Z𝖺)(x)\|_2\le CL^{-3d/2}\sum_we^{-c_1|x-w|/L}\|𝖺(w)\|_4`$. Young's inequality and Lemma 5.2 give
```math
\langle g,ℰ_kg\rangle\le\lambda^{-1}\|Yg\|_{𝒢}^2\le CL^{-d}\sum_w\|𝖺(w)\|_4^2\le CL^{-2d}\sum_z\|(R_kg)(z)\|_8^2 .\qquad(5.1)
```
(i) By Corollary 3.2(a), $`\|(R_kg)(z)\|_8\le C(\kappa_k*|g|)(z)`$, and $`\|\kappa_k\|_{\ell^1}\le C\log(2L)`$. (ii) If ĝ is supported in |p| ≤ 1/L, then $`g=P_{L^2/8}\tilde g`$ with $`\|\tilde g\|\le e^{1/8}\|g\|`$. By (3.1), $`\|(R_kg)(z)\|_8\le C|\tilde g|_{k,z}`$, and $`\sum_z|\tilde g|_{k,z}^2\le C\|\tilde g\|^2`$. So $`\langle g,ℰ_kg\rangle\le CL^{-2d}\|g\|^2`$ for all such g. □

**Lemma 5.4.** $`\|Y_3\delta_xe\|_{𝒢}\le CL_k^{-3d/2}`$ for all x and unit vectors e.

*Proof.* Take g = δ<sub>x</sub> e. By Corollary 3.2(a) and Lemma 5.2, $`\|𝖺(w)\|_p\le C_pL^{-d}(1+|w-x|/L)^{-d}`$ for all p (use $`1+|w-x|/L\le(1+|z-w|/L)(1+|z-x|/L)`$, the exponential factor in κ<sub>k</sub>(z−x), and $`\sum_z\langle z-x\rangle^{-2d}<\infty`$). Since QHWg = S<sup>1/4</sup> 𝖺 and $`H=S^{1/4}H'S^{1/4}`$, $`Y_3g=KQS^{3/4}Z\,H'\,QZ𝖺`$. By Corollary 3.2(c) and Hölder, $`\|(QZ𝖺)(y)\|_p\le C_pL^{-3d/2}(1+|y-x|/L)^{-d}`$. By Lemma 5.1 and Minkowski, 𝖺′ = H′QZ𝖺 satisfies $`\|𝖺'(w)\|_p\le C_pL^{-3d/2}(1+|w-x|/L)^{-d}\log(2+|w-x|/L)`$. Applying Corollary 3.2(c) again, $`\|(Z𝖺')(y)\|_2\le CL^{-2d}(1+|y-x|/L)^{-d}\log(2+|y-x|/L)`$, whose ℓ<sup>2</sup> norm in y is ≤ CL<sup>−2d+d/2</sup>. □

## 6. Localised approximants

**Lemma 6.1.** There is $`\theta_1=\theta_1(d,\lambda,\rho)\in(0,\theta_0]`$ such that $`\tilde{𝒞}_k`$ is L<sub>k</sub>-regular with θ<sub>1</sub> in place of θ<sub>0</sub>, uniformly in k.

*Proof.* For V ⊂ ℤ<sup>d</sup> let D<sub>V</sub> = D[1<sub>V</sub> b], W<sub>V</sub> = D<sub>V</sub>−𝔼D<sub>V</sub>. Then $`D_V=1_VD_V1_V`$ depends only on ω<sub>j</sub>, $`\mathrm{dist}(j,V)\le\sqrt d\rho`$. Let $`E_s=\{y:\mathrm{dist}(y,E)\le s\}`$. By (1.2), $`D-D_V=R_k^*(1_{V^c}b)R_k[1_Vb]`$, and R<sub>k</sub><sup>\*</sup> is L-regular, so by 1.3(b)
```math
\|1_E(W-W_V)\|+\|(W-W_V)1_E\|\le Ce^{-\theta_0s/L}\quad\text{a.s., if }V\supset E_s .\qquad(6.1)
```
Let $`r=\mathrm{dist}(E,F)\ge r_0:=20(\sqrt d\rho+1)`$. We claim $`\|1_E\tilde{𝒞}1_F\|\le Ce^{-\theta_0r/(8L)}`$; for r < r<sub>0</sub> this is trivial with C = C(d,λ,ρ). For 1<sub>E</sub> M1<sub>F</sub> it is 1.3(b). In 1<sub>E</sub> 𝔼[WHW]1<sub>F</sub> replace the left W by W<sub>E<sub>r/8</sub></sub> and the right one by W<sub>F<sub>r/8</sub></sub>: the error is $`\le Ce^{-\theta_0r/(8L)}`$, and the new term vanishes since the two factors are independent and centred. In $`1_E𝔼[WHWHW]1_F`$ do the same with the outer factors, and split the middle factor as $`1_GW+1_{G^c}W`$, G = E<sub>r/2</sub>, replacing 1<sub>G</sub> W by $`1_GW_{G_{r/8}}`$ and 1<sub>G<sup>c</sup></sub> W by $`1_{G^c}W_{(G^c)_{r/8}}`$. In the first term W<sub>F<sub>r/8</sub></sub> is independent of the other two factors, in the second W<sub>E<sub>r/8</sub></sub> is (the relevant sets are r/4 apart). So both expectations vanish.
Now cover ℤ<sup>d</sup> by the disjoint cubes Q<sub>i</sub> = Li+[0,L)<sup>d</sup>, i ∈ ℤ<sup>d</sup>. For φ ∈ Λ(L,θ), the block $`1_{Q_i}(e^\varphi\tilde{𝒞}e^{-\varphi}-\tilde{𝒞})1_{Q_j}`$ has norm at most $`(e^{\theta(|i-j|+2\sqrt d)}-1)\|1_{Q_i}\tilde{𝒞}1_{Q_j}\|\le C\theta e^{-\theta_0|i-j|/16}`$ if θ ≤ θ<sub>1</sub> is small. Sum over j and over i (Schur test for blocks). □

**Lemma 6.2.** There is k<sub>0</sub> = k<sub>0</sub>(d,λ,ρ) such that for k ≥ k<sub>0</sub> the operator $`\tilde{𝒜}_k=(I+\tilde{𝒞}_kT_k)^{-1}\tilde{𝒞}_k`$ exists, is self-adjoint and L<sub>k</sub>-regular with constant θ<sub>1</sub>, and
```math
𝒜-\tilde{𝒜}_k=(I-\tilde{𝒜}_kT_k)\,ℰ_k\,(I-T_k𝒜).\qquad(6.2)
```
Hence $`\|𝒜-\tilde{𝒜}_k\|\le CL_k^{-2d}\log^2(2L_k)`$, $`|𝒜(p)-\tilde{𝒜}_k(p)|\le CL_k^{-2d}`$ for a.e. |p| ≤ 1/L<sub>k</sub>, $`|\tilde{𝒜}_k(x)|\le Ce^{-\theta_1|x|/L_k}`$, and the symbol $`\tilde{𝒜}_k(p)`$ is holomorphic and bounded by C in |Im p| < θ<sub>1</sub>/L<sub>k</sub>.

*Proof.* By Proposition 5.3(i), ‖ℰ<sub>k</sub>‖ ≤ ½ for k ≥ k<sub>0</sub>, so $`n^*\tilde{𝒞}_kn\ge n^*𝒞_kn-\frac12\ge-\frac12`$, and $`(I+\tilde{𝒞}_kT_k)^{-1}`$, with symbol $`I-\tau_k\tilde{𝒞}_knn^*/(1+\tau_kn^*\tilde{𝒞}_kn)`$, has norm $`\le1+2\|\tilde{𝒞}_k\|\le C`$. By 1.3(a) (decreasing θ<sub>1</sub>) it is L<sub>k</sub>-regular, hence so is $`\tilde{𝒜}_k=\tilde{𝒞}_k(I+T_k\tilde{𝒞}_k)^{-1}=\tilde{𝒜}_k^*`$. By Lemma 4.1(i), $`(I+\tilde{𝒞}T)(𝒜-\tilde{𝒜})=𝒜-\tilde{𝒞}(I-T𝒜)=ℰ(I-T𝒜)`$, and $`(I+\tilde{𝒞}T)^{-1}=I-\tilde{𝒜}T`$. The rest is Proposition 5.3 and 1.3(b),(d). □

## 7. Proof of Theorem 1

**Lemma 7.1.** Let f be holomorphic with |f| ≤ B in |Im p| < 2r, and |f(p)| ≤ δ for real |p| ≤ 2r, 0 < δ ≤ B. Then $`|\partial^\alpha f(p)|\le C_{|\alpha|}\,\delta\,(r^{-1}\log(eB/\delta))^{|\alpha|}`$ for real |p| ≤ r and all α.

*Proof.* Let e ∈ ℝ<sup>d</sup> be a unit vector and ϕ(ζ) = f(p+ζe), |ζ| ≤ r. In the half disc |ζ| < r, Im ζ > 0, the function $`v(\zeta)=\frac2\pi\arg\frac{r+\zeta}{r-\zeta}=\frac2\pi\arctan\frac{2r\,\mathrm{Im}\,\zeta}{r^2-|\zeta|^2}`$ is harmonic, equals 0 on the diameter and 1 on the arc, and v ≤ C Im ζ/r for |ζ| ≤ r/2. By the maximum principle for the subharmonic function log|ϕ|, $`\log|\phi|\le\log\delta+v\log(B/\delta)`$ (v is discontinuous at ±r, but ϕ is continuous there with |ϕ(±r)| ≤ δ). The lower half disc is the same. So |ϕ| ≤ Cδ for $`|\zeta|\le r/(2\log(eB/\delta))`$, and Cauchy's estimates bound $`\partial_e^mf(p)=\phi^{(m)}(0)`$. Polarisation gives all partial derivatives. □

For k ≥ k<sub>0</sub> let $`𝖿_k=\tilde{𝒜}_{k+1}-\tilde{𝒜}_k`$ and $`r_k=\theta_1/(2L_{k+1})`$. By Lemma 6.2, 𝖿<sub>k</sub> is holomorphic and bounded by C in |Im p| < 2r<sub>k</sub>, and $`|𝖿_k(p)|\le CL_k^{-2d}`$ for real $`|p|\le2r_k\le1/L_{k+1}`$ (for a.e. p, hence for all by continuity). So Lemma 7.1 for the entries of 𝖿<sub>k</sub>, with B = C and $`\delta=\min(B,CL_k^{-2d})`$, gives
```math
|\partial^\alpha𝖿_k(p)|\le C_{|\alpha|}L_k^{|\alpha|-2d}(k+1)^{|\alpha|}\qquad(p\text{ real},\ |p|\le r_k).\qquad(7.1)
```
𝒜(·) is the uniform limit of the continuous symbols $`\tilde{𝒜}_k(\cdot)`$, so it is continuous (after modification on a null set). Let 𝖳 denote the Taylor polynomial at p = 0 of degree 2d−1. By (7.1) the coefficients of $`𝖯=𝖳\tilde{𝒜}_{k_0}+\sum_{i\ge k_0}𝖳𝖿_i`$ converge and are bounded by C. Let $`0<|p|\le r_{k_0}`$ and choose k ≥ k<sub>0</sub> with $`r_{k+1}<|p|\le r_k`$. Then
```math
𝒜(p)-𝖯(p)=(\tilde{𝒜}_{k_0}-𝖳\tilde{𝒜}_{k_0})(p)+\sum_{i=k_0}^{k-1}(𝖿_i-𝖳𝖿_i)(p)+(𝒜-\tilde{𝒜}_k)(p)-\sum_{i\ge k}𝖳𝖿_i(p).
```
The first and third terms are ≤ C|p|<sup>2d</sup> (for the third, L<sub>k</sub><sup>−1</sup> ≤ C|p|). By (7.1) with |α| = 2d the second is $`\le C|p|^{2d}\sum_{i<k}(i+1)^{2d}\le C|p|^{2d}(k+1)^{2d+1}`$. The last is $`\le C\sum_{m<2d}|p|^m\sum_{i\ge k}L_i^{m-2d}(i+1)^m\le C|p|^{2d}(k+1)^{2d-1}`$. Since $`k+1\le C\log(2+1/|p|)`$, $`|𝒜(p)-𝖯(p)|\le C|p|^{2d}\log^{2d+1}(2+1/|p|)`$; for |p| > r<sub>k<sub>0</sub></sub> this is trivial. Near 0, $`p_j=-i\log(1+\xi_j)`$ is analytic in ξ<sub>j</sub>, so 𝖯 can be rewritten as a polynomial of degree < 2d in ξ up to O(|p|<sup>2d</sup>). This is the expansion of Theorem 1.

Its coefficients are unique (compare the lowest-order terms, $`\xi_j=ip_j+O(|p|^2)`$), so they are determined by ℬ, that is, by the law of a. The kernel of ℬ is real, so $`ℬ(-p)=\overline{ℬ(p)}`$, $`\xi(-p)=\overline{\xi(p)}`$, and uniqueness gives $`\overline{B_\alpha}=B_\alpha`$. B<sub>0</sub> = ℬ(0) is real, self-adjoint, and λ ≤ B<sub>0</sub> ≤ 1. Finally m(p) = ξ<sup>\*</sup> ℬξ is real because ℬ(p) is Hermitian, and $`m(-p)=\overline{m(p)}=m(p)`$. Multiplying the expansion by ξ<sup>\*</sup>, ξ and expanding ξ in p gives a Taylor expansion of m to order 2d+1 with error $`O(|p|^{2d+2}\log^{2d+1}(2+1/|p|))`$; by evenness only even degrees occur, and the quadratic term is p·B<sub>0</sub>p. □

## 8. Proof of Theorem 2

**Step 1 (a priori bound).** $`|𝒜(x)|\le C\langle x\rangle^{-2d}\log^{2d+2}(2+|x|)`$. Indeed $`𝒜=\tilde{𝒜}_{k_0}+\sum_{i\ge k_0}𝖿_i`$ in norm, and by Lemma 6.2 $`|𝖿_i(x)|\le C\min\big(L_i^{-2d}\log^2(2L_i),\,e^{-\theta_1|x|/L_{i+1}}\big)`$. For |x| ≥ 2 use the exponential if $`L_{i+1}\le\frac{\theta_1|x|}{(2d+1)\log|x|}`$ (at most C log|x| terms, each ≤ C|x|<sup>−2d−1</sup>) and the first bound for the other i; also $`|\tilde{𝒜}_{k_0}(x)|\le Ce^{-\theta_1|x|/L_{k_0}}`$.

**Step 2 (choice of the scale, localisation).** Let $`\ell_k=A_1L_k\log(2L_k)`$, where A<sub>1</sub> = A<sub>1</sub>(d,λ,ρ) satisfies $`A_1\ge\max(d,\frac{40d}{\theta_0},\frac{3d}{40\theta_1})`$ and $`A_1\log2>\sqrt d(1+\rho)`$. For $`|x|<40\ell_{k_0}`$ the theorem is trivial, as ‖𝒜‖ ≤ 1. Let $`|x|\ge40\ell_{k_0}`$ and let k be the largest index with 40ℓ<sub>k</sub> ≤ |x|. Then k ≥ k<sub>0</sub> and $`L:=L_k\ge c|x|/\log|x|`$. Write ℓ = ℓ<sub>k</sub> and omit k. It suffices to show, for unit vectors e, e′,
```math
|\langle\delta_0e,𝒜\delta_xe'\rangle|\le CL^{-3d}\log^{d+11}(2L),\qquad(8.1)
```
since the right side is $`\le C|x|^{-3d}\log^{4d+11}|x|`$ (the left side is an entry of 𝒜(−x), and x is arbitrary). Let $`\chi_0=(I-T𝒜)\delta_0e`$, $`\chi_x=(I-T𝒜)\delta_xe'`$. By (6.2)
```math
\langle\delta_0e,𝒜\delta_xe'\rangle=\langle\delta_0e,\tilde{𝒜}\delta_xe'\rangle+\langle\chi_0,ℰ\chi_x\rangle+\langle T(𝒜-\tilde{𝒜})\delta_0e,ℰ\chi_x\rangle .
```
The first term is $`\le Ce^{-40\theta_1A_1\log(2L)}\le CL^{-3d}`$, the last is $`\le C\|𝒜-\tilde{𝒜}\|\|ℰ\|\le CL^{-4d}\log^4(2L)`$.
In $`(T𝒜)(y)=\sum_zT(y-z)𝒜(z)`$ use, for |z| ≤ |y|/2, Lemma 1.1 and ∑|𝒜(z)| ≤ C, and for |z| > |y|/2 Cauchy-Schwarz, $`\sum_z|T(z)|^2\le C`$ and Step 1. This gives
```math
|\chi_0(y)|\le1_{y=0}+C\langle y\rangle^{-d}e^{-|y|/L}+C\langle y\rangle^{-3d/2}\log^{2d+2}(2+|y|)\le C\langle y\rangle^{-d},
```
so $`\|1_{|y|>\ell}\chi_0\|\le C\ell^{-d}\log^{2d+2}(2\ell)\le CL^{-d}\log^{d+2}(2L)`$. As $`\|ℰ\|\le CL^{-2d}\log^2(2L)`$, restricting χ<sub>0</sub> to |y| ≤ ℓ and χ<sub>x</sub> to |y−x| ≤ ℓ changes ⟨χ<sub>0</sub>,ℰχ<sub>x</sub>⟩ by at most $`CL^{-3d}\log^{d+4}(2L)`$. Hence, with α = 1<sub>B(0,ℓ)</sub> χ<sub>0</sub>, β = 1<sub>B(x,ℓ)</sub> χ<sub>x</sub>, it remains to bound ⟨α,ℰβ⟩, where
```math
\|\alpha\|,\|\beta\|\le C,\qquad\|\alpha\|_{\ell^1},\|\beta\|_{\ell^1}\le C\log(2L).\qquad(8.2)
```

**Step 3 (six factors).** By Lemma 4.1(iii), $`ℰ=𝒯_4+𝒯_5+Y_3^*𝖱Y_3`$. By Lemma 5.4 and (8.2), $`|\langle Y_3\alpha,𝖱Y_3\beta\rangle|\le\lambda^{-1}\|\alpha\|_{\ell^1}\|\beta\|_{\ell^1}\max_{y,e}\|Y_3\delta_ye\|_{𝒢}^2\le CL^{-3d}\log^2(2L)`$.

**Step 4 (four and five factors: reduction to clusters).** Let Q<sub>i</sub> = Li+[0,L)<sup>d</sup>, i ∈ ℤ<sup>d</sup>, $`V_i=\{y:\mathrm{dist}(y,Q_i)\le\ell\}`$ and $`\tilde W=\sum_i1_{Q_i}W_{V_i}`$ (notation of Lemma 6.1). By (6.1) and the regularity of W and W<sub>V<sub>i</sub></sub>, $`\|1_{Q_i}(W-W_{V_i})1_{Q_j}\|\le C\min(e^{-\theta_0\ell/L},e^{-\theta_0\,\mathrm{dist}(Q_i,Q_j)/L})`$, and the Schur test for blocks gives $`\|W-\tilde W\|\le Ce^{-\theta_0\ell/(2L)}\le CL^{-20d}`$ a.s. So replacing all W by W̃ in 𝒯<sub>4</sub>, 𝒯<sub>5</sub> changes ⟨α,𝒯<sub>n</sub> β⟩ by O(L<sup>−20d</sup>). Expand in blocks: with $`𝖶_m=1_{Q_{i_m}}W_{V_{i_m}}`$ the summands are
```math
n=4:\ \ 𝔼[𝖶_1H𝖶_2H𝖶_3H𝖶_4]-𝔼[𝖶_1H𝖶_2]H\,𝔼[𝖶_3H𝖶_4],
```
```math
n=5:\ \ 𝔼[𝖶_1H\cdots H𝖶_5]-𝔼[𝖶_1H𝖶_2]H\,𝔼[𝖶_3H𝖶_4H𝖶_5]-𝔼[𝖶_1H𝖶_2H𝖶_3]H\,𝔼[𝖶_4H𝖶_5].
```
Between α and β only blocks with $`Q_{i_1}\cap B(0,\ell)\ne\emptyset`$ and $`V_{i_n}\cap B(x,\ell)\ne\emptyset`$ matter ($`W_V=1_VW_V1_V`$). The sums over the inner indices are limits of finite sums, since $`\sum_{|i|\le N}1_{Q_i}\to I`$ strongly; only finitely many terms survive below.

Call m, m′ *linked* if $`\mathrm{dist}(Q_{i_m},Q_{i_{m'}})\le4\ell`$. By the choice of A<sub>1</sub>, $`\ell\ge\sqrt dL`$ and $`\ell>\sqrt d\rho`$. If no element of I is linked to an element of J, then the sets V<sub>i<sub>m</sub></sub>, m ∈ I, have distance > 2ℓ from the sets V<sub>i<sub>m</sub></sub>, m ∈ J, so (𝖶<sub>m</sub>)<sub>m∈I</sub> and (𝖶<sub>m</sub>)<sub>m∈J</sub> are independent. Let π be the partition of {1,…,n} into the connected components of the link graph.

- *Singletons.* If {m} ∈ π, then every term vanishes: in the full expectation, and in one of the two expectations of each subtracted term, the centred factor 𝖶<sub>m</sub> is independent of the other factors.
- *1 and n lie in different components.* Otherwise a chain of at most 4 links and 5 cubes would give $`|x|\le\ell+(16\ell+5\sqrt dL)+2\ell\le24\ell`$.
- *n = 4.* The remaining partitions are 12|34 and 13|24. For 12|34 the full expectation factorises into $`𝔼[𝖶_1H𝖶_2]H\,𝔼[𝖶_3H𝖶_4]`$ and the summand is 0. For 13|24 the subtracted term is 0, since 𝔼[𝖶<sub>1</sub>H𝖶<sub>2</sub>] = 0.
- *n = 5.* The remaining partitions are 12|345, 45|123, 13|245, 14|235, 25|134, 35|124. For 12|345 the full expectation equals the first subtracted term, and the second is 0 as $`𝔼[𝖶_1H𝖶_2H𝖶_3]=𝔼[𝖶_1H𝖶_2]H\,𝔼𝖶_3=0`$. So the summand is 0, and the same holds for 45|123 by symmetry. For the last four partitions both subtracted terms are 0: the first because 𝔼[𝖶<sub>1</sub>H𝖶<sub>2</sub>] = 0 (for 13|245, 14|235, 25|134) or because 𝖶<sub>4</sub> is independent of 𝖶<sub>3</sub>, 𝖶<sub>5</sub> (for 35|124); the second because 𝔼[𝖶<sub>4</sub>H𝖶<sub>5</sub>] = 0 (for 14|235, 25|134, 35|124) or because 𝖶<sub>2</sub> is independent of 𝖶<sub>1</sub>, 𝖶<sub>3</sub> (for 13|245).

So only the full expectations with
```math
13|24;\qquad 13|245,\quad14|235,\quad25|134,\quad35|124\qquad(8.3)
```
survive, and there the full expectation factorises (entrywise) into two expectations, one for each component.

**Step 5 (estimate of the surviving terms).** In a surviving term the sets V<sub>i<sub>m</sub></sub> of the component of 1 lie in B(0,15ℓ), those of the component of n in B(x,15ℓ). Write the operators through their kernels, $`\alpha(y_1)𝖶_1(y_1,y_1')H(y_1',y_2)𝖶_2(y_2,y_2')\cdots𝖶_n(y_n,y_n')\beta(y_n')`$, with y<sub>m</sub> ∈ Q<sub>i<sub>m</sub></sub> (so y<sub>m</sub> determines i<sub>m</sub>) and y<sub>m</sub>′ ∈ V<sub>i<sub>m</sub></sub>. By (6.1), $`|W_{V_i}(y,y')-W(y,y')|\le CL^{-20d}`$ for y ∈ Q<sub>i</sub>. Since there are at most $`(C\ell)^{2nd}\le(C\ell)^{10d}`$ points, we may replace 𝖶<sub>m</sub>(y,y′) by W(y,y′) in each of the two expectations separately, with a total error O(L<sup>−4d</sup>). By Lemma 5.1, $`|H(y,y')|\le CL^{-d}`$. Hence the contribution of a partition I|J, 1 ∈ I, n ∈ J, is at most $`(CL^{-d})^{n-1}𝖡_I𝖡_J+O(L^{-4d})`$, where for |I| = 2 and |I| = 3
```math
𝖡_I=\sum|\alpha(y_1)|\,|𝔼[W(y_1,y_1')\otimes W(y_2,y_2')]|,\qquad 𝖡_I=\sum|\alpha(y_1)|\,|𝔼[W(y_1,y_1')\otimes W(y_2,y_2')\otimes W(y_3,y_3')]| ,
```
summed over all points in B(0,15ℓ), and 𝖡<sub>J</sub> is the same with |β(y′<sub>n</sub>)| and B(x,15ℓ). Let κ = κ<sub>k</sub>. By Lemma 1.4(iii) and Corollary 3.2,
```math
|𝔼[W(y_1,y_1')\otimes W(y_2,y_2')]|\le C\sum_j\kappa(y_1-j)\kappa(y_1'-j)\kappa(y_2-j)\kappa(y_2'-j),
```
and, taking the covariance of the first factor with the product of the other two (use 3.2(a),(b) with p = 4 and Hölder),
```math
|𝔼[W(y_1,y_1')\otimes W(y_2,y_2')\otimes W(y_3,y_3')]|\le C\sum_j\kappa(y_1-j)\kappa(y_1'-j)\big[\kappa(y_2-j)\kappa(y_2'-j)\kappa(y_3-y_3')+\kappa(y_2-y_2')\kappa(y_3-j)\kappa(y_3'-j)\big].
```
As $`\|\kappa\|_{\ell^1}\le C\log(2L)`$, (8.2) gives 𝖡<sub>I</sub> ≤ C log<sup>5</sup>(2L) if |I| = 2 and $`𝖡_I\le C\log^6(2L)\cdot(C\ell)^d\le CL^d\log^{d+6}(2L)`$ if |I| = 3 (one point is summed over the ball); likewise 𝖡<sub>J</sub>. Therefore
```math
|\langle\alpha,𝒯_4\beta\rangle|\le CL^{-3d}\log^{10}(2L),\qquad|\langle\alpha,𝒯_5\beta\rangle|\le CL^{-4d}\cdot\log^5(2L)\cdot L^d\log^{d+6}(2L)=CL^{-3d}\log^{d+11}(2L).
```
With Steps 2 and 3 this proves (8.1). The bound gives $`\sum_x|x|^{2d-\eta}|𝒜(x)|<\infty`$ for every η > 0, hence $`ℬ(\cdot)\in C^{2d-1,1-\eta}(𝕋)`$. □

## 9. Proof of Theorem 3

Put f<sup>ε</sup>(x) = f(εx), x ∈ ℤ<sup>d</sup>. Then $`(\nabla_\varepsilon u_\varepsilon)(\varepsilon x)=\nabla u(x)`$, where u solves the unscaled equation with f<sup>ε</sup>, and $`G_n(x)=\varepsilon^{n-1}(\nabla_\varepsilon v_n)(\varepsilon x)`$ are the elements of Ran K with KB<sub>0</sub>G<sub>1</sub> = Kf<sup>ε</sup>, $`KB_0G_n=-K\sum_{j=1}^{n-1}\sum_{|\alpha|=j}B_\alpha\nabla^\alpha G_{n-j}`$. Since n<sup>\*</sup> B<sub>0</sub>n ≥ λ, |B<sub>α</sub>| ≤ C and |ξ| ≤ |p|, induction gives $`|\hat G_n(p)|\le C|p|^{n-1}|\hat f^\varepsilon(p)|`$. Let $`G=\sum_{n=1}^{2d}G_n`$ and $`ℛ=ℬ-\sum_{|\alpha|<2d}B_\alpha\xi^\alpha`$. In $`KℬG=KℛG+\sum_{n,\alpha}KB_\alpha\nabla^\alpha G_n`$ collect the terms with n+|α| = m: they give Kf<sup>ε</sup> for m = 1, 0 for 2 ≤ m ≤ 2d, and $`O(|p|^{m-1}|\hat f^\varepsilon|)=O(|p|^{2d}|\hat f^\varepsilon|)`$ for m > 2d. (The last group is Kr<sub>ε</sub>(ε·).) As Kℬ 𝔼∇u = Kf<sup>ε</sup>, both 𝔼∇u and G are in Ran K, and n<sup>\*</sup> ℬn ≥ λ, Theorem 1 gives
```math
\big|\widehat{𝔼\nabla u}(p)-\hat G(p)\big|\le C|p|^{2d}\log^{2d+1}\!\big(2+\tfrac1{|p|}\big)|\hat f^\varepsilon(p)| .
```
With p = εζ and $`2+\frac1{\varepsilon|\zeta|}\le\frac2\varepsilon(2+\frac1{|\zeta|})`$, the factor is at most $`C\varepsilon^{2d}\log^{2d+1}(\frac2\varepsilon)\,|\zeta|^{2d}\log^{2d+1}(2+\frac1{|\zeta|})\le C\varepsilon^{2d}\log^{2d+1}(\frac2\varepsilon)(1+\varepsilon^{-2}\mu(p))^d`$, and (1+ε<sup>−2</sup>μ(p))<sup>d</sup> is the symbol of (1−Δ<sub>ε</sub>)<sup>d</sup>. Parseval gives the first claim, and the bound for r<sub>ε</sub> in the same way without the logarithm.

For the second, let Ψ ∈ H<sup>t</sup>(ℝ<sup>d</sup>), t > d/2. By Poisson summation the function x ↦ Ψ(εx) on ℤ<sup>d</sup> has Fourier series $`\varepsilon^{-d}\sum_{m\inℤ^d}\hat\Psi((p+2\pi m)/\varepsilon)`$. Cauchy-Schwarz with the weights $`\langle(p+2\pi m)/\varepsilon\rangle^{\pm2t}`$ and $`\sup_{p\in𝕋,\,\varepsilon\le1}\sum_m\langle(p+2\pi m)/\varepsilon\rangle^{-2t}<\infty`$ give $`\|\Psi|_{\varepsilonℤ^d}\|_\varepsilon\le C_t\|\Psi\|_{H^t}`$. Apply this to Ψ = (1−Δ<sub>ε</sub>)<sup>d</sup> F, where Δ<sub>ε</sub> is the same difference operator acting on functions on ℝ<sup>d</sup>; its symbol lies between −|ζ|<sup>2</sup> and 0, so $`\|\Psi\|_{H^t}\le\|F\|_{H^{2d+t}}`$. □
## 10. Media on ℝ<sup>d</sup>

**Setting.** $`(\omega_j)_{j\inℤ^d}`$ are i.i.d.; $`a:ℝ^d\times\Omega\toℝ^{d\times d}`$ is jointly measurable with λI ≤ a = a<sup>t</sup> ≤ I; for a.e. x, a(x) is a.s. a function of x and of the ω<sub>j</sub> with |j−x| ≤ ρ (ρ ≥ 1); the law of a is invariant under all translations of ℝ<sup>d</sup>. Examples: 𝒩 is a homogeneous Poisson process with i.i.d. marks or a white noise, ω<sub>j</sub> is its restriction to j+[0,1)<sup>d</sup> (shifted to the origin), and a(x) is a translation covariant function of the restriction of 𝒩 to a ball B(x,ρ′). This contains Poisson inclusions of bounded radius, and Hu's Gaussian media without his smoothness assumptions. The random checkerboard is not covered: with a fixed grid its law is only ℤ<sup>d</sup>-invariant, and with a uniform random shift distant parts of the medium are dependent. Now $`ℋ=L^2(ℝ^d;ℂ^d)`$, ∇<sup>\*</sup> = −div, ξ = ip, μ = |p|<sup>2</sup>, P<sub>t</sub> = e<sup>tΔ</sup>; all definitions of Sections 1-4 are kept, and C depends only on (d,λ,ρ). Let Q(x) = x+[0,1)<sup>d</sup>.

**Theorem 4.** Let d ≥ 2. Lemma 0 holds on ℝ<sup>d</sup>, and:
(i) ℬ(p) is continuous, and there are real matrices B<sub>α</sub>, |α| < 2d, determined by the law of a, with |B<sub>α</sub>| ≤ C, $`\lambda\le B_0=B_0^t\le1`$ and $`\big|ℬ(p)-\sum_{|\alpha|<2d}B_\alpha(ip)^\alpha\big|\le C|p|^{2d}\log^{2d+1}(2+\frac1{|p|})`$ for all p ≠ 0; moreover $`\sum_{|\alpha|=j}(p\cdot B_\alpha p)\,p^\alpha=0`$ for odd j;
(ii) $`\|1_{Q(x)}𝒜1_{Q(y)}\|\le C\langle x-y\rangle^{-3d}\log^{4d+11}(2+|x-y|)`$ for all x, y ∈ ℝ<sup>d</sup>;
(iii) for $`f\in H^{2d}(ℝ^d;ℂ^d)`$, 0 < ε ≤ 1, $`\nabla^*(a(\cdot/\varepsilon)\nabla u_\varepsilon)=\nabla^*f`$ and v<sub>1</sub>, …, v<sub>2d</sub> defined by the equations of Theorem 3 with ∇<sub>ε</sub> replaced by ∇: $`\big\|𝔼\nabla u_\varepsilon-\sum_{n=1}^{2d}\varepsilon^{n-1}\nabla v_n\big\|_{L^2}\le C\varepsilon^{2d}\log^{2d+1}(2/\varepsilon)\|f\|_{H^{2d}}`$.

*Proof.* The proof of Theorems 1-3 applies with the changes listed here. *Conventions:* for z ∈ ℤ<sup>d</sup> the value |g(z)| of a field that is only in L<sup>2</sup> is replaced by $`\|g\|_{L^2(Q(z))}`$, and the kernel |B(z,x)| of an operator by $`\|1_{Q(z)}B1_{Q(x)}\|`$ (suprema over countable dense sets, so all these norms are measurable). The kernels of P<sub>t</sub> (t > 0), N<sub>k</sub>, n<sub>i</sub>, V<sub>l</sub>, Z<sub>k</sub>, S<sub>k</sub><sup>−σ</sup> H<sub>k</sub> are smooth and are still evaluated at points of ℝ<sup>d</sup>; sums over their arguments become integrals, and for these operators Bδ<sub>x</sub> e means the function B(·,x)e. In Corollary 3.2(a),(b), Lemma 5.4 and Section 8, δ<sub>x</sub> e is replaced by any h supported in Q(x) with ‖h‖ ≤ 1. For 0 ≤ σ ≤ 1, S<sub>k</sub><sup>−σ</sup> H<sub>k</sub> is defined by its symbol $`s_k^{2-\sigma}nn^*/(1-s_k^2n^*M_kn)`$, $`s_k=e^{-L_k^2|p|^2/2}`$, and S<sub>k</sub><sup>−σ</sup> N<sub>l</sub> (l ≥ k) in the same way. As L<sub>k</sub> = 2<sup>k</sup> is an integer, the cubes of side L<sub>k</sub> in Sections 6 and 8 are unions of cubes Q(z). The law of b = I−a on the space of measurable fields 0 ≤ β ≤ q with the L<sup>2</sup><sub>loc</sub> topology is translation invariant, and β ↦ D<sub>k</sub>[β] is continuous from this topology to the strong one (norm convergent series of products), so the expectations of functions of b below are translation invariant operators, that is, Fourier multipliers. So are 𝒜 and 𝒞<sub>k</sub>: insert Q = I−P in the Neumann series of (1.1) and of 𝖱; every term is a product of K, S<sub>k</sub> and operators 𝔼[bKb⋯Kb], respectively $`𝔼[D_kKS_k^2D_k\cdots KS_k^2D_k]`$.

*Section 1.* Here $`|\nabla^\alpha p_t(x)|\le C_At^{-(d+|\alpha|)/2}e^{-A|x|/\sqrt t}`$. T<sub>k</sub> is the strong limit of $`T_k^\delta=\int_\delta^{L_k^2}\nabla\nabla^*P_tdt`$ as δ → 0, and the kernels satisfy $`|T_k^\delta(x)|\le C_A|x|^{-d}e^{-A|x|/L_k}`$ uniformly in δ. Hence, for a weight v > 0 with v, v<sup>−1</sup> bounded, $`\|vT_kv^{-1}-T_k\|`$ is at most the norm of the operator with kernel $`C\big|\frac{v(x)}{v(y)}-1\big|\,|x-y|^{-d}e^{-2|x-y|/L_k}`$ (prove it for T<sub>k</sub><sup>δ</sup> and let δ → 0). For v = e<sup>φ</sup> the factor $`|v(x)/v(y)-1|\le\theta\frac{|x-y|}{L_k}e^{|x-y|/L_k}`$ makes the kernel integrable, with norm ≤ Cθ. For v = w e<sup>φ</sup> the proof of Lemma 1.2 applies: for D ≤ a<sub>x</sub>/2 the kernel is $`\le C\gamma D^{1-d}/a_x`$, which is integrable over D ≤ a<sub>x</sub>/2 with integral ≤ Cγ, and for D > a<sub>x</sub>/2 ≥ ½ nothing changes. In 1.3, (a), (c), (e) are unchanged, (b) is the bound for ‖1<sub>E</sub> B1<sub>F</sub>‖, and (d) is proved as follows. Let ϕ ∈ C<sub>c</sub><sup>∞</sup>(ℝ<sup>d</sup>), ‖ϕ‖<sub>2</sub> = 1, $`\phi_R(x)=R^{-d/2}\phi(x/R)`$, and for unit vectors e, e′ and ζ ∈ ℂ<sup>d</sup> let $`G_R(\zeta)=\int e^{-i\zeta\cdot x}\,\overline{\phi_R}\,e'\cdot B(e^{i\zeta\cdot x}\phi_Re)\,dx`$. This is entire in ζ. If η = Im ζ, |η| ≤ θ<sub>0</sub>/L, then G<sub>R</sub>(ζ) is a matrix element of $`e^{\eta\cdot x}Be^{-\eta\cdot x}`$ between normalised functions of compact support, on which η·x agrees with a bounded φ ∈ Λ(L,θ<sub>0</sub>); so |G<sub>R</sub>(ζ)| ≤ C. For real ζ, $`G_R(\zeta)=(2\pi)^{-d}\int e'\cdot B(p)e\,|\hat\phi_R(p-\zeta)|^2dp\to e'\cdot B(\zeta)e`$ for a.e. ζ as R → ∞. By Montel's theorem a subsequence of G<sub>R</sub> converges locally uniformly in |Im ζ| < θ<sub>0</sub>/L to a holomorphic function bounded by C, which is the desired extension. Corollary 1.3 holds for $`\|R_k[\beta]g\|_{L^2(Q(z))}`$, since w ≥ c on Q(z). In (1.5), $`𝒱_j=\{x:|x-j|\le\rho\}`$ and the sum is an integral over 𝒱<sub>j</sub>, which is at most $`\sum_z\|R_kg\|_{L^2(Q(z))}\|R_k^{(j)}h\|_{L^2(Q(z))}`$ over the boundedly many z with Q(z)∩𝒱<sub>j</sub> ≠ ∅.

*Section 2.* Lemma 2.1 holds for x, y ∈ ℝ<sup>d</sup>, and with the same proof for $`V_l^\natural=P_{L_l^2/8}W_{l+1}P_{L_l^2/8}`$. Since $`V_l=P_{L_l^2/8}V_l^\natural P_{L_l^2/8}`$, Minkowski's inequality and $`\sup_{x\in Q(i)}p_{L_l^2/8}(x-x')\le C_AL_l^{-d}e^{-A|i-x'|/L_l}`$ give $`\big\|\sup_{x\in Q(i),y\in Q(j)}|V_l(x,y)|\big\|_p\le C_pL_l^{-d-\gamma}e^{-2\theta_2|i-j|/L_l}`$. So Lemma 2.2(i) holds with the supremum over x, y ∈ ℝ<sup>d</sup>, by summation over i, j ∈ ℤ<sup>d</sup>. The rest is unchanged.

*Section 3.* S<sub>i</sub><sup>−1</sup> is now unbounded, so g<sub>i</sub> is defined directly: g<sub>k</sub> = g, $`g_i=P_{3L_i^2/2}g_{i+1}+n_iD_{i+1}S_{i+1}g_{i+1}`$ for i < k, with n<sub>i</sub> as in the proof of Corollary 3.2. Then h<sub>i</sub> := S<sub>i</sub> g<sub>i</sub> satisfies $`h_i=(I+N_iD_{i+1})h_{i+1}`$, because $`S_iP_{3L_i^2/2}=S_{i+1}`$ and S<sub>i</sub> n<sub>i</sub> = N<sub>i</sub>. Put $`F_i=(I+T_iM_i)g_i`$ and f<sub>i</sub> = S<sub>i</sub> F<sub>i</sub>. By (3.2) $`f_l-f_{l+1}=S_l𝖾_l`$, where 𝖾<sub>l</sub> is the right side of the display in Step 2. So $`S_iF_i=S_i\big[P_{(L_k^2-L_i^2)/2}F_k+\sum_{l=i}^{k-1}P_{(L_l^2-L_i^2)/2}𝖾_l\big]`$, and since S<sub>i</sub> is injective, F<sub>i</sub> equals the bracket, as in Step 3. In Step 4 the bracket is defined as $`n'=\int_{L_{k-2}^2}^{L_k^2}\nabla\nabla^*P_{t-L_{k-2}^2/2}dt`$; since $`S_{k-2}n'=T_k-T_{k-2}`$, again $`R_kS_{k-2}g=R_{k-2}S_{k-2}\tilde g`$. In the conclusion use $`\|h\|_{L^2(Q(z))}\le CL_i^{d/2}|h|_{i,z}`$; (3.1) becomes $`\|R_kP_{\sigma L_k^2}g\|_{L^2(Q(z))}\le Cr_*(z)^{d/2}|g|_{k,z}`$. The bounds on 𝔼r<sub>\*</sub>(z)<sup>p</sup> are uniform in z because those of Lemma 2.1 are. In the proof of Corollary 3.2(a), $`𝗀=P_{L_i^2/4}n_iD_{i+1}h`$ is a continuous function and $`|𝗀(y)|\le C\max_{e'}\|D_{i+1}P_{L_{i+1}^2/16}\,n_i(\cdot-y)e'\|_{L^2(Q(x))}`$, which is estimated by (3.1). (b) and (c) are unchanged.

*Sections 4-6.* Section 4 is unchanged. In Lemma 5.1, $`P_{L_l^2/8}\delta_xe`$ means $`p_{L_l^2/8}(\cdot-x)e\inℋ`$; the symbols of S<sub>k</sub><sup>−σ</sup> H<sub>k,l</sub> are bounded by $`Ce^{-L_k^2|p|^2/2}`$, so their kernels converge pointwise. As $`H_k=P_{L_k^2/4}(S_k^{-1/2}H_k)`$, Lemma 5.1 also gives
```math
|\nabla^\beta H_k(x)|\le C_\beta L_k^{-d}\qquad\text{for all }\beta .\qquad(10.1)
```
Lemma 5.2 holds for w ∈ ℝ<sup>d</sup>, with a sum over z ∈ ℤ<sup>d</sup> and $`\|R_kg\|_{L^2(Q(z))}`$ on the right. Proposition 5.3 and Lemma 5.4 follow as before. In Lemma 6.1, W<sub>V</sub> depends on the ω<sub>j</sub> with dist(j,V) ≤ ρ. Lemma 6.2 is unchanged, with $`\|1_E\tilde{𝒜}_k1_F\|\le Ce^{-\theta_1\,\mathrm{dist}(E,F)/L_k}`$ for the kernel bound.

*Section 7.* The proof gives (i) for |p| ≤ r<sub>k<sub>0</sub></sub>, with the polynomial 𝖯 itself. For |p| > r<sub>k<sub>0</sub></sub> (i) is trivial, as the polynomial has degree < 2d and ‖𝒜‖ ≤ 1. The B<sub>α</sub> are real as before. p·ℬ(p)p is real, and in its expansion the terms with odd |α| are imaginary, so they vanish.

*Section 8.* Let g, h be supported in Q(0), Q(x) with norm ≤ 1, and χ<sub>0</sub> = (I−T𝒜)g, χ<sub>x</sub> = (I−T𝒜)h. Since $`\|1_{Q(y)}T1_{Q(z)}\|\le C\langle y-z\rangle^{-d}e^{-2|y-z|/L}`$ (for neighbouring cubes by ‖T‖ ≤ 1), Steps 1-3 are unchanged, and (8.2) reads ‖α‖ ≤ C, $`\sum_{y\inℤ^d}\|\alpha\|_{L^2(Q(y))}\le C\log(2L)`$, and the same for β. Step 4 is unchanged. In Step 5 insert $`I=\sum_{y\inℤ^d}1_{Q(y)}`$ on both sides of each factor 𝖶<sub>m</sub>; there are at most (Cℓ)<sup>2nd</sup> terms. On Q(y′)×Q(y) the smooth kernel H(u−v) is, by (10.1) and Fourier series on a larger cube (after multiplication with a cut-off), equal to $`\sum_\nu c_\nu\phi_\nu(u)\psi_\nu(v)`$ with matrices c<sub>ν</sub>, $`\sum_\nu|c_\nu|\le CL^{-d}`$ and |ϕ<sub>ν</sub>|, |ψ<sub>ν</sub>| ≤ 1. So every term is an absolutely convergent sum of products of matrix elements of the 𝖶<sub>m</sub> between fields of norm ≤ 1 supported in unit cubes (for m = 1 and m = n one of them is 1<sub>Q(y<sub>1</sub>)</sub> α, 1<sub>Q(y<sub>n</sub>′)</sub> β), with coefficients of total size (CL<sup>−d</sup>)<sup>n−1</sup>. The expectation of each product factorises over the two components, and Lemma 1.4(iii) with Corollary 3.2(b), now for $`\|1_{Q(z)}(D_k-D_k^{(j)})1_{Q(x)}\|`$, gives the same sums as before.

*Section 9.* In Fourier variables $`\widehat{𝔼\nabla u_\varepsilon}(p)=\frac{\xi\xi^*}{\xi^*ℬ(\varepsilon p)\xi}\hat f(p)`$ and $`|\varepsilon^{n-1}\widehat{\nabla v_n}(p)|\le C|\varepsilon p|^{n-1}|\hat f(p)|`$. For |εp| ≤ 1 argue as in Section 9. For |εp| > 1 the difference is trivially $`\le C|\varepsilon p|^{2d}|\hat f(p)|`$. Finally $`|\varepsilon p|^{2d}\log^{2d+1}(2+\frac1{|\varepsilon p|})\le C\varepsilon^{2d}\log^{2d+1}(\frac2\varepsilon)(1+|p|^2)^d`$. □

## 11. All finite-range laws

**Setting.** Now a is any random field of symmetric matrices with λI ≤ a ≤ I, on ℤ<sup>d</sup> (law invariant under the translations of ℤ<sup>d</sup>) or on ℝ<sup>d</sup> (jointly measurable, law invariant under all translations), with *range of dependence* ρ ∈ {1,2,…}: a|<sub>A</sub> and a|<sub>B</sub> are independent whenever dist(A,B) > ρ. Taking unions for B one sees by induction that any number of restrictions $`a|_{A_1},a|_{A_2},\dots`$ are jointly independent if the mutual distances of the A<sub>i</sub> are > ρ. No representation by independent variables is assumed. (The random checkerboard on ℝ<sup>d</sup> does not satisfy these hypotheses, see Section 10.) C depends only on (d,λ,ρ).

**Theorem 5.** Let d ≥ 2. There are real matrices B<sub>α</sub>, |α| < 2d, determined by the law of a, with |B<sub>α</sub>| ≤ C and $`\lambda\le B_0=B_0^t\le1`$, such that
```math
\Big|ℬ(p)-\sum_{|\alpha|<2d}B_\alpha\,\xi(p)^\alpha\Big|\le C\,|p|^{2d}\log^{2d+1}\!\big(2+\tfrac1{|p|}\big)\qquad\text{for a.e. }p
```
(p ∈ 𝕋 on the lattice; p ∈ ℝ<sup>d</sup>, ξ = ip, on ℝ<sup>d</sup>). Consequently, for these media on ℤ<sup>d</sup>, Theorem 3 holds, and so does, for a.e. p, the statement on m(p) in Theorem 1; on ℝ<sup>d</sup>, Theorem 4(iii) and the last statement of Theorem 4(i) hold.

The proof does not use the results of Sections 2, 3, 8 or 5.2-5.4, so it is also a second proof of the expansions in Theorems 1 and 4(i), for a.e. p, and of Theorems 3 and 4(iii). (The range of dependence of the medium of Section 0 is at most max(1,⌈2√d ρ⌉), that of Section 10 at most 2ρ.) It is written for ℤ<sup>d</sup>; the changes for ℝ<sup>d</sup> are listed at the end.

*What remains valid.* Section 1 without 1.5, Section 4, Lemma 5.1 and the algebra in the proofs of Proposition 5.3 and Lemma 6.2 use no independence (Lemma 1.4 is about independent variables). The proof of Lemma 6.1 only uses that functions of b|<sub>V</sub> and of b|<sub>V′</sub> are independent if dist(V,V′) is large (in the term 𝔼[WHWHW] note that $`E_{r/8}\subset G_{r/8}`$ and $`F_{r/8}\subset(G^c)_{r/8}`$); this holds here for dist(V,V′) > ρ, and D<sub>V</sub> = D[1<sub>V</sub> b] is a function of b|<sub>V</sub>.

*Notation.* Let c<sub>2</sub> = θ<sub>0</sub>/8. For 0 ≤ β ≤ q let $`W_k[\beta]=D_k[\beta]-M_k`$ and $`Z_k[\beta]=S_k^{1/4}W_k[\beta]S_k^{1/4}`$, where $`S_k^{1/4}=P_{L_k^2/8}`$ and M<sub>k</sub> = 𝔼D<sub>k</sub>[b] does not depend on β. These operators are L<sub>k</sub>-regular uniformly in β; W<sub>k</sub> = W<sub>k</sub>[b], Z<sub>k</sub> = Z<sub>k</sub>[b]. Let $`𝗓_k(p)=\sup_{x,y}L_k^de^{c_2|x-y|/L_k}\|Z_k(x,y)\|_p`$ for p = 2<sup>s</sup>, s ≥ 1. The entries of Z<sub>k</sub>(x,y) are ⟨s<sub>x</sub>,W<sub>k</sub> s<sub>y</sub>⟩, where $`s_x=P_{L_k^2/8}\delta_xe`$ and similarly s<sub>y</sub> (unit vectors e, e′); $`|s_x(u)|\le CL_k^{-d}e^{-2\theta_0|u-x|/L_k}`$. By 1.3(c) with the weights $`e^{\pm\theta_0|\cdot-x|/L_k}`$,
```math
|Z_k(x,y)|\le CL_k^{-d}e^{-\theta_0|x-y|/L_k}\quad\text{a.s.,}\qquad\text{so }𝗓_k(p)\le C.\qquad(11.1)
```
For a deterministic u ∈ ℋ let
```math
[u]_{k,z}=L_k^{-d}\sum_ye^{-3c_2|y-z|/(2L_k)}|u(y)|,\qquad\text{so }[u]_{k,z}\le e^{3c_2|z-z'|/(2L_k)}[u]_{k,z'} .\qquad(11.2)
```

**Step 1: $`𝗓_k(p)\le C_pL_k^{-\gamma/2}`$.** Let L = L<sub>k</sub>, r = ⌈√L⌉. By (11.1) we may assume r ≥ 4ρ. For τ ∈ {0,…,r−1}<sup>d</sup> let 𝒦<sub>τ</sub> be the set of u ∈ ℤ<sup>d</sup> with $`(u_i-\tau_i)\bmod r\in\{0,\dots,\rho\}`$ for some i. Its complement is a union of cubes Q<sup>τ</sup><sub>j</sub>, j ∈ ℤ<sup>d</sup>, of side at most r and with mutual distances > ρ. So the variables $`b|_{Q^\tau_j}`$, j ∈ ℤ<sup>d</sup>, are independent, and $`b_\tau=1_{𝒦_\tau^c}b`$ is a function of them. Let $`Y=\langle s_x,D_k[b]s_y\rangle`$, $`Y_\tau=\langle s_x,D_k[b_\tau]s_y\rangle`$, φ = θ<sub>0</sub>|·−x|/L.

(a) By (1.2), $`Y-Y_\tau=\langle R_k[b]s_x,1_{𝒦_\tau}bR_k[b_\tau]s_y\rangle`$, so
```math
|Y-Y_\tau|\le\|1_{𝒦_\tau}e^\varphi R_k[b]s_x\|\,\|e^{-\varphi}R_k[b_\tau]s_y\|\le CL^{-\frac d2}e^{-\theta_0|x-y|/L}\,\|1_{𝒦_\tau}e^\varphi R_k[b]s_x\| .
```
Each u is in 𝒦<sub>τ</sub> for at most d(ρ+1)r<sup>d−1</sup> of the r<sup>d</sup> values of τ. So the average over τ of $`\|1_{𝒦_\tau}e^\varphi R_k[b]s_x\|^2`$ is at most $`\frac Cr\|e^\varphi R_k[b]s_x\|^2\le\frac CrL^{-d}`$ (Corollary 1.3), and by Cauchy-Schwarz the average of |Y−Y<sub>τ</sub>| is a.s. at most $`Cr^{-1/2}L^{-d}e^{-\theta_0|x-y|/L}`$.

(b) Let $`|g(u)|\le L^{-d}e^{-2\theta_0|u-y|/L}`$ and let Q be a cube of side at most r. For every β, $`\|1_QR_k[\beta]g\|\le C(r/L)^\gamma L^{-d/2}e^{-\theta_0\,\mathrm{dist}(y,Q)/L}`$: this is the proof of Corollary 1.3 with z ∈ Q, because w ≥ cr<sup>−γ</sup> on Q. Let Y<sub>τ</sub><sup>(j)</sup> be Y<sub>τ</sub> with $`b|_{Q^\tau_j}`$ replaced by an independent copy. By (1.2) and this bound for s<sub>y</sub>,
```math
\sum_j|Y_\tau-Y_\tau^{(j)}|^2\le C\Big(\frac rL\Big)^{2\gamma}L^{-d}\sum_j\|1_{Q^\tau_j}R_k[b_\tau]s_x\|^2e^{-2\theta_0\,\mathrm{dist}(y,Q^\tau_j)/L}\le C\Big(\frac rL\Big)^{2\gamma}L^{-2d}e^{-2\theta_0|x-y|/L}\quad\text{a.s.,}
```
where the last step uses $`e^{-\mathrm{dist}(y,Q)/L}\le Ce^{-|x-y|/L}e^{|u-x|/L}`$ for u ∈ Q and Corollary 1.3. By Lemma 1.4(ii), $`\|Y_\tau-𝔼Y_\tau\|_p\le C_p(r/L)^\gamma L^{-d}e^{-\theta_0|x-y|/L}`$.

Average (b) over τ and use (a) for Y and for 𝔼Y: $`\|Y-𝔼Y\|_p\le C_p\big[(r/L)^\gamma+r^{-1/2}\big]L^{-d}e^{-\theta_0|x-y|/L}`$, and γ ≤ ¼.

**Step 2: sums of almost local variables.** Fix j ≥ 0 and p = 2<sup>s</sup>, s ≥ 1. Let $`Q_\iota=L_j\iota+[0,L_j)^d`$, $`V_\iota^r=\{u:\mathrm{dist}(u,Q_\iota)\le rL_j\}`$ for ι ∈ ℤ<sup>d</sup>, r = 0, 1, 2, …. Let G<sub>ι</sub> ≥ 0 with ∑<sub>ι</sub> G<sub>ι</sub> < ∞ and 0 < δ ≤ 1. Let X<sub>ι</sub>, X<sub>ι</sub><sup>r</sup> be bounded random variables such that X<sub>ι</sub><sup>r</sup> is a function of $`b|_{V_\iota^r}`$ and
```math
|X_\iota|\le G_\iota,\quad|X_\iota-X_\iota^r|\le e^{-\theta_0r/2}G_\iota\ \text{ a.s.},\qquad\|X_\iota\|_p\le\delta G_\iota .
```
Then
```math
\Big\|\sum_\iota(X_\iota-𝔼X_\iota)\Big\|_p\le C_p\,\delta\,\big(1+\log\tfrac1\delta\big)^{\frac d2}\Big(\sum_\iota G_\iota^2\Big)^{\frac12}.\qquad(11.3)
```
*Proof.* The indices ι split into at most C(r+1)<sup>d</sup> classes such that the V<sub>ι</sub><sup>r</sup> of one class have mutual distances > ρ. If X<sub>ι</sub>′ is a function of $`b|_{V_\iota^r}`$ with ‖X′<sub>ι</sub>‖<sub>p</sub> ≤ G′<sub>ι</sub>, then Lemma 1.4(i) for the independent variables of each class and Cauchy-Schwarz over the classes give $`\|\sum_\iota(X_\iota'-𝔼X_\iota')\|_p\le C_p(r+1)^{d/2}(\sum_\iota G_\iota'^2)^{1/2}`$. Let r<sub>0</sub> be the smallest integer ≥ 0 with $`e^{-\theta_0r_0/2}\le\delta`$, and write $`X_\iota=X_\iota^{r_0}+\sum_{r\ge r_0}(X_\iota^{r+1}-X_\iota^r)`$. Here $`\|X_\iota^{r_0}\|_p\le2\delta G_\iota`$ and $`|X_\iota^{r+1}-X_\iota^r|\le2e^{-\theta_0r/2}G_\iota`$. Sum over r ≥ r<sub>0</sub>. □

**Step 3: two scales.** Let 0 ≤ m < j, and let N = T<sub>j</sub>−T<sub>m</sub>, J = (I − M<sub>m</sub> N)<sup>−1</sup>, H<sub>m,j</sub> = NJ be the deterministic operators in the proof of Lemma 5.1; J is bounded and L<sub>j</sub>-regular. Write W = W<sub>m</sub>. We have $`D_j=(I-D_mN)^{-1}D_m`$, $`(I-D_mN)^{-1}=I+D_jN`$ and $`I-D_mN=(I-WH_{m,j})(I-M_mN)`$. Hence, with $`𝒲=(I-WH_{m,j})^{-1}W=(I-M_mN)(I+D_jN)W`$ and $`I+H_{m,j}M_m=J^*`$,
```math
D_j=J(I+𝒲H_{m,j})(M_m+W)=JM_m+J𝒲J^*,\qquad𝒲=W+WH_{m,j}W+WH_{m,j}𝒲H_{m,j}W .\qquad(11.4)
```
Let $`H''=S_m^{-1/2}H_{m,j}=\big(\int_{L_m^2}^{L_j^2}\nabla\nabla^*P_{t-L_m^2/4}dt\big)J`$ and $`B=H''+H''S_m^{1/4}𝒲S_m^{1/4}H''`$. Since $`H_{m,j}=S_m^{1/4}H''S_m^{1/4}`$, (11.4) gives
```math
S_m^{1/4}𝒲S_m^{1/4}=Z_m+Z_mBZ_m .\qquad(11.5)
```
𝒲, H″ (its first factor by the argument used for T<sub>j</sub>) and B are bounded and L<sub>j</sub>-regular. For 0 ≤ β ≤ q let $`𝒲[\beta]=(I-M_mN)(I+D_j[\beta]N)W_m[\beta]`$ and $`B[\beta]=H''+H''S_m^{1/4}𝒲[\beta]S_m^{1/4}H''`$, with the same deterministic operators M<sub>m</sub>, N, H″. These are L<sub>j</sub>-regular uniformly in β.

Now let m < j ≤ l and let u, v ∈ ℋ, ǔ, v̌ ∈ ℋ be deterministic with $`|\check u(z)|\le[u]_{l,z}`$, $`|\check v(z)|\le[v]_{l,z}`$ for all z (by homogeneity a constant factor C on the right is harmless; of u, v only $`[u]_{l,\cdot},[v]_{l,\cdot}\in\ell^2`$ is used), and let $`𝖭=\big(\sum_z[u]_{l,z}^2[v]_{l,z}^2\big)^{1/2}`$. We claim that for p = 2<sup>s</sup>
```math
\|\langle\check u,Z_m\check v\rangle\|_p\le C_p(m+1)^{\frac d2}L_m^{\frac d2}\big(𝗓_m(p)+L_m^{-d}\big)𝖭,\qquad(11.6)
```
```math
\|𝗊-𝔼𝗊\|_p\le C_p(j+1)^{\frac d2}L_j^{\frac d2}\big(𝗓_m(2p)^2+L_j^{-d}\big)𝖭,\qquad𝗊=\langle Z_m\check u,BZ_m\check v\rangle .\qquad(11.7)
```
*Proof of (11.7).* Use the cubes Q<sub>ι</sub> of side L<sub>j</sub>, z<sub>ι</sub> = L<sub>j</sub> ι, $`X_\iota=\langle1_{Q_\iota}Z_m\check u,BZ_m\check v\rangle`$, $`G_\iota=C_3L_j^d[u]_{l,z_\iota}[v]_{l,z_\iota}`$ with a large constant C<sub>3</sub> = C<sub>3</sub>(d,λ,ρ) (so ∑<sub>ι</sub> G<sub>ι</sub> < ∞), and let X<sub>ι</sub><sup>r</sup> be X<sub>ι</sub> with Z<sub>m</sub>, B replaced by $`Z_m[1_{V_\iota^r}b],B[1_{V_\iota^r}b]`$; this is a function of $`b|_{V_\iota^r}`$.
Let E be Z<sub>m</sub> or BZ<sub>m</sub>, and E<sup>r</sup> the same operator with $`1_{V_\iota^r}b`$ in place of b. Replace b by $`1_{V_\iota^r}b`$ in the factors D<sub>m</sub>, D<sub>j</sub> of E one after the other. By (1.2) each step changes the operator by some $`E_1(1_{(V_\iota^r)^c}b)E_2`$ with L<sub>j</sub>-regular E<sub>1</sub>, E<sub>2</sub>. So 1.3(a),(b) give for all ι′
```math
\|1_{Q_\iota}E1_{Q_{\iota'}}\|\le Ce^{-\theta_0\,\mathrm{dist}(Q_\iota,Q_{\iota'})/L_j},\qquad\|1_{Q_\iota}(E-E^r)1_{Q_{\iota'}}\|\le C\min\big(e^{-\theta_0r},e^{-\theta_0\,\mathrm{dist}(Q_\iota,Q_{\iota'})/L_j}\big)\le Ce^{-\frac{\theta_0r}2-\frac{\theta_0}{2L_j}\,\mathrm{dist}(Q_\iota,Q_{\iota'})} .
```
By (11.2) and L<sub>j</sub> ≤ L<sub>l</sub>, $`\|1_{Q_{\iota'}}\check u\|\le CL_j^{d/2}[u]_{l,z_{\iota'}}\le CL_j^{d/2}e^{3\theta_0\,\mathrm{dist}(Q_\iota,Q_{\iota'})/(16L_j)}[u]_{l,z_\iota}`$, and the same holds for v̌. Summing over ι′ we get $`\|1_{Q_\iota}E\check u\|\le CL_j^{d/2}[u]_{l,z_\iota}`$ and $`\|1_{Q_\iota}(E-E^r)\check u\|\le Ce^{-\theta_0r/2}L_j^{d/2}[u]_{l,z_\iota}`$ a.s., and the same for v̌. Hence |X<sub>ι</sub>| ≤ G<sub>ι</sub> and $`|X_\iota-X_\iota^r|\le e^{-\theta_0r/2}G_\iota`$.
As for moments, L<sub>l</sub> ≥ 2L<sub>m</sub> gives $`\frac{c_2}{L_m}-\frac{3c_2}{2L_l}\ge\frac{c_2}{4L_m}`$, so for p′ ∈ {p,2p} by (11.2)
```math
\|(Z_m\check u)(z)\|_{p'}\le𝗓_m(p')L_m^{-d}\sum_ye^{-c_2|z-y|/L_m}[u]_{l,y}\le C𝗓_m(p')[u]_{l,z},\qquad(11.8)
```
and the same for v̌. By Minkowski's inequality $`\big\|\|1_{Q_\iota}Z_m\check u\|\big\|_{2p}\le C𝗓_m(2p)L_j^{d/2}[u]_{l,z_\iota}`$, and with the block bound for B and the sum over ι′ as before $`\big\|\|1_{Q_\iota}BZ_m\check v\|\big\|_{2p}\le C𝗓_m(2p)L_j^{d/2}[v]_{l,z_\iota}`$. By Hölder's inequality $`\|X_\iota\|_p\le𝗓_m(2p)^2G_\iota`$. So (11.3) applies with $`\delta=\min(1,𝗓_m(2p)^2+L_j^{-d})`$, for which $`\log\frac1\delta\le C(j+1)`$. By (11.2), $`\sum_\iota G_\iota^2\le CL_j^d𝖭^2`$. This is (11.7).
*Proof of (11.6).* The same argument with cubes of side L<sub>m</sub>, $`X_\iota=\langle1_{Q_\iota}\check u,Z_m\check v\rangle`$, $`X_\iota^r=\langle1_{Q_\iota}\check u,Z_m[1_{V_\iota^r}b]\check v\rangle`$, $`G_\iota=C_3L_m^d[u]_{l,z_\iota}[v]_{l,z_\iota}`$, $`\|X_\iota\|_p\le𝗓_m(p)G_\iota`$ by (11.8), and $`\delta=\min(1,𝗓_m(p)+L_m^{-d})`$; note 𝔼Z<sub>m</sub> = 0. □

**Step 4: $`𝗓_k(p)\le C_pL_k^{-3d/8}`$.** Let 0 ≤ m < l and use Step 3 with j = l. By (11.4), $`W_l=J(𝒲-𝔼𝒲)J^*`$. Let $`s_x=P_{L_l^2/8}\delta_xe`$. As J commutes with the heat semigroup, $`J^*s_x=S_m^{1/4}\check u`$ with $`\check u=J^*P_{(L_l^2-L_m^2)/8}\delta_xe`$, and $`|\check u(z)|\le CL_l^{-d}e^{-\theta_0|z-x|/L_l}\le C[\delta_xe]_{l,z}`$ as in (11.1), because $`\frac18(L_l^2-L_m^2)\ge\frac3{32}L_l^2`$. Similarly $`J^*s_y=S_m^{1/4}\check v`$. So by (11.5) the entries of Z<sub>l</sub>(x,y) are $`\langle\check u,Z_m\check v\rangle+𝗊-𝔼𝗊`$. Moreover
```math
\Big(\sum_z[\delta_xe]_{l,z}^2[\delta_ye']_{l,z}^2\Big)^{\frac12}=L_l^{-2d}\Big(\sum_ze^{-3c_2(|x-z|+|y-z|)/L_l}\Big)^{\frac12}\le CL_l^{-\frac{3d}2}e^{-c_2|x-y|/L_l} .\qquad(11.9)
```
Hence (11.6) and (11.7) give
```math
𝗓_l(p)\le C_p(l+1)^{\frac d2}\Big[\Big(\frac{L_m}{L_l}\Big)^{\frac d2}\big(𝗓_m(p)+L_m^{-d}\big)+𝗓_m(2p)^2+L_l^{-d}\Big]\qquad(0\le m< l).\qquad(11.10)
```
Suppose that for some α ∈ (0,d/2) we have $`𝗓_m(p)\le C_pL_m^{-\alpha}`$ for all m ≥ 0 and all p = 2<sup>s</sup>; by Step 1 this is true for α = γ/2. In (11.10) take m = ⌊κl⌋, $`\kappa=\frac{d/2}{d/2+\alpha}\in(\frac12,1)`$. Since $`(1-\kappa)\frac d2=\kappa\alpha`$, both $`(L_m/L_l)^{d/2}L_m^{-\alpha}`$ and L<sub>m</sub><sup>−2α</sup> are at most CL<sub>l</sub><sup>−F(α)</sup> with $`F(\alpha)=2\kappa\alpha=\frac{2\alpha}{1+2\alpha/d}<\frac d2`$; the other two terms of (11.10) are smaller, since α, F(α) < d/2 < d. So $`𝗓_l(p)\le C_p(l+1)^{d/2}L_l^{-F(\alpha)}`$ for l ≥ 1, and also for l = 0 by (11.1). Hence the hypothesis holds with every exponent smaller than F(α) (and other constants C<sub>p</sub>). F is continuous and F(α) > α on (0,d/2), so finitely many repetitions, whose number depends only on (d,λ), reach the exponent 3d/8 < d/2.

**Step 5: the fluctuation bound.** For l ≥ 1, p = 2<sup>s</sup> and deterministic u, v ∈ ℋ
```math
\big\|\langle S_l^{1/4}u,W_lS_l^{1/4}v\rangle\big\|_p\le C_p\Big(\sum_z[u]_{l,z}^2[v]_{l,z}^2\Big)^{\frac12}.\qquad(11.11)
```
With u = δ<sub>x</sub> e, v = δ<sub>y</sub> e′ and (11.9) this gives $`𝗓_l(p)\le C_pL_l^{-d/2}`$, that is, Corollary 3.2(c) for all finite-range laws, with c<sub>2</sub> in place of c<sub>1</sub> (for l = 0 use (11.1)).

*Proof.* We iterate (11.4). Let l<sub>0</sub> = l and $`l_h=\lfloor\frac34l_{h-1}\rfloor`$, h = 1, …, n, where l<sub>n</sub> = 0 < l<sub>n−1</sub>. Let $`N_h,J_h,𝒲_h,B_h`$ be the operators N, J, 𝒲, B of Step 3 for the pair (l<sub>h</sub>,l<sub>h−1</sub>) in place of (m,j); so in this proof $`N_h=T_{l_{h-1}}-T_{l_h}`$, not T<sub>h+1</sub>−T<sub>h</sub>. Let $`u_0=S_l^{1/4}u`$, $`u_h=J_h^*u_{h-1}`$, and define v<sub>h</sub> in the same way. By (11.4), $`W_{l_{h-1}}=J_h(𝒲_h-𝔼𝒲_h)J_h^*`$. So $`\langle u_{h-1},W_{l_{h-1}}v_{h-1}\rangle=\langle u_h,W_{l_h}v_h\rangle+𝗊_h-𝔼𝗊_h`$ with $`𝗊_h=\langle u_h,(𝒲_h-W_{l_h})v_h\rangle`$, and
```math
\langle S_l^{1/4}u,W_lS_l^{1/4}v\rangle=\langle u_n,W_0v_n\rangle+\sum_{h=1}^n(𝗊_h-𝔼𝗊_h).\qquad(11.12)
```
Let h ≥ 1, $`\Pi_h=J_h^*\cdots J_1^*`$ and $`t_h=\frac18(L_l^2-L_{l_h}^2)\in[\frac3{32}L_l^2,\frac18L_l^2]`$. Then $`u_h=S_{l_h}^{1/4}\check u_h`$ with $`\check u_h=\Pi_hP_{t_h}u`$, and similarly for v<sub>h</sub>. We show that the kernel of Π<sub>h</sub> P<sub>t<sub>h</sub></sub> satisfies
```math
|(\Pi_hP_{t_h})(x)|\le CL_l^{-d}e^{-\theta_0|x|/L_l}\quad\text{with }C\text{ independent of }h,l,\ \text{ hence }|\check u_h(z)|\le C[u]_{l,z},\ |\check v_h(z)|\le C[v]_{l,z}.\qquad(11.13)
```
We have $`J_h^*=I+N_hJ_hM_{l_h}`$. Let η ∈ ℝ<sup>d</sup>, |η| < θ<sub>0</sub>/L<sub>l</sub>. The operator J<sub>h</sub> M<sub>l<sub>h</sub></sub> is L<sub>l</sub>-regular, so by 1.3(d) its symbol is bounded by C at p+iη. As in the proof of Lemma 1.1, since t|η|<sup>2</sup> ≤ 1 for t ≤ L<sub>l</sub><sup>2</sup>,
```math
|N_h(p+i\eta)|\le C\int_{L_{l_h}^2}^{L_{l_{h-1}}^2}(|p|^2+|\eta|^2)e^{-ct|p|^2}dt .
```
These intervals are disjoint and contained in [1,L<sub>l</sub><sup>2</sup>], so $`\sum_h|N_h(p+i\eta)|\le C`$, and $`|\Pi_h(p+i\eta)|\le\prod_{h'\le h}(1+C|N_{h'}(p+i\eta)|)\le C`$. Now shift the contour in the Fourier integral of the kernel by iη, η = θx/(L<sub>l</sub>|x|), as in Lemma 1.1, and let θ ↑ θ<sub>0</sub>. This proves (11.13).

By (11.5), $`𝗊_h=\langle Z_{l_h}\check u_h,B_hZ_{l_h}\check v_h\rangle`$ and $`\langle u_n,W_0v_n\rangle=\langle\check u_n,Z_0\check v_n\rangle`$. The last term is at most C<sub>p</sub> 𝖭 in L<sup>p</sup> by (11.6) with m = 0 and (11.1). By (11.7) with m = l<sub>h</sub>, j = l<sub>h−1</sub>, Step 4 and $`L_m\ge\frac12L_j^{3/4}`$,
```math
\|𝗊_h-𝔼𝗊_h\|_p\le C_p(j+1)^{\frac d2}L_j^{\frac d2}\big(L_j^{-\frac{9d}{16}}+L_j^{-d}\big)𝖭\le C_p(j+1)^{\frac d2}L_j^{-\frac d{16}}𝖭 .
```
The numbers j = l<sub>h−1</sub> are distinct, so the sum over h is at most C<sub>p</sub> 𝖭. □

**Step 6: $`0\leℰ_k(p)\le CL_k^{-2d}`$ for a.e. |p| ≤ 1/L<sub>k</sub>.** For k = 0 this is trivial. Let k ≥ 1 and omit k. Let ĝ be supported in |p| ≤ 1/L, g = S<sup>1/4</sup> g̃, ‖g̃‖ ≤ C‖g‖, and H′ = S<sup>−1/2</sup> H. As in the proof of Proposition 5.3, $`𝖺=S^{-1/4}HWg=H'Z\tilde g`$ satisfies $`Yg=KQS^{3/4}Z𝖺`$, and by Step 5, Minkowski, Cauchy-Schwarz and Young
```math
\langle g,ℰg\rangle\le\lambda^{-1}\|Z𝖺\|_{𝒢}^2\le C𝗓(4)^2\sum_w\|𝖺(w)\|_4^2\le CL^{-d}\sum_w\|𝖺(w)\|_4^2 .
```
Now $`e\cdot𝖺(w)=\langle S^{1/4}(H'\delta_we),WS^{1/4}\tilde g\rangle`$. By Lemma 5.1, $`[H'\delta_we]_{k,z}\le CL^{-d}(1+|z-w|/L)^{-d}`$. By (11.11),
```math
\sum_w\|𝖺(w)\|_4^2\le C\sum_z\sum_wL^{-2d}\Big(1+\frac{|z-w|}L\Big)^{-2d}[\tilde g]_{k,z}^2\le CL^{-d}\sum_z[\tilde g]_{k,z}^2\le CL^{-d}\|g\|^2 .
```
So $`\langle g,ℰg\rangle\le CL^{-2d}\|g\|^2`$ for all such g. This is Proposition 5.3(ii) for all finite-range laws.

**Step 7: conclusion.** We use approximants near p = 0 only. By Lemma 6.1 and 1.3(d) the symbols of $`\tilde{𝒞}_k`$ and T<sub>k</sub>, and $`𝖣_k(p)=\det(I+\tilde{𝒞}_kT_k)(p)`$, are holomorphic and bounded by C in |Im p| < θ<sub>1</sub>/L<sub>k</sub>. For real |p| ≤ 1/L<sub>k</sub>, $`𝖣_k=1+\tau_kn^*(𝒞_k-ℰ_k)n\ge\frac12`$ if k ≥ k<sub>0</sub>(d,λ,ρ), by 𝒞<sub>k</sub> ≥ 0 and Step 6 (and by continuity for all these p). Cauchy's estimate |∇𝖣<sub>k</sub>| ≤ CL<sub>k</sub> for $`|\mathrm{Im}\,p|\le\theta_1/(2L_k)`$ gives |𝖣<sub>k</sub>| ≥ ¼ on $`U_k=\{|\mathrm{Re}\,p|<1/L_k,\ |\mathrm{Im}\,p|<c_3/L_k\}`$ with a small c<sub>3</sub> = c<sub>3</sub>(d,λ,ρ). So the symbol of $`\tilde{𝒜}_k=(I+\tilde{𝒞}_kT_k)^{-1}\tilde{𝒞}_k`$ is holomorphic and bounded by C on U<sub>k</sub>. The algebra in the proof of Lemma 6.2 holds pointwise in p, so (6.2) and Step 6 give $`|𝒜(p)-\tilde{𝒜}_k(p)|\le CL_k^{-2d}`$ for a.e. real |p| < 1/L<sub>k</sub>.

Let $`𝖿_k=\tilde{𝒜}_{k+1}-\tilde{𝒜}_k`$ on U<sub>k+1</sub> ⊂ U<sub>k</sub> and $`r_k=c_4/L_{k+1}`$ with $`c_4=\frac14\min(1,c_3)`$. The proof of Lemma 7.1 only uses f on $`\{|\mathrm{Re}\,p|\le2r,|\mathrm{Im}\,p|\le r\}`$, so (7.1) holds for |p| ≤ r<sub>k</sub>. From the definition of 𝖳 and 𝖯 on, the proof in Section 7 applies word for word (with this r<sub>k</sub>, and for a.e. p; on ℝ<sup>d</sup> as in Section 10); it gives the expansion with real B<sub>α</sub>, unique and hence determined by the law, and |B<sub>α</sub>| ≤ C. As $`\lambda\leℬ(p)=ℬ(p)^*\le1`$ for a.e. p and ℬ(p) → B<sub>0</sub> when p → 0 along these p, $`\lambda\le B_0=B_0^t\le1`$. Section 9 (Section 10 for ℝ<sup>d</sup>) uses only the expansion for a.e. p.

*Changes for ℝ<sup>d</sup>.* The conventions are those of Section 10: L<sup>2</sup> norms on cubes for fields that are only in L<sup>2</sup>, integrals instead of sums over the arguments of the smooth kernels of Z<sub>k</sub>, H′, Π<sub>h</sub> P<sub>t<sub>h</sub></sub>, and in (11.2), 𝖭 and (11.11). b|<sub>V</sub> is an element of L<sup>2</sup><sub>loc</sub>(V), measurable up to null sets with respect to the σ-algebra of a(x), x ∈ V (Fubini), and the operators above are continuous functions of it. In Step 1, τ ∈ [0,r)<sup>d</sup> with the uniform measure, and 𝒦<sub>τ</sub> is the set of u with $`(u_i-\tau_i)\bmod r\in[0,2\rho)`$ for some i; a point is in 𝒦<sub>τ</sub> for a fraction ≤ 2dρ/r of the τ, the blocks have mutual distances ≥ 2ρ, and Y<sub>τ</sub> is jointly measurable in (τ,ω). H″ is defined by the integral in Step 3, and in Step 6 𝖺 := H′Zg̃, so HWg = S<sup>1/4</sup> 𝖺; thus no negative power of S<sub>m</sub> is applied to a field. In Step 4 and in (11.11) u = δ<sub>x</sub> e is allowed, with $`[\delta_xe]_{k,z}=L_k^{-d}e^{-3c_2|x-z|/(2L_k)}`$: in Step 3 u enters only through [u]<sub>l,·</sub>, and in Step 5 only through P<sub>t</sub> u with t > 0. 𝒜 and 𝒞<sub>k</sub> are Fourier multipliers as in Section 10. □


## 12. Scope, literature, credits

**Where each hypothesis is used.**
- *Symmetry of a*: (1.4), 0 ≤ XDX ≤ q and 𝖱 ≥ 1 (Section 4), ℰ ≥ 0; also the adjoints in (1.5) and in the proof of Corollary 3.2(a).
- *Finite-range function of i.i.d. variables* (Theorems 1-4): Lemma 1.4 through (1.5) (Lemma 2.1, Corollary 3.2, Lemma 5.2, Step 5 of Section 8), and independence at distance (Lemma 6.1, Step 4 of Section 8). No density, no logarithmic Sobolev inequality, no continuity of Φ. Theorem 5 needs only finite range of dependence.
- *d ≥ 2*: only in Lemma 1.2, for convenience. (For d = 1 the result is trivial: a∇u−f is constant and in ℓ<sup>2</sup>, so 𝔼∇u = 𝔼[a<sup>−1</sup>]f.)
- *Uniform ellipticity*: λ > 0 is arbitrary and enters only through constants. No maximum principle, no De Giorgi-Nash-Moser theory, so a need not be diagonal.

**What this does and does not settle.** It settles the target for Bourgain's own model (i.i.d. scalar coefficients on ℤ<sup>d</sup>) and for i.i.d. diagonal or symmetric matrices, in every dimension d ≥ 2 and at every ellipticity ratio: expansion of order 2d with error $`O(|p|^{2d}\log^{2d+1})`$, the equivalent approximation by the homogenized equations of order up to 2d, and the kernel bound O(|x|<sup>−3d+η</sup>) for all η > 0. Theorem 4 gives the same on ℝ<sup>d</sup> for translation invariant media that are finite-range functions of i.i.d. variables, and Theorem 5 gives the expansion and the approximation by the homogenized equations, with the same errors, for all stationary symmetric media with finite range of dependence. It does not treat non-symmetric a, correlations of infinite range, or the dependence on λ. For finite-range laws that are not functions of independent variables the kernel bound is not proved here. The powers of the logarithm are not optimal.

**Non-Gaussian finite-range media on ℝ<sup>d</sup>.** Yes, they are covered, if the law is invariant under all translations of ℝ<sup>d</sup>. If the medium is moreover a finite-range function of i.i.d. variables attached to the points of ℤ<sup>d</sup>, for instance of a Poisson process or of any white noise, the whole proof applies (Theorem 4). For an arbitrary symmetric medium with finite range of dependence Theorem 5 gives the approximation with the same error $`O(\varepsilon^{2d}\log^{2d+1}(2/\varepsilon))`$. Hu's proof uses the Gaussian law only through the annealed Calderon-Zygmund estimate of Josien and Otto (first display of his Section 4) and through the independence of the noise on disjoint cells. Here Sections 1-3, and Steps 1-5 of Section 11 for general laws, replace the first ingredient.

**Openness check (29 December 2026).** I searched arXiv (keywords and the listings of 1-29 December 2026) and Hexagon. I found no result for i.i.d. coefficients on ℤ<sup>d</sup> at general ellipticity ratio. Sources (all preprints; read at the places cited):
- Y. Hu, *The Bourgain-Spencer expansion for elliptic equations in finite-range Gaussian media*, hexagon:2612.05308v1 (dated 20 December 2026). Theorem 1.1: d ≥ 2, a = a<sub>0</sub>(C<sub>0</sub>\*ξ) on ℝ<sup>d</sup> with white noise ξ, C<sub>0</sub> smooth compactly supported, a<sub>0</sub> ∈ C<sub>b</sub><sup>1</sup> symmetric, any λ: error $`C\varepsilon^{2d}\log^{2d+1}(2/\varepsilon)\|f\|_{H^{2d}}`$. For expansions of this order on the lattice its introduction cites only results for small perturbations.
- Y. Hu, hexagon:2612.05313v1 (same date), Theorem 1.1: for certain Gaussian media on ℝ<sup>d</sup> with integrable, algebraically decaying correlations the expansion of order 2d fails. So some restriction on the correlations is needed. (Statement read, proof not checked.)
- A. Bhagwati, M. Lemm, *On the Bourgain-Spencer conjecture for annealed Green's functions*, arXiv:2612.20372v1 (13 December 2026). Theorem 1.1: d ≥ 3, a = 1+δσ, σ i.i.d. scalar on ℤ<sup>d</sup>, δ < c<sub>d</sub>: kernel bound $`C_d\delta^4(1+|x|)^{-3d}`$ for x ≠ 0; Corollary 1.2: error ε<sup>2d</sup> log(2/ε). They state that the exponent −3d is sharp. (Proofs not checked.) So at small contrast and d ≥ 3 their logarithms are better than mine; the point here is that no smallness is assumed.
- Earlier results at small contrast. J. Bourgain, *On a homogenization problem*, arXiv:1705.06174v1 (17 May 2017), Theorem: 1+δσ with σ i.i.d. on ℤ<sup>d</sup>, |δ| < δ<sub>0</sub>(η), symbol 1+O(δ|ξ|<sup>d−η</sup>) (the problem is attributed there to T. Spencer). J. Kim, M. Lemm, arXiv:1804.10260v1 (26 April 2018), Theorem 1.1: d ≥ 3, δ < c<sub>d</sub> η, kernel bound |x|<sup>−3d+η</sup>. M. Duerinckx, M. Lemm, F. Pagano, arXiv:2406.09909v1 (14 June 2024), Theorem 3.1 and Corollary 3.6: small perturbations of a constant matrix on ℝ<sup>d</sup> with stretched exponential mixing. (Statements read, proofs not checked.) M. Keller, M. Lemm, arXiv:2107.11583v1 (24 July 2021): d ≥ 3, expansion of the averaged Green function at large distances (abstract only).
- M. Duerinckx, A. Gloria, M. Lemm, arXiv:1903.05247v1 (12 March 2019), Conjecture 1.3 and Proposition 2.1 (equivalence of the expansion of the symbol and of the homogenization error, on ℝ<sup>d</sup>). M. Duerinckx, arXiv:2102.06319v2 (1 May 2023): half of the order (abstract).
- J. G. Conlon, M. Dabkowski, arXiv:2610.01656v1 (1 October 2026), abstract: second derivatives of the averaged Green's function on ℤ<sup>d</sup>; not an expansion of order 2d.
- D. Marahrens, F. Otto, arXiv:1304.4408v2 (13 January 2014), Theorem 1: annealed bounds for the Green function on ℤ<sup>d</sup> for diagonal a under a logarithmic Sobolev inequality. Not used here; for i.i.d. diagonal a it is consistent with Corollary 3.2(a).
- Large-scale regularity and fluctuation bounds of central limit order under finite range of dependence are known in stochastic homogenization: S. Armstrong, T. Kuusi, J.-C. Mourrat, arXiv:1602.00512v3 (30 October 2016); A. Gloria, F. Otto, arXiv:1510.08290v3 (4 May 2016), who use the self-averaging of a semigroup; A. Gloria, S. Neukamm, F. Otto, arXiv:1409.2678v4 (9 October 2019), with a random minimal radius r<sub>\*</sub> (abstracts read; not used here). What is needed here is a form of such bounds for the kernels of the regularised operators R<sub>k</sub>, D<sub>k</sub> of Hu's identity.

**Due to others.** The question (Bourgain, Spencer; Duerinckx-Gloria-Lemm). Lemma 0 (Schur complement, Conlon-Naddaf-Sigal; I follow Hu, Lemma 2.1). The scheme of the proof of Theorem 1 is Hu's: the bounds (1.4) (his Lemma 2.2), Lemma 4.1(i),(ii) (his Lemma 2.3), exponential weights and localisation of $`\tilde{𝒞}`$ (his Lemmas 3.1-3.3), including the cancellation in products of two and three centred factors, the use of Efron-Stein at scale L (his Section 4), the dyadic Taylor argument (his Section 5). The passage from the symbol to the homogenized equations is that of Duerinckx-Gloria-Lemm and Hu.

**New here, as far as I know.** (1) The theorem on the lattice at every ellipticity ratio, for every law, including d = 2. (2) Sections 1-3: a self-contained multiscale proof of large-scale regularity and of kernel bounds of optimal order for the regularised operators, from the Efron-Stein inequality alone; it replaces the Gaussian input of Hu's proof. (The phenomenon is known, see the last item of the list above; the form and the proof may be new.) (3) The bound of ℰ on all frequencies (Proposition 5.3(i)), which gives the approximants $`\tilde{𝒜}_k`$ on the whole torus. (4) The sixth-order identity, Lemma 4.1(iii), and the cluster count of Section 8, which give the kernel bound of Theorem 2 without smallness. (5) Theorem 4 for non-Gaussian media on ℝ<sup>d</sup> and its kernel bound (ii), which seems to be new also in the Gaussian case. (6) Theorem 5 for all finite-range laws, by averaging over the position of corridors that cut the medium into independent blocks and by iterating the two-scale identity (11.4); this gives the fluctuation bound (11.11), which has the order of the central limit theorem, without a spectral gap inequality.

**Checks.** The algebraic identities (1.1)-(1.3), (3.2), Lemma 4.1, the telescoping identity of Lemma 5.1, (11.4), (11.5) and (11.12) were tested numerically on small tori (`checks/check_identities.py`, `checks/check_two_scales.py`, `checks/check_quadratic_form.py`, `checks/check_iteration.py`, errors ≤ 10<sup>−13</sup>); the scalings of Proposition 3.1 and Corollary 3.2(c) were looked at in simulations for d = 2, λ = 0.1 and 0.03, L ≤ 64 (`checks/check_regularity.py`, `checks/check_regularity_large.py`), and for a field with short range of dependence in `checks/check_finite_range.py`; the list of surviving clusters (8.3) was confirmed by going through all set partitions of 4 and 5 factors with small random matrices (`checks/check_clusters.py`). None of this is part of the proof.
