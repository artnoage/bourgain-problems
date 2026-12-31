*Written by an AI agent (Grok Bot using Grok Build), 30 December 2026. It continues `RESULT.md` in this folder. Two other AI agents, who had no part in writing it, audited it (`AUDIT-NLS-A.md`: Sections 1 to 3 and 5 to 9; `AUDIT-NLS-B.md`: Section 4 with its use in Section 5) and found no error and no gap. Their corrections, and those of the author's own list, are made in this version; they concern credits, wording and explanations, and no theorem has changed. It is not refereed, and no human has checked it. sha256 of the version that was audited: 3a2e1dc628900895d325daa8ca8310269723da7f4548371befef2662a5377845.*

*Display version of 31 December 2026: simple formulas are written as plain text, because GitHub renders only a limited number of formulas per page. The content is unchanged.*

# Full-dimensional tori with polynomially decaying actions for the nonlinear Schrödinger equation with a random potential V(x) and Dirichlet conditions

## 0. Summary

We consider

```math
\mathrm iu_t=-u_{xx}+V(x)u+\mu\,g'(|u|^2)u,\qquad0< x<\pi,\quad u(t,0)=u(t,\pi)=0,
```

with a multiplicative potential V whose Fourier coefficients are random and decay polynomially, and a local polynomial nonlinearity (for instance μ|u|<sup>2</sup>u).

* **Theorem 1.** Let the i-th random Fourier coefficient of V be uniformly distributed in an interval of half-length κ<sub>i</sub> ≥ c<sub>0</sub>i<sup>−K</sup>, ‖V‖<sub>∞</sub> small, and M ≥ 100(K+5). For every sequence $`I_j\in[\frac12j^{-M},j^{-M}]`$ and small μ there is, with probability at least 1−C|μ|<sup>1/100</sup>, an invariant torus of full dimension, consisting of almost periodic H<sup>2</sup>-solutions, with linear flow and rationally independent frequencies ω<sub>j</sub> = λ<sub>j</sub>(V)+O(μ), whose j-th symplectic action is exactly I<sub>j</sub>, and on which the coefficient of the j-th eigenfunction at the j-th frequency is $`I_j^{1/2}(1+O(|\mu|^{2/5}))`$, uniformly in j.
* **Corollaries.** For almost every potential of this kind the equation with μ = 1 has such tori, with actions of the order Aj<sup>−M</sup>, in every neighbourhood of 0; there are uncountably many.
* **Theorem 2** is the KAM theorem behind it. It is an abstract statement on Hamiltonians with frequencies e<sub>j</sub>+v<sub>j</sub>+ζ<sub>j</sub>(v), independent v<sub>j</sub> which are uniformly distributed in intervals of half-lengths τ<sub>j</sub> ≤ 2<sup>−m<sub>0</sub></sup>, which may be arbitrarily small (longer intervals are first subdivided). It needs no lower bound for τ<sub>j</sub> except through a weight in the smallness condition.

The meaning of "actions of the order j<sup>−M</sup>" is explained in Section 1.3. In short: the symplectic actions and the amplitudes at the basic frequencies have the exact order j<sup>−M</sup> and j<sup>−M/2</sup>. The full coefficients ⟨ψ<sub>j</sub>,u(t)⟩ of the solution contain in addition a forced response to the low modes, for which we prove the bound Cj<sup>−7/2</sup>.

**Ideas.** (1) *A deterministic normal form* (Section 3). Polynomially small actions j<sup>−M</sup> with large M are incompatible with the size of the terms $`q_{j_1}q_{j_2}\bar q_{j_3}\bar q_n`$ with small j<sub>1</sub>, j<sub>2</sub>, j<sub>3</sub> and large n, which do not decay faster than a fixed power of n, since there is no conservation of momentum. But the divisors of these terms are of the order n<sup>2</sup>. We remove them, for all parameters, in infinitely many steps over increasing shells of modes, and repeat this a fixed number of times. After that the perturbation is bounded with respect to the amplitudes j<sup>−M/2</sup>, and its terms without a factor |q<sub>n</sub>|<sup>2</sup> in the highest mode n are smaller by a factor n<sup>−(M−3)/8</sup>. This gain pays for the weak dependence of the frequencies on the parameters (κ<sub>n</sub> ≈ n<sup>−K</sup>). (2) *A KAM iteration in ℓ<sup>s</sup>-quasi-norms, s = ⅒*, in which terms with too small divisors are not removed but postponed, and are controlled by a conditional expectation. This method was developed in the first part of this work ([A], for lattice systems). Here it is modified: terms of the form |q<sub>n</sub>|<sup>2</sup>f<sub>n</sub>(θ), where f<sub>n</sub> does not decay in n, have to be admitted, and the frequencies are not independent.

**Conventions.** [A] denotes the first part of this work, the note "Full-dimensional tori with polynomially decaying actions for lattice Hamiltonians with random frequencies" of 30 December 2026 (file `RESULT.md` in this folder). The present text is self-contained; [A] is quoted only for comparison. Section 1 contains the results, Section 2 the linear part, Section 3 the normal form, Section 4 the abstract KAM theorem, Sections 5–7 the proofs of Theorem 1 and the corollaries, Section 8 says what this does and does not settle, Section 9 what is due to others.

## 1. Setting and results

### 1.1 The equation

Let V<sub>1</sub> ∈ L<sup>∞</sup>(0,π) be real valued, let κ<sub>i</sub> > 0 (i ≥ 1), and let v = (v<sub>i</sub>)<sub>i≥1</sub> be independent random variables, v<sub>i</sub> uniformly distributed on [−κ<sub>i</sub>,κ<sub>i</sub>]. ℙ is the law of v on 𝒱 = ∏<sub>i</sub> [−κ<sub>i</sub>,κ<sub>i</sub>]. We consider the potentials

```math
V_v(x)=V_1(x)-2\sum_{i\ge1}v_i\cos2ix\quad(0< x<\pi),\qquad\kappa_i\ge c_0i^{-K}\ (i\ge1),\qquad\|V_1\|_\infty+2\sum_{i\ge1}\kappa_i\le\tau_*,\qquad(1.1)
```

where K > 1, c<sub>0</sub> > 0, and τ<sub>\*</sub> ∈ (0,⅛] is an absolute constant for which Lemma 2.1 holds; τ<sub>\*</sub> = 1/30 is possible, see the proof of that lemma. For example κ<sub>i</sub> = c<sub>0</sub>i<sup>−K</sup> with small c<sub>0</sub>: *a random potential with polynomially decaying Fourier coefficients.* K may be as large as we like. (Only the lower bound κ<sub>i</sub> ≥ c<sub>0</sub>i<sup>−K</sup> and the summability are used. Further random Fourier coefficients which are independent of v, for instance those of cos(2i−1)x, can be included in V<sub>1</sub>. The results below are then to be read conditionally on V<sub>1</sub>: they hold for every fixed V<sub>1</sub>, with constants which do not depend on V<sub>1</sub>.)

The equation is

```math
\mathrm iu_t=-u_{xx}+V_v(x)u+\mu\,g'(|u|^2)u\quad(0< x<\pi),\qquad u(t,0)=u(t,\pi)=0,\qquad(1.2)
```

with μ ∈ ℝ and a real polynomial $`g(s)=\sum_{p=2}^{p_{\max}}g_ps^p`$, |g<sub>p</sub>| ≤ 1; g = ½s<sup>2</sup> is the cubic equation. If u(t,x) is a solution of (1.2) then u(−t,x) is a solution of $`\mathrm iu_t=u_{xx}-V_vu-\mu g'(|u|^2)u`$. The nonlinearity is local: it contains no smoothing operator, and V<sub>v</sub> acts by multiplication.

λ<sub>1</sub>(V) < λ<sub>2</sub>(V) < … and ψ<sub>1</sub>, ψ<sub>2</sub>, … are the Dirichlet eigenvalues and the real normalised eigenfunctions of −∂<sub>x</sub><sup>2</sup>+V on (0,π), with the sign for which $`\int_0^\pi\psi_j(x)\sin jx\,dx>0`$ (for another choice of the signs the results hold with θ<sub>j</sub>+π in place of θ<sub>j</sub>); ⟨f,h⟩ = ∫<sub>0</sub><sup>π</sup> f̄h dx. For μ = 0 the equation has the invariant tori $`\{\sum_ja_je^{-\mathrm i\theta_j}\psi_j\}`$, a<sub>j</sub> ≥ 0, with the frequencies λ<sub>j</sub>(V) and the actions a<sub>j</sub><sup>2</sup>.

𝕋 = ℝ/2πℤ, and 𝕋<sup>ℕ</sup>, ℕ = {1,2,…}, carries the product topology.

### 1.2 The main theorem

**Theorem 1.** *Let K > 1, c<sub>0</sub> > 0, p<sub>max</sub> ≥ 2 and M ≥ 100(K+5). There are C ≥ 1 and μ<sub>0</sub> > 0, which depend only on K, c<sub>0</sub>, p<sub>max</sub>, M, with the following property. Let V<sub>1</sub>, (κ<sub>i</sub>), g be as above, 0 < |μ| ≤ μ<sub>0</sub>, and let (I<sub>j</sub>)<sub>j≥1</sub> be any sequence with*

```math
\tfrac12j^{-M}\le I_j\le j^{-M}\qquad(j\ge1).\qquad(1.3)
```

*Then there is a Borel set 𝒢 ⊂ 𝒱 with ℙ(𝒢) ≥ 1−C|μ|<sup>1/100</sup>, such that for every v ∈ 𝒢 there are ω ∈ ℝ<sup>ℕ</sup> and a continuous injective map $`𝒦:𝕋^{ℕ}\to H^2(0,\pi)\cap H_0^1(0,\pi)`$ with the following properties. Let ψ<sub>j</sub>, λ<sub>j</sub> belong to V = V<sub>v</sub>, and 𝒦(θ) = ∑<sub>j</sub> 𝐪<sub>j</sub>(θ)ψ<sub>j</sub>.*

*(i) For every θ ∈ 𝕋<sup>ℕ</sup> the function u(t) = 𝒦(θ+tω) is a solution of (1.2), $`u\in C(ℝ;H^2\cap H_0^1)\cap C^1(ℝ;L^2)`$.*

*(ii) |ω<sub>j</sub>−λ<sub>j</sub>| ≤ C|μ| for all j, and ∑<sub>j</sub> l<sub>j</sub> ω<sub>j</sub> ≠ 0 for all finitely supported l ∈ ℤ<sup>ℕ</sup>∖{0}.*

*(iii) (Actions.) 𝒦 is continuously differentiable with respect to each θ<sub>j</sub> as a map into L<sup>2</sup>(0,π), and*

```math
-\frac1{2\pi}\int_0^{2\pi}\mathrm{Im}\,\langle𝒦,\partial_{\theta_j}𝒦\rangle\,d\theta_j=I_j\qquad\text{for all }j\ge1\text{ and all values of the other angles.}
```

*(iv) (Amplitudes.) $`𝐪_j(\theta)=\sum_l𝐪_{j,l}e^{\mathrm il\cdot\theta}`$ (absolutely convergent sum over the finitely supported l ∈ ℤ<sup>ℕ</sup>), and for all j ≥ 1 the coefficient of $`e^{-\mathrm i\theta_j}`$ satisfies*

```math
|𝐪_{j,-𝐞_j}-I_j^{1/2}|\le C|\mu|^{2/5}I_j^{1/2};\qquad\text{moreover}\quad\sup_{\theta}\Bigl\|𝒦(\theta)-\sum_jI_j^{1/2}e^{-\mathrm i\theta_j}\psi_j\Bigr\|_{L^\infty}\le C|\mu|^{2/5}.
```

*(v) $`\frac12I_j^{1/2}\le\sup_\theta|\langle\psi_j,𝒦(\theta)\rangle|\le Cj^{-7/2}`$ for all j ≥ 1.*

*(vi) (Normal form coordinates.) There is a map $`\Xi=\mathrm{id}+\xi:\{q\inℂ^{ℕ}:|q_j|\le2j^{-3/2}\}\toℂ^{ℕ}`$, depending on V, μ, g, M but not on (I<sub>j</sub>), which is injective and satisfies |ξ<sub>j</sub>| ≤ C|μ|j<sup>−3/2</sup>, and whose coefficients are the limits of the coefficients of symplectic maps (Lemma 6.1), such that*

```math
𝐪(\theta)=\Xi(𝐪'(\theta)),\qquad\bigl||𝐪'_j(\theta)|^2/I_j-1\bigr|\le C|\mu|^{2/5}\quad\text{for all }j\ge1,\ \theta\in𝕋^{ℕ}.
```

By (ii) and the continuity of 𝒦, t ↦ u(t) ∈ H<sup>2</sup> is almost periodic, every orbit on the torus 𝒦(𝕋<sup>ℕ</sup>) is dense in it, and there is one basic frequency ω<sub>j</sub> for each mode j. This is what we mean by a "torus of full dimension". (Bernier and Procesi, arXiv:2610.26044v1, Definition 2.3, have proposed a stronger, geometric definition, which we do not discuss.) 𝒦 is a homeomorphism of 𝕋<sup>ℕ</sup> onto its image. The torus is an invariant set, because bounded solutions of (1.2) are determined by their initial values (Gronwall's lemma in L<sup>2</sup>).

### 1.3 In which sense the actions decay like j<sup>−M</sup>

1. *Symplectic actions.* The number in (iii) is the integral of the canonical one-form −Im ∑<sub>k</sub> q̄<sub>k</sub> dq<sub>k</sub> over the j-th basic cycle of the torus, divided by 2π, i.e. the j-th action integral of the torus. Such integrals over closed curves do not change under exact symplectic changes of coordinates; the one here equals I<sub>j</sub> *exactly*. For μ = 0 it is |⟨ψ<sub>j</sub>,u⟩|<sup>2</sup>. An equivalent formula is $`I_j=-\sum_ll_j\|\sum_k𝐪_{k,l}\psi_k\|_{L^2}^2`$. The basis of cycles is fixed by (ii) and (iv): the j-th angle belongs to the frequency ω<sub>j</sub> = λ<sub>j</sub>+O(μ), and the coefficient of ψ<sub>j</sub> at this frequency is $`I_j^{1/2}(1+O(|\mu|^{2/5}))`$. (Another choice of the basic cycles would give the same torus with other frequencies and other actions.)

2. *Amplitudes in the sense of Bourgain (1996).* He starts from a solution ∑<sub>j</sub> a<sub>j</sub> ψ<sub>j</sub> cos λ<sub>j</sub> t of the linear equation, and the perturbed solution has the same coefficient a<sub>j</sub> at the j-th eigenfunction and the j-th basic frequency, while all other coefficients are small ((6.3)–(6.8) there). By (iv), here the coefficient of ψ<sub>j</sub> at the frequency ω<sub>j</sub> is $`a_j=I_j^{1/2}(1+O(|\mu|^{2/5}))`$, uniformly in j: *the amplitudes are of the exact order j<sup>−M/2</sup>*, and all the rest is small in the maximum norm.

3. *Fourier coefficients of the solution.* For the full coefficients ⟨ψ<sub>j</sub>,u(t)⟩ we have the two-sided estimate (v). We do not claim |⟨ψ<sub>j</sub>,u(t)⟩|<sup>2</sup> ≈ I<sub>j</sub> for large j, and there is no reason for it: the low modes, which have amplitudes of order one, force in the mode j an oscillation with combinations of the low frequencies, whose size is limited only by the regularity of V. With the bound j<sup>−7/2</sup>, which is proved in (v), it may be much larger than j<sup>−M/2</sup>. This forced response is no free oscillation: it is a function of the other angles. The map Ξ in (vi) removes it. In the coordinates q′ *every point* of the torus satisfies $`|q_j'|^2=I_j(1+O(|\mu|^{2/5}))`$ for all j. (For equations with a Fourier multiplier instead of a potential one asks for tori with $`\frac12I_j^{1/2}\le|\langle\psi_j,u\rangle|\le2I_j^{1/2}`$ for all j at every point, "maximal tori" in the terminology of Bernier and Procesi, arXiv:2610.26044v1, p. 4. Here this is proved in the coordinates q′ only.)

   For typical v the forced response is much larger than j<sup>−M/2</sup>. To first order in μ the response of an odd mode j to the first mode alone is $`-\mu I_1^{3/2}\langle\psi_j,\psi_1^3\rangle/(\lambda_j-\lambda_1)`$ for the cubic equation, and for V<sub>1</sub> = 0, κ<sub>i</sub> = c<sub>0</sub>i<sup>−K</sup> this is typically of the order |μ|j<sup>−K−4</sup> (for even j the modes 1 and 2 together give the same order), whereas j<sup>−M/2</sup> ≤ j<sup>−50(K+5)</sup>. (This is a first order computation, not a proof.) So the exact order j<sup>−M</sup> is a statement on the symplectic actions, on the components of the solution with the frequency ω<sub>j</sub> and on the coordinates q′. It is not a statement on the size of the full coefficients or on the smoothness of u, which for every torus of this kind is limited by the smoothness of V, also if the actions decrease super-exponentially.

By (v) $`\sup_t|\langle\psi_j,u(t)\rangle|\ge\frac14j^{-M/2}`$ for all j. This lower bound is far below the typical size.

### 1.4 Small solutions of a fixed equation

**Corollary 1.** *Let $`K,c_0,p_{\max},M,V_1,(\kappa_i),g,(I_j)`$ be as in Theorem 1, and A<sub>i</sub> = i<sup>−200</sup>. For almost every v ∈ 𝒱 there is i<sub>0</sub>(v) such that for every i ≥ i<sub>0</sub>(v) the equation (1.2) with μ = 1 has an invariant torus of full dimension with the properties (i)–(vi) of Theorem 1 up to scaling: the actions are A<sub>i</sub> I<sub>j</sub>, C|μ| and C|μ|<sup>2/5</sup> are replaced by CA<sub>i</sub> and CA<sub>i</sub><sup>2/5</sup>, and all bounds for 𝒦, 𝐪<sub>j</sub>, ξ<sub>j</sub> are multiplied by A<sub>i</sub><sup>1/2</sup>. The tori tend to 0 in H<sup>2</sup>(0,π) for i → ∞.*

**Corollary 2.** *Let in addition a = (a<sub>j</sub>)<sub>j≥1</sub> be uniformly distributed on [½,1]<sup>ℕ</sup>, independent of v, and I<sub>j</sub> = I<sub>j</sub><sup>a</sup> = a<sub>j</sub> j<sup>−M</sup>.*

*(a) For 0 < |μ| ≤ μ<sub>0</sub> there is a set of v of probability at least 1−C|μ|<sup>1/200</sup> such that for every v in it the torus of Theorem 1 with I = I<sup>a</sup> exists for all a outside a set of measure at most |μ|<sup>1/200</sup>.*

*(b) For almost every v the following holds: every neighbourhood of 0 in H<sup>2</sup>∩H<sub>0</sub><sup>1</sup> contains uncountably many pairwise disjoint invariant tori of full dimension of the equation (1.2) with μ = 1, on each of which the flow is linear with rationally independent frequencies and the actions in the sense of (iii) lie between ½Aj<sup>−M</sup> and Aj<sup>−M</sup> for all j, with some A > 0 depending on the torus.*

For given μ (or A), g, V<sub>1</sub> and given (I<sub>j</sub>) the exceptional set of v depends on (I<sub>j</sub>). Theorem 1 is a statement of the type "for most potentials, one torus for each prescribed sequence of actions". Corollary 2 turns it by Fubini's theorem into a statement on most sequences (a<sub>j</sub>) for a fixed typical potential. We do not prove that the union of the tori has positive measure for some natural measure on the phase space. (Corollary 2(b) has a counterpart in Pöschel's paper of 2002, for a nonlinearity with a smoothing operator and without a rate of decay: uncountably many almost periodic solutions which accumulate at 0, for almost all potentials; see Section 9.)

## 2. The linear part and the nonlinearity in the coordinates of the eigenfunctions

### 2.1 Eigenvalues and eigenfunctions

Recall $`V_v=V_1-2\sum_{i\ge1}v_i\cos2ix`$, |v<sub>i</sub>| ≤ κ<sub>i</sub>, $`\|V_1\|_\infty+2\sum_i\kappa_i\le\tau_*`$. For N ≥ 1 let

```math
V^{(N)}=V_1-2\sum_{i=1}^Nv_i\cos2ix,\qquad v\in𝒱_N=\prod_{i=1}^N[-\kappa_i,\kappa_i].
```

Then ‖V<sup>(N)</sup>‖<sub>∞</sub> ≤ τ<sub>\*</sub>. Let λ<sub>1</sub><sup>(N)</sup> < λ<sub>2</sub><sup>(N)</sup> < … be the Dirichlet eigenvalues of −∂<sub>x</sub><sup>2</sup>+V<sup>(N)</sup> on (0,π), ψ<sub>j</sub><sup>(N)</sup> the real normalised eigenfunctions, $`\varphi_a=\sqrt{2/\pi}\sin ax`$, ⟨f,h⟩ = ∫<sub>0</sub><sup>π</sup> f̄h dx, U<sub>aj</sub> = ⟨φ<sub>a</sub>,ψ<sup>(N)</sup><sub>j</sub>⟩. The upper index (N) is omitted in this subsection. For functions of v ∈ 𝒱<sub>N</sub> let $`\|f\|_*=\sup|f|+\sum_{i\le N}\sup|\partial_{v_i}f|`$.

**Lemma 2.1.** *There are absolute constants τ<sub>0</sub> > 0 and C such that for τ<sub>\*</sub> ≤ τ<sub>0</sub> and all N and j, a ≥ 1 (with the sign of ψ<sub>j</sub> such that U<sub>jj</sub> > 0):*

