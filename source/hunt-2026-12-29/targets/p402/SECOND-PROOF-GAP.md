*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build) that was given only the statement ("the improvement of the essential spectral gap over the Patterson-Sullivan gap depends only on a lower bound for the dimension of the limit set"), a suggested route (the fractal uncertainty principle and Theorem 3 of Dyatlov and Zahl), three critical examples for testing, and the open literature. It is an independent second proof of Theorem 1(b), (c), for torsion-free groups, and of Corollary 1 of `papers/p402-uniform-fractal-uncertainty-kleinian-groups.pdf`, by a different route. (Part (a) of that Theorem 1 is the bound for B<sub>t,s</sub> in Section 6 with t = s = 0, with χ in the place of G and T = 2/h; for groups with torsion see the remark after the proof of Theorem B.) The coordinating AI agent read it line by line and found no gap. Two other AI agents, who had no part in writing the text, audited it on 31 December 2026, each of them a part: Sections 0 to 4 (`AUDIT-SECOND-PROOF-GAP-1.md`; verdict: VALID) and Sections 5 to 9 (`AUDIT-SECOND-PROOF-GAP-2.md`; verdict: VALID WITH MINOR FIXES). Corrected on 31 December 2026 after the audit (`AUDIT-SECOND-PROOF-GAP-1.md`): the first sentence here says more exactly what the agent was given; a remark on groups with torsion and on operators on L²(μ) was added after the proof of Theorem B, and a sentence on orientation-reversing isometries in Section 0; Theorem C says that only property (3.6) of the measure μ is used. Corrected on 31 December 2026 after the audit (`AUDIT-SECOND-PROOF-GAP-2.md`): the parenthesis on part (a) of Theorem 1 here, the case of a large δ<sub>Γ</sub> in the summary of Section 0, one wording in Section 5.4 and one in Section 7, and the credits and the paragraph on what is new in Section 9. sha256 of the audited version: 78026faa497272248bf01372e0ba29623a81a46b6e3bda9a0272fd074fc341d5. No human has checked it. sha256 of the original file: 42bbe854cd7a18c4775aeceaad58480e562e20fae0bb4ac1c8c5a3fbc8a068e3; apart from the corrections after the audits only the lines "Verdict" and "Checks" are reworded here.*

*Display version of 31 December 2026: simple formulas are written as plain text, because GitHub renders only a limited number of formulas per page. Apart from the corrections after the audits the content is unchanged.*

# P402: an essential spectral gap for convex cocompact hyperbolic 3-manifolds that depends only on the critical exponent

**Verdict.** The claim is true, for all torsion-free non-elementary convex cocompact groups, Zariski dense or not.

---

## 0. Results

"Group" means in this text: a torsion-free, non-elementary, convex cocompact discrete subgroup $`\Gamma\subset PSL_2(ℂ)`$ with critical exponent $`\delta=\delta_\Gamma\in(0,2)`$; $`\Lambda=\Lambda_\Gamma\subset\widehat{ℂ}=S^2`$ is its limit set, M = Γ\\ℍ<sup>3</sup>. Resonances are the poles of the meromorphic continuation of $`(-\Delta_M-s(2-s))^{-1}`$. (If a torsion-free convex cocompact group of isometries of ℍ<sup>3</sup> contains orientation-reversing elements, apply the results to its orientation-preserving subgroup of index 2: Λ and δ are the same, and every resonance of M is a resonance of the orientation cover.)

**Theorem A.** For every δ<sub>0</sub> ∈ (0,1) there is ε = ε(δ<sub>0</sub>) > 0, depending only on δ<sub>0</sub>, such that for every group Γ with δ<sub>Γ</sub> ≥ δ<sub>0</sub> the manifold M has only finitely many resonances in $`\{\mathrm{Re}\,s>\delta_\Gamma-\varepsilon\}`$.

**Theorem B (fractal uncertainty principle).** For every δ<sub>0</sub> ∈ (0,1) there is $`\varepsilon_1=\varepsilon_1(\delta_0)>0`$ such that for every group with δ<sub>Γ</sub> ≥ δ<sub>0</sub> the set Λ<sub>Γ</sub> ⊂ S<sup>2</sup> satisfies the estimate of [DZ, Definition 1.1] with the exponent $`1-\delta_\Gamma+\varepsilon_1`$.

**Theorem C (decay of the correlations, on average).** Assume ∞ ∉ Λ and let μ be the Patterson–Sullivan measure of Γ on Λ ⊂ ℂ, i.e. a probability measure on Λ with (3.6) (Section 3.1; no other property of μ is used). For every δ<sub>0</sub> ∈ (0,1) there is $`\varepsilon_0=\varepsilon_0(\delta_0)>0`$ such that for every group with δ<sub>Γ</sub> ≥ δ<sub>0</sub> and all c<sub>1</sub> ∈ (0,1], C<sub>a</sub> ≥ 1 there is $`C=C(\Gamma,\delta_0,c_1,C_a)`$ with
```math
\int_\Lambda\Big|\int_\Lambda\Big|\frac{x+u-y}{x'+u-y}\Big|^{2i/h}a(x,y)\overline{a(x',y)}\,d\mu(y)\Big|^2d\mu(x')\le C\,h^{\varepsilon_0}\qquad(0< h<1,\ x\in\Lambda,\ u\inℂ,\ |u|\le1)\qquad(0.1)
```
for every Borel function a on Λ×Λ with |a| ≤ C<sub>a</sub>, $`|a(x,y)-a(x,y')|\le C_a|y-y'|`$ and a(x,y) = 0 whenever $`|x+u-y|<2c_1`$.

**Corollary D.** There is an absolute constant $`\varepsilon_{\rm D}>0`$ such that for every group with $`\delta_\Gamma\le1+\varepsilon_{\rm D}`$ the manifold M has only finitely many resonances in $`\{\mathrm{Re}\,s>1-\varepsilon_{\rm D}\}`$, i.e. a gap beyond the unitarity axis Re s = 1. Limit sets that contain round circles are included, for instance free products Γ<sub>1</sub>\*⟨g⟩ of a cocompact Fuchsian group and a suitable cyclic group (Section 6). For limit sets with a round circle Zhongkai Tao (arXiv:2403.19550v2, Appendix A) calls the existence of such a gap an open problem.

C implies B (Section 6, as in [BD, §4]), B implies A by [DZ, Theorem 3] (and by [DZ, (1.2)] if δ<sub>Γ</sub> is so large that the exponent in B is not positive), and D follows from A with δ<sub>0</sub> = ½ and [DZ, (1.2)].

**What is new in the proof.** In [BD] the gap comes from the decay of $`\int e^{i\varphi/h}g\,d\mu`$ for all C<sup>2</sup> phases φ with ∇φ ≠ 0. In ℂ this decay is false for Fuchsian groups, and near them it is not uniform in δ (Li–Naud–Pan, arXiv:1902.01103, Remark 1.2(1)); so this route is closed. Three things replace it.

1. *A dichotomy without geometry.* In the scheme of [BD] one needs cancellation in $`\sum e^{i\,\mathrm{Re}(\eta\zeta_1(b_1)\cdots\zeta_k(b_k))}`$ with complex numbers ζ<sub>j</sub>(b<sub>j</sub>), derivatives of group elements. A letter b is called *flat* (relative to its neighbours) if the direction arg ζ(b) is shared, up to τ<sup>0.97</sup>, by a proportion ≥ τ<sup>λ</sup> of all letters. If a word has many non-flat letters, the sum-product theorem in ℂ gives decay. If it has many flat letters, the sum is a superposition of few *real* multiplicative sums, and the sum-product theorem in ℝ gives decay unless one *total direction* S is orthogonal, $`|\cos S|\le\tau^{0.9}`$.
2. *The direction lemma* (Lemma 4.3): the total direction is orthogonal only with probability $`\le\tau^{\varepsilon_5}`$, $`\varepsilon_5=\varepsilon_5(\delta_0)`$, for **every** group. This is where circles enter; the proof is elementary (three points determine a circle, two circles through three common points coincide).
3. *A sum-product estimate in ℂ under a weak hypothesis* (Proposition 2.1): no mass > N<sup>−λ</sup> near lines through 0 at the single scale $`N^{-\varepsilon_\ast}`$, with ε<sub>∗</sub> independent of λ. It follows from a theorem of W. He.

---

## 1. Quoted results

**(Q1)** [DZ] S. Dyatlov, J. Zahl, *Spectral gaps, additive energy, and a fractal uncertainty principle*, GAFA 26 (2016); read in arXiv:1504.06589v3. For n = 3: $`R(\lambda)=(-\Delta-1-\lambda^2)^{-1}`$, so s = 1−iλ, Re s = 1 + Im λ. For $`\chi\in C_0^\infty(\{(y,y')\in S^2\times S^2:y\ne y'\})`$ put
```math
ℬ_\chi(h)v(y)=(2\pi h)^{-1}\int_{S^2}|y-y'|^{2i/h}\chi(y,y')v(y')\,dy'
```
(|y−y′| is the distance in ℝ<sup>3</sup>). *Definition 1.1:* Λ<sub>Γ</sub> satisfies the fractal uncertainty principle with exponent β > 0 if for each ϵ > 0 there is ρ ∈ (0,1) such that for all C<sub>1</sub>, χ one has $`\|1_{\Lambda(C_1h^\rho)}ℬ_\chi(h)1_{\Lambda(C_1h^\rho)}\|_{L^2\to L^2}\le Ch^{\beta-\epsilon}`$, 0 < h < 1, with $`C=C(C_1,\chi,\epsilon)`$; here Λ(α) is the α-neighbourhood of Λ in S<sup>2</sup>. *Theorem 3:* then, for each ϵ > 0, R(λ) has only finitely many poles in {Im λ > −β+ϵ} (and satisfies the bound (1.3) there). *(1.2):* for every convex cocompact quotient R(λ) has only finitely many poles in $`\{\mathrm{Im}\,\lambda\ge-\max(0,1-\delta)\}`$.

**(Q2)** [BD] J. Bourgain, S. Dyatlov, *Fourier dimension and spectral gaps for hyperbolic surfaces*, GAFA 27 (2017); read in arXiv:1704.02909v2, Proposition 3.2 (a consequence of Bourgain, J. Anal. Math. 112 (2010), Lemma 8.43). *For κ<sub>1</sub> > 0 there are k ∈ ℕ, ε<sub>R</sub> > 0 depending only on κ<sub>1</sub> such that: let C<sub>0</sub> > 0, μ<sub>1</sub>, …, μ<sub>k</sub> Borel measures on $`[C_0^{-1},C_0]`$ with $`\mu_j(ℝ)\le C_0`$, |η| ≥ 1, and suppose $`\mu_j\times\mu_j(\{|x-y|\le\sigma\})\le C_0\sigma^{\kappa_1}`$ for all $`\sigma\in[C_0|\eta|^{-1},C_0^{-1}|\eta|^{-\varepsilon_R}]`$ and all j. Then $`|\int e^{2\pi i\eta x_1\cdots x_k}d\mu_1\cdots d\mu_k|\le C_1|\eta|^{-\varepsilon_R}`$, $`C_1=C_1(C_0,\kappa_1)`$.* (One may assume ε<sub>R</sub> < 1: with a smaller ε<sub>R</sub> the hypothesis gets stronger and the conclusion weaker.)

**(Q3)** [He] W. He, *Discretized sum-product estimates in matrix algebras*, J. Anal. Math. 139 (2019); read in arXiv:1611.09639v2, Theorem 3, here for n = 2. 𝒩<sub>ρ</sub>(A) is the least number of closed balls of radius ρ that cover A. *Given κ > 0 and σ < 2 there is ϵ > 0 such that for t > 0 sufficiently small: let A ⊂ End(ℝ<sup>2</sup>), X ⊂ ℝ<sup>2</sup> satisfy (i) $`A\subset B(0,t^{-\epsilon})`$; (ii) $`𝒩_\rho(A)\ge t^\epsilon\rho^{-\kappa}`$ for all ρ ≥ t; (iii) for every line W ⊂ ℝ<sup>2</sup> through 0 there are a ∈ A, w ∈ W∩B(0,1) with $`d(aw,W)\ge t^\epsilon`$; (iv) $`X\subset B(0,t^{-\epsilon})`$; (v) $`𝒩_\rho(X)\ge t^\epsilon\rho^{-\kappa}`$ for all ρ ≥ t; (vi) $`𝒩_t(X)\le t^{-\sigma-\epsilon}`$. Then $`𝒩_t(X+X)+\max_{a\in A}𝒩_t(X+aX)\ge t^{-\epsilon}𝒩_t(X)`$.* (If it holds with ϵ then also with every smaller ϵ.)

**(Q4)** Balog–Szemerédi–Gowers; read in T. Tao, *Product set estimates for non-commutative groups*, Combinatorica 28 (2008), arXiv:math/0601431v3, Theorem 5.2. *If A, B are finite non-empty subsets of an abelian group with $`\#\{(a,b,a',b')\in(A\times B)^2:a+b=a'+b'\}\ge|A|^{3/2}|B|^{3/2}/K`$, there are A<sub>1</sub> ⊂ A, B<sub>1</sub> ⊂ B with $`|A_1|\ge|A|/(8\sqrt2K)`$, $`|B_1|\ge|B|/(8K)`$, $`|A_1+B_1|\le CK^8|A|^{1/2}|B|^{1/2}`$.*

**(Q5)** Ruzsa's triangle inequality $`|V||U-W|\le|U-V||V-W|`$ and the Plünnecke–Ruzsa inequality "$`|A+B|\le\alpha|A|\Rightarrow|kB-lB|\le\alpha^{k+l}|A|`$ if k+l > 1" for finite subsets of abelian groups; read in G. Petridis, Combinatorica 32 (2012), arXiv:1101.3507v3, (3) and Theorem 1.2.

**(Q6)** Patterson, Sullivan: for a convex cocompact group Γ of isometries of ℍ<sup>3</sup> there is a probability measure μ<sub>S</sub> on Λ with $`\int f\,d\mu_S=\int f(gz)|g'(z)|_S^\delta d\mu_S(z)`$ for g ∈ Γ and bounded Borel f, where $`|g'(z)|_S=|g'(z)|\frac{1+|z|^2}{1+|gz|^2}`$ is the derivative in the spherical metric; read in J. Li, F. Naud, W. Pan, Duke Math. J. 170 (2021), arXiv:1902.01103v1, §2.2. (That μ<sub>S</sub> is Ahlfors–David regular is due to Sullivan; a short proof is included in Lemma 3.1.)

All analytic inputs (Q1)–(Q5) are refereed.

---

## 2. A sum-product estimate in ℂ with a weak non-concentration hypothesis

**Proposition 2.1.** Let κ ∈ (0,1). There is $`\varepsilon_\ast=\varepsilon_\ast(\kappa)\in(0,1)`$ such that for every λ ∈ (0,1) there are k ∈ ℕ, ε ∈ (0,1) and N<sub>0</sub>, depending only on κ, λ, with the following property. Let N ≥ N<sub>0</sub> and let ν<sub>1</sub>, …, ν<sub>k</sub> be Borel measures on ℂ of mass ≤ 1 with

* (S0) $`\mathrm{supp}\,\nu_j\subset\{N^{-\varepsilon}\le|z|\le N^\varepsilon\}`$,
* (S1) $`\nu_j(B(w,r))\le N^\varepsilon r^\kappa`$ for all w ∈ ℂ, N<sup>−1</sup> ≤ r ≤ 1,
* (S2) $`\nu_j(\{z:|\mathrm{Im}(e^{-i\alpha}z)|\le N^{-\varepsilon_\ast}\})\le N^{-\lambda}`$ for all α ∈ ℝ.

Then $`\big|\int e^{i\,\mathrm{Re}(\xi z_1\cdots z_k)}d\nu_1(z_1)\cdots d\nu_k(z_k)\big|\le N^{-\varepsilon}`$ for all ξ ∈ ℂ with $`N^{1-\varepsilon}\le|\xi|\le N^{1+\varepsilon}`$.

The point is that ε<sub>∗</sub> does not depend on λ. (In the known statements for the algebra ℂ, e.g. He–de Saxcé, arXiv:2204.11453, the main part of the measure gives mass ≤ N<sup>ϵ</sup> r<sup>κ</sup> to the r-neighbourhoods of *all* affine lines, for all r ∈ [N<sup>−1</sup>,1], with ϵ = ϵ(κ).)

