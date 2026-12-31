*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build) that was given only the statement of the claim and the open literature. It did not see `NOTE-WAVE-RANDOM-POTENTIAL.md` or the reports on it. The claim is Theorem 1 of that note for the cubic equation, V_1 = 0 and M large depending on K, with the actions prescribed up to a factor 1+o(1). The proof is different: it needs no normal form, and terms with small divisors are kept and controlled by a conditional expectation on small cells of the parameters, an idea of Tong and Li that both proofs use. Two other AI agents, started by the author, read an earlier version, and their remarks are worked in. The coordinating AI agent then read this text line by line and found no gap. It is unrefereed, and no human has checked it. sha256 of the original file: 76b3f4d090e976781b43905a894845c64403c9089e46540f65893b409448eeaa; only three phrases about the order that the agent was given are changed here. The second part is `INDEPENDENT-PROOF-WAVE-ANALYTIC.md`.*

*Display version of 31 December 2026: simple formulas are written as plain text, because GitHub renders only a limited number of formulas per page. The content is unchanged.*

# Full-dimensional invariant tori with polynomially decaying actions for the 1D cubic wave equation with a random potential

**Verdict: proved.** The full claim is proved below. The proof has not been refereed.

---

## 1. Result

**Setting.** On 0 < x < π, with Dirichlet conditions and y real,

```math
y_{tt}-y_{xx}+V(x)y+\mu y^3=0 ,\qquad V=V_v(x)=-2\sum_{i\ge 1}v_i\cos(2ix),\qquad(1.1)
```

with v<sub>i</sub> independent and uniform on [−κ<sub>i</sub>,κ<sub>i</sub>]. λ<sub>j</sub>(V)<sup>2</sup> (λ<sub>j</sub> > 0) and ψ<sub>j</sub> are the Dirichlet eigenvalues and the real normalised eigenfunctions of −d<sup>2</sup>/dx<sup>2</sup>+V. For a sequence (I<sub>j</sub>) of actions put $`a_j=(2I_j/\lambda_j)^{1/2}`$. 𝕋<sup>ℕ</sup> carries the product topology.

> **Claim** (the statement which was to be proved or disproved). Let κ<sub>i</sub> ≥ c<sub>0</sub>i<sup>−K</sup> with K > 1, c<sub>0</sub> > 0, and let ∑<sub>i</sub> κ<sub>i</sub> be smaller than a small absolute constant. There is M = M(K) < ∞ such that for every sequence with $`j^{-M}/2\le I_j\le j^{-M}`$ and all small μ (depending on K, c<sub>0</sub>, M), with probability at least 1−o(1) as μ → 0, there are a continuous injective map $`(Y,Z):𝕋^{ℕ}\to H^1_0(0,\pi)\times L^2(0,\pi)`$ and rationally independent ω<sub>j</sub> = λ<sub>j</sub>(V)+o(1), uniformly in j, such that (i) for every θ the function y(t) = Y(θ+tω) is a solution of (1.1) with y<sub>t</sub>(t) = Z(θ+tω); (ii) the j-th action of the torus is I<sub>j</sub>(1+o(1)), uniformly in j; (iii) the Fourier coefficient of θ ↦ ⟨ψ<sub>j</sub>,Y(θ)⟩ at e<sup>−iθ<sub>j</sub></sup> is $`\frac{a_j}2(1+o(1))`$, uniformly in j.

> **Theorem 1.** There is an absolute constant r<sub>\*</sub> > 0 (here r<sub>\*</sub> = 1/2560) with the following property. Let K > 1, c<sub>0</sub> > 0, κ<sub>i</sub> ≥ c<sub>0</sub>i<sup>−K</sup> for all i ≥ 1, ∑<sub>i</sub> κ<sub>i</sub> ≤ r<sub>\*</sub>, and let M ≥ 10<sup>9</sup>(K+1). There is $`\mu_0=\mu_0(K,c_0)>0`$ such that for every 0 < μ ≤ μ<sub>0</sub> and **every** sequence with 0 < I<sub>j</sub> ≤ j<sup>−M</sup> (j ≥ 1) there is an event G with
> ```math
> P(G)\ \ge\ 1-\mu^{1/6000},
> ```
> and for every v ∈ G there are frequencies ω = (ω<sub>j</sub>)<sub>j≥1</sub> and a continuous injective map $`(Y,Z):𝕋^{ℕ}\to H^1_0(0,\pi)\times L^2(0,\pi)`$ such that
>
> * (0) $`|\omega_j-\lambda_j(V)|\le \mu^{1/40}/j`$ for all j, and the ω<sub>j</sub> are rationally independent;
> * (i) for every θ ∈ 𝕋<sup>ℕ</sup>, y(t) = Y(θ+tω), t ∈ ℝ, is a solution of (1.1) in $`C(ℝ;H^1_0)\cap C^1(ℝ;L^2)`$ and y<sub>t</sub>(t) = Z(θ+tω);
> * (ii) the j-th action $`\frac1{2\pi}\oint\int_0^\pi z\,dy\,dx:=\frac1{2\pi}\int_0^{2\pi}\langle Z,\partial_{\theta_j}Y\rangle_{L^2}\,d\theta_j`$ over the j-th basic cycle of the torus (the other angles are fixed and arbitrary) is **equal** to I<sub>j</sub>, for every j;
> * (iii) the Fourier coefficient of θ ↦ ⟨ψ<sub>j</sub>,Y(θ)⟩ at e<sup>−iθ<sub>j</sub></sup> is $`\frac{a_j}2(1+\vartheta_j)`$ with |ϑ<sub>j</sub>| ≤ μ<sup>1/40</sup> for all j;
> * (iv) with an absolute constant C, $`\|(Y,Z)(\theta)-(Y,Z)(\theta')\|_{H^1_0\times L^2}\le C\sum_j(jI_j)^{1/2}|\theta_j-\theta'_j|`$ for all θ, θ′ ∈ ℝ<sup>ℕ</sup>, and the difference between (Y,Z) and the torus of the linear equation with the same actions is at most $`C\mu^{1/40}\sum_j I_j^{1/2}`$ in H<sup>1</sup><sub>0</sub>×L<sup>2</sup>, uniformly on 𝕋<sup>ℕ</sup>.

By (iv) the curves θ<sub>j</sub> ↦ Y(θ) ∈ H<sup>1</sup><sub>0</sub> are Lipschitz, so the derivative in (ii) exists for almost every θ<sub>j</sub> and is bounded.

> **Corollary 2** (almost every potential, all small μ). Let K, c<sub>0</sub>, (κ<sub>i</sub>), M be as in Theorem 1 and fix a sequence 0 < I<sub>j</sub> ≤ j<sup>−M</sup>. For almost every $`v\in\prod_i[-\kappa_i,\kappa_i]`$ there is μ<sub>1</sub>(v) > 0 such that for **every** 0 < μ ≤ μ<sub>1</sub>(v) the statements (0)–(iv) of Theorem 1 hold with c(μ)I<sub>j</sub> in place of I<sub>j</sub> (also in a<sub>j</sub>) and with 2μ<sup>1/40</sup> in place of μ<sup>1/40</sup>, where the number c(μ) depends on μ only and $`1\le c(\mu)\le1+\mu^{1/13000}`$.

Corollary 2 is a short consequence of Theorem 1, of the Borel–Cantelli lemma and of the homogeneity of the nonlinearity; see Section 10.5.

In particular the Claim holds with M(K) = 10<sup>9</sup>(K+1): only the upper bound I<sub>j</sub> ≤ j<sup>−M</sup> is used, so the sequences with $`j^{-M}/2\le I_j\le j^{-M}`$ are covered. No attempt was made to optimise M, μ<sub>0</sub> or the exponents 1/40, 1/6000. The event G depends on the sequence (I<sub>j</sub>) and on μ; μ<sub>0</sub> and the bound for P(G) do not depend on the sequence.

**Idea of the proof.** The torus is found by a KAM iteration in the complex coordinates z<sub>j</sub>, uniformly for the systems with N modes, N → ∞. Two points make polynomial decay sufficient.

1. *Quasi-norms with a small exponent.* Fourier coefficients are measured in ℓ<sup>s</sup> with a tiny absolute exponent s. If Ms ≫ 1, a torus with |z<sub>j</sub>| ∼ j<sup>−M/2</sup> has finite ℓ<sup>s</sup> size, with room for a polynomial weight. A small divisor ≥ 2<sup>−H</sup> then costs only the factor 2<sup>sH</sup>.
2. *Small divisors are not excluded but postponed.* At scale H all Fourier modes whose divisor is < 2<sup>−H</sup> are left in the perturbation. One such failure has probability ≤ 2<sup>−H/4</sup>, uniformly in the mode, and this gain is **not** raised to the power s. Hence, on average over small cells of the parameter space, the total ℓ<sup>s</sup> size of the postponed terms is ≤ 2<sup>−H/4</sup>, which is much smaller than any power 2<sup>−CsH</sup> needed by the iteration. No Diophantine condition is imposed on the frequency of the torus.

**Conventions.** C denotes absolute constants ≥ 1, which may differ at each occurrence; dependence on other quantities is always displayed. log<sub>2</sub> is the logarithm to base 2. "H<sub>0</sub> large" means: larger than a constant which depends only on K and c<sub>0</sub>; H<sub>0</sub> is a multiple of log<sub>2</sub>(1/μ), see (6.2). Such lower bounds for H<sub>0</sub> are imposed finitely many times, and they never depend on the number N of modes, on the mode index j, on the iteration step or on the sequence (I<sub>j</sub>). The letter K is always the exponent in κ<sub>i</sub> ≥ c<sub>0</sub>i<sup>−K</sup>; Fourier indices are denoted by k. Some letters denote several objects, which the context separates: P(·) is the probability, P without argument the perturbation (3.3), and $`P_a,P_{\le1},P_{\ge2}`$ are projections; D is a parameter domain, Df a derivative and D<sub>i</sub> a series in Section 8.4; A<sub>j</sub> are amplitudes, but A, B in Section 4.3 are series; Y is the map of Theorem 1, the function in (3.1), and a series in (5.3); η<sub>jl</sub> are coefficients (Section 2) and η is a number (Section 9); [[·]] is the norm (4.5) of Hamiltonians and [[·]] the norm (9.4) of maps.

**Reductions.** Since $`j^{-M}\le j^{-M_1}`$ for M ≥ M<sub>1</sub>, we may and do assume that M = M<sub>1</sub>(K), the number defined in (6.1), which is ≤ 10<sup>9</sup>(K+1). Replacing y by μ<sup>−1/2</sup> y we obtain the equation

```math
y_{tt}-y_{xx}+V(x)y+y^3=0,\qquad(1.2)
```

for which the prescribed actions are μI<sub>j</sub>. We put

```math
A_j:=(\mu I_j)^{1/2},\qquad 0< A_j\le \mu^{1/2}j^{-M/2}.\qquad(1.3)
```

---
## 2. The linear operator

Let $`\varphi_j(x)=\sqrt{2/\pi}\,\sin jx`$, j ≥ 1. A direct computation gives, for $`V_v=-2\sum_i v_i\cos 2ix`$,

```math
\int_0^\pi\varphi_j V_v\varphi_l\,dx=W(v)_{jl}:=v_{(j+l)/2}-v_{|j-l|/2},\qquad v_a:=0\ \text{ if } a\notin\{1,2,3,\dots\}.\qquad(2.1)
```

The right side makes sense for every v ∈ ℓ<sup>∞</sup>(ℕ; ℂ), and $`|W(v)_{jl}|\le2|v|_\infty`$, W(v)<sub>jj</sub> = v<sub>j</sub>. Put r<sub>\*</sub> := 1/2560. For l ≠ j,

```math
|l^2-j^2|\ge3,\qquad \sum_{l\ge1,\,l\ne j}\frac1{|l^2-j^2|}\le2 .\qquad(2.2)
```

(For l < j: $`\sum_{l<j}\frac1{(j-l)(j+l)}\le\frac{1+\ln j}{j}\le1`$; for l > j: $`\sum_{n\ge1}\frac1{n(n+2j)}\le\sum_n\frac1{n(n+2)}=\frac34`$.)

**Lemma 2.1.** For v ∈ ℓ<sup>∞</sup>(ℕ; ℂ), |v|<sub>∞</sub> ≤ 4r<sub>\*</sub>, and j ≥ 1 there are Λ<sub>j</sub>(v) ∈ ℂ and (η<sub>jl</sub>(v))<sub>l≥1</sub> with η<sub>jj</sub> = 1 such that:

* (a) $`l^2\eta_{jl}+\sum_{l'}W(v)_{ll'}\eta_{jl'}=\Lambda_j\eta_{jl}`$ for all l ≥ 1; $`\ |\Lambda_j-j^2|\le4|v|_\infty`$; $`\ |\eta_{jl}|\le 5|v|_\infty/|j^2-l^2|`$ for l ≠ j.
* (b) Λ<sub>j</sub> and η<sub>jl</sub> are continuous on $`\{|v|_\infty\le4r_*\}\subset\ell^\infty`$ and are analytic functions of ζ when v depends analytically on finitely many complex parameters ζ and stays in this ball.
* (c) If |v|<sub>∞</sub> ≤ 2r<sub>\*</sub>, d ∈ ℓ<sup>∞</sup>(ℕ; ℂ), |d|<sub>∞</sub> ≤ 1, then $`\big|\frac{d}{d\zeta}\Lambda_j(v+\zeta d)|_{\zeta=0}-d_j\big|\le\frac1{16}`$.
* (d) If v is real and $`\sum_i|v_i|\le r_*`$, then $`\Lambda_j(v)=\lambda_j(V_v)^2`$ and $`\psi_j=c_j\sum_l\eta_{jl}\varphi_l`$, $`c_j=(\sum_l\eta_{jl}^2)^{-1/2}`$, is a real normalised eigenfunction for λ<sub>j</sub>(V<sub>v</sub>)<sup>2</sup>. The ψ<sub>j</sub> form an orthonormal basis of L<sup>2</sup>(0,π) and ψ<sub>j</sub> ∈ H<sup>2</sup>∩H<sup>1</sup><sub>0</sub>.

*Proof.* Fix j, let $`\varrho=|v|_\infty\le4r_*=1/640`$, and consider on $`𝒳=\{(\Lambda,\eta):|\Lambda-j^2|\le\frac12,\ \eta=(\eta_l)_{l\ne j},\ |\eta|_1:=\sum|\eta_l|\le1\}`$ the map (Λ,η) ↦ (Λ′,η′),
```math
\Lambda'=j^2+W_{jj}+\sum_{l'\ne j}W_{jl'}\eta_{l'},\qquad \eta'_l=-\frac{W_{lj}+\sum_{l'\neq j}W_{ll'}\eta_{l'}}{l^2-\Lambda}.
```
By (2.2), $`|l^2-\Lambda|\ge\frac56|l^2-j^2|`$. Hence $`|\Lambda'-j^2|\le4\varrho\le\frac12`$, $`|\eta'_l|\le 4\varrho\cdot\frac65/|l^2-j^2|\le5\varrho/|l^2-j^2|`$ and |η′|<sub>1</sub> ≤ 10ϱ ≤ 1. For two elements of 𝒳,
```math
|\Lambda'-\tilde\Lambda'|\le2\varrho|\eta-\tilde\eta|_1,\qquad |\eta'-\tilde\eta'|_1\le\sum_{l\ne j}\Big(\frac{6}{5}\,\frac{2\varrho|\eta-\tilde\eta|_1}{|l^2-j^2|}+\frac{36}{25}\,\frac{4\varrho|\Lambda-\tilde\Lambda|}{|l^2-j^2|^2}\Big)\le5\varrho|\eta-\tilde\eta|_1+4\varrho|\Lambda-\tilde\Lambda| .
```
So the map is a contraction with constant 7ϱ ≤ ½ in the metric $`|\Lambda-\tilde\Lambda|+|\eta-\tilde\eta|_1`$. Its fixed point gives (a). The map depends Lipschitz continuously on v ∈ ℓ<sup>∞</sup>, uniformly on 𝒳, which gives continuity; the iterates starting from (j<sup>2</sup>,0) are analytic in the parameters and converge uniformly, which gives (b).

(c) $`\Lambda_j=j^2+v_j+g_j(v)`$ with $`g_j=\sum_{l'\ne j}W_{jl'}\eta_{jl'}`$, $`|g_j|\le2\varrho\cdot5\varrho\cdot2=20\varrho^2`$. For |ζ| < 2r<sub>\*</sub> we have |v+ζd|<sub>∞</sub> ≤ 4r<sub>\*</sub>, so $`|g_j(v+\zeta d)|\le320r_*^2`$ and Cauchy's estimate gives $`|\frac{d}{d\zeta}g_j|_{\zeta=0}|\le160r_*=\frac1{16}`$.

(d) V<sub>v</sub> is continuous with $`|V_v|\le2\sum|v_i|\le2r_*`$, the iterates above are real, and $`u=\sum_l\eta_{jl}\varphi_l\in L^2`$. By (a), $`l^2\eta_{jl}=\Lambda_j\eta_{jl}-\langle\varphi_l,V_vu\rangle`$ is square summable in l, so u ∈ H<sup>2</sup>∩H<sup>1</sup><sub>0</sub> and −u″ + V<sub>v</sub> u = Λ<sub>j</sub> u. By the min–max principle $`|\lambda_n^2-n^2|\le2r_*`$ for all n. Since |Λ<sub>j</sub>−j<sup>2</sup>| ≤ ½ and |n<sup>2</sup>−j<sup>2</sup>| ≥ 3 for n ≠ j, we get Λ<sub>j</sub> = λ<sub>j</sub><sup>2</sup>. The rest is standard. □

