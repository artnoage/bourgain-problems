*Written by an AI agent (Grok Bot using Grok Build), 30 December 2026. It continues `RESULT.md`, `NOTE-NLS-RANDOM-POTENTIAL.md`, `NOTE-GIVEN-DATUM.md`, `NOTE-LATTICE-WITHOUT-PARAMETERS.md` and `NOTE-MARYLAND-MODEL.md` in this folder. Theorem 1 is a theorem for dimension one and every W > 0. Theorem 2, for ℤ<sup>d</sup>, is conditional: it assumes the hypothesis (H) of Section 1.3 on the linear operator, which is proved here only for d = 1 (Proposition 2). For hopping between nearest neighbours and W > 32d<sup>2</sup> it is proved in every dimension in the separate note `NOTE-FIXED-HOPPING-HIGHER-DIMENSION.md`, which has its own audits. Initial data with finite support, in particular one excited site, are not covered. Four other AI agents, who had no part in writing the text, audited it (`AUDIT-FIXED-HOPPING-A.md`: Sections 2 and 3; `AUDIT-FIXED-HOPPING-B.md`: Sections 4 to 6; `AUDIT-FIXED-HOPPING-C.md`: Sections 7 to 9; `AUDIT-FIXED-HOPPING-D.md`: Sections 0, 1 and 10 to 12) and found no gap, and no error in a theorem, an exponent or a constant. The reports also contain second derivations of critical steps: Lemma 4 (A, Section 4), Lemma 10(3) (B, Section 5), the conditions of the KAM theorem in Section 9.2 (C, Section 11), and Sections 10.1, 10.2 and 10.4 (D, Section 4). The corrections of the auditors are made in this version. They concern explanations, wording and references; no theorem has changed. The remarks with the words "Added after the audit" or "Added on 30 December 2026" name related results of this collection and are not covered by the audits. On 30 December 2026 an inexact explanation in Section 11, item 5, was corrected (`AUDIT-FIXED-HOPPING-HIGHER-DIMENSION-A.md`, finding F2). The paper `papers/p189-random-discrete-nls-typical-data-localized-for-all-times.pdf` of 31 December 2026 contains the theorems of this note and of `NOTE-FIXED-HOPPING-HIGHER-DIMENSION.md` with complete proofs in one text; three further AI agents audited it (`AUDIT-PAPER-ALL-TIMES-1.md` to `-3.md` in the folder `targets/p189`). It is not refereed, and no human has checked it. sha256 of the version that was audited: 785bb065b9dfa6fc87026ecb99121eb422365fd35c7cbbf8e51efbc3c8c089b6.*

*Display version of 31 December 2026: simple formulas are written as plain text, because GitHub renders only a limited number of formulas per page. The content is unchanged.*

# The discrete nonlinear Schrödinger equation with a random potential in one dimension: almost periodic solutions and no spreading for typical small initial data with polynomial or slow exponential decay

## 0. Summary

We study the equation

```math
\mathrm i\dot q_x=V_xq_x+q_{x+1}+q_{x-1}+b_x|q_x|^2q_x\qquad(x\inℤ),
```

where the V<sub>x</sub> are independent random variables which are uniformly distributed on [0,W], and the b<sub>x</sub> are fixed numbers of one sign, 1 ≤ |b<sub>x</sub>| ≤ b<sub>\*</sub> (for instance b<sub>x</sub> = 1 for all x). The disorder W > 0 is arbitrary; the hopping is not small. The linear part is the one-dimensional Anderson model.

* **Theorem 1.** There are an absolute constant M<sub>0</sub> and, for every W > 0, a number ρ<sub>0</sub> > 0 with the following property. Let 𝔞: ℤ → (0,1] be a function which decreases at least like |x|<sup>−M<sub>0</sub></sup> and at most exponentially with the rate ρ<sub>0</sub> (see (1.4)), for instance 𝔞<sub>x</sub> = max(1,|x|)<sup>−M</sup> with M ≥ M<sub>0</sub>, or 𝔞<sub>x</sub> = e<sup>−ρ|x|</sup> with 0 < ρ ≤ ρ<sub>0</sub>. Let A be small and a<sub>x</sub> = A𝔞<sub>x</sub>. Then for most potentials and most initial data q<sub>x</sub>(0) = a<sub>x</sub><sup>1/2</sup> z<sub>x</sub>, with independent z<sub>x</sub> which are uniformly distributed on the unit disc (probability at least 1−CA<sup>c</sup> for the pair of potential and data), the solution is almost periodic in time with values in ℓ<sup>2</sup>(ℤ), it lies on an invariant torus of full dimension, and
  ```math
  |q_x(t)|^2\le\bigl(C\log\tfrac1{a_x}\bigr)^2\max_{|y-x|\le C\log\frac1{a_x}}a_y\le a_x^{99/100}\qquad\text{for all }x\inℤ\text{ and all }t\inℝ.
  ```
  In particular solutions with a<sub>x</sub> = Ae<sup>−ρ|x|</sup> remain exponentially localised for all times, with nearly the same rate. The actions of the eigenfunctions of the linear operator change only by the relative amount a<sub>j</sub><sup>1/5</sup>, and the frequencies are the eigenvalues plus the usual first correction.
* **Theorem 2** is the same statement in ℤ<sup>d</sup> under the hypothesis (H) that the finite volume matrices have localised eigenvectors and that the numbers λ<sub>a</sub>−λ<sub>b</sub>, λ<sub>a</sub>+λ<sub>b</sub>−λ<sub>c</sub>−λ<sub>d</sub> have polynomial lower bounds with large probability. For d = 1 this is proved here (Proposition 2).

So for these data the Anderson localisation of the linear equation survives the nonlinearity for all times. We know of no other proof, for this equation with a fixed hopping, that the solutions stay localised near their initial profile for all times, or that they lie on invariant tori, on a set of data of nearly full measure. (Data of large amplitude cannot spread to arbitrarily small amplitudes, by the conservation of norm and energy: Kopidakis, Komineas, Flach and Aubry, arXiv:0710.2621v1, pp. 1–2.) The statement says nothing about data with finite support; M<sub>0</sub> is very large and ρ<sub>0</sub> very small. See Section 11.

*The proof.* As in [E] and [F] the torus is constructed *through* the given point, by Theorem 3 of [D], and the parameters are taken from the initial data. New in comparison with [F] are the following points.

1. *Combinations of four eigenvalues (Section 3).* The Birkhoff normal form needs lower bounds for λ<sub>a</sub>+λ<sub>b</sub>−λ<sub>c</sub>−λ<sub>d</sub>. It is sufficient to show that the gradient of this function of the potential is not small, i.e. that $`\varphi_a(y)^2+\varphi_b(y)^2-\varphi_c(y)^2-\varphi_d(y)^2`$ is not small for some y. If the four eigenvalues and the values of the four functions at two neighbouring sites are given (12 numbers), the functions are determined by the potential. For six consecutive sites the smallness of the gradient is an event of small probability, and for different groups of six sites the conditional probabilities can be multiplied. So 70 groups are sufficient to pay for a covering of the set of the 12 numbers.

2. *Resonant neighbours and the effective potential (Section 6).* Almost surely there are infinitely many pairs of eigenfunctions which are spread over the same sites. Then the matrix B which gives the dependence of the frequencies on the actions is far from a diagonal matrix, and it is not clear that it is invertible with good bounds. We use the potential as a further parameter: we vary the action of one eigenfunction and change the potential at the same time such that the effective potential $`g_x=V_x+2b_x\sum_i\varphi_i(x)^2|u_i|^2`$ is constant. Then the frequency ω<sub>j</sub> depends in first approximation only on the action with the same index, with the non-zero factor −∑<sub>x</sub> b<sub>x</sub> φ<sub>j</sub>(x)<sup>4</sup>.

3. *Frozen eigenfunctions (Sections 5, 6, 10).* The eigenfunctions depend on the potential in a complicated way. We divide the set of the potentials into small boxes, choose in every box one good potential V<sup>0</sup>, and work with the eigenfunctions of V<sup>0</sup> for all potentials of the box. The difference V−V<sup>0</sup> is a small quadratic perturbation, which is treated together with the nonlinearity.

**Conventions.** [A] is `RESULT.md` with its list `CORRECTIONS.md`, [B] is `NOTE-NLS-RANDOM-POTENTIAL.md`, [D] is `NOTE-GIVEN-DATUM.md`, [E] is `NOTE-LATTICE-WITHOUT-PARAMETERS.md`, [F] is `NOTE-MARYLAND-MODEL.md`; all are in this folder. The proof uses Theorem 3 of [D] and Section 2 of [A] (the quasi-norms and Lemmas 1, 2); both are quoted, in Sections 7.1 and 9.1. Everything else is proved here. [E] and [F] are not used; the plan of Sections 4–10 is similar to the one of [F]. C denotes constants which may change from line to line. The potential is V, the hopping matrix is T; T<sub>1</sub>, …, T<sub>5</sub>, T′, T″ are remainders in normal forms. κ, g, η, ϵ, s have in Sections 2 and 3 a meaning which is different from the one in Sections 4–10. g<sub>x</sub> is the effective potential in Section 6, g<sub>0,j</sub> are fixed numbers, and g<sub>j</sub>(θ) are functions on the torus in Sections 9 and 10.

## 1. Results

### 1.1 The equation and the probability space

Let J = ℤ<sup>d</sup>, |x| = |x|<sub>∞</sub>, w<sub>x</sub> = max(1,|x|). We consider

```math
\mathrm i\dot q_x=V_xq_x+\sum_{y\in J}T_{xy}q_y+b_x|q_x|^2q_x\qquad(x\in J),\qquad(1.1)
```

where T is a real symmetric matrix of finite range: T<sub>xy</sub> = T<sub>yx</sub>, |T<sub>xy</sub>| ≤ r<sub>T</sub>, T<sub>xy</sub> = 0 for |x−y| > r<sub>T</sub>. The main case is d = 1 and

```math
T_{xy}=1\ \text{ for }|x-y|=1,\qquad T_{xy}=0\ \text{ otherwise}.\qquad(1.2)
```

H<sub>V</sub> = V+T is the linear operator in ℓ<sup>2</sup>(J). The *potential* V = (V<sub>x</sub>) consists of independent random variables which are uniformly distributed on [0,W], W > 0. The coefficients b<sub>x</sub> are fixed real numbers of one sign,

```math
1\le b_x\le b_*\ \text{ for all }x\in J,\qquad\text{or}\qquad-b_*\le b_x\le-1\ \text{ for all }x\in J.\qquad(1.3)
```

*Profiles.* Let M<sub>0</sub>, C<sub>𝔞</sub> ≥ 1 and 0 < ρ<sub>0</sub> ≤ 1. A function 𝔞: J → (0,1] is called a *profile* with the constants M<sub>0</sub>, ρ<sub>0</sub>, C<sub>𝔞</sub> if

```math
𝔞_x\le C_{𝔞}\,w_x^{-M_0},\qquad𝔞_x\le C_{𝔞}\,e^{\rho_0|x-y|}\,𝔞_y\qquad(x,y\in J).\qquad(1.4)
```

So a profile decreases at least like a certain power of |x|, and at most exponentially with the rate ρ<sub>0</sub>. Examples are 𝔞<sub>x</sub> = w<sub>x</sub><sup>−M</sup> with M ≥ M<sub>0</sub> (we have w<sub>y</sub> ≤ w<sub>x</sub>(1+|x−y|), and (1+r)<sup>M</sup> ≤ Ce<sup>ρ<sub>0</sub>r</sup>), 𝔞<sub>x</sub> = e<sup>−ρ|x|</sup> with 0 < ρ ≤ ρ<sub>0</sub>, and 𝔞<sub>x</sub> = e<sup>−|x|<sup>ς</sup></sup> with 0 < ς < 1. In these examples C<sub>𝔞</sub>, and so also C<sub>1</sub>, c<sub>1</sub>, A<sub>0</sub> in Theorem 1, depend on M, ρ or ς. Profiles need not be monotone. For 0 < A ≤ 1 let a<sub>x</sub> = A𝔞<sub>x</sub>. The *initial data* are

```math
q_x(0)=a_x^{1/2}z_x\qquad(x\in J),\qquad(1.5)
```

where the z<sub>x</sub> are independent of each other and of V, and uniformly distributed (with respect to the area) on {z ∈ ℂ: α<sub>0</sub> ≤ |z|<sup>2</sup> ≤ 1}, with a fixed number α<sub>0</sub> ∈ [0,½]. For α<sub>0</sub> = 0 this is the unit disc, and q(0) is uniformly distributed on the product of the discs |q<sub>x</sub>|<sup>2</sup> ≤ a<sub>x</sub>. ℙ denotes the probability for the pair (V,z). If M<sub>0</sub> > d, the data belong to ℓ<sup>2</sup>(J). Since H<sub>V</sub> is bounded and the right hand side of (1.1) is locally Lipschitz continuous in ℓ<sup>2</sup>(J), and since ∑|q<sub>x</sub>|<sup>2</sup> is conserved, there is exactly one solution q: ℝ → ℓ<sup>2</sup>(J).

𝕋 = ℝ/2πℤ, and 𝕋<sup>J</sup> has the product topology. ℤ<sup>J</sup><sub>fin</sub> is the set of the l ∈ ℤ<sup>J</sup> with finite support supp l = {j: l<sub>j</sub> ≠ 0}, and |l| = ∑<sub>j</sub> |l<sub>j</sub>|. A continuous function q: ℝ → X with values in a Banach space is almost periodic if it is a uniform limit of finite sums $`\sum_nx_ne^{\mathrm i\tau_nt}`$, x<sub>n</sub> ∈ X, τ<sub>n</sub> ∈ ℝ.

### 1.2 The one-dimensional Anderson model

**Theorem 1.** *There is an absolute constant M<sub>0</sub>, and for every W > 0 there are numbers γ<sub>0</sub>, ρ<sub>0</sub> ∈ (0,1], such that the following is true. Let d = 1, let T be given by (1.2), and let b<sub>\*</sub>, C<sub>𝔞</sub> ≥ 1. There are C<sub>1</sub> ≥ 1 and c<sub>1</sub>, A<sub>0</sub> ∈ (0,1), which depend only on W, b<sub>\*</sub>, C<sub>𝔞</sub>, such that for all b with (1.3), all profiles 𝔞 with the constants M<sub>0</sub>, ρ<sub>0</sub>, C<sub>𝔞</sub>, all α<sub>0</sub> ∈ [0,½] and all 0 < A ≤ A<sub>0</sub> the following assertions hold for all (V,z) outside of a set of probability at most C<sub>1</sub>A<sup>c<sub>1</sub></sup>.*

*(a) (No spreading.) The solution q of (1.1), (1.5) is an almost periodic function of t with values in ℓ<sup>2</sup>(ℤ). With $`R_x=\frac8{\gamma_0}\log\frac1{a_x}`$ we have for all x ∈ ℤ and all t ∈ ℝ*

```math
|q_x(t)|^2\le(3R_x)^2\max_{|y-x|\le R_x}a_y\le a_x^{99/100},\qquad\sum_{|y-x|\le R_x}|q_y(t)|^2\ge\tfrac12|q_x(0)|^2 .\qquad(1.6)
```

*(b) (Torus of full dimension.) There are ω ∈ ℝ<sup>ℤ</sup> with l·ω ≠ 0 for all l ∈ ℤ<sup>ℤ</sup><sub>fin</sub>∖{0}, a point 𝗑 ∈ 𝕋<sup>ℤ</sup> and a continuous injective map 𝒦: 𝕋<sup>ℤ</sup> → ℓ<sup>2</sup>(ℤ), such that t ↦ 𝒦(θ+tω) is a solution of (1.1) for every θ ∈ 𝕋<sup>ℤ</sup>, and q(t) = 𝒦(𝗑+tω). The orbit of q is dense in the compact set 𝒦(𝕋<sup>ℤ</sup>). The estimates (1.6) hold for all points 𝒦(θ) in place of q(t).*

*(c) (Actions.) H<sub>V</sub> has an orthonormal basis of real eigenfunctions ψ<sub>j</sub>, j ∈ ℤ, in ℓ<sup>2</sup>(ℤ), with $`|\psi_j(x)|\le a_j^{-1/100}e^{-\gamma_0|x-j|}`$, and for all j ∈ ℤ and all θ ∈ 𝕋<sup>ℤ</sup>*

```math
\Bigl||\langle\psi_j,𝒦(\theta)\rangle|^2-|\langle\psi_j,q(0)\rangle|^2\Bigr|\le a_j^{1/5}\,|\langle\psi_j,q(0)\rangle|^2,\qquad|\langle\psi_j,q(0)\rangle|^2\ge\tfrac14a_j^{33/32}.\qquad(1.7)
```

*(d) (Frequencies.) Let E<sub>j</sub> be the eigenvalue of ψ<sub>j</sub>, and $`B_{ij}=(2-\delta_{ij})\sum_xb_x\psi_i(x)^2\psi_j(x)^2`$. Then*

```math
\Bigl|\omega_j-E_j-\sum_iB_{ij}|\langle\psi_i,q(0)\rangle|^2\Bigr|\le a_j^{9/8}\qquad(j\inℤ).\qquad(1.8)
```

*Comments.* 1. *What is new.* The potential is random, and the hopping T is not small. For every W > 0 the linear operator H<sub>V</sub> has almost surely pure point spectrum with exponentially decaying eigenfunctions. The question is what remains of this localisation for the nonlinear equation. For a fixed hopping, solutions with finitely many frequencies are known (Liu and Wang), and localisation for long times has been proved for a related model (De Roeck, Huveneers and Prośniak); see Section 12. (*Added after the audit:* solutions of this equation with a fixed hopping and with infinitely many frequencies, on tori of full dimension, are also constructed in a paper on problem P218 of this collection, for special, extremely small data; see Section 12, "Tori of full dimension".) Here we have infinitely many frequencies, data which are typical for a product measure, and all times: for small data which decrease like a large power of |x|, or exponentially with a small rate, and which are otherwise typical, the localisation is preserved, up to the small losses in (1.6).

2. *Examples.* If 𝔞<sub>x</sub> = w<sub>x</sub><sup>−M</sup> with M ≥ M<sub>0</sub>, (1.6) gives $`|q_x(t)|^2\le(C\log\frac1{a_x})^{M+2}a_x`$. So $`\sum_xw_x^{2𝗌}|q_x(t)|^2`$ is bounded in t for every $`𝗌<\frac{M-1}2`$. If 𝔞<sub>x</sub> = e<sup>−ρ|x|</sup> with 0 < ρ ≤ ρ<sub>0</sub>, the solution remains exponentially localised for all times, with nearly the same rate:

```math
|q_x(t)|^2\le\bigl(A\,e^{-\rho|x|}\bigr)^{99/100}\qquad(x\inℤ,\ t\inℝ).
```

The number ρ<sub>0</sub> is much smaller than the rate γ<sub>0</sub> of the decay of the eigenfunctions. Data for which |q<sub>x</sub>(0)|<sup>2</sup> decreases faster than e<sup>−ρ<sub>0</sub>|x|</sup> are not covered, in particular data which decrease as fast as the eigenfunctions, and data with finite support; see Section 11.

3. *The parameters.* ℙ is a probability for the potential and the data together. By the theorem of Fubini and Chebyshev's inequality, for all V outside of a set of probability at most C<sub>1</sub><sup>1/2</sup> A<sup>c<sub>1</sub>/2</sup> the assertions hold for all z outside of a set of probability at most C<sub>1</sub><sup>1/2</sup> A<sup>c<sub>1</sub>/2</sup>. The set of the potentials depends on A, b, 𝔞 and α<sub>0</sub>. With the lemma of Borel and Cantelli we obtain:

**Corollary.** *Let b, 𝔞 and α<sub>0</sub> as in Theorem 1 be fixed. For almost every potential V there is n<sub>0</sub>(V) such that for A = 2<sup>−n</sup>, n ≥ n<sub>0</sub>(V), the assertions (a)–(d) are true for all z outside of a set of probability at most A<sup>c<sub>1</sub>/3</sup>. For almost every pair (V,z) there is n<sub>0</sub>(V,z) such that (a)–(d) are true for A = 2<sup>−n</sup> with every n ≥ n<sub>0</sub>(V,z).*

We do not know if for almost every pair (V,z) the assertions are true for all small A. The laws of the data for different A are mutually singular.

4. *Scaling.* If the hopping is ϵT, ϵ > 0, and V<sub>x</sub> is uniformly distributed on an interval of length W′, one obtains (1.1) with W = W′/ϵ by a change of the unit of time, a transformation $`q\to e^{\mathrm i\tau t}q`$, and q → ϵ<sup>1/2</sup> q. The number A becomes A/ϵ.

5. *The numbers M<sub>0</sub> and ρ<sub>0</sub>.* We make no attempt to find good values. The proof gives a very large M<sub>0</sub> and a very small ρ<sub>0</sub>; for M<sub>0</sub> one reason is that the lower bound for the combinations of four eigenvalues in Section 3 has a very bad exponent.

6. *The sign of b.* By (1.3) the numbers ∑<sub>x</sub> b<sub>x</sub> ψ<sub>j</sub>(x)<sup>4</sup> are not 0. They give the dependence of the frequency ω<sub>j</sub> on the action of the same eigenfunction.

### 1.3 The general theorem

The dimension d = 1 is used only for two properties of the finite matrices $`H_{V,N}=(V_x\delta_{xy}+T_{xy})_{x,y\in\Lambda_N}`$, Λ<sub>N</sub> = {x ∈ J: |x| ≤ N}: the localisation of all eigenvectors, and a lower bound for the differences λ<sub>a</sub>−λ<sub>b</sub> and λ<sub>a</sub>+λ<sub>b</sub>−λ<sub>c</sub>−λ<sub>d</sub> of the eigenvalues. We formulate them as a hypothesis.

**(H)** *There are K<sub>0</sub>, C<sub>H</sub>, N<sub>0</sub> ≥ 1 and γ<sub>0</sub>, c<sub>H</sub> ∈ (0,1] such that for all N ≥ N<sub>0</sub> and all t ≥ 1 the following is true with probability at least 1 − C<sub>H</sub> t<sup>−c<sub>H</sub></sup>. H<sub>V,N</sub> has an orthonormal basis of real eigenvectors φ<sub>j</sub>, j ∈ Λ<sub>N</sub>, with eigenvalues λ<sub>j</sub>, such that for all j, x ∈ Λ<sub>N</sub>, and for all l ∈ ℤ<sup>Λ<sub>N</sub></sup> with |l| ∈ {2,4}, ∑<sub>i</sub> l<sub>i</sub> = 0, l<sub>j</sub> ≠ 0*

```math
|\varphi_j(x)|\le(t\,w_j)^{K_0}e^{-\gamma_0|x-j|},\qquad\sum_{y\in\Lambda_N}\varphi_j(y)^4\ge(t\,w_j)^{-K_0},\qquad|l\cdot\lambda|\ge\bigl(t\,w_j\,(1+\mathrm{diam}\,\mathrm{supp}\,l)\bigr)^{-K_0}.\qquad(1.9)
```

**Theorem 2.** *Let d ≥ 1, and let T and W be such that (H) is true. There are M<sub>0</sub>, which depends only on d and K<sub>0</sub>, and ρ<sub>0</sub> ∈ (0,1], which depends only on d and γ<sub>0</sub>, such that for all b<sub>\*</sub>, C<sub>𝔞</sub> ≥ 1 all assertions of Theorem 1 are true for (1.1), with ℤ<sup>d</sup> in place of ℤ and (3R<sub>x</sub>)<sup>2d</sup> in place of (3R<sub>x</sub>)<sup>2</sup>. The constants C<sub>1</sub>, c<sub>1</sub>, A<sub>0</sub> depend only on d, W, r<sub>T</sub>, b<sub>\*</sub>, C<sub>𝔞</sub> and on the constants in (H).*

By Proposition 2 in Section 3 the hypothesis (H) is true for d = 1 and (1.2), with an absolute constant K<sub>0</sub> and with constants γ<sub>0</sub>, C<sub>H</sub>, c<sub>H</sub>, N<sub>0</sub> which depend only on W. So Theorem 1 is a consequence of Theorem 2.

*Remark.* The second inequality in (1.9) follows from the first one, if C<sub>H</sub> is enlarged (use the inequality of Cauchy and Schwarz on a ball of radius C log(t w<sub>j</sub>)); it is included because it is used in this form. *Added on 30 December 2026:* for the Anderson model in dimension d ≥ 2 with hopping between nearest neighbours and W > 32d<sup>2</sup> the hypothesis (H) is now proved in the separate note `NOTE-FIXED-HOPPING-HIGHER-DIMENSION.md`, which has its own audits. So in this case the assertions of Theorem 2 are true without a hypothesis. For d ≥ 2 and smaller W, and for other hopping, (H) is not proved there.

## 2. Localisation in one dimension

In Sections 2 and 3 we have d = 1 and T<sub>xy</sub> = 1 for |x−y| = 1, T<sub>xy</sub> = 0 otherwise. For a finite interval B ⊂ ℤ with n sites let H<sub>B</sub> be the matrix

```math
(H_B\varphi)(x)=V_x\varphi(x)+\varphi(x+1)+\varphi(x-1)\qquad(x\in B),\quad\varphi=0\text{ outside of }B,\qquad(2.1)
```

where the V<sub>x</sub> are independent and uniformly distributed on [0,W]; ϱ = W<sup>−1</sup> 1<sub>[0,W]</sub> is their density. For a given eigenvalue an eigenvector is determined by its value at one end of B. So this value is not 0, and the eigenvalues E<sub>1</sub> < … < E<sub>n</sub> are simple. They are real analytic functions of V ∈ ℝ<sup>B</sup>, and they lie in [−2,W+2] if V ∈ [0,W]<sup>B</sup>. Let φ<sub>1</sub>, …, φ<sub>n</sub> be real normalised eigenvectors. C ≥ 1 and c > 0 denote constants which depend only on W; constants which do not depend on W either are called absolute.

### 2.1 The estimate of Kunz and Souillard

**Lemma 1.** *There are γ ∈ (0,1] and C, depending only on W, such that for all n and all x, y ∈ B*

```math
𝔼\sum_{j=1}^n|\varphi_j(x)||\varphi_j(y)|\le C\,e^{-\gamma|x-y|}.\qquad(2.2)
```

This estimate is due to Kunz and Souillard (see Section 12). We give a complete proof, because we need it for all finite intervals, with constants which depend only on W.

*Proof.* Let B = {1,…,n} and x < y (for x = y the sum is 1).

*Step 1. New variables.* For λ ∈ ℝ and z ∈ (ℝ∖{0})<sup>n−1</sup> let V = V(λ,z) be given by

```math
V_1=\lambda-z_1,\qquad V_k=\lambda-z_k-z_{k-1}^{-1}\ (1< k< n),\qquad V_n=\lambda-z_{n-1}^{-1}.
```

Then φ(k) = φ(1)z<sub>1</sub>⋯z<sub>k−1</sub> is an eigenvector of H<sub>B</sub> for the potential V and the eigenvalue λ, and every pair of an eigenvalue and an eigenvector (up to a factor) without zeros is obtained from exactly one (λ,z), with z<sub>k</sub> = φ(k+1)/φ(k). The potentials for which some eigenvector has a zero form a null set: if φ(k) = 0, then 1 < k < n, and the eigenvalue is a common eigenvalue of the matrices belonging to {1,…,k−1} and {k+1,…,n}; so the resultant of their characteristic polynomials vanishes, and this is a polynomial in V which is not identically 0. So almost every V has exactly n preimages.

*The Jacobian.* We have ∂V<sub>k</sub>/∂λ = 1, ∂V<sub>k</sub>/∂z<sub>k</sub> = −1, ∂V<sub>k+1</sub>/∂z<sub>k</sub> = z<sub>k</sub><sup>−2</sup>, and the other derivatives are 0. Let 𝗐<sub>k</sub> = φ(k)<sup>2</sup>/φ(1)<sup>2</sup>, so that 𝗐<sub>k+1</sub> = z<sub>k</sub><sup>2</sup>𝗐<sub>k</sub>. The sum of the rows of the Jacobian matrix, multiplied by 𝗐<sub>1</sub>, …, 𝗐<sub>n</sub>, is (∑<sub>k</sub> 𝗐<sub>k</sub>,0,…,0). If the last row is replaced by this sum, the determinant is multiplied by 𝗐<sub>n</sub>, and the rows 1, …, n−1 and the columns of the z<sub>k</sub> form a triangular matrix with the diagonal −1. So the modulus of the Jacobian determinant is 𝗐<sub>n</sub><sup>−1</sup> ∑<sub>k</sub> 𝗐<sub>k</sub>, i.e. φ(n)<sup>−2</sup> if φ is normalised. By the formula for the change of variables, for every nonnegative Borel function 𝖥 with 𝖥(φ) = 𝖥(−φ),