**Constants of this section.** σ := 2−κ/2; $`\varepsilon_H\in(0,\frac14)`$ is the constant ϵ of (Q3) for κ, σ; $`\varepsilon_\ast:=\varepsilon_H/2`$; $`\varepsilon_2:=c_2\min(\varepsilon_H,\lambda,\kappa)`$ with an absolute constant $`c_2\in(0,\frac1{100})`$ fixed at the end of the proof of Lemma 2.2; s := ⌈2/ε<sub>2</sub>⌉, k := s+2. C is an absolute constant that may change from line to line, $`K:=N^{\varepsilon_2}`$, and 𝒩 := 𝒩<sub>1/N</sub>. "N large" means N ≥ N<sub>0</sub>(κ,λ); in particular $`C(\log N)^2\le K^{1/2}`$ and 2 ≤ N<sup>2ε</sup>. (c<sub>2</sub> = 1/2200 would do.)

Let 𝒬 be the partition of ℂ into half-open squares of side 1/N. For a finite measure ρ put $`M(\rho)=\sum_{Q\in𝒬}\rho(Q)^2`$. M<sup>1/2</sup> is an ℓ<sup>2</sup>-norm, so it satisfies the triangle inequality (also for integrals of measures), and $`M(\rho)^{1/2}\le\rho(ℂ)`$.

**Lemma 2.2 (flattening).** Let ν, ρ be measures of mass ≤ 1; let ν satisfy (S0) and (S1) with ε<sub>2</sub> in the place of ε, and (S2); let supp ρ ⊂ B(0,K), $`\rho(B(w,r))\le Kr^\kappa`$ for N<sup>−1</sup> ≤ r ≤ 1, and M(ρ) ≥ N<sup>−σ</sup>. Let ρ′ be the image of ν⊗ν⊗ρ⊗ρ under $`(a,a',z,z')\mapsto az-a'z'`$. If N is large then $`M(\rho')\le K^{-1}M(\rho)`$.

*Proof.* Write M = M(ρ) and suppose $`M(\rho')>K^{-1}M`$.

*(i) Level sets.* For $`0\le i\le i_1:=\lceil12\log_2N\rceil`$ let $`𝒬_i=\{Q:2^{-i-1}<\rho(Q)\le2^{-i}\}`$, $`\rho_i=\rho|_{\bigcup𝒬_i}`$, $`\rho_\infty=\rho-\sum\rho_i`$. At most N<sup>3</sup> squares meet B(0,K), so $`\rho_\infty(ℂ)\le N^{-9}`$. For a, a′ ∈ supp ν let $`T_{a,a'}(\theta,\theta')`$ be the image of θ⊗θ′ under $`(z,z')\mapsto az-a'z'`$. Then $`\rho'=\iint T_{a,a'}(\rho,\rho)d\nu(a)d\nu(a')`$, so
```math
M(\rho')^{1/2}\le\sum_{i,i'\le i_1}\iint M(T_{a,a'}(\rho_i,\rho_{i'}))^{1/2}d\nu d\nu+2N^{-9}.
```
As $`M(\rho')^{1/2}>K^{-1/2}M^{1/2}\ge K^{-1/2}N^{-1}`$ and the number of pairs (i,i′) is ≤ C(log N)<sup>2</sup>, there is a pair (i,i′), fixed from now on, with
```math
\iint M(T_{a,a'}(\rho_i,\rho_{i'}))^{1/2}d\nu(a)d\nu(a')\ge K^{-1}M^{1/2}.\qquad(2.1)
```
Let X, X′ be the sets of centres of the squares in 𝒬<sub>i</sub>, 𝒬<sub>i′</sub>. Then
```math
2^{-i}|X|\le2,\quad2^{-2i}|X|\le4M,\quad2^{-i'}|X'|\le2,\quad2^{-2i'}|X'|\le4M.\qquad(2.2)
```

*(ii) Energies.* $`M(T_{a,a'}(\rho_i,\rho_{i'}))`$ is the $`(\rho_i\otimes\rho_{i'})^{\otimes2}`$-mass of $`\{az_1-a'z_1'\text{ and }az_2-a'z_2'\text{ lie in the same square}\}`$. Replacing points by centres of squares,
```math
M(T_{a,a'}(\rho_i,\rho_{i'}))\le2^{-2i-2i'}ℰ(a,a'),\quadℰ(a,a'):=\#\{(x_1,x_2,x_1',x_2')\in X^2\times X'^2:|a(x_1-x_2)-a'(x_1'-x_2')|\le6K/N\}.
```
Given three of the four points there are ≤ CK<sup>4</sup> choices for the fourth, so $`ℰ\le CK^4|X|^2|X'|`$ and $`ℰ\le CK^4|X||X'|^2`$. In particular $`M(T_{a,a'}(\rho_i,\rho_{i'}))\le CK^4M`$ by (2.2). Let 𝒢 be the (Borel) set of (a,a′) with $`M(T_{a,a'}(\rho_i,\rho_{i'}))\ge K^{-2}M/4`$; (2.1) gives $`(\nu\otimes\nu)(𝒢)\ge K^{-C}`$. For (a,a′) ∈ 𝒢 we have $`2^{-2i-2i'}ℰ(a,a')\ge K^{-2}M/4`$. Insert the first upper bound for ℰ and (2.2): $`2^{-i}|X|\ge K^{-C}`$ and $`2^{-2i'}|X'|\ge K^{-C}M`$; the second one gives $`2^{-i'}|X'|\ge K^{-C}`$, $`2^{-2i}|X|\ge K^{-C}M`$. Since $`|X|=(2^{-i}|X|)^2/(2^{-2i}|X|)`$, and the same for X′,
```math
K^{-C}/M\le|X|,|X'|\le K^C/M.\qquad(2.3)
```
Finally $`ℰ(a,a')\ge2^{2i+2i'}K^{-2}M/4\ge K^{-2}M|X|^2|X'|^2/64`$ (as 2<sup>i</sup> ≥ |X|/2, $`2^{i'}\ge|X'|/2`$), hence by (2.3)
```math
ℰ(a,a')\ge K^{-C}|X|^{3/2}|X'|^{3/2}\qquad((a,a')\in𝒢).\qquad(2.4)
```

*(iii) Balog–Szemerédi–Gowers.* Let (a,a′) ∈ 𝒢, $`L=(K/N)ℤ^2`$, and for w ∈ ℂ let [w] ∈ L be a nearest point (ties broken by a fixed rule), so $`|w-[w]|\le K/N`$. Put $`U=\{[ax]:x\in X\}`$, $`U'=\{[a'x']:x'\in X'\}`$. As $`|a|,|a'|\ge K^{-1}`$, the maps x ↦ [ax], x′ ↦ [a′x′] are at most CK<sup>4</sup>-to-one. If a quadruple is counted in ℰ(a,a′) then $`[ax_1]-[ax_2]-[a'x_1']+[a'x_2']`$ is one of at most C elements of L. So for some v ∈ L there are $`\ge K^{-C}ℰ(a,a')`$ quadruples $`(u_1,u_2,u_1',u_2')\in U^2\times U'^2`$ with $`(u_1-u_1')-(u_2-u_2')=v`$. With $`f(w)=\#\{(u,u')\in U\times U':u-u'=w\}`$ this number is $`\sum_wf(w+v)f(w)\le\sum_wf(w)^2`$. So the energy of U and −U′ is $`\ge K^{-C}|U|^{3/2}|U'|^{3/2}`$, and (Q4) gives U<sub>1</sub> ⊂ U, U<sub>1</sub>′ ⊂ U′ with $`|U_1|\ge K^{-C}|U|`$, $`|U_1'|\ge K^{-C}|U'|`$, $`|U_1-U_1'|\le K^C|U|^{1/2}|U'|^{1/2}`$. Let $`X_{a,a'}=\{x\in X:[ax]\in U_1\}`$, $`X'_{a,a'}=\{x'\in X':[a'x']\in U'_1\}`$. Then
```math
|X_{a,a'}|\ge K^{-C}|X|,\quad|X'_{a,a'}|\ge K^{-C}|X'|,\quad𝒩(aX_{a,a'}-a'X'_{a,a'})\le K^C/M.\qquad(2.5)
```
We choose U<sub>1</sub>, U<sub>1</sub>′ as functions of the two maps x ↦ [ax], x′ ↦ [a′x′] only; so for fixed a the sets $`X_{a,a'},X'_{a,a'}`$ are Borel functions of a′ with finitely many values.

*(iv) Removing a′.* Fix a<sub>0</sub> such that $`𝒜=\{a':(a_0,a')\in𝒢\}`$ has $`\nu(𝒜)\ge K^{-C}`$, and write $`X_{a'},X'_{a'}`$ for $`X_{a_0,a'},X'_{a_0,a'}`$. By Cauchy–Schwarz on X×X′,
```math
\int_{𝒜}\int_{𝒜}|X_{a'}\cap X_{a''}||X'_{a'}\cap X'_{a''}|\,d\nu(a')d\nu(a'')\ge\frac{\big(\int_{𝒜}|X_{a'}||X'_{a'}|d\nu(a')\big)^2}{|X||X'|}\ge K^{-C}|X||X'|.
```
So there are a<sub>1</sub> ∈ 𝒜 and 𝒜<sub>1</sub> ⊂ 𝒜 with $`\nu(𝒜_1)\ge K^{-C}`$ and $`|X_{a'}\cap X_{a_1}|\ge K^{-C}|X|`$, $`|X'_{a'}\cap X'_{a_1}|\ge K^{-C}|X'|`$ for a′ ∈ 𝒜<sub>1</sub>.

For finite V, W ⊂ ℂ with $`K^{-C}/M\le𝒩(V),𝒩(W)\le K^C/M`$ write V ∼ W if $`𝒩(V-W)\le K^C/M`$. Rounding to N<sup>−1</sup>ℤ<sup>2</sup> and (Q5) show that ∼ is transitive (with a larger C); V ∼ W is inherited by subsets with $`𝒩\ge K^{-C}/M`$. All sets below are dilates, by factors of modulus in [K<sup>−2</sup>,K<sup>2</sup>], of subsets of X or X′ with ≥ K<sup>−C</sup>/M elements, so they are in the allowed range. Let $`Y=X'_{a_1}`$ and a′ ∈ 𝒜<sub>1</sub>. By (2.5), $`a_0X_{a_1}\sim a_1Y`$ and $`a_0X_{a'}\sim a'X'_{a'}`$. Restrict the first relation to $`a_0(X_{a'}\cap X_{a_1})`$ and the second to $`a_0(X_{a'}\cap X_{a_1})`$ and a′(X′<sub>a′</sub>∩Y); transitivity gives $`a_1Y\sim a'(X'_{a'}\cap Y)`$. Also $`a_1Y\sim a_1Y`$ (through $`a_0X_{a_1}`$), hence a′Y ∼ a′Y, hence $`a'Y\sim a'(X'_{a'}\cap Y)`$. Together: a<sub>1</sub>Y ∼ a′Y. With X<sub>∗</sub> := a<sub>1</sub>Y and b = a′/a<sub>1</sub> this reads X<sub>∗</sub> ∼ bX<sub>∗</sub>; and X<sub>∗</sub> ∼ X<sub>∗</sub>. By Plünnecke–Ruzsa (with B = −A) $`𝒩(X_\ast+X_\ast)\le K^C/M`$, so $`bX_\ast\sim-bX_\ast`$, and $`X_\ast\sim bX_\ast\sim-bX_\ast`$. Therefore
```math
𝒩(X_\ast+X_\ast)+\max_{b\in A}𝒩(X_\ast+bX_\ast)\le K^{C}𝒩(X_\ast),\qquad A:=\{a'/a_1:a'\in𝒜_1\}.\qquad(2.6)
```

*(v) Contradiction with (Q3)*, applied with t = 1/N, $`A\subsetℂ\subset\mathrm{End}(ℝ^2)`$ acting by multiplication, and X = X<sub>∗</sub>. (i), (iv) hold as $`|a'/a_1|\le K^2`$, $`X_\ast\subset B(0,CK^2)`$. (ii): let n<sub>r</sub> balls of radius r ≥ 1/N in End(ℝ<sup>2</sup>) cover A. Then n<sub>r</sub> discs of radius 2r in ℂ cover A and n<sub>r</sub> discs of radius 2Kr cover 𝒜<sub>1</sub>, so $`K^{-C}\le\nu(𝒜_1)\le n_rK(2Kr)^\kappa`$ (if 2Kr ≤ 1; otherwise r<sup>−κ</sup> ≤ 2K and there is nothing to prove). (iii): for W = e<sup>iϑ</sup> ℝ and a unit vector w ∈ W one has $`d(bw,W)=|\mathrm{Im}\,b|`$. If $`|\mathrm{Im}\,b|<N^{-\varepsilon_H}`$ for all b ∈ A, then with α = arg a<sub>1</sub> every a′ ∈ 𝒜<sub>1</sub> satisfies $`|\mathrm{Im}(e^{-i\alpha}a')|\le KN^{-\varepsilon_H}\le N^{-\varepsilon_\ast}`$, so $`\nu(𝒜_1)\le N^{-\lambda}`$ by (S2); this contradicts $`\nu(𝒜_1)\ge K^{-C}`$ if Cε<sub>2</sub> < λ. (v): $`\rho(\bigcup_{x\in Y}Q_x)\ge|Y|2^{-i'-1}\ge K^{-C}`$, where Q<sub>x</sub> is the square with centre x; if n<sub>r</sub> discs of radius r ≥ 1/N cover X<sub>∗</sub> = a<sub>1</sub>Y then n<sub>r</sub> discs of radius 2Kr cover $`\bigcup_{x\in Y}Q_x`$, hence $`n_r\ge K^{-C}r^{-\kappa}`$ as in (ii). (vi): $`𝒩(X_\ast)\le K^C/M\le K^CN^\sigma`$. So all hypotheses hold if Cε<sub>2</sub> < ε<sub>H</sub> and Cε<sub>2</sub> < λ, and (Q3) contradicts (2.6) if Cε<sub>2</sub> < ε<sub>H</sub> and N is large. This fixes c<sub>2</sub>. □

*Proof of Proposition 2.1.* Let $`\varepsilon:=\min\{\varepsilon_2/(4(k+1)),\ \kappa2^{-s-5}\}`$.

*Step 1 (one measure).* Assume first $`\nu_1=\dots=\nu_k=\nu`$. Put ρ<sub>0</sub> = ν and $`\rho_{j+1}=\rho_j'`$ in the notation of Lemma 2.2. By induction, for j ≤ s and N large: $`\mathrm{supp}\,\rho_j\subset B(0,N^{(3j+1)\varepsilon})\subset B(0,K)`$, and $`\rho_j(B(w,r))\le N^{(2j+1)\varepsilon}r^\kappa\le Kr^\kappa`$ for N<sup>−1</sup> ≤ r ≤ 1 (indeed $`\rho_{j+1}(B(w,r))\le\sup_{w'}\rho_j(B(w',N^\varepsilon r))`$, because $`\{z:|az-a'z'-w|\le r\}`$ is a disc of radius r/|a|; if N<sup>ε</sup> r > 1 use that the mass is ≤ 1). Since M(ρ<sub>0</sub>) ≤ 1, Lemma 2.2 shows that there is j<sub>∗</sub> ≤ s with $`M(\rho_{j_\ast})<N^{-\sigma}`$. Let $`\theta=\rho_{j_\ast}`$, $`\hat\theta(\zeta)=\int e^{i\,\mathrm{Re}(\zeta z)}d\theta(z)`$.

*Step 2 (decay of one more convolution).* Claim: $`I(\xi):=\int\hat\theta(a\xi)d\nu(a)`$ satisfies $`|I(\xi)|\le N^{-\kappa/8}`$ for $`N^{1-\varepsilon_2}\le|\xi|\le N^{1+\varepsilon_2}`$. Let $`R=N^{1+2\varepsilon_2}`$, so |ξz| ≤ R on supp θ. Let φ be a fixed Schwartz function on ℂ whose Fourier transform equals 1 on the unit disc. The function $`f(a)=\hat\theta(a\xi)`$ satisfies $`f=f*R^2\varphi(R\,\cdot)`$, so $`|f(a)|^2\le C\int|f(v)|^2R^2|\varphi(R(a-v))|dv`$ and
```math
|I(\xi)|^2\le\int|f|^2d\nu\le C\int|f(v)|^2W(v)dv,\qquad W(v)=R^2\int|\varphi(R(a-v))|d\nu(a).
```
By (S1) and R ≥ N, $`W(v)\le CR^2\sum_{l\ge0}2^{-20l}\nu(B(v,2^l/N))\le CKR^2N^{-\kappa}`$, and $`\int_{|v|\ge2K}W\le N^{-10}`$. Hence, with $`R_1=2K|\xi|\ge N`$,
```math
|I(\xi)|^2\le CKR^2N^{-\kappa}|\xi|^{-2}\int_{|\zeta|\le R_1}|\hat\theta(\zeta)|^2d\zeta+CN^{-10}.
```
Moreover $`\int_{|\zeta|\le R_1}|\hat\theta|^2\le e\int|\hat\theta(\zeta)|^2e^{-|\zeta|^2/R_1^2}d\zeta=e\pi R_1^2\iint e^{-R_1^2|z-z'|^2/4}d\theta d\theta\le CR_1^2M(\theta)`$. So $`|I(\xi)|^2\le CK^{7}N^{2-\kappa-\sigma}+CN^{-10}=CK^7N^{-\kappa/2}+CN^{-10}\le N^{-\kappa/4}`$.

