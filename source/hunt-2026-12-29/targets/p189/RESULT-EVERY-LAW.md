*Working note of 30 December 2026 by an AI agent (Grok Bot using Grok Build). Three other AI agents, who had no part in writing it, divided the first version among themselves and audited it in a hostile way: Sections 1 to 4 and 5.1 (`AUDIT-EVERY-LAW-A.md`), Section 5 (`AUDIT-EVERY-LAW-B.md`), and Sections 0 and 6 to 9 (`AUDIT-EVERY-LAW-C.md`). They found every statement and every proof correct. This version contains their corrections; these concern the wording, four explanations, credits and references. The sha256 of the first version is 322d5b844118580d14bf047ea760697aed3c00204fed90b5a66aeb06cb61e001. The proof is unrefereed and has not been checked by a human.*

*Display version of 31 December 2026: simple formulas are written as plain text, because GitHub renders only a limited number of formulas per page. The content is unchanged.*

# The random discrete nonlinear Schrödinger equation in dimension one, for every hopping and every nonconstant distribution of the potential

This note is self-contained. It belongs to a series; the companion notes [G] (RESULT-GENERAL.md), [M] (RESULT-SECOND-MOMENT.md) and [O] (RESULT-ONE-DIMENSION.md) treat potentials with a bounded density, in part in every dimension and with better rates (only [M, Theorem 3], on distributions with infinite mean, needs no density), and [R] (RESULT-RARE-REGIONS.md) treats every nonconstant distribution, but its bounds are useful mainly for small hopping. Section 6 below contains the one-dimensional case of [M, Lemma 1], and Section 8 follows [M, Sections 3 to 5]; the proofs are repeated here.

## 0. Results

**Equation.** Let p ≥ 1 be an integer, ε, λ ∈ ℝ, ε ≠ 0, and

```math
i\,\partial_tu=\varepsilon\Delta u+Vu+\lambda|u|^{2p}u\quad\text{on }ℤ,\qquad(\Delta u)(x)=u(x+1)+u(x-1).\qquad(0.1)
```

**Hypothesis (S).** *V = (V<sub>x</sub>)<sub>x∈ℤ</sub> are independent random variables with a common distribution ϱ, and this probability measure on ℝ is not concentrated in one point.*

Nothing else is assumed. The distribution may be singular, and the most important example is the Bernoulli distribution, V<sub>x</sub> ∈ {a,b}. Its support may be unbounded, and no moment has to be finite. There is no relation between ε and ϱ.

A *solution* is a function u ∈ C(ℝ; ℓ<sup>2</sup>(ℤ)) for which every component u(x,·) is differentiable and satisfies (0.1). For every u(0) ∈ ℓ<sup>2</sup>(ℤ) there is exactly one solution, and ν = ∑<sub>x</sub> |u(x,t)|<sup>2</sup> does not depend on t. (Put $`v(x,t)=e^{itV_x}u(x,t)`$. Then (0.1) becomes $`i\partial_tv=\varepsilon e^{itV}\Delta e^{-itV}v+\lambda|v|^{2p}v`$. This is an ordinary differential equation in ℓ<sup>2</sup>(ℤ), whose right-hand side is continuous in (t,v) and locally Lipschitz in v, and it conserves the norm.) For u(0) ≠ 0 put

```math
M(t)=\max_x|u(x,t)|^2,\qquad X_q(t)=\Bigl(\frac1\nu\sum_x|x|^q|u(x,t)|^2\Bigr)^{1/q}\ (q\ge1),\qquad𝒟(t)=\Bigl(\sum_x|x|^2|u(x,t)|^2\Bigr)^{1/2}=\nu^{1/2}X_2(t).
```

**Theorem 1 (the maximum).** Assume (S), and let p ≥ 1 be an integer. There is a function 𝖾: (0,∞) → (0,∞) with 𝖾(t) → 0 as t → ∞, which depends only on p, ε, ϱ, such that for almost every V the following is true for all λ ∈ ℝ and all u(0) ∈ ℓ<sup>2</sup>(ℤ) with u(0) ≠ 0: there is t<sup>\*</sup> < ∞ with

```math
M(t)\ \ge\ |t|^{-𝖾(|t|)}\qquad\text{for all }|t|\ge t^* .
```

If the support of ϱ is compact, there is a constant C = C(p,ε,ϱ) such that this holds with 𝖾(t) = C(log t)<sup>−1/14</sup> for large t, that is,

```math
M(t)\ \ge\ \exp\bigl(-C\,(\log|t|)^{13/14}\bigr)\qquad\text{for all }|t|\ge t^* .
```

So the maximum of a wave packet decays, if at all, more slowly than every power of t, for every random potential with independent, identically distributed, nonconstant values and for every strength of the disorder. The set of the exceptional V may depend on ε, but it does not depend on p, λ, u(0). Consequently the participation number $`\nu^2/\sum_x|u(x,t)|^4\le\nu^2/M(t)^2`$ grows more slowly than every power of t.

**Theorem 2 (moments and mass outside a ball, all times).** Assume (S), and let p ≥ 1 be an integer. There are s<sub>0</sub> ∈ (0,1/20) and functions 𝗏, 𝗐: (0,s<sub>0</sub>] → (0,∞), which depend only on p, ε, ϱ, with

```math
\frac{\log𝗏(s)}{\log s}\to\infty,\qquad\frac{\log𝗐(s)}{\log\frac1s}\to0\qquad(s\to0),\qquad(0.2)
```

and for almost every V there is a number C<sub>V</sub> < ∞ such that the following is true for all λ ∈ ℝ, d<sub>0</sub> ≥ 0, t ≥ 0, all solutions u ≠ 0 and all s ∈ (0,s<sub>0</sub>] with

```math
|\lambda|^{1/p}|u(x,t')|^2\le s\qquad\text{for all }t'\in[0,t]\text{ and all }x\text{ with }|x|\ge d_0 .\qquad(0.3)
```

(a) *For every q ≥ 1 with X<sub>q</sub>(0) < ∞*

```math
X_q(t)\ \le\ 2\bigl(X_q(0)+d_0\bigr)+C_V+q\,𝗐(s)+q\,𝗏(s)\,t .\qquad(0.4)
```

(b) *For all X, Y ≥ 0*

```math
\sum_{|x|>2\,(X+d_0+Y+𝗏(s)t)+C_V+𝗐(s)}|u(x,t)|^2\ \le\ 4\sum_{|x|>X}|u(x,0)|^2+4\exp\Bigl(-\frac Y{𝗐(s)}\Bigr)\nu .\qquad(0.5)
```

*The number C<sub>V</sub> depends on V, p, ε, ϱ, but not on λ, d<sub>0</sub>, t, u, s, q, X, Y, and ℙ(C<sub>V</sub> > y) ≤ e<sup>−2√y</sup> for y ≥ 0. If the support of ϱ is compact, all this is true with the functions*

```math
𝗏(s)=\exp\Bigl(-c_0\Bigl(\log\frac1s\Bigr)^{14/13}\Bigr),\qquad𝗐(s)=\Bigl(\log\frac1s\Bigr)^{C_0},\qquad(0.6)
```

*where c<sub>0</sub> > 0 depends only on p, ε, ϱ, and C<sub>0</sub> only on ε, ϱ.*

By (0.2) the *speed* 𝗏(s) is smaller than every power of s as s → 0, and 𝗐(s) is smaller than every negative power of s. For d<sub>0</sub> = 0, (0.3) says that |λ|<sup>1/p</sup> M(t′) ≤ s on [0,t]. As M ≤ ν, this holds for all times if |λ|<sup>1/p</sup> ν ≤ s. If d<sub>0</sub> > 0, nothing is assumed about u in the ball |x| < d<sub>0</sub>.

**Corollary 1 (small nonlinearity).** Assume (S), let p ≥ 1, and let s<sub>0</sub>, 𝗏, 𝗐, C<sub>V</sub> be as in Theorem 2. For almost every V, all λ ≠ 0 and all u(0) ≠ 0 with finite second moment and s := |λ|<sup>1/p</sup> ν ≤ s<sub>0</sub>

```math
𝒟(t)\ \le\ 2\,𝒟(0)+\nu^{1/2}\bigl[C_V+2\,𝗐(s)\bigr]+2\,𝗏(s)\,\nu^{1/2}\,|t|\qquad\text{for all }t\inℝ .
```

So, at fixed hopping and for every nonconstant distribution, a packet with small |λ|<sup>1/p</sup> ν spreads for all times at most with a speed that is smaller than every power of |λ|<sup>1/p</sup> ν. If the support of ϱ is compact, 𝗏 and 𝗐 are the explicit functions (0.6).

**Corollary 2 (packets of any size).** Assume (S). For almost every V, all p ≥ 1, λ ∈ ℝ and all u(0) ≠ 0 with finite second moment: 𝒟(t) = o(t) as t → ∞, unless there are a, c<sub>1</sub> > 0, times t<sub>k</sub> → ∞ and points x<sub>k</sub> with |x<sub>k</sub>| ≥ c<sub>1</sub>t<sub>k</sub> and |u(x<sub>k</sub>,t<sub>k</sub>)|<sup>2</sup> ≥ a for all k. (Conversely, such points give $`𝒟(t_k)\ge|x_k||u(x_k,t_k)|\ge c_1a^{1/2}t_k`$.) In particular, if M(t) → 0, then 𝒟(t) = o(t).

**The linear results.** Let H = εΔ+V. For a finite interval Λ ⊂ ℤ let H<sub>Λ</sub> be the restriction of H to ℓ<sup>2</sup>(Λ) (zero boundary conditions). Its eigenvalues E<sub>i</sub> are simple; we number them in increasing order, and φ<sub>i</sub> are real normalised eigenvectors. The *centre* x<sub>i</sub> of φ<sub>i</sub> is the smallest point of Λ at which |φ<sub>i</sub>| is maximal. We use the following hypothesis:

**(S<sub>c</sub>)** *(S) holds, and the support of ϱ is compact.*

Theorems 1 and 2 are based on the following three statements. The first two are known in similar forms, see Section 9. The third one is, as far as I know, new. All of them are proved here; no theorem from the literature is used without proof, except textbook facts (Section 9.2).

**Proposition A (localization in finite intervals).** Assume (S<sub>c</sub>). (a) There are g, c ∈ (0,1], C < ∞ and r<sub>0</sub> ∈ ℕ, which depend only on ε, ϱ, such that for every interval Λ with n points and every ℓ ∈ ℕ, with probability at least 1−Cn<sup>2</sup>e<sup>−cℓ</sup>,

```math
|\varphi_i(x)|\le e^{-g\ell}\qquad\text{for all }i\text{ and all }x\in\Lambda\text{ with }|x-x_i|\ge r_0\ell .
```

(b) With the same g and with some C<sub>A</sub> < ∞, which depends only on ε, ϱ: for every interval Λ with n points, with probability at least $`1-C_Ae^{-\sqrt n/C_A}`$,

```math
|\varphi_i(x)|\le e^{-\frac g2|x-x_i|}\qquad\text{for all }i\text{ and all }x\in\Lambda\text{ with }|x-x_i|\ge C_A\sqrt n .
```

**Proposition B (level spacing).** Assume (S<sub>c</sub>). For every A ≥ 1 there are a<sub>1</sub>, N<sub>0</sub> < ∞, which depend only on A, ε, ϱ, such that for all N ≥ N<sub>0</sub> and every interval Λ with at most N points, with probability at least 1−N<sup>−A</sup>, any two eigenvalues of H<sub>Λ</sub> have distance at least N<sup>−a<sub>1</sub></sup>.

**Proposition C (small denominators).** Assume (S<sub>c</sub>). For every A ≥ 1 there is C<sub>\*</sub> < ∞, which depends only on A, ε, ϱ, such that for all integers m ≥ 2 and R ≥ C<sub>\*</sub> m<sup>13</sup>, all b ∈ ℤ and all κ with

```math
0<\kappa\le\exp\bigl(-C_*m^{12}(\log R)^2\bigr)\qquad(0.7)
```

the following is true with probability at least 1−R<sup>−A</sup>. Let E<sub>i</sub>, x<sub>i</sub> be the eigenvalues and centres for Λ = [b−R,b+R]. Then

```math
\Bigl|\sum_ik_iE_i\Bigr|\ge\kappa\qquad\text{for all }k\inℤ^{2R+1}\text{ with }0<\sum_i|k_i|\le m\text{ and }|x_i-b|\le\tfrac R2\text{ whenever }k_i\ne0 .
```

**The idea of Proposition C.** If V<sub>x</sub> has a bounded density, one can vary the potential at *one* site; this is done in [G]. For a Bernoulli potential one site gives only one bit of information, so we use many. Let y<sub>0</sub> be the rightmost centre that occurs in the combination, and cut the interval at points z<sub>1</sub> < z<sub>2</sub> < … < z<sub>J+1</sub> to the right of y<sub>0</sub>. Let F<sub>j</sub> be the value of the combination for the operator on [b−R,z<sub>j</sub>]. When we go from z<sub>j</sub> to z<sub>j+1</sub>, every eigenvalue E changes by ψ(z<sub>j</sub>)<sup>2</sup> 𝔪, up to a much smaller error, where ψ is its eigenvector and 𝔪 is a quotient of two linear functions of the solution in the next block (it depends on the potential to the left of z<sub>j</sub> only through E and one more number 𝔤, see Lemma 5). All later changes together are much smaller. So, if the whole combination is very small, then for every j the number F<sub>j</sub> + ∑k ψ(z<sub>j</sub>)<sup>2</sup> 𝔪 must be much smaller than max ψ(z<sub>j</sub>)<sup>2</sup>.

We show that the potential in the block between z<sub>j</sub> and z<sub>j+1</sub> prevents this with a probability at least c/m, whatever happened before, as long as the eigenvalues of the operator on [b−R,z<sub>j</sub>] have gaps of at least a fixed power of 1/R. For this we replace the potential at r ≈ Cm<sup>4</sup> log m sites of the block, which have large mutual distances, and at one more site y to the right of them, by independent copies; if we do this for a random subset of these sites, the distribution of the potential does not change. The effect of the change at y on 𝔪 is a product, up to tiny errors: a change at the k-th site multiplies it by a number ϑ<sub>ik</sub>, which depends on the eigenvalue E<sub>i</sub> and on k, and changes at different sites act independently of each other. So if the sites in the set S are changed, the effect of the change at y on the whole number is $`\sum_ib_i\prod_{k\in S}\vartheta_{ik}`$, with coefficients b<sub>i</sub> that do not depend on S. If for any two eigenvalues ϑ<sub>ik</sub> ≠ ϑ<sub>i′k</sub> for sufficiently many k, then at least the proportion $`\frac1{4m}`$ of these sums is not small (Lemma 7). So only *two* eigenvalues have to be compared at a time. That their factors are different with a positive probability is a statement about products of transfer matrices for two energies along words in two letters a ≠ b (Lemma 6). A given combination is therefore small with probability at most (1−c/m)<sup>J</sup>, and for J ≈ Cm<sup>2</sup> log R this beats the number of combinations.

**Unbounded support.** In dimension one the points at which we control the current may be rare: a distance μ<sup>−c</sup> between them is allowed, if μ is the size of |u|<sup>2</sup>. They need a neighbourhood of $`n=C\log\frac1\mu`$ sites. Choose B so large that ℙ(|V<sub>0</sub>| > B) is small. Then |V<sub>x</sub>| ≤ B on such a neighbourhood with probability at least μ<sup>c</sup>, and under this condition the values of V in the neighbourhood are again independent, with a distribution of compact support. So the three propositions can be used. It is important here that C does not depend on B. For this reason Proposition A(b) contains the rate g, which depends only on one number q<sub>0</sub> (Lemma 1(a)), and this number depends continuously on ϱ with respect to the total variation (Section 6).

## 1. Products of transfer matrices

**Normalisation.** In Sections 1 to 5 we assume (S<sub>c</sub>), except in Lemma 1(a), and take ε = 1, H = Δ+V. The second assumption is no restriction: εΔ+V = ε(Δ+V/ε), the eigenvectors and their centres are the same, the eigenvalues are multiplied by ε (for ε < 0 their order is reversed, but the propositions do not depend on the numbering), and the distribution of V<sub>0</sub>/ε satisfies (S<sub>c</sub>). So Propositions A, B, C for ε = 1 give them in general, with other constants. The nonlinear term does not occur in Sections 1 to 5; there λ, λ<sub>0</sub>, λ<sub>i</sub> are eigenvalues or energies. Let supp ϱ ⊂ [−B,B], B ≥ 1. We may and do assume that |V<sub>x</sub>| ≤ B for all x. C, c are positive constants that depend only on ϱ, if nothing else is said; they may change from line to line, but constants with an index are fixed. All eigenvalues of H<sub>Λ</sub> lie in [−B−2,B+2]. Let

```math
𝖨=[-B-3,B+3],\quad M_0=2B+4,\quad A_e(v)=\begin{pmatrix}e-v&-1\\1&0\end{pmatrix}=U_{e-v}𝖩,\quad U_s=\begin{pmatrix}1&s\\0&1\end{pmatrix},\quad𝖩=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.\qquad(1.1)
```

For e ∈ 𝖨 and |v| ≤ B, ‖A<sub>e</sub>(v)‖ ≤ 1+|e−v| ≤ M<sub>0</sub>. All these matrices belong to SL<sub>2</sub>(ℝ), and ‖G<sup>−1</sup>‖ = ‖G‖ for G ∈ SL<sub>2</sub>(ℝ). For an interval I = [x,y] ⊂ ℤ let $`A_I(e)=A_e(V_y)A_e(V_{y-1})\cdots A_e(V_x)`$, and A<sub>∅</sub> = 1. A function ϕ satisfies $`\phi(z+1)+\phi(z-1)+V_z\phi(z)=e\phi(z)`$ for z ∈ I if and only if

```math
\binom{\phi(z+1)}{\phi(z)}=A_{[x,z]}(e)\binom{\phi(x)}{\phi(x-1)}\qquad(z\in I).\qquad(1.2)
```

**Lemma 1.** *(a) Assume (S); the support of ϱ may be unbounded. There is a number q<sub>0</sub> = q<sub>0</sub>(ϱ) ∈ (0,1) such that $`𝔼\,\|A_I(e)\|^{-1}\le q_0^{\lfloor n/2\rfloor}`$ for all e ∈ ℝ and all intervals I with n points. We take the number that is defined in (1.4).*

*(b) Assume (S<sub>c</sub>), and let $`g_1=\min\{1,\frac1{24}\log\frac1{q_0}\}`$. There are c<sub>1</sub> ∈ (0,1] and C<sub>1</sub> < ∞ such that for all e ∈ 𝖨, all unit vectors v ∈ ℝ<sup>2</sup> and all intervals I with n points*

```math
ℙ\bigl(\|A_I(e)v\|\le e^{g_1n}\bigr)\le C_1e^{-c_1n},\qquadℙ\bigl(\|A_I(e)^{T}v\|\le e^{g_1n}\bigr)\le C_1e^{-c_1n}.
```

*(c) Assume (S<sub>c</sub>). There is c<sub>4</sub> ∈ (0,1] such that, with a possibly larger C<sub>1</sub>, for all e ∈ 𝖨, all unit vectors η, v ∈ ℝ<sup>2</sup>, all intervals I with n points and all δ ∈ [M<sub>0</sub><sup>−n</sup>,1]*

```math
ℙ\bigl(|\langle\eta,A_I(e)v\rangle|\le\delta\,\|A_I(e)v\|\bigr)\le C_1\delta^{c_4},\qquadℙ\bigl(|\langle\eta,A_I(e)^{T}v\rangle|\le\delta\,\|A_I(e)^{T}v\|\bigr)\le C_1\delta^{c_4}.
```

The rate g<sub>1</sub> depends on ϱ only through q<sub>0</sub>; the proof gives constants c<sub>1</sub>, c<sub>4</sub>, C<sub>1</sub> that depend on ϱ also in other ways. This is used in Section 6. (Similar statements are known, see Section 9.)

*Proof of (a).* For G ∈ SL<sub>2</sub>(ℝ) and f ∈ L<sup>2</sup>(S<sup>1</sup>) put

```math
(\pi(G)f)(v)=\|G^{-1}v\|^{-1}f\bigl(G^{-1}v/\|G^{-1}v\|\bigr)\qquad(v\in S^1).
```

One checks that π(GG′) = π(G)π(G′). The map v ↦ G<sup>−1</sup>v/‖G<sup>−1</sup>v‖ of S<sup>1</sup> has the derivative ‖G<sup>−1</sup>v‖<sup>−2</sup> with respect to the angle. So π(G) is unitary, and s ↦ π(U<sub>s</sub>)f is continuous for every f ∈ L<sup>2</sup>(S<sup>1</sup>) (this is clear for continuous f, and these are dense), so the averages below are well defined. More precisely

```math
|\pi(G)f|^2d\theta\ \text{ is the image of the measure }|f|^2d\theta\text{ under the map }v\mapsto Gv/\|Gv\|.\qquad(1.3)
```

Let 𝖰<sub>e</sub> = ∫π(A<sub>e</sub>(v)) dϱ(v) and 𝖬 = ∫π(U<sub>−v</sub>) dϱ(v). By (1.1), 𝖰<sub>e</sub> = π(U<sub>e</sub>) 𝖬 π(𝖩). The operators π(U<sub>s</sub>) commute with each other, hence with 𝖬. So for all e, e′ ∈ ℝ

```math
\|𝖰_e𝖰_{e'}\|=\|𝖬\pi(𝖩)\pi(U_{e'})𝖬\|=\|𝖬\pi(𝖩)𝖬\,\pi(U_{e'})\|=\|𝖬\pi(𝖩)𝖬\|=:q_0(\varrho)\le1 .\qquad(1.4)
```

*This norm does not depend on the energy.* We claim q<sub>0</sub> < 1. Suppose that q<sub>0</sub> = 1. Then there are f<sub>n</sub> with ‖f<sub>n</sub>‖ = 1 and ‖𝖬π(𝖩)𝖬f<sub>n</sub>‖ → 1. Let h<sub>n</sub> = π(𝖩)𝖬f<sub>n</sub>. Since ‖𝖬‖ ≤ 1, ‖𝖬f<sub>n</sub>‖ = ‖h<sub>n</sub>‖ → 1 and ‖𝖬h<sub>n</sub>‖ → 1. For f ∈ L<sup>2</sup>(S<sup>1</sup>)

```math
\iint\bigl\|\pi(U_{-v})f-\pi(U_{-v'})f\bigr\|^2d\varrho(v)d\varrho(v')=2\|f\|^2-2\|𝖬f\|^2 .\qquad(1.5)
```

For f = f<sub>n</sub> this tends to 0. So after passing to a subsequence the integrand tends to 0 for ϱ⊗ϱ-almost every (v,v′). As ϱ is not concentrated in one point, there is such a pair with σ := v−v′ ≠ 0, and then ‖π(U<sub>σ</sub>)f<sub>n</sub>−f<sub>n</sub>‖ → 0. Since π(U<sub>σ</sub>) commutes with 𝖬, also ‖π(U<sub>σ</sub>)𝖬f<sub>n</sub>−𝖬f<sub>n</sub>‖ → 0. Passing to a further subsequence we may assume that the measures |𝖬f<sub>n</sub>|<sup>2</sup>dθ converge weakly to a measure μ. It is a probability measure, and by (1.3) it is invariant under v ↦ U<sub>σ</sub> v/‖U<sub>σ</sub> v‖, because $`\bigl\||f|^2-|f'|^2\bigr\|_{L^1}\le\|f-f'\|(\|f\|+\|f'\|)`$. For every v ∈ S<sup>1</sup> the points U<sub>σ</sub><sup>k</sup> v/‖U<sub>σ</sub><sup>k</sup> v‖ converge to e<sub>1</sub> or to −e<sub>1</sub> as k → ∞, where e<sub>1</sub> = (1,0)<sup>T</sup>. By dominated convergence μ is carried by {e<sub>1</sub>,−e<sub>1</sub>}. Then by (1.3) the measures |h<sub>n</sub>|<sup>2</sup>dθ converge weakly to a measure carried by {±𝖩e<sub>1</sub>} = {±e<sub>2</sub>}. On the other hand, ‖h<sub>n</sub>‖ → 1 and ‖𝖬h<sub>n</sub>‖ → 1, so we can argue with h<sub>n</sub> as with f<sub>n</sub> before: by (1.5) there is σ′ ≠ 0 with ‖π(U<sub>σ′</sub>)h<sub>n</sub>−h<sub>n</sub>‖ → 0 for a subsequence, and the limit of |h<sub>n</sub>|<sup>2</sup>dθ is carried by {±e<sub>1</sub>}. This is a contradiction. So q<sub>0</sub> < 1.

By independence 𝔼 π(A<sub>I</sub>(e)) = 𝖰<sub>e</sub><sup>n</sup>, and ‖𝖰<sub>e</sub><sup>n</sup>‖ ≤ q<sub>0</sub><sup>⌊n/2⌋</sup>. The function 1 satisfies $`\langle1,\pi(G)1\rangle=\int\|G^{-1}v\|^{-1}d\theta\ge2\pi\|G\|^{-1}`$. So $`2\pi\,𝔼\|A_I(e)\|^{-1}\le\langle1,𝖰_e^n1\rangle\le2\pi q_0^{\lfloor n/2\rfloor}`$. In particular q<sub>0</sub> > 0.

*Proof of (b).* By (a) and Jensen's inequality $`𝔼\log\|A_I(e)\|\ge\lfloor\frac n2\rfloor\log\frac1{q_0}\ge L_0n`$ for n ≥ 2, with $`L_0=\frac13\log\frac1{q_0}>0`$.

*Step 1: stationary measures have no atoms.* Let e ∈ ℝ, and let μ be a probability measure on the projective line P<sup>1</sup> that is stationary for e, that is, μ is the average over v with respect to ϱ of its images under A<sub>e</sub>(v). Suppose that μ has atoms. Let m<sub>0</sub> be the largest mass of an atom, and 𝒵 the finite set of the atoms with mass m<sub>0</sub>. For z ∈ 𝒵 we have $`m_0=\int\mu(\{A_e(v)^{-1}z\})\,d\varrho(v)`$, so A<sub>e</sub>(v)<sup>−1</sup>z ∈ 𝒵 for ϱ-almost every v. Hence A<sub>e</sub>(v)<sup>−1</sup>𝒵 = 𝒵 for ϱ-almost every v, in particular for two different numbers v, v′. So 𝒵 is invariant under $`A_e(v)A_e(v')^{-1}=U_{v'-v}`$ and under $`A_e(v)^{-1}A_e(v')=𝖩^{-1}U_{v-v'}𝖩`$. For σ ≠ 0 the only nonempty finite subset of P<sup>1</sup> that is invariant under U<sub>σ</sub> is {[e<sub>1</sub>]}, and the only one that is invariant under 𝖩<sup>−1</sup>U<sub>σ</sub> 𝖩 is {[𝖩<sup>−1</sup>e<sub>1</sub>]} = {[e<sub>2</sub>]}. This is a contradiction.

*Step 2: growth for stationary measures.* Let μ be stationary for e, and $`\gamma_e(\mu)=\int\!\!\int\log\|A_e(v)w\|\,d\varrho(v)d\mu(w)`$, where w denotes also a unit vector on the line w. By stationarity $`\int𝔼\log\|A_{[1,n]}(e)w\|\,d\mu(w)=n\gamma_e(\mu)`$. Every G ∈ SL<sub>2</sub>(ℝ) has a unit vector w<sub>G</sub> with $`\|Gw\|\ge\|G\|\,|\sin\angle(w,w_G)|`$ for all unit vectors w, and ‖Gw‖ ≥ ‖G‖<sup>−1</sup>. By Step 1 and compactness there is δ ∈ (0,1) such that $`\mu\{w:|\sin\angle(w,w')|<\delta\}\le\frac18`$ for all w′. So $`\int\log\|Gw\|\,d\mu(w)\ge\frac78\log(\delta\|G\|)-\frac18\log\|G\|\ge\frac34\log\|G\|-\log\frac1\delta`$, if δ‖G‖ ≥ 1; otherwise the right-hand side is negative and the left-hand side is at least $`-\log\|G\|\ge-\log\frac1\delta`$, so the inequality $`\int\log\|Gw\|d\mu(w)\ge\frac34\log\|G\|-2\log\frac1\delta`$ holds in all cases. We take G = A<sub>[1,n]</sub>(e) and expectations, divide by n and let n → ∞: γ<sub>e</sub>(μ) ≥ ¾L<sub>0</sub>.

*Step 3: uniform growth.* There is n<sub>1</sub> ∈ ℕ with

```math
𝔼\log\|A_{[1,n_1]}(e)w\|\ge\tfrac12L_0n_1\qquad\text{for all }e\in𝖨\text{ and all unit vectors }w.\qquad(1.6)
```

Otherwise there are, for every n ∈ ℕ, e<sub>n</sub> ∈ 𝖨 and w<sub>n</sub> with $`𝔼\log\|A_{[1,n]}(e_n)w_n\|<\frac12L_0n`$. Let $`\mu_n=\frac1n\sum_{j=0}^{n-1}(\text{law of the line of }A_{[1,j]}(e_n)w_n)`$. Then $`\frac1n𝔼\log\|A_{[1,n]}(e_n)w_n\|=\int\!\!\int\log\|A_{e_n}(v)w\|\,d\varrho(v)d\mu_n(w)`$. The average over v of the images of μ<sub>n</sub> under A<sub>e<sub>n</sub></sub>(v) differs from μ<sub>n</sub> by a measure of total variation at most 2/n. For a subsequence e<sub>n</sub> → e ∈ 𝖨 and μ<sub>n</sub> → μ weakly. By continuity μ is stationary for e and γ<sub>e</sub>(μ) ≤ ½L<sub>0</sub>. This contradicts Step 2.