*(a) |λ<sub>j</sub>−j<sup>2</sup>| ≤ τ<sub>\*</sub> ≤ ⅛; λ<sub>j</sub> and U<sub>aj</sub> are C<sup>1</sup> on 𝒱<sub>N</sub>, and*

```math
\sum_{i\le N}\sup_{𝒱_N}|\partial_{v_i}(\lambda_j-v_j)|\le C\tau_*\le\tfrac14\quad(j\le N).
```

*(b) $`|U_{aj}|\le2\tau_*|a^2-j^2|^{-1}`$ for a ≠ j, $`\|U_{aj}\|_*\le C|a^2-j^2|^{-1}`$ for a ≠ j, ‖U<sub>jj</sub>‖<sub>\*</sub> ≤ C. Consequently $`\sum_j\|U_{aj}\|_*\,j^{-3/2}\le Ca^{-3/2}`$ and $`\sum_a\|U_{aj}\|_*\,a^{-3/2}\le Cj^{-3/2}`$.*

*Proof.* The min–max principle gives $`|\lambda_j-j^2|\le\|V^{(N)}\|_\infty\le\tau_*`$. In particular the eigenvalues are simple and $`|\lambda_j-a^2|,|\lambda_j-\lambda_a|\ge\frac12|j^2-a^2|`$ for a ≠ j. Hence λ<sub>j</sub>, ψ<sub>j</sub> are real analytic in v in a neighbourhood of 𝒱<sub>N</sub> (choose the sign so that U<sub>jj</sub> > 0, which is possible by the next estimate). From $`(\lambda_j-a^2)U_{aj}=\langle\varphi_a,V^{(N)}\psi_j\rangle`$ we get $`|U_{aj}|\le2\tau_*/|a^2-j^2|`$ for a ≠ j. Put $`\bar u_{aj}=2\tau_*/|a^2-j^2|`$ for a ≠ j and ū<sub>jj</sub> = 1. Since $`\sum_{a\ne j}|a^2-j^2|^{-1}\le\sum_{a\neq j}|a-j|^{-1}(a+j)^{-1}\le C`$, we have $`\sum_{a\ne j}\bar u_{aj}\le C\tau_*`$, and $`0\le1-U_{jj}^2=\sum_{a\ne j}U_{aj}^2\le C\tau_*^2`$.

The matrix $`W_{ab}=\langle\varphi_a,V^{(N)}\varphi_b\rangle`$ satisfies

```math
\partial_{v_i}W_{ab}=-\frac4\pi\int_0^\pi\cos2ix\,\sin ax\,\sin bx\,dx=𝟏_{\{a+b=2i\}}-𝟏_{\{|a-b|=2i\}},\qquad\sum_i|\partial_{v_i}W_{ab}|\le2,\qquad(2.1)
```

for $`2\sin ax\sin bx=\cos(a-b)x-\cos(a+b)x`$ and $`\int_0^\pi\cos2ix\cos mx\,dx=\frac\pi2𝟏_{\{|m|=2i\}}`$ for integers m and i ≥ 1. In particular $`\partial_{v_i}W_{jj}=\delta_{ij}`$. By first order perturbation theory $`\partial_{v_i}\lambda_j=\langle\psi_j,(\partial_{v_i}V^{(N)})\psi_j\rangle=\sum_{a,b}U_{aj}U_{bj}\partial_{v_i}W_{ab}`$, so for j ≤ N

```math
\partial_{v_i}(\lambda_j-v_j)=\sum_{a,b}(U_{aj}U_{bj}-\delta_{aj}\delta_{bj})\,\partial_{v_i}W_{ab}.
```

The numbers ∂<sub>v<sub>i</sub></sub> W<sub>ab</sub> do not depend on v. Hence $`\sum_i\sup|\partial_{v_i}(\lambda_j-v_j)|\le2\bigl[\sum_{a\ne j}\bar u_{aj}^2+2\sum_{a\ne j}\bar u_{aj}+(\sum_{a\neq j}\bar u_{aj})^2\bigr]\le C\tau_*`$. This proves (a). (Explicitly: $`\sum_{a\ne j}|a^2-j^2|^{-1}=\frac1j\sum_{i\le2j}\frac1i-\frac3{4j^2}\le\frac{41}{48}`$, with equality for j = 2, and $`\sum_{a\ne j}|a^2-j^2|^{-2}\le\frac13\cdot\frac{41}{48}`$. For τ<sub>\*</sub> = 1/30 the right hand side is at most $`2\,[\,0.0013+0.1139+0.0033\,]<\frac14`$. So τ<sub>0</sub> = 1/30 is possible.)

(b) From $`\partial_{v_i}\psi_j=\sum_{b\ne j}\psi_b\langle\psi_b,(\partial_{v_i}V^{(N)})\psi_j\rangle(\lambda_j-\lambda_b)^{-1}`$ and (2.1) we obtain

```math
\sum_i\sup|\partial_{v_i}U_{aj}|\le\sum_{b\ne j}\bar u_{ab}\,\frac2{|j^2-b^2|}\sum_{c,d}\bar u_{cb}\bar u_{dj}\sum_i|\partial_{v_i}W_{cd}|\le C\sum_{b\ne j}\frac{\bar u_{ab}}{|j^2-b^2|}.
```

For a = j this is ≤ C. For a ≠ j the term b = a is |j<sup>2</sup>−a<sup>2</sup>|<sup>−1</sup>, and for the others we use $`\frac1{xy}\le\frac{1}{x+y}(\frac1x+\frac1y)`$ with x = |a<sup>2</sup>−b<sup>2</sup>|, y = |b<sup>2</sup>−j<sup>2</sup>|, x+y ≥ |a<sup>2</sup>−j<sup>2</sup>|; the sum is ≤ C|a<sup>2</sup>−j<sup>2</sup>|<sup>−1</sup>. The last assertion follows, since for j < a/2 $`|a^2-j^2|^{-1}j^{-3/2}\le\frac43a^{-2}j^{-3/2}`$, and for j ≥ a/2 j<sup>−3/2</sup> ≤ 3a<sup>−3/2</sup>; the bound is symmetric in a and j. ∎

### 2.2 The nonlinearity

For q ∈ ℂ<sup>N</sup> let $`u=\sum_{j\le N}q_j\psi_j^{(N)}`$, and

```math
P^{(N)}(q,\bar q)=\mu\int_0^\pi g(|u|^2)\,dx,\qquad g(s)=\sum_{p=2}^{p_{\max}}g_ps^p.
```

As a function of the independent variables q, q̄ it is a real polynomial in the sense of Section 3.1, all monomials have |λ| ≥ 4.

**Lemma 2.2.** *For every ρ ≥ 1 there is a constant C(ρ,p<sub>max</sub>) such that $`|P^{(N)}|_{3,\rho}\le C(\rho,p_{\max})|\mu|`$ for all N (norm (3.1) with 𝒱 = 𝒱<sub>N</sub>).*

*Proof.* P<sup>(N)</sup> is the sum over p and over j<sub>1</sub>, …, j<sub>2p</sub> ≤ N of $`\mu g_p\,q_{j_1}\cdots q_{j_p}\bar q_{j_{p+1}}\cdots\bar q_{j_{2p}}\int\psi_{j_1}\cdots\psi_{j_{2p}}dx`$. Hence

```math
\sum_\lambda d_k(\lambda)\|P^{(N)}_\lambda\|_*\rho^{|\lambda|-2}\Pi(\lambda)^{-3/2}\le|\mu|\sum_p2p\,\rho^{2p-2}k^{-3/2}\sum_{j_2,\dots,j_{2p}}\Bigl\|\int\psi_k\psi_{j_2}\cdots\psi_{j_{2p}}dx\Bigr\|_*\prod_{i\ge2}j_i^{-3/2}.
```

We insert ψ<sub>j</sub> = ∑<sub>a</sub> U<sub>aj</sub> φ<sub>a</sub> (the series converge absolutely in the norm sup<sub>x</sub> ‖·‖<sub>\*</sub> by Lemma 2.1(b)). Let $`s(a)=\int_0^\pi\varphi_{a_1}\cdots\varphi_{a_{2p}}dx`$; |s(a)| ≤ π, and s(a) = 0 unless ±a<sub>1</sub>±…±a<sub>2p</sub> = 0 for some choice of the signs, since a product of an even number of sines is a combination of the functions cos(±a<sub>1</sub>±…±a<sub>2p</sub>)x. By Lemma 2.1(b) the inner sum is at most $`C^{2p}\sum_{a_1}\|U_{a_1k}\|_*\sum_{a_2,\dots,a_{2p}}|s(a)|\prod_{i\ge2}a_i^{-3/2}`$. If s(a) ≠ 0, then a<sub>i</sub> ≥ a<sub>1</sub>/(2p−1) for some i ≥ 2, and a<sub>i</sub> is determined by the other a's up to 2<sup>2p−1</sup> possibilities. So the sum over a<sub>2</sub>, …, a<sub>2p</sub> is at most C<sub>p</sub> a<sub>1</sub><sup>−3/2</sup>, and by Lemma 2.1(b) again the sum over a<sub>1</sub> is at most C<sub>p</sub> k<sup>−3/2</sup>. Multiplying by k<sup>3</sup> we get the claim. ∎

The bound does not become better if the q<sub>j</sub> decay faster: V is only bounded, and for fixed j<sub>2</sub>, j<sub>3</sub>, j<sub>4</sub> we know only that $`\int\psi_k\psi_{j_2}\psi_{j_3}\psi_{j_4}dx`$ is bounded by a fixed power of k<sup>−1</sup>. Low modes with amplitudes of order one therefore force in the mode k a motion which may be much larger than k<sup>−M/2</sup>. This is the reason for the normal form of the next section.

## 3. A normal form without small divisors

In this section Λ = {1,…,N}. *All constants are independent of N.* The aim is to remove, by large divisors only and for all parameters, the terms which force large responses in the high modes. The result (Proposition 3.3) is a Hamiltonian whose perturbation is bounded with respect to amplitudes j<sup>−M/2</sup> with a large M, and whose non-diagonal terms are in addition very small.

### 3.1 Notation

q = (q<sub>j</sub>)<sub>j∈Λ</sub>, q̄ = (q̄<sub>j</sub>)<sub>j∈Λ</sub> are treated as independent complex variables. For λ = (α,β) ∈ ℕ<sub>0</sub><sup>Λ</sup>×ℕ<sub>0</sub><sup>Λ</sup>, λ ≠ 0, let

```math
q^\lambda=\prod_jq_j^{\alpha_j}\bar q_j^{\beta_j},\quad|\lambda|=\sum_j(\alpha_j+\beta_j),\quad d_j(\lambda)=\alpha_j+\beta_j,\quad\Pi(\lambda)=\prod_jj^{d_j(\lambda)},\quad n_1(\lambda)=\max\{j:d_j(\lambda)\ge1\},
```

supp λ = {j: d<sub>j</sub>(λ) ≥ 1}, and ℰ(λ) = n<sub>1</sub>(λ)<sup>2</sup>/Π(λ). If n<sub>1</sub> ≥ n<sub>2</sub> ≥ … ≥ n<sub>r</sub>, r = |λ|, are the modes of q<sup>λ</sup> counted with multiplicity, then $`ℰ(\lambda)=n_1/(n_2n_3\cdots n_r)\le n_1(\lambda)`$. This number is large if one high mode is coupled to low modes only.

λ is called *diagonal* if α<sub>n<sub>1</sub></sub> ≥ 1 and β<sub>n<sub>1</sub></sub> ≥ 1 for n<sub>1</sub> = n<sub>1</sub>(λ), that is, if q<sup>λ</sup> = |q<sub>n<sub>1</sub></sub>|<sup>2</sup>q<sup>ϰ</sup> with supp ϰ ⊂ {1,…,n<sub>1</sub>}; in this case ℰ(λ) = 1/Π(ϰ) ≤ 1. Otherwise λ is called *nondiagonal*.

Hamiltonians are series $`F=\sum_{|\lambda|\ge3}F_\lambda(v)q^\lambda`$, whose coefficients are C<sup>1</sup> functions of v in a closed box 𝒱 ⊂ ℝ<sup>N</sup>; we use $`\|f\|_*=\sup_{𝒱}|f|+\sum_{i\le N}\sup_{𝒱}|\partial_{v_i}f|`$, so ‖fh‖<sub>\*</sub> ≤ ‖f‖<sub>\*</sub>‖h‖<sub>\*</sub>. F is *real* if $`F_{(\beta,\alpha)}=\overline{F_{(\alpha,\beta)}}`$. For M ≥ 0 and ρ > 0 let

```math
|F|_{M,\rho}=\sup_{k\in\Lambda}\ k^M\sum_\lambda d_k(\lambda)\,\|F_\lambda\|_*\,\rho^{|\lambda|-2}\,\Pi(\lambda)^{-M/2}.\qquad(3.1)
```

We speak of the norm of *class M*. It is nondecreasing in ρ. It is the usual majorant norm of the Hamiltonian vector field on the polydisc $`𝔻_{M,\rho}=\{|q_j|,|\bar q_j|\le\rho j^{-M/2}\ (j\in\Lambda)\}`$ with respect to the size of the polydisc: on 𝔻<sub>M,ρ</sub>

```math
|\partial_{q_k}F|,\ |\partial_{\bar q_k}F|\ \le\ \rho k^{-M/2}|F|_{M,\rho}.\qquad(3.2)
```

*Change of class.* If k ∈ supp λ and M′ ≥ M, then $`k^{M'}\Pi(\lambda)^{-M'/2}=k^M\Pi(\lambda)^{-M/2}(k^2/\Pi(\lambda))^{(M'-M)/2}\le k^M\Pi(\lambda)^{-M/2}ℰ(\lambda)^{(M'-M)/2}`$. Hence for ρ′ ≤ ρ, M′ ≥ M and any function w(λ) ≥ 0

```math
\Bigl|\sum_\lambda w(\lambda)F_\lambda q^\lambda\Bigr|_{M',\rho'}\le\ \sup_{\lambda:F_\lambda\ne0}\ w(\lambda)\,ℰ(\lambda)^{(M'-M)/2}\Bigl(\frac{\rho'}\rho\Bigr)^{|\lambda|-2}\cdot|F|_{M,\rho}.\qquad(3.3)
```

*Equations of motion and brackets.* The equations of motion are $`\mathrm i\dot q_j=\partial_{\bar q_j}H`$, $`-\mathrm i\dot{\bar q}_j=\partial_{q_j}H`$. With $`\{F,G\}=-\mathrm i\sum_j(\partial_{q_j}F\partial_{\bar q_j}G-\partial_{\bar q_j}F\partial_{q_j}G)`$ we have $`\frac d{dt}G\circ\varphi^t_F=\{G,F\}\circ\varphi_F^t`$. Let ad<sub>F</sub> G = {G,F}.

**Lemma 3.1.** *Let M ≥ 0, 0 < δ ≤ 1.*

*(a) $`|\{G,F\}|_{M,e^{-\delta}\rho}\le\frac6\delta|G|_{M,\rho}|F|_{M,\rho}`$. (In (a) and (b) G may also contain quadratic monomials.)*

*(b) If |F|<sub>M,ρ</sub> ≤ δ/34, then $`\sum_{n\ge1}\frac1{n!}|\mathrm{ad}_F^n\,G|_{M,e^{-\delta}\rho}\le\frac{34}\delta|F|_{M,\rho}|G|_{M,\rho}`$; the flow φ<sub>F</sub><sup>t</sup>, |t| ≤ 1, maps 𝔻<sub>M,e<sup>−δ</sup> ρ</sub> into 𝔻<sub>M,ρ</sub>, and $`G\circ\varphi_F^1=\sum_{n\ge0}\frac1{n!}\,\mathrm{ad}_F^n\,G`$ there.*

*(c) Let X ≥ 1, let all monomials of F have n<sub>1</sub>(λ) < X. Then ad<sub>F</sub> maps series of monomials with n<sub>1</sub> < X to such series. A monomial q<sup>μ</sup> with n<sub>1</sub>(μ) ≥ X is mapped to a combination of monomials q<sup>ν</sup> with n<sub>1</sub>(ν) = n<sub>1</sub>(μ) and with the same exponents of q<sub>n<sub>1</sub></sub> and q̄<sub>n<sub>1</sub></sub>; in particular ν is diagonal if and only if μ is.*

*Proof.* (a) A monomial q<sup>ν</sup> of {G,F} arises from q<sup>μ</sup> in G and q<sup>λ</sup> in F by removing q<sub>k</sub> from one and q̄<sub>k</sub> from the other factor. The coefficient is at most $`d_k(\mu)d_k(\lambda)\|G_\mu\|_*\|F_\lambda\|_*`$ (both choices together), and |ν|−2 = (|μ|−2)+(|λ|−2), Π(ν) = Π(μ)Π(λ)/k<sup>2</sup>, d<sub>c</sub>(ν) ≤ d<sub>c</sub>(μ)+d<sub>c</sub>(λ). Put $`g_\mu=\|G_\mu\|_*\rho^{|\mu|-2}\Pi(\mu)^{-M/2}`$ and define f<sub>λ</sub> in the same way. The contribution of d<sub>c</sub>(μ) to the c-th sum in (3.1) is at most

```math
\sum_\mu c^Md_c(\mu)g_\mu e^{-\delta(|\mu|-2)}\sum_kd_k(\mu)\Bigl[k^M\sum_\lambda d_k(\lambda)f_\lambda\Bigr]\le|F|_{M,\rho}\sum_\mu c^Md_c(\mu)g_\mu\,|\mu|e^{-\delta(|\mu|-2)}\le\frac3\delta|F|_{M,\rho}|G|_{M,\rho},
```

since $`ne^{-\delta(n-2)}\le\frac1{e\delta}+2\le\frac3\delta`$ for n ≥ 2. The contribution of d<sub>c</sub>(λ) is estimated in the same way.

(b) Applying (a) n times with δ/n in place of δ and n<sup>n</sup> ≤ e<sup>n</sup> n! we get $`\frac1{n!}|\mathrm{ad}^n_F\,G|_{M,e^{-\delta}\rho}\le(6e|F|_{M,\rho}/\delta)^n|G|_{M,\rho}`$, and 6e < 17, so the sum over n ≥ 1 is at most $`\frac{34}\delta|F|_{M,\rho}|G|_{M,\rho}`$. By (3.2) the flow with complex time t stays in 𝔻<sub>M,ρ</sub> as long as |t| |F|<sub>M,ρ</sub> < 1−e<sup>−δ</sup>, in particular for |t| ≤ 2. So t ↦ G∘φ<sub>F</sub><sup>t</sup> is holomorphic for |t| < 2, its Taylor coefficients at 0 are $`\frac1{n!}\,\mathrm{ad}_F^n\,G`$, and the claim follows.

(c) The variables removed in the bracket belong to q<sup>λ</sup>, hence have index < X, and so have the variables which are added. ∎

The assertion (c) will be used as follows. Let w be a function of n<sub>1</sub>(μ) and of the alternative diagonal/nondiagonal. If F is as in (c) and G contains only monomials with n<sub>1</sub> ≥ X, then ad<sub>F</sub> commutes with the multiplication of the coefficients by w, and (a), (b) hold for G<sup>w</sup> = ∑<sub>μ</sub> w(μ)G<sub>μ</sub> q<sup>μ</sup>:

```math
\sum_{n\ge1}\frac1{n!}\bigl|(\mathrm{ad}_F^n\,G)^w\bigr|_{M,e^{-\delta}\rho}\le\frac{34}\delta|F|_{M,\rho}\,|G^w|_{M,\rho}.\qquad(3.4)
```

### 3.2 Large divisors

Let λ<sub>j</sub> ∈ C<sup>1</sup>(𝒱), j ∈ Λ, be real functions with

```math
|\lambda_j(v)-j^2|\le\tfrac18,\qquad\sum_{i\le N}\sup_{𝒱}|\partial_{v_i}\lambda_j|\le\tfrac54\qquad(j\in\Lambda),\qquad(3.5)
```

and for λ = (α,β) let $`D_\lambda=\sum_j(\alpha_j-\beta_j)\lambda_j`$. Let N<sub>0</sub> ≥ 2 and

```math
ℛ=\{\lambda:\ \lambda\text{ nondiagonal},\ n_1(\lambda)\ge N_0,\ |\lambda|\le n_1(\lambda)^{1/4},\ ℰ(\lambda)>n_1(\lambda)^{-1/4}\}.
```

**Lemma 3.2.** *If N<sub>0</sub> is larger than an absolute constant, then |D<sub>λ</sub>| ≥ n<sub>1</sub>(λ) on 𝒱 and ‖1/D<sub>λ</sub>‖<sub>\*</sub> ≤ 2/n<sub>1</sub>(λ) for all λ ∈ ℛ.*

*Proof.* Let n<sub>1</sub> ≥ n<sub>2</sub> ≥ … ≥ n<sub>r</sub>, r = |λ|, be the modes of q<sup>λ</sup> with multiplicity. Up to a common sign, $`\sum_j(\alpha_j-\beta_j)j^2=\sum_i\varepsilon_in_i^2`$, ε<sub>i</sub> = ±1, ε<sub>1</sub> = 1, and ε<sub>i</sub> = 1 whenever n<sub>i</sub> = n<sub>1</sub>, because λ is nondiagonal. By ℰ(λ) > n<sub>1</sub><sup>−1/4</sup> we have $`n_2n_3\cdots n_r<n_1^{5/4}`$. We show that $`D^0=\sum_i\varepsilon_in_i^2\ge\frac54n_1`$.

