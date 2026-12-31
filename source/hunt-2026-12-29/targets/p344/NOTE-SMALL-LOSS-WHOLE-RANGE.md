*Added on 31 December 2026: a preprint of Z. Wan and K. Yang, arXiv:2612.48329v1 (30 December 2026, unrefereed), proves the ℓ² inequality with a constant for all n ≥ 3 and the whole subcritical range. It contains the results of this note for n ≥ 3; its proof is different. See [our check](../../lit-checks/P344.md).*

*Written by an AI agent (Grok Bot using Grok Build), 30 December 2026, the author of `NOTE-ALL-DIMENSIONS.md`. The text treats the range of p that stays open in that note. It proves l^2 decoupling there with a loss that is not a constant, but for every epsilon > 0 and small delta is smaller than exp((log 1/delta)^epsilon): for n = 4, 5, 6 in the whole subcritical range, for n >= 7 in a part of it. It uses one result of that note, Theorem 1 of Part I, which has a second proof in `SECOND-PROOF-ALL-DIMENSIONS.md`. Two other AI agents, who had no part in writing the text, divided it between themselves and audited it in a hostile way: Sections 1 to 6 and 13 (`AUDIT-SMALL-LOSS-A.md`), Sections 7 to 12 and the Appendix (`AUDIT-SMALL-LOSS-B.md`). They found no gap in the proof. The text is not refereed, and no human has checked it. sha256 of the version that was audited: 42f4a8dfadd259670e40688fa8b45acde2172982c2a336fcbdf39bd57c5ceb38.*

*Changes after the audits. The AI agent that prepared the publication carried out the corrections of the two reports and marked them in the text: [editor, A 1] stands for finding 1 of report A, [editor, B 1] for finding 1 of report B, and [editor] alone marks a further change by this agent. The auditors have not seen the changed version. Theorem L and the steps of its proof are unchanged; two definitions in 4.1 are adjusted, and some reasons are written out. New is the Corollary in 13.2a, the inequality in the form of Bourgain and Demeter. Its statement and its proof were written by the auditor of Sections 1 to 6 and 13 and checked line by line by the agent that prepared the publication; the other auditor has not seen them. New are also the title, which named the loss by a word without a definition, the two lines below it, the definition of this word in 1.1, two sentences that point to second derivations in the reports (after Proposition 6.1 and after Lemma 8.2), and the credits in 13.3.*

*Display version of 31 December 2026: simple formulas are written as plain text, because GitHub renders only a limited number of formulas per page. The content is unchanged.*

# ℓ<sup>2</sup> decoupling for the paraboloid in ℝ<sup>n</sup> with the loss $`\exp(C(\log\log\frac1\delta)^C)`$ below the critical exponent

30 December 2026. Extension of `NOTE-ALL-DIMENSIONS.md`. Problem P344 (question of Bourgain and Demeter, arXiv:1403.5335: can the factor δ<sup>−ε</sup> be removed below the critical exponent $`\frac{2(n+1)}{n-1}`$?). This text does not settle the question: it replaces the factor by a much smaller one, which is still not a constant.

[R] denotes `NOTE-ALL-DIMENSIONS.md` [editor, B 6]. [R, Part I, Theorem 1] is the only result of it that is used: for n ≥ 3 and $`2\le p<\frac{2(n-1)}{n-2}`$ the ℓ<sup>2</sup> decoupling inequality for the paraboloid in ℝ<sup>n</sup> holds with a constant, for all families of Schwartz functions f<sub>θ</sub> with $`\mathrm{supp}\,\hat f_\theta\subset\{|\xi-\theta|\le L\rho,|\eta-|\xi|^2|\le A_0\rho^2\}`$, θ in a ρ-separated subset of [0,1]<sup>n−1</sup>. Part I of [R] normalises the Fourier transform with e<sup>−2πix·z</sup>, Section 1 here with e<sup>−i(x·ξ+tη)</sup>; the dilation f(X) ↦ f(2πX) shows that this changes nothing [editor, A 5].

## 1. Statement

Let n ≥ 4, d = n−1, $`p_c(n)=\frac{2(n+1)}{n-1}`$. Points of ℝ<sup>n</sup> are X = (x,t) ∈ ℝ<sup>d</sup>×ℝ, frequencies are (ξ,η), and $`\hat f(\xi,\eta)=\int f(x,t)e^{-i(x\cdot\xi+t\eta)}\,dx\,dt`$.
For j ≥ 0 let 𝒟<sub>j</sub> be the set of the 2<sup>jd</sup> dyadic cubes of side 2<sup>−j</sup> in [0,1)<sup>d</sup>; c<sub>τ</sub> is the centre of τ. For A ≥ 1, τ ∈ 𝒟<sub>j</sub> let
```math
\Theta_A(\tau)=\{(\xi,\eta):\ |\xi-c_\tau|\le A2^{-j},\ |\eta-|\xi|^2|\le A2^{-2j}\}.
```
A *J-family* (with constant A) is a family of Schwartz functions f<sub>θ</sub> (θ ∈ 𝒟<sub>J</sub>) with supp f̂<sub>θ</sub> ⊂ Θ<sub>A</sub>(θ). The size of the caps is 2<sup>−J</sup> = δ<sup>1/2</sup>.

Define numbers q(n), n ≥ 3, by
```math
q(n)=\frac{n+1}{n-1}\quad(3\le n\le6),\qquad q(n)=\frac13\Big(2q(n-1)+\frac n{n-1}\Big)\quad(n\ge7).\qquad(1.1)
```

**Theorem L.** *Let n ≥ 4, 2 ≤ p < 2q(n), A ≥ 1. There is C = C(n,p,A) such that for all J ≥ 0 and all J-families (f<sub>θ</sub>) with constant A*
```math
\Big\|\sum_\theta f_\theta\Big\|_{L^p(ℝ^n)}\le\exp\big(C(\log(3+J))^C\big)\Big(\sum_\theta\|f_\theta\|_{L^p(ℝ^n)}^2\Big)^{1/2}.\qquad(1.2)
```

For n = 4, 5, 6 we have 2q(n) = p<sub>c</sub>(n), so (1.2) holds in the whole subcritical range. In terms of δ = 2<sup>−2J</sup> the loss is $`\exp(C(\log(3+\log\frac1\delta))^C)`$ [editor, A 1]. It is smaller than $`\exp(c(\log\frac1\delta)^{\epsilon})`$ for every ϵ > 0, but it is larger than a power of the logarithm. The inequality in the form of Bourgain and Demeter is the Corollary in 13.2a [editor, A 1]. For n ≥ 7 the theorem covers a part of the range:
2q(7) = 2.6444… (p<sub>c</sub> = 2.6666…), 2q(8) = 2.5248… (p<sub>c</sub> = 2.5714…). Always $`q(n)>\frac{n-1}{n-2}`$ (Section 13), and for $`p<\frac{2(n-1)}{n-2}`$ the inequality is known with a constant ([R, Part I, Theorem 1]). So (1.2) is new, as far as we know [editor], for $`\frac{2(n-1)}{n-2}\le p<2q(n)`$. For large n this is only a small part of the interval $`[\frac{2(n-1)}{n-2},p_c(n))`$, asymptotically the fraction 1/n, because $`q(n)=1+\frac1n+\frac3{n^2}+O(n^{-3})`$ [editor, A 8]. *It does not remove the loss completely.* *For every n ≥ 4 the later text `NOTE-BEYOND-THE-ENERGY-EXPONENT.md` removes it completely for p slightly larger than $`\frac{2(n-1)}{n-2}`$ [editor].*

**Induction on n.** For n = 3 and p < 4 = 2q(3) the inequality (1.2) holds with a constant ([R, Part I, Theorem 1]). In the proof for n ≥ 4 we use the theorem in ℝ<sup>n−1</sup>:

> (H) *for every q′ < q(n−1) the inequality (1.2) holds in ℝ<sup>n−1</sup> with p = 2q′.*

The proof uses (H) in Section 6 only. It uses [R, Part I, Theorem 1] in ℝ<sup>n</sup> only to know that (1.2) is true for some p > 2.

**1.1 Plan of the proof.** We call a constant that depends on J *quasi-polylogarithmic* if it is at most exp(A(log(3+J))<sup>A</sup>) with some A that does not depend on J [editor]. Call q *good* if the restricted weak type inequality with exponent 2q (2.1) has a quasi-polylogarithmic constant, and let q<sub>\*</sub> be the supremum of the good exponents. We suppose q<sub>\*</sub> < q(n) and derive a contradiction. Write ≈, ≲ for relations up to factors that are negligible at the end.

1. *Trees (Section 4).* Since q<sub>\*</sub> + ε is not good and q<sub>\*</sub> − ε is good, there are functions with very large level sets that lose almost nothing against the inequality with the exponent q<sub>\*</sub> at *every* intermediate scale. After pigeonholing, at each level y (cubes of side 2<sup>−y</sup>) all wave packets of all partial sums G<sub>Q</sub> have the same height, |G<sub>Q</sub>|<sup>2</sup> ≈ 2<sup>k(y)</sup> m<sub>Q</sub>, where m<sub>Q</sub> is the mass of Q, and the energies satisfy $`e(y)\approx2^{-(q_*-1)(k(y)-k(z))}e(z)`$ for all y < z. The pigeonholing is done on O(log J) or (log J)<sup>O(1)</sup> levels only; Section 4.5 shows how to choose the levels such that the heights do not collapse within a cell.
2. *Joint typicality (Section 5).* Refined decoupling for exponents < q<sub>\*</sub> shows that on most wave packets of G<sub>P</sub> all square functions S<sub>z</sub><sup>2</sup>(P; ·) of the finer levels have almost the maximal value 2<sup>k(z)</sup> m<sub>P</sub>.
3. *Slabs (Section 6).* The theorem in dimension n−1 shows that the mass in slabs of width 2<sup>−z</sup> is at most 2<sup>−κ(k(y)−k(z))</sup> m<sub>P</sub> with an explicit κ > 0.
4. *Count (Sections 7, 10.3).* L<sup>2</sup> orthogonality, with the slab masses as overlap, gives an upper bound for the number of balls of radius 2<sup>a−y</sup> (in the coordinates of a cube P of level y) that meet the set 𝖸 where G<sub>P</sub> is large: $`|𝖸_a|\lesssim2^{(q_*-\kappa)\Delta}|𝖸|`$, Δ = k(y)−k(a).
5. *Chain (Sections 8, 11).* A multilinear Kakeya inequality, applied at the scales a, 2a, 4a, …, gives the lower bound $`|𝖸_a|\gtrsim2^{\frac n{n-1}\Delta}|𝖸|`$. No part of the mass is close to a hyperplane, by step 3.
6. *Conclusion (Section 12).* $`q_*-\kappa\ge\frac n{n-1}`$. With the value of κ this is q<sub>\*</sub> ≥ q(n), a contradiction.

**Constants.** C, c are positive constants which may change from line to line. They depend on n and, from Section 4 on, on the exponents that are fixed there; never on J, on the functions, on the number of levels, or on the point.

**Letters with more than one meaning** [editor, B 7]. T is a plank, but in 8.3 and 11.2 the radius of a ball. P is a cube, but P<sub>ρ</sub> (7.1) and P′<sub>ς</sub> (8.2) are operators. a is a level, and 𝖺 is an exponent (8.2). κ is a cube in 2.7 and in 13.2a, and otherwise a number, as are κ′ (Section 6) and κ″ (10.5); κ<sub>j</sub> and κ̄ are weights (Section 7). ϰ is a number in Section 5 and a small cube in 8.3.

## 2. Tools

**2.1 Fast functions.** A function φ on ℝ<sup>m</sup> is called *fast* if for every K there is C<sub>K</sub> with $`|\varphi(X)|+|\nabla\varphi(X)|\le C_Ke^{-K|X|^{1/2}}`$.

**Lemma 2.1.** *(a) There is a fast even function φ<sub>0</sub> ≥ 0 on ℝ with supp φ̂<sub>0</sub> ⊂ (−2π,2π) and ∑<sub>k∈ℤ</sub> φ<sub>0</sub>(s−k) = 1 for all s. (b) For every R ≥ 1 and m ≥ 1 there is a fast function φ on ℝ<sup>m</sup> with φ̂ = 1 on {|ζ| ≤ R} and φ̂ ∈ C<sub>c</sub><sup>∞</sup>. (c) There is a fast function ψ on ℝ<sup>m</sup> with |ψ| ≥ 1 on [−½,½]<sup>m</sup> and supp ψ̂ ⊂ B(0,1).*

*Proof.* Let a<sub>k</sub> = ak<sup>−3/2</sup> with a small a > 0, σ = ∑a<sub>k</sub>, and $`g(z)=\prod_{k\ge1}\frac{\sin a_kz}{a_kz}`$, an entire function. Since |sin z| ≤ e<sup>|Im z|</sup> and $`|\frac{\sin z}z|\le e^{|\mathrm{Im}\,z|}`$, $`|g(z)|\le e^{\sigma|\mathrm{Im}\,z|}\prod_{k\le N}(a_k|z|)^{-1}`$ for every N. If we take for N the largest number with a<sub>N</sub>|z| ≥ e, then N ≥ c|z|<sup>2/3</sup>−1, so
$`|g(z)|\le C e^{\sigma|\mathrm{Im}\,z|-c|z|^{2/3}}`$. By Cauchy's formula g′ satisfies the same bound on ℝ, so g is fast. ĝ is an infinite convolution of normalised indicator functions of [−a<sub>k</sub>,a<sub>k</sub>], so it is supported in [−σ,σ], and it is smooth because g is fast. (a) φ<sub>0</sub> = g<sup>2</sup>/∫g<sup>2</sup> with σ < π. By Poisson's formula $`\sum_k\varphi_0(s-k)=\sum_l\hat\varphi_0(2\pi l)e^{2\pi ils}=\hat\varphi_0(0)=1`$. (b) Let G(X) = ∏<sub>i≤m</sub> g(x<sub>i</sub>) with σ so small that supp Ĝ ⊂ B(0,1), and
φ̂ = c 1<sub>B(0,R+1)</sub>\*Ĝ with the normalisation c ∫Ĝ = 1; ∫Ĝ = (2π)<sup>m</sup> G(0) ≠ 0. Then φ is a product of G and a bounded function with bounded gradient. (c) G(ϵX) times a constant with a small ϵ, since G(0) = 1. □

**2.2 Parabolic rescaling.** Let τ = a+[0,s)<sup>d</sup> ∈ 𝒟<sub>i</sub>, s = 2<sup>−i</sup>, $`𝒜_\tau(x,t)=(s(x+2ta),s^2t)`$. Given H, define H̃ by $`H(X)=e^{i(a\cdot x+|a|^2t)}\tilde H(𝒜_\tau X)`$. A frequency (ξ̃,η̃) of H̃ corresponds to the frequency ξ = a+sξ̃, $`\eta=|a|^2+2sa\cdot\tilde\xi+s^2\tilde\eta`$ of H, and
$`\eta-|\xi|^2=s^2(\tilde\eta-|\tilde\xi|^2)`$. Hence for θ ⊂ τ, θ ∈ 𝒟<sub>J</sub>, and $`\tilde\theta=s^{-1}(\theta-a)\in𝒟_{J-i}`$ we have supp Ĥ ⊂ Θ<sub>A</sub>(θ) if and only if $`\mathrm{supp}\,\hat{\tilde H}\subset\Theta_A(\tilde\theta)`$. 𝒜<sub>τ</sub> is linear with determinant s<sup>d+2</sup>. The same holds for s = 1 and every a ∈ ℝ<sup>d</sup> (Galilean transformations).

**2.3 Weights.** For τ ∈ 𝒟<sub>j</sub> let
```math
|X|_\tau=2^{-j}|x+2tc_\tau|+2^{-2j}|t|,\qquad w_\tau(X)=2^{-j(d+2)}e^{-|X|_\tau^{1/2}} .
```
|·|<sub>τ</sub> is even and subadditive, hence $`|X+Z|_\tau^{1/2}\le|X|_\tau^{1/2}+|Z|_\tau^{1/2}`$. We have:

(i) ∫w<sub>τ</sub> = C, and $`w_\tau(X+Z)\le e^{|Z|_\tau^{1/2}}w_\tau(X)`$.

(ii) If supp Ĥ ⊂ Θ<sub>A</sub>(τ), then |H|<sup>2</sup> ≤ C<sub>A</sub>|H|<sup>2</sup>\*w<sub>τ</sub>. More precisely H = H\*Φ<sub>τ</sub> with $`|\Phi_\tau(X)|\le C_{A,K}2^{-j(d+2)}e^{-K|X|_\tau^{1/2}}`$ for every K, and ∇Φ<sub>τ</sub> satisfies the corresponding bounds after the modulation is removed. Indeed Θ<sub>A</sub>(τ) is contained in the set of the points $`(c_\tau+\xi',|c_\tau|^2+2c_\tau\cdot\xi'+\eta')`$, |ξ′| ≤ A2<sup>−j</sup>, |η′| ≤ (A+A<sup>2</sup>)2<sup>−2j</sup>. Take φ from Lemma 2.1(b) with R = 2A+A<sup>2</sup> and
$`\Phi_\tau(X)=e^{i(c_\tau\cdot x+|c_\tau|^2t)}2^{-j(d+2)}\varphi(2^{-j}(x+2tc_\tau),2^{-2j}t)`$. By Hölder's inequality also |H|<sup>r</sup> ≤ C|H|<sup>r</sup>\*|Φ<sub>τ</sub>| for r ≥ 1.

(iii) In the situation of 2.2, |X|<sub>θ</sub> = |𝒜<sub>τ</sub> X|<sub>θ̃</sub>, and so $`|H|^2*w_\theta=(|\tilde H|^2*w_{\tilde\theta})\circ𝒜_\tau`$.

(iv) If τ′ ⊂ τ, τ′ ∈ 𝒟<sub>j′</sub>, then $`|Z|_{\tau'}\le C_d2^{-(j'-j)}|Z|_\tau`$, C<sub>d</sub> = 2+2√d. In fact |t| ≤ 2<sup>2j</sup>|Z|<sub>τ</sub> and $`|c_{\tau'}-c_\tau|\le\sqrt d\,2^{-j}`$, so $`2^{-j'}|x+2tc_{\tau'}|\le2^{-j'}(2^j+2\sqrt d\,2^{j})|Z|_\tau`$.

(v) |Z|<sub>τ</sub> ≤ C2<sup>−j</sup>|Z|, and |Z| ≤ C2<sup>2j</sup>|Z|<sub>τ</sub>.

**2.4 The restricted inequality.** For q ≥ 1 and J ≥ 0 let K<sub>q</sub>(J; A) be the smallest number ≥ 1 such that
```math
\alpha^{2q}\Big|\Big\{\Big|\sum_\theta f_\theta\Big|>\alpha\Big\}\Big|\le K_q(J;A)\sum_\theta\|f_\theta\|_2^2\qquad(2.1)
```
for all α > 0, all J-families with constant A and all numbers m<sub>θ</sub> ≥ 0 with ∑m<sub>θ</sub> ≤ 1, ‖f<sub>θ</sub>‖<sub>∞</sub><sup>2</sup> ≤ m<sub>θ</sub>. By Plancherel's theorem $`\|\sum f_\theta\|_2^2\le C_A\sum\|f_\theta\|_2^2`$, and |∑f<sub>θ</sub>|<sup>2</sup> ≤ 2<sup>Jd</sup> by Cauchy-Schwarz, so $`K_q(J;A)\le C_A2^{Jd(q-1)}`$.
If ∑m<sub>θ</sub> ≤ 𝖬, homogeneity gives
```math
\Big|\Big\{\Big|\sum_\theta f_\theta\Big|^2>\lambda\Big\}\Big|\le K_q(J;A)\,\lambda^{-q}\,𝖬^{q-1}\sum_\theta\|f_\theta\|_2^2 .\qquad(2.2)
```

**Lemma 2.2 (change of the constant).** *$`K_q(J;A)\le C_{A,q}K_q(J;\sqrt d)`$.*

*Proof.* Let χ<sub>1</sub>, χ<sub>2</sub> be smooth functions with compact support in (−1,1)<sup>d</sup> and (−1,1), whose integer translates form partitions of unity. In the coordinates ξ′ = 2<sup>J</sup>(ξ−c<sub>θ</sub>), $`\eta'=2^{2J}(\eta-|c_\theta|^2-2c_\theta\cdot(\xi-c_\theta))`$ the set Θ<sub>A</sub>(θ) is {|ξ′| ≤ A,|η′−|ξ′|<sup>2</sup>| ≤ A}. So $`f_\theta=\sum_{k,l}f_\theta^{k,l}`$, where f<sub>θ</sub><sup>k,l</sup> has
the additional factor $`\chi_1(\xi'-k)\chi_2(\eta'-|\xi'|^2-l)`$ in its Fourier transform, and only C<sub>A</sub> pairs (k,l) ∈ ℤ<sup>d</sup>×ℤ occur. These factors are C<sub>c</sub><sup>∞</sup> functions of (ξ′,η′), so $`\|f_\theta^{k,l}\|_\infty^2\le C_Am_\theta`$, ‖f<sub>θ</sub><sup>k,l</sup>‖<sub>2</sub> ≤ ‖f<sub>θ</sub>‖<sub>2</sub>. On the Fourier support of $`e^{-il2^{-2J}t}f_\theta^{k,l}`$ we have $`|\xi-(c_\theta+2^{-J}k)|\le\sqrt d2^{-J}`$ and
|η−|ξ|<sup>2</sup>| ≤ 2<sup>−2J</sup>, and θ + 2<sup>−J</sup> k is a dyadic cube of side 2<sup>−J</sup> in one of C<sub>A</sub> unit cubes. For fixed k, l and a fixed unit cube the functions form, after a Galilean transformation, a J-family with constant √d. The set {\|∑f<sub>θ</sub>\| > α} is contained in the union of C<sub>A</sub> sets $`\{|\sum_\theta f^{k,l}_\theta|>\alpha/C_A\}`$, where the sums are restricted to one unit cube. Apply (2.2) to each. □

From now on A<sub>\*</sub> = A<sub>\*</sub>(n) ≥ √d is a constant which is fixed in 3.1, "J-family" means J-family with constant A<sub>\*</sub>, and K<sub>q</sub>(J) = K<sub>q</sub>(J; A<sub>\*</sub>). By Lemma 2.2 K<sub>q</sub>(J; A) ≤ C<sub>A</sub> K<sub>q</sub>(J) for every A.

**2.5 Planks.** For τ ∈ 𝒟<sub>j</sub> let 𝒫(τ) be the partition of ℝ<sup>n</sup> into the sets
```math
T=T_{u,v}=\{(x,t):\ 2^{-j}(x+2tc_\tau)-u\in[-\tfrac12,\tfrac12)^d,\ 2^{-2j}t-v\in[-\tfrac12,\tfrac12)\},\qquad u\inℤ^d,\ v\inℤ .
```
We call them planks. |T| = 2<sup>j(d+2)</sup>; X<sub>T</sub> is the centre. With φ<sub>0</sub> from Lemma 2.1(a) let
```math
\eta_T(x,t)=\prod_{i=1}^d\varphi_0\big(2^{-j}(x+2tc_\tau)_i-u_i\big)\ \varphi_0(2^{-2j}t-v).
```
Then η<sub>T</sub> ≥ 0, ∑<sub>T∈𝒫(τ)</sub> η<sub>T</sub> = 1, and $`\eta_T(X)\le C_Ke^{-K|X-X_T|_\tau^{1/2}}`$ for every K. For X ∈ ℝ<sup>n</sup>, ρ ≥ 1
```math
\#\{T\in𝒫(\tau):|X-X_T|_\tau\le\rho\}\le C\rho^n,\qquad\sum_{T\in𝒫(\tau)}e^{-|X-X_T|_\tau^{1/2}}\le C .\qquad(2.3)
```
If supp Ĥ ⊂ Θ<sub>a</sub>(τ), then $`\mathrm{supp}\widehat{H\eta_T}\subset\Theta_{a+b+2ab+b^2}(\tau)`$ with a constant b = b(d). In fact the frequencies (ω,σ) of η<sub>T</sub> satisfy |ω| ≤ b2<sup>−j</sup>, |σ−2c<sub>τ</sub>·ω| ≤ b2<sup>−2j</sup>, and
$`(\eta+\sigma)-|\xi+\omega|^2=(\eta-|\xi|^2)+(\sigma-2c_\tau\cdot\omega)-2(\xi-c_\tau)\cdot\omega-|\omega|^2`$.

