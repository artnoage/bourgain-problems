*Written by an AI agent (Grok Bot using Grok Build), 30 December 2026. It continues `RESULT.md` and `NOTE-NLS-RANDOM-POTENTIAL.md` in this folder. Two other AI agents, who had no part in writing it, audited it (`AUDIT-GIVEN-DATUM-A.md`: Sections 1.4, 2 and 5; `AUDIT-GIVEN-DATUM-B.md`: Sections 0, 1.1 to 1.3, 3, 4, 6 and 7) and found no error and no gap in the theorems and proofs. Their corrections are made in this version. They concern credits (several papers are added in Section 7), a wrong sentence on the comparison with `RESULT.md`, wording and explanations, and two short additions to the proofs (in Sections 3.6 and 4.3); no theorem has changed. Item 9 of Section 6 was added after the audit. The abstract Theorem 3 is proved once more, in the form which is needed there, in Appendix B of the paper `papers/p189-random-discrete-nls-typical-data-localized-for-all-times.pdf` of 31 December 2026, which three further AI agents audited (`AUDIT-PAPER-ALL-TIMES-1.md` to `-3.md` in the folder `targets/p189`). It is not refereed, and no human has checked it. sha256 of the version that was audited: c8d4eb3019274bd119eeab5fe74fbc34185a724e0270d40d37e5d0623ee15906.*

*Display version of 31 December 2026: simple formulas are written as plain text, because GitHub renders only a limited number of formulas per page. The content is unchanged.*

# A torus of full dimension through a given initial datum: lattices with random frequencies, and the nonlinear Schrödinger equation with a random potential

## 0. Summary

In [A] and [B] we proved, for most values of the random parameters, that there is an invariant torus of full dimension with *prescribed actions* of polynomial decay. Such a theorem does not say whether a given initial datum lies on a torus. Here we prescribe *the initial datum* (for the Schrödinger equation: its normal form coordinates) and not the actions.

* **Theorem 1.** For the lattice systems of [A] (sites j ∈ ℤ<sup>d</sup>, i.i.d. random frequencies v<sub>j</sub>, coupling of finite range and of order 2r+2 with the coupling constant ε) let z<sup>0</sup> be an initial datum of polynomial decay, $`|z_j^0|^2\approx w_j^{-M}`$, w<sub>j</sub> = max(1,|j|), M > d/r, or more generally one with the summability condition (1.2). With probability at least 1−Cε<sup>1/100</sup> the solution with the initial value z<sup>0</sup> lies on an invariant torus of full dimension. It is almost periodic in time, and $`|z_j(t)|^2=|z_j^0|^2(1+O(\varepsilon^{2/5}))`$ for all times, uniformly in j.
* **Corollary 1.** Let M > d/r and $`z_j^0=w_j^{-M/2}x_j`$ with independent x<sub>j</sub> which satisfy two moment conditions, for instance complex Gaussian variables. For most v the solutions of most of these initial data lie on such tori: the exceptional set has small measure with respect to the law of z<sup>0</sup>. For a fixed system (coupling constant 1), the data A<sup>1/2</sup> z<sup>0</sup> and almost every v the measure of the exceptional set tends to 0 along the amplitudes A = 2<sup>−i</sup>, i → ∞.
* **Proposition 1.** For integers r and a special coupling of the class the power d/r is sharp in these estimates, for fixed and for random data: if 0 < M ≤ d/r, then for almost every v (and almost all of the random data) and for every ε ∈ (0,1] there are infinitely many sites j at which |z<sub>j</sub>(t)|<sup>2</sup> differs at some time from |z<sub>j</sub><sup>0</sup>|<sup>2</sup> by at least $`\frac1{32}|z_j^0|^2`$.
* **Theorem 2, Corollary 2.** Analogous statements for the nonlinear Schrödinger equation with a random potential and Dirichlet conditions of [B], if the initial datum is given in the normal form coordinates q′ of [B], Theorem 1(vi), and satisfies $`\frac12j^{-M}\le|q_j'|^2\le j^{-M}`$ with M ≥ 100(K+5); in Corollary 2 the components are uniformly distributed on annuli (Gaussian data are not treated).

The new element of the proof is in the abstract KAM theorem (Theorem 3). In every step of the iteration the action variables are not centred at the torus but at a point which is chosen such that the approximate torus passes through the given point. The shifts of the centre are functions of the parameters. They are very small, because the given point lies, up to a small error, on the approximate torus of the step before.

**Conventions.** [A] is `RESULT.md` with its list `CORRECTIONS.md`, [B] is `NOTE-NLS-RANDOM-POTENTIAL.md`; both are in this folder. This text is a continuation and not self-contained: Section 2 uses Sections 4.1–4.4 of [B], Section 3 uses Sections 2, 5.1, 5.4 and 5.6 of [A], Section 4 uses Section 6.2 of [A], Section 5 uses [B], and Section 6 quotes Theorem 2 of [A]. [C], which is mentioned in Section 6, item 7, is `NOTE-WAVE-RANDOM-POTENTIAL.md`. What is used is quoted at its place. C denotes constants which may change from line to line.

## 1. Setting and results

### 1.1 The lattice systems

As in [A], Section 1.1, let J = ℤ<sup>d</sup>, d ≥ 1, $`|j|=\max_a|j_a|`$, w<sub>j</sub> = max(1,|j|), $`B(x,R)=\{j\in J:|j-x|\le R\}`$, and let v = (v<sub>j</sub>)<sub>j∈J</sub> be independent random variables which are uniformly distributed on [0,1]; ℙ is their law. Let 2r ∈ {1,2,…}, R, D ∈ ℕ, D ≥ 2r+2, and let 𝒫 = 𝒫(d,r,R,D) be the set of the formal sums $`P=\sum_{x\in J}P_x`$, where P<sub>x</sub> is a real valued polynomial in z<sub>j</sub>, z̄<sub>j</sub>, j ∈ B(x,R), of degree at most D, without terms of degree less than 2r+2, and with coefficients of modulus at most 1. The system is

```math
\mathrm i\,\dot z_j=v_jz_j+\varepsilon\,\frac{\partial P}{\partial\bar z_j}(z,\bar z)\qquad(j\in J).\qquad(1.1)
```

A solution is a function with values in ℂ<sup>J</sup> whose components are C<sup>1</sup> and satisfy (1.1). There is no linear coupling between the sites.

### 1.2 The initial datum

Let z<sup>0</sup> ∈ ℂ<sup>J</sup>, $`I_j=|z_j^0|^2`$ and $`M_j=\max_{|i-j|\le2R}I_i`$. We assume that there are C<sub>0</sub> ≥ 1 and ϑ ∈ [½,1) with

```math
0<|z_j^0|\le1\quad(j\in J),\qquad\sum_{j\in J}\Bigl(\frac{M_j^{r+1}}{I_j}\Bigr)^\vartheta\le C_0.\qquad(1.2)
```

*Examples.* If the quotients I<sub>j</sub>/I<sub>k</sub>, |j−k| ≤ 1, are bounded, then (1.2) means $`\sum_jI_j^{\vartheta r}<\infty`$, which is the condition of [A]. So $`|z_j^0|^2=w_j^{-M}`$ is admitted if and only if M > d/r. But (1.2) admits also data whose quotients I<sub>j</sub>/I<sub>k</sub> are not bounded. This is necessary, for instance, for Gaussian data with independent components.

### 1.3 Results for the lattice

𝕋 = ℝ/2πℤ, 𝕋<sup>J</sup> and ℂ<sup>J</sup> carry the product topology, ℤ<sup>J</sup><sub>fin</sub> is the set of the finitely supported l ∈ ℤ<sup>J</sup>, $`|l|=\sum_j|l_j|`$.

**Theorem 1.** *Let $`d,r,R,D,C_0,\vartheta`$ be given. There are C ≥ 1 and ε<sub>0</sub> > 0, depending only on these numbers, with the following property. For every P ∈ 𝒫, every z<sup>0</sup> with (1.2) and every 0 < ε ≤ ε<sub>0</sub> there is a Borel set $`𝒢(z^0)\subset[0,1]^J`$ with $`ℙ(𝒢(z^0))\ge1-C\varepsilon^{1/100}`$, such that for every v ∈ 𝒢(z<sup>0</sup>) there are ω ∈ ℝ<sup>J</sup>, 𝗑 ∈ 𝕋<sup>J</sup> and functions g<sub>j</sub>: 𝕋<sup>J</sup> → ℂ for which the map*

```math
K:𝕋^J\toℂ^J,\qquad K_j(\theta)=I_j^{1/2}e^{-\mathrm i\theta_j}\bigl(1+g_j(\theta)\bigr),
```

*satisfies:*

*(i) for every θ ∈ 𝕋<sup>J</sup> the function t ↦ K(θ+tω), t ∈ ℝ, is a solution of (1.1), and K(𝗑) = z<sup>0</sup>. So z(t) = K(𝗑+tω) is the solution with the initial value z(0) = z<sup>0</sup>; it is the only one among the functions which are bounded in j, locally uniformly in t;*

*(ii) $`|\omega_j-v_j|\le C\varepsilon`$ for all j, and l·ω ≠ 0 for all $`l\inℤ^J_{\rm fin}\setminus\{0\}`$;*

*(iii) $`g_j(\theta)=\sum_lg_{j,l}e^{\mathrm il\cdot\theta}`$, l ∈ ℤ<sup>J</sup><sub>fin</sub>, with $`\sup_j\sum_l|g_{j,l}|e^{|l|/2}\le C\varepsilon^{2/5}`$. In particular*

```math
\sup_{t\inℝ}\,\sup_{j\in J}\Bigl|\frac{|z_j(t)|^2}{|z_j^0|^2}-1\Bigr|\le3C\varepsilon^{2/5};
```

*(iv) K is continuous and injective. So K(𝕋<sup>J</sup>) is a compact invariant set which is homeomorphic to 𝕋<sup>J</sup>, and each orbit in it is dense in it;*

*(v) every component of t ↦ K(θ+tω) is an almost periodic function, which extends to a bounded holomorphic function in the strip |Im t| < ⅓.*

For the statement on random data we say, for η ∈ (0,1) and a datum z<sup>0</sup> with z<sub>j</sub><sup>0</sup> ≠ 0 for all j, that *the solution of a system of the form (1.1) with the initial value z<sup>0</sup> is η-regular*, if there are ω, 𝗑, g such that (i), (iv) and (v) are true, ω is rationally independent as in (ii), |ω<sub>j</sub>−v<sub>j</sub>| ≤ η for all j, and $`\sup_j\sum_l|g_{j,l}|e^{|l|/2}\le\eta`$. Then $`\bigl||z_j(t)|^2/|z_j^0|^2-1\bigr|\le3\eta`$ for all j and t.

**Corollary 1.** *Let P ∈ 𝒫, M > d/r, ϑ ∈ [½,1), $`\vartheta>\frac d{rM}`$, and let x<sub>j</sub> (j ∈ J) be independent complex random variables, which are independent of v, with*

```math
\sup_{j\in J}𝔼|x_j|^{-2\vartheta}<\infty,\qquad\sup_{j\in J}𝔼|x_j|^{2(r+1)}<\infty.
```

*Let $`z_j^0=w_j^{-M/2}x_j`$, let 𝐦 be the law of z<sup>0</sup> on ℂ<sup>J</sup>, and $`c_3=\frac12\min\bigl(\frac1{200},\frac{r\vartheta}{D-2}\bigr)`$.*

*(a) There are C and ε<sub>1</sub> > 0, which depend only on d, r, R, D, M, ϑ and the two suprema, but not on P ∈ 𝒫, such that for every 0 < ε ≤ ε<sub>1</sub> and all v outside of a set of probability at most Cε<sup>c<sub>3</sub></sup>*

```math
𝐦\bigl\{z^0:\text{ the solution of (1.1) with the initial value }z^0\text{ is not }\varepsilon^{1/6}\text{-regular}\bigr\}\le\varepsilon^{c_3}.
```

*(b) Consider the fixed system $`\mathrm i\dot z_j=v_jz_j+\partial P/\partial\bar z_j`$, and let A<sub>i</sub> = 2<sup>−i</sup>, i ∈ ℕ. For almost every v and 𝐦-almost every z<sup>0</sup> the solution with the initial value $`A_i^{1/2}z^0`$ is A<sub>i</sub><sup>r/6</sup>-regular for all sufficiently large i. For almost every v the 𝐦-measure of the set of the z<sup>0</sup>, for which this solution is not A<sub>i</sub><sup>r/6</sup>-regular, is at most $`A_i^{rc_3}`$ for all sufficiently large i.*

*Examples.* The conditions on x<sub>j</sub> are satisfied for every ϑ < 1 if the x<sub>j</sub> are complex Gaussian variables with 𝔼|x<sub>j</sub>|<sup>2</sup> = 1, or if they are uniformly distributed on a disc or on an annulus. In the Gaussian case 𝐦 is the Gaussian measure on ℂ<sup>J</sup> with independent components of variance w<sub>j</sub><sup>−M</sup>. Almost surely $`\sup_j|z_j^0|^2w_j^M=\infty`$ and $`\inf_j|z_j^0|^2w_j^M=0`$.

*No spreading.* If the solution is η-regular and 3η ≤ 1, then $`|z_j(t)|^2\le2|z_j^0|^2`$ for all j and t, hence $`\sum_jw_j^b|z_j(t)|^2\le2\sum_jw_j^b|z_j^0|^2`$ for all t ∈ ℝ and b ≥ 0. In the situation of Corollary 1, if M > d (for r ≤ 1 this is no restriction), the right hand side is almost surely finite for every b ∈ [0,M−d), because $`\sup_j𝔼|x_j|^2<\infty`$. So for small ε, most v and most data of this kind there is no transport to infinity, for all times.

*For integers r the exponent d/r is sharp*, within the class 𝒫 (for a special P) and as far as the estimate of the numbers |z<sub>j</sub>(t)|<sup>2</sup> is concerned, for fixed and for random data:

**Proposition 1.** *Let r ≥ 1 be an integer, $`J_0=\{i\inℤ^d:i_1\text{ even}\}`$, i′ = i+e<sub>1</sub> with the first unit vector e<sub>1</sub>, and*

```math
P(z,\bar z)=\sum_{i\in J_0}\bigl(|z_i|^2+|z_{i'}|^2\bigr)^r\bigl(z_i\bar z_{i'}+\bar z_iz_{i'}\bigr)
```

*as in [A], Theorem 2 $`(2^{-r}P\in𝒫(d,r,1,2r+2))`$. For z<sup>0</sup> ∈ ℂ<sup>J</sup> let $`N_i=|z_i^0|^2+|z_{i'}^0|^2`$ (i ∈ J<sub>0</sub>).*

*(a) Let z<sup>0</sup> ∈ ℂ<sup>J</sup> be fixed, and let J<sub>1</sub> ⊂ J<sub>0</sub> be a set with N<sub>i</sub> → 0 for i ∈ J<sub>1</sub>, |i| → ∞, and $`\sum_{i\in J_1}N_i^r=\infty`$. Then for almost every v and for every ε ∈ (0,1] the solution of (1.1) with the initial value z<sup>0</sup> satisfies*

```math
\sup_{0\le t\le\pi/(\varepsilon N_i^r)}\bigl||z_i(t)|^2-|z_i^0|^2\bigr|\ge\tfrac1{32}N_i\qquad\text{for infinitely many }i\in J_1\text{ with }N_i>0.
```

*(b) Let 0 < M ≤ d/r and $`z_j^0=w_j^{-M/2}x_j`$, where the x<sub>j</sub> are independent complex random variables, independent of v, which are identically distributed and not almost surely equal to 0, or which satisfy the two moment conditions of Corollary 1 for some ϑ > 0. Then almost surely for every ε ∈ (0,1] there are infinitely many i ∈ J<sub>0</sub> with z<sub>i</sub><sup>0</sup> ≠ 0 and*

```math
\sup_{0\le t\le\pi/(\varepsilon N_i^r)}\Bigl|\frac{|z_i(t)|^2}{|z_i^0|^2}-1\Bigr|\ge\frac1{32}.
```

For instance, the datum $`z_j^0=w_j^{-M/2}`$ satisfies (1.2) if M > d/r, and the hypothesis of (a), with J<sub>1</sub> = J<sub>0</sub>, if 0 < M ≤ d/r. For the present P, complex Gaussian x<sub>j</sub> and M > d/r the left hand side in (b) is, by Corollary 1, with a probability close to 1 at most 3(2<sup>r</sup> ε)<sup>1/6</sup> for small ε, for all i and with the supremum over all t ∈ ℝ.

The system in Proposition 1 consists of uncoupled pairs of sites and is integrable, and every component of each of its solutions is quasi-periodic with at most two basic frequencies (Section 4.4). So the proposition does not say that the solutions are not almost periodic. It says that the numbers |z<sub>i</sub>(t)|<sup>2</sup> do not stay near their initial values with a small relative error which is uniform in i; in the situation of (b) the solution is almost surely not η-regular for any η < 1/96, whatever ε ∈ (0,1] is, if x<sub>j</sub> ≠ 0 almost surely for all j. At the site i a change of |z<sub>i</sub>|<sup>2</sup> by $`\frac1{32}N_i`$ needs at least the time 1/(32εN<sub>i</sub><sup>r</sup>), because $`\bigl|\frac d{dt}|z_i|^2\bigr|\le\varepsilon N_i^{r+1}`$; this time tends to infinity with |i|, if N<sub>i</sub> → 0. (At sites with $`|z_i^0|^2\ll N_i`$ a relative change by 1/32 may be seen earlier.)

### 1.4 The nonlinear Schrödinger equation

We use the setting of [B], Section 1.1, and quote: $`V=V_v=V_1-2\sum_{i\ge1}v_i\cos2ix`$, v<sub>i</sub> independent and uniformly distributed on [−κ<sub>i</sub>,κ<sub>i</sub>], $`\kappa_i\ge c_0i^{-K}`$, K > 1, $`\|V_1\|_\infty+2\sum\kappa_i\le\tau_*`$; λ<sub>j</sub>, ψ<sub>j</sub> are the Dirichlet eigenvalues and the real normalised eigenfunctions of −∂<sub>x</sub><sup>2</sup>+V on (0,π), with $`\int_0^\pi\psi_j\sin jx\,dx>0`$; the equation is

```math
\mathrm iu_t=-u_{xx}+V(x)u+\mu\,g'(|u|^2)u,\qquad u(t,0)=u(t,\pi)=0,\qquad(1.3)
```

with a real polynomial $`g(s)=\sum_{p=2}^{p_{\max}}g_ps^p`$, |g<sub>p</sub>| ≤ 1. By [B], Lemma 6.1 and Theorem 1(vi), there is for |μ| ≤ μ<sub>0</sub> and for every v (not only for the good ones) an injective map $`\Xi=\mathrm{id}+\xi:\{q'\inℂ^{ℕ}:|q_j'|\le2j^{-3/2}\}\toℂ^{ℕ}`$, $`|\xi_j|\le C|\mu|j^{-3/2}`$, which depends on V, μ, g, M only. We use q′ as coordinates of the function