*Step 4: large deviations.* Let b<sub>1</sub> = n<sub>1</sub> log M<sub>0</sub>, a = ½L<sub>0</sub>n<sub>1</sub> and α = a/(2b<sub>1</sub><sup>2</sup>). For e ∈ 𝖨 and a unit vector w let ξ = log‖A<sub>[1,n<sub>1</sub>]</sub>(e)w‖. Then |ξ| ≤ b<sub>1</sub>, and 𝔼ξ ≥ a by (1.6), so a ≤ b<sub>1</sub> and α|ξ| ≤ 1. Since e<sup>−y</sup> ≤ 1−y+y<sup>2</sup> for |y| ≤ 1, $`𝔼e^{-\alpha\xi}\le1-\alpha a+\alpha^2b_1^2=1-\frac{\alpha a}2\le e^{-\alpha a/2}`$. By independence, applied to consecutive blocks of n<sub>1</sub> sites, $`𝔼\|A_{[1,kn_1]}(e)w\|^{-\alpha}\le e^{-\alpha ak/2}=e^{-\alpha L_0kn_1/4}`$ for k ∈ ℕ<sub>0</sub>. If n = kn<sub>1</sub>+r, 0 ≤ r < n<sub>1</sub>, then $`\|A_{[1,n]}(e)w\|\ge M_0^{-n_1}\|A_{[1,kn_1]}(e)w\|`$. So $`𝔼\|A_{[1,n]}(e)w\|^{-\alpha}\le C_1e^{-\alpha L_0n/4}`$ with $`C_1=M_0^{\alpha n_1}e^{\alpha L_0n_1/4}`$. By Chebyshev's inequality the probability of $`\|A_{[1,n]}(e)w\|\le e^{g_1n}`$ is at most $`C_1e^{\alpha g_1n-\alpha L_0n/4}\le C_1e^{-\alpha L_0n/8}`$, because g<sub>1</sub> ≤ ⅛L<sub>0</sub>. This is the first estimate in (b), with c<sub>1</sub> = min{1,⅛αL<sub>0</sub>}. For the second one note that A<sub>e</sub>(v)<sup>T</sup> = 𝖯A<sub>e</sub>(v)𝖯 with 𝖯 = diag(1,−1). So $`A_{[x,y]}(e)^T=𝖯A_e(V_x)\cdots A_e(V_y)𝖯`$, and this has the same distribution as 𝖯A<sub>[x,y]</sub>(e)𝖯.

*Proof of (c).* By the last remark it is enough to prove the first estimate. Let $`\ell=\lfloor\log\frac1{2\delta}/\log M_0\rfloor`$. If ℓ < 1/g<sub>1</sub>, the estimate is trivial for large C<sub>1</sub>. Let ℓ ≥ 1/g<sub>1</sub>; then 1 ≤ ℓ ≤ n, δ ≤ ½ and δM<sub>0</sub><sup>ℓ</sup> ≤ ½. Let I″ consist of the last ℓ points of I, let G = A<sub>I″</sub>(e), and let w be the unit vector in the direction of A<sub>I∖I″</sub>(e)v. Then A<sub>I</sub>(e)v is a positive multiple of Gw, and G is independent of w. By (b), outside an event of probability at most 2C<sub>1</sub>e<sup>−c<sub>1</sub>ℓ</sup> we have ‖Gw‖ ≥ e<sup>g<sub>1</sub>ℓ</sup> and ‖G<sup>T</sup> η‖ ≥ e<sup>g<sub>1</sub>ℓ</sup>. Suppose that this is the case and that z = Gw/‖Gw‖ satisfies |⟨η,z⟩| ≤ δ. Then z = σ𝖩η+⟨η,z⟩η with |σ| ≥ √3/2. For G ∈ SL<sub>2</sub>(ℝ) we have G<sup>−1</sup> = 𝖩<sup>−1</sup>G<sup>T</sup> 𝖩, and 𝖩<sup>2</sup> = −1, so ‖G<sup>−1</sup>𝖩η‖ = ‖G<sup>T</sup> η‖. Therefore

```math
e^{-g_1\ell}\ge\|Gw\|^{-1}=\|G^{-1}z\|\ge\tfrac{\sqrt3}2\,\|G^T\eta\|-\delta M_0^\ell\ge\tfrac{\sqrt3}2\,e^{g_1\ell}-\tfrac12 .
```

This is impossible, because g<sub>1</sub>ℓ ≥ 1. So the probability in question is at most $`2C_1e^{-c_1\ell}\le2C_1e^{c_1}(2\delta)^{c_1/\log M_0}`$. □

## 2. Localization in finite intervals

Let Λ = [α,β] be an interval with n points, x ∈ Λ, ℓ ∈ ℕ, 2ℓ+1 ≤ n, and [a,b] = [x−ℓ,x+ℓ]∩Λ. We say that *the left side is cut* if x−ℓ < α (then a = α), and that *the right side is cut* if x+ℓ > β (then b = β). As 2ℓ+1 ≤ n, at most one side is cut. Let Ξ<sup>−</sup> be the unit matrix if the left side is not cut, and Ξ<sup>−</sup> = e<sub>1</sub> (a column) if it is cut; Ξ<sup>+</sup> is defined in the same way for the right side. |||·||| is the Hilbert–Schmidt norm of matrices with two rows. Fix

```math
g=\tfrac12g_1=\tfrac12\min\bigl\{1,\tfrac1{24}\log\tfrac1{q_0(\varrho)}\bigr\} .
```

**Definition.** Let e ∈ ℝ, τ > 0. The *box* (x,ℓ) is *(e,τ)-regular* in Λ if

```math
|\!|\!|A_{[a,b]}(e)\,\Xi^-|\!|\!|\ge\tau e^{g\ell}\,|\!|\!|A_{[a,x-1]}(e)\,\Xi^-|\!|\!|\ \text{ if the right side is not cut, and}\qquad(2.1)
```

```math
|\!|\!|A_{[a,b]}(e)^T\,\Xi^+|\!|\!|\ge\tau e^{g\ell}\,|\!|\!|A_{[x+1,b]}(e)^T\,\Xi^+|\!|\!|\ \text{ if the left side is not cut.}\qquad(2.2)
```

This property depends only on e and on (V<sub>y</sub>)<sub>y∈[a,b]</sub>.

**Lemma 2.** *(a) Let H<sub>Λ</sub> ϕ = eϕ, and let (x,ℓ) be (e,τ)-regular. Then $`|\phi(x)|\le\frac4\tau e^{-g\ell}\max\{|\phi(y)|:y\in\Lambda,\ |y-x|\le\ell+1\}`$.*

*(b) There are C<sub>2</sub> < ∞, ℓ<sub>\*</sub> ∈ ℕ such that for ℓ ≥ ℓ<sub>\*</sub>, e ∈ 𝖨 and τ ≤ 16 the box (x,ℓ) is (e,τ)-regular with probability at least 1−C<sub>2</sub>e<sup>−c<sub>1</sub>ℓ</sup>.*

*(c) There is C<sub>3</sub> ≥ 4 such that the following is true for e, e′ ∈ 𝖨 with |e−e′| ≤ e<sup>−C<sub>3</sub>ℓ</sup>: if (x,ℓ) is (e,2τ)-regular, then it is (e′,τ)-regular.*

*(d) The set of all e ∈ 𝖨 for which (x,ℓ) is not (e,τ)-regular is a union of at most 8ℓ intervals.*

*Proof.* (a) Put ϕ(α−1) = ϕ(β+1) = 0. For an interval [a′,b′] let $`P_{[a',b']}=\det(e-H_{[a',b']})`$, P<sub>[a′,a′−1]</sub> = 1, P<sub>[a′,a′−2]</sub> = 0. By (1.2) and the recursion for these determinants

```math
A_{[a,b]}(e)=\begin{pmatrix}P_{[a,b]}&-P_{[a+1,b]}\\P_{[a,b-1]}&-P_{[a+1,b-1]}\end{pmatrix}\qquad(2.3)
```

for every nonempty interval [a,b]. For the empty interval the first column and the first row of (2.3) are still correct; this is all that is used below when a side is cut and x is an end point of Λ. If a′ ≤ x ≤ b′ and [a′,b′] ⊂ Λ, then

```math
\phi(x)\,P_{[a',b']}=\phi(a'-1)\,P_{[x+1,b']}+\phi(b'+1)\,P_{[a',x-1]} .\qquad(2.4)
```

Indeed, on [a′,b′] we have $`(e-H_{[a',b']})\phi=\phi(a'-1)\delta_{a'}+\phi(b'+1)\delta_{b'}`$, and for y ≤ y′ in [a′,b′] the matrix element of (e−H<sub>[a′,b′]</sub>)<sup>−1</sup> is $`P_{[a',y-1]}P_{[y'+1,b']}/P_{[a',b']}`$; this proves (2.4) if P<sub>[a′,b′]</sub> ≠ 0, and in general by continuity in e (for fixed ϕ(a′−1), ϕ(a′), define ϕ on [a′−1,b′+1] by the equation).

Let 𝗆 be the maximum of |ϕ(y)| over all y ∈ Λ with |y−x| ≤ ℓ+1. Suppose first that no side is cut. Then [a,x−1] and [x+1,b] have ℓ ≥ 1 points, so a′ ≤ x ≤ b′ for a′ ∈ {a,a+1}, b′ ∈ {b,b−1}, and |ϕ(a′−1)|, |ϕ(b′+1)| ≤ 𝗆. By (2.3) there are a′ ∈ {a,a+1}, b′ ∈ {b,b−1} with $`|P_{[a',b']}|\ge\frac12|\!|\!|A_{[a,b]}|\!|\!|`$. By (2.3) for the intervals [x+1,b] and [a,x−1], $`|P_{[x+1,b']}|\le|\!|\!|A_{[x+1,b]}|\!|\!|`$ and $`|P_{[a',x-1]}|\le|\!|\!|A_{[a,x-1]}|\!|\!|`$. So (2.4), (2.1) and (2.2) give $`|\phi(x)|\le2\cdot\frac2\tau e^{-g\ell}𝗆`$. If the left side is cut, take a′ = a = α, so that ϕ(a′−1) = 0, and b′ ∈ {b,b−1} with $`|P_{[a,b']}|\ge\frac1{\sqrt2}|\!|\!|A_{[a,b]}e_1|\!|\!|`$. Since $`|P_{[a,x-1]}|\le|\!|\!|A_{[a,x-1]}e_1|\!|\!|`$, (2.4) and (2.1) give $`|\phi(x)|\le\frac{\sqrt2}\tau e^{-g\ell}𝗆`$. If the right side is cut, argue in the same way with b′ = b = β and the first rows of A<sub>[a,b]</sub> and A<sub>[x+1,b]</sub>.

(b) Suppose that the right side is not cut. Then A<sub>[a,b]</sub> Ξ<sup>−</sup> = A<sub>[x,b]</sub> Z with Z = A<sub>[a,x−1]</sub> Ξ<sup>−</sup>, and Z is independent of A<sub>[x,b]</sub>. Let w be the column of Z with the larger norm, $`\|w\|\ge\frac1{\sqrt2}|\!|\!|Z|\!|\!|`$. The interval [x,b] has ℓ+1 points. By Lemma 1(b), outside an event of probability at most C<sub>1</sub>e<sup>−c<sub>1</sub>ℓ</sup>, $`|\!|\!|A_{[x,b]}Z|\!|\!|\ge\|A_{[x,b]}w\|\ge e^{g_1\ell}\frac1{\sqrt2}|\!|\!|Z|\!|\!|\ge16e^{g\ell}|\!|\!|Z|\!|\!|`$, if ℓ is so large that e<sup>g<sub>1</sub>ℓ/2</sup> ≥ 16√2. In the same way (2.2) follows from the second part of Lemma 1(b), since $`A_{[a,b]}^T\Xi^+=A_{[a,x]}^T\,A_{[x+1,b]}^T\Xi^+`$.

(c) Let I ⊂ [a,b] be one of the intervals in (2.1), (2.2). It has at most 2ℓ+1 points. So $`|\!|\!|A_I(e)-A_I(e')|\!|\!|\le\sqrt2\,(2\ell+1)M_0^{2\ell}|e-e'|`$, and for each column w ≠ 0 we have $`\|A_I(e)w\|\ge M_0^{-2\ell-1}\|w\|`$; the same is true for the transposed matrices. So if C<sub>3</sub> is large enough and |e−e′| ≤ e<sup>−C<sub>3</sub>ℓ</sup>, the four norms in (2.1), (2.2) change at most by the factor 1±¼, when e is replaced by e′. Since 2·¾ ≥ 5/4, (c) follows.

(d) The squares of the norms are polynomials in e of degree at most 2(2ℓ+1). So for each of the conditions (2.1), (2.2) the set where it fails is given by P(e) < 0 with a polynomial P of degree at most 4ℓ+2. This set is a union of at most 2ℓ+2 open intervals. Altogether there are at most 4ℓ+4 ≤ 8ℓ intervals. □

**Lemma 3 (two disjoint boxes).** *There are 𝗄 ∈ ℕ, c<sub>2</sub> ∈ (0,1] and C<sub>4</sub> < ∞ with the following property. Let ℓ ≥ ℓ<sub>\*</sub>, 2𝗄ℓ+1 ≤ n, and let x, x′ ∈ Λ with |x−x′| ≥ (𝗄+2)ℓ. The probability that there is e ∈ 𝖨 for which (x′,𝗄ℓ) is not (e,8)-regular and (x,ℓ) is not (e,4)-regular is at most C<sub>4</sub>e<sup>−c<sub>2</sub>ℓ</sup>.*