```math
𝔼\sum_j𝖥(\varphi_j)=\int\!\!\int\prod_{k=1}^n\varrho(V_k(\lambda,z))\,\varphi(n)^{-2}\,𝖥(\varphi)\,dz\,d\lambda .
```

Only λ ∈ [−2,W+2] contribute, since λ is an eigenvalue. For 𝖥(φ) = |φ(x)φ(y)| we have

```math
\varphi(n)^{-2}|\varphi(x)\varphi(y)|=\prod_{k=x}^{y-1}|z_k|^{-1}\prod_{k=y}^{n-1}z_k^{-2}.
```

*Step 2. Two operators.* Fix λ. For functions g ≥ 0 on ℝ let

```math
(T_0g)(z)=\int\varrho(\lambda-z-\zeta^{-1})g(\zeta)\,d\zeta,\qquad(T_1g)(z)=\int\varrho(\lambda-z-\zeta^{-1})|\zeta|^{-1}g(\zeta)\,d\zeta .
```

Let g<sub>1</sub>(z) = ϱ(λ−z), g<sub>x</sub> = T<sub>0</sub><sup>x−1</sup> g<sub>1</sub>, and g<sub>k</sub> = T<sub>1</sub><sup>k−x</sup> g<sub>x</sub> for k > x. If y < n, the integration over z<sub>1</sub>, …, z<sub>y−1</sub> gives the function g<sub>y</sub>(z<sub>y</sub>). In the remaining integral we substitute ζ<sub>k</sub> = z<sub>k</sub><sup>−1</sup>, dζ<sub>k</sub> = z<sub>k</sub><sup>−2</sup>dz<sub>k</sub> (y ≤ k < n); then V<sub>k</sub> = λ−ζ<sub>k</sub><sup>−1</sup>−ζ<sub>k−1</sub> for y < k < n and V<sub>n</sub> = λ−ζ<sub>n−1</sub>. We estimate g<sub>y</sub> by its supremum, and integrate over ζ<sub>y</sub>, ζ<sub>y+1</sub>, …, ζ<sub>n−1</sub> in this order; every integral has the value 1. If y = n, the integration over z<sub>n−1</sub> gives (T<sub>1</sub>g<sub>n−1</sub>)(0). So in both cases

```math
𝔼\sum_j|\varphi_j(x)\varphi_j(y)|\le\int_{-2}^{W+2}\sup_z(T_1g_{y-1})(z)\,d\lambda .
```

Let (𝖩g)(ζ) = |ζ|<sup>−1</sup>g(ζ<sup>−1</sup>). 𝖩 is a unitary operator in L<sup>2</sup>(ℝ), and with ζ → ζ<sup>−1</sup> we get $`(T_1g)(z)=\int\varrho(\lambda-z-\zeta)(𝖩g)(\zeta)\,d\zeta`$. Hence sup T<sub>1</sub>g ≤ ‖ϱ‖<sub>2</sub>‖g‖<sub>2</sub>. Moreover ‖T<sub>0</sub>g‖<sub>1</sub> = ‖g‖<sub>1</sub> for g ≥ 0, ‖T<sub>0</sub>g‖<sub>2</sub> ≤ ‖ϱ‖<sub>2</sub>‖g‖<sub>1</sub>, ‖g<sub>1</sub>‖<sub>1</sub> = 1, ‖g<sub>1</sub>‖<sub>2</sub> = ‖ϱ‖<sub>2</sub>, so $`\|g_x\|_2\le\|\varrho\|_2=W^{-1/2}`$. Therefore

```math
𝔼\sum_j|\varphi_j(x)\varphi_j(y)|\le\frac{W+4}W\,\sup_\lambda\|T_1^{\,y-x-1}\|_{L^2\to L^2}.\qquad(2.3)
```

*Step 3. ‖T<sub>1</sub><sup>2</sup>‖ < 1.* Let $`\hat f(k)=\int e^{-\mathrm ikz}f(z)dz`$. T<sub>1</sub> = 𝒞𝖩, where (𝒞f)(z) = (ϱ\*f)(λ−z), so $`|\widehat{𝒞f}(k)|=|\hat\varrho(-k)||\hat f(-k)|`$. We have |ϱ̂| ≤ 1, so ‖T<sub>1</sub>‖ ≤ 1. Let κ = ⅛ and $`\delta_1=1-\sup_{|k|\ge\kappa}|\hat\varrho(k)|`$. As $`|\hat\varrho(k)|=|\sin(kW/2)/(kW/2)|`$, δ<sub>1</sub> > 0. Let $`\delta=\frac1{100}\delta_1`$. We claim ‖T<sub>1</sub><sup>2</sup>‖<sup>2</sup> ≤ 1−δ for all λ.

Suppose ‖g‖ = 1 and ‖T<sub>1</sub><sup>2</sup>g‖<sup>2</sup> > 1−δ. Let h = T<sub>1</sub>g = 𝒞𝖩g. Then ‖𝒞𝖩h‖<sup>2</sup> > 1−δ and ‖h‖<sup>2</sup> > 1−δ. Let 𝖯 be the projection onto the functions with f̂(k) = 0 for |k| > κ. From $`\|𝒞f\|^2=\frac1{2\pi}\int|\hat\varrho|^2|\hat f|^2`$ and 1−|ϱ̂|<sup>2</sup> ≥ δ<sub>1</sub> for |k| ≥ κ we get, for f = 𝖩h and f = 𝖩g,

```math
\|(1-𝖯)𝖩h\|^2\le\delta/\delta_1=\tfrac1{100},\qquad\|(1-𝖯)h\|^2\le\|(1-𝖯)𝖩g\|^2\le\tfrac1{100}.
```

For ‖f‖ ≤ 1 we have sup|𝖯f| ≤ (κ/π)<sup>1/2</sup>, so the norm of 𝖯f in L<sup>2</sup>([−1,1]) is at most (2κ/π)<sup>1/2</sup> < 0.29. So the norms of h and of 𝖩h in L<sup>2</sup>([−1,1]) are less than 0.39. But the norm of 𝖩h in L<sup>2</sup>([−1,1]) is the norm of h in L<sup>2</sup>({|z| ≥ 1}). So ‖h‖<sup>2</sup> < 2·0.39<sup>2</sup> < ½, a contradiction.

So ‖T<sub>1</sub><sup>k</sup>‖ ≤ (1−δ)<sup>(k−1)/4</sup> for k ≥ 0 (for odd k use ‖T<sub>1</sub>‖ ≤ 1), and (2.3) gives (2.2). ∎

### 2.2 Localisation of all eigenvectors, and labels

Let Λ = Λ<sub>N</sub> = {−N,…,N}, H<sub>N</sub> = H<sub>Λ</sub>, w<sub>x</sub> = max(1,|x|). We use w<sub>x</sub> ≤ w<sub>y</sub>(1+|x−y|).

**Lemma 2.** *There are t<sub>0</sub>, C ≥ 1, depending only on W, such that for all N ∈ ℕ and all t ≥ t<sub>0</sub> the following is true with probability at least 1−C/t. There are points x<sub>j</sub> ∈ Λ, j ∈ Λ, and a labelling φ<sub>j</sub>, j ∈ Λ, of the normalised eigenvectors of H<sub>N</sub>, such that for all j, x ∈ Λ*

```math
|\varphi_j(x)|\le(t\,w_{x_j})^3e^{-\frac\gamma2|x-x_j|},\qquad|x_j-j|\le2+\tfrac8\gamma\log(t\,w_{x_j}),\qquad w_{x_j}\le(t\,w_j)^2,\qquad(2.4)
```
```math
|\varphi_j(x)|\le(t\,w_j)^{24}e^{-\frac\gamma2|x-j|},\qquad\sum_{y\in\Lambda}\varphi_j(y)^4\ge(t\,w_j)^{-3}.\qquad(2.5)
```

*Proof.* Let ℒ<sub>t</sub> be the event that for all x, y ∈ Λ

```math
\sum_j|\varphi_j(x)||\varphi_j(y)|\le t\,w_y^2(1+|x-y|)^2e^{-\gamma|x-y|}.\qquad(2.6)
```

By (2.2) and Chebyshev's inequality the probability of the complement is at most $`\sum_{x,y}Ct^{-1}w_y^{-2}(1+|x-y|)^{-2}\le C/t`$. Assume (2.6). For an eigenvector φ let x̄ be the smallest of the points where |φ| is maximal, and 𝗆 = φ(x̄)<sup>2</sup>. By (2.6) with y = x̄

```math
\varphi(x)^2\le|\varphi(x)||\varphi(\bar x)|\le t\,w_{\bar x}^2(1+|x-\bar x|)^2e^{-\gamma|x-\bar x|}.\qquad(2.7)
```

So $`\sum_{|x-\bar x|>R}\varphi(x)^2\le\frac12`$ for R = C log(t w<sub>x̄</sub>), t ≥ 2, with a suitable C, and (2R+1)𝗆 ≥ ½. Hence 𝗆 ≥ (C log(t w<sub>x̄</sub>))<sup>−1</sup>, and for t ≥ t<sub>0</sub>

```math
|\varphi(x)|\le𝗆^{-1/2}t\,w_{\bar x}^2(1+|x-\bar x|)^2e^{-\gamma|x-\bar x|}\le(t\,w_{\bar x})^3e^{-\frac\gamma2|x-\bar x|},\qquad\sum_y\varphi(y)^4\ge𝗆^2\ge(t\,w_{\bar x})^{-1}.\qquad(2.8)
```

Since ∑<sub>j</sub> φ<sub>j</sub>(x)<sup>2</sup> = 1, at most C log(t w<sub>x</sub>) eigenvectors have x̄ = x.

*Counting.* For y ∈ Λ let 𝖯<sub>y</sub> be the number of the eigenvectors with x̄ ≤ y, 𝖯<sub>−N−1</sub> = 0, and $`R_y=\frac8\gamma\log(t\,w_y)`$. We claim

```math
𝖯_y\le y+N+1+R_y+\tfrac12\ \ (y\in\Lambda),\qquad𝖯_y\ge y+N+1-R_{y+1}-\tfrac12\ \ (-N-1\le y< N).\qquad(2.9)
```

In fact, 𝖯<sub>y</sub> is the sum of φ(x)<sup>2</sup> over all x and all eigenvectors with x̄ ≤ y. The x ≤ y+R<sub>y</sub> contribute at most $`\sum_{x\le y+R_y}\sum_j\varphi_j(x)^2\le y+N+1+R_y`$. By (2.8) the x > y+R<sub>y</sub> contribute at most

```math
\sum_{x'\le y}C\log(t\,w_{x'})\,(t\,w_{x'})^6\,C\,e^{-\gamma(y+R_y-x')}\le C\,(t\,w_y)^7e^{-\gamma R_y}\sum_{r\ge0}(1+r)^7e^{-\gamma r}\le\frac C{t\,w_y}\le\frac12
```

for t ≥ t<sub>0</sub>. This is the upper estimate. By reflection, the number of the eigenvectors with x̄ ≥ y+1 is at most N−y+R<sub>y+1</sub>+½, and the total number is 2N+1. This is the lower estimate.

*Labels* (compare Liu and Wang, arXiv:2201.00173v1, Section 3 and Appendix A). Order the eigenvectors such that x̄ is nondecreasing, and denote them by φ<sub>−N</sub>, …, φ<sub>N</sub> in this order, and the points x̄ by x<sub>j</sub>. If x<sub>j</sub> = y, then 𝖯<sub>y−1</sub> < j+N+1 ≤ 𝖯<sub>y</sub>, hence $`y-1-R_y-\frac12<j\le y+R_y+\frac12`$. This is the second estimate in (2.4), and the first one is (2.8). For t ≥ t<sub>0</sub> we get $`w_{x_j}\le w_j(1+|x_j-j|)\le w_j(t\,w_{x_j})^{1/3}`$, so $`w_{x_j}\le w_j^{3/2}t^{1/2}\le(t\,w_j)^2`$. Finally

```math
|\varphi_j(x)|\le(t\,w_{x_j})^3e^{\frac\gamma2|x_j-j|}e^{-\frac\gamma2|x-j|}\le e^{\gamma}(t\,w_{x_j})^7e^{-\frac\gamma2|x-j|}\le(t\,w_{x_j})^8e^{-\frac\gamma2|x-j|}\le(t\,w_j)^{24}e^{-\frac\gamma2|x-j|}
```

if t ≥ t<sub>0</sub> ≥ e, since $`t\,w_{x_j}\le t(t\,w_j)^2\le(t\,w_j)^3`$; and $`\sum_y\varphi_j(y)^4\ge(t\,w_{x_j})^{-1}\ge(t\,w_j)^{-3}`$. ∎

## 3. Combinations of two and four eigenvalues

The aim of this section is a lower bound for all numbers ∑<sub>i</sub> l<sub>i</sub> E<sub>i</sub> with |l| ∈ {2,4}, ∑<sub>i</sub> l<sub>i</sub> = 0, i.e. for E<sub>a</sub>−E<sub>b</sub> and E<sub>a</sub>+E<sub>b</sub>−E<sub>c</sub>−E<sub>d</sub>. For two eigenvalues this is the estimate of Minami. For more than two eigenvalues there are results of Fishman, Krivolapov and Soffer, of Aizenman and Warzel, and of De Roeck, Huveneers and Prośniak. They are compared with Proposition 1 in Section 12; as far as we can see, the estimate which we need is not contained in them. (*Added after the audit:* it is contained in other texts of this collection; see Section 12, "Combinations of more than two eigenvalues".) In 3.1–3.3 B is an interval with n sites, and E<sub>1</sub> < … < E<sub>n</sub>, φ<sub>1</sub>, …, φ<sub>n</sub> are as in Section 2. Let $`𝗀(V)=\min_{i\ne j}|E_i-E_j|`$.

### 3.1 Two eigenvalues

**Lemma 3.** *Let I ⊂ ℝ be an interval of length |I|, and N<sub>I</sub> the number of the eigenvalues of H<sub>B</sub> in I. Then 𝔼N<sub>I</sub> ≤ n|I|/W and $`𝔼N_I(N_I-1)\le(n|I|/W)^2`$. Hence ℙ(𝗀 ≤ g) ≤ Cn<sup>2</sup>g for 0 < g ≤ 1.*

*Proof.* The second estimate is due to Minami; the following argument is the one of Combes, Germinet and Klein (see Section 12). Let x ∈ B, and fix V<sub>y</sub>, y ≠ x. As functions of V<sub>x</sub> = 𝗌 ∈ ℝ the eigenvalues satisfy E<sub>i</sub>′(𝗌) = φ<sub>i</sub>(x)<sup>2</sup> ≥ 0 and $`E_i(𝗌)\leq E_i(𝗌')\leq E_{i+1}(𝗌)`$ for 𝗌 < 𝗌′, because the perturbation has rank one. So the images of the functions E<sub>i</sub> are intervals with disjoint interiors, and

```math
\int\sum_i\varphi_i(x)^21_I(E_i(𝗌))\,d𝗌=\sum_i|I\cap E_i(ℝ)|\le|I| .\qquad(3.1)
```

So $`𝔼\langle\delta_x,1_I(H_B)\delta_x\rangle\le|I|/W`$, and the sum over x is the first estimate. By the interlacing $`N_I(H_B)\le1+N_I(H_B^{x,\tau})`$, where H<sub>B</sub><sup>x,τ</sup> is the matrix with V<sub>x</sub> replaced by τ. Take τ uniformly distributed on [0,W] and independent of V. As H<sub>B</sub><sup>x,τ</sup> does not depend on V<sub>x</sub>,

```math
𝔼N_I(N_I-1)\le\sum_x𝔼\bigl[\langle\delta_x,1_I(H_B)\delta_x\rangle N_I(H_B^{x,\tau})\bigr]\le\sum_x\frac{|I|}W\,𝔼N_I(H_B^{x,\tau})\le\Bigl(\frac{n|I|}W\Bigr)^2.
```

Cover [−2,W+2] by at most C/g intervals of length 2g such that every two points of [−2,W+2] with a distance of at most g lie in one of them. If 𝗀 ≤ g, then N<sub>I</sub>(N<sub>I</sub>−1) ≥ 2 for one of these I. So $`ℙ(𝗀\le g)\le\frac12\sum_I𝔼N_I(N_I-1)\le Cg^{-1}(ng)^2`$. ∎

### 3.2 The gradient of a combination of four eigenvalues

A *pattern* is a vector 𝐥 = (l<sub>1</sub>,…,l<sub>m</sub>) with m ∈ {3,4}, l<sub>i</sub> ∈ {±1,±2}, ∑|l<sub>i</sub>| = 4, ∑l<sub>i</sub> = 0. For an injective map ι: {1,…,m} → {1,…,n} let $`f_{𝐥,\iota}(V)=\sum_il_iE_{\iota(i)}(V)`$. Its gradient is

```math
\frac{\partial f_{𝐥,\iota}}{\partial V_y}=\sum_{i=1}^ml_i\varphi_{\iota(i)}(y)^2 .\qquad(3.2)
```

**Lemma 4.** *There is c<sub>3</sub> > 0, depending only on W, with the following property. Let n ≥ 1000, 0 < g ≤ 1, κ = (c<sub>3</sub>g<sup>3</sup>/n)<sup>5</sup>. The probability that 𝗀 ≥ g and that $`\max_{y\in B}|\partial f_{𝐥,\iota}/\partial V_y|\le\kappa`$ for at least one pair (𝐥,ι) is at most Cnκ<sup>2</sup>.*

*Proof.* The idea is as follows. The functions φ<sub>ι(i)</sub> are solutions of a difference equation of second order. If the eigenvalues and the values of the m functions at two neighbouring sites are given, i.e. at most 12 real numbers, then all other values are determined by the potential. For fixed values of these 12 numbers the smallness of (3.2) at six consecutive sites is an event of small probability, and for different groups of six sites the conditional probabilities can be multiplied. So with sufficiently many groups we can afford a covering of the set of the 12 numbers.

*Step 1. Relations.* Let E<sub>1</sub>, …, E<sub>4</sub> ∈ [−3,W+3] (new notation; not necessarily eigenvalues), let ℐ be an interval of ℤ, and let ψ<sub>i</sub>, i ≤ m, be real functions with

```math
\psi_i(x+1)+\psi_i(x-1)=(E_i-V_x)\psi_i(x)\qquad(x\inℐ).\qquad(3.3)
```

For k ≥ 0 let

```math
S^k(x)=\sum_{i=1}^ml_iE_i^k\psi_i(x)^2,\qquad C^k(x)=\sum_{i=1}^ml_iE_i^k\psi_i(x)\psi_i(x+1).
```

If (3.3) is multiplied by ψ<sub>i</sub>(x), by ψ<sub>i</sub>(x+1) and by ψ<sub>i</sub>(x−1), the first product gives (3.4), and the difference of the two others gives (3.5):

```math
S^{k+1}(x)=V_xS^k(x)+C^k(x)+C^k(x-1),\qquad(3.4)
```
```math
C^{k+1}(x-1)-C^{k+1}(x)=V_x\bigl(C^k(x-1)-C^k(x)\bigr)+S^k(x-1)-S^k(x+1).\qquad(3.5)
```

Squaring $`\psi_i(x+2)=(E_i-V_{x+1})\psi_i(x+1)-\psi_i(x)`$ we obtain

```math
S^0(x+2)=V_{x+1}^2S^0(x+1)+\beta(x)V_{x+1}+\beta'(x),\quad\beta(x)=2\bigl(C^0(x)-S^1(x+1)\bigr),\quad\beta'(x)=S^2(x+1)-2C^1(x)+S^0(x),\qquad(3.6)
```

and by (3.4)

```math
\beta(x)=-2C^0(x+1)-2V_{x+1}S^0(x+1).\qquad(3.7)
```

If (3.3) is solved from the left to the right, starting with given values at two neighbouring sites, then ψ<sub>i</sub>(x) depends on V<sub>z</sub> with z ≤ x−1 only. So S<sup>k</sup>(x) depends on V<sub>z</sub>, z ≤ x−1, and C<sup>k</sup>(x), β(x), β′(x) depend on V<sub>z</sub>, z ≤ x.

*Step 2. Six consecutive sites.* Let 0 < κ<sub>2</sub> ≤ 1, κ<sub>1</sub> = κ<sub>2</sub><sup>3</sup>, κ = κ<sub>2</sub><sup>5</sup>. In this step E<sub>1</sub>, …, E<sub>4</sub> are fixed; for m = 3 let E<sub>4</sub> = 0. Let y−3, …, y+2 be six consecutive sites. Suppose that (3.3) is true at the sites y−3, …, y+1, and that

```math
|S^0(x)|\le13\kappa\qquad(x=y-3,\dots,y+2).\qquad(3.8)
```

(a) Let x+1 ∈ {y−3,…,y+1}. By (3.6), (3.8) |β(x)V<sub>x+1</sub>+β′(x)| ≤ Cκ. So either |β(x)| ≥ κ<sub>1</sub>, and V<sub>x+1</sub> lies in an interval of length Cκ/κ<sub>1</sub> = Cκ<sub>2</sub><sup>2</sup>, which depends only on V<sub>z</sub>, z ≤ x; or |β(x)| < κ<sub>1</sub>, and then |C<sup>0</sup>(x+1)| ≤ Cκ<sub>1</sub> by (3.7).

(b) Suppose that the second alternative is true for these five sites, i.e. C<sup>0</sup>(z) = O(κ<sub>1</sub>) for z = y−3, …, y+1. (O(κ<sub>1</sub>) is a quantity with a modulus of at most Cκ<sub>1</sub>.) Let c = C<sup>1</sup>(y−1), c′ = C<sup>2</sup>(y−1), c″ = C<sup>3</sup>(y−1). These numbers depend on V<sub>z</sub>, z ≤ y−1, only. Then

* S<sup>1</sup>(z) = O(κ<sub>1</sub>) for z = y−2, …, y+1, by (3.4) with k = 0;
* C<sup>1</sup>(z) = c+O(κ<sub>1</sub>) for z = y−3, …, y+1, by (3.5) with k = 0 at the sites y−2, …, y+1;
* S<sup>2</sup>(z) = 2c+O(κ<sub>1</sub>) for z = y−2, …, y+1, by (3.4) with k = 1;
* C<sup>2</sup>(z) = c′+O(κ<sub>1</sub>) for z = y−2, y−1, y, by (3.5) with k = 1 at the sites y−1, y;
* $`S^3(z)=2cV_z+2c'+O(\kappa_1)`$ for z = y−1, y, by (3.4) with k = 2;
* C<sup>3</sup>(y) = c″+O(κ<sub>1</sub>), by (3.5) with k = 2 at the site y, since $`S^2(y-1)-S^2(y+1)=O(\kappa_1)`$;
* $`S^4(y)=V_yS^3(y)+2c''+O(\kappa_1)=2cV_y^2+2c'V_y+2c''+O(\kappa_1)`$.

Let $`E^4-e_1E^3+e_2E^2-e_3E+e_4=\prod_{i\le4}(E-E_i)`$. This polynomial vanishes at E<sub>1</sub>, …, E<sub>m</sub>. So $`S^4-e_1S^3+e_2S^2-e_3S^1+e_4S^0=0`$, and at the site y this gives

```math
\bigl|2c\,V_y^2+(2c'-2e_1c)V_y+(2c''-2e_1c'+2e_2c)\bigr|\le C\kappa_1.\qquad(3.9)
```

(b1) If max(|c|,|c′|) ≥ κ<sub>2</sub>, then the larger one of the moduli of the coefficients of V<sub>y</sub><sup>2</sup> and V<sub>y</sub> is at least c<sub>0</sub>κ<sub>2</sub> with c<sub>0</sub> > 0 depending only on W, since |e<sub>1</sub>| ≤ C. So (3.9) restricts V<sub>y</sub> to a subset of [0,W] of measure at most C(κ<sub>1</sub>/κ<sub>2</sub>)<sup>1/2</sup> = Cκ<sub>2</sub>, which depends only on V<sub>z</sub>, z ≤ y−1. (For p(V) = αV<sup>2</sup>+α′V+α″ with max(|α|,|α′|) ≥ μ and 0 < ε ≤ μ the set {V ∈ [0,W\]: |p(V)| ≤ ε} has at most the measure C(ε/μ)<sup>1/2</sup>: if |α| ≥ μ/(4+4W), factorise p; otherwise |α′| ≥ μ and |p′| ≥ μ/2 on [0,W].)

(b2) If max(|c|,|c′|) < κ<sub>2</sub>, then $`S^0,S^1,S^2,S^3=O(\kappa_2)`$ at the sites y−1 and y. If moreover |E<sub>i</sub>−E<sub>j</sub>| ≥ g/2 for i ≠ j, i, j ≤ m, we solve the first m of these equations for the numbers l<sub>i</sub> ψ<sub>i</sub>(z)<sup>2</sup>. The inverse of the Vandermonde matrix of E<sub>1</sub>, …, E<sub>m</sub> has entries of modulus at most Cg<sup>−(m−1)</sup>. So

```math
\psi_1(y-1)^2+\psi_1(y)^2\le C_4\,g^{-3}\kappa_2\qquad(3.10)
```

with C<sub>4</sub> depending only on W.

*Step 3. Seventy groups.* Let x<sub>0</sub> ∈ B be such that the 421 sites x<sub>0</sub>+1, …, x<sub>0</sub>+421 belong to B. Let E<sub>1</sub>, …, E<sub>m</sub> ∈ [−3,W+3] with |E<sub>i</sub>−E<sub>j</sub>| ≥ g/2 and initial values $`(\psi_i(x_0),\psi_i(x_0+1))\in[-2,2]^2`$, i ≤ m, be given, $`|\psi_1(x_0)|\ge\frac12n^{-1/2}`$, and let ψ<sub>i</sub>(x), x<sub>0</sub>+2 ≤ x ≤ x<sub>0</sub>+421, be determined by (3.3) at the sites x<sub>0</sub>+1, …, x<sub>0</sub>+420. Then |ψ<sub>i</sub>| ≤ C at the sites x<sub>0</sub>, …, x<sub>0</sub>+421, and since the transfer matrices of (3.3) and their inverses are bounded, $`\psi_1(x-1)^2+\psi_1(x)^2\ge c/n`$ for x<sub>0</sub>+1 ≤ x ≤ x<sub>0</sub>+421. Let κ<sub>2</sub> = c<sub>3</sub>g<sup>3</sup>/n. If c<sub>3</sub> is small, depending only on W, (3.10) is impossible. We divide the 420 sites x<sub>0</sub>+2, …, x<sub>0</sub>+421 into 70 groups of six consecutive sites. By Step 2, the conditional probability that (3.8) holds for a group, given all V<sub>z</sub> with z to the left of this group, is at most 5Cκ<sub>2</sub><sup>2</sup>+Cκ<sub>2</sub> ≤ C<sub>5</sub>κ<sub>2</sub>. Whether (3.8) holds for the group y−3, …, y+2 depends only on the V<sub>z</sub> with z ≤ y+1, and the next group begins at y+3. So the conditional probabilities can be multiplied, and

```math
ℙ\bigl(|S^0(x)|\le13\kappa\text{ for }x_0+2\le x\le x_0+421\bigr)\le(C_5\kappa_2)^{70}=C\kappa^{14}.\qquad(3.11)
```