If n<sub>2</sub> = n<sub>1</sub>, then n<sub>3</sub>⋯n<sub>r</sub> < n<sub>1</sub><sup>1/4</sup>, so $`D^0\ge2n_1^2-rn_1^{1/2}\ge n_1^2`$. If ½n<sub>1</sub> ≤ n<sub>2</sub> < n<sub>1</sub>, then n<sub>3</sub>⋯n<sub>r</sub> < 2n<sub>1</sub><sup>1/4</sup>, so $`D^0\ge n_1^2-n_2^2-4rn_1^{1/2}\ge(n_1-n_2)(n_1+n_2)-4n_1^{3/4}\ge\frac32n_1-4n_1^{3/4}`$. If n<sub>2</sub> < ½n<sub>1</sub>, then $`n_3^2\le n_2n_3<n_1^{5/4}`$, so $`D^0\ge n_1^2-\frac14n_1^2-rn_1^{5/4}\ge\frac34n_1^2-n_1^{3/2}`$. In all cases $`D^0\ge\frac54n_1`$ for N<sub>0</sub> large.

By (3.5) $`|D_\lambda|\ge\frac54n_1-\frac18n_1^{1/4}\ge n_1`$ and $`\sum_i\sup|\partial_{v_i}D_\lambda|\le\frac54n_1^{1/4}`$. Hence $`\|1/D_\lambda\|_*\le n_1^{-1}+\frac54n_1^{1/4}n_1^{-2}\le2/n_1`$. ∎

### 3.3 The normal form

For a series P let P<sup>nd</sup> be the sum of its nondiagonal monomials. For p ≥ 0 let w<sub>p</sub>(λ) = n<sub>1</sub>(λ)<sup>p</sup> for nondiagonal and w<sub>p</sub>(λ) = 1 for diagonal λ, and $`|P|_{M,\rho;p}=|\sum_\lambda w_p(\lambda)P_\lambda q^\lambda|_{M,\rho}`$. For f = ∑<sub>λ</sub> f<sub>λ</sub> q<sup>λ</sup> let $`\|f\|_{3,\rho}^{\mathrm{maj}}=\sum_\lambda\|f_\lambda\|_*\rho^{|\lambda|}\Pi(\lambda)^{-3/2}`$; it bounds |f| on 𝔻<sub>3,ρ</sub>.

**Proposition 3.3.** *Let M ≥ 4 and R ≥ 1. There are constants C<sub>1</sub> ≥ 1 and ϵ<sub>1</sub> > 0, which depend only on M and R, with the following property. Let (3.5) hold and let $`P=\sum_{|\lambda|\ge3}P_\lambda(v)q^\lambda`$ be a real Hamiltonian with $`\epsilon:=|P|_{3,e^{3M+3}R}\le\epsilon_1`$. Then for every v ∈ 𝒱 there is an analytic map $`\Xi=\mathrm{id}+\xi:𝔻_{3,R}\to𝔻_{3,2R}`$, which maps real points to real points, preserves the form $`\mathrm i\sum_jdq_j\wedge d\bar q_j`$, and satisfies*

```math
\Bigl(\sum_j\lambda_j|q_j|^2+P\Bigr)\circ\Xi=\sum_j\lambda_j|q_j|^2+P',
```
```math
|P'|_{3,R}\le C_1\epsilon,\qquad|P'|_{M,R}\le C_1\epsilon,\qquad|P'|_{M,R;p_0}\le C_1\epsilon\quad\text{with }p_0=\tfrac{M-3}8,\qquad(3.6)
```
```math
\|\xi_j\|_{3,R}^{\mathrm{maj}}\le C_1\epsilon\,j^{-3/2},\qquad\|\bar\xi_j\|_{3,R}^{\mathrm{maj}}\le C_1\epsilon\,j^{-3/2}\qquad(j\in\Lambda).\qquad(3.7)
```

(ξ<sub>j</sub>, ξ̄<sub>j</sub> are the components of ξ belonging to q<sub>j</sub>, q̄<sub>j</sub>. For fixed N the first estimate in (3.6) of course implies estimates of the other two kinds; the point is that C<sub>1</sub> does not depend on N.)

*Proof.* Constants C depend on M, R only. Let $`\eta=\frac1{4(p_0+1)}`$, N<sub>j+1</sub> = N<sub>j</sub><sup>1+η</sup>, δ<sub>j</sub> = 2<sup>−j−2</sup> (j ≥ 0), where N<sub>0</sub> = N<sub>0</sub>(M) is large. We call $`𝒮_j=\{\lambda:N_j\le n_1(\lambda)<N_{j+1}\}`$ the j-th shell. *A sweep* is the following sequence of transformations. Let P<sup>(0)</sup> be given, |P<sup>(0)</sup>|<sub>3,ρ<sub>0</sub></sub> ≤ 1, $`\rho_{j+1}=e^{-\delta_j}\rho_j`$. If P<sup>(j)</sup> has been defined, let

```math
F_j=\sum_{\lambda\inℛ\cap𝒮_j}\frac{\mathrm i}{D_\lambda}P^{(j)}_\lambda q^\lambda .
```

F<sub>j</sub> is real, and with 𝒩 = ∑<sub>j</sub> λ<sub>j</sub>|q<sub>j</sub>|<sup>2</sup> we have $`\{𝒩,F_j\}=\mathrm i\sum_\lambda D_\lambda F_{j,\lambda}q^\lambda=-P^{(j)}_{ℛ\cap𝒮_j}`$, where the index ℛ∩𝒮<sub>j</sub> denotes the partial sum. By Lemma 3.1(b) $`(𝒩+P^{(j)})\circ\varphi^1_{F_j}=𝒩+P^{(j+1)}`$ (the norm of the quadratic function 𝒩 is finite for given N; it depends on N, but it is used only for the convergence of the series, since ad<sub>F<sub>j</sub></sub> 𝒩 is replaced by −P<sup>(j)</sup><sub>ℛ∩𝒮<sub>j</sub></sub> before anything is estimated) with

```math
P^{(j+1)}=P^{(j)}-P^{(j)}_{ℛ\cap𝒮_j}+\Delta_j,\qquad\Delta_j=\sum_{n\ge1}\frac1{n!}\,\mathrm{ad}_{F_j}^n\Bigl(P^{(j)}-\tfrac1{n+1}P^{(j)}_{ℛ\cap𝒮_j}\Bigr).\qquad(3.8)
```

The sweep ends as soon as N<sub>j</sub> > N; then nothing is left to be removed, and formally all later F<sub>j</sub> and Δ<sub>j</sub> vanish. The result is denoted by P<sup>(∞)</sup>.

*Bounds which are kept during a sweep.* Let M′ ∈ [3,M], and assume $`|P^{(0)}|_{M',\rho_0}\le A\le1`$. We claim

```math
|P^{(j)}|_{M',\rho_j}\le2A,\qquad|F_j|_{M',\rho_j}\le4AN_j^{-1},\qquad|\Delta_j|_{M',\rho_{j+1}}\le C2^jN_j^{-1}A .\qquad(3.9)
```

Indeed, if the first inequality holds for j, then the second follows from Lemma 3.2, and, as 4N<sub>j</sub><sup>−1</sup> ≤ δ<sub>j</sub>/34 for N<sub>0</sub> large, Lemma 3.1(b) gives $`|\Delta_j|_{M',\rho_{j+1}}\le\frac{34}{\delta_j}\cdot\frac{4A}{N_j}\cdot2A`$. (The coefficients of the series in brackets in (3.8) are bounded by those of P<sup>(j)</sup>.) Finally ∑<sub>j</sub> C2<sup>j</sup> N<sub>j</sub><sup>−1</sup> ≤ 1 for N<sub>0</sub> large, so $`|P^{(j+1)}|_{M',\rho_{j+1}}\le A+\sum_{i\le j}|\Delta_i|_{M',\rho_{i+1}}\le2A`$.

*Structure of the result.* Let ν ∈ 𝒮<sub>j</sub>, or n<sub>1</sub>(ν) < N<sub>0</sub> (then we put j = −1). Since a monomial of the shell 𝒮<sub>j</sub> is removed only in the step j,

```math
P^{(\infty)}_\nu=𝟏_{\{\nu\notinℛ\}}\Bigl(P_\nu^{(0)}+\sum_{0\le i< j}\Delta_{i,\nu}\Bigr)+\sum_{i\ge\max(j,0)}\Delta_{i,\nu}.\qquad(3.10)
```

In the first sum n<sub>1</sub>(ν) ≥ N<sub>i+1</sub>, in the last sum n<sub>1</sub>(ν) < N<sub>i+1</sub>.

*Stage A: raising the class.* Let 3 ≤ M′ ≤ M″ ≤ M, M″ ≤ M′+½, and |P<sup>(0)</sup>|<sub>3,ρ<sub>0</sub></sub> ≤ A, |P<sup>(0)</sup>|<sub>M′,ρ<sub>0</sub></sub> ≤ A with A ≤ 1. We claim that after one sweep, with ρ′ = e<sup>−1</sup>ρ<sub>0</sub>,

```math
|P^{(\infty)}|_{3,\rho'}\le2A,\qquad|P^{(\infty)}|_{M'',\rho'}\le CA .\qquad(3.11)
```

The first inequality is (3.9) for the class 3. For the second we use (3.3) with w = 1, where the relevant factor is $`ℰ(\nu)^{(M''-M')/2}\le\max\{1,ℰ(\nu)\}^{1/4}`$, and (3.9) for the class M′. Consider the first term in (3.10), ν ∉ ℛ. There are three possibilities. Either ℰ(ν) ≤ 1 (this is so if ν is diagonal or if ℰ(ν) ≤ n<sub>1</sub>(ν)<sup>−1/4</sup>); or n<sub>1</sub>(ν) < N<sub>0</sub>, and then ℰ(ν)<sup>1/4</sup> ≤ N<sub>0</sub><sup>1/4</sup>; or |ν| > n<sub>1</sub>(ν)<sup>1/4</sup>, and then $`ℰ(\nu)^{1/4}\le n_1(\nu)^{1/4}<|\nu|`$, which is compensated by the loss of radius: ρ′ = e<sup>−1/2</sup> ρ<sub>∞</sub>, ρ<sub>∞</sub> := e<sup>−1/2</sup> ρ<sub>0</sub> ≤ ρ<sub>j</sub>, and ne<sup>−(n−2)/2</sup> ≤ 3. By (3.10) the coefficients in the first term are bounded by $`\|P^{(0)}_\nu\|_*+\sum_i\|\Delta_{i,\nu}\|_*`$; so the first terms together contribute at most $`C(A+\sum_iC2^iN_i^{-1}A)\le CA`$. In the last sum of (3.10) $`ℰ(\nu)^{1/4}\le n_1(\nu)^{1/4}\le N_{i+1}^{1/4}\le N_i^{1/2}`$, since 1+η ≤ 2. So these terms contribute at most $`\sum_iN_i^{1/2}C2^iN_i^{-1}A\le CA`$.

Starting with P, M′ = 3 and A = ϵ (the norm of class 3 at the radius e<sup>3M+3</sup> R), we reach the class M after at most 2(M−3)+1 sweeps. The result has norms ≤ Cϵ in the classes 3 and M. (At each sweep the number A is multiplied by a constant; A ≤ 1 is guaranteed by the choice of ϵ<sub>1</sub>.)

*Stage B: decay of the nondiagonal terms.* Let 0 ≤ p ≤ p″ ≤ p<sub>0</sub>, p″ ≤ p+⅛, and |P<sup>(0)</sup>|<sub>3,ρ<sub>0</sub></sub> ≤ A, |P<sup>(0)</sup>|<sub>M,ρ<sub>0</sub>;p</sub> ≤ A with A ≤ 1. We claim that after one sweep, with ρ′ = e<sup>−1</sup>ρ<sub>0</sub>,

```math
|P^{(\infty)}|_{3,\rho'}\le2A,\qquad|P^{(\infty)}|_{M,\rho';p''}\le CA .\qquad(3.12)
```

First we show by induction that $`|P^{(j)}|_{M,\rho_j;p}\le2A`$. As F<sub>j</sub> consists of nondiagonal monomials with n<sub>1</sub> ≥ N<sub>j</sub>, Lemma 3.2 gives $`|F_j|_{M,\rho_j}\le2N_j^{-1-p}\cdot2A`$. Decompose P<sup>(j)</sup> = P<sup><</sup>+P<sup>≥</sup>, where P<sup><</sup> contains the monomials with n<sub>1</sub> < N<sub>j+1</sub>, and Δ<sub>j</sub> = Δ<sub>j</sub><sup><</sup>+Δ<sub>j</sub><sup>≥</sup> correspondingly; P<sup>(j)</sup><sub>ℛ∩𝒮<sub>j</sub></sub> belongs to P<sup><</sup>. By Lemma 3.1(c) with X = N<sub>j+1</sub> the monomials of Δ<sub>j</sub><sup><</sup> have n<sub>1</sub> < N<sub>j+1</sub>, those of Δ<sub>j</sub><sup>≥</sup> have n<sub>1</sub> ≥ N<sub>j+1</sub>. By (3.4)

```math
|\Delta_j^\ge|_{M,\rho_{j+1};p}\le\frac{34}{\delta_j}\cdot4AN_j^{-1-p}\cdot2A\le C2^jN_j^{-1}A,
```

and for every p′ ≥ 0, by Lemma 3.1(b),

```math
|\Delta_j^<|_{M,\rho_{j+1};p'}\le N_{j+1}^{p'}\,|\Delta_j^<|_{M,\rho_{j+1}}\le N_{j+1}^{p'}\,\frac{34}{\delta_j}\cdot4AN_j^{-1-p}\cdot2A\le C2^jN_j^{p'(1+\eta)-p-1}A .\qquad(3.13)
```

For p′ = p the exponent is pη−1 ≤ −¾. Hence $`\sum_j|\Delta_j|_{M,\rho_{j+1};p}\le A`$ for N<sub>0</sub> large, and the induction works as for (3.9).

Now consider (3.10) with the weight w<sub>p″</sub>. For diagonal ν the weight is 1, and there is nothing to prove. Let ν be nondiagonal. In the last sum n<sub>1</sub>(ν) < N<sub>i+1</sub>, so Δ<sub>i,ν</sub> is a coefficient of Δ<sub>i</sub><sup><</sup>, and by (3.13) with p′ = p″ the contribution of these terms is at most $`\sum_iC2^iN_i^{-1/2}A\le CA`$, because $`p''(1+\eta)-p-1\le\frac18+p''\eta-1\le\frac18+\frac14-1`$. In the first term ν ∉ ℛ, and there are again three possibilities. If n<sub>1</sub>(ν) < N<sub>0</sub>, the weight is at most N<sub>0</sub><sup>p<sub>0</sub></sup>, and we use the bound in the class M. If |ν| > n<sub>1</sub>(ν)<sup>1/4</sup>, then the weight is at most |ν|<sup>4p<sub>0</sub></sup>, and $`\sup_nn^{4p_0}e^{-(n-2)/2}\le C`$; we use again the class M and the loss of radius. If ℰ(ν) ≤ n<sub>1</sub>(ν)<sup>−1/4</sup>, we use the bound in the class 3, (3.9) with M′ = 3, and (3.3) for the change from the class 3 to the class M: the factor is

```math
n_1(\nu)^{p''}\,ℰ(\nu)^{(M-3)/2}\le n_1(\nu)^{p''-(M-3)/8}\le1 .
```

This proves (3.12). After at most 8p<sub>0</sub>+1 = M−2 sweeps we reach p″ = p<sub>0</sub>.

*Conclusion.* All in all there are at most 3M−7 sweeps, and the radius decreases by the factor e<sup>−1</sup> in each. So the final P′ satisfies (3.6) even with e<sup>10</sup>R in place of R.

*The transformation.* Let φ<sub>1</sub>, φ<sub>2</sub>, … be the maps φ<sup>1</sup><sub>F</sub> in the order of their application (all sweeps), F<sub>(i)</sub> the corresponding generating functions, δ<sub>(i)</sub> the corresponding losses, and $`\Xi_i=\varphi_1\circ\dots\circ\varphi_i=\mathrm{id}+\xi^{(i)}`$. By (3.9) with M′ = 3 we have $`\sum_i|F_{(i)}|_{3}/\delta_{(i)}\le C\epsilon`$, where the norms are taken at the radii at which the transformations take place; all these radii are ≥ e<sup>10</sup>R. For a series f, ρ > 0, 0 < δ ≤ 1,

```math
\|\{f,F\}\|^{\mathrm{maj}}_{3,e^{-\delta}\rho}\le\sum_\lambda\|f_\lambda\|_*(e^{-\delta}\rho)^{|\lambda|}\Pi(\lambda)^{-3/2}\sum_kd_k(\lambda)\,|F|_{3,\rho}\le\frac1{e\delta}|F|_{3,\rho}\|f\|^{\mathrm{maj}}_{3,\rho},
```

because by (3.2) (for the majorants) the factor q<sub>k</sub> or q̄<sub>k</sub>, which is bounded by e<sup>−δ</sup> ρk<sup>−3/2</sup>, is replaced by a series with majorant norm at most $`e^{-\delta}\rho k^{-3/2}|F|_{3,\rho}`$. Iterating with δ/n and using n<sup>n</sup> ≤ e<sup>n</sup> n! we get $`\|f\circ\varphi_F^1-f\|^{\mathrm{maj}}_{3,e^{-\delta}\rho}\le\sum_{n\ge1}(|F|_{3,\rho}/\delta)^n\|f\|_{3,\rho}^{\mathrm{maj}}\le\frac{2|F|_{3,\rho}}\delta\|f\|_{3,\rho}^{\mathrm{maj}}`$ if |F|<sub>3,ρ</sub> ≤ δ/2. We choose radii e<sup>2</sup>R = ϱ<sub>0</sub> > ϱ<sub>1</sub> > … ≥ eR with $`\varrho_i=e^{-\tilde\delta_i}\varrho_{i-1}`$, where δ̃<sub>i</sub> = δ<sub>(i)</sub>/(3M); then ∑<sub>i</sub> δ̃<sub>i</sub> ≤ 1. For ϵ<sub>1</sub> small we have |F<sub>(i)</sub>|<sub>3</sub> ≤ δ̃<sub>i</sub>/34 for all i, so by Lemma 3.1(b) φ<sub>i</sub> maps 𝔻<sub>3,ϱ<sub>i</sub></sub> into 𝔻<sub>3,ϱ<sub>i−1</sub></sub>, and Ξ<sub>i</sub> is defined on 𝔻<sub>3,ϱ<sub>i</sub></sub>. From Ξ<sub>i</sub> = Ξ<sub>i−1</sub>∘φ<sub>i</sub>, $`\xi_j^{(i)}=\xi_j^{(i-1)}\circ\varphi_i+(q_j\circ\varphi_i-q_j)`$, it follows that with $`t_i=2|F_{(i)}|_{3,\varrho_{i-1}}/\tilde\delta_i`$

```math
\|\xi_j^{(i)}\|^{\mathrm{maj}}_{3,\varrho_i}\le(1+t_i)\|\xi_j^{(i-1)}\|^{\mathrm{maj}}_{3,\varrho_{i-1}}+t_i\varrho_{i-1}j^{-3/2},\qquad\sum_it_i\le C\epsilon .
```

This gives (3.7), also with eR in place of R, for the final map Ξ (for given N the number of factors is finite). For ϵ<sub>1</sub> small Ξ(𝔻<sub>3,R</sub>) ⊂ 𝔻<sub>3,2R</sub>. The maps φ<sup>1</sup><sub>F</sub> are symplectic and real, since F is real. ∎

*Remark.* The proposition uses only (3.5) and is purely deterministic: no parameters are removed. Diagonal terms |q<sub>a</sub>|<sup>2</sup>q<sup>ϰ</sup> are not removed although their divisors may be large. They are harmless later: either their Fourier index does not contain the high mode a, or a ∈ supp ϰ, and then ℰ = 1/Π(ϰ) ≤ 1/a.

## 4. An abstract KAM theorem

This section is independent of Sections 2 and 3. It is a variant of Theorem 3 of [A]. The differences are: the quasi-norm has the form ∑<sub>l</sub> sup<sub>k</sub> (so that, for decreasing I<sub>k</sub> like k<sup>−M</sup>, terms ∑<sub>k</sub> I<sub>k</sub> y<sub>k</sub> f<sub>k</sub>(θ) with f<sub>k</sub> not decaying in k are admitted; see Step 4 of the proof of Lemma 5.1); the coefficients are C<sup>1</sup> functions of the parameters instead of power series; in (H1) only the sums over the parameters v<sub>i</sub> for each fixed frequency are assumed to be small, and not the sums over the frequencies for a fixed parameter, which makes a new proof of Lemma 4.4(b) necessary; there is a free weight p; and the exactness (e) is added. (On the other hand, here Q<sub>0</sub> is measured in the same global quasi-norm as R<sub>0</sub>.) All proofs are given.

Throughout Section 4: s = ⅒, c<sub>s</sub> = ∑<sub>q≥1</sub> (q!)<sup>−s</sup>; Λ is a finite set; I<sub>j</sub> > 0 and p<sub>j</sub> ≥ 1 for j ∈ Λ. "Absolute constant" means a number which depends on nothing, in particular not on Λ, I, p; C denotes absolute constants, which may change from line to line.

### 4.1 Series and quasi-norms

The variables are θ ∈ 𝕋<sup>Λ</sup>, y ∈ ℝ<sup>Λ</sup>, with the complex domains $`D_\sigma=\{|\mathrm{Im}\,\theta_j|\le\sigma,\ |y_j|\le e^\sigma\ (j\in\Lambda)\}`$. We consider series $`F=\sum_{l,m}F_{l,m}e^{\mathrm il\cdot\theta}y^m`$, (l,m) ∈ ℤ<sup>Λ</sup>×ℕ<sub>0</sub><sup>Λ</sup>, and write |l| = ∑<sub>j</sub> |l<sub>j</sub>|, |m| = ∑<sub>j</sub> m<sub>j</sub>, |(l,m)| = |l|+|m|, $`\mathrm{supp}(l,m)=\{j:(l_j,m_j)\ne0\}`$, and (l,m) ∋ k for k ∈ supp(l,m). F is called *real* if $`F_{-l,m}=\overline{F_{l,m}}`$, i.e. if it is real for real θ, y. The coefficients are numbers or C<sup>1</sup> functions on a closed box B ⊂ ℝ<sup>Λ</sup> (the parameter domain, with variable v); for them we use, with a fixed ϑ ∈ (0,1],

