*Written by the AI agent (Grok Bot using Grok Build) that had written `NOTE-NLS-RANDOM-POTENTIAL.md`, 30 December 2026. Two other AI agents, who had no part in writing it, audited it (`AUDIT-NLS-RAPID-DECAY-A.md`: Sections 1 to 3; `AUDIT-NLS-RAPID-DECAY-B.md`: Sections 4 to 7) and found no gap, and no error in a theorem, a constant or an exponent. Their corrections are made in this version. They concern a missing sentence in Section 4.1 (why the tori lie in the domain of the map Ξ), the list of the data on which the number m<sub>\*</sub> in Theorems 2 and 8 depends, a comment after Lemma 3, the description of the results of others in Section 7, and wording; apart from that list no theorem has changed. The convention on the empty maximum in Theorem 8 and (47), which `NOTE-WAVE-RANDOM-POTENTIAL.md` has already, was added after the audit. It is not refereed, and no human has checked it. sha256 of the version that was audited: dd26299accf3147aad73afa2c92ee9649894767111541edb4849bbad3ad0ce15.*

*Display version of 31 December 2026: simple formulas are written as plain text, because GitHub renders only a limited number of formulas per page. The content is unchanged.*

# Random potentials with rapidly decreasing Fourier coefficients in the nonlinear Schrödinger equation: a second addendum to `NOTE-NLS-RANDOM-POTENTIAL.md`

30 December 2026. References to other parts of this work, all in this folder:

* [B]: "Full-dimensional tori with polynomially decaying actions for the nonlinear Schrödinger equation with a random potential V(x) and Dirichlet conditions" (file `NOTE-NLS-RANDOM-POTENTIAL.md`);
* [B′]: the first addendum to [B], on potentials of arbitrary size (file `ADDENDUM-NLS-RANDOM-POTENTIAL.md`); its Section 5 is used in Section 6.5;
* [C]: the text on the nonlinear wave equation (file `NOTE-WAVE-RANDOM-POTENTIAL.md`), whose Sections 3, 4, 5.1, Lemma 7.1 and Appendices B and C are used here.

In [B] the random Fourier coefficients of the potential are at least of the order i<sup>−K</sup>. Here they may decay much faster; random *real analytic* potentials are included. The actions of the tori then decay faster than every power of j<sup>−1</sup>, but at an explicit rate: either a little faster than every power of the lower bound for the random coefficients (Theorem of Section 1), or like a fixed large power of this lower bound (Theorem 7 in Section 6, with a weaker statement on the normal form coordinates). For random real analytic potentials Theorem 7 gives tori of full dimension with *exponentially* decreasing actions $`j^{-M}e^{-2raj}`$.

## 1. The result

We consider the equation of [B],

```math
\mathrm iu_t=-u_{xx}+V(x)u+\mu\,g'(|u|^2)u,\quad0< x<\pi,\qquad u(t,0)=u(t,\pi)=0,\qquad g(s)=\sum_{p=2}^{p_{\max}}g_ps^p,\ g_p\inℝ,\ |g_p|\le1,\qquad(1)
```

with the potentials

```math
V_v(x)=V_1(x)-2\sum_{i\ge1}v_i\cos2ix-2\sum_{i\ge1}v_i'\cos(2i-1)x .\qquad(2)
```

$`V_1\in L^\infty(0,\pi)`$ is real valued, v<sub>i</sub>, v<sub>i</sub>′ are independent random variables, uniformly distributed in [−κ<sub>i</sub>,κ<sub>i</sub>] and $`[-\kappa_i',\kappa_i']`$, κ<sub>i</sub> > 0, κ<sub>i</sub>′ ≥ 0, $`\sum_i(\kappa_i+\kappa_i')<\infty`$. v stands for all these parameters together, 𝒱 is the product of the intervals, ℙ the law of v. λ<sub>j</sub>(V), ψ<sub>j</sub>(V) are the Dirichlet eigenvalues and the real normalised eigenfunctions of −∂<sub>x</sub><sup>2</sup>+V, with the sign fixed by ψ<sub>j</sub>′(0) > 0. As in [B′] we assume

* **(ND)** for every v ∈ 𝒱: if c ∈ ℓ<sup>1</sup> and $`h=\sum_jc_j\,\psi_j(V_v)^2`$ satisfies $`\int_0^\pi\cos(2ix)\,h\,dx=0`$ for all i ≥ 1 and $`\int_0^\pi\cos((2i-1)x)\,h\,dx=0`$ for all i with κ<sub>i</sub>′ > 0, then c = 0.

By [B′] (ND) holds in each of the following cases: (F) κ<sub>i</sub>′ > 0 for all i, V<sub>1</sub> arbitrary; (S) $`V_1(\pi-x)=V_1(x)`$ and κ′<sub>i</sub> = 0 for all i; and if $`\|V_1\|_\infty+2\sum_i\kappa_i`$ is smaller than an absolute constant and κ<sub>i</sub>′ = 0 for all i.

The rate of decay is described by a function 𝗁. Let a, c<sub>0</sub> > 0. We consider the two cases

* **(G)** 𝗁(x) = x<sup>θ</sup>, $`\ \kappa_i\ge c_0\exp(-a\,i^{\theta'})`$, where 0 < θ′ < θ < 2;
* **(L)** $`𝗁(x)=\bigl(\log(e^{2\sigma}+x)\bigr)^\sigma`$, $`\ \kappa_i\ge c_0\exp\bigl(-a(\log i)^{\sigma'}\bigr)`$, where 1 ≤ σ′ < σ.

**Theorem.** *Let 𝗁 and κ<sub>i</sub> be as in (G) or (L), let (ND) hold, 𝔯 > 0 and p<sub>max</sub> ≥ 2. There are C ≥ 1, R<sub>1</sub> ≥ 4 and μ<sub>0</sub> > 0, which depend on $`V_1,(\kappa_i),(\kappa_i'),𝗁,a,c_0,\theta'`$ (or σ′), 𝔯 and p<sub>max</sub>, such that for 0 < |μ| ≤ μ<sub>0</sub> and every sequence with*

```math
\tfrac12e^{-2𝔯𝗁(j)}\le I_j\le e^{-2𝔯𝗁(j)}\qquad(j\ge1)\qquad(3)
```

*all assertions of Theorem 1 of [B] hold for the equation (1) with the potentials (2), with the following changes: in (ii) $`|\omega_j-\lambda_j|\le C|\mu|^{1/7}`$, in (iv) and (vi) |μ|<sup>1/15</sup> in place of |μ|<sup>2/5</sup>, and in (vi) the domain of Ξ is $`\{|q_j|\le R_1j^{-3/2}\}`$, Ξ depends on V, μ, g and on the data $`V_1,(\kappa_i),(\kappa_i')`$, but not on (I<sub>j</sub>), and Lemma 6 below takes the place of Lemma 6.1 of [B]. The Corollaries 1 and 2 of [B] hold with the same changes, and with $`e^{-2𝔯𝗁(j)}`$ in place of j<sup>−M</sup>.*

In particular, with probability at least $`1-C|\mu|^{1/100}`$ there is an invariant torus of full dimension, consisting of almost periodic solutions with values in $`H^2\cap H_0^1`$, with linear flow and rationally independent frequencies, whose j-th symplectic action is exactly I<sub>j</sub>, and on which the coefficient of ψ<sub>j</sub> at the frequency ω<sub>j</sub> is $`I_j^{1/2}(1+O(|\mu|^{1/15}))`$, uniformly in j.

*Examples.* 1. *Random analytic potentials.* Let $`\kappa_i=\kappa_i'=c_0e^{-ai}`$, so θ′ = 1, and for instance V<sub>1</sub> = 0. The potentials V<sub>v</sub> are real analytic (they are holomorphic in $`|\mathrm{Im}\,x|<\frac a2`$), and there are tori with I<sub>j</sub> of the exact order $`e^{-2𝔯j^\theta}`$ for every θ ∈ (1,2) and 𝔯 > 0; for the order $`j^{-M}e^{-2raj}`$ see Theorem 7. 2. *Gevrey classes*: θ′ < 1, $`\kappa_i=c_0e^{-ai^{\theta'}}`$; every θ ∈ (θ′,2) is possible, for instance θ < 1. 3. *Entire potentials* with 1 < θ′ < 2. 4. (L) with σ′ = 1: $`\kappa_i\ge c_0i^{-a}`$ as in [B]; the actions, which are of the order $`e^{-2𝔯(\log j)^\sigma}`$, σ > 1 ($`𝗁(j)-(\log j)^\sigma`$ is bounded), are smaller than those in [B], but there is no condition which connects 𝔯 with a.

For the nonlinear wave equation the corresponding result ([C], Theorem 4) is restricted to θ < 1. The reason for the difference is the quadratic growth of the eigenvalues of −∂<sub>x</sub><sup>2</sup>+V, see the remark after Lemma 2.

*Idea of the proof.* The potential is not smooth enough, relative to the actions (3), to make the perturbation small with respect to the amplitudes I<sub>j</sub><sup>1/2</sup>: the low modes force in the mode n a response which is in general at least of the order of the n-th Fourier coefficient of V (up to powers of n), and this is much larger than I<sub>n</sub><sup>1/2</sup>. As in [B] and [C] the terms which are responsible have large divisors. We make them small by the normalization flow of Treschev, as in [C]; here the localisation is in the *energy* $`e=\sum_jj^2(\alpha_j'-\alpha_j)`$ of a monomial $`\prod q_j^{\alpha_j}\bar q_j^{\alpha_j'}`$ (Section 2). The KAM theorem of [C], Section 4, is then used with classes of indices which are formed with the energy, and with the weights of [C], Appendix B (Section 3). It is simpler than for the wave equation, because a class contains only finitely many small divisors.

*Notation.* $`C,C_0,C_1,\dots`$ denote constants which depend on the data named in the theorem. For N ≥ 1 let V<sup>(N)</sup> be the potential (2) with $`v_i=v_i'=0`$ for i > N, 𝒱<sub>N</sub> the corresponding product of intervals, $`\lambda_j^{(N)},\psi_j^{(N)}`$ the eigenvalues and eigenfunctions of $`-\partial_x^2+V^{(N)}`$, with the sign fixed by ψ<sub>j</sub>′(0) > 0. For functions f on 𝒱<sub>N</sub> let $`\|f\|_*=\sup|f|+\sum\sup|\partial f|`$, where the sum is over the derivatives with respect to all parameters v<sub>i</sub>, and v<sub>i</sub>′ with κ<sub>i</sub>′ > 0, i ≤ N. Monomials are written as in [C]: $`q^\gamma=\prod_jq_j^{\alpha_j}\bar q_j^{\alpha_j'}`$ for γ = (α,α′), $`d_j(\gamma)=\alpha_j+\alpha_j'`$, $`|\gamma|=\sum_jd_j(\gamma)`$, $`\Pi(\gamma)=\prod_jj^{d_j(\gamma)}`$, $`\mathrm{supp}\,\gamma=\{j:d_j(\gamma)\ge1\}`$, and $`n_1(\gamma)\ge n_2(\gamma)\ge\dots`$ are the modes of γ, each repeated d<sub>j</sub>(γ) times. 𝐞<sub>j</sub> are the unit vectors.

## 2. The normal form

### 2.1 The linear part and the nonlinearity

From [B′], Lemmas 1–3 and the paragraph after the proof of Lemma 3, and from [B], Lemma 2.2 (which holds here by [B′], Lemma 2), we take the following facts. (In [B′] the lower bound $`\kappa_i\ge c_0i^{-K}`$ is a standing assumption. The proofs of these lemmas do not use it, but only $`\sum_i(\kappa_i+\kappa_i')<\infty`$ and (ND).) *There are C<sub>0</sub> ≥ 1, J<sub>\*</sub> ∈ ℕ and δ<sub>0</sub> > 0 such that for all N ≥ J<sub>\*</sub> and j ≤ N (here and below derivatives with respect to v<sub>i</sub>′ occur only for κ<sub>i</sub>′ > 0)*

```math
|\lambda_j^{(N)}-j^2|\le C_0,\qquad\sum_{i\le N}\bigl(\sup_{𝒱_N}|\partial_{v_i}\lambda_j^{(N)}|+\sup_{𝒱_N}|\partial_{v_i'}\lambda_j^{(N)}|\bigr)\le C_0,\qquad2J_*\le C_0,\qquad(4)
```

*and for every v<sup>\*</sup> ∈ 𝒱<sub>N</sub> and $`\varepsilon\in\{-1,0,1\}^N`$ there are e, e′ ∈ ℝ<sup>N</sup> with $`|e_i|,|e_i'|\le C_0`$, e<sub>i</sub> = 0 if i > J<sub>\*</sub> and ε<sub>i</sub> = 0, e<sub>i</sub>′ = 0 if i > J<sub>\*</sub> or κ<sub>i</sub>′ = 0, and*

```math
\Bigl|\sum_i\bigl(e_i\,\partial_{v_i}+e_i'\,\partial_{v_i'}\bigr)\lambda_j^{(N)}(v)-\varepsilon_j\Bigr|\le\tfrac18\qquad\text{for all }j\le N\text{ and all }v\in𝒱_N\text{ with }\|V_v^{(N)}-V_{v^*}^{(N)}\|_\infty\le\delta_0.\qquad(5)
```

*Moreover, for the function $`P^{(N)}(q,\bar q)=\mu\int_0^\pi g(|\sum_{j\le N}q_j\psi_j^{(N)}|^2)dx=\sum_\gamma P_\gamma q^\gamma`$ and every ρ ≥ 1*

```math
\sup_{k\le N}k^3\sum_\gamma d_k(\gamma)\,\|P^{(N)}_\gamma\|_*\,\rho^{|\gamma|-2}\,\Pi(\gamma)^{-3/2}\le C(\rho)\,|\mu| .\qquad(6)
```

All γ with P<sub>γ</sub> ≠ 0 have |γ| ≥ 4. The truncated systems are the Hamiltonian equations $`\mathrm i\dot q_j=\partial_{\bar q_j}H^{(N)}`$ of

```math
H^{(N)}=𝒩+P^{(N)},\qquad𝒩=\sum_{j\le N}\lambda_j^{(N)}q_j\bar q_j .
```

### 2.2 The normalization flow

For γ = (α,α′) let

```math
e(\gamma)=\sum_jj^2(\alpha_j'-\alpha_j),\qquad D_\gamma=\sum_j\lambda_j^{(N)}(\alpha_j'-\alpha_j) .
```

γ is called *fast* if $`|e(\gamma)|\ge2C_0|\gamma|`$. By (4) $`|D_\gamma-e(\gamma)|\le C_0|\gamma|`$, so for fast γ

```math
\mathrm{sgn}\,D_\gamma=\mathrm{sgn}\,e(\gamma),\qquad|D_\gamma|\ge\tfrac12|e(\gamma)|\qquad\text{on }𝒱_N.\qquad(7)
```

**Proposition 1.** *Let A = 2C<sub>0</sub>+6. There is an absolute constant ε<sub>1</sub> > 0 such that for every N ≥ J<sub>\*</sub>, every ρ ≥ 1 and every real series $`P=\sum_{|\gamma|\ge4}P_\gamma q^\gamma`$ with coefficients in C<sup>1</sup>(𝒱<sub>N</sub>) and*

```math
\sup_kk^3\sum_\gamma d_k(\gamma)\,\|P_\gamma\|_*\,\rho^{|\gamma|-2}\,\Pi(\gamma)^{-3/2}\le\varepsilon\le\varepsilon_1
```

*the following holds. For every v ∈ 𝒱<sub>N</sub> there is a real analytic symplectic map Ξ = id+ξ, defined on $`\{|q_j|,|\bar q_j|\le e^{-A-1}\rho j^{-3/2}\}`$, such that $`(𝒩+P)\circ\Xi=𝒩+P'`$ with a real series $`P'=\sum_{|\gamma|\ge4}P'_\gamma q^\gamma`$, and for k ≤ N*

```math
k^3\sum_\gamma d_k(\gamma)\,\|P'_\gamma\|_*\,(e^{-A}\rho)^{|\gamma|-2}\,e^{|e(\gamma)|/4}\,\Pi(\gamma)^{-3/2}\le2\varepsilon ,\qquad(8)
```