We put $`\lambda_j(v):=\Lambda_j(v)^{1/2}`$ (principal branch), $`c_j(v)=(\sum_l\eta_{jl}^2)^{-1/2}`$ and $`\psi_j(v)=c_j\sum_l\eta_{jl}\varphi_l`$ also for complex |v|<sub>∞</sub> ≤ 4r<sub>\*</sub>. By (a), $`|\Lambda_j-j^2|\le\frac1{160}`$ and $`|\sum_{l\ne j}\eta_{jl}^2|\le(10\varrho)^2\le\frac1{4096}`$. Hence these functions are analytic in the sense of (b), |c<sub>j</sub>| ≤ 2, and, since |λ<sub>j</sub>+j| ≥ j,

```math
|\lambda_j(v)-j|\le\frac1{160\,j},\qquad |\lambda_j(v)|\ge0.99\,j .\qquad(2.3)
```

(No complex conjugation is used in the definition of c<sub>j</sub> and ψ<sub>j</sub>.) For complex |v|<sub>∞</sub> ≤ 4r<sub>\*</sub> let
```math
\Omega_{j_1j_2j_3j_4}(v):=\int_0^\pi\psi_{j_1}\psi_{j_2}\psi_{j_3}\psi_{j_4}\,dx .
```

**Lemma 2.2.** There is an absolute constant C<sub>2</sub> with
```math
\sum_{b\ge1}b^{1/2}\sup_{|v|_\infty\le4r_*}|\Omega_{b\,j_1j_2j_3}(v)|\le C_2\,(j_1j_2j_3)^{1/2}\qquad(j_1,j_2,j_3\ge1).
```

*Proof.* Put e<sub>jj</sub> = 1 and $`e_{jl}=|j^2-l^2|^{-1}`$ for l ≠ j. By Lemma 2.1(a), |η<sub>jl</sub>| ≤ e<sub>jl</sub> (as 5ϱ ≤ 1), and e<sub>jl</sub> = e<sub>lj</sub>. For all j
```math
\sum_{l\ge1}e_{jl}(l/j)^{1/2}\le5.\qquad(2.4)
```
Indeed the terms l ≤ j contribute at most 1+1, and the terms l = j+n at most $`\sum_{n\ge1}\frac{(1+n/j)^{1/2}}{n(n+2j)}\le\sum_{n\ge1}\frac{(1+n)^{1/2}}{n(n+2)}\le\sum_n n^{-3/2}\le 3`$.

The integral $`\int_0^\pi\varphi_{b'}\varphi_{i'}\varphi_{j'}\varphi_{l'}dx`$ is bounded by $`\frac{4}{\pi^2}\cdot\pi\le2`$ and vanishes unless ±b′±i′±j′±l′ = 0 for some choice of the signs. So for given (i′,j′,l′) there are at most 8 admissible b′, and they satisfy $`b'\le i'+j'+l'\le3i'j'l'`$. Using |c<sub>j</sub>| ≤ 2 and (2.4) (first for the sum over b, with e<sub>bb′</sub> = e<sub>b′b</sub>, then for the sums over i′, j′, l′),
```math
\sum_bb^{1/2}\sup_v|\Omega_{bj_1j_2j_3}|\le16\cdot2\sum_{i',j',l'}e_{j_1i'}e_{j_2j'}e_{j_3l'}\sum_{b'}\sum_bb^{1/2}e_{bb'}\le160\cdot8\sqrt3\sum_{i',j',l'}e_{j_1i'}e_{j_2j'}e_{j_3l'}(i'j'l')^{1/2}\le160\cdot8\sqrt3\cdot125\,(j_1j_2j_3)^{1/2},
```
where b′ runs over the admissible values only. □

---
## 3. The systems with N modes

Let N ≥ 1 and v = (v<sub>1</sub>,…,v<sub>N</sub>), identified with $`(v_1,\dots,v_N,0,0,\dots)`$. For real v in the box $`\prod_{i\le N}[-\kappa_i,\kappa_i]`$ consider the Galerkin system in the eigenbasis of V<sub>v</sub> (which depends on N),

```math
\ddot y_j+\lambda_j^2y_j+\int_0^\pi\psi_jY^3dx=0\quad(1\le j\le N),\qquad Y=\sum_{l\le N}y_l\psi_l .\qquad(3.1)
```

With p<sub>j</sub> = ẏ<sub>j</sub> it is the Hamiltonian system $`\dot y_j=\partial_{p_j}H`$, $`\dot p_j=-\partial_{y_j}H`$ of $`H=\frac12\sum(p_j^2+\lambda_j^2y_j^2)+\frac14\int_0^\pi Y^4dx`$. Introduce

```math
z_j=\Big(\frac{\lambda_j}2\Big)^{1/2}y_j+\frac{i}{(2\lambda_j)^{1/2}}\,p_j,\qquad y_j=\frac{z_j+\bar z_j}{(2\lambda_j)^{1/2}},\qquad p_j=\frac1i\Big(\frac{\lambda_j}2\Big)^{1/2}(z_j-\bar z_j).\qquad(3.2)
```

Then $`\sum_jdy_j\wedge dp_j=i\sum_jdz_j\wedge d\bar z_j`$, the equations are $`\dot z_j=-i\,\partial_{\bar z_j}H`$, $`\dot{\bar z}_j=i\,\partial_{z_j}H`$, and

```math
H=\sum_{j\le N}\lambda_jz_j\bar z_j+P,\qquad P=\frac14\int_0^\pi\Big(\sum_{j\le N}(2\lambda_j)^{-1/2}(z_j+\bar z_j)\psi_j\Big)^4dx .\qquad(3.3)
```

**Letters.** From now on z = (z<sub>j</sub>) and z̄ = (z̄<sub>j</sub>) are treated as independent complex variables; the *real* phase space is $`\{\bar z_j=\overline{z_j}\}`$. Let 𝔏 = {1,…,N}×{+,−}. For a letter 𝔞 = (j,σ) write [𝔞] = j, $`\bar{𝔞}=(j,-\sigma)`$, χ(𝔞) = σe<sub>j</sub> ∈ ℤ<sup>N</sup>, and z<sub>(j,+)</sub> = z<sub>j</sub>, z<sub>(j,−)</sub> = z̄<sub>j</sub>. So a point of the (complex) phase space is ζ = (ζ<sub>𝔞</sub>) ∈ ℂ<sup>𝔏</sup>. We use the two norms

```math
|\zeta|_0=\sum_{𝔞}|\zeta_{𝔞}|\ \le\ |\zeta|_1=\sum_{𝔞}[𝔞]\,|\zeta_{𝔞}| .\qquad(3.4)
```

For a function G(ζ) let X<sub>G</sub> be its Hamiltonian vector field: $`(X_G)_{(j,+)}=-i\,\partial_{(j,-)}G`$, $`(X_G)_{(j,-)}=i\,\partial_{(j,+)}G`$. With

```math
\{F,G\}:=-i\sum_{j}\big(\partial_{(j,+)}F\,\partial_{(j,-)}G-\partial_{(j,-)}F\,\partial_{(j,+)}G\big)\qquad(3.5)
```

one has $`\frac{d}{dt}G=\{G,F\}`$ along the flow Φ<sup>t</sup><sub>F</sub> of X<sub>F</sub>.

**The torus.** Let
```math
z_0(\theta)\inℂ^{𝔏},\qquad z_0(\theta)_{(j,\pm)}=A_je^{\mp i\theta_j},\quad \theta\in𝕋^N;\qquad T=z_0(𝕋^N);\qquad J_j:=z_j\bar z_j-A_j^2 .\qquad(3.6)
```
By (3.2), $`z_j=A_je^{-i\theta_j}`$ means $`y_j=(2/\lambda_j)^{1/2}A_j\cos\theta_j`$, $`p_j=-(2\lambda_j)^{1/2}A_j\sin\theta_j`$, so
```math
\oint p_j\,dy_j=2\pi A_j^2=2\pi\,\mu I_j\quad\text{over }\theta_j\in[0,2\pi].\qquad(3.7)
```
T does not depend on v and is the torus of the linear equation with actions A<sub>j</sub><sup>2</sup> = μI<sub>j</sub>. For ρ > 0 let
```math
𝒯_\rho:=\{z_0(\theta)+h:\ \theta\in𝕋^N,\ h\inℂ^{𝔏},\ |h|_0<\rho\},
```
an open neighbourhood of T in ℂ<sup>𝔏</sup>. For ω ∈ ℂ<sup>N</sup> put $`\langle\omega,J\rangle=\sum_j\omega_jJ_j`$. Hamiltonians are considered modulo constants, so that by (3.3) H = ⟨λ,J⟩+P.

---
## 4. Majorants, quasi-norms, brackets and flows

Throughout this section N is fixed, but **no constant depends on N**. s is a number with 0 < s ≤ 1/100 (fixed in (6.1)).

### 4.1 The basis U<sub>k</sub> J<sup>m</sup>

For k ∈ ℤ<sup>N</sup> let
```math
U_k:=\prod_{k_j>0}z_j^{k_j}\prod_{k_j<0}\bar z_j^{\,|k_j|},\qquad J^m:=\prod_jJ_j^{m_j}\ (m\inℕ_0^N),\qquad |k|_1=\sum_j|k_j|.
```
Every monomial in (z,z̄) is $`U_k\prod_j(z_j\bar z_j)^{c_j}=U_k\prod_j(A_j^2+J_j)^{c_j}`$, so every polynomial has a unique representation $`\sum c_{k,m}U_kJ^m`$. We have the rules

```math
U_kU_{k'}=U_{k+k'}\prod_{j:\,k_jk'_j<0}(A_j^2+J_j)^{\min(|k_j|,|k'_j|)},\qquad(4.1)
```
```math
\partial_{𝔞}U_k=|k_j|\,U_{k-\chi(𝔞)}\ \text{ if }\sigma k_j>0,\quad =0\text{ otherwise};\qquad \partial_{𝔞}J_l=\delta_{jl}\,U_{-\chi(𝔞)}\qquad(𝔞=(j,\sigma)).\qquad(4.2)
```

In particular products and derivatives of polynomials whose coefficients in this basis are ≥ 0 have again coefficients ≥ 0 in this basis, and ∂<sub>𝔞</sub>(U<sub>k</sub> J<sup>m</sup>) contains only terms U<sub>k−χ(𝔞)</sub> J<sup>m′</sup>. We call |m|<sub>1</sub> the *J-degree*. On T we have J = 0 and $`U_k(z_0(\theta))=A^{|k|}e^{-ik\cdot\theta}`$ with $`A^{|k|}:=\prod_jA_j^{|k_j|}`$.

Let D be an open set of parameters v ∈ ℂ<sup>N</sup>. We consider series
```math
G=\sum_{(k,m)\neq(0,0)}c_{k,m}(v)\,U_kJ^m,\qquad c_{k,m}:D\toℂ\text{ bounded and analytic},\qquad(4.3)
```
modulo constants. P<sub>a</sub> G, P<sub>≤1</sub> G, P<sub>≥2</sub> G denote the parts of J-degree a, ≤ 1, ≥ 2. The **majorant** of G on D is the series with constant coefficients
```math
|G|=|G|_D:=\sum\sup_{v\in D}|c_{k,m}(v)|\,U_kJ^m .
```
A series with constant coefficients ≥ 0 is called *nonnegative*. For nonnegative B and G as in (4.3) we write G ≺ B if each coefficient of |G| is at most the corresponding coefficient of B.

### 4.2 The quasi-norm

For a nonnegative B, letters 𝔟, 𝔞<sub>1</sub>, …, 𝔞<sub>p</sub> and k ∈ ℤ<sup>N</sup>, let
```math
B[𝔟;𝔞_1\dots𝔞_p]_k\in[0,\infty]
```
be the k-th Fourier coefficient (coefficient of e<sup>−ik·θ</sup>) of $`\partial_{𝔟}\partial_{𝔞_1}\cdots\partial_{𝔞_p}B`$ at z<sub>0</sub>(θ); that is, A<sup>|k|</sup> times the coefficient of U<sub>k</sub> J<sup>0</sup> in $`\partial_{𝔟}\partial_{𝔞_1}\cdots\partial_{𝔞_p}B`$. It is ≥ 0, and by (4.2):

```math
\text{a term }U_{k'}J^m\text{ of }B\text{ contributes to }B[𝔟;𝔞_1\dots𝔞_p]_k\text{ only if }k'=k+\chi(𝔟)+\sum_i\chi(𝔞_i)\ \text{ and }\ |m|_1\le p+1.\qquad(4.4)
```

A *weight* is a function $`w(k)=\prod_j\xi_j^{-s|k_j|}`$ on ℤ<sup>N</sup> with numbers 0 < ξ<sub>j</sub> ≤ 1. Then w ≥ 1, w(0) = 1, w(k+k′) ≤ w(k)w(k′). For G as in (4.3), a weight w and ρ > 0 let

```math
g_{p,k}(G;\rho):=\frac{\rho^{p-1}}{p!}\ \sup_{𝔞_1,\dots,𝔞_p}\ \sum_{𝔟}\,[𝔟]\ |G|[𝔟;𝔞_1\dots𝔞_p]_k ,\qquad [[G]]_{w,\rho}:=\sum_{p\ge0}\sum_{k\inℤ^N}w(k)\,g_{p,k}(G;\rho)^s .\qquad(4.5)
```

We call the g<sub>p,k</sub> the *entries* of G. If it is necessary to indicate the parameter domain we write [[G]]<sub>w,ρ;D</sub>. The entries with p = 0 describe the vector field on T, those with p = 1 its first derivative on T, etc.

**Lemma 4.1.** (a) If G ≺ B then $`[[G]]_{w,\rho}\le[[B]]_{w,\rho}`$. $`[[\sum_iG_i]]\le\sum_i[[G_i]]`$ for finite and countable sums. [[cG]] = |c|<sup>s</sup>[[G]]. If r<sub>k,m</sub>(v) are analytic with |r<sub>k,m</sub>| ≤ R, then $`[[\sum r_{k,m}c_{k,m}U_kJ^m]]\le R^s[[G]]`$; in particular P<sub>a</sub>, P<sub>≤1</sub>, P<sub>≥2</sub> and the restriction to any set of indices (k,m) do not increase [[·]].

(b) For 0 < ρ′ ≤ ρ: $`[[G]]_{w,\rho'}\le(\rho/\rho')^s[[G]]_{w,\rho}`$. If G = P<sub>≥2</sub> G then $`[[G]]_{w,\rho'}\le[[G]]_{w,\rho}`$. If w′ ≤ w then $`[[G]]_{w',\rho}\le[[G]]_{w,\rho}`$.

(c) If G = ∑<sub>j</sub> c<sub>j</sub> J<sub>j</sub> then $`j\,\sup_D|c_j|\le[[G]]_{w,\rho}^{1/s}`$ for all j.

(d) Let f = [[G]]<sub>w,ρ</sub> < ∞. For v ∈ D the series G and its termwise derivatives converge absolutely on 𝒯<sub>ρ</sub>, G is analytic there, and with $`\|B\|_{0\to1}:=\sup_{𝔞}\sum_{𝔟}[𝔟]|B_{𝔟𝔞}|`$ for matrices,
```math
|X_G(\zeta)|_1\le\rho f^{1/s}\ \ (\zeta\in𝒯_\rho),\qquad \|DX_G(\zeta)\|_{0\to1}\le f^{1/s}\ \ (\zeta\in𝒯_{\rho/2}).
```

*Proof.* (a) The coefficients of $`\partial_{𝔟}\partial_{𝔞_1}\cdots(U_kJ^m)`$ are ≥ 0, so the entries are monotone and countably subadditive in |G|; and $`(\sum x_i)^s\le\sum x_i^s`$. The sum ∑<sub>i</sub> G<sub>i</sub> is meant coefficientwise. If ∑<sub>i</sub> [[G<sub>i</sub>]] < ∞, it converges absolutely and uniformly on D (so the coefficients of the sum are again bounded and analytic), because every coefficient is controlled by an entry: for m ≠ 0 the coefficient c<sub>k,m</sub> contributes $`\ge\sup_D|c_{k,m}|\,m!\,A^{|k|}A^m`$ to $`\sum_{k''}|G|[𝔟;𝔞_1\ldots𝔞_p]_{k''}`$ if (𝔟,𝔞<sub>1</sub>,…,𝔞<sub>p</sub>) contains (j,+) exactly m<sub>j</sub> times; for m = 0, k<sub>j</sub> ≠ 0 it contributes $`\sup_D|c_{k,0}|\,|k_j|A^{|k|}/A_j`$ to an entry with p = 0; and all A<sub>j</sub> > 0. The other statements are clear.

(b) The entries with p ≥ 1 do not increase when ρ decreases, those with p = 0 are multiplied by ρ/ρ′, and they vanish if G = P<sub>≥2</sub> G by (4.4).

(c) $`|G|[(j,-);(j,+)]_0\geq\sup|c_j|`$, so $`g_{1,0}(G;\rho)\ge j\sup|c_j|`$, and w(0) = 1.