*Step 4. Covering.* Assume 𝗀(V) ≥ g and $`\max_y|\sum_il_i\varphi_{\iota(i)}(y)^2|\le\kappa`$ for some (𝐥,ι). Let x<sub>0</sub> be a point where |φ<sub>ι(1)</sub>| is maximal, so |φ<sub>ι(1)</sub>(x<sub>0</sub>)| ≥ n<sup>−1/2</sup>. As n ≥ 1000, one of the two sides of x<sub>0</sub> in B contains at least 421 sites; by reflection we may assume that it is the right side. Consider the 3m ≤ 12 numbers E<sub>ι(i)</sub>, φ<sub>ι(i)</sub>(x<sub>0</sub>), φ<sub>ι(i)</sub>(x<sub>0</sub>+1). Choose a point of a fixed κ/C<sub>6</sub>-net in [−3,W+3]<sup>m</sup>×[−2,2]<sup>2m</sup> which approximates them, and let ψ<sub>i</sub> be the solutions of (3.3) which belong to it. If C<sub>6</sub> is large, depending only on W, then |ψ<sub>i</sub>−φ<sub>ι(i)</sub>| ≤ κ on {x<sub>0</sub>,…,x<sub>0</sub>+421}, because the solutions depend Lipschitz continuously on these numbers. As |φ<sub>ι(i)</sub>| ≤ 1, we get |S<sup>0</sup>(x)| ≤ κ+4·3κ = 13κ for x<sub>0</sub>+2 ≤ x ≤ x<sub>0</sub>+421 (this is the constant in (3.8) and (3.11), so the choice of C<sub>6</sub> has no influence on c<sub>3</sub>), and the net point satisfies the conditions of Step 3 (as κ ≤ g/4 and κ ≤ ½n<sup>−1/2</sup>). There are at most n choices of x<sub>0</sub>, two directions, finitely many 𝐥, and at most (C/κ)<sup>12</sup> points of the net. By (3.11) the probability is at most Cn κ<sup>−12</sup>κ<sup>14</sup> = Cnκ<sup>2</sup>. ∎

*Remark.* The smallness of S<sup>0</sup> on a long interval cannot be excluded for all potentials. Let V<sub>x</sub> = v<sub>1</sub> for even x, V<sub>x</sub> = v<sub>2</sub> for odd x, v<sub>1</sub> ≠ v<sub>2</sub>, let E<sub>1</sub>, E<sub>2</sub> be the solutions of (E−v<sub>1</sub>)(E−v<sub>2</sub>) = 4, and E<sub>3</sub> = v<sub>1</sub>, E<sub>4</sub> = v<sub>2</sub>. Let ψ<sub>1</sub>, ψ<sub>2</sub> be the solutions of (3.3) with the period 2 whose values at the sites 0, 1 are the orthonormal eigenvectors of $`\begin{pmatrix}v_1&2\\2&v_2\end{pmatrix}`$, let ψ<sub>3</sub> have the values 1, 0, −1, 0, …, and ψ<sub>4</sub> the values 0, 1, 0, −1, … at the sites 0, 1, 2, 3, … Then $`\psi_1^2+\psi_2^2-\psi_3^2-\psi_4^2=0`$ at all sites, and E<sub>1</sub>+E<sub>2</sub>−E<sub>3</sub>−E<sub>4</sub> = 0.

### 3.3 All combinations in a box

**Proposition 1.** *For all intervals B with n ≥ 1000 sites and all 0 < η ≤ 1*

```math
ℙ\bigl(|l\cdot E|\le\eta\text{ for some }l\inℤ^n,\ |l|\in\{2,4\},\ \textstyle\sum l_i=0\bigr)\le C\,n^{15}\eta^{1/32}.
```

*Proof.* For |l| = 2, and for l with two non-vanishing components 2, −2, use Lemma 3. The other l are given by the pairs (𝐥,ι) of Section 3.2; their number is at most Cn<sup>4</sup>. Let 0 < g ≤ 1 and κ = (c<sub>3</sub>g<sup>3</sup>/n)<sup>5</sup>. Outside of events of probability Cn<sup>2</sup>g+Cnκ<sup>2</sup> ≤ Cn<sup>2</sup>g we have 𝗀 ≥ g, and for every (𝐥,ι) there is y with |∂f<sub>𝐥,ι</sub>/∂V<sub>y</sub>| > κ. Fix (𝐥,ι), y, and the V<sub>x</sub>, x ≠ y, and divide [0,W] into at most C/(κg) intervals Q of length at most $`\frac1{32}\kappa g`$. Let V<sub>y</sub> ∈ Q be a point with 𝗀 ≥ g and |∂<sub>y</sub> f| > κ, f = f<sub>𝐥,ι</sub>. Since |∂E<sub>i</sub>/∂V<sub>y</sub>| ≤ 1, 𝗀 ≥ g/2 on Q. By perturbation theory

```math
\frac{\partial^2E_i}{\partial V_y^2}=2\sum_{k\ne i}\frac{\varphi_i(y)^2\varphi_k(y)^2}{E_i-E_k},
```

so |∂<sub>y</sub><sup>2</sup>E<sub>i</sub>| ≤ 4/g, |∂<sub>y</sub><sup>2</sup>f| ≤ 16/g and |∂<sub>y</sub> f| ≥ κ/2 on Q. Hence |f| ≤ η on a subset of Q of length at most 4η/κ. Therefore

```math
ℙ\bigl(\exists\,l\dots\bigr)\le Cn^2g+C\eta n^2+C\,n^4\cdot n\cdot\frac1{\kappa g}\cdot\frac\eta\kappa\le Cn^2g+C\eta n^2+C\,n^{15}g^{-31}\eta ,
```

and g = η<sup>1/32</sup> gives the assertion. ∎

### 3.4 The whole interval Λ<sub>N</sub>

**Proposition 2.** *Let d = 1 and T as in Section 2. The hypothesis (H) of Section 1.3 is true with γ<sub>0</sub> = γ/2, an absolute constant K<sub>0</sub>, c<sub>H</sub> = 1, and with constants C<sub>H</sub>, N<sub>0</sub> of which C<sub>H</sub> depends only on W and N<sub>0</sub> = 1000.*

*Proof.* Let N ≥ 1000, and let λ<sub>j</sub> be the eigenvalue of φ<sub>j</sub>, in the labelling of Lemma 2. Let ς<sub>0</sub> = 576. For x ∈ Λ = Λ<sub>N</sub> and integers 1000 ≤ r ≤ 2N let B(x,r) = [x−r,x+r]∩Λ. This interval has at least r+1 and at most 2r+1 sites. Let 𝒩<sub>t</sub> be the event that for all these x, r and all l ∈ ℤ<sup>B(x,r)</sup> with |l| ∈ {2,4}, ∑l<sub>i</sub> = 0, where the eigenvalues of H<sub>B(x,r)</sub> are numbered by the sites of B(x,r) in an arbitrary way,

```math
|l\cdot E(H_{B(x,r)})|\ge\eta(x,r):=(t\,w_x\,r)^{-\varsigma_0}.\qquad(3.12)
```

By Proposition 1 the probability of the complement is at most $`\sum_{x,r}C(2r+1)^{15}(t\,w_xr)^{-18}\le Ct^{-18}`$. Let t ≥ t<sub>1</sub>, where t<sub>1</sub> ≥ t<sub>0</sub> is sufficiently large, depending only on W. We show that on the intersection of 𝒩<sub>t</sub> with the event of Lemma 2

```math
|l\cdot\lambda|\ge\bigl(t\,w_j(1+\mathrm{diam}\,\mathrm{supp}\,l)\bigr)^{-K_0}\qquad(|l|\in\{2,4\},\ \textstyle\sum_il_i=0,\ j\in\mathrm{supp}\,l)\qquad(3.13)
```

with K<sub>0</sub> = 8ς<sub>0</sub>. With (2.5) this proves the proposition for t ≥ t<sub>1</sub>; for t < t<sub>1</sub> there is nothing to prove, if C<sub>H</sub> ≥ t<sub>1</sub>.

Let l, j be as in (3.13), R = diam supp l, 𝖰 = t w<sub>j</sub>(1+R). For i ∈ supp l we have w<sub>i</sub> ≤ w<sub>j</sub>(1+R), so by (2.4) t w<sub>x<sub>i</sub></sub> ≤ 𝖰<sup>3</sup> and |x<sub>i</sub>−i| ≤ C log 𝖰, hence |x<sub>i</sub>−x<sub>j</sub>| ≤ R + C log 𝖰. Let K be a large number which depends only on W; it is chosen before t<sub>1</sub>. Let r = min(2N,R+⌈K log 𝖰⌉+1000) and B = B(x<sub>j</sub>,r). We have w<sub>x<sub>j</sub></sub> ≤ 𝖰<sup>2</sup> and r ≤ 𝖰<sup>2</sup> for t ≥ t<sub>1</sub>, hence η(x<sub>j</sub>,r) ≥ 𝖰<sup>−6ς<sub>0</sub></sup>. If r = 2N, then B = Λ, and (3.13) follows from (3.12).

Let r < 2N. For i ∈ supp l let φ<sub>i</sub>′ be the restriction of φ<sub>i</sub> to B. Then (H<sub>B</sub>−λ<sub>i</sub>)φ<sub>i</sub>′ vanishes except possibly at the two ends of B, where its values are the values of −φ<sub>i</sub> at the neighbouring sites x<sub>j</sub>±(r+1) (if they belong to Λ). The distance of the sites of Λ∖B from x<sub>i</sub> is at least $`r+1-|x_i-x_j|\ge\frac12K\log𝖰`$. By (2.4)

```math
\|(H_B-\lambda_i)\varphi_i'\|\le\epsilon,\qquad\|\varphi_i-\varphi_i'\|\le\epsilon,\qquad\epsilon:=C\,𝖰^{9}\,𝖰^{-\gamma K/4}.
```

We choose K such that $`\epsilon\le\frac1{100}𝖰^{-6\varsigma_0}\le\frac1{100}\eta`$, η = η(x<sub>j</sub>,r). Let ψ<sub>k</sub>, E<sub>k</sub> be the normalised eigenvectors and eigenvalues of H<sub>B</sub>. By (3.12) with |l| = 2 the distances of the E<sub>k</sub> are at least η. Let k(i) be such that |E<sub>k</sub>−λ<sub>i</sub>| is minimal for k = k(i). From $`\sum_k\langle\psi_k,\varphi_i'\rangle^2(E_k-\lambda_i)^2\le\epsilon^2`$ and |E<sub>k</sub>−λ<sub>i</sub>| ≥ η/2 for k ≠ k(i) we get $`\sum_{k\ne k(i)}\langle\psi_k,\varphi_i'\rangle^2\le4\epsilon^2/\eta^2\le\frac1{100}`$. So $`\langle\psi_{k(i)},\varphi_i'\rangle^2\ge\frac9{10}`$ and |E<sub>k(i)</sub>−λ<sub>i</sub>| ≤ 2ϵ. If k(i) = k(i′) for i ≠ i′, then $`|\langle\varphi_i',\varphi_{i'}'\rangle|\ge\frac9{10}-\frac1{100}`$; but ⟨φ<sub>i</sub>,φ<sub>i′</sub>⟩ = 0 implies |⟨φ<sub>i</sub>′,φ′<sub>i′</sub>⟩| ≤ 3ϵ. So the k(i) are different, and (3.12) gives |∑<sub>i</sub> l<sub>i</sub> E<sub>k(i)</sub>| ≥ η. Therefore $`|l\cdot\lambda|\ge\eta-8\epsilon\ge\frac12\eta\ge\frac12𝖰^{-6\varsigma_0}\ge𝖰^{-8\varsigma_0}`$. ∎

## 4. Good potentials, scales, functions of logarithmic range

Sections 4–10 contain the proof of Theorem 2. So (H) is assumed, and d, T, W, b<sub>\*</sub> and C<sub>𝔞</sub> are given. C and c > 0 denote constants which depend only on these quantities and on the constants in (H), and "A small" means 0 < A ≤ A<sub>0</sub> with A<sub>0</sub> depending only on them. No constant depends on N, on b with (1.3), on the profile 𝔞, on α<sub>0</sub> ∈ [0,½], or on the choice of a good potential below.

### 4.1 Numbers

Let s = ⅒, as in [A] and [D], κ = 1/32, n<sub>\*</sub> = 11/8, and for j ∈ J

```math
\nu_j=a_j^{\,n_*-3\kappa},\qquad\tau_j=a_j^{\,n_*-2\kappa},\qquad I_j=a_j^{\,n_*-\kappa},\qquad\hat I_j=2^{-16}a_j^{1+\kappa},
```

$`m_0=\lfloor\frac\kappa{10}\log_2\frac1A\rfloor`$ and $`g_{0,j}=2^{-m_0}/\tau_j`$. The exponents of ν<sub>j</sub>, τ<sub>j</sub>, I<sub>j</sub> are 41/32, 42/32, 43/32. We have I<sub>j</sub> ≤ τ<sub>j</sub> ≤ ν<sub>j</sub> ≤ a<sub>j</sub> ≤ A, and

```math
A^{\kappa/10}\le2^{-m_0}\le2A^{\kappa/10},\qquad\tau_j\le2^{-m_0},\qquad1\le g_{0,j}\le\tau_j^{-1},\qquad(4.1)
```
```math
I_j^2=\nu_jI_j\,a_j^{2\kappa},\qquad a_j^{2n_*}=\nu_jI_j\,a_j^{4\kappa},\qquad2n_*=\tfrac{11}4 .\qquad(4.2)
```

ν<sub>j</sub> will be the lower bound for the divisors at the site j, I<sub>j</sub> the unit of the action variable, and 2τ<sub>j</sub> the length of the edges of the boxes of parameters. The first relation in (4.2) says that the twist, in the unit I<sub>j</sub>, is smaller than the divisors. The second one says the same of the coupling which remains after the first normal form; its size will be nearly a<sub>j</sub><sup>3</sup> ≤ a<sub>j</sub><sup>2n<sub>\*</sub></sup>.

*The numbers β, ℓ<sub>\*</sub>, C<sub>0</sub>, M<sub>0</sub>, ρ<sub>0</sub>.* All losses which come from the potential and from the profile will be absorbed in factors a<sub>j</sub><sup>−β</sup>. Here β ∈ (0,1/100] is a small number which depends only on d. ℓ<sub>\*</sub> ∈ ℕ also depends only on d; it is the largest range (in a logarithmic unit) which occurs. Both are chosen at the end of the proof (Section 10.5). Then let

```math
C_0=\tfrac{40}{\gamma_0}(3n_*+24+2d),\qquad M_0=\max\bigl(4K_0/\beta,\,200\,d\bigr),\qquad\rho_0=\frac\beta{\ell_*C_0},
```

so that ρ<sub>0</sub> ≤ 10<sup>−5</sup>γ<sub>0</sub>. *Let 𝔞 be a profile with the constants M<sub>0</sub>, ρ<sub>0</sub>, C<sub>𝔞</sub>, and a<sub>x</sub> = A𝔞<sub>x</sub>.* By (1.4)

```math
a_x^p\le C_{𝔞}^{|p|}\,e^{|p|\rho_0|x-y|}\,a_y^p\qquad(x,y\in J,\ p\inℝ),\qquad(4.3)
```

and, since M<sub>0</sub> ≥ 200d, ∑<sub>j∈J</sub> a<sub>j</sub><sup>x</sup> ≤ CA<sup>x</sup> for x ≥ 1/128, where C depends also on x. If |p| ≤ 100, the factor e<sup>|p|ρ<sub>0</sub>|x−y|</sup> in (4.3) is at most e<sup>γ<sub>0</sub>|x−y|/1000</sup>, and it is negligible in comparison with the exponential decay of the eigenfunctions. In particular

```math
\sum_{j\in J}a_j^{p}\,e^{-\gamma|x-j|}\le C\,a_x^p\qquad(x\in J,\ |p|\le100,\ \gamma\ge\tfrac1{100}\gamma_0).\qquad(4.4)
```

*The relation ≺.* For families X = (X<sub>k</sub>), Y = (Y<sub>k</sub>) of nonnegative numbers, X ≺ Y (or X<sub>k</sub> ≺ Y<sub>k</sub>) means: there are a number C′ which depends only on d, uniformly for β ∈ (0,1/100], and a constant C, which may depend also on the integers ℓ, n, … which occur in the context, such that X<sub>k</sub> ≤ Ca<sub>k</sub><sup>−C′β</sup> Y<sub>k</sub> for all k and all small A. The relation is transitive and compatible with sums and products of a finite number of terms, and with positive powers. It is used finitely often in Sections 4–10. The number of these uses and the numbers C′ do not depend on β, K<sub>0</sub> and γ<sub>0</sub>. We shall choose β such that C′β ≤ κ/1000 for all numbers C′ which occur. So

```math
X_k\prec a_k^x\quad\text{implies}\quad X_k\le a_k^{x-\kappa/500}\ \text{ for all }k,\text{ if }A\text{ is small}.\qquad(4.5)
```

### 4.2 Good potentials

Let N ∈ ℕ∪{∞}, Λ<sub>∞</sub> = J. A potential V ∈ [0,W]<sup>Λ<sub>N</sub></sup> is called *good*, if H<sub>V,N</sub> (the restriction of V+T to ℓ<sup>2</sup>(Λ<sub>N</sub>)) has an orthonormal basis of real eigenvectors φ<sub>j</sub>, j ∈ Λ<sub>N</sub>, of ℓ<sup>2</sup>(Λ<sub>N</sub>), with eigenvalues λ<sub>j</sub>, such that for all j, x ∈ Λ<sub>N</sub> and all l ∈ ℤ<sup>Λ<sub>N</sub></sup> with finite support, |l| ∈ {2,4}, ∑<sub>i</sub> l<sub>i</sub> = 0, l<sub>j</sub> ≠ 0

```math
|\varphi_j(x)|\le a_j^{-\beta}e^{-\gamma_0|x-j|},\qquad\sum_{y\in\Lambda_N}\varphi_j(y)^4\ge a_j^\beta,\qquad|l\cdot\lambda|\ge a_j^\beta\,(1+\mathrm{diam}\,\mathrm{supp}\,l)^{-K_0}.\qquad(4.6)
```

We use (H) with t = A<sup>−β/(4K<sub>0</sub>)</sup>. By (1.4) $`w_j^{M_0}\le C_{𝔞}A/a_j`$, and M<sub>0</sub> ≥ 4K<sub>0</sub>/β. So for small A

```math
(t\,w_j)^{K_0}\le A^{-\beta/4}\Bigl(\frac{C_{𝔞}A}{a_j}\Bigr)^{K_0/M_0}\le A^{-\beta/4}\Bigl(\frac{C_{𝔞}A}{a_j}\Bigr)^{\beta/4}\le C\,a_j^{-\beta/4}\le a_j^{-\beta/2}.
```

Hence for N ≥ N<sub>0</sub> and small A

```math
ℙ\bigl(V|_{\Lambda_N}\text{ is good}\bigr)\ge1-CA^{c}.\qquad(4.7)
```

### 4.3 Sets of logarithmic diameter

Let

```math
\varrho_k=C_0\log\tfrac1{a_k}\quad(k\in J);\qquad\text{we have}\quad\tfrac1{40}\gamma_0C_0=3n_*+24+2d .\qquad(4.8)
```

For ℓ ∈ ℕ let ℛ<sub>ℓ</sub> be the set of the finite non-empty sets 𝖠 ⊂ J with diam 𝖠 ≤ ℓϱ<sub>k</sub> for all k ∈ 𝖠. Non-empty subsets of elements of ℛ<sub>ℓ</sub> are elements of ℛ<sub>ℓ</sub>. Let 1 ≤ ℓ ≤ ℓ<sub>\*</sub>. For small A the following is true.

* (R1) If j, k ∈ 𝖠 ∈ ℛ<sub>ℓ</sub>, or if |j−k| ≤ ℓϱ<sub>k</sub>, then $`a_j^x\le C_{𝔞}^{|x|}a_k^{x-|x|\beta}`$ for x ∈ ℝ, and ϱ<sub>j</sub> ≤ 2ϱ<sub>k</sub>. So a<sub>j</sub><sup>x</sup> ≺ a<sub>k</sub><sup>x</sup>, if |x| is bounded by a number which depends only on d.
* (R2) If 𝖠, 𝖠<sub>1</sub>, 𝖠<sub>2</sub>, … ∈ ℛ<sub>ℓ</sub> (finitely many sets, their number is arbitrary) and 𝖠∩𝖠<sub>i</sub> ≠ ∅ for all i, then 𝖠∪⋃<sub>i</sub> 𝖠<sub>i</sub> ∈ ℛ<sub>10ℓ</sub>.
* (R3) The number of the j ∈ J with |j−k| ≤ ℓϱ<sub>k</sub> is ≺ 1, and (1+ℓϱ<sub>k</sub>)<sup>K<sub>0</sub></sup> ≺ 1.
* (R4) If {j,k} ∉ ℛ<sub>1</sub>, then |j−k| > ½ϱ<sub>j</sub> and |j−k| > ½ϱ<sub>k</sub>.

*Proof.* (R1) As |j−k| ≤ ℓϱ<sub>k</sub>, we have $`\rho_0|j-k|\le\rho_0\ell_*C_0\log\frac1{a_k}=\beta\log\frac1{a_k}`$, and (4.3) gives the first inequality. With x = −1 it follows that $`\log\frac1{a_j}\le\log C_{𝔞}+(1+\beta)\log\frac1{a_k}\le2\log\frac1{a_k}`$ for small A. (R3) A power of 1+ℓϱ<sub>k</sub> is at most Ca<sub>k</sub><sup>−β</sup>. (R2) If k ∈ 𝖠, then with j ∈ 𝖠∩𝖠<sub>i</sub> diam 𝖠<sub>i</sub> ≤ ℓϱ<sub>j</sub> ≤ 2ℓϱ<sub>k</sub>, so the union has at most the diameter 5ℓϱ<sub>k</sub>. If k ∈ 𝖠<sub>i</sub>, choose j ∈ 𝖠∩𝖠<sub>i</sub>; then the diameter is at most 5ℓϱ<sub>j</sub> ≤ 10ℓϱ<sub>k</sub>. (R4) If |j−k| ≤ ½ϱ<sub>k</sub>, then by (R1) with x = 1 $`\log\frac1{a_j}\ge(1-\beta)\log\frac1{a_k}-\log C_{𝔞}\ge\frac12\log\frac1{a_k}`$ for small A, so |j−k| ≤ min(ϱ<sub>j</sub>,ϱ<sub>k</sub>), i.e. {j,k} ∈ ℛ<sub>1</sub>. By symmetry the same is true if |j−k| ≤ ½ϱ<sub>j</sub>. ∎

Only finitely many values of ℓ will occur, they depend only on d, and ℓ<sub>\*</sub> is their maximum. "A small" includes that (R1)–(R4) hold for them.

### 4.4 Polynomials

*In the rest of Sections 4–9 we fix N ∈ ℕ, N ≥ N<sub>0</sub>, Λ = Λ<sub>N</sub>, and a good potential V<sup>0</sup> ∈ [0,W]<sup>Λ</sup> with φ<sub>j</sub>, λ<sub>j</sub> as in (4.6). U = (φ<sub>j</sub>(x))<sub>x,j∈Λ</sub> is an orthogonal matrix.* All estimates are uniform in N and V<sup>0</sup>.

We use complex variables u<sub>j</sub>, j ∈ Λ, and real variables h<sub>x</sub>, x ∈ Λ. The h<sub>x</sub> are parameters (changes of the potential), and they are counted with the degree 2. For n ≥ 2, ℓ ≥ 1 let 𝒫<sub>n,ℓ</sub> be the set of the polynomials

```math
G=\sum G_{𝐚𝐚'𝐜}\,u^{𝐚}\bar u^{𝐚'}h^{𝐜},\qquad|𝐚|+|𝐚'|+2|𝐜|=n,\qquad\mathrm{supp}(𝐚,𝐚',𝐜)\inℛ_\ell\text{ if }G_{𝐚𝐚'𝐜}\ne0,
```

and we write G ≺ 1 if $`\max\{|G_{𝐚𝐚'𝐜}|:k\in\mathrm{supp}(𝐚,𝐚',𝐜)\}\prec1`$ (k ∈ Λ). The Poisson bracket is

```math
\{G,H\}=-\mathrm i\sum_{j\in\Lambda}\Bigl(\frac{\partial G}{\partial u_j}\frac{\partial H}{\partial\bar u_j}-\frac{\partial G}{\partial\bar u_j}\frac{\partial H}{\partial u_j}\Bigr),\qquad\mathrm{ad}_FG=\{G,F\}.\qquad(4.9)
```

If H is real, $`\frac d{dt}G(u(t))=\{G,H\}(u(t))`$ for the solutions of $`\mathrm i\dot u_j=\partial H/\partial\bar u_j`$. With $`N_\lambda=\sum_{j\in\Lambda}\lambda_j|u_j|^2`$ we have

```math
\{N_\lambda,u^{𝐚}\bar u^{𝐚'}h^{𝐜}\}=\mathrm i\bigl((𝐚-𝐚')\cdot\lambda\bigr)u^{𝐚}\bar u^{𝐚'}h^{𝐜}.\qquad(4.10)
```

**Lemma 5.** *Let G ∈ 𝒫<sub>n,ℓ</sub>, H ∈ 𝒫<sub>n′,ℓ′</sub>, G ≺ 1, H ≺ 1. Then $`\{G,H\}\in𝒫_{n+n'-2,\,10(\ell+\ell')}`$ and {G,H} ≺ 1.*

*Proof.* A monomial of {G,H} comes from a monomial of G and a monomial of H with a common index j. Its support is contained in the union 𝖠 of the two supports, and 𝖠 ∈ ℛ<sub>10(ℓ+ℓ′)</sub> by (R2). Let k ∈ 𝖠. By (R3) the number of these pairs is ≺ 1, since all elements of 𝖠 lie in the ball of radius 10(ℓ+ℓ′)ϱ<sub>k</sub> around k. By (R1) the coefficients are ≺ 1 also with respect to k, and the differentiations give a factor of at most nn′. ∎

*Sizes.* If |u<sub>i</sub>| ≤ a<sub>i</sub><sup>1/2−2β</sup> and |h<sub>x</sub>| ≤ a<sub>x</sub> for all i, x, then by (R1) a monomial of a polynomial G ∈ 𝒫<sub>n,ℓ</sub>, G ≺ 1, whose support contains k, has a modulus ≺ a<sub>k</sub><sup>n/2</sup>.

### 4.5 Series

We use series in (θ,y,η). For $`\lambda=(l,m,\alpha)\inℤ^\Lambda\timesℕ_0^\Lambda\timesℕ_0^\Lambda`$ let $`e_\lambda=e^{\mathrm il\cdot\theta}y^m\eta^\alpha`$, |λ| = |l|+|m|+|α|, $`\mathrm{supp}\,\lambda=\{j:(l_j,m_j,\alpha_j)\ne0\}`$, and λ ∋ k means k ∈ supp λ. (From here on λ without an index is such a triple; the numbers λ<sub>j</sub> are the eigenvalues.) Let ℱ<sub>ℓ</sub> be the set of the series F = ∑<sub>λ</sub> F<sub>λ</sub> e<sub>λ</sub> such that |l| ≤ ℓ and supp λ ∈ ℛ<sub>ℓ</sub> for all λ ≠ 0 with F<sub>λ</sub> ≠ 0. For 0 ≤ σ ≤ 2 let

```math
𝗇_{k,\sigma}(F)=\Bigl(\sum_{\lambda\ni k}|F_\lambda|^se^{s\sigma|\lambda|}\Bigr)^{1/s}\qquad(k\in\Lambda).\qquad(4.11)
```

For 𝖨 = I or 𝖨 = Î let $`\{F,G\}_{𝖨}=\sum_j𝖨_j^{-1}(\partial_{\theta_j}F\,\partial_{y_j}G-\partial_{y_j}F\,\partial_{\theta_j}G)`$.

**Lemma 6.** *Let F ∈ ℱ<sub>ℓ</sub>, G ∈ ℱ<sub>ℓ′</sub>, 𝗇<sub>k,σ</sub>(F) ≺ a<sub>k</sub><sup>x</sup>, 𝗇<sub>k,σ</sub>(G) ≺ a<sub>k</sub><sup>x′</sup>, 0 < δ ≤ 1, δ ≤ σ ≤ 2. Then {F,G}<sub>𝖨</sub> ∈ ℱ<sub>10(ℓ+ℓ′)</sub> and $`𝗇_{k,\sigma-\delta}(\{F,G\}_{𝖨})\prec𝖨_k^{-1}a_k^{x+x'}`$ (with constants which depend also on δ).*