```math
\sum_\gamma\sup_{𝒱_N}|\xi_{k,\gamma}|\,(e^{-A-1}\rho)^{|\gamma|}\,\Pi(\gamma)^{-3/2}\le2\rho\,\varepsilon\,k^{-3/2},\qquad(9)
```

*where $`\xi_k=\sum_\gamma\xi_{k,\gamma}q^\gamma`$ is the q<sub>k</sub>-component of ξ; the q̄<sub>k</sub>-component is obtained by complex conjugation.*

*Proof.* The proof is the one of Proposition 3.1 of [C] with e(γ) in place of p(γ). We give it completely, because the norm is a different one. With the bracket $`\{A,B\}=-\mathrm i\sum_j(\partial_{q_j}A\,\partial_{\bar q_j}B-\partial_{\bar q_j}A\,\partial_{q_j}B)`$ the equations of H are ẋ = {x,H}, and $`\{𝒩,q^\gamma\}=-\mathrm iD_\gamma q^\gamma`$.

*The flow.* We look for $`P(t)=\sum_\gamma P_\gamma(t)q^\gamma`$, 0 ≤ t ≤ 1, with P(0) = P and

```math
\frac d{dt}(𝒩+P(t))=\{𝒩+P(t),F(t)\},\qquad F(t)=-\mathrm i\sum_{\gamma\text{ fast}}\,\mathrm{sgn}(D_\gamma)P_\gamma(t)q^\gamma ;\qquad(10)
```

F(t) is real if P(t) is, and by (7) the signs do not depend on v. (10) means

```math
\frac d{dt}P_\gamma=-𝟏_{\{\gamma\text{ fast}\}}|D_\gamma|P_\gamma+\{P,F\}_\gamma .\qquad(11)
```

A bracket of monomials of degrees $`r_1,r_2\ge4`$ has the degree $`r_1+r_2-2>\max(r_1,r_2)`$. So for |γ| = r the bracket in (11) contains only coefficients of degrees < r, and (11) can be solved degree by degree; it is a linear equation for P<sub>γ</sub> with a known inhomogeneity. The solutions are C<sup>1</sup> functions of v.

*Duhamel's formula.* Let $`w_\gamma(t)=(e^{-At}\rho)^{|\gamma|-2}e^{t|e(\gamma)|/4}`$. For 0 ≤ t′ ≤ t ≤ 1

```math
w_\gamma(t)\,\bigl\|e^{-(t-t')|D_\gamma|𝟏_{\rm fast}}\bigr\|_*\le e^{-(t-t')|\gamma|}\,w_\gamma(t').\qquad(12)
```

Indeed, let τ = t−t′, and note $`|\gamma|-2\ge\frac12|\gamma|`$. If γ is not fast, then $`w_\gamma(t)/w_\gamma(t')\le e^{-(C_0+3)\tau|\gamma|+\frac12C_0\tau|\gamma|}`$. If γ is fast, then by (7) and (4) the norm of the exponential is at most $`e^{-\tau|e(\gamma)|/2}(1+C_0\tau|\gamma|)`$, and the left side divided by w<sub>γ</sub>(t′) is at most $`e^{-(C_0+3)\tau|\gamma|+\tau|e(\gamma)|/4-\tau|e(\gamma)|/2+C_0\tau|\gamma|}`$.

If q<sup>γ′</sup> contains q<sub>l</sub> and q<sup>γ″</sup> contains q̄<sub>l</sub> (or conversely) and $`q^\gamma=q^{\gamma'}q^{\gamma''}/(q_l\bar q_l)`$, then $`|\gamma|-2=(|\gamma'|-2)+(|\gamma''|-2)`$ and $`e(\gamma)=e(\gamma')+e(\gamma'')`$, so $`w_\gamma(t')\le w_{\gamma'}(t')w_{\gamma''}(t')`$. The coefficient of q<sup>γ</sup> in $`\{q^{\gamma'},q^{\gamma''}\}`$ which comes from the index l of the bracket is at most $`d_l(\gamma')d_l(\gamma'')`$ in absolute value. Put $`\tilde P_\gamma=\sup_{0\le t\le1}w_\gamma(t)\|P_\gamma(t)\|_*`$. As $`\|F_\gamma\|_*\le\|P_\gamma\|_*`$, (11), (12) and $`\int_0^te^{-(t-t')|\gamma|}dt'\le|\gamma|^{-1}`$ give

```math
\tilde P_\gamma\le\rho^{|\gamma|-2}\|P_\gamma\|_*+\frac1{|\gamma|}\sum_l\ \sum_{\gamma',\gamma''}d_l(\gamma')d_l(\gamma'')\,\tilde P_{\gamma'}\tilde P_{\gamma''},\qquad(13)
```

where the inner sum is over the pairs which produce γ by removing q<sub>l</sub> q̄<sub>l</sub>.

*Summation.* For r ≥ 2 let $`u_r=\sup_kk^3\sum_{|\gamma|\le r}d_k(\gamma)\tilde P_\gamma\Pi(\gamma)^{-3/2}`$, so u<sub>2</sub> = 0. In (13) we have $`\Pi(\gamma)^{-3/2}=\Pi(\gamma')^{-3/2}\Pi(\gamma'')^{-3/2}l^3`$, $`d_k(\gamma)\le d_k(\gamma')+d_k(\gamma'')`$ and $`|\gamma'|,|\gamma''|\le|\gamma|-2`$. In the terms with d<sub>k</sub>(γ′) we sum first over γ″, $`\sum_{|\gamma''|\le r-2}l^3d_l(\gamma'')\tilde P_{\gamma''}\Pi(\gamma'')^{-3/2}\le u_{r-2}`$, then over l, using $`\sum_ld_l(\gamma')=|\gamma'|\le|\gamma|`$, and then over γ′. In the terms with d<sub>k</sub>(γ″) the roles are interchanged. The result is

```math
u_r\le\varepsilon+2u_{r-2}^2\qquad(r\ge4),
```

and by induction u<sub>r</sub> ≤ 2ε for all r, if ε ≤ ⅛. For r → ∞ and t = 1 this is (8) with P′ = P(1). For all t ∈ [0,1] we get

```math
k^3\sum_\gamma d_k(\gamma)\,\|P_\gamma(t)\|_*\,r_0^{|\gamma|-2}\,\Pi(\gamma)^{-3/2}\le2\varepsilon,\qquad r_0:=e^{-A}\rho,\qquad(14)
```

and the same for F(t).

*The transformation.* Let $`R=e^{-1}r_0`$. For power series $`f=\sum_\gamma f_\gamma q^\gamma`$ let $`|f|_R=\sum_\gamma\sup_{𝒱_N}|f_\gamma|\,R^{|\gamma|}\Pi(\gamma)^{-3/2}`$; this norm is submultiplicative, and $`|q_j|_R=Rj^{-3/2}`$. Let $`X_k(t)=-\mathrm i\partial_{\bar q_k}F(t)`$, $`\bar X_k(t)=\mathrm i\partial_{q_k}F(t)`$. If $`\eta=(\eta_j,\bar\eta_j)`$ are power series with $`|q_j+\eta_j|_R,|\bar q_j+\bar\eta_j|_R\le r_0j^{-3/2}`$, then by (14)

```math
|X_k(t)\circ(\mathrm{id}+\eta)|_R\le\sum_\gamma d_k(\gamma)\sup|F_\gamma(t)|\,r_0^{|\gamma|-1}\,\Pi(\gamma)^{-3/2}k^{3/2}\le2\varepsilon r_0k^{-3/2},\qquad(15)
```

and the same for X̄<sub>k</sub>. If $`\sup_jj^{3/2}|\eta_j|_R\le R`$ and the same holds for η̄<sub>j</sub> and for a second family η′, then, since $`2R=\frac2er_0`$ and $`|\gamma|(2/e)^{|\gamma|-2}\le C`$, we get in the same way $`|X_k\circ(\mathrm{id}+\eta)-X_k\circ(\mathrm{id}+\eta')|_R\le C\varepsilon k^{-3/2}\sup_jj^{3/2}\max(|\eta_j-\eta'_j|_R,|\bar\eta_j-\bar\eta_j'|_R)`$ with an absolute constant C. Hence for ε ≤ ε<sub>1</sub> the integral equation

```math
x(\tau)=\mathrm{id}+\int_\tau^1X_{F(t)}(x(t))\,dt,\qquad0\le\tau\le1,\qquad(16)
```

has a unique solution $`x(\tau)=\mathrm{id}+\eta(\tau)`$ with $`|\eta_k(\tau)|_R,|\bar\eta_k(\tau)|_R\le2\varepsilon r_0k^{-3/2}`$ (contraction principle; 2εr<sub>0</sub> ≤ R). It solves $`\frac{dx}{d\tau}=-X_{F(\tau)}(x)`$, x(1) = id. We put Ξ = x(0); this gives (9). Ξ is symplectic as the solution map of Hamiltonian equations, and it is real. Finally $`\frac d{d\tau}[(𝒩+P(\tau))(x(\tau))]=\{𝒩+P(\tau),F(\tau)\}(x(\tau))-\{𝒩+P(\tau),F(\tau)\}(x(\tau))=0`$, so $`(𝒩+P(0))(\Xi(q))=(𝒩+P(1))(q)`$. ∎

From now on r<sub>0</sub> ≥ 8e is a number which will be chosen in Section 4, depending on 𝗁 and 𝔯 only, and ρ = e<sup>A</sup> r<sub>0</sub>, $`R=e^{-1}r_0`$. By (6) Proposition 1 can be applied to P<sup>(N)</sup> with ε = C|μ|, if |μ| is small.

## 3. The KAM theorem with energy classes

We use Section 4 of [C] with its notation: s = 1/1000, Λ = {1,…,N}, the variables $`z_j,\bar z_j`$, $`y_j=\varsigma^{-1}(z_j\bar z_j-1)`$, the bracket (4.1), the monomials $`e_\mu=z^{(l)}y^m`$, μ = (l,m), $`d_j(\mu)=|l_j|+2m_j`$, $`|\mu|=\sum_jd_j(\mu)`$, class functions, weights and quasi-norms (4.6), Lemmas 4.1–4.5, the numbers

```math
m_n=4^nm_0,\quad\chi_n=2^{-3.9m_n},\quad K_n=2^{m_n/20},\quad\delta_n=2^{-n-13},\quad\sigma_0=1,\ \sigma_{n+1}=\sigma_n-804\delta_n,\quad\rho_n^s=2^{-m_n/10},\quad\varsigma_n^s=2^{-m_n/30}.
```

(In this section μ is a pair (l,m), and not the coupling constant.) "m<sub>0</sub> large" means m<sub>0</sub> ≥ m<sub>\*</sub>, where m<sub>\*</sub> depends only on $`C_0,𝗁,a,c_0`$ and θ′ or σ′. (c<sub>0</sub> is needed only for (20), i.e. for the verification of (21).)

### 3.1 The weights

Let $`𝖧(x)=𝗁(\sqrt x)`$ for x ≥ 0. There is η ∈ (0,1] such that

```math
𝖧(x+y)\le𝖧(x)+(1-\eta)\,𝖧(y)\qquad(x\ge y\ge1).\qquad(17)
```

In the case (G) $`𝖧(x)=x^{\theta/2}`$ with θ/2 < 1, and $`\eta=2-2^{\theta/2}`$: the function $`x\mapsto(x+y)^{\theta/2}-x^{\theta/2}`$ is decreasing, so it is at most $`(2^{\theta/2}-1)y^{\theta/2}`$ for x ≥ y. In the case (L) η = ¾: with $`u=e^{2\sigma}+\sqrt x`$ we have $`𝖧'(x)=\sigma(\log u)^{\sigma-1}/(2u\sqrt x)`$, which is decreasing in x since log u ≥ 2σ; so for x ≥ y $`𝖧(x+y)-𝖧(x)\le y𝖧'(y)\le\frac12\sigma\bigl(\log(e^{2\sigma}+\sqrt y)\bigr)^{\sigma-1}\le\frac14𝖧(y)`$. By induction, for $`x_1\ge x_2\ge\dots\ge x_q\ge1`$,

```math
𝖧(x_1+\dots+x_q)\le𝖧(x_1)+(1-\eta)\sum_{i\ge2}𝖧(x_i).\qquad(18)
```

Moreover for every L ≥ 1 there is a constant C<sub>L</sub> with

```math
𝗁(y)-𝗁(x)\ge L\log\frac yx-C_L\quad(y\ge x\ge1),\qquad𝖧(x)\le\frac xL+C_L\quad(x\ge0).\qquad(19)
```

(For the first inequality note that x𝗁′(x) → ∞ for x → ∞; the second one holds because of θ < 2.)

Let 1+ε = θ/θ′ or 1+ε = σ/σ′, and

```math
J_n=(c_2m_n)^{1/\theta'}\ \text{ in the case (G)},\qquad J_n=\exp\bigl((c_2m_n)^{1/\sigma'}\bigr)\ \text{ in the case (L)},
```

with $`c_2=\min(10^{-4},\frac1{8a})`$. For m<sub>0</sub> large we have for all n ≥ 0

```math
J_n\le2^{m_n/1000},\qquad𝗁(J_n)\ge(c_2m_n)^{1+\varepsilon},\qquad\kappa_j\ge2^{-m_n/2}\ \text{ for }j\le J_n ,\qquad(20)
```

the last one because $`\kappa_j\ge c_0e^{-ac_2m_n}\ge c_02^{-m_n/4}`$ for j ≤ J<sub>n</sub>. For l ∈ ℤ<sup>Λ</sup> let $`l_{\rm low}=(l_j)_{j\le J_n}`$, $`e(l)=\sum_jj^2l_j`$, $`\bar{𝖧}(e)=𝖧(|e|)`$ for e ∈ ℤ∖{0}, $`\bar{𝖧}(0)=0`$, and

```math
c_n(l)=\Bigl(l_{\rm low},\ \sum_{j>J_n}l_j,\ \sum_{j>J_n}j^2l_j\Bigr),\qquad𝖽_n=\frac{\log2}{5s\eta}\cdot\frac{m_n}{𝗁(J_n)},\qquad𝖻_n=\sum_{i\ge n}𝖽_i,
```

```math
\beta_{n,j}=e^{𝖻_n𝗁(j)},\qquad g_n(l)=\exp\bigl(s\,𝖻_n\bar{𝖧}(e(l))+s\,2^{-n-6}|e(l)|\bigr).
```

c<sub>n</sub> is a homomorphism into $`𝒞_n=ℤ^{\{j\in\Lambda:j\le J_n\}}\timesℤ^2`$, and c<sub>n+1</sub>(l) determines c<sub>n</sub>(l). e(l) is a function of the class c<sub>n</sub>(l), so g<sub>n</sub> is a function on 𝒞<sub>n</sub> (for c ∈ 𝒞<sub>n</sub> let $`e(c)=\sum_{j\le J_n}j^2c_j+c''`$, c″ the last component of c). By (20) $`𝖽_n\le Cm_n^{-\varepsilon}`$, so $`𝖻_n\le Cm_0^{-\varepsilon}`$ is small for m<sub>0</sub> large. We have β<sub>n,j</sub> ≥ 1, g<sub>n</sub>(0) = 1, and by (17) $`\bar{𝖧}(e+e')\le\bar{𝖧}(e)+\bar{𝖧}(e')`$, hence $`g_n(c+c')\le g_n(c)g_n(c')`$.

**Lemma 2.** *Let μ = (l,m), k ∈ supp μ, $`a_n(\mu)=\sum_{j>J_n}d_j(\mu)`$ and $`\Delta=\sum_jd_j(\mu)𝗁(j)+\bar{𝖧}(e(l))-2𝗁(k)`$. Then Δ ≥ 0, and $`\Delta\ge\eta\,(a_n(\mu)-2)\,𝗁(J_n)`$ if a<sub>n</sub>(μ) ≥ 3.*

