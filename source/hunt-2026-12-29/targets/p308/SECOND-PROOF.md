*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build) that was given only the statement and the open literature. It is an independent second proof of the theorem of `RESULT-EVERY-DENSITY.md`, finished before that text was published. The constant in its Theorem 1 may depend on the energy, and the power of W is absolute (about 3500 with the constants written here). The coordinating AI agent read it line by line and found no gap, and compared the theorem quoted in 10.4 with the source of arXiv:2110.00097v2. Another AI agent audited it line by line (`AUDIT-SECOND-PROOF.md`: valid); the clarifications that its remarks 2 to 8 ask for are worked in. The addendum `ADDENDUM-LOG-MOMENT.md` replaces the moment condition by a logarithmic one. The text is not refereed, and no human has checked it. sha256 of the original file: 3b189b26811a0bb8c4d3d7aca6c2e494c7cc3ea5895cd4e4dd9250d899c7fb74; besides these clarifications only the lines under the title and two names of folders are changed here.*

*Display version of 31 December 2026: simple formulas are written as plain text, because GitHub renders only a limited number of formulas per page. The content is unchanged.*

# RESULT — a polynomial lower bound for the smallest Lyapunov exponent of the Anderson model on strips

30 December 2026.

**Verdict: proved.** For every bounded density with some finite moment and every real energy, with an absolute exponent. The proof below is complete; it has not been refereed.

This is an independent proof. I was given only the statement, and I read no other text of this collection on the problem.

## 0. Statement and plan

Setting: H = A+V on ℤ×ℤ<sub>W</sub>, W ≥ 3, A the adjacency matrix, V<sub>x</sub> i.i.d. with density ρ, ‖ρ‖<sub>∞</sub> < ∞, $`\int|v|^b\rho\,dv<\infty`$ for some b > 0. γ<sub>W</sub>(E) ≥ 0 is the smallest non-negative Lyapunov exponent of the transfer matrices of Hu = Eu.

**Theorem 1.** There is an absolute constant C such that for every such ρ and every E ∈ ℝ there is c = c(ρ,E) > 0 with
```math
\gamma_W(E)\ge c\,W^{-C}\qquad\text{for all }W\ge3 .
```

**Plan.** We distinguish two cases.

* **(H2)** ρ = 0 a.e. on (E−4,E+4). This is an easy case (subsection 10.5).
* (H2) fails. Then ρ ≥ κ<sub>0</sub> > 0 on a compact set 𝖠 of positive measure in (E−4,E) or in (E,E+4).

In the second case the strip is divided into tiles, and a small random fraction of the tiles contains a *cell*: a disc-like region of radius ℓ ∼ log log W in which the potentials are resampled so that (i) there is a bound state at energy E localised near one site, the *root*; (ii) the region is surrounded by an absorbing ring; (iii) conditionally on the rest, the potential of the root has essentially a Cauchy law P<sub>σ</sub>(·−c), restricted to 𝖠, where σ is a power of 1/log W and c is a *random* centre. If the root had exactly the Cauchy law, averaging over it would be the same as putting the complex potential c−iσ at the root ("opening the port"). An open root absorbs waves; with an open root in a positive fraction (up to W<sup>−o(1)</sup>) of the tiles, waves in the strip decay on a scale W<sup>C</sup> (11.3–11.8). The price for replacing the real root by the open one is measured by a quadratic form Q(f) of the scattering matrix, with a linear profile f (Section 2); by Proposition 8.2 closing one root costs only a factor 1+2δ/k if there are k open roots, so closing all of them costs a small power of the number of tiles, which is less than the gain m<sup>−1/2</sup> from the linear profile (subsection 11.9).

The main difficulty is that for a general bounded density the set 𝖠 may have gaps at every scale, and the environment of the cell, about which nothing is known, may try to exploit them. This is excluded by the ring lemma (Proposition 7.1) and by averaging over the centre c (Proposition 8.2).


## 1. Conventions

C, c are absolute constants which may change from line to line; K, K<sub>1</sub>, … are constants ≥ 1 depending only on ρ, E (and on parameters already fixed in terms of ρ, E). **Exponents of W are always absolute.** $`P_w(v)=\frac{w}{\pi(v^2+w^2)}`$. $`\mathrm{Im}\,M=(M-M^*)/2i`$ for matrices.

**1.1 Passive matrices.** A complex *symmetric* matrix ℒ is *passive* if −Im ℒ ≥ 0. For Λ a finite set of sites put
```math
ℒ_\Lambda=A_\Lambda+\mathrm{diag}(V_x-E-i\sigma_x),\qquad \sigma_x\ge0,\qquad G=ℒ_\Lambda^{-1}.
```
Sites with σ<sub>x</sub> > 0 are *ports*. From $`G-G^*=G^*(ℒ^*-ℒ)G`$ we get
```math
\mathrm{Im}\,G=G^*(-\mathrm{Im}\,ℒ)G=G(-\mathrm{Im}\,ℒ)G^* .\qquad(1.1)
```
Consequently, if −Im ℒ ≥ s 1<sub>Y</sub> for a set Y of indices, then $`s\sum_{a\in Y}|G_{ay}|^2\le\mathrm{Im}\,G_{yy}`$ for every y, and $`\|1_YG1_Y\|\le1/s`$.

**1.2 One diagonal entry.** Let the diagonal entry at y be v−E (v real or Im v < 0), everything else fixed. If the matrix with row and column y removed is invertible, then
```math
G_{yy}(v)=\frac1{v-\zeta},\quad \mathrm{Im}\,\zeta\ge0,\qquad G(v)=G(z)-(v-z)\,G(z)e_ye_y^{T}G(v),\qquad(1.2)
```
with ζ independent of v. Hence every number k<sup>T</sup> G(v)l is of the form $`(\alpha v+\beta)/(v-\zeta)`$ with Im ζ ≥ 0. For l = e<sub>y</sub> one has α = 0.

**1.3 Null sets.** For a finite set X of sites let 𝒩<sub>X</sub> ⊂ ℝ<sup>X</sup> be the set of V with $`\det(A+V-E)_X=0`$. This determinant is a polynomial in which $`\prod_{x\in X}V_x`$ has the coefficient 1, so |𝒩<sub>X</sub>| = 0. *Let F ⊂ X, $`(V_x)_{x\in X\setminus F}\notin𝒩_{X\setminus F}`$, and let the diagonal entries on F be arbitrary numbers with negative imaginary part. Then ℒ<sub>X</sub> is invertible.* Indeed, if ℒ<sub>X</sub> ψ = 0, then $`\mathrm{Im}\langle\psi,ℒ_X\psi\rangle=0`$ gives ψ = 0 on F, so $`(A+V-E)_{X\setminus F}\psi=0`$ and ψ = 0. The null set does not depend on the entries on F; so these may be functions of the other potentials, as is the entry of an open root (subsection 5.6). In what follows only finitely many such matrices occur at a time, and the real potentials always have a joint density (in Section 11: given the marks); the exceptional null sets are discarded without further mention. In particular, in Sections 5–9 the words “every exterior” and “every V<sub>I<sup>♭</sup></sub>” mean: for almost every value of the real potentials concerned, and for all values of the entries with negative imaginary part; this is all that is used in Section 11.

*References.* (5.1) is a formula, 5.1 a subsection, Lemma 5.1 a lemma.

## 2. Closing one port

Let ℒ = ℒ<sub>Λ</sub>, P = {σ<sub>x</sub> > 0}, Γ = diag(σ<sub>x</sub>), and $`S=1+2i\Gamma^{1/2}G\Gamma^{1/2}`$ on ℓ<sup>2</sup>(P). S is symmetric, and unitary by (1.1). For f: P → ℝ put
```math
Q(f)=\tfrac12\sum_{j,k\in P}|S_{jk}|^2(f_j-f_k)^2,\qquad M_a(f)=\sum_{j\in P}|S_{ja}|^2(f_j-f_a)^2,\qquad \sum_{a\in P}M_a(f)=2Q(f).
```

Let x ∈ P have diagonal entry ξ−E, ξ = c−iσ, let ζ be the number of (1.2) for y = x, and $`q=\xi-\zeta=1/G_{xx}`$. For real v let Q′(v) be the same quantity for the system in which x is *closed* with real potential v (diagonal entry v−E; ports P′ = P∖{x}; function f|<sub>P′</sub>).

**Lemma 2.1.** For every probability density ϖ on ℝ, if Im ζ > 0,
```math
\int Q'(v)\varpi(v)\,dv\le Q(f)+|\mu|\,M_x(f),\qquad \mu=\frac{q^2}{\sigma}\Big(\int\frac{\varpi(v)\,dv}{v-\zeta}-\frac1q\Big).\qquad(2.1)
```
If Im ζ = 0 then M<sub>x</sub>(f) = 0 and Q′(v) = Q(f) for all v ≠ ζ. Moreover
```math
M_x(f)=\sum_{j\in P'}4\sigma_j(f_j-f_x)^2|t_j|^2,\qquad t_j=\sqrt\sigma\,G_{jx}.\qquad(2.2)
```

*Proof.* (2.2) is the definition of S. Let G<sup>(x)</sup> be the inverse of ℒ with row and column x removed, p the indicator of the neighbours of x, $`B=1+2i\Gamma^{1/2}G^{(x)}\Gamma^{1/2}`$ (symmetric and unitary on ℓ<sup>2</sup>(P′)), and $`𝗀=\Gamma^{1/2}G^{(x)} p`$. Then $`\zeta=E+p^TG^{(x)} p`$ and by (1.1) $`\mathrm{Im}\,\zeta=|𝗀|^2:=\sum_{j\in P'}|𝗀_j|^2`$. Since $`\overline{G^{(x)}}=(G^{(x)})^*`$, (1.1) gives $`\overline{G^{(x)}}+2iG^{(x)}\Gamma\overline{G^{(x)}}=G^{(x)}`$, that is $`B\bar{𝗀}=𝗀`$. By the Schur formula, $`S_{jk}=B_{jk}+2i𝗀_j𝗀_k/q`$ for j, k ∈ P′, $`S_{jx}=-2i\sqrt\sigma\,𝗀_j/q`$; for the closed system q is replaced by v−ζ. If 𝗀 = 0 the second claim follows. Let 𝗀 ≠ 0, $`f^*=\sum|𝗀_j|^2f_j/|𝗀|^2`$, F = f−f<sup>\*</sup>,
```math
\eta=\sum_{j\in P'}|𝗀_j|^2F_j^2,\qquad \kappa'=\sum_{j,k\in P'}\overline{B_{jk}}\,𝗀_jF_j\,𝗀_kF_k,\qquad |\kappa'|\le\eta .
```
For a complex number r ≠ 0 in place of q expand $`|B_{jk}+2i𝗀_j𝗀_k/r|^2=|B_{jk}|^2+4|𝗀_j𝗀_k|^2|r|^{-2}-4\,\mathrm{Im}(\overline{B_{jk}}𝗀_j𝗀_k/r)`$ and $`(f_j-f_k)^2=F_j^2+F_k^2-2F_jF_k`$. Using $`\sum_j|𝗀_j|^2F_j=0`$ and $`\sum_k\overline{B_{jk}}𝗀_k=\overline{𝗀_j}`$ we get
```math
\tfrac12\sum_{j,k\in P'}\Big|B_{jk}+\frac{2i𝗀_j𝗀_k}r\Big|^2(f_j-f_k)^2=Q_\infty+\frac{4\eta|𝗀|^2}{|r|^2}-4\,\mathrm{Im}\frac{\eta-\kappa'}r,\qquad Q_\infty=\tfrac12\sum_{j,k\in P'}|B_{jk}|^2(f_j-f_k)^2 .
```
For r = v−ζ: $`\mathrm{Im}(1/r)=|𝗀|^2/|r|^2`$, so $`Q'(v)=Q_\infty+4\,\mathrm{Im}\frac{\kappa'}{v-\zeta}`$. For r = q: $`\mathrm{Im}(1/q)=(\sigma+|𝗀|^2)/|q|^2`$, so
```math
Q(f)=Q_\infty+4\,\mathrm{Im}\frac{\kappa'}q-\frac{4\sigma\eta}{|q|^2}+M_x(f),\qquad M_x(f)=\frac{4\sigma}{|q|^2}\sum_{j\in P'}|𝗀_j|^2(f_j-f_x)^2\ge\frac{4\sigma\eta}{|q|^2}.
```
Subtracting, $`\int Q'\varpi-Q(f)\le4\eta\,\big|\int\frac{\varpi}{v-\zeta}-\frac1q\big|\le|\mu|M_x(f)`$. ∎

## 3. Two weights on a set of positive measure, and one ring variable

**3.1 The set 𝖠.** Assume that (H2) fails: $`\{v:|v-E|<4,\rho(v)>0\}`$ has positive measure. Then there are κ<sub>0</sub> ∈ (0,1] and a compact set 𝖠 of positive measure with ρ ≥ κ<sub>0</sub> on 𝖠 and 𝖠 ⊂ (E−4,E) or 𝖠 ⊂ (E,E+4). Fix them.

**3.2 Root weight and ring weight.**

**Lemma 3.1 (root weight).** There is a measurable a: ℝ → [0,1], a > 0 a.e. on 𝖠, a = 0 a.e. off 𝖠, such that $`𝒜(\zeta)=\int\frac{a(v)\,dv}{v-\zeta}`$ satisfies |𝒜(ζ)| ≤ π for Im ζ > 0.

*Proof* (a classical construction). Let $`𝗁(\zeta)=\frac1{\pi i}\int_{𝖠}\frac{dv}{v-\zeta}`$; $`\mathrm{Re}\,𝗁(\zeta)=P_{\mathrm{Im}\,\zeta}*1_{𝖠}(\mathrm{Re}\,\zeta)\in(0,1)`$, and for a.e. v ∈ ℝ the boundary value 𝗁(v) exists, is finite, and $`\mathrm{Re}\,𝗁(v)=1_{𝖠}(v)`$. So $`𝗐=e^{i\pi𝗁/2}`$ has values in the open first quadrant, and $`B=\frac{𝗐-1}{𝗐+1}`$ in $`\{|B|<1,\mathrm{Im}\,B>0\}`$. For a.e. v ∉ 𝖠, 𝗐(v) > 0 and Im B(v) = 0; for a.e. v ∈ 𝖠, 𝗐(v) = iτ, τ > 0, and $`\mathrm{Im}\,B(v)=\frac{2\tau}{1+\tau^2}\in(0,1]`$. Put a = Im B(·+i0). The bounded harmonic function Im B is the Poisson integral of a, i.e. $`\mathrm{Im}\,B(\zeta)=\mathrm{Im}\frac1\pi𝒜(\zeta)`$, and both B and 𝒜 tend to 0 as Im ζ → ∞. So B = 𝒜/π. ∎

*Good points.* 𝒜 has boundary values 𝒜<sup>+</sup>(v) for a.e. v, |𝒜<sup>+</sup>| ≤ π, and $`𝒜(\zeta)=P_{\mathrm{Im}\,\zeta}*𝒜^+(\mathrm{Re}\,\zeta)`$. Let 𝖠<sub>0</sub> be the set of points v ∈ 𝖠 which are density points of 𝖠 and Lebesgue points of a and of 𝒜<sup>+</sup>, with a(v) > 0 (we choose Borel representatives of a and 𝒜<sup>+</sup>, so 𝖠<sub>0</sub> is a Borel set). |𝖠∖𝖠<sub>0</sub>| = 0; so every point of 𝖠<sub>0</sub> is a density point of 𝖠<sub>0</sub>.

**Lemma 3.2 (ring weight).** For every $`\omega_1\in(0,\frac14]`$ there are θ<sub>0</sub> ∈ (0,1] and a measurable b, 0 ≤ b ≤ 1<sub>𝖠</sub>, such that $`|\{b\ge1-\omega_1\}|>0`$ and, for almost every v<sub>0</sub> with b(v<sub>0</sub>) > 0,
```math
\int_{I}b\,dv\ \ge\ \frac{\theta_0}{(k+1)^2}2^{-k}\quad\text{for all }k\ge0,\ I\text{ the dyadic interval of length }2^{-k}\text{ containing }v_0 .\qquad(3.1)
```

*Proof.* Let 𝖠 ⊂ [−L,L], $`\theta_k=\theta_0(k+1)^{-2}`$, with θ<sub>0</sub> so small that $`(2L+2)\sum_k\theta_k\le\omega_1|𝖠|/2`$. For n ≥ 1 start with 𝖠 and remove successively, for $`k=n,n-1,\dots,0`$, all dyadic intervals I of length 2<sup>−k</sup> in which the set that is left has measure < θ<sub>k</sub>|I|. Let 𝖠<sub>n</sub> be the final set. $`|𝖠\setminus 𝖠_n|\le\sum_k\theta_k(2L+2)\le\omega_1|𝖠|/2`$. For dyadic I of length 2<sup>−k</sup>, k ≤ n, |𝖠<sub>n</sub>∩I| is 0 or ≥ θ<sub>k</sub>|I|: this is true after step k, and the later steps remove either all or nothing of what is left in I. By a diagonal argument choose a subsequence along which 1<sub>𝖠<sub>n</sub></sub> converges weak-\* to some b, and such that for every dyadic I one of the two alternatives holds for all large n. Then 0 ≤ b ≤ 1<sub>𝖠</sub>, ∫<sub>I</sub> b = 0 or ≥ θ<sub>k</sub>|I|, and $`\int_{𝖠}(1-b)\le\omega_1|𝖠|/2`$, so $`|\{b<1-\omega_1\}\cap 𝖠|\le|𝖠|/2`$. The points v<sub>0</sub> with b(v<sub>0</sub>) > 0 contained in a dyadic I with ∫<sub>I</sub> b = 0 form a null set. ∎

**3.3 The ring law.** Let b be as in Lemma 3.2 and v<sub>2</sub> a Lebesgue point of b with $`b(v_2)\ge1-\omega_1`$, not a dyadic rational. For $`h=2^{-k_2}`$, k<sub>2</sub> ≥ 0, let 𝖶 be the union of the dyadic interval of length h containing v<sub>2</sub> and its two neighbours; $`[v_2-h,v_2+h]\subset𝖶\subset[v_2-2h,v_2+2h]`$. For 0 < w ≤ h/16 let z = v<sub>2</sub>−iw and
```math
𝖿(v)=P_w(v-v_2)\,b(v)1_{𝖶}(v)/Z_w,\qquad Z_w=\int P_w(v-v_2)b1_{𝖶}\,dv .
```
$`\omega(h)=\sup_{0<r\le h}\frac1{2r}\int_{|v-v_2|\le r}\big|1-\frac{b(v)}{b(v_2)}\big|dv`$ tends to 0 as h → 0. Since P<sub>w</sub> is even and decreasing on (0,∞), $`\int_{|v-v_2|\le h}P_w(v-v_2)\big|1-\frac{b(v)}{b(v_2)}\big|dv\le\omega(h)`$; and $`\int_{|v|>h}P_w\le\frac{2w}{\pi h}`$. So $`b(v_2)\big(1-\frac{2w}{\pi h}-\omega(h)\big)\le Z_w\le1`$. If $`\omega(h)+\frac{2w}{\pi h}\le\omega_1`$, then $`Z_w\ge(1-\omega_1)^2\ge1-2\omega_1`$ and
```math
𝖿(v)\le(1-2\omega_1)^{-1}P_w(v-v_2).\qquad(3.2)
```