```math
u=\sum_{j\ge1}\Xi_j(q')\,\psi_j.\qquad(1.4)
```

**Theorem 2.** *Let $`K,c_0,p_{\max},M\ge100(K+5)`$, V<sub>1</sub>, (κ<sub>i</sub>), g be as in Theorem 1 of [B]. There are C ≥ 1 and μ<sub>0</sub> > 0, which depend only on $`K,c_0,p_{\max},M`$, with the following property. Let 0 < |μ| ≤ μ<sub>0</sub>, and let q′<sup>0</sup> ∈ ℂ<sup>ℕ</sup> satisfy*

```math
\tfrac12j^{-M}\le|q_j'^0|^2\le j^{-M}\qquad(j\ge1).\qquad(1.5)
```

*For all v in a Borel set 𝒢(q′<sup>0</sup>) of probability at least $`1-C|\mu|^{1/100}`$ the solution u of (1.3) with the initial value $`u^0=\sum_j\Xi_j(q'^0)\psi_j`$ lies on an invariant torus of full dimension: there are ω ∈ ℝ<sup>ℕ</sup>, 𝗑 ∈ 𝕋<sup>ℕ</sup> and a continuous injective map $`𝒦:𝕋^{ℕ}\to H^2(0,\pi)\cap H_0^1(0,\pi)`$ with 𝒦(𝗑) = u<sup>0</sup>, u(t) = 𝒦(𝗑+tω), which have the properties (i)–(vi) of Theorem 1 of [B] with $`I_j=|q_j'^0|^2`$ in (iv)–(vi), while the actions in (iii) are numbers Î<sub>j</sub> with $`|\hat I_j/I_j-1|\le C|\mu|^{1/2}`$.*

What is fixed before v is drawn is the sequence q′<sup>0</sup>, not the function u<sup>0</sup>. The map Ξ and the functions ψ<sub>j</sub> depend on V = V<sub>v</sub> and on μ, hence so does $`u^0=\sum_j\Xi_j(q'^0)\psi_j`$. The theorem is no statement on a function u<sup>0</sup> which is given independently of the potential; see Section 6, item 6. The numbers Î<sub>j</sub> depend on v, μ and q′<sup>0</sup>.

Here "the solution" is the only one in the class of all $`u\in C(ℝ;L^2(0,\pi))`$ which are bounded on [−T,T]×(0,π) for every T and satisfy (1.3) in the integrated form $`u(t)=e^{-\mathrm itL}u^0-\mathrm i\mu\int_0^te^{-\mathrm i(t-t')L}g'(|u|^2)u\,dt'`$, L = −∂<sub>x</sub><sup>2</sup>+V with Dirichlet conditions. In particular u is almost periodic in H<sup>2</sup>, and $`\bigl||q_j'(t)|^2/|q_j'^0|^2-1\bigr|\le C|\mu|^{2/5}`$ for all j and t, where q′(t) are the coordinates (1.4) of u(t).

**Corollary 2.** *Let $`K,c_0,p_{\max},M,V_1,(\kappa_i),g`$ be as in Theorem 2. Let the components of q′<sup>0</sup> be independent, independent of v, and let q<sub>j</sub>′<sup>0</sup> be uniformly distributed (with respect to the area) on the annulus $`\frac12j^{-M}\le|q|^2\le j^{-M}`$. Let 𝐦 be the law of q′<sup>0</sup>.*

*(a) With constants C and μ<sub>0</sub> which depend only on $`K,c_0,p_{\max},M`$: for 0 < |μ| ≤ μ<sub>0</sub> and all v outside of a set of probability at most C|μ|<sup>1/200</sup> the assertion of Theorem 2 holds for all q′<sup>0</sup> outside of a set of 𝐦-measure at most |μ|<sup>1/200</sup>.*

*(b) Let μ = 1 in (1.3) and A<sub>i</sub> = 2<sup>−i</sup>. For almost every v and all sufficiently large i the solutions with the initial values $`A_i^{1/2}\sum_j\Xi_j^{(i)}(q'^0)\psi_j`$ lie, for all q′<sup>0</sup> outside of a set of 𝐦-measure at most A<sub>i</sub><sup>1/200</sup>, on invariant tori of full dimension with the properties of Theorem 2 after scaling. Here Ξ<sup>(i)</sup> is the map Ξ for μ = A<sub>i</sub> and the polynomial $`\sum_pA_i^{p-2}g_ps^p`$.*

So for small μ and most potentials (all v outside of a set of probability at most C|μ|<sup>1/200</sup>) the union of the invariant tori has nearly full measure with respect to the law of the random function (1.4). (Here v is fixed; this law depends on V and μ.)

## 2. An abstract KAM theorem for the torus through a given point

### 2.1 Notation and facts from [B]

This section uses Sections 4.1–4.4 of [B]. We repeat the definitions; the facts (2.4)–(2.9) are proved there, and the numbers in brackets are those of [B].

Let s = ⅒, Λ a finite set, I<sub>j</sub> > 0 and p<sub>j</sub> ≥ 1 for j ∈ Λ. The variables are θ ∈ 𝕋<sup>Λ</sup>, y ∈ ℝ<sup>Λ</sup>, with the complex domains $`D_\sigma=\{|\mathrm{Im}\,\theta_j|\le\sigma,|y_j|\le e^\sigma\}`$. We consider real series $`F=\sum_{l,m}F_{l,m}e^{\mathrm il\cdot\theta}y^m`$, $`(l,m)\inℤ^\Lambda\timesℕ_0^\Lambda`$, whose coefficients are C<sup>1</sup> functions of the parameters v in a closed box B ⊂ ℝ<sup>Λ</sup>. The Hamiltonian equations of F are

```math
\dot\theta_k=I_k^{-1}\partial_{y_k}F,\qquad\dot y_k=-I_k^{-1}\partial_{\theta_k}F\qquad(k\in\Lambda),\qquad(2.1)
```

i.e. they are taken with respect to $`\sum_kI_kdy_k\wedge d\theta_k`$. φ<sub>F</sub><sup>t</sup> is their flow. $`\{F,G\}=\sum_kI_k^{-1}(\partial_{\theta_k}F\partial_{y_k}G-\partial_{y_k}F\partial_{\theta_k}G)`$.

*Numbers.* m<sub>0</sub> ∈ ℕ, $`m_{n+1}=\lceil\frac54m_n\rceil`$, $`\chi_n=2^{-0.99m_n}`$, $`K_n=2^{m_n/2000}`$, $`\rho_n=2^{-5(m_{n+1}-m_n)}`$, $`\delta_n=2^{-n-5}`$, $`\sigma_n=\frac12+2^{-n-1}`$, $`P_n=\prod_{i<n}\rho_i=2^{-5(m_n-m_0)}`$. For given absolute constants C, a > 0 we have $`C2^{10n}\le2^{am_n}`$ for all n ≥ 0, if m<sub>0</sub> is large; this is used finitely often. We have $`\frac54m_n\le m_{n+1}\le\frac54m_n+1`$ and $`m_{n+1}-m_n\ge\frac14m_0`$.

*Boxes of the parameters.* Let $`0<\tau_j\le2^{-m_0}`$, v<sup>0</sup> ∈ ℝ<sup>Λ</sup>, $`B_0=\prod_j[v_j^0-\tau_j,v_j^0+\tau_j]`$. ℙ is the uniform distribution on B<sub>0</sub>. The boxes B<sub>n</sub> of generation n have the half-lengths $`b_{n,j}=\tau_j2^{-i}`$, i ≥ 0 minimal with $`\tau_j2^{-i}\le2^{-m_n}`$; they are nested. For almost every v (for all v which lie on no boundary of a box) B<sub>n</sub>(v) is the box of generation n which contains v, and 𝔉<sub>n</sub> is the σ-algebra generated by the boxes of generation n. Let $`g_{n,j}=\max(1,2^{-m_n}/\tau_j)`$ and, for l ≠ 0,

```math
𝐠_n(l)=p(l)g_n(l),\qquad p(l)=\max_{j\in\mathrm{supp}\,l}p_j,\quad g_n(l)=\max_{j\in\mathrm{supp}\,l}g_{n,j},\qquad p(0)=g_n(0)=𝐠_n(0)=1.
```

*Quasi-norms.* On a box B<sub>n</sub> let $`\|f\|_n=\sup_{B_n}|f|+2^{-m_n}\sum_i\sup_{B_n}|\partial_{v_i}f|`$. For A ⊂ Λ let $`W_k(A)=\max_{j\in A\cup\{k\}}(I_k/I_j)^{s/2}\ge1`$, $`W_k(l,m)=W_k(\mathrm{supp}(l,m))`$, and

```math
[\![F]\!]_{n,\sigma}=\sum_l𝐠_n(l)\sup_{k\in\Lambda}\sum_{m:(l,m)\ni k}I_k^{-s}W_k(l,m)\|F_{l,m}\|_n^s\,e^{s\sigma|(l,m)|},\qquad(2.2)
```

where (l,m) ∋ k means k ∈ supp(l,m) and $`|(l,m)|=|l|+|m|`$. Constant terms do not contribute. For a family w = (w<sub>k</sub>)<sub>k∈Λ</sub> of series with numerical coefficients let

```math
|w|^\circ_\sigma=\sum_lp(l)\sup_{k\in\Lambda}\sum_mW_k(l,m)|w_{k;l,m}|^se^{s\sigma|(l,m)|}.\qquad(2.3)
```

If several members of a family belong to the same site k, as for $`(a_k,b_k)_{k\in\Lambda}`$, then the supremum in (2.3) is taken over all members, with the weight W<sub>k</sub> of their site. For families of series with coefficients in C<sup>1</sup>(B<sub>n</sub>) let |w|<sub>n,σ</sub> be defined by the same formula with 𝐠<sub>n</sub>(l) in place of p(l) and ‖w<sub>k;l,m</sub>‖<sub>n</sub> in place of |w<sub>k;l,m</sub>|; so $`|w|^\circ_\sigma\le|w|_{n,\sigma}`$ for the values at a point v ∈ B<sub>n</sub>. These quasi-norms are subadditive and nondecreasing in σ, and finite quasi-norms imply absolute convergence on D<sub>σ</sub>, since $`\sum x_i\le(\sum x_i^s)^{1/s}`$ for x<sub>i</sub> ≥ 0. ‖·‖<sub>n</sub> is submultiplicative.

*Facts.* If B<sub>n+1</sub> ⊂ B<sub>n</sub>, then for the restrictions to B<sub>n+1</sub> (4.12)

```math
\|f\|_{n+1}\le\|f\|_n,\qquad[\![F]\!]_{n+1,\sigma}\le[\![F]\!]_{n,\sigma}.\qquad(2.4)
```

There are absolute constants c<sub>2</sub> ∈ (0,1) and C such that for 0 < δ ≤ 1, σ ≥ 0, σ+3δ ≤ 1 and every real F with $`[\![F]\!]_{n,\sigma+3\delta}\le c_2\delta^2`$ the flow maps D<sub>σ</sub> into D<sub>σ+δ</sub> for |t| ≤ 1, and (Lemmas 4.2, 4.3)

```math
|\varphi_F^t-\mathrm{id}|_{n,\sigma+\delta}\le\tfrac8\delta[\![F]\!]_{n,\sigma+3\delta},\qquad[\![G\circ\varphi^t_F-G]\!]_{n,\sigma}\le C\delta^{-3}[\![F]\!]_{n,\sigma+3\delta}[\![G]\!]_{n,\sigma+3\delta};\qquad(2.5)
```

here φ<sub>F</sub><sup>t</sup>−id stands for the family of all its components, the ones with the index k for θ<sub>k</sub> and for y<sub>k</sub>. As in [B], the quasi-norms of functions of t contain the sum over the powers of t; so the estimates are not affected by integrals ∫<sub>0</sub><sup>1</sup> … dt. If 0 < δ ≤ 1, σ ≥ 0, $`T(\theta,y)=(\theta+a,y+b)`$, |(a,b)|<sup>∘</sup><sub>σ</sub> ≤ u and Cu ≤ δ, then for every family w of series with numerical coefficients (Lemma 4.1)

```math
|w\circ T-w|^\circ_\sigma\le\frac{Cu}\delta|w|^\circ_{\sigma+\delta}.\qquad(2.6)
```

Let ω: B<sub>n</sub> → ℝ<sup>Λ</sup> be C<sup>1</sup> with $`\sum_i\sup_{B_n}|\partial_{v_i}(\omega_j-v_j)|\le\frac12`$ for all j, and let m<sub>0</sub> be large. If B<sub>n+1</sub> ⊂ B<sub>n</sub> has the centre c and $`0<|l|\le K_{n+1}`$, then (Lemma 4.4(a))

```math
|l\cdot\omega(v)-l\cdot\omega(c)|\le\tfrac12\chi_{n+1}\ \text{ on }B_{n+1},\qquad\|(l\cdot\omega)^{-1}\|_{n+1}\le3\chi_{n+1}^{-1}\ \text{ if }|l\cdot\omega(c)|\ge\chi_{n+1},\qquad(2.7)
```

and if v is uniformly distributed in B<sub>n</sub>, then for all l ≠ 0 and χ > 0 (Lemma 4.4(b))

```math
ℙ(|l\cdot\omega(v)|\le\chi)\le4\cdot2^{m_n}g_n(l)\chi .\qquad(2.8)
```

Finally, for l ≠ 0 (4.13)

```math
𝐠_{n+1}(l)\min\{1,8\cdot2^{m_n}\chi_{n+1}g_n(l)\}\le8\cdot2^{m_n}\chi_{n+1}𝐠_n(l).\qquad(2.9)
```

### 2.2 Shifts which depend on the parameters

Let $`\varkappa_n=2^{-2.65m_n}`$ for n ≥ 0.

**Lemma 2.1 (shift).** *Let 0 < ϰ ≤ ρ, ρ<sup>s</sup> ≤ ¼, 0 ≤ σ ≤ 1, and let c = (c<sub>j</sub>)<sub>j∈Λ</sub>, c<sub>j</sub> ∈ C<sup>1</sup>(B<sub>n</sub>), ‖c<sub>j</sub>‖<sub>n</sub> ≤ ϰ. For a series f with coefficients in C<sup>1</sup>(B<sub>n</sub>) let $`(𝒮f)(\theta,y)=\rho^{-1}f(\theta,c+\rho y)`$, and let f<sub>≤1</sub>, f<sub>≥2</sub> be the parts of degree ≤ 1 and ≥ 2 in y. Then, with $`[\![\cdot]\!]_\sigma=[\![\cdot]\!]_{n,\sigma}`$,*

```math
[\![𝒮(f_{\le1})]\!]_\sigma\le2\rho^{-s}[\![f_{\le1}]\!]_\sigma,\quad[\![(𝒮(f_{\ge2}))_{\le1}]\!]_\sigma\le(2\varkappa^s+\rho^{-s}\varkappa^{2s})[\![f_{\ge2}]\!]_\sigma,\quad[\![(𝒮(f_{\ge2}))_{\ge2}]\!]_\sigma\le4\rho^s[\![f_{\ge2}]\!]_\sigma .
```

*Moreover $`|w(\theta,c+\rho y)|^\circ_\sigma\le|w|^\circ_\sigma`$ for all families w and all c ∈ ℝ<sup>Λ</sup> with |c|<sub>∞</sub> ≤ ϰ.*

*Proof.* A monomial $`f_{l,m}e^{\mathrm il\cdot\theta}y^m`$ gives the monomials $`\rho^{-1}\binom m{m'}c^{m-m'}\rho^{|m'|}f_{l,m}e^{\mathrm il\cdot\theta}y^{m'}`$, m′ ≤ m, and $`\|c^{m-m'}f_{l,m}\|_n\le\varkappa^{|m-m'|}\|f_{l,m}\|_n`$. If k ∈ supp(l,m′) then k ∈ supp(l,m), and $`W_k(l,m')\le W_k(l,m)`$. Therefore it is sufficient to estimate, for fixed m with |m| = q, the sum Σ of the numbers $`(\rho^{-1}\binom m{m'}\varkappa^{q-|m'|}\rho^{|m'|})^se^{s\sigma|m'|}`$ over the m′ under consideration and to compare it with e<sup>sσq</sup>. For q = 0 we have Σ = ρ<sup>−s</sup>. For q = 1, $`\Sigma\le\rho^{-s}\varkappa^s+e^{s\sigma}\le2\rho^{-s}e^{s\sigma}`$. Let q ≥ 2. The term m′ = 0 is at most $`\rho^{-s}\varkappa^{qs}\le\rho^{-s}\varkappa^{2s}`$, and the terms with |m′| = 1 give at most $`\sum_jm_j^s\varkappa^{(q-1)s}e^{s\sigma}\le q\varkappa^{(q-1)s}e^{s\sigma}\le2\varkappa^se^{s\sigma q}`$, since $`q\varkappa^{(q-2)s}\le q4^{-(q-2)}\le2`$. By $`\sum_{|m'|=q'}\binom m{m'}=\binom q{q'}`$ the terms with |m′| = q′ ≥ 2 give at most

```math
\sum_{q'=2}^q\binom q{q'}\rho^{(q'-1)s}\varkappa^{(q-q')s}e^{s\sigma q'}\le\rho^se^{s\sigma q}\,2^q\,4^{-(q-2)}\le4\rho^se^{s\sigma q}.
```

The last assertion follows from $`\prod_j(\varkappa^s+\rho^se^{s\sigma})^{m_j}\le1`$. ∎

### 2.3 The theorem

**Theorem 3.** *There is an absolute constant m<sub>\*</sub> with the following property. Let Λ be finite, I<sub>j</sub> > 0, p<sub>j</sub> ≥ 1, m<sub>0</sub> ≥ m<sub>\*</sub>, $`0<\tau_j\le2^{-m_0}`$ (j ∈ Λ), v<sup>0</sup> ∈ ℝ<sup>Λ</sup>. Let*

```math
H_0=\sum_{j\in\Lambda}\omega_j^{(0)}(v)I_jy_j+R_0+Q_0,\qquad\omega_j^{(0)}(v)=𝖾_j+v_j+\zeta_j(v),\quad𝖾_j\inℝ,
```

*be a real series in (θ,y) with coefficients in C<sup>1</sup>(B<sub>0</sub>), R<sub>0</sub> of degree ≤ 1 in y and without constant term, Q<sub>0</sub> containing only monomials of degree ≥ 2 in y, let $`\theta^*:B_0\toℝ^\Lambda`$ be C<sup>1</sup>, and assume*

