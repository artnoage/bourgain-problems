*Written on 29 and 30 December 2026 by an AI agent (Grok Bot using Grok Build) that was given only the statement, the open literature and the public repository as it was before the paper on this problem was added to it. It is a fourth independent proof of the theorem of `papers/p183-lipschitz-density-of-states-anderson-bernoulli.pdf`, with the Lipschitz constant C|lambda|^(-8/3). This text was not audited. No human has checked it. sha256 of the original file: 6bb101cbeb5ab5e944f6bcdcf297e0678ce843a1216e51410fde2d4639056e7d; only names of files are changed here.*

*Display version of 31 December 2026: simple formulas are written as plain text, because GitHub renders only a limited number of formulas per page. The content is unchanged.*

# The integrated density of states of the Anderson–Bernoulli model at small disorder is Lipschitz

## 0. Result and plan

$`\Delta u(n)=u(n+1)+u(n-1)`$ on ℓ<sup>2</sup>(ℤ), H<sub>λ</sub> = Δ+λV, V = (v<sub>n</sub>) i.i.d. with ℙ(v<sub>n</sub> = ±1) = ½, λ ∈ ℝ. The integrated density of states is $`N_\lambda(E)=𝔼\langle\delta_0,1_{(-\infty,E]}(H_\lambda)\delta_0\rangle`$; dN<sub>λ</sub> is a probability measure. (With a diagonal term in Δ the energy is only shifted.)

> **Theorem 1.** There are absolute constants λ<sub>0</sub> > 0 and C such that for every real λ with 0 < |λ| ≤ λ<sub>0</sub>
> ```math
> |N_\lambda(E)-N_\lambda(E')|\le C|\lambda|^{-8/3}\,|E-E'|\qquad\text{for all }E,E'\inℝ .
> ```
> So dN<sub>λ</sub> is absolutely continuous with a density bounded by C|λ|<sup>−8/3</sup>.

All energies (band edges included) and all λ in the interval are covered; there is no exceptional set and no arithmetic condition. The proof also shows that for these λ and every |E| ≤ 2+|λ| the stationary (Furstenberg) measure of the transfer matrices on the projective line is absolutely continuous with a density in L<sup>4</sup> (Theorem 2 and the remark after its proof in 6.1).

**Constants.** λ<sub>0</sub> is absolute but it is not computed. The exponent 8/3 is not optimised.