*Step 3 (positivity).* Let ν<sup>(i)</sup> be the image of ν<sup>⊗i</sup> under multiplication. For j ≥ 1, $`\hat\rho_j(\zeta)=|H_{j-1}(\zeta)|^2`$ with $`H_{j-1}(\zeta)=\int\hat\rho_{j-1}(a\zeta)d\nu(a)`$. As ν<sup>(i)</sup> has mass ≤ 1, Cauchy–Schwarz gives
```math
\int\hat\rho_j(b\xi)d\nu^{(i)}(b)\ge\Big|\int H_{j-1}(b\xi)d\nu^{(i)}(b)\Big|^2=\Big|\int\hat\rho_{j-1}(b\xi)d\nu^{(i+1)}(b)\Big|^2.
```
Iterating from $`(i,j)=(1,j_\ast)`$ to (j<sub>∗</sub>+1,0) we get $`|I(\xi)|\ge|\widehat{\nu^{(j_\ast+2)}}(\xi)|^{2^{j_\ast}}`$ (for j<sub>∗</sub> = 0 this is an identity). So $`|\widehat{\nu^{(j_\ast+2)}}(\xi)|\le N^{-\kappa2^{-s-3}}`$ for $`N^{1-\varepsilon_2}\le|\xi|\le N^{1+\varepsilon_2}`$. Finally $`\widehat{\nu^{(k)}}(\xi)=\int\widehat{\nu^{(j_\ast+2)}}(b\xi)d\nu^{(k-j_\ast-2)}(b)`$ with $`N^{-k\varepsilon}\le|b|\le N^{k\varepsilon}`$, and (k+1)ε ≤ ε<sub>2</sub>; so $`|\widehat{\nu^{(k)}}(\xi)|\le N^{-\kappa2^{-s-3}}`$ for $`N^{1-\varepsilon}\le|\xi|\le N^{1+\varepsilon}`$.

*Step 4 (different measures), as in [BD, proof of Prop. 3.2].* $`F(\nu_1,\dots,\nu_k)=\int e^{i\,\mathrm{Re}(\xi z_1\cdots z_k)}d\nu_1\cdots d\nu_k`$ is symmetric and multilinear. For t ∈ [0,1]<sup>k</sup> the measure $`\nu_t=k^{-1}\sum t_j\nu_j`$ satisfies (S0)–(S2) with the same constants, so $`|F(\nu_t,\dots,\nu_t)|\le N^{-\kappa2^{-s-3}}`$. This is a polynomial in t of degree ≤ k whose coefficient at t<sub>1</sub>⋯t<sub>k</sub> is $`k^{-k}k!F(\nu_1,\dots,\nu_k)`$. Hence $`|F(\nu_1,\dots,\nu_k)|\le C_kN^{-\kappa2^{-s-3}}\le N^{-\varepsilon}`$ for large N. □

---

## 3. The group, the Patterson–Sullivan measure and the transfer operator

**Convention.** From here on δ<sub>0</sub> ∈ (0,1) and a group Γ with $`\delta=\delta_\Gamma\ge\delta_0`$ are fixed. C denotes constants ≥ 1, and τ<sub>0</sub> > 0 a constant, which may change from line to line and which depend only on Γ (with the normalisation below), on δ<sub>0</sub>, on an upper bound n<sub>max</sub> for the length of the words that occur (later n<sub>max</sub> = n<sub>b</sub> is a function of δ<sub>0</sub> only), in Sections 4.4 and 5 also on c<sub>1</sub>, C<sub>a</sub>, and in Section 6 on χ, C<sub>1</sub>, ρ. They never depend on τ, h, x, x′, u or on the words. τ is always in (0,τ<sub>0</sub>].

### 3.1 Normalisation

Λ ≠ ℂ̂ (otherwise M is compact and δ = 2). Conjugating by a rotation of S<sup>2</sup> we may assume ∞ ∉ Λ. All g ∈ Γ∖{1} are loxodromic with fixed points in Λ, so Γ acts freely and properly discontinuously on ℂ̂∖Λ ∋ ∞; hence there is R<sub>0</sub> ≥ 1 with $`\Lambda\cup\{g(\infty):g\in\Gamma\setminus\{1\}\}\subset B(0,R_0)`$. For g ∈ Γ∖{1} put q<sub>g</sub> = g(∞), $`p_g=g^{-1}(\infty)`$; there is a unique c<sub>g</sub> ∈ ℂ<sup>∗</sup> with
```math
g(z)=q_g-\frac{c_g}{z-p_g},\qquad g'(z)=\frac{c_g}{(z-p_g)^2},\qquad g(z)-g(w)=\frac{c_g(z-w)}{(z-p_g)(w-p_g)}.\qquad(3.1)
```
One checks
```math
p_{g^{-1}}=q_g,\quad q_{g^{-1}}=p_g,\quad c_{g^{-1}}=c_g,\qquad(3.2)
```
```math
q_{gg'}=q_g-\frac{c_g}{q_{g'}-p_g},\quad p_{gg'}=p_{g'}-\frac{c_{g'}}{p_g-q_{g'}},\quad c_{gg'}=\frac{c_gc_{g'}}{(q_{g'}-p_g)^2}\qquad(g,g',gg'\ne1).\qquad(3.3)
```
On $`ℍ^3=ℂ\times(0,\infty)`$ the element g acts by
```math
g(z,t)=\Big(q_g-\frac{c_g\overline{(z-p_g)}}{|z-p_g|^2+t^2},\ \frac{|c_g|t}{|z-p_g|^2+t^2}\Big).\qquad(3.4)
```
Note $`|c_g|=|q_g-g(\xi')||\xi'-p_g|\le4R_0^2`$ for any ξ′ ∈ Λ. Fix $`o=(z_0,t_0)`$ in the convex hull hull(Λ) ⊂ ℍ<sup>3</sup>. By (3.4) and $`\cosh d((z,t),(z',t'))=1+\frac{|z-z'|^2+(t-t')^2}{2tt'}`$: the height of g(o) is in $`[C^{-1}|c_g|,C|c_g|]`$, its horizontal distance from q<sub>g</sub> is ≤ C|c<sub>g</sub>|, and
```math
C^{-1}e^{-d(o,go)}\le|c_g|\le Ce^{-d(o,go)}.\qquad(3.5)
```
Since Γ\\ hull(Λ) is compact, there is D<sub>1</sub> such that every point of hull(Λ) has distance ≤ D<sub>1</sub> from Γo.

**The measure.** With μ<sub>S</sub> from (Q6), $`\mu:=\mathrm{const}\cdot(1+|z|^2)^\delta\mu_S`$ is a probability measure on Λ with
```math
\mu(gE)=\int_E|g'|^\delta d\mu\qquad(g\in\Gamma,\ E\subset\Lambda\text{ Borel}),\qquad(3.6)
```
by the formula for |g′|<sub>S</sub> in (Q6).

**Lemma 3.1.** There is A<sub>0</sub> ≥ 1, depending only on Γ, such that with
```math
S_\tau:=\{g\in\Gamma\setminus\{1\}:A_0^{-1}\tau\le|c_g|\le A_0\tau\}
```
the following holds for 0 < τ ≤ τ<sub>0</sub>.

* (a) $`\mathrm{dist}(q_g,\Lambda),\mathrm{dist}(p_g,\Lambda)\le A_0|c_g|`$ for all g ∈ Γ∖{1}.
* (b) For every ξ ∈ Λ there is g ∈ S<sub>τ</sub> with $`|\xi-q_g|\le A_0\tau`$.
* (c) $`\mu(B(w,r))\le Cr^\delta`$ for w ∈ ℂ, r > 0, and $`\mu(B(\xi,r))\ge C^{-1}r^\delta`$ for ξ ∈ Λ, 0 < r ≤ 1.
* (d) For every A ≥ 1 there is C<sub>A</sub> (depending on Γ, A) with $`\#\{g\in\Gamma\setminus\{1\}:A^{-1}\tau\le|c_g|\le A\tau,\ |q_g-w|\le r\}\le C_A(r/\tau)^\delta`$ for w ∈ ℂ, r ≥ τ; the same holds with p<sub>g</sub> instead of q<sub>g</sub>.
* (e) Every b ∈ S<sub>τ</sub> can be written b = b′b″ with $`b',b''\in S_{\sqrt\tau}`$ and $`|q_{b''}-p_{b'}|\ge A_0^{-1}`$.

*Proof.* (a) Choose ξ′ ∈ Λ with $`|\xi'-p_g|\ge\mathrm{diam}(\Lambda)/2`$. Then g(ξ′) ∈ Λ and $`|g(\xi')-q_g|=|c_g|/|\xi'-p_g|\le C|c_g|`$. For p<sub>g</sub> use (3.2).

(b) Choose ξ′ ∈ Λ with $`|\xi-\xi'|\ge\mathrm{diam}(\Lambda)/2`$. The geodesic with end points ξ, ξ′ lies in hull(Λ) and contains, for small τ, a point (ζ,τ) with |ζ−ξ| ≤ τ. Take g ∈ Γ with $`d(go,(\zeta,\tau))\le D_1`$. Then g o has height in $`[e^{-D_1}\tau,e^{D_1}\tau]`$ and horizontal distance ≤ Cτ from ζ; so $`|c_g|\in[C^{-1}\tau,C\tau]`$ and $`|q_g-\xi|\le C\tau`$, with C independent of A<sub>0</sub>.

(c) *Upper bound.* It suffices to treat w = ξ ∈ Λ, r ≤ τ<sub>0</sub>. Take g from (b) with τ = r. If v ∈ B(ξ,r)∩Λ then $`|v-q_g|\le Cr`$, so $`|g^{-1}v-p_g|=|c_g|/|v-q_g|\ge C^{-1}`$ by (3.1), and |g′| ≤ Cr on $`g^{-1}(B(\xi,r)\cap\Lambda)`$. So $`\mu(B(\xi,r))\le(Cr)^\delta`$ by (3.6). *Lower bound.* By the upper bound there is $`r_1=r_1(\Gamma)>0`$ with $`\mu(B(w,r_1))\le\frac12`$ for all w. Take g from (b) with τ = ϵr. For $`z\in E:=\Lambda\setminus B(p_g,r_1)`$ we have $`|gz-\xi|\le|c_g|/r_1+A_0\tau\le r`$ if ϵ is small, and $`|g'(z)|\ge|c_g|/(4R_0^2)`$. Hence $`\mu(B(\xi,r))\ge\int_E|g'|^\delta d\mu\ge C^{-1}r^\delta`$.

(d) For fixed w′, all g with $`A^{-1}\tau\le|c_g|\le A\tau`$, $`|q_g-w'|\le C\tau`$ satisfy $`d(go,(w',\tau))\le C_A`$ by the remarks before (3.5); by discreteness their number is ≤ C<sub>A</sub>. By (a), each disc $`B(q_g,C_A\tau)`$ contains a disc B(ξ<sub>g</sub>,τ) with ξ<sub>g</sub> ∈ Λ, of measure ≥ C<sup>−1</sup>τ<sup>δ</sup>, and these discs overlap at most C<sub>A</sub> times. So $`\#\cdot\tau^\delta\le C_A\mu(B(w,r+C_A\tau))\le C_Ar^\delta`$. For p<sub>g</sub> use (3.2).

(e) The segment [o,bo] lies in hull(Λ); let m be its midpoint, b′ ∈ Γ with $`d(b'o,m)\le D_1`$, b″ = b′<sup>−1</sup>b. Then d(o,b′o) and $`d(o,b''o)=d(b'o,bo)`$ are $`\frac12d(o,bo)+O(D_1)`$, so by (3.5) $`|c_{b'}|,|c_{b''}|\in[C^{-1}|c_b|^{1/2},C|c_b|^{1/2}]`$ with C independent of A<sub>0</sub>; this is in $`[A_0^{-1}\sqrt\tau,A_0\sqrt\tau]`$ if A<sub>0</sub> ≥ C<sup>2</sup>. By (3.3) $`|q_{b''}-p_{b'}|^2=|c_{b'}c_{b''}|/|c_b|\ge C^{-2}`$. □

We write # for the counting measure. By (d), since δ ≥ δ<sub>0</sub>,
```math
\tau^\delta\#\{g\in S_\tau:|q_g-w|\le r\}\le Cr^{\delta_0},\quad\tau^\delta\#\{g\in S_\tau:|p_g-w|\le r\}\le Cr^{\delta_0}\quad(w\inℂ,\ \tau\le r\le1),\qquad\#S_\tau\le C\tau^{-\delta}.\qquad(3.7)
```

### 3.2 Transfer operator and words

For g ∈ S<sub>τ</sub> fix a point x<sub>g</sub> ∈ Λ with $`|x_g-q_g|\le C\tau`$ (Lemma 3.1(a)). Let $`\psi(w)=\min(1,\max(0,2-|w|))`$ and, for w ∈ Λ, $`\chi_g(w)=\psi(\frac{w-q_g}{A_0\tau})/\sum_{g'\in S_\tau}\psi(\frac{w-q_{g'}}{A_0\tau})`$. By Lemma 3.1(b),(d) the denominator is in [1,C]; so $`\sum_{g\in S_\tau}\chi_g=1`$ on Λ and $`|\chi_g(w)-\chi_g(w')|\le C\tau^{-1}|w-w'|`$. Put
```math
w_g(z)=\chi_g(gz)|g'(z)|^\delta\quad(z\in\Lambda),\qquad c_0:=\frac1{8A_0^2}.
```
If w<sub>g</sub>(z) ≠ 0 then $`|gz-q_g|\le2A_0\tau`$, so $`|z-p_g|=|c_g|/|gz-q_g|\ge4c_0`$. Together with (3.1) this gives
```math
w_g(z)\ne0\Rightarrow|z-p_g|\ge4c_0;\qquad0\le w_g\le C\tau^\delta;\qquad|w_g(z)-w_g(z')|\le C\tau^\delta|z-z'|\quad(z,z'\in\Lambda).\qquad(3.8)
```
By (3.6), for bounded Borel f on Λ: $`\int f\,d\mu=\sum_g\int\chi_gf\,d\mu=\sum_{g\in S_\tau}\int w_g(z)f(gz)d\mu(z)`$. Iterating,
```math
\int f\,d\mu=\sum_{𝐠\in S_\tau^l}\int W(𝐠;z)f(𝐠z)\,d\mu(z),\qquad W(𝐠;z)=\prod_{j=1}^lw_{g_j}(g_{j+1}\cdots g_lz),\qquad(3.9)
```
where $`𝐠=(g_1,\dots,g_l)`$ and $`𝐠z=g_1g_2\cdots g_lz`$. A word 𝐠 ∈ S<sub>τ</sub><sup>l</sup> is **admissible** if $`|x_{g_{j+1}}-p_{g_j}|\ge2c_0`$ for 1 ≤ j < l. We use the same letter for a word and for its product in Γ.

**Lemma 3.2.** Let $`𝐠=(g_1,\dots,g_l)`$ be admissible, l ≤ n<sub>max</sub>, with product g.

* (a) If |z| ≤ R<sub>0</sub>, $`|z-p_{g_l}|\ge c_0`$, z<sub>l+1</sub> = z, $`z_j=g_jz_{j+1}`$, then $`|z_j-x_{g_j}|\le C\tau`$ and $`|z_{j+1}-p_{g_j}|\ge c_0`$ for 1 ≤ j ≤ l.
* (b) $`C^{-1}\tau^l\le|c_g|\le C\tau^l`$, $`|q_g-q_{g_1}|\le C\tau`$, $`|p_g-p_{g_l}|\le C\tau`$. If (𝐠,𝐠′) is an admissible word, then $`|q_{g'}-p_g|\ge c_0`$.
* (c) At most C admissible words of length l have the same product. For w ∈ ℂ, τ<sup>l</sup> ≤ r ≤ 1: $`\tau^{l\delta}\#\{𝐠\text{ admissible of length }l:|q_g-w|\le r\}\le Cr^\delta`$, and the same with p<sub>g</sub>. There are ≤ Cτ<sup>−lδ</sup> admissible words of length l.
* (d) Put $`X_{𝐠}:=g_1\cdots g_{l-1}(x_{g_l})\in\Lambda`$. Then $`|X_{𝐠}-q_g|\le C\tau^l`$, and $`|g(v)-X_{𝐠}|\le C\tau^l`$ if |v| ≤ R<sub>0</sub>, $`|v-p_{g_l}|\ge c_0`$.
* (e) For z ∈ Λ and arbitrary 𝐠 ∈ S<sub>τ</sub><sup>l</sup>, W(𝐠; z) and $`\prod_{j<l}w_{g_j}(x_{g_{j+1}})\cdot w_{g_l}(z)`$ vanish unless 𝐠 is admissible and $`|z-p_{g_l}|\ge4c_0`$, and they differ by at most Cτ<sup>lδ+1</sup>.