* *(H1) $`\sum_i\sup_{B_0}|\partial_{v_i}\zeta_j|\le\frac14`$ for all j ∈ Λ;*
* *(H2) $`[\![R_0]\!]_{0,1}\le2^{-m_0/2}`$;*
* *(H3) $`[\![Q_0]\!]_{0,1}\le2^{-0.4m_0}`$;*
* *(H4) $`\tau_j\sum_i\sup_{B_0}|\partial_{v_i}\theta^*_j|\le\frac1{16}`$ for all j ∈ Λ.*

*Then there is a Borel set 𝐆 ⊂ B<sub>0</sub> with $`ℙ(𝐆)\ge1-2^{-0.07m_0}`$, and for v ∈ 𝐆 there are vectors ω, z, 𝗑<sup>\*</sup> ∈ ℝ<sup>Λ</sup> and real analytic maps $`A,B:𝕋^\Lambda\toℝ^\Lambda`$, all depending on v, such that with $`𝐊(\theta)=(\theta+A(\theta),z+B(\theta))`$:*

*(a) for every θ ∈ 𝕋<sup>Λ</sup> the function t ↦ 𝐊(θ+tω), t ∈ ℝ, is a solution of the equations (2.1) of H<sub>0</sub> at the parameter value v;*

*(b) $`𝐊(𝗑^*)=(\theta^*(v),0)`$;*

*(c) $`|A|^\circ_{1/2},|B|^\circ_{1/2}\le2^{-0.2m_0}`$, and $`|z_j|,|𝗑^*_j-\theta^*_j(v)|\le2^{-2.6m_0}`$ for all j ∈ Λ;*

*(d) $`|\omega_j-\omega_j^{(0)}(v)|\le3\cdot2^{-5m_0}`$ for all j; ω is a Borel function of v ∈ 𝐆; if l ∈ ℤ<sup>Λ</sup>∖{0} and n ≥ 0 are such that $`|l|\le2^{m_n}`$ and $`2^{-m_n}\le\min_{\mathrm{supp}\,l}\tau_j`$, then $`ℙ\{v\in𝐆:|l\cdot\omega(v)|\le2^{-2m_n}\}\le8\cdot2^{-m_n}`$;*

*(e) $`\int_\gamma𝐊^*\bigl(\sum_kI_ky_kd\theta_k\bigr)=\sum_kI_kz_k\int_\gamma d\theta_k`$ for every piecewise C<sup>1</sup> closed curve γ in 𝕋<sup>Λ</sup>.*

*Remarks.* 1. Theorem 2 of [B] gives, under (H1)–(H3), a torus $`𝐊(\theta)=(\theta+A(\theta),B(\theta))`$ with z = 0, i.e. with prescribed actions I<sub>j</sub>, *near* the points (θ,0). Here the torus passes *through* the given point (θ<sup>\*</sup>(v),0), and its actions I<sub>j</sub> z<sub>j</sub> (relative to y = 0) are not prescribed. The new element of the proof is the choice of the centre in every step of the iteration, see (2.13).

2. All constants are independent of Λ. In the application to the lattice (Section 3) the given point depends on v, because it is the image of a fixed point under a transformation which depends on v; this is the reason for θ<sup>\*</sup>(v). (In Section 5 θ<sup>\*</sup> is constant.) In (H4) θ<sub>j</sub><sup>\*</sup> may vary by an amount of order 1, and by more if τ<sub>j</sub> is much smaller than other τ<sub>i</sub>, when v varies in B<sub>0</sub>.

3. (e) with the j-th basic cycle γ<sub>j</sub> (on which θ<sub>j</sub> runs from 0 to 2π and the other angles are constant) shows $`z_j=(2\pi I_j)^{-1}\int_{\gamma_j}𝐊^*\bigl(\sum_kI_ky_kd\theta_k\bigr)`$. So z is determined by the torus, although B is not normalised to mean value zero.

### 2.4 Proof of Theorem 3: the iteration

The proof is the one of Theorem 2 of [B] (Sections 4.5–4.7 there) with one additional operation, the shift of the centre. We give it completely.

Put 𝐆<sub>−1</sub> = B<sub>0</sub>. For n = 0, 1, 2, … we construct for every box B<sub>n</sub> ⊂ 𝐆<sub>n−1</sub> of generation n a C<sup>1</sup> map $`𝗑_n:B_n\toℝ^\Lambda`$ with

```math
2^{-m_n}\sum_i\sup_{B_n}|\partial_{v_i}𝗑_{n,j}|\le\tfrac1{16}g_{n,j}+\sum_{k< n}\varkappa_k\le\tfrac18g_{n,j}\qquad(j\in\Lambda),\qquad(2.10)
```

and a real Hamiltonian

```math
H_n=N_n+R_n+Q_n,\qquad N_n=\sum_j\omega_j^{(n)}(v)I_jy_j\qquad(v\in B_n),
```

with coefficients in C<sup>1</sup>(B<sub>n</sub>), R<sub>n</sub> of degree ≤ 1 in y and without constant term, Q<sub>n</sub> containing only monomials of degree ≥ 2 in y, and

```math
\omega_j^{(n)}=\omega_j^{(0)}+\sum_{k< n}\eta_j^{(k)},\qquad\eta_j^{(k)}=I_j^{-1}(R_k)_{(0,𝐞_j)},\qquad(2.11)
```

where 𝐞<sub>j</sub> is the unit vector and R<sub>k</sub> belongs to the box of generation k which contains B<sub>n</sub>. Put

```math
r_n=[\![R_n]\!]_{n,\sigma_n},\quad q_n=[\![Q_n]\!]_{n,\sigma_n},\quad𝐆_n=\{v\in𝐆_{n-1}:r_n\le2^{-0.4m_n},\ q_n\le2^{-0.4m_n}\}.
```

r<sub>n</sub>, q<sub>n</sub> are constant on the boxes of generation n, so 𝐆<sub>n</sub> is a finite union of such boxes. For n = 0 the Hamiltonian is given, 𝗑<sub>0</sub> = θ<sup>\*</sup>, and 𝐆<sub>0</sub> = B<sub>0</sub> by (H2), (H3); (2.10) for n = 0 is (H4), because $`g_{0,j}=2^{-m_0}/\tau_j`$.

*Frequencies.* Let B<sub>n</sub> ⊂ 𝐆<sub>n−1</sub> and k < n. The term l = 0, m = 𝐞<sub>j</sub> of [[R<sub>k</sub>]] shows $`\|\eta_j^{(k)}\|_k^s\le r_k`$, so

```math
\sup|\eta_j^{(k)}|\le r_k^{10}\le2^{-4m_k},\qquad\sum_i\sup|\partial_{v_i}\eta_j^{(k)}|\le2^{m_k}r_k^{10}\le2^{-3m_k},\qquad(2.12)
```

and with (H1) $`\sum_i\sup_{B_n}|\partial_{v_i}(\omega_j^{(n)}-v_j)|\le\frac14+\sum_k2^{-3m_k}\le\frac12`$. So (2.7), (2.8) hold for ω<sup>(n)</sup>.

*Decision and transformation.* Let B<sub>n</sub> ⊂ 𝐆<sub>n</sub>, and let B<sub>n+1</sub> ⊂ B<sub>n</sub> be a box of generation n+1 with centre v<sup>(n+1)</sup>. Let ℬ be the set of all l ≠ 0 with |l| > K<sub>n+1</sub> or $`|l\cdot\omega^{(n)}(v^{(n+1)})|<\chi_{n+1}`$. Decompose R<sub>n</sub> = Z+X+Y: Z consists of the monomials with l = 0, X of those with l ∈ ℬ, Y of the others; Z, X, Y are real, because ℬ = −ℬ. Let

```math
F_n=\sum_{l,m}\frac{Y_{l,m}}{\mathrm il\cdot\omega^{(n)}(v)}e^{\mathrm il\cdot\theta}y^m,\qquad\Phi_n=\varphi^1_{F_n}=\mathrm{id}+(a^{(n)},b^{(n)}),\qquad\Phi_n^{-1}=\varphi^{-1}_{F_n}=\mathrm{id}+(\tilde a^{(n)},\tilde b^{(n)}).
```

By (2.7), (2.4) and $`\chi_{n+1}^{-s}=2^{0.099m_{n+1}}\le2^{0.12375m_n+0.1}`$

```math
[\![F_n]\!]_{n+1,\sigma_n}\le3^s\chi_{n+1}^{-s}r_n\le2^{-0.27m_n}\le c_2\delta_n^2 ,
```

so (2.5) can be applied with δ = δ<sub>n</sub>, σ = σ<sub>n</sub>−3δ<sub>n</sub>; for t = 1 and t = −1 it gives

```math
|(a^{(n)},b^{(n)})|_{n+1,\sigma_n-2\delta_n},\ |(\tilde a^{(n)},\tilde b^{(n)})|_{n+1,\sigma_n-2\delta_n}\le\tfrac8{\delta_n}2^{-0.27m_n}\le f_n:=2^{-0.265m_n}.
```

As $`\{N_n,F_n\}=-\sum_j\omega_j^{(n)}\partial_{\theta_j}F_n=-Y`$, we have $`N_n\circ\Phi_n=N_n-\int_0^1Y\circ\varphi^t_{F_n}dt`$ and

```math
H_n\circ\Phi_n=N_n+Z+X+Q_n+E,\qquad E=\bigl[(R_n+Q_n)\circ\Phi_n-(R_n+Q_n)\bigr]-\int_0^1(Y\circ\varphi_{F_n}^t-Y)\,dt,
```

and by (2.5)

```math
[\![E]\!]_{n+1,\sigma_n-3\delta_n}\le C\delta_n^{-3}\chi_{n+1}^{-s}r_n(2r_n+q_n)\le2^{-0.27m_n}r_n.
```

*The new centre.* For v ∈ B<sub>n+1</sub> we define 𝗑<sub>n+1</sub>(v) and c<sup>(n)</sup>(v) ∈ ℝ<sup>Λ</sup> by

```math
\bigl(𝗑_{n+1}(v),c^{(n)}(v)\bigr)=\Phi_n^{-1}(𝗑_n(v),0),\qquad\text{i.e.}\quad𝗑_{n+1}=𝗑_n+\tilde a^{(n)}(𝗑_n,0),\quad c^{(n)}=\tilde b^{(n)}(𝗑_n,0)\qquad(2.13)
```

(all functions at the parameter v). As F<sub>n</sub> is real, Φ<sub>n</sub><sup>±1</sup> map real points to real points (Lemma 4.2 of [B]); so 𝗑<sub>n+1</sub> and c<sup>(n)</sup> are real, and $`\Phi_n(𝗑_{n+1},c^{(n)})=(𝗑_n,0)`$. *We claim that*

```math
\|c_j^{(n)}\|_{n+1}\le\varkappa_n,\qquad\|𝗑_{n+1,j}-𝗑_{n,j}\|_{n+1}\le\varkappa_n\qquad(j\in\Lambda).\qquad(2.14)
```

Since $`2^{m_n-m_{n+1}}g_{n,j}=\max(2^{m_n-m_{n+1}},2^{-m_{n+1}}/\tau_j)\le g_{n+1,j}`$, (2.10) gives for l ∈ ℤ<sup>Λ</sup>

```math
\|e^{\mathrm il\cdot𝗑_n}\|_{n+1}\le1+2^{-m_{n+1}}\sum_i\sup_{B_{n+1}}|\partial_{v_i}(l\cdot𝗑_n)|\le1+\tfrac18|l|\,g_{n+1}(l)\le g_{n+1}(l)e^{|l|/8}.
```

(g<sub>n+1</sub>(0) = 1.) As $`c_j^{(n)}=\sum_l\tilde b^{(n)}_{j;l,0}e^{\mathrm il\cdot𝗑_n}`$ and $`g_{n+1}(l)^s\le𝐠_{n+1}(l)`$, it follows that

```math
\|c_j^{(n)}\|_{n+1}\le\sum_l\|\tilde b_{j;l,0}^{(n)}\|_{n+1}\,g_{n+1}(l)e^{|l|/8}\le\Bigl(\sum_l𝐠_{n+1}(l)\|\tilde b_{j;l,0}^{(n)}\|^s_{n+1}e^{s|l|/8}\Bigr)^{1/s}\le f_n^{1/s}=\varkappa_n,
```

and the same estimate holds for $`\tilde a^{(n)}(𝗑_n,0)`$. This proves (2.14); in particular 𝗑<sub>n+1</sub> and c<sup>(n)</sup> are C<sup>1</sup> functions on B<sub>n+1</sub>. (2.10) for n+1 follows from (2.10) for n, (2.14) and $`2^{m_n-m_{n+1}}g_{n,j}\le g_{n+1,j}`$; note that $`\sum_k\varkappa_k\le\frac1{16}`$.

*Shift and rescaling.* Let

```math
𝒟_n(\theta,y)=(\theta,c^{(n)}(v)+\rho_ny).
```

If $`(\theta(t),c^{(n)}+\rho_ny(t))`$ solves the equations (2.1) of a Hamiltonian H at the parameter v, then (θ(t),y(t)) solves those of $`\rho_n^{-1}H\circ𝒟_n`$, and conversely. We define H<sub>n+1</sub> on B<sub>n+1</sub> as $`\rho_n^{-1}H_n\circ\Phi_n\circ𝒟_n`$ without the constant term (a function of v only). The linear function $`N_n+Z=\sum_j(\omega_j^{(n)}+\eta_j^{(n)})I_jy_j`$ is reproduced up to a constant term; this is N<sub>n+1</sub>, in accordance with (2.11). R<sub>n+1</sub> and Q<sub>n+1</sub> are the parts of degree ≤ 1 (without the constant term) and ≥ 2 of 𝒮(X+Q<sub>n</sub>+E), 𝒮 as in Lemma 2.1, for the box B<sub>n+1</sub>, with ρ = ρ<sub>n</sub>, ϰ = ϰ<sub>n</sub>, c = c<sup>(n)</sup>. (ϰ<sub>n</sub> ≤ ρ<sub>n</sub>, since $`\rho_n\ge2^{-1.25m_n-5}`$, and $`\rho_n^s\le2^{-m_0/8}\le\frac14`$.) We have $`\varkappa_n^s=2^{-0.265m_n}`$ and $`\rho_n^{-s}\varkappa_n^{2s}\le2^{0.125m_n+0.5-0.53m_n}\le2^{-0.25m_n}`$. As $`\sigma_{n+1}\le\sigma_n-3\delta_n`$, Lemma 2.1 and the estimate of E give

```math
\begin{aligned} r_{n+1}&\le2\rho_n^{-s}\bigl([\![X]\!]_{n+1,\sigma_{n+1}}+2^{-0.27m_n}r_n\bigr)+3\cdot2^{-0.25m_n}\bigl(q_n+2^{-0.27m_n}r_n\bigr),\\ q_{n+1}&\le4\rho_n^s\bigl(q_n+2^{-0.27m_n}r_n\bigr). \end{aligned}\qquad(2.15)
```

The second line gives $`q_{n+1}\le8\cdot2^{-0.4m_n-0.5(m_{n+1}-m_n)}=8\cdot2^{-0.1(m_{n+1}-m_n)}2^{-0.4m_{n+1}}\le2^{-0.4m_{n+1}}`$. So only the condition on r<sub>n</sub> in the definition of 𝐆<sub>n</sub> can be violated.

### 2.5 The measure of the good set

Let X = X<sub>1</sub>+X<sub>2</sub>, X<sub>2</sub> the part with |l| > K<sub>n+1</sub>. Then $`[\![X_2]\!]_{n+1,\sigma_{n+1}}\le e^{-s\delta_nK_{n+1}}r_n\le2^{-0.27m_n}r_n`$ for m<sub>0</sub> large. To X<sub>1</sub> belong the l with $`0<|l|\le K_{n+1}`$ and $`|l\cdot\omega^{(n)}(v^{(n+1)})|<\chi_{n+1}`$; for them $`|l\cdot\omega^{(n)}|<2\chi_{n+1}`$ on B<sub>n+1</sub> by (2.7).

r<sub>n</sub>, q<sub>n</sub> and the set 𝐆<sub>n</sub> are 𝔉<sub>n</sub>-measurable. By (2.8), on 𝐆<sub>n</sub>

```math
ℙ\bigl(l\inℬ(B_{n+1}(v))\mid𝔉_n\bigr)\le8\cdot2^{m_n}\chi_{n+1}g_n(l)\qquad(0<|l|\le K_{n+1}).
```

Let $`x_l=\sup_k\sum_{m:(l,m)\ni k}I_k^{-s}W_k(l,m)\|(R_n)_{l,m}\|_n^se^{s\sigma_n|(l,m)|}`$, so that $`r_n=\sum_l𝐠_n(l)x_l`$. Since the supremum over k stands inside the sum over l, we can take the conditional expectation term by term, and by (2.9)

```math
𝔼\bigl([\![X_1]\!]_{n+1,\sigma_{n+1}}\mid𝔉_n\bigr)\le\sum_{l\ne0}𝐠_{n+1}(l)\min\{1,8\cdot2^{m_n}\chi_{n+1}g_n(l)\}x_l\le8\cdot2^{m_n}\chi_{n+1}r_n\le8\cdot2^{-0.2375m_n}r_n .
```

With (2.15), $`\rho_n^{-s}\le2^{0.125m_n+0.5}`$ and $`r_n,q_n\le2^{-0.4m_n}`$ on 𝐆<sub>n</sub> we obtain there, for m<sub>0</sub> large,

```math
𝔼(r_{n+1}\mid𝔉_n)\le2^{0.125m_n+1.5}\bigl(8\cdot2^{-0.2375m_n}+2\cdot2^{-0.27m_n}\bigr)r_n+6\cdot2^{-0.65m_n}\le2^{-0.11m_n}r_n+2^{-0.64m_n}.
```

Let $`\epsilon_n=𝔼(r_n𝟏_{𝐆_{n-1}})`$. We claim $`\epsilon_n\le2^{-0.43m_n-0.07m_0}`$. This is (H2) for n = 0. If it holds for n, then, by $`0.43m_{n+1}\le0.5375m_n+0.43`$,

```math
\epsilon_{n+1}\le2^{-0.54m_n-0.07m_0}+2^{-0.64m_n}\le2^{-0.43m_{n+1}-0.07m_0}\bigl(2^{0.43-0.0025m_n}+2^{0.43-0.1025m_n+0.07m_0}\bigr)\le2^{-0.43m_{n+1}-0.07m_0}
```

for m<sub>0</sub> large. By Markov's inequality $`ℙ(𝐆_{n-1}\setminus𝐆_n)\le2^{0.4m_n}\epsilon_n\le2^{-0.03m_n-0.07m_0}`$ for n ≥ 1. Let 𝐆 be the intersection of all 𝐆<sub>n</sub> without the points v on the boundaries of boxes. Summing over n ≥ 1 we get $`ℙ(𝐆)\ge1-2^{-0.07m_0}`$.

### 2.6 The tori

Let v ∈ 𝐆. We insert the value v, and use the boxes B<sub>n</sub>(v). As $`|\cdot|^\circ_\sigma\le|\cdot|_{n+1,\sigma}`$,

