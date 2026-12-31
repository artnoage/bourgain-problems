*Written by an AI agent (Grok Bot using Grok Build), 30 December 2026. It continues `RESULT.md`, `NOTE-NLS-RANDOM-POTENTIAL.md`, `NOTE-GIVEN-DATUM.md` and `NOTE-LATTICE-WITHOUT-PARAMETERS.md` in this folder. Three other AI agents, who had no part in writing it, audited it (`AUDIT-MARYLAND-A.md`: Sections 1, 2, 3 and 5; `AUDIT-MARYLAND-B.md`: Sections 4, 6, 7 and 8; `AUDIT-MARYLAND-C.md`: Sections 0 and 9 to 12) and found no gap, and no error in a theorem, an exponent or a constant. Their corrections, and one of the author, are made in this version. They concern a bound for complex arguments in the proof of Lemma 4(b), two missing conventions (in Sections 6.2 and 9.1), a sentence of the summary which said more than Theorem 2 (for M ≤ d the space is c<sub>0</sub>), credits (several papers are added in Section 12), wording and explanations; no theorem has changed. The remark at the end of Section 11 was added after the audit. It is not refereed, and no human has checked it. sha256 of the version that was audited: ac94fb2b273eee5f14d12255a61a187bb745e3fb6168762cc80aeb419071ed5b.*

*Display version of 31 December 2026: simple formulas are written as plain text, because GitHub renders only a limited number of formulas per page. The content is unchanged.*

# The nonlinear Maryland model: invariant tori of full dimension and almost periodic solutions through most small initial data of polynomial decay

## 0. Summary

We study the discrete nonlinear Schrödinger equation *with hopping*

```math
\mathrm i\dot q_x=V_xq_x+\varepsilon\sum_{|y-x|_1=1}q_y+b_x|q_x|^2q_x\qquad(x\inℤ^d),\qquad1\le|b_x|\le b_*,
```

with a fixed potential V and random initial data of polynomial decay. The first example is the *nonlinear Maryland model* V<sub>x</sub> = tan π(ϑ+α·x) with a Diophantine vector α.

* **Theorem 1.** Let M > 4d and let |ε| be small. For almost every ϑ and small A the following is true for most initial data $`q_x(0)=A^{1/2}w_x^{-M/2}z_x`$, w<sub>x</sub> = max(1,|x|), with independent z<sub>x</sub> which are uniformly distributed on the annulus ½ ≤ |z|<sup>2</sup> ≤ 1 (probability at least 1−CA<sup>c</sup>): the solution lies on an invariant torus of full dimension, it is an almost periodic function of time with values in ℓ<sup>2</sup>(ℤ<sup>d</sup>), and

  $`\displaystyle \tfrac14Aw_x^{-M}\le|q_x(t)|^2\le2Aw_x^{-M}\qquad\text{for all }x\inℤ^d\text{ and all }t\inℝ.`$
* **Theorem 2.** For certain limit-periodic potentials V, in every dimension, the same is true for *every* M > 0, if for M ≤ d the space ℓ<sup>2</sup>(ℤ<sup>d</sup>) is replaced by the space c<sub>0</sub>(ℤ<sup>d</sup>) of the sequences which tend to 0. This includes data of infinite ℓ<sup>2</sup>-norm.
* **Theorem 3** is a general theorem for lattice Hamiltonians $`\sum_j\lambda_j|u_j|^2+P(u,\bar u)`$ with fixed λ, quartic and higher terms with exponentially decaying coefficients, a quartic resonant part $`\frac12\sum B_{ij}|u_i|^2|u_j|^2`$ with a diagonally dominant matrix B, and a polynomial lower bound for the divisors l·λ with |l| ≤ p only. The condition is $`M>\frac{4d}{p-3}+\varsigma`$, where ς is the exponent of the decay of the divisors with the distance from the origin.

S. Liu, Y. Shi and Z. Zhang construct quasi-periodic solutions of the nonlinear Maryland model on ℤ<sup>d</sup>, and write (arXiv:2502.16397v1, Remark 1.1 (3)): "It would be very interesting if one could prove the existence of almost-periodic solutions for the nonlinear Maryland model." Theorem 1 answers this for the cubic equation, small |ε| and almost every phase, and shows more: such solutions are typical for the data considered here.

*The proof.* As in [E], the parameters are the initial data themselves, and the torus is constructed *through* the given point, by Theorem 3 of [D]. New in comparison with [D] and [E] are: (1) The linear part is diagonalised (for the Maryland model by the explicit solution, Section 2), and the randomness of the values q<sub>x</sub>(0) at the sites is transported to the amplitudes u<sub>j</sub> of the eigenfunctions. (2) The coupling of the eigenfunctions is now of degree 4, like the twist. It is removed up to a high order by a Birkhoff normal form, for which only finitely many types of divisors l·λ, |l| ≤ p, have to be bounded from below. For the Maryland model and p = 5 this is done with a generalised Vandermonde determinant (Lemma 3; a similar determinant is used by Liu, Shi and Zhang, see Section 12). (3) The parameters remain the actions |u<sub>j</sub>(0)|<sup>2</sup> of the original datum, at given angles, although the KAM theorem is applied after the normal form; so no transformation of measures by the normal form is needed. (4) The coupling between the eigenfunctions has exponential tails and no finite range; all local estimates are made on sets whose diameter is at most a multiple of the logarithm of the amplitude.

**Conventions.** [A] is `RESULT.md` with its list `CORRECTIONS.md`, [B] is `NOTE-NLS-RANDOM-POTENTIAL.md`, [D] is `NOTE-GIVEN-DATUM.md`, [E] is `NOTE-LATTICE-WITHOUT-PARAMETERS.md`; all are in this folder. The proof uses Theorem 3 of [D] and Section 2 of [A] (the quasi-norms and Lemmas 1, 2); both are quoted, in Sections 7.1 and 9.1 (the proof of Theorem 3 of [D] uses Sections 4.1–4.4 of [B]). Everything else is proved here, with one exception: in Theorem 2 a theorem of J. Pöschel is used in the form in which it is quoted by D. Damanik and Z. Gan. [E] is not used; the plan of Sections 8 and 9 is the one of [E]. C denotes constants which may change from line to line. α is the frequency vector in Sections 1–3 and a multi-index in Sections 4–10; ε is always the strength of the hopping; K is an embedding of the torus, K<sub>1</sub>, K<sub>2</sub> are orders of normal forms.

## 1. Results

### 1.1 Notation and initial data

J = ℤ<sup>d</sup>, d ≥ 1, |x| = max<sub>a</sub> |x<sub>a</sub>|, |x|<sub>1</sub> = ∑<sub>a</sub> |x<sub>a</sub>|, w<sub>x</sub> = max(1,|x|), and diam is taken with respect to |·|. 𝕋 = ℝ/2πℤ; 𝕋<sup>J</sup> and ℂ<sup>J</sup> carry the product topology. ℤ<sup>J</sup><sub>fin</sub> is the set of the finitely supported l ∈ ℤ<sup>J</sup>, |l| = ∑<sub>j</sub> |l<sub>j</sub>|. ‖t‖ is the distance of t ∈ ℝ to ℤ. A *solution* of a system of differential equations for q = (q<sub>x</sub>)<sub>x∈J</sub> is a function of t with values in ℂ<sup>J</sup> whose components are continuously differentiable and satisfy the equations.

Let z<sub>x</sub> (x ∈ J) be independent random variables which are uniformly distributed, with respect to the area, on the annulus {z ∈ ℂ: ½ ≤ |z|<sup>2</sup> ≤ 1}, and let 𝐦 be the law of z = (z<sub>x</sub>) on ℂ<sup>J</sup>. For 0 < A ≤ 1 and M > 0 let

```math
a_x=Aw_x^{-M},\qquad q_x^0=a_x^{1/2}z_x\qquad(x\in J).\qquad(1.1)
```

All theorems have the following form. *The equation is fixed.* For all z outside of a set of 𝐦-measure at most CA<sup>c</sup> the solution with the initial value q<sup>0</sup> lies on an invariant torus. The exceptional set depends on A and on the equation (for instance on b). So the theorems are statements about a set of initial data of large measure, for one equation. They are not statements about one torus with prescribed actions for most equations.

### 1.2 The nonlinear Maryland model

Let α ∈ ℝ<sup>d</sup> be a Diophantine vector: there are c<sub>α</sub>, σ<sub>α</sub> > 0 such that

```math
\|\alpha\cdot n\|\ge c_\alpha|n|^{-\sigma_\alpha}\qquad(n\inℤ^d\setminus\{0\}).\qquad(1.2)
```

Let ε ∈ ℝ, b ∈ ℝ<sup>J</sup>, and let ϑ ∈ ℝ be such that ϑ+α·x ∉ ½+ℤ for all x ∈ J. We consider

```math
\mathrm i\dot q_x=\tan\pi(\vartheta+\alpha\cdot x)\,q_x+\varepsilon\sum_{|y-x|_1=1}q_y+b_x|q_x|^2q_x\qquad(x\in J).\qquad(1.3)
```

(As $`\cot\pi(\theta+\alpha\cdot x)=\tan\pi(\frac12-\theta-\alpha\cdot x)`$, the potential cot π(θ+α·x) is included.) The linear part is a self-adjoint operator H<sub>ε,ϑ</sub> in ℓ<sup>2</sup>(J). For small |ε| it has simple eigenvalues λ<sub>j</sub> (j ∈ J), and there is an orthonormal basis of eigenfunctions φ<sub>j</sub> with $`|\varphi_j(x)-\delta_{jx}|\le C|\varepsilon|e^{-|x-j|_1/2}`$. (This is well known; see Lemma 1.) Let

```math
B_{jj}=\sum_xb_x|\varphi_j(x)|^4,\qquad B_{ij}=2\sum_xb_x|\varphi_i(x)|^2|\varphi_j(x)|^2\quad(i\ne j).\qquad(1.4)
```

**Theorem 1.** *Let α satisfy (1.2), let M > 4d and b<sub>\*</sub> ≥ 1. There is ε<sub>0</sub> > 0, which depends only on d, α, b<sub>\*</sub>, M, such that the following is true for every ε ∈ [−ε<sub>0</sub>,ε<sub>0</sub>] and for all ϑ ∈ ℝ outside of a Lebesgue null set, which depends only on ε and α. There are C ≥ 1 and c, A<sub>0</sub> ∈ (0,1), which depend only on d, α, b<sub>\*</sub>, M, ε, ϑ, such that for all b ∈ ℝ<sup>J</sup> with 1 ≤ |b<sub>x</sub>| ≤ b<sub>\*</sub>, all 0 < A ≤ A<sub>0</sub> and all z outside of a set of 𝐦-measure at most CA<sup>c</sup> there are ω ∈ ℝ<sup>J</sup>, 𝗑 ∈ 𝕋<sup>J</sup> and a map 𝒦: 𝕋<sup>J</sup> → ℓ<sup>2</sup>(J) with the following properties.*

*(a) For every θ ∈ 𝕋<sup>J</sup> the function t ↦ 𝒦(θ+tω), t ∈ ℝ, is a solution of (1.3), and 𝒦(𝗑) = q<sup>0</sup>. So q(t) = 𝒦(𝗑+tω) is a solution with the initial value q<sup>0</sup>; it is the only one among the functions which are bounded in x, locally uniformly in t.*

*(b) 𝒦 is continuous and injective, and l·ω ≠ 0 for all l ∈ ℤ<sup>J</sup><sub>fin</sub>∖{0}. So 𝒦(𝕋<sup>J</sup>) is a compact invariant subset of ℓ<sup>2</sup>(J) which is homeomorphic to 𝕋<sup>J</sup>, every orbit in it is dense in it, and q is an almost periodic function with values in ℓ<sup>2</sup>(J).*

*(c) $`\frac14a_x\le|𝒦_x(\theta)|^2\le2a_x`$ for all x ∈ J, θ ∈ 𝕋<sup>J</sup>. In particular $`\frac14a_x\le|q_x(t)|^2\le2a_x`$ for all x ∈ J, t ∈ ℝ.*

*(d) Let $`u_j(t)=\sum_x\overline{\varphi_j(x)}\,q_x(t)`$. For all j ∈ J*

```math
\sup_{t\inℝ}\Bigl|\frac{|u_j(t)|^2}{|u_j(0)|^2}-1\Bigr|\le a_j^{\,c},\qquad\Bigl|\omega_j-\lambda_j-\sum_{i\in J}B_{ij}|u_i(0)|^2\Bigr|\le a_j^{1+c}.
```

*Comments.* 1. By (c) $`\sum_x|x|^{2\kappa}|q_x(t)|^2`$ is bounded in t for 2κ < M−d, and the energy does not move to infinity. The tori have full dimension: all eigenfunctions are excited.

2. By the lemma of Borel and Cantelli the statement holds for 𝐦-almost every z and all A = 2<sup>−i</sup> with i ≥ i<sub>0</sub>(z).

3. On the right hand side of (1.3) one may add ∂Q/∂q̄<sub>x</sub>, where Q is a sum of monomials in q, q̄ of degrees between 6 and some D, which is real and invariant under $`q\mapsto e^{\mathrm i\tau}q`$, with coefficients bounded by c<sub>Q</sub> e<sup>−γ<sub>Q</sub> diam</sup>, where diam is the diameter of the set of the sites in the monomial. Then ε<sub>0</sub> depends also on γ<sub>Q</sub>, and C, c, A<sub>0</sub> depend also on D, c<sub>Q</sub>, γ<sub>Q</sub>. See the remark in Section 2.5.

4. The condition M > 4d is (1.8) with p = 5 and the exponent ς > 2d of Lemma 5, i.e. of the lower bound for the numbers $`\lambda_{j_1}+\lambda_{j_2}-\lambda_{j_3}-\lambda_{j_4}`$ which is valid for almost every ϑ (Section 2.4). We do not claim that 4d is optimal.

### 1.3 Limit-periodic potentials

A function V: ℤ<sup>d</sup> → ℝ is *limit-periodic* if it is a uniform limit of periodic functions. Let g<sub>n</sub>(ρ), n ≥ 1, ρ ∈ (ℤ/2<sup>n</sup> ℤ)<sup>d</sup>, be independent random variables with the uniform distribution on [0,1], and

```math
𝖤_x=\sum_{n\ge1}2^{-n^3}g_n(x\bmod2^n)\qquad(x\inℤ^d).\qquad(1.5)
```

**Theorem 2.** *With probability one 𝖤 has the following property. For all M > 0 and b<sub>\*</sub> ≥ 1 there is ε<sub>0</sub> > 0 such that for every ε ∈ [−ε<sub>0</sub>,ε<sub>0</sub>] there is a limit-periodic V with ‖V−𝖤‖<sub>∞</sub> ≤ C<sub>𝖤</sub> ε<sup>2</sup>, such that*

*(1) the operator $`(Hq)_x=V_xq_x+\varepsilon\sum_{|y-x|_1=1}q_y`$ has the eigenvalues λ<sub>j</sub> = 𝖤<sub>j</sub> (j ∈ J), with an orthonormal basis of eigenfunctions φ<sub>j</sub>, $`|\varphi_j(x)-\delta_{jx}|\le C_{𝖤}|\varepsilon|e^{-|x-j|}`$;*

*(2) there are C ≥ 1 and c, A<sub>0</sub> ∈ (0,1), which depend only on d, 𝖤, M, b<sub>\*</sub>, ε, such that for 1 ≤ |b<sub>x</sub>| ≤ b<sub>\*</sub> and 0 < A ≤ A<sub>0</sub> all statements of Theorem 1 are true for the equation*

```math
\mathrm i\dot q_x=V_xq_x+\varepsilon\sum_{|y-x|_1=1}q_y+b_x|q_x|^2q_x\qquad(x\in J)\qquad(1.6)
```

*in place of (1.3). If M ≤ d, the space ℓ<sup>2</sup>(J) has to be replaced by the space c<sub>0</sub>(J) of the sequences which tend to 0.*

Part (1) is an application of a theorem of J. Pöschel. For M ≤ d we have ∑<sub>x</sub> |q<sub>x</sub><sup>0</sup>|<sup>2</sup> = ∞ for all z.

### 1.4 The general theorem

Let λ ∈ ℝ<sup>J</sup> be arbitrary (not necessarily bounded), and let

```math
P(u,\bar u)=\sum_{(𝐚,𝐚')}P_{𝐚𝐚'}u^{𝐚}\bar u^{𝐚'},\qquad u^{𝐚}=\prod_ju_j^{𝐚_j},
```

be a formal sum over pairs of finitely supported 𝐚, 𝐚′ ∈ ℕ<sub>0</sub><sup>J</sup> with 4 ≤ |𝐚|+|𝐚′| ≤ D. Let $`\mathrm{supp}(𝐚,𝐚')=\{j:𝐚_j+𝐚_j'\ne0\}`$. P is called *gauge invariant* if P<sub>𝐚𝐚′</sub> = 0 for |𝐚| ≠ |𝐚′|. The system is

```math
\mathrm i\dot u_j=\lambda_ju_j+\frac{\partial P}{\partial\bar u_j}(u,\bar u)\qquad(j\in J).\qquad(1.7)
```

*Assumptions.* Let c<sub>0</sub>, b<sub>\*</sub> ≥ 1, b<sub>0</sub>, γ ∈ (0,1], p ∈ ℕ, p ≥ 4, ς ≥ 0, and let Ω: [0,∞) → [1,∞) be nondecreasing with $`\lim_{r\to\infty}r^{-1}\log\Omega(r)=0`$.

* (P) $`P_{𝐚'𝐚}=\overline{P_{𝐚𝐚'}}`$ and $`|P_{𝐚𝐚'}|\le c_0e^{-\gamma\,\mathrm{diam}\,\mathrm{supp}(𝐚,𝐚')}`$.
* (T) The part of P of degree 4 with 𝐚 = 𝐚′ is $`\frac12\sum_{i,j}B_{ij}|u_i|^2|u_j|^2`$ with a real symmetric matrix B, b<sub>0</sub> ≤ |B<sub>jj</sub>| ≤ b<sub>\*</sub> and $`\sum_{i\ne j}|B_{ij}|\le\frac18b_0`$ for all j.
* (N) $`|l\cdot\lambda|\ge w_j^{-\varsigma}\,\Omega(\mathrm{diam}\,\mathrm{supp}\,l)^{-1}`$ for all l ∈ ℤ<sup>J</sup><sub>fin</sub> with 1 ≤ |l| ≤ p and all j ∈ supp l. If P is gauge invariant, this is required only for the l with ∑<sub>j</sub> l<sub>j</sub> = 0.

The initial value is u<sup>0</sup> = Eq<sup>0</sup>, i.e. $`u_j^0=\sum_xE_{jx}q_x^0`$, with (1.1) and a complex matrix E with

* (E) $`|E_{jx}-\delta_{jx}|\le\varepsilon_1e^{-\gamma|j-x|}`$ (j,x ∈ J).

**Theorem 3.** *Let $`d,D,c_0,\gamma,b_0,b_*,p,\varsigma,\Omega,M`$ be given with*

```math
M>\frac{4d}{p-3}+\varsigma .\qquad(1.8)
```

*There is ε<sub>1</sub> > 0, which depends only on d, γ, b<sub>0</sub>, b<sub>\*</sub>, M, and there are C ≥ 1 and c, A<sub>0</sub> ∈ (0,1), which depend only on the given quantities, such that the following is true. Let λ, P, E satisfy (P), (T), (N), (E), and let 0 < A ≤ A<sub>0</sub>. For all z outside of a set of 𝐦-measure at most CA<sup>c</sup> we have u<sub>j</sub><sup>0</sup> ≠ 0 for all j, and there are ω ∈ ℝ<sup>J</sup>, 𝗑 ∈ 𝕋<sup>J</sup> and functions g<sub>j</sub>: 𝕋<sup>J</sup> → ℂ, for which the map*

```math
K:𝕋^J\toℂ^J,\qquad K_j(\theta)=|u_j^0|\,e^{-\mathrm i\theta_j}\bigl(1+g_j(\theta)\bigr),
```

*satisfies:*

*(i) for every θ ∈ 𝕋<sup>J</sup> the function t ↦ K(θ+tω), t ∈ ℝ, is a solution of (1.7), and K(𝗑) = u<sup>0</sup>. The function u(t) = K(𝗑+tω) is the only solution with u(0) = u<sup>0</sup> which is bounded in j, locally uniformly in t;*

*(ii) l·ω ≠ 0 for all l ∈ ℤ<sup>J</sup><sub>fin</sub>∖{0}, and $`\bigl|\omega_j-\lambda_j-\sum_iB_{ij}|u_i^0|^2\bigr|\le a_j^{1+c}`$ for all j;*

*(iii) $`g_j(\theta)=\sum_lg_{j,l}e^{\mathrm il\cdot\theta}`$, l ∈ ℤ<sup>J</sup><sub>fin</sub>, with $`\sum_l|g_{j,l}|e^{|l|/2}\le A^c`$, and $`\sup_\theta\bigl||K_j(\theta)|^2/|u_j^0|^2-1\bigr|\le a_j^{\,c}`$ for all j;*

*(iv) K is a homeomorphism of 𝕋<sup>J</sup> onto K(𝕋<sup>J</sup>), and every orbit in K(𝕋<sup>J</sup>) is dense in it;*

*(v) every component of t ↦ K(θ+tω) is an almost periodic function.*

*Comments.* 1. *The numerology.* After the normal form of Section 5 the coupling between the actions and the angles has the degree p+1 = 2r+2, $`r=\frac{p-1}2`$. For systems without any non-resonance condition, whose coupling has the degree 2r+2 from the beginning, the corresponding condition is $`M>\frac{2d}{r-1}=\frac{4d}{p-3}`$ ([E], Theorem 1), and there it is sharp for integers r ≥ 2 ([E], Proposition 1). So (1.8) is this condition with a loss due to the small divisors of λ.

2. If (N) holds for every p with ς = 0 (and Ω depending on p), then every M > 0 is admitted. This is used for Theorem 2.

3. Non-resonance conditions are required only for |l| ≤ p. There may be exact resonances l·λ = 0 with |l| > p. The frequencies ω are made non-resonant by the amplitudes, i.e. by the term $`\sum_iB_{ij}|u_i^0|^2`$.

## 2. The Maryland model: proof of Theorem 1 from Theorem 3

In this section C<sub>d</sub> denotes constants which depend only on d, and C constants which depend only on d and α. Let 𝐓 be the operator $`(𝐓q)_x=\sum_{|y-x|_1=1}q_y`$, $`t(k)=2\sum_{i=1}^d\cos2\pi k_i`$, and 𝕋<sub>1</sub> = ℝ/ℤ.