*Proof.* We have $`\{F,G\}_{𝖨}=\sum_j𝖨_j^{-1}\sum_{\lambda\ni j,\,\mu\ni j}\mathrm i(l_jm_j'-m_jl_j')F_\lambda G_\mu\,y_j^{-1}e_{\lambda+\mu}`$ with λ = (l,m,α), μ = (l′,m′,α′). The support of such a monomial is contained in supp λ∪supp μ ∈ ℛ<sub>10(ℓ+ℓ′)</sub>. If it contains k, then k ∈ supp λ, |j−k| ≤ ℓϱ<sub>k</sub>, or k ∈ supp μ, |j−k| ≤ ℓ′ϱ<sub>k</sub>. As $`|l_jm_j'-m_jl_j'|\le|\lambda||\mu|`$ and $`n^s\le n\le\frac4\delta e^{s\delta n}`$ for n ∈ ℕ, 𝗇<sub>k,σ−δ</sub>({F,G}<sub>𝖨</sub>)<sup>s</sup> is at most

```math
\Bigl(\frac4\delta\Bigr)^2\Bigl[𝗇_{k,\sigma}(F)^s\sum_{|j-k|\le\ell\varrho_k}{}^{\!\!\!\!*}\,𝖨_j^{-s}𝗇_{j,\sigma}(G)^s+𝗇_{k,\sigma}(G)^s\sum_{|j-k|\le\ell'\varrho_k}{}^{\!\!\!\!*}\,𝖨_j^{-s}𝗇_{j,\sigma}(F)^s\Bigr],
```

where the star means that j and k belong to a common element of ℛ<sub>ℓ</sub>, respectively ℛ<sub>ℓ′</sub>. Now use (R1) and (R3). ∎

## 5. The first normal form

### 5.1 The Hamiltonian in the eigenfunctions of H<sub>V<sup>0</sup>,N</sub>

We consider (1.1) on Λ = Λ<sub>N</sub>, with the potential V = V<sup>0</sup>+h, h ∈ ℝ<sup>Λ</sup>, and the restriction of T to Λ×Λ. It is the system $`\mathrm i\dot q_x=\partial H/\partial\bar q_x`$ with the Hamiltonian $`\langle q,H_{V,N}q\rangle+\frac12\sum_{x\in\Lambda}b_x|q_x|^4`$. We put

```math
q=Uu,\qquad\text{i.e.}\quad q_x=\sum_{j\in\Lambda}\varphi_j(x)u_j,\qquad u_j=\sum_{x\in\Lambda}\varphi_j(x)q_x .\qquad(5.1)
```

As U is real and orthogonal, the system becomes $`\mathrm i\dot u_j=\partial H^{(N)}/\partial\bar u_j`$ (j ∈ Λ) with

```math
H^{(N)}=N_\lambda+P,\qquad N_\lambda=\sum_{j\in\Lambda}\lambda_j|u_j|^2,\qquad P=\sum_{x\in\Lambda}h_x|(Uu)_x|^2+\frac12\sum_{x\in\Lambda}b_x|(Uu)_x|^4 .\qquad(5.2)
```

P is a polynomial in u, ū, h of degree 4 in the sense of Section 4.4. Its monomials are h<sub>x</sub> u<sub>i</sub> ū<sub>j</sub> with the coefficient φ<sub>i</sub>(x)φ<sub>j</sub>(x), and u<sub>i</sub> u<sub>j</sub> ū<sub>m</sub> ū<sub>n</sub> with coefficients which are bounded by $`2b_*\sum_x|\varphi_i\varphi_j\varphi_m\varphi_n|(x)`$. Let 𝖠 = supp(𝐚,𝐚′,𝐜) be the support of a monomial. In the first case diam 𝖠 ≤ |x−i|+|x−j|. In the second case $`\mathrm{diam}\,𝖠\le|x-i|+|x-j|+|x-m|+|x-n|`$ for every x. So by (4.6)

```math
|P_{𝐚𝐚'𝐜}|\le C\,\bigl(\max_{j\in𝖠}a_j^{-\beta}\bigr)^4e^{-\gamma_0\,\mathrm{diam}\,𝖠/2}.\qquad(5.3)
```

We write P = P<sup>≤</sup>+P<sup>></sup>, where P<sup>≤</sup> contains the terms with 𝖠 ∈ ℛ<sub>1</sub>. By (5.3) and (R1) P<sup>≤</sup> ∈ 𝒫<sub>4,1</sub>, P<sup>≤</sup> ≺ 1.

*The diagonal part.* Let

```math
S_{jx}=\varphi_j(x)^2,\qquad G_j=\sum_{x\in\Lambda}b_x\varphi_j(x)^4,\qquad B_{ij}=(2-\delta_{ij})\sum_{x\in\Lambda}b_xS_{ix}S_{jx}\qquad(i,j,x\in\Lambda),\qquad(5.4)
```

so G<sub>j</sub> = B<sub>jj</sub>. Let S<sup>≤</sup><sub>jx</sub> = S<sub>jx</sub> if {j,x} ∈ ℛ<sub>1</sub>, and S<sup>≤</sup><sub>jx</sub> = 0 otherwise; B<sup>≤</sup><sub>ij</sub> = B<sub>ij</sub> if {i,j} ∈ ℛ<sub>1</sub>, and B<sup>≤</sup><sub>ij</sub> = 0 otherwise. By (1.3) and (4.6) all G<sub>j</sub> have the same sign, and

```math
a_j^\beta\le|G_j|\le b_*,\qquad0\le S_{jx}\le a_j^{-2\beta}e^{-2\gamma_0|x-j|},\qquad|B_{ij}|\le2b_* .\qquad(5.5)
```

(For the last inequality use S<sub>jx</sub> ≤ 1 and ∑<sub>x</sub> S<sub>ix</sub> = 1.) The condition on the signs in (1.3) is used below only through the lower bound |G<sub>j</sub>| ≥ a<sub>j</sub><sup>β</sup>. The sum of the terms of P<sup>≤</sup> with 𝐚 = 𝐚′ is

```math
Z_4=\sum_{j\in\Lambda}(S^\le h)_j|u_j|^2+\frac12\sum_{i,j\in\Lambda}B^\le_{ij}|u_i|^2|u_j|^2 .\qquad(5.6)
```

### 5.2 The transformation

Let K<sub>1</sub> be the smallest integer with

```math
\tfrac1{10}K_1\ge3n_*+23+2d .\qquad(5.7)
```

If the flow φ<sub>F</sub><sup>t</sup> of $`\mathrm i\dot u_j=\partial F/\partial\bar u_j`$, F real, is defined for 0 ≤ t ≤ 1, Taylor's formula in t gives, by $`\frac d{dt}G\circ\varphi_F^t=(\mathrm{ad}_FG)\circ\varphi_F^t`$,

```math
G\circ\varphi_F^1=\sum_{n=0}^{K_1}\frac1{n!}\mathrm{ad}_F^nG+\int_0^1\frac{(1-t)^{K_1}}{K_1!}(\mathrm{ad}_F^{K_1+1}G)\circ\varphi_F^t\,dt .\qquad(5.8)
```

The variables h<sub>x</sub> are constant along these flows.

**Lemma 7.** *There are ℓ<sub>0</sub>, n<sub>max</sub> ∈ ℕ, depending only on d, and real polynomials F<sub>B</sub> ∈ 𝒫<sub>4,ℓ<sub>0</sub></sub>, T<sub>1,n</sub> ∈ 𝒫<sub>n,ℓ<sub>0</sub></sub> (6 ≤ n ≤ n<sub>max</sub>), T<sub>2,n</sub> ∈ 𝒫<sub>n,ℓ<sub>0</sub></sub> (2K<sub>1</sub>+4 ≤ n ≤ n<sub>max</sub>), all of them ≺ 1, such that with T<sub>i</sub> = ∑<sub>n</sub> T<sub>i,n</sub>, wherever the flow is defined,*

```math
(N_\lambda+P^\le)\circ\varphi_{F_B}^1=N_\lambda+Z_4+T_1+\int_0^1\frac{(1-t)^{K_1}}{K_1!}\,T_2\circ\varphi_{F_B}^t\,dt .\qquad(5.9)
```

*Proof.* Let F<sub>B</sub> have the coefficients

```math
(F_B)_{𝐚𝐚'𝐜}=\frac{\mathrm i\,P_{𝐚𝐚'𝐜}}{(𝐚-𝐚')\cdot\lambda}\quad\text{if }𝐚\ne𝐚',\ \mathrm{supp}(𝐚,𝐚',𝐜)\inℛ_1,
```

and all other coefficients 0. For these monomials |𝐚| = |𝐚′| ∈ {1,2}. So l = 𝐚−𝐚′ satisfies ∑<sub>i</sub> l<sub>i</sub> = 0 and |l| ∈ {2,4}. Let k ∈ 𝖠 = supp(𝐚,𝐚′,𝐜) ∈ ℛ<sub>1</sub> and j ∈ supp l ⊂ 𝖠. By (4.6), (R1) and (R3) $`|l\cdot\lambda|^{-1}\le a_j^{-\beta}(1+\varrho_k)^{K_0}\prec1`$. Hence F<sub>B</sub> ≺ 1. The coefficients of P are real and symmetric in (𝐚,𝐚′), so F<sub>B</sub> is real. By (4.10)

```math
\mathrm{ad}_{F_B}N_\lambda=\{N_\lambda,F_B\}=Z_4-P^\le .
```

Insert this into (5.8) for G = N<sub>λ</sub>+P<sup>≤</sup>, F = F<sub>B</sub>. The sum over n is N<sub>λ</sub>+Z<sub>4</sub>+T<sub>1</sub> with

```math
T_1=\sum_{n=1}^{K_1}\frac1{n!}\mathrm{ad}_{F_B}^nP^\le+\sum_{n=1}^{K_1-1}\frac1{(n+1)!}\mathrm{ad}_{F_B}^n(Z_4-P^\le),
```

and $`T_2=\mathrm{ad}_{F_B}^{K_1+1}(N_\lambda+P^\le)=\mathrm{ad}_{F_B}^{K_1}(Z_4-P^\le)+\mathrm{ad}_{F_B}^{K_1+1}P^\le`$. The operator ad<sub>F<sub>B</sub></sub> raises the degree by 2. So the terms of T<sub>1</sub> have at least the degree 6, and those of T<sub>2</sub> at least the degree 4+2K<sub>1</sub>. By Lemma 5 all these polynomials are ≺ 1, with supports in ℛ<sub>ℓ<sub>0</sub></sub> for some ℓ<sub>0</sub> which depends only on K<sub>1</sub>, i.e. only on d. The bracket (4.9) of two real functions is real, so T<sub>1</sub>, T<sub>2</sub> are real. ∎

*The sizes.* At the points which we shall consider, T<sub>1</sub> has at the site k nearly the size a<sub>k</sub><sup>3</sup>, and 3 > 2n<sub>\*</sub>. So by (4.2) one normal form step is sufficient. The terms h<sub>x</sub>|(Uu)<sub>x</sub>|<sup>2</sup> will have nearly the size a<sub>x</sub><sup>2+κ</sup>.

## 6. The effective potential, boxes of parameters, first exclusion

### 6.1 Boxes of potentials

For x ∈ Λ = Λ<sub>N</sub> let 𝗐<sub>x</sub> = W/⌈Wa<sub>x</sub><sup>−1−κ</sup>⌉. For small A $`\frac12a_x^{1+\kappa}\le𝗐_x\le a_x^{1+\kappa}`$. The interval [0,W] is the union of the intervals [n𝗐<sub>x</sub>,(n+1)𝗐<sub>x</sub>], 0 ≤ n < W/𝗐<sub>x</sub>, and [0,W]<sup>Λ</sup> is the union of the corresponding boxes 𝖰 = ∏<sub>x∈Λ</sub> 𝖰<sub>x</sub>, whose interiors are disjoint. *For every box 𝖰 which contains a good potential we choose one, V<sup>0</sup> = V<sup>0</sup>(𝖰) ∈ 𝖰.* In Sections 6–9 a box 𝖰 and V<sup>0</sup> are fixed, and $`\varphi_j,\lambda_j,U,S,G_j,B,F_B,\dots`$ belong to this V<sup>0</sup>. Let

```math
{𝖠𝗇}_N=\{q\inℂ^\Lambda:\alpha_0a_x\le|q_x|^2\le a_x\ (x\in\Lambda)\},\qquad𝒰=\{(h,u)\inℝ^\Lambda\timesℂ^\Lambda:\ V^0+h\in𝖰,\ Uu\in{𝖠𝗇}_N\}.
```

𝒰 is compact. Let 𝐏 be the uniform distribution on 𝒰. Given that V|<sub>Λ</sub>∈ 𝖰, the pair (V|<sub>Λ</sub>,q(0)|<sub>Λ</sub>) is uniformly distributed on $`𝖰\times{𝖠𝗇}_N`$. So $`(h,u)=(V|_\Lambda-V^0,U^Tq(0)|_\Lambda)`$ has the conditional distribution 𝐏, since U is orthogonal. For (h,u) ∈ 𝒰 and small A

```math
|h_x|\le a_x^{1+\kappa},\qquad|u_j|\le\sum_{x\in\Lambda}|\varphi_j(x)|a_x^{1/2}\le a_j^{-\beta}\sum_{x\in\Lambda}e^{-\gamma_0|x-j|}a_x^{1/2}\le a_j^{\frac12-2\beta}.\qquad(6.1)
```

(For the last inequality see (4.4).)

### 6.2 The effective potential

For (h,u) ∈ 𝒰 with u<sub>j</sub> ≠ 0 for all j let ξ<sub>j</sub> = |u<sub>j</sub>|<sup>2</sup> and

```math
v_j=-G_j\xi_j,\qquad\theta_j^0=-\arg u_j\in𝕋,\qquad g_x=h_x+2b_x\sum_{j\in\Lambda}S^\le_{jx}\xi_j\qquad(j,x\in\Lambda).\qquad(6.2)
```

We use (g,v,θ<sup>0</sup>) as coordinates. The Lebesgue measure on ℂ<sup>Λ</sup> is a constant multiple of ∏<sub>j</sub> dξ<sub>j</sub> dθ<sub>j</sub><sup>0</sup>, and for fixed u the map h ↦ g is a translation. So in these coordinates 𝐏 has a constant density on (the image of) 𝒰.

*Remark (why these coordinates).* By perturbation theory and (5.6) the frequency of the j-th eigenfunction is $`\omega_j\approx\lambda_j+(Sh)_j+\sum_iB_{ji}|u_i|^2`$. Here

```math
(Sh)_j+\sum_iB_{ji}|u_i|^2=\sum_x\varphi_j(x)^2\Bigl(h_x+2b_x\sum_i\varphi_i(x)^2|u_i|^2\Bigr)-G_j|u_j|^2 .
```

The bracket is the potential which acts on a small perturbation of the solution, averaged over the angles. If this effective potential is kept fixed, ω<sub>j</sub> depends in first approximation only on the action of the same eigenfunction. The matrix B itself is not diagonally dominant, because neighbouring eigenfunctions may overlap strongly. This difficulty disappears, since the potential can be used as a further parameter.

**Lemma 8.** *For small A*

```math
S^\le h+B^\le\xi=S^\le g+v+\Delta\xi,\qquad\Delta_{ij}\ne0\Rightarrow\{i,j\}\inℛ_{10},\qquad|\Delta_{ij}|\le a_j^{10}\quad(i,j\in\Lambda).\qquad(6.3)
```

*Proof.* The equation holds with $`\Delta_{ij}=B^\le_{ij}+\delta_{ij}G_j-2\sum_xb_xS^\le_{ix}S^\le_{jx}`$. Δ is symmetric. If {i,j} ∈ ℛ<sub>1</sub>, then by (5.4) $`\Delta_{ij}=2\sum_xb_x(S_{ix}S_{jx}-S^\le_{ix}S^\le_{jx})`$, and only those x contribute for which {i,x} ∉ ℛ<sub>1</sub> or {j,x} ∉ ℛ<sub>1</sub>. By (R4) |i−x| > ½ϱ<sub>i</sub> or |j−x| > ½ϱ<sub>j</sub>. If {i,j} ∉ ℛ<sub>1</sub>, then $`\Delta_{ij}=-2\sum_xb_xS_{ix}^\le S_{jx}^\le`$, and only the x with {i,x}, {j,x} ∈ ℛ<sub>1</sub> contribute. If there is such an x, {i,j} ∈ ℛ<sub>10</sub> by (R2), and |i−j| > ½ϱ<sub>i</sub> by (R4). So in both cases {i,j} ∈ ℛ<sub>10</sub>, and $`|i-x|+|j-x|>\frac12\min(\varrho_i,\varrho_j)`$ for all x which contribute. By (5.5)

```math
|\Delta_{ij}|\le2b_*a_i^{-2\beta}a_j^{-2\beta}\sum_xe^{-\gamma_0(|i-x|+|j-x|)}e^{-\frac12\gamma_0\min(\varrho_i,\varrho_j)}\le Ca_i^{-2\beta}a_j^{-2\beta}\max(a_i,a_j)^{\gamma_0C_0/2} .
```

By (4.8) γ<sub>0</sub>C<sub>0</sub>/2 ≥ 20. So the last factor is at most max(a<sub>i</sub>,a<sub>j</sub>)<sup>20</sup>, and by (R1) a<sub>i</sub> can be replaced by a<sub>j</sub> with a small loss. ∎

### 6.3 Boxes of actions

The boxes

```math
𝖡=\prod_{j\in\Lambda}[v_j^0-\tau_j,v_j^0+\tau_j],\qquad v_j^0\in(2ℤ+1)\tau_j,
```

cover ℝ<sup>Λ</sup>, and their interiors are disjoint. We use only the boxes with v<sub>j</sub><sup>0</sup>/G<sub>j</sub> < 0 for all j ∈ Λ; they cover all v which occur in (6.2). (The boundaries of the boxes 𝖡 and 𝖰 form null sets, which are removed from all sets of good points.) 𝖡×{(g,θ<sup>0</sup>)} denotes the set of the points with the coordinates (g,v,θ<sup>0</sup>), v ∈ 𝖡. *We shall always fix 𝖡, g and θ<sup>0</sup>, and use v ∈ 𝖡, or η ∈ [−1,1]<sup>Λ</sup> with v<sub>j</sub> = v<sub>j</sub><sup>0</sup> + τ<sub>j</sub> η<sub>j</sub>, as the parameter.* So ξ<sub>j</sub> = −v<sub>j</sub>/G<sub>j</sub> and $`h_x=g_x-2b_x\sum_jS_{jx}^\le\xi_j`$ are the functions

```math
\xi_j=\xi_j^0-\frac{\tau_j}{G_j}\eta_j,\qquad h_x=h_x^0+2b_x\sum_{j\in\Lambda}S^\le_{jx}\frac{\tau_j}{G_j}\eta_j,\qquad(6.4)
```

where ξ<sub>j</sub><sup>0</sup>, h<sub>x</sub><sup>0</sup> are the values at η = 0. By (5.5) and (R1), (R3) the coefficients of the η<sub>j</sub> in ξ<sub>j</sub> are ≺ τ<sub>j</sub>, and those in h<sub>x</sub> are ≺ τ<sub>x</sub>, and their number is ≺ 1.

Assume that 𝖡×{(g,θ<sup>0</sup>)} ⊂ 𝒰, and that ξ<sub>j</sub> ≥ a<sub>j</sub><sup>1+κ</sup> for all j at one point of this set. As $`\tau_j/|G_j|\le a_j^{n_*-2\kappa-\beta}`$ and n<sub>\*</sub> − 2κ − β > 1+κ, and by (6.1), for small A

```math
\tfrac12a_j^{1+\kappa}\le\xi_j,\xi_j^0\le a_j^{1-4\beta},\qquad|h_x|,|h_x^0|\le a_x^{1+\kappa}\qquad\text{for all }\eta\in[-1,1]^\Lambda .\qquad(6.5)
```

### 6.4 The approximate normal coordinates of the given point

Let 𝒥<sub>j</sub> = |u<sub>j</sub>|<sup>2</sup>. For (h,u) ∈ ℝ<sup>Λ</sup>×ℂ<sup>Λ</sup> let

```math
\xi_j'(h,u)=\sum_{n=0}^{K_1}\frac{(-1)^n}{n!}\bigl(\mathrm{ad}_{F_B}^n𝒥_j\bigr)(h,u),\qquad\omega_j^B(h,u)=\lambda_j+(S^\le h)_j+\sum_{i\in\Lambda}B^\le_{ji}\,\xi_i'(h,u).\qquad(6.6)
```

By Taylor's formula ξ′<sub>j</sub> is an approximate value of 𝒥<sub>j</sub> at the point φ<sub>F<sub>B</sub></sub><sup>−1</sup>(u), and by (5.6) ω<sup>B</sup> is approximately the frequency vector of N<sub>λ</sub>+Z<sub>4</sub> at this point. By (6.3)

```math
\omega_j^B=\lambda_j+(S^\le g)_j+v_j+r_j,\qquad r_j=\sum_{i\in\Lambda}\Delta_{ji}𝒥_i+\sum_{i\in\Lambda}B_{ji}^\le(\xi_i'-𝒥_i).\qquad(6.7)
```

For a function f of η, f = ∑<sub>α</sub> f<sub>α</sub> η<sup>α</sup>, let $`𝗇(f)=(\sum_\alpha|f_\alpha|^se^{2s|\alpha|})^{1/s}`$.

**Lemma 9.** *There is ℓ<sub>1</sub>, depending only on d, such that for small A:*

*(a) At all points with $`\frac12a_i^{1+\kappa}\le|u_i|^2\le a_i^{1-4\beta}`$, |h<sub>x</sub>| ≤ a<sub>x</sub> (i,x ∈ Λ) we have |ξ<sub>j</sub>′−𝒥<sub>j</sub>| ≺ a<sub>j</sub><sup>2</sup>, |r<sub>j</sub>| ≺ a<sub>j</sub><sup>2</sup>, and for the partial derivatives in the coordinates (g,v,θ<sup>0</sup>)*

```math
\Bigl|\frac{\partial r_i}{\partial v_j}\Bigr|\prec a_j^{1-\kappa}\quad(i,j\in\Lambda),\qquad\frac{\partial r_i}{\partial v_j}=0\ \text{ if }\{i,j\}\notinℛ_{\ell_1}.
```

*(b) Let (6.5) hold for 𝖡, g, θ<sup>0</sup>, and regard ξ<sub>j</sub>′, r<sub>j</sub>, ω<sub>j</sub><sup>B</sup> as functions of η by (6.4) and $`u_i=\xi_i^{1/2}e^{-\mathrm i\theta_i^0}`$. They are power series in η which contain only η<sup>α</sup> with supp α∪{j} ∈ ℛ<sub>ℓ<sub>1</sub></sub>, and*

```math
𝗇(\xi_j'-\xi_j)\prec a_j^2,\qquad𝗇(r_j)\prec a_j^2,\qquad𝗇(r_j-r_j|_{\eta=0})\prec\tau_ja_j^{1-\kappa},\qquad𝗇(\omega_j^B-\omega_j^B|_{\eta=0})\prec\tau_j .
```

*Proof.* By (4.9) {𝒥<sub>j</sub>,F<sub>B</sub>} consists of the monomials of F<sub>B</sub> which contain u<sub>j</sub> or ū<sub>j</sub>, multiplied by $`\mathrm i(𝐚_j-𝐚_j')`$. So by Lemmas 5 and 7 ad<sub>F<sub>B</sub></sub><sup>n</sup> 𝒥<sub>j</sub> (n ≥ 1) is a polynomial of degree 2n+2 ≥ 4 with coefficients ≺ 1. By (R2) every monomial comes from sets with common indices whose union contains j and belongs to some ℛ<sub>ℓ</sub>, and by (R3) the number of the monomials is ≺ 1. So ξ<sub>j</sub>′−𝒥<sub>j</sub> and the second part of r<sub>j</sub> are sums of ≺ 1 monomials of this kind, with degrees between 4 and 2K<sub>1</sub>+2. The first part of r<sub>j</sub> consists of ≺ 1 terms Δ<sub>ji</sub>|u<sub>i</sub>|<sup>2</sup> with |Δ<sub>ji</sub>| ≤ a<sub>j</sub><sup>10</sup>, {i,j} ∈ ℛ<sub>10</sub>.

(a) At the points in question |u<sub>i</sub>| ≺ a<sub>i</sub><sup>1/2</sup>, |h<sub>x</sub>| ≤ a<sub>x</sub>, so a monomial of degree n ≥ 4 of the kind described is ≺ a<sub>j</sub><sup>n/2</sup> ≺ a<sub>j</sub><sup>2</sup>. This gives the first two estimates. By (6.2), in the coordinates (g,v,θ<sup>0</sup>) only u<sub>j</sub>, ū<sub>j</sub> and the h<sub>x</sub> with {j,x} ∈ ℛ<sub>1</sub> depend on v<sub>j</sub>, and

```math
\Bigl|\frac1{u_j}\frac{\partial u_j}{\partial v_j}\Bigr|=\frac1{2|G_j|\xi_j}\prec a_j^{-1-\kappa},\qquad\Bigl|\frac{\partial h_x}{\partial v_j}\Bigr|=\Bigl|2b_x\frac{S^\le_{jx}}{G_j}\Bigr|\prec1 .
```

So the derivative of a monomial of degree n ≥ 4 with respect to v<sub>j</sub> is $`\prec a_j^{n/2}(a_j^{-1-\kappa}+a_j^{-1})\prec a_j^{1-\kappa}`$. The terms with Δ are much smaller. The statement on the supports follows from (R2).

(b) By (6.4) $`u_i=(\xi_i^0)^{1/2}(1-X_i)^{1/2}e^{-\mathrm i\theta_i^0}`$ with $`X_i=\frac{\tau_i}{G_i\xi_i^0}\eta_i`$, and by (6.5) $`|\frac{\tau_i}{G_i\xi_i^0}|\le2\tau_ia_i^{-1-\kappa-\beta}\le2a_i^{1/4}`$. So for small A the powers (1−X<sub>i</sub>)<sup>n/2</sup> are power series in η<sub>i</sub> with 𝗇((1−X<sub>i</sub>)<sup>n/2</sup>) ≤ C and $`𝗇((1-X_i)^{n/2}-1)\prec\tau_ia_i^{-1-\kappa}`$. By (6.4), (6.5) 𝗇(h<sub>x</sub>) ≺ a<sub>x</sub><sup>1+κ</sup> and 𝗇(h<sub>x</sub>−h<sub>x</sub><sup>0</sup>) ≺ τ<sub>x</sub>. Hence a monomial of degree n ≥ 4 of the kind described has 𝗇(·) ≺ a<sub>j</sub><sup>n/2</sup>. If its value at η = 0 is subtracted, every remaining term contains at least one of the small factors, and $`𝗇(\cdot)\prec a_j^{n/2}(\tau_ja_j^{-1-\kappa}+\tau_ja_j^{-1})\prec\tau_ja_j^{1-\kappa}`$. For the terms with Δ we have 𝗇(Δ<sub>ji</sub> ξ<sub>i</sub>) ≺ a<sub>j</sub><sup>10</sup>, $`𝗇(\Delta_{ji}(\xi_i-\xi_i^0))\prec a_j^{10}\tau_j`$. The last assertion follows from (6.7), since g is fixed and v<sub>j</sub> = v<sub>j</sub><sup>0</sup> + τ<sub>j</sub> η<sub>j</sub>. ∎

### 6.5 The first exclusion

Let L be a natural number which depends only on d. It will be fixed in Section 8. For l ∈ ℤ<sup>Λ</sup>∖{0} let ν(l) = max<sub>j∈supp l</sub> ν<sub>j</sub>.

**Lemma 10.** *Let 𝒰<sup>1</sup> be the set of the points (h,u) ∈ 𝒰, with the coordinates (g,v,θ<sup>0</sup>), which have the following three properties.*

*(1) |u<sub>j</sub>|<sup>2</sup> ≥ a<sub>j</sub><sup>1+κ</sup> for all j ∈ Λ.*

*(2) 𝖡×{(g,θ<sup>0</sup>)} ⊂ 𝒰 for the box 𝖡 which contains v.*

*(3) |l·ω<sup>B</sup>(h,u)| ≥ 2ν(l) for all l ∈ ℤ<sup>Λ</sup> with 0 < |l| ≤ L, supp l ∈ ℛ<sub>L</sub>.*