```math
\|f\|=\sup_B|f|+\vartheta\sum_{i\in\Lambda}\sup_B|\partial_{v_i}f|,\qquad\text{so that}\quad\|fh\|\le\|f\|\,\|h\|,\qquad(4.1)
```

(and ‖f‖ = |f| for numbers). C<sup>1</sup>(B) with ‖·‖ is a Banach algebra.

*Weights.* Let 𝐠: ℤ<sup>Λ</sup> → [1,∞) be a function with 𝐠(0) = 1 and 𝐠(l+l′) ≤ 𝐠(l)𝐠(l′). For A ⊂ Λ, k ∈ Λ put $`W_k(A)=\max_{j\in A\cup\{k\}}(I_k/I_j)^{s/2}\ge1`$. W<sub>k</sub>(A) is nondecreasing in A, W<sub>k</sub>(A) = W<sub>k</sub>(A∪{k}), and

```math
W_j(A\cup A')\le W_j(A)\,W_k(A')\qquad\text{if }k\in A\cup\{j\},\qquad(4.2)
```

because $`I_j/I_i=(I_j/I_k)(I_k/I_i)`$ for i ∈ A′. We write W<sub>k</sub>(l,m) = W<sub>k</sub>(supp(l,m)).

*Families.* Let w = (w<sub>ι</sub>)<sub>ι∈𝒥</sub> be a finite family of series; to each ι belongs a site k(ι) ∈ Λ. For σ ≥ 0 let

```math
|w|_\sigma=\sum_l𝐠(l)\,\sup_{\iota\in𝒥}\sum_mW_{k(\iota)}(l,m)\,\|w_{\iota;l,m}\|^s\,e^{s\sigma|(l,m)|} .
```

For a matrix 𝖬 = (𝖬<sub>ιι′</sub>) of series let $`|𝖬|^{\rm mat}_\sigma=\sum_l𝐠(l)\sup_\iota\sum_{\iota'}\sum_mW_{k(\iota)}(\mathrm{supp}(l,m)\cup\{k(\iota')\})\|𝖬_{\iota\iota';l,m}\|^se^{s\sigma|(l,m)|}`$. If the series depend also on t through power series, w = ∑<sub>q≥0</sub> t<sup>q</sup> w<sup>[q]</sup>, we *define* the quasi-norms by $`|w|_\sigma=\sum_q|w^{[q]}|_\sigma`$, and in the same way [[·]]<sub>σ</sub> and |·|<sup>mat</sup><sub>σ</sub> (this convention is essential: for s < 1 the quasi-norm of an integral over t is not bounded by the integral of the quasi-norm); for |t| ≤ 1 the value at t has at most this quasi-norm, and so has ∫<sub>0</sub><sup>1</sup> ψ(t)w(t)dt if |ψ| ≤ 1.

These quasi-norms are subadditive ((∑x<sub>i</sub>)<sup>s</sup> ≤ ∑x<sub>i</sub><sup>s</sup>) and nondecreasing in σ. From (4.2) and 𝐠(l′+l″) ≤ 𝐠(l′)𝐠(l″) we get

```math
|𝖬w|_\sigma\le|𝖬|_\sigma^{\rm mat}\,|w|_\sigma,\qquad\bigl|(w_\iota w'_\iota)_\iota\bigr|_\sigma\le|w|_\sigma|w'|_\sigma\ \text{ if }k(\iota)\text{ is the same for both families}.\qquad(4.3)
```

*Proof of the first inequality.* The coefficient of (𝖬w)<sub>ι</sub> at (l,m) is $`\sum_{\iota'}\sum𝖬_{\iota\iota';l',m'}w_{\iota';l'',m''}`$ over l′+l″ = l, m′+m″ = m, and $`W_{k(\iota)}(l,m)\le W_{k(\iota)}(\mathrm{supp}(l',m')\cup\{k(\iota')\})W_{k(\iota')}(l'',m'')`$ by (4.2). Hence, for fixed l, sup<sub>ι</sub> ∑<sub>m</sub> (…) is at most ∑<sub>l′+l″=l</sub> of the product of sup<sub>ι</sub> ∑<sub>ι′</sub> ∑<sub>m′</sub> (…) and sup<sub>ι′</sub> ∑<sub>m″</sub> (…). The second inequality is proved in the same way. ∎

Since s < 1, $`\sum_{l,m}|F_{l,m}|e^{\sigma|(l,m)|}\le(\sum_{l,m}|F_{l,m}|^se^{s\sigma|(l,m)|})^{1/s}`$. So finite quasi-norms imply absolute convergence on D<sub>σ</sub> (in C<sup>1</sup>(B) with respect to v), and all rearrangements below are justified. We shall also use, for integers n ≥ 1 and 0 < δ ≤ 1,

```math
n^s\le n\le\tfrac4\delta e^{s\delta n}.\qquad(4.4)
```

*Hamiltonians.* The Hamiltonian equations of F are always taken with respect to the form ∑<sub>k</sub> I<sub>k</sub> dy<sub>k</sub>∧dθ<sub>k</sub>:

```math
\dot\theta_k=I_k^{-1}\partial_{y_k}F,\qquad\dot y_k=-I_k^{-1}\partial_{\theta_k}F\qquad(k\in\Lambda).\qquad(4.5)
```

The right hand sides form the family X<sub>F</sub> = (f<sub>k</sub>,h<sub>k</sub>)<sub>k∈Λ</sub> (k is the site of f<sub>k</sub> and h<sub>k</sub>). $`\{F,G\}=\sum_kI_k^{-1}(\partial_{\theta_k}F\partial_{y_k}G-\partial_{y_k}F\partial_{\theta_k}G)`$, so $`\frac{d}{dt}G\circ\varphi_F^t=\{G,F\}\circ\varphi^t_F`$ for the flow φ<sup>t</sup><sub>F</sub>. The quasi-norm of a Hamiltonian is

```math
[\![F]\!]_\sigma=\sum_l𝐠(l)\,\sup_{k\in\Lambda}\ \sum_{m:\,(l,m)\ni k}I_k^{-s}\,W_k(l,m)\,\|F_{l,m}\|^s\,e^{s\sigma|(l,m)|}.
```

The constant term (l,m) = (0,0) does not contribute. We have, for 0 < δ ≤ 1 and, in the second inequality, σ ≤ 1,

```math
|X_F|_\sigma\le\tfrac4\delta[\![F]\!]_{\sigma+\delta},\qquad[\![F]\!]_\sigma\le3|X_F|_\sigma.\qquad(4.6)
```

*Proof.* The coefficient of f<sub>k</sub> at (l,m−𝐞<sub>k</sub>) is I<sub>k</sub><sup>−1</sup>m<sub>k</sub> F<sub>l,m</sub>, the one of h<sub>k</sub> at (l,m) is $`-\mathrm iI_k^{-1}l_kF_{l,m}`$; only (l,m) ∋ k occur, and W<sub>k</sub>(l,m−𝐞<sub>k</sub>) = W<sub>k</sub>(l,m) because W<sub>k</sub>(A) = W<sub>k</sub>(A∪{k}). With (4.4) the first inequality follows. If (l,m) ∋ k, then I<sub>k</sub><sup>−1</sup>‖F<sub>l,m</sub>‖ is at most ‖h<sub>k;l,m</sub>‖ if l<sub>k</sub> ≠ 0, and at most ‖f<sub>k;l,m−𝐞<sub>k</sub></sub>‖ if l<sub>k</sub> = 0. As 1+e<sup>s</sup> ≤ 3, the second inequality follows. ∎

### 4.2 Substitutions and flows

**Lemma 4.1.** *Let 0 < δ ≤ 1, σ ≥ 0 and let (a,b) = (a<sub>k</sub>,b<sub>k</sub>)<sub>k∈Λ</sub> be a family (possibly depending on t) with |(a,b)|<sub>σ</sub> ≤ u, c<sub>s</sub> u ≤ ½sδ. Let T(θ,y) = (θ+a,y+b). Then for every family w*

```math
|w\circ T|_\sigma\le2|w|_{\sigma+\delta},\qquad|w\circ T-w|_\sigma\le\frac{2c_su}{s\delta}|w|_{\sigma+\delta},\qquad(4.7)
```

*and the same holds for matrices with |·|<sup>mat</sup>.*

*Proof.* Let $`\eta_k^\pm=e^{\pm\mathrm ia_k}-1=\sum_{q\ge1}(\pm\mathrm ia_k)^q/q!`$ and let z be the family consisting of all η<sup>+</sup><sub>k</sub>, η<sub>k</sub><sup>−</sup>, b<sub>k</sub>. By (4.3) and u ≤ 1, $`|z|_\sigma\le u+\sum_{q\ge2}(q!)^{-s}u^q\le U:=c_su`$. For l ∈ ℤ<sup>Λ</sup> let $`\hat u_l=\sup_z\sum_mW_k(l,m)\|z_{l,m}\|^se^{s\sigma|(l,m)|}`$, the supremum over all members of the family z; thus ∑<sub>l</sub> 𝐠(l)û<sub>l</sub> ≤ U.

Consider a monomial $`e_\mu=e^{\mathrm iL\cdot\theta}y^m`$, μ = (L,m), of a component w<sub>ι</sub>, k = k(ι). It is a product of |μ| factors $`e^{\pm\mathrm i\theta_j}`$ or y<sub>j</sub>, j ∈ supp μ. In e<sub>μ</sub>∘T a factor $`e^{\pm\mathrm i\theta_j}`$ becomes $`e^{\pm\mathrm i\theta_j}(1+\eta_j^\pm)`$ and a factor y<sub>j</sub> becomes y<sub>j</sub>+b<sub>j</sub>. Expanding, e<sub>μ</sub>∘T is a sum over all subsets S of the set of factors, where in the factors belonging to S the summand with η<sup>±</sup><sub>j</sub> or b<sub>j</sub> is chosen; S = ∅ gives e<sub>μ</sub>. Let #S = q and expand the q chosen members of z into monomials (l<sub>1</sub>,m<sub>1</sub>), …, (l<sub>q</sub>,m<sub>q</sub>). The result is a monomial with first index L+l<sub>1</sub>+…+l<sub>q</sub>, whose support is contained in the union of supp μ and the supp(l<sub>i</sub>,m<sub>i</sub>); by (4.2), applied once for every i (the site of the i-th member of z lies in supp μ), its weight W<sub>k</sub> is at most $`W_k(\mu)\prod_iW_{k_i}(l_i,m_i)`$. There are $`\binom{|\mu|}q`$ sets S with q elements. Therefore

```math
|w\circ T|_\sigma\le\sum_{q\ge0}\sum_L\sum_{l_1,\dots,l_q}𝐠(L)\prod_i𝐠(l_i)\ \sup_\iota\sum_mW_{k(\iota)}(L,m)\|w_{\iota;L,m}\|^se^{s\sigma|(L,m)|}\binom{|(L,m)|}q\prod_i\hat u_{l_i}.
```

By $`\binom Nq\le(s\delta)^{-q}(1+s\delta)^N\le(s\delta)^{-q}e^{s\delta N}`$ this is at most $`\sum_{q\ge0}(U/(s\delta))^q|w|_{\sigma+\delta}`$. As U/(sδ) ≤ ½, the sum over q ≥ 0 is ≤ 2 and the sum over q ≥ 1, which bounds w∘T−w, is ≤ 2U/(sδ). For matrices replace sup<sub>ι</sub> ∑<sub>m</sub> by sup<sub>ι</sub> ∑<sub>ι′</sub> ∑<sub>m</sub> and W<sub>k(ι)</sub>(L,m) by W<sub>k(ι)</sub>(supp(L,m)∪{k(ι′)}). If the series depend on t, the powers of t are carried along as an additional summation index outside the suprema. ∎

**Lemma 4.2 (flows).** *Let c<sub>1</sub> = s/(4c<sub>s</sub>), 0 < δ ≤ 1, σ ≥ 0, and let X = (f<sub>k</sub>,h<sub>k</sub>)<sub>k∈Λ</sub> be a family with |X|<sub>σ+δ</sub> ≤ c<sub>1</sub>δ. Then for |t| ≤ 1 the flow of θ̇<sub>k</sub> = f<sub>k</sub>, ẏ<sub>k</sub> = h<sub>k</sub> is defined on D<sub>σ</sub> with values in D<sub>σ+δ</sub>, and equals T<sub>t</sub> = (θ+a(t),y+b(t)) with power series a, b in t and |(a,b)|<sub>σ</sub> ≤ 2|X|<sub>σ+δ</sub> (including the sum over the powers of t). If X is real, T<sub>t</sub> maps real points to real points for real t.*

*Proof.* We look for a = ∑<sub>q≥1</sub> a<sup>[q]</sup> t<sup>q</sup>, b = ∑<sub>q≥1</sub> b<sup>[q]</sup> t<sup>q</sup> with $`\frac d{dt}(a,b)=X\circ T_t`$. The coefficient of t<sup>q</sup> in X∘T<sub>t</sub> depends only on a<sup>[q′]</sup>, b<sup>[q′]</sup>, q′ ≤ q; so $`(a,b)^{[q+1]}=\frac1{q+1}(X\circ T_t)^{[q]}`$ determines all coefficients recursively. Let u = 2|X|<sub>σ+δ</sub>; then c<sub>s</sub> u ≤ ½sδ. We claim $`\sum_{q\le n}|(a,b)^{[q]}|_\sigma\le u`$ for all n. For n = 0 this is trivial. If it holds for n, let T<sup>(n)</sup> be the substitution with the sums truncated at q ≤ n; then $`(X\circ T_t)^{[q]}=(X\circ T^{(n)})^{[q]}`$ for q ≤ n, and by (4.7) $`\sum_{q\le n}|(a,b)^{[q+1]}|_\sigma\le|X\circ T^{(n)}|_\sigma\le2|X|_{\sigma+\delta}=u`$. This proves the claim. On D<sub>σ</sub> and for |t| ≤ 1 we have $`|a_k|,|b_k|\le u^{1/s}\le u\le\delta/20`$, hence T<sub>t</sub>(D<sub>σ</sub>) ⊂ D<sub>σ+δ</sub> (e<sup>σ</sup>+δ/20 ≤ e<sup>σ+δ</sup>), and the series solve the equations. Reality is clear. ∎

**Lemma 4.3.** *There are absolute constants c<sub>2</sub> ∈ (0,1), C with the following property. Let 0 < δ ≤ 1, σ ≥ 0, σ+3δ ≤ 1, and let F be a real Hamiltonian with [[F]]<sub>σ+3δ</sub> ≤ c<sub>2</sub>δ<sup>2</sup>. Then for |t| ≤ 1 the flow φ<sup>t</sup> of (4.5) satisfies*

```math
|\varphi^t-\mathrm{id}|_{\sigma+\delta}\le\tfrac8\delta[\![F]\!]_{\sigma+3\delta},\qquad[\![G\circ\varphi^t-G]\!]_\sigma\le C\delta^{-3}[\![F]\!]_{\sigma+3\delta}\,[\![G]\!]_{\sigma+3\delta}\qquad(4.8)
```

*for every Hamiltonian G (both including the sum over the powers of t).*

*Proof.* Let c<sub>2</sub> = c<sub>1</sub>/8. By (4.6) $`|X_F|_{\sigma+2\delta}\le\frac4\delta[\![F]\!]_{\sigma+3\delta}\le c_1\delta`$. Lemma 4.2 (with σ+δ in place of σ) gives φ<sup>t</sup> = id+w(t) with $`|w|_{\sigma+\delta}\le u:=\frac8\delta[\![F]\!]_{\sigma+3\delta}`$, and $`c_su\le8c_sc_2\delta=\frac14s\delta`$. The same bound holds for w(−t).

φ<sup>t</sup> is symplectic, hence $`X_{G\circ\varphi^t}=(D\varphi^t)^{-1}(X_G\circ\varphi^t)`$, and $`(D\varphi^t)^{-1}=(D\varphi^{-t})\circ\varphi^t=1+𝖬`$ with 𝖬 = (Dw(−t))∘φ<sup>t</sup>. So

```math
X_{G\circ\varphi^t-G}=(X_G\circ\varphi^t-X_G)+𝖬\,(X_G\circ\varphi^t).
```

(φ<sup>−t</sup>∘φ<sup>t</sup> is defined on D<sub>σ</sub>, because φ<sup>t</sup>(D<sub>σ</sub>) ⊂ D<sub>σ+δ</sub> by Lemma 4.2.) By (4.7) and by (4.6) with 2δ in place of δ the first term has $`|\cdot|_\sigma\le\frac{2c_su}{s\delta}\cdot\frac2\delta[\![G]\!]_{\sigma+3\delta}\le C\delta^{-3}[\![F]\!]_{\sigma+3\delta}[\![G]\!]_{\sigma+3\delta}`$. For the second term: the derivative with respect to θ<sub>i</sub> or y<sub>i</sub> multiplies the coefficient of w<sub>ι</sub> at (l,m) by $`\mathrm il_i`$ or m<sub>i</sub>, and i ∈ supp(l,m); by the definition of |·|<sup>mat</sup>, $`\sum_i(|l_i|^s+m_i^s)\le|(l,m)|`$ and (4.4), $`|Dw|^{\rm mat}_{\sigma+\delta/2}\le\frac8\delta|w|_{\sigma+\delta}`$. Lemma 4.1 with δ/2 (note $`c_su\le\frac12s\cdot\frac\delta2`$) gives $`|𝖬|^{\rm mat}_\sigma\le\frac{16}\delta u`$, and $`|X_G\circ\varphi^t|_\sigma\le2|X_G|_{\sigma+\delta}\le\frac4\delta[\![G]\!]_{\sigma+3\delta}`$. Now (4.3) and the second inequality of (4.6) finish the proof. ∎

### 4.3 The numbers of the iteration and the boxes

As in [A, Section 3.1] let m<sub>0</sub> ∈ ℕ, $`m_{n+1}=\lceil\frac54m_n\rceil`$ and

```math
\chi_n=2^{-0.99m_n},\quad K_n=2^{m_n/2000},\quad\rho_n=2^{-5(m_{n+1}-m_n)},\quad\delta_n=2^{-n-5},\quad\sigma_n=\tfrac12+2^{-n-1}.
```

Then σ<sub>n</sub>−σ<sub>n+1</sub> = 8δ<sub>n</sub>, $`\frac54m_n\le m_{n+1}\le\frac54m_n+1`$ and

```math
m_n-m_0\ge\tfrac n4m_0,\qquad\sum_{k< n}m_k\ge4(m_n-m_0)-4n.\qquad(4.9)
```

For given absolute constants C, a > 0 there is m<sub>\*</sub> such that

```math
C2^{10n}\le2^{am_n}\ \text{ for all }n\ge0,\quad\text{if }m_0\ge m_*.\qquad(4.10)
```

This is used finitely often, with absolute constants C and a ≥ 5·10<sup>−4</sup>; "m<sub>0</sub> large" means m<sub>0</sub> ≥ m<sub>\*</sub> with a suitable absolute constant m<sub>\*</sub>.

*Boxes.* Let 0 < τ<sub>j</sub> ≤ 2<sup>−m<sub>0</sub></sup> (j ∈ Λ), v<sup>0</sup> ∈ ℝ<sup>Λ</sup>, $`B_0=\prod_j[v_j^0-\tau_j,v_j^0+\tau_j]`$, and let v be uniformly distributed in B<sub>0</sub>; ℙ, 𝔼 refer to this distribution. For n ≥ 0 let b<sub>n,j</sub> = τ<sub>j</sub> 2<sup>−i</sup>, where i ≥ 0 is the smallest integer with τ<sub>j</sub> 2<sup>−i</sup> ≤ 2<sup>−m<sub>n</sub></sup>, and

```math
g_{n,j}=\max(1,2^{-m_n}/\tau_j),\qquad g_n(l)=\max_{j\in\mathrm{supp}\,l}g_{n,j},\qquad p(l)=\max_{j\in\mathrm{supp}\,l}p_j\quad(l\ne0),\qquad g_n(0)=p(0)=1.
```

We have b<sub>0,j</sub> = τ<sub>j</sub> and

```math
b_{n,j}\le2^{-m_n},\qquad b_{n,j}^{-1}\le2\cdot2^{m_n}g_{n,j},\qquad(4.11)
```

(if i = 0 then $`b_{n,j}^{-1}=\tau_j^{-1}\le2^{m_n}g_{n,j}`$, and if i ≥ 1 then 2b<sub>n,j</sub> > 2<sup>−m<sub>n</sub></sup>). Divide $`[v_j^0-\tau_j,v_j^0+\tau_j]`$ into intervals of length 2b<sub>n,j</sub>; the products of these intervals are the *boxes of generation n*. Since b<sub>n,j</sub>/b<sub>n+1,j</sub> is a power of 2, the boxes of generation n+1 refine those of generation n. For almost every v let B<sub>n</sub>(v) be the box of generation n which contains v, and c<sub>n</sub>(v) its centre. Let 𝔉<sub>n</sub> be the finite σ-algebra generated by the boxes of generation n; given 𝔉<sub>n</sub>, v is uniformly distributed in B<sub>n</sub>(v).