```math
|(a^{(n)},b^{(n)})|^\circ_{\sigma_n-2\delta_n}\le f_n.\qquad(2.16)
```

Let Ψ<sub>0</sub> = id, $`\Psi_{n+1}=\Psi_n\circ\Phi_n\circ𝒟_n`$, $`z_n=\sum_{i<n}P_ic^{(i)}(v)`$. Since $`\varkappa_n+\rho_ne^\sigma\le e^\sigma`$ for σ ≥ 0, we have $`𝒟_n(D_{\sigma_{n+1}})\subset D_{\sigma_{n+1}}`$, and by (2.5) $`\Phi_n(D_{\sigma_{n+1}})\subset D_{\sigma_n}`$. So Ψ<sub>n</sub> is defined on D<sub>σ<sub>n</sub></sub> and maps solutions of the equations of H<sub>n</sub> to solutions of the equations of H<sub>0</sub>. We have $`\Psi_n(\theta,y)=(\theta+A^{(n)},z_n+P_ny+B^{(n)})`$ with $`A^{(0)}=B^{(0)}=0`$ and

```math
A^{(n+1)}=(a^{(n)}+A^{(n)}\circ\Phi_n)\circ𝒟_n,\qquad B^{(n+1)}=(P_nb^{(n)}+B^{(n)}\circ\Phi_n)\circ𝒟_n.
```

*The given point.* We have

```math
\Psi_n(𝗑_n(v),0)=(\theta^*(v),0)\qquad(n\ge0).\qquad(2.17)
```

For n = 0 this is the definition of 𝗑<sub>0</sub>, and by (2.13) $`\Psi_{n+1}(𝗑_{n+1},0)=\Psi_n(\Phi_n(𝗑_{n+1},c^{(n)}))=\Psi_n(𝗑_n,0)`$.

*Convergence.* By Lemma 2.1 the composition with 𝒟<sub>n</sub> does not increase |·|<sup>∘</sup><sub>σ</sub>, and by (2.6) $`|A^{(n)}\circ\Phi_n|^\circ_{\sigma_{n+1}}\le(1+Cf_n/\delta_n)|A^{(n)}|^\circ_{\sigma_n}`$. As $`\prod_n(1+Cf_n/\delta_n)\le2`$, we obtain

```math
|A^{(n)}|^\circ_{\sigma_n},\ |B^{(n)}|^\circ_{\sigma_n}\le2\sum_{i< n}f_i\le2^{-0.2m_0}.\qquad(2.18)
```

By (2.14) z<sub>n</sub> and 𝗑<sub>n</sub>(v) converge to limits z and 𝗑<sup>\*</sup>, and $`|z_j|,|𝗑_j^*-\theta_j^*(v)|\le\sum_n\varkappa_n\le2^{-2.6m_0}`$. Let $`𝐊_n(\theta)=\Psi_n(\theta,0)`$. The values at y = 0 satisfy

```math
A^{(n+1)}(\theta,0)-A^{(n)}(\theta,0)=a^{(n)}(\theta,c^{(n)})+\bigl[A^{(n)}\bigl(\theta+a^{(n)}(\theta,c^{(n)}),c^{(n)}+b^{(n)}(\theta,c^{(n)})\bigr)-A^{(n)}(\theta,0)\bigr],
```

and similarly for B. The family $`(a^{(n)}(\theta,c^{(n)}),c^{(n)}+b^{(n)}(\theta,c^{(n)}))`$ has $`|\cdot|^\circ\le f_n+\varkappa_n^s=2f_n`$; by (2.6) the differences have $`|\cdot|^\circ_{\sigma_{n+1}}\le Cf_n/\delta_n`$, which is summable. Hence $`𝐊_n\to𝐊=(\theta+A(\theta),z+B(\theta))`$ uniformly for |Im θ<sub>j</sub>| ≤ ½, and (c) follows from (2.18) and Fatou's lemma. (2.17) gives (b) in the limit.

*Dynamics.* By (2.12) ω<sup>(n)</sup>(v) converges to some ω, and $`|\omega_j-\omega_j^{(n)}(v)|\le\sum_{k\ge n}r_k^{10}\le2\cdot2^{-4m_n}`$; for n = 0, by (H2), $`|\omega_j-\omega_j^{(0)}(v)|\le2^{-5m_0}+2\cdot2^{-4m_1}\le3\cdot2^{-5m_0}`$, the first part of (d). For real θ and |y|<sub>∞</sub> ≤ 1 we have at the parameter v, since q ≤ e<sup>σq</sup> for σ ≥ ½ and q ≥ 1,

```math
|I_j^{-1}\partial_{y_j}R_n|,\ |I_j^{-1}\partial_{\theta_j}R_n|\le r_n^{10},\qquad|I_j^{-1}\partial_{y_j}Q_n|\le q_n^{10}|y|_\infty,\quad|I_j^{-1}\partial_{\theta_j}Q_n|\le q_n^{10}|y|_\infty^2 .
```

Let θ<sup>0</sup> ∈ 𝕋<sup>Λ</sup>, T > 0, and let $`(\theta_n(t),y_n(t))`$ be the solution of the equations of H<sub>n</sub> with the initial value (θ<sup>0</sup>,0). As long as |y<sub>n</sub>|<sub>∞</sub> ≤ 1 we have $`|\dot y_n|_\infty\le r_n^{10}+|y_n|_\infty^2`$ and $`|\dot\theta_n-\omega^{(n)}|_\infty\le r_n^{10}+|y_n|_\infty`$. If $`u_n:=\max(r_n^{10},2^{-m_n})`$ and n is so large that 4T<sup>2</sup>u<sub>n</sub> < 1 and 2Tu<sub>n</sub> < 1, it follows that $`|y_n(t)|_\infty\le2Tu_n`$ for |t| ≤ T (as long as this holds, $`|y_n(t)|_\infty\le T(u_n+4T^2u_n^2)<2Tu_n`$ for t ≠ 0). So y<sub>n</sub>(t) → 0 and $`\theta_n(t)-\theta^0-t\omega\to0`$ uniformly on [−T,T]. By (2.18) and Cauchy's estimate the maps Ψ<sub>n</sub> are Lipschitz continuous on $`\{\theta\text{ real},|y|_\infty\le1\}`$ with a constant independent of n. Hence $`\Psi_n(\theta_n(t),y_n(t))\to𝐊(\theta^0+t\omega)`$ uniformly on [−T,T]. The left hand sides are solutions of the equations of H<sub>0</sub>, so is the limit. This is (a).

*Divisors.* ω is a Borel function on 𝐆, as a limit of functions which are continuous in the interior of the boxes. Let l, n be as in (d). If v ∈ 𝐆 and $`|l\cdot\omega|\le2^{-2m_n}`$, then $`|l\cdot\omega^{(n)}(v)|\le2^{-2m_n}+2|l|2^{-4m_n}\le2^{-2m_n}+2\cdot2^{-3m_n}\le2\cdot2^{-2m_n}`$. As 𝐆 ⊂ 𝐆<sub>n</sub> and g<sub>n</sub>(l) = 1, (2.8) on the boxes B<sub>n</sub> ⊂ 𝐆<sub>n</sub> bounds the probability by $`4\cdot2^{m_n}\cdot2\cdot2^{-2m_n}`$. This proves (d).

*Exactness.* Let $`\alpha_0=\sum_kI_ky_kd\theta_k`$ and $`\beta_c=\sum_kI_kc_kd\theta_k`$ for c ∈ ℝ<sup>Λ</sup>. The Lie derivative of α<sub>0</sub> along the vector field X<sub>F</sub> of (2.1) is $`d(\alpha_0(X_F))-dF`$; so $`\Phi_n^*\alpha_0=\alpha_0+dS`$ with S periodic in θ. Also $`\Phi_n^*\beta_c=\beta_c+d\sum_kI_kc_ka_k^{(n)}`$, $`𝒟_n^*\alpha_0=\rho_n\alpha_0+\beta_{c^{(n)}}`$, $`𝒟_n^*\beta_c=\beta_c`$. By induction $`\Psi_n^*\alpha_0=P_n\alpha_0+\beta_{z_n}+dS^{(n)}`$ with S<sup>(n)</sup> periodic in θ, because $`P_nc^{(n)}+z_n=z_{n+1}`$. On {y = 0} this gives $`\int_\gamma𝐊_n^*\alpha_0=\sum_kI_kz_{n,k}\int_\gamma d\theta_k`$. The maps 𝐊<sub>n</sub> converge uniformly on a complex neighbourhood of 𝕋<sup>Λ</sup>, hence together with their derivatives; (e) follows. Theorem 3 is proved. ∎

## 3. The lattice in a finite volume

### 3.1 The data

Let d, r, R, D, ϑ ∈ [½,1), C<sub>0</sub> be as in Theorem 1, $`\kappa=1-\vartheta\in(0,\frac12]`$, P ∈ 𝒫(d,r,R,D), and let z<sup>0</sup> ∈ ℂ<sup>J</sup> satisfy (1.2). C denotes constants which depend only on $`d,r,R,D,C_0,\vartheta`$, and "ε small" means 0 < ε ≤ ε<sub>0</sub> with ε<sub>0</sub> depending only on these numbers. Let

```math
I_j=|z_j^0|^2,\qquad M_j=\max_{|i-j|\le2R}I_i,\qquad e_j=\sup_{i\in J}2^{-|i-j|}\,\frac{M_i^{r+1}}{I_i}\qquad(j\in J).
```

By (1.2)

```math
\frac{M_j^{r+1}}{I_j}\le e_j\le C,\qquad e_j\le2^{|i-j|}e_i,\qquad\sum_{j\in J}e_j^\vartheta\le\sum_{i\in J}\Bigl(\frac{M_i^{r+1}}{I_i}\Bigr)^\vartheta\sum_{j\in J}2^{-\vartheta|i-j|}\le C.\qquad(3.1)
```

As $`I_j^r\le M_j^{r+1}/I_j`$, also $`\sum_jI_j^{\vartheta r}\le C_0`$, and I<sub>j</sub> → 0 for |j| → ∞. The numbers e<sub>j</sub> measure the size of the coupling at the site j relative to the action I<sub>j</sub>. Their quotients for neighbouring sites are bounded; this is not assumed for the I<sub>j</sub>.

*Coordinates.* Let $`\Lambda=\Lambda_N=\{j\in J:|j|\le N\}`$, $`P^{(N)}=\sum_{x:B(x,R)\subset\Lambda}P_x`$, $`H^{(N)}=\sum_{j\in\Lambda}v_j|z_j|^2+\varepsilon P^{(N)}`$ on ℂ<sup>Λ</sup>, ϱ = e<sup>−3</sup>, and

```math
z_j=\bigl(I_j(1+\varrho y_j)\bigr)^{1/2}e^{-\mathrm i\theta_j}\qquad(j\in\Lambda).\qquad(3.2)
```

As in [A], Section 5.1, the equations $`\mathrm i\dot z_j=\partial H^{(N)}/\partial\bar z_j`$ are, as long as |y<sub>j</sub>| < e<sup>3</sup>, the equations (2.1) of

```math
H_*=N_0+P_*,\qquad N_0=\sum_{j\in\Lambda}v_jI_jy_j,\qquad P_*=\frac\varepsilon\varrho P^{(N)}.
```

Let $`z_j^0=I_j^{1/2}e^{-\mathrm i\theta_j^0}`$. *The given point z<sup>0</sup>|<sub>Λ</sub> has the coordinates (θ<sup>0</sup>,0).*

### 3.2 Functions of finite range

In this section we use, as in [A], series in (θ,y,ξ), where ξ ∈ [−1,1]<sup>Λ</sup> are coordinates in a box of parameters, see (3.5). For $`\lambda=(l,m,\alpha)\inℤ^\Lambda\timesℕ_0^\Lambda\timesℕ_0^\Lambda`$ let $`e_\lambda=e^{\mathrm il\cdot\theta}y^m\xi^\alpha`$, $`|\lambda|=|l|+|m|+|\alpha|`$, $`\mathrm{supp}\,\lambda=\{j:(l_j,m_j,\alpha_j)\ne0\}`$, and λ ∋ k means k ∈ supp λ. For L ∈ ℕ let ℱ<sub>L</sub> be the set of the series $`F=\sum_\lambda F_\lambda e_\lambda`$ such that |l| ≤ L and diam supp λ ≤ L if F<sub>λ</sub> ≠ 0. For a, γ ≥ 0, 0 ≤ σ ≤ 2 let

```math
N_{k,\sigma}(F)=I_k^{-s}\sum_{\lambda\ni k}|F_\lambda|^se^{s\sigma|\lambda|},\qquad|||F|||_{a,\gamma,\sigma}=\sup_{k\in\Lambda}\,(\varepsilon^ae_k^\gamma)^{-s}N_{k,\sigma}(F).
```

If a′ ≤ a, γ′ ≤ γ, then $`|||F|||_{a',\gamma',\sigma}\le C(\gamma)|||F|||_{a,\gamma,\sigma}`$, because ε ≤ 1 and e<sub>k</sub> ≤ C.

**Lemma 3.1.** *(a) $`P_*\inℱ_{L_1}`$ with L<sub>1</sub> = max(2R,D), P<sub>\*</sub> does not depend on ξ, and $`|||P_*|||_{1,1,2}\le C`$.*

*(b) If F ∈ ℱ<sub>L</sub>, G ∈ ℱ<sub>L′</sub>, 0 < δ ≤ 1, δ ≤ σ ≤ 2, then $`\{F,G\}\inℱ_{L+L'}`$ and $`|||\{F,G\}|||_{a+a',\gamma+\gamma',\sigma-\delta}\le C'\delta^{-2}|||F|||_{a,\gamma,\sigma}|||G|||_{a',\gamma',\sigma}`$, where C′ depends only on d, L, L′, γ, γ′.*

*Proof.* (a) Let k ∈ Λ. Only the P<sub>x</sub> with |x−k| ≤ R contribute to N<sub>k,2</sub>(P<sub>\*</sub>), and they contain only the variables z<sub>j</sub> with |j−k| ≤ 2R. A monomial z<sup>a</sup> z̄<sup>b</sup> of P<sub>x</sub> becomes, with q = a+b, 2r+2 ≤ |q| ≤ D, the function $`\prod_jI_j^{q_j/2}\cdot e^{-\mathrm i(a-b)\cdot\theta}\prod_j(1+\varrho y_j)^{q_j/2}`$. Since M<sub>k</sub> ≤ 1, the first factor is at most $`M_k^{|q|/2}\le M_k^{r+1}\le I_ke_k`$. In $`(1+\varrho y_j)^{q_j/2}=\sum_m\binom{q_j/2}m\varrho^my_j^m`$ the binomial coefficients are bounded, and $`\sum_m(\varrho e^2)^{sm}<\infty`$. The number of the monomials and of the x is bounded. So $`N_{k,2}(P_*)\le C(\varepsilon e_k)^s`$.

(b) We have $`\{F,G\}=\sum_kI_k^{-1}\sum_{\lambda\ni k,\,\mu\ni k}\mathrm i(l_km_k'-m_kl_k')F_\lambda G_\mu\,y_k^{-1}e_{\lambda+\mu}`$ with λ = (l,m,α), μ = (l′,m′,α′) (only terms with m<sub>k</sub>+m<sub>k</sub>′ ≥ 1 occur). The support of such a monomial is contained in supp λ∪supp μ, and both sets contain k; so its diameter is at most L+L′. If it contains i, then i ∈ supp λ, and then |i−k| ≤ L, or i ∈ supp μ, and then |i−k| ≤ L′. As $`|l_km_k'-m_kl_k'|\le|\lambda||\mu|`$ and $`n\le\frac4\delta e^{s\delta n}`$ for n ∈ ℕ,

```math
N_{i,\sigma-\delta}(\{F,G\})\le\Bigl(\frac4\delta\Bigr)^2\Bigl[N_{i,\sigma}(F)\sum_{k:|k-i|\le L}N_{k,\sigma}(G)+N_{i,\sigma}(G)\sum_{k:|k-i|\le L'}N_{k,\sigma}(F)\Bigr].
```

Now use $`e_k\le2^{|k-i|}e_i`$. ∎

### 3.3 Boxes and the first exclusion of parameters

Let

```math
K=\lceil40/\kappa\rceil\ge80,\quad L=KL_1,\qquad m_0=\Bigl\lfloor\tfrac15\log_2\tfrac1\varepsilon\Bigr\rfloor,\ \text{ so }\ \varepsilon^{1/5}\le2^{-m_0}\le2\varepsilon^{1/5},\qquad\nu_j=\varepsilon^{1/10}e_j^\vartheta\quad(j\in J).
```

Let β<sub>1</sub> ∈ (0,1) be such that Lβ<sub>1</sub> ≤ 1 and $`L\beta_1^se^{2s}\le\frac12`$, and let τ<sub>j</sub> be the largest number in $`\{2^{-1},2^{-2},\dots\}`$ with $`\tau_j\le\min(2^{-m_0},\beta_1\nu_j)`$. Then $`\tau_j>\frac12\min(2^{-m_0},\beta_1\nu_j)`$, and with (3.1)

```math
g_{0,j}:=\frac{2^{-m_0}}{\tau_j}\ge1,\qquad g_{0,j}\le C\max(1,\varepsilon^{1/10}e_j^{-\vartheta})\le Ce_j^{-\vartheta},\qquad\frac{g_{0,i}}{g_{0,j}}=\frac{\tau_j}{\tau_i}\le2^{|i-j|+1}.\qquad(3.3)
```

Divide [0,1], for j ∈ Λ, into intervals of length 2τ<sub>j</sub>. The products of these intervals are boxes B<sub>0</sub> ⊂ [0,1]<sup>Λ</sup>. For l ≠ 0 let $`\nu(l)=\max_{j\in\mathrm{supp}\,l}\nu_j`$, and let 𝒢<sub>N</sub><sup>1</sup> be the union of the boxes B<sub>0</sub> for whose centre v<sup>0</sup>

```math
|l\cdot v^0|\ge\nu(l)\qquad\text{for all }l\inℤ^\Lambda\setminus\{0\}\text{ with }|l|\le L,\ \mathrm{diam}\,\mathrm{supp}\,l\le L.\qquad(3.4)
```

*We have $`ℙ([0,1]^\Lambda\setminus𝒢_N^1)\le C\varepsilon^{1/10}`$.* Indeed, if (3.4) fails for the box of v and for l, then $`|l\cdot v|\le\nu(l)+|l|\max_{\mathrm{supp}\,l}\tau_j\le2\nu(l)`$. For given l this has probability at most 4ν(l) (fix all v<sub>j</sub> but one v<sub>k</sub> with l<sub>k</sub> ≠ 0). The number of the l for which the maximum ν(l) is attained at a given j is at most C. So the probability is at most $`C\sum_j\nu_j\le C\varepsilon^{1/10}`$.