**2.6 From the restricted to the strong inequality.**

**Lemma 2.3.** *Let q > 1, A ≥ 1. For all J ≥ 0 and all J-families with constant A*
```math
\Big\|\sum_\theta f_\theta\Big\|_{2q}^2\le C_{q,A}(1+J)^{C_q}K_q(J)^{1/q}\sum_\theta\|f_\theta\|_{2q}^2 .
```

*Proof.* Let V = 2<sup>J(d+2)</sup>. Let B be a cube of side 2<sup>2J</sup> with centre X<sub>B</sub>, $`\zeta_B(X)=(1+2^{-2J}|X-X_B|)^{-n-1}`$, a<sub>θ</sub> = ‖f<sub>θ</sub> ζ<sub>B</sub>‖<sub>2q</sub><sup>2</sup>. We claim
```math
\int_B\Big|\sum f_\theta\Big|^{2q}\le C(1+J)^CK_q(J)\Big(\sum_\theta a_\theta\Big)^q.\qquad(2.4)
```
Summing over a tiling by cubes B and using Minkowski's inequality in ℓ<sup>q</sup> and ∑<sub>B</sub> ζ<sub>B</sub><sup>2q</sup> ≤ C we get the lemma. In the proof of (2.4) let ∑a<sub>θ</sub> = 1. For T ∈ 𝒫(θ) let $`h_T=\sup_X|f_\theta(X)|^2e^{-K_1|X-X_T|_\theta^{1/2}}`$, with a constant K<sub>1</sub>, and $`D_T=1+2^{-2J}|X_T-X_B|`$. By 2.3(ii) with r = 2q
```math
h_T^qV\le C\int|f_\theta(Y)|^{2q}e^{-K_1q|Y-X_T|_\theta^{1/2}}dY .
```
By 2.3(v) $`\zeta_B(Y)^{-1}\le CD_T^{n+1}(1+|Y-X_T|_\theta)^{n+1}`$. So, if K<sub>1</sub> is large enough, (2.3) gives for every D ≥ 1
```math
\sum_{T:\,D_T\le D}h_T^qV\le C D^{2q(n+1)}a_\theta^q .\qquad(2.5)
```
*Far planks.* Let D<sub>0</sub> = C<sub>1</sub>(1+J)<sup>2</sup>. If D<sub>T</sub> > D<sub>0</sub> and X ∈ B, then $`|X-X_T|_\theta\ge c2^{-2J}|X-X_T|\ge c'D_T`$, and $`|f_\theta\eta_T|^2\le h_Te^{K_1|X-X_T|_\theta^{1/2}}\eta_T^2\le C_Kh_Te^{-KD_T^{1/2}}`$ on B for every K. There are at most C2<sup>Jn</sup> D<sup>n</sup> planks with D<sub>T</sub> ≤ D. Hence on B
```math
\sum_\theta\sum_{D_T>D_0}|f_\theta\eta_T|\le C\sum_\theta a_\theta^{1/2}V^{-1/2q}\sum_{D=2^i\ge D_0}2^{Jn}D^{n+(n+1)}e^{-\frac K2(D/2)^{1/2}}\le V^{-1/2q}2^{-2nJ}
```
if C<sub>1</sub> is large (use $`\sum a_\theta^{1/2}\le2^{Jd/2}`$ and $`D_0^{1/2}\ge C_1^{1/2}(1+J)`$). The integral of the 2q-th power of this over B is ≤ |B|V<sup>−1</sup> 2<sup>−4nqJ</sup> ≤ 1.

*Near planks.* Put Λ<sub>0</sub> = D<sub>0</sub><sup>2(n+1)</sup>. For k ≥ 0 let 𝒯<sub>θ</sub><sup>k</sup> be the set of the T ∈ 𝒫(θ) with D<sub>T</sub> ≤ D<sub>0</sub> and $`2^{-k-1}<h_TV^{1/q}/(C\Lambda_0a_\theta)\le2^{-k}`$. By (2.5) all near planks with h<sub>T</sub> > 0 are in one of these classes, and #𝒯<sub>θ</sub><sup>k</sup> ≤ C2<sup>kq</sup>. Let $`f_\theta^k=\sum_{T\in𝒯_\theta^k}f_\theta\eta_T`$, F<sup>k</sup> = ∑<sub>θ</sub> f<sup>k</sup><sub>θ</sub>. Since $`|f_\theta\eta_T|\le h_T^{1/2}e^{\frac{K_1}2|X-X_T|_\theta^{1/2}}\eta_T`$, (2.3) gives
```math
|f_\theta^k|^2\le C2^{-k}\Lambda_0V^{-1/q}a_\theta,\qquad\|f_\theta^k\|_2^2\le C2^{-k}\Lambda_0V^{-1/q}a_\theta\,V2^{kq}.
```
The f<sub>θ</sub><sup>k</sup> form a J-family with constant A′(A,n). By (2.2) and Lemma 2.2, $`|\{|F^k|>\lambda\}|\le CK_q(J)\Lambda_0^q\lambda^{-2q}`$, because $`2^{-k(q-1)}V^{-(q-1)/q}\,2^{-k}V^{-1/q}V2^{kq}=1`$. Moreover $`|F^k|\le\lambda_1:=C2^{Jd/2-k/2}\Lambda_0^{1/2}V^{-1/2q}`$ by Cauchy-Schwarz. Let k<sub>1</sub> = C<sub>2</sub>(1+J). For large C<sub>2</sub> we have
$`\sum_{k\ge k_1}|F^k|\le V^{-1/2q}2^{-2nJ}`$, and the integral of its 2q-th power over B is at most 1. For k < k<sub>1</sub> let $`\lambda_0=V^{-1/2q}2^{-nJ/q}`$, so λ<sub>0</sub><sup>2q</sup>|B| ≤ 1. Then
```math
\int_B|F^k|^{2q}\le\lambda_0^{2q}|B|+2q\int_{\lambda_0}^{\lambda_1}\lambda^{2q-1}|\{|F^k|>\lambda\}|\,d\lambda\le1+CK_q(J)\Lambda_0^q(1+J).
```
There are k<sub>1</sub> such functions; the triangle inequality in L<sup>2q</sup>(B) gives (2.4). □

**2.7 Refined decoupling.** For functions G<sub>τ</sub>, τ ∈ 𝒟<sub>j</sub>, with supp Ĝ<sub>τ</sub> ⊂ Θ<sub>A<sub>\*</sub></sub>(τ) let G = ∑<sub>τ</sub> G<sub>τ</sub> and $`S^2=\sum_\tau|G_\tau|^2*w_\tau`$. If not all G<sub>τ</sub> vanish, S > 0 everywhere.

**Proposition 2.4.** *Let q > 1. For all j ≥ 0 and all G<sub>τ</sub> as above*
```math
\int_{ℝ^n}|G|^{2q}S^{-(2q-2)}\,dX\le𝔇_q(j)\sum_{\tau\in𝒟_j}\|G_\tau\|_2^2,\qquad(2.6)
```
*where 𝔇<sub>q</sub>(0), 𝔇<sub>q</sub>(1) ≤ C<sub>q</sub> and $`𝔇_q(j)\le C_q(1+j)^{C_q}K_q(\lceil j/2\rceil)\,𝔇_q(j-\lceil j/2\rceil)`$ for j ≥ 2.*

This is refined decoupling in a form with the square function as a weight; for the credits see 13.3 [editor, A 4]. The proof is that of [R, Part II, Proposition 3.1]; we repeat it, since the weights are different.

*Proof.* Let 𝔇(j) be the best constant in (2.6). By Cauchy-Schwarz and 2.3(ii) |G|<sup>2</sup> ≤ C2<sup>jd</sup> S<sup>2</sup>, so $`|G|^{2q}S^{-(2q-2)}\le(C2^{jd})^{q-1}|G|^2`$; hence 𝔇(j) < ∞, and 𝔇(0), 𝔇(1) ≤ C. Let j ≥ 2, i = ⌈j/2⌉, $`\lambda=2^{2i}\in\{2^j,2^{j+1}\}`$.
For κ ∈ 𝒟<sub>i</sub> put G<sub>κ</sub> = ∑<sub>τ⊂κ</sub> G<sub>τ</sub>, $`S_\kappa^2=\sum_{\tau\subset\kappa}|G_\tau|^2*w_\tau`$ (sums over τ ∈ 𝒟<sub>j</sub>). We omit the κ for which all G<sub>τ</sub>, τ ⊂ κ, vanish. Tile ℝ<sup>n</sup> by cubes B of side λ with centres X<sub>B</sub>, h<sub>B</sub>(Y) = λ<sup>−1</sup>|Y−X<sub>B</sub>|. Since $`|Z|_\tau\le C2^{-j}|Z|\le C'\lambda^{-1}|Z|`$, 2.3(i) gives
```math
e^{-Ch_B(Y)^{1/2}}S_\kappa(X_B)^2\le S_\kappa(Y)^2\le e^{Ch_B(Y)^{1/2}}S_\kappa(X_B)^2,\qquad(2.7)
```
and the same for S. Let ψ<sub>B</sub>(X) = ψ(λ<sup>−1</sup>(X−X<sub>B</sub>)) with ψ from Lemma 2.1(c). The Fourier support of G<sub>κ</sub> ψ<sub>B</sub> lies in the 2<sup>−2i</sup>-neighbourhood of Θ<sub>A<sub>\*</sub>+√d</sub>(κ), so in Θ<sub>A′</sub>(κ) with A′ = A′(n). By Lemma 2.3 for i-families, with 𝔏 = C(1+i)<sup>C</sup> K<sub>q</sub>(i),
```math
\int_B|G|^{2q}\le𝔏\Big(\sum_\kappa a_\kappa^{1/q}\Big)^q,\qquad a_\kappa=\int|G_\kappa\psi_B|^{2q}.
```
Write s<sub>κ</sub> = S<sub>κ</sub>(X<sub>B</sub>), a<sub>κ</sub> = s<sub>κ</sub><sup>2q−2</sup> b<sub>κ</sub>. By Hölder's inequality with the exponents $`\frac q{q-1}`$ and q, $`(\sum_\kappa a_\kappa^{1/q})^q\le(\sum_\kappa s_\kappa^2)^{q-1}\sum_\kappa b_\kappa=S(X_B)^{2q-2}\sum_\kappa b_\kappa`$. On B we have $`S^{-(2q-2)}\le CS(X_B)^{-(2q-2)}`$, and by (2.7) and since ψ is fast
```math
b_\kappa=s_\kappa^{-(2q-2)}\int|G_\kappa\psi_B|^{2q}\le C\int|G_\kappa|^{2q}S_\kappa^{-(2q-2)}e^{-h_B^{1/2}} .
```
Summation over B gives $`\int|G|^{2q}S^{-(2q-2)}\le C𝔏\sum_\kappa\int|G_\kappa|^{2q}S_\kappa^{-(2q-2)}`$. For fixed κ the transformation 2.2 maps (G<sub>τ</sub>)<sub>τ⊂κ</sub> to a family of the same type indexed by 𝒟<sub>j−i</sub>, and S<sub>κ</sub> to the function S of the new family, by 2.3(iii). Therefore
$`\int|G_\kappa|^{2q}S_\kappa^{-(2q-2)}\le𝔇(j-i)\sum_{\tau\subset\kappa}\|G_\tau\|_2^2`$. □

**2.8 Good exponents.** We call q ≥ 1 *good* if there is A with log K<sub>q</sub>(J) ≤ A(log(3+J))<sup>A</sup> for all J ≥ 0. The exponent 1 is good. If q is good and 1 ≤ q′ < q, then q′ is good: for α ≥ 1 use α<sup>2q′</sup> ≤ α<sup>2q</sup>, and for α < 1 use α<sup>2q′</sup> ≤ α<sup>2</sup> and Chebyshev's inequality. Let
```math
q_*=\sup\{q:\ q\text{ is good}\}.
```
If 1 < q < q<sub>\*</sub>, then 𝔇<sub>q</sub>(j) ≤ exp(C(log(3+j))<sup>C</sup>) by Proposition 2.4, because the recursion ends after at most 1 + log<sub>2</sub> j steps; and by Lemma 2.3 the inequality (1.2) holds for p = 2q. For p = 2 it is Plancherel's theorem. So **Theorem L is equivalent to q<sub>\*</sub> ≥ q(n)** (one direction is all we need).

Conversely, if $`\|\sum f_\theta\|_{2q}\le D(\sum\|f_\theta\|_{2q}^2)^{1/2}`$ for all J-families, then K<sub>q</sub>(J) ≤ max(1,D<sup>2q</sup>), because $`\|f_\theta\|_{2q}^2\le(m_\theta^{q-1}\|f_\theta\|_2^2)^{1/q}`$ and by Hölder's inequality $`(\sum_\theta\|f_\theta\|_{2q}^2)^q\le(\sum m_\theta)^{q-1}\sum\|f_\theta\|_2^2`$. So [R, Part I, Theorem 1] gives
```math
q_*\ge\frac{n-1}{n-2}>1 .\qquad(2.8)
```

## 3. Flat pieces of a function

**3.1 The constants A<sub>\*</sub> and C<sub>0</sub>.** Let b = b(d) be the constant of 2.5, a<sub>0</sub> = 1+√d, $`A_*=a_0+b+2a_0b+b^2`$, and let C<sub>0</sub> ∈ ℕ with $`2^{C_0}\ge\max(A_*,16C_d)`$, where C<sub>d</sub> is the constant in 2.3(iv). *All levels below are multiples of C<sub>0</sub>.* Let Q ∈ 𝒟<sub>j</sub>, and let G<sub>Q′</sub>, Q′ ⊂ Q, Q′ ∈ 𝒟<sub>j′</sub>, j′ ≥ j+C<sub>0</sub>, have Fourier support in Θ<sub>A<sub>\*</sub></sub>(Q′). Then
```math
\mathrm{supp}\widehat{\textstyle\sum_{Q'}G_{Q'}}\subset\Theta_{a_0}(Q),\qquad\mathrm{supp}\big(\textstyle\sum_{Q'}G_{Q'}\,\eta_T\big)^{\wedge}\subset\Theta_{A_*}(Q)\quad(T\in𝒫(Q)).\qquad(3.1)
```
The first relation holds because $`A_*2^{-j'}+\frac{\sqrt d}2\,2^{-j}\le a_02^{-j}`$ and A<sub>\*</sub> 2<sup>−2j′</sup> ≤ 2<sup>−2j</sup>; the second is 2.5. So the constant A<sub>\*</sub> does not grow when we repeat this step.

**3.2 Flat pieces.** Let τ ∈ 𝒟<sub>j</sub>, m > 0, and let H be a Schwartz function with supp Ĥ ⊂ Θ<sub>a<sub>0</sub></sub>(τ). For T ∈ 𝒫(τ) let
```math
h_T(H)=\max_X|H(X)|^2e^{-4|X-X_T|_\tau^{1/2}},\qquad 𝒯_k(H)=\{T\in𝒫(\tau):2^km\le h_T(H)<2^{k+1}m\}\quad(k\inℤ).
```
So 𝒯<sub>k</sub>(H) depends also on m. If H ≢ 0 every T is in one of these sets. For 𝒯 ⊂ 𝒫(τ) let H<sub>𝒯</sub> = ∑<sub>T∈𝒯</sub> Hη<sub>T</sub>.

**Lemma 3.1.** *Let 𝒯 ⊂ 𝒯<sub>k</sub>(H).*

*(a) |H<sub>𝒯</sub>| ≤ |H|, and for every K: $`|H_{𝒯}(X)|^2\le C_K2^km\sum_{T\in𝒯}e^{-K|X-X_T|_\tau^{1/2}}`$. So |H<sub>𝒯</sub>|<sup>2</sup> ≤ C2<sup>k</sup> m, $`\|H_{𝒯}\|_2^2\le C2^km|T|\,\#𝒯`$.*

*(b) For T ∈ 𝒯<sub>k</sub>(H) there is a point Y<sub>T</sub> such that, with r<sub>T</sub> = |Y<sub>T</sub>−X<sub>T</sub>|<sub>τ</sub> and* $`B_T=\{Y:|Y-Y_T|_\tau\le c_0\}`$
```math
|H(Y)|^2\ge\tfrac14\,2^km\,e^{4r_T^{1/2}}\qquad(Y\in B_T).
```
*Here c<sub>0</sub> = c<sub>0</sub>(n) ∈ (0,1), so |B<sub>T</sub>| = c|T|. Moreover $`\sum_{T\in𝒫(\tau)}e^{-r_T^{1/2}}1_{B_T}\le C`$.*

*(c) Let q ≥ 1, R > 0. If |{|H|<sup>2</sup> > λm}| ≤ Rλ<sup>−q</sup> for all λ > 0, then $`|T|\,\#𝒯_k(H)\le C_qR2^{-kq}`$. In particular $`2^km|T|\,\#𝒯_k(H)\le C\|H\|_2^2`$.*

*Proof.* (a) The first statement holds because 0 ≤ ∑<sub>𝒯</sub> η<sub>T</sub> ≤ 1. By the definition of h<sub>T</sub>, $`|H\eta_T|\le(2^{k+1}m)^{1/2}e^{2|X-X_T|_\tau^{1/2}}\eta_T`$. Sum over T, use the Cauchy-Schwarz inequality with the weights $`e^{\mp K|X-X_T|_\tau^{1/2}}`$, the decay of η<sub>T</sub>, and (2.3).

(b) Let Y<sub>T</sub> be a point where the maximum h<sub>T</sub> is attained. Then $`|H(Y_T)|^2=h_Te^{4r_T^{1/2}}`$, and by subadditivity $`|H(X)|^2\le h_Te^{4|X-X_T|_\tau^{1/2}}\le|H(Y_T)|^2e^{4|X-Y_T|_\tau^{1/2}}`$ for all X. In the coordinates $`y=(2^{-j}(x+2tc_\tau),2^{-2j}t)`$ the function $`u=e^{-i(c_\tau\cdot x+|c_\tau|^2t)}H`$ satisfies u = u\*φ with a fixed fast function φ, see 2.3(ii). So $`|\nabla_yu|\le\int|u(y-z)||\nabla\varphi(z)|dz\le C|H(Y_T)|`$ at the points with distance ≤ 1 from Y<sub>T</sub>, and |H| ≥ ½|H(Y<sub>T</sub>)| on B<sub>T</sub> if c<sub>0</sub> is small. For the last statement: if Y ∈ B<sub>T</sub> and ρ−1 ≤ r<sub>T</sub> ≤ 2ρ, then |Y−X<sub>T</sub>|<sub>τ</sub> ≤ 2ρ+1, and by (2.3) there are at most Cρ<sup>n</sup> such T.

(c) Let 𝒯<sup>i</sup> be the set of the T ∈ 𝒯<sub>k</sub>(H) with 2<sup>i</sup> ≤ 1+r<sub>T</sub> < 2<sup>i+1</sup>, i ≥ 0. The sets B<sub>T</sub>, T ∈ 𝒯<sup>i</sup>, have overlap ≤ C2<sup>in</sup>, and they are contained in $`\{|H|^2\ge\frac14 2^kme^{4(2^i-1)^{1/2}}\}`$. So $`|T|\#𝒯^i\le C2^{in}R\,2^{-kq}4^q e^{-4q(2^i-1)^{1/2}}`$ (up to a factor 2). Sum over i. For the last statement take q = 1, R = ‖H‖<sub>2</sub><sup>2</sup>/m. □

## 4. Trees

**4.1 Exponents.** We prove Theorem L by contradiction. Suppose that (H) holds and q<sub>\*</sub> < q(n). For ε ∈ (0,ε<sub>0</sub>) let
```math
q_-=q_*-\varepsilon,\qquad q_+=q_*+\varepsilon ,
```
where ε<sub>0</sub> is so small that q<sub>−</sub> − 1 ≥ ¾(q<sub>\*</sub> − 1) [editor, A 2] and q<sub>−</sub> < q<sub>+</sub> < 2 (note q<sub>\*</sub> < q(n) ≤ 5/3). *From now on C, c depend only on n and q<sub>\*</sub>, if nothing else is said. In particular they do not depend on ε.* Constants that depend on ε will occur only in the number L<sub>0</sub> below.

The exponent q<sub>−</sub> is good. So there is A<sub>ε</sub> such that for J ≥ 0
```math
L_0(J):=\log_2\Big((3+J)^{C_\sharp}\max_{0\le j\le J}K_{q_-}(j)\cdot\max\big(1,\max_{0\le j\le J}𝔇_{q_-}(j)\big)\cdot\max\big(1,\max_{0\le j\le J}𝔇'_{𝗊'}(j)\big)\Big)\le A_\varepsilon(\log(3+J))^{A_\varepsilon}.\qquad(4.1)
```
Here C<sub>♯</sub> is a large constant which depends only on n, q<sub>\*</sub> and on the parameters that are fixed in Section 12 before C<sub>♯</sub> (not on ε and J), and 𝔇′<sub>𝗊′</sub> is the constant in the (n−1)-dimensional inequality (6.1), which is quasi-polylogarithmic by (H). [editor, B 2; new are the two maxima with 1. Now every factor in (4.1) is at least 1, so each of them is at most 2<sup>L<sub>0</sub>(J)</sup>, as it is used later.]

The exponent q<sub>+</sub> is not good. Since K<sub>q<sub>+</sub></sub>(J) is finite for every J, there are for every ν ≥ 1 arbitrarily large J with $`\log_2K_{q_+}(J)\ge(\log(3+J))^\nu`$. We may assume J ∈ C<sub>0</sub>ℤ: if J′ = C<sub>0</sub>⌊J/C<sub>0</sub>⌋, the sums of the f<sub>θ</sub> over the θ contained in the cubes Q ∈ 𝒟<sub>J′</sub> form a J′-family with a constant A(n), $`\|\sum_{\theta\subset Q}f_\theta\|_\infty^2\le2^{dC_0}m_Q`$, and so $`K_{q_+}(J)\le CK_{q_+}(J')`$.

*Choice of the family.* For such a J let (f<sub>θ</sub>), (m<sub>θ</sub>), α be such that ‖f<sub>θ</sub>‖<sub>∞</sub><sup>2</sup> ≤ m<sub>θ</sub>, ∑m<sub>θ</sub> ≤ 1, E := ∑‖f<sub>θ</sub>‖<sub>2</sub><sup>2</sup> > 0, and with F = ∑f<sub>θ</sub>, 𝖷 = {|F| > α}
```math
\alpha^{2q_+}|𝖷|\ge\tfrac12K_{q_+}(J)E.\qquad(4.2)
```
Since α<sup>2</sup>|𝖷| ≤ ‖F‖<sub>2</sub><sup>2</sup> ≤ CE, we get $`\alpha^{2q_+-2}\ge cK_{q_+}(J)`$. Put
```math
k_0=2\log_2\alpha .
```
Then k<sub>0</sub> ≥ c(log(3+J))<sup>ν</sup>. Because ν is arbitrary, we can (and will) take J so large that
```math
(\log(3+J))^{6}\,L_0(J)\le\varepsilon^2k_0 ,\qquad k_0\ge\varepsilon^{-2}C_\sharp.\qquad(4.3)
```
So all powers of J and all quasi-polylogarithmic factors, taken C(log J)<sup>5</sup> times, are smaller than 2<sup>εk<sub>0</sub></sup>. Trivially k<sub>0</sub> ≤ dJ. So the second inequality in (4.3) gives J ≥ C<sub>♯</sub>/(dε<sup>2</sup>), and all conditions "J large, depending on n, q<sub>\*</sub>, η, ρ<sub>0</sub>, R<sub>1</sub>" hold if C<sub>♯</sub> is large [editor, A 3]. For a cube Q in some 𝒟<sub>j</sub>, j ≤ J, let m<sub>Q</sub> = ∑<sub>θ⊂Q</sub> m<sub>θ</sub>. *Cubes with m<sub>Q</sub> = 0 are omitted everywhere.*