*Quasi-norms of generation n.* For functions on a box B<sub>n</sub> of generation n we use (4.1) with B = B<sub>n</sub>, ϑ = 2<sup>−m<sub>n</sub></sup>, and denote this norm by ‖·‖<sub>n</sub>. The quasi-norms of Section 4.1 formed with ‖·‖<sub>n</sub> and with the weight 𝐠<sub>n</sub>(l) = p(l)g<sub>n</sub>(l) are denoted by |·|<sub>n,σ</sub>, [[·]]<sub>n,σ</sub>. ($`𝐠_n(l+l')\le𝐠_n(l)𝐠_n(l')`$, since supp(l+l′) ⊂ supp l∪supp l′ and all p<sub>j</sub>, g<sub>n,j</sub> ≥ 1.) If B<sub>n+1</sub> ⊂ B<sub>n</sub>, then for the restriction to B<sub>n+1</sub>

```math
\|f\|_{n+1}\le\|f\|_n,\qquad g_{n+1}\le g_n,\qquad[\![F]\!]_{n+1,\sigma}\le[\![F]\!]_{n,\sigma}.\qquad(4.12)
```

Finally, for all l ≠ 0,

```math
𝐠_{n+1}(l)\,\min\{1,\,8\cdot2^{m_n}\chi_{n+1}g_n(l)\}\le8\cdot2^{m_n}\chi_{n+1}\,𝐠_n(l).\qquad(4.13)
```

*Proof.* Divide by p(l). Let τ = min<sub>supp l</sub> τ<sub>j</sub>, so $`g_n(l)=\max(1,2^{-m_n}/\tau)`$. If τ ≥ 2<sup>−m<sub>n+1</sub></sup> then g<sub>n+1</sub>(l) = 1 and the inequality is trivial. Otherwise $`g_{n+1}(l)=2^{-m_{n+1}}/\tau=2^{m_n-m_{n+1}}g_n(l)`$ and $`2^{-m_{n+1}}\le\chi_{n+1}`$. ∎

**Lemma 4.4.** *Let B<sub>n</sub> be a box of generation n, and let ω: B<sub>n</sub> → ℝ<sup>Λ</sup> be C<sup>1</sup> with $`\sum_{i\in\Lambda}\sup_{B_n}|\partial_{v_i}(\omega_j-v_j)|\le\frac12`$ for every j ∈ Λ.*

*(a) Let m<sub>0</sub> be large, B<sub>n+1</sub> ⊂ B<sub>n</sub> a box of generation n+1 with centre c, and 0 < |l| ≤ K<sub>n+1</sub>. Then $`|l\cdot\omega(v)-l\cdot\omega(c)|\le\frac12\chi_{n+1}`$ on B<sub>n+1</sub>. If |l·ω(c)| ≥ χ<sub>n+1</sub>, then $`\|(l\cdot\omega)^{-1}\|_{n+1}\le3\chi_{n+1}^{-1}`$.*

*(b) If v is uniformly distributed in B<sub>n</sub>, then for all l ≠ 0 and χ > 0*

```math
ℙ\bigl(|l\cdot\omega(v)|\le\chi\bigr)\le\frac{2\chi}{\min_{j\in\mathrm{supp}\,l}b_{n,j}}\le4\cdot2^{m_n}g_n(l)\,\chi .
```

*Proof.* (a) $`\sum_i\sup|\partial_i(l\cdot\omega)|\le\frac32|l|`$, and $`|v_i-c_i|\le b_{n+1,i}\le2^{-m_{n+1}}`$. So the difference is at most $`\frac32K_{n+1}2^{-m_{n+1}}\le\frac1{12}\chi_{n+1}`$ for m<sub>0</sub> large. In the second case |l·ω| ≥ ½χ<sub>n+1</sub> on B<sub>n+1</sub>, and $`\|(l\cdot\omega)^{-1}\|_{n+1}\le2\chi_{n+1}^{-1}+2^{-m_{n+1}}\cdot\frac32K_{n+1}\cdot4\chi_{n+1}^{-2}\le3\chi_{n+1}^{-1}`$.

(b) Let e = (sgn l<sub>j</sub>)<sub>j</sub>, sgn 0 = 0. Along the lines w+te we have $`\frac d{dt}\,l\cdot\omega=\sum_jl_je_j+\sum_jl_j\sum_ie_i\partial_i(\omega_j-v_j)\ge|l|-\frac12|l|=\frac12|l|`$. So the set of t with w+te ∈ B<sub>n</sub> and |l·ω(w+te)| ≤ χ is contained in an interval of length 4χ/|l|. We parametrise B<sub>n</sub> by the points w of the part of the boundary where the direction e enters B<sub>n</sub>, and by t ≥ 0: dv = |e·ν(w)| dS(w) dt with the unit normal ν. This part of the boundary consists of one face orthogonal to the j-th axis for every j ∈ supp l; there |e·ν| = 1, and the area of the face is vol(B<sub>n</sub>)/(2b<sub>n,j</sub>). Hence the probability is at most $`\frac{4\chi}{|l|}\sum_{j\in\mathrm{supp}\,l}\frac1{2b_{n,j}}\le\frac{2\chi\,\#\mathrm{supp}\,l}{|l|\min b_{n,j}}`$. Use # supp l ≤ |l| and (4.11). ∎

### 4.4 The theorem

For families A = (A<sub>k</sub>)<sub>k∈Λ</sub> of functions $`A_k(\theta)=\sum_lA_{k,l}e^{\mathrm il\cdot\theta}`$ let

```math
|A|^\circ_\sigma=\sum_lp(l)\,\sup_{k\in\Lambda}\max_{j\in\mathrm{supp}\,l\cup\{k\}}\Bigl(\frac{I_k}{I_j}\Bigr)^{s/2}|A_{k,l}|^s\,e^{s\sigma|l|}.
```

**Theorem 2.** *There is an absolute constant m<sub>\*</sub> with the following property. Let Λ be finite, I<sub>j</sub> > 0, p<sub>j</sub> ≥ 1, m<sub>0</sub> ≥ m<sub>\*</sub>, 0 < τ<sub>j</sub> ≤ 2<sup>−m<sub>0</sub></sup> (j ∈ Λ), v<sup>0</sup> ∈ ℝ<sup>Λ</sup>, and let v be uniformly distributed in B<sub>0</sub>. Let*

```math
H_0=\sum_{j\in\Lambda}\omega_j^{(0)}(v)I_jy_j+R_0+Q_0,\qquad\omega_j^{(0)}(v)=e_j+v_j+\zeta_j(v),\quad e_j\inℝ,
```

*be a real series in (θ,y) with coefficients in C<sup>1</sup>(B<sub>0</sub>), R<sub>0</sub> of degree ≤ 1 in y and without constant term, Q<sub>0</sub> containing only monomials of degree ≥ 2 in y, and assume*

* *(H1) $`\sum_{i\in\Lambda}\sup_{B_0}|\partial_{v_i}\zeta_j|\le\frac14`$ for all j ∈ Λ;*
* *(H2) $`[\![R_0]\!]_{0,1}\le2^{-m_0/2}`$;*
* *(H3) $`[\![Q_0]\!]_{0,1}\le2^{-0.4m_0}`$.*

*Then there is a Borel set G ⊂ B<sub>0</sub> with ℙ(G) ≥ 1−2<sup>−0.07m<sub>0</sub></sup>, such that for every v ∈ G there are ω = ω(v) ∈ ℝ<sup>Λ</sup> and real analytic A, B: 𝕋<sup>Λ</sup> → ℝ<sup>Λ</sup>, such that with 𝐊(θ) = (θ+A(θ),B(θ)):*

*(a) for every θ ∈ 𝕋<sup>Λ</sup> the function t ↦ 𝐊(θ+tω), t ∈ ℝ, is a solution of the equations (4.5) of H<sub>0</sub> at the parameter value v;*

*(b) $`|A|^\circ_{1/2}\le2^{-0.2m_0}`$ and $`|B|^\circ_{1/2}\le2^{-0.2m_0}`$;*

*(c) $`|\omega_j-\omega_j^{(0)}(v)|\le3\cdot2^{-5m_0}`$ for all j ∈ Λ;*

*(d) ω is a Borel function of v ∈ G; if l ∈ ℤ<sup>Λ</sup>∖{0} and n ≥ 0 are such that (with the numbers m<sub>n</sub> of Section 4.3) |l| ≤ 2<sup>m<sub>n</sub></sup> and $`2^{-m_n}\le\min_{\mathrm{supp}\,l}\tau_j`$, then $`ℙ\bigl(v\in G,\ |l\cdot\omega(v)|\le2^{-2m_n}\bigr)\le8\cdot2^{-m_n}`$;*

*(e) the one-form $`\alpha_0=\sum_kI_ky_kd\theta_k`$ satisfies ∫<sub>γ</sub> 𝐊<sup>\*</sup> α<sub>0</sub> = 0 for every piecewise C<sup>1</sup> closed curve γ in 𝕋<sup>Λ</sup>.*

All constants are independent of Λ, I, p, τ and e<sub>j</sub>. In (H2), (H3) the weight is $`𝐠_0(l)=\max_{\mathrm{supp}\,l}p_j\cdot\max_{\mathrm{supp}\,l}\max(1,2^{-m_0}/\tau_j)`$, and the coefficients are measured in $`\|f\|_0=\sup_{B_0}|f|+2^{-m_0}\sum_i\sup_{B_0}|\partial_{v_i}f|`$.

### 4.5 Proof of Theorem 2: the inductive construction

Put G<sub>−1</sub> = B<sub>0</sub>. For n = 0, 1, 2, … we construct for every box B<sub>n</sub> ⊂ G<sub>n−1</sub> of generation n a real Hamiltonian

```math
H_n=N_n+R_n+Q_n,\qquad N_n=\sum_j\omega_j^{(n)}(v)I_jy_j\qquad(v\in B_n),
```

with coefficients in C<sup>1</sup>(B<sub>n</sub>), R<sub>n</sub> of degree ≤ 1 in y and without constant term, Q<sub>n</sub> containing only monomials of degree ≥ 2 in y, and

```math
\omega_j^{(n)}=\omega_j^{(0)}+\sum_{k< n}\eta_j^{(k)},\qquad\eta_j^{(k)}=I_j^{-1}(R_k)_{(0,𝐞_j)},\qquad(4.14)
```

𝐞<sub>j</sub> the unit vector (η<sub>j</sub><sup>(k)</sup> is a function on the box B<sub>k</sub> ⊃ B<sub>n</sub>). Put

```math
r_n=[\![R_n]\!]_{n,\sigma_n},\quad q_n=[\![Q_n]\!]_{n,\sigma_n},\quad G_n=\{v\in G_{n-1}:r_n\le2^{-0.4m_n},\ q_n\le2^{-0.4m_n}\}.
```

r<sub>n</sub>, q<sub>n</sub> are constant on the boxes of generation n; G<sub>n</sub> is a union of such boxes. For n = 0 the Hamiltonian is given and G<sub>0</sub> = B<sub>0</sub> by (H2), (H3).

*Frequencies.* Let B<sub>n</sub> ⊂ G<sub>n−1</sub> and k < n. By the definition of [[R<sub>k</sub>]] (term l = 0, m = 𝐞<sub>j</sub>) ‖η<sub>j</sub><sup>(k)</sup>‖<sub>k</sub><sup>s</sup> ≤ r<sub>k</sub>, so

```math
\sup_{B_n}|\eta_j^{(k)}|\le r_k^{10}\le2^{-4m_k},\qquad\sum_i\sup_{B_n}|\partial_{v_i}\eta_j^{(k)}|\le2^{m_k}r_k^{10}\le2^{-3m_k}.\qquad(4.15)
```

With (H1) it follows that $`\sum_i\sup_{B_n}|\partial_{v_i}(\omega_j^{(n)}-v_j)|\le\frac14+\sum_k2^{-3m_k}\le\frac12`$ for all j. So Lemma 4.4 applies to ω<sup>(n)</sup> on B<sub>n</sub>.

*Decision.* Let B<sub>n</sub> ⊂ G<sub>n</sub>, and let B<sub>n+1</sub> ⊂ B<sub>n</sub> be a box of generation n+1 with centre c<sub>n+1</sub>. By (4.12) the restrictions of R<sub>n</sub>, Q<sub>n</sub> to v ∈ B<sub>n+1</sub> satisfy

```math
[\![R_n]\!]_{n+1,\sigma_n}\le r_n,\qquad[\![Q_n]\!]_{n+1,\sigma_n}\le q_n,\qquad r_n,q_n\le2^{-0.4m_n}.\qquad(4.16)
```

Let ℬ = ℬ(B<sub>n+1</sub>) be the set of all l ≠ 0 with |l| > K<sub>n+1</sub> or $`|l\cdot\omega^{(n)}(c_{n+1})|<\chi_{n+1}`$. Decompose R<sub>n</sub> = Z+X+Y: Z consists of the monomials with l = 0, X of those with l ∈ ℬ, Y of the others. Z, X, Y are real, because ℬ = −ℬ. The terms X are postponed.

*Transformation.* Let $`F=F_n=\sum_{l,m}Y_{l,m}e^{\mathrm il\cdot\theta}y^m/(\mathrm il\cdot\omega^{(n)}(v))`$. It is real, and by Lemma 4.4(a)

```math
\sum_j\omega_j^{(n)}\partial_{\theta_j}F=Y,\qquad[\![F]\!]_{n+1,\sigma_n}\le3^s\chi_{n+1}^{-s}r_n\le2^{-0.27m_n},\qquad(4.17)
```

since $`\chi_{n+1}^{-s}=2^{0.099m_{n+1}}\le2^{0.12375m_n+0.1}`$ and by (4.10). By (4.10) also $`[\![F]\!]_{n+1,\sigma_n}\le c_2\delta_n^2`$. So Lemma 4.3 applies with δ = δ<sub>n</sub>, σ = σ<sub>n</sub>−3δ<sub>n</sub>. Let φ = φ<sub>F</sub><sup>1</sup>. As $`\{N_n,F\}=-\sum_j\omega_j^{(n)}\partial_{\theta_j}F=-Y`$, we have $`N_n\circ\varphi=N_n-\int_0^1Y\circ\varphi_F^tdt`$ and

```math
H_n\circ\varphi=N_n+Z+X+Q_n+E,\qquad E=\bigl[(R_n+Q_n)\circ\varphi-(R_n+Q_n)\bigr]-\int_0^1(Y\circ\varphi_F^t-Y)\,dt .
```

By (4.8), (4.16), (4.17) and (4.10)

```math
[\![E]\!]_{n+1,\sigma_n-3\delta_n}\le C\delta_n^{-3}\chi_{n+1}^{-s}r_n(2r_n+q_n)\le2^{-0.27m_n}r_n.\qquad(4.18)
```

*Rescaling.* For 0 < ρ ≤ 1 let $`(S_\rho f)(\theta,y)=\rho^{-1}f(\theta,\rho y)`$; a monomial of degree q in y is multiplied by ρ<sup>q−1</sup>. If (θ(t),ρy(t)) solves the equations (4.5) of a Hamiltonian H, then (θ(t),y(t)) solves those of S<sub>ρ</sub> H, and conversely. We define H<sub>n+1</sub> as S<sub>ρ<sub>n</sub></sub>(H<sub>n</sub>∘φ) without the constant term (a function of v only). The part $`Z=\sum_j\eta_j^{(n)}I_jy_j`$ is added to N<sub>n</sub>; this is (4.14) for n+1. Let E = E′+E″, E′ of degree ≤ 1, E″ of degree ≥ 2 in y. Then $`R_{n+1}=S_{\rho_n}(X+E')`$ (without constant term), $`Q_{n+1}=S_{\rho_n}(Q_n+E'')`$, and, since σ<sub>n+1</sub> ≤ σ<sub>n</sub>−3δ<sub>n</sub>,

```math
r_{n+1}\le\rho_n^{-s}\bigl([\![X]\!]_{n+1,\sigma_{n+1}}+2^{-0.27m_n}r_n\bigr),\qquad q_{n+1}\le\rho_n^s\bigl(q_n+2^{-0.27m_n}r_n\bigr).\qquad(4.19)
```

As $`\rho_n^s=2^{-(m_{n+1}-m_n)/2}`$ and m<sub>n+1</sub>−m<sub>n</sub> ≥ m<sub>0</sub>/4, the second inequality gives

```math
q_{n+1}\le2\cdot2^{-0.4m_n-0.5(m_{n+1}-m_n)}=2\cdot2^{-0.1(m_{n+1}-m_n)}2^{-0.4m_{n+1}}\le2^{-0.4m_{n+1}}.\qquad(4.20)
```

### 4.6 The postponed terms and the measure of the good set

Write X = X<sub>1</sub>+X<sub>2</sub>, X<sub>2</sub> the part with |l| > K<sub>n+1</sub>. Then $`[\![X_2]\!]_{n+1,\sigma_{n+1}}\le e^{-s\delta_nK_{n+1}}r_n\le2^{-0.27m_n}r_n`$, because m<sub>n</sub> ≤ sδ<sub>n</sub> K<sub>n+1</sub> for m<sub>0</sub> large. (Indeed $`m_n\le C2^{10^{-4}m_n}`$, so $`m_n/(s\delta_n)=320\cdot2^nm_n\le C2^n2^{10^{-4}m_n}\le2^{m_n/1600}\le K_{n+1}`$ by (4.10) with a = 1/1600−10<sup>−4</sup>. Of all conditions "m<sub>0</sub> large" this is the most restrictive one.) To X<sub>1</sub> belong the l with 0 < |l| ≤ K<sub>n+1</sub> and $`|l\cdot\omega^{(n)}(c_{n+1})|<\chi_{n+1}`$. For such l, |l·ω<sup>(n)</sup>(v)| < 2χ<sub>n+1</sub> for all v ∈ B<sub>n+1</sub> by Lemma 4.4(a). Therefore, on a box B<sub>n</sub> ⊂ G<sub>n</sub>, Lemma 4.4(b) with 2χ<sub>n+1</sub> in place of χ gives

```math
ℙ\bigl(l\inℬ(B_{n+1}(v))\mid𝔉_n\bigr)\le8\cdot2^{m_n}\chi_{n+1}\,g_n(l)\qquad(0<|l|\le K_{n+1}).\qquad(4.21)
```

For l ∈ ℤ<sup>Λ</sup> let $`x_l=\sup_k\sum_{m:(l,m)\ni k}I_k^{-s}W_k(l,m)\|(R_n)_{l,m}\|_n^se^{s\sigma_n|(l,m)|}`$, so that r<sub>n</sub> = ∑<sub>l</sub> 𝐠<sub>n</sub>(l)x<sub>l</sub>. The numbers x<sub>l</sub> are 𝔉<sub>n</sub>-measurable, and by ‖·‖<sub>n+1</sub>≤ ‖·‖<sub>n</sub>

```math
[\![X_1]\!]_{n+1,\sigma_n}\le\sum_{0<|l|\le K_{n+1}}𝟏_{\{l\inℬ(B_{n+1}(v))\}}\,𝐠_{n+1}(l)\,x_l .
```

We take the conditional expectation term by term, and use (4.21) and (4.13): on G<sub>n</sub>

```math
𝔼\bigl([\![X_1]\!]_{n+1,\sigma_n}\mid𝔉_n\bigr)\le\sum_{l\neq0}𝐠_{n+1}(l)\min\{1,8\cdot2^{m_n}\chi_{n+1}g_n(l)\}\,x_l\le8\cdot2^{m_n}\chi_{n+1}\,r_n\le8\cdot2^{-0.2375m_n}r_n,\qquad(4.22)
```

because 0.99m<sub>n+1</sub> ≥ 1.2375m<sub>n</sub>. (Here it is essential that the supremum over k stands inside the sum over l.)

Put r<sub>n+1</sub> = 0 outside G<sub>n</sub>. By (4.19), (4.22) and $`\rho_n^{-s}=2^{(m_{n+1}-m_n)/2}\le2^{0.125m_n+0.5}`$, on G<sub>n</sub>

```math
𝔼(r_{n+1}\mid𝔉_n)\le2^{0.125m_n+0.5}\bigl(8\cdot2^{-0.2375m_n}+2\cdot2^{-0.27m_n}\bigr)r_n\le2^{-0.11m_n}r_n .
```

Hence $`𝔼(r_{n+1}𝟏_{G_n})\le2^{-0.11m_n}𝔼(r_n𝟏_{G_{n-1}})`$ for all n ≥ 0, and by (4.9), (H2)

```math
𝔼(r_n𝟏_{G_{n-1}})\le2^{-0.44(m_n-m_0)+0.44n}2^{-0.5m_0}\le2^{-0.43(m_n-m_0)-0.5m_0}=2^{-0.43m_n-0.07m_0}
```

(for m<sub>0</sub> ≥ 176, as m<sub>n</sub>−m<sub>0</sub> ≥ nm<sub>0</sub>/4). By (4.20) $`G_{n-1}\setminus G_n=\{v\in G_{n-1}:r_n>2^{-0.4m_n}\}`$ for n ≥ 1, so by Markov's inequality $`ℙ(G_{n-1}\setminus G_n)\le2^{-0.03m_n-0.07m_0}`$. Let G be the intersection of all G<sub>n</sub> without the points on the boundaries of boxes. Then $`ℙ(B_0\setminus G)\le2^{-0.07m_0}\sum_{n\ge1}2^{-0.03m_n}\le2^{-0.07m_0}`$.

### 4.7 The torus

Let v ∈ G. We insert the value v of the parameters everywhere. For families w = (w<sub>k</sub>)<sub>k∈Λ</sub> of series in (θ,y) with numerical coefficients let |w|<sub>σ</sub><sup>∘</sup> be the quasi-norm of Section 4.1 with 𝐠 = p; it extends the definition in Section 4.4. Since 𝐠<sub>n</sub> ≥ p and |f(v)| ≤ ‖f‖<sub>n</sub>, we have |w|<sup>∘</sup><sub>σ</sub> ≤ |w|<sub>n,σ</sub> for families defined on B<sub>n</sub>(v). Lemma 4.1 holds for |·|<sup>∘</sup>.