*Then 𝐏(𝒰∖𝒰<sup>1</sup>) ≤ CA<sup>c</sup> for small A.*

*Proof.* Under 𝐏 the variables h<sub>x</sub> and q<sub>x</sub> = (Uu)<sub>x</sub>, x ∈ Λ, are independent; V<sub>x</sub><sup>0</sup>+h<sub>x</sub> is uniformly distributed on the interval 𝖰<sub>x</sub> of length 𝗐<sub>x</sub> ≥ ½a<sub>x</sub><sup>1+κ</sup>, and q<sub>x</sub> on the annulus (or disc) α<sub>0</sub>a<sub>x</sub> ≤ |q<sub>x</sub>|<sup>2</sup> ≤ a<sub>x</sub>, whose area is at least $`\frac\pi2a_x`$.

*(1)* Let j ∈ Λ, and let x be a point where |φ<sub>j</sub>| is maximal. By (4.6) $`a_j^\beta\le\sum_y\varphi_j(y)^4\le\varphi_j(x)^2\le a_j^{-2\beta}e^{-2\gamma_0|x-j|}`$. So $`|x-j|\le\frac{3\beta}{2\gamma_0}\log\frac1{a_j}\le\varrho_j`$, and a<sub>x</sub><sup>−1</sup> ≺ a<sub>j</sub><sup>−1</sup> by (R1). Fix all q<sub>y</sub>, y ≠ x. Since u<sub>j</sub> = ∑<sub>y</sub> φ<sub>j</sub>(y)q<sub>y</sub>, the inequality |u<sub>j</sub>|<sup>2</sup> < a<sub>j</sub><sup>1+κ</sup> means that q<sub>x</sub> lies in a disc of area πa<sub>j</sub><sup>1+κ</sup> φ<sub>j</sub>(x)<sup>−2</sup>. So its probability is at most $`2a_j^{1+\kappa}\varphi_j(x)^{-2}a_x^{-1}\prec a_j^\kappa`$. The sum over j is at most CA<sup>κ/2</sup> by (4.5).

*(2)* Let (h,u) ∈ 𝒰 have the property (1), v ∈ 𝖡, ṽ ∈ 𝖡. Then ξ̃<sub>j</sub> = −ṽ<sub>j</sub>/G<sub>j</sub> satisfies $`|\tilde\xi_j-\xi_j|\le2\tau_j/|G_j|\prec\tau_j`$, so ξ̃<sub>j</sub> > 0 for small A. Let (h̃,ũ) be the point with the coordinates (g,ṽ,θ<sup>0</sup>). By (6.2)

```math
|\tilde h_x-h_x|\prec\tau_x,\qquad|\tilde u_j-u_j|=\bigl|\tilde\xi_j^{1/2}-\xi_j^{1/2}\bigr|\le\frac{|\tilde\xi_j-\xi_j|}{\xi_j^{1/2}}\prec\tau_ja_j^{-(1+\kappa)/2}.
```

Let q = Uu, q̃ = Uũ. By (4.6) and (4.4) $`|\tilde q_x-q_x|\le\sum_ja_j^{-\beta}e^{-\gamma_0|x-j|}|\tilde u_j-u_j|\prec\tau_xa_x^{-(1+\kappa)/2}`$. As $`n_*-2\kappa-\frac{1+\kappa}2>\frac12`$, it follows that |q̃<sub>x</sub>| ≤ 2a<sub>x</sub><sup>1/2</sup> and

```math
\bigl||\tilde q_x|^2-|q_x|^2\bigr|\prec\tau_xa_x^{-\kappa/2} .
```

So by (4.5), for small A, $`|\tilde h_x-h_x|\le\epsilon_x:=\tau_xa_x^{-\kappa}`$ and $`||\tilde q_x|^2-|q_x|^2|\le\epsilon_x`$. Hence (2) is true if (1) holds and if for all x ∈ Λ the distances of V<sub>x</sub><sup>0</sup>+h<sub>x</sub> to the end points of 𝖰<sub>x</sub>, and those of |q<sub>x</sub>|<sup>2</sup> to α<sub>0</sub>a<sub>x</sub> and a<sub>x</sub>, are at least ϵ<sub>x</sub>. The probability that this fails for some x is at most

```math
\sum_x\Bigl(\frac{2\epsilon_x}{𝗐_x}+\frac{4\epsilon_x}{a_x}\Bigr)\le8\sum_x\tau_xa_x^{-1-2\kappa}=8\sum_xa_x^{\frac14}\le CA^{1/4}.
```

*(3)* Let l be as in (3), and let j ∈ supp l be such that |l<sub>j</sub>| = max<sub>i</sub> |l<sub>i</sub>|. Let 𝗍<sub>j</sub> = a<sub>j</sub><sup>1+2κ</sup>, and let ℰ<sub>l</sub> be the set of the points of 𝒰 which have the property (1) and satisfy |l·ω<sup>B</sup>| < 2ν(l). Let 𝒰<sup>+</sup> be the set of the (h,u) such that for all x ∈ Λ, with q = Uu,

```math
\mathrm{dist}(V_x^0+h_x,𝖰_x)\le a_x^{1+3\kappa/2},\qquad\alpha_0a_x-a_x^{1+\kappa}\le|q_x|^2\le a_x+a_x^{1+\kappa}.
```

Its volume is at most $`\prod_x(1+4a_x^{\kappa/2})(1+4a_x^\kappa)\le\exp(8\sum_xa_x^{\kappa/2})\le2`$ times the volume of 𝒰, if A is small (note that κ/2 = 1/64).

We change only the coordinate v<sub>j</sub>. Let (h,u) ∈ ℰ<sub>l</sub> have the coordinates (g,v,θ<sup>0</sup>), let |ṽ<sub>j</sub>−v<sub>j</sub>| ≤ 𝗍<sub>j</sub>, ṽ<sub>i</sub> = v<sub>i</sub> for i ≠ j, and let (h̃,ũ) be the point with the coordinates (g,ṽ,θ<sup>0</sup>), q̃ = Uũ. Then $`|\tilde\xi_j-\xi_j|\le𝗍_j/|G_j|\prec a_j^{1+2\kappa}`$. So $`\frac12a_j^{1+\kappa}\le\tilde\xi_j\le2a_j^{1-4\beta}`$ for small A, and as in (2), by (R1) and (4.3),

```math
|\tilde h_x-h_x|\prec a_x^{1+2\kappa},\quad|\tilde u_j-u_j|\prec a_j^{\frac12+\frac{3\kappa}2},\quad|\tilde q_x-q_x|=|\varphi_j(x)||\tilde u_j-u_j|\prec a_x^{\frac12+\frac{3\kappa}2},\quad\bigl||\tilde q_x|^2-|q_x|^2\bigr|\prec a_x^{1+\frac{3\kappa}2} .
```

So (h̃,ũ) ∈ 𝒰<sup>+</sup> for small A, and |h̃<sub>x</sub>| ≤ a<sub>x</sub>, since |h<sub>x</sub>| ≤ a<sub>x</sub><sup>1+κ</sup>. By (6.7) and Lemma 9(a) (whose proof is not changed by the factor 2), at all these points

```math
\Bigl|\frac{\partial(l\cdot\omega^B)}{\partial v_j}-l_j\Bigr|=\Bigl|\sum_il_i\frac{\partial r_i}{\partial v_j}\Bigr|\prec|l|\,a_j^{1-\kappa},\qquad\text{hence}\quad\Bigl|\frac{\partial(l\cdot\omega^B)}{\partial v_j}\Bigr|\ge\frac12\ \text{ for small }A.
```

Now fix g, θ<sup>0</sup> and all v<sub>i</sub>, i ≠ j, and let 𝖤 ⊂ ℝ be the set of the v<sub>j</sub> for which the point belongs to ℰ<sub>l</sub>. Divide ℝ into intervals of length 𝗍<sub>j</sub>. If such an interval 𝗊 contains a point of 𝖤, then for all v<sub>j</sub> ∈ 𝗊 the point belongs to 𝒰<sup>+</sup>, and the derivative above has a constant sign and a modulus ≥ ½ on 𝗊. So $`|𝖤\cap𝗊|\le8\nu(l)=8\nu(l)𝗍_j^{-1}|𝗊|`$. We sum over the intervals 𝗊 and integrate over the other coordinates. As 𝐏 and the volume have constant densities in the coordinates (g,v,θ<sup>0</sup>), this gives

```math
𝐏(ℰ_l)\le\frac{8\nu(l)}{𝗍_j}\cdot\frac{\mathrm{Vol}(𝒰^+)}{\mathrm{Vol}(𝒰)}\le\frac{16\nu(l)}{𝗍_j}\prec\nu_ja_j^{-1-2\kappa}=a_j^{\frac7{32}} .
```

The number of the l in (3) with j ∈ supp l is ≺ 1. So the probability that (1) holds and (3) fails is at most $`\sum_ja_j^{1/8}\le CA^{1/8}`$. ∎

𝒰<sup>1</sup> is a Borel set: 𝒰 is compact, so {(g,θ<sup>0</sup>): 𝖡×{(g,θ<sup>0</sup>)} ⊂ 𝒰} is closed for every 𝖡, and (1), (3) are finitely many inequalities between continuous functions.

## 7. Coordinates around the normal form of the given point

*From now on we fix also a box 𝖡, an effective potential g ∈ ℝ<sup>Λ</sup> and angles θ<sup>0</sup> ∈ 𝕋<sup>Λ</sup> such that 𝖡×{(g,θ<sup>0</sup>)} ⊂ 𝒰, and such that (1) and (3) of Lemma 10 are true at one point of this set, with the coordinate η<sup>1</sup> ∈ [−1,1]<sup>Λ</sup>.* We call (𝖡,g,θ<sup>0</sup>) *admissible*. We fix representatives θ<sup>0</sup><sub>j</sub> ∈ ℝ of the angles. So (6.5) holds. All estimates are uniform in N, 𝖰, V<sup>0</sup> and in the admissible triples. For η ∈ [−1,1]<sup>Λ</sup> let (h(η),u<sup>0</sup>(η)) be the point with the coordinates (g,v,θ<sup>0</sup>); so $`u_j^0=\xi_j^{1/2}e^{-\mathrm i\theta_j^0}`$, with ξ<sub>j</sub> and h<sub>x</sub> from (6.4). u<sup>0</sup>(η) is the *given point*, and V<sup>0</sup>+h(η) the *given potential*. We write ξ′<sub>j</sub>(η), ω<sub>j</sub><sup>B</sup>(η), r<sub>j</sub>(η) for the values of (6.6), (6.7) at (h(η),u<sup>0</sup>(η)). In all Hamiltonians the variables h<sub>x</sub> are replaced by the functions h<sub>x</sub>(η), and η is a parameter.

### 7.1 Weighted quasi-norms

We quote what we need from [A], Sections 2.2–2.4. Let 𝗉, 𝗊: Λ → (0,∞). The weight generated by 𝗉 and 𝗊 is the function $`𝒲(𝖠)=\max_{j\in𝖠}𝗉_j\cdot\max_{j\in𝖠}𝗊_j`$ of the non-empty sets 𝖠 ⊂ Λ, with the relative weights $`𝒲_k(𝖠)=𝒲(𝖠\cup\{k\})/𝒲(\{k\})\ge1`$ (k ∈ Λ, 𝖠 ⊂ Λ). They are nondecreasing in 𝖠, and

```math
𝒲(𝖠\cup𝖠')\le𝒲(𝖠)\,𝒲_k(𝖠')\quad\text{if }k\in𝖠 .\qquad(7.1)
```

𝒲(λ), 𝒲<sub>k</sub>(λ) stand for the values at supp λ. For a family 𝖨 = (𝖨<sub>k</sub>), 0 < 𝖨<sub>k</sub> ≤ 1, let

```math
[F]_{𝒲,\sigma}=\sum_{\lambda\ne0}|F_\lambda|^s𝒲(\lambda)e^{s\sigma|\lambda|},\quad\langle F\rangle^{𝖨}_{𝒲,k,\sigma}=𝖨_k^{-s}\sum_{\lambda\ni k}|F_\lambda|^s𝒲_k(\lambda)e^{s\sigma|\lambda|},\quad|f|_{𝒲,k,\sigma}=\sum_\lambda|f_\lambda|^s𝒲_k(\lambda)e^{s\sigma|\lambda|}.
```

If the coefficients are power series in t, these expressions contain also the sum over the powers of t. For |t| ≤ 1 the value at t has at most this quasi-norm, and so has ∫<sub>0</sub><sup>1</sup> ψ(t)F(t) dt, if |ψ| ≤ 1. |·|<sub>𝒲,k,σ</sub> is submultiplicative. Since s < 1, $`\sum x_i\le(\sum x_i^s)^{1/s}`$ for x<sub>i</sub> ≥ 0. D<sub>σ</sub> is the set of the (θ,y,η) with |Im θ<sub>j</sub>| ≤ σ, |y<sub>j</sub>|, |η<sub>j</sub>| ≤ e<sup>σ</sup>. There are absolute constants c<sub>⋆</sub> ∈ (0,1) and C<sub>⋆</sub> with the following properties, for every weight 𝒲 which is generated by two functions, and every 𝖨. (In [A] the family 𝖨 is denoted by I; it is an arbitrary family of numbers in (0,1]. The functions a<sub>k</sub>, b<sub>k</sub> in (7.2) and (7.3) should not be confused with the numbers a<sub>k</sub> and b<sub>k</sub> of Section 1.)

* *([A], Lemma 1.)* Let 0 < δ ≤ 1, σ ≥ 0, let 𝖳(θ,y,η) = (θ+a,y+b,η) with $`|a_k|_{𝒲,k,\sigma},|b_k|_{𝒲,k,\sigma}\le c_\star\delta`$ for all k. Then for all μ = (l,m,α) and j

```math
[e_\mu\circ𝖳]_{𝒲,\sigma}\le𝒲(\mu)e^{s(\sigma+\delta/4)|\mu|}\ (\mu\ne0),\qquad|e_\mu\circ𝖳|_{𝒲,j,\sigma}\le𝒲_j(\mu)e^{s(\sigma+\delta/4)|\mu|}.\qquad(7.2)
```

* *([A], Lemma 2.)* If 0 < δ ≤ 1, σ ≥ 0 and $`\sup_k\langle F\rangle^{𝖨}_{𝒲,k,\sigma+\delta}\le c_\star\delta^2`$, then for |t| ≤ 1 the flow φ<sub>F</sub><sup>t</sup> = (θ+a(t),y+b(t),η) of the equations $`\dot\theta_k=𝖨_k^{-1}\partial_{y_k}F`$, $`\dot y_k=-𝖨_k^{-1}\partial_{\theta_k}F`$ is defined on D<sub>σ</sub>, with values in D<sub>σ+δ</sub>, and

```math
|a_k|_{𝒲,k,\sigma},|b_k|_{𝒲,k,\sigma}\le C_\star\delta^{-1}\langle F\rangle^{𝖨}_{𝒲,k,\sigma+\delta},\quad[G\circ\varphi_F^t]_{𝒲,\sigma}\le[G]_{𝒲,\sigma+\delta},\quad|f\circ\varphi_F^t|_{𝒲,j,\sigma}\le|f|_{𝒲,j,\sigma+\delta}.\qquad(7.3)
```

If F is real, φ<sub>F</sub><sup>t</sup> maps real points to real points.

*Two weights.* From now on let 𝒲 be the weight generated by 𝗉<sub>j</sub> = I<sub>j</sub><sup>−s</sup> and 𝗊<sub>j</sub> = g<sub>0,j</sub><sup>2</sup>, and let 𝒲<sup>♭</sup> be the weight generated by I<sub>j</sub><sup>−s/2</sup> and 1, so that $`𝒲_k^\flat(𝖠)=\max_{j\in𝖠\cup\{k\}}(I_k/I_j)^{s/2}\le𝒲_k(𝖠)`$.

*Functions of logarithmic range.* Let F ∈ ℱ<sub>ℓ</sub> and 𝗇<sub>k,σ</sub>(F) ≺ X<sub>k</sub>. As I<sub>j</sub>, g<sub>0,j</sub> are, up to common factors, powers of a<sub>j</sub>, (R1) shows 𝒲<sub>k</sub>(λ) ≺ 1 if λ ∋ k, F<sub>λ</sub> ≠ 0. By (4.1) $`I_j^{-s}g_{0,j}^2\le a_j^{-\frac1{10}n_*-2n_*}`$; so 𝒲(λ) ≤ a<sub>k</sub><sup>−3n<sub>\*</sub></sup> for small A and these λ, k. Hence

```math
\langle F\rangle^{𝖨}_{𝒲,k,\sigma}\prec(X_k/𝖨_k)^s,\qquad[F]_{𝒲,\sigma}\le\sum_{k\in\Lambda}a_k^{-3n_*}\,𝗇_{k,\sigma}(F)^s .\qquad(7.4)
```

### 7.2 Polar coordinates and the flow of F<sub>B</sub>

Let

```math
u_j=(\xi_j+\hat I_jy_j)^{1/2}e^{-\mathrm i\theta_j}\qquad(j\in\Lambda),\qquad(7.5)
```

with $`\xi_j=\xi_j^0-\tau_j\eta_j/G_j`$. So 𝒥<sub>j</sub> = ξ<sub>j</sub> + Î<sub>j</sub> y<sub>j</sub>. In the coordinates (θ,y), for fixed η, the equations $`\mathrm i\dot u_j=\partial H/\partial\bar u_j`$ are $`\dot\theta_k=\hat I_k^{-1}\partial_{y_k}H`$, $`\dot y_k=-\hat I_k^{-1}\partial_{\theta_k}H`$, and the bracket (4.9) is {·,·}<sub>Î</sub>. The given point is (θ<sup>0</sup>,0).

**Lemma 11.** *Let A be small. (a) If G ∈ 𝒫<sub>n,ℓ</sub> and G ≺ 1, then G, as a function of (θ,y,η), belongs to ℱ<sub>10ℓ+n</sub>, and 𝗇<sub>k,2</sub>(G) ≺ a<sub>k</sub><sup>n/2</sup>.*

*(b) [P<sup>></sup>]<sub>𝒲,2</sub> ≤ A<sup>20</sup> and [T<sub>2</sub>]<sub>𝒲,2</sub> ≤ A<sup>20</sup>.*

*Proof.* (a) $`u_j=(\xi_j^0)^{1/2}(1+X_j)^{1/2}e^{-\mathrm i\theta_j}`$ with $`X_j=-\frac{\tau_j}{G_j\xi_j^0}\eta_j+\frac{\hat I_j}{\xi_j^0}y_j`$. By (6.5) Î<sub>j</sub>/ξ<sub>j</sub><sup>0</sup> ≤ 2<sup>−15</sup> and $`|\tau_j/(G_j\xi_j^0)|\le2a_j^{1/4}`$. The sum of the s-th powers of the two coefficients, multiplied by e<sup>2s</sup>, is at most $`2^{-3/2}e^{1/5}+CA^{1/40}<\frac12`$. Hence the binomial series of (1+X<sub>j</sub>)<sup>n/2</sup> has a sum of the s-th powers of its coefficients, weighted with e<sup>2s|·|</sup>, of at most $`\sum_{i\ge0}|\binom{n/2}i|^s2^{-i}\le C`$. By (6.4) and (6.5) h<sub>x</sub> is a polynomial of degree 1 in the η<sub>i</sub> with {i,x} ∈ ℛ<sub>1</sub>, and the sum of the s-th powers of its coefficients, weighted in the same way, is ≺ a<sub>x</sub><sup>(1+κ)s</sup>. So a monomial u<sup>𝐚</sup> ū<sup>𝐚′</sup> h<sup>𝐜</sup> of degree n with the support 𝖠 ∈ ℛ<sub>ℓ</sub> becomes the product of $`\prod_j(\xi_j^0)^{(𝐚_j+𝐚_j')/2}`$, of $`e^{-\mathrm i(𝐚-𝐚')\cdot\theta}`$, and of at most n such series. Its quasi-norm is ≺ a<sub>i</sub><sup>n/2</sup> for i ∈ 𝖠, and by (R2) all resulting monomials have supports in one set of ℛ<sub>10ℓ</sub> which contains 𝖠. By (R3) the number of the 𝖠 for which this set contains a given k is ≺ 1.

(b) Let 𝖠 be the support of a monomial of P<sup>></sup> and R = diam 𝖠. There is k ∈ 𝖠 with R > ϱ<sub>k</sub>, and $`a_j^{-1}\le Ce^{\rho_0R}a_k^{-1}`$ for j ∈ 𝖠 by (4.3). The supports of the monomials in (θ,y,η) which come from it consist of elements of 𝖠 and, if 𝖠 contains a site x of the variable h<sub>x</sub>, of one element i with {i,x} ∈ ℛ<sub>1</sub>, for which $`a_i^{-1}\le Ca_x^{-1-\beta}\le Ce^{2\rho_0R}a_k^{-1-\beta}`$ by (R1) and (4.3). As $`𝒲(𝖠')\le C\max_{𝖠'}a_j^{-2.1n_*}`$, all these supports have a weight $`𝒲\le Ce^{6\rho_0R}a_k^{-3n_*}`$. By (5.3) the s-th power of the coefficient is at most $`Ce^{\rho_0R}a_k^{-4s\beta}e^{-\gamma_0R/20}`$, and $`e^{-\gamma_0R/20}\le e^{-\gamma_0R/40}a_k^{\gamma_0C_0/40}`$. The number of the monomials with given k and R is at most C(1+R)<sup>4d</sup>, and the series of the monomial has been estimated in (a) (the prefactors are at most 1). So by (4.8), and since ρ<sub>0</sub> ≤ 10<sup>−5</sup>γ<sub>0</sub>,

```math
[P^>]_{𝒲,2}\le C\sum_k\sum_R(1+R)^{4d}e^{7\rho_0R-\gamma_0R/40}a_k^{\gamma_0C_0/40-3n_*-4s\beta}\le C\sum_ka_k^{23+2d}\le CA^{23}\le A^{20}.
```

By Lemma 7 and (a) $`𝗇_{k,2}(T_2)\prec a_k^{K_1+2}`$, as the degrees are at least 2K<sub>1</sub>+4. So by (7.4), (5.7) and (4.5) $`[T_2]_{𝒲,2}\le\sum_ka_k^{-3n_*+\frac1{10}K_1}\le\sum_ka_k^{23+2d}\le A^{20}`$. ∎

By Lemmas 7 and 11(a) 𝗇<sub>k,2</sub>(F<sub>B</sub>) ≺ a<sub>k</sub><sup>2</sup>, so by (7.4) $`\langle F_B\rangle^{\hat I}_{𝒲,k,2}\prec a_k^{s(1-\kappa)}`$. For small A (7.3) can be used with 𝖨 = Î, σ = 15/8, δ = ⅛. So $`\varphi_{F_B}^t=(\theta+a^B(t),y+b^B(t),\eta)`$, |t| ≤ 1, is defined on D<sub>15/8</sub>, and

```math
|a_k^B(t)|_{𝒲,k,\frac{15}8},\ |b_k^B(t)|_{𝒲,k,\frac{15}8}\prec a_k^{s(1-\kappa)} .\qquad(7.6)
```

By (5.9) at the real points, and since both sides are analytic, we have on D<sub>15/8</sub>

```math
H^{(N)}\circ\varphi_{F_B}^1=N_\lambda+Z_4+T_1+T_3,\qquad T_3=\int_0^1\frac{(1-t)^{K_1}}{K_1!}T_2\circ\varphi_{F_B}^tdt+P^>\circ\varphi_{F_B}^1,\qquad[T_3]_{𝒲,\frac{15}8}\le2A^{20}.\qquad(7.7)
```

### 7.3 The new coordinates

We introduce new coordinates (θ,y) in place of (θ,ŷ), where ŷ denotes from now on the variable y of (7.5), by

```math
\Psi:(\theta,y,\eta)\mapsto(\theta,\hat y,\eta),\qquad\hat y_j=\hat I_j^{-1}\bigl(\xi_j'(\eta)-\xi_j(\eta)+I_jy_j\bigr),\qquad\text{so that}\quad𝒥_j\circ\Psi=\xi_j'(\eta)+I_jy_j .\qquad(7.8)
```

For fixed η we have Î<sub>j</sub> dŷ<sub>j</sub> = I<sub>j</sub> dy<sub>j</sub>, so Ψ maps the form ∑I<sub>j</sub> dy<sub>j</sub>∧dθ<sub>j</sub> to ∑Î<sub>j</sub> dŷ<sub>j</sub>∧dθ<sub>j</sub>. So in the coordinates (θ,y) the equations of a Hamiltonian H are

```math
\dot\theta_k=I_k^{-1}\partial_{y_k}H,\qquad\dot y_k=-I_k^{-1}\partial_{\theta_k}H\qquad(k\in\Lambda).\qquad(7.9)
```

By Lemma 9(b) ŷ<sub>j</sub> = b̂<sub>j</sub>(y,η) with

```math
\sum_\lambda|\hat b_{j,\lambda}|^s𝒲_j(\lambda)e^{2s|\lambda|}\prec a_j^{s(1-\kappa)}+a_j^{s(n_*-1-2\kappa)}\prec a_j^{\frac5{16}s},\quad\text{so}\quad|\hat b_j|_{𝒲,j,2}\le1\text{ for small }A .\qquad(7.10)
```

**Lemma 12.** *Let A be small. Up to a function of η*

```math
H^{(N)}\circ\varphi_{F_B}^1\circ\Psi=N_0+P_*+T_4,\qquad N_0=\sum_{j\in\Lambda}\omega_j^B(\eta)I_jy_j,
```

*where P<sub>\*</sub> ∈ ℱ<sub>ℓ<sub>2</sub></sub> with ℓ<sub>2</sub> depending only on d, and*

```math
𝗇_{k,\frac{15}8}(P_*)\prec\nu_kI_k\,a_k^{2\kappa},\qquad[T_4]_{𝒲,\frac{15}8}\le2A^{20}.
```

*Proof.* T<sub>4</sub> = T<sub>3</sub>∘Ψ. For μ = (l,m,α) we have $`e_\mu\circ\Psi=e^{\mathrm il\cdot\theta}\eta^\alpha\prod_j\hat b_j^{m_j}`$. Expand the factors into monomials. By (7.1), used once for every factor, the weight 𝒲 of a resulting monomial is at most 𝒲(μ) times the product of the weights 𝒲<sub>j</sub> of the monomials of the factors b̂<sub>j</sub>, j ∈ supp μ. So by (7.10) $`[e_\mu\circ\Psi]_{𝒲,\sigma}\le𝒲(\mu)e^{s\sigma|\mu|}`$ for σ ≤ 2, and $`[T_4]_{𝒲,\frac{15}8}\le[T_3]_{𝒲,\frac{15}8}`$.

By (5.6), (6.6) and (7.8)

```math
(N_\lambda+Z_4)\circ\Psi=\sum_j\bigl(\lambda_j+(S^\le h)_j\bigr)(\xi_j'+I_jy_j)+\frac12\sum_{i,j}B^\le_{ij}(\xi_i'+I_iy_i)(\xi_j'+I_jy_j)
```

is, up to a function of η, equal to $`N_0+\frac12\sum_{i,j}B_{ij}^\le I_iI_jy_iy_j`$. Let $`P_*=\frac12\sum_{i,j}B_{ij}^\le I_iI_jy_iy_j+T_1\circ\Psi`$.

*The first part* has $`𝗇_{k,2}(\cdot)\prec I_k^2=\nu_kI_ka_k^{2\kappa}`$ by (5.5), (R1), (R3) and (4.2).