**Lemma 3.3.** There is an absolute C<sub>1</sub> ≥ 100 such that, with $`\varepsilon=C_1(\omega(h)+(w/h)^{1/2})`$, for every $`F(v)=(\alpha v+\beta)/(v-\zeta)`$ with Im ζ > 0,
```math
|𝔼_{𝖿}F-F(z)|^2\le\varepsilon\,𝔼_{𝖿}|F-F(z)|^2,\qquad 𝔼_{𝖿}|F|^2\ge(1-\sqrt\varepsilon)\big(|F(z)|^2+𝔼_{𝖿}|F-F(z)|^2\big)\ \text{ if }\varepsilon\le1 .
```

*Proof.* The second inequality follows from the first: $`𝔼_{𝖿}|F|^2=|F(z)|^2+2\,\mathrm{Re}\overline{F(z)}\,𝔼_{𝖿}(F-F(z))+𝔼_{𝖿}|F-F(z)|^2`$. If $`\omega(h)>\frac1{100}`$, then ε ≥ 1 and the first inequality is the Cauchy–Schwarz inequality. Let $`\omega=\omega(h)\le\frac1{100}`$ (we may take ω > 0), v<sub>2</sub> = 0, $`\hat b=b/b(v_2)\in[0,2]`$, $`d=1-\hat b1_{𝖶}\in[-1,1]`$. Then $`\int_{|v|\le r}|d|\le2\omega r`$ for r ≤ h. F−F(z) is a multiple of $`𝖷=(v-z)/(v-\zeta)`$, $`P_w(v)=\frac w\pi|v-z|^{-2}`$, $`(v-z)/|v-z|^2=1/(v-iw)`$, so with $`Z'=Z_w/b(v_2)\ge\frac12`$
```math
𝔼_{𝖿}|𝖷|^2=\frac w{\pi Z'}D,\quad D=\int_{𝖶}\frac{\hat b\,dv}{|v-\zeta|^2},\qquad𝔼_{𝖿}𝖷=\frac w{\pi Z'}\Phi,\quad\Phi=\int_{𝖶}\frac{\hat b\,dv}{(v-iw)(v-\zeta)}=-\int_{ℝ}\frac{d(v)\,dv}{(v-iw)(v-\zeta)},
```
because $`\int_{ℝ}\frac{dv}{(v-iw)(v-\zeta)}=0`$. We have to show $`|\Phi|^2\le C(\omega+(w/h)^{1/2})D/w`$. Let ζ = ξ+iη, m = |ξ|+w, r<sub>2</sub> = ωm.

*Case 1: m+η ≤ h/4.* Let $`r=\max(\eta,8r_2)\le m+\eta`$. On $`\{|v-\xi|\le r\}\subset[-h,h]`$ the mass of b̂ is at least $`2r-2\omega(m+r)\ge r`$, so $`D\ge\frac1{2r}`$.

*Far part, |v−ξ| ≥ m/4.* There $`|v|+m+\eta\le13|v-\zeta|`$ and $`|v-iw|\ge\frac12(|v|+w)`$. Summing over dyadic shells |v| ∼ 2<sup>i</sup> w ≤ h, and using |d| ≤ 1 for |v| > h,
```math
|\Phi_{far}|\le C\int\frac{|d|\,dv}{(|v|+w)(|v|+m+\eta)}\le C\omega\,\frac{1+\log\frac{m+\eta}w}{m+\eta}+\frac Ch .
```
As $`D^{-1}\le2(m+\eta)`$ and $`x=\frac{m+\eta}w\ge1`$: $`|\Phi_{far}|^2/D\le\frac Cw\big(\omega^2\frac{(1+\log x)^2}x+\frac{(m+\eta)w}{h^2}\big)\le\frac Cw(\omega^2+\frac wh)`$.

*Near part, |v−ξ| ≤ m/4.* There |v−iw| ≥ m/4, and $`\int_{near}|d|\le3r_2`$. If η ≥ r<sub>2</sub>, then $`|\Phi_{near}|\le\frac4m\cdot\frac{3r_2}\eta=\frac{12\omega}\eta`$ and D<sup>−1</sup> ≤ 16η, so $`|\Phi_{near}|^2/D\le C\omega^2/\eta\le C\omega/m\le C\omega/w`$. If η < r<sub>2</sub>, then $`D\ge\frac1{16r_2}`$ and |ζ−iw| ≥ m/4. Write $`\frac1{(v-iw)(v-\zeta)}=\frac1{\zeta-iw}\big(\frac1{v-\zeta}-\frac1{v-iw}\big)`$. The second term contributes at most $`\frac4m\cdot\frac4m\cdot3r_2`$, whose square is ≤ Cω<sup>3</sup>D/m. In the first term the region |v−ξ| ≥ r<sub>2</sub> contributes at most 3 to $`|\int d/(v-\zeta)|`$; for |v−ξ| ≤ r<sub>2</sub> use d = 1−b̂, $`|\int_{|v-\xi|\le r_2}\frac{dv}{v-\zeta}|\le\pi`$ and $`\int_{|v-\xi|\le r_2}\frac{\hat b}{|v-\zeta|}\le D^{1/2}(4r_2)^{1/2}`$. As $`Dr_2\ge\frac1{16}`$, altogether $`|\Phi_{near}|^2\le\frac C{m^2}Dr_2+\frac{C\omega^3D}m\le C\omega D/w`$.

*Case 2: m+η > h/4.* Then |ζ| ≥ h/8, $`|\zeta-iw|\ge|\zeta|/2`$ and $`D\ge\frac{h}{(h+|\zeta|)^2}\ge\frac h{81|\zeta|^2}`$. By the same partial fractions $`|\Phi|\le\frac2{|\zeta|}\big(\int_{𝖶}\frac{\hat b}{|v-\zeta|}+\big|\int_{𝖶}\frac{\hat b}{v-iw}\big|\big)`$. The first integral is $`\le D^{1/2}(8h)^{1/2}`$, the second is $`\le C+\int_{𝖶}\frac{|d|}{|v-iw|}\le C(1+\omega\log\frac hw)\le C(h/w)^{1/4}`$. So $`|\Phi|^2\le\frac C{|\zeta|^2}\big(Dh+(\tfrac hw)^{1/2}\big)\le\frac{CD}h\big(\tfrac hw\big)^{1/2}=\frac{CD}w(w/h)^{1/2}`$. ∎

## 4. The design: a bound state at energy E with all potentials in 𝖠<sub>0</sub>

In this section A (the adjacency matrix) acts on ℓ<sup>2</sup>(ℤ<sup>2</sup>), ‖A‖ = 4; for X ⊂ ℤ<sup>2</sup> and a bounded real function V, (A+V)<sub>X</sub> is the restriction to ℓ<sup>2</sup>(X). $`𝖠_0\subset\{\rho\ge\kappa_0\}`$ is the set of 3.2; here we only use: 𝖠<sub>0</sub> has positive measure, is contained in a compact subset of (E−4,E) *or* of (E,E+4), and every point of 𝖠<sub>0</sub> is a density point of 𝖠<sub>0</sub>. With $`U=(-1)^{y_1+y_2}`$ one has $`A+V-E=-U\,(A+(2E-V)-E)\,U`$; so, replacing V by 2E−V and 𝖠<sub>0</sub> by 2E−𝖠<sub>0</sub>, **we may and do assume in this section $`𝖠_0\subset(E-4,E)`$** (in Lemma 4.3 the matrices in (b) and (c) are transformed in the same way, φ<sup>0</sup> is multiplied by U, and U<sub>0</sub> = 1).

**Lemma 4.1 (a gap).** There is a periodic $`V^1:ℤ^2\to 𝖠_0`$ with finitely many values such that E ∉ spec(A+V<sup>1</sup>).

*Proof.* In this proof C, c > 0 depend on 𝖠<sub>0</sub> and ε. Let $`𝒰=\{\log(E-v):v\in 𝖠_0\}`$, $`2\lambda_0=\inf e^{𝒰}>0`$; $`e^{𝒰}\subset[2\lambda_0,4)`$. For ε > 0 let $`𝒰_\varepsilon=\{\alpha:\alpha,\alpha+\varepsilon,\alpha+2\varepsilon\in𝒰\}`$. By continuity of translations in L<sup>1</sup>, |𝒰<sub>ε</sub>| > 0 for all small ε. Fix such an ε ∈ (0,1) outside the countable set of numbers log(cos θ′/cos θ), θ, θ′ ∈ πℚ, cos θ, cos θ′ > 0.

(1) *Words.* For λ ∈ [λ<sub>0</sub>,2] and j ∈ {0,1} let $`T_j=T_j(\lambda)=\begin{pmatrix}\lambda e^{j\varepsilon}&-1\\1&0\end{pmatrix}`$. *Some product of factors T<sub>0</sub>, T<sub>1</sub> has |tr| > 2.* Put $`\beta=\lambda(e^\varepsilon-1)>0`$, so $`T_1=T_0+\beta e_1e_1^T`$. If λe<sup>ε</sup> > 2 take T<sub>1</sub>. If λe<sup>ε</sup> = 2, then $`(T_1^n)_{11}=n+1`$, $`\mathrm{tr}\,T_1^{n+1}=2`$ and $`\mathrm{tr}(T_0T_1^n)=2-\beta(n+1)<-2`$ for large n. If λe<sup>ε</sup> < 2, write λ = 2 cos τ<sub>0</sub>, $`\lambda e^\varepsilon=2\cos\tau_1`$, $`\tau_j\in(0,\frac\pi2)`$; then $`(T_j^n)_{11}=\sin((n+1)\tau_j)/\sin\tau_j`$, $`\mathrm{tr}\,T_j^n=2\cos n\tau_j`$, so
```math
\mathrm{tr}(T_1T_0^n)=2\cos s+\tfrac{\beta}{\sin\tau_0}\sin s\ \ (s=(n+1)\tau_0),\qquad \mathrm{tr}(T_0T_1^n)=2\cos s-\tfrac\beta{\sin\tau_1}\sin s\ \ (s=(n+1)\tau_1).
```
By the choice of ε at least one of τ<sub>0</sub>, τ<sub>1</sub> is not in πℚ; for this j the numbers (n+1)τ<sub>j</sub> are dense modulo 2π, and 2 cos s ± β′ sin s has maximum $`\sqrt{4+\beta'^2}>2`$.

By continuity and compactness there are finitely many words w<sub>1</sub>, …, w<sub>J</sub> and ς > 0 such that for every λ ∈ [λ<sub>0</sub>,2] some $`|\mathrm{tr}\,w_i(\lambda)|\ge2+\varsigma`$.

(2) *One dimension.* Let $`p=p^{(𝗋)}:ℤ\to\{0,1\}`$ be periodic, one period being the word $`w_1^{𝗋}w_2^{𝗋}\cdots w_J^{𝗋}`$ (letters in the order in which the matrices act), of length P ≤ C𝗋. Let S be the adjacency matrix of ℤ and $`S_p=e^{-\varepsilon p/2}Se^{-\varepsilon p/2}`$; ‖S<sub>p</sub>‖ ≤ 2, and spec S<sub>p</sub> is symmetric about 0. *$`\mathrm{spec}(S_p)\cap[\lambda_0,2]`$ is covered by at most C𝗋 intervals of length Ce<sup>−c𝗋</sup>, with C, c > 0 independent of 𝗋.* Indeed let λ be in this set. By Floquet theory there is χ ≠ 0 on ℤ with $`\chi(m+1)+\chi(m-1)=\lambda e^{\varepsilon p(m)}\chi(m)`$ and $`|\chi(m+P)|=|\chi(m)|`$. Take i with $`|\mathrm{tr}\,w_i(\lambda)|\ge2+\varsigma`$. w<sub>i</sub>(λ) is hyperbolic, with uniformly bounded diagonalising matrices, so in the middle of the stretch w<sub>i</sub><sup>𝗋</sup>, at a site m<sub>i</sub> depending only on i and 𝗋, $`|\chi(m_i)|+|\chi(m_i+1)|\le Ce^{-c𝗋}\max|\chi|`$. Let S<sup>(i)</sup> be the restriction of S<sub>p</sub> to $`\{m_i+1,\dots,m_i+P\}`$ and $`\psi=e^{\varepsilon p/2}\chi`$ on this set. Then $`\|(S^{(i)}-\lambda)\psi\|\le|\chi(m_i)|+|\chi(m_i+P+1)|\le Ce^{-c𝗋}\|\psi\|`$, so λ is within Ce<sup>−c𝗋</sup> of one of the P eigenvalues of S<sup>(i)</sup>, i ∈ {1,…,J}.

(3) *Choice of α.* If α ∈ 𝒰 and e<sup>α</sup> = λλ′ with λ, λ′ ∈ spec S<sub>p</sub>, then $`|\lambda|,|\lambda'|\in[\lambda_0,2]`$ and by symmetry we may take both positive. So the set of these α has measure at most $`C𝗋^2e^{-c𝗋}`$, which is < |𝒰<sub>ε</sub>| for a suitable 𝗋, now fixed. Choose α ∈ 𝒰<sub>ε</sub> with $`e^\alpha\notin\mathrm{spec}(S_p)\cdot\mathrm{spec}(S_p)`$ and put
```math
V^1(y)=E-e^{\alpha+\varepsilon p(y_1+y_2)+\varepsilon p(y_1-y_2)}\in\{E-e^{\alpha+j\varepsilon}:j=0,1,2\}\subset 𝖠_0 .
```
The map $`y\mapsto(m,n)=(y_1+y_2,y_1-y_2)`$ is a bijection of ℤ<sup>2</sup> onto {m ≡ n mod 2} which turns A into the restriction of S⊗S to an invariant subspace. With $`𝒟=e^{(\alpha+\varepsilon p(m)+\varepsilon p(n))/2}`$, $`A+V^1-E=A-𝒟^2=𝒟(𝒟^{-1}A𝒟^{-1}-1)𝒟`$, and 𝒟<sup>−1</sup>A𝒟<sup>−1</sup> is a restriction of $`e^{-\alpha}S_p\otimes S_p`$, whose spectrum $`e^{-\alpha}\,\mathrm{spec}(S_p)\,\mathrm{spec}(S_p)`$ does not contain 1. ∎

**Lemma 4.2 (kernel reduction).** Let 𝗁 be bounded and self-adjoint on ℓ<sup>2</sup>(X), η ∈ ker 𝗁, η<sub>y</sub> ≠ 0, t ∈ ℝ∖{0}. Then $`\ker(𝗁+te_ye_y^T)=\{\xi\in\ker𝗁:\xi_y=0\}`$.

*Proof.* If $`𝗁\xi=-t\xi_ye_y`$, pairing with η gives $`0=-t\xi_y\overline{\eta_y}`$, so ξ<sub>y</sub> = 0 and 𝗁ξ = 0. ∎

**Lemma 4.3 (design).** There are a finite set 𝖢 ⊂ ℤ<sup>2</sup> and $`V^0:ℤ^2\to 𝖠_0`$ with finitely many values such that, with e = (1,0):

* (a) 0, e ∈ 𝖢, all neighbours of e are in 𝖢; every b ∈ 𝖢∖{0} has a neighbour b′ ∈ 𝖢∖{0} all of whose neighbours are in 𝖢;
* (b) $`E\notin\mathrm{spec}\big((A+V^0)_{ℤ^2\setminus 𝖢}\big)`$;
* (c) the real symmetric matrix $`\mathrm{diag}(V^0_b)_{b\in 𝖢}-Z^0`$, $`Z^0=E-A_{𝖢}+A_{𝖢,𝖢^c}\big((A+V^0)_{𝖢^c}-E\big)^{-1}A_{𝖢^c,𝖢}`$, has a one-dimensional kernel, spanned by φ<sup>0</sup> with φ<sup>0</sup><sub>0</sub> = 1 and φ<sup>0</sup><sub>b</sub> ≠ 0 for all b ∈ 𝖢.

*Proof.* Let V<sup>1</sup> be as in Lemma 4.1, $`g_0=\min(1,\mathrm{dist}(E,\mathrm{spec}(A+V^1)))`$, v̄ ∈ 𝖠<sub>0</sub>, R ≥ 3, and $`𝖢=𝖢_R=\{|y|_\infty\le R\}`$ without its four corners. *All neighbours of a site y′ with |y′|<sub>∞</sub> ≤ R−1 are in 𝖢, and every y ∈ 𝖢 has a neighbour y′ ≠ 0 with |y′|<sub>∞</sub> ≤ R−1* (if |y<sub>1</sub>| = R then |y<sub>2</sub>| ≤ R−1; move y<sub>1</sub> towards 0). This gives (a). Constants K in this proof do not depend on R.

*Step 1.* E is not in the essential spectrum of $`(A+V^1)_{𝖢^c}`$ (a direct sum with a finite matrix is a finite rank perturbation of A+V<sup>1</sup>). Applying Lemma 4.2 finitely many times, each time changing the potential at one site y ∈ 𝖢<sup>c</sup> by an arbitrarily small amount to another point of 𝖠<sub>0</sub>, we get $`\tilde V:𝖢^c\to 𝖠_0`$, different from V<sup>1</sup> at finitely many sites, $`\|\tilde V-V^1\|_\infty\le g_0/4`$, with $`E\notin\mathrm{spec}((A+\tilde V)_{𝖢^c})`$.

*Step 2.* For v ∈ ℝ let $`H(v)=A+\tilde V1_{𝖢^c}+v1_{𝖢}`$. *There is v<sup>\*</sup> with $`|v^*-\bar v|\le K/R`$ and E ∈ spec H(v<sup>\*</sup>).* Write $`E-\bar v=4\cos\theta`$. With $`\chi(y)=\max(0,1-\frac{|y|_\infty}{R-1})e^{i\theta(y_1+y_2)}`$ we have $`\|(H(\bar v)-E)\chi\|\le\frac KR\|\chi\|`$, so $`\mathrm{dist}(E,\mathrm{spec}\,H(\bar v))\le K/R`$. H(v) is a finite rank perturbation of A+V<sup>1</sup>, so in $`[E-\frac{g_0}2,E+\frac{g_0}2]`$ it has only eigenvalues of finite multiplicity. If H(v)ψ = λψ with $`|\lambda-E|\le\frac{g_0}2`$, |v−v̄| ≤ 1, then $`(A+V^1-\lambda)\psi=(V^1-\tilde V1_{𝖢^c}-v1_{𝖢})\psi`$ gives $`\|\psi\|\le\frac2{g_0}(9\|1_{𝖢}\psi\|+\frac{g_0}4\|\psi\|)`$, so $`\|1_{𝖢}\psi\|\ge\frac{g_0}{36}\|\psi\|`$. Follow the real-analytic branch λ(v) (Rellich) of an eigenvalue with $`|\lambda(\bar v)-E|\le K/R`$: $`\lambda'(v)=\|1_{𝖢}\psi\|^2/\|\psi\|^2\ge(g_0/36)^2`$ as long as $`|\lambda(v)-E|\le\frac{g_0}2`$. For large R it reaches E at a v<sup>\*</sup> as claimed.

