*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). It replaces Appendices A and B of `RESULT.md`. Another AI agent audited the preceding version in a hostile way (`AUDIT-TWO-FURTHER-THEOREMS.md`) and found the three theorems valid; this version contains the corrections. It is unrefereed, and no human has checked it. sha256 of this version: bdfc3ccb6661d3cfbbceaa7f6aa619c81ef30f0c8ee3a28d61b1214fcde3c6f0.*

*Display version of 31 December 2026: simple formulas are written as plain text, because GitHub renders only a limited number of formulas per page. The content is unchanged.*

# Appendices A and B: two further theorems on the masses which are concentrated at blow-up by the L²-critical NLS

**About this version (30 December 2026).** This is the corrected version of a text which was audited on the same day. The audited version has the sha256 `d4d87e41f7e169c138a19576fe7da99edba9f711bcfc3cf9ce26b557a3a5ba0a`. An external audit derived every lemma, proposition, corollary and theorem and every displayed formula again and found Theorem 9, Corollary 10 and Theorem 11 valid, without a gap; no statement of a theorem, proposition or lemma and no proof had to be changed. The corrections are: (1) *Remark A.9* (what is expected if $`m_1/m_2`$ is not fixed; not used anywhere) had a wrong error term; it is corrected. (2) *Credit* (Section 5.1 and the references). Added: Merle's theorem of 1990 on blow-up at several points around bound states, the closest predecessor of Theorem 11; the multi-solitons of Côte and Le Coz; the known results on states with one angular momentum (Pego–Warchall, Mizumachi, Fibich–Gavish, Benci–D'Aprile, D'Aprile); Krieger–Schlag; Cazenave's book for the explicit solutions; two references for the reduction method. (3) *One remark* was added after Theorem 9: the condition that 2m<sub>1</sub>/d and 2m<sub>2</sub>/d are integers is also necessary for $`W_{m_1,m_2}\in C^\infty`$. (4) This opening was rewritten. (5) One sentence in Section 5.1 on the interaction of z<sup>\*</sup> with u<sub>W</sub> said too much, because (B.2) is only an upper bound; it is corrected. (The first corrected version, sha256 `97de26efe77c6b3999ef1fa252ab73af92d102482b9ad1799091b9b3b8644cd2`, did not have correction (5).)

The *main text* is the note "Concentrated mass at blow-up for the L²-critical NLS: not quantised in units of ‖Q‖<sup>2</sup> in any dimension d ≥ 2", version 2 of 30 December 2026. The present text replaces its Appendix A and Appendix B. It is self-contained: it can be read and checked without the main text. The numbers of the theorems (9, 10, 11) are those of the main text. The changes against the appendices in version 2 of the main text are listed in Section 4. No numerical computation is used here.

**What is proved.**

* **Theorem 9** (every dimension d ≥ 4). There are bound states $`W=e^{i(m_1\theta_1+m_2\theta_2)}R`$ with two angular momenta, R > 0 for $`\rho_1\rho_2>0`$, whose masses are $`c\,m_1m_2+c'\big(\frac{m_1}{m_2}+\frac{m_2}{m_1}\big)+o(1)`$ with c, c′ > 0, when $`m_1,m_2\to\infty`$ with a fixed quotient.
* **Corollary 10** (every d ≥ 4). For every q > 0, in particular for $`q=\|Q\|_{L^2}^2`$, the masses which are concentrated at one point, without residual mass, by solutions with Schwartz data are *dense modulo q*.
* **Theorem 11** (d = 2). For *every* bound state W and for an infinite-dimensional set of functions z<sup>\*</sup> there are solutions which blow up at one point and satisfy $`|u(t)|^2dx\rightharpoonup M(W)\delta_0+|z^*|^2dx`$.

---

## 1. Notation and known facts

### 1.1 Notation

Let d ≥ 2, $`p=1+\frac4d`$, and

```math
i\partial_tu+\Delta u+|u|^{p-1}u=0,\qquad x\inℝ^d,\qquad\text{(NLS)}
```
```math
-\Delta W+W=|W|^{p-1}W,\qquad W\in H^1(ℝ^d;ℂ),\ W\ne0.\qquad\text{(BS)}
```

A solution of (BS) is called a *bound state*, $`M(W)=\|W\|_{L^2}^2`$ is its *mass*; Q is the ground state, the unique positive radial solution of (BS). $`\Sigma=\{f\in H^1(ℝ^d):|x|f\in L^2\}`$, 𝒮 is the Schwartz space, ‖·‖ without index is the norm of $`L^2(ℝ^d)`$, $`ℕ=\{1,2,\dots\}`$. "$`|u(t)|^2dx\rightharpoonup\nu`$" means $`\int\varphi|u(t)|^2dx\to\int\varphi\,d\nu`$ for every bounded continuous φ. $`C,c_0>0`$ denote constants which may change from line to line.

ℳ<sub>d</sub> is the set of all M > 0 for which there is a solution $`u\in C([0,1);H^1(ℝ^d))`$ of (NLS) with $`u(t)\in𝒮(ℝ^d)`$ for all $`t\in[0,1)`$, $`\|\nabla u(t)\|\to\infty`$ and $`|u(t)|^2dx\rightharpoonup M\delta_0`$ as t → 1.

### 1.2 Pseudo-conformal solutions (well known)

**Lemma 1.1.** *Let W be a bound state. For t < 0 put*

```math
u_W(t,x)=|t|^{-d/2}\,W\!\Big(\frac x{|t|}\Big)\exp\Big(-\frac{i|x|^2}{4|t|}+\frac i{|t|}\Big).\qquad(1.1)
```

*Then $`u_W\in C((-\infty,0);\Sigma)`$ solves (NLS), $`\|u_W(t)\|^2=M(W)`$, $`\|\nabla u_W(t)\|\to\infty`$ and $`|u_W(t)|^2dx\rightharpoonup M(W)\delta_0`$ as t ↑ 0. If W ∈ 𝒮, then $`u_W(t)\in𝒮`$ for t < 0, and $`M(W)\inℳ_d`$.*

*Proof.* W ∈ Σ by (K1) below. Put λ = |t|, so $`\dot\lambda=-1`$; y = x/λ; $`\Theta=-\frac{|x|^2}{4\lambda}+\frac1\lambda`$. Then $`\partial_t\Theta=-\frac{|y|^2}4+\frac1{\lambda^2}`$, $`\nabla\Theta=-\frac y2`$, $`\Delta\Theta=-\frac d{2\lambda}`$, and

```math
i\partial_tu_W=e^{i\Theta}\lambda^{-d/2}\Big[\tfrac{id}{2\lambda}W+\tfrac i\lambda y\cdot\nabla W+\tfrac{|y|^2}4W-\tfrac1{\lambda^2}W\Big](y),
```
```math
\Delta u_W=e^{i\Theta}\lambda^{-d/2}\Big[\tfrac1{\lambda^2}\Delta W-\tfrac i\lambda y\cdot\nabla W-\tfrac{id}{2\lambda}W-\tfrac{|y|^2}4W\Big](y).
```

The sum is $`e^{i\Theta}\lambda^{-d/2-2}(\Delta W-W)(y)=-|u_W|^{p-1}u_W`$, because $`\frac{dp}2=\frac d2+2`$. The mass is clear. $`\nabla u_W=e^{i\Theta}\lambda^{-d/2}(\lambda^{-1}\nabla W-\frac i2yW)(y)`$, so $`\|\nabla u_W(t)\|\ge\lambda^{-1}\|\nabla W\|-\frac12\||y|W\|\to\infty`$. For bounded continuous φ, $`\int\varphi|u_W(t)|^2dx=\int\varphi(\lambda y)|W(y)|^2dy\to\varphi(0)M(W)`$ by dominated convergence. Dilations and multiplications by $`e^{ic|x|^2}`$ map 𝒮 to 𝒮, and on Σ they are strongly continuous with respect to their parameters; so $`u_W\in C((-\infty,0);\Sigma)`$. For the last claim take $`u(t)=u_W(t-1)`$, 0 ≤ t < 1. ∎

### 1.3 Known facts which are used

**(K1)** ([Caz], Theorem 8.1.1.) *Every bound state W belongs to $`W^{3,r}(ℝ^d)`$ for 2 ≤ r < ∞ and to $`C^2(ℝ^d)`$, and there are $`C,c_0>0`$ with $`|W(x)|+|\nabla W(x)|\le Ce^{-c_0|x|}`$.* So we may multiply (BS) by W̅ and by $`x\cdot\nabla\overline W`$, take real parts and integrate:

```math
\int|\nabla W|^2+\int|W|^2=\int|W|^{p+1},\qquad\frac{d-2}2\int|\nabla W|^2+\frac d2\int|W|^2=\frac d{p+1}\int|W|^{p+1}.
```

Hence $`\int|\nabla W|^2=\frac{d(p-1)}{2(p+1)}\int|W|^{p+1}=\frac2{p+1}\int|W|^{p+1}`$, and

```math
ℰ(W):=\int\Big[\tfrac12|\nabla W|^2+\tfrac12|W|^2-\tfrac1{p+1}|W|^{p+1}\Big]dx=\tfrac12M(W)\qquad\text{for every bound state }W.\qquad(1.2)
```

**(K2)** ([CGNT], Section 1.) *Let n ≥ 1 and $`1<p<1+\frac4{n-2}`$ (1 < p < ∞ if n ≤ 2). The equation $`-\Delta U+U=U^p`$ has a unique positive radial solution $`U_1\in H^1(ℝ^n)`$. It is smooth and decays exponentially.* All derivatives of U<sub>1</sub> decay exponentially, too: by Harnack's inequality $`\tilde U=U_1/U_1(x_0)`$ lies between C<sup>−1</sup> and C in the ball $`B_1(x_0)`$, with C independent of x<sub>0</sub>, and $`-\Delta\tilde U+\tilde U=U_1(x_0)^{p-1}\tilde U^p`$ there; so elliptic estimates give $`|\partial^\alpha\tilde U(x_0)|\le C_\alpha`$, that is $`|\partial^\alpha U_1|\le C_\alpha U_1`$. For ω > 0 the function $`U_\omega(x)=\omega^{1/(p-1)}U_1(\sqrt\omega x)`$ is the unique positive radial H<sup>1</sup> solution of $`-\Delta U+\omega U=U^p`$.

**(K3)** ([CGNT], Lemma 2.1; the general case goes back to Kwong and Weinstein, see there.) *With n, p as in (K2), the kernel of $`L_\omega=-\Delta+\omega-pU_\omega^{p-1}`$ in $`H^1(ℝ^n)`$ is spanned by $`\partial_1U_\omega,\dots,\partial_nU_\omega`$.*

**(K4)** (Weyl.) *If α is irrational, the sequence αj<sup>2</sup>, j ∈ ℕ, is equidistributed modulo 1.*