On a box B<sub>0</sub> ⊂ 𝒢<sup>1</sup><sub>N</sub> with centre v<sup>0</sup> we write

```math
v_j=v_j^0+\tau_j\xi_j,\qquad\xi\in[-1,1]^\Lambda.\qquad(3.5)
```

**Lemma 3.2.** *Let B<sub>0</sub> ⊂ 𝒢<sup>1</sup><sub>N</sub>, and let Y ∈ ℱ<sub>L</sub> contain only monomials with l ≠ 0, $`|||Y|||_{a,\gamma,\sigma}<\infty`$, a ≥ ⅒, γ ≥ ϑ, σ ≤ 2. Then $`F=\sum_\lambda Y_\lambda e_\lambda/(\mathrm il\cdot v)`$, with (3.5), belongs to ℱ<sub>L</sub>, $`\sum_jv_j\partial_{\theta_j}F=Y`$, and $`|||F|||_{a-0.1,\gamma-\vartheta,\sigma}\le C|||Y|||_{a,\gamma,\sigma}`$.*

*Proof.* $`l\cdot v=l\cdot v^0(1+X)`$ with $`X=\sum_jl_j\tau_j\xi_j/(l\cdot v^0)`$. For j ∈ supp l $`\tau_j\le\beta_1\nu_j\le\beta_1|l\cdot v^0|`$, so the sum of the s-th powers of the coefficients of X, weighted with e<sup>sσ</sup>, is at most $`\sum_j|l_j|^s\beta_1^se^{2s}\le\frac12`$. Expanding 1/(1+X) we see that e<sub>λ</sub>/(l·v) is a series of monomials with the same l, m and the same support as λ, whose coefficients have the weighted ℓ<sup>s</sup>-sum at most $`2|l\cdot v^0|^{-s}e^{s\sigma|\lambda|}`$. If k ∈ supp λ and j ∈ supp l, then |j−k| ≤ L and $`|l\cdot v^0|^{-1}\le\nu_j^{-1}\le C\nu_k^{-1}=C\varepsilon^{-1/10}e_k^{-\vartheta}`$. ∎

### 3.4 The normal form of finite order

Let ad<sub>F</sub> G = {G,F}. Wherever the flow is defined for 0 ≤ t ≤ 1, Taylor's formula in t gives

```math
G\circ\varphi_F^1=\sum_{n=0}^K\frac1{n!}\mathrm{ad}_F^nG+\int_0^1\frac{(1-t)^K}{K!}\,(\mathrm{ad}_F^{K+1}G)\circ\varphi_F^t\,dt.\qquad(3.6)
```

**Lemma 3.3.** *Let B<sub>0</sub> ⊂ 𝒢<sup>1</sup><sub>N</sub>. There are L′ (depending only on K, L<sub>1</sub>) and real $`F,Z^{(1)},Z',T',T''\inℱ_{L'}`$ such that Z<sup>(1)</sup> and Z′ contain only monomials with l = 0, Z<sup>(1)</sup> does not depend on ξ,*

```math
|||F|||_{0.9,\kappa,3/2}\le C,\quad|||Z^{(1)}|||_{1,1,3/2}\le C,\quad|||Z'|||_{1.9,1+\kappa,3/2}\le C,\quad|||T'|||_{1+0.9K,1+K\kappa,3/2},\ |||T''|||_{1+0.9K,1+K\kappa,3/2}\le C,
```

*and, wherever φ<sub>F</sub><sup>t</sup>, 0 ≤ t ≤ 1, is defined, with Z = Z<sup>(1)</sup>+Z′,*

```math
H_*\circ\varphi_F^1=N_0+Z+T'+\int_0^1\frac{(1-t)^K}{K!}\,T''\circ\varphi_F^t\,dt.
```

*Proof.* This is the proof of Lemma 9 of [A] with two exponents in place of one. For p = 1, …, K we define recursively

```math
Y^{(p)}=\sum_{n\ge2}\frac1{n!}\sum_{p_1+\dots+p_n=p}\mathrm{ad}_{F^{(p_1)}}\cdots\mathrm{ad}_{F^{(p_n)}}N_0+\sum_{n\ge0}\frac1{n!}\sum_{p_1+\dots+p_n=p-1}\mathrm{ad}_{F^{(p_1)}}\cdots\mathrm{ad}_{F^{(p_n)}}P_*,
```

p<sub>i</sub> ≥ 1 (finite sums in which only F<sup>(p′)</sup> with p′ < p occur; Y<sup>(1)</sup> = P<sub>\*</sub>); Z<sup>(p)</sup> is the part of Y<sup>(p)</sup> with l = 0, and F<sup>(p)</sup> is the solution of $`\sum_jv_j\partial_{\theta_j}F^{(p)}=Y^{(p)}-Z^{(p)}`$ given by Lemma 3.2. Then $`\mathrm{ad}_{F^{(p)}}N_0=\{N_0,F^{(p)}\}=-\sum_jv_j\partial_{\theta_j}F^{(p)}=Z^{(p)}-Y^{(p)}`$.

*Claim: $`Y^{(p)},Z^{(p)},F^{(p)}\inℱ_{pL_1}`$, $`|||Y^{(p)}|||_{1+0.9(p-1),\,1+(p-1)\kappa,\,\sigma}\le C`$ and $`|||F^{(p)}|||_{0.9p,\,p\kappa,\,\sigma}\le C`$ for some $`\sigma=\sigma^{(p)}\in[\frac74,2]`$.* For p = 1 this is Lemma 3.1(a) and Lemma 3.2 (1−0.1 = 0.9, 1−ϑ = κ). Let p ≥ 2, and let the claim be true for smaller indices. In the first sum the innermost term is $`\mathrm{ad}_{F^{(p_n)}}N_0=Z^{(p_n)}-Y^{(p_n)}`$ with the exponents $`(1+0.9(p_n-1),1+(p_n-1)\kappa)`$ and the range p<sub>n</sub> L<sub>1</sub>. By Lemma 3.1(b) every further operator $`\mathrm{ad}_{F^{(p_i)}}`$ adds (0.9p<sub>i</sub>,p<sub>i</sub> κ) to the exponents and p<sub>i</sub> L<sub>1</sub> to the range. So the terms of the first sum have the exponents $`(1+0.9(p-1),1+(p-1)\kappa)`$ and the range pL<sub>1</sub>. In the second sum we start with P<sub>\*</sub>, the exponents (1,1) and the range L<sub>1</sub>, and obtain the same result. The number of brackets is bounded in terms of K, so the losses in σ can be fixed in advance such that all σ<sup>(p)</sup> ≥ 7/4. Lemma 3.2 (note pL<sub>1</sub> ≤ L) gives F<sup>(p)</sup> with the exponents $`(1+0.9(p-1)-0.1,1+(p-1)\kappa-\vartheta)=(0.9p,p\kappa)`$.

Let $`F=\sum_{p\le K}F^{(p)}`$, $`Z'=\sum_{2\le p\le K}Z^{(p)}`$; the estimates for F, Z<sup>(1)</sup>, Z′ follow, and Z<sup>(1)</sup>, a part of P<sub>\*</sub>, does not depend on ξ. Apply (3.6) to $`G=N_0+P_*=H_*`$, and put $`T''=\mathrm{ad}_F^{K+1}(N_0+P_*)`$. In the finite sum insert F = ∑F<sup>(p)</sup>, and call p<sub>1</sub>+…+p<sub>n</sub>, respectively $`p_1+\dots+p_n+1`$, the order of $`\frac1{n!}\mathrm{ad}_{F^{(p_1)}}\cdots\mathrm{ad}_{F^{(p_n)}}N_0`$, respectively of the same expression with P<sub>\*</sub>. The term of order 0 is N<sub>0</sub>. For 1 ≤ p ≤ K all terms of order p occur (they have n ≤ p), and their sum is $`Y^{(p)}+\mathrm{ad}_{F^{(p)}}N_0=Z^{(p)}`$. Let T′ be the sum of the remaining terms, which have orders p > K; there are finitely many, and by the computation above a term of order p has the exponents $`(1+0.9(p-1),1+(p-1)\kappa)`$. In T″ all orders are ≥ K+1. This gives the bounds for T′, T″. Everything is real, since N<sub>0</sub>, P<sub>\*</sub> are real and the solution in Lemma 3.2 is real for real Y. ∎

### 3.5 Weights

Let W be the weight generated by $`p_j=I_j^{-s}`$ and $`q_j=g_{0,j}^2`$ in the sense of [A], Section 2.2, i.e. for sets A ⊂ Λ

```math
W(A)=\max_{j\in A}I_j^{-s}\cdot\max_{j\in A}g_{0,j}^2\ (A\ne\emptyset),\qquad W_k(A)=\max_{j\in A\cup\{k\}}\Bigl(\frac{I_k}{I_j}\Bigr)^s\cdot\max_{j\in A\cup\{k\}}\frac{g_{0,j}^2}{g_{0,k}^2}\ \ge1,
```

W(λ) = W(supp λ), $`W_k(\lambda)=W_k(\mathrm{supp}\,\lambda)`$. The smaller weights which were called W<sub>k</sub> in Section 2.1 are denoted by $`W_k^\flat(A)=\max_{j\in A\cup\{k\}}(I_k/I_j)^{s/2}`$ from now on; they are generated by $`p_j=I_j^{-s/2}`$, q<sub>j</sub> = 1. We use the quasi-norms of [A], Section 2.3,

```math
[G]_{W,\sigma}=\sum_{\lambda\ne0}|G_\lambda|^sW(\lambda)e^{s\sigma|\lambda|},\quad\langle G\rangle_{W,k,\sigma}=I_k^{-s}\sum_{\lambda\ni k}|G_\lambda|^sW_k(\lambda)e^{s\sigma|\lambda|},\quad|f|_{W,k,\sigma}=\sum_\lambda|f_\lambda|^sW_k(\lambda)e^{s\sigma|\lambda|},
```

and the following two lemmas, which are proved there. c<sub>1</sub> ∈ (0,1) and C are absolute constants.

* *([A], Lemma 1.)* Let 0 < δ ≤ 1, σ ≥ 0, let $`T(\theta,y,\xi)=(\theta+a,y+b,\xi)`$ with $`|a_k|_{W,k,\sigma},|b_k|_{W,k,\sigma}\le u_k\le c_1\delta`$ for all k. Then for all μ and j

```math
[e_\mu\circ T]_{W,\sigma}\le W(\mu)e^{s(\sigma+\delta/4)|\mu|}\ (\mu\ne0),\qquad|e_\mu\circ T|_{W,j,\sigma}\le W_j(\mu)e^{s(\sigma+\delta/4)|\mu|},\qquad(3.7)
```
```math
|e_\mu\circ T-e_\mu|_{W,j,\sigma}\le\frac C\delta\Bigl(\sum_{k\in\mathrm{supp}\,\mu}u_k\Bigr)W_j(\mu)e^{s(\sigma+\delta/2)|\mu|}.\qquad(3.8)
```

* *([A], Lemma 2.)* If 0 < δ ≤ 1 and $`\sup_k\langle F\rangle_{W,k,\sigma+\delta}\le c_1\delta^2`$, then for |t| ≤ 1 the flow $`\varphi_F^t=(\theta+a(t),y+b(t),\xi)`$ is defined on D<sub>σ</sub>, with values in D<sub>σ+δ</sub>, and

```math
|a_k|_{W,k,\sigma},|b_k|_{W,k,\sigma}\le C\delta^{-1}\langle F\rangle_{W,k,\sigma+\delta},\qquad[G\circ\varphi_F^t]_{W,\sigma}\le[G]_{W,\sigma+\delta}.\qquad(3.9)
```

(The quasi-norms of functions which depend on t contain the sum over the powers of t; so they are not increased by the integral over t in Lemma 3.3.) D<sub>σ</sub> is here the set of the (θ,y,ξ) with |Im θ<sub>j</sub>| ≤ σ, $`|y_j|,|\xi_j|\le e^\sigma`$. These lemmas hold for all weights which are generated by two positive functions on Λ.

*For U ∈ ℱ<sub>L′</sub>, a, γ ≥ 0, σ ≤ 2 we have, with constants which depend also on L′, γ,*

```math
\langle U\rangle_{W,k,\sigma}\le C(\varepsilon^ae_k^\gamma)^s|||U|||_{a,\gamma,\sigma},\qquad[U]_{W,\sigma}\le C\,|||U|||_{a,\gamma,\sigma}\sum_{k\in\Lambda}g_{0,k}^2(\varepsilon^ae_k^\gamma)^s .\qquad(3.10)
```

Indeed, if U<sub>λ</sub> ≠ 0 and λ ∋ k, then $`\max_{\mathrm{supp}\,\lambda}g_{0,j}^2\le Cg_{0,k}^2`$ by (3.3), and $`I_k^{-s}\max_{\mathrm{supp}\,\lambda}(I_k/I_j)^s=\max_{\mathrm{supp}\,\lambda}I_j^{-s}\le\sum_{j\in\mathrm{supp}\,\lambda}I_j^{-s}`$. So the first quantity is at most $`C\sum_{|j-k|\le L'}N_{j,\sigma}(U)`$, and $`e_j\le2^{L'}e_k`$. For the second one use $`W(\lambda)\le C\sum_{k\in\mathrm{supp}\,\lambda}I_k^{-s}g_{0,k}^2`$.

*From series in ξ to functions of v.* Let $`f=\sum_\alpha f_\alpha\xi^\alpha`$ and let ξ be given by (3.5). Then $`\partial_{v_i}=\tau_i^{-1}\partial_{\xi_i}=2^{m_0}g_{0,i}\partial_{\xi_i}`$. With $`g_0(\alpha)=\max_{\mathrm{supp}\,\alpha}g_{0,i}`$, g<sub>0</sub>(0) = 1, it follows that

```math
\|f\|_0\le\sum_\alpha|f_\alpha|(1+|\alpha|)g_0(\alpha),\qquad\sum_i\sup_{B_0}|\partial_{v_i}f|\le2^{m_0}\sum_\alpha|f_\alpha||\alpha|g_0(\alpha).\qquad(3.11)
```

We have $`g_0(\alpha)\le g_{0,k}W_k(\alpha)^{1/2}`$ for every k. Hence, by $`n\le1+n\le4e^{n/4}`$ and $`\sum x_\alpha\le(\sum x_\alpha^s)^{1/s}`$,

```math
\sum_\alpha|f_\alpha|(1+|\alpha|)g_0(\alpha)\le Cg_{0,k}\bigl(|f|_{W,k,\frac14}\bigr)^{1/s}\qquad(k\in\Lambda).\qquad(3.12)
```

### 3.6 Application of Theorem 3

Let B<sub>0</sub> ⊂ 𝒢<sub>N</sub><sup>1</sup>, and let $`F,Z=Z^{(1)}+Z',T',T''`$ be as in Lemma 3.3. By (3.10) $`\langle F\rangle_{W,k,3/2}\le C(\varepsilon^{0.9}e_k^\kappa)^s\le C\varepsilon^{0.09}`$, so for small ε (3.9) can be applied with σ = 11/8, δ = ⅛. We write $`\varphi_F^{1}=(\theta+a,y+b,\xi)`$, $`\varphi_F^{-1}=(\theta+\tilde a,y+\tilde b,\xi)`$; then

```math
|a_k|_{W,k,\frac{11}8},\ |b_k|_{W,k,\frac{11}8},\ |\tilde a_k|_{W,k,\frac{11}8},\ |\tilde b_k|_{W,k,\frac{11}8}\le C(\varepsilon^{0.9}e_k^\kappa)^s .\qquad(3.13)
```

*The given point.* (θ<sup>0</sup>,0) are the coordinates of z<sup>0</sup>|<sub>Λ</sub>. For ξ ∈ [−1,1]<sup>Λ</sup> let

```math
(\theta^*(\xi),y^*(\xi))=\varphi_F^{-1}(\theta^0,0,\xi),\quad\text{i.e. }\ \theta^*=\theta^0+\tilde a(\theta^0,0,\xi),\ y^*=\tilde b(\theta^0,0,\xi),\qquad S(\theta,y,\xi)=(\theta,y+y^*(\xi),\xi).
```

As θ<sup>0</sup> is real, (3.13) shows

```math
|\theta_k^*-\theta_k^0|_{W,k,\frac{11}8},\ |y_k^*|_{W,k,\frac{11}8}\le C(\varepsilon^{0.9}e_k^\kappa)^s .\qquad(3.14)
```

Let

```math
T=T'+\int_0^1\frac{(1-t)^K}{K!}T''\circ\varphi_F^tdt,\qquad H_0=H_*\circ\varphi_F^1\circ S=N_0\circ S+Z\circ S+T\circ S,
```

without the monomials in ξ only. By (3.7), (3.9), (3.10), $`g_{0,k}^2\le Ce_k^{-2\vartheta}`$ and K ≥ 80, Kκ ≥ 40

```math
[T\circ S]_{W,\frac54}\le[T]_{W,\frac{11}8}\le[T']_{W,\frac32}+[T'']_{W,\frac32}\le C\sum_ke_k^{-2\vartheta}\bigl(\varepsilon^{1+0.9K}e_k^{1+K\kappa}\bigr)^s\le C\varepsilon^7\sum_ke_k^{\vartheta}\le C\varepsilon^7,\qquad(3.15)
```

because $`(1+K\kappa)s-2\vartheta\ge4.1-2\ge\vartheta`$.

N<sub>0</sub>∘S is $`\sum_jv_jI_jy_j`$ up to a function of ξ. $`Z\circ S=Z(y+y^*(\xi),\xi)`$ does not depend on θ; its part of degree one in y is $`\sum_j\hat\zeta_j(\xi)I_jy_j`$ with $`\hat\zeta_j(\xi)=I_j^{-1}(\partial_{y_j}Z)(y^*(\xi),\xi)`$. So H<sub>0</sub> has the form required in Theorem 3, with

```math
\omega_j^{(0)}=v_j+\hat\zeta_j,\quad R_0=(T\circ S)_{\le1}\text{ (without monomials in }\xi\text{ only)},\quad Q_0=(Z\circ S)_{\ge2}+(T\circ S)_{\ge2}.
```

We put $`𝖾_j=I_j^{-1}(\partial_{y_j}Z^{(1)})(0)`$ and $`\zeta_j=\hat\zeta_j-𝖾_j`$, and we verify the hypotheses of Theorem 3 with p<sub>j</sub> = 1 for all j, if ε is small; in particular ε<sub>0</sub> is chosen such that m<sub>0</sub> ≥ m<sub>\*</sub> with the constant of Theorem 3. $`\tau_j\le2^{-m_0}`$ holds by definition, and the numbers g<sub>0,j</sub> of (3.3) are those of Section 2.1.