*The second part.* By Lemmas 7 and 11(a) $`𝗇_{k,2}(T_1)\prec a_k^3\le a_k^{2n_*}=\nu_kI_ka_k^{4\kappa}`$, see (4.2). e<sub>μ</sub>∘Ψ consists of monomials whose support is contained in the union of supp μ and of sets 𝖠<sub>j</sub>, j ∈ supp μ, with 𝖠<sub>j</sub>∪{j} ∈ ℛ<sub>ℓ<sub>1</sub></sub> (Lemma 9(b)). By (R2) T<sub>1</sub>∘Ψ ∈ ℱ<sub>ℓ</sub> for some ℓ. If the support of such a monomial contains k, then k ∈ 𝖠<sub>j</sub>∪{j} for some j ∈ supp μ. The number of these j is ≺ 1, and by (7.10) $`\sum_\lambda|(e_\mu\circ\Psi)_\lambda|^se^{s\sigma|\lambda|}\le e^{s\sigma|\mu|}`$. So $`𝗇_{k,2}(T_1\circ\Psi)^s\le\sum_j𝗇_{j,2}(T_1)^s`$, the sum over these j, and with (R1) $`𝗇_{k,2}(T_1\circ\Psi)\prec\nu_kI_ka_k^{4\kappa}`$. ∎

*The given point in the new coordinates.* Let (θ<sup>1</sup>(η),ŷ<sup>1</sup>(η)) be the coordinates (7.5) of φ<sub>F<sub>B</sub></sub><sup>−1</sup>(u<sup>0</sup>(η)). By (7.6) with t = −1, at the point (θ<sup>0</sup>,0), $`|\theta_k^1-\theta_k^0|_{𝒲,k,\frac{15}8}\prec a_k^{s(1-\kappa)}`$. By Taylor's formula, as in (5.8),

```math
𝒥_j\circ\varphi_{F_B}^{-1}=\sum_{n=0}^{K_1}\frac{(-1)^n}{n!}\mathrm{ad}_{F_B}^n𝒥_j+(-1)^{K_1+1}\int_0^1\frac{(1-t)^{K_1}}{K_1!}(\mathrm{ad}_{F_B}^{K_1+1}𝒥_j)\circ\varphi_{F_B}^{-t}\,dt .
```

At the given point the finite sum is ξ′<sub>j</sub>(η) by (6.6). By the proof of Lemma 9, and by Lemma 11(a), $`|\mathrm{ad}_{F_B}^{K_1+1}𝒥_j|_{𝒲,j,2}\prec a_j^{s(K_1+2)}`$, and K<sub>1</sub> ≥ n<sub>\*</sub> + 2. So $`\xi_j+\hat I_j\hat y_j^1=\xi_j'+I_jy_j^1`$ with

```math
|y_j^1|_{𝒲,j,\frac{15}8}\prec a_j^{3s},\qquad|\theta_j^1-\theta_j^0|_{𝒲,j,\frac{15}8}\prec a_j^{s(1-\kappa)} .\qquad(7.11)
```

By (7.8) this means $`\varphi_{F_B}^{-1}(u^0(\eta))=\Psi(\theta^1(\eta),y^1(\eta),\eta)`$. So (θ<sup>1</sup>,y<sup>1</sup>) are the coordinates of the given point after the first normal form, and y<sup>1</sup> is very small: the origin of the new coordinates has been placed at the (approximate) actions ξ′ of the given point.

## 8. The second normal form

The Hamiltonian N<sub>0</sub>+P<sub>\*</sub> of Lemma 12 has a coupling which is smaller than the divisors ν by the factor a<sup>2κ</sup>, in the unit I. A normal form of finite order makes the terms which depend on the angles as small as we like. The bracket is {·,·}<sub>I</sub>, ad<sub>F</sub> G = {G,F}<sub>I</sub>, and φ<sub>F</sub><sup>t</sup> is the flow of (7.9). Let K<sub>2</sub> be the smallest integer with

```math
\tfrac15(K_2+1)\kappa\ge3n_*+23+2d .\qquad(8.1)
```

**Lemma 13.** *There is L ∈ ℕ, depending only on d, such that, if Lemma 10 is used with this L, the following is true for small A and every admissible triple. There are real F, Z, T′, T″ ∈ ℱ<sub>L</sub> such that Z contains only monomials with l = 0,*

```math
𝗇_{k,\frac32}(F)\prec I_ka_k^{2\kappa},\qquad𝗇_{k,\frac32}(Z)\prec\nu_kI_ka_k^{2\kappa},\qquad𝗇_{k,\frac32}(T'),\ 𝗇_{k,\frac32}(T'')\prec\nu_kI_ka_k^{2(K_2+1)\kappa},
```

*and, wherever φ<sub>F</sub><sup>t</sup>, 0 ≤ t ≤ 1, is defined,*

```math
(N_0+P_*)\circ\varphi_F^1=N_0+Z+T'+\int_0^1\frac{(1-t)^{K_2}}{K_2!}\,T''\circ\varphi_F^t\,dt.\qquad(8.2)
```

*Proof.* *The homological equation.* Let ℓ ≤ L, and let Y ∈ ℱ<sub>ℓ</sub> contain only monomials with l ≠ 0, 𝗇<sub>k,σ</sub>(Y) ≺ X<sub>k</sub>, where X<sub>k</sub> is a power of a<sub>k</sub>, and σ ≤ 2. We claim that

```math
F=\sum_\lambda\frac{Y_\lambda e_\lambda}{\mathrm il\cdot\omega^B(\eta)}\quad(\lambda=(l,m,\alpha))\qquad\text{belongs to }ℱ_{\ell'},\qquad𝗇_{k,\sigma}(F)\prec\nu_k^{-1}X_k,\qquad(8.3)
```

with ℓ′ = 10 max(ℓ,ℓ<sub>1</sub>). By Lemma 9(b) $`l\cdot\omega^B(\eta)=l\cdot\omega^B(0)+𝗋_l(\eta)`$, where 𝗋<sub>l</sub> is a series in η without constant term with 𝗇(𝗋<sub>l</sub>) ≺ τ<sub>j</sub> = ν<sub>j</sub> a<sub>j</sub><sup>κ</sup> for every j ∈ supp l. In particular |𝗋<sub>l</sub>(η)| ≤ ¼ν(l) for η ∈ [−1,1]<sup>Λ</sup> and small A. As the triple is admissible and |l| ≤ ℓ ≤ L, supp l ∈ ℛ<sub>L</sub>, |l·ω<sup>B</sup>(η<sup>1</sup>)| ≥ 2ν(l). So |l·ω<sup>B</sup>(0)| ≥ ν(l), and l·ω<sup>B</sup>(η) = l·ω<sup>B</sup>(0)(1+X) with 𝗇(X)<sup>s</sup> ≤ ½ for small A. We expand 1/(1+X) into a geometric series. The monomials η<sup>α′</sup> which occur have supports in unions of sets 𝖠<sub>i</sub> with 𝖠<sub>i</sub>∪{j} ∈ ℛ<sub>ℓ<sub>1</sub></sub> for some j ∈ supp l, and 𝗇(1/(l·ω<sup>B</sup>)) ≤ Cν(l)<sup>−1</sup>. By (R2) F ∈ ℱ<sub>ℓ′</sub>. If the support of a resulting monomial contains k, then k ∈ supp λ, or k ∈ 𝖠<sub>i</sub> for some j ∈ supp l ⊂ supp λ; in both cases λ ∋ j for some j in a set of ≺ 1 sites at a logarithmic distance from k. With ν(l)<sup>−1</sup> ≺ ν<sub>k</sub><sup>−1</sup> and (R1) we obtain (8.3).

F is real if Y is real, and $`\{N_0,F\}_I=-\sum_j\omega_j^B(\eta)\partial_{\theta_j}F=-Y`$.

*The recursion.* For q = 1, …, K<sub>2</sub> let

```math
Y^{(q)}=\sum_{n\ge2}\frac1{n!}\sum_{q_1+\dots+q_n=q}\mathrm{ad}_{F^{(q_1)}}\cdots\mathrm{ad}_{F^{(q_n)}}N_0+\sum_{n\ge0}\frac1{n!}\sum_{q_1+\dots+q_n=q-1}\mathrm{ad}_{F^{(q_1)}}\cdots\mathrm{ad}_{F^{(q_n)}}P_*,
```

q<sub>i</sub> ≥ 1 (finite sums in which only F<sup>(q′)</sup> with q′ < q occur; Y<sup>(1)</sup> = P<sub>\*</sub>). Z<sup>(q)</sup> is the part of Y<sup>(q)</sup> with l = 0, and F<sup>(q)</sup> is given by (8.3) for Y = Y<sup>(q)</sup>−Z<sup>(q)</sup>. So $`\mathrm{ad}_{F^{(q)}}N_0=\{N_0,F^{(q)}\}_I=Z^{(q)}-Y^{(q)}`$.

*Claim: there are ℓ<sup>(q)</sup>, depending only on q and d, and σ<sup>(q)</sup> ∈ [13/8,15/8] such that $`Y^{(q)},Z^{(q)},F^{(q)}\inℱ_{\ell^{(q)}}`$, $`𝗇_{k,\sigma^{(q)}}(Y^{(q)})\prec\nu_kI_ka_k^{2q\kappa}`$, $`𝗇_{k,\sigma^{(q)}}(F^{(q)})\prec I_ka_k^{2q\kappa}`$.* For q = 1 this is Lemma 12 and (8.3). Let it be true for smaller indices. In the first sum the innermost term is Z<sup>(q<sub>n</sub>)</sup>−Y<sup>(q<sub>n</sub>)</sup>, of the size ν<sub>k</sub> I<sub>k</sub> a<sub>k</sub><sup>2q<sub>n</sub> κ</sup>. By Lemma 6 (with 𝖨 = I) every further operator ad<sub>F<sup>(q<sub>i</sub>)</sup></sub> multiplies the size by $`I_k^{-1}\cdot I_ka_k^{2q_i\kappa}=a_k^{2q_i\kappa}`$. So all terms have the size ν<sub>k</sub> I<sub>k</sub> a<sub>k</sub><sup>2qκ</sup>. In the second sum we start with P<sub>\*</sub>, of the size ν<sub>k</sub> I<sub>k</sub> a<sub>k</sub><sup>2κ</sup>, and obtain the same. The number of the brackets is bounded in terms of K<sub>2</sub>, so the losses in σ can be fixed in advance.

Let F = ∑<sub>q≤K<sub>2</sub></sub> F<sup>(q)</sup>, Z = ∑<sub>q≤K<sub>2</sub></sub> Z<sup>(q)</sup>. Apply Taylor's formula (5.8) (with K<sub>2</sub> in place of K<sub>1</sub>) to G = N<sub>0</sub>+P<sub>\*</sub>, and put $`T''=\mathrm{ad}_F^{K_2+1}(N_0+P_*)`$. In the finite sum insert F = ∑F<sup>(q)</sup>, and call q<sub>1</sub>+…+q<sub>n</sub>, respectively q<sub>1</sub>+…+q<sub>n</sub>+1, the order of $`\frac1{n!}\mathrm{ad}_{F^{(q_1)}}\cdots\mathrm{ad}_{F^{(q_n)}}N_0`$, respectively of the same expression with P<sub>\*</sub>. The term of order 0 is N<sub>0</sub>. For 1 ≤ q ≤ K<sub>2</sub> all terms of order q occur (they have n ≤ q), and their sum is $`Y^{(q)}+\mathrm{ad}_{F^{(q)}}N_0=Z^{(q)}`$. Let T′ be the sum of the remaining terms, which have orders q > K<sub>2</sub>. There are finitely many, and a term of order q has the size ν<sub>k</sub> I<sub>k</sub> a<sub>k</sub><sup>2qκ</sup>. In T″ all orders are at least K<sub>2</sub>+1. All ranges which occur are bounded by a number L which depends only on K<sub>2</sub>, ℓ<sub>1</sub>, ℓ<sub>2</sub>, and these numbers were defined without reference to L. ∎

By (7.4) and Lemma 13 $`\langle F\rangle^I_{𝒲,k,\frac32}\prec a_k^{2\kappa s}`$. So for small A (7.3) can be applied with 𝖨 = I, σ = 11/8, δ = ⅛. We write $`\varphi_F^{\pm1}=(\theta+a^\pm,y+b^\pm,\eta)`$; then

```math
|a_k^\pm|_{𝒲,k,\frac{11}8},\ |b_k^\pm|_{𝒲,k,\frac{11}8}\prec a_k^{2\kappa s}.\qquad(8.4)
```

Together with Lemma 12 we obtain, up to a function of η,

```math
H^{(N)}\circ\varphi_{F_B}^1\circ\Psi\circ\varphi_F^1=N_0+Z+T_5,\qquad T_5=T'+\int_0^1\frac{(1-t)^{K_2}}{K_2!}T''\circ\varphi_F^tdt+T_4\circ\varphi_F^1,
```

and by (7.3), (7.4), (8.1) and Lemmas 12, 13 (the factor (ν<sub>k</sub> I<sub>k</sub>)<sup>s</sup> absorbs the losses in ≺ and the factor 2 for the two terms T′, T″)

```math
[T_5]_{𝒲,\frac{11}8}\le[T']_{𝒲,\frac32}+[T'']_{𝒲,\frac32}+[T_4]_{𝒲,\frac32}\le\sum_ka_k^{-3n_*+\frac15(K_2+1)\kappa}+2A^{20}\le3A^{20}.\qquad(8.5)
```

## 9. The torus through the given point in finite volume

### 9.1 The theorem on tori through a given point

*From series in η to functions of v.* For f ∈ C<sup>1</sup>(𝖡) let $`\|f\|_0=\sup_{𝖡}|f|+2^{-m_0}\sum_i\sup_{𝖡}|\partial_{v_i}f|`$. Let f = ∑<sub>α</sub> f<sub>α</sub> η<sup>α</sup> with v<sub>i</sub> = v<sub>i</sub><sup>0</sup> + τ<sub>i</sub> η<sub>i</sub>. Then $`\partial_{v_i}=\tau_i^{-1}\partial_{\eta_i}=2^{m_0}g_{0,i}\partial_{\eta_i}`$. With g<sub>0</sub>(α) = max<sub>supp α</sub> g<sub>0,i</sub>, g<sub>0</sub>(0) = 1, it follows that

```math
\|f\|_0\le\sum_\alpha|f_\alpha|(1+|\alpha|)g_0(\alpha),\qquad\sum_i\sup_{𝖡}|\partial_{v_i}f|\le2^{m_0}\sum_\alpha|f_\alpha||\alpha|g_0(\alpha).\qquad(9.1)
```

We have $`g_0(\alpha)\le g_{0,k}𝒲_k(\alpha)^{1/2}`$ for every k. Hence, by 1+n ≤ 4e<sup>n/4</sup>,

```math
\sum_\alpha|f_\alpha|(1+|\alpha|)g_0(\alpha)\le4g_{0,k}\bigl(|f|_{𝒲,k,\frac14}\bigr)^{1/s}\qquad(k\in\Lambda).\qquad(9.2)
```

We quote Theorem 3 of [D] in the case p<sub>j</sub> = 1 (the numbers p<sub>j</sub> there are weights which are needed only for partial differential equations). Let g<sub>0</sub>(l) = max<sub>supp l</sub> g<sub>0,j</sub> for l ≠ 0 and g<sub>0</sub>(0) = 1, and for a series $`F=\sum_{l,m}F_{l,m}(v)e^{\mathrm il\cdot\theta}y^m`$ with coefficients in C<sup>1</sup>(𝖡)

```math
[\![F]\!]=\sum_lg_0(l)\sup_{k\in\Lambda}\ \sum_{m:(l,m)\ni k}I_k^{-s}𝒲_k^\flat(l,m)\,\|F_{l,m}\|_0^s\,e^{s|(l,m)|}.
```

(This is [[F]]<sub>0,1</sub> in [D], (2.2). 𝒲<sup>♭</sup><sub>k</sub> is the weight W<sub>k</sub> of [D], and ‖·‖<sub>0</sub> is the norm ‖·‖<sub>0</sub> of [D].)

**Theorem D** ([D], Theorem 3). *There is an absolute constant m<sub>\*</sub> with the following property. Let Λ be finite, I<sub>j</sub> > 0, m<sub>0</sub> ∈ ℕ, m<sub>0</sub> ≥ m<sub>\*</sub>, 0 < τ<sub>j</sub> ≤ 2<sup>−m<sub>0</sub></sup>, v<sup>0</sup> ∈ ℝ<sup>Λ</sup>, $`g_{0,j}=2^{-m_0}/\tau_j`$, $`𝖡=\prod_{j\in\Lambda}[v_j^0-\tau_j,v_j^0+\tau_j]`$. Let*

```math
H_0=\sum_{j\in\Lambda}\omega_j^{(0)}(v)I_jy_j+R_0+Q_0,\qquad\omega_j^{(0)}(v)=𝖾_j+v_j+\zeta_j(v),\quad𝖾_j\inℝ,
```

*be a real series in (θ,y) with coefficients in C<sup>1</sup>(𝖡), R<sub>0</sub> of degree ≤ 1 in y and without constant term, Q<sub>0</sub> with monomials of degree ≥ 2 in y only, let θ<sup>\*</sup>: 𝖡 → ℝ<sup>Λ</sup> be C<sup>1</sup>, and assume*

* *(H1) $`\sum_i\sup_{𝖡}|\partial_{v_i}\zeta_j|\le\frac14`$ for all j;*
* *(H2) [[R<sub>0</sub>]] ≤ 2<sup>−m<sub>0</sub>/2</sup>;*
* *(H3) [[Q<sub>0</sub>]] ≤ 2<sup>−0.4m<sub>0</sub></sup>;*
* *(H4) $`\tau_j\sum_i\sup_{𝖡}|\partial_{v_i}\theta^*_j|\le\frac1{16}`$ for all j.*

*Then there is a Borel set 𝐆 ⊂ 𝖡, whose complement in 𝖡 has at most the probability 2<sup>−0.07m<sub>0</sub></sup> with respect to the uniform distribution on 𝖡, and for v ∈ 𝐆 there are ω, z<sup>\*</sup>, 𝗑<sup>\*</sup> ∈ ℝ<sup>Λ</sup> and real analytic maps 𝖺, 𝖻: 𝕋<sup>Λ</sup> → ℝ<sup>Λ</sup>, such that with 𝐊(θ) = (θ+𝖺(θ),z<sup>\*</sup> + 𝖻(θ)):*

*(a) for every θ ∈ 𝕋<sup>Λ</sup> the function t ↦ 𝐊(θ+tω) is a solution of the equations (7.9) of H<sub>0</sub> at the parameter value v;*

*(b) 𝐊(𝗑<sup>\*</sup>) = (θ<sup>\*</sup>(v),0);*

*(c) $`\sum_l𝒲_k^\flat(l)|𝖺_{k,l}|^se^{s|l|/2}\le2^{-0.2m_0}`$, $`\sum_l𝒲_k^\flat(l)|𝖻_{k,l}|^se^{s|l|/2}\le2^{-0.2m_0}`$ and |z<sup>\*</sup><sub>k</sub>| ≤ 2<sup>−2.6m<sub>0</sub></sup> for all k;*

*(d) $`|\omega_j-\omega_j^{(0)}(v)|\le3\cdot2^{-5m_0}`$ for all j, and ω is a Borel function of v ∈ 𝐆. There are integers m<sub>0</sub> < m<sub>1</sub> < m<sub>2</sub> < …, which depend only on m<sub>0</sub>, such that for the uniform distribution on 𝖡 the set $`\{v\in𝐆:|l\cdot\omega(v)|\le2^{-2m_n}\}`$ has at most the probability 8·2<sup>−m<sub>n</sub></sup>, if l ∈ ℤ<sup>Λ</sup>∖{0} and n ≥ 0 satisfy |l| ≤ 2<sup>m<sub>n</sub></sup> and $`2^{-m_n}\le\min_{\mathrm{supp}\,l}\tau_j`$.*

(In [D] the supremum over k in (c) stands inside the sum over l; so (c) is a consequence of the statement there. The estimate of 𝗑<sup>\*</sup> − θ<sup>\*</sup> and part (e) of that theorem are not needed here.)

### 9.2 Verification of the hypotheses

Let (𝖡,g,θ<sup>0</sup>) be an admissible triple, and let F, Z, T<sub>5</sub> be as in Section 8. Let

```math
(\theta^*(\eta),y^*(\eta))=\varphi_F^{-1}(\theta^1(\eta),y^1(\eta),\eta),\qquad𝖲(\theta,y,\eta)=(\theta,y+y^*(\eta),\eta).
```

These are the coordinates of the given point after both normal forms. By (8.4), (7.11) and (7.2) (for the substitution $`(\theta,y)\mapsto(\theta+\theta^1(\eta)-\theta^0,y+y^1(\eta))`$ with σ = 5/4, δ = ½, and then θ = θ<sup>0</sup>, y = 0)

```math
|\theta_k^*-\theta_k^0|_{𝒲,k,\frac54},\ |y_k^*|_{𝒲,k,\frac54}\prec a_k^{2\kappa s}.\qquad(9.3)
```

Let H<sub>0</sub> = (N<sub>0</sub>+Z+T<sub>5</sub>)∘𝖲, without the monomials in η only. By (7.2) (with σ = 5/4, δ = ½) and (8.5)

```math
[T_5\circ𝖲]_{𝒲,\frac54}\le[T_5]_{𝒲,\frac{11}8}\le3A^{20}.\qquad(9.4)
```

N<sub>0</sub>∘𝖲 is ∑<sub>j</sub> ω<sub>j</sub><sup>B</sup>(η)I<sub>j</sub> y<sub>j</sub> up to a function of η. Z∘𝖲 = Z(y+y<sup>\*</sup>(η),η) does not depend on θ; its part of degree one in y is ∑<sub>j</sub> ζ<sub>j</sub><sup>(2)</sup> I<sub>j</sub> y<sub>j</sub> with $`\zeta^{(2)}_j(\eta)=I_j^{-1}(\partial_{y_j}Z)(y^*(\eta),\eta)`$. By (6.7), and since g is fixed, H<sub>0</sub> has the form required in Theorem D, with

```math
𝖾_j=\lambda_j+(S^\le g)_j,\qquad\omega_j^{(0)}=𝖾_j+v_j+\zeta_j,\qquad\zeta_j=r_j+\zeta^{(2)}_j,
```
```math
R_0=(T_5\circ𝖲)_{\le1}\text{ (without monomials in }\eta\text{ only)},\qquad Q_0=(Z\circ𝖲)_{\ge2}+(T_5\circ𝖲)_{\ge2};
```

the indices denote the parts of degree ≤ 1 and ≥ 2 in y. We verify the hypotheses for small A. 0 < τ<sub>j</sub> ≤ 2<sup>−m<sub>0</sub></sup> is contained in (4.1), and m<sub>0</sub> is large if A is small.

*(H1).* For r<sub>j</sub> we use (9.1). Only α ≠ 0 contribute, and for these g<sub>0</sub>(α) ≺ g<sub>0,j</sub>, since supp α∪{j} ∈ ℛ<sub>ℓ<sub>1</sub></sub>. So by Lemma 9(b) $`\sum_i\sup|\partial_{v_i}r_j|\prec2^{m_0}g_{0,j}\,𝗇(r_j-r_j|_{\eta=0})\prec\tau_j^{-1}\tau_ja_j^{1-\kappa}=a_j^{1-\kappa}`$. For the second term: differentiation with respect to y<sub>j</sub> multiplies a coefficient by m<sub>j</sub> ≤ |λ| and does not enlarge the support. So (7.2) (with σ = δ = 1, and then y = 0) and (7.4) give

```math
|\zeta^{(2)}_j|_{𝒲,j,1}\le C\langle Z\rangle^I_{𝒲,j,\frac32}\prec(\nu_ja_j^{2\kappa})^s,\qquad(9.5)
```

and by (9.1), (9.2) $`\sum_i\sup|\partial_{v_i}\zeta^{(2)}_j|\le4\cdot2^{m_0}g_{0,j}(|\zeta_j^{(2)}|_{𝒲,j,1})^{1/s}\prec\tau_j^{-1}\nu_ja_j^{2\kappa}=a_j^\kappa`$. For small A the sum of the two contributions is at most ¼.

*(H2), (H3).* Let G be a series in (θ,y,η). By (9.1) $`\|G_{l,m}\|_0^s\le C\sum_\alpha|G_{l,m,\alpha}|^sg_0(\alpha)^se^{s|\alpha|/4}`$. For k ∈ supp(l,m) we have $`I_k^{-s}𝒲_k^\flat(l,m)=\max_{\mathrm{supp}(l,m)}(I_kI_j)^{-s/2}\le\max_{\mathrm{supp}(l,m)}I_j^{-s}`$, and $`g_0(l)g_0(\alpha)^s\le\max_{\mathrm{supp}\,\lambda}g_{0,j}^2`$ for λ = (l,m,α). Hence [[G]] ≤ C[G]<sub>𝒲,5/4</sub>. With (9.4) this gives $`[\![R_0]\!]\le CA^{20}\le A^{\kappa/20}\le2^{-m_0/2}`$, and the contribution of T<sub>5</sub>∘𝖲 to [[Q<sub>0</sub>]] is at most CA<sup>20</sup>.

(Z∘𝖲)<sub>≥2</sub> contains only monomials with l = 0. Let k ∈ supp m. Since 𝖲 replaces y<sub>j</sub> by y<sub>j</sub>+y<sub>j</sub><sup>\*</sup>(η), the monomials y<sup>m</sup> η<sup>α</sup> of Z∘𝖲 come only from monomials e<sub>μ</sub> of Z with k ∈ supp μ. As $`𝒲_k^\flat(m)g_0(\alpha)^s\le g_{0,k}^s𝒲_k(m,\alpha)`$, (7.2) (with σ = δ = 1), (7.4) and (4.5) show

```math
[\![(Z\circ𝖲)_{\ge2}]\!]\le C\sup_kg_{0,k}^s\langle Z\rangle^I_{𝒲,k,\frac32}\le C\sup_k\bigl(2^{-m_0}\tau_k^{-1}\nu_ka_k^{2\kappa-\kappa/2}\bigr)^s=C\sup_k\bigl(2^{-m_0}a_k^{\kappa/2}\bigr)^{1/10}\le CA^{0.06\kappa}
```

by (4.1). As $`2^{-0.4m_0}\ge A^{0.04\kappa}`$, (H3) holds for small A.

*(H4).* We have $`\tau_j2^{m_0}=g_{0,j}^{-1}`$. By (9.1), (9.2), (9.3) $`\tau_j\sum_i\sup|\partial_{v_i}\theta_j^*|\le g_{0,j}^{-1}\cdot4g_{0,j}\bigl(|\theta_j^*-\theta_j^0|_{𝒲,j,\frac14}\bigr)^{1/s}\prec a_j^{2\kappa}`$, which is at most 1/16 for small A.

So Theorem D provides a set 𝐆 = 𝐆(𝖡,g,θ<sup>0</sup>) for every admissible triple.

*Non-resonance.* Let m<sub>n</sub> be the integers of Theorem D(d). For each l ∈ ℤ<sup>J</sup><sub>fin</sub>∖{0} choose n<sub>l</sub> ∈ ℕ<sub>0</sub> such that

```math
|l|\le2^{m_{n_l}},\qquad2^{-m_{n_l}}\le\min_{\mathrm{supp}\,l}\tau_j,\qquad\sum_l8\cdot2^{-m_{n_l}}\le A,
```

and put $`t_l=2^{-2m_{n_l}}>0`$. These choices depend only on A, on 𝔞 and on the given quantities, and not on N. Let 𝐆′(𝖡,g,θ<sup>0</sup>) be the set of the v ∈ 𝐆(𝖡,g,θ<sup>0</sup>) with |l·ω(v)| > t<sub>l</sub> for all l ≠ 0 with supp l ⊂ Λ. The probability of its complement for the uniform distribution on 𝖡 is at most

```math
2^{-0.07m_0}+A\le3A^{0.007\kappa}.\qquad(9.6)
```

### 9.3 The torus in the variables u

Let v ∈ 𝐆′(𝖡,g,θ<sup>0</sup>); all functions are taken at this parameter value, h = h(η), and u<sup>0</sup> is the given point, |u<sub>j</sub><sup>0</sup>|<sup>2</sup> = ξ<sub>j</sub>. Let

```math
K=\varphi_{F_B}^1\circ\Psi\circ\varphi_F^1\circ𝖲\circ𝐊:𝕋^\Lambda\toℂ^\Lambda,
```