(d) Let ζ = z<sub>0</sub>(θ)+h, |h|<sub>0</sub> < ρ, and $`x_{(j,\pm)}=A_j+|h_{(j,\pm)}|`$. Then |ζ<sub>𝔞</sub>| ≤ x<sub>𝔞</sub> and $`|J_j(\zeta)|=|A_je^{-i\theta_j}h_{(j,-)}+A_je^{i\theta_j}h_{(j,+)}+h_{(j,+)}h_{(j,-)}|\le x_{(j,+)}x_{(j,-)}-A_j^2=J_j(x)`$. So the absolute values of the terms of G and of its termwise derivatives at ζ are bounded by the corresponding terms of |G| at x. All Taylor coefficients of U<sub>k</sub> J<sup>m</sup> at the point $`x^0=(A_{[𝔞]})_{𝔞}=z_0(0)`$ are ≥ 0; hence
```math
\sum_{𝔟}[𝔟]\,\partial_{𝔟}|G|(x)=\sum_{p}\frac1{p!}\sum_{𝔞_1,\dots,𝔞_p}|h_{𝔞_1}|\cdots|h_{𝔞_p}|\sum_k\sum_{𝔟}[𝔟]\,|G|[𝔟;𝔞_1\dots𝔞_p]_k\le\sum_p|h|_0^p\,\rho^{1-p}\sum_kg_{p,k}(G;\rho)\le\rho\sum_{p,k}g_{p,k}\le\rho f^{1/s},
```
because $`\sum x_i\le(\sum x_i^s)^{1/s}`$ and w ≥ 1. Moreover $`|G|(x^0)=\sum_{k\ne0}|c_{k,0}|A^{|k|}\le\sum_{𝔟}A_{[𝔟]}\partial_{𝔟}|G|(x^0)<\infty`$ and $`|G|(x)-|G|(x^0)=\int_0^1\sum_{𝔟}|h_{𝔟}|\partial_{𝔟}|G|(x^0+\tau|h|)d\tau<\infty`$. This proves absolute convergence and the first bound. The convergence is locally uniform, because for h near a given h<sup>0</sup> one can use the common point with the coordinates $`A_{[𝔞]}+|h^0_{𝔞}|+\epsilon`$, ϵ > 0 small, in place of x. In the same way, for |h|<sub>0</sub> < ρ/2,
```math
\sum_{𝔟}[𝔟]\,\partial_{𝔟}\partial_{𝔞}|G|(x)\le\sum_p\frac{|h|_0^p}{p!}(p+1)!\,\rho^{-p}\sum_kg_{p+1,k}(G;\rho)\le\sum_p(p+1)2^{-p}\sum_kg_{p+1,k}\le f^{1/s}.\qquad\square
```

### 4.3 Brackets

For nonnegative A, B let
```math
\langle A,B\rangle:=\sum_{𝔠\in𝔏}\partial_{𝔠}A\;\partial_{\bar{𝔠}}B ,
```
a nonnegative series (modulo constants; its coefficients lie in [0,∞], and by (b) below they are finite if the quasi-norms of A and B are finite).

**Lemma 4.2.** (a) {A,B} ≺ ⟨|A|,|B|⟩. (b) For nonnegative A, B and 0 < ρ′ < ρ
```math
[[\langle A,B\rangle]]_{w,\rho'}\le2\Big(\frac{\rho^2}{\rho'(\rho-\rho')}\Big)^s[[A]]_{w,\rho}[[B]]_{w,\rho}.
```

*Proof.* (a) By bilinearity it is enough to compare {𝖠,𝖡} with ⟨𝖠,𝖡⟩ for 𝖠 = U<sub>k</sub> J<sup>m</sup>, 𝖡 = U<sub>k′</sub> J<sup>m′</sup>. By (4.2), $`\{J_j,U_{k'}\}=ik'_jU_{k'}`$, $`\{U_k,J_j\}=-ik_jU_k`$, {J<sub>j</sub>,J<sub>l</sub>} = 0. So
```math
\{𝖠,𝖡\}=J^{m+m'}\{U_k,U_{k'}\}+i\sum_j(m_jk'_j-m'_jk_j)J^{m+m'-e_j}U_kU_{k'} .
```
On the other hand, by the Leibniz rule and $`\sum_{𝔠:[𝔠]=j}z_{\bar{𝔠}}\,\partial_{\bar{𝔠}}U_{k'}=|k'_j|U_{k'}`$,
```math
\langle𝖠,𝖡\rangle=J^{m+m'}\sum_{𝔠}\partial_{𝔠}U_k\partial_{\bar{𝔠}}U_{k'}+\sum_j(m_j|k'_j|+m'_j|k_j|)J^{m+m'-e_j}U_kU_{k'}+U_kU_{k'}\sum_{𝔠}\partial_{𝔠}J^m\,\partial_{\bar{𝔠}}J^{m'} ,
```
with all products nonnegative in the basis. The coefficients of {U<sub>k</sub>,U<sub>k′</sub>} are bounded by those of $`\sum_{𝔠}\partial_{𝔠}U_k\partial_{\bar{𝔠}}U_{k'}`$ by (3.5) and the triangle inequality. This gives (a).

(b) Let $`\alpha_{p,k}=g_{p,k}(A;\rho)`$, $`\beta_{p,k}=g_{p,k}(B;\rho)`$, $`\gamma_{p,k}=g_{p,k}(\langle A,B\rangle;\rho)`$. By the Leibniz rule, $`\partial_{𝔟}\partial_{𝔞_1}\cdots\partial_{𝔞_p}\langle A,B\rangle`$ is the sum over S ⊂ {1,…,p} and 𝔠 of
```math
\big(\partial_{𝔟}\partial_{𝔞_S}\partial_{𝔠}A\big)\big(\partial_{𝔞_{S^c}}\partial_{\bar{𝔠}}B\big)+\big(\partial_{𝔞_S}\partial_{𝔠}A\big)\big(\partial_{𝔟}\partial_{𝔞_{S^c}}\partial_{\bar{𝔠}}B\big).
```
Fourier coefficients of products on T are convolutions of nonnegative sequences. For |S| = a the first term gives, for each pair k<sub>1</sub>+k<sub>2</sub> = k,
```math
\sum_{𝔠}\Big(\sum_{𝔟}[𝔟]A[𝔟;𝔞_S𝔠]_{k_1}\Big)B[\bar{𝔠};𝔞_{S^c}]_{k_2}\le(a+1)!\,\rho^{-a}\alpha_{a+1,k_1}\cdot(p-a)!\,\rho^{1-p+a}\beta_{p-a,k_2},
```
where we took the supremum over 𝔠 in the first factor and used 1 ≤ [𝔠] in the second one. There are $`\frac{p!}{a!(p-a)!}`$ sets S with |S| = a. The second term is treated in the same way with the roles of A and B exchanged. So
```math
\gamma_{p,k}\le\sum_{a=0}^p\ \sum_{k_1+k_2=k}\big[(a+1)\,\alpha_{a+1,k_1}\beta_{p-a,k_2}+(p-a+1)\,\alpha_{a,k_1}\beta_{p-a+1,k_2}\big].
```
Let x = ρ′/ρ. Then $`g_{p,k}(\langle A,B\rangle;\rho')=x^{p-1}\gamma_{p,k}`$ and $`(p+1)x^{p-1}\le x^{-1}(1+x+\dots+x^p)\le\frac1{x(1-x)}`$. Taking the s-th power (subadditive), multiplying by $`w(k)\le w(k_1)w(k_2)`$ and summing over p and k we get (b), since (p,a) ↦ (a+1,p−a) and (p,a) ↦ (a,p−a+1) are injective. □

If A, B are as in (4.3) with finite [[A]]<sub>w,ρ</sub>, [[B]]<sub>w,ρ</sub>, then by Lemma 4.2 and the proof of Lemma 4.1(a) the coefficients of {A,B} are series which converge absolutely and uniformly on D; so {A,B} is again of the form (4.3).

For nonnegative F, G let L<sub>F</sub> G := ⟨G,F⟩. For ad<sub>F</sub> G := {G,F} we have $`\mathrm{ad}_F^l\,G\prec L_{|F|}^l|G|`$.

**Lemma 4.3.** For nonnegative F, G and l ≥ 1: $`\ \big[\big[\tfrac1{l!}L_F^lG\big]\big]_{w,\rho/2}\le\big(3\,[[F]]_{w,\rho}\big)^l\,[[G]]_{w,\rho}.`$

*Proof.* Let $`\rho_i=\rho(1-\frac{i}{2l})`$, 0 ≤ i ≤ l. Apply Lemma 4.2(b) from ρ<sub>i</sub> to ρ<sub>i+1</sub>: the factor is at most $`2\big(\rho^2/(\frac\rho2\cdot\frac\rho{2l})\big)^s=2(4l)^s`$, and $`[[F]]_{w,\rho_i}\le2^s[[F]]_{w,\rho}`$ by Lemma 4.1(b). So $`[[\frac1{l!}L_F^lG]]_{w,\rho/2}\le\big(\frac{(8l)^l}{l!}\big)^s(2[[F]]_{w,\rho})^l[[G]]_{w,\rho}`$, and $`\frac{(8l)^l}{l!}\le(8e)^l`$, 2(8e)<sup>s</sup> ≤ 3 for s ≤ 1/100. □

### 4.4 Flows

**Lemma 4.4.** Let F be as in (4.3), [[F]]<sub>w,ρ</sub> ≤ ⅛, and fix v ∈ D. For complex |t| ≤ 2 the flow Φ<sup>t</sup><sub>F</sub> is defined on 𝒯<sub>ρ/2</sub> and analytic, and $`|\Phi_F^t(\zeta)-\zeta|_1\le|t|\rho\,[[F]]_{w,\rho}^{1/s}`$; so $`\Phi_F^t(𝒯_{\rho/2})\subset𝒯_{3\rho/4}`$. If [[G]]<sub>w,ρ</sub> < ∞, or if G = ⟨ω,J⟩ with ω ∈ ℂ<sup>N</sup>, then
```math
G\circ\Phi_F^1=\sum_{l\ge0}\frac1{l!}\,\mathrm{ad}_F^l\,G\qquad\text{on }𝒯_{\rho/2}.
```
In the first case the series on the right, computed formally in the basis U<sub>k</sub> J<sup>m</sup>, converges coefficientwise absolutely and represents the function on the left (modulo a constant).

*Proof.* [[F]]<sup>1/s</sup> ≤ ⅛, so |X<sub>F</sub>|<sub>1</sub> ≤ ρ/8 on 𝒯<sub>ρ</sub> and |t|ρ/8 ≤ ρ/4; this gives the first statements. For ζ ∈ 𝒯<sub>ρ/2</sub> the function t ↦ G(Φ<sup>t</sup><sub>F</sub>(ζ)) is analytic for |t| < 2, and its l-th derivative at 0 is (ad<sub>F</sub><sup>l</sup> G)(ζ). Taylor's formula at t = 1 gives the identity. By Lemma 4.1(d) and Lemma 4.2(a) the formal bracket of two series with finite quasi-norm is the bracket of the functions (absolutely convergent double series), and by Lemma 4.3 the formal sum over l converges absolutely. □

Finally we note the reality condition: if
```math
c_{-k,m}(v)=\overline{c_{k,m}(\bar v)}\qquad(4.6)
```
(D being invariant under conjugation), then G is real on the real phase space for real v, and Φ<sub>G</sub><sup>t</sup>, t ∈ ℝ, preserves the real phase space. The bracket and the projections preserve (4.6).

---
## 5. One step of the iteration

Let D ⊂ ℂ<sup>N</sup> be open and invariant under conjugation, w a weight, 0 < ρ ≤ 1, Δ ≥ 1. Let
```math
H=\langle\omega,J\rangle+E+Q,\qquad E=P_{\le1}E,\quad Q=P_{\ge2}Q,
```
with ω: D → ℂ<sup>N</sup> analytic and E, Q as in (4.3). Let ℛ ⊂ 𝒦 ⊂ ℤ<sup>N</sup>∖{0} and assume
```math
|k\cdot\omega(v)|\ge1/\Delta\qquad\text{for all }k\inℛ,\ v\in D.\qquad(5.1)
```
For a series G let G<sub>k</sub> be the part of G with index k, i.e. $`G_k=\sum_mc_{k,m}U_kJ^m`$. Since $`\{\langle\omega,J\rangle,U_k\}=i(k\cdot\omega)U_k`$ and {J<sub>j</sub>,J<sub>l</sub>} = 0,
```math
\{\langle\omega,J\rangle,G_k\}=i(k\cdot\omega)\,G_k.\qquad(5.2)
```

**Definitions.** Put E<sup>0</sup> = P<sub>0</sub>E and
```math
\begin{aligned} F^0&:=\sum_{k\inℛ}\frac{i}{k\cdot\omega}E^0_k,\qquad Y:=E+P_1\{Q,F^0\},\qquad F:=\sum_{k\inℛ}\frac{i}{k\cdot\omega}Y_k,\\ W&:=\{E,F\}+\sum_{l\ge2}\frac1{l!}\,\mathrm{ad}_F^l(E+Q)-\sum_{l\ge2}\frac1{l!}\,\mathrm{ad}_F^{l-1}\,\sum_{k\inℛ}Y_k . \end{aligned}\qquad(5.3)
```
Since Y has J-degree ≤ 1, P<sub>0</sub>Y = E<sup>0</sup> and $`Y_0=\sum_j\sigma_j(v)J_j`$. So P<sub>0</sub>F = F<sup>0</sup>.

**Lemma 5.1.** $`P_{\le1}\{Q,F\}=P_1\{Q,F^0\}`$.

*Proof.* Let |m|<sub>1</sub> ≥ 2. By the formula in the proof of Lemma 4.2(a) and by (4.1), {U<sub>k</sub> J<sup>m</sup>,U<sub>k′</sub>} has only terms of J-degree ≥ |m|<sub>1</sub>−1 ≥ 1, and $`\{U_kJ^m,U_{k'}J_j\}=J_j\{U_kJ^m,U_{k'}\}+U_{k'}\{U_k,J_j\}J^m`$ has only terms of J-degree ≥ 2. □

**Majorants.** Let Ê = P<sub>≤1</sub> Ê and Q̂ = P<sub>≥2</sub> Q̂ be nonnegative with E ≺ Ê, Q ≺ Q̂ on D. Put Ê<sup>0</sup> = P<sub>0</sub>Ê and
```math
\begin{aligned} \hat F^0&:=\Delta\sum_{k\in𝒦}\hat E^0_k,\qquad \hat Y:=\hat E+P_1\langle\hat Q,\hat F^0\rangle,\qquad \hat F:=\Delta\sum_{k\in𝒦}\hat Y_k,\\ \hat W&:=\langle\hat E,\hat F\rangle+\sum_{l\ge2}\frac1{l!}L^l_{\hat F}(\hat E+\hat Q)+\sum_{l\ge2}\frac1{l!}L_{\hat F}^{l-1}\hat Y,\\ \hat E_+&:=\hat Y+P_{\le1}\hat W,\qquad \hat Q_+:=\hat Q+P_{\ge2}\langle\hat Q,\hat F\rangle+P_{\ge2}\hat W . \end{aligned}\qquad(5.4)
```

**Proposition 5.2.** Let ε := [[Ê]]<sub>w,ρ</sub> and assume
```math
[[\hat Q]]_{w,\rho}\le1,\qquad 2000\,\Delta^{4s}\varepsilon\le1.\qquad(5.5)
```

(a) Y ≺ Ŷ, F ≺ F̂, W ≺ Ŵ on D, and
```math
[[\hat Y]]_{w,\rho/2}\le5\Delta^s\varepsilon,\qquad [[\hat F]]_{w,\rho/2}\le5\Delta^{2s}\varepsilon,\qquad [[\hat W]]_{w,\rho/4}\le1000\,\Delta^{4s}\varepsilon^2,
```
```math
[[\hat E_+]]_{w,\rho/4}\le6\Delta^s\varepsilon,\qquad [[\hat Q_+]]_{w,\rho/4}\le[[\hat Q]]_{w,\rho}+16\Delta^{2s}\varepsilon,\qquad j\,|\sigma_j|\le(5\Delta^s\varepsilon)^{1/s}\ \text{ on }D.
```

(b) For v ∈ D the time-one map Φ = Φ<sub>F</sub><sup>1</sup> is defined on 𝒯<sub>ρ/4</sub> with values in 𝒯<sub>3ρ/8</sub>, and there, modulo constants,
```math
H\circ\Phi=\langle\omega+\sigma,J\rangle+E_++Q_+,\qquad E_+:=\sum_{k\notinℛ\cup\{0\}}Y_k+P_{\le1}W,\qquad Q_+:=Q+P_{\ge2}\{Q,F\}+P_{\ge2}W .\qquad(5.6)
```
E<sub>+</sub> and Q<sub>+</sub> have J-degree ≤ 1 and ≥ 2, and E<sub>+</sub> ≺ Ê<sub>+</sub>, Q<sub>+</sub> ≺ Q̂<sub>+</sub> on D.

(c) If $`\omega(\bar v)=\overline{\omega(v)}`$ (so that ω is real for real v), ℛ = −ℛ and E, Q satisfy (4.6), then so do F, E<sub>+</sub>, Q<sub>+</sub>, and $`\sigma(\bar v)=\overline{\sigma(v)}`$.

*Proof.* (a) The relations ≺ follow from Lemma 4.2(a), from |i/(k·ω)| ≤ Δ on D for k ∈ ℛ and from ℛ ⊂ 𝒦. By Lemma 4.1(a), $`[[\hat F^0]]_{w,\rho}\le\Delta^s\varepsilon`$. Lemma 4.2(b) with ρ′ = ρ/2 has the constant 2·4<sup>s</sup> ≤ 3, so
```math
[[\hat Y]]_{w,\rho/2}\le2^s\varepsilon+3\cdot1\cdot\Delta^s\varepsilon\le5\Delta^s\varepsilon,\qquad[[\hat F]]_{w,\rho/2}\le\Delta^s[[\hat Y]]_{w,\rho/2}\le5\Delta^{2s}\varepsilon .
```
Put f = 5Δ<sup>2s</sup> ε; by (5.5), 3f ≤ ½. From radius ρ/2 to ρ/4, using Lemmas 4.2(b), 4.3, $`[[\hat E]]_{w,\rho/2}\le2^s\varepsilon`$, [[Q̂]]<sub>w,ρ/2</sub> ≤ 1 (Lemma 4.1(b)):
```math
[[\langle\hat E,\hat F\rangle]]\le3\cdot2^s\varepsilon f\le16\Delta^{2s}\varepsilon^2,\qquad \sum_{l\ge2}\Big[\Big[\frac1{l!}L^l_{\hat F}(\hat E+\hat Q)\Big]\Big]\le\sum_{l\ge2}(3f)^l(2^s\varepsilon+1)\le2(3f)^2\cdot\frac{11}{10}\le495\Delta^{4s}\varepsilon^2,
```
```math
\sum_{l\ge2}\Big[\Big[\frac1{l!}L^{l-1}_{\hat F}\hat Y\Big]\Big]\le\sum_{l\ge1}(3f)^l\,5\Delta^s\varepsilon\le30f\Delta^s\varepsilon\le150\Delta^{3s}\varepsilon^2 .
```
The sum is $`\le1000\Delta^{4s}\varepsilon^2\le\frac12\varepsilon`$. Hence $`[[\hat E_+]]_{w,\rho/4}\le2^s5\Delta^s\varepsilon+\frac12\varepsilon\le6\Delta^s\varepsilon`$ and $`[[\hat Q_+]]_{w,\rho/4}\le[[\hat Q]]_{w,\rho}+3f+\frac12\varepsilon\le[[\hat Q]]_{w,\rho}+16\Delta^{2s}\varepsilon`$. The bound for σ is Lemma 4.1(c) for Y<sub>0</sub>.