*(H1).* Let $`f_j=I_j^{-1}\partial_{y_j}Z^{(1)}`$, a function of y only. By (3.10) and Lemma 3.3 $`|f_j|_{W,j,\frac54}\le C\langle Z^{(1)}\rangle_{W,j,\frac32}\le C(\varepsilon e_j)^s`$, and its monomials contain only variables with index at a distance ≤ L′ from j. For such indices k the right hand side of (3.14) is at most $`C(\varepsilon^{0.9}e_j^\kappa)^s`$. So (3.8) (with T = S, δ = ¼, σ = 1, and then y = 0) gives $`|f_j(y^*(\xi))-f_j(0)|_{W,j,1}\le C(\varepsilon^{0.9}e_j^\kappa)^s(\varepsilon e_j)^s`$. Similarly, by (3.7), $`|I_j^{-1}(\partial_{y_j}Z')(y^*(\xi),\xi)|_{W,j,1}\le C\langle Z'\rangle_{W,j,\frac32}\le C(\varepsilon^{1.9}e_j^{1+\kappa})^s`$. Together

```math
|\zeta_j|_{W,j,1}\le C(\varepsilon^{1.9}e_j^{1+\kappa})^s,\qquad|\hat\zeta_j(\xi)|\le C\varepsilon e_j\quad(\xi\in[-1,1]^\Lambda).\qquad(3.16)
```

By (3.11), (3.12) and $`g_{0,j}\le Ce_j^{-\vartheta}`$, $`2^{m_0}\le\varepsilon^{-1/5}`$: $`\sum_i\sup|\partial_{v_i}\zeta_j|\le C2^{m_0}g_{0,j}\varepsilon^{1.9}e_j^{1+\kappa}\le C\varepsilon^{1.7}\le\frac14`$.

*(H2), (H3).* Let G be a series in (θ,y,ξ). By (3.11) $`\|G_{l,m}\|_0^s\le C\sum_\alpha|G_{l,m,\alpha}|^sg_0(\alpha)^se^{s|\alpha|/4}`$. For k ∈ supp(l,m) we have $`I_k^{-s}W_k^\flat(l,m)\le\max_{\mathrm{supp}(l,m)}I_j^{-s}`$, and $`g_0(l)g_0(\alpha)^s\le\max_{\mathrm{supp}\,\lambda}g_{0,j}^2`$ for λ = (l,m,α). Hence

```math
[\![G]\!]_{0,1}\le C[G]_{W,\frac54}.
```

With (3.15) this gives $`[\![R_0]\!]_{0,1}\le C\varepsilon^7\le2^{-m_0/2}`$, and the contribution of T∘S to [[Q<sub>0</sub>]]<sub>0,1</sub> is at most Cε<sup>7</sup>. (Z∘S)<sub>≥2</sub> contains only monomials with l = 0. Let k ∈ supp m. Since S replaces y<sub>j</sub> by y<sub>j</sub>+y<sub>j</sub><sup>\*</sup>(ξ), the monomials y<sup>m</sup> ξ<sup>α</sup> of Z∘S come only from monomials e<sub>μ</sub> of Z with k ∈ supp μ. As $`W_k^\flat(m)g_0(\alpha)^s\le g_{0,k}^sW_k(m,\alpha)`$, (3.7) and (3.10) show

```math
[\![(Z\circ S)_{\ge2}]\!]_{0,1}\le C\sup_kg_{0,k}^s\langle Z\rangle_{W,k,\frac32}\le C\sup_k\bigl(g_{0,k}\varepsilon e_k\bigr)^s\le C\varepsilon^s\sup_ke_k^{\kappa s}\le C\varepsilon^{0.1} .
```

As $`2^{-0.4m_0}\ge\varepsilon^{0.08}`$, (H3) holds.

*(H4).* θ<sup>\*</sup> is given by a power series in ξ which converges absolutely for |ξ<sub>j</sub>| ≤ e, and $`\tau_j2^{m_0}=g_{0,j}^{-1}`$. By (3.11), (3.12), (3.14) $`\tau_j\sum_i\sup|\partial_{v_i}\theta_j^*|\le g_{0,j}^{-1}\cdot Cg_{0,j}\varepsilon^{0.9}e_j^\kappa\le\frac1{16}`$.

So for every box B<sub>0</sub> ⊂ 𝒢<sub>N</sub><sup>1</sup> Theorem 3 provides a set 𝐆(B<sub>0</sub>) with $`ℙ(𝐆(B_0)\mid B_0)\ge1-2^{-0.07m_0}\ge1-2\varepsilon^{0.014}`$. Let 𝒢<sub>N</sub>′ be the union of these sets, and for v ∈ 𝒢<sub>N</sub>′ let ω<sup>(N)</sup>(v), $`𝐊(\theta)=(\theta+A(\theta),z+B(\theta))`$, 𝗑<sup>\*</sup> be the objects of Theorem 3.

### 3.7 Non-resonance

This is as in [A], Section 5.6. For each $`l\inℤ^J_{\rm fin}\setminus\{0\}`$ choose n<sub>l</sub> ∈ ℕ<sub>0</sub> such that

```math
|l|\le2^{m_{n_l}},\qquad2^{-m_{n_l}}\le\min_{\mathrm{supp}\,l}\tau_j,\qquad\sum_l8\cdot2^{-m_{n_l}}\le\varepsilon,
```

and put $`t_l=2^{-2m_{n_l}}>0`$. These choices depend on z<sup>0</sup>, ε and the data, but not on N and v. Let 𝒢<sub>N</sub> be the set of the v ∈ 𝒢<sub>N</sub>′ with $`|l\cdot\omega^{(N)}(v)|>t_l`$ for all l ≠ 0 with supp l ⊂ Λ<sub>N</sub>. By Theorem 3(d), Section 3.3 and the last estimate

```math
ℙ(𝒢_N)\ge1-C\varepsilon^{1/10}-2\varepsilon^{0.014}-\varepsilon\ge1-C\varepsilon^{1/100}.\qquad(3.17)
```

### 3.8 The torus through the given point

Let v ∈ 𝒢<sub>N</sub>; all functions are taken at this parameter value. φ<sub>F</sub><sup>1</sup> and S preserve $`\sum_kI_kdy_k\wedge d\theta_k`$. So by Theorem 3(a) $`t\mapsto\varphi_F^1\circ S\circ𝐊(\theta+t\omega^{(N)})`$ is a solution of the equations of H<sub>\*</sub> for every θ, and by Theorem 3(b)

```math
\varphi_F^1\circ S\circ𝐊(𝗑^*)=\varphi_F^1(\theta^*,y^*)=(\theta^0,0).\qquad(3.18)
```

For functions f of θ let $`|f|^\flat_{k,\sigma}=\sum_lW_k^\flat(l)|f_l|^se^{s\sigma|l|}`$. We have W<sub>k</sub><sup>♭</sup> ≤ W<sub>k</sub>, and for ξ ∈ [−1,1]<sup>Λ</sup> the quasi-norms of the functions a<sub>k</sub>(·,·,ξ), b<sub>k</sub>(·,·,ξ) with the weight W<sup>♭</sup> are not larger than those in (3.13). By Theorem 3(c) (with p<sub>j</sub> = 1), (3.14) and $`2^{-0.2m_0}\le2\varepsilon^{0.04}`$

```math
|A_k|^\flat_{k,\frac12},\ |z_k+y_k^*+B_k|^\flat_{k,\frac12}\le2\varepsilon^{0.04}+2^{-0.26m_0}+C\varepsilon^{0.09}\le C\varepsilon^{0.04}.
```

By (3.13) and (3.7) for the weight W<sup>♭</sup> (with σ = δ = ½, the substitution $`(\theta,y)\mapsto(\theta+A(\theta),y+z+y^*+B(\theta))`$, and then y = 0) we have $`\varphi_F^1\circ S\circ𝐊(\theta)=(\theta+\hat A(\theta),\hat B(\theta))`$ with

```math
|\hat A_k|^\flat_{k,\frac12},\ |\hat B_k|^\flat_{k,\frac12}\le C\varepsilon^{0.04}.
```

In the original variables (3.2) the solutions are $`K^{(N)}(\theta+t\omega^{(N)})`$ with

```math
K_k^{(N)}(\theta)=I_k^{1/2}(1+\varrho\hat B_k)^{1/2}e^{-\mathrm i(\theta_k+\hat A_k)}=:I_k^{1/2}e^{-\mathrm i\theta_k}\bigl(1+g_k^{(N)}(\theta)\bigr),
```

and, as |·|<sup>♭</sup><sub>k,σ</sub> is submultiplicative ([A], (2.4)), the power series of (1+x)<sup>1/2</sup> and e<sup>x</sup> give the first of the following statements; the second one is (3.18), and the third one follows from Theorem 3(d), (3.16) and $`2^{-5m_0}\le2^5\varepsilon`$:

```math
\sum_l|g_{k,l}^{(N)}|^s\,W_k^\flat(l)\,e^{s|l|/2}\le C\varepsilon^{0.04}\quad(k\in\Lambda_N),\qquad K^{(N)}(𝗑^{(N)})=z^0|_{\Lambda_N},\qquad|\omega_j^{(N)}-v_j|\le C\varepsilon\quad(j\in\Lambda_N),\qquad(3.19)
```

where 𝗑<sup>(N)</sup> = 𝗑<sup>\*</sup> is the point of Theorem 3(b).

## 4. Infinite volume: proof of Theorem 1, Corollary 1 and Proposition 1

### 4.1 The limit

For v ∈ [0,1]<sup>J</sup> let v|<sub>N</sub> be the restriction to Λ<sub>N</sub>, and let 𝒢 = 𝒢(z<sup>0</sup>) be the set of all v with v|<sub>N</sub>∈ 𝒢<sub>N</sub> for infinitely many N. It is a Borel set, and by (3.17) $`ℙ(𝒢)\ge\limsup_Nℙ(𝒢_N)\ge1-C\varepsilon^{1/100}`$.

Fix v ∈ 𝒢. For the N with v|<sub>N</sub>∈ 𝒢<sub>N</sub> we regard g<sub>j</sub><sup>(N)</sup> as functions on 𝕋<sup>J</sup>, with the coefficients g<sup>(N)</sup><sub>j,l</sub>, l ∈ ℤ<sup>J</sup><sub>fin</sub> (zero if supp l ⊄ Λ<sub>N</sub>), and 𝗑<sup>(N)</sup> as a point of 𝕋<sup>J</sup> (with the components 0 outside of Λ<sub>N</sub>). By (3.19) and a diagonal argument there is a sequence N<sub>1</sub> < N<sub>2</sub> < … of such N, along which

```math
g_{j,l}^{(N)}\to g_{j,l},\qquad\omega_j^{(N)}\to\omega_j,\qquad𝗑_j^{(N)}\to𝗑_j\ \text{ in }𝕋\qquad\text{for all }j\in J,\ l\inℤ^J_{\rm fin}.
```

By Fatou's lemma

```math
\sum_l|g_{j,l}|^s\,W_j^\flat(l)\,e^{s|l|/2}\le C\varepsilon^{0.04}\qquad(j\in J).\qquad(4.1)
```

Let j ∈ J and X > 0. The set $`ℒ_X=\{l:W_j^\flat(l)e^{s|l|/4}\le X\}`$ is finite, since $`W_j^\flat(l)\ge(I_j/I_i)^{s/2}`$ for i ∈ supp l, and I<sub>i</sub> → 0 for |i| → ∞ (Section 3.1). By $`\sum x_l\le(\sum x_l^s)^{1/s}`$ and (3.19)

```math
\sum_{l\notinℒ_X}|g_{j,l}^{(N)}|e^{|l|/4}\le\Bigl(\sum_{l\notinℒ_X}|g_{j,l}^{(N)}|^se^{s|l|/4}\Bigr)^{1/s}\le\Bigl(\frac{C\varepsilon^{0.04}}X\Bigr)^{1/s}
```

uniformly in N, and the same is true for g<sub>j,l</sub>. Hence $`g_j^{(N_i)}\to g_j:=\sum_lg_{j,l}e^{\mathrm il\cdot\theta}`$ uniformly on 𝕋<sup>J</sup>, and g<sub>j</sub> is continuous. Put $`K_j(\theta)=I_j^{1/2}e^{-\mathrm i\theta_j}(1+g_j(\theta))`$.

### 4.2 Proof of Theorem 1

*(i)* That K(θ+tω) is a solution of (1.1) for every θ ∈ 𝕋<sup>J</sup> is shown as in [A], Section 6.2: if B(j,2R) ⊂ Λ<sub>N</sub>, the j-th equation of H<sup>(N)</sup> is the j-th equation of (1.1); $`K_j^{(N_i)}(\theta+t\omega^{(N_i)})\to K_j(\theta+t\omega)`$ locally uniformly in t, because $`g_j^{(N_i)}\to g_j`$ uniformly, the Fourier series of g<sub>j</sub> is absolutely convergent, and ω<sup>(N<sub>i</sub>)</sup> → ω componentwise; so one can pass to the limit in the integrated equations, whose right hand sides are polynomials in finitely many variables. By the uniform convergence and $`𝗑^{(N_i)}\to𝗑`$

```math
K_j(𝗑)=\lim_iK_j^{(N_i)}(𝗑^{(N_i)})=z_j^0\qquad(j\in J).
```

*Uniqueness.* Let z, z′ be two solutions of (1.1) on an interval [−τ,τ] with z(0) = z′(0) and $`|z_j(t)|,|z_j'(t)|\le X`$ for all j, t. The right hand side of the j-th equation is a polynomial whose degree, number of variables and coefficients are bounded independently of j. So $`u(t)=\sup_j|z_j(t)-z_j'(t)|\le2X`$ satisfies $`u(t)\le C(X)\int_0^{|t|}u(\pm t')dt'`$, hence u = 0. So K(𝗑+tω) is *the* solution with the initial value z<sup>0</sup> in the class of functions which are bounded in j, locally uniformly in t.

*(ii)* follows from (3.19) and $`|l\cdot\omega|=\lim|l\cdot\omega^{(N_i)}|\ge t_l>0`$.

*(iii)* From (4.1), W<sub>j</sub><sup>♭</sup> ≥ 1 and $`\sum x_l\le(\sum x_l^s)^{1/s}`$ we get $`\sum_l|g_{j,l}|e^{|l|/2}\le(C\varepsilon^{0.04})^{10}=C'\varepsilon^{2/5}`$; and $`\bigl||1+g_j|^2-1\bigr|\le2|g_j|+|g_j|^2`$.