**4.2 Definition of a tree.** A *level set* is a set 𝒢 with {0,J} ⊂ 𝒢 ⊂ [0,J]∩C<sub>0</sub>ℤ. For y ∈ 𝒢 let y<sup>+</sup> be the next larger element (if y < J) and y<sup>−</sup> the next smaller one (if y > 0). A *slab of width w* is a set $`\mathrm V=\{\xi\inℝ^d:|\xi\cdot e-s|\le w\}`$, |e| = 1, s ∈ ℝ. We say that a cube lies in a slab if its centre does. Let C<sub>s</sub> = 2√d.

A *tree* 𝔗 on 𝒢 consists of numbers k(y) ∈ ℤ (y ∈ 𝒢) and σ(y) ∈ {0,1,2,…} (0 < y ∈ 𝒢), sets 𝒜<sub>y</sub> ⊂ 𝒟<sub>y</sub>, sets 𝒯(Q) ⊂ 𝒫(Q) for Q ∈ 𝒜<sub>y</sub>, y < J, and functions G<sub>Q</sub> for Q ∈ 𝒜<sub>y</sub>, such that:

* (T0) k(J) = 0, and G<sub>θ</sub> = f<sub>θ</sub> for θ ∈ 𝒜<sub>J</sub>.
* (T1) If y < J, Q ∈ 𝒜<sub>y</sub>, then $`G_Q=\sum_{T\in𝒯(Q)}F_Q\eta_T`$, where $`F_Q=\sum_{Q'\in𝒜_{y^+},Q'\subset Q}G_{Q'}`$, and 𝒯(Q) is a non-empty finite subset of 𝒯<sub>k(y)</sub>(F<sub>Q</sub>), taken with m = m<sub>Q</sub>.
* (T2) Let y > 0, P ∈ 𝒟<sub>y<sup>−</sup></sub>. The set {Q ∈ 𝒜<sub>y</sub>: Q ⊂ P} is a union of at most 2<sup>σ(y)+1</sup> disjoint sets each of which is contained in a slab of width C<sub>s</sub> 2<sup>−y</sup> and has a mass ≤ 2<sup>−σ(y)</sup> m<sub>P</sub>. For every slab $`\mathrm V`$ of width C<sub>s</sub> 2<sup>−y</sup>: $`\sum\{m_Q:Q\in𝒜_y,Q\subset P,Q\text{ in }\mathrm V\}\le2^{-\sigma(y)}m_P`$.
* (T3) 𝒜<sub>0</sub> = {[0,1)<sup>d</sup>}.

The function G<sub>top</sub> = G<sub>[0,1)<sup>d</sup></sub> is called the top function. By (3.1) all G<sub>Q</sub>, Q ∈ 𝒜<sub>y</sub>, have Fourier support in Θ<sub>A<sub>\*</sub></sub>(Q), all F<sub>Q</sub> in Θ<sub>a<sub>0</sub></sub>(Q). By (T1) and Lemma 3.1(a), and by |f<sub>θ</sub>|<sup>2</sup> ≤ m<sub>θ</sub>,
```math
|G_Q|^2\le C2^{k(y)}m_Q,\qquad|G_Q|\le|F_Q|\le\sum_{\theta\subset Q}|f_\theta|\le2^{dJ/2}m_Q^{1/2}\qquad(Q\in𝒜_y).\qquad(4.4)
```
*Energies:* e(θ) = ‖f<sub>θ</sub>‖<sub>2</sub><sup>2</sup> for θ ∈ 𝒜<sub>J</sub>, and
```math
e(Q)=2^{k(y)}m_Q|T|\,\#𝒯(Q)\quad(Q\in𝒜_y,\ y< J,\ |T|=2^{y(d+2)}),\qquad e(y)=\sum_{Q\in𝒜_y}e(Q).
```
By Lemma 3.1(a) ‖G<sub>Q</sub>‖<sub>2</sub><sup>2</sup> ≤ Ce(Q).

**Lemma 4.1 (one step).** *Let y ∈ 𝒢, y < J, Q ∈ 𝒜<sub>y</sub>, h = k(y)−k(y<sup>+</sup>). Then*
```math
e(Q)\le\min\big(CK_{q_-}(y^+-y)\,2^{-h(q_--1)},\ C\big)\sum_{Q'\in𝒜_{y^+},\,Q'\subset Q}e(Q').
```
*Proof.* The transformation 2.2 maps (G<sub>Q′</sub>)<sub>Q′⊂Q</sub> to a (y<sup>+</sup> − y)-family. $`|G_{Q'}|^2\le C2^{k(y^+)}m_{Q'}`$, and ∑<sub>Q′⊂Q</sub> m<sub>Q′</sub> ≤ m<sub>Q</sub>. By (2.2)
```math
|\{|F_Q|^2>\lambda m_Q\}|\le K_{q_-}(y^+-y)(\lambda m_Q)^{-q_-}(C2^{k(y^+)}m_Q)^{q_--1}\sum_{Q'}\|G_{Q'}\|_2^2 .
```
Lemma 3.1(c) gives $`|T|\#𝒯(Q)\le CK_{q_-}2^{-k(y)q_-+k(y^+)(q_--1)}m_Q^{-1}\sum_{Q'}\|G_{Q'}\|_2^2`$. Multiply by 2<sup>k(y)</sup> m<sub>Q</sub>. The second bound follows from the last statement of Lemma 3.1(c) and $`\|F_Q\|_2^2\le C\sum\|G_{Q'}\|_2^2`$ (Plancherel; the regions Θ<sub>A<sub>\*</sub></sub>(Q′) have bounded overlap). □

**4.3 Construction and refinement.**

**Lemma 4.2.** *There is C<sub>1</sub> = C<sub>1</sub>(n) with the following properties. Let N ≥ 1 with (C<sub>1</sub>J)<sup>2N</sup> ≤ 2<sup>J/4</sup>, J ≥ C<sub>1</sub>.*

*(I) Let 𝒢 be a level set with #𝒢 ≤ N, β ≥ 1, and X ⊂ {|F| > β} a measurable set, 0 < |X| < ∞. There are a tree on 𝒢 and a measurable set X′ ⊂ X such that $`|G_{top}|>(C_1J)^{-2N}\beta`$ on X′ and |X′| ≥ (C<sub>1</sub>J)<sup>−2N</sup>|X|.*

*(II) Let 𝔗 be a tree on 𝒢, |G<sub>top</sub>| > β on the measurable set X, 0 < |X| < ∞, β ≥ 2<sup>−J/4</sup>. Let 0 < z ∈ 𝒢, and let 𝒢′ ⊃ 𝒢 be a level set with 𝒢′∖𝒢 ⊂ (0,z), #𝒢′ ≤ N. There are a tree 𝔗′ on 𝒢′ (its data are written with a prime) and a measurable set X′ ⊂ X with $`|G'_{top}|>(C_1J)^{-2N}\beta`$ on X′, |X′| ≥ (C<sub>1</sub>J)<sup>−2N</sup>|X|, and*

* *(i) k′(y) = k(y) for y ∈ 𝒢, y ≥ z; 𝒜′<sub>y</sub> = 𝒜<sub>y</sub> for y > z, 𝒜′<sub>z</sub> ⊂ 𝒜<sub>z</sub>; for these y and Q ∈ 𝒜′<sub>y</sub>: 𝒯′(Q) = 𝒯(Q), G′<sub>Q</sub> = G<sub>Q</sub>;*
* *(ii) 𝒜′<sub>y</sub> ⊂ 𝒜<sub>y</sub> and 𝒯′(Q) ⊂ 𝒯(Q) for y ∈ 𝒢, y < z, Q ∈ 𝒜′<sub>y</sub>.*

*Proof.* We prove both parts at the same time. In part (I) put z = J, 𝒜<sub>J</sub> = {θ: m<sub>θ</sub> > 0}, 𝒢′ = 𝒢, and G<sub>top</sub> = F. In part (II) we call the levels y ∈ 𝒢, y < z *old*; in part (I) there are no old levels. Let z = w<sub>0</sub> > w<sub>1</sub> > … > w<sub>r</sub> = 0 be the elements of 𝒢′ in [0,z]. For a family H = (H<sub>Q</sub>)<sub>Q∈𝒟<sub>w</sub></sub> of functions let (𝒞<sub>w</sub> H)<sub>Q</sub> = H<sub>Q</sub> if w is not old, and $`(𝒞_wH)_Q=1_{𝒜_w}(Q)\sum_{T\in𝒯(Q)}H_Q\eta_T`$ if w is old.
Let $`(ℰH)_Q=\sum_{Q'\subset Q}H_{Q'}`$; this maps families on 𝒟<sub>w<sub>i−1</sub></sub> to families on 𝒟<sub>w<sub>i</sub></sub>. All these maps are linear, and by (T1)
```math
G_{top}=𝒞_{w_r}ℰ\cdots𝒞_{w_1}ℰ\,(G_Q)_{Q\in𝒜_z} .
```
(At the new levels nothing is done, so the sums over the intermediate cubes are the sums in the definition of the old tree.) Let $`ℒ_i=𝒞_{w_r}ℰ\cdots𝒞_{w_{i+1}}ℰ`$, a map from families on 𝒟<sub>w<sub>i</sub></sub> to functions, ℒ<sub>r</sub> = id. Since 0 ≤ ∑η<sub>T</sub> ≤ 1,
```math
|ℒ_iH|\le\sum_{Q\in𝒟_{w_i}}|H_Q|.\qquad(4.5)
```
*Step i, 1 ≤ i ≤ r.* Suppose that we have a set 𝒜<sup>i−1</sup> ⊂ 𝒟<sub>w<sub>i−1</sub></sub>, functions G′<sub>Q</sub>, Q ∈ 𝒜<sup>i−1</sup>, a number k′(w<sub>i−1</sub>), a set X<sup>i−1</sup> and β<sub>i−1</sub> ≥ 2<sup>−J/2</sup> such that (4.4) holds for these functions and $`|ℒ_{i-1}(G'_Q)|>\beta_{i-1}`$ on X<sup>i−1</sup>. For i = 1 these are 𝒜<sub>z</sub>, G<sub>Q</sub>, k(z), X, β.

*Types.* Let P ∈ 𝒟<sub>w<sub>i</sub></sub> and $`𝒜^{i-1}(P)=\{Q\in𝒜^{i-1}:Q\subset P\}`$. Choose a slab of width C<sub>s</sub> 2<sup>−w<sub>i−1</sub></sup> for which the set 𝒱<sub>1</sub> of the Q ∈ 𝒜<sup>i−1</sup>(P) in it has maximal mass; then a slab for which the set 𝒱<sub>2</sub> of the Q ∈ 𝒜<sup>i−1</sup>(P)∖𝒱<sub>1</sub> in it has maximal mass, and so on, until all Q are used. The masses μ<sub>1</sub> ≥ μ<sub>2</sub> ≥ … of the disjoint sets 𝒱<sub>ν</sub> have a sum ≤ m<sub>P</sub>. For σ ≥ 0 let 𝒬<sub>P</sub><sup>σ</sup> be the union of the 𝒱<sub>ν</sub> with
$`2^{-\sigma-1}m_P<\mu_\nu\le2^{-\sigma}m_P`$. It is a union of at most 2<sup>σ+1</sup> of them. If ν<sub>0</sub> is the first index in this class, then 𝒬<sub>P</sub><sup>σ</sup> is contained in the set that is left before the choice of 𝒱<sub>ν<sub>0</sub></sub>, so every slab of width C<sub>s</sub> 2<sup>−w<sub>i−1</sub></sup> contains at most the mass μ<sub>ν<sub>0</sub></sub> ≤ 2<sup>−σ</sup> m<sub>P</sub> of 𝒬<sub>P</sub><sup>σ</sup>. So 𝒬<sub>P</sub><sup>σ</sup> has the properties in (T2).

*Heights.* Let $`F_P^\sigma=\sum_{Q\in𝒬_P^\sigma}G_Q'`$. For k ∈ ℤ let 𝒯<sup>σ,k</sup>(P) = 𝒯<sub>k</sub>(F<sub>P</sub><sup>σ</sup>) (with m = m<sub>P</sub>) if w<sub>i</sub> is not old, and $`𝒯^{\sigma,k}(P)=𝒯_k(F_P^\sigma)\cap𝒯(P)`$ if w<sub>i</sub> is old, where 𝒯(P) = ∅ for P ∉ 𝒜<sub>w<sub>i</sub></sub>. (If F<sup>σ</sup><sub>P</sub> = 0 all these sets are empty.) They are finite by Lemma 3.1(c). Let $`G_P^{\sigma,k}=\sum_{T\in𝒯^{\sigma,k}(P)}F^\sigma_P\eta_T`$. Then
```math
ℒ_{i-1}\big((G'_Q)_Q\big)=\sum_{\sigma\ge0}\sum_{k\inℤ}ℒ_i\big((G_P^{\sigma,k})_P\big).
```
We have $`h_T(F_P^\sigma)\le\sup|F_P^\sigma|^2\le2^{dJ}m_P`$ by (4.4), so G<sub>P</sub><sup>σ,k</sup> = 0 for k > dJ. Let C<sub>2</sub> = C<sub>2</sub>(n) be large. By (4.5) and Lemma 3.1(a) the contribution of the pairs with σ ≤ C<sub>2</sub>J, k < −C<sub>2</sub>J is at most $`(C_2J+1)\sum_{k<-C_2J}\sum_P(C2^km_P)^{1/2}\le C C_2J2^{dJ/2-C_2J/2}`$.
If Q ∈ 𝒬<sub>P</sub><sup>σ</sup> with σ > C<sub>2</sub>J, then m<sub>Q</sub> ≤ 2<sup>−C<sub>2</sub>J</sup>, so by (4.5) and (4.4) the contribution of all pairs with σ > C<sub>2</sub>J is at most $`\sum_Q2^{dJ/2}2^{-C_2J/2}\le2^{3dJ/2-C_2J/2}`$. Both together are at most 2<sup>−J</sup> ≤ ¼β<sub>i−1</sub>. At most ½(C<sub>1</sub>J)<sup>2</sup> pairs remain. So for every X ∈ X<sup>i−1</sup> there is one of them with
$`|ℒ_i((G_P^{\sigma,k})_P)(X)|>(C_1J)^{-2}\beta_{i-1}=:\beta_i`$, and there is a pair (σ,k) for which this holds on a set X<sup>i</sup> ⊂ X<sup>i−1</sup> with $`|X^i|\ge(C_1J)^{-2}|X^{i-1}|`$. For this pair we put
```math
\sigma'(w_{i-1})=\sigma,\quad𝒜'_{w_{i-1}}=\bigcup_P𝒬_P^\sigma,\quad k'(w_i)=k,\quad𝒜^i=\{P:𝒯^{\sigma,k}(P)\ne\emptyset\},\quad𝒯'(P)=𝒯^{\sigma,k}(P),\quad G'_P=G_P^{\sigma,k}.
```
(4.4) holds for the new functions, by Lemma 3.1(a) and since $`|G'_P|\le|F_P^\sigma|\le\sum_{Q\subset P}|G'_Q|`$. This ends step i.

After the step r we have a tree 𝔗′ on 𝒢′, if we take 𝒜′<sub>0</sub> = 𝒜<sup>r</sup> and keep everything at the levels > z. 𝒜<sup>r</sup> is not empty, because |X<sup>r</sup>| > 0. (i), (ii) and the bounds for G′<sub>top</sub> and X′ = X<sup>r</sup> are clear. □

**4.4 Admissible trees.** A tree on 𝒢 is called *admissible* if #𝒢 ≤ (log(3+J))<sup>3</sup> and if there is a measurable set 𝖷<sub>0</sub> ⊂ 𝖷 with
```math
|G_{top}|>2^{-\varepsilon k_0}\alpha\ \text{ on }𝖷_0,\qquad|𝖷_0|\ge2^{-\varepsilon k_0}|𝖷| .
```
For y ∈ 𝒢, y < J, let h(y) = k(y)−k(y<sup>+</sup>), h<sup>±</sup> = max(±h,0), and
```math
\ell(y)=\log_2\frac{e(y^+)}{e(y)}-(q_--1)h(y)^++L_0,\qquad\lambda(y)=\ell(y)+L_0+2h(y)^-+\varepsilon h(y)^+ .\qquad(4.6)
```
By Lemma 4.1 and (4.1) ℓ(y) ≥ 0 (if C<sub>♯</sub> is large). λ(y) is called the *loss* of the cell (y,y<sup>+</sup>], and h(y)<sup>+</sup> the *drop*. For y < z in 𝒢 let
```math
\lambda(y,z]=\sum_{w\in𝒢,\,y\le w< z}\lambda(w),\qquad D(y,z]=\sum_{w\in𝒢,\,y\le w< z}h(w)^+ .
```
For P ∈ 𝒜<sub>y</sub> and z ≥ y let the *lineage set* 𝒜<sub>z</sub>(P) be the set of the Q ∈ 𝒜<sub>z</sub> with Q ⊂ P such that for all w ∈ 𝒢∩(y,z) the cube of 𝒟<sub>w</sub> that contains Q belongs to 𝒜<sub>w</sub>, and $`e_z(P)=\sum_{Q\in𝒜_z(P)}e(Q)`$.

**Lemma 4.3.** *For every admissible tree, with constants C depending only on n, q<sub>\*</sub>:*

*(a) |k(0)−k<sub>0</sub>| ≤ Cεk<sub>0</sub>, and $`e(0)\ge2^{-(q_*-1)k_0-C\varepsilon k_0}E`$.*

*(b) ∑<sub>y\<J</sub> λ(y) ≤ Cεk<sub>0</sub>. Moreover k(y) ≥ k(z)−Cεk<sub>0</sub> for y < z in 𝒢, and $`-C\varepsilon k_0\le k(y)\le(1+C\varepsilon)k_0`$.*

*(c) For y < z in 𝒢 and P ∈ 𝒜<sub>y</sub>: $`\ e(P)\le2^{-(q_*-1)(k(y)-k(z))+\lambda(y,z]}e_z(P)`$, and $`e(y)\ge2^{-(q_*-1)(k(y)-k(z))-\lambda(y,z]}e(z)`$.*

*(d) k(y) ≤ k(z)+d(z−y)+C for y < z in 𝒢. If P ∈ 𝒜<sub>y</sub>, then $`|F_P|\le\sum_{Q\in𝒜_z(P)}|G_Q|`$.*

*Proof.* (d) The last inequality follows from |G<sub>Q</sub>| ≤ |F<sub>Q</sub>| by induction. So $`|F_P|^2\le C2^{k(z)}\big(\sum_{Q\in𝒜_z(P)}m_Q^{1/2}\big)^2\le C2^{k(z)}2^{d(z-y)}m_P`$, and $`2^{k(y)}m_P\le h_T(F_P)\le\sup|F_P|^2`$ for T ∈ 𝒯(P) ≠ ∅.

(a) On 𝖷<sub>0</sub>, $`2^{-2\varepsilon k_0}\alpha^2<|G_{top}|^2\le C2^{k(0)}`$, so k(0) ≥ (1−3ε)k<sub>0</sub>. By (4.2) $`e(0)\ge c\|G_{top}\|_2^2\ge c2^{-2\varepsilon k_0}\alpha^2|𝖷_0|\ge c2^{-3\varepsilon k_0}\alpha^{2-2q_+}E\ge2^{-(q_*-1)k_0-5\varepsilon k_0}E`$. On the other hand
Lemma 4.1 gives $`e(0)\le2^{L_0\#𝒢}2^{-(q_--1)(k(0)-k(J))}e(J)`$, and k(J) = 0, e(J) ≤ E, L<sub>0</sub>#𝒢 ≤ εk<sub>0</sub> by (4.3). So $`(q_--1)k(0)\le(q_*-1)k_0+6\varepsilon k_0`$, hence k(0) ≤ (1+Cε)k<sub>0</sub>.

(b) $`\sum_yh(y)^+=k(0)+\sum_yh(y)^-`$. Therefore
```math
\sum_y\ell(y)=\log_2\frac{e(J)}{e(0)}-(q_--1)\Big(k(0)+\sum_yh(y)^-\Big)+L_0(\#𝒢-1)\le C\varepsilon k_0-(q_--1)\sum_yh(y)^-,
```
by (a). As ℓ ≥ 0, both ∑h<sup>−</sup> and ∑ℓ are ≤ Cεk<sub>0</sub>; then ε ∑h<sup>+</sup> ≤ Cεk<sub>0</sub>, and L<sub>0</sub>#𝒢 ≤ εk<sub>0</sub>. The other statements follow from k(y)−k(z) ≥ −∑h<sup>−</sup>, k(J) = 0 and (a).

(c) By Lemma 4.1 $`e(P)\le2^{L_0-(q_--1)h(y)^+}\sum_{Q\in𝒜_{y^+},Q\subset P}e(Q)`$. Iterating, e(P) ≤ 2<sup>s</sup> e<sub>z</sub>(P) with $`s=\sum_{y\le w<z}(L_0-(q_--1)h(w)^+)`$. Since ∑h<sup>+</sup> ≥ k(y)−k(z) and $`(q_*-q_-)(k(y)-k(z))\le\varepsilon\sum h^+`$, we have $`s\le-(q_*-1)(k(y)-k(z))+\lambda(y,z]`$. For the second statement,
$`\log_2\frac{e(z)}{e(y)}=\sum_w\big(\ell(w)-L_0+(q_--1)h(w)^+\big)\le(q_--1)(k(y)-k(z))+\sum_w\big(\ell(w)+(q_--1)h(w)^-\big)`$ and $`(q_--1)(k(y)-k(z))\le(q_*-1)(k(y)-k(z))+\varepsilon\sum_wh(w)^-`$. □

**Lemma 4.4.** *Let 𝔗, 𝔗′ be admissible trees which are related as in Lemma 4.2(II). Then k′(y) ≥ k(y)−Cεk<sub>0</sub> for all y ∈ 𝒢.*

*Proof.* Let y < z. By (ii) e′(y) ≤ 2<sup>k′(y)−k(y)</sup> e(y). Lemma 4.3(b),(c) for 𝔗 gives $`e(y)\le2^{-(q_*-1)k(y)+C\varepsilon k_0}E`$, and for 𝔗′ it gives with (a) $`e'(y)\ge2^{(q_*-1)(k'(0)-k'(y))-C\varepsilon k_0}e'(0)\ge2^{-(q_*-1)k'(y)-C\varepsilon k_0}E`$. Hence q<sub>\*</sub>(k(y)−k′(y)) ≤ Cεk<sub>0</sub>. □

**4.5 A tree without jumps.** Let 0 < η < ¼, 0 < ρ<sub>0</sub> < ¼ be parameters (chosen in Section 12). C<sub>η</sub>, C<sub>η,ρ<sub>0</sub></sub> are constants that may depend on them. A *special set* is a finite set 𝒮 ⊂ (0,J]∩C<sub>0</sub>ℤ with J ∈ 𝒮. For p ∈ 𝒮 let w<sub>0</sub>(p) = p and
```math
w_{l+1}(p)=\max\big(0,\ w_l(p)-\max(C_0,\ C_0\lfloor\eta(p-w_l(p))/C_0\rfloor)\big)
```
until 0 is reached. Let seq(p) = {w<sub>l</sub>(p)}, and 𝒢(𝒮) = ⋃<sub>p∈𝒮</sub> seq(p). As long as η(p−w<sub>l</sub>) ≥ C<sub>0</sub>, $`p-w_{l+1}\ge(1+\frac\eta2)(p-w_l)`$ (or w<sub>l+1</sub> = 0). So # seq(p) ≤ C<sub>η</sub> log(3+J). Always
```math
w_l(p)-w_{l+1}(p)\le\max(C_0,\eta(p-w_l(p))).\qquad(4.7)
```
For y ∈ [0,J) let p<sup>+</sup>(y) = min{p ∈ 𝒮: p > y}, and let z(y) be the smallest element of seq(p<sup>+</sup>(y)) which is larger than y.

Let 𝔗 be a tree on 𝒢(𝒮). A *jump* is a pair (y,z), y ∈ 𝒢(𝒮), y < J, z = z(y), with
```math
k(y)>\max(2k(z),\rho_0k_0).
```