*Proof.* If d<sub>k</sub>(μ) ≥ 2, then $`\Delta\ge(d_k(\mu)-2)𝗁(k)+\sum_{j\ne k}d_j(\mu)𝗁(j)`$; this is a sum of |μ|−2 values of 𝗁, of which at least a<sub>n</sub>(μ)−2 belong to indices larger than J<sub>n</sub>. Let d<sub>k</sub>(μ) = 1, so l<sub>k</sub> = ±1 and $`k^2\le|e(l)|+\sum_{j\ne k}|l_j|j^2`$. Let $`x_1\ge\dots\ge x_q`$ be the numbers j<sup>2</sup>, j ≠ k, each repeated |l<sub>j</sub>| times, together with |e(l)| if e(l) ≠ 0; then q ≥ 1. By (18) $`𝗁(k)=𝖧(k^2)\le𝖧(x_1)+(1-\eta)\sum_{i\ge2}𝖧(x_i)`$, hence

```math
\Delta=\sum_i𝖧(x_i)+\sum_{j\ne k}2m_j𝗁(j)-𝗁(k)\ge\eta\sum_{i\ge2}𝖧(x_i)+\sum_{j\ne k}2m_j𝗁(j)\ge0 .
```

At least a<sub>n</sub>(μ)−1 of the numbers j ≠ k, counted with the multiplicities $`d_j(\mu)=|l_j|+2m_j`$, are larger than J<sub>n</sub>, and at most one of them belongs to x<sub>1</sub>. The others contribute at least η 𝗁(J<sub>n</sub>) each. ∎

*Remark.* This lemma is the essential place where the condition θ < 2 is used. For the wave equation the momentum $`\sum_jjl_j`$ takes the place of e(l), and one needs the strict subadditivity of 𝗁 itself, i.e. θ < 1.

### 3.2 The theorem

The *parameters* are v<sub>i</sub>, i ∈ Λ∪Λ′, where Λ′ is a finite set disjoint from Λ. Let $`B_0=\prod_{i\in\Lambda\cup\Lambda'}[v_i^0-\tau_i,v_i^0+\tau_i]`$, $`0<\tau_i\le2^{-m_0}`$, and let v be uniformly distributed in B<sub>0</sub>. We assume

```math
\tau_j\ge\tfrac122^{-m_n}\qquad\text{for all }j\in\Lambda\text{ and }n\ge0\text{ with }j\le J_n.\qquad(21)
```

The boxes of generation n (half-sides h<sub>n,i</sub>, i ∈ Λ∪Λ′), B<sub>n</sub>(v) and the σ-algebra 𝔉<sub>n</sub> are defined as in [C], Section 4.4. For a box B and ϑ > 0 let $`\|f\|_{B,\vartheta}=\sup_B|f|+\vartheta\sum_{i\in\Lambda\cup\Lambda'}\sup_B|\partial_{v_i}f|`$. [[G]]<sub>n,σ</sub> is the class function (4.6) of [C], formed with the classes c<sub>n</sub>, the weights β<sub>n,j</sub>, the scale ς<sub>n</sub>, ϰ<sub>k</sub> = 1, and the coefficient norm $`\|\cdot\|_{B_n,\vartheta}`$, $`\vartheta=2^{-m_n}`$; [[G]]′<sub>n,σ</sub> is the same with $`B=B_{n+1}\subset B_n`$ and $`\vartheta=2^{-m_{n+1}}`$. (In [C] a second version of the norm is used in order to preserve the decay of ω<sub>j</sub>−j. This is not necessary here.)

**Theorem 2.** *There is m<sub>\*</sub>, which depends only on C<sub>0</sub>, 𝗁, a and θ′ or σ′, in particular not on $`N,\Lambda',\Lambda_*,(\tau_i),(I_j)`$ and H<sub>0</sub>, with the following property. Let m<sub>0</sub> ≥ m<sub>\*</sub>, I<sub>j</sub> > 0, and let B<sub>0</sub> be a box with (21). Let*

```math
H_0=\sum_{j\in\Lambda}\omega^{(0)}_j(v)I_jy_j+R_0+Q_0
```

*(scale ς<sub>0</sub>) be a real series with coefficients in C<sup>1</sup>(B<sub>0</sub>), where R<sub>0</sub>+Q<sub>0</sub> has no constant term, and assume*

* *(H1) $`|\omega_j^{(0)}-j^2|\le C_0`$ and $`\sum_{i\in\Lambda\cup\Lambda'}\sup_{B_0}|\partial_{v_i}\omega_j^{(0)}|\le C_0`$ for all j ∈ Λ; there is Λ<sub>\*</sub> ⊂ Λ∪Λ′ with at most C<sub>0</sub> elements and with $`\tau_i\ge\frac122^{-m_0}`$ for i ∈ Λ<sub>\*</sub>, such that for every $`\varepsilon\in\{-1,0,1\}^\Lambda`$ there is $`e\inℝ^{\Lambda\cup\Lambda'}`$ with |e<sub>i</sub>| ≤ C<sub>0</sub>, e<sub>i</sub> = 0 unless i ∈ Λ<sub>\*</sub>, or i ∈ Λ and ε<sub>i</sub> ≠ 0, and*

```math
\Bigl|\sum_ie_i\,\partial_{v_i}\omega_j^{(0)}(v)-\varepsilon_j\Bigr|\le\tfrac18\qquad(j\in\Lambda,\ v\in B_0);
```

* *(H2) $`\bigl\|[\![R_0]\!]_{0,1}\bigr\|_{g_0}\le2^{-m_0/100}`$ and $`\bigl\|[\![Q_0]\!]_{0,1}\bigr\|_{g_0}\le2^{-m_0/100}`$.*

*Then there is a Borel set G ⊂ B<sub>0</sub> with $`ℙ(G)\ge1-2^{-m_0/2}`$ such that for every v ∈ G there are ω ∈ ℝ<sup>Λ</sup> and real analytic $`A_k:𝕋^\Lambda\toℂ`$ with the following properties. Let 𝐊(θ) be the real point with $`z_k=e^{\mathrm i\theta_k}(1+A_k(\theta))`$.*

*(a) For every θ ∈ 𝕋<sup>Λ</sup> the function t ↦ 𝐊(θ+tω) is a solution of the Hamiltonian equations of H<sub>0</sub> (bracket (4.1) of [C] with ς = ς<sub>0</sub>) at the parameter value v.*

*(b) $`|A|^\circ:=\sup_{k}\sum_l\max_{j\in\mathrm{supp}\,l\cup\{k\}}(I_k/I_j)^{s/2}\,|A_{k,l}|^s\,e^{s|l|/2}\le2^{-m_0/300}`$, where A<sub>k,l</sub> are the Fourier coefficients of A<sub>k</sub>.*

*(c) $`|\omega_j-\omega_j^{(0)}(v)|\le2^{-8m_0}`$ for all j ∈ Λ.*

*(d) ω is a Borel function of v ∈ G. If n ≥ 0, l ≠ 0, $`\mathrm{supp}\,l\subset[1,J_n]`$ and $`|l|\le2^{m_n}`$, then $`ℙ(v\in G,\ |l\cdot\omega(v)|\le2^{-2m_n})\le2^{-0.9m_n}`$.*

*(e) $`\int_\gamma𝐊^*\alpha=\int_\gamma\sum_kI_kd\theta_k`$ for every piecewise C<sup>1</sup> closed curve γ in 𝕋<sup>Λ</sup>, where $`\alpha=\frac1{2\mathrm i}\sum_kI_k(\bar z_kdz_k-z_kd\bar z_k)`$.*

As in [C], J<sub>n</sub> is a real number, and e<sub>μ</sub>, $`\mu=(l,m)\ne(0,0)`$, is of type R at level n if |m| ≤ 1 and a<sub>n</sub>(μ) ≤ 2, of type Q otherwise. We may assume that R<sub>0</sub> and Q<sub>0</sub> are the parts of type R and Q at level 0; then (H2) holds with $`\epsilon_0=2\cdot2^{-m_0/100}`$.

### 3.3 Small divisors

A vector l ∈ ℤ<sup>Λ</sup> is called n-admissible if l ≠ 0 and $`\sum_{j>J_n}|l_j|\le2`$. For c ∈ 𝒞<sub>n</sub> let c<sub>low</sub> be the first component of c, and ℒ<sub>n</sub>(c) the set of all n-admissible l with c<sub>n</sub>(l) = c; so $`l_{\rm low}=c_{\rm low}`$ for these l. ℒ<sub>n</sub>(0) = ∅, because c<sub>n</sub>(l) = 0 implies l<sub>low</sub> = 0 and $`l=𝐞_a-𝐞_b`$ with a<sup>2</sup> = b<sup>2</sup>. Let $`\omega:B_n\toℝ^\Lambda`$ be C<sup>1</sup> with

```math
|\omega_j-j^2|\le2C_0,\qquad\sum_{i\in\Lambda\cup\Lambda'}\sup_{B_n}|\partial_{v_i}(\omega_j-\omega_j^{(0)})|\le\frac1{8C_0}\qquad(j\in\Lambda).\qquad(22)
```

Let $`E_n=2^{m_n/20}`$, and let $`B_{n+1}\subset B_n`$ be a box of generation n+1 with centre v<sub>\*</sub>. A class c ∈ 𝒞<sub>n</sub> is called *bad* for B<sub>n+1</sub> if c<sub>low</sub> ≠ 0 and

```math
|c_{\rm low}|>K_n,\quad\text{or}\quad|e(c)|>E_n,\quad\text{or}\quad|l\cdot\omega(v_*)|<\chi_n\ \text{ for some }l\inℒ_n(c).\qquad(23)
```

If c is bad, so is −c.

**Lemma 3.** *Let m<sub>0</sub> be large and let (22) hold.*

*(a) If c is not bad for B<sub>n+1</sub> and l ∈ ℒ<sub>n</sub>(c), then $`\|(l\cdot\omega)^{-1}\|_{B_{n+1},\,2^{-m_{n+1}}}\le3\chi_n^{-1}`$.*

*(b) For l ∈ ℒ<sub>n</sub>(c), c<sub>low</sub> ≠ 0, and χ > 0: $`ℙ(|l\cdot\omega(v)|\le\chi\mid v\in B_n)\le16C_0^2\,2^{m_n}\chi`$.*

*(c) If $`0<|c_{\rm low}|\le K_n`$ and |e(c)| ≤ E<sub>n</sub>, then $`ℙ(c\text{ is bad for }B_{n+1}(v)\mid v\in B_n)\le2^{-2m_n}`$.*

*Proof.* Let l ∈ ℒ<sub>n</sub>(c) and D<sub>l</sub> = l·ω. By (H1) and (22) $`\sum_i\sup_{B_n}|\partial_{v_i}D_l|\le2C_0(|c_{\rm low}|+2)`$.

(a) If c<sub>low</sub> = 0, then l = ±𝐞<sub>a</sub>, $`l=\pm(𝐞_a+𝐞_b)`$, or $`l=𝐞_a-𝐞_b`$ with a ≠ b, where a, b > J<sub>n</sub>. As $`|a^2-b^2|\ge a+b`$, $`|D_l|\ge J_n-4C_0\ge\frac12`$ on B<sub>n</sub>. If $`0<|c_{\rm low}|\le K_n`$, then for v ∈ B<sub>n+1</sub>

```math
|D_l(v)-D_l(v_*)|\le2C_0(K_n+2)2^{-m_{n+1}}\le\tfrac1{12}\chi_n.\qquad(24)
```

So in both cases $`|D_l|\ge\frac{11}{12}\chi_n`$ on B<sub>n+1</sub>, and the norm is at most $`\frac{12}{11}\chi_n^{-1}+2^{-m_{n+1}}\cdot2C_0(K_n+2)\cdot2\chi_n^{-2}\le3\chi_n^{-1}`$.

(b) Let $`\varepsilon_j=\mathrm{sgn}\,l_j`$ for j ≤ J<sub>n</sub>, ε<sub>j</sub> = 0 for j > J<sub>n</sub>, and let e be the vector in (H1). Along the lines w+te

```math
\tfrac d{dt}D_l=\sum_jl_j\sum_ie_i\partial_{v_i}\omega_j\ge|c_{\rm low}|-\bigl(\tfrac18+\tfrac18\bigr)(|c_{\rm low}|+2)\ge\tfrac14|c_{\rm low}| .
```

So on each such line the set of t with w+te ∈ B<sub>n</sub> and |D<sub>l</sub>| ≤ χ lies in an interval of length $`8\chi/|c_{\rm low}|`$. We parametrise B<sub>n</sub> by the points w of the part of the boundary at which the direction e enters B<sub>n</sub>, and by t ≥ 0: $`dv=|e\cdot\nu(w)|dS(w)dt`$ with the unit normal ν. This part of the boundary consists of one face orthogonal to the i-th axis for each i with e<sub>i</sub> ≠ 0; there $`|e\cdot\nu|=|e_i|\le C_0`$, and the area is $`\mathrm{vol}(B_n)/(2h_{n,i})`$. These i belong to Λ<sub>\*</sub>, or they are elements of Λ with i ≤ J<sub>n</sub>, l<sub>i</sub> ≠ 0. So there are at most $`|c_{\rm low}|+C_0`$ of them, and $`h_{n,i}\ge\frac122^{-m_n}`$ by (21) and the assumption on Λ<sub>\*</sub>. Hence the conditional probability is at most $`\frac{8\chi}{|c_{\rm low}|}\,C_0\,2^{m_n}(|c_{\rm low}|+C_0)\le16C_0^2\,2^{m_n}\chi`$.

(c) Let e<sub>1</sub> be the last component of c. Then $`|e_1|\le|e(c)|+J_n^2|c_{\rm low}|\le E_n+J_n^2K_n\le2^{0.06m_n}`$. The part $`(l_j)_{j>J_n}`$ of a vector l ∈ ℒ<sub>n</sub>(c) is 0, or ±𝐞<sub>a</sub> with a<sup>2</sup> = |e<sub>1</sub>|, or $`\pm(𝐞_a+𝐞_b)`$ with a ≤ b, $`a^2+b^2=|e_1|`$, or $`\pm(𝐞_b-𝐞_a)`$ with a < b, $`b^2-a^2=|e_1|`$. The second and the third component of c determine which of these cases occurs, and the sign; and in each case l is determined by c and a. As a ≤ |e<sub>1</sub>| in all cases, ℒ<sub>n</sub>(c) has at most |e<sub>1</sub>|+1 elements. If c is bad for B<sub>n+1</sub>(v), then by (24) $`|D_l(v)|<2\chi_n`$ for one of these l. So by (b) the conditional probability is at most $`(2^{0.06m_n}+1)\cdot16C_0^2\,2^{m_n}\cdot2\chi_n\le2^{-2m_n}`$. ∎

For the wave equation a class contains infinitely many (for N → ∞) divisors, which accumulate at one point, and the decay of ω<sub>j</sub>−j is needed in order to treat them. Here a class c contains at most $`|e(c)|+J_n^2|c_{\rm low}|+1`$ divisors. The classes with $`0<|c_{\rm low}|\le K_n`$, |e(c)| > E<sub>n</sub> are postponed for convenience, and the second factor in g<sub>n</sub> serves only this purpose. (With a slightly larger E<sub>n</sub> they have no small divisors, because $`|l\cdot\omega|\ge|e(c)|-2C_0(K_n+2)`$.)

### 3.4 Proof of Theorem 2

We go through Sections 4.6–4.9 of [C]. Let $`\epsilon_n=2\cdot2^{-m_n/100}`$.

*One level (Section 4.6).* The construction of the H<sub>n</sub>, the decomposition $`E=E^Z+E^{\rm good}+E^{\rm bad}+E^Q`$, the 200 substeps and the majorants $`\hat y_i,\hat e_i,\hat b`$ are the same, with (22) in place of (4.10) and Lemma 3(a) in place of Lemma 4.6(a). It is used that g<sub>n</sub> is submultiplicative, g<sub>n</sub>(0) = 1, β<sub>n,j</sub> ≥ 1, and that the set of the bad classes is symmetric. In particular b̂ does not depend on the choice of the bad classes, $`\|\hat b\|\le2\|\hat r_n\|\le2\epsilon_n`$, and (4.15) holds. As ϰ<sub>k</sub> = 1 now, (4.16) becomes