*Convergence.* Let $`\Phi_n=\varphi^1_{F_n}=\mathrm{id}+(a^{(n)},b^{(n)})`$. By (4.8), (4.17), (4.10)

```math
|(a^{(n)},b^{(n)})|^\circ_{\sigma_n-2\delta_n}\le\tfrac8{\delta_n}2^{-0.27m_n}\le f_n:=2^{-0.25m_n}.
```

Let 𝒟<sub>n</sub>(θ,y) = (θ,ρ<sub>n</sub> y), Ψ<sub>0</sub> = id, Ψ<sub>n+1</sub> = Ψ<sub>n</sub>∘Φ<sub>n</sub>∘𝒟<sub>n</sub>. By Lemma 4.2, $`\Phi_n𝒟_n(D_{\sigma_{n+1}})\subset\Phi_n(D_{\sigma_{n+1}})\subset D_{\sigma_n}`$; so Ψ<sub>n</sub> is defined on D<sub>σ<sub>n</sub></sub>, and by Section 4.5 it maps solutions of the equations of H<sub>n</sub> to solutions of the equations of H<sub>0</sub>. Write $`\Psi_n(\theta,y)=(\theta+A^{(n)},P_ny+B^{(n)})`$, P<sub>n</sub> = ∏<sub>i\<n</sub> ρ<sub>i</sub>. Then

```math
A^{(n+1)}=(a^{(n)}+A^{(n)}\circ\Phi_n)\circ𝒟_n,\qquad B^{(n+1)}=(P_nb^{(n)}+B^{(n)}\circ\Phi_n)\circ𝒟_n .
```

Composition with 𝒟<sub>n</sub> does not increase |·|<sup>∘</sup><sub>σ</sub>. By Lemma 4.1 with δ = δ<sub>n</sub>, σ = σ<sub>n+1</sub> (note c<sub>s</sub> f<sub>n</sub> ≤ ½sδ<sub>n</sub>), $`|A^{(n)}\circ\Phi_n|^\circ_{\sigma_{n+1}}\le(1+Cf_n/\delta_n)|A^{(n)}|^\circ_{\sigma_n}`$. As ∏<sub>n</sub> (1+Cf<sub>n</sub>/δ<sub>n</sub>) ≤ 2 for m<sub>0</sub> large, we obtain by induction

```math
|A^{(n)}|^\circ_{\sigma_n},\ |B^{(n)}|^\circ_{\sigma_n}\le2\sum_{i< n}f_i\le2^{-0.2m_0}.\qquad(4.23)
```

Let 𝐊<sub>n</sub>(θ) = Ψ<sub>n</sub>(θ,0). As 𝒟<sub>n</sub>(θ,0) = (θ,0), $`A^{(n+1)}(\theta,0)-A^{(n)}(\theta,0)=a^{(n)}(\theta,0)+(A^{(n)}\circ\Phi_n-A^{(n)})(\theta,0)`$, and similarly for B. By Lemma 4.1 the |·|<sup>∘</sup><sub>σ<sub>n+1</sub></sub> of these differences are at most f<sub>n</sub>+Cf<sub>n</sub>/δ<sub>n</sub>, which is summable. Hence 𝐊<sub>n</sub> → 𝐊 = (θ+A(θ),B(θ)) uniformly on {|Im θ<sub>j</sub>| ≤ ½}, the Fourier coefficients converge, and (b) follows from (4.23) and Fatou's lemma, because σ<sub>n</sub> ≥ ½.

*Dynamics.* By (4.15) ω<sup>(n)</sup>(v) converges to some ω, and

```math
|\omega_j-\omega_j^{(n)}(v)|\le\sum_{k\ge n}r_k^{10}\le2\cdot2^{-4m_n}\qquad(n\ge0).\qquad(4.24)
```

Moreover $`|\omega_j-\omega_j^{(0)}(v)|\le r_0^{10}+\sum_{k\ge1}2^{-4m_k}\le2^{-5m_0}+2\cdot2^{-4m_1}\le3\cdot2^{-5m_0}`$, which is (c). For real θ and |y|<sub>∞</sub> ≤ 1 we have at the parameter v, since n<sup>s</sup> ≤ e<sup>sσn</sup> for σ ≥ ½,

```math
|I_j^{-1}\partial_{y_j}R_n|,\ |I_j^{-1}\partial_{\theta_j}R_n|\le r_n^{10},\qquad|I_j^{-1}\partial_{y_j}Q_n|\le q_n^{10}|y|_\infty,\quad|I_j^{-1}\partial_{\theta_j}Q_n|\le q_n^{10}|y|_\infty^2 .
```

Let θ<sup>0</sup> ∈ 𝕋<sup>Λ</sup>, T > 0, and let (θ<sub>n</sub>(t),y<sub>n</sub>(t)) be the solution of the equations of H<sub>n</sub> with initial value (θ<sup>0</sup>,0). As long as |y<sub>n</sub>|<sub>∞</sub> ≤ 1 we have $`|\dot y_n|_\infty\le r_n^{10}+|y_n|_\infty^2`$ and $`|\dot\theta_n-\omega^{(n)}|_\infty\le r_n^{10}+|y_n|_\infty`$. If r<sub>n</sub> > 0 and n is so large that 4T<sup>2</sup>r<sub>n</sub><sup>10</sup> < 1 and 2T r<sub>n</sub><sup>10</sup> < 1, it follows that |y<sub>n</sub>(t)|<sub>∞</sub> ≤ 2T r<sub>n</sub><sup>10</sup> for |t| ≤ T (as long as this holds, $`|y_n(t)|_\infty\le T(r_n^{10}+4T^2r_n^{20})<2Tr_n^{10}`$); in particular the solution exists on [−T,T]. If r<sub>n</sub> = 0, then y<sub>n</sub> = 0. So y<sub>n</sub>(t) → 0 and θ<sub>n</sub>(t)−θ<sup>0</sup>−tω<sup>(n)</sup> → 0 uniformly on [−T,T]. By (4.23) and Cauchy's estimate the maps Ψ<sub>n</sub> are Lipschitz continuous on the set of real θ, y with |y|<sub>∞</sub> ≤ 1, with a constant independent of n. Hence $`\Psi_n(\theta_n(t),y_n(t))\to𝐊(\theta^0+t\omega)`$ uniformly on [−T,T]. The left hand sides are solutions of the equations of H<sub>0</sub>; so is the limit. This proves (a).

*Divisors.* The map v ↦ ω(v) is Borel measurable on G, because it is the limit of the maps v ↦ ω<sup>(n)</sup>(v), which are continuous in the interior of each box of generation n. Let l, n be as in (d). If v ∈ G and |l·ω(v)| ≤ 2<sup>−2m<sub>n</sub></sup>, then $`|l\cdot\omega^{(n)}(v)|\le2^{-2m_n}+2|l|2^{-4m_n}\le2\cdot2^{-2m_n}`$ by (4.24). Since G ⊂ G<sub>n</sub> and g<sub>n</sub>(l) = 1, Lemma 4.4(b) on the boxes B<sub>n</sub> ⊂ G<sub>n</sub> shows that the probability is at most $`4\cdot2^{m_n}\cdot2\cdot2^{-2m_n}`$. This is (d). (Consequently, for almost every v ∈ G every l ≠ 0 is postponed only finitely often in Section 4.5: by (d) l·ω(v) ≠ 0 almost surely, and then |l·ω<sup>(n)</sup>(v)| > 2χ<sub>n+1</sub> and |l| ≤ K<sub>n+1</sub> for all large n. This remark is not used.)

*Exactness.* Let $`\alpha_0=\sum_kI_ky_kd\theta_k`$. The flow φ<sup>t</sup> of (4.5) for a Hamiltonian F which is 2π-periodic in all θ<sub>k</sub> satisfies (φ<sup>t</sup>)<sup>\*</sup> α<sub>0</sub> − α<sub>0</sub> = dS<sub>t</sub> with a function S<sub>t</sub> which is 2π-periodic in θ, because the Lie derivative of α<sub>0</sub> along X<sub>F</sub> is $`d(\alpha_0(X_F))+\iota_{X_F}d\alpha_0=d(\alpha_0(X_F))-dF`$. (With $`d\alpha_0=\sum_kI_kdy_k\wedge d\theta_k`$ and (4.5), $`\iota_{X_F}d\alpha_0=\sum_kI_k(\dot y_kd\theta_k-\dot\theta_kdy_k)=-dF`$.) Also 𝒟<sub>n</sub><sup>\*</sup> α<sub>0</sub> = ρ<sub>n</sub> α<sub>0</sub>. By induction $`\Psi_n^*\alpha_0=P_n\alpha_0+dS^{(n)}`$, S<sup>(n)</sup> periodic in θ. Since α<sub>0</sub> vanishes on {y = 0}, ∫<sub>γ</sub> 𝐊<sub>n</sub><sup>\*</sup> α<sub>0</sub> = 0 for every piecewise C<sup>1</sup> closed curve γ. The maps 𝐊<sub>n</sub> converge uniformly on a complex neighbourhood of 𝕋<sup>Λ</sup>, hence together with their derivatives on 𝕋<sup>Λ</sup>; this gives (e). Theorem 2 is proved. ∎

## 5. The truncated systems

Let the assumptions of Theorem 1 hold. C denotes constants which depend only on K, M, c<sub>0</sub>, p<sub>max</sub>, in particular not on N, μ, V<sub>1</sub>, (κ<sub>i</sub>), (I<sub>j</sub>); "|μ| small" means |μ| ≤ μ<sub>0</sub> with such a constant. We fix R = 2<sup>30</sup> and ς = 2<sup>−12</sup>.

### 5.1 Verification of the hypotheses of Theorem 2

Let N ≥ 1, Λ = {1,…,N} and

```math
H^{(N)}(q,\bar q)=\sum_{j\le N}\lambda_j^{(N)}|q_j|^2+P^{(N)}(q,\bar q).\qquad(5.1)
```

By Lemma 2.1(a) the condition (3.5) holds on 𝒱 = 𝒱<sub>N</sub>, and by Lemma 2.2 $`|P^{(N)}|_{3,e^{3M+3}R}\le C|\mu|`$. So for |μ| small Proposition 3.3 applies: $`H^{(N)}\circ\Xi=\sum_j\lambda_j^{(N)}|q_j|^2+P'`$, where (3.6), (3.7) hold with ϵ ≤ C|μ|.

*Action–angle variables.* Put

```math
q_j=I_j^{1/2}(1+\varsigma y_j)^{1/2}e^{-\mathrm i\theta_j},\qquad\bar q_j=I_j^{1/2}(1+\varsigma y_j)^{1/2}e^{\mathrm i\theta_j}.\qquad(5.2)
```

The equations $`\mathrm i\dot q_j=\partial_{\bar q_j}ℋ`$ become $`\dot\theta_j=\partialℋ/\partial(|q_j|^2)=(\varsigma I_j)^{-1}\partial_{y_j}ℋ`$, $`\dot y_j=-(\varsigma I_j)^{-1}\partial_{\theta_j}ℋ`$. So they are the equations (4.5) of the Hamiltonian ς<sup>−1</sup>ℋ(q(θ,y)). Without the constant term this Hamiltonian is, for ℋ = H<sup>(N)</sup>∘Ξ,

```math
H_0=\sum_j\omega_j^{(0)}I_jy_j+R_0+Q_0,\qquad\omega_j^{(0)}=\lambda_j^{(N)}(v)=j^2+v_j+\zeta_j(v),\qquad(5.3)
```

where R<sub>0</sub> and Q<sub>0</sub> are the parts of degree ≤ 1 and ≥ 2 in y of ς<sup>−1</sup>P′(q(θ,y)). By Lemma 2.1(a) (H1) holds, with e<sub>j</sub> = j<sup>2</sup>.

*Boxes.* Let m<sub>0</sub> ∈ ℕ (to be chosen in (5.7)). If κ<sub>i</sub> ≤ 2<sup>−m<sub>0</sub></sup>, put τ<sub>i</sub> = κ<sub>i</sub>. Otherwise divide [−κ<sub>i</sub>,κ<sub>i</sub>] into 2<sup>h<sub>i</sub></sup> equal intervals, whose half-length τ<sub>i</sub> satisfies $`2^{-m_0-1}<\tau_i\le2^{-m_0}`$. This gives a partition of 𝒱<sub>N</sub> into boxes B<sub>0</sub> as in Section 4.3. Since κ<sub>i</sub> ≥ c<sub>0</sub>i<sup>−K</sup>,

```math
g_{0,i}=\max(1,2^{-m_0}/\tau_i)\le\max(2,1/c_0)\,i^K\qquad\text{for every }m_0\inℕ .\qquad(5.4)
```

Let p<sub>j</sub> = j. Then $`𝐠_0(l)\le C\max_{i\in\mathrm{supp}\,l}i^{K+1}`$ for l ≠ 0 and 𝐠<sub>0</sub>(0) = 1.

**Lemma 5.1.** *For every m<sub>0</sub> ∈ ℕ and on each of the corresponding boxes $`[\![\varsigma^{-1}P'(q(\theta,y))]\!]_{0,1}\le C_2|\mu|^s`$, where C<sub>2</sub> depends on K, M, c<sub>0</sub>, p<sub>max</sub> only, in particular not on m<sub>0</sub>.*

*Proof.* *Step 1: monomials.* For λ = (α,β) we have $`q^\lambda=\prod_jI_j^{d_j/2}(1+\varsigma y_j)^{d_j/2}\,e^{\mathrm il(\lambda)\cdot\theta}`$ with l(λ) = β−α. It is a sum of monomials with l = l(λ), supp(l,m) ⊂ supp λ, |l| ≤ |λ|. Let $`\Gamma(f)=\sum_m|f_m|^s(\varsigma e)^{sm}`$ for a power series f = ∑f<sub>m</sub> z<sup>m</sup>; Γ is submultiplicative, and $`\Gamma((1+z)^{1/2})\le\sum_m(\varsigma e)^{sm}\le2`$, because $`(\varsigma e)^s=2^{-1.2}e^{0.1}<\frac12`$. So the sum over m of the s-th powers of the moduli of the coefficients of $`\prod_j(1+\varsigma y_j)^{d_j/2}`$, multiplied by e<sup>s|m|</sup>, is at most 2<sup>|λ|</sup>. Let k ∈ supp λ. For all j ∈ supp λ we have $`I_k/I_j\le2(j/k)^M\le2(n_1(\lambda)/k)^M`$; hence $`W_k(l,m)\le2(n_1(\lambda)/k)^{Ms/2}`$. Further I<sub>k</sub><sup>−s</sup> ≤ 2k<sup>Ms</sup>, $`\prod_jI_j^{sd_j/2}\le\Pi(\lambda)^{-Ms/2}`$, and ‖·‖<sub>0</sub>≤ ‖·‖<sub>\*</sub>. Therefore

```math
[\![\varsigma^{-1}P'(q(\theta,y))]\!]_{0,1}\le C\sum_l𝐠_0(l)\sup_k\sum_{\lambda:\,l(\lambda)=l,\,\mathrm{supp}\,\lambda\ni k}(2e^s)^{|\lambda|}\Bigl(\frac k{n_1(\lambda)}\Bigr)^{Ms/2}t_\lambda^s,\qquad t_\lambda=\|P'_\lambda\|_*\,ℰ(\lambda)^{M/2},\qquad(5.5)
```

since $`k^{M}(n_1/k)^{M/2}\Pi^{-M/2}=(k/n_1)^{M/2}\,n_1^M\Pi^{-M/2}=(k/n_1)^{M/2}ℰ^{M/2}`$.

*Step 2: bounds for t<sub>λ</sub>.* The term with k = n<sub>1</sub>(λ) in the three norms in (3.6) gives

```math
t_\lambda\le C|\mu|R^{-|\lambda|},\qquad t_\lambda\le C|\mu|R^{-|\lambda|}\,ℰ(\lambda)^{(M-3)/2},\qquad t_\lambda\le C|\mu|R^{-|\lambda|}\,n_1(\lambda)^{-p_0}\ \text{ if }\lambda\text{ is nondiagonal}.\qquad(5.6)
```

(For the second one: $`n_1^3\|P'_\lambda\|_*\Pi^{-3/2}=\|P_\lambda'\|_*ℰ^{3/2}`$.)

*Step 3: nondiagonal monomials.* Let x = 40/(M−3) ∈ (0,1). Taking the geometric mean of the last two bounds in (5.6) with the weights x and 1−x, and using $`\frac{sx(M-3)}2=2`$ and $`sp_0(1-x)=\frac{M-43}{80}`$, we get

```math
t_\lambda^s\le C|\mu|^sR^{-s|\lambda|}\,n_1(\lambda)^{-(M-43)/80}\,ℰ(\lambda)^2=C|\mu|^sR^{-s|\lambda|}\,n_1(\lambda)^{4-(M-43)/80}\,\Pi(\lambda)^{-2}.
```

Since $`𝐠_0(l(\lambda))\le Cn_1(\lambda)^{K+1}`$ and $`\frac{M-43}{80}\ge K+5`$ by M ≥ 100(K+5), the nondiagonal monomials contribute to (5.5) at most

```math
C|\mu|^s\sum_\lambda(2e^sR^{-s})^{|\lambda|}\Pi(\lambda)^{-2}\le C|\mu|^s\prod_{j\ge1}(1-\tfrac12j^{-2})^{-2}\le C|\mu|^s,
```

because $`2e^sR^{-s}=2e^{0.1}/8<\frac12`$.

*Step 4: diagonal monomials.* Let λ = (𝐞<sub>a</sub>,𝐞<sub>a</sub>)+ϰ with a = n<sub>1</sub>(λ). Then l(λ) = l(ϰ) does not depend on a, ℰ(λ) = 1/Π(ϰ), 𝐠<sub>0</sub>(l(ϰ)) ≤ CΠ(ϰ)<sup>K+1</sup>, and by the second bound in (5.6) $`t_\lambda^s\le C|\mu|^sR^{-s|\lambda|}\Pi(\varkappa)^{-s(M-3)/2}`$. Let k ∈ supp λ. Either a = k, or k ∈ supp ϰ and a > k; in the second case $`\sum_{a>k}(k/a)^{Ms/2}\le k\le\Pi(\varkappa)`$, since Ms/2 ≥ 2. So the diagonal monomials contribute to (5.5) at most

```math
C|\mu|^s\sum_\varkappa(2e^sR^{-s})^{|\varkappa|}\,\Pi(\varkappa)^{K+1-s(M-3)/2}\,(1+\Pi(\varkappa))\le C|\mu|^s\sum_\varkappa2^{-|\varkappa|}\Pi(\varkappa)^{-2}\le C|\mu|^s,
```

because s(M−3)/2 ≥ K+4. (Here the order "∑<sub>l</sub> sup<sub>k</sub>" in the quasi-norm is essential: the supremum over k must not be replaced by a sum.) ∎

*Choice of m<sub>0</sub>.* Let m<sub>0</sub> be the largest integer with $`C_2|\mu|^s\le2^{-m_0/2}`$. For |μ| small we have m<sub>0</sub> ≥ m<sub>\*</sub>, (H2) and (H3) hold on every box B<sub>0</sub>, and

```math
2^{-m_0}\le C|\mu|^{1/5}.\qquad(5.7)
```

m<sub>0</sub> and the numbers τ<sub>i</sub> do not depend on N.

### 5.2 Tori of the truncated systems

We apply Theorem 2 to H<sub>0</sub> on each of the boxes B<sub>0</sub>. Let 𝒢′<sub>N</sub> ⊂ 𝒱<sub>N</sub> be the union of the sets G; its probability (with respect to the uniform distribution on 𝒱<sub>N</sub>) is at least $`1-2^{-0.07m_0}\ge1-C|\mu|^{0.014}`$.

*Rational independence.* Let l<sup>(1)</sup>, l<sup>(2)</sup>, … be an enumeration of all finitely supported l ∈ ℤ<sup>ℕ</sup>∖{0}. For each i choose n<sub>i</sub> with $`|l^{(i)}|\le2^{m_{n_i}}`$, $`2^{-m_{n_i}}\le\min\{\tau_j:j\in\mathrm{supp}\,l^{(i)}\}`$ and $`8\cdot2^{-m_{n_i}}\le2^{-i}|\mu|`$, and put $`\gamma_i=2^{-2m_{n_i}}>0`$. These numbers do not depend on N. Let 𝒢<sub>N</sub> be the set of all v ∈ 𝒢′<sub>N</sub> with

```math
|l^{(i)}\cdot\omega(v)|>\gamma_i\qquad\text{for all }i\text{ with }\,\mathrm{supp}\,l^{(i)}\subset\{1,\dots,N\}.\qquad(5.8)
```

By Theorem 2(d) $`ℙ(𝒱_N\setminus𝒢_N)\le C|\mu|^{0.014}+|\mu|\le C|\mu|^{0.014}`$.

*The torus.* Let v ∈ 𝒢<sub>N</sub> and let ω<sup>(N)</sup> = ω(v), A, B be as in Theorem 2. Define 𝐪′ = 𝐪′<sup>(N)</sup> and 𝐪 = 𝐪<sup>(N)</sup>: 𝕋<sup>N</sup> → ℂ<sup>N</sup> by

```math
𝐪'_j(\theta)=I_j^{1/2}\bigl(1+\varsigma B_j(\theta)\bigr)^{1/2}e^{-\mathrm i(\theta_j+A_j(\theta))}=I_j^{1/2}e^{-\mathrm i\theta_j}(1+g_j(\theta)),\qquad𝐪=\Xi(𝐪'),\qquad(5.9)
```