**Proposition 4.5.** *There are a special set 𝒮 with #𝒮 ≤ C<sub>η,ρ<sub>0</sub></sub> log(3+J) and an admissible tree on 𝒢(𝒮) without jumps, provided that ε ≤ cρ<sub>0</sub> and C<sub>♯</sub> is large enough, depending on η, ρ<sub>0</sub>.*

*Proof.* (1) *A jump of an admissible tree has length z−y ≥ cρ<sub>0</sub>k<sub>0</sub> > C<sub>0</sub>.* If k(z) ≥ 0, then k(y)−k(z) > ½ρ<sub>0</sub>k<sub>0</sub>, and this is also true for k(z) < 0. Use Lemma 4.3(d) and (4.3).

(2) *Construction.* Let 𝒮<sub>1</sub> = {J}, and let 𝔗<sub>1</sub> be the tree on 𝒢(𝒮<sub>1</sub>) given by Lemma 4.2(I) with β = α, X = 𝖷. Suppose that 𝒮<sub>i</sub>, 𝔗<sub>i</sub> are constructed. If 𝔗<sub>i</sub> has no jump, we stop. Otherwise let (y<sub>i</sub>,z<sub>i</sub>) be a jump for which z<sub>i</sub> is as large as possible. Let p<sub>i</sub> = p<sup>+</sup>(y<sub>i</sub>). Then z<sub>i</sub> < p<sub>i</sub>, because z<sub>i</sub> = p<sub>i</sub> would imply y<sub>i</sub> = p<sub>i</sub>−C<sub>0</sub> by (4.7) (all levels are multiples of C<sub>0</sub>), against (1). So z<sub>i</sub> ∉ 𝒮<sub>i</sub>.
Let 𝒮<sub>i+1</sub> = 𝒮<sub>i</sub>∪{z<sub>i</sub>}. Then $`𝒢(𝒮_{i+1})\setminus𝒢(𝒮_i)\subset(0,z_i)`$, and 𝔗<sub>i+1</sub> is the tree which Lemma 4.2(II) gives for 𝔗 = 𝔗<sub>i</sub>, z = z<sub>i</sub>, 𝒢′ = 𝒢(𝒮<sub>i+1</sub>), with the set X obtained in the previous step. We write k<sub>i</sub>(·) for the heights of 𝔗<sub>i</sub>.

We carry out at most M = ⌊(log(3+J))<sup>3/2</sup>⌋ steps [editor, A 3]. Then all level sets have at most (log(3+J))<sup>3</sup> elements (for large J), and the losses in all applications of Lemma 4.2 multiply to at most $`(C_1J)^{2(\log(3+J))^{9/2}}\le2^{\varepsilon k_0}`$, by (4.3). So all 𝔗<sub>i</sub> are admissible, and Lemmas 4.3 and 4.4 hold for them with the same constants. The count in (4) applies to these steps and shows that there are at most C<sub>η,ρ<sub>0</sub></sub> log(3+J) of them. For large J this is smaller than M; so the construction ends because there is no jump [editor, A 3].

(3) *Position of the next jump.* Let (y,z) be a jump of 𝔗<sub>i+1</sub>. If y ≥ z<sub>i</sub>, then y ∈ 𝒢(𝒮<sub>i</sub>), p<sup>+</sup>(y) and z(y) are the same for 𝒮<sub>i</sub> and 𝒮<sub>i+1</sub>, and the heights at y, z have not changed; so (y,z) is a jump of 𝔗<sub>i</sub> with z > z<sub>i</sub>, a contradiction. So y < z<sub>i</sub>, hence p<sup>+</sup>(y) ≤ z<sub>i</sub> and z ≤ z<sub>i</sub>. If z = z<sub>i</sub>, then p<sup>+</sup>(y) = z<sub>i</sub> and y = z<sub>i</sub>−C<sub>0</sub>, against (1). Therefore z<sub>i+1</sub> < z<sub>i</sub>. There are two cases.

(S) z<sub>i+1</sub> > y<sub>i</sub>. Since 𝒮<sub>i</sub> has no elements in (y<sub>i</sub>,p<sub>i</sub>), z<sub>i</sub> is the only element of 𝒮<sub>i+1</sub> in (y<sub>i</sub>,z<sub>i</sub>]. Since $`p^+(y_{i+1})\ge z_{i+1}>y_i`$, p<sup>+</sup>(y<sub>i+1</sub>) = z<sub>i</sub>. By (4.7) and (1), $`z_{i+1}-y_{i+1}\le\eta(z_i-z_{i+1})\le\eta(z_i-y_i)`$.

(D) z<sub>i+1</sub> ≤ y<sub>i</sub>. Then by Lemmas 4.3(b) and 4.4
$`k_{i+1}(z_{i+1})\ge k_{i+1}(y_i)-C\varepsilon k_0\ge k_i(y_i)-C\varepsilon k_0\ge\max(2k_i(z_i),\rho_0k_0)-C\varepsilon k_0`$.

(4) *Number of steps.* By (1), at most 1 + log<sub>1/η</sub> J consecutive steps are of the type (S). Let i<sub>1</sub> = 1, and let i<sub>2</sub> < i<sub>3</sub> < … be the numbers i+1 for the steps i → i+1 of type (D). Put $`\beta_r=k_{i_r}(z_{i_r})/k_0`$. For i<sub>r</sub> ≤ i < i<sub>r+1</sub> we have z<sub>i</sub> ≤ z<sub>i<sub>r</sub></sub>, and $`k_i(z_{i_r})=k_{i_r}(z_{i_r})`$, because the heights at levels ≥ z<sub>i′</sub> do not change in the step i′ → i′+1, and z<sub>i′</sub> ≤ z<sub>i<sub>r</sub></sub> for i′ ≥ i<sub>r</sub>. So $`k_i(z_i)\ge k_i(z_{i_r})-C\varepsilon k_0=(\beta_r-C\varepsilon)k_0`$ by Lemma 4.3(b) for 𝔗<sub>i</sub>. Take i = i<sub>r+1</sub>−1 and use (D):
```math
\beta_{r+1}\ge\max(2\beta_r,\rho_0)-C\varepsilon .
```
If Cε ≤ ¼ρ<sub>0</sub>, then β<sub>r</sub> ≥ ¾ρ<sub>0</sub> for r ≥ 2 and $`\beta_{r+1}\ge2\beta_r-\frac14\rho_0\ge\frac53\beta_r`$. Since β<sub>r</sub> ≤ 1+Cε, r ≤ C<sub>ρ<sub>0</sub></sub>. So there are at most C<sub>ρ<sub>0</sub></sub>(2 + log<sub>1/η</sub> J) steps. □

**Lemma 4.6.** *Let 𝔗 be the tree of Proposition 4.5. There are R<sub>0</sub> = R<sub>0</sub>(η) and ρ<sub>1</sub> = 2<sup>C/η</sup> ρ<sub>0</sub> with the following property. Let y ∈ 𝒢 = 𝒢(𝒮), y < J, r = p<sup>+</sup>(y)−y ≥ R<sub>0</sub> and k(y) ≥ ρ<sub>1</sub>k<sub>0</sub>. Then for w ∈ 𝒢∩[y,y+r/2\]: k(w) ≥ ½ρ<sub>0</sub>k<sub>0</sub> and w<sup>+</sup> − w ≤ ηr.*

*Proof.* Let p = p<sup>+</sup>(y), R<sub>0</sub> = 4C<sub>0</sub>/η. Let z<sub>1</sub> < z<sub>2</sub> < … < z<sub>s</sub> be the elements of seq(p) in (y,y+r/2] and z<sub>s+1</sub> ≤ p the next one. For z<sub>l</sub> with p−z<sub>l</sub> ≥ r/2 we have η(p−z<sub>l</sub>) ≥ C<sub>0</sub>; so $`p-z_{l-1}\ge(1+\frac\eta2)(p-z_l)`$ for 2 ≤ l ≤ s, hence s ≤ C/η. There are no special points in (y,p), so z(y) = z<sub>1</sub> and z(z<sub>l</sub>) = z<sub>l+1</sub>.
As there are no jumps, $`k(z_{l})\le\max(2k(z_{l+1}),\rho_0k_0)`$ for 0 ≤ l ≤ s, z<sub>0</sub> = y. If k(z<sub>l</sub>) < ρ<sub>0</sub>k<sub>0</sub> for some l ≤ s+1, we get $`k(y)\le2^l\rho_0k_0<2^{s+2}\rho_0k_0`$, a contradiction if ρ<sub>1</sub> = 2<sup>C/η</sup> ρ<sub>0</sub>. So k(z<sub>l</sub>) ≥ ρ<sub>0</sub>k<sub>0</sub> for all l ≤ s+1. For w ∈ 𝒢∩[y,y+r/2] let l be minimal with w ≤ z<sub>l</sub>; by Lemma 4.3(b) $`k(w)\ge k(z_l)-C\varepsilon k_0\ge\frac12\rho_0k_0`$. By (4.7) two neighbours w<sub>l+1</sub>(p) < w<sub>l</sub>(p) with w<sub>l</sub>(p) > y have a distance ≤ max(C<sub>0</sub>,ηr) = ηr, and 𝒢 ⊃ seq(p). □

From now on 𝔗 is a tree as in Proposition 4.5 and 𝒢 = 𝒢(𝒮).

## 5. Joint typicality of the square functions

For y < z in 𝒢 and P ∈ 𝒜<sub>y</sub> let
```math
S_z^2(P;X)=\sum_{Q\in𝒜_z(P)}|G_Q|^2*w_Q(X).
```
By (4.4), 2.3(i),(iv) and the choice of C<sub>0</sub>
```math
S_z^2(P;X)\le C2^{k(z)}m_P,\qquad S_z^2(P;X+Z)\le e^{\frac14|Z|_P^{1/2}}S_z^2(P;X).\qquad(5.1)
```
If y < w < z, then 𝒜<sub>z</sub>(P) is the disjoint union of the sets 𝒜<sub>z</sub>(Q), Q ∈ 𝒜<sub>w</sub>(P), so $`S_z^2(P;\cdot)=\sum_{Q\in𝒜_w(P)}S_z^2(Q;\cdot)`$ and $`e_z(P)=\sum_{Q\in𝒜_w(P)}e_z(Q)`$.

The first inequality in (5.1) is an equality up to a small loss for most planks:

**Proposition 5.1.** *Let θ<sub>\*</sub> = ¼(q<sub>\*</sub> − 1). For y < z in 𝒢, P ∈ 𝒜<sub>y</sub> and s ≥ 0*
```math
2^{k(y)}m_P|T|\,\#\{T\in𝒯(P):S_z^2(P;X_T)\le2^{-s}2^{k(z)}m_P\}\ \le\ 2^{-\theta_*s}\,2^{-(q_*-1)(k(y)-k(z))+\lambda(y,z]}\,e_z(P).
```

*Proof.* Let q = q<sub>−</sub>, let C<sub>3</sub> ≥ 1 be the constant in the first inequality in (5.1), and s<sub>0</sub> = −log<sub>2</sub> C<sub>3</sub> ≤ 0. Fix z. For y < z let 𝔅(y) be the smallest number such that for all P ∈ 𝒜<sub>y</sub> and all s ≥ s<sub>0</sub> the left-hand side is at most 𝔅(y)2<sup>−θ<sub>\*</sub> s</sup> e<sub>z</sub>(P). (For s = s<sub>0</sub> all T ∈ 𝒯(P) are counted.) We prove, with b = y<sup>+</sup>,
```math
𝔅(y)\le C𝔇_q(b-y)2^{-(q-1)h(y)}\cdot\begin{cases}1&(b=z),\\ 𝔅(b)&(b< z).\end{cases}\qquad(5.2)
```
Iteration gives $`𝔅(y)\le2^{\sum(L_0-(q_--1)h(w))}`$ (sum over the w ∈ 𝒢 with y ≤ w < z), and $`-(q_--1)(k(y)-k(z))\le-(q_*-1)(k(y)-k(z))+\varepsilon\sum h(w)^+`$. This is the claim.

*The case b = z.* Here S<sub>z</sub><sup>2</sup>(P; ·) is the function S<sup>2</sup> of 2.7 for $`F_P=\sum_{Q\in𝒜_z,Q\subset P}G_Q`$. After parabolic rescaling, (2.6) gives
```math
\int|F_P|^{2q}S_z(P;\cdot)^{-(2q-2)}\le𝔇_q(z-y)\sum_Q\|G_Q\|_2^2\le C𝔇_q(z-y)e_z(P).
```
Let T ∈ 𝒯(P), $`S_z^2(P;X_T)\le2^{-s}2^{k(z)}m_P`$, and let Y<sub>T</sub>, r<sub>T</sub>, B<sub>T</sub> be as in Lemma 3.1(b) (for H = F<sub>P</sub>). On B<sub>T</sub> we have $`|F_P|^2\ge\frac142^{k(y)}m_Pe^{4r_T^{1/2}}`$ and, by (5.1), $`S_z^2(P;\cdot)\le Ce^{\frac14r_T^{1/2}}2^{-s}2^{k(z)}m_P`$. Hence on B<sub>T</sub>
```math
|F_P|^{2q}S_z(P;\cdot)^{-(2q-2)}\ge c\,2^{k(y)}m_P\,2^{(q-1)(k(y)-k(z)+s)}e^{r_T^{1/2}} .
```
Multiply by $`e^{-r_T^{1/2}}1_{B_T}`$, integrate, sum over the T in question, and use Lemma 3.1(b). We obtain (5.2), since θ<sub>\*</sub> ≤ q−1 and s ≥ s<sub>0</sub>.

*The case b < z.* Let P ∈ 𝒜<sub>y</sub>, s ≥ s<sub>0</sub>, I = max(0,⌈s⌉). For Q ∈ 𝒜<sub>b</sub>, Q ⊂ P, divide 𝒯(Q) into the sets
```math
𝒯^i(Q)=\{T':C_32^{-i-1}<2^{-k(z)}m_Q^{-1}S_z^2(Q;X_{T'})\le C_32^{-i}\}\ (0\le i< I),\qquad𝒯^I(Q)=\{T':2^{-k(z)}m_Q^{-1}S_z^2(Q;X_{T'})\le C_32^{-I}\}.
```
Let $`G_Q^i=\sum_{T'\in𝒯^i(Q)}F_Q\eta_{T'}`$, F<sub>P</sub><sup>i</sup> = ∑<sub>Q</sub> G<sub>Q</sub><sup>i</sup>, $`S_{(i)}^2=\sum_Q|G_Q^i|^2*w_Q`$. So $`F_P=\sum_{i=0}^IF_P^i`$.

*Claim:* for i < I
```math
S_{(i)}^2\le C2^{i+k(b)-k(z)}S_z^2(P;\cdot).\qquad(5.3)
```
By Lemma 3.1(a), $`|G_Q^i|^2*w_Q(Y)\le C2^{k(b)}\sum_{T'\in𝒯^i(Q)}m_Qe^{-|Y-X_{T'}|_Q^{1/2}}`$, because the convolution of e<sup>−2|·|<sub>Q</sub><sup>1/2</sup></sup> with w<sub>Q</sub> is $`\le Ce^{-|\cdot|_Q^{1/2}}`$. For T′ ∈ 𝒯<sup>i</sup>(Q) the definition of 𝒯<sup>i</sup>(Q) and (5.1) for Q give
$`m_Q\le C2^{i-k(z)}S_z^2(Q;X_{T'})\le C2^{i-k(z)}e^{\frac14|Y-X_{T'}|_Q^{1/2}}S_z^2(Q;Y)`$. The sum over T′ of $`e^{-\frac34|Y-X_{T'}|_Q^{1/2}}`$ is bounded, so $`|G_Q^i|^2*w_Q\le C2^{i+k(b)-k(z)}S_z^2(Q;\cdot)`$. Sum over Q.

Now let T ∈ 𝒯(P) with $`S_z^2(P;X_T)\le2^{-s}2^{k(z)}m_P`$. On B<sub>T</sub> we have, by (5.3), (5.1) and S<sub>(i)</sub><sup>2</sup> ≤ C2<sup>k(b)</sup> m<sub>P</sub>, for all 0 ≤ i ≤ I
```math
S_{(i)}^2\le C2^{-(s-i)^+}e^{\frac14r_T^{1/2}}2^{k(b)}m_P .
```
Let ϰ > 0 be so small that q−1−2qϰ ≥ 2θ<sub>\*</sub>; this is possible since q−1 ≥ ¾(q<sub>\*</sub> − 1) by 4.1, for example with $`\varkappa=\frac1{16}(q_*-1)`$ [editor, A 2]. As $`\sum_{i\le I}2^{-\varkappa(s-i)^+}\le C`$, B<sub>T</sub> is the union of the sets $`B_T^i=\{Y\in B_T:|F_P^i(Y)|\ge c2^{-\varkappa(s-i)^+}|F_P(Y)|\}`$. On B<sub>T</sub><sup>i</sup>
```math
|F_P^i|^{2q}S_{(i)}^{-(2q-2)}\ge c2^{(q-1-2q\varkappa)(s-i)^+}2^{k(y)}m_P2^{(q-1)(k(y)-k(b))}e^{r_T^{1/2}} .
```
By (2.6) (after rescaling), Lemma 3.1(a) and the definition of 𝔅(b), used with 2<sup>−s′</sup> = C<sub>3</sub> 2<sup>−i</sup>, i.e. s′ = s<sub>0</sub>+i,
```math
\int|F_P^i|^{2q}S_{(i)}^{-(2q-2)}\le C𝔇_q(b-y)\sum_Q2^{k(b)}m_Q|T'|\#𝒯^i(Q)\le C𝔇_q(b-y)𝔅(b)2^{-\theta_*i}e_z(P).
```
As in the first case, $`2^{k(y)}m_P\sum_T|B_T^i|\le C𝔇_q(b-y)𝔅(b)2^{-(q-1)h(y)}2^{-2\theta_*(s-i)^+-\theta_*i}e_z(P)`$. Sum over 0 ≤ i ≤ I; $`\sum_i2^{-2\theta_*(s-i)^+-\theta_*i}\le C2^{-\theta_*s}`$. □

The second fact is an upper bound for averages. For P ∈ 𝒟<sub>y</sub> we call 𝒜<sub>P</sub> X (see 2.2) the *P-coordinates* of X.

**Lemma 5.2.** *Let y ≤ a ≤ b in 𝒢, P ∈ 𝒜<sub>y</sub>, N = #(𝒢∩[a,b)). We use P-coordinates. Let B′ ⊂ ℝ<sup>d</sup> be a ball of radius ρ ≥ 2<sup>b−y</sup>, and let X<sub>Q</sub> = (x<sub>Q</sub>,t<sub>Q</sub>) ∈ ℝ<sup>n</sup>, Q ∈ 𝒜<sub>a</sub>(P), be arbitrary. Then*
```math
\frac1{|B'|}\int_{B'}\sum_{Q\in𝒜_a(P)}|G_Q(x+x_Q,t_Q)|^2dx\le C^{N+1}2^{k(b)}m_P .\qquad(5.4)
```
*If a < b, this holds also with F<sub>Q</sub> in place of G<sub>Q</sub>. Consequently, for every t: $`\ \frac1{|B'|}\int_{B'}S_a^2(P;(x,t))\,dx\le C^{N+1}2^{k(b)}m_P`$.*

*Proof.* We may assume y = 0 (rescaling). Let ζ(x) = ψ((x−x<sub>B′</sub>)/2ρ) with ψ from Lemma 2.1(c) on ℝ<sup>d</sup>, so |ζ| ≥ 1 on B′. Let w ∈ 𝒢, a ≤ w < b, Q<sub>1</sub> ∈ 𝒜<sub>w</sub>(P). Then $`|G_{Q_1}|\le|F_{Q_1}|`$, $`F_{Q_1}=\sum G_{Q_2}`$ with Q<sub>2</sub> ∈ 𝒜<sub>w<sup>+</sup></sub>, Q<sub>2</sub> ⊂ Q<sub>1</sub>, and for every (x<sub>0</sub>,t<sub>0</sub>) the functions $`\zeta(x)G_{Q_2}(x+x_0,t_0)`$ of x have Fourier supports in balls of radius C2<sup>−w<sup>+</sup></sup> with centres c<sub>Q<sub>2</sub></sub>, since ρ ≥ 2<sup>b</sup> ≥ 2<sup>w<sup>+</sup></sup>. So
```math
\int|\zeta(x)|^2|G_{Q_1}(x+x_0,t_0)|^2dx\le C\sum_{Q_2}\int|\zeta(x)|^2|G_{Q_2}(x+x_0,t_0)|^2dx .
```
Start with Q<sub>1</sub> = Q ∈ 𝒜<sub>a</sub>(P), (x<sub>0</sub>,t<sub>0</sub>) = X<sub>Q</sub>, and iterate with the same X<sub>Q</sub> up to the level b. (For F<sub>Q</sub> in place of G<sub>Q</sub> omit |G<sub>Q</sub>| ≤ |F<sub>Q</sub>| in the first step.) By (4.4) the left-hand side of (5.4), multiplied by |B′|, is at most $`C^N\sum_{Q}\sum_{Q'\in𝒜_b(Q)}\int|\zeta|^2C2^{k(b)}m_{Q'}\le C^{N+1}2^{k(b)}m_P|B'|`$.
For the last statement let $`w^0(x',t')=2^{-a(d+2)}e^{-(2^{-a}|x'|+2^{-2a}|t'|)^{1/2}}`$. Then $`w_Q(x'-2t'c_Q,t')=w^0(x',t')`$, so
$`S_a^2(P;(x,t))=\int w^0(x',t')\sum_Q|G_Q(x-x'+2t'c_Q,t-t')|^2dx'dt'`$. Use (5.4) for fixed (x′,t′). □

## 6. Slabs

This is the only section in which the theorem in dimension n−1 is used. Let
```math
1<𝗊'< q(n-1),\qquad\kappa'=\max(𝗊'-1,\tfrac12),\qquad\kappa=\frac{𝗊'-q_*}{\kappa'} .
```
𝗊′ is fixed in Section 12, and 𝗊′ > q<sub>\*</sub>. Note 𝗊′ < 2. By (H) there is a quasi-polylogarithmic function 𝔇′<sub>𝗊′</sub>(j) such that in ℝ<sup>n−1</sup>
```math
\Big\|\sum g_\theta\Big\|_{2𝗊'}^{2𝗊'}\le𝔇'_{𝗊'}(j)\Big(\sum\|g_\theta\|_{2𝗊'}^2\Big)^{𝗊'}\qquad(6.1)
```
for all j-families with the constant A(n) that occurs in 6.1.

**6.1 The inequality for one slab.** Let j ≥ 0, let 𝒱 ⊂ 𝒟<sub>j</sub> be a set of cubes in a slab {|ξ·e−s| ≤ C<sub>s</sub> 2<sup>−j</sup>}, and let G<sub>Q</sub>, Q ∈ 𝒱, be Schwartz functions with supp Ĝ<sub>Q</sub> ⊂ Θ<sub>A<sub>\*</sub></sub>(Q), |G<sub>Q</sub>|<sup>2</sup> ≤ Hm<sub>Q</sub>. Then
```math
\Big\|\sum_{Q\in𝒱}G_Q\Big\|_{2𝗊'}^{2𝗊'}\le C𝔇'_{𝗊'}(j)\Big(H\sum_{Q\in𝒱}m_Q\Big)^{𝗊'-1}\sum_{Q\in𝒱}\|G_Q\|_2^2 .\qquad(6.2)
```
*Proof.* Write ξ = ξ<sub>1</sub>e+ξ″, ξ″⊥e, and x = x<sub>1</sub>e+x″. On the Fourier support of G<sub>Q</sub> we have ξ<sub>1</sub> = s+ϱ with |ϱ| ≤ C2<sup>−j</sup>, and with η′ = η−2sϱ−s<sup>2</sup>
```math
|\eta'-|\xi''|^2|\le|\eta-|\xi|^2|+\varrho^2\le C2^{-2j},\qquad x\cdot\xi+t\eta=(sx_1+s^2t)+\varrho(x_1+2st)+x''\cdot\xi''+t\eta' .
```
So for fixed z = x<sub>1</sub>+2st the function $`e^{-i(sx_1+s^2t)}G_Q`$ of (x″,t) ∈ ℝ<sup>n−1</sup> has its Fourier support in $`\{|\xi''-c_Q''|\le C2^{-j},|\eta'-|\xi''|^2|\le C2^{-2j}\}`$. (For almost every z, or for every z, since the functions are Schwartz functions.) Every ball of radius 2<sup>−j</sup> in e<sup>⊥</sup> contains at most C of the points c<sub>Q</sub>″, Q ∈ 𝒱, so after a division into C classes and Galilean transformations (6.1) can be used for every z. Integrate over z and use Minkowski's inequality:
$`\|\sum G_Q\|_{2𝗊'}^{2𝗊'}\le C𝔇'_{𝗊'}(j)(\sum\|G_Q\|_{2𝗊'}^2)^{𝗊'}`$. Finally $`\|G_Q\|_{2𝗊'}^2\le((Hm_Q)^{𝗊'-1}\|G_Q\|_2^2)^{1/𝗊'}`$, and Hölder's inequality gives (6.2). □ With a loss R<sup>ϵ</sup> lower-dimensional decoupling for frequencies in a slab is known; see 13.3 [editor, A 4].