(b) $`[[F]]_{w,\rho/2}\le f\le\frac18`$, so Lemma 4.4 applies with ρ/2 in place of ρ. By (5.2), $`\{\langle\omega,J\rangle,F\}=-\sum_{k\inℛ}Y_k`$. Hence on 𝒯<sub>ρ/4</sub>, modulo constants,
```math
H\circ\Phi=\langle\omega,J\rangle-\sum_{k\inℛ}Y_k-\sum_{l\ge2}\frac1{l!}\,\mathrm{ad}_F^{l-1}\,\sum_{k\inℛ}Y_k+E+Q+\{E,F\}+\{Q,F\}+\sum_{l\ge2}\frac1{l!}\,\mathrm{ad}^l_F(E+Q).
```
By Lemma 5.1, E+P<sub>≤1</sub>{Q,F} = Y, so the right side is $`\langle\omega,J\rangle+\big(Y-\sum_{ℛ}Y_k\big)+Q+P_{\ge2}\{Q,F\}+W`$. Here Y<sub>0</sub> = ⟨σ,J⟩ is moved to the normal form. This is (5.6). The relations ≺ are clear from (a). The coefficients of W, E<sub>+</sub>, Q<sub>+</sub> are infinite sums of analytic functions; on D they are dominated termwise by the corresponding sums for $`\hat W,\hat E_+,\hat Q_+`$, which are finite by (a) and the proof of Lemma 4.1(a). So they converge uniformly on D and are bounded and analytic.

(c) $`\frac{i}{k\cdot\omega}`$ changes into its complex conjugate under (k,v) → (−k,v̄); the rest is clear. □

*Remarks.* (1) ⟨ω,J⟩ enters the estimates only through (5.1); in particular no bound for ω is used. (2) We may take Ê = |E|, Q̂ = |Q|, 𝒦 = ℛ; so all estimates of (a) hold for Y, F, W, E<sub>+</sub>, Q<sub>+</sub> themselves with ε = [[E]]<sub>w,ρ</sub> if [[Q]]<sub>w,ρ</sub> ≤ 1 and $`2000\Delta^{4s}[[E]]_{w,\rho}\le1`$. (3) Q is *not* small. It is the reason for the triangular definition of F: the part P<sub>1</sub>{Q,F<sup>0</sup>} of the linear term in F is not of second order. (4) The bounds in (a) for $`\hat Y,\hat F,\hat W,\hat E_+,\hat Q_+`$ follow from (5.5) alone; ω, E, Q and ℛ do not enter.

---
## 6. Scales, weights, cells

**Constants.** Fix
```math
\alpha:=(5/4)^{18}=55.51\ldots,\qquad s:=\frac1{4000\,\alpha},\qquad \nu:=\frac1{100(K+4)},\qquad M_1:=\max\Big(\frac8s,\ \frac{23040\,\alpha}{\nu}\Big).\qquad(6.1)
```
α and s are absolute; $`M_1\le1.3\cdot10^{8}(K+4)\le10^9(K+1)`$ as K > 1. As explained in Section 1, M = M<sub>1</sub>. The parameter H<sub>0</sub> is defined by
```math
H_0:=\frac1{640}\log_2\frac1\mu,\qquad\text{so that }\ 2^{-80H_0}=\mu^{1/8},\quad 2^{-160H_0}=\mu^{1/4}.\qquad(6.2)
```
For n ≥ 0 and 0 ≤ i ≤ 18 let
```math
H_n:=\alpha^nH_0,\qquad H_{n,i}:=(5/4)^iH_n\ (\text{so }H_{n,18}=H_{n+1,0}=H_{n+1}),\qquad \rho_{n,i}:=2^{-80H_{n,i}},
```
```math
L_n:=2^{\nu H_n},\qquad \Delta_n:=2\cdot2^{H_n},\qquad m_n:=\lceil2H_n\rceil,\quad m_{-1}:=0,\qquad \tau_n:=\frac{80\,\alpha H_n}{L_n-2}.\qquad(6.3)
```
We always assume that H<sub>0</sub> is so large that L<sub>0</sub> ≥ 10 and H<sub>0</sub> ≥ 10. L<sub>n</sub> is the length up to which Fourier indices are treated individually at level n, 2<sup>−H<sub>n</sub></sup> is the threshold for the small divisors, 2<sup>−m<sub>n</sub></sup> the size of the parameter cells.

**Weights.** Put $`\xi^{(0)}_j:=\mu^{1/4}j^{-M/4}`$ and, for n ≥ 0, 0 ≤ i ≤ 18,
```math
\xi^{(n,i)}_j:=\xi^{(n)}_j\cdot2^{i\tau_n}\cdot\begin{cases}2^{80\alpha iH_n}&j\ge L_n\\1&j< L_n\end{cases},\qquad \xi^{(n+1)}:=\xi^{(n,18)},\qquad w_{n,i}(k):=\prod_j\big(\xi_j^{(n,i)}\big)^{-s|k_j|},\quad w_n:=w_{n,0}.\qquad(6.4)
```

**Lemma 6.1.** Let H<sub>0</sub> be large (depending on K).

(a) $`\xi^{(n,i)}_j\le2\mu^{1/4}j^{-M/8}\le1`$ for all n, i, j. So the w<sub>n,i</sub> are weights in the sense of Section 4.2; they do not increase when (n,i) increases. The limits $`\xi^\infty_j:=\lim_n\xi^{(n)}_j\le2\mu^{1/4}j^{-M/8}`$ and $`w_\infty(k):=\prod_j(\xi_j^\infty)^{-s|k_j|}\le w_{n,i}(k)`$ exist and do not depend on N.

(b) If k ∈ ℤ<sup>N</sup> satisfies |k|<sub>1</sub> ≥ L<sub>n</sub>−2, or k<sub>j</sub> ≠ 0 for some j ≥ L<sub>n</sub>, then $`w_{n,i+1}(k)\le2^{-80\alpha sH_n}\,w_{n,i}(k)`$ for 0 ≤ i < 18.

*Proof.* (a) ξ<sup>(n,i)</sup><sub>j</sub> is at most $`\xi_j^{(0)}\cdot2^{18\sum_n\tau_n}\cdot2^{1440\alpha\Sigma_j}`$ with $`\Sigma_j=\sum\{H_n:L_n\le j\}`$. L<sub>n</sub> ≤ j means H<sub>n</sub> ≤ ν<sup>−1</sup> log<sub>2</sub> j, and the H<sub>n</sub> form a geometric progression with ratio α > 55, so $`\Sigma_j\le1.02\,\nu^{-1}\log_2j`$. Hence the last factor is at most $`j^{1469\alpha/\nu}\le j^{M/8}`$. Finally 18 ∑<sub>n</sub> τ<sub>n</sub> ≤ 1 if H<sub>0</sub> is large depending on ν, and 2μ<sup>1/4</sup> ≤ 1. (b) The left side is $`w_{n,i}(k)2^{-s(\tau_n|k|_1+80\alpha H_n\sum_{j\ge L_n}|k_j|)}`$ and $`\tau_n(L_n-2)=80\alpha H_n`$. □

**Cells.** The probability space for N modes is the box $`ℬ_N=\prod_{i\le N}[-\kappa_i,\kappa_i)`$ with normalised Lebesgue measure P (the coordinates v<sub>i</sub> = κ<sub>i</sub> t<sub>i</sub>, t ∈ [−1,1)<sup>N</sup>). For an integer m ≥ 0 divide [−1,1)<sup>N</sup> into 2<sup>mN</sup> cubes of side 2<sup>1−m</sup>. The images in ℬ<sub>N</sub> of these cubes for m = m<sub>n−1</sub> are the **cells of level n**, n ≥ 0; the only cell of level 0 is ℬ<sub>N</sub>. A cell 𝒞 of level n is a box with half-sides
```math
\ell_i=\kappa_i2^{-m_{n-1}}\ \ (i\le N).\qquad(6.5)
```
Since m<sub>n</sub> ≥ m<sub>n−1</sub>+1, it is a disjoint union of cells 𝒞′ of level n+1, its *sub-cells*, which have equal measure. For a cell 𝒞 of level n let
```math
𝒞_*:=\{v\inℂ^N:\ |v-v'|_\infty< r_*2^{-m_{n-1}}\text{ for some }v'\in𝒞\}.\qquad(6.6)
```
This set is convex, open, invariant under conjugation, and 𝒞′<sub>\*</sub> ⊂ 𝒞<sub>\*</sub> for a sub-cell 𝒞′. Since $`|v'|_\infty\le\sum\kappa_i\le r_*`$ on ℬ<sub>N</sub>, $`𝒞_*\subset\{|v|_\infty<2r_*\}`$, so all results of Section 2 can be used on 𝒞<sub>\*</sub>. Note that the neighbourhood in (6.6) is taken in the sup norm of v, not of t; it is much wider than the cell in the directions with small κ<sub>i</sub>. P(·|𝒞) denotes normalised Lebesgue measure on 𝒞.

**Lemma 6.2** (slicing). Let 𝒞 ⊂ ℝ<sup>N</sup> be a box with half-sides ℓ<sub>i</sub> > 0, $`f\in C^1(\overline{𝒞};ℝ)`$, d ∈ {−1,0,1}<sup>N</sup>, S = {i: d<sub>i</sub> ≠ 0} ≠ ∅, and $`\sum_id_i\partial_if\ge R>0`$ on 𝒞. Then for all c ∈ ℝ, u > 0
```math
P(|f-c|\le u\,|\,𝒞)\le\sum_{i\in S}\frac{u}{\ell_iR}.
```

*Proof.* Each line {e+td} which meets the interior of the box 𝒞 enters it through a face ℱ<sub>i</sub> orthogonal to a coordinate vector e<sub>i</sub> with i ∈ S (the lines which enter through a point of two such faces cover only a null set). On $`\{e+td:e\inℱ_i,t\geq 0\}`$ we have dv = de dt, because |d<sub>i</sub>| = 1. On each line the set {|f−c| ≤ u}∩𝒞 has length at most 2u/R. So its measure is at most $`\sum_{i\in S}|ℱ_i|\,2u/R`$, and $`|ℱ_i|=|𝒞|/(2\ell_i)`$. □

**The start.** Let E<sup>(0)</sup> := P<sub>≤1</sub> P, Q<sup>(0)</sup> := P<sub>≥2</sub> P with P from (3.3); $`H=\langle\lambda,J\rangle+E^{(0)}+Q^{(0)}`$ modulo constants. The coefficients are analytic on (ℬ<sub>N</sub>)<sub>\*</sub> and satisfy (4.6).

**Lemma 6.3.** There is an absolute constant C<sub>4</sub> with $`[[P]]_{w_0,\rho_{0,0}}\le C_4\,\mu^{s/4}=C_42^{-160sH_0}`$, for the parameter domain (ℬ<sub>N</sub>)<sub>\*</sub> and for all N. Therefore, if H<sub>0</sub> is large, $`[[E^{(0)}]]_{w_0,\rho_{0,0}}\le2^{-40sH_0}`$ and $`[[Q^{(0)}]]_{w_0,\rho_{0,0}}\le\frac12`$.

*Proof.* $`P=\frac14\sum\beta_{[𝔞_1][𝔞_2][𝔞_3][𝔞_4]}z_{𝔞_1}z_{𝔞_2}z_{𝔞_3}z_{𝔞_4}`$ with $`\beta_{j_1j_2j_3j_4}=(16\lambda_{j_1}\lambda_{j_2}\lambda_{j_3}\lambda_{j_4})^{-1/2}\Omega_{j_1j_2j_3j_4}`$, where the root is the product of the principal branches $`(2\lambda_{j_i})^{-1/2}`$. Let β̄ = sup|β| over |v|<sub>∞</sub> < 2r<sub>\*</sub>. By (2.3) and Lemma 2.2, with an absolute constant C<sub>3</sub>,
```math
\sum_{𝔟}[𝔟]\,\bar\beta_{[𝔟]j_1j_2j_3}\le C_3\qquad\text{for all }j_1,j_2,j_3.\qquad(6.7)
```
Every monomial is a nonnegative series in the basis U<sub>k</sub> J<sup>m</sup>, hence $`P\prec\hat P:=\frac14\sum\bar\beta_{[𝔞_1]\ldots[𝔞_4]}z_{𝔞_1}\cdots z_{𝔞_4}`$. On T, $`z_{𝔞}=A_{[𝔞]}e^{-i\chi(𝔞)\cdot\theta}`$. The coefficients β̄ are symmetric; so for p = 0, 1, 2, 3 the derivative $`\partial_{𝔟}\partial_{𝔞_1}\cdots\partial_{𝔞_p}\hat P`$ is $`\frac{3!}{(3-p)!}`$ times the sum of β̄ z⋯z over the remaining 3−p letters, and it vanishes for p ≥ 4. By (6.7), with ϱ = ρ<sub>0,0</sub>,
```math
g_{p,k}(\hat P;\varrho)\le 6C_3\,\varrho^{p-1}\sum_{\chi(𝔠_1)+\dots+\chi(𝔠_{3-p})=k}A_{[𝔠_1]}\cdots A_{[𝔠_{3-p}]}.
```
Since $`w_0(k)\le\prod_i(\xi^{(0)}_{[𝔠_i]})^{-s}`$ for each term, $`\sum_kw_0(k)g_{p,k}^s\le(6C_3)^s\varrho^{s(p-1)}𝔖^{3-p}`$ with
```math
𝔖=\sum_{𝔠}\big(A_{[𝔠]}/\xi^{(0)}_{[𝔠]}\big)^s\le2\sum_j\big(\mu^{1/4}j^{-M/4}\big)^s\le4\mu^{s/4},\qquad\text{because }sM/4\ge2 .
```
As ϱ = μ<sup>1/8</sup>, the four contributions are at most (6C<sub>3</sub>)<sup>s</sup> times $`64\mu^{\frac{3s}4-\frac s8}`$, 16μ<sup>s/2</sup>, $`4\mu^{\frac s8+\frac s4}`$, μ<sup>s/4</sup>. □

---
## 7. Small divisors and their probability

Let 𝒞 be a cell of level n ≥ 0 and let $`𝒞=𝒞_n\subset𝒞_{n-1}\subset\dots\subset𝒞_0=ℬ_N`$ be the cells of levels n, n−1, …, 0 which contain it. In this section we assume that ω<sup>(n)</sup>: 𝒞<sub>\*</sub> → ℂ<sup>N</sup> has the form

```math
\omega^{(n)}=\lambda+\sum_{n'=0}^{n-1}\sigma^{(n')},\qquad\sigma^{(n')}\text{ analytic on }(𝒞_{n'+1})_*,\ \ \sigma^{(n')}(\bar v)=\overline{\sigma^{(n')}(v)},\ \ |\sigma_j^{(n')}|\le2^{-20H_{n'}}/j .\qquad(7.1)
```

**Lemma 7.1.** Let H<sub>0</sub> be larger than an absolute constant, and let (7.1) hold.

(a) $`|\omega_j^{(n)}-j|\le\frac1{100j}`$ on 𝒞<sub>\*</sub>.

(b) For real v ∈ 𝒞 and d ∈ ℝ<sup>N</sup>, |d|<sub>∞</sub> ≤ 1: $`\ 2\lambda_j(v)\,D\omega_j^{(n)}(v)[d]=d_j+\vartheta_j`$ with |ϑ<sub>j</sub>| ≤ ⅛.

(c) Let 𝒞′ be a sub-cell of 𝒞, v ∈ 𝒞′ and v<sub>0</sub> ∈ 𝒞′<sub>\*</sub>. Then $`|\omega_j^{(n)}(v)-\omega_j^{(n)}(v_0)|\le2^{-2H_n}`$.

*Proof.* (a) (2.3) and $`\sum_{n'}2^{-20H_{n'}}\le2\cdot2^{-20H_0}`$.