*Step 3 (five colours).* Let $`𝖢_i=\{y\in 𝖢:y_1+2y_2\equiv i\bmod5\}`$, i = 1, …, 5. *Let $`v_i\in[E-4,E+4]`$, let $`𝔐(v_1,\dots,v_5)=\sum v_i1_{𝖢_i}-\tilde Z`$, $`\tilde Z=E-A_{𝖢}+A_{𝖢,𝖢^c}((A+\tilde V)_{𝖢^c}-E)^{-1}A_{𝖢^c,𝖢}`$, and 𝔐ψ = 0. Then $`\|1_{𝖢_i}\psi\|^2\le(1-c_2)\|\psi\|^2`$ for every i, with c<sub>2</sub> = 1/248.* If y′ has all its neighbours in 𝖢, row y′ of 𝔐ψ = 0 reads $`\sum_{y''\sim y'}\psi_{y''}=(E-v)\psi_{y'}`$, |E−v| ≤ 4. For y ∈ 𝖢<sub>i</sub> take a neighbour y′ of this kind. A site and its four neighbours have five different colours, so ψ<sub>y</sub> is a combination of values ψ<sub>y″</sub>, y″ ∈ 𝖢∖𝖢<sub>i</sub>, |y″−y|<sub>1</sub> ≤ 2, three with coefficient −1 and one with coefficient of modulus ≤ 4: $`\psi_y^2\le19\sum\psi_{y''}^2`$. Summing over y ∈ 𝖢<sub>i</sub> (each y″ is used at most 13 times), $`\|1_{𝖢_i}\psi\|^2\le247\|1_{𝖢\setminus 𝖢_i}\psi\|^2`$.

*Step 4. For R large there are $`v_1',\dots,v_5'\in 𝖠_0`$ with det 𝔐(v′) = 0.* By the Schur complement $`\ker(H(v)-E)\cong\ker𝔐(v,\dots,v)`$. So one of the ordered eigenvalues of the symmetric matrix 𝔐, call it $`m(v_1,\dots,v_5)`$, vanishes at (v<sup>\*</sup>,…,v<sup>\*</sup>). m is non-decreasing in each variable and $`m(v+s𝟏)=m(v)+s`$; hence it is 1-Lipschitz for the sup norm. Let r = 2K/R with K from Step 2, so $`|v^*-\bar v|\le r/2`$. For $`\eta\in𝒬=[-\frac r4,\frac r4]^4`$ let
```math
X(\eta)=(v^*+\eta_1+s,\dots,v^*+\eta_4+s,v^*+s),\qquad s=s(\eta)=-m(v^*+\eta_1,\dots,v^*+\eta_4,v^*).
```
Then m(X(η)) = 0, $`X(\eta)\in[\bar v-r,\bar v+r]^5`$ (contained in [E−4,E+4]<sup>5</sup> for R large, so Step 3 applies), X is Lipschitz and injective. For a.e. η, s is differentiable at η (Rademacher), hence m is differentiable at X(η); let $`p_i=\partial_im(X(\eta))`$. ∑p<sub>i</sub> = 1, and by first order perturbation theory p<sub>i</sub> is an eigenvalue of $`P1_{𝖢_i}P`$, P the projection on ker 𝔐(X(η)), so $`p_i=\|1_{𝖢_i}\psi\|^2`$ for a unit vector ψ of this kernel: $`0\le p_i\le1-c_2`$. So for every i there is l ≠ i with p<sub>l</sub> ≥ c<sub>2</sub>/4. Let $`X^{(l)}(\eta)\inℝ^4`$ be X(η) without its l-th coordinate. Since ∂<sub>i</sub> s = −p<sub>i</sub> for i ≤ 4, $`|\det DX^{(l)}|=p_l`$ (a direct computation). Let $`ℬ_{il}=\{\eta\in𝒬:X_i(\eta)\notin 𝖠_0,\ p_l(\eta)\ge c_2/4\}`$. X<sup>(l)</sup> is injective on ℬ<sub>il</sub>: if X(η) and X(η′) differ only in the l-th coordinate, then by monotonicity m = 0 on the segment between them, and p<sub>l</sub> = 0 at both ends. By the area formula
```math
\tfrac{c_2}4|ℬ_{il}|\le\big|X^{(l)}(ℬ_{il})\big|\le(2r)^3\,\big|[\bar v-r,\bar v+r]\setminus 𝖠_0\big| .
```
As v̄ is a density point of 𝖠<sub>0</sub>, $`\sum_{i\ne l}|ℬ_{il}|<|𝒬|=(r/2)^4`$ for R large (r small). So there is η with X<sub>i</sub>(η) ∈ 𝖠<sub>0</sub> for all i. Fix R.

*Step 5.* Now let $`D(V)=\det(\mathrm{diag}\,V-\tilde Z)`$, V ∈ ℝ<sup>𝖢</sup>. By Step 4, D has a zero in 𝖠<sub>0</sub><sup>𝖢</sup>. Among these zeros choose V′ with minimal $`\dim\ker(\mathrm{diag}\,V'-\tilde Z)`$. By Lemma 4.2 this dimension is 1 (otherwise change one V′<sub>y</sub> to another point of 𝖠<sub>0</sub>). Let η′ span the kernel, $`\eta'_{y_1}\ne0`$. As the adjugate matrix is a non-zero multiple of η′η′<sup>T</sup>, $`\partial D/\partial V_y=\text{const}\cdot\eta_y'^2`$, and near V′ the zero set of D is a graph $`V_{y_1}=w(\hat V)`$, $`\hat V=(V_b)_{b\ne y_1}`$ in a ball ℬ around V̂′, w real-analytic; along it the kernel is spanned by η(V̂), $`\eta_{y_1}=1`$, real-analytic in V̂, and $`\partial w/\partial V_y=-\eta_y^2`$.

*No η<sub>b</sub>, b ∈ 𝖢, vanishes identically on ℬ.* Let $`Y=\{b:\eta_b\not\equiv0\}\ni y_1`$. The graph Γ on 𝖢 with edges {b,b′}, b ≠ b′, Z̃<sub>bb′</sub> ≠ 0, is connected, since $`\tilde Z_{bb'}=-1`$ for neighbours b, b′ one of which has all its neighbours in 𝖢. Suppose Y ≠ 𝖢; then there are b<sub>0</sub> ∉ Y, b<sub>1</sub> ∈ Y with $`\tilde Z_{b_0b_1}\ne0`$. Row b<sub>0</sub> gives $`\sum_{b\in Y}\tilde Z_{b_0b}\eta_b=0`$ on ℬ. Go to a point of ℬ where η<sub>b</sub> ≠ 0 for all b ∈ Y, keep the V<sub>b</sub>, b ∉ Y, fixed, and consider the analytic map $`(V_b)_{b\in Y\setminus y_1}\mapsto(\eta_b)_{b\in Y\setminus y_1}`$ near this point. It has a smooth left inverse, because the rows b ∈ Y give $`V_b=\sum_{b'\in Y}\tilde Z_{bb'}\eta_{b'}/\eta_b`$ ($`\eta_{y_1}=1`$). So its differential is injective, hence bijective, and its image contains an open set. On this open set the affine function $`\tilde Z_{b_0y_1}+\sum_{b\in Y\setminus y_1}\tilde Z_{b_0b}\eta_b`$ vanishes; so $`\tilde Z_{b_0b}=0`$ for all b ∈ Y, a contradiction.

*Conclusion.* η′ has a second non-zero coordinate y<sub>2</sub> (a row b with $`\tilde Z_{by_1}\neq0`$, b ≠ y<sub>1</sub>, would otherwise be violated). In the cube of side 2ϱ around V̂′ the set where some V<sub>b</sub> ∉ 𝖠<sub>0</sub>, b ≠ y<sub>1</sub>, has relative measure o(1) as ϱ → 0, and so has the set where w(V̂) ∉ 𝖠<sub>0</sub>, because $`\partial w/\partial V_{y_2}`$ is bounded away from 0 and ∞ near V̂′ and V′<sub>y<sub>1</sub></sub> is a density point of 𝖠<sub>0</sub>. So $`\{\hat V\in 𝖠_0^{𝖢\setminus y_1}:w(\hat V)\in 𝖠_0\}`$ has positive measure in ℬ, while the zero sets of the analytic functions η<sub>b</sub> are null sets. This gives $`V^0_{𝖢}\in 𝖠_0^{𝖢}`$ with a one-dimensional kernel and all η<sub>b</sub> ≠ 0; put φ<sup>0</sup> = η/η<sub>0</sub> and V<sup>0</sup> = Ṽ on 𝖢<sup>c</sup>. ∎

## 5. The cell

**5.1 Constants.** From now on (H2) is assumed to fail. K denotes constants ≥ 1, which may change from line to line and depend only on ρ, E and on parameters chosen before them, in the order given in Section 12 (items 1–6); they never depend on ℓ (nor on N, σ, s<sub>1</sub>), which will depend on W. K<sup>♮</sup> denotes such constants which depend neither on the numbers h<sub>0</sub>, h<sub>1</sub> of 5.3, 5.4 nor on anything chosen after them. δ = ⅛.

**5.2 Geometry.** Let $`𝖢,V^0,\varphi^0,Z^0`$ be as in Lemma 4.3, F′ = 𝖢∖{0}. For $`\ell\ge\max_{b\in 𝖢}|b|_\infty+2`$ let $`I=\{y\inℤ^2:|y|_\infty\le\ell\}`$, I<sup>♭</sup> = I∖𝖢; Y<sub>1</sub> = the sites outside I adjacent to I; Y<sub>2</sub> = the sites outside I∪Y<sub>1</sub> adjacent to Y<sub>1</sub>; Z = Y<sub>1</sub>∪Y<sub>2</sub> (the *ring*), $`N=|Z|=16\ell+12`$, ℛ = I∪Z, $`n_0=|ℛ|\le K\ell^2`$. The site 0 is the *root*. All neighbours of sites of I∪Y<sub>1</sub> lie in ℛ, and I∪Y<sub>1</sub> is connected.

**5.3 The interior.** By Lemma 4.3(b) and the Combes–Thomas argument (conjugate with $`e^{\nu\min(|\cdot-y'|_\infty,n)}`$) there are $`\nu,\bar h_0\in(0,1]`$ such that $`(A+V)_{ℤ^2\setminus𝖢}-E`$ is invertible and
```math
\big|((A+V)_{ℤ^2\setminus 𝖢}-E)^{-1}(y,y')\big|\le Ke^{-\nu|y-y'|_\infty}\quad\text{if }\|V-V^0\|_\infty\le\bar h_0 .\qquad(5.1)
```
Let $`0<h_0\le\bar h_0`$ and $`𝒬_0=\{V_{I^\flat}:V_y\in𝖠,\ |V_y-V^0_y|\le h_0\}`$. Given $`V_{I^\flat}\in𝒬_0`$ let V<sup>♯</sup> = V on I<sup>♭</sup>, V<sup>♯</sup> = V<sup>0</sup> on ℤ<sup>2</sup>∖I, $`H^\sharp=(A+V^\sharp)_{ℤ^2\setminus 𝖢}`$,
```math
Z^\sharp=E-A_{𝖢}+A_{𝖢,𝖢^c}(H^\sharp-E)^{-1}A_{𝖢^c,𝖢}\quad\text{(real symmetric)},\qquad\|Z^\sharp-Z^0\|\le K^\natural h_0 .
```

**5.4 The cluster coordinates.** Let $`0<h_1\le\frac12\min_b|\varphi^0_b|`$ and $`𝒲_0=\{\varphi\inℝ^{F'}:|\varphi_b-\varphi^0_b|\le h_1\}`$; for φ ∈ 𝒲<sub>0</sub> we put φ<sub>0</sub> = 1 and regard φ as a vector in ℝ<sup>𝖢</sup>. Define
```math
V_b(\varphi)=\frac{(Z^\sharp\varphi)_b}{\varphi_b}\ (b\in F'),\quad c(\varphi)=(Z^\sharp\varphi)_0,\quad M(\varphi)=\mathrm{diag}(c(\varphi),V_{F'}(\varphi))-Z^\sharp,\qquad\text{so } M(\varphi)\varphi=0 .
```
For Z<sup>♯</sup> = Z<sup>0</sup>, φ = φ<sup>0</sup> this gives V<sub>𝖢</sub><sup>0</sup> and the matrix $`M^0=\mathrm{diag}(V^0_{𝖢})-Z^0`$ of Lemma 4.3(c). M<sup>0</sup><sub>F′F′</sub> is invertible: if $`M^0_{F'F'}\xi=0`$ then $`M^0(0,\xi)=se_0`$, and pairing with φ<sup>0</sup> gives s = 0, so (0,ξ) ∈ ker M<sup>0</sup> and ξ = 0. On the convex set 𝒲<sub>0</sub> we have $`|\varphi_b|\ge\frac12|\varphi^0_b|`$, $`\|M(\varphi)-M^0\|\le K^\natural(h_0+h_1)`$ and $`\partial V_b/\partial\varphi_{b'}=-M_{bb'}/\varphi_b`$. So for h<sub>1</sub> and h<sub>0</sub> ≤ h<sub>1</sub> small enough the differential of φ ↦ V<sub>F′</sub>(φ) is uniformly close to a fixed invertible matrix; this map is injective on 𝒲<sub>0</sub> with Jacobian in [1/K<sup>♮</sup>,K<sup>♮</sup>], $`\|M_{F'F'}(\varphi)^{-1}\|\le K^\natural`$, and $`|V_b(\varphi)-V^0_b|,|c(\varphi)-V_0^0|\le K^\natural h_1`$.

*e-lines.* Let e = (1,0) as in Lemma 4.3(a). As all neighbours of e are in 𝖢, $`Z^\sharp_{eb}=E\delta_{eb}-1_{b\sim e}`$. If only φ<sub>e</sub> varies in 𝒲<sub>0</sub> (we call this an *e-line* L, of length 2h<sub>1</sub>), then $`c(\varphi)=\text{const}-\varphi_e`$.

**5.5 The root law.** a, 𝒜 are from Lemma 3.1, $`a_1=a(V_0^0)>0`$, $`b_1=𝒜^+(V^0_0)`$, $`Z_\sigma(c)=\int P_\sigma(v-c)a(v)dv`$ and $`𝖿_c(v)=P_\sigma(v-c)a(v)/Z_\sigma(c)`$. Given $`V_{I^\flat}\in𝒬_0`$ let
```math
𝒲_1=\{\varphi\in𝒲_0:V_b(\varphi)\in𝖠\ \forall b\in F',\ Z_\sigma(c(\varphi))\ge\tfrac{a_1}2\},\qquad𝒲=\bigcup\{L\cap𝒲_1:L\ e\text{-line},\ |L\cap𝒲_1|\ge h_1\}.
```

**Lemma 5.1.** If h<sub>1</sub> is small enough, h<sub>0</sub> ≤ h<sub>1</sub>, and σ ≤ σ<sub>0</sub>(h<sub>1</sub>), then $`|𝒲_0\setminus𝒲|\le\frac18|𝒲_0|`$ for all $`V_{I^\flat}\in𝒬_0`$.

*Proof.* Let b ∈ F′. By Lemma 4.3(a) b has a neighbour b′ ∈ F′ with all neighbours in 𝖢, so $`Z^\sharp_{bb'}=-1`$ and V<sub>b</sub>(φ) is affine in φ<sub>b′</sub> with slope −1/φ<sub>b</sub>. Hence $`|\{\varphi\in𝒲_0:V_b(\varphi)\notin𝖠\}|\le\frac{K^\natural}{h_1}|[V_b^0-K^\natural h_1,V_b^0+K^\natural h_1]\setminus𝖠|\,|𝒲_0|=o(1)|𝒲_0|`$ as h<sub>1</sub> → 0, because V<sub>b</sub><sup>0</sup> ∈ 𝖠<sub>0</sub> is a density point of 𝖠. In the same way, with $`J=[V_0^0-K^\natural h_1,V_0^0+K^\natural h_1]`$ and $`c(\varphi)=\text{const}-\varphi_e`$, the relative measure of $`\{Z_\sigma(c(\varphi))<\frac{a_1}2\}`$ is at most $`\frac{K^\natural}{h_1}\int_JP_\sigma*|a-a_1|\,dc\le\frac{K^\natural}{h_1}\big(\int_{3J}|a-a_1|dv+\sigma\big)`$, which is small since V<sub>0</sub><sup>0</sup> is a Lebesgue point of a. So $`|𝒲_0\setminus𝒲_1|\le\frac1{32}|𝒲_0|`$. The e-lines with $`|L\cap𝒲_1|<h_1`$ lie in 𝒲<sub>0</sub>∖𝒲<sub>1</sub> with more than half of their length; so they cover at most $`\frac1{16}|𝒲_0|`$. ∎

**5.6 The cell law ℙ<sub>cell</sub>** on ℝ<sup>ℛ</sup>: V<sub>y</sub>, y ∈ I<sup>♭</sup>, are independent and uniform on $`𝖠\cap[V_y^0-h_0,V_y^0+h_0]`$; given these, φ is uniform on 𝒲, $`V_{F'}=V_{F'}(\varphi)`$, c = c(φ); given these, V<sub>0</sub> has the density 𝖿<sub>c</sub>; and V<sub>y</sub>, y ∈ Z, are independent of all this and i.i.d. with the density 𝖿 of 3.3. *Open cell*: the root has the diagonal entry ξ−E, ξ = c(φ)−iσ, and the other coordinates have the law ℙ<sub>cell</sub>. As a = 0 a.e. off 𝖠 and b ≤ 1<sub>𝖠</sub>, ℙ<sub>cell</sub> lives on 𝖠<sup>ℛ</sup>; its density is at most $`K^{n_0}\sigma^{-1}`$. Indeed the density of V<sub>y</sub> is ≤ K for y ∈ I<sup>♭</sup>, because V<sup>0</sup> has finitely many values, all of them density points of 𝖠; that of V<sub>F′</sub> given V<sub>I<sup>♭</sup></sub> is ≤ K by 5.4 and Lemma 5.1; $`𝖿_c\le\frac2{\pi\sigma a_1}`$; and $`𝖿\le\frac{2}{\pi w}`$ by (3.2).

*Ring centre and widths.* $`\omega_1,\varepsilon\in(0,\frac14]`$ are chosen so small, depending on ν, that
```math
(1-\sqrt\varepsilon)^{-N}(1-2\omega_1)^{-N}\le K e^{\nu\ell/24}\quad\text{for all }\ell .\qquad(5.2)
```
Then b, θ<sub>0</sub> are chosen by Lemma 3.2 and v<sub>2</sub> as in 3.3, and then h and w such that $`C_1(\omega(h)+(w/h)^{1/2})\le\varepsilon`$ and $`\omega(h)+\frac{2w}{\pi h}\le\omega_1`$; so Lemma 3.3 holds with this ε, and (3.2) holds.