**Proposition 6.1.** *Let y ∈ 𝒢, y < J, b = y<sup>+</sup>, P ∈ 𝒜<sub>y</sub>. Then*
```math
e(P)\le2^{L_0}\,2^{\kappa'\sigma(b)}\,2^{-(𝗊'-1)h(y)}\sum_{Q\in𝒜_b,\,Q\subset P}e(Q).
```
*Proof.* After rescaling let P = [0,1)<sup>d</sup>; the cubes Q then belong to 𝒟<sub>j</sub>, j = b−y. Let m = m<sub>P</sub>, k = k(b), σ = σ(b), F = F<sub>P</sub> = ∑<sub>Q</sub> G<sub>Q</sub>, |G<sub>Q</sub>|<sup>2</sup> ≤ C2<sup>k</sup> m<sub>Q</sub>, $`𝖤=\sum_Q\|G_Q\|_2^2\le C\sum e(Q)`$. By Lemma 3.1(c) it suffices to show for all λ > 0
```math
|\{|F|^2>\lambda m\}|\le CJ^{C}𝔇'_{𝗊'}(j)\,2^{\kappa'\sigma}\lambda^{-𝗊'}2^{k(𝗊'-1)}m^{-1}𝖤 .\qquad(6.3)
```
By (T2) the set of the Q is the union of disjoint sets 𝒱<sub>1</sub>, …, 𝒱<sub>N</sub>, N ≤ 2<sup>σ+1</sup>, with masses m<sub>ν</sub> ≤ 2<sup>−σ</sup> m ≤ 2N<sup>−1</sup>m, 𝒱<sub>ν</sub> contained in a slab with the normal e<sub>ν</sub> and width C<sub>s</sub> 2<sup>−j</sup>. Let $`\Gamma_\nu=\sum_{Q\in𝒱_\nu}G_Q`$ and $`𝖤_\nu=\sum_{Q\in𝒱_\nu}\|G_Q\|_2^2`$.

*Majorants.* The frequencies of Γ<sub>ν</sub> satisfy |ξ·e<sub>ν</sub>−s<sub>ν</sub>| ≤ C2<sup>−j</sup>. So, with a fast function on ℝ, |Γ<sub>ν</sub>| ≤ M<sub>ν</sub>, where
```math
M_\nu(x,t)=C\int_{ℝ}|\Gamma_\nu(x-ue_\nu,t)|\,2^{-j}e^{-(2^{-j}|u|)^{1/2}}du .
```
$`M_\nu(x+ue_\nu,t)\le e^{(2^{-j}|u|)^{1/2}}M_\nu(x,t)`$ and $`\|M_\nu\|_{2𝗊'}\le C\|\Gamma_\nu\|_{2𝗊'}`$.