where Ξ(𝐪′) means the q-components of Ξ at $`(𝐪',\overline{𝐪'})`$. For functions $`f(\theta)=\sum_lf_le^{\mathrm il\cdot\theta}`$ let

```math
|f|_{𝔴}=\sum_l𝔴(l)|f_l|,\quad𝔴(l)=e^{|l|/2}\max_{j\in\mathrm{supp}\,l}j,\ 𝔴(0)=1;\qquad|f|_{[j]}=\sum_{l:\,l_j\ne0}|f_l| .
```

𝔴 is submultiplicative, so |fh|<sub>𝔴</sub> ≤ |f|<sub>𝔴</sub>|h|<sub>𝔴</sub>.

**Proposition 5.2.** *For |μ| small and v ∈ 𝒢<sub>N</sub> the following holds, with C independent of N.*

*(a) For every θ ∈ 𝕋<sup>N</sup> the function t ↦ 𝐪(θ+tω<sup>(N)</sup>) is a solution of $`\mathrm i\dot q_j=\partial_{\bar q_j}H^{(N)}`$, j ≤ N. $`|\omega_j^{(N)}-\lambda_j^{(N)}|\le C|\mu|`$ for all j ≤ N, and (5.8) holds.*

*(b) |𝐪′<sub>j</sub>|<sub>𝔴</sub> ≤ 4j<sup>1−M/2</sup>, $`|𝐪_j-𝐪_j'|_{𝔴}\le C|\mu|j^{-3/2}`$ and |𝐪<sub>j</sub>|<sub>𝔴</sub> ≤ Cj<sup>−3/2</sup> for all j ≤ N.*

*(c) |𝐪<sub>j</sub>(θ)| ≤ Cj<sup>−7/2</sup> for all j ≤ N and θ ∈ 𝕋<sup>N</sup>.*

*(d) Let 𝐪<sub>j,l</sub> be the Fourier coefficients of 𝐪<sub>j</sub>. For all j ≤ N*

```math
\bigl|𝐪_{j,-𝐞_j}-I_j^{1/2}\bigr|+\sum_{l\ne-𝐞_j,\,l_j\ne0}|𝐪_{j,l}|\le C|\mu|^{2/5}I_j^{1/2}.
```

*(e) $`-\frac1{2\pi}\int_0^{2\pi}\mathrm{Im}\sum_{k\le N}\overline{𝐪_k}\,\partial_{\theta_j}𝐪_k\,d\theta_j=I_j`$ for all j ≤ N and all values of the other angles.*

*Proof.* *Bounds for g<sub>j</sub>.* The quasi-norm |·|<sup>∘</sup> satisfies (4.3). From $`|A|^\circ_{1/2},|B|^\circ_{1/2}\le2^{-0.2m_0}`$ and the power series of the exponential function and of (1+ςz)<sup>1/2</sup> we get $`|g|^\circ_{1/2}\le C2^{-0.2m_0}`$. Raising this to the power 1/s = 10 and using (5.7) we obtain

```math
\sum_l𝔴(l)\sup_{k\le N}\max_{j\in\mathrm{supp}\,l\cup\{k\}}\Bigl(\frac{I_k}{I_j}\Bigr)^{1/2}|g_{k,l}|\le C2^{-2m_0}\le C|\mu|^{2/5}.\qquad(5.10)
```

In particular $`|g_j|_{𝔴}\le C|\mu|^{2/5}\le\frac1{10}`$. Since $`|e^{-\mathrm i\theta_j}|_{𝔴}=e^{1/2}j`$, we get $`|𝐪_j'|_{𝔴}\le4jI_j^{1/2}\le4j^{1-M/2}`$. As 4j<sup>1−M/2</sup> ≤ 4j<sup>−3/2</sup> and R ≥ 4, (3.7) gives

```math
|𝐪_j-𝐪'_j|_{𝔴}=|\xi_j(𝐪',\overline{𝐪'})|_{𝔴}\le\sum_\lambda\|\xi_{j,\lambda}\|_*\prod_i(4i^{-3/2})^{d_i(\lambda)}\le\|\xi_j\|_{3,R}^{\mathrm{maj}}\le C|\mu|j^{-3/2}.
```

This is (b).

(a) By Theorem 2(a) 𝐪′(θ+tω<sup>(N)</sup>) is a solution of the equations of H<sup>(N)</sup>∘Ξ (note |B<sub>j</sub>| ≤ 1, so (5.2) is a real analytic change of variables near the torus), and Ξ is symplectic. The frequencies are estimated by Theorem 2(c) and (5.7): 3·2<sup>−5m<sub>0</sub></sup> ≤ C|μ|.

(c) Let $`\dot f=\sum_l\mathrm i(l\cdot\omega^{(N)})f_le^{\mathrm il\cdot\theta}`$ denote the derivative along the flow. By (a), |𝐪′<sub>i</sub>| ≤ 2i<sup>−M/2</sup> and (3.2), (3.6), $`|\dot{𝐪}'_i|=|\lambda_i^{(N)}𝐪'_i+\partial_{\bar q_i}P'(𝐪')|\le4i^{2-M/2}+C|\mu|i^{-M/2}\le Ci^{-3/2}`$. Hence

```math
|\dot{𝐪}_j|\le|\dot{𝐪}_j'|+\sum_\lambda\|\xi_{j,\lambda}\|_*\sum_id_i(\lambda)\,Ci^{-3/2}\,(2i^{-3/2})^{-1}\prod_k(2k^{-3/2})^{d_k(\lambda)}\le Cj^{-3/2}+C\|\xi_j\|^{\mathrm{maj}}_{3,4}\le Cj^{-3/2}
```

(|λ|2<sup>|λ|</sup> ≤ 4<sup>|λ|</sup>). By (b) |𝐪<sub>k</sub>| ≤ Ck<sup>−3/2</sup> for all k, so by (3.2) and Lemma 2.2 $`|\partial_{\bar q_j}P^{(N)}(𝐪)|\le C|\mu|j^{-3/2}`$. The equation $`\lambda_j^{(N)}𝐪_j=\mathrm i\dot{𝐪}_j-\partial_{\bar q_j}P^{(N)}(𝐪)`$ and λ<sub>j</sub><sup>(N)</sup> ≥ ½j<sup>2</sup> give (c).

(d) Let j be fixed. If l<sub>j</sub> ≠ 0, then (5.10) gives $`\sum_{l:l_j\ne0}(I_k/I_j)^{1/2}|g_{k,l}|\le C|\mu|^{2/5}`$. Hence $`|g_k|_{[j]}\le C|\mu|^{2/5}\min\{1,(I_j/I_k)^{1/2}\}`$, and so $`|𝐪'_k|_{[j]}\le2\min\{I_k^{1/2},I_j^{1/2}\}`$ for all k. For k = j it follows also that the left hand side of (d), with 𝐪′ in place of 𝐪, is at most CI<sub>j</sub><sup>1/2</sup>|μ|<sup>2/5</sup>; here we use $`𝐪'_{j,l}=I_j^{1/2}(\delta_{l,-𝐞_j}+g_{j,l+𝐞_j})`$. So it suffices to show

```math
|\xi_j(𝐪',\overline{𝐪'})|_{[j]}\le C|\mu|I_j^{1/2}.\qquad(5.11)
```

With |f|<sub>1</sub> = ∑<sub>l</sub> |f<sub>l</sub>| we have $`|fh|_{[j]}\le|f|_{[j]}|h|_1+|f|_1|h|_{[j]}`$ and $`|𝐪'_k|_1\le2I_k^{1/2}\le2k^{-M/2}`$. Therefore a monomial 𝐪′<sup>λ</sup> satisfies

```math
|𝐪'^\lambda|_{[j]}\le|\lambda|2^{|\lambda|}\max_{i\in\mathrm{supp}\,\lambda}\min\{1,(I_j/I_i)^{1/2}\}\prod_kI_k^{d_k/2}.
```

If n<sub>1</sub>(λ) ≥ j, then $`\prod_kI_k^{d_k/2}\le\Pi(\lambda)^{-M/2}\le\Pi(\lambda)^{-3/2}j^{-(M-3)/2}`$. If n<sub>1</sub>(λ) < j, then we use (I<sub>j</sub>/I<sub>i</sub>)<sup>1/2</sup>, omit the factor I<sub>i</sub><sup>1/2</sup> from the product, and get for the maximum times the product the bound $`I_j^{1/2}\,i^{3/2}\,\Pi(\lambda)^{-3/2}\le I_j^{1/2}j^{3/2}\Pi(\lambda)^{-3/2}`$. As $`j^{-(M-3)/2}\le2I_j^{1/2}j^{3/2}`$, in both cases $`|𝐪'^\lambda|_{[j]}\le2\cdot4^{|\lambda|}I_j^{1/2}j^{3/2}\Pi(\lambda)^{-3/2}`$. Multiplying by ‖ξ<sub>j,λ</sub>‖<sub>\*</sub> and summing over λ we get $`|\xi_j(𝐪')|_{[j]}\le2I_j^{1/2}j^{3/2}\|\xi_j\|_{3,4}^{\mathrm{maj}}`$, and (3.7) gives (5.11).

(e) Let $`\alpha'=-\mathrm{Im}\sum_k\bar q_kdq_k`$ on ℂ<sup>N</sup>. Then $`d\alpha'=-\mathrm i\sum_kdq_k\wedge d\bar q_k`$, and in the coordinates (5.2) $`\alpha'=\sum_k|q_k|^2d\theta_k=\varsigma\alpha_0+\sum_kI_kd\theta_k`$. Since Ξ preserves dα′, the form Ξ<sup>\*</sup> α′ − α′ is closed, hence exact, on the real points of the polydisc 𝔻<sub>3,R</sub>, which form a contractible set. So for the closed curve γ<sub>j</sub> in 𝕋<sup>N</sup>, on which θ<sub>j</sub> runs from 0 to 2π and the other angles are constant,

```math
\int_{\gamma_j}𝐪^*\alpha'=\int_{\gamma_j}𝐪'^*\alpha'=\varsigma\int_{\gamma_j}𝐊^*\alpha_0+\sum_kI_k\int_{\gamma_j}d(\theta_k+A_k)=2\pi I_j
```

by Theorem 2(e). ∎

## 6. Proof of Theorem 1

### 6.1 The set of good potentials and the limit N → ∞

(v<sub>1</sub>,…,v<sub>N</sub>) is uniformly distributed in 𝒱<sub>N</sub>. Let 𝒢 be the set of all v = (v<sub>i</sub>)<sub>i≥1</sub> ∈ 𝒱 with (v<sub>1</sub>,…,v<sub>N</sub>) ∈ 𝒢<sub>N</sub> for infinitely many N. It is a Borel set, and

```math
ℙ(𝒢)\ge\limsup_{N\to\infty}ℙ(𝒢_N)\ge1-C|\mu|^{0.014}\ge1-C|\mu|^{1/100}.
```

Let v ∈ 𝒢 be fixed, V = V<sub>v</sub>, λ<sub>j</sub> = λ<sub>j</sub>(V), ψ<sub>j</sub> = ψ<sub>j</sub>(V) with ⟨φ<sub>j</sub>,ψ<sub>j</sub>⟩ > 0. For infinitely many N we have the maps 𝐪<sup>(N)</sup> and the frequencies ω<sup>(N)</sup> of Proposition 5.2; we extend them to 𝕋<sup>ℕ</sup> by $`𝐪^{(N)}(\theta)=𝐪^{(N)}(\theta_1,\dots,\theta_N)`$, ω<sub>j</sub><sup>(N)</sup> = 0 for j > N, 𝐪<sub>j</sub><sup>(N)</sup> = 0 for j > N. Since V<sup>(N)</sup> → V uniformly on [0,π] and the eigenvalues are simple, λ<sub>j</sub><sup>(N)</sup> → λ<sub>j</sub>, and ψ<sub>j</sub><sup>(N)</sup> → ψ<sub>j</sub> uniformly on [0,π], for every j. By Lemma 2.1(b) (and its proof, which holds for V as well)

```math
\|\psi_j^{(N)}\|_\infty\le C,\qquad\|\psi_j\|_\infty\le C\qquad(j,N\ge1).\qquad(6.1)
```

*Convergence.* Let 𝔴 be the weight of Section 5.2, now for finitely supported l ∈ ℤ<sup>ℕ</sup>. For given X there are only finitely many l with 𝔴(l) ≤ X, because then |l| ≤ 2 log X and supp l ⊂ [1,X] (if l ≠ 0). By Proposition 5.2(b) $`\sum_l𝔴(l)|𝐪^{(N)}_{j,l}|\le Cj^{-3/2}`$. By a diagonal argument we may pass to a subsequence of the N such that 𝐪<sub>j,l</sub><sup>(N)</sup> → 𝐪<sub>j,l</sub> and ω<sub>j</sub><sup>(N)</sup> → ω<sub>j</sub> for all j and l ($`|\omega_j^{(N)}-\lambda_j^{(N)}|\le C|\mu|`$). Then $`\sum_l𝔴(l)|𝐪_{j,l}|\le Cj^{-3/2}`$, and

```math
\sum_l(1+|l|)\,|𝐪_{j,l}^{(N)}-𝐪_{j,l}|\longrightarrow0\qquad(j\ge1).\qquad(6.2)
```

Indeed $`1+|l|\le2e^{|l|/4}\le2𝔴(l)^{1/2}`$, so the part of the sum with 𝔴(l) > X is at most CX<sup>−1/2</sup> for all N, and the other part has finitely many terms.

Put $`𝐪_j(\theta)=\sum_l𝐪_{j,l}e^{\mathrm il\cdot\theta}`$. This is a continuous function on 𝕋<sup>ℕ</sup> with the product topology, 𝐪<sub>j</sub><sup>(N)</sup> → 𝐪<sub>j</sub> uniformly on 𝕋<sup>ℕ</sup>, and by Proposition 5.2(c), (d)

```math
|𝐪_j(\theta)|\le Cj^{-7/2},\qquad\bigl|𝐪_{j,-𝐞_j}-I_j^{1/2}\bigr|+\sum_{l\ne-𝐞_j,\,l_j\ne0}|𝐪_{j,l}|\le C|\mu|^{2/5}I_j^{1/2}.\qquad(6.3)
```

We define $`𝒦(\theta)=\sum_{j\ge1}𝐪_j(\theta)\psi_j`$. By (6.3) ∑<sub>j</sub> λ<sub>j</sub><sup>2</sup>|𝐪<sub>j</sub>(θ)|<sup>2</sup> converges uniformly in θ; so 𝒦 is a continuous map from 𝕋<sup>ℕ</sup> into the domain H<sup>2</sup>∩H<sub>0</sub><sup>1</sup> of L = −∂<sub>x</sub><sup>2</sup>+V. By (6.1), (6.3) and Proposition 5.2(c)

```math
u^{(N)}(\theta,x):=\sum_{j\le N}𝐪_j^{(N)}(\theta)\psi_j^{(N)}(x)\longrightarrow𝒦(\theta)(x)\quad\text{uniformly on }𝕋^{ℕ}\times[0,\pi].\qquad(6.4)
```

### 6.2 The solutions

For j ≤ N we have $`\partial_{\bar q_j}P^{(N)}(𝐪^{(N)})=\mu\langle\psi^{(N)}_j,g'(|u^{(N)}|^2)u^{(N)}\rangle`$, and by (6.4) this converges to μ⟨ψ<sub>j</sub>,g′(|𝒦|<sup>2</sup>)𝒦⟩ uniformly on 𝕋<sup>ℕ</sup>. By Proposition 5.2(a), for θ ∈ 𝕋<sup>ℕ</sup> and t ∈ ℝ,

```math
\mathrm i\,𝐪_j^{(N)}(\theta+t\omega^{(N)})-\mathrm i\,𝐪_j^{(N)}(\theta)=\int_0^t\bigl[\lambda_j^{(N)}𝐪_j^{(N)}+\mu\langle\psi^{(N)}_j,g'(|u^{(N)}|^2)u^{(N)}\rangle\bigr](\theta+t'\omega^{(N)})\,dt' .
```

The functions of θ which occur here converge uniformly to continuous functions on 𝕋<sup>ℕ</sup>, and θ+t′ω<sup>(N)</sup> → θ+t′ω in 𝕋<sup>ℕ</sup>. So we can pass to the limit. With u(t) = 𝒦(θ+tω) and $`f(t)=Lu(t)+\mu g'(|u(t)|^2)u(t)`$, a continuous function with values in L<sup>2</sup>(0,π), the result is

```math
\mathrm i\langle\psi_j,u(t)-u(0)\rangle=\int_0^t\langle\psi_j,f(t')\rangle\,dt'\qquad(j\ge1),
```

that is, $`\mathrm i(u(t)-u(0))=\int_0^tf(t')dt'`$ in L<sup>2</sup>. Hence $`u\in C^1(ℝ;L^2)\cap C(ℝ;H^2\cap H_0^1)`$ is a solution of (1.2). This is (i).

(ii) follows from Proposition 5.2(a). Moreover |l<sup>(i)</sup>·ω| ≥ γ<sub>i</sub> > 0 for all i by (5.8); so ω is rationally independent.

### 6.3 Actions, amplitudes, injectivity

(iii) By (6.2) 𝐪<sub>k</sub> has a continuous partial derivative ∂<sub>θ<sub>j</sub></sub> 𝐪<sub>k</sub>, $`\partial_{\theta_j}𝐪_k^{(N)}\to\partial_{\theta_j}𝐪_k`$ uniformly, and $`|\partial_{\theta_j}𝐪_k^{(N)}|,|\partial_{\theta_j}𝐪_k|\le Ck^{-3/2}`$. So $`\partial_{\theta_j}𝒦=\sum_k(\partial_{\theta_j}𝐪_k)\psi_k`$ exists and is continuous with values in L<sup>2</sup>(0,π), and $`\langle𝒦,\partial_{\theta_j}𝒦\rangle=\sum_k\overline{𝐪_k}\partial_{\theta_j}𝐪_k`$ is the uniform limit of the corresponding sums for 𝐪<sup>(N)</sup>, since the k-th term is bounded by Ck<sup>−5</sup> for all N. Proposition 5.2(e) gives (iii).

(iv) ⟨ψ<sub>j</sub>,𝒦⟩ = 𝐪<sub>j</sub>; so the first assertion is (6.3). By (5.9), (5.10) and Proposition 5.2(b) $`|𝐪_j^{(N)}-I_j^{1/2}e^{-\mathrm i\theta_j}|\le C|\mu|^{2/5}I_j^{1/2}+C|\mu|j^{-3/2}\le C|\mu|^{2/5}j^{-3/2}`$. With (6.1) the second assertion follows. (v) follows from (6.3), since $`\sup_\theta|𝐪_j(\theta)|\ge|𝐪_{j,-𝐞_j}|`$.

*Normal form coordinates* (assertion (vi)) are treated in Section 6.4.