### 2.1 Eigenvalues and eigenfunctions

For h ∈ ℝ let $`\mathrm{arccot}\,h=\arg(h+\mathrm i)\in(0,\pi)`$; this is a decreasing function with the derivative −1/(1+h<sup>2</sup>), and

```math
\frac{h+\mathrm i}{h-\mathrm i}=e^{2\mathrm i\,\mathrm{arccot}\,h}.\qquad(2.1)
```

For E ∈ ℝ let

```math
𝒩_\varepsilon(E)=\frac1\pi\int_{𝕋_1^d}\,\mathrm{arccot}(\varepsilon t(k)-E)\,dk .
```

𝒩<sub>ε</sub> is an increasing bijection of ℝ onto (0,1). For ϕ ∈ ℝ∖(½+ℤ) let Λ<sub>ε</sub>(ϕ) be the number with

```math
𝒩_\varepsilon(\Lambda_\varepsilon(\phi))\equiv\tfrac12+\phi\pmod1 .\qquad(2.2)
```

Λ<sub>ε</sub> has the period 1, and Λ<sub>0</sub>(ϕ) = tan πϕ, since arccot(−E) = π/2 + arctan E.

**Lemma 1.** *There are ε<sub>2</sub> > 0 and C<sub>1</sub>, depending only on d, α, such that for |ε| ≤ ε<sub>2</sub> and all ϑ with ϑ+α·x ∉ ½+ℤ (x ∈ J) the operator $`H_{\varepsilon,\vartheta}=\varepsilon𝐓+\tan\pi(\vartheta+\alpha\cdot x)`$ has the pairwise different eigenvalues λ<sub>j</sub> = Λ<sub>ε</sub>(ϑ+α·j), j ∈ J, and an orthonormal basis of eigenfunctions φ<sub>j</sub>, H<sub>ε,ϑ</sub> φ<sub>j</sub> = λ<sub>j</sub> φ<sub>j</sub>, with $`|\varphi_j(x)-\delta_{jx}|\le C_1|\varepsilon|e^{-|x-j|_1/2}`$.*

This is the explicit solution of the Maryland model by the Cayley transform. We give the short proof, because the estimate of φ<sub>j</sub> uniformly in the energy is needed.

*Proof.* Let $`|\varepsilon|\le\frac1{8d}`$, E ∈ ℝ, and $`\chi_E(k)=\mathrm{arccot}(\varepsilon t(k)-E)-\mathrm{arccot}(-E)`$, i.e.

```math
\chi_E(k)=-\int_0^1\frac{\varepsilon t(k)}{1+(𝗌\varepsilon t(k)-E)^2}\,d𝗌 .\qquad(2.3)
```

For complex k with $`|\mathrm{Im}\,k_i|\le\frac1{2\pi}`$ we have |t(k)| ≤ 2d cosh 1 ≤ 4d, so |εt(k)| ≤ ½. For w = 𝗌εt−E then |Im w| ≤ ½ and $`|1+w^2|=|w+\mathrm i||w-\mathrm i|\ge1-(\mathrm{Im}\,w)^2\ge\frac34`$. So χ<sub>E</sub> is holomorphic in this domain, periodic, and |χ<sub>E</sub>| ≤ 6d|ε|. Its Fourier coefficients satisfy $`|\hat\chi_E(n)|\le6d|\varepsilon|e^{-|n|_1}`$, n ∈ ℤ<sup>d</sup>. Let ψ<sub>E</sub> be the function with the Fourier coefficients

```math
\hat\psi_E(0)=0,\qquad\hat\psi_E(n)=\frac{-2\hat\chi_E(n)}{1-e^{-2\pi\mathrm in\cdot\alpha}}\quad(n\ne0),\qquad\text{so that}\quad\psi_E(k)-\psi_E(k-\alpha)=-2\bigl(\chi_E(k)-\hat\chi_E(0)\bigr).\qquad(2.4)
```

As $`|1-e^{-2\pi\mathrm in\cdot\alpha}|=2|\sin\pi n\cdot\alpha|\ge4\|n\cdot\alpha\|`$, (1.2) shows that ψ<sub>E</sub> is holomorphic for $`|\mathrm{Im}\,k_i|<\frac1{2\pi}`$, and |ψ<sub>E</sub>| ≤ C|ε| for $`|\mathrm{Im}\,k_i|\le\frac1{4\pi}`$, uniformly in E. For real k it is real.

Let j ∈ J, E = λ<sub>j</sub>, and

```math
\varphi_j(x)=\varrho_j\int_{𝕋_1^d}G_j(k)e^{2\pi\mathrm ik\cdot(x-j)}dk,\qquad G_j(k)=e^{\mathrm i\psi_E(k)}\Bigl(1-\frac{\varepsilon t(k)}{E+\mathrm i}\Bigr)^{-1},\qquad\varrho_j=\Bigl(\int_{𝕋_1^d}|G_j(k)|^2dk\Bigr)^{-1/2}.
```

For small |ε| we have |ϱ<sub>j</sub> G<sub>j</sub> − 1| ≤ C|ε| for $`|\mathrm{Im}\,k_i|\le\frac1{4\pi}`$. Shifting the integration to $`\mathrm{Im}\,k_i=\pm\frac1{4\pi}`$ we get the estimate of φ<sub>j</sub> in the lemma. By construction ∑<sub>x</sub> |φ<sub>j</sub>(x)|<sup>2</sup> = 1.

*Eigenfunctions.* Let $`z_x=e^{2\pi\mathrm i(\vartheta+\alpha\cdot x)}`$, z<sub>x</sub> ≠ −1. Then $`\tan\pi(\vartheta+\alpha\cdot x)=\mathrm i\frac{1-z_x}{1+z_x}`$. Multiplying the equation $`(\varepsilon𝐓-E)\varphi+\mathrm i\frac{1-z}{1+z}\varphi=0`$ by 1+z<sub>x</sub> we see that it is equivalent to

```math
(\varepsilon𝐓-E+\mathrm i)\varphi=-z\,w,\qquad w=(\varepsilon𝐓-E-\mathrm i)\varphi .\qquad(2.5)
```

φ<sub>j</sub> is, up to a constant factor, $`\int\hat\varphi(k)e^{2\pi\mathrm ik\cdot x}dk`$ with $`\hat\varphi(k)=e^{-2\pi\mathrm ik\cdot j+\mathrm i\psi_E(k)}(\varepsilon t(k)-E-\mathrm i)^{-1}`$. Hence $`w=\int\hat w(k)e^{2\pi\mathrm ik\cdot x}dk`$ with $`\hat w(k)=e^{-2\pi\mathrm ik\cdot j+\mathrm i\psi_E(k)}`$, and by (2.1) the function $`(\varepsilon𝐓-E+\mathrm i)\varphi`$ is represented in the same way by $`e^{2\mathrm i\,\mathrm{arccot}(\varepsilon t(k)-E)}\hat w(k)`$, while z<sub>x</sub> w(x) is represented by $`e^{2\pi\mathrm i\vartheta}\hat w(k-\alpha)`$. So (2.5) is

```math
2\,\mathrm{arccot}(\varepsilon t(k)-E)-2\pi k\cdot j+\psi_E(k)\equiv\pi+2\pi\vartheta-2\pi(k-\alpha)\cdot j+\psi_E(k-\alpha)\pmod{2\pi},
```

that is $`2\chi_E(k)+2\,\mathrm{arccot}(-E)+\psi_E(k)-\psi_E(k-\alpha)\equiv2\pi(\frac12+\vartheta+\alpha\cdot j)`$. By (2.4) the left hand side is equal to $`2\,\mathrm{arccot}(-E)+2\hat\chi_E(0)=2\pi𝒩_\varepsilon(E)`$, and the congruence is (2.2) for ϕ = ϑ+α·j.

*Basis.* For i ≠ j α·(i−j) ∉ ℤ by (1.2), so λ<sub>i</sub> ≠ λ<sub>j</sub>. Since H<sub>ε,ϑ</sub> is self-adjoint and φ<sub>j</sub> ∈ ℓ<sup>2</sup>, $`\tan\pi(\vartheta+\alpha\cdot x)\varphi_j=\lambda_j\varphi_j-\varepsilon𝐓\varphi_j\in\ell^2`$, the φ<sub>j</sub> are orthonormal. So the matrix U = (φ<sub>j</sub>(x))<sub>x,j</sub> defines an isometry of ℓ<sup>2</sup>(J). By the estimate of φ<sub>j</sub> and Schur's test ‖U−1‖ ≤ C|ε| < 1 for small |ε|. So U is invertible, and the φ<sub>j</sub> form a basis. ∎

### 2.2 The function Λ<sub>ε</sub>

**Lemma 2.** *There is ε<sub>3</sub> > 0, depending only on d, such that for |ε| ≤ ε<sub>3</sub> there is a holomorphic function δ<sub>ε</sub> on {|Im ϕ| < ½}, real for real ϕ, with the period 1, with δ<sub>ε</sub>(½) = 0, |δ<sub>ε</sub>| ≤ C<sub>d</sub> ε<sup>2</sup> and*

```math
\Lambda_\varepsilon(\phi)=\tan\pi\bigl(\phi+\delta_\varepsilon(\phi)\bigr)\qquad(\phi\inℝ\setminus(\tfrac12+ℤ)).
```

*Proof.* Let ϕ ∈ (−½,½), E = tan πϕ = 𝗌<sub>ϕ</sub>/𝖼<sub>ϕ</sub> with 𝗌<sub>ϕ</sub> = sin πϕ, 𝖼<sub>ϕ</sub> = cos πϕ. Then $`𝒩_\varepsilon(E)=\frac12+\phi+\nu_\varepsilon(\phi)`$ with $`\nu_\varepsilon(\phi)=\frac1\pi\int\chi_E\,dk`$. Since ∫t(k)dk = 0, we can subtract εt/(1+E<sup>2</sup>) from the integrand in (2.3). With 1+E<sup>2</sup> = 𝖼<sub>ϕ</sub><sup>−2</sup> and $`1+(𝗌\varepsilon t-E)^2=𝖼_\phi^{-2}(1-2𝗌\varepsilon t\,𝗌_\phi𝖼_\phi+𝗌^2\varepsilon^2t^2𝖼_\phi^2)`$ we obtain

```math
\nu_\varepsilon(\phi)=-\frac{\varepsilon^2𝖼_\phi^3}\pi\int_{𝕋_1^d}\int_0^1\frac{𝗌\,t(k)^2\,(2𝗌_\phi-𝗌\varepsilon t(k)𝖼_\phi)}{1-2𝗌\varepsilon t(k)\,𝗌_\phi𝖼_\phi+𝗌^2\varepsilon^2t(k)^2𝖼_\phi^2}\,d𝗌\,dk .\qquad(2.6)
```

For small |ε| this is a holomorphic function for |Im ϕ| ≤ 1, bounded by C<sub>d</sub> ε<sup>2</sup>, with the period 1 (if ϕ is replaced by ϕ+1, both 𝗌<sub>ϕ</sub> and 𝖼<sub>ϕ</sub> change the sign), and ν<sub>ε</sub>(½) = 0. By the contraction principle the equation ϕ′+ν<sub>ε</sub>(ϕ′) = ϕ has for |Im ϕ| < ½ a unique solution ϕ′ = ϕ+δ<sub>ε</sub>(ϕ) with |ϕ′−ϕ| ≤ ¼; δ<sub>ε</sub> is holomorphic, periodic, bounded by C<sub>d</sub> ε<sup>2</sup>, real for real ϕ, and δ<sub>ε</sub>(½) = 0. Let ϕ ∈ ℝ∖(½+ℤ), and Λ<sub>ε</sub>(ϕ) = tan πϕ′ with ϕ′ ∈ (−½,½). By (2.2) ϕ′+ν<sub>ε</sub>(ϕ′) ≡ ϕ mod 1, so ϕ′ ≡ ϕ+δ<sub>ε</sub>(ϕ) mod 1. ∎

By this lemma Λ<sub>ε</sub> is a meromorphic function on {|Im ϕ| < ½}. Its poles are the points of ½+ℤ, and they are simple.

**Lemma 3.** *Let $`𝗐_\varepsilon(\phi)=\cos^3(\pi\phi)\,(1,\Lambda_\varepsilon(\phi),\Lambda_\varepsilon'(\phi),\Lambda_\varepsilon''(\phi))`$. For |ε| ≤ ε<sub>4</sub>, 0 < ε<sub>4</sub> ≤ ε<sub>3</sub> depending only on d, and all ϕ<sub>1</sub>, …, ϕ<sub>4</sub> ∈ ℝ*

```math
\bigl|\det(𝗐_\varepsilon(\phi_1),\dots,𝗐_\varepsilon(\phi_4))\bigr|\ge\pi^3\prod_{i< i'}|\sin\pi(\phi_{i'}-\phi_i)|,\qquad|𝗐_\varepsilon(\phi_i)|\le C_d .
```

*Proof.* 𝗐<sub>ε</sub> is holomorphic for |Im ϕ| < ½, because Λ<sub>ε</sub>″ has poles of order 3; and 𝗐<sub>ε</sub>(ϕ+1) = −𝗐<sub>ε</sub>(ϕ). For ε = 0

```math
𝗐_0=(𝖼_\phi^3,\ 𝖼_\phi^2𝗌_\phi,\ \pi𝖼_\phi,\ 2\pi^2𝗌_\phi).
```

On the set of the ϕ with |Im ϕ| ≤ ¼ and distance at least ⅛ from ½+ℤ, Lemma 2 and Cauchy's estimates give |𝗐<sub>ε</sub>−𝗐<sub>0</sub>| ≤ C<sub>d</sub> ε<sup>2</sup>. By the maximum principle in the discs of radius ⅛ around the points of ½+ℤ this holds for all ϕ with |Im ϕ| ≤ ¼.

Since 𝖼 = 𝖼<sup>3</sup>+𝖼𝗌<sup>2</sup> and 𝗌 = 𝗌𝖼<sup>2</sup>+𝗌<sup>3</sup>, column operations and the formula of Vandermonde give

```math
\Delta_0:=\det(𝗐_0(\phi_i))=2\pi^3\det(𝖼_i^3,𝖼_i^2𝗌_i,𝖼_i𝗌_i^2,𝗌_i^3)=2\pi^3\prod_{i< i'}(𝖼_i𝗌_{i'}-𝗌_i𝖼_{i'})=2\pi^3\prod_{i< i'}\sin\pi(\phi_{i'}-\phi_i).
```

Let Δ<sub>ε</sub> = det(𝗐<sub>ε</sub>(ϕ<sub>i</sub>)) and $`\Sigma=\prod_{i<i'}\sin\pi(\phi_{i'}-\phi_i)`$. If ϕ<sub>i′</sub>−ϕ<sub>i</sub> ∈ ℤ, two rows of Δ<sub>ε</sub> are equal up to the sign. So 𝒬 = (Δ<sub>ε</sub>−Δ<sub>0</sub>)/Σ is holomorphic for |Im ϕ<sub>i</sub>| ≤ ¼, and |𝒬| has the period 1 in every variable. By the maximum principle, applied successively in the variables ϕ<sub>i</sub> in the strips |Im ϕ<sub>i</sub>| ≤ i/20, |𝒬| is for real arguments not larger than its supremum over the set |Im ϕ<sub>i</sub>| = i/20 (i = 1,…,4). There $`|\sin\pi(\phi_{i'}-\phi_i)|\ge\sinh(\pi|\mathrm{Im}(\phi_{i'}-\phi_i)|)\ge\sinh\frac\pi{20}`$, so |𝒬| ≤ C<sub>d</sub> ε<sup>2</sup>. For small |ε| it follows that $`|\Delta_\varepsilon|\ge(2\pi^3-C_d\varepsilon^2)|\Sigma|\ge\pi^3|\Sigma|`$. ∎

### 2.3 Combinations of eigenvalues

**Lemma 4.** *Let |ε| ≤ ε<sub>4</sub>, 2 ≤ m ≤ 4, β<sub>1</sub>, …, β<sub>m</sub> ∈ ℝ, $`\rho=\min_{i\ne i'}\|\beta_i-\beta_{i'}\|>0`$, let l<sub>1</sub>, …, l<sub>m</sub> be integers different from 0 with ∑<sub>i</sub> l<sub>i</sub> = 0, ∑<sub>i</sub> |l<sub>i</sub>| ≤ 5, and*

```math
f(\phi)=\sum_{i=1}^ml_i\Lambda_\varepsilon(\phi+\beta_i).
```

*(a) If no ϕ+β<sub>i</sub> belongs to ½+ℤ, then $`\max_{0\le k\le2}|f^{(k)}(\phi)|\ge c_d\,\rho^6`$.*

*(b) For 0 < η ≤ 1 the set {ϕ ∈ [0,1\]: |f(ϕ)| ≤ η} has at most the measure C<sub>d</sub> ρ<sup>−13</sup>η<sup>1/2</sup>.*

*Here c<sub>d</sub>, C<sub>d</sub> > 0 depend only on d.*

*Proof.* (a) Let ϕ<sub>i</sub> = ϕ+β<sub>i</sub> for i ≤ m. If m < 4, choose ϕ<sub>i</sub>, m < i ≤ 4, such that ‖ϕ<sub>i</sub>−ϕ<sub>i′</sub>‖ ≥ ⅒ for i′ < i, and put l<sub>i</sub> = 0 for these i. (The condition excludes a set of measure at most ⅗ in [0,1].) We may also assume cos πϕ<sub>i</sub> ≠ 0 for all i. Then

```math
\sum_{i=1}^4\frac{l_i}{\cos^3\pi\phi_i}\,𝗐_\varepsilon(\phi_i)=\Bigl(\sum_il_i,\,f(\phi),\,f'(\phi),\,f''(\phi)\Bigr)=(0,f(\phi),f'(\phi),f''(\phi)).
```

By Cramer's rule l<sub>1</sub> cos<sup>−3</sup>(πϕ<sub>1</sub>)Δ<sub>ε</sub> is the determinant with the first row (0,f,f′,f″) and the rows 𝗐<sub>ε</sub>(ϕ<sub>i</sub>), i ≥ 2. So $`|\Delta_\varepsilon|\le C_d\max_{k\le2}|f^{(k)}(\phi)|`$. By Lemma 3 and |sin πt| ≥ 2‖t‖ we have $`|\Delta_\varepsilon|\ge\pi^3(2\min(\rho,\frac1{10}))^6\ge c_d\rho^6`$, as ρ ≤ ½.