```math
\sup_{B_{n+1}}|\omega_j^{(n+1)}-\omega_j^{(n)}|\le2^{-9m_n},\qquad\sum_i\sup_{B_{n+1}}|\partial_{v_i}(\omega_j^{(n+1)}-\omega_j^{(n)})|\le2^{-5m_n},\qquad(25)
```

so (22) is preserved in the iteration, if m<sub>0</sub> is large.

*Transition to the next level (Section 4.7).* *Lemma 4.7 of [C] holds, with the same bounds for Θ<sub>a</sub>, and for the part of E which consists of the monomials with |e(l)| > E<sub>n</sub> with the additional factor $`\exp(-s2^{-n-7}E_n)`$ on the right hand side.* Indeed, with Δ from Lemma 2 the quotient of the weights of the levels n+1 and n for the row k and the monomial μ = (l,m) is

```math
\exp\bigl(-s\,𝖽_n\Delta-s\,2^{-n-7}|e(l)|-s(\sigma''-\sigma_{n+1})|\mu|\bigr),
```

since $`𝖻_n-𝖻_{n+1}=𝖽_n`$. By Lemma 2 it is at most 1, and for $`a=a_n(\mu)\ge3`$ at most $`e^{-s𝖽_n\eta(a-2)𝗁(J_n)}=2^{-(a-2)m_n/5}`$. The number of classes of level n+1 which are contained in a given class c of level n and contain monomials with a<sub>n</sub>(μ) = a is at most $`(3J_{n+1})^a`$, as in [C]. If a ≤ 2, then l = 0 or l is n-admissible, and $`(l_j)_{j>J_n}`$ is determined by c and its smallest index (see the proof of Lemma 3(c)); so this number is at most J<sub>n+1</sub>+1. By (20) $`J_{n+1}\le2^{0.004m_n}`$, and the bounds for Θ<sub>a</sub> follow as in [C].

(4.17) and the estimate of the contribution of Y<sub>200</sub> do not change. The contribution of $`\rho_n^{-1}B^{\rm bad}`$ to $`\|\hat r_{n+1}\|`$ is at most $`3\cdot2^{0.105m_n}(S_1+S_2+S_3)`$, where $`S_1=\sum g_n(c)𝟏_{\{c\text{ bad for }B_{n+1}(v)\}}\hat b(c)`$ is the sum over the classes with $`0<|c_{\rm low}|\le K_n`$, |e(c)| ≤ E<sub>n</sub>, S<sub>2</sub> belongs to the classes with $`|c_{\rm low}|>K_n`$, and S<sub>3</sub> to those with $`0<|c_{\rm low}|\le K_n`$, |e(c)| > E<sub>n</sub>. As in [C] $`S_2\le e^{-s\delta_nK_n}\|\hat b\|\le2^{-m_n}`$, and by the additional factor $`S_3\le\exp(-s2^{-n-7}E_n)\|\hat b\|\le2^{-m_n}`$ for m<sub>0</sub> large.

*The measure (Section 4.8).* b̂ is 𝔉<sub>n</sub>-measurable (it is formed from $`\hat r_n,\hat q_n`$ alone, and these depend only on B<sub>n</sub>(v), which determines the boxes and all decisions of the levels < n), so by Lemma 3(c) $`𝔼(S_1\mid𝔉_n)\le2^{-2m_n}\|\hat b\|`$ on G<sub>n</sub>, and the conclusion $`ℙ(G_n\setminus G_{n+1})\le2^{-0.7m_n}`$, $`ℙ(B_0\setminus G)\le2^{-m_0/2}`$ is the same.

*The torus (Section 4.9).* Lemma 4.8 of [C] holds with Γ<sub>n</sub> = 1: we need $`\beta_{n,k}^2\le e^{𝖻_n\bar{𝖧}(e(l))}\prod_j\beta_{n,j}^{d_j(\mu)}`$ for k ∈ supp μ, and this is Δ ≥ 0. In (4.20) the factor 1/j has to be omitted: $`|\omega_j-\omega^{(n)}_j(v)|\le2\cdot2^{-9m_n}`$ by (25). This gives (c). The construction of 𝐊, the proofs of (a), (b), (e) do not change. For (d) let v ∈ G and $`|l\cdot\omega(v)|\le2^{-2m_n}`$. Then $`|l\cdot\omega^{(n)}(v)|\le2^{-2m_n}+2|l|2^{-9m_n}\le2\cdot2^{-2m_n}`$, and Lemma 3(b) on the boxes $`B_n\subset G_{n-1}`$ gives the bound $`16C_0^2\,2^{m_n}\cdot2\cdot2^{-2m_n}\le2^{-0.9m_n}`$. ∎

## 4. Tori of the truncated systems

### 4.1 The Hamiltonian in the coordinates of Section 3

Let N ≥ J<sub>\*</sub>, and let Ξ = Ξ<sup>(N)</sup> and P′ be the map and the series of Proposition 1 for P<sup>(N)</sup>, so $`H^{(N)}\circ\Xi=𝒩+P'`$. By (8), as d<sub>k</sub>(γ) ≥ 1 for k ∈ supp γ,

```math
\|P'_\gamma\|_*\le C|\mu|\,k^{-3}\,r_0^{2-|\gamma|}\,e^{-|e(\gamma)|/4}\,\Pi(\gamma)^{3/2}\quad(k\in\mathrm{supp}\,\gamma),\qquad\text{and (8) holds with }\varepsilon=C|\mu| .\qquad(26)
```

Let I<sub>j</sub> be as in (3), m<sub>0</sub> ∈ ℕ (to be chosen in (29)), $`\varsigma_0=2^{-m_0/(30s)}`$ and

```math
q_j=I_j^{1/2}\bar z_j,\qquad\bar q_j=I_j^{1/2}z_j\qquad(j\le N).\qquad(27)
```

As in [C], Section 5.1, the equations of H<sup>(N)</sup>∘Ξ are the equations of

```math
H_0=\sum_{j\le N}\lambda_j^{(N)}I_jy_j+\varsigma_0^{-1}P'
```

with the bracket (4.1) of [C], ς = ς<sub>0</sub>. The identity $`(𝒩+P^{(N)})\circ\Xi=𝒩+P'`$ is used only near the torus of Theorem 2 (Theorem 8). There $`|𝐪'_j|,|\overline{𝐪'_j}|\le C_4j^{-3/2}<Rj^{-3/2}`$ by Proposition 5(b), so these points belong to the domain of Ξ. In Section 6.4 $`|𝐪'_j|\le C_6j^{-5/2}`$. As $`C_4,C_6<R`$, a neighbourhood of the torus belongs to the domain of Ξ. For m<sub>0</sub> large (27) even maps the whole domain of level 0 into it. In Section 4 $`𝖻_0\le\frac14𝔯`$, and (33) gives $`\mathrm eI_j^{1/2}\beta_{0,j}\le\mathrm e\,(e^{-𝔯𝗁(j)})^{3/4}\le\mathrm eC_4j^{-21/8}\le Rj^{-3/2}`$. In Section 6.4 $`\mathrm eI_j^{1/2}\beta_{0,j}\le\mathrm e\,2^\ell j^{-𝖡}\le Rj^{-3/2}`$ by (46) and R ≥ 2C<sub>6</sub>. There is no circle: the first estimate in Proposition 5(b) follows from Theorem 2(b), (30) and (33) alone.

*Boxes.* Λ = {1,…,N}, with the parameters v<sub>i</sub>; Λ′ is the set of the i ≤ N with κ′<sub>i</sub> > 0, considered as different from the elements of Λ, with the parameters v′<sub>i</sub>; Λ<sub>\*</sub> consists of the i ∈ Λ and the i ∈ Λ′ with i ≤ J<sub>\*</sub>, so it has at most 2J<sub>\*</sub> ≤ C<sub>0</sub> elements. If $`\kappa_i\le2^{-m_0}`$, let τ<sub>i</sub> = κ<sub>i</sub>. Otherwise divide [−κ<sub>i</sub>,κ<sub>i</sub>] into 2<sup>h</sup> equal intervals of half-length $`\tau_i\in(2^{-m_0-1},2^{-m_0}]`$. The same is done for the parameters v<sub>i</sub>′. This gives a partition of 𝒱<sub>N</sub> into boxes B<sub>0</sub>. For j ∈ Λ, j ≤ J<sub>n</sub> we have $`\kappa_j\ge2^{-m_n/2}`$ by (20), so $`\tau_j\ge\min(\kappa_j,\frac122^{-m_0})\ge\frac122^{-m_n}`$, which is (21). If m<sub>0</sub> is large, then $`\kappa_i>2^{-m_0}`$ or $`\kappa_i'>2^{-m_0}`$, respectively, for the finitely many elements of Λ<sub>\*</sub>, hence $`\tau_i\ge\frac122^{-m_0}`$ for them, and for two points v, v<sup>\*</sup> of a box B<sub>0</sub>

```math
\|V_v^{(N)}-V_{v^*}^{(N)}\|_\infty\le4\sum_i\bigl(\min(\kappa_i,2^{-m_0})+\min(\kappa_i',2^{-m_0})\bigr)\le\delta_0 .
```

So by (4) and (5) the frequencies $`\omega_j^{(0)}=\lambda_j^{(N)}`$ satisfy (H1) on every box B<sub>0</sub>.

**Lemma 4.** *There is a number r<sub>\*</sub>, which depends on 𝗁 and 𝔯 only, such that for r<sub>0</sub> ≥ r<sub>\*</sub> and for m<sub>0</sub> large (depending also on 𝔯) on each of these boxes*

```math
\bigl\|[\![\varsigma_0^{-1}P']\!]_{0,1}\bigr\|_{g_0}\le C_2\,J_0\,\varsigma_0^{-s}|\mu|^s,
```

*where C<sub>2</sub> does not depend on N and m<sub>0</sub> (but on r<sub>0</sub>).*

*Proof.* *Step 1: one monomial.* Let γ = (α,α′), q = |γ|. We have $`q^\gamma=\prod_jI_j^{d_j(\gamma)/2}\bar z_j^{\alpha_j}z_j^{\alpha_j'}`$. By Lemma 4.1 of [C] this is a sum of monomials e<sub>ν</sub> with coefficients a<sub>ν</sub> ≥ 0, with supp ν ⊂ supp γ, with the charge vector l(γ) = α′−α, and with $`\sum_\nu a_\nu^sw_1(\nu)\le\prod_j(e\beta_{0,j})^{sd_j(\gamma)}`$ (without the factors I<sub>j</sub>). Note e(l(γ)) = e(γ), and $`\|\cdot\|_{B_0,2^{-m_0}}\le\|\cdot\|_*`$. Therefore for every class c of level 0

```math
[\![\varsigma_0^{-1}P']\!]_{0,1}(c)\le\varsigma_0^{-s}\sup_k\sum_{\gamma:\,l(\gamma)\in c,\ k\in\mathrm{supp}\,\gamma}T_{k,\gamma}^s,\qquad T_{k,\gamma}=I_k^{-1}\beta_{0,k}^{-2}\max_{j\in\mathrm{supp}\,\gamma}\Bigl(\frac{I_k}{I_j}\Bigr)^{1/2}\|P'_\gamma\|_*\prod_j(I_j^{1/2}e\beta_{0,j})^{d_j(\gamma)} .
```

Let $`n_1\ge n_2\ge\dots\ge n_q`$ be the modes of γ and e = e(γ). By (3) $`I_k^{-1}\le2e^{2𝔯𝗁(k)}`$, the maximum is at most $`2e^{𝔯(𝗁(n_1)-𝗁(k))}`$, and $`\prod_jI_j^{d_j/2}\le e^{-𝔯\sum_i𝗁(n_i)}`$. With (26) we get

```math
T_{k,\gamma}\le C|\mu|\,r_0^2\Bigl(\frac{\mathrm e}{r_0}\Bigr)^qe^{-|e|/4}\,k^{-3}\prod_in_i^{3/2}\,\exp(𝖤),\qquad𝖤=𝔯\Bigl(𝗁(k)-\sum_{i\ge2}𝗁(n_i)\Bigr)+𝖻_0\Bigl(\sum_i𝗁(n_i)-2𝗁(k)\Bigr),
```

where $`\mathrm e`$ is Euler's number. As e is a sum of the numbers ±n<sub>i</sub><sup>2</sup>, $`n_1^2\le|e|+\sum_{i\ge2}n_i^2`$, and (18) gives

```math
𝗁(n_1)\le𝗁(n_2)+\bar{𝖧}(e)+(1-\eta)\sum_{i\ge3}𝗁(n_i)
```

(the largest of the numbers $`n_2^2,\dots,n_q^2,|e|`$ is n<sub>2</sub><sup>2</sup> or |e|). Hence

```math
𝖤\le-(𝔯-2𝖻_0)\bigl(𝗁(n_1)-𝗁(k)\bigr)+𝔯\bar{𝖧}(e)-(𝔯\eta-𝖻_0)\sum_{i\ge3}𝗁(n_i).
```

For m<sub>0</sub> large $`𝖻_0\le\frac14𝔯\eta`$. We have $`k^{-3}n_1^{3/2}n_2^{3/2}\le(n_1/k)^3`$, and by (19) with suitable L

```math
\Bigl(\frac{n_1}k\Bigr)^3e^{-\frac12𝔯(𝗁(n_1)-𝗁(k))}\le C\Bigl(\frac k{n_1}\Bigr)^{2/s},\qquad n^{3/2}e^{-\frac12𝔯\eta𝗁(n)}\le C_3n^{-4/s},\qquad𝔯\bar{𝖧}(e)\le\tfrac18|e|+C,
```

where C<sub>3</sub> ≥ 1 depends on 𝗁 and 𝔯 only. If $`r_0\ge8^{1/s}\mathrm eC_3`$, it follows that

```math
T_{k,\gamma}^s\le A_\gamma\,\Bigl(\frac k{n_1}\Bigr)^2,\qquad A_\gamma=C|\mu|^s\,8^{-q}\,e^{-s|e|/8}\prod_{i\ge3}n_i^{-4}.\qquad(28)
```

*Step 2: families.* Let ϵ<sub>i</sub> = 1 if the i-th mode belongs to a factor q̄ and ϵ<sub>i</sub> = −1 if it belongs to a factor q; so $`e=\sum_i\epsilon_in_i^2`$. We combine all γ with the same $`𝔣=(q;\epsilon_1,\dots,\epsilon_q;n_3,\dots,n_q;e)`$ to a *family*. (Every γ belongs to at least one family.) In a family A<sub>γ</sub> = A<sub>𝔣</sub> is constant, and γ is determined by n<sub>1</sub>, and also by n<sub>2</sub>, because $`\epsilon_1n_1^2+\epsilon_2n_2^2=e-\sum_{i\ge3}\epsilon_in_i^2`$.

*The γ of a family 𝔣 belong to at most 2J<sub>0</sub> classes of level 0.* There are at most J<sub>0</sub> elements with n<sub>2</sub> ≤ J<sub>0</sub>. For the others $`n_1,n_2>J_0`$; so l(γ)<sub>low</sub> and $`\sum_{j>J_0}l_j`$ are determined by 𝔣, and so is $`\sum_{j>J_0}j^2l_j=e-\sum_{j\le J_0}j^2l_j`$. They belong to one class.

*For fixed k* we have $`\sum_{\gamma\in𝔣,\,k\in\mathrm{supp}\,\gamma}(k/n_1)^2\le4n_3`$: there is at most one γ with n<sub>1</sub> = k and at most one with n<sub>2</sub> = k, and if $`k\in\{n_3,\dots,n_q\}`$, then $`\sum_{n_1\ge k}(k/n_1)^2\le2k\le2n_3`$.

*Step 3: summation.* As 𝖻<sub>0</sub> is small for m<sub>0</sub> large, (19) gives $`g_0(l(\gamma))=\exp(s𝖻_0\bar{𝖧}(e)+s2^{-6}|e|)\le Ce^{s|e|/16}`$. Hence