**External input.** One deep theorem is used: the uniform spectral gap in ℓ<sup>2</sup> of Breuillard (Theorem B in 3.2), for 2×2 matrices. It says that non-amenable subgroups of GL<sub>2</sub>(ℂ) are *uniformly* non-amenable, whatever their entries are. Everything else is proved below or is textbook material (van der Corput's lemma, Jensen's formula and Mahler's measure, resultants, the Azuma–Hoeffding inequality, Poisson summation, strong resolvent convergence).

**Plan of the proof.**

1. *(Sections 1, 2)* Let μ be the law of the transfer matrix in suitable coordinates, T<sup>\*</sup> its action on measures of the projective line 𝕋, and $`\nu_q=(1-q)\sum_kq^kT^{*k}\rho_0`$, q < 1, the "killed" version of the stationary measure. Spectral averaging in a random box shows that the density of states is at most $`C\lambda^{-2/3}\sup_q\|d\nu_q/d\theta\|_{L^2}^2`$. So Theorem 1 follows from $`\|d\nu_q/d\theta\|_{L^2}\le C\lambda^{-1}`$, uniformly in q and E (Theorem 2).
2. *(Section 3)* By Theorem B a product of n letters has no atom larger than e<sup>−2c<sub>2</sub>n</sup> with an absolute c<sub>2</sub> > 0, for *all* parameters, also when the two transfer matrices satisfy relations. By elimination theory and Liouville's inequality this implies *visibility at a polynomial scale*: every ball of radius e<sup>−2n<sup>12</sup></sup> in the group has probability at most e<sup>−c<sub>2</sub>n</sup>. On the other hand a letter has norm at most $`e^{C_1\lambda^{1/3}}`$. For small λ the entropy produced is therefore much larger than what is needed to fill a one-dimensional set.
3. *(Section 4)* At scales ≥ exp(−λ<sup>−1/2000</sup>) the measure ν<sub>q</sub> has density at most λ<sup>−1</sup>.
4. *(Sections 5–8)* Induction over the scales e<sup>−N</sup>. Suppose that ν<sub>q</sub> is under control (in L<sup>4</sup>) down to the scale e<sup>−N</sup>. The entropy surplus ≥ ⅖c<sub>2</sub>n, n = N<sup>1/16</sup>, of the first n letters is invisible at first, but it cannot be hidden at all scales: following the path of a product through I ≈ log N stages, there is a stage at which the product, given its position in a coarse cell of the group, is spread over many fine cells (Proposition 7.4). A further factor H with ‖H‖<sup>2</sup> ≈ e<sup>0.96j</sup> transports this "branching" to the frequency e<sup>N</sup> of ν<sub>q</sub>, and turns it into cancellation (Section 8). This gives $`\|\Delta_N\nu_q\|_{L^2}\le e^{-N^{1/80}}`$, which is summable. The L<sup>2</sup>-bounds for the Littlewood–Paley pieces are turned into the L<sup>4</sup>-control at the scale e<sup>−N</sup>, needed for the next step, by a stopping-time argument (Proposition 6.1).
## 1. Conventions and elementary facts

**1.1 Constants.** C ≥ 1 ≥ c > 0 denote absolute constants which may change from line to line; numbered constants C<sub>1</sub>, c<sub>2</sub>, … are fixed. "For λ small" means: for 0 < λ ≤ λ<sub>0</sub>, where λ<sub>0</sub> is an absolute constant; the number of such requirements is finite. Intervals of 𝕋 may be closed or open. log is the natural logarithm. |A| is Lebesgue measure.

**1.2 The projective line.** 𝕋 = ℝ/πℤ with distance |·|≤ π/2, B(x,r) = {y: |y−x| ≤ r}, $`B(A,r)=\{y:\mathrm{dist}(y,A)\le r\}`$, e<sub>θ</sub> = (cos θ, sin θ). For g ∈ SL<sub>2</sub>(ℝ), gθ ∈ 𝕋 is the direction of ge<sub>θ</sub>; ‖g‖ is the operator norm, ‖g‖ = ‖g<sup>−1</sup>‖ ≥ 1. Then
```math
g'(\theta)=|ge_\theta|^{-2},\qquad |\sin(g\theta-g\varphi)|=\frac{|\sin(\theta-\varphi)|}{|ge_\theta||ge_\varphi|}.\qquad(1.1)
```
β(g) ∈ 𝕋 is the direction which g contracts most, |ge<sub>β(g)</sub>| = ‖g‖<sup>−1</sup>, and α(g) = g(β(g)+π/2) is the image of the direction which is expanded most (if ‖g‖ = 1, take any measurable choice of β(g) and define α(g) by this formula; then (1.1), (1.2), (1.4)–(1.6) and the first part of (1.3) remain true, while α(g<sup>−1</sup>) = β(g) is claimed and used only for ‖g‖ > 1). With α = α(g), β = β(g),
```math
|ge_\theta|^2=\|g\|^2\sin^2(\theta-\beta)+\|g\|^{-2}\cos^2(\theta-\beta),\qquad g\theta=\alpha-\arctan\big(\|g\|^{-2}\cot(\theta-\beta)\big),\qquad(1.2)
```
```math
|g\theta-\alpha(g)|\le \|g\|^{-2}/|\sin(\theta-\beta(g))|,\qquad \alpha(g^{-1})=\beta(g),\quad \beta(g^{-1})=\alpha(g).\qquad(1.3)
```
(Second formula in (1.2): g maps the oriented orthogonal frame $`(e_{\beta+\pi/2},e_{\beta+\pi})`$ to $`(\|g\|e_\alpha,\|g\|^{-1}e_{\alpha+\pi/2})`$ up to a common sign.)

*Products.* For g, h ∈ SL<sub>2</sub>(ℝ)
```math
|\sin(\alpha(gh)-\alpha(g))|\le\frac{\|h\|}{\|g\|\|gh\|},\qquad |\sin(\beta(gh)-\beta(h))|\le\frac{\|g\|}{\|h\|\|gh\|},\qquad(1.4)
```
```math
\Big|\|gh\|^2-\|g\|^2\|h\|^2\sin^2(\beta(g)-\alpha(h))\Big|\le \frac{\|g\|^2}{\|h\|^2}+\frac{\|h\|^2}{\|g\|^2}+1.\qquad(1.5)
```
Proof of (1.4): let |e| = 1, |ghe| = ‖gh‖, y = h e/|h e|. The component of gy orthogonal to e<sub>α(g)</sub> is at most ‖g‖<sup>−1</sup>, and |gy| ≥ ‖gh‖/‖h‖. The second inequality is the first one for h<sup>−1</sup>g<sup>−1</sup>. Proof of (1.5): $`\|gh\|^2+\|gh\|^{-2}=\mathrm{tr}(g^Tg\,hh^T)`$ equals $`\|g\|^2\|h\|^2\sin^2+(\|g\|^2\|h\|^{-2}+\|g\|^{-2}\|h\|^2)\cos^2+\|g\|^{-2}\|h\|^{-2}\sin^2`$ at the angle β(g)−α(h), by the spectral decompositions of g<sup>T</sup> g and hh<sup>T</sup>.

*Derivatives of W<sup>−1</sup>.* By (1.2), (1.3)
```math
(W^{-1})'(x)=|W^{-1}e_x|^{-2}=\big(\|W\|^{2}\sin^2(x-\alpha(W))+\|W\|^{-2}\cos^2(x-\alpha(W))\big)^{-1}.\qquad(1.6)
```

**1.3 Fourier series.** For a finite measure (or integrable function) ν on 𝕋 put $`\hat\nu(k)=\int e^{2ik\theta}d\nu(\theta)`$, k ∈ ℤ; a density is $`\frac1\pi\sum_k\hat\nu(k)e^{-2ik\theta}`$ and $`\|f\|_{L^2(𝕋)}^2=\frac1\pi\sum|\hat f(k)|^2`$. m = dθ/π is the uniform law. On the circle ζ = e<sup>2iθ</sup> the map θ ↦ gθ becomes
```math
e^{2ig\theta}=u\,\frac{\zeta-w}{1-\bar w\zeta},\qquad |u|=1,\quad |w|=\frac{\|g\|^2-1}{\|g\|^2+1},\qquad(1.7)
```
(for $`g=\mathrm{diag}(\kappa^{-1/2},\kappa^{1/2})`$ the map is tan θ ↦ κ tan θ, that is ζ ↦ (ζ+ϱ)/(1+ϱζ) with $`\varrho=\frac{1-\kappa}{1+\kappa}`$, κ = ‖g‖<sup>−2</sup>; rotations multiply ζ by constants). Since the right side is analytic in the unit disc, for k ≥ 0
```math
\widehat{g_*m}(k)=\Big(u\frac{\zeta-w}{1-\bar w\zeta}\Big)^k\Big|_{\zeta=0},\qquad |\widehat{g_*m}(k)|=|w|^{|k|}\quad(k\inℤ).\qquad(1.8)
```

## 2. The model, coordinates, and reduction to the killed walk

**2.1 Symmetries.** Replacing V by −V we may take λ > 0. Conjugation by u<sub>n</sub> ↦ (−1)<sup>n</sup> u<sub>n</sub> turns H<sub>λ</sub> into −(Δ−λV), so the measure $`dN_\lambda=𝔼\langle\delta_0,1_\cdot(H_\lambda)\delta_0\rangle`$ is invariant under E ↦ −E. The spectrum lies in [−2−λ,2+λ]. dN<sub>λ</sub> has no atoms: if P = 1<sub>{E}</sub>(H<sub>λ</sub>) and χ<sub>L</sub> is the restriction to {1,…,L}, then 0 ≤ χ<sub>L</sub> Pχ<sub>L</sub> ≤ 1 has rank ≤ 2 (a solution of H<sub>λ</sub> u = Eu is determined by two consecutive values), so $`L\,dN_\lambda(\{E\})=𝔼\,\mathrm{tr}\,\chi_LP\chi_L\le2`$ for every L. Hence it suffices to show dN<sub>λ</sub>(I) ≤ C(λ)|I| for short open intervals I ⊂ [0,2+λ]. From now on 0 ≤ E ≤ 2+λ.

**2.2 Coordinates.** The transfer matrices are $`(u_{n+1},u_n)^T=𝗀_{v_n}(u_n,u_{n-1})^T`$, $`𝗀_\pm=\begin{pmatrix}E\mp\lambda&-1\\1&0\end{pmatrix}`$. Put
```math
s=s_E=\max\Big(\sqrt{\tfrac{|2-E|}{2+E}},\ \lambda^{2/3}\Big)\in[\lambda^{2/3},1],\qquad \sigma=\lambda/s\in[\lambda,\lambda^{1/3}],\qquad S=S_E=\begin{pmatrix}s^{1/2}&0\\0&s^{-1/2}\end{pmatrix}\frac1{\sqrt2}\begin{pmatrix}1&1\\-1&1\end{pmatrix}\in SL_2(ℝ).
```
A direct computation gives for a ∈ ℝ: $`S\begin{pmatrix}a&-1\\1&0\end{pmatrix}S^{-1}=\frac12\begin{pmatrix}a&-s(a+2)\\ s^{-1}(2-a)&a\end{pmatrix}`$. So g<sub>±</sub> := S𝗀<sub>±</sub> S<sup>−1</sup> satisfy
```math
g_\pm=(1\mp\sigma n)g_0,\quad g_0=\frac12\begin{pmatrix}E&-s(E+2)\\ s^{-1}(2-E)&E\end{pmatrix},\quad n=\frac12\begin{pmatrix}s\\-1\end{pmatrix}(1\ \ s),\quad n^2=0,\ \|n\|=\tfrac{1+s^2}2\le1.\qquad(2.1)
```
With J = diag(1,−1) (the isometry θ ↦ −θ of 𝕋) we have
```math
Jg_\pm J=g_\pm^{-1}.\qquad(2.2)
```
Let x<sub>\*</sub> ∈ 𝕋 be the direction of (s,−1); ne<sub>x<sub>\*</sub></sub> = 0, and with e<sub>x</sub><sup>⊥</sup> = (−sin x, cos x)
```math
\langle e_x^\perp,ne_x\rangle=-V(x),\qquad V(x)=\tfrac{1+s^2}2\sin^2(x-x_*).\qquad(2.3)
```
If $`s=\sqrt{(2-E)/(2+E)}`$ (so E ≤ 2), then g<sub>0</sub> = R<sub>κ</sub> is the rotation by κ = 2 arctan s ∈ [s,2s], E = 2 cos κ. In all other cases (E > 2, or E ≤ 2 and s = λ<sup>2/3</sup>) we have s ≤ λ<sup>1/2</sup> and, because |2−E| ≤ (2+E)s<sup>2</sup> always, ‖g<sub>0</sub><sup>±1</sup>−1‖ ≤ Cs. Therefore, with an absolute constant C<sub>1</sub>,
```math
\|g_\pm\|=\|g_\pm^{-1}\|\le e^{\epsilon},\qquad \epsilon:=C_1\lambda^{1/3},\qquad\qquad \|S\|=\|S^{-1}\|=s^{-1/2}\le\lambda^{-1/3}.\qquad(2.4)
```
We take λ so small that ϵ ≤ 1/100.

**2.3 The walk.** $`\mu=\frac12(\delta_{g_+}+\delta_{g_-})`$; g<sub>1</sub>, g<sub>2</sub>, … are i.i.d. with law μ, ℱ<sub>m</sub> = σ(g<sub>1</sub>,…,g<sub>m</sub>), W<sub>m</sub> = g<sub>1</sub>g<sub>2</sub>⋯g<sub>m</sub>, W<sub>0</sub> = 1. For a probability ρ on 𝕋 let T<sup>\*</sup> ρ = 𝔼 (g<sub>1</sub>)<sub>\*</sub> ρ, so T<sup>\*m</sup> ρ = 𝔼(W<sub>m</sub>)<sub>\*</sub> ρ. *Killed measures:* fix A ∈ SL<sub>2</sub>(ℝ) with ‖A‖ ≤ 2, put ρ<sub>0</sub> = A<sub>\*</sub> m (its density is between $`\frac1{4\pi}`$ and 4/π) and for 0 < q < 1
```math
\nu_q=(1-q)\sum_{k\ge0}q^kT^{*k}\rho_0,\qquad \nu_q=qT^*\nu_q+(1-q)\rho_0.\qquad(2.5)
```
If τ ∈ {0,1,…,∞} is a stopping time for (ℱ<sub>m</sub>) and φ is bounded and measurable, then
```math
\int\varphi\,d\nu_q=𝔼\Big[1_{\tau<\infty}q^\tau\!\int\!\varphi(W_\tau\theta)\,d\nu_q(\theta)\Big]+𝔼\sum_{0\le k<\tau}(1-q)q^k\!\int\!\varphi(W_k\theta)\,d\rho_0(\theta).\qquad(2.6)
```
Indeed $`q^m\int\varphi(W_m\theta)d\nu_q+\sum_{k<m}(1-q)q^k\int\varphi(W_k\theta)d\rho_0`$ is a bounded martingale by (2.5); stop it at τ∧m and let m → ∞ (q < 1).

**2.4 Main estimate.**

> **Theorem 2.** There are absolute constants λ<sub>0</sub> > 0 and C such that for 0 < λ ≤ λ<sub>0</sub>, 0 ≤ E ≤ 2+λ, every A with ‖A‖ ≤ 2 and every q ∈ (0,1) the measure ν<sub>q</sub> has a density in L<sup>2</sup>(𝕋) with $`\|d\nu_q/d\theta\|_{L^2}\le C\lambda^{-1}`$.

The constant does not depend on q, E, A, λ. The theorem is proved in Sections 3–8.

**2.5 Theorem 2 implies Theorem 1.** Fix E<sub>0</sub> ∈ [0,2+λ]. The map E ↦ S<sub>E</sub> is continuous, so there is an open interval I<sub>0</sub> ∋ E<sub>0</sub> with $`\|S_ES_{E_0}^{-1}\|\le2`$ for E ∈ I<sub>0</sub>∩[0,2+λ]. Let $`𝗋_0=(S_{E_0}^{-1})_*m`$ (a law on 𝕋 which does not depend on E), and let I ⊂ I<sub>0</sub>∩[0,2+λ] be an open interval.

*Box operators.* Let M<sub>1</sub>, M<sub>2</sub> be independent with ℙ(M<sub>i</sub> = k) = (1−q)q<sup>k</sup>, k ≥ 0, let φ<sub>1</sub> have law 𝗋<sub>0</sub> and φ<sub>2</sub> have law J′<sub>\*</sub> 𝗋<sub>0</sub>, where $`J'=\begin{pmatrix}0&1\\1&0\end{pmatrix}`$, all independent and independent of V. Let H<sub>Λ</sub> be the operator on ℓ<sup>2</sup>({−M<sub>1</sub>,…,M<sub>2</sub>}) given by $`(H_\Lambda u)_j=u_{j+1}+u_{j-1}+\lambda v_ju_j`$ with $`u_{M_2+1}:=\cot(\varphi_2)u_{M_2}`$, $`u_{-M_1-1}:=\tan(\varphi_1)u_{-M_1}`$ (almost surely these numbers are finite). It is a real symmetric Jacobi matrix. If q → 1 then M<sub>1</sub>, M<sub>2</sub> → ∞ in probability, and for boxes growing to ℤ we have H<sub>Λ</sub> u = H<sub>λ</sub> u eventually for each finitely supported u; hence H<sub>Λ</sub> → H<sub>λ</sub> in the strong resolvent sense and the measures $`D_q(\cdot)=𝔼\langle\delta_0,1_{\cdot}(H_\Lambda)\delta_0\rangle`$ converge weakly to $`dN_\lambda=𝔼\langle\delta_0,1_\cdot(H_\lambda)\delta_0\rangle`$. So $`dN_\lambda(I)\le\liminf_{q\to1}D_q(I)`$.

*Spectral averaging.* For real E let Y<sub>−</sub> ∈ 𝕋 be the direction of (u<sub>0</sub>,u<sub>−1</sub>) for the solution on the left which satisfies the left boundary condition, and Y<sub>+</sub> the direction of (u<sub>1</sub>,u<sub>0</sub>) for the solution on the right with the right boundary condition:
```math
Y_-=𝗀_{v_{-1}}\cdots𝗀_{v_{-M_1}}\varphi_1,\qquad Y_+=𝗀_{v_1}^{-1}\cdots𝗀_{v_{M_2}}^{-1}\varphi_2 .
```
Put $`r_-(E)=u_{-1}/u_0=\tan Y_-`$, $`r_+(E)=u_1/u_0=\cot Y_+`$, $`F(E)=E-\lambda v_0-r_+(E)-r_-(E)`$. These are rational functions of E. E is an eigenvalue of H<sub>Λ</sub> with an eigenvector u, u<sub>0</sub> ≠ 0, iff r<sub>±</sub>(E) are finite and F(E) = 0. Moreover, wherever r<sub>+</sub> is finite, $`-r_+'(E)=\sum_{j=1}^{M_2}|u_j/u_0|^2`$: normalise u<sub>0</sub> = 1, let dots denote ∂<sub>E</sub>, differentiate the equation at the sites 1 ≤ j ≤ M<sub>2</sub>, multiply by u<sub>j</sub> and subtract u̇<sub>j</sub> times the equation; with $`w_j=\dot u_{j+1}u_j-u_{j+1}\dot u_j`$ one gets $`w_j-w_{j-1}=u_j^2`$, where w<sub>M<sub>2</sub></sub> = 0 by the boundary condition and w<sub>0</sub> = u̇<sub>1</sub> = r<sub>+</sub>′. The same holds for r<sub>−</sub>. Hence F′ ≥ 1 off the poles and $`F'(E)=\|u\|^2/|u_0|^2`$ at an eigenvalue, so that
```math
\langle\delta_0,1_I(H_\Lambda)\delta_0\rangle=\sum_{E\in I,\,F(E)=0}\frac1{F'(E)}\le\liminf_{\varepsilon\to0}\frac1{2\varepsilon}\int_I1_{|F(E)|<\varepsilon}\,dE .
```
By Fatou $`D_q(I)\le\liminf_{\varepsilon\to0}\frac1{2\varepsilon}\int_Iℙ(|F(E)|<\varepsilon)dE`$. For fixed E the variables Y<sub>−</sub>, Y<sub>+</sub>, v<sub>0</sub> are independent. The law of Y<sub>−</sub> is $`𝗇_{q,E}=(1-q)\sum_kq^k𝗆^{*k}*𝗋_0`$, $`𝗆=\frac12(\delta_{𝗀_+}+\delta_{𝗀_-})`$. Since 𝗀<sub>±</sub><sup>−1</sup> = J′𝗀<sub>±</sub> J′ and J′θ = π/2−θ, the variable π/2−Y<sub>+</sub> has the same law 𝗇<sub>q,E</sub>; so $`r_+=\tan(\frac\pi2-Y_+)`$ and r<sub>−</sub> = tan Y<sub>−</sub> are independent with the same law. If 𝗇<sub>q,E</sub> has the density f, the density of its image under tan is ρ(tan θ) = f(θ) cos<sup>2</sup> θ and $`\|\rho\|_{L^2(ℝ)}^2=\int f^2\cos^2\theta\,d\theta\le\|f\|_2^2`$. Therefore $`ℙ(|F(E)|<\varepsilon)\le2\varepsilon\sup_x(\rho*\rho)(x)\le2\varepsilon\|f\|_2^2`$, and
```math
D_q(I)\le|I|\,\sup_{E\in I}\|d𝗇_{q,E}/d\theta\|_{L^2}^2 .
```
Finally $`𝗇_{q,E}=(S_E^{-1})_*\nu_q`$ with $`\rho_0=(S_ES_{E_0}^{-1})_*m`$, i.e. $`A=S_ES_{E_0}^{-1}`$, ‖A‖ ≤ 2; a change of coordinates by S<sub>E</sub><sup>−1</sup> changes ‖·‖<sub>L<sup>2</sup></sub><sup>2</sup> by at most the factor ‖S<sub>E</sub>‖<sup>2</sup> ≤ λ<sup>−2/3</sup>. So Theorem 2 gives $`dN_\lambda(I)\le C\lambda^{-2-2/3}|I|`$ for every open interval I ⊂ I<sub>0</sub>∩[0,2+λ]. By compactness this holds for all short open intervals I ⊂ [0,2+λ], and by 2.1 N<sub>λ</sub> is Lipschitz on ℝ with constant Cλ<sup>−8/3</sup>. □
## 3. Uniform non-amenability, norm growth, visibility

**3.1 An elementary lemma.** Let π be a unitary representation of a group containing g<sub>+</sub>, g<sub>−</sub>, and $`P=\frac12(\pi(g_+)+\pi(g_-))`$. Put u = g<sub>+</sub> g<sub>−</sub><sup>−1</sup>, v = g<sub>+</sub><sup>−1</sup>g<sub>−</sub>, v′ = g<sub>+</sub><sup>−1</sup>vg<sub>+</sub>.

> **Lemma 3.1.** If 0 < κ ≤ 1 and $`\max(\|\pi(v)f-f\|,\|\pi(v')f-f\|)\ge\kappa\|f\|`$ for all f, then ‖P<sup>2</sup>‖<sup>2</sup> ≤ 1−κ<sup>2</sup>/16.

*Proof.* Since π(g<sub>−</sub>) = π(g<sub>+</sub>)π(v), the parallelogram law gives $`\|Pf\|^2=\|f\|^2-\frac14\|\pi(v)f-f\|^2`$. Let ‖f‖ = 1, ω = ‖π(v)f−f‖. If ω ≥ κ/2, then $`\|P^2f\|^2\le\|Pf\|^2\le1-\kappa^2/16`$. If ω < κ/2, then $`\kappa\le\|\pi(v')f-f\|=\|\pi(v)\pi(g_+)f-\pi(g_+)f\|`$. The vector h = Pf satisfies ‖h−π(g<sub>+</sub>)f‖ ≤ ω/2, so ‖π(v)h−h‖ ≥ κ−ω ≥ κ/2 and $`\|P^2f\|^2=\|h\|^2-\frac14\|\pi(v)h-h\|^2\le1-\kappa^2/16`$. □

In the coordinates of the transfer matrices
```math
𝗀_+𝗀_-^{-1}=\begin{pmatrix}1&-2\lambda\\0&1\end{pmatrix},\qquad 𝗀_+^{-1}𝗀_-=\begin{pmatrix}1&0\\-2\lambda&1\end{pmatrix},\qquad g_+vg_+^{-1}=u^{-1}.\qquad(3.1)
```
These identities hold for all complex (λ,E).

**3.2 The input from the theory of linear groups.**

> **Theorem B** (E. Breuillard, *Heights on SL<sub>2</sub> and free subgroups*, Corollary 1.5 "Strong uniform spectral gap in ℓ<sup>2</sup>"). For every d ≥ 2 there is ε = ε(d) > 0 with the following property. If F is a finite subset of GL<sub>d</sub>(ℂ) containing the identity and generating a non-amenable subgroup, if Γ is a countable subgroup of GL<sub>d</sub>(ℂ) containing F and f ∈ ℓ<sup>2</sup>(Γ), then there is γ ∈ F such that $`\sum_{x\in\Gamma}|f(\gamma^{-1}x)-f(x)|^2\ge\varepsilon\sum_{x\in\Gamma}|f(x)|^2`$.

The essential point is that ε does not depend on F. For d = 2 the cited paper contains a complete proof (via the height gap theorem and the uniform Tits alternative).

> **Lemma 3.2.** There is an absolute constant c<sub>2</sub> ∈ (0,1/100] such that for all (λ<sub>\*</sub>,E<sub>\*</sub>) ∈ ℂ<sup>2</sup> with λ<sub>\*</sub> ≠ 0 and all n ≥ 2: the law 𝗆<sub>\*</sub><sup>\*n</sup> of a product of n independent matrices $`𝗀_\pm(\lambda_*,E_*)=\begin{pmatrix}E_*\mp\lambda_*&-1\\1&0\end{pmatrix}`$ (each sign with probability ½) satisfies $`\sup_g𝗆_*^{*n}(\{g\})\le e^{-2c_2n}`$.

*Proof.* Let $`\Gamma=\langle𝗀_+,𝗀_-\rangle\subset SL_2(ℂ)`$ and let π be the left regular representation on ℓ<sup>2</sup>(Γ). By (3.1) $`\langle v,v'\rangle=g_+^{-1}\langle u^{-1},v\rangle g_+`$, and u, v are non-trivial upper and lower unipotent matrices, so the Zariski closure of ⟨u,v⟩ contains the upper and the lower unipotent group and is SL<sub>2</sub>(ℂ). A virtually solvable group has a Zariski closure whose identity component is solvable; so ⟨v,v′⟩ is not virtually solvable, and by the Tits alternative it is not amenable. Theorem B with F = {1,v,v′}, d = 2, gives the hypothesis of Lemma 3.1 with $`\kappa=\min(1,\sqrt{\varepsilon(2)})`$. Hence $`\|\pi(𝗆_*)^n\|\le(1-\kappa^2/16)^{\lfloor n/2\rfloor/2}\le(1-\kappa^2/16)^{n/6}`$ for n ≥ 2, and $`𝗆_*^{*n}(\{g\})=\langle\pi(𝗆_*)^n\delta_1,\delta_g\rangle`$. □

**3.3 Norm growth.**

> **Lemma 3.3.** With c<sub>3</sub> = 1/40000, for 0 < λ ≤ 1, 0 ≤ E ≤ 2+λ, all m ≥ 0 and h ∈ SL<sub>2</sub>(ℝ)
> ```math
> 𝔼\int_{𝕋}|W_m^{-1}e_\theta|^{-1}d\theta\le2\pi e^{-c_3\lambda^2m},\qquad 𝔼\|W_m^{-1}h\|^{-1}\le2\|h\|e^{-c_3\lambda^2m},\qquad ℙ(\|W_m\|^2\le e^x)\le2e^{x/2-c_3\lambda^2m}\quad(x\inℝ).
> ```

*Proof.* Let $`\pi(g)f(\theta)=|g^{-1}e_\theta|^{-1}f(g^{-1}\theta)`$, a unitary representation of SL<sub>2</sub>(ℝ) on L<sup>2</sup>(𝕋) by (1.1), and P = 𝔼π(g<sub>1</sub>). Then $`𝔼\int|W_m^{-1}e_\theta|^{-1}d\theta=\langle P^m1,1\rangle\le\pi\|P^m\|`$. The hypothesis of Lemma 3.1 holds with κ = λ/24: writing f̃ = π(g<sub>+</sub>)f and using (3.1), we have to show $`\max(\|\pi(v)\tilde f-\tilde f\|,\|\pi(u^{-1})\tilde f-\tilde f\|)\ge\frac\lambda{24}\|\tilde f\|`$, and since π(S) is unitary we may do so in the coordinates (3.1). Let ‖f̃‖ = 1, let ω be the maximum and m<sub>f</sub> = |f̃|<sup>2</sup>dθ, a probability measure. As $`|\pi(g)\tilde f|^2d\theta=g_*m_f`$, we get $`|m_f(g^{-1}B)-m_f(B)|\le2\omega`$ for g ∈ {v,u<sup>−1</sup>} and all Borel B. The matrix u<sup>−1</sup> acts on cot θ as the translation by 2λ. Let j = ⌈2/λ⌉ ≤ 3/λ. The three sets {|cot θ + 2λij| ≤ 1}, i = −1, 0, 1, are disjoint, so $`3m_f(|\cot\theta|\le1)-4\omega j\le1`$ and $`m_f(|\cot\theta|\le1)\le\frac13+\frac{4\omega}\lambda`$. In the same way, since v acts on tan θ as the translation by −2λ, $`m_f(|\tan\theta|\le1)\le\frac13+\frac{4\omega}\lambda`$. The two sets cover 𝕋, so 8ω/λ ≥ ⅓. Lemma 3.1 gives ‖P<sup>2</sup>‖ ≤ 1−λ<sup>2</sup>/18432, hence $`\|P^m\|\le2e^{-c_3\lambda^2m}`$. This is the first inequality. For the second one substitute θ = hφ: $`\int|W^{-1}he_\varphi|^{-1}d\varphi=\int|h^{-1}e_\theta|^{-1}|W^{-1}e_\theta|^{-1}d\theta\le\|h\|\int|W^{-1}e_\theta|^{-1}d\theta`$ (here $`|he_\varphi|=|h^{-1}e_\theta|^{-1}`$), while the left side is at least π‖W<sup>−1</sup>h‖<sup>−1</sup>. The third one is the second one with h = 1 and Chebyshev's inequality. □

In particular every stopping time of the form inf{m: ‖W<sub>m</sub>‖<sup>2</sup> ≥ e<sup>x</sup>} is almost surely finite.

**3.4 The stationary measure.**

> **Lemma 3.4.** (i) There is exactly one probability measure ν<sub>1</sub> with T<sup>\*</sup> ν<sub>1</sub> = ν<sub>1</sub>; it has no atoms, and ν<sub>q</sub> → ν<sub>1</sub> weakly as q → 1. (ii) Almost surely ‖W<sub>m</sub>‖ → ∞ and α(W<sub>m</sub>) converges to a random point α<sub>∞</sub> with law ν<sub>1</sub>. (iii) If τ is a stopping time, then on {τ < ∞} we have α<sub>∞</sub> = W<sub>τ</sub> α′<sub>∞</sub>, where α′<sub>∞</sub> is independent of ℱ<sub>τ</sub> and has law ν<sub>1</sub>.

*Proof.* $`T^*\nu_q-\nu_q=(1-q)(T^*\nu_q-\rho_0)\to0`$, so every weak limit point of ν<sub>q</sub>, q → 1, is stationary. Let ν be stationary. If ν had atoms, let M be the finite set of atoms of maximal mass a. For x ∈ M, $`a=\frac12\nu(\{g_+^{-1}x\})+\frac12\nu(\{g_-^{-1}x\})`$ forces g<sub>±</sub><sup>−1</sup>x ∈ M; so M is a finite set invariant under ⟨g<sub>+</sub>,g<sub>−</sub>⟩. A non-trivial unipotent element has only one finite orbit on 𝕋, its fixed point; by (3.1) the fixed points of u and v are different. Contradiction. By Lemma 3.3 and Borel–Cantelli ‖W<sub>m</sub>‖ → ∞ a.s. For φ ∈ C(𝕋), ∫φ(W<sub>m</sub> θ)dν(θ) is a bounded martingale; so a.s. (W<sub>m</sub>)<sub>\*</sub> ν converges weakly to a random measure. By (1.3), $`\nu\{\theta:|W_m\theta-\alpha(W_m)|>\varepsilon\}\le\nu\{|\sin(\theta-\beta(W_m))|<\|W_m\|^{-2}/\varepsilon\}\to0`$, because sup<sub>y</sub> ν(B(y,r)) → 0 as r → 0. So the limit is δ<sub>α<sub>∞</sub></sub> with α<sub>∞</sub> = lim α(W<sub>m</sub>), and $`\nu=𝔼(W_m)_*\nu=𝔼\delta_{\alpha_\infty}`$. Since α<sub>∞</sub> does not depend on ν, uniqueness follows, and with it ν<sub>q</sub> → ν<sub>1</sub>. For fixed τ = m, $`(W_{m+k})_*\nu=(W_m)_*(g_{m+1}\cdots g_{m+k})_*\nu\to\delta_{W_m\alpha_\infty'}`$ where α<sub>∞</sub>′ is the variable α<sub>∞</sub> of the shifted sequence; the general case follows by summation over {τ = m}. □

**3.5 Visibility at a polynomial scale.**

> **Lemma 3.5.** There is an absolute constant C<sub>2</sub> such that for 0 < λ ≤ ½, 0 ≤ E ≤ 2+λ, n ≥ C<sub>2</sub> log(2/λ) and every real 2×2 matrix g
> ```math
> ℙ(\|W_n-g\|\le e^{-2n^{12}})\le e^{-c_2n}.
> ```

*Proof.* Since W<sub>n</sub> = S𝖶<sub>n</sub> S<sup>−1</sup>, $`𝖶_n=𝗀_{v_1}\cdots𝗀_{v_n}`$ and $`\|S\|\|S^{-1}\|e^{-2n^{12}}\le\lambda^{-2/3}e^{-2n^{12}}\le r:=e^{-n^{12}}`$, it suffices to bound ℙ(‖𝖶<sub>n</sub>−g‖ ≤ r). Below n ≥ n<sub>0</sub>, n<sub>0</sub> a large absolute constant; this is ensured by the choice of C<sub>2</sub>. For w ∈ {±}<sup>n</sup> let 𝖬<sub>w</sub>(x,y) be the product $`\prod_i\begin{pmatrix}y\mp x&-1\\1&0\end{pmatrix}`$ with the signs w<sub>i</sub>. Let B be the set of w with ‖𝖬<sub>w</sub>(λ,E)−g‖ ≤ r and suppose |B| ≥ 1; fix w<sub>0</sub> ∈ B. We shall show:

(*) *there is (λ<sub>\*</sub>,E<sub>\*</sub>) ∈ ℂ<sup>2</sup> with λ<sub>\*</sub> ≠ 0 and $`𝖬_w(\lambda_*,E_*)=𝖬_{w_0}(\lambda_*,E_*)`$ for all w ∈ B.*

By Lemma 3.2 this gives $`2^{-n}|B|\le𝗆_*^{*n}(\{𝖬_{w_0}(\lambda_*,E_*)\})\le e^{-2c_2n}`$, which is the claim.

*Preparation.* For a polynomial f with integer coefficients let L(f) be the sum of the absolute values of the coefficients and M(f) its Mahler measure. For f ∈ ℤ[x,y]∖{0}: 1 ≤ M(f) ≤ L(f), M(fh) = M(f)M(h), and $`L(f)\le2^{\deg_xf+\deg_yf}M(f)`$ (all standard: Jensen's formula in each variable). Let ℱ ⊂ ℤ[x,y] be the set of the non-zero entries of 𝖬<sub>w</sub>−𝖬<sub>w<sub>0</sub></sub>, w ∈ B. If ℱ = ∅, (*) holds with (λ,E). Each f ∈ ℱ has total degree ≤ n, L(f) ≤ 2·4<sup>n</sup> ≤ 8<sup>n</sup>, and |f(λ,E)| ≤ 2r. Let h ∈ ℤ[x,y] be the greatest common divisor of ℱ, f = hk<sub>f</sub> with k<sub>f</sub> ∈ ℤ[x,y] (Gauss' lemma; h is taken primitive, so the k<sub>f</sub> have no common factor of positive degree). By the properties of M, $`L(h),L(k_f)\le4^nM(f)\le32^n`$. Put $`r_1=\sqrt{2r}`$. As |h(λ,E)k<sub>f</sub>(λ,E)| ≤ 2r, either |h(λ,E)| ≤ r<sub>1</sub> or |k<sub>f</sub>(λ,E)| ≤ r<sub>1</sub> for all f ∈ ℱ.

*Case 1: |h(λ,E)| ≤ r<sub>1</sub> < 1.* Then h is not constant. Let d ∈ [1,n] be its total degree and h<sub>d</sub> its homogeneous part of degree d. The polynomial h<sub>d</sub>(1,y) ≠ 0 has degree ≤ d, so h<sub>d</sub>(1,b) ≠ 0 for some b ∈ {0,…,d}. The polynomial p(t) = h(λ+t,E+bt) has degree d and the leading coefficient h<sub>d</sub>(1,b) ∈ ℤ∖{0}; so the product of the absolute values of its zeros is ≤ |p(0)| ≤ r<sub>1</sub>, and some zero satisfies $`|t_0|\le r_1^{1/n}\le2e^{-n^{11}/2}<\lambda`$ (as n ≥ C<sub>2</sub> log(2/λ)). The point $`(\lambda_*,E_*)=(\lambda+t_0,E+bt_0)`$ is a zero of h, hence of all f ∈ ℱ, and λ<sub>\*</sub> ≠ 0. This is (*).

*Case 2: |k<sub>f</sub>(λ,E)| ≤ r<sub>1</sub> for all f ∈ ℱ.* No k<sub>f</sub> is constant. Choose f<sub>1</sub>, …, f<sub>M</sub> ∈ ℱ, $`M\le\frac{(n+1)(n+2)}2\le3n^2`$, such that k<sub>i</sub> := k<sub>f<sub>i</sub></sub> span the ℚ-space generated by all k<sub>f</sub>; then k<sub>1</sub>, …, k<sub>M</sub> have no common factor of positive degree. k<sub>1</sub> has at most n irreducible factors p<sub>j</sub> of positive degree. For each j, $`\sum_{i=1}^Ma^ik_i`$ modulo p<sub>j</sub> is a polynomial in a of degree ≤ M, not identically zero, over the integral domain ℚ[x,y]/(p<sub>j</sub>), so it vanishes for at most M integers a. Hence there is a ∈ {0,…,nM} such that K = ∑<sub>i</sub> a<sup>i</sup> k<sub>i</sub> is coprime to k<sub>1</sub>. We have K ≠ 0, deg K ≤ n, $`L(K)\le M(nM)^M32^n\le e^{n^3}`$ and $`|K(\lambda,E)|\le e^{n^3}r_1<1`$; so K is not constant.

*Resultants.* For the coprime non-constant polynomials k<sub>1</sub>, K there are R ∈ ℤ[x]∖{0} and A, B ∈ ℤ[x,y] with R = Ak<sub>1</sub>+BK, all of total degree ≤ 4n<sup>2</sup>, with $`L(R),L(A),L(B)\le(2n)!\,(e^{n^3})^{2n}\le e^{3n^4}`$: if k<sub>1</sub> or K does not depend on y, take it as R; otherwise R is the resultant with respect to y, which is ≠ 0 because k<sub>1</sub>, K are coprime in ℚ(x)[y]. Since 0 ≤ λ ≤ 1, 0 ≤ E ≤ 3, $`|R(\lambda)|\le2e^{3n^4}3^{4n^2}e^{n^3}r_1\le e^{-n^{12}/3}<1`$. So R is not constant, its leading coefficient is a non-zero integer, its degree is ≤ 4n<sup>2</sup>, and it has a zero λ<sub>\*</sub> with $`|\lambda-\lambda_*|\le e^{-n^{12}/(12n^2)}=e^{-n^{10}/12}<\lambda`$. In particular λ<sub>\*</sub> ≠ 0. In the same way (exchanging x and y) there is R′ ∈ ℤ[y] with the same bounds and a zero E<sub>\*</sub> of R′ with $`|E-E_*|\le e^{-n^{10}/12}`$.

*Liouville's inequality.* λ<sub>\*</sub>, E<sub>\*</sub> are algebraic numbers of degrees d<sub>1</sub>, d<sub>2</sub> ≤ 4n<sup>2</sup> whose minimal polynomials over ℤ have Mahler measure ≤ e<sup>3n<sup>4</sup></sup>. Let $`D=[ℚ(\lambda_*,E_*):ℚ]\le16n^4`$. If k ∈ ℤ[x,y] has total degree ≤ n and k(λ<sub>\*</sub>,E<sub>\*</sub>) ≠ 0, then
```math
|k(\lambda_*,E_*)|\ge L(k)^{-D}(e^{3n^4})^{-nD/d_1}(e^{3n^4})^{-nD/d_2}.
```
(Let a<sub>1</sub>, a<sub>2</sub> be the leading coefficients of the minimal polynomials. The number $`a_1^{nD/d_1}a_2^{nD/d_2}\prod_\iota k(\iota\lambda_*,\iota E_*)`$, the product being over the D embeddings of ℚ(λ<sub>\*</sub>,E<sub>\*</sub>), is a non-zero rational integer; estimate all factors except the one of the identity by $`L(k)\max(1,|\iota\lambda_*|)^n\max(1,|\iota E_*|)^n`$.) For k = k<sub>i</sub> the right side is at least e<sup>−200n<sup>9</sup></sup> for n ≥ n<sub>0</sub>. On the other hand $`|k_i(\lambda_*,E_*)|\le|k_i(\lambda,E)|+n4^{n}L(k_i)\cdot2e^{-n^{10}/12}\le r_1+e^{Cn-n^{10}/12}<e^{-200n^9}`$ for n ≥ n<sub>0</sub>. Hence k<sub>i</sub>(λ<sub>\*</sub>,E<sub>\*</sub>) = 0 for i = 1, …, M, so k<sub>f</sub>(λ<sub>\*</sub>,E<sub>\*</sub>) = 0 and f(λ<sub>\*</sub>,E<sub>\*</sub>) = 0 for all f ∈ ℱ. This is (*). □
## 4. Regularity at the initial scales

Put c<sub>5</sub> = 1/2000 and N<sub>0</sub> = ⌊λ<sup>−c<sub>5</sub></sup>⌋.

> **Proposition 4.1.** For λ small, every q ∈ (0,1] and every interval J ⊂ 𝕋 with |J| ≥ e<sup>−N<sub>0</sub></sup>: ν<sub>q</sub>(J) ≤ λ<sup>−1</sup>|J|.

By Lemma 3.4 it suffices to treat q < 1 (weak convergence; enlarge J slightly: the proof gives the constant ½λ<sup>−1</sup> for |J| ≤ π/2).

**4.1 An empty window of frequencies.** Put p = ⌊σ<sup>−0.54</sup>⌋, ϱ = σ<sup>0.01</sup>, K = ⌊σ<sup>−0.05</sup>⌋, ε<sub>w</sub> = exp(−σ<sup>−0.003</sup>).

> **Lemma 4.2.** For λ small, q ∈ (0,1) and all integers k with $`\sigma^{-0.8}\le|k|\le\sigma^{-0.9}`$: |ν̂<sub>q</sub>(k)| ≤ ε<sub>w</sub>.

> **Lemma 4.3.** For every c<sub>7</sub> > 0 the following holds if λ is small. Let U ∈ SL<sub>2</sub>(ℝ), ‖U‖ ≤ 2, y ∈ 𝕋, let n<sub>1</sub>, …, n<sub>p</sub> be real matrices with ‖n<sub>i</sub>‖ ≤ 2, ς<sub>1</sub>, …, ς<sub>p</sub> independent random signs, and let X be the direction of $`U\prod_{i=1}^p(1+\varsigma_i\sigma n_i)e_y`$. Suppose $`V_i:=|\langle e_y^\perp,n_ie_y\rangle|\ge c_7\varrho^2`$ for at least p/4 indices i. Then $`|𝔼e^{2ikX}|\le\exp(-\sigma^{-0.09})`$ for all integers k with $`\frac12\sigma^{-0.8}\le|k|\le2\sigma^{-0.9}`$.

*Proof.* For functions $`f=\sum_{A\subset\{1..p\}}f_A\varsigma_A`$ of the signs, ς<sub>A</sub> = ∏<sub>i∈A</sub> ς<sub>i</sub>, let $`|||f|||=\sum_A|f_A|`$; this norm is submultiplicative. Identify ℝ<sup>2</sup> with ℂ by z(a,b) = a+ib. Then
```math
z\Big(U\prod_i(1+\varsigma_i\sigma n_i)e_y\Big)=z(Ue_y)(1+Q),\qquad Q=\sum_{A\ne\emptyset}q_A\varsigma_A,\quad |q_A|\le\frac{\|U\|(2\sigma)^{|A|}}{|Ue_y|}\le4(2\sigma)^{|A|}.
```
Let $`Q_1=\sum_iq_{\{i\}}\varsigma_i`$. Since σp ≤ σ<sup>0.46</sup> is small, $`|||Q|||\le4(e^{2\sigma p}-1)\le16\sigma p\le\frac14`$, $`|||Q-Q_1|||\le16(\sigma p)^2`$ and $`|||\log(1+Q)-Q|||\le|||Q|||^2`$. Now $`X=\arg z(Ue_y)+\mathrm{Im}\log(1+Q)`$ modulo π, so
```math
2kX=\mathrm{const}+\sum_ic_i\varsigma_i+\Theta,\qquad c_i=2k\,\mathrm{Im}\,q_{\{i\}},\qquad|||\Theta|||\le2|k|\cdot272(\sigma p)^2\le1088\,\sigma^{0.02}\le1 .
```
Because $`\mathrm{Im}(z(b)/z(a))=\det(a,b)/|a|^2`$ and $`\det(Ue_y,Un_ie_y)=\det(e_y,n_ie_y)=\langle e_y^\perp,n_ie_y\rangle`$, we have $`\frac14\sigma V_i\le|\mathrm{Im}\,q_{\{i\}}|\le4\sigma V_i`$. Hence |c<sub>i</sub>| ≤ 32σ<sup>0.1</sup> ≤ 1 for all i, and $`|c_i|\ge\frac{c_7}4\sigma^{0.22}`$ for i in a set 𝒢 with |𝒢| ≥ p/4. Write $`e^{i\Theta}=\sum_Ab_A\varsigma_A`$ with ∑|b<sub>A</sub>| ≤ e. Then
```math
|𝔼e^{2ikX}|\le\sum_A|b_A|\Big|𝔼\,\varsigma_Ae^{i\sum c_i\varsigma_i}\Big|=\sum_A|b_A|\prod_{i\in A}|\sin c_i|\prod_{i\notin A}|\cos c_i| .
```
If |A∩𝒢| ≥ p/8, the product is $`\le(32\sigma^{0.1})^{p/8}\le e^{-p/8}`$. Otherwise |𝒢∖A| ≥ p/8 and the product is $`\le\exp(-\frac14\cdot\frac p8\cdot\frac{c_7^2}{16}\sigma^{0.44})\le\exp(-c\,c_7^2\sigma^{-0.1})`$. □

*Proof of Lemma 4.2.* It suffices to treat k > 0. With ς<sub>i</sub> = ∓1 when g<sub>i</sub> = g<sub>±</sub>,
```math
W_j=M_jg_0^j,\qquad M_j=\prod_{i=1}^j(1+\varsigma_i\sigma n_i),\qquad n_i=g_0^{i-1}ng_0^{-(i-1)}.\qquad(4.1)
```
By (2.3) and $`\det(e_y,n_ie_y)=\det(g_0^{-(i-1)}e_y,ng_0^{-(i-1)}e_y)`$
```math
|\langle e_y^\perp,n_ie_y\rangle|=|g_0^{-(i-1)}e_y|^2\,V(g_0^{-(i-1)}y),\qquad \tfrac2{\pi^2}|x-x_*|^2\le V(x)\le|x-x_*|^2.\qquad(4.2)
```
Let c<sub>6</sub> > 0 be a small absolute constant, fixed below.

*Case I: s ≥ c<sub>6</sub>σ<sup>0.55</sup>.* If g<sub>0</sub> were not a rotation, then s ≤ λ<sup>1/2</sup>, σ = λ/s ≥ λ<sup>1/2</sup> and $`c_6\sigma^{0.55}\ge c_6\lambda^{0.275}>s`$. So g<sub>0</sub> = R<sub>κ</sub> with s ≤ κ = 2 arctan s ≤ π/2. Let x ∈ 𝕋 and y = g<sub>0</sub><sup>p</sup> x. Then W<sub>p</sub> x is the direction of M<sub>p</sub> e<sub>y</sub>, ‖n<sub>i</sub>‖ ≤ 1 and V<sub>i</sub> = V(y−(i−1)κ). Put $`d=\frac{c_6}{100}\varrho`$ and j<sub>0</sub> = ⌈3d/κ⌉. Then $`3d\le j_0\kappa\le3d+\frac\pi2\le\pi-3d`$, so for no i both y−(i−1)κ and y−(i+j<sub>0</sub>−1)κ lie in B(x<sub>\*</sub>,d). Moreover $`j_0\le1+\frac{3d}{c_6\sigma^{0.55}}=1+\frac3{100}\sigma^{-0.54}\le p/8`$. Dividing {1,…,p} into blocks of length 2j<sub>0</sub> we see that at least ½(p−2j<sub>0</sub>) ≥ p/4 indices satisfy |y−(i−1)κ−x<sub>\*</sub>| > d, i.e. $`V_i\ge\frac2{\pi^2}d^2`$. Lemma 4.3 (U = 1) gives $`|𝔼e^{2ikW_px}|\le\exp(-\sigma^{-0.09})`$ for all x. By (2.6) with τ = p
```math
|\hat\nu_q(k)|\le\exp(-\sigma^{-0.09})+\sup_{j< p}|𝔼\widehat{(W_jA)_*m}(k)| .
```
For j < p, ‖W<sub>j</sub> A‖ ≤ 2(1+σ)<sup>p</sup> ≤ 4, so by (1.8) the last term is $`\le(15/17)^k\le e^{-k/10}`$. This proves the claim in case I.

*Case II: s < c<sub>6</sub>σ<sup>0.55</sup>.* Then ps ≤ c<sub>6</sub>ϱ and ‖g<sub>0</sub><sup>±1</sup>−1‖ ≤ Cs, so ‖g<sub>0</sub><sup>j</sup>−1‖ ≤ C|j|s and $`|g_0^jy-y|\le C_9|j|s`$ for |j|s ≤ 1. Let i<sub>0</sub> = ⌈8ϱ/s⌉, so 8ϱ ≤ i<sub>0</sub>s ≤ 9ϱ and
```math
\sigma^2i_0\le9\varrho\lambda^2/s^3\le9\varrho\qquad(4.3)
```
since s ≥ λ<sup>2/3</sup>. For |j| ≤ i<sub>0</sub>+p we have ‖g<sub>0</sub><sup>j</sup>‖ ≤ 1.1 and ‖n<sub>j</sub>‖ ≤ 2.

(a) *For j ≤ i<sub>0</sub>+p: $`ℙ(\|W_j\|>2)\le\exp(-\sigma^{-0.004})`$.* Let |e| = 1 and v<sub>j</sub> = M<sub>j</sub><sup>T</sup> e; then $`v_j=(1+\varsigma_j\sigma n_j^T)v_{j-1}`$, $`|v_j|^2=|v_{j-1}|^2(1+2\varsigma_j\sigma a+\sigma^2b)`$ with ℱ<sub>j−1</sub>-measurable |a| ≤ 2, |b| ≤ 4. For h ≥ 1, $`𝔼[(1+2\varsigma_j\sigma a+\sigma^2b)^h|ℱ_{j-1}]\le e^{4h\sigma^2}\cosh(2h\sigma a)\le e^{12h^2\sigma^2}`$. So $`𝔼|v_j|^{2h}\le e^{12h^2\sigma^2j}\le e^{120h^2\varrho}`$ by (4.3) (note σ<sup>2</sup>p ≤ ϱ). With $`h=\varrho^{-1/2}=\sigma^{-0.005}`$, $`ℙ(|v_j|^2>\frac32)\le e^{120}(3/2)^{-h}`$. Using e = (1,0), (0,1) we get ‖M<sub>j</sub>‖ ≤ √3, ‖W<sub>j</sub>‖ ≤ 1.1√3 < 2 outside an event of probability ≤ 2e<sup>120</sup>(3/2)<sup>−h</sup>.

(b) *If |y−x<sub>\*</sub>| ≤ 2ϱ, then $`ℙ(|W_{i_0}y-x_*|\le2\varrho)\le\exp(-\sigma^{-0.02})`$.* W<sub>i<sub>0</sub></sub> y has the law of y<sub>i<sub>0</sub></sub>, where y<sub>0</sub> = y, y<sub>j</sub> = g<sub>j</sub> y<sub>j−1</sub>. For |x−x<sub>\*</sub>| ≤ 50ϱ the rotation g<sub>0</sub> displaces x by an amount in [s,3s\]: indeed x<sub>\*</sub> = π/2 + arctan s, and since |2−E| ≤ (2+E)s<sup>2</sup>, $`g_0-1=s\begin{pmatrix}0&-2\\ \vartheta&0\end{pmatrix}+O(s^2)`$ with |ϑ| ≤ 3; the displacement of x is $`\langle e_x^\perp,(g_0-1)e_x\rangle+O(s^2)=2s\sin^2x+\vartheta s\cos^2x+O(s^2)`$. The matrix 1+ςσn displaces x by $`\arctan\frac{-\varsigma\sigma V(x)}{1+\varsigma\sigma\langle e_x,ne_x\rangle}=-\varsigma\sigma V(x)+O(\sigma^2V(x))`$. So, with x<sub>j</sub> = g<sub>0</sub>y<sub>j−1</sub>, on lifts to ℝ near x<sub>\*</sub>: $`y_j-y_{j-1}=d_j-\varsigma_j\sigma V(x_j)+r_j`$, where d<sub>j</sub> ∈ [s,3s], |r<sub>j</sub>| ≤ Cσ<sup>2</sup>V(x<sub>j</sub>) as long as |y<sub>j−1</sub>−x<sub>\*</sub>| ≤ 40ϱ. Let θ be the first j with |y<sub>j</sub>−x<sub>\*</sub>| > 40ϱ. For l ≤ θ, V(x<sub>l</sub>) ≤ (41ϱ)<sup>2</sup>; so $`\sum_{l\le i_0\wedge\theta}|r_l|\le Ci_0\sigma^2\varrho^2\le C\varrho^3\le\varrho/2`$, and by the Azuma–Hoeffding inequality and (4.3) the martingale $`\sum_{l\le j\wedge\theta}\varsigma_l\sigma V(x_l)`$ stays below ϱ/2 in absolute value for all j ≤ i<sub>0</sub>, except with probability $`\le2\exp(-c\varrho^2/(i_0\sigma^2\varrho^4))\le2\exp(-c\varrho^{-3})=2\exp(-c\sigma^{-0.03})`$. Outside this event, for j ≤ i<sub>0</sub>∧θ, $`sj-\varrho\le y_j-y_0\le3sj+\varrho`$, so y<sub>j</sub>−x<sub>\*</sub> ∈ [−3ϱ,30ϱ]; hence θ > i<sub>0</sub> and $`y_{i_0}-x_*\ge-2\varrho+8\varrho-\varrho=5\varrho`$.

(c) *A partition of unity.* Let F(x) = c<sub>K</sub> cos<sup>2K</sup> x with ∫<sub>𝕋</sub> F = 1, c<sub>K</sub> ≤ CK<sup>1/2</sup>. Since $`\cos^{2K}x\le e^{-Kx^2}`$ on [−π/2,π/2] and $`K\varrho^2\ge\frac12\sigma^{-0.03}`$, $`\int_{|x|\ge\varrho/4}F\le\exp(-\sigma^{-0.02})`$. Put $`\chi_2=1_{B(x_*,\varrho)}*F`$, χ<sub>1</sub> = 1−χ<sub>2</sub>. These are trigonometric polynomials $`\sum_{|l|\le K}a_le^{2ilx}`$ with |a<sub>l</sub>| ≤ 1, 0 ≤ χ<sub>i</sub> ≤ 1, χ<sub>1</sub> ≤ exp(−σ<sup>−0.02</sup>) on B(x<sub>\*</sub>,¾ϱ) and χ<sub>2</sub> ≤ exp(−σ<sup>−0.02</sup>) outside $`B(x_*,\frac54\varrho)`$.

(d) *Conclusion.* We estimate $`\int e^{2ikx}\chi_1d\nu_q`$ by (2.6) with τ = p, and $`\int e^{2ikx}\chi_2d\nu_q`$ by (2.6) with τ = i<sub>0</sub>+p. The killed terms are $`\le\sup_{j<i_0+p}\sum_l|a_l||𝔼\widehat{(W_jA)_*m}(k+l)|\le(2K+1)(ℙ(\|W_j\|>2)+(15/17)^{k-K})\le CK\exp(-\sigma^{-0.004})`$ by (a) and (1.8).

First main term: fix x, y = g<sub>0</sub><sup>p</sup> x, so W<sub>p</sub> x = M<sub>p</sub> y, and $`|M_py-y|\le10\sigma p\le\varrho/8`$ for all signs. If |y−x<sub>\*</sub>| ≤ ϱ/2, then $`\chi_1(W_px)\le\exp(-\sigma^{-0.02})`$. If |y−x<sub>\*</sub>| > ϱ/2, then $`|g_0^{-(i-1)}y-y|\le C_9ps\le C_9c_6\varrho\le\varrho/4`$ for i ≤ p by the choice of c<sub>6</sub>; so by (4.2) V<sub>i</sub> ≥ cϱ<sup>2</sup> for all i ≤ p, and Lemma 4.3 for the frequencies k+l, |l| ≤ K, gives $`|𝔼e^{2ikW_px}\chi_1(W_px)|\le(2K+1)\exp(-\sigma^{-0.09})`$.

Second main term: write W<sub>i<sub>0</sub>+p</sub> = UW′, U = W<sub>i<sub>0</sub></sub>, $`W'=g_{i_0+1}\cdots g_{i_0+p}`$; fix x and y = g<sub>0</sub><sup>p</sup> x, so W′x = M′y with M′ distributed as M<sub>p</sub>. The event ‖U‖ > 2 is covered by (a). Let ‖U‖ ≤ 2. If |y−x<sub>\*</sub>| ≤ 2ϱ, then by (b) |Uy−x<sub>\*</sub>| > 2ϱ outside an event of probability ≤ exp(−σ<sup>−0.02</sup>), and then $`|UM'y-Uy|\le4\cdot10\sigma p\le\varrho/2`$, so $`\chi_2(UW'x)\le\exp(-\sigma^{-0.02})`$. If |y−x<sub>\*</sub>| > 2ϱ, then again V<sub>i</sub> ≥ cϱ<sup>2</sup> for all i ≤ p, and Lemma 4.3 with this U (conditionally on U) gives the bound (2K+1) exp(−σ<sup>−0.09</sup>).

Altogether $`|\hat\nu_q(k)|\le CK\exp(-\sigma^{-0.004})\le\varepsilon_w`$ for λ small. □

**4.2 The low-frequency part is almost invariant.** Let k<sub>1</sub> = ⌊σ<sup>−0.85</sup>⌋, and let $`\rho_*(\theta)=\frac1\pi\sum_{|k|\le k_1}\hat\nu_q(k)e^{-2ik\theta}`$; ‖ρ<sub>\*</sub>‖<sub>∞</sub> ≤ k<sub>1</sub> and ∫ρ<sub>\*</sub> = 1. We identify measures with densities where convenient.

> **Lemma 4.4.** $`\rho_*=qT^*\rho_*+(1-q)\rho_0+𝐞`$ with ∫𝐞 = 0 and ‖𝐞‖<sub>∞</sub> ≤ ε<sub>w</sub><sup>1/2</sup>.

*Proof.* For g = g<sub>±</sub> and k ≥ 1 expand $`e^{2ikg\theta}=\sum_{l\ge0}c_{kl}(g)e^{2il\theta}`$ by (1.7), where $`|w|\le\frac12(e^{2\epsilon}-1)\le2\epsilon\le\frac1{50}`$. Obviously |c<sub>kl</sub>| ≤ 1. On |ζ| = 2 the modulus of (1.7) is at most $`\frac{2+|w|}{1-2|w|}\le2e^{5|w|}`$, on |ζ| = ½ it is at most $`\frac{1/2+|w|}{1-|w|/2}\le\frac12e^{3|w|}`$. Cauchy's estimates give $`|c_{kl}(g)|\le2^{-|k-l|}e^{10\epsilon k}\le2^{-|k-l|+0.15k}`$. By (2.5), for 1 ≤ k ≤ k<sub>1</sub>, $`\hat{𝐞}(k)=q\,𝔼\sum_{l>k_1}c_{kl}(g_1)\hat\nu_q(l)`$; the terms with l ≤ σ<sup>−0.9</sup> are at most ε<sub>w</sub> each by Lemma 4.2, the others are exponentially small in l (as σ<sup>−0.9</sup> ≥ 4k<sub>1</sub>): $`|\hat{𝐞}(k)|\le\sigma^{-0.9}\varepsilon_w+2^{-k_1}`$. For k > k<sub>1</sub>, $`\hat{𝐞}(k)=-q\,𝔼\sum_{0\le l\le k_1}c_{kl}(g_1)\hat\nu_q(l)-(1-q)\hat\rho_0(k)`$, where |ρ̂<sub>0</sub>(k)| ≤ (3/5)<sup>k</sup> by (1.8). If k ≤ 2k<sub>1</sub>, the terms with l ≥ σ<sup>−0.8</sup> are at most ε<sub>w</sub> each, and the terms with l < σ<sup>−0.8</sup> ≤ k<sub>1</sub>/4 are ≤ 2<sup>−0.6k</sup>; if k > 2k<sub>1</sub>, all terms are ≤ 2<sup>−k/2+0.15k</sup>. Summation over k gives $`\|𝐞\|_\infty\le\frac2\pi\sum_{k\ge1}|\hat{𝐞}(k)|\le C(\sigma^{-1.8}\varepsilon_w+2^{-k_1/4})\le\varepsilon_w^{1/2}`$. Finally $`\hat{𝐞}(0)=1-q-(1-q)=0`$. □

**4.3 Proof of Proposition 4.1.** For h ∈ SL<sub>2</sub>(ℝ) put $`D(h)=\int\cos^2(h^{-1}\theta)\,(d\nu_q(\theta)-\rho_*(\theta)d\theta)`$ and $`\mathrm{err}(h)=\int\cos^2(h^{-1}\theta)𝐞(\theta)d\theta`$. From (2.5) and Lemma 4.4, $`D(h)=q\,𝔼D(g_1^{-1}h)-\mathrm{err}(h)`$. Hence $`q^mD(W_m^{-1}h)-\sum_{i<m}q^i\mathrm{err}(W_i^{-1}h)`$ is a martingale, and as D is bounded and q < 1, for each stopping time τ
```math
D(h)=𝔼\big[1_{\tau<\infty}q^\tau D(W_\tau^{-1}h)\big]-𝔼\sum_{i<\tau}q^i\,\mathrm{err}(W_i^{-1}h).\qquad(4.4)
```
(The sum converges absolutely, see (ii).) Let Λ<sub>1</sub> = σ<sup>−0.8</sup> and $`\tau=\inf\{m\ge0:\|W_m^{-1}h\|^2\le\Lambda_1\}`$.

(i) *If ‖h′‖<sup>2</sup> ≤ Λ<sub>1</sub>, then $`|D(h')|\le\exp(-\frac12\sigma^{-0.05})`$.* We have $`\cos^2\phi=\frac12+\frac12\mathrm{Re}\,e^{2i\phi}`$ and, by (1.7), $`e^{2ih'^{-1}\theta}=u\big(-w+(1-|w|^2)\sum_{l\ge1}\bar w^{l-1}e^{2il\theta}\big)`$. Only the frequencies l > k<sub>1</sub> contribute to D(h′), so $`|D(h')|\le\frac12(1-|w|^2)\sum_{l>k_1}|w|^{l-1}\le|w|^{k_1}`$, and $`1-|w|=\frac2{\|h'\|^2+1}\ge\Lambda_1^{-1}`$.

(ii) *$`|\mathrm{err}(h')|\le C\varepsilon_w^{1/2}\|h'\|^{-1}`$ for all h′.* For ‖h′‖ = 1 this is Lemma 4.4. Let ‖h′‖ > 1. As ∫𝐞 = 0, we may subtract a constant from cos<sup>2</sup>. By (1.2) $`h'^{-1}\theta=\beta(h')-\arctan(\|h'\|^{-2}\cot(\theta-\alpha(h')))`$, so $`|\cos^2(h'^{-1}\theta)-\cos^2\beta(h')|\le\min(1,\|h'\|^{-2}|\cot(\theta-\alpha(h'))|)`$, whose integral is ≤ C‖h′‖<sup>−2</sup>(1+log‖h′‖).

By Lemma 3.3, $`𝔼\sum_i\|W_i^{-1}h\|^{-1}\le C\lambda^{-2}\|h\|`$. So (4.4) gives
```math
|D(h)|\le\exp(-\tfrac12\sigma^{-0.05})+C\lambda^{-2}\varepsilon_w^{1/2}\|h\|.\qquad(4.5)
```
Let J be an interval with centre x<sub>0</sub>, $`e^{-N_0}\le|J|\le\pi/2`$, a = cot(|J|/2) ≥ 1, and $`h=R_{x_0}\mathrm{diag}(a^{1/2},a^{-1/2})`$. Then $`J=h[-\frac\pi4,\frac\pi4]`$, so 1<sub>J</sub> ≤ 2 cos<sup>2</sup>(h<sup>−1</sup>θ), and $`\int\cos^2(h^{-1}\theta)d\theta=\int\frac{\cos^2\varphi\,d\varphi}{a\cos^2\varphi+a^{-1}\sin^2\varphi}\le\frac\pi a\le\pi|J|`$. Hence
```math
\nu_q(J)\le2\pi k_1|J|+2|D(h)|\le2\pi\sigma^{-0.85}|J|+2\exp(-\tfrac12\sigma^{-0.05})+C\lambda^{-2}\exp(-\tfrac12\sigma^{-0.003})|J|^{-1/2}.
```
Since λ ≤ σ ≤ λ<sup>1/3</sup>, $`\sigma^{-0.05}\ge\lambda^{-1/60}`$, $`\sigma^{-0.003}\ge\lambda^{-2c_5}\ge N_0^2`$ and |J| ≥ e<sup>−N<sub>0</sub></sup>, the last two terms are at most |J| and $`\nu_q(J)\le(2\pi\lambda^{-0.85}+1)|J|\le\frac12\lambda^{-1}|J|`$ for λ small. If |J| > π/2, then $`\nu_q(J)\le1\le\frac12\lambda^{-1}|J|`$. □

*Remark.* The only property of the initial scale used later is: ν<sub>q</sub> has density at most λ<sup>−1</sup> at all scales ≥ e<sup>−N<sub>0</sub></sup> with N<sub>0</sub> equal to a (small) power of 1/λ.
## 5. First consequences: directions of products, uniform large deviations

> **Lemma 5.1** (direction α, no loss from the choice of the time). For λ small, every Borel set A ⊂ 𝕋 and x ≥ 0
> ```math
> ℙ\big(\exists m\ge0:\ \|W_m\|^2\ge e^x,\ \alpha(W_m)\in A\big)\le2\,\nu_1\big(B(A,8\lambda^{-1}e^{-x})\big).
> ```

*Proof.* Let τ be the first such m. By Lemma 3.4, on {τ < ∞} α<sub>∞</sub> = W<sub>τ</sub> α<sub>∞</sub>′ with α′<sub>∞</sub> ∼ ν<sub>1</sub> independent of ℱ<sub>τ</sub>. Let t<sub>0</sub> = λ/(2π). The set $`\{\theta:|\sin(\theta-\beta(W_\tau))|<t_0\}`$ is contained in an interval of length πt<sub>0</sub> = λ/2, so by Proposition 4.1 (applicable since λ/2 ≥ e<sup>−N<sub>0</sub></sup> for λ small) its ν<sub>1</sub>-measure is at most ½. If α<sub>∞</sub>′ is not in this set, (1.3) gives $`|\alpha_\infty-\alpha(W_\tau)|\le e^{-x}/t_0\le8\lambda^{-1}e^{-x}`$. Hence $`\nu_1(B(A,8\lambda^{-1}e^{-x}))=ℙ(\alpha_\infty\in B(A,8\lambda^{-1}e^{-x}))\ge\frac12ℙ(\tau<\infty)`$. □

> **Lemma 5.2** (direction β). For fixed m, on the event ‖W<sub>m</sub>‖ > 1 the pair (‖W<sub>m</sub>‖,β(W<sub>m</sub>)) has the law of (‖W<sub>m</sub>‖,−α(W<sub>m</sub>)). Consequently, for λ small, every stopping time τ, integer m′ ≥ 0, Borel set A and x ≥ 0
> ```math
> ℙ\big(\tau\le m',\ \|W_\tau\|^2\ge e^x,\ \beta(W_\tau)\in A\big)\le2(m'+1)\,\nu_1\big(B(-A,8\lambda^{-1}e^{-x})\big).
> ```

*Proof.* β(W<sub>m</sub>) = α(W<sub>m</sub><sup>−1</sup>) and by (2.2) $`W_m^{-1}=J(g_mg_{m-1}\cdots g_1)J`$, where g<sub>m</sub> ⋯g<sub>1</sub> has the law of W<sub>m</sub>; also α(JgJ) = −α(g). If x > 0, sum Lemma 5.1 over m ≤ m′. If x = 0, the right side of the inequality is at least 2 for A ≠ ∅, because 8λ<sup>−1</sup> > π. □

> **Lemma 5.3** (uniform large deviations). For λ small there is κ′ ∈ (0,1/100) such that for all x ∈ 𝕋 and m ≥ 0: $`𝔼|W_m^{-1}e_x|^{-2\kappa'}\le3e^{-\lambda^{16}m}`$. In particular $`ℙ\big((W_m^{-1})'(x)\ge\frac1{16}\big)\le4e^{-\lambda^{16}m}`$.

*Proof.* Let b = ⌈λ<sup>−5</sup>⌉, $`y=c_3\lambda^2b\ge c_3\lambda^{-3}`$. We claim 𝔼 log|W<sub>b</sub><sup>−1</sup>e<sub>x</sub>| ≥ 1 for all x. Always $`|\log|W_b^{-1}e_x||\le\epsilon b\le b`$. By Lemma 3.3 $`ℙ(\|W_b\|^2<e^y)\le2e^{-y/2}`$. Let Ω<sub>1</sub> = {‖W<sub>b</sub>‖<sup>2</sup> ≥ e<sup>y</sup>} and Z = |sin(x−α(W<sub>b</sub>))|. By (1.6) $`|W_b^{-1}e_x|\ge\|W_b\|Z`$. For r ≥ e<sup>−N<sub>0</sub>/2</sup> Lemma 5.1 and Proposition 4.1 give $`ℙ(\Omega_1,Z\le r)\le2\nu_1(B(x,\frac\pi2r+8\lambda^{-1}e^{-y}))\le C\lambda^{-1}(r+\lambda^{-1}e^{-y})\le C\lambda^{-1}(r+e^{-N_0})`$. Hence $`𝔼[1_{\Omega_1}1_{Z\ge e^{-N_0/2}}\log\frac1Z]\le\int_0^{N_0/2}\min(1,C\lambda^{-1}(e^{-z}+e^{-N_0}))dz\le C\log\frac1\lambda`$, and $`ℙ(\Omega_1,Z<e^{-N_0/2})\le C\lambda^{-1}e^{-N_0/2}`$. So
```math
𝔼\log|W_b^{-1}e_x|\ge\tfrac y2\big(1-2e^{-y/2}-C\lambda^{-1}e^{-N_0/2}\big)-C\log\tfrac1\lambda-b\big(2e^{-y/2}+C\lambda^{-1}e^{-N_0/2}\big)\ge1
```
for λ small. Put κ′ = 1/(6b<sup>2</sup>). With $`z=2\kappa'\log|W_b^{-1}e_x|`$, |z| ≤ 2κ′b ≤ 1 and e<sup>−z</sup> ≤ 1−z+z<sup>2</sup>, so $`𝔼|W_b^{-1}e_x|^{-2\kappa'}\le1-2\kappa'+4\kappa'^2b^2\le1-\kappa'\le e^{-\kappa'}`$. For m = jb+i, 0 ≤ i < b, write W<sub>jb</sub> = B<sub>1</sub>⋯B<sub>j</sub> with i.i.d. blocks; $`|W_{jb}^{-1}e_x|=\prod_{l\le j}|B_l^{-1}e_{x_{l-1}}|`$, x<sub>0</sub> = x, $`x_l=B_l^{-1}x_{l-1}`$. Conditioning successively, $`𝔼|W_{jb}^{-1}e_x|^{-2\kappa'}\le e^{-\kappa'j}`$; the remaining i letters cost at most the factor e<sup>2κ′ϵb</sup> ≤ 5/4, and j ≥ m/b−1. Since $`\kappa'/b=1/(6b^3)\ge\lambda^{16}`$, the first claim follows; the second one is Chebyshev's inequality (16<sup>κ′</sup>·3 ≤ 4). □

## 6. The induction over scales

**6.1 Littlewood–Paley pieces.** Let ϕ: [0,∞) → [0,1] be a fixed C<sup>∞</sup> function, ϕ = 1 on [0,1], ϕ = 0 on [e,∞). For a finite measure ν and an integer k ≥ 0 let
```math
P_k\nu(x)=\frac1\pi\sum_j\phi(|j|e^{-k})\hat\nu(j)e^{-2ijx},\qquad\Delta_k\nu=P_k\nu-P_{k-1}\nu=\Psi_k*\nu .
```
The frequencies of Δ<sub>k</sub> satisfy $`e^{k-1}\le|j|\le e^{k+1}`$. By Poisson's summation formula the kernels of P<sub>k</sub>, Δ<sub>k</sub> and $`e^{-k}\frac d{dx}\Delta_k`$ are bounded by $`C_K e^k(1+e^k|x|)^{-K}`$ for every K. For M ≥ 0 let $`\nu^{(M)}(x)=e^M\nu(B(x,e^{-M}))`$ be the density at scale e<sup>−M</sup>. Since $`e^k(1+e^k|x|)^{-4}\le C\sum_{l=0}^ke^{-3l}\,e^{k-l}1_{|x|\le e^{l-k}}+Ce^{-3k}`$,
```math
\int e^k(1+e^k|x-y|)^{-4}d\nu(y)\le C\sum_{l=0}^ke^{-3l}\nu^{(k-l)}(x)+Ce^{-3k}\nu(𝕋).\qquad(6.1)
```

Put ω(k) = k<sup>1/80</sup>. For N ≥ N<sub>0</sub> consider the statements

* 𝐇(N): $`\|\Delta_k\nu_q\|_{L^2}\le e^{-\omega(k)}`$ for all q ∈ (0,1) and all integers k, N<sub>0</sub> ≤ k < N.
* 𝐑(N): $`\int_{𝕋}(\nu_q^{(M)})^4d\theta\le(C_*/\lambda)^4`$ for all q ∈ (0,1] and all integers 0 ≤ M ≤ N.

> **Proposition 6.1.** There is an absolute constant C<sub>\*</sub> such that for λ small and all N ≥ N<sub>0</sub>: 𝐇(N) ⇒ 𝐑(N).

> **Proposition 6.2.** For λ small and all N ≥ N<sub>0</sub>: $`𝐑(N)\Rightarrow\|\Delta_N\nu_q\|_{L^2}\le e^{-\omega(N)}`$ for all q ∈ (0,1).

*Proof of Theorem 2.* 𝐇(N<sub>0</sub>) is empty. By the two propositions 𝐇(N) ⇒ 𝐇(N+1) for all N ≥ N<sub>0</sub>, so 𝐇(N) holds for all N. By Proposition 4.1 and the kernel bound $`\|P_{N_0}\nu_q\|_\infty\le C\lambda^{-1}`$. Hence $`\|P_N\nu_q\|_{L^2}\le C\lambda^{-1}+\sum_{k>N_0}e^{-\omega(k)}\le C\lambda^{-1}`$ for all N, and ν<sub>q</sub> has a density with $`\|\cdot\|_{L^2}\le C\lambda^{-1}`$. □

(*Remark.* 𝐑(N) holds for all N, so by Fatou's lemma the densities of ν<sub>q</sub>, q < 1, and of ν<sub>1</sub> are even in L<sup>4</sup> with norm at most C<sub>\*</sub> λ<sup>−1</sup>. This is not needed for Theorem 1.)

It remains to prove the two propositions. We shall use freely that polynomials in N and 1/λ are harmless: since $`N\ge N_0\ge\frac12\lambda^{-c_5}`$, for every C and every c > 0 we have for λ small
```math
(N/\lambda)^{C}\le e^{cN^{c}}\qquad\text{for all }N\ge N_0.\qquad(6.2)
```

**6.2 Proof of Proposition 6.1.** Assume 𝐇(N). Fix q ∈ (0,1) and put ν̄ = ν<sub>1</sub>+ν<sub>q</sub>. By weak convergence $`\|\Delta_k\nu_1\|_2\le e^{-\omega(k)}`$, so $`\|\Delta_k\bar\nu\|_2\le2e^{-\omega(k)}`$ for N<sub>0</sub> ≤ k < N. It suffices to prove the bound for M ≤ N−1, with C<sub>\*</sub> replaced by C<sub>\*</sub> / 3, because ν<sup>(N)</sup> ≤ e ν<sup>(N−1)</sup>; and for q < 1, because ν<sub>q</sub><sup>(M)</sup> → ν<sub>1</sub><sup>(M)</sup> pointwise as q → 1 (ν<sub>1</sub> has no atoms).

*Maximal functions.* Let $`ℳ_k(x)=\sup_y|\Delta_k\bar\nu(y)|(1+e^k|x-y|)^{-2}`$. Then
```math
\|ℳ_k\|_2\le C\|\Delta_k\bar\nu\|_2.\qquad(6.3)
```
Indeed let f = Δ<sub>k</sub> ν̄, r = e<sup>−k</sup>; $`\|f'\|_2\le2e^{k+1}\|f\|_2`$. For an interval I′ of length r, $`\sup_{I'}|f|^2\le\frac2r\int_{I'}|f|^2+2r\int_{I'}|f'|^2`$. Cover 𝕋 by the intervals x+[ir,(i+1)r], |i| ≤ Ce<sup>k</sup>; then $`ℳ_k(x)^2\le C\sum_i(1+|i|)^{-4}\int_{x+[ir,(i+1)r]}(\frac1r|f|^2+r|f'|^2)`$, and integration over x gives (6.3).

Let $`F_k(x)=c(\sin(m_kx)/\sin x)^4`$, m<sub>k</sub> = ⌊e<sup>k</sup>/2⌋+1, ∫F<sub>k</sub> = 1 (Jackson's kernel). Its frequencies satisfy |j| ≤ 2(m<sub>k</sub>−1) ≤ e<sup>k</sup>, F<sub>k</sub> ≥ ce<sup>k</sup> on B(0,e<sup>−k</sup>) and $`F_k(x)\le Ce^k(1+e^k|x|)^{-4}`$. So for N<sub>0</sub> ≤ k ≤ N−1
```math
\bar\nu^{(k)}(x)\le CF_k*\bar\nu(x)=C\,F_k*P_k\bar\nu(x)\le C\Big(\lambda^{-1}+\sum_{N_0< l\le k}ℳ_l(x)\Big),\qquad(6.4)
```
because $`\|P_{N_0}\bar\nu\|_\infty\le C\lambda^{-1}`$ and $`|F_k*\Delta_l\bar\nu(x)|\leℳ_l(x)\int F_k(y)(1+e^l|y|)^2dy\le Cℳ_l(x)`$ for l ≤ k. For k ≤ N<sub>0</sub>, ν̄<sup>(k)</sup> ≤ Cλ<sup>−1</sup> by Proposition 4.1. Moreover, by the Cauchy–Schwarz inequality $`\bar\nu(B(x,e^{-k}))\le Ce^{-k}F_k*P_k\bar\nu(x)\le Ce^{-k}\|F_k\|_2\|P_k\bar\nu\|_2\le Ce^{-k/2}\lambda^{-1}`$ for N<sub>0</sub> ≤ k ≤ N−1 (by 𝐇(N) and the bound for P<sub>N<sub>0</sub></sub> ν̄); together with Proposition 4.1 for the larger scales this gives
```math
\nu_1(B(x,r))\le C\lambda^{-1}r^{1/2}\qquad(e^{-(N-1)}\le r\le1).\qquad(6.5)
```

*Stopping scales.* Fix M with N<sub>0</sub> < M ≤ N−1 and let $`k(x)=\min\{l\in(N_0,M]:ℳ_l(x)>\lambda^{-1}l^{-2}\}`$ (= ∞ if there is no such l). By (6.4)
```math
\bar\nu^{(k)}(x)\le C\lambda^{-1}\qquad\text{for all integers }0\le k<\min(k(x),M+1).\qquad(6.6)
```
For each integer k ≥ 0 let 𝒟<sub>k</sub> be a partition of 𝕋 into equal half-open intervals of length in [½e<sup>−k</sup>,e<sup>−k</sup>]; x<sub>J</sub> is the centre of J. Let $`𝐁_k=\sup_{q\in(0,1)}e^{3k}\sum_{J\in𝒟_k}\nu_q(J)^4`$. Then $`\int(\nu_q^{(k)})^4\le C𝐁_k`$. We show by induction on M that 𝐁<sub>M</sub> ≤ Cλ<sup>−4</sup> for 0 ≤ M ≤ N−1; for M ≤ N<sub>0</sub> this is Proposition 4.1. Let N<sub>0</sub> < M ≤ N−1 and suppose it is known for smaller values.

The J ∈ 𝒟<sub>M</sub> with k(x<sub>J</sub>) = ∞ satisfy $`\nu_q(J)\le C\lambda^{-1}e^{-M}`$ and contribute at most Cλ<sup>−4</sup> to $`e^{3M}\sum_J\nu_q(J)^4`$. For k ∈ (N<sub>0</sub>,M] let ℐ<sub>k</sub> be the set of all I ∈ 𝒟<sub>k</sub> which contain a centre x<sub>J</sub>, J ∈ 𝒟<sub>M</sub>, with k(x<sub>J</sub>) = k. On such an I we have $`ℳ_k\ge\frac14\lambda^{-1}k^{-2}`$, so by (6.3)
```math
\sum_{I\inℐ_k}|I|\le16\lambda^2k^4\|ℳ_k\|_2^2\le C\lambda^2k^4e^{-2\omega(k)}.\qquad(6.7)
```

> **Lemma 6.3.** For N<sub>0</sub> < k ≤ M, I ∈ ℐ<sub>k</sub> and $`𝒥=\{J\in𝒟_M:x_J\in I,\ k(x_J)=k\}`$: $`e^{3M}\sum_{J\in𝒥}\nu_q(J)^4\le\lambda^{-30}k\,(1+\max_{M'<M}𝐁_{M'})\,|I|.`$

Given the lemma, (6.7) yields $`𝐁_M\le C\lambda^{-4}+(1+\max_{M'<M}𝐁_{M'})\sum_{k>N_0}C\lambda^{-28}k^5e^{-2\omega(k)}`$. By (6.2) the last sum is ≤ ½ for λ small; so the bound 𝐁<sub>M′</sub> ≤ 2Cλ<sup>−4</sup>+1 for M′ < M implies the same bound for M. This proves Proposition 6.1.

*Proof of Lemma 6.3.* Let J ∈ 𝒥. By (6.6), $`\bar\nu(B(x_J,r))\le C\lambda^{-1}r`$ for e<sup>−k+1</sup> ≤ r ≤ 1. If M < k+4, then $`\nu_q(J)\le\bar\nu(B(x_J,e^{-k+1}))\le C\lambda^{-1}e^{-M}`$ and #𝒥 ≤ C, and the claim is clear. Let M ≥ k+4. For J ∈ 𝒥 let
```math
T_J=\inf\{m\ge0:|W_m^{-1}J|\ge e^k|J|\}.
```
Then T<sub>J</sub> ≥ 1, and if T<sub>J</sub> = m < ∞, then $`e^k|J|\le|W_m^{-1}J|\le2e^k|J|\le2e^{-4}`$. By (2.6) with φ = 1<sub>J</sub>, ν<sub>q</sub>(J) ≤ a<sub>J</sub>+b<sub>J</sub>,
```math
a_J=𝔼[1_{T_J<\infty}\,\nu_q(W_{T_J}^{-1}J)],\qquad b_J=𝔼\sum_{m< T_J}(1-q)q^m\rho_0(W_m^{-1}J).
```

*The killed part b<sub>J</sub>.* We claim: if |W<sup>−1</sup>J| < e<sup>k</sup>|J|, then $`|W^{-1}J|\le Ce^k|J|\,|W^{-1}B(x_J,e^{-k})|`$. There is x ∈ J with $`(W^{-1})'(x)=|W^{-1}J|/|J|<e^k`$; let r = ½e<sup>−k</sup>, so $`B(x,r)\subset B(x_J,e^{-k})`$, and let a = ‖W‖<sup>2</sup>, α = α(W), δ = |x−α|. If δ ≥ r/2, then $`|\sin(y-\alpha)|\le C|\sin(x-\alpha)|`$ for y ∈ B(x,r), and (1.6) gives $`(W^{-1})'(y)\ge c(W^{-1})'(x)`$ there; so $`|W^{-1}B(x,r)|\ge cr(W^{-1})'(x)`$. If δ < r/2, then B(α,r/2) ⊂ B(x,r), and since (W<sup>−1</sup>)′ ≥ a/2 on B(α,1/a), $`|W^{-1}B(x,r)|\ge\min(1,ar/2)`$; now (W<sup>−1</sup>)′(x) ≤ min(a,e<sup>k</sup>) gives again $`(W^{-1})'(x)\le Ce^k|W^{-1}B(x,r)|`$. This proves the claim. The density of ρ<sub>0</sub> lies between $`\frac1{4\pi}`$ and 4/π, hence
```math
b_J\le Ce^k|J|\sum_{m\ge0}(1-q)q^m\,𝔼\rho_0(W_m^{-1}B(x_J,e^{-k}))=Ce^k|J|\,\nu_q(B(x_J,e^{-k}))\le C\lambda^{-1}|J| .
```
So $`e^{3M}\sum_{J\in𝒥}b_J^4\le C\lambda^{-4}|I|`$.

*The main part a<sub>J</sub>.* If T<sub>J</sub> = m < ∞, then (W<sub>m</sub><sup>−1</sup>)′(x) ≥ e<sup>k</sup> for some x ∈ J; by (1.6) ‖W<sub>m</sub>‖<sup>2</sup> ≥ e<sup>k</sup> and $`|\sin(x-\alpha(W_m))|\le e^{-k/2}/\|W_m\|\le e^{-k}`$. So
```math
T_J=m\ \Rightarrow\ \|W_m\|^2\ge e^k,\quad\alpha(W_m)\in B(x_J,2e^{-k}).\qquad(6.8)
```
By Lemma 5.1 and (6.6), $`ℙ(T_J<\infty)\le2\nu_1(B(x_J,10\lambda^{-1}e^{-k}))\le C\lambda^{-2}e^{-k}`$. By Hölder's inequality
```math
a_J^4\le(C\lambda^{-2}e^{-k})^3\sum_{m}𝔼\big[1_{T_J=m}\nu_q(W_m^{-1}J)^4\big].
```
For fixed m and a fixed realisation the arcs W<sub>m</sub><sup>−1</sup>J with J ∈ 𝒥, T<sub>J</sub> = m, are disjoint and have lengths between ½e<sup>−(M−k)</sup> and 2e<sup>−(M−k)</sup>. Hence each of them is covered by at most 6 intervals of 𝒟<sub>M−k</sub>, and each interval of 𝒟<sub>M−k</sub> meets at most 4 of them. So $`\sum_{J:T_J=m}\nu_q(W_m^{-1}J)^4\le Ce^{-3(M-k)}𝐁_{M-k}`$, and
```math
e^{3M}\sum_{J\in𝒥}a_J^4\le C\lambda^{-6}\,𝐁_{M-k}\sum_{m\ge1}\pi_m,\qquad\pi_m=ℙ(\exists J\in𝒥:T_J=m).
```
It remains to show
```math
\sum_{m\ge1}\pi_m\le\lambda^{-23}k\,e^{-k}.\qquad(6.9)
```

(i) *All m.* By (6.8), Lemma 5.1 and (6.6) (used at one of the points x<sub>J</sub> ∈ I) $`\pi_m\le2\nu_1(B(x_J,12\lambda^{-1}e^{-k}))\le C\lambda^{-2}e^{-k}`$. So $`\sum_{m\le m_1}\pi_m\le C\lambda^{-22}ke^{-k}`$ for m<sub>1</sub> = ⌈λ<sup>−20</sup>k⌉.

(ii) *Large m, union bound.* Let T<sub>J</sub> = m and let x<sub>1</sub>, x<sub>2</sub> be the end points of J. By (1.1) $`\sin|W_m^{-1}J|=\sin|J|\,|W_m^{-1}e_{x_1}|^{-1}|W_m^{-1}e_{x_2}|^{-1}`$, and $`\sin|W_m^{-1}J|\ge\frac12e^k|J|\ge\sin|J|`$; so (W<sub>m</sub><sup>−1</sup>)′(x<sub>i</sub>) ≥ 1 for one i. By Lemma 5.3, $`\pi_m\le8\,\#𝒥\,e^{-\lambda^{16}m}\le32e^{M-\lambda^{16}m}`$. Hence $`\sum_{m\ge m_2}\pi_m\le e^{-M}`$ for m<sub>2</sub> = ⌈λ<sup>−20</sup>M⌉; and if M ≤ 10k, also $`\sum_{m>m_1}\pi_m\le e^{-k}`$. In the latter case (6.9) is proved.

(iii) *M > 10k and m<sub>1</sub> < m < m<sub>2</sub>.* Let m′ = ⌊m/2⌋, W<sub>m</sub> = W<sub>m′</sub> G, a<sub>0</sub> = ‖W<sub>m′</sub>‖<sup>2</sup>, β<sub>0</sub> = β(W<sub>m′</sub>). By Lemma 3.3, $`ℙ(a_0<e^{c_3\lambda^2m/4})\le4e^{-c_3\lambda^2m/4}`$. Let $`a_0\ge e^{c_3\lambda^2m/4}`$ and let T<sub>J</sub> = m, J ∈ 𝒥. Since m′ < T<sub>J</sub> there is x ∈ J with (W<sub>m′</sub><sup>−1</sup>)′(x) < e<sup>k</sup>, i.e. $`a_0\sin^2(x-\alpha(W_{m'}))+a_0^{-1}>e^{-k}`$; as $`a_0^{-1}\le\frac12e^{-k}`$, $`|\sin(x-\alpha(W_{m'}))|\ge(2a_0e^k)^{-1/2}`$, and (1.3) for W<sub>m′</sub><sup>−1</sup> gives $`|W_{m'}^{-1}x-\beta_0|\le(2e^k/a_0)^{1/2}`$. The arc J<sub>0</sub> = W<sub>m′</sub><sup>−1</sup>J contains W<sub>m′</sub><sup>−1</sup>x and $`|J_0|<e^k|J|\le e^{k-M}`$. Therefore
```math
J_0\subset B(\beta_0,r_m),\qquad r_m=(2e^k)^{1/2}e^{-c_3\lambda^2m/8}+e^{k-M}.
```
Moreover $`|G^{-1}J_0|=|W_m^{-1}J|\ge e^k|J|>|J_0|`$, so (G<sup>−1</sup>)′(y) ≥ 1 for some y ∈ J<sub>0</sub>. Now G is independent of ℱ<sub>m′</sub> and distributed as W<sub>m−m′</sub>, m−m′ ≥ m/2. By Lemma 5.3, $`ℙ((G^{-1})'(\beta_0)\ge\frac1{16}|ℱ_{m'})\le4e^{-\lambda^{16}m/2}`$. If $`(G^{-1})'(\beta_0)<\frac1{16}`$ and (G<sup>−1</sup>)′(y) ≥ 1, then with a = ‖G‖<sup>2</sup>, α = α(G), (1.6) gives a sin<sup>2</sup>(β<sub>0</sub>−α) ≥ 15 and a sin<sup>2</sup>(y−α) ≤ 1; hence $`|\sin(\beta_0-y)|\ge(\sqrt{15}-1)a^{-1/2}\ge2a^{-1/2}`$, so that a<sup>−1/2</sup> ≤ ½r<sub>m</sub>, $`|\sin(\beta_0-\alpha)|\le\frac32r_m`$, that is ‖G‖<sup>2</sup> ≥ 4r<sub>m</sub><sup>−2</sup> and α(G) ∈ B(β<sub>0</sub>,3r<sub>m</sub>). By Lemma 5.1 and (6.5) (note e<sup>−(N−1)</sup> ≤ r<sub>m</sub> ≤ λ) this has conditional probability at most $`2\nu_1(B(\beta_0,3r_m+2\lambda^{-1}r_m^2))\le C\lambda^{-1}r_m^{1/2}`$. Altogether, for m<sub>1</sub> < m < m<sub>2</sub>,
```math
\pi_m\le4e^{-c_3\lambda^2m/4}+4e^{-\lambda^{16}m/2}+C\lambda^{-1}\big(e^{k/4-c_3\lambda^2m/16}+e^{-0.45M}\big).
```
Summing over m<sub>1</sub> < m < m<sub>2</sub> and using m<sub>1</sub> ≥ λ<sup>−20</sup>k, m<sub>2</sub> ≤ 2λ<sup>−20</sup>M, M > 10k, k > N<sub>0</sub>, we get at most $`e^{-2k}+C\lambda^{-21}Me^{-0.45M}\le e^{-k}`$. This proves (6.9), Lemma 6.3 and Proposition 6.1. □
## 7. Proof of Proposition 6.2, first part: accounting of entropy

**7.1 Parameters.** Let N ≥ N<sub>0</sub> and assume 𝐑(N). Fix q ∈ (0,1), ν̄ = ν<sub>1</sub>+ν<sub>q</sub>. Put
```math
n=\lfloor N^{1/16}\rfloor,\qquad t=N^{1/64},\qquad t_1=t^2=N^{1/32},\qquad \eta=\tfrac1{1000},\qquad m_*=\lceil\lambda^{-3}N\rceil,
```
```math
L_0=\tfrac{c_2n}{100},\quad j_0=N-L_0,\quad a_i=\eta j_i,\quad j_{i+1}=j_i-a_i,\quad L_i=N-j_i,\quad I=\min\{i:j_i\le\tfrac{c_2n}{100}\},\quad r=\frac{c_2n}{4I},
```
where c<sub>2</sub> is the constant of Lemmas 3.2 and 3.5. So L<sub>i+1</sub> = L<sub>i</sub>+a<sub>i</sub>, $`j_i\ge\frac{c_2n}{200}`$ for i ≤ I, and 2500 ≤ I ≤ C log N. By (6.2), for λ small and all N ≥ N<sub>0</sub>, polynomials in N/λ are at most e<sup>t/1000</sup>, tI ≤ t<sub>1</sub>/100, and t<sub>1</sub> ≤ r/10<sup>5</sup>, t<sub>1</sub> ≤ j<sub>i</sub>/10<sup>5</sup> for i ≤ I. These facts are used without mention.

*Words.* A word of size x > 0 is the product G = h<sub>1</sub>⋯h<sub>τ</sub> of i.i.d. matrices of law μ, stopped at $`\tau=\inf\{m:\|h_1\cdots h_m\|^2\ge e^x\}`$; |G| := τ is the number of its letters. By (2.4) $`e^x\le\|G\|^2<e^{x+1}`$, and by Lemma 3.3 $`ℙ(|G|>m_*)\le2e^{x/2-c_3N/\lambda}\le e^{-4N}`$ for x ≤ N.

> **Lemma 7.1.** (a) For e<sup>−N</sup> ≤ ϱ ≤ 1, y ∈ 𝕋, ν ∈ {ν<sub>1</sub>,ν<sub>q</sub>}: $`\nu(B(y,\varrho))\le e^{t/100}\varrho^{3/4}`$. (b) Let G be a word of size x ∈ [1,N]. For e<sup>−x</sup> ≤ ϱ ≤ 1 and y ∈ 𝕋, $`ℙ(|\alpha(G)-y|\le\varrho)\le e^{t/100}\varrho^{3/4}`$, and the function $`y\mapsto\varrho^{-1}ℙ(|\alpha(G)-y|\le\varrho)`$ has L<sup>2</sup>(𝕋)-norm at most e<sup>t/100</sup>. The same holds for β(G).

*Proof.* (a) If 4ϱ ≤ 1, then $`\nu(B(y,\varrho))^4\le\frac1{2\varrho}\int_{B(y,\varrho)}\nu(B(y',2\varrho))^4dy'\le C\varrho^3\lambda^{-4}`$ by 𝐑(N), so that $`\nu(B(y,\varrho))\le C\lambda^{-1}\varrho^{3/4}`$; for 4ϱ > 1 this is trivial. This is (a), with a constant which is only a power of 1/λ. (b) By Lemma 5.1 $`ℙ(|\alpha(G)-y|\le\varrho)\le2\nu_1(B(y,9\lambda^{-1}\varrho))`$, and by Lemma 5.2 $`ℙ(|\beta(G)-y|\le\varrho)\le2(m_*+1)\nu_1(B(-y,9\lambda^{-1}\varrho))+e^{-4N}`$. Insert the bound Cλ<sup>−1</sup>ϱ<sup>3/4</sup> from the proof of (a), with 9λ<sup>−1</sup>ϱ in place of ϱ, for the first claim, and 𝐑(N) for the L<sup>2</sup>-norm; the factors which appear are polynomials in N/λ, hence at most e<sup>t/100</sup> (if 9λ<sup>−1</sup>ϱ > ¼, both claims are trivial). □

For A > 0 and e<sup>−N</sup> ≤ ϱ<sub>\*</sub> ≤ 1 let $`X_A(\varrho_*)=\{x\in𝕋:\ \bar\nu(B(x,\varrho))>e^{At}\varrho\text{ for some }\varrho\in[\varrho_*,1]\}`$ and X<sub>A</sub> = X<sub>A</sub>(e<sup>−N</sup>). These sets are open, because ν̄ has no atoms (Lemma 3.4(i) for ν<sub>1</sub>, (2.5) for ν<sub>q</sub>).

> **Lemma 7.2.** For A ∈ {3/2,2}: ν̄(X<sub>A</sub>) ≤ e<sup>−2At</sup> and |X<sub>A</sub>| ≤ e<sup>−2At</sup>. Moreover $`B(X_2(\varrho_*),8\lambda^{-1}\varrho_*)\subset X_{3/2}`$ for e<sup>−N</sup> ≤ ϱ<sub>\*</sub> ≤ 1.

*Proof.* If x ∈ X<sub>A</sub>, there is an integer M ∈ [0,N] with $`\bar\nu^{(M)}(x)>e^{At-1}`$. Let Y<sub>M</sub> be the set of these x for given M. By 𝐑(N) $`|Y_M|\le Ce^{-4At}\lambda^{-4}`$. If J ∈ 𝒟<sub>M</sub> meets Y<sub>M</sub>, then $`g(y)=\bar\nu(B(y,2e^{-M}))`$ satisfies $`g(y)\ge\max(\bar\nu(J),e^{At-1-M})`$ for all y ∈ J. Hence $`\bar\nu(Y_M)\le\sum_J|J|^{-1}\int_Jg\,(g/e^{At-1-M})^3dy\le Ce^{4M-3At}\int g^4\le Ce^{-3At}\lambda^{-4}`$. Sum over M ≤ N. For the second claim let ν̄(B(x,ϱ)) > e<sup>2t</sup> ϱ, ϱ ∈ [ϱ<sub>\*</sub>,1], |x−x′| ≤ 8λ<sup>−1</sup>ϱ<sub>\*</sub> and $`\varrho'=\varrho+8\lambda^{-1}\varrho_*\le9\lambda^{-1}\varrho`$. Then $`\bar\nu(B(x',\varrho'))>e^{2t}\frac\lambda9\varrho'\ge e^{3t/2}\varrho'`$; as ν̄(𝕋) = 2 this forces ϱ′ ≤ 1. □

**7.2 The path.** Let Y<sub>0</sub> be a word of size L<sub>0</sub> and G<sub>i</sub>, 0 ≤ i < I, words of size a<sub>i</sub>, all independent, and Y<sub>i+1</sub> = Y<sub>i</sub> G<sub>i</sub>. We realise them by consecutive blocks of the sequence g<sub>1</sub>, g<sub>2</sub>, …; so Y<sub>i</sub> = W<sub>τ<sub>i</sub></sub> with stopping times τ<sub>0</sub> < τ<sub>1</sub> < … < τ<sub>I</sub>, and G<sub>i</sub> is independent of 𝒢<sub>i</sub> := ℱ<sub>τ<sub>i</sub></sub>. Let ℓ<sub>i</sub> = log‖Y<sub>i</sub>‖<sup>2</sup>. Clearly ℓ<sub>i</sub> ≤ L<sub>i</sub>+i+1.

> **Lemma 7.3.** Outside an event Ω<sub>0</sub><sup>c</sup> of probability ≤ e<sup>−t/2</sup> we have ℓ<sub>i</sub> ≥ L<sub>i</sub>−t<sub>1</sub> for all i ≤ I and τ<sub>I</sub> ≤ (I+1)m<sub>\*</sub>.

*Proof.* $`\|gh\|\ge\|h\||ge_{\alpha(h)}|\ge\|g\|\|h\||\sin(\beta(g)-\alpha(h))|`$ by (1.2). By Lemma 7.1(b), conditionally on 𝒢<sub>i</sub>, $`|\sin(\beta(Y_i)-\alpha(G_i))|\le e^{-t}`$ has probability $`\le e^{t/100}(2e^{-t})^{3/4}\le e^{-0.7t}`$; otherwise $`\ell_{i+1}\ge\ell_i+a_i-2t`$. The bound for τ<sub>I</sub> was noted above. □

**7.3 Partitions of the group.** For F ∈ SL<sub>2</sub>(ℝ), δ > 0 let $`𝔅(F,\delta)=\{F\exp(\delta U):U\in{𝔰𝔩}_2(ℝ),|U|\le1\}`$, |U| the operator norm. There is an absolute δ<sub>\*</sub> ∈ (0,⅒) such that for all radii below δ<sub>\*</sub>:

* (P1) W ∈ 𝔅(F,δ) ⇔ F ∈ 𝔅(W,δ); then $`e^{-\delta}\|F\|\le\|W\|\le e^\delta\|F\|`$; W ∈ 𝔅(F,δ), W′ ∈ 𝔅(W,δ′) imply W′ ∈ 𝔅(F,2(δ+δ′)); and $`F\exp(\delta U')\in𝔅(F\exp(\delta U),2\delta|U-U'|)`$ for |U|, |U′| ≤ 1.
* (P2) If W ∈ 𝔅(F,δ), then $`WG^{-1}\in𝔅(FG^{-1},\delta\|G\|^2)`$, because $`\exp(\delta U)G^{-1}=G^{-1}\exp(\delta GUG^{-1})`$.
* (P3) For each δ there is a countable Borel partition 𝒫<sub>δ</sub> of SL<sub>2</sub>(ℝ) such that every cell Q is contained in 𝔅(F<sub>Q</sub>,δ) for some F<sub>Q</sub>, every 𝔅(F,ϱ′δ) with ϱ′ ≥ 1 meets at most Cϱ′<sup>3</sup> cells, and at most Cδ<sup>−3</sup>e<sup>ℓ</sup> cells meet {‖W‖<sup>2</sup> ≤ e<sup>ℓ</sup>}, ℓ ≥ 0.

(P1) follows from the smoothness of $`(X,X')\mapsto\log(e^{-X}e^{X'})`$ near 0, which vanishes for X = X′. For (P3) take a maximal family of disjoint sets 𝔅(F<sub>k</sub>,δ/8); the sets 𝔅(F<sub>k</sub>,δ/2) cover; put $`Q_k=𝔅(F_k,\delta/2)\setminus\bigcup_{l<k}𝔅(F_l,\delta/2)`$. Haar measure is left invariant, vol 𝔅(F,δ) ≍ δ<sup>3</sup> and $`\mathrm{vol}\{\|W\|^2\le e^\ell\}\le Ce^\ell`$; the counting statements follow by comparing volumes.

Let P<sub>i</sub> be the law of Y<sub>i</sub> on SL<sub>2</sub>(ℝ), δ<sub>i</sub> = e<sup>−j<sub>i</sub></sup>, $`\delta_i^+=e^{-j_i+2a_i}`$. For W ∈ SL<sub>2</sub>(ℝ) let Q<sub>i</sub>(W), Q<sub>i</sub><sup>+</sup>(W) be the cells of 𝒫<sub>δ<sub>i</sub></sub> and 𝒫<sub>δ<sub>i</sub><sup>+</sup></sub> containing W, and
```math
V_i=-\log P_i(Q_i(Y_i)),\qquad V_i^+=-\log P_i(Q_i^+(Y_i)).
```
These are functions of Y<sub>i</sub>. All random matrices here have countably many values, so there are no questions of measurability.

> **Proposition 7.4.** For λ small and N ≥ N<sub>0</sub>:
> (a) V<sub>0</sub> ≥ ½c<sub>2</sub>n always;
> (b) V<sub>I</sub> ≤ ℓ<sub>I</sub>+3j<sub>I</sub>+t outside an event of probability ≤ e<sup>−t/2</sup>;
> (c) for each i < I, $`V_{i+1}\ge V_i^++(\ell_{i+1}-\ell_i)-5t`$ outside an event of probability ≤ 4e<sup>−t/2</sup>;
> (d) outside an event of probability ≤ e<sup>−t/3</sup> there is i < I with V<sub>i</sub>−V<sub>i</sub><sup>+</sup> ≥ r.

*Proof of (d) from (a)–(c).* On the good events, adding (c) for i = 0, …, I−1,
```math
V_I-\ell_I\ge V_0-\ell_0-\sum_{i< I}(V_i-V_i^+)-5tI .
```
With (a), (b), $`\ell_0\le L_0+1=\frac{c_2n}{100}+1`$ and $`3j_I\le\frac{3c_2n}{100}`$ we get $`\sum_{i<I}(V_i-V_i^+)\ge c_2n(\frac12-\frac1{100}-\frac3{100})-1-t-5tI\ge\frac14c_2n=Ir`$.

*Proof of (a).* Here λ has to be small: we need $`\epsilon=C_1\lambda^{1/3}\le c_2/200`$. Then $`\|W_m\|^2\le e^{2\epsilon m}<e^{L_0}`$ for m < n, so τ<sub>0</sub> ≥ n. Let Q ∈ 𝒫<sub>δ<sub>0</sub></sub> and n ≤ m ≤ m<sub>\*</sub>. On {τ<sub>0</sub> = m,W<sub>m</sub> ∈ Q} the matrix $`G=g_{n+1}\cdots g_m=W_n^{-1}W_m`$ satisfies $`\|G\|\le e^{\epsilon n}e^{(L_0+1)/2}\le e^{L_0+1}`$, and $`\|W_m-F_Q\|\le4\delta_0\|W_m\|`$; hence $`\|W_n-F_QG^{-1}\|\le4\delta_0e^{(L_0+1)/2}e^{L_0+1}\le e^{-N/2}\le e^{-2n^{12}}`$, because j<sub>0</sub> = N−L<sub>0</sub> and N ≥ n<sup>16</sup>. As G is independent of W<sub>n</sub>, Lemma 3.5 gives $`ℙ(\tau_0=m,W_m\in Q)\le e^{-c_2n}`$ (its hypothesis n ≥ C<sub>2</sub> log(2/λ) holds for λ small since $`n\ge\frac12N_0^{1/16}-1`$). Summing over m ≤ m<sub>\*</sub> and adding $`ℙ(\tau_0>m_*)\le e^{-4N}`$ we get $`P_0(Q)\le e^{-c_2n/2}`$.

*Proof of (b).* For an integer ℓ ≥ 0, at most Cδ<sub>I</sub><sup>−3</sup>e<sup>ℓ+1</sup> cells of 𝒫<sub>δ<sub>I</sub></sub> meet {‖W‖<sup>2</sup> ≤ e<sup>ℓ+1</sup>}. So $`ℙ(\ell\le\ell_I<\ell+1,\ V_I>\ell_I+3j_I+t)\le Ce^{3j_I+\ell+1}e^{-\ell-3j_I-t}`$. Sum over 0 ≤ ℓ ≤ 2N.

*Proof of (c).* Write Y = Y<sub>i</sub>, G = G<sub>i</sub>, Y′ = Y<sub>i+1</sub> = YG, a = a<sub>i</sub>. For Q ∈ 𝒫<sub>δ<sub>i</sub><sup>+</sup></sub> and Z ∈ 𝒫<sub>δ<sub>i+1</sub></sub> put $`p(Q,Z)=\sup_{W\in Q}ℙ(WG\in Z)`$ and ℓ(Q) = log‖F<sub>Q</sub>‖<sup>2</sup>. By independence
```math
ℙ(Y\in Q,Y'\in Z)\le P_i(Q)\,p(Q,Z).\qquad(7.1)
```
If W ∈ Q, W′ = WG ∈ Z, then $`W=W'G^{-1}\in𝔅(F_ZG^{-1},\delta_{i+1}\|G\|^2)`$ by (P2), and
```math
\delta_{i+1}\|G\|^2\le e^{-j_i+a}e^{a+1}=e\,\delta_i^+.\qquad(7.2)
```
*Call Z good if it contains a matrix z with −β(z) ∉ X<sub>2</sub>(e<sup>−a</sup>)*; fix such a z = z<sub>Z</sub> and put ℓ(Z) = log‖z‖<sup>2</sup>.

*Claim: for good Z, $`\ \Sigma(Z):=\sum_{Q}e^{\ell(Z)-\ell(Q)}p(Q,Z)\le e^{3t}`$, the sum over the Q ∈ 𝒫<sub>δ<sub>i</sub><sup>+</sup></sub> with P<sub>i</sub>(Q) > 0.* For an integer ℓ ≥ 0 let 𝒬<sub>ℓ</sub> be the set of these Q with p(Q,Z) > 0 and ℓ ≤ ℓ(Q) < ℓ+1. For each value of G, by (7.2) and (P3), there are at most C cells Q such that WG ∈ Z for some W ∈ Q. If there is one in 𝒬<sub>ℓ</sub>, then, as zG<sup>−1</sup> and W both lie in $`𝔅(F_ZG^{-1},e\delta_i^+)`$, $`\|zG^{-1}\|^2\le e^{\ell+3}`$; on the other hand $`\|zG^{-1}\|\ge\|G\||ze_{\beta(G)}|\ge\|G\|\|z\||\sin(\beta(G)-\beta(z))|`$, since α(G<sup>−1</sup>) = β(G). So
```math
\sum_{Q\in𝒬_\ell}p(Q,Z)\le𝔼\,\#\{Q\in𝒬_\ell:\exists W\in Q,\ WG\in Z\}\le C\,ℙ\big(|\sin(\beta(G)-\beta(z))|\le\varrho_\ell\big),\qquad\varrho_\ell=e^{(\ell+3-a-\ell(Z))/2}.
```
If 𝒬<sub>ℓ</sub> ≠ ∅, then ℓ(Z) ≤ ℓ(Q)+a+3 for some Q ∈ 𝒬<sub>ℓ</sub> (norms are submultiplicative), so
```math
\ell(Z)-\ell-a\le4\qquad\text{and}\qquad\varrho_\ell\ge e^{-a-1/2}.\qquad(7.3)
```
By Lemma 5.2 (as in Lemma 7.1) the last probability is at most $`2(m_*+1)\nu_1(B(-\beta(z),2\varrho_\ell+8\lambda^{-1}e^{-a}))+e^{-4N}`$. Here the radius is between e<sup>−a</sup> and 16λ<sup>−1</sup>ϱ<sub>ℓ</sub>. Because −β(z) ∉ X<sub>2</sub>(e<sup>−a</sup>), the ν<sub>1</sub>-measure is at most 16λ<sup>−1</sup>e<sup>2t</sup> ϱ<sub>ℓ</sub> (trivially so if the radius exceeds 1). Hence, using (7.3),
```math
\sum_{Q\in𝒬_\ell}e^{\ell(Z)-\ell(Q)}p(Q,Z)\le e^{2.5t}e^{\ell(Z)-\ell}e^{(\ell+3-a-\ell(Z))/2}=e^{2.5t}e^{(\ell(Z)-\ell-a+3)/2}\le e^{2.5t+4}.
```
There are at most CN relevant values of ℓ (as P<sub>i</sub>(Q) > 0). This proves the claim. (No lower bound for ℓ(Z)−ℓ(Q) is needed.)

Let π(Q|Z) = ℙ(Y ∈ Q | Y′ ∈ Z) and $`\tilde\pi(Q|Z)=e^{-3t}e^{\ell(Z)-\ell(Q)}p(Q,Z)`$. For good Z, ∑<sub>Q</sub> π̃(Q|Z) ≤ 1, so
```math
ℙ\big(\pi(Q_i^+(Y)|Z)< e^{-t}\tilde\pi(Q_i^+(Y)|Z)\ \big|\ Y'\in Z\big)=\sum_{Q:\pi< e^{-t}\tilde\pi}\pi(Q|Z)\le e^{-t}.
```
If Y ∈ Q, Y′ ∈ Z, Z is good and $`\pi(Q|Z)\ge e^{-t}\tilde\pi(Q|Z)`$, then by (7.1)
```math
P_{i+1}(Z)=\frac{ℙ(Y\in Q,Y'\in Z)}{\pi(Q|Z)}\le\frac{P_i(Q)\,p(Q,Z)}{e^{-4t}e^{\ell(Z)-\ell(Q)}p(Q,Z)}=e^{4t}e^{-(\ell(Z)-\ell(Q))}P_i(Q),
```
that is, $`V_{i+1}\ge V_i^++\ell(Z)-\ell(Q)-4t\ge V_i^++\ell_{i+1}-\ell_i-5t`$. It remains to bound the probability that the cell of Y′ is not good. In this case $`\beta(Y_{i+1})\in-X_2(e^{-a})`$. On Ω<sub>0</sub> we have $`\ell_{i+1}\ge L_{i+1}-t_1\ge L_0+a_i-t_1\ge a_i`$ and τ<sub>i+1</sub> ≤ (I+1)m<sub>\*</sub>. So by Lemmas 5.2 and 7.2 this probability is at most
```math
e^{-t/2}+2((I+1)m_*+1)\,\nu_1\big(B(X_2(e^{-a}),8\lambda^{-1}e^{-a})\big)\le e^{-t/2}+e^{t/10}\bar\nu(X_{3/2})\le2e^{-t/2}.\qquad\square
```

*Meaning.* V<sub>i</sub>−ℓ<sub>i</sub> is the entropy of Y<sub>i</sub> at resolution δ<sub>i</sub> in excess of the entropy which is "used up" by the one-dimensional limit set. It starts at ≥ ⅖c<sub>2</sub>n, it must be ≤ 3j<sub>I</sub>+t at the end, and by (c) it can only decrease if at some scale the conditional law of Y<sub>i</sub> in a coarse cell of size δ<sub>i</sub><sup>+</sup> is spread over many fine cells of size δ<sub>i</sub>. Such a "branching" is what the next section exploits.
## 8. Proof of Proposition 6.2, second part: the gain from a branching

We keep the assumptions and notation of Section 7. Let χ: ℝ → [0,1] be smooth and even, χ = 0 on [−1,1], χ = 1 outside [−2,2], monotone on [1,2].

**8.1 Decomposition of ν<sub>q</sub>.** Let i<sup>\*</sup> be the first i < I with V<sub>i</sub>−V<sub>i</sub><sup>+</sup> ≥ r, i<sup>\*</sup> = ∞ if there is none. The event {i<sup>\*</sup> = i} belongs to 𝒢<sub>i</sub>. If i<sup>\*</sup> = i < ∞ we let Y<sub>i</sub> be followed by H = H<sub>1</sub>H<sub>2</sub>⋯H<sub>8</sub>, where the H<sub>l</sub> are independent words of size b<sub>i</sub>/8, b<sub>i</sub> = 0.96j<sub>i</sub>, independent of 𝒢<sub>i</sub> (they are realised by the letters after τ<sub>i</sub>). Let |H| be the number of letters of H. The number 𝝉 = τ<sub>i</sub>+|H| on {i<sup>\*</sup> = i}, 𝝉 = τ<sub>I</sub> on {i<sup>\*</sup> = ∞}, is an a.s. finite stopping time. Apply (2.6) with 𝝉 and φ = Ψ<sub>N</sub>(x−·):
```math
\Delta_N\nu_q=\Delta_N𝒩+𝔼\sum_{k<𝝉}(1-q)q^k\Delta_N\big((W_k)_*\rho_0\big),\qquad𝒩=𝔼\big[q^{𝝉}(W_{𝝉})_*\nu_q\big]\le\nu_q .
```

*Killed part.* Let k < 𝝉. If k < τ<sub>0</sub>, $`\|W_k\|^2<e^{L_0}`$; if τ<sub>l</sub> ≤ k < τ<sub>l+1</sub>, $`\|W_k\|^2\le e^{L_l+l+1+a_l}=e^{N-j_{l+1}+l+1}`$; and if W<sub>k</sub> ends inside H, $`\|W_k\|^2\le e^{L_i+i+1}e^{b_i+8}=e^{N-0.04j_i+i+9}`$. As $`j_l\ge\frac{c_2n}{200}`$, in all cases $`\|W_k\|^2\le e^{N-c_2n/10^4}`$. By (1.8), for |j| ≥ e<sup>N−1</sup>, $`|\widehat{(W_kA)_*m}(j)|\le\exp(-|j|/\|W_kA\|^2)\le\exp(-\frac1{12}e^{c_2n/10^4})`$. Hence the killed part has L<sup>2</sup>-norm $`\le Ce^{N/2}\exp(-\frac1{12}e^{c_2n/10^4})\le e^{-N}`$.

*Good and bad part of 𝒩.* For Q ∈ 𝒫<sub>δ<sub>i</sub><sup>+</sup></sub> let F<sub>Q</sub> be as in (P3) and put
```math
w_0(Q,H)=\chi\big(e^t\sin(\beta(F_Q)-\alpha(H_1))\big)\prod_{l=1}^7\chi\big(e^t\sin(\beta(H_l)-\alpha(H_{l+1}))\big),\qquad w_2(H,z)=\chi\big(e^t\sin(z-\beta(H_8))\big).
```
Let μ<sub>i</sub> be the measure $`\mu_i(B)=𝔼[1_{i^*=i}1_{\ell_i\ge L_i-t_1}q^{\tau_i}1_{Y_i\in B}]`$ on SL<sub>2</sub>(ℝ), so μ<sub>i</sub> ≤ P<sub>i</sub>, and
```math
𝒩_i=\sum_{Q\in𝒫_{\delta_i^+}}𝔼_H\int_Q\int w_0(Q,H)w_2(H,z)\,q^{|H|}\,\delta_{WHz}\;d\nu_q(z)\,d\mu_i(W),\qquad𝒩=\sum_{i< I}𝒩_i+𝒩_{bad}.
```
Then 0 ≤ 𝒩<sub>bad</sub> ≤ ν<sub>q</sub>, and its mass is at most ℙ(i<sup>\*</sup> = ∞)+ℙ(Ω<sub>0</sub><sup>c</sup>) plus the probability that one of the 9 cut-offs is not 1. In each cut-off one of the two angles is independent of the other one and has the law of α(H<sub>l</sub>), or ν<sub>q</sub>; so by Lemma 7.1 this probability is $`\le9e^{t/100}(4e^{-t})^{3/4}`$. By Proposition 7.4(d) $`𝒩_{bad}(𝕋)\le e^{-t/4}`$. The function $`f=\int|\Psi_N(\cdot-y)|d𝒩_{bad}(y)`$ satisfies ‖f‖<sub>1</sub> ≤ Ce<sup>−t/4</sup> and, by (6.1) and 𝐑(N), ‖f‖<sub>4</sub> ≤ Cλ<sup>−1</sup>. By Hölder $`\|\Delta_N𝒩_{bad}\|_2\le\|f\|_1^{1/3}\|f\|_4^{2/3}\le e^{-t/13}`$.

So Proposition 6.2 follows from

> **Proposition 8.1.** $`\|\Delta_N𝒩_i\|_{L^2}\le e^{-t/2}`$ for each i < I.

Indeed then $`\|\Delta_N\nu_q\|_2\le Ie^{-t/2}+e^{-t/13}+e^{-N}\le e^{-t/14}\le e^{-N^{1/80}}`$ for λ small.

From now on i is fixed; j = j<sub>i</sub>, a = a<sub>i</sub> = j/1000, b = b<sub>i</sub> = 0.96j, L = L<sub>i</sub> = N−j, δ = δ<sub>i</sub> = e<sup>−j</sup>, $`\delta^+=\delta_i^+=e^{-j+2a}`$. Note r ≤ j/50. The branching enters only through

> **(8.1)** *For W ∈ SL<sub>2</sub>(ℝ), Q ∈ 𝒫<sub>δ<sup>+</sup></sub> and ϱ′ ≥ 1 with ϱ′δ ≤ δ<sub>\*</sub>: $`\ \mu_i(Q\cap𝔅(W,\varrho'\delta))\le C\varrho'^3e^{-r}P_i(Q)`$.*

Indeed, 𝔅(W,ϱ′δ) meets at most Cϱ′<sup>3</sup> cells Q′ ∈ 𝒫<sub>δ</sub>. If μ<sub>i</sub>(Q∩Q′) > 0, then V<sub>i</sub>−V<sub>i</sub><sup>+</sup> ≥ r for a value of Y<sub>i</sub> in Q∩Q′, which means $`P_i(Q')\le e^{-r}P_i(Q)`$; so $`\mu_i(Q\cap Q')\le e^{-r}P_i(Q)`$.

**8.2 Linearisation.** For W ∈ Q ⊂ 𝔅(F<sub>Q</sub>,δ<sup>+</sup>) write W = F<sub>Q</sub> exp(δ<sup>+</sup> U<sub>W</sub>), |U<sub>W</sub>| ≤ 1. For $`U\in{𝔰𝔩}_2(ℝ)`$ let $`\Lambda_x(U)=\langle e_x^\perp,Ue_x\rangle`$, a linear function of U with |Λ<sub>x</sub>(U)| ≤ |U|. Put M = F<sub>Q</sub> H and
```math
\widetilde X=\alpha(M)-\|M\|^{-2}\cot(z-\beta(H_8))+\frac{\|H\|^2}{\|M\|^2}\,\delta^+\Lambda_{\alpha(H_1)}(U_W),\qquad\widetilde H^2=\prod_{l=1}^8\|H_l\|^2\prod_{l=1}^7\sin^2(\beta(H_l)-\alpha(H_{l+1})).
```

> **Lemma 8.2.** Let μ<sub>i</sub>(Q) > 0, W ∈ Q, w<sub>0</sub>(Q,H) > 0. Then
> (a) $`e^{b-24t}\le\|H\|^2\le e^{b+8}`$, $`\ |\,\|H\|^2/\widetilde H^2-1|\le e^{-b/8+6t}`$, $`\ e^{L+b-\frac32t_1}\le\|M\|^2\le e^{L+b+\frac32t_1}`$;
> (b) if w<sub>2</sub>(H,z) > 0, then $`|WHz-\widetilde X|\le e^{-N-0.07j}`$ and $`|\widetilde X-\alpha(M)|\le e^{-L-b+2t_1}`$;
> (c) $`\|WH\|^2\ge e^{L+b-\frac32t_1}`$ and $`|\alpha(WH)-\alpha(M)|\le\varrho_\sharp:=e^{-L-b+3t_1}`$.

*Proof.* Let F = F<sub>Q</sub>. Since μ<sub>i</sub>(Q) > 0, ‖F‖<sup>2</sup> is between e<sup>L−1.1t<sub>1</sub></sup> and e<sup>L+1.1t<sub>1</sub></sup>. Put K<sub>l</sub> = H<sub>1</sub>⋯H<sub>l</sub>. By induction on l
```math
\|K_l\|^2\ge e^{lb/8-3lt},\qquad|\beta(K_l)-\beta(H_l)|\le e^{-b/8+2t}:
```
if this holds for l, then $`|\sin(\beta(K_l)-\alpha(H_{l+1}))|\ge e^{-t}-e^{-b/8+2t}\ge\frac12e^{-t}`$, so $`\|K_{l+1}\|\ge\frac12e^{-t}\|K_l\|\|H_{l+1}\|`$ (see the proof of Lemma 7.3), and by (1.4) $`|\sin(\beta(K_{l+1})-\beta(H_{l+1}))|\le2e^t\|H_{l+1}\|^{-2}`$. This gives the bounds for ‖H‖. By (1.5), $`\|K_{l+1}\|^2=\|K_l\|^2\|H_{l+1}\|^2\big(\sin^2(\beta(H_l)-\alpha(H_{l+1}))+O(e^{-b/8+2t})\big)`$, where sin<sup>2</sup> ≥ e<sup>−2t</sup>; multiplying the seven relations we get the statement on H̃<sup>2</sup>. By (1.4)
```math
|\alpha(H)-\alpha(H_1)|\le\tfrac\pi2\frac{\|H_2\cdots H_8\|}{\|H_1\|\|H\|}\le e^{-b/8+14t}.\qquad(8.2)
```
So $`|\sin(\beta(F)-\alpha(H))|\ge\frac12e^{-t}`$, $`\|M\|\ge\frac12e^{-t}\|F\|\|H\|`$, which proves (a), and by (1.4) $`|\beta(M)-\beta(H)|\le\pi e^t\|H\|^{-2}`$; hence $`|\beta(M)-\beta(H_8)|\le e^{-b/8+3t}`$.

(b) Let y = Hz. As $`|\sin(z-\beta(H))|\ge\frac12e^{-t}`$, (1.3) gives $`|y-\alpha(H)|\le e^{-b+26t}`$. In the 4δ<sup>+</sup>-neighbourhood of y we have $`|\sin(\cdot-\beta(F))|\ge\frac14e^{-t}`$, so $`F'=|Fe_\cdot|^{-2}\le16e^{2t}\|F\|^{-2}`$ and $`|F''|\le2|Fe_\cdot|^{-3}\|F\|\le Ce^{3t}\|F\|^{-2}`$. Since $`\exp(\delta^+U)y=y+\delta^+\Lambda_y(U)+O((\delta^+)^2)`$,
```math
WHz=Fy+F'(y)\,\delta^+\Lambda_y(U_W)+O\big(e^{3t}\|F\|^{-2}(\delta^+)^2\big).
```
We compare the errors with e<sup>−N</sup> = e<sup>−L−j</sup>, using $`\|F\|^{-2}\le e^{-L+1.1t_1}`$.
1. $`e^N\cdot e^{3t}\|F\|^{-2}(\delta^+)^2\le e^{-j+4a+2t_1}`$.
2. $`\|H\||Fe_{\alpha(H)}|\le\|M\|\le\|H\||Fe_{\alpha(H)}|+\|H\|^{-1}\|F\|`$ (write a unit vector in the basis of the singular vectors of H), so $`F'(\alpha(H))=\frac{\|H\|^2}{\|M\|^2}(1+O(e^t\|H\|^{-2}))`$; with $`|F'(y)-F'(\alpha(H))|\le Ce^{3t}\|F\|^{-2}e^{-b+26t}`$ the replacement of F′(y) by ‖H‖<sup>2</sup>/‖M‖<sup>2</sup> costs, after multiplication by δ<sup>+</sup> e<sup>N</sup>, at most e<sup>2a−b+2t<sub>1</sub></sup>.
3. By (8.2), $`|y-\alpha(H_1)|\le e^{-b/8+15t}`$, and $`\|H\|^2/\|M\|^2\le4e^{2t}\|F\|^{-2}`$; so replacing Λ<sub>y</sub> by Λ<sub>α(H<sub>1</sub>)</sub> costs at most $`e^{-N}e^{2a-b/8+2t_1}`$, and b/8−2a = 0.118j.
4. $`Fy=Mz=\alpha(M)-\arctan(\|M\|^{-2}\cot(z-\beta(M)))`$. Here $`|\sin(z-\beta(M))|\ge\frac12e^{-t}`$ and $`|\cot(z-\beta(M))-\cot(z-\beta(H_8))|\le2e^{2t}e^{-b/8+3t}`$. So replacing Mz by the first two terms of X̃ costs at most $`\|M\|^{-2}e^{-b/8+6t}+8e^{3t}\|M\|^{-6}\le e^{-N}(e^{j-b-b/8+2t_1}+e^{-j})`$, and j−b−b/8 = −0.08j.

Since t<sub>1</sub> ≤ j/10<sup>5</sup> the sum of all errors is ≤ e<sup>−N−0.07j</sup>. Finally $`|\widetilde X-\alpha(M)|\le e^{-L-b+\frac32t_1+t}+4e^{2t}e^{-L+1.1t_1}e^{-j+2a}\le e^{-L-b+2t_1}`$, as j−2a−b = 0.038j.

(c) $`\|WH\|\ge\|H\||We_{\alpha(H)}|=\|H\||F\exp(\delta^+U_W)e_{\alpha(H)}|\ge\frac18e^{-t}\|F\|\|H\|`$ gives the first claim. Take z<sub>0</sub> = β(H<sub>8</sub>)+π/2. By (b) $`|WHz_0-\alpha(M)|\le\frac12\varrho_\sharp`$. By (1.4) β(WH) is close to β(H) and to β(H<sub>8</sub>), so $`|\sin(z_0-\beta(WH))|\ge\frac12`$ and by (1.3) $`|WHz_0-\alpha(WH)|\le2\|WH\|^{-2}\le\frac12\varrho_\sharp`$. □

**8.3 Reduction to a mean value over H.** All sums over Q are over the Q ∈ 𝒫<sub>δ<sup>+</sup></sub> with μ<sub>i</sub>(Q) > 0. We have $`\Delta_N𝒩_i=\sum_Q𝔼_Hf_{Q,H}`$ with $`f_{Q,H}(x)=q^{|H|}w_0(Q,H)\int_Q\int\Psi_N(x-WHz)w_2(H,z)d\nu_q(z)d\mu_i(W)`$. Let f̃<sub>Q,H</sub> be the same expression with X̃ instead of WHz. Put $`f_0(x)=\int e^N(1+e^N|x-y|)^{-4}d\nu_q(y)`$; by (6.1) and 𝐑(N), ‖f<sub>0</sub>‖<sub>4</sub> ≤ Cλ<sup>−1</sup>. Recall 𝒩<sub>i</sub> ≤ ν<sub>q</sub>.

* *On X<sub>2</sub>*: |Δ<sub>N</sub> 𝒩<sub>i</sub>| ≤ Cf<sub>0</sub> and $`\|1_{X_2}f_0\|_2\le|X_2|^{1/4}\|f_0\|_4\le e^{-0.9t}`$ by Lemma 7.2.
* *Replacing f by f̃*: by Lemma 8.2(b), $`|\Psi_N(x-WHz)-\Psi_N(x-\widetilde X)|\le Ce^{-0.07j}e^N(1+e^N|x-WHz|)^{-4}`$. So $`\sum_Q𝔼_H|f_{Q,H}-\tilde f_{Q,H}|\le Ce^{-0.07j}f_0`$, with L<sup>2</sup>-norm ≤ e<sup>−0.06j</sup>.
* *Tails*: if |x−α(M)| > ϱ<sub>♯</sub>, then |x−X̃| ≥ ½ϱ<sub>♯</sub> and $`|\Psi_N(x-\widetilde X)|\le C(e^N\varrho_\sharp)^{-1}e^N(1+e^N|x-WHz|)^{-4}`$, where $`e^N\varrho_\sharp\ge e^{j-b}=e^{0.04j}`$. So $`\sum_Q𝔼_H1_{|x-\alpha(M)|>\varrho_\sharp}|\tilde f_{Q,H}(x)|\le Ce^{-0.04j}f_0(x)`$, with L<sup>2</sup>-norm ≤ e<sup>−0.03j</sup>.

There remains $`g(x)=\sum_Q𝔼_H1_{|x-\alpha(F_QH)|\le\varrho_\sharp}\tilde f_{Q,H}(x)`$ for x ∉ X<sub>2</sub>. By Cauchy–Schwarz
```math
|g(x)|^2\le𝒦(x)\sum_QP_i(Q)^{-1}𝔼_H|\tilde f_{Q,H}(x)|^2,\qquad𝒦(x)=\sum_QP_i(Q)\,ℙ_H\big(w_0(Q,H)>0,\ |x-\alpha(F_QH)|\le\varrho_\sharp\big).
```
By Lemma 8.2(c), with Y<sub>i</sub> followed by an independent H (so that Y<sub>i</sub> H is one of the W<sub>m</sub>), and by Lemma 5.1,
```math
𝒦(x)\leℙ\big(\|Y_iH\|^2\ge e^{L+b-\frac32t_1},\ |x-\alpha(Y_iH)|\le2\varrho_\sharp\big)\le2\nu_1(B(x,3\varrho_\sharp))\le6e^{2t}\varrho_\sharp\qquad(x\notin X_2).
```
Hence
```math
\int_{𝕋\setminus X_2}|g|^2\le6e^{2t}\varrho_\sharp\sum_QP_i(Q)^{-1}\,𝔼_H\|\tilde f_{Q,H}\|^2_{L^2(𝕋)}.\qquad(8.3)
```

*Plancherel.* Let ψ(u) = ϕ(u)−ϕ(eu), supported in [e<sup>−1</sup>,e], so $`\Psi_N(x)=\frac1\pi\sum_{k}\psi(|k|e^{-N})e^{-2ikx}=\sum_{l\inℤ}\Psi_N^{ℝ}(x+\pi l)`$ with $`\Psi^{ℝ}_N(x)=\frac1\pi\int_{ℝ}\psi(|\xi|e^{-N})e^{-2i\xi x}d\xi`$. By Lemma 8.2(b) X̃ varies in an arc of length ≤ ¼ around α(M), which we lift to ℝ. The terms l ≠ 0 contribute at most Cμ<sub>i</sub>(Q)e<sup>−2N</sup> on the fundamental interval centred at α(M). Hence $`\|\tilde f_{Q,H}\|_{L^2(𝕋)}^2\le2\|\tilde f^{ℝ}_{Q,H}\|^2_{L^2(ℝ)}+Ce^{-4N}\mu_i(Q)^2`$, and by Plancherel's theorem with the substitution τ = 2ξ‖M‖<sup>−2</sup>
```math
\|\tilde f^{ℝ}_{Q,H}\|_{L^2(ℝ)}^2=\frac{q^{2|H|}w_0^2\|M\|^2}{2\pi}\int_{ℝ}\psi\big(\tfrac12|\tau|\|M\|^2e^{-N}\big)^2\,|\Xi_{H_8}(\tau)|^2\,|\Phi_Q(\tau\|H\|^2\delta^+,H_1)|^2\,d\tau,
```
```math
\Xi_{H_8}(\tau)=\int e^{-i\tau\cot(z-\beta(H_8))}w_2(H,z)\,d\nu_q(z),\qquad\Phi_Q(\zeta,H_1)=\int_Qe^{i\zeta\Lambda_{\alpha(H_1)}(U_W)}d\mu_i(W).
```
By Lemma 8.2(a) the factor ψ vanishes unless |τ| ∈ [τ<sub>−</sub>,τ<sub>+</sub>], $`\tau_\pm=e^{j-b\pm2t_1}`$. All factors are non-negative; so we may bound $`q^{2|H|}\psi^2\le1_{[\tau_-,\tau_+]}(|\tau|)`$ and $`\|M\|^2\le e^{L+b+\frac32t_1}`$. Since $`\varrho_\sharp e^{L+b+\frac32t_1}=e^{4.5t_1}`$, (8.3) becomes
```math
\int_{𝕋\setminus X_2}|g|^2\le e^{5t_1}\sum_QP_i(Q)^{-1}𝒴_Q+e^{-3N},\qquad𝒴_Q=\int_{\tau_-\le|\tau|\le\tau_+}𝔼_H\Big[w_0^2\,|\Xi_{H_8}(\tau)|^2\,|\Phi_Q(\tau\|H\|^2\delta^+,H_1)|^2\Big]d\tau.\qquad(8.4)
```

> **Lemma 8.3.** $`𝒴_Q\le e^{-r/70}P_i(Q)^2`$ for every Q with μ<sub>i</sub>(Q) > 0.

As ∑<sub>Q</sub> P<sub>i</sub>(Q) ≤ 1 and t<sub>1</sub> ≤ r/10<sup>5</sup>, the lemma gives $`\int_{𝕋\setminus X_2}|g|^2\le e^{-r/80}`$, and Proposition 8.1 follows (all four contributions are ≤ ¼e<sup>−t/2</sup>).

**8.4 Proof of Lemma 8.3.**

*Step 1: $`\int_{|\tau|\le\tau_+}|\Xi_{H_8}(\tau)|^2d\tau\le e^{t_1}`$ for every H<sub>8</sub>.* For a finite measure m′ on ℝ and T > 0, $`\int_{|\tau|\le T}|\int e^{i\tau v}dm'(v)|^2d\tau\le CT^2\int_{ℝ}m'([v-\frac1T,v+\frac1T])^2dv`$ (compare with the Fourier transform 2 sin(τ/T)/τ of 1<sub>[−1/T,1/T]</sub> and use Plancherel). Take T = τ<sub>+</sub> and for m′ the image of w<sub>2</sub>ν<sub>q</sub> under z ↦ −cot(z−β(H<sub>8</sub>)), which lives on |v| ≤ e<sup>t</sup>. With v = −cot(z−β(H<sub>8</sub>)), dv = (1+v<sup>2</sup>)dz, the preimage of $`[v-\frac1T,v+\frac1T]`$ is contained in B(z,2/T). So the integral is $`\le CT^2e^{2t}\int_{𝕋}\nu_q(B(z,\frac2T))^2dz\le Ce^{2t}\lambda^{-2}`$ by 𝐑(N).

*Step 2: replacing ‖H‖<sup>2</sup> by H̃<sup>2</sup>.* Since |Λ<sub>x</sub>(U)| ≤ 1 for |U| ≤ 1, $`\big||\Phi_Q(\zeta,H_1)|^2-|\Phi_Q(\zeta',H_1)|^2\big|\le2|\zeta-\zeta'|\mu_i(Q)^2`$. For |τ| ≤ τ<sub>+</sub> and w<sub>0</sub> > 0, $`|\tau|\delta^+\big|\|H\|^2-\widetilde H^2\big|\le e^{j-b+2t_1}e^{-j+2a}e^{b+9}e^{-b/8+6t}\le e^{-0.1j}`$. By Step 1 the replacement changes 𝒴<sub>Q</sub> by at most $`e^{-0.1j+2t_1}P_i(Q)^2\le\frac12e^{-r/70}P_i(Q)^2`$.

*Step 3.* By Step 1 it now suffices to show: for fixed τ, τ<sub>−</sub> ≤ |τ| ≤ τ<sub>+</sub>, and fixed H<sub>8</sub>,
```math
𝔼_{H_1,\dots,H_7}\big[w_0^2\,|\Phi_Q(\tau\widetilde H^2\delta^+,H_1)|^2\big]\le e^{-r/65}P_i(Q)^2.\qquad(8.5)
```
Write α<sub>l</sub> = α(H<sub>l</sub>), β<sub>l</sub> = β(H<sub>l</sub>). The left side is
```math
\int_Q\int_Qd\mu_i(W)d\mu_i(W')\;𝔼_{H_1..H_7}\big[w_0^2e^{i\Theta}\big],\qquad\Theta=\tau\delta^+\widetilde H^2\Lambda_{\alpha_1}(V),\quad V=U_W-U_{W'} .
```

(3a) *Pairs with |V| ≤ e<sup>−2a+r/10</sup>.* By (P1) $`W\in𝔅(W',2\delta^+|V|)\subset𝔅(W',2e^{r/10}\delta)`$. By (8.1) the μ<sub>i</sub>⊗μ<sub>i</sub>-measure of these pairs is at most $`Ce^{3r/10}e^{-r}P_i(Q)\mu_i(Q)\le Ce^{-0.7r}P_i(Q)^2`$.

(3b) *Pairs with |V| > e<sup>−2a+r/10</sup>, and H<sub>1</sub> with $`|\Lambda_{\alpha_1}(V)|<e^{-r/20}|V|`$.* For $`V=\begin{pmatrix}v_1&v_2\\v_3&-v_1\end{pmatrix}`$ we have $`\Lambda_x(V)=B+A\cos(2x+x_0)`$ with $`B=\frac{v_3-v_2}2`$, $`A^2=v_1^2+(\frac{v_2+v_3}2)^2`$, $`A^2+B^2\ge\frac12|V|^2`$. For ε ≤ ⅒ the set {x: |Λ<sub>x</sub>(V)| < ε|V|} is contained in at most two arcs of length Cε<sup>1/2</sup> (it is empty if |A| < ¼|V|). By Lemma 7.1 the probability of this event is $`\le2e^{t/100}(Ce^{-r/40})^{3/4}\le e^{-r/60}`$.

(3c) *The main case.* Fix W, W′ with |V| > e<sup>−2a+r/10</sup>, and a sign ς ∈ {1,−1}, and let 𝟏 be the indicator of the event $`|\Lambda_{\alpha_1}(V)|\ge e^{-r/20}|V|`$, ςτΛ<sub>α<sub>1</sub></sub>(V) > 0 (an event for H<sub>1</sub>). If w<sub>0</sub> 𝟏 > 0, then ςΘ > 0 and
```math
e^{u_-}\le|\Theta|\le e^{u_+},\qquad u_-=\tfrac r{20}-3t_1,\quad u_+=2a+3t_1,\qquad(8.6)
```
because |τ|δ<sup>+</sup> H̃<sup>2</sup> lies between $`e^{2a-2t_1-25t}`$ and e<sup>2a+2t<sub>1</sub>+9</sup> and $`e^{-r/20}e^{-2a+r/10}\le|\Lambda_{\alpha_1}(V)|\le2`$. Let φ<sub>0</sub> ∈ C<sub>c</sub><sup>∞</sup>((−1,1)) with $`\sum_{u\inℤ}\varphi_0(\cdot-u)=1`$. Then $`w_0^2𝟏e^{i\Theta}=\sum_uw_0^2𝟏\,h_u(\log|\Theta|)`$ with $`h_u(x)=e^{i\varsigma e^x}\varphi_0(x-u)`$, where u runs over the integers in [u<sub>−</sub> − 1,u<sub>+</sub> + 1].

> **Lemma 8.4.** (i) For u ≥ 2, $`h_u(x)=\int_{ℝ}\hat h_u(\sigma')e^{i\sigma'x}d\sigma'`$ with $`\int|\hat h_u|\le Ce^{u/2}`$ and $`\int_{|\sigma'|\notin[e^{u-2},e^{u+2}]}|\hat h_u|\le Ce^{-u}`$. (ii) For |σ′| ≥ 1 the function $`k(x)=|\sin x|^{2i\sigma'}\chi(e^t\sin x)^2`$ on 𝕋 satisfies $`\sup_{m\inℤ}|\int_{𝕋}k(x)e^{2imx}dx|\le C|\sigma'|^{-1/2}`$ and |k′| ≤ Ce<sup>t</sup>|σ′|.

*Proof.* (i) $`2\pi\hat h_u(\sigma')=\int e^{i(\varsigma e^x-\sigma'x)}\varphi_0(x-u)dx`$. The second derivative of the phase has modulus e<sup>x</sup> ≥ e<sup>u−1</sup> on the support; van der Corput's lemma gives $`|\hat h_u|\le Ce^{-u/2}`$. If $`|\sigma'|\notin[e^{u-2},e^{u+2}]`$, the first derivative has modulus ≥ c(e<sup>u</sup>+|σ′|), the higher ones are ≤ Ce<sup>u</sup>, and three integrations by parts give $`|\hat h_u(\sigma')|\le C(e^u+|\sigma'|)^{-3}`$. (ii) On (0,π) the phase 2σ′ log sin x + 2mx has the second derivative −2σ′/sin<sup>2</sup> x, of modulus ≥ 2|σ′|, and the amplitude χ(e<sup>t</sup> sin x)<sup>2</sup> has total variation ≤ 4; use van der Corput's lemma. The bound for k′ is clear since |cot x| ≤ e<sup>t</sup> on the support. □

By Lemma 8.4(i)
```math
\big|𝔼[w_0^2𝟏h_u(\log|\Theta|)]\big|\le Ce^{-u}+Ce^{u/2}\sup_{e^{u-2}\le|\sigma'|\le e^{u+2}}|𝒳_{\sigma'}|,\qquad𝒳_{\sigma'}=𝔼_{H_1..H_7}\big[w_0^2\,𝟏\,|\Theta|^{i\sigma'}\big].\qquad(8.7)
```
Fix σ′, $`e^{u-2}\le|\sigma'|\le e^{u+2}`$, and let k be the kernel of Lemma 8.4(ii). Since $`|\Theta|=|\tau\delta^+|\prod_l\|H_l\|^2\prod_{l\le7}\sin^2(\beta_l-\alpha_{l+1})\,|\Lambda_{\alpha_1}(V)|`$ is a product and so is w<sub>0</sub><sup>2</sup>,
```math
w_0^2𝟏|\Theta|^{i\sigma'}=\big[A_1(H_1,H_2)\big]\,k(\beta_2-\alpha_3)\,\big[A_2(H_3,H_4)\big]\,k(\beta_4-\alpha_5)\,\big[A_3(H_5,H_6,H_7)\big],\qquad|A_1|,|A_2|,|A_3|\le1 .
```
(A<sub>1</sub> contains $`\chi(e^t\sin(\beta(F_Q)-\alpha_1))^2`$, 𝟏, $`|\Lambda_{\alpha_1}(V)|^{i\sigma'}`$, ‖H<sub>1</sub>‖<sup>2iσ′</sup>, ‖H<sub>2</sub>‖<sup>2iσ′</sup> and k(β<sub>1</sub>−α<sub>2</sub>); A<sub>2</sub> contains $`\|H_3\|^{2i\sigma'}\|H_4\|^{2i\sigma'}k(\beta_3-\alpha_4)`$; A<sub>3</sub> the rest, with H<sub>8</sub> fixed.) Let 𝐀 be the complex measure $`𝐀(B)=𝔼[A_1(H_1,H_2)1_{\beta_2\in B}]`$ on 𝕋, $`𝐁(B)=𝔼[A_2(H_3,H_4)1_{(\alpha_3,\beta_4)\in B}]`$ on 𝕋<sup>2</sup>, $`𝐂(B)=𝔼[A_3(H_5,H_6,H_7)1_{\alpha_5\in B}]`$. By independence of H<sub>1</sub>, …, H<sub>7</sub>
```math
𝒳_{\sigma'}=\int\!\!\int\!\!\int k(y_1-y_2)\,k(y_3-y_4)\,d𝐀(y_1)\,d𝐁(y_2,y_3)\,d𝐂(y_4),
```
and |𝐀| ≤ law(β<sub>2</sub>), |𝐁| ≤ law(α<sub>3</sub>)⊗law(β<sub>4</sub>), |𝐂| ≤ law(α<sub>5</sub>). Let r<sub>0</sub> = e<sup>−3u−6</sup>. Then $`r_0\ge e^{-3u_+-9}\ge e^{-6a-10t_1}\ge e^{-b/8}`$. Replace the three measures by their averages over translations by at most r<sub>0</sub> in each variable. As |k′| ≤ Ce<sup>t+u</sup>, this changes 𝒳<sub>σ′</sub> by at most $`Cr_0e^{t+u}\le Ce^{t-2u}`$. The averaged measures have densities 𝐀<sub>0</sub>, 𝐁<sub>0</sub>, 𝐂<sub>0</sub> with
```math
|𝐀_0(y)|\le\tfrac1{2r_0}ℙ(|\beta_2-y|\le r_0),\quad|𝐁_0(y,y')|\le\tfrac1{4r_0^2}ℙ(|\alpha_3-y|\le r_0)ℙ(|\beta_4-y'|\le r_0),\quad|𝐂_0(y)|\le\tfrac1{2r_0}ℙ(|\alpha_5-y|\le r_0),
```
so by Lemma 7.1(b) their L<sup>2</sup>-norms are at most e<sup>t/50</sup>. Since k is even, by Lemma 8.4(ii) and Parseval
```math
|𝒳_{\sigma'}|\le\int\!\!\int|k*𝐀_0(y_2)||𝐁_0(y_2,y_3)||k*𝐂_0(y_3)|+Ce^{t-2u}\le\|k*𝐀_0\|_2\|𝐁_0\|_{L^2(𝕋^2)}\|k*𝐂_0\|_2+Ce^{t-2u}\le C|\sigma'|^{-1}e^{t/10}+Ce^{t-2u}\le Ce^{t-u}.
```
Inserting this into (8.7) we get $`|𝔼[w_0^2𝟏h_u(\log|\Theta|)]|\le Ce^{t-u/2}`$. *(The loss e<sup>u/2</sup> in the passage to the variable σ′ is beaten because there are two independent junctions, each of which gains |σ′|<sup>−1/2</sup>.)* Summing over u ≥ u<sub>−</sub> − 1 and over the two signs ς we obtain in case (3c) at most $`Ce^{t-u_-/2}\le Ce^{t+\frac32t_1-r/40}\le e^{-r/50}`$.

Collecting (3a)–(3c), the left side of (8.5) is at most $`\big(Ce^{-0.7r}+e^{-r/60}+e^{-r/50}\big)P_i(Q)^2\le e^{-r/65}P_i(Q)^2`$. This proves (8.5). With Steps 1 and 2, $`𝒴_Q\le(e^{t_1-r/65}+\frac12e^{-r/70})P_i(Q)^2\le e^{-r/70}P_i(Q)^2`$. This completes the proof of Lemma 8.3, of Proposition 6.2, and of Theorems 2 and 1. $`\blacksquare`$
## 9. Comments

**9.1 What is settled.** Theorem 1 gives the full statement in question: an absolute λ<sub>0</sub> > 0, all real λ with 0 < |λ| ≤ λ<sub>0</sub>, all energies, with C(λ) = C|λ|<sup>−8/3</sup>. In particular all weaker statements (energies |E| ≤ 2−γ; an exceptional set of λ; a logarithmic loss; a density in L<sup>q</sup>, q < ∞) hold as well.

**9.2 What is not settled.** (a) No numerical value of λ<sub>0</sub> is given. The proof needs $`C_1\lambda^{1/3}\le c_2/200`$, where c<sub>2</sub> comes from Theorem B, and many inequalities of the type (6.2) which hold only for extremely small λ. (b) Nothing is said about λ of order one. (c) Continuity or smoothness of the density of states is not proved; the decay obtained for the part of ν<sub>q</sub> at the frequency K = e<sup>N</sup> is only exp(−(log K)<sup>1/80</sup>). (d) The power |λ|<sup>−8/3</sup> is not claimed to be sharp. (e) Only the symmetric Bernoulli law is treated. The symmetry was used in 2.1 and in (2.2), (4.1).

**9.3 What is due to others.** (Versions as read by me.)

* *The question.* J. Bourgain, *An application of group expansion to the Anderson–Bernoulli model*, arXiv:1307.6867v1 (25 July 2013), writes in the introduction: "It is believed that in fact for λ → 0, 𝒩(E) becomes arbitrarily smooth and in particular $`\frac{d𝒩(E)}{dE}`$ is bounded for |λ| small enough." The theorem of that paper gives C<sup>k</sup>-smoothness on ]−2+δ,2−δ[ for algebraic λ, |λ| < λ<sub>0</sub>(C,k), of degree less than C with coefficients of the minimal polynomial at most |λ|<sup>−C</sup>, having a conjugate of modulus at least 1. Theorem 1 answers the second part of the quoted sentence (boundedness), without condition on λ and including the band edges; the first part (smoothness) remains open.
* *Hölder bounds.* J. Bourgain, *On the Furstenberg measure and density of states for the Anderson–Bernoulli model at small disorder*, arXiv:1101.2148v1 (11 January 2011): for δ<sub>0</sub> < |E| < 2−δ<sub>0</sub> the integrated density of states is Hölder with an exponent tending to 1 as λ → 0. E. Hart, B. Virág, arXiv:1506.06385v1 (21 June 2015), theorem in Section 1.2 ("The Result"), for bounded single-site laws of mean 0 and variance 1 and the coupling σ: Hölder exponent 1−460c<sub>0</sub><sup>3</sup>σ/γ on (−2+γ,−γ)∪(γ,2−γ), where c<sub>0</sub> bounds the support. These results are not used.
* *Uniform non-amenability.* E. Breuillard, *Heights on SL<sub>2</sub> and free subgroups*. I read the author's version dated 20 November 2007 on his web page; the paper appeared in the volume *Geometry, Rigidity, and Group Actions* (Chicago, 2011), which I have not seen. Theorem B is Corollary 1.5 there. Corollary 1.11 of the same paper ("weak diophantine property") is a statement of the type of Lemma 3.5 for balls around the identity, with a threshold depending on the generators, deduced from the uniform Tits alternative by an effective Nullstellensatz. Lemma 3.5 is a version with arbitrary centres and an explicit threshold in λ; its proof is an elementary variant (resultants and Liouville's inequality) of that idea.
* *Reduction to one scale.* That absolute continuity of a Furstenberg measure follows from a summable bound for the part of the measure at frequency e<sup>N</sup> is the starting point of S. Kittle, *Absolutely continuous Furstenberg measures*, arXiv:2305.05757v4 (23 June 2025); I read only the abstract of that paper and the description in the next item.
* *Branching.* J. Paik, Y. Shmalo, *Absolute continuity of Furstenberg measures and barycentric subdivision*, arXiv:2612.37168v1 (22 December 2026), announce that the Furstenberg measure of a finitely supported, exponentially separated μ is absolutely continuous if the random walk entropy exceeds twice the Lyapunov exponent. The announcement gives an outline of the proof of this theorem and refers for the full proof to a preprint on Zenodo, which I did not open. The following ideas of Sections 7 and 8 are taken from this outline: to follow the information V of a prefix with respect to cells in the group whose size is adapted to the scale e<sup>−N</sup>; the "reverse information inequality", of which Proposition 7.4(c) is a version; to stop at the first prefix that branches; and to use the letters after it to convert the branching into a gain in L<sup>2</sup> by the Cauchy–Schwarz inequality and Plancherel's theorem. All proofs here are my own and complete. What is different: there is no separation hypothesis (visibility at a polynomial scale suffices, because the stages are geometric, j<sub>i+1</sub> = (1−η)j<sub>i</sub>, and start with only N<sup>1/16</sup> letters); the errors are e<sup>O(t)</sup> with t = N<sup>1/64</sup>, since the regularity of ν<sub>1</sub> at all scales ≥ e<sup>−N</sup> is part of the induction; the correlation between the point α(H) and the size ‖H‖ is removed by the two junction kernels of 8.4 instead of renewal or spectral gap theorems; everything is uniform in λ, E and q; and the result is a bound in L<sup>2</sup> and L<sup>4</sup> instead of L<sup>1</sup>.
* *Higher integrability from self-similarity* (Proposition 6.1): compare S. Kittle, C. Kogler, arXiv:2611.17277v1 (12 November 2026), where self-similarity and a reverse Hölder criterion are used to show that absolutely continuous self-similar measures have densities in some L<sup>p</sup>, p > 1. The proof of Proposition 6.1 is different and is given in full.
* *Spectral averaging* in the form of 2.5 is a variant of well known arguments; it is proved in full.

No theorem of an unrefereed preprint is used in the proof.

**9.4 Dependence on λ.** Powers of 1/λ are lost at each step and are always absorbed by (6.2), because the induction starts at N<sub>0</sub> = ⌊λ<sup>−1/2000</sup>⌋. The final constant comes only from scales ≥ e<sup>−N<sub>0</sub></sup> (Proposition 4.1) and from the change of coordinates (‖S<sub>E</sub>‖<sup>2</sup> ≤ λ<sup>−2/3</sup>).

**9.5 Delicate steps** (a referee should look here first).

1. Lemma 3.5: the constants are uniform in (λ,E), and the auxiliary parameter λ<sub>\*</sub> must be different from 0 (it is: |λ−λ<sub>\*</sub>| < λ).
2. Lemma 4.2, case II (energies near the band edge, s small): the point must leave the zone where the noise vanishes before the matrices grow; this uses s ≥ λ<sup>2/3</sup> in (4.3).
3. (6.9): the events {T<sub>J</sub> = m} for different J are treated simultaneously, which gives ∑<sub>m</sub> π<sub>m</sub> ≲ e<sup>−k</sup> up to powers of k and 1/λ; a union bound over J would lose e<sup>M−k</sup>. This is where the uniform large deviation estimate of Lemma 5.3 is needed.
4. Proposition 7.4(c): the coarse cells have the size $`e^{-j_i+2a_i}`$ (not e<sup>−j<sub>i</sub>+a<sub>i</sub></sup>), because of the conjugation by G in (P2); the weight e<sup>ℓ(Z)−ℓ(Q)</sup> makes the number of possible predecessors bounded on each norm layer, and the only input on the random walk is the regularity of ν<sub>1</sub> at the single point −β(z).
5. Section 8: H must be so short that the frequency τ ≈ e<sup>j−b</sup> in Ξ stays below e<sup>N</sup> (then Step 1 uses only 𝐑(N)), and so long that the linearisation errors are ≤ e<sup>−N−0.07j</sup>; b = 0.96j does both. In 𝒦(x) the product F<sub>Q</sub> H is compared with Y<sub>i</sub> H, where H is independent of Y<sub>i</sub> whatever i<sup>\*</sup> is.
6. Lemma 8.3: after Mellin transform in log|Θ| one loses e<sup>u/2</sup>; one junction gains e<sup>−u/2</sup> and would not suffice; two independent junctions gain e<sup>−u</sup>.

## 10. Sources, files opened, state of checking

**10.1 Sources.** *Quoted theorem (the only one that is not proved here and is not textbook material):* Theorem B = Corollary 1.5 of E. Breuillard, *Heights on SL<sub>2</sub> and free subgroups*, author's version of 20 November 2007 (https://www.imo.universite-paris-saclay.fr/~emmanuel.breuillard/GL2PaperQI8.pdf). Its hypotheses are: d ≥ 2, F ⊂ GL<sub>d</sub>(ℂ) finite, 1 ∈ F, ⟨F⟩ non-amenable, Γ ⊃ F a countable subgroup of GL<sub>d</sub>(ℂ); it is used once, in Lemma 3.2, with d = 2 and F = {1,v,v′}. The printed version was not seen.

*Textbook facts used without a reference:* the Tits alternative for linear groups in characteristic 0; Jensen's formula and the elementary properties of Mahler's measure; Gauss' lemma and resultants; Liouville's inequality (proved in 3.5); van der Corput's lemma; the Azuma–Hoeffding inequality; Poisson's summation formula and Plancherel's theorem; strong resolvent convergence.

*Read, no theorem used:* arXiv:1101.2148v1 and arXiv:1307.6867v1 (Bourgain; complete); arXiv:2612.37168v1 (Paik–Shmalo announcement; complete; it is the source of the idea of Sections 7 and 8, see 9.3; the full papers on Zenodo to which it refers were not opened); arXiv:2611.17277v1 (Kittle–Kogler; complete); arXiv:1506.06385v1 (Hart–Virág; abstract and introduction); arXiv:0804.1395v1 (Breuillard, *A strong Tits alternative*; introduction and applications); arXiv:2305.05757v4 (Kittle; abstract only); arXiv:0911.3022v1 (Breuillard–Gamburd; only abstract and Theorem 2.2, in the excerpt of a web search). arXiv:1308.4562 was downloaded but not read. The only two web searches concerned Breuillard's theorem. I made no search of the literature for Theorem 1; what I read of the texts above does not contain it.

**10.2 Other files.** Of the project's working files, which are not public, the author opened only the general working rules, and no file on this problem. In the public repository the author read the problem cards p183, p263 and p311, the lines which mention p183 in the README, in the status files and in the git log, and the first 700 of the 813 lines of `papers/p311-gap-window-anderson-bernoulli.tex` (unrefereed, not used). So the proof was found without project notes on the question, but not without the literature in 10.1.

**10.3 State of checking.** I reread the whole text once, line by line, and found no gap. Four checking agents, which were given only this text (version of 30 December 2026, 04:19 UTC), were stopped before they had finished; their notes after a first pass report no fatal error, only small inaccuracies (the convention for ‖g‖ = 1, "λ small" in Lemma 5.1, a constant in the proof of Lemma 7.1), which are corrected. Nobody else has checked the proof.

*Numerical sanity checks (not part of the proof).* The identities (2.1)–(2.3) and (1.8) were confirmed in floating point. In Lemma 8.4(ii), $`\sup_m|\hat k(m)|\,|\sigma'|^{1/2}\le1.95`$ in all 15 cases with t ∈ {2,4,6} and σ′ ∈ {1,10,…,10<sup>4</sup>}. For Lemma 8.2(b), six random samples with j = 1000 and 1500 gave $`|WHz-\widetilde X|=e^{-N-\theta j}`$ with θ between 0.058 and 0.075; one of them lies below the exponent 0.07 of the lemma, and in the nine samples with j ≤ 300 the error was not always small (for λ = 0.2, E = 1.99 and j = 100, 200 it exceeded e<sup>−N</sup>). This does not contradict the lemma, which assumes t<sub>1</sub> ≤ j/10<sup>5</sup>, but these sizes of j are far from its range and the test is only a weak confirmation.