*Proof.* (a) If $`|z_{j+1}-p_{g_j}|\ge c_0`$ then $`|z_j-q_{g_j}|\le C\tau`$, so $`|z_j-x_{g_j}|\le C\tau`$ and $`|z_j-p_{g_{j-1}}|\ge2c_0-C\tau\ge c_0`$. Start with j = l.

(b) By induction with (3.3): write g = g<sub>1</sub>g′, $`g'=g_2\cdots g_l`$; q<sub>g′</sub> is within Cτ of x<sub>g<sub>2</sub></sub>, so $`c_0\le|q_{g'}-p_{g_1}|\le2R_0`$ (in particular g<sub>1</sub>g′ ≠ 1, because $`q_{g'}\ne p_{g_1}`$). For p<sub>g</sub> write g = g″g<sub>l</sub>; p<sub>g″</sub> is within Cτ of $`p_{g_{l-1}}`$, so $`|p_{g''}-q_{g_l}|\ge c_0`$. The last claim is the same computation.

(c) If $`g_1\cdots g_l=g`$ then $`|q_{g_1}-q_g|\le C\tau`$, which leaves ≤ C possibilities for g<sub>1</sub> ∈ S<sub>τ</sub> (Lemma 3.1(d) with r = Cτ); then $`g_2\cdots g_l=g_1^{-1}g`$ is known, and one continues. Combine this with (b) and Lemma 3.1(d) for the scale τ<sup>l</sup>.

(d) For l = 1 clear. For l ≥ 2 let $`e=g_1\cdots g_{l-1}`$; apply (3.1) to e and the points x<sub>g<sub>l</sub></sub>, q<sub>g<sub>l</sub></sub>, g<sub>l</sub>(v), which are within Cτ of each other and at distance ≥ c<sub>0</sub>/2 from p<sub>e</sub>; and $`|c_e|\le C\tau^{l-1}`$.

(e) If one of the two quantities is ≠ 0 then (3.8) and the argument in (a) show that 𝐠 is admissible and $`|z-p_{g_l}|\ge4c_0`$. In this case (a) gives $`|z_{j+1}-x_{g_{j+1}}|\le C\tau`$ and (3.8) shows that corresponding factors differ by ≤ Cτ<sup>δ+1</sup>. □

---

## 4. Contact elements: three geometric lemmas

### 4.1 Notation

For w ∈ ℂ<sup>∗</sup> let ⟨w⟩ ∈ ℝ/πℤ be the class of arg w, and $`\|\theta\|=\mathrm{dist}(\theta,\piℤ)\in[0,\frac\pi2]`$ for θ ∈ ℝ/πℤ. Note $`\langle ww'\rangle=\langle w\rangle+\langle w'\rangle`$, ⟨w⟩ = ⟨−w⟩, 2⟨w⟩ = ⟨w<sup>2</sup>⟩. Since $`|\mathrm{Im}\,w|/|w|=\sin\|\langle w\rangle\|`$,
```math
\tfrac2\pi\|\langle w\rangle\|\le\frac{|\mathrm{Im}\,w|}{|w|}\le\|\langle w\rangle\|;\qquad\|\langle w\rangle-\langle w'\rangle\|\le\pi\frac{|w-w'|}{|w|}\ \text{ if }|w-w'|\le\tfrac12|w|.\qquad(4.1)
```
A map $`M(w)=A-\frac{B}{w-P}`$ with $`T^{-1}\le|B|\le T`$ is called *T-tame with pole P*. For such maps
```math
M'(w)=\frac B{(w-P)^2},\qquad M(z)-M(w)=\frac{B(z-w)}{(z-P)(w-P)},\qquad(4.2)
```
```math
(M(z)-M(w))^2=M'(z)M'(w)(z-w)^2,\qquad\frac{M(z_1)-M(z_2)}{(M(z_1)-M(p))(M(z_2)-M(p))}=\frac1{M'(p)}\cdot\frac{z_1-z_2}{(z_1-p)(z_2-p)}.\qquad(4.3)
```

*Geometric meaning (not used in the proofs).* M<sup>−1</sup>(ℝ∪∞) is a circle Q through P; its tangent direction at w ∈ Q is $`\theta_Q(w)=-\langle M'(w)\rangle`$. A *contact element* is a pair (point, direction). There is a circle tangent to (p,𝗀) and to (z,𝗁) iff $`𝗀+𝗁=2\langle z-p\rangle`$ (the angles between a chord and the two tangents at its end points are equal).

### 4.2 The contact lemma

**Lemma 4.1.** Let γ ∈ (0,1], D ≥ 1. There are $`c_\ast=c_\ast(\gamma)\ge1`$ (one can take c<sub>∗</sub> = 15/γ) and $`C_\ast=C_\ast(\gamma,D)\ge1`$ such that the following holds. Let (I,ℙ), (L,ℚ) be measure spaces of mass ≤ D, let $`i\mapsto(p_i,𝗀_i)`$ and $`l\mapsto(z_l,𝗁_l)`$ be measurable maps into $`B(0,D)\timesℝ/\piℤ`$, 0 < e ≤ 1, and
```math
ℙ(|p_i-w|\le r)\le Dr^\gamma,\quadℚ(|z_l-w|\le r)\le Dr^\gamma\qquad(w\inℂ,\ e\le r\le1).\qquad(4.4)
```
Let 𝒢 ⊂ I×L be measurable with (ℙ⊗ℚ)(𝒢) ≥ ρ, 0 < ρ ≤ 1, and
```math
|z_l-p_i|\ge D^{-1},\qquad\|𝗀_i+𝗁_l-2\langle z_l-p_i\rangle\|\le e\qquad((i,l)\in𝒢).\qquad(4.5)
```
Put $`\Upsilon=C_\ast\rho^{-c_\ast}`$ and assume Υe ≤ 1. Then there are a Υ-tame map M with a pole P ∈ B(0,D), β ∈ ℝ/πℤ, and measurable I′ ⊂ I, L′ ⊂ L with

* (i) $`(ℙ\otimesℚ)(𝒢\cap(I'\times L'))\ge\Upsilon^{-1}`$, and every i ∈ I′ has a partner l ∈ L′, (i,l) ∈ 𝒢;
* (ii) for i ∈ I′: $`|p_i-P|\ge\Upsilon^{-1}`$, $`|\mathrm{Im}\,M(p_i)|\le\Upsilon e`$, $`\|𝗀_i+\langle M'(p_i)\rangle-\beta\|\le\Upsilon e`$;
* (iii) for l ∈ L′: $`|z_l-P|\ge\Upsilon^{-1}`$, $`|\mathrm{Im}\,M(z_l)|\le\Upsilon e`$, $`\|𝗁_l+\langle M'(z_l)\rangle+\beta\|\le\Upsilon e`$.

In words: if many pairs of contact elements have a common tangent circle, then many of the points lie on one circle Q, and the contact elements make a constant angle β (resp. −β) with Q.

*Proof.* In this proof c, C depend on γ, D only; every quantity below that is called $`r_1,r_2,r_3,\rho_1`$ is ≥ cρ<sup>3/γ</sup>; so it exceeds e if C<sub>∗</sub>, c<sub>∗</sub> are large. Let $`𝒢_l=\{i:(i,l)\in𝒢\}`$, $`𝒢^i=\{l:(i,l)\in𝒢\}`$. By Hölder $`\intℙ(𝒢_l)^3dℚ(l)\ge\rho^3D^{-2}`$, i.e.
```math
\iint_{I^2}\Big(\int_{L(i_1,i_2)}ℙ(𝒢_l)dℚ(l)\Big)dℙ(i_1)dℙ(i_2)\ge\rho^3D^{-2},\qquad L(i_1,i_2)=\{l:i_1,i_2\in𝒢_l\}.
```
Pairs with $`|p_{i_1}-p_{i_2}|<r_1`$ contribute $`\le D^4r_1^\gamma=\frac12\rho^3D^{-2}`$ if $`r_1^\gamma=\frac12\rho^3D^{-6}`$. So there are i<sub>1</sub>, i<sub>2</sub> with $`|p_{i_1}-p_{i_2}|\ge r_1`$ and $`\int_{L(i_1,i_2)}ℙ(𝒢_l)dℚ(l)\ge\frac12\rho^3D^{-4}`$. Write $`p_1,p_2,𝗀_1,𝗀_2`$ for $`p_{i_1},p_{i_2},𝗀_{i_1},𝗀_{i_2}`$.

*The circle.* For $`l\in L(i_1,i_2)`$ subtract the two relations (4.5): $`\|2\langle\frac{z_l-p_1}{z_l-p_2}\rangle-(𝗀_1-𝗀_2)\|\le2e`$. Hence $`\|\langle\frac{z_l-p_1}{z_l-p_2}\rangle-\vartheta\|\le e`$ for one of the two ϑ ∈ ℝ/πℤ with $`2\vartheta=𝗀_1-𝗀_2`$. For one of these two choices, fixed from now on, the set L′ of the $`l\in L(i_1,i_2)`$ for which this holds satisfies $`\int_{L'}ℙ(𝒢_l)dℚ(l)\ge\rho_1:=\frac14\rho^3D^{-4}`$. Put
```math
M(w)=e^{-i\vartheta}\frac{w-p_1}{w-p_2}=e^{-i\vartheta}-\frac{e^{-i\vartheta}(p_1-p_2)}{w-p_2},\qquad P=p_2,\qquad|B|=|p_1-p_2|\in[r_1,2D].
```
(e<sup>−iϑ</sup> is defined up to sign, which is irrelevant.)

*Proof of (iii).* Let l ∈ L′. $`|z_l-P|\ge D^{-1}`$, $`|M(z_l)|\le2D^2`$ and $`\|\langle M(z_l)\rangle\|\le e`$, so $`|\mathrm{Im}\,M(z_l)|\le2D^2e`$. Further $`\langle M'(z_l)\rangle=-\vartheta+\langle p_1-p_2\rangle-2\langle z_l-p_2\rangle`$ by (4.2) and $`𝗁_l=2\langle z_l-p_2\rangle-𝗀_2+O(e)`$ by (4.5), so $`𝗁_l+\langle M'(z_l)\rangle=-\beta+O(e)`$ with $`\beta:=𝗀_2+\vartheta-\langle p_1-p_2\rangle`$.

*The set I′.* Let $`r_2^\gamma=\rho_1/(4D^2)`$ and $`I'=\{i:|p_i-P|\ge r_2,\ ℚ(𝒢^i\cap L')\ge\rho_1/(4D)\}`$. Since $`\intℚ(𝒢^i\cap L')dℙ(i)=\int_{L'}ℙ(𝒢_l)dℚ(l)\ge\rho_1`$, we get $`(ℙ\otimesℚ)(𝒢\cap(I'\times L'))\ge\rho_1-\frac14\rho_1-D^2r_2^\gamma=\frac12\rho_1`$. This is (i).

*Proof of (ii).* Let i ∈ I′ and $`r_3^\gamma=\rho_1/(16D^2)`$. As $`2Dr_3^\gamma<\rho_1/(4D)`$ there are $`l_1,l_2,l_3\in𝒢^i\cap L'`$ with $`|z_{l_a}-z_{l_b}|\ge r_3`$ for a ≠ b. Put $`𝗉=M(p_i)=s+it`$, $`𝗓_a=M(z_{l_a})=x_a+iy_a`$, |y<sub>a</sub>| ≤ Ce, $`𝗀'=𝗀_i+\langle M'(p_i)\rangle`$. By (4.3), (4.5), (iii)
```math
2\langle𝗓_a-𝗉\rangle=\langle M'(z_{l_a})\rangle+\langle M'(p_i)\rangle+2\langle z_{l_a}-p_i\rangle=𝗀'-\beta+O(e)\qquad(a=1,2,3).
```
So each ⟨𝗓<sub>a</sub>−𝗉⟩ is within O(e) of one of two values that differ by π/2; two of the three, say a = 1, 2, belong to the same value, and $`\|\langle(𝗓_1-𝗉)\overline{(𝗓_2-𝗉)}\rangle\|\le Ce`$. By (4.1), and since $`|𝗓_a|,|𝗉|\le C/r_2`$,
```math
Cr_2^{-2}e\ge|\mathrm{Im}(𝗓_1-𝗉)\overline{(𝗓_2-𝗉)}|=|t(x_1-x_2)+y_1(x_2-s)-y_2(x_1-s)|.
```
By (4.2) $`|𝗓_1-𝗓_2|\ge r_1r_3/(4D^2)`$, so $`|x_1-x_2|\ge r_1r_3/(8D^2)`$ and $`|t|\le Cr_1^{-1}r_2^{-2}r_3^{-1}e\le\Upsilon e`$. By (4.2) also $`|𝗓_1-𝗉|\ge r_1D^{-1}/(4D^2)`$; since the imaginary part of 𝗓<sub>1</sub>−𝗉 is $`\le Cr_1^{-1}r_2^{-2}r_3^{-1}e`$, (4.1) gives $`\|2\langle𝗓_1-𝗉\rangle\|\le Cr_1^{-2}r_2^{-2}r_3^{-1}e`$ and ‖𝗀′−β‖ ≤ Υe. □

### 4.3 The angle lemma

Geometrically: if many b ∈ S<sub>τ</sub> have b(∞) close to a circle Q<sub>1</sub> and b<sup>−1</sup>(∞) close to a circle Q<sub>2</sub>, and if b(Q<sub>2</sub>) crosses Q<sub>1</sub> near b(∞) under one and the same angle β, then β ≈ 0.

**Lemma 4.2.** There are $`c_3=c_3(\delta_0)\ge1`$ and C such that the following holds for 0 < τ ≤ τ<sub>0</sub>, 0 < ρ ≤ 1; put $`\Upsilon=C\rho^{-c_3}`$ and assume Υτ<sup>0.1</sup> ≤ 1. Let M<sub>1</sub>, M<sub>2</sub> be ρ<sup>−1</sup>-tame with poles $`P_1,P_2\in B(0,\rho^{-1})`$, let β ∈ ℝ/πℤ and ℬ ⊂ S<sub>τ</sub>, τ<sup>δ</sup> #ℬ ≥ ρ, such that for all b ∈ ℬ
```math
|q_b-P_1|\ge\rho,\quad|p_b-P_2|\ge\rho,\quad|\mathrm{Im}\,M_1(q_b)|\le\tau^{0.85},\quad|\mathrm{Im}\,M_2(p_b)|\le\tau^{0.85},\qquad(4.6)
```
```math
\|\langle c_b\rangle+\langle M_1'(q_b)\rangle+\langle M_2'(p_b)\rangle-\beta\|\le\tau^{0.85}.\qquad(4.7)
```
Then $`\|\beta\|\le\Upsilon\tau^{0.35}`$.

*Proof.* In the proof Υ denotes numbers of the form Cρ<sup>−c</sup>, c = c(δ<sub>0</sub>), which may be enlarged a bounded number of times. For b ∈ ℬ fix b = b′b″ as in Lemma 3.1(e). Let $`I=L=S_{\sqrt\tau}`$ with $`ℙ=ℚ=\tau^{\delta/2}\#`$, p<sub>b′</sub> and $`z_{b''}:=q_{b''}`$ as points, and $`𝒢=\{(b',b''):b\inℬ\}`$; $`(ℙ\otimesℚ)(𝒢)=\tau^\delta\#ℬ\ge\rho`$ because b ↦ (b′,b″) is injective. By (3.7) for the scale √τ, (4.4) holds with γ = δ<sub>0</sub> for √τ ≤ r ≤ 1. By (3.3)
```math
q_b=q_{b'}-\frac{c_{b'}}{q_{b''}-p_{b'}},\quad p_b=p_{b''}-\frac{c_{b''}}{p_{b'}-q_{b''}},\quad c_b=\frac{c_{b'}c_{b''}}{(q_{b''}-p_{b'})^2},\qquad(4.8)
```
so $`|q_b-q_{b'}|,|p_b-p_{b''}|\le C\sqrt\tau`$. Define the directions
```math
𝗀_{b'}=\langle c_{b'}\rangle+\langle M_1'(q_{b'})\rangle,\qquad𝗁_{b''}=\langle c_{b''}\rangle+\langle M_2'(p_{b''})\rangle-\beta
```
(and 0 if $`|q_{b'}-P_1|<\rho/2`$, resp. $`|p_{b''}-P_2|<\rho/2`$, which does not happen for pairs in 𝒢). By (4.2), (4.1), ⟨M<sub>1</sub>′⟩ changes by ≤ Υ√τ between q<sub>b</sub> and q<sub>b′</sub>, and similarly for M<sub>2</sub>′. So (4.7), (4.8) give (4.5) for 𝒢 with e = Υ√τ. Lemma 4.1 yields $`M,P,\beta_0,I',L'`$ with
```math
|\mathrm{Im}\,M(p_{b'})|,\ |\mathrm{Im}\,M(q_{b''})|\le\Upsilon\sqrt\tau,\quad\|𝗀_{b'}+\langle M'(p_{b'})\rangle-\beta_0\|\le\Upsilon\sqrt\tau,\quad\|𝗁_{b''}+\langle M'(q_{b''})\rangle+\beta_0\|\le\Upsilon\sqrt\tau\qquad(4.9)
```
for b′ ∈ I′, b″ ∈ L′, and with $`(ℙ\otimesℚ)(𝒢\cap(I'\times L'))\ge\Upsilon^{-1}`$.