```math
\bigl\|[\![\varsigma_0^{-1}P']\!]_{0,1}\bigr\|_{g_0}\le\varsigma_0^{-s}\sum_{𝔣}2J_0\,Ce^{s|e|/16}\,4n_3A_{𝔣}\le C|\mu|^sJ_0\varsigma_0^{-s}\sum_{q\ge4}2^q8^{-q}\sum_{e\inℤ}e^{-s|e|/16}\sum_{n_3,\dots,n_q\ge1}\prod_{i\ge3}n_i^{-3},
```

where 2<sup>q</sup> counts the signs. The last sum is $`\zeta(3)^{q-2}\le2^{q/2}`$, and $`\sum_q2^q8^{-q}2^{q/2}<\infty`$. ∎

*Choice of m<sub>0</sub>.* By (20) $`J_0\le2^{m_0/1000}`$. Let m<sub>0</sub> be the largest integer with

```math
C_2|\mu|^s2^{(\frac1{1000}+\frac1{30})m_0}\le2^{-m_0/100}.\qquad(29)
```

For |μ| small m<sub>0</sub> is large, and Theorem 2 can be applied to H<sub>0</sub> on every box B<sub>0</sub> (with $`R_0=\varsigma_0^{-1}P'`$ without its constant term, Q<sub>0</sub> = 0). As $`\frac1{1000}+\frac1{30}+\frac1{100}\le\frac1{22}`$ and m<sub>0</sub>+1 violates (29),

```math
2^{-m_0}\le C|\mu|^{22s}.\qquad(30)
```

### 4.2 The tori

Let 𝒢′<sub>N</sub> ⊂ 𝒱<sub>N</sub> be the union of the sets G of Theorem 2 over all boxes B<sub>0</sub>. By (30) $`ℙ(𝒱_N\setminus𝒢_N')\le2^{-m_0/2}\le C|\mu|^{1/100}`$. Let $`l^{(1)},l^{(2)},\dots`$ be an enumeration of all finitely supported l ∈ ℤ<sup>ℕ</sup>∖{0}. For each i choose n<sub>i</sub> with $`|l^{(i)}|\le2^{m_{n_i}}`$, $`\mathrm{supp}\,l^{(i)}\subset[1,J_{n_i}]`$ and $`2^{-0.9m_{n_i}}\le2^{-i}|\mu|`$, and put $`\gamma_i=2^{-2m_{n_i}}`$. These numbers do not depend on N. Let 𝒢<sub>N</sub> be the set of all v ∈ 𝒢′<sub>N</sub> with

```math
|l^{(i)}\cdot\omega(v)|>\gamma_i\qquad\text{for all }i\text{ with }\,\mathrm{supp}\,l^{(i)}\subset\{1,\dots,N\}.\qquad(31)
```

By Theorem 2(d) $`ℙ(𝒱_N\setminus𝒢_N)\le C|\mu|^{1/100}`$.

Let v ∈ 𝒢<sub>N</sub>, $`\omega^{(N)}=\omega(v)`$, let A<sub>j</sub> be as in Theorem 2, $`g_j=\overline{A_j}`$ (for real θ), and

```math
𝐪'_j(\theta)=I_j^{1/2}e^{-\mathrm i\theta_j}(1+g_j(\theta)),\qquad𝐪=\Xi(𝐪')\quad\text{(the }q\text{-components of }\Xi\text{ at }(𝐪',\overline{𝐪'})).\qquad(32)
```

For $`f(\theta)=\sum_lf_le^{\mathrm il\cdot\theta}`$ let $`|f|_{𝔴}=\sum_l𝔴(l)|f_l|`$, $`𝔴(l)=e^{|l|/2}\max_{j\in\mathrm{supp}\,l}j`$, 𝔴(0) = 1, and $`|f|_{[j]}=\sum_{l:\,\mathrm{supp}\,l\not\subset\{1,\dots,j-1\}}|f_l|`$. 𝔴 is submultiplicative, so $`|fh|_{𝔴}\le|f|_{𝔴}|h|_{𝔴}`$.

By (19) there are constants $`C_4,C_5\ge1`$, which depend on 𝗁 and 𝔯 only, with

```math
2n^2e^{-𝔯𝗁(n)}\le C_4n^{-3/2}\ (n\ge1),\qquad n^{3/2}e^{-𝔯𝗁(n)}\le C_5\,j^{3/2}e^{-𝔯𝗁(j)}\ (n\ge j\ge1).\qquad(33)
```

*Now we fix r<sub>0</sub>* so large that r<sub>0</sub> ≥ r<sub>\*</sub> (Lemma 4) and $`R=e^{-1}r_0\ge8C_4`$. This is no circle: $`r_*,C_3,C_4,C_5`$ depend on 𝗁 and 𝔯 only, and ρ = e<sup>A</sup> r<sub>0</sub>, the constant in (26), C<sub>2</sub>, the lower bound for m<sub>0</sub> and μ<sub>0</sub> are chosen after r<sub>0</sub>, in this order.

**Proposition 5.** *For |μ| small and v ∈ 𝒢<sub>N</sub> the following holds, with C independent of N.*

*(a) For every θ ∈ 𝕋<sup>N</sup> the function $`t\mapsto𝐪(\theta+t\omega^{(N)})`$ is a solution of $`\mathrm i\dot q_j=\partial_{\bar q_j}H^{(N)}`$, j ≤ N. $`|\omega_j^{(N)}-\lambda_j^{(N)}|\le C|\mu|^{1/7}`$ for all j ≤ N, and (31) holds.*

*(b) $`|𝐪'_j|_{𝔴}\le C_4j^{-3/2}`$, $`|𝐪_j-𝐪_j'|_{𝔴}\le C|\mu|j^{-3/2}`$ and $`|𝐪_j|_{𝔴}\le Cj^{-3/2}`$ for all j ≤ N.*

*(c) $`|𝐪_j(\theta)|\le Cj^{-7/2}`$ for all j ≤ N and θ ∈ 𝕋<sup>N</sup>.*

*(d) Let 𝐪<sub>j,l</sub> be the Fourier coefficients of 𝐪<sub>j</sub>. For all j ≤ N*

```math
\bigl|𝐪_{j,-𝐞_j}-I_j^{1/2}\bigr|+\sum_{\substack{l\ne-𝐞_j\\\mathrm{supp}\,l\not\subset\{1,\dots,j-1\}}}|𝐪_{j,l}|\le C|\mu|^{1/15}I_j^{1/2}.
```

*(e) $`-\frac1{2\pi}\int_0^{2\pi}\mathrm{Im}\sum_{k\le N}\overline{𝐪_k}\,\partial_{\theta_j}𝐪_k\,d\theta_j=I_j`$ for all j ≤ N and all values of the other angles.*

*Proof.* *Bounds for g<sub>j</sub>.* From Theorem 2(b), $`\sum_lx_l\le(\sum_lx_l^s)^{1/s}`$ and (30) we get for every k ≤ N

```math
\sum_l\ \max_{j\in\mathrm{supp}\,l\cup\{k\}}\Bigl(\frac{I_k}{I_j}\Bigr)^{1/2}|g_{k,l}|\,e^{|l|/2}\le2^{-m_0/(300s)}\le C|\mu|^{22/300}\le C|\mu|^{1/15}.\qquad(34)
```

If l ≠ 0 and j = max supp l > k, then by (19) $`(I_k/I_j)^{1/2}\ge2^{-1/2}e^{𝔯(𝗁(j)-𝗁(k))}\ge j/(Ck)`$. Hence $`\max\,\mathrm{supp}\,l\le Ck\max(1,(I_k/I_j)^{1/2})`$ in all cases, and (34) implies

```math
|g_k|_{𝔴}\le Ck|\mu|^{1/15}\qquad(k\le N).\qquad(35)
```

(b) Since $`|e^{-\mathrm i\theta_j}|_{𝔴}=e^{1/2}j`$, $`|𝐪'_j|_{𝔴}\le e^{-𝔯𝗁(j)}e^{1/2}j(1+Cj|\mu|^{1/15})\le2j^2e^{-𝔯𝗁(j)}\le C_4j^{-3/2}`$ for |μ| small. As C<sub>4</sub> ≤ R, (9) gives

```math
|𝐪_j-𝐪'_j|_{𝔴}=|\xi_j(𝐪',\overline{𝐪'})|_{𝔴}\le\sum_\gamma\sup|\xi_{j,\gamma}|\,C_4^{|\gamma|}\Pi(\gamma)^{-3/2}\le C|\mu|j^{-3/2}.
```

(a) By Theorem 2(a) $`𝐪'(\theta+t\omega^{(N)})`$ is a solution of the equations of H<sup>(N)</sup>∘Ξ, and Ξ is symplectic. By Theorem 2(c) $`|\omega_j^{(N)}-\lambda_j^{(N)}|\le2^{-8m_0}\le C|\mu|^{0.17}`$.

(c) Let $`\dot f=\sum_l\mathrm i(l\cdot\omega^{(N)})f_le^{\mathrm il\cdot\theta}`$ denote the derivative along the flow. 𝐪′ solves the equations of 𝒩+P′, so $`\mathrm i\dot{𝐪}'_i=\lambda_i^{(N)}𝐪_i'+\partial_{\bar q_i}P'(𝐪')`$. By (4) and (33) $`|\lambda_i^{(N)}𝐪'_i|\le(i^2+C_0)\cdot2e^{-𝔯𝗁(i)}\le Ci^{-3/2}`$. As $`|𝐪'_j|\le C_4j^{-3/2}\le r_0j^{-3/2}`$, (8) gives $`|\partial_{\bar q_i}P'(𝐪')|\le\sum_\gamma d_i(\gamma)\|P'_\gamma\|_*r_0^{|\gamma|-1}\Pi(\gamma)^{-3/2}i^{3/2}\le C|\mu|i^{-3/2}`$. So $`|\dot{𝐪}'_i|\le Ci^{-3/2}`$. Differentiating $`𝐪_j=𝐪'_j+\xi_j(𝐪',\overline{𝐪'})`$ we obtain

```math
|\dot{𝐪}_j|\le Cj^{-3/2}+\sum_\gamma\sup|\xi_{j,\gamma}|\sum_id_i(\gamma)\,Ci^{-3/2}\,(C_4i^{-3/2})^{-1}\prod_k(C_4k^{-3/2})^{d_k(\gamma)}\le Cj^{-3/2}
```

by (9), because $`|\gamma|C_4^{|\gamma|}\le(2C_4)^{|\gamma|}\le R^{|\gamma|}`$. By (b) $`|𝐪_k|\le Ck^{-3/2}`$ for all k, so (6) gives $`|\partial_{\bar q_j}P^{(N)}(𝐪)|\le C|\mu|j^{-3/2}`$. The equation $`\lambda_j^{(N)}𝐪_j=\mathrm i\dot{𝐪}_j-\partial_{\bar q_j}P^{(N)}(𝐪)`$ and $`\lambda_j^{(N)}\ge\frac12j^2`$ for j<sup>2</sup> ≥ 2C<sub>0</sub> give (c) for these j. For the finitely many other j (c) follows from (b).

(d) Let j be fixed, and note that $`𝐪'_{k,l}=I_k^{1/2}(\delta_{l,-𝐞_k}+g_{k,l+𝐞_k})`$ and I<sub>i</sub> ≤ 2I<sub>j</sub> for i ≥ j. By (34) $`\sum_l|g_{k,l}|\le C|\mu|^{1/15}`$ for all k. For k = j this shows that the left hand side of (d), with 𝐪′ in place of 𝐪, is at most $`C|\mu|^{1/15}I_j^{1/2}`$. Moreover $`|𝐪'_k|_{[j]}\le2\min\{I_k^{1/2},I_j^{1/2}\}`$ for all k: if k ≥ j, then $`|𝐪'_k|_{[j]}\le(1+C|\mu|^{1/15})I_k^{1/2}`$ and I<sub>k</sub> ≤ 2I<sub>j</sub>. If k < j, then −𝐞<sub>k</sub> does not occur in the sum $`|𝐪'_k|_{[j]}`$, and for every l in this sum supp(l+𝐞<sub>k</sub>) contains an i ≥ j; so the factors $`(I_k/I_i)^{1/2}\ge(I_k/(2I_j))^{1/2}`$ and 1 in (34) give $`|𝐪'_k|_{[j]}\le C|\mu|^{1/15}\min\{I_j^{1/2},I_k^{1/2}\}`$. So it suffices to show

```math
|\xi_j(𝐪',\overline{𝐪'})|_{[j]}\le C|\mu|I_j^{1/2}.\qquad(36)
```

With $`|f|_1=\sum_l|f_l|`$ we have $`|fh|_{[j]}\le|f|_{[j]}|h|_1+|f|_1|h|_{[j]}`$ and $`|𝐪'_k|_1\le2I_k^{1/2}`$. Therefore

```math
|𝐪'^\gamma|_{[j]}\le|\gamma|2^{|\gamma|}\max_{i\in\mathrm{supp}\,\gamma}\min\{1,(I_j/I_i)^{1/2}\}\prod_kI_k^{d_k(\gamma)/2}.
```

By (33) $`2I_k^{1/2}\le2e^{-𝔯𝗁(k)}\le C_4k^{-3/2}`$. If $`n_1=n_1(\gamma)\ge j`$, then we separate one factor with the index n<sub>1</sub> and get $`2^{|\gamma|}\prod_kI_k^{d_k/2}\le2\,n_1^{3/2}e^{-𝔯𝗁(n_1)}C_4^{|\gamma|-1}\Pi(\gamma)^{-3/2}\le2C_5C_4^{|\gamma|}j^{3/2}e^{-𝔯𝗁(j)}\Pi(\gamma)^{-3/2}`$. If n<sub>1</sub> < j, then we use $`(I_j/I_i)^{1/2}`$, omit the factor I<sub>i</sub><sup>1/2</sup> from the product, and get for 2<sup>|γ|</sup> times the maximum times the product the bound $`2I_j^{1/2}\,i^{3/2}\,C_4^{|\gamma|-1}\,\Pi(\gamma)^{-3/2}\le2C_4^{|\gamma|}I_j^{1/2}j^{3/2}\Pi(\gamma)^{-3/2}`$. As $`e^{-𝔯𝗁(j)}\le2^{1/2}I_j^{1/2}`$, in both cases $`|𝐪'^\gamma|_{[j]}\le4C_5(2C_4)^{|\gamma|}I_j^{1/2}j^{3/2}\Pi(\gamma)^{-3/2}`$. Multiplying by $`\sup|\xi_{j,\gamma}|`$, summing over γ and using (9) and 2C<sub>4</sub> ≤ R we get (36).

(e) Let $`\varpi=-\mathrm{Im}\sum_k\bar q_kdq_k`$ on ℂ<sup>N</sup>. Then $`d\varpi=-\mathrm i\sum_kdq_k\wedge d\bar q_k`$, and by (27) ϖ is the form α of Theorem 2(e). Since Ξ preserves dϖ, the form Ξ<sup>\*</sup> ϖ − ϖ is closed, hence exact, on the real points of the polydisc $`\{|q_j|\le Rj^{-3/2}\}`$, which form a contractible set. So for the closed curve in 𝕋<sup>N</sup> on which θ<sub>j</sub> runs from 0 to 2π and the other angles are constant, the integral of 𝐪<sup>\*</sup> ϖ is equal to the integral of $`𝐪'^*\varpi=𝐊^*\alpha`$, which is 2πI<sub>j</sub> by Theorem 2(e). ∎

## 5. The limit N → ∞

We follow Section 6 of [B]. Let 𝒢 be the set of all v ∈ 𝒱 whose truncations $`(v_i,v_i')_{i\le N}`$ belong to 𝒢<sub>N</sub> for infinitely many N; then $`ℙ(𝒢)\ge1-C|\mu|^{1/100}`$. Let v ∈ 𝒢. The sign of ψ<sub>j</sub> and ψ<sub>j</sub><sup>(N)</sup> is fixed by ψ<sub>j</sub>′(0) > 0; since V<sup>(N)</sup> → V uniformly and the eigenvalues are simple, $`\lambda_j^{(N)}\to\lambda_j`$ and $`\psi_j^{(N)}\to\psi_j`$ uniformly on [0,π], and $`\|\psi_j^{(N)}\|_\infty,\|\psi_j\|_\infty\le C`$ by [B′], Lemma 2.