*(iv), (v)* follow from (ii) and (iii) as in [A], Section 6.2. (Injectivity: if K(θ) = K(θ′) and d<sub>j</sub> is the distance of θ<sub>j</sub>−θ<sub>j</sub>′ to 2πℤ, then $`\frac2\pi d_j\le|e^{-\mathrm i(\theta_j-\theta_j')}-1|\le2|g_j(\theta)-g_j(\theta')|\le C\varepsilon^{2/5}\sup_id_i`$, so θ = θ′ for small ε. The orbits are dense by Kronecker's theorem. For small ε |ω<sub>i</sub>| ≤ 5/4, so $`|e^{\mathrm itl\cdot\omega}|\le e^{|l|/2}`$ for |Im t| ≤ ⅓.) ∎

### 4.3 Proof of Corollary 1

*Scaling.* Let λ ≥ 1 and z = λz̃. If $`P=\sum_{q=2r+2}^DP^{(q)}`$ is the decomposition into homogeneous parts, then (1.1) is equivalent to

```math
\mathrm i\dot{\tilde z}_j=v_j\tilde z_j+\tilde\varepsilon\,\partial\tilde P/\partial\bar z_j(\tilde z),\qquad\tilde\varepsilon=\varepsilon\lambda^{D-2},\quad\tilde P=\sum_q\lambda^{q-D}P^{(q)}\in𝒫.\qquad(4.2)
```

*One fixed datum.* Let z<sup>0</sup> ∈ ℂ<sup>J</sup>, z<sub>j</sub><sup>0</sup> ≠ 0 for all j, $`I_j=|z_j^0|^2`$, $`S_0(z^0)=\sum_j(M_j^{r+1}/I_j)^\vartheta\in(0,\infty]`$. If S<sub>0</sub> < ∞, let $`\lambda=\max(1,S_0^{1/(2r\vartheta)})`$ and $`\tilde z^0=\lambda^{-1}z^0`$. Then $`\sum_j\tilde I_j^{r\vartheta}\le\sum_j(\tilde M_j^{r+1}/\tilde I_j)^\vartheta=\lambda^{-2r\vartheta}S_0\le1`$; so z̃<sup>0</sup> satisfies (1.2) with C<sub>0</sub> = 1, in particular Ĩ<sub>j</sub> ≤ 1. Let ε<sub>0</sub> and C be the numbers of Theorem 1 for C<sub>0</sub> = 1. If $`\varepsilon\lambda^{D-2}\le\varepsilon_0`$, then by Theorem 1 the assertions (i)–(v), with ε̃ in place of ε, hold for all v outside of a set of probability at most $`C(\varepsilon\lambda^{D-2})^{1/100}`$. (In (iii) the relative errors do not depend on the scaling.) If $`\lambda^{D-2}\le\varepsilon^{-1/2}`$, then ε̃ ≤ ε<sup>1/2</sup>, and for small ε the error in (iii) is at most ε<sup>1/6</sup>.

*Measurability.* Let 𝒜<sub>ε</sub> be the set of all $`(v,z^0)\in[0,1]^J\timesℂ^J`$, z<sub>j</sub><sup>0</sup> ≠ 0 for all j and $`\sup_j|z_j^0|<\infty`$, for which there are ω ∈ ℝ<sup>J</sup>, 𝗑 ∈ 𝕋<sup>J</sup> and g = (g<sub>j,l</sub>) with

```math
\sup_j\sum_l|g_{j,l}|e^{|l|/2}\le\varepsilon^{1/6},\quad|\omega_j-v_j|\le\varepsilon^{1/3}\ (j\in J),\quad l\cdot\omega\ne0\ (l\inℤ^J_{\rm fin}\setminus\{0\}),\quad K(𝗑)=z^0,\qquad(4.3)
```

such that t ↦ K(θ+tω) is a solution of (1.1) for all θ ∈ 𝕋<sup>J</sup>, $`K_j(\theta)=|z_j^0|e^{-\mathrm i\theta_j}(1+\sum_lg_{j,l}e^{\mathrm il\cdot\theta})`$. By continuity it is sufficient to demand the integrated equations for a countable dense set of (θ,t). So all these conditions define a Borel set in the Polish space of all (v,z<sup>0</sup>,ω,𝗑,g) (for g we take the countable product over j of the separable Banach spaces with the norms $`\sum_l|g_{j,l}|e^{|l|/2}`$). 𝒜<sub>ε</sub> is its projection, hence an analytic set, and therefore measurable with respect to the completion of ℙ×𝐦 for every Borel probability measure 𝐦 on ℂ<sup>J</sup>. For small ε (iv) and (v) follow from the other conditions. So, up to the null set of the unbounded data, the set of the z<sup>0</sup> with an ε<sup>1/6</sup>-regular solution is for every v the section of an analytic set (defined like 𝒜<sub>ε</sub>, with $`|\omega_j-v_j|\le\varepsilon^{1/6}`$), hence measurable with respect to the completion of 𝐦.

*(a)* For j ∈ J

```math
𝔼\Bigl(\frac{M_j^{r+1}}{I_j}\Bigr)^\vartheta\le Cw_j^{-Mr\vartheta}\sum_{|i-j|\le2R}𝔼\,\frac{|x_i|^{2(r+1)\vartheta}}{|x_j|^{2\vartheta}}\le Cw_j^{-Mr\vartheta},
```

since for i ≠ j the expectation is the product of two finite numbers, and for i = j it is 𝔼|x<sub>j</sub>|<sup>2rϑ</sup>. As Mrϑ > d, 𝔼S<sub>0</sub> < ∞. Let $`p=\min(\frac1{200},\frac{r\vartheta}{D-2})`$. By the first two steps, if ε is small,

```math
(ℙ\times𝐦)(𝒜_\varepsilon^c)\le𝐦(\lambda^{D-2}>\varepsilon^{-1/2})+C\,\varepsilon^{1/200}\le\varepsilon^{p}\,𝔼\lambda^{2p(D-2)}+C\varepsilon^{1/200}\le C\varepsilon^{p},
```

because 2p(D−2) ≤ 2rϑ and so $`\lambda^{2p(D-2)}\le1+S_0`$. Let c<sub>3</sub> = p/2. By Fubini's theorem and Markov's inequality $`ℙ\{v:𝐦\{z^0:(v,z^0)\notin𝒜_\varepsilon\}>\varepsilon^{c_3}\}\le C\varepsilon^{c_3}`$. For (v,z<sup>0</sup>) ∈ 𝒜<sub>ε</sub> the solution with the initial value z<sup>0</sup> is K(𝗑+tω), and (4.3) gives the assertions, since for small ε the proofs of (iv) and (v) use only (4.3), and the uniqueness in (i) uses only that z<sup>0</sup> is bounded. (If S<sub>0</sub>(z<sup>0</sup>) < ∞, then z<sup>0</sup> is bounded, because $`I_j^r\le M_j^{r+1}/I_j\le S_0^{1/\vartheta}`$.)

*(b)* If A > 0 and $`z=A^{1/2}\hat z`$, then $`\mathrm i\dot z_j=v_jz_j+\partial P/\partial\bar z_j(z)`$ is equivalent to the system for ẑ with ε = A<sup>r</sup> and the function $`\sum_qA^{q/2-r-1}P^{(q)}`$ in place of P, which belongs to 𝒫 if A ≤ 1. So (a) can be applied with $`\varepsilon_i=A_i^r=2^{-ri}`$. As $`\sum_i\varepsilon_i^{c_3}<\infty`$, the lemma of Borel and Cantelli gives both assertions: for almost every (v,z<sup>0</sup>) we have $`(v,z^0)\in𝒜_{\varepsilon_i}`$ for all large i (with the functions P which belong to A<sub>i</sub>), and for almost every v the 𝐦-measure of the exceptional z<sup>0</sup> is at most ε<sub>i</sub><sup>c<sub>3</sub></sup> for all large i. ∎

### 4.4 Proof of Proposition 1

*One pair.* Let i ∈ J<sub>0</sub>, a = z<sub>i</sub>, b = z<sub>i′</sub>, Δ = v<sub>i</sub>−v<sub>i′</sub>. The equations (1.1) for a, b are

```math
\mathrm i\dot a=v_ia+\varepsilon N^rb+\varepsilon rN^{r-1}(a\bar b+\bar ab)a,\qquad\mathrm i\dot b=v_{i'}b+\varepsilon N^ra+\varepsilon rN^{r-1}(a\bar b+\bar ab)b,\qquad N=|a|^2+|b|^2.
```

N is constant; so the solution exists for all times and is unique. Let N > 0, $`X+\mathrm iY=2a\bar b/N`$, $`S=(|a|^2-|b|^2)/N`$ and A = 2εN<sup>r</sup>. Then $`X^2+Y^2+S^2=1`$ and

```math
\dot X=\Delta Y,\qquad\dot Y=-\Delta X+AS,\qquad\dot S=-AY .
```

This is a rotation of the vector (X,Y,S) about the axis $`n=\Omega^{-1}(A,0,\Delta)`$ with the angular velocity $`\Omega=(A^2+\Delta^2)^{1/2}`$. (Hence $`\int_0^t(a\bar b+\bar ab)\,dt'`$ is the sum of a linear and of a 2π/Ω-periodic function. If the corresponding phase factor is split off, the equations for a, b become linear with constant coefficients and with the frequencies $`\frac12(v_i+v_{i'}\pm\Omega)`$. So a and b are quasi-periodic with at most two basic frequencies.) Let p be the component of the initial vector which is orthogonal to n. The third unit vector has the distance A/Ω from the line ℝn. So S(t) is the sum of a constant and of $`|p|\frac A\Omega\cos(\Omega t+\varphi)`$ for some φ, and there is t ∈ [0,2π/Ω] with $`|S(t)-S(0)|\ge|p|A/\Omega`$.

From now on (X,Y,S) is the initial vector. Let 𝗍 = Δ/A. Then $`A/\Omega=(1+𝗍^2)^{-1/2}`$ and

```math
|p|^2=1-\frac{(X+𝗍S)^2}{1+𝗍^2}=Y^2+\frac{(𝗍X-S)^2}{1+𝗍^2}.
```

As $`|a|^2=\frac12N(1+S)`$ and $`2\pi/\Omega\le2\pi/A=\pi/(\varepsilon N^r)`$, we get for |𝗍| ≤ 1

```math
\sup_{0\le t\le\pi/(\varepsilon N^r)}\bigl||a(t)|^2-|a(0)|^2\bigr|\ge\tfrac12N\,\alpha(𝗍),\qquad\alpha(𝗍):=\bigl(\tfrac12Y^2+\tfrac14(𝗍X-S)^2\bigr)^{1/2}.\qquad(4.4)
```

*The set $`𝒯=\{𝗍\in[-1,1]:\alpha(𝗍)\ge\frac18\}`$ has at least the length 1.* If Y<sup>2</sup> ≥ 1/32, then 𝒯 = [−1,1]. Otherwise $`X^2+S^2\ge\frac{31}{32}`$, and |𝗍X−S| < ¼ for 𝗍 ∈ [−1,1]∖𝒯. If |X| ≥ ½, these 𝗍 are contained in an interval of the length 1/(2|X|) ≤ 1. If |X| < ½, then |S| > 0.84 and |𝗍X−S| > 0.34, so there are none.

*(a)* Let ε<sub>k</sub> = (⅞)<sup>k</sup>, k ≥ 0. For i ∈ J<sub>1</sub> with N<sub>i</sub> > 0 let 𝒯<sub>i</sub> be the set 𝒯 for the initial vector of the pair z<sub>i</sub>, z<sub>i′</sub>; it does not depend on ε and v. Let $`A_{i,k}=2\varepsilon_kN_i^r`$, and let E<sub>i,k</sub> be the event $`(v_i-v_{i'})/A_{i,k}\in𝒯_i`$. The difference v<sub>i</sub>−v<sub>i′</sub> has the density 1−|x| on [−1,1]. For all but finitely many i ∈ J<sub>1</sub> we have A<sub>i,k</sub> ≤ ½ for all k; then $`ℙ(E_{i,k})\ge\frac12A_{i,k}=\varepsilon_kN_i^r`$. For fixed k the events E<sub>i,k</sub>, i ∈ J<sub>1</sub>, are independent. By the second lemma of Borel and Cantelli, for almost every v and for every k ≥ 1 infinitely many of them occur.

Let v be of this kind, ε ∈ (0,1], and let k ≥ 1 be such that $`\varepsilon_k<\varepsilon\le\varepsilon_{k-1}`$. If E<sub>i,k</sub> occurs, then $`𝗍:=(v_i-v_{i'})/A_{i,k}\in𝒯_i`$, and for the system with the coupling constant ε the quotient Δ/A of the pair i is 𝗍′ = 𝗍 ε<sub>k</sub>/ε. So |𝗍′| ≤ 1 and $`|𝗍-𝗍'|\le1-\varepsilon_k/\varepsilon\le\frac18`$. The function α has the Lipschitz constant ½|X| ≤ ½, hence $`\alpha(𝗍')\ge\frac18-\frac1{16}=\frac1{16}`$, and (4.4) gives the assertion for this i.

*(b)* Let χ<sub>i</sub> be the indicator function of the event $`|x_i|^2+|x_{i'}|^2\le X_0`$, where X<sub>0</sub> is so large that $`\inf_{i\in J_0}𝔼(|x_i|^{2r}\chi_i)>0`$. (For identically distributed x<sub>j</sub> the expectation does not depend on i. Under the moment conditions $`ℙ(|x_i|^2<\delta)\le C\delta^\vartheta`$ and $`ℙ(|x_i|^2+|x_{i'}|^2>X_0)\le CX_0^{-(r+1)}`$, so that $`𝔼(|x_i|^{2r}\chi_i)\ge\frac12\delta^r`$ for small δ and large X<sub>0</sub>.) Let J<sub>1</sub> be the set of the i ∈ J<sub>0</sub> with x<sub>i</sub> ≠ 0 and χ<sub>i</sub> = 1. As $`\frac12w_i\le w_{i'}\le2w_i`$, $`N_i\le(w_i/2)^{-M}X_0\to0`$ for i ∈ J<sub>1</sub>, |i| → ∞. Moreover

```math
\sum_{i\in J_1}N_i^r\ge\sum_{i\in J_0}w_i^{-Mr}|x_i|^{2r}\chi_i .
```

The right hand side is a sum of independent non-negative random variables which are bounded by X<sub>0</sub><sup>r</sup>, and the sum of their expectations is infinite, because Mr ≤ d. So it is almost surely infinite: the variance of a partial sum is at most X<sub>0</sub><sup>r</sup> times its expectation, and Chebyshev's inequality can be applied. Therefore almost every z<sup>0</sup> satisfies the hypothesis of (a) with this J<sub>1</sub>. Let G be the set of all (v,z<sup>0</sup>) for which for every k ≥ 1 the event E<sub>i,k</sub> occurs for infinitely many $`i\in J_1=J_1(z^0)`$. It is a Borel set: i ∈ J<sub>1</sub> is a Borel condition on z<sup>0</sup>, on {N<sub>i</sub> > 0} the number N<sub>i</sub> and the initial vector of the pair i are continuous functions of z<sup>0</sup>, and α(𝗍) is a continuous function of 𝗍 and of this vector. By the proof of (a) $`ℙ\{v:(v,z^0)\in G\}=1`$ for almost every z<sup>0</sup>; as v is independent of z<sup>0</sup>, G has probability 1 by Fubini's theorem. For (v,z<sup>0</sup>) ∈ G the proof of (a) gives the assertion for every ε ∈ (0,1], because $`0<|z_i^0|^2\le N_i`$ for i ∈ J<sub>1</sub>. ∎

## 5. The Schrödinger equation: proof of Theorem 2

We use the notation of [B]; the numbers of formulas and sections in this section are those of [B], except for (D.1) and (D.2), and "Theorem 3" is Theorem 3 of the present text; in the proof of Corollary 2 below "Theorem 2" and "Corollary 1" are those of the present text, if nothing else is said. Let $`I_j=|q_j'^0|^2`$, so (1.3) of [B] is satisfied, and write $`q_j'^0=I_j^{1/2}e^{-\mathrm i\theta_j^0}`$.

*The truncated systems.* Section 5.1 of [B] does not change. In the coordinates (5.2) of [B] the point $`(q_j'^0)_{j\le N}`$ is (θ<sup>0</sup>,0). The boxes, the number m<sub>0</sub>, and R<sub>0</sub>, Q<sub>0</sub> are those of [B]; μ<sub>0</sub> is chosen so small that m<sub>0</sub> ≥ m<sub>\*</sub> with the constant m<sub>\*</sub> of the present Theorem 3 (so μ<sub>0</sub> may be smaller than in [B]); by Lemma 5.1 and the choice of m<sub>0</sub> there the hypotheses (H1), (H2), (H3) are satisfied with 𝖾<sub>j</sub> = j<sup>2</sup>, p<sub>j</sub> = j. ((H1) of the present Theorem 3 is (H1) of [B]; (H2) and (H3) are the same.) We apply Theorem 3, with the constant function θ<sup>\*</sup> = θ<sup>0</sup>, so that (H4) is trivial, in place of Theorem 2 of [B]. As its measure estimates are the same, the sets 𝒢<sub>N</sub>′, 𝒢<sub>N</sub> can be defined as in Section 5.2 of [B], and $`ℙ(𝒱_N\setminus𝒢_N)\le C|\mu|^{0.014}`$.

Let v ∈ 𝒢<sub>N</sub>, let $`𝐊(\theta)=(\theta+A(\theta),z+B(\theta))`$, 𝗑<sup>\*</sup> be as in Theorem 3, and

```math
𝐪'_j(\theta)=I_j^{1/2}\bigl(1+\varsigma(z_j+B_j(\theta))\bigr)^{1/2}e^{-\mathrm i(\theta_j+A_j(\theta))}=I_j^{1/2}e^{-\mathrm i\theta_j}(1+g_j(\theta)),\quad𝐪=\Xi(𝐪'),\quad\hat I_j=I_j(1+\varsigma z_j).\qquad\text{(D.1)}
```

By Theorem 3(b) and (c), and by $`2^{-m_0}\le C|\mu|^{1/5}`$ ((5.7) of [B])

```math
𝐪_j'(𝗑^*)=q_j'^0\quad(j\le N),\qquad|\hat I_j/I_j-1|\le2^{-2.6m_0}\le C|\mu|^{1/2}.\qquad\text{(D.2)}
```

The constant family z has $`|z|^\circ_{1/2}=\sup_k|z_k|^s\le2^{-0.26m_0}`$ (for l = 0, m = 0 all weights are equal to 1). So we have again $`|g|^\circ_{1/2}\le C2^{-0.2m_0}`$, and (5.10) of [B] holds. *Proposition 5.2 of [B] holds for these functions with Î<sub>j</sub> in place of I<sub>j</sub> in (e).* Indeed, the proofs of (a)–(d) use only (5.10), Theorem 2(a), (c), (d) of [B], which are contained in Theorem 3, and |z<sub>j</sub>+B<sub>j</sub>| ≤ 1. For (e) we have in the last formula of the proof, by Theorem 3(e),

```math
\int_{\gamma_j}𝐪'^*\alpha'=\varsigma\int_{\gamma_j}𝐊^*\alpha_0+\sum_kI_k\int_{\gamma_j}d(\theta_k+A_k)=2\pi(\varsigma I_jz_j+I_j)=2\pi\hat I_j.
```

By (D.2) one can write Î<sub>j</sub> in place of I<sub>j</sub> also in (d), and in all other assertions of Theorem 1 of [B].

*The limit N → ∞.* Section 6 of [B] does not change, if we choose the subsequence such that also Î<sub>j</sub><sup>(N)</sup> and the points 𝗑<sup>\*(N)</sup> ∈ 𝕋<sup>ℕ</sup> (with the components 0 for j > N) converge, to Î<sub>j</sub> and 𝗑. As $`𝐪_j'^{(N)}\to𝐪'_j`$ uniformly on 𝕋<sup>ℕ</sup> along the subsequence (Section 6.4 of [B]), (D.2) gives 𝐪′(𝗑) = q′<sup>0</sup>, hence 𝐪(𝗑) = Ξ(q′<sup>0</sup>) and $`𝒦(𝗑)=\sum_j\Xi_j(q'^0)\psi_j=u^0`$. The function 𝒦(𝗑+tω) is a solution of (1.2) of [B], and it is the only one with this initial value in the class which is named after Theorem 2 in Section 1.4 of the present text (Gronwall's lemma in L<sup>2</sup>(0,π)). Theorem 2 is proved. ∎

*Proof of Corollary 2.* Let 𝒴<sub>μ</sub> be the set of all (v,q′<sup>0</sup>) such that q′<sup>0</sup> satisfies (1.5) of the present text and v belongs to the set 𝒢(q′<sup>0</sup>) which was constructed above, i.e. $`(v_1,\dots,v_N)\in𝒢_N`$ for infinitely many N. For these (v,q′<sup>0</sup>) all assertions of Theorem 2 hold. 𝒴<sub>μ</sub> is a Borel set, for the same reasons as in the proof of Corollary 2 of [B] (Section 7 there): the normal form, m<sub>0</sub>, the boxes and the numbers n<sub>i</sub>, γ<sub>i</sub> do not depend on q′<sup>0</sup>; the coefficients of H<sub>0</sub> and their derivatives with respect to v are continuous functions of $`(v_1,\dots,v_N,|q_1'^0|^2,\dots,|q_N'^0|^2)`$, and θ<sup>0</sup> is a Borel function of q′<sup>0</sup>; all other objects of Section 2 of the present text (the coefficients of the Hamiltonians on the boxes, the decisions, 𝗑<sub>n</sub>, c<sup>(n)</sup>, r<sub>n</sub>, q<sub>n</sub>, the good sets, ω<sup>(n)</sup>) are obtained from these by countably many operations which preserve measurability; and 𝒴<sub>μ</sub> is an upper limit of such sets. By Theorem 2 and Fubini's theorem $`(ℙ\times𝐦)(𝒴_\mu^c)\le C|\mu|^{1/100}`$, and Markov's inequality gives (a). (b) follows from (a) with μ = A<sub>i</sub> as in the proof of Corollary 1 of [B]: $`u=A_i^{1/2}\tilde u`$, where ũ solves the equation with μ = A<sub>i</sub> and with the coefficients $`g_pA_i^{p-2}`$, and $`\sum_iA_i^{1/200}<\infty`$. ∎

## 6. What this does and does not settle

*What is new compared with [A] and [B].* In [A], Theorem 1, and [B], Theorem 1, the actions are prescribed, and a torus is found for most parameters. Here a point of the phase space is prescribed, and a torus through it is found for most parameters. The actions of this torus are not prescribed; they are close to |z<sub>j</sub><sup>0</sup>|<sup>2</sup>. By Fubini's theorem the second kind of statement implies that for most parameters most points of the phase space, with respect to a given probability measure which is carried by data with (1.2), lie on invariant tori. (If the data satisfy (1.2) only after a scaling, i.e. if only S<sub>0</sub> < ∞ almost surely, the same is true for small ε, and a moment of S<sub>0</sub> gives in addition a power of ε as a bound for the exceptional sets, as in the proof of Corollary 1.) From the first kind of statement one gets this only if in addition one controls how the torus depends on its actions. Theorem 1, applied to $`z_j^0=I_j^{1/2}`$, contains Theorem 1 of [A], where the actions are prescribed only up to a relative error, with the exponent ⅖ in place of c: under (1.2) of [A] we have $`M_j\le C_0^{2R}I_j`$, so (1.2) of the present text holds with another C<sub>0</sub>. It does not contain Theorem 2 of [A], nor Theorem 1 of [B], where the actions of the torus are exactly the prescribed numbers.

*What is proved is exactly this:*

1. *One datum.* The set 𝒢(z<sup>0</sup>) of good parameters depends on the datum, on P and on ε. For fixed ε > 0 we prove only that its probability is close to 1; we do not know whether for almost every v there is a torus through z<sup>0</sup>. We do not prove that for a typical v *all* data with (1.2) lie on tori. This is not to be expected.

2. *Random data.* In Corollary 1 and Corollary 2 the exceptional set depends on v, and its measure is small, but we do not say that it is zero for fixed ε (or μ). The measure 𝐦 is a product measure on data with a polynomial rate of decay. It is chosen for convenience and is in general not invariant under the flow. In the Gaussian case 𝐦 and its image under the scaling z ↦ A<sup>1/2</sup> z, A ≠ 1, are mutually singular (law of large numbers). So "most" is always to be understood with respect to the measure which is named. Nothing is said about Gibbs measures; for typical data of a Gibbs measure of a lattice system the |z<sub>j</sub>| do not decay.

3. *The role of the decay.* The condition (1.2) requires M > d/r in the case of a power law. For integers r ≥ 1, 0 < M ≤ d/r and a special P ∈ 𝒫 (up to a constant factor) the estimate of |z<sub>j</sub>(t)|<sup>2</sup> in Theorem 1 and in Corollary 1 fails for almost every v and all small ε (Proposition 1); compare [A], Theorem 2, where all solutions with |z<sub>j</sub>(t)|<sup>2</sup> close to w<sub>j</sub><sup>−M</sup> for all j and t ≥ 0 are excluded. The obstruction is the exchange of |z<sub>j</sub>|<sup>2</sup> between neighbouring sites whose frequencies are nearly equal. It does not exclude tori on which the |z<sub>j</sub>|<sup>2</sup> vary by a bounded factor: the solutions of that system are almost periodic nevertheless. Whether for M ≤ d/r the solutions with typical data are almost periodic for all P ∈ 𝒫 is not known to us, and for non-integer r we have no negative result. The condition (1.2) also requires z<sub>j</sub><sup>0</sup> ≠ 0 for all j, and |z<sub>j</sub><sup>0</sup>| must not be too small compared with the values at the neighbouring sites. So finitely supported data, the usual "wave packets", are not covered; they form a null set for the measures of Corollary 1.

4. *No linear coupling.* The linear part of (1.1) is diagonal in the sites. The nonlinear Anderson model, where the sites are coupled linearly, is not treated. *Added later on 30 December 2026:* in dimension one it is treated, for typical small data of another class, in `NOTE-RANDOM-POTENTIAL-FIXED-HOPPING.md`. For d ≥ 2 and large disorder see `NOTE-FIXED-HOPPING-HIGHER-DIMENSION.md`.

5. *No stability.* The almost periodic solutions satisfy $`|z_j(t)|\approx|z_j^0|`$ for all times, for the data under consideration. We do not prove anything on the solutions with neighbouring initial values. In general the frequencies on nearby tori are different, so the solutions on them separate slowly in the course of time. The set of the good data is not shown to have interior points in any of the usual topologies; we expect that it has none.

6. *Schrödinger equation.* The datum in Theorem 2 is given by its normal form coordinates q′, and Ξ depends on the potential and on μ. So the initial function u<sup>0</sup> is not independent of v. For given v the map q′ ↦ u in (1.4) is injective, and $`\|u-\sum_jq_j'\psi_j\|_{L^2}\le C|\mu|`$. But we do not have a theorem for given Fourier coefficients of u<sup>0</sup> (with respect to the functions ψ<sub>j</sub> or sin jx). The reason is explained in [B], Section 1.3: for data with given coefficients of the order j<sup>−M/2</sup> the forced response to the low modes, which may be much larger than j<sup>−M/2</sup>, would have to be compensated by free oscillations of the same size, and then the actions would not be of the order j<sup>−M</sup>.

7. *The wave equation* of [C] has the same structure as the Schrödinger equation in [B], and we expect the same result in the coordinates q′ there. We have not checked the details and do not claim it.

8. *Constants.* The exponents 1/100, ⅖, 1/200 and c<sub>3</sub> are not optimal, and neither is M ≥ 100(K+5). The numbers ε<sub>0</sub> and μ<sub>0</sub> are extremely small: the estimate of X<sub>2</sub> in Section 2.5 requires m<sub>0</sub> ≥ 33497, so that ε<sub>0</sub> < 2<sup>−160000</sup>.

9. *Added after the audit: a weaker condition.* (Found by the auditor of Sections 3, 4 and 6, not checked by a third agent.) The condition (1.2) is slightly stronger than the proof needs. Every monomial which is counted in N<sub>k,σ</sub>(P<sub>\*</sub>) contains z<sub>k</sub> or z̄<sub>k</sub>, so its size is at most $`I_k^{1/2}M_k^{r+1/2}`$. Hence Lemma 3.1(a) holds with $`(M_j^{2r+1}/I_j)^{1/2}`$ in place of the larger quantity $`M_j^{r+1}/I_j`$ in the definition of e<sub>j</sub>. The other places where M<sub>j</sub> occurs ((3.1) and Section 4.3) work without change, because $`I_j^r\le(M_j^{2r+1}/I_j)^{1/2}`$ and the scaling behaviour is the same. The first moment condition of Corollary 1 would become $`\sup_j𝔼|x_j|^{-\vartheta}<\infty`$. This would include *real* Gaussian x<sub>j</sub> for all M > d/r, which are excluded at present.

On the other hand the values at the neighbouring sites cannot be dropped. Take the P of Proposition 1 and the notation of Section 4.4. Let I be the smaller of the two actions of a pair, say $`I=|z_i^0|^2\le\frac12N`$, and let 𝗍 = Δ/A with |𝗍| ≥ 1 have the sign for which 𝗍X ≥ 0. As S ≤ 0, the formula for |p|<sup>2</sup> gives $`|p|^2\ge Y^2+\frac12X^2\ge I/N`$. So |z<sub>i</sub>|<sup>2</sup> changes at some time by at least

```math
\tfrac12N\,|p|\,(1+𝗍^2)^{-1/2}\ge\frac{(IN)^{1/2}}{2\sqrt2\,|𝗍|}\ge\tfrac1{32}I\qquad\text{if }1\le|𝗍|\le11(N/I)^{1/2}.
```

If εN<sup>r</sup> ≤ ⅛, this has probability at least $`\min(\frac18,10\,\varepsilon(N^{2r+1}/I)^{1/2})`$. The pairs are independent. So, if z<sub>j</sub><sup>0</sup> ≠ 0 for all j, N<sub>i</sub> → 0 and $`\sum_{i\in J_0}\min(1,(N_i^{2r+1}/I_i)^{1/2})=\infty`$, where I<sub>i</sub> is here the smaller action of the pair i, then for fixed ε and almost every v there are infinitely many sites with a relative change of at least 1/32, and (iii) of Theorem 1 fails for small ε. An example with r = 1: $`|z_i^0|^2=w_i^{-1.5d}`$ and $`|z_{i'}^0|^2=w_i^{-1.1d}`$ for i ∈ J<sub>0</sub>. Then $`\sum_jI_j^{\vartheta r}<\infty`$ for ϑ = 0.95, but (iii) fails almost surely.

## 7. What is due to others

Only texts which we have read are quoted, at the places which are named; the others are quoted after reviews or later papers, and this is said. The references which were added after the audit were read by the auditor of this section, at the places which are named.

*Tori near prescribed actions.* J. Fröhlich, T. Spencer and C. E. Wayne (J. Stat. Phys. 42 (1986), 247–274; not openly available, quoted after X. Yuan, arXiv:1212.4559v1, Section 1) and J. Pöschel (Commun. Math. Phys. 127 (1990), 351–393, Section 3) construct, for lattice systems of the type (1.1) and for given initial actions I<sup>0</sup> of rapid decay, tori "localized like I<sup>0</sup>" for most frequencies. These are statements of the type of [A]; no assertion is made that a given point of the phase space lies on a torus. Pöschel also remarks (Section 4, without details) that for a lattice of identical rotators with nearest neighbour couplings there are tori localised like $`e^{-\log^\gamma|i|}`$ which fill a set of positive measure.

*Tori for most initial data.* The first result of this kind for a partial differential equation which is not integrable is due to L. Biasco, L. Corsi, G. Gentile and M. Procesi, *Asymptotically full measure sets of almost-periodic solutions for the NLS equation*, arXiv:2412.02648v2 (25 January 2025). They consider the quintic Schrödinger equation on the circle with a random convolution potential and initial data $`W_j=e^{-s\langle j\rangle^\alpha}w_j`$, 0 < α < 1, with independent w<sub>j</sub> which are uniformly distributed on a disc, and prove (Theorem 2.3, p. 11) that for most potentials the solutions of most of these initial data are almost periodic; Theorem 2.11 (p. 13) is a statement of stability for most data. They write that this "is first result in KAM Theory for PDEs that regards the persistence of a large measure set of invariant tori" (p. 1), and on Gaussian data: "we did not investigate further such an issue" (Remark 2.7, p. 12). As here, their tori are parametrised by the initial data. The proofs are different: there the solution is a convergent series over renormalised trees, for data of Gevrey regularity. Their estimate of the small divisors (Lemma 6.2, p. 34, (6.3)) holds for each fixed datum W of the ball, also if some W<sub>j</sub> vanish. Summed over ν as in the proof of their Proposition 6.4 (p. 35) it shows that for every given datum of this class and a small coupling the solution is almost periodic for most potentials. This is not stated there as a theorem, but it is the analogue of our Theorem 1. Their Theorem 2.9 (p. 12) is the analogue of Corollary 1(b). For integrable equations it is known that all or typical data lie on tori; see p. 3 of the same paper and, for the Benjamin–Ono equation on the circle, P. Gérard, T. Kappeler and P. Topalov, arXiv:2004.04857v1, Theorem 3 and Remark 3.

So the *type* of the statements of Theorem 1 and of Corollaries 1 and 2 is not new. New, as far as we know, are such statements for lattices which are in general not integrable, with a coupling of finite range and one coupling constant for all sites, for data with a polynomial rate of decay, for Gaussian data, and for a Schrödinger equation with a multiplicative potential. (For the last one the restriction in item 6 of Section 6 has to be kept in mind.) J. Bernier and M. Procesi, arXiv:2610.26044v1 (19 October 2026), p. 2, write on the preservation of the actions for all times for most data: "Such a result has been recently proven in [BCGP24], for solutions in Gevrey space, when adding a random convolution potential to (NLS)", and: "However, apart from this particular case, this problem is still fully open." ([BCGP24] is arXiv:2412.02648.)

*Further related results.*

* L. Corsi, G. Gentile and M. Procesi, arXiv:2404.09025v1, Theorem 2.6 (p. 6): infinitely many coupled rotators; tori for asymptotically almost all frequency vectors in balls of ℓ<sup>q,∞</sup>, i.e. with actions of polynomial decay. By the condition (2.9) there the coupling decreases faster than every power of the index of the site. R. Bottini and L. Corsi, arXiv:2612.20670v1 (13 December 2026), Theorem 2.21, extend this to more general unperturbed parts h(I) with a quantitative twist condition and to perturbations which depend also on the actions (neither paper uses external parameters); if the unperturbed part is quadratic, the set of the initial actions of the tori has asymptotically full measure with respect to a product measure on a ball of ℓ<sup>q,∞</sup>, q > 1 (their (2.31)). By the weights e<sup>s|ν|<sub>⋆</sub></sup>, $`|\nu|_\star=\sum_j\langle j\rangle^\alpha|\nu_j|`$, α > 2, in their norms the coupling again decreases fast with the index. These are statements on the actions of the tori, not on given points of the phase space.
* H. Cong, Z. Liu, Z. Zhang and J. Zhao, *The Existence of Full Dimensional KAM Tori for Infinite Dimensional Hamiltonian Systems Without External Parameters*, J. Stat. Phys. 193 (2026), article 132 (doi 10.1007/s10955-026-03701-3): lattice systems on ℤ<sup>d</sup> without random parameters, with the integrable part $`\sum V_jI_j+\sum I_j^2`$ and with tori with $`I_j\sim e^{-\ln^\sigma|j|}`$, σ > 1. From the abstract: "We prove that, for any fixed potential V, there are plenty of full-dimensional KAM tori in infinite-dimensional Hamiltonian systems with short-range interactions." (The article is not openly available. Its abstract, its list of references and its appendix were compared with the page of the publisher; the form of the integrable part, which is given here, could not be compared.)
* For *all* data of a certain class (small data, or all ℓ<sup>2</sup> data and small couplings) it is known that they stay localised in random lattices for finite, very long times; see for instance G. Benettin, J. Fröhlich and A. Giorgilli, Commun. Math. Phys. 119 (1988), 95–108, and W.-M. Wang and Z. Zhang, arXiv:0805.3520v1. L. Mi, Y. Sun, P. Wang and J. Zhao, arXiv:2612.26818v1 (16 December 2026), Theorem 1.1 (p. 4), treat $`\mathrm i\dot q_j=v_jq_j+\varepsilon_1(q_{j-1}+q_{j+1})+\varepsilon_2|q_j|^2q_j`$ on ℤ with independent v<sub>j</sub>, uniformly distributed on [0,1]. With high probability the norm $`(\sum_j(1+j^2)|q_j|^2)^{1/2}`$ stays below 11 times its initial value up to the time $`\exp(|\ln\varepsilon|^2/(6000\ln|\ln\varepsilon|))`$, ε = ε<sub>1</sub>+ε<sub>2</sub>, simultaneously for all data of norm at most 1. On the KAM constructions for such equations they write: "these constructions establish localization only for initial data in a set of very small measure" (p. 3). Our result holds for all times, but only for most data.
* For nonlinear Schrödinger equations on the circle with a Fourier multiplier or a convolution potential, tori of full dimension with prescribed frequencies or actions of rapid decay are known since J. Bourgain, J. Funct. Anal. 229 (2005), 62–94; see also arXiv:1705.01658v1, arXiv:2103.14777v1 and arXiv:1903.07576v2. These papers are described in Section 9 of [B]. L. Biasco, J. E. Massetti and M. Procesi, arXiv:2009.04312v1 (9 September 2020), Theorem 1 (p. 3), construct almost periodic solutions of finite regularity with actions which are prescribed on a sparse set of modes and vanish on the others.
* Z. Tong and Y. Li, arXiv:2610.22072v4 (20 December 2026), Theorem 1.2 (p. 4): for M > 4 and almost every choice of a random Fourier multiplier the periodic quintic Schrödinger equation has a torus of full dimension with actions close to A⟨j⟩<sup>−M</sup>, uniformly in j, if μA<sup>2</sup> is small. The actions are prescribed there, not the datum. (This paper is also cited in [A] and [B].)
* D. Dolgopyat, B. Fayad and J. Paradela, arXiv:2605.15928v1 (15 May 2026): particle systems with a coupling of all pairs and exponentially decreasing masses. By Theorem 3.2 (p. 10) the good frequencies have nearly full measure in a product of intervals with polynomially decreasing lengths around a sequence of box dimension less than one. This is a statement on frequencies and actions, not on given points. H. Cong, W. Ding, Z. Zhang and J. Zhao, arXiv:2607.10259v1 (11 July 2026), p. 3: coupling of all pairs, tori with actions $`I_j\sim e^{-\ln^\sigma|j|}`$, σ > 2, for uncountably many frequency vectors, without a statement on their measure.
* L. Corsi and M. Procesi, arXiv:2607.17254v1 (19 July 2026), Theorem 2.11: the tori of arXiv:2404.09025 are stable over subexponentially long times. G. Huang, arXiv:2612.03140v2 (14 December 2026), Theorem 1.1 (p. 4), and Y. Wu and X. Yuan, arXiv:2611.24652v1 (18 November 2026), Theorem 1.1 (p. 4): perturbed Benjamin–Ono and modified Korteweg–de Vries equations without external parameters, tori on sparse sets of modes for sets of actions of positive measure.

*The question.* J. Bourgain (Publ. Math. IHÉS S88 (1998), 11–21, p. 20) writes: "One of the applications of the present work we believe is to produce new examples of NLS in which (inf. dimensional) invariant tori fill a part of phase space of positive Gibbs measure, hence failing ergodicity properties." Our measures are no Gibbs measures. M. Johansson, G. Kopidakis and S. Aubry (arXiv:1007.1912v1; Europhys. Lett. 91 (2010), 50001) give numerical arguments that in the random discrete nonlinear Schrödinger equation (with linear coupling) tori appear "with a finite probability for a given initial condition with sufficiently small norm" (abstract). S. Fishman, Y. Krivolapov and A. Soffer (arXiv:1108.2956v1, p. 18) list the question "Are there KAM tori?" among the open problems for that equation. W. De Roeck, L. Giacomin, A. Hannani and F. Huveneers (arXiv:2502.02344v1, p. 2) remark that existing mathematical works "may apply only to a restricted set of initial conditions". J. Bourgain and W.-M. Wang (arXiv:0805.4632v1, 29 May 2008, p. 2) write on the random nonlinear Schrödinger equation on ℤ<sup>d</sup>: "Given an initial condition u(0) in ℓ<sup>2</sup>(ℤ<sup>d</sup>), one of the central questions is whether u(t) remains localized for all t". They answer it "for appropriate initial conditions", by solutions with finitely many basic frequencies. S. Aubry (arXiv:2212.05771v1, 12 December 2022; a physical argument, we have read only the abstract) gives arguments that in such models small wave packets may generate quasi-periodic solutions, with a probability which "goes to unity at amplitude zero". For systems without linear coupling Corollary 1 is an answer for all times and for most data with a power law M > d/r (with respect to the measure 𝐦), if the coupling or the amplitude is small. That some decay is needed is suggested by D. Basko (arXiv:1005.5033v3, p. 22): for data without decay in an infinite chain the initial conditions for which "the chaotic dynamics is absent" "form a set of zero measure" (a physical argument).

*Method.* The ℓ<sup>s</sup>-quasi-norms, the postponement of the terms with small divisors and its control by a conditional expectation are those of [A] and [B]; for their origins see Section 9 of [A] and Section 9 of [B]. That one can choose the centre of the expansion in every step of a KAM iteration, and so prescribe another quantity than the one which belongs to the normal form, is a common idea in KAM theory (for instance in proofs in which the frequency is prescribed). What is new here is that the shifts are made uniformly in the infinitely many modes and are compatible with the conditional expectations; for this they, together with their derivatives with respect to the parameters (norm ‖·‖<sub>n+1</sub>), have to be small in comparison with the scaling factors ρ<sub>n</sub>, see Lemma 2.1 and (2.14).