*Claim 1: $`\|\beta_0\|\le\Upsilon\tau^{0.35}`$.* Choose b′ ∈ I′ with $`ℚ\{b''\in L':(b',b'')\in𝒢\}\ge\Upsilon^{-1}`$ and in this set b″<sub>1</sub>, b″<sub>2</sub> with $`|q_{b''_1}-q_{b''_2}|\ge\Upsilon^{-1}`$ (possible by (4.4)). Let $`b_a=b'b''_a\inℬ`$, $`q_a=q_{b_a}=b'(q_{b''_a})`$. By (3.1)
```math
q_1-q_2=c_{b'}\frac{q_{b''_1}-q_{b''_2}}{(q_{b''_1}-p_{b'})(q_{b''_2}-p_{b'})},\qquad|q_1-q_2|\ge\Upsilon^{-1}\sqrt\tau.\qquad(4.10)
```
By (4.2) $`M_1(q_1)-M_1(q_2)=M_1'(q_{b'})(q_1-q_2)(1+O(\Upsilon\sqrt\tau))`$. The left side has imaginary part ≤ 2τ<sup>0.85</sup> by (4.6) and modulus ≥ Υ<sup>−1</sup>√τ. So by (4.1) $`\|\langle M_1'(q_{b'})\rangle+\langle q_1-q_2\rangle\|\le\Upsilon\tau^{0.35}`$, i.e. by (4.10) and the second identity in (4.3)
```math
\Big\|\langle M_1'(q_{b'})\rangle+\langle c_{b'}\rangle+\langle M'(p_{b'})\rangle+\Big\langle\frac{𝗓_1-𝗓_2}{(𝗓_1-𝗉)(𝗓_2-𝗉)}\Big\rangle\Big\|\le\Upsilon\tau^{0.35},\qquad𝗓_a=M(q_{b''_a}),\ 𝗉=M(p_{b'}).
```
The numbers 𝗓<sub>1</sub>, 𝗓<sub>2</sub>, 𝗉 have imaginary parts ≤ Υ√τ and mutual distances ≥ Υ<sup>−1</sup>, so the last bracket is O(Υ√τ). Hence $`\|𝗀_{b'}+\langle M'(p_{b'})\rangle\|\le\Upsilon\tau^{0.35}`$, and Claim 1 follows from (4.9).

*Claim 2: $`\|\beta-\beta_0\|\le\Upsilon\tau^{0.35}`$.* Choose b″ ∈ L′ with $`ℙ\{b'\in I':(b',b'')\in𝒢\}\ge\Upsilon^{-1}`$ and b′<sub>1</sub>, b′<sub>2</sub> in this set with $`|p_{b'_1}-p_{b'_2}|\ge\Upsilon^{-1}`$. With $`p_a=p_{b'_ab''}=b''^{-1}(p_{b'_a})`$ and (3.2), $`p_1-p_2=c_{b''}\frac{p_{b'_1}-p_{b'_2}}{(p_{b'_1}-q_{b''})(p_{b'_2}-q_{b''})}`$. The same computation with M<sub>2</sub> instead of M<sub>1</sub> gives $`\|\langle M_2'(p_{b''})\rangle+\langle c_{b''}\rangle+\langle M'(q_{b''})\rangle\|\le\Upsilon\tau^{0.35}`$, that is $`\|𝗁_{b''}+\beta+\langle M'(q_{b''})\rangle\|\le\Upsilon\tau^{0.35}`$. Compare with (4.9). □

*Remark.* The proof uses that q<sub>b</sub>, p<sub>b</sub> are known with a precision τ<sup>0.85</sup> much better than √τ: the points q<sub>1</sub>, q<sub>2</sub> in Claim 1 have distance about √τ. (With an iteration over the scales $`\tau^{1/2},\tau^{1/4},\dots`$ any precision τ<sup>θ</sup>, θ > 0, would do; we do not need this.)

### 4.4 The direction lemma

Fix n ∈ ℕ, n ≤ n<sub>max</sub>, and c<sub>1</sub> ∈ (0,1]. For X, u ∈ ℂ with |X| ≤ R<sub>0</sub>+1, |u| ≤ 1 let 𝒟 = 𝒟(X,u) be the set of all $`(x',𝐠,z,\tilde z)\in\Lambda\times S_\tau^n\times\Lambda\times\Lambda`$ such that 𝐠 is admissible, $`|z-p_{g_n}|,|\tilde z-p_{g_n}|\ge c_0`$, z ≠ z̃ and, with y = 𝐠z, ỹ = 𝐠z̃, X′ = x′+u,
```math
X\ne X',\quad|y-X|\ge c_1,\quad|y-X'|\ge c_1,\quad\Big\|\Big\langle\frac{(X-X')(y-\tilde y)}{(y-X)(y-X')}\Big\rangle-\frac\pi2\Big\|\le\tau^{0.87}.\qquad(4.11)
```
(The last condition says that y−ỹ is orthogonal, up to τ<sup>0.87</sup>, to the circle through X, X′, y.)

**Lemma 4.3.** There is $`\varepsilon_5=\varepsilon_5(\delta_0,n)>0`$, depending only on δ<sub>0</sub> and n, such that for 0 < τ ≤ τ<sub>0</sub> and all X, u as above
```math
\big(\mu\otimes(\tau^\delta\#)^{\otimes n}\otimes\mu\otimes\mu\big)(𝒟)\le\tau^{\varepsilon_5}.
```

*Proof.* Suppose the measure is $`>\rho:=\tau^{\varepsilon_5}`$. In this proof Υ denotes quantities of the form Cρ<sup>−c</sup> with c depending only on δ<sub>0</sub>, n; it may change from line to line, a number of times bounded in terms of n. If $`\varepsilon_5=\varepsilon_5(\delta_0,n)`$ is small enough and τ ≤ τ<sub>0</sub>, then all these Υ are ≤ τ<sup>−0.01</sup>; we fix such an ε<sub>5</sub> and derive a contradiction.

For 1 ≤ j ≤ n let 𝒴<sub>j</sub> be the set of all $`Y_j=(g_j,\dots,g_n,z,\tilde z)`$ with $`(g_j,\dots,g_n)`$ admissible, $`|z-p_{g_n}|,|\tilde z-p_{g_n}|\ge c_0`$, z ≠ z̃; let $`ℚ_j=(\tau^\delta\#)^{\otimes(n-j+1)}\otimes\mu\otimes\mu`$ on 𝒴<sub>j</sub> (mass ≤ C). Put z<sub>n+1</sub> = z, $`z_i=g_iz_{i+1}`$ (i ≤ n), z̃<sub>i</sub> analogously, and
```math
\Theta_j(Y_j)=\langle z_j-\tilde z_j\rangle\inℝ/\piℤ.
```
By Lemma 3.2(a), z<sub>i</sub>, z̃<sub>i</sub> are within Cτ of x<sub>g<sub>i</sub></sub> for i ≤ n; so by (3.7) the law of z<sub>j</sub> under ℚ<sub>j</sub> gives mass $`\le Cr^{\delta_0}`$ to discs of radius r ∈ [τ,1]. By (3.1)
```math
\Theta_j=\langle c_{g_j}\rangle+\Theta_{j+1}-\langle(z_{j+1}-p_{g_j})(\tilde z_{j+1}-p_{g_j})\rangle=\langle c_{g_j}\rangle+\Theta_{j+1}-2\langle z_{j+1}-p_{g_j}\rangle+O(\tau)\qquad(j< n).\qquad(4.12)
```

*Property (𝐏<sub>j</sub>) for 1 ≤ j ≤ n:* there are a Υ-tame M<sub>j</sub> with pole P<sub>j</sub> ∈ B(0,C), β<sub>j</sub> ∈ ℝ/πℤ with $`\|\beta_j-\frac\pi2\|\le\Upsilon\tau^{0.35}`$, and a set $`𝒴_j^\ast\subset𝒴_j`$ with $`ℚ_j(𝒴_j^\ast)\ge\Upsilon^{-1}`$ such that for all $`Y_j\in𝒴_j^\ast`$
```math
|z_j-P_j|\ge\Upsilon^{-1},\quad|\mathrm{Im}\,M_j(z_j)|\le\Upsilon\tau^{0.87},\quad\|\Theta_j+\langle M_j'(z_j)\rangle-\beta_j\|\le\Upsilon\tau^{0.87}.
```
(In words: many z<sub>j</sub> lie close to one circle $`M_j^{-1}(ℝ\cup\infty)`$, and $`z_j-\tilde z_j`$ is orthogonal to it up to Υτ<sup>0.35</sup>.)

*Step 0: (𝐏<sub>1</sub>).* For Y ∈ 𝒴<sub>1</sub> let $`𝒟^Y=\{x':(x',Y)\in𝒟\}`$. By Cauchy–Schwarz $`\iintℚ_1\{Y:x'_1,x'_2\in𝒟^Y\}d\mu(x'_1)d\mu(x_2')\ge\rho^2/C`$. Pairs for which two of the points X, $`X_1'=x_1'+u`$, $`X_2'=x_2'+u`$ are closer than Υ<sup>−1</sup> contribute less than half of this (Lemma 3.1(c)). So there are such points, with mutual distances ≥ Υ<sup>−1</sup>, for which $`𝒴_1^\ast:=\{Y:x_1',x_2'\in𝒟^Y\}`$ has $`ℚ_1(𝒴_1^\ast)\ge\Upsilon^{-1}`$. Let Y ∈ 𝒴<sub>1</sub><sup>∗</sup>, y = z<sub>1</sub>. Subtracting the two conditions (4.11) we get $`\|\langle M_1(y)\rangle\|\le2\tau^{0.87}`$ for
```math
M_1(w)=\frac{(X-X_1')(w-X_2')}{(w-X_1')(X-X_2')},\qquad\text{pole }P_1=X_1',\quad|y-P_1|\ge c_1.
```
M<sub>1</sub> is Υ-tame and |M<sub>1</sub>(y)| ≤ Υ, so $`|\mathrm{Im}\,M_1(y)|\le\Upsilon\tau^{0.87}`$. A direct computation gives
```math
M_1(y)-1=\frac{(y-X)(X_2'-X_1')}{(y-X_1')(X-X_2')},\qquad\frac{M_1'(y)}{M_1(y)-1}=\frac{X-X_1'}{(y-X)(y-X_1')}.\qquad(4.13)
```
Since $`|M_1(y)-1|\ge\Upsilon^{-1}`$ we have $`\|\langle M_1(y)-1\rangle\|\le\Upsilon\tau^{0.87}`$, so (4.11) for X<sub>1</sub>′ reads $`\|\langle M_1'(y)\rangle+\Theta_1-\frac\pi2\|\le\Upsilon\tau^{0.87}`$. This is (𝐏<sub>1</sub>) with $`\beta_1=\frac\pi2`$.

*Step j → j+1 for j < n.* Assume (𝐏<sub>j</sub>). Write Y<sub>j</sub> = (g,Y′) with g = g<sub>j</sub>, Y′ ∈ 𝒴<sub>j+1</sub>. As $`|z_j-q_g|\le C\tau`$, on 𝒴<sub>j</sub><sup>∗</sup> we may replace ⟨M<sub>j</sub>′(z<sub>j</sub>)⟩ by ⟨M<sub>j</sub>′(q<sub>g</sub>)⟩ with an error Υτ. By (4.12), for $`(g,Y')\in𝒴_j^\ast`$
```math
\big\|\underbrace{[\langle c_g\rangle+\langle M_j'(q_g)\rangle]}_{=:\,𝗀_g}+\underbrace{[\Theta_{j+1}(Y')-\beta_j]}_{=:\,𝗁_{Y'}}-2\langle z_{j+1}-p_g\rangle\big\|\le\Upsilon\tau^{0.87},\qquad|z_{j+1}-p_g|\ge c_0.
```
(For the letters g with $`|q_g-P_j|<\Upsilon^{-1}/2`$, which do not occur in 𝒴<sub>j</sub><sup>∗</sup>, define 𝗀<sub>g</sub> arbitrarily.) Apply Lemma 4.1 with I = S<sub>τ</sub>, ℙ = τ<sup>δ</sup> # and the contact elements (p<sub>g</sub>,𝗀<sub>g</sub>); L = 𝒴<sub>j+1</sub>, ℚ = ℚ<sub>j+1</sub> and the contact elements $`(z_{j+1},𝗁_{Y'})`$; γ = δ<sub>0</sub>, 𝒢 = 𝒴<sub>j</sub><sup>∗</sup>, Υ<sup>−1</sup> in the place of ρ, and $`e=\Upsilon\tau^{0.87}\ge\tau`$. We get M<sub>j+1</sub> := M, P<sub>j+1</sub> := P, β, I′ ⊂ S<sub>τ</sub>, L′ ⊂ 𝒴<sub>j+1</sub>.

The set ℬ = I′ satisfies the hypotheses of Lemma 4.2 with $`M_j,M_{j+1}`$ in the place of M<sub>1</sub>, M<sub>2</sub>, with the angle β and with Υ<sup>−1</sup> in the place of ρ: $`\tau^\delta\#I'\ge\Upsilon^{-1}`$ by Lemma 4.1(i); $`|q_g-P_j|\ge\Upsilon^{-1}`$ and $`|\mathrm{Im}\,M_j(q_g)|\le\Upsilon\tau^{0.87}`$, because g has a partner Y′ with $`(g,Y')\in𝒴_j^\ast`$ and $`|z_j-q_g|\le C\tau`$; the statements on p<sub>g</sub> and (4.7) are Lemma 4.1(ii); and $`\Upsilon\tau^{0.87}\le\tau^{0.85}`$. So $`\|\beta\|\le\Upsilon\tau^{0.35}`$.

By Lemma 4.1(iii), for Y′ ∈ L′: $`|z_{j+1}-P_{j+1}|\ge\Upsilon^{-1}`$, $`|\mathrm{Im}\,M_{j+1}(z_{j+1})|\le\Upsilon\tau^{0.87}`$, $`\|\Theta_{j+1}-\beta_j+\langle M_{j+1}'(z_{j+1})\rangle+\beta\|\le\Upsilon\tau^{0.87}`$; and $`ℚ_{j+1}(L')\ge\Upsilon^{-1}`$. This is (𝐏<sub>j+1</sub>) with $`𝒴_{j+1}^\ast=L'`$ and $`\beta_{j+1}=\beta_j-\beta`$.

*Last step.* Assume (𝐏<sub>n</sub>); $`Y_n=(g,z,\tilde z)`$, z<sub>n</sub> = gz, and by (3.1) $`\Theta_n=\langle c_g\rangle+\langle\frac{z-\tilde z}{(z-p_g)(\tilde z-p_g)}\rangle`$. By Cauchy–Schwarz in z̃ (as in Step 0) there are $`z,\tilde z_1,\tilde z_2\in\Lambda`$ with mutual distances ≥ Υ<sup>−1</sup> such that $`ℬ=\{g\in S_\tau:(g,z,\tilde z_1),(g,z,\tilde z_2)\in𝒴_n^\ast\}`$ has $`\tau^\delta\#ℬ\ge\Upsilon^{-1}`$. For g ∈ ℬ subtract the two conditions on Θ<sub>n</sub> (the point z<sub>n</sub> = gz is the same): with
```math
M_{n+1}(w)=\frac{(z-\tilde z_1)(w-\tilde z_2)}{(w-\tilde z_1)(z-\tilde z_2)}
```
we get $`\|\langle M_{n+1}(p_g)\rangle\|\le\Upsilon\tau^{0.87}`$, hence $`|\mathrm{Im}\,M_{n+1}(p_g)|\le\Upsilon\tau^{0.87}`$, and by (4.13) (with $`z,\tilde z_1,\tilde z_2,p_g`$ for $`X,X_1',X_2',y`$) $`\langle\frac{z-\tilde z_1}{(p_g-z)(p_g-\tilde z_1)}\rangle=\langle M_{n+1}'(p_g)\rangle+O(\Upsilon\tau^{0.87})`$. So the condition on Θ<sub>n</sub> becomes
```math
\|\langle c_g\rangle+\langle M_n'(q_g)\rangle+\langle M_{n+1}'(p_g)\rangle-\beta_n\|\le\Upsilon\tau^{0.87}\le\tau^{0.85}\qquad(g\inℬ),
```
and Lemma 4.2 (with $`M_n,M_{n+1}`$) gives $`\|\beta_n\|\le\Upsilon\tau^{0.35}`$. But $`\|\beta_n-\frac\pi2\|\le\Upsilon\tau^{0.35}`$. For small τ this is a contradiction. □