Besides this we use only standard tools: the Gagliardo–Nirenberg inequality, linear elliptic theory (Harnack's inequality, L<sup>q</sup> and Schauder estimates, strong maximum principle), the contraction principle, the implicit function theorem, semigroup theory for bounded perturbations, the spectral theory of compact operators, the analytic Fredholm theorem and Riesz projections, and the fixed point theorem of Schauder and Tychonoff.

---

## 2. Appendix A. Two angular momenta: for d ≥ 4 the masses are dense modulo every q > 0

Write $`x=(\rho_1e^{i\theta_1},\rho_2e^{i\theta_2},z)\inℝ^2\timesℝ^2\timesℝ^{d-4}`$ (no z if d = 4).

**Theorem 9.** *Let d ≥ 4. Let $`U\in H^1(ℝ^{d-2})`$ be the positive radial solution of $`-\Delta U+2U=U^p`$, $`p=1+\frac4d`$, and $`c=8\pi^2\int_{ℝ^{d-2}}U^2`$. There is a constant $`c'\ge\frac3{32}c>0`$, which depends only on d, with the following property. Let $`a_1,a_2\inℕ`$. For all sufficiently large integers j (depending on $`d,a_1,a_2`$) and $`m_1=ja_1`$, $`m_2=ja_2`$ equation (BS) has a solution $`W_{m_1,m_2}=e^{i(m_1\theta_1+m_2\theta_2)}R(\rho_1,\rho_2,|z|)`$, R real, R > 0 for $`\rho_1\rho_2>0`$, and*

```math
M(W_{m_1,m_2})=c\,m_1m_2+c'\Big(\frac{m_1}{m_2}+\frac{m_2}{m_1}\Big)+o(1)\qquad(j\to\infty).\qquad\text{(A.1)}
```

*If 2m<sub>1</sub>/d and 2m<sub>2</sub>/d are integers, then $`W_{m_1,m_2}\in𝒮(ℝ^d)`$.*

(A formula for c′ is (A.18). The condition that 2m<sub>1</sub>/d and 2m<sub>2</sub>/d are integers is also necessary for $`W=W_{m_1,m_2}\in C^\infty`$; this is not used. Indeed, if W ∈ C<sup>∞</sup>, then $`|W|^{p+1}=\overline W(-\Delta W+W)\in C^\infty`$. Near a point with $`\rho_1=0<\rho_2`$ this function is $`\rho_1^{2m_1+4m_1/d}`$ times a positive continuous function, by Harnack's inequality for $`\rho_1^{-m_1}\rho_2^{-m_2}R`$ (this step of A.9 does not need the condition). A smooth function can behave like this on a line through the point only if $`4m_1/d`$ is an even integer. The same holds for m<sub>2</sub>.)

**Corollary 10.** *Let d ≥ 4 and q > 0. Then ℳ<sub>d</sub> is dense modulo q: for all y ∈ ℝ and η > 0 there are $`M\inℳ_d`$ and l ∈ ℤ with $`|M-y-lq|<\eta`$.*

*Proof of Corollary 10 from Theorem 9.* Let $`N=d/\gcd(d,2)`$. If $`m_1,m_2\in Nℕ`$, then $`2m_i/d\inℕ`$, so $`W_{m_1,m_2}\in𝒮`$ and $`M(W_{m_1,m_2})\inℳ_d`$ by Lemma 1.1.

*c/q irrational.* Take $`a_1=a_2=N`$. Then $`M(W_{m_1,m_2})=cN^2j^2+2c'+o(1)`$. As $`cN^2/q`$ is irrational, the numbers $`cN^2j^2/q`$ are equidistributed modulo 1 by (K4). So for given y and η there are infinitely many j for which the distance of $`cN^2j^2+2c'`$ from y+qℤ is smaller than η/2. If such a j is large enough, the distance of $`M(W_{m_1,m_2})`$ from y+qℤ is smaller than η.

*$`c/q=r/s`$ with r, s ∈ ℕ.* Let $`a_1,a_2\in Nℕ`$ and take only j ∈ sℕ. Then $`cm_1m_2=ca_1a_2j^2\in qℤ`$, so modulo q the masses converge to $`c'(t+\frac1t)`$, $`t=a_1/a_2`$. Here t can be any positive rational number, so the numbers $`c'(t+\frac1t)`$ are dense in [2c′,∞). Given y and η, choose $`l_0\inℕ`$ with $`y+l_0q>2c'`$, then t with $`|c'(t+\frac1t)-y-l_0q|<\frac\eta2`$, then j ∈ sℕ large. ∎

The rest of this section is the proof of Theorem 9.

**The idea.** $`W_{m_1,m_2}`$ is concentrated near the torus $`\rho_1=\tau_1m_1`$, $`\rho_2=\tau_2m_2`$, z = 0, where it looks like a ground state in the d−2 variables $`(\rho_1-\tau_1m_1,\rho_2-\tau_2m_2,z)`$ with frequency $`1+\tau_1^{-2}+\tau_2^{-2}`$. A Lyapunov–Schmidt reduction leaves a function of $`(\tau_1,\tau_2)`$, whose leading term has its unique minimum at $`\tau_1=\tau_2=\sqrt2`$.

**Conventions for Section 2.** Fix d ≥ 4 and $`a_1,a_2\inℕ`$. Then $`p=1+\frac4d\in(1,2]`$; we put $`\sigma=p-1=\frac4d\in(0,1]`$. Let $`n=d-2\ge2`$, $`m_i=ja_i`$, ε = 1/j, $`\varepsilon_i=1/m_i=\varepsilon/a_i`$, $`m=(m_1,m_2)`$. Constants $`C,c_0>0`$ and all O(·), o(·) may depend on $`d,a_1,a_2`$, but not on j and not on τ. Points of ℝ<sup>n</sup> are $`x=(x_1,x_2,z)`$, $`x_1,x_2\inℝ`$, $`z\inℝ^{d-4}`$. A function (of x, or of $`(\rho_1,\rho_2,z)`$) is called *symmetric* if it is real and depends on z only through |z| (only "real" if d = 4).

### A.1 Ground states on ℝ<sup>n</sup>, n = d−2

We have $`1<p<1+\frac4{n-2}`$ (p < ∞ if n = 2), so (K2) and (K3) apply; $`U_\omega(x)=\omega^{d/4}U_1(\sqrt\omega x)`$. $`\partial_{z_l}U_\omega`$ is odd in z<sub>l</sub>. So by (K3)

```math
v\in H^1(ℝ^n)\ \text{symmetric},\ L_\omega v=0\quad\Longrightarrow\quad v\in\mathrm{span}\{\partial_1U_\omega,\partial_2U_\omega\}.\qquad\text{(A.2)}
```

Let $`A=\int|\nabla U_\omega|^2`$, $`B=\int U_\omega^2`$, $`P=\int U_\omega^{p+1}`$. As in (K1), $`A+\omega B=P`$ and $`\frac{n-2}2A+\frac n2\omega B=\frac n{p+1}P`$. With $`p+1=\frac{2(d+2)}d`$ and n = d−2 this gives $`A=\frac n4\omega B`$, $`P=\frac{d+2}4\omega B`$. Moreover $`B=\omega^{\frac d2-\frac n2}\int U_1^2=\omega b_1`$, $`b_1:=\int U_1^2`$. Hence

```math
\int(\partial_1U_\omega)^2=\frac\omega4\int U_\omega^2,\qquad S(\omega):=\int\Big[\tfrac12|\nabla U_\omega|^2+\tfrac\omega2U_\omega^2-\tfrac{U_\omega^{p+1}}{p+1}\Big]dx=\frac\omega4\int U_\omega^2=\frac{b_1}4\,\omega^2 .\qquad\text{(A.3)}
```

### A.2 The functional

Let $`ℍ=(0,\infty)^2\timesℝ^{d-4}\ni(\rho_1,\rho_2,z)`$, $`d\mu=\frac{\rho_1\rho_2}{m_1m_2}\,d\rho_1d\rho_2dz`$, and let H<sub>m</sub> be the real Hilbert space of all symmetric $`f\in H^1_{loc}(ℍ)`$ with

```math
\|f\|_m^2=\int_{ℍ}\Big(|\nabla f|^2+\Big(1+\frac{m_1^2}{\rho_1^2}+\frac{m_2^2}{\rho_2^2}\Big)f^2\Big)d\mu<\infty ;
```

$`\langle\cdot,\cdot\rangle_m`$ is its scalar product. On H<sub>m</sub> let $`E_m(f)=\frac12\|f\|_m^2-\frac1{p+1}\int_{ℍ}|f|^{p+1}d\mu`$; this is finite by Lemma A.2 below.

**Lemma A.1.** *(a) Let f be symmetric and $`W=e^{i(m_1\theta_1+m_2\theta_2)}f(\rho_1,\rho_2,z)`$. Then f ∈ H<sub>m</sub> if and only if $`W\in H^1(ℝ^d;ℂ)`$, and $`\|W\|_{H^1}^2=4\pi^2m_1m_2\|f\|_m^2`$. (b) If $`0\ne f\in H_m`$ and $`DE_m(f)=0`$, then W is a bound state and*

```math
M(W)=8\pi^2m_1m_2\,E_m(f).\qquad\text{(A.4)}
```

*Proof.* (a) For $`\rho_1\rho_2>0`$, $`|\nabla W|^2=|\nabla f|^2+\big(\frac{m_1^2}{\rho_1^2}+\frac{m_2^2}{\rho_2^2}\big)f^2`$, and the volume element is $`\rho_1\rho_2d\rho_1d\rho_2d\theta_1d\theta_2dz`$. This gives the formula for the norms on $`ℝ^d\setminus\{\rho_1\rho_2=0\}`$. If f ∈ H<sub>m</sub>, then W has weak derivatives in L<sup>2</sup> on the whole of ℝ<sup>d</sup>: let $`\eta\in C^\infty(ℝ)`$, η = 0 near 0, η(r) = 1 for r ≥ 1, and $`\eta_\delta=\eta(\rho_1/\delta)\eta(\rho_2/\delta)`$; then $`|\nabla\eta_\delta|\le C(\rho_1^{-1}1_{\rho_1<\delta}+\rho_2^{-1}1_{\rho_2<\delta})`$, and for $`\varphi\in C_c^\infty(ℝ^d)`$ the integral $`\int|W\varphi\nabla\eta_\delta|`$ tends to 0 as δ → 0, because $`W/\rho_1,W/\rho_2\in L^2`$.

(b) ℰ from (1.2) is a C<sup>1</sup> functional on the real Hilbert space $`H^1(ℝ^d;ℂ)`$, and $`ℰ(e^{i(m_1\theta_1+m_2\theta_2)}g)=4\pi^2m_1m_2E_m(g)`$ for g ∈ H<sub>m</sub>. Consider the maps

```math
T_{\alpha,\beta}\Phi=e^{-i(m_1\alpha+m_2\beta)}\Phi(\rho_1e^{i(\theta_1+\alpha)},\rho_2e^{i(\theta_2+\beta)},z),\quad 𝒪\Phi=\Phi(\rho_1e^{i\theta_1},\rho_2e^{i\theta_2},Oz),\quad𝒞\Phi=\overline{\Phi(\rho_1e^{-i\theta_1},\rho_2e^{-i\theta_2},z)}
```

with $`\alpha,\beta\inℝ/2\piℤ`$, $`O\in O(d-4)`$. As $`𝒞^2=1`$, $`𝒞T_{\alpha,\beta}𝒞=T_{-\alpha,-\beta}`$, and 𝒪 commutes with $`T_{\alpha,\beta}`$ and 𝒞, they form a strongly continuous representation of a compact group 𝒢 by real-linear isometries of $`H^1(ℝ^d;ℂ)`$ which leave ℰ invariant. Invariance under all $`T_{\alpha,\beta}`$ means $`\Phi=e^{i(m_1\theta_1+m_2\theta_2)}g(\rho_1,\rho_2,z)`$ with a complex function g; invariance under all 𝒪 means that g depends on z only through |z|; invariance under 𝒞 means that g is real. So by (a) the space of fixed points of 𝒢 is $`\{e^{i(m_1\theta_1+m_2\theta_2)}g:g\in H_m\}`$, and W is one of them. For $`\Phi\in H^1(ℝ^d;ℂ)`$ and 𝗀 ∈ 𝒢 we have $`Dℰ(W)\Phi=Dℰ(W)𝗀\Phi`$. Averaging with respect to the Haar probability measure gives $`Dℰ(W)\Phi=Dℰ(W)\bar\Phi`$ with a fixed point $`\bar\Phi=e^{i(m_1\theta_1+m_2\theta_2)}g_0`$, $`g_0\in H_m`$, and $`Dℰ(W)\bar\Phi=4\pi^2m_1m_2\,DE_m(f)g_0=0`$. So W solves (BS). By (1.2) $`M(W)=2ℰ(W)`$, which is (A.4). ∎

### A.3 A Sobolev inequality which is uniform in m<sub>1</sub>, m<sub>2</sub>

**Lemma A.2.** *There is $`C_0=C_0(d)`$ such that for all $`m_1,m_2\inℕ`$ and all f ∈ H<sub>m</sub>*

```math
\int_{ℍ}|f|^{p+1}d\mu\le C_0\|f\|_m^{p+1}.\qquad\text{(A.5)}
```

*Proof.* For $`\kappa=(\kappa_1,\kappa_2)\in\{0,1,2,\dots\}^2`$ let $`S_\kappa=(\kappa_1,\kappa_1+1)\times(\kappa_2,\kappa_2+1)\timesℝ^{d-4}`$, let A<sub>κ</sub> be the part of $`\|f\|_m^2`$ which comes from S<sub>κ</sub>, and $`X_i=\kappa_i/m_i`$. We show $`\int_{S_\kappa}|f|^{p+1}d\mu\le CA_\kappa^{(p+1)/2}`$ with C = C(d). The lemma follows by summation, because $`\sum A_\kappa=\|f\|_m^2`$ and $`\sum A_\kappa^{(p+1)/2}\le(\sum A_\kappa)^{(p+1)/2}`$.

Let $`D\in\{d-2,d-1,d\}`$, and let Ω be one of the D-dimensional domains $`(0,1)^2\timesℝ^{d-4}`$, $`𝔻\times(0,1)\timesℝ^{d-4}`$, $`𝔻\times𝔻\timesℝ^{d-4}`$, where 𝔻 is the unit disc of ℝ<sup>2</sup>. The Gagliardo–Nirenberg inequality on Ω is

```math
\int_\Omega|g|^{p+1}\le C\Big(\int_\Omega|\nabla g|^2+g^2\Big)^{\frac Dd}\Big(\int_\Omega g^2\Big)^{\frac{d+2-D}d}\qquad\text{(A.6)}
```

(the exponents are $`\frac{D(p-1)}4`$ and $`\frac{p+1}2-\frac{D(p-1)}4`$; note $`p+1<\frac{2D}{D-2}`$ if D > 2). The sum of the exponents is $`\frac{d+2}d=\frac{p+1}2`$.

*Both κ<sub>i</sub> ≥ 1 (D = d−2).* On S<sub>κ</sub>, $`\kappa_i\le\rho_i\le2\kappa_i`$. So the density $`\frac{\rho_1\rho_2}{m_1m_2}`$ is between $`X_1X_2`$ and $`4X_1X_2`$, and $`1+\sum_im_i^2/\rho_i^2\ge\frac14w`$ with $`w=1+X_1^{-2}+X_2^{-2}`$. Hence $`\int_{S_\kappa}(|\nabla f|^2+f^2)d\rho dz\le\frac{A_\kappa}{X_1X_2}`$, $`\int_{S_\kappa}f^2d\rho dz\le\frac{4A_\kappa}{X_1X_2w}`$, and by (A.6)

```math
\int_{S_\kappa}|f|^{p+1}d\mu\le CX_1X_2\Big(\frac{A_\kappa}{X_1X_2}\Big)^{\frac{d-2}d}\Big(\frac{A_\kappa}{X_1X_2w}\Big)^{\frac4d}=C\big(X_1X_2w^2\big)^{-\frac2d}A_\kappa^{\frac{p+1}2}.
```

Here $`X_1X_2w^2\ge1`$: this is clear if $`X_1X_2\ge1`$; if $`X_1X_2<1`$, then $`w\ge X_1^{-2}+X_2^{-2}\ge2(X_1X_2)^{-1}`$.

*κ<sub>1</sub> = 0, κ<sub>2</sub> ≥ 1 (D = d−1).* Put $`\Phi(Y,\rho_2,z)=f(|Y|,\rho_2,z)`$, Y ∈ 𝔻; Φ is in H<sup>1</sup> by the cut-off argument of Lemma A.1(a). On S<sub>κ</sub> the number $`\frac{\rho_2}{m_1m_2}`$ is between $`\frac{X_2}{m_1}`$ and $`\frac{2X_2}{m_1}`$, and $`1+\sum_im_i^2/\rho_i^2\ge\frac14w`$ with $`w=1+m_1^2+X_2^{-2}`$, because ρ<sub>1</sub> < 1. So $`\int(|\nabla\Phi|^2+\Phi^2)\le C\frac{m_1}{X_2}A_\kappa`$, $`\int\Phi^2\le C\frac{m_1}{X_2w}A_\kappa`$, and by (A.6)

```math
\int_{S_\kappa}|f|^{p+1}d\mu\le C\frac{X_2}{m_1}\Big(\frac{m_1A_\kappa}{X_2}\Big)^{\frac{d-1}d}\Big(\frac{m_1A_\kappa}{X_2w}\Big)^{\frac3d}=C\Big(\frac{X_2^2w^3}{m_1^2}\Big)^{-\frac1d}A_\kappa^{\frac{p+1}2},\qquad\frac{X_2^2w^3}{m_1^2}\ge\frac{X_2^2\,(m_1^2)^2X_2^{-2}}{m_1^2}=m_1^2\ge1 .
```

The case κ<sub>2</sub> = 0, κ<sub>1</sub> ≥ 1 is the same.

*$`\kappa=(0,0)`$ (D = d).* Put $`\Phi(Y_1,Y_2,z)=f(|Y_1|,|Y_2|,z)`$ on $`𝔻\times𝔻\timesℝ^{d-4}`$. Then $`\int(|\nabla\Phi|^2+\Phi^2)\le Cm_1m_2A_\kappa`$, and since $`\rho_1,\rho_2<1`$, $`\int\Phi^2\le C\frac{m_1m_2}{m_1^2+m_2^2}A_\kappa\le CA_\kappa`$. So by (A.6) $`\int_{S_\kappa}|f|^{p+1}d\mu\le\frac C{m_1m_2}\cdot m_1m_2A_\kappa\cdot A_\kappa^{2/d}=CA_\kappa^{(p+1)/2}`$. ∎

*Consequence.* By (A.5) and Hölder's inequality $`E_m\in C^2(H_m)`$, $`D^2E_m(f)[g,h]=\langle g,h\rangle_m-p\int|f|^{p-1}gh\,d\mu`$. Since $`\big||a|^{p-1}-|b|^{p-1}\big|\le|a-b|^{p-1}`$ (p ≤ 2), for all $`f_1,f_2,g,h\in H_m`$

```math
\big|D^2E_m(f_1)[g,h]-D^2E_m(f_2)[g,h]\big|\le C\|f_1-f_2\|_m^\sigma\|g\|_m\|h\|_m .\qquad\text{(A.7)}
```

### A.4 Approximate solutions

Let $`𝖪=[1,2]^2\subset𝖪_1=[\frac9{10},\frac{21}{10}]^2`$, $`\tau=(\tau_1,\tau_2)\in𝖪_1`$. (All statements are uniform in $`\tau\in𝖪_1`$; the larger set is used only to have derivatives with respect to τ on the whole of 𝖪.) Let $`\chi\in C_c^\infty((\frac12,3))`$, 0 ≤ χ ≤ 1, χ = 1 on $`[\frac34,\frac{11}4]`$, and put $`𝝌=\chi(\frac{\rho_1}{m_1})\chi(\frac{\rho_2}{m_2})`$,

```math
(𝒯_\tau g)(\rho_1,\rho_2,z)=𝝌\,g(\rho_1-\tau_1m_1,\rho_2-\tau_2m_2,z),\qquad\omega(\tau)=1+\tau_1^{-2}+\tau_2^{-2},
```
```math
U_\tau=U_{\omega(\tau)},\quad L_\tau=L_{\omega(\tau)},\quad Z_\tau=𝒯_\tau U_\tau,\quad\zeta_{i,\tau}=𝒯_\tau\partial_iU_\tau,\quad h_{i,\tau}=-\partial_iU_\tau-2\tau_i^{-2}x_iU_\tau\qquad(i=1,2).
```

We use the variables $`x=(\rho_1-\tau_1m_1,\rho_2-\tau_2m_2,z)`$ and write $`t_i=\rho_i/m_i=\tau_i+\varepsilon_ix_i`$. Then $`d\mu=t_1t_2\,dx`$ and $`m_i^2/\rho_i^2=t_i^{-2}`$. On the support of 𝝌 we have $`\frac12\le t_i\le3`$; so for functions supported there $`\|f\|_m^2`$ is equivalent to $`\int(|\nabla f|^2+f^2)dx`$, uniformly in j, and $`\int_{\mathrm{supp}\,𝝌}g^2dx\le C\|g\|_m^2`$ for all g ∈ H<sub>m</sub>. If $`|x_1|\le\frac{m_1}8`$ and $`|x_2|\le\frac{m_2}8`$ ("inner region"), then 𝝌 = 1 and $`|\varepsilon_ix_i|\le\frac18`$. The functions U<sub>τ</sub>, their derivatives with respect to x, and the derivatives of these functions with respect to τ, decay exponentially, uniformly in $`\tau\in𝖪_1`$.

**Lemma A.3.** *Let $`s_0(\tau)=\tau_1\tau_2S(\omega(\tau))`$. Uniformly in $`\tau\in𝖪_1`$, for g ∈ H<sub>m</sub> and for symmetric $`\Phi\in C^2(ℝ^n)`$ with $`|\partial^\alpha\Phi(x)|\le Ke^{-c_0|x|}`$, |α| ≤ 2 (then the constants depend also on K, c<sub>0</sub>),*

```math
E_m(Z_\tau)=s_0(\tau)+\tfrac12\Big(\varepsilon_1^2\frac{\tau_2}{\tau_1^3}+\varepsilon_2^2\frac{\tau_1}{\tau_2^3}\Big)\int x_1^2U_\tau^2\,dx+O(\varepsilon^3),\qquad\text{(A.8)}
```
```math
DE_m(Z_\tau)g=\int\big(\varepsilon_1\tau_2h_{1,\tau}+\varepsilon_2\tau_1h_{2,\tau}\big)𝝌 g\,dx+O(\varepsilon^2)\|g\|_m,\qquad\text{(A.9)}
```
```math
D^2E_m(Z_\tau)[𝒯_\tau\Phi,g]=\tau_1\tau_2\int(L_\tau\Phi)𝝌 g\,dx+O(\varepsilon)\|g\|_m.\qquad\text{(A.10)}
```

*In particular, since $`L_\tau\partial_iU_\tau=0`$,*

```math
D^2E_m(Z_\tau)[\zeta_{i,\tau},g]=O(\varepsilon)\|g\|_m,\qquad i=1,2.\qquad\text{(A.11)}
```

*Proof.* Because of the exponential decay the region outside the inner region contributes only $`O(e^{-c_0j})`$ (times ‖g‖<sub>m</sub>).

(A.8): in the inner region the integrand of $`E_m(Z_\tau)`$ with respect to dx is

```math
t_1t_2\Big[\tfrac12|\nabla U_\tau|^2-\tfrac{U_\tau^{p+1}}{p+1}\Big]+\tfrac12U_\tau^2\Big[t_1t_2+\frac{t_2}{t_1}+\frac{t_1}{t_2}\Big].
```

Here $`t_1t_2=\tau_1\tau_2+\varepsilon_1x_1\tau_2+\varepsilon_2x_2\tau_1+\varepsilon_1\varepsilon_2x_1x_2`$, and

```math
\frac{t_2}{t_1}=\frac{\tau_2}{\tau_1}-\varepsilon_1x_1\frac{\tau_2}{\tau_1^2}+\varepsilon_2x_2\frac1{\tau_1}-\varepsilon_1\varepsilon_2\frac{x_1x_2}{\tau_1^2}+\varepsilon_1^2x_1^2\frac{\tau_2}{\tau_1^3}+O\big(\varepsilon^3(1+|x|)^3\big);
```

$`t_1/t_2`$ is obtained by exchanging the indices. All terms which are odd in x<sub>1</sub> or odd in x<sub>2</sub> integrate to 0. As $`\tau_1\tau_2+\frac{\tau_2}{\tau_1}+\frac{\tau_1}{\tau_2}=\tau_1\tau_2\omega(\tau)`$, the terms of order 0 give $`\tau_1\tau_2S(\omega(\tau))`$, and $`\int x_2^2U_\tau^2=\int x_1^2U_\tau^2`$.

(A.9): we have $`DE_m(Z_\tau)g=\int t_1t_2\big[\nabla Z_\tau\cdot\nabla g+(1+t_1^{-2}+t_2^{-2})Z_\tau g-Z_\tau^pg\big]dx`$. We integrate by parts; $`\partial_{x_i}t_i=\varepsilon_i`$. In the inner region the factor of g becomes, because of $`-\Delta U_\tau+U_\tau-U_\tau^p=-(\tau_1^{-2}+\tau_2^{-2})U_\tau`$,

```math
t_1t_2\sum_i(t_i^{-2}-\tau_i^{-2})U_\tau-\varepsilon_1t_2\partial_1U_\tau-\varepsilon_2t_1\partial_2U_\tau =\tau_1\tau_2\sum_i\varepsilon_i\Big[-\frac{\partial_iU_\tau}{\tau_i}-\frac{2x_iU_\tau}{\tau_i^3}\Big]+O\big(\varepsilon^2(1+|x|)^4(|\nabla U_\tau|+U_\tau)\big),
```

and $`\tau_1\tau_2\tau_1^{-1}=\tau_2`$, $`\tau_1\tau_2\tau_2^{-1}=\tau_1`$.

(A.10): in the same way the factor of g in the inner region is

```math
t_1t_2\big(-\Delta\Phi+(1+t_1^{-2}+t_2^{-2})\Phi-pU_\tau^{p-1}\Phi\big)-\varepsilon_1t_2\partial_1\Phi-\varepsilon_2t_1\partial_2\Phi=\tau_1\tau_2L_\tau\Phi+O\big(\varepsilon(1+|x|)^4(|\Delta\Phi|+|\nabla\Phi|+|\Phi|)\big).\ ∎
```

*The function s<sub>0</sub>.* By (A.3) $`s_0(\tau)=\frac{b_1}4\tau_1\tau_2(1+\tau_1^{-2}+\tau_2^{-2})^2`$. The inequality between the arithmetic and the geometric mean for the four numbers $`\frac12,\frac12,\tau_1^{-2},\tau_2^{-2}`$ gives

```math
\big(1+\tau_1^{-2}+\tau_2^{-2}\big)^2\ge16\Big(\frac1{4\tau_1^2\tau_2^2}\Big)^{1/2}=\frac8{\tau_1\tau_2},
```

with equality only for $`\tau_1=\tau_2=\sqrt2`$. So $`\tau_*:=(\sqrt2,\sqrt2)`$ is the unique minimum point of s<sub>0</sub> on 𝖪, and it is an interior point. There ω = 2. With U = U<sub>2</sub> and $`b:=\int U^2=2b_1`$

```math
s_0(\tau)\ge s_0(\tau_*)=2b_1=b\qquad(\tau\in𝖪).\qquad\text{(A.12)}
```

### A.5 Uniform invertibility

Let $`K_\tau=\mathrm{span}\{\zeta_{1,\tau},\zeta_{2,\tau}\}`$, let Π<sub>τ</sub> be the orthogonal projection of H<sub>m</sub> onto K<sub>τ</sub><sup>⊥</sup>, and let ℒ<sub>τ</sub> be the bounded self-adjoint operator in H<sub>m</sub> with $`\langleℒ_\tau f,g\rangle_m=D^2E_m(Z_\tau)[f,g]`$. As $`\partial_1U_\tau\,\partial_2U_\tau`$ and $`\nabla\partial_1U_\tau\cdot\nabla\partial_2U_\tau`$ are odd in x<sub>1</sub>,

```math
\langle\zeta_{i,\tau},\zeta_{l,\tau}\rangle_m=\delta_{il}\,\tau_1\tau_2\int\big(|\nabla\partial_1U_\tau|^2+\omega(\tau)(\partial_1U_\tau)^2\big)dx+O(\varepsilon).\qquad\text{(A.13)}
```

So for large j the Gram matrix of $`\zeta_{1,\tau},\zeta_{2,\tau}`$ and its inverse are bounded, uniformly in j and $`\tau\in𝖪_1`$.

**Lemma A.4.** *There are j<sub>1</sub> and κ<sub>0</sub> > 0 such that for j ≥ j<sub>1</sub> and $`\tau\in𝖪_1`$ the operator $`𝒜_\tau=\Pi_\tauℒ_\tau|_{K_\tau^\perp}`$ is an isomorphism of K<sub>τ</sub><sup>⊥</sup> and $`\|𝒜_\tau^{-1}\|\le1/\kappa_0`$.*

*Proof.* 𝒜<sub>τ</sub> is self-adjoint, so it is enough to show $`\|𝒜_\tau f\|_m\ge\kappa_0\|f\|_m`$ for $`f\in K_\tau^\perp`$. If this is false, there are a sequence of integers j → ∞ and, for each j in this sequence, $`\tau=\tau(j)\in𝖪_1`$ and $`f_j\in K_\tau^\perp\subset H_m`$ with $`\|f_j\|_m=1`$, $`\|𝒜_\tau f_j\|_m\to0`$ and $`\tau(j)\to\bar\tau\in𝖪_1`$. Every g ∈ H<sub>m</sub> is $`g=\Pi_\tau g+\beta_1\zeta_{1,\tau}+\beta_2\zeta_{2,\tau}`$ with $`|\beta_i|\le C\|g\|_m`$. So by (A.11)

```math
\big|D^2E_m(Z_\tau)[f_j,g]\big|\le o(1)\|g\|_m\qquad\text{uniformly in }g\in H_m.\qquad\text{(A.14)}
```

Let $`v_j(x)=f_j(\tau_1m_1+x_1,\tau_2m_2+x_2,z)`$ in the inner region. These functions are bounded in H<sup>1</sup> of the inner region. For a subsequence v<sub>j</sub> → v weakly in $`H^1_{loc}(ℝ^n)`$ and strongly in $`L^2_{loc}(ℝ^n)`$, where $`v\in H^1(ℝ^n)`$ is symmetric. For symmetric $`\varphi\in C_c^\infty(ℝ^n)`$ take $`g(\rho_1,\rho_2,z)=\varphi(\rho_1-\tau_1m_1,\rho_2-\tau_2m_2,z)`$ in (A.14). On the support of g, $`t_i\to\bar\tau_i`$ and $`Z_\tau\to U_{\bar\tau}`$ uniformly, so in the limit

```math
\bar\tau_1\bar\tau_2\int\big[\nabla v\cdot\nabla\varphi+\omega(\bar\tau)v\varphi-pU_{\bar\tau}^{p-1}v\varphi\big]dx=0.
```

Since v is symmetric, this holds for all real $`\varphi\in C_c^\infty(ℝ^n)`$ (average over the maps z ↦ Oz, $`O\in O(d-4)`$). So $`L_{\bar\tau}v=0`$, and by (A.2) $`v=\beta_1\partial_1U_{\bar\tau}+\beta_2\partial_2U_{\bar\tau}`$. The functions $`\zeta_{i,\tau}`$ are localised exponentially, uniformly in j. So we may pass to the limit in $`0=\langle f_j,\zeta_{i,\tau}\rangle_m`$ and get $`0=\beta_i\bar\tau_1\bar\tau_2\int(|\nabla\partial_1U_{\bar\tau}|^2+\omega(\bar\tau)(\partial_1U_{\bar\tau})^2)`$. Hence $`\beta_1=\beta_2=0`$ and v = 0.

Now take g = f<sub>j</sub> in (A.14): $`1=\|f_j\|_m^2=p\int Z_\tau^{p-1}f_j^2d\mu+o(1)\le C\int U_\tau^{p-1}v_j^2dx+o(1)`$, where the last integral is taken over the inner region (outside of it $`Z_\tau^{p-1}=O(e^{-c_0j})`$). $`U_\tau^{p-1}`$ is small outside a large ball, uniformly in τ; v<sub>j</sub> is bounded in L<sup>2</sup> and v<sub>j</sub> → 0 in $`L^2_{loc}`$. So the right-hand side tends to 0, a contradiction. ∎

### A.6 Reduction to two parameters, and a critical point

In the rest of Section 2 ∇E<sub>m</sub> is the gradient with respect to $`\langle\cdot,\cdot\rangle_m`$.

**Lemma A.5.** *There are r<sub>0</sub> > 0, C<sub>2</sub> and j<sub>1</sub> such that for j ≥ j<sub>1</sub> and $`\tau\in𝖪_1`$ there is exactly one $`\varphi_\tau\in K_\tau^\perp`$ with $`\|\varphi_\tau\|_m\le r_0`$ and*

```math
\nabla E_m(Z_\tau+\varphi_\tau)=\lambda_{1,\tau}\zeta_{1,\tau}+\lambda_{2,\tau}\zeta_{2,\tau}\qquad\text{for some }\lambda_{1,\tau},\lambda_{2,\tau}\inℝ.\qquad\text{(A.15)}
```

*Moreover $`\|\varphi_\tau\|_m\le C_2\varepsilon`$, and $`\tau\mapsto(\varphi_\tau,\lambda_{1,\tau},\lambda_{2,\tau})\in H_m\timesℝ^2`$ is C<sup>1</sup> in the interior of 𝖪<sub>1</sub>.*

*Proof.* Write $`\nabla E_m(Z_\tau+\varphi)=\nabla E_m(Z_\tau)+ℒ_\tau\varphi+𝒩_\tau(\varphi)`$. By (A.7), $`𝒩_\tau(0)=0`$ and

```math
\|𝒩_\tau(\varphi)-𝒩_\tau(\psi)\|_m\le C(\|\varphi\|_m+\|\psi\|_m)^\sigma\|\varphi-\psi\|_m.
```

By (A.9) $`\|\nabla E_m(Z_\tau)\|_m\le C\varepsilon`$. For $`\varphi\in K_\tau^\perp`$, (A.15) is equivalent to the fixed point equation $`\varphi=-𝒜_\tau^{-1}\Pi_\tau\big(\nabla E_m(Z_\tau)+𝒩_\tau(\varphi)\big)`$. If r<sub>0</sub> is small and then j is large, the right-hand side is a contraction, with constant ½, of the ball $`\{\varphi\in K_\tau^\perp:\|\varphi\|_m\le r_0\}`$ into itself, and its fixed point satisfies $`\|\varphi_\tau\|_m\le2\kappa_0^{-1}\|\nabla E_m(Z_\tau)\|_m\le C_2\varepsilon`$.

For fixed j the maps τ ↦ Z<sub>τ</sub> and $`\tau\mapsto\zeta_{i,\tau}`$ from the interior of 𝖪<sub>1</sub> into H<sub>m</sub> are C<sup>1</sup>, because $`Z_\tau=𝝌\,U_{\omega(\tau)}(\rho_1-\tau_1m_1,\rho_2-\tau_2m_2,z)`$. So

```math
ℱ(\tau,\varphi,\lambda)=\Big(\nabla E_m(Z_\tau+\varphi)-\sum_i\lambda_i\zeta_{i,\tau},\ \big(\langle\varphi,\zeta_{i,\tau}\rangle_m\big)_{i=1,2}\Big)\in H_m\timesℝ^2
```

is a C<sup>1</sup> map. Its derivative with respect to (φ,λ) at the zero $`(\tau,\varphi_\tau,\lambda_\tau)`$ is $`(\psi,\nu)\mapsto\big(D^2E_m(Z_\tau+\varphi_\tau)\psi-\sum\nu_i\zeta_{i,\tau},(\langle\psi,\zeta_{i,\tau}\rangle_m)_i\big)`$, where $`D^2E_m`$ is read as an operator. If $`D^2E_m(Z_\tau+\varphi_\tau)`$ is replaced by ℒ<sub>τ</sub>, this map is invertible with a bound for the inverse which is uniform in j, τ: the component of ψ in K<sub>τ</sub> is determined by the last two components of the right-hand side, then the component in K<sub>τ</sub><sup>⊥</sup> by Lemma A.4, then ν. By (A.7) the replacement changes the map by $`O(\|\varphi_\tau\|_m^\sigma)=O(\varepsilon^\sigma)`$ in norm. So the derivative is invertible for large j. The implicit function theorem gives a C<sup>1</sup> branch of zeros through $`(\tau,\varphi_\tau,\lambda_\tau)`$; as $`\|\varphi_\tau\|_m\le C_2\varepsilon<r_0`$, it coincides with $`(\varphi_\tau,\lambda_\tau)`$ near τ, by the uniqueness in the ball. ∎

Let $`s(\tau)=E_m(Z_\tau+\varphi_\tau)`$. By Lemma A.5 s is C<sup>1</sup> in the interior of 𝖪<sub>1</sub>, so it is continuous on 𝖪 and has a minimum point there. By Taylor's formula and (A.7), $`s(\tau)=E_m(Z_\tau)+DE_m(Z_\tau)\varphi_\tau+\frac12\langleℒ_\tau\varphi_\tau,\varphi_\tau\rangle_m+O(\varepsilon^{2+\sigma})`$. The scalar product of (A.15) with $`\varphi_\tau\in K_\tau^\perp`$ gives $`\langleℒ_\tau\varphi_\tau,\varphi_\tau\rangle_m=-DE_m(Z_\tau)\varphi_\tau+O(\varepsilon^{2+\sigma})`$. So with (A.8), (A.9), uniformly in $`\tau\in𝖪_1`$,

```math
s(\tau)=E_m(Z_\tau)+\tfrac12DE_m(Z_\tau)\varphi_\tau+O(\varepsilon^{2+\sigma})=s_0(\tau)+O(\varepsilon^2).\qquad\text{(A.16)}
```

**Lemma A.6.** *Let τ<sub>m</sub> be a minimum point of s on 𝖪. Then $`\tau_m\to\tau_*`$ as j → ∞, and for large j the function $`R:=Z_{\tau_m}+\varphi_{\tau_m}`$ satisfies $`DE_m(R)=0`$, R ≠ 0.*

*Proof.* By (A.16) s → s<sub>0</sub> uniformly on 𝖪, and τ<sub>\*</sub> is the unique minimum point of s<sub>0</sub> on 𝖪. So $`\tau_m\to\tau_*`$, and for large j τ<sub>m</sub> is an interior point of 𝖪 and $`\partial_{\tau_1}s(\tau_m)=\partial_{\tau_2}s(\tau_m)=0`$. For l = 1, 2

```math
\partial_{\tau_l}Z_\tau=-m_l\zeta_{l,\tau}+𝒯_\tau(\partial_{\tau_l}U_\tau),\qquad\partial_{\tau_l}\zeta_{i,\tau}=-m_l𝒯_\tau(\partial_l\partial_iU_\tau)+𝒯_\tau(\partial_{\tau_l}\partial_iU_\tau),
```

and $`\langle\zeta_{i,\tau},\partial_{\tau_l}\varphi_\tau\rangle_m=-\langle\partial_{\tau_l}\zeta_{i,\tau},\varphi_\tau\rangle_m`$, by differentiation of $`\langle\zeta_{i,\tau},\varphi_\tau\rangle_m=0`$. Hence by (A.15) and $`\|\varphi_\tau\|_m=O(\varepsilon)`$

```math
\partial_{\tau_l}s(\tau)=\sum_i\lambda_{i,\tau}\big(\langle\zeta_{i,\tau},\partial_{\tau_l}Z_\tau\rangle_m-\langle\partial_{\tau_l}\zeta_{i,\tau},\varphi_\tau\rangle_m\big)=-m_l\sum_i\lambda_{i,\tau}\big(\langle\zeta_{i,\tau},\zeta_{l,\tau}\rangle_m+O(\varepsilon)\big).
```

(The terms without the factor m<sub>l</sub> are bounded, that is $`m_l\,O(\varepsilon)`$.) By (A.13) the matrix with the entries $`\langle\zeta_{i,\tau},\zeta_{l,\tau}\rangle_m+O(\varepsilon)`$ is invertible for large j. So $`\lambda_{1,\tau_m}=\lambda_{2,\tau_m}=0`$, and $`DE_m(R)=0`$ by (A.15). R ≠ 0, since $`\|Z_\tau\|_m\ge c_0`$ and $`\|\varphi_\tau\|_m\le C_2\varepsilon`$. ∎

### A.7 The energy up to order ε<sup>2</sup>

Let U = U<sub>2</sub>, $`L=L_2=-\Delta+2-pU^{p-1}`$ and $`h_i=h_{i,\tau_*}=-\partial_iU-x_iU`$.

**Lemma A.7.** *$`\Psi_i:=\frac{x_i}8\big(dU+x\cdot\nabla U\big)`$ satisfies $`L\Psi_i=h_i`$, i = 1, 2.*

*Proof.* We keep ω general for a moment and write U for U<sub>ω</sub>. $`L_\omega U=-(p-1)U^p`$. Since $`\Delta(x\cdot\nabla U)=x\cdot\nabla\Delta U+2\Delta U`$ and $`x\cdot\nabla(-\Delta U+\omega U-U^p)=0`$, $`L_\omega(x\cdot\nabla U)=-2\Delta U=2U^p-2\omega U`$. So $`V=\frac18(dU+x\cdot\nabla U)`$ satisfies, with $`d(p-1)=4`$, $`L_\omega V=\frac18(-4U^p+2U^p-2\omega U)=-\frac14(U^p+\omega U)`$. With r = |x| and $`rU''=r(\omega U-U^p)-(n-1)U'`$ we get $`\partial_i(x\cdot\nabla U)=\frac{x_i}r(rU')'=\frac{x_i}r(U'+rU'')=(2-n)\partial_iU+x_i(\omega U-U^p)`$. Since n = d−2, $`\partial_iV=\frac18\big[(d+2-n)\partial_iU+x_i(\omega U-U^p)\big]=\frac12\partial_iU+\frac{x_i}8(\omega U-U^p)`$. Hence

```math
L_\omega(x_iV)=x_iL_\omega V-2\partial_iV=-\tfrac14x_i(U^p+\omega U)-\partial_iU-\tfrac14x_i(\omega U-U^p)=-\partial_iU-\tfrac\omega2x_iU.
```

For ω = 2 this is h<sub>i</sub>. ∎

**Lemma A.8.** *Let τ = τ<sub>m</sub> or τ = τ<sub>\*</sub>. Then*

```math
s(\tau)=s_0(\tau)+(\varepsilon_1^2+\varepsilon_2^2)\,\hat\Sigma+o(\varepsilon^2),\qquad\hat\Sigma=\frac14\int x_1^2U^2dx-\frac12\int h_1\Psi_1dx.\qquad\text{(A.17)}
```

*Proof.* In both cases τ → τ<sub>\*</sub> as j → ∞. So $`h_{i,\tau}\to h_i`$ and $`L_\tau\Psi_i\to L\Psi_i=h_i`$ in $`L^2(ℝ^n)`$. $`\Psi_1,\Psi_2`$ are symmetric, smooth, and they decay exponentially with their derivatives. Put

```math
\varphi^*=-\frac1{\tau_1\tau_2}\,𝒯_\tau\big(\varepsilon_1\tau_2\Psi_1+\varepsilon_2\tau_1\Psi_2\big),\qquad\|\varphi^*\|_m=O(\varepsilon).
```

By (A.10) and (A.9) $`\|ℒ_\tau\varphi^*+\nabla E_m(Z_\tau)\|_m=o(\varepsilon)`$. Write $`\varphi^*=\Pi_\tau\varphi^*+\beta_1\zeta_{1,\tau}+\beta_2\zeta_{2,\tau}`$, $`\beta_i=O(\varepsilon)`$. By (A.11) $`\|ℒ_\tau\beta_i\zeta_{i,\tau}\|_m=O(\varepsilon^2)`$, so $`𝒜_\tau\Pi_\tau\varphi^*=-\Pi_\tau\nabla E_m(Z_\tau)+o(\varepsilon)`$. By (A.15) $`𝒜_\tau\varphi_\tau=-\Pi_\tau\nabla E_m(Z_\tau)+O(\varepsilon^{1+\sigma})`$. With Lemma A.4

```math
\varphi_\tau=\varphi^*-\beta_1\zeta_{1,\tau}-\beta_2\zeta_{2,\tau}+o(\varepsilon)\quad\text{in }H_m.
```

Next, $`DE_m(Z_\tau)\zeta_{i,\tau}=o(\varepsilon)`$ by (A.9), because $`\int h_l\,\partial_iU=\int(L\Psi_l)\partial_iU=\int\Psi_lL\partial_iU=0`$ for $`i,l\in\{1,2\}`$. As $`\|\nabla E_m(Z_\tau)\|_m=O(\varepsilon)`$, it follows with (A.9) that

```math
DE_m(Z_\tau)\varphi_\tau=DE_m(Z_\tau)\varphi^*+o(\varepsilon^2)=-\frac1{\tau_1\tau_2}\int\big(\varepsilon_1\tau_2h_1+\varepsilon_2\tau_1h_2\big)\big(\varepsilon_1\tau_2\Psi_1+\varepsilon_2\tau_1\Psi_2\big)dx+o(\varepsilon^2).
```

$`\int h_1\Psi_2=\int h_2\Psi_1=0`$ by parity, $`\int h_1\Psi_1=\int h_2\Psi_2`$ by symmetry, $`\tau_i^2\to2`$ and $`\tau_1\tau_2\to2`$. So $`DE_m(Z_\tau)\varphi_\tau=-(\varepsilon_1^2+\varepsilon_2^2)\int h_1\Psi_1dx+o(\varepsilon^2)`$. In (A.8) $`\tau_2\tau_1^{-3}\to\frac12`$, $`\tau_1\tau_2^{-3}\to\frac12`$. Insert this in (A.16). ∎

*Proof of (A.1).* Let R be as in Lemma A.6 and $`W_{m_1,m_2}=e^{i(m_1\theta_1+m_2\theta_2)}R`$. By minimality and Lemma A.8 $`s(\tau_m)\le s(\tau_*)=b+(\varepsilon_1^2+\varepsilon_2^2)\hat\Sigma+o(\varepsilon^2)`$. On the other hand by Lemma A.8 and (A.12) $`s(\tau_m)=s_0(\tau_m)+(\varepsilon_1^2+\varepsilon_2^2)\hat\Sigma+o(\varepsilon^2)\ge b+(\varepsilon_1^2+\varepsilon_2^2)\hat\Sigma+o(\varepsilon^2)`$. So $`E_m(R)=s(\tau_m)=b+(\frac1{m_1^2}+\frac1{m_2^2})\hat\Sigma+o(j^{-2})`$, and by (A.4)

```math
M(W_{m_1,m_2})=8\pi^2b\,m_1m_2+8\pi^2\hat\Sigma\Big(\frac{m_2}{m_1}+\frac{m_1}{m_2}\Big)+o(1).
```

This is (A.1) with $`c=8\pi^2b`$ and $`c'=8\pi^2\hat\Sigma`$.

*The sign of c′.* Let $`a=\int x_1^2U^2`$ and $`e=\frac1n\int|x|^2|\nabla U|^2=\int x_1^2U'(|x|)^2dx`$. The four terms of $`\int h_1\Psi_1=\frac18\int(-\partial_1U-x_1U)\,x_1(dU+x\cdot\nabla U)`$ are

```math
-\tfrac d8\int x_1U\partial_1U=\tfrac d{16}b,\quad-\tfrac18\int x_1\partial_1U\,(x\cdot\nabla U)=-\tfrac e8,\quad-\tfrac d8\int x_1^2U^2=-\tfrac d8a,\quad-\tfrac18\int x_1^2U\,x\cdot\nabla U=\tfrac{n+2}{16}a=\tfrac d{16}a .
```

So $`\int h_1\Psi_1=\frac d{16}b-\frac e8-\frac d{16}a`$ and

```math
\hat\Sigma=\frac{(d+8)\,a-d\,b+2e}{32},\qquad c'=\frac{\pi^2}4\big((d+8)\,a-d\,b+2e\big).\qquad\text{(A.18)}
```

By (A.3) with ω = 2, $`\int(\partial_1U)^2=\frac b2`$. So $`b=-2\int x_1U\partial_1U\le2a^{1/2}(\frac b2)^{1/2}`$, that is $`a\ge\frac b2`$. Further $`nb=-2\int U\,x\cdot\nabla U\le2b^{1/2}(ne)^{1/2}`$, that is $`e\ge\frac n4b=\frac{d-2}4b`$. Hence

```math
\hat\Sigma\ge\frac b{32}\Big(\frac{d+8}2-d+\frac{d-2}2\Big)=\frac{3b}{32},\qquad c'\ge\frac3{32}c>0.
```

### A.8 Positivity

Let $`R^-=\max(-R,0)\in H_m`$. As Z<sub>τ</sub> ≥ 0, $`0\le R^-\le|\varphi_{\tau_m}|`$. From $`DE_m(R)R^-=0`$ we get $`\|R^-\|_m^2=\int(R^-)^{p+1}d\mu`$. By (A.5) the right-hand side is $`\le C_0\|R^-\|_m^{p+1}`$, so R<sup>−</sup> = 0 or $`\|R^-\|_m\ge C_0^{-1/(p-1)}`$. It is also $`\le\int|\varphi_{\tau_m}|^{p+1}d\mu\le C_0(C_2\varepsilon)^{p+1}\to0`$. So R<sup>−</sup> = 0 for large j, that is R ≥ 0, R ≠ 0. R is of class C<sup>2</sup> for $`\rho_1\rho_2>0`$ by (K1), and there

```math
-\Delta R-\frac1{\rho_1}\partial_{\rho_1}R-\frac1{\rho_2}\partial_{\rho_2}R+\Big(1+\frac{m_1^2}{\rho_1^2}+\frac{m_2^2}{\rho_2^2}\Big)R=R^p\ge0
```

(Δ is the Laplacian in the variables $`(\rho_1,\rho_2,z)`$). So R > 0 for $`\rho_1\rho_2>0`$ by the strong maximum principle.

### A.9 $`W_{m_1,m_2}\in𝒮(ℝ^d)`$ if 2m<sub>1</sub>/d and 2m<sub>2</sub>/d are integers

Let $`\kappa_i=2m_i/d\inℕ`$, $`W=W_{m_1,m_2}`$. In this subsection the constants may depend on m<sub>1</sub>, m<sub>2</sub>. By (K1) R is bounded and $`R(\rho_1,\rho_2,z)\le Ce^{-c_0(\rho_1+\rho_2+|z|)}`$. For $`Y_i\inℝ^{2m_i+2}\setminus\{0\}`$ put

```math
v(Y_1,Y_2,z)=|Y_1|^{-m_1}|Y_2|^{-m_2}R(|Y_1|,|Y_2|,z).
```

*The equation of v.* With $`R=\rho_1^{m_1}\rho_2^{m_2}v`$ we have $`R_{\rho_i\rho_i}+\frac1{\rho_i}R_{\rho_i}-\frac{m_i^2}{\rho_i^2}R=\rho_1^{m_1}\rho_2^{m_2}\big(v_{\rho_i\rho_i}+\frac{2m_i+1}{\rho_i}v_{\rho_i}\big)`$ and $`R^p=\rho_1^{m_1}\rho_2^{m_2}\,\rho_1^{4m_1/d}\rho_2^{4m_2/d}\,v^p`$. So for Y<sub>1</sub> ≠ 0, Y<sub>2</sub> ≠ 0

```math
-\Delta v+v=|Y_1|^{2\kappa_1}|Y_2|^{2\kappa_2}v^p=𝒱v,\qquad𝒱:=|Y_1|^{2\kappa_1}|Y_2|^{2\kappa_2}v^{p-1}=R^{p-1}\ \text{bounded},\qquad\text{(A.19)}
```

where Δ is the Laplacian of $`ℝ^{𝗇}:=ℝ^{2m_1+2}\timesℝ^{2m_2+2}\timesℝ^{d-4}`$, and $`|Y_1|^{2\kappa_1}|Y_2|^{2\kappa_2}`$ is a polynomial. We have $`\int v^2\rho_1^{2m_1+1}\rho_2^{2m_2+1}=\int R^2\rho_1\rho_2`$ and $`|\nabla v|^2\rho_1^{2m_1+1}\rho_2^{2m_2+1}\le3\big(|\nabla R|^2+\sum_im_i^2R^2/\rho_i^2\big)\rho_1\rho_2`$. The sets $`\{Y_i=0\}`$ have codimension $`2m_i+2\ge4`$, so the cut-off functions $`\eta(|Y_i|/\delta)`$ of Lemma A.1 satisfy $`\|\nabla[\eta(|Y_i|/\delta)]\|_{L^2(𝖡)}\to0`$ as δ → 0, for every ball 𝖡. It follows that $`v\in H^1(ℝ^{𝗇})`$ and that (A.19) holds weakly in ℝ<sup>𝗇</sup>.

*Smoothness.* 𝒱 is bounded, so v is locally bounded, $`v\in W^{2,q}_{loc}`$ for all q < ∞, $`v\in C^{1,\alpha}_{loc}`$. v ≥ 0 and v ≠ 0, so v > 0 everywhere by Harnack's inequality. Then v<sup>p</sup> is as smooth as v, and by Schauder estimates and induction $`v\in C^\infty(ℝ^{𝗇})`$. As v depends on Y<sub>i</sub> only through |Y<sub>i</sub>|,

```math
W(x)=(x_1+ix_2)^{m_1}(x_3+ix_4)^{m_2}\,v\big((x_1,x_2,0,\dots,0),(x_3,x_4,0,\dots,0),z\big),\qquad\text{(A.20)}
```

where $`x_1,\dots,x_4`$ are here the Cartesian coordinates with $`x_1+ix_2=\rho_1e^{i\theta_1}`$, $`x_3+ix_4=\rho_2e^{i\theta_2}`$. So $`W\in C^\infty(ℝ^d)`$.

*Decay.* Let $`\xi_0=(Y_{1,0},Y_{2,0},z_0)\inℝ^{𝗇}`$, and let $`\xi'=(Y_1',Y_2',z_0)`$ be the point which we get from ξ<sub>0</sub> if we replace each $`Y_{i,0}`$ with $`|Y_{i,0}|<2`$ by a vector of length 2. As $`|\xi_0-\xi'|\le8`$, Harnack's inequality for (A.19) gives $`C^{-1}v(\xi')\le v(\xi_0)\le Cv(\xi')`$, and $`C^{-1}\le\tilde v\le C`$ in the ball $`B_1(\xi_0)`$ for $`\tilde v:=v/v(\xi_0)`$; here C does not depend on ξ<sub>0</sub>. In this ball

```math
-\Delta\tilde v+\tilde v=𝖺\,\tilde v^p,\qquad𝖺(Y_1,Y_2)=|Y_1|^{2\kappa_1}|Y_2|^{2\kappa_2}v(\xi_0)^{p-1}.
```

In $`B_1(\xi_0)`$ every derivative of $`|Y_i|^{2\kappa_i}`$ is bounded by $`C|Y_i'|^{2\kappa_i}`$ (consider the cases $`|Y_{i,0}|\ge2`$ and $`|Y_{i,0}|<2`$). So every derivative of 𝖺 is bounded in $`B_1(\xi_0)`$ by $`C|Y_1'|^{2\kappa_1}|Y_2'|^{2\kappa_2}v(\xi')^{p-1}=C𝒱(\xi')\le C`$, uniformly in ξ<sub>0</sub>. Interior elliptic estimates give $`|\partial^\alpha\tilde v(\xi_0)|\le C_\alpha`$, that is $`|\partial^\alpha v|\le C_\alpha v`$ in ℝ<sup>𝗇</sup>. Finally $`v(\xi_0)\le Cv(\xi')\le CR(|Y_1'|,|Y_2'|,z_0)\le Ce^{-c_0|\xi_0|}`$, because $`|Y_i'|\ge2`$ and $`|Y_i'|\ge|Y_{i,0}|`$. So all derivatives of v, and by (A.20) all derivatives of W, decay exponentially: $`W\in𝒮(ℝ^d)`$. This completes the proof of Theorem 9. ∎

**Remark A.9.** The same method should give states with k ≤ d/2 angular momenta. For k ≥ 3 the proof of Lemma A.2 has to be changed: in the cell $`\kappa=(0,\dots,0)`$ it gives only the constant $`C\big(\prod_im_i/\sum_im_i^2\big)^{2/d}`$, which is not bounded; one can use dyadic cells instead of unit cells. We do not carry this out and do not use it. In the same way $`a_1,a_2`$ enter the proof only through ε<sub>i</sub> ≤ ε. So for all integers $`m_1,m_2\ge m_0(d)`$ one expects $`M(W_{m_1,m_2})=c\,m_1m_2+(c'+o(1))\big(\frac{m_1}{m_2}+\frac{m_2}{m_1}\big)`$ as $`\min(m_1,m_2)\to\infty`$; the additive error is o(1) if $`m_1/m_2`$ stays in a compact subset of (0,∞). This is not used either.

---

## 3. Appendix B. Solutions with a residual: an infinite-dimensional family for every bound state (d = 2)

The solutions (1.1) leave no mass outside the blow-up point. We show that for d = 2 every mass M(W) is also concentrated by solutions which have a non-trivial regular part, like the Bourgain–Wang solutions for W = Q. In this section d = 2, so (NLS) is the cubic equation $`i\partial_tu+\Delta u+|u|^2u=0`$ in ℝ<sup>2</sup>.

For s > 1 let 𝒢<sub>s</sub> be the set of all $`f\in C_c^\infty(ℝ^2\setminus\{0\};ℂ)`$ (so f = 0 near 0) for which there is a C with $`|\partial^\alpha f(x)|\le C^{|\alpha|+1}(\alpha!)^s`$ for all α, x. This is a vector space, and it is well known that it has infinite dimension for every s > 1 (Gevrey functions with compact support; examples are the products $`\chi(x_1-p_1)\chi(x_2-p_2)`$ with $`\chi(r)=h(\epsilon+r)h(\epsilon-r)`$, $`h(r)=\exp(-r^{-1/(s-1)})`$ for r > 0, h = 0 for r ≤ 0, $`|p|>2\epsilon>0`$).

**Theorem 11.** *Let d = 2 and let W be any bound state. There is a number s<sub>W</sub> > 1 with the following property. For every $`z^*\in𝒢_s`$, $`1<s<s_W`$, there are δ > 0 and a solution $`u\in C([-\delta,0);\Sigma)`$ of (NLS) with*

```math
u(t)-u_W(t)\to z^*\quad\text{in }H^1(ℝ^2)\qquad(t\uparrow0),\qquad u_W\text{ from (1.1)}.
```

*In particular $`\|\nabla u(t)\|\to\infty`$ and $`|u(t)|^2dx\rightharpoonup M(W)\,\delta_0+|z^*|^2dx`$.*

For W = Q such solutions were constructed by Bourgain and Wang [BW] for a larger class of z<sup>\*</sup>. For a general bound state we have no information about the eigenvalues of the linearised operator on the imaginary axis (embedded eigenvalues, multiplicities, signature), and we use only that the linearised flow grows at most polynomially on the centre space. This growth is compensated by the strong flatness of the regular part z(t) near x = 0 as t → 0.

**Conventions for Section 3.** W, s and z<sup>\*</sup> are fixed. Constants C, c > 0 may change from line to line and do not depend on t, τ, j. ‖·‖ is the L<sup>2</sup> norm. Function spaces consist of complex functions, but they are regarded as real vector spaces when real-linear operators act on them.

### B.1 The regular part

Let z<sup>\*</sup> = 0 for $`|x|<2r_0`$, $`0<r_0\le1`$. For ρ > 0 let A<sub>ρ</sub> be the Banach space of all f with $`|f|_\rho=(2\pi)^{-2}\int_{ℝ^2}e^{\rho|\xi|^{1/s}}|\hat f(\xi)|d\xi<\infty`$, where $`\hat f(\xi)=\int f(x)e^{-ix\cdot\xi}dx`$ (in B.3 the hat has another meaning). Since $`|\xi+\eta|^{1/s}\le|\xi|^{1/s}+|\eta|^{1/s}`$, we have $`|fg|_\rho\le|f|_\rho|g|_\rho`$; also $`|\bar f|_\rho=|f|_\rho`$, $`\|f\|_\infty\le|f|_\rho`$, and $`e^{it\Delta}`$ is a strongly continuous group of isometries of A<sub>ρ</sub>. From the definition of 𝒢<sub>s</sub> we get $`|\xi|^N|\hat z^*(\xi)|\le C^{N+1}(N!)^s`$ for all N, hence $`|\hat z^*(\xi)|\le Ce^{-2\rho|\xi|^{1/s}}`$ for some ρ > 0, so $`z^*\in A_\rho`$. By the contraction principle there are $`\delta_0\in(0,1]`$ and a solution $`z\in C([-\delta_0,0];A_\rho)`$ of the integral equation of (NLS) with $`z(0)=z^*`$ and $`|z(t)|_\rho\le K:=2|z^*|_\rho`$.

*$`z\in C([-\delta_0,0];𝒮)`$.* For k ≥ 2 let $`X^k=H^k\cap L^2(|x|^{2k}dx)`$. X<sup>k</sup> is an algebra, $`e^{it\Delta}`$ is a C<sup>0</sup> group on X<sup>k</sup> (because $`e^{-it\Delta}x_le^{it\Delta}=x_l-2it\partial_l`$), and $`\||f|^2f\|_{X^k}\le C_k\|f\|_\infty^2\|f\|_{X^k}`$. So the integral equation has a local solution in X<sup>k</sup> with data z<sup>\*</sup>, and by Gronwall's lemma it exists as long as its L<sup>∞</sup> norm stays bounded. X<sup>k</sup> and A<sub>ρ</sub> are contained in the algebra A<sub>0</sub> of functions with integrable Fourier transform, where the solution of the integral equation is unique. So the solution in X<sup>k</sup> is z, whose L<sup>∞</sup> norm is ≤ K, and it exists on $`[-\delta_0,0]`$. Hence $`z\in C([-\delta_0,0];𝒮)`$, and for all k, α

```math
\sup_{-\delta_0\le t\le0}\ \sup_x\,|x|^k|\partial_x^\alpha z(t,x)|<\infty .\qquad\text{(B.1)}
```

**Lemma B.1.** *There are c<sub>1</sub> > 0, C such that, with $`\gamma=\frac1{2s-1}\in(0,1)`$,*

```math
|\partial_x^\alpha z(t,x)|\le C\exp(-2c_1|t|^{-\gamma})\qquad(|x|\le r_0,\ -\delta_0\le t<0,\ |\alpha|\le3).\qquad\text{(B.2)}
```

*Proof.* *Step 0.* For $`0<\eta<\rho'\le\rho`$, $`\Delta:A_{\rho'}\to A_{\rho'-\eta}`$ is bounded, with

```math
|\Delta f|_{\rho'-\eta}\le\sup_{r>0}r^{2s}e^{-\eta r}\,|f|_{\rho'}=\Big(\frac{2s}{e\eta}\Big)^{2s}|f|_{\rho'}.
```

So the integral equation gives $`z\in C^1([-\delta_0,0];A_{\rho'})`$ for every ρ′ < ρ, and $`\partial_tz=i\Delta z+iz^2\bar z`$. If $`z\in C^j([-\delta_0,0];A_{\rho'})`$ for all ρ′ < ρ, then the right-hand side of this equation has the same property, so $`z\in C^{j+1}([-\delta_0,0];A_{\rho'})`$ for all ρ′ < ρ. Thus all time derivatives of z exist in all A<sub>ρ′</sub>, ρ′ < ρ.

*Step 1.* We claim: there is Λ such that for all j ≥ 0, 0 < σ < ρ, $`t\in[-\delta_0,0]`$

```math
|\partial_t^jz(t)|_{\rho-\sigma}\le B_j\,\sigma^{-2sj},\qquad B_j=K\Lambda^j(j!)^{2s}(j+1)^{-2}.\qquad\text{(B.3)}
```

For j = 0 this is true, also with σ = 0 (we read 0<sup>0</sup> = 1). Let (B.3) hold for 0, …, j. In $`\partial_t^{j+1}z=i\Delta\partial_t^jz+i\partial_t^j(z^2\bar z)`$ we use the bound for Δ with $`\rho'=\rho-\frac{j\sigma}{j+1}`$, $`\eta=\frac\sigma{j+1}`$, and $`(\frac{j+1}j)^{2sj}\le e^{2s}`$ for j ≥ 1:

```math
|\Delta\partial_t^jz|_{\rho-\sigma}\le\Big(\frac{2s(j+1)}{e\sigma}\Big)^{2s}B_j\Big(\frac{j\sigma}{j+1}\Big)^{-2sj}\le(2s)^{2s}(j+1)^{2s}B_j\,\sigma^{-2s(j+1)}\le\frac{4(2s)^{2s}}\Lambda B_{j+1}\sigma^{-2s(j+1)} .
```

By Leibniz' rule, with $`j_1!j_2!j_3!\le j!`$ and $`\sum_{j_1+j_2+j_3=j}\prod(j_i+1)^{-2}\le C_3(j+1)^{-2}`$,

```math
|\partial_t^j(z^2\bar z)|_{\rho-\sigma}\le\sum_{j_1+j_2+j_3=j}\frac{j!}{j_1!j_2!j_3!}B_{j_1}B_{j_2}B_{j_3}\sigma^{-2sj}\le C_3K^3\Lambda^j(j!)^{2s}(j+1)^{-2}\sigma^{-2sj}\le\frac{4C_3K^2\rho^{2s}}\Lambda B_{j+1}\sigma^{-2s(j+1)} .
```

So (B.3) holds for j+1 if $`\Lambda=4(2s)^{2s}+4C_3K^2\rho^{2s}`$.

*Step 2.* For |α| ≤ 3, $`\|\partial_x^\alpha f\|_\infty\le C|f|_{\rho/2}`$. So (B.3) with σ = ρ/2 gives $`\sup_{t,x}|\partial_t^j\partial_x^\alpha z|\le C^{j+1}(j!)^{2s}`$. By (NLS), $`\partial_t^jz(0,x)`$ is a polynomial, without constant term, in the derivatives of $`z^*,\overline{z^*}`$ at x; so $`\partial_t^j\partial_x^\alpha z(0,x)=0`$ for $`|x|<2r_0`$. Taylor's formula in t gives for $`|x|\le r_0`$ and every J ≥ 1

```math
|\partial_x^\alpha z(t,x)|\le\frac{|t|^J}{J!}C^{J+1}(J!)^{2s}\le C_4\,\big(C_4|t|J^{2s-1}\big)^J .
```

Take for J the integer part of $`(2C_4|t|)^{-\gamma}`$ if $`(2C_4|t|)^{-\gamma}\ge1`$. Then $`C_4|t|J^{2s-1}\le\frac12`$, and the right-hand side is $`\le C_42^{-J}\le2C_4\exp(-(\ln2)(2C_4|t|)^{-\gamma})`$. For the other t, |t| is bounded below and (B.2) is trivial. ∎

### B.2 The equation in the variables (τ,y)

For t < 0 let $`\tau=\frac1{|t|}`$, y = τx, and

```math
u(t,x)=\tau\,v(\tau,\tau x)\,e^{-i\tau|x|^2/4}.\qquad\text{(B.4)}
```

A computation as in the proof of Lemma 1.1 gives $`i\partial_tu+\Delta u+|u|^2u=\tau^3e^{-i\tau|x|^2/4}\big(i\partial_\tau v+\Delta v+|v|^2v\big)(\tau,\tau x)`$. So u solves (NLS) for t < 0 if and only if $`i\partial_\tau v+\Delta v+|v|^2v=0`$ for τ > 0. u<sub>W</sub> corresponds to $`e^{i\tau}W`$. Let ζ correspond to z and $`\tilde\zeta=e^{-i\tau}\zeta`$, that is

```math
\tilde\zeta(\tau,y)=e^{-i\tau}\tau^{-1}z\Big(-\frac1\tau,\frac y\tau\Big)e^{i|y|^2/(4\tau)},\qquad\tau\ge\frac1{\delta_0}.
```

Then $`\tilde\zeta\in C([1/\delta_0,\infty);𝒮)`$, and since $`\partial_{y_l}\big[g(\tfrac y\tau)e^{i|y|^2/(4\tau)}\big]=\big[(\tfrac1\tau\partial_{x_l}+\tfrac i2x_l)g\big](\tfrac y\tau)\,e^{i|y|^2/(4\tau)}`$, (B.1) and (B.2) give for |α| ≤ 3

```math
\|\partial_y^\alpha\tilde\zeta(\tau)\|_{L^\infty}\le\frac C\tau,\qquad|\partial_y^\alpha\tilde\zeta(\tau,y)|\le C\exp(-2c_1\tau^\gamma)\ \text{ for }|y|\le r_0\tau.\qquad\text{(B.5)}
```

We look for $`v=e^{i\tau}(W+w+\tilde\zeta)`$. With the real-linear operator $`ℒw=-\Delta w+w-2|W|^2w-W^2\bar w`$ and $`𝒩(f)=|f|^2f`$, the equations for v, W and ζ̃ give

```math
\partial_\tau w=𝖠w+iF(\tau,w),\quad𝖠:=-iℒ,\qquad F(\tau,w)=𝒩(W+\tilde\zeta+w)-𝒩(W)-𝒩(\tilde\zeta)-2|W|^2w-W^2\bar w .\qquad\text{(B.6)}
```

*Estimate of F.* Let $`Y=\{f\in H^3(ℝ^2;ℂ):|y|f\in L^2\}`$, $`\|f\|_Y=\|f\|_{H^3}+\||y|f\|`$. As d = 2 and the nonlinearity is a polynomial in W, W̅, (K1) and elliptic regularity give W ∈ C<sup>∞</sup> and $`|\partial^\alpha W(y)|\le C_\alpha e^{-c_2|y|}`$. The part of F which does not contain w is $`F(\tau,0)=2|W|^2\tilde\zeta+W^2\bar{\tilde\zeta}+2W|\tilde\zeta|^2+\overline W\tilde\zeta^2`$: every term contains a factor W or W̅ and a factor ζ̃ or $`\bar{\tilde\zeta}`$. By (B.5) for $`|y|\le r_0\tau`$, and by the decay of W for $`|y|\ge r_0\tau`$, its norm in Y is $`\le Ce^{-2c_3\tau^\gamma}`$ for some c<sub>3</sub> > 0. The terms which are linear in $`(w,\bar w)`$ have the coefficients $`2W\bar{\tilde\zeta}+2\overline W\tilde\zeta+2|\tilde\zeta|^2`$ and $`2W\tilde\zeta+\tilde\zeta^2`$, whose norms in $`W^{3,\infty}`$ are $`\le C\tau^{-2}`$ by the same argument. $`H^3(ℝ^2)`$ and Y are algebras, and $`\|fg\|_Y\le C\|f\|_{W^{3,\infty}}\|g\|_Y`$. So for $`\tau\ge1/\delta_0`$ and $`\|w\|_Y,\|w'\|_Y\le1`$

```math
\|F(\tau,0)\|_Y\le Ce^{-2c_3\tau^\gamma},\qquad\|F(\tau,w)-F(\tau,w')\|_Y\le C\big(\tau^{-2}+\|w\|_Y+\|w'\|_Y\big)\|w-w'\|_Y.\qquad\text{(B.7)}
```

If $`I\subset[1/\delta_0,\infty)`$ is an interval and $`w\in C(I;Y)`$, then $`F(\cdot,w(\cdot))\in C(I;Y)`$, because $`\tilde\zeta\in C(I;𝒮)`$.

### B.3 The linearised flow

Let $`X=H^1(ℝ^2;ℂ)`$, a real Hilbert space with the scalar product $`(f,g)_X=\mathrm{Re}\int(\nabla f\cdot\nabla\bar g+f\bar g)`$, and

```math
B(f,g)=\mathrm{Re}\int\big(\nabla f\cdot\nabla\bar g+f\bar g-2|W|^2f\bar g-W^2\bar f\bar g\big),\qquad f,g\in X.
```

B is a bounded symmetric bilinear form, and $`B(f,g)=\mathrm{Re}\int(ℒf)\bar g`$ for f ∈ H<sup>2</sup>. We have $`𝖠=-i(1-\Delta)+𝖵`$, $`𝖵w=i(2|W|^2w+W^2\bar w)`$. $`-i(1-\Delta)`$ generates a unitary group on X and a C<sup>0</sup> group on Y (because $`y_le^{i\sigma\Delta}f=e^{i\sigma\Delta}(y_lf-2i\sigma\partial_lf)`$), and 𝖵 is bounded on X and on Y. So 𝖠 with domain $`D(𝖠)=H^3(ℝ^2;ℂ)`$ generates a C<sup>0</sup> group $`e^{\sigma𝖠}`$ on X, whose restriction to Y is a C<sup>0</sup> group on Y. The graph norm of 𝖠 in X is equivalent to the norm of H<sup>3</sup>.

**Proposition B.2 (exponential trichotomy).** *There are a decomposition $`X=E^s\oplus E^c\oplus E^u`$ into closed subspaces which are invariant under $`e^{\sigma𝖠}`$, $`\dim E^s=\dim E^u<\infty`$, $`E^s\oplus E^u\subset H^3`$, and numbers λ > 0, $`k_0\inℕ`$, C such that in the norm of X*

```math
\|e^{\sigma𝖠}f\|\le Ce^{-\lambda\sigma}\|f\|\ (f\in E^s,\sigma\ge0),\quad\|e^{\sigma𝖠}f\|\le Ce^{\lambda\sigma}\|f\|\ (f\in E^u,\sigma\le0),\quad\|e^{\sigma𝖠}f\|\le C(1+|\sigma|)^{k_0}\|f\|\ (f\in E^c,\sigma\inℝ),
```

*and the same estimates hold for f ∈ H<sup>3</sup> in the norm of H<sup>3</sup>.*

This is a special case of a theorem of Lin and Zeng ([LZ], Theorem 2.2, with J = −i, L = ℒ; the hypotheses (H1)–(H3) there are satisfied, because J with the domain $`H^1\subset H^{-1}`$ satisfies $`J^*=-J`$, ℒ is a compact perturbation of $`1-\Delta:H^1\to H^{-1}`$, and $`\kerℒ\subset H^3`$). So that the text does not depend on [LZ], we give a direct proof for the operator at hand.

*Proof.* The statement about H<sup>3</sup> follows from the statement about X: the subspaces are invariant, 𝖠 commutes with $`e^{\sigma𝖠}`$, and the graph norm is equivalent to the H<sup>3</sup> norm. So let the norm be that of X.

*(1) The form B.* By the Riesz representation $`B(f,g)=(𝖲f,g)_X`$, $`𝖲=1-(1-\Delta)^{-1}(2|W|^2\cdot+W^2\bar\cdot)`$. As W is bounded and tends to 0 at infinity, 𝖲 is the identity minus a compact self-adjoint operator. So $`X=X_-\oplus N\oplus X_+`$ (spectral subspaces of 𝖲) with $`\dim X_-=:𝗇<\infty`$, dim N < ∞, $`N=\{f:B(f,X)=0\}=\kerℒ`$, and B is uniformly positive on X<sub>+</sub> and negative on $`X_-\setminus\{0\}`$. Consequently

```math
\text{a subspace }Z\subset X\text{ with }B(f,f)\le0\text{ on }Z\text{ and }Z\cap N=\{0\}\text{ has }\dim Z\le𝗇,\qquad\text{(B.8)}
```

because the projection onto X<sub>−</sub> along N⊕X<sub>+</sub> is injective on Z. For $`f,g\in H^3`$ we have $`B(𝖠f,g)=\mathrm{Re}\int(ℒg)\overline{(-iℒf)}=\mathrm{Re}\,i\int(ℒg)\overline{ℒf}`$, and this is antisymmetric in (f,g). So

```math
B(𝖠f,g)=-B(f,𝖠g)\ (f,g\in H^3),\qquad B(e^{\sigma𝖠}f,e^{\sigma𝖠}g)=B(f,g)\ (f,g\in X,\ \sigma\inℝ),\qquad\text{(B.9)}
```

and $`e^{\sigma𝖠}f=f`$ for f ∈ N (N ⊂ H<sup>3</sup> by elliptic regularity).

*(2) The spectrum outside iℝ.* We complexify: $`X_{ℂ}\cong H^1\times H^1`$ via $`w\mapsto(w,\bar w)`$ for w ∈ X. Then $`𝖠=𝖣+𝖵`$, $`𝖣=\mathrm{diag}(-i(1-\Delta),i(1-\Delta))`$, and 𝖵 is the multiplication by a matrix whose entries are smooth and decay exponentially together with their derivatives. 𝖣 is skew-adjoint, so $`\|(𝖣-\mu)^{-1}\|\le|\mathrm{Re}\,\mu|^{-1}`$, and $`𝖵(𝖣-\mu)^{-1}`$ is compact for μ ∉ iℝ. Moreover $`𝖠-\mu=(1+𝖵(𝖣-\mu)^{-1})(𝖣-\mu)`$ is invertible if $`|\mathrm{Re}\,\mu|>\|𝖵\|`$. So by the analytic Fredholm theorem, applied in each of the two half-planes, the spectrum of 𝖠 in ℂ∖iℝ consists of isolated eigenvalues of finite algebraic multiplicity. Let E<sub>μ</sub> be the generalised eigenspace of such a μ ($`E_\mu\subset H^3\times H^3`$), and extend B to a sesquilinear form on X<sub>ℂ</sub> (linear in the first argument). If f ∈ E<sub>μ</sub>, g ∈ E<sub>ν</sub>, then by (B.9) $`B(f,g)=B(e^{\sigma𝖠}f,e^{\sigma𝖠}g)=e^{(\mu+\bar\nu)\sigma}\cdot(\text{polynomial in }\sigma)`$ for all σ ∈ ℝ. Hence

```math
B(E_\mu,E_\nu)=0\qquad\text{if }\mu+\bar\nu\ne0.\qquad\text{(B.10)}
```

So B = 0 on the span of all E<sub>μ</sub> with Re μ > 0. This span has trivial intersection with N<sub>ℂ</sub> (on which 𝖠 = 0), so by the complex version of (B.8) its dimension is ≤ 𝗇; the same is true for Re μ < 0. Hence there are only finitely many eigenvalues outside iℝ. The set of these eigenvalues is invariant under complex conjugation, because 𝖠 is real. So $`\bigoplus_{\mathrm{Re}\,\mu>0}E_\mu`$ and $`\bigoplus_{\mathrm{Re}\,\mu<0}E_\mu`$ are the complexifications of real subspaces E<sup>u</sup> and E<sup>s</sup> of X, $`E^{s},E^u\subset H^3`$.

*(3) The space E<sup>c</sup>.* Let P<sub>h</sub> be the Riesz projection of 𝖠 which belongs to all eigenvalues outside iℝ; its range is $`(E^s\oplus E^u)_{ℂ}`$. It is real. Let $`E^c=\{f\in X:P_hf=0\}`$. E<sup>c</sup> is closed and invariant, $`X=E^s\oplus E^c\oplus E^u`$, and N ⊂ E<sup>c</sup>. If μ and −μ̄ are in the resolvent set, then $`B((\mu-𝖠)^{-1}f,g)=B(f,(\bar\mu+𝖠)^{-1}g)`$ by (B.9). We integrate this over a contour which encloses all eigenvalues outside iℝ, and no other point of the spectrum, and which is symmetric with respect to the reflection $`\mu\mapsto-\bar\mu`$. (Such a contour exists: take small circles around the finitely many eigenvalues outside iℝ and around their mirror images.) We get $`B(P_hf,g)=B(f,P_hg)`$. Therefore

```math
B(E^s\oplus E^u,E^c)=0.
```

If $`f\in E^s\oplus E^u`$ and $`B(f,E^s\oplus E^u)=0`$, then $`B(f,X)=0`$, so $`f\in N\cap(E^s\oplus E^u)=\{0\}`$. So B is non-degenerate on $`E^s\oplus E^u`$. As B = 0 on E<sup>s</sup> and on E<sup>u</sup> by (B.10), $`\dim E^s=\dim E^u`$. On the finite-dimensional spaces E<sup>s</sup>, E<sup>u</sup> the first two estimates of the proposition hold for every $`\lambda<\min|\mathrm{Re}\,\mu|`$ (for every λ > 0 if $`E^s=E^u=\{0\}`$).

*(4) Growth on E<sup>c</sup>: an invariant subspace.* Let Y<sub>c</sub> be the orthogonal complement of N in E<sup>c</sup>, $`\pi:E^c\to Y_c`$ the orthogonal projection, and $`\hat U(\sigma)=\pi e^{\sigma𝖠}|_{Y_c}`$. Since $`e^{\sigma𝖠}=1`$ on N and $`B(N,\cdot)=0`$, Û is a C<sup>0</sup> group on Y<sub>c</sub>, and it leaves B invariant. On Y<sub>c</sub> the form B is given by the identity minus a compact operator. It is non-degenerate: if f ∈ Y<sub>c</sub> and $`B(f,Y_c)=0`$, then $`B(f,E^c)=0`$, so $`B(f,X)=0`$ by (3), $`f\in N\cap Y_c=\{0\}`$. So $`Y_c=Y_-\oplus Y_+`$ with $`𝗇_c:=\dim Y_-\le𝗇`$ and $`B(f,f)=|f_+|^2-|f_-|^2`$, where |·| is an equivalent norm. If a subspace of Y<sub>c</sub> is non-positive (that is $`B(f,f)\le0`$ on it), the projection to Y<sub>−</sub> along Y<sub>+</sub> is injective on it; so its dimension is ≤ 𝗇<sub>c</sub>.

*Claim: there is a non-positive subspace $`\hat W\subset Y_c`$ with $`\dim\hat W=𝗇_c`$ and $`\hat U(\sigma)\hat W=\hat W`$ for all σ.* (Pontryagin.) The non-positive subspaces of dimension 𝗇<sub>c</sub> are the graphs $`G_{𝗄}=\{f+𝗄f:f\in Y_-\}`$, where 𝗄 belongs to the closed unit ball ℬ of the space of linear maps $`Y_-\to Y_+`$ (operator norm with respect to |·|). With the weak operator topology ℬ is a compact convex subset of a locally convex space. As Û(σ) is invertible and preserves B, $`\hat U(\sigma)G_{𝗄}=G_{\Phi_\sigma(𝗄)}`$ with $`\Phi_\sigma(𝗄)=P_+\hat U(\sigma)(1+𝗄)\,[P_-\hat U(\sigma)(1+𝗄)]^{-1}\inℬ`$, where P<sub>±</sub> are the projections to Y<sub>±</sub>. Φ<sub>σ</sub> is continuous: if $`𝗄_\alpha\to𝗄`$ weakly, then the operators $`P_-\hat U(\sigma)(1+𝗄_\alpha)`$ in the finite-dimensional space Y<sub>−</sub> converge in norm, so their inverses converge, too. By the Schauder–Tychonoff theorem the sets $`ℱ_l=\{𝗄\inℬ:\Phi_{2^{-l}}(𝗄)=𝗄\}`$, l ∈ ℕ, are not empty. They are closed, and $`ℱ_{l+1}\subsetℱ_l`$. So there is $`𝗄\in\bigcap_lℱ_l`$, and $`\hat W=G_{𝗄}`$ is invariant under $`\hat U(q2^{-l})`$ for all q ∈ ℤ, l ∈ ℕ, hence under all Û(σ) by strong continuity.

*(5) Growth on E<sup>c</sup>: triangular form.* In this step ⊥ means orthogonality with respect to B in Y<sub>c</sub>. Let $`\hat W_0=\hat W\cap\hat W^\perp`$, $`𝗆=\dim\hat W_0\le𝗇_c`$. Ŵ<sup>⊥</sup> is closed and invariant, and B ≥ 0 on Ŵ<sup>⊥</sup>: if $`f\in\hat W^\perp`$ and $`B(f,f)<0`$, then f ∉ Ŵ, and $`\hat W+ℝf`$ would be non-positive with dimension $`𝗇_c+1`$. Moreover $`\hat W+\hat W^\perp=\hat W_0^\perp`$, since the first space is contained in the second and both have codimension 𝗆 (B is non-degenerate, so Ŵ<sup>⊥</sup> has codimension 𝗇<sub>c</sub>). Choose closed complements: $`\hat W=\hat W_0\oplus Z_1`$, $`\hat W^\perp=\hat W_0\oplus Z_2`$, $`Y_c=\hat W_0\oplus Z\oplus Z_3`$ with $`Z=Z_1\oplus Z_2`$, so $`\hat W_0^\perp=\hat W_0\oplus Z`$ and $`\dim Z_3=𝗆`$. By the Cauchy–Schwarz inequality for semidefinite forms and $`\hat W^{\perp\perp}=\hat W`$, B < 0 on $`Z_1\setminus\{0\}`$ and B > 0 on $`Z_2\setminus\{0\}`$; B is uniformly positive on Z<sub>2</sub>, because it is given there by the identity minus a compact operator. The spaces $`\hat W_0\subset\hat W_0^\perp\subset Y_c`$ are invariant. So with respect to $`Y_c=\hat W_0\oplus Z\oplus Z_3`$

```math
\hat U(\sigma)=\begin{pmatrix}𝖺&𝖻&𝖼\\0&𝖽&𝖾\\0&0&𝖿\end{pmatrix}(\sigma),
```

where 𝖺, 𝖽, 𝖿 are C<sup>0</sup> groups. 𝖽(σ) is the action of Û(σ) on $`\hat W_0^\perp/\hat W_0\cong Z_1\oplus Z_2`$; it leaves both summands (the images of Ŵ and Ŵ<sup>⊥</sup>) and B invariant, and B is definite on each of them. So $`\sup_\sigma\|𝖽(\sigma)\|<\infty`$. B gives a non-degenerate pairing of Ŵ<sub>0</sub> with $`Y_c/\hat W_0^\perp\cong Z_3`$, so 𝖿(σ) is the inverse of the transpose of 𝖺(σ).

$`𝖺(\sigma)=e^{\sigma𝖺'}`$ with an 𝗆×𝗆 matrix 𝖺′. *All eigenvalues of 𝖺′ are in iℝ.* Let $`\hat U(\sigma)f=e^{\mu\sigma}f`$, $`0\ne f\in(\hat W_0)_{ℂ}`$, μ ≠ 0. Then $`e^{\sigma𝖠}f=e^{\mu\sigma}f+g(\sigma)`$ with $`g(\sigma)\in N_{ℂ}`$, and the group law gives $`g(\sigma+\sigma')=e^{\mu\sigma'}g(\sigma)+g(\sigma')`$. Exchanging σ and σ′ we get $`g(\sigma)=(e^{\mu\sigma}-1)g_0`$ with some $`g_0\in N_{ℂ}`$. So $`e^{\sigma𝖠}(f+g_0)=e^{\mu\sigma}(f+g_0)`$ with $`0\ne f+g_0\in E^c_{ℂ}`$, and μ ∈ iℝ by the definition of E<sup>c</sup>.

Hence $`\|𝖺(\sigma)\|+\|𝖿(\sigma)\|\le C(1+|\sigma|)^{𝗆-1}`$ if 𝗆 ≥ 1. For l ∈ ℕ we get from $`\hat U(l+1)=\hat U(1)\hat U(l)=\hat U(l)\hat U(1)`$ by induction

```math
𝖾(l)=\sum_{i< l}𝖽(1)^{l-1-i}𝖾(1)𝖿(1)^i=O(l^{𝗆}),\qquad𝖻(l)=\sum_{i< l}𝖺(1)^{l-1-i}𝖻(1)𝖽(1)^i=O(l^{𝗆}),
```
```math
𝖼(l)=\sum_{i< l}𝖺(1)^{l-1-i}\big(𝖻(1)𝖾(i)+𝖼(1)𝖿(i)\big)=O(l^{2𝗆}),
```

and in the same way for $`\hat U(-1)`$. So $`\|\hat U(\sigma)\|\le C(1+|\sigma|)^{2𝗆}`$ for σ ∈ ℝ (also for 𝗆 = 0). Finally, for f ∈ Y<sub>c</sub> and l ∈ ℕ, $`e^{l𝖠}f=\hat U(l)f+\sum_{i<l}(1-\pi)e^{𝖠}\hat U(i)f`$, and similarly for negative times. So the third estimate of the proposition holds with $`k_0=2𝗆+1\le2𝗇+1`$. ∎

Let P<sup>s</sup> be the projection of X onto E<sup>s</sup> along $`E^c\oplus E^u`$, and $`P=1-P^s`$.

**Lemma B.3.** *For f ∈ Y*

```math
\|e^{\sigma𝖠}P^sf\|_Y\le Ce^{-\lambda\sigma}\|f\|_Y\ (\sigma\ge0),\qquad\|e^{\sigma𝖠}Pf\|_Y\le C(1+|\sigma|)^{k_0+1}\|f\|_Y\ (\sigma\le0).\qquad\text{(B.11)}
```

*Proof.* *Elements of E<sup>s</sup> decay exponentially.* $`(E^s)_{ℂ}`$ is spanned by finitely many chains $`\phi_1,\dots,\phi_k\in H^3\times H^3`$ with $`(𝖠-\mu)\phi_l=\phi_{l-1}`$, ϕ<sub>0</sub> = 0, Re μ < 0 (μ and k depend on the chain). So $`\phi_l=(𝖣-\mu)^{-1}(\phi_{l-1}-𝖵\phi_l)`$. The components of 𝖣−μ are $`\mp i(-\Delta+\kappa_\pm^2)`$ with $`\kappa_\pm^2=1\mp i\mu`$. As $`\mathrm{Im}\,\kappa_\pm^2=\mp\,\mathrm{Re}\,\mu\ne0`$, we can take $`\mathrm{Re}\,\kappa_\pm>0`$, and $`(-\Delta+\kappa_\pm^2)^{-1}`$ is the convolution with $`\frac1{2\pi}K_0(\kappa_\pm|y|)`$, which is integrable against $`e^{c|y|}`$ for small c > 0. By induction on l, $`e^{c|y|}\phi_l\in L^2`$ for some c > 0.

So E<sup>s</sup> ⊂ Y, $`P^s:X\to Y`$ is bounded, and all norms on the finite-dimensional space E<sup>s</sup> are equivalent. This gives the first estimate.

For the second estimate let $`g=Pf=f-P^sf\in Y`$, σ<sub>1</sub> ≤ 0, $`𝗐(\sigma)=e^{\sigma𝖠}g`$, and $`𝗊=\sup_{\sigma_1\le\sigma\le0}\|𝗐(\sigma)\|_{H^3}`$. By Proposition B.2 $`𝗊\le C(1+|\sigma_1|)^{k_0}\|f\|_Y`$. We have $`𝗐\in C(ℝ;H^3)\cap C^1(ℝ;H^1)`$. For R ≥ 1 the function $`\phi_R(y)=|y|(1+|y|^2/R^2)^{-1/2}`$ is bounded, $`|\nabla\phi_R|\le1`$, $`\phi_R\le|y|`$. From $`\partial_\sigma𝗐=i(\Delta𝗐-𝗐+2|W|^2𝗐+W^2\bar{𝗐})`$ we get

```math
\Big|\frac d{d\sigma}\int\phi_R^2|𝗐|^2\Big|=\Big|2\,\mathrm{Re}\,i\int\phi_R^2\bar{𝗐}\big(\Delta𝗐+W^2\bar{𝗐}\big)\Big|\le4\|\phi_R𝗐\|\,\|\nabla𝗐\|+C\|𝗐\|^2\le C𝗊\,(\|\phi_R𝗐\|+𝗊),\qquad\sigma_1\le\sigma\le0,
```

with C independent of R. So the derivative of $`(\|\phi_R𝗐\|^2+𝗊^2)^{1/2}`$ is bounded by C𝗊, and $`\|\phi_R𝗐(\sigma_1)\|\le\||y|g\|+C(1+|\sigma_1|)𝗊`$. R → ∞ gives the claim. ∎

### B.4 The fixed point

Put $`s_W=1+\frac1{2(k_0+2)}`$ with k<sub>0</sub> from Proposition B.2, and let $`1<s<s_W`$. Then $`1-\gamma=\frac{2s-2}{2s-1}\le2(s-1)`$, so $`(1-\gamma)(k_0+2)<1`$.

**Lemma B.4.** *There are τ<sub>1</sub> and C such that for* $`\tau\ge\tau_0\ge\tau_1`$

```math
\int_{\tau_0}^\tau e^{-\lambda(\tau-\sigma)}\sigma^{-2}e^{-c_3\sigma^\gamma}d\sigma\le\frac C{\tau^2}e^{-c_3\tau^\gamma},\qquad\int_\tau^\infty(1+\sigma-\tau)^{k_0+1}\sigma^{-2}e^{-c_3\sigma^\gamma}d\sigma\le\frac C\tau e^{-c_3\tau^\gamma}.
```

*Proof.* The function $`\sigma\mapsto e^{\lambda\sigma/2}\sigma^{-2}e^{-c_3\sigma^\gamma}`$ is increasing on $`[\tau_1,\infty)`$ if τ<sub>1</sub> is large, because γ < 1; this gives the first estimate. For the second: on [τ,2τ], $`\sigma^\gamma-\tau^\gamma\ge\gamma(2\tau)^{\gamma-1}(\sigma-\tau)`$, so this part is $`\le\tau^{-2}e^{-c_3\tau^\gamma}\int_0^\infty(1+r)^{k_0+1}e^{-c\tau^{\gamma-1}r}dr\le C\tau^{-2+(1-\gamma)(k_0+2)}e^{-c_3\tau^\gamma}\le C\tau^{-1}e^{-c_3\tau^\gamma}`$. On [2τ,∞), $`\sigma^\gamma-\tau^\gamma\ge(1-2^{-\gamma})\sigma^\gamma`$ and σ−τ ≤ σ, so this part is $`\le Ce^{-c_3\tau^\gamma}e^{-c\tau^\gamma}`$. ∎

Let $`\tau_0\ge\max(1/\delta_0,\tau_1,1)`$, let 𝒳 be the set of all $`w\in C([\tau_0,\infty);Y)`$ with $`[w]:=\sup_{\tau\ge\tau_0}e^{c_3\tau^\gamma}\|w(\tau)\|_Y\le1`$ (a complete metric space with the distance [w−w′]), and

```math
ℱ(w)(\tau)=\int_{\tau_0}^\tau e^{(\tau-\sigma)𝖠}P^s\,iF(\sigma,w(\sigma))\,d\sigma-\int_\tau^\infty e^{(\tau-\sigma)𝖠}P\,iF(\sigma,w(\sigma))\,d\sigma .
```

By (B.7), for $`w,w'\in𝒳`$, $`\|F(\sigma,w)\|_Y\le C\sigma^{-2}e^{-c_3\sigma^\gamma}`$ and $`\|F(\sigma,w)-F(\sigma,w')\|_Y\le C\sigma^{-2}e^{-c_3\sigma^\gamma}[w-w']`$. With (B.11) and Lemma B.4 the integrals converge in Y, $`[ℱ(w)]\le\frac C{\tau_0}`$ and $`[ℱ(w)-ℱ(w')]\le\frac C{\tau_0}[w-w']`$, where C does not depend on τ<sub>0</sub>. ℱ(w) is continuous with values in Y: write the two integrals as $`\int_0^{\tau-\tau_0}e^{r𝖠}P^s\,iF(\tau-r,w(\tau-r))dr`$ and $`\int_0^\infty e^{-r𝖠}P\,iF(\tau+r,w(\tau+r))dr`$; $`\sigma\mapsto F(\sigma,w(\sigma))\in Y`$ is continuous, $`e^{\sigma𝖠}`$ is a C<sup>0</sup> group on Y, and by (B.11) the norm of the second integrand is $`\le C(1+r)^{k_0+1}e^{-c_3r^\gamma}`$; so dominated convergence applies. Hence for large τ<sub>0</sub> ℱ is a contraction of 𝒳, and it has a fixed point w.

*w solves (B.6).* For $`\tau_0\le\tau'\le\tau`$ apply $`e^{(\tau-\tau')𝖠}`$ to $`w(\tau')=ℱ(w)(\tau')`$ and subtract: since $`P^s+P=1`$, $`w(\tau)=e^{(\tau-\tau')𝖠}w(\tau')+\int_{\tau'}^\tau e^{(\tau-\sigma)𝖠}iF(\sigma,w(\sigma))d\sigma`$. As $`w(\tau_0)\in H^3=D(𝖠)`$ and $`F(\cdot,w(\cdot))\in C([\tau_0,\infty);H^3)`$, $`w\in C^1([\tau_0,\infty);H^1)\cap C([\tau_0,\infty);H^3)`$ satisfies (B.6) in H<sup>1</sup>. So $`v=e^{i\tau}(W+w+\tilde\zeta)\in C([\tau_0,\infty);Y)`$ solves $`i\partial_\tau v+\Delta v+|v|^2v=0`$, and u, given by (B.4), solves (NLS) on [−δ,0), $`\delta=1/\tau_0`$, in the sense of distributions; as u is continuous with values in H<sup>1</sup> (see below), it is a solution in the usual H<sup>1</sup> sense. Since dilations and multiplications by $`e^{ic|x|^2}`$ are strongly continuous on Σ ⊃ Y with respect to their parameters, $`u\in C([-\delta,0);\Sigma)`$.

### B.5 Conclusion

The difference $`r=u-u_W-z`$ is $`r(t,x)=\tau e^{i\tau}w(\tau,\tau x)e^{-i\tau|x|^2/4}`$, $`\tau=1/|t|`$. So $`\|r(t)\|=\|w(\tau)\|\to0`$ and $`\|\nabla r(t)\|\le\tau\|\nabla w(\tau)\|+\frac12\||y|w(\tau)\|\le C\tau e^{-c_3\tau^\gamma}\to0`$ as t ↑ 0. Since $`z(t)\to z^*`$ in H<sup>1</sup>, $`u(t)-u_W(t)\to z^*`$ in H<sup>1</sup>. By Lemma 1.1 $`\|\nabla u(t)\|\to\infty`$.

Let φ be bounded and continuous. By Lemma 1.1 $`\int\varphi|u_W|^2\to\varphi(0)M(W)`$, and $`\int\varphi|z|^2\to\int\varphi|z^*|^2`$. The mixed term tends to 0:

```math
\int|u_W||z|\,dx\le\|u_W\|\,\|z(t)\|_{L^2(|x|< r_0)}+\|u_W(t)\|_{L^2(|x|>r_0)}\|z(t)\|\to0,
```

because $`z(t)\to z^*`$ in L<sup>2</sup>, z<sup>\*</sup> = 0 for $`|x|<r_0`$, and $`\|u_W(t)\|_{L^2(|x|>r_0)}=\|W\|_{L^2(|y|>r_0\tau)}`$. The terms which contain r are bounded by $`C\|r(t)\|\to0`$. So $`\int\varphi|u(t)|^2\to\varphi(0)M(W)+\int\varphi|z^*|^2`$. This completes the proof of Theorem 11. ∎

**Remark B.5.** (i) Different z<sup>\*</sup> give different solutions u, because z<sup>\*</sup> is the limit of u−u<sub>W</sub>; so the family of solutions is infinite-dimensional. We do not claim that u is determined by z<sup>\*</sup>, and we say nothing about other data near u(−δ). (ii) By Theorem 2 and Corollary 4 of the main text there are bound states $`W=e^{im\theta}R_m(r)`$ in ℝ<sup>2</sup> with $`M(W)\notin\|Q\|^2ℤ`$. So such masses are concentrated also by solutions with a non-trivial regular part. (iii) In Lemma B.1 and in B.2 we use that the nonlinearity is a polynomial in u, ū, and this is true only for d = 1, 2. For d = 1 the only bound states are $`e^{i\alpha}Q(\cdot-x_0)`$ ([Caz], Theorem 8.1.6), and this case is covered by [BW].

---

## 4. List of changes against version 2 of the main text

No statement of Theorem 9, Corollary 10 or Theorem 11 was weakened, and no error was found which concerns them. All changes complete the proofs, make them independent of other texts, or correct remarks.

### 4.1 General

| No. | Version 2 | This text |
|---|---|---|
| 1 | Notation, Proposition 2.1, Lemma 5.1 and Section 5 of the main text are used. | Section 1 contains all definitions and known facts. Proposition 2.1 is now Lemma 1.1; the identity $`ℰ(W)=\frac12M(W)`$ is (1.2). |
| 2 | The masses are "concentrated masses ℳ<sub>d</sub>" as defined in Section 1.1 of the main text. | The same definition is repeated in 1.1. |

### 4.2 Appendix A (Theorem 9, Corollary 10)

| No. | Version 2 | This text |
|---|---|---|
| A1 | Theorem 9: U is "the positive radial solution"; j large "depending on $`a_1,a_2`$". | $`U\in H^1(ℝ^{d-2})`$; j large depending on $`d,a_1,a_2`$; c′ depends only on d, with the formula (A.18). |
| A2 | The proofs of the claims in A.2, A.4 (error terms), A.5, A.6, A.7, A.8 refer to the proofs of Lemmas 5.1, 5.3–5.8 and Sections 5.9, 5.10 for one parameter. | All these proofs are written out for two parameters: Lemmas A.1–A.8, Sections A.8 and A.9. |
| A3 | $`\tau\in𝖪=[1,2]^2`$; φ<sub>τ</sub> is continuous on 𝖪 and C<sup>1</sup> in the interior. | All estimates are proved for τ in the larger square $`𝖪_1=[0.9,2.1]^2`$; so φ<sub>τ</sub> is C<sup>1</sup> in a neighbourhood of 𝖪. The inner region is now $`\lvert x_i\rvert\le m_i/8`$ (before m<sub>i</sub>/4), so that the cut-off is 1 there for all $`\tau\in𝖪_1`$. |
| A4 | The principle of symmetric criticality is used for the generators of a group. | The compact group is described, and the averaging argument is written out (Lemma A.1(b)). |
| A5 | (5.4) with $`\sigma=\min(1,\frac4d)`$. | $`\sigma=\frac4d`$, because p ≤ 2 for d ≥ 4; the inequality is proved in one line, (A.7). |
| A6 | Equations (A.2)–(A.9). | New numbers: (A.2)→(A.3), (A.3)→(A.4), (A.4)→(A.8), (A.5)→(A.9), (A.6)→(A.10), (A.11), (A.7)→(A.13), (A.8)→(A.15), (A.9)→(A.16). |
| A7 | Remark A.1 says that "the same proof works for k ≤ d/2 angular momenta" and states a formula for the mass, without details; it also gives numerical values for d = 4. | Both removed. For k ≥ 3 the proof of the Sobolev inequality does not carry over without a change; Remark A.9 says only what is expected. |
| A8 | A.3 states the Gagliardo–Nirenberg inequality with an undefined l. The last line of the proof of (A.5) has a factor $`\tau_i^{-1}`$ too much. A.2 speaks of "the rotations of z". | Corrected: (A.6) is stated for three explicit domains; proof of (A.9); $`O\in O(d-4)`$, which for d = 5 contains the reflection z ↦ −z. |
| A9 | Corollary 10, c/q irrational: equidistribution is applied to an interval and the term o(1) is then ignored. A.6 does not say why the minimum point τ<sub>m</sub> exists. | The smaller interval (η/2) and the continuity of s on 𝖪 are mentioned. |

### 4.3 Appendix B (Theorem 11)

| No. | Version 2 | This text |
|---|---|---|
| B1 | "For every s > 1 this is an infinite-dimensional vector space". | Examples are added. |
| B2 | Lemma B.1 uses the time derivatives $`\partial_t^jz\in A_{\rho-\sigma}`$ without a proof that they exist. | Step 0 of the proof (new). |
| B3 | – | $`\tilde\zeta\in C([1/\delta_0,\infty);𝒮)`$, and the consequence that $`F(\cdot,w(\cdot))\in C(I;Y)`$ (new; needed for the integrals in B.4). |
| B4 | The exponential trichotomy is quoted from [LZ], Theorem 2.2. | It is Proposition B.2, with a direct and complete proof for the operator at hand. [LZ] is cited as the general theorem and is not needed any more. |
| B5 | λ > 0 from [LZ]. | λ is any number smaller than $`\min\lvert\,\mathrm{Re}\,\mu\rvert`$ (the minimum over the eigenvalues outside iℝ); so Jordan blocks do no harm. |
| B6 | Proof of Lemma B.2: E<sup>s</sup> is spanned by one chain with one μ. | It is spanned by finitely many chains, and μ depends on the chain. |
| B7 | – | $`e^{\sigma𝖠}`$ is a C<sup>0</sup> group on Y (new; one line in B.3). |
| B8 | – | ℱ(w) is continuous with values in Y; the mild solution w is a classical solution (new; B.4). |
| B9 | The weak limit is computed without the terms which contain $`r=u-u_W-z`$. | They are estimated (B.5). |
| B10 | Remark B.4(iii): for d ≥ 3 "Lemma B.1 fails". | We only say that our proof uses the polynomial nonlinearity. It is not proved that the statement is false for d ≥ 3. |
| B11 | Remark B.4(ii) mentions the states of Theorems 2 and 3 of the main text, and radial solutions. | Shorter; only a cross-reference to the main text, which is not used in any proof. The remark on radial solutions was removed. |
| B12 | (B.5) with $`\exp(-c_1\tau^\gamma)`$. | $`\exp(-2c_1\tau^\gamma)`$, as it follows from (B.2). |
| B13 | Lemmas B.2, B.3; equation (B.8). | Now Lemmas B.3, B.4; equation (B.11). |
| B14 | The convention for the Fourier transform in the definition of \|f\|<sub>ρ</sub> is not given. | $`\hat f(\xi)=\int f(x)e^{-ix\cdot\xi}dx`$; with it the constants in $`\lvert fg\rvert_\rho\le\lvert f\rvert_\rho\lvert g\rvert_\rho`$ and $`\lVert f\rVert_\infty\le\lvert f\rvert_\rho`$ are 1. |
| B15 | The number s<sub>W</sub> is not computed. | A lower bound is stated in 5.3. |

---

## 5. What is new, what is known, and what is not proved

### 5.1 Known facts

* That (1.1) is a solution for every bound state W, and that excited states concentrate larger masses, is well known ([Caz], Remark 6.7.3). Merle and Raphaël ([MR], p. 7 of the preprint) write: "The set ℳ of admissible focused mass m<sub>i</sub> for N ≥ 2 is known to contain the unbounded set of the L<sup>2</sup> masses of excited bound states Q<sub>i</sub> solutions to (4), see for example [9]. These are the only known examples." ([9] is Merle's paper of 1990 on solutions with k blow-up points, here [Mer].)
* Blow-up around bound states at several given points, *without* residual, is due to Merle ([Mer], Theorem, p. 225): for given points $`x_1,\dots,x_k`$ and radially symmetric solutions $`Q_1,\dots,Q_k`$ of (BS) there is a solution which blows up exactly at these points, with mass $`\|Q_i\|^2`$ at x<sub>i</sub> and no mass elsewhere. Remark 2 there says: "We only need that the functions Q<sub>i</sub> are solutions of Eq. (5) and decrease exponentially at infinity" (Eq. (5) is (BS)). Côte and Le Coz ([CLC], Theorem 1) construct multi-solitons on arbitrary bound states with large relative speeds, for all H<sup>1</sup>-subcritical powers. Neither theorem makes a spectral assumption: the scales ω<sub>i</sub> in [Mer] and the relative speeds in [CLC] are large, and the interaction decays exponentially in $`1/(T-t)`$ and in t, respectively. New in Theorem 11 is the residual z<sup>\*</sup>; by (B.2) we only know that its interaction with u<sub>W</sub> is $`O(\exp(-c|t|^{-\gamma}))`$ with γ < 1.
* Bound states with several angular momenta, $`e^{i(m_1\theta_1+\dots+m_k\theta_k)}\phi(r_1,\dots,r_k,x_n)`$, go back to P.-L. Lions (1986). We have not seen this paper; according to [CGNT], p. 31, he "proves the existence of energy minimizing solutions in each such class". So the existence of the states in Theorem 9 is not claimed to be new. The method (Lyapunov–Schmidt reduction for states which concentrate on a set of higher dimension) is standard; compare [AMN] and [BDV], p. 2.
* For one angular momentum the concentration on a circle is known. For (BS) with d = 2 see Pego and Warchall ([PW], Appendix A.1; formal analysis), Mizumachi ([Miz], Theorem 1; proof, the circle is $`r=\sqrt2\,m`$) and Fibich and Gavish ([FG], p. 2; formally the mass is $`\approx8\sqrt3\,\pi m`$). For semiclassical equations with a potential see Benci and D'Aprile [BD] in ℝ<sup>2</sup> and D'Aprile [D] in ℝ<sup>3</sup>. We did not find such a result for two angular momenta.
* Theorem 11 for W = Q is weaker than the theorem of Bourgain and Wang ([BW], Theorem 1 and Theorem 1'), which allows all smooth z<sup>\*</sup> with fast decay at infinity that vanish at 0 of sufficiently high (finite) order. For d = 1 and the ground state see also Krieger and Schlag ([KS], Theorem 1.3). For solutions with several blow-up points and a residual see [RSZ1], Theorem 1.4 (again only for the ground state).
* For the vortex state $`W=Q^{(1)}=e^{i\theta}R_1(r)`$ of the cubic equation in ℝ<sup>2</sup>, blow-up with a residual is known in *another* regime: Simpson and Zwiers ([SZ], Theorem 1.1, with a numerically assisted proof of the "Spectral Property" for m = 1) construct solutions of spin 1 which blow up at the log–log rate, with $`u(t)-\lambda(t)^{-1}Q^{(1)}(x/\lambda(t))e^{-i\gamma(t)}\to u^*`$ in L<sup>2</sup>. Their data have a mass larger than $`M(Q^{(1)})`$, so u<sup>\*</sup> ≠ 0 and $`M(Q^{(1)})`$ is concentrated.
* For other equations: Kim and Kwon ([KK1], Theorem 1.1) construct solutions of Bourgain–Wang type with a vortex as profile for the self-dual Chern–Simons–Schrödinger equation. Tsai and Yau ([TY], Theorem 1.1) construct solutions of a cubic equation with a potential in ℝ<sup>3</sup> which converge to a small excited state plus a prescribed radiation; the linearised flow may be exponentially unstable.
* Proposition B.2 is a special case of [LZ], Theorem 2.2. This theorem was applied to nodal standing waves by H. Zhang ([HZ], Lemma 10.9; stability questions, no blow-up). The use of maximal non-positive invariant subspaces goes back to Pontryagin.

### 5.2 What we did not find in the literature

In a search of open sources on 30 December 2026 we did not find: the expansion (A.1); any statement on the density of concentrated masses modulo ‖Q‖<sup>2</sup> (Corollary 10); solutions of (NLS) which blow up at the conformal rate 1/|t| with an excited state as profile and with a non-zero residual (Theorem 11 for W not of the form $`e^{i\alpha}Q(\cdot-x_0)`$). This is not a proof that such statements do not exist. In particular we do not claim that Theorem 11 gives the first solutions which concentrate a mass different from ‖Q‖<sup>2</sup> and leave a residual; see [SZ] above.

### 5.3 What is not proved

* Corollary 10 is a statement modulo q. It is not proved that ℳ<sub>d</sub> is dense in some interval of (0,∞), or that it contains an interval.
* For d = 2, 3 we have nothing like Corollary 10.
* Theorem 11 is proved only for d = 2 and only for z<sup>\*</sup> which vanish near 0 and belong to a small Gevrey class. The proof gives $`s_W\ge1+\frac1{4𝗇+6}`$, where 𝗇 is the number of negative eigenvalues of ℒ (a real-linear operator, counted with multiplicity); this value is not optimal. δ is not computed. Uniqueness of u for given z<sup>\*</sup>, the structure of the set of these solutions, and their stability are not studied. It is not claimed that u(t) is a Schwartz function.
* Nothing is said about the converse question, whether every concentrated mass is a finite sum of masses of bound states.

---

## References

"Read" means: the cited statement was read in the version named here.

* [BW] J. Bourgain, W. Wang, *Construction of blowup solutions for the nonlinear Schrödinger equation with critical nonlinearity*, Ann. Scuola Norm. Sup. Pisa Cl. Sci. (4) 25 (1997), 197–215. Read (numdam).
* [Caz] T. Cazenave, *Semilinear Schrödinger equations*, Courant Lecture Notes 10; author's version, PDF of 28 Dec 2024. Read: Remark 6.7.3, Theorems 8.1.1 and 8.1.6.
* [CGNT] S.-M. Chang, S. Gustafson, K. Nakanishi, T.-P. Tsai, *Spectra of linearized operators for NLS solitary waves*, arXiv:math/0611483v1 (15 Nov 2006); SIAM J. Math. Anal. 39 (2007/08), 1070–1111. Read in the arXiv version: Section 1, Lemma 2.1, p. 31.
* [AMN] A. Ambrosetti, A. Malchiodi, W.-M. Ni, *Solutions, concentrating on spheres, to symmetric singularly perturbed problems*, C. R. Acad. Sci. Paris, Ser. I 335 (2002), 145–150. Read (numdam).
* [BD] V. Benci, T. D'Aprile, *The semiclassical limit of the nonlinear Schrödinger equation in a radial potential*, J. Differential Equations 184 (2002), 109–138. The paper is not openly accessible; only reviews were read (Zbl 1060.35129, MR1929149).
* [BDV] D. Bonheure, J. Di Cosmo, J. Van Schaftingen, *Nonlinear Schrödinger equation with unbounded or vanishing potentials: solutions concentrating on lower dimensional spheres*, arXiv:1009.2600v1 (14 Sep 2010); J. Differential Equations 252 (2012), 941–968. Read in the arXiv version: introduction.
* [CLC] R. Côte, S. Le Coz, *High-speed excited multi-solitons in nonlinear Schrödinger equations*, arXiv:1007.3034v2 (24 Feb 2011); J. Math. Pures Appl. 96 (2011), 135–166. Read in the arXiv version: introduction, Theorem 1.
* [D] T. D'Aprile, *On a class of solutions with non-vanishing angular momentum for nonlinear Schrödinger equations*, Differential Integral Equations 16 (2003), 349–384. Only the introduction was read.
* [FG] G. Fibich, N. Gavish, *Critical power of collapsing vortices*, arXiv:0803.2933v1 (20 Mar 2008); Phys. Rev. A 77 (2008), 045803. Read in the arXiv version.
* [KS] J. Krieger, W. Schlag, *Non-generic blow-up solutions for the critical focusing NLS in 1-D*, J. Eur. Math. Soc. 11 (2009), 1–125; arXiv:math/0508576v1 (29 Aug 2005). Read in the journal version: Section 1.
* [Mer] F. Merle, *Construction of solutions with exactly k blow-up points for the Schrödinger equation with critical nonlinearity*, Comm. Math. Phys. 129 (1990), 223–240. Read as text of the Project Euclid PDF returned by a search tool.
* [Miz] T. Mizumachi, *Instability of vortex solitons for 2D focusing NLS*, arXiv:math/0605032v1 (1 May 2006); Adv. Differential Equations 12 (2007), 241–264. Read in the arXiv version: introduction, Theorem 1.
* [PW] R. L. Pego, H. A. Warchall, *Spectrally stable encapsulated vortices for nonlinear Schrödinger equations*, arXiv:nlin/0108009v2 (19 Jan 2002); J. Nonlinear Sci. 12 (2002), 347–394. Read in the arXiv version: Appendix A.
* [HZ] H. Zhang, *Least energy normalized nodal standing waves and orbital instability for fractional Schrödinger systems with critical Hartree interactions*, arXiv:2612.06055v2 (24 Dec 2026). Read: Lemma 10.9; the proofs were not checked.
* [KK1] K. Kim, S. Kwon, *On pseudoconformal blow-up solutions to the self-dual Chern–Simons–Schrödinger equation: existence, uniqueness, and instability*, arXiv:1909.01055v4 (30 Jul 2023). Read: Theorem 1.1.
* [LZ] Z. Lin, C. Zeng, *Instability, index theorem, and exponential trichotomy for linear Hamiltonian PDEs*, arXiv:1703.04016v4 (28 June 2021); Mem. Amer. Math. Soc. 275 (2022), no. 1347. Read in the arXiv version: Sections 2.1–2.3.
* [MR] F. Merle, P. Raphaël, *Profiles and quantization of the blow up mass for critical nonlinear Schrödinger equation*, Comm. Math. Phys. 253 (2005), 675–704. Read: the authors' preprint (33 pp., PDF of 7 Oct 2008); page numbers refer to it.
* [RSZ1] M. Röckner, Y. Su, D. Zhang, *Multi-bubble Bourgain–Wang solutions to nonlinear Schrödinger equations*, arXiv:2110.04107v1 (8 Oct 2021); Trans. Amer. Math. Soc. 377 (2024), 517–588. Read in the arXiv version: Theorem 1.4.
* [SZ] G. Simpson, I. Zwiers, *Vortex collapse for the L²-critical nonlinear Schrödinger equation*, arXiv:1010.5864v1 (28 Oct 2010); J. Math. Phys. 52 (2011), 083503. Read in the arXiv version: Section 1.
* [TY] T.-P. Tsai, H.-T. Yau, *Stable directions for excited states of nonlinear Schrödinger equations*, arXiv:math-ph/0110037v2 (2 Jan 2002); Comm. Partial Differential Equations 27 (2002), 2363–2402. Read: Theorem 1.1.

Not accessible to us: P.-L. Lions, *Solutions complexes d'équations elliptiques semilinéaires dans ℝ<sup>N</sup>*, C. R. Acad. Sci. Paris 302 (1986), 673–676.