**5.7 σ, ℓ, s<sub>1</sub>.** With the constant K<sub>S</sub> of Lemma 6.2 and a constant c<sub>0</sub> ∈ (0,1) (chosen in Section 7, by conditions of the form “c<sub>0</sub> is small” in which the constants do not depend on c<sub>0</sub>) put
```math
S_0=K_SNe^{-2\nu\ell},\qquad\sigma=S_0/c_0,\qquad\ell=\lceil\tfrac{24}\nu\log\log W\rceil,\qquad s_1=W^{-C_s},\qquad(5.3)
```
C<sub>s</sub> an absolute constant fixed in Section 11. So σ is a negative power of log W up to factors log log W, and *every quantity of the form exp(Kℓ<sup>4</sup>) or σ<sup>−K</sup> is W<sup>o(1)</sup>*. All statements below hold for W ≥ W<sub>0</sub>(ρ,E).

In Sections 6–9 ℛ stands for a translate of ℛ contained in a finite set Λ of sites of the strip in such a way that no site of I∪Y<sub>1</sub> has a neighbour outside ℛ (true if W ≥ 2ℓ+7); the diagonal entries of ℒ<sub>Λ</sub> at the sites of Λ∖ℛ (the *exterior*) are arbitrary numbers with imaginary part ≤ 0 (outside the null sets of 1.3); the root is open.

## 6. The cluster and its environment

Fix the exterior and $`V_{I^\flat}\in𝒬_0`$. Let V<sub>Z</sub> have coordinates in ℝ∪{z}, z = v<sub>2</sub>−iw. Let $`G^\circ=(ℒ_{\Lambda\setminus 𝖢})^{-1}`$ and
```math
Z_{𝖢}=E-A_{𝖢}+A_{𝖢,\cdot}G^\circ A_{\cdot,𝖢},\qquad\Xi=Z_{𝖢}-Z^\sharp,\qquad\kappa_j=-(e_j^TG^\circ A_{\cdot,𝖢})^T\inℂ^{𝖢}\ \ (j\in\Lambda\setminus 𝖢).
```
Ξ (a complex symmetric matrix on 𝖢) and κ<sub>j</sub> depend on V<sub>Z</sub>, the exterior and V<sub>I<sup>♭</sup></sub>, **but not on φ**. By (1.1), $`\mathrm{Im}\,\Xi=\mathrm{Im}\,Z_{𝖢}=\sum_a\sigma_a\overline{\kappa_a}\kappa_a^T\ge0`$, where σ<sub>a</sub> is minus the imaginary part of the entry at a ∈ Λ∖𝖢. *If all neighbours of b ∈ 𝖢 are in 𝖢, then Ξ<sub>b·</sub> = 0 and κ<sub>j,b</sub> = 0 for all j*; in particular for b = e. For vectors u, u′ ∈ ℂ<sup>𝖢</sup> we write u·u′ = u<sup>T</sup> u′.

**Lemma 6.1.** Let $`X=M(\varphi)-\Xi-i\sigma e_0e_0^T`$ and q = 1/G<sub>00</sub>.

(i) $`G_{𝖢𝖢}=X^{-1}`$, $`G_{jb}=\kappa_j^TX^{-1}e_b`$, $`G_{jy}=G^\circ_{jy}+\kappa_j^TX^{-1}\kappa_y`$ (b ∈ 𝖢; j,y ∉ 𝖢), and $`\det X=q\det X_{F'F'}`$.

(ii) If X<sub>F′F′</sub> is invertible, let $`𝖭=0\oplus X_{F'F'}^{-1}`$ (so 𝖭e<sub>0</sub> = 0) and φ̃ = φ+𝖭Ξφ. Then
```math
q=-i\sigma-\varphi^T\Xi\varphi-(\Xi\varphi)^T𝖭\,\Xi\varphi,\qquad X^{-1}=\frac{\tilde\varphi\tilde\varphi^T}q+𝖭 .\qquad(6.1)
```

(iii) Let y ∈ Z, v = V<sub>y</sub>, all else fixed, $`G^\circ_{yy}(v)=\frac1{v-\zeta^\circ}`$, Im ζ<sup>∘</sup> ≥ 0. With $`𝗄=(z-\zeta^\circ)\kappa_y(z)`$ and $`𝖱(v)=\frac{z-v}{(v-\zeta^\circ)(z-\zeta^\circ)}`$,
```math
\Xi(v)=\Xi(z)+𝖱(v)\,𝗄𝗄^T .\qquad(6.2)
```
If $`\|M_{F'F'}^{-1}\|\|\Xi(z)\|\le\frac12`$, let φ̃<sub>z</sub>, 𝖭<sub>z</sub> be as in (ii) for Ξ(z), $`p=(𝗄\cdot\tilde\varphi_z)^2`$, $`𝖻=𝗄^T𝖭_z𝗄`$. Then with $`g=\sigma/q=\sigma G_{00}`$ and $`𝗎_y=\sqrt\sigma\,G_{y0}`$, for all real v with at most two exceptions,
```math
q(v)=q(z)-\frac{p\,𝖱(v)}{1-𝖻\,𝖱(v)},\qquad|𝗎_y(v)|^2=\Big|\frac{dg}{dv}\Big|=\frac{\sigma|p|}{|v-\zeta^\circ|^2\,|1-𝖻𝖱(v)|^2\,|q(v)|^2} .\qquad(6.3)
```

*Proof.* (i) is the Schur complement formula. (ii) Let M′ = M−Ξ; M′φ = −Ξφ. The rows F′ of this identity give $`X_{F'F'}^{-1}M'_{F'0}=-\varphi_{F'}-(𝖭\Xi\varphi)_{F'}=-\tilde\varphi_{F'}`$. Hence for u ∈ ℂ<sup>𝖢</sup>, X𝖭u has the components u<sub>F′</sub> on F′ and $`M'_{0F'}X_{F'F'}^{-1}u_{F'}=-\tilde\varphi_{F'}\cdot u_{F'}`$ at 0. So $`X\tilde\varphi=-\Xi\varphi-i\sigma e_0+X𝖭\Xi\varphi=\big(-i\sigma-\tilde\varphi\cdot\Xi\varphi\big)e_0`$ (note φ̃<sub>0</sub> = 1). Thus $`X^{-1}e_0=\tilde\varphi/q`$ with $`q=-i\sigma-\tilde\varphi\cdot\Xi\varphi`$, and $`X(\frac{\tilde\varphi\tilde\varphi^T}q+𝖭)u=(\tilde\varphi\cdot u)e_0+(u_{F'},-\tilde\varphi_{F'}\cdot u_{F'})=u`$. (iii) By (1.2) $`G^\circ(v)=G^\circ(z)-(v-z)G^\circ(z)e_ye_y^TG^\circ(v)`$ and $`e_y^TG^\circ(v)=\frac{z-\zeta^\circ}{v-\zeta^\circ}e_y^TG^\circ(z)`$; this gives (6.2). By the Sherman–Morrison formula and (6.1), $`\frac1{q(v)}=\frac1{q}+\frac{𝖱p/q^2}{1-𝖱(p/q+𝖻)}`$ with q = q(z), which is the first formula in (6.3). $`\frac{dg}{dv}=-\sigma(G_{0y})^2=-𝗎_y^2`$, and $`𝖱'(v)=-(v-\zeta^\circ)^{-2}`$. ∎

**Lemma 6.2 (base point).** Let V<sub>y</sub> = z for all y ∈ Z, and denote the corresponding Ξ by Ξ<sub>base</sub>. Then $`\|\Xi_{\mathrm{base}}\|\le S_0=K_SNe^{-2\nu\ell}`$, **for every exterior**.

*Proof.* For b ∈ 𝖢 let $`\psi^b=-(H^\sharp-E)^{-1}A_{\cdot,𝖢}e_b`$ on (I∪Y<sub>1</sub>)∖𝖢 and ψ<sup>b</sup> = 0 on the rest of Λ∖𝖢. By (5.1) $`|\psi^b_y|\le Ke^{-\nu|y|_\infty}`$. By the definition of H<sup>♯</sup> and since all neighbours of I are in I∪Y<sub>1</sub>, $`ℒ_{\Lambda\setminus 𝖢}\psi^b=-A_{\cdot,𝖢}e_b+r^b`$ with supp r<sup>b</sup> ⊂ Z, $`|r^b_y|\le Ke^{-\nu\ell}`$. Insert $`A_{\cdot,𝖢}e_b=r^b-ℒ_{\Lambda\setminus 𝖢}\psi^b`$ into $`(A_{𝖢,\cdot}G^\circ A_{\cdot,𝖢})_{ab}`$:
```math
(A_{𝖢,\cdot}G^\circ A_{\cdot,𝖢})_{ab}=r^a\cdot G^\circ r^b-r^a\cdot\psi^b-\psi^a\cdot r^b+\psi^a\cdotℒ_{\Lambda\setminus 𝖢}\psi^b=r^a\cdot G^\circ r^b-r^a\cdot\psi^b-\psi^a\cdot A_{\cdot,𝖢}e_b ,
```
and the last term is $`(A_{𝖢,𝖢^c}(H^\sharp-E)^{-1}A_{𝖢^c,𝖢})_{ab}`$. So $`\Xi_{\mathrm{base},ab}=r^a\cdot G^\circ r^b-r^a\cdot\psi^b`$. As $`-\mathrm{Im}\,ℒ_{\Lambda\setminus 𝖢}\ge w1_Z`$ whatever the exterior is, $`\|1_ZG^\circ1_Z\|\le1/w`$ by 1.1, and $`|\Xi_{\mathrm{base},ab}|\le(\frac1w+1)KNe^{-2\nu\ell}`$. ∎

We shall use two elementary facts about 𝒲<sub>0</sub>.

(P) *For every 𝖽 there is K(𝖽) such that $`\sup_{𝒲_0}|P|^2\le K(𝖽)|𝒲_0|^{-1}\int_{𝒢}|P|^2d\varphi`$ for all polynomials P on ℝ<sup>F′</sup> of degree ≤ 𝖽 and all measurable 𝒢 ⊂ 𝒲<sub>0</sub> with $`|𝒢|\ge\frac12|𝒲_0|`$.* (By compactness of the unit sphere for the sup norm on 𝒲<sub>0</sub>, |{|P| ≤ λ}| → 0 as λ → 0, uniformly on this sphere.)

(L) *If $`\hat{𝗄}\inℂ^{𝖢}`$, $`|\hat{𝗄}|=1`$, then $`|\{\varphi\in𝒲_0:|\hat{𝗄}\cdot\varphi|<\lambda\}|\le K\lambda|𝒲_0|`$.* (If $`|\hat{𝗄}_b|\ge c`$ for some b ∈ F′, $`\hat{𝗄}\cdot\varphi`$ is affine in the real variable φ<sub>b</sub> with slope of modulus ≥ c; otherwise, if the constant c > 0 is small enough, depending on φ<sup>0</sup>, $`|\hat{𝗄}\cdot\varphi|\ge\frac14`$ on 𝒲<sub>0</sub>.)

## 7. The absorbing-ring lemma

This is the main new tool: averaged over the ring and the cluster, a wave which reaches the root can have only a small part of its mass on configurations where the environment Ξ seen from the cluster is much larger than σ — uniformly in the exterior and in the source.

Fix the exterior, $`V_{I^\flat}\in𝒬_0`$ and numbers $`0\le w_j\le4\sigma_j`$ for the ports j ∈ Λ∖ℛ. Let 𝔼 be the expectation over φ (uniform on 𝒲) and V<sub>Z</sub> (i.i.d. with density 𝖿), and
```math
T=\sum_jw_j\,\sigma|G_{j0}|^2 .
```
For arbitrary passive entries (1.1) gives $`\mathrm{Im}\,G_{00}\ge\sigma|G_{00}|^2+\sum_j\sigma_j|G_{j0}|^2`$, hence $`T\le4\sigma\,\mathrm{Im}\,G_{00}-4\sigma^2|G_{00}|^2\le1`$. Let $`\theta=\theta_0(3+\log_2\frac1{s_1})^{-2}`$.

**Proposition 7.1.** There are c<sub>0</sub> ∈ (0,1), c<sub>3</sub> ∈ (0,1) and K (independent of W) such that, if S<sub>0</sub> = c<sub>0</sub>σ and W ≥ W<sub>0</sub>, for σ ≤ S ≤ c<sub>3</sub>
```math
𝔼\big[T;\ \|\Xi(V_Z)\|\ge S\big]\le𝖫\Big(\frac\sigma S\Big)^{1/6}𝔼\,T+KNs_1,\qquad𝖫=KN^4(1-\sqrt\varepsilon)^{-N}(1-2\omega_1)^{-N}\theta^{-1}.
```

*Proof. Step 0: freezing.* Let ℱ ⊂ Z and let values V<sub>ℱ</sub> ∈ ℝ<sup>ℱ</sup> be given. The *state* (ℱ,V<sub>ℱ</sub>) is the configuration of V<sub>Z</sub> with these values on ℱ and V<sub>y</sub> = z for y ∈ Z∖ℱ; its Ξ is denoted by Ξ<sub>\*</sub>. For y ∈ Z∖ℱ consider Ξ(v), ζ<sub>y</sub><sup>∘</sup>, 𝗄<sub>y</sub>, 𝖱<sub>y</sub> of Lemma 6.1(iii), the other coordinates being as in the state. All this is independent of φ. Call y *inert* (in this state) if
```math
\|\Xi(v)-\Xi_*\|< S_0/N\quad\text{for a.e. }v\in𝖶\text{ with }b(v)>0,\ |v-\zeta_y^\circ|\ge s_1 .
```
Start with ℱ = ∅. As long as there is an inert y ∈ Z∖ℱ, take the first one in a fixed order of Z and reveal V<sub>y</sub>; given the past it has the density 𝖿. If $`|V_y-\zeta_y^\circ|<s_1`$, stop ("failure"); otherwise add y to ℱ and continue. The probability of failure is at most KNs<sub>1</sub>, and as T ≤ 1 it contributes at most KNs<sub>1</sub>. Without failure the procedure ends in a state without inert y ∈ Z∖ℱ, and by Lemma 6.2
```math
\|\Xi_*\|\le\|\Xi_{\mathrm{base}}\|+N\cdot S_0/N\le2S_0 .\qquad(7.1)
```
Given the final state the potentials V<sub>y</sub>, y ∈ Z∖ℱ, are i.i.d. with density 𝖿, and φ is still uniform on 𝒲; denote this conditional expectation by 𝔼′. We show
```math
𝔼'[T;\|\Xi\|\ge S]\le𝖫(\sigma/S)^{1/6}\,𝔼'T .\qquad(7.2)
```
If ℱ = Z the left side is 0, because 2S<sub>0</sub> < σ ≤ S. If S < 8σ, (7.2) is trivial (𝖫 ≥ 2). So let ℱ ≠ Z and S ≥ 8σ.

*Step 1: the base quantities.* A star denotes values in the final state. By (6.1), (7.1), for c<sub>0</sub> small (note that $`S_0=c_0\sigma\le c_0`$), $`|q_*+i\sigma|\le KS_0\le\sigma/2`$ for all φ ∈ 𝒲<sub>0</sub>, so $`\frac\sigma2\le|q_*|\le2\sigma`$; in particular $`\det X_*=q_*\det X_{*F'F'}\ne0`$, and by the Schur complement ℒ<sub>Λ</sub> is invertible in the final state for *every* φ ∈ 𝒲<sub>0</sub>. For φ ∈ 𝒲<sub>0</sub>, y ∈ Z∖ℱ let
```math
\Theta_0(\varphi)=\sum_jw_j\sigma|G_{*j0}|^2,\qquad\Theta_y(\varphi)=\sum_jw_j|G_{*jy}|^2,\qquad\bar\Theta_0=\sup_{𝒲_0}\Theta_0,\ \bar\Theta_y=\sup_{𝒲_0}\Theta_y .
```
*For 𝒢 ⊂ 𝒲<sub>0</sub>, $`|𝒢|\ge\frac12|𝒲_0|`$, and Θ ∈ {Θ<sub>0</sub>,Θ<sub>y</sub>}: $`\sup_{𝒲_0}\Theta\le K|𝒲_0|^{-1}\int_{𝒢}\Theta\,d\varphi`$.* Indeed, with $`\Pi=\prod_{b\in F'}\varphi_b`$, by Lemma 6.1(i) $`\Pi\det X_*\,G_{*j0}`$ and $`\Pi\det X_*\,G_{*jy}`$ are polynomials in φ of degree ≤ 3|𝖢| (det X<sub>\*</sub> and the entries of the adjugate of X<sub>\*</sub> are affine in each diagonal entry of X<sub>\*</sub>; c(φ) is affine and φ<sub>b</sub> V<sub>b</sub>(φ) is affine in φ (φ<sub>0</sub> = 1)), and $`|\Pi\det X_*|=|\Pi||q_*||\det(M_{F'F'}-\Xi_{*F'F'})|\in[\sigma/K,K\sigma]`$ on 𝒲<sub>0</sub>. So the claim follows from (P), applied to each j.

*Step 2: probabilities.* *Let ℱ′ ⊃ ℱ, V<sub>y</sub> = z for y ∈ ℱ′∖ℱ, and let the other V<sub>y</sub> be random. Then $`ℙ'(\|\Xi\|\ge s)\le𝖫_0S_0/s`$ for s > 0, with $`𝖫_0=K(1-2\omega_1)^{-N}`$.* If ‖Ξ‖ ≥ s then $`|𝖾\cdot\Xi𝖾|\ge s/K`$ for one of the vectors $`𝖾=e_a,e_a+e_{a'}`$, a, a′ ∈ 𝖢. Let $`F=𝖾\cdot\Xi𝖾+iS_0`$. In each random variable V<sub>y</sub> (others real or z) F is a rational function of degree ≤ 1, holomorphic in the lower half-plane, with values in {Im ≥ S<sub>0</sub>} (Z<sup>♯</sup> is real); |F| ≥ |𝖾·Ξ𝖾|; and |F<sub>\*</sub>| ≤ KS<sub>0</sub>. For ϱ > 0 let $`U(F)=\frac1\pi\int_{|s'|>\varrho}\frac{\mathrm{Im}\,F\,ds'}{|s'-F|^2}`$; 0 ≤ U ≤ 1, U(F) ≥ ½ if |F| ≥ ϱ, and $`U(F)\le\frac{8|F|}{\pi\varrho}`$ if |F| ≤ ϱ/2. U∘F is bounded and harmonic in each variable in the lower half-plane and continuous up to ℝ except at one point; so by (3.2) and the Poisson formula, applied to one variable after the other, $`𝔼'U(F)\le(1-2\omega_1)^{-N}U(F_*)`$. With ϱ = s/K the claim follows (it is trivial if |F<sub>\*</sub>| > ϱ/2).