*Sections 6.1–6.3 of [B] apply with the changes stated in [B′], Section 4* (the choice of the signs just mentioned, and after (6.3) of [B] the sum $`\sum_j(1+\lambda_j^2)|𝐪_j(\theta)|^2`$ is used, because eigenvalues may be ≤ 0), with Proposition 5 in place of Proposition 5.2 of [B]. Of the tori 𝐪<sup>(N)</sup> only the bounds $`|𝐪_j^{(N)}|_{𝔴}\le Cj^{-3/2}`$, $`|𝐪_j^{(N)}|\le Cj^{-7/2}`$ and the assertions (a), (d), (e) are used there, and for (iv) also $`|𝐪_j^{(N)}-I_j^{1/2}e^{-\mathrm i\theta_j}|\le C|\mu|^{1/15}I_j^{1/2}+C|\mu|j^{-3/2}`$, which follows from (34) and Proposition 5(b). So along a subsequence $`𝐪_j^{(N)}\to𝐪_j`$ and $`\omega_j^{(N)}\to\omega_j`$, and $`𝒦(\theta)=\sum_j𝐪_j(\theta)\psi_j`$ has the properties (i)–(v) and is injective.

It remains to consider (vi). In the following lemma v ∈ 𝒱 is arbitrary, and $`\Xi^{(N)}=\mathrm{id}+\xi^{(N)}`$ is the map of Proposition 1 for P<sup>(N)</sup>, $`\xi_j^{(N)}=\sum_\gamma\xi^{(N)}_{j,\gamma}q^\gamma`$; coefficients with j > N or $`\mathrm{supp}\,\gamma\not\subset\{1,\dots,N\}`$ are defined to be 0. Ξ<sup>(N)</sup> does not depend on the actions.

**Lemma 6.** *For all j and γ the limit $`\xi_{j,\gamma}=\lim_{N\to\infty}\xi_{j,\gamma}^{(N)}`$ exists. Let $`\xi_j=\sum_\gamma\xi_{j,\gamma}q^\gamma`$ and $`R_1=\frac12R`$. Then Ξ = id+ξ is defined on $`𝔅=\{q\inℂ^{ℕ}:|q_j|\le R_1j^{-3/2}\}`$, $`|\xi_j|\le C|\mu|j^{-3/2}`$ there, and Ξ is injective on 𝔅.*

*Proof.* P<sub>γ</sub><sup>(N)</sup> and λ<sub>j</sub><sup>(N)</sup> converge for N → ∞, because $`\psi_j^{(N)}\to\psi_j`$ uniformly. We show by induction on |γ| that the solutions $`P_\gamma^{(N)}(t)`$ of (11) converge uniformly for t ∈ [0,1]. It suffices that {P,F}<sub>γ</sub> converges uniformly. (The sign of D<sub>γ</sub> for fast γ does not depend on N.) This is a sum over l and over the pairs (γ′,γ″) which produce γ by removing q<sub>l</sub> q̄<sub>l</sub>. For given l there are finitely many pairs, of degrees < |γ|, and their contributions converge by the induction hypothesis. By the summation in the proof of Proposition 1, $`\sum_{\gamma''}d_l(\gamma'')\tilde P_{\gamma''}\Pi(\gamma'')^{-3/2}\le2\varepsilon l^{-3}`$, and the same holds for γ′; as $`\Pi(\gamma)^{-3/2}=\Pi(\gamma')^{-3/2}\Pi(\gamma'')^{-3/2}l^3`$, the contribution of l is at most $`C(\gamma)l^{3-6}`$. So the terms with l > J contribute at most C(γ)J<sup>−2</sup>, uniformly in N and t. This proves the claim.

The coefficients of the solution $`x(\tau)=\mathrm{id}+\eta(\tau)`$ of (16) are determined degree by degree: X<sub>k</sub>(t) contains only monomials of degree ≥ 3, so the part of degree r of $`X_k(t)\circ(\mathrm{id}+\eta(t))`$ depends only on the parts of degree ≤ r−2 of the η<sub>j</sub>(t). A given coefficient of it, at q<sup>β</sup>, is a sum over the monomials of X<sub>k</sub>(t) and over the choices, for each of its factors q<sub>j</sub> or q̄<sub>j</sub>, of this factor or of a monomial of η<sub>j</sub> or η̄<sub>j</sub>, respectively. For fixed J the terms in which only modes j ≤ J occur in the factors which are replaced are finitely many, and they converge by induction. The other terms belong to coefficients F<sub>γ</sub> with k ∈ supp γ, |γ| ≤ |β|+1, which contain a mode n > J. By the estimate (15), and by (14) for the row n, they contribute at most

```math
C(\beta)\sum_{n>J}\ \sum_{\gamma:\,n\in\mathrm{supp}\,\gamma}\sup|F_\gamma(t)|\,r_0^{|\gamma|-2}\,\Pi(\gamma)^{-3/2}\le C(\beta)\sum_{n>J}2\varepsilon n^{-3}\le C(\beta)J^{-2},
```

uniformly in N and t. So the coefficients converge.

By (9) and Fatou's lemma $`\sum_\gamma|\xi_{j,\gamma}|R^{|\gamma|}\Pi(\gamma)^{-3/2}\le C|\mu|j^{-3/2}`$. This gives the bound for ξ<sub>j</sub>, and also $`\sup_jj^{3/2}|\xi_j(q)-\xi_j(q')|\le C|\mu|\sup_jj^{3/2}|q_j-q_j'|`$ on 𝔅, because $`|\gamma|2^{-|\gamma|}\le1`$. For C|μ| < 1 the map Ξ is injective. ∎

Now let v ∈ 𝒢. By (34), (35) we may assume, after passing to a further subsequence, that also the functions 𝐪′<sup>(N)</sup><sub>j</sub> converge, uniformly on 𝕋<sup>ℕ</sup>, to functions $`𝐪'_j=I_j^{1/2}e^{-\mathrm i\theta_j}(1+g_j(\theta))`$ with $`|g_j|\le C|\mu|^{1/15}`$; in particular $`\bigl||𝐪_j'(\theta)|^2/I_j-1\bigr|\le C|\mu|^{1/15}`$ for all j and θ. We have $`|𝐪'^{(N)}_n|\le2e^{-𝔯𝗁(n)}\le C_4n^{-3/2}\le\frac14R_1n^{-3/2}`$, and $`n^{3/2}e^{-𝔯𝗁(n)}\to0`$ for n → ∞. Hence the terms with |γ| > J or n<sub>1</sub>(γ) > J contribute to $`\xi^{(N)}_j(𝐪'^{(N)},\overline{𝐪'^{(N)}})`$ at most a quantity which tends to 0 for J → ∞, uniformly in N. The number of the other terms is finite. So we may pass to the limit in $`𝐪^{(N)}=\Xi^{(N)}(𝐪'^{(N)})`$ and obtain 𝐪 = Ξ(𝐪′). This is (vi).

*The corollaries.* The proofs in Section 7 of [B] do not change. For Corollary 2 let $`I_j^a=a_je^{-2𝔯𝗁(j)}`$, $`a_j\in[\frac12,1]`$; Ξ, m<sub>0</sub>, the boxes and the numbers n<sub>i</sub>, γ<sub>i</sub> do not depend on a. The Theorem is proved. ∎

*The angles, and different sequences.* By Fatou's lemma Proposition 5(d) holds also in the limit N → ∞:

```math
\bigl|𝐪_{j,-𝐞_j}-I_j^{1/2}\bigr|+\sum_{\substack{l\ne-𝐞_j\\\mathrm{supp}\,l\not\subset\{1,\dots,j-1\}}}|𝐪_{j,l}|\le C|\mu|^{1/15}I_j^{1/2}\qquad(j\ge1).\qquad\text{(36′)}
```

This is more than the first estimate in (iv). Lemma 7.1 of [C] and its proof are true here, with (36′) in place of (6.3) of [C], with the solutions u of (1) in place of the pairs (y,y<sub>t</sub>), and with the coordinates $`𝐪_j=\langle\psi_j,u\rangle`$ in place of (1.3) of [C]. Besides this estimate the proof uses only (i), that 𝒦 is a homeomorphism onto its image, that bounded solutions are determined by their initial values, that every orbit is dense in its torus, and (iii). So, for small |μ|, among the parametrisations of the torus with a linear flow 𝒦 is determined by the property (7.1) of [C] up to a translation of the angles; and *if v belongs to the sets 𝒢 of two different sequences (3), then the two tori have no common point.*

## 6. Actions of the order of a power of κ<sub>j</sub>

In the Theorem of Section 1 the actions decrease a little faster than every power of the lower bound for κ<sub>j</sub>. Now we show that a fixed, large power is sufficient, at the price of a weaker statement on the coordinates 𝐪′. We use the weights with losses of [C], Appendix C. *In particular, for random real analytic potentials there are tori of full dimension with exponentially decreasing actions.*

### 6.1 The result

Let $`\Upsilon:[0,\infty)\to[0,\infty)`$ be continuous, nondecreasing and concave with Υ(0) = 0, let c<sub>0</sub> > 0 and

```math
\kappa_i\ge c_0e^{-\Upsilon(i^2)}\qquad(i\ge1).\qquad(37)
```

**Theorem 7.** *Let (37) and (ND) hold, r ≥ 10<sup>6</sup>, M ≥ 2·10<sup>6</sup> and p<sub>max</sub> ≥ 2. There are C ≥ 1, R<sub>1</sub> ≥ 4 and μ<sub>0</sub> > 0, which depend on $`V_1,(\kappa_i),(\kappa_i'),\Upsilon,c_0,r,M`$ and p<sub>max</sub>, such that for 0 < |μ| ≤ μ<sub>0</sub> and every sequence with*

```math
\tfrac12j^{-M}e^{-2r\Upsilon(j^2)}\le I_j\le j^{-M}e^{-2r\Upsilon(j^2)}\qquad(j\ge1)\qquad(38)
```

*the assertions (i)–(v) hold as in the Theorem of Section 1, and in place of (vi)*

*(vi′) There is a map Ξ = id+ξ, defined and injective on $`\{q\inℂ^{ℕ}:|q_j|\le R_1j^{-3/2}\}`$, with $`|\xi_j|\le C|\mu|j^{-3/2}`$, which depends on v, μ, g, on the data $`V_1,(\kappa_i),(\kappa_i')`$ and on r, M, Υ(1), but not on (I<sub>j</sub>), and there are continuous functions $`𝐪'_j:𝕋^{ℕ}\toℂ`$, $`|𝐪_j'|\le R_1j^{-3/2}`$, with 𝐪 = Ξ(𝐪′), such that for all j ≥ 1*

```math
\sup_\theta\bigl|𝐪_j'(\theta)-I_j^{1/2}e^{-\mathrm i\theta_j}\bigr|\le C|\mu|^{1/15}j^{-M/4}e^{-\frac12r\Upsilon(j^2)},\qquad\sum_{\mathrm{supp}\,\lambda\not\subset\{1,\dots,j-1\}}\bigl|𝐪'_{j,\lambda}-I_j^{1/2}\delta_{\lambda,-𝐞_j}\bigr|\le C|\mu|^{1/15}I_j^{1/2},\qquad(39)
```

*where 𝐪′<sub>j,λ</sub> are the Fourier coefficients of 𝐪′<sub>j</sub>.*

*The Corollaries 1 and 2 of [B] hold with the same changes and with $`j^{-M}e^{-2r\Upsilon(j^2)}`$ in place of j<sup>−M</sup>. If v belongs to the sets 𝒢 of two different sequences (38), then the two tori have no common point.*

*Examples.* Υ(x) = a√x: $`\kappa_i\ge c_0e^{-ai}`$, *random real analytic potentials, with the actions $`j^{-M}e^{-2raj}`$.* More generally $`\Upsilon(x)=ax^{\theta/2}`$, 0 < θ ≤ 2: $`\kappa_i\ge c_0e^{-ai^\theta}`$, and the actions are $`j^{-M}e^{-2raj^\theta}`$; the case θ = 2 is included. $`\Upsilon(x)=K\log(1+\sqrt x)`$: polynomial decay as in [B], with a larger exponent. If $`\kappa_i=c_0e^{-\Upsilon(i^2)}`$, the actions are, up to a constant factor, j<sup>−M</sup> times a power of κ<sub>j</sub>. As Υ may be replaced by a larger concave function, the actions may also be $`j^{-M}e^{-2H(j^2)}`$ with any continuous concave function $`H:[0,\infty)\to[0,\infty)`$, H ≥ rΥ, H(0) = 0.

*Comparison with Section 1.* In the case (G) we have $`\kappa_i\ge c\,e^{-bi^\theta}`$ for every b > 0 with some c > 0. So Theorem 7 gives the actions $`j^{-M}e^{-2𝔯j^\theta}`$ for every 𝔯 > 0, as the Theorem of Section 1 does up to the factor j<sup>−M</sup>; but (vi) is stronger than (vi′). The meaning of (39) is explained in [C], Section C.1: 𝐪′<sub>j</sub> is the sum of $`I_j^{1/2}e^{-\mathrm i\theta_j}(1+O(|\mu|^{1/15}))`$ and of a function of the angles $`\theta_1,\dots,\theta_{j-1}`$, a part of the forced response, for which only the first estimate in (39) is proved.

### 6.2 The normal form

For γ and k ≥ 1 let $`\Lambda_k(\gamma)=\max\{1,n_1(\gamma)/k\}^{3/2}`$. *For every ρ ≥ 1*

```math
\sup_{k\le N}k^3\sum_\gamma d_k(\gamma)\,\Lambda_k(\gamma)\,\|P^{(N)}_\gamma\|_*\,\rho^{|\gamma|-2}\,\Pi(\gamma)^{-3/2}\le C(\rho)\,|\mu| .\qquad(40)
```

Indeed, as in the proof of Lemma 2.2 of [B] the sum over γ is at most

```math
|\mu|\sum_p2p\,\rho^{2p-2}\sum_{j_2,\dots,j_{2p}}\Lambda\,(kj_2\cdots j_{2p})^{-3/2}\,\Bigl\|\int_0^\pi\psi_k\psi_{j_2}\cdots\psi_{j_{2p}}dx\Bigr\|_*,\qquad\Lambda\le1+\sum_{i\ge2}\Bigl(\frac{j_i}k\Bigr)^{3/2}.
```

The summand 1 gives (6). For the summand $`(j_2/k)^{3/2}`$ the factor in front of the norm is $`k^{-3}(j_3\cdots j_{2p})^{-3/2}`$. We insert $`\psi_j=\sum_aU_{aj}\varphi_a`$, $`\varphi_a=\sqrt{2/\pi}\sin ax`$. By [B′], Lemma 2, $`\sum_j\|U_{aj}\|_*\le C`$, $`\sum_a\|U_{aj}\|_*\le C`$ and $`\sum_j\|U_{aj}\|_*j^{-3/2}\le Ca^{-3/2}`$. So the contribution to the inner sum is at most

```math
C^{2p}k^{-3}\sum_{a_1}\|U_{a_1k}\|_*\sum_{a_3,\dots,a_{2p}}\prod_{i\ge3}a_i^{-3/2}\sum_{a_2}\Bigl|\int_0^\pi\varphi_{a_1}\cdots\varphi_{a_{2p}}dx\Bigr|\le C_pk^{-3},
```

because for given $`a_1,a_3,\dots,a_{2p}`$ the integral is different from 0 for at most 2<sup>2p−1</sup> numbers a<sub>2</sub>. The same holds for the other i.

**Proposition 1′.** *Let 𝖳 ≥ 1 and A = 2C<sub>0</sub>+6. There is ε<sub>1</sub>(𝖳) > 0 such that for every N ≥ J<sub>\*</sub>, every ρ ≥ 1 and every real series $`P=\sum_{|\gamma|\ge4}P_\gamma q^\gamma`$ with coefficients in C<sup>1</sup>(𝒱<sub>N</sub>) and*