---

## 5. Proof of Theorem C

### 5.1 Parameters

Let δ<sub>0</sub> ∈ (0,1), $`\kappa_1=\delta_0/4`$, κ = δ<sub>0</sub>/8. The following numbers are chosen one after the other; **each depends only on the previous ones, hence only on δ<sub>0</sub>**.

* (P1) k<sub>R</sub> ∈ ℕ, ε<sub>R</sub> ∈ (0,1): the constants of (Q2) for κ<sub>1</sub>.
* (P2) $`\lambda=\varepsilon_R/(100k_R)`$.
* (P3) ε<sub>∗</sub> = ε<sub>∗</sub>(κ) from Proposition 2.1; $`n_2=\lceil1/\varepsilon_\ast\rceil`$, $`n_1=n_2+1`$, $`n_0=3n_1-1`$ (so n<sub>0</sub> ≥ 5, $`n_0\ge n_2+2`$).
* (P4) $`\lambda'=\lambda/(2n_2+2)`$; k<sub>C</sub>, ε<sub>C</sub>: the constants k, ε of Proposition 2.1 for (κ,λ′).
* (P5) $`m=k_R+n_0k_C+n_1`$, $`M_0=n_0+3m`$, $`n_a=M_0+n_0`$, $`n_b=n_a+n_2`$; n<sub>max</sub> = n<sub>b</sub>.
* (P6) $`\varepsilon_5=\varepsilon_5(\delta_0,n_b)`$ from Lemma 4.3.
* (P7) $`\varepsilon_6=\min(\varepsilon_C/4,1/500)`$, $`\varepsilon_7=\min(\varepsilon_C,0.03\,\varepsilon_R)`$.

Given h let $`\tau=h^{1/(n_b+0.95)}`$, i.e. $`h=\tau^{n_b+0.95}`$, and
```math
N:=h^{-1}\tau^{n_a}=\tau^{-(n_2+0.95)}.
```
The left side of (0.1) is ≤ C<sub>a</sub><sup>4</sup>, so it suffices to prove (0.1) for τ ≤ τ<sub>0</sub>.

### 5.2 Reduction to sums over words

Fix x, u, a; put X = x+u, and X′ = x′+u for x′ ∈ Λ. Let
```math
\varphi(y)=2\log|y-X|-2\log|y-X'|,\qquad\varphi'(y):=\frac2{y-X}-\frac2{y-X'}=\frac{2(X-X')}{(y-X)(y-X')},
```
so $`\varphi(y)-\varphi(\tilde y)=\mathrm{Re}[\varphi'(y)(y-\tilde y)]+O(|y-\tilde y|^2)`$ if the segment [y,ỹ] has distance ≥ c<sub>1</sub>/2 from X and X′. The inner integral in (0.1) is $`𝒦(x')=\int F\,d\mu`$, $`F(y)=e^{i\varphi(y)/h}a(x,y)\overline{a(x',y)}`$.

*Flat and non-flat triples.* For an admissible $`(c,b,d)\in S_\tau^3`$ let
```math
\zeta_{c,d}(b)=(cb)'(x_d)=\frac{c_{cb}}{(x_d-p_{cb})^2},\qquad|\zeta_{c,d}(b)|\in[C^{-1}\tau^2,C\tau^2]\ \text{ (Lemma 3.2)}.
```
Let 𝒥 be a partition of ℝ/2πℤ into $`\lceil2\pi\tau^{-0.97}\rceil`$ half-open arcs of equal length (≤ τ<sup>0.97</sup>). An arc J ∈ 𝒥 is *popular for (c,d)* if $`\#\{b\in S_\tau:(c,b,d)\text{ admissible},\arg\zeta_{c,d}(b)\in J\}\ge\tau^{\lambda-\delta}`$. Since $`\#S_\tau\le C\tau^{-\delta}`$,
```math
\text{for each }(c,d)\text{ there are at most }C\tau^{-\lambda}\text{ popular arcs}.\qquad(5.1)
```
The triple (c,b,d) is **flat** if $`\arg\zeta_{c,d}(b)`$ lies in an arc that is popular for (c,d), otherwise **non-flat**.

*Types.* The j-th block (1 ≤ j ≤ m) of an admissible word of length ≥ M<sub>0</sub> is $`(c_j,b_j,d_j)=(g_{n_0+3j-2},g_{n_0+3j-1},g_{n_0+3j})`$. The type ω ∈ {𝖥,𝖭}<sup>m</sup> of the word records which blocks are flat (𝖥) or non-flat (𝖭); it depends on the first M<sub>0</sub> letters only. For each type we choose a length $`n(\omega)\in\{n_a,n_b\}`$ below. By (3.9) with l = M<sub>0</sub>, and by (3.9) with l = n(ω)−M<sub>0</sub> applied to the function $`z\mapsto\sum_{𝐠\text{ of type }\omega}W(𝐠;z)F(𝐠z)`$ (note $`W(𝐠;𝐠'z)W(𝐠';z)=W(𝐠𝐠';z)`$, and W = 0 for non-admissible words),
```math
𝒦=\sum_\omega𝒦_\omega,\qquad𝒦_\omega(x')=\sum_{𝐠\in S_\tau^{n(\omega)},\text{ type }\omega}\int W(𝐠;z)F(𝐠z)d\mu(z).
```
Let n = n(ω), $`W_0(𝐠)=\prod_{j<n}w_{g_j}(x_{g_{j+1}})`$. By Lemma 3.2(c),(e) and $`|𝐠z-x_{g_1}|\le C\tau`$ we may replace W(𝐠; z)F(𝐠z) by $`W_0(𝐠)w_{g_n}(z)e^{i\varphi(𝐠z)/h}a(x,x_{g_1})\overline{a(x',x_{g_1})}`$ with a total error ≤ Cτ. The weights τ<sup>δ</sup> W<sub>0</sub>(𝐠) have total mass ≤ C; the Cauchy–Schwarz inequality gives
```math
|𝒦_\omega(x')|^2\le C\iint|E_\omega(x';z,\tilde z)|d\mu(z)d\mu(\tilde z)+C\tau^2,\qquad(5.2)
```
```math
E_\omega(x';z,\tilde z)=\sum_{𝐠\in S_\tau^n,\text{ type }\omega}w(𝐠)\,e^{i\Delta(𝐠)},\quad\Delta(𝐠)=\frac{\varphi(𝐠z)-\varphi(𝐠\tilde z)}h,\quad w(𝐠)=\tau^{-\delta}W_0(𝐠)|a(x,x_{g_1})a(x',x_{g_1})|^2w_{g_n}(z)w_{g_n}(\tilde z).\qquad(5.3)
```
Here $`0\le w(𝐠)\le C\tau^{n\delta}`$, so $`\sum_{𝐠}w(𝐠)\le C`$. If w(𝐠) ≠ 0 then 𝐠 is admissible, $`|z-p_{g_n}|,|\tilde z-p_{g_n}|\ge4c_0`$, and y := 𝐠z, ỹ := 𝐠z̃ satisfy
```math
|y-X|,|y-X'|\ge c_1,\quad C^{-1}\tau^n|z-\tilde z|\le|y-\tilde y|\le C\tau^n|z-\tilde z|,\quad C^{-1}|x-x'|\le|\varphi'(y)|\le C|x-x'|,\qquad(5.4)
```
```math
\Delta(𝐠)=h^{-1}\,\mathrm{Re}[\varphi'(y)(y-\tilde y)]+O(h^{-1}\tau^{2n}),\qquad\varphi'(y)=\varphi'(v)(1+O(|y-v|))\text{ if }|y-v|\le c_1/2.\qquad(5.5)
```
By Lemma 3.1(c) the sets $`\{|x-x'|<\tau^{\varepsilon_6}\}`$ and $`\{|z-\tilde z|<\tau^{\varepsilon_6}\}`$ contribute at most $`C\tau^{\varepsilon_6\delta_0}`$ to $`\int|𝒦_\omega|^2d\mu(x')`$. So Theorem C follows, with $`\varepsilon_0=\min(\varepsilon_8,\varepsilon_6\delta_0,1)/(n_b+1)`$, from the following claim (there are 2<sup>m</sup> types).

> **Claim.** There is $`\varepsilon_8=\varepsilon_8(\delta_0)>0`$ such that for every type ω
> ```math
> \iiint_{|x-x'|\ge\tau^{\varepsilon_6},\,|z-\tilde z|\ge\tau^{\varepsilon_6}}|E_\omega(x';z,\tilde z)|\,d\mu(x')d\mu(z)d\mu(\tilde z)\le C\tau^{\varepsilon_8}.\qquad(5.6)
> ```

*Case (a):* ω has fewer than k<sub>R</sub> flat blocks; we take n(ω) = n<sub>a</sub>. *Case (b):* ω has at least k<sub>R</sub> flat blocks; we take n(ω) = n<sub>b</sub>.

### 5.3 The derivatives are not concentrated near points

This is the analogue of [BD, Lemma 2.16].

**Lemma 5.1.** Let $`l_1,l_2,l_3\ge1`$, $`l_1+l_2+l_3\le n_{\max}`$, and let 𝐚 be an admissible word of length l<sub>1</sub>. For words 𝐛, 𝐝 of lengths l<sub>2</sub>, l<sub>3</sub> such that (𝐚,𝐛,𝐝) is admissible put $`\hat\zeta_{𝐚,𝐝}(𝐛)=\tau^{-(l_1+l_2)}({𝐚𝐛})'(X_{𝐝})`$. Then $`|\hat\zeta_{𝐚,𝐝}(𝐛)|\in[C^{-1},C]`$, and
```math
A_\sigma(𝐚,𝐝):=\tau^{2l_2\delta}\#\{(𝐛,\tilde{𝐛}):|\hat\zeta_{𝐚,𝐝}(𝐛)-\hat\zeta_{𝐚,𝐝}(\tilde{𝐛})|\le\sigma\}
```
(pairs for which (𝐚,𝐛,𝐝) and $`(𝐚,\tilde{𝐛},𝐝)`$ are admissible) satisfies $`\tau^{l_3\delta}\sum_{𝐝}A_\sigma(𝐚,𝐝)\le C\sigma^{\delta_0/2}`$ for $`\sigma_{\min}:=\tau^{2\min(l_2,l_3)}\le\sigma\le1`$.

*Proof.* $`({𝐚𝐛})'(X_{𝐝})=c_{{𝐚𝐛}}/(X_{𝐝}-p_{{𝐚𝐛}})^2`$, and Lemma 3.2(b),(d) give the first claim. Let $`p=p_{{𝐚𝐛}}`$, $`\tilde p=p_{𝐚\tilde{𝐛}}`$. By (3.3) and Lemma 3.2(b), $`p_{{𝐚𝐛}}=p_{𝐛}+O(\tau^{l_2})`$; so by Lemma 3.2(c) for fixed $`\tilde{𝐛}`$ at most $`C\tau^{-l_2\delta}\sigma^{\delta/2}`$ words 𝐛 satisfy $`|p-\tilde p|\le\sigma^{1/2}`$. These pairs contribute ≤ Cσ<sup>δ/2</sup>. Let $`|p-\tilde p|>\sigma^{1/2}`$ and $`|\hat\zeta_{𝐚,𝐝}(𝐛)-\hat\zeta_{𝐚,𝐝}(\tilde{𝐛})|\le\sigma`$. Then s<sup>2</sup> = 1+O(σ) for $`s=\varkappa\frac{X_{𝐝}-\tilde p}{X_{𝐝}-p}=\varkappa\big(1+\frac{p-\tilde p}{X_{𝐝}-p}\big)`$, $`\varkappa^2=c_{{𝐚𝐛}}/c_{𝐚\tilde{𝐛}}`$, $`|\varkappa|\in[C^{-1},C]`$; so s = ±1+O(σ). If 𝐝, 𝐝<sub>1</sub> belong to the same sign, then $`|p-\tilde p|\big|\frac1{X_{𝐝}-p}-\frac1{X_{𝐝_1}-p}\big|\le C\sigma`$ and $`|X_{𝐝}-X_{𝐝_1}|\le C\sigma/|p-\tilde p|\le C\sigma^{1/2}`$. So all these X<sub>𝐝</sub> lie in two discs of radius Cσ<sup>1/2</sup>, and by Lemma 3.2(c),(d) there are at most $`C\tau^{-l_3\delta}\sigma^{\delta/2}`$ such 𝐝. □

Call (𝐚,𝐝) **regular** if $`A_\sigma(𝐚,𝐝)\le2\sigma^{\kappa_1}`$ for all $`\sigma\in[\sigma_{\min},\tau^{\varepsilon_7}]`$. Chebyshev's inequality for dyadic σ (recall $`\kappa_1=\delta_0/4`$) gives for every 𝐚
```math
\tau^{l_3\delta}\#\{𝐝:(𝐚,𝐝)\text{ not regular}\}\le C\tau^{\varepsilon_7\delta_0/4}.\qquad(5.7)
```

### 5.4 Case (a): many non-flat blocks

Here n = n<sub>a</sub>; write k = k<sub>C</sub>. Among the first $`m-n_1=k_R+n_0k_C`$ blocks at least n<sub>0</sub>k<sub>C</sub>+1 are non-flat; so we can fix (depending on ω only) non-flat blocks $`j_1<\dots<j_k\le m-n_1`$ with $`j_{i+1}-j_i\ge n_0`$. We cut the word:
```math
𝐠=𝐚_0𝐛_1𝐚_1𝐛_2\cdots𝐛_k𝐚_k,
```
where 𝐛<sub>i</sub> consists of the $`n_0=3n_1-1`$ letters that begin with the *middle* letter of block j<sub>i</sub>; so 𝐛<sub>i</sub> ends with the last letter of block $`j_i+n_1-1`$. Then |𝐚<sub>0</sub>| ≥ n<sub>0</sub>, $`|𝐚_i|\ge3(n_0-n_1)+1\ge n_0`$ for 1 ≤ i < k, $`|𝐚_k|\ge n_a-M_0=n_0`$ (|·| = length of a word).

*Product structure.* Fix $`𝐀=(𝐚_0,\dots,𝐚_k)`$ and z, z̃. The conditions "admissible, of type ω" on 𝐠 are: conditions on 𝐀, and for each i a condition 𝐛<sub>i</sub> ∈ ℬ<sub>i</sub>, where ℬ<sub>i</sub> depends only on the last letter c of 𝐚<sub>i−1</sub> and the first letter of 𝐚<sub>i</sub>: admissibility; the triple $`(c,b_{i,1},b_{i,2})`$ (block j<sub>i</sub>) is non-flat; the blocks $`j_i+1,\dots,j_i+n_1-1`$, formed by the letters $`b_{i,3},\dots,b_{i,n_0}`$, have the types prescribed by ω. Likewise $`w(𝐠)=w_{𝐀}\prod_iw_i(𝐛_i)`$ with $`0\le w_i\le C\tau^{n_0\delta}`$, $`0\le w_{𝐀}\le C\tau^{(n-kn_0)\delta}`$.