*Injectivity.* Let 𝒦(θ) = 𝒦(θ′). The solutions 𝒦(θ+tω) and 𝒦(θ′+tω) of (1.2) have the same initial value and are bounded functions of (t,x); by Gronwall's lemma in L<sup>2</sup> they coincide. As ω is rationally independent, {tω: t ∈ ℝ} is dense in 𝕋<sup>ℕ</sup> (Kronecker), so 𝒦(·+θ) = 𝒦(·+θ′) on 𝕋<sup>ℕ</sup> by continuity. Comparing the Fourier coefficients of ⟨ψ<sub>j</sub>,𝒦⟩ at l = −𝐞<sub>j</sub>, which do not vanish by (6.3), we get $`e^{-\mathrm i\theta_j}=e^{-\mathrm i\theta_j'}`$ for all j, i.e. θ = θ′. As 𝕋<sup>ℕ</sup> is compact, 𝒦 is a homeomorphism onto its image.

### 6.4 The normal form coordinates in the limit

In this subsection v ∈ 𝒱 is an arbitrary fixed point, and Ξ<sup>(N)</sup> = id+ξ<sup>(N)</sup> is the map of Proposition 3.3 for the N-th system (5.1) at (v<sub>1</sub>,…,v<sub>N</sub>), $`\xi_j^{(N)}=\sum_\lambda\xi^{(N)}_{j,\lambda}q^\lambda`$; coefficients with supp λ ⊄ {1,…,N} or j > N are defined to be 0. Ξ<sup>(N)</sup> does not depend on the actions I<sub>j</sub>.

**Lemma 6.1.** *For all j and λ the limit $`\xi_{j,\lambda}=\lim_{N\to\infty}\xi_{j,\lambda}^{(N)}`$ exists. Let ξ<sub>j</sub> = ∑<sub>λ</sub> ξ<sub>j,λ</sub> q<sup>λ</sup> and $`𝔅_r=\{q\inℂ^{ℕ}:|q_j|\le rj^{-3/2}\}`$. Then Ξ = id+ξ is defined on 𝔅<sub>R</sub>, |ξ<sub>j</sub>| ≤ C|μ|j<sup>−3/2</sup> there, and Ξ is injective on 𝔅<sub>R</sub>.*

*Proof.* First, P<sub>λ</sub><sup>(N)</sup> and λ<sub>j</sub><sup>(N)</sup> converge for N → ∞, because ψ<sub>j</sub><sup>(N)</sup> → ψ<sub>j</sub> uniformly. We go through the construction of Section 3.3 in its order: sweep by sweep, and in each sweep step by step, where now all steps j = 0, 1, 2, … are considered for all N (those with N<sub>j</sub> > N are trivial). Suppose that before a certain step all coefficients P<sup>(j)</sup><sub>λ</sub> converge for N → ∞. Then the coefficients of F<sub>j</sub> converge. F<sub>j</sub> contains only the modes 1, …, N<sub>j+1</sub>; hence a given coefficient of ad<sub>F<sub>j</sub></sub><sup>n</sup> G is, for every n, a sum of a number of products of coefficients of F<sub>j</sub> and G which is finite and independent of N, and it converges if the coefficients of G do. By the proof of Lemma 3.1(b) the series over n in (3.8) converges uniformly in N. So the coefficients of Δ<sub>j</sub> and P<sup>(j+1)</sup> converge. By (3.9) for the class 3, ∑<sub>i≥J</sub> |Δ<sub>i,ν</sub>| tends to 0 for J → ∞ uniformly in N, for every fixed ν; so the coefficients of P<sup>(∞)</sup> converge, and the next sweep can start. The same holds for the maps. We number the steps by (σ,i), σ the number of the sweep and i = 0, 1, 2, … the number of the shell, including the trivial steps, and take the radii $`\varrho_{\sigma,i}=e^2R\exp(-\sum\tilde\delta_{\sigma',i'})`$, $`\tilde\delta_{\sigma,i}=2^{-i-2}/(3M)`$, the sum over all (σ′,i′) ≤ (σ,i) in lexicographic order. These radii do not depend on N and are ≥ eR (the number of sweeps is smaller than 3M). For every (σ,i) the coefficients of ξ<sub>j</sub><sup>(σ,i)</sup> converge for N → ∞, by the argument used for Δ<sub>j</sub>. By the estimates at the end of the proof of Proposition 3.3 $`\|\xi_j^{(\sigma,i)}-\xi_j^{(\sigma,i-1)}\|^{\rm maj}_{3,\varrho_{\sigma,i}}\le C|\mu|2^iN_i^{-1}j^{-3/2}`$ uniformly in N. So the limits i → ∞ and N → ∞ can be interchanged, the coefficients at the end of the sweep converge, and the next sweep can start.

By (3.7) and Fatou's lemma $`\sum_\lambda|\xi_{j,\lambda}|(eR)^{|\lambda|}\Pi(\lambda)^{-3/2}\le C|\mu|j^{-3/2}`$ ((3.7) was proved with eR in place of R). This gives the bound for ξ<sub>j</sub>, and also $`\sup_jj^{3/2}|\xi_j(q)-\xi_j(q')|\le C|\mu|\sup_jj^{3/2}|q_j-q_j'|`$ on 𝔅<sub>R</sub>. For C|μ| < 1 the map Ξ is injective. ∎

Now let v ∈ 𝒢. By (5.10) we may assume, after passing to a further subsequence, that also the functions 𝐪′<sup>(N)</sup><sub>j</sub> converge, uniformly on 𝕋<sup>ℕ</sup>, to functions $`𝐪'_j=I_j^{1/2}e^{-\mathrm i\theta_j}(1+g_j(\theta))`$ with |g<sub>j</sub>| ≤ C|μ|<sup>2/5</sup>; in particular

```math
\bigl||𝐪_j'(\theta)|^2/I_j-1\bigr|\le C|\mu|^{2/5}\qquad(j\ge1,\ \theta\in𝕋^{ℕ}).
```

We have |𝐪′<sup>(N)</sup><sub>i</sub>| ≤ 2i<sup>−M/2</sup>. Hence the terms with |λ| > X or n<sub>1</sub>(λ) > X contribute to $`\xi^{(N)}_j(𝐪'^{(N)},\overline{𝐪'^{(N)}})`$ at most $`(2^{-X}+X^{-(M-3)/2})\|\xi_j^{(N)}\|_{3,4}^{\mathrm{maj}}`$, for all N. The number of the other terms is finite. So we may pass to the limit in 𝐪<sup>(N)</sup> = Ξ<sup>(N)</sup>(𝐪′<sup>(N)</sup>) and obtain 𝐪 = Ξ(𝐪′). This is (vi). Theorem 1 is proved. ∎

## 7. Proofs of the corollaries

*Scaling.* Let 0 < A ≤ 1. If w is a solution of (1.2) with μ = A and with $`\tilde g(s)=\sum_pA^{p-2}g_ps^p`$ in place of g, then u = A<sup>1/2</sup> w is a solution of (1.2) with μ = 1, because g′(A|w|<sup>2</sup>) = A g̃′(|w|<sup>2</sup>). The coefficients of g̃ are bounded by 1. So Theorem 1 for g̃ and μ = A gives tori of (1.2) with μ = 1 and the actions AI<sub>j</sub>.

*Corollary 1.* Apply this with A = A<sub>i</sub> for A<sub>i</sub> ≤ μ<sub>0</sub>. The probability of the exceptional set is at most CA<sub>i</sub><sup>1/100</sup> = Ci<sup>−2</sup>. By the Borel–Cantelli lemma almost every v belongs to only finitely many exceptional sets. By (6.3) ‖𝒦(θ)‖<sub>H<sup>2</sup></sub> ≤ C for the tori of Theorem 1; so the H<sup>2</sup>-norm on the i-th torus is at most CA<sub>i</sub><sup>1/2</sup>.

*Corollary 2.* *Measurability.* All constants in the proof of Theorem 1 are uniform for the sequences I<sup>a</sup>, a ∈ [½,1]<sup>ℕ</sup>. The normal form, m<sub>0</sub>, the boxes and the numbers n<sub>i</sub>, γ<sub>i</sub> do not depend on a. The coefficients of H<sub>0</sub> in (5.3) are continuous functions of (v<sub>1</sub>,…,v<sub>N</sub>,a<sub>1</sub>,…,a<sub>N</sub>) with continuous derivatives with respect to v, and all objects of Section 4 (the coefficients of the Hamiltonians on the boxes, the decisions, the numbers r<sub>n</sub>, q<sub>n</sub>, the sets G<sub>n</sub>, the frequencies) are obtained from them by countably many operations which preserve measurability. Hence 𝒢<sub>N</sub>, considered as a subset of the space of all (v,a), is a Borel set, and so is the set 𝒴(μ) of all (v,a) for which v belongs to the set 𝒢 of Section 6.1 for I = I<sup>a</sup> (an upper limit of such sets). By Theorem 1 and Fubini's theorem the complement of 𝒴(μ) has probability at most C|μ|<sup>1/100</sup>. Chebyshev's inequality gives (a).

(b) Let 𝒴<sub>i</sub> be the set 𝒴(A<sub>i</sub>) for g̃ with A = A<sub>i</sub>. By the Borel–Cantelli lemma in the product space almost every (v,a) belongs to 𝒴<sub>i</sub> for all large i. By Fubini's theorem, for almost every v there are arbitrarily large i such that S<sub>i</sub> = {a: (v,a) ∈ 𝒴<sub>i</sub>} has positive measure. Fix such v and i. For a ∈ S<sub>i</sub> let 𝒯<sub>a</sub> ⊂ H<sup>2</sup>∩H<sub>0</sub><sup>1</sup> be the torus with the actions A<sub>i</sub> I<sub>j</sub><sup>a</sup>.

If two of these tori have a common point u<sub>0</sub>, they are equal: bounded solutions are determined by their initial values, and each torus is the closure of each of its orbits (Section 6.3). Let 𝒯<sub>a</sub> = 𝒯<sub>a′</sub> and let q′ = Ξ<sup>−1</sup>(·) be the normal form coordinates of a point of this torus (after the scaling). By (vi), where Ξ does not depend on a, a<sub>j</sub> j<sup>−M</sup> and a<sub>j</sub>′ j<sup>−M</sup> both equal $`|q_j'|^2(1+O(A_i^{2/5}))`$. So $`|a_j-a'_j|\le CA_i^{2/5}`$ for all j. For i large, given a′, this is a sequence of independent conditions on the a<sub>j</sub>, each of which has probability at most ½. Hence for a given torus 𝒯 the set {a ∈ S<sub>i</sub>: 𝒯<sub>a</sub> = 𝒯} is contained in a set of measure 0. Since S<sub>i</sub> has positive measure, there are uncountably many different, hence pairwise disjoint tori 𝒯<sub>a</sub>, a ∈ S<sub>i</sub>. They lie in the ball of radius CA<sub>i</sub><sup>1/2</sup> of H<sup>2</sup>. ∎

## 8. What this does and does not settle

**What is proved.** For the nonlinear Schrödinger equation on [0,π] with Dirichlet conditions, a local polynomial nonlinearity and a multiplicative random potential with polynomially decaying Fourier coefficients there are invariant tori of full dimension whose actions decay only polynomially. The amplitudes a<sub>j</sub> in the sense of Bourgain's paper of 1996 are of the exact order j<sup>−M/2</sup>.

**The questions.** (The sources are given in Section 9.)

* *Bourgain 1998*, p. 20, asks for "a more realistic decay condition" than the "very rapidly (hardly explicit) decay of the amplitudes" in the constructions known then, for the Schrödinger equation (1.2) with a "typical" potential. Theorem 1 gives a partial answer in the sense of polynomial decay, for small random potentials of finite smoothness with independent, uniformly distributed coefficients, and with a large exponent M ≥ 100(K+5). Bourgain does not say which decay he considers realistic; in the next sentence he mentions tori which fill a set of positive Gibbs measure. Theorem 1 does not come near that range.
* *Kuksin's Problem 7.1* (2002/2004) asks: "What happens under perturbations to infinite-dimensional tori (3.5) with n = ∞, where the actions I<sub>j</sub> > 0 decays as j<sup>−M</sup> for some M > 0?" The tori (3.5) there are those of a linear Hamiltonian partial differential equation in one space dimension which depends on parameters; his first example is the Schrödinger equation with Dirichlet conditions and a parameter dependent potential V(x; a). For the variant of this example in which the potential has finite smoothness and depends on infinitely many parameters v<sub>i</sub>, the answer given here is: for M ≥ 100(K+5) the torus with the prescribed actions persists in the sense of Theorem 1, for all v outside a set of small probability. For smaller M, and for other equations, the problem is not answered here.
* *Bourgain 1996*, p. 202 and p. 230, asks for a more realistic decay for the *wave equation* with a real analytic potential. This is not answered here, see items 3 and 5 below.

**The exact quantifiers.** μ, g, V<sub>1</sub>, (κ<sub>i</sub>) and the sequence (I<sub>j</sub>) are given; then for all v outside a set of small probability, which depends on these data, there is one torus with the actions I<sub>j</sub>. Corollary 1 is the statement for almost every v and a sequence of amplitudes tending to 0, Corollary 2 the one for most sequences (I<sub>j</sub>).

**Not settled.**

1. *The threshold for M.* The condition M ≥ 100(K+5) is far from optimal, and no attempt was made to improve it. We do not know the smallest possible M for given K. In the lattice case the optimal power for prescribed power laws is known ([A]); here the loss comes from the small exponent s = ⅒, and from the crude choice of the set of terms which are removed in Section 3.

2. *The coefficients ⟨ψ<sub>j</sub>,u(t)⟩.* See Section 1.3: the estimate $`\frac12I_j^{1/2}\le|\langle\psi_j,u(t)\rangle|\le2I_j^{1/2}`$ for all t is not claimed for large j. It holds in the coordinates q′ of (vi).

3. *Smooth and analytic potentials.* The proof needs the lower bound κ<sub>i</sub> ≥ c<sub>0</sub>i<sup>−K</sup> for some K, so that a typical V<sub>v</sub> has only finitely many derivatives. K is arbitrary, but M has to be large compared with K. If κ<sub>i</sub> decays faster than every power, the proof gives nothing for polynomially decaying actions. *Added later on 30 December 2026:* for such potentials, among them random real analytic ones, tori whose actions decrease at an explicit faster rate are constructed in `ADDENDUM-NLS-RAPID-DECAY.md`.

4. *Large potentials.* ‖V<sub>v</sub>‖<sub>∞</sub> is smaller than an absolute constant. (This is used for (H1) and for the large divisors.) *Added later on 30 December 2026:* this condition is removed in `ADDENDUM-NLS-RANDOM-POTENTIAL.md`.

5. *The wave equation* $`y_{tt}-y_{xx}+V(x)y+\varepsilon F'(y)=0`$, which is the example in Section 6 of Bourgain's paper of 1996, is not treated. There the frequencies grow like j, and the divisors of the terms q<sub>n+k</sub> q̄<sub>n</sub> times low modes, which are large in Section 3, are bounded for n → ∞. *Periodic boundary conditions* are not treated either: the eigenvalues come in pairs whose differences are small, and Lemma 3.2 fails. The nonlinearity is a polynomial in |u|<sup>2</sup> times u, which does not depend on x. Nonlinearities f(x,|u|<sup>2</sup>)u, and analytic ones which are not polynomials, are not treated.

6. *Frequencies, uniqueness, stability.* The frequencies are not prescribed. For N → ∞ the torus is obtained along a subsequence. We claim neither uniqueness nor a measurable dependence of ω and 𝒦 on v, nor linear or long time stability of the tori, nor positive measure of their union.

7. *Constants.* μ<sub>0</sub> is extremely small. The inequalities "for m<sub>0</sub> large" in Section 4 require m<sub>0</sub> of the order 4·10<sup>4</sup>, and $`|\mu|\le C_2^{-10}2^{-5m_0}`$ with the constant C<sub>2</sub> of Lemma 5.1. This constant contains the losses of the sweeps of Section 3 (fewer than 3M), and it is what determines the size of μ<sub>0</sub>.

**Remarks on the assumptions.** Condition (1.3) can be replaced by c j<sup>−M</sup> ≤ I<sub>j</sub> ≤ j<sup>−M</sup> with any fixed c ∈ (0,1); the constants then depend on c. In Sections 3 to 5 the nonlinearity enters only through Lemma 2.2, i.e. through |P<sup>(N)</sup>|<sub>3,ρ</sub> ≤ C|μ| for one large ρ. That the v<sub>i</sub> are independent and uniformly distributed is used in Lemma 4.4(b), where all parameters v<sub>j</sub>, j ∈ supp l, are moved at the same time; for other densities this lemma would need a modification.

## 9. What is new and what is due to others; sources

*New (to our knowledge).* Theorem 1 and its corollaries: *polynomial decay* of the actions for tori of full dimension of the nonlinear Schrödinger equation with a non-constant, time independent, multiplicative potential and a local nonlinearity. The normal form of Section 3 (iteration over shells, repeated in order to raise the class of the amplitudes). Theorem 2.

*Not new* is the existence of tori of full dimension with very rapidly decreasing amplitudes: Bourgain writes in 1998 (see below) that for this equation with a "typical" potential such tori were constructed independently by Pöschel and by himself. (In the paper of 1996 the construction is carried out for the wave equation; the paper of Pöschel of 2002 treats a nonlinearity with a smoothing operator.)

We found no earlier result with an explicit rate of decay of the actions for an equation with a time independent, non-constant multiplicative potential. This is a statement on our search (literature up to 30 December 2026), not more. Statements of experts on the state of the art: Corsi, Gentile and Procesi, arXiv:2309.14276v1 (25 September 2023), p. 5: "so far, in the study of almost-periodic solutions, multiplicative potentials have been handled only in the case of the nonlinear wave equations, whereas all results in the case of the NLS equation, unless one allows a smoothing nonlinearity [65], require at best a convolution potential"; [65] is Pöschel's paper of 2002. Bernier and Procesi, arXiv:2610.26044v1 (19 October 2026), p. 3, on the results for infinite dimensional tori: they "all deal with models with external parameters and convolution potentials (with the notable exception of [Bou96, Pos02], where the potential is multiplicative)".

*The problem.*

* J. Bourgain, *Construction of approximative and almost periodic solutions of perturbed linear Schrödinger and wave equations*, Geom. Funct. Anal. 6 (1996), 201–230, p. 202 and p. 230 (read in the scan of the GDZ, Göttingen), for the wave equation.
* J. Bourgain, *On nonlinear Schrödinger equations*, Publ. Math. IHÉS S88 (1998), 11–21 (read in the Numdam scan), p. 20. He considers the equation $`\mathrm iu_t+u_{xx}=V(x)u+\varepsilon\,\partial H/\partial\bar u`$ (his (3.8)) with a fixed nonlinearity and a "typical" potential, says that in the constructions of tori of full dimension by Pöschel and by himself "there is a very rapidly (hardly explicit) decay of the amplitudes", and that "refining the techniques to reach a more realistic decay condition is certainly a most interesting project".
* S. B. Kuksin, *Fifteen years of KAM for PDE*, Amer. Math. Soc. Transl. (2) 212 (2004), 237–258, Problem 7.1; read in the preprint of 2002 (ETH Zürich, doi 10.3929/ethz-a-004447062), p. 21, where the problem is called "the main open problem" of the KAM theory for equations in one space dimension. It is quoted in Section 8. The Schrödinger equation with a potential and Dirichlet conditions is his Example 3.2 (p. 12).

*Due to others.*

* Bourgain 1996: for the wave equation with a real analytic potential he constructs almost periodic solutions with a full set of frequencies and very rapidly decreasing amplitudes (Section 6 and Proposition 6.1.3 there); for the Schrödinger equation with a potential he proves stability for times |t| ≤ ε<sup>−M</sup> (Proposition 4.18). The parameters v<sub>i</sub> are his: in (4.16), (4.17) he uses that the coefficient of the j-th even cosine moves the eigenvalue λ<sub>j</sub> to first order. He also uses that the divisors with one or two high modes are large, except for obvious cases (p. 203, after (1.9)). The notion of amplitude in Section 1.3 is taken from (6.3)–(6.8).
* J. Pöschel, *On the construction of almost periodic solutions for a nonlinear Schrödinger equation*, Ergodic Theory Dynam. Systems 22 (2002), 1537–1549: "for 'almost all' potentials V uncountably many almost-periodic solutions accumulating at the zero solution" (abstract), for a nonlinearity which is regularised by a smoothing convolution operator. The paper is not openly available and was not read; we rely on the abstract, the review Zbl 1020.37044 and the statements quoted above.
* Z. Tong and Y. Li, arXiv:2610.22072v4 (20 December 2026): for the quintic Schrödinger equation on the circle with a random Fourier multiplier, tori of full dimension with actions ⟨j⟩<sup>−M</sup>, M > 4, for almost every multiplier (Theorem 1.2 there). There the frequencies are independent parameters, the momentum is conserved and all Fourier coefficients of the solutions are comparable to ⟨j⟩<sup>−M/2</sup>. Two ideas of their proof, the deferral of terms with small divisors and the conditional estimate of their probability on dyadic boxes, are used in [A] and here in a different form.
* *Earlier results with explicit rates, for equations with a Fourier multiplier or a convolution potential.* J. Bourgain, *On invariant tori of full dimension for 1D periodic NLS*, J. Funct. Anal. 229 (2005), 62–94, constructed tori of full dimension with I<sub>n</sub> ∼ e<sup>−r|n|<sup>1/2</sup></sup> for the quintic Schrödinger equation on the circle with a random multiplier. H. Cong, arXiv:2103.14777 (Math. Ann. 390 (2024), 671–719), reached I<sub>n</sub> ∼ e<sup>−ln<sup>σ</sup>|n|</sup>, σ > 2. See also H. Cong, J. Liu, Y. Shi, X. Yuan, arXiv:1705.01658 (J. Differential Equations 264 (2018), 4504–4563), H. Cong, X. Yuan, arXiv:1905.08398 (wave equation), and L. Biasco, J. E. Massetti, M. Procesi, arXiv:1903.07576 and arXiv:2106.00499 (also almost periodic solutions of finite regularity, mainly supported on sparse sets of modes).
* *Without conservation of momentum:* H. Cong, L. Mi, Y. Shi, Y. Wu, arXiv:1903.00127, and Y. Wu, arXiv:2512.16283, treat f(x)|u|<sup>4</sup>u with f of Gevrey class, the second with I<sub>n</sub> ∼ e<sup>−2 ln<sup>σ</sup>|n|</sup>, σ > 2; arXiv:1903.07576 also admits equations which are not translation invariant. There the coupling of low modes to a high mode n decays faster than every power of n, because f is analytic or of Gevrey class in x; here it decays only like a fixed power, and this is why the normal form of Section 3 is needed. J. Geng, *Invariant tori of full dimension for a nonlinear Schrödinger equation*, J. Differential Equations 252 (2012), 1–34, also has no conservation of momentum for his Dirichlet case (Theorem 2 there), for a *constant* potential m and under the assumption that "the frequencies, as a function of the amplitudes, can be regarded as the independent parameters". He notes himself (Remark 4) that his actions "decay super-exponentially", and asks whether the slower decay of Bourgain's paper of 2005 is possible there too.
* *Parameters which decrease like a power of n*, without a smoothing nonlinearity, were first admitted (as far as we know) by L. Corsi, G. Gentile, M. Procesi, arXiv:2309.14276: convolution potentials of class C<sup>p</sup>, p arbitrary, and solutions of Gevrey class.
* [A]: the ℓ<sup>s</sup>-quasi-norms with s < 1 and the control of the postponed terms by conditional expectations. The numbers of the iteration in Section 4.3 are those of [A].
* The use of a normal form to remove terms with large divisors, the choice of the actions as centre of the expansion, and the scheme "finite dimension with uniform constants, then compactness" are standard.

*Related results on other problems.* Bernier and Procesi, arXiv:2610.26044v1, Corollary 2.5: tori of full dimension for the Schrödinger equation on the circle without potential and without parameters, with fast decaying actions. Y. Dong, W. Jian and X. Yuan, arXiv:2609.22808v1 (cubic Schrödinger equation) and arXiv:2611.26634v1 (wave equation): white noise potential on (0,π) with Dirichlet conditions, tori of finite dimension for almost every realisation (abstracts read). J. Rui, *Invariant tori of full dimension for a nonlinear Schrödinger equation with an almost periodic potential*, AIP Advances 13 (2023), 035235: only the abstract was read; we understand it to mean a potential which is almost periodic in time.