```math
\sup_kk^3\sum_\gamma d_k(\gamma)\,\Lambda_k(\gamma)\,\|P_\gamma\|_*\,\rho^{|\gamma|-2}\,\Pi(\gamma)^{-3/2}\le\varepsilon\le\varepsilon_1(𝖳)
```

*the following holds with $`R=e^{-A𝖳-1}\rho`$. For every v ∈ 𝒱<sub>N</sub> there is a real analytic symplectic map Ξ = id+ξ on $`\{|q_j|,|\bar q_j|\le Rj^{-3/2}\}`$ with $`(𝒩+P)\circ\Xi=𝒩+P'`$, where $`P'=\sum_{|\gamma|\ge4}P'_\gamma q^\gamma`$ is real, and for k ≤ N*

```math
k^3\sum_\gamma d_k(\gamma)\,\Lambda_k(\gamma)\,\|P'_\gamma\|_*\,(eR)^{|\gamma|-2}\,e^{𝖳|e(\gamma)|/4}\,\Pi(\gamma)^{-3/2}\le2\varepsilon ,\qquad(41)
```

```math
\sum_\gamma\sup_{𝒱_N}|\xi_{k,\gamma}|\,\Lambda_k(\gamma)\,R^{|\gamma|}\,\Pi(\gamma)^{-3/2}\le2e\,𝖳\,R\,\varepsilon\,k^{-3/2}.\qquad(42)
```

*Proof.* We follow the proof of Proposition 1 on the time interval [0,𝖳]. (12) and its proof are correct for all 0 ≤ t′ ≤ t, and $`\int_0^te^{-(t-t')|\gamma|}dt'\le|\gamma|^{-1}`$ for all t. Let $`q^\gamma=q^{\gamma'}q^{\gamma''}/(q_l\bar q_l)`$ with $`l\in\mathrm{supp}\,\gamma'\cap\mathrm{supp}\,\gamma''`$, and k ∈ supp γ′. Then

```math
\Lambda_k(\gamma)\le\Lambda_k(\gamma')\,\Lambda_l(\gamma''),
```

since $`n_1(\gamma)\le\max\{n_1(\gamma'),n_1(\gamma'')\}`$, $`n_1(\gamma'')/k=(n_1(\gamma'')/l)\cdot(l/k)`$ and l ≤ n<sub>1</sub>(γ′). So the summation gives $`u_r\le\varepsilon+2u_{r-2}^2`$ also for the numbers u<sub>r</sub> which are formed with the additional weight Λ<sub>k</sub>(γ). This proves (41), and the corresponding inequality for P(t) and F(t), 0 ≤ t ≤ 𝖳, with $`r_0:=eR=e^{-A𝖳}\rho`$.

For the k-th components of the transformation we use the norms $`|f|_{R,k}=\sum_\gamma\sup_{𝒱_N}|f_\gamma|\Lambda_k(\gamma)R^{|\gamma|}\Pi(\gamma)^{-3/2}`$ in place of |f|<sub>R</sub>. If in a monomial some factors q<sub>l</sub> or q̄<sub>l</sub> are replaced by monomials q<sup>ν<sub>l</sub></sup>, then for the same reason Λ<sub>k</sub> of the result is at most Λ<sub>k</sub> of the given monomial times $`\prod_l\Lambda_l(\nu_l)`$. Therefore, if $`|q_l+\eta_l|_{R,l},|\bar q_l+\bar\eta_l|_{R,l}\le r_0l^{-3/2}`$ for all l, then as in (15)

```math
|X_k(t)\circ(\mathrm{id}+\eta)|_{R,k}\le\sum_\gamma d_k(\gamma)\sup|F_\gamma(t)|\,\Lambda_k(\gamma)\,r_0^{|\gamma|-1}\,\Pi(\gamma)^{-3/2}k^{3/2}\le2\varepsilon r_0k^{-3/2},
```

and the estimate of the differences holds in the same way. So for ε ≤ ε<sub>1</sub>(𝖳) the equation $`x(\tau)=\mathrm{id}+\int_\tau^{𝖳}X_{F(t)}(x(t))dt`$, 0 ≤ τ ≤ 𝖳, has a unique solution id+η(τ) with $`|\eta_k|_{R,k},|\bar\eta_k|_{R,k}\le2\varepsilon𝖳r_0k^{-3/2}`$; this gives (42). The rest of the proof does not change. ∎

### 6.3 The KAM theorem with losses

*Numbers and weights.* We keep the definitions of Section 3 except for J<sub>n</sub>, β<sub>n,j</sub> and g<sub>n</sub>. Let $`c_2=\frac1{2000}`$, $`\hat\Upsilon(x)=\Upsilon(x^2)+\log(1+x)`$, $`m_{-1}=m_0/4`$, and for n ≥ −1 let J<sub>n</sub> > 0 be defined by $`\hat\Upsilon(J_n)=c_2m_n`$. Let

```math
\ell=\frac{4\log2}{15sc_2}<4\cdot10^5,\qquad𝖲_n(x)=\ell\,\bigl(\hat\Upsilon(x)-\hat\Upsilon(J_{n-1})\bigr)_+,\qquad\beta_{n,j}=e^{𝖲_n(j)},\qquad g_n(l)=\exp\bigl(s\,2^{-n-6}|e(l)|\bigr)\qquad(n\ge0).
```

As in [C], Section C.2, $`J_n\le2^{m_n/1000}`$, and $`\kappa_j\ge c_0e^{-c_2m_n}\ge2^{-m_n/2}`$ for j ≤ J<sub>n</sub>, if m<sub>0</sub> is large; β<sub>n,j</sub> ≥ 1 is nondecreasing in j and nonincreasing in n, β<sub>n,j</sub> = 1 for j ≤ J<sub>n−1</sub>, and the numbers $`𝖽_n(j)=\log(\beta_{n,j}/\beta_{n+1,j})`$ satisfy

```math
0\le𝖽_n(j)\le\bar{𝖽}_n:=\frac{\log2}{5s}\,m_n\quad(j\ge1),\qquad𝖽_n(j)=\bar{𝖽}_n\quad(j\ge J_n).\qquad(43)
```

g<sub>n</sub> is submultiplicative and g<sub>n</sub>(0) = 1. The classes c<sub>n</sub>(l), the boxes, the norms, the n-admissible vectors and the bad classes are defined as in Section 3, with the new numbers and weights. In the proof of Lemma 3 only $`J_n\le2^{m_n/1000}`$, (21), (22) and (H1) are used, and that J<sub>0</sub> is large. So this lemma holds. A monomial e<sub>μ</sub>, $`\mu=(l,m)\ne(0,0)`$, is now of *type R* at level n if l ≠ 0 and a<sub>n</sub>(μ) ≤ 2, or if e<sub>μ</sub> is one of the y<sub>j</sub>; otherwise it is of *type Q*.

**Theorem 8.** *There is m<sub>\*</sub>, which depends only on C<sub>0</sub> and Υ, with the following property. Let m<sub>0</sub> ≥ m<sub>\*</sub>, and let I<sub>j</sub> > 0 satisfy*

```math
I_j^{1/2}\beta_{n,j}\le\sqrt2\,I_i^{1/2}\beta_{n,i}\qquad(n\ge0,\ 1\le i\le j\le N).\qquad(44)
```

*Let B<sub>0</sub> be a box with (21), and let H<sub>0</sub> be as in Theorem 2 with (H1) and (H2) (with the present weights). Then the assertions of Theorem 2 hold with*

*(b′) $`\displaystyle\sum_{l\inℤ^\Lambda}V_k(l)^s\,|A_{k,l}|^s\,e^{s|l|/2}\le2^{-m_0/300}`$ for all k ∈ Λ, $`\displaystyle V_k(l)=\max\Bigl\{\beta_{0,k}^{-1},\max_{j\in\mathrm{supp}(l+𝐞_k)}\Bigl(\frac{I_k}{I_j}\Bigr)^{1/2}\Bigr\}`$,*

*in place of (b).* (The maximum over the empty set is 0, so $`V_k(-𝐞_k)=\beta_{0,k}^{-1}`$. The same convention is used in (47).)

*Proof.* We go through Section 3.4 again, with the changes which are made in the proof of Theorem 2′ in [C], Section C.2.

*One level.* E<sup>good</sup> and E<sup>bad</sup> now contain the monomials with l ≠ 0 and a<sub>n</sub>(μ) ≤ 2, whatever |m| is. For them l is n-admissible, and $`\{𝒩,e_\mu\}=-\mathrm i(l\cdot\omega)e_\mu`$. Nothing else changes.

*Transition to the next level.* The quotient of the weights of the levels n+1 and n for the row k and a monomial μ = (l,m) with k ∈ supp μ is at most

```math
\exp\Bigl(2s\,𝖽_n(k)-s\sum_jd_j(\mu)\,𝖽_n(j)-s\,2^{-n-7}|e(l)|\Bigr).
```

By (43) and d<sub>k</sub>(μ) ≥ 1 this is at most $`2^{m_n/5}`$; it is at most 1 if l = 0, because then d<sub>k</sub>(μ) ≥ 2; and it is at most $`2^{-(a-2)m_n/5}`$ if $`a=a_n(\mu)\ge3`$. A class of level n contains at most $`(3J_{n+1})^a`$ classes of level n+1 in which there are monomials with a<sub>n</sub>(μ) = a, and at most J<sub>n+1</sub>+1 if a ≤ 2 (Section 3.4). Hence Lemma C.1 of [C] holds here with the same bounds: 1 for the monomials with l = 0, $`\Theta_a\le2^{0.205m_n}`$ for a ≤ 2, $`\sum_{a\ge3}\Theta_a\le2^{-0.18m_n}`$; and for the monomials with |e(l)| > E<sub>n</sub> there is the additional factor $`\exp(-s2^{-n-7}E_n)`$. As in [C] the norms of ρ<sub>n</sub><sup>−1</sup>Q′ and $`\rho_n^{-1}Y_{200}`$ at the level n+1 are at most $`\frac14\epsilon_{n+1}`$, and the norm of $`\rho_n^{-1}B^{\rm bad}`$ is at most $`3\cdot2^{0.305m_n}(S_1+S_2+S_3)`$ with the sums $`S_1,S_2,S_3`$ of Section 3.4, where $`S_2,S_3\le2^{-m_n}`$.

*The measure.* By Lemma 3(c) $`𝔼(S_1\mid𝔉_n)\le2^{-2m_n}\|\hat b\|`$ on G<sub>n</sub>. By Markov's inequality $`ℙ(G_n\setminus G_{n+1})\le2^{-m_n}`$, because $`0.305-2+0.04<-1`$.

*The torus.* The construction in [C], Section C.2, does not depend on the choice of the classes: since g<sub>n</sub> ≥ 1, the norms [·]<sup>•</sup><sub>n,σ</sub> and $`[\![\cdot]\!]^\bullet_{n,\sigma}`$ used there are bounded by the norms of level n, (44) is the condition (C.5) of [C], and Lemma C.2 there concerns only the weights β<sub>n,j</sub>. This gives (b′), (a) and (e). (c) and (d) follow from (25) and Lemma 3(b) as in Section 3.4. ∎

### 6.4 Proof of Theorem 7

*Preparations.* Let $`𝗁(x)=r\Upsilon(x^2)+\frac M2\log x`$ for x ≥ 1 and $`𝖡=\frac M2-\ell`$. (In this section 𝗁 is this function.) So $`\frac12e^{-2𝗁(j)}\le I_j\le e^{-2𝗁(j)}`$, and r ≥ 2ℓ, $`\frac M2-2\ell\ge2\cdot10^5`$, 𝖡 ≥ 6·10<sup>5</sup>. For 1 ≤ i ≤ j and n ≥ 0

```math
0\le𝖲_n(j)-𝖲_n(i)\le\ell\bigl(\Upsilon(j^2)-\Upsilon(i^2)\bigr)+\ell\log\tfrac ji,\qquad(45)
```

so 𝗁−𝖲<sub>n</sub> is nondecreasing and (44) holds. As $`𝖲_0(j)\le\ell\hat\Upsilon(j)`$,

```math
I_j^{1/2}\beta_{0,j}\le(1+j)^\ell j^{-M/2}e^{-(r-\ell)\Upsilon(j^2)}\le2^\ell j^{-𝖡}e^{-\frac12r\Upsilon(j^2)}.\qquad(46)
```

We put $`𝖳=4(r\Upsilon(1)+M)`$, $`C_6=2^{\ell+2}`$, and choose r<sub>0</sub>, depending on M only, with

```math
r_0\ge8^{1/s}e^{1+M/2},\qquad R=e^{-1}r_0\ge2C_6 ;\qquad\text{then}\quad\rho=e^{A𝖳}r_0,\quad R_1=\tfrac12R .
```

By (40) Proposition 1′ can be applied to P<sup>(N)</sup> with ε = C|μ|, if |μ| is small. Let Ξ = Ξ<sup>(N)</sup> and P′ be the resulting map and series. The coordinates (27), the scale ς<sub>0</sub> and the boxes B<sub>0</sub> are those of Section 4.1. (21) holds because of $`\kappa_j\ge2^{-m_n/2}`$ for j ≤ J<sub>n</sub>, and (H1) as in Section 4.1.

**Lemma 9.** *For m<sub>0</sub> large on each of the boxes $`\bigl\|[\![\varsigma_0^{-1}P']\!]_{0,1}\bigr\|_{g_0}\le C_2\,J_0\,\varsigma_0^{-s}|\mu|^s`$, where C<sub>2</sub> does not depend on N and m<sub>0</sub>.*

*Proof.* We follow the proof of Lemma 4. With the present 𝗁, β<sub>0,j</sub> and with (41) we get

```math
T_{k,\gamma}\le C|\mu|\,r_0^2\Bigl(\frac{\mathrm e}{r_0}\Bigr)^qe^{-𝖳|e|/4}\,k^{-3}\prod_in_i^{3/2}\,\exp(𝖤),\qquad𝖤=𝗁(k)-\sum_{i\ge2}𝗁(n_i)+\sum_{i\ge1}𝖲_0(n_i)-2𝖲_0(k).
```

Let 𝗎 = 𝗁−𝖲<sub>0</sub>. Then

```math
𝖤=-\bigl[(𝗁-2𝖲_0)(n_1)-(𝗁-2𝖲_0)(k)\bigr]+𝗎(n_1)-\sum_{i\ge2}𝗎(n_i),
```

and by (45) and r ≥ 2ℓ the bracket is at least $`(\frac M2-2\ell)\log\frac{n_1}k`$. Since $`𝖲_0(x)=\ell\hat\Upsilon(x)-\ell\min\{\hat\Upsilon(x),\hat\Upsilon(J_{-1})\}`$, we have $`𝗎(x)=𝗎_1(x^2)+𝗎_2(x)`$ with

```math
𝗎_1(y)=(r-\ell)\Upsilon(y)+\ell\min\bigl\{\Upsilon(y)+\log(1+\sqrt y),\ \hat\Upsilon(J_{-1})\bigr\},\qquad𝗎_2(x)=\tfrac M2\log x-\ell\log(1+x).
```

The function log(1+√y) is concave. So 𝗎<sub>1</sub> is concave and nondecreasing on [0,∞) with 𝗎<sub>1</sub>(0) = 0; hence it is subadditive, and $`𝗎_1(y)\le y\,𝗎_1(1)\le(r\Upsilon(1)+\ell)\,y`$ for y ≥ 1. From $`n_1^2\le|e|+\sum_{i\ge2}n_i^2`$ we get $`𝗎_1(n_1^2)\le\sum_{i\ge2}𝗎_1(n_i^2)+(r\Upsilon(1)+\ell)|e|`$. For x ≥ 1 we have $`𝖡\log x-\ell\le𝗎_2(x)\le𝖡\log x`$, and $`n_1^2\le(|e|+q)n_2^2`$, $`\log(|e|+q)\le|e|+q`$. So $`𝗎_2(n_1)-\sum_{i\ge2}𝗎_2(n_i)\le𝖡(|e|+q)+\ell q-𝖡\sum_{i\ge3}\log n_i`$. As $`𝖡+\ell=\frac M2`$, together