*The phase.* Let $`𝐞_i=𝐚_{i-1}𝐛_i`$ for 1 ≤ i ≤ k, $`𝐞_{k+1}=𝐚_k`$, $`y_i=𝐞_i𝐞_{i+1}\cdots𝐞_{k+1}z`$ (so y<sub>1</sub> = y), and ỹ<sub>i</sub> the same with z̃. By Lemma 3.2(a),(d) $`y_{i+1},\tilde y_{i+1}`$ are within $`C\tau^{n_0}`$ of X<sub>𝐚<sub>i</sub></sub> for 1 ≤ i ≤ k, so by (3.1) $`y_i-\tilde y_i=𝐞_i'(X_{𝐚_i})(y_{i+1}-\tilde y_{i+1})(1+O(\tau^{n_0}))`$. Hence
```math
y-\tilde y=\prod_{i=1}^k(𝐚_{i-1}𝐛_i)'(X_{𝐚_i})\cdot(𝐚_kz-𝐚_k\tilde z)\,(1+O(\tau^{n_0})),\qquad\varphi'(y)=\varphi'(X_{𝐚_0})(1+O(\tau^{n_0})).
```
With $`\hat\zeta_i(𝐛_i):=\hat\zeta_{𝐚_{i-1},𝐚_i}(𝐛_i)`$ and $`\eta:=h^{-1}\tau^{\sum_{i\le k}(|𝐚_{i-1}|+n_0)}\varphi'(X_{𝐚_0})(𝐚_kz-𝐚_k\tilde z)`$, which depends on $`𝐀,z,\tilde z,x,x'`$ but not on the 𝐛<sub>i</sub>, we get from (5.4), (5.5)
```math
\Delta(𝐠)=\mathrm{Re}\big[\eta\,\hat\zeta_1(𝐛_1)\cdots\hat\zeta_k(𝐛_k)\big]+O(\tau),\qquad C^{-1}N|x-x'||z-\tilde z|\le|\eta|\le CN;\qquad(5.8)
```
the error is $`O(N\tau^{n_0}+h^{-1}\tau^{2n_a})=O(N\tau^{n_0}+N\tau^{n_a})=O(\tau)`$ because $`n_0\ge n_2+2`$.

*Application of Proposition 2.1.* Let $`\nu_i=C_2^{-1}\sum_{𝐛\inℬ_i}w_i(𝐛)\delta_{\hat\zeta_i(𝐛)}`$, with C<sub>2</sub> (a constant C) such that the mass is ≤ 1. We verify (S0)–(S2) for κ, λ′, ε = ε<sub>C</sub>, provided $`(𝐚_{i-1},𝐚_i)`$ is regular.

(S0) is clear, $`|\hat\zeta_i|\in[C^{-1},C]`$.

(S1) Here l<sub>2</sub> = n<sub>0</sub>, $`l_3=|𝐚_i|\ge n_0`$, so $`\sigma_{\min}\le\tau^{2n_0}\le N^{-1}`$. For $`N^{-1}\le r\le\frac12\tau^{\varepsilon_7}`$: $`\nu_i(B(w,r))^2\le(\nu_i\otimes\nu_i)(|z_1-z_2|\le2r)\le CA_{2r}(𝐚_{i-1},𝐚_i)\le Cr^{\kappa_1}`$, so $`\nu_i(B(w,r))\le Cr^{\kappa_1/2}=Cr^\kappa\le N^{\varepsilon_C}r^\kappa`$. For $`\frac12\tau^{\varepsilon_7}\le r\le1`$: $`N^{\varepsilon_C}r^\kappa\ge\tau^{-\varepsilon_C}(\tau^{\varepsilon_7}/2)^\kappa\ge1`$.

(S2) Write $`𝐚_{i-1}=𝐚^-c`$, $`𝐛_i=(b,d,𝐛^+)`$ with letters c, b, d, and $`v=(d𝐛^+)(X_{𝐚_i})`$, which is within Cτ of x<sub>d</sub>; cbv is within Cτ of x<sub>c</sub>. By the chain rule
```math
(𝐚_{i-1}𝐛_i)'(X_{𝐚_i})=(𝐚^-)'(cbv)\,(cb)'(v)\,(d𝐛^+)'(X_{𝐚_i})=(𝐚^-)'(x_c)\,\zeta_{c,d}(b)\,(d𝐛^+)'(X_{𝐚_i})\,(1+O(\tau)).\qquad(5.9)
```
Suppose $`|\mathrm{Im}(e^{-i\alpha}\hat\zeta_i(𝐛_i))|\le N^{-\varepsilon_\ast}`$. Then $`\arg\hat\zeta_i(𝐛_i)`$ is within $`CN^{-\varepsilon_\ast}\le C\tau`$ of α or α+π (note $`(n_2+0.95)\varepsilon_\ast\ge1`$). So for fixed (d,𝐛<sup>+</sup>), by (5.9), $`\arg\zeta_{c,d}(b)`$ lies in two arcs of length Cτ, hence in at most four arcs J ∈ 𝒥 that do not depend on b; the one that contains it is not popular for (c,d), because (c,b,d) is non-flat. So there are at most 4τ<sup>λ−δ</sup> such letters b, and
```math
\nu_i\{z:|\mathrm{Im}(e^{-i\alpha}z)|\le N^{-\varepsilon_\ast}\}\le C\tau^{n_0\delta}\cdot\tau^{-(n_0-1)\delta}\cdot4\tau^{\lambda-\delta}=C\tau^\lambda\le\tau^{\lambda/2}\le N^{-\lambda'}.
```

If $`|x-x'|,|z-\tilde z|\ge\tau^{\varepsilon_6}`$, then $`N^{1-\varepsilon_C}\le|\eta|\le N^{1+\varepsilon_C}`$ by (5.8) and 2ε<sub>6</sub> < ε<sub>C</sub>. So Proposition 2.1 bounds the sum over $`(𝐛_1,\dots,𝐛_k)`$ by $`C(N^{-\varepsilon_C}+\tau)`$ whenever all pairs $`(𝐚_{i-1},𝐚_i)`$ are regular. By (5.7) the other 𝐀 contribute at most $`C\tau^{\varepsilon_7\delta_0/4}`$. Altogether
```math
|E_\omega(x';z,\tilde z)|\le C(\tau^{\varepsilon_C}+\tau+\tau^{\varepsilon_7\delta_0/4})\qquad\text{in case (a), if }|x-x'|,|z-\tilde z|\ge\tau^{\varepsilon_6}.\qquad(5.10)
```

### 5.5 Case (b): many flat blocks

Here n = n<sub>b</sub>; write k = k<sub>R</sub>. Let ℐ be the set of the first k flat blocks of ω, and let 𝐀 be the collection of all letters of 𝐠 except the middle letters b<sub>j</sub>, j ∈ ℐ. For fixed 𝐀 the conditions on 𝐠 are conditions on 𝐀 and, for each j ∈ ℐ: $`(c_j,b_j,d_j)`$ is admissible and flat. Also $`w(𝐠)=w_{𝐀}\prod_{j\inℐ}w_j(b_j)`$, $`w_j(b)=\tau^{-\delta}w_{c_j}(x_b)w_b(x_{d_j})\le C\tau^\delta`$, $`w_{𝐀}\le C\tau^{(n-k)\delta}`$.

*The phase.* Cut 𝐠 into syllables $`e_1e_2\cdots e_r`$: for j ∈ ℐ the two letters c<sub>j</sub> b<sub>j</sub> form one syllable, every other letter is a syllable. The last syllable is g<sub>n</sub>. As before, with $`y_i=e_i\cdots e_rz`$: for i < r, $`y_{i+1},\tilde y_{i+1}`$ are within Cτ of x<sub>f</sub>, f the first letter of e<sub>i+1</sub> (never a free letter b<sub>j</sub>), so $`y_i-\tilde y_i=e_i'(x_f)(y_{i+1}-\tilde y_{i+1})(1+O(\tau))`$; for $`e_i=c_jb_j`$ we have f = d<sub>j</sub> and $`e_i'(x_f)=\zeta_{c_j,d_j}(b_j)`$; for the other i < r the number e<sub>i</sub>′(x<sub>f</sub>) depends on 𝐀 only, and $`y_r-\tilde y_r=g_nz-g_n\tilde z`$ depends on 𝐀, z, z̃. Since $`\varphi'(y)=\varphi'(x_{g_1})(1+O(\tau))`$, there is $`\eta=\eta(𝐀,z,\tilde z,x,x')`$ such that, with $`\hat\zeta_j(b)=\tau^{-2}\zeta_{c_j,d_j}(b)`$,
```math
h^{-1}\varphi'(y)(y-\tilde y)=\eta\prod_{j\inℐ}\hat\zeta_j(b_j)\,(1+O(\tau)),\qquad C^{-1}\tau^{-0.95}|x-x'||z-\tilde z|\le|\eta|\le C\tau^{-0.95},\qquad(5.11)
```
```math
\Delta(𝐠)=\mathrm{Re}\Big[\eta\prod_{j\inℐ}\hat\zeta_j(b_j)\Big]+O(\tau^{0.05})\qquad(5.12)
```
(note $`h^{-1}\tau^{n_b}=\tau^{-0.95}`$ and $`h^{-1}\tau^{2n_b}\le\tau`$).

*Classes.* Fix 𝐀. For j ∈ ℐ the flat letters for (c<sub>j</sub>,d<sub>j</sub>) are divided into at most Cτ<sup>−λ</sup> classes according to the popular arc $`J\ni\arg\zeta_{c_j,d_j}(b)`$, see (5.1). Fix a class J<sub>j</sub> for every j ∈ ℐ and let α<sub>j</sub> be the midpoint of J<sub>j</sub>. On these classes $`\hat\zeta_j(b)=r_j(b)e^{i\alpha_j}(1+O(\tau^{0.97}))`$, $`r_j(b)=|\hat\zeta_j(b)|\in[C^{-1},C]`$, so by (5.12)
```math
\Delta(𝐠)=2\pi\eta'\prod_{j\inℐ}r_j(b_j)+O(\tau^{0.02}),\qquad2\pi\eta'=|\eta|\cos S,\quad S:=\arg\eta+\sum_{j\inℐ}\alpha_j.\qquad(5.13)
```
(S is the total direction mentioned in Section 0.)

*(b1) Classes with $`|\cos S|\ge\tau^{0.9}`$.* Assume $`|x-x'|,|z-\tilde z|\ge\tau^{\varepsilon_6}`$ and that all (c<sub>j</sub>,d<sub>j</sub>), j ∈ ℐ, are regular (Lemma 5.1 with $`l_1=l_2=l_3=1`$, σ<sub>min</sub> = τ<sup>2</sup>, X<sub>d</sub> = x<sub>d</sub>). Then $`\tau^{-0.04}\le|\eta'|\le C\tau^{-0.95}`$. Let μ<sub>j</sub> be the image of the weights w<sub>j</sub>(b), b in the class J<sub>j</sub>, under r<sub>j</sub>; a measure on $`[C_0^{-1},C_0]`$ of mass ≤ C<sub>0</sub>. Here C<sub>0</sub> is a constant C which is also larger than the constant in front of σ<sup>κ<sub>1</sub></sup> below (that constant does not depend on C<sub>0</sub>, and a larger C<sub>0</sub> only shrinks the range of σ). For b, b̃ in the class $`|\hat\zeta_j(b)-\hat\zeta_j(\tilde b)|\le|r_j(b)-r_j(\tilde b)|+C\tau^{0.97}`$. If $`C_0|\eta'|^{-1}\le\sigma\le C_0^{-1}|\eta'|^{-\varepsilon_R}`$, then $`\sigma\ge C^{-1}\tau^{0.95}`$ and $`2\sigma\le2\tau^{0.04\varepsilon_R}\le\tau^{\varepsilon_7}`$; hence
```math
\mu_j\times\mu_j(\{|r-\tilde r|\le\sigma\})\le CA_{2\sigma}(c_j,d_j)\le C\sigma^{\kappa_1}.
```
So (Q2) applies and bounds the sum of $`\prod w_j(b_j)e^{2\pi i\eta'\prod r_j(b_j)}`$ over the b<sub>j</sub> in the classes J<sub>j</sub> by $`C|\eta'|^{-\varepsilon_R}\le C\tau^{0.04\varepsilon_R}`$ (this bound does not refer to the mass of the classes). There are $`\le C\tau^{-\lambda k_R}=C\tau^{-0.01\varepsilon_R}`$ choices of $`(J_j)_{j\inℐ}`$. Together with the error in (5.13) and with (5.7) for the non-regular (c<sub>j</sub>,d<sub>j</sub>), all classes (b1) and all 𝐀 contribute at most $`C(\tau^{0.03\varepsilon_R}+\tau^{0.02}+\tau^{\varepsilon_7\delta_0/4})`$ to E<sub>ω</sub>.

*(b2) Classes with $`|\cos S|<\tau^{0.9}`$.* We bound the sum by the sum of the weights $`w(𝐠)\le C\tau^{n\delta}`$. By (5.11), for every 𝐠 in such a class
```math
\langle\varphi'(y)(y-\tilde y)\rangle=\Big\langle\frac{(X-X')(y-\tilde y)}{(y-X)(y-X')}\Big\rangle=\langle\eta\rangle+\sum_{j\inℐ}\langle e^{i\alpha_j}\rangle+O(\tau^{0.97}),
```
which is within τ<sup>0.87</sup> of π/2. By (5.4), if w(𝐠) ≠ 0 (and X ≠ X′, z ≠ z̃), then $`(x',𝐠,z,\tilde z)\in𝒟(X,u)`$, the set of Lemma 4.3.

Altogether, in case (b), if $`|x-x'|,|z-\tilde z|\ge\tau^{\varepsilon_6}`$,
```math
|E_\omega(x';z,\tilde z)|\le C(\tau^{0.03\varepsilon_R}+\tau^{0.02}+\tau^{\varepsilon_7\delta_0/4})+C\tau^{n_b\delta}\#\{𝐠\in S_\tau^{n_b}:(x',𝐠,z,\tilde z)\in𝒟(X,u)\}.\qquad(5.14)
```
By Lemma 4.3 the integral of the last term over x′, z, z̃ is $`\le C\tau^{\varepsilon_5}`$.

(5.10) and (5.14) prove the Claim with $`\varepsilon_8=\min(0.02,\ \varepsilon_C,\ 0.03\varepsilon_R,\ \varepsilon_7\delta_0/4,\ \varepsilon_5)`$, and Theorem C is proved. □

---

## 6. Proof of Theorems B and A

**Theorem B.** Let Γ be a group with $`\delta=\delta_\Gamma\ge\delta_0`$, ∞ ∉ Λ (Section 3.1; the rotation of S<sup>2</sup> does not change the statement). Let $`\varepsilon_1=\varepsilon_0(\delta_0)/4`$.

*Transfer to ℂ.* Let Σ: ℂ → S<sup>2</sup> be the inverse stereographic projection, $`|\Sigma(w)-\Sigma(w')|^2=\frac{4|w-w'|^2}{(1+|w|^2)(1+|w'|^2)}`$, with area element $`\frac{4\,dw}{(1+|w|^2)^2}`$. For $`\chi\in C_0^\infty(\{y\ne y'\})`$ the norm of $`1_{\Lambda(C_1h^\rho)}ℬ_\chi(h)1_{\Lambda(C_1h^\rho)}`$ is, for small h, at most the norm of $`1_{\Lambda(H)}ℬ1_{\Lambda(H)}`$, where $`\Lambda(H):=\{w\inℂ:\mathrm{dist}(w,\Lambda)\le H\}`$, H = C<sub>3</sub>h<sup>ρ</sup> (use the unitary map $`v\mapsto\frac2{1+|w|^2}v(\Sigma(w))`$ of L<sup>2</sup>(S<sup>2</sup>) onto L<sup>2</sup>(ℂ); the factors 2<sup>2i/h</sup> and $`(1+|w|^2)^{-i/h}`$, $`(1+|w'|^2)^{-i/h}`$ are unimodular and are removed by multiplication from the left and from the right), and
```math
ℬf(w)=(2\pi h)^{-1}\int_{ℂ}|w-w'|^{2i/h}G(w,w')f(w')dw',
```
with $`G(w,w')=\frac{4\chi(\Sigma(w),\Sigma(w'))}{(1+|w|^2)(1+|w'|^2)}`$, which is smooth with bounded derivatives on $`B(0,R_0+1)^2`$ and vanishes for $`|w-w'|<2c_1`$, for some $`c_1=c_1(\chi)\in(0,1]`$ (as $`|\Sigma(w)-\Sigma(w')|\le2|w-w'|`$). So we have to show, for small h (for the other h < 1 the estimate is trivial),
```math
\|1_{\Lambda(H)}ℬ1_{\Lambda(H)}\|_{L^2(ℂ)\to L^2(ℂ)}\le Ch^{\rho(2-\delta)-1+\varepsilon_1}=Ch^{(1-\delta+\varepsilon_1)-(1-\rho)(2-\delta)}.\qquad(6.1)
```