(b) We may assume that ε<sub>4</sub> is so small that |δ<sub>ε</sub>′| ≤ ⅒ for |Im ϕ| ≤ ¼ (Lemma 2 and Cauchy's estimate). As δ<sub>ε</sub> vanishes on ½+ℤ, the distance of ϕ+δ<sub>ε</sub>(ϕ) to ½+ℤ is for these complex ϕ at least 9/10 of the distance of ϕ, hence $`|\Lambda_\varepsilon(\phi)|\le C_d/\mathrm{dist}(\phi,\frac12+ℤ)`$ for |Im ϕ| ≤ ¼. If D is the distance of ϕ ∈ ℝ to ½+ℤ, the distance D′ of ϕ+δ<sub>ε</sub>(ϕ) to ½+ℤ satisfies $`\frac9{10}D\le D'\le\frac{11}{10}D`$, and |Λ<sub>ε</sub>(ϕ)| = cot πD′.

*Near the poles.* Assume that ϕ+β<sub>i</sub> has a distance D ≤ ρ/40 from ½+ℤ for some i. Then $`|\Lambda_\varepsilon(\phi+\beta_i)|\ge\cot(\frac{11\pi\rho}{400})\ge\frac{11}\rho`$, because τ cot τ ≥ 0.99 for 0 < τ ≤ 11π/800. For i′ ≠ i the distance of ϕ+β<sub>i′</sub> to ½+ℤ is at least $`\frac{39}{40}\rho`$, so $`|\Lambda_\varepsilon(\phi+\beta_{i'})|\le(\pi\cdot\frac9{10}\cdot\frac{39}{40}\rho)^{-1}\le\frac{0.4}\rho`$. Since ∑<sub>i′≠i</sub> |l<sub>i′</sub>| ≤ 4, $`|f(\phi)|\ge\frac{11-1.6}\rho>1\ge\eta`$.

*Away from the poles.* Let 𝒮 be the set of the ϕ ∈ [0,1] for which all ϕ+β<sub>i</sub> have at least the distance ρ/40 from ½+ℤ. It is a union of at most 5 intervals, and by Cauchy's estimates $`|f^{(k)}|\le C_d\rho^{-k-1}\le C_d\rho^{-4}`$ on 𝒮 for k ≤ 3. Divide 𝒮 into at most C<sub>d</sub> ρ<sup>−10</sup> intervals of length at most c′ρ<sup>10</sup>. If c′ is a small constant depending only on d, then by (a) on every such interval ℐ there is k ∈ {0,1,2} with $`|f^{(k)}|\ge\mu:=\frac12c_d\rho^6`$ on ℐ. If k = 0, then |f| ≤ η is possible only for η ≥ μ, and then $`|ℐ|\le c'\rho^{10}(\eta/\mu)^{1/2}`$. If k = 1, then $`|\{\phi\inℐ:|f|\le\eta\}|\le\min(2\eta/\mu,c'\rho^{10})\le(2c'\rho^{10}\eta/\mu)^{1/2}`$. If k = 2, this measure is at most 6(η/μ)<sup>1/2</sup> (the set where |f′| ≤ (ημ)<sup>1/2</sup> is an interval of length at most 2(η/μ)<sup>1/2</sup>, and on the at most two remaining intervals f is monotone with |f′| ≥ (ημ)<sup>1/2</sup>). In all cases it is at most C<sub>d</sub> ρ<sup>−3</sup>η<sup>1/2</sup>, and the sum over all ℐ is at most C<sub>d</sub> ρ<sup>−13</sup>η<sup>1/2</sup>. ∎

### 2.4 The non-resonance condition

**Lemma 5.** *Let |ε| ≤ min(ε<sub>2</sub>,ε<sub>4</sub>). For all ϑ ∈ ℝ outside of a null set, which depends only on ε, α, the following is true for every ς > 2d: there are C<sub>ϑ</sub> ≥ 1 and 𝗊 ∈ ℕ such that the numbers λ<sub>j</sub> = Λ<sub>ε</sub>(ϑ+α·j) satisfy*

```math
|l\cdot\lambda|\ge C_\vartheta^{-1}w_j^{-\varsigma}(1+\mathrm{diam}\,\mathrm{supp}\,l)^{-𝗊}\qquad\text{for all }l\inℤ^J_{\rm fin},\ 1\le|l|\le5,\ \textstyle\sum_il_i=0,\ j\in\mathrm{supp}\,l .
```

*So (N) holds with p = 5 for gauge invariant P.* (C<sub>ϑ</sub> depends also on ς, 𝗊 only on d and σ<sub>α</sub>.)

*Proof.* It is sufficient to consider ϑ ∈ [0,1] and one ς > 2d; then take the union of the null sets for a sequence ς<sub>i</sub> ↓ 2d. As ∑l<sub>i</sub> = 0, |l| is even, so |l| ∈ {2,4} and supp l has m ∈ {2,3,4} elements j<sub>1</sub> = j, j<sub>2</sub>, …, j<sub>m</sub>. Let R = diam supp l. We have l·λ = f(ϑ+α·j) with f as in Lemma 4, β<sub>i</sub> = α·(j<sub>i</sub>−j), and ρ ≥ c<sub>α</sub> R<sup>−σ<sub>α</sub></sup> by (1.2). So

```math
\bigl|\{\vartheta\in[0,1]:|l\cdot\lambda|\le\eta\}\bigr|\le C(1+R)^{13\sigma_\alpha}\eta^{1/2}\qquad(0<\eta\le1).
```

For $`\eta=w_j^{-\varsigma}(1+R)^{-𝗊}`$ the sum of these bounds over all j and all l with j ∈ supp l is at most $`C\sum_jw_j^{-\varsigma/2}\sum_R(1+R)^{3d+13\sigma_\alpha-𝗊/2}<\infty`$, if 𝗊 is large. By the lemma of Borel and Cantelli for almost every ϑ the inequality $`|l\cdot\lambda|\ge w_j^{-\varsigma}(1+R)^{-𝗊}`$ fails only for finitely many pairs (l,j). For each l the set {l·λ = 0} is a null set (η → 0). ∎

### 2.5 From the eigenfunctions to the sites

**Proposition 1.** *Let C<sub>1</sub>, b<sub>\*</sub> ≥ 1, γ<sub>1</sub> ∈ (0,1], p ≥ 4, ς ≥ 0, Ω as in Section 1.4 and $`M>\frac{4d}{p-3}+\varsigma`$. There is ε<sub>0</sub> > 0, depending only on d, C<sub>1</sub>, γ<sub>1</sub>, b<sub>\*</sub>, M, with the following property. Let |ε| ≤ ε<sub>0</sub>, V ∈ ℝ<sup>J</sup>, and let U = (U<sub>xj</sub>)<sub>x,j∈J</sub> be a unitary matrix on ℓ<sup>2</sup>(J) and λ ∈ ℝ<sup>J</sup> such that*

```math
|U_{xj}-\delta_{xj}|\le C_1|\varepsilon|e^{-\gamma_1|x-j|},\qquad V_xU_{xj}+\varepsilon\sum_{|y-x|_1=1}U_{yj}=\lambda_jU_{xj}\qquad(x,j\in J).\qquad(2.7)
```

*Let λ satisfy (N) for the l with ∑l<sub>j</sub> = 0. Then the statements of Theorem 1 (from "There are C ≥ 1" on) are true for the equation (1.6), with φ<sub>j</sub>(x) = U<sub>xj</sub>, and with c<sub>0</sub>(J) in place of ℓ<sup>2</sup>(J) if M ≤ d. The constants C, c, A<sub>0</sub> depend only on $`d,C_1,\gamma_1,b_*,p,\varsigma,\Omega,M`$.*

*Proof.* We put q = Uu, i.e. $`q_x=\sum_jU_{xj}u_j`$, and

```math
P(u,\bar u)=\tfrac12\sum_xb_x\Bigl|\sum_jU_{xj}u_j\Bigr|^4,\qquad E=U^*,\ E_{jx}=\overline{U_{xj}},\qquad\gamma=\tfrac12\gamma_1 .
```

*The assumptions of Theorem 3.* P is gauge invariant, D = 4. The coefficient of $`u_iu_{i'}\bar u_k\bar u_{k'}`$ is bounded by $`Cb_*\sum_x|U_{xi}U_{xi'}U_{xk}U_{xk'}|`$. As $`|U_{xj}|\le Ce^{-\gamma_1|x-j|}`$ and the sum of the distances of x to two of the four points is at least their distance, this is at most $`Ce^{-\frac12\gamma_1\,\mathrm{diam}\{i,i',k,k'\}}\sum_xe^{-\frac12\gamma_1|x-i|}\le Ce^{-\gamma\,\mathrm{diam}\{i,i',k,k'\}}`$. This is (P). The numbers B<sub>ij</sub> in (T) are those of (1.4). Since U is unitary, ∑<sub>i</sub> |U<sub>xi</sub>|<sup>2</sup> = 1 for every x, and so

```math
\sum_{i\ne j}|B_{ij}|\le2b_*\sum_x|U_{xj}|^2(1-|U_{xj}|^2)\le2b_*\Bigl(\sum_{i\ne j}|U_{ji}|^2+\sum_{x\ne j}|U_{xj}|^2\Bigr)\le C\varepsilon^2\le\tfrac1{16},
```

if |ε| is small, and $`\frac12\le|b_j||U_{jj}|^4-b_*\sum_{x\ne j}|U_{xj}|^4\le|B_{jj}|\le b_*\sum_x|U_{xj}|^4\le b_*`$. So (T) holds with b<sub>0</sub> = ½. (E) holds, if $`C_1|\varepsilon|\le\varepsilon_1(d,\gamma,\frac12,b_*,M)`$. So Theorem 3 applies, and we obtain ω, 𝗑, K for u<sup>0</sup> = U<sup>\*</sup> q<sup>0</sup>. We put

```math
𝒦(\theta)=UK(\theta),\qquad𝒦_x(\theta)=\sum_jU_{xj}K_j(\theta).
```

*(c)* By $`a_j\le(1+|x-j|)^Ma_x`$ and (2.7) $`|u_x^0-q_x^0|\le C|\varepsilon|a_x^{1/2}`$. By Theorem 3 (iii) $`|K_j|^2=|u_j^0|^2(1+O(a_j^c))`$, so |K<sub>j</sub>| ≤ Ca<sub>j</sub><sup>1/2</sup> and $`|𝒦_x(\theta)-K_x(\theta)|\le C|\varepsilon|a_x^{1/2}`$. As $`\frac12a_x\le|q_x^0|^2\le a_x`$, we obtain (c) for small ε (independently of p, ς, Ω) and small A.

*(a)* Let u(t) = K(θ+tω) and q = Uu. By (2.7) $`|U_{xj}\lambda_j|\le|V_x||U_{xj}|+|\varepsilon|\sum_{|y-x|_1=1}|U_{yj}|`$. So the series ∑<sub>j</sub> U<sub>xj</sub> u̇<sub>j</sub> converges uniformly in t, and

```math
\mathrm i\dot q_x=\sum_jU_{xj}\lambda_ju_j+\sum_jU_{xj}\frac{\partial P}{\partial\bar u_j}=V_xq_x+\varepsilon\sum_{|y-x|_1=1}q_y+\sum_y\Bigl(\sum_jU_{xj}\overline{U_{yj}}\Bigr)b_y|q_y|^2q_y .
```

The bracket is δ<sub>xy</sub>. So q is a solution of (1.6). As UU<sup>\*</sup> = 1 and the entries decay exponentially, 𝒦(𝗑) = UU<sup>\*</sup> q<sup>0</sup> = q<sup>0</sup>, also if q<sup>0</sup> ∉ ℓ<sup>2</sup>(J). For the uniqueness let q, q′ be solutions on [−τ,τ] with q(0) = q′(0) and |q<sub>x</sub>|, |q<sub>x</sub>′| ≤ X. The functions $`e^{\mathrm iV_xt}(q_x-q'_x)`$ have derivatives which are bounded by $`(2d|\varepsilon|+3b_*X^2)\sup_y|q_y-q_y'|`$. So $`\sup_x|q_x(t)-q_x'(t)|=0`$ by Gronwall's lemma.

*(b)* Every component of 𝒦 is a uniformly convergent series of continuous functions, and |𝒦<sub>x</sub>(θ)|<sup>2</sup> ≤ 2a<sub>x</sub>. So 𝒦 is a continuous map into ℓ<sup>2</sup>(J) if M > d, and into c<sub>0</sub>(J) for every M > 0. 𝒦(θ) = 𝒦(θ′) implies K(θ) = U<sup>\*</sup> 𝒦(θ) = K(θ′) and θ = θ′. Since l·ω ≠ 0 for l ≠ 0, {θ+tω} is dense in 𝕋<sup>J</sup> by Kronecker's theorem. A continuous function on the compact group 𝕋<sup>J</sup>, evaluated along t ↦ 𝗑+tω, is almost periodic.

*(d)* U<sup>\*</sup> q(t) = u(t), and (d) is contained in Theorem 3 (ii), (iii). ∎

*Remark.* Let Q be as in Comment 3 after Theorem 1. Then $`P(u,\bar u)=\frac12\sum_xb_x|(Uu)_x|^4+Q(Uu,\overline{Uu})`$ satisfies (P) with γ = ½ min(γ<sub>1</sub>,γ<sub>Q</sub>): the coefficient of a monomial with the sites j<sub>1</sub>, …, j<sub>n</sub> is bounded by $`C\sum_{x_1,\dots,x_n}e^{-\gamma_Q\,\mathrm{diam}\{x_i\}}\prod_ie^{-\gamma_1|x_i-j_i|}`$, and $`\mathrm{diam}\{j_i\}\le\mathrm{diam}\{x_i\}+2\max_i|x_i-j_i|`$, which gives the exponential decay with the rate ½ min(γ<sub>1</sub>,γ<sub>Q</sub>) and a convergent sum. (T) concerns only the quartic part. The rest of the proof is the same, and ∂Q/∂q̄<sub>x</sub> is Lipschitz on {sup|q<sub>y</sub>| ≤ X} in the supremum norm, with a constant depending on d, D, c<sub>Q</sub>, γ<sub>Q</sub>, X, since at most C(1+r)<sup>(D−1)d</sup> monomials of diameter r contain x.

### 2.6 Proof of Theorem 1

Let M > 4d. Choose ς with 2d < ς < M−2d; this is possible, because M−2d > 2d. Then (1.8) holds with p = 5: $`\frac{4d}{p-3}+\varsigma=2d+\varsigma<M`$. By Lemma 1 the matrix U<sub>xj</sub> = φ<sub>j</sub>(x) is unitary and satisfies (2.7) with V<sub>x</sub> = tan π(ϑ+α·x), γ<sub>1</sub> = ½ (as |x|<sub>1</sub> ≥ |x|). By Lemma 5 (N) holds for all ϑ outside of a null set which depends only on ε and α (we include the countable set of the ϑ with ϑ+α·x ∈ ½+ℤ for some x). So Theorem 1 follows from Proposition 1. The number ε<sub>0</sub> depends only on d, α, b<sub>\*</sub>, M, and not on ϑ, as ε<sub>0</sub> in Proposition 1 does not depend on Ω. ∎

## 3. Limit-periodic potentials: proof of Theorem 2 from Theorem 3

### 3.1 The non-resonance condition

**Lemma 6.** *With probability one the sequence (1.5) has the following property. For every p ≥ 2 there is C<sub>𝖤,p</sub> such that*

```math
|l\cdot𝖤|\ge\Omega_p(\mathrm{diam}\,\mathrm{supp}\,l)^{-1}\quad(l\inℤ^J_{\rm fin},\ 1\le|l|\le p),\qquad\Omega_p(r)=C_{𝖤,p}\,e^{30\log^3(2+r)} .\qquad(3.1)
```

*So (N) holds for every p with ς = 0.*

*Proof.* Fix p. For n ∈ ℕ let $`S_n(l)=\sum_{m\le n}2^{-m^3}\sum_jl_jg_m(j\bmod2^m)`$. If diam supp l < 2<sup>n</sup>, the points of supp l are pairwise different modulo 2<sup>n</sup>. So under the condition that all g<sub>m</sub>, m < n, are given, S<sub>n</sub>(l) is the sum of a constant and of independent variables $`2^{-n^3}l_jg_n(j\bmod2^n)`$, each of which has a density of at most 2<sup>n<sup>3</sup></sup>. Hence the probability of |S<sub>n</sub>(l)| ≤ η is at most 2<sup>1+n<sup>3</sup></sup> η. S<sub>n</sub>(l) depends only on the residues of the points j ∈ supp l modulo 2<sup>n</sup> and on the numbers l<sub>j</sub>; so for the l with 1 ≤ |l| ≤ p, diam supp l < 2<sup>n</sup> there are at most (C<sub>p</sub> 2<sup>nd</sup>)<sup>p</sup> different random variables S<sub>n</sub>(l). With $`\eta_n=2^{-n^3-n^2}`$ the probability that one of them has a modulus ≤ η<sub>n</sub> is at most $`2(C_p2^{nd})^p2^{-n^2}`$, and the sum over n is finite. So with probability one there is n<sub>0</sub> such that |S<sub>n</sub>(l)| > η<sub>n</sub> for n ≥ n<sub>0</sub> and all these l. The rest of the series is at most $`p\sum_{m>n}2^{-m^3}\le2p\,2^{-(n+1)^3}\le\frac12\eta_n`$, if n<sub>0</sub> is large enough. So

```math
|l\cdot𝖤|\ge\tfrac12\,2^{-n^3-n^2}\qquad\text{if }n\ge n_0,\ 1\le|l|\le p,\ \mathrm{diam}\,\mathrm{supp}\,l<2^n .
```

For r = diam supp l take $`n=n_0+1+\lfloor\log_2(1+r)\rfloor`$. Then $`n^3+n^2\le2n^3\le8(n_0+1)^3+8\log_2^3(1+r)`$, and 8 log 2 (log 2)<sup>−3</sup> < 30. ∎

### 3.2 The potential

We use a theorem of J. Pöschel in the form in which it is quoted by D. Damanik and Z. Gan (arXiv:1207.5881v1, Definitions 3.1 and 3.2, Theorem 4.1, and arXiv:1003.1695v3 (3 May 2010), Theorem 5.1, p. 9; the assertion that D̃−D has its diagonal in ℳ, which is needed here, is misprinted in the first source and correct in the second; the original paper was not available to us). Let ℳ be a translation invariant Banach algebra of real sequences on ℤ<sup>d</sup> which contains the constants. A function 𝒬: [0,∞) → [1,∞) is an *approximation function* if $`𝗊(t)=t^{-4}\sup_{x\ge0}𝒬(x)e^{-tx}`$ and $`\inf\prod_{i\ge0}𝗊(t_i)^{2^{-i-1}}`$ (the infimum over the sequences $`t\ge t_0\ge t_1\ge t_2\ge\dots\ge0`$ with ∑<sub>i≥0</sub> t<sub>i</sub> ≤ t) are finite for all t > 0. For matrices 𝒜 = (𝒜<sub>i,j</sub>) let $`\|𝒜\|_s=\sup_k\|(𝒜_{i,i+k})_i\|_{ℳ}e^{|k|s}`$. The theorem says: *Let D be the diagonal matrix with the diagonal 𝖤 ∈ ℳ, and let 𝖤 be distal for ℳ, i.e. $`|𝖤_i-𝖤_{i+k}|\ge𝒬(|k|)^{-1}`$ for all i and k ≠ 0 with an approximation function 𝒬. If ‖𝒫‖<sub>s</sub> is small enough (depending on d, s, σ, 𝒬), 0 < σ ≤ min(1,s/2), there are a diagonal matrix D̃ with diagonal in ℳ and an invertible 𝒰 with 𝒰<sup>−1</sup>(D̃+𝒫)𝒰 = D, $`\|𝒰-1\|_{s-\sigma}\le C\|𝒫\|_s`$ and $`\|\tilde D-D+[𝒫]\|_\infty\le C\|𝒫\|_s^2`$, where [𝒫] is the diagonal part of 𝒫.* (In general the condition "distal for ℳ" means that the sequences (𝖤<sub>i</sub>−𝖤<sub>i+k</sub>)<sup>−1</sup> belong to ℳ and have at most the norm 𝒬(|k|).)

Let ℳ be the closure in ℓ<sup>∞</sup>(ℤ<sup>d</sup>) of the set of the real sequences which are periodic with respect to 2<sup>n</sup> ℤ<sup>d</sup> for some n. It is a translation invariant Banach algebra. If v ∈ ℳ and inf|v<sub>i</sub>| > 0, then 1/v ∈ ℳ. All elements of ℳ are limit-periodic, and 𝖤 ∈ ℳ. By (3.1) with p = 2, l = δ<sub>i</sub>−δ<sub>i+k</sub>, 𝖤 is distal with 𝒬 = Ω<sub>2</sub>. This is an approximation function: $`\sup_x\Omega_2(x)e^{-tx}\le C\exp(C\log^3(2+t^{-1}))`$, and for t<sub>i</sub> = 2<sup>−i−1</sup> t we have $`\log𝗊(t_i)\le C_t(1+i)^3`$, so $`\sum_i2^{-i-1}\log𝗊(t_i)<\infty`$.

We apply the theorem with 𝒫 = ε𝐓, s = 2, σ = 1. We have ‖𝒫‖<sub>2</sub> = e<sup>2</sup>|ε| and [𝒫] = 0. For |ε| ≤ ε<sub>𝖤</sub> we obtain a diagonal matrix with the diagonal V ∈ ℳ, ‖V−𝖤‖<sub>∞</sub> ≤ C<sub>𝖤</sub> ε<sup>2</sup>, and a real matrix 𝒰 with $`(V+\varepsilon𝐓)\,𝒰_{\cdot j}=𝖤_j\,𝒰_{\cdot j}`$ and $`|𝒰_{xj}-\delta_{xj}|\le C_{𝖤}|\varepsilon|e^{-|x-j|}`$. The columns of 𝒰 are eigenvectors of a bounded symmetric operator for pairwise different eigenvalues, hence orthogonal, and their norms are 1+O(ε). Let $`U_{xj}=𝒰_{xj}/\|𝒰_{\cdot j}\|`$. This is an isometry of ℓ<sup>2</sup>(J) with $`|U_{xj}-\delta_{xj}|\le C_{𝖤}'|\varepsilon|e^{-|x-j|}`$, and for small |ε| it is invertible, hence unitary. This proves part (1) of Theorem 2 with φ<sub>j</sub>(x) = U<sub>xj</sub>.

### 3.3 Proof of Theorem 2

Let 𝖤 have the property of Lemma 6. Given M > 0 and b<sub>\*</sub> ≥ 1, choose p ≥ 4 with $`M>\frac{4d}{p-3}`$. U satisfies (2.7) with λ = 𝖤, γ<sub>1</sub> = 1 and C<sub>1</sub> = C<sub>𝖤</sub>′, and λ satisfies (N) with ς = 0, Ω = Ω<sub>p</sub>. So part (2) follows from Proposition 1 for $`|\varepsilon|\le\min(\varepsilon_{𝖤},\varepsilon_0(d,C_{𝖤}',1,b_*,M))`$. ∎

## 4. Scales and functions of logarithmic range

In Sections 4–10 the assumptions of Theorem 3 hold. C and c > 0 denote constants which depend only on the given quantities $`d,D,c_0,\gamma,b_0,b_*,p,\varsigma,\Omega,M`$, and "A small" means 0 < A ≤ A<sub>0</sub> with A<sub>0</sub> depending only on these quantities. The number ε<sub>1</sub> is fixed in (6.1). The letters α, E, ρ have no longer the meaning of Sections 2 and 3.

### 4.1 The scales

Let s = ⅒, as in [A] and [D], and

```math
\beta=\frac\varsigma M,\qquad n_*=1+\frac{(p-3)(1-\beta)}4 .
```

By (1.8) β < 1 and $`M(n_*-1)=\frac{(p-3)(M-\varsigma)}4>d`$. Fix κ ∈ (0,⅛], $`\kappa\le\frac{1-\beta}4`$, depending only on the given quantities, with

```math
M(n_*-1-3\kappa)>d .\qquad(4.1)
```

In particular n<sub>\*</sub> > 1+3κ. For j ∈ J let

```math
\nu_j=a_j^{\,n_*-3\kappa},\qquad\tau_j=a_j^{\,n_*-2\kappa},\qquad I_j=a_j^{\,n_*-\kappa},\qquad\hat I_j=2^{-15}a_j,
```

$`m_0=\lfloor\frac\kappa{10}\log_2\frac1A\rfloor`$ and $`g_{0,j}=2^{-m_0}/\tau_j`$. So $`I_j\le\tau_j\le\nu_j\le a_j\le A`$, and

```math
A^{\kappa/10}\le2^{-m_0}\le2A^{\kappa/10},\qquad\tau_j\le2^{-m_0},\qquad1\le g_{0,j}\le\tau_j^{-1}.\qquad(4.2)
```

ν<sub>j</sub> will be the lower bound for the divisors at the site j, I<sub>j</sub> the unit of the action variable, and 2τ<sub>j</sub> the length of the edges of the boxes of parameters. The choice is explained by the relations

```math
I_j^2=\nu_jI_j\,a_j^{2\kappa},\qquad a_j^{2n_*}=\nu_jI_j\,a_j^{4\kappa},\qquad2n_*=\tfrac{p+1}2-\tfrac{p-3}2\beta,\qquad\sum_j\frac{\nu_j}{a_j}=\sum_ja_j^{\,n_*-1-3\kappa}\le CA^{n_*-1-3\kappa}.\qquad(4.3)
```

The first one says that the twist, in the unit I<sub>j</sub>, is smaller than the divisors. The second one says the same of the coupling which remains after the first normal form; its size will be a<sub>j</sub><sup>2n<sub>\*</sub></sup>. The last one will be the probability of a resonance.

*The relation ≺.* For families X = (X<sub>k</sub>), Y = (Y<sub>k</sub>) of nonnegative numbers, X ≺ Y (or X<sub>k</sub> ≺ Y<sub>k</sub>) means: for every δ > 0 there is a constant C<sub>δ</sub>, depending only on δ, on the given quantities, and on the integers ℓ, n, … which occur in the context, such that $`X_k\le C_\delta a_k^{-\delta}Y_k`$ for all k and all A ∈ (0,1] (or all small A). In particular the constants do not depend on N (the size of the volume), on λ and on the parameters. If the families depend on further indices (sites, monomials, vectors l), the constants C<sub>δ</sub> do not depend on them. The relation is transitive, and compatible with finite sums, products, and with positive powers. Since a<sub>k</sub> ≤ A, X<sub>k</sub> ≺ a<sub>k</sub><sup>x</sup> implies X<sub>k</sub> ≤ a<sub>k</sub><sup>x′</sup> for every x′ < x, if A is small.

### 4.2 Sets of logarithmic diameter

Let C<sub>0</sub> ≥ 1 be such that

```math
\tfrac1{20}\gamma C_0\ge3n_*+23+\tfrac{2d}M,\qquad\varrho_k=C_0\log\tfrac1{a_k}\quad(k\in J).\qquad(4.4)
```

For ℓ ∈ ℕ let ℛ<sub>ℓ</sub> be the set of the finite non-empty sets 𝖠 ⊂ J with diam 𝖠 ≤ ℓϱ<sub>k</sub> for all k ∈ 𝖠. Non-empty subsets of elements of ℛ<sub>ℓ</sub> are elements of ℛ<sub>ℓ</sub>. If ℓ is fixed and A is small (depending also on ℓ), the following is true.

* (R1) If j, k ∈ 𝖠 ∈ ℛ<sub>ℓ</sub>, then a<sub>j</sub> ≤ (1+ℓϱ<sub>k</sub>)<sup>M</sup> a<sub>k</sub> and ϱ<sub>j</sub> ≤ 2ϱ<sub>k</sub>. So a<sub>j</sub><sup>x</sup> ≺ a<sub>k</sub><sup>x</sup> for every x ∈ ℝ.
* (R2) If 𝖠, 𝖠<sub>1</sub>, 𝖠<sub>2</sub>, … ∈ ℛ<sub>ℓ</sub> (finitely many sets, their number is arbitrary) and 𝖠∩𝖠<sub>i</sub> ≠ ∅ for all i, then $`𝖠\cup\bigcup_i𝖠_i\inℛ_{10\ell}`$.
* (R3) The number of the j ∈ J with |j−k| ≤ ℓϱ<sub>k</sub> is ≺ 1, and Ω(ℓϱ<sub>k</sub>) ≺ 1.

*Proof.* (R1) w<sub>k</sub> ≤ w<sub>j</sub>(1+|j−k|) gives the first inequality, and $`\log\frac1{a_j}\le\log\frac1{a_k}+M\log(1+\ell\varrho_k)`$ if the roles of j, k are exchanged. For small A $`\log\frac1{a_k}`$ is large, and the last term is at most $`\log\frac1{a_k}`$. (R2) If k ∈ 𝖠, then with j ∈ 𝖠∩𝖠<sub>i</sub> diam 𝖠<sub>i</sub> ≤ ℓϱ<sub>j</sub> ≤ 2ℓϱ<sub>k</sub>, so the union has at most the diameter 5ℓϱ<sub>k</sub>. If k ∈ 𝖠<sub>i</sub>, choose j ∈ 𝖠∩𝖠<sub>i</sub>; then the diameter is at most 5ℓϱ<sub>j</sub> ≤ 10ℓϱ<sub>k</sub>. (R3) follows from log Ω(r) = o(r). ∎

Only finitely many values of ℓ will occur, and they depend only on the given quantities. "A small" includes that (R1)–(R3) hold for them.

### 4.3 Polynomials

Let Λ = Λ<sub>N</sub> = {j ∈ J: |j| ≤ N}. For n ≥ 2, ℓ ≥ 1 let 𝒫<sub>n,ℓ</sub> be the set of the polynomials $`G=\sum G_{𝐚𝐚'}u^{𝐚}\bar u^{𝐚'}`$ in u<sub>j</sub>, ū<sub>j</sub>, j ∈ Λ, which are homogeneous of degree n, such that supp(𝐚,𝐚′) ∈ ℛ<sub>ℓ</sub> if G<sub>𝐚𝐚′</sub> ≠ 0. For x ∈ ℝ we write

```math
G\prec a^x\qquad\text{if}\qquad\max\{|G_{𝐚𝐚'}|:k\in\mathrm{supp}(𝐚,𝐚')\}\prec a_k^x\quad(k\in\Lambda).
```

The Poisson bracket is

```math
\{G,H\}=-\mathrm i\sum_{j\in\Lambda}\Bigl(\frac{\partial G}{\partial u_j}\frac{\partial H}{\partial\bar u_j}-\frac{\partial G}{\partial\bar u_j}\frac{\partial H}{\partial u_j}\Bigr),\qquad\mathrm{ad}_FG=\{G,F\}.\qquad(4.5)
```

If H is real, $`\frac d{dt}G(u(t))=\{G,H\}(u(t))`$ for the solutions of $`\mathrm i\dot u_j=\partial H/\partial\bar u_j`$. With $`N_\lambda=\sum_{j\in\Lambda}\lambda_j|u_j|^2`$ we have

```math
\{N_\lambda,u^{𝐚}\bar u^{𝐚'}\}=\mathrm i\bigl((𝐚-𝐚')\cdot\lambda\bigr)u^{𝐚}\bar u^{𝐚'}.\qquad(4.6)
```

**Lemma 7.** *Let G ∈ 𝒫<sub>n,ℓ</sub>, H ∈ 𝒫<sub>n′,ℓ′</sub>, G ≺ a<sup>x</sup>, H ≺ a<sup>x′</sup>. Then $`\{G,H\}\in𝒫_{n+n'-2,\,10(\ell+\ell')}`$ and {G,H} ≺ a<sup>x+x′</sup>.*

*Proof.* A monomial of {G,H} comes from a monomial of G and a monomial of H with a common site j. Its support is contained in the union 𝖠 of the two supports, and 𝖠 ∈ ℛ<sub>10(ℓ+ℓ′)</sub> by (R2). Let k ∈ 𝖠. By (R3) the number of these pairs is ≺ 1, since all sites of 𝖠 lie in the ball of radius 10(ℓ+ℓ′)ϱ<sub>k</sub> around k. By (R1) the coefficients are ≺ a<sub>j</sub><sup>x</sup> ≺ a<sub>k</sub><sup>x</sup> and ≺ a<sub>j</sub><sup>x′</sup> ≺ a<sub>k</sub><sup>x′</sup>, and the differentiations give a factor of at most nn′. ∎

### 4.4 Series

We use series in (θ,y,η). For $`\lambda=(l,m,\alpha)\inℤ^\Lambda\timesℕ_0^\Lambda\timesℕ_0^\Lambda`$ let $`e_\lambda=e^{\mathrm il\cdot\theta}y^m\eta^\alpha`$, |λ| = |l|+|m|+|α|, $`\mathrm{supp}\,\lambda=\{j:(l_j,m_j,\alpha_j)\ne0\}`$, and λ ∋ k means k ∈ supp λ. (From here on λ without an index is such a triple; the numbers λ<sub>j</sub> are those of (1.7).) Let ℱ<sub>ℓ</sub> be the set of the series F = ∑<sub>λ</sub> F<sub>λ</sub> e<sub>λ</sub> such that |l| ≤ ℓ and supp λ ∈ ℛ<sub>ℓ</sub> for all λ ≠ 0 with F<sub>λ</sub> ≠ 0. For 0 ≤ σ ≤ 2 let

```math
𝗇_{k,\sigma}(F)=\Bigl(\sum_{\lambda\ni k}|F_\lambda|^se^{s\sigma|\lambda|}\Bigr)^{1/s}\qquad(k\in\Lambda).\qquad(4.7)
```

For h = I or h = Î let $`\{F,G\}_h=\sum_jh_j^{-1}(\partial_{\theta_j}F\,\partial_{y_j}G-\partial_{y_j}F\,\partial_{\theta_j}G)`$.

**Lemma 8.** *Let F ∈ ℱ<sub>ℓ</sub>, G ∈ ℱ<sub>ℓ′</sub>, 𝗇<sub>k,σ</sub>(F) ≺ a<sub>k</sub><sup>x</sup>, 𝗇<sub>k,σ</sub>(G) ≺ a<sub>k</sub><sup>x′</sup>, 0 < δ ≤ 1, δ ≤ σ ≤ 2. Then {F,G}<sub>h</sub> ∈ ℱ<sub>10(ℓ+ℓ′)</sub> and $`𝗇_{k,\sigma-\delta}(\{F,G\}_h)\prec h_k^{-1}a_k^{x+x'}`$ (with constants which depend also on δ).*

*Proof.* We have $`\{F,G\}_h=\sum_jh_j^{-1}\sum_{\lambda\ni j,\,\mu\ni j}\mathrm i(l_jm_j'-m_jl_j')F_\lambda G_\mu\,y_j^{-1}e_{\lambda+\mu}`$ with λ = (l,m,α), μ = (l′,m′,α′). The support of such a monomial is contained in $`\mathrm{supp}\,\lambda\cup\mathrm{supp}\,\mu\inℛ_{10(\ell+\ell')}`$. If it contains k, then k ∈ supp λ, |j−k| ≤ ℓϱ<sub>k</sub>, or k ∈ supp μ, |j−k| ≤ ℓ′ϱ<sub>k</sub>. As $`|l_jm_j'-m_jl_j'|\le|\lambda||\mu|`$ and $`n^s\le n\le\frac4\delta e^{s\delta n}`$ for n ∈ ℕ, 𝗇<sub>k,σ−δ</sub>({F,G}<sub>h</sub>)<sup>s</sup> is at most

```math
\Bigl(\frac4\delta\Bigr)^2\Bigl[𝗇_{k,\sigma}(F)^s\sum_{|j-k|\le\ell\varrho_k}{}^{\!\!\!\!*}\,h_j^{-s}𝗇_{j,\sigma}(G)^s+𝗇_{k,\sigma}(G)^s\sum_{|j-k|\le\ell'\varrho_k}{}^{\!\!\!\!*}\,h_j^{-s}𝗇_{j,\sigma}(F)^s\Bigr],
```

where the star means that j and k belong to a common element of ℛ<sub>ℓ</sub>, respectively ℛ<sub>ℓ′</sub>. Now use (R1) and (R3). ∎

## 5. The first normal form

Let P<sup>(N)</sup> be the sum of the terms of P with supp(𝐚,𝐚′) ⊂ Λ = Λ<sub>N</sub>, and H<sup>(N)</sup> = N<sub>λ</sub>+P<sup>(N)</sup> on ℂ<sup>Λ</sup>. We write

```math
P^{(N)}=P^{\le}+P^>,\qquad P^{\le}=\sum_{n=4}^DP_n,\quad P_n\in𝒫_{n,1},
```

where P<sup>≤</sup> contains the terms with supp(𝐚,𝐚′) ∈ ℛ<sub>1</sub>, and P<sub>n</sub> is its part of degree n. By (P) P<sub>n</sub> ≺ 1 (= a<sup>0</sup>). Let K<sub>1</sub> be the smallest integer with

```math
K_1\ge p,\qquad\tfrac1{10}K_1(1-\beta)\ge3n_*+23+\tfrac{2d}M,\qquad(K_1+1)(1-\beta)\ge n_*+2 .\qquad(5.1)
```

If the flow φ<sub>F</sub><sup>t</sup> of $`\mathrm i\dot u_j=\partial F/\partial\bar u_j`$, F real, is defined for 0 ≤ t ≤ 1, Taylor's formula in t gives, by $`\frac d{dt}G\circ\varphi_F^t=(\mathrm{ad}_FG)\circ\varphi_F^t`$,

```math
G\circ\varphi_F^1=\sum_{n=0}^{K_1}\frac1{n!}\mathrm{ad}_F^nG+\int_0^1\frac{(1-t)^{K_1}}{K_1!}(\mathrm{ad}_F^{K_1+1}G)\circ\varphi_F^t\,dt .\qquad(5.2)
```

**Lemma 9.** *There are ℓ<sub>0</sub>, n<sub>max</sub> ∈ ℕ, depending only on the given quantities, and real polynomials $`F_n,Z_n\in𝒫_{n,\ell_0}`$ (4 ≤ n ≤ p), $`T_{1,n}\in𝒫_{n,\ell_0}`$ (p < n ≤ n<sub>max</sub>), $`T_{2,n}\in𝒫_{n,\ell_0}`$ (2K<sub>1</sub>+4 ≤ n ≤ n<sub>max</sub>), such that Z<sub>n</sub> contains only monomials with 𝐚 = 𝐚′, $`Z_4=\frac12\sum_{\{i,j\}\inℛ_1}B_{ij}|u_i|^2|u_j|^2`$ (the sum over the i, j ∈ Λ with {i,j} ∈ ℛ<sub>1</sub>),*

```math
F_n\prec a^{-\frac{n-2}2\beta},\qquad Z_n,\ T_{1,n},\ T_{2,n}\prec a^{-\frac{n-4}2\beta},\qquad(5.3)
```

*and with $`F_B=\sum_{n=4}^pF_n`$, $`Z_B=\sum_{n=4}^pZ_n`$, T<sub>i</sub> = ∑<sub>n</sub> T<sub>i,n</sub>, wherever the flow is defined,*

```math
(N_\lambda+P^\le)\circ\varphi_{F_B}^1=N_\lambda+Z_B+T_1+\int_0^1\frac{(1-t)^{K_1}}{K_1!}\,T_2\circ\varphi_{F_B}^t\,dt .\qquad(5.4)
```

*Proof.* For n = 4, …, p we define recursively

```math
Y_n=\sum_{k\ge2}\frac1{k!}\sum\mathrm{ad}_{F_{n_1}}\cdots\mathrm{ad}_{F_{n_k}}N_\lambda+\sum_{k\ge0}\frac1{k!}\sum\mathrm{ad}_{F_{n_1}}\cdots\mathrm{ad}_{F_{n_k}}P_m,
```

where the inner sums run over all n<sub>i</sub> ≥ 4, m ≥ 4, for which the term has the degree n, i.e. 2 + ∑<sub>i</sub> (n<sub>i</sub>−2) = n, respectively m + ∑<sub>i</sub> (n<sub>i</sub>−2) = n. (An operator ad<sub>F<sub>n<sub>i</sub></sub></sub> raises the degree by n<sub>i</sub>−2 ≥ 2. So the sums are finite, and only F<sub>n<sub>i</sub></sub> with n<sub>i</sub> < n occur; Y<sub>4</sub> = P<sub>4</sub>.) Z<sub>n</sub> is the part of Y<sub>n</sub> with 𝐚 = 𝐚′, and F<sub>n</sub> has the coefficients

```math
(F_n)_{𝐚𝐚'}=\frac{\mathrm i\,(Y_n)_{𝐚𝐚'}}{(𝐚-𝐚')\cdot\lambda}\quad(𝐚\ne𝐚'),\qquad(F_n)_{𝐚𝐚}=0 .
```

By (4.6) $`\mathrm{ad}_{F_n}N_\lambda=\{N_\lambda,F_n\}=Z_n-Y_n`$. If P is gauge invariant, so are all these polynomials. If Y<sub>n</sub> is real, then F<sub>n</sub> and Z<sub>n</sub> are real.

*The divisors.* Let (Y<sub>n</sub>)<sub>𝐚𝐚′</sub> ≠ 0, 𝐚 ≠ 𝐚′, l = 𝐚−𝐚′. Then 1 ≤ |l| ≤ n ≤ p, and ∑<sub>j</sub> l<sub>j</sub> = 0 in the gauge invariant case. Let k ∈ 𝖠 = supp(𝐚,𝐚′) ∈ ℛ<sub>ℓ</sub> and j ∈ supp l ⊂ 𝖠. As $`w_j^{-\varsigma}=(a_j/A)^\beta\ge a_j^\beta`$, (N), (R1) and (R3) give $`|l\cdot\lambda|^{-1}\le a_j^{-\beta}\Omega(\ell\varrho_k)\prec a_k^{-\beta}`$.

*Estimates.* We claim $`Y_n,Z_n\prec a^{-\frac{n-4}2\beta}`$, $`F_n\prec a^{-\frac{n-2}2\beta}`$, and that the supports belong to ℛ<sub>ℓ</sub> with some ℓ which depends only on n. For n = 4 this is clear. Let it be true for smaller indices. By Lemma 7 a term $`\mathrm{ad}_{F_{n_1}}\cdots\mathrm{ad}_{F_{n_k}}P_m`$ is $`\prec a^{-\sum\frac{n_i-2}2\beta}`$, and $`\sum_i(n_i-2)=n-m\le n-4`$. In a term $`\mathrm{ad}_{F_{n_1}}\cdots\mathrm{ad}_{F_{n_k}}N_\lambda`$ the innermost factor is $`Z_{n_k}-Y_{n_k}\prec a^{-\frac{n_k-4}2\beta}`$; so the term is ≺ a<sup>−xβ</sup> with

```math
x=\tfrac12(n_k-4)+\tfrac12\sum_{i< k}(n_i-2)=\tfrac12\sum_{i\le k}(n_i-2)-1=\tfrac{n-4}2 .
```

This gives the claim for Y<sub>n</sub>, Z<sub>n</sub>, and with the estimate of the divisors for F<sub>n</sub>.

*The formula (5.4).* Apply (5.2) to G = N<sub>λ</sub>+P<sup>≤</sup>, F = F<sub>B</sub>, and insert F<sub>B</sub> = ∑F<sub>n</sub> into the finite sum. The terms of degree 2 give N<sub>λ</sub>. A term with k operators has at least the degree 2+2k. So for n ≤ p all terms of degree n have k ≤ p ≤ K<sub>1</sub>, and their sum is $`Y_n+\mathrm{ad}_{F_n}N_\lambda=Z_n`$. Let T<sub>1</sub> be the sum of the terms of degree > p, and $`T_2=\mathrm{ad}_{F_B}^{K_1+1}(N_\lambda+P^\le)`$, whose terms have at least the degree 2+2(K<sub>1</sub>+1). The estimates of T<sub>i,n</sub> are obtained by the same computation as those of Y<sub>n</sub> (the computation of x is valid for all k ≥ 1). ∎

*The sizes.* If |u<sub>j</sub>| is of the order a<sub>j</sub><sup>1/2</sup>, a polynomial G ∈ 𝒫<sub>n,ℓ</sub> with $`G\prec a^{-\frac{n-4}2\beta}`$ has at the site k the size $`a_k^{\frac n2-\frac{n-4}2\beta}=a_k^{2+\frac{n-4}2(1-\beta)}`$, up to factors a<sub>k</sub><sup>−δ</sup>. As β < 1, it decreases with n. (A term of degree n contains at most $`\frac{n-4}2`$ divisors, because every bracket with some F<sub>n<sub>i</sub></sub> raises the degree by at least 2.) For n = p+1 it is a<sub>k</sub><sup>2n<sub>\*</sub></sup>, see (4.3).

## 6. The given point, boxes of parameters, first exclusion

### 6.1 The amplitudes in finite volume

Let $`\rho_{jx}=e^{\gamma|j-x|/2}(1+|j-x|)^{M/2}`$. Since ρ<sub>jx</sub> ≤ ρ<sub>ji</sub> ρ<sub>ix</sub>,

```math
\|X\|_\rho=\max\Bigl(\sup_j\sum_x\rho_{jx}|X_{jx}|,\ \sup_x\sum_j\rho_{jx}|X_{jx}|\Bigr)
```

is a norm of matrices with ‖XX′‖<sub>ρ</sub> ≤ ‖X‖<sub>ρ</sub>‖X′‖<sub>ρ</sub>. Let $`E_N=(E_{jx})_{j,x\in\Lambda_N}`$. By (E) $`\|E_N-1\|_\rho\le\varepsilon_1\sum_{x\inℤ^d}e^{-\gamma|x|/2}(1+|x|)^{M/2}`$. We choose ε<sub>1</sub>, depending only on d, γ, b<sub>0</sub>, b<sub>\*</sub>, M, such that for all N

```math
\|E_N-1\|_\rho\le e_*:=\frac{b_0}{100\,b_*}\le\frac1{100},\qquad\text{and the same for }E .\qquad(6.1)
```

Let $`{𝖠𝗇}_N=\{q\inℂ^\Lambda:\frac12a_x\le|q_x|^2\le a_x\ (x\in\Lambda)\}`$, Λ = Λ<sub>N</sub>, and $`𝒰_N=E_N({𝖠𝗇}_N)`$. For $`q\in{𝖠𝗇}_N`$, u = E<sub>N</sub> q we have $`|q_x|\le a_x^{1/2}\le(1+|j-x|)^{M/2}a_j^{1/2}`$, hence

```math
|u_j-q_j|\le e_*a_j^{1/2}\le\tfrac1{100}a_j^{1/2},\qquad0.48\,a_j\le|u_j|^2\le1.03\,a_j\qquad(j\in\Lambda).\qquad(6.2)
```

The random vector q<sup>0</sup>|<sub>Λ</sub> is uniformly distributed on $`{𝖠𝗇}_N`$. So u<sup>(N)</sup> := E<sub>N</sub>(q<sup>0</sup>|<sub>Λ</sub>) is uniformly distributed (with respect to the Lebesgue measure) on the compact set 𝒰<sub>N</sub>. ℙ denotes probabilities with respect to 𝐦.

### 6.2 Coordinates and boxes

For u ∈ ℂ<sup>Λ</sup> with u<sub>j</sub> ≠ 0 for all j let

```math
v_j=B_{jj}|u_j|^2,\qquad\theta_j^0=-\arg u_j\in𝕋,\qquad\text{i.e.}\quad u_j=(v_j/B_{jj})^{1/2}e^{-\mathrm i\theta_j^0}.\qquad(6.3)
```

The Lebesgue measure on ℂ<sup>Λ</sup> is a constant multiple of ∏<sub>j</sub> dv<sub>j</sub> dθ<sub>j</sub><sup>0</sup>. So in the coordinates (v,θ<sup>0</sup>) the law of u<sup>(N)</sup> has a constant density on (the image of) 𝒰<sub>N</sub>. The boxes

```math
𝖡=\prod_{j\in\Lambda}[v_j^0-\tau_j,v_j^0+\tau_j],\qquad v_j^0\in(2ℤ+1)\tau_j,
```

cover ℝ<sup>Λ</sup>, and their interiors are disjoint. We use only the boxes with v<sub>j</sub><sup>0</sup>/B<sub>jj</sub> > 0 for all j ∈ Λ; they cover all v which occur in (6.3). (Their boundaries form a null set, which is removed from all sets of good points.) On a box 𝖡 we write

```math
v_j=v_j^0+\tau_j\eta_j,\quad\eta\in[-1,1]^\Lambda,\qquad\xi_j=v_j/B_{jj},\qquad\xi_j^0=v_j^0/B_{jj}.\qquad(6.4)
```

*We shall always fix a box 𝖡 and the angles θ<sup>0</sup>, and use η, or v ∈ 𝖡, as the parameter.* If 𝖡×{θ<sup>0</sup>} contains a point of 𝒰<sub>N</sub>, then for small A, since τ<sub>j</sub> ≤ a<sub>j</sub><sup>1+κ</sup>,

```math
0.4\,a_j\le\xi_j,\xi_j^0\le1.1\,a_j\qquad\text{for all }\eta\in[-1,1]^\Lambda .\qquad(6.5)
```

### 6.3 The approximate normal coordinates of the given point

Let 𝒥<sub>j</sub> = |u<sub>j</sub>|<sup>2</sup>. For u ∈ ℂ<sup>Λ</sup> let

```math
\xi_j'(u)=\sum_{n=0}^{K_1}\frac{(-1)^n}{n!}\bigl(\mathrm{ad}_{F_B}^n𝒥_j\bigr)(u),\qquad\omega_j^B(u)=\lambda_j+\frac{\partial Z_B}{\partial𝒥_j}(\xi'(u)),\qquad(6.6)
```

where Z<sub>B</sub> is regarded as a polynomial in the 𝒥<sub>i</sub>. By Taylor's formula ξ′<sub>j</sub>(u) is an approximate value of 𝒥<sub>j</sub> at the point φ<sub>F<sub>B</sub></sub><sup>−1</sup>(u), and ω<sup>B</sup>(u) is approximately the frequency vector of N<sub>λ</sub>+Z<sub>B</sub> at this point. Let B<sup>≤</sup><sub>jm</sub> = B<sub>jm</sub> if {j,m} ∈ ℛ<sub>1</sub>, and B<sup>≤</sup><sub>jm</sub> = 0 otherwise. By Lemma 9

```math
\omega_j^B=\lambda_j+\sum_{m\in\Lambda}B^\le_{jm}𝒥_m+r_j,\qquad r_j=\sum_{m\in\Lambda}B_{jm}^\le(\xi_m'-𝒥_m)+\sum_{n=5}^p\frac{\partial Z_n}{\partial𝒥_j}(\xi').\qquad(6.7)
```

ξ′<sub>j</sub> and r<sub>j</sub> are polynomials in u, ū. For a function f of η, f = ∑<sub>α</sub> f<sub>α</sub> η<sup>α</sup>, let $`𝗇(f)=(\sum_\alpha|f_\alpha|^se^{2s|\alpha|})^{1/s}`$.

**Lemma 10.** *There is ℓ<sub>1</sub>, depending only on the given quantities, such that:*

*(a) ξ<sub>j</sub>′−𝒥<sub>j</sub> and r<sub>j</sub> are sums of monomials in u, ū, the union of whose supports with {j} belongs to ℛ<sub>ℓ<sub>1</sub></sub>. Their number is ≺ 1, their degrees are bounded, and the modulus of each of them, at all u with |u<sub>i</sub>| ≤ 2a<sub>i</sub><sup>1/2</sup> (i ∈ Λ), is ≺ a<sub>j</sub><sup>2−β</sup>.*

*(b) Let (6.5) hold for 𝖡, let θ<sup>0</sup> be fixed, and regard these polynomials as functions of η by (6.3), (6.4). They are power series in η which contain only η<sup>α</sup> with supp α∪{j} ∈ ℛ<sub>ℓ<sub>1</sub></sub>, and*

```math
𝗇(\xi_j'-\xi_j)\prec a_j^{2-\beta},\qquad𝗇(r_j)\prec a_j^{2-\beta},\qquad𝗇(r_j-r_j|_{\eta=0})\prec\tau_ja_j^{1-\beta},\qquad𝗇(\omega_j^B-\omega_j^B|_{\eta=0})\prec\tau_j .
```

*Proof.* (a) By (4.5) {𝒥<sub>j</sub>,F<sub>n</sub>} consists of the monomials of F<sub>n</sub> which contain j, multiplied by $`\mathrm i(𝐚_j-𝐚'_j)`$. Let G be a sum of ≺ 1 monomials with coefficients ≺ a<sub>j</sub><sup>x</sup>, to each of which a set 𝖠 ∈ ℛ<sub>ℓ</sub> with j ∈ 𝖠 is attached that contains its support. The proof of Lemma 7 shows the same for {G,F<sub>n</sub>}, with $`x-\frac{n-2}2\beta`$ in place of x and ℓ′ = 10(ℓ+ℓ<sub>0</sub>) in place of ℓ. So by (5.3) and Lemma 7 $`\mathrm{ad}_{F_{n_k}}\cdots\mathrm{ad}_{F_{n_1}}𝒥_j`$ (k ≥ 1) is a homogeneous polynomial of degree 2 + ∑<sub>i</sub> (n<sub>i</sub>−2) with coefficients $`\prec a_j^{-\sum\frac{n_i-2}2\beta}`$, all of whose monomials come from sets of ℛ<sub>ℓ</sub> which contain j. For |u<sub>i</sub>| ≤ 2a<sub>i</sub><sup>1/2</sup> their moduli are ≺ a<sub>j</sub><sup>x</sup> with

```math
x=1+\sum_{i=1}^k\frac{n_i-2}2(1-\beta)\ge2-\beta .
```

This is the assertion for ξ′<sub>j</sub>−𝒥<sub>j</sub>. In (6.7) the first sum is ≺ a<sub>j</sub><sup>2−β</sup>. ∂Z<sub>n</sub>/∂𝒥<sub>j</sub> is a homogeneous polynomial of degree n/2−1 in the 𝒥<sub>i</sub>, n ≥ 6 (Z<sub>5</sub> = 0, since |𝐚| = |𝐚′| for 𝐚 = 𝐚′), with coefficients $`\prec a_j^{-\frac{n-4}2\beta}`$, and $`\xi_i'=𝒥_i+(\xi_i'-𝒥_i)`$. So its size is $`\prec a_j^{\frac n2-1-\frac{n-4}2\beta}`$, and $`\frac n2-1-\frac{n-4}2\beta=1+\frac{n-4}2(1-\beta)\ge2-\beta`$. The supports are treated with (R2).

(b) By (6.3), (6.4) $`u_i=(\xi_i^0)^{1/2}(1+\frac{\tau_i}{v_i^0}\eta_i)^{1/2}e^{-\mathrm i\theta_i^0}`$, and by (6.5) $`|\tau_i/v_i^0|\le Ca_i^{\kappa}`$. So for small A the powers $`(1+\frac{\tau_i}{v_i^0}\eta_i)^{n/2}`$ are power series in η<sub>i</sub> with 𝗇(·) ≤ C, and a monomial in u, ū has at most the 𝗇 of the order of its size. If the value at η = 0 is subtracted, only terms with at least one factor $`\frac{\tau_i}{v_i^0}\eta_i`$ remain, where i and j belong to a common set of ℛ<sub>ℓ<sub>1</sub></sub>. This gives the additional factor τ<sub>i</sub>/a<sub>i</sub> ≺ τ<sub>j</sub>/a<sub>j</sub>. The last statement follows from (6.7), 𝒥<sub>m</sub> = ξ<sub>m</sub> and |B<sub>jm</sub>| ≤ c<sub>0</sub>+b<sub>\*</sub>, the number of the m with B<sub>jm</sub><sup>≤</sup> ≠ 0 being ≺ 1. ∎

### 6.4 The first exclusion

Let L be a natural number which depends only on the given quantities. It will be fixed in Section 8. For l ∈ ℤ<sup>Λ</sup>∖{0} let ν(l) = max<sub>j∈supp l</sub> ν<sub>j</sub>.

**Lemma 11.** *Let 𝒰<sub>N</sub><sup>1</sup> be the set of the points u = (v,θ<sup>0</sup>) ∈ 𝒰<sub>N</sub> with the following two properties.*

*(1) 𝖡×{θ<sup>0</sup>} ⊂ 𝒰<sub>N</sub> for the box 𝖡 which contains v.*

*(2) |l·ω<sup>B</sup>(u)| ≥ 2ν(l) for all l ∈ ℤ<sup>Λ</sup> with 0 < |l| ≤ L, supp l ∈ ℛ<sub>L</sub>.*

*Then $`ℙ(u^{(N)}\notin𝒰_N^1)\le CA^c`$ for small A.*

*Proof.* *(1)* Let u = E<sub>N</sub> q ∈ 𝒰<sub>N</sub>, v ∈ 𝖡, v′ ∈ 𝖡, and let u′ be the point with the coordinates (v′,θ<sup>0</sup>). By (6.2) $`|u_j'-u_j|=\bigl||u_j'|-|u_j|\bigr|\le\frac{2\tau_j}{b_0|u_j|}\le C\tau_ja_j^{-1/2}`$. Since ‖E<sub>N</sub><sup>−1</sup>‖<sub>ρ</sub> ≤ 2, the entries of E<sub>N</sub><sup>−1</sup> are bounded by 2e<sup>−γ|x−j|/2</sup>, and the numbers $`\tau_ja_j^{-1/2}=a_j^{n_*-2\kappa-\frac12}`$ are at most $`(1+|x-j|)^{Mn_*}\tau_xa_x^{-1/2}`$. So q′ = E<sub>N</sub><sup>−1</sup>u′ satisfies $`|q_x'-q_x|\le C\tau_xa_x^{-1/2}`$ and $`\bigl||q_x'|^2-|q_x|^2\bigr|\le C_3\tau_x`$. If $`\frac12a_x+C_3\tau_x\le|q_x|^2\le a_x-C_3\tau_x`$ for all x ∈ Λ, then $`q'\in{𝖠𝗇}_N`$ for all v′ ∈ 𝖡, and (1) is true. Since |q<sup>0</sup><sub>x</sub>|<sup>2</sup> is uniformly distributed on [½a<sub>x</sub>,a<sub>x</sub>], the probability that this fails for some x is at most $`\sum_x4C_3\tau_x/a_x\le C\sum_xa_x^{n_*-1-2\kappa}\le CA^{n_*-1-2\kappa}`$, by (4.1).

*(2)* Let l be as in (2), and let j ∈ supp l be such that |l<sub>j</sub>| = max<sub>i</sub> |l<sub>i</sub>|. Fix all q<sub>x</sub>, x ≠ j, and arg q<sub>j</sub>, and regard u = E<sub>N</sub> q as a function of $`𝗌=|q_j|^2\in[\frac12a_j,a_j]`$. Then $`\partial u_m/\partial𝗌=E_{mj}q_j/(2𝗌)`$ and

```math
𝖽_m:=\frac{\partial|u_m|^2}{\partial𝗌}=\frac1{𝗌}\mathrm{Re}\,(\bar u_mE_{mj}q_j).
```

By (6.1), (6.2) $`|𝖽_j-1|\le|E_{jj}-1|+|u_j-q_j||E_{jj}|/|q_j|\le3e_*`$, and for m ≠ j $`|𝖽_m|\le|u_m||E_{mj}|/|q_j|\le1.5\,(1+|m-j|)^{M/2}|E_{mj}|`$; so $`\sum_m|𝖽_m-\delta_{mj}|\le5e_*`$. Let $`l_m'=\sum_il_iB^\le_{im}`$. By (T) |l<sub>m</sub>′| ≤ 2b<sub>\*</sub>|l<sub>j</sub>| for all m and $`|l_j'|\ge\frac78b_0|l_j|`$. Therefore

```math
\Bigl|\frac\partial{\partial𝗌}\sum_il_i\sum_mB^\le_{im}|u_m|^2\Bigr|=\Bigl|\sum_ml_m'𝖽_m\Bigr|\ge|l_j|\bigl(\tfrac78b_0-10b_*e_*\bigr)\ge\tfrac34b_0|l_j| .
```

For i ∈ supp l ∂r<sub>i</sub>/∂𝗌 is by Lemma 10(a) a sum of ≺ 1 terms, each of which is the derivative of a monomial with respect to some u<sub>m</sub> or ū<sub>m</sub>, which is ≺ a<sub>i</sub><sup>2−β−1/2</sup>, multiplied by $`\frac{E_{mj}q_j}{2𝗌}`$ or its conjugate, whose modulus is at most Ca<sub>j</sub><sup>−1/2</sup>. Here m and i, and i and j, belong to common sets of logarithmic diameter. So $`\partial r_i/\partial𝗌\prec a_j^{1-\beta}`$, and for small A $`|\sum_il_i\partial r_i/\partial𝗌|\le\frac14b_0`$. By (6.7)

```math
\Bigl|\frac\partial{\partial𝗌}\,l\cdot\omega^B\Bigr|\ge\tfrac12b_0\qquad(\tfrac12a_j\le𝗌\le a_j).
```

So the set of the 𝗌 with |l·ω<sup>B</sup>| < 2ν(l) has at most the length 8ν(l)/b<sub>0</sub>, and (as 𝗌 is uniformly distributed on an interval of length ½a<sub>j</sub>) the probability of this event is at most $`16\nu(l)/(b_0a_j)\prec\nu_j/a_j`$. The number of the l with j ∈ supp l which occur in (2) is ≺ 1. So the probability that (2) fails is at most $`C_\delta\sum_ja_j^{n_*-1-3\kappa-\delta}`$ for every δ > 0, and by (4.1) this is at most CA<sup>c</sup> if δ is small. ∎

*Remark.* The estimate is made in the variables |q<sub>j</sub>|<sup>2</sup>, which are independent. The actions |u<sub>j</sub>|<sup>2</sup> of the eigenfunctions are not independent, and the set 𝒰<sub>N</sub> is not a product in the variables (v,θ<sup>0</sup>). That 𝒰<sub>N</sub> is not a product matters only for the boxes at the boundary of 𝒰<sub>N</sub>; these are excluded by (1).

𝒰<sub>N</sub><sup>1</sup> is a Borel set: 𝒰<sub>N</sub> is compact, so {θ<sup>0</sup>: 𝖡×{θ<sup>0</sup>} ⊂ 𝒰<sub>N</sub>} is closed for every 𝖡, and (2) is a finite number of inequalities between continuous functions.

## 7. Coordinates around the normal form of the given point

*From now on we fix N, a box 𝖡 and angles θ<sup>0</sup> ∈ 𝕋<sup>Λ</sup> such that 𝖡×{θ<sup>0</sup>} ⊂ 𝒰<sub>N</sub>, and such that (2) of Lemma 11 is true at one point of 𝖡×{θ<sup>0</sup>}, with the coordinate η<sup>1</sup> ∈ [−1,1]<sup>Λ</sup>.* We call (𝖡,θ<sup>0</sup>) *admissible*. All estimates are uniform in N and in the admissible pairs. For η ∈ [−1,1]<sup>Λ</sup> let u<sup>0</sup>(η) be the point with the coordinates (v,θ<sup>0</sup>), i.e. $`u_j^0=\xi_j^{1/2}e^{-\mathrm i\theta_j^0}`$. This is the *given point*. We write ξ′<sub>j</sub>(η) = ξ′<sub>j</sub>(u<sup>0</sup>(η)), and similarly ω<sub>j</sub><sup>B</sup>(η), r<sub>j</sub>(η).

### 7.1 Weighted quasi-norms

We quote what we need from [A], Sections 2.2–2.4. Let 𝗉, 𝗊: Λ → (0,∞). The weight generated by 𝗉 and 𝗊 is the function $`W(𝖠)=\max_{j\in𝖠}𝗉_j\cdot\max_{j\in𝖠}𝗊_j`$ of the non-empty sets 𝖠 ⊂ Λ, with the relative weights $`W_k(𝖠)=W(𝖠\cup\{k\})/W(\{k\})\ge1`$ (k ∈ Λ, 𝖠 ⊂ Λ). They are nondecreasing in 𝖠, and

```math
W(𝖠\cup𝖠')\le W(𝖠)\,W_k(𝖠')\quad\text{if }k\in𝖠 .\qquad(7.1)
```

W(λ), W<sub>k</sub>(λ) stand for the values at supp λ. For a family h = (h<sub>k</sub>), 0 < h<sub>k</sub> ≤ 1, let

```math
[F]_{W,\sigma}=\sum_{\lambda\ne0}|F_\lambda|^sW(\lambda)e^{s\sigma|\lambda|},\quad\langle F\rangle^h_{W,k,\sigma}=h_k^{-s}\sum_{\lambda\ni k}|F_\lambda|^sW_k(\lambda)e^{s\sigma|\lambda|},\quad|f|_{W,k,\sigma}=\sum_\lambda|f_\lambda|^sW_k(\lambda)e^{s\sigma|\lambda|}.
```

If the coefficients are power series in t, these expressions contain also the sum over the powers of t. For |t| ≤ 1 the value at t has at most this quasi-norm, and so has ∫<sub>0</sub><sup>1</sup> ψ(t)F(t) dt, if |ψ| ≤ 1. |·|<sub>W,k,σ</sub> is submultiplicative. Since s < 1, $`\sum x_i\le(\sum x_i^s)^{1/s}`$ for x<sub>i</sub> ≥ 0. D<sub>σ</sub> is the set of the (θ,y,η) with |Im θ<sub>j</sub>| ≤ σ, |y<sub>j</sub>|, |η<sub>j</sub>| ≤ e<sup>σ</sup>. There are absolute constants c<sub>1</sub> ∈ (0,1) and C with the following properties, for every weight W which is generated by two functions, and every h. (In [A] the family h is denoted by I; it is an arbitrary family of numbers in (0,1].)

* *([A], Lemma 1.)* Let 0 < δ ≤ 1, σ ≥ 0, let T(θ,y,η) = (θ+a,y+b,η) with $`|a_k|_{W,k,\sigma},|b_k|_{W,k,\sigma}\le c_1\delta`$ for all k. Then for all μ = (l,m,α) and j

```math
[e_\mu\circ T]_{W,\sigma}\le W(\mu)e^{s(\sigma+\delta/4)|\mu|}\ (\mu\ne0),\qquad|e_\mu\circ T|_{W,j,\sigma}\le W_j(\mu)e^{s(\sigma+\delta/4)|\mu|}.\qquad(7.2)
```

* *([A], Lemma 2.)* If 0 < δ ≤ 1, σ ≥ 0 and $`\sup_k\langle F\rangle^h_{W,k,\sigma+\delta}\le c_1\delta^2`$, then for |t| ≤ 1 the flow $`\varphi_F^t=(\theta+a(t),y+b(t),\eta)`$ of the equations $`\dot\theta_k=h_k^{-1}\partial_{y_k}F`$, $`\dot y_k=-h_k^{-1}\partial_{\theta_k}F`$ is defined on D<sub>σ</sub>, with values in D<sub>σ+δ</sub>, and

```math
|a_k|_{W,k,\sigma},|b_k|_{W,k,\sigma}\le C\delta^{-1}\langle F\rangle^h_{W,k,\sigma+\delta},\quad[G\circ\varphi_F^t]_{W,\sigma}\le[G]_{W,\sigma+\delta},\quad|g\circ\varphi_F^t|_{W,j,\sigma}\le|g|_{W,j,\sigma+\delta}.\qquad(7.3)
```

If F is real, φ<sub>F</sub><sup>t</sup> maps real points to real points.

*Two weights.* From now on let W be the weight generated by 𝗉<sub>j</sub> = I<sub>j</sub><sup>−s</sup> and 𝗊<sub>j</sub> = g<sub>0,j</sub><sup>2</sup>, and let W<sup>♭</sup> be the weight generated by I<sub>j</sub><sup>−s/2</sup> and 1, so that $`W_k^\flat(𝖠)=\max_{j\in𝖠\cup\{k\}}(I_k/I_j)^{s/2}\le W_k(𝖠)`$.

*Functions of logarithmic range.* Let U ∈ ℱ<sub>ℓ</sub> and 𝗇<sub>k,σ</sub>(U) ≺ X<sub>k</sub>. As I<sub>j</sub>, g<sub>0,j</sub> are, up to common factors, powers of a<sub>j</sub>, (R1) shows W<sub>k</sub>(λ) ≺ 1 if λ ∋ k, U<sub>λ</sub> ≠ 0. By (4.2) $`I_j^{-s}g_{0,j}^2\le a_j^{-\frac1{10}n_*-2n_*}`$; so W(λ) ≤ a<sub>k</sub><sup>−3n<sub>\*</sub></sup> for small A and these λ, k. Hence

```math
\langle U\rangle^h_{W,k,\sigma}\prec(X_k/h_k)^s,\qquad[U]_{W,\sigma}\le\sum_{k\in\Lambda}a_k^{-3n_*}\,𝗇_{k,\sigma}(U)^s .\qquad(7.4)
```

### 7.2 Polar coordinates and the flow of F<sub>B</sub>

Let

```math
u_j=(\xi_j+\hat I_jy_j)^{1/2}e^{-\mathrm i\theta_j}\qquad(j\in\Lambda),\qquad(7.5)
```

with $`\xi_j=\xi_j^0+\tau_j\eta_j/B_{jj}`$. So $`𝒥_j=\xi_j+\hat I_jy_j`$. In the coordinates (θ,y), for fixed η, the equations $`\mathrm i\dot u_j=\partial H/\partial\bar u_j`$ are $`\dot\theta_k=\hat I_k^{-1}\partial_{y_k}H`$, $`\dot y_k=-\hat I_k^{-1}\partial_{\theta_k}H`$, and the bracket (4.5) is {·,·}<sub>Î</sub>. The given point is (θ<sup>0</sup>,0).

**Lemma 12.** *Let A be small. (a) If G ∈ 𝒫<sub>n,ℓ</sub> and G ≺ a<sup>x</sup>, then G, as a function of (θ,y,η), belongs to ℱ<sub>max(ℓ,n)</sub>, and $`𝗇_{k,2}(G)\prec a_k^{x+n/2}`$.*

*(b) [P<sup>></sup>]<sub>W,2</sub> ≤ A<sup>20</sup> and [T<sub>2</sub>]<sub>W,2</sub> ≤ A<sup>20</sup>.*

*Proof.* (a) $`u_j=(\xi_j^0)^{1/2}(1+X_j)^{1/2}e^{-\mathrm i\theta_j}`$ with $`X_j=\frac{\tau_j}{v_j^0}\eta_j+\frac{\hat I_j}{\xi_j^0}y_j`$. By (6.5) $`\hat I_j/\xi_j^0\le2.5\cdot2^{-15}`$ and $`|\tau_j/v_j^0|\le Ca_j^\kappa`$. The sum of the s-th powers of the two coefficients, multiplied by e<sup>2s</sup>, is at most $`(2.5\cdot2^{-15})^{1/10}e^{1/5}+CA^{\kappa/10}<\frac12`$. Hence the binomial series of (1+X<sub>j</sub>)<sup>n/2</sup> has a sum of the s-th powers of its coefficients, weighted with e<sup>2s|·|</sup>, of at most $`\sum_{i\ge0}|\binom{n/2}i|^s2^{-i}\le C`$. A monomial u<sup>𝐚</sup> ū<sup>𝐚′</sup> of degree n becomes the product of $`\prod_j(\xi_j^0)^{(𝐚_j+𝐚_j')/2}\prec a_k^{n/2}`$, of $`e^{-\mathrm i(𝐚-𝐚')\cdot\theta}`$, and of at most n such series. By (R3) the number of the monomials with a given k is ≺ 1.

(b) Let 𝖠 = supp(𝐚,𝐚′) for a term of P<sup>></sup>, R = diam 𝖠. There is k ∈ 𝖠 with R > ϱ<sub>k</sub>. As $`a_j^{-1}\le(1+R)^Ma_k^{-1}`$ for j ∈ 𝖠, we have $`W(𝖠')\le(1+R)^{3Mn_*}a_k^{-3n_*}`$ for all non-empty 𝖠′ ⊂ 𝖠. By (P) $`|P_{𝐚𝐚'}|^s\le c_0e^{-\gamma R/10}\le c_0e^{-\gamma R/20}a_k^{\gamma C_0/20}`$. The number of the terms with given k and R is at most C(1+R)<sup>dD</sup>, and the series of the monomial has been estimated in (a) (the prefactor is at most 1). So by (4.4)

```math
[P^>]_{W,2}\le C\sum_k\sum_R(1+R)^{C}e^{-\gamma R/20}a_k^{\gamma C_0/20-3n_*}\le C\sum_ka_k^{23+2d/M}\le CA^{23}\le A^{20}.
```

By (5.3) and (a) $`𝗇_{k,2}(T_2)\prec a_k^{2+K_1(1-\beta)}`$, as the degrees are at least 2K<sub>1</sub>+4. So by (7.4) and (5.1) $`[T_2]_{W,2}\le\sum_ka_k^{-3n_*+\frac1{10}K_1(1-\beta)}\le\sum_ka_k^{23+2d/M}\le A^{20}`$. (The factor a<sub>k</sub><sup>2s</sup> absorbs the a<sub>k</sub><sup>−δ</sup>.) ∎

By (5.3) and Lemma 12(a) $`𝗇_{k,2}(F_n)\prec a_k^{\frac n2-\frac{n-2}2\beta}`$, and $`\frac n2-\frac{n-2}2\beta=2-\beta+\frac{n-4}2(1-\beta)`$. So

```math
𝗇_{k,2}(F_B)\prec a_k^{2-\beta},\qquad\langle F_B\rangle^{\hat I}_{W,k,2}\prec a_k^{s(1-\beta)} .
```

For small A (7.3) can be used with h = Î, σ = 15/8, δ = ⅛. So $`\varphi_{F_B}^t=(\theta+a^B(t),y+b^B(t),\eta)`$, |t| ≤ 1, is defined on D<sub>15/8</sub>, and

```math
|a_k^B(t)|_{W,k,\frac{15}8},\ |b_k^B(t)|_{W,k,\frac{15}8}\prec a_k^{s(1-\beta)} .\qquad(7.6)
```

By (5.4) on D<sub>15/8</sub>

```math
H^{(N)}\circ\varphi_{F_B}^1=N_\lambda+Z_B+T_1+T_3,\qquad T_3=\int_0^1\frac{(1-t)^{K_1}}{K_1!}T_2\circ\varphi_{F_B}^tdt+P^>\circ\varphi_{F_B}^1,\qquad[T_3]_{W,\frac{15}8}\le2A^{20}.\qquad(7.7)
```

### 7.3 The new coordinates

We introduce new coordinates (θ,y) in place of (θ,ŷ), where ŷ denotes from now on the variable y of (7.5), by

```math
\Psi:(\theta,y,\eta)\mapsto(\theta,\hat y,\eta),\qquad\hat y_j=\hat I_j^{-1}\bigl(\xi_j'(\eta)-\xi_j(\eta)+I_jy_j\bigr),\qquad\text{so that}\quad𝒥_j\circ\Psi=\xi_j'(\eta)+I_jy_j .\qquad(7.8)
```

For fixed η we have $`\hat I_jd\hat y_j=I_jdy_j`$, so Ψ maps the form ∑I<sub>j</sub> dy<sub>j</sub>∧dθ<sub>j</sub> to $`\sum\hat I_jd\hat y_j\wedge d\theta_j`$. So in the coordinates (θ,y) the equations of a Hamiltonian H are

```math
\dot\theta_k=I_k^{-1}\partial_{y_k}H,\qquad\dot y_k=-I_k^{-1}\partial_{\theta_k}H\qquad(k\in\Lambda).\qquad(7.9)
```

By Lemma 10(b) and n<sub>\*</sub> > 1+3κ, ŷ<sub>j</sub> = b̂<sub>j</sub>(y,η) with

```math
\sum_\lambda|\hat b_{j,\lambda}|^sW_j(\lambda)e^{2s|\lambda|}\prec a_j^{s(1-\beta)}+a_j^{s(n_*-1-\kappa)},\quad\text{so}\quad|\hat b_j|_{W,j,2}\le1\text{ for small }A .\qquad(7.10)
```

**Lemma 13.** *Let A be small. Up to a function of η*

```math
H^{(N)}\circ\varphi_{F_B}^1\circ\Psi=N_0+P_*+T_4,\qquad N_0=\sum_{j\in\Lambda}\omega_j^B(\eta)I_jy_j,
```

*where P<sub>\*</sub> ∈ ℱ<sub>ℓ<sub>2</sub></sub> with ℓ<sub>2</sub> depending only on the given quantities, and*

```math
𝗇_{k,\frac{15}8}(P_*)\prec\nu_kI_k\,a_k^{2\kappa},\qquad[T_4]_{W,\frac{15}8}\le2A^{20}.
```

*Proof.* T<sub>4</sub> = T<sub>3</sub>∘Ψ. For μ = (l,m,α) we have $`e_\mu\circ\Psi=e^{\mathrm il\cdot\theta}\eta^\alpha\prod_j\hat b_j^{m_j}`$. Expand the factors into monomials. By (7.1), used once for every factor, the weight W of a resulting monomial is at most W(μ) times the product of the weights W<sub>j</sub> of the monomials of the factors b̂<sub>j</sub>, j ∈ supp μ. So by (7.10) $`[e_\mu\circ\Psi]_{W,\sigma}\le W(\mu)e^{s\sigma|\mu|}`$ for σ ≤ 2, and $`[T_4]_{W,\frac{15}8}\le[T_3]_{W,\frac{15}8}`$.

$`N_\lambda\circ\Psi=\sum\lambda_j(\xi_j'+I_jy_j)`$, and by Taylor's formula and (6.6)

```math
(N_\lambda+Z_B)\circ\Psi=\text{function of }\eta+\sum_j\omega_j^B(\eta)I_jy_j+Z_{\ge2},
```

where Z<sub>≥2</sub> is the part of Z<sub>B</sub>(ξ′+Iy) of degree ≥ 2 in y. Let P<sub>\*</sub> = Z<sub>≥2</sub>+T<sub>1</sub>∘Ψ.

*The part Z<sub>≥2</sub>.* We have $`\xi_j'+I_jy_j=\xi_j^0(1+X_j')`$ with $`X_j'=\frac{\tau_j}{v_j^0}\eta_j+\frac{\xi_j'-\xi_j}{\xi_j^0}+\frac{I_j}{\xi_j^0}y_j`$, whose quasi-norm is small. A monomial of Z<sub>n</sub>, as a function of 𝒥, has the degree n/2 and a coefficient $`\prec a_k^{-\frac{n-4}2\beta}`$, if it contains k. In Z<sub>≥2</sub> at least two factors $`\frac{I_j}{\xi_j^0}y_j\prec I_k/a_k`$ occur. So the contribution of Z<sub>n</sub> to 𝗇<sub>k,2</sub>(Z<sub>≥2</sub>) is $`\prec a_k^{\frac n2-\frac{n-4}2\beta}(I_k/a_k)^2=a_k^{\frac{n-4}2(1-\beta)}I_k^2\le I_k^2=\nu_kI_ka_k^{2\kappa}`$ (the sites j of the monomials and the site k belong to common sets of logarithmic diameter, and the number of the monomials is ≺ 1).

*The part T<sub>1</sub>∘Ψ.* By Lemma 9 and Lemma 12(a) $`𝗇_{k,2}(T_1)\prec a_k^{2+\frac{p-3}2(1-\beta)}=a_k^{2n_*}=\nu_kI_ka_k^{4\kappa}`$, see (4.3). e<sub>μ</sub>∘Ψ consists of monomials whose support is contained in the union of supp μ and of sets 𝖠<sub>j</sub>, j ∈ supp μ, with 𝖠<sub>j</sub>∪{j} ∈ ℛ<sub>ℓ<sub>1</sub></sub> (Lemma 10(b)). By (R2) T<sub>1</sub>∘Ψ ∈ ℱ<sub>ℓ</sub> for some ℓ. If the support of such a monomial contains k, then k ∈ 𝖠<sub>j</sub>∪{j} for some j ∈ supp μ. The number of these j is ≺ 1, and by (7.10) $`\sum_\lambda|(e_\mu\circ\Psi)_\lambda|^se^{s\sigma|\lambda|}\le e^{s\sigma|\mu|}`$. So $`𝗇_{k,2}(T_1\circ\Psi)^s\le\sum_j𝗇_{j,2}(T_1)^s`$, the sum over these j, and with (R1) $`𝗇_{k,2}(T_1\circ\Psi)\prec\nu_kI_ka_k^{4\kappa}`$. ∎

*The given point in the new coordinates.* Let (θ<sup>1</sup>(η),ŷ<sup>1</sup>(η)) be the coordinates (7.5) of $`\varphi_{F_B}^{-1}(u^0(\eta))`$. By (7.6) with t = −1, at the point (θ<sup>0</sup>,0), $`|\theta_k^1-\theta_k^0|_{W,k,\frac{15}8}\prec a_k^{s(1-\beta)}`$. By Taylor's formula, as in (5.2),

```math
𝒥_j\circ\varphi_{F_B}^{-1}=\sum_{n=0}^{K_1}\frac{(-1)^n}{n!}\mathrm{ad}_{F_B}^n𝒥_j+(-1)^{K_1+1}\int_0^1\frac{(1-t)^{K_1}}{K_1!}(\mathrm{ad}_{F_B}^{K_1+1}𝒥_j)\circ\varphi_{F_B}^{-t}\,dt .
```

At the given point the finite sum is ξ′<sub>j</sub>(η) by (6.6). By the proof of Lemma 10(a) and Lemma 12(a) $`|\mathrm{ad}_{F_B}^{K_1+1}𝒥_j|_{W,j,2}\prec a_j^{s(1+(K_1+1)(1-\beta))}`$, which is ≺ a<sub>j</sub><sup>s(n<sub>\*</sub>+3)</sup> by (5.1). So $`\xi_j+\hat I_j\hat y_j^1=\xi_j'+I_jy_j^1`$ with

```math
|y_j^1|_{W,j,\frac{15}8}\prec a_j^{3s},\qquad|\theta_j^1-\theta_j^0|_{W,j,\frac{15}8}\prec a_j^{s(1-\beta)} .\qquad(7.11)
```

By (7.8) this means $`\varphi_{F_B}^{-1}(u^0(\eta))=\Psi(\theta^1(\eta),y^1(\eta),\eta)`$. So (θ<sup>1</sup>,y<sup>1</sup>) are the coordinates of the given point after the first normal form, and y<sup>1</sup> is very small: the origin of the new coordinates has been placed at the (approximate) actions ξ′ of the given point.

## 8. The second normal form

The Hamiltonian N<sub>0</sub>+P<sub>\*</sub> of Lemma 13 has a coupling which is smaller than the divisors ν by the factor a<sup>2κ</sup>, in the unit I. A normal form of finite order makes the terms which depend on the angles as small as we like. This section is similar to Sections 3.5 and 3.6 of [E]; the difference is that the frequencies ω<sub>j</sub><sup>B</sup>(η) depend on the parameters η<sub>i</sub> at neighbouring sites, and that "neighbouring" means here a logarithmic distance. The bracket is {·,·}<sub>I</sub>, ad<sub>F</sub> G = {G,F}<sub>I</sub>, and φ<sub>F</sub><sup>t</sup> is the flow of (7.9). Let K<sub>2</sub> be the smallest integer with

```math
\tfrac15(K_2+1)\kappa\ge3n_*+23+\tfrac{2d}M .\qquad(8.1)
```

**Lemma 14.** *There is L ∈ ℕ, depending only on the given quantities, such that, if Lemma 11 is used with this L, the following is true for small A and every admissible pair. There are real F, Z, T′, T″ ∈ ℱ<sub>L</sub> such that Z contains only monomials with l = 0,*

```math
𝗇_{k,\frac32}(F)\prec I_ka_k^{2\kappa},\qquad𝗇_{k,\frac32}(Z)\prec\nu_kI_ka_k^{2\kappa},\qquad𝗇_{k,\frac32}(T'),\ 𝗇_{k,\frac32}(T'')\prec\nu_kI_ka_k^{2(K_2+1)\kappa},
```

*and, wherever φ<sub>F</sub><sup>t</sup>, 0 ≤ t ≤ 1, is defined,*

```math
(N_0+P_*)\circ\varphi_F^1=N_0+Z+T'+\int_0^1\frac{(1-t)^{K_2}}{K_2!}\,T''\circ\varphi_F^t\,dt.\qquad(8.2)
```

*Proof.* *The homological equation.* Let ℓ ≤ L, and let Y ∈ ℱ<sub>ℓ</sub> contain only monomials with l ≠ 0, 𝗇<sub>k,σ</sub>(Y) ≺ X<sub>k</sub>, where X<sub>k</sub> is a product of powers of a<sub>k</sub>, and σ ≤ 2. We claim that

```math
F=\sum_\lambda\frac{Y_\lambda e_\lambda}{\mathrm il\cdot\omega^B(\eta)}\quad(\lambda=(l,m,\alpha))\qquad\text{belongs to }ℱ_{\ell'},\qquad𝗇_{k,\sigma}(F)\prec\nu_k^{-1}X_k,\qquad(8.3)
```

with ℓ′ = 10 max(ℓ,ℓ<sub>1</sub>). By Lemma 10(b) $`l\cdot\omega^B(\eta)=l\cdot\omega^B(0)+𝗋_l(\eta)`$, where 𝗋<sub>l</sub> is a series in η without constant term with $`𝗇(𝗋_l)\prec\tau_j=\nu_ja_j^\kappa`$ for every j ∈ supp l. In particular |𝗋<sub>l</sub>(η)| ≤ ¼ν(l) for η ∈ [−1,1]<sup>Λ</sup> and small A. As the pair is admissible and |l| ≤ ℓ ≤ L, supp l ∈ ℛ<sub>L</sub>, |l·ω<sup>B</sup>(η<sup>1</sup>)| ≥ 2ν(l). So |l·ω<sup>B</sup>(0)| ≥ ν(l), and $`l\cdot\omega^B(\eta)=l\cdot\omega^B(0)(1+X)`$ with 𝗇(X)<sup>s</sup> ≤ ½ for small A. We expand 1/(1+X) into a geometric series. The monomials η<sup>α′</sup> which occur have supports in unions of sets 𝖠<sub>i</sub> with 𝖠<sub>i</sub>∪{j} ∈ ℛ<sub>ℓ<sub>1</sub></sub> for some j ∈ supp l, and $`𝗇(1/(l\cdot\omega^B))\le C\nu(l)^{-1}`$. By (R2) F ∈ ℱ<sub>ℓ′</sub>. If the support of a resulting monomial contains k, then k ∈ supp λ, or k ∈ 𝖠<sub>i</sub> for some j ∈ supp l ⊂ supp λ; in both cases λ ∋ j for some j in a set of ≺ 1 sites at a logarithmic distance from k. Moreover ν(l)<sup>−1</sup> ≺ ν<sub>k</sub><sup>−1</sup>, also for k ∈ supp λ, k ∉ supp l: take j ∈ supp l; j and k belong to supp λ ∈ ℛ<sub>ℓ</sub>, so ν(l)<sup>−1</sup> ≤ ν<sub>j</sub><sup>−1</sup>, which is ≺ ν<sub>k</sub><sup>−1</sup> by (R1). With (R1) we obtain (8.3).

F is real if Y is real, and $`\{N_0,F\}_I=-\sum_j\omega_j^B(\eta)\partial_{\theta_j}F=-Y`$.

*The recursion.* For q = 1, …, K<sub>2</sub> let

```math
Y^{(q)}=\sum_{n\ge2}\frac1{n!}\sum_{q_1+\dots+q_n=q}\mathrm{ad}_{F^{(q_1)}}\cdots\mathrm{ad}_{F^{(q_n)}}N_0+\sum_{n\ge0}\frac1{n!}\sum_{q_1+\dots+q_n=q-1}\mathrm{ad}_{F^{(q_1)}}\cdots\mathrm{ad}_{F^{(q_n)}}P_*,
```

q<sub>i</sub> ≥ 1 (finite sums in which only F<sup>(q′)</sup> with q′ < q occur; Y<sup>(1)</sup> = P<sub>\*</sub>). Z<sup>(q)</sup> is the part of Y<sup>(q)</sup> with l = 0, and F<sup>(q)</sup> is given by (8.3) for Y = Y<sup>(q)</sup>−Z<sup>(q)</sup>. So $`\mathrm{ad}_{F^{(q)}}N_0=\{N_0,F^{(q)}\}_I=Z^{(q)}-Y^{(q)}`$.

*Claim: there are ℓ<sup>(q)</sup>, depending only on q and the given quantities, and $`\sigma^{(q)}\in[\frac{13}8,\frac{15}8]`$ such that $`Y^{(q)},Z^{(q)},F^{(q)}\inℱ_{\ell^{(q)}}`$, $`𝗇_{k,\sigma^{(q)}}(Y^{(q)})\prec\nu_kI_ka_k^{2q\kappa}`$, $`𝗇_{k,\sigma^{(q)}}(F^{(q)})\prec I_ka_k^{2q\kappa}`$.* For q = 1 this is Lemma 13 and (8.3). Let it be true for smaller indices. In the first sum the innermost term is $`Z^{(q_n)}-Y^{(q_n)}`$, of the size $`\nu_kI_ka_k^{2q_n\kappa}`$. By Lemma 8 (with h = I) every further operator ad<sub>F<sup>(q<sub>i</sub>)</sup></sub> multiplies the size by $`I_k^{-1}\cdot I_ka_k^{2q_i\kappa}=a_k^{2q_i\kappa}`$. So all terms have the size ν<sub>k</sub> I<sub>k</sub> a<sub>k</sub><sup>2qκ</sup>. In the second sum we start with P<sub>\*</sub>, of the size ν<sub>k</sub> I<sub>k</sub> a<sub>k</sub><sup>2κ</sup>, and obtain the same. The number of the brackets is bounded in terms of K<sub>2</sub>, so the losses in σ can be fixed in advance.

Let $`F=\sum_{q\le K_2}F^{(q)}`$, $`Z=\sum_{q\le K_2}Z^{(q)}`$. Apply Taylor's formula (5.2) (with K<sub>2</sub> in place of K<sub>1</sub>) to G = N<sub>0</sub>+P<sub>\*</sub>, and put $`T''=\mathrm{ad}_F^{K_2+1}(N_0+P_*)`$. In the finite sum insert F = ∑F<sup>(q)</sup>, and call q<sub>1</sub>+…+q<sub>n</sub>, respectively q<sub>1</sub>+…+q<sub>n</sub>+1, the order of $`\frac1{n!}\mathrm{ad}_{F^{(q_1)}}\cdots\mathrm{ad}_{F^{(q_n)}}N_0`$, respectively of the same expression with P<sub>\*</sub>. The term of order 0 is N<sub>0</sub>. For 1 ≤ q ≤ K<sub>2</sub> all terms of order q occur (they have n ≤ q), and their sum is $`Y^{(q)}+\mathrm{ad}_{F^{(q)}}N_0=Z^{(q)}`$. Let T′ be the sum of the remaining terms, which have orders q > K<sub>2</sub>. There are finitely many, and a term of order q has the size ν<sub>k</sub> I<sub>k</sub> a<sub>k</sub><sup>2qκ</sup>. In T″ all orders are at least K<sub>2</sub>+1. All ranges which occur are bounded by a number L which depends only on K<sub>2</sub>, ℓ<sub>1</sub>, ℓ<sub>2</sub>, and these numbers were defined without reference to L. ∎

By (7.4) and Lemma 14 $`\langle F\rangle^I_{W,k,\frac32}\prec a_k^{2\kappa s}`$. So for small A (7.3) can be applied with h = I, σ = 11/8, δ = ⅛. We write $`\varphi_F^{\pm1}=(\theta+a^\pm,y+b^\pm,\eta)`$; then

```math
|a_k^\pm|_{W,k,\frac{11}8},\ |b_k^\pm|_{W,k,\frac{11}8}\prec a_k^{2\kappa s}.\qquad(8.4)
```

Together with Lemma 13 we obtain, up to a function of η,

```math
H^{(N)}\circ\varphi_{F_B}^1\circ\Psi\circ\varphi_F^1=N_0+Z+T,\qquad T=T'+\int_0^1\frac{(1-t)^{K_2}}{K_2!}T''\circ\varphi_F^tdt+T_4\circ\varphi_F^1,
```

and by (7.3), (7.4), (8.1) and Lemmas 13, 14

```math
[T]_{W,\frac{11}8}\le[T']_{W,\frac32}+[T'']_{W,\frac32}+[T_4]_{W,\frac32}\le\sum_ka_k^{-3n_*+\frac15(K_2+1)\kappa}+2A^{20}\le3A^{20}.\qquad(8.5)
```

## 9. The torus through the given point in finite volume

### 9.1 The theorem on tori through a given point

*From series in η to functions of v.* For f ∈ C<sup>1</sup>(𝖡) let $`\|f\|_0=\sup_{𝖡}|f|+2^{-m_0}\sum_i\sup_{𝖡}|\partial_{v_i}f|`$. Let f = ∑<sub>α</sub> f<sub>α</sub> η<sup>α</sup>, and let η be given by (6.4). Then $`\partial_{v_i}=\tau_i^{-1}\partial_{\eta_i}=2^{m_0}g_{0,i}\partial_{\eta_i}`$. With $`g_0(\alpha)=\max_{\mathrm{supp}\,\alpha}g_{0,i}`$, g<sub>0</sub>(0) = 1, it follows that

```math
\|f\|_0\le\sum_\alpha|f_\alpha|(1+|\alpha|)g_0(\alpha),\qquad\sum_i\sup_{𝖡}|\partial_{v_i}f|\le2^{m_0}\sum_\alpha|f_\alpha||\alpha|g_0(\alpha).\qquad(9.1)
```

We have $`g_0(\alpha)\le g_{0,k}W_k(\alpha)^{1/2}`$ for every k. Hence, by 1+n ≤ 4e<sup>n/4</sup>,

```math
\sum_\alpha|f_\alpha|(1+|\alpha|)g_0(\alpha)\le4g_{0,k}\bigl(|f|_{W,k,\frac14}\bigr)^{1/s}\qquad(k\in\Lambda).\qquad(9.2)
```

We quote Theorem 3 of [D] in the case p<sub>j</sub> = 1 (the numbers p<sub>j</sub> there are weights which are needed only for partial differential equations). Let $`g_0(l)=\max_{\mathrm{supp}\,l}g_{0,j}`$ for l ≠ 0, g<sub>0</sub>(0) = 1, and for a series $`F=\sum_{l,m}F_{l,m}(v)e^{\mathrm il\cdot\theta}y^m`$ with coefficients in C<sup>1</sup>(𝖡)

```math
[\![F]\!]=\sum_lg_0(l)\sup_{k\in\Lambda}\ \sum_{m:(l,m)\ni k}I_k^{-s}W_k^\flat(l,m)\,\|F_{l,m}\|_0^s\,e^{s|(l,m)|}.
```

(This is [[F]]<sub>0,1</sub> in [D], (2.2).)

**Theorem D** ([D], Theorem 3). *There is an absolute constant m<sub>\*</sub> with the following property. Let Λ be finite, I<sub>j</sub> > 0, m<sub>0</sub> ∈ ℕ, m<sub>0</sub> ≥ m<sub>\*</sub>, 0 < τ<sub>j</sub> ≤ 2<sup>−m<sub>0</sub></sup>, v<sup>0</sup> ∈ ℝ<sup>Λ</sup>, $`g_{0,j}=2^{-m_0}/\tau_j`$, $`𝖡=\prod_{j\in\Lambda}[v_j^0-\tau_j,v_j^0+\tau_j]`$. Let*

```math
H_0=\sum_{j\in\Lambda}\omega_j^{(0)}(v)I_jy_j+R_0+Q_0,\qquad\omega_j^{(0)}(v)=𝖾_j+v_j+\zeta_j(v),\quad𝖾_j\inℝ,
```

*be a real series in (θ,y) with coefficients in C<sup>1</sup>(𝖡), R<sub>0</sub> of degree ≤ 1 in y and without constant term, Q<sub>0</sub> with monomials of degree ≥ 2 in y only, let θ<sup>\*</sup>: 𝖡 → ℝ<sup>Λ</sup> be C<sup>1</sup>, and assume*

* *(H1) $`\sum_i\sup_{𝖡}|\partial_{v_i}\zeta_j|\le\frac14`$ for all j;*
* *(H2) $`[\![R_0]\!]\le2^{-m_0/2}`$;*
* *(H3) $`[\![Q_0]\!]\le2^{-0.4m_0}`$;*
* *(H4) $`\tau_j\sum_i\sup_{𝖡}|\partial_{v_i}\theta^*_j|\le\frac1{16}`$ for all j.*

*Then there is a Borel set 𝐆 ⊂ 𝖡, whose complement in 𝖡 has at most the probability 2<sup>−0.07m<sub>0</sub></sup> with respect to the uniform distribution on 𝖡, and for v ∈ 𝐆 there are ω, z, 𝗑<sup>\*</sup> ∈ ℝ<sup>Λ</sup> and real analytic maps 𝖺, 𝖻: 𝕋<sup>Λ</sup> → ℝ<sup>Λ</sup>, such that with 𝐊(θ) = (θ+𝖺(θ),z+𝖻(θ)):*

*(a) for every θ ∈ 𝕋<sup>Λ</sup> the function t ↦ 𝐊(θ+tω) is a solution of the equations (7.9) of H<sub>0</sub> at the parameter value v;*

*(b) 𝐊(𝗑<sup>\*</sup>) = (θ<sup>\*</sup>(v),0);*

*(c) $`\sum_lW_k^\flat(l)|𝖺_{k,l}|^se^{s|l|/2}\le2^{-0.2m_0}`$, $`\sum_lW_k^\flat(l)|𝖻_{k,l}|^se^{s|l|/2}\le2^{-0.2m_0}`$ and $`|z_k|\le2^{-2.6m_0}`$ for all k;*

*(d) $`|\omega_j-\omega_j^{(0)}(v)|\le3\cdot2^{-5m_0}`$ for all j, and ω is a Borel function of v ∈ 𝐆. There are integers m<sub>0</sub> < m<sub>1</sub> < m<sub>2</sub> < …, which depend only on m<sub>0</sub>, such that for the uniform distribution on 𝖡 the set $`\{v\in𝐆:|l\cdot\omega(v)|\le2^{-2m_n}\}`$ has at most the probability 8·2<sup>−m<sub>n</sub></sup>, if l ∈ ℤ<sup>Λ</sup>∖{0} and n ≥ 0 satisfy |l| ≤ 2<sup>m<sub>n</sub></sup> and $`2^{-m_n}\le\min_{\mathrm{supp}\,l}\tau_j`$.*

(In [D] the supremum over k in (c) stands inside the sum over l; so (c) is a consequence of the statement there. The estimate of 𝗑<sup>\*</sup> − θ<sup>\*</sup> and part (e) of that theorem are not needed here.)

### 9.2 Verification of the hypotheses

Let (𝖡,θ<sup>0</sup>) be an admissible pair, and let F, Z, T be as in Section 8. Let

```math
(\theta^*(\eta),y^*(\eta))=\varphi_F^{-1}(\theta^1(\eta),y^1(\eta),\eta),\qquad S(\theta,y,\eta)=(\theta,y+y^*(\eta),\eta).
```

These are the coordinates of the given point after both normal forms. By (8.4), (7.11) and (7.2) (for the substitution $`(\theta,y)\mapsto(\theta+\theta^1(\eta)-\theta^0,y+y^1(\eta))`$ with σ = 5/4, δ = ½, and then θ = θ<sup>0</sup>, y = 0), as 1−β ≥ 4κ,

```math
|\theta_k^*-\theta_k^0|_{W,k,\frac54},\ |y_k^*|_{W,k,\frac54}\prec a_k^{2\kappa s}.\qquad(9.3)
```

Let H<sub>0</sub> = (N<sub>0</sub>+Z+T)∘S, without the monomials in η only. By (7.2) (with σ = 5/4, δ = ½) and (8.5)

```math
[T\circ S]_{W,\frac54}\le[T]_{W,\frac{11}8}\le3A^{20}.\qquad(9.4)
```

N<sub>0</sub>∘S is $`\sum_j\omega_j^B(\eta)I_jy_j`$ up to a function of η. Z∘S = Z(y+y<sup>\*</sup>(η),η) does not depend on θ; its part of degree one in y is $`\sum_j\zeta_j^{(2)}I_jy_j`$ with $`\zeta^{(2)}_j(\eta)=I_j^{-1}(\partial_{y_j}Z)(y^*(\eta),\eta)`$. By (6.7) and 𝒥<sub>m</sub> = ξ<sub>m</sub> at the given point, $`\omega_j^B=\lambda_j+v_j+\sum_{m\ne j}B_{jm}^\le\xi_m+r_j`$. So H<sub>0</sub> has the form required in Theorem D, with 𝖾<sub>j</sub> = λ<sub>j</sub>,

```math
\omega_j^{(0)}=\lambda_j+v_j+\zeta_j,\qquad\zeta_j=\sum_{m\ne j}B_{jm}^\le\frac{v_m}{B_{mm}}+r_j+\zeta^{(2)}_j,
```
```math
R_0=(T\circ S)_{\le1}\text{ (without monomials in }\eta\text{ only)},\qquad Q_0=(Z\circ S)_{\ge2}+(T\circ S)_{\ge2};
```

the indices denote the parts of degree ≤ 1 and ≥ 2 in y. We verify the hypotheses for small A. 0 < τ<sub>j</sub> ≤ 2<sup>−m<sub>0</sub></sup> is contained in (4.2), and m<sub>0</sub> is large if A is small.

*(H1).* The first term of ζ<sub>j</sub> contributes at most $`\sum_{m\ne j}|B_{jm}|/|B_{mm}|\le\frac18`$, by (T). For r<sub>j</sub> we use (9.1). Only α ≠ 0 contribute, and for these g<sub>0</sub>(α) ≺ g<sub>0,j</sub>, since supp α∪{j} ∈ ℛ<sub>ℓ<sub>1</sub></sub>. So by Lemma 10(b) $`\sum_i\sup|\partial_{v_i}r_j|\prec2^{m_0}g_{0,j}\,𝗇(r_j-r_j(0))\prec\tau_j^{-1}\tau_ja_j^{1-\beta}=a_j^{1-\beta}`$. For the third term: differentiation with respect to y<sub>j</sub> multiplies a coefficient by m<sub>j</sub> ≤ |λ| and does not enlarge the support. So (7.2) (with σ = δ = 1, and then y = 0) and (7.4) give

```math
|\zeta^{(2)}_j|_{W,j,1}\le C\langle Z\rangle^I_{W,j,\frac32}\prec(\nu_ja_j^{2\kappa})^s,\qquad(9.5)
```

and by (9.1), (9.2) $`\sum_i\sup|\partial_{v_i}\zeta^{(2)}_j|\le4\cdot2^{m_0}g_{0,j}(|\zeta_j^{(2)}|_{W,j,1})^{1/s}\prec\tau_j^{-1}\nu_ja_j^{2\kappa}=a_j^\kappa`$. For small A the sum of the last two contributions is at most ⅛.

*(H2), (H3).* Let G be a series in (θ,y,η). By (9.1) $`\|G_{l,m}\|_0^s\le C\sum_\alpha|G_{l,m,\alpha}|^sg_0(\alpha)^se^{s|\alpha|/4}`$. For k ∈ supp(l,m) we have $`I_k^{-s}W_k^\flat(l,m)=\max_{\mathrm{supp}(l,m)}(I_kI_j)^{-s/2}\le\max_{\mathrm{supp}(l,m)}I_j^{-s}`$, and $`g_0(l)g_0(\alpha)^s\le\max_{\mathrm{supp}\,\lambda}g_{0,j}^2`$ for λ = (l,m,α). Hence [[G]] ≤ C[G]<sub>W,5/4</sub>. With (9.4) this gives $`[\![R_0]\!]\le CA^{20}\le A^{\kappa/20}\le2^{-m_0/2}`$, and the contribution of T∘S to [[Q<sub>0</sub>]] is at most CA<sup>20</sup>.

(Z∘S)<sub>≥2</sub> contains only monomials with l = 0. Let k ∈ supp m. Since S replaces y<sub>j</sub> by y<sub>j</sub>+y<sub>j</sub><sup>\*</sup>(η), the monomials y<sup>m</sup> η<sup>α</sup> of Z∘S come only from monomials e<sub>μ</sub> of Z with k ∈ supp μ. As $`W_k^\flat(m)g_0(\alpha)^s\le g_{0,k}^sW_k(m,\alpha)`$, (7.2) (with σ = δ = 1) and (7.4) show

```math
[\![(Z\circ S)_{\ge2}]\!]\le C\sup_kg_{0,k}^s\langle Z\rangle^I_{W,k,\frac32}\le\sup_kC_\delta\bigl(2^{-m_0}\tau_k^{-1}\nu_ka_k^{2\kappa-\delta}\bigr)^s=\sup_kC_\delta\bigl(2^{-m_0}a_k^{\kappa-\delta}\bigr)^{1/10}\le CA^{0.06\kappa},
```

with δ = κ/2 and (4.2). As $`2^{-0.4m_0}\ge A^{0.04\kappa}`$, (H3) holds for small A.

*(H4).* We have $`\tau_j2^{m_0}=g_{0,j}^{-1}`$. By (9.1), (9.2), (9.3) $`\tau_j\sum_i\sup|\partial_{v_i}\theta_j^*|\le g_{0,j}^{-1}\cdot4g_{0,j}\bigl(|\theta_j^*-\theta_j^0|_{W,j,\frac14}\bigr)^{1/s}\prec a_j^{2\kappa}`$, which is at most 1/16 for small A.

So Theorem D provides a set 𝐆 = 𝐆(𝖡,θ<sup>0</sup>) for every admissible pair.

*Non-resonance.* Let m<sub>n</sub> be the integers of Theorem D(d). For each l ∈ ℤ<sup>J</sup><sub>fin</sub>∖{0} choose n<sub>l</sub> ∈ ℕ<sub>0</sub> such that

```math
|l|\le2^{m_{n_l}},\qquad2^{-m_{n_l}}\le\min_{\mathrm{supp}\,l}\tau_j,\qquad\sum_l8\cdot2^{-m_{n_l}}\le A,
```

and put $`t_l=2^{-2m_{n_l}}>0`$. These choices depend only on A and on the given quantities. Let 𝐆′(𝖡,θ<sup>0</sup>) be the set of the v ∈ 𝐆(𝖡,θ<sup>0</sup>) with |l·ω(v)| > t<sub>l</sub> for all l ≠ 0 with supp l ⊂ Λ. The probability of its complement for the uniform distribution on 𝖡 is at most

```math
2^{-0.07m_0}+A\le3A^{0.007\kappa}.\qquad(9.6)
```

### 9.3 The torus in the original variables

Let v ∈ 𝐆′(𝖡,θ<sup>0</sup>); all functions are taken at this parameter value, and u<sup>0</sup> is the given point, |u<sub>j</sub><sup>0</sup>|<sup>2</sup> = ξ<sub>j</sub>. Let

```math
K^{(N)}=\varphi_{F_B}^1\circ\Psi\circ\varphi_F^1\circ S\circ𝐊:𝕋^\Lambda\toℂ^\Lambda,
```

where the values of φ<sub>F<sub>B</sub></sub><sup>1</sup> are read as points of ℂ<sup>Λ</sup> by (7.5). S, φ<sub>F</sub><sup>1</sup> preserve the form $`\sum_kI_kdy_k\wedge d\theta_k`$, Ψ maps it to $`\sum\hat I_kd\hat y_k\wedge d\theta_k`$, and φ<sub>F<sub>B</sub></sub><sup>1</sup> preserves the latter. So by Theorem D(a) t ↦ K<sup>(N)</sup>(θ+tω) is a solution of the equations $`\mathrm i\dot u_j=\partial H^{(N)}/\partial\bar u_j`$ for every θ ∈ 𝕋<sup>Λ</sup>, and by Theorem D(b) and the definitions of θ<sup>\*</sup>, y<sup>\*</sup>, θ<sup>1</sup>, y<sup>1</sup>

```math
K^{(N)}(𝗑^*)=\varphi_{F_B}^1\circ\Psi\circ\varphi_F^1(\theta^*,y^*)=\varphi_{F_B}^1\circ\Psi(\theta^1,y^1)=u^0.\qquad(9.7)
```

*Estimates.* For functions f of θ let $`|f|^\flat_k=\sum_lW_k^\flat(l)|f_l|^se^{s|l|/2}`$; this is submultiplicative. By Theorem D(c), (9.3) and $`2^{-0.2m_0}\le2A^{\kappa/50}`$ we have |𝖺<sub>k</sub>|<sup>♭</sup><sub>k</sub>, $`|z_k+y_k^*+𝖻_k|^\flat_k\le CA^{\kappa/50}`$. For fixed η ∈ [−1,1]<sup>Λ</sup> the quasi-norms of $`a_k^\pm,b_k^\pm,a_k^B,b_k^B`$, as functions of (θ,y), with the weight W<sup>♭</sup> are not larger than those in (8.4), (7.6), because W<sub>k</sub><sup>♭</sup> ≤ W<sub>k</sub>. We use (7.2) for the weight W<sup>♭</sup>, with σ = δ = ½, first for φ<sub>F</sub><sup>1</sup> and the substitution $`(\theta,y)\mapsto(\theta+𝖺(\theta),y+z+y^*+𝖻(\theta))`$, at y = 0:

```math
\varphi_F^1\circ S\circ𝐊(\theta)=(\theta+a^{(1)}(\theta),b^{(1)}(\theta)),\qquad|a_k^{(1)}|_k^\flat,\ |b_k^{(1)}|_k^\flat\le CA^{\kappa/50}.\qquad(9.8)
```

Then $`\Psi(\theta+a^{(1)},b^{(1)})=(\theta+a^{(1)},b^{(2)})`$ with $`b_k^{(2)}=\hat I_k^{-1}(\xi_k'-\xi_k+I_kb_k^{(1)})`$, and by Lemma 10(b) $`|b_k^{(2)}|_k^\flat\prec a_k^{s(1-\beta)}+a_k^{s(n_*-1-\kappa)}`$. Since 1−β ≥ 4κ > 2κ and n<sub>\*</sub> − 1 − κ > 2κ, this is ≺ a<sub>k</sub><sup>2κs</sup>. Finally, by (7.6), $`\varphi_{F_B}^1(\theta+a^{(1)},b^{(2)})=(\theta+a^{(3)},b^{(3)})`$ with

```math
|a_k^{(3)}|_k^\flat\le CA^{\kappa/50},\qquad|b_k^{(3)}|_k^\flat\prec a_k^{2\kappa s}.
```

So $`K_k^{(N)}(\theta)=(\xi_k+\hat I_kb_k^{(3)})^{1/2}e^{-\mathrm i(\theta_k+a_k^{(3)})}=:|u_k^0|e^{-\mathrm i\theta_k}(1+g_k(\theta))`$. As Î<sub>k</sub> ≤ ξ<sub>k</sub>, the power series of (1+x)<sup>1/2</sup> and e<sup>x</sup> give, together with $`|b_k^{(3)}(\theta)|\le(|b_k^{(3)}|_k^\flat)^{1/s}\prec a_k^{2\kappa}`$ for real θ, for small A

```math
|g_k|_k^\flat\le A^{\kappa/60},\qquad\bigl||K_k^{(N)}(\theta)|^2-|u_k^0|^2\bigr|=\hat I_k|b_k^{(3)}(\theta)|\le a_k^\kappa|u_k^0|^2\qquad(k\in\Lambda,\ \theta\in𝕋^\Lambda).\qquad(9.9)
```

*Frequencies.* In the coordinates (θ,y) of Lemma 13 the solution is $`(\theta(t),y(t))=(\theta+t\omega+a^{(1)}(\theta+t\omega),b^{(1)}(\theta+t\omega))`$, and |y<sub>k</sub>(t)| ≤ 1 by (9.8). So ω<sub>k</sub> is the mean value of θ̇<sub>k</sub>, and by (7.9) and Lemma 13

```math
\dot\theta_k-\omega_k^B=I_k^{-1}\partial_{y_k}P_*+I_k^{-1}\partial_{y_k}T_4 .
```

At real points with |y<sub>j</sub>| ≤ 1 the first term is bounded by $`CI_k^{-1}𝗇_{k,\frac{15}8}(P_*)\prec\nu_ka_k^{2\kappa}=a_k^{n_*-\kappa}`$. For the second one we use that $`W(\lambda)\ge I_k^{-s}g_{0,k}^2`$ for λ ∋ k, so that $`\sum_{\lambda\ni k}|T_{4,\lambda}|^se^{\frac{15}8s|\lambda|}\le2A^{20}I_k^sg_{0,k}^{-2}`$ and

```math
I_k^{-1}|\partial_{y_k}T_4|\le C\bigl(2A^{20}g_{0,k}^{-2}\bigr)^{1/s}=C'A^{200}(2^{m_0}\tau_k)^{20}\le\tau_k .
```

As $`\tau_k=a_k^{n_*-2\kappa}`$ and n<sub>\*</sub> − 2κ > 1+κ, we obtain $`|\omega_k-\omega_k^B|\prec a_k^{1+\kappa}`$. By (6.7) and Lemma 10 $`|\omega_k^B-\lambda_k-\sum_mB_{km}^\le|u_m^0|^2|\prec a_k^{2-\beta}`$. Finally let m ∈ Λ, {k,m} ∉ ℛ<sub>1</sub>. Then |k−m| > ½ϱ<sub>k</sub>: otherwise $`\log\frac1{a_m}\ge\log\frac1{a_k}-M\log(1+|k-m|)\ge\frac12\log\frac1{a_k}`$ for small A, so $`|k-m|\le\frac12\varrho_k\le\min(\varrho_k,\varrho_m)`$ and {k,m} ∈ ℛ<sub>1</sub>. So by (P) and (4.4) $`|B_{km}|\le c_0e^{-\gamma|k-m|}\le c_0e^{-\gamma|k-m|/2}a_k^{\gamma C_0/4}\le c_0e^{-\gamma|k-m|/2}a_k^2`$. Altogether, with c<sub>2</sub> = ½ min(κ,1−β) and small A,

```math
\Bigl|\omega_k-\lambda_k-\sum_{m\in\Lambda}B_{km}|u_m^0|^2\Bigr|\le a_k^{1+c_2}\qquad(k\in\Lambda).\qquad(9.10)
```

## 10. Infinite volume: proof of Theorem 3

### 10.1 The sets of good points

Let Λ<sub>∞</sub> = J. For l ∈ ℤ<sup>J</sup><sub>fin</sub> let $`W_j^\flat(l)=\max_{i\in\mathrm{supp}\,l\cup\{j\}}(I_j/I_i)^{s/2}`$; for supp l∪{j} ⊂ Λ<sub>N</sub> this is the number used before. For N ∈ ℕ∪{∞} let 𝒜<sub>N</sub> be the set of all u ∈ ℂ<sup>Λ<sub>N</sub></sup> with $`0.4a_j\le|u_j|^2\le1.1a_j`$ (j ∈ Λ<sub>N</sub>) for which there are ω ∈ ℝ<sup>Λ<sub>N</sub></sup>, 𝗑 ∈ 𝕋<sup>Λ<sub>N</sub></sup> and functions $`g_j(\theta)=\sum_lg_{j,l}e^{\mathrm il\cdot\theta}`$ on 𝕋<sup>Λ<sub>N</sub></sup> (j ∈ Λ<sub>N</sub>, l ∈ ℤ<sup>J</sup><sub>fin</sub>, supp l ⊂ Λ<sub>N</sub>) such that with $`K_j(\theta)=|u_j|e^{-\mathrm i\theta_j}(1+g_j(\theta))`$

1. $`\sum_l|g_{j,l}|^s\,W_j^\flat(l)\,e^{s|l|/2}\le A^{\kappa/60}`$ for all j ∈ Λ<sub>N</sub>;
2. $`|\omega_j-\lambda_j-\sum_{i\in\Lambda_N}B_{ij}|u_i|^2|\le a_j^{1+c_2}`$ for all j ∈ Λ<sub>N</sub>;
3. |l·ω| ≥ t<sub>l</sub> for all l ≠ 0 with supp l ⊂ Λ<sub>N</sub>;
4. K(𝗑) = u, and $`\bigl||K_j(\theta)|^2-|u_j|^2\bigr|\le a_j^\kappa|u_j|^2`$ for all j ∈ Λ<sub>N</sub>, θ ∈ 𝕋<sup>Λ<sub>N</sub></sup>;
5. for every θ ∈ 𝕋<sup>Λ<sub>N</sub></sup> the function t ↦ K(θ+tω) is a solution of $`\mathrm i\dot u_j=\partial H^{(N)}/\partial\bar u_j`$ (j ∈ Λ<sub>N</sub>), respectively of (1.7) if N = ∞.

**Lemma 15.** *Let A be small. Let N<sub>n</sub> ∈ ℕ (n ∈ ℕ) and N ∈ ℕ∪{∞} be such that either N<sub>n</sub> = N for all n, or N = ∞ and N<sub>n</sub> → ∞. Let u<sup>(n)</sup> ∈ 𝒜<sub>N<sub>n</sub></sub> and u<sup>(n)</sup><sub>j</sub> → u<sub>j</sub> for all j ∈ Λ<sub>N</sub>. Then u ∈ 𝒜<sub>N</sub>. In particular 𝒜<sub>N</sub> is closed for N < ∞.*

*Proof.* Let $`\omega^{(n)},𝗑^{(n)},g^{(n)},K^{(n)}`$ belong to u<sup>(n)</sup>. We regard g<sub>j</sub><sup>(n)</sup> as functions on 𝕋<sup>Λ<sub>N</sub></sup>, and put g<sub>j,l</sub><sup>(n)</sup> = 0 if supp l ⊄ Λ<sub>N<sub>n</sub></sub>. By 1. and 2. all coefficients g<sub>j,l</sub><sup>(n)</sup> and, for fixed j, the numbers ω<sub>j</sub><sup>(n)</sup> are bounded. By a diagonal argument we may assume, after passing to a subsequence, that g<sub>j,l</sub><sup>(n)</sup> → g<sub>j,l</sub>, ω<sub>j</sub><sup>(n)</sup> → ω<sub>j</sub>, 𝗑<sub>j</sub><sup>(n)</sup> → 𝗑<sub>j</sub> in 𝕋 for all j, l. By Fatou's lemma 1. holds for g<sub>j,l</sub>. As ∑<sub>i</sub> |B<sub>ij</sub>| < ∞ and $`|u_i^{(n)}|^2\le1.1a_i`$, 2. holds in the limit, and 3. is clear.

*Uniform convergence.* Let j and X > 0 be given. The set $`ℒ_X=\{l:W_j^\flat(l)e^{s|l|/4}\le X\}`$ is finite, since $`W_j^\flat(l)\ge(I_j/I_i)^{s/2}`$ for i ∈ supp l, and I<sub>i</sub> → 0 for |i| → ∞. By 1. and $`\sum x_l\le(\sum x_l^s)^{1/s}`$

```math
\sum_{l\notinℒ_X}|g_{j,l}^{(n)}|e^{|l|/4}\le\Bigl(\sum_{l\notinℒ_X}|g_{j,l}^{(n)}|^se^{s|l|/4}\Bigr)^{1/s}\le\Bigl(\frac{A^{\kappa/60}}X\Bigr)^{1/s}
```

uniformly in n, and the same is true for g<sub>j,l</sub>. Hence $`g_j^{(n)}\to g_j:=\sum_lg_{j,l}e^{\mathrm il\cdot\theta}`$ uniformly on 𝕋<sup>Λ<sub>N</sub></sup>, and g<sub>j</sub> is continuous. Let $`K_j(\theta)=|u_j|e^{-\mathrm i\theta_j}(1+g_j(\theta))`$. Then K<sub>j</sub><sup>(n)</sup> → K<sub>j</sub> uniformly. This gives 4.: $`K_j(𝗑)=\lim K_j^{(n)}(𝗑^{(n)})=\lim u_j^{(n)}=u_j`$, and the estimate passes to the limit.

*The equations.* For θ ∈ 𝕋<sup>Λ<sub>N</sub></sup>

```math
|g_j^{(n)}(\theta+t\omega^{(n)})-g_j(\theta+t\omega)|\le\sup|g_j^{(n)}-g_j|+|g_j(\theta+t\omega^{(n)})-g_j(\theta+t\omega)|\to0
```

locally uniformly in t, because the Fourier series of g<sub>j</sub> converges absolutely and ω<sup>(n)</sup> → ω componentwise. (If N = ∞, the components of θ and ω<sup>(n)</sup> outside of Λ<sub>N<sub>n</sub></sub> do not occur in g<sup>(n)</sup>; let these components of ω<sup>(n)</sup> be 0.) So $`K_j^{(n)}(\theta+t\omega^{(n)})\to K_j(\theta+t\omega)`$ locally uniformly in t, for every j. All these functions are bounded by 2. By (P) the series ∂P/∂ū<sub>j</sub> converges absolutely and uniformly on {|u<sub>i</sub>| ≤ 2 ∀i}, and $`\partial P^{(N_n)}/\partial\bar u_j`$ is a partial sum of it, which for N<sub>n</sub> → ∞ contains every given term if n is large. So one can pass to the limit in the integrated equations. This is 5. ∎

### 10.2 Probability

**Lemma 16.** *There are C ≥ 1 and c > 0, depending only on the given quantities, such that ℙ(u<sup>(N)</sup> ∉ 𝒜<sub>N</sub>) ≤ CA<sup>c</sup> for small A and all N ∈ ℕ, where $`u^{(N)}=E_N(q^0|_{\Lambda_N})`$.*

*Proof.* If (𝖡,θ<sup>0</sup>) is admissible and v ∈ 𝐆′(𝖡,θ<sup>0</sup>), the point u = (v,θ<sup>0</sup>) belongs to 𝒜<sub>N</sub>: this is (6.5), (9.9), (9.10), the definition of 𝐆′, (9.7) and the statement before it. For u = (v,θ<sup>0</sup>) ∈ 𝒰<sub>N</sub><sup>1</sup> (Lemma 11) let 𝖡(v) be the box which contains v. Then (𝖡(v),θ<sup>0</sup>) is admissible. For every admissible pair 𝖡×{θ<sup>0</sup>} ⊂ 𝒰<sub>N</sub>, and by (9.6) the set {v ∈ 𝖡: (v,θ<sup>0</sup>) ∉ 𝒜<sub>N</sub>}, which is a Borel set by Lemma 15, has at most the measure 3A<sup>0.007κ</sup>|𝖡|. The law of u<sup>(N)</sup> has a constant density ρ<sub>N</sub> on 𝒰<sub>N</sub> in the coordinates (v,θ<sup>0</sup>). So by Fubini's theorem

```math
ℙ(u^{(N)}\in𝒰_N^1\setminus𝒜_N)\le\sum_{𝖡}\int_{\{\theta^0:\,𝖡\times\{\theta^0\}\subset𝒰_N\}}3A^{0.007\kappa}\,|𝖡|\,\rho_N\,d\theta^0\le3A^{0.007\kappa}\,ℙ(u^{(N)}\in𝒰_N)=3A^{0.007\kappa}
```

(for the θ<sup>0</sup> in the domain of integration for which (𝖡,θ<sup>0</sup>) is not admissible, 𝖡×{θ<sup>0</sup>} does not meet 𝒰<sub>N</sub><sup>1</sup>). Together with Lemma 11 this proves the lemma. ∎

### 10.3 Proof of Theorem 3

Let 𝒢 be the set of all z ∈ supp 𝐦 with u<sup>(N)</sup> ∈ 𝒜<sub>N</sub> for infinitely many N ∈ ℕ. It is a Borel set, and $`𝐦(𝒢)\ge\limsup_Nℙ(u^{(N)}\in𝒜_N)\ge1-CA^c`$ by Lemma 16. Let z ∈ 𝒢. By (E) $`u_j^{(N)}=\sum_{|x|\le N}E_{jx}q_x^0\to u_j^0`$ for every j. So by Lemma 15 u<sup>0</sup> ∈ 𝒜<sub>∞</sub>. In particular u<sub>j</sub><sup>0</sup> ≠ 0 for all j. Let ω, 𝗑, g<sub>j</sub>, K be as in the definition of 𝒜<sub>∞</sub> for u = u<sup>0</sup>. They have the properties required in Theorem 3:

*(iii)* From 1., W<sub>j</sub><sup>♭</sup> ≥ 1 and 1/s = 10 we get $`\sum_l|g_{j,l}|e^{|l|/2}\le A^{\kappa/6}`$. The second estimate is contained in 4.

*(ii)* is 3. and 2.

*(i)* The first statement is 5. and 4. *Uniqueness:* let u, u′ be two solutions of (1.7) on [−τ,τ] with u(0) = u′(0) and |u<sub>j</sub>(t)|, |u<sub>j</sub>′(t)| ≤ X for all j, t. The functions $`e^{\mathrm i\lambda_jt}(u_j-u_j')`$ have the derivatives $`-\mathrm ie^{\mathrm i\lambda_jt}(\partial P/\partial\bar u_j(u)-\partial P/\partial\bar u_j(u'))`$. By (P) their moduli are at most C(X) sup<sub>i</sub> |u<sub>i</sub>−u<sub>i</sub>′| with C(X) independent of j. So $`𝗎(t)=\sup_j|u_j(t)-u'_j(t)|\le2X`$ satisfies $`𝗎(t)\le C(X)|\int_0^t𝗎(t')dt'|`$, hence 𝗎 = 0. The solution K(𝗑+tω) is bounded in j and t by 4.

*(iv)* By (iii) $`\sum_l|g_{j,l}|e^{|l|/2}\le\frac1{10}`$ for small A. So |g<sub>j</sub>| ≤ ⅒, and K is continuous. Let K(θ) = K(θ′), and let d<sub>j</sub> ∈ [0,π] be the distance of θ<sub>j</sub>−θ<sub>j</sub>′ to 2πℤ. From $`e^{-\mathrm i(\theta_j-\theta_j')}=(1+g_j(\theta'))/(1+g_j(\theta))`$ and |l| ≤ e<sup>|l|/2</sup>

```math
\tfrac2\pi d_j\le|e^{-\mathrm i(\theta_j-\theta'_j)}-1|\le\tfrac{10}9|g_j(\theta)-g_j(\theta')|\le\tfrac{10}9\sum_l|g_{j,l}||l|\,\sup_id_i\le\tfrac19\sup_id_i .
```

So $`\sup_jd_j\le\frac\pi{18}\sup_id_i`$, i.e. θ = θ′. As 𝕋<sup>J</sup> is compact, K is a homeomorphism onto its image. Since l·ω ≠ 0 for l ≠ 0, {θ+tω: t ∈ ℝ} is dense in 𝕋<sup>J</sup> by Kronecker's theorem (applied to finitely many coordinates).

*(v)* $`K_j(\theta+t\omega)=|u_j^0|e^{-\mathrm i(\theta_j+t\omega_j)}\sum_l(\delta_{l,0}+g_{j,l})e^{\mathrm il\cdot\theta}e^{\mathrm itl\cdot\omega}`$ is an absolutely and uniformly convergent series of exponentials $`e^{\mathrm it\tau}`$, τ ∈ ℝ, hence almost periodic. Theorem 3 is proved. ∎

## 11. What this does and does not settle

*What is proved.* For fixed equations with hopping between the sites, in every dimension, most initial data of a given polynomial decay (with respect to the product measure 𝐦, for small amplitude A) lie on invariant tori of full dimension. The solutions are almost periodic, and their profile $`|q_x(t)|^2\sim Aw_x^{-M}`$ is preserved for all times. For the Maryland model this holds for M > 4d, small |ε| and almost every phase ϑ; for certain limit-periodic potentials it holds for every M > 0.

*What is not proved.*

1. *All data.* For every A there remains an exceptional set of data of measure at most CA<sup>c</sup>, about which nothing is said. (For all data in ℓ<sup>2</sup>, every hopping and every phase without a pole there are bounds for the decay of the maximum and for the growth of the moments in the note with the same file name in the folder `targets/p189`.) The good set is not shown to contain an open set, and no stability of the tori or of the solutions on them is claimed.

2. *The random potential.* If the V<sub>x</sub> are independent random variables with a common density and ε ≠ 0, Theorem 3 does not apply directly, for two reasons. First, it needs the non-resonance condition (N) with p = 5 for the eigenvalues of ε𝐓+V, i.e. a polynomial lower bound for $`|\lambda_{j_1}+\lambda_{j_2}-\lambda_{j_3}-\lambda_{j_4}|`$ which holds for almost every V and all quadruples, with a loss which is subexponential in their diameter. Such a bound is not proved here. Secondly, almost surely there are infinitely many pairs of neighbouring sites with |V<sub>x</sub>−V<sub>y</sub>| ≪ |ε|. There two eigenfunctions are spread over both sites, so that (E) and (T) are violated. These resonant groups of sites need a separate treatment. (For ε = 0, or for a coupling in the nonlinear part only, see [A] and [D].) *Added later on 30 December 2026:* for d = 1 and independent V<sub>x</sub> with a uniform distribution both difficulties are treated in `NOTE-RANDOM-POTENTIAL-FIXED-HOPPING.md`, for data which decrease at least like a very large power of |x|. For d ≥ 2 and large disorder see `NOTE-FIXED-HOPPING-HIGHER-DIMENSION.md`.

3. *Optimality.* The bound 4d is what the simple estimate of Section 2.4 gives. In (1.8) the term ς is due to the use of absolute values of the small divisors in the normal form. We do not know if it is necessary.

4. *Other rates of decay.* The proof uses the polynomial decay in (R1): on sets of logarithmic diameter the amplitudes are comparable up to factors a<sup>−δ</sup>. Exponentially decaying data, or data which are concentrated on finitely many sites, are not treated.

5. *Order of the constants.* First ε<sub>0</sub> is chosen, depending on d, α, b<sub>\*</sub>, M; then A<sub>0</sub> depends also on ε and ϑ, and Theorem 1 contains no lower bound for A<sub>0</sub>. The null set of the phases depends on ε.

6. *Powers of the nonlinearity.* The term b<sub>x</sub>|q<sub>x</sub>|<sup>2</sup>q<sub>x</sub> produces the twist. Pure higher nonlinearities |q<sub>x</sub>|<sup>2m</sup> q<sub>x</sub>, m ≥ 2, are not treated as the leading term.

7. *Regularity in time.* The frequencies λ<sub>j</sub> of the Maryland model are unbounded. We claim only that the components are almost periodic functions of t which are, by the equation, infinitely often differentiable. If sup<sub>j</sub> |λ<sub>j</sub>| < ∞, as in Theorem 2, then sup<sub>j</sub> |ω<sub>j</sub>| < ∞, and by (iii) every component u<sub>j</sub> extends to a bounded holomorphic function in a strip |Im t| < c.

*Remark, added after the audit.* One of the auditors found a shorter proof of a stronger form of Lemma 5: the lower bound holds for every exponent ς > d. With ς ∈ (d,M−2d) Section 2.6 would then give Theorem 1 for M > 3d. The proof is in Section 5.1 of `AUDIT-MARYLAND-A.md`. Nobody else has checked it, and Theorem 1 was not changed.

## 12. What is due to others

Only texts which were read are cited for a statement, at the place given. Works which were not available are named only through the text in which they are quoted. The references which were added after the audit were read by the auditors, as far as is said in Section 7 of `AUDIT-MARYLAND-A.md` and in Section 11 of `AUDIT-MARYLAND-C.md`.

* *The Maryland model.* The explicit diagonalisation by the Cayley transform (Lemma 1) is well known. S. Jitomirskaya and F. Yang (arXiv:1909.12336v1, p. 1) describe the known proofs as "based on a Cayley transform that reduced the eigenvalue problem to solving certain explicit cohomological equation". The model was introduced by S. Fishman, D. R. Grempel and R. E. Prange (Phys. Rev. Lett. 49 (1982), 509–512 and 833–836), and the second paper shows that it is solvable. Localisation for small |ε| is due to J. Bellissard, R. Lima and E. Scoppola (Comm. Math. Phys. 88 (1983), 465–477), and for all couplings to A. L. Figotin and L. A. Pastur (Comm. Math. Phys. 95 (1984), 401–425) and B. Simon (Ann. Physics 159 (1985), 157–183); all as quoted in arXiv:2502.16397v1, pp. 2–4.

* *The question.* S. Liu, Y. Shi and Z. Zhang, arXiv:2502.16397v1 (23 February 2025), Theorem 1.1: for the nonlinearity δ|u|<sup>2p</sup> u, small δ, a set of phases of measure close to 1 and 0 < ε < ε̃(δ), where ε̃(δ) → 0 for δ → 0, quasi-periodic solutions with b frequencies and exponential decay in x near $`\sum_{k\le b}a_ke^{-\mathrm i\mu_{\beta_k}t}\phi_{\beta_k}`$ for most a ∈ [1,2]<sup>b</sup>. (In Theorem 1 above ε is fixed and the amplitude is small, and the decay is polynomial.) Their equation with p = 1, δ ≠ 0 is (1.3) with b<sub>x</sub> = sgn δ after q = |δ|<sup>1/2</sup> u. Remark 1.1 (3), p. 3, asks for almost periodic solutions. Their Theorem 2.4 contains lower bounds for integer combinations of eigenvalues. As in our Lemmas 3 and 4, these are obtained from a Wronskian of the functions cot π(θ+j·α), which is a Vandermonde determinant ((2.16) and Remark 2.4 (2) there), and from the Diophantine condition. Lemmas 3–5 differ in the following points: they concern the exact function Λ<sub>ε</sub> for a fixed ε and all quadruples of sites, and the relation ∑<sub>i</sub> l<sub>i</sub> = 0 is used, which gives the power η<sup>1/2</sup> in Lemma 4. Quasi-periodic solutions for d = 1 were constructed before by J. Geng and Z. Zhao (SIAM J. Math. Anal. 45 (2013), 3651–3689, as quoted in arXiv:2502.16397v1, p. 4). For other fixed quasi-periodic potentials they were constructed by J. Geng, J. You and Z. Zhao (Geom. Funct. Anal. 24 (2014), 116–158, d = 1) and by Y. Shi and W.-M. Wang (arXiv:2405.17513v2; Forum Math. Sigma 14 (2026), e88, all d).

* *Long times.* R. Cui and Z. Zhao, arXiv:2605.16624v1 (15 May 2026; version 2 is a withdrawal, "covered by a submitted preprint"), Theorem 1.1: for the same equation with b<sub>x</sub> = 1, small ε > 0 and most phases, if ‖q(0)‖<sub>s</sub> ≤ c δ with small δ in a weighted ℓ<sup>2</sup>-space of high order s, then ‖q(t)‖<sub>s</sub> = O(δ) for $`|t|\le\varepsilon^{-1}\delta^{-M_*}`$. H. Cong, Y. Sun, Z. Zhang and J. Zhao (J. Differential Equations 490 (2027), as quoted in arXiv:2612.26818v1, p. 2) prove localisation of sufficiently localised data on arbitrarily long polynomial time scales for the nonlinear Maryland model on higher-dimensional lattices. For d = 1 and the tangent potential long times are the subject of X. Wu and Z. Zhang (Discrete Contin. Dyn. Syst. 56 (2026), 476–500, doi 10.3934/dcds.2026114), who by their introduction also bound the divisors by a Wronskian of Vandermonde type, and of H. Cong, Z. Cui, Y. Shi and Z. Zhang (J. Math. Phys. 67 (2026), 012701, doi 10.1063/5.0238889). L. Mi, Y. Sun, P. Wang and J. Zhao, arXiv:2612.26818v1 (16 December 2026): bounds for the second moment on super-polynomial times for d = 1 and random or cosine potentials. They write on p. 3 about the constructions by KAM theory: "The essential restriction is that these constructions establish localization only for initial data in a set of very small measure." The theorems above concern sets of large measure (for the measures 𝐦 and the potentials considered here). M. Johansson, G. Kopidakis and S. Aubry, arXiv:1007.1912v1 (12 July 2010), suggested on the basis of empirical arguments and numerical results that in the one-dimensional discrete nonlinear Schrödinger equation with a random potential part of the initial data generates almost periodic solutions on KAM tori.

* *The inverse spectral theorem* used for Theorem 2 is due to J. Pöschel (Comm. Math. Phys. 88 (1983), 447–463). It is quoted from D. Damanik and Z. Gan, arXiv:1207.5881v1, Theorem 4.1, and arXiv:1003.1695v3 (3 May 2010), Theorem 5.1 (p. 9). On p. 10 of the second paper Pöschel's own example with the algebra ℳ of Section 3.2 is given.

* *Tori of full dimension.* The line of work which begins with J. Fröhlich, T. Spencer and C. E. Wayne, J. Pöschel, and J. Bourgain is described in [A], [B] and [D]. The method of this note, the use of the initial datum itself as the parameter together with a KAM theorem for the torus through a given point, is that of [D] and [E]. For lattices with a fixed potential and without external parameters the closest result is due to H. Cong, Z. Liu, Z. Zhang and J. Zhao (J. Stat. Phys. 193 (2026), article 132, doi 10.1007/s10955-026-03701-3). From the abstract: "We prove that, for any fixed potential V, there are plenty of full-dimensional KAM tori in infinite-dimensional Hamiltonian systems with short-range interactions." There the actions decay faster than every power. (The article is not openly available, and its exact hypotheses on the coupling could not be compared.) See Section 7 of [E], where results on infinitely many rotators are described too. Tori of full dimension with a faster decay, for couplings of all pairs of sites, are constructed by H. Cong, W. Ding, Z. Zhang and J. Zhao, arXiv:2607.10259v1, and by D. Dolgopyat, B. Fayad and J. Paradela, arXiv:2605.15928v1; see Section 7 of [D].