where the values of φ<sub>F<sub>B</sub></sub><sup>1</sup> are read as points of ℂ<sup>Λ</sup> by (7.5). 𝖲, φ<sub>F</sub><sup>1</sup> preserve the form ∑<sub>k</sub> I<sub>k</sub> dy<sub>k</sub>∧dθ<sub>k</sub>, Ψ maps it to ∑Î<sub>k</sub> dŷ<sub>k</sub>∧dθ<sub>k</sub>, and φ<sub>F<sub>B</sub></sub><sup>1</sup> preserves the latter. So by Theorem D(a) t ↦ K(θ+tω) is a solution of the equations $`\mathrm i\dot u_j=\partial H^{(N)}/\partial\bar u_j`$ (with the potential V<sup>0</sup>+h) for every θ ∈ 𝕋<sup>Λ</sup>, and by Theorem D(b) and the definitions of θ<sup>\*</sup>, y<sup>\*</sup>, θ<sup>1</sup>, y<sup>1</sup>

```math
K(𝗑^*)=\varphi_{F_B}^1\circ\Psi\circ\varphi_F^1(\theta^*,y^*)=\varphi_{F_B}^1\circ\Psi(\theta^1,y^1)=u^0.\qquad(9.7)
```

*Estimates.* For functions f of θ let $`|f|^\flat_k=\sum_l𝒲_k^\flat(l)|f_l|^se^{s|l|/2}`$; this is submultiplicative. By Theorem D(c), (9.3) and $`2^{-0.2m_0}\le2A^{\kappa/50}`$ we have |𝖺<sub>k</sub>|<sup>♭</sup><sub>k</sub>, $`|z^*_k+y_k^*+𝖻_k|^\flat_k\le CA^{\kappa/50}`$. For fixed η ∈ [−1,1]<sup>Λ</sup> the quasi-norms of $`a_k^\pm,b_k^\pm,a_k^B,b_k^B`$, as functions of (θ,y), with the weight 𝒲<sup>♭</sup> are not larger than those in (8.4), (7.6), because 𝒲<sub>k</sub><sup>♭</sup> ≤ 𝒲<sub>k</sub>. We use (7.2) for the weight 𝒲<sup>♭</sup>, with σ = δ = ½, first for φ<sub>F</sub><sup>1</sup> and the substitution $`(\theta,y)\mapsto(\theta+𝖺(\theta),y+z^*+y^*+𝖻(\theta))`$, at y = 0:

```math
\varphi_F^1\circ𝖲\circ𝐊(\theta)=(\theta+a^{(1)}(\theta),b^{(1)}(\theta)),\qquad|a_k^{(1)}|_k^\flat,\ |b_k^{(1)}|_k^\flat\le CA^{\kappa/50}.\qquad(9.8)
```

Then $`\Psi(\theta+a^{(1)},b^{(1)})=(\theta+a^{(1)},b^{(2)})`$ with $`b_k^{(2)}=\hat I_k^{-1}(\xi_k'-\xi_k+I_kb_k^{(1)})`$, and by Lemma 9(b) $`|b_k^{(2)}|_k^\flat\prec a_k^{s(1-\kappa)}+a_k^{s(n_*-1-2\kappa)}\prec a_k^{10\kappa s}`$, as n<sub>\*</sub> − 1 − 2κ = 5/16 = 10κ. Finally, by (7.6), $`\varphi_{F_B}^1(\theta+a^{(1)},b^{(2)})=(\theta+a^{(3)},b^{(3)})`$ with

```math
|a_k^{(3)}|_k^\flat\le CA^{\kappa/50},\qquad|b_k^{(3)}|_k^\flat\prec a_k^{10\kappa s}.
```

So $`K_k(\theta)=(\xi_k+\hat I_kb_k^{(3)})^{1/2}e^{-\mathrm i(\theta_k+a_k^{(3)})}=:|u_k^0|e^{-\mathrm i\theta_k}(1+g_k(\theta))`$. (The function g<sub>k</sub>(θ) should not be confused with the number g<sub>x</sub> of (6.2).) As Î<sub>k</sub> ≤ ξ<sub>k</sub> by (6.5), the power series of (1+x)<sup>1/2</sup> and e<sup>x</sup> give, together with $`|b_k^{(3)}(\theta)|\le(|b_k^{(3)}|_k^\flat)^{1/s}\prec a_k^{10\kappa}`$ for real θ, and with 8κ = ¼, for small A

```math
|g_k|_k^\flat\le A^{\kappa/60},\qquad\bigl||K_k(\theta)|^2-|u_k^0|^2\bigr|=\hat I_k|b_k^{(3)}(\theta)|\le a_k^{1/4}|u_k^0|^2\qquad(k\in\Lambda,\ \theta\in𝕋^\Lambda).\qquad(9.9)
```

*Frequencies.* In the coordinates (θ,y) of Lemma 12 the solution is $`(\theta(t),y(t))=(\theta+t\omega+a^{(1)}(\theta+t\omega),b^{(1)}(\theta+t\omega))`$, and |y<sub>k</sub>(t)| ≤ 1 by (9.8). So ω<sub>k</sub> is the mean value of θ̇<sub>k</sub>, and by (7.9) and Lemma 12

```math
\dot\theta_k-\omega_k^B=I_k^{-1}\partial_{y_k}P_*+I_k^{-1}\partial_{y_k}T_4 .
```

At real points with |y<sub>j</sub>| ≤ 1 the first term is bounded by $`CI_k^{-1}𝗇_{k,\frac{15}8}(P_*)\prec\nu_ka_k^{2\kappa}=a_k^{n_*-\kappa}`$. For the second one we use that 𝒲(λ) ≥ I<sub>k</sub><sup>−s</sup> g<sub>0,k</sub><sup>2</sup> for λ ∋ k, so that $`\sum_{\lambda\ni k}|T_{4,\lambda}|^se^{\frac{15}8s|\lambda|}\le2A^{20}I_k^sg_{0,k}^{-2}`$ and

```math
I_k^{-1}|\partial_{y_k}T_4|\le C\bigl(2A^{20}g_{0,k}^{-2}\bigr)^{1/s}=C'A^{200}(2^{m_0}\tau_k)^{20}\le\tau_k .
```

As τ<sub>k</sub> = a<sub>k</sub><sup>21/16</sup>, we obtain $`|\omega_k-\omega_k^B|\prec a_k^{21/16}`$. By (6.6) and Lemma 9 $`|\omega_k^B-\lambda_k-(S^\le h)_k-\sum_mB_{km}^\le|u_m^0|^2|\prec a_k^2`$. Finally, if {k,x} ∉ ℛ<sub>1</sub> or {k,m} ∉ ℛ<sub>1</sub>, then |k−x| > ½ϱ<sub>k</sub>, respectively |k−m| > ½ϱ<sub>k</sub>, by (R4). By (5.5) and (4.3) $`S_{kx}\le a_k^{-2\beta}e^{-2\gamma_0|k-x|}`$ and

```math
|B_{km}|\le2b_*\sum_xS_{kx}S_{mx}\le Ca_k^{-2\beta}a_m^{-2\beta}e^{-\gamma_0|k-m|}\le Ca_k^{-4\beta}e^{-\gamma_0|k-m|/2} .
```

So by (4.8) $`\sum_x|S_{kx}-S_{kx}^\le||h_x|`$ and $`\sum_m|B_{km}-B_{km}^\le||u_m^0|^2`$ are at most a<sub>k</sub><sup>2</sup> for small A. Altogether, for small A,

```math
\Bigl|\omega_k-\lambda_k-(Sh)_k-\sum_{m\in\Lambda}B_{km}|u_m^0|^2\Bigr|\le a_k^{5/4}\qquad(k\in\Lambda).\qquad(9.10)
```

## 10. Infinite volume: proof of Theorem 2

### 10.1 The sets of good points

Let Λ<sub>∞</sub> = J and H<sub>V,∞</sub> = H<sub>V</sub>. For l ∈ ℤ<sup>J</sup><sub>fin</sub> let $`𝒲_j^\flat(l)=\max_{i\in\mathrm{supp}\,l\cup\{j\}}(I_j/I_i)^{s/2}`$; for supp l∪{j} ⊂ Λ<sub>N</sub> this is the number used before. For N ∈ ℕ∪{∞} let 𝒜<sub>N</sub> be the set of all pairs $`(V,q)\in[0,W]^{\Lambda_N}\timesℂ^{\Lambda_N}`$ with |q<sub>x</sub>|<sup>2</sup> ≤ a<sub>x</sub> (x ∈ Λ<sub>N</sub>), for which there are

* a good potential V<sup>0</sup> ∈ [0,W]<sup>Λ<sub>N</sub></sup> with $`|V_x-V_x^0|\le a_x^{1+\kappa}`$ for all x ∈ Λ<sub>N</sub>, and a basis (φ<sub>j</sub>) with eigenvalues λ<sub>j</sub> as in (4.6) for V<sup>0</sup>; we write h = V−V<sup>0</sup>, u<sub>j</sub> = ∑<sub>x</sub> φ<sub>j</sub>(x)q<sub>x</sub>, and S, B are defined by (5.4), with sums over Λ<sub>N</sub>;
* ω ∈ ℝ<sup>Λ<sub>N</sub></sup>, 𝗑 ∈ 𝕋<sup>Λ<sub>N</sub></sup> and functions $`g_j(\theta)=\sum_lg_{j,l}e^{\mathrm il\cdot\theta}`$ on 𝕋<sup>Λ<sub>N</sub></sup> (j ∈ Λ<sub>N</sub>, l ∈ ℤ<sup>J</sup><sub>fin</sub>, supp l ⊂ Λ<sub>N</sub>);

such that with $`K_j(\theta)=|u_j|e^{-\mathrm i\theta_j}(1+g_j(\theta))`$ and $`𝒦_x(\theta)=\sum_{j\in\Lambda_N}\varphi_j(x)K_j(\theta)`$

1. $`\sum_l|g_{j,l}|^s\,𝒲_j^\flat(l)\,e^{s|l|/2}\le A^{\kappa/60}`$ for all j ∈ Λ<sub>N</sub>;
2. $`|\omega_j-\lambda_j-(Sh)_j-\sum_{i\in\Lambda_N}B_{ji}|u_i|^2|\le a_j^{5/4}`$ for all j ∈ Λ<sub>N</sub>;
3. |l·ω| ≥ t<sub>l</sub> for all l ≠ 0 with supp l ⊂ Λ<sub>N</sub>;
4. K(𝗑) = u, |u<sub>j</sub>|<sup>2</sup> ≥ ½a<sub>j</sub><sup>1+κ</sup>, and $`\bigl||K_j(\theta)|^2-|u_j|^2\bigr|\le a_j^{1/4}|u_j|^2`$ for all j ∈ Λ<sub>N</sub>, θ ∈ 𝕋<sup>Λ<sub>N</sub></sup>;
5. for every θ ∈ 𝕋<sup>Λ<sub>N</sub></sup> the function Q(t) = 𝒦(θ+tω) satisfies

```math
Q_x(t)=Q_x(0)-\mathrm i\int_0^t\Bigl(V_xQ_x+\sum_{y\in\Lambda_N}T_{xy}Q_y+b_x|Q_x|^2Q_x\Bigr)(t')\,dt'\qquad(x\in\Lambda_N,\ t\inℝ).
```

*Convergence of the sums.* Let (φ<sub>j</sub>) be as in (4.6), |q<sub>x</sub>|<sup>2</sup> ≤ a<sub>x</sub>, |h<sub>x</sub>| ≤ 1. As in (6.1) |u<sub>j</sub>| ≤ a<sub>j</sub><sup>1/2−2β</sup> for small A. The inequalities

```math
|\varphi_j(x)|\le a_j^{-\beta}e^{-\gamma_0|x-j|},\quad|B_{ij}|\le Ca_i^{-2\beta}a_j^{-2\beta}e^{-\gamma_0|i-j|},\quad|K_j(\theta)|\le2|u_j|\le2a_j^{\frac12-2\beta}\qquad(10.1)
```

show, with (4.4), that all sums which occur are dominated by convergent series which do not depend on N, V, q, θ.

**Lemma 14.** *Let A be small. Let N<sub>n</sub> ∈ ℕ (n ∈ ℕ) and N ∈ ℕ∪{∞} be such that either N<sub>n</sub> = N for all n, or N = ∞ and N<sub>n</sub> → ∞.*

*(a) If $`V^{(n)}\in[0,W]^{\Lambda_{N_n}}`$ is good and V<sub>x</sub><sup>(n)</sup> → V<sub>x</sub> for all x ∈ Λ<sub>N</sub>, then V is good.*

*(b) If $`(V^{(n)},q^{(n)})\in𝒜_{N_n}`$ and V<sup>(n)</sup><sub>x</sub> → V<sub>x</sub>, q<sub>x</sub><sup>(n)</sup> → q<sub>x</sub> for all x ∈ Λ<sub>N</sub>, then (V,q) ∈ 𝒜<sub>N</sub>.*

*In particular the set of the good potentials and 𝒜<sub>N</sub> are compact for N < ∞.*

*Proof.* (a) Let φ<sub>j</sub><sup>(n)</sup>, λ<sub>j</sub><sup>(n)</sup> belong to V<sup>(n)</sup>. The numbers φ<sub>j</sub><sup>(n)</sup>(x), λ<sub>j</sub><sup>(n)</sup> are bounded. By a diagonal argument we may assume, after passing to a subsequence, that φ<sub>j</sub><sup>(n)</sup>(x) → φ<sub>j</sub>(x), λ<sub>j</sub><sup>(n)</sup> → λ<sub>j</sub> for all j, x ∈ Λ<sub>N</sub>. The equation $`H_{V^{(n)},N_n}\varphi_j^{(n)}=\lambda_j^{(n)}\varphi_j^{(n)}`$ at the point x contains only finitely many values of φ<sub>j</sub><sup>(n)</sup>; so it holds in the limit. By (4.6) and dominated convergence $`\sum_x\varphi_i(x)\varphi_j(x)=\delta_{ij}`$ and ∑<sub>x</sub> φ<sub>j</sub>(x)<sup>4</sup> ≥ a<sub>j</sub><sup>β</sup>, and the other inequalities in (4.6) are clear. *Completeness:* for every x we have $`\sum_{j\in\Lambda_{N_n}}\varphi_j^{(n)}(x)^2=1`$, if n is large, and the terms are bounded by $`a_j^{-2\beta}e^{-2\gamma_0|x-j|}`$, which is summable over j ∈ J. So ∑<sub>j</sub> φ<sub>j</sub>(x)<sup>2</sup> = 1 for all x ∈ Λ<sub>N</sub>, i.e. the unit vectors of ℓ<sup>2</sup>(Λ<sub>N</sub>) belong to the closed span of the orthonormal system (φ<sub>j</sub>).

(b) Let $`V^{0(n)},\varphi^{(n)},\lambda^{(n)},\omega^{(n)},𝗑^{(n)},g^{(n)},K^{(n)}`$ belong to (V<sup>(n)</sup>,q<sup>(n)</sup>). By (a) we may assume that V<sup>0(n)</sup>, φ<sup>(n)</sup>, λ<sup>(n)</sup> converge to V<sup>0</sup>, φ, λ, where V<sup>0</sup> is good with the basis φ. By dominated convergence u<sub>j</sub><sup>(n)</sup> → u<sub>j</sub>, (S<sup>(n)</sup> h<sup>(n)</sup>)<sub>j</sub> → (Sh)<sub>j</sub>, B<sub>ij</sub><sup>(n)</sup> → B<sub>ij</sub>, $`\sum_iB_{ji}^{(n)}|u_i^{(n)}|^2\to\sum_iB_{ji}|u_i|^2`$. We regard g<sub>j</sub><sup>(n)</sup> as functions on 𝕋<sup>Λ<sub>N</sub></sup>, and put g<sub>j,l</sub><sup>(n)</sup> = 0 if supp l ⊄ Λ<sub>N<sub>n</sub></sub>. By 1. and 2. all coefficients g<sub>j,l</sub><sup>(n)</sup> and, for fixed j, the numbers ω<sub>j</sub><sup>(n)</sup> are bounded. So we may assume that g<sub>j,l</sub><sup>(n)</sup> → g<sub>j,l</sub>, ω<sub>j</sub><sup>(n)</sup> → ω<sub>j</sub>, 𝗑<sub>j</sub><sup>(n)</sup> → 𝗑<sub>j</sub> in 𝕋 for all j, l. By Fatou's lemma 1. holds for g<sub>j,l</sub>, and 2., 3. are clear.

*Uniform convergence.* Let j and X > 0 be given. The set $`ℒ_X=\{l:𝒲_j^\flat(l)e^{s|l|/4}\le X\}`$ is finite, since $`𝒲_j^\flat(l)\ge(I_j/I_i)^{s/2}`$ for i ∈ supp l, and I<sub>i</sub> → 0 for |i| → ∞. By 1. and $`\sum x_l\le(\sum x_l^s)^{1/s}`$

```math
\sum_{l\notinℒ_X}|g_{j,l}^{(n)}|\le\Bigl(\sum_{l\notinℒ_X}|g_{j,l}^{(n)}|^s\Bigr)^{1/s}\le\Bigl(\frac{A^{\kappa/60}}X\Bigr)^{1/s}
```

uniformly in n, and the same is true for g<sub>j,l</sub>. Hence $`g_j^{(n)}\to g_j:=\sum_lg_{j,l}e^{\mathrm il\cdot\theta}`$ uniformly on 𝕋<sup>Λ<sub>N</sub></sup>, and g<sub>j</sub> is continuous. So K<sub>j</sub><sup>(n)</sup> → K<sub>j</sub> uniformly. This gives 4.: $`K_j(𝗑)=\lim K_j^{(n)}(𝗑^{(n)})=\lim u_j^{(n)}=u_j`$, and the estimates pass to the limit.

*The equations.* For θ ∈ 𝕋<sup>Λ<sub>N</sub></sup>

```math
|g_j^{(n)}(\theta+t\omega^{(n)})-g_j(\theta+t\omega)|\le\sup|g_j^{(n)}-g_j|+|g_j(\theta+t\omega^{(n)})-g_j(\theta+t\omega)|\to0
```

locally uniformly in t, because the Fourier series of g<sub>j</sub> converges absolutely and ω<sup>(n)</sup> → ω componentwise. (If N = ∞, the components of θ and ω<sup>(n)</sup> outside of Λ<sub>N<sub>n</sub></sub> do not occur in g<sup>(n)</sup>; let these components of ω<sup>(n)</sup> be 0.) So $`K_j^{(n)}(\theta+t\omega^{(n)})\to K_j(\theta+t\omega)`$ locally uniformly in t, for every j, and by (10.1) and dominated convergence $`𝒦_x^{(n)}(\theta+t\omega^{(n)})\to𝒦_x(\theta+t\omega)`$ locally uniformly in t, for every x. As T has finite range, the equation in 5. at the point x contains only finitely many components. So it holds in the limit.

Finally, for N < ∞ both sets are bounded, and closed by (a), (b). ∎

### 10.2 Probability

**Lemma 15.** *There are C ≥ 1 and c > 0 such that for small A and all N ∈ ℕ, N ≥ N<sub>0</sub>*

```math
ℙ\bigl(V|_{\Lambda_N}\text{ is good and }(V|_{\Lambda_N},q(0)|_{\Lambda_N})\in𝒜_N\bigr)\ge1-CA^c .
```

*Proof.* Let Λ = Λ<sub>N</sub>. If V|<sub>Λ</sub> is good, it belongs to a box 𝖰 of Section 6.1 which contains a good potential. By (4.7) it is sufficient to show that for every such box, with the good potential V<sup>0</sup> = V<sup>0</sup>(𝖰) and with 𝒰, 𝐏 as in Section 6.1,

```math
𝐏\bigl\{(h,u)\in𝒰:\ (V^0+h,Uu)\notin𝒜_N\bigr\}\le CA^c .\qquad(10.2)
```

Let 𝒰<sup>2</sup> be the set of the (h,u) ∈ 𝒰 with (V<sup>0</sup>+h,Uu) ∈ 𝒜<sub>N</sub>; it is compact by Lemma 14. If (𝖡,g,θ<sup>0</sup>) is admissible and v ∈ 𝐆′(𝖡,g,θ<sup>0</sup>), the point with the coordinates (g,v,θ<sup>0</sup>) belongs to 𝒰<sup>2</sup>: this is (6.1), (6.5), (9.9), (9.10), the definition of 𝐆′, (9.7) and the statement before it. (The equations for u are those for q = Uu, see (5.1), (5.2).)

For a point of 𝒰<sup>1</sup> (Lemma 10) with the coordinates (g,v,θ<sup>0</sup>) let 𝖡(v) be the box which contains v. Then (𝖡(v),g,θ<sup>0</sup>) is admissible. For every admissible triple 𝖡×{(g,θ<sup>0</sup>)} ⊂ 𝒰, and by (9.6) the set of the v ∈ 𝖡 for which (g,v,θ<sup>0</sup>) does not belong to 𝒰<sup>2</sup> has at most the measure 3A<sup>0.007κ</sup>|𝖡|. 𝐏 has a constant density ρ in the coordinates (g,v,θ<sup>0</sup>). So by Fubini's theorem

```math
𝐏(𝒰^1\setminus𝒰^2)\le\sum_{𝖡}\int_{\{(g,\theta^0):\,𝖡\times\{(g,\theta^0)\}\subset𝒰\}}3A^{0.007\kappa}\,|𝖡|\,\rho\;dg\,d\theta^0\le3A^{0.007\kappa}
```

(if (𝖡,g,θ<sup>0</sup>) is not admissible for some (g,θ<sup>0</sup>) in the domain of integration, then 𝖡×{(g,θ<sup>0</sup>)} does not meet 𝒰<sup>1</sup>). Together with Lemma 10 this proves (10.2). ∎

Let 𝒢 be the set of all (V,z) for which the event in Lemma 15 takes place for infinitely many N ∈ ℕ, and for which |q<sub>x</sub>(0)|<sup>2</sup> ≥ a<sub>x</sub><sup>3/2</sup> for all x ∈ J. It is a Borel set by Lemma 14. The probability that the event takes place for infinitely many N is at least the upper limit of the probabilities in Lemma 15, and |q<sub>x</sub>(0)|<sup>2</sup> < a<sub>x</sub><sup>3/2</sup> means |z<sub>x</sub>|<sup>2</sup> < a<sub>x</sub><sup>1/2</sup>, which has at most the probability 2a<sub>x</sub><sup>1/2</sup>. So $`ℙ(𝒢)\ge1-CA^c-\sum_x2a_x^{1/2}\ge1-CA^{c'}`$ with some c′ > 0. *From now on let (V,z) ∈ 𝒢.* By Lemma 14 V is good and (V,q(0)) ∈ 𝒜<sub>∞</sub>. Let $`V^0,\varphi_j,\lambda_j,h,u,\omega,𝗑,K,𝒦`$ be as in the definition of 𝒜<sub>∞</sub>.

### 10.3 The solution, and proof of (a) and (b)

*Continuity.* By (10.1) $`|𝒦_x(\theta)|\le\sum_j2a_j^{\frac12-3\beta}e^{-\gamma_0|x-j|}\le Ca_x^{\frac12-3\beta}`$ (see (4.4)), and this sequence belongs to ℓ<sup>2</sup>(J). The components 𝒦<sub>x</sub> are continuous on 𝕋<sup>J</sup> (uniformly convergent series of continuous functions). So 𝒦: 𝕋<sup>J</sup> → ℓ<sup>2</sup>(J) is continuous. By 5. t ↦ 𝒦(θ+tω) is a solution of (1.1) in ℓ<sup>2</sup>(J) for every θ. By 4. 𝒦(𝗑) = ∑<sub>j</sub> u<sub>j</sub> φ<sub>j</sub> = q(0), since (φ<sub>j</sub>) is an orthonormal basis. As the solution of (1.1), (1.5) in ℓ<sup>2</sup>(J) is unique,

```math
q(t)=𝒦(𝗑+t\omega)\qquad(t\inℝ).
```

*Injectivity and density.* From 1., 𝒲<sub>j</sub><sup>♭</sup> ≥ 1 and 1/s = 10 we get $`\sum_l|g_{j,l}|e^{|l|/2}\le A^{\kappa/6}\le\frac1{10}`$ for small A. Let 𝒦(θ) = 𝒦(θ′). Then $`K_j(\theta)=\langle\varphi_j,𝒦(\theta)\rangle=K_j(\theta')`$ for all j, and u<sub>j</sub> ≠ 0. Let d<sub>j</sub> ∈ [0,π] be the distance of θ<sub>j</sub>−θ<sub>j</sub>′ to 2πℤ. From $`e^{-\mathrm i(\theta_j-\theta_j')}=(1+g_j(\theta'))/(1+g_j(\theta))`$ and |l| ≤ e<sup>|l|/2</sup>

```math
\tfrac2\pi d_j\le|e^{-\mathrm i(\theta_j-\theta'_j)}-1|\le\tfrac{10}9|g_j(\theta)-g_j(\theta')|\le\tfrac{10}9\sum_l|g_{j,l}||l|\,\sup_id_i\le\tfrac19\sup_id_i .
```

So $`\sup_jd_j\le\frac\pi{18}\sup_id_i`$, i.e. θ = θ′. As 𝕋<sup>J</sup> is compact, 𝒦 is a homeomorphism onto its image. By 3. l·ω ≠ 0 for l ≠ 0. So {𝗑+tω: t ∈ ℝ} is dense in 𝕋<sup>J</sup> by Kronecker's theorem (applied to finitely many coordinates), and the orbit of q is dense in 𝒦(𝕋<sup>J</sup>).

*Almost periodicity.* 𝒦 is uniformly continuous on the compact group 𝕋<sup>J</sup>. So it is a uniform limit of continuous functions of finitely many variables θ<sub>j</sub>, and these are uniform limits of their Fejér means, which are trigonometric polynomials with coefficients in ℓ<sup>2</sup>(J). Hence q(t) = 𝒦(𝗑+tω) is a uniform limit of finite sums $`\sum_nx_ne^{\mathrm i\tau_nt}`$, x<sub>n</sub> ∈ ℓ<sup>2</sup>(J).

*The upper bound in (1.6).* Let θ ∈ 𝕋<sup>J</sup>. By 4. $`|K_j(\theta)|\le\sqrt2\,|u_j|\le\sqrt2\sum_y|\varphi_j(y)|a_y^{1/2}`$. So

```math
|𝒦_x(\theta)|\le\sqrt2\sum_{y\in J}D_{xy}a_y^{1/2},\qquad D_{xy}=\sum_{j\in J}|\varphi_j(x)\varphi_j(y)| .
```

We have D<sub>xy</sub> ≤ 1 by the inequality of Cauchy and Schwarz and ∑<sub>j</sub> φ<sub>j</sub>(x)<sup>2</sup> = 1. On the other hand (4.6) and (4.3) give $`D_{xy}\le Ca_x^{-2\beta}e^{-\gamma_0|x-y|/2}`$. Let $`R=R_x=\frac8{\gamma_0}\log\frac1{a_x}`$. If |x−y| > R, then $`e^{-\gamma_0|x-y|/2}\le a_x^2e^{-\gamma_0|x-y|/4}`$. As a<sub>y</sub> ≤ 1,

```math
|𝒦_x(\theta)|\le\sqrt2\,\Bigl((2R+1)^d\max_{|y-x|\le R}a_y^{1/2}+Ca_x^{2-2\beta}\Bigr)\le(3R)^d\max_{|y-x|\le R}a_y^{1/2}
```

for small A, since R is then large. This is the first inequality in (1.6). By (4.3) $`\max_{|y-x|\le R}a_y\le Ce^{\rho_0R}a_x=Ca_x^{1-8\rho_0/\gamma_0}`$ and 8ρ<sub>0</sub>/γ<sub>0</sub> ≤ 10<sup>−4</sup>. So the second inequality holds for small A.

*The lower bound in (1.6).* Let x ∈ J, $`r=\frac12R_x=\frac4{\gamma_0}\log\frac1{a_x}`$, 𝖩 = {j: |j−x| ≤ r}. If |x−j| > r, then $`e^{-\gamma_0|x-j|}\le a_x^2e^{-\gamma_0|x-j|/2}`$. So by (10.1) and (4.4) $`|\sum_{j\notin𝖩}\varphi_j(x)u_j|\le a_x^2`$. As |q<sub>x</sub>(0)| ≥ a<sub>x</sub><sup>3/4</sup> and ∑<sub>j</sub> φ<sub>j</sub>(x)<sup>2</sup> = 1,