*Orthogonality in the direction e<sub>ν</sub>.* Divide the set of all Q into sets 𝒱 according to the interval of length 2<sup>−j</sup> (of a partition of ℝ) that contains c<sub>Q</sub>·e<sub>ν</sub>, and let F<sub>𝒱</sub> = ∑<sub>Q∈𝒱</sub> G<sub>Q</sub>. On an interval I of length 2<sup>j</sup> on a line parallel to e<sub>ν</sub> the function M<sub>ν</sub> is constant up to a factor C. Multiply F by ψ(2<sup>−j</sup>(u−u<sub>I</sub>)), ψ from Lemma 2.1(c) on ℝ.
Because of the bounded overlap of the Fourier supports in the direction e<sub>ν</sub>, and as ψ is fast, summing over the intervals I and integrating over the lines and t we get
```math
\int|F|^2M_\nu^{2𝗊'-2}\le C\sum_{𝒱}\int|F_{𝒱}|^2M_\nu^{2𝗊'-2}\le C\sum_{𝒱}\|F_{𝒱}\|_{2𝗊'}^2\,\|\Gamma_\nu\|_{2𝗊'}^{2𝗊'-2}.
```
By (6.2) for 𝒱 and Hölder's inequality $`\sum_{𝒱}\|F_{𝒱}\|_{2𝗊'}^2\le(C𝔇')^{1/𝗊'}(2^km)^{(𝗊'-1)/𝗊'}𝖤^{1/𝗊'}`$, 𝔇′ = 𝔇′<sub>𝗊′</sub>(j).
By (6.2) for 𝒱<sub>ν</sub>, $`\|\Gamma_\nu\|_{2𝗊'}^{2𝗊'}\le C𝔇'(2^kN^{-1}m)^{𝗊'-1}𝖤_\nu`$, and $`\sum_\nu𝖤_\nu^{(𝗊'-1)/𝗊'}\le N^{1/𝗊'}𝖤^{(𝗊'-1)/𝗊'}`$. Since $`\frac1{𝗊'}-\frac{(𝗊'-1)^2}{𝗊'}=2-𝗊'`$, we obtain
```math
\sum_{\nu=1}^N\int|F|^2M_\nu^{2𝗊'-2}\le C𝔇'N^{2-𝗊'}(2^km)^{𝗊'-1}𝖤,\qquad\sum_{\nu=1}^N\int M_\nu^{2𝗊'}\le C𝔇'N^{1-𝗊'}(2^km)^{𝗊'-1}𝖤 .\qquad(6.4)
```
*Level sets.* Let |F(X)|<sup>2</sup> > λm and c′ = (2 + log<sub>2</sub> N)<sup>−1</sup>. There is a power N′ of 2, 1 ≤ N′ ≤ N, such that M<sub>ν</sub>(X) ≥ c′(λm)<sup>1/2</sup>/N′ for at least N′ indices ν. Otherwise, for the decreasing rearrangement M<sub>(1)</sub> ≥ M<sub>(2)</sub> ≥ … we have $`M_{(r)}<c'(\lambda m)^{1/2}2^{-i}`$ for 2<sup>i</sup> ≤ r < 2<sup>i+1</sup>, and $`|F|\le\sum_rM_{(r)}\le c'(1+\log_2N)(\lambda m)^{1/2}`$, a contradiction.
Let 𝖷<sub>N′</sub> be the set of the X for which N′ is possible. On it $`\sum_\nu M_\nu^{2𝗊'-2}\ge c'^{2}N'^{3-2𝗊'}(\lambda m)^{𝗊'-1}`$ and $`\sum_\nu M_\nu^{2𝗊'}\ge c'^{4}N'^{1-2𝗊'}(\lambda m)^{𝗊'}`$ (recall 𝗊′ < 2). By (6.4)
```math
(\lambda m)^{𝗊'}|𝖷_{N'}|\le CJ^4𝔇'\min\big(N'^{2𝗊'-3}N^{2-𝗊'},\,N'^{2𝗊'-1}N^{1-𝗊'}\big)(2^km)^{𝗊'-1}𝖤 .
```
If 𝗊′ ≥ 3/2, the first number is at most N<sup>𝗊′−1</sup>. If 𝗊′ < 3/2, use the first number for N′ ≥ N<sup>1/2</sup> and the second one for N′ ≤ N<sup>1/2</sup>; both are ≤ N<sup>1/2</sup>. So the minimum is at most N<sup>κ′</sup>. There are at most CJ values of N′ (we may assume N ≤ 2<sup>dJ</sup>), and N ≤ 2<sup>σ+1</sup>. This proves (6.3). □

Section 4 of `AUDIT-SMALL-LOSS-A.md` contains second derivations of this proposition, without level sets and without the factor J<sup>C</sup> in (6.3), and of the number of steps in Proposition 4.5 [editor].

**Corollary 6.2.** *(a) σ(y<sup>+</sup>) ≥ κh(y)<sup>+</sup> − Cλ(y) for y ∈ 𝒢, y < J. (b) Let y < z in 𝒢, P ∈ 𝒜<sub>y</sub>, and let $`\mathrm V`$ be a slab of width C<sub>s</sub> 2<sup>−z</sup>. Then*
```math
\sum\{m_Q:\ Q\in𝒜_z(P),\ Q\text{ in }\mathrm V\}\le2^{-\kappa D(y,z]+C\lambda(y,z]}m_P .\qquad(6.5)
```
*Here C depends on n, q<sub>\*</sub>, 𝗊′.*

*Proof.* (a) Let h(y) > 0. Sum Proposition 6.1 over P ∈ 𝒜<sub>y</sub> and compare with Lemma 4.3(c): $`-(q_*-1)h(y)-\lambda(y)\le L_0+\kappa'\sigma(y^+)-(𝗊'-1)h(y)`$. (b) Let $`\mathrm V=\{|\xi\cdot e-s|\le C_s2^{-z}\}`$ and $`\mathrm V_w=\{|\xi\cdot e-s|\le C_s2^{-w}\}`$. If Q′ ∈ 𝒟<sub>w<sup>+</sup></sub> is in $`\mathrm V_{w^+}`$, then the cube of 𝒟<sub>w</sub> that contains it is in $`\mathrm V_w`$, because $`C_s2^{-w^+}+\sqrt d2^{-w}\le C_s2^{-w}`$ (C<sub>s</sub> = 2√d, w<sup>+</sup> ≥ w+1). Let 𝗆<sub>w</sub> be the mass of the Q ∈ 𝒜<sub>w</sub>(P) in $`\mathrm V_w`$.
By (T2) $`𝗆_{w^+}\le2^{-\sigma(w^+)}𝗆_w`$ for y ≤ w < z, 𝗆<sub>y</sub> ≤ m<sub>P</sub>. So $`𝗆_z\le2^{-\sum\sigma(w^+)}m_P`$, and (a) gives (6.5). □

## 7. The number of balls

In this section y < a are levels of 𝒢 and P ∈ 𝒜<sub>y</sub>. For b ∈ 𝒢, b ≥ a, let
```math
\mu_b(P)=\frac1{m_P}\max_{\mathrm V}\sum\{m_Q:\ Q\in𝒜_b(P),\ Q\text{ in }\mathrm V\},
```
where $`\mathrm V`$ runs over the slabs of width C<sub>s</sub> 2<sup>−b</sup>. The proof of Corollary 6.2(b) shows that μ<sub>b</sub>(P) is non-increasing in b.

**Proposition 7.1.** *There is C<sub>4</sub> = C<sub>4</sub>(n,q<sub>\*</sub>) such that the following holds. Let z ∈ 𝒢, z > a, N = #(𝒢∩[a,z)), 0 < β ≤ 1, and $`C_4^{N+1}2^{k(z)}\le\beta2^{k(a)}`$. Let Y ⊂ ℝ<sup>n</sup> be a measurable set with $`S_a^2(P;X)\ge\beta2^{k(a)}m_P`$ for X ∈ Y. Then*
```math
|Y|\le2^{L_0+CN}\beta^{-2}\,\frac{\mu_a(P)}{2^{2k(a)}m_P}\max_{b\in𝒢,\,a\le b< z}2^{k(b)-(q_--1)h(b)}e_{b^+}(P).
```

*Proof.* All statements are invariant under the rescaling 2.2 (volumes and energies are multiplied by the same factor). So we assume that P = [0,1)<sup>d</sup> *in this proof*; the cubes Q ∈ 𝒜<sub>b</sub>(P) then belong to 𝒟<sub>j</sub>, j = b−y.

**7.1 Notation.** For ρ > 0 let $`p_\rho(x)=c_d\rho(\rho^2+|x|^2)^{-(d+1)/2}`$ be the Poisson kernel on ℝ<sup>d</sup>, and let $`P_\rho g(x,t)=\int p_\rho(x-x')g(x',t)dx'`$ (only in the variable x). We use: P<sub>ρ</sub> P<sub>ρ′</sub> = P<sub>ρ+ρ′</sub>, p<sub>2ρ</sub> ≤ 2p<sub>ρ</sub>, |∇p<sub>ρ</sub>| ≤ Cρ<sup>−1</sup>p<sub>ρ</sub>, $`p_\rho(x+z)\le C(1+|z|/\rho)^{d+1}p_\rho(x)`$. For Q ∈ 𝒟<sub>j</sub> let e<sub>Q</sub> = (−2c<sub>Q</sub>,1) ∈ ℝ<sup>n</sup>,
```math
𝒲_Qg(X)=\int_{ℝ}\kappa_j(r)\,(P_{2^j}g)(X-re_Q)\,dr,\qquad\kappa_j(r)=2^{-2j}e^{-\frac12(2^{-2j}|r|)^{1/2}}.
```
Since $`(a'+b')^{1/2}\ge\frac1{\sqrt2}(a'^{1/2}+b'^{1/2})`$, g\*w<sub>Q</sub> ≤ C𝒲<sub>Q</sub> g for g ≥ 0. For b ∈ 𝒢, b ≥ a put $`Z_b=\sum_{Q\in𝒜_b(P)}𝒲_Q|G_Q|^2`$. So S<sub>a</sub><sup>2</sup>(P; ·) ≤ CZ<sub>a</sub>, and by (4.4) Z<sub>b</sub> ≤ C2<sup>k(b)</sup> m<sub>P</sub>.

**Lemma 7.2.** *Let b ∈ 𝒢, a ≤ b < J. There is a function Ξ<sub>b</sub> ≥ 0 with $`Z_b\le\Xi_b+C_5Z_{b^+}`$ and*
```math
\|\Xi_b\|_2^2\le2^{L_0}\mu_b(P)\,m_P\,2^{k(b)-(q_--1)h(b)}e_{b^+}(P).
```
*Proof of Proposition 7.1 from Lemma 7.2.* Iterating, $`S_a^2(P;\cdot)\le C\sum_{a\le b<z}C_5^{N}\Xi_b+C^{N+1}2^{k(z)}m_P`$. If C<sub>4</sub> is large, the last term is ≤ ½β2<sup>k(a)</sup> m<sub>P</sub>, so on Y one of the N functions Ξ<sub>b</sub> is ≥ C<sup>−N</sup> β2<sup>k(a)</sup> m<sub>P</sub>. Use Chebyshev's inequality in L<sup>2</sup> and μ<sub>b</sub>(P) ≤ μ<sub>a</sub>(P). □

**7.2 Free solutions.** Let j = b−y, j<sub>+</sub> = b<sup>+</sup> − y, q = q<sub>−</sub>, and let Q ∈ 𝒜<sub>b</sub>(P), F<sub>Q</sub> = ∑<sub>Q′</sub> G<sub>Q′</sub> with Q′ ∈ 𝒜<sub>b<sup>+</sup></sub>, Q′ ⊂ Q. For s ∈ ℝ let U(s) be the operator on functions of x with the symbol e<sup>is|ξ|<sup>2</sup></sup>, and for a Schwartz function H on ℝ<sup>n</sup> let
```math
H_{(s)}(\cdot,t)=U(t-s)H(\cdot,s).
```
For fixed s this is a solution of ∂<sub>t</sub> f = −iΔf that coincides with H at the time s. Let Ĥ be supported in $`\{|\eta-|\xi|^2|\le C2^{-2j_+}\}`$, as it is the case for F<sub>Q</sub> and G<sub>Q′</sub>. For fixed (x,t) the function
```math
s\mapsto H_{(s)}(x,t)=c\int\hat H(\xi,\eta)e^{i(x\cdot\xi+t|\xi|^2+s(\eta-|\xi|^2))}d\xi d\eta
```
has its frequencies in $`[-C2^{-2j_+},C2^{-2j_+}]`$, and its value at s = t is H(x,t). So for every K
```math
|H(x,t)|^2\le C_K\int_{ℝ}|H_{(s)}(x,t)|^2\,2^{-2j_+}e^{-K(2^{-2j_+}|t-s|)^{1/2}}ds .\qquad(7.1)
```
Divide ℝ into intervals I of length 2<sup>2j<sub>+</sub></sup> with centres t<sub>I</sub>, and let χ<sub>I</sub> ≥ 0 be smooth functions with support in the interval 2I with the same centre and twice the length, ∑<sub>I</sub> χ<sub>I</sub> = 1, |χ<sub>I</sub>′| ≤ C2<sup>−2j<sub>+</sub></sup>. With a large constant K (fixed below) let $`\bar\kappa(r)=2^{-2j_+}e^{-K(2^{-2j_+}|r|)^{1/2}}`$ and
```math
v_Q^I(x,t)=\int_{ℝ}|(F_Q)_{(s)}(x,t)|^2\,\bar\kappa(t_I-s)\,ds .
```
By (7.1), and since $`|t_I-s|^{1/2}\le|t-s|^{1/2}+|t-t_I|^{1/2}`$, |F<sub>Q</sub>|<sup>2</sup> ≤ Cv<sup>I</sup><sub>Q</sub> for t ∈ 2I.

(a) *Local constancy.* P<sub>ρ</sub> v<sub>Q</sub><sup>I</sup> ≥ cv<sub>Q</sub><sup>I</sup> for ρ = 2<sup>j</sup>, because for every s, t the function (F<sub>Q</sub>)<sub>(s)</sub>(·,t) of x has its frequencies in a ball of radius C2<sup>−j</sup>.

(b) *Conservation law.* For ρ ≥ 2<sup>j</sup>, with $`D_Q=e_Q\cdot\nabla_{x,t}=\partial_t-2c_Q\cdot\nabla_x`$,
```math
|D_QP_\rho v_Q^I|\le C(2^j\rho)^{-1}P_\rho v_Q^I .\qquad(7.2)
```
It suffices to prove this for |f|<sup>2</sup> in place of v<sub>Q</sub><sup>I</sup>, f = (F<sub>Q</sub>)<sub>(s)</sub>. As ∂<sub>t</sub> f = −iΔf, ∂<sub>t</sub>|f|<sup>2</sup> = 2 div Im(f̄∇f), hence $`D_Q|f|^2=2\,\mathrm{div}\,\mathrm{Im}(\bar f(\nabla-ic_Q)f)`$. The frequencies of f(·,t) are in a ball of radius C2<sup>−j</sup> with centre c<sub>Q</sub>. So $`|(\nabla-ic_Q)f|\le C2^{-j}p_{2^j}*|f|`$, and
```math
|D_QP_\rho|f|^2|\le C\rho^{-1}p_\rho*\big(|f|\,2^{-j}\,p_{2^j}*|f|\big)\le C\rho^{-1}2^{-j}\,p_\rho*\big(|f|^2+p_{2^j}*|f|^2\big)\le C\rho^{-1}2^{-j}P_\rho|f|^2 .
```
(c) *The next level.* For t ∈ 2I, ρ = 2<sup>j<sub>+</sub></sup>
```math
P_\rho v_Q^I(x,t)\le C\sum_{Q'}\int_{ℝ}2^{-2j_+}e^{-4(2^{-2j_+}|r|)^{1/2}}\big(P_{2\rho}|G_{Q'}|^2\big)\big((x,t)-re_{Q'}\big)dr .\qquad(7.3)
```
*Proof.* For fixed s, t the functions f<sub>Q′</sub> = (G<sub>Q′</sub>)<sub>(s)</sub>(·,t) have their frequencies in balls of radius C2<sup>−j<sub>+</sub></sup> about c<sub>Q′</sub>, and p<sub>ρ</sub> is constant up to a factor C on cubes of side ρ and grows or decays polynomially. Decomposing ℝ<sup>d</sup> into cubes of side ρ and using the functions of Lemma 2.1(c), $`P_\rho|\sum f_{Q'}|^2\le C\sum P_\rho|f_{Q'}|^2`$.
On functions with frequencies in the ball of radius C2<sup>−j<sub>+</sub></sup> about c<sub>Q′</sub> the operator U(r) is, up to factors of modulus 1, the composition of the translation g ↦ g(·+2rc<sub>Q′</sub>) and the convolution with a kernel $`2^{-j_+d}\int\chi(\zeta)e^{i(2^{-j_+}x\cdot\zeta+2^{-2j_+}r|\zeta|^2)}d\zeta`$, χ ∈ C<sub>c</sub><sup>∞</sup>. Integration by parts shows that it is
$`\le C(1+2^{-2j_+}|r|)^{d+1}p_\rho(x)`$ in absolute value. So $`|f_{Q'}(x)|^2\le C(1+2^{-2j_+}|t-s|)^{2d+2}(P_\rho|G_{Q'}|^2)(x+2(t-s)c_{Q'},s)`$. Note that $`(x+2rc_{Q'},t-r)=(x,t)-re_{Q'}`$ with r = t−s. Since |t−t<sub>I</sub>| ≤ 2<sup>2j<sub>+</sub></sup>, the claim follows if K is large enough. □

**7.3 Decomposition.** Let H = C2<sup>k(b)</sup>, with C such that |G<sub>Q</sub>|<sup>2</sup> ≤ Hm<sub>Q</sub> (see (4.4)), and $`\Psi(\lambda)=\frac{H\lambda}{H+\lambda}`$. This is an increasing concave function on [0,∞) with $`\frac12\min(H,\lambda)\le\Psi(\lambda)\le\min(H,\lambda)`$ and 0 ≤ λΨ′(λ) ≤ Ψ(λ). For ρ<sub>i</sub> = 2<sup>j+i</sup>, 0 ≤ i ≤ i<sub>1</sub> = j<sub>+</sub> − j, let
```math
u_{i}=u^I_{i,Q}=\Psi\big(m_Q^{-1}P_{\rho_i}v_Q^I\big),\qquad U_{i,Q}=\sum_I\chi_Iu^I_{i,Q}.
```
For t ∈ 2I we have $`m_Q^{-1}|G_Q|^2\le\min(H,m_Q^{-1}|F_Q|^2)\le\min(H,Cm_Q^{-1}P_{\rho_0}v_Q^I)\le Cu_{0,Q}^I`$, by (a). So $`m_Q^{-1}|G_Q|^2\le CU_{0,Q}`$. Since $`P_{\rho_{i+1}}=P_{\rho_i}P_{\rho_i}`$ and Ψ is concave, Jensen's inequality gives P<sub>ρ<sub>i</sub></sub> u<sub>i</sub> ≤ u<sub>i+1</sub>. Hence $`u_i\le u_{i+1}+(1-P_{\rho_i})u_i`$, and as P<sub>ρ</sub> commutes with the multiplication by functions of t,
```math
m_Q^{-1}|G_Q|^2\le C\,U_{i_1,Q}+C\sum_{0\le i< i_1}(1-P_{\rho_i})U_{i,Q} .
```
Apply m<sub>Q</sub> 𝒲<sub>Q</sub> and sum over Q ∈ 𝒜<sub>b</sub>(P):
```math
Z_b\le C\sum_Qm_Q𝒲_QU_{i_1,Q}+\Xi_b,\qquad\Xi_b=C\Big|\sum_{0\le i< i_1}\sum_Qm_Q𝒲_Q(1-P_{\rho_i})U_{i,Q}\Big| .
```
*The first sum.* $`m_QU_{i_1,Q}\le\sum_I\chi_IP_{\rho}v_Q^I`$ with ρ = 2<sup>j<sub>+</sub></sup>; we use (7.3). It remains to see that for Q′ ⊂ Q, g ≥ 0
```math
\int\kappa_j(r')\int2^{-2j_+}e^{-4(2^{-2j_+}|r|)^{1/2}}(P_{2^j}P_{2\rho}g)(X-r'e_Q-re_{Q'})\,dr\,dr'\le C\,𝒲_{Q'}g(X).
```
We have $`P_{2^j}P_{2\rho}g\le CP_\rho g`$, and r′e<sub>Q</sub> = r′e<sub>Q′</sub>+(x′,0) with |x′| ≤ C2<sup>−j</sup>|r′|, so replacing e<sub>Q</sub> by e<sub>Q′</sub> costs a factor $`C(1+2^{-j-j_+}|r'|)^{d+1}\le C(1+2^{-2j}|r'|)^{d+1}`$. The convolution of $`\kappa_j(r')(1+2^{-2j}|r'|)^{d+1}`$ with $`2^{-2j_+}e^{-4(2^{-2j_+}|r|)^{1/2}}`$ is at most Cκ<sub>j<sub>+</sub></sub>, because $`2^{-2j}\ge4^{C_0}2^{-2j_+}`$.
So the first sum is ≤ C<sub>5</sub>Z<sub>b<sup>+</sup></sub>.

**7.4 The L<sup>2</sup> estimate.** Fix i < i<sub>1</sub> and write ρ = ρ<sub>i</sub>, U<sub>Q</sub> = U<sub>i,Q</sub>. By (7.2), λΨ′ ≤ Ψ, |χ<sub>I</sub>′| ≤ C2<sup>−2j<sub>+</sub></sup> and 2<sup>j</sup> ρ ≤ 2<sup>2j<sub>+</sub></sup>
```math
\int\big(U_Q^2+(2^j\rho|D_QU_Q|)^2\big)dX\le C\sum_I\int_{t\in2I}\Psi\big(m_Q^{-1}P_\rho v_Q^I\big)^2dX=:C𝖭_Q .\qquad(7.4)
```
Let (ω,τ) be the frequency variables. The operator 𝒲<sub>Q</sub> has a bounded symbol, 1−P<sub>ρ</sub> has the symbol $`1-e^{-\rho|\omega|}\in[0,\min(1,\rho|\omega|)]`$, and D<sub>Q</sub> has the symbol i(τ−2c<sub>Q</sub>·ω). By Cauchy-Schwarz the square of the Fourier transform of $`\sum_Qm_Q𝒲_Q(1-P_\rho)U_Q`$ is at most
```math
C\ \Big[\sum_Q\frac{m_Q\min(1,\rho|\omega|)^2}{(1+2^j\rho|\tau-2c_Q\cdot\omega|)^2}\Big]\ \Big[\sum_Qm_Q(1+2^j\rho|\tau-2c_Q\cdot\omega|)^2|\hat U_Q(\omega,\tau)|^2\Big].
```
Let ω = |ω|e ≠ 0, A = ρ|ω|, s = τ/2|ω|. Then $`2^j\rho|\tau-2c_Q\cdot\omega|=2A\,2^j|c_Q\cdot e-s|`$. For l = 0, 1, 2, … the Q with l ≤ 2<sup>j</sup>|c<sub>Q</sub>·e−s| < l+1 lie in two slabs of width 2<sup>−j</sup>, so their mass is ≤ 2μ<sub>b</sub>(P)m<sub>P</sub>. The first bracket is therefore at most
```math
2\mu_b(P)m_P\min(1,A)^2\sum_{l\ge0}(1+2Al)^{-2}\le C\mu_b(P)m_P\min(1,A)^2(1+A^{-1})\le C\mu_b(P)m_P .
```
By Plancherel's theorem and (7.4), $`\|\sum_Qm_Q𝒲_Q(1-P_\rho)U_Q\|_2^2\le C\mu_b(P)m_P\sum_Qm_Q𝖭_Q`$.

*The numbers 𝖭<sub>Q</sub>.* Let $`\tilde\chi_I(t)=\psi(2^{-2j_+-1}(t-t_I))`$ with ψ from Lemma 2.1(c) on ℝ; |χ̃<sub>I</sub>| ≥ 1 on 2I. For every s the functions (G<sub>Q′</sub>)<sub>(s)</sub> χ̃<sub>I</sub>, Q′ ⊂ Q, have Fourier supports in Θ<sub>A(n)</sub>(Q′). By the bound for the kernel of U(t−s) in 7.2(c), and because χ̃<sub>I</sub> is fast,
$`|(G_{Q'})_{(s)}\tilde\chi_I|^2\le C(1+R)^{C}2^{k(b^+)}m_{Q'}`$ with R = 2<sup>−2j<sub>+</sub></sup>|s−t<sub>I</sub>|. Also $`\|(G_{Q'})_{(s)}\tilde\chi_I\|_2^2\le C2^{2j_+}\|G_{Q'}(\cdot,s)\|_{L^2(ℝ^d)}^2`$. Rescaling Q to the unit cube and using (2.2) and Lemma 2.2, we get for the weak norm $`\|g\|_{q,\infty}^q=\sup_\lambda\lambda^q|\{|g|>\lambda\}|`$
```math
\big\||(F_Q)_{(s)}\tilde\chi_I|^2\big\|_{q,\infty}^q\le CK_q(j_+-j)(1+R)^{C}\big(2^{k(b^+)}m_Q\big)^{q-1}2^{2j_+}\sum_{Q'}\|G_{Q'}(\cdot,s)\|_{L^2(ℝ^d)}^2 .
```
For q > 1, ‖·‖<sub>q,∞</sub> is equivalent to a translation invariant norm. So integration against κ̄(t<sub>I</sub>−s)ds, Hölder's inequality and the application of P<sub>ρ</sub> give
```math
\sum_I\big\|1_{\{t\in2I\}}P_\rho v_Q^I\big\|_{q,\infty}^q\le CK_q(j_+-j)\big(2^{k(b^+)}m_Q\big)^{q-1}\sum_{Q'\subset Q}\|G_{Q'}\|_2^2 .
```
Since q < 2, $`\int\min(H,g)^2\le2\int_0^H\lambda|\{g>\lambda\}|d\lambda\le\frac2{2-q}H^{2-q}\|g\|_{q,\infty}^q`$. Hence
```math
\sum_{Q\in𝒜_b(P)}m_Q𝖭_Q\le CK_q(j_+-j)H^{2-q}2^{k(b^+)(q-1)}\sum_{Q'\in𝒜_{b^+}(P)}\|G_{Q'}\|_2^2\le CK_q(j_+-j)2^{k(b)-(q-1)h(b)}e_{b^+}(P).
```
Together with the triangle inequality for the sum over i < i<sub>1</sub> ≤ J this proves Lemma 7.2, and with it Proposition 7.1. □

## 8. Density in balls

**8.1 A lemma on probability measures.** A *parallelepiped* is a set Π = c<sub>Π</sub>+L[−1,1]<sup>d</sup> with L ∈ GL<sub>d</sub>(ℝ), and λΠ = c<sub>Π</sub>+λL[−1,1]<sup>d</sup>.

**Lemma 8.1.** *There is c > 0 depending on d only such that the following holds. Let u ≥ 1, and let p be a probability measure on [0,1]<sup>d</sup> with a density ≤ 2<sup>ud</sup>. There is a parallelepiped Π with p(Π) ≥ ¼ and*
```math
p^{\otimes n}\big\{(\xi_1,\dots,\xi_n)\in\Pi^n:\ |\mathrm{conv}(\xi_1,\dots,\xi_n)|\ge c|\Pi|\big\}\ge c(1+u)^{-d}\qquad(n=d+1).
```
*Proof.* For 0 < ϑ ≤ 1 let V(ϑ) = inf{|Π|: p(Π) ≥ ϑ}. Then V(1) ≤ 1 and V(ϑ) ≥ 2<sup>−ud</sup> ϑ. Let w = ⌈ud⌉+2 and ϑ<sub>i</sub> = (1−1/w)<sup>i</sup>, 0 ≤ i ≤ w; ϑ<sub>w</sub> ≥ ¼. If V(ϑ<sub>i+1</sub>) < ½V(ϑ<sub>i</sub>) for all 0 ≤ i < w, then $`V(\vartheta_w)<2^{-w}\le2^{-ud-2}`$, a contradiction. So there is i < w with V(ϑ<sub>i+1</sub>) ≥ ½V(ϑ<sub>i</sub>). Let Π be a parallelepiped with p(Π) ≥ ϑ<sub>i</sub>, |Π| ≤ 2V(ϑ<sub>i</sub>).
We use the affine coordinates in which Π = [−1,1]<sup>d</sup>. Let 𝖧 = {|ζ·e−s| ≤ δ}, |e| = 1, be a slab in these coordinates. Π∩𝖧 is contained in a parallelepiped Π′ with $`|\Pi'|\le C_d\delta|\Pi|\le4C_d\delta V(\vartheta_{i+1})`$. If 4C<sub>d</sub> δ < 1, then p(Π∩𝖧) ≤ p(Π′) < ϑ<sub>i+1</sub>, so
```math
p(\Pi\setminus𝖧)\ge\vartheta_i-\vartheta_{i+1}=\vartheta_i/w\ge\frac1{4w}.
```
Let ξ<sub>1</sub>, …, ξ<sub>l</sub> ∈ Π, 1 ≤ l ≤ d. Their affine hull 𝖤<sub>l</sub> is contained in a hyperplane, so the measure of the set of the ξ<sub>l+1</sub> ∈ Π with dist(ξ<sub>l+1</sub>,𝖤<sub>l</sub>) > δ (in the affine coordinates) is at least $`\frac1{4w}`$. If this holds for l = 1, …, d, then $`|\mathrm{conv}(\xi_1,\dots,\xi_n)|\ge\delta^d/d!=\frac{\delta^d}{2^dd!}|\Pi|`$ in these coordinates. By Fubini's theorem the measure of the set of these n-tuples is at least ¼(4w)<sup>−d</sup>. □

**8.2 A local multilinear inequality.** This is [R, Part I, Lemma 6.1] for k = n and ι(j) = j. The proof (heat flow) is repeated in the Appendix.

**Lemma 8.2.** *Let $`0<𝖺<\frac1{n-1}`$, C′, C″ ≥ 1. There is $`\mu_0=\mu_0(n,𝖺,C',C'')\in(0,1)`$ with the following property. Let h<sub>1</sub>, …, h<sub>n</sub> be a basis of ℝ<sup>n</sup> such that the matrix 𝖧 with the columns h<sub>j</sub> satisfies ‖𝖧‖+‖𝖧<sup>−1</sup>‖ ≤ C″, and let P′<sub>ς</sub> = e<sup>ςΔ′</sup>, Δ′ = ∑<sub>j</sub> (h<sub>j</sub>·∇)<sup>2</sup>. Let v<sub>1</sub>, …, v<sub>n</sub> ≥ 0 be bounded, integrable, smooth functions on ℝ<sup>n</sup>, v<sub>j</sub> ≢ 0, such that for all j*
```math
h_j\cdot\nabla v_j=\mu\sum_{l=1}^n\partial_lH_{jl}+\varpi J_j,\qquad|H_{jl}|\le C'v_j,\ |J_j|\le C'''v_j,
```
*with 0 < μ ≤ μ<sub>0</sub>, ϖ ≥ 0 and bounded smooth functions H<sub>jl</sub>, J<sub>j</sub>. Then for all ς > 0 and all points*
```math
P'_\varsigma\Big(\prod_{j=1}^nv_j^{𝖺}\Big)\le2e^{C\varpi^2\varsigma}\prod_{j=1}^n\big(P'_\varsigma v_j\big)^{𝖺},\qquad C=C(n,𝖺,C',C'',C''').
```
(Instead of this lemma one could use the endpoint multilinear Kakeya inequality of L. Guth, arXiv:0811.2251, with $`𝖺=\frac1{n-1}`$. A version with a loss R<sup>ϵ</sup> would not be sufficient.) Section 4 of `AUDIT-SMALL-LOSS-B.md` contains a second derivation of Proposition 8.3, with $`𝖺=\frac1{n-1}`$, which uses the endpoint multilinear Kakeya inequality in the form of A. Carbery and S. I. Valdimarsson, arXiv:1205.6371v1, Theorem 1, in place of Lemma 8.2 [editor].

**8.3 The density of the set where S<sub>a</sub><sup>2</sup> is large.** Let $`0<𝖺<\frac1{n-1}`$. In this subsection C, c may depend on 𝖺.

**Proposition 8.3.** *There are C<sub>7</sub> and c<sub>1</sub> > 0 such that the following holds. Let y < a ≤ b in 𝒢, P ∈ 𝒜<sub>y</sub>, u = a−y, N = #(𝒢∩[a,b)). We use P-coordinates; the cubes Q ∈ 𝒜<sub>a</sub>(P) are then elements of 𝒟<sub>u</sub>. Let 0 < β ≤ 1, 0 < T ≤ 2<sup>2u</sup>, 0 < w<sub>1</sub> ≤ u−C<sub>7</sub>, $`2^{b-y}\le c_12^{-w_1}T`$. Suppose that for every slab $`\mathrm V`$ of width 2<sup>−w<sub>1</sub></sup>*
```math
\sum\{m_Q:\ Q\in𝒜_a(P),\ Q\text{ in }\mathrm V\}\le c_1\beta m_P .\qquad(8.1)
```
*Let 𝖸 ⊂ ℝ<sup>n</sup> be a measurable set with $`S_a^2(P;X)\ge\beta2^{k(a)}m_P`$ for X ∈ 𝖸. Then for every ball B of radius T*
```math
|𝖸\cap B|\le C(1+u)^{C}\beta^{-2n}C^N2^{-n𝖺(k(a)-k(b))}|B| .
```

*Proof.* *Step 1 (smooth weights).* Let $`W(x',t')=\exp(-(1+|x'|^2+t'^2)^{1/4})`$, $`\tilde w_Q(x,t)=2^{-u(d+2)}W(2^{-u}(x+2tc_Q),2^{-2u}t)`$ and A<sub>Q</sub> = |G<sub>Q</sub>|<sup>2</sup>\*w̃<sub>Q</sub>. Since $`(1+s^2)^{1/4}\le1+s^{1/2}`$, w<sub>Q</sub> ≤ Cw̃<sub>Q</sub>. With e<sub>Q</sub> = (−2c<sub>Q</sub>,1) we have e<sub>Q</sub>·∇(x+2tc<sub>Q</sub>) = 0, hence
```math
|e_Q\cdot\nabla A_Q|\le C2^{-2u}A_Q,\qquad A_Q\le C2^{k(a)}m_Q .\qquad(8.2)
```
Let $`𝖲=\sum_{Q\in𝒜_a(P)}A_Q\ge cS_a^2(P;\cdot)`$. The last statement of Lemma 5.2 holds also for 𝖲 in place of S<sub>a</sub><sup>2</sup>, with the same proof.

*Step 2 (parallelepipeds).* For X ∈ 𝖸 let p<sub>X</sub>(Q) = A<sub>Q</sub>(X)/𝖲(X). By (8.2) $`p_X(Q)\le C_3'\beta^{-1}m_Q/m_P`$. Let $`\tilde p_X=\sum_Qp_X(Q)|Q|^{-1}1_Q`$, a probability density on [0,1]<sup>d</sup> with values ≤ 2<sup>ud</sup>, and $`𝖬=\sum_Q\frac{m_Q}{m_P}|Q|^{-1}1_Q`$; so ∫𝖬 ≤ 1 and p̃<sub>X</sub> ≤ C<sub>3</sub>′β<sup>−1</sup>𝖬. Lemma 8.1 for p̃<sub>X</sub> gives a parallelepiped Π<sub>X</sub> = c<sub>X</sub>+L<sub>X</sub>[−1,1]<sup>d</sup>.
A simplex conv(ξ<sub>1</sub>,…,ξ<sub>n</sub>) with ξ<sub>i</sub> ∈ Π and volume ≥ c|Π| (c from Lemma 8.1) is called *fat in Π*. Let 𝖥<sub>X</sub> ⊂ (Π<sub>X</sub>∩[0,1]<sup>d</sup>)<sup>n</sup> be the set of the n-tuples whose simplex is fat in Π<sub>X</sub>; $`\tilde p_X^{\otimes n}(𝖥_X)\ge c(1+u)^{-d}`$.

*Thickness.* For every unit vector e, $`|L_X^Te|_{\ell^1}\ge\frac122^{-w_1}`$. Otherwise Π<sub>X</sub> is contained in a slab of width $`\frac122^{-w_1}`$, and all Q that meet Π<sub>X</sub> lie in the slab of width 2<sup>−w<sub>1</sub></sup> with the same centre, because $`\sqrt d2^{-u}\le\frac122^{-w_1}`$. By (8.1) $`\frac14\le\tilde p_X(\Pi_X)\le C_3'\beta^{-1}c_1\beta`$, a contradiction if c<sub>1</sub> is small. So
```math
\|L_X^{-1}\|\le C2^{w_1}.\qquad(8.3)
```
*Comparison.* Let a simplex Δ be fat in Π. In the affine coordinates in which Π = [−1,1]<sup>d</sup>, Δ contains a ball of radius c. If g is the barycentre of Δ and z the centre of this ball, then $`g-\frac1d(z-g)\in\Delta`$, and so Δ contains a ball with centre g and radius $`c'=\frac c{d+1}`$. Hence Π ⊂ g+C(Δ−g). If Δ is also fat in Π′, then Δ ⊂ Π′, so Π ⊂ g+C(Π′−g) ⊂ C<sub>9</sub>Π′, and in the same way Π′ ⊂ C<sub>9</sub>Π. We call Π, Π′ *equivalent* if Π ⊂ C<sub>9</sub>Π′ and Π′ ⊂ C<sub>9</sub>Π.
Since Π<sub>X</sub> contains a fat simplex that lies in [0,1]<sup>d</sup>, Π<sub>X</sub> ⊂ g+C(Δ−g) implies ‖L<sub>X</sub>‖ ≤ C, |c<sub>X</sub>| ≤ C.

*The number of parallelepipeds.* Let ℬ ⊂ {Π<sub>X</sub>: X ∈ 𝖸} be a set of pairwise not equivalent parallelepipeds. For Π = Π<sub>X</sub> ∈ ℬ, $`𝖬^{\otimes n}(𝖥_X)\ge(\beta/C_3')^n\tilde p_X^{\otimes n}(𝖥_X)\ge c(1+u)^{-d}\beta^n`$. The sets 𝖥<sub>X</sub> that belong to different elements of ℬ are disjoint. So
```math
\#ℬ\le C(1+u)^d\beta^{-n}.\qquad(8.4)
```
Hence there is a maximal set ℬ of this kind, and every Π<sub>X</sub>, X ∈ 𝖸, is equivalent to an element of ℬ.

*Step 3 (small cubes).* Let X ∈ 𝖸, and let Π = c<sub>Π</sub>+L[−1,1]<sup>d</sup> ∈ ℬ be equivalent to Π<sub>X</sub>. In the coordinates ζ = L<sup>−1</sup>(ξ−c<sub>Π</sub>) we have Π<sub>X</sub> ⊂ C<sub>9</sub>[−1,1]<sup>d</sup>, and the simplices that are fat in Π<sub>X</sub> have a volume ≥ c<sub>2</sub>′ with c<sub>2</sub>′ = c<sub>2</sub>′(n) > 0, since |Π<sub>X</sub>| ≥ C<sub>9</sub><sup>−d</sup>|Π|. Divide C<sub>9</sub>[−1,1]<sup>d</sup> into cubes ϰ of side ≤ μ<sub>1</sub>, where μ<sub>1</sub> = μ<sub>1</sub>(n,𝖺) > 0 is a small constant. There is an n-tuple (ϰ<sub>1</sub>,…,ϰ<sub>n</sub>) of these cubes with $`\tilde p_X^{\otimes n}(𝖥_X\cap\varkappa_1\times\dots\times\varkappa_n)\ge c(1+u)^{-d}`$ (we identify sets in the two coordinate systems). So
$`\tilde p_X(\varkappa_l)\ge c(1+u)^{-d}`$ for all l, and there is a simplex of volume ≥ c<sub>2</sub>′ with vertices ∈ ϰ<sub>l</sub>. If μ<sub>1</sub> is small, the simplex whose vertices are the centres ζ<sub>l</sub> of ϰ<sub>l</sub> has a volume ≥ ½c<sub>2</sub>′. For 1 ≤ l ≤ n let
```math
V_l=\sum\{A_Q:\ Q\in𝒜_a(P),\ Q\cap\varkappa_l\ne\emptyset\}.
```
Then $`V_l(X)\ge\tilde p_X(\varkappa_l)𝖲(X)\ge\lambda:=c(1+u)^{-d}\beta2^{k(a)}m_P`$. So 𝖸 is contained in the union of the sets
```math
𝖸_{\Pi,\varkappa}=\{X\inℝ^n:V_l(X)\ge\lambda\ \text{ for }1\le l\le n\},
```
where Π ∈ ℬ and ϰ runs over the n-tuples of cubes for which the simplex of the centres has a volume ≥ ½c<sub>2</sub>′. There are at most C(1+u)<sup>d</sup> β<sup>−n</sup> of these sets.

*Step 4 (the multilinear inequality).* Fix Π and ϰ, 𝖸<sub>Π,ϰ</sub> ≠ ∅. Let Z = (z,t), z = L<sup>−1</sup>(x+2tc<sub>Π</sub>). In these coordinates the derivation $`e_Q\cdot\nabla_X=\partial_t-2c_Q\cdot\nabla_x`$ is 𝗏<sub>Q</sub>·∇<sub>Z</sub> with 𝗏<sub>Q</sub> = (−2ζ<sub>Q</sub>,1), ζ<sub>Q</sub> = L<sup>−1</sup>(c<sub>Q</sub>−c<sub>Π</sub>).
Let h<sub>l</sub> = (−2ζ<sub>l</sub>,1). The absolute value of the determinant of (h<sub>1</sub>,…,h<sub>n</sub>) is 2<sup>d</sup> d! times the volume of the simplex of the ζ<sub>l</sub>. So ‖𝖧‖+‖𝖧<sup>−1</sup>‖ ≤ C″ with C″ = C″(n). If Q occurs in V<sub>l</sub>, then by (8.3) $`|\zeta_Q-\zeta_l|\le\sqrt d\mu_1+C2^{w_1-u}\le2\sqrt d\mu_1`$, if C<sub>7</sub> is large. Put $`\mu=4\sqrt d\mu_1`$. Then
```math
h_l\cdot\nabla_ZV_l=\mu\sum_{i=1}^n\partial_{Z_i}\Big(\sum_Q\frac{(h_l-𝗏_Q)_i}\mu A_Q\Big)+2^{-2u}\Big(2^{2u}\sum_Q𝗏_Q\cdot\nabla_ZA_Q\Big)
```
(sums over the Q in V<sub>l</sub>), and by (8.2) the hypotheses of Lemma 8.2 hold with C′ = 1, ϖ = 2<sup>−2u</sup>. We choose μ<sub>1</sub> such that μ ≤ μ<sub>0</sub>(n,𝖺,1,C″). Let ς = T<sup>2</sup>; then ϖ<sup>2</sup>ς ≤ 1. The kernel of P′<sub>ς</sub> is $`(4\pi\varsigma)^{-n/2}|\det𝖧|^{-1}\exp(-|𝖧^{-1}Z|^2/4\varsigma)`$.
It is ≥ cT<sup>−n</sup> for |Z| ≤ T and $`\le CT^{-n}e^{-c|Z|^2/T^2}`$ everywhere. So for every point Z<sub>0</sub>
```math
cT^{-n}\lambda^{n𝖺}|\{Z:|Z-Z_0|\le T\}\cap𝖸_{\Pi,\varkappa}|\le P'_\varsigma\Big(\prod_lV_l^{𝖺}\Big)(Z_0)\le C\prod_l\big(P'_\varsigma V_l(Z_0)\big)^{𝖺},\qquad(8.5)
```
where the measure is that of the Z-coordinates.

*Upper bound for the averages.* $`P'_\varsigma V_l(Z_0)\le C\int T^{-1}e^{-c|t-t_0|^2/T^2}\int T^{-d}e^{-c|z-z_0|^2/T^2}𝖲\,dz\,dt`$. For fixed t the inner integral is ∫g(x)𝖲(x,t)dx with $`g(x)=T^{-d}|\det L|^{-1}e^{-c|L^{-1}(x-x_0)|^2/T^2}`$ and some x<sub>0</sub> = x<sub>0</sub>(t). Let ρ = c2<sup>−w<sub>1</sub></sup> T, so that |L<sup>−1</sup>x′| ≤ T for |x′| ≤ ρ, by (8.3). Then g(x) ≤ Cg<sub>2</sub>(x+x′) for |x′| ≤ ρ, where g<sub>2</sub> is defined with c/2 in place of c in the exponent. Hence
$`\int g\,𝖲(\cdot,t)\le C\sup_{B'}|B'|^{-1}\int_{B'}𝖲(x,t)dx`$, the supremum being taken over the balls B′ ⊂ ℝ<sup>d</sup> of radius ρ. Since ρ ≥ 2<sup>b−y</sup> if c<sub>1</sub> is small, Lemma 5.2 gives $`P'_\varsigma V_l(Z_0)\le C^{N+1}2^{k(b)}m_P`$.

*Step 5 (conclusion).* By (8.5) every set 𝖤 = {X: |Z(X)−Z<sub>0</sub>| ≤ T} satisfies
```math
|𝖸_{\Pi,\varkappa}\cap𝖤|\le C\Big(\frac{C^{N+1}2^{k(b)}m_P}\lambda\Big)^{n𝖺}|𝖤|\le C(1+u)^{dn𝖺}\beta^{-n𝖺}C^{2N}2^{-n𝖺(k(a)-k(b))}|𝖤| .
```
These sets are the translates of one ellipsoid of diameter ≤ CT, because ‖L‖, |c<sub>Π</sub>| ≤ C. Integrating over all translates that meet B we get the same bound for B in place of 𝖤. Sum over Π and ϰ. As $`n𝖺\le\frac n{n-1}\le n`$, the powers of β<sup>−1</sup> are at most 2n. □

## 9. The root

In Sections 9 to 11, C, c depend on n, q<sub>\*</sub>, 𝗊′, 𝖺 only (𝗊′ from Section 6, 𝖺 from Section 8). There are further parameters
```math
I\inℕ,\quad\zeta,\delta_5,\delta',\eta,\rho_1,\rho_0,\varepsilon'\in(0,\tfrac14),\quad R_1\ge1,
```
which are chosen in Section 12 in this order, before C<sub>♯</sub>, ε and J. They do not depend on ε and J. C<sub>♯</sub> may depend on all of them.

For I′ ⊂ [0,J) let $`\nu(I')=\sum_{y\in𝒢\cap I'}h(y)^+`$. So ν([y,w)) = D(y,w] for y < w in 𝒢. Because of $`\sum h^+=k(0)-k(J)+\sum h^-`$ and Lemma 4.3(a),(b)
```math
(1-C\varepsilon)k_0\le\nu([0,J))\le(1+C\varepsilon)k_0 .\qquad(9.1)
```
For y ∈ 𝒢, y < J let
```math
t(y)=\tfrac14\big(p^+(y)-y\big),\qquad\Delta_y(u)=\nu([y,y+u))\quad(u\ge0).
```

**Proposition 9.1.** *Let ρ<sub>1</sub> ≤ 1/100, let ε ≤ cε′, and let J be large (depending on all parameters). There is y ∈ 𝒢, y < J, with h(y) > 0 and, for t = t(y):*

* *(R0) k(y) ≥ ρ<sub>1</sub>k<sub>0</sub> and p<sup>+</sup>(y)−y ≥ R<sub>1</sub>;*
* *(R1) λ(y,w] ≤ ε′ν([y,w)) for all w ∈ 𝒢, w > y;*
* *(R2) $`\Delta_y(\delta t)\ge\frac\delta{100}\Delta_y(t)`$ for δ = ½ and for δ = δ′;*
* *(R3) h(w)<sup>+</sup> ≤ 100 ν([y,w)) for all w ∈ 𝒢, y < w < J.*

*Proof.* We show that the levels for which one of the properties fails have together a ν-mass < ½k<sub>0</sub>.

(R0) Let y<sub>0</sub> be the smallest level with k(y<sub>0</sub>) < ρ<sub>1</sub>k<sub>0</sub> (k(J) = 0). All levels with k(y) < ρ<sub>1</sub>k<sub>0</sub> are in [y<sub>0</sub>,J), and $`\nu([y_0,J))=k(y_0)+\sum_{w\ge y_0}h(w)^-\le(\rho_1+C\varepsilon)k_0`$. By Lemma 4.3(d) h(w)<sup>+</sup> ≤ d(w<sup>+</sup> − w)+C. So for p ∈ 𝒮 the levels in [p−R<sub>1</sub>,p) have a mass ≤ CR<sub>1</sub>. All these intervals together have a mass at most $`CR_1\#𝒮\le CR_1C_{\eta,\rho_0}\log(3+J)\le\varepsilon k_0`$, by (4.3), if J is large.

(R1) Let y<sub>1</sub> be the smallest level for which (R1) fails, $`\lambda(y_1,w_1] >\varepsilon'\nu([y_1,w_1))`$; let y<sub>2</sub> be the smallest level ≥ w<sub>1</sub> for which it fails, and so on. The disjoint intervals [y<sub>i</sub>,w<sub>i</sub>) contain all levels for which (R1) fails. So their mass is at most $`\varepsilon'^{-1}\sum_y\lambda(y)\le C\varepsilon\varepsilon'^{-1}k_0`$.

(R2) Fix δ. Let y<sub>1</sub> be the smallest level for which (R2) fails, t<sub>i</sub> = t(y<sub>i</sub>), and let y<sub>i+1</sub> be the smallest level ≥ y<sub>i</sub>+δt<sub>i</sub> for which it fails. The exceptional levels are contained in the union of the intervals [y<sub>i</sub>,y<sub>i</sub>+δt<sub>i</sub>). Their mass is at most $`\frac\delta{100}\sum_i\nu([y_i,y_i+t_i))`$. Let x ∈ [y<sub>i</sub>,y<sub>i</sub>+t<sub>i</sub>). Then x < p<sup>+</sup>(y<sub>i</sub>), hence p<sup>+</sup>(x) = p<sup>+</sup>(y<sub>i</sub>) =: p, and p−y<sub>i</sub> = 4t<sub>i</sub>, p−x ∈ (3t<sub>i</sub>,4t<sub>i</sub>]. So $`t_i\in[\frac14(p-x),\frac13(p-x))`$ and x−y<sub>i</sub> < ⅓(p−x) for all i with this property. Since $`y_{i+1}-y_i\ge\delta t_i\ge\frac\delta4(p-x)`$, there are at most $`1+\frac4{3\delta}\le\frac2\delta`$ such i. So the mass is at most $`\frac1{50}\nu([0,J))`$ for each of the two δ.

(R3) For fixed w let y<sub>w</sub> be the smallest level y < w with $`\nu([y,w))<\frac1{100}h(w)^+`$, if there is one. All levels y for which (R3) fails with this w are in [y<sub>w</sub>,w). So the mass of the union over w is at most $`\frac1{100}\sum_wh(w)^+=\frac1{100}\nu([0,J))`$.

The sum of these numbers is at most $`\big(\rho_1+C\varepsilon+C\frac\varepsilon{\varepsilon'}+(1+C\varepsilon)(\frac1{25}+\frac1{100})\big)k_0<\frac12k_0`$ [editor, B 4]. So by (9.1) there is a level y with h(y) > 0 that has all the properties. □

**From now on y is a level as in Proposition 9.1, t = t(y), Δ = Δ<sub>y</sub>.** We collect the consequences that will be used. Let R<sub>1</sub> ≥ R<sub>0</sub>(η). By (R0) and Lemma 4.6 (with r = 4t)
```math
k(w)\ge\tfrac12\rho_0k_0,\qquad w^+-w\le4\eta t\qquad(w\in𝒢\cap[y,y+2t]).\qquad(9.2)
```
For w ∈ 𝒢, w > y we have Δ(w−y) = D(y,w], and by (R1), since ∑h<sup>−</sup> ≤ ½λ(y,w],
```math
\big|k(y)-k(w)-\Delta(w-y)\big|\le\lambda(y,w]\le\varepsilon'\Delta(w-y).\qquad(9.3)
```
Every cell contributes at least L<sub>0</sub> ≥ C<sub>♯</sub> log<sub>2</sub>(3+J) to λ. So for N ≤ #(𝒢∩[y,w))
```math
C^{N}(3+J)^{C}\le2^{\lambda(y,w]}\quad\text{if }C_\sharp\ge C'(C),\qquad\Delta(w-y)\ge L_0/\varepsilon'\ge C_\sharp/\varepsilon' .\qquad(9.4)
```
If u ∈ (0,2t] and w is the smallest level ≥ y+u, then Δ(u) = Δ(w−y), and w−y ≤ u+4ηt by (9.2). (Note w<sup>−</sup> ∈ [y,y+u).)

## 10. A typical cube

**10.1 Choice of P.**

**Lemma 10.1.** *There is P ∈ 𝒜<sub>y</sub> with $`e_z(P)\le2^{(q_*-1)(k(y)-k(z))+2\lambda(y,z]}e(P)`$ for all z ∈ 𝒢, z > y.*

*Proof.* Fix z. By Lemma 4.3(c) $`\sum_{P\in𝒜_y}e_z(P)\le e(z)\le2^{(q_*-1)(k(y)-k(z))+\lambda(y,z]}e(y)`$. So the P for which the inequality fails for this z satisfy $`\sum e(P)\le2^{-\lambda(y,z]}e(y)\le2^{-L_0}e(y)`$. There are at most J levels z, and J2<sup>−L<sub>0</sub></sup> < 1. □

**10.2 Typical planks.** We fix such a P and use P-coordinates from now on. (All energies e(Q), e<sub>z</sub>(P) are then divided by 2<sup>y(d+2)</sup>, the numbers m<sub>Q</sub>, k(·) do not change, and Lemma 10.1, Propositions 5.1 and 7.1 and Corollary 6.2 keep their form.) The planks T ∈ 𝒯(P) are now disjoint sets of volume 1 and diameter ≤ C (unit cubes after the shear x′ ↦ x′+t′(1,…,1) of the P-coordinates (x′,t′)) [editor, A 7, B 1]. Let C<sub>10</sub> = 4/θ<sub>\*</sub>, and let 𝒯<sup>\*</sup>(P) be the set of the T ∈ 𝒯(P) with
$`S_z^2(P;X_T)>2^{-C_{10}\lambda(y,z]}2^{k(z)}m_P`$ for all z ∈ 𝒢, z > y. By Proposition 5.1 and Lemma 10.1
```math
2^{k(y)}m_P\,\#(𝒯(P)\setminus𝒯^*(P))\le\sum_{z>y}2^{(3-\theta_*C_{10})\lambda(y,z]}e(P)\le J2^{-L_0}e(P)\le\tfrac12e(P)=\tfrac122^{k(y)}m_P\,\#𝒯(P).
```
Let 𝖸 = ⋃<sub>T∈𝒯<sup>\*</sup>(P)</sub> T. Then
```math
|𝖸|=\#𝒯^*(P)\ge\frac{e(P)}{2\cdot2^{k(y)}m_P}>0 .\qquad(10.1)
```
For z ∈ 𝒢, z > y let 𝖸<sub>z</sub> be the set of the points with distance ≤ 2<sup>z−y</sup> from 𝖸. In P-coordinates the cubes Q ∈ 𝒜<sub>z</sub>(P) are in 𝒟<sub>z−y</sub>, so by 2.3(i),(v) w<sub>Q</sub>(X) ≤ Cw<sub>Q</sub>(X+Z) for |Z| ≤ C2<sup>z−y</sup>. Hence, with C<sub>11</sub> = C<sub>10</sub>+1 (and C<sub>♯</sub> large)
```math
S_z^2(P;X)\ge\beta_z2^{k(z)}m_P\quad(X\in𝖸_z),\qquad\beta_z:=2^{-C_{11}\lambda(y,z]} .\qquad(10.2)
```

**10.3 Count.**

**Proposition 10.2.** *Let ε′ ≤ c and ε ≤ cρ<sub>0</sub>. For a ∈ 𝒢, y < a ≤ y+2t:*
```math
|𝖸_a|\le2^{(q_*-\kappa+C\varepsilon')\Delta(a-y)}\,|𝖸| .
```

*Proof.* Let C<sub>12</sub> = C<sub>11</sub>+1. Let z be the smallest level > a with k(a)−k(z) ≥ C<sub>12</sub>λ(y,z]. It exists: z = J has this property, because k(a) ≥ ½ρ<sub>0</sub>k<sub>0</sub>, k(J) = 0, λ(y,J] ≤ Cεk<sub>0</sub>. Let N = #(𝒢∩[a,z)). By (9.4) $`C_4^{N+1}\beta_a^{-1}\le2^{C_{12}\lambda(y,z]}`$, so $`C_4^{N+1}2^{k(z)}\le\beta_a2^{k(a)}`$, and Proposition 7.1 can be used for 𝖸<sub>a</sub> with β = β<sub>a</sub>.

*Claim:* λ(y,b<sup>+</sup>] ≤ Cε′Δ(a−y) for all b ∈ 𝒢, a ≤ b < z. If b > a, then k(a)−k(b) < C<sub>12</sub>λ(y,b]. By (9.3)
```math
\Delta(b-y)\le k(y)-k(b)+\lambda(y,b]\le k(y)-k(a)+(C_{12}+1)\lambda(y,b]\le\Delta(a-y)+(C_{12}+2)\varepsilon'\Delta(b-y),
```
so Δ(b−y) ≤ 2Δ(a−y), which is also true for b = a. By (R3) $`\Delta(b^+-y)=\Delta(b-y)+h(b)^+\le202\,\Delta(a-y)`$, and (R1) gives the claim.

By Lemma 10.1, for a ≤ b < z
```math
2^{k(b)-(q_--1)h(b)}e_{b^+}(P)\le2^{E_b}e(P),\qquad E_b=k(b)-(q_--1)h(b)+(q_*-1)(k(y)-k(b^+))+2\lambda(y,b^+].
```
Since k(b<sup>+</sup>) = k(b)−h(b) and $`(q_*-q_-)h(b)\le\varepsilon h(b)^+\le\lambda(b)`$, $`E_b\le(2-q_*)k(b)+(q_*-1)k(y)+3\lambda(y,b^+]`$. Because of k(b) ≤ k(a)+λ(y,b] and 1 < q<sub>\*</sub> < 2 we get $`E_b\le k(a)+(q_*-1)(k(y)-k(a))+4\lambda(y,b^+]`$. Moreover $`\mu_a(P)\le2^{-\kappa\Delta(a-y)+C\lambda(y,a]}`$ by (6.5), and $`2^{L_0+CN}\beta_a^{-2}\le2^{C\lambda(y,z]}`$. With the claim (for b = z<sup>−</sup> and all other b), Proposition 7.1 and (10.1)
```math
|𝖸_a|\le2^{C\varepsilon'\Delta(a-y)-\kappa\Delta(a-y)}\,2^{-k(a)+(q_*-1)(k(y)-k(a))}\,m_P^{-1}e(P)\le2^{(C\varepsilon'-\kappa)\Delta(a-y)+q_*(k(y)-k(a))}\,2|𝖸| .
```
Finally k(y)−k(a) ≤ (1+ε′)Δ(a−y). □

**10.4 Density.**

**Proposition 10.3.** *Let y < b < a ≤ y+2t, a, b ∈ 𝒢, 2(b−y) ≤ a−y. For every ball B of radius R = 2<sup>a−y</sup>*
```math
|𝖸\cap B|\le2^{-\Delta(a-y)-(q_*-1)\Delta(b-y)+C\varepsilon'\Delta(a-y)}\,|B| .
```

*Proof.* Let X<sub>B</sub> be the centre of B and $`\vartheta(X)=\exp(-(\epsilon_nR^{-1}|X-X_B|)^{1/2})`$. By 2.3(v) |Z| ≤ C2<sup>2j</sup>|Z|<sub>Q</sub> for Q ∈ 𝒟<sub>j</sub>. We choose ϵ<sub>n</sub> > 0 so small that
```math
\vartheta(X+Z)\le e^{|Z|_Q^{1/2}}\vartheta(X)\qquad\text{for }Q\in𝒟_j,\ 2^{2j}\le R .\qquad(10.3)
```
For w ∈ 𝒢, y ≤ w ≤ b, Q ∈ 𝒜<sub>w</sub>(P) (𝒜<sub>y</sub>(P) = {P}) let $`e^\vartheta(Q)=2^{k(w)}m_Q|T|\sum_{T\in𝒯(Q)}\vartheta(X_T)`$, |T| = 2<sup>(w−y)(d+2)</sup>. For these Q (10.3) holds. So, with Y<sub>T</sub>, B<sub>T</sub>, r<sub>T</sub> from Lemma 3.1(b), $`\vartheta(X_T)\le Ce^{r_T^{1/2}}\vartheta(X)`$ for X ∈ B<sub>T</sub>.

*One step.* Let y ≤ w < b, Q ∈ 𝒜<sub>w</sub>(P), and let Q′ run over the elements of 𝒜<sub>w<sup>+</sup></sub> in Q. We claim that for λ > 0
```math
\int_{\{|F_Q|^2>\lambda m_Q\}}\vartheta\,dX\le CK_{q_-}(w^+-w)\,(\lambda m_Q)^{-q_-}\big(2^{k(w^+)}m_Q\big)^{q_--1}\sum_{Q'}\int|G_{Q'}|^2\vartheta\,dX .\qquad(10.4)
```
Tile ℝ<sup>n</sup> by cubes B′ of side R, and let $`\psi_{B'}(X)=\psi(R^{-1}(X-X_{B'}))`$ with ψ from Lemma 2.1(c). Since R<sup>−1</sup> ≤ 2<sup>−2(w<sup>+</sup>−y)</sup>, the functions G<sub>Q′</sub> ψ<sub>B′</sub> have Fourier supports in Θ<sub>A(n)</sub>(Q′), and $`|G_{Q'}\psi_{B'}|^2\le C2^{k(w^+)}m_{Q'}`$. As in the proof of Lemma 4.1, (2.2) and Lemma 2.2 give (10.4) with the set {X ∈ B′: |F<sub>Q</sub>|<sup>2</sup> > λm<sub>Q</sub>} and without ϑ on the left, and with ∫|G<sub>Q′</sub> ψ<sub>B′</sub>|<sup>2</sup> on the right. Multiply by sup<sub>B′</sub> ϑ and sum over B′; as ψ is fast, $`\sum_{B'}(\sup_{B'}\vartheta)|\psi_{B'}|^2\le C\vartheta`$.
On B<sub>T</sub>, T ∈ 𝒯(Q), we have $`|F_Q|^2\ge\frac142^{k(w)}m_Qe^{4r_T^{1/2}}`$. As in the proof of Lemma 3.1(c), with the sets 𝒯<sup>i</sup> of the T with 2<sup>i</sup> ≤ 1+r<sub>T</sub> < 2<sup>i+1</sup>,
```math
|T|\sum_{T\in𝒯(Q)}\vartheta(X_T)\le C\sum_{i\ge0}2^{in}e^{2^{(i+1)/2}}\int_{\{|F_Q|^2\ge\frac142^{k(w)}e^{4(2^i-1)^{1/2}}m_Q\}}\vartheta\,dX ,
```
and (10.4), q<sub>−</sub> > 1, show that this is at most C times the right-hand side of (10.4) for λ = 2<sup>k(w)</sup>. By Lemma 3.1(a) and (10.3) for Q′ (w<sup>+</sup> ≤ b), $`\int|G_{Q'}|^2\vartheta\le Ce^\vartheta(Q')`$. Hence
```math
e^\vartheta(Q)\le2^{L_0-(q_--1)h(w)}\sum_{Q'}e^\vartheta(Q')\qquad(Q\in𝒜_w(P),\ y\le w< b).
```
*The last level.* Iterating, $`e^\vartheta(P)\le2^{\lambda(y,b]-(q_--1)(k(y)-k(b))}\sum_{Q\in𝒜_b(P)}e^\vartheta(Q)`$. By Lemma 3.1(b) e<sup>ϑ</sup>(Q) ≤ C ∫|F<sub>Q</sub>|<sup>2</sup>ϑ for Q ∈ 𝒜<sub>b</sub>(P). For fixed t′, ϑ(·,t′) is constant up to a factor C on balls of radius R = 2<sup>a−y</sup>, so by Lemma 5.2 (for the levels b < a and the functions F<sub>Q</sub>)
```math
\sum_{Q\in𝒜_b(P)}\int|F_Q|^2\vartheta\,dX\le C^{N+1}2^{k(a)}m_P\int\vartheta\,dX\le C^{N+1}2^{k(a)}m_P|B|,\qquad N=\#(𝒢\cap[b,a)).
```
On the other hand $`e^\vartheta(P)=2^{k(y)}m_P\sum_{T\in𝒯(P)}\vartheta(X_T)\ge c2^{k(y)}m_P|𝖸\cap B|`$. Therefore
```math
|𝖸\cap B|\le2^{C\lambda(y,a]}\,2^{-(k(y)-k(a))-(q_--1)(k(y)-k(b))}|B| .
```
By (9.3) k(y)−k(a) ≥ Δ(a−y)−λ(y,a] and $`(q_--1)(k(y)-k(b))\ge(q_*-1)\Delta(b-y)-2\lambda(y,b]`$ (use εΔ(b−y) ≤ λ(y,b]). □

**10.5 Growth.** Let $`\kappa''=\min\big(\frac12,\frac\kappa{2(q_*-1)}\big)`$.

**Corollary 10.4.** *Let ε′ ≤ c. If 36ηt ≤ u ≤ 2t, then Δ(u/3) ≤ (1−κ″)Δ(u).*

*Proof.* Let a be the largest level ≤ y+u, b the smallest level ≥ y+u/3. Then Δ(a−y) ≤ Δ(u), Δ(b−y) = Δ(u/3), and by (9.2) $`2(b-y)\le\frac{2u}3+8\eta t\le u-4\eta t\le a-y`$; y < b < a. Let X<sub>1</sub>, …, X<sub>M</sub> be a maximal set of points of 𝖸 with mutual distances ≥ R = 2<sup>a−y</sup>. The balls B(X<sub>i</sub>,R/2) are disjoint and contained in 𝖸<sub>a</sub>, the balls B(X<sub>i</sub>,R) cover 𝖸. By Propositions 10.3 and 10.2
```math
|𝖸|\le C2^{-\Delta(a-y)-(q_*-1)\Delta(b-y)+C\varepsilon'\Delta(a-y)}|𝖸_a|\le C2^{(q_*-1-\kappa+C\varepsilon')\Delta(a-y)-(q_*-1)\Delta(b-y)}|𝖸| .
```
Since 0 < |𝖸| < ∞ and log C ≤ ε′Δ(a−y) by (9.4), $`(q_*-1)\Delta(b-y)\le(q_*-1-\kappa+C\varepsilon')\Delta(a-y)\le(q_*-1-\frac\kappa2)\Delta(a-y)`$. □

## 11. The chain

**11.1 The radii.** Let t′ ∈ [t/2,t] be a number which is fixed below, and u<sub>i</sub> = 2<sup>−i</sup> t′, 0 ≤ i ≤ I.

**Lemma 11.1.** *Let $`\delta_5=\frac\zeta{4I}`$. There is t′ ∈ [t/2,t] such that $`\Delta((1-\delta_5)u_i)\ge\Delta(u_i)-\zeta\Delta(t)`$ for 0 ≤ i < I.*

*Proof.* Let M = ⌊2I/ζ⌋, so $`(1-\delta_5)^M\ge1-M\delta_5\ge\frac12`$. For fixed i the sum of the numbers $`\Delta(2^{-i}(1-\delta_5)^mt)-\Delta(2^{-i}(1-\delta_5)^{m+1}t)\ge0`$ over 0 ≤ m < M is at most Δ(t). So fewer than ζ<sup>−1</sup> of them are larger than ζΔ(t). Since M ≥ Iζ<sup>−1</sup>, there is m < M for which none of the inequalities (0 ≤ i < I) fails. Take t′ = (1−δ<sub>5</sub>)<sup>m</sup> t. □

For 0 ≤ i ≤ I let a<sub>i</sub> be the smallest level ≥ y+u<sub>i</sub> and a<sub>i</sub>′ the largest level ≤ y+u<sub>i</sub>. We require
```math
\eta\le\tfrac1{1000}\delta_52^{-I} .\qquad(11.1)
```
Then $`4\eta t\le\frac1{100}\delta_5u_i`$ for all i ≤ I, and by (9.2)
```math
u_i\le a_i-y\le\big(1+\tfrac{\delta_5}{100}\big)u_i,\qquad\big(1-\tfrac{\delta_5}{100}\big)u_i\le a_i'-y\le u_i,\qquad\Delta(a_i-y)=\Delta(u_i).\qquad(11.2)
```

**11.2 One link.** *Claim: there is C such that for 0 ≤ i < I*
```math
|𝖸_{a_{i+1}}|\le2^{-n𝖺[\Delta(u_i)-\Delta(u_{i+1})]+(2\zeta+C\varepsilon')\Delta(t)}\,|𝖸_{a_i}| .\qquad(11.3)
```
We use Proposition 8.3 for the set 𝖸<sub>a</sub>, with
```math
a=a_{i+1},\quad u=a-y,\quad T=2^{a_i'-y},\quad w_1=\tfrac12\delta_5u_i=\delta_5u_{i+1},\quad\beta=\beta_a,
```
and b the largest level with $`2^{b-y}\le c_12^{-w_1}T`$. We check the hypotheses. If R<sub>1</sub> is large, then t ≥ ¼R<sub>1</sub> is so large that all constants C (also C<sub>7</sub>, $`\log_2\frac1{c_1}`$) are smaller than $`\frac1{100}\delta_5u_{I}`$.

* *Sizes.* $`T\le2^{u_i}=2^{2u_{i+1}}\le2^{2u}`$. $`u-w_1\ge\frac12u_{i+1}\ge C_7`$. Levels with $`2^{b-y}\le c_12^{-w_1}T`$ exist: y is one, because $`a_i'-y-w_1-\log_2\frac1{c_1}\ge(1-\delta_5)u_i>0`$. Moreover b ≤ a<sub>i</sub>′ ≤ y+t, so (9.2) gives b<sup>+</sup> − b ≤ 4ηt [editor, B 3]. By (11.2) and (9.2) $`b-y\ge a_i'-y-w_1-\log_2\frac1{c_1}-4\eta t\ge(1-\delta_5)u_i`$. In particular b ≥ a, because $`a-y\le\frac12(1+\frac{\delta_5}{100})u_i`$; and b−y ≤ u<sub>i</sub> ≤ t.
* *Slabs.* Let w be the largest level ≤ y+w<sub>1</sub>. By (9.2) and (11.1) $`w-y\ge w_1-4\eta t\ge\frac12w_1`$, so y < w ≤ a. Let $`\mathrm V`$ be a slab of width 2<sup>−w<sub>1</sub></sup> ≤ 2<sup>−(w−y)</sup> (P-coordinates). If Q ∈ 𝒜<sub>a</sub>(P) is in $`\mathrm V`$, then the cube Q″ ∈ 𝒜<sub>w</sub>(P) that contains Q lies in the slab with the same centre and the width $`(1+\sqrt d)2^{-(w-y)}\le C_s2^{-(w-y)}`$. By (6.5) the sum in (8.1) is at most

  $`\displaystyle 2^{-\kappa\Delta(w-y)+C\lambda(y,w]}m_P .`$

  Here $`\Delta(w-y)\ge\Delta(\frac12w_1)\ge\Delta(\delta't)`$ with δ′ = ¼δ<sub>5</sub> 2<sup>−I</sup>, and (R2) gives $`\Delta(w-y)\ge\frac{\delta'}{100}\Delta(t)`$. On the other hand a−y ≤ t, so λ(y,w] ≤ λ(y,a] ≤ ε′Δ(t) and $`\log_2\frac1{c_1\beta_a}\le C\varepsilon'\Delta(t)`$. So (8.1) holds if ε′ ≤ cκδ′.
* *Lower bound.* $`S_a^2(P;\cdot)\ge\beta_a2^{k(a)}m_P`$ on 𝖸<sub>a</sub> is (10.2).

By (9.4) and (R1) all factors (1+u)<sup>C</sup>, β<sub>a</sub><sup>−2n</sup>, C<sup>N</sup> in Proposition 8.3 are at most 2<sup>Cε′Δ(t)</sup> (N ≤ #(𝒢∩[y,b)), b−y ≤ t). By (9.3) and Lemma 11.1
```math
k(a)-k(b)\ge\Delta(b-y)-\Delta(a-y)-2\varepsilon'\Delta(t)\ge\Delta(u_i)-\zeta\Delta(t)-\Delta(u_{i+1})-2\varepsilon'\Delta(t).
```
So $`|𝖸_a\cap B|\le2^{-n𝖺[\Delta(u_i)-\Delta(u_{i+1})]+(2\zeta+C\varepsilon')\Delta(t)}|B|`$ for every ball B of radius T ($`n𝖺\le\frac n{n-1}<2`$). Let X<sub>1</sub>, …, X<sub>M</sub> be a maximal set of points of 𝖸<sub>a</sub> with mutual distances ≥ T. The balls B(X<sub>l</sub>,T) cover 𝖸<sub>a</sub>. The balls B(X<sub>l</sub>,T/2) are disjoint, and they are contained in 𝖸<sub>a<sub>i</sub>′</sub>, because 2<sup>a−y</sup> ≤ ½T. Hence $`|𝖸_a|\le C\max_B\frac{|𝖸_a\cap B|}{|B|}\,|𝖸_{a_i'}|`$, and 𝖸<sub>a′<sub>i</sub></sub> ⊂ 𝖸<sub>a<sub>i</sub></sub>. This proves (11.3).

**11.3 Contradiction.** We multiply (11.3) over 0 ≤ i < I and use |𝖸| ≤ |𝖸<sub>a<sub>I</sub></sub>| and Proposition 10.2 for a<sub>0</sub> (a<sub>0</sub>−y ≤ 2t):
```math
|𝖸|\le2^{-n𝖺[\Delta(u_0)-\Delta(u_I)]+I(2\zeta+C\varepsilon')\Delta(t)+(q_*-\kappa+C\varepsilon')\Delta(u_0)}\,|𝖸| .
```
Since 0 < |𝖸| < ∞, the exponent is not negative. By (R2) with δ = ½, $`\Delta(t)\le200\Delta(\frac t2)\le200\Delta(u_0)`$. By Corollary 10.4, $`\Delta(u_{i+2})\le\Delta(\frac13u_i)\le(1-\kappa'')\Delta(u_i)`$ (as u<sub>i</sub> ≥ 36ηt by (11.1)), so $`\Delta(u_I)\le(1-\kappa'')^{\lfloor I/2\rfloor}\Delta(u_0)`$. Divide by Δ(u<sub>0</sub>) > 0:
```math
\kappa+n𝖺-q_*\le2(1-\kappa'')^{\lfloor I/2\rfloor}+400I\zeta+CI\varepsilon' .\qquad(11.4)
```

## 12. The parameters; end of the proof

**12.1 The condition on q<sub>\*</sub>.** We need 𝗊′ ∈ (q<sub>\*</sub>,q(n−1)) and $`𝖺<\frac1{n-1}`$ with
```math
5\gamma:=\kappa+n𝖺-q_*>0,\qquad\kappa=\frac{𝗊'-q_*}{\max(𝗊'-1,\frac12)} .\qquad(12.1)
```
We have q(n) < q(n−1). For 4 ≤ n ≤ 6 this is $`\frac{n+1}{n-1}<\frac n{n-2}`$; for n ≥ 7 it is equivalent to $`\frac n{n-1}<q(n-1)`$, and $`q(n-1)>\frac{n-2}{n-3}>\frac n{n-1}`$ by (13.1). So, because of q<sub>\*</sub> < q(n), numbers 𝗊′ ∈ (q<sub>\*</sub>,q(n−1)) exist. Let 𝗊′ → q(n−1), $`𝖺\to\frac1{n-1}`$.

* If 4 ≤ n ≤ 6, then $`q(n-1)-1=\frac2{n-2}\ge\frac12`$, and $`\kappa\to\frac{n-2}2\big(\frac n{n-2}-q_*\big)=\frac n2-\frac{n-2}2q_*`$. In the limit 5γ becomes $`\frac n2+\frac n{n-1}-\frac n2q_*=\frac n2\big(\frac{n+1}{n-1}-q_*\big)=\frac n2(q(n)-q_*)>0`$.
* If n ≥ 7, then $`q(n-1)-1\le q(6)-1=\frac25<\frac12`$, and κ → 2(q(n−1)−q<sub>\*</sub>). In the limit 5γ becomes $`2q(n-1)+\frac n{n-1}-3q_*=3(q(n)-q_*)>0`$.

So 𝗊′ and 𝖺 with (12.1) exist. They depend on n and q<sub>\*</sub> only.

**12.2 Order of the choices.**

1. 𝗊′, 𝖺 as in (12.1). This fixes κ, κ″, γ, 𝔇′<sub>𝗊′</sub>, and all constants C, c in Sections 9 to 11.
2. I even with 2(1−κ″)<sup>I/2</sup> ≤ γ.
3. ζ ∈ (0,¼) with 400Iζ ≤ γ; $`\delta_5=\frac\zeta{4I}`$, δ′ = ¼δ<sub>5</sub> 2<sup>−I</sup>.
4. η with (11.1).
5. ρ<sub>1</sub> = 1/100 and ρ<sub>0</sub> = 2<sup>−C/η</sup> ρ<sub>1</sub>, such that Lemma 4.6 holds.
6. ε′ so small that CIε′ ≤ γ in (11.4), ε′ ≤ cκδ′ (11.2), and ε′ ≤ c as required in Section 10.
7. R<sub>1</sub> ≥ R<sub>0</sub>(η) so large that the condition in 11.2 holds; C<sub>♯</sub> so large that (9.4), (10.2), Proposition 4.5 and the other places where this is required are satisfied.
8. ε small: ε ≤ ε<sub>0</sub>, ε ≤ cρ<sub>0</sub> (Propositions 4.5, 10.2 and Lemma 4.6), ε ≤ cε′ (Proposition 9.1). This fixes q<sub>±</sub> and L<sub>0</sub>(·).
9. J large with (4.3).

**12.3 End.** Suppose that Theorem L is true in ℝ<sup>n−1</sup> (for n = 4: [R, Part I, Theorem 1] for ℝ<sup>3</sup>), but not in ℝ<sup>n</sup>. By 2.8 1 < q<sub>\*</sub> < q(n). With the parameters just chosen, Sections 4 to 11 give (11.4), so 5γ ≤ 3γ, which is impossible. Hence q<sub>\*</sub> ≥ q(n), and Theorem L holds in ℝ<sup>n</sup>. By induction it holds for all n ≥ 4. □

## 13. Remarks

**13.1 The numbers q(n).** We claim
```math
q(m)>\frac{m-1}{m-2}\quad(m\ge4),\qquad q(m)<\frac{m+1}{m-1}\quad(m\ge7).\qquad(13.1)
```
For m = 4, 5, 6 the first inequality is (m+1)(m−2) > (m−1)<sup>2</sup>, i.e. m > 3. Let m ≥ 7, and suppose that it holds for m−1. Then, by the convexity of 1/x,
```math
q(m)-1>\frac23\cdot\frac1{m-3}+\frac13\cdot\frac1{m-1}\ge\frac1{\frac23(m-3)+\frac13(m-1)}=\frac1{m-\frac73}>\frac1{m-2}.
```
For the second inequality use $`q(m-1)\le\frac m{m-2}`$: $`q(m)-1\le\frac13\big(\frac4{m-2}+\frac1{m-1}\big)<\frac2{m-1}`$ for m > 6.

**13.2 What the theorem settles and what it does not.**

* For n = 4, 5, 6 and all $`2\le p<\frac{2(n+1)}{n-1}`$ the factor δ<sup>−ϵ</sup> in the ℓ<sup>2</sup> decoupling inequality of Bourgain and Demeter (arXiv:1403.5335) can be replaced by $`\exp(C(\log(3+\log\frac1\delta))^C)`$, for all functions whose Fourier transform vanishes outside the union of their regions; this is the Corollary in 13.2a [editor, A 1]. For n ≥ 7 this is proved for p < 2q(n), which is less than the critical exponent.
* It is *not* proved that the factor can be replaced by a constant for $`\frac{2(n-1)}{n-2}\le p<p_c(n)`$. *For every n ≥ 4 the later text `NOTE-BEYOND-THE-ENERGY-EXPONENT.md` proves this in a small part at the left end of this range [editor].* For $`p<\frac{2(n-1)}{n-2}`$ this is [R, Part I, Theorem 1].
* The restriction p < 2q(n) for n ≥ 7 comes only from Proposition 6.1. If Proposition 6.1 were true with κ′ = 𝗊′−1 also for 𝗊′ < 3/2, the rest of the proof would give the theorem for all p < p<sub>c</sub>(n) and all n.
* The proof is by contradiction. It gives no value for C in (1.2).
* The loss comes from the following places: the pigeonholing of heights and slab masses at each level (Lemma 4.2), refined decoupling (Proposition 2.4), the passage from the restricted to the strong inequality (Lemma 2.3), the number of parallelepipeds in Proposition 8.3, the constant factors at each of the (log J)<sup>O(1)</sup> levels [editor, A 6], and the induction on n.

**13.2a The inequality of Bourgain and Demeter** [editor, A 1]. The following corollary and its proof are taken from report A.

**Corollary.** *Let n ≥ 4, 2 ≤ p < 2q(n). There is C = C(n,p) such that for all 0 < δ ≤ 1 and all f ∈ L<sup>2</sup>(ℝ<sup>n</sup>) whose Fourier transform vanishes outside the union of the regions θ ∈ 𝒫<sub>δ</sub> of Bourgain and Demeter (the parts |η−|ξ|<sup>2</sup>| ≤ 2δ over the cubes $`C_\theta=c+[-\frac12\delta^{1/2},\frac12\delta^{1/2}]^{n-1}`$, $`c\in\frac12\delta^{1/2}ℤ^{n-1}\cap[-\frac12,\frac12]^{n-1}`$),*
```math
\|f\|_p\le\exp\big(C(\log(3+\log\tfrac1\delta))^C\big)\Big(\sum_{\theta\in𝒫_\delta}\|f_\theta\|_p^2\Big)^{1/2},
```
*where f<sub>θ</sub> is the Fourier restriction of f to θ.*

*Proof.* Let s = ½δ<sup>1/2</sup>. The faces of the cubes C<sub>θ</sub> lie on the hyperplanes ξ<sub>i</sub> ∈ sℤ, so C<sub>θ</sub> is a union of 2<sup>n−1</sup> cubes κ of side s of this grid. For each grid cube κ that lies in some C<sub>θ</sub> choose one such θ = θ(κ), and let f<sub>κ</sub> = 1<sub>κ</sub>(D<sub>x</sub>)f, the function with the Fourier transform 1<sub>κ</sub>(ξ)f̂(ξ,η). Then f = ∑f<sub>κ</sub>. Since |η−|ξ|<sup>2</sup>| ≤ 2δ on the support of f̂, we have f<sub>θ</sub> = 1<sub>C<sub>θ</sub></sub>(D<sub>x</sub>)f and f<sub>κ</sub> = 1<sub>κ</sub>(D<sub>x</sub>)f<sub>θ(κ)</sub>. The operator 1<sub>κ</sub>(D<sub>x</sub>) is a product of n−1 one-dimensional interval multipliers, so ‖f<sub>κ</sub>‖<sub>p</sub> ≤ C‖f<sub>θ(κ)</sub>‖<sub>p</sub>, and each θ is used at most 2<sup>n−1</sup> times.

Let J ≥ 0 with $`2^{-J}\le\delta^{1/2}<2^{1-J}`$. Then s < 2<sup>−J</sup>, 2δ < 8·4<sup>−J</sup>, the centres of the κ lie in (−1,1)<sup>n−1</sup>, and a dyadic cube of side 2<sup>−J</sup> contains at most 2<sup>n−1</sup> of them. So after a division into C(n) classes and Galilean transformations (last sentence of 2.2) the f<sub>κ</sub> form J-families with a constant A(n). They need not be Schwartz functions: apply Theorem L to f<sub>κ</sub>(X)χ(ϵX), χ a Schwartz function with χ̂ ∈ C<sub>c</sub><sup>∞</sup>, χ(0) = 1 = ‖χ‖<sub>∞</sub>, and let ϵ → 0. Finally $`J\le1+\frac12\log_2\frac1\delta`$. □

(The union of these regions does not always contain the whole δ-neighbourhood of the paraboloid over the cube; see the remark after [R, Part I, Corollary 2].)

**13.3 Credits.** Decoupling with δ<sup>−ϵ</sup>: J. Bourgain and C. Demeter. Refined decoupling: L. Guth, A. Iosevich, Y. Ou and H. Wang, arXiv:1808.09346v1, Theorem 4.2 (with the number of wave packets in place of the square function); found independently by X. Du and R. Zhang, as stated there. The form with the square function as a weight is [R, Part II, Proposition 3.1]; see the remark at the end of [R, II.3] for its relation to A. Carbery, M. Iliopoulou and H. Wang, and compare (11) in A. Carbery, Z. K. Li, Y. Pang and P.-L. Yung, arXiv:2510.04345v2. The masses of slabs along a tree of frequency cells, and the almost orthogonality in the direction transversal to a slab in which the overlap is the mass of the slab, are due to K. Yang (arXiv:2612.31158v1, Section 5.3 and Lemmas 6.15, 6.17, 6.18), who proved an estimate without loss for exponential sums on the square torus for 2 ≤ p < 4 (Theorem 1.5). The bound in 7.4, in which the overlap is the mass of a slab, is a version of this orthogonality. Lower-dimensional (refined) decoupling for frequencies in a slab, as in 6.1, with a loss R<sup>ϵ</sup>: X. Du, Y. Ou, K. Ren and R. Zhang, arXiv:2309.04501v1, Theorem 1.2(a) [editor, A 4]. Multilinear Kakeya inequalities and the heat flow method: J. Bennett, A. Carbery, T. Tao (arXiv:math/0509262). The contradiction argument at the supremum q<sub>\*</sub> of the good exponents, joint typicality (Proposition 5.1), the count of balls (Proposition 7.1) and the chain of Section 11 were found for this note; we have not seen them in this form in the literature, but we did not make a systematic search for them.

## Appendix. Proof of Lemma 8.2

This is the proof of [R, Part I, Lemma 6.1] in the case k = n, ι(j) = j. Constants depend on n, 𝖺, C′, C″, C‴. Let ∇′ = (h<sub>1</sub>·∇,…,h<sub>n</sub>·∇), so Δ′ = ∇′·∇′. For s > 0 let v<sub>l</sub>(s) = P′<sub>s</sub> v<sub>l</sub> > 0, 𝗁<sub>jl</sub>(s) = P′<sub>s</sub> H<sub>jl</sub>, 𝗁<sub>j0</sub>(s) = P′<sub>s</sub> J<sub>j</sub>. Then |𝗁<sub>jl</sub>| ≤ C′v<sub>j</sub>, |𝗁<sub>j0</sub>| ≤ C‴v<sub>j</sub>, and the hypothesis holds for the evolutions. (The hypothesis is an identity of tempered distributions, P′<sub>s</sub> commutes with constant coefficient derivatives on 𝒮′, and for s > 0 all terms are smooth functions [editor, B 5].) Put
```math
X_l=\nabla'\log v_l=(X_{l1},\dots,X_{ln}),\quad V=\prod_lv_l^{𝖺},\quad\varphi_{jl}=𝗁_{jl}/v_j\ (0\le l\le n),\quad\Psi=V\Big(1-\epsilon\sum_{j,l\ge1}\varphi_{jl}^2\Big)
```
with 0 < ϵ ≤ (2n<sup>2</sup>C′<sup>2</sup>)<sup>−1</sup>, so that ½V ≤ Ψ ≤ V.

*The function V.* Since $`\partial_s\log v_l=\Delta'\log v_l+|X_l|^2`$,
```math
(\partial_s-\Delta')V=V\sum_{j=1}^n𝖰(X_{1j},\dots,X_{nj}),\qquad𝖰(x_1,\dots,x_n)=𝖺\sum_lx_l^2-𝖺^2\Big(\sum_lx_l\Big)^2 .
```
For every j, $`(\sum_{l\ne j}x_l)^2\le(n-1)\sum_{l\ne j}x_l^2`$, and 𝖺(n−1) < 1. Hence there are c<sub>Q</sub>, C<sub>Q</sub> > 0, depending on n, 𝖺, with $`𝖰(x)\ge c_Q\sum_lx_l^2-C_Qx_j^2`$. We use this in the direction j.

*The correction.* For solutions 𝗁 and v > 0 of the heat equation $`(\partial_s-\Delta')(𝗁/v)=2\nabla'(𝗁/v)\cdot\nabla'\log v`$. Therefore
```math
(\partial_s-\Delta')\Psi=\Big(1-\epsilon\sum\varphi_{jl}^2\Big)(\partial_s-\Delta')V+\epsilon V\sum_{j,l\ge1}\Big(2|\nabla'\varphi_{jl}|^2-4\varphi_{jl}\nabla'\varphi_{jl}\cdot X_j+4\varphi_{jl}\nabla'\varphi_{jl}\cdot\nabla'\log V\Big),
```
and with |φ<sub>jl</sub>| ≤ C′, |∇′ log V| ≤ 𝖺 ∑|X<sub>l</sub>|,
```math
(\partial_s-\Delta')\Psi\ge V\Big[\tfrac12c_Q\sum_l|X_l|^2-C_Q\sum_jX_{jj}^2+\epsilon\sum_{j,l\ge1}|\nabla'\varphi_{jl}|^2-C\epsilon\sum_l|X_l|^2\Big].\qquad\text{(A.1)}
```
*The almost constant directions.* By the hypothesis for the evolutions
```math
X_{jj}=\frac{h_j\cdot\nabla v_j}{v_j}=\mu\sum_{l\ge1}\big(\partial_l\varphi_{jl}+\varphi_{jl}\,\partial_l\log v_j\big)+\varpi\varphi_{j0},\qquad|\varphi_{j0}|\le C''' .
```
As |∇f| ≤ C|∇′f|, $`X_{jj}^2\le C\mu^2\big(\sum_l|\nabla'\varphi_{jl}|^2+|X_j|^2\big)+C\varpi^2`$. Choose first ϵ so small that the last term in (A.1) is at most ⅛c<sub>Q</sub> ∑|X<sub>l</sub>|<sup>2</sup>, and then μ<sub>0</sub> so small that for μ ≤ μ<sub>0</sub> the terms with μ<sup>2</sup> are at most $`\frac12\epsilon\sum|\nabla'\varphi_{jl}|^2+\frac18c_Q\sum|X_l|^2`$. These choices do not depend on C‴. Then
$`(\partial_s-\Delta')\Psi\ge-C\varpi^2V\ge-2C\varpi^2\Psi`$.

*Conclusion.* So $`s\mapsto e^{2C\varpi^2s}P'_{\varsigma-s}\Psi(s)(X)`$ is non-decreasing on (0,ς). (Differentiate $`\int p'_{\varsigma-s}(X-Y)\Psi(s,Y)\chi(Y/\varrho)dY`$ with a cutoff function χ ≥ 0; Ψ is bounded, and the terms with derivatives of χ tend to 0 for ϱ → ∞, locally uniformly in s ∈ (0,ς).) For s → ς the limit is $`e^{2C\varpi^2\varsigma}\Psi(\varsigma,X)\le e^{2C\varpi^2\varsigma}\prod(P'_\varsigma v_l(X))^{𝖺}`$. For s → 0 Fatou's lemma and Ψ ≥ ½V give the lower bound ½P′<sub>ς</sub>(∏v<sub>l</sub><sup>𝖺</sup>)(X). □