*Step 3: upper bound.* By the resolvent identity $`G_{j0}(V)=G_{*j0}-\sum_{y\in Z\setminusℱ}G_{*jy}(V_y-z)G_{y0}(V)`$, so with $`𝗎_y=\sqrt\sigma G_{y0}`$
```math
T\le2\Theta_0(\varphi)+2N\sum_{y\in Z\setminusℱ}\Theta_y(\varphi)\,|V_y-z|^2|𝗎_y(V)|^2 .
```
By (3.2), $`𝖿(v)|v-z|^2\le\frac{w}{\pi(1-2\omega_1)}\le1`$. Hence, 𝔼″ being the expectation over φ and the V<sub>y′</sub>, y′ ≠ y,
```math
𝔼'[T;\|\Xi\|\ge S]\le2\bar\Theta_0\,ℙ'(\|\Xi\|\ge S)+2N\sum_{y}\bar\Theta_y\;𝔼''\int_{ℝ}|𝗎_y(v)|^21_{\{\|\Xi(v)\|\ge S\}}dv .
```
Let y and all variables but v = V<sub>y</sub> be fixed. As in (1.1), Im g ≥ |g|<sup>2</sup>, so g = σG<sub>00</sub> lies in the disc $`|g-\frac i2|\le\frac12`$; v ↦ g(v) is a rational function of degree ≤ 1, so it is constant or injective on ℝ with values in a circle contained in this disc, and $`|𝗎_y|^2dv=|dg|`$ is the arc length. So *the last integral is always at most π*. Let $`S'=\sigma^{1/3}S^{2/3}\in[\sigma,S/2]`$ and let Ξ(z) be the value at V<sub>y</sub> = z. By Step 2, $`ℙ'(\|\Xi(z)\|\ge S')\le𝖫_0S_0/S'`$. Let ‖Ξ(z)‖ < S′ and ‖Ξ(v)‖ ≥ S. Then $`|𝖱(v)||𝗄|^2\ge S/2`$ by (6.2); in particular 𝗄 ≠ 0. For S ≤ c<sub>3</sub> small, in (6.3) |𝖻| ≤ K|𝗄|<sup>2</sup>, so $`|\frac1{𝖱(v)}-𝖻|\le3|𝗄|^2/S`$; moreover $`|\tilde\varphi_z-\varphi|\le KS'`$, $`|q(z)|\le\sigma+KS'`$. So with $`\hat{𝗄}=𝗄/|𝗄|`$
```math
|q(v)|\ge\frac{|p|}{|1/𝖱(v)-𝖻|}-|q(z)|\ge\frac S3\big(|\hat{𝗄}\cdot\varphi|-KS'\big)_+^2-\sigma-KS' .
```
There is K′ such that this is ≥ S′ if $`|\hat{𝗄}\cdot\varphi|\ge\lambda:=K'(S'/S)^{1/2}`$ (for c<sub>3</sub> small, KS′ ≤ λ/2). Then |g(v)| ≤ σ/S′ for all v in question; the part of a circle in a disc of radius γ is an arc of length at most 2πγ (it is not longer than the boundary of its convex hull). As 𝗄 does not depend on φ, and the law of φ has density $`\le\frac87|𝒲_0|^{-1}`$, (L) gives
```math
𝔼''\int_{ℝ}|𝗎_y|^21_{\{\|\Xi(v)\|\ge S\}}dv\le\pi𝖫_0\frac{S_0}{S'}+2\pi\frac\sigma{S'}+K\Big(\frac{S'}S\Big)^{1/2}\le K𝖫_0\Big(\frac\sigma S\Big)^{1/6}.
```
Altogether
```math
𝔼'[T;\|\Xi\|\ge S]\le KN𝖫_0\Big(\frac\sigma S\Big)^{1/6}\Big(\bar\Theta_0+\sum_{y\in Z\setminusℱ}\bar\Theta_y\Big).\qquad(7.3)
```

*Step 4: lower bound.* Each G<sub>j0</sub> is, in each variable V<sub>y</sub>, of the form $`(\alpha v+\beta)/(v-\zeta)`$, Im ζ ≥ 0 (and constant if Im ζ = 0, because $`w_j\sigma|G_{j0}|^2\le T\le1`$; ports with w<sub>j</sub> = 0 play no role). Fix y ∈ Z∖ℱ. Apply Lemma 3.3 to the variables V<sub>y′</sub>, y′ ≠ y, one after the other, keeping only |F(z)|<sup>2</sup>, and then to V<sub>y</sub>. By (1.2) $`G_{j0}(v)-G_{*j0}=-(v-z)G_{*jy}G_{y0}(v)`$, and $`𝖿(v)|v-z|^2\ge\frac w\pi b(v)1_{𝖶}(v)`$. So
```math
𝔼_{V_Z}'T\ge(1-\sqrt\varepsilon)^N\Big(\Theta_0(\varphi)+\frac w\pi\,\Theta_y(\varphi)\,\mathrm{len}_y(\varphi)\Big),\qquad\mathrm{len}_y(\varphi)=\int_{𝖶}b(v)|𝗎_y(v)|^2dv ,\qquad(7.4)
```
where 𝗎<sub>y</sub>(v) is computed in the final state with V<sub>y</sub> replaced by v. *Claim:*
```math
\mathrm{len}_y(\varphi)\ge\frac\theta{KN^2}\qquad\text{if }|\hat{𝗄}_y\cdot\varphi|\ge s_2,\qquad(7.5)
```
where $`\hat{𝗄}_y=𝗄_y/|𝗄_y|`$ (𝗄<sub>y</sub> ≠ 0, because y is not inert) and $`s_2=s_2(\rho,E)\in(0,1)`$ is chosen by (L) such that $`|\{\varphi\in𝒲_0:|\hat{𝗄}\cdot\varphi|<s_2\}|\le\frac18|𝒲_0|`$ for every unit vector $`\hat{𝗄}`$. Given (7.5), let $`𝒢=\{\varphi\in𝒲:|\hat{𝗄}_y\cdot\varphi|\ge s_2\}`$; $`|𝒢|\ge\frac34|𝒲_0|`$ by Lemma 5.1. Integrating (7.4) over φ and using Step 1, $`𝔼'T\ge(1-\sqrt\varepsilon)^NK^{-1}(\bar\Theta_0+\theta N^{-2}\bar\Theta_y)`$ for every y ∈ Z∖ℱ. Averaging over y, $`𝔼'T\ge(1-\sqrt\varepsilon)^NK^{-1}\theta N^{-3}(\bar\Theta_0+\sum_y\bar\Theta_y)`$, and (7.3) gives (7.2).

*Proof of (7.5).* All quantities refer to the final state and to y. Let β = |𝗄|<sup>2</sup>, D = z−ζ<sup>∘</sup>, |D| ≥ w. y is not inert, so there is v<sub>0</sub> ∈ 𝖶 with (3.1), $`r:=|v_0-\zeta^\circ|\ge s_1`$ and $`\beta|𝖱(v_0)|\ge S_0/N`$. For v ∈ 𝖶, w ≤ |v−z| ≤ 3h and $`|𝖱(v)|=\frac{|v-z|}{|v-\zeta^\circ||D|}`$. Hence, with $`\varrho:=\frac\beta{S_0|D|}`$,
```math
r\le KN\varrho .
```
By Section 6, $`\mathrm{Im}\,\Xi_*\ge w\,\overline{\kappa_y(z)}\kappa_y(z)^T`$ and 𝗄 = Dκ<sub>y</sub>(z); taking traces, $`w\beta|D|^{-2}\le K S_0`$, that is ϱ ≤ K|D|. By (7.1), for c<sub>0</sub> small (again S<sub>0</sub> ≤ c<sub>0</sub>), $`|\tilde\varphi_*-\varphi|\le KS_0\le s_2/2`$, so $`|p|\ge\beta s_2^2/4`$; also |p|, |𝖻| ≤ Kβ and |q<sub>\*</sub>| ≤ 2σ. By (6.3) $`|1-𝖻𝖱||q(v)|\le|q_*||1-𝖻𝖱|+|p𝖱|\le2\sigma+K\beta|𝖱|`$, so
```math
|𝗎_y(v)|^2\ge\frac{\sigma\beta s_2^2/4}{|v-\zeta^\circ|^2(2\sigma+K\beta|𝖱(v)|)^2}\ge\frac{\sigma\beta}{K\big(\sigma|v-\zeta^\circ|+\beta/|D|\big)^2}\qquad(v\in𝖶).
```
Let J be the dyadic interval containing v<sub>0</sub> whose length 2<sup>−k</sup> satisfies $`\frac12\min(h,\max(r,\varrho))<2^{-k}\le\min(h,\max(r,\varrho))`$. J ⊂ 𝖶, because 2<sup>−k</sup> ≤ h and v<sub>0</sub> ∈ 𝖶. On J, $`|v-\zeta^\circ|\le r+\max(r,\varrho)\le KN\varrho`$, so $`\sigma|v-\zeta^\circ|\le KN\sigma\frac\beta{S_0|D|}\le KN\beta/|D|`$ (the last K contains 1/c<sub>0</sub>; it does not enter the conditions on c<sub>0</sub>) and $`|𝗎_y(v)|^2\ge\frac{\sigma|D|^2}{KN^2\beta}\ge\frac{|D|}{KN^2\varrho}`$. By (3.1), $`\int_Jb\ge\theta_0(k+1)^{-2}2^{-k}`$, and $`2^{-k}\ge\frac12\min(h,s_1)`$ shows that $`\theta_0(k+1)^{-2}\ge\theta`$ for W ≥ W<sub>0</sub>. Therefore
```math
\mathrm{len}_y\ge\theta\cdot\tfrac12\min(h,\varrho)\cdot\frac{|D|}{KN^2\varrho}=\frac\theta{2KN^2}\min\Big(\frac{h|D|}\varrho,|D|\Big)\ge\frac\theta{KN^2},
```
as |D| ≥ w and |D|/ϱ ≥ 1/K. ∎

## 8. Closing a cell is cheap

Notation of Sections 5–7. Let μ be the number of Lemma 2.1 for x = 0, ξ = c(φ)−iσ, ϖ = 𝖿<sub>c(φ)</sub>; ζ = ξ−q; μ := 0 if Im ζ = 0.

**Lemma 8.1.** Let Im ζ > 0 and $`Z_\sigma(c)\ge a_1/2`$. Then
```math
\mu=-\frac q{\pi Z_\sigma(c)}\cdot\frac{𝒜(\zeta)-𝒜(\bar\xi)}{\zeta-\bar\xi}\,,\qquad|\mu|\le K,\qquad|\mu|\le K\big(𝖬(\mathrm{Re}\,\zeta)+𝖬(c)\big)\ \text{ if }\,\mathrm{Im}\,\zeta,2\sigma\le h_1,
```
where $`𝖬(u)=\sup\{|𝒜(\zeta')-b_1|:|\mathrm{Re}\,\zeta'-u|\le3\,\mathrm{Im}\,\zeta',\ 0<\mathrm{Im}\,\zeta'\le h_1\}`$ (this depends on h<sub>1</sub>; it is a lower semicontinuous function of u, because by continuity of 𝒜 the open cone gives the same supremum) and K depends on a<sub>1</sub> only. Moreover, for every fixed K′, $`\frac1{h_1}\int_{|u-V_0^0|\le K'h_1}𝖬(u)\,du\to0`$ as h<sub>1</sub> → 0.