```math
𝖤\le-\bigl(\tfrac M2-2\ell\bigr)\log\frac{n_1}k+\bigl(r\Upsilon(1)+\tfrac M2\bigr)|e|+\tfrac M2q-𝖡\sum_{i\ge3}\log n_i .
```

With $`k^{-3}n_1^{3/2}n_2^{3/2}\le(n_1/k)^3`$ and the choice of 𝖳 and r<sub>0</sub>

```math
T_{k,\gamma}\le C|\mu|\Bigl(\frac{e^{1+M/2}}{r_0}\Bigr)^qe^{-|e|}\Bigl(\frac k{n_1}\Bigr)^{\frac M2-2\ell-3}\prod_{i\ge3}n_i^{-𝖡+\frac32},\qquad T_{k,\gamma}^s\le C|\mu|^s\,8^{-q}\,e^{-s|e|}\Bigl(\frac k{n_1}\Bigr)^2\prod_{i\ge3}n_i^{-4}.
```

This is (28), with a better factor e<sup>−s|e|</sup>. Now $`g_0(l(\gamma))=\exp(s2^{-6}|e|)`$, and Steps 2 and 3 of the proof of Lemma 4 do not change. ∎

m<sub>0</sub> is chosen by (29), and (30) holds. By (44) and Lemma 9 Theorem 8 can be applied on every box B<sub>0</sub>. The sets 𝒢′<sub>N</sub> and 𝒢<sub>N</sub> are defined as in Section 4.2, with the present numbers J<sub>n</sub>.

*The tori.* Let v ∈ 𝒢<sub>N</sub>, let A<sub>j</sub> be the functions of Theorem 8, $`𝐪'_j=I_j^{1/2}e^{-\mathrm i\theta_j}(1+\overline{A_j})`$ and 𝐪 = Ξ(𝐪′). The Fourier coefficient of 𝐪<sub>j</sub>′ at $`\lambda=-(l+𝐞_j)`$ is $`I_j^{1/2}(\delta_{l,0}+\overline{A_{j,l}})`$. So (b′) and (30) give

```math
\sum_\lambda𝖵_j(\lambda)\,\bigl|𝐪'_{j,\lambda}-I_j^{1/2}\delta_{\lambda,-𝐞_j}\bigr|\,e^{|\lambda|/2}\le C|\mu|^{1/15}I_j^{1/2},\qquad𝖵_j(\lambda)=\max\Bigl\{\beta_{0,j}^{-1},\max_{i\in\mathrm{supp}\,\lambda}\Bigl(\frac{I_j}{I_i}\Bigr)^{1/2}\Bigr\}.\qquad(47)
```

*Proposition 5 holds for these tori, with $`|𝐪'_j|_{𝔴}\le C_6j^{-5/2}`$ in place of the first estimate in (b).* The proof is the one of [C], Section C.4:

* (b) Let λ ≠ 0 and i = max supp λ. If i ≤ j, then $`i\le j\beta_{0,j}𝖵_j(\lambda)`$. If i > j, then $`𝖵_j(\lambda)\ge(I_j/I_i)^{1/2}\ge2^{-1/2}(i/j)^{M/2}\ge i/(2j)`$. So $`𝔴(\lambda)\le2j\beta_{0,j}𝖵_j(\lambda)e^{|\lambda|/2}`$, and by (47), (46) $`|𝐪_j'|_{𝔴}\le I_j^{1/2}(e^{1/2}j+C|\mu|^{1/15}j\beta_{0,j})\le2jI_j^{1/2}\beta_{0,j}\le2^{\ell+1}j^{1-𝖡}\le C_6j^{-5/2}`$ for |μ| small. As 2C<sub>6</sub> ≤ R, (42) gives $`|𝐪_j-𝐪'_j|_{𝔴}\le C|\mu|j^{-3/2}`$.
* (a), (e) do not change. In the proof of (c) C<sub>4</sub> is replaced by C<sub>6</sub>, and $`|\lambda_i^{(N)}𝐪'_i|\le(i^2+C_0)C_6'i^{-𝖡}\le Ci^{-3/2}`$ with $`C_6'=2^{\ell+1}`$.
* (d) If $`\mathrm{supp}\,\lambda\not\subset\{1,\dots,j-1\}`$, then there is i ∈ supp λ with i ≥ j, so I<sub>i</sub> ≤ 2I<sub>j</sub> and $`𝖵_k(\lambda)\ge(I_k/(2I_j))^{1/2}`$ for every k. By (47) the sum of $`|𝐪'_{k,\lambda}-I_k^{1/2}\delta_{\lambda,-𝐞_k}|`$ over these λ is at most $`C|\mu|^{1/15}I_j^{1/2}`$. For k = j this shows that the left hand side of (d), with 𝐪′ in place of 𝐪, is at most $`C|\mu|^{1/15}I_j^{1/2}`$. The vector −𝐞<sub>k</sub> is among these λ only if k ≥ j, and then I<sub>k</sub> ≤ 2I<sub>j</sub>; so $`|𝐪'_k|_{[j]}\le2I_j^{1/2}`$ for all k. With $`|𝐪_i'|_1\le C_6i^{-3/2}`$ it follows that

```math
|𝐪'^\gamma|_{[j]}\le|\gamma|\cdot2I_j^{1/2}\,C_6^{|\gamma|}\,\Pi(\gamma)^{-3/2}\max_{i\in\mathrm{supp}\,\gamma}i^{3/2}\le2I_j^{1/2}j^{3/2}\,(2C_6)^{|\gamma|}\,\Lambda_j(\gamma)\,\Pi(\gamma)^{-3/2},
```

  and (42) gives $`|\xi_j(𝐪',\overline{𝐪'})|_{[j]}\le C|\mu|I_j^{1/2}`$, which is (36).

*The limit N → ∞.* We follow Section 5. For (iv) the estimate $`|𝐪_j^{(N)}-I_j^{1/2}e^{-\mathrm i\theta_j}|\le C|\mu|^{1/15}j^{-3/2}`$ is used, which follows from (47), (46) and (b). So (i)–(v) hold. Lemma 6 and its proof hold for the map Ξ of Proposition 1′ (the time interval is [0,𝖳]). By (b) we may assume that the functions 𝐪<sub>j</sub>′<sup>(N)</sup> and all their Fourier coefficients converge, uniformly on 𝕋<sup>ℕ</sup>, to 𝐪′<sub>j</sub> and its Fourier coefficients. Since $`|𝐪_n'^{(N)}|\le C_6n^{-5/2}`$, 2C<sub>6</sub> ≤ R, the terms with |γ| > J or n<sub>1</sub>(γ) > J contribute to $`\xi_j^{(N)}(𝐪'^{(N)},\overline{𝐪'^{(N)}})`$ at most $`C(2^{-J}+J^{-1})`$, and we get 𝐪 = Ξ(𝐪′) as in Section 5. (47) holds also in the limit, because m<sub>0</sub> and β<sub>0,j</sub> do not depend on N. The first estimate in (39) follows from $`𝖵_j(\lambda)\ge\beta_{0,j}^{-1}`$ and (46), as 𝖡 ≥ M/4. If $`\mathrm{supp}\,\lambda\not\subset\{1,\dots,j-1\}`$, then there is i ∈ supp λ with i ≥ j, so I<sub>i</sub> ≤ 2I<sub>j</sub> and $`𝖵_j(\lambda)\ge2^{-1/2}`$; this gives the second estimate. So (vi′) is proved.

*Different sequences give disjoint tori, and the corollaries.* By Proposition 5(d) the estimate (36′) holds here, too, and what is said at the end of Section 5 applies without change. The proofs of Corollary 1 and Corollary 2(a) do not change. In the proof of Corollary 2(b) the tori 𝒯<sub>a</sub>, a ∈ S<sub>i</sub>, are pairwise disjoint, and S<sub>i</sub> is uncountable, since it has positive measure. Theorem 7 is proved. ∎

### 6.5 Without the condition (ND)

If (ND) is not assumed, the Theorem of Section 1 and Theorem 7 remain true in the sense of [B′], Theorem B: *for every bounded V<sub>1</sub>, all κ<sub>i</sub>′ ≥ 0 with $`\sum_i\kappa_i'<\infty`$ and every η > 0 there are C<sub>η</sub> and μ<sub>η</sub> > 0 such that for 0 < |μ| ≤ μ<sub>η</sub> the assertions hold with C = C<sub>η</sub> for all v in a set of probability at least $`1-\eta-C_\eta|\mu|^{1/100}`$; the assertions of Corollary 1 (with a constant which depends on v) and of Corollary 2(b) hold for almost every v.* (The map Ξ in (vi) and (vi′) may depend also on η, because C<sub>0</sub> does; it does not depend on (I<sub>j</sub>). The dependence on η can be avoided as in [B′], remark after Theorem B: Propositions 1 and 1′ use only the first two bounds in (4), and these hold on all of 𝒱 without (ND). With a separate constant for them in the definition of "fast" and in A, Ξ does not depend on η.) Indeed, (ND) was used only for (5), and (5) only for (H1) on the boxes B<sub>0</sub>. Proposition 4 of [B′] is true for all κ<sub>i</sub> > 0 with $`\sum_i\kappa_i<\infty`$; its proof does not use a lower bound for κ<sub>i</sub>. So for given η there is a compact set 𝒱<sub>η</sub> ⊂ 𝒱 of probability at least 1−η, such that (5) holds, with constants which depend on η, for the potentials near the V<sub>v</sub>, v ∈ 𝒱<sub>η</sub>, and (H1) holds on all boxes B<sub>0</sub> which contain the first N coordinates of a point of 𝒱<sub>η</sub>, if m<sub>0</sub> and N are large. The rest is the proof of Theorem B in [B′].

## 7. What this does and does not settle

*What is proved.* For the nonlinear Schrödinger equation on [0,π] with Dirichlet conditions, small |μ|, and a random multiplicative potential (2) with independent, uniformly distributed Fourier coefficients there are, with high probability, invariant tori of full dimension with an *explicit* rate of decay of the actions, also if the intervals for the coefficients of cos 2ix decrease much faster than every power of i<sup>−1</sup>. If $`\kappa_i\ge c_0e^{-\Upsilon(i^2)}`$ with a concave function Υ, the actions can be of the exact order $`j^{-M}e^{-2r\Upsilon(j^2)}`$ with r ≥ 10<sup>6</sup> and M ≥ 2·10<sup>6</sup> (Theorem 7), so for random real analytic potentials with $`\kappa_i\ge c_0e^{-ai}`$ of the order $`j^{-M}e^{-2raj}`$. With actions which decrease a little faster than every power of the assumed lower bound for κ<sub>j</sub> we have in addition a precise description in the normal form coordinates (Theorem of Section 1); for random real analytic potentials this is possible for the order $`e^{-2𝔯j^\theta}`$ with every θ ∈ (1,2), 𝔯 > 0. The probability is at least $`1-C|\mu|^{1/100}`$ under the condition (ND); without it we have no rate: for every η > 0 the probability is at least $`1-\eta-C_\eta|\mu|^{1/100}`$ if 0 < |μ| ≤ μ<sub>η</sub>, and the assertions of the Corollaries 1 and 2(b) hold for almost every v (Section 6.5).

In 1998 Bourgain wrote about the tori of full dimension for the Schrödinger equation with a "typical" potential (constructed by J. Pöschel and by himself) that there is "a very rapidly (hardly explicit) decay of the amplitudes", and that "refining the techniques to reach a more realistic decay condition is certainly a most interesting project" (*On nonlinear Schrödinger equations*, Publ. Math. IHÉS S88 (1998), 11–21, p. 20). For random potentials with polynomially decreasing Fourier coefficients [B] gives a polynomial decay of the actions. For smoother random potentials the present text gives actions which decrease like a fixed large power of the lower bound for the random coefficients.

In 1996 Bourgain constructed, for the wave equation $`u_{tt}-u_{xx}+Vu+\varepsilon f(u)=0`$ with Dirichlet conditions and "typical real analytic V", almost periodic solutions with a full set of frequencies, for amplitudes with |a<sub>j</sub>| → 0 "sufficiently fast" (Geom. Funct. Anal. 6 (1996), Proposition 6.1.3, p. 229). The decay conditions are not made explicit there, and he writes that it "looks worthwhile to try to reorganize it in order to get results for a less restrictive assumption" (p. 230). Theorem 7 gives an explicit condition of this kind for the Schrödinger equation and for random real analytic potentials with independent coefficients; for the wave equation see [C], Theorem 5.

*Not settled.*

1. *Slower decay for smooth potentials.* In all our theorems the actions are, for large j, smaller than a large power of κ<sub>j</sub>. In particular we get no tori with polynomially decreasing actions for random analytic potentials. The obstacle is the one which is described for the wave equation in [C], Section 8, item 3: at the level with the precision 2<sup>−m</sup> such a potential provides parameters only for the modes j ≤ Cm, and terms with four factors in modes which are slightly larger than Cm are not small relative to the action in whose equation they occur. For the exponent r ≥ 10<sup>6</sup> in Theorem 7 there is no reason but the method.

2. *Potentials with $`\kappa_i\le Ce^{-ai^\theta}`$, θ > 2.* The proofs use that the function Υ (or 𝖧 in Section 3) is concave in the variable j<sup>2</sup>. For θ > 2 the terms $`q_k\bar q_a\bar q_bq_c`$ with $`k^2=a^2+b^2-c^2`$ are too large already at the level 0. In the Theorem of Section 1 also θ = 2 is excluded: for 𝗁(x) = x<sup>2</sup> and bounded c the product of the amplitudes in these terms is not small relative to I<sub>k</sub>, however large a, b are: $`(I_aI_bI_c/I_k)^{1/2}`$ is of the order $`e^{-2𝔯c^2}`$. So Lemma 2 is false. (The coefficients $`\int\psi_k\psi_a\psi_b\psi_c\,dx`$ tend to 0 for a, b → ∞, but our bounds contain only e(γ) and do not use this.) In Theorem 7 the factor j<sup>−M</sup> in the actions helps.

3. *Deterministic potentials*, for instance one fixed analytic V. If only the even coefficients are random and the potential is large and not symmetric, (ND) can fail ([B′], Remark 2); then we have only the statement of Section 6.5.

4. *The full coefficients.* For ⟨ψ<sub>j</sub>,u(t)⟩ we have only the bound Cj<sup>−7/2</sup>, as in [B]. If the potential is analytic one expects much more. We have not examined this. In the coordinates q′ of (vi) every point of the torus satisfies $`|q_j'|^2=I_j(1+O(|\mu|^{1/15}))`$ for all j. In the situation of Theorem 7 we prove this only up to a function of the angles of the lower modes.

5. What is said in Section 8 of [B] and in Section 6, item 4, of [B′] on the constants, the uniqueness, the stability and the measure of the tori applies here as well, except for the numbers: by (29) $`|\mu|\le C_2^{-1000}2^{-44m_0}`$.

*Sources.* The method is that of [B], [B′] and [C], and what is said there about the work of others applies here. In particular: the normalization flow is due to D. Treschev (*Normalization flow*, arXiv:2303.02992v2, (1.6), (2.9)–(2.12)); the parameters v<sub>i</sub> are those of J. Bourgain (*Construction of approximative and almost periodic solutions of perturbed linear Schrödinger and wave equations*, Geom. Funct. Anal. 6 (1996), 201–230, (4.16), (4.17)). For the quintic Schrödinger equation on the circle with a random Fourier multiplier in place of the potential Z. Tong and Y. Li (arXiv:2610.22072v4) obtain tori with polynomially decreasing actions; there the random numbers v<sub>j</sub> are uniformly distributed in one fixed interval and do not decrease with j. We have found no earlier result with an explicit rate for an equation with a time independent, non-constant multiplicative potential. (J. Rui, AIP Advances 13 (2023), 035235, Theorem 1.1, has an explicit super-exponential rate for a potential which is almost periodic in time; this theorem was read by the auditor of the present section, see `AUDIT-NLS-RAPID-DECAY-B.md`, Section 11. The preprint SSRN 5554672 of S. Li, P. Wang and X. Wu on the wave equation was not accessible to us.) This is a statement on our search, see Section 9 of [B].