```math
\Bigl(\sum_{j\in𝖩}|u_j|^2\Bigr)^{1/2}\ge\Bigl|\sum_{j\in𝖩}\varphi_j(x)u_j\Bigr|\ge|q_x(0)|-a_x^2\ge(1-a_x)|q_x(0)| .
```

For small A it follows with 4. that $`\sum_{j\in𝖩}|K_j(\theta)|^2\ge\frac9{10}|q_x(0)|^2`$ for all θ. Let w = 𝒦(θ), and let w′ be its restriction to {y: |y−x| ≤ 2r}. For j ∈ 𝖩 and |y−x| > 2r we have |y−j| ≥ ½|y−x|, a<sub>j</sub><sup>−β</sup> ≤ Ca<sub>x</sub><sup>−2β</sup> by (4.3), and |w<sub>y</sub>| ≤ 1. So $`|\langle\varphi_j,w-w'\rangle|\le Ca_x^{-2\beta}\sum_{|y-x|>2r}e^{-\gamma_0|y-x|/2}\le Ca_x^{2-2\beta}`$, and

```math
\bigl(\tfrac9{10}\bigr)^{1/2}|q_x(0)|\le\Bigl(\sum_{j\in𝖩}|\langle\varphi_j,w\rangle|^2\Bigr)^{1/2}\le\|w'\|_{\ell^2}+C(2r+1)^{d/2}a_x^{2-2\beta}\le\|w'\|_{\ell^2}+a_x|q_x(0)| .
```

Hence $`\sum_{|y-x|\le2r}|𝒦_y(\theta)|^2\ge\frac12|q_x(0)|^2`$ for small A, and 2r = R<sub>x</sub>. (a) and (b) are proved.

### 10.4 The eigenfunctions of H<sub>V</sub>, and proof of (c) and (d)

V and V<sup>0</sup> are good. Let (ψ<sub>k</sub>), (E<sub>k</sub>) be the basis and the eigenvalues in (4.6) for V, and (φ<sub>i</sub>), (λ<sub>i</sub>) those for V<sup>0</sup>; so V = V<sup>0</sup>+h, |h<sub>x</sub>| ≤ a<sub>x</sub><sup>1+κ</sup>.

**Lemma 16.** *Let A be small. There is a bijection π: J → J with e<sup>γ<sub>0</sub>|π(j)−j|</sup> ≺ 1, and there are signs ϵ<sub>j</sub> ∈ {1,−1}, such that for ψ̂<sub>j</sub> = ϵ<sub>j</sub> ψ<sub>π(j)</sub>, Ê<sub>j</sub> = E<sub>π(j)</sub>*

```math
|\hat\psi_j(x)-\varphi_j(x)|\prec a_j^{1+\kappa}e^{-\gamma_0|x-j|/8},\qquad|\hat E_j-\lambda_j-(Sh)_j|\prec a_j^{2+2\kappa}\qquad(j,x\in J).\qquad(10.3)
```

*Proof.* Let O<sub>ki</sub> = ⟨ψ<sub>k</sub>,φ<sub>i</sub>⟩. The matrix (O<sub>ki</sub>) is orthogonal, and

```math
(E_k-\lambda_i)O_{ki}=\langle\psi_k,(H_V-H_{V^0})\varphi_i\rangle=\langle\psi_k,h\varphi_i\rangle .\qquad(10.4)
```

By (4.6) and (4.3)

```math
|O_{ki}|\le Ca_i^{-2\beta}e^{-\gamma_0|k-i|/2},\qquad|\langle\psi_k,h\varphi_i\rangle|\le Ca_i^{1+\kappa-2\beta}e^{-\gamma_0|k-i|/2}.\qquad(10.5)
```

We fix i. By (10.5) and (4.8) $`\sum_{|k-i|>\varrho_i}O_{ki}^2\le a_i^{10}`$. For |k−i| ≤ ϱ<sub>i</sub> and |E<sub>k</sub>−λ<sub>i</sub>| > a<sub>i</sub><sup>2β</sup> (10.4), (10.5) give $`|O_{ki}|\le Ca_i^{1+\kappa-4\beta}`$. Since ∑<sub>k</sub> O<sub>ki</sub><sup>2</sup> = 1, there is a k with |k−i| ≤ ϱ<sub>i</sub> and |E<sub>k</sub>−λ<sub>i</sub>| ≤ a<sub>i</sub><sup>2β</sup>. If there were two, k ≠ k′, then |E<sub>k</sub>−E<sub>k′</sub>| ≤ 2a<sub>i</sub><sup>2β</sup>, but by (4.6) for V (with |l| = 2) and (R1)

```math
|E_k-E_{k'}|\ge a_k^\beta(1+2\varrho_i)^{-K_0}\ge c\,a_i^{\beta+\beta^2}(1+2\varrho_i)^{-K_0},
```

which is larger than 2a<sub>i</sub><sup>2β</sup> for small A, since β < 1. So there is exactly one such k. We call it π(i), and we have

```math
1-O_{\pi(i)i}^2=\sum_{k\ne\pi(i)}O_{ki}^2\prec a_i^{2+2\kappa}.\qquad(10.6)
```

*π is a bijection.* If π(i) = π(i′) = k, i ≠ i′, then O<sub>ki</sub><sup>2</sup>+O<sub>ki′</sub><sup>2</sup> > 1, which is impossible since ∑<sub>i</sub> O<sub>ki</sub><sup>2</sup> = 1. We can exchange the roles of V and V<sup>0</sup> (all assumptions are symmetric). So for every k there is an i with O<sub>ki</sub><sup>2</sup> > ½. By (10.6) this implies k = π(i).

By (10.5) and O<sub>π(i)i</sub><sup>2</sup> ≥ ½ we have $`e^{\gamma_0|\pi(i)-i|/2}\le2Ca_i^{-2\beta}`$. This gives the first assertion. Let ϵ<sub>i</sub> be the sign of O<sub>π(i)i</sub>.

*Estimate of O<sub>ki</sub> for k = π(j), i ≠ j.* If |i−j| ≤ ϱ<sub>j</sub>, then by (4.6) for V<sup>0</sup>, and |E<sub>k</sub>−λ<sub>j</sub>| ≤ a<sub>j</sub><sup>2β</sup>, $`|E_k-\lambda_i|\ge|\lambda_j-\lambda_i|-a_j^{2\beta}\ge\frac12a_j^\beta(1+\varrho_j)^{-K_0}`$, so by (10.4), (10.5), (R1) $`|O_{ki}|\prec a_j^{1+\kappa}e^{-\gamma_0|k-i|/2}`$. If |i−j| > ϱ<sub>j</sub>, then $`|k-i|\ge\frac12|i-j|\ge\frac12\varrho_j`$, and the first inequality in (10.5), with $`a_i^{-2\beta}\le Ce^{2\beta\rho_0|i-j|}a_j^{-2\beta}`$, gives $`|O_{ki}|\le a_j^2e^{-\gamma_0|k-i|/4}`$ for small A, by (4.8). As e<sup>γ<sub>0</sub>|k−j|</sup> ≺ 1, in all cases

```math
|O_{\pi(j)i}|\prec a_j^{1+\kappa}e^{-\gamma_0|i-j|/4}\qquad(i\ne j).\qquad(10.7)
```

Since $`\hat\psi_j=\epsilon_j\sum_iO_{\pi(j)i}\varphi_i`$, (10.6), (10.7) and (4.6) imply the first estimate in (10.3). For the second one we use (10.4) with k = π(j) and i = j:

```math
(E_k-\lambda_j)O_{kj}=\langle\psi_k,h\varphi_j\rangle=\sum_iO_{ki}\langle\varphi_i,h\varphi_j\rangle=O_{kj}(Sh)_j+\sum_{i\ne j}O_{ki}\langle\varphi_i,h\varphi_j\rangle .
```

As $`|\langle\varphi_i,h\varphi_j\rangle|\le Ca_j^{1+\kappa-2\beta}e^{-\gamma_0|i-j|/2}`$ and |O<sub>kj</sub>| ≥ ½, (10.7) gives the assertion. ∎

*Proof of (c).* The functions ψ̂<sub>j</sub> form an orthonormal basis of eigenfunctions of H<sub>V</sub>. By (4.6) for V and Lemma 16 $`|\hat\psi_j(x)|\le a_{\pi(j)}^{-\beta}e^{\gamma_0|\pi(j)-j|}e^{-\gamma_0|x-j|}\prec e^{-\gamma_0|x-j|}`$. So by (4.5) $`|\hat\psi_j(x)|\le a_j^{-1/100}e^{-\gamma_0|x-j|}`$ for small A.

Let w = 𝒦(θ) for some θ ∈ 𝕋<sup>J</sup>. (q(0) is of this form.) By (10.6), (10.7) and $`|\langle\varphi_i,w\rangle|=|K_i(\theta)|\prec a_i^{1/2}`$

```math
\bigl|\langle\hat\psi_j,w\rangle-\langle\varphi_j,w\rangle\bigr|\le\bigl||O_{\pi(j)j}|-1\bigr||K_j(\theta)|+\sum_{i\ne j}|O_{\pi(j)i}||K_i(\theta)|\prec a_j^{\frac32+\kappa},
```
```math
\bigl||\langle\hat\psi_j,w\rangle|^2-|K_j(\theta)|^2\bigr|\prec a_j^{2+\kappa}.\qquad(10.8)
```

By 4. |u<sub>j</sub>|<sup>2</sup> ≥ ½a<sub>j</sub><sup>1+κ</sup> and $`||K_j(\theta)|^2-|u_j|^2|\le a_j^{1/4}|u_j|^2`$. By (10.8), also for w = q(0), |⟨ψ̂<sub>j</sub>,𝒦(θ)⟩|<sup>2</sup> and |⟨ψ̂<sub>j</sub>,q(0)⟩|<sup>2</sup> differ from |K<sub>j</sub>(θ)|<sup>2</sup> and |u<sub>j</sub>|<sup>2</sup> by at most a<sub>j</sub><sup>1/2</sup>|u<sub>j</sub>|<sup>2</sup>. This gives (1.7) for ψ̂<sub>j</sub> in place of ψ<sub>j</sub>, as κ = 1/32.

*Proof of (d).* Let $`\hat B_{ij}=(2-\delta_{ij})\sum_xb_x\hat\psi_i(x)^2\hat\psi_j(x)^2`$. By (10.3) and (4.6) $`|\hat\psi_i(x)^2-\varphi_i(x)^2|\prec a_i^{1+\kappa}e^{-\gamma_0|x-i|/8}`$. With (10.8) for w = q(0), and |u<sub>i</sub>|<sup>2</sup> ≺ a<sub>i</sub>, we obtain

```math
\Bigl|\sum_i\hat B_{ji}|\langle\hat\psi_i,q(0)\rangle|^2-\sum_iB_{ji}|u_i|^2\Bigr|\prec\sum_{i,x}e^{-\gamma_0(|x-i|+|x-j|)/8}\bigl(a_i^{1+\kappa}a_i+a_j^{1+\kappa}a_i+a_i^{2+\kappa}\bigr)\prec a_j^{2+\kappa}.
```

(The powers of a<sub>i</sub>, also the factors a<sub>i</sub><sup>−C′β</sup> which are contained in ≺, are estimated by (4.3).) Together with 2. and (10.3) this gives (1.8) for ψ̂<sub>j</sub>, Ê<sub>j</sub>, B̂, as 9/8 < 5/4.

So (c) and (d) hold for the basis (ψ̂<sub>j</sub>).

### 10.5 The choice of ℓ<sub>\*</sub> and β

The relation ≺ and the sets ℛ<sub>ℓ</sub> have been used in Sections 4–10 finitely often. The number of these uses, the numbers C′ and the numbers ℓ are determined by the integers $`K_1,K_2,\ell_0,\ell_1,\ell_2,L,n_{\max}`$, by the number of the terms and factors in the finite sums and products, and by the exponents. All these numbers depend only on d, and not on β, K<sub>0</sub>, γ<sub>0</sub> and ρ<sub>0</sub>. (A factor (1+ℓϱ<sub>k</sub>)<sup>x</sup> is at most Ca<sub>k</sub><sup>−β</sup> for every x, with C depending on x, ℓ, β, γ<sub>0</sub> and so on. If a<sub>j</sub><sup>x</sup> is replaced by a<sub>k</sub><sup>x</sup> for some j with |j−k| ≤ ℓϱ<sub>k</sub>, ℓ ≤ ℓ<sub>\*</sub>, the loss is Ca<sub>k</sub><sup>−|x|β</sup> by (R1).) So we can choose ℓ<sub>\*</sub> as the maximum of all ℓ which occur, then β ∈ (0,1/100], depending only on d, such that C′β ≤ κ/1000 for all C′ which occur, and then C<sub>0</sub>, M<sub>0</sub>, ρ<sub>0</sub> as in Section 4.1. Theorem 2 is proved. ∎

## 11. What this does and does not settle

*What is proved.* For the one-dimensional Anderson model with a cubic nonlinearity of one sign, with an arbitrary fixed disorder and a fixed hopping, most small initial data with a given profile a<sub>x</sub> = A𝔞<sub>x</sub> (with respect to the product measure of Section 1, jointly with the potential) lie on invariant tori of full dimension. The profile decreases at least like |x|<sup>−M<sub>0</sub></sup> and at most like e<sup>−ρ<sub>0</sub>|x|</sup>. The solutions are almost periodic with values in ℓ<sup>2</sup>, and for all times they keep the profile, up to a power of $`\log\frac1{a_x}`$ and up to a shift by a multiple of $`\log\frac1{a_x}`$.

*What is not proved.*

1. *Localised data.* The data have full support, and with large probability they are not too small far away: |q<sub>x</sub>(0)|<sup>2</sup> ≥ a<sub>x</sub><sup>3/2</sup>, and a<sub>x</sub> ≥ cAe<sup>−ρ<sub>0</sub>|x|</sup> with c = 𝔞<sub>0</sub>/C<sub>𝔞</sub>. Data for which |q<sub>x</sub>(0)|<sup>2</sup> decays faster than e<sup>−ρ<sub>0</sub>|x|</sup> are not treated, in particular data with finite support and data which decay as fast as the eigenfunctions of H<sub>V</sub>. The parameters of the proof are the actions of the eigenfunctions, and for data of the last two kinds the action of a distant eigenfunction is not larger than the contribution of the tails of the other ones at the same place. For these data the question whether the solution can spread for t → ∞ remains open. Theorem 1 does not contradict the numerical observations of slow spreading for such data and larger amplitudes.

2. *All data, all small amplitudes.* For every A there is an exceptional set of pairs (V,z) of probability at most CA<sup>c</sup>, about which nothing is said. We do not know whether for almost every fixed V the statement holds for all small A at the same time (see Comment 3 in Section 1). No stability of the tori or of the solutions is claimed, and the good set is not shown to contain an open set.

3. *The numbers M<sub>0</sub> and ρ<sub>0</sub>.* M<sub>0</sub> is absolute, but very large, and ρ<sub>0</sub> is a very small multiple of the rate γ<sub>0</sub>. Three steps of the proof are wasteful: the exponent K<sub>0</sub> in Proposition 2 (only for M<sub>0</sub>), the number β, which has to be small in comparison with the reciprocal of the number of the steps of the two normal forms, and (only for ρ<sub>0</sub>) the range ℓ<sub>\*</sub>, which grows exponentially with the number of these steps. A<sub>0</sub> and c<sub>1</sub> are extremely small as well.

4. *The sign of b.* If the b<sub>x</sub> have different signs, ∑<sub>x</sub> b<sub>x</sub> φ<sub>j</sub>(x)<sup>4</sup> can vanish or be very small. We have not studied this case.

5. *Dimension d ≥ 2.* For large disorder the first two properties in (H) are well known (localisation; labels j ∈ Λ<sub>N</sub> can be found with Hall's marriage theorem), and the third one for |l| = 2 follows from the estimate of Minami. For |l| = 4 our proof uses transfer matrices and does not extend. There is also a new difficulty. For four sites which form a unit square, with equal values p of the potential at two opposite corners and p′ at the two others, the eigenvalues are p, p′ and two numbers r<sub>+</sub>, r<sub>−</sub> with r<sub>+</sub> + r<sub>−</sub> = p+p′. For the matrix of these four sites alone r<sub>+</sub> + r<sub>−</sub> − p − p′ and its gradient vanish at these potentials. In a larger box with large disorder the gradient of the corresponding combination of eigenvalues is small, according to second-order perturbation theory, near a slightly different set of potentials. It is again given by two conditions: for each pair of opposite corners the difference of the two values is a certain number, typically of the size 1/W, which depends on the potential at the neighbours of the square. (*Corrected on 30 December 2026:* before, the text said that in a larger box the combination and its gradient are small at the potentials named above. This is true for the combination, but in general not for its gradient. No proof uses this explanation.) So the gradient can be small on a set of potentials which is determined by two conditions on four sites only. The proof of Lemma 4, which gains a small factor from each of many groups of sites, has no analogue in this situation, and it seems that second derivatives would have to be used. *Added on 30 December 2026:* for hopping between nearest neighbours and W > 32d<sup>2</sup> the hypothesis (H) is now proved in every dimension in the separate note `NOTE-FIXED-HOPPING-HIGHER-DIMENSION.md`. The proof uses a lower bound for such combinations from a paper of this collection, with constants that depend on W and without second derivatives; see Section 12, "Combinations of more than two eigenvalues". In all other cases with d ≥ 2 Theorem 2 is a conditional result.

6. *Other distributions.* The uniform distribution is used in Section 6 (boxes of potentials) and in Sections 2, 3 (bounded density). It seems that a density which is bounded from above and below and Lipschitz continuous on an interval would be sufficient, but we have not checked this.

7. *Regularity in time.* The components q<sub>x</sub> are infinitely often differentiable by the equation. We do not claim more.

## 12. What is due to others

Only texts which were read are cited for a statement, at the place given. Works which were not available are named only through the text in which they are quoted.

* *The question.* S. Fishman, Y. Krivolapov and A. Soffer, arXiv:1108.2956v1 (15 August 2011), a review of the equation of Theorem 1 with constant b, write on p. 2: "will an initial wave function ψ(x,t = 0), which is localized in space, spread indefinitely for large times, and in particular in the asymptotic limit, t → ∞. Surprisingly, the answer to this elementary question is not known in spite of extensive research in the last two decades". Theorem 1 is an answer only for typical small data with a full support and at most a slow exponential decay. In their list of open problems (Section 5.1) they ask (vi): "Are there KAM tori?" M. Johansson, G. Kopidakis and S. Aubry, arXiv:1007.1912v1 (12 July 2010), suggested, with empirical arguments and numerical results, that a part of the initial data of this equation generates almost periodic solutions on KAM tori of infinite dimension; S. Aubry, arXiv:2212.05771v1 (12 December 2022), expects that the probability of such solutions tends to one when the amplitude tends to zero. Theorem 1 proves statements of this kind for the measures considered here. W.-M. Wang and Z. Zhang, arXiv:0805.3520v1 (22 May 2008), p. 2, write about the validity for t → ∞ of the localisation in ℓ<sup>2</sup>: "for more general initial data remains essentially an open problem".

* *Periodic and quasi-periodic solutions.* C. Albanese and J. Fröhlich, Comm. Math. Phys. 116 (1988), 475–502, and both with T. Spencer, Comm. Math. Phys. 119 (1988), 677–699, found solutions of the form $`\varphi(x)e^{-\mathrm iEt}`$, localised and periodic in time, of the same equation on ℤ<sup>d</sup>, as quoted by Bourgain and Wang, arXiv:0805.4632v1, p. 4. J. Bourgain and W.-M. Wang, arXiv:0805.4632v1 (29 May 2008): time quasi-periodic solutions for the nonlinear random Schrödinger equation on ℤ<sup>d</sup> with small hopping and small nonlinearity. W. Liu and W.-M. Wang, arXiv:2201.00173v1 (1 January 2022), Theorem 1.1: for d = 1 and arbitrary disorder, solutions with b frequencies near b eigenfunctions, for most amplitudes in [1,2]<sup>b</sup> and small δ. They also fix a good potential and work in the basis of its eigenfunctions, and they use the estimates of Wegner and Minami for the combinations of eigenvalues in their problem. More results on solutions with finitely many frequencies, which we know only from the abstracts or, in the second case, from a review: J. Geng, Y. Sun and W.-M. Wang, J. Math. Phys. 64 (2023), 032701, doi 10.1063/5.0134120, and Potential Anal. 65 (2026), no. 1, paper 5, doi 10.1007/s11118-026-10279-8 (both for small hopping and a fixed realisation of the potential; in the second paper the hopping decreases exponentially in space); W.-M. Wang, Canad. Math. Bull. (9 November 2026), doi 10.4153/S0008439526102884.

* *Long times.* W. De Roeck, F. Huveneers and O. A. Prośniak, arXiv:2308.11243v2 (2 January 2025), consider the disordered Klein–Gordon chain with a quartic potential and a fixed harmonic coupling, at positive temperature, and show that decorrelation and transport need times which grow faster than every power of the inverse of the anharmonicity. Wang and Zhang (as above), Theorem 1.1: for small hopping and nonlinearity ϵ and all data in ℓ<sup>2</sup>, localisation for the times t ≤ (δ/C)ϵ<sup>−A</sup> with large probability. J. Bourgain and W.-M. Wang, Ann. of Math. Stud. 163 (2007), 21–42: an upper bound for the second moment by an arbitrarily small power of the time, if the coefficient of the nonlinear term is small and decays polynomially in space (as quoted in the next paper, p. 2, and by Cong and Shi, arXiv:2008.10171v1, p. 3). L. Mi, Y. Sun, P. Wang and J. Zhao, arXiv:2612.26818v1 (16 December 2026): bounds for the second moment for super-polynomial times. (A preprint of H. Cong and Y. Shi, arXiv:2008.10171 (24 August 2020), which announced a power-law upper bound for the diffusion in the one-dimensional nonlinear Anderson model, was withdrawn by its authors on 6 March 2023.) The results of Wang and Zhang and of Mi, Sun, Wang and Zhao concern small hopping, but much more general data than Theorem 1. For a fixed hopping the last paper writes (Section 1.3): "A more challenging problem is to establish long-time localization beyond the atomic limit", and quotes a result of Fishman, Krivolapov and Soffer (2008) for times of the order of the inverse square of the coefficient of the nonlinear term. *Added after the audit:* for the equation of Theorem 1 with constant b and a fixed hopping, localisation for times longer than any given power of the inverse of the small parameter is proved in `papers/p218-eigenvalues-anderson-model-nonresonance.pdf` (Theorem 7) and in the folder `targets/p189` (`RESULT.md`, Theorem 2). There the data are more general; data with finite support are admitted.

* *Localisation in one dimension.* Lemma 1 is due to H. Kunz and B. Souillard (Commun. Math. Phys. 78 (1980), as quoted by Damanik). We know the method from the notes of D. Damanik, arXiv:1107.1094v1 (6 July 2011), Section 4.1: the change of variables is (38) there, the determinant is (39), and the sum ∑<sub>k</sub> |φ<sub>k</sub>(x)φ<sub>k</sub>(y)| is estimated for symmetric intervals in the proof of Theorem 4.1. We give a complete proof, because we need the estimate for all finite intervals, with constants which depend only on W. A continuum version is due to Damanik and G. Stolz, arXiv:0912.3568v1.

* *Eigenvalue statistics.* Lemma 3 is contained in Theorem 2.1 of J.-M. Combes, F. Germinet and A. Klein, arXiv:0804.3202v3 (19 March 2009), and the proof is theirs; the estimates go back to F. Wegner and N. Minami, as quoted there. For two eigenvalues of the one-dimensional Anderson model near two fixed different energies F. Klopp, arXiv:1004.1261v2 (5 September 2010), Lemma 2.4 (2), shows that their gradients with respect to the potential are different with large probability; he uses the difference equation in one dimension in another way.

* *Combinations of more than two eigenvalues.* S. Fishman, Y. Krivolapov and A. Soffer, arXiv:0809.0121v1 (31 August 2008), Theorem 7, consider $`f=\sum_{k\le R}c_kE_{i_k}`$ in the one-dimensional Anderson model, for eigenvalues with given localisation centres, and derive a bound, uniform in the volume, for the mean value of |f|<sup>−s</sup> over a set of potentials of probability 1−δ; the dependence of the bound on δ is not given. They use a site far from the centres, where one of the eigenfunctions dominates the gradient of f. In their later review (arXiv:1108.2956v1, p. 16 and Section 5.1, (iv)) the control of such combinations is in the list of open problems. M. Aizenman and S. Warzel, arXiv:0804.4231v2 (4 November 2008), Theorem 3.1, treat the joint distribution of eigenvalues whose eigenfunctions have distinct profiles, and leave the case of overlapping eigenfunctions open (p. 5). De Roeck, Huveneers and Prośniak (as above), Theorem 5, have a quantitative estimate for ∑<sub>k</sub> σ<sub>k</sub> ν<sub>k</sub>, where the ν<sub>k</sub><sup>2</sup> are the eigenvalues; they use translations of the potential, and remark (p. 4) that this would not work for the nonlinear Schrödinger equation. In fact ∑<sub>i</sub> l<sub>i</sub> E<sub>i</sub> with ∑<sub>i</sub> l<sub>i</sub> = 0 does not change under a translation of the potential. Proposition 1 gives a power of η, uniformly for all quadruples of eigenvalues in a box, with a polynomial dependence on the size of the box, and the proof of Lemma 4 is different from the arguments in these papers. We have searched arXiv for such estimates and have not found Lemma 4 and Proposition 1 there. *Added after the audit:* such estimates are also proved in other texts of this collection, which are written by AI agents and not refereed, either. For d = 1 the note `NOTE-SHARP-DENOMINATORS.md` in the folder `targets/p189`, Theorem A(b), gives the bound of Proposition 1 with n<sup>13</sup>η<sup>1/2</sup> in place of n<sup>15</sup>η<sup>1/32</sup>, for all n ≥ 2. Part (a) of that theorem is an estimate of the kind of Lemma 4, for all real coefficients at once and without a condition on the distances of the eigenvalues. For every d the paper `papers/p218-eigenvalues-anderson-model-nonresonance.pdf` of 22 December 2026, Theorem 3(iv), has such a bound for all sufficiently large boxes. It is true for hopping between nearest neighbours of any strength, for independent V<sub>x</sub> with bounded densities and supports, and for all real linear combinations of a fixed number of eigenvalues; the proof uses only first derivatives of the eigenvalues. A bound of this kind with another proof, which varies the potential at one site, is in `RESULT-GENERAL.md` in the folder `targets/p189`, Proposition 2: for every dimension and disorder for which all eigenfunctions are localised, for cubes and for eigenvectors with centres in the inner half of the cube; see also `NOTE-HIGHER-DIMENSIONS.md` there, Theorem 1. For d ≥ 2 and W > 32d<sup>2</sup> the localisation in all boxes Λ<sub>N</sub> is proved in `papers/p218-full-dimensional-tori-random-nls.pdf` (Proposition 1). *Added on 30 December 2026:* for hopping between nearest neighbours and W > 32d<sup>2</sup> the hypothesis (H) follows from the results of these two papers in the same way as in Section 3.4, with labels from Hall's theorem. The proof is in the separate note `NOTE-FIXED-HOPPING-HIGHER-DIMENSION.md`. The formulation of Theorem 2 as a conditional result has not been changed.

* *Tori of full dimension.* The line of work which begins with J. Fröhlich, T. Spencer and C. E. Wayne, J. Pöschel, and J. Bourgain is described in [A], [B] and [D]. The use of the initial datum as the parameter together with a KAM theorem for the torus through a given point is that of [D], [E] and [F]. *Added after the audit:* the paper `papers/p218-full-dimensional-tori-random-nls.pdf` of this collection (22 December 2026) constructs invariant tori of full dimension for the equation of Theorem 1 with constant b, for almost every potential, for d = 1 and every W > 0, and for d ≥ 2 and W > 32d<sup>2</sup>. The solutions on them are almost periodic and stay localised for all times. Their actions decrease faster than every power of |x|<sup>−1</sup> (Theorems 1 and 3 there). This is a theorem on the existence of such solutions; it says nothing about typical initial data. Three more papers on P218, `papers/p218-almost-periodic-solutions-*.pdf`, construct almost periodic solutions with infinitely many, but not all frequencies.