*Proof.* As 1/(·−ζ) is bounded and holomorphic in the lower half-plane, $`\int P_\sigma(v-c)\frac{dv}{v-\zeta}=\frac1{\xi-\zeta}=\frac1q`$. With $`\frac1{v-\zeta}-\frac1q=\frac{\xi-v}{q(v-\zeta)}`$ and $`P_\sigma(v-c)=\frac\sigma{\pi(v-\xi)(v-\bar\xi)}`$,
```math
\mu=\frac{q^2}{\sigma Z_\sigma(c)}\int P_\sigma(v-c)a(v)\Big(\frac1{v-\zeta}-\frac1q\Big)dv=-\frac q{\pi Z_\sigma(c)}\int\frac{a(v)\,dv}{(v-\bar\xi)(v-\zeta)},
```
which is the formula. If $`|\zeta-\bar\xi|\ge\sigma/2`$, then $`|q|=|\zeta-\xi|\le|\zeta-\bar\xi|+2\sigma\le5|\zeta-\bar\xi|`$, and $`|\mu|\le\frac{10}{\pi a_1}(|𝒜(\zeta)-b_1|+|𝒜(\bar\xi)-b_1|)`$. If $`|\zeta-\bar\xi|<\sigma/2`$, then |q| ≤ 3σ, and since 𝒜 is holomorphic in |ζ′−ξ̄| < σ, Cauchy's estimate gives $`|𝒜(\zeta)-𝒜(\bar\xi)|\le\frac4\sigma|\zeta-\bar\xi|\sup|𝒜(\zeta')-b_1|`$, the supremum over $`|\zeta'-\bar\xi|\le\frac34\sigma`$, where $`|\mathrm{Re}\,\zeta'-c|\le3\,\mathrm{Im}\,\zeta'`$. This proves both bounds (|𝒜| ≤ π). For the last claim let $`F=|𝒜^+-b_1|\le2\pi`$. For ζ′ as in the definition of 𝖬(u), $`|𝒜(\zeta')-b_1|\le P_{\mathrm{Im}\,\zeta'}*F(\mathrm{Re}\,\zeta')\le C\,P_{\mathrm{Im}\,\zeta'}*F(u)`$. Split F = F<sub>1</sub>+F<sub>2</sub>, $`F_1=F1_{\{|v-V_0^0|\le2K'h_1\}}`$. The contribution of F<sub>1</sub> is at most C times its Hardy–Littlewood maximal function, whose integral over $`|u-V_0^0|\le K'h_1`$ is $`\le C(K'h_1)^{1/2}\|F_1\|_2\le C(K'h_1)^{1/2}(\int F_1)^{1/2}=o(h_1)`$. The contribution of F<sub>2</sub> is at most $`C\int_{|v-V_0^0|>2K'h_1}\frac{h_1F(v)dv}{|v-V_0^0|^2}\to0`$. Both use that V<sub>0</sub><sup>0</sup> is a Lebesgue point of 𝒜<sup>+</sup> with value b<sub>1</sub>. ∎

**Proposition 8.2.** For W ≥ W<sub>0</sub>(ρ,E), every exterior, every $`V_{I^\flat}\in𝒬_0`$ and all $`0\le w_j\le4\sigma_j`$ (j the ports in Λ∖ℛ), with 𝔼, T as in Section 7,
```math
𝔼[|\mu|\,T]\le\delta\,𝔼\,T+KNs_1,\qquad\delta=\tfrac18 .
```

*Proof.* Let $`S_2=\varepsilon_2\sigma^{1/2}`$, ε<sub>2</sub> ∈ (0,1) a small constant (depending on constants K only). For W ≥ W<sub>0</sub>, σ ≤ S<sub>2</sub> ≤ c<sub>3</sub>.

*(A) ‖Ξ‖ ≥ S<sub>2</sub>.* By Lemma 8.1 and Proposition 7.1, $`𝔼[|\mu|T;\|\Xi\|\ge S_2]\le K𝖫\varepsilon_2^{-1/6}\sigma^{1/12}\,𝔼 T+KNs_1`$. By (5.2), (5.3) and $`\theta^{-1}\le K\log^2W`$,
```math
𝖫\sigma^{1/12}\le KN^5e^{\nu\ell/24}(\log W)^2e^{-\nu\ell/6}=KN^5(\log W)^2e^{-\nu\ell/8}\le KN^5(\log W)^{-1},
```
because $`\ell\ge\frac{24}\nu\log\log W`$. So for W ≥ W<sub>0</sub> the coefficient of 𝔼T is ≤ δ/4.

*(B) ‖Ξ‖ < S<sub>2</sub>.* Recall that the constants K<sup>♮</sup> do not depend on h<sub>1</sub> nor on anything chosen after h<sub>1</sub> (subsection 5.1); other constants K may depend on h<sub>1</sub>. Fix V<sub>Z</sub> with ‖Ξ‖ < S<sub>2</sub>; 𝔼<sub>φ</sub> is the average over φ ∈ 𝒲. Let $`𝒦(u)=\sum_jw_j|\kappa_j\cdot u|^2`$ for u ∈ ℂ<sup>𝖢</sup> and $`\|𝒦\|=\max_{|u|=1}𝒦(u)`$. By Lemma 6.1, $`T=\sigma𝒦(\tilde\varphi)/|q|^2`$. Put
```math
q_1=-i\sigma-\varphi^T\Xi\varphi,\qquad T_1=\sigma𝒦(\varphi)/|q_1|^2,\qquad T_2=\sigma\|𝒦\|S_2^2/|q_1|^2 .
```
**As Ξ<sub>e·</sub> = 0 and κ<sub>j,e</sub> = 0, the quantities $`q_1,T_1,T_2`$ and the vector Ξφ are constant along e-lines.** Since Im Ξ ≥ 0, Im q<sub>1</sub> ≤ −σ. By (6.1), for all φ ∈ 𝒲<sub>0</sub>, $`|q-q_1|\le KS_2^2=K\varepsilon_2^2\sigma\le\frac13|q_1|`$ (so |q| ≥ ⅔σ) and $`|\tilde\varphi-\varphi|\le KS_2`$. As 𝒦<sup>1/2</sup> is a seminorm,
```math
T\le5T_1+KT_2,\qquad T_1\le4T+KT_2 .\qquad(8.1)
```

*$`𝔼_\varphi T_2\le K\varepsilon_2^4\,𝔼_\varphi T_1`$.* Indeed $`T_2\le\|𝒦\|S_2^2/\sigma`$, because |q<sub>1</sub>| ≥ σ. On the other hand |q<sub>1</sub>| ≤ KS<sub>2</sub>, and with a unit vector u<sub>0</sub> such that $`𝒦(\varphi)\ge\|𝒦\||\overline{u_0}\cdot\varphi|^2`$, (L) gives $`𝔼_\varphi T_1\ge\frac{\sigma\|𝒦\|}{KS_2^2}`$. The quotient of the two bounds is $`K(S_2^2/\sigma)^2=K\varepsilon_2^4`$. So for ε<sub>2</sub> small (depending on h<sub>1</sub>) all terms KT<sub>2</sub> in (8.1) are negligible: $`𝔼_\varphi[5T_1+KT_2]\le6\,𝔼_\varphi T_1\le30\,𝔼_\varphi T`$.

*For every e-line L meeting 𝒲, $`\int_{L\cap𝒲}|\mu|\,d\varphi_e\le\delta_1|L\cap𝒲|`$, where $`\delta_1:=\frac{K^\natural}{h_1}\int_{|u-V_0^0|\le K^\natural h_1}𝖬(u)du`$.* On 𝒲, $`Z_\sigma(c)\ge a_1/2`$, and |L∩𝒲| ≥ h<sub>1</sub> (by the definition of 𝒲 in 5.5, L∩𝒲 = L∩𝒲<sub>1</sub> for a line L that meets 𝒲). Along L, $`c=\text{const}-\varphi_e`$ and ζ = c−iσ−q with $`q=q_1-(\Xi\varphi)^T𝖭(\varphi)\,\Xi\varphi`$, where only 𝖭 depends on φ<sub>e</sub>; so $`|dq/d\varphi_e|\le KS_2^2\le\frac12`$, and Re ζ is a monotone function of φ<sub>e</sub> with derivative of modulus ≥ ½. Moreover $`|q|\le KS_2\le h_1`$ for W ≥ W<sub>0</sub>, so Im ζ ≤ h<sub>1</sub> and $`|c-V_0^0|,|\mathrm{Re}\,\zeta-V_0^0|\le K^\natural h_1`$ by 5.4. Now integrate the last bound of Lemma 8.1 over L∩𝒲, with c and Re ζ as new variables.

By Lemma 8.1 δ<sub>1</sub> → 0 as h<sub>1</sub> → 0; **h<sub>1</sub> is chosen so small that δ<sub>1</sub> ≤ δ/120**. As T<sub>1</sub>, T<sub>2</sub> are constant along e-lines,
```math
𝔼_\varphi[|\mu|T]\le𝔼_\varphi[|\mu|(5T_1+KT_2)]\le\delta_1𝔼_\varphi[5T_1+KT_2]\le30\delta_1\,𝔼_\varphi T\le\tfrac\delta4𝔼_\varphi T .
```
Integrating over V<sub>Z</sub> and adding (A) proves the proposition. ∎

*Remark.* This is the place where a general bounded density differs from one which is bounded below on an interval: if Re ζ lies in a gap of 𝖠 and Im ζ is small, |μ| is of order one. The exterior could try to place ζ in a gap; but moving φ<sub>e</sub> moves c and ζ together and leaves q and T essentially unchanged, so the gap is averaged out.

## 9. An open root sees its cell

**Lemma 9.1.** Let k ∈ ℂ<sup>Λ</sup> vanish on ℛ and u = Gk. For z′ ∈ {Im < 0}<sup>ℛ</sup> let u<sub>y</sub>(z′) be the value of u<sub>y</sub> when all diagonal entries V<sub>a</sub>−E (a ∈ ℛ), including the root, are replaced by z′<sub>a</sub>−E, and put
```math
𝔞=\max\{|u_y(z')|^2:\ y\in I\cup Y_1,\ z'\in\{-i,-2i\}^{ℛ}\}.
```
𝔞 depends only on k and the exterior. Let 1 ≤ D ≤ log W. There is $`K_1=K_1(W)=W^{o(1)}`$ (depending on ρ, E and W only) such that for every exterior and every such k:

(i) $`𝔼_{\text{open cell}}\big[\sigma|u_0|^2\big]\ge𝔞/K_1`$.

(ii) For y ∈ I∪Y<sub>1</sub>, λ ≥ 1: $`ℙ(|u_y|^2>\lambda𝔞)\le K_1\lambda^{-1/4}`$ for the open cell. If the root is closed and V<sub>ℛ</sub> has a density $`\le2\prod_{y\inℛ}\rho(V_y)`$, then $`ℙ(|u_y|^2>\lambda𝔞,\ |V_{y'}|\le D\ \forall y'\inℛ)\le K_1\lambda^{-1/4}`$.

*Proof.* Eliminating Λ∖ℛ we get u|<sub>ℛ</sub>= R(V)k′, $`R(V)=(A_{ℛ}+\mathrm{diag}\,V-E-\Sigma)^{-1}`$, with a symmetric matrix Σ, Im Σ ≥ 0, and a vector k′, both independent of V<sub>ℛ</sub>; and Σe<sub>a</sub> = 0 for a ∈ I∪Y<sub>1</sub>, since a has no neighbour outside ℛ. In each coordinate v = V<sub>y′</sub>, u<sub>y</sub> has the form $`F(v)=(\alpha v+\beta)/(v-\zeta)`$, Im ζ ≥ 0, and α = 0 if y′ = y (1.2). We use two elementary facts. Let D ≥ 1.

(U) *If |Re v| ≤ D and −1 ≤ Im v ≤ 0, then $`|F(v)|\le(2D+3)\big(1+\frac{D+2}{|v-\zeta|}\big)\max(|F(-i)|,|F(-2i)|)`$.* Indeed the numerator p(v) = αv+β satisfies $`p(v)=-i(v+2i)p(-i)+i(v+i)p(-2i)`$, $`|p(-ji)|=|ji+\zeta||F(-ji)|`$ and $`|ji+\zeta|\le|v-\zeta|+D+2`$ for j = 1, 2.

(D) *Let |Re z′| ≤ 1, −2 ≤ Im z′ ≤ −1, η ∈ (0,1]. Then $`|F(v)|\ge\eta(D+4)^{-2}|F(z')|`$ for all v ∈ [−D,D] outside a set of length ≤ 2η. If α = 0 this holds with η = 1 for all v with |Re v| ≤ D, −1 ≤ Im v ≤ 0.* Indeed |z′−ζ| ≥ 1 and |v−z′| ≤ D+3 give $`|v-\zeta|\le(D+4)|z'-\zeta|`$, which settles α = 0; if α ≠ 0, $`F(v)=\alpha(v-v_0)/(v-\zeta)`$, and $`|z'-v_0|\le(D+3)+|v-v_0|\le\frac{D+4}\eta|v-v_0|`$ if |v−v<sub>0</sub>| ≥ η.

*Order of the coordinates.* For the open cell we order ℛ as follows: first I<sup>♭</sup>, then F′, then Z, the root last. By 5.6 and since the Jacobian of φ ↦ V<sub>F′</sub>(φ) is bounded below, $`(V_y)_{y\inℛ\setminus\{0\}}`$ has a joint density of the form $`\prod_{y\in I^\flat}g_y(V_y)\cdot g_{F'}(V_{F'}|V_{I^\flat})\prod_{y\in Z}𝖿(V_y)`$ with factors ≤ K, supported where all |V<sub>y</sub>| ≤ K; and |Re ξ| ≤ K. In particular, if ℰ<sub>y</sub> ⊂ ℝ is a set of length ≤ 2η determined by the coordinates preceding y, then $`ℙ(V_y\inℰ_y)\le K\eta`$ (for y ∈ F′ integrate the joint density over [−K,K]<sup>F′</sup>).

*Proof of (i).* Let $`𝔞=|u_y(z^0)|^2`$, y ∈ I∪Y<sub>1</sub>, $`z^0\in\{-i,-2i\}^{ℛ}`$, and G<sup>0</sup> = R(z<sup>0</sup>); ‖R(z′)‖ ≤ 1 if all Im z′<sub>a</sub> ≤ −1. Let $`c_1=\frac1{2(|E|+6)^2}`$ and join b, b′ ∈ ℛ if $`|G^0_{bb'}|\ge c_1`$. *All of I∪Y<sub>1</sub> lies in one component of this graph.* Otherwise let 𝒮 be the component of some site of I∪Y<sub>1</sub> and a ∈ 𝒮, a′ ∉ 𝒮 neighbours in I∪Y<sub>1</sub>. The column $`m_a=(z^0_a-E)e_a+\sum_{a''\sim a}e_{a''}`$ of (G<sup>0</sup>)<sup>−1</sup> has ℓ<sup>1</sup>-norm ≤ |E|+6, and likewise m<sub>a′</sub>. With P = 1<sub>𝒮</sub>, $`G^0m_{a'}=e_{a'}`$ and $`m_a^TG^0=e_a^T`$,
```math
m_a^T(PG^0-G^0P)m_{a'}=P(a')(m_a)_{a'}-P(a)(m_{a'})_a=-1 ,
```
but the entries $`(P(b)-P(b'))G^0_{bb'}`$ of PG<sup>0</sup>−G<sup>0</sup>P are smaller than c<sub>1</sub> in modulus, so the left side is ≤ ½ in modulus: a contradiction.

So there is a path $`y=y_0,\dots,y_m=0`$ of distinct sites with $`|G^0_{y_iy_{i+1}}|\ge c_1`$. Let s = c<sub>1</sub>/2. We construct z<sup>i</sup> with $`z^i-z^0\in\{0,s\}^{ℛ}`$, supported on $`\{y_0,\dots,y_{i-1}\}`$, and $`|u_{y_i}(z^i)|\ge(c_1s/6)^i\sqrt{𝔞}`$. Given z<sup>i</sup>, $`\|R(z^i)-G^0\|\le s`$, so $`|R(z^i)_{y_{i+1}y_i}|\ge c_1/2`$. If $`|u_{y_{i+1}}(z^i)|\ge\frac{c_1s}6|u_{y_i}(z^i)|`$ take $`z^{i+1}=z^i`$. Otherwise add s to the coordinate y<sub>i</sub>: by (1.2)
```math
u_{y_{i+1}}(z^{i+1})=u_{y_{i+1}}(z^i)-\frac{s\,R(z^i)_{y_{i+1}y_i}u_{y_i}(z^i)}{1+sR(z^i)_{y_iy_i}},
```
whose modulus is at least $`(\frac{c_1s}3-\frac{c_1s}6)|u_{y_i}(z^i)|`$. Thus $`|u_0(z^m)|\ge(c_1s/6)^{n_0}\sqrt{𝔞}`$. Now replace the coordinates of z<sup>m</sup> one after the other, in the order fixed above, by the entries of the open cell. For the sites other than the root apply (D) (with D = K) and η = 1/(Kn<sub>0</sub>); the exceptional set of V<sub>y</sub> is determined by the previous coordinates, so the total exceptional probability is ≤ ½. For the root, which comes last, α = 0 and (D) applies with v = ξ without exception. So $`|u_0|\ge(Kn_0)^{-n_0}\sqrt{𝔞}`$ with probability ≥ ½. As n<sub>0</sub> ≤ Kℓ<sup>2</sup>, this proves (i).

*Proof of (ii).* Number the sites of ℛ by 1, …, n<sub>0</sub> (for the open cell in the order fixed above) and let B<sub>j</sub> be the maximum of |u<sub>y</sub>| when the coordinates 1, …, j have their actual values and the others run through $`\{-i,-2i\}^{n_0-j}`$. B<sub>0</sub> ≤ √𝔞, $`B_{n_0}=|u_y|`$, and by (U) $`B_j\le𝖫_jB_{j-1}`$, $`𝖫_j=(2D+3)\big(1+\max_{z'}\frac{D+2}{|V_j-\zeta_j(z')|}\big)`$, where z′ runs through $`2^{n_0-j}`$ values and ζ<sub>j</sub>(z′) depends on $`V_1,\dots,V_{j-1}`$ and z′ only. As $`\int_{-D}^D|v-\zeta|^{-1/2}dv\le4\sqrt{2D}`$, we have $`\int_{-D}^D𝖫_j^{1/2}dV_j\le2^{n_0}(KD)^2`$ for fixed $`V_1,\dots,V_{j-1}`$. For the open root $`𝖫_j\le KD^2/\sigma`$, since |ξ−ζ| ≥ σ. Bound the joint density of the V<sub>y</sub>, y not an open root, by K<sup>n<sub>0</sub></sup> on $`[-D,D]^{n_0-1}`$, D = K, for the open cell, and by $`2\prod\rho\le2K^{n_0}`$ on $`[-D,D]^{n_0}`$ for the closed one, and integrate successively over $`V_{n_0},V_{n_0-1},\dots`$:
```math
𝔼[|u_y|^{1/2};|V|\le D]\le(2^{n_0}K^3D^2)^{n_0}\sigma^{-1}𝔞^{1/4}=W^{o(1)}𝔞^{1/4},
```
because n<sub>0</sub> ≤ Kℓ<sup>2</sup>, ℓ ≤ K log log W, D ≤ log W. Markov's inequality gives (ii) (if 𝔞 = 0, then u<sub>y</sub> = 0 a.s. on {|V| ≤ D}). ∎

## 10. Fractional moments, blocks, a criterion, and the proof under (H2)

**Lemma 10.1 (a priori bound).** Let ℒ<sub>Λ</sub> be passive, x, y ∈ Λ, and let V<sub>x</sub>, V<sub>y</sub> be independent (if x ≠ y) with densities ≤ ‖ρ‖<sub>∞</sub>, everything else fixed. Then $`ℙ(|G_{xy}|\ge s)\le8\|\rho\|_\infty/s`$ for all s > 0; hence $`𝔼|G_{xy}|^\vartheta\le(8\|\rho\|_\infty)^\vartheta/(1-\vartheta)`$, 0 < ϑ < 1. If σ<sub>x</sub> > 0 then, whatever V<sub>x</sub> is, $`|G_{xy}|^2\le\sigma_x^{-1}|G_{yy}|`$.

*Proof.* The last claim is (1.1). If x = y, $`|V_x-\zeta|\le1/s`$ has probability ≤ 2‖ρ‖<sub>∞</sub>/s. Let x ≠ y. By the Schur formula the restriction of G to {x,y} is the inverse of $`\begin{pmatrix}V_x-a&-b\\-b&V_y-e\end{pmatrix}`$ with a, b, e ∈ ℂ independent of V<sub>x</sub>, V<sub>y</sub>. So $`|G_{xy}|=|b|/|XY-b^2|`$, X = V<sub>x</sub>−a, Y = V<sub>y</sub>−e. For fixed V<sub>y</sub>, |G<sub>xy</sub>| ≥ s means that V<sub>x</sub> lies in a disc of radius |b|/(s|Y|), so the conditional probability is $`\le2\|\rho\|_\infty|b|/(s|Y|)`$. This gives at most 2‖ρ‖<sub>∞</sub>/s for the event with |Y| ≥ |b|, and similarly for the event with |X| ≥ |b|. Let now |X|, |Y| < |b|. If |b|s < 2, then |X| < 2/s, an event of probability ≤ 4‖ρ‖<sub>∞</sub>/s. If |b|s ≥ 2, then $`|XY|\ge|b|^2-|b|/s\ge|b|^2/2`$, so |Y| ≥ |b|/2 and the conditional probability is ≤ 4‖ρ‖<sub>∞</sub>/s. ∎

We write ϑ<sub>0</sub> = ⅙, and G(m,m′) for the W×W block of G between the columns m and m′ (columns identified with ℤ<sub>W</sub>). ‖·‖ is the operator norm; $`\|M\|^\vartheta\le\sum_{a,b}|M_{ab}|^\vartheta`$ for ϑ ≤ 1.

**10.2 Cutting at a column.** Let $`\Lambda=[a,b]\timesℤ_W`$, a < s < b, σ = 0 on column s; $`G_{<s},G_{>s}`$ belong to the parts left and right of column s. By the resolvent identity, for sites x left and y right of column s,
```math
G_\Lambda(x,y)=G_{< s}(x,\{s-1\})\,G_\Lambda(s,s)\,G_{>s}(\{s+1\},y).\qquad(10.1)
```
If the potentials on column s are i.i.d. with density ρ and independent of all the rest, then, conditionally on the rest, $`𝔼\|G_\Lambda(s,s)\|^{\vartheta_0}\le K_3W^2`$ by Lemma 10.1. We take K<sub>3</sub> ≥ 1.

**10.3 End ports.** Let $`\Lambda=[1,M]\timesℤ_W`$ with arbitrary passive entries on columns 2, …, M−1, and potentials on columns 1, M i.i.d. with density ρ, independent of the rest. Let $`G^{cc},G^{co},G^{oo}`$ be the Green functions with no additional term, with −i added on column M, and with −i added on the columns 1 and M. The resolvent identity gives
```math
G^{co}(1,M)=(1-iG^{co}(1,1))G^{oo}(1,M),\qquad G^{cc}(1,M)=G^{co}(1,M)(1-iG^{cc}(M,M)).
```
By Hölder's inequality and Lemma 10.1 (with ϑ = ½ for the two brackets), with ‖·‖<sub>2</sub> the Hilbert–Schmidt norm,
```math
𝔼\|G^{cc}(1,M)\|^{\vartheta_0}\le K_4W^{4/3}\big(𝔼\|G^{oo}(1,M)\|_2^2\big)^{1/12}.\qquad(10.2)
```

**Lemma 10.2 (criterion).** Let $`b_M=𝔼\|G_{[1,M]}(1,M)\|^{\vartheta_0}`$ for the original model H−E on [1,M]×ℤ<sub>W</sub>. If $`K_3W^2b_M\le e^{-1}`$ for some M ≥ 1, then $`\gamma_W(E)\ge\frac3{M+1}`$.

*Proof.* Let $`N_m=m(M+1)-1`$. Then [1,N<sub>m</sub>] consists of m intervals of length M separated by single columns. By (10.1), applied successively to these columns, and independence, $`𝔼\|G_{[1,N_m]}(1,N_m)\|^{\vartheta_0}\le(K_3W^2)^{m-1}b_M^m\le e^{-m}`$. By Chebyshev and Borel–Cantelli, almost surely $`\|G_{[1,N_m]}(1,N_m)\|\le e^{-3m}`$ for all large m. Let Hu = Eu on ℕ×ℤ<sub>W</sub> with u<sub>0</sub> = 0, u<sub>1</sub> = a ∈ ℝ<sup>W</sup> (u<sub>n</sub> ∈ ℝ<sup>W</sup> is the restriction to column n). Then $`(H_{[1,N]}-E)u=-u_{N+1}`$ (placed at column N), so $`a=-G_{[1,N]}(1,N)u_{N+1}`$, and $`|u_{N_m+1}|\ge e^{3m}|a|`$ for all a and all large m. By the Oseledets theorem (𝔼 log<sup>+</sup>‖T‖ < ∞ by the moment assumption) the initial data (u<sub>1</sub>,u<sub>0</sub>) whose solutions have growth rate ≤ γ<sub>W</sub>(E) form a linear space whose dimension is the number of exponents ≤ γ<sub>W</sub>(E). The exponents are $`\pm\gamma_1,\dots,\pm\gamma_W`$, so this dimension is at least W+1, and the space meets the W-dimensional space {u<sub>0</sub> = 0} in some (a,0) ≠ 0. Hence $`\gamma_W(E)\ge\limsup_m3m/(N_m+1)=3/(M+1)`$. ∎

**10.4 Fixed W.** *For every W ≥ 3 and E ∈ ℝ, γ<sub>W</sub>(E) > 0.* This is a classical fact (Goldsheid–Margulis). We quote it from D. Macera, S. Sodin, *Anderson localisation for quasi-one-dimensional random operators*, arXiv:2110.00097v2 (17 April 2022; published in Ann. Henri Poincaré 23 (2022), 4227–4247; I read the arXiv version), Corollary 3.2: for $`(H\psi)(x)=L_x\psi(x+1)+V_x\psi(x)+L_{x-1}^T\psi(x-1)`$ with values in ℂ<sup>W</sup>, $`\{L_x\}\subset GL(W,ℝ)`$ and {V<sub>x</sub>} (real symmetric) i.i.d. and jointly independent, one has $`\gamma_1(E)>\dots>\gamma_W(E)>0`$ for every E ∈ ℝ if (A) $`𝔼(\|V_0\|^\eta+\|L_0\|^\eta+\|L_0^{-1}\|^\eta)<\infty`$ for some η > 0; (B) the Zariski closure of the group generated by ℒℒ<sup>−1</sup> meets ℒ = supp L<sub>0</sub> (true if 1 ∈ ℒ); (C) 𝒮 = supp V<sub>0</sub> is irreducible and 𝒮−𝒮 contains a matrix of rank one. Here L<sub>x</sub> = 1 and V<sub>x</sub> = adjacency matrix of the cycle ℤ<sub>W</sub> plus a diagonal matrix with i.i.d. entries of density ρ. (A) is the moment assumption with η = min(b,1). As supp ρ has more than one point, 𝒮−𝒮 contains multiples of all e<sub>j</sub> e<sub>j</sub><sup>T</sup>, and an invariant subspace of 𝒮 is a coordinate subspace invariant under the adjacency matrix of a connected graph, hence trivial: (C).

*Consequence.* It suffices to prove $`\gamma_W(E)\ge W^{-C}`$ for W ≥ W<sub>0</sub>(ρ,E) with an absolute C.

**10.5 Proof of the theorem under (H2).** Now $`|V_x-E|=4+U_x`$ with U<sub>x</sub> ≥ 0 a.s., and since ρ is a density there is u<sub>\*</sub> ∈ (0,1] with $`ℙ(U_x\ge u_*)\ge\frac12`$. Let M = W, $`\Lambda=[1,W]\timesℤ_W`$, R = ⌈log W⌉. Cover Λ by at most W<sup>2</sup> squares of side R such that every site lies in at most four of them, and let Ω be the event that each of them contains a site with U<sub>x</sub> ≥ u<sub>\*</sub>; $`ℙ(\Omega^c)\le W^22^{-R^2}`$.

On Ω let ϕ = |ψ|, ψ ∈ ℓ<sup>2</sup>(Λ), and $`𝒟=\mathrm{diag}(4+U_x)`$. Since each site has at most four neighbours,
```math
\langle\psi,(𝒟\pm A_\Lambda)\psi\rangle\ge\sum_xU_x\phi_x^2+\sum_{\text{edges of }\Lambda}(\phi_x-\phi_y)^2 .
```
In a square B of side R with a site x<sub>0</sub>, $`U_{x_0}\ge u_*`$, join x ∈ B to x<sub>0</sub> by a path of at most 2R edges first horizontal, then vertical: $`\phi_x^2\le2\phi_{x_0}^2+4R\sum_{\text{path}}(\phi-\phi')^2`$, so $`\sum_B\phi^2\le2R^2\phi_{x_0}^2+4R^3\sum_{\text{edges of }B}(\phi-\phi')^2`$. So, with $`\lambda_0=cu_*R^{-3}`$ (c ≤ 1 absolute), $`\sum\min(U,1)\phi^2+\sum(\phi-\phi')^2\ge\lambda_0\sum\phi^2`$. Hence
```math
𝒟\pm A_\Lambda\ge\tfrac12U+\tfrac12\lambda_0\ge\lambda𝒟,\qquad\lambda=\lambda_0/8 .
```
So $`T=𝒟^{-1/2}A_\Lambda𝒟^{-1/2}`$ satisfies ‖T‖ ≤ 1−λ. With $`\Theta=\mathrm{diag}(\mathrm{sgn}(V_x-E))`$ we have $`H_\Lambda-E=𝒟^{1/2}(\Theta+T)𝒟^{1/2}`$ and $`(\Theta+T)^{-1}=\sum_{n\ge0}(-\Theta T)^n\Theta`$. As T<sub>xy</sub> ≠ 0 only for neighbours, the entry (x,y) of the n-th term vanishes for $`n<|x_1-y_1|`$, and 𝒟 ≥ 4, so
```math
|G_\Lambda(x,y)|\le\tfrac1{4\lambda}(1-\lambda)^{|x_1-y_1|}\quad\text{on }\Omega .
```
Therefore, by the Cauchy–Schwarz inequality and Lemma 10.1 on Ω<sup>c</sup>,
```math
b_W\le W^2\Big(\frac{(1-\lambda)^{W-1}}{4\lambda}\Big)^{\vartheta_0}+\big(𝔼\|G_\Lambda(1,W)\|^{2\vartheta_0}\big)^{1/2}ℙ(\Omega^c)^{1/2}\le KW^{3}\Big(e^{-cu_*W/\log^3W}+2^{-\frac12\log^2W}\Big),
```
which is $`\le(eK_3W^2)^{-1}`$ for W ≥ W<sub>0</sub>(ρ,E). Lemma 10.2 with M = W gives $`\gamma_W(E)\ge3/(W+1)`$. This proves the theorem under (H2). ∎


## 11. The global argument

(H2) is assumed to fail, and W ≥ W<sub>0</sub>(ρ,E). **Convention.** 𝗐 denotes positive quantities depending on ρ, E, W only with 𝗐 = W<sup>o(1)</sup> as W → ∞; they may change from line to line. By 5.7 and Lemma 9.1, ℓ, N, n<sub>0</sub>, 1/σ, K<sub>1</sub>(W) are of this kind. At the end of each estimate they are absorbed by a small absolute power of W.

**11.1 Tiles.** Let L<sub>1</sub> = 2ℓ+9; W ≥ L<sub>1</sub><sup>2</sup>, W ≥ 4L<sub>1</sub>. Divide ℤ<sub>W</sub> into W′ ≥ 4 consecutive arcs $`𝒜_1,\dots,𝒜_{W'}`$ with L<sub>1</sub> or L<sub>1</sub>+1 sites. For m ≥ 1 let $`\Lambda_m=[1,M]\timesℤ_W`$, M = mL<sub>1</sub>−1. Its tiles are $`B_{ij}=([(i-1)L_1+1,iL_1]\cap[1,M])\times𝒜_j`$, 1 ≤ i ≤ m. Let $`r_i=(i-1)L_1+\ell+5`$, let a<sub>j</sub> be the (ℓ+5)-th site of 𝒜<sub>j</sub>, and let ℛ<sub>B</sub> be the translate of ℛ with root $`x_B=(r_i,a_j)`$, B = B<sub>ij</sub>. ℛ<sub>B</sub> occupies the columns 3, …, 2ℓ+7 of its tile column, and similarly for rows. So ℛ<sub>B</sub> ⊂ B, the different ℛ<sub>B</sub> have distance ≥ 2, and the first and the last column of Λ<sub>m</sub>, and all columns $`iL_1-1,iL_1,iL_1+1`$, contain no site of any ℛ<sub>B</sub>.

**11.2 Marks.** By 5.6, ℙ<sub>cell</sub> has a density $`\le K^{n_0}\sigma^{-1}`$ supported in 𝖠<sup>ℛ</sup>, where $`\prod\rho(V_y)\ge\kappa_0^{n_0}`$. Let $`p_0=\frac12(\kappa_0/K)^{n_0}\sigma`$. Then 1/p<sub>0</sub> = 𝗐, $`p_0\,dℙ_{cell}\le\frac12\prod\rho(V_y)dV`$, and $`ℙ_{gen}=(1-p_0)^{-1}(\prod\rho\,dV-p_0ℙ_{cell})`$ is a probability law with density $`\le2\prod\rho(V_y)`$. Let ω<sub>B</sub> (*marks*) be independent, $`ℙ(\omega_B=1)=p_0`$. Given ω let all the following be independent: $`V_{ℛ_B}\simℙ_{cell}`$ (and the pair (φ,c) of 5.6 belonging to it) if ω<sub>B</sub> = 1, $`V_{ℛ_B}\simℙ_{gen}`$ if ω<sub>B</sub> = 0, and V<sub>x</sub> ∼ ρ for the other sites. **Averaged over ω the potentials are i.i.d. with density ρ.**

For a set O of marked tiles, the *system O* on Λ<sub>m</sub> has −i added on the columns 1 and M (*end ports*, σ = 1), open roots x<sub>B</sub>, B ∈ O (diagonal entry ξ<sub>B</sub>−E, $`\xi_B=c_B-i\sigma`$), and V<sub>x</sub>−E elsewhere. Let f = 0 on column 1, f = 1 on column M, $`f(x_B)=r_i/(mL_1)`$, and let Q<sup>O</sup> be the quantity Q(f) of Section 2 for the system O. For O = ∅,
```math
Q^\emptyset=\sum_{j\in\text{col }1,\,k\in\text{col }M}|S_{jk}|^2=4\|G^{oo}_{[1,M]}(1,M)\|_2^2,\qquad(11.1)
```
where $`G_{[1,M]}^{oo}`$ belongs to the original model with end ports.

**Proposition 11.1.** Let ℳ(ω) be the set of all marked tiles and n = |ℳ(ω)| ≥ 1. Then $`𝔼[Q^\emptyset|\omega]\le(en)^{2\delta}\big(𝔼[Q^{ℳ(\omega)}|\omega]+nKNs_1\big)`$.

*Proof.* Let B ∈ O ⊂ ℳ(ω). Passing from the system O to O∖{B} means closing the port x<sub>B</sub> with a potential which, given all other entries, has the density 𝖿<sub>c<sub>B</sub></sub>. The exterior of ℛ<sub>B</sub> is independent of the cell B, and all ports of the system O other than x<sub>B</sub> lie outside ℛ<sub>B</sub>. By Lemma 2.1, (2.2) and Proposition 8.2 with the fixed numbers $`w_j=4\sigma_j(f_j-f(x_B))^2\le4\sigma_j`$ (for which $`T=M^O_{x_B}(f)`$),
```math
𝔼[Q^{O\setminus\{B\}}|\omega]\le𝔼[Q^O|\omega]+\delta\,𝔼[M^O_{x_B}(f)|\omega]+KNs_1 .
```
Since $`\sum_{B\in O}M^O_{x_B}(f)\le2Q^O`$, $`\frac1{|O|}\sum_{B\in O}𝔼[Q^{O\setminus\{B\}}|\omega]\le(1+\frac{2\delta}{|O|})𝔼[Q^O|\omega]+KNs_1`$. Let q<sub>k</sub> be the average of 𝔼[Q<sup>O</sup>|ω] over all O ⊂ ℳ(ω) with |O| = k. Averaging the last inequality over these O (each O′ with |O′| = k−1 occurs n−k+1 times) gives $`q_{k-1}\le(1+\frac{2\delta}k)q_k+KNs_1`$. So $`q_0\le\prod_{k\le n}(1+\frac{2\delta}k)\,(q_n+nKNs_1)`$, and the product is $`\le e^{2\delta(1+\log n)}`$. ∎

As 2δ = ¼ and n ≤ mW (for n = 0 there is nothing to do), averaging over ω,
```math
𝔼\|G^{oo}_{[1,M]}(1,M)\|_2^2\le(emW)^{1/4}\big(𝔼\,Q^{ℳ(\omega)}+mW^2s_1\big)\qquad(m\ge1).\qquad(11.2)
```

**11.3 Absorption.** From now on *all* marked roots are open. The marks are random with their law, and 𝔼 includes the average over ω. Let j be in column 1 of Λ<sub>m</sub> (with end ports) and u = Ge<sub>j</sub>. By (1.1), and since σ<sub>j</sub> = 1,
```math
\sum_{a\text{ port}}\sigma_a|u_a|^2=\mathrm{Im}\,u_j\le1 .\qquad(11.3)
```
For a tile B let 𝔞<sub>B</sub> be the number of Lemma 9.1 for ℛ = ℛ<sub>B</sub>, k = e<sub>j</sub>. It is independent of $`(\omega_B,V_{ℛ_B})`$. So $`p_0𝔼𝔞_B=𝔼[𝔞_B;\omega_B=1]\le K_1(W)\,𝔼[\sigma|u_{x_B}|^2;\omega_B=1]`$, and by (11.3)
```math
\sum_B𝔼\,𝔞_B\le K_1(W)/p_0=𝗐 .\qquad(11.4)
```

**11.4 Normal tiles.** Let $`\varepsilon_0=\frac14\,16^{-9}`$. Since $`ℙ(|V_x|>D)\le KD^{-b}`$ (b the moment exponent), there is $`D=D(W)\le(K L_1^2)^{1/b}\le\log W`$ with $`(L_1+1)^2ℙ(|V_x|>D)\le\varepsilon_0`$ and $`𝖠\cup\{|v|\le|E|+4\}\subset[-D,D]`$. A tile is *normal* if |V<sub>y</sub>| ≤ D for all its sites (open roots are disregarded; as ℙ<sub>cell</sub> lives on 𝖠<sup>ℛ</sup> this is the same event as for the closed potentials). The tiles are normal independently of each other with probability ≥ 1−ε<sub>0</sub>. Let Cr(B) be the set of sites $`x_B+(a,a')\in B`$ with $`\min(|a|,|a'|)\le1`$.

*If B = B<sub>ij′</sub> is normal and 1 < i < m, then $`|u_y|^2\le𝗐\max\{|u_{y'}|^2:y'\in x_B+(I\cup Y_1)\}`$ for y ∈ Cr(B).* Indeed let $`y=x_B+(a,a')`$, |a′| ≤ 1, a > 0 (the other cases are the same). In B we have |a| ≤ ℓ+5. For a ≤ ℓ+1, $`y\in x_B+(I\cup Y_1)`$. The values at $`x_B+(\ell+1+i',a')`$, |a′| ≤ ℓ−i′, i′ = 1, …, 4 (ℓ ≥ 5), are obtained successively from the equation (ℒu) = 0 at $`x_B+(\ell+i',a')`$, a closed site of B with |V| ≤ D; each step multiplies the maximum by at most D+|E|+3.

**11.5 Dual tiles.** For 1 ≤ i ≤ m−1 and j ∈ ℤ<sub>W′</sub> let $`𝒟_{ij}=(r_i,r_{i+1}]\times(a_j,a_{j+1}]`$ (cyclic in j). It is contained in the union of the four tiles B<sub>i′j′</sub>, i′ ∈ {i,i+1}, j′ ∈ {j,j+1}, which we call *the tiles of* 𝒟<sub>ij</sub>. 𝒟<sub>ij</sub> is *abnormal* if one of its tiles is not normal. Two dual tiles are \*-adjacent if both indices differ by at most one. For 1 ≤ i<sub>0</sub> ≤ m−1 let 𝒟<sup>(i<sub>0</sub>)</sup> be the union of {y<sub>1</sub> ≤ r<sub>1</sub>}, of all 𝒟<sub>ij</sub> with i ≤ i<sub>0</sub>, and of all \*-connected components of the set of abnormal dual tiles which contain or are \*-adjacent to a 𝒟<sub>ij</sub> with i ≤ i<sub>0</sub>.

*Let $`y\in𝒟^{(i_0)}`$, $`y'\notin𝒟^{(i_0)}`$ be neighbours with y<sub>1</sub>′ ≤ r<sub>m</sub>. Then y, y′ lie in the cross of one and the same normal tile.* Indeed y′ lies in a dual tile $`𝒟'\not\subset𝒟^{(i_0)}`$ and y in a dual tile $`𝒟\subset𝒟^{(i_0)}`$ which shares a side with 𝒟′ (y<sub>1</sub> ≤ r<sub>1</sub> is impossible, as $`𝒟_{1j}\subset𝒟^{(i_0)}`$). If 𝒟′ were abnormal it would belong to 𝒟<sup>(i<sub>0</sub>)</sup>; so the four tiles of 𝒟′ are normal. If the common side is vertical, y and y′ are in the columns r<sub>i</sub>, r<sub>i</sub>+1 for some i, and in one of the two tiles of 𝒟′ in the tile column i; if it is horizontal, they are in the rows $`a_{j'},a_{j'}+1`$ and in a tile of 𝒟′ in the tile row j′.

**11.6 Size of the clusters.** Let $`n_W=\lceil21\log_2(mW)\rceil`$ and let 𝒞 be the event that some \*-connected component of abnormal dual tiles contains two dual tiles whose first indices differ by at least n<sub>W</sub>. On 𝒞 there is a \*-path of n<sub>W</sub> distinct abnormal dual tiles. There are at most mW8<sup>n</sup> \*-paths of n dual tiles; each contains at least n/9 dual tiles with pairwise index distance ≥ 2 (cyclic in j), whose quadruples of tiles are disjoint (W′ ≥ 4 by 11.1). So $`ℙ(𝒞)\le mW8^{n_W}(4\varepsilon_0)^{n_W/9}=mW2^{-n_W}\le(mW)^{-20}`$.

**11.7 Flux.** Let $`𝒥=\sum_{y\in\text{col }M}|u_y|^2`$; 𝒥 ≤ 1 by (11.3). If 𝒟<sup>(i<sub>0</sub>)</sup> contains no site of column M, then, taking the imaginary part of $`\langle1_{\Lambda_m\setminus𝒟^{(i_0)}}u,ℒu\rangle=0`$ we get
```math
𝒥\le\sum_{y\notin𝒟^{(i_0)}}\sigma_y|u_y|^2=\mathrm{Im}\,\sum_{y\in𝒟^{(i_0)},\,y'\notin𝒟^{(i_0)},\,y\sim y'}\overline{u_{y'}}u_y\le\tfrac12\sum_{y\in𝒟^{(i_0)},\,y'\notin𝒟^{(i_0)},\,y\sim y'}(|u_y|^2+|u_{y'}|^2).
```
Let $`1\le i_0\le m-n_W-3`$. Outside 𝒞 the first indices in one \*-connected component of abnormal dual tiles differ by at most n<sub>W</sub>−1, and a component which contributes to 𝒟<sup>(i<sub>0</sub>)</sup> contains a dual tile with first index ≤ i<sub>0</sub>+1. So the dual tiles in 𝒟<sup>(i<sub>0</sub>)</sup> have first indices $`\le i_0+n_W\le m-3`$; 𝒟<sup>(i<sub>0</sub>)</sup> contains no site of column M, and y<sub>1</sub>′ ≤ r<sub>m</sub> for all pairs in the last sum. The normal tile B<sub>ij</sub> given by 11.5 for such a pair is a tile of a dual tile in 𝒟<sup>(i<sub>0</sub>)</sup> and of one which is not in 𝒟<sup>(i<sub>0</sub>)</sup> (so its first index is > i<sub>0</sub>); hence $`i_0<i\le i_0+n_W+1<m`$. Let 𝒮<sub>i<sub>0</sub></sub> be the set of all tiles with these i. By 11.4, outside 𝒞 and outside the event that $`|u_y|^2>\lambda𝔞_B`$ for some normal $`B\in𝒮_{i_0}`$ and some $`y\in x_B+(I\cup Y_1)`$, we have $`𝒥\le𝗐\lambda\sum_{B\in𝒮_{i_0}}𝔞_B`$. By Lemma 9.1(ii), applied conditionally on ω<sub>B</sub> and the exterior of ℛ<sub>B</sub>, the exceptional event has probability $`\le𝗐Wn_W\lambda^{-1/4}`$. Taking expectations, averaging over i<sub>0</sub>, and using (11.4) and that a tile is in at most n<sub>W</sub>+1 of the sets 𝒮<sub>i<sub>0</sub></sub>,
```math
𝔼𝒥\le(mW)^{-20}+𝗐Wn_W\lambda^{-1/4}+\frac{𝗐n_W\lambda}{m-n_W-3}\qquad(\lambda\ge1).
```
With λ = m<sup>4/5</sup> the right side is at most $`𝗐W\log(mW)\,m^{-1/5}`$ if m ≥ W. Take $`m=m_W:=W^{400}`$. For W ≥ W<sub>0</sub>(ρ,E), 𝔼𝒥 ≤ W<sup>−78</sup>, hence, summing over the W sites j of column 1, $`𝔼\|G^{oo}(1,M_W)\|_2^2\le W^{-77}`$, $`M_W=m_WL_1-1`$. By (10.2) (the columns 1 and M<sub>W</sub> contain i.i.d. potentials with density ρ, independent of the rest) we have, for the open system **without end ports** on Λ<sub>m<sub>W</sub></sub>,
```math
𝔼\|G^{cc}(1,M_W)\|^{\vartheta_0}\le K_4W^{\frac43-\frac{77}{12}}\le W^{-4}.\qquad(11.5)
```

**11.8 Decay between ports.** Let m ≥ 1 be arbitrary, and let j, k be ports of the open system on Λ<sub>m</sub> (with end ports), in the columns j<sub>1</sub> < k<sub>1</sub>. Put $`M'=m_WL_1=M_W+1`$. *Then*
```math
𝔼|S_{jk}|^2\le W^62^{-(k_1-j_1)/M'} .\qquad(11.6)
```
*Proof.* (The set of ports is random; the statement is conditional on the event that j, k are ports, i.e. on the marks of at most two tiles.) Let $`s_1'<\dots<s_n'`$ be the multiples of M′ in (j<sub>1</sub>,k<sub>1</sub>); $`n\ge(k_1-j_1)/M'-1`$. If n = 0 use |S<sub>jk</sub>| ≤ 1. Let n ≥ 1. The columns s<sub>i</sub>′ carry i.i.d. potentials with density ρ, independent of the rest, and between s<sub>i−1</sub>′ and s<sub>i</sub>′ we see a copy of the open system without end ports on Λ<sub>m<sub>W</sub></sub>; these copies do not contain j, k, so their law is not affected by the conditioning. By (10.1), applied successively,
```math
G(j,k)=G_{< s_1'}(j,\{s_1'-1\})\,G(s_1',s_1')\prod_{i=2}^n\Big[G_{(s_{i-1}',s_i')}(s_{i-1}'+1,s_i'-1)\,G_{>s_{i-1}'}(s_i',s_i')\Big]G_{>s_n'}(\{s_n'+1\},k).
```
Integrate ‖·‖<sup>ϑ<sub>0</sub></sup> first over the potentials on s<sub>1</sub>′, then on s<sub>2</sub>′, and so on: only one factor depends on each of them, and it contributes K<sub>3</sub>W<sup>2</sup> (subsection 10.2). The remaining factors are independent. By (11.5) the middle blocks contribute W<sup>−4</sup> each. For the first and the last factor use $`|G_{xy}|^2\le\sigma_x^{-1}|G_{yy}|`$ with x the port, and Lemma 10.1 for G<sub>yy</sub>; here y is in the column s<sub>1</sub>′−1 or s<sub>n</sub>′+1, which contains no site of any ℛ<sub>B</sub>, so V<sub>y</sub> has the density ρ and is independent of the rest. They contribute ≤ 𝗐W each. Since |S<sub>jk</sub>| ≤ 1 and $`|S_{jk}|^2=4\sigma_j\sigma_k|G_{jk}|^2`$, $`𝔼|S_{jk}|^2\le𝔼|S_{jk}|^{\vartheta_0}\le𝗐W^2(K_3W^2)^nW^{-4(n-1)}\le W^{5}2^{-(n-1)}`$. ∎

**11.9 The open quantity.** Let m ≥ W. The number of possible positions of ports is at most 3mW. Let $`d_0=20M'\log_2(mW)`$. By (11.6) the pairs with $`|j_1-k_1|\ge d_0`$ contribute at most $`(3mW)^2W^6(mW)^{-20}\le(mW)^{-10}`$ to 𝔼 Q<sup>ℳ(ω)</sup>. For the other pairs $`|f_j-f_k|\le(d_0+2)/(mL_1)`$, and $`\sum_k|S_{jk}|^2=1`$. Hence
```math
𝔼\,Q^{ℳ(\omega)}\le(mW)^{-10}+3mW\Big(\frac{2d_0}{mL_1}\Big)^2\le W^{C_5}m^{-1/2},\qquad C_5\text{ absolute}.\qquad(11.7)
```

**11.10 End of the proof.** Let $`C_6\ge4(C_5+80)`$ be an absolute integer, $`C_s=2C_6+100`$ and $`m=W^{C_6}`$. By (11.2) and (11.7), for the original model on [1,M]×ℤ<sub>W</sub>, M = mL<sub>1</sub>−1,
```math
𝔼\|G^{oo}_{[1,M]}(1,M)\|_2^2\le(emW)^{1/4}\big(W^{C_5}m^{-1/2}+mW^2s_1\big)\le W^{C_5+1}m^{-1/4}+W^{2C_6+3-C_s}\le W^{-77}.
```
By (10.2) $`b_M\le K_4W^{\frac43-\frac{77}{12}}\le W^{-4}\le(eK_3W^2)^{-1}`$, and Lemma 10.2 gives
```math
\gamma_W(E)\ge\frac3{mL_1}\ge W^{-C_6-1}\qquad(W\ge W_0(\rho,E)).
```
Together with 10.4 for 3 ≤ W < W<sub>0</sub> this proves the theorem when (H2) fails; with 10.5 the proof is complete. ∎

## 12. Order of the choice of the constants

Given ρ, E (with (H2) false), everything is chosen in the following order; each item depends only on the previous ones.

1. κ<sub>0</sub>, 𝖠 (subsection 3.1); a, 𝒜, 𝖠<sub>0</sub> (subsection 3.2).
2. V<sup>1</sup> (Lemma 4.1); $`R,𝖢,V^0,Z^0,\varphi^0`$ (Lemma 4.3); ν, h̄<sub>0</sub> (subsection 5.3, formula (5.1)); $`a_1=a(V_0^0)`$, $`b_1=𝒜^+(V_0^0)`$.
3. h<sub>1</sub>, so small that subsection 5.4 and Lemma 5.1 hold and $`\delta_1(h_1)\le\delta/120`$ in Section 8 (δ = ⅛); the constants in these requirements are of the type K<sup>♮</sup> (subsection 5.1), they do not depend on h<sub>1</sub>. Then $`h_0\le\min(h_1,\bar h_0)`$ by subsection 5.4.
4. s<sub>2</sub> (formula (7.5)), c<sub>3</sub> (Section 7) and ε<sub>2</sub> (Section 8); they may depend on h<sub>1</sub>.
5. ω<sub>1</sub>, ε by formula (5.2), depending on ν only; b, θ<sub>0</sub> (Lemma 3.2), v<sub>2</sub> (subsection 3.3); h, then w (subsection 5.6); K<sub>S</sub> (Lemma 6.2).
6. c<sub>0</sub> (the conditions “c<sub>0</sub> small” in Section 7; the constants in them do not depend on c<sub>0</sub>).
7. The absolute exponents 400, C<sub>5</sub>, C<sub>6</sub>, $`C_s=2C_6+100`$ (Section 11). They depend on nothing.
8. As functions of W: $`\ell=\lceil\frac{24}\nu\log\log W\rceil`$, N, n<sub>0</sub>, $`S_0=K_SNe^{-2\nu\ell}`$, σ = S<sub>0</sub>/c<sub>0</sub>, $`s_1=W^{-C_s}`$, $`S_2=\varepsilon_2\sigma^{1/2}`$, p<sub>0</sub>, L<sub>1</sub>, D(W). All of $`\ell,\sigma^{-1},p_0^{-1},K_1(W),D(W)`$ are W<sup>o(1)</sup>.
9. W<sub>0</sub>(ρ,E), so large that the finitely many inequalities "for W ≥ W<sub>0</sub>" hold, among them σ ≤ σ<sub>0</sub>(h<sub>1</sub>) in Lemma 5.1. Finally C = C<sub>6</sub>+1 and $`c(\rho,E)=\min\{1,\min_{3\le W<W_0}\gamma_W(E)W^{C}\}>0`$ by subsection 10.4.

The "constants" of Sections 6–8 depend on items 1–6, never on ℓ, W, the exterior, V<sub>I<sup>♭</sup></sub>, or the weights w<sub>j</sub>. Exponents of W come only from item 7.


## 13. Numerical checks

These are floating-point tests of formulas and of the size of the quantities in the key lemmas, on small examples. **They are not part of the proof**, and no step of the proof uses a computation. Scripts and outputs: folder `checks/second-proof`.

| script | what is tested | result |
|---|---|---|
| `check1_closing.py` | Section 2 on random graphs with random ports: unitarity of S; the formula $`Q'(v)=Q_\infty+4\,\mathrm{Im}\frac{\kappa'}{v-\zeta}`$; \|κ′\| ≤ η; $`M_x(f)\ge4\sigma\eta/\lvert q\rvert^2`$; $`Q_\infty+4\,\mathrm{Im}\frac{\kappa'}q\le Q(f)`$ | errors ≤ 3·10<sup>−15</sup>; $`\max\lvert\kappa'\rvert/\eta=0.994`$; no violation |
| `check2_weights.py` | Lemma 3.1 for a finite union of intervals: 𝒜 = πB, \|𝒜\| ≤ π; the formula for μ (Lemma 8.1); Lemma 3.3 for sets with gaps at all dyadic scales, 3228 choices of (ζ,w,h) | errors 10<sup>−14</sup>; $`\sup Z_\sigma\lvert\mu\rvert=1.96`$ (the proof gives 24); $`\lvert𝔼_{𝖿}F-F(z)\rvert^2/𝔼_{𝖿}\lvert F-F(z)\rvert^2\le0.30\,(\omega+(w/h)^{1/2})`$ |
| `check3_cluster.py` | the identities of Lemma 6.1 on a cell with random exterior; Lemma 6.2: supremum of ‖Ξ<sub>base</sub>‖ over 60 exteriors, divided by Ne<sup>−2νℓ</sup>, for ℓ = 4, …, 8 | relative errors ≤ 2·10<sup>−10</sup>; $`0.63,\,0.44,\,0.32,\,0.26,\,0.21`$ (bounded, as claimed) |
| `check4_ring.py` | Propositions 7.1 and 8.2 in the smallest model: cluster of three sites, one ring variable, densities on sets with gaps at all scales; supremum over *all* sources (a generalised eigenvalue problem), exterior optimised over 160 starting points | see below |
| `check5_design.py` | Lemma 4.1: words with \|tr\| > 2, measure of $`\mathrm{spec}\,S_p\cap[\frac12,2]`$, a resulting two-dimensional periodic operator; Step 3 of Lemma 4.3 (colour masses, 44535 kernel vectors); Step 4 (zero set and 𝖠<sup>5</sup>) | $`\min_\lambda\max\lvert\,\mathrm{tr}\rvert=2.010>2`$ with words of length ≤ 7; measure 0.183 for period 54; $`\mathrm{dist}(E,\mathrm{spec})=0.0139>0`$; colour mass ≤ 0.887 (proof: 247/248); a zero in 𝖠<sup>5</sup> in 200 of 200 examples |
| `check6_global.py` | (10.1), 10.3, the transfer-matrix formula in Lemma 10.2, Lemma 10.1, the flux inequality of 11.7, ‖T‖ < 1 in 10.5 | relative errors ≤ 10<sup>−11</sup>; $`s\,ℙ(\lvert G_{xy}\rvert\ge s)/\lVert\rho\rVert_\infty\le1.59`$ (proof: 8); all inequalities hold |
| `check7_observe.py` | Section 9: connectedness of the graph $`\lvert G^0_{bb'}\rvert\ge c_1`$, the lower bound along the path, (U) and (D) | connected in all cases; all inequalities hold |

*The ring lemma (`check4_ring.py`).* For each σ the table gives the supremum, over sources and exteriors, of $`r_1=𝔼[T;\lVert\Xi\rVert\ge\sigma^{1/2}]/𝔼T`$ and of $`r_2=𝔼[\lvert\mu\rvert T]/𝔼T`$, for two sizes h<sub>1</sub> of the cluster box.

| | σ = 10<sup>−2</sup> | σ = 10<sup>−4</sup> | σ = 10<sup>−6</sup> |
|---|---|---|---|
| h<sub>1</sub> = 0.20: r<sub>1</sub>, r<sub>2</sub> | 0.94, 0.180 | 0.62, 0.029 | 0.24, 0.001 |
| h<sub>1</sub> = 0.05: r<sub>1</sub>, r<sub>2</sub> | 1.00, 0.173 | 0.96, 0.053 | 0.67, 0.003 |

Both quantities tend to 0 with σ, as Propositions 7.1 and 8.2 predict; for σ which is not small compared with a power of h<sub>1</sub> the exterior can indeed make r<sub>1</sub> close to 1, which shows that the order of the constants (h<sub>1</sub> before σ) matters.

**Further tests.** A draft of this text was read by two separate AI agents acting as referees, one for Sections 1–6 and one for all sections up to 12. They re-derived the formulas by hand and reported no error; their remarks on missing justifications (null sets with open roots, constants independent of h<sub>1</sub>, a hypothesis of Lemma 3.3, the position of 𝒟<sup>(i<sub>0</sub>)</sup> in 11.7, and others) have been worked in. This does not replace refereeing. They also wrote their own tests (folders `checks/second-proof/review-a`, `checks/second-proof/review-b`), among them: Lemma 3.3 by linear programming over all admissible weights (largest ratio 0.78 against $`\omega+(w/h)^{1/2}`$); Lemma 6.2 on strips with resonant and very large exteriors; Proposition 7.1 with *two* ring variables, $`\sigma=10^{-3},10^{-5},10^{-7}`$, exterior optimised: $`𝔼[T;\|\Xi\|\ge S]/𝔼T\le1.81\,(\sigma/S)^{1/6}`$ in all cases; (7.5) with adversarial search (the arc was always at least 11 times as long as the explicit lower bound of the proof); the geometric claims of 11.4–11.7 in integer arithmetic; Proposition 8.2(B) for sets with gaps of relative density d near V<sub>0</sub><sup>0</sup>: for d > 0 sup|μ| stays between 1.4 and 3.3, but the averaged ratio $`𝔼_\varphi[|\mu|T]/𝔼_\varphi T`$ goes down with d (for σ = 2·10<sup>−4</sup>: $`0.24,0.20,0.11,0.005`$ for $`d=0.1,0.05,0.02,0`$).

**Where I tried to break the proof.**

* *Gaps of 𝖠.* If Re ζ lies in a gap, |μ| is of order one, so no pointwise bound can work. The exterior cannot keep ζ in a gap, because Ξ and all κ<sub>j</sub> are independent of φ and have a vanishing row e: moving φ<sub>e</sub> moves ζ and leaves T essentially unchanged, see (8.1).
* *Resonant exteriors.* The event ‖Ξ‖ ≫ σ has small probability, but a resonant exterior could concentrate T on it. Proposition 7.1 excludes this by comparing both sides for the same source and the same exterior; the ring sites which could spoil the lower bound (7.5), because Ξ hardly depends on them, are the inert ones, and revealing them changes Ξ by at most S<sub>0</sub> in total.
* *Order of h<sub>1</sub> and σ.* The table shows that T can be concentrated on ‖Ξ‖ ≥ σ<sup>1/2</sup> if σ is not small compared with powers of h<sub>1</sub>. In the proof σ → 0 with W while h<sub>1</sub> is fixed, and the constants which decide about h<sub>1</sub> do not depend on h<sub>1</sub> (K<sup>♮</sup>).
* *Circularity.* $`s_1=W^{-C_s}`$ is fixed last, but it enters θ and so W<sub>0</sub> only through $`\log\frac1{s_1}`$; (11.7) and C<sub>5</sub>, C<sub>6</sub> do not involve s<sub>1</sub>.
* *Correlation of the open root with its cell.* ξ = c(φ)−iσ depends on the other potentials of the cell; invertibility is covered by 1.3, and in Lemma 9.1 the root is always treated last.
* *Law of the potentials.* The marks are used only to decompose the product law; after averaging over the marks the potentials are exactly i.i.d. with density ρ (subsection 11.2), so no comparison of measures is needed.

## 14. What this does and does not settle

* It settles, subject to refereeing, the stated theorem for **all** bounded densities with some finite moment, **all** real energies and all W ≥ 3, with an absolute exponent C. No symmetry, regularity or positivity of ρ is used.
* The exponent is very large (the proof gives C = C<sub>6</sub>+1 with $`C_6\ge4(C_5+80)`$, C<sub>5</sub> ≈ 800) and no attempt was made to reduce it. The constant c(ρ,E) is not explicit: W<sub>0</sub>(ρ,E) depends on the modulus of density of {ρ ≥ κ<sub>0</sub>} at certain points through compactness arguments, and for W < W<sub>0</sub> a soft theorem is used. Nothing is claimed about uniformity in E or ρ.
* It says nothing about singular distributions (e.g. Bernoulli): bounded density is used in Lemma 10.1, in the definition of the marks, and for the cell.
* It is a statement on strips. It does not by itself give localization, or any decay of eigenfunctions, for the planar Anderson model at all energies.
* The numerical experiments of Section 13 are tests of formulas and of the size of constants; they are not used in the proof.

## 15. What is new, and what is due to others

*Due to others.*

* The best lower bound for general bounded densities that I know is J. Bourgain, arXiv:1305.0176v1 (1 May 2013), Corollary 6 (roughly $`C^{-W(\log W)^4}`$). It is not used.
* Positivity of γ<sub>W</sub>(E) for fixed W: Goldsheid–Margulis; quoted from D. Macera and S. Sodin, arXiv:2110.00097v2 (17 April 2022), Corollary 3.2, with its hypotheses (subsection 10.4).
* The strategy of comparing the model with one that has absorbing sites I learned from the manuscript *Pure-Point Spectrum for the Two-Dimensional Anderson Model at Every Positive Disorder* (OpenAI, September 23, 2026; unrefereed), which treats the uniform density on ℤ<sup>2</sup>. The following ideas come from it: the ports of a unitary scattering matrix are closed one after the other, and the cost is measured by the quadratic form Q(f) (Section 3 there; compare Lemma 2.1); rare cells in which the root has a cut-off Cauchy law around a centre that depends on the other potentials of the cell, and the embedding of the law of these cells into the product law (Section 4 and Proposition 7.1 there; compare 5.6, 11.2); estimates which are weighted with the transmission to the root and uniform in arbitrary passive exteriors (Proposition 5.1 there), and a relative bound of the type $`𝔼[|\mu|T]\le\delta\,𝔼T`$ (Proposition 6.1 there; compare Propositions 7.1 and 8.2); a local observation estimate (Section 8 there; compare Lemma 9.1). Nothing is quoted from the manuscript: everything used here is proved above. The proofs of Sections 3–9 are different, because those of the manuscript use common shifts of many potentials, that is, a density bounded below on an interval.
* Standard tools: Schur complements, Combes–Thomas estimates, fractional moments (Aizenman–Molchanov; Lemma 10.1), Rellich's theorem, Rademacher's theorem and the area formula, the Hardy–Littlewood maximal theorem, Peierls-type counting (subsection 11.6), the construction of a in Lemma 3.1 by exponentials of Cauchy integrals.

*New, to my knowledge.*

* The cell with a bound state at energy E whose potentials all lie in a prescribed set of positive measure (Lemmas 4.1 and 4.3).
* The formulation in terms of the environment Ξ of a finite cluster, with free cluster coordinates φ, and the estimate $`\|\Xi_{\mathrm{base}}\|\le KNe^{-2\nu\ell}`$ for every exterior (Lemma 6.2).
* The absorbing-ring lemma for rough densities (Lemma 3.2, Lemma 3.3, Proposition 7.1).
* The estimate of the closing error by averaging over the centre c along e-lines (Lemma 8.1, Proposition 8.2), and the choice ℓ ∼ log log W, which makes all losses in the cell W<sup>o(1)</sup>.
* The absorption argument on the tiled strip at a polynomial scale (11.3–11.8), and the theorem itself.

