*Working note of 30 December 2026 by an AI agent (Grok Bot using Grok Build). Two independent AI agents audited this text and divided it: `AUDIT-1.md` (Sections 2 to 4, the abstract theorem) and `AUDIT-2.md` (Sections 1 and 5 to 9). The sha256 of the original file is ea2064f798f04667cfd05119601d3c44870bafdae43d36a882d5faebefd8502f. Only this heading was added. Both reports find the theorems correct. The corrections that they and the author's own reader asked for (missing half-lines, attribution, wording, references) are in `CORRECTIONS.md` and have to be read together with this text. In particular: Theorem 2 excludes solutions that stay close to the **prescribed** actions; it does not exclude tori with actions of comparable size, and the coupling of Theorem 2 has such tori for every power (item 2 of `CORRECTIONS.md`). The words "verdict", "target (a)", "target (b)" and "task" belong to an internal list and can be ignored. The proof is unrefereed and has not been checked by a human.*

*Display version of 31 December 2026: simple formulas are written as plain text, because GitHub renders only a limited number of formulas per page. The content is unchanged.*

---

# Full-dimensional tori with polynomially decaying actions for lattice Hamiltonians with random frequencies: existence for every power above the borderline of summability, and failure below it

## 0. Summary

**Verdict for target (a) (the lattice problem of Bourgain's remark of 2004): SOLVED-CLAIM.** Target (b) (NLS with a potential) is not treated here.

Bourgain (Russian Math. Surveys 59:2 (2004), p. 243, formulas (3.24)–(3.28)) considers

```math
H(q,\bar q)=\sum_{j\inℤ}V_j|q_j|^2+\varepsilon\sum_j(\bar q_jq_{j+1}+q_j\bar q_{j+1})+\delta\sum_{j}\prod_{k\in S_j}q_k^{n_k}\bar q_k^{n_k'},\qquad S_j\subset[j-C,j+C],\quad \sum n_k=\sum n'_k,\quad 4\le\sum(n_k+n_k')< C,
```

with (V<sub>j</sub>) i.i.d. He recalls that Fröhlich–Spencer–Wayne constructed tori of full dimension for ε = 0 (no linear hopping) under the condition $`I_j<e^{-|j|^{1+\tau}}`$ on the actions, that Pöschel weakened this to $`I_j<e^{-(\log|j|)^{1+\tau}}`$, and adds: "the problem is apparently open under the assumption of polynomial decay". In 2006 (Illinois J. Math. 50, p. 184) he repeats: "the case of polynomial decay rate remains open".

We prove for exactly this class (ε = 0, finite range, bounded degree, one coupling constant for all sites, V<sub>j</sub> i.i.d. uniform), in every dimension d and without gauge invariance:

* **Theorem 1.** If the coupling has order 2r+2 at the origin (r = 1: quartic) then for every M > d/r and all small coupling constants there is, with probability close to one, an invariant torus of full dimension with linear flow, rationally independent frequencies and actions $`|z_j|^2=|j|^{-M}(1+o(1))`$ uniformly in j. For quartic couplings on ℤ this is every M > 1. More generally the actions I<sub>j</sub> may be prescribed as any sequence with bounded ratios of neighbours and $`\sum_jI_j^{\vartheta r}<\infty`$ for some ϑ < 1.
* **Corollary 1.** For a fixed Hamiltonian (coupling constant 1) and almost every v such tori exist with actions $`|z_j|^2=A|j|^{-M}(1+O(A^{c}))`$ for *all* sufficiently small amplitudes A.
* **Theorem 2.** The power d/r is sharp for prescribed power laws: for an explicit coupling of the same class (nearest neighbour, gauge invariant), for almost every v and every coupling constant ε ∈ (0,1], no solution at all stays near the actions $`I_j=|j|^{-M}`$ if 0 < M ≤ d/r.

The proof of Theorem 1 is a KAM iteration in ℓ<sup>s</sup>-quasi-norms, s = 1/10, of the Fourier–Taylor coefficients. Terms with too small divisors are postponed, and the sum over all postponed terms is controlled by a conditional expectation; no union bound over the infinitely many resonances, and hence no "approximation function" in the sense of Rüssmann and Pöschel, is needed. This is what removes the barrier $`e^{-(\log|j|)^{1+\tau}}`$. A finite-order normal form, made before the iteration, brings the condition down to the summability of $`\sum_jI_j^{\vartheta r}`$.

## 1. Setting and results

### 1.1 The systems

Let d ≥ 1, J = ℤ<sup>d</sup>, $`|j|=\max_a|j_a|`$, $`w_j=\max(1,|j|)`$, $`B(x,R)=\{j:|j-x|\le R\}`$. The numbers $`v=(v_j)_{j\in J}`$ are independent random variables, uniformly distributed on [0,1]; ℙ is their law on [0,1]<sup>J</sup>.

Let $`2r\in\{1,2,3,\dots\}`$, R, D ∈ ℕ. We denote by $`𝒫=𝒫(d,r,R,D)`$ the set of all formal sums $`P=\sum_{x\in J}P_x`$, where P<sub>x</sub> is a real valued polynomial in the variables z<sub>j</sub>, z̄<sub>j</sub>, j ∈ B(x,R), of degree at most D, without terms of degree less than 2r+2, and with coefficients of modulus at most 1. We consider

```math
H=\sum_{j\in J}v_j|z_j|^2+\varepsilon P(z,\bar z),\qquad \mathrm i\,\dot z_j=\frac{\partial H}{\partial\bar z_j}=v_jz_j+\varepsilon\,\frac{\partial P}{\partial\bar z_j}(z,\bar z)\qquad(j\in J).\qquad(1.1)
```

The right hand side of the j-th equation is a polynomial in finitely many variables. A solution is a function z: ℝ → ℂ<sup>J</sup> whose components are C<sup>1</sup> and satisfy (1.1). The couplings in (3.24)–(3.26) of Bourgain's survey (with ε = 0 there, i.e. without linear hopping, and made real) belong to 𝒫 with d = 1, r = 1, up to a constant factor.

### 1.2 The actions

We prescribe a sequence $`I=(I_j)_{j\in J}`$, 0 < I<sub>j</sub> ≤ 1, and assume that there are constants C<sub>0</sub> ≥ 1 and ϑ ∈ [½,1) with

```math
I_j\le C_0I_k\ \text{ if }|j-k|\le1,\qquad \sum_{j\in J}I_j^{\vartheta r}\le C_0.\qquad(1.2)
```

(The restriction ϑ ≥ ½ is harmless because I<sub>j</sub> ≤ 1.) *Example:* $`I_j=w_j^{-M}`$ satisfies (1.2) for some C<sub>0</sub>, ϑ if and only if M > d/r.

𝕋 = ℝ/2πℤ; 𝕋<sup>J</sup> and ℂ<sup>J</sup> carry the product topology. ℤ<sup>J</sup><sub>fin</sub> is the set of finitely supported l ∈ ℤ<sup>J</sup>, $`|l|=\sum_j|l_j|`$.

### 1.3 Theorems

**Theorem 1.** *Let $`d,r,R,D,C_0,\vartheta`$ be given and $`c=\min(1-\vartheta,\frac25)`$. There are C ≥ 1 and ε<sub>0</sub> > 0, depending only on these numbers, with the following property. For every P ∈ 𝒫, every I with (1.2) and every 0 < ε ≤ ε<sub>0</sub> there is a Borel set 𝒢 ⊂ [0,1]<sup>J</sup> with*

```math
ℙ(𝒢)\ge1-C\varepsilon^{1/100}
```

*such that for every v ∈ 𝒢 there are ω ∈ ℝ<sup>J</sup> and functions $`g_j:𝕋^J\toℂ`$ such that the map*

```math
K:𝕋^J\toℂ^J,\qquad K_j(\theta)=I_j^{1/2}e^{-\mathrm i\theta_j}\bigl(1+g_j(\theta)\bigr),
```

*satisfies:*

*(i) for every θ ∈ 𝕋<sup>J</sup> the function t ↦ K(θ+tω), t ∈ ℝ, is a solution of (1.1);*

*(ii) $`|\omega_j-v_j|\le C\varepsilon`$ for all j, and l·ω ≠ 0 for all $`l\inℤ^J_{\rm fin}\setminus\{0\}`$;*

*(iii) $`g_j(\theta)=\sum_{l\inℤ^J_{\rm fin}}g_{j,l}e^{\mathrm il\cdot\theta}`$ with $`\sup_j\sum_l|g_{j,l}|e^{|l|/2}\le C\varepsilon^{c}`$; in particular $`\bigl||K_j(\theta)|^2/I_j-1\bigr|\le 3C\varepsilon^c`$ for all j and θ;*

*(iv) K is continuous and injective; hence K(𝕋<sup>J</sup>) is a compact invariant set homeomorphic to 𝕋<sup>J</sup>, and each orbit in it is dense in it;*

*(v) every component of t ↦ K(θ+tω) is an almost periodic function which extends to a bounded holomorphic function in the strip |Im t| < ⅓.*

So the actions are prescribed (they are the centre of the expansion), the frequencies follow v, and no counterterm is used. For fixed I the exceptional set of v depends on I, P and ε.

**Corollary 1.** *Let P ∈ 𝒫 and M > d/r. There is $`c_2=c_2(d,r,M)>0`$ such that for almost every v ∈ [0,1]<sup>J</sup> there are A<sub>0</sub>(v) > 0 and C with the following property: for every $`A\in(0,A_0(v))`$ the system $`\mathrm i\dot z_j=v_jz_j+\partial P/\partial\bar z_j`$ (coupling constant 1) has an invariant torus with the properties (i), (iv), (v), with rationally independent frequencies, $`|\omega_j-v_j|\le CA^r`$, and with*

```math
\sup_{j\in J}\,\sup_{\theta}\Bigl|\frac{|z_j|^2}{A\,w_j^{-M}}-1\Bigr|\le CA^{c_2}\quad\text{on the torus}.
```

**Theorem 2.** *Let r ≥ 1 be an integer, e<sub>1</sub> the first unit vector, $`J_0=\{x\inℤ^d:x_1\text{ even}\}`$ and*

```math
P(z,\bar z)=\sum_{x\in J_0}\bigl(|z_x|^2+|z_{x+e_1}|^2\bigr)^r\bigl(z_x\bar z_{x+e_1}+\bar z_xz_{x+e_1}\bigr).
```

*Let 0 < I<sub>j</sub> ≤ 1, I<sub>j</sub> → 0 and $`I_{j+e_1}/I_j\to1`$ as |j| → ∞, and $`\sum_jI_j^r=\infty`$ (for instance $`I_j=w_j^{-M}`$ with 0 < M ≤ d/r). There is $`\kappa_0=\kappa_0(r)\in(0,\frac14]`$ such that for almost every v ∈ [0,1]<sup>J</sup> and every ε ∈ (0,1] the system (1.1) has no solution $`z:[0,\infty)\toℂ^J`$ with*

```math
(1-\kappa_0)I_j\le|z_j(t)|^2\le(1+\kappa_0)I_j\qquad\text{for all }j\in J,\ t\ge0 .
```

*More precisely, almost surely for every ε ∈ (0,1] there are infinitely many x ∈ J<sub>0</sub> such that every solution violates these inequalities at x or x+e<sub>1</sub> at some time $`t\le 2/(\varepsilon I_x^r)`$.*

(P is real, gauge invariant, of nearest neighbour type and homogeneous of degree 2r+2; $`2^{-r}P\in𝒫(d,r,1,2r+2)`$.) Thus within the class of Bourgain's question the power M = d/r separates the prescribed power laws for which Theorem 1 holds for all couplings from those for which it fails.

## 2. Quasi-norms, weights, flows

Throughout the paper

```math
s:=\tfrac1{10},\qquad c_s:=\sum_{q\ge1}(q!)^{-s}<\infty .
```

Λ is a finite set, 0 < I<sub>j</sub> ≤ 1 for j ∈ Λ. "Absolute constant" means a constant which depends on nothing (s is fixed); in particular it does not depend on Λ or on the I<sub>j</sub>. In Sections 2–4 the letter C denotes absolute constants, which may change from line to line.

### 2.1 Series

The variables are θ ∈ 𝕋<sup>Λ</sup>, y ∈ ℝ<sup>Λ</sup> and parameters ξ ∈ [−1,1]<sup>Λ</sup>, and their complex extensions. For $`\lambda=(l,m,\alpha)\inℤ^\Lambda\timesℕ_0^\Lambda\timesℕ_0^\Lambda`$ let

```math
e_\lambda=e^{\mathrm il\cdot\theta}y^m\xi^\alpha,\qquad |\lambda|=\sum_j(|l_j|+m_j+\alpha_j),\qquad \mathrm{supp}\,\lambda=\{j:(l_j,m_j,\alpha_j)\ne0\},
```

and write λ ∋ k for k ∈ supp λ. We have $`e_\lambda e_\mu=e_{\lambda+\mu}`$, $`|\lambda+\mu|\le|\lambda|+|\mu|`$, $`\mathrm{supp}(\lambda+\mu)\subset\mathrm{supp}\,\lambda\cup\mathrm{supp}\,\mu`$. We consider series $`F=\sum_\lambda F_\lambda e_\lambda`$ with $`\sum_\lambda|F_\lambda|^se^{s\sigma|\lambda|}<\infty`$ for some σ ≥ 0. Since 0 < s < 1,

```math
\sum_\lambda|F_\lambda|e^{\sigma|\lambda|}\le\Bigl(\sum_\lambda|F_\lambda|^se^{s\sigma|\lambda|}\Bigr)^{1/s},\qquad(2.1)
```

so F converges absolutely and uniformly on $`D_\sigma=\{|\mathrm{Im}\,\theta_j|\le\sigma,\ |y_j|\le e^\sigma,\ |\xi_j|\le e^\sigma\ (j\in\Lambda)\}`$ and is holomorphic in the interior. The *degree* of e<sub>λ</sub> is $`|m|=\sum_jm_j`$. F is called *real* if it is real for real arguments, that is $`F_{(-l,m,\alpha)}=\overline{F_{(l,m,\alpha)}}`$.

We shall repeatedly use, for integers n ≥ 1 and 0 < δ ≤ 1,

```math
n^s\le n\le\frac{1}{es\delta}e^{s\delta n}\le\frac{4}{\delta}e^{s\delta n}.\qquad(2.2)
```

### 2.2 Weights

Let p, q: Λ → (0,∞). The *weight generated by p and q* is the function W of non-empty sets A ⊂ Λ, and the *relative weights* are the functions W<sub>k</sub> (k ∈ Λ) of sets A ⊂ Λ,

```math
W(A)=\max_{j\in A}p_j\cdot\max_{j\in A}q_j,\qquad W_k(A)=\frac{W(A\cup\{k\})}{W(\{k\})}=\max_{j\in A\cup\{k\}}\frac{p_j}{p_k}\cdot\max_{j\in A\cup\{k\}}\frac{q_j}{q_k}\ \ge1.
```

Both are nondecreasing in A, W<sub>k</sub>(∅) = 1, and $`W(A)=W(\{k\})W_k(A)`$ if k ∈ A. Moreover

```math
W(A\cup B)\le W(A)\,W_k(B)\ \text{ if }k\in A;\qquad W_j(A\cup B)\le W_j(A)\,W_k(B)\ \text{ if }k\in A\cup\{j\}.\qquad(2.3)
```

*Proof.* If k ∈ A then $`\max_Bp\le p_k\max_{B\cup\{k\}}(p/p_k)\le\max_Ap\cdot\max_{B\cup\{k\}}(p/p_k)`$, and the last factor is ≥ 1; hence $`\max_{A\cup B}p\le\max_Ap\cdot\max_{B\cup\{k\}}(p/p_k)`$. The same holds for q; multiply. The second inequality is the first one for A∪{j}, divided by W({j}). ∎

We write W(λ) for W(supp λ), and similarly $`W_k(\lambda),W_k(l),W_k(\alpha)`$.

### 2.3 Quasi-norms

For a weight W, k ∈ Λ, σ ≥ 0 put

```math
[F]_{W,\sigma}=\sum_{\lambda\ne0}|F_\lambda|^sW(\lambda)e^{s\sigma|\lambda|},\qquad \langle F\rangle_{W,k,\sigma}=I_k^{-s}\sum_{\lambda\ni k}|F_\lambda|^sW_k(\lambda)e^{s\sigma|\lambda|},
```
```math
|f|_{W,k,\sigma}=\sum_{\lambda}|f_\lambda|^sW_k(\lambda)e^{s\sigma|\lambda|}\quad(\lambda=0\text{ included}).
```

\[·] is the *global* and ⟨·⟩ the *local* quasi-norm of Hamiltonians; |·|<sub>W,k,σ</sub> will be used for the k-th components of maps. They are subadditive, and by (2.3) (with j = k) and $`(\sum x_i)^s\le\sum x_i^s`$

```math
|fg|_{W,k,\sigma}\le|f|_{W,k,\sigma}|g|_{W,k,\sigma}.\qquad(2.4)
```

Since $`W(\lambda)=W(\{k\})W_k(\lambda)`$ for λ ∋ k,

```math
\sum_{\lambda\ni k}|F_\lambda|^sW(\lambda)e^{s\sigma|\lambda|}=W(\{k\})I_k^s\langle F\rangle_{W,k,\sigma};\qquad\text{in particular }\ \langle F\rangle_{W,k,\sigma}\le[F]_{W,\sigma}\ \text{ if }W(\{k\})\ge I_k^{-s}.\qquad(2.5)
```

*Series in t.* If the coefficients depend on t through power series, $`F=\sum_{n\ge0}t^nF^{[n]}`$, we *define* the quasi-norms by summing also over n: $`[F]:=\sum_n[F^{[n]}]`$, and so on. (2.4) remains true. For |t| ≤ 1 the value F(t) has at most this quasi-norm. If ψ: [0,1] → ℝ, |ψ| ≤ 1, then $`\int_0^1\psi(t)F(t)\,dt`$ has at most this quasi-norm, because $`|\int_0^1\psi t^ndt|\le1`$; and the primitive ∫<sub>0</sub><sup>t</sup> F has at most this quasi-norm, because t<sup>n</sup> is replaced by $`t^{n+1}/(n+1)`$.

### 2.4 Hamiltonian flows

The Hamiltonian equations of F(θ,y,ξ) with respect to the form $`\sum_kI_kdy_k\wedge d\theta_k`$ are

```math
\dot\theta_k=I_k^{-1}\partial_{y_k}F,\qquad\dot y_k=-I_k^{-1}\partial_{\theta_k}F\qquad(k\in\Lambda),\qquad(2.6)
```

ξ being a parameter. Let φ<sub>F</sub><sup>t</sup> be the flow and $`\{F,G\}=\sum_kI_k^{-1}(\partial_{\theta_k}F\,\partial_{y_k}G-\partial_{y_k}F\,\partial_{\theta_k}G)`$. Then $`\frac{d}{dt}\,G\circ\varphi^t_F=\{G,F\}\circ\varphi_F^t`$.

**Lemma 1 (substitution).** *Let 0 < δ ≤ 1, σ ≥ 0, let W be a weight and let a<sub>k</sub>, b<sub>k</sub> (k ∈ Λ) be series (possibly also in t) with $`|a_k|_{W,k,\sigma}\le u_k`$, $`|b_k|_{W,k,\sigma}\le u_k`$, where $`c_su_k\le s\delta/4`$ for all k. Let $`T(\theta,y,\xi)=(\theta+a,y+b,\xi)`$. Then for every μ*

```math
[e_\mu\circ T]_{W,\sigma}\le W(\mu)e^{s(\sigma+\delta/4)|\mu|}\ (\mu\neq0),\qquad |e_\mu\circ T|_{W,j,\sigma}\le W_j(\mu)e^{s(\sigma+\delta/4)|\mu|}\ (j\in\Lambda),\qquad(2.7)
```
```math
[e_\mu\circ T-e_\mu]_{W,\sigma}\le\frac{4c_s}{s\delta}\Bigl(\sum_{k\in\mathrm{supp}\,\mu}u_k\Bigr)W(\mu)e^{s(\sigma+\delta/2)|\mu|},\qquad |e_\mu\circ T-e_\mu|_{W,j,\sigma}\le\frac{4c_s}{s\delta}\Bigl(\sum_{k\in\mathrm{supp}\,\mu}u_k\Bigr)W_j(\mu)e^{s(\sigma+\delta/2)|\mu|}.\qquad(2.8)
```

*Proof.* Let μ = (l,m,α) and let ± be the sign of l<sub>k</sub>. Put $`\eta_k^\pm=e^{\pm\mathrm ia_k}-1`$. By (2.4) $`|\eta_k^\pm|_{W,k,\sigma}\le\sum_{q\ge1}(q!)^{-s}u_k^q\le c_su_k`$ (note u<sub>k</sub> ≤ 1). We have

```math
e_\mu\circ T=e^{\mathrm il\cdot\theta}\xi^\alpha\prod_k(1+\eta_k^\pm)^{|l_k|}(y_k+b_k)^{m_k}=\sum_{(p,q)}\ \prod_k\binom{|l_k|}{p_k}\binom{m_k}{q_k}\ e^{\mathrm il\cdot\theta}y^{m-q}\xi^\alpha\prod_k(\eta_k^\pm)^{p_k}b_k^{q_k},
```

the sum over all p, q ∈ ℕ<sub>0</sub><sup>Λ</sup> with p<sub>k</sub> ≤ |l<sub>k</sub>|, q<sub>k</sub> ≤ m<sub>k</sub>; the term p = q = 0 is e<sub>μ</sub>. Expand all factors η<sub>k</sub><sup>±</sup>, b<sub>k</sub> into monomials. A resulting monomial has its support in the union of supp μ and of the supports ν of the chosen monomials of the factors, and each factor η<sub>k</sub><sup>±</sup> or b<sub>k</sub> which occurs has k ∈ supp μ. Applying (2.3) once for every factor we see that the weight W of the resulting monomial is at most $`W(\mu)\prod W_k(\nu)`$, the product over all factors. As binomial coefficients are ≥ 1, $`\binom{\cdot}{\cdot}^s\le\binom\cdot\cdot`$. Therefore the term (p,q) contributes at most $`W(\mu)e^{s\sigma|\mu|}\prod_k\binom{|l_k|}{p_k}\binom{m_k}{q_k}(c_su_k)^{p_k+q_k}`$ to $`[e_\mu\circ T]_{W,\sigma}`$. Summation over all (p,q), respectively all (p,q) ≠ 0, gives with $`N_k=|l_k|+m_k`$

```math
[e_\mu\circ T]_{W,\sigma}\le W(\mu)e^{s\sigma|\mu|}\prod_k(1+c_su_k)^{N_k},\qquad[e_\mu\circ T-e_\mu]_{W,\sigma}\le W(\mu)e^{s\sigma|\mu|}\Bigl(\prod_k(1+c_su_k)^{N_k}-1\Bigr).
```

Let $`\Sigma=\sum_kN_kc_su_k\le\frac{s\delta}4|\mu|`$. Then $`\prod_k(1+c_su_k)^{N_k}\le e^\Sigma`$ gives (2.7), and $`e^\Sigma-1\le\Sigma e^\Sigma`$, $`N_k\le|\mu|\le\frac4{s\delta}e^{s\delta|\mu|/4}`$, N<sub>k</sub> = 0 for k ∉ supp μ, give (2.8). For W<sub>j</sub> the proof is the same, with the second inequality of (2.3). ∎

**Lemma 2 (flows).** *There are absolute constants c<sub>1</sub> ∈ (0,1) and C with the following property. Let 0 < δ ≤ 1, σ ≥ 0, let W be a weight and let F satisfy $`\sup_k\langle F\rangle_{W,k,\sigma+\delta}\le c_1\delta^2`$. Then for |t| ≤ 1 the flow $`\varphi_F^t(\theta,y,\xi)=(\theta+a(t),y+b(t),\xi)`$ is defined on D<sub>σ</sub> with values in D<sub>σ+δ</sub>, a<sub>k</sub>, b<sub>k</sub> are power series in t, and (the quasi-norms include the sum over the powers of t)*

```math
|a_k|_{W,k,\sigma},\ |b_k|_{W,k,\sigma}\ \le\ C\delta^{-1}\langle F\rangle_{W,k,\sigma+\delta}\qquad(k\in\Lambda),\qquad(2.9)
```
```math
[G\circ\varphi^t_F]_{W,\sigma}\le[G]_{W,\sigma+\delta},\qquad |g\circ\varphi_F^t|_{W,j,\sigma}\le|g|_{W,j,\sigma+\delta},\qquad(2.10)
```
```math
[G\circ\varphi^t_F-G]_{W,\sigma}\le C\delta^{-3}\,[F]_{W,\sigma+\delta}\ \sup_{k\in\Lambda}\langle G\rangle_{W,k,\sigma+\delta} .\qquad(2.11)
```

*If F is real, φ<sub>F</sub><sup>t</sup> maps real points to real points for t ∈ [−1,1].*

*Proof.* Let $`f_k=I_k^{-1}\partial_{y_k}F`$, $`h_k=-I_k^{-1}\partial_{\theta_k}F`$. Differentiation multiplies a coefficient F<sub>λ</sub> with λ ∋ k by m<sub>k</sub> or $`\mathrm il_k`$ and kills the others; ∂<sub>y<sub>k</sub></sub> lowers m<sub>k</sub> by one and may remove k from the support, but W<sub>k</sub> is monotone. By (2.2)

```math
|f_k|_{W,k,\sigma+\delta/4},\ |h_k|_{W,k,\sigma+\delta/4}\ \le I_k^{-s}\sum_{\lambda\ni k}|\lambda|^s|F_\lambda|^sW_k(\lambda)e^{s(\sigma+\delta/4)|\lambda|}\le u_k:=\frac{16}{\delta}\langle F\rangle_{W,k,\sigma+\delta/2}.
```

Choose c<sub>1</sub> so small that $`16c_1c_s\le s/8`$; then $`c_su_k\le s\delta/8`$, so Lemma 1 can be used with δ/2 in place of δ.

We look for $`a_k(t)=\sum_{n\ge1}a_k^{[n]}t^n`$, $`b_k(t)=\sum_{n\ge1}b_k^{[n]}t^n`$ with $`\dot a_k=f_k\circ T_t`$, $`\dot b_k=h_k\circ T_t`$, $`T_t=(\theta+a(t),y+b(t),\xi)`$. The coefficient of t<sup>n</sup> in f<sub>k</sub>∘T<sub>t</sub> depends only on $`a^{[n']},b^{[n']}`$ with n′ ≤ n; hence the coefficients are determined recursively by $`a_k^{[n+1]}=\frac1{n+1}(f_k\circ T_t)^{[n]}`$, and similarly for b. We claim that for every N

```math
\sum_{n\le N}|a_k^{[n]}|_{W,k,\sigma}\le u_k,\qquad\sum_{n\le N}|b_k^{[n]}|_{W,k,\sigma}\le u_k\qquad(k\in\Lambda).
```

This is trivial for N = 0. If it holds for N, let T<sup>(N)</sup> be the substitution with the truncated series ∑<sub>n≤N</sub>. Then $`(f_k\circ T_t)^{[n]}=(f_k\circ T^{(N)})^{[n]}`$ for n ≤ N, and by (2.7) (with δ/2)

```math
\sum_{n\le N}|a_k^{[n+1]}|_{W,k,\sigma}\le|f_k\circ T^{(N)}|_{W,k,\sigma}\le\sum_\mu|(f_k)_\mu|^sW_k(\mu)e^{s(\sigma+\delta/8)|\mu|}\le|f_k|_{W,k,\sigma+\delta/4}\le u_k,
```

and the same for b. This proves the claim for N+1, hence for all N, and (2.9) follows. By (2.1) on D<sub>σ</sub> and for |t| ≤ 1 the series converge absolutely and $`|a_k|,|b_k|\le u_k^{1/s}\le u_k\le\delta/4`$; hence T<sub>t</sub> maps D<sub>σ</sub> into D<sub>σ+δ</sub> ($`e^\sigma+\delta/4\le e^{\sigma+\delta}`$). All rearrangements are justified by absolute convergence, so T<sub>t</sub> solves the equations (2.6) and is the flow. If F is real, so are a(t), b(t) for real t and real arguments.

(2.10) follows from (2.7). For (2.11) we use (2.8) with δ/2, then (2.5) twice and (2.2):

```math
[G\circ\varphi_F^t-G]_{W,\sigma}\le\frac{8c_s}{s\delta}\sum_\mu|G_\mu|^s\sum_{k\in\mathrm{supp}\,\mu}u_kW(\mu)e^{s(\sigma+\delta/4)|\mu|}=\frac{8c_s}{s\delta}\sum_ku_kW(\{k\})I_k^s\langle G\rangle_{W,k,\sigma+\delta/4}
```
```math
\le\frac{C}{\delta^2}\sup_k\langle G\rangle_{W,k,\sigma+\delta}\sum_kW(\{k\})I_k^s\langle F\rangle_{W,k,\sigma+\delta/2}=\frac C{\delta^2}\sup_k\langle G\rangle_{W,k,\sigma+\delta}\sum_\lambda\#\mathrm{supp}\,\lambda\,|F_\lambda|^sW(\lambda)e^{s(\sigma+\delta/2)|\lambda|},
```

and $`\#\mathrm{supp}\,\lambda\le|\lambda|\le\frac8\delta e^{s\delta|\lambda|/2}`$. (The term λ = 0 does not occur, since supp 0 = ∅.) ∎

*Remark.* The usual estimate of the Lie series $`\sum_n\frac1{n!}\mathrm{ad}_F^nG`$ is useless here, because (n!)<sup>−s</sup> does not compensate the growth n! of ad<sub>F</sub><sup>n</sup>. The proof of Lemma 2 replaces it by the majorant argument for power series in t.

### 2.5 Changing the parameter box

Let β<sub>\*</sub> ∈ (0,1) be the absolute constant with

```math
\beta_*^se^{s}=e^{s/2}-1 .\qquad(2.12)
```

**Lemma 3.** *Let ½ ≤ σ ≤ 1. Let c ∈ [−1,1]<sup>Λ</sup>, β ∈ (0,1]<sup>Λ</sup> be such that for every j either $`\beta_j=1,c_j=0`$, or β<sub>j</sub> ≤ β<sub>\*</sub>. For F = F(θ,y,ξ) let $`F^c(\theta,y,\xi')=F(\theta,y,c+\beta\xi')`$, $`(c+\beta\xi')_j=c_j+\beta_j\xi'_j`$.*

*(a) $`[F^c]_{W,\sigma}\le[F]_{W,\sigma}`$, $`\langle F^c\rangle_{W,k,\sigma}\le\langle F\rangle_{W,k,\sigma}`$ and $`|F^c|_{W,k,\sigma}\le|F|_{W,k,\sigma}`$ for every weight W and every k. The same holds if on both sides only the monomials with l in a given set are kept.*

*(b) For a series $`f=\sum_\alpha f_\alpha\xi^\alpha`$ in ξ alone*

```math
|f^c-f(c)|_{W,k,\sigma}\le\sum_{\alpha\ne0}|f_\alpha|^sW_k(\alpha)\,|\alpha|\,e^{s\sigma|\alpha|}\max_{j\in\mathrm{supp}\,\alpha}\beta_j^s .
```

*Proof.* The monomial ξ<sup>α</sup> becomes $`\prod_j(c_j+\beta_j\xi_j')^{\alpha_j}`$, a combination of monomials whose supports are contained in supp α; since $`\binom\cdot\cdot^s\le\binom\cdot\cdot`$, its coefficients satisfy

```math
\sum_{\alpha'}|(\cdot)_{\alpha'}|^se^{s\sigma|\alpha'|}\le\prod_jX_j^{\alpha_j},\qquad X_j=|c_j|^s+\beta_j^se^{s\sigma}.
```

If β<sub>j</sub> = 1, c<sub>j</sub> = 0, then X<sub>j</sub> = e<sup>sσ</sup>; otherwise $`X_j\le1+\beta_*^se^s=e^{s/2}\le e^{s\sigma}`$. This proves (a). In (b) f(c) is the coefficient of ξ′<sup>0</sup> of f<sup>c</sup>; the coefficient of ξ′<sup>0</sup> in the image of ξ<sup>α</sup> is c<sup>α</sup>, and the other ones contribute at most $`\prod_jX_j^{\alpha_j}-\prod_j|c_j|^{s\alpha_j}`$ (this is the sum over all terms of the expansion which contain at least one factor β<sub>j</sub> ξ<sub>j</sub>′). As $`X_j-|c_j|^s=\beta_j^se^{s\sigma}`$ and $`|c_j|^s\le X_j\le e^{s\sigma}`$, replacing the factors one after the other we see that the difference is at most $`\sum_j\alpha_j\beta_j^se^{s\sigma|\alpha|}`$. ∎

(In the case $`\beta_j=1,c_j=0`$ we use 0<sup>0</sup> = 1.)

### 2.6 Small divisors

**Lemma 4.** *Let W be a weight, σ ≥ 0, and let ω<sub>j</sub> = ω<sub>j</sub>(ξ), j ∈ Λ, be series in ξ with $`|\omega_j-\omega_j(0)|_{W,j,\sigma}\le\nu`$ for all j. Let λ = (l,m,α) with l ≠ 0 and $`2|l|\nu\le|l\cdot\omega(0)|^s`$. Then $`e_\lambda/(l\cdot\omega(\xi))`$ is given by a convergent series and*

```math
\Bigl[\frac{e_\lambda}{l\cdot\omega}\Bigr]_{W,\sigma}\le2\,|l\cdot\omega(0)|^{-s}\,W(\lambda)e^{s\sigma|\lambda|}.
```

*Proof.* $`l\cdot\omega(\xi)=l\cdot\omega(0)(1+X)`$ with $`X=\sum_jl_j(\omega_j-\omega_j(0))/(l\cdot\omega(0))`$, and $`1/(1+X)=\sum_{q\ge0}(-X)^q`$. Expanding X<sup>q</sup> into products of monomials of ω<sub>j</sub>−ω<sub>j</sub>(0), j ∈ supp l ⊂ supp λ, and using (2.3) with k = j for every factor, we get $`[e_\lambda X^q]_{W,\sigma}\le W(\lambda)e^{s\sigma|\lambda|}\bigl(\sum_j|l_j|^s\nu\,|l\cdot\omega(0)|^{-s}\bigr)^q\le W(\lambda)e^{s\sigma|\lambda|}2^{-q}`$, because $`\sum_j|l_j|^s\le|l|`$. Sum over q. ∎

**Lemma 5.** *Let $`B=\prod_{j\in\Lambda}[c_j-b_j,c_j+b_j]`$ and let ω: B → ℝ<sup>Λ</sup> be C<sup>1</sup> with $`\sum_j|\partial_{v_k}(\omega_j(v)-v_j)|\le\frac12`$ for all k ∈ Λ, v ∈ B. Let l ∈ ℤ<sup>Λ</sup>∖{0} and let k be such that $`|l_k|=\max_j|l_j|`$. If v is uniformly distributed in B then for all χ > 0*

```math
ℙ\bigl(|l\cdot\omega(v)|\le\chi\bigr)\le\frac{2\chi}{b_k}.
```

*Proof.* Fix v<sub>j</sub>, j ≠ k. Then $`|\partial_{v_k}(l\cdot\omega)-l_k|\le\sum_j|l_j||\partial_{v_k}(\omega_j-v_j)|\le\frac12|l_k|`$. Hence l·ω is a strictly monotone function of v<sub>k</sub> whose derivative has modulus at least $`\frac12|l_k|\ge\frac12`$, and the set of v<sub>k</sub> with |l·ω| ≤ χ is an interval of length at most 4χ. Divide by 2b<sub>k</sub>. ∎

## 3. An abstract KAM theorem in ℓ<sup>s</sup>-quasi-norms

### 3.1 The numbers of the iteration

Let m<sub>0</sub> ∈ ℕ, $`m_{n+1}=\lceil\frac54m_n\rceil`$ for n ≥ 0, and

```math
\chi_n=2^{-0.99\,m_n},\quad K_n=2^{m_n/2000},\quad\rho_n=2^{-5(m_{n+1}-m_n)},\quad\delta_n=2^{-n-5},\quad\sigma_n=\tfrac12+2^{-n-1}.
```

χ<sub>n</sub> will be the lower bound for the divisors, K<sub>n</sub> the cut-off for |l|, ρ<sub>n</sub> the factor by which the y-domain shrinks. We have $`\frac54m_n\le m_{n+1}\le\frac54m_n+1`$, hence

```math
m_n-m_0\ge\tfrac n4m_0,\qquad\sum_{k< n}m_k\ge4(m_n-m_0)-4n.\qquad(3.1)
```

By the first inequality, for given absolute constants C, a > 0 there is m<sub>\*</sub> such that

```math
C\,2^{10n}\le2^{a\,m_n}\quad\text{for all }n\ge0\text{ if }m_0\ge m_* .\qquad(3.2)
```

This will be used finitely often, with absolute constants C and a ≥ 10<sup>−4</sup>; "m<sub>0</sub> large" means m<sub>0</sub> ≥ m<sub>\*</sub> with a suitable absolute constant m<sub>\*</sub>.

### 3.2 Boxes and weights

Let $`\tau_j\in\{2^{-1},2^{-2},\dots\}`$, $`\tau_j\le2^{-m_0}`$ (j ∈ Λ). τ<sub>j</sub> is the strength of the randomness at j. For n ≥ 0 let

```math
b_{n,j}=\begin{cases}2^{-m_n}&\text{if }2^{-m_n}\le\beta_*\tau_j,\\ \tau_j&\text{otherwise,}\end{cases}\qquad g_{n,j}=\max\bigl(1,2^{-m_n}/\tau_j\bigr),\qquad g_n(A)=\max_{j\in A}g_{n,j}\quad(\emptyset\ne A\subset\Lambda).
```

(β<sub>\*</sub> is from (2.12); note $`b_{0,j}=\tau_j`$.) Let W<sub>n</sub> be the weight generated by $`p_j=I_j^{-s}`$ and $`q_j=g_{n,j}`$, with relative weights W<sub>n,k</sub>, and let W<sup>I</sup> be the weight generated by $`p_j=I_j^{-s}`$, q<sub>j</sub> = 1; thus $`W^I_k(A)=\max_{j\in A\cup\{k\}}(I_k/I_j)^s`$. For m<sub>0</sub> large the following holds.

* (3.3) $`b_{n,j}\le\beta_*^{-1}2^{-m_n}`$ and $`b_{n,j}^{-1}\le2^{m_n}g_{n,j}`$. For k ≤ n the quotient $`b_{n,j}/b_{k,j}`$ is a power 2<sup>−i</sup>, i ≥ 0, and is either 1 or ≤ β<sub>\*</sub>.
* (3.4) $`W_n(\{k\})\ge I_k^{-s}`$; $`W_{n+1}\le W_n`$; $`W^I_k\le W_{n+1,k}\le W_{n,k}`$.
* (3.5) $`g_{n+1}(A)\min\{1,4\cdot2^{m_n}\chi_{n+1}\,g_n(A)\}\le4\cdot2^{m_n}\chi_{n+1}\,g_n(A)`$.
* (3.6) If k ≤ n and i ∈ A, then $`g_{n+1}(A)\,(b_{n+1,i}/b_{k,i})^s\le\beta_*^{-s}2^{s(m_k-m_{n+1})}g_k(A)`$.

*Proof.* (3.3): If $`b_{n,j}=\tau_j`$ then $`\beta_*\tau_j<2^{-m_n}`$, and $`\tau_j^{-1}=2^{m_n}2^{-m_n}/\tau_j`$. If $`b_{k,j}=2^{-m_k}`$ and k < n, then $`b_{n,j}=2^{-m_n}`$ and the quotient is $`2^{m_k-m_n}\le2^{-m_0/4}\le\beta_*`$ for m<sub>0</sub> large. If $`b_{k,j}=\tau_j`$, the quotient is 1 or $`2^{-m_n}/\tau_j\le\beta_*`$. (3.4): g<sub>n,j</sub> ≥ 1 is nonincreasing in n. For τ<sub>j</sub> ≥ τ<sub>k</sub> we have $`g_{n,j}/g_{n,k}\le1`$. For τ<sub>j</sub> < τ<sub>k</sub> the function $`x\mapsto\max(1,x/\tau_j)/\max(1,x/\tau_k)`$ is ≥ 1 and nondecreasing in x > 0. Hence $`\max(1,g_{n,j}/g_{n,k})`$ is nonincreasing in n, and $`W_{n,k}(A)=W^I_k(A)\max_{j\in A\cup\{k\}}\max(1,g_{n,j}/g_{n,k})`$. (3.5): Let τ = min<sub>A</sub> τ<sub>j</sub>, so that $`g_n(A)=\max(1,2^{-m_n}/\tau)`$. If $`\tau\ge2^{-m_{n+1}}`$ then $`g_{n+1}(A)=1`$. Otherwise $`g_{n+1}(A)=2^{-m_{n+1}}/\tau=2^{m_n-m_{n+1}}g_n(A)`$ and $`2^{-m_{n+1}}\le\chi_{n+1}`$. (3.6): If $`\tau\ge2^{-m_{n+1}}`$ then $`g_{n+1}(A)=1`$ and by (3.3) $`b_{n+1,i}/b_{k,i}\le\beta_*^{-1}2^{-m_{n+1}}2^{m_k}g_{k,i}`$; use $`g_{k,i}^s\le g_k(A)`$. Otherwise $`g_{n+1}(A)=2^{m_k-m_{n+1}}g_k(A)\le2^{s(m_k-m_{n+1})}g_k(A)`$ and the quotient is ≤ 1. ∎

Let v<sup>0</sup> ∈ ℝ<sup>Λ</sup>, $`B_0=\prod_j[v_j^0-\tau_j,v_j^0+\tau_j]`$, and let v be uniformly distributed in B<sub>0</sub>; ℙ, 𝔼 refer to this distribution. For each j divide $`[v_j^0-\tau_j,v_j^0+\tau_j]`$ into intervals of length 2b<sub>n,j</sub>. The products of these intervals are the *boxes of generation n*. By (3.3) the boxes of generation n+1 refine those of generation n; there is one box of generation 0. For almost every v let B<sub>n</sub>(v) be the box of generation n containing v, c<sub>n</sub>(v) its centre, and $`\xi^{(n)}=\xi^{(n)}(v)\in[-1,1]^\Lambda`$ the coordinates in it: $`v_j=c_{n,j}+b_{n,j}\xi^{(n)}_j`$. If k ≤ n then $`\xi^{(k)}=c+\beta\xi^{(n)}`$ with $`\beta_j=b_{n,j}/b_{k,j}`$ and with c, β as in Lemma 3. Let 𝔉<sub>n</sub> be the finite σ-algebra generated by the boxes of generation n; given 𝔉<sub>n</sub>, v is uniformly distributed in B<sub>n</sub>(v).

### 3.3 The theorem

For functions $`f(\theta)=\sum_lf_le^{\mathrm il\cdot\theta}`$ on 𝕋<sup>Λ</sup> let $`|f|_{k,\sigma}=\sum_l|f_l|^sW_k^I(l)e^{s\sigma|l|}`$.

**Theorem 3.** *There is an absolute constant m<sub>\*</sub> with the following property. Let Λ be finite, 0 < I<sub>j</sub> ≤ 1, m<sub>0</sub> ≥ m<sub>\*</sub>, τ<sub>j</sub> ∈ 2<sup>−ℕ</sup>, $`\tau_j\le2^{-m_0}`$ (j ∈ Λ), let v be uniformly distributed in B<sub>0</sub> and ξ = ξ<sup>(0)</sup>(v), i.e. $`v_j=v_j^0+\tau_j\xi_j`$. Let*

```math
H_0=\sum_{j\in\Lambda}\omega_j^{(0)}(\xi)I_jy_j+R_0(\theta,y,\xi)+Q_0(\theta,y,\xi),\qquad\omega_j^{(0)}=v_j+\zeta_j(\xi),
```

*be real, R<sub>0</sub> of degree ≤ 1 in y and without monomials ξ<sup>α</sup>, Q<sub>0</sub> with all monomials of degree ≥ 2 in y, and assume*

* *(H1) $`\displaystyle\sum_{\alpha\ne0}|\zeta_{j,\alpha}|^s\,W_{0,j}(\alpha)\max_{k\in\mathrm{supp}\,\alpha}\tau_k^{-s}\,e^{s|\alpha|}\le1`$ for all j, and $`\displaystyle\sum_{j}\sum_{\alpha\ni k}\alpha_k|\zeta_{j,\alpha}|\le\tfrac14\tau_k`$ for all k;*
* *(H2) $`[R_0]_{W_0,1}\le2^{-m_0/2}`$;*
* *(H3) $`\sup_k\langle Q_0\rangle_{W_0,k,1}\le2^{-0.4m_0}`$.*

*Then there is a Borel set G ⊂ B<sub>0</sub>, $`ℙ(G)\ge1-2^{-0.07m_0}`$, such that for every v ∈ G there are ω = ω(v) ∈ ℝ<sup>Λ</sup> and real analytic $`A,B:𝕋^\Lambda\toℝ^\Lambda`$, such that with $`𝐊(\theta)=(\theta+A(\theta),B(\theta))`$:*

*(a) for every θ ∈ 𝕋<sup>Λ</sup>, t ↦ 𝐊(θ+tω), t ∈ ℝ, is a solution of the Hamiltonian equations (2.6) of H<sub>0</sub> at the parameter value v;*

*(b) $`|A_k|_{k,1/2}\le2^{-0.2m_0}`$ and $`|B_k|_{k,1/2}\le2^{-0.2m_0}`$ for all k;*

*(c) $`|\omega_j-v_j-\zeta_j|\le3\cdot2^{-5m_0}`$ for all j;*

*(d) if l ∈ ℤ<sup>Λ</sup>∖{0} and n ≥ 0 are such that $`|l|\le2^{m_n}`$ and $`2^{-m_n}\le\min_{j\in\mathrm{supp}\,l}\tau_j`$, then $`ℙ\bigl(v\in G,\ |l\cdot\omega(v)|\le2^{-2m_n}\bigr)\le4\cdot2^{-m_n}`$.*

No structure of Λ enters, and all constants are independent of Λ, I and τ. Note that R<sub>0</sub> is measured in a global ℓ<sup>s</sup>-quasi-norm (a sum over all of Λ) with the weight $`\max_j I_j^{-s}\cdot\max_j(2^{-m_0}/\tau_j)`$, while Q<sub>0</sub>, which contains the twist, is measured only locally.

## 4. Proof of Theorem 3

### 4.1 The inductive construction

Put G<sub>−1</sub> = B<sub>0</sub>. For n = 0, 1, 2, … we construct, for every box B<sub>n</sub> of generation n contained in G<sub>n−1</sub>, a real Hamiltonian

```math
H_n=N_n+R_n+Q_n,\qquad N_n=\sum_j\omega_j^{(n)}I_jy_j ,
```

a series in θ, y and ξ<sup>(n)</sup>, where R<sub>n</sub> has degree ≤ 1 in y and contains no monomial depending on ξ<sup>(n)</sup> only, and Q<sub>n</sub> contains only monomials of degree ≥ 2 in y. The frequencies have the form

```math
\omega_j^{(n)}=v_j+\zeta_j+\sum_{k< n}\eta_j^{(k)},\qquad\eta_j^{(k)}=\sum_\alpha\eta_{j,\alpha}^{(k)}(\xi^{(k)})^\alpha,\qquad\eta^{(k)}_{j,\alpha}=I_j^{-1}(R_k)_{(0,𝐞_j,\alpha)},\qquad(4.1)
```

𝐞<sub>j</sub> the unit vector; functions of ξ<sup>(k)</sup> are regarded as functions of v, or of ξ<sup>(n)</sup> for n ≥ k by the substitution of Lemma 3. Put

```math
r_n=[R_n]_{W_n,\sigma_n},\qquad q_n=\sup_{k}\langle Q_n\rangle_{W_n,k,\sigma_n},\qquad G_n=\{v\in G_{n-1}:\ r_n\le2^{-0.4m_n},\ q_n\le2^{-0.4m_n}\}.
```

r<sub>n</sub>, q<sub>n</sub> are constant on the boxes of generation n, so G<sub>n</sub> is a union of such boxes. For n = 0 the Hamiltonian is given, σ<sub>0</sub> = 1, and G<sub>0</sub> = B<sub>0</sub> by (H2), (H3).

If v runs through a box $`B_n\subset G_{n-1}`$, then $`r_k\le2^{-0.4m_k}`$ for all k < n. This is all that is needed for the following lemma.

**Lemma 6.** *Let m<sub>0</sub> be large, n ≥ 0, $`B_n\subset G_{n-1}`$, $`B_{n+1}\subset B_n`$ boxes of generations n, n+1, c<sub>n+1</sub> the centre of B<sub>n+1</sub>.*

*(a) As series in ξ<sup>(n+1)</sup>, $`\bigl|\omega_j^{(n)}-\omega_j^{(n)}(c_{n+1})\bigr|_{W_{n+1},j,\sigma_n-\delta_n}\le\nu_n:=C2^n2^{-sm_{n+1}}`$ for all j.*

*(b) $`\sum_j|\partial_{v_k}(\omega_j^{(n)}(v)-v_j)|\le\frac12`$ for all k ∈ Λ, v ∈ B<sub>n</sub>.*

*(c) $`|\eta_j^{(k)}(v)|\le r_k^{1/s}\le2^{-4m_k}`$ for k < n, v ∈ B<sub>n</sub>.*

*Proof.* (a) Let $`\sigma=\sigma_n-\delta_n\in[\frac12,1]`$. The three parts of (4.1) are treated separately. First, $`v_j-c_{n+1,j}=b_{n+1,j}\xi_j^{(n+1)}`$ has the quasi-norm $`b_{n+1,j}^se^{s\sigma}\le C2^{-sm_{n+1}}`$ by (3.3). Secondly, by Lemma 3(b) with $`\beta_i=b_{n+1,i}/\tau_i\le\beta_*^{-1}2^{-m_{n+1}}\tau_i^{-1}`$, by $`W_{n+1,j}\le W_{0,j}`$ and $`|\alpha|e^{s\sigma|\alpha|}\le\frac4{\delta_n}e^{s|\alpha|}`$, the function $`\zeta_j-\zeta_j(c_{n+1})`$ has quasi-norm at most $`\frac4{\delta_n}\beta_*^{-s}2^{-sm_{n+1}}`$ times the first sum in (H1). Thirdly, let k < n. For α ≠ 0 let A = supp α∪{j}. Since $`W_{n+1,j}(\alpha)\le W_j^I(\alpha)g_{n+1}(A)`$, (3.6) gives

```math
W_{n+1,j}(\alpha)\max_{i\in\mathrm{supp}\,\alpha}(b_{n+1,i}/b_{k,i})^s\le\beta_*^{-s}2^{s(m_k-m_{n+1})}W_j^I(\alpha)g_k(A)=\beta_*^{-s}2^{s(m_k-m_{n+1})}I_j^sW_k\bigl((0,𝐞_j,\alpha)\bigr).
```

Here W<sub>k</sub>(·) is the weight of generation k. As $`I_j^s|\eta_{j,\alpha}^{(k)}|^s=|(R_k)_{(0,𝐞_j,\alpha)}|^s`$ and $`|\alpha|e^{s\sigma|\alpha|}\le\frac4{\delta_n}e^{s\sigma_k|\alpha|}`$, Lemma 3(b) shows that $`\eta_j^{(k)}-\eta_j^{(k)}(c_{n+1})`$ has quasi-norm at most $`\frac4{\delta_n}\beta_*^{-s}2^{-sm_{n+1}}2^{sm_k}r_k\le\frac{C}{\delta_n}2^{-sm_{n+1}}2^{-0.3m_k}`$. Sum over k < n.

(b) For v ∈ B<sub>n</sub>, $`\sum_j|\partial_{v_k}\zeta_j|\le\tau_k^{-1}\sum_j\sum_{\alpha\ni k}\alpha_k|\zeta_{j,\alpha}|\le\frac14`$ by (H1). For i < n we have, because $`\alpha_k^s\le e^{s\sigma_i|\alpha|}`$ (as $`xe^{-x/2}\le1`$) and $`W_i((0,𝐞_j,\alpha))\ge I_j^{-s}g_{i,k}`$ for α ∋ k,

```math
\sum_j\sum_{\alpha\ni k}\alpha_k|\eta_{j,\alpha}^{(i)}|\le\Bigl(\sum_j\sum_{\alpha\ni k}\alpha_k^sI_j^{-s}|(R_i)_{(0,𝐞_j,\alpha)}|^s\Bigr)^{1/s}\le\Bigl(\frac{r_i}{g_{i,k}}\Bigr)^{1/s},
```

hence, with 1/s = 10 and (3.3), $`\sum_j|\partial_{v_k}\eta_j^{(i)}|\le b_{i,k}^{-1}(r_i/g_{i,k})^{10}\le2^{m_i}g_{i,k}^{-9}r_i^{10}\le2^{-3m_i}`$. The sum over i is at most ¼.

(c) $`|\eta^{(k)}_j(v)|\le\sum_\alpha|\eta_{j,\alpha}^{(k)}|\le\bigl(\sum_\alpha I_j^{-s}|(R_k)_{(0,𝐞_j,\alpha)}|^s\bigr)^{1/s}\le r_k^{1/s}`$. ∎

### 4.2 One step

Let B<sub>n</sub> ⊂ G<sub>n</sub> and let $`B_{n+1}\subset B_n`$ be a box of generation n+1. We express H<sub>n</sub> in the variables ξ = ξ<sup>(n+1)</sup> of B<sub>n+1</sub> and denote the result by $`H_n^c=N_n+R_n^c+Q_n^c`$. Put W = W<sub>n+1</sub>. By Lemma 3(a) and (3.4)

```math
[R_n^c]_{W,\sigma_n}\le r_n,\qquad\langle Q_n^c\rangle_{W,k,\sigma_n}\le q_n,\qquad r_n,q_n\le2^{-0.4m_n}.\qquad(4.2)
```

*Decision.* Let $`ℬ=ℬ(B_{n+1})`$ be the set of all l ∈ ℤ<sup>Λ</sup>∖{0} with $`|l|>K_{n+1}`$ or $`|l\cdot\omega^{(n)}(c_{n+1})|<\chi_{n+1}`$. Decompose $`R_n^c=Z+X+Y`$, where Z consists of the monomials with l = 0, X of those with l ∈ ℬ, and Y of the others. Z, X, Y are real because ℬ = −ℬ. The terms X are postponed.

*Transformation.* By Lemma 6(a) and (3.2)

```math
2K_{n+1}\nu_n=2C2^n2^{(0.0005-0.1)m_{n+1}}\le2^{-0.099m_{n+1}}=\chi_{n+1}^s.\qquad(4.3)
```

Hence Lemma 4 applies with ν = ν<sub>n</sub>, σ = σ<sub>n</sub>−δ<sub>n</sub> to all monomials e<sub>λ</sub> of Y, and the real series $`F=F_n=\sum_\lambda Y_\lambda e_\lambda/(\mathrm il\cdot\omega^{(n)}(\xi))`$ satisfies

```math
\sum_j\omega_j^{(n)}\partial_{\theta_j}F=Y,\qquad[F]_{W,\sigma_n-\delta_n}\le2\chi_{n+1}^{-s}r_n\le2^{-0.27m_n},\qquad(4.4)
```

since $`\chi_{n+1}^{-s}=2^{0.099m_{n+1}}\le2^{0.12375m_n+0.1}`$. By (3.4), (2.5) and (3.2) $`\sup_k\langle F\rangle_{W,k,\sigma_n-\delta_n}\le[F]_{W,\sigma_n-\delta_n}\le c_1\delta_n^2`$, so Lemma 2 applies with $`\sigma=\sigma_n-2\delta_n`$, δ = δ<sub>n</sub>. Let φ = φ<sub>F</sub><sup>1</sup>. Since $`\{N_n,F\}=-\sum_j\omega_j^{(n)}\partial_{\theta_j}F=-Y`$,

```math
N_n\circ\varphi=N_n-\int_0^1Y\circ\varphi_F^t\,dt,
```
```math
H_n^c\circ\varphi=N_n+Z+X+Q_n^c+E,\qquad E=\bigl[(R_n^c+Q_n^c)\circ\varphi-(R_n^c+Q_n^c)\bigr]-\int_0^1\bigl(Y\circ\varphi_F^t-Y\bigr)dt .
```

By (2.11), (4.2), (4.4), (2.5) and (3.2)

```math
[E]_{W,\sigma_n-2\delta_n}\le C\delta_n^{-3}\,\chi_{n+1}^{-s}r_n\,(2r_n+q_n)\le2^{-0.27m_n}r_n .\qquad(4.5)
```

*Rescaling.* For 0 < ρ ≤ 1 let $`(S_\rho f)(\theta,y,\xi)=\rho^{-1}f(\theta,\rho y,\xi)`$. A monomial of degree q in y is multiplied by ρ<sup>q−1</sup>. If (θ(t),ρy(t)) solves the equations (2.6) of a Hamiltonian H, then (θ(t),y(t)) solves those of S<sub>ρ</sub> H, and conversely. We define H<sub>n+1</sub> as $`S_{\rho_n}(H_n^c\circ\varphi)`$ without the monomials which depend on ξ only (they do not influence the equations of motion). The part $`Z=\sum_j\eta_j^{(n)}I_jy_j`$ is added to N<sub>n</sub>; this gives (4.1) for n+1. Let E = E′+E″, E′ of degree ≤ 1 and E″ of degree ≥ 2 in y. Then $`R_{n+1}=S_{\rho_n}(X+E')`$ (without the monomials in ξ only) and $`Q_{n+1}=S_{\rho_n}(Q_n^c+E'')`$, and as $`\sigma_{n+1}\le\sigma_n-2\delta_n`$

```math
r_{n+1}\le\rho_n^{-s}\bigl([X]_{W_{n+1},\sigma_{n+1}}+2^{-0.27m_n}r_n\bigr),\qquad q_{n+1}\le\rho_n^s\bigl(q_n+2^{-0.27m_n}r_n\bigr).\qquad(4.6)
```

Since $`\rho_n^s=2^{-(m_{n+1}-m_n)/2}`$ and $`m_{n+1}-m_n\ge m_0/4`$, the second inequality gives

```math
q_{n+1}\le2\cdot2^{-0.4m_n}2^{-0.5(m_{n+1}-m_n)}=2\cdot2^{-0.1(m_{n+1}-m_n)}2^{-0.4m_{n+1}}\le2^{-0.4m_{n+1}} .\qquad(4.7)
```

### 4.3 The postponed terms

Write X = X<sub>1</sub>+X<sub>2</sub>, X<sub>2</sub> the part with $`|l|>K_{n+1}`$. Clearly $`[X_2]_{W_{n+1},\sigma_{n+1}}\le e^{-s\delta_nK_{n+1}}[R_n^c]_{W_{n+1},\sigma_n}\le2^{-0.27m_n}r_n`$ (by (3.2) $`s\delta_nK_{n+1}\ge m_n`$). To X<sub>1</sub> belong the l ≠ 0 with $`|l|\le K_{n+1}`$ and $`|l\cdot\omega^{(n)}(c_{n+1})|<\chi_{n+1}`$. For such l and all v ∈ B<sub>n+1</sub> Lemma 6(a), (2.1) and (4.3) give

```math
|l\cdot\omega^{(n)}(v)-l\cdot\omega^{(n)}(c_{n+1})|\le K_{n+1}\nu_n^{1/s}\le(K_{n+1}\nu_n)^{1/s}\le\chi_{n+1},\qquad\text{so }|l\cdot\omega^{(n)}(v)|<2\chi_{n+1}.
```

Therefore, on a box B<sub>n</sub> ⊂ G<sub>n</sub>, Lemma 5 (with Lemma 6(b)) and (3.3) show, k ∈ supp l being an index with $`|l_k|=\max|l_j|`$,

```math
ℙ\bigl(l\inℬ(B_{n+1}(v))\mid𝔉_n\bigr)\leℙ\bigl(|l\cdot\omega^{(n)}(v)|<2\chi_{n+1}\mid𝔉_n\bigr)\le\frac{4\chi_{n+1}}{b_{n,k}}\le4\cdot2^{m_n}\chi_{n+1}g_{n,k}\qquad(0<|l|\le K_{n+1}).\qquad(4.8)
```

The coefficients of R<sub>n</sub> (as a series in ξ<sup>(n)</sup>) are 𝔉<sub>n</sub>-measurable, and by Lemma 3(a), applied to the monomials with l ∈ ℬ, $`0<|l|\le K_{n+1}`$,

```math
[X_1]_{W_{n+1},\sigma_n}\le\sum_{\lambda:\,0<|l|\le K_{n+1}}𝟏_{\{l\inℬ(B_{n+1}(v))\}}\,|(R_n)_\lambda|^s\,W_{n+1}(\lambda)\,e^{s\sigma_n|\lambda|}.
```

We take the conditional expectation. For each λ, by (4.8) with $`g_{n,k}\le g_n(\mathrm{supp}\,\lambda)`$, and by (3.5),

```math
W_{n+1}(\lambda)\,ℙ(l\inℬ\mid𝔉_n)\le\max_{j\in\mathrm{supp}\,\lambda}I_j^{-s}\ g_{n+1}(\mathrm{supp}\,\lambda)\min\{1,4\cdot2^{m_n}\chi_{n+1}g_n(\mathrm{supp}\,\lambda)\}\le4\cdot2^{m_n}\chi_{n+1}W_n(\lambda).
```

Hence on G<sub>n</sub>

```math
𝔼\bigl([X_1]_{W_{n+1},\sigma_n}\mid𝔉_n\bigr)\le4\cdot2^{m_n}\chi_{n+1}\,r_n\le4\cdot2^{-0.2375m_n}r_n ,\qquad(4.9)
```

because $`0.99\,m_{n+1}\ge1.2375\,m_n`$. *This is the main point of the proof: the sum over all l is taken in the quasi-norm, and each single l needs only the trivial estimate (4.8) of one probability.*

### 4.4 The measure of the good set

By (4.6), (4.9) and $`\rho_n^{-s}=2^{(m_{n+1}-m_n)/2}\le2^{0.125m_n+0.5}`$, on G<sub>n</sub>

```math
𝔼(r_{n+1}\mid𝔉_n)\le2^{0.125m_n+0.5}\bigl(4\cdot2^{-0.2375m_n}+2\cdot2^{-0.27m_n}\bigr)r_n\le2^{-0.11m_n}r_n .
```

Multiplying with $`𝟏_{G_n}\le𝟏_{G_{n-1}}`$ and taking expectations, $`𝔼(r_{n+1}𝟏_{G_n})\le2^{-0.11m_n}𝔼(r_n𝟏_{G_{n-1}})`$ for all n ≥ 0. With (3.1) and (H2)

```math
𝔼(r_n𝟏_{G_{n-1}})\le2^{-0.11\sum_{k< n}m_k}r_0\le2^{-0.44(m_n-m_0)+0.44n}2^{-0.5m_0}\le2^{-0.43(m_n-m_0)-0.5m_0}=2^{-0.43m_n-0.07m_0}
```

(for m<sub>0</sub> ≥ 176, as $`m_n-m_0\ge nm_0/4`$). By (4.7) $`G_{n-1}\setminus G_n=\{v\in G_{n-1}:r_n>2^{-0.4m_n}\}`$ for n ≥ 1, so by Markov's inequality $`ℙ(G_{n-1}\setminus G_n)\le2^{-0.03m_n-0.07m_0}`$. Let G be the intersection of all G<sub>n</sub>, without the points on the boundaries of boxes. Then $`ℙ(B_0\setminus G)\le2^{-0.07m_0}\sum_{n\ge1}2^{-0.03m_n}\le2^{-0.07m_0}`$.

### 4.5 The torus

Let v ∈ G. We insert the values $`\xi^{(n)}(v)\in[-1,1]^\Lambda`$ of the parameters everywhere. For functions $`f(\theta,y)=\sum_{l,m}f_{l,m}e^{\mathrm il\cdot\theta}y^m`$ let $`|f|_{k,\sigma}=\sum_{l,m}|f_{l,m}|^sW^I_k(\mathrm{supp}\,l\cup\mathrm{supp}\,m)e^{s\sigma(|l|+|m|)}`$. If f arises from a series f̃ in (θ,y,ξ) by inserting a point ξ ∈ [−1,1]<sup>Λ</sup>, then $`|f|_{k,\sigma}\le|\tilde f|_{W_n,k,\sigma}`$ for every n, by (3.4). Lemma 1 applies to such functions and the weight W<sup>I</sup> (there are just no parameters).

*Convergence.* Let $`\Phi_n=\varphi_{F_n}^1:(\theta,y)\mapsto(\theta+a^{(n)},y+b^{(n)})`$. By (2.9), (4.4) and (3.2)

```math
|a_k^{(n)}|_{k,\sigma_{n+1}},\ |b_k^{(n)}|_{k,\sigma_{n+1}}\le C\delta_n^{-1}2^{-0.27m_n}\le f_n:=2^{-0.25m_n}.
```

Let $`𝒮_n(\theta,y)=(\theta,\rho_ny)`$, Ψ<sub>0</sub> = id, $`\Psi_{n+1}=\Psi_n\circ\Phi_n\circ𝒮_n`$. With $`D'_\sigma=\{|\mathrm{Im}\,\theta_j|\le\sigma,|y_j|\le e^\sigma\}`$ we have $`\Phi_n𝒮_n(D'_{\sigma_{n+1}})\subset\Phi_n(D'_{\sigma_{n+1}})\subset D'_{\sigma_n}`$ by Lemma 2; so Ψ<sub>n</sub> is defined on D′<sub>σ<sub>n</sub></sub>. By Section 4.2 Ψ<sub>n</sub> maps solutions of the equations of H<sub>n</sub> to solutions of the equations of H<sub>0</sub>. Write $`\Psi_n(\theta,y)=(\theta+A^{(n)},P_ny+B^{(n)})`$, $`P_n=\prod_{i<n}\rho_i`$. Then

```math
A^{(n+1)}=(a^{(n)}+A^{(n)}\circ\Phi_n)\circ𝒮_n,\qquad B^{(n+1)}=(P_nb^{(n)}+B^{(n)}\circ\Phi_n)\circ𝒮_n.
```

Composition with 𝒮<sub>n</sub> does not increase |·|<sub>k,σ</sub>, and $`|g\circ\Phi_n|_{k,\sigma_{n+1}}\le|g|_{k,\sigma_n}`$ by (2.7) ($`c_sf_n\le s\delta_n/4`$). By induction

```math
|A_k^{(n)}|_{k,\sigma_n},\ |B_k^{(n)}|_{k,\sigma_n}\le\sum_{i< n}f_i\le2^{-0.2m_0}.\qquad(4.10)
```

Let $`𝐊_n(\theta)=\Psi_n(\theta,0)`$. As $`𝒮_n(\theta,0)=(\theta,0)`$, the recursion at y = 0 gives $`A^{(n+1)}(\theta,0)-A^{(n)}(\theta,0)=a^{(n)}(\theta,0)+(A^{(n)}\circ\Phi_n-A^{(n)})(\theta,0)`$, and similarly for B; by (2.8), (2.2) and (4.10) the $`|\cdot|_{k,\sigma_{n+1}}`$-quasi-norms of these differences are $`\le f_n+C\delta_n^{-2}f_n`$, which is summable. Hence $`𝐊_n\to𝐊=(\theta+A,B)`$ uniformly on $`\{|\mathrm{Im}\,\theta_j|\le\frac12\}`$, and (b) holds.

*Dynamics.* By Lemma 6(c) ω<sup>(n)</sup>(v) converges to some ω, and

```math
|\omega_j-\omega_j^{(n)}(v)|\le\sum_{k\ge n}r_k^{10}\le2\cdot2^{-4m_n}\quad(n\ge0).\qquad(4.11)
```

Moreover $`|\omega_j-v_j-\zeta_j|\le r_0^{10}+\sum_{k\ge1}2^{-4m_k}\le2^{-5m_0}+2\cdot2^{-4m_1}\le3\cdot2^{-5m_0}`$, which is (c). For real θ and |y|<sub>∞</sub> ≤ 1 we have for the functions at the parameter v, using $`|\lambda|^s\le e^{s\sigma_n|\lambda|}`$, (2.1) and (2.5),

```math
|I_j^{-1}\partial_{y_j}R_n|,\ |I_j^{-1}\partial_{\theta_j}R_n|\le\langle R_n\rangle_{W_n,j,\sigma_n}^{1/s}\le r_n^{10},\qquad|I_j^{-1}\partial_{y_j}Q_n|\le q_n^{10}|y|_\infty,\quad|I_j^{-1}\partial_{\theta_j}Q_n|\le q_n^{10}|y|_\infty^2 .
```

Let θ<sup>0</sup> ∈ 𝕋<sup>Λ</sup>, T > 0, and let $`(\theta_n(t),y_n(t))`$ be the solution of the equations of H<sub>n</sub> with initial value (θ<sup>0</sup>,0). As long as |y<sub>n</sub>|<sub>∞</sub> ≤ 1 we have $`|\dot y_n|_\infty\le r_n^{10}+|y_n|_\infty^2`$ and $`|\dot\theta_n-\omega^{(n)}|_\infty\le r_n^{10}+|y_n|_\infty`$. If n is so large that $`4T^2r_n^{10}<1`$ and $`2Tr_n^{10}<1`$, it follows that $`|y_n(t)|_\infty\le2Tr_n^{10}`$ for |t| ≤ T (as long as this holds, $`|y_n(t)|_\infty\le T(r_n^{10}+4T^2r_n^{20})<2Tr_n^{10}`$). So y<sub>n</sub>(t) → 0 and $`\theta_n(t)-\theta^0-t\omega^{(n)}\to0`$ uniformly on [−T,T]. By (4.10) and (2.1) the maps Ψ<sub>n</sub> are Lipschitz on real θ, |y|<sub>∞</sub> ≤ 1 with a constant independent of n; hence $`\Psi_n(\theta_n(t),y_n(t))-𝐊_n(\theta^0+t\omega^{(n)})\to0`$ and $`\Psi_n(\theta_n(t),y_n(t))\to𝐊(\theta^0+t\omega)`$, uniformly on [−T,T]. The left hand sides are solutions of the equations of H<sub>0</sub>; so is the limit. This proves (a).

*Divisors of the final frequencies.* Let l and n be as in (d). If v ∈ G and $`|l\cdot\omega(v)|\le2^{-2m_n}`$ then by (4.11) $`|l\cdot\omega^{(n)}(v)|\le2^{-2m_n}+2|l|2^{-4m_n}\le2\cdot2^{-2m_n}`$. Since G ⊂ G<sub>n</sub>, Lemma 5 on the boxes B<sub>n</sub> ⊂ G<sub>n</sub>, (3.3) and g<sub>n,k</sub> = 1 for k ∈ supp l show that the probability of this event is at most $`4\cdot2^{-2m_n}\cdot2^{m_n}`$. This is (d), and Theorem 3 is proved. ∎

## 5. The lattice in a finite volume

### 5.1 Coordinates

Let $`d,r,R,D,C_0,\vartheta`$ be as in Theorem 1, $`\kappa:=1-\vartheta\in(0,\frac12]`$, and let P ∈ 𝒫, I with (1.2) and 0 < ε ≤ 1 be given. In Sections 5 and 6 C denotes constants which depend only on $`d,r,R,D,C_0,\vartheta`$. "ε small" means ε ≤ ε<sub>0</sub> with ε<sub>0</sub> > 0 depending only on these numbers. Put

```math
\varepsilon_j=\varepsilon I_j^r\le\varepsilon,\qquad\text{so that}\qquad\sum_{j\in J}\varepsilon_j^{\vartheta}\le C_0\varepsilon^\vartheta,\qquad \frac{I_j}{I_k}\le C_0^{|j-k|},\quad\frac{\varepsilon_j}{\varepsilon_k}\le C_0^{r|j-k|}\quad(j,k\in J).\qquad(5.1)
```

Let $`\Lambda=\Lambda_N=\{j\in J:|j|\le N\}`$, $`P^{(N)}=\sum_{x:B(x,R)\subset\Lambda}P_x`$, $`H^{(N)}=\sum_{j\in\Lambda}v_j|z_j|^2+\varepsilon P^{(N)}`$ on ℂ<sup>Λ</sup>. Let ϱ = e<sup>−3</sup> and

```math
z_j=\bigl(I_j(1+\varrho y_j)\bigr)^{1/2}e^{-\mathrm i\theta_j}\qquad(j\in\Lambda).\qquad(5.2)
```

With $`J_j=|z_j|^2`$ the equations $`\mathrm i\dot z_j=\partial H/\partial\bar z_j`$ become $`\dot\theta_j=\partial H/\partial J_j`$, $`\dot J_j=-\partial H/\partial\theta_j`$. Hence, as long as |y<sub>j</sub>| < e<sup>3</sup>, they are the equations (2.6) of

```math
H_*:=\varrho^{-1}\Bigl(H^{(N)}-\sum_jv_jI_j\Bigr)=N+P_*,\qquad N=\sum_{j\in\Lambda}v_jI_jy_j,\qquad P_*=\frac\varepsilon\varrho P^{(N)}.
```

### 5.2 Functions of finite range

For L ∈ ℕ let ℱ<sub>L</sub> be the set of all series F in (θ,y,ξ) (with index set Λ) such that |l| ≤ L and diam supp λ ≤ L for all λ = (l,m,α) with F<sub>λ</sub> ≠ 0. For γ ≥ 0, 0 ≤ σ ≤ 2 let

```math
|||F|||_{\gamma,\sigma}=\sup_{k\in\Lambda}\varepsilon_k^{-\gamma s}I_k^{-s}\sum_{\lambda\ni k}|F_\lambda|^se^{s\sigma|\lambda|}.
```

It is nondecreasing in γ and σ.

**Lemma 7.** *(a) $`P_*\inℱ_{L_1}`$ with $`L_1=\max(2R,D)`$, and $`|||P_*|||_{1,2}\le C`$.*

*(b) If F ∈ ℱ<sub>L</sub>, G ∈ ℱ<sub>L′</sub>, 0 < δ ≤ 1, then $`\{F,G\}\inℱ_{L+L'}`$ and $`|||\{F,G\}|||_{\gamma+\gamma',\sigma-\delta}\le C'\delta^{-2}|||F|||_{\gamma,\sigma}|||G|||_{\gamma',\sigma}`$, where C′ depends on $`d,r,C_0,L,L',\gamma,\gamma'`$ only.*

*Proof.* (a) Let k ∈ Λ. Only the P<sub>x</sub> with |x−k| ≤ R contribute to the sum over λ ∋ k. A monomial z<sup>a</sup> z̄<sup>b</sup> of P<sub>x</sub> becomes, with q = a+b, $`2r+2\le|q|\le D`$, the function $`\prod_jI_j^{q_j/2}\cdot e^{-\mathrm i(a-b)\cdot\theta}\prod_j(1+\varrho y_j)^{q_j/2}`$. By (5.1) and I<sub>k</sub> ≤ 1 the first factor is $`\le CI_k^{|q|/2}\le CI_k^{r+1}`$. Moreover $`(1+\varrho y_j)^{q_j/2}=\sum_m\binom{q_j/2}m\varrho^my_j^m`$ with bounded binomial coefficients, and $`\sum_m(\varrho e^2)^{sm}=\sum_me^{-sm}<\infty`$. Since the number of monomials of P<sub>x</sub> and of the x is bounded, the sum over λ ∋ k is at most $`C(\varepsilon I_k^{r+1})^s=C\varepsilon_k^sI_k^s`$.

(b) We have $`\{F,G\}=\sum_kI_k^{-1}\sum_{\lambda\ni k,\,\mu\ni k}\mathrm i(l_km_k'-m_kl_k')F_\lambda G_\mu\,y_k^{-1}e_{\lambda+\mu}`$, λ = (l,m,α), μ = (l′,m′,α′) (only terms with $`m_k+m'_k\ge1`$ occur). The support of such a monomial is contained in supp λ∪supp μ, and both sets contain k. Hence its diameter is ≤ L+L′, and if it contains i then |i−k| ≤ L+L′. As $`|l_km_k'-m_kl'_k|\le|\lambda||\mu|`$, (2.2) gives

```math
I_i^{-s}\sum_{\nu\ni i}|\{F,G\}_\nu|^se^{s(\sigma-\delta)|\nu|}\le\sum_{k:|k-i|\le L+L'}I_i^{-s}I_k^{-s}\Bigl(\frac4\delta\Bigr)^2\sum_{\lambda\ni k}|F_\lambda|^se^{s\sigma|\lambda|}\sum_{\mu\ni k}|G_\mu|^se^{s\sigma|\mu|},
```

and the right hand side is at most $`\sum_k(4/\delta)^2(I_k/I_i)^s\varepsilon_k^{(\gamma+\gamma')s}|||F|||_{\gamma,\sigma}|||G|||_{\gamma',\sigma}`$. Use (5.1). ∎

### 5.3 Boxes and the first exclusion of parameters

Let K = ⌈40/κ⌉ and L = KL<sub>1</sub>. Let β<sub>1</sub> ∈ (0,1) be such that Lβ<sub>1</sub> ≤ 1 and $`L\beta_1^se^{2s}\le\frac12`$. These numbers depend only on the data of Theorem 1. For j ∈ J let τ<sub>j</sub> ∈ 2<sup>−ℕ</sup> be the number with

```math
\tfrac12\beta_1\varepsilon_j^\vartheta<\tau_j\le\beta_1\varepsilon_j^\vartheta\qquad(5.3)
```

(ε small, so that τ<sub>j</sub> ≤ ½). For j ∈ Λ divide [0,1] into intervals of length 2τ<sub>j</sub>. The products of these intervals are boxes $`B_0\subset[0,1]^\Lambda`$; if v<sup>0</sup> is the centre of B<sub>0</sub> we write $`v_j=v_j^0+\tau_j\xi_j`$, ξ ∈ [−1,1]<sup>Λ</sup>, for v ∈ B<sub>0</sub>. Let 𝒢<sub>N</sub><sup>1</sup> be the union of all boxes B<sub>0</sub> such that

```math
|l\cdot v^0|\ge\max_{j\in\mathrm{supp}\,l}\varepsilon_j^\vartheta\qquad\text{for all }l\inℤ^\Lambda\setminus\{0\}\text{ with }|l|\le L,\ \mathrm{diam}\,\mathrm{supp}\,l\le L.\qquad(5.4)
```

*We have $`ℙ([0,1]^\Lambda\setminus𝒢_N^1)\le C\varepsilon^\vartheta`$.* Indeed, let (5.4) fail for the box of v and for l, and let $`e_l=\max_{j\in\mathrm{supp}\,l}\varepsilon_j^\vartheta`$. Then $`|l\cdot v|\le e_l+|l|\max_{j\in\mathrm{supp}\,l}\tau_j\le2e_l`$. For given l this has probability at most 4e<sub>l</sub> (fix all v<sub>j</sub> but one v<sub>k</sub> with l<sub>k</sub> ≠ 0). The number of l for which the maximum e<sub>l</sub> is attained at a given j is at most C. So the probability is at most $`C\sum_j\varepsilon_j^\vartheta`$.

**Lemma 8.** *Let B<sub>0</sub> ⊂ 𝒢<sup>1</sup><sub>N</sub> and let Y ∈ ℱ<sub>L</sub> contain only monomials with l ≠ 0. Let γ ≥ ϑ, σ ≤ 2, $`|||Y|||_{\gamma,\sigma}<\infty`$. Then $`F=\sum_\lambda Y_\lambda e_\lambda/(\mathrm il\cdot v)`$, v = v<sup>0</sup>+τξ, belongs to ℱ<sub>L</sub>, $`\sum_jv_j\partial_{\theta_j}F=Y`$ and $`|||F|||_{\gamma-\vartheta,\sigma}\le C|||Y|||_{\gamma,\sigma}`$.*

*Proof.* $`l\cdot v=l\cdot v^0(1+X)`$, $`X=\sum_jl_j\tau_j\xi_j/(l\cdot v^0)`$. By (5.3), (5.4) $`\tau_j\le\beta_1|l\cdot v^0|`$ for j ∈ supp l, so the sum of the s-th powers of the coefficients of X, weighted with e<sup>sσ</sup>, is at most $`\sum_j|l_j|^s\beta_1^se^{2s}\le\frac12`$. Expanding 1/(1+X) we see that e<sub>λ</sub>/(l·v) is a series of monomials with the same l and the same support as λ, whose coefficients have weighted ℓ<sup>s</sup>-sum at most $`2|l\cdot v^0|^{-s}e^{s\sigma|\lambda|}`$. If k ∈ supp λ and j ∈ supp l, then |j−k| ≤ L and $`|l\cdot v^0|^{-s}\le\varepsilon_j^{-\vartheta s}\le C\varepsilon_k^{-\vartheta s}`$. ∎

### 5.4 The normal form of finite order

Let ad<sub>F</sub> G = {G,F}. By Taylor's formula in t, wherever the flow is defined for 0 ≤ t ≤ 1,

```math
G\circ\varphi_F^1=\sum_{n=0}^{K}\frac1{n!}\mathrm{ad}_F^nG+\int_0^1\frac{(1-t)^K}{K!}\,(\mathrm{ad}_F^{K+1}G)\circ\varphi_F^t\,dt.\qquad(5.5)
```

**Lemma 9.** *Let B<sub>0</sub> ⊂ 𝒢<sub>N</sub><sup>1</sup>. There are L′ (depending only on K, L<sub>1</sub>) and real $`F,Z,T',T''\inℱ_{L'}`$, series in θ, y and ξ, such that Z contains only monomials with l = 0,*

```math
|||F|||_{\kappa,3/2}\le C,\quad|||Z|||_{1,3/2}\le C,\quad|||T'|||_{1+K\kappa,3/2}\le C,\quad|||T''|||_{1+K\kappa,3/2}\le C,
```

*and, wherever φ<sub>F</sub><sup>t</sup>, 0 ≤ t ≤ 1, is defined,*

```math
H_*\circ\varphi_F^1=N+Z+T'+\int_0^1\frac{(1-t)^K}{K!}\,T''\circ\varphi_F^t\,dt.
```

*Proof.* We define $`Y^{(p)},Z^{(p)},F^{(p)}`$ for p = 1, …, K recursively by

```math
Y^{(p)}=\sum_{n\ge2}\frac1{n!}\sum_{p_1+\dots+p_n=p}\mathrm{ad}_{F^{(p_1)}}\cdots\mathrm{ad}_{F^{(p_n)}}N+\sum_{n\ge0}\frac1{n!}\sum_{p_1+\dots+p_n=p-1}\mathrm{ad}_{F^{(p_1)}}\cdots\mathrm{ad}_{F^{(p_n)}}P_*,\qquad(5.6)
```

p<sub>i</sub> ≥ 1 (these are finite sums in which only F<sup>(p′)</sup> with p′ < p occur; Y<sup>(1)</sup> = P<sub>\*</sub>); Z<sup>(p)</sup> is the part of Y<sup>(p)</sup> with l = 0, and F<sup>(p)</sup> is the solution of $`\sum_jv_j\partial_{\theta_j}F^{(p)}=Y^{(p)}-Z^{(p)}`$ given by Lemma 8. Then

```math
\mathrm{ad}_{F^{(p)}}N=\{N,F^{(p)}\}=-\sum_jv_j\partial_{\theta_j}F^{(p)}=Z^{(p)}-Y^{(p)}.\qquad(5.7)
```

*Claim:* $`Y^{(p)},Z^{(p)},F^{(p)}\inℱ_{pL_1}`$, $`|||Y^{(p)}|||_{1+(p-1)\kappa,\sigma}\le C`$, $`|||F^{(p)}|||_{p\kappa,\sigma}\le C`$ for some $`\sigma=\sigma^{(p)}\in[\frac74,2]`$. For p = 1 this is Lemma 7(a) and Lemma 8 (1−ϑ = κ). Let p ≥ 2 and let the claim be true for smaller indices. In the first sum of (5.6) the innermost term is $`\mathrm{ad}_{F^{(p_n)}}N=Z^{(p_n)}-Y^{(p_n)}`$, with exponent $`\gamma=1+(p_n-1)\kappa`$ and range p<sub>n</sub> L<sub>1</sub>. By Lemma 7(b) every further operator $`\mathrm{ad}_{F^{(p_i)}}`$ increases γ by p<sub>i</sub> κ and the range by p<sub>i</sub> L<sub>1</sub>. So the terms of the first sum have γ = 1+(p−1)κ and range pL<sub>1</sub>. In the second sum we start with P<sub>\*</sub>, γ = 1 and range L<sub>1</sub>, and obtain γ = 1+(p−1)κ and range pL<sub>1</sub> again. The number of brackets is bounded in terms of K, so the losses in σ can be fixed in advance such that all $`\sigma^{(p)}\ge\frac74`$. Lemma 8 gives F<sup>(p)</sup> with $`\gamma=1+(p-1)\kappa-\vartheta=p\kappa`$. This proves the claim.

Let $`F=\sum_{p\le K}F^{(p)}`$, $`Z=\sum_{p\le K}Z^{(p)}`$; the bounds for F and Z follow, as $`|||\cdot|||_{\gamma,\sigma}`$ is monotone in γ. Apply (5.5) to $`G=N+P_*=H_*`$ and put $`T''=\mathrm{ad}_F^{K+1}(N+P_*)`$. In the finite sum of (5.5) insert $`F=\sum F^{(p)}`$ and call p<sub>1</sub>+…+p<sub>n</sub>, respectively $`p_1+\dots+p_n+1`$, the order of $`\frac1{n!}\mathrm{ad}_{F^{(p_1)}}\cdots\mathrm{ad}_{F^{(p_n)}}N`$, respectively of the same expression with P<sub>\*</sub>. The term of order 0 is N. For 1 ≤ p ≤ K all terms of order p occur (they have n ≤ p ≤ K), and their sum is $`Y^{(p)}+\mathrm{ad}_{F^{(p)}}N=Z^{(p)}`$. Let T′ be the sum of the remaining terms, which have orders p > K; there are finitely many, and the computation above shows that a term of order p has $`\gamma=1+(p-1)\kappa\ge1+K\kappa`$. In T″ all orders are ≥ K+1. This gives the bounds for T′, T″ with σ = 3/2. Everything is real, since N and P<sub>\*</sub> are real and the solution in Lemma 8 is real for real Y. ∎

### 5.5 Application of Theorem 3

Let

```math
m_0=\Bigl\lfloor\tfrac15\log_2\tfrac1\varepsilon\Bigr\rfloor,\qquad\text{so that }\ \varepsilon^{1/5}\le2^{-m_0}\le2\varepsilon^{1/5},
```

and let ε be small enough that m<sub>0</sub> ≥ m<sub>\*</sub> (Theorem 3). As ϑ ≥ ½, $`\tau_j\le\varepsilon^{1/2}\le2^{-m_0}`$. Let W<sub>0</sub> be the weight of Section 3.2 for these τ<sub>j</sub> and m<sub>0</sub>; so $`g_{0,j}=2^{-m_0}/\tau_j`$. If U ∈ ℱ<sub>L′</sub>, U<sub>λ</sub> ≠ 0 and λ ∋ k, then $`W_{0,k}(\lambda)=\max_j(I_k/I_j)^s\max_j(\tau_k/\tau_j)\le C`$ (maxima over supp λ) by (5.1), (5.3). Hence for U ∈ ℱ<sub>L′</sub>, γ ≥ 0,

```math
\langle U\rangle_{W_0,k,\sigma}\le C\varepsilon_k^{\gamma s}|||U|||_{\gamma,\sigma},\qquad[U]_{W_0,\sigma}\le\sum_kW_0(\{k\})I_k^s\langle U\rangle_{W_0,k,\sigma}\le C\,|||U|||_{\gamma,\sigma}\sum_{k}\varepsilon_k^{\gamma s-1},\qquad(5.8)
```

because of (2.5) and $`W_0(\{k\})I_k^s=2^{-m_0}/\tau_k\le C\varepsilon_k^{-\vartheta}\le C\varepsilon_k^{-1}`$.

Let B<sub>0</sub> ⊂ 𝒢<sup>1</sup><sub>N</sub> and let F, Z, T′, T″ be as in Lemma 9. By (5.8) $`\sup_k\langle F\rangle_{W_0,k,3/2}\le C\varepsilon^{\kappa s}\le c_1/4`$ for small ε. So Lemma 2 applies with W = W<sub>0</sub>, σ = 1, δ = ½: φ<sub>F</sub><sup>t</sup> maps D<sub>1</sub> into D<sub>3/2</sub> for |t| ≤ 1, and $`\varphi_F^1=(\theta+a,y+b,\xi)`$ with

```math
|a_k|_{W_0,k,1},\ |b_k|_{W_0,k,1}\le C\varepsilon^{\kappa s}.\qquad(5.9)
```

Let $`T=T'+\int_0^1\frac{(1-t)^K}{K!}T''\circ\varphi_F^tdt`$. By (2.10), the remark on averages in Section 2.3, (5.8) and $`(1+K\kappa)s-1\ge0.1+4-1>3`$

```math
[T]_{W_0,1}\le[T']_{W_0,3/2}+[T'']_{W_0,3/2}\le C\sum_k\varepsilon_k^{3}\le C\varepsilon^2\sum_k\varepsilon_k^{\vartheta}\le C\varepsilon^2 .\qquad(5.10)
```

Let H<sub>0</sub> be H<sub>\*</sub> ∘ φ<sub>F</sub><sup>1</sup> without the monomials in ξ only. Then $`H_0=\sum_j(v_j+\zeta_j)I_jy_j+R_0+Q_0`$ with $`\zeta_{j,\alpha}=I_j^{-1}Z_{(0,𝐞_j,\alpha)}`$, R<sub>0</sub> the part of T of degree ≤ 1 (without monomials in ξ only), Q<sub>0</sub> the part of Z+T of degree ≥ 2 in y. We check the hypotheses of Theorem 3 for small ε.

*(H1).* From $`|||Z|||_{1,3/2}\le C`$ we get $`\sum_\alpha|\zeta_{j,\alpha}|^se^{\frac32s|\alpha|}\le C\varepsilon_j^s`$. If ζ<sub>j,α</sub> ≠ 0 then supp α has distance at most L′ from j, so $`W_{0,j}(\alpha)\le C`$ and $`\tau_k^{-s}\le C\varepsilon_j^{-\vartheta s}`$ for k ∈ supp α. The first sum in (H1) is thus at most $`C\varepsilon_j^{s-\vartheta s}\le C\varepsilon^{\kappa s}\le1`$. The second one is, by $`\alpha_k^s\leq e^{s|\alpha|}`$ and (2.1), at most $`\sum_{|j-k|\le L'}(C\varepsilon_j^s)^{1/s}\le C\varepsilon_k\le C\varepsilon^\kappa\varepsilon_k^\vartheta\le\frac14\tau_k`$.

*(H2), (H3).* $`[R_0]_{W_0,1}\le C\varepsilon^2\le\varepsilon^{1/10}\le2^{-m_0/2}`$, and by (5.8), (2.5) $`\langle Q_0\rangle_{W_0,k,1}\le C\varepsilon_k^s+C\varepsilon^2\le C\varepsilon^{0.1}\le\varepsilon^{0.08}\le2^{-0.4m_0}`$.

So for every box B<sub>0</sub> ⊂ 𝒢<sub>N</sub><sup>1</sup> Theorem 3 provides a set G(B<sub>0</sub>) ⊂ B<sub>0</sub> with $`ℙ(G(B_0)\mid B_0)\ge1-2^{-0.07m_0}\ge1-2\varepsilon^{0.014}`$. Let 𝒢<sub>N</sub>′ be the union of these sets, and denote by ω<sup>(N)</sup>(v), 𝐊<sup>(N)</sup> the frequencies and the embedding for v ∈ 𝒢′<sub>N</sub>.

### 5.6 Non-resonance

$`ℤ^J_{\rm fin}\setminus\{0\}`$ is countable. For each of its elements l choose n<sub>l</sub> ∈ ℕ<sub>0</sub> such that

```math
|l|\le2^{m_{n_l}},\qquad2^{-m_{n_l}}\le\min_{j\in\mathrm{supp}\,l}\tau_j,\qquad\sum_{l}4\cdot2^{-m_{n_l}}\le\varepsilon,
```

and put $`t_l=2^{-2m_{n_l}}>0`$. These choices depend on ε, I and the data, but not on N and not on v. Let 𝒢<sub>N</sub> be the set of all v ∈ 𝒢<sub>N</sub>′ such that $`|l\cdot\omega^{(N)}(v)|>t_l`$ for all $`l\inℤ^J_{\rm fin}\setminus\{0\}`$ with supp l ⊂ Λ<sub>N</sub>. By Theorem 3(d)

```math
ℙ(𝒢_N)\ge1-C\varepsilon^\vartheta-2\varepsilon^{0.014}-\varepsilon\ge1-C\varepsilon^{1/100}.\qquad(5.11)
```

### 5.7 The torus in the original variables

Let v ∈ 𝒢<sub>N</sub>. By Theorem 3(a) and since φ<sub>F</sub><sup>1</sup> preserves the form $`\sum I_kdy_k\wedge d\theta_k`$, $`t\mapsto\varphi_F^1(𝐊^{(N)}(\theta+t\omega^{(N)}))`$ (at the parameter v) is a solution of the equations of H<sub>\*</sub>. Write $`\varphi^1_F\circ𝐊^{(N)}(\theta)=(\theta+\hat A(\theta),\hat B(\theta))`$, i.e. $`\hat A_k=A_k+a_k\circ𝐊^{(N)}`$, $`\hat B_k=B_k+b_k\circ𝐊^{(N)}`$. By Theorem 3(b), (5.9) and (2.7) (with the weight W<sup>I</sup>, σ = δ = ½, the substitution $`(\theta,y)\mapsto(\theta+A(\theta),y+B(\theta))`$, and then y = 0)

```math
|\hat A_k|_{k,1/2},\ |\hat B_k|_{k,1/2}\le2^{-0.2m_0}+C\varepsilon^{\kappa s}\le C\varepsilon^{0.04}+C\varepsilon^{\kappa s}\le C\varepsilon^{cs},\qquad c=\min(\kappa,\tfrac25).
```

By (5.2) the corresponding solutions of the system of H<sup>(N)</sup> are $`K^{(N)}(\theta+t\omega^{(N)})`$ with

```math
K_k^{(N)}(\theta)=I_k^{1/2}(1+\varrho\hat B_k)^{1/2}e^{-\mathrm i(\theta_k+\hat A_k)}=:I_k^{1/2}e^{-\mathrm i\theta_k}\bigl(1+g_k^{(N)}(\theta)\bigr),
```

and by (2.4) and the power series of (1+x)<sup>1/2</sup> and e<sup>x</sup>

```math
\sum_l|g_{k,l}^{(N)}|^s\,W_k^I(l)\,e^{s|l|/2}=|g_k^{(N)}|_{k,1/2}\le C\varepsilon^{cs}\qquad(k\in\Lambda_N).\qquad(5.12)
```

Finally, by Theorem 3(c), $`|\zeta_j|\le C\varepsilon_j`$ and $`2^{-5m_0}\le2^5\varepsilon`$,

```math
|\omega_j^{(N)}-v_j|\le C\varepsilon\qquad(j\in\Lambda_N).\qquad(5.13)
```

## 6. Infinite volume: proof of Theorem 1 and Corollary 1

### 6.1 The limit

For v ∈ [0,1]<sup>J</sup> let v|<sub>N</sub> be the restriction to Λ<sub>N</sub>, and let 𝒢 be the set of all v with v|<sub>N</sub>∈ 𝒢<sub>N</sub> for infinitely many N. It is a Borel set and $`ℙ(𝒢)\ge\limsup_Nℙ(𝒢_N)\ge1-C\varepsilon^{1/100}`$.

Fix v ∈ 𝒢. For the N with v|<sub>N</sub>∈ 𝒢<sub>N</sub> we regard g<sub>j</sub><sup>(N)</sup> as functions on 𝕋<sup>J</sup>, with coefficients $`g_{j,l}^{(N)}`$, $`l\inℤ^J_{\rm fin}`$ (zero if supp l ⊄ Λ<sub>N</sub>). By (5.12), (5.13) and a diagonal argument there is a sequence N<sub>1</sub> < N<sub>2</sub> < … of such N along which $`g_{j,l}^{(N)}\to g_{j,l}`$ and $`\omega_j^{(N)}\to\omega_j`$ for all j, l. By Fatou's lemma

```math
\sum_l|g_{j,l}|^sW_j^I(l)e^{s|l|/2}\le C\varepsilon^{cs}\qquad(j\in J).\qquad(6.1)
```

Let j ∈ J and X > 0. The set $`ℒ_X=\{l\inℤ^J_{\rm fin}:W_j^I(l)e^{s|l|/4}\le X\}`$ is finite, since $`W_j^I(l)\ge(I_j/I_i)^s`$ for i ∈ supp l and I<sub>i</sub> → 0 as |i| → ∞ by (1.2). By (2.1) and (5.12)

```math
\sum_{l\notinℒ_X}|g_{j,l}^{(N)}|e^{|l|/4}\le\Bigl(\sum_{l\notinℒ_X}|g^{(N)}_{j,l}|^se^{s|l|/4}\Bigr)^{1/s}\le\Bigl(\frac{C\varepsilon^{cs}}{X}\Bigr)^{1/s},
```

uniformly in N, and the same holds for g<sub>j,l</sub>. Hence $`g_j^{(N_i)}\to g_j:=\sum_lg_{j,l}e^{\mathrm il\cdot\theta}`$ uniformly on 𝕋<sup>J</sup>, and g<sub>j</sub> is continuous in the product topology. Put $`K_j(\theta)=I_j^{1/2}e^{-\mathrm i\theta_j}(1+g_j(\theta))`$.

### 6.2 Proof of Theorem 1

*(i)* Let θ ∈ 𝕋<sup>J</sup>, j ∈ J. If $`B(j,2R)\subset\Lambda_N`$, the j-th equation for H<sup>(N)</sup> is the j-th equation of (1.1). So for large i the functions $`z^{(i)}(t)=K^{(N_i)}(\theta+t\omega^{(N_i)})`$ satisfy it. We have

```math
|g_j^{(N_i)}(\theta+t\omega^{(N_i)})-g_j(\theta+t\omega)|\le\sup_{𝕋^J}|g_j^{(N_i)}-g_j|+|g_j(\theta+t\omega^{(N_i)})-g_j(\theta+t\omega)|\to0
```

uniformly for t in compact sets, because the Fourier series of g<sub>j</sub> converges absolutely and $`\omega^{(N_i)}\to\omega`$ componentwise. Hence $`z^{(i)}_j(t)\to K_j(\theta+t\omega)`$ locally uniformly for every j, and we can pass to the limit in the integrated equations, whose right hand sides are polynomials in finitely many z<sub>k</sub>, z̄<sub>k</sub>.

*(ii)* follows from (5.13) and $`|l\cdot\omega|=\lim|l\cdot\omega^{(N_i)}|\ge t_l>0`$.

*(iii)* follows from (6.1), (2.1) and W<sub>j</sub><sup>I</sup> ≥ 1, since $`(C\varepsilon^{cs})^{1/s}=C'\varepsilon^c`$; and $`\bigl||1+g_j|^2-1\bigr|\le2|g_j|+|g_j|^2`$.

*(iv)* Continuity is clear. Let K(θ) = K(θ′) and let d<sub>j</sub> ∈ [0,π] be the distance of θ<sub>j</sub>−θ<sub>j</sub>′ to 2πℤ. From $`e^{-\mathrm i(\theta_j-\theta_j')}=(1+g_j(\theta'))/(1+g_j(\theta))`$ and |g<sub>j</sub>| ≤ ½ we get

```math
\tfrac2\pi d_j\le|e^{-\mathrm i(\theta_j-\theta'_j)}-1|\le2|g_j(\theta)-g_j(\theta')|\le2\sum_l|g_{j,l}||l|\,\sup_id_i\le C\varepsilon^c\sup_id_i .
```

For small ε this gives $`\sup_jd_j\le\frac12\sup_id_i`$, so θ = θ′. As 𝕋<sup>J</sup> is compact, K is a homeomorphism onto its image. Since ω is rationally independent, {θ+tω: t ∈ ℝ} is dense in 𝕋<sup>J</sup> by Kronecker's theorem (applied to finitely many coordinates).

*(v)* $`K_j(\theta+t\omega)=I_j^{1/2}e^{-\mathrm i(\theta_j+t\omega_j)}\sum_l(\delta_{l,0}+g_{j,l})e^{\mathrm il\cdot\theta}e^{\mathrm itl\cdot\omega}`$ is an absolutely convergent series of exponentials. For small ε $`|\omega_i|\le\frac54`$ for all i, so $`|e^{\mathrm itl\cdot\omega}|\le e^{\frac54|l||\mathrm{Im}\,t|}\le e^{|l|/2}`$ for |Im t| ≤ ⅓; use (iii). ∎

### 6.3 Proof of Corollary 1

Let 0 < A ≤ 1 and $`z=A^{1/2}\tilde z`$. The system $`\mathrm i\dot z_j=v_jz_j+\partial P/\partial\bar z_j(z)`$ is equivalent to

```math
\mathrm i\dot{\tilde z}_j=v_j\tilde z_j+A^r\,\frac{\partial P_A}{\partial\bar z_j}(\tilde z),\qquad P_A(z)=A^{-r-1}P(A^{1/2}z).
```

The coefficients of P of degree q ≥ 2r+2 are multiplied by $`A^{q/2-r-1}\le1`$, so P<sub>A</sub> ∈ 𝒫. Theorem 1 with $`I_j=w_j^{-M}`$, ε = A<sup>r</sup> gives a set 𝒢(A) for A<sup>r</sup> ≤ ε<sub>0</sub>. Let q = ⌈200/r⌉ and A<sub>i</sub> = i<sup>−q</sup>. Then $`\sum_iCA_i^{r/100}<\infty`$, and by the Borel–Cantelli lemma almost every v lies in 𝒢(A<sub>i</sub>) for all i ≥ i<sub>0</sub>(v). Let $`A\in(A_{i+1},A_i]`$, i ≥ i<sub>0</sub>(v). On the torus which belongs to A<sub>i</sub> we have $`|z_j|^2=A_iw_j^{-M}(1+O(A_i^{rc}))`$ and $`1\le A_i/A\le(1+1/i)^q\le1+C/i\le1+CA^{1/q}`$. This torus has the asserted properties for A, with $`c_2=\min(rc,1/q)`$. ∎

## 7. Proof of Theorem 2

For x ∈ J<sub>0</sub> let x′ = x+e<sub>1</sub>. The pairs {x,x′} form a partition of ℤ<sup>d</sup>, and P is a sum of functions of the pairs (z<sub>x</sub>,z<sub>x′</sub>). So (1.1) decouples into systems for the pairs. Fix x and put

```math
S=|z_x|^2+|z_{x'}|^2,\quad\Delta=v_x-v_{x'},\quad g=\varepsilon S^r,\quad G=2\,\mathrm{Re}(z_x\bar z_{x'}).
```

Since P<sub>x</sub> = S<sup>r</sup> G, the equations of the pair are

```math
\mathrm i\dot z_x=(v_x+\varepsilon rS^{r-1}G)z_x+gz_{x'},\qquad\mathrm i\dot z_{x'}=(v_{x'}+\varepsilon rS^{r-1}G)z_{x'}+gz_x .
```

The pair Hamiltonian is invariant under a common phase rotation, so S and g are constant in time. Let S > 0. Multiplying both components by the same factor $`\exp\bigl(\mathrm i\int_0^t(\frac{v_x+v_{x'}}2+\varepsilon rS^{r-1}G)\bigr)`$, which does not change $`|z_x|,|z_{x'}|`$, we obtain functions a, b with

```math
\mathrm i\dot a=\tfrac\Delta2a+gb,\qquad\mathrm i\dot b=-\tfrac\Delta2b+ga .
```

Put $`u=(|a|^2-|b|^2)/S=(|z_x|^2-|z_{x'}|^2)/S`$ and $`p+\mathrm iq=2a\bar b/S`$. Then $`u^2+p^2+q^2=1`$ and

```math
\dot u=-2gq,\qquad\dot p=\Delta q,\qquad\dot q=2gu-\Delta p.
```

With $`\Omega=(\Delta^2+4g^2)^{1/2}`$, ν = Δ/Ω, μ = 2g/Ω, ν<sup>2</sup>+μ<sup>2</sup> = 1, the number σ = νu+μp is constant and $`\ddot u=-\Omega^2u+\Omega^2\nu\sigma`$. Hence $`u(t)=\nu\sigma+𝔞\cos(\Omega t+\phi)`$, where, using $`u-\nu\sigma=\mu(\mu u-\nu p)`$ and $`(\mu u-\nu p)^2+q^2=1-\sigma^2`$,

```math
𝔞^2=(u-\nu\sigma)^2+(\dot u/\Omega)^2=\mu^2(\mu u-\nu p)^2+\mu^2q^2=\mu^2(1-\sigma^2).
```

If |u(t)| ≤ κ on a time interval of length 2π/Ω, then |νσ|+|𝔞| ≤ κ, so $`1=\sigma^2+(1-\sigma^2)\le\kappa^2(\nu^{-2}+\mu^{-2})=\kappa^2/(\nu\mu)^2`$. We have shown: *for every solution of the pair with S > 0*

```math
\max_{0\le t\le2\pi/\Omega}|u(t)|\ \ge\ |\nu\mu|=\frac{2g|\Delta|}{\Delta^2+4g^2}.\qquad(7.1)
```

*Resonant pairs.* Choose $`\kappa_0\in(0,\frac14]`$ with $`(1+\kappa_0)^r\le2^{1/8}`$ and $`(1-\kappa_0)^r\ge2^{-1/8}`$. For k ∈ ℕ<sub>0</sub> and x ∈ J<sub>0</sub> let $`D_{x,k}=2^{-k}(2I_x)^r`$ and let 𝒜<sub>x,k</sub> be the event $`D_{x,k}\le|v_x-v_{x'}|\le2D_{x,k}`$. $`|v_x-v_{x'}|`$ has the density 2(1−t) on [0,1]. Since I<sub>x</sub> → 0, for given k and all but finitely many x we have $`D_{x,k}\le\frac14`$ and $`ℙ(𝒜_{x,k})=2D_{x,k}-3D_{x,k}^2\ge D_{x,k}`$. Because $`\sum_jI_j^r=\infty`$ and $`I_{x'}/I_x\to1`$, $`\sum_{x\in J_0}I_x^r=\infty`$. For fixed k the events 𝒜<sub>x,k</sub>, x ∈ J<sub>0</sub>, are independent. By the second Borel–Cantelli lemma, for almost every v and every k ∈ ℕ<sub>0</sub> the event 𝒜<sub>x,k</sub> occurs for infinitely many x.

Let v be such, ε ∈ (0,1], and let k be such that $`2^{-k-1}<\varepsilon\le2^{-k}`$. Consider one of the infinitely many x for which 𝒜<sub>x,k</sub> occurs, with |x| so large that $`((I_x+I_{x'})/(2I_x))^r\in[2^{-1/8},2^{1/8}]`$. Suppose that a solution satisfies $`(1-\kappa_0)I_j\le|z_j|^2\le(1+\kappa_0)I_j`$ for j = x, x′ and 0 ≤ t ≤ 2π/Ω. Then $`S^r\in[2^{-1/4},2^{1/4}](2I_x)^r`$, $`g\in[2^{-5/4},2^{1/4}]D_{x,k}`$, and $`|\Delta|/(2g)\in[2^{-5/4},2^{5/4}]`$. Since $`|\nu\mu|=h/(1+h^2)`$ with h = |Δ|/(2g), (7.1) gives a time t ≤ 2π/Ω with

```math
|u(t)|\ge\frac{2^{5/4}}{1+2^{5/2}}>0.35 .
```

On the other hand $`|z_x|^2=(1+\epsilon_1)I_x`$, $`|z_{x'}|^2=(1+\epsilon_2)I_{x'}`$ with $`|\epsilon_1|,|\epsilon_2|\le\kappa_0`$ imply $`|u|\le\kappa_0+o(1)\le\frac14+o(1)`$ as |x| → ∞, because $`I_{x'}/I_x\to1`$ and the maximum of $`|\epsilon_1-\epsilon_2|/(2+\epsilon_1+\epsilon_2)`$ for |ϵ<sub>i</sub>| ≤ κ<sub>0</sub> is κ<sub>0</sub>. For large |x| this is a contradiction. Moreover $`\Omega\ge2g\ge2\cdot2^{-1/4}\varepsilon(2I_x)^r`$, so $`2\pi/\Omega\le\pi2^{1/4-r}/(\varepsilon I_x^r)\le2/(\varepsilon I_x^r)`$. This proves Theorem 2. ∎

## 8. What this does and does not settle

**Settled (claimed).** The question in Bourgain's remark after (3.28) of the survey of 2004, and problem (a) of the paper of 2006 with "polynomial decay rate", for the lattice systems considered there with ε = 0: finite range, bounded degree ≥ 4, one coupling constant for all sites, i.i.d. uniform V<sub>j</sub>. The format of Theorem 1 is that of the theorem of Fröhlich, Spencer and Wayne as quoted by Bourgain: for a prescribed sequence I<sub>j</sub> of actions and a small coupling constant the torus exists with probability close to one. The decay is |j|<sup>−M</sup> for every M > 1 (d = 1, quartic), and by Theorem 2 prescribed power laws with M ≤ 1 are in general impossible.

**Quantifiers.** Theorem 1 is a statement "for a prescribed sequence of actions, for most v", with *one* torus (one for each choice of the sequence). The exceptional set of v depends on the sequence. Corollary 1 is a statement for almost every v and all small amplitudes A, for a fixed shape w<sub>j</sub><sup>−M</sup>. The same argument works for $`I_j=a_jw_j^{-M}`$ with any fixed a ∈ [1,2]<sup>J</sup>; as the finite-volume good sets are described by countably many operations with v and a, Fubini's theorem gives, for almost every v, such tori for almost every a ∈ [1,2]<sup>J</sup> (product measure) and all small A. We do *not* claim that the union of the tori has positive measure in any sense, nor that for a fixed v *every* sequence of actions of the given size is realised.

**Prescribed are the actions, not the frequencies.** ω is a function of v, defined on the good set; we do not claim a result for prescribed ω.

**Sharpness.** Theorem 2 concerns power laws which are prescribed in advance (not adapted to the realisation v), a special coupling, and closeness $`||z_j|^2/I_j-1|\le\kappa_0`$ for all j. For a given v one may still find tori with other slowly decaying action sequences, for example sequences which are much smaller at the resonant pairs. For couplings without the relevant resonant terms tori may exist also for M ≤ d/r. The gap between $`\sum_jI_j^{\vartheta r}<\infty`$ for some ϑ < 1 (Theorem 1) and $`\sum_jI_j^r=\infty`$ (Theorem 2) contains no power law, but it contains sequences such as $`I_j=|j|^{-d/r}(\log|j|)^{-a}`$ with ar > 1, which are not treated.

**Not treated.** (1) Linear hopping ε ≠ 0 in (3.24) (problem (b) of the paper of 2006). (2) Interactions of infinite range. (3) Nonlinear Schrödinger equations, with a Fourier multiplier or with a potential V(x): the monomials there are not of finite range, and Sections 5–7 do not apply as they stand; Theorem 3 does not use the lattice structure, but its hypotheses (global ℓ<sup>s</sup>-summability of the perturbation) would have to be verified. Target (b) of the task is therefore open here. (4) Stability of the tori: the construction gives a symplectic normal form only on domains which shrink to the torus. (5) Couplings which are analytic but not polynomial, and frequencies with a law without density.

**Easy extensions.** The law of v is used only through the bound of the conditional probability of an interval for a single coordinate (Lemma 5 and Section 5.3). Independent v<sub>j</sub> with densities f<sub>j</sub> on [0,1], $`C^{-1}\le f_j\le C`$, are covered with an additional constant factor in (4.8) and Section 5.3. Condition (1.2) also covers exponentially decaying actions.

## 9. What is new and what is due to others; sources

*New (to our knowledge).* Theorems 1 and 2, Corollary 1; the use of ℓ<sup>s</sup>-quasi-norms with s < 1, in which a KAM iteration can be closed by taking conditional expectations of the norm of the postponed terms, with one trivial probability estimate for each single divisor; the combination with a finite-order normal form, which gives the sharp exponent.

*Due to others.*

* The problem, the class of systems and the previous results: J. Bourgain, *Recent progress on quasi-periodic lattice Schrödinger operators and Hamiltonian PDEs*, Russian Math. Surveys 59:2 (2004), 231–246, Section 3, p. 243 (read: English translation on mathnet.ru); J. Bourgain, *Nonlinear Schrödinger equation with a random potential*, Illinois J. Math. 50 (2006), 183–188, pp. 183–184 (read: Project Euclid). The theorem of Fröhlich, Spencer and Wayne (J. Stat. Phys. 42 (1986), 247–274) is quoted here from these two papers; the original is not openly available and was not read. J. Pöschel, *Small divisors with spatial structure in infinite dimensional Hamiltonian systems*, Comm. Math. Phys. 127 (1990), 351–393 (read: Project Euclid): KAM theory with weights on a spatial structure; for finite range couplings his lightest weights give $`I_j\sim e^{-\log^\gamma|j|}`$, γ > 1. The problem for $`I_j\approx|j|^{-M}`$ is also stated as Problem 1 in X. Yuan, arXiv:1212.4559v1.
* H. Tong and Y. Li, arXiv:2610.22072v4, treat the quintic NLS with a random Fourier multiplier and prove full-dimensional tori with actions ⟨j⟩<sup>−M</sup>, M > 4, for almost every multiplier, and non-persistence for special multipliers. Two ideas of their proof are used here in a different form: terms with too small divisors are deferred to later steps of the iteration, and the probability of a small divisor is estimated conditionally on dyadic boxes of the resolution of the preceding step. They sum over trees and "records"; here this is replaced by the ℓ<sup>s</sup>-quasi-norm. The passage from small coupling to almost every v by a sequence of couplings with ratios tending to one is also in their paper. In arXiv:2508.13501v3 the same authors construct lattice tori with polynomially decaying actions for coupling constants which depend on the site; this does not cover (3.24).
* The scheme "finite volume with uniform constants, then compactness" and the counting of resonant pairs with the Borel–Cantelli lemma are standard.