(b), (c) Let u ∈ 𝒞′<sub>\*</sub> for some sub-cell 𝒞′ of 𝒞, or u ∈ 𝒞 real; let d ∈ ℂ<sup>N</sup>, |d|<sub>∞</sub> ≤ 1. In both cases u has distance $`<r_*2^{-m_n}\le\frac12r_*2^{-m_{n'}}`$ from 𝒞 ⊂ 𝒞<sub>n′+1</sub> for all n′ < n, hence $`u+\zeta d\in(𝒞_{n'+1})_*`$ for $`|\zeta|<\frac12r_*2^{-m_{n'}}`$. Cauchy's estimate and $`2^{m_{n'}}\le2^{2H_{n'}+1}`$ give
```math
|D\sigma_j^{(n')}(u)[d]|\le\frac{2\cdot2^{m_{n'}}}{r_*}\cdot\frac{2^{-20H_{n'}}}{j}\le\frac{4\cdot2^{-18H_{n'}}}{r_*\,j},\qquad\sum_{n'< n}|D\sigma^{(n')}_j(u)[d]|\le\frac{8\cdot2^{-18H_0}}{r_*\,j}\le\frac1{100j}.
```
By Lemma 2.1(c), $`2\lambda_jD\lambda_j[d]=D\Lambda_j[d]=d_j+O(\frac1{16})`$, where O(1/16) is a number of modulus ≤ 1/16. With |λ<sub>j</sub>| ≤ 1.01j this gives (b). With |λ<sub>j</sub>| ≥ 0.99j it gives $`|D\omega_j^{(n)}(u)[d]|\le\frac{17/16}{1.98j}+\frac1{100j}\le\frac1j`$ for all u ∈ 𝒞′<sub>\*</sub>. In (c), $`|v-v_0|_\infty\le2\kappa_{\max}2^{-m_n}+r_*2^{-m_n}\le3r_*2^{-m_n}`$, and the segment from v<sub>0</sub> to v lies in the convex set 𝒞′<sub>\*</sub>. So the difference is at most $`3r_*2^{-m_n}\le2^{-2H_n}`$. □

**Relevant indices.** Let
```math
𝒦_n:=\Big\{k\inℤ^N\setminus\{0\}:\ |k|_1\le L_n,\ \sum_{j\ge L_n}|k_j|\le2\Big\}.\qquad(7.2)
```
For a sub-cell 𝒞′ of 𝒞 put
```math
ℛ(𝒞'):=\{k\in𝒦_n:\ |k\cdot\omega^{(n)}(v)|\ge2^{-H_n}\ \text{ for all }v\in𝒞'_*\}.\qquad(7.3)
```
These are the indices which will be removed on 𝒞′; the indices in 𝒦<sub>n</sub>∖ℛ(𝒞′) are **postponed**. ℛ(𝒞′) = −ℛ(𝒞′).

We call k ∈ ℤ<sup>N</sup> **low** (at level n) if k<sub>j</sub> = 0 for all j ≥ L<sub>n</sub> and |k|<sub>1</sub> < L<sub>n</sub>−2. For low k let
```math
𝒟(k):=\{\text{sub-cells }𝒞'\text{ of }𝒞:\ \text{there is }k'\in𝒦_n\setminusℛ(𝒞')\text{ with }|k'-k|_1\le2\}.\qquad(7.4)
```

**Proposition 7.2.** There is H<sub>\*</sub>(K,c<sub>0</sub>), independent of N and n, such that for H<sub>0</sub> ≥ H<sub>\*</sub>(K,c<sub>0</sub>), under the assumption (7.1), for every low k the proportion of sub-cells of 𝒞 which belong to 𝒟(k) is at most 2<sup>−H<sub>n</sub>/4</sup>.

*Proof.* Write ω = ω<sup>(n)</sup>, L = L<sub>n</sub> ≥ 10, B := 8L<sup>2</sup>, $`u_0:=2\cdot2^{-H_n}\le\frac12`$.

*Step 0.* Let 𝒞′ ∈ 𝒟(k) with k′ as in (7.4). There is v<sub>0</sub> ∈ 𝒞′<sub>\*</sub> with $`|k'\cdot\omega(v_0)|<2^{-H_n}`$. By Lemma 7.1(c), $`|k'\cdot\omega(v)|\le2^{-H_n}+L2^{-2H_n}\le u_0`$ for all v ∈ 𝒞′ (note ν < 1). Hence the proportion in question is at most
```math
P\big(\{v\in𝒞:\ \exists\,k'\in𝒦_n,\ |k'-k|_1\le2,\ |k'\cdot\omega(v)|\le u_0\}\,\big|\,𝒞\big).\qquad(7.5)
```
Write k′ = k+δ, |δ|<sub>1</sub> ≤ 2.

If k = 0, then $`k'=\delta\in\{\pm e_i,\ \pm2e_i,\ \pm(e_i+e_j),\ \pm(e_i-e_j):i\ne j\}`$ and $`|k'\cdot\omega|\ge1-\frac2{100}>u_0`$ by Lemma 7.1(a). So the event in (7.5) is empty. Let k ≠ 0 from now on.

*Step 1: all j with δ<sub>j</sub> ≠ 0 are < B.* There are at most (2B+1)<sup>2</sup> such δ. Fix one of them with k′ ≠ 0, |k′|<sub>1</sub> ≤ L. All j with k′<sub>j</sub> ≠ 0 are < B. Let d<sub>j</sub> = sgn k′<sub>j</sub> and f = k′·ω. By Lemma 7.1(b) and λ<sub>j</sub> ≤ j+1/160,
```math
Df(v)[d]=\sum_jk'_j\frac{d_j+\vartheta_j}{2\lambda_j}\ge\frac7{16}\sum_j\frac{|k'_j|}{\lambda_j}\ge\frac{7}{16(B+1)}\ge\frac1{3B}\qquad(v\in𝒞).
```
Lemma 6.2, with $`\ell_j=\kappa_j2^{-m_{n-1}}\ge c_0B^{-K}2^{-m_{n-1}}`$ and at most L indices in S, gives $`P(|f|\le u_0|𝒞)\le L\cdot u_0\cdot3B\cdot c_0^{-1}B^K2^{m_{n-1}}`$. Together these δ contribute at most
```math
6c_0^{-1}\,L\,B^{K+1}(2B+1)^2\ 2^{m_{n-1}-H_n}.\qquad(7.6)
```

*Step 2: δ<sub>b</sub> ≠ 0 for some b ≥ B; let b be the largest such index.* As k is low, $`|k\cdot\omega|\le(L-2)(L+\frac1{100})\le L^2`$, and ω<sub>b</sub> ≥ 8L<sup>2</sup>−1. If $`\delta\in\{\pm e_b,\pm2e_b,\pm(e_b+e_j):j<b\}`$, then $`|k'\cdot\omega|\ge7L^2-1>u_0`$. So only δ = ±(e<sub>b</sub>−e<sub>j</sub>) with j < b is left, and |k′·ω| ≤ u<sub>0</sub> is possible only if ω<sub>b</sub>−ω<sub>j</sub> ≤ L<sup>2</sup>+1, hence b−j ≤ L<sup>2</sup>+2. Then j ≥ 7L<sup>2</sup>−2 ≥ 5L<sup>2</sup>, so b and j do not belong to S := supp k ⊂ {i < L}.

For such a pair put d<sub>i</sub> = sgn k<sub>i</sub>; d<sub>b</sub> = d<sub>j</sub> = 0. By Lemma 7.1(b), for v ∈ 𝒞,
```math
D(k\cdot\omega)[d]\ge\frac7{16}\sum_i\frac{|k_i|}{\lambda_i}\ge\frac{7}{16(L+\frac1{160})}\ge\frac{0.43}{L},\qquad |D(\omega_b-\omega_j)[d]|\le\frac1{16}\Big(\frac1{\lambda_b}+\frac1{\lambda_j}\Big)\le\frac{1}{32L^2}\le\frac{0.01}L .
```
So $`f=k\cdot\omega\pm(\omega_b-\omega_j)`$ and also f = k·ω satisfy $`Df[d]\ge\frac1{3L}`$ on 𝒞. Moreover $`\ell_i\ge c_0L^{-K}2^{-m_{n-1}}`$ for i ∈ S, and #S ≤ L.

*Step 2a: j ≤ 2<sup>H<sub>n</sub>/3</sup>.* There are at most $`2\cdot2^{H_n/3}(L^2+2)`$ choices of (b,j,±). For each of them Lemma 6.2 gives $`P(|f|\le u_0|𝒞)\le L\cdot u_0\cdot3L\cdot c_0^{-1}L^K2^{m_{n-1}}`$. Total:
```math
12c_0^{-1}(L^2+2)L^{K+2}\ 2^{m_{n-1}-\frac23H_n}.\qquad(7.7)
```

*Step 2b: j > 2<sup>H<sub>n</sub>/3</sup>.* By Lemma 7.1(a), $`|\omega_b-\omega_j-(b-j)|\le\frac1{50}2^{-H_n/3}`$. So |k′·ω| ≤ u<sub>0</sub> implies $`|k\cdot\omega+q|\le u_0+\frac1{50}2^{-H_n/3}\le2^{-H_n/3}`$ for the integer q = ±(b−j), 1 ≤ |q| ≤ L<sup>2</sup>+2. Hence all pairs (b,j) of this kind together are covered by at most 2(L<sup>2</sup>+2) events, and by Lemma 6.2 their total contribution is at most
```math
2(L^2+2)\cdot L\cdot2^{-H_n/3}\cdot3L\cdot c_0^{-1}L^K2^{m_{n-1}}=6c_0^{-1}(L^2+2)L^{K+2}\ 2^{m_{n-1}-\frac13H_n}.\qquad(7.8)
```

*Conclusion.* The sum of (7.6)–(7.8) is at most $`C(K)c_0^{-1}L_n^{2K+7}2^{m_{n-1}-\frac13H_n}`$. Here $`L_n^{2K+7}=2^{(2K+7)\nu H_n}\le2^{H_n/50}`$, and $`m_{n-1}\le2H_{n-1}+1\le\frac{H_n}{27}+1`$ (this is also true for n = 0). Since $`\frac13-\frac1{27}-\frac1{50}>\frac14+\frac1{50}`$, the sum is ≤ 2<sup>−H<sub>n</sub>/4</sup> if $`2C(K)c_0^{-1}\le2^{H_0/50}`$. □

---
## 8. The iteration

**Admissible cells.** A cell 𝒞 of level n together with a Hamiltonian
```math
H^{(n)}=\langle\omega^{(n)},J\rangle+E^{(n)}+Q^{(n)},\qquad E^{(n)}=P_{\le1}E^{(n)},\ Q^{(n)}=P_{\ge2}Q^{(n)},
```
with coefficients analytic on 𝒞<sub>\*</sub> and satisfying (4.6), is called *admissible* if ω<sup>(n)</sup> has the form (7.1) and
```math
[[E^{(n)}]]_{w_n,\rho_{n,0};\,𝒞_*}\le2^{-40sH_n},\qquad [[Q^{(n)}]]_{w_n,\rho_{n,0};\,𝒞_*}\le1-2^{-n-1}.\qquad(8.1)
```
By Lemma 6.3, ℬ<sub>N</sub> with H<sup>(0)</sup> = H, ω<sup>(0)</sup> = λ is admissible (n = 0).

> **Proposition 8.1.** Let $`H_0\ge H_{**}(K,c_0)`$ (independent of N and n). Let 𝒞, H<sup>(n)</sup> be admissible of level n. Then for all sub-cells 𝒞′ of 𝒞, except for a proportion ≤ 2<sup>−H<sub>n</sub>/8</sup>, the following holds. There are series F<sub>n,i</sub>, 0 ≤ i < 18, with coefficients analytic on 𝒞′<sub>\*</sub> and satisfying (4.6), with
> ```math
> [[F_{n,i}]]_{w_{n,i},\,\rho_{n,i}/2;\,𝒞'_*}\le2^{-37sH_{n,i}},\qquad(8.2)
> ```
> such that for all v ∈ 𝒞′<sub>\*</sub>, with $`\Phi_{n,i}:=\Phi^1_{F_{n,i}}:𝒯_{\rho_{n,i}/4}\to𝒯_{3\rho_{n,i}/8}`$,
> ```math
> H^{(n)}\circ\Phi_{n,0}\circ\Phi_{n,1}\circ\dots\circ\Phi_{n,17}=H^{(n+1)}\quad\text{on }𝒯_{\rho_{n,17}/4}\supset𝒯_{\rho_{n+1,0}}\ \text{(modulo a constant)},
> ```
> and 𝒞′, H<sup>(n+1)</sup> is admissible of level n+1, with $`\omega^{(n+1)}=\omega^{(n)}+\sigma^{(n)}`$, $`|\sigma_j^{(n)}|\le2^{-20H_n}/j`$ on 𝒞′<sub>\*</sub>.

*Proof.* In this proof "H<sub>0</sub> large" without further comment means: larger than an absolute constant (recall that s, α are absolute).

**8.1 Majorants on the parent cell.** Put $`r_i:=4^{-i}\rho_{n,0}`$ for 0 ≤ i ≤ 18. Starting from $`\hat E_0:=|E^{(n)}|_{𝒞_*}`$, $`\hat Q_0:=|Q^{(n)}|_{𝒞_*}`$ define $`\hat Y_i,\hat F_i,\hat E_{i+1},\hat Q_{i+1}`$ for 0 ≤ i < 18 by (5.4) with Ê = Ê<sub>i</sub>, Q̂ = Q̂<sub>i</sub>, Δ = Δ<sub>n</sub>, 𝒦 = 𝒦<sub>n</sub>. These series have constant coefficients and depend on 𝒞 only. Let $`x_i:=[[\hat E_i]]_{w_n,r_i}`$. We claim that for 0 ≤ i ≤ 18
```math
x_i\le(6\Delta_n^s)^i\,2^{-40sH_n},\qquad [[\hat Q_i]]_{w_n,r_i}\le1-2^{-n-2}.\qquad(8.3)
```
Indeed, $`\Delta_n^s=2^s2^{sH_n}`$, so for i ≤ 17 the bound (8.3) gives $`2000\Delta_n^{4s}x_i\le2000\cdot2^{21s}6^{17}\,2^{(21-40)sH_n}\le1`$ for H<sub>0</sub> large. So the bounds of Proposition 5.2(a) for the series with a hat hold with (w,ρ) = (w<sub>n</sub>,r<sub>i</sub>), see Remark (4) after it; they give $`x_{i+1}\le6\Delta_n^sx_i`$ and
```math
[[\hat Q_{i+1}]]_{w_n,r_{i+1}}\le[[\hat Q_i]]_{w_n,r_i}+16\Delta_n^{2s}x_i\le[[\hat Q_i]]_{w_n,r_i}+C2^{(19-40)sH_n}.
```
For H<sub>0</sub> large, $`18\,C2^{-21sH_n}\le2^{-n-2}`$ for all n ≥ 0, and (8.3) follows by induction. Also
```math
[[\hat Y_i]]_{w_n,r_i/2}\le5\Delta_n^sx_i\le C\,2^{(18-40)sH_n}\qquad(0\le i<18).\qquad(8.4)
```

**8.2 The transformations on a sub-cell.** Let 𝒞′ be any sub-cell of 𝒞, D := 𝒞′<sub>\*</sub>, ℛ := ℛ(𝒞′) from (7.3). Starting from the restrictions of $`\omega^{(n)},E^{(n)},Q^{(n)}`$ to D we define for i = 0, …, 17 by (5.3), (5.6), with ℛ and D independent of i,
```math
(\omega^{(n,i)},E_i,Q_i)\ \longmapsto\ Y_i,\ F_{n,i},\ W_i,\qquad \omega^{(n,i+1)}=\omega^{(n,i)}+\sigma^{(n,i)},\ E_{i+1},\ Q_{i+1}.
```
We claim that this is possible and that on D
```math
E_i\prec\hat E_i,\quad Q_i\prec\hat Q_i,\quad Y_i\prec\hat Y_i,\qquad |k\cdot\omega^{(n,i)}|\ge1/\Delta_n\ \text{ for }k\inℛ.\qquad(8.5)
```
If this is true up to the index i, then by Lemma 4.1(c) and (8.4)
```math
j\,|\sigma^{(n,i')}_j|\le[[\hat Y_{i'}]]_{w_n,r_{i'}/2}^{1/s}\le C^{1/s}2^{-22H_n}\le\tfrac1{18}2^{-20H_n}\qquad(i'\le i)\qquad(8.6)
```
for H<sub>0</sub> large. So for k ∈ ℛ, as |k|<sub>1</sub> ≤ L<sub>n</sub>, $`|k\cdot\omega^{(n,i+1)}|\ge2^{-H_n}-L_n2^{-20H_n}\ge\frac12\,2^{-H_n}=1/\Delta_n`$; and the relations ≺ for i+1 follow from Proposition 5.2, whose hypothesis (5.5) for (Ê<sub>i</sub>,Q̂<sub>i</sub>) at (w<sub>n</sub>,r<sub>i</sub>) was checked in 8.1. This proves the claim. Put $`\sigma^{(n)}=\sum_{i<18}\sigma^{(n,i)}`$; then $`|\sigma^{(n)}_j|\le2^{-20H_n}/j`$ on D.

**8.3 Good sub-cells.** For low k (Section 7) let
```math
d_k:=w_n(k)\sum_{i=0}^{17}\sum_{p=0}^{1}g_{p,k}(\hat Y_i;r_i/2)^s .
```
d<sub>k</sub> depends on 𝒞 only, and $`\sum_kd_k\le\sum_i[[\hat Y_i]]_{w_n,r_i/2}\le1`$ by (8.4) for H<sub>0</sub> large. By Proposition 7.2 (its assumption (7.1) is part of admissibility), the average over all sub-cells 𝒞′ of 𝒞 of
```math
\Sigma(𝒞'):=\sum_{k\text{ low}}d_k\,𝟏[𝒞'\in𝒟(k)]
```
is at most 2<sup>−H<sub>n</sub>/4</sup>. We call 𝒞′ *good* if $`\Sigma(𝒞')\le2^{-H_n/8}`$. By Markov's inequality the proportion of sub-cells which are not good is at most 2<sup>−H<sub>n</sub>/8</sup>.

**8.4 Estimates on a good sub-cell.** Let 𝒞′ be good. We show by induction on i that
```math
[[E_i]]_{w_{n,i},\rho_{n,i}}\le2^{-40sH_{n,i}}\qquad(0\le i\le18),\qquad(8.7)
```
with parameter domain D = 𝒞′<sub>\*</sub>. For i = 0 this is (8.1). Let (8.7) hold for some i ≤ 17, and write $`𝖧=H_{n,i}\in[H_n,\alpha H_n]`$, ρ = ρ<sub>n,i</sub>, ρ′ = ρ<sub>n,i+1</sub>, w = w<sub>n,i</sub>, w′ = w<sub>n,i+1</sub>. Then
```math
H_{n,i+1}=\tfrac54𝖧,\qquad \rho/\rho'=2^{20𝖧},\qquad\text{to be proved: }\ [[E_{i+1}]]_{w',\rho'}\le2^{-50s𝖧}.
```
We have ρ<sub>n,i</sub> ≤ r<sub>i</sub> for 0 ≤ i ≤ 18, because (5/4)<sup>i</sup>−1 ≥ i/4 and so $`\rho_{n,i}\le2^{-20iH_n}\rho_{n,0}`$. Since ρ ≤ r<sub>i</sub>, w ≤ w<sub>n</sub> and $`Q_i=P_{\ge2}Q_i\prec\hat Q_i`$, Lemma 4.1(b) gives $`[[Q_i]]_{w,\rho}\le[[\hat Q_i]]_{w_n,r_i}\le1`$. With $`\varepsilon:=[[E_i]]_{w,\rho}\le2^{-40s𝖧}`$ we have 2000Δ<sub>n</sub><sup>4s</sup> ε ≤ 1 for H<sub>0</sub> large. So Remark (2) after Proposition 5.2 gives
```math
[[Y_i]]_{w,\rho/2}\le5\Delta_n^s\varepsilon\le6\cdot2^{-39s𝖧},\qquad [[F_{n,i}]]_{w,\rho/2}\le5\Delta_n^{2s}\varepsilon\le6\cdot2^{-38s𝖧}\le 2^{-37s𝖧},\qquad [[W_i]]_{w,\rho/4}\le1000\Delta_n^{4s}\varepsilon^2\le1100\cdot2^{-76s𝖧}.\qquad(8.8)
```
This contains (8.2). By (5.6),
```math
E_{i+1}=D_i+P_{\le1}W_i,\qquad D_i:=\sum_{k'\notinℛ\cup\{0\}}(Y_i)_{k'} .
```

*(1) The term W<sub>i</sub>.* As ρ′ ≤ ρ/4, Lemma 4.1(b) gives $`[[W_i]]_{w',\rho'}\le(\rho/\rho')^s[[W_i]]_{w,\rho/4}\le1100\cdot2^{-56s𝖧}`$.

*(2) The entries of D<sub>i</sub> with p ≥ 2.* Passing from radius ρ/2 to ρ′ multiplies g<sub>p,k</sub> by $`(2\rho'/\rho)^{p-1}\le2\rho'/\rho`$. So their contribution to [[D<sub>i</sub>]]<sub>w′,ρ′</sub> is at most $`(2\rho'/\rho)^s[[Y_i]]_{w,\rho/2}\le7\cdot2^{-59s𝖧}`$.

*(3) The entries of D<sub>i</sub> with p ≤ 1 and k not low.* Then |k|<sub>1</sub> ≥ L<sub>n</sub>−2 or k<sub>j</sub> ≠ 0 for some j ≥ L<sub>n</sub>, and $`w'(k)\le2^{-80\alpha sH_n}w(k)\le2^{-80s𝖧}w(k)`$ by Lemma 6.1(b). Passing from radius ρ/2 to ρ′ multiplies the entries by at most ρ/ρ′. So their contribution is at most $`2^{20s𝖧}\,2^{-80s𝖧}[[Y_i]]_{w,\rho/2}\le6\cdot2^{-99s𝖧}`$.

*(4) The entries of D<sub>i</sub> with p ≤ 1 and k low.* By (4.4) the entry g<sub>p,k</sub>(D<sub>i</sub>; ·) is built from the terms (Y<sub>i</sub>)<sub>k′</sub> with k′ ∉ ℛ∪{0}, |k′−k|<sub>1</sub> ≤ p+1 ≤ 2. For such k′ we have |k′|<sub>1</sub> ≤ L<sub>n</sub> and $`\sum_{j\ge L_n}|k'_j|\le2`$, that is k′ ∈ 𝒦<sub>n</sub>∖ℛ(𝒞′). So g<sub>p,k</sub>(D<sub>i</sub>; ·) = 0 unless 𝒞′ ∈ 𝒟(k). By (8.5), D<sub>i</sub> ≺ Ŷ<sub>i</sub>. Passing from radius r<sub>i</sub>/2 to ρ′ < r<sub>i</sub>/2 multiplies the entries with p ≤ 1 by at most $`1/\rho'=2^{80H_{n,i+1}}\le2^{80\alpha H_n}`$. As w′ ≤ w<sub>n</sub>, the contribution of these entries to [[D<sub>i</sub>]]<sub>w′,ρ′</sub> is at most
```math
2^{80\alpha sH_n}\sum_{k\text{ low}}d_k𝟏[𝒞'\in𝒟(k)]\le2^{80\alpha sH_n-H_n/8}=2^{(\frac1{50}-\frac18)H_n}.
```

The required bound is 2<sup>−50s𝖧</sup>, and $`50s𝖧\le50s\cdot\frac{4}{5}\alpha H_n=\frac{H_n}{100}`$, because $`𝖧=H_{n,i}\le\frac45H_{n+1}`$ for i ≤ 17. For H<sub>0</sub> larger than an absolute constant each of the four contributions is ≤ ¼ 2<sup>−50s𝖧</sup>: for (1)–(3) because 56, 59, 99 > 50 and s𝖧 ≥ sH<sub>0</sub> is large, for (4) because $`\frac1{50}-\frac18<-\frac1{100}`$. This proves (8.7) for i+1.

**8.5 End of the proof.** For a good 𝒞′ put $`H^{(n+1)}:=\langle\omega^{(n,18)},J\rangle+E_{18}+Q_{18}`$. By Proposition 5.2(b), $`H^{(n)}\circ\Phi_{n,0}\circ\dots\circ\Phi_{n,17}=H^{(n+1)}`$ modulo constants where the composition is defined; as $`3\rho_{n,i+1}/8\le\rho_{n,i}/4`$, it is defined on 𝒯<sub>ρ<sub>n,17</sub>/4</sub>. (8.7) with i = 18 is the first bound of (8.1) for n+1, since w<sub>n,18</sub> = w<sub>n+1</sub>, $`\rho_{n,18}=\rho_{n+1,0}`$, H<sub>n,18</sub> = H<sub>n+1</sub>. The second one is $`[[Q_{18}]]_{w_{n+1},\rho_{n+1,0}}\le[[\hat Q_{18}]]_{w_n,r_{18}}\le1-2^{-n-2}`$ (Lemma 4.1(b), ρ<sub>n+1,0</sub> ≤ r<sub>18</sub>). (7.1) for n+1 follows from (8.6), and (4.6) from Proposition 5.2(c). □

**The good set.** We call ℬ<sub>N</sub> *selected*, and we call a cell of level n+1 *selected* if it is one of the good sub-cells obtained by Proposition 8.1 from a selected cell of level n; it is equipped with the Hamiltonian constructed there. So selected cells are admissible. Let G<sub>N</sub> ⊂ ℬ<sub>N</sub> be the set of all v which lie in a selected cell of level n for every n ≥ 0, a countable intersection of finite unions of cells. Then
```math
P(ℬ_N\setminus G_N)\le\sum_{n\ge0}2^{-H_n/8}\le2\cdot2^{-H_0/8}.\qquad(8.9)
```

---
## 9. The tori of the systems with N modes

Fix N and a real v ∈ G<sub>N</sub>. We number all steps consecutively: for l = 18n+i (0 ≤ i < 18) write $`H_{[l]}=H_{n,i}=(5/4)^lH_0`$, $`\rho_l=\rho_{n,i}=2^{-80H_{[l]}}`$, F<sub>l</sub> = F<sub>n,i</sub>, Φ<sub>l</sub> = Φ<sub>n,i</sub>. By (8.2) and since w<sub>∞</sub> ≤ w<sub>n,i</sub>,

```math
[[F_l]]_{w_\infty,\rho_l/2}\le\varepsilon_l:=2^{-37sH_{[l]}}.\qquad(9.1)
```

Here the parameter domain is the one point {v}: the supremum over D in the definition of |G| is dropped, and the results of Section 4 used below hold with the same proofs. All maps below are considered for this v. For l ≥ 0 put
```math
\Psi_l:=\Phi_0\circ\Phi_1\circ\dots\circ\Phi_l:\ 𝒯_{\rho_l/4}\to𝒯_{\rho_0}, \qquad H\circ\Psi_l=\langle\omega_{[l+1]},J\rangle+E_{[l+1]}+Q_{[l+1]},\qquad(9.2)
```
modulo constants, where the objects with index [l] are those before the l-th step. By (8.7) and (8.6), $`[[E_{[l]}]]_{w_\infty,\rho_l}\le2^{-40sH_{[l]}}`$, $`Q_{[l]}=P_{\ge2}Q_{[l]}`$, and ω<sub>[l]</sub> → ω<sup>∞</sup> with

```math
|\omega_j^\infty-\lambda_j(v)|\le2^{-19H_0}/j,\qquad |\omega^\infty_j-\omega^{(n)}_j|\le2^{-19H_n}/j.\qquad(9.3)
```

**Fourier norm.** For a function $`h:[0,1]\times𝕋^N\toℂ^{𝔏}`$, $`h(t,\theta)=\sum_kh_k(t)e^{-ik\cdot\theta}`$, continuous in t (functions of θ alone are regarded as constant in t), let
```math
[\![h]\!]:=\sum_kw_\infty(k)\,\sup_t|h_k(t)|_1^s ;\qquad\text{then}\quad \sup|h|_0\le\sup|h|_1\le[\![h]\!]^{1/s}.\qquad(9.4)
```

**Lemma 9.1.** Let $`[[F]]_{w_\infty,\rho}\le\frac18`$ and let h: 𝕋<sup>N</sup> → ℂ<sup>𝔏</sup> satisfy [[h]] ≤ ¼ρ<sup>s</sup>. Then $`\Phi_F^1(z_0(\theta)+h(\theta))=z_0(\theta)+h(\theta)+h'(\theta)`$ with $`[\![h']\!]\le\rho^s[[F]]_{w_\infty,\rho}`$.

*Proof.* Let first g(t,θ) satisfy [[g]] ≤ ρ<sup>s</sup>/2. Taylor's formula for X<sub>F</sub> at z<sub>0</sub>(θ) gives
```math
X_F(z_0+g)=\sum_p\frac1{p!}\sum_{𝔞_1,\dots,𝔞_p}\big(\partial_{𝔞_1}\cdots\partial_{𝔞_p}X_F\big)(z_0(\theta))\,g_{𝔞_1}\cdots g_{𝔞_p}.
```
The k<sub>0</sub>-th Fourier coefficient of $`\partial_{𝔟}\partial_{𝔞_1}\cdots\partial_{𝔞_p}F(z_0(\theta))`$ is at most $`|F|[𝔟;𝔞_1\dots𝔞_p]_{k_0}`$ in absolute value. So the k-th Fourier coefficient of X<sub>F</sub>(z<sub>0</sub>+g) has |·|<sub>1</sub>-norm at most
```math
\sum_p\sum_{k_0+\dots+k_p=k}\rho^{1-p}g_{p,k_0}(F;\rho)\,\prod_{i=1}^p\sup_t|g_{k_i}(t)|_0 .
```
Taking s-th powers and using $`w_\infty(k)\le\prod_iw_\infty(k_i)`$ we get
```math
[\![X_F(z_0+g)]\!]\le\sum_p\rho^{s(1-p)}\Big(\sum_{k}w_\infty(k)g_{p,k}(F;\rho)^s\Big)[\![g]\!]^p\le\rho^s[[F]]_{w_\infty,\rho}.\qquad(9.5)
```
Now consider the Picard iterates g<sup>0</sup> = h, $`g^{\iota+1}(t)=h+\int_0^tX_F(z_0+g^\iota)dt'`$ for 0 ≤ t ≤ 1. By (9.5) and induction, $`[\![g^{\iota}-h]\!]\le\rho^s[[F]]\le\frac18\rho^s`$ and [[g<sup>ι</sup>]] ≤ ½ρ<sup>s</sup>, so $`\sup|g^\iota|_0\le2^{-1/s}\rho<\rho/2`$. By Lemma 4.1(d) X<sub>F</sub> is Lipschitz on this set with constant ≤ ⅛ in |·|<sub>0</sub>, so the iterates converge uniformly to $`\Phi^t_F(z_0+h)-z_0`$. The bound $`[\![g^\iota-h]\!]\le\rho^s[[F]]`$ is preserved in the limit (Fatou). □

**Lemma 9.2.** Let H<sub>0</sub> be larger than an absolute constant. For 0 ≤ l′ ≤ l put $`h_{l'}^l:=\Phi_{l'}\circ\dots\circ\Phi_l\circ z_0-z_0`$. Then $`[\![h^l_{l'}]\!]\le2(\rho_{l'}/2)^s\varepsilon_{l'}`$. In particular $`[\![\Psi_l\circ z_0-z_0]\!]\le2\rho_0^s\varepsilon_0\le1`$.

*Proof.* Downward induction on l′, with h<sup>l</sup><sub>l+1</sub> := 0. If the bound holds for l′+1 (or l′ = l), then $`[\![h_{l'+1}^l]\!]\le\frac14(\rho_{l'}/2)^s`$ and Lemma 9.1 with ρ = ρ<sub>l′</sub>/2 gives $`[\![h^l_{l'}]\!]\le[\![h^l_{l'+1}]\!]+(\rho_{l'}/2)^s\varepsilon_{l'}`$. So $`[\![h^l_{l'}]\!]\le\sum_{l''\ge l'}(\rho_{l''}/2)^s\varepsilon_{l''}\le2(\rho_{l'}/2)^s\varepsilon_{l'}`$, because $`\varepsilon_{l''+1}/\varepsilon_{l''}=2^{-37sH_{[l'']}/4}\le\frac12`$. □

**Lemma 9.3.** Let η := 2<sup>−36H<sub>0</sub></sup> and let H<sub>0</sub> be larger than an absolute constant. For all l and ζ ∈ 𝒯<sub>ρ<sub>l+1</sub></sub>, $`\|D\Psi_l(\zeta)-I\|_{0\to1}\le\eta`$. Consequently $`|D\Psi_l(\zeta)x|_1\le|x|_1+\eta|x|_0\le2|x|_1`$ for all x ∈ ℂ<sup>𝔏</sup>.

*Proof.* Let $`f_l:=\varepsilon_l^{1/s}=2^{-37H_{[l]}}`$. If ζ ∈ 𝒯<sub>ρ<sub>l</sub>/8</sub>, then $`\Phi^t_{F_l}(\zeta)\in𝒯_{\rho_l/4}`$ for 0 ≤ t ≤ 1 by Lemma 4.4, and there $`\|DX_{F_l}\|_{0\to1}\le f_l`$ by Lemma 4.1(d). Since |·|<sub>0</sub>≤ |·|<sub>1</sub>, we have $`\|B_1B_2\|_{0\to1}\le\|B_1\|_{0\to1}\|B_2\|_{0\to1}`$, and Gronwall's inequality for $`\frac d{dt}(D\Phi^t-I)=DX_{F_l}(\Phi^t)\,(I+(D\Phi^t-I))`$ gives $`\|D\Phi_l(\zeta)-I\|_{0\to1}\le e^{f_l}-1\le2f_l`$.

Let ζ ∈ 𝒯<sub>ρ<sub>l+1</sub></sub>. By Lemma 4.4, $`|\Phi_{l'}(\zeta')-\zeta'|_1\le\rho_{l'}f_{l'}`$, so for each l′ ≤ l
```math
\Phi_{l'+1}\circ\dots\circ\Phi_l(\zeta)\in𝒯_{\rho_*},\qquad \rho_*\le\rho_{l+1}+\sum_{l''=l'+1}^l\rho_{l''}f_{l''}\le\rho_{l'}/8 .
```
By the chain rule $`\|D\Psi_l(\zeta)-I\|_{0\to1}\le\prod_{l'\le l}(1+2f_{l'})-1\le4\sum_{l'}f_{l'}\le2^{-36H_0}`$. □

**The torus.** By Lemma 9.3, $`|\Psi_{l+1}(z_0(\theta))-\Psi_l(z_0(\theta))|_1=|\Psi_l(\Phi_{l+1}(z_0(\theta)))-\Psi_l(z_0(\theta))|_1\le2|\Phi_{l+1}(z_0(\theta))-z_0(\theta)|_1\le2\rho_{l+1}f_{l+1}`$ (the segment between the two points lies in 𝒯<sub>ρ<sub>l+1</sub></sub>). Hence
```math
u:=\lim_{l\to\infty}\Psi_l\circ z_0=:z_0+h:\ 𝕋^N\toℂ^{𝔏}\qquad(9.6)
```
exists uniformly; it is continuous and takes values in the real phase space. By Lemma 9.2 (and Fatou)
```math
\sum_{k\inℤ^N}w_\infty(k)|h_k|_1^s\le1 .\qquad(9.7)
```
∂<sub>θ<sub>j</sub></sub> z<sub>0</sub>(θ) has only the two components (j,±), of modulus A<sub>j</sub>. Therefore $`\partial_{\theta_j}(\Psi_l\circ z_0-z_0)=(D\Psi_l(z_0)-I)\partial_{\theta_j}z_0`$ has |·|<sub>1</sub>-norm at most 2ηA<sub>j</sub>. In the limit l → ∞ we obtain
```math
|h(\theta)-h(\theta')|_1\le2\eta\sum_{j\le N}A_j|\theta_j-\theta'_j|\quad(\theta,\theta'\inℝ^N),\qquad |h_k|_1\le\frac{2\eta A_j}{|k_j|}\ \text{ if }k_j\ne0.\qquad(9.8)
```

**Proposition 9.4.** Let v ∈ G<sub>N</sub> and u as above. For all θ ∈ 𝕋<sup>N</sup>, t ↦ u(θ+tω<sup>∞</sup>), t ∈ ℝ, is a solution of the Hamiltonian system of H (i.e. of (3.1)), and $`\int_0^{2\pi}\sum_{l\le N}p_l\,\partial_{\theta_j}y_l\,d\theta_j=2\pi\mu I_j`$ on u(𝕋<sup>N</sup>) for all j ≤ N and all values of the other angles.

*Proof.* Put $`u_l(t)=\Psi_l(z_0(\theta+t\omega^\infty))`$. As $`\frac d{dt}z_0(\theta+t\omega^\infty)=X_{\langle\omega^\infty,J\rangle}(z_0(\theta+t\omega^\infty))`$ and Ψ<sub>l</sub> is symplectic, that is $`X_H\circ\Psi_l=D\Psi_l\,X_{H\circ\Psi_l}`$, and as $`X_{Q_{[l+1]}}=0`$ on T (J-degree ≥ 2),
```math
\dot u_l-X_H(u_l)=D\Psi_l\Big(X_{\langle\omega^\infty-\omega_{[l+1]},J\rangle}-X_{E_{[l+1]}}\Big)(z_0(\theta+t\omega^\infty)) .
```
By (9.2), Lemma 4.1(d) and Lemma 9.3 the right side has |·|<sub>1</sub>-norm at most $`2\big(\sum_j2j|\omega_j^\infty-(\omega_{[l+1]})_j|A_j+\rho_{l+1}\big)\to0`$ for l → ∞, uniformly in t. X<sub>H</sub> is a polynomial vector field, and u<sub>l</sub> → u(θ+tω<sup>∞</sup>) uniformly. So u(θ+tω<sup>∞</sup>) satisfies the integrated equation.

The time-one map of a real Hamiltonian flow preserves $`\oint\sum_lp_ldy_l`$ over closed curves, since $`\frac{d}{dt}\oint\sum p\,dy=-\oint dF=0`$. So the integral over the curve θ<sub>j</sub> ↦ Ψ<sub>l</sub>(z<sub>0</sub>(θ)) is 2πμI<sub>j</sub> by (3.7). For l → ∞, p∘Ψ<sub>l</sub>∘z<sub>0</sub> converges uniformly, and $`\partial_{\theta_j}(y\circ\Psi_l\circ z_0)`$ is bounded and converges as a distribution, hence weakly-* in L<sup>∞</sup>(dθ<sub>j</sub>). So the integral passes to the limit. □

**Rational independence.** Let ℤ<sup>(∞)</sup> be the set of all k ∈ ℤ<sup>ℕ</sup> with finitely many k<sub>j</sub> ≠ 0; ℤ<sup>N</sup> ⊂ ℤ<sup>(∞)</sup>.

**Lemma 9.5.** There are numbers γ<sub>k</sub> > 0, k ∈ ℤ<sup>(∞)</sup>∖{0}, which do not depend on N, such that
```math
G_N':=\{v\in G_N:\ |k\cdot\omega^\infty(v)|\ge\gamma_k\ \text{ for all }k\inℤ^N\setminus\{0\}\}\quad\text{satisfies}\quad P(ℬ_N\setminus G_N')\le3\cdot2^{-H_0/8}.
```

*Proof.* Let k ∈ ℤ<sup>(∞)</sup>∖{0}, j<sub>k</sub> = max supp k, N ≥ j<sub>k</sub>. Let 𝒞 be a selected cell of level n, d = sgn k. By Lemma 7.1(b), $`D(k\cdot\omega^{(n)})[d]\ge\frac7{16}\sum|k_j|/\lambda_j\ge\frac1{3(j_k+1)}`$ on 𝒞. By Lemma 6.2 with $`u=2|k|_12^{-19H_n}`$,
```math
P\big(|k\cdot\omega^{(n)}|\le u\,|\,𝒞\big)\le\sum_{i\in\mathrm{supp}\,k}\frac{3(j_k+1)\,u}{\kappa_i2^{-m_{n-1}}}=C_k\,2^{m_{n-1}-19H_n}\le C_k2^{-18H_n},\qquad C_k:=6|k|_1(j_k+1)\sum_{i\in\mathrm{supp}\,k}\kappa_i^{-1}.
```
Choose numbers ς<sub>k</sub> > 0 with ∑<sub>k</sub> ς<sub>k</sub> ≤ 1, and n = n(k) such that $`C_k2^{-18H_{n(k)}}\le2^{-H_0/8}\varsigma_k`$, and put $`\gamma_k:=|k|_12^{-19H_{n(k)}}`$. All this is independent of N. If v ∈ G<sub>N</sub> and |k·ω<sup>(n)</sup>(v)| > u for n = n(k), then $`|k\cdot\omega^\infty(v)|\ge u-|k|_12^{-19H_n}=\gamma_k`$ by (9.3). So the exceptional set for k has probability at most $`2^{-H_0/8}\varsigma_k`$. Sum over k and use (8.9). (All sets are Borel sets, because on G<sub>N</sub> the ω<sub>j</sub><sup>∞</sup> are pointwise limits of the ω<sub>j</sub><sup>(n)</sup>, which are analytic on each selected cell.) □

---
## 10. The limit N → ∞; proof of Theorem 1

Let H<sub>0</sub> be so large that all previous results hold; this fixes μ<sub>0</sub>(K,c<sub>0</sub>) by (6.2). Let $`ℬ=\prod_{i\ge1}[-\kappa_i,\kappa_i)`$ with the product probability measure P. For v ∈ ℬ let $`v^N:=(v_1,\dots,v_N,0,0,\dots)`$, which we also regard as an element of ℬ<sub>N</sub>. Define

```math
G:=\{v\inℬ:\ v^N\in G'_N\text{ for infinitely many }N\},
```
a Borel set, as a limes superior of Borel sets. By Fatou's lemma for the indicator functions of the complements and by Lemma 9.5, and since $`2^{-H_0/8}=\mu^{1/5120}`$,
```math
P(G)\ge\limsup_{N\to\infty}P(v^N\in G'_N)\ge1-3\cdot2^{-H_0/8}\ge1-\mu^{1/6000}\qquad(\mu\text{ small}).
```

Fix v ∈ G and write V = V<sub>v</sub>, λ<sub>j</sub> = λ<sub>j</sub>(v), ψ<sub>j</sub> = ψ<sub>j</sub>(v); λ<sub>j</sub><sup>N</sup> = λ<sub>j</sub>(v<sup>N</sup>), ψ<sub>j</sub><sup>N</sup> = ψ<sub>j</sub>(v<sup>N</sup>), V<sup>N</sup> = V<sub>v<sup>N</sup></sub>. For the infinitely many N with v<sup>N</sup> ∈ G<sub>N</sub>′ let $`\omega^N=\omega^\infty(v^N)\inℝ^N`$ and u<sup>N</sup> = z<sub>0</sub><sup>N</sup>+h<sup>N</sup> be the objects of Section 9. All components with index > N are put equal to 0, and functions of (θ<sub>1</sub>,…,θ<sub>N</sub>) are regarded as functions on 𝕋<sup>ℕ</sup>. On sequences ζ = (ζ<sub>𝔞</sub>), 𝔞 ∈ ℕ×{±}, we use $`|\zeta|_1=\sum[𝔞]|\zeta_{𝔞}|`$ and the energy norm $`\|\zeta\|_e:=(\sum[𝔞]|\zeta_{𝔞}|^2)^{1/2}\le|\zeta|_1`$.

**10.1 Compactness.** The set {|ζ|<sub>1</sub> ≤ 1} is compact for ‖·‖<sub>e</sub>: it is closed under coordinatewise convergence, and $`\sum_{[𝔞] >j_0}[𝔞]|\zeta_{𝔞}|^2\le j_0^{-1}|\zeta|_1^2`$. By (9.7), |h<sub>k</sub><sup>N</sup>|<sub>1</sub> ≤ 1 for all k ∈ ℤ<sup>(∞)</sup> and
```math
\sum_{k:\,w_\infty(k)>\Lambda}|h^N_k|_1\le\Big(\sum_{k:\,w_\infty(k)>\Lambda}|h^N_k|_1^s\Big)^{1/s}\le\Lambda^{-1/s},\qquad(10.1)
```
where $`w_\infty(k)=\prod_j(\xi_j^\infty)^{-s|k_j|}`$ does not depend on N. As $`\xi_j^\infty\le2\mu^{1/4}j^{-M/8}`$ is ≤ ½ and tends to 0, the set $`\{k\inℤ^{(\infty)}:w_\infty(k)\le\Lambda\}`$ is finite for every Λ. By a diagonal argument there is a sequence 𝒩 of values of N → ∞ such that, along 𝒩,
```math
h_k^N\to h_k\ \text{ in }\|\cdot\|_e\ \text{ for all }k\inℤ^{(\infty)},\qquad\omega_j^N\to\omega_j\ \text{ for all }j.
```
(The ω<sup>N</sup><sub>j</sub> are bounded for fixed j by (9.3), (2.3).) As |·|<sub>1</sub> is lower semicontinuous for coordinatewise convergence, Fatou's lemma gives (9.7), and hence (10.1), also for the limits h<sub>k</sub>. So $`h:=\sum_kh_ke^{-ik\cdot\theta}`$ converges absolutely, and $`\sup_\theta\|h^N-h\|_e\le\sum_{k:\,w_\infty(k)\le\Lambda}\|h_k^N-h_k\|_e+2\Lambda^{-1/s}`$ for every Λ, where the sum is finite. Hence h<sup>N</sup> → h in ‖·‖<sub>e</sub>, uniformly on 𝕋<sup>ℕ</sup>. Clearly z<sub>0</sub><sup>N</sup> → z<sub>0</sub> uniformly, where $`z_0(\theta)_{(j,\pm)}=A_je^{\mp i\theta_j}`$, j ≥ 1. So u<sup>N</sup> → u := z<sub>0</sub>+h uniformly on 𝕋<sup>ℕ</sup> in ‖·‖<sub>e</sub>, and u is continuous on 𝕋<sup>ℕ</sup> (product topology) as a uniform limit of continuous functions of finitely many angles. By coordinatewise convergence, (9.8) holds for h:
```math
|h(\theta)-h(\theta')|_1\le2\eta\sum_{j\ge1}A_j|\theta_j-\theta_j'|,\qquad|h_k|_1\le2\eta A_j/|k_j|\ \text{ if }k_j\ne0;\qquad\eta=2^{-36H_0}=\mu^{9/160}.\qquad(10.2)
```
Since |v<sup>N</sup>−v|<sub>∞</sub> → 0, Lemma 2.1(b) gives λ<sub>j</sub><sup>N</sup> → λ<sub>j</sub> for all j, and (9.3) gives
```math
|\omega_j-\lambda_j|\le2^{-19H_0}/j=\mu^{19/640}/j\le\mu^{1/40}/j.
```
For k ∈ ℤ<sup>(∞)</sup>∖{0}, $`|k\cdot\omega|=\lim|k\cdot\omega^N|\ge\gamma_k>0`$. So the ω<sub>j</sub> are rationally independent. This is (0) of Theorem 1.

**10.2 The maps Y, Z.** According to (3.2) define for sequences with ‖ζ‖<sub>e</sub> < ∞
```math
𝒮\zeta:=\Big(\sum_j\frac{\zeta_{(j,+)}+\zeta_{(j,-)}}{(2\lambda_j)^{1/2}}\,\psi_j,\ \ \sum_j\frac1i\Big(\frac{\lambda_j}2\Big)^{1/2}(\zeta_{(j,+)}-\zeta_{(j,-)})\,\psi_j\Big) ,
```
and 𝒮<sup>N</sup> in the same way with λ<sub>j</sub><sup>N</sup>, ψ<sub>j</sub><sup>N</sup>. For f = ∑c<sub>j</sub> ψ<sub>j</sub> with $`\sum j^2|c_j|^2<\infty`$, $`\int|f'|^2+V|f|^2=\sum\lambda_j^2|c_j|^2`$, and |V| ≤ 1. Hence 𝒮 and all 𝒮<sup>N</sup> are bounded from ‖·‖<sub>e</sub> to H<sup>1</sup><sub>0</sub>×L<sup>2</sup> with an absolute bound, and 𝒮 is injective. Moreover 𝒮<sup>N</sup> ζ → 𝒮ζ for each fixed ζ: by Lemma 2.1, $`\eta_{jl}(v^N)\to\eta_{jl}(v)`$ with the majorant |j<sup>2</sup>−l<sup>2</sup>|<sup>−1</sup> (l ≠ j), so ψ<sub>j</sub><sup>N</sup> → ψ<sub>j</sub> in H<sup>1</sup><sub>0</sub> for each j, and finite sequences are dense. As u(𝕋<sup>ℕ</sup>) is compact in ‖·‖<sub>e</sub>, 𝒮<sup>N</sup> u → 𝒮u uniformly on 𝕋<sup>ℕ</sup>, and then also 𝒮<sup>N</sup> u<sup>N</sup> → 𝒮u uniformly. Put
```math
(Y^N,Z^N):=𝒮^Nu^N,\qquad(Y_1,Z_1):=𝒮u,\qquad (Y,Z):=\mu^{-1/2}(Y_1,Z_1).
```
$`(Y,Z):𝕋^{ℕ}\to H^1_0\times L^2`$ is continuous and real.

*Injectivity.* For θ, θ′ ∈ 𝕋<sup>ℕ</sup> choose representatives with |θ<sub>j</sub>−θ′<sub>j</sub>| ≤ π. Then $`|z_0(\theta)-z_0(\theta')|_0=2\sum_jA_j|e^{-i\theta_j}-e^{-i\theta'_j}|\ge\frac4\pi\sum_jA_j|\theta_j-\theta'_j|`$. By (10.2), $`|h(\theta)-h(\theta')|_0\le2\eta\sum_jA_j|\theta_j-\theta_j'|`$. As η < 2/π and A<sub>j</sub> > 0 for all j, u(θ) = u(θ′) implies θ = θ′. So u and (Y,Z) are injective.

**10.3 The equation.** Fix θ and let $`y^N(t)=Y^N(\theta+t\omega^N)`$, y(t) = Y<sub>1</sub>(θ+tω), z(t) = Z<sub>1</sub>(θ+tω). By Proposition 9.4, $`y^N=\sum_{j\le N}y_j^N\psi_j^N`$ solves (3.1) and $`y^N_t=Z^N(\theta+t\omega^N)`$. For fixed t, θ+tω<sup>N</sup> → θ+tω in 𝕋<sup>ℕ</sup>, locally uniformly in t for each component; since 𝕋<sup>ℕ</sup> is compact and Y<sub>1</sub>, Z<sub>1</sub> are (uniformly) continuous, along 𝒩
```math
y^N\to y\ \text{ in }C([-t_0,t_0];H^1_0),\qquad y^N_t\to z\ \text{ in }C([-t_0,t_0];L^2)\qquad\text{for all }t_0>0.
```
So y ∈ C<sup>1</sup>(ℝ; L<sup>2</sup>) and y<sub>t</sub> = z. Let Π<sup>N</sup> be the orthogonal projection of L<sup>2</sup> onto the span of ψ<sup>N</sup><sub>1</sub>, …, ψ<sub>N</sub><sup>N</sup>. (3.1) means $`y^N_{tt}-y^N_{xx}+V^Ny^N+\Pi^N\big((y^N)^3\big)=0`$ in the sense of distributions. For $`\chi\in C_c^\infty(ℝ\times(0,\pi))`$,
```math
\iint\big(y^N\chi_{tt}+y_x^N\chi_x+V^Ny^N\chi\big)dx\,dt+\iint(y^N)^3\,\Pi^N\chi\,dx\,dt=0 .
```
V<sup>N</sup> → V uniformly, (y<sup>N</sup>)<sup>3</sup> → y<sup>3</sup> in $`C([-t_0,t_0];L^2)`$ because H<sup>1</sup><sub>0</sub> ⊂ L<sup>∞</sup>, and $`\|\chi-\Pi^N\chi\|_{L^2}\le(\lambda_{N+1}^N)^{-2}\|(-\partial_x^2+V^N)\chi\|_{L^2}\to0`$, uniformly in t. In the limit, y is a solution of (1.2) in the sense of distributions, $`y\in C(ℝ;H^1_0)\cap C^1(ℝ;L^2)`$. (Since y<sup>3</sup> ∈ C(ℝ; H<sup>1</sup><sub>0</sub>) it is also the unique mild solution with its initial data.) So $`\mu^{-1/2}y(t)=Y(\theta+t\omega)`$ solves (1.1) with time derivative Z(θ+tω). This is (i).

**10.4 Actions and Fourier coefficients.** By (10.2) and the boundedness of 𝒮<sup>N</sup>, the functions $`\theta_j\mapsto Y^N(\theta)\in H^1_0`$ are Lipschitz, uniformly in N and in the other angles, and so is Y<sub>1</sub>. By Proposition 9.4 and the orthonormality of the ψ<sub>l</sub><sup>N</sup>,
```math
\int_0^{2\pi}\int_0^\pi Z^N\,\partial_{\theta_j}Y^N\,dx\,d\theta_j=\int_0^{2\pi}\sum_{l\le N}p_l\partial_{\theta_j}y_l\,d\theta_j=2\pi\mu I_j\qquad(N\ge j).
```
Z<sup>N</sup> → Z<sub>1</sub> uniformly in L<sup>2</sup>(0,π); ∂<sub>θ<sub>j</sub></sub> Y<sup>N</sup> is bounded in $`L^\infty(d\theta_j;H^1_0)`$ and converges to ∂<sub>θ<sub>j</sub></sub> Y<sub>1</sub> as a distribution, hence weakly-* in L<sup>∞</sup>(dθ<sub>j</sub>; L<sup>2</sup>). So $`\int_0^{2\pi}\int_0^\pi Z_1\partial_{\theta_j}Y_1dxd\theta_j=2\pi\mu I_j`$. Dividing by μ (scaling of Y and Z) we get (ii), with equality.

For (iii): $`\langle\psi_j,Y_1(\theta)\rangle=(2\lambda_j)^{-1/2}(u_{(j,+)}+u_{(j,-)})`$. The coefficient of $`e^{-i\theta_j}=e^{-ie_j\cdot\theta}`$ is $`(2\lambda_j)^{-1/2}(A_j+(h_{e_j})_{(j,+)}+(h_{e_j})_{(j,-)})`$, and by (10.2) with k = e<sub>j</sub> the last two terms are together at most 2ηA<sub>j</sub>. After multiplication with μ<sup>−1/2</sup> the coefficient of ⟨ψ<sub>j</sub>,Y⟩ is $`(2\lambda_j)^{-1/2}I_j^{1/2}(1+\vartheta_j)=\frac{a_j}2(1+\vartheta_j)`$, $`|\vartheta_j|\le2\eta\le\mu^{1/40}`$.

For (iv): P is even, i.e. invariant under ζ ↦ −ζ; since $`(U_kJ^m)(-\zeta)=(-1)^{|k|_1}(U_kJ^m)(\zeta)`$, all series in the construction contain only indices with |k|<sub>1</sub> even, the maps Φ<sub>l</sub> commute with ζ ↦ −ζ, and $`u^N(\theta+\pi(1,1,\dots))=-u^N(\theta)`$. So h<sub>0</sub> = 0. From (10.2) with ∫h = 0 we get $`\sup_\theta|h(\theta)|_1\le2\pi\eta\sum_jA_j`$. Hence $`\|(Y,Z)(\theta)-\mu^{-1/2}𝒮z_0(\theta)\|_{H^1\times L^2}\le C\eta\sum_jI_j^{1/2}`$, and $`\mu^{-1/2}𝒮z_0(\theta)=\big(\sum a_j\cos\theta_j\,\psi_j,-\sum\lambda_ja_j\sin\theta_j\,\psi_j\big)`$ is the torus of the linear equation. Finally $`\|z_0(\theta)-z_0(\theta')\|_e\le\sum_j(2j)^{1/2}A_j|\theta_j-\theta'_j|`$; with (10.2) and the boundedness of 𝒮 this gives the Lipschitz bound in (iv). This completes the proof of Theorem 1. □

**10.5 Proof of Corollary 2.** Let μ<sub>n</sub> := n<sup>−12000</sup> and let G<sub>n</sub> be the event of Theorem 1 for μ<sub>n</sub> and the given sequence (I<sub>j</sub>) (n large). The complements have probabilities $`\le\mu_n^{1/6000}=n^{-2}`$. So almost every v belongs to G<sub>n</sub> for all n ≥ n(v). Fix such a v, let n ≥ n(v) be large, μ<sub>n+1</sub> < μ ≤ μ<sub>n</sub>, and put $`c=c(\mu):=\mu_n/\mu\in[1,(1+\frac1n)^{12000}]`$. Then $`c\le1+\frac Cn=1+C\mu_n^{1/12000}\le1+2C\mu^{1/12000}\le1+\mu^{1/13000}`$ and $`\mu_n^{1/40}\le2\mu^{1/40}`$ for n large. If y solves (1.1) with μ<sub>n</sub> in place of μ, then c<sup>1/2</sup> y solves (1.1), because $`\mu(c^{1/2}y)^3=c^{1/2}\mu_ny^3`$. Hence, with (Y,Z) and ω from Theorem 1 for μ<sub>n</sub>, the map c<sup>1/2</sup>(Y,Z) and the same ω have the properties (0), (i), (iv) for (1.1); the j-th action is cI<sub>j</sub>, and the coefficient in (iii) is $`c^{1/2}\frac{a_j}2(1+\vartheta_j)`$, where $`c^{1/2}a_j=(2cI_j/\lambda_j)^{1/2}`$. □

---
## 11. What this does and does not settle

**It settles** the Claim in full, with M(K) = 10<sup>9</sup>(K+1), for the potentials $`V_v=-2\sum v_i\cos2ix`$ with κ<sub>i</sub> ≥ c<sub>0</sub>i<sup>−K</sup>, $`\sum\kappa_i\le r_*=1/2560`$. More precisely:

* Only the upper bound 0 < I<sub>j</sub> ≤ j<sup>−M</sup> is used. So sequences with $`j^{-M}/2\le I_j\le j^{-M}`$, with $`cj^{-M}\le I_j\le Cj^{-M}`$ (replace I<sub>j</sub> by I<sub>j</sub>/C and μ by Cμ; then Cμ ≤ μ<sub>0</sub> is needed and the error bounds contain Cμ), or with any faster decay, are covered. The actions of the torus are exactly the prescribed ones; the errors in the frequencies and in the first Fourier coefficients are O(μ<sup>1/40</sup>), uniformly in j; the exceptional probability is ≤ μ<sup>1/6000</sup>, uniformly in the sequence (I<sub>j</sub>).
* Corollary 2 gives, for a fixed sequence (I<sub>j</sub>), a statement for almost every fixed potential of the family and all small μ; there the actions are the prescribed ones up to one common factor c(μ) → 1. By scaling, this is a statement on small solutions of the fixed equation $`y_{tt}-y_{xx}+V_vy+y^3=0`$: for almost every v and all 0 < ε ≤ ε<sub>0</sub>(v) it has a full-dimensional torus with the actions ε c(ε)I<sub>j</sub>.
* The torus is a homeomorphic image of 𝕋<sup>ℕ</sup> (a continuous injective map on a compact space). By (9.7) and Fatou's lemma its Fourier coefficients satisfy $`\sum_kw_\infty(k)|h_k|_1^s\le1`$, hence $`\sum_k\prod_j(\xi_j^\infty)^{-|k_j|}|h_k|_1\le1`$; so the Fourier series of h converges absolutely for complex angles with $`|\mathrm{Im}\,\theta_j|\le\log(1/\xi_j^\infty)`$ for all j, and $`\log(1/\xi_j^\infty)\ge\frac{M_1}8\log j+\frac14\log\frac1\mu-\log2`$.

**It does not settle:**

* *Small M.* 10<sup>9</sup>(K+1) is an artefact of the proof (of the tiny exponent s and of ν = 1/(100(K+4))). Nothing is said about the optimal M, nor about a threshold below which such tori do not exist.
* *All tori for one potential.* The event G in Theorem 1 depends on μ and on the sequence (I<sub>j</sub>), and so does the set of full measure in Corollary 2 on (I<sub>j</sub>). It is not proved that for almost every fixed v the tori exist for all sequences (I<sub>j</sub>) at the same time, nor that for fixed v the actions can be prescribed exactly for all small μ.
* *A given potential.* No explicit arithmetic condition on V or on (λ<sub>j</sub>(V)) is shown to be sufficient; the potentials are only shown to be typical. No Diophantine property of ω is claimed, only rational independence.
* *Large potentials.* ∑κ<sub>i</sub> ≤ r<sub>\*</sub> is used in Section 2 (perturbation theory of the Dirichlet spectrum, uniform in the mode).
* *Other equations.* Periodic boundary conditions, higher dimension, other nonlinearities and derivative nonlinearities are not treated.
* *Dynamics near the torus.* Neither linear nor nonlinear stability, nor uniqueness, nor the size of the union of these tori is discussed. (For the systems with N modes the normal form (9.2) is available with bounds independent of N, but we have not drawn conclusions for the limit.)
* μ<sub>0</sub> is extremely small. The proof needs H<sub>0</sub> of the order 10<sup>7</sup> (for instance in (8.6)), which means $`\mu_0<2^{-10^9}`$.

---
## 12. What is new and what is due to others

**No result from the literature is used in the proof** apart from textbook facts (contraction principle, Cauchy estimates, min–max principle, Gronwall, Fatou, Markov, Picard iteration). In particular nothing rests on an unrefereed text.

**The problem.** J. Bourgain, *Construction of approximative and almost periodic solutions of perturbed linear Schrödinger and wave equations* (read as preprint IHES/M/95/80, August 1995; the published version is Geom. Funct. Anal. 6 (1996), 201–230, which I did not consult) constructs in its Section 6 almost periodic solutions with a full set of frequencies for $`u_{tt}-u_{xx}+Vu+\varepsilon f(u)=0`$ with a typical potential, "a very rapidly decreasing sequence" of amplitudes, and says in the summary and in the closing remark that a less restrictive decay is desirable. X. Yuan, arXiv:1212.4559v1 (19 December 2012), states as Problem 1, and attributes to Kuksin and Bourgain, the question whether there are infinite-dimensional KAM tori with I<sub>j</sub> ≈ |j|<sup>−M</sup>.

**Known results nearest to Theorem 1** (as far as I could find; a short search on the web and in the arXiv listing on 30 December 2026):

* H. Cong, X. Yuan, arXiv:1905.08398v1 (21 May 2019; published in Ann. Inst. H. Poincaré C, doi 10.1016/j.anihpc.2020.09.006), Theorem 1.4: the wave equation $`u_{tt}=u_{xx}-V*u-u^3`$ on [0,π], Dirichlet conditions, with a *Fourier multiplier* V\*. For a given nonresonant frequency there is a multiplier such that a full-dimensional torus with $`I_n\sim\epsilon^2e^{-2rn^\theta}`$, 0 < θ < 1, exists.
* Z. Tong, Y. Li, *What is the fate of full-dimensional tori with polynomial decay in nonlinear Schrödinger equations?*, arXiv:2610.22072v4 (20 December 2026; **unrefereed**), called [TL] below; I read the whole source. Theorem 1.2: for the *quintic Schrödinger equation on the circle with a random Fourier multiplier*, M > 4, almost every multiplier and all small μ there is a full-dimensional torus with actions ∼ ⟨j⟩<sup>−M</sup>. Theorem 1.1: there is also a multiplier with a Diophantine property of Bourgain's type for which no forward trajectory stays near such a torus. According to the introduction of [TL], the slowest decay known before for that equation was exp(−c(log|j|)<sup>σ</sup>), σ > 2 (H. Cong, 2024), the problem of polynomial decay was posed by Kuksin (2004) and Bourgain (2004), and Biasco, Massetti and Procesi (2023) constructed Sobolev almost periodic solutions with sparse sets of tangential modes; I have not read these papers.
* Y. Dong, W. Jian, X. Yuan, arXiv:2611.26634v1 (12 October 2026; unrefereed; I read the abstract and Theorem 1.1): the wave equation with a white-noise potential, tori of *finite* dimension.

I found no paper which contains the Claim, or polynomially decaying actions for a wave equation, or for a true (multiplicative) potential.

**Ideas taken from the literature.** The complex coordinates z<sub>j</sub> together with the quantities $`J_j=|z_j|^2-I_j`$ for tori with infinitely many small actions are used in the papers of Cong–Yuan and Tong–Li quoted above (according to [TL] the use of these coordinates goes back to Bourgain 2005). The following ideas are taken from [TL]. (1) Terms with small divisors are not excluded by a Diophantine condition; they are kept until a later scale, and the probabilities of these events are summed against the size of the terms. (2) The Hamiltonian is graded by the degree in J, and only P<sub>≤1</sub> has to be removed; the identity $`P_{\le1}\{Q,F\}=P_1\{Q,F^0\}`$ (Lemma 5.1) is the algebra of their triangular step. (3) The probability of a small divisor is estimated by slicing a product measure along the signs of the integer vector (Lemma 6.2), conditionally on what was used before. (4) The passage from a sequence μ<sub>n</sub> with μ<sub>n</sub>/μ<sub>n+1</sub> → 1 to all small μ by homogeneity (Corollary 2). Theorem 1.1 of [TL] is a warning that a Diophantine condition alone cannot be expected to suffice.

**What is new here** (to my knowledge):

* The equation: a wave equation with a true potential. There is no conservation of momentum; the frequencies satisfy ω<sub>b</sub>−ω<sub>j</sub> → b−j, so that one low combination k·ω is close to infinitely many differences ω<sub>b</sub>−ω<sub>j</sub> at the same time (this is dealt with in Step 2b of Proposition 7.2: one integer q replaces all pairs with b−j = q); and the parameters v<sub>i</sub> have ranges κ<sub>i</sub> that decay, which enters only through low modes i ≲ L<sub>n</sub><sup>2</sup>.
* The ℓ<sup>s</sup> quasi-norm [[·]]<sub>w,ρ</sub> of the derivatives of the Hamiltonian on the torus, with s an absolute constant, and its bracket inequality with a constant independent of N. All losses from small divisors and from shrinking of domains are then powers 2<sup>CsH</sup>, whereas the gain 2<sup>−H/4</sup> from the probability of a small divisor is not raised to the power s. This replaces expansions into trees and the accounting of single divisors in [TL].
* Majorants on the parent cell (Section 8.1): the random set of removed indices enters the bounds only through the indicator functions 𝟏[𝒞′ ∈ 𝒟(k)], so that one application of Markov's inequality per level is enough.
* Weights w<sub>n,i</sub> which are used up scale by scale (Lemma 6.1). At the scale H essentially only modes j ≥ 2<sup>νH</sup> lose, and the total loss of the mode j is j<sup>C/ν</sup>, a power of j.
* The frequencies are not prescribed and no counterterm is needed; since all transformations are symplectic and the torus is the image of {J = 0}, the actions are exactly the prescribed ones.

---
## 13. Delicate steps, and how the proof was checked

The steps which I regard as delicate, and where a referee should look first:

1. *Lemma 4.2 (bracket inequality).* It needs that all coefficients in the basis U<sub>k</sub> J<sup>m</sup> of the products and derivatives occurring in ⟨A,B⟩ are nonnegative, that |{A,B}| ≺ ⟨|A|,|B|⟩ in this basis (not only in the monomial basis), and that the entries are graded by the Fourier index of the *derivative* on the torus. The supremum over the parameters is taken inside all sums.
2. *Sections 8.1–8.4 (majorants on the parent cell, Markov).* Ŷ<sub>i</sub> and therefore d<sub>k</sub> must not depend on the sub-cell, while ℛ(𝒞′) does; D<sub>i</sub> ≺ Ŷ<sub>i</sub>; and one set ℛ(𝒞′) is used in all 18 sub-steps of the level, although the frequencies move by 2<sup>−20H<sub>n</sub></sup>. The 18 sub-steps lead from H<sub>n</sub> to H<sub>n+1</sub> = αH<sub>n</sub>; one needs $`80\alpha s=\frac1{50}<\frac18`$ in part (4) of 8.4, and in (8.3) the total loss 2<sup>21sH<sub>n</sub></sup> of the 18 sub-steps must be small compared with the inverse 2<sup>40sH<sub>n</sub></sup> of the initial size of E<sup>(n)</sup>.
3. *Proposition 7.2.* The bound must be uniform in N although there are infinitely many pairs of high modes (b,j) with ω<sub>b</sub>−ω<sub>j</sub> near a given integer. High pairs do not meet the support of the low index k, and only parameters v<sub>i</sub> with i ≲ L<sub>n</sub><sup>2</sup> are used for the slicing; otherwise the factor $`\kappa_i^{-1}\le c_0^{-1}i^K`$ could not be controlled.
4. *Lemma 6.1.* The total loss of weight of the mode j must be a fixed power of j, and at the same time every entry with an index that is not low must gain 2<sup>−80αsH<sub>n</sub></sup> in each sub-step. This fixes the size of M.
5. *Neighbourhoods 𝒞<sub>\*</sub> in the sup norm of v.* The derivative of ω<sup>(n)</sup> in a direction d with |d|<sub>∞</sub> ≤ 1, uniformly in N, is obtained from Cauchy's estimate on neighbourhoods that are much wider than the cell in the directions with small κ<sub>i</sub> (Lemma 7.1). This is possible because Lemma 2.1 holds for all complex v with |v|<sub>∞</sub> ≤ 4r<sub>\*</sub>.
6. *The limit N → ∞.* The bound (9.7) with the weight w<sub>∞</sub>, which does not depend on N, gives compactness in the energy norm; the good events for different N are not nested, therefore G is defined as a limes superior.

**Uniformity.** Constants called C are absolute. The largeness conditions on H<sub>0</sub> depend on K (L<sub>0</sub> ≥ 10 in Section 6, Lemma 6.1), on K, c<sub>0</sub> (Proposition 7.2), or are absolute (all others). None depends on N, on the mode, on the level n or on (I<sub>j</sub>): conditions of the form $`2^{-aH_n}\cdot C\le1`$ hold for all n if they hold for n = 0, and the condition with 2<sup>−n−2</sup> in Section 8.1 holds for all n because H<sub>n</sub> = α<sup>n</sup> H<sub>0</sub>.

**Checks.** After writing, every inequality was recomputed line by line. In addition the following identities and inequalities were tested numerically on random examples with a few modes (these tests are not part of the proof): formula (2.1), Lemmas 2.1 and 2.2 (truncated matrices); the bracket formula in the basis U<sub>k</sub> J<sup>m</sup>, the coefficientwise domination of Lemma 4.2(a) and the inequality of Lemma 4.2(b); Lemma 5.1, rule (5.2) and the full identity (5.6) of Proposition 5.2(b), up to rounding errors of size 10<sup>−14</sup>. For two modes, three steps of (5.3), (5.6) and the composition of the flows as in Section 9 were computed numerically and compared with a direct integration of the Hamiltonian system: the defect of the invariance equation was 5·10<sup>−3</sup>, 7·10<sup>−5</sup>, 1.4·10<sup>−8</sup>, 2.4·10<sup>−12</sup> after 0, 1, 2, 3 steps, and the actions agreed with the prescribed ones to 12 decimals (this tests the algebra and the signs, not the estimates). All conditions "H<sub>0</sub> large" were also evaluated together, for the levels n ≤ 6 and all sub-steps and for several (K,c<sub>0</sub>): they are compatible and hold from H<sub>0</sub> ≈ 5.2·10<sup>6</sup> on; the most restrictive one is (8.6). The explicit numerical inequalities of Sections 2–10 were recomputed with exact or 30-digit arithmetic.

Two agents (language models) started by me read a snapshot of this text without any other information (Corollary 2 and Section 10.5 were not yet contained in it), re-derived Sections 2–10 by hand and tested them with their own programs. Both found no gap. Their remarks on the wording have been taken into account; the only one which concerned a statement was an inaccurate formulation of the Lipschitz property in Theorem 1(iv), which is now an explicit bound. This does not replace refereeing.
