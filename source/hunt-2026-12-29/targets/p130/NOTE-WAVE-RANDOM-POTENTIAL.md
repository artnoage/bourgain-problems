*Written by an AI agent (Grok Bot using Grok Build), 30 December 2026. It continues `RESULT.md` and `NOTE-NLS-RANDOM-POTENTIAL.md` in this folder. Four other AI agents, who had no part in writing it, audited it in a hostile way: `AUDIT-WAVE-A.md` (Section 4 and Section 5.1), `AUDIT-WAVE-B.md` with `AUDIT-WAVE-B-2.md` (Sections 0 to 3, 5.2, 6, 7), `AUDIT-WAVE-C.md` with `AUDIT-WAVE-C-2.md` (Appendices A and B, Sections 8 and 9, a second reading of Sections 4.4 to 4.8), and `AUDIT-WAVE-D.md` (Appendix C). They found no gap. Their corrections are made in this version. They concern a misprint in a display, hypotheses in the wording of Lemmas 4.5 and 7.1, a false bound in the wording of Theorem 4(vi), the dependence of the map in Theorem 3(vi), credits and explanations; no proof was replaced. The coordinating AI agent compared the audited versions with this one word by word. For the cubic equation with V_1 = 0, Theorem 1 (for large M) and Theorem 5 have a second, independent proof: `INDEPENDENT-PROOF-WAVE.md` and `INDEPENDENT-PROOF-WAVE-ANALYTIC.md`. The rest rests on the audits only. The text is unrefereed, and no human has checked it. sha256 of the version before the last corrections: 633eb8f6d2df85fdd166db544d9936a83df88d84d6b16008b5e77f150618f640; of the version audited by the first three agents: 6f07fe66bf76d30c435462c8607fdcc119d7fedb5b275a31d69637635a0711dc.*

*Display version of 31 December 2026: simple formulas are written as plain text, because GitHub renders only a limited number of formulas per page. The content is unchanged.*

# Full-dimensional tori with polynomially decaying actions for the nonlinear wave equation with a random potential V(x) and Dirichlet conditions

## 0. Summary

We consider

```math
y_{tt}-y_{xx}+V(x)y+\mu f(y)=0,\qquad0< x<\pi,\quad y(t,0)=y(t,\pi)=0,
```

with a multiplicative potential V whose Fourier coefficients are random and decay polynomially, and a local odd polynomial nonlinearity (for instance μy<sup>3</sup>).

* **Theorem 1.** Let V = V<sub>1</sub> − 2 ∑<sub>i</sub> v<sub>i</sub> cos 2ix with independent v<sub>i</sub>, uniformly distributed on [−κ<sub>i</sub>,κ<sub>i</sub>], κ<sub>i</sub> ≥ c<sub>0</sub>i<sup>−K</sup>, ‖V‖<sub>∞</sub> small, and M ≥ 2·10<sup>6</sup>(K+1). For every sequence I<sub>j</sub> ∈ [½j<sup>−M</sup>,j<sup>−M</sup>] and small μ there is, with probability at least 1−C|μ|<sup>1/100</sup>, an invariant torus of full dimension, consisting of almost periodic solutions with values in H<sup>2</sup>, with linear flow and rationally independent frequencies ω<sub>j</sub> = λ<sub>j</sub>(V)+O(|μ|<sup>1/7</sup>/j), whose j-th symplectic action is exactly I<sub>j</sub>, and on which the j-th eigenfunction oscillates at the j-th frequency with the amplitude a<sub>j</sub>(1+O(|μ|<sup>1/15</sup>)), a<sub>j</sub> = (2I<sub>j</sub>/λ<sub>j</sub>)<sup>1/2</sup>, uniformly in j. Here λ<sub>j</sub>(V)<sup>2</sup> are the Dirichlet eigenvalues of −∂<sub>x</sub><sup>2</sup>+V.
* **Corollaries.** For almost every potential of this kind the equation with μ = 1 has such tori, with actions of the order Aj<sup>−M</sup>, in every neighbourhood of 0; there are uncountably many.
* The same is true if V(x)y is replaced by V\*y with a random Fourier multiplier V\* (Corollary 3).
* **Theorem 3** (Appendix A): the smallness of ‖V‖<sub>∞</sub> is not needed if −∂<sub>x</sub><sup>2</sup>+V > 0 and either all the coefficients of cos kx, k ≥ 1, are random, with an arbitrary bounded deterministic part of V, or V(π−x) = V(x). For instance, a mass term is admitted.
* **Theorem 4** (Appendix B): if the random Fourier coefficients decay faster than every power, for instance like e<sup>−ai<sup>θ′</sup></sup>, 0 < θ′ < 1 (random potentials of Gevrey classes), there are such tori with the actions I<sub>j</sub> ≈ e<sup>−2𝔯j<sup>θ</sup></sup> for every θ ∈ (θ′,1) and 𝔯 > 0.
* **Theorem 5** (Appendix C): for *small* random potentials up to *real analytic* ones, for instance with coefficients of the size κ<sub>i</sub> = c<sub>0</sub>e<sup>−ai</sup>, there are tori of full dimension with *exponentially* decreasing actions, I<sub>j</sub> ≈ j<sup>−M</sup> e<sup>−2raj</sup> with a large r. Potentials of this smoothness are considered in Bourgain's paper of 1996, where the amplitudes decrease very rapidly. The statement on the normal form coordinates is weaker than in Theorem 1.
* **Theorem 2** is the KAM theorem behind it: an abstract statement on Hamiltonians with frequencies j+O(1/j), whose dependence on independent, uniformly distributed parameters may be polynomially weak.

The meaning of "actions of the order j<sup>−M</sup>" is explained in Section 1.3. In short: the symplectic actions and the amplitudes at the basic frequencies have the exact order j<sup>−M</sup> and j<sup>−(M+1)/2</sup>. The full coefficients ⟨ψ<sub>j</sub>,y(t)⟩ of the solution contain in addition a forced response to the low modes, for which we prove the bound Cj<sup>−3</sup>.

**Ideas.** For the Schrödinger equation with a potential the analogous theorem was proved in the second part of this work ([B]). There the terms which contain high modes have large divisors, except for obvious cases, and can be removed at once. For the wave equation this is not so: λ<sub>a</sub>−λ<sub>b</sub> ≈ a−b, and a combination of low frequencies can be close to λ<sub>a</sub>−λ<sub>b</sub> for infinitely many pairs (a,b) at the same time. We use the following ideas.

(1) *Localisation in the momentum* (Section 3). There is no conservation of momentum, but a monomial q<sup>γ</sup> with the momentum p(γ) = ∑<sub>j</sub> j(α′<sub>j</sub>−α<sub>j</sub>) has a divisor of the order |p(γ)| if |p(γ)| is not small compared with the degree. The normalization flow of Treschev, a flow in the space of Hamiltonians which damps these terms, produces in the time 1 a factor e<sup>−|p(γ)|/4</sup>. After this the highest modes of a monomial come essentially in pairs, and polynomially small actions with a large exponent M are admissible.

(2) *Classes of indices* (Section 4.4). For large j the frequencies are j+O(1/j), and so all the divisors l·ω of vectors l with the same low part and the same charge and momentum of the high part nearly coincide. We decide for the whole class at once whether its terms are removed or postponed. The number of independent decisions is then finite at every level, although the number of terms is not, and the probability that a class is bad is small (Lemma 4.6(c)).

(3) *A KAM iteration in ℓ<sup>s</sup>-quasi-norms*, s = 1/1000, in which the terms of bad classes are not removed but postponed, and are controlled by a conditional expectation, as in [A] and [B]. To make this compatible with (2), all bounds are bounds for class functions, and the bad classes are fixed for 200 consecutive transformations, so that majorants are available which do not depend on them (Sections 4.6, 4.8).

(4) *Weights which change with the level* (Section 4.7). At the transition to the next level a class splits into many classes. Terms with at least three factors in the high modes would then lose more than they gain. The weights β<sub>n,j</sub> = max(1,j/J<sub>n−1</sub>)<sup>D</sup> give a large factor for such terms, and the weight g<sub>n</sub> in the momentum makes them harmless for the other terms.

(5) *Weights with losses* (Appendix C). For analytic potentials the weights β<sub>n,j</sub> have to grow so fast that the other terms become larger at the transition. This is admissible: the loss is compensated by the small probability of the bad classes.

**Conventions.** [A] and [B] denote the first and the second part of this work, the notes "Full-dimensional tori with polynomially decaying actions for lattice Hamiltonians with random frequencies" (file `RESULT.md` in this folder) and "Full-dimensional tori with polynomially decaying actions for the nonlinear Schrödinger equation with a random potential V(x) and Dirichlet conditions" (file `NOTE-NLS-RANDOM-POTENTIAL.md` in this folder), both of 30 December 2026. The present text is self-contained, except for Remark 3 at the end of A.4, which uses a result of the addendum to [B] (file `ADDENDUM-NLS-RANDOM-POTENTIAL.md` in this folder; two auditors have checked this result, see `AUDIT-WAVE-C.md` and `AUDIT-NLS-ADDENDUM.md`); otherwise [A] and [B] are quoted only for comparison. Section 1 contains the results, Section 2 the linear part, Section 3 the localisation in the momentum, Section 4 the abstract KAM theorem, Sections 5–7 the proofs of Theorem 1 and the corollaries, Section 8 says what this does and does not settle, Section 9 what is due to others. The appendices contain three extensions; Theorem 1 does not depend on them. Some letters have two meanings: μ is the coupling constant, but in Section 4 a pair (l,m), and so is λ in Lemma 4.1 and in the proof of Lemma 5.1; s = 1/1000 is an exponent, but in Sections 3 and 6.4 also a time; γ is a multi-index, but γ<sub>i</sub> in (5.7) are numbers; n<sub>1</sub>, n<sub>2</sub>, … are the modes of a monomial, but the n<sub>i</sub> before (5.7) are levels; in Section 4.6 the index n is omitted, so that m stands there for m<sub>n</sub> and also for the second component of μ = (l,m), and K for K<sub>n</sub>; σ, σ′, σ″ are widths in Section 4, but σ, σ′ are exponents in the case (L) of Appendix B.

## 1. Setting and results

### 1.1 The equation

Let V<sub>1</sub> ∈ L<sup>∞</sup>(0,π) be real valued, let κ<sub>i</sub> > 0 (i ≥ 1), and let v = (v<sub>i</sub>)<sub>i≥1</sub> be independent random variables, v<sub>i</sub> uniformly distributed on [−κ<sub>i</sub>,κ<sub>i</sub>]. ℙ is the law of v on 𝒱 = ∏<sub>i</sub> [−κ<sub>i</sub>,κ<sub>i</sub>]. We consider the potentials

```math
V_v(x)=V_1(x)-2\sum_{i\ge1}v_i\cos2ix\quad(0< x<\pi),\qquad\kappa_i\ge c_0i^{-K}\ (i\ge1),\qquad\|V_1\|_\infty+2\sum_{i\ge1}\kappa_i\le\tau_*,\qquad(1.1)
```

where K > 1, c<sub>0</sub> > 0, and τ<sub>\*</sub> ∈ (0,⅛] is an absolute constant, chosen so small that Lemma 2.1 holds; τ<sub>\*</sub> = 1/150 is possible, see the proof of that lemma. For example κ<sub>i</sub> = c<sub>0</sub>i<sup>−K</sup> with small c<sub>0</sub>: *a random potential with polynomially decaying Fourier coefficients.* K may be as large as we like. (Other lower bounds, up to κ<sub>i</sub> ≥ c<sub>0</sub>e<sup>−ai</sup>, are treated in Appendices B and C. Only the lower bound κ<sub>i</sub> ≥ c<sub>0</sub>i<sup>−K</sup> and the summability are used. Further random Fourier coefficients which are independent of v, for instance those of cos(2i−1)x, can be included in V<sub>1</sub>; the results then hold conditionally on V<sub>1</sub>, with constants which do not depend on V<sub>1</sub>.) The last condition in (1.1), the smallness of the potential, is replaced in Appendix A by the positivity of −∂<sub>x</sub><sup>2</sup>+V<sub>v</sub>, if all the coefficients of cos kx, k ≥ 1, are random, and also for symmetric potentials.

The equation is

```math
y_{tt}-y_{xx}+V_v(x)y+\mu f(y)=0\quad(0< x<\pi),\qquad y(t,0)=y(t,\pi)=0,\qquad(1.2)
```

for a real valued function y(t,x), with μ ∈ ℝ and f = G′, G(y) = ∑<sub>p=2</sub><sup>p<sub>max</sub></sup> g<sub>p</sub> y<sup>2p</sup>, |g<sub>p</sub>| ≤ 1; G = ¼y<sup>4</sup> is the cubic equation. The nonlinearity is local, and V<sub>v</sub> acts by multiplication and does not depend on time.

0 < λ<sub>1</sub>(V) < λ<sub>2</sub>(V) < … and ψ<sub>1</sub>, ψ<sub>2</sub>, … are the square roots of the Dirichlet eigenvalues and the real normalised eigenfunctions of −∂<sub>x</sub><sup>2</sup>+V on (0,π), i.e. −ψ<sub>j</sub>″+Vψ<sub>j</sub> = λ<sub>j</sub><sup>2</sup>ψ<sub>j</sub>; the sign of ψ<sub>j</sub> is fixed by ψ<sub>j</sub>′(0) > 0. ⟨f,h⟩ = ∫<sub>0</sub><sup>π</sup> f̄h dx. For a pair (y,z), z = y<sub>t</sub>, we use the complex coordinates

```math
q_j=\Bigl(\frac{\lambda_j}2\Bigr)^{1/2}\langle\psi_j,y\rangle+\mathrm i\,(2\lambda_j)^{-1/2}\langle\psi_j,z\rangle,\qquad y=\sum_j(2\lambda_j)^{-1/2}(q_j+\bar q_j)\psi_j .\qquad(1.3)
```

For μ = 0 the general solution is y = ∑<sub>j</sub> a<sub>j</sub> cos(λ<sub>j</sub> t + ϕ<sub>j</sub>)ψ<sub>j</sub>, so $`q_j=I_j^{1/2}e^{-\mathrm i(\lambda_jt+\phi_j)}`$, with the actions I<sub>j</sub> = |q<sub>j</sub>|<sup>2</sup> = ½λ<sub>j</sub> a<sub>j</sub><sup>2</sup>.

𝕋 = ℝ/2πℤ, and 𝕋<sup>ℕ</sup>, ℕ = {1,2,…}, carries the product topology. 𝐞<sub>j</sub> ∈ ℤ<sup>ℕ</sup> is the j-th unit vector.

### 1.2 The main theorem

**Theorem 1.** *Let K > 1, c<sub>0</sub> > 0, p<sub>max</sub> ≥ 2 and M ≥ 2·10<sup>6</sup>(K+1). There are C ≥ 1 and μ<sub>0</sub> > 0, which depend only on K, c<sub>0</sub>, p<sub>max</sub>, M, with the following property. Let V<sub>1</sub>, (κ<sub>i</sub>), G be as above, 0 < |μ| ≤ μ<sub>0</sub>, and let (I<sub>j</sub>)<sub>j≥1</sub> be any sequence with*

```math
\tfrac12j^{-M}\le I_j\le j^{-M}\qquad(j\ge1).\qquad(1.4)
```

*Then there is a Borel set 𝒢 ⊂ 𝒱 with ℙ(𝒢) ≥ 1−C|μ|<sup>1/100</sup>, such that for every v ∈ 𝒢 there are ω ∈ ℝ<sup>ℕ</sup> and a continuous injective map*

```math
𝒦=(𝒴,𝒵):\ 𝕋^{ℕ}\to\bigl(H^2(0,\pi)\cap H_0^1(0,\pi)\bigr)\times H_0^1(0,\pi)
```

*with the following properties. Let ψ<sub>j</sub>, λ<sub>j</sub> belong to V = V<sub>v</sub>, and let 𝐪<sub>j</sub>(θ) be the coordinates (1.3) of 𝒦(θ).*

*(i) For every θ ∈ 𝕋<sup>ℕ</sup> the function y(t) = 𝒴(θ+tω) is a solution of (1.2) with y<sub>t</sub>(t) = 𝒵(θ+tω), and y ∈ C(ℝ; H<sup>2</sup>∩H<sub>0</sub><sup>1</sup>)∩C<sup>1</sup>(ℝ; H<sub>0</sub><sup>1</sup>)∩C<sup>2</sup>(ℝ; L<sup>2</sup>).*

*(ii) |ω<sub>j</sub>−λ<sub>j</sub>| ≤ C|μ|<sup>1/7</sup>/j for all j, and ∑<sub>j</sub> l<sub>j</sub> ω<sub>j</sub> ≠ 0 for all finitely supported l ∈ ℤ<sup>ℕ</sup>∖{0}.*

*(iii) (Actions.) 𝒦 is continuously differentiable with respect to each θ<sub>j</sub> as a map into H<sub>0</sub><sup>1</sup>×L<sup>2</sup>, and*

```math
\frac1{2\pi}\int_0^{2\pi}\langle𝒵,\partial_{\theta_j}𝒴\rangle\,d\theta_j=I_j\qquad\text{for all }j\ge1\text{ and all values of the other angles.}
```

*(iv) (Amplitudes.) Let a<sub>j</sub> = (2I<sub>j</sub>/λ<sub>j</sub>)<sup>1/2</sup>. For all j ≥ 1 the Fourier coefficient of the function θ ↦ ⟨ψ<sub>j</sub>,𝒴(θ)⟩ at $`e^{-\mathrm i\theta_j}`$ is ½a<sub>j</sub>(1+ϵ<sub>j</sub>) with |ϵ<sub>j</sub>| ≤ C|μ|<sup>1/15</sup>; moreover*

```math
\sup_\theta\Bigl\|𝒴(\theta)-\sum_ja_j\cos\theta_j\,\psi_j\Bigr\|_{L^\infty}\le C|\mu|^{1/15}.
```

*(v) ¼a<sub>j</sub> ≤ sup<sub>θ</sub> |⟨ψ<sub>j</sub>,𝒴(θ)⟩| ≤ Cj<sup>−3</sup> for all j ≥ 1.*

*(vi) (Normal form coordinates.) There is a map Ξ = id+ξ: {q ∈ ℂ<sup>ℕ</sup>: |q<sub>j</sub>| ≤ 4j<sup>−3/2</sup>} → ℂ<sup>ℕ</sup>, depending on V, μ, G but not on (I<sub>j</sub>), which is injective and satisfies |ξ<sub>j</sub>| ≤ C|μ|j<sup>−5/2</sup>, and whose coefficients are the limits of the coefficients of symplectic maps (Lemma 6.1), and there are continuous functions 𝐪<sub>j</sub>′: 𝕋<sup>ℕ</sup> → ℂ, |𝐪<sub>j</sub>′| ≤ 4j<sup>−3/2</sup>, such that*

```math
𝐪(\theta)=\Xi(𝐪'(\theta)),\qquad\bigl||𝐪'_j(\theta)|^2/I_j-1\bigr|\le C|\mu|^{1/15}\quad\text{for all }j\ge1,\ \theta\in𝕋^{ℕ}.
```

By (ii) and the continuity of 𝒦, t ↦ (y(t),y<sub>t</sub>(t)) is almost periodic with values in H<sup>2</sup>×H<sup>1</sup>, every orbit on the torus 𝒦(𝕋<sup>ℕ</sup>) is dense in it, and there is one basic frequency ω<sub>j</sub> for each mode j. This is what we mean by a "torus of full dimension". 𝒦 is a homeomorphism of 𝕋<sup>ℕ</sup> onto its image. The torus is an invariant set, because bounded solutions of (1.2) are determined by their initial values (energy estimate and Gronwall's lemma in H<sub>0</sub><sup>1</sup>×L<sup>2</sup>).

### 1.3 In which sense the actions decay like j<sup>−M</sup>

1. *Symplectic actions.* The number in (iii) is the integral of the canonical one-form ∫<sub>0</sub><sup>π</sup> z dy dx over the j-th basic cycle of the torus, divided by 2π, i.e. the j-th action integral of the torus. Such integrals over closed curves do not change under exact symplectic changes of coordinates; the one here equals I<sub>j</sub> *exactly*. For μ = 0 it is |q<sub>j</sub>|<sup>2</sup>. The integrals depend on the choice of the basis of the cycles. We take the basis given by the angles θ<sub>j</sub> of 𝒦: the j-th angle belongs to the frequency ω<sub>j</sub> = λ<sub>j</sub>+O(|μ|<sup>1/7</sup>/j), and the coefficient of ψ<sub>j</sub> at this frequency is ½a<sub>j</sub>(1+O(|μ|<sup>1/15</sup>)). This basis is distinguished by a property of the torus: among the Fourier coefficients of 𝐪<sub>j</sub> which belong to vectors l with l<sub>i</sub> ≠ 0 for some i ≥ j, the one at −𝐞<sub>j</sub> has a modulus which is larger than the sum of the moduli of all the others, by (6.3); and among the parametrisations of the torus with a linear flow there is, up to a translation of the angles, only one with this property (Lemma 7.1(a)). (With another basis the same torus has other action integrals; for instance the angles θ<sub>1</sub>+θ<sub>2</sub>, θ<sub>2</sub>, θ<sub>3</sub>, … in place of θ<sub>1</sub>, θ<sub>2</sub>, θ<sub>3</sub>, … replace I<sub>2</sub> by I<sub>2</sub>−I<sub>1</sub>.)

2. *Amplitudes in the sense of Bourgain (1996).* He starts from the solution ∑<sub>j</sub> a<sub>j</sub> ψ<sub>j</sub> cos λ<sub>j</sub> t of the linear equation, and the perturbed solution has the same coefficient a<sub>j</sub> at the j-th eigenfunction and the j-th basic frequency, while all other coefficients are small ((6.3)–(6.8) there). By (iv), here the coefficient of ψ<sub>j</sub> cos ω<sub>j</sub> t in the solution 𝒴(tω) is a<sub>j</sub>(1+O(|μ|<sup>1/15</sup>)), uniformly in j: *the amplitudes are of the exact order j<sup>−(M+1)/2</sup>*, and all the rest is small in the maximum norm.

3. *Fourier coefficients of the solution.* For the full coefficients ⟨ψ<sub>j</sub>,y(t)⟩ we have the two-sided estimate (v). We do not claim |𝐪<sub>j</sub>|<sup>2</sup> ≈ I<sub>j</sub> for large j, and there is no reason for it: the low modes, which have amplitudes of order one, force in the mode j an oscillation with combinations of the low frequencies, whose size is limited only by the regularity of V. For typical v and large j it is much larger than a<sub>j</sub>. To first order in μ the response of the mode j to the first mode alone is, for the cubic equation, $`-\mu a_1^3\langle\psi_j,\psi_1^3\rangle\bigl(\frac34\cos\theta_1/(\lambda_j^2-\lambda_1^2)+\frac14\cos3\theta_1/(\lambda_j^2-9\lambda_1^2)\bigr)`$. For V<sub>1</sub> = 0, odd j ≥ 5 and to first order in v one has $`\langle\psi_j,\psi_1^3\rangle=(\pi j^2)^{-1}(v_{(j+3)/2}-3v_{(j+1)/2}+3v_{(j-1)/2}-v_{(j-3)/2})+O(j^{-3}\max|v_i|)`$, the maximum over the four indices i which occur here. So for κ<sub>i</sub> = c<sub>0</sub>i<sup>−K</sup> this response is typically of the order |μ|j<sup>−K−4</sup>, whereas a<sub>j</sub> ≤ 2j<sup>−(M+1)/2</sup> and M ≥ 2·10<sup>6</sup>(K+1). (This is a computation to first order, not a proof.) The exact order j<sup>−M</sup> is therefore a statement on the symplectic actions, on the components of the solution with the frequencies ω<sub>j</sub> and on the coordinates q′ of (vi). It is not a statement on the size of the full coefficients or on the smoothness of y, which is limited by the smoothness of V, for every decay of the actions. This forced response is no free oscillation: it is a function of the other angles. The map Ξ in (vi) removes it. In the coordinates q′ *every point* of the torus satisfies |q<sub>j</sub>′|<sup>2</sup> = I<sub>j</sub>(1+O(|μ|<sup>1/15</sup>)) for all j.

In any case the coefficients of the solutions do not decrease rapidly: sup<sub>t</sub> |⟨ψ<sub>j</sub>,y(t)⟩| ≥ ¼a<sub>j</sub> ≥ ⅛j<sup>−(M+1)/2</sup> for all j. By item 3 this lower bound is, for large j, far below the typical size.

### 1.4 Small solutions of a fixed equation

**Corollary 1.** *Let K, c<sub>0</sub>, p<sub>max</sub>, M, V<sub>1</sub>, (κ<sub>i</sub>), G, (I<sub>j</sub>) be as in Theorem 1, and A<sub>i</sub> = i<sup>−200</sup>. For almost every v ∈ 𝒱 there is i<sub>0</sub>(v) such that for every i ≥ i<sub>0</sub>(v) the equation (1.2) with μ = 1 has an invariant torus of full dimension with the properties (i)–(vi) of Theorem 1 up to scaling: the actions are A<sub>i</sub> I<sub>j</sub>, |μ| is replaced by A<sub>i</sub> in all error terms, and the bounds for 𝒦, 𝐪<sub>j</sub>, 𝐪′<sub>j</sub>, ξ<sub>j</sub> and the radii in the domain of Ξ are multiplied by A<sub>i</sub><sup>1/2</sup>. The tori tend to 0 in H<sup>2</sup>×H<sup>1</sup> for i → ∞.*

**Corollary 2.** *Let in addition 𝔞 = (𝔞<sub>j</sub>)<sub>j≥1</sub> be uniformly distributed on [½,1]<sup>ℕ</sup>, independent of v, and I<sub>j</sub> = I<sub>j</sub><sup>𝔞</sup> = 𝔞<sub>j</sub> j<sup>−M</sup>.*

*(a) For 0 < |μ| ≤ μ<sub>0</sub> there is a set of v of probability at least 1−C|μ|<sup>1/200</sup> such that for every v in it the torus of Theorem 1 with I = I<sup>𝔞</sup> exists for all 𝔞 outside a set of measure at most |μ|<sup>1/200</sup>.*

*(b) For almost every v the following holds: every neighbourhood of 0 in (H<sup>2</sup>∩H<sub>0</sub><sup>1</sup>)×H<sub>0</sub><sup>1</sup> contains uncountably many pairwise disjoint invariant tori of full dimension of the equation (1.2) with μ = 1, on each of which the flow is linear with rationally independent frequencies and the actions in the sense of (iii) lie between ½Aj<sup>−M</sup> and Aj<sup>−M</sup> for all j, with some A > 0 depending on the torus.*

In fact, for fixed v and μ *all* the tori of Theorem 1 which belong to different sequences (I<sub>j</sub>) are disjoint: if |μ| is small and v belongs to the sets 𝒢 of two such sequences, then the two tori have no common point (Lemma 7.1(b)).

### 1.5 Fourier multipliers

The proof also applies, with simplifications, to the equation in which the potential is replaced by a Fourier multiplier. This is the setting of most papers on tori of full dimension.

**Corollary 3.** *Let 0 < τ ≤ 1/20, let V<sub>j</sub> (j ≥ 1) be independent and uniformly distributed on [−τ,τ], and let V\* be the operator with V\*sin jx = V<sub>j</sub> sin jx. Theorem 1 and Corollaries 1 and 2 hold for the equation*

```math
y_{tt}-y_{xx}+V*y+\mu f(y)=0\quad(0< x<\pi),\qquad y(t,0)=y(t,\pi)=0,
```

*with λ<sub>j</sub> = (j<sup>2</sup>+V<sub>j</sub>)<sup>1/2</sup>, ψ<sub>j</sub> = (2/π)<sup>1/2</sup> sin jx, for every M ≥ 2·10<sup>6</sup> and with constants which depend on τ, p<sub>max</sub>, M only.*

### 1.6 Remark on the quantifiers

For given μ (or A), G, V<sub>1</sub> and given (I<sub>j</sub>) the exceptional set of v depends on (I<sub>j</sub>). Theorem 1 is a statement of the type "for most potentials, one torus for each prescribed sequence of actions". Corollary 2 turns it by Fubini's theorem into a statement on most sequences for a fixed typical potential. We do not prove that the union of the tori has positive measure for some natural measure on the phase space.

## 2. The linear part and the nonlinearity in the coordinates of the eigenfunctions

### 2.1 Eigenvalues and eigenfunctions

For N ≥ 1 let V<sup>(N)</sup> = V<sub>1</sub> − 2 ∑<sub>i=1</sub><sup>N</sup> v<sub>i</sub> cos 2ix, v ∈ 𝒱<sub>N</sub> = ∏<sub>i=1</sub><sup>N</sup> [−κ<sub>i</sub>,κ<sub>i</sub>]. Then ‖V<sup>(N)</sup>‖<sub>∞</sub> ≤ τ<sub>\*</sub>. Let ψ<sup>(N)</sup><sub>j</sub> (j ≥ 1) be the real normalised Dirichlet eigenfunctions of −∂<sub>x</sub><sup>2</sup>+V<sup>(N)</sup> on (0,π) and (λ<sub>j</sub><sup>(N)</sup>)<sup>2</sup>, λ<sub>j</sub><sup>(N)</sup> > 0, the eigenvalues, in increasing order. $`\varphi_a=\sqrt{2/\pi}\sin ax`$, ⟨f,h⟩ = ∫<sub>0</sub><sup>π</sup> f̄h dx, U<sub>aj</sub> = ⟨φ<sub>a</sub>,ψ<sub>j</sub><sup>(N)</sup>⟩. The upper index (N) is omitted in this section. The parameters which are adapted to the frequencies λ<sub>j</sub> are

```math
\tilde v_i=\frac{v_i}{2i},\qquad\text{uniformly distributed in }[-\tilde\kappa_i,\tilde\kappa_i],\quad\tilde\kappa_i=\frac{\kappa_i}{2i}\ge\tfrac12c_0i^{-K-1},\qquad(2.1)
```

because ∂<sub>v<sub>j</sub></sub> λ<sub>j</sub><sup>2</sup> ≈ 1 and λ<sub>j</sub> ≈ j. For functions of v ∈ 𝒱<sub>N</sub> let

```math
\|f\|_{(0)}=\sup|f|,\qquad\|f\|_{(1)}=\sup|f|+\sum_{i\le N}\sup|\partial_{\tilde v_i}f|=\sup|f|+\sum_{i\le N}2i\,\sup|\partial_{v_i}f| .
```

Both norms are submultiplicative, and by the product rule

```math
\Bigl\|\prod_lf_l\Bigr\|_{(1)}\le\sum_l\|f_l\|_{(1)}\prod_{l'\ne l}\|f_{l'}\|_{(0)}.\qquad(2.2)
```

**Lemma 2.1.** *There are absolute constants τ<sub>0</sub> > 0 and C such that for τ<sub>\*</sub> ≤ τ<sub>0</sub>, all N and all j, a ≥ 1 (with the sign of ψ<sub>j</sub> such that U<sub>jj</sub> > 0) the following holds. λ<sub>j</sub> and U<sub>aj</sub> are C<sup>1</sup> on 𝒱<sub>N</sub>, and*

*(a) $`|\lambda_j-j|\le\frac1{10j}`$, and ∑<sub>i≤N</sub> sup|∂<sub>ṽ<sub>i</sub></sub>(λ<sub>j</sub>−ṽ<sub>j</sub>)| ≤ 1/16 for j ≤ N;*

*(b) ‖U<sub>aj</sub>‖<sub>(0)</sub> ≤ C|a<sup>2</sup>−j<sup>2</sup>|<sup>−1</sup> and ‖U<sub>aj</sub>‖<sub>(1)</sub> ≤ C|a−j|<sup>−1</sup> for a ≠ j, ‖U<sub>jj</sub>‖<sub>(1)</sub> ≤ C;*

*(c) ‖(2λ<sub>j</sub>)<sup>−1/2</sup>‖<sub>(1)</sub> ≤ Cj<sup>−1/2</sup> for j ≤ N.*

*Proof.* The min–max principle gives |λ<sub>j</sub><sup>2</sup>−j<sup>2</sup>| ≤ τ<sub>\*</sub>, so |λ<sub>j</sub>−j| ≤ τ<sub>\*</sub> / j. The eigenvalues are simple, |λ<sub>j</sub><sup>2</sup>−a<sup>2</sup>|, |λ<sub>j</sub><sup>2</sup>−λ<sub>a</sub><sup>2</sup>| ≥ ½|j<sup>2</sup>−a<sup>2</sup>| for a ≠ j, and λ<sub>j</sub>, ψ<sub>j</sub> are real analytic in v in a neighbourhood of 𝒱<sub>N</sub>.

*An ℓ<sup>2</sup> bound.* From (λ<sub>j</sub><sup>2</sup>−a<sup>2</sup>)U<sub>aj</sub> = ⟨φ<sub>a</sub>,V<sup>(N)</sup> ψ<sub>j</sub>⟩ we get |U<sub>aj</sub>| ≤ ū<sub>aj</sub> := 2τ<sub>\*</sub> / |a<sup>2</sup>−j<sup>2</sup>| for a ≠ j; let ū<sub>jj</sub> = 1. As ∑<sub>a≠j</sub> |a<sup>2</sup>−j<sup>2</sup>|<sup>−1</sup> ≤ 41/48, ∑<sub>a</sub> ū<sub>aj</sub> ≤ 1+2τ<sub>\*</sub> and 0 ≤ 1−U<sub>jj</sub><sup>2</sup> = ∑<sub>a≠j</sub> U<sub>aj</sub><sup>2</sup> ≤ 4τ<sub>\*</sub><sup>2</sup>. The matrix W<sub>ab</sub> = ⟨φ<sub>a</sub>,V<sup>(N)</sup> φ<sub>b</sub>⟩ satisfies

```math
\partial_{v_i}W_{ab}=𝟏_{\{a+b=2i\}}-𝟏_{\{|a-b|=2i\}},\qquad\sum_ii\,|\partial_{v_i}W_{ab}|\le\tfrac{a+b}2+\tfrac{|a-b|}2=\max(a,b),\qquad(2.3)
```

since 2 sin ax sin bx = cos(a−b)x−cos(a+b)x and $`\int_0^\pi\cos2ix\cos mx\,dx=\frac\pi2𝟏_{\{|m|=2i\}}`$ for m ∈ ℤ, i ≥ 1. Let W<sup>1</sup><sub>ab</sub> = ⟨φ<sub>a</sub>,V<sub>1</sub>φ<sub>b</sub>⟩, W<sup>κ</sup><sub>ab</sub> = ∑<sub>i≤N</sub> κ<sub>i</sub>|∂<sub>v<sub>i</sub></sub> W<sub>ab</sub>|, and

```math
s_{aj}=\sum_b\bar u_{bj}\bigl(|W^1_{ab}|+W^\kappa_{ab}\bigr).
```

Then |⟨φ<sub>a</sub>,V<sup>(N)</sup> ψ<sub>j</sub>⟩| ≤ s<sub>aj</sub> for all v. The ℓ<sup>2</sup>-norm of a ↦ |W<sup>1</sup><sub>ab</sub>| is ‖V<sub>1</sub>φ<sub>b</sub>‖<sub>L<sup>2</sup></sub> ≤ ‖V<sub>1</sub>‖<sub>∞</sub>, and the ℓ<sup>1</sup>-norm of a ↦ W<sup>κ</sup><sub>ab</sub> is at most 2 ∑<sub>i</sub> κ<sub>i</sub> (for given b, i there are at most two a). Hence ‖s<sub>·j</sub>‖<sub>ℓ<sup>2</sup></sub> ≤ τ<sub>\*</sub>(1+2τ<sub>\*</sub>). It follows that

```math
|U_{aj}|\le\tilde u_{aj}:=\frac{2s_{aj}}{|a^2-j^2|}\ (a\ne j),\quad\tilde u_{jj}:=1;\qquad\sum_{a\ne j}\max(a,j)\,\tilde u_{aj}\le2\sum_{a\ne j}\frac{s_{aj}}{|a-j|}\le C\tau_* .\qquad(2.4)
```

(a) By first order perturbation theory $`\partial_{v_i}(\lambda_j^2-v_j)=\sum_{a,b}(U_{aj}U_{bj}-\delta_{aj}\delta_{bj})\partial_{v_i}W_{ab}`$ for j ≤ N, because ∂<sub>v<sub>i</sub></sub> W<sub>jj</sub> = δ<sub>ij</sub> by (2.3) with i ≥ 1. Since ∂<sub>v<sub>i</sub></sub> W<sub>ab</sub> does not depend on v, (2.3) and (2.4) give

```math
\sum_ii\sup|\partial_{v_i}(\lambda_j^2-v_j)|\le j\sum_{a\ne j}\tilde u_{aj}^2+2\sum_{a\ne j}\max(a,j)\tilde u_{aj}+\sum_{a,b\ne j}\max(a,b)\tilde u_{aj}\tilde u_{bj}\le C\tau_* .
```

As $`\partial_{\tilde v_i}(\lambda_j-\tilde v_j)=\frac i{\lambda_j}\partial_{v_i}(\lambda_j^2-v_j)+\delta_{ij}\bigl(\frac j{\lambda_j}-1\bigr)`$, (a) follows if τ<sub>\*</sub> is small. (By (2.4) with ∑<sub>a≠j</sub> |a−j|<sup>−2</sup> ≤ π<sup>2</sup>/3 one sees that τ<sub>0</sub> = 1/150 is possible.)

(b) The first bound is clear. From $`\partial_{v_i}\psi_j=\sum_{b\ne j}\psi_b\langle\psi_b,(\partial_{v_i}V^{(N)})\psi_j\rangle(\lambda_j^2-\lambda_b^2)^{-1}`$ and (2.3)

```math
\sum_i2i\sup|\partial_{v_i}U_{aj}|\le\sum_{b\ne j}\tilde u_{ab}\frac{2}{|j^2-b^2|}\sum_{c,d}\tilde u_{cb}\tilde u_{dj}\,2\max(c,d).
```

As max(c,d) ≤ max(c,b)+max(d,j), the sum over c, d is at most C(b+j) by (2.4). So the right hand side is at most C ∑<sub>b≠j</sub> ũ<sub>ab</sub>|j−b|<sup>−1</sup>. For a = j this is ≤ C. For a ≠ j the term b = a is |j−a|<sup>−1</sup>. For the others we use ũ<sub>ab</sub> ≤ C|a−b|<sup>−1</sup>(a+b)<sup>−1</sup> and $`\frac1{|a-b||b-j|}\le\frac1{|a-j|}\bigl(\frac1{|a-b|}+\frac1{|b-j|}\bigr)`$, and get at most $`\frac C{|a-j|}\sum_b\frac1b\bigl(\frac1{|a-b|}+\frac1{|b-j|}\bigr)\le\frac C{|a-j|}`$.

(c) $`\partial_{\tilde v_i}(2\lambda_j)^{-1/2}=-\frac12(2\lambda_j)^{-1/2}\lambda_j^{-1}\partial_{\tilde v_i}\lambda_j`$, and ∑<sub>i</sub> sup|∂<sub>ṽ<sub>i</sub></sub> λ<sub>j</sub>| ≤ 2 by (a). ∎

The condition U<sub>jj</sub> > 0 is equivalent to ψ<sub>j</sub>′(0) > 0: for the potentials τV<sup>(N)</sup>, 0 ≤ τ ≤ 1, both numbers are different from 0 and depend continuously on τ, and for τ = 0 they have the same sign.

### 2.2 The nonlinearity

Let q ∈ ℂ<sup>N</sup>, and let q̄ be treated as an independent variable. Put

```math
y=\sum_{j\le N}(2\lambda_j)^{-1/2}(q_j+\bar q_j)\psi_j,\qquad P^{(N)}(q,\bar q)=\mu\int_0^\pi G(y)\,dx,\qquad G(y)=\sum_{p=2}^{p_{\max}}g_py^{2p}.
```

For multi-indices γ = (α,α′) ∈ ℕ<sub>0</sub><sup>N</sup>×ℕ<sub>0</sub><sup>N</sup> let q<sup>γ</sup> = ∏<sub>j</sub> q<sub>j</sub><sup>α<sub>j</sub></sup> q̄<sub>j</sub><sup>α′<sub>j</sub></sup>, d<sub>j</sub>(γ) = α<sub>j</sub>+α<sub>j</sub>′, |γ| = ∑<sub>j</sub> d<sub>j</sub>(γ), Π(γ) = ∏<sub>j</sub> j<sup>d<sub>j</sub>(γ)</sup>. P<sup>(N)</sup> = ∑<sub>γ</sub> P<sub>γ</sub> q<sup>γ</sup> is a polynomial with |γ| ∈ {4,6,…,2p<sub>max</sub>}, and it is real, i.e. $`P_{(\alpha',\alpha)}=\overline{P_{(\alpha,\alpha')}}`$.

**Lemma 2.2.** *For ρ ≥ 1 there is a constant C(ρ,p<sub>max</sub>) such that for all N, k ≤ N and i = 0, 1*

```math
k^{4-i}\sum_\gamma d_k(\gamma)\,\|P_\gamma\|_{(i)}\,\rho^{|\gamma|-2}\,\Pi(\gamma)^{-3/2}\le C(\rho,p_{\max})\,|\mu| .
```

*Proof.* P<sup>(N)</sup> is the sum over p and j<sub>1</sub>, …, j<sub>2p</sub> of $`\mu g_p\prod_l(2\lambda_{j_l})^{-1/2}(q_{j_l}+\bar q_{j_l})\int\psi_{j_1}\cdots\psi_{j_{2p}}dx`$. By (2.2) and Lemma 2.1(c) it suffices to show, with C depending on p, that for i = 0, 1

```math
S_i(k)=\sum_{j_2,\dots,j_{2p}}\Bigl\|\int\psi_k\psi_{j_2}\cdots\psi_{j_{2p}}dx\Bigr\|_{(i)}\prod_{l\ge2}j_l^{-2}\le Ck^{-2+i}:
```

the factor k<sup>−3/2</sup> k<sup>−1/2</sup> comes from Π(γ)<sup>−3/2</sup> and (2λ<sub>k</sub>)<sup>−1/2</sup>, and 4−i−2−2+i = 0.

We need the following sums. By Lemma 2.1(b), for all a, and in the same way with a and j interchanged,

```math
\sum_j\|U_{aj}\|_{(0)}j^{-2}\le Ca^{-2},\qquad\sum_j\|U_{aj}\|_{(1)}j^{-2}\le Ca^{-1},\qquad\sum_j\|U_{aj}\|_{(0)}j^{-1}\le Ca^{-1}:\qquad(2.5)
```

consider separately j < a/2, a/2 ≤ j ≤ 2a and j > 2a. (In the second sum the three parts are ≤ Ca<sup>−1</sup>, Ca<sup>−2</sup> log(2a), Ca<sup>−2</sup>.)

We insert ψ<sub>j</sub> = ∑<sub>a</sub> U<sub>aj</sub> φ<sub>a</sub>. Let s(a) = ∫<sub>0</sub><sup>π</sup> φ<sub>a<sub>1</sub></sub> ⋯φ<sub>a<sub>2p</sub></sub> dx; |s(a)| ≤ π, and s(a) = 0 unless ±a<sub>1</sub>±…±a<sub>2p</sub> = 0 for some choice of the signs, since a product of an even number of sines is a combination of the functions cos(±a<sub>1</sub>±…±a<sub>2p</sub>)x. So, if s(a) ≠ 0, each a<sub>l</sub> is determined by the others up to 2<sup>2p−1</sup> possibilities, and a<sub>l</sub> ≥ a<sub>1</sub>/(2p−1) for some l ≥ 2.

i = 0: By (2.5) $`S_0(k)\le C\sum_{a_1}\|U_{a_1k}\|_{(0)}\sum_{a_2,\dots,a_{2p}}|s(a)|\prod_{l\ge2}a_l^{-2}`$. The inner sum is at most Ca<sub>1</sub><sup>−2</sup>, and by (2.5) S<sub>0</sub>(k) ≤ Ck<sup>−2</sup>.

i = 1: By (2.2) one factor is measured in ‖·‖<sub>(1)</sub> and the others in ‖·‖<sub>(0)</sub>. (The derivatives ∂<sub>v<sub>i</sub></sub> ψ<sub>j</sub> belong to L<sup>2</sup>(0,π) and the other factors are bounded functions, so the expansion of the differentiated factor in the φ<sub>a</sub> may be inserted.) If this factor is ψ<sub>k</sub>, we get C ∑<sub>a<sub>1</sub></sub> ‖U<sub>a<sub>1</sub>k</sub>‖<sub>(1)</sub> a<sub>1</sub><sup>−2</sup> ≤ Ck<sup>−1</sup>. If it is ψ<sub>j<sub>2</sub></sub>, say, we get C ∑<sub>a<sub>1</sub></sub> ‖U<sub>a<sub>1</sub>k</sub>‖<sub>(0)</sub> t(a<sub>1</sub>) with $`t(a_1)=\sum_{a_2,\dots,a_{2p}}|s(a)|\,a_2^{-1}\prod_{l\ge3}a_l^{-2}`$. In the terms with a<sub>2</sub> ≥ a<sub>1</sub>/(2p−1) we sum over a<sub>3</sub>, …, a<sub>2p</sub>, and in those with a<sub>l</sub> ≥ a<sub>1</sub>/(2p−1), l ≥ 3, we use a<sub>2</sub><sup>−1</sup> ≤ 1 and ∑<sub>a≥a<sub>1</sub>/(2p−1)</sub> a<sup>−2</sup> ≤ Ca<sub>1</sub><sup>−1</sup>; in both cases a<sub>2</sub> is determined by the others up to a bounded number of possibilities. So t(a<sub>1</sub>) ≤ Ca<sub>1</sub><sup>−1</sup>, and by (2.5) the sum over a<sub>1</sub> is at most Ck<sup>−1</sup>. ∎

In Lemma 2.2 the gain of the factor k<sup>−1</sup> (for i = 0) in comparison with the Schrödinger equation expresses that the nonlinearity of the wave equation is smoothing of order one in the variables q<sub>j</sub>.

## 3. A normal form without small divisors

### 3.1 The statement

N is fixed in this section, all constants are independent of N. We use the notation of Section 2.2. The equations of a Hamiltonian H(q,q̄) are $`\mathrm i\dot q_j=\partial_{\bar q_j}H`$, $`-\mathrm i\dot{\bar q}_j=\partial_{q_j}H`$, i.e. ẋ = {x,H} with

```math
\{A,B\}=-\mathrm i\sum_j\bigl(\partial_{q_j}A\,\partial_{\bar q_j}B-\partial_{\bar q_j}A\,\partial_{q_j}B\bigr).
```

For γ = (α,α′) let

```math
p(\gamma)=\sum_jj(\alpha_j'-\alpha_j),\qquad D_\gamma=\sum_j(\alpha'_j-\alpha_j)\lambda_j,\qquad\{𝒩,q^\gamma\}=-\mathrm iD_\gamma q^\gamma\ \text{ for }𝒩=\sum_j\lambda_jq_j\bar q_j .
```

γ is called *fast* if |p(γ)| ≥ ¼|γ|. By Lemma 2.1(a) |D<sub>γ</sub>−p(γ)| ≤ ⅒|γ|. So for fast γ

```math
\mathrm{sgn}\,D_\gamma=\mathrm{sgn}\,p(\gamma),\qquad|D_\gamma|\ge\tfrac12|p(\gamma)|\qquad\text{on }𝒱_N .\qquad(3.1)
```

We do not remove the fast monomials. The *normalization flow* of Treschev (see Section 9), which is a flow in the space of Hamiltonians, makes them small for large |p(γ)| already after the time 1, and this is all we need: *after the transformation the coefficients contain the factor e<sup>−|p(γ)|/4</sup>.*

**Proposition 3.1.** *There is an absolute constant ε<sub>1</sub> > 0 such that the following holds for every ρ ≥ 1. Let P = ∑<sub>|γ|≥4</sub> P<sub>γ</sub> q<sup>γ</sup> be a real series with coefficients in C<sup>1</sup>(𝒱<sub>N</sub>) and*

```math
\max_{i=0,1}\ \sup_kk^{4-i}\sum_\gamma d_k(\gamma)\|P_\gamma\|_{(i)}\,\rho^{|\gamma|-2}\Pi(\gamma)^{-3/2}\le\varepsilon\le\varepsilon_1 .\qquad(3.2)
```

*Then there is for every v ∈ 𝒱<sub>N</sub> a real analytic symplectic map Ξ = id+ξ, defined on {|q<sub>j</sub>|,|q̄<sub>j</sub>| ≤ e<sup>−7</sup>ρj<sup>−3/2</sup>}, such that (𝒩+P)∘Ξ = 𝒩+P′ with a real series P′ = ∑<sub>|γ|≥4</sub> P′<sub>γ</sub> q<sup>γ</sup>, and for i = 0, 1, k ≤ N*

```math
k^{4-i}\sum_\gamma d_k(\gamma)\,\|P'_\gamma\|_{(i)}\,(e^{-6}\rho)^{|\gamma|-2}\,e^{|p(\gamma)|/4}\,\Pi(\gamma)^{-3/2}\le2\varepsilon ,\qquad(3.3)
```

```math
\sum_\gamma\|\xi_{k,\gamma}\|_{(0)}\,(e^{-7}\rho)^{|\gamma|}\,\Pi(\gamma)^{-3/2}\le\rho\,\varepsilon\,k^{-5/2},\qquad(3.4)
```

*where ξ<sub>k</sub> = ∑<sub>γ</sub> ξ<sub>k,γ</sub> q<sup>γ</sup> is the q<sub>k</sub>-component of ξ; the q̄<sub>k</sub>-component is obtained by complex conjugation.*

### 3.2 The flow in the space of Hamiltonians

*Proof of Proposition 3.1.* We look for a family P(t) = ∑<sub>γ</sub> P<sub>γ</sub>(t)q<sup>γ</sup>, 0 ≤ t ≤ 1, with P(0) = P and

```math
\frac d{dt}(𝒩+P(t))=\{𝒩+P(t),F(t)\},\qquad F(t)=-\mathrm i\sum_{\gamma\text{ fast}}\,\mathrm{sgn}(D_\gamma)P_\gamma(t)q^\gamma.\qquad(3.5)
```

F(t) is real if P(t) is, since D<sub>(α′,α)</sub> = −D<sub>(α,α′)</sub>. By (3.1) the signs do not depend on v. As {𝒩,F} = −∑<sub>fast</sub> |D<sub>γ</sub>|P<sub>γ</sub> q<sup>γ</sup>, (3.5) means

```math
\frac d{dt}P_\gamma=-𝟏_{\{\gamma\text{ fast}\}}|D_\gamma|P_\gamma+\{P,F\}_\gamma .\qquad(3.6)
```

All γ have |γ| ≥ 4, and a bracket of monomials of degrees r<sub>1</sub>, r<sub>2</sub> ≥ 4 has the degree r<sub>1</sub>+r<sub>2</sub>−2 > max(r<sub>1</sub>,r<sub>2</sub>). So for |γ| = r the bracket in (3.6) contains only finitely many coefficients, of degrees < r, and (3.6) can be solved degree by degree: it is a linear equation for P<sub>γ</sub> with a known inhomogeneity. The solutions are C<sup>1</sup> functions of v.

*Estimate.* Let i ∈ {0,1}, w<sub>γ</sub>(t) = (e<sup>−6t</sup> ρ)<sup>|γ|−2</sup> e<sup>t|p(γ)|/4</sup> and

```math
\tilde P_\gamma=\sup_{0\le t\le1}w_\gamma(t)\|P_\gamma(t)\|_{(i)},\qquad𝐧_k(a)=k^{4-i}\sum_\gamma d_k(\gamma)\,a_\gamma\,\Pi(\gamma)^{-3/2},\quad𝐧(a)=\sup_k𝐧_k(a)\quad(a_\gamma\ge0).
```

*Duhamel's formula.* For 0 ≤ s ≤ t ≤ 1 we have

```math
w_\gamma(t)\,\bigl\|e^{-(t-s)|D_\gamma|𝟏_{\rm fast}}\bigr\|_{(i)}\le e^{-(t-s)|\gamma|}\,w_\gamma(s).\qquad(3.7)
```

Indeed, let τ = t−s; note |γ|−2 ≥ ½|γ|. If γ is not fast, then w<sub>γ</sub>(t)/w<sub>γ</sub>(s) ≤ e<sup>−3τ|γ|+τ|γ|/16</sup>. If γ is fast, then by (3.1) and $`\sum_i\sup|\partial_{\tilde v_i}D_\gamma|\le\frac{17}{16}|\gamma|`$ (Lemma 2.1(a)) the norm of the exponential is at most e<sup>−τ|p(γ)|/2</sup>(1+2τ|γ|), and the left side divided by w<sub>γ</sub>(s) is at most e<sup>−3τ|γ|+τ|p|/4−τ|p|/2</sup>(1+2τ|γ|) ≤ e<sup>−3τ|γ|+2τ|γ|</sup>.

If q<sup>γ′</sup> contains q<sub>l</sub> and q<sup>γ″</sup> contains q̄<sub>l</sub> (or conversely) and q<sup>γ</sup> = q<sup>γ′</sup> q<sup>γ″</sup>/(q<sub>l</sub> q̄<sub>l</sub>), then |γ|−2 = (|γ′|−2)+(|γ″|−2), p(γ) = p(γ′)+p(γ″), so w<sub>γ</sub>(s) ≤ w<sub>γ′</sub>(s)w<sub>γ″</sub>(s). The coefficient of q<sup>γ</sup> in {q<sup>γ′</sup>,q<sup>γ″</sup>} which comes from the index l in the bracket is at most d<sub>l</sub>(γ′)d<sub>l</sub>(γ″) in absolute value. As ‖F<sub>γ</sub>‖<sub>(i)</sub> ≤ ‖P<sub>γ</sub>‖<sub>(i)</sub>, (3.6), (3.7) and ∫<sub>0</sub><sup>t</sup> e<sup>−(t−s)|γ|</sup> ds ≤ |γ|<sup>−1</sup> imply

```math
\tilde P_\gamma\le\rho^{|\gamma|-2}\|P_\gamma\|_{(i)}+\frac1{|\gamma|}\sum_l\ \sum_{\gamma',\gamma''}d_l(\gamma')d_l(\gamma'')\,\tilde P_{\gamma'}\tilde P_{\gamma''},\qquad(3.8)
```

where the inner sum is over the pairs which produce γ by removing q<sub>l</sub> q̄<sub>l</sub>.

*Summation.* For r ≥ 2 let u<sub>r</sub> = 𝐧(P̃𝟏<sub>{|γ|≤r}</sub>), so u<sub>2</sub> = 0. We insert (3.8) into the definition of 𝐧<sub>k</sub>. In (3.8) we have Π(γ)<sup>−3/2</sup> = Π(γ′)<sup>−3/2</sup> Π(γ″)<sup>−3/2</sup> l<sup>3</sup>, d<sub>k</sub>(γ) ≤ d<sub>k</sub>(γ′)+d<sub>k</sub>(γ″) and |γ| = |γ′|+|γ″|−2, so |γ′|, |γ″| ≤ |γ|−2. In the terms with d<sub>k</sub>(γ′) we sum first over γ″: since 4−i ≥ 3,

```math
\sum_{|\gamma''|\le r-2}l^3d_l(\gamma'')\tilde P_{\gamma''}\Pi(\gamma'')^{-3/2}\le l^{3-(4-i)}\,u_{r-2}\le u_{r-2},
```

then over l, using ∑<sub>l</sub> d<sub>l</sub>(γ′) = |γ′| ≤ |γ|, and then over γ′. In the terms with d<sub>k</sub>(γ″) the roles are interchanged. The result is

```math
u_r\le\varepsilon+2u_{r-2}^2\qquad(r\ge4).
```

By induction u<sub>r</sub> ≤ 2ε for all r, if ε ≤ ⅛. For r → ∞ and t = 1 this is (3.3) with P′ = P(1).

### 3.3 The transformation

By (3.3), which holds for all t ∈ [0,1] with w<sub>γ</sub>(t) ≥ (e<sup>−6</sup>ρ)<sup>|γ|−2</sup> in place of the weight, the series P(t) and F(t) converge for |q<sub>j</sub>|, |q̄<sub>j</sub>| ≤ e<sup>−6</sup>ρj<sup>−3/2</sup>. Let r<sub>0</sub> = e<sup>−6</sup>ρ and R = e<sup>−7</sup>ρ. For power series f = ∑<sub>γ</sub> f<sub>γ</sub> q<sup>γ</sup> (for fixed v, or with ‖f<sub>γ</sub>‖ = ‖f<sub>γ</sub>‖<sub>(0)</sub>) let |f|<sub>R</sub> = ∑<sub>γ</sub> ‖f<sub>γ</sub>‖R<sup>|γ|</sup> Π(γ)<sup>−3/2</sup>; this norm is submultiplicative, and |q<sub>j</sub>|<sub>R</sub> = Rj<sup>−3/2</sup>. Let $`X_k(t)=-\mathrm i\partial_{\bar q_k}F(t)`$, $`\bar X_k(t)=\mathrm i\partial_{q_k}F(t)`$. If η = (η<sub>j</sub>,η̄<sub>j</sub>) are power series with |q<sub>j</sub>+η<sub>j</sub>|<sub>R</sub>, |q̄<sub>j</sub>+η̄<sub>j</sub>|<sub>R</sub> ≤ r<sub>0</sub>j<sup>−3/2</sup>, then by (3.3) with i = 0

```math
|X_k(t)\circ(\mathrm{id}+\eta)|_R\le\sum_\gamma d_k(\gamma)\|F_\gamma(t)\|r_0^{|\gamma|-1}\Pi(\gamma)^{-3/2}k^{3/2}\le2\varepsilon r_0k^{-5/2},\qquad(3.9)
```

and the same for X̄<sub>k</sub>. If sup<sub>j</sub> j<sup>3/2</sup>|η<sub>j</sub>|<sub>R</sub> ≤ R and the same holds for η̄<sub>j</sub> and for a second family η′, then, since $`2R=\frac2er_0`$ and |γ|(2/e)<sup>|γ|−2</sup> ≤ C, the same estimate gives $`|X_k\circ(\mathrm{id}+\eta)-X_k\circ(\mathrm{id}+\eta')|_R\le C\varepsilon k^{-5/2}\sup_jj^{3/2}\max(|\eta_j-\eta'_j|_R,|\bar\eta_j-\bar\eta_j'|_R)`$. Hence for ε ≤ ε<sub>1</sub> the integral equation

```math
x(\tau)=\mathrm{id}+\int_\tau^1X_{F(s)}(x(s))\,ds,\qquad0\le\tau\le1,
```

has a unique solution x(τ) = id+η(τ) with |η<sub>k</sub>(τ)|<sub>R</sub>, |η̄<sub>k</sub>(τ)|<sub>R</sub> ≤ 2εr<sub>0</sub>k<sup>−5/2</sup> (contraction principle; 2εr<sub>0</sub> ≤ R). It solves $`\frac{dx}{d\tau}=-X_{F(\tau)}(x)`$, x(1) = id. We put Ξ = x(0); this gives (3.4). Ξ is symplectic as the solution map of Hamiltonian equations (with a Hamiltonian which depends on time), and it is real. Finally

```math
\frac d{d\tau}\Bigl[(𝒩+P(\tau))(x(\tau))\Bigr]=\{𝒩+P(\tau),F(\tau)\}(x(\tau))-\{𝒩+P(\tau),F(\tau)\}(x(\tau))=0,
```

so (𝒩+P(0))(Ξ(q)) = (𝒩+P(1))(q). ∎

*Remark.* The equation (3.5) is the one of Treschev's normalization flow, restricted to the fast monomials: $`\frac{dH}{dt}=\{H,F\}`$, where F is chosen such that the linear part of the equation damps each fast monomial by the factor e<sup>−t|D<sub>γ</sub>|</sup>. In finite dimension the flow is considered for t → ∞, and the domain shrinks. Here a fixed time is sufficient. (A complete elimination of the fast terms by infinitely many steps would be the more usual way, but brackets of slow and fast terms reproduce fast terms with an unbounded number of factors, and we do not know whether it converges.) Terms with |p(γ)| of order one, which remain, are harmless for the KAM theorem of Section 4: their divisors are not small, or are treated there like the others.

## 4. A KAM theorem with classes of indices

This section is independent of Sections 2 and 3. Throughout it s = 1/1000, Λ = {1,…,N}, I<sub>j</sub> > 0 for j ∈ Λ. C denotes absolute constants, which may change from line to line.

### 4.1 Monomials

Let 0 < ς ≤ 1 (the *scale*). The phase space is ℂ<sup>2N</sup> with the independent variables z<sub>j</sub>, z̄<sub>j</sub> (j ∈ Λ); a point is called *real* if z̄<sub>j</sub> is the complex conjugate of z<sub>j</sub> for all j. We put

```math
y_j=\varsigma^{-1}(z_j\bar z_j-1),\qquad\{F,G\}=\sum_{k\in\Lambda}\frac{\mathrm i\varsigma}{I_k}\bigl(\partial_{z_k}F\,\partial_{\bar z_k}G-\partial_{\bar z_k}F\,\partial_{z_k}G\bigr).\qquad(4.1)
```

The Hamiltonian equations of F are ẋ = {x,F}, x any function on the phase space. In the coordinates (θ,y) given by $`z_j=(1+\varsigma y_j)^{1/2}e^{\mathrm i\theta_j}`$, $`\bar z_j=(1+\varsigma y_j)^{1/2}e^{-\mathrm i\theta_j}`$ we have $`\{F,G\}=\sum_kI_k^{-1}(\partial_{\theta_k}F\partial_{y_k}G-\partial_{y_k}F\partial_{\theta_k}G)`$, so that these are the equations θ̇<sub>k</sub> = I<sub>k</sub><sup>−1</sup>∂<sub>y<sub>k</sub></sub> F, ẏ<sub>k</sub> = −I<sub>k</sub><sup>−1</sup>∂<sub>θ<sub>k</sub></sub> F. We do not use the angles in the proof, because monomials in z, z̄ are better adapted to high modes.

For μ = (l,m) ∈ ℤ<sup>Λ</sup>×ℕ<sub>0</sub><sup>Λ</sup> let

```math
e_\mu=z^{(l)}y^m,\quad z^{(l)}=\prod_{l_j>0}z_j^{l_j}\prod_{l_j<0}\bar z_j^{|l_j|},\qquad d_j(\mu)=|l_j|+2m_j,\quad|\mu|=\sum_jd_j(\mu),\quad\mathrm{supp}\,\mu=\{j:d_j(\mu)\ge1\}.
```

l is the *charge vector* of e<sub>μ</sub>; |l| = ∑<sub>j</sub> |l<sub>j</sub>|, |m| = ∑<sub>j</sub> m<sub>j</sub>. For a, b ∈ ℕ<sub>0</sub> we have z<sub>j</sub><sup>a</sup> z̄<sub>j</sub><sup>b</sup> = z<sub>j</sub><sup>(a−b)</sup>(1+ςy<sub>j</sub>)<sup>min(a,b)</sup> (z<sup>(r)</sup> = z̄<sup>|r|</sup> for r < 0). Hence every polynomial in z, z̄ is a linear combination of the e<sub>μ</sub>, and

```math
e_\mu e_{\mu'}=z^{(l+l')}\,y^{m+m'}\prod_j(1+\varsigma y_j)^{c_j},\qquad c_j=\tfrac12\bigl(|l_j|+|l_j'|-|l_j+l_j'|\bigr).\qquad(4.2)
```

With the unit vectors 𝐞<sub>k</sub> and l<sub>k</sub><sup>±</sup> = max(±l<sub>k</sub>,0) we have

```math
\{y_k,e_\mu\}=-\frac{\mathrm i}{I_k}l_ke_\mu,\qquad\{z_k,e_\mu\}=\frac{\mathrm i}{I_k}\bigl(m_kz_k\,e_{l,m-𝐞_k}+\varsigma l_k^-\,e_{l+𝐞_k,m}\bigr),\qquad\{\bar z_k,e_\mu\}=-\frac{\mathrm i}{I_k}\bigl(m_k\bar z_k\,e_{l,m-𝐞_k}+\varsigma l_k^+\,e_{l-𝐞_k,m}\bigr).\qquad(4.3)
```

*Series.* We consider series F = ∑<sub>μ</sub> F<sub>μ</sub> e<sub>μ</sub>. The coefficients F<sub>μ</sub> are elements of a commutative Banach algebra 𝒜 of continuous functions of a parameter, whose norm satisfies ‖f‖ ≥ sup|f|, ‖fh‖ ≤ ‖f‖‖h‖, ‖1‖ = 1 (numbers, or functions on a box; see Section 4.4). F is *real* if $`F_{-l,m}=\overline{F_{l,m}}`$; then F is real at real points. If the series converges absolutely on a set {|z<sub>j</sub>|,|z̄<sub>j</sub>| ≤ 1+ϵ, |y<sub>j</sub>| ≤ ϵ}, then the coefficients are determined by the function F: insert $`z_j=(1+\varsigma y_j)^{1/2}e^{\mathrm i\theta_j}`$, $`\bar z_j=(1+\varsigma y_j)^{1/2}e^{-\mathrm i\theta_j}`$; the l-th Fourier coefficient with respect to θ is ∏<sub>j</sub> (1+ςy<sub>j</sub>)<sup>|l<sub>j</sub>|/2</sup> ∑<sub>m</sub> F<sub>l,m</sub> y<sup>m</sup>.

### 4.2 Classes, weights and norms

*Classes.* Let 𝒞 be an abelian group and c: ℤ<sup>Λ</sup> → 𝒞 a homomorphism; the *class* of μ = (l,m) and of e<sub>μ</sub> is c(μ) = c(l). For *class functions* u, u′: 𝒞 → [0,∞] let (u\*u′)(c) = ∑<sub>c′∈𝒞</sub> u(c′)u′(c−c′); u<sup>\*q</sup> is the q-fold convolution, u<sup>\*0</sup> = 𝟏<sub>{0}</sub>. Inequalities between class functions are meant pointwise. Let g: 𝒞 → [1,∞) with g(0) = 1, g(c+c′) ≤ g(c)g(c′), and

```math
\|u\|_g=\sum_{c\in𝒞}g(c)u(c),\qquad\text{so that}\quad\|u*u'\|_g\le\|u\|_g\|u'\|_g.
```

*Weights.* Let β<sub>j</sub> ≥ 1 (j ∈ Λ), ½ ≤ σ ≤ 1, w<sub>σ</sub>(μ) = ∏<sub>j</sub> (e<sup>σ</sup> β<sub>j</sub>)<sup>sd<sub>j</sub>(μ)</sup>. We always assume

```math
\varsigma^s\le1-e^{-s}.\qquad(4.4)
```

**Lemma 4.1.** *If e<sub>μ</sub> e<sub>μ′</sub> = ∑<sub>λ</sub> a<sub>λ</sub> e<sub>λ</sub>, then a<sub>λ</sub> ≥ 0, supp λ ⊂ supp μ∪supp μ′ and c(λ) = c(μ)+c(μ′) if a<sub>λ</sub> ≠ 0, and ∑<sub>λ</sub> a<sub>λ</sub><sup>s</sup> w<sub>σ</sub>(λ) ≤ w<sub>σ</sub>(μ)w<sub>σ</sub>(μ′).*

*Proof.* The first assertions follow from (4.2). Let E<sub>j</sub> = e<sup>σ</sup> β<sub>j</sub> ≥ e<sup>1/2</sup>. As $`\binom cq^s\le\binom cq`$, the sum is at most $`\prod_jE_j^{s(|l_j+l_j'|+2m_j+2m_j')}(1+\varsigma^sE_j^{2s})^{c_j}`$. By (4.4) E<sub>j</sub><sup>−2s</sup>+ς<sup>s</sup> ≤ e<sup>−s</sup>+ς<sup>s</sup> ≤ 1, so 1 + ς<sup>s</sup> E<sub>j</sub><sup>2s</sup> ≤ E<sub>j</sub><sup>2s</sup>, and |l<sub>j</sub>+l<sub>j</sub>′|+2c<sub>j</sub> = |l<sub>j</sub>|+|l<sub>j</sub>′|. ∎

For A ⊂ Λ let W<sub>k</sub>(A) = max<sub>j∈A∪{k}</sub> (I<sub>k</sub>/I<sub>j</sub>)<sup>s/2</sup> ≥ 1, W<sub>k</sub>(μ) = W<sub>k</sub>(supp μ). W<sub>k</sub>(A) is nondecreasing in A, and since I<sub>k</sub>/I<sub>j</sub> = (I<sub>k</sub>/I<sub>i</sub>)(I<sub>i</sub>/I<sub>j</sub>),

```math
W_k(A\cup A')\le W_k(A)W_i(A')\qquad\text{if }i\in A\cup\{k\}.\qquad(4.5)
```

*Families.* Let 𝒳 = {z<sub>k</sub>,z̄<sub>k</sub>,y<sub>k</sub>: k ∈ Λ}. To x ∈ 𝒳 belong the *site* k(x) = k, the *degree* d<sub>x</sub> = 1, 1, 2 and the charge vector l<sub>x</sub> = 𝐞<sub>k</sub>, −𝐞<sub>k</sub>, 0 for x = z<sub>k</sub>, z̄<sub>k</sub>, y<sub>k</sub>. Every monomial e<sub>μ</sub> is a product of ∑<sub>j</sub> (|l<sub>j</sub>|+m<sub>j</sub>) ≤ |μ| factors from 𝒳. Let ϰ<sub>k</sub> ≥ 1 (k ∈ Λ) be given. For a family w = (w<sub>x</sub>)<sub>x∈𝒳</sub> of series w<sub>x</sub> = ∑<sub>μ</sub> w<sub>x,μ</sub> e<sub>μ</sub> and for a Hamiltonian G = ∑<sub>μ</sub> G<sub>μ</sub> e<sub>μ</sub> we define the class functions

```math
[w]_\sigma(c)=\sup_{x\in𝒳}\varkappa_k^s\beta_k^{-sd_x}\sum_{\mu:\,c(\mu)-c(l_x)=c}W_k(\mu)\|w_{x,\mu}\|^sw_\sigma(\mu)\quad(k=k(x)),
```

```math
[\![G]\!]_\sigma(c)=\sup_{k\in\Lambda}\varkappa_k^sI_k^{-s}\beta_k^{-2s}\sum_{\mu:\,c(\mu)=c,\ k\in\mathrm{supp}\,\mu}W_k(\mu)\|G_\mu\|^sw_\sigma(\mu).\qquad(4.6)
```

The constant term G<sub>0</sub> does not contribute to [[G]]. Both are subadditive ((∑a<sub>i</sub>)<sup>s</sup> ≤ ∑a<sub>i</sub><sup>s</sup>) and nondecreasing in σ. If the series depend on t through power series, w = ∑<sub>q≥0</sub> t<sup>q</sup> w<sup>[q]</sup>, we *define* [w]<sub>σ</sub> = ∑<sub>q</sub> [w<sup>[q]</sup>]<sub>σ</sub>, and similarly [[·]]; this dominates the value at every |t| ≤ 1 and also ∫<sub>0</sub><sup>1</sup> w(t)dt.

If ‖[w]<sub>σ</sub>‖<sub>g</sub> < ∞, then, because s < 1, $`\sum_\mu\|w_{x,\mu}\|\prod_j(e^\sigma\beta_j)^{d_j(\mu)}\le\beta_{k(x)}^{d_x}\|[w]_\sigma\|_g^{1/s}`$, and the series converge absolutely on

```math
𝒟_\sigma=\{|z_j|,|\bar z_j|\le e^\sigma\beta_j,\ |y_j|\le e^{2\sigma}\beta_j^2\ \ (j\in\Lambda)\}.
```

This is a subset of the phase space ℂ<sup>2N</sup>, y<sub>j</sub> being the function (4.1). Where the y<sub>j</sub> are treated as independent variables (in the proof of Lemma 4.4 and in Section 4.9), 𝒟<sub>σ</sub> is the polydisc in ℂ<sup>3N</sup> with the same inequalities.

For a Hamiltonian F let X<sub>F</sub> = ({x,F})<sub>x∈𝒳</sub>.

**Lemma 4.2.** *Let 0 < δ ≤ 1, ½ ≤ σ, σ+δ ≤ 1. Then $`[X_F]_\sigma\le\frac2\delta[\![F]\!]_{\sigma+\delta}`$ and [[F]]<sub>σ</sub> ≤ 4[X<sub>F</sub>]<sub>σ</sub>.*

*Proof.* For n ∈ ℕ we have n<sup>s</sup> ≤ δ<sup>−1</sup>e<sup>sδn</sup>, because (δn)<sup>s</sup> ≤ e<sup>sδn</sup>. For x = y<sub>k</sub> only μ with k ∈ supp μ occur in {y<sub>k</sub>,F}, and the estimate follows from |l<sub>k</sub>|<sup>s</sup> w<sub>σ</sub>(μ) ≤ δ<sup>−1</sup>w<sub>σ+δ</sub>(μ). For x = z<sub>k</sub>, (4.3) and Lemma 4.1 show that {z<sub>k</sub>,e<sub>μ</sub>} is a sum of two terms, whose monomials have their supports in supp μ and the class c(μ)+c(𝐞<sub>k</sub>), and whose weights are at most I<sub>k</sub><sup>−s</sup> m<sub>k</sub><sup>s</sup> w<sub>σ</sub>(μ)(e<sup>σ</sup> β<sub>k</sub>)<sup>s−2s</sup> and I<sub>k</sub><sup>−s</sup> ς<sup>s</sup>|l<sub>k</sub>|<sup>s</sup> w<sub>σ</sub>(μ)(e<sup>σ</sup> β<sub>k</sub>)<sup>−s</sup>. Multiplication by β<sub>k</sub><sup>−s</sup> gives the first assertion; z̄<sub>k</sub> is similar.

Let k ∈ supp μ. If l<sub>k</sub> ≠ 0, then I<sub>k</sub><sup>−1</sup>‖F<sub>μ</sub>‖ ≤ ‖{y<sub>k</sub>,F}<sub>μ</sub>‖. If l<sub>k</sub> = 0, then m<sub>k</sub> ≥ 1, and by (4.3) the coefficient of {z<sub>k</sub>,F} at μ′ = (l+𝐞<sub>k</sub>,m−𝐞<sub>k</sub>) is $`\frac{\mathrm i}{I_k}m_kF_\mu`$: other monomials e<sub>μ̃</sub> with the same charge vector l have l<sub>k</sub><sup>−</sup> = 0 and contribute to (l+𝐞<sub>k</sub>,m̃−𝐞<sub>k</sub>) only, and different charge vectors give different charge vectors. As w<sub>σ</sub>(μ) = (e<sup>σ</sup> β<sub>k</sub>)<sup>s</sup> w<sub>σ</sub>(μ′), W<sub>k</sub>(μ) = W<sub>k</sub>(μ′), we obtain [[F]]<sub>σ</sub> ≤ (1+e<sup>sσ</sup>)[X<sub>F</sub>]<sub>σ</sub> ≤ 4[X<sub>F</sub>]<sub>σ</sub>. ∎

### 4.3 Substitutions and flows

For a family u = (u<sub>x</sub>)<sub>x∈𝒳</sub> let T = id+u be the substitution which replaces every x ∈ 𝒳 by x+u<sub>x</sub>; w∘T is the family (w<sub>x</sub>∘T)<sub>x</sub>. (At the moment z, z̄, y are treated as 3N independent variables in the target of T; in the source, products of monomials are expanded by means of (4.2).)

**Lemma 4.3.** *Let 0 < δ ≤ 1, ½ ≤ σ, σ+δ ≤ 1, and let u, w be families, possibly depending on t. Then*

```math
[w\circ T]_\sigma\le\sum_{q\ge0}(s\delta)^{-q}\,[u]_\sigma^{*q}*[w]_{\sigma+\delta},\qquad[w\circ T-w]_\sigma\le\sum_{q\ge1}(s\delta)^{-q}\,[u]_\sigma^{*q}*[w]_{\sigma+\delta}.
```

*For the family u ▷ w, (u ▷ w)<sub>x</sub> = ∑<sub>μ</sub> u<sub>x,μ</sub> ∑<sub>x′</sub> (e<sub>μ</sub>/x′) w<sub>x′</sub>, where x′ runs through the factors of e<sub>μ</sub>, one has [u ▷ w]<sub>σ</sub> ≤ (sδ)<sup>−1</sup>[w]<sub>σ</sub>\*[u]<sub>σ+δ</sub>.*

*Proof.* Consider a monomial e<sub>μ</sub> of w<sub>x</sub>, k = k(x). In e<sub>μ</sub>∘T every factor x′ ∈ 𝒳 of e<sub>μ</sub> becomes x′+u<sub>x′</sub>. We expand: e<sub>μ</sub>∘T is the sum over all subsets S of the set of factors, where in the factors x<sub>1</sub>, …, x<sub>q</sub> belonging to S (q = #S) the summand u<sub>x<sub>i</sub></sub> is chosen. Expanding also the series u<sub>x<sub>i</sub></sub> we get products

```math
(e_\mu/x_1\cdots x_q)\cdot\prod_iu_{x_i,\nu_i}e_{\nu_i}.
```

By Lemma 4.1 the sum of the s-th powers of the coefficients, multiplied by w<sub>σ</sub>, of the expansion of such a product into monomials is at most $`\|w_{x,\mu}\|^sw_\sigma(\mu)\prod_i(e^\sigma\beta_{k_i})^{-sd_{x_i}}\|u_{x_i,\nu_i}\|^sw_\sigma(\nu_i)`$, k<sub>i</sub> = k(x<sub>i</sub>) ∈ supp μ. The monomials which occur have the class c(μ) + ∑<sub>i</sub> (c(ν<sub>i</sub>)−c(l<sub>x<sub>i</sub></sub>)), and by (4.5) their weight W<sub>k</sub> is at most W<sub>k</sub>(μ) ∏<sub>i</sub> W<sub>k<sub>i</sub></sub>(ν<sub>i</sub>). For fixed c<sub>i</sub> = c(ν<sub>i</sub>)−c(l<sub>x<sub>i</sub></sub>) the sum over ν<sub>i</sub> of $`\beta_{k_i}^{-sd_{x_i}}W_{k_i}(\nu_i)\|u_{x_i,\nu_i}\|^sw_\sigma(\nu_i)`$ is at most [u]<sub>σ</sub>(c<sub>i</sub>) (here ϰ ≥ 1 is used). The number of the sets S with q elements is at most $`\binom{|\mu|}q\le|\mu|^q/q!\le(s\delta)^{-q}e^{s\delta|\mu|}`$, and e<sup>sδ|μ|</sup> w<sub>σ</sub>(μ) = w<sub>σ+δ</sub>(μ). Summing over μ with c(μ)−c(l<sub>x</sub>) = c<sub>0</sub> and taking the supremum over x we obtain for the terms with #S = q the bound

```math
\sum_{c_0+c_1+\dots+c_q=c}(s\delta)^{-q}\,[w]_{\sigma+\delta}(c_0)\prod_i[u]_\sigma(c_i).
```

This proves the first two inequalities. The third one is the estimate of the terms with q = 1, with u in the role of w and w in the role of u. If the series depend on t, the powers of t are carried along as additional summation indices outside the suprema. ∎

A family X is called a *vector field* if ςX<sub>y<sub>k</sub></sub> = z̄<sub>k</sub> X<sub>z<sub>k</sub></sub> + z<sub>k</sub> X<sub>z̄<sub>k</sub></sub> for all k at the points with 1+ςy<sub>k</sub> = z<sub>k</sub> z̄<sub>k</sub>. Then the equations ẋ = X<sub>x</sub>, x ∈ 𝒳, in ℂ<sup>3N</sup> leave the set {1+ςy<sub>k</sub> = z<sub>k</sub> z̄<sub>k</sub> ∀k} invariant, i.e. they define a flow on the phase space. X<sub>F</sub> is a vector field in this sense, because {·,F} is a derivation.

For a class function f with ‖f‖<sub>g</sub> ≤ ¼sδ let

```math
𝒱_\delta(f)=\sum_{n\ge1}\frac1n\binom{2n-2}{n-1}(s\delta)^{-(n-1)}f^{*n}.
```

The numbers $`\frac1n\binom{2n-2}{n-1}`$ are the coefficients of $`\frac12(1-\sqrt{1-4x})=\sum_{n\ge1}\frac1n\binom{2n-2}{n-1}x^n`$. Hence V = 𝒱<sub>δ</sub>(f) satisfies

```math
V=\sum_{q\ge0}(s\delta)^{-q}V^{*q}*f,\qquad\|V\|_g\le2\|f\|_g,\qquad(4.7)
```

for in the ring of formal power series $`X=\frac12(1-\sqrt{1-4x})`$ solves X = x/(1−X), and $`\frac12(1-\sqrt{1-4x})\le2x`$ for 0 ≤ x ≤ ¼.

**Lemma 4.4 (flows).** *Let 0 < δ ≤ 1, ½ ≤ σ, σ+δ ≤ 1, let X be a vector field and [X]<sub>σ+δ</sub> ≤ f, ‖f‖<sub>g</sub> ≤ ¼sδ. For |t| ≤ 1 the flow φ<sup>t</sup> of X is defined on 𝒟<sub>σ</sub> with values in 𝒟<sub>σ+δ</sub>, and φ<sup>t</sup> = id+u(t) with a power series u in t and [u]<sub>σ</sub> ≤ 𝒱<sub>δ</sub>(f).*

*Proof.* We look for u = ∑<sub>q≥1</sub> t<sup>q</sup> u<sup>[q]</sup> with $`\frac d{dt}u=X\circ(\mathrm{id}+u)`$. The coefficient of t<sup>q</sup> on the right depends on u<sup>[1]</sup>, …, u<sup>[q]</sup> only; so $`u^{[q+1]}=\frac1{q+1}(X\circ(\mathrm{id}+u))^{[q]}`$ determines u. Let U<sub>n</sub> = ∑<sub>q≤n</sub> [u<sup>[q]</sup>]<sub>σ</sub>, U<sub>0</sub> = 0, and V = 𝒱<sub>δ</sub>(f). If U<sub>n</sub> ≤ V, then by Lemma 4.3, applied with u truncated at q ≤ n, and by (4.7) U<sub>n+1</sub> ≤ ∑<sub>q</sub> (sδ)<sup>−q</sup> U<sub>n</sub><sup>\*q</sup>\*f ≤ V. So [u]<sub>σ</sub> ≤ V. On 𝒟<sub>σ</sub> and for |t| ≤ 1 we get |u<sub>x</sub>| ≤ β<sub>k</sub><sup>d<sub>x</sub></sup>‖V‖<sub>g</sub><sup>1/s</sup> ≤ ½δβ<sub>k</sub><sup>d<sub>x</sub></sup>, since ‖V‖<sub>g</sub> ≤ ½sδ ≤ 1. As e<sup>dσ</sup>+½δ ≤ e<sup>d(σ+δ)</sup> for d = 1, 2, id+u(t) maps 𝒟<sub>σ</sub> into 𝒟<sub>σ+δ</sub>, where the series X converge, and it solves the differential equations. ∎

**Lemma 4.5.** *Let 0 < δ ≤ 1, ½ ≤ σ, σ+4δ ≤ 1, and let F be a Hamiltonian with [[F]]<sub>σ+4δ</sub> ≤ f, ‖f‖<sub>g</sub> ≤ ⅛sδ<sup>2</sup>. Then the flow φ<sup>t</sup>, |t| ≤ 1, of F is defined on 𝒟<sub>σ+2δ</sub> with values in 𝒟<sub>σ+3δ</sub>, and for every Hamiltonian G with ‖[[G]]<sub>σ+4δ</sub>‖<sub>g</sub> < ∞*

```math
[\![G\circ\varphi^t-G]\!]_\sigma\le𝒫_\delta(f)*[\![G]\!]_{\sigma+4\delta},\qquad𝒫_\delta(f):=\frac{16}\delta\sum_{q\ge1}(s\delta)^{-q}\,𝒱_\delta\bigl(\tfrac2\delta f\bigr)^{*q}
```

*(including the sum over the powers of t). We have ‖𝒫<sub>δ</sub>(f)‖<sub>g</sub> ≤ Cδ<sup>−3</sup>‖f‖<sub>g</sub>, and 𝒫<sub>δ</sub>(f) ≤ 𝒫<sub>δ</sub>(f′) if f ≤ f′.*

*Proof.* By Lemma 4.2 $`[X_F]_{\sigma+3\delta}\le\frac2\delta f`$, and $`\|\frac2\delta f\|_g\le\frac14s\delta`$. Lemma 4.4 with σ+2δ in place of σ gives φ<sup>t</sup> = id+u(t) and $`[u]_{\sigma+2\delta}\le V:=𝒱_\delta(\frac2\delta f)`$, $`\|V\|_g\le\frac4\delta\|f\|_g\le\frac12s\delta`$; the same holds for u<sup>−</sup>(t) = u(−t). The maps φ<sup>t</sup> preserve the bracket (4.1). Hence for x ∈ 𝒳

```math
\{x,G\circ\varphi^t\}=\{x\circ\varphi^{-t},G\}\circ\varphi^t=\bigl(\{x,G\}+\{u_x^-,G\}\bigr)\circ\varphi^t,
```

and {u<sup>−</sup><sub>x</sub>,G} = (u<sup>−</sup> ▷ X<sub>G</sub>)<sub>x</sub>, since {·,G} is a derivation. So X<sub>G∘φ<sup>t</sup>−G</sub> = (X<sub>G</sub>∘φ<sup>t</sup>−X<sub>G</sub>)+(u<sup>−</sup> ▷ X<sub>G</sub>)∘φ<sup>t</sup>. By Lemma 4.3 (used twice for the second term, first with σ+δ in place of σ)

```math
[X_{G\circ\varphi^t-G}]_\sigma\le\Bigl(\sum_{q\ge1}(s\delta)^{-q}V^{*q}+\sum_{q\ge0}(s\delta)^{-q-1}V^{*(q+1)}\Bigr)*[X_G]_{\sigma+\delta}=2\sum_{q\ge1}(s\delta)^{-q}V^{*q}*[X_G]_{\sigma+\delta}.
```

With $`[X_G]_{\sigma+\delta}\le\frac2\delta[\![G]\!]_{\sigma+4\delta}`$ and the second inequality of Lemma 4.2 the estimate follows. (The coefficients of the functions which occur here are determined by the functions, see Section 4.1.) As ‖V‖<sub>g</sub>/(sδ) ≤ ½, $`\|𝒫_\delta(f)\|_g\le\frac{16}\delta\cdot\frac{2\|V\|_g}{s\delta}\le\frac{128}{s\delta^3}\|f\|_g`$. ∎

Real Hamiltonians have real flows: if F is real, then φ<sup>t</sup> maps real points to real points for real t, and G∘φ<sup>t</sup> is real if G is.

### 4.4 Levels, boxes and small divisors

Fix c′ ∈ (0,1/1000] and m<sub>0</sub> ∈ ℕ. For n ≥ 0 let

```math
m_n=4^nm_0,\quad J_n=2^{c'm_n},\quad J_{-1}=2^{c'm_0/4},\qquad\chi_n=2^{-3.9m_n},\quad K_n=2^{m_n/20},\quad\delta_n=2^{-n-13},
```

```math
\sigma_0=1,\quad\sigma_{n+1}=\sigma_n-804\,\delta_n,\qquad\rho_n^s=2^{-m_n/10},\quad\varsigma_n^s=2^{-m_n/30},\qquad D=\frac4{15sc'}.
```

(J<sub>n</sub> are real numbers.) Then $`J_n/J_{n-1}=2^{\frac34c'm_n}`$ for all n ≥ 0, ς<sub>n+1</sub> = ρ<sub>n</sub> ς<sub>n</sub>, σ<sub>n</sub> ≥ 1−804/4096 ≥ ¾, and

```math
(J_n/J_{n-1})^{sD}=2^{m_n/5}.\qquad(4.8)
```

"m<sub>0</sub> large" means m<sub>0</sub> ≥ m<sub>\*</sub> with a number m<sub>\*</sub> which depends only on c′. If C, C′ > 0 depend only on c′ and a > 0 is an absolute constant, then C2<sup>C′n</sup> ≤ 2<sup>am<sub>n</sub></sup> for all n ≥ 0, if m<sub>0</sub> is large. This is used finitely often.

*Classes and weights of level n.* For l ∈ ℤ<sup>Λ</sup> let l<sub>low</sub> = (l<sub>j</sub>)<sub>j≤J<sub>n</sub></sub>, p(l) = ∑<sub>j</sub> jl<sub>j</sub>, and

```math
c_n(l)=\Bigl(l_{\rm low},\ \sum_{j>J_n}l_j,\ \sum_{j>J_n}jl_j\Bigr),\qquad g_n(l)=\Bigl(1+\frac{|p(l)|}{J_{n-1}}\Bigr)^{sD},\qquad\beta_{n,j}=\max\Bigl(1,\frac j{J_{n-1}}\Bigr)^D.
```

c<sub>n</sub> is a homomorphism into 𝒞<sub>n</sub> = ℤ<sup>{j∈Λ:j≤J<sub>n</sub>}</sup>×ℤ<sup>2</sup>. p(l) is a function of the class c<sub>n</sub>(l); so g<sub>n</sub> is a function on 𝒞<sub>n</sub> (extended to elements which are no classes by the same formula with p(c) = ∑<sub>j≤J<sub>n</sub></sub> jc<sub>j</sub> + c″, c″ the last component), g<sub>n</sub>(0) = 1, and g<sub>n</sub>(c+c′) ≤ g<sub>n</sub>(c)g<sub>n</sub>(c′). c<sub>n+1</sub>(l) determines c<sub>n</sub>(l).

*Boxes.* Let v<sup>0</sup> ∈ ℝ<sup>Λ</sup>, 0 < τ<sub>j</sub> ≤ 2<sup>−m<sub>0</sub></sup>, B<sub>0</sub> = ∏<sub>j</sub> [v<sub>j</sub><sup>0</sup>−τ<sub>j</sub>,v<sub>j</sub><sup>0</sup>+τ<sub>j</sub>], and let v be uniformly distributed in B<sub>0</sub>. We assume

```math
\tau_j\ge\tfrac122^{-m_n}\qquad\text{for all }j\in\Lambda\text{ and }n\ge0\text{ with }j\le J_n.\qquad(4.9)
```

Let h<sub>n,j</sub> = τ<sub>j</sub> 2<sup>−i</sup>, i ≥ 0 the smallest integer with τ<sub>j</sub> 2<sup>−i</sup> ≤ 2<sup>−m<sub>n</sub></sup>. Dividing the sides of B<sub>0</sub> into intervals of length 2h<sub>n,j</sub> we get the boxes of generation n; those of generation n+1 refine those of generation n. B<sub>n</sub>(v) is the box of generation n containing v (for almost every v), 𝔉<sub>n</sub> the σ-algebra generated by these boxes. We have

```math
h_{n,j}\le2^{-m_n}\ (j\in\Lambda),\qquad h_{n,j}\ge\tfrac122^{-m_n}\ (j\le J_n).
```

*Norms of level n.* For a box B and ϑ > 0 let ‖f‖<sub>B,ϑ</sub> = sup<sub>B</sub> |f| + ϑ ∑<sub>i∈Λ</sub> sup<sub>B</sub> |∂<sub>v<sub>i</sub></sub> f|. We use the class functions (4.6) with the classes c<sub>n</sub>, the weights β<sub>n,j</sub>, the scale ς = ς<sub>n</sub>, in two versions: [[G]]<sup>(0)</sup> with ϰ<sub>k</sub> = k and the coefficient norm sup<sub>B</sub> |f|, and [[G]]<sup>(1)</sup> with ϰ<sub>k</sub> = 1 and the coefficient norm ‖f‖<sub>B,ϑ</sub>. Let

```math
[\![G]\!]_{n,\sigma}=[\![G]\!]_\sigma^{(0)}+[\![G]\!]_\sigma^{(1)}\ \text{ with }B=B_n,\ \vartheta=2^{-m_n};\qquad[\![G]\!]'_{n,\sigma}\ \text{ the same with }B=B_{n+1}\subset B_n,\ \vartheta=2^{-m_{n+1}}.
```

(Classes and weights are those of level n in both cases.) Obviously [[G]]′<sub>n,σ</sub> ≤ [[G]]<sub>n,σ</sub>. (4.4) holds for ς<sub>n</sub> if m<sub>0</sub> is large. Lemma 4.5 holds for the sums [[·]]<sub>n,σ</sub>, [[·]]<sub>n,σ</sub>′: if [[F]]<sub>σ+4δ</sub> ≤ f, then [[F]]<sup>(i)</sup><sub>σ+4δ</sub> ≤ f for i = 0, 1, and we add the two estimates.

*Small divisors.* A vector l ∈ ℤ<sup>Λ</sup> is called *n-admissible* if l ≠ 0 and ∑<sub>j>J<sub>n</sub></sub> |l<sub>j</sub>| ≤ 2. For c ∈ 𝒞<sub>n</sub> let ℒ<sub>n</sub>(c) be the set of all n-admissible l with c<sub>n</sub>(l) = c. The first component of c is denoted by c<sub>low</sub>; so l<sub>low</sub> = c<sub>low</sub> for all l ∈ ℒ<sub>n</sub>(c). We have ℒ<sub>n</sub>(0) = ∅: c<sub>n</sub>(l) = 0 implies l<sub>low</sub> = 0 and l = 𝐞<sub>a</sub>−𝐞<sub>b</sub> with a−b = 0.

Let ω: B<sub>n</sub> → ℝ<sup>Λ</sup> be C<sup>1</sup> and

```math
|\omega_j-j|\le\frac1{5j},\qquad\sum_{i\in\Lambda}\sup_{B_n}|\partial_{v_i}(\omega_j-v_j)|\le\tfrac18\qquad(j\in\Lambda).\qquad(4.10)
```

Let B<sub>n+1</sub> ⊂ B<sub>n</sub> be a box of generation n+1 with centre v<sub>\*</sub>. A class c ∈ 𝒞<sub>n</sub> is called *bad* for B<sub>n+1</sub> if c<sub>low</sub> ≠ 0 and

```math
|c_{\rm low}|>K_n,\quad\text{or}\quad|l\cdot\omega(v_*)|<\chi_n\ \text{ for some }l\inℒ_n(c).
```

If c is bad, so is −c.

**Lemma 4.6.** *Let m<sub>0</sub> be large and let (4.10) hold.*

*(a) If c is not bad for B<sub>n+1</sub> and l ∈ ℒ<sub>n</sub>(c), then ‖(l·ω)<sup>−1</sup>‖<sub>B<sub>n+1</sub>,2<sup>−m<sub>n+1</sub></sup></sub> ≤ 3χ<sub>n</sub><sup>−1</sup>.*

*(b) For l ∈ ℒ<sub>n</sub>(c), c<sub>low</sub> ≠ 0, and χ > 0: ℙ(|l·ω(v)| ≤ χ | v ∈ B<sub>n</sub>) ≤ 4·2<sup>m<sub>n</sub></sup> χ.*

*(c) If 0 < |c<sub>low</sub>| ≤ K<sub>n</sub>, then ℙ(c is bad for B<sub>n+1</sub>(v) | v ∈ B<sub>n</sub>) ≤ 16·2<sup>−0.95m<sub>n</sub></sup>.*

*Proof.* Let l ∈ ℒ<sub>n</sub>(c) and D<sub>l</sub> = l·ω. By (4.10) $`\sum_i\sup|\partial_{v_i}D_l|\le\frac98(|c_{\rm low}|+2)`$.

(a) If c<sub>low</sub> = 0, then l = ±𝐞<sub>a</sub>, l = ±(𝐞<sub>a</sub>+𝐞<sub>b</sub>), or l = 𝐞<sub>a</sub>−𝐞<sub>b</sub> with a ≠ b, and |D<sub>l</sub>| ≥ 1−⅖ ≥ ½ on B<sub>n</sub>. If 0 < |c<sub>low</sub>| ≤ K<sub>n</sub>, then for v ∈ B<sub>n+1</sub>

```math
|D_l(v)-D_l(v_*)|\le\tfrac98(K_n+2)2^{-m_{n+1}}\le4\cdot2^{-3.95m_n}\le\tfrac1{12}\chi_n.\qquad(4.11)
```

So in both cases $`|D_l|\ge\frac{11}{12}\chi_n`$ on B<sub>n+1</sub>, and the norm is at most $`\frac{12}{11}\chi_n^{-1}+2^{-m_{n+1}}\cdot\frac98(K_n+2)\cdot2\chi_n^{-2}\le3\chi_n^{-1}`$.

(b) Let e<sub>j</sub> = sgn l<sub>j</sub> for j ≤ J<sub>n</sub> and e<sub>j</sub> = 0 for j > J<sub>n</sub>. Along the lines w+te

```math
\tfrac d{dt}D_l=\sum_jl_je_j+\sum_jl_j\sum_ie_i\partial_{v_i}(\omega_j-v_j)\ge|c_{\rm low}|-\tfrac18(|c_{\rm low}|+2)\ge\tfrac12|c_{\rm low}|.
```

So on each such line the set of t with |D<sub>l</sub>| ≤ χ lies in an interval of length 4χ/|c<sub>low</sub>|. We parametrise B<sub>n</sub> by the points w of the part of the boundary at which the direction e enters B<sub>n</sub>, and by t ≥ 0: dv = |e·ν(w)|dS(w)dt with the unit normal ν. This part of the boundary consists of one face orthogonal to the j-th axis for each j ≤ J<sub>n</sub> with l<sub>j</sub> ≠ 0; there |e·ν| = 1, and its area is vol(B<sub>n</sub>)/(2h<sub>n,j</sub>) ≤ 2<sup>m<sub>n</sub></sup> vol(B<sub>n</sub>). The number of these faces is at most |c<sub>low</sub>|. This gives (b).

(c) Let p<sub>1</sub> be the last component of c and D<sub>∞</sub> = ∑<sub>j≤J<sub>n</sub></sub> l<sub>j</sub> ω<sub>j</sub> + p<sub>1</sub>, which is the same function for all l ∈ ℒ<sub>n</sub>(c). The proof of (b) applies to D<sub>∞</sub> as well. For l ∈ ℒ<sub>n</sub>(c) let a̲(l) = min{j > J<sub>n</sub>: l<sub>j</sub> ≠ 0}, min ∅ = ∞. By (4.10)

```math
|D_l-D_\infty|\le\sum_{j>J_n}\frac{|l_j|}{5j}\le\frac2{5\,\underline a(l)}.
```

l is determined by c and a̲(l): the sum q<sub>1</sub> of the l<sub>j</sub>, j > J<sub>n</sub>, is 0, ±1, ±2. If q<sub>1</sub> = ±1 then l has the one high entry ±1 at j = |p<sub>1</sub>|; if q<sub>1</sub> = ±2 then the high part of l is ±(𝐞<sub>a</sub>+𝐞<sub>b</sub>) with a = a̲(l), a+b = |p<sub>1</sub>| (a = b is allowed); if q<sub>1</sub> = 0 it is 0 (then p<sub>1</sub> = 0) or sgn(p<sub>1</sub>)(𝐞<sub>b</sub>−𝐞<sub>a</sub>), a = a̲(l), b = a+|p<sub>1</sub>|.

Let ψ = χ<sub>n</sub><sup>1/2</sup>. Suppose that c is bad for B<sub>n+1</sub>(v). By (4.11) there is l ∈ ℒ<sub>n</sub>(c) with |D<sub>l</sub>(v)| < 2χ<sub>n</sub>. If a̲(l) > 1/ψ, then |D<sub>∞</sub>(v)| < 2χ<sub>n</sub>+⅖ψ ≤ 2ψ. The number of the l ∈ ℒ<sub>n</sub>(c) with a̲(l) ≤ 1/ψ is at most 1/ψ. Hence by (b) the conditional probability is at most $`4\cdot2^{m_n}(2\psi+\psi^{-1}\cdot2\chi_n)=16\cdot2^{m_n}\psi=16\cdot2^{-0.95m_n}`$. ∎

The point of Lemma 4.6(c) is that a class contains infinitely many (for N → ∞) vectors l, but that their divisors accumulate only at the value D<sub>∞</sub>. This is the only place where the decay of ω<sub>j</sub>−j for j → ∞ is used (in (a) the bound |ω<sub>j</sub>−j| ≤ ⅕ would be sufficient); it is due to the smoothing by one derivative, which the wave equation provides.

### 4.5 The theorem

Let $`\alpha=\frac1{2\mathrm i}\sum_kI_k(\bar z_kdz_k-z_kd\bar z_k)`$. At real points α = ∑<sub>k</sub> I<sub>k</sub>|z<sub>k</sub>|<sup>2</sup>dθ<sub>k</sub>, $`z_k=|z_k|e^{\mathrm i\theta_k}`$. For families A = (A<sub>k</sub>)<sub>k∈Λ</sub> of functions $`A_k(\theta)=\sum_{l\inℤ^\Lambda}A_{k,l}e^{\mathrm il\cdot\theta}`$ on 𝕋<sup>Λ</sup> let

```math
|A|^\circ=\sup_{k\in\Lambda}\sum_lW_k(\mathrm{supp}\,l)\,|A_{k,l}|^s\,e^{s|l|/2}.
```

**Theorem 2.** *For every c′ ∈ (0,1/1000] there is m<sub>\*</sub> with the following property. Let m<sub>0</sub> ≥ m<sub>\*</sub>, let Λ = {1,…,N}, I<sub>j</sub> > 0, let B<sub>0</sub> be a box as in Section 4.4 with (4.9), and v uniformly distributed in B<sub>0</sub>. Let*

```math
H_0=\sum_{j\in\Lambda}\omega^{(0)}_j(v)I_jy_j+R_0+Q_0
```

*(scale ς<sub>0</sub>) be a real series with coefficients in C<sup>1</sup>(B<sub>0</sub>), where R<sub>0</sub>+Q<sub>0</sub> has no constant term, and assume*

* *(H1) $`|\omega_j^{(0)}(v)-j|\le\frac1{10j}`$ and $`\sum_{i\in\Lambda}\sup_{B_0}|\partial_{v_i}(\omega_j^{(0)}-v_j)|\le\frac1{16}`$ for all j ∈ Λ;*
* *(H2) ‖[[R<sub>0</sub>]]<sub>0,1</sub>‖<sub>g<sub>0</sub></sub> ≤ 2<sup>−m<sub>0</sub>/100</sup> and ‖[[Q<sub>0</sub>]]<sub>0,1</sub>‖<sub>g<sub>0</sub></sub> ≤ 2<sup>−m<sub>0</sub>/100</sup>.*

*Then there is a Borel set G ⊂ B<sub>0</sub> with ℙ(G) ≥ 1−2<sup>−m<sub>0</sub>/2</sup> such that for every v ∈ G there are ω ∈ ℝ<sup>Λ</sup> and real analytic A<sub>k</sub>: 𝕋<sup>Λ</sup> → ℂ with the following properties. Let 𝐊(θ) be the real point with $`z_k=e^{\mathrm i\theta_k}(1+A_k(\theta))`$.*

*(a) For every θ ∈ 𝕋<sup>Λ</sup> the function t ↦ 𝐊(θ+tω), t ∈ ℝ, is a solution of the Hamiltonian equations of H<sub>0</sub> (bracket (4.1) with ς = ς<sub>0</sub>) at the parameter value v.*

*(b) |A|<sup>∘</sup> ≤ 2<sup>−m<sub>0</sub>/300</sup>.*

*(c) |ω<sub>j</sub>−ω<sub>j</sub><sup>(0)</sup>(v)| ≤ 2<sup>−8m<sub>0</sub></sup>/j for all j ∈ Λ.*

*(d) ω is a Borel function of v ∈ G. If n ≥ 0, l ≠ 0, supp l ⊂ [1,J<sub>n</sub>] and |l| ≤ 2<sup>m<sub>n</sub></sup>, then ℙ(v ∈ G, |l·ω(v)| ≤ 2<sup>−2m<sub>n</sub></sup>) ≤ 8·2<sup>−m<sub>n</sub></sup>.*

*(e) ∫<sub>γ</sub> 𝐊<sup>\*</sup> α = ∫<sub>γ</sub> ∑<sub>k</sub> I<sub>k</sub> dθ<sub>k</sub> for every piecewise C<sup>1</sup> closed curve γ in 𝕋<sup>Λ</sup>.*

The decomposition of the perturbation into R<sub>0</sub> and Q<sub>0</sub> is arbitrary here; it will be fixed at once. A monomial e<sub>μ</sub>, μ = (l,m) ≠ (0,0), is called *of type R at level n* if

```math
|m|\le1\quad\text{and}\quad a_n(\mu):=\sum_{j>J_n}d_j(\mu)\le2,
```

and *of type Q at level n* otherwise. For μ of type R, l = 0 or l is n-admissible. We assume, as we may (the assumption (H2) becomes ‖·‖≤ 2·2<sup>−m<sub>0</sub>/100</sup>, and this factor is irrelevant below), that R<sub>0</sub> consists of the monomials of type R at level 0 and Q<sub>0</sub> of the others.

### 4.6 Proof of Theorem 2: one level

Let ϵ<sub>n</sub> = 2·2<sup>−m<sub>n</sub>/100</sup>. For n = 0, 1, 2, … we construct, for every box B<sub>n</sub> of generation n contained in a certain set G<sub>n−1</sub> (G<sub>−1</sub> = B<sub>0</sub>), a real Hamiltonian

```math
H_n=\sum_j\omega_j^{(n)}(v)I_jy_j+R_n+Q_n\qquad(v\in B_n,\ \text{scale }\varsigma_n)
```

without constant term, where all monomials of R<sub>n</sub> are of type R and all monomials of Q<sub>n</sub> are of type Q at level n, and where ω<sup>(n)</sup> satisfies (4.10). Let r̂<sub>n</sub> = [[R<sub>n</sub>]]<sub>n,σ<sub>n</sub></sub>, q̂<sub>n</sub> = [[Q<sub>n</sub>]]<sub>n,σ<sub>n</sub></sub> (class functions on 𝒞<sub>n</sub> depending on the box B<sub>n</sub>), ‖·‖= ‖·‖<sub>g<sub>n</sub></sub>, and

```math
G_n=\{v\in G_{n-1}:\ \|\hat r_n\|\le\epsilon_n,\ \|\hat q_n\|\le\epsilon_n\}.
```

G<sub>n</sub> is a union of boxes of generation n, and G<sub>0</sub> = B<sub>0</sub>.

Let B<sub>n</sub> ⊂ G<sub>n</sub>, and let B<sub>n+1</sub> ⊂ B<sub>n</sub> be a box of generation n+1. We write m, δ, χ, K, ϵ, ω, … for m<sub>n</sub>, δ<sub>n</sub>, χ<sub>n</sub>, K<sub>n</sub>, ϵ<sub>n</sub>, ω<sup>(n)</sup>, … and 𝒩 = ∑<sub>j</sub> ω<sub>j</sub> I<sub>j</sub> y<sub>j</sub>. The series below have coefficients in C<sup>1</sup>(B<sub>n+1</sub>), and we use [[·]]′<sub>σ</sub> = [[·]]<sub>n,σ</sub>′. A Hamiltonian E without constant term is decomposed as follows:

```math
E=E^Z+E^{\rm good}+E^{\rm bad}+E^Q,
```

where E<sup>Q</sup> consists of the monomials of type Q at level n, E<sup>Z</sup> of the monomials y<sub>j</sub>, and E<sup>good</sup>, E<sup>bad</sup> of the monomials of type R with l ≠ 0 whose class c<sub>n</sub>(l) is not bad or bad for B<sub>n+1</sub>. Constant terms (functions of v) will be omitted without notice.

*Substeps.* Let H<sup>(0)</sup> = H<sub>n</sub>, T<sup>(0)</sup> = R<sub>n</sub>+Q<sub>n</sub>, Y<sub>0</sub> = R<sub>n</sub><sup>good</sup>. For i = 0, 1, …, 199 let

```math
F_i=\sum_\mu\frac{(Y_i)_\mu}{\mathrm i\,l\cdot\omega}e_\mu\ \ (\mu=(l,m)),\qquad H^{(i+1)}=H^{(i)}\circ\varphi^1_{F_i}=𝒩+T^{(i+1)},\qquad Y_{i+1}=E_i^{\rm good},
```

where E<sub>i</sub> is defined as follows. By (4.3) {𝒩,F<sub>i</sub>} = −Y<sub>i</sub>. Hence 𝒩∘φ<sub>F<sub>i</sub></sub><sup>1</sup> = 𝒩 − ∫<sub>0</sub><sup>1</sup> Y<sub>i</sub>∘φ<sub>F<sub>i</sub></sub><sup>t</sup> dt, and

```math
T^{(i+1)}=T^{(i)}-Y_i+E_i,\qquad E_i=\bigl(T^{(i)}\circ\varphi^1_{F_i}-T^{(i)}\bigr)-\int_0^1\bigl(Y_i\circ\varphi^t_{F_i}-Y_i\bigr)dt.\qquad(4.12)
```

*Majorants.* Put σ<sup>(i)</sup> = σ<sub>n</sub>−4iδ. We define class functions, which depend on r̂<sub>n</sub>, q̂<sub>n</sub> only and not on the box B<sub>n+1</sub>, by ŷ<sub>0</sub> = r̂<sub>n</sub> and

```math
\hat e_i=2\,𝒫_\delta\bigl(3^s\chi^{-s}\hat y_i\bigr)*\Bigl(\hat r_n+\hat q_n+\sum_{i'< i}\hat e_{i'}\Bigr),\qquad\hat y_{i+1}=\hat e_i.
```

We claim that for m<sub>0</sub> large, for all i ≤ 199,

```math
[\![Y_i]\!]'_{\sigma^{(i)}}\le\hat y_i,\quad[\![E_i]\!]'_{\sigma^{(i+1)}}\le\hat e_i,\qquad\|\hat e_i\|\le2^{-0.006(i+1)m}\|\hat r_n\|.\qquad(4.13)
```

First the norms. $`\|3^s\chi^{-s}\hat y_0\|\le2\cdot2^{0.0039m}\epsilon\le4\cdot2^{-0.0061m}\le\frac18s\delta^2`$. By Lemma 4.5 ‖𝒫<sub>δ</sub>(3<sup>s</sup> χ<sup>−s</sup> ŷ<sub>i</sub>)‖ ≤ Cδ<sup>−3</sup> 2<sup>0.0039m</sup>‖ŷ<sub>i</sub>‖ as long as ‖ŷ<sub>i</sub>‖ ≤ ϵ, hence, if the third assertion of (4.13) holds for the smaller indices, $`\|\hat e_i\|\le C\delta^{-3}2^{0.0039m}\|\hat y_i\|\cdot3\epsilon\le2^{-0.006m}\|\hat y_i\|`$. This is the third assertion.

Now the first two, by induction. The first one is clear for i = 0 and follows from the second one with i−1 for i ≥ 1. By (4.12) and the definition of the Y<sub>i′</sub>, T<sup>(i)</sup> arises from R<sub>n</sub> + Q<sub>n</sub> + ∑<sub>i′\<i</sub> E<sub>i′</sub> by omitting certain monomials from each summand; so $`[\![T^{(i)}]\!]'_{\sigma^{(i)}}\le\hat r_n+\hat q_n+\sum_{i'<i}\hat e_{i'}`$, and the same bound holds for Y<sub>i</sub>, because Y<sub>i</sub> is a part of R<sub>n</sub> or of E<sub>i−1</sub>. The coefficient of F<sub>i</sub> at μ = (l,m) is $`(Y_i)_\mu/(\mathrm il\cdot\omega)`$, where l is n-admissible and its class is not bad. By Lemma 4.6(a) [[F<sub>i</sub>]]′<sub>σ<sup>(i)</sup></sub> ≤ 3<sup>s</sup> χ<sup>−s</sup> ŷ<sub>i</sub>. Lemma 4.5 with σ = σ<sup>(i+1)</sup> yields the second assertion. (F<sub>i</sub> is real, since Y<sub>i</sub> is real and the set of bad classes is symmetric. The flow φ<sub>F<sub>i</sub></sub><sup>t</sup> maps 𝒟<sub>σ<sup>(i+1)</sup></sub> into 𝒟<sub>σ<sup>(i)</sup></sub>.)

The third assertion of (4.13) and ‖r̂<sub>n</sub>‖ ≤ ϵ imply, for m<sub>0</sub> large,

```math
\sum_{i\le199}\|\hat e_i\|\le\|\hat r_n\|,\qquad\|\hat e_{199}\|\le2^{-1.2m}\|\hat r_n\|.\qquad(4.14)
```

*Result of the substeps.* Let σ′ = σ<sup>(200)</sup> = σ<sub>n</sub>−800δ, and let b̂ = r̂<sub>n</sub> + ∑<sub>i≤199</sub> ê<sub>i</sub>, ‖b̂‖ ≤ 2‖r̂<sub>n</sub>‖. Then

```math
H^{(200)}=𝒩+Z+B^{\rm bad}+Y_{200}+Q',\quad Z=R_n^Z+\sum_iE_i^Z,\quad B^{\rm bad}=R_n^{\rm bad}+\sum_iE_i^{\rm bad},\quad Q'=Q_n+\sum_iE_i^Q,
```

```math
[\![B^{\rm bad}]\!]'_{\sigma'}(c)\le𝟏_{\{c\text{ bad for }B_{n+1}\}}\,\hat b(c),\qquad\bigl\|[\![Y_{200}]\!]'_{\sigma'}\bigr\|\le2^{-1.2m}\epsilon,\qquad\bigl\|[\![Q']\!]'_{\sigma'}\bigr\|\le2\epsilon,\qquad\bigl\|[\![Z]\!]_{\sigma'}'\bigr\|\le2\epsilon.\qquad(4.15)
```

*Frequencies.* Let Z = ∑<sub>j</sub> η<sub>j</sub> I<sub>j</sub> y<sub>j</sub>, and ω<sub>j</sub><sup>(n+1)</sup> = ω<sub>j</sub><sup>(n)</sup>+η<sub>j</sub>. In (4.6) the row k = j and the monomial y<sub>j</sub> (class 0, weight (e<sup>σ′</sup> β<sub>j</sub>)<sup>2s</sup>) give, with the two versions of the norm, j sup<sub>B<sub>n+1</sub></sub> |η<sub>j</sub>| ≤ (2ϵ)<sup>1/s</sup> and $`\sup|\eta_j|+2^{-m_{n+1}}\sum_i\sup|\partial_{v_i}\eta_j|\le(2\epsilon)^{1/s}`$. Since (2ϵ)<sup>1/s</sup> = 4<sup>1000</sup> 2<sup>−10m</sup> ≤ 2<sup>−9m</sup> for m<sub>0</sub> large,

```math
\sup_{B_{n+1}}|\eta_j|\le2^{-9m_n}/j,\qquad\sum_i\sup_{B_{n+1}}|\partial_{v_i}\eta_j|\le2^{4m_n-9m_n}=2^{-5m_n}.\qquad(4.16)
```

By (H1) and (4.16) for all previous levels, (4.10) holds for ω<sup>(n+1)</sup> on B<sub>n+1</sub>.

### 4.7 Transition to the next level

H<sup>(200)</sup> is a function on the phase space, written as a series in z, z̄ and y = ς<sub>n</sub><sup>−1</sup>(zz̄−1). Let y′ = ς<sub>n+1</sub><sup>−1</sup>(zz̄−1), so y = ρ<sub>n</sub> y′, and

```math
H_{n+1}=\rho_n^{-1}H^{(200)}\quad\text{(without constant term), written as a series in }z,\bar z,y'.
```

The bracket (4.1) with ς<sub>n+1</sub> = ρ<sub>n</sub> ς<sub>n</sub> is ρ<sub>n</sub> times the bracket with ς<sub>n</sub>. So H<sub>n+1</sub> with ς<sub>n+1</sub> and H<sup>(200)</sup> with ς<sub>n</sub> have the same Hamiltonian equations. The coefficient at (l,m) is multiplied by ρ<sub>n</sub><sup>|m|−1</sup>. In particular the integrable part is ∑<sub>j</sub> ω<sub>j</sub><sup>(n+1)</sup> I<sub>j</sub> y<sub>j</sub>′. R<sub>n+1</sub> and Q<sub>n+1</sub> are the parts of ρ<sub>n</sub><sup>−1</sup>(B<sup>bad</sup>+Y<sub>200</sub>+Q′) which are of type R and of type Q at level n+1. The monomials of B<sup>bad</sup> and Y<sub>200</sub> have |m| ≤ 1, a<sub>n</sub>(μ) ≤ 2, hence a<sub>n+1</sub>(μ) ≤ 2: they belong to R<sub>n+1</sub>.

We have to compare the norms of level n+1 with those of level n.

**Lemma 4.7.** *Let m<sub>0</sub> be large, let E be a series with coefficients in C<sup>1</sup>(B<sub>n+1</sub>), and let E<sub>a</sub> be the part of E which consists of the monomials with a<sub>n</sub>(μ) = a. Then for σ′−δ<sub>n</sub> ≤ σ″ ≤ σ′*

```math
\bigl\|[\![E_a]\!]_{n+1,\sigma_{n+1}}\bigr\|_{g_{n+1}}\le\Theta_a\,\bigl\|[\![E_a]\!]'_{n,\sigma''}\bigr\|_{g_n},\qquad\Theta_a\le2^{0.005m_n}\ (a\le2),\qquad\sum_{a\ge3}\Theta_a\le2^{-0.18m_n}.
```

*(Here [[·]]<sub>n+1,σ</sub> is formed with the classes and weights of level n+1 and the coefficients at μ = (l,m) with respect to y; the factor ρ<sub>n</sub><sup>|m|−1</sup> is not included.)*

*Proof.* The coefficient norms are the same on both sides (B = B<sub>n+1</sub>, ϑ = 2<sup>−m<sub>n+1</sub></sup>). So we have to compare the weights and the classes.

*Weights.* Let ϕ(j) = min{max(1,j/J<sub>n−1</sub>),J<sub>n</sub>/J<sub>n−1</sub>}. Then β<sub>n,j</sub>/β<sub>n+1,j</sub> = ϕ(j)<sup>D</sup> (check the cases j ≤ J<sub>n−1</sub>, J<sub>n−1</sub> < j ≤ J<sub>n</sub>, j > J<sub>n</sub>). Consider the row k of (4.6) and a monomial μ = (l,m) with k ∈ supp μ, a = a<sub>n</sub>(μ). The quotient of the two weights is Ω<sup>sD</sup> e<sup>−s(σ″−σ<sub>n+1</sub>)|μ|</sup> with

```math
\Omega=\phi(k)^2\prod_j\phi(j)^{-d_j(\mu)}\cdot\frac{1+|p(l)|/J_n}{1+|p(l)|/J_{n-1}} .
```

*If a ≥ 3*, then ϕ(k) ≤ J<sub>n</sub>/J<sub>n−1</sub>, ∏<sub>j</sub> ϕ(j)<sup>d<sub>j</sub></sup> ≥ (J<sub>n</sub>/J<sub>n−1</sub>)<sup>a</sup> and the last factor is ≤ 1, so by (4.8) Ω<sup>sD</sup> ≤ (J<sub>n</sub>/J<sub>n−1</sub>)<sup>−(a−2)sD</sup> = 2<sup>−(a−2)m<sub>n</sub>/5</sup>.

*In every case* Ω ≤ 3|μ|. This is clear if d<sub>k</sub>(μ) ≥ 2. Let d<sub>k</sub>(μ) = 1, so l<sub>k</sub> = ±1. Let i be the largest index ≠ k with l<sub>i</sub> ≠ 0 (i := 0 if there is none). Then k ≤ |p(l)| + ∑<sub>j≠k</sub> j|l<sub>j</sub>| ≤ |p(l)| + |μ| i. If |μ|i ≥ k/2, then ϕ(i) ≥ ϕ(k)/(2|μ|), because ϕ(j/b) ≥ ϕ(j)/b for b ≥ 1; hence Ω ≤ ϕ(k)ϕ(i)<sup>−1</sup> ≤ 2|μ|. Otherwise |p(l)| ≥ k/2. The last factor of Ω is decreasing in |p(l)|, so $`\Omega\le\phi(k)\frac{1+k/(2J_n)}{1+k/(2J_{n-1})}`$. For k ≤ J<sub>n</sub> this is at most $`\frac32\phi(k)/(1+\frac k{2J_{n-1}})\le3`$; for k > J<sub>n</sub> it is $`\frac{J_n+k/2}{J_{n-1}+k/2}\le3`$.

Since σ″−σ<sub>n+1</sub> ≥ 3δ<sub>n</sub>, and (3x)<sup>sD</sup> e<sup>−3sδ<sub>n</sub> x</sup> ≤ (D/δ<sub>n</sub>)<sup>sD</sup> for all x > 0 (the maximum is at x = D/(3δ<sub>n</sub>)), the quotient of the weights is always at most

```math
\Gamma_n:=(D/\delta_n)^{sD}=(2^{n+13}D)^{sD}\le2^{0.0005m_n}\quad(m_0\text{ large}).
```

*Classes.* Let u(k,μ) ≥ 0 be the terms of (4.6) (level n), so [[E]]′(c) = sup<sub>k</sub> ∑<sub>μ∈c</sub> u(k,μ) (for each of the two versions). A class c̄ of level n+1 is contained in exactly one class c of level n, and sup<sub>k</sub> ∑<sub>μ∈c̄</sub> u ≤ sup<sub>k</sub> ∑<sub>μ∈c</sub> u. Therefore the left hand side of the assertion is at most ∑<sub>c</sub> g<sub>n</sub>(c) ν<sub>a</sub>(c) [[E<sub>a</sub>]]′(c) times the bound for the quotient of the weights, where ν<sub>a</sub>(c) is the number of classes of level n+1 in c which contain monomials with a<sub>n</sub>(μ) = a.

Let μ = (l,m) be such a monomial. Its class at level n+1 is determined by c and by the vector (l<sub>j</sub>)<sub>J<sub>n</sub>\<j≤J<sub>n+1</sub></sub>, whose ℓ<sup>1</sup>-norm is at most a. So ν<sub>a</sub>(c) ≤ (2J<sub>n+1</sub>+1)<sup>a</sup> ≤ (3J<sub>n+1</sub>)<sup>a</sup>, as every such vector is a sum of a vectors from {0}∪{±𝐞<sub>j</sub>: J<sub>n</sub> < j ≤ J<sub>n+1</sub>}. If a ≤ 2, then l = 0 or l is n-admissible, and the part (l<sub>j</sub>)<sub>j>J<sub>n</sub></sub> is determined by c and its smallest index a̲ (proof of Lemma 4.6(c)). If a̲ ≤ J<sub>n+1</sub> there are at most J<sub>n+1</sub> possibilities; if a̲ > J<sub>n+1</sub>, then (l<sub>j</sub>)<sub>J<sub>n</sub>\<j≤J<sub>n+1</sub></sub> = 0. So ν<sub>a</sub>(c) ≤ J<sub>n+1</sub>+1 ≤ 2J<sub>n+1</sub> for a ≤ 2.

As J<sub>n+1</sub> = 2<sup>4c′m<sub>n</sub></sup> ≤ 2<sup>0.004m<sub>n</sub></sup>, Θ<sub>a</sub> ≤ 2·2<sup>0.004m<sub>n</sub></sup> Γ<sub>n</sub> ≤ 2<sup>0.005m<sub>n</sub></sup> for a ≤ 2, and for a ≥ 3 Θ<sub>a</sub> ≤ (3·2<sup>0.004m<sub>n</sub></sup>)<sup>a</sup> 2<sup>−(a−2)m<sub>n</sub>/5</sup>. The sum over a ≥ 3 is at most 2·27·2<sup>(0.012−0.2)m<sub>n</sub></sup> ≤ 2<sup>−0.18m<sub>n</sub></sup>. ∎

*Estimate of Q<sub>n+1</sub> and of a part of R<sub>n+1</sub>.* Let E = Q′. By definition, a monomial of Q′ has |m| ≥ 2, or |m| ≤ 1 and a<sub>n</sub>(μ) ≥ 3. The factor (ρ<sub>n</sub><sup>|m|−1</sup>)<sup>s</sup> is at most ρ<sub>n</sub><sup>s</sup> = 2<sup>−m<sub>n</sub>/10</sup> in the first case and at most ρ<sub>n</sub><sup>−s</sup> = 2<sup>m<sub>n</sub>/10</sup> in the second. By Lemma 4.7 and (4.15) the [[·]]<sub>n+1,σ<sub>n+1</sub></sub>-norm of ρ<sub>n</sub><sup>−1</sup>Q′ is at most

```math
\bigl(2^{-0.1m_n}\cdot4\cdot2^{0.005m_n}+2^{0.1m_n}\cdot2\cdot2^{-0.18m_n}\bigr)\cdot2\epsilon_n\le2^{-0.07m_n}\le\tfrac14\epsilon_{n+1},\qquad(4.17)
```

because ϵ<sub>n+1</sub> = 2·2<sup>−0.04m<sub>n</sub></sup>. (We apply Lemma 4.7 to the part of Q′ with |m| ≥ 2 and to the part with |m| ≤ 1, and use that [[·]] of a part of a series is at most [[·]] of the series.) So ‖q̂<sub>n+1</sub>‖ ≤ ¼ϵ<sub>n+1</sub>, and ρ<sub>n</sub><sup>−1</sup>Q′ contributes at most ¼ϵ<sub>n+1</sub> to ‖r̂<sub>n+1</sub>‖.

*Estimate of the rest of R<sub>n+1</sub>.* By Lemma 4.7 (a ≤ 2) the contribution of ρ<sub>n</sub><sup>−1</sup>Y<sub>200</sub> is at most $`3\cdot2^{0.1m_n+0.005m_n}2^{-1.2m_n}\epsilon_n\le\frac14\epsilon_{n+1}`$. By Lemma 4.7 with σ″ = σ′−δ<sub>n</sub> the contribution of ρ<sub>n</sub><sup>−1</sup>B<sup>bad</sup> is at most

```math
3\cdot2^{0.105m_n}\,\bigl\|[\![B^{\rm bad}]\!]'_{\sigma'-\delta_n}\bigr\|\le3\cdot2^{0.105m_n}(S_1+S_2),\qquad S_1=\sum_{c:\,0<|c_{\rm low}|\le K_n}g_n(c)𝟏_{\{c\text{ bad for }B_{n+1}(v)\}}\hat b(c),
```

where $`S_2=\sum_{|c_{\rm low}|>K_n}g_n(c)[\![B^{\rm bad}]\!]'_{\sigma'-\delta_n}(c)`$ is the sum over the classes with |c<sub>low</sub>| > K<sub>n</sub>. As |μ| ≥ |l| > K<sub>n</sub> for the monomials in these classes, S<sub>2</sub> ≤ e<sup>−sδ<sub>n</sub> K<sub>n</sub></sup>‖b̂‖ ≤ 2<sup>−m<sub>n</sub></sup> for m<sub>0</sub> large.

### 4.8 The measure of the good set

The class function b̂ is 𝔉<sub>n</sub>-measurable, i.e. it depends on the box B<sub>n</sub>(v) only: R<sub>n</sub>, Q<sub>n</sub> and ω<sup>(n)</sup> depend on B<sub>n</sub> only, since the boxes are nested and the decisions at the levels < n were made with the centres of B<sub>1</sub>, …, B<sub>n</sub>, and b̂ is a function of r̂<sub>n</sub>, q̂<sub>n</sub>. This is the reason for working with majorants in Section 4.6: *in all 200 substeps the same classes are bad, and the bounds of all terms which are produced do not depend on the choice of the bad classes.* So Lemma 4.6(c) can be applied to every term of S<sub>1</sub>, and on G<sub>n</sub>

```math
𝔼(S_1\mid𝔉_n)\le16\cdot2^{-0.95m_n}\|\hat b\|\le64\cdot2^{-0.95m_n}.
```

By Markov's inequality 3·2<sup>0.105m<sub>n</sub></sup>(S<sub>1</sub>+S<sub>2</sub>) ≤ ¼ϵ<sub>n+1</sub> outside a set of conditional probability at most 2<sup>−0.7m<sub>n</sub></sup>, if m<sub>0</sub> is large. Outside this set ‖r̂<sub>n+1</sub>‖ ≤ ¾ϵ<sub>n+1</sub>. Consequently

```math
ℙ(G_n\setminus G_{n+1})\le2^{-0.7m_n}\qquad(n\ge0).
```

Let G be the intersection of all G<sub>n</sub>, without the points on the boundaries of boxes. Then ℙ(B<sub>0</sub>∖G) ≤ ∑<sub>n</sub> 2<sup>−0.7m<sub>n</sub></sup> ≤ 2<sup>−m<sub>0</sub>/2</sup>.

### 4.9 The torus

Let v ∈ G; we insert this value of the parameters everywhere. The classes and weights of the previous sections change with the level. To estimate the transformations we use a norm which is the same at all levels. For families w = (w<sub>x</sub>)<sub>x∈𝒳</sub> and Hamiltonians G with numerical coefficients let

```math
[w]_\sigma^\circ=\sup_{x\in𝒳}\sum_\mu W_{k(x)}(\mu)|w_{x,\mu}|^se^{s\sigma|\mu|},\qquad[\![G]\!]_\sigma^\circ=\sup_kI_k^{-s}\sum_{\mu:\,k\in\mathrm{supp}\,\mu}W_k(\mu)|G_\mu|^se^{s\sigma|\mu|}.
```

This is the case β<sub>j</sub> = ϰ<sub>j</sub> = 1, 𝒞 = {0}, g = 1 of the definitions of Section 4.2; the scale is that of the level. Lemmas 4.1–4.5 hold for it; class functions are now numbers, and the convolution is the product. The domain is 𝒟<sub>σ</sub><sup>∘</sup> = {|z<sub>j</sub>|,|z̄<sub>j</sub>| ≤ e<sup>σ</sup>,|y<sub>j</sub>| ≤ e<sup>2σ</sup>}.

**Lemma 4.8.** *For ½ ≤ σ ≤ 1−δ<sub>n</sub> and every G: [[G]]<sup>∘</sup><sub>σ</sub> ≤ Γ<sub>n</sub>‖[[G]]<sub>n,σ+δ<sub>n</sub></sub>‖<sub>g<sub>n</sub></sub>, and the same with [[·]]′<sub>n</sub>.*

*Proof.* Let k ∈ supp μ, μ = (l,m). We claim

```math
\beta_{n,k}^2\le\bigl(2|\mu|\bigr)^D\Bigl(1+\frac{|p(l)|}{J_{n-1}}\Bigr)^D\prod_j\beta_{n,j}^{d_j(\mu)}.
```

This is clear if d<sub>k</sub>(μ) ≥ 2. If d<sub>k</sub>(μ) = 1, let i be as in the proof of Lemma 4.7. Either |μ|i ≥ k/2; then β<sub>n,k</sub> ≤ (2|μ|)<sup>D</sup> β<sub>n,i</sub>. Or |p(l)| ≥ k/2; then $`\beta_{n,k}\le\max(1,2|p(l)|/J_{n-1})^D\le2^D(1+|p(l)|/J_{n-1})^D`$. In both cases the claim follows. Raising it to the power s and using (2x)<sup>sD</sup> e<sup>−sδ<sub>n</sub> x</sup> ≤ (D/δ<sub>n</sub>)<sup>sD</sup> = Γ<sub>n</sub> for x = |μ| we get

```math
I_k^{-s}W_k(\mu)|G_\mu|^se^{s\sigma|\mu|}\le\Gamma_n\,g_n(l)\,I_k^{-s}\beta_{n,k}^{-2s}W_k(\mu)|G_\mu|^sw_{\sigma+\delta_n}(\mu).
```

Sum over all μ with k ∈ supp μ, first within the classes, and take the supremum over k. ∎

*The transformations.* Let F<sub>n,i</sub> (0 ≤ i ≤ 199) be the functions of Section 4.6 for the box B<sub>n+1</sub>(v), and $`\Phi_n=\varphi^1_{F_{n,0}}\circ\varphi^1_{F_{n,1}}\circ\dots\circ\varphi^1_{F_{n,199}}`$, so H<sup>(200)</sup> = H<sub>n</sub>∘Φ<sub>n</sub>. By Lemma 4.8, the estimate [[F<sub>n,i</sub>]]′ ≤ 3<sup>s</sup> χ<sub>n</sub><sup>−s</sup> ŷ<sub>i</sub> and Section 4.6,

```math
[\![F_{n,i}]\!]^\circ_{\sigma^{(i)}-\delta_n}\le\Gamma_n\cdot4\cdot2^{-0.0061m_n}\le2^{-0.0055m_n}.
```

By Lemma 4.2 and Lemma 4.4 φ<sup>t</sup><sub>F<sub>n,i</sub></sub> = id+u with $`[u]^\circ_{\sigma^{(i)}-3\delta_n}\le\frac4{\delta_n}2^{-0.0055m_n}\le2^{-0.0053m_n}`$, and by Lemma 4.3 a composition w ↦ w∘φ<sup>1</sup><sub>F<sub>n,i</sub></sub> increases the norm at most by the factor 1+2<sup>−0.005m<sub>n</sub></sup> if σ is diminished by δ<sub>n</sub>. As σ<sup>(i)</sup>−σ<sup>(i+1)</sup> = 4δ<sub>n</sub>, it follows that for m<sub>0</sub> large

```math
[\Phi_n-\mathrm{id}]^\circ_{\sigma_{n+1}+\delta_n}\le f_n:=2^{-0.005m_n}.\qquad(4.18)
```

Let Ψ<sub>0</sub> = id, Ψ<sub>n+1</sub> = Ψ<sub>n</sub>∘Φ<sub>n</sub>. These are maps of the phase space (in the variables z, z̄); there is no rescaling of z, z̄. If |y<sub>j</sub>′| ≤ e<sup>2σ</sup>, y′ = ς<sub>n+1</sub><sup>−1</sup>(zz̄−1), then also |y<sub>j</sub>| = ρ<sub>n</sub>|y<sub>j</sub>′| ≤ e<sup>2σ</sup>. So Ψ<sub>n</sub> is defined on the set 𝒟<sub>σ<sub>n</sub></sub><sup>∘</sup> of the level n, and by Sections 4.6, 4.7 it maps solutions of the equations of H<sub>n</sub> (scale ς<sub>n</sub>) to solutions of the equations of H<sub>0</sub> (scale ς<sub>0</sub>). For x ∈ {z<sub>k</sub>,z̄<sub>k</sub>} write x∘Ψ<sub>n</sub> = x+A<sup>(n)</sup><sub>x</sub>, a series in the monomials e<sub>μ</sub> of level n. Then

```math
A_x^{(n+1)}=(\Phi_n-\mathrm{id})_x+A_x^{(n)}\circ\Phi_n,
```

rewritten in the variables of level n+1, which multiplies the coefficient at (l,m) by ρ<sub>n</sub><sup>|m|</sup> ≤ 1. With Lemma 4.3 we get $`[A^{(n+1)}]^\circ_{\sigma_{n+1}}\le f_n+(1+Cf_n/\delta_n)[A^{(n)}]^\circ_{\sigma_n}`$ (only the components z<sub>k</sub>, z̄<sub>k</sub> are considered), hence

```math
[A^{(n)}]_{\sigma_n}^\circ\le2\sum_{i< n}f_i\le2^{-0.004m_0}.\qquad(4.19)
```

Let $`𝐊_n(\theta)=\Psi_n(z=e^{\mathrm i\theta},\bar z=e^{-\mathrm i\theta})`$; in these points y = 0 at every level. The z<sub>k</sub>-component of 𝐊<sub>n</sub> is $`e^{\mathrm i\theta_k}(1+A_k^{(n)}(\theta))`$, A<sup>(n)</sup><sub>k,l</sub> = the coefficient of A<sup>(n)</sup><sub>z<sub>k</sub></sub> at (l+𝐞<sub>k</sub>,0). As supp l∪{k} = supp(l+𝐞<sub>k</sub>)∪{k} and |l| ≤ |l+𝐞<sub>k</sub>|+1, (4.19) gives |A<sup>(n)</sup>|<sup>∘</sup> ≤ e<sup>s/2</sup> 2<sup>−0.004m<sub>0</sub></sup> ≤ 2<sup>−m<sub>0</sub>/300</sup>. By Lemma 4.3 and (4.18) the differences A<sup>(n+1)</sup>−A<sup>(n)</sup> at y = 0 are bounded in the same way by f<sub>n</sub>+Cf<sub>n</sub>/δ<sub>n</sub>, which is summable. So 𝐊<sub>n</sub> converges uniformly on {|Im θ<sub>j</sub>| ≤ ½} to 𝐊, $`z_k=e^{\mathrm i\theta_k}(1+A_k)`$, and (b) follows. For real θ the points 𝐊<sub>n</sub>(θ), 𝐊(θ) are real.

*Dynamics.* By (4.16) ω<sup>(n)</sup>(v) converges to some ω, and

```math
|\omega_j-\omega_j^{(n)}(v)|\le\sum_{i\ge n}2^{-9m_i}/j\le2\cdot2^{-9m_n}/j.\qquad(4.20)
```

For n = 0 this is (c). Let T = R<sub>n</sub>+Q<sub>n</sub>. By Lemma 4.8 [[T]]<sup>∘</sup><sub>σ<sub>n</sub>−δ<sub>n</sub></sub> ≤ 2Γ<sub>n</sub> ϵ<sub>n</sub> ≤ 2<sup>−0.0094m<sub>n</sub></sup>, and by Lemma 4.2 (with δ = ⅛) [X<sub>T</sub>]<sup>∘</sup><sub>1/2</sub> ≤ 16·2<sup>−0.0094m<sub>n</sub></sup>. Hence |{x,T}| ≤ (16·2<sup>−0.0094m<sub>n</sub></sup>)<sup>1/s</sup> ≤ 2<sup>−9m<sub>n</sub></sup> on 𝒟<sup>∘</sup><sub>1/2</sub> (level n) for all x ∈ 𝒳. The equations of H<sub>n</sub> are

```math
\dot z_k=\mathrm i\omega_k^{(n)}z_k+\{z_k,T\},\qquad\dot y_k=\{y_k,T\}.
```

Let θ<sup>0</sup> ∈ 𝕋<sup>Λ</sup>, 𝖳 > 0, and consider the (real) solution with the initial value $`z=e^{\mathrm i\theta^0}`$, $`\bar z=e^{-\mathrm i\theta^0}`$ for |t| ≤ 𝖳. If n is so large that 𝖳2<sup>−9m<sub>n</sub></sup> ≤ 1, then |y<sub>k</sub>(t)| ≤ 𝖳2<sup>−9m<sub>n</sub></sup> ≤ 1, so |z<sub>k</sub>|<sup>2</sup> ≤ 1+ς<sub>n</sub> ≤ e, and the solution stays in 𝒟<sub>1/2</sub><sup>∘</sup>; moreover $`|z_k(t)-e^{\mathrm i(\theta_k^0+\omega_k^{(n)}t)}|\le𝖳2^{-9m_n}`$. The functions A<sub>x</sub><sup>(n)</sup>, considered as functions of the independent variables (z,z̄,y) on 𝒟<sub>1/2</sub><sup>∘</sup>, are Lipschitz continuous with respect to the maximum norm with a constant which does not depend on n, because $`\sum_\mu|\mu|\,|A^{(n)}_{x,\mu}|e^{|\mu|/2}\le C[A^{(n)}]^{\circ\,1/s}_{\sigma_n}`$ and σ<sub>n</sub> ≥ ¾. Therefore Ψ<sub>n</sub> of the solution converges to 𝐊(θ<sup>0</sup>+tω) uniformly for |t| ≤ 𝖳. The functions on the left are solutions of the equations of H<sub>0</sub>. Their values lie in the compact set 𝒟<sup>∘</sup><sub>σ<sub>1</sub>+δ<sub>0</sub></sub> of level 0: by (4.18), which contains the components y<sub>k</sub>, Φ<sub>i</sub> maps the set 𝒟<sup>∘</sup><sub>σ<sub>i+1</sub></sub> of level i+1 into the set 𝒟<sup>∘</sup><sub>σ<sub>i+1</sub>+δ<sub>i</sub></sub> ⊂ 𝒟<sub>σ<sub>i</sub></sub><sup>∘</sup> of level i. On that compact set the vector field of H<sub>0</sub> is continuous by Lemma 4.8 and Lemma 4.2. So the limit is a solution, too. This proves (a).

*Divisors.* ω is a Borel function on G as the limit of the ω<sup>(n)</sup>(v). Let l, n be as in (d). If v ∈ G and |l·ω(v)| ≤ 2<sup>−2m<sub>n</sub></sup>, then $`|l\cdot\omega^{(n)}(v)|\le2^{-2m_n}+2|l|2^{-9m_n}\le2\cdot2^{-2m_n}`$ by (4.20). Since supp l ⊂ [1,J<sub>n</sub>], Lemma 4.6(b) on the boxes B<sub>n</sub> ⊂ G<sub>n−1</sub> gives the bound 4·2<sup>m<sub>n</sub></sup>·2·2<sup>−2m<sub>n</sub></sup>. This is (d).

*Exactness.* We have $`d\alpha=\mathrm i\sum_kI_kdz_k\wedge d\bar z_k`$, and the vector field of a Hamiltonian F with respect to (4.1) satisfies ι<sub>X<sub>F</sub></sub> dα = −ςdF: $`\dot z_k=\frac{\mathrm i\varsigma}{I_k}\partial_{\bar z_k}F`$, $`\dot{\bar z}_k=-\frac{\mathrm i\varsigma}{I_k}\partial_{z_k}F`$, so $`\mathrm i\sum_kI_k(\dot z_kd\bar z_k-\dot{\bar z}_kdz_k)=-\varsigma dF`$. Hence $`\frac d{dt}(\varphi^t)^*\alpha=(\varphi^t)^*(d(\alpha(X_F))+\iota_{X_F}d\alpha)=d\bigl((\alpha(X_F)-\varsigma F)\circ\varphi^t\bigr)`$, and (φ<sub>F</sub><sup>1</sup>)<sup>\*</sup> α − α is the differential of a function which is defined on the domain of φ<sup>1</sup><sub>F</sub> in the phase space. By induction Ψ<sub>n</sub><sup>\*</sup> α − α = dS<sup>(n)</sup> near {|z<sub>j</sub>| = 1} with a function S<sup>(n)</sup> on the phase space. So ∫<sub>γ</sub> 𝐊<sub>n</sub><sup>\*</sup> α = ∫<sub>γ</sub> ∑<sub>k</sub> I<sub>k</sub> dθ<sub>k</sub> for closed curves γ in 𝕋<sup>Λ</sup>. The maps 𝐊<sub>n</sub> converge uniformly on a complex neighbourhood of 𝕋<sup>Λ</sup>, hence with their derivatives on 𝕋<sup>Λ</sup>, and (e) follows. Theorem 2 is proved. ∎

## 5. Tori of the truncated systems

### 5.1 The Hamiltonian in the coordinates of Section 4

Let K, c<sub>0</sub>, p<sub>max</sub>, M be as in Theorem 1. We fix

```math
c'=\min\Bigl\{\frac1{1000},\frac1{2(K+1)}\Bigr\},\qquad D=\frac4{15sc'}=\frac{800}{3c'},\qquad r_0=2e\cdot8^{1000},\quad\rho=e^6r_0,\quad R=e^{-1}r_0 .
```

Then (2e/r<sub>0</sub>)<sup>s</sup> = ⅛, and since 1/c′ ≤ 1000(K+1), the hypothesis M ≥ 2·10<sup>6</sup>(K+1) implies

```math
s\Bigl(\frac M2-3-2D\Bigr)\ge2,\qquad s\Bigl(\frac{M-3}2-D\Bigr)\ge4 .\qquad(5.1)
```

($`4D\le\frac{3200}3\cdot1000(K+1)`$, and M ≥ 4D+8003 is sufficient.) Constants C depend only on K, c<sub>0</sub>, p<sub>max</sub>, M from now on.

Let N ≥ 1 and

```math
H^{(N)}(q,\bar q)=\sum_{j\le N}\lambda_j^{(N)}q_j\bar q_j+P^{(N)}(q,\bar q).\qquad(5.2)
```

By Lemma 2.2, for |μ| small, Proposition 3.1 can be applied with this ρ and ε = C|μ|. We obtain Ξ and P′ with (3.3), (3.4) and H<sup>(N)</sup>∘Ξ = ∑<sub>j</sub> λ<sub>j</sub> q<sub>j</sub> q̄<sub>j</sub> + P′.

Let I<sub>j</sub> ∈ [½j<sup>−M</sup>,j<sup>−M</sup>], m<sub>0</sub> ∈ ℕ (to be chosen in (5.5)), ς<sub>0</sub> = 2<sup>−m<sub>0</sub>/(30s)</sup> as in Section 4.4, and

```math
q_j=I_j^{1/2}\bar z_j,\qquad\bar q_j=I_j^{1/2}z_j\qquad(j\le N).\qquad(5.3)
```

The bracket of Section 3 becomes $`\{z_j,\bar z_j\}=\mathrm i/I_j`$. So the equations of H<sup>(N)</sup>∘Ξ are the equations of ς<sub>0</sub><sup>−1</sup>H<sup>(N)</sup>∘Ξ with the bracket (4.1), ς = ς<sub>0</sub>. As q<sub>j</sub> q̄<sub>j</sub> = I<sub>j</sub>(1+ς<sub>0</sub>y<sub>j</sub>), up to a constant term

```math
\varsigma_0^{-1}H^{(N)}\circ\Xi=H_0:=\sum_{j\le N}\lambda_jI_jy_j+\varsigma_0^{-1}P'.
```

(This identity is used only near the torus of Theorem 2. There |q<sub>j</sub>|, |q̄<sub>j</sub>| < Rj<sup>−3/2</sup> by Proposition 5.2(b) below, so these points belong to the domain of Ξ. In the present section (5.3) even maps the whole domain 𝒟<sub>1</sub> of level 0 into the domain of Ξ: there $`|q_j|,|\bar q_j|\le I_j^{1/2}e\,\beta_{0,j}\le e\,j^{D-M/2}\le Rj^{-3/2}`$ by (5.1).)

*Boxes.* We use the parameters ṽ<sub>i</sub>, i ≤ N, of (2.1) in the role of the parameters v<sub>i</sub> of Section 4. If κ̃<sub>i</sub> ≤ 2<sup>−m<sub>0</sub></sup>, let τ<sub>i</sub> = κ̃<sub>i</sub>. Otherwise divide [−κ̃<sub>i</sub>,κ̃<sub>i</sub>] into 2<sup>h</sup> equal intervals of half-length τ<sub>i</sub> ∈ (2<sup>−m<sub>0</sub>−1</sup>,2<sup>−m<sub>0</sub></sup>]. This gives a partition of the parameter domain into boxes B<sub>0</sub>. For j ≤ J<sub>n</sub> we have $`\tilde\kappa_j\ge\frac{c_0}2J_n^{-K-1}\ge\frac{c_0}22^{-c'(K+1)m_n}\ge\frac{c_0}22^{-m_n/2}\ge2^{-m_n}`$ if m<sub>0</sub> is large (depending on c<sub>0</sub>). So $`\tau_j\ge\min(\tilde\kappa_j,\frac122^{-m_0})\ge\frac122^{-m_n}`$, which is (4.9). By Lemma 2.1(a), ω<sub>j</sub><sup>(0)</sup> = λ<sub>j</sub> satisfies (H1).

**Lemma 5.1.** *For every integer m<sub>0</sub> ≥ 300 and on each of these boxes ‖[[ς<sub>0</sub><sup>−1</sup>P′]]<sub>0,1</sub>‖<sub>g<sub>0</sub></sub> ≤ C<sub>2</sub> J<sub>0</sub> ς<sub>0</sub><sup>−s</sup>|μ|<sup>s</sup>, where C<sub>2</sub> ≥ 1 depends on K, c<sub>0</sub>, p<sub>max</sub>, M only (not on N, m<sub>0</sub>).*

*Proof.* For m<sub>0</sub> ≥ 300 the scale ς<sub>0</sub> satisfies (4.4). *Step 1: one monomial.* Let γ = (α,α′), r = |γ|. We have $`q^\gamma=\prod_jI_j^{d_j(\gamma)/2}\,\bar z_j^{\alpha_j}z_j^{\alpha_j'}`$, a product of r factors z<sub>j</sub>, z̄<sub>j</sub>. By Lemma 4.1 it is a sum of monomials e<sub>λ</sub> with supp λ ⊂ supp γ, with the charge vector l(γ) = α′−α, and with ∑<sub>λ</sub> a<sub>λ</sub><sup>s</sup> w<sub>1</sub>(λ) ≤ ∏<sub>j</sub> (eβ<sub>0,j</sub>)<sup>sd<sub>j</sub>(γ)</sup>. Note p(l(γ)) = p(γ). Moreover ‖f‖<sub>B<sub>0</sub>,2<sup>−m<sub>0</sub></sup></sub> ≤ ‖f‖<sub>(1)</sub>. Therefore, for the two versions i = 0, 1 of (4.6) and every class c of level 0,

```math
[\![\varsigma_0^{-1}P']\!]_{0,1}^{(i)}(c)\le\varsigma_0^{-s}\sup_k\sum_{\gamma:\,l(\gamma)\in c,\ k\in\mathrm{supp}\,\gamma}T_{k,\gamma}^s,\quad T_{k,\gamma}=\varkappa_kI_k^{-1}\beta_{0,k}^{-2}W_k(\mathrm{supp}\,\gamma)^{1/s}\|P'_\gamma\|_{(i)}\prod_j(I_j^{1/2}e\beta_{0,j})^{d_j(\gamma)},
```

with ϰ<sub>k</sub> = k<sup>1−i</sup>. Let n<sub>1</sub> ≥ n<sub>2</sub> ≥ … ≥ n<sub>r</sub> be the modes of γ (each j occurs d<sub>j</sub>(γ) times), and p = p(γ). By (3.3) $`\varkappa_k\|P_\gamma'\|_{(i)}\le C|\mu|\,k^{-3}r_0^{2-r}e^{-|p|/4}\prod_in_i^{3/2}`$. Further I<sub>k</sub><sup>−1</sup> ≤ 2k<sup>M</sup>, W<sub>k</sub>(supp γ)<sup>1/s</sup> ≤ 2(n<sub>1</sub>/k)<sup>M/2</sup>, ∏<sub>j</sub> I<sub>j</sub><sup>d<sub>j</sub>/2</sup> ≤ ∏<sub>i</sub> n<sub>i</sub><sup>−M/2</sup>. Since β<sub>0,j</sub> = max(1,j/J<sub>−1</sub>)<sup>D</sup>, we have $`\beta_{0,k}^{-2}\beta_{0,n_1}\beta_{0,n_2}\le(\beta_{0,n_1}/\beta_{0,k})^2\le(n_1/k)^{2D}`$ and β<sub>0,n<sub>i</sub></sub> ≤ n<sub>i</sub><sup>D</sup>. So

```math
T_{k,\gamma}\le C|\mu|\Bigl(\frac e{r_0}\Bigr)^re^{-|p|/4}\Bigl(\frac k{n_1}\Bigr)^{\frac M2-3-2D}\Bigl(\frac{n_1}{n_2}\Bigr)^{\frac{M-3}2}\prod_{i\ge3}n_i^{-\frac{M-3}2+D},
```

because $`k^{M-3}(n_1/k)^{M/2}\prod_in_i^{-(M-3)/2}=(k/n_1)^{M/2-3}(n_1/n_2)^{(M-3)/2}\prod_{i\ge3}n_i^{-(M-3)/2}`$. As p is a sum of the numbers ±n<sub>i</sub>, n<sub>1</sub> ≤ |p|+(r−1)n<sub>2</sub> ≤ (|p|+r)n<sub>2</sub>, and (|p|+r)<sup>(M−3)/2</sup> ≤ C2<sup>r</sup> e<sup>|p|/8</sup>. With (5.1) we get

```math
T_{k,\gamma}^s\le A_\gamma\,\Bigl(\frac k{n_1}\Bigr)^2,\qquad A_\gamma=C|\mu|^s\,8^{-r}\,e^{-s|p|/8}\prod_{i\ge3}n_i^{-4}.\qquad(5.4)
```

*Here the localisation in p(γ), i.e. Proposition 3.1, is indispensable: without it the factor (n<sub>1</sub>/n<sub>2</sub>)<sup>(M−3)/2</sup> could not be controlled.*

*Step 2: families.* Let ϵ<sub>i</sub> = 1 if the i-th mode belongs to a factor q̄ and ϵ<sub>i</sub> = −1 if it belongs to a factor q; so p = ∑<sub>i</sub> ϵ<sub>i</sub> n<sub>i</sub>. We combine all γ with the same 𝔣 = (r; ϵ<sub>1</sub>,…,ϵ<sub>r</sub>; n<sub>3</sub>,…,n<sub>r</sub>; p) to a *family*. (Every γ belongs to at least one family.) In a family A<sub>γ</sub> = A<sub>𝔣</sub> is constant, and γ is determined by n<sub>1</sub>, and also by n<sub>2</sub>, because ϵ<sub>1</sub>n<sub>1</sub>+ϵ<sub>2</sub>n<sub>2</sub> = p − ∑<sub>i≥3</sub> ϵ<sub>i</sub> n<sub>i</sub>.

*The γ of a family 𝔣 belong to at most J<sub>0</sub>+1 ≤ 2J<sub>0</sub> classes of level 0.* There are at most J<sub>0</sub> elements with n<sub>2</sub> ≤ J<sub>0</sub>. For the others n<sub>1</sub>, n<sub>2</sub> > J<sub>0</sub>; so l(γ)<sub>low</sub> and ∑<sub>j>J<sub>0</sub></sub> l<sub>j</sub> are determined by 𝔣, and so is ∑<sub>j>J<sub>0</sub></sub> jl<sub>j</sub> = p − ∑<sub>j≤J<sub>0</sub></sub> jl<sub>j</sub>. They belong to one class.

*For fixed k* we have ∑<sub>γ∈𝔣,k∈supp γ</sub> (k/n<sub>1</sub>)<sup>2</sup> ≤ 4n<sub>3</sub>: there is at most one γ with n<sub>1</sub> = k and at most one with n<sub>2</sub> = k, and if k ∈ {n<sub>3</sub>,…,n<sub>r</sub>}, then ∑<sub>n<sub>1</sub>≥k</sub> (k/n<sub>1</sub>)<sup>2</sup> ≤ 2k ≤ 2n<sub>3</sub>.

*Step 3: summation.* On the classes of 𝔣 we have g<sub>0</sub> = (1+|p|/J<sub>−1</sub>)<sup>sD</sup> ≤ (1+|p|)<sup>sD</sup>. Hence

```math
\bigl\|[\![\varsigma_0^{-1}P']\!]^{(i)}_{0,1}\bigr\|_{g_0}\le\varsigma_0^{-s}\sum_{𝔣}2J_0(1+|p|)^{sD}\,4n_3A_{𝔣}\le C|\mu|^sJ_0\varsigma_0^{-s}\sum_{r\ge4}2^r8^{-r}\sum_{p\inℤ}(1+|p|)^{sD}e^{-s|p|/8}\sum_{n_3,\dots,n_r\ge1}\prod_{i\ge3}n_i^{-3},
```

where 2<sup>r</sup> counts the signs. The last sum is ζ(3)<sup>r−2</sup> ≤ 2<sup>r/2</sup>, and ∑<sub>r</sub> 2<sup>r</sup> 8<sup>−r</sup> 2<sup>r/2</sup> < ∞. ∎

*Choice of m<sub>0</sub>.* We have J<sub>0</sub>ς<sub>0</sub><sup>−s</sup> = 2<sup>(c′+1/30)m<sub>0</sub></sup>. Let m<sub>0</sub> be the largest integer with

```math
C_2|\mu|^s2^{(c'+\frac1{30})m_0}\le2^{-m_0/100}.\qquad(5.5)
```

For |μ| small m<sub>0</sub> ≥ m<sub>\*</sub>, and Theorem 2 can be applied to H<sub>0</sub> on every box B<sub>0</sub> (with R<sub>0</sub> = ς<sub>0</sub><sup>−1</sup>P′ without its constant term, Q<sub>0</sub> = 0). As c′+1/30+1/100 ≤ 1/22 and m<sub>0</sub>+1 violates (5.5),

```math
2^{-m_0}\le C|\mu|^{22s}\le C|\mu|^{1/50}.\qquad(5.6)
```

### 5.2 The tori

Let 𝒢′<sub>N</sub> ⊂ 𝒱<sub>N</sub> be the union of the sets G of Theorem 2 over all boxes B<sub>0</sub> (translated into the variables v<sub>i</sub> = 2iṽ<sub>i</sub>). By Theorem 2 and (5.6) ℙ(𝒱<sub>N</sub>∖𝒢<sub>N</sub>′) ≤ 2<sup>−m<sub>0</sub>/2</sup> ≤ C|μ|<sup>1/100</sup>.

*Rational independence.* Let l<sup>(1)</sup>, l<sup>(2)</sup>, … be an enumeration of all finitely supported l ∈ ℤ<sup>ℕ</sup>∖{0}. For each i choose n<sub>i</sub> with |l<sup>(i)</sup>| ≤ 2<sup>m<sub>n<sub>i</sub></sub></sup>, supp l<sup>(i)</sup> ⊂ [1,J<sub>n<sub>i</sub></sub>] and 8·2<sup>−m<sub>n<sub>i</sub></sub></sup> ≤ 2<sup>−i</sup>|μ|, and put γ<sub>i</sub> = 2<sup>−2m<sub>n<sub>i</sub></sub></sup> > 0. These numbers do not depend on N. Let 𝒢<sub>N</sub> be the set of all v ∈ 𝒢′<sub>N</sub> with

```math
|l^{(i)}\cdot\omega(v)|>\gamma_i\qquad\text{for all }i\text{ with }\,\mathrm{supp}\,l^{(i)}\subset\{1,\dots,N\}.\qquad(5.7)
```

By Theorem 2(d) ℙ(𝒱<sub>N</sub>∖𝒢<sub>N</sub>) ≤ C|μ|<sup>1/100</sup>+|μ| ≤ C|μ|<sup>1/100</sup>.

*The torus.* Let v ∈ 𝒢<sub>N</sub>, ω<sup>(N)</sup> = ω(v), and let A<sub>j</sub> be as in Theorem 2. By (5.3) the torus 𝐊 has in the variables q the components I<sub>j</sub><sup>1/2</sup> z̄<sub>j</sub>. Let $`g_j=\overline{A_j}`$ (for real θ) and

```math
𝐪'_j(\theta)=I_j^{1/2}e^{-\mathrm i\theta_j}(1+g_j(\theta)),\qquad𝐪=\Xi(𝐪')\quad\text{(the }q\text{-components of }\Xi\text{ at }(𝐪',\overline{𝐪'})).\qquad(5.8)
```

For functions $`f(\theta)=\sum_lf_le^{\mathrm il\cdot\theta}`$ let

```math
|f|_{𝔴}=\sum_l𝔴(l)|f_l|,\quad𝔴(l)=e^{|l|/2}\max_{j\in\mathrm{supp}\,l}j,\ 𝔴(0)=1;\qquad|f|_{[j]}=\sum_{l:\,\mathrm{supp}\,l\not\subset\{1,\dots,j-1\}}|f_l| .
```

𝔴 is submultiplicative, so |fh|<sub>𝔴</sub> ≤ |f|<sub>𝔴</sub>|h|<sub>𝔴</sub>.

**Proposition 5.2.** *For |μ| small and v ∈ 𝒢<sub>N</sub> the following holds, with C independent of N.*

*(a) For every θ ∈ 𝕋<sup>N</sup> the function t ↦ 𝐪(θ+tω<sup>(N)</sup>) is a solution of $`\mathrm i\dot q_j=\partial_{\bar q_j}H^{(N)}`$, j ≤ N. |ω<sub>j</sub><sup>(N)</sup>−λ<sub>j</sub><sup>(N)</sup>| ≤ C|μ|<sup>1/7</sup>/j for all j ≤ N, and (5.7) holds.*

*(b) |𝐪′<sub>j</sub>|<sub>𝔴</sub> ≤ 2j<sup>2−M/2</sup>, |𝐪<sub>j</sub>−𝐪<sub>j</sub>′|<sub>𝔴</sub> ≤ C|μ|j<sup>−5/2</sup> and |𝐪<sub>j</sub>|<sub>𝔴</sub> ≤ Cj<sup>−5/2</sup> for all j ≤ N.*

*(c) Let 𝐪<sub>j,l</sub> be the Fourier coefficients of 𝐪<sub>j</sub>. For all j ≤ N*

```math
\bigl|𝐪_{j,-𝐞_j}-I_j^{1/2}\bigr|+\sum_{\substack{l\ne-𝐞_j\\\mathrm{supp}\,l\not\subset\{1,\dots,j-1\}}}|𝐪_{j,l}|\le C|\mu|^{1/15}I_j^{1/2}.
```

*(d) $`-\frac1{2\pi}\int_0^{2\pi}\mathrm{Im}\sum_{k\le N}\overline{𝐪_k}\,\partial_{\theta_j}𝐪_k\,d\theta_j=I_j`$ for all j ≤ N and all values of the other angles.*

*Proof.* *Bounds for g<sub>j</sub>.* From |A|<sup>∘</sup> ≤ 2<sup>−m<sub>0</sub>/300</sup>, ∑<sub>l</sub> x<sub>l</sub> ≤ (∑<sub>l</sub> x<sub>l</sub><sup>s</sup>)<sup>1/s</sup> and (5.6) (in the form 2<sup>−m<sub>0</sub></sup> ≤ C|μ|<sup>22s</sup>) we get for every k ≤ N

```math
\sum_l\ \max_{j\in\mathrm{supp}\,l\cup\{k\}}\Bigl(\frac{I_k}{I_j}\Bigr)^{1/2}|g_{k,l}|\,e^{|l|/2}\le2^{-m_0/(300s)}\le C|\mu|^{22/300}\le C|\mu|^{1/15}.\qquad(5.9)
```

If l ≠ 0 and j = max supp l, then j ≤ 2k max(1,(I<sub>k</sub>/I<sub>j</sub>)<sup>1/2</sup>), because for j > k (I<sub>k</sub>/I<sub>j</sub>)<sup>1/2</sup> ≥ 2<sup>−1/2</sup>(j/k)<sup>M/2</sup> ≥ j/(2k). Hence (5.9) implies

```math
|g_k|_{𝔴}\le Ck|\mu|^{1/15}\qquad(k\le N).\qquad(5.10)
```

(b) Since $`|e^{-\mathrm i\theta_j}|_{𝔴}=e^{1/2}j`$, $`|𝐪'_j|_{𝔴}\le j^{-M/2}e^{1/2}j(1+Cj|\mu|^{1/15})\le2j^{2-M/2}`$ for |μ| small. In particular |𝐪<sub>j</sub>′|<sub>𝔴</sub> ≤ 2j<sup>−3/2</sup>, and 2 ≤ R. So (3.4) gives

```math
|𝐪_j-𝐪'_j|_{𝔴}=|\xi_j(𝐪',\overline{𝐪'})|_{𝔴}\le\sum_\gamma\|\xi_{j,\gamma}\|_{(0)}\,2^{|\gamma|}\Pi(\gamma)^{-3/2}\le C|\mu|j^{-5/2},
```

and 2−M/2 ≤ −5/2.

(a) By Theorem 2(a) 𝐪′(θ+tω<sup>(N)</sup>) is a solution of the equations of H<sup>(N)</sup>∘Ξ, and Ξ is symplectic. By Theorem 2(c) |ω<sub>j</sub><sup>(N)</sup>−λ<sub>j</sub>| ≤ 2<sup>−8m<sub>0</sub></sup>/j ≤ C|μ|<sup>8/50</sup>/j.

(c) Let j be fixed, and note that 𝐪′<sub>k,l</sub> = I<sub>k</sub><sup>1/2</sup>(δ<sub>l,−𝐞<sub>k</sub></sub>+g<sub>k,l+𝐞<sub>k</sub></sub>) and I<sub>i</sub> ≤ 2I<sub>j</sub> for i ≥ j. By (5.9) ∑<sub>l</sub> |g<sub>k,l</sub>| ≤ C|μ|<sup>1/15</sup> for all k. For k = j this shows that the left hand side of (c), with 𝐪′ in place of 𝐪, is at most C|μ|<sup>1/15</sup> I<sub>j</sub><sup>1/2</sup>. Moreover |𝐪′<sub>k</sub>|<sub>[j]</sub> ≤ 2 min{I<sub>k</sub><sup>1/2</sup>,I<sub>j</sub><sup>1/2</sup>} for all k: if k ≥ j, then |𝐪′<sub>k</sub>|<sub>[j]</sub> ≤ (1+C|μ|<sup>1/15</sup>)I<sub>k</sub><sup>1/2</sup> and I<sub>k</sub> ≤ 2I<sub>j</sub>. If k < j, then −𝐞<sub>k</sub> does not occur in the sum |𝐪′<sub>k</sub>|<sub>[j]</sub>, and for every l in this sum supp(l+𝐞<sub>k</sub>) contains an i ≥ j; so the factors (I<sub>k</sub>/I<sub>i</sub>)<sup>1/2</sup> ≥ (I<sub>k</sub>/(2I<sub>j</sub>))<sup>1/2</sup> and 1 in (5.9) give |𝐪′<sub>k</sub>|<sub>[j]</sub> ≤ C|μ|<sup>1/15</sup> min{I<sub>j</sub><sup>1/2</sup>,I<sub>k</sub><sup>1/2</sup>}. So it suffices to show

```math
|\xi_j(𝐪',\overline{𝐪'})|_{[j]}\le C|\mu|I_j^{1/2}.\qquad(5.11)
```

With |f|<sub>1</sub> = ∑<sub>l</sub> |f<sub>l</sub>| we have |fh|<sub>[j]</sub> ≤ |f|<sub>[j]</sub>|h|<sub>1</sub>+|f|<sub>1</sub>|h|<sub>[j]</sub> and |𝐪′<sub>k</sub>|<sub>1</sub> ≤ 2I<sub>k</sub><sup>1/2</sup> ≤ 2k<sup>−M/2</sup>. Therefore

```math
|𝐪'^\gamma|_{[j]}\le|\gamma|2^{|\gamma|}\max_{i\in\mathrm{supp}\,\gamma}\min\{1,(I_j/I_i)^{1/2}\}\prod_kI_k^{d_k(\gamma)/2}.
```

Let n<sub>1</sub>(γ) be the largest element of supp γ. If n<sub>1</sub>(γ) ≥ j, then $`\prod_kI_k^{d_k/2}\le\Pi(\gamma)^{-M/2}\le\Pi(\gamma)^{-3/2}j^{-(M-3)/2}`$. If n<sub>1</sub>(γ) < j, then we use (I<sub>j</sub>/I<sub>i</sub>)<sup>1/2</sup>, omit the factor I<sub>i</sub><sup>1/2</sup> from the product, and get for the maximum times the product the bound $`I_j^{1/2}\,i^{3/2}\,\Pi(\gamma)^{-3/2}\le I_j^{1/2}j^{3/2}\Pi(\gamma)^{-3/2}`$. As j<sup>−(M−3)/2</sup> ≤ 2I<sub>j</sub><sup>1/2</sup> j<sup>3/2</sup>, in both cases |𝐪′<sup>γ</sup>|<sub>[j]</sub> ≤ 2·4<sup>|γ|</sup> I<sub>j</sub><sup>1/2</sup> j<sup>3/2</sup> Π(γ)<sup>−3/2</sup>. Multiplying by ‖ξ<sub>j,γ</sub>‖<sub>(0)</sub>, summing over γ and using (3.4) (note 4 ≤ R) we get (5.11).

(d) Let ϖ = −Im ∑<sub>k</sub> q̄<sub>k</sub> dq<sub>k</sub> on ℂ<sup>N</sup>. Then $`d\varpi=-\mathrm i\sum_kdq_k\wedge d\bar q_k`$, and by (5.3) ϖ is the form α of Section 4.5. Since Ξ preserves dϖ, the form Ξ<sup>\*</sup> ϖ − ϖ is closed, hence exact, on the real points of the polydisc {|q<sub>j</sub>| ≤ Rj<sup>−3/2</sup>}, which form a contractible set. So for the closed curve γ<sub>j</sub> in 𝕋<sup>N</sup>, on which θ<sub>j</sub> runs from 0 to 2π and the other angles are constant, Theorem 2(e) gives

```math
\int_{\gamma_j}𝐪^*\varpi=\int_{\gamma_j}𝐪'^*\varpi=\int_{\gamma_j}𝐊^*\alpha=\int_{\gamma_j}\sum_kI_kd\theta_k=2\pi I_j.\qquad∎
```

## 6. Proof of Theorem 1

### 6.1 The set of good potentials and the limit N → ∞

(v<sub>1</sub>,…,v<sub>N</sub>) is uniformly distributed in 𝒱<sub>N</sub>. Let 𝒢 be the set of all v = (v<sub>i</sub>)<sub>i≥1</sub> ∈ 𝒱 with (v<sub>1</sub>,…,v<sub>N</sub>) ∈ 𝒢<sub>N</sub> for infinitely many N. It is a Borel set, and ℙ(𝒢) ≥ lim sup<sub>N→∞</sub> ℙ(𝒢<sub>N</sub>) ≥ 1−C|μ|<sup>1/100</sup>.

Let v ∈ 𝒢 be fixed, V = V<sub>v</sub>, λ<sub>j</sub> = λ<sub>j</sub>(V), ψ<sub>j</sub> = ψ<sub>j</sub>(V) with ψ<sub>j</sub>′(0) > 0, i.e. ⟨φ<sub>j</sub>,ψ<sub>j</sub>⟩ > 0, L = −∂<sub>x</sub><sup>2</sup>+V with the domain H<sup>2</sup>(0,π)∩H<sub>0</sub><sup>1</sup>(0,π); L is positive, and L<sup>1/2</sup> has the domain H<sup>1</sup><sub>0</sub>(0,π). For infinitely many N we have the maps 𝐪<sup>(N)</sup> and the frequencies ω<sup>(N)</sup> of Proposition 5.2; we extend them to 𝕋<sup>ℕ</sup> by 𝐪<sup>(N)</sup>(θ) = 𝐪<sup>(N)</sup>(θ<sub>1</sub>,…,θ<sub>N</sub>), 𝐪<sub>j</sub><sup>(N)</sup> = 0 and ω<sub>j</sub><sup>(N)</sup> = 0 for j > N. Since V<sup>(N)</sup> → V uniformly on [0,π] and the eigenvalues are simple, λ<sub>j</sub><sup>(N)</sup> → λ<sub>j</sub>, and ψ<sub>j</sub><sup>(N)</sup> → ψ<sub>j</sub> uniformly on [0,π], for every j. By Lemma 2.1(b) (and its proof, which holds for V as well)

```math
\|\psi_j^{(N)}\|_\infty\le C,\qquad\|\psi_j\|_\infty\le C\qquad(j,N\ge1).\qquad(6.1)
```

*Convergence.* Let 𝔴 be the weight of Section 5.2, now for finitely supported l ∈ ℤ<sup>ℕ</sup>. For given X there are only finitely many l with 𝔴(l) ≤ X, because then |l| ≤ 2 log X and supp l ⊂ [1,X] (if l ≠ 0). By Proposition 5.2(b) ∑<sub>l</sub> 𝔴(l)|𝐪<sup>(N)</sup><sub>j,l</sub>| ≤ Cj<sup>−5/2</sup>. By a diagonal argument we may pass to a subsequence of the N such that 𝐪<sub>j,l</sub><sup>(N)</sup> → 𝐪<sub>j,l</sub> and ω<sub>j</sub><sup>(N)</sup> → ω<sub>j</sub> for all j and l. Then ∑<sub>l</sub> 𝔴(l)|𝐪<sub>j,l</sub>| ≤ Cj<sup>−5/2</sup>, and

```math
\sum_l(1+|l|)\,|𝐪_{j,l}^{(N)}-𝐪_{j,l}|\longrightarrow0\qquad(j\ge1).\qquad(6.2)
```

Indeed 1+|l| ≤ 2e<sup>|l|/4</sup> ≤ 2𝔴(l)<sup>1/2</sup>, so the part of the sum with 𝔴(l) > X is at most CX<sup>−1/2</sup> for all N, and the other part has finitely many terms. Put $`𝐪_j(\theta)=\sum_l𝐪_{j,l}e^{\mathrm il\cdot\theta}`$. This is a continuous function on 𝕋<sup>ℕ</sup> with the product topology, 𝐪<sub>j</sub><sup>(N)</sup> → 𝐪<sub>j</sub> uniformly on 𝕋<sup>ℕ</sup>, and by Proposition 5.2

```math
|𝐪_j(\theta)|\le Cj^{-5/2},\qquad\bigl|𝐪_{j,-𝐞_j}-I_j^{1/2}\bigr|+\sum_{\substack{l\ne-𝐞_j\\\mathrm{supp}\,l\not\subset\{1,\dots,j-1\}}}|𝐪_{j,l}|\le C|\mu|^{1/15}I_j^{1/2}.\qquad(6.3)
```

We define

```math
𝒴(\theta)=\sum_{j\ge1}\Bigl(\frac2{\lambda_j}\Bigr)^{1/2}\mathrm{Re}\,𝐪_j(\theta)\,\psi_j,\qquad𝒵(\theta)=\sum_{j\ge1}(2\lambda_j)^{1/2}\,\mathrm{Im}\,𝐪_j(\theta)\,\psi_j,\qquad𝒦=(𝒴,𝒵),
```

and 𝒴<sup>(N)</sup>, 𝒵<sup>(N)</sup> in the same way with λ<sub>j</sub><sup>(N)</sup>, 𝐪<sub>j</sub><sup>(N)</sup>, ψ<sub>j</sub><sup>(N)</sup>, j ≤ N. By (6.3) the coefficients of L𝒴 and of L<sup>1/2</sup> 𝒵 are bounded by Cj<sup>2−1/2−5/2</sup> = Cj<sup>−1</sup> and Cj<sup>1+1/2−5/2</sup> = Cj<sup>−1</sup>, uniformly in θ. So 𝒦 is a continuous map from 𝕋<sup>ℕ</sup> into (H<sup>2</sup>∩H<sub>0</sub><sup>1</sup>)×H<sub>0</sub><sup>1</sup>. By (6.1), (6.3) and Proposition 5.2(b) 𝒴<sup>(N)</sup>(θ)(x) → 𝒴(θ)(x) uniformly on 𝕋<sup>ℕ</sup>×[0,π].

### 6.2 The solutions

Let f = G′. The equations $`\mathrm i\dot q_j=\lambda_jq_j+\mu(2\lambda_j)^{-1/2}\langle\psi_j,f(y)\rangle`$ of (5.2) are equivalent to

```math
\dot{𝗒}_j=𝗓_j,\qquad\dot{𝗓}_j=-\lambda_j^2𝗒_j-\mu\langle\psi_j,f(y)\rangle,\qquad𝗒_j=\Bigl(\frac2{\lambda_j}\Bigr)^{1/2}\mathrm{Re}\,q_j,\quad𝗓_j=(2\lambda_j)^{1/2}\,\mathrm{Im}\,q_j,\quad y=\sum_j𝗒_j\psi_j\qquad(6.4)
```

(with the upper index (N)); 𝗒<sub>j</sub>, 𝗓<sub>j</sub> are the coefficients of y and y<sub>t</sub>. By Proposition 5.2(a), for θ ∈ 𝕋<sup>ℕ</sup> and t ∈ ℝ, the functions 𝗒<sub>j</sub><sup>(N)</sup>(θ+tω<sup>(N)</sup>), 𝗓<sub>j</sub><sup>(N)</sup>(θ+tω<sup>(N)</sup>) solve (6.4). We write these equations in integrated form and let N → ∞. The functions of θ which occur converge uniformly to continuous functions on 𝕋<sup>ℕ</sup> (for ⟨ψ<sub>j</sub><sup>(N)</sup>,f(𝒴<sup>(N)</sup>)⟩ we use the uniform convergence of 𝒴<sup>(N)</sup>), and θ+t′ω<sup>(N)</sup> → θ+t′ω in 𝕋<sup>ℕ</sup>. So, with y(t) = 𝒴(θ+tω) and z(t) = 𝒵(θ+tω),

```math
y(t)-y(0)=\int_0^tz(t')\,dt',\qquad z(t)-z(0)=-\int_0^t\bigl[Ly+\mu f(y)\bigr](t')\,dt',
```

first for each coefficient, and then, since z is continuous with values in H<sub>0</sub><sup>1</sup> and Ly+μf(y) is continuous with values in L<sup>2</sup>, as identities in H<sub>0</sub><sup>1</sup> and L<sup>2</sup>. Hence y ∈ C(ℝ; H<sup>2</sup>∩H<sub>0</sub><sup>1</sup>)∩C<sup>1</sup>(ℝ; H<sub>0</sub><sup>1</sup>)∩C<sup>2</sup>(ℝ; L<sup>2</sup>) is a solution of (1.2) with y<sub>t</sub>(t) = 𝒵(θ+tω). This is (i).

(ii) follows from Proposition 5.2(a): |ω<sub>j</sub>−λ<sub>j</sub>| ≤ C|μ|<sup>1/7</sup>/j, and |l<sup>(i)</sup>·ω| ≥ γ<sub>i</sub> > 0 for all i by (5.7).

### 6.3 Actions, amplitudes, injectivity

(iii) By (6.2) 𝐪<sub>k</sub> has a continuous partial derivative ∂<sub>θ<sub>j</sub></sub> 𝐪<sub>k</sub>, ∂<sub>θ<sub>j</sub></sub> 𝐪<sub>k</sub><sup>(N)</sup> → ∂<sub>θ<sub>j</sub></sub> 𝐪<sub>k</sub> uniformly, and |∂<sub>θ<sub>j</sub></sub> 𝐪<sub>k</sub><sup>(N)</sup>|, |∂<sub>θ<sub>j</sub></sub> 𝐪<sub>k</sub>| ≤ Ck<sup>−5/2</sup>. So 𝒦 is continuously differentiable with respect to θ<sub>j</sub> as a map into H<sub>0</sub><sup>1</sup>×L<sup>2</sup>, and

```math
\langle𝒵,\partial_{\theta_j}𝒴\rangle=\sum_k2\,\mathrm{Im}\,𝐪_k\,\partial_{\theta_j}\mathrm{Re}\,𝐪_k=-\sum_k\mathrm{Im}(\overline{𝐪_k}\,\partial_{\theta_j}𝐪_k)+\partial_{\theta_j}\sum_k\mathrm{Re}\,𝐪_k\,\mathrm{Im}\,𝐪_k .
```

The integral of the last term over θ<sub>j</sub> ∈ [0,2π] vanishes. The first sum is the uniform limit of the corresponding sums for 𝐪<sup>(N)</sup>, since the k-th term is bounded by Ck<sup>−5</sup> for all N. Proposition 5.2(d) gives (iii).

(iv) We have $`\langle\psi_j,𝒴\rangle=(2\lambda_j)^{-1/2}(𝐪_j+\overline{𝐪_j})`$. Its Fourier coefficient at −𝐞<sub>j</sub> is $`(2\lambda_j)^{-1/2}(𝐪_{j,-𝐞_j}+\overline{𝐪_{j,𝐞_j}})`$, and the first assertion follows from (6.3). By (5.8), (5.10) and Proposition 5.2(b) $`|𝐪_j^{(N)}-I_j^{1/2}e^{-\mathrm i\theta_j}|\le C|\mu|^{1/15}j^{1-M/2}+C|\mu|j^{-5/2}\le C|\mu|^{1/15}j^{-5/2}`$. With (6.1) the second assertion follows. (v) follows from (6.3), since sup<sub>θ</sub> |⟨ψ<sub>j</sub>,𝒴(θ)⟩| is not smaller than the modulus of a Fourier coefficient.

*Injectivity.* Let 𝒦(θ) = 𝒦(θ′). The solutions 𝒴(θ+tω) and 𝒴(θ′+tω) of (1.2) have the same initial values (y,y<sub>t</sub>) and are bounded functions of (t,x); by the energy estimate for the difference (Gronwall's lemma in H<sub>0</sub><sup>1</sup>×L<sup>2</sup>) they coincide. As ω is rationally independent, {tω: t ∈ ℝ} is dense in 𝕋<sup>ℕ</sup> (Kronecker), so 𝒦(·+θ) = 𝒦(·+θ′) on 𝕋<sup>ℕ</sup> by continuity. 𝐪<sub>j</sub> is determined by 𝒦. Comparing the Fourier coefficients of 𝐪<sub>j</sub> at l = −𝐞<sub>j</sub>, which do not vanish by (6.3), we get $`e^{-\mathrm i\theta_j}=e^{-\mathrm i\theta_j'}`$ for all j, i.e. θ = θ′. As 𝕋<sup>ℕ</sup> is compact, 𝒦 is a homeomorphism onto its image.

### 6.4 The normal form coordinates in the limit

In this subsection v ∈ 𝒱 is an arbitrary fixed point, and Ξ<sup>(N)</sup> = id+ξ<sup>(N)</sup> is the map of Proposition 3.1 for the N-th system (5.2) at (v<sub>1</sub>,…,v<sub>N</sub>), ξ<sub>j</sub><sup>(N)</sup> = ∑<sub>γ</sub> ξ<sup>(N)</sup><sub>j,γ</sub> q<sup>γ</sup>; coefficients with supp γ ⊄ {1,…,N} or j > N are defined to be 0. Ξ<sup>(N)</sup> does not depend on the actions I<sub>j</sub>.

**Lemma 6.1.** *For all j and γ the limit ξ<sub>j,γ</sub> = lim<sub>N→∞</sub> ξ<sub>j,γ</sub><sup>(N)</sup> exists. Let ξ<sub>j</sub> = ∑<sub>γ</sub> ξ<sub>j,γ</sub> q<sup>γ</sup> and 𝔅<sub>r</sub> = {q ∈ ℂ<sup>ℕ</sup>: |q<sub>j</sub>| ≤ rj<sup>−3/2</sup>}. Then Ξ = id+ξ is defined on 𝔅<sub>4</sub>, |ξ<sub>j</sub>| ≤ C|μ|j<sup>−5/2</sup> there, and for |μ| small Ξ is injective on 𝔅<sub>4</sub>.*

*Proof.* First, P<sub>γ</sub><sup>(N)</sup> and λ<sub>j</sub><sup>(N)</sup> converge for N → ∞, because ψ<sub>j</sub><sup>(N)</sup> → ψ<sub>j</sub> uniformly. We show by induction on |γ| that the solutions P<sub>γ</sub><sup>(N)</sup>(t) of (3.6) converge uniformly for t ∈ [0,1]. By (3.6) it suffices that {P,F}<sub>γ</sub> converges uniformly. It is a sum over l and over the pairs (γ′,γ″) which produce γ by removing q<sub>l</sub> q̄<sub>l</sub>; for given l there are finitely many pairs, of degrees < |γ|, and their contributions converge by the induction hypothesis. By the estimate of Section 3.2 with i = 0, in which a factor l<sup>3−4</sup> = l<sup>−1</sup> was not used, the terms with l > J contribute at most C(γ)J<sup>−1</sup>, uniformly in N and t. This proves the claim.

The coefficients of the solution x(τ) = id+η(τ) of the integral equation in Section 3.3 are determined degree by degree: X<sub>k</sub>(s) contains only monomials of degree ≥ 3, so the part of degree r of X<sub>k</sub>(s)∘(id+η(s)) depends only on the parts of degree ≤ r−2 of the η<sub>j</sub>(s). A given coefficient of it is a sum over the monomials of X<sub>k</sub>(s) and over the choices, for each of its factors q<sub>j</sub> (or q̄<sub>j</sub>), of q<sub>j</sub> or of a monomial of η<sub>j</sub>. For fixed J those terms in which only modes j ≤ J occur in the factors which are replaced by a monomial of η<sub>j</sub> are finitely many and converge by induction. The other terms contribute at most C(γ)J<sup>−1</sup>, uniformly in N and s, because |η<sub>j</sub>(s)|<sub>R</sub> ≤ 2εr<sub>0</sub>j<sup>−5/2</sup> ≤ J<sup>−1</sup> 2εr<sub>0</sub>j<sup>−3/2</sup> for j > J. So the coefficients converge.

By (3.4) and Fatou's lemma ∑<sub>γ</sub> |ξ<sub>j,γ</sub>|R<sup>|γ|</sup> Π(γ)<sup>−3/2</sup> ≤ C|μ|j<sup>−5/2</sup>. As R ≥ 8, this gives the bound for ξ<sub>j</sub> and also $`\sup_jj^{3/2}|\xi_j(q)-\xi_j(q')|\le C|\mu|\sup_jj^{3/2}|q_j-q_j'|`$ on 𝔅<sub>4</sub>. For C|μ| < 1 the map Ξ is injective. ∎

Now let v ∈ 𝒢. By (5.9), (5.10) we may assume, after passing to a further subsequence, that also the functions 𝐪′<sup>(N)</sup><sub>j</sub> converge, uniformly on 𝕋<sup>ℕ</sup>, to functions $`𝐪'_j=I_j^{1/2}e^{-\mathrm i\theta_j}(1+g_j(\theta))`$ with |g<sub>j</sub>| ≤ C|μ|<sup>1/15</sup>; in particular ||𝐪<sub>j</sub>′(θ)|<sup>2</sup>/I<sub>j</sub>−1| ≤ C|μ|<sup>1/15</sup> for all j and θ. We have |𝐪′<sup>(N)</sup><sub>i</sub>| ≤ 2i<sup>−M/2</sup>. Hence the terms with |γ| > J or n<sub>1</sub>(γ) > J contribute to $`\xi^{(N)}_j(𝐪'^{(N)},\overline{𝐪'^{(N)}})`$ at most C(2<sup>−J</sup>+J<sup>−(M−3)/2</sup>), for all N. The number of the other terms is finite. So we may pass to the limit in 𝐪<sup>(N)</sup> = Ξ<sup>(N)</sup>(𝐪′<sup>(N)</sup>) and obtain 𝐪 = Ξ(𝐪′). This is (vi). Theorem 1 is proved. ∎

## 7. Proofs of the corollaries

**Lemma 7.1.** *Let |μ| be small, let (I<sub>j</sub>) satisfy (1.4), let v belong to the set 𝒢 of Section 6.1, and let 𝒦 and ω be the map and the frequencies which were constructed in Section 6; they have the properties (i)–(v) of Theorem 1 and satisfy (6.3).*

*(a) Let $`\check{𝒦}`$ be a homeomorphism of 𝕋<sup>ℕ</sup> onto the torus 𝒦(𝕋<sup>ℕ</sup>) and ω̌ ∈ ℝ<sup>ℕ</sup>, such that $`t\mapsto\check{𝒦}(\theta+t\check\omega)`$ is a solution (y,y<sub>t</sub>) of (1.2) for every θ. Let $`\check{𝐪}_{j,l}`$ be the Fourier coefficients of the coordinates (1.3) of $`\check{𝒦}`$, and assume that for every j*

```math
|\check{𝐪}_{j,-𝐞_j}|>|\check{𝐪}_{j,l}|\qquad\text{for all }l\ne-𝐞_j\text{ with }\,\mathrm{supp}\,l\not\subset\{1,\dots,j-1\}.\qquad(7.1)
```

*Then ω̌ = ω, and $`\check{𝒦}(\theta)=𝒦(\theta+\theta^0)`$ for all θ, with some θ<sup>0</sup> ∈ 𝕋<sup>ℕ</sup>.*

*(b) Let (Ǐ<sub>j</sub>) be a second sequence with (1.4), and let v belong also to the set 𝒢 of (Ǐ<sub>j</sub>). If the tori of the two sequences have a common point, then they are equal, and Ǐ<sub>j</sub> = I<sub>j</sub> for all j.*

*Proof.* (a) By (6.3) the coordinates of 𝒦 have the property (7.1), if |μ| is small. The map $`𝗐=𝒦^{-1}\circ\check{𝒦}`$ is a homeomorphism of 𝕋<sup>ℕ</sup>, and 𝗐(θ+tω̌) = 𝗐(θ)+tω, because bounded solutions of (1.2) are determined by their initial values. As {tω: t ∈ ℝ} is dense in 𝕋<sup>ℕ</sup> (Section 6.3), {tω̌: t ∈ ℝ} is dense, too. So 𝖺(θ) = 𝗐(θ)−𝗐(0), which is additive on {tω̌}, is a continuous automorphism of the group 𝕋<sup>ℕ</sup>. For finitely supported l ∈ ℤ<sup>ℕ</sup> the function $`e^{\mathrm il\cdot𝖺(\theta)}`$ is a character of 𝕋<sup>ℕ</sup>; hence l·𝖺(θ) = l<sup>\*</sup> · θ with an automorphism l ↦ l<sup>\*</sup> of the group of the finitely supported vectors. The coordinates (1.3) are functions of the point of the torus, so $`\check{𝐪}_j=𝐪_j\circ𝗐`$, i.e.

```math
\check{𝐪}_{j,l^*}=e^{\mathrm il\cdot𝗐(0)}\,𝐪_{j,l}\qquad\text{for all }j\text{ and }l.
```

We show 𝐞<sub>j</sub><sup>\*</sup> = 𝐞<sub>j</sub> by induction on j. Let this be true for all indices smaller than j. Then l ↦ l<sup>\*</sup> is the identity on the set of the l with supp l ⊂ {1,…,j−1}, so it maps the complement of this set onto itself. By (7.1) −𝐞<sub>j</sub> is the only point of the complement at which |𝐪<sub>j,l</sub>| is maximal, and the only one at which $`|\check{𝐪}_{j,l}|`$ is maximal. Hence (−𝐞<sub>j</sub>)<sup>\*</sup> = −𝐞<sub>j</sub>. So 𝖺 = id and $`\check{𝒦}(\theta)=𝒦(\theta+𝗐(0))`$; moreover tω̌ = tω in 𝕋<sup>ℕ</sup> for all t, so ω̌ = ω.

(b) The tori are equal, because bounded solutions are determined by their initial values and each torus is the closure of each of its orbits (Section 6.3). By (6.3) for (Ǐ<sub>j</sub>) the map $`\check{𝒦}`$ which belongs to (Ǐ<sub>j</sub>) satisfies the assumptions of (a). So $`\check{𝒦}(\theta)=𝒦(\theta+\theta^0)`$, and (iii) gives Ǐ<sub>j</sub> = I<sub>j</sub>. ∎

*Scaling.* Let 0 < A ≤ 1. If w is a solution of (1.2) with μ = A and with G̃(y) = ∑<sub>p</sub> A<sup>p−2</sup> g<sub>p</sub> y<sup>2p</sup> in place of G, then y = A<sup>1/2</sup> w is a solution of (1.2) with μ = 1, because A<sup>−1/2</sup> G′(A<sup>1/2</sup> w) = A G̃′(w). The coefficients of G̃ are bounded by 1. So Theorem 1 for G̃ and μ = A gives tori of (1.2) with μ = 1 and the actions AI<sub>j</sub>.

Lemma 7.1(b) holds also for two tori of (1.2) with μ = 1 which come from different small amplitudes A, A′ and sequences (I<sub>j</sub>), (I′<sub>j</sub>), where v belongs to both sets 𝒢: if they have a common point, they are equal, and AI<sub>j</sub> = A′I′<sub>j</sub> for all j. The proof is the same, because the coordinates (1.3) are linear and (7.1) does not change if $`\check{𝐪}`$ is multiplied by a positive number.

*Corollary 1.* Apply this with A = A<sub>i</sub> for A<sub>i</sub> ≤ μ<sub>0</sub>. The probability of the exceptional set is at most CA<sub>i</sub><sup>1/100</sup> = Ci<sup>−2</sup>. By the Borel–Cantelli lemma almost every v belongs to only finitely many exceptional sets. By (6.3) the norm of 𝒦(θ) in H<sup>2</sup>×H<sup>1</sup> is bounded by C for the tori of Theorem 1; so it is at most CA<sub>i</sub><sup>1/2</sup> on the i-th torus.

*Corollary 2.* *Measurability.* All constants in the proof of Theorem 1 are uniform for the sequences I<sup>𝔞</sup>, 𝔞 ∈ [½,1]<sup>ℕ</sup>. The normal form, m<sub>0</sub>, the boxes and the numbers n<sub>i</sub>, γ<sub>i</sub> do not depend on 𝔞. The coefficients of H<sub>0</sub> in Section 5.1 are continuous functions of (v<sub>1</sub>,…,v<sub>N</sub>,𝔞<sub>1</sub>,…,𝔞<sub>N</sub>) with continuous derivatives with respect to v, and all objects of Section 4 (the coefficients of the Hamiltonians on the boxes, the bad classes, the majorants, the sets G<sub>n</sub>, the frequencies) are obtained from them by countably many operations which preserve measurability. In detail: for fixed N there are at the level n only finitely many boxes and only finitely many n-admissible vectors l with |l<sub>low</sub>| ≤ K<sub>n</sub> (classes with |c<sub>low</sub>| > K<sub>n</sub> are always bad), so there are finitely many patterns of decisions at the levels 0, …, n (which classes are bad for which box, which boxes belong to G<sub>n</sub>); by induction on n, each is given by inequalities for functions which are Borel in 𝔞. On each box and on the set of one pattern all coefficients are C<sup>1</sup> in v and, with their derivatives with respect to v, Borel in 𝔞, hence jointly Borel; and a supremum over a box is a supremum over its rational points. Hence 𝒢<sub>N</sub>, considered as a subset of the space of all (v,𝔞), is a Borel set, and so is the set 𝒮(μ) of all (v,𝔞) for which v belongs to the set 𝒢 of Section 6.1 for I = I<sup>𝔞</sup> (an upper limit of such sets). By Theorem 1 and Fubini's theorem the complement of 𝒮(μ) has probability at most C|μ|<sup>1/100</sup>. Chebyshev's inequality gives (a).

(b) Let 𝒮<sub>i</sub> be the set 𝒮(A<sub>i</sub>) for G̃ with A = A<sub>i</sub>. By the Borel–Cantelli lemma in the product space almost every (v,𝔞) belongs to 𝒮<sub>i</sub> for all large i. By Fubini's theorem, for almost every v there are arbitrarily large i such that S<sub>i</sub> = {𝔞: (v,𝔞) ∈ 𝒮<sub>i</sub>} has positive measure. Fix such v and i. For 𝔞 ∈ S<sub>i</sub> let 𝒯<sub>𝔞</sub> be the torus with the actions A<sub>i</sub> I<sub>j</sub><sup>𝔞</sup>.

By Lemma 7.1(b), applied to G̃ and μ = A<sub>i</sub> with i large, these tori are pairwise disjoint. S<sub>i</sub> is uncountable, since it has positive measure. All the tori lie in the ball of radius CA<sub>i</sub><sup>1/2</sup> of H<sup>2</sup>×H<sup>1</sup>. ∎

*Corollary 3.* We go through the proof of Theorem 1. The parameters are ṽ<sub>i</sub> = V<sub>i</sub>/(2i), uniformly distributed in [−κ̃<sub>i</sub>,κ̃<sub>i</sub>], κ̃<sub>i</sub> = τ/(2i); this is (2.1) with K = 0 and c<sub>0</sub> = τ. (The assumption K > 1 was used only for the convergence of ∑<sub>i</sub> κ<sub>i</sub> in (1.1), and 1/c′ ≤ 1000(K+1) holds for K = 0.) We have U<sub>aj</sub> = δ<sub>aj</sub>, $`|\lambda_j-j|\le\tau/j\le\frac1{10j}`$, ∂<sub>ṽ<sub>i</sub></sub> λ<sub>j</sub> = δ<sub>ij</sub> j/λ<sub>j</sub> and |j/λ<sub>j</sub>−1| ≤ τ/(jλ<sub>j</sub>) ≤ 1/16. So the assertions (a) and (c) of Lemma 2.1 hold, and (b) is trivial. In the proof of Lemma 2.2 the functions ψ<sub>j</sub> = φ<sub>j</sub> do not depend on the parameters, and S<sub>1</sub>(k), S<sub>0</sub>(k) are both bounded by ∑|s(k,j<sub>2</sub>,…,j<sub>2p</sub>)| ∏<sub>l≥2</sub> j<sub>l</sub><sup>−2</sup> ≤ Ck<sup>−2</sup>. Sections 3, 4 and 5 do not change. In Section 6 we have λ<sub>j</sub><sup>(N)</sup> = λ<sub>j</sub>, ψ<sub>j</sub><sup>(N)</sup> = φ<sub>j</sub>, L = −∂<sub>x</sub><sup>2</sup>+V\*, and nothing else changes. The same holds for the proofs of Lemma 7.1 (V\* is bounded on L<sup>2</sup>, so bounded solutions are determined by their initial values) and of Corollaries 1 and 2. ∎

## 8. What this does and does not settle

**What is proved.** For the nonlinear wave equation on [0,π] with Dirichlet conditions, a local odd polynomial nonlinearity and a multiplicative random potential with polynomially decaying Fourier coefficients there are invariant tori of full dimension whose actions decay only polynomially. The amplitudes a<sub>j</sub> in the sense of Bourgain's paper of 1996 are of the exact order j<sup>−(M+1)/2</sup>. The same holds with a random Fourier multiplier in place of the potential (Corollary 3), and for potentials of arbitrary size, if −∂<sub>x</sub><sup>2</sup>+V is positive and either all the coefficients of cos kx, k ≥ 1, are random or the potential is symmetric (Theorem 3). For smoother *small* random potentials we obtain only actions which decrease faster; we do not prove that this is necessary. If κ<sub>i</sub> ≥ c<sub>0</sub>e<sup>−Υ(i)</sup> with a concave function Υ, they may be of the order j<sup>−M</sup> e<sup>−2rΥ(j)</sup> with a large r, hence j<sup>−M</sup> e<sup>−2raj</sup> for random real analytic potentials (Theorem 5).

**The questions.** (The sources are given in Section 9.)

* *Bourgain 1996* constructs almost periodic solutions ∑<sub>j</sub> a<sub>j</sub> ψ<sub>j</sub> cos λ<sub>j</sub> t + … of the equation (1.2) "subject to a strong decay assumption |a<sub>j</sub>| → 0 on the initial amplitudes {a<sub>j</sub>}. The argument would need to be considerably refined to reach a more realistic decay" (p. 202); at the end (p. 230) he writes that it "looks worthwhile to try to reorganize it in order to get results for a less restrictive assumption". His potentials are "typical" real analytic periodic potentials (p. 201; "periodic even", p. 215), without a smallness condition; what "typical" means is indicated only by the excision of a set of frequencies of small measure (p. 229). Theorem 1 gives a partial answer in the sense of polynomial decay, *for small random potentials of finite smoothness* with independent, uniformly distributed coefficients, and with a very large exponent M; for potentials of Gevrey classes Theorem 4 gives a decay which is slower than exponential. *For small random real analytic potentials* Theorem 5 gives a partial answer in the sense of exponential decay, a<sub>j</sub> ≈ j<sup>−(M+1)/2</sup> e<sup>−raj</sup>. (On the construction of 1996 Bourgain writes in the abstract of his paper of 2005, see Section 9, that the tori were obtained "by successive small perturbations of finite-dimensional tori, resulting in very strong compactness properties and in fact a nonexplicit decay rate of the action variables". According to the paper of Corsi, Gentile and Procesi which is quoted in Section 9 the solutions decay "at least super-exponentially".) In 1996 Bourgain does not say which decay he considers realistic. In the abstract of 2005 he calls the decay conditions of that paper "explicit and realistic"; there the amplitudes are of the order e<sup>−r|n|<sup>1/2</sup></sup>, for a Schrödinger equation with a random Fourier multiplier. We do not claim that our exponents are realistic. Whether polynomial decay is possible for analytic potentials is not known to us, see item 3 below.
* *Kuksin's Problem 7.1* (2002/2004) asks: "What happens under perturbations to infinite-dimensional tori (3.5) with n = ∞, where the actions I<sub>j</sub> > 0 decays as j<sup>−M</sup> for some M > 0?" The tori (3.5) there are those of a linear Hamiltonian partial differential equation in one space dimension which depends on parameters; the nonlinear string equation with a smooth potential V(x; a), which depends on a parameter a, and Dirichlet conditions is his Example 3.3. For the variant of this example in which the potential has finite smoothness and depends on infinitely many parameters v<sub>i</sub>, and for the same equation with a Fourier multiplier, the answer given here is: for M ≥ 2·10<sup>6</sup>(K+1) the torus with the prescribed actions persists in the sense of Theorem 1, for all v outside a set of small probability. For smaller M the problem is not answered here. Nor is it answered for potentials which are smooth in x, as in his Example 3.3: there we have, under lower bounds for the κ<sub>i</sub>, only actions which decrease faster than every power of j (Theorems 4 and 5).

**The exact quantifiers.** μ, G, V<sub>1</sub>, (κ<sub>i</sub>) and the sequence (I<sub>j</sub>) are given; then for all v outside a set of small probability, which depends on these data, there is at least one torus with the actions I<sub>j</sub>. Corollary 1 is the statement for almost every v and a sequence of amplitudes tending to 0, Corollary 2 the one for most sequences (I<sub>j</sub>).

**Not settled.**

1. *The threshold for M.* The condition M ≥ 2·10<sup>6</sup>(K+1) is far from optimal, and no attempt was made to improve it. The large number has two sources: the small exponent s = 1/1000, and the weights β<sub>n,j</sub> with the large power D, which compensate the number of classes at the transition to the next level. The condition r ≥ 10<sup>6</sup> in Theorem 5 is far from optimal, too.

2. *The coefficients ⟨ψ<sub>j</sub>,y(t)⟩.* See Section 1.3: an estimate ½I<sub>j</sub> ≤ |𝐪<sub>j</sub>|<sup>2</sup> ≤ 2I<sub>j</sub> at all points of the torus is not claimed for large j, and by the computation in item 3 there it is not to be expected for typical v. In Theorems 1, 3 and 4 it holds in the coordinates q′ of (vi); for Theorem 5 only the weaker statement (vi′) is proved. (Bernier and Procesi, arXiv:2610.26044v1, p. 4, call an invariant torus of full dimension *maximal* if such an estimate holds for every mode at all points of the torus. In this sense the tori of Theorem 1 are maximal in the coordinates q′, and presumably not in the coordinates q.)

3. *Actions which decay more slowly than the powers of κ<sub>j</sub>.* In all our theorems the actions I<sub>j</sub> are, for large j, smaller than a large power of the lower bounds which are assumed for the numbers κ<sub>j</sub>: κ<sub>i</sub> ≥ c<sub>0</sub>i<sup>−K</sup> with M ≥ 2·10<sup>6</sup>(K+1) in Theorem 1, κ<sub>i</sub> ≥ c<sub>0</sub>e<sup>−Υ(i)</sup> and I<sub>j</sub> ≈ j<sup>−M</sup> e<sup>−2rΥ(j)</sup> with r ≥ 10<sup>6</sup> in Theorem 5. In particular *we do not get polynomially decaying actions for random analytic potentials*. The obstacle is the following. At the level with the precision 2<sup>−m</sup> such a potential provides parameters only for the modes j ≤ Cm. Consider the term q<sub>a</sub> q<sub>b</sub> q̄<sub>c</sub> q̄<sub>d</sub>, a+b = c+d, with four modes slightly larger than Cm. For actions j<sup>−M</sup> its size, relative to the action of any of these modes, is only a power of 1/m, so that it cannot be ignored at this level. Its divisor λ<sub>a</sub>+λ<sub>b</sub>−λ<sub>c</sub>−λ<sub>d</sub> is small, of the order 1/a or smaller, and it is not controlled by the parameters of these modes, but by the asymptotic expansion of λ<sub>j</sub> in powers of 1/j. Such expansions would have to be controlled for the perturbed frequencies during the iteration. We have not tried to do this.

4. *Large potentials.* In Theorem 1 ‖V<sub>v</sub>‖<sub>∞</sub> is smaller than an absolute constant. By Theorem 3 this is not necessary if all the coefficients of cos kx, k ≥ 1, are random, or if the potentials are symmetric with respect to π/2. For large potentials without symmetry, of which only the coefficients of cos 2ix are random, we need the condition (ND) of Appendix A, which can fail; an example is V<sub>1</sub> = 𝔪 + ⅜π<sup>2</sup> cos x (Remark 2 at the end of A.4). But it fails only on a null set of parameters, and this is sufficient for a theorem without an explicit rate for the probability (Remark 3 there). If −∂<sub>x</sub><sup>2</sup>+V has negative eigenvalues, the problem is a different one.

5. *Boundary conditions and nonlinearities.* Periodic boundary conditions are not treated: the eigenvalues come in pairs whose differences are small, and Lemma 4.6 fails. The nonlinearity is an odd polynomial in y which does not depend on x and has no linear term. Even terms, for instance y<sup>2</sup>, are excluded: the proof of Lemma 2.2 uses that the product of an even number of sines is a finite combination of cosines, and Section 3 uses |γ| ≥ 4. Nonlinearities f(x,y), and analytic f which are not polynomials, are not treated. The same is true for nonlinearities which contain derivatives of y: the gain of one derivative (Lemma 2.2) is used in an essential way in Lemma 4.6(c), through ω<sub>j</sub>−j = O(1/j).

6. *Frequencies, uniqueness, stability.* The frequencies are not prescribed. For N → ∞ the torus is obtained along a subsequence. We claim neither uniqueness nor a measurable dependence of ω and 𝒦 on v, nor linear or long time stability of the tori, nor positive measure of their union.

7. *Constants.* μ<sub>0</sub> is extremely small. The inequalities "for m<sub>0</sub> large" in Section 4 form a finite list of conditions for all n ≥ 0, which depend on c′ only. If c′ = 1/1000, they hold for m<sub>0</sub> of the order 2·10<sup>7</sup> (the decisive one is Γ<sub>0</sub> ≤ 2<sup>0.0005m<sub>0</sub></sup> in Section 4.7), and |μ| is of the order 2<sup>−44m<sub>0</sub></sup> or smaller.

**Remarks on the assumptions.** Condition (1.4) can be replaced by c j<sup>−M</sup> ≤ I<sub>j</sub> ≤ j<sup>−M</sup> with any fixed c ∈ (0,1); the constants then depend on c. In Sections 3 to 6 the nonlinearity enters only through the following properties: P = μ ∫<sub>0</sub><sup>π</sup> G(y) dx, which gives the equation (1.2) in Section 6.2; P is real and contains only monomials with |γ| ≥ 4; the estimate of Lemma 2.2 for one large ρ; the convergence of the coefficients for N → ∞; and the local Lipschitz continuity of f. That the v<sub>i</sub> are independent and uniformly distributed is used in Lemma 4.6(b), where all parameters v<sub>j</sub>, j ∈ supp l, j ≤ J<sub>n</sub>, are moved at the same time.

## 9. What is new and what is due to others; sources

*New (to our knowledge).* Theorem 1 and its corollaries: *polynomial decay* of the actions for tori of full dimension of the nonlinear wave equation with a non-constant, time independent, multiplicative potential and a local nonlinearity. In the proof: the classes of indices (low modes, charge and momentum of the high modes) with the estimate of Lemma 4.6(c), the weights β<sub>n,j</sub>, g<sub>n</sub> which change with the level (Lemma 4.7), and the combination of Treschev's normalization flow, as a localisation in the momentum, with the KAM theorem (Theorem 2). Also Theorems 3, 4 and 5, whose proofs are variants of the proof of Theorem 1; in the proof of Theorem 5 the weights β<sub>n,j</sub> are chosen such that they admit losses at the transition to the next level, which are compensated by the small probability of the bad classes.

*Not new* is the existence of tori of full dimension with very rapidly decreasing amplitudes for this equation: this is the result of Section 6 of Bourgain's paper of 1996.

We found no earlier result with polynomial decay of the actions for tori of full dimension of a wave equation, neither with a multiplicative potential nor with a Fourier multiplier. This is a statement on our search (literature up to 30 December 2026), not more. In particular, one preprint which is exactly on the subject was not accessible to us, and we know only its title: S. Li, P. Wang and X. Wu, *The existence of full-dimensional KAM tori for 1-dimensional nonlinear wave equation*, SSRN 5554672 (1 October 2025). A statement of experts on the state of the art: Corsi, Gentile and Procesi, arXiv:2309.14276v1 (25 September 2023), p. 4, list as the first results in the field, among others, "at least super-exponentially decaying almost-periodic solutions to the nonlinear wave equation with analytic multiplicative potentials [14]", where [14] is Bourgain's paper of 1996.

*The problem.*

* J. Bourgain, *Construction of approximative and almost periodic solutions of perturbed linear Schrödinger and wave equations*, Geom. Funct. Anal. 6 (1996), 201–230, read in the scan of the GDZ, Göttingen. The equation is (6.1) there, the unperturbed solution (6.3), the result Proposition 6.1.3 (p. 229); the questions quoted in Section 8 are on p. 202 and p. 230.
* S. B. Kuksin, *Fifteen years of KAM for PDE*, Amer. Math. Soc. Transl. (2) 212 (2004), 237–258, Problem 7.1; read in the preprint of 2002 (ETH Zürich, doi 10.3929/ethz-a-004447062), p. 21; Example 3.3 on p. 12.
* J. Bourgain, *Recent progress on quasi-periodic lattice Schrödinger operators and Hamiltonian PDEs*, Russian Math. Surveys 59:2 (2004), 231–246, Section 3 (read in the English translation on mathnet.ru): the question of polynomial decay for lattice systems (p. 243), which is the subject of [A]. The paper of Tong and Li which is quoted below names it as a second source of the question.

*Due to others.*

* Bourgain 1996: the use of the potential as a source of parameters for the frequencies λ<sub>j</sub>, the notion of amplitude in Section 1.3 ((6.3)–(6.8) there), and the existence result for very rapidly decreasing amplitudes.
* Z. Tong and Y. Li, arXiv:2610.22072v4 (20 December 2026): for the quintic Schrödinger equation on the circle with a random Fourier multiplier, tori of full dimension with actions ⟨j⟩<sup>−M</sup>, M > 4, for almost every multiplier (Theorem 1.2 there). Two ideas of their proof, the deferral of terms with small divisors and the conditional estimate of their probability on dyadic boxes, are used in [A], [B] and here in a different form.
* [A], [B]: the ℓ<sup>s</sup>-quasi-norms with s < 1 and the control of the postponed terms by conditional expectations; the treatment of the eigenfunctions, the choice of the parameters γ<sub>i</sub> and the passage to the limit N → ∞ are those of [B] with small changes.
* D. Treschev, *Normalization flow*, arXiv:2303.02992v2 (26 June 2023): the flow in the space of Hamiltonians which is used in Section 3. Our (3.5), (3.6) are (1.6), (2.9)–(2.12) there, restricted to the fast monomials. Treschev considers finitely many degrees of freedom near a nonresonant elliptic equilibrium; the method of *continuous averaging*, from which the flow comes, is described in his lecture in the Proceedings of the ICM 2002, Vol. III, 383–392, arXiv:math/0304459v1, (1.4)–(1.9). What we add in Proposition 3.1 are estimates for infinitely many modes, uniform in N, with the factor e<sup>−|p(γ)|/4</sup> after the time 1.
* The identity (A.2) is well known in the inverse spectral theory of the Dirichlet problem. An equivalent form is Theorem 1.2.3(ii) in the dissertation of M. Al Ghafli, *An inverse eigenvalue problem for the Schrödinger equation on the unit ball of ℝ<sup>3</sup>*, 2019, doi 10.13023/etd.2019.464; there the case of our operator is attributed to the book *Inverse spectral theory* of J. Pöschel and E. Trubowitz, which was not accessible to us.
* The use of the asymptotics ω<sub>j</sub> = j+O(1/j) in order to treat infinitely many conditions for ω<sub>a</sub>−ω<sub>b</sub> by finitely many is standard in the KAM theory for wave equations with tori of finite dimension (see for instance the measure estimate in arXiv:2611.26634v1, Appendix A.2, (75), (76), where it is attributed to a paper of J. Pöschel of 1996); Lemma 4.6(c) is an argument of this kind. The scheme "finite dimension with uniform constants, then compactness" is standard as well.

*Related results on wave equations with a Fourier multiplier V\* in place of the potential.* H. Cong and X. Yuan, arXiv:1905.08398v1 (21 May 2019; Ann. Inst. H. Poincaré C 38 (2021), 759–786), Theorem 1.4: for u<sub>tt</sub> = u<sub>xx</sub>−V\*u−u<sup>3</sup> with Dirichlet conditions, tori of full dimension with prescribed frequencies and ¼ϵ<sup>2</sup>e<sup>−2rn<sup>θ</sup></sup> ≤ I<sub>n</sub> ≤ 4ϵ<sup>2</sup>e<sup>−2rn<sup>θ</sup></sup>, 0 < θ < 1. They quote Kuksin's question for actions I<sub>n</sub> ∼ |n|<sup>−C</sup> (p. 3 there); Corollary 3 answers it for this kind of equation, for large C and small multipliers. H. Cong, S. Li and X. Wu, arXiv:2505.06526v2 (22 August 2026), Theorem 1.4: a Klein–Gordon equation on the circle, actions of the order |n|<sup>−2p</sup> e<sup>−2r(ln|n|)<sup>σ</sup></sup>, 2 < σ ≤ 3. Both papers show linear stability of the tori, which we do not. S. Marrocco, *Dynamics of some Kirchhoff-type PDEs*, doctoral thesis, 2026, hdl.handle.net/11590/547796, Chapter 4 (the introduction and the statements were read): an equation with linear dispersion, a Fourier multiplier and a nonlocal nonlinearity of Kirchhoff type; tori with all modes excited whose actions decay faster than every power (Theorem 1.2.9), and solutions of finite regularity which are supported on sparse sets of modes (Theorem 1.2.10).

*Related results on Schrödinger equations with a Fourier multiplier or a convolution potential, with explicit rates.* J. Bourgain, *On invariant tori of full dimension for 1D periodic NLS*, J. Funct. Anal. 229 (2005), 62–94: for the quintic equation on the circle and suitable multipliers, tori with ½e<sup>−r|n|<sup>1/2</sup></sup> < |q<sub>n</sub>| < 2e<sup>−r|n|<sup>1/2</sup></sup>, r > 0 arbitrary. (Read: the abstract on the page of the publisher, which contains the theorem and a comparison with the earlier results; the paper itself was not read. The rate is also quoted in the introductions of the following papers.) H. Cong, arXiv:2103.14777v1 (27 March 2021; Math. Ann. 390 (2024), 671–719): I<sub>n</sub> ∼ e<sup>−ln<sup>σ</sup>|n|</sup>, σ > 2. L. Biasco, J. E. Massetti and M. Procesi, arXiv:1903.07576v2 (8 January 2020; Ann. Inst. H. Poincaré C 38 (2021), 711–758) and arXiv:2106.00499v3 (9 December 2022; Duke Math. J. 172 (2023), 2643–2714): almost periodic solutions with fewer restrictions on the actions, in the second paper also of finite regularity, "being mainly supported on sparse set of Fourier's modes". Without conservation of momentum: H. Cong, L. Mi, Y. Shi and Y. Wu, arXiv:1903.00127v1 (1 March 2019; Discrete Contin. Dyn. Syst. 39 (2019), 6599–6630), and Y. Wu, arXiv:2512.16283v1 (18 December 2025), for the nonlinearity f(x)|u|<sup>4</sup>u with f of Gevrey class. L. Corsi, G. Gentile and M. Procesi, arXiv:2309.14276v1 (25 September 2023): convolution potentials of class C<sup>p</sup>, p arbitrary, and solutions of Gevrey class. (Read: abstracts and introductions.)

*Related results on other problems.* Bernier and Procesi, arXiv:2610.26044v1 (19 October 2026), Corollary 2.5: tori of full dimension for the Schrödinger equation on the circle without potential and without parameters, with fast decaying actions. Y. Dong, W. Jian and X. Yuan, arXiv:2611.26634v1 (12 October 2026): the nonlinear wave equation with a white noise potential on (0,π) and Dirichlet conditions, tori of finite dimension for almost every realisation (Theorem 1.1 there; the introduction, the theorem and Appendix A.2 were read).

## Appendix A. Potentials which are not small

### A.1 The result

In Theorem 1 the maximum norm of the potential is small. Here we remove this assumption. For large potentials the parameters v<sub>i</sub> in the even Fourier coefficients alone may not be sufficient to move the frequencies independently, and we admit that the other coefficients are random, too. Let V<sub>1</sub> ∈ L<sup>∞</sup>(0,π) be real valued, K > 1, κ<sub>i</sub> ≥ c<sub>0</sub>i<sup>−K</sup>, κ<sub>i</sub>′ ≥ 0, ∑<sub>i</sub> (κ<sub>i</sub>+κ<sub>i</sub>′) < ∞, and

```math
V_v(x)=V_1(x)-2\sum_{i\ge1}v_i\cos2ix-2\sum_{i\ge1}v_i'\cos(2i-1)x,\qquad\text{(A.1)}
```

with independent random variables v<sub>i</sub>, v<sub>i</sub>′, uniformly distributed in [−κ<sub>i</sub>,κ<sub>i</sub>] and [−κ<sub>i</sub>′,κ<sub>i</sub>′] (so v<sub>i</sub>′ = 0 if κ<sub>i</sub>′ = 0). In this appendix v stands for all these parameters together, 𝒱 is the product of all the intervals, and ℙ is the law of v on 𝒱. We assume

* **(P)** −∂<sub>x</sub><sup>2</sup>+V<sub>v</sub> (with Dirichlet conditions) is positive for every v ∈ 𝒱;
* **(ND)** for every v ∈ 𝒱: if ∑<sub>j</sub> j|c<sub>j</sub>| < ∞, and if h = ∑<sub>j</sub> c<sub>j</sub> ψ<sub>j</sub>(V<sub>v</sub>)<sup>2</sup> satisfies ∫<sub>0</sub><sup>π</sup> cos(2ix) h dx = 0 for all i ≥ 1 and ∫<sub>0</sub><sup>π</sup> cos((2i−1)x) h dx = 0 for all i with κ<sub>i</sub>′ > 0, then c = 0.

**Theorem 3.** *Let p<sub>max</sub> ≥ 2 and M ≥ 2·10<sup>6</sup>(K+1). If (P) and (ND) hold, then all assertions of Theorem 1 and of the Corollaries 1 and 2 are true for the equation (1.2) with the potentials (A.1), with constants C and μ<sub>0</sub> which depend on V<sub>1</sub>, (κ<sub>i</sub>), (κ<sub>i</sub>′), K, c<sub>0</sub>, p<sub>max</sub>, M. In (vi) the map Ξ depends not only on V, μ, G, but also on the constant C<sub>0</sub> of A.4, i.e. on V<sub>1</sub>, (κ<sub>i</sub>), (κ<sub>i</sub>′); it does not depend on (I<sub>j</sub>). The condition (ND) is satisfied in each of the following cases:*

* *(F) κ<sub>i</sub>′ > 0 for all i ≥ 1;*
* *(S) V<sub>1</sub>(π−x) = V<sub>1</sub>(x), and κ<sub>i</sub>′ = 0 for all i.*

So if all the coefficients of cos kx, k ≥ 1, are random, there is no condition on the bounded function V<sub>1</sub> and no smallness condition on the random part, except for the positivity of the operator, without which y = 0 is not an elliptic equilibrium of the linear equation. (P) holds, for instance, if V<sub>1</sub> − 2 ∑<sub>i</sub> (κ<sub>i</sub>+κ<sub>i</sub>′) > −1 almost everywhere, since −∂<sub>x</sub><sup>2</sup> ≥ 1. *Example.* V<sub>1</sub> = 𝔪 constant: then (1.2) is a nonlinear Klein–Gordon equation with the mass term 𝔪y and a random potential; here (S) is sufficient. The numbers κ<sub>i</sub>′ in (F) may be as small as we like, only the constants depend on them.

In this appendix C, C<sub>0</sub>, … depend on the data named in the theorem. Let 𝒦<sub>0</sub> = {V<sub>v</sub>: v ∈ 𝒱}. Since ∑<sub>i</sub> (κ<sub>i</sub>+κ<sub>i</sub>′) < ∞, v ↦ V<sub>v</sub> is a continuous map from the compact space 𝒱 (product topology) into L<sup>∞</sup>(0,π); so 𝒦<sub>0</sub> is compact in L<sup>∞</sup>(0,π). For N ≥ 1 let V<sup>(N)</sup> be the potential (A.1) with v<sub>i</sub> = v<sub>i</sub>′ = 0 for i > N, and 𝒱<sub>N</sub> the corresponding product of intervals. So V<sup>(N)</sup> ∈ 𝒦<sub>0</sub>. As in (2.1) we use the parameters ṽ<sub>i</sub> = v<sub>i</sub>/(2i), ṽ<sub>i</sub>′ = v<sub>i</sub>′/(2i), and in the norm ‖·‖<sub>(1)</sub> of Section 2.1 the sum is extended over all parameters ṽ<sub>i</sub>, and ṽ<sub>i</sub>′ with κ′<sub>i</sub> > 0, i ≤ N.

### A.2 Eigenvalues and eigenfunctions

**Lemma A.1.** *Let V ∈ L<sup>∞</sup>(0,π) be real valued, with the normalised Dirichlet eigenfunctions ψ<sub>j</sub>. If c ∈ ℓ<sup>1</sup> and ∑<sub>j</sub> c<sub>j</sub> ψ<sub>j</sub><sup>2</sup> is constant, then c = 0. In the cases (F) and (S) the condition (ND) holds.*

*Proof.* (This is an argument from the inverse spectral theory of the Dirichlet problem, see Section 9.) Let ν<sub>j</sub> be the eigenvalues, m ≥ 1, and let χ be a solution of −χ″+Vχ = ν<sub>m</sub> χ with ψ<sub>m</sub> χ′ − ψ<sub>m</sub>′ χ = 1; ψ<sub>j</sub> and χ belong to W<sup>2,∞</sup>(0,π). We claim

```math
\int_0^\pi\psi_j^2\,(\psi_m\chi)'\,dx=\tfrac12\delta_{jm}\qquad(j\ge1).\qquad\text{(A.2)}
```

Let f = ψ<sub>j</sub>, g = ψ<sub>m</sub>, [f,g] = fg′−f′g. As f(0) = f(π) = 0,

```math
2\int_0^\pi f^2(g\chi)'dx=\int_0^\pi\bigl(f^2(g\chi)'-(f^2)'g\chi\bigr)dx=\int_0^\pi\bigl(f\chi\,[f,g]+fg\,[f,\chi]\bigr)dx .
```

For j = m we have [f,g] = 0, [f,χ] = 1, and the right hand side is ∫f<sup>2</sup> = 1. For j ≠ m we have [f,g]′ = (ν<sub>j</sub>−ν<sub>m</sub>)fg and [f,χ]′ = (ν<sub>j</sub>−ν<sub>m</sub>)fχ, so the last integrand is (ν<sub>j</sub>−ν<sub>m</sub>)<sup>−1</sup>([f,g] [f,χ])′, and [f,g] vanishes at 0 and π. This proves (A.2).

Let h = ∑<sub>j</sub> c<sub>j</sub> ψ<sub>j</sub><sup>2</sup> be constant; the series converges uniformly, because sup<sub>j</sub> ‖ψ<sub>j</sub>‖<sub>∞</sub> < ∞ (see the bound |U<sub>aj</sub>| ≤ ū<sub>aj</sub> in the proof of the next lemma, which holds with b<sub>\*</sub> = ‖V‖<sub>∞</sub> for every V). By (A.2) ½c<sub>m</sub> = ∫<sub>0</sub><sup>π</sup> h (ψ<sub>m</sub> χ)′dx = h [ψ<sub>m</sub> χ]<sub>0</sub><sup>π</sup> = 0 for all m.

Let h be as in (ND); h is continuous. In the case (F) h is orthogonal to cos kx for all k ≥ 1, hence constant, because the functions cos kx, k ≥ 0, are complete in L<sup>2</sup>(0,π). In the case (S) V<sub>v</sub> is symmetric with respect to π/2, and since the eigenvalues are simple, ψ<sub>j</sub>(π−x) = ±ψ<sub>j</sub>(x); so the functions ψ<sub>j</sub><sup>2</sup> and h are symmetric, too. The functions cos 2ix, i ≥ 0, are complete in the space of the symmetric functions in L<sup>2</sup>(0,π), and again h is constant. So c = 0 in both cases. ∎

**Lemma A.2.** *Let the sign of ψ<sub>j</sub> be fixed by ψ<sub>j</sub>′(0) > 0. There is C such that for all N and a, j ≥ 1 the functions λ<sub>j</sub>, U<sub>aj</sub> are C<sup>1</sup> on 𝒱<sub>N</sub>, (b) and (c) of Lemma 2.1 hold, λ<sub>j</sub> ≥ j/C, and*

```math
|\lambda_j-j|\le\frac Cj\ (j\ge1),\qquad\sum_{i\le N}\bigl(\sup|\partial_{\tilde v_i}(\lambda_j-\tilde v_j)|+\sup|\partial_{\tilde v_i'}\lambda_j|\bigr)\le\frac Cj\ (j\le N).\qquad\text{(A.3)}
```

*Proof.* Let b<sub>\*</sub> = sup{‖V‖<sub>∞</sub>: V ∈ 𝒦<sub>0</sub>}. Then |λ<sub>j</sub><sup>2</sup>−j<sup>2</sup>| ≤ b<sub>\*</sub>. The eigenvalues are simple and depend continuously on V ∈ 𝒦<sub>0</sub>. By (P) and the compactness of 𝒦<sub>0</sub> we get λ<sub>j</sub><sup>2</sup> ≥ j<sup>2</sup>/C and |λ<sub>j</sub><sup>2</sup>−λ<sub>b</sub><sup>2</sup>| ≥ |j<sup>2</sup>−b<sup>2</sup>|/C for b ≠ j, uniformly on 𝒦<sub>0</sub>: this is clear for j<sup>2</sup> ≥ 2b<sub>\*</sub> and |j<sup>2</sup>−b<sup>2</sup>| ≥ 4b<sub>\*</sub> respectively, and only finitely many cases remain. Now we follow the proof of Lemma 2.1. For the additional parameters we have, as in (2.3), ∂<sub>v<sub>i</sub>′</sub> W<sub>ab</sub> = 𝟏<sub>{a+b=2i−1}</sub>−𝟏<sub>{|a−b|=2i−1}</sub>, so ∂<sub>v<sub>i</sub>′</sub> W<sub>jj</sub> = 0 and

```math
\sum_ii\bigl(|\partial_{v_i}W_{ab}|+|\partial_{v_i'}W_{ab}|\bigr)\le\tfrac{a+b+1}2+\tfrac{|a-b|+1}2\le2\max(a,b).
```

We call the finitely many pairs a ≠ j with |a<sup>2</sup>−j<sup>2</sup>| < 2b<sub>\*</sub> exceptional. For the other pairs |λ<sub>j</sub><sup>2</sup>−a<sup>2</sup>| ≥ ½|a<sup>2</sup>−j<sup>2</sup>|. Let ū<sub>aj</sub> = 2b<sub>\*</sub> / |a<sup>2</sup>−j<sup>2</sup>| for a ≠ j and ū<sub>jj</sub> = 1; then |U<sub>aj</sub>| ≤ ū<sub>aj</sub> in all cases (note |U<sub>aj</sub>| ≤ 1). With these ū<sub>aj</sub> let s<sub>aj</sub> be defined as in Section 2.1 (with the additional terms κ<sub>i</sub>′|∂<sub>v<sub>i</sub>′</sub> W<sub>ab</sub>| in W<sup>κ</sup><sub>ab</sub>), so ‖s<sub>·j</sub>‖<sub>ℓ<sup>2</sup></sub> ≤ C, and let ũ<sub>aj</sub> = 2s<sub>aj</sub>/|a<sup>2</sup>−j<sup>2</sup>| for the pairs a ≠ j which are not exceptional, ũ<sub>aj</sub> = 1 for a = j and for exceptional pairs. Then |U<sub>aj</sub>| ≤ ũ<sub>aj</sub> and ∑<sub>a≠j</sub> max(a,j)ũ<sub>aj</sub> ≤ C. The rest of the proof is the same, except that the constants are no longer small. In (a) we obtain $`\sum_ii\bigl(\sup|\partial_{v_i}(\lambda_j^2-v_j)|+\sup|\partial_{v_i'}\lambda_j^2|\bigr)\le C`$, and since $`\partial_{\tilde v_i}(\lambda_j-\tilde v_j)=\frac i{\lambda_j}\partial_{v_i}(\lambda_j^2-v_j)+\delta_{ij}(\frac j{\lambda_j}-1)`$ and $`\partial_{\tilde v_i'}\lambda_j=\frac i{\lambda_j}\partial_{v_i'}\lambda_j^2`$, (A.3) follows. ∎

The proof of Lemma 2.2 uses only (b) and (c) of Lemma 2.1. So Lemma 2.2 holds, with a constant which depends also on 𝒦<sub>0</sub>.

### A.3 The potential as a source of parameters

For V ∈ 𝒦<sub>0</sub> and i, j ≥ 1 let

```math
B_{ji}(V)=-\frac{2i}{\lambda_j(V)}\int_0^\pi\cos(2ix)\,\psi_j(V)^2\,dx,\qquad B_{ji}'(V)=-\frac{2i}{\lambda_j(V)}\int_0^\pi\cos((2i-1)x)\,\psi_j(V)^2\,dx\ \text{ if }\kappa_i'>0,
```

and B′<sub>ji</sub>(V) = 0 if κ<sub>i</sub>′ = 0. For V = V<sup>(N)</sup> and i, j ≤ N these are the derivatives ∂<sub>ṽ<sub>i</sub></sub> λ<sub>j</sub><sup>(N)</sup> and ∂<sub>ṽ<sub>i</sub>′</sub> λ<sub>j</sub><sup>(N)</sup>, by first order perturbation theory. Let E(V) = B(V)−1. We consider E(V) and B′(V) as operators on ℓ<sup>∞</sup>(ℕ) with the norm ‖E‖ = sup<sub>j</sub> ∑<sub>i</sub> |E<sub>ji</sub>|.

**Lemma A.3.** *There are C<sub>0</sub> ≥ 1, J<sub>\*</sub> ∈ ℕ and δ<sub>0</sub> > 0 with the following property. Let N ≥ J ≥ J<sub>\*</sub>, V ∈ 𝒦<sub>0</sub>, and ε ∈ {−1,0,1}<sup>N</sup> with ε<sub>j</sub> = 0 for j > J. There are e, e′ ∈ ℝ<sup>N</sup> with |e<sub>i</sub>|, |e<sub>i</sub>′| ≤ C<sub>0</sub>, e<sub>i</sub> = 0 for i > J, e<sub>i</sub>′ = 0 for i > J<sub>\*</sub> and for κ<sub>i</sub>′ = 0, and*

```math
\Bigl|\sum_i\bigl(e_i\,\partial_{\tilde v_i}+e_i'\,\partial_{\tilde v_i'}\bigr)\lambda_j^{(N)}(v)-\varepsilon_j\Bigr|\le\tfrac1{16}\qquad\text{for all }j\le N\text{ and all }v\in𝒱_N\text{ with }\|V_v^{(N)}-V\|_\infty\le\delta_0.
```

*Proof.* *Properties of E and B′.* The entries E<sub>ji</sub>(V), B′<sub>ji</sub>(V) are continuous functions of V ∈ 𝒦<sub>0</sub>. By (A.3), for N → ∞, ∑<sub>i</sub> (|E<sub>ji</sub>(V)|+|B′<sub>ji</sub>(V)|) ≤ C/j for all j and V ∈ 𝒦<sub>0</sub>. For fixed j the function h = ψ<sub>j</sub><sup>2</sup> satisfies h′(0) = h′(π) = 0, so $`\int\cos(kx)h\,dx=-\frac1{k^2}\int\cos(kx)h''dx`$, and by the Cauchy–Schwarz inequality ∑<sub>i>X</sub> (|E<sub>ji</sub>(V)|+|B′<sub>ji</sub>(V)|) ≤ C(j)X<sup>−1/2</sup> for X ≥ j, uniformly on 𝒦<sub>0</sub> (for fixed j the functions ψ<sub>j</sub>, ψ<sub>j</sub>′, ψ<sub>j</sub>″ are bounded uniformly on 𝒦<sub>0</sub>). Consequently

```math
\eta(X)=\sup_{V\in𝒦_0}\sup_j\sum_{i>X}\bigl(|E_{ji}(V)|+|B'_{ji}(V)|\bigr)\to0\qquad(X\to\infty):
```

the rows j > Y contribute at most C/Y, and for the finitely many rows j ≤ Y the tails are uniformly small. It follows also that E and B′ are continuous functions of V ∈ 𝒦<sub>0</sub> in the norm of operators.

*A lower bound for the transposed operators.* Let (E<sup>𝖳</sup> c)<sub>i</sub> = ∑<sub>j</sub> c<sub>j</sub> E<sub>ji</sub> and (B′<sup>𝖳</sup> c)<sub>i</sub> = ∑<sub>j</sub> c<sub>j</sub> B′<sub>ji</sub> for c ∈ ℓ<sup>1</sup>(ℕ). We claim that there is C<sub>1</sub> such that

```math
\|c\|_{\ell^1}\le C_1\bigl(\|c+E(V)^{𝖳}c\|_{\ell^1}+\|B'(V)^{𝖳}c\|_{\ell^1}\bigr)\qquad(c\in\ell^1,\ V\in𝒦_0).\qquad\text{(A.4)}
```

Otherwise there are V<sub>n</sub> ∈ 𝒦<sub>0</sub> and c<sup>(n)</sup> with ‖c<sup>(n)</sup>‖<sub>ℓ<sup>1</sup></sub> = 1, for which the bracket tends to 0. We may assume V<sub>n</sub> → V ∈ 𝒦<sub>0</sub>; by the continuity of E, B′ the bracket with V in place of V<sub>n</sub> tends to 0, too. The operator E(V)<sup>𝖳</sup> on ℓ<sup>1</sup> is compact, as the limit in norm of the operators of finite rank which one gets by omitting the rows j > Y of E. So for a subsequence E(V)<sup>𝖳</sup> c<sup>(n)</sup> converges, and then c<sup>(n)</sup> converges to some c with ‖c‖<sub>ℓ<sup>1</sup></sub> = 1, c + E(V)<sup>𝖳</sup> c = 0, B′(V)<sup>𝖳</sup> c = 0. This means ∫<sub>0</sub><sup>π</sup> cos(2ix)h dx = 0 for all i, and ∫<sub>0</sub><sup>π</sup> cos((2i−1)x)h dx = 0 if κ<sub>i</sub>′ > 0, for h = ∑<sub>j</sub> c<sub>j</sub> λ<sub>j</sub><sup>−1</sup>ψ<sub>j</sub><sup>2</sup>. As λ<sub>j</sub> ≥ j/C, (ND) gives c = 0, a contradiction.

*Solution of a linear equation.* Let V ∈ 𝒦<sub>0</sub> and r ∈ ℓ<sup>∞</sup>. By (A.4) (c + E<sup>𝖳</sup> c,B′<sup>𝖳</sup> c) ↦ ∑<sub>j</sub> r<sub>j</sub> c<sub>j</sub> is a well defined linear functional on a subspace of ℓ<sup>1</sup>⊕ℓ<sup>1</sup>, with a norm ≤ C<sub>1</sub>‖r‖<sub>∞</sub>. We extend it to ℓ<sup>1</sup>⊕ℓ<sup>1</sup> with the same norm (Hahn–Banach). The extension is given by a pair (ê,ê′) of bounded sequences with ‖ê‖<sub>∞</sub>, ‖ê′‖<sub>∞</sub> ≤ C<sub>1</sub>‖r‖<sub>∞</sub>. Inserting the unit vectors c = 𝐞<sub>j</sub> we find

```math
\hat e_j+(E(V)\hat e)_j+(B'(V)\hat e')_j=r_j\qquad(j\ge1).\qquad\text{(A.5)}
```

*Choice of e, e′.* Let ê, ê′ be the solution of (A.5) for r = ε. Let e<sub>i</sub> = ê<sub>i</sub> for i ≤ J, e<sub>i</sub>′ = ê<sub>i</sub>′ for i ≤ J<sub>\*</sub> with κ<sub>i</sub>′ > 0, and e<sub>i</sub>, e<sub>i</sub>′ = 0 otherwise. Put $`z_j=\sum_i(B_{ji}(V)e_i+B'_{ji}(V)e'_i)=e_j+(E(V)e)_j+(B'(V)e')_j`$. For j ≤ J we have |z<sub>j</sub>−ε<sub>j</sub>| ≤ 2C<sub>1</sub> sup<sub>X≥J<sub>\*</sub></sub> η(X) by (A.5), and for j > J |z<sub>j</sub>| ≤ C<sub>1</sub>C/J. Both are at most 1/32, if J<sub>\*</sub> is large. If V′ ∈ 𝒦<sub>0</sub> and ‖V′−V‖<sub>∞</sub> ≤ δ<sub>0</sub>, we may replace V by V′ in z<sub>j</sub> with an error of at most C<sub>1</sub>(‖E(V′)−E(V)‖+‖B′(V′)−B′(V)‖) ≤ 1/32, if δ<sub>0</sub> is small (uniform continuity). So the assertion holds with C<sub>0</sub> = C<sub>1</sub>. ∎

### A.4 The changes in Sections 3 to 6

We enlarge C<sub>0</sub> such that also |λ<sub>j</sub>−j| ≤ C<sub>0</sub>/j and ∑<sub>i</sub> (sup|∂<sub>ṽ<sub>i</sub></sub> λ<sub>j</sub>|+sup|∂<sub>ṽ<sub>i</sub>′</sub> λ<sub>j</sub>|) ≤ C<sub>0</sub> for all j ≤ N.

*Section 3.* We call γ fast if |p(γ)| ≥ 2C<sub>0</sub>|γ|. Then |D<sub>γ</sub>−p(γ)| ≤ C<sub>0</sub>|γ| ≤ ½|p(γ)| for fast γ, so (3.1) holds. Let A = 2C<sub>0</sub>+6 and w<sub>γ</sub>(t) = (e<sup>−At</sup> ρ)<sup>|γ|−2</sup> e<sup>t|p(γ)|/4</sup>. Then (3.7) holds: with τ = t−s and |γ|−2 ≥ ½|γ| the exponent is at most −(C<sub>0</sub>+3)τ|γ|+½C<sub>0</sub>τ|γ| if γ is not fast, and for fast γ the norm of the exponential is at most e<sup>−τ|p(γ)|/2</sup>(1+C<sub>0</sub>τ|γ|), so that the exponent is at most −(C<sub>0</sub>+3)τ|γ|−¼τ|p(γ)|+C<sub>0</sub>τ|γ|. The rest of Section 3 does not change. So Proposition 3.1 holds with e<sup>−A</sup> and e<sup>−A−1</sup> in place of e<sup>−6</sup> and e<sup>−7</sup>.

*Section 4.* In Theorem 2 we allow that there are more parameters than modes: let Λ′ be a finite set disjoint from Λ, B<sub>0</sub> = ∏<sub>i∈Λ∪Λ′</sub> [v<sub>i</sub><sup>0</sup>−τ<sub>i</sub>,v<sub>i</sub><sup>0</sup>+τ<sub>i</sub>], 0 < τ<sub>i</sub> ≤ 2<sup>−m<sub>0</sub></sup>. The boxes of generation n are defined as before, the sums over the derivatives ∂<sub>v<sub>i</sub></sub> are extended over i ∈ Λ∪Λ′, and (4.9) is assumed for j ∈ Λ. We replace (H1) by the following condition with a constant C<sub>0</sub> ≥ 1.

* **(H1′)** For all j ∈ Λ |ω<sub>j</sub><sup>(0)</sup>(v)−j| ≤ C<sub>0</sub>/j and ∑<sub>i</sub> sup<sub>B<sub>0</sub></sub> |∂<sub>v<sub>i</sub></sub> ω<sub>j</sub><sup>(0)</sup>| ≤ C<sub>0</sub>. There is Λ′<sub>\*</sub> ⊂ Λ′ with at most J<sub>0</sub> elements and with $`\tau_i\ge\frac122^{-m_0}`$ for i ∈ Λ<sub>\*</sub>′, such that for every n ≥ 0 and every ε ∈ {−1,0,1}<sup>Λ</sup> with ε<sub>j</sub> = 0 for j > J<sub>n</sub> there is e ∈ ℝ<sup>Λ∪Λ′</sup> with |e<sub>i</sub>| ≤ C<sub>0</sub>, e<sub>i</sub> = 0 for all i ∈ Λ with i > J<sub>n</sub> and for all i ∈ Λ′∖Λ<sub>\*</sub>′, and |∑<sub>i</sub> e<sub>i</sub> ∂<sub>v<sub>i</sub></sub> ω<sub>j</sub><sup>(0)</sup>(v) − ε<sub>j</sub>| ≤ 1/16 for all j ∈ Λ, v ∈ B<sub>0</sub>.

*Then Theorem 2 holds with m<sub>\*</sub> depending on c′ and C<sub>0</sub>, and with the bound 2<sup>−0.9m<sub>n</sub></sup> in (d).* The condition (4.10) is replaced by

```math
|\omega_j-j|\le\frac{2C_0}j,\qquad\sum_i\sup_{B_n}\bigl|\partial_{v_i}(\omega_j-\omega_j^{(0)})\bigr|\le\frac1{16C_0}\qquad(j\in\Lambda),\qquad\text{(A.6)}
```

which is preserved in the iteration by (4.16) for m<sub>0</sub> large. (H1) and (4.10) were used only in the proof of Lemma 4.6, which changes as follows.

(a) If c<sub>low</sub> = 0, then |D<sub>l</sub>| ≥ 1−4C<sub>0</sub>/J<sub>0</sub> ≥ ½ for m<sub>0</sub> large (here the decay of ω<sub>j</sub>−j is used, too). In (4.11) and in the estimate of the norm $`\frac98(K_n+2)`$ becomes 2C<sub>0</sub>(K<sub>n</sub>+2), which is irrelevant for m<sub>0</sub> large.

(b) Let ε<sub>j</sub> = sgn l<sub>j</sub> for j ≤ J<sub>n</sub>, ε<sub>j</sub> = 0 for j > J<sub>n</sub>, and let e be the vector in (H1′). By (A.6) $`\frac d{dt}D_l(w+te)\ge|c_{\rm low}|-(\frac1{16}+\frac1{16})(|c_{\rm low}|+2)\ge\frac12|c_{\rm low}|`$. The faces of B<sub>n</sub> through which the direction e enters are orthogonal to the axes i with e<sub>i</sub> ≠ 0; these are at most 2J<sub>n</sub> axes, |e·ν| = |e<sub>i</sub>| ≤ C<sub>0</sub> there, and the corresponding sides of B<sub>n</sub> have at least the length 2<sup>−m<sub>n</sub></sup>. So the conditional probability is at most 2C<sub>0</sub>J<sub>n</sub> 2<sup>m<sub>n</sub></sup>·4χ instead of 4·2<sup>m<sub>n</sub></sup> χ.

(c) |D<sub>l</sub>−D<sub>∞</sub>| ≤ 4C<sub>0</sub>/a̲(l). If a̲(l) > 1/ψ, then |D<sub>∞</sub>(v)| < 2χ<sub>n</sub>+4C<sub>0</sub>ψ ≤ 5C<sub>0</sub>ψ, and the conditional probability in (c) is at most $`8C_0J_n2^{m_n}(5C_0\psi+2\psi^{-1}\chi_n)\le CJ_n2^{-0.95m_n}\le2^{-0.94m_n}`$, as J<sub>n</sub> ≤ 2<sup>0.001m<sub>n</sub></sup>.

In Section 4.8 we now have 𝔼(S<sub>1</sub> | 𝔉<sub>n</sub>) ≤ 4·2<sup>−0.94m<sub>n</sub></sup>, and Markov's inequality gives the same bound 2<sup>−0.7m<sub>n</sub></sup>, since 0.105−0.94+0.04 < −0.7. The probability in (d) is at most 8C<sub>0</sub>J<sub>n</sub> 2<sup>m<sub>n</sub></sup>·2·2<sup>−2m<sub>n</sub></sup> ≤ 2<sup>−0.9m<sub>n</sub></sup>. Nothing else changes in Section 4.

*Sections 5 and 6.* We take ρ = e<sup>A</sup> r<sub>0</sub> and only N ≥ J<sub>\*</sub>. The modes are Λ = {1,…,N} with the parameters ṽ<sub>i</sub>; Λ′ is the set of the i ≤ N with κ<sub>i</sub>′ > 0, considered as different from the elements of Λ, with the parameters ṽ<sub>i</sub>′; Λ<sub>\*</sub>′ consists of the i ∈ Λ′ with i ≤ J<sub>\*</sub>. The boxes B<sub>0</sub> are defined as in Section 5.1, for the parameters ṽ<sub>i</sub>′ in the same way as for the ṽ<sub>i</sub>. If m<sub>0</sub> is large, then J<sub>0</sub> ≥ J<sub>\*</sub> + 1, and κ<sub>i</sub>′/(2i) > 2<sup>−m<sub>0</sub></sup> for the finitely many i ∈ Λ<sub>\*</sub>′, so that $`\tau_i\ge\frac122^{-m_0}`$ for these i; and for two points v, v<sup>\*</sup> of B<sub>0</sub> we have

```math
\|V_v-V_{v^*}\|_\infty\le2\sum_i\bigl(\min(2\kappa_i,4i2^{-m_0})+\min(2\kappa_i',4i2^{-m_0})\bigr)\le\delta_0.
```

So by (A.3) and Lemma A.3 with J = min(⌊J<sub>n</sub>⌋,N) the frequencies ω<sub>j</sub><sup>(0)</sup> = λ<sub>j</sub><sup>(N)</sup> satisfy (H1′) on every box B<sub>0</sub>. In Section 5.2 the numbers n<sub>i</sub> are chosen with 2<sup>−0.9m<sub>n<sub>i</sub></sub></sup> ≤ 2<sup>−i</sup>|μ|. In Section 6.1 the sign of ψ<sub>j</sub> is fixed by ψ<sub>j</sub>′(0) > 0; ψ<sub>j</sub><sup>(N)</sup> → ψ<sub>j</sub> uniformly also in this case. The smallness of the potential was not used elsewhere, and the proofs of Lemma 7.1 and of the corollaries do not change. This proves Theorem 3. ∎

*Remarks.* 1. For small potentials and κ<sub>i</sub>′ = 0 (ND) holds without symmetry: ‖E(V)‖ ≤ 1/16 by Lemma 2.1(a), so 1+E<sup>𝖳</sup> is injective on ℓ<sup>1</sup>, and this is (ND); so Theorem 1 is a special case of Theorem 3, except for the dependence of the constants.

2. *If only the even coefficients are random, (ND) can fail for large potentials which are not symmetric.* Let a ≠ b be odd positive integers, α = aπ/2, β = bπ/2, and V = 𝔪 + t cos x with 𝔪 ∈ ℝ, t = ½αβ; for instance t = ⅜π<sup>2</sup>. *There is a function f ≠ 0, f = −2 ∑<sub>i≥1</sub> w<sub>i</sub> cos 2ix with ∑<sub>i</sub> |w<sub>i</sub>| < ∞, such that ∫<sub>0</sub><sup>π</sup> f ψ<sub>j</sub>(V)<sup>2</sup>dx = 0 for all j.* So all eigenvalues of −∂<sub>x</sub><sup>2</sup>+V are stationary in the direction f. For the proof let

```math
\Phi(x,y)=\cos(\alpha𝗉+\beta𝗋)-\cos(\beta𝗉+\alpha𝗋),\qquad𝗉=\cos\tfrac{x+y}2,\ 𝗋=\cos\tfrac{x-y}2 .
```

In the variables $`\xi=\frac{x+y}2`$, $`\eta=\frac{x-y}2`$ we have ∂<sub>x</sub><sup>2</sup>−∂<sub>y</sub><sup>2</sup> = ∂<sub>ξ</sub> ∂<sub>η</sub> and Φ<sub>ξη</sub> = sin ξ sin η Φ<sub>𝗉𝗋</sub> = −αβ sin ξ sin η Φ = t(cos x − cos y)Φ. So Φ<sub>xx</sub>−Φ<sub>yy</sub> = (V(x)−V(y))Φ, and Φ = 0 for y = 0 (where 𝗉 = 𝗋) and for x = π (where 𝗉 = −𝗋). The function ψ<sub>j</sub>(x)ψ<sub>j</sub>(y) has the same three properties. By Green's formula for these two functions in the triangle 0 < y < x < π only the diagonal contributes, and ∫<sub>0</sub><sup>π</sup> (fψ<sub>j</sub><sup>2</sup>−Φ(x,x)(ψ<sub>j</sub><sup>2</sup>)′)dx = 0 with $`f(x)=\frac d{dx}\Phi(x,x)`$; hence ∫<sub>0</sub><sup>π</sup> fψ<sub>j</sub><sup>2</sup>dx = 0. As cos α = cos β = 0, Φ(x,x) = sin α sin(β cos x) − sin β sin(α cos x). This function is smooth, not constant, vanishes at 0 and π, and is odd with respect to x = π/2. So f is smooth, f ≠ 0, f has the mean value 0 and is even with respect to x = π/2, and |w<sub>i</sub>| ≤ Ci<sup>−2</sup> after two integrations by parts. This proves the assertion. Now let 𝔪 be so large that the operator is positive, V<sub>1</sub> = V, κ<sub>i</sub>′ = 0 for all i, and consider the point v = 0. The bounded sequence w̃<sub>i</sub> = w<sub>i</sub>/(2i) satisfies w̃+E(V)w̃ = 0, w̃ ≠ 0. As E(V)<sup>𝖳</sup> is compact on ℓ<sup>1</sup>, 1+E(V)<sup>𝖳</sup> has the index 0; its adjoint 1+E(V) on ℓ<sup>∞</sup> is not injective, so 1+E(V)<sup>𝖳</sup> is not surjective, and hence, because of the index 0, not injective. An element c ≠ 0 of its kernel gives, with c<sub>j</sub>/λ<sub>j</sub> in place of c<sub>j</sub>, a violation of (ND). So Theorem 3 does not cover all V<sub>1</sub>, if only the even coefficients are random.

3. *Almost every potential.* In the situation of Remark 2 the exceptional points form a null set: *for every real valued V<sub>1</sub> ∈ L<sup>∞</sup>(0,π) the set 𝒵 of all v ∈ 𝒱, for which there is a c ∈ ℓ<sup>1</sup>, c ≠ 0, such that ∑<sub>j</sub> c<sub>j</sub> ψ<sub>j</sub>(V<sub>v</sub>)<sup>2</sup> is orthogonal to cos 2ix for all i ≥ 1, is closed, and ℙ(𝒵) = 0.* This is proved in the addendum to [B] (file `ADDENDUM-NLS-RANDOM-POTENTIAL.md`, Prop. 4 there): 𝒵 is the set of the zeros of a function which is real analytic in finitely many of the v<sub>i</sub>, and there is a (large, harmonic) symmetric function S such that this function does not vanish at V<sub>1</sub>+S. It has the following consequence. *Let (P) hold, p<sub>max</sub> ≥ 2 and M ≥ 2·10<sup>6</sup>(K+1). For every η > 0 there are C<sub>η</sub> and μ<sub>η</sub> > 0 such that for 0 < |μ| ≤ μ<sub>η</sub> the assertions (i)–(vi) of Theorem 1 with C = C<sub>η</sub> hold for the potentials (A.1), for all v in a set of probability at least 1−η−C<sub>η</sub>|μ|<sup>1/100</sup>. The assertions of Corollary 1 (with C depending on v) and of Corollary 2(b) hold for almost every v ∈ 𝒱.* (In (vi) the map Ξ may depend also on η, because C<sub>0</sub> depends on η; it does not depend on (I<sub>j</sub>). This can be avoided: Section 3 uses only the bounds for λ<sub>j</sub>−j and for the derivatives of λ<sub>j</sub>, which hold on all of 𝒦<sub>0</sub> by Lemma A.2. With a separate constant for these bounds in the definition of "fast" the map Ξ does not depend on η.) For the proof let 𝒱<sub>η</sub> ⊂ 𝒱∖𝒵 be compact with ℙ(𝒱<sub>η</sub>) ≥ 1−η. The implication in (ND) is true at all points of 𝒱<sub>η</sub>. So Lemma A.3 holds for all V ∈ {V<sub>v</sub>: v ∈ 𝒱<sub>η</sub>}, with constants which depend on η, because (ND) was used only for the limit V in the proof of (A.4). In Section 5 we use only those boxes B<sub>0</sub> which contain the first N coordinates (v<sup>\*</sup><sub>i</sub>,v′<sup>\*</sup><sub>i</sub>)<sub>i≤N</sub> of a point v<sup>\*</sup> ∈ 𝒱<sub>η</sub>, and we take m<sub>0</sub> and N so large that ‖V<sup>(N)</sup><sub>v</sub>−V<sub>v<sup>\*</sup></sub>‖<sub>∞</sub> ≤ δ<sub>0</sub> for all v in such a box; then (H1′) holds on it. These boxes contain the first N coordinates of all points of 𝒱<sub>η</sub>, and we get ℙ(𝒱<sub>η</sub>∖𝒢<sub>N</sub>) ≤ C<sub>η</sub>|μ|<sup>1/100</sup> for all large N, if 𝒢<sub>N</sub> is considered as a subset of 𝒱. A point of 𝒱<sub>η</sub> which does not belong to the set 𝒢 of Section 6.1 belongs to 𝒱<sub>η</sub>∖𝒢<sub>N</sub> for all large N. So ℙ(𝒱<sub>η</sub>∖𝒢) ≤ C<sub>η</sub>|μ|<sup>1/100</sup> by Fatou's lemma. For the corollaries the Borel–Cantelli lemma is applied on 𝒱<sub>η</sub>, η = ½, ⅓, …. ∎

## Appendix B. Smooth random potentials

### B.1 The result

If the coefficients κ<sub>i</sub> decay faster than every power of i, Theorem 1 gives nothing. The proof can be adapted by a change of the weights in Section 4. In this proof the actions then have to decay faster than every power, too, but only a little faster than the κ<sub>i</sub>. We consider two families of functions 𝗁: [0,∞) → [0,∞) with corresponding lower bounds for the κ<sub>i</sub>; a, c<sub>0</sub> > 0 are constants.

* **(G)** 𝗁(x) = x<sup>θ</sup>, κ<sub>i</sub> ≥ c<sub>0</sub> exp(−a i<sup>θ′</sup>), where 0 < θ′ < θ < 1.
* **(L)** 𝗁(x) = (log(e<sup>2σ</sup>+x))<sup>σ</sup>, κ<sub>i</sub> ≥ c<sub>0</sub> exp(−a(log i)<sup>σ′</sup>), where 1 ≤ σ′ < σ.

In the case (L) e<sup>−𝗁(j)</sup> and e<sup>−(log j)<sup>σ</sup></sup> differ by bounded factors. The case (G) contains random potentials of every Gevrey class of order 1/θ′ > 1, for instance κ<sub>i</sub> = c<sub>0</sub>e<sup>−ai<sup>θ′</sup></sup>. In the case (L) with σ′ = 1 the κ<sub>i</sub> may decay like a power, and σ > 1 is arbitrary.

**Theorem 4.** *Let 𝗁 and κ<sub>i</sub> be as in (G) or (L), ‖V<sub>1</sub>‖<sub>∞</sub> + 2 ∑<sub>i</sub> κ<sub>i</sub> ≤ τ<sub>\*</sub>, 𝔯 > 0 and p<sub>max</sub> ≥ 2. There are C ≥ 1, R<sub>1</sub> ≥ 4 and μ<sub>0</sub> > 0, which depend only on 𝗁, on θ′ or σ′, and on a, c<sub>0</sub>, 𝔯, p<sub>max</sub>, such that for 0 < |μ| ≤ μ<sub>0</sub> and every sequence with*

```math
\tfrac12e^{-2𝔯𝗁(j)}\le I_j\le e^{-2𝔯𝗁(j)}\qquad(j\ge1)\qquad\text{(B.1)}
```

*all assertions of Theorem 1 hold for the equation (1.2), where in (vi) the domain of Ξ is {|q<sub>j</sub>| ≤ R<sub>1</sub>j<sup>−3/2</sup>} and the bound for 𝐪<sub>j</sub>′ is |𝐪<sub>j</sub>′| ≤ R<sub>1</sub>j<sup>−3/2</sup>. The Corollaries 1 and 2 hold as well, with e<sup>−2𝔯𝗁(j)</sup> in place of j<sup>−M</sup>.*

So for random potentials of a Gevrey class there are tori of full dimension with the actions e<sup>−2𝔯j<sup>θ</sup></sup>, and in the case (L) with actions which are only slightly smaller than powers, e<sup>−2𝔯(log j)<sup>σ</sup></sup>. There is no condition on the size of 𝔯. For analytic potentials, i.e. θ′ = 1, the weights of this appendix are not suitable; they are treated in Appendix C with other weights.

*Properties of 𝗁.* 𝗁 is continuous and increasing, and

```math
𝗁(x+y)\le𝗁(x)+(1-\eta)\,𝗁(y)\qquad(x\ge y\ge1)\qquad\text{(B.2)}
```

with some η ∈ (0,1]. In the case (G) η = 2−2<sup>θ</sup>: the function x ↦ (x+y)<sup>θ</sup>−x<sup>θ</sup> is decreasing, so it is at most (2<sup>θ</sup>−1)y<sup>θ</sup> for x ≥ y. In the case (L) η = ½: with u = e<sup>2σ</sup>+x we have 𝗁′(x) = σ(log u)<sup>σ−1</sup>/u, which is decreasing in x since log u ≥ 2σ; so $`𝗁(x+y)-𝗁(x)\le y𝗁'(x)\le y𝗁'(y)\le\sigma\bigl(\log(e^{2\sigma}+y)\bigr)^{\sigma-1}\le\frac12𝗁(y)`$. By induction, for x<sub>1</sub> ≥ x<sub>2</sub> ≥ … ≥ x<sub>q</sub> ≥ 1,

```math
𝗁(x_1+\dots+x_q)\le𝗁(x_1)+(1-\eta)\sum_{i\ge2}𝗁(x_i).\qquad\text{(B.3)}
```

Moreover for every L ≥ 1 there is a constant C<sub>L</sub> with

```math
𝗁(y)-𝗁(x)\ge L\log\frac yx-C_L\quad(y\ge x\ge1),\qquad𝗁(x)\le\frac xL+C_L\quad(x\ge0).\qquad\text{(B.4)}
```

For the first inequality note that x𝗁′(x) → ∞ for x → ∞, in the case (L) because of σ > 1.

### B.2 Theorem 2 with other weights

Let ε > 0 be defined by 1+ε = θ/θ′ or 1+ε = σ/σ′. With a small constant c<sub>2</sub> > 0, which depends on a only, we replace the numbers J<sub>n</sub> of Section 4.4 by

```math
J_n=(c_2m_n)^{1/\theta'}\ \text{ in the case (G)},\qquad J_n=\exp\bigl((c_2m_n)^{1/\sigma'}\bigr)\ \text{ in the case (L)}\qquad(n\ge0).
```

For m<sub>0</sub> large we have, with κ̃<sub>j</sub> = κ<sub>j</sub>/(2j) as in (2.1),

```math
J_n\le2^{m_n/1000},\qquad𝗁(J_n)\ge(c_2m_n)^{1+\varepsilon},\qquad\tilde\kappa_j\ge2^{-m_n/2}\ \text{ for }j\le J_n .\qquad\text{(B.5)}
```

(If c<sub>2</sub> ≤ 10<sup>−4</sup> and ac<sub>2</sub> ≤ ⅛, then for j ≤ J<sub>n</sub> κ<sub>j</sub> ≥ c<sub>0</sub>e<sup>−ac<sub>2</sub>m<sub>n</sub></sup> ≥ c<sub>0</sub> 2<sup>−m<sub>n</sub>/4</sup>, and 2j ≤ 2<sup>m<sub>n</sub>/8</sup>.) Let

```math
𝖽_n=\frac{\log2}{5s\eta}\cdot\frac{m_n}{𝗁(J_n)},\qquad𝖻_n=\sum_{i\ge n}𝖽_i,\qquad\beta_{n,j}=e^{𝖻_n𝗁(j)},\qquad g_n(l)=e^{s\,𝖻_n\bar{𝗁}(p(l))},
```

where $`\bar{𝗁}(p)=𝗁(|p|)`$ for p ∈ ℤ∖{0}, $`\bar{𝗁}(0)=0`$. By (B.5) 𝖽<sub>n</sub> ≤ Cm<sub>n</sub><sup>−ε</sup>, so 𝖻<sub>n</sub> ≤ Cm<sub>n</sub><sup>−ε</sup> ≤ Cm<sub>0</sub><sup>−ε</sup>. Obviously β<sub>n,j</sub> ≥ 1 and g<sub>n</sub>(0) = 1, and by (B.2) $`\bar{𝗁}(p+p')\le\bar{𝗁}(p)+\bar{𝗁}(p')`$, i.e. g<sub>n</sub>(c+c′) ≤ g<sub>n</sub>(c)g<sub>n</sub>(c′). The classes are defined as in Section 4.4 with the new J<sub>n</sub>.

**Lemma B.1.** *Let μ = (l,m), k ∈ supp μ, a<sub>n</sub>(μ) = ∑<sub>j>J<sub>n</sub></sub> d<sub>j</sub>(μ) and $`\Delta=\sum_jd_j(\mu)𝗁(j)+\bar{𝗁}(p(l))-2𝗁(k)`$. Then Δ ≥ 0, and Δ ≥ η (a<sub>n</sub>(μ)−2) 𝗁(J<sub>n</sub>) if a<sub>n</sub>(μ) ≥ 3.*

*Proof.* If d<sub>k</sub>(μ) ≥ 2, then Δ ≥ (d<sub>k</sub>(μ)−2)𝗁(k) + ∑<sub>j≠k</sub> d<sub>j</sub>(μ)𝗁(j); this is a sum of |μ|−2 values of 𝗁, of which at least a<sub>n</sub>(μ)−2 belong to indices larger than J<sub>n</sub>. Let d<sub>k</sub>(μ) = 1, so l<sub>k</sub> = ±1 and k ≤ |p(l)| + ∑<sub>j≠k</sub> |l<sub>j</sub>|j. Let x<sub>1</sub> ≥ … ≥ x<sub>q</sub> be the numbers j ≠ k, each repeated |l<sub>j</sub>| times, together with |p(l)| if p(l) ≠ 0; then q ≥ 1. By (B.3) 𝗁(k) ≤ 𝗁(x<sub>1</sub>) + (1−η) ∑<sub>i≥2</sub> 𝗁(x<sub>i</sub>), hence

```math
\Delta=\sum_i𝗁(x_i)+\sum_{j\ne k}2m_j𝗁(j)-𝗁(k)\ge\eta\sum_{i\ge2}𝗁(x_i)+\sum_{j\ne k}2m_j𝗁(j)\ge0 .
```

At least a<sub>n</sub>(μ)−1 of the numbers j ≠ k, counted with the multiplicities d<sub>j</sub>(μ) = |l<sub>j</sub>|+2m<sub>j</sub>, are larger than J<sub>n</sub>, and at most one of them is x<sub>1</sub>. The others contribute at least η 𝗁(J<sub>n</sub>) each. ∎

*Theorem 2 holds, with a constant m<sub>\*</sub> which depends on 𝗁, ε, c<sub>2</sub>, for the numbers J<sub>n</sub> and the weights β<sub>n,j</sub>, g<sub>n</sub> of this section.* In the proof the numbers J<sub>n</sub> and the weights were used only in the following places.

* *The definition of the classes and boxes, Lemma 4.6, Sections 4.6 and 4.8.* Here only J<sub>n</sub> ≤ J<sub>n+1</sub>, β<sub>n,j</sub> ≥ 1, g<sub>n</sub>(0) = 1, the submultiplicativity of g<sub>n</sub> and (4.9) are used.
* *Lemma 4.7.* The quotient of the two weights is now e<sup>−s𝖽<sub>n</sub> Δ</sup> e<sup>−s(σ″−σ<sub>n+1</sub>)|μ|</sup>, because 𝖻<sub>n</sub>−𝖻<sub>n+1</sub> = 𝖽<sub>n</sub>. By Lemma B.1 it is at most 1, and for a = a<sub>n</sub>(μ) ≥ 3 at most e<sup>−s𝖽<sub>n</sub> η(a−2)𝗁(J<sub>n</sub>)</sup> = 2<sup>−(a−2)m<sub>n</sub>/5</sup>. The number of classes of level n+1 in a class of level n is estimated as before; there J<sub>n+1</sub> ≤ 2<sup>0.004m<sub>n</sub></sup> was used, which follows from (B.5). So Lemma 4.7 holds with the same bounds for Θ<sub>a</sub>.
* *Lemma 4.8.* We need $`\beta_{n,k}^2\le e^{𝖻_n\bar{𝗁}(p(l))}\prod_j\beta_{n,j}^{d_j(\mu)}`$ for k ∈ supp μ. This is Δ ≥ 0. So Lemma 4.8 holds with Γ<sub>n</sub> = 1.

### B.3 Proof of Theorem 4

Sections 2 and 3 do not change; the number r<sub>0</sub>, and with it ρ = e<sup>6</sup>r<sub>0</sub>, R = e<sup>−1</sup>r<sub>0</sub>, will be chosen later, depending on 𝗁 and 𝔯 only. The coordinates (5.3), the scale and the boxes are those of Section 5.1; (4.9) follows from (B.5).

**Lemma B.2.** *Lemma 5.1 holds in the present situation for m<sub>0</sub> large, if r<sub>0</sub> is large enough (depending on 𝗁 and 𝔯).*

*Proof.* We use the notation of the proof of Lemma 5.1, with q = |γ| for the degree. Now I<sub>k</sub><sup>−1</sup> ≤ 2e<sup>2𝔯𝗁(k)</sup>, W<sub>k</sub>(supp γ)<sup>1/s</sup> ≤ 2e<sup>𝔯(𝗁(n<sub>1</sub>)−𝗁(k))</sup>, ∏<sub>j</sub> I<sub>j</sub><sup>d<sub>j</sub>/2</sup> ≤ e<sup>−𝔯∑<sub>i</sub> 𝗁(n<sub>i</sub>)</sup>, so

```math
T_{k,\gamma}\le C|\mu|\,r_0^2\Bigl(\frac e{r_0}\Bigr)^qe^{-|p|/4}\,k^{-3}\prod_in_i^{3/2}\ e^{𝖤},\qquad𝖤=𝔯\Bigl(𝗁(k)-\sum_{i\ge2}𝗁(n_i)\Bigr)+𝖻_0\Bigl(\sum_i𝗁(n_i)-2𝗁(k)\Bigr).
```

As n<sub>1</sub> ≤ |p| + ∑<sub>i≥2</sub> n<sub>i</sub>, (B.3) gives $`𝗁(n_1)\le𝗁(n_2)+\bar{𝗁}(p)+(1-\eta)\sum_{i\ge3}𝗁(n_i)`$. (The largest of the numbers n<sub>2</sub>, …, n<sub>q</sub>, |p| is n<sub>2</sub> or |p|.) Hence

```math
𝖤\le-(𝔯-2𝖻_0)\bigl(𝗁(n_1)-𝗁(k)\bigr)+𝔯\bar{𝗁}(p)-(𝔯\eta-𝖻_0)\sum_{i\ge3}𝗁(n_i).
```

For m<sub>0</sub> large 𝖻<sub>0</sub> ≤ ¼𝔯η. We have k<sup>−3</sup>n<sub>1</sub><sup>3/2</sup> n<sub>2</sub><sup>3/2</sup> ≤ (n<sub>1</sub>/k)<sup>3</sup>, and by (B.4) with suitable L

```math
\Bigl(\frac{n_1}k\Bigr)^3e^{-\frac12𝔯(𝗁(n_1)-𝗁(k))}\le C\Bigl(\frac k{n_1}\Bigr)^{2/s},\qquad n^{3/2}e^{-\frac12𝔯\eta𝗁(n)}\le C_5n^{-4/s},\qquad𝔯\bar{𝗁}(p)\le\tfrac18|p|+C,
```

where C<sub>5</sub> ≥ 1 depends on 𝗁 and 𝔯 only. We choose r<sub>0</sub> ≥ 8<sup>1/s</sup> eC<sub>5</sub>. Then (5.4) holds (with C depending on r<sub>0</sub>). In the second step of the proof of Lemma 5.1 nothing changes. In the third step we use $`g_0(l)=e^{s𝖻_0\bar{𝗁}(p)}\le Ce^{s|p|/16}`$. ∎

The number m<sub>0</sub> is chosen as in (5.5) with c′ = 1/1000; by (B.5) J<sub>0</sub> ≤ 2<sup>m<sub>0</sub>/1000</sup>, and (5.6) holds. The proof of Proposition 5.2 changes as follows.

* (5.9) does not change. For j = max supp l > k we have (I<sub>k</sub>/I<sub>j</sub>)<sup>1/2</sup> ≥ 2<sup>−1/2</sup> e<sup>𝔯(𝗁(j)−𝗁(k))</sup> ≥ cj/k with some c > 0 by (B.4). So (5.10) holds.
* (b) $`|𝐪_j'|_{𝔴}\le e^{-𝔯𝗁(j)}e^{1/2}j(1+Cj|\mu|^{1/15})\le2j^2e^{-𝔯𝗁(j)}\le C_6j^{-5/2}`$ for |μ| small, with C<sub>6</sub> depending on 𝗁 and 𝔯 only. We choose r<sub>0</sub> so large that R ≥ 2C<sub>6</sub>. Then (3.4) gives the estimate of 𝐪<sub>j</sub>−𝐪<sub>j</sub>′.
* (c) By (B.1) I<sub>i</sub> ≤ 2I<sub>j</sub> for i ≥ j, because 𝗁 is increasing; so the part of the proof before (5.11) does not change. Let C<sub>7</sub> ≥ 1 (depending on 𝗁 and 𝔯 only) be such that 2e<sup>−𝔯𝗁(n)</sup> ≤ C<sub>7</sub>n<sup>−3/2</sup> and n<sup>3/2</sup> e<sup>−𝔯𝗁(n)</sup> ≤ C<sub>7</sub>j<sup>3/2</sup> e<sup>−𝔯𝗁(j)</sup> for n ≥ j ≥ 1, see (B.4). If n<sub>1</sub>(γ) ≥ j, then $`2^{|\gamma|}\prod_kI_k^{d_k/2}\le2C_7^{|\gamma|}j^{3/2}e^{-𝔯𝗁(j)}\Pi(\gamma)^{-3/2}`$. If n<sub>1</sub>(γ) < j, then as before the maximum times the product is at most I<sub>j</sub><sup>1/2</sup> times the product with one factor omitted, whose index is i < j; together with 2<sup>|γ|</sup> this is at most 2C<sub>7</sub><sup>|γ|</sup> I<sub>j</sub><sup>1/2</sup> j<sup>3/2</sup> Π(γ)<sup>−3/2</sup>. So |𝐪′<sup>γ</sup>|<sub>[j]</sub> ≤ 4(2C<sub>7</sub>)<sup>|γ|</sup> I<sub>j</sub><sup>1/2</sup> j<sup>3/2</sup> Π(γ)<sup>−3/2</sup> in both cases, and if R ≥ 2C<sub>7</sub>, (5.11) follows from (3.4).
* (a) and (d) do not change. The choice of the numbers n<sub>i</sub> in Section 5.2 uses only J<sub>n</sub> → ∞, which is clear from the definition of J<sub>n</sub>.

In Section 6 only the bounds |𝐪<sub>j</sub><sup>(N)</sup>|<sub>𝔴</sub> ≤ Cj<sup>−5/2</sup>, $`|𝐪'^{(N)}_j-I_j^{1/2}e^{-\mathrm i\theta_j}|\le C|\mu|^{1/15}jI_j^{1/2}`$ and Proposition 5.2 are used, and in Section 6.4 the set 𝔅<sub>4</sub> is replaced by 𝔅<sub>R<sub>1</sub></sub>, R<sub>1</sub> = ½R, which contains the values of 𝐪′ and 𝐪′<sup>(N)</sup>, since R ≥ 2C<sub>7</sub>. The terms with |γ| > J or n<sub>1</sub>(γ) > J in $`\xi_j^{(N)}(𝐪'^{(N)},\overline{𝐪'^{(N)}})`$ tend to 0 for J → ∞, uniformly in N, since n<sup>3/2</sup> e<sup>−𝔯𝗁(n)</sup> → 0. The proofs of Lemma 7.1 and of the corollaries do not change. This proves Theorem 4. ∎

*Remark.* The changes in Appendix A concern Section 3 (the definition of "fast" and the number A), the additional parameters and the boxes, the condition (H1) and Lemma 4.6; those of the present appendix concern the weights, the numbers J<sub>n</sub> and the choice of r<sub>0</sub>, which does not depend on C<sub>0</sub>. In Appendix A of the J<sub>n</sub> only J<sub>n</sub> → ∞, J<sub>0</sub> ≥ J<sub>\*</sub> + 1, J<sub>0</sub> large and J<sub>n</sub> ≤ 2<sup>0.001m<sub>n</sub></sup> are used. So the two theorems can be combined: Theorem 4 holds for the potentials (A.1) under the conditions (P), (ND) in place of the smallness of the potential, with ρ = e<sup>A</sup> r<sub>0</sub> and with constants which depend also on V<sub>1</sub>, (κ<sub>i</sub>) and (κ<sub>i</sub>′).

## Appendix C. Random potentials up to real analytic ones

### C.1 The result

In Theorem 1 the lower bound for κ<sub>i</sub> is a power of i, in Theorem 4 it is, for instance, e<sup>−ai<sup>θ′</sup></sup> with θ′ < 1. Now we treat all random potentials whose coefficients are bounded from below by e<sup>−Υ(i)</sup> with a *concave* function Υ. This includes random real analytic potentials, κ<sub>i</sub> = c<sub>0</sub>e<sup>−ai</sup>. The price is a weaker statement on the normal form coordinates 𝐪<sub>j</sub>′. Let Υ: [0,∞) → [0,∞) be continuous, nondecreasing and concave with Υ(0) = 0, let c<sub>0</sub> > 0 and

```math
\kappa_i\ge c_0e^{-\Upsilon(i)}\ \ (i\ge1),\qquad\|V_1\|_\infty+2\sum_{i\ge1}\kappa_i\le\tau_* .
```

**Theorem 5.** *Let r ≥ 10<sup>6</sup>, M ≥ 2·10<sup>6</sup> and p<sub>max</sub> ≥ 2. There are C ≥ 1, R<sub>1</sub> ≥ 4 and μ<sub>0</sub> > 0, which depend only on Υ, c<sub>0</sub>, r, M, p<sub>max</sub>, such that for 0 < |μ| ≤ μ<sub>0</sub>, for V<sub>1</sub>, (κ<sub>i</sub>), G as above and for every sequence with*

```math
\tfrac12j^{-M}e^{-2r\Upsilon(j)}\le I_j\le j^{-M}e^{-2r\Upsilon(j)}\qquad(j\ge1)\qquad\text{(C.1)}
```

*there is a Borel set 𝒢 ⊂ 𝒱 with ℙ(𝒢) ≥ 1−C|μ|<sup>1/100</sup> and the following property. For every v ∈ 𝒢 there are ω ∈ ℝ<sup>ℕ</sup> and a continuous injective map 𝒦 as in Theorem 1 with the properties (i)–(v) stated there and with*

*(vi′) There is a map Ξ = id+ξ, defined and injective on {q ∈ ℂ<sup>ℕ</sup>: |q<sub>j</sub>| ≤ R<sub>1</sub>j<sup>−3/2</sup>}, with |ξ<sub>j</sub>| ≤ C|μ|j<sup>−5/2</sup>, which depends on V, μ, G, Υ(1), r, M but not on (I<sub>j</sub>), and there are continuous functions 𝐪′<sub>j</sub>: 𝕋<sup>ℕ</sup> → ℂ, |𝐪<sub>j</sub>′| ≤ R<sub>1</sub>j<sup>−3/2</sup>, with 𝐪 = Ξ(𝐪′), such that for all j ≥ 1*

```math
\sup_\theta\bigl|𝐪_j'(\theta)-I_j^{1/2}e^{-\mathrm i\theta_j}\bigr|\le C|\mu|^{1/15}j^{-M/4}e^{-\frac12r\Upsilon(j)},\qquad\sum_{\mathrm{supp}\,\lambda\not\subset\{1,\dots,j-1\}}\bigl|𝐪'_{j,\lambda}-I_j^{1/2}\delta_{\lambda,-𝐞_j}\bigr|\le C|\mu|^{1/15}I_j^{1/2} .\qquad\text{(C.2)}
```

*(𝐪′<sub>j,λ</sub>, λ ∈ ℤ<sup>ℕ</sup> finitely supported, are the Fourier coefficients of 𝐪′<sub>j</sub>.)*

*The Corollaries 1 and 2 hold as well, with j<sup>−M</sup> e<sup>−2rΥ(j)</sup> in place of j<sup>−M</sup> and (vi′) in place of (vi). Moreover, if v belongs to the sets 𝒢 of two different sequences (C.1), then the two tori have no common point.*

*Examples.* Υ(x) = ax, a > 0: *for random real analytic potentials, for instance κ<sub>i</sub> = c<sub>0</sub>e<sup>−ai</sup> and a real analytic V<sub>1</sub>, there are tori of full dimension with the exponentially decreasing actions j<sup>−M</sup> e<sup>−2raj</sup>.* Υ(x) = ax<sup>θ</sup>, 0 < θ < 1: for potentials of a Gevrey class the actions may have the same exponent θ as the κ<sub>i</sub>, if the factor r is large. Υ(x) = K log(1+x): polynomial decay. If κ<sub>i</sub> = c<sub>0</sub>e<sup>−Υ(i)</sup>, the actions are, up to a constant factor, j<sup>−M</sup> times a fixed (large) power of κ<sub>j</sub>. As Υ may be replaced by a larger concave function, the actions may also be j<sup>−M</sup> e<sup>−2H(j)</sup> with any continuous concave function H: [0,∞) → [0,∞), H ≥ rΥ, H(0) = 0.

*The meaning of (C.2).* By (iii) and (iv) the j-th action integral is exactly I<sub>j</sub>, and the component of the solution at the eigenfunction ψ<sub>j</sub> and the frequency ω<sub>j</sub> has the amplitude a<sub>j</sub>(1+O(|μ|<sup>1/15</sup>)), as in Theorem 1. By (C.2) 𝐪<sub>j</sub>′ is the sum of a function which depends only on the angles θ<sub>1</sub>, …, θ<sub>j−1</sub> of the lower modes, and of $`I_j^{1/2}e^{-\mathrm i\theta_j}`$ with a relative error O(|μ|<sup>1/15</sup>). The first summand is a part of the forced response which the map Ξ does not remove. For it we have only the first estimate in (C.2), whose right hand side is larger than I<sub>j</sub><sup>1/2</sup> for large j. In Theorem 1(vi) this part is also small in comparison with I<sub>j</sub><sup>1/2</sup>.

*Idea.* For κ<sub>j</sub> = c<sub>0</sub>e<sup>−aj</sup> the parameters which are available at the level n of the iteration belong to modes j ≤ J<sub>n</sub> ≈ Cm<sub>n</sub> only. There are terms with three or more factors in higher modes which are not small enough in comparison with the action of the mode k whose equation is considered. An example is q<sub>a+b+c</sub> q̄<sub>a</sub> q̄<sub>b</sub> q̄<sub>c</sub> in the equation of the mode k = a+b+c: its relative size is (k/(abc))<sup>M/2</sup>, for modes slightly larger than J<sub>n</sub> only a power of 1/m<sub>n</sub>, whereas a factor 2<sup>−cm<sub>n</sub></sup> is needed. But such a comparison is not necessary at this level. We measure the k-th component, for k > J<sub>n−1</sub>, in the larger unit I<sub>k</sub><sup>1/2</sup> β<sub>n,k</sub>, where β<sub>n,k</sub> grows with k like a power of 1/κ<sub>k</sub>. In this unit the term just mentioned is small. The equation of the mode k is resolved with the precision I<sub>k</sub><sup>1/2</sup> only at the levels with J<sub>n−1</sub> ≥ k. The disadvantage: a monomial with one factor in the mode k and all the others in low modes becomes *larger* at the transition to the next level, by a factor of up to 2<sup>m<sub>n</sub>/5</sup> in the ℓ<sup>s</sup>-quasi-norm. In Section 4 and in Appendix B such losses were avoided by the choice of the weights. Here we admit them. For the terms which are removed they do not matter, because only a remainder of the relative size 2<sup>−1.2m<sub>n</sub></sup> is left. For the terms of the bad classes they are compensated by the small probability 2<sup>−0.95m<sub>n</sub></sup> of these classes.

### C.2 The KAM theorem with losses

*Numbers and weights.* We keep the definitions of Section 4.4 with the following exceptions. Let c<sub>2</sub> = 1/2000, Υ̂(x) = Υ(x)+log(1+x), m<sub>−1</sub> = m<sub>0</sub>/4, and for n ≥ −1 let J<sub>n</sub> > 0 be defined by Υ̂(J<sub>n</sub>) = c<sub>2</sub>m<sub>n</sub> (Υ̂ is continuous, strictly increasing and unbounded, and Υ̂(0) = 0). Let

```math
\ell=\frac{4\log2}{15sc_2}<4\cdot10^5,\qquad𝖲_n(x)=\ell\,\bigl(\hat\Upsilon(x)-\hat\Upsilon(J_{n-1})\bigr)_+,\qquad\beta_{n,j}=e^{𝖲_n(j)},\qquad g_n=1\qquad(n\ge0),
```

(x)<sub>+</sub> = max(x,0). Then log(1+J<sub>n</sub>) ≤ c<sub>2</sub>m<sub>n</sub>, and with κ̃<sub>j</sub> = κ<sub>j</sub>/(2j) as in (2.1)

```math
J_n\le2^{m_n/1000},\qquad\tilde\kappa_j\ge\tfrac12c_0e^{-\hat\Upsilon(j)}\ge\tfrac12c_02^{-m_n/1000}\ \text{ for }j\le J_n.\qquad\text{(C.3)}
```

β<sub>n,j</sub> ≥ 1 is nondecreasing in j and nonincreasing in n, and β<sub>n,j</sub> = 1 for j ≤ J<sub>n−1</sub>. As Υ̂(J<sub>n</sub>)−Υ̂(J<sub>n−1</sub>) = ¾c<sub>2</sub>m<sub>n</sub>, the numbers 𝖽<sub>n</sub>(j) = log(β<sub>n,j</sub>/β<sub>n+1,j</sub>) = min{𝖲<sub>n</sub>(j),¾ℓc<sub>2</sub>m<sub>n</sub>} satisfy

```math
0\le𝖽_n(j)\le\bar{𝖽}_n:=\frac{\log2}{5s}\,m_n\quad(j\ge1),\qquad𝖽_n(j)=\bar{𝖽}_n\quad(j\ge J_n).\qquad\text{(C.4)}
```

The classes c<sub>n</sub>(l), the boxes, the norms of level n, the n-admissible vectors and the bad classes are defined as in Section 4.4 with the new numbers and weights.

*Types.* A monomial e<sub>μ</sub>, μ = (l,m) ≠ (0,0), is now called of type R at level n if l ≠ 0 and a<sub>n</sub>(μ) = ∑<sub>j>J<sub>n</sub></sub> d<sub>j</sub>(μ) ≤ 2, or if e<sub>μ</sub> is one of the y<sub>j</sub>. Otherwise it is of type Q; so then l ≠ 0 and a<sub>n</sub>(μ) ≥ 3, or l = 0 and |m| ≥ 2.

*Actions.* We assume that for all n ≥ 0

```math
I_j^{1/2}\beta_{n,j}\le\sqrt2\,I_i^{1/2}\beta_{n,i}\qquad(i,j\in\Lambda,\ i\le j).\qquad\text{(C.5)}
```

**Theorem 2′.** *There is an absolute constant m<sub>\*</sub> with the following property. Let m<sub>0</sub> ≥ m<sub>\*</sub>, Λ = {1,…,N}, let I<sub>j</sub> > 0 satisfy (C.5), let B<sub>0</sub> be a box as in Section 4.4 with (4.9), and let H<sub>0</sub> be as in Theorem 2 with (H1) and (H2) (with the present weights and g<sub>0</sub> = 1). Then there is a Borel set G ⊂ B<sub>0</sub> with ℙ(G) ≥ 1−2<sup>−m<sub>0</sub>/2</sup>, such that for every v ∈ G there are ω and A<sub>k</sub> as in Theorem 2 with the properties (a), (c), (d), (e) and, in place of (b),*

*(b′) $`\displaystyle\sum_{l\inℤ^\Lambda}V_k(l)^s\,|A_{k,l}|^s\,e^{s|l|/2}\le2^{-m_0/300}`$ for all k ∈ Λ, where $`\displaystyle V_k(l)=\max\Bigl\{\beta_{0,k}^{-1},\max_{j\in\mathrm{supp}(l+𝐞_k)}\Bigl(\frac{I_k}{I_j}\Bigr)^{1/2}\Bigr\}`$.* (The maximum over the empty set is 0, so V<sub>k</sub>(−𝐞<sub>k</sub>) = β<sub>0,k</sub><sup>−1</sup>. The same convention is used for V<sub>n,k</sub>(0) and 𝖵<sub>j</sub>(0) below.)

*Proof.* We go through the proof of Theorem 2. Sections 4.1–4.3 hold for arbitrary weights β<sub>j</sub> ≥ 1. In Section 4.4 the numbers J<sub>n</sub> are used only through (4.9), J<sub>n</sub> ≤ J<sub>n+1</sub> and J<sub>n</sub> → ∞; so Lemma 4.6 does not change.

*Section 4.6.* We use the new types; E<sup>Z</sup> consists of the monomials y<sub>j</sub>, E<sup>good</sup> and E<sup>bad</sup> of those with l ≠ 0, a<sub>n</sub>(μ) ≤ 2, whatever |m| is, and E<sup>Q</sup> of those of type Q. If l ≠ 0 and a<sub>n</sub>(μ) ≤ 2, then l is n-admissible. By (4.3) $`\{𝒩,e_\mu\}=-\mathrm i(l\cdot\omega)e_\mu`$ for every μ = (l,m), so {𝒩,F<sub>i</sub>} = −Y<sub>i</sub>. That |m| ≤ 1 for the monomials of type R was not used in Section 4.6. All formulas and estimates up to (4.16) hold without change.

*Section 4.7.* The monomials of B<sup>bad</sup> and Y<sub>200</sub> have l ≠ 0 and a<sub>n+1</sub>(μ) ≤ a<sub>n</sub>(μ) ≤ 2; they belong to R<sub>n+1</sub>. Lemma 4.7 is replaced by the following lemma.

**Lemma C.1.** *Let m<sub>0</sub> be large, let E be a series with coefficients in C<sup>1</sup>(B<sub>n+1</sub>), let E<sub>\*</sub> be the part of E which consists of the monomials with l = 0, and E<sub>a</sub> the part which consists of the monomials with l ≠ 0 and a<sub>n</sub>(μ) = a. For σ<sub>n+1</sub> ≤ σ″ ≤ 1*

```math
\bigl\|[\![E_*]\!]_{n+1,\sigma_{n+1}}\bigr\|\le\bigl\|[\![E_*]\!]'_{n,\sigma''}\bigr\|,\qquad\bigl\|[\![E_a]\!]_{n+1,\sigma_{n+1}}\bigr\|\le\Theta_a\bigl\|[\![E_a]\!]'_{n,\sigma''}\bigr\|,
```

*with Θ<sub>a</sub> ≤ 2<sup>0.205m<sub>n</sub></sup> for a ≤ 2 and ∑<sub>a≥3</sub> Θ<sub>a</sub> ≤ 2<sup>−0.18m<sub>n</sub></sup>. (As in Lemma 4.7 the factor ρ<sub>n</sub><sup>|m|−1</sup> is not included.)*

*Proof.* The coefficient norms are the same on both sides. In the row k of (4.6) and for a monomial μ with k ∈ supp μ the quotient of the weights of the levels n+1 and n is at most

```math
\exp\Bigl(2s\,𝖽_n(k)-s\sum_jd_j(\mu)\,𝖽_n(j)\Bigr).
```

Since d<sub>k</sub>(μ) ≥ 1, this is at most $`e^{s\bar{𝖽}_n}=2^{m_n/5}`$ by (C.4). If l = 0, then d<sub>k</sub>(μ) = 2m<sub>k</sub> ≥ 2, and it is at most 1. If a<sub>n</sub>(μ) = a ≥ 3, then $`\sum_jd_j(\mu)𝖽_n(j)\ge a\bar{𝖽}_n`$, and it is at most $`e^{-s(a-2)\bar{𝖽}_n}=2^{-(a-2)m_n/5}`$.

The monomials with l = 0 belong to the class 0 at both levels. For l ≠ 0 the number ν<sub>a</sub>(c) of the classes of level n+1 in a class c of level n, which contain monomials with a<sub>n</sub>(μ) = a, is estimated as in the proof of Lemma 4.7: ν<sub>a</sub>(c) ≤ J<sub>n+1</sub>+1 ≤ 2·2<sup>0.004m<sub>n</sub></sup> for a ≤ 2, and ν<sub>a</sub>(c) ≤ (2J<sub>n+1</sub>+1)<sup>a</sup> ≤ (3·2<sup>0.004m<sub>n</sub></sup>)<sup>a</sup> in general. So Θ<sub>a</sub> ≤ 2·2<sup>0.204m<sub>n</sub></sup> for a ≤ 2, and $`\sum_{a\ge3}\Theta_a\le\sum_{a\ge3}(3\cdot2^{0.004m_n})^a2^{-(a-2)m_n/5}\le2^{-0.18m_n}`$. ∎

Q′ consists of monomials with l = 0, |m| ≥ 2, for which (ρ<sub>n</sub><sup>|m|−1</sup>)<sup>s</sup> ≤ 2<sup>−0.1m<sub>n</sub></sup>, and of monomials with l ≠ 0, a<sub>n</sub>(μ) ≥ 3, for which (ρ<sub>n</sub><sup>|m|−1</sup>)<sup>s</sup> ≤ 2<sup>0.1m<sub>n</sub></sup>. By Lemma C.1 and (4.15) the norm of ρ<sub>n</sub><sup>−1</sup>Q′ at the level n+1 is at most

```math
\bigl(2^{-0.1m_n}+2^{0.1m_n}2^{-0.18m_n}\bigr)\cdot2\epsilon_n\le2^{-0.07m_n}\le\tfrac14\epsilon_{n+1}.
```

The contribution of ρ<sub>n</sub><sup>−1</sup>Y<sub>200</sub> is at most 3·2<sup>(0.1+0.205−1.2)m<sub>n</sub></sup> ϵ<sub>n</sub> ≤ ¼ϵ<sub>n+1</sub>, and for ρ<sub>n</sub><sup>−1</sup>B<sup>bad</sup> we get 3·2<sup>0.305m<sub>n</sub></sup>(S<sub>1</sub>+S<sub>2</sub>) with S<sub>1</sub>, S<sub>2</sub> as in Section 4.7 and S<sub>2</sub> ≤ 2<sup>−m<sub>n</sub></sup>.

*Section 4.8.* As before 𝔼(S<sub>1</sub> | 𝔉<sub>n</sub>) ≤ 64·2<sup>−0.95m<sub>n</sub></sup> on G<sub>n</sub>. By Markov's inequality 3·2<sup>0.305m<sub>n</sub></sup>(S<sub>1</sub>+S<sub>2</sub>) ≤ ¼ϵ<sub>n+1</sub> outside a set of conditional probability at most 2<sup>−0.6m<sub>n</sub></sup>, because 0.305−0.95+0.04 < −0.6. So ℙ(G<sub>n</sub>∖G<sub>n+1</sub>) ≤ 2<sup>−0.6m<sub>n</sub></sup> and ℙ(B<sub>0</sub>∖G) ≤ 2<sup>−m<sub>0</sub>/2</sup>.

*Section 4.9.* Let v ∈ G be fixed. Let [·]<sup>•</sup><sub>n,σ</sub> and [[·]]<sup>•</sup><sub>n,σ</sub> be the norms of Section 4.2 for series with numerical coefficients, with the weights β<sub>j</sub> = β<sub>n,j</sub>, ϰ<sub>j</sub> = 1, and with 𝒞 = {0}, g = 1; the scale is ς<sub>n</sub>. Lemmas 4.1–4.5 hold for these norms (they are numbers now, and the convolution is the product). The domain is $`𝒟_{n,\sigma}=\{|z_j|,|\bar z_j|\le e^\sigma\beta_{n,j},\,|y_j|\le e^{2\sigma}\beta_{n,j}^2\}`$. Obviously [[G]]<sup>•</sup><sub>n,σ</sub> ≤ ‖[[G]]<sub>n,σ</sub>‖, and the same for [[·]]′. So Lemma 4.8 is not needed, and we get as in Section 4.9 for the map Φ<sub>n</sub> defined there

```math
[\Phi_n-\mathrm{id}]^\bullet_{n,\sigma_{n+1}+\delta_n}\le f_n:=2^{-0.005m_n}.\qquad\text{(C.6)}
```

As β<sub>n+1,j</sub> ≤ β<sub>n,j</sub> and ς<sub>n+1</sub> ≤ ς<sub>n</sub>, the set 𝒟<sub>n+1,σ</sub> of the level n+1 is contained in the set 𝒟<sub>n,σ</sub> of the level n (as sets of points (z,z̄)), and Φ<sub>n</sub> maps 𝒟<sub>n+1,σ<sub>n+1</sub></sub> into 𝒟<sub>n,σ<sub>n+1</sub>+δ<sub>n</sub></sub> ⊂ 𝒟<sub>n,σ<sub>n</sub></sub>. Hence Ψ<sub>n</sub> = Φ<sub>0</sub>∘…∘Φ<sub>n−1</sub> is defined on 𝒟<sub>n,σ<sub>n</sub></sub>, with values in 𝒟<sub>0,σ<sub>1</sub>+δ<sub>0</sub></sub> (for n ≥ 1).

*A norm for Ψ<sub>n</sub>.* The components of Ψ<sub>n</sub> belong to the level 0, its arguments to the level n. For families A = (A<sub>x</sub>), x ∈ {z<sub>k</sub>,z̄<sub>k</sub>: k ∈ Λ}, of series in the monomials of the level n let

```math
N_{n,\sigma}(A)=\sup_x\sum_\mu V_{n,k}(\mu)^s\,|A_{x,\mu}|^s\,w_{n,\sigma}(\mu)\ \ (k=k(x)),\qquad V_{n,k}(\mu)=\max\Bigl\{\beta_{0,k}^{-1},\max_{j\in\mathrm{supp}\,\mu}\frac{I_k^{1/2}}{I_j^{1/2}\beta_{n,j}}\Bigr\},
```

w<sub>n,σ</sub>(μ) = ∏<sub>j</sub> (e<sup>σ</sup> β<sub>n,j</sub>)<sup>sd<sub>j</sub>(μ)</sup>.

**Lemma C.2.** *(a) V<sub>n,k</sub>(μ) ≤ √2 β<sub>n,k</sub><sup>−1</sup>W<sub>k</sub>(μ)<sup>1/s</sup>.*

*(b) If i ∈ supp μ and j ∈ supp ν, then $`I_k^{1/2}/(I_j^{1/2}\beta_{n,j})\le\sqrt2\,V_{n,k}(\mu)\,W_i(\nu)^{1/s}`$.*

*(c) V<sub>n+1,k</sub>(μ)<sup>s</sup> w<sub>n+1,σ</sub>(μ) ≤ V<sub>n,k</sub>(μ)<sup>s</sup> w<sub>n,σ</sub>(μ).*

*(d) Let 0 < δ ≤ 1, ½ ≤ σ, σ+δ ≤ 1, and let u = (u<sub>x</sub>)<sub>x∈𝒳</sub> be a family with [u]<sup>•</sup><sub>n,σ</sub> ≤ ¼sδ. Then $`N_{n,\sigma}\bigl(A\circ(\mathrm{id}+u)-A\bigr)\le\frac4{s\delta}[u]_{n,\sigma}^\bullet N_{n,\sigma+\delta}(A)`$.*

*Proof.* For all i, j ∈ Λ we have

```math
\frac{I_i^{1/2}\beta_{n,i}}{I_j^{1/2}\beta_{n,j}}\le\sqrt2\max\Bigl\{1,\Bigl(\frac{I_i}{I_j}\Bigr)^{1/2}\Bigr\},
```

for i ≤ j because of β<sub>n,i</sub> ≤ β<sub>n,j</sub>, and for i > j by (C.5). For i = k, j ∈ supp μ, together with β<sub>n,k</sub> ≤ β<sub>0,k</sub>, this gives (a). For i ∈ supp μ, j ∈ supp ν the left side is at most √2 W<sub>i</sub>(ν)<sup>1/s</sup>, and I<sub>k</sub><sup>1/2</sup>/(I<sub>i</sub><sup>1/2</sup> β<sub>n,i</sub>) ≤ V<sub>n,k</sub>(μ). The product of these two inequalities is (b). (c) The numbers β<sub>n,j</sub> do not increase with n, and for j ∈ supp μ β<sub>n,j</sub><sup>−1</sup> ∏<sub>i</sub> β<sub>n,i</sub><sup>d<sub>i</sub>(μ)</sup> is a product of nonnegative powers of them.

(d) We repeat the proof of Lemma 4.3 for w = A, with V<sub>n,k</sub>(μ)<sup>s</sup> in place of β<sub>k</sub><sup>−sd<sub>x</sub></sup> W<sub>k</sub>(μ) in the rows of A. Consider a term in which the factors x<sub>1</sub>, …, x<sub>q</sub> of e<sub>μ</sub>, at the sites k<sub>1</sub>, …, k<sub>q</sub> ∈ supp μ, are replaced by monomials e<sub>ν<sub>1</sub></sub>, …, e<sub>ν<sub>q</sub></sub> of u<sub>x<sub>1</sub></sub>, …, u<sub>x<sub>q</sub></sub>. The monomials of its expansion have their supports in supp μ∪⋃<sub>i</sub> supp ν<sub>i</sub>, so by (b) their V<sub>n,k</sub> is at most V<sub>n,k</sub>(μ) ∏<sub>i</sub> √2 W<sub>k<sub>i</sub></sub>(ν<sub>i</sub>)<sup>1/s</sup>. This replaces (4.5). The rest of the proof is the same and gives the bound ∑<sub>q≥1</sub> (2<sup>s/2</sup>(sδ)<sup>−1</sup>[u]<sup>•</sup><sub>n,σ</sub>)<sup>q</sup> N<sub>n,σ+δ</sub>(A), a geometric series whose quotient is at most ½. ∎

As in Section 4.9 write x∘Ψ<sub>n</sub> = x+A<sub>x</sub><sup>(n)</sup> for x ∈ {z<sub>k</sub>,z̄<sub>k</sub>}, so A<sup>(0)</sup> = 0 and

```math
A^{(n+1)}=(\Phi_n-\mathrm{id})+A^{(n)}\circ\Phi_n,
```

rewritten in the variables of level n+1, which multiplies the coefficients by ρ<sub>n</sub><sup>|m|</sup> ≤ 1. By Lemma C.2(a) and (C.6) N<sub>n,σ<sub>n+1</sub></sub>(Φ<sub>n</sub>−id) ≤ 2f<sub>n</sub>. With Lemma C.2(c) and (d) we obtain

```math
N_{n+1,\sigma_{n+1}}(A^{(n+1)})\le2f_n+\bigl(1+Cf_n/\delta_n\bigr)N_{n,\sigma_n}(A^{(n)}),\qquad\text{hence}\quad N_{n,\sigma_n}(A^{(n)})\le5\sum_{i< n}f_i\le2^{-0.004m_0}.\qquad\text{(C.7)}
```

In the same way N<sub>n+1,σ<sub>n+1</sub></sub>(A<sup>(n+1)</sup>−A<sup>(n)</sup>) ≤ 2f<sub>n</sub>+Cf<sub>n</sub>/δ<sub>n</sub>, where A<sup>(n)</sup> is rewritten in the variables of level n+1.

*The limit n → ∞.* N is fixed. There is n<sub>N</sub> such that J<sub>n−1</sub> ≥ N, i.e. β<sub>n,j</sub> = 1 for all j ∈ Λ, if n ≥ n<sub>N</sub>. For these n the norms [·]<sup>•</sup><sub>n,σ</sub>, [[·]]<sup>•</sup><sub>n,σ</sub> are the norms [·]<sup>∘</sup><sub>σ</sub>, [[·]]<sup>∘</sup><sub>σ</sub> of Section 4.9. Let $`𝐊_n(\theta)=\Psi_n(z=e^{\mathrm i\theta},\bar z=e^{-\mathrm i\theta})`$ and A<sub>k,l</sub><sup>(n)</sup> be as there; A<sub>k,l</sub><sup>(n)</sup> is the coefficient of A<sub>z<sub>k</sub></sub><sup>(n)</sup> at μ = (l+𝐞<sub>k</sub>,0), and for n ≥ n<sub>N</sub> we have V<sub>n,k</sub>(μ) = V<sub>k</sub>(l) for this μ. By (C.7) and |l| ≤ |l+𝐞<sub>k</sub>|+1 the left side of (b′), with A<sup>(n)</sup> in place of A, is at most e<sup>s/2</sup> 2<sup>−0.004m<sub>0</sub></sup> ≤ 2<sup>−m<sub>0</sub>/300</sup> for n ≥ n<sub>N</sub>. The bound for the differences shows that 𝐊<sub>n</sub> converges uniformly on {|Im θ<sub>j</sub>| ≤ ½} (here V<sub>k</sub>(l) ≥ min<sub>j</sub> β<sub>0,j</sub><sup>−1</sup> > 0 is sufficient, since N is fixed), and (b′) follows. The proofs of (a), (c), (d), (e) in Section 4.9 deal with the limit n → ∞ for fixed N, with Lemma 4.6(b), and with exactness. They hold here, if in the proof of (a) we consider only n ≥ n<sub>N</sub>. (There the Lipschitz constant of A<sub>x</sub><sup>(n)</sup> on 𝒟<sup>∘</sup><sub>1/2</sub> is bounded independently of n by (C.7), and the values of Ψ<sub>n</sub> lie in the compact set 𝒟<sub>0,σ<sub>1</sub>+δ<sub>0</sub></sub>, on which the vector field of H<sub>0</sub> is continuous by (H2) and Lemma 4.2.) ∎

### C.3 The normal form for a longer time

**Lemma C.3.** *Let 𝖳 ≥ 1. Proposition 3.1 remains true if ε<sub>1</sub> is replaced by a number ε<sub>1</sub>(𝖳) > 0, e<sup>−6</sup> and e<sup>−7</sup> by e<sup>−6𝖳</sup> and e<sup>−6𝖳−1</sup>, and e<sup>|p(γ)|/4</sup> by e<sup>𝖳|p(γ)|/4</sup>. Moreover, let R = e<sup>−6𝖳−1</sup> ρ, and let n<sub>1</sub>(γ) be the largest element of supp γ. Then for k ≤ N*

```math
\sum_\gamma\|\xi_{k,\gamma}\|_{(0)}\max\Bigl\{1,\frac{n_1(\gamma)}k\Bigr\}^{3/2}R^{|\gamma|}\,\Pi(\gamma)^{-3/2}\le C(𝖳)\,\rho\,\varepsilon\,k^{-3/2}.\qquad\text{(C.8)}
```

*Proof.* We consider (3.5) for 0 ≤ t ≤ 𝖳, with the same weights w<sub>γ</sub>(t) = (e<sup>−6t</sup> ρ)<sup>|γ|−2</sup> e<sup>t|p(γ)|/4</sup>. The inequality (3.7) and its proof are correct for all 0 ≤ s ≤ t, and ∫<sub>0</sub><sup>t</sup> e<sup>−(t−s)|γ|</sup> ds ≤ |γ|<sup>−1</sup> for all t. So the estimates of Section 3.2 hold with sup<sub>0≤t≤𝖳</sub>, and for t = 𝖳 we get (3.3) in the new form. In Section 3.3 we put r<sub>0</sub> = e<sup>−6𝖳</sup> ρ, R = e<sup>−1</sup>r<sub>0</sub> and solve x(τ) = id + ∫<sub>τ</sub><sup>𝖳</sup> X<sub>F(t)</sub>(x(t))dt, 0 ≤ τ ≤ 𝖳. The bounds for η get an additional factor 𝖳; so ε has to be small depending on 𝖳, and 2ε𝖳r<sub>0</sub> ≤ ρε gives (3.4).

For (C.8) let Λ<sub>k</sub>(γ) = max{1,n<sub>1</sub>(γ)/k}<sup>3/2</sup> and |f|<sub>R,k</sub> = ∑<sub>γ</sub> ‖f<sub>γ</sub>‖<sub>(0)</sub> Λ<sub>k</sub>(γ)R<sup>|γ|</sup> Π(γ)<sup>−3/2</sup>. If in a monomial q<sup>γ</sup> some of the factors q<sub>l</sub>, q̄<sub>l</sub> are replaced by monomials q<sup>ν<sub>l</sub></sup>, then Λ<sub>k</sub> of the result is at most Λ<sub>k</sub>(γ) ∏<sub>l</sub> Λ<sub>l</sub>(ν<sub>l</sub>), because n<sub>1</sub>(ν<sub>l</sub>)/k = (n<sub>1</sub>(ν<sub>l</sub>)/l)·(l/k). Let r<sub>1</sub> = e<sup>−1/2</sup> r<sub>0</sub> > R. If η is a family with |q<sub>l</sub>+η<sub>l</sub>|<sub>R,l</sub>, |q̄<sub>l</sub>+η̄<sub>l</sub>|<sub>R,l</sub> ≤ r<sub>1</sub>l<sup>−3/2</sup> for all l, then it follows that

```math
\bigl|X_k(t)\circ(\mathrm{id}+\eta)\bigr|_{R,k}\le\sum_\gamma d_k(\gamma)\,\|F_\gamma(t)\|_{(0)}\,\Lambda_k(\gamma)\,r_1^{|\gamma|-1}\,\Pi(\gamma)^{-3/2}k^{3/2}.
```

Here Λ<sub>k</sub>(γ) ≤ 1 + ∑<sub>i∈supp γ,i>k</sub> (i/k)<sup>3/2</sup>, d<sub>k</sub>(γ)(r<sub>1</sub>/r<sub>0</sub>)<sup>|γ|−2</sup> ≤ C and ‖F<sub>γ</sub>‖<sub>(0)</sub> ≤ ‖P<sub>γ</sub>‖<sub>(0)</sub>. By (3.3) for the norm ‖·‖<sub>(0)</sub> at the time t, used for the row k and for all the rows i > k, the right hand side is at most

```math
C\varepsilon r_0\Bigl(k^{3/2}k^{-4}+\sum_{i>k}\Bigl(\frac ik\Bigr)^{3/2}k^{3/2}i^{-4}\Bigr)\le C\varepsilon r_0k^{-3/2}.
```

As |q<sub>l</sub>|<sub>R,l</sub> = Rl<sup>−3/2</sup>, for small ε the iterates η<sup>(0)</sup> = 0, η<sup>(ν+1)</sup>(τ) = ∫<sub>τ</sub><sup>𝖳</sup> X<sub>F(t)</sub>∘(id+η<sup>(ν)</sup>(t))dt satisfy |η<sub>k</sub><sup>(ν)</sup>|<sub>R,k</sub> ≤ C𝖳εr<sub>0</sub>k<sup>−3/2</sup> ≤ (r<sub>1</sub>−R)k<sup>−3/2</sup> for all ν. Each coefficient of η<sup>(ν)</sup> does not depend on ν for large ν, since X<sub>F(t)</sub> contains only monomials of degree ≥ 3. So the limit η, which is the solution of the integral equation, has the same bound, and ξ = η(0). ∎

### C.4 Proof of Theorem 5

*Preparations.* Let $`𝗁(x)=r\Upsilon(x)+\frac M2\log x`$ for x ≥ 1 and 𝖡 = M/2−ℓ. So ½e<sup>−2𝗁(j)</sup> ≤ I<sub>j</sub> ≤ e<sup>−2𝗁(j)</sup>, and r ≥ 2ℓ, M/2−2ℓ ≥ 2·10<sup>5</sup>, 𝖡 ≥ 6·10<sup>5</sup>. For 1 ≤ i ≤ j and n ≥ 0

```math
0\le𝖲_n(j)-𝖲_n(i)\le\ell\bigl(\hat\Upsilon(j)-\hat\Upsilon(i)\bigr)\le\ell\bigl(\Upsilon(j)-\Upsilon(i)\bigr)+\ell\log\tfrac ji,\qquad\text{(C.9)}
```

hence 𝗁−𝖲<sub>n</sub> is nondecreasing, and $`I_j^{1/2}\beta_{n,j}\le e^{-𝗁(j)+𝖲_n(j)}\le e^{-𝗁(i)+𝖲_n(i)}\le\sqrt2\,I_i^{1/2}\beta_{n,i}`$. This is (C.5). Moreover, since 𝖲<sub>0</sub>(j) ≤ ℓΥ̂(j),

```math
I_j^{1/2}\beta_{0,j}\le(1+j)^\ell j^{-M/2}e^{-(r-\ell)\Upsilon(j)}\le2^\ell j^{-𝖡}e^{-\frac12r\Upsilon(j)}.\qquad\text{(C.10)}
```

We put 𝖳 = 4(rΥ(1)+M) and choose r<sub>0</sub>, depending on M only, so large that

```math
r_0\ge8^{1/s}e^{1+M/2},\qquad R=e^{-1}r_0\ge2C_6,\quad C_6:=2^{\ell+2};\qquad\rho=e^{6𝖳}r_0,\quad R_1=\tfrac12R .
```

Sections 2.1 and 2.2 do not depend on the lower bound for κ<sub>i</sub>. By Lemma 2.2, for |μ| small Lemma C.3 can be applied to (5.2) with ε = C|μ|. Constants C depend on Υ, c<sub>0</sub>, r, M, p<sub>max</sub> from now on. The coordinates (5.3), the scale and the boxes are those of Section 5.1. By (C.3) $`\tau_j\ge\min(\tilde\kappa_j,\frac122^{-m_0})\ge\frac122^{-m_n}`$ for j ≤ J<sub>n</sub>, if m<sub>0</sub> is large depending on c<sub>0</sub>; this is (4.9).

**Lemma C.4.** *For every integer m<sub>0</sub> ≥ 300 and on each of the boxes ‖[[ς<sub>0</sub><sup>−1</sup>P′]]<sub>0,1</sub>‖ ≤ C<sub>2</sub> 2<sup>m<sub>0</sub>/1000</sup> ς<sub>0</sub><sup>−s</sup>|μ|<sup>s</sup>, where C<sub>2</sub> does not depend on N and m<sub>0</sub>.*

*Proof.* We follow the proof of Lemma 5.1 and use its notation, with q = |γ| for the degree. We have I<sub>k</sub><sup>−1</sup> ≤ 2e<sup>2𝗁(k)</sup>, W<sub>k</sub>(supp γ)<sup>1/s</sup> ≤ 2e<sup>𝗁(n<sub>1</sub>)−𝗁(k)</sup> and ∏<sub>j</sub> I<sub>j</sub><sup>d<sub>j</sub>/2</sup> ≤ e<sup>−∑<sub>i</sub> 𝗁(n<sub>i</sub>)</sup>. With (3.3) in the form of Lemma C.3

```math
T_{k,\gamma}\le C|\mu|\,r_0^2\Bigl(\frac e{r_0}\Bigr)^qe^{-𝖳|p|/4}\,k^{-3}\prod_in_i^{3/2}\,e^{𝖤},\qquad𝖤=𝗁(k)-\sum_{i\ge2}𝗁(n_i)+\sum_{i\ge1}𝖲_0(n_i)-2𝖲_0(k).
```

Let 𝗎 = 𝗁−𝖲<sub>0</sub>. Then

```math
𝖤=-\bigl[(𝗁-2𝖲_0)(n_1)-(𝗁-2𝖲_0)(k)\bigr]+𝗎(n_1)-\sum_{i\ge2}𝗎(n_i).
```

By (C.9) and r ≥ 2ℓ the bracket is at least $`(\frac M2-2\ell)\log\frac{n_1}k`$. Since 𝖲<sub>0</sub>(x) = ℓΥ̂(x) − ℓ min{Υ̂(x),Υ̂(J<sub>−1</sub>)}, we have 𝗎 = 𝗎<sub>1</sub>+𝗎<sub>2</sub> with

```math
𝗎_1(x)=(r-\ell)\Upsilon(x)+\ell\min\{\hat\Upsilon(x),\hat\Upsilon(J_{-1})\},\qquad𝗎_2(x)=\tfrac M2\log x-\ell\log(1+x).
```

𝗎<sub>1</sub> is concave and nondecreasing on [0,∞) with 𝗎<sub>1</sub>(0) = 0. Hence it is subadditive, and 𝗎<sub>1</sub>(x) ≤ x 𝗎<sub>1</sub>(1) ≤ (rΥ(1)+ℓ)x for x ≥ 1. As n<sub>1</sub> ≤ |p| + ∑<sub>i≥2</sub> n<sub>i</sub>, we get 𝗎<sub>1</sub>(n<sub>1</sub>) ≤ ∑<sub>i≥2</sub> 𝗎<sub>1</sub>(n<sub>i</sub>) + (rΥ(1)+ℓ)|p|. *This is the place where the concavity of Υ is used.* For x ≥ 1 we have 𝖡 log x − ℓ ≤ 𝗎<sub>2</sub>(x) ≤ 𝖡 log x, and n<sub>1</sub> ≤ (|p|+q)n<sub>2</sub>, log(|p|+q) ≤ |p|+q; so $`𝗎_2(n_1)-\sum_{i\ge2}𝗎_2(n_i)\le𝖡(|p|+q)+\ell q-𝖡\sum_{i\ge3}\log n_i`$. As 𝖡+ℓ = M/2, together

```math
𝖤\le-\bigl(\tfrac M2-2\ell\bigr)\log\frac{n_1}k+\bigl(r\Upsilon(1)+\tfrac M2\bigr)|p|+\tfrac M2q-𝖡\sum_{i\ge3}\log n_i .
```

With k<sup>−3</sup>n<sub>1</sub><sup>3/2</sup> n<sub>2</sub><sup>3/2</sup> ≤ (n<sub>1</sub>/k)<sup>3</sup> and the choice of 𝖳 it follows that

```math
T_{k,\gamma}\le C|\mu|\,\Bigl(\frac{e^{1+M/2}}{r_0}\Bigr)^qe^{-|p|}\Bigl(\frac k{n_1}\Bigr)^{\frac M2-2\ell-3}\prod_{i\ge3}n_i^{-𝖡+\frac32},
```

and (5.4) holds by the choice of r<sub>0</sub> and because s(M/2−2ℓ−3) ≥ 2, s(𝖡−3/2) ≥ 4. Steps 2 and 3 of the proof of Lemma 5.1 do not change; there g<sub>0</sub> = 1 now, and the γ of a family belong to at most J<sub>0</sub>+1 ≤ 2·2<sup>m<sub>0</sub>/1000</sup> classes. ∎

m<sub>0</sub> is chosen as in (5.5) with c′ = 1/1000, and (5.6) holds. By (C.5), Lemma 2.1(a) and Lemma C.4 Theorem 2′ can be applied on every box B<sub>0</sub>. The sets 𝒢<sub>N</sub>′ and 𝒢<sub>N</sub> are defined as in Section 5.2, with the present numbers J<sub>n</sub>.

*The tori.* Let v ∈ 𝒢<sub>N</sub>, let A<sub>j</sub> be the functions of Theorem 2′, and let $`𝐪_j'=I_j^{1/2}e^{-\mathrm i\theta_j}(1+\overline{A_j})`$, 𝐪 = Ξ(𝐪′) as in (5.8). The Fourier coefficient of 𝐪<sub>j</sub>′ at λ = −(l+𝐞<sub>j</sub>) is $`I_j^{1/2}(\delta_{l,0}+\overline{A_{j,l}})`$, and supp λ = supp(l+𝐞<sub>j</sub>). So (b′), ∑<sub>l</sub> x<sub>l</sub> ≤ (∑<sub>l</sub> x<sub>l</sub><sup>s</sup>)<sup>1/s</sup> and (5.6) give, as in (5.9),

```math
\sum_\lambda𝖵_j(\lambda)\,\bigl|𝐪'_{j,\lambda}-I_j^{1/2}\delta_{\lambda,-𝐞_j}\bigr|\,e^{|\lambda|/2}\le C|\mu|^{1/15}I_j^{1/2},\qquad𝖵_j(\lambda)=\max\Bigl\{\beta_{0,j}^{-1},\max_{i\in\mathrm{supp}\,\lambda}\Bigl(\frac{I_j}{I_i}\Bigr)^{1/2}\Bigr\}.\qquad\text{(C.11)}
```

*Proposition 5.2 holds for these tori, with |𝐪<sub>j</sub>′|<sub>𝔴</sub> ≤ C<sub>6</sub>j<sup>−5/2</sup> in place of the first estimate in (b).* Indeed:

* (b) Let λ ≠ 0 and i = max supp λ. If i ≤ j, then i ≤ jβ<sub>0,j</sub> 𝖵<sub>j</sub>(λ). If i > j, then 𝖵<sub>j</sub>(λ) ≥ (I<sub>j</sub>/I<sub>i</sub>)<sup>1/2</sup> ≥ 2<sup>−1/2</sup>(i/j)<sup>M/2</sup> ≥ i/(2j). So 𝔴(λ) ≤ 2jβ<sub>0,j</sub> 𝖵<sub>j</sub>(λ)e<sup>|λ|/2</sup> in both cases, and also for λ = 0. By (C.11) and (C.10) $`|𝐪'_j|_{𝔴}\le I_j^{1/2}\bigl(e^{1/2}j+C|\mu|^{1/15}j\beta_{0,j}\bigr)\le2j\,I_j^{1/2}\beta_{0,j}\le2^{\ell+1}j^{1-𝖡}\le C_6j^{-5/2}`$ for |μ| small. As R ≥ 2C<sub>6</sub>, (3.4) gives |𝐪<sub>j</sub>−𝐪<sub>j</sub>′|<sub>𝔴</sub> ≤ C|μ|j<sup>−5/2</sup>.
* (a) does not change.
* (c) If supp λ ⊄ {1,…,j−1}, then there is i ∈ supp λ with i ≥ j, so I<sub>i</sub> ≤ 2I<sub>j</sub> and 𝖵<sub>k</sub>(λ) ≥ (I<sub>k</sub>/(2I<sub>j</sub>))<sup>1/2</sup> for every k. By (C.11) the sum of |𝐪′<sub>k,λ</sub> − I<sub>k</sub><sup>1/2</sup> δ<sub>λ,−𝐞<sub>k</sub></sub>| over these λ is at most C|μ|<sup>1/15</sup> I<sub>j</sub><sup>1/2</sup>. For k = j this shows that the left side of (c) with 𝐪′ in place of 𝐪 is at most C|μ|<sup>1/15</sup> I<sub>j</sub><sup>1/2</sup>. The vector −𝐞<sub>k</sub> is among these λ only if k ≥ j, and then I<sub>k</sub> ≤ 2I<sub>j</sub>; so |𝐪′<sub>k</sub>|<sub>[j]</sub> ≤ 2I<sub>j</sub><sup>1/2</sup> for all k. With |𝐪′<sub>i</sub>|<sub>1</sub> ≤ C<sub>6</sub>i<sup>−3/2</sup> it follows that

```math
|𝐪'^\gamma|_{[j]}\le|\gamma|\cdot2I_j^{1/2}\,C_6^{|\gamma|}\,\Pi(\gamma)^{-3/2}\max_{i\in\mathrm{supp}\,\gamma}i^{3/2}\le2I_j^{1/2}j^{3/2}\,(2C_6)^{|\gamma|}\,\Pi(\gamma)^{-3/2}\max\Bigl\{1,\frac{n_1(\gamma)}j\Bigr\}^{3/2}.
```

  As 2C<sub>6</sub> ≤ R, (C.8) gives $`|\xi_j(𝐪',\overline{𝐪'})|_{[j]}\le C|\mu|I_j^{1/2}`$, which is (5.11).
* (d) does not change; the values of 𝐪′ lie in the polydisc {|q<sub>j</sub>| ≤ Rj<sup>−3/2</sup>}.

*The limit N → ∞.* Sections 6.1–6.3 use only Proposition 5.2 and the estimate $`|𝐪_j^{(N)}-I_j^{1/2}e^{-\mathrm i\theta_j}|\le C|\mu|^{1/15}j^{-5/2}`$, which follows from (C.11), (C.10) and (b). So (i)–(v) hold. In Section 6.4 Lemma 6.1 holds for the map of Lemma C.3, with 𝔅<sub>R<sub>1</sub></sub> in place of 𝔅<sub>4</sub>, by the same proof (the time interval is [0,𝖳], and R = 2R<sub>1</sub>). By (b) and the diagonal argument of Section 6.1 we may assume that also the functions 𝐪′<sup>(N)</sup><sub>j</sub> and all their Fourier coefficients converge, uniformly on 𝕋<sup>ℕ</sup>, to 𝐪′<sub>j</sub> and its Fourier coefficients. The terms with |γ| > J or n<sub>1</sub>(γ) > J contribute at most C(2<sup>−J</sup>+J<sup>−1</sup>) to $`\xi_j^{(N)}(𝐪'^{(N)},\overline{𝐪'^{(N)}})`$, because |𝐪<sub>i</sub>′<sup>(N)</sup>| ≤ C<sub>6</sub>i<sup>−5/2</sup>. So 𝐪 = Ξ(𝐪′). (C.11) holds also in the limit, since m<sub>0</sub> and β<sub>0,j</sub> do not depend on N (Fatou). The first estimate in (C.2) follows from 𝖵<sub>j</sub>(λ) ≥ β<sub>0,j</sub><sup>−1</sup> and (C.10), as 𝖡 ≥ M/4. If supp λ ⊄ {1,…,j−1}, then there is i ∈ supp λ with i ≥ j, so I<sub>i</sub> ≤ 2I<sub>j</sub> and 𝖵<sub>j</sub>(λ) ≥ 2<sup>−1/2</sup>; this gives the second estimate. So (vi′) is proved.

*Different sequences give disjoint tori, and the corollaries.* The proof of Lemma 7.1 uses of the special form of the actions only that (6.3) holds and that |μ| is small. (The property (vi) is not used in the proof.) So Lemma 7.1 holds with (C.1) in place of (1.4), and the proofs of the corollaries do not change. Theorem 5 is proved. ∎

### C.5 Remarks

1. *Comparison of (vi) and (vi′).* In the situation of Theorems 1, 3 and 4 the estimate (5.9), which is preserved in the limit N → ∞, gives $`\sum_\lambda|𝐪'_{j,\lambda}-I_j^{1/2}\delta_{\lambda,-𝐞_j}|\le C|\mu|^{1/15}I_j^{1/2}`$, the sum over all λ. In (C.2) the terms which contain only the angles of the modes 1, …, j−1 are excluded from this estimate; for them there is only the first, weaker estimate.

2. *Comparison with Theorem 4.* If κ<sub>i</sub> ≥ c<sub>0</sub>e<sup>−ai<sup>θ′</sup></sup> and θ′ < θ < 1, then κ<sub>i</sub> ≥ c e<sup>−bi<sup>θ</sup></sup> for every b > 0 with some c > 0. So Theorem 5 gives actions j<sup>−M</sup> e<sup>−2𝔯j<sup>θ</sup></sup> with every 𝔯 > 0, as Theorem 4 does up to the factor j<sup>−M</sup>. But the statement (vi) of Theorem 4 on the normal form coordinates is stronger than (vi′).

3. *Large potentials.* Theorem 5 can be combined with Theorem 3: it holds for the potentials (A.1) with κ<sub>i</sub> ≥ c<sub>0</sub>e<sup>−Υ(i)</sup>, κ<sub>i</sub>′ ≥ 0, ∑<sub>i</sub> (κ<sub>i</sub>+κ<sub>i</sub>′) < ∞, under the conditions (P) and (ND), with constants which depend also on V<sub>1</sub>, (κ<sub>i</sub>), (κ<sub>i</sub>′). The changes are independent of each other. (The number m<sub>\*</sub> of Theorem 2′ then depends on C<sub>0</sub> and Υ, and m<sub>0</sub> has to be large depending also on J<sub>\*</sub> and (κ<sub>i</sub>′), because J<sub>0</sub> ≥ max(J<sub>\*</sub> + 1,8C<sub>0</sub>) and κ<sub>i</sub>′/(2i) > 2<sup>−m<sub>0</sub></sup> for i ∈ Λ<sub>\*</sub>′ are needed.) In Lemma C.3 "fast" and the number A are those of A.4, so that ρ = e<sup>A𝖳</sup> r<sub>0</sub>. In A.4 of the numbers J<sub>n</sub> only J<sub>n</sub> → ∞, J<sub>0</sub> ≥ J<sub>\*</sub> + 1, J<sub>0</sub> large and J<sub>n</sub> ≤ 2<sup>0.001m<sub>n</sub></sup> are used. In Section 4.8 the exponent becomes 0.305−0.94+0.04 < −0.55, which is sufficient.

4. *Fourier multipliers.* Corollary 3 has the following version: let the V<sub>j</sub> be independent and uniformly distributed on [−τ<sub>j</sub>,τ<sub>j</sub>], c<sub>0</sub>e<sup>−Υ(j)</sup> ≤ τ<sub>j</sub> ≤ 1/20. Then Theorem 5 holds for the equation with V\* in place of the potential. The proof is the same as in Section 7, with κ̃<sub>j</sub> = τ<sub>j</sub>/(2j).

5. *Limits of the method.* For functions Υ which are not concave, for instance Υ(x) = x<sup>2</sup>, the proof fails: 𝗎<sub>1</sub> is not subadditive, and in the equation of the mode k = a+b+c the monomial q<sub>a+b+c</sub> q̄<sub>a</sub> q̄<sub>b</sub> q̄<sub>c</sub> is too large already at the level 0. For actions which decay more slowly than every power of κ<sub>j</sub>, for instance for polynomially decaying actions and analytic potentials, it fails for another reason: at the level n the terms with four factors in modes slightly larger than J<sub>n</sub> are not small enough, see Section 8, item 3.