*Proof.* Let 𝗄 ≥ 2C<sub>3</sub>/c<sub>1</sub>. The boxes [x−ℓ,x+ℓ] and [x′−𝗄ℓ,x′+𝗄ℓ] are disjoint, so the potentials in them are independent. Let 𝒮′ be the set of the e ∈ 𝖨 for which (x′,𝗄ℓ) is not (e,8)-regular. By Lemma 2(b) and Fubini's theorem $`𝔼|𝒮'|\le|𝖨|\,C_2e^{-c_1𝗄\ell}`$. So $`ℙ(|𝒮'|>e^{-C_3\ell})\le|𝖨|\,C_2e^{-c_1𝗄\ell+C_3\ell}\le|𝖨|\,C_2e^{-C_3\ell}`$. If |𝒮′| ≤ e<sup>−C<sub>3</sub>ℓ</sup>, let e<sub>1</sub>, e<sub>2</sub>, … be the midpoints of the connected components of 𝒮′. By Lemma 2(d) there are at most 8𝗄ℓ of them, and every component has length at most e<sup>−C<sub>3</sub>ℓ</sup>. If e ∈ 𝒮′ and (x,ℓ) is not (e,4)-regular, then by Lemma 2(c) (x,ℓ) is not (e<sub>h</sub>,8)-regular for the midpoint e<sub>h</sub> of the component that contains e. We fix the potential in the second box. Then the numbers e<sub>h</sub> are fixed, and the potential in the first box still has its original distribution. So by Lemma 2(b) the conditional probability of this is at most 8𝗄ℓ C<sub>2</sub>e<sup>−c<sub>1</sub>ℓ</sup>. So the lemma holds with $`c_2=\min\{\frac{c_1}2,C_3,1\}`$. □

**Proof of Proposition A.** Let g be the number fixed above, r<sub>0</sub> = 2𝗄+2, and c = c<sub>2</sub>. *(a)* If ℓ < ℓ<sub>\*</sub>, the assertion is trivial for C ≥ e<sup>cℓ<sub>\*</sub></sup>. If n ≤ r<sub>0</sub>ℓ, there is no x with |x−x<sub>i</sub>| ≥ r<sub>0</sub>ℓ. So let ℓ ≥ ℓ<sub>\*</sub> and n > r<sub>0</sub>ℓ ≥ 2𝗄ℓ+1. By Lemma 3, with probability at least 1−C<sub>4</sub>n<sup>2</sup>e<sup>−c<sub>2</sub>ℓ</sup> the event in Lemma 3 does not occur for any pair x, x′ ∈ Λ with |x−x′| ≥ r<sub>0</sub>ℓ. Let this be the case, and let φ<sub>i</sub> be an eigenvector, E<sub>i</sub> ∈ 𝖨 its eigenvalue, x′ = x<sub>i</sub>. If (x<sub>i</sub>,𝗄ℓ) were (E<sub>i</sub>,8)-regular, Lemma 2(a) would give $`|\varphi_i(x_i)|\le\frac12\max|\varphi_i|=\frac12|\varphi_i(x_i)|`$, a contradiction. So

```math
\text{for every }x\in\Lambda\text{ with }|x-x_i|\ge r_0\ell\text{ the box }(x,\ell)\text{ is }(E_i,4)\text{-regular,}\qquad(2.5)
```

and by Lemma 2(a) $`|\varphi_i(x)|\le e^{-g\ell}\max|\varphi_i|\le e^{-g\ell}`$.

*(b)* Let $`\ell=\lceil\sqrt n\rceil`$. We may assume that n is large. We have just shown that (2.5) holds for all i with probability at least 1−C<sub>4</sub>n<sup>2</sup>e<sup>−c<sub>2</sub>ℓ</sup>. Let this be the case, and let x ∈ Λ, |x−x<sub>i</sub>| ≥ 4r<sub>0</sub>ℓ. By Lemma 2(a)

```math
|\varphi_i(y)|\le e^{-g\ell}\max\{|\varphi_i(y')|:y'\in\Lambda,\ |y'-y|\le\ell+1\}\qquad\text{if }|y-x_i|\ge r_0\ell .
```

Starting at y = x we can use this k times one after the other, if $`|x-x_i|-(k-1)(\ell+1)\ge r_0\ell`$. For $`k=\bigl\lceil\frac{|x-x_i|-r_0\ell}{\ell+1}\bigr\rceil`$ this is satisfied. So $`|\varphi_i(x)|\le e^{-gk\ell}\le\exp\bigl(-g\frac\ell{\ell+1}(|x-x_i|-r_0\ell)\bigr)`$. As $`\frac\ell{\ell+1}\ge\frac23`$ for ℓ ≥ 2 and r<sub>0</sub>ℓ ≤ ¼|x−x<sub>i</sub>|, the right-hand side is at most $`e^{-\frac g2|x-x_i|}`$. This proves (b), if C<sub>A</sub> is large. □

**Corollary A.** *Let g<sub>2</sub> = g/(2r<sub>0</sub>). For every A ≥ 1 there is 𝖣<sub>A</sub> < ∞ such that for all N ≥ 2 and every interval Λ with at most N points, with probability at least 1−N<sup>−A</sup>,*

```math
|\varphi_i(x)|\le e^{-g_2|x-x_i|}\qquad\text{for all }i\text{ and all }x\in\Lambda\text{ with }|x-x_i|\ge𝖣_A\log N .
```

*Proof.* Let ℓ<sub>A</sub> be the smallest integer ℓ with $`\sum_{\ell'\ge\ell}CN^2e^{-c\ell'}\le N^{-A}`$, with C, c from Proposition A(a); ℓ<sub>A</sub> ≤ C(A) log N. With probability at least 1−N<sup>−A</sup> the event of Proposition A(a) occurs for all ℓ ≥ ℓ<sub>A</sub>. If |x−x<sub>i</sub>| ≥ r<sub>0</sub>ℓ<sub>A</sub>, let $`\ell=\lfloor|x-x_i|/r_0\rfloor\ge\max\{\ell_A,|x-x_i|/(2r_0)\}`$. □

**Lemma 4 (an estimate of Wegner type).** *There are c<sub>3</sub> ∈ (0,1], C<sub>5</sub> < ∞ such that for every interval Λ with n points, all e ∈ ℝ and all δ ∈ [e<sup>−n</sup>,1]*

```math
ℙ\bigl(\mathrm{dist}(e,\sigma(H_\Lambda))\le\delta\bigr)\le C_5\,n\,\delta^{c_3} .
```

*Proof.* If e ∉ 𝖨, the probability is zero, because σ(H<sub>Λ</sub>) ⊂ [−B−2,B+2]. Let e ∈ 𝖨, $`\ell=\lfloor C_3^{-1}\log\frac1\delta\rfloor`$. For ℓ < ℓ<sub>\*</sub> or n = 1 the assertion is trivial, if C<sub>5</sub> is large (for n = 1 we have δ ≥ e<sup>−1</sup>). Let ℓ ≥ ℓ<sub>\*</sub> ≥ 1 and n ≥ 2; then $`2\ell+1\le\frac{2n}{C_3}+1\le\frac n2+1\le n`$. Suppose that there is an eigenvalue E<sub>i</sub> with |E<sub>i</sub>−e| ≤ δ ≤ e<sup>−C<sub>3</sub>ℓ</sup>. As in the proof of Proposition A, (x<sub>i</sub>,ℓ) is not (E<sub>i</sub>,8)-regular. By Lemma 2(c) it is not (e,16)-regular. By Lemma 2(b) the probability that this happens for some point x<sub>i</sub> ∈ Λ is at most $`n\,C_2e^{-c_1\ell}\le n\,C_2e^{c_1}\delta^{c_1/C_3}`$. □

## 3. Level spacing: proof of Proposition B

The idea of the proof is that of Bourgain [B1, Section 5], who treats the Bernoulli case. Let A ≥ 1, let N be large, and let Λ = [α,β] have at most N points. The constants in this proof depend on A, ϱ; if the assertion is true for some number a<sub>1</sub>, it is true for every larger one, with the same N<sub>0</sub>. With probability at least 1−N<sup>−A−1</sup> the eigenvectors decay as in Corollary A (with A+1 in place of A). We assume this, and we assume that there are two eigenvalues E ≠ E′ of H<sub>Λ</sub> with |E−E′| ≤ δ := N<sup>−a<sub>1</sub></sup>. Let φ, φ′ be the normalised eigenvectors and y, y′ their centres. All functions on Λ are extended by 0 to α−1 and β+1. Let a′ ≥ 1 be a constant with a′c<sub>3</sub> ≥ A+4 (Lemma 4), and let C<sub>6</sub> be a constant with C<sub>6</sub> ≥ 4a′, C<sub>6</sub> ≥ 4𝖣<sub>A+1</sub> and g<sub>2</sub>C<sub>6</sub> ≥ 4(a′+1).

*Case 1: |y−y′| > C<sub>6</sub> log N.* Let $`w=\lfloor\frac{C_6}3\log N\rfloor`$, Q = [y−w,y+w]∩Λ, Q′ = [y′−w,y′+w]∩Λ. These intervals are disjoint. The vector (H<sub>Q</sub>−E)φ|<sub>Q</sub> has at most two nonzero components, at end points of Q; their absolute values are $`|\varphi(y\pm(w+1))|\le e^{-g_2w}`$ by Corollary A, because $`w+1>\frac{C_6}3\log N\ge𝖣_{A+1}\log N`$. Moreover ‖φ|<sub>Q</sub>‖≥ ½ (outside of Q we have $`|\varphi|\le e^{-g_2(w+1)}\le N^{-g_2C_6/3}\le N^{-8/3}`$ by Corollary A, at not more than N points). So $`\mathrm{dist}(E,\sigma(H_Q))\le4e^{-g_2w}`$, and in the same way $`\mathrm{dist}(E',\sigma(H_{Q'}))\le4e^{-g_2w}`$. For large N and a<sub>1</sub> ≥ a′ it follows that some eigenvalue of H<sub>Q</sub> has distance at most $`\delta+8e^{-g_2w}\le2N^{-a'}`$ from σ(H<sub>Q′</sub>). Now H<sub>Q</sub> and H<sub>Q′</sub> are independent, H<sub>Q</sub> has at most |Q| eigenvalues, and Q′ is cut at most on one side, so $`|Q'|\ge w+1\ge\frac{C_6}3\log N\ge a'\log N`$. By Lemma 4 with 2N<sup>−a′</sup> ≥ e<sup>−|Q′|</sup> in place of δ, for given y, y′ this has a probability at most $`|Q|\,C_5|Q'|\,(2N^{-a'})^{c_3}\le C(\log N)^2N^{-A-4}`$. Summing over y, y′ ∈ Λ we see that Case 1 has a probability at most N<sup>−A−1</sup>, for large N.

*Case 2: |y−y′| ≤ C<sub>6</sub> log N.* We show that this is impossible if a<sub>1</sub> and N are large. As max|φ| = |φ(y)| ≥ N<sup>−1/2</sup>, the number ς = φ′(y)/φ(y) satisfies |ς| ≤ N<sup>1/2</sup>. Let h = φ′−ςφ. Then h(y) = 0, and ‖h‖<sup>2</sup> = 1+ς<sup>2</sup> ≥ 1, because φ⊥φ′. Let $`𝒲(z)=\varphi(z+1)\varphi'(z)-\varphi(z)\varphi'(z+1)`$ for α−1 ≤ z ≤ β. Then 𝒲(α−1) = 0, and the eigenvalue equations give $`𝒲(z)-𝒲(z-1)=(E-E')\varphi(z)\varphi'(z)`$. So |𝒲(z)| ≤ δ for all z. Since h(y) = 0, 𝒲(y) = −φ(y)h(y+1), so |h(y+1)| ≤ N<sup>1/2</sup> δ. The function h satisfies

```math
h(z+1)+h(z-1)+V_zh(z)=E'h(z)+\varsigma(E'-E)\varphi(z)\qquad(z\in\Lambda),\qquad(3.1)
```

and |ς(E′−E)φ(z)| ≤ N<sup>1/2</sup> δ. For z = y this gives |h(y−1)| ≤ 2N<sup>1/2</sup> δ. Iterating (3.1) with the matrices A<sub>E′</sub>(V<sub>z</sub>) and their inverses we obtain $`|h(z)|\le2(d+1)M_0^dN^{1/2}\delta`$ for |z−y| ≤ d+1, d ∈ ℕ<sub>0</sub>. Let C<sub>7</sub> be so large that g<sub>2</sub>(C<sub>7</sub>−C<sub>6</sub>) ≥ 3 and C<sub>7</sub>−C<sub>6</sub> ≥ 𝖣<sub>A+1</sub>, and d = ⌈C<sub>7</sub> log N⌉. If |z−y| > d, then |φ(z)|, |φ′(z)| ≤ N<sup>−3</sup> by Corollary A, and |h(z)| ≤ (1+N<sup>1/2</sup>)N<sup>−3</sup>. So

```math
\|h\|^2\le N\bigl(2N^{-5/2}\bigr)^2+N\bigl(2(d+1)M_0^dN^{1/2}\delta\bigr)^2 .
```

Since $`M_0^d\le M_0N^{C_7\log M_0}`$, the right-hand side is smaller than 1 for large N, if a<sub>1</sub> ≥ C<sub>7</sub> log M<sub>0</sub> + 2. This contradicts ‖h‖ ≥ 1. □

## 4. How an eigenvalue changes when the interval grows

Let Λ = [α,β], α ≤ z < β, Λ′ = [α,z], Λ″ = [z+1,β]. Let λ<sub>0</sub> be an eigenvalue of H<sub>Λ′</sub> with real normalised eigenvector ψ, extended by 0 to Λ. For the other eigenvalues λ′ of H<sub>Λ′</sub> let ψ<sub>λ′</sub> be the normalised eigenvectors, and put

```math
𝔤=\sum_{\lambda'\in\sigma(H_{\Lambda'}),\,\lambda'\ne\lambda_0}\frac{\psi_{\lambda'}(z)^2}{\lambda'-\lambda_0},\qquad\binom{u^+}{u^0}=A_{\Lambda''}(\lambda_0)^{-1}\binom01 .\qquad(4.1)
```

So u<sup>+</sup> = ϕ(z+1), u<sup>0</sup> = ϕ(z) for the solution ϕ of $`\phi(y+1)+\phi(y-1)+V_y\phi(y)=\lambda_0\phi(y)`$, y ∈ Λ″, with ϕ(β+1) = 0, ϕ(β) = 1.

**Lemma 5.** *Let 0 < γ ≤ 1. Suppose that different eigenvalues of H<sub>Λ</sub> have distance at least γ, and that |ψ(z)| ≤ γ/8. Then:*

*(a) H<sub>Λ</sub> has exactly one eigenvalue E with |E−λ<sub>0</sub>| ≤ γ/4, and $`|E-\lambda_0|\le\frac2\gamma\psi(z)^2`$.*

*(b) u<sup>0</sup>+𝔤u<sup>+</sup> ≠ 0, and with 𝔪 = u<sup>+</sup> / (u<sup>0</sup>+𝔤u<sup>+</sup>)*

```math
\bigl|E-\lambda_0-\psi(z)^2\,𝔪\bigr|\le\frac8{\gamma^3}\,\psi(z)^4 .
```

*(c) The normalised eigenvector φ of H<sub>Λ</sub> for E satisfies $`|\varphi(z)|\le\frac3\gamma|\psi(z)|`$.*

*Proof.* Let ℋ<sup>⊥</sup> be the orthogonal complement of ψ in ℓ<sup>2</sup>(Λ), P<sup>⊥</sup> the projection onto it, and H<sup>⊥</sup> = P<sup>⊥</sup> H<sub>Λ</sub>|<sub>ℋ<sup>⊥</sup></sub>. Since H<sub>Λ′</sub> ψ = λ<sub>0</sub>ψ, we have H<sub>Λ</sub> ψ = λ<sub>0</sub>ψ+ψ(z)δ<sub>z+1</sub>. So, in the decomposition ℓ<sup>2</sup>(Λ) = ℝψ⊕ℋ<sup>⊥</sup>, H<sub>Λ</sub> is the sum of H<sup>0</sup> = λ<sub>0</sub>⊕H<sup>⊥</sup> and of the operator $`\psi(z)\bigl(\langle\delta_{z+1},\cdot\rangle\psi+\langle\psi,\cdot\rangle\delta_{z+1}\bigr)`$, whose norm is |ψ(z)|. If the eigenvalues are ordered and counted with multiplicity, the k-th eigenvalues of H<sub>Λ</sub> and H<sup>0</sup> differ by at most |ψ(z)| ≤ γ/8. So consecutive eigenvalues of H<sup>0</sup> have distance at least ¾γ, and

```math
\mathrm{dist}(\lambda_0,\sigma(H^\perp))\ge\tfrac34\gamma .
```

Moreover H<sub>Λ</sub> has an eigenvalue E with |E−λ<sub>0</sub>| ≤ γ/8. There is no other one with distance at most γ/4 from λ<sub>0</sub>, because of the gaps. We have dist(E,σ(H<sup>⊥</sup>)) ≥ γ/2.

Let φ = θψ+φ<sup>⊥</sup>, φ<sup>⊥</sup> ∈ ℋ<sup>⊥</sup>, be the eigenvector for E. The equation H<sub>Λ</sub> φ = Eφ means

```math
\theta(E-\lambda_0)=\psi(z)\,\varphi^\perp(z+1),\qquad(H^\perp-E)\varphi^\perp=-\theta\,\psi(z)\,\delta_{z+1}.
```

So θ ≠ 0, $`\varphi^\perp=-\theta\psi(z)(H^\perp-E)^{-1}\delta_{z+1}`$, and

```math
E-\lambda_0=\psi(z)^2\,𝔪(E),\qquad𝔪(\zeta):=-\bigl\langle\delta_{z+1},(H^\perp-\zeta)^{-1}\delta_{z+1}\bigr\rangle .\qquad(4.2)
```

As |𝔪(E)| ≤ 2/γ, (a) follows. By the resolvent identity $`|𝔪(E)-𝔪(\lambda_0)|\le|E-\lambda_0|(\frac2\gamma)^2\le(\frac2\gamma)^3\psi(z)^2`$. Moreover $`\|\varphi^\perp\|\le\frac2\gamma|\psi(z)|`$ and |θ| ≤ 1 give |φ(z)| ≤ (1+2/γ)|ψ(z)|, which is (c).

It remains to show that u<sup>0</sup>+𝔤u<sup>+</sup> ≠ 0 and 𝔪(λ<sub>0</sub>) = u<sup>+</sup> / (u<sup>0</sup>+𝔤u<sup>+</sup>). Let f ∈ ℋ<sup>⊥</sup>, and let f′ ∈ ℓ<sup>2</sup>(Λ′), f″ ∈ ℓ<sup>2</sup>(Λ″) be its parts. Then f′⊥ψ, and (H<sup>⊥</sup>−λ<sub>0</sub>)f = σ δ<sub>z+1</sub> is equivalent to

```math
(H_{\Lambda'}-\lambda_0)f'+f(z+1)\,P^\perp\delta_z=0,\qquad(H_{\Lambda''}-\lambda_0)f''+f(z)\,\delta_{z+1}=\sigma\delta_{z+1}.
```

On the complement of ψ in ℓ<sup>2</sup>(Λ′) the operator H<sub>Λ′</sub>−λ<sub>0</sub> is invertible, and $`\langle P^\perp\delta_z,(H_{\Lambda'}-\lambda_0)^{-1}P^\perp\delta_z\rangle=𝔤`$. So the first equation determines f′, and it gives f(z) = −𝔤 f(z+1). The second equation then says that f″ is a multiple of the solution ϕ described after (4.1), f″ = ρ ϕ|<sub>Λ″</sub>, and since $`(H_{\Lambda''}-\lambda_0)\phi|_{\Lambda''}=-\phi(z)\delta_{z+1}`$, that −ρ (u<sup>0</sup>+𝔤u<sup>+</sup>) = σ. If u<sup>0</sup>+𝔤u<sup>+</sup> were 0, there would be a solution f ≠ 0 with σ = 0 (take ρ = 1), but λ<sub>0</sub> ∉ σ(H<sup>⊥</sup>). So for σ = 1 we get ρ = −1/(u<sup>0</sup>+𝔤u<sup>+</sup>) and $`𝔪(\lambda_0)=-f(z+1)=-\rho u^+=u^+/(u^0+𝔤u^+)`$. □

## 5. Small denominators: proof of Proposition C

### 5.1 Two energies

For w = (w<sub>1</sub>,…,w<sub>n</sub>) ∈ ℝ<sup>n</sup> let $`A_e(w)=A_e(w_n)\cdots A_e(w_1)`$. Let 𝒫 be the space of the real polynomials f(ζ,ζ′), ζ, ζ′ ∈ ℝ<sup>2</sup>, that are homogeneous of degree 2 in ζ and homogeneous of degree 2 in ζ′; dim 𝒫 = 9. Let ‖f‖ be the maximum of |f(ζ,ζ′)| over all unit vectors ζ, ζ′.

**Lemma 6 (two energies).** *Assume (S<sub>c</sub>). There are h ∈ ℕ, p<sub>2</sub>, c<sub>5</sub> ∈ (0,1] and C<sub>8</sub> < ∞, which depend only on ϱ, with the following property. Let 0 < γ ≤ 1, λ, λ′ ∈ 𝖨 with |λ−λ′| ≥ γ, let ξ, ξ′ ∈ ℝ<sup>2</sup> be unit vectors and f ∈ 𝒫. If w<sub>1</sub>, …, w<sub>h</sub> are independent with distribution ϱ, then*

```math
ℙ\Bigl(\bigl|f\bigl(A_\lambda(w)^T\xi,\,A_{\lambda'}(w)^T\xi'\bigr)\bigr|\ge c_5\,\gamma^{C_8}\,\|f\|\Bigr)\ge p_2 .
```

*Proof.* Let a ≠ b be two points of supp ϱ. In this proof C denotes constants that depend only on a, b, B. In Steps 1 to 3 we show that there are absolute constants h, ν<sub>2</sub> ∈ ℕ with

```math
\|f\|\le C\gamma^{-\nu_2}\max_{w\in\{a,b\}^h}\bigl|f\bigl(A_\lambda(w)^T\xi,\,A_{\lambda'}(w)^T\xi'\bigr)\bigr| .\qquad(5.1)
```

*Step 1: words and ordered products.* For 𝖦, 𝖦′ ∈ SL<sub>2</sub>(ℝ) let $`(𝖱(𝖦,𝖦')f)(\zeta,\zeta')=f(𝖦^T\zeta,𝖦'^T\zeta')`$. This is a representation of the group SL<sub>2</sub>(ℝ)×SL<sub>2</sub>(ℝ) on 𝒫. For v ∈ ℝ let 𝖱<sub>v</sub> = 𝖱(A<sub>λ</sub>(v),A<sub>λ′</sub>(v)). Then

```math
f\bigl(A_\lambda(w)^T\xi,\,A_{\lambda'}(w)^T\xi'\bigr)=\bigl(𝖱_{w_h}\cdots𝖱_{w_1}f\bigr)(\xi,\xi') .\qquad(5.2)
```

Let $`P_k=𝖱_b^{-k-1}\,𝖱_a\,𝖱_b^{k}`$ for k ∈ ℤ. For w ∈ {a,b}<sup>h</sup> let k<sub>1</sub> < … < k<sub>l</sub> be the numbers k ∈ {0,…,h−1} with w<sub>k+1</sub> = a. If we insert the factors 𝖱<sub>b</sub><sup>k</sup> 𝖱<sub>b</sub><sup>−k</sup> in the product 𝖱<sub>w<sub>h</sub></sub> ⋯𝖱<sub>w<sub>1</sub></sub>, we get

```math
𝖱_b^{-h}\,𝖱_{w_h}\cdots𝖱_{w_1}=P_{k_l}\cdots P_{k_1} .\qquad(5.3)
```

We call such products P<sub>k<sub>l</sub></sub> ⋯P<sub>k<sub>1</sub></sub> with 0 ≤ k<sub>1</sub> < … < k<sub>l</sub> < h *ordered*. We have P<sub>k+1</sub> = 𝖱<sub>b</sub><sup>−1</sup>P<sub>k</sub> 𝖱<sub>b</sub>. The linear map X ↦ 𝖱<sub>b</sub><sup>−1</sup>X𝖱<sub>b</sub> of the 81-dimensional space End(𝒫) has determinant 1 and norm at most C. So by the theorem of Cayley and Hamilton P<sub>k</sub> is a linear combination of P<sub>k+1</sub>, …, P<sub>k+81</sub> with coefficients bounded by C, for every k ∈ ℤ. Using this repeatedly we see: *for integers k ≤ k′, P<sub>k</sub> is a linear combination of $`P_{k'},P_{k'+1},\dots,P_{k'+80}`$ with coefficients bounded by C<sup>k′−k+1</sup>.*

*Step 2: operators that act on one variable.* Let

```math
𝖤=\begin{pmatrix}0&1\\0&0\end{pmatrix},\quad𝖥=\begin{pmatrix}0&0\\1&0\end{pmatrix},\quad𝖧=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad[𝖤,𝖥]=𝖧,\ [𝖧,𝖤]=2𝖤,\ [𝖥,𝖧]=2𝖥 .
```

For $`X,X'\in{𝔰𝔩}_2=\mathrm{span}\{𝖤,𝖥,𝖧\}`$ let d𝖱(X,X′) be the derivative of 𝖱(e<sup>σX</sup>,e<sup>σX′</sup>) at σ = 0. This is a representation of the Lie algebra $`{𝔰𝔩}_2\oplus{𝔰𝔩}_2`$ on 𝒫, and

```math
𝖱(𝖦,𝖦')\,d𝖱(X,X')\,𝖱(𝖦,𝖦')^{-1}=d𝖱\bigl(𝖦X𝖦^{-1},𝖦'X'𝖦'^{-1}\bigr) .
```

By (1.1), $`A_\lambda(b)^{-1}A_\lambda(a)=𝖩^{-1}U_{b-a}𝖩=\exp((a-b)𝖥)`$, because 𝖩<sup>−1</sup>𝖤𝖩 = −𝖥. *This matrix does not depend on λ.* So $`P_0=𝖱_b^{-1}𝖱_a=\exp((a-b)\ell_0)`$ with ℓ<sub>0</sub> = d𝖱(𝖥,𝖥). The operator ℓ<sub>0</sub> is nilpotent, so (a−b)ℓ<sub>0</sub> = log P<sub>0</sub> is a polynomial in P<sub>0</sub> (the logarithm is a finite sum). For j = 1, 2 let ℓ<sub>j</sub> = 𝖱<sub>b</sub><sup>j</sup> ℓ<sub>0</sub> 𝖱<sub>b</sub><sup>−j</sup>; this is the same polynomial in P<sub>−j</sub>. Let y = λ−b, y′ = λ′−b, so A<sub>λ</sub>(b) = U<sub>y</sub> 𝖩. Since 𝖩𝖥𝖩<sup>−1</sup> = −𝖤, 𝖩𝖤𝖩<sup>−1</sup> = −𝖥, U<sub>y</sub> 𝖤U<sub>y</sub><sup>−1</sup> = 𝖤 and $`U_y𝖥U_y^{-1}=𝖥+y𝖧-y^2𝖤`$, we get

```math
\ell_1=-d𝖱(𝖤,𝖤),\qquad\ell_2=d𝖱\bigl(𝖥+y𝖧-y^2𝖤,\ 𝖥+y'𝖧-y'^2𝖤\bigr),\qquad\tfrac12[\ell_0-\ell_2,\ell_1]=d𝖱(y𝖤,y'𝖤) .
```

As y−y′ = λ−λ′, it follows that

```math
(\lambda-\lambda')\,d𝖱(𝖤,0)=\tfrac12[\ell_0-\ell_2,\ell_1]+y'\ell_1,\qquad(\lambda'-\lambda)\,d𝖱(0,𝖤)=\tfrac12[\ell_0-\ell_2,\ell_1]+y\,\ell_1 .
```

Moreover d𝖱(𝖧,0) = [d𝖱(𝖤,0),ℓ<sub>0</sub>] and $`d𝖱(𝖥,0)=\frac12[\ell_0,d𝖱(𝖧,0)]`$, and the same is true for the second variable. So the six operators d𝖱(X,0), d𝖱(0,X) with X ∈ {𝖤,𝖥,𝖧} are polynomials in the noncommuting variables P<sub>0</sub>, P<sub>−1</sub>, P<sub>−2</sub>. Their degrees are bounded by an absolute constant, and their coefficients by Cγ<sup>−1</sup>.

*Step 3: all operators.* The complexification of 𝒫 is the tensor product of two irreducible modules of $`{𝔰𝔩}_2(ℂ)`$, the quadratic forms in ζ and those in ζ′. So it is an irreducible module of $`{𝔰𝔩}_2(ℂ)\oplus{𝔰𝔩}_2(ℂ)`$, and by Burnside's theorem the products of the six operators of Step 2 span the space of all complex operators. Since the six operators are real, their products span the real space End(𝒫). They do not depend on λ, λ′, and ξ, ξ′ do not occur here. So we can choose once and for all 81 products of them that form a basis of End(𝒫). By Step 2 there are absolute constants ν<sub>1</sub>, ν<sub>2</sub> ∈ ℕ such that every X ∈ End(𝒫) is a linear combination of products P<sub>−j<sub>l</sub></sub> ⋯P<sub>−j<sub>1</sub></sub> with 0 ≤ l ≤ ν<sub>1</sub> and j<sub>1</sub>, …, j<sub>l</sub> ∈ {0,1,2}, with coefficients bounded by Cγ<sup>−ν<sub>2</sub></sup>‖X‖. By Step 1 the factor P<sub>−j<sub>i</sub></sub> is a linear combination of the P<sub>k</sub> with 81(i−1) ≤ k < 81i. After this substitution all products are ordered, with h = 81ν<sub>1</sub>. So by (5.3)

```math
X=\sum_{w\in\{a,b\}^h}c_w\,𝖱_b^{-h}\,𝖱_{w_h}\cdots𝖱_{w_1},\qquad\sum_w|c_w|\le C\gamma^{-\nu_2}\|X\| .\qquad(5.4)
```

Let f ≠ 0, and let $`g_0(\zeta,\zeta')=\langle\xi,\zeta\rangle^2\langle\xi',\zeta'\rangle^2`$, so g<sub>0</sub> ∈ 𝒫, ‖g<sub>0</sub>‖ = 1 and g<sub>0</sub>(ξ,ξ′) = 1. There is an operator X of rank one with Xf = ‖f‖ 𝖱<sub>b</sub><sup>−h</sup> g<sub>0</sub> and ‖X‖ = ‖𝖱<sub>b</sub><sup>−h</sup> g<sub>0</sub>‖ ≤ C. By (5.4) and (5.2)

```math
\|f\|=\bigl(𝖱_b^hXf\bigr)(\xi,\xi')=\sum_wc_w\,f\bigl(A_\lambda(w)^T\xi,\,A_{\lambda'}(w)^T\xi'\bigr),
```

and this proves (5.1).

*Step 4: the distribution ϱ.* The matrix A<sub>λ</sub>(v)<sup>T</sup> is an affine function of v. So $`Q(w)=f(A_\lambda(w)^T\xi,A_{\lambda'}(w)^T\xi')`$ is a polynomial in w<sub>1</sub>, …, w<sub>h</sub> of degree at most 4 in each variable. The restrictions of all polynomials in w<sub>1</sub>, …, w<sub>h</sub> of degree at most 4 in each variable to the compact set (supp ϱ)<sup>h</sup> form a finite-dimensional space of continuous functions, which depends only on ϱ and h, and on which ‖Q‖<sub>∞</sub> = max<sub>(supp ϱ)<sup>h</sup></sub> |Q| and ‖Q‖<sub>2</sub> = (𝔼 Q(w)<sup>2</sup>)<sup>1/2</sup> are norms. So there is C′ ≥ 1, which depends only on ϱ (and on the absolute constant h), with ‖Q‖<sub>∞</sub> ≤ C′‖Q‖<sub>2</sub>. For f ≠ 0 we have ‖Q‖<sub>∞</sub> > 0 by (5.1), and by the inequality of Paley and Zygmund

```math
ℙ\bigl(Q^2\ge\tfrac12𝔼\,Q^2\bigr)\ge\frac{(𝔼\,Q^2)^2}{4\,𝔼\,Q^4}\ge\frac{𝔼\,Q^2}{4\,\|Q\|_\infty^2}\ge\frac1{4C'^2}=:p_2 .
```

On this event $`|Q|\ge\|Q\|_2/\sqrt2\ge\|Q\|_\infty/(\sqrt2\,C')`$, and ‖Q‖<sub>∞</sub> is at least the maximum in (5.1), because {a,b}<sup>h</sup> ⊂ (supp ϱ)<sup>h</sup>. So the lemma holds with C<sub>8</sub> = ν<sub>2</sub> and c<sub>5</sub> = 1/(√2 C′C), where C ≥ 1 is the constant in (5.1). □

### 5.2 Products of diagonal matrices

The next lemma is about sums $`\sum_ib_i\prod_{k\in S}\vartheta_{ik}`$ with a random set S of indices. It does not contain the potential. Suppose that for every pair i ≠ j there are many k with ϑ<sub>ik</sub> ≠ ϑ<sub>jk</sub>. Then one can choose q−1 different indices k and eliminate all terms but one; so for b ≠ 0 the sum is different from 0 for at least the proportion 2<sup>−(q−1)</sup> of all S. The lemma gives the proportion $`\frac1{4q}`$, and a lower bound for the size of the sum.

**Lemma 7 (products of diagonal matrices).** *Let 1 ≤ q ≤ m, m ≥ 2, n<sub>0</sub> ≥ 1 be integers, 𝗅 ≥ 1, n = 3200 m<sup>4</sup> and r = nn<sub>0</sub>. Let ϑ<sub>ik</sub> ∈ [e<sup>−𝗅</sup>,e<sup>𝗅</sup>], 1 ≤ i ≤ q, 1 ≤ k ≤ r, be such that for every g ∈ {1,…,n} and all i ≠ j there is a number k in $`𝖪_g=\{(g-1)n_0+1,\dots,gn_0\}`$ with |ϑ<sub>ik</sub>−ϑ<sub>jk</sub>| ≥ e<sup>−𝗅</sup>. Let S be a random subset of {1,…,r}, all 2<sup>r</sup> subsets having the same probability. Then for every unit vector b ∈ ℝ<sup>q</sup>*

```math
ℙ\Bigl(\Bigl|\sum_ib_i\prod_{k\in S}\vartheta_{ik}\Bigr|\ge\tfrac12\,e^{-𝖫_0/2}\Bigr)\ \ge\ \frac1{4q},\qquad𝖫_0=160000\,m^5n_0\,𝗅 .\qquad(5.5)
```

*Idea of the proof.* Let Θ<sub>k</sub> = diag(ϑ<sub>1k</sub>,…,ϑ<sub>qk</sub>), and let 𝗏<sub>g</sub> be the product of all Θ<sub>k</sub> with k ∈ S∩(𝖪<sub>1</sub>∪…∪𝖪<sub>g</sub>), applied to the vector (1,…,1)<sup>T</sup>. We ask for the probability that 𝗏<sub>g</sub> lies in a given subspace W of dimension d < q. If W is spanned by coordinate vectors, it is 0. If not, then W′ = Θ<sub>k</sub><sup>−1</sup>W ≠ W for some k in the next group, and

```math
ℙ(𝗏_g\in W)+ℙ(𝗏_g\in W')\leℙ(𝗏_g\in W+W')+ℙ(𝗏_g\in W\cap W') ,
```

where the dimensions on the right-hand side are d+j and d−j with some j ≥ 1. So the largest probability for the dimension d is not larger than the probability that a random walk on {0,…,q}, which starts at d and is stopped at 0 and at q, has not reached 0 after g steps (this is a concave function of d, so j = 1 is the worst case). For large g this is about d/q ≤ 1−1/q. In the proof subspaces are replaced by ellipsoids, and the dimension by the function 𝖥 in (2).

*Proof.* If q = 1, the sum has absolute value at least e<sup>−r𝗅</sup>, and $`r𝗅=3200\,m^4n_0𝗅\le\frac12𝖫_0`$. Let q ≥ 2. As above let Θ<sub>k</sub> = diag(ϑ<sub>1k</sub>,…,ϑ<sub>qk</sub>), and for T ⊂ {1,…,r} let Θ<sub>T</sub> = ∏<sub>k∈T</sub> Θ<sub>k</sub>. So 𝗏<sub>g</sub> = Θ<sub>T</sub>(1,…,1)<sup>T</sup> with T = S∩(𝖪<sub>1</sub>∪…∪𝖪<sub>g</sub>), 0 ≤ g ≤ n, and the sum in (5.5) is ⟨b,𝗏<sub>n</sub>⟩. Let h<sub>g</sub> = 2gn<sub>0</sub>𝗅 and 𝖫<sub>1</sub> = 20000 m<sup>4</sup>n<sub>0</sub>𝗅. Then

```math
e^{-h_g}\le(𝗏_g)_i^2\le e^{h_g}\quad(1\le i\le q),\qquad𝖫_0=8m𝖫_1,\qquad h_g\le h_n=0.32\,𝖫_1 .
```

*(1) Ellipsoids.* (The letters 𝖤, 𝖥, 𝖦, 𝖧 have here another meaning than in the proof of Lemma 6.) Let 𝒬 be the set of all positive definite symmetric q×q matrices. In inequalities between matrices a number stands for this multiple of the unit matrix. For 𝖰 ∈ 𝒬 we write v ∈ 𝖰 if ⟨v,𝖰<sup>−1</sup>v⟩ ≤ 1. Let e<sup>s<sub>1</sub></sup>, …, e<sup>s<sub>q</sub></sup> be the eigenvalues of 𝖰, and for s ∈ ℝ

```math
𝖭_{𝖰}(s)=\#\{i:s_i\ge s\},\qquad𝗇_{𝖰}(s)=\sum_{i=1}^q\frac1{1+e^{s-s_i}}=\int_{-\infty}^\infty𝖭_{𝖰}(s+y)\,\frac{e^y}{(1+e^y)^2}\,dy .
```

These functions of s are non-increasing, have values in [0,q], and do not decrease if 𝖰 is replaced by a larger matrix. If 𝗀 is an invertible matrix with ‖𝗀‖<sup>2</sup> ≤ e<sup>c</sup>, c ≥ 0, then 𝗀𝖰𝗀<sup>T</sup> has the same eigenvalues as $`𝖰^{1/2}𝗀^T𝗀𝖰^{1/2}\le e^c𝖰`$, so $`𝗇_{𝗀𝖰𝗀^T}(s)\le𝗇_{𝖰}(s-c)`$. For 𝖰, 𝖰′ ∈ 𝒬 there are an invertible matrix 𝖶 with columns 𝗐<sub>1</sub>, …, 𝗐<sub>q</sub> and numbers τ<sub>i</sub>, τ<sub>i</sub>′ > 0 with 𝖰 = ∑<sub>i</sub> τ<sub>i</sub> 𝗐<sub>i</sub> 𝗐<sub>i</sub><sup>T</sup> and 𝖰′ = ∑<sub>i</sub> τ<sub>i</sub>′ 𝗐<sub>i</sub> 𝗐<sub>i</sub><sup>T</sup>. Let

```math
𝖰\vee𝖰'=\sum_i\max\{\tau_i,\tau_i'\}\,𝗐_i𝗐_i^T,\qquad𝖰\wedge𝖰'=\sum_i\min\{\tau_i,\tau_i'\}\,𝗐_i𝗐_i^T .
```

So 𝖰∧𝖰′ ≤ 𝖰, 𝖰′ ≤ 𝖰∨𝖰′. For all s ∈ ℝ and all v ∈ ℝ<sup>q</sup>

```math
\int_s^\infty\bigl(𝗇_{𝖰}+𝗇_{𝖰'}-𝗇_{𝖰\vee𝖰'}-𝗇_{𝖰\wedge𝖰'}\bigr)\ge0,\qquad1_{v\in𝖰}+1_{v\in𝖰'}\le1_{v\in𝖰\vee𝖰'}+1_{v\in2(𝖰\wedge𝖰')} .\qquad(5.6)
```

For the first inequality note that $`\int_s^\infty𝗇_{𝖰}=\sum_i\log(1+e^{s_i-s})=\log\det(1+e^{-s}𝖰)`$. The function $`𝖿(\tau)=\log\det(1+e^{-s}\sum_i\tau_i𝗐_i𝗐_i^T)`$ has for i ≠ j the derivatives $`\partial_i\partial_j𝖿=-e^{-2s}\langle𝗐_i,(1+e^{-s}\sum_l\tau_l𝗐_l𝗐_l^T)^{-1}𝗐_j\rangle^2\le0`$. Let I = {i: τ<sub>i</sub> > τ<sub>i</sub>′}. If the coordinates with i ∈ I grow from τ<sub>i</sub>′ to τ<sub>i</sub>, then 𝖿 grows by 𝖿(max{τ,τ′})−𝖿(τ′) if the other coordinates are τ′<sub>j</sub>, and by 𝖿(τ)−𝖿(min{τ,τ′}) if the other coordinates are τ<sub>j</sub> ≤ τ′<sub>j</sub>. Since ∂<sub>i</sub> 𝖿 does not increase with τ<sub>j</sub>, the first number is at most the second one, and this is the first inequality. In the second one, if v belongs to only one of 𝖰, 𝖰′, use 𝖰, 𝖰′ ≤ 𝖰∨𝖰′. If v belongs to both, then v ∈ 𝖰∨𝖰′, because 𝖰 ≤ 𝖰∨𝖰′. Let y = 𝖶<sup>−1</sup>v; then $`\langle v,(𝖰\wedge𝖰')^{-1}v\rangle=\sum_iy_i^2\max\{\frac1{\tau_i},\frac1{\tau_i'}\}\le\sum_iy_i^2(\frac1{\tau_i}+\frac1{\tau_i'})\le2`$.

*(2) The function 𝖥.* Let $`𝗉(y)=\frac{y(3q-y)}{2q^2}`$ for 0 ≤ y ≤ q, and

```math
𝖥(𝖰)=\int_{-𝖫_0}^\infty𝗉\bigl(𝗇_{𝖰}(s)\bigr)\,ds .
```

The function 𝗉 is increasing and concave, 𝗉(0) = 0, 𝗉(q) = 1, $`𝗉(q-1)\le1-\frac1{2q}`$, $`0<𝗉'\le\frac3{2q}`$ and 𝗉″ = −1/q<sup>2</sup>. If ‖𝗀‖<sup>2</sup> ≤ e<sup>c</sup>, c ≥ 0, then $`𝖥(𝗀𝖰𝗀^T)\le\int_{-𝖫_0}^\infty𝗉(𝗇_{𝖰}(s-c))\,ds\le𝖥(𝖰)+c`$. *If moreover 𝖰′ = 𝗀𝖰𝗀<sup>T</sup>, then*

```math
𝖥(𝖰)+𝖥(𝖰')\ \ge\ 𝖥(𝖰\vee𝖰')+𝖥(𝖰\wedge𝖰')+\frac1{2q^2}\int_{-𝖫_0}^\infty\bigl(𝗇_{𝖰\vee𝖰'}-𝗇_{𝖰}\bigr)^2ds-c .\qquad(5.7)
```

For the proof write 𝗇, 𝗇′, 𝗇<sub>∨</sub>, 𝗇<sub>∧</sub> for the four functions. Since 𝗉 is a polynomial of degree 2, $`𝗉(𝗇)-𝗉(𝗇_\vee)=-𝗉'(𝗇)(𝗇_\vee-𝗇)+\frac1{2q^2}(𝗇_\vee-𝗇)^2`$, and since 𝗉 is concave, $`𝗉(𝗇')-𝗉(𝗇_\wedge)\ge𝗉'(𝗇')(𝗇'-𝗇_\wedge)`$. The sum of the two right-hand sides is

```math
𝗉'(𝗇')\bigl(𝗇+𝗇'-𝗇_\vee-𝗇_\wedge\bigr)+\bigl(𝗉'(𝗇')-𝗉'(𝗇)\bigr)(𝗇_\vee-𝗇)+\frac1{2q^2}(𝗇_\vee-𝗇)^2 .
```

The function 𝗉′(𝗇′(s)) is positive and non-decreasing in s. So by (5.6) and an integration by parts the integral of the first term over [−𝖫<sub>0</sub>,∞) is at least 0. The second term is $`\frac1{q^2}(𝗇-𝗇')(𝗇_\vee-𝗇)\ge-\frac1q\max\{𝗇'-𝗇,0\}`$, and $`\int\max\{𝗇'-𝗇,0\}\,ds\le\int(𝗇(s-c)-𝗇(s))\,ds=cq`$. This proves (5.7).

*(3) One group.* For 0 ≤ g ≤ n let $`𝒬_g=\{𝖰\in𝒬:𝖰\ge e^{h_g-𝖫_0}\}`$ and

```math
\Psi_g(𝖰)=ℙ(𝗏_g\in𝖰)-\frac{𝖥(𝖰)}{𝖫_0},\qquad𝖺_g^*=\sup_{𝖰\in𝒬_g}\Psi_g(𝖰)\le1 .
```

Let 0 ≤ g < n and 𝖰 ∈ 𝒬<sub>g+1</sub>. For T ⊂ 𝖪<sub>g+1</sub> let 𝖰<sub>T</sub> = Θ<sub>T</sub><sup>−1</sup>𝖰 Θ<sub>T</sub><sup>−1</sup>. If T = S∩𝖪<sub>g+1</sub>, then 𝗏<sub>g+1</sub> = Θ<sub>T</sub> 𝗏<sub>g</sub>, and 𝗏<sub>g+1</sub> ∈ 𝖰 if and only if 𝗏<sub>g</sub> ∈ 𝖰<sub>T</sub>. Since $`\|\Theta_T^{\pm1}\|^2\le e^{2n_0𝗅}`$, we have 𝖰<sub>T</sub> ∈ 𝒬<sub>g</sub> and 𝖥(𝖰<sub>T</sub>) ≤ 𝖥(𝖰)+2n<sub>0</sub>𝗅. The random sets S∩𝖪<sub>g+1</sub> and S∩(𝖪<sub>1</sub>∪…∪𝖪<sub>g</sub>) are independent. So Ψ<sub>g+1</sub>(𝖰) is at most the mean value of Ψ<sub>g</sub>(𝖰<sub>T</sub>) over all T ⊂ 𝖪<sub>g+1</sub> plus 2n<sub>0</sub>𝗅/𝖫<sub>0</sub>.

Let k ∈ 𝖪<sub>g+1</sub>. We combine every T ⊂ 𝖪<sub>g+1</sub>∖{k} with T′ = T∪{k}. Then $`𝖰_{T'}=\Theta_k^{-1}𝖰_T\Theta_k^{-1}`$. By (5.6), by (5.7) with c = 2𝗅, and by 𝖥(2𝖰″) ≤ 𝖥(𝖰″) + log 2

```math
\Psi_g(𝖰_T)+\Psi_g(𝖰_{T'})\le\Psi_g(𝖰_T\vee𝖰_{T'})+\Psi_g\bigl(2(𝖰_T\wedge𝖰_{T'})\bigr)+\frac{2𝗅+\log2-𝖦_T}{𝖫_0},\qquad𝖦_T=\frac1{2q^2}\int_{-𝖫_0}^\infty\bigl(𝗇_{𝖰_T\vee𝖰_{T'}}-𝗇_{𝖰_T}\bigr)^2ds .
```

Both arguments of Ψ<sub>g</sub> on the right-hand side belong to 𝒬<sub>g</sub>; for the second one note that $`(𝖰_T\wedge𝖰_{T'})^{-1}\le𝖰_T^{-1}+𝖰_{T'}^{-1}\le2e^{𝖫_0-h_g}`$. Hence for every k ∈ 𝖪<sub>g+1</sub>

```math
\Psi_{g+1}(𝖰)\ \le\ 𝖺_g^*-\frac1{𝖫_0}\Bigl(\tfrac12\min_{T\subset𝖪_{g+1}\setminus\{k\}}𝖦_T-4n_0𝗅\Bigr) .\qquad(5.8)
```

*(4) A lower bound for 𝖦<sub>T</sub>.* Let $`\ell_T=\log\det(𝖰_T\vee𝖰_{T'})-\log\det𝖰_T`$. *Then $`𝖦_T\ge\frac1{50q^2}(\ell_T-4q^2)`$.* Indeed, the function $`𝖣(s)=𝖭_{𝖰_T\vee𝖰_{T'}}(s)-𝖭_{𝖰_T}(s)`$ has values in {0,1,…,q}, at most 2q jumps, and ∫𝖣 ds = ℓ<sub>T</sub>. It is 0 for s < −𝖫<sub>0</sub>, because 𝖰<sub>T</sub> ≥ e<sup>−𝖫<sub>0</sub></sup>. Between the first and the last jump there are at most 2q−1 intervals on which it is constant. Those with a length less than 2 contribute at most 4q<sup>2</sup> to the integral. If s belongs to one of the others, then this interval contains [s−1,s] or [s,s+1], so

```math
𝗇_{𝖰_T\vee𝖰_{T'}}(s)-𝗇_{𝖰_T}(s)=\int𝖣(s+y)\,\frac{e^y}{(1+e^y)^2}\,dy\ge𝖣(s)\int_0^1\frac{e^y}{(1+e^y)^2}\,dy\ge\frac{𝖣(s)}5 .
```

As 𝖣<sup>2</sup> ≥ 𝖣, the assertion follows.

*(5) Ellipsoids that are changed by a group.* For 𝖰 ∈ 𝒬 let $`𝖧(𝖰)=\max_i𝖰_{ii}(𝖰^{-1})_{ii}`$. *If 𝖰 ∈ 𝒬<sub>g+1</sub> and log 𝖧(𝖰) ≥ 𝖫<sub>1</sub>, then $`\Psi_{g+1}(𝖰)\le𝖺_g^*-\frac{𝖫_1}{400q^3𝖫_0}`$.* Let $`𝗌=\frac{𝖫_1}{2q}-𝗅-1\ (\ge𝗅)`$. We claim that there is k ∈ 𝖪<sub>g+1</sub> with $`\|𝖰^{-1/2}\Theta_k𝖰^{1/2}\|\ge e^{𝗌}`$. Let i be an index with 𝖧(𝖰) = 𝖰<sub>ii</sub>(𝖰<sup>−1</sup>)<sub>ii</sub>, and let 𝖤<sub>i</sub> be the orthogonal projection onto the i-th coordinate. For j ≠ i we choose k(j) ∈ 𝖪<sub>g+1</sub> with $`|\vartheta_{ik(j)}-\vartheta_{jk(j)}|\ge e^{-𝗅}`$. Then

```math
𝖤_i=\prod_{j\ne i}\frac{\Theta_{k(j)}-\vartheta_{jk(j)}}{\vartheta_{ik(j)}-\vartheta_{jk(j)}},\qquad\|𝖰^{-1/2}𝖤_i𝖰^{1/2}\|^2=(𝖰^{-1})_{ii}\,𝖰_{ii}=𝖧(𝖰) .
```

If the claim were false, each of the q−1 factors, conjugated with 𝖰<sup>1/2</sup>, would have a norm less than $`e^{𝗅}(e^{𝗌}+e^{𝗅})\le2e^{𝗌+𝗅}`$, and therefore $`\log𝖧(𝖰)<2(q-1)(𝗌+𝗅+1)<𝖫_1`$, a contradiction. We use (5.8) with this k. Let T ⊂ 𝖪<sub>g+1</sub>∖{k}, T′ = T∪{k}, and let $`𝖰_T=\sum_i\tau_i𝗐_i𝗐_i^T`$, $`𝖰_{T'}=\sum_i\tau'_i𝗐_i𝗐_i^T`$ as in (1), and ρ<sub>i</sub> = τ<sub>i</sub>′/τ<sub>i</sub>. Then ℓ<sub>T</sub> = ∑<sub>i</sub> max{log ρ<sub>i</sub>,0}, and the ρ<sub>i</sub> are the eigenvalues of 𝖰<sub>T</sub><sup>−1</sup>𝖰<sub>T′</sub>. As diagonal matrices commute,

```math
𝖰_T^{-1}𝖰_{T'}=\Theta_T\bigl(𝖰^{-1}\Theta_k^{-1}𝖰\,\Theta_k^{-1}\bigr)\Theta_T^{-1} .
```

So the ρ<sub>i</sub> do not depend on T; they are the eigenvalues of 𝖬𝖬<sup>T</sup> with $`𝖬=𝖰^{-1/2}\Theta_k^{-1}𝖰^{1/2}=(𝖰^{-1/2}\Theta_k𝖰^{1/2})^{-1}`$. Hence min<sub>i</sub> ρ<sub>i</sub> ≤ e<sup>−2𝗌</sup>, and $`\sum_i\log\rho_i=-2\sum_i\log\vartheta_{ik}\ge-2q𝗅`$. It follows that

```math
\ell_T=\sum_i\log\rho_i+\sum_i\max\{-\log\rho_i,0\}\ge2𝗌-2q𝗅\ge\frac{𝖫_1}q-4q𝗅 ,
```

and by (4) $`𝖦_T\ge\frac1{50q^2}\bigl(\frac{𝖫_1}q-8q^2𝗅\bigr)\ge\frac{𝖫_1}{100q^3}`$. Now the assertion follows from (5.8), because 𝖫<sub>1</sub> ≥ 1600 q<sup>3</sup>n<sub>0</sub>𝗅.

*(6) The other ellipsoids.* *If 𝖰 ∈ 𝒬<sub>g+1</sub> and log 𝖧(𝖰) < 𝖫<sub>1</sub>, then $`\Psi_{g+1}(𝖰)\le\frac1{𝖫_0}(𝖫_1+h_{g+1}+\log2q)`$.* If 𝖰<sub>ii</sub> < e<sup>−h<sub>g+1</sub></sup> for some i, then $`(𝗏_{g+1})_i^2\le𝖰_{ii}\langle𝗏_{g+1},𝖰^{-1}𝗏_{g+1}\rangle`$, by the inequality of Cauchy and Schwarz, and so 𝗏<sub>g+1</sub> ∉ 𝖰 for all S; hence Ψ<sub>g+1</sub>(𝖰) ≤ 0. Otherwise $`(𝖰^{-1})_{ii}\le𝖧(𝖰)/𝖰_{ii}\le e^{𝖫_1+h_{g+1}}`$ for all i. So $`\|𝖰^{-1}\|\le\mathrm{tr}\,𝖰^{-1}\le e^{-s_-}`$ with $`s_-=-(𝖫_1+h_{g+1}+\log q)>-𝖫_0`$, all eigenvalues of 𝖰 are at least e<sup>s<sub>−</sub></sup>, and $`𝗇_{𝖰}(s)\ge q(1+e^{s-s_-})^{-1}`$. As 𝗉 is concave with 𝗉(0) = 0, 𝗉(q) = 1,

```math
𝖥(𝖰)\ge\int_{-𝖫_0}^{s_-}\frac{ds}{1+e^{s-s_-}}\ge𝖫_0+s_--\log2 ,
```

and $`\Psi_{g+1}(𝖰)\le1-\frac{𝖥(𝖰)}{𝖫_0}\le\frac1{𝖫_0}(𝖫_1+h_{g+1}+\log2q)`$.

*(7) End of the proof.* By (5) and (6) $`𝖺^*_{g+1}\le\max\bigl\{𝖺^*_g-\frac{𝖫_1}{400q^3𝖫_0},\ \frac1{𝖫_0}(𝖫_1+h_{g+1}+\log2q)\bigr\}`$. Since 𝖺<sup>\*</sup><sub>0</sub> ≤ 1 and $`n\,\frac{𝖫_1}{400q^3𝖫_0}=\frac{3200\,m^4}{400\,q^3\cdot8m}\ge1`$, we get $`𝖺_n^*\le\frac1{𝖫_0}(𝖫_1+h_n+\log2q)`$. Let b be a unit vector and

```math
𝖰=e^{h_n-𝖫_0}\,bb^T+2q\,e^{h_n}(1-bb^T)\in𝒬_n .
```

If 𝗏<sub>n</sub> ∉ 𝖰, then $`1<e^{𝖫_0-h_n}\langle b,𝗏_n\rangle^2+\frac1{2q}e^{-h_n}\|𝗏_n\|^2\le e^{𝖫_0}\langle b,𝗏_n\rangle^2+\frac12`$, so $`|\langle b,𝗏_n\rangle|>\frac12e^{-𝖫_0/2}`$. We have $`𝗇_{𝖰}(s)=(1+e^{s+𝖫_0-h_n})^{-1}+(q-1)(1+e^{s-h_n-\log2q})^{-1}`$. For s ≤ h<sub>n</sub> + log 2q we use $`𝗉(q-1+y)\le𝗉(q-1)+\frac{3y}{2q}`$, and for larger s we use $`𝗉(y)\le\frac{3y}{2q}`$. This gives

```math
𝖥(𝖰)\le𝗉(q-1)\,(𝖫_0+h_n+\log2q)+\frac3{2q}\bigl[h_n+\log2+(q-1)\log2\bigr]\le\Bigl(1-\frac1{2q}\Bigr)𝖫_0+2h_n+\log2q+2 .
```

Therefore

```math
ℙ(𝗏_n\in𝖰)=\Psi_n(𝖰)+\frac{𝖥(𝖰)}{𝖫_0}\le1-\frac1{2q}+\frac{𝖫_1+3h_n+2\log2q+2}{𝖫_0}\le1-\frac1{2q}+\frac{2𝖫_1}{8m𝖫_1}\le1-\frac1{4q} .
```

This proves (5.5). □

### 5.3 Many energies

Let e<sub>1</sub> = (1,0)<sup>T</sup>, e<sub>2</sub> = (0,1)<sup>T</sup>.

**Lemma 8 (many energies).** *Assume (S<sub>c</sub>). There is c<sub>10</sub> ∈ (0,1], which depends only on ϱ, and for every 𝖺 ≥ 1 there is C<sub>11</sub> < ∞, which depends only on 𝖺, ϱ, with the following property. Let q, m, G be integers and N a real number with*

```math
1\le q\le m,\qquad m\ge2,\qquad N\ge C_{11}m^3,\qquad G\ge C_{11}m^{10}\log N .
```

*Let λ<sub>1</sub>, …, λ<sub>q</sub> ∈ 𝖨 with |λ<sub>i</sub>−λ<sub>j</sub>| ≥ N<sup>−𝖺</sup> for i ≠ j, let 𝔤<sub>1</sub>, …, 𝔤<sub>q</sub> ∈ [−N<sup>𝖺</sup>,N<sup>𝖺</sup>], ℒ ∈ ℝ, β<sub>1</sub>, …, β<sub>q</sub> ∈ ℝ and ω = max<sub>i</sub> |β<sub>i</sub>| > 0. Let w = (w<sub>1</sub>,…,w<sub>G</sub>) be independent with distribution ϱ, and*

```math
\binom{u_i^+}{u_i^0}=A_{\lambda_i}(w)^{-1}\binom01,\qquad X=ℒ+\sum_{i=1}^q\frac{\beta_i\,u_i^+}{u_i^0+𝔤_iu_i^+} ,
```

*where X = ∞ if one of the denominators is 0. Then $`\ ℙ\bigl(|X|\ge N^{-C_{11}m^{10}}\,\omega\bigr)\ge\frac{c_{10}}m`$.*

*Proof.* In this proof C denotes constants that depend only on ϱ, and C(𝖺) constants that depend only on 𝖺, ϱ. By choosing C<sub>11</sub> large we may assume that N and N/m<sup>3</sup> are as large as we want, depending on 𝖺 and ϱ.

*Parameters.* As ϱ is not concentrated in one point, there are d<sub>0</sub>, c<sub>0</sub> ∈ (0,1], which depend only on ϱ and are used only in this proof (they are not the numbers d<sub>0</sub> in (0.3) and c<sub>0</sub> in (0.6)), such that ℙ(|v−v′| ≥ d<sub>0</sub>) ≥ c<sub>0</sub> if v, v′ are independent with distribution ϱ. Let h, p<sub>2</sub>, c<sub>5</sub>, C<sub>8</sub> be as in Lemma 6, p<sub>3</sub> = c<sub>0</sub>p<sub>2</sub>, and

```math
𝖺_0=\frac2{c_4},\quad\delta_0=N^{-𝖺_0},\quad𝖺_0'=𝖺C_8+4𝖺_0+1,\quad\delta_1=N^{-𝖺_0'},\quad\Theta_*=\frac{M_0^2}{\delta_0^2},\quad𝗅=\max\Bigl\{1,\log\Theta_*,\log\frac1{\delta_1}\Bigr\},
```

```math
n=3200\,m^4,\quad n_0=\Bigl\lceil\frac1{p_3}\log\frac{12800\,m^6}{c_0}\Bigr\rceil,\quad r=nn_0,\quad𝖫_0=160000\,m^5n_0𝗅,\quad d=\lceil𝖺_0''\,m^5\log(2m)\log N\rceil .
```

Here c<sub>4</sub> is the number in Lemma 1(c), and 𝖺<sub>0</sub>″ = 𝖺<sub>0</sub>″(𝖺,ϱ) is so large that d ≥ h+1, d ≥ 𝖺<sub>0</sub> log N, c<sub>1</sub>d ≥ 2 log N, and that with $`\varepsilon_1=(2M_0/\delta_0)^re^{-2g_1d}`$

```math
\frac{3\,\varepsilon_1}{\delta_0}\,m\,\Theta_*^{\,r}\le\tfrac14\,e^{-𝖫_0/2} .\qquad(5.9)
```

This is possible, because $`\log\frac1{\delta_0}`$, $`\log\frac1{\delta_1}`$, log Θ<sub>\*</sub> and 𝗅 are at most C(𝖺) log N, and n<sub>0</sub> ≤ C log(2m); so $`r\log\frac{2M_0}{\delta_0}`$, r log Θ<sub>\*</sub> and 𝖫<sub>0</sub> are at most C(𝖺)m<sup>5</sup> log(2m) log N. In particular ε<sub>1</sub>/δ<sub>0</sub> ≤ 1/12. Let 𝗑<sub>k</sub> = k(d+1) for 0 ≤ k ≤ r+1, and y = 𝗑<sub>r+1</sub>. Between these sites there are the segments I<sub>k</sub> = [𝗑<sub>k−1</sub>+1,𝗑<sub>k</sub>−1], 1 ≤ k ≤ r+1, with d points each. We have $`y=(r+1)(d+1)\le C(𝖺)m^9(\log2m)^2\log N\le C(𝖺)m^{10}\log N`$, so G−y ≥ 𝖺<sub>0</sub> log N if C<sub>11</sub> is large.

*Step 1: resampling.* Let $`w'_{𝗑_1},\dots,w'_{𝗑_{r+1}}`$ be independent with distribution ϱ, and independent of w. For S ⊂ {1,…,r+1} let w<sup>S</sup> arise from w if w<sub>𝗑<sub>k</sub></sub> is replaced by w′<sub>𝗑<sub>k</sub></sub> for all k ∈ S, and let X<sup>S</sup> be the number X for w<sup>S</sup>. Each w<sup>S</sup> has the same distribution as w. So if S̃ is a random subset of {1,…,r+1} that is independent of w, w′ and has each of the 2<sup>r+1</sup> values with the same probability, then

```math
ℙ(|X|\ge\delta)=ℙ(|X^{\tilde S}|\ge\delta)\qquad\text{for every }\delta>0 .\qquad(5.10)
```

*Step 2: a change at the site y.* Let ϕ<sub>i</sub><sup>S</sup> be the solution of $`\phi(z+1)+\phi(z-1)+w^S_z\phi(z)=\lambda_i\phi(z)`$, 1 ≤ z ≤ G, with ϕ<sub>i</sub><sup>S</sup>(G+1) = 0, ϕ<sub>i</sub><sup>S</sup>(G) = 1. By (1.2) u<sub>i</sub><sup>+</sup> = ϕ<sub>i</sub><sup>S</sup>(1) and u<sub>i</sub><sup>0</sup> = ϕ<sub>i</sub><sup>S</sup>(0), if w<sup>S</sup> takes the place of w. For z ≥ y the numbers ϕ<sub>i</sub><sup>S</sup>(z) do not depend on S; we write ϕ<sub>i</sub>(z). Let

```math
𝒰_i^S=\phi_i^S(0)+𝔤_i\,\phi_i^S(1),\qquad𝐜_i=\binom1{-𝔤_i},\qquad\eta_i(v)=\binom{(\lambda_i-v)\phi_i(y)-\phi_i(y+1)}{-\phi_i(y)} .
```

Let χ be the solution of the same equation as ϕ<sub>i</sub><sup>S</sup> with (χ(1),χ(0))<sup>T</sup> = 𝐜<sub>i</sub>. The Wronskian $`\chi(z+1)\phi_i^S(z)-\chi(z)\phi_i^S(z+1)`$ is constant. For z = 0 it is 𝒰<sub>i</sub><sup>S</sup>. For z = y−1 it is $`\chi(y)\phi_i^S(y-1)-\chi(y-1)\phi_i(y)`$, and $`\phi_i^S(y-1)=(\lambda_i-w^S_y)\phi_i(y)-\phi_i(y+1)`$. So

```math
𝒰_i^S=\bigl\langle A_{\lambda_i}(w_1^S,\dots,w^S_{y-1})\,𝐜_i,\ \eta_i(w^S_y)\bigr\rangle .\qquad(5.11)
```

Now let S ⊂ {1,…,r} and S′ = S∪{r+1}, and suppose that no 𝒰<sub>i</sub><sup>S</sup>, 𝒰<sub>i</sub><sup>S′</sup> is 0. We have

```math
\frac{\phi_i^{S'}(1)}{𝒰_i^{S'}}-\frac{\phi_i^S(1)}{𝒰_i^S}=\frac{\phi_i^{S'}(1)\,\phi_i^S(0)-\phi_i^S(1)\,\phi_i^{S'}(0)}{𝒰_i^S\,𝒰_i^{S'}} .
```

The numerator is a Wronskian, too. It is constant on [0,y−1], and its value at y−1 is $`\phi_i(y)\bigl(\phi_i^S(y-1)-\phi_i^{S'}(y-1)\bigr)=(w'_y-w_y)\,\phi_i(y)^2`$. So

```math
X^{S'}-X^S=(w'_y-w_y)\sum_i\frac{\beta_i\,\phi_i(y)^2}{𝒰_i^S\,𝒰_i^{S'}} .\qquad(5.12)
```

*Step 3: the good event.* Let D<sub>ik</sub> be the product of the matrices A<sub>λ<sub>i</sub></sub>(w<sub>z</sub>), z ∈ I<sub>k</sub> (as always, the matrix for the smallest z stands on the right). Let a<sub>ik</sub> be the unit vector in the direction of D<sub>ik</sub> e<sub>1</sub> for k ≥ 2, and in the direction of D<sub>i1</sub> 𝐜<sub>i</sub> for k = 1. Let a<sup>\*</sup><sub>ik</sub> be the unit vector in the direction of D<sub>ik</sub><sup>T</sup> e<sub>1</sub>. For 1 ≤ k ≤ r and v ∈ ℝ let $`\tau_{ik}(v)=\langle a^*_{i,k+1},A_{\lambda_i}(v)a_{ik}\rangle`$, and

```math
\vartheta_{ik}=\frac{\tau_{ik}(w_{𝗑_k})^2}{\tau_{ik}(w'_{𝗑_k})^2} .
```

Let 𝒢 be the event that the following is true for all i.

(G1) ‖D<sub>ik</sub> e<sub>1</sub>‖ ≥ e<sup>g<sub>1</sub>d</sup> and $`\|D_{ik}^Te_1\|\ge e^{g_1d}`$ for 2 ≤ k ≤ r+1.

(G2) |⟨e<sub>1</sub>,a<sub>ik</sub>⟩| ≥ δ<sub>0</sub> for 1 ≤ k ≤ r+1.

(G3) |τ<sub>ik</sub>(w<sub>𝗑<sub>k</sub></sub>)| ≥ δ<sub>0</sub> and $`|\tau_{ik}(w'_{𝗑_k})|\ge\delta_0`$ for 1 ≤ k ≤ r.

(G4) $`|\phi_i(y)|\ge\delta_0\,\|(\phi_i(y+1),\phi_i(y))\|`$, and $`|\langle a_{i,r+1},\eta_i(v)\rangle|\ge\delta_0\|\eta_i(v)\|`$ for v = w<sub>y</sub> and v = w′<sub>y</sub>.

(G5) |w<sub>y</sub>−w′<sub>y</sub>| ≥ d<sub>0</sub>.

(G6) For every j ≠ i and every g ∈ {1,…,n} there is $`k\in𝖪_g=\{(g-1)n_0+1,\dots,gn_0\}`$ with |ϑ<sub>ik</sub>−ϑ<sub>jk</sub>| ≥ δ<sub>1</sub>.

*Claim: ℙ(𝒢) ≥ c<sub>0</sub>/2.* By Lemma 1(b) condition (G1) fails with probability at most $`2qrC_1e^{-c_1d}\le CmrN^{-2}`$. By Lemma 1(c) with δ = δ<sub>0</sub>, δ<sub>0</sub><sup>c<sub>4</sub></sup> = N<sup>−2</sup>, (G2) fails with probability at most CmrN<sup>−2</sup>; here and in the following we use that the intervals have at least 𝖺<sub>0</sub> log N points. For (G3) we fix a<sub>ik</sub> and v = w<sub>𝗑<sub>k</sub></sub> or v = w′<sub>𝗑<sub>k</sub></sub>. The vector A<sub>λ<sub>i</sub></sub>(v)a<sub>ik</sub> has a norm at least M<sub>0</sub><sup>−1</sup>, and a<sup>\*</sup><sub>i,k+1</sub> is independent of it. So by Lemma 1(c) with δ = M<sub>0</sub>δ<sub>0</sub> (G3) fails with probability at most CmrN<sup>−2</sup>. For (G4) let D be the product of the A<sub>λ<sub>i</sub></sub>(w<sub>z</sub>), y < z ≤ G. Then $`(\phi_i(y+1),\phi_i(y))^T=D^{-1}e_2=𝖩^{-1}D^T𝖩e_2=-𝖩^{-1}D^Te_1`$. So ϕ<sub>i</sub>(y) = ⟨e<sub>1</sub>,D<sup>T</sup> e<sub>1</sub>⟩ and $`\|(\phi_i(y+1),\phi_i(y))\|=\|D^Te_1\|`$, and Lemma 1(c) can be applied. The vectors η<sub>i</sub>(w<sub>y</sub>), η<sub>i</sub>(w′<sub>y</sub>) are different from 0 and depend only on w<sub>z</sub>, z ≥ y, and w′<sub>y</sub>. So a<sub>i,r+1</sub> is independent of them, and again Lemma 1(c) can be applied. (G4) fails with probability at most CmN<sup>−2</sup>. (G5) is true with probability at least c<sub>0</sub>.

It remains to consider (G6). Fix i ≠ j. For 1 ≤ k ≤ r let $`𝗓_i=A_{\lambda_i}(w_{𝗑_k})a_{ik}`$, $`𝗓_i'=A_{\lambda_i}(w'_{𝗑_k})a_{ik}`$, and in the same way 𝗓<sub>j</sub>, 𝗓<sub>j</sub>′, and let

```math
f(\zeta,\zeta')=\langle\zeta,𝗓_i\rangle^2\langle\zeta',𝗓'_j\rangle^2-\langle\zeta,𝗓'_i\rangle^2\langle\zeta',𝗓_j\rangle^2 .
```

This is an element of 𝒫. If (G3) is true, then $`\vartheta_{ik}-\vartheta_{jk}=f(a^*_{i,k+1},a^*_{j,k+1})\,\tau_{ik}(w'_{𝗑_k})^{-2}\tau_{jk}(w'_{𝗑_k})^{-2}`$, and hence

```math
|\vartheta_{ik}-\vartheta_{jk}|\ge M_0^{-4}\,\bigl|f(a^*_{i,k+1},a^*_{j,k+1})\bigr| .
```

Let 𝒟<sub>k</sub> be the event that the right-hand side is at least δ<sub>1</sub>, and let 𝔄<sub>k</sub> be the σ-algebra generated by all w<sub>z</sub> with z < 𝗑<sub>k</sub> and all w′<sub>𝗑<sub>l</sub></sub> with l < k. Then 𝒟<sub>k</sub> ∈ 𝔄<sub>k+1</sub>. We show that

```math
ℙ(𝒟_k\mid𝔄_k)\ge p_3\qquad\text{if }|\langle e_1,a_{ik}\rangle|\ge\delta_0 .\qquad(5.13)
```

The vectors a<sub>ik</sub>, a<sub>jk</sub> are determined by 𝔄<sub>k</sub>. With probability at least c<sub>0</sub> we have $`|w_{𝗑_k}-w'_{𝗑_k}|\ge d_0`$. We fix these two numbers. For a<sub>ik</sub> = (α,α′)<sup>T</sup> and v, v′ ∈ ℝ the vectors $`A_{\lambda_i}(v)a_{ik}=((\lambda_i-v)\alpha-\alpha',\alpha)^T`$ and A<sub>λ<sub>i</sub></sub>(v′)a<sub>ik</sub> have the determinant (v′−v)α<sup>2</sup>. So $`|\det(𝗓_i,𝗓_i')|\ge d_0\delta_0^2`$. If ζ is a unit vector orthogonal to 𝗓<sub>i</sub>′, then $`|\langle\zeta,𝗓_i\rangle|=|\det(𝗓_i,𝗓_i')|/\|𝗓_i'\|\ge d_0\delta_0^2/M_0`$, and with ζ′ = 𝗓<sub>j</sub>′/‖𝗓<sub>j</sub>′‖ we get

```math
\|f\|\ge|f(\zeta,\zeta')|=\langle\zeta,𝗓_i\rangle^2\|𝗓_j'\|^2\ge d_0^2\delta_0^4M_0^{-4} .
```

Let w̃ be the vector of the first h of the numbers w<sub>z</sub>, z ∈ I<sub>k+1</sub>. We also fix the other w<sub>z</sub>, z ∈ I<sub>k+1</sub>. Then D<sub>i,k+1</sub><sup>T</sup> e<sub>1</sub> is a positive multiple of A<sub>λ<sub>i</sub></sub>(w̃)<sup>T</sup> ξ<sub>i</sub> with a fixed unit vector ξ<sub>i</sub>, and $`\|A_{\lambda_i}(\tilde w)^T\xi_i\|\le M_0^h`$; the same is true for j. By Lemma 6 with γ = N<sup>−𝖺</sup>, with probability at least p<sub>2</sub> with respect to w̃

```math
\bigl|f(a^*_{i,k+1},a^*_{j,k+1})\bigr|\ge M_0^{-4h}\bigl|f\bigl(A_{\lambda_i}(\tilde w)^T\xi_i,A_{\lambda_j}(\tilde w)^T\xi_j\bigr)\bigr|\ge M_0^{-4h}c_5N^{-𝖺C_8}\|f\|\ge M_0^4\,\delta_1 ,
```

if N is large. This proves (5.13).

Let $`𝒟_k'=𝒟_k\cup\{|\langle e_1,a_{ik}\rangle|<\delta_0\}\in𝔄_{k+1}`$. By (5.13) ℙ(𝒟<sub>k</sub>′ | 𝔄<sub>k</sub>) ≥ p<sub>3</sub> for all k. So for one g the probability that none of the n<sub>0</sub> events 𝒟<sub>k</sub>′, k ∈ 𝖪<sub>g</sub>, occurs is at most $`(1-p_3)^{n_0}\le e^{-p_3n_0}\le\frac{c_0}{12800\,m^6}`$. There are at most m<sup>2</sup>/2 pairs {i,j} and n = 3200 m<sup>4</sup> numbers g. So with probability at least 1−c<sub>0</sub>/8, for every pair and every g at least one of these events occurs, and if (G2) and (G3) are also true, then (G6) is true. Altogether $`ℙ(𝒢)\ge c_0-CmrN^{-2}-\frac{c_0}8\ge\frac{c_0}2`$, because mr ≤ Cm<sup>6</sup> and N/m<sup>3</sup> is large. This proves the claim.

*Step 4: a product formula.* Let 𝒢 occur. For a matrix T ∈ SL<sub>2</sub>(ℝ) with t = ⟨e<sub>1</sub>,Te<sub>1</sub>⟩ ≠ 0

```math
T=\frac1t\Bigl((Te_1)(T^Te_1)^T+e_2e_2^T\Bigr) ,
```

because det T = 1. For T = D<sub>ik</sub>, k ≥ 2, we have t ≠ 0 by (G2), and with (G1) we get $`D_{ik}=\rho_{ik}\bigl(a_{ik}(a^*_{ik})^T+𝖤_{ik}\bigr)`$ with ρ<sub>ik</sub> ≠ 0 and ‖𝖤<sub>ik</sub>‖ ≤ e<sup>−2g<sub>1</sub>d</sup>. Let S ⊂ {1,…,r+1}, and v<sub>k</sub> = w<sup>S</sup><sub>𝗑<sub>k</sub></sub> for k ≤ r. Let 𝗎<sub>1</sub> = a<sub>i1</sub> and $`𝗎_{k+1}=\bigl(a_{i,k+1}(a^*_{i,k+1})^T+𝖤_{i,k+1}\bigr)A_{\lambda_i}(v_k)𝗎_k`$ for 1 ≤ k ≤ r. We claim that for 1 ≤ k ≤ r+1

```math
𝗎_{k}=\Bigl(\prod_{l< k}\tau_{il}(v_l)\Bigr)(a_{ik}+𝗁_{k}),\qquad\|𝗁_{k}\|\le\Bigl(\Bigl(\frac{2M_0}{\delta_0}\Bigr)^{k-1}-1\Bigr)e^{-2g_1d} .
```

This is true for k = 1 with 𝗁<sub>1</sub> = 0. If it is true for some k ≤ r, then the first formula holds for k+1 with

```math
𝗁_{k+1}=\tau_{ik}(v_k)^{-1}\Bigl(\bigl\langle a^*_{i,k+1},A_{\lambda_i}(v_k)𝗁_k\bigr\rangle\,a_{i,k+1}+𝖤_{i,k+1}A_{\lambda_i}(v_k)(a_{ik}+𝗁_k)\Bigr),
```

and by (G3) $`\|𝗁_{k+1}\|\le\frac{M_0}{\delta_0}\bigl(2\|𝗁_k\|+e^{-2g_1d}\bigr)\le\bigl((\frac{2M_0}{\delta_0})^k-\frac{M_0}{\delta_0}\bigr)e^{-2g_1d}`$. This proves the claim. In particular ‖𝗁<sub>r+1</sub>‖ ≤ ε<sub>1</sub>. As $`A_{\lambda_i}(w_1^S,\dots,w_{y-1}^S)𝐜_i=Z_i\,𝗎_{r+1}`$ with $`Z_i=\|D_{i1}𝐜_i\|\prod_{k=2}^{r+1}\rho_{ik}\ne0`$, which does not depend on S, (5.11) and (G4) give

```math
𝒰_i^S=Z_i\Bigl(\prod_{k=1}^r\tau_{ik}(w^S_{𝗑_k})\Bigr)\bigl\langle a_{i,r+1},\eta_i(w^S_y)\bigr\rangle\,(1+\theta_i^S),\qquad|\theta_i^S|\le\frac{\varepsilon_1}{\delta_0}\le\frac1{12} .\qquad(5.14)
```

In particular 𝒰<sub>i</sub><sup>S</sup> ≠ 0 for all i and S. Let

```math
b_i=\frac{\beta_i\,\phi_i(y)^2}{Z_i^2\,\prod_{k=1}^r\tau_{ik}(w_{𝗑_k})^2\;\langle a_{i,r+1},\eta_i(w_y)\rangle\,\langle a_{i,r+1},\eta_i(w'_y)\rangle} .
```

Inserting (5.14) in (5.12) we get for all S ⊂ {1,…,r}, with S′ = S∪{r+1},

```math
X^{S'}-X^S=(w_y'-w_y)\sum_i b_i\,(1+\tilde\theta_i^S)\prod_{k\in S}\vartheta_{ik},\qquad|\tilde\theta_i^S|\le\frac{3\varepsilon_1}{\delta_0} .\qquad(5.15)
```

*Step 5: use of Lemma 7.* Let w, w′ be fixed such that 𝒢 occurs. By (G3) Θ<sub>\*</sub><sup>−1</sup> ≤ ϑ<sub>ik</sub> ≤ Θ<sub>\*</sub>, so ϑ<sub>ik</sub> ∈ [e<sup>−𝗅</sup>,e<sup>𝗅</sup>], and by (G6), since δ<sub>1</sub> ≥ e<sup>−𝗅</sup>, these numbers satisfy the hypotheses of Lemma 7. Let i<sub>0</sub> be an index with |b<sub>i<sub>0</sub></sub>| = max<sub>i</sub> |b<sub>i</sub>|; we have b<sub>i<sub>0</sub></sub> ≠ 0, because ω > 0 and ϕ<sub>i</sub>(y) ≠ 0 by (G4). We apply Lemma 7 to the vector (b<sub>1</sub>,…,b<sub>q</sub>), whose norm is at least |b<sub>i<sub>0</sub></sub>|, and to the random set S = S̃∖{r+1}. With probability at least $`\frac1{4q}\ge\frac1{4m}`$ with respect to S̃ we have $`|\sum_ib_i\prod_{k\in S}\vartheta_{ik}|\ge\frac12e^{-𝖫_0/2}|b_{i_0}|`$, and then by (5.15), (G5) and (5.9)

```math
\bigl|X^{S\cup\{r+1\}}-X^S\bigr|\ge d_0\Bigl(\tfrac12e^{-𝖫_0/2}-\frac{3\varepsilon_1}{\delta_0}\,m\,\Theta_*^{\,r}\Bigr)|b_{i_0}|\ge\frac{d_0}4\,e^{-𝖫_0/2}\,|b_{i_0}| .\qquad(5.16)
```

*Step 6: conclusion.* Let i be an index with |β<sub>i</sub>| = ω. By (5.14) for S = ∅ and S = {r+1} the absolute value of the denominator of b<sub>i</sub> is at most 2|𝒰<sub>i</sub><sup>∅</sup> 𝒰<sub>i</sub><sup>{r+1}</sup>|. By (5.11) $`|𝒰_i^S|\le M_0^{y-1}\|𝐜_i\|\,\|\eta_i(w_y^S)\|`$, where ‖𝐜<sub>i</sub>‖ ≤ 2N<sup>𝖺</sup>. Since $`(\phi_i(y+1),\phi_i(y))^T=A_{\lambda_i}(v)\,(\phi_i(y),(\lambda_i-v)\phi_i(y)-\phi_i(y+1))^T`$, we have $`\|\eta_i(v)\|\le M_0\|(\phi_i(y+1),\phi_i(y))\|`$ for |v| ≤ B. With (G4) it follows that

```math
|b_{i_0}|\ge|b_i|\ge\frac{\omega\,\phi_i(y)^2}{2\bigl(2N^{𝖺}M_0^{y}\,\|(\phi_i(y+1),\phi_i(y))\|\bigr)^2}\ge\frac{\omega\,\delta_0^2}{8N^{2𝖺}M_0^{2y}} .
```

As 𝖫<sub>0</sub> and y are at most C(𝖺)m<sup>10</sup> log N, the right-hand side of (5.16) is at least 2N<sup>−C<sub>11</sub>m<sup>10</sup></sup> ω, if C<sub>11</sub> is large. So one of the numbers |X<sup>S</sup>|, |X<sup>S∪{r+1}</sup>| is at least N<sup>−C<sub>11</sub>m<sup>10</sup></sup> ω. For given S, S̃ is each of the sets S, S∪{r+1} with probability ½. By (5.10) and the claim in Step 3

```math
ℙ\bigl(|X|\ge N^{-C_{11}m^{10}}\omega\bigr)\geℙ(𝒢)\cdot\frac1{4m}\cdot\frac12\ge\frac{c_0}{16m} .
```

This proves the lemma with c<sub>10</sub> = c<sub>0</sub>/16. □

### 5.4 Parameters and typical potentials

Let A ≥ 1, m ≥ 2 and R ≥ C<sub>\*</sub> m<sup>13</sup>, where C<sub>\*</sub> = C<sub>\*</sub>(A,ϱ) will be large. We may assume b = 0. Let N = 2R+1, Λ = [−R,R]. In the rest of this section C and all constants with an index may depend on A, ϱ, but not on m, R; only 𝖺<sub>2</sub> and 𝖺<sub>3</sub> depend also on m, in the way that is written below. By choosing C<sub>\*</sub> large we may assume that N and N/m<sup>13</sup> are larger than any given constant. (Proposition B and Corollary A are used for several intervals, always with this number N.) We choose, in this order:

- 𝖺<sub>1</sub> ≥ 1 so large that Proposition B holds with A+4 in place of A and 𝖺<sub>1</sub> in place of a<sub>1</sub>, and that 𝖺<sub>1</sub>c<sub>3</sub> ≥ A+5 (Lemma 4). Let γ = N<sup>−𝖺<sub>1</sub></sup>.
- c<sub>10</sub> and C<sub>11</sub> = C<sub>11</sub>(𝖺<sub>1</sub>,ϱ) as in Lemma 8. Let 𝖺<sub>2</sub> = C<sub>11</sub>m<sup>10</sup> and 𝖺<sub>3</sub> = 𝖺<sub>2</sub>+𝖺<sub>1</sub>+2.
- 𝖺<sub>4</sub> ≥ C<sub>11</sub>+𝖺<sub>1</sub> so large that with G = ⌈𝖺<sub>4</sub>m<sup>10</sup> log N⌉ and η = e<sup>−g<sub>2</sub>G</sup> we have $`\frac{G-1}2\ge𝖣_{A+4}\log N`$ (Corollary A) and

```math
\eta\le N^{-1}\gamma^2,\qquad\frac{300\,m\,\eta^2}{\gamma^5}\le N^{-𝖺_2-1},\qquad\frac{6G}{\gamma^2}e^{-g_2(G-1)/2}\le N^{-𝖺_3}.\qquad(5.17)
```

  This is possible with a constant 𝖺<sub>4</sub>, because 𝖺<sub>2</sub>, 𝖺<sub>3</sub> ≤ Cm<sup>10</sup>, $`\eta\le N^{-g_2𝖺_4m^{10}}`$ and 300m ≤ N, and because 6G ≤ N, if C<sub>\*</sub> is large enough, depending on 𝖺<sub>4</sub>.
- $`J=\bigl\lceil(A+2m+3)\,\frac m{c_{10}}\log N\bigr\rceil`$. Then $`(1-\frac{c_{10}}m)^J\le N^{-A-2m-3}`$.
- C<sub>\*</sub> so large that

```math
(J+1)G+1\le\tfrac R2-1,\qquad\exp\bigl(-C_*m^{12}(\log R)^2\bigr)\le\tfrac14N^{-𝖺_2-2}M_0^{-2(J+1)G} .\qquad(5.18)
```

  This is possible, because (J+1)G ≤ Cm<sup>12</sup>(log R)<sup>2</sup>. (For R ≥ C<sub>\*</sub> m<sup>13</sup> this is at most $`CC_*^{-12/13}R^{12/13}(\log R)^2\le C'C_*^{-12/13}R`$.)

For an integer y<sub>0</sub> ∈ [−R/2,R/2] let

```math
z_j=y_0+jG,\quad\Lambda_j=[-R,z_j]\quad(1\le j\le J+1),\qquad\Lambda_j^+=[z_j+1,z_{j+1}]\quad(1\le j\le J).
```

All these intervals are contained in [−R,R−1]. For λ ∈ σ(H<sub>Λ<sub>j</sub></sub>) let ψ<sup>(j)</sup><sub>λ</sub> be the normalised eigenvector. *Typical* potentials are those for which the following holds for all y<sub>0</sub> and all j:

(T1) for each of the operators H<sub>Λ</sub> and H<sub>Λ<sub>j</sub></sub>, 1 ≤ j ≤ J+1, any two different eigenvalues of this operator have distance at least γ;

(T2) the eigenvectors of H<sub>Λ</sub> and of H<sub>Λ<sub>j</sub><sup>+</sup></sub>, 1 ≤ j ≤ J, satisfy the estimate of Corollary A for A+4 (with this N);

(T3) $`\mathrm{dist}(\sigma(H_{\Lambda_j}),\sigma(H_{\Lambda_j^+}))\ge\gamma`$ for 1 ≤ j ≤ J.

*The potential is typical with probability at least 1−N<sup>−A−1</sup>.* Indeed, there are at most N(J+1) pairs (y<sub>0</sub>,j). So (T1) or (T2) fails with probability at most (1+2N(J+1)) 2N<sup>−A−4</sup>. For one pair (y<sub>0</sub>,j), H<sub>Λ<sub>j</sub></sub> and H<sub>Λ<sub>j</sub><sup>+</sup></sub> are independent, H<sub>Λ<sub>j</sub></sub> has at most N eigenvalues, and Λ<sub>j</sub><sup>+</sup> has G ≥ 𝖺<sub>1</sub> log N points. By Lemma 4 with δ = γ ≥ e<sup>−G</sup> (T3) fails for this pair with probability at most $`N\,C_5G\,\gamma^{c_3}\le C_5G\,N^{-A-4}`$. Since (J+1)G ≤ N, the sum of all these numbers is at most CN<sup>−A−2</sup> ≤ N<sup>−A−1</sup>.

### 5.5 Following a combination from cut to cut

Let the potential be typical. Let k ∈ ℤ<sup>N</sup>, 0 < |k|<sub>1</sub> ≤ m, |x<sub>i</sub>| ≤ R/2 for all i ∈ supp k = {i: k<sub>i</sub> ≠ 0}, and let y<sub>0</sub> = max{x<sub>i</sub>: i ∈ supp k}. We use the intervals Λ<sub>j</sub>, Λ<sub>j</sub><sup>+</sup> for this y<sub>0</sub>. The following statements (i) to (v) hold.

(i) *For i ∈ supp k and 1 ≤ j ≤ J+1 there is exactly one eigenvalue λ<sub>i</sub><sup>(j)</sup> of H<sub>Λ<sub>j</sub></sub> with |λ<sub>i</sub><sup>(j)</sup>−E<sub>i</sub>| ≤ 2η. For fixed j these numbers are different for different i. For ψ = ψ<sup>(j)</sup><sub>λ</sub>, λ = λ<sub>i</sub><sup>(j)</sup>, we have |ψ(z<sub>j</sub>)| ≤ 6η/γ ≤ γ/8.*

*Proof.* As z<sub>j</sub>−x<sub>i</sub> ≥ G ≥ 𝖣<sub>A+4</sub> log N, (T2) gives |φ<sub>i</sub>(x)| ≤ η for x ≥ z<sub>j</sub>. Let f be the restriction of φ<sub>i</sub> to Λ<sub>j</sub>. Then ‖f‖<sup>2</sup> ≥ 1−Nη<sup>2</sup> ≥ ½, and $`(H_{\Lambda_j}-E_i)f=-\varphi_i(z_j+1)\delta_{z_j}`$ has norm at most η. So there is an eigenvalue λ with |λ−E<sub>i</sub>| ≤ 2η. By (5.17) 2η ≤ γ/8, so by (T1) it is unique, and the other eigenvalues have distance at least γ/2 from E<sub>i</sub>. Therefore f = ⟨ψ,f⟩ψ+f<sup>⊥</sup> with ‖f<sup>⊥</sup>‖ ≤ 2η/γ, and $`\langle\psi,f\rangle^2\ge\frac12-\frac{4\eta^2}{\gamma^2}\ge\frac14`$. So $`|\psi(z_j)|\le2(|f(z_j)|+\|f^\perp\|)\le2(\eta+\frac{2\eta}\gamma)\le\frac{6\eta}\gamma`$. If i ≠ i′, then |E<sub>i</sub>−E<sub>i′</sub>| ≥ γ > 4η, so λ<sub>i</sub><sup>(j)</sup> ≠ λ<sub>i′</sub><sup>(j)</sup>.

(ii) *For 1 ≤ j ≤ J, λ<sub>i</sub><sup>(j+1)</sup> is the only eigenvalue of H<sub>Λ<sub>j+1</sub></sub> with distance at most γ/4 from λ<sub>i</sub><sup>(j)</sup>.* Indeed $`|\lambda_i^{(j+1)}-\lambda_i^{(j)}|\le4\eta\le\frac\gamma4`$, and the eigenvalues of H<sub>Λ<sub>j+1</sub></sub> have distances at least γ.

Let

```math
\omega_j=\max_{i\in\mathrm{supp}\,k}\bigl|\psi^{(j)}_{\lambda_i^{(j)}}(z_j)\bigr|^2,\qquad F_j=\sum_ik_i\lambda_i^{(j)}\quad(1\le j\le J+1),\qquad F_\infty=\sum_ik_iE_i .
```

(iii) *$`\omega_{j+1}\le N^{-2𝖺_3}\omega_j`$ for 1 ≤ j ≤ J.*

*Proof.* We apply Lemma 5 with Λ<sub>j+1</sub>, Λ<sub>j</sub>, Λ<sub>j</sub><sup>+</sup>, z<sub>j</sub> in place of Λ, Λ′, Λ″, z and with λ<sub>0</sub> = λ<sub>i</sub><sup>(j)</sup>; this is possible by (T1) and (i). By (ii) the eigenvalue E in Lemma 5 is λ<sub>i</sub><sup>(j+1)</sup>. Let ψ, φ be the eigenvectors for λ<sub>i</sub><sup>(j)</sup>, λ<sub>i</sub><sup>(j+1)</sup>. By Lemma 5(c) $`|\varphi(z_j)|\le\frac3\gamma|\psi(z_j)|`$. On Λ<sub>j</sub><sup>+</sup> we have $`(H_{\Lambda_j^+}-E)\varphi=-\varphi(z_j)\delta_{z_j+1}`$, and by (T3) and (ii) $`\mathrm{dist}(E,\sigma(H_{\Lambda_j^+}))\ge\frac\gamma2`$. Let χ<sub>l</sub> be the normalised eigenvectors of H<sub>Λ<sub>j</sub><sup>+</sup></sub>. For each l one of the points z<sub>j</sub>+1, z<sub>j+1</sub> has distance at least $`\frac{G-1}2\ge 𝖣_{A+4}\log N`$ from the centre of χ<sub>l</sub>. So

```math
|\varphi(z_{j+1})|\le|\varphi(z_j)|\,\frac2\gamma\sum_l|\chi_l(z_{j+1})\chi_l(z_j+1)|\le\frac3\gamma|\psi(z_j)|\cdot\frac2\gamma\,G\,e^{-g_2(G-1)/2}\le N^{-𝖺_3}|\psi(z_j)|.
```

(iv) *$`\omega_j\ge\frac14N^{-1}M_0^{-2(J+1)G}`$ for 1 ≤ j ≤ J+1.*

*Proof.* Let i ∈ supp k with x<sub>i</sub> = y<sub>0</sub>; then |φ<sub>i</sub>(y<sub>0</sub>)| ≥ N<sup>−1/2</sup>. In the notation of the proof of (i), $`\varphi_i(y_0)=\langle\psi,f\rangle\psi(y_0)+f^\perp(y_0)`$, so $`|\psi(y_0)|\ge N^{-1/2}-\frac{2\eta}\gamma\ge\frac12N^{-1/2}`$. By (1.2) and ψ(z<sub>j</sub>+1) = 0, $`(\psi(y_0+1),\psi(y_0))^T=A_{[y_0+1,z_j]}(\lambda)^{-1}(0,\psi(z_j))^T`$. So $`|\psi(y_0)|\le M_0^{jG}|\psi(z_j)|`$.

(v) *$`|F_j-F_\infty|\le\frac{2m}\gamma\,\omega_j`$ for 1 ≤ j ≤ J+1.* This follows from Lemma 5(a) with Λ<sub>j</sub>, [z<sub>j</sub>+1,R] and z<sub>j</sub> in place of Λ′, Λ″, z, because E<sub>i</sub> is an eigenvalue of H<sub>Λ</sub> with $`|E_i-\lambda_i^{(j)}|\le2\eta\le\frac\gamma4`$.

### 5.6 A small combination is unlikely

Fix y<sub>0</sub>. Let 𝔉<sub>j</sub> be the σ-algebra generated by (V<sub>x</sub>)<sub>x≤z<sub>j</sub></sub>. A *combination* on Λ<sub>j</sub> is a function 𝐤: σ(H<sub>Λ<sub>j</sub></sub>) → ℤ with 0 < ∑<sub>λ</sub> |𝐤(λ)| ≤ m. Let 𝐤<sup>(1)</sup> be a combination on Λ<sub>1</sub> that is given by a fixed integer vector, if the eigenvalues of H<sub>Λ<sub>1</sub></sub> are numbered in increasing order. We define 𝐤<sup>(j)</sup> for j ≥ 2 recursively. Suppose that 𝐤<sup>(j)</sup> is defined, that for every λ ∈ supp 𝐤<sup>(j)</sup> there is exactly one eigenvalue τ(λ) of H<sub>Λ<sub>j+1</sub></sub> with |τ(λ)−λ| ≤ γ/4, and that τ is injective on supp 𝐤<sup>(j)</sup>. Then 𝐤<sup>(j+1)</sup>(τ(λ)) = 𝐤<sup>(j)</sup>(λ) for these λ, and 𝐤<sup>(j+1)</sup> = 0 elsewhere. Otherwise 𝐤<sup>(j+1)</sup> and all later combinations are not defined. So 𝐤<sup>(j)</sup>, written as an integer vector with respect to the increasing order of the eigenvalues of H<sub>Λ<sub>j</sub></sub>, and the event that it is defined are determined by (V<sub>x</sub>)<sub>x≤z<sub>j</sub></sub>. They are 𝔉<sub>j</sub>-measurable, because the ordered eigenvalues are continuous functions of the potential.

Let ℰ<sub>j</sub> ∈ 𝔉<sub>j</sub> be the event that 𝐤<sup>(j)</sup> is defined and that different eigenvalues of H<sub>Λ<sub>j</sub></sub> have distance at least γ. On ℰ<sub>j</sub>, 1 ≤ j ≤ J, let 𝒮 = supp 𝐤<sup>(j)</sup>, so #𝒮 ≤ m, and for λ ∈ 𝒮

```math
\psi_\lambda=\psi^{(j)}_\lambda,\qquad𝔤_\lambda=\sum_{\lambda'\ne\lambda}\frac{\psi_{\lambda'}(z_j)^2}{\lambda'-\lambda},\qquad\binom{u_\lambda^+}{u_\lambda^0}=A_{\Lambda_j^+}(\lambda)^{-1}\binom01 ,
```

where λ′ runs through all eigenvalues of H<sub>Λ<sub>j</sub></sub> different from λ, and ψ<sub>λ′</sub> = ψ<sup>(j)</sup><sub>λ′</sub>. Let

```math
\omega=\max_{\lambda\in𝒮}\psi_\lambda(z_j)^2,\qquadℒ=\sum_{\lambda\in𝒮}𝐤^{(j)}(\lambda)\,\lambda,\qquad X_j=ℒ+\sum_{\lambda\in𝒮}\frac{𝐤^{(j)}(\lambda)\,\psi_\lambda(z_j)^2\,u_\lambda^+}{u_\lambda^0+𝔤_\lambda u_\lambda^+} ,\qquad(5.19)
```

with X<sub>j</sub> = ∞ if a denominator is 0, and let ℬ<sub>j</sub> be the event that ℰ<sub>j</sub> occurs and |X<sub>j</sub>| < N<sup>−𝖺<sub>2</sub></sup> ω. Then ℬ<sub>j</sub> ∈ 𝔉<sub>j+1</sub>: with the notation in the proof of Lemma 2, $`\psi_\lambda(z_j)^2=P_{[-R,z_j-1]}(\lambda)/P_{[-R,z_j]}'(\lambda)`$ (derivative with respect to e), the eigenvalues, in increasing order, are continuous functions of the potential, and the numbers 𝔤<sub>λ</sub> are given by these quantities.

*Claim 1.* $`ℙ(ℬ_j\mid𝔉_j)\le1-\frac{c_{10}}m`$ *for 1 ≤ j ≤ J.*

*Proof.* We may assume that ℰ<sub>j</sub> occurs. If (V<sub>x</sub>)<sub>x≤z<sub>j</sub></sub> is fixed, then 𝒮, ℒ, 𝔤<sub>λ</sub> and $`\beta_\lambda=𝐤^{(j)}(\lambda)\psi_\lambda(z_j)^2`$ are fixed. The numbers λ ∈ 𝒮 belong to 𝖨 and have mutual distances at least γ = N<sup>−𝖺<sub>1</sub></sup>. We have $`|𝔤_\lambda|\le\frac1\gamma=N^{𝖺_1}`$, because ∑<sub>λ′</sub> ψ<sub>λ′</sub>(z<sub>j</sub>)<sup>2</sup> = 1 and the gaps are at least γ. Moreover max<sub>λ</sub> |β<sub>λ</sub>| ≥ ω > 0, because |𝐤<sup>(j)</sup>(λ)| ≥ 1 on 𝒮, and because an eigenvector of H<sub>Λ<sub>j</sub></sub> cannot vanish at the end point z<sub>j</sub>. The G numbers V<sub>x</sub>, x ∈ Λ<sub>j</sub><sup>+</sup>, are independent of 𝔉<sub>j</sub>. The inequality |X<sub>j</sub>| < N<sup>−𝖺<sub>2</sub></sup> ω implies $`|X_j|<N^{-𝖺_2}\max_\lambda|\beta_\lambda|`$. So Lemma 8 with 𝖺 = 𝖺<sub>1</sub> gives the claim; recall that 𝖺<sub>2</sub> = C<sub>11</sub>m<sup>10</sup>, G ≥ C<sub>11</sub>m<sup>10</sup> log N and that N/m<sup>3</sup> is large.

*Claim 2.* *Let $`0<\kappa\le\exp(-C_*m^{12}(\log R)^2)`$, let the potential be typical, and let k be as in 5.5 with |∑<sub>i</sub> k<sub>i</sub> E<sub>i</sub>| < κ. Let y<sub>0</sub> = max{x<sub>i</sub>: i ∈ supp k}, and let 𝐤<sup>(1)</sup> be the combination on Λ<sub>1</sub> with 𝐤<sup>(1)</sup>(λ<sub>i</sub><sup>(1)</sup>) = k<sub>i</sub> for i ∈ supp k and 𝐤<sup>(1)</sup> = 0 elsewhere. Then ℬ<sub>j</sub> occurs for all 1 ≤ j ≤ J.*

*Proof.* By (i) and (ii) in 5.5, 𝐤<sup>(j)</sup> is defined for 1 ≤ j ≤ J+1, and 𝐤<sup>(j)</sup>(λ<sub>i</sub><sup>(j)</sup>) = k<sub>i</sub>. So ℰ<sub>j</sub> occurs, ω = ω<sub>j</sub> and ℒ = F<sub>j</sub>. As in the proof of (iii) we apply Lemma 5 to Λ<sub>j+1</sub>, Λ<sub>j</sub>, Λ<sub>j</sub><sup>+</sup>, z<sub>j</sub>. It shows that the denominators in (5.19) are not 0, and that

```math
\Bigl|\lambda_i^{(j+1)}-\lambda_i^{(j)}-\psi_\lambda(z_j)^2\frac{u_\lambda^+}{u_\lambda^0+𝔤_\lambda u_\lambda^+}\Bigr|\le\frac8{\gamma^3}\,\omega_j^2\qquad(\lambda=\lambda_i^{(j)}).
```

Multiplying by k<sub>i</sub> and summing over i, we get $`|F_{j+1}-X_j|\le\frac{8m}{\gamma^3}\omega_j^2`$. By (v) and (iii), $`|F_{j+1}|\le|F_\infty|+|F_{j+1}-F_\infty|\le\kappa+\frac{2m}\gamma\omega_{j+1}\le\kappa+\frac{2m}\gamma N^{-2𝖺_3}\omega_j`$. By (iv) and (5.18) κ ≤ N<sup>−𝖺<sub>2</sub>−1</sup> ω<sub>j</sub>. By (i) and (5.17) $`\frac{8m}{\gamma^3}\omega_j\le\frac{8m\cdot36\,\eta^2}{\gamma^5}\le N^{-𝖺_2-1}`$. By the definition of 𝖺<sub>3</sub> also $`\frac{2m}\gamma N^{-2𝖺_3}\le N^{-𝖺_2-1}`$. Altogether

```math
|X_j|\le3N^{-𝖺_2-1}\omega_j< N^{-𝖺_2}\omega_j .
```

*End of the proof of Proposition C.* For fixed y<sub>0</sub> and 𝐤<sup>(1)</sup> we have ℬ<sub>j</sub> ∈ 𝔉<sub>j+1</sub> ⊂ 𝔉<sub>J</sub> for j < J. So Claim 1 gives $`ℙ(ℬ_1\cap\dots\capℬ_J)\le(1-\frac{c_{10}}m)\,ℙ(ℬ_1\cap\dots\capℬ_{J-1})\le\dots\le(1-\frac{c_{10}}m)^J\le N^{-A-2m-3}`$. There are at most N numbers y<sub>0</sub>, and for each of them at most (2N+1)<sup>m</sup> combinations 𝐤<sup>(1)</sup>, because an integer vector with |·|<sub>1</sub>≤ m is a sum of m vectors, each of which is 0 or, up to the sign, a unit coordinate vector. In Claim 2 the pair (y<sub>0</sub>,𝐤<sup>(1)</sup>) depends on the potential, but it is always one of these fixed pairs. By Claim 2 the probability that there is k with 0 < |k|<sub>1</sub> ≤ m, |x<sub>i</sub>| ≤ R/2 on supp k and |∑<sub>i</sub> k<sub>i</sub> E<sub>i</sub>| < κ is at most

```math
N^{-A-1}+N(2N+1)^mN^{-A-2m-3}\le N^{-A-1}+N^{-A-2}\le2N^{-A-1}\le R^{-A} ,
```

because 2N+1 ≤ N<sup>2</sup>. □

*Remarks.* (1) For |supp k| = 1 the statement contains a lower bound for single eigenvalues |E<sub>i</sub>|, and for k with one entry 1 and one entry −1 a weak form of Proposition B. (2) The proof uses only that x<sub>i</sub> ≤ b+R/2 on supp k (in 5.4 let y<sub>0</sub> run through the integers of [−R,R/2]; there are at most N of them); by reflection the condition x<sub>i</sub> ≥ b−R/2 on supp k is also sufficient (as centre one can take any point at which |φ<sub>i</sub>| is maximal). (3) Let E be a random variable that depends only on the V<sub>x</sub> with x ∉ Λ, for example a constant. The proposition is also true for ∑<sub>i</sub> k<sub>i</sub> E<sub>i</sub> − E in place of ∑<sub>i</sub> k<sub>i</sub> E<sub>i</sub>, with the same C<sub>\*</sub>, which does not depend on E. Indeed, we can condition on these V<sub>x</sub> and replace F<sub>j</sub>, F<sub>∞</sub>, ℒ by F<sub>j</sub>−E, F<sub>∞</sub>−E, ℒ−E: Claim 1 holds for every number ℒ, and in Claim 2 only differences and |F<sub>∞</sub>| < κ are used.

## 6. The current through a bond at a good point

From now on we study the nonlinear equation, and we assume only (S). In Sections 6 to 8

```math
i\,\partial_tu=Hu+\lambda|u|^{2p}u,\qquad H=\Delta+V.\qquad(6.1)
```

*Reduction to this case.* If ε < 0, replace u(x,t) by (−1)<sup>x</sup> u(x,t); this changes the sign of ε and nothing else. If ε > 0, then w(x,t) = u(x,t/ε) solves (0.1) with 1, V/ε, λ/ε in place of ε, V, λ. (S) remains true. The effect on the theorems is discussed at the end of Sections 7 and 8.

**Restriction to bounded values.** For B > 0 with ϱ([−B,B]) > 0 let ϱ<sub>B</sub> be the conditional distribution $`\varrho_B(\cdot)=\varrho(\cdot\cap[-B,B])/\varrho([-B,B])`$, and let τ<sub>B</sub> = 1−ϱ([−B,B]); τ<sub>B</sub> → 0 as B → ∞. The numbers q<sub>0</sub>(ϱ) and q<sub>0</sub>(ϱ<sub>B</sub>) are defined by (1.4) with the operators 𝖬 for ϱ and ϱ<sub>B</sub>. These two operators have norms at most 1, and their difference has norm at most 2τ<sub>B</sub>, because this is the total variation of ϱ−ϱ<sub>B</sub>. So |q<sub>0</sub>(ϱ<sub>B</sub>)−q<sub>0</sub>(ϱ)| ≤ 4τ<sub>B</sub>. By Lemma 1(a) q<sub>0</sub>(ϱ) < 1. Hence there is B<sub>0</sub> ≥ 1, which depends only on ϱ, such that for all B ≥ B<sub>0</sub> we have τ<sub>B</sub> ≤ ½ and $`q_0(\varrho_B)\le\bar q:=\frac12(1+q_0(\varrho))<1`$. Then ϱ<sub>B</sub> satisfies (S<sub>c</sub>), because for a point mass 𝖬 is unitary and the number (1.4) is 1. Let

```math
\bar g=\tfrac12\min\bigl\{1,\tfrac1{24}\log\tfrac1{\bar q}\bigr\}\in(0,\tfrac12].
```

By the definition of g in Section 2, *for all B ≥ B<sub>0</sub> Proposition A(b) holds for the distribution ϱ<sub>B</sub> with ḡ in place of g.* The number ḡ does not depend on B; all other constants may depend on B.

**Good points.** Let p, K ≥ 1 be integers, m = 2pK+2, and let B ≥ B<sub>0</sub>. For s ∈ (0,½) put

```math
\kappa=s^{1/4},\quad\theta=s^{K+2},\quad r=\bigl\lceil\tfrac2{\bar g}\log\tfrac1\theta\bigr\rceil,\quad R=(4K+2)\,r,\quad n=2R+1,\quad\gamma_0=n^{-a_1},\qquad(6.2)
```

where a<sub>1</sub> ≥ 1 is the constant of Proposition B for A = 4 and the distribution ϱ<sub>B</sub>; so a<sub>1</sub> depends only on ϱ and B. For b ∈ ℤ let E<sub>i</sub>, φ<sub>i</sub>, x<sub>i</sub>, 1 ≤ i ≤ n, be the eigenvalues, eigenvectors and centres for the interval [b−R,b+R]. The point b is *good* if

- (V) |V<sub>x</sub>| ≤ B for all x with |x−b| ≤ R;
- (L) |φ<sub>i</sub>(y)| ≤ θ for all i and all y ∈ [b−R,b+R] with |y−x<sub>i</sub>| ≥ r;
- (G) |E<sub>i</sub>−E<sub>l</sub>| ≥ γ<sub>0</sub> for all i ≠ l;
- (N) |∑<sub>i</sub> k<sub>i</sub> E<sub>i</sub>| ≥ κ for all k ∈ ℤ<sup>n</sup> with 0 < |k|<sub>1</sub> ≤ m and |x<sub>i</sub>−b| ≤ (2K+1)r for all i with k<sub>i</sub> ≠ 0.

This depends only on (V<sub>x</sub>)<sub>|x−b|≤R</sub>. So the events "b is good" for points b with mutual distances at least n are independent, and they have the same probability.

**Lemma 9.** *Assume (S), and let p ≥ 1.*

*(a) For every integer K ≥ 1 and every ζ ∈ (0,1] there are B ≥ B<sub>0</sub> and s<sub>\*</sub> ∈ (0,½), which depend only on p, K, ζ, ϱ, such that ℙ(b is good) ≥ s<sup>ζ</sup> for 0 < s ≤ s<sub>\*</sub>.*

*(b) Let supp ϱ ⊂ [−B<sub>1</sub>,B<sub>1</sub>], and take B = max{B<sub>0</sub>,B<sub>1</sub>} for all K. There are c<sub>6</sub> ∈ (0,1] and s<sub>\*</sub> ∈ (0,½), which depend only on p, ϱ, B<sub>1</sub>, such that*

```math
ℙ(b\text{ is good})\ge\tfrac12\qquad\text{for }0< s\le s_*\text{ and all integers }K\text{ with }1\le K\le c_6\bigl(\log\tfrac1s\bigr)^{1/13} .
```

*Always $`\log\frac1s\le R<n`$, and we can choose s<sub>\*</sub> such that $`n\le(\log\frac1s)^2`$ for all s, K in (a) and (b).*

*Proof.* Since ḡ ≤ ½, we have $`R\ge r\ge\log\frac1s`$. Moreover $`\log\frac1s>\frac23`$, so $`8(K+2)\le12(K+2)^2\log\frac1s`$ and

```math
n\le(8K+4)\Bigl(\frac{2(K+2)}{\bar g}\log\frac1s+1\Bigr)+1\le\frac{16(K+2)^2}{\bar g}\log\frac1s+8(K+2)\le\frac{30(K+2)^2}{\bar g}\,\log\frac1s .\qquad(6.3)
```

This gives the last assertion. Let first B ≥ B<sub>0</sub> be arbitrary. Under the condition (V) the random variables V<sub>x</sub>, |x−b| ≤ R, are independent with the distribution ϱ<sub>B</sub>. Let C<sub>A</sub>, N<sub>0</sub>, C<sub>\*</sub> be the constants of Proposition A(b), of Proposition B for A = 4, and of Proposition C for A = 4, all for the distribution ϱ<sub>B</sub>. For given B they do not depend on K, s. Suppose that

```math
C_A(8K+5)\le\Bigl(\log\frac1s\Bigr)^{1/2},\qquad N_0\le\log\frac1s,\qquad C_*m^{13}\le\log\frac1s,\qquad C_*m^{12}(\log R)^2\le\frac14\log\frac1s .\qquad(6.4)
```

Then the conditional probability of (L), (G) and (N) is at least $`1-C_Ae^{-\sqrt n/C_A}-n^{-4}-R^{-4}`$. Indeed, n ≤ (8K+5)r, so by (6.4) $`C_A\sqrt n\le\sqrt n\,(\log\frac1s)^{1/2}/(8K+5)\le n/(8K+5)\le r`$. As e<sup>−ḡr/2</sup> ≤ θ, Proposition A(b) gives (L). Proposition B gives (G). Since (2K+1)r = R/2, $`R\ge\log\frac1s\ge C_*m^{13}`$ and $`\kappa=\exp(-\frac14\log\frac1s)`$, Proposition C gives (N).

*(b)* Now (V) has probability 1. We have m = 2pK+2 ≤ 4pK. Let c<sub>6</sub> = (4p)<sup>−1</sup>C<sub>\*</sub><sup>−1/13</sup>, where we may assume C<sub>\*</sub> ≥ 1. For $`K\le c_6(\log\frac1s)^{1/13}`$ we get $`C_*m^{13}\le\log\frac1s`$ and $`C_*m^{12}\le C_*^{1/13}(\log\frac1s)^{12/13}`$, and $`\log R\le2\log\log\frac1s`$ by the last assertion. So for small s (6.4) is true for all these K, and the claim follows.

*(a)* Choose B ≥ B<sub>0</sub> such that $`\tau_B\le\frac{\zeta\,\bar g}{120(K+2)^2}`$. Since 1−τ ≥ e<sup>−2τ</sup> for 0 ≤ τ ≤ ½, (6.3) gives $`ℙ(\text{(V)})=(1-\tau_B)^n\ge e^{-2\tau_Bn}\ge s^{\zeta/2}`$. For fixed K, B (6.4) is true for small s. So for small s we have $`ℙ(b\text{ is good})\ge\frac12s^{\zeta/2}\ge s^\zeta`$. □

For b ∈ ℤ, x ∈ {b−1,b+1} and u ∈ ℓ<sup>2</sup>(ℤ) let

```math
m_b(u)=\sum_{|y-b|\le R+1}|u(y)|^2,\qquad j_{x\to b}(u)=2\,\mathrm{Im}\bigl(\bar u(b)u(x)\bigr),\qquad n_1=2R+3 .
```

So j<sub>x→b</sub> is the current of the norm from x to b: by (6.1)

```math
\frac d{dt}|u(b)|^2=j_{b-1\to b}(u)+j_{b+1\to b}(u),\qquad j_{x\to b}=-j_{b\to x}.\qquad(6.5)
```

**Lemma 10.** *Let b be good, x ∈ {b−1,b+1}. Let u solve (6.1) and let |u(y,t)|<sup>2</sup> ≤ μ for |y−b| ≤ R+1 and t in a time interval I. Assume*

```math
\Gamma:=2(pK+1)\,n^{p+1}\,|\lambda|\,(n_1\mu)^p/\kappa\ \le\ \tfrac12 .\qquad(6.6)
```

*There is a polynomial U<sub>x,b</sub> in the variables u(y), ū(y), |y−b| ≤ R, which depends on V, λ, p, K, s, but not on u, μ, I, such that for t ∈ I*

```math
|U_{x,b}(u(t))|\le C_U\,m_b(u(t)),\qquad\Bigl|j_{x\to b}(u(t))+\frac d{dt}U_{x,b}(u(t))\Bigr|\le\delta\,m_b(u(t)),\qquad(6.7)
```

```math
C_U=\frac{4n}{\gamma_0},\qquad\delta=\frac{2n}{\gamma_0}\,\Gamma^{K+1}+C_9\,\frac{Kn^{3/2}}{\gamma_0}\,\theta,\qquad C_9=C_9(p).
```

*Proof.* Let Λ = [b−R,b+R]. The time t is always in I, and m<sub>b</sub> = m<sub>b</sub>(u(t)).

*Step 1: equations of motion.* Put $`a_i=\sum_{y\in\Lambda}\varphi_i(y)u(y)`$. Then u(y) = ∑<sub>i</sub> a<sub>i</sub> φ<sub>i</sub>(y) on Λ, $`\sum_i|a_i|^2=\sum_{y\in\Lambda}|u(y)|^2\le m_b`$, and

```math
i\,\dot a_i=E_ia_i+\lambda h_i+e_i,\qquad h_i=\sum_{y\in\Lambda}\varphi_i(y)|u(y)|^{2p}u(y),\qquad e_i=\varphi_i(b-R)u(b-R-1)+\varphi_i(b+R)u(b+R+1).\qquad(6.8)
```

If |x<sub>i</sub>−b| ≤ (2K+1)r, then R−|x<sub>i</sub>−b| ≥ r, and (L) gives

```math
|e_i|\le2\theta\,m_b^{1/2}\qquad\text{if }|x_i-b|\le(2K+1)r.\qquad(6.9)
```

*Step 2: polynomials.* We use polynomials F = ∑F<sub>αβ</sub> a<sup>α</sup> ā<sup>β</sup>, α, β ∈ ℕ<sub>0</sub><sup>n</sup>, in 2n independent variables a<sub>i</sub>, ā<sub>i</sub>, which are afterwards evaluated at a<sub>i</sub>(t) and $`\overline{a_i(t)}`$. F has bidegree (q,q′) if |α|<sub>1</sub> = q, |β|<sub>1</sub> = q′ for all its monomials. Put ‖F‖ = ∑|F<sub>αβ</sub>|. Then ‖FG‖ ≤ ‖F‖‖G‖, $`\sum_i\|\partial_{a_i}F\|\le q\|F\|`$, $`\sum_i\|\partial_{\bar a_i}F\|\le q'\|F\|`$. As |a<sub>i</sub>| ≤ m<sub>b</sub><sup>1/2</sup> and m<sub>b</sub> ≤ n<sub>1</sub>μ, the value of F satisfies

```math
|F|\le\|F\|\,m_b^{(q+q')/2}\le\|F\|\,m_b\,(n_1\mu)^{\frac{q+q'}2-1}\qquad(q+q'\ge2).\qquad(6.10)
```

We have ∑<sub>i</sub> |φ<sub>i</sub>(y)| ≤ n<sup>1/2</sup> for each y, and ∑<sub>y</sub> |φ<sub>i</sub>(y)| ≤ n<sup>1/2</sup> for each i. So $`\|h_i\|\le\sum_y|\varphi_i(y)|\,(n^{1/2})^{2p+1}\le n^{p+1}`$. The *swap* F ↦ F<sup>\*</sup> exchanges a<sub>i</sub> and ā<sub>i</sub> for all i, that is (F<sup>\*</sup>)<sub>αβ</sub> = F<sub>βα</sub>. The φ<sub>i</sub> are real, so h<sub>i</sub> has real coefficients and h̄<sub>i</sub> = h<sub>i</sub><sup>\*</sup>. With f<sub>k</sub> = ∑<sub>i</sub> k<sub>i</sub> E<sub>i</sub>, (6.8) gives along the solution

```math
\frac d{dt}F=-i\sum_{\alpha,\beta}f_{\alpha-\beta}F_{\alpha\beta}\,a^\alpha\bar a^\beta-i\sum_i\bigl[\partial_{a_i}F\,(\lambda h_i+e_i)-\partial_{\bar a_i}F\,(\lambda\bar h_i+\bar e_i)\bigr].\qquad(6.11)
```

*Step 3: near modes.* For j ≥ 0 let $`𝒩_j=\{i:|x_i-b|\le(2j+1)r\}`$. Since 2 Im z = −i(z−z̄),

```math
j_{x\to b}=-i\sum_{i,l}\bigl[\varphi_i(b)\varphi_l(x)-\varphi_l(b)\varphi_i(x)\bigr]\,\bar a_ia_l .\qquad(6.12)
```

Let J<sub>0</sub> be the part of this sum with i, l ∈ 𝒩<sub>0</sub>. Clearly ‖J<sub>0</sub>‖ ≤ 2n. If i ∉ 𝒩<sub>0</sub>, then |x<sub>i</sub>−b| ≥ r+1 and |x<sub>i</sub>−x| ≥ r, so |φ<sub>i</sub>(b)|, |φ<sub>i</sub>(x)| ≤ θ. Hence $`\|j_{x\to b}-J_0\|\le4n^{3/2}\theta`$.

For i ∈ 𝒩<sub>j</sub> let h<sub>i</sub><sup>(j)</sup> be the part of h<sub>i</sub> in which all 2p+1 indices belong to 𝒩<sub>j+1</sub>. If i ∈ 𝒩<sub>j</sub> and l ∉ 𝒩<sub>j+1</sub>, then |x<sub>i</sub>−x<sub>l</sub>| > 2r, so for every y ∈ Λ one of |φ<sub>i</sub>(y)|, |φ<sub>l</sub>(y)| is at most θ. Therefore

```math
\|h_i-h_i^{(j)}\|\le\sum_{y\in\Lambda}\Bigl[\theta\,n^{p+1/2}+|\varphi_i(y)|\,(2p+1)\,\theta n\cdot n^p\Bigr]\le(2p+2)\,n^{p+3/2}\,\theta\qquad(i\in𝒩_j).\qquad(6.13)
```

*Step 4: the scheme.* Let q<sub>j</sub> = pj+1. We define polynomials J<sub>j</sub> (0 ≤ j ≤ K+1) and U<sub>j</sub> (0 ≤ j ≤ K) of bidegree (q<sub>j</sub>,q<sub>j</sub>), which contain only variables with index in 𝒩<sub>j</sub>, with J<sub>j</sub><sup>\*</sup> = −J<sub>j</sub> and U<sub>j</sub><sup>\*</sup> = U<sub>j</sub>. By (6.12), J<sub>0</sub> has these properties, because the bracket in (6.12) is antisymmetric in (i,l). Given J<sub>j</sub>, j ≤ K, put

```math
(U_j)_{\alpha\beta}=-i\,\frac{(J_j)_{\alpha\beta}}{f_{\alpha-\beta}}\ \ (\alpha\neq\beta),\qquad(U_j)_{\alpha\alpha}=0,\qquad J_{j+1}=-i\lambda\sum_{i\in𝒩_j}\Bigl[\partial_{a_i}U_j\,h_i^{(j)}-\partial_{\bar a_i}U_j\,\overline{h_i^{(j)}}\Bigr].
```

For α ≠ β the vector k = α−β satisfies $`0<|k|_1\le2q_j\le2pK+2=m`$, and $`|x_i-b|\le(2j+1)r\le(2K+1)r`$ on its support. So |f<sub>α−β</sub>| ≥ κ by (N). For j = 0 the vector k has one entry 1 and one entry −1, and |f<sub>α−β</sub>| ≥ γ<sub>0</sub> by (G). Since J<sub>j</sub><sup>\*</sup> = −J<sub>j</sub>, the coefficients (J<sub>j</sub>)<sub>αα</sub> vanish: there are no resonant terms. From f<sub>−k</sub> = −f<sub>k</sub> we get U<sub>j</sub><sup>\*</sup> = U<sub>j</sub>. The swap exchanges the two terms in the bracket in the definition of J<sub>j+1</sub>, so J<sub>j+1</sub><sup>\*</sup> = −J<sub>j+1</sub>. The bidegree of J<sub>j+1</sub> is (q<sub>j</sub>+p,q<sub>j</sub>+p). Moreover

```math
\|U_0\|\le\frac{2n}{\gamma_0},\qquad\|U_j\|\le\frac{\|J_j\|}\kappa\ (j\ge1),\qquad\|J_{j+1}\|\le2q_j|\lambda|n^{p+1}\|U_j\|\le2(pK+1)|\lambda|n^{p+1}\|U_j\| .\qquad(6.14)
```

By (6.11), $`\frac d{dt}U_j=-J_j+J_{j+1}+ℱ_j+𝒢_j`$ with

```math
ℱ_j=-i\lambda\sum_{i\in𝒩_j}\Bigl[\partial_{a_i}U_j\,(h_i-h_i^{(j)})-\partial_{\bar a_i}U_j\,\overline{(h_i-h_i^{(j)})}\Bigr],\qquad𝒢_j=-i\sum_{i\in𝒩_j}\Bigl[\partial_{a_i}U_j\,e_i-\partial_{\bar a_i}U_j\,\bar e_i\Bigr].
```

Let $`U_{x,b}=\sum_{j=0}^KU_j`$. Adding these equations for j = 0, …, K we obtain the identity

```math
j_{x\to b}+\frac d{dt}U_{x,b}=(j_{x\to b}-J_0)+J_{K+1}+\sum_{j=0}^K(ℱ_j+𝒢_j).\qquad(6.15)
```

*Step 5: bounds.* By (6.14) and (6.6), $`\|U_j\|(n_1\mu)^{pj}\le\frac{2n}{\gamma_0}\Gamma^j`$ for 0 ≤ j ≤ K. With (6.10), $`|U_j|\le\frac{2n}{\gamma_0}\Gamma^j\,m_b`$, and ∑<sub>j</sub> Γ<sup>j</sup> ≤ 2 gives the first inequality in (6.7). In the same way

```math
|J_{K+1}|\le\|J_{K+1}\|(n_1\mu)^{p(K+1)}m_b\le\kappa\Gamma\cdot\frac{2n}{\gamma_0}\Gamma^K\,m_b\le\frac{2n}{\gamma_0}\Gamma^{K+1}m_b,\qquad|j_{x\to b}-J_0|\le4n^{3/2}\theta\,m_b .
```

ℱ<sub>j</sub> has bidegree (q<sub>j</sub>+p,q<sub>j</sub>+p) and, by (6.13), $`\|ℱ_j\|\le2q_j|\lambda|\,\|U_j\|\,(2p+2)n^{p+3/2}\theta`$. So

```math
|ℱ_j|\le(2p+2)n^{1/2}\theta\cdot2(pK+1)|\lambda|n^{p+1}(n_1\mu)^p\cdot\|U_j\|(n_1\mu)^{pj}\,m_b\le(2p+2)n^{1/2}\theta\,\kappa\,\frac{2n}{\gamma_0}\Gamma^{j+1}\,m_b .
```

By (6.9), $`|𝒢_j|\le2q_j\|U_j\|\,m_b^{q_j-1/2}\cdot2\theta m_b^{1/2}\le4(pK+1)\,\theta\,\frac{2n}{\gamma_0}\Gamma^j\,m_b`$. Summing over j we get the second inequality in (6.7). □

## 7. Proof of Theorem 1

**7.1 The scales.** Let p ≥ 1 be an integer. For integers j ≥ 2 let μ = μ<sub>j</sub> = 2<sup>−j</sup> and $`L=L_j=\log\frac1{\mu_j}`$. At the scale μ<sub>j</sub> we use Section 6 with s = μ<sub>j</sub> and with numbers K = K<sub>j</sub>, B = B<sub>j</sub> that may depend on j; so κ, θ, r, R, n, γ<sub>0</sub> are the numbers (6.2) for s = μ<sub>j</sub>, K = K<sub>j</sub>, B = B<sub>j</sub>, a<sub>1</sub> is the constant of Proposition B for A = 4 and ϱ<sub>B<sub>j</sub></sub>, and "good" is defined with these parameters. We choose K<sub>j</sub>, B<sub>j</sub> such that K<sub>j</sub> does not decrease, K<sub>j</sub> → ∞, and that for all large j

```math
5\le K\le L^{1/2},\qquadℙ(b\text{ is good})\ge\mu^{1/4},\qquad L\le n\le L^2,\qquad n^{a_1}\le\mu^{-1/100}.\qquad(7.1)
```

This is possible:

- *General case.* For K ≥ 5 let B(K) and s<sub>\*</sub>(K) be the numbers of Lemma 9(a) for ζ = ¼, and a<sub>1</sub>(K) the constant of Proposition B for A = 4 and ϱ<sub>B(K)</sub>. There are numbers j<sub>0</sub>(5) < j<sub>0</sub>(6) < … such that μ<sub>j</sub> ≤ s<sub>\*</sub>(K), K ≤ L<sub>j</sub><sup>1/2</sup> and $`L_j^{2a_1(K)}\le\mu_j^{-1/100}`$ for all j ≥ j<sub>0</sub>(K). Let K<sub>j</sub> be the largest K with j<sub>0</sub>(K) ≤ j (and K<sub>j</sub> = 5 for j < j<sub>0</sub>(5)), and B<sub>j</sub> = B(K<sub>j</sub>).
- *Compact support.* Let B be the number in Lemma 9(b), B<sub>j</sub> = B, and $`K_j=\max\{5,\lfloor c_6L_j^{1/13}\rfloor\}`$. Then a<sub>1</sub> does not depend on j, and (7.1) follows from Lemma 9(b).

In both cases K<sub>j</sub>, B<sub>j</sub> depend only on p, ϱ. Put moreover

```math
\begin{gathered}T=T_j=\mu^{-K/2}=2^{jK_j/2},\qquad W=n\,\bigl\lceil\mu^{-1/4}L^2\bigr\rceil,\qquad W'=W+2R+2,\\ C_U=\frac{4n}{\gamma_0}=4n^{1+a_1},\qquad k_0=2\lceil8\,C_UL\rceil,\qquad\ell=(k_0+2)W'.\end{gathered}\qquad(7.2)
```

By (7.1), for large j we have C<sub>U</sub> ≤ 4L<sup>2</sup>μ<sup>−1/100</sup>, k<sub>0</sub> ≤ μ<sup>−1/50</sup> and W′, ℓ ≤ μ<sup>−1/3</sup>. In this section "for large j" means: for j ≥ j<sub>1</sub>, where j<sub>1</sub> may depend on p, ϱ and on the choice of the K<sub>j</sub>, B<sub>j</sub>, and, if this is said, on λ and u(0), but not on V.

**7.2 Exceptional events.** Let 𝔅<sub>j</sub> = 𝔅<sub>j</sub><sup>(p)</sup> be the event that there is an interval of W points in [−2T<sup>4</sup>,2T<sup>4</sup>] without a good point. Such an interval contains ⌈μ<sup>−1/4</sup> L<sup>2</sup>⌉ points with mutual distances at least n. For these the events "b is good" are independent. So for large j

```math
ℙ(𝔅_j)\le5T^4\,\bigl(1-\mu^{1/4}\bigr)^{\mu^{-1/4}L^2}\le5T^4e^{-L^2}=5\,e^{2KL-L^2}\le e^{-L}=2^{-j},
```

because 2KL ≤ 2L<sup>3/2</sup>. By the Borel–Cantelli lemma there is an event Ω<sub>0</sub> of probability one on which, for all p ≥ 1, only finitely many of the events 𝔅<sub>j</sub><sup>(p)</sup> occur.

**Lemma 11.** *Let λ ∈ ℝ and u(0) ∈ ℓ<sup>2</sup>(ℤ), u(0) ≠ 0, and let u solve (6.1). For large j (depending on λ, u(0), but not on V) the following holds: if 𝔅<sub>j</sub> does not occur, then M(t) ≥ μ<sub>j</sub><sup>2</sup> for all t ∈ [0,T<sub>j</sub>].*

*Proof.* We write μ = μ<sub>j</sub>, K = K<sub>j</sub>, T = T<sub>j</sub> and so on.

*(a) A quiet shell.* Let P = ⌈T<sup>2</sup>⌉. The sets {x: 2σP ≤ |x| < (2σ+2)P}, 1 ≤ σ ≤ ⌈T⌉, are disjoint. So for one of them the sum of |u(x,0)|<sup>2</sup> over the set is at most ν/T. Let X = (2σ+1)P for this σ; for large j, X ≤ T<sup>4</sup>. Let χ(x) = max{0,1−||x|−X|/P}. It vanishes outside of the chosen set, 0 ≤ χ ≤ 1, and |χ(x)<sup>2</sup>−χ(x+1)<sup>2</sup>| ≤ 2/P. By (6.5)

```math
\Bigl|\frac d{dt}\sum_x\chi(x)^2|u(x)|^2\Bigr|=\Bigl|\sum_x\bigl(\chi(x+1)^2-\chi(x)^2\bigr)\,j_{x\to x+1}(u)\Bigr|\le\frac2{P}\sum_x2|u(x)||u(x+1)|\le\frac{4\nu}{P}.
```

Hence $`\sum_x\chi^2|u(x,t)|^2\le5\nu/T`$ for 0 ≤ t ≤ T. As χ ≥ ½ for ||x|−X| ≤ P/2, and $`\mu^2T=\mu^{2-K/2}\ge\mu^{-1/2}\to\infty`$, for large j (depending on ν)

```math
|u(x,t)|^2\le20\,\nu/T<\mu^2\qquad\text{if }\bigl||x|-X\bigr|\le P/2,\ 0\le t\le T.\qquad(7.3)
```

*(b) The last time with maximum μ.* Suppose that M(t<sub>2</sub>) < μ<sup>2</sup> for some t<sub>2</sub> ∈ [0,T]. The function $`M_X(t)=\max_{|x|\le X}|u(x,t)|^2`$ is continuous. As X ≥ T, for large j (depending on u(0)) $`M_X(0)=\max_x|u(x,0)|^2\ge\mu`$, and M<sub>X</sub>(t<sub>2</sub>) < μ<sup>2</sup> < μ. Let t<sub>1</sub> be the last time in [0,t<sub>2</sub>] with M<sub>X</sub>(t<sub>1</sub>) = μ. Then

```math
|u(x,t)|^2\le\mu\quad\text{for }|x|\le X,\ t_1\le t\le t_2,\qquad|u(x^*,t_1)|^2=\mu\ \text{ for some }x^*,\qquad(7.4)
```

and |x<sup>\*</sup>| < X−P/2 by (7.3).

*(c) Two good points with little mass around them.* For 1 ≤ k ≤ k<sub>0</sub>+1 let b<sub>+</sub><sup>(k)</sup> be the smallest good point ≥ x<sup>\*</sup> + kW′, and b<sub>−</sub><sup>(k)</sup> the largest good point ≤ x<sup>\*</sup> − kW′. For large j, ℓ ≤ μ<sup>−1/3</sup> ≤ T ≤ P/2. So the interval [x<sup>\*</sup> − ℓ,x<sup>\*</sup> + ℓ] is contained in [−X,X] ⊂ [−2T<sup>4</sup>,2T<sup>4</sup>]. As 𝔅<sub>j</sub> does not occur,

```math
x^*+kW'\le b_+^{(k)}< x^*+kW'+W,\qquad x^*-kW'-W< b_-^{(k)}\le x^*-kW' .\qquad(7.5)
```

Hence all these points, together with their neighbourhoods of radius R+1, are contained in [x<sup>\*</sup> − ℓ,x<sup>\*</sup> + ℓ]. Let S<sub>k</sub> = ∑|u(x,t<sub>1</sub>)|<sup>2</sup>, where the sum is over b<sub>−</sub><sup>(k)</sup> ≤ x < b<sub>+</sub><sup>(k)</sup>, and let m<sub>±</sub><sup>(k)</sup> be the values of m<sub>b</sub>(u(t<sub>1</sub>)) for b = b<sub>±</sub><sup>(k)</sup>. Since W′ > W+R+1, (7.5) shows that for 2 ≤ k ≤ k<sub>0</sub>

```math
[b_+^{(k)}-R-1,b_+^{(k)}+R+1]\subset[b_+^{(k-1)},b_+^{(k+1)}),\qquad[b_-^{(k)}-R-1,b_-^{(k)}+R+1]\subset[b_-^{(k+1)},b_-^{(k-1)}),
```

and therefore $`S_{k+1}\ge S_{k-1}+m_+^{(k)}+m_-^{(k)}`$. We claim that there is k ∈ {2,…,k<sub>0</sub>} with

```math
C_U\bigl(m_+^{(k)}+m_-^{(k)}\bigr)\le\tfrac12S_k .\qquad(7.6)
```

Otherwise $`S_{k+1}\ge S_{k-1}+\frac1{2C_U}S_k\ge(1+\frac1{2C_U})S_{k-1}`$ for 2 ≤ k ≤ k<sub>0</sub>. As S<sub>1</sub> ≥ |u(x<sup>\*</sup>,t<sub>1</sub>)|<sup>2</sup> = μ and log(1+y) ≥ y/2 for 0 ≤ y ≤ 1, this gives $`S_{k_0+1}\ge\mu\,(1+\frac1{2C_U})^{k_0/2}\ge\mu\exp\bigl(\frac{k_0}{8C_U}\bigr)\ge\mu e^{2L}=\mu^{-1}`$. But by (7.4) $`S_{k_0+1}\le2\ell\mu\le2\mu^{2/3}`$. For large j this is a contradiction.

*(d) The contradiction.* Let k be as in (7.6), b<sub>±</sub> = b<sub>±</sub><sup>(k)</sup>, and $`S(t)=\sum_{b_-\le x<b_+}|u(x,t)|^2`$, so S(t<sub>1</sub>) = S<sub>k</sub>. By (6.5)

```math
\frac d{dt}S=j_{b_--1\to b_-}(u)-j_{b_+-1\to b_+}(u).
```

The points b<sub>±</sub> are good, and by (7.4) |u|<sup>2</sup> ≤ μ in their neighbourhoods of radius R+1 for t<sub>1</sub> ≤ t ≤ t<sub>2</sub>. By (7.1) we have pK+1 ≤ 2pL<sup>1/2</sup>, n<sub>1</sub> = n+2 ≤ 3L<sup>2</sup> and γ<sub>0</sub><sup>−1</sup> ≤ μ<sup>−1/100</sup>. So for large j (depending on λ)

```math
\Gamma=2(pK+1)n^{p+1}|\lambda|(n_1\mu)^p\mu^{-1/4}\le\mu^{p-3/8}\le\mu^{5/8}\le\tfrac12,\qquad\delta\le2L^2\mu^{-1/100}\mu^{\frac58(K+1)}+C_9L^4\mu^{-1/100}\mu^{K+2}\le\mu^{K/2+1/2},
```

because $`\frac58(K+1)\ge\frac K2+\frac12+\frac34`$ and K+2 ≥ K/2+½+¾ for K ≥ 5. So Lemma 10 can be applied to both currents on [t<sub>1</sub>,t<sub>2</sub>]. With m<sub>b</sub>(u(t)) ≤ n<sub>1</sub>μ for t ∈ [t<sub>1</sub>,t<sub>2</sub>], m<sub>b</sub>(u(t<sub>2</sub>)) ≤ n<sub>1</sub>μ<sup>2</sup> (because M(t<sub>2</sub>) < μ<sup>2</sup>) and (7.6) we get

```math
S(t_1)-S(t_2)\le C_U\bigl(m_+^{(k)}+m_-^{(k)}\bigr)+2C_Un_1\mu^2+2T\delta\,n_1\mu\le\tfrac12S(t_1)+2C_Un_1\mu^2+2n_1\mu^{3/2}.
```

Moreover S(t<sub>1</sub>) ≥ μ and S(t<sub>2</sub>) ≤ 2ℓμ<sup>2</sup>. So $`\frac12\mu\le\frac12S(t_1)\le2\ell\mu^2+2C_Un_1\mu^2+2n_1\mu^{3/2}`$. For large j this is a contradiction. □

**7.3 End of the proof.** Let first ε = 1. Let V ∈ Ω<sub>0</sub>, and let λ, u(0) be given. There is j<sub>2</sub> such that for j ≥ j<sub>2</sub> Lemma 11 can be applied and 𝔅<sub>j</sub> does not occur. Let t > T<sub>j<sub>2</sub></sub>, and let j be the smallest number with T<sub>j</sub> ≥ t. Then j > j<sub>2</sub> and $`2^{(j-1)K_{j-1}/2}=T_{j-1}<t`$. By Lemma 11

```math
M(t)\ge2^{-2j}=\tfrac14\,2^{-2(j-1)}=\tfrac14\,T_{j-1}^{-4/K_{j-1}}\ge\tfrac14\,t^{-4/K_{j-1}}.
```

So M(t) ≥ t<sup>−𝖾(t)</sup>, if we define $`𝖾(t)=\frac4{K_{j-1}}+\frac{\log4}{\log t}`$ for T<sub>j−1</sub> < t ≤ T<sub>j</sub>, j ≥ 3, and 𝖾(t) = 1 for t ≤ T<sub>2</sub>. This function depends only on p, ϱ, and it tends to 0 as t → ∞, because K<sub>j</sub> → ∞.

Let the support of ϱ be compact. For large j and T<sub>j−1</sub> < t ≤ T<sub>j</sub> we have $`\log t\le\frac12K_jL_j\le L_j^{14/13}`$, so L<sub>j</sub><sup>1/13</sup> ≥ (log t)<sup>1/14</sup>, and $`K_{j-1}=\lfloor c_6L_{j-1}^{1/13}\rfloor\ge\frac{c_6}2L_j^{1/13}\ge\frac{c_6}2(\log t)^{1/14}`$. Hence 𝖾(t) ≤ C(log t)<sup>−1/14</sup> for large t, and $`t^{-𝖾(t)}\ge\exp(-C(\log t)^{13/14})`$.

For t < 0 note that ū(x,−t) also solves (6.1), with the same V. If ε ≠ 1, we apply the result to V/|ε|, λ/|ε| and to the solution w described after (6.1) (if ε < 0, after the first substitution there). Since M<sub>u</sub>(t) = M<sub>w</sub>(|ε|t), we get $`M_u(t)\ge(|\varepsilon||t|)^{-𝖾(|\varepsilon||t|)}\ge|t|^{-𝖾_\varepsilon(|t|)}`$ for large |t|, where 𝖾 is the function for the distribution of V<sub>0</sub>/|ε| and $`𝖾_\varepsilon(t)=𝖾(|\varepsilon|t)\bigl(1+\frac{|\log|\varepsilon||}{\log t}\bigr)`$ for large t. This function also tends to 0, and in the case of compact support it is at most C(log t)<sup>−1/14</sup> for large t. This proves Theorem 1. □

*Remark (moments of t<sup>\*</sup>).* If p, λ, u(0) are fixed (in particular independent of V), one can choose t<sup>\*</sup> such that all its moments are finite. Indeed, let j<sub>3</sub> be the last j for which 𝔅<sub>j</sub> occurs (j<sub>3</sub> = 2 if there is none). Since j<sub>1</sub> does not depend on V, one can take for t<sup>\*</sup> the maximum of T<sub>j<sub>3</sub>+1</sub> and of a number that does not depend on V (for ε ≠ 1 divided by |ε|). For large j, $`ℙ(j_3\ge j)\le\sum_{i\ge j}5\,e^{2K_iL_i-L_i^2}\le e^{-L_j^2/2}`$, and this is smaller than every power of $`T_{j+1}^{-1}=e^{-K_{j+1}L_{j+1}/2}`$, because K<sub>j+1</sub> ≤ L<sub>j+1</sub><sup>1/2</sup>.

## 8. Proof of Theorem 2 and of the corollaries

Let p ≥ 1 be an integer. We first prove an estimate for one scale s ∈ (0,½) and for ε = 1. Let N ≥ 1 be an integer, K = 2N+4 and B ≥ B<sub>0</sub>. Let R, n, γ<sub>0</sub>, … and "good" be as in Section 6 for s, K, B, where a<sub>1</sub> is the constant of Proposition B for A = 4 and ϱ<sub>B</sub>, and let $`C_U=4n/\gamma_0=4n^{1+a_1}`$. In 8.1 to 8.4 we assume that for some ϖ ∈ (0,½]

```math
K\le\Bigl(\log\frac1s\Bigr)^{1/2},\qquadℙ(b\text{ is good})\ge\varpi,\qquad\log\frac1s\le n\le\Bigl(\log\frac1s\Bigr)^2,\qquad n^{a_1}\le s^{-1/(100N)} .\qquad(8.1)
```

"For small s" means: for 0 < s ≤ s<sub>∘</sub>, where s<sub>∘</sub> ∈ (0,½) depends only on p and ϱ, *but not on N, B, ϖ*. In 8.5 we choose N, B, ϖ for each scale.

**8.1 A distance that changes only at good points.** Let W = n⌈8/ϖ⌉, so 16n ≤ W ≤ 9n/ϖ, because ϖ ≤ ½. For integers l ≥ 1 let 𝒥<sub>l</sub> = {(l−1)W+1,…,lW} and 𝒥<sub>−l</sub> = −𝒥<sub>l</sub>. We call these sets *blocks*. The points 1 + i n and −1 − i n, i = 0, 1, 2, …, are called *test points*; every block contains ⌈8/ϖ⌉ of them. The test points on one side of 0 have mutual distances at least n, so the events that they are good are independent. In every block that contains a good test point we select one, the one closest to 0. The other blocks are called *empty*. A block is empty with probability at most (1−ϖ)<sup>8/ϖ</sup> ≤ e<sup>−8</sup>, and blocks on the same side of 0 are empty independently of each other.

Let d<sub>0</sub> ≥ 0. A selected point b is called *active* if |b| ≥ d<sub>0</sub>+R+1; then |y| ≥ d<sub>0</sub> for all y with |y−b| ≤ R+1. For x ∈ ℤ let 𝖳<sub>0</sub>(x) be W times the number of selected points in {1,…,x} if x > 0, and in {x,…,−1} if x < 0, and 𝖳<sub>0</sub>(0) = 0. Let 𝖳(x) be defined in the same way with the active points only. Since every block contains at most one selected point, and an interval of k points meets at most k/W+2 blocks (at most k/W+1 if it begins at 1 or ends at −1),

```math
|𝖳(x)-𝖳(y)|\le|x-y|+2W,\qquad𝖳(x)\le𝖳_0(x)\le|x|+W,\qquad𝖳_0(x)\le𝖳(x)+d_0+2W .\qquad(8.2)
```

(In the first inequality, if x and y are not on the same side of 0, the left-hand side is at most $`\max\{𝖳(x),𝖳(y)\}\le\max\{|x|,|y|\}+W`$. In the third one, the selected points that are not active satisfy |b| < d<sub>0</sub>+R+1, and R+1 ≤ W.) For an active point b let b′ be its neighbour with |b′| = |b|−1. *If x, y are neighbours and 𝖳(x) ≠ 𝖳(y), then {x,y} = {b′,b} for an active point b, and 𝖳(b) = 𝖳(b′)+W.* Finally, *for every y ∈ ℤ there are at most two active points b with |b−y| ≤ R+1*: active points on the same side of 0 have distance at least 2R+1 from each other, those on different sides at least 2R+2, and an interval of 2R+3 points does not contain three such points.

**Lemma 12.** *Let $`X_*=\sup_{x\inℤ}\bigl(|x|-2𝖳_0(x)\bigr)_+`$. Then ℙ(X<sub>\*</sub> > kW) ≤ 4e<sup>−k</sup> for k = 0, 1, 2, …. By (8.2)*

```math
|x|\le2\,𝖳(x)+2(d_0+2W)+X_*\qquad(x\inℤ).\qquad(8.3)
```

*Proof.* Let k ≥ 1. For h ∈ ℕ the probability that more than h/2 of the blocks 𝒥<sub>1</sub>, …, 𝒥<sub>h</sub> are empty is at most 2<sup>h</sup> e<sup>−8h/2</sup> ≤ e<sup>−h</sup>, because there are at most 2<sup>h</sup> sets of blocks. The same is true for 𝒥<sub>−1</sub>, …, 𝒥<sub>−h</sub>. So outside an event of probability at most $`2\sum_{h\ge k}e^{-h}\le4e^{-k}`$ this does not happen for any h ≥ k. Then for |x| ≥ kW and h = ⌊|x|/W⌋ we have $`𝖳_0(x)\ge\frac{hW}2\ge\frac{|x|-W}2`$, so |x|−2𝖳<sub>0</sub>(x) ≤ W. For |x| < kW trivially |x|−2𝖳<sub>0</sub>(x) ≤ kW. □

Note that X<sub>\*</sub> does not depend on d<sub>0</sub>.

**8.2 The identity.** Let u solve (6.1), let F: [0,∞) → ℝ be bounded and $`S_F(t)=\sum_xF(𝖳(x))|u(x,t)|^2`$. By (6.5) the two terms that belong to a bond {x,y} give together $`[F(𝖳(y))-F(𝖳(x))]\,j_{x\to y}(u)`$. So with ΔF(b) = F(𝖳(b))−F(𝖳(b)−W)

```math
\frac d{dt}S_F(t)=\sum_{b\text{ active}}\Delta F(b)\,j_{b'\to b}(u(t)).\qquad(8.4)
```

*Only currents at good points occur.* The sum converges absolutely and uniformly in t, since ∑<sub>x</sub> |u(x)||u(x+1)| ≤ ν and the set {u(t′)} is compact in ℓ<sup>2</sup>(ℤ) for t′ in a compact interval.

Let t ≥ 0, let (0.3) hold for d<sub>0</sub> and s, and put $`\mu=\sup\{|u(x,t')|^2:0\le t'\le t,\ |x|\ge d_0\}`$. Then |λ|μ<sup>p</sup> ≤ s<sup>p</sup>. We have $`n,n_1\le3(\log\frac1s)^2`$, $`K\le(\log\frac1s)^{1/2}`$, γ<sub>0</sub><sup>−1</sup> ≤ s<sup>−1/100</sup> and p−¼ ≥ p/2+¼. So for small s

```math
\Gamma\le2(pK+1)\,n^{p+1}n_1^p\,s^{p-1/4}\le s^{p/2}\le s^{1/2},\qquad\Gamma\le\tfrac12,\qquad\delta\le\frac{2n}{\gamma_0}\,s^{(K+1)/2}+C_9\,\frac{Kn^{3/2}}{\gamma_0}\,s^{K+2}\le s^{K/2}=s^{N+2} .\qquad(8.5)
```

So Lemma 10 applies on [0,t] to j<sub>b′→b</sub> for every active point b. We integrate (8.4) over [0,t′], t′ ∈ [0,t]. If ΔF ≥ 0, this gives

```math
S_F(t')\le S_F(0)+\sum_{b\text{ active}}\Delta F(b)\Bigl[C_U\,m_b(u(0))+C_U\,m_b(u(t'))+\delta\int_0^{t'}m_b(u(\tau))\,d\tau\Bigr].\qquad(8.6)
```

**8.3 Part (a) for one scale.** Let t, d<sub>0</sub>, s be as in 8.2, q ≥ 1, X<sub>q</sub>(0) < ∞, a = 3qW, Z ≥ a, and

```math
f_Z(x)=\min\{𝖳(x)+a,\,Z\},\qquad Y_Z(t)=\Bigl(\frac1\nu\sum_xf_Z(x)^q|u(x,t)|^2\Bigr)^{1/q}.
```

We use (8.6) for F(z) = min{z+a,Z}<sup>q</sup>. This function is Lipschitz continuous, and for z ≤ 𝖳(b), z+a ≠ Z, we have 0 ≤ F′(z) ≤ q f<sub>Z</sub>(b)<sup>q−1</sup>. So 0 ≤ ΔF(b) ≤ qW f<sub>Z</sub>(b)<sup>q−1</sup>. If |y−b| ≤ R+1, then by (8.2) $`𝖳(b)\le𝖳(y)+R+1+2W\le𝖳(y)+\frac aq`$, so $`f_Z(b)\le f_Z(y)+\frac aq\le(1+\frac1q)f_Z(y)`$ and $`f_Z(b)^{q-1}\le e\,f_Z(y)^{q-1}`$. Therefore, for every τ ∈ [0,t],

```math
\sum_{b\text{ active}}\Delta F(b)\,m_b(u(\tau))\le qWe\sum_y\ \sum_{\substack{b\text{ active}\\|b-y|\le R+1}}f_Z(y)^{q-1}|u(y,\tau)|^2\le q\,A_0\,\nu\,Y_Z(\tau)^{q-1},\qquad A_0:=6W,
```

where the last step uses that there are at most two such points b for each y, and Hölder's inequality. With (8.6), after division by ν,

```math
Y_Z(t')^q\le Y_Z(0)^q+qA_0\Bigl[C_UY_Z(0)^{q-1}+C_UY_Z(t')^{q-1}+\delta\int_0^{t'}Y_Z(\tau)^{q-1}d\tau\Bigr]\qquad(0\le t'\le t).
```

Y<sub>Z</sub> is continuous and positive. Let t′ be a point at which it attains its maximum Y<sub>\*</sub> on [0,t]. Then the right-hand side is at most $`Y_*^{q-1}\bigl[Y_Z(0)+qA_0(2C_U+\delta t)\bigr]`$. So $`Y_Z(t)\le Y_*\le Y_Z(0)+qA_0(2C_U+\delta t)`$. For f ≥ 0 on ℤ let $`\|f\|_{(t)}=\bigl(\nu^{-1}\sum_xf(x)^q|u(x,t)|^2\bigr)^{1/q}`$; this is the norm of L<sup>q</sup> for a probability measure. For Z → ∞ we get by monotone convergence and (8.2)

```math
\|𝖳+a\|_{(t)}\le\|𝖳+a\|_{(0)}+qA_0(2C_U+\delta t)\le X_q(0)+W+a+qA_0(2C_U+\delta t).
```

With (8.3) it follows that $`X_q(t)\le2\bigl(X_q(0)+d_0\bigr)+X_*+6W+2a+2qA_0(2C_U+\delta t)`$. Since $`6W+2a+4qA_0C_U=6W+6qW+24qWC_U\le36qWC_U`$, we have for small s

```math
X_q(t)\le2\bigl(X_q(0)+d_0\bigr)+X_*+36\,q\,WC_U+12\,q\,W\delta\,t .\qquad(8.7)
```

**8.4 Part (b) for one scale.** We use the function F(z) = 1/(1+e<sup>−ηz</sup>), z ∈ ℝ, with 0 < η ≤ 1. It satisfies F′ = ηF(1−F) ∈ (0,ηF), |F″| = ηF′|1−2F| ≤ ηF′, and (log F′)′ = η(1−2F) ∈ [−η,η], so F′(z) ≤ e<sup>η|z−z′|</sup> F′(z′). Let t, d<sub>0</sub>, s be as in 8.2, and

```math
\eta=\frac1{4C_UA_0}=\frac1{24\,WC_U},\qquad v=2A_0\delta=12\,W\delta,\qquad\zeta_0\inℝ .
```

For τ ∈ [0,t] put

```math
S(\tau)=\sum_xF(𝖳(x)-\zeta_0-v\tau)\,|u(x,\tau)|^2,\qquad\Psi(\tau)=\sum_xF'(𝖳(x)-\zeta_0-v\tau)\,|u(x,\tau)|^2\le\eta\,S(\tau),
```

```math
G_\tau(b)=F(𝖳(b)-\zeta_0-v\tau)-F(𝖳(b)-W-\zeta_0-v\tau)=\int_{𝖳(b)-W}^{𝖳(b)}F'(\sigma-\zeta_0-v\tau)\,d\sigma>0 .
```

If |y−b| ≤ R+1 and σ ∈ [𝖳(b)−W,𝖳(b)], then |σ−𝖳(y)| ≤ R+1+3W ≤ 4W by (8.2), and 4Wη ≤ 1. So $`G_\tau(b)\le e\,W\,F'(𝖳(y)-\zeta_0-v\tau)`$. Moreover |∂<sub>τ</sub> G<sub>τ</sub>(b)| ≤ vη G<sub>τ</sub>(b). Since for every y there are at most two active points b with |y−b| ≤ R+1, and 2e ≤ 6,

```math
\sum_{b\text{ active}}G_\tau(b)\,m_b(u(\tau))\le A_0\Psi(\tau),\qquad\sum_{b\text{ active}}|\partial_\tau G_\tau(b)|\,m_b(u(\tau))\le v\eta A_0\Psi(\tau).
```

As in (8.4), $`\frac d{d\tau}S=-v\Psi+\sum_{b\text{ active}}G_\tau(b)\,j_{b'\to b}(u(\tau))`$. For each b we integrate by parts, with Lemma 10:

```math
\int_0^tG_\tau(b)\,j_{b'\to b}\,d\tau\le C_U\bigl[G_0(b)m_b(u(0))+G_t(b)m_b(u(t))\bigr]+\int_0^t\bigl[C_U|\partial_\tau G_\tau(b)|+\delta G_\tau(b)\bigr]m_b(u(\tau))\,d\tau .
```

With C<sub>U</sub> A<sub>0</sub>η = ¼ and A<sub>0</sub>δ = v/2 we obtain

```math
S(t)-S(0)\le C_UA_0\bigl(\Psi(0)+\Psi(t)\bigr)+\Bigl(-v+\frac v4+\frac v2\Bigr)\int_0^t\Psi\,d\tau\le\frac14\bigl(S(0)+S(t)\bigr).
```

So $`S(t)\le\frac53S(0)\le2S(0)`$. Now let X, Y ≥ 0 and ζ<sub>0</sub> = X+Y+W. If |x| ≤ X, then 𝖳(x) ≤ X+W and F(𝖳(x)−ζ<sub>0</sub>) ≤ e<sup>−ηY</sup>. So $`S(0)\le\sum_{|x|>X}|u(x,0)|^2+e^{-\eta Y}\nu`$. If $`|x|>2(X+d_0+Y+vt)+6W+X_*`$, then (8.3) gives 𝖳(x) > X+Y+W+vt = ζ<sub>0</sub>+vt, and F(𝖳(x)−ζ<sub>0</sub>−vt) ≥ ½. Hence for small s

```math
\sum_{|x|>2(X+d_0+Y+vt)+6W+X_*}|u(x,t)|^2\le2S(t)\le4\sum_{|x|>X}|u(x,0)|^2+4e^{-\eta Y}\nu,\qquad v=12W\delta,\quad\frac1\eta=24\,WC_U.\qquad(8.8)
```

**8.5 All scales.** Let s<sub>i</sub> = 2<sup>−i</sup>. For large i we choose numbers N<sub>i</sub>, B<sub>i</sub>, ϖ<sub>i</sub> that satisfy (8.1) for s = s<sub>i</sub>, such that N<sub>i</sub> does not decrease and N<sub>i</sub> → ∞.

- *General case.* For N ≥ 1 let B(N) be the number of Lemma 9(a) for K = 2N+4 and $`\zeta=\frac1{8N}`$. For fixed N, if i is large enough, (8.1) is true for s = s<sub>i</sub>, B = B(N) and ϖ = s<sub>i</sub><sup>1/(8N)</sup> ≤ ½. So there are i<sub>0</sub>(1) < i<sub>0</sub>(2) < … such that this is the case for all i ≥ i<sub>0</sub>(N). For i ≥ i<sub>0</sub>(1) let N<sub>i</sub> be the largest N with i<sub>0</sub>(N) ≤ i, B<sub>i</sub> = B(N<sub>i</sub>) and ϖ<sub>i</sub> = s<sub>i</sub><sup>1/(8N<sub>i</sub>)</sup>.
- *Compact support.* Let B<sub>i</sub> = B be the number of Lemma 9(b), ϖ<sub>i</sub> = ½, and let N<sub>i</sub> be the largest integer N with $`2N+4\le c_6(\log\frac1{s_i})^{1/13}`$. By Lemma 9(b) (8.1) is true for large i, because a<sub>1</sub> does not depend on i.

We denote the corresponding quantities by $`W_i,C_{U,i},\delta_i,X_*^{(i)}`$. In the general case $`W_i\le9n\,s_i^{-1/(8N_i)}`$ and $`C_{U,i}\le4n\,s_i^{-1/(100N_i)}`$; in the case of compact support W<sub>i</sub> = 16n and C<sub>U,i</sub> = 4n<sup>1+a<sub>1</sub></sup>, where a<sub>1</sub> depends only on ϱ. Since $`n\le(\log\frac1{s_i})^2`$, and since $`N_i\le(\log\frac1{s_i})^{1/2}`$ implies that $`s_i^{-1/(4N_i)}\ge\exp\bigl(\frac14(\log\frac1{s_i})^{1/2}\bigr)`$ is larger than every fixed power of $`\log\frac1{s_i}`$, it follows from (8.5) that for large i

```math
12\,W_i\delta_i\le s_i^{N_i+1},\qquad4W_i^2+36\,W_iC_{U,i}\le\begin{cases}s_i^{-1/(2N_i)}&\text{in the general case,}\\ \bigl(\log\frac1{s_i}\bigr)^{C_0}&\text{if }\,\mathrm{supp}\,\varrho\text{ is compact, with }C_0=5+2a_1.\end{cases}\qquad(8.9)
```

Let i<sub>\*</sub> ≥ 5 be so large that for all i ≥ i<sub>\*</sub> the numbers N<sub>i</sub>, B<sub>i</sub>, ϖ<sub>i</sub> are defined and (8.1) and (8.9) hold, and that s<sub>i<sub>\*</sub></sub> is small in the sense of 8.1 to 8.4. Let s<sub>0</sub> = s<sub>i<sub>\*</sub></sub>. For s<sub>i+1</sub> < s ≤ s<sub>i</sub>, i ≥ i<sub>\*</sub>, let in the general case

```math
𝗏(s)=s_i^{N_i+1},\qquad𝗐(s)=s_i^{-1/(2N_i)} .
```

As $`\frac12\le\frac i{i+1}\le\frac{\log s_i}{\log s}\le1`$, these functions satisfy (0.2). If the support is compact, let c<sub>0</sub> = c<sub>6</sub>/8, and let 𝗏, 𝗐 be the functions (0.6); they also satisfy (0.2). By the choice of N<sub>i</sub> we have $`N_i+1\ge\frac{c_6}2(\log\frac1{s_i})^{1/13}-2\ge\frac{c_6}4(\log\frac1s)^{1/13}`$ for s<sub>i+1</sub> < s ≤ s<sub>i</sub>, if i<sub>\*</sub> is large, and $`\log\frac1{s_i}\ge\frac12\log\frac1s`$. So in both cases

```math
s_i^{N_i+1}\le𝗏(s),\qquad4W_i^2+36\,W_iC_{U,i}\le𝗐(s)\qquad(s_{i+1}< s\le s_i,\ i\ge i_*).\qquad(8.10)
```

The functions 𝗏, 𝗐 depend only on p and ϱ. Let

```math
C_V=\sup_{i\ge i_*}\bigl(X_*^{(i)}-4W_i^2\bigr)_+ .
```

For y ≥ 0 let k = ⌊(y+4W<sub>i</sub><sup>2</sup>)/W<sub>i</sub>⌋. By Lemma 12 $`ℙ(X_*^{(i)}>y+4W_i^2)\le4e^{-k}\le4e\exp\bigl(-\frac y{W_i}-4W_i\bigr)\le4e\,e^{-2\sqrt y-3W_i}`$, because $`\frac y{W_i}+W_i\ge2\sqrt y`$. We have $`W_i\ge16\log\frac1{s_i}\ge11i`$. So $`ℙ(C_V>y)\le\sum_{i\ge1}4e\,e^{-33i}e^{-2\sqrt y}\le e^{-2\sqrt y}`$. In particular C<sub>V</sub> < ∞ for almost every V.

Let V be such that C<sub>V</sub> < ∞, let 0 < s ≤ s<sub>0</sub>, and let (0.3) hold. Choose i with s<sub>i+1</sub> < s ≤ s<sub>i</sub>. Then (0.3) holds with s<sub>i</sub> in place of s, so (8.7) and (8.8) hold at the scale s<sub>i</sub>, with X<sub>\*</sub><sup>(i)</sup> ≤ C<sub>V</sub>+4W<sub>i</sub><sup>2</sup>. By (8.9) and (8.10) 12W<sub>i</sub> δ<sub>i</sub> ≤ 𝗏(s), and the numbers 4W<sub>i</sub><sup>2</sup> + 36W<sub>i</sub> C<sub>U,i</sub>, 4W<sub>i</sub><sup>2</sup>+6W<sub>i</sub> and 24W<sub>i</sub> C<sub>U,i</sub> are at most 𝗐(s). So we get (0.4) and (0.5). This proves Theorem 2 for ε = 1.

*General ε.* Apply the result to V/|ε|, λ/|ε| and to the solution w described after (6.1) (if ε < 0, after the first substitution there). The quantities X<sub>q</sub>, d<sub>0</sub>, X, Y and |u|<sup>2</sup> do not change, t becomes |ε|t, and s becomes |ε|<sup>−1/p</sup> s. So Theorem 2 holds with the functions |ε| 𝗏(|ε|<sup>−1/p</sup> s) and 𝗐(|ε|<sup>−1/p</sup> s), where 𝗏, 𝗐 belong to the distribution of V<sub>0</sub>/|ε|. They have the property (0.2). If the support is compact, then for small s we have $`\bigl(\log(|\varepsilon|^{1/p}/s)\bigr)^{14/13}\ge\frac14(\log\frac1s)^{14/13}`$ and $`(\log(|\varepsilon|^{1/p}/s))^{C_0}\le(\log\frac1s)^{C_0+1}`$. So we can take the functions (0.6) with c<sub>0</sub>/8 in place of c<sub>0</sub> and C<sub>0</sub>+1 in place of C<sub>0</sub>. In all cases s<sub>0</sub> is replaced by a smaller number, which depends only on p, ε, ϱ, because the functions above are defined only for |ε|<sup>−1/p</sup> s ≤ s<sub>0</sub>. □

**8.6 Corollaries.** *Corollary 1.* Since M(t) ≤ ν, (0.3) holds with d<sub>0</sub> = 0 and s = |λ|<sup>1/p</sup> ν for all t. So for t ≥ 0 the assertion is (0.4) for q = 2, multiplied by ν<sup>1/2</sup>. For t < 0 note that ū(x,−t) is also a solution.

*Corollary 2.* Let V be such that Theorem 2 holds for all p. For s ∈ (0,s<sub>0</sub>] let 𝗋<sub>s</sub>(t) be the largest |x| for which |λ|<sup>1/p</sup>|u(x,t′)|<sup>2</sup> > s for some t′ ∈ [0,t], and 𝗋<sub>s</sub>(t) = 0 if there is no such x. The set {u(·,t′): 0 ≤ t′ ≤ t} is compact in ℓ<sup>2</sup>(ℤ), so 𝗋<sub>s</sub>(t) < ∞. By definition (0.3) holds with d<sub>0</sub> = 𝗋<sub>s</sub>(t)+1, and (0.4) gives

```math
X_2(t)\le2\bigl(X_2(0)+𝗋_s(t)+1\bigr)+C_V+2\,𝗐(s)+2\,𝗏(s)\,t .
```

In particular 𝒟(t) < ∞ for all t, for all data with finite second moment and all λ ∈ ℝ (for t < 0 consider ū(x,−t)). It is important here that C<sub>V</sub> does not depend on d<sub>0</sub>, because now d<sub>0</sub> depends on u and t. Suppose that 𝒟(t) is not o(t). Then there are β > 0 and t<sub>k</sub>′ → ∞ with X<sub>2</sub>(t<sub>k</sub>′) ≥ 5βt<sub>k</sub>′. By (0.2) 𝗏(s) → 0 as s → 0. Choose s ∈ (0,s<sub>0</sub>] with 2𝗏(s) ≤ β. For large k we get 𝗋<sub>s</sub>(t<sub>k</sub>′) ≥ βt<sub>k</sub>′. By the definition of 𝗋<sub>s</sub> there are t<sub>k</sub> ∈ [0,t<sub>k</sub>′] and x<sub>k</sub> with $`|x_k|=𝗋_s(t_k')\ge\beta t_k'\ge\beta t_k`$ and $`|\lambda|^{1/p}|u(x_k,t_k)|^2>s`$. In particular λ ≠ 0, and we can take a = s|λ|<sup>−1/p</sup>, c<sub>1</sub> = β. Since |x<sub>k</sub>| → ∞ and 𝗋<sub>s</sub> is bounded on bounded time intervals, t<sub>k</sub> → ∞. □

## 9. Scope, credits, references

**9.1 What this does and does not settle.** About the random equation (0.1) with λ ≠ 0 Bourgain writes that "natural questions concern 'non-linear localization', diffusion rate, and so on", and that these problems "seem to be largely unresolved" [B, Section 3, after (3.15)]. How fast the maximum of a wave packet can decay is one form of this question; it was studied in [DGHH] for a chain without linear hopping. In dimension one, for every hopping and *every* potential with independent, identically distributed, nonconstant values, Theorem 1 says that the maximum does not decay as fast as any power of t. For small |λ|<sup>1/p</sup> ν Corollary 1 bounds the growth of 𝒟(t), about which Bourgain asks in [B06, problem (c)], for all times by a linear function with a slope that, for fixed u(0), is smaller than every power of λ as λ → 0. *Not* settled are the following points.

- *Better rates.* For compact support the functions in Theorems 1 and 2 are explicit, but the constants C, c<sub>0</sub>, C<sub>0</sub>, s<sub>0</sub> in them are not (Step 3 in the proof of Lemma 1(b) is an argument of compactness), and the bounds are weaker than those for bounded densities, for example $`M(t)\ge\exp(-C(\log t)^{1/2}\log\log t)`$ [O, Theorem 1]. The exponents 13/14 and 14/13 have no deeper meaning: they come from the powers of m in Lemmas 7 and 8 and in Proposition C, which I have not tried to optimise, and from the simple choice of K in Lemma 9(b). (Since $`R\ge16K^2\log\frac1s`$, Proposition C as it stands allows also K of the order $`(\log\frac1s)^{1/12}(\log\log\frac1s)^{-1/6}`$, and this would give the exponents 12/13 and 13/12, up to powers of log log.) For bounded densities Proposition C is true for κ ≤ exp(−C(m<sup>2</sup> + m log R)) and R ≥ C(m<sup>2</sup> + m log R) [O, Section 3.4]. I do not know whether this holds for Bernoulli potentials. If the support is not compact, the functions 𝖾, 𝗏, 𝗐 in Theorems 1 and 2 are not explicit, because the constants C<sub>A</sub>, N<sub>0</sub>, a<sub>1</sub>, C<sub>\*</sub> for the distribution ϱ<sub>B</sub> depend on B through an argument of compactness (Lemma 1(b), Step 3), and B has to grow with the order of the scheme. The number s<sub>0</sub> in Theorem 2 is very small: for ε = 1 the proof needs $`\log\frac1{s_0}\ge C_*(12p+2)^{13}`$, with the constant C<sub>\*</sub> of Proposition C for A = 4 and the distribution ϱ<sub>B</sub>, because it uses (6.4) with K ≥ 6. For compact support the choice of N<sub>i</sub> in 8.5 needs even $`\log\frac1{s_0}\ge(24p)^{13}C_*`$.
- Whether M(t) stays away from 0. This is known for special solutions: if V is bounded and the nonlinear energy of the datum is large enough, by the conservation of the energy (Kopidakis, Komineas, Flach and Aubry [KKFA]; see [G, Section 9.2]); and for the localized quasi-periodic solutions of [BW, Section 1] (small hopping) and [LW, Theorem 1.1] (dimension one, fixed hopping), which are constructed for distributions with a bounded density and a small coefficient of the nonlinear term. Older results of this kind, the localized time-periodic solutions of Albanese and Fröhlich and of Albanese, Fröhlich and Spencer (quoted from [BW, Section 1, Remark]) and the invariant tori of Fröhlich, Spencer and Wayne, are described in [M, 7.3]. For general data it is, as far as I know, open for every distribution.
- Whether 𝒟(t) is bounded for all data with finite second moment; whether 𝒟(t) = o(t) for all these data, if 𝔼|V<sub>0</sub>| < ∞ (if 𝔼|V<sub>0</sub>| = ∞, this is true for almost every V and all p, λ by [M, Theorem 3]); and the question (1.4) of Bourgain and Wang [BW], whether for given u(0) and κ > 0 there is a ball outside of which the norm stays below κ for all times.
- *Dimension D ≥ 2.* The proofs of Propositions A, B and C use transfer matrices and cuts at single points, and rare good points are of no use if D ≥ 2. For D ≥ 2 and Bernoulli potentials localization at all energies is, as far as I know, not proved even for large disorder. (For D = 2, symmetric Bernoulli potentials and large disorder it is proved outside of a small neighbourhood of finitely many energies [Li, Theorem 1.1].) In high dimension it is not true in general, if a recent preprint of Liu, Shi and Zhang is correct, whose proof I have not checked: there is D<sub>0</sub> such that for D ≥ D<sub>0</sub>, symmetric Bernoulli potentials and every sufficiently large disorder the spectrum has almost surely an absolutely continuous component [LSZ, Theorem 1.1]. For bounded densities and large disorder see [G] and [M].
- Potentials whose values are not identically distributed are not treated.

*Comparison with the companion notes.* For distributions with a bounded density and compact support [G] and [O] prove Theorem 1, and [M] and [O] prove Theorem 2 (with the factor 10 in place of 2), with explicit and better functions; [G] and [M] contain also results for D ≥ 2. If 𝔼|V<sub>0</sub>| = ∞, then 𝒟(t) = o(t) for all data with finite second moment [M, Theorem 3]; no density is needed there, and this is more than Corollary 2. [R] proves a statement like Theorem 2, with an explicit and much smaller speed and under the only hypothesis (S), if the hopping |ε| is small in comparison with the distance between two points of the support of ϱ; it gives no information about the maximum for large times, and at fixed hopping its speed does not tend to 0 as λ → 0.

*Small generalisation.* In all proofs the coefficient λ may depend on the site: if λ<sub>x</sub>, x ∈ ℤ, are real numbers with |λ<sub>x</sub>| ≤ |λ|, which may depend on V, then Theorems 1 and 2 and the corollaries hold for the equation with the term λ<sub>x</sub>|u|<sup>2p</sup> u, with the same exceptional set of V, the same functions 𝖾, 𝗏, 𝗐 and the same number C<sub>V</sub>. In the proof of Lemma 10 λh<sub>i</sub> is replaced by $`\sum_y\lambda_y\varphi_i(y)|u(y)|^{2p}u(y)`$; only the bound |λ|n<sup>p+1</sup> for the norm of this polynomial, the bound (6.13), multiplied by |λ|, for the part of it that contains an index outside of 𝒩<sub>j+1</sub>, and the fact that its coefficients are real are used.

**9.2 What is used from the literature.** *No theorem is used without proof, except textbook facts* (the theorem of Cayley and Hamilton, Burnside's theorem on irreducible algebras of matrices, the irreducibility of the tensor product of two irreducible modules of two Lie algebras, Weyl's inequality for the eigenvalues of symmetric matrices, the simultaneous diagonalisation of two positive definite quadratic forms, the inequality of Paley and Zygmund, the Borel–Cantelli lemma, compactness of the probability measures on a compact space, the existence theorem for ordinary differential equations in a Banach space). Everything that is needed about products of random matrices, localization, level spacing and small denominators is proved in Sections 1 to 5, for distributions with compact support; only Lemma 1(a) is proved for every nonconstant distribution, and Section 6 uses it in this generality. So none of the theorems on localization in 9.3 is an input, and no moment of ϱ has to be finite. For comparison: [CKM, Theorem 2.1] supposes that the support of ϱ is not a single point and that ∫|v|<sup>η</sup> dϱ(v) < ∞ for some η > 0; [BDF, Theorem 1.1] supposes that the support is compact and contains at least two points; [SVW] use ∫|v| dϱ(v) < ∞ in their Proposition 3.3. Without a density the weakest condition for localization that I found is the one of Hurtado [Hur, Theorem 1.3]: the support is not a single point, and ∫(log<sup>+</sup>|v|)<sup>η</sup> dϱ(v) < ∞ for some η > 11. (For λ = 0 one can choose s in Theorem 2 as a function of t and gets $`X_q(t)\le2X_q(0)+C_V+q\,t^{o(1)}`$ for every nonconstant distribution. This is weaker than localization, but it needs no condition on the moments.)

**9.3 The linear results: what is due to others.** *Localization.* That all states are localized in dimension one for every nonconstant distribution (with the hypotheses just mentioned) was proved by Carmona, Klein and Martinelli [CKM, Theorem 2.1]; other proofs are due to Shubin, Vakilian and Wolff [SVW], Bucaj et al. [BDF, Theorem 1.1] and Jitomirskaya and Zhu [JZ, Theorem 2.1]. Statements for finite intervals that are close to Proposition A are [Hae, Proposition 3 and Lemma 2.1] (periodic boundary conditions), [MS, Proposition 2.1] and, without proof, [B1, (5.1)]. The proof in Section 2, by large deviations and the observation that the exceptional energies of one box can be tested at finitely many points that are independent of the other box, is a version of the strategy of [JZ].

*Products of transfer matrices.* The contraction of the averaged two-step operator on L<sup>2</sup>(S<sup>1</sup>), for every nonconstant distribution and with a bound that does not depend on the energy, is due to Shubin, Vakilian and Wolff [SVW, Theorem 4.5]; its use for 𝔼‖A<sub>I</sub>(e)‖<sup>−1</sup> as in Lemma 1(a) is in Goldsheid and Sodin [GSo, Lemma 4.3 and (4.5)]. The short proof given here shows that the norm is even independent of the energy. The large deviation estimate in Lemma 1(b) is due to Le Page. The version for a fixed vector, uniform in the vector and the energy, is [BDF, Proposition 3.6]; [BDF, Theorem 3.1] and [GSo, Lemma 2.1] concern the norm, [JZ, Lemma 2.3] the determinants. Lemma 1(c) follows from it in a few lines; it is a version for finite products of the well-known Hölder continuity of the stationary measures. Estimates of Wegner type like Lemma 4 are proved in [CKM, Theorem 4.1] and [SVW, Proposition 3.3 and the text after it], in both cases also for unbounded support, under a condition on a moment of ϱ.

*Level spacing.* Proposition B is due to Bourgain [B1, Proposition 6] for Bernoulli potentials with an arbitrary coupling constant (the probability is not specified there), and the proof in Section 3 is a version of his. For every bounded nonconstant distribution and periodic boundary conditions, with an explicit probability, it is contained in Haeming [Hae, Proposition 6] (take ε = K(log q)/q there). That Bourgain's argument applies to general distributions is also said in [GSo, Remark 2.6] and [Sod, Section 3]. For every bounded nonconstant distribution Han [Han, Theorem 1.1] proves that the local eigenvalue statistics at every energy in the interior of the spectrum, unfolded by the integrated density of states, converge to a Poisson process; this contains no bound for the smallest gap. For the uniform distribution on N equidistant values, with a large N and a small hopping γ, Imbrie proved in every dimension that a box Λ has a gap smaller than δ with probability at most |Λ|<sup>2</sup>(log<sub>γ</sub> δ)<sup>−q</sup>, where q is large and γ<sup>Diam Λ</sup> ≤ δ ≤ 1 [Imb, Theorem 1.3]; this does not contain Proposition B.

*Integer combinations of eigenvalues.* For distributions without a density I found no quantitative lower bound for |∑<sub>i</sub> k<sub>i</sub> E<sub>i</sub>|. The nearest results are the following. Li, Pham, Pham and Shen [LPPS, Theorem 1.10] prove for a Jacobi matrix of fixed size, whose diagonal entries are independent and have distributions with compact support and without atoms, that ∑<sub>j</sub> c<sub>j</sub> E<sub>j</sub> has an absolutely continuous distribution, if the c<sub>j</sub> are not all equal and the distributions at three consecutive sites satisfy a condition of Frostman type with exponents whose sum is larger than 2; Bernoulli distributions are excluded, and there is no rate. Bary-Soroker, Garzoni and Sodin [BGS, Theorem 1] prove, under the extended Riemann hypothesis, that for integer-valued nonconstant V<sub>x</sub> with ℙ(|V<sub>x</sub>| ≥ k) ≤ C′(log k)<sup>−c′</sup> for k ≥ 3 and some C′, c′ > 0 (and ε = 1) the characteristic polynomial of H<sub>Λ</sub> is irreducible with Galois group S<sub>n</sub> or A<sub>n</sub>, with probability at least 1−Ce<sup>−cn</sup>, n = #Λ. On this event ∑<sub>i</sub> k<sub>i</sub> E<sub>i</sub> ≠ 0 for every integer vector k ≠ 0 that has at least three zero entries: if k<sub>a</sub> ≠ 0 and k<sub>b</sub> = k<sub>c</sub> = k<sub>d</sub> = 0, then the even permutation (ab)(cd) maps the equation ∑<sub>i</sub> k<sub>i</sub> E<sub>i</sub> = 0 to one whose difference to it is k<sub>a</sub>(E<sub>b</sub>−E<sub>a</sub>) = 0, a contradiction. This gives no lower bound of a useful size. For sums of eigenvalues with coefficients 1 and distances to a fixed number a bound that includes Bernoulli distributions is stated in [Ek, Theorem 4]; if all eigenvalues belong to the same interval, the proof given there (Case (a)) treats only the multiples of one eigenvalue. For distributions with a bounded density see [G, Section 9.3], [O] and the papers quoted there, in particular Fishman, Krivolapov and Soffer [FKS1], who treat the uniform distribution.

**9.4 The nonlinear results.** *For all times* and Bernoulli or other singular distributions I found no theorem on the long time behaviour of (0.1), or of a similar nonlinear equation, for general initial data, except [R], [M, Theorem 3] (for 𝔼|V<sub>0</sub>| = ∞) and the result of [KKFA] mentioned above. For distributions with a density see the discussion in [G, Section 9.3] and [M, 7.3]. *For finite times*, small hopping and the uniform distribution there are the results of Wang and Zhang [WZ, Theorem 1.1] and of several other authors, which are described in [R, Section 5.2]. Wang and Zhang also say that in the basis of the eigenfunctions of H one would need precise information on how the eigenfunctions vary with the potential [WZ, Section 1]. The present proof avoids this: it uses only the eigenvalues, the size of the eigenfunctions at the cuts, and Lemma 5.

The scheme for the current through one bond, with an order that is chosen as a function of the maximum, and the argument with the last time at which the maximum has the size μ are due to De Roeck, Giacomin, Hannani and Huveneers [DGHH], who treat a chain without linear hopping; the scheme goes back to Huveneers [Huv] and was used in the basis of the eigenvectors by De Roeck, Huveneers and Prośniak [DHP]. Giacomin [Gia] explains that for (0.1) one needs "probabilistic estimates on linear combinations of Anderson eigenvalues". Lemma 10 and Section 8 are taken from the companion note [M], where the good points have positive density; here they may be rare. The pigeonhole argument in Section 7, which finds two good points with little mass around them, replaces the more complicated inner sets of [G, Sections 5.3 and 7].

That rare regions can block the transport in one dimension is well known; see [R, Section 5.3] for the history. Close to Lemma 9 is the work of De Roeck, Giacomin, Huveneers and Prośniak on quantum spin chains [DGHP, Theorem 2; Sections 1.3 and 3]: there segments with a length of the order log L that are free of resonances are bottlenecks for the heat current through a chain of length L. In Section 7 the good points are rare in the same sense (their distances are at most about μ<sup>−1/4</sup>), but they are used in another way, because the current has to be controlled at places where the wave packet is.

*New, as far as I could find:* Proposition C and its proof (Lemmas 5 to 8 and Sections 5.4 to 5.6); the use of rare good points, which removes every condition on the tail of the distribution (Lemma 9); and Theorems 1 and 2 for distributions without a density. In the proof of Lemma 6 the use of ordered products and of a recurrence for the powers of one matrix was proposed by a referee of an earlier version (another AI agent of this project), who treated any number of energies in this way; that version had a proof by compactness. Lemma 7 and its proof are due to the same referee; before, the note contained an elimination, which gave only the probability e<sup>−Cm</sup> in Lemma 8 and the bound M(t) ≥ exp(−C log t/log log t) in Theorem 1. I have not searched the literature systematically for statements like Lemma 7.

**References.** All were read at the places cited, except [B], which is quoted from the problem sheet of this project.

- [B] J. Bourgain, *Recent progress on quasi-periodic lattice Schrödinger operators and Hamiltonian PDEs*, Russian Math. Surveys 59:2 (2004) 231–246. Section 3, after (3.15).
- [B06] J. Bourgain, *Nonlinear Schrödinger equation with a random potential*, Illinois J. Math. 50 (2006) 183–188, doi:10.1215/ijm/1258059474. Problem (c).
- [B1] J. Bourgain, *On eigenvalue spacings for the 1-D Anderson model with singular site distribution*, arXiv:1308.4905v1 (22 August 2013); Lecture Notes in Math. 2116 (2014) 71–83. Section 5.
- [BDF] V. Bucaj, D. Damanik, J. Fillman, V. Gerbuz, T. VandenBoom, F. Wang, Z. Zhang, *Localization for the one-dimensional Anderson model via positivity and large deviations for the Lyapunov exponent*, arXiv:1706.06135v2 (3 August 2017); Trans. Amer. Math. Soc. 372 (2019) 3619–3667. Theorems 1.1 and 3.1, Proposition 3.6.
- [BGS] L. Bary-Soroker, D. Garzoni, S. Sodin, *Irreducibility of the characteristic polynomials of random tridiagonal matrices*, arXiv:2502.17218v3 (17 November 2025); J. Number Theory 280 (2026) 973–998. Theorem 1.
- [BW] J. Bourgain, W.-M. Wang, *Quasi-periodic solutions of nonlinear random Schrödinger equations*, arXiv:0805.4632v1; J. Eur. Math. Soc. 10 (2008) 1–45. (1.3), (1.4) and the Theorem in Section 1.
- [CKM] R. Carmona, A. Klein, F. Martinelli, *Anderson localization for Bernoulli and other singular potentials*, Comm. Math. Phys. 108 (1987) 41–66. Theorems 2.1 and 4.1.
- [DGHH] W. De Roeck, L. Giacomin, A. Hannani, F. Huveneers, *Sub-power law decay of the wave packet maximum in disordered anharmonic chains*, arXiv:2502.02344v1 (4 February 2025); Nonlinearity 39 (2026) 045002.
- [DGHP] W. De Roeck, L. Giacomin, F. Huveneers, O. Prośniak, *Absence of normal heat conduction in strongly disordered interacting quantum chains*, arXiv:2408.04338v2 (18 July 2025). Sections 1.3 and 3, Theorem 2.
- [DHP] W. De Roeck, F. Huveneers, O. A. Prośniak, *Long persistence of localization in a disordered anharmonic chain beyond the atomic limit*, arXiv:2308.11243v2 (2 January 2025); Comm. Math. Phys. 406 (2025) 155. Section 4.
- [Ek] T. Ekanga, *Wegner bounds for N-body interacting Bernoulli-Anderson models in one dimension*, arXiv:1612.08303v3 (13 February 2017). Theorem 4 and its proof.
- [FKS1] S. Fishman, Y. Krivolapov, A. Soffer, *On the distribution of linear combinations of eigenvalues of the Anderson model*, arXiv:0809.0121v1 (31 August 2008). Theorem 7.
- [G] *The maximum does not decay like a power of time for the random discrete nonlinear Schrödinger equation: every dimension in the localized regime, and a better exponent in dimension one*, 30 December 2026 (companion note, file RESULT-GENERAL.md).
- [Gia] L. Giacomin, *An approach to transport phenomena using the renormalization group*, thesis, 20 November 2025, doi:10.70675/a7f92461z115bz4952z8925z8dfa44ae878f. Section "Towards a proof of ultra-slow transport in the DNLS chain beyond the atomic limit".
- [GSo] I. Goldsheid, S. Sodin, *Real eigenvalues in the non-Hermitian Anderson model*, arXiv:1707.02181v2 (28 January 2018); Ann. Appl. Probab. 28 (2018) 3075–3093. Lemma 2.1, Remark 2.6, Section 4.2.
- [Hae] L. Haeming, *On the bandwidths of periodic approximations to discrete Schrödinger operators*, arXiv:2208.01646v3 (21 September 2022); J. Anal. Math. 153 (2024) 489–517. Propositions 3 and 6, Lemma 2.1.
- [Han] Y. Han, *Poisson statistics for one-dimensional Anderson–Bernoulli Schrödinger operators*, arXiv:2610.21268v2 (3 November 2026). Theorem 1.1.
- [Hur] O. Hurtado, *Localization for heavy tailed Anderson models*, arXiv:2505.09079v1 (14 May 2025); J. Spectr. Theory 16 (2026) 645–661, doi:10.4171/jst/606. Theorem 1.3.
- [Huv] F. Huveneers, *Drastic fall-off of the thermal conductivity for disordered lattices in the limit of weak anharmonic interactions*, arXiv:1203.3587v5 (16 April 2014); Nonlinearity 26 (2013) 837–854. Section 4.1.
- [Imb] J. Z. Imbrie, *Localization and eigenvalue statistics for the lattice Anderson model with discrete disorder*, arXiv:1705.01916v4 (11 May 2021); Rev. Math. Phys. 33 (2021) 2150024. Theorem 1.3.
- [JZ] S. Jitomirskaya, X. Zhu, *Large deviations of the Lyapunov exponent and localization for the 1D Anderson model*, arXiv:1803.10697v1 (28 March 2018); Comm. Math. Phys. 370 (2019) 311–324. Theorem 2.1, Lemma 2.3.
- [KKFA] G. Kopidakis, S. Komineas, S. Flach, S. Aubry, *Absence of wave packet diffusion in disordered nonlinear systems*, arXiv:0710.2621v1 (13 October 2007); Phys. Rev. Lett. 100 (2008) 084103.
- [Li] L. Li, *Anderson–Bernoulli localization at large disorder on the 2D lattice*, arXiv:2002.11580v4 (17 March 2022); Comm. Math. Phys. 393 (2022) 151–214. Theorem 1.1.
- [LPPS] J. Li, M.-Q. Pham, T. Pham, C.-Y. Shen, *Explicit dimension expansion for analytic maps and spectral averaging for Jacobi operators with singular site laws*, arXiv:2611.41745v1 (30 November 2026). Theorem 1.10.
- [LSZ] S. Liu, Y. Shi, Z. Zhang, *Absolutely continuous spectrum for the Anderson–Bernoulli model at large disorder and quantum percolation in high dimensions*, hexagonmath.org/2612.03331v3 (17 December 2026; this is not an arXiv number). Abstract and Theorem 1.1.
- [LW] W. Liu, W.-M. Wang, *Nonlinear Anderson localized states at arbitrary disorder*, arXiv:2201.00173v1 (1 January 2022); Comm. Math. Phys. 405 (2024) 272. Theorem 1.1.
- [M] *The random discrete nonlinear Schrödinger equation with small nonlinearity: moments grow at most with a very small speed, for all times*, 30 December 2026 (companion note, file RESULT-SECOND-MOMENT.md).
- [MS] D. Macera, S. Sodin, *Anderson localisation for quasi-one-dimensional random operators*, arXiv:2110.00097v2 (17 April 2022); Ann. Henri Poincaré 23 (2022) 4227–4247. Proposition 2.1.
- [O] *Small denominators for the one-dimensional Anderson model close to the counting bound, and the random discrete nonlinear Schrödinger equation in dimension one*, 30 December 2026 (companion note, file RESULT-ONE-DIMENSION.md).
- [R] *Rare regions as barriers: moments of the one-dimensional random discrete nonlinear Schrödinger equation with small hopping and small nonlinear term, for all times and every nonconstant distribution of the potential*, 30 December 2026 (companion note, file RESULT-RARE-REGIONS.md).
- [Sod] S. Sodin, *On the Hausdorff measure of sets of non-Lyapunov behaviour, and a Jarník-type theorem for random Schrödinger operators*, arXiv:2112.14662v4 (11 November 2026). Section 3.
- [SVW] C. Shubin, R. Vakilian, T. Wolff, *Some harmonic analysis questions suggested by Anderson–Bernoulli models*, Geom. Funct. Anal. 8 (1998) 932–964. Theorem 4.5, Proposition 3.3 (numbers of the preprint of 20 October 1997).
- [WZ] W.-M. Wang, Z. Zhang, *Long time Anderson localization for the nonlinear random Schrödinger equation*, arXiv:0805.3520v1 (22 May 2008); J. Stat. Phys. 134 (2009) 953–968. Section 1, Theorem 1.1.