*The operators B<sub>t,s</sub>.* For $`|t|,|s|\le2H\le\frac12`$ let $`B_{t,s}:L^2(\Lambda,\mu)\to L^2(\Lambda,\mu)`$,
```math
B_{t,s}g(\xi)=\int_\Lambda|\xi+t-\xi'-s|^{2i/h}G(\xi+t,\xi'+s)g(\xi')d\mu(\xi').
```
$`B_{t,s}B_{t,s}^\ast`$ has the kernel $`𝒦(x,x')=\int|\frac{x+u-y}{x'+u-y}|^{2i/h}a(x,y)\overline{a(x',y)}d\mu(y)`$ with u = t−s, $`a(x,y)=G(x+t,y+s)`$, and a(x,y) = 0 if $`|x+u-y|<2c_1`$. By Schur's test, the Cauchy–Schwarz inequality and Theorem C,
```math
\|B_{t,s}\|^2\le\sup_{x\in\Lambda}\int|𝒦(x,x')|d\mu(x')\le Ch^{\varepsilon_0/2},\qquad\|B_{t,s}\|\le Ch^{\varepsilon_1},
```
uniformly in t, s.

*From μ to Lebesgue measure* (as in [BD, Prop. 4.3]). Let $`F(w)=H^{-\delta}\mu(B(w,2H))`$. By Lemma 3.1(c), C<sup>−1</sup> ≤ F ≤ C on Λ(H). Let f ∈ L<sup>2</sup>(ℂ) be supported in Λ(H), q = f/F on Λ(H), q = 0 elsewhere, $`q_s(\xi)=q(\xi+s)`$. As $`f(w')=H^{-\delta}\int1_{|w'-\xi'|\le2H}q(w')d\mu(\xi')`$,
```math
(ℬf)(\xi+t)=(2\pi h)^{-1}H^{-\delta}\int_{|s|\le2H}(B_{t,s}q_s)(\xi)\,ds,\qquad\int_{\Lambda(H)}|ℬf|^2\le C\int F|ℬf|^2=CH^{-\delta}\int_{|t|\le2H}\|(ℬf)(\cdot+t)\|_{L^2(\mu)}^2dt,
```
```math
\int_{|s|\le2H}\|q_s\|_{L^2(\mu)}^2ds=\int|q(w)|^2\mu(B(w,2H))dw=H^\delta\int F|q|^2\le CH^\delta\|f\|_2^2.
```
By Minkowski and Cauchy–Schwarz $`\|(ℬf)(\cdot+t)\|_{L^2(\mu)}^2\le Ch^{-2}H^{-2\delta}h^{2\varepsilon_1}H^2\cdot H^\delta\|f\|_2^2`$, hence $`\int_{\Lambda(H)}|ℬf|^2\le CH^{4-2\delta}h^{-2+2\varepsilon_1}\|f\|_2^2`$. This is (6.1). Since $`(1-\rho)(2-\delta)\to0`$ as ρ → 1, this is the estimate of [DZ, Definition 1.1] with exponent 1−δ+ε<sub>1</sub>. □

*Remark (torsion; operators on L²(μ); added on 31 December 2026 after the audit).* Let Γ ⊂ PSL<sub>2</sub>(ℂ) be non-elementary and convex cocompact with δ<sub>0</sub> ≤ δ<sub>Γ</sub> < 2, possibly with torsion. By Selberg's lemma Γ has a torsion-free subgroup Γ′ of finite index. Γ′ is convex cocompact and non-elementary and has the same limit set and the same critical exponent, and Theorem B is a statement about the limit set; so it holds for Γ. If ∞ ∉ Λ, the measure μ of Γ satisfies (3.6) for all g ∈ Γ′, and the proof uses no other property of μ; so Theorem C and the bound for B<sub>t,s</sub> hold for Γ too. For t = s = 0 and h = 2/T it says that the operator with the kernel |x−y|<sup>iT</sup>G(x,y) has norm ≤ CT<sup>−ε<sub>1</sub></sup> on L²(μ), if G is smooth and vanishes near the diagonal.

**Theorem A.** Let ε = ε<sub>1</sub>/2. If δ < 1+ε<sub>1</sub>, then $`\beta:=1-\delta+\varepsilon_1>0`$ and [DZ, Theorem 3] shows that R(λ) has only finitely many poles in {Im λ > −β+ε}; since Re s = 1 + Im λ this is {Re s > δ−ε}. If δ ≥ 1+ε<sub>1</sub>, then δ−ε > 1 and there are only finitely many resonances in {Re s ≥ 1} by [DZ, (1.2)]. □

In the first case one also has the polynomial resolvent bound [DZ, (1.3)] in the strip.

**Corollary D.** Let ε(½) be the constant of Theorem A for δ<sub>0</sub> = ½ and $`\varepsilon_{\rm D}=\min(\frac12,\varepsilon(\frac12)/2)`$. If $`\delta<1-\varepsilon_{\rm D}`$, then $`\{\mathrm{Re}\,s>1-\varepsilon_{\rm D}\}\subset\{\mathrm{Re}\,s\ge\delta\}`$ contains only finitely many resonances by [DZ, (1.2)]. If $`1-\varepsilon_{\rm D}\le\delta\le1+\varepsilon_{\rm D}`$, then δ ≥ ½ and $`\delta-\varepsilon(\frac12)\le1-\varepsilon_{\rm D}`$, and Theorem A applies. □

*Example.* Let Γ<sub>1</sub> be a torsion-free cocompact Fuchsian group whose limit set is a round circle in ℂ, let p, q be points inside the circle that are not equivalent under Γ<sub>1</sub>, and $`g(z)=q-c/(z-p)`$ with |c| small; g maps the exterior of $`B(p,|c|^{1/2})`$ onto the interior of $`B(q,|c|^{1/2})`$, and for small |c| all Γ<sub>1</sub>-translates of these two discs are disjoint. By Klein's combination theorem $`\Gamma=\langle\Gamma_1,g\rangle=\Gamma_1*\langle g\rangle`$ is discrete, torsion-free and convex cocompact, and Λ<sub>Γ</sub> contains the circle and further points. Comparing Poincaré series (sums over alternating words) one sees that δ<sub>Γ</sub> → 1 as |c| → 0, and that δ<sub>Γ</sub> > 1, because the series of Γ<sub>1</sub> diverges at its exponent 1. So Corollary D covers groups with δ<sub>Γ</sub> > 1 whose limit set contains a round circle.

---

## 7. Which constant depends on what

* **Only on δ<sub>0</sub>:** κ<sub>1</sub>, κ; k<sub>R</sub>, ε<sub>R</sub> ((Q2)); λ; ε<sub>H</sub>, ε<sub>∗</sub> ((Q3)); $`n_0,n_1,n_2`$; λ′; k<sub>C</sub>, ε<sub>C</sub> (Prop. 2.1); the word lengths $`m,M_0,n_a,n_b`$; the exponents c<sub>∗</sub> in Lemma 4.1 (used with γ = δ<sub>0</sub>), c<sub>3</sub> in Lemma 4.2, ε<sub>5</sub> in Lemma 4.3; $`\varepsilon_6,\varepsilon_7,\varepsilon_8,\varepsilon_0,\varepsilon_1,\varepsilon`$. In Lemma 4.3 the exponent of Υ = Cρ<sup>−c</sup> grows with each of the n<sub>b</sub> steps, but n<sub>b</sub> is already fixed by δ<sub>0</sub>.
* **On Γ (and c<sub>1</sub>, C<sub>a</sub>, and in Section 6 χ, C<sub>1</sub>, ρ):** $`R_0,D_1,A_0,c_0`$, the regularity constants of μ, all constants C, and the threshold τ<sub>0</sub>, i.e. h<sub>0</sub> (these also depend on δ<sub>0</sub>, which is fixed first). They enter only as factors C or as conditions "τ ≤ τ<sub>0</sub>"; e.g. a loss C<sup>n<sub>b</sub></sup> is again a constant.
* The critical exponent δ itself appears in $`\tau^\delta\#S_\tau\le C`$; all gains are expressed by δ<sub>0</sub> through $`r^\delta\le r^{\delta_0}`$, r ≤ 1.
* No constant measures how much of μ is near circles. If for some Γ a large part of μ is near circles at some scales, this only changes which types ω carry the mass.

## 8. Test on the critical examples

* **Λ in a round circle Q (Fuchsian groups).** Then $`\arg(cb)'(x_d)=\theta_Q(cb\,x_d)-\theta_Q(x_d)`$ mod π, and cb x<sub>d</sub> is within Cτ of x<sub>c</sub>; so for given (c,d) the directions of all ζ<sub>c,d</sub>(b) agree mod π up to Cτ. Up to a small mass all triples are flat, and case (b) carries the sum. For $`X,X',y,\tilde y\in Q`$ (i.e. u = 0) one has $`\langle\varphi'(y)(y-\tilde y)\rangle=O(|y-\tilde y|)`$: there is no bad set. For Λ = Q, δ = 1, Fourier decay of μ fails (take a phase that is constant on Q), but Theorem C holds. (For u ≠ 0 it can happen that X′ = x′+u is the mirror image of X = x+u in Q; then φ is constant on Q and there is no decay for this one x′. So the average over x′ in (0.1) is needed even here.)
* **Two circles that meet at a right angle.** For y, ỹ ∈ iℝ and X′ = −X ∈ ℝ the phase φ is constant; so there can be pairs (x,x′) without decay from this part of μ. Lemma 4.3 says that such x′ are rare for given x; this is why Theorem C is an average over x′ (which suffices for Schur's test). If a word changes from a circle to an orthogonal one, the total direction is only approximately orthogonal, up to an error whose distribution is not concentrated at 0; the proof shows this in the form of Lemma 4.2, where a letter b ∈ S<sub>τ</sub> would have to be close to both circles with precision $`\tau^{0.85}\ll\tau^{1/2}`$. (Heuristically, and in numerical experiments with up to 32 generators that turn ℝ by a right angle: the total direction of about half of the words is orthogonal up to one contraction factor, so the decay starts one generation later. This costs a factor in C(Γ), not in the exponent.)
* **A Fuchsian subgroup Γ<sub>1</sub> ⊂ Γ with $`\delta_{\Gamma_1}=\delta_\Gamma-\kappa_0`$, κ<sub>0</sub> tiny.** Then a proportion $`\approx\tau^{\kappa_0l}`$ of the words of length l stays in Γ<sub>1</sub>, which is more than the gain one is after; typical words mix flat and non-flat blocks in all possible ways. The proof does not have to know which case occurs: types and classes are summed trivially (2<sup>m</sup> types, $`C\tau^{-\lambda k_R}`$ classes), and the gain $`\tau^{0.04\varepsilon_R}`$ in each class was fixed before λ.

I also checked the algebraic identities (3.3), (4.3), (4.13) numerically, and simulated the probability in Lemma 4.3 for Schottky groups generated by real Möbius maps and by maps that turn ℝ by a right angle: ℙ(|cos S| < ϵ) decays like a power of ϵ in all examples, while ℙ(|sin S| < ϵ) need not. This is no part of the proof.

## 9. What this does and does not settle; credits; delicate steps

**Settled.** The claim, i.e. the analogue in ℍ<sup>3</sup>, for resonances, of [BD, Theorem 1], for all torsion-free non-elementary convex cocompact $`\Gamma\subset PSL_2(ℂ)`$: the gain over the line Re s = δ<sub>Γ</sub> depends only on a lower bound for δ<sub>Γ</sub>. In particular for all quasi-Fuchsian groups with δ<sub>Γ</sub> close to 1 the gap Re s > δ<sub>Γ</sub>−ε holds with one ε. Corollary D settles the question whether there is a gap beyond Re s = 1 when the limit set contains a round circle, but only for $`\delta_\Gamma\le1+\varepsilon_{\rm D}`$.

**Not settled.** (i) A uniform exponent of Fourier decay for μ: it cannot exist without a further hypothesis (Fuchsian groups; Li–Naud–Pan point out that Zariski dense groups can approach them). (ii) A gap beyond the line Re s = 1 for $`\delta_\Gamma>1+\varepsilon_{\rm D}`$: there Theorem A says nothing new. (iii) Explicit or good values of ε(δ<sub>0</sub>): the proof gives an extremely small, in principle computable number if the constants in (Q2), (Q3) are. (iv) Dimensions ≥ 4: the direction lemma would have to be replaced by a statement on spheres of all dimensions and on the non-commutative rotation parts; I did not try.

**Due to others.** The scheme (transfer operators, blocks 𝐚<sub>j</sub>, 𝐛<sub>j</sub>, linearisation, box dimension estimate, passage from μ to Lebesgue measure) is that of Bourgain and Dyatlov; the reduction of the gap to the uncertainty principle is Theorem 3 of Dyatlov and Zahl; the sum-product input is due to Bourgain (for ℝ; for ℂ Bourgain–Gamburd) and in the form needed here to W. He; the derivation of exponential sum bounds from it follows Bourgain–Glibichuk–Konyagin, Bourgain, and He–de Saxcé. That the complex sum-product theorem should be used for ℍ<sup>3</sup> was suggested in [BD, §1.1] and carried out for Zariski dense Schottky groups, with constants depending on Γ, by Li, Naud and Pan (Duke Math. J. 170 (2021)).

**Related results that are not used.** (a) *One group at a time.* That some gain ε(Γ) > 0 exists for each single group is known. The first such gains are due to Naud (surfaces) and to Stoyanov (Nonlinearity 24 (2011), higher dimensions), by Dolgopyat's method (see the introduction of [DZ] and the text after Theorem 1.6 of Backus–Leng–Tao). For Zariski dense groups see Li–Naud–Pan (loc. cit., Schottky groups in ℍ<sup>3</sup>), Backus–Leng–Tao (Anal. PDE 18 (2025), read in arXiv:2302.11708v3) and, for δ<sub>Γ</sub> ≤ 1, Baker–Khalil–Sahlsten (arXiv:2407.16699v3); for all non-elementary convex cocompact groups, Zariski dense or not, and in all dimensions, it is Theorem 1.1 of Q. Peng and P. Wu, preprint of 29 December 2026 (doi:10.5281/zenodo.25736469, unrefereed; I saw it only after this proof was written, and read its introduction and Section 6). The gain there is bounded below by powers of the regularity constant of μ and of a constant that measures the spread of Λ (their Theorem 1.3), so it is not uniform in the sense of Theorem A. Their Section 6 shows, with a theorem of Guillarmou and Naud, that the gain is at most 3δ<sub>Γ</sub> for certain Zariski dense groups with δ<sub>Γ</sub> → 0; so necessarily ε(δ<sub>0</sub>) → 0 as δ<sub>0</sub> → 0, and the lower bound δ<sub>0</sub> cannot be omitted in Theorem A. (b) *Beyond Re s = 1.* For limit sets without round circles see Zhongkai Tao (loc. cit., Theorem A.1); for quasi-Fuchsian groups Jin–Zhang–Zhang (arXiv:2601.19663v1, Theorem 1.3) give an explicit strip whose width depends on the constants of the quasi-circle. Corollary D gives one strip for all groups with $`\delta_\Gamma\le1+\varepsilon_{\rm D}`$.

**New here,** as far as I know: the flat/non-flat dichotomy defined by popular directions, Proposition 2.1 in the form with ε<sub>∗</sub> independent of λ, the contact, angle and direction lemmas, and Theorem C. (Theorems A and B and Corollary D are also proved, by another route, in the paper named at the top of this file.)

**Steps I regard as delicate** (for the referee).
1. The order of the quantifiers in Proposition 2.1: ε<sub>∗</sub> depends on κ only, k and ε also on λ. It rests on (Q3), hypothesis (iii), being required only at the one scale t<sup>ϵ</sup>.
2. The order (P1)–(P7), in particular that λ is fixed by the *real* theorem before k<sub>C</sub>, n<sub>0</sub>, m are chosen.
3. The product structure in 5.4 and 5.5: the types of all blocks, except the ones that contain the free letters, are functions of 𝐀 only; in 5.4 the free word 𝐛<sub>i</sub> starts with the middle letter of its non-flat block.
4. Lemma 4.2: a letter b ∈ S<sub>τ</sub> is cut in the middle, and the two halves are compared at distance √τ; this needs the precision τ<sup>0.85</sup> of the hypotheses.
5. Lemma 4.3 is applied to words of length n<sub>b</sub>; its exponent ε<sub>5</sub> depends on n<sub>b</sub>, and nothing that was chosen before depends on ε<sub>5</sub>.

**Checks.** Four AI agents that saw only this text (not human referees) checked it line by line. Three read one part each of the first version, with the verdicts: Section 2 correct; Sections 3 and 4 correct; Sections 0, 1, 5, 6, 7 correct after minor fixes. The fourth read the whole of a later version: correct. None found an error or a gap in a proof. One of them found that the example after Corollary D was wrong in a draft ("p ≠ q" instead of "not equivalent under Γ<sub>1</sub>"); this is corrected, and the fourth agent read the corrected text. All remarks are incorporated. After these edits, which concern wording, notation and references, not the argument, the text was read by the AI agents named at the top of this file. The quoted theorems (Q1)–(Q6) were compared with their sources, not proved again. No human referee has seen the text.
