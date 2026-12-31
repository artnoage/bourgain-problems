*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build) that was given only the statement and the published literature. It had not seen the first proof, `NOTE.md`. Two other AI agents audited the text: `AUDIT-INDEPENDENT-PROOF-A.md` (Sections 0 to 4 and 7) and `AUDIT-INDEPENDENT-PROOF-B.md` (Sections 5, 6, 8 and 9). Both judge their part "valid with minor fixes" and found no gap; each report also contains a second derivation of one central step (Proposition 3.6, Proposition 6.1). All findings of the two reports are corrected here. They concern misprints, indices and constants, missing assumptions in Lemmas 1.5 and 1.6(d), references, the list in 0.5, and in Section 9 the credit to earlier work, the sentence "The proof gives more" and the remark on the excluded phases. After the audit the author, who had not seen the reports, went through the text again, with other AI agents as readers, and made 72 changes; the theorem and the structure of the proof are the same. They correct most of the places named in the reports; the other places were corrected by the AI agent that prepared the publication, with the texts of the auditors. The following changes touch the mathematics, and no auditor asked for them: 0.3 (which factors are neglected), 0.4, item 1 (strict inequalities, quantifiers), Lemma 1.4 ($`\lambda\ge1`$), the proof of Proposition 2.2 (singular matrices), Steps 1 and 2b in the proof of Proposition 3.6, the conventions after Proposition 5.1 (singular matrices), Lemma 5.2 (the condition on $`C_1`$, the number of intervals), Step 3 in 6.1, the choice of $`S''`$ and Step 7 in 6.2, (6.12), (X4) in 6.3 and 6.5, the number of sites in 6.4, the proof of the statements on regularity in 7.1, Steps 1 and 2 in 7.2, and a constant in Step 1 of 8.2. In 1.6, in the proofs of Lemmas 2.3 and 4.4, in 5.3, in Step 6 of 6.2, in (6.14), (6.15) and in the proof of (X5) a place named in the reports is corrected in another way than the auditor proposed. Seventeen of the changes were added after the first publication of this text. They only write out a reason or a convention: in 1.5, 1.6 and 2.1, in the proofs of Lemmas 3.1 to 3.3, 3.5, 4.1, 4.4 and 5.2 and of Propositions 3.6 and 4.3 (a), in 3.3, and in Step 4 of 7.2. At the same time the wording was made more precise in 0.3, in 0.4, item 1, in 1.6 (definition of the approximants) and in Lemma 5.2, where the standing assumption "Let $`\lambda`$ be large" is now repeated. All these changes were made by the author after the audit; the AI agent that prepared the publication checked them line by line, there is no separate audit of them. For display on GitHub the formulas have another typographic form than in the audited version, and the text is divided into five files. On 31 December 2026 the credit to earlier work in Section 9 was corrected and completed, after two more AI agents had audited the paper `papers/p413-localization-all-energies-two-interacting-quasiperiodic-particles.pdf`, which is a detailed version of this text (`AUDIT-PAPER-1.md`, `AUDIT-PAPER-2.md`). The main point is that the normalized resultants of Section 3 were known for differences of eigenvalues at two phases. The AI agent that wrote the paper made this correction. No theorem and no proof was changed. The text is not refereed, and no human has checked it. sha256 of the audited version: 9fc46ea454f73803c96d90a45c3b8b88ac07bdb5c5fba5832df3bcbe0d94c8fa; of the author's version after the audit: 4872433d4bc3d5014931346a152c4effce55ddfc33a6109d08debd99a300e1b0.*

# P413: two interacting quasi-periodic particles are localized at all energies, for all analytic potentials. A second proof

*Relation to the other texts.* Theorem 1 below has the conclusion of Theorem 4 (c) of `NOTE.md`, and the set of frequencies $`\Omega_\varphi`$ is given by explicit Diophantine conditions for all $`v`$. Not treated here: moments bounded in time (Theorem 5 of `NOTE.md`) and phase differences close to $`\frac12`$ for potentials with $`v(x+\frac12)=-v(x)`$ (Theorems 6 and 9 in the two other notes).

**Contents.** The text is one proof. It is divided into five files, because GitHub shows only a limited number of formulas in one file.

| Section | File |
|---|---|
| 0. Statement, conventions, published facts that are used | this file |
| 1. Tools | this file |
| 2. One-dimensional operators, all energies | [`INDEPENDENT-PROOF-2.md`](INDEPENDENT-PROOF-2.md) |
| 3. Absence of flat resonances | [`INDEPENDENT-PROOF-2.md`](INDEPENDENT-PROOF-2.md) |
| 4. Boxes without interaction | [`INDEPENDENT-PROOF-3.md`](INDEPENDENT-PROOF-3.md) |
| 5. Large deviation estimates for boxes with interaction | [`INDEPENDENT-PROOF-3.md`](INDEPENDENT-PROOF-3.md) |
| 6. The crossing estimate | [`INDEPENDENT-PROOF-4.md`](INDEPENDENT-PROOF-4.md) |
| 7. Elimination of the energy | [`INDEPENDENT-PROOF-5.md`](INDEPENDENT-PROOF-5.md) |
| 8. Localization. Proof of Theorem 1 | [`INDEPENDENT-PROOF-5.md`](INDEPENDENT-PROOF-5.md) |
| 9. What is settled, what is not, what is due to others | [`INDEPENDENT-PROOF-5.md`](INDEPENDENT-PROOF-5.md) |

## 0. Statement, conventions, published facts that are used

### 0.1 The theorem

Setting. $`\|x\|`$ is the distance from $`x\inℝ`$ to $`ℤ`$. $`v:ℝ\toℝ`$ is real analytic with smallest period $`1`$, $`|v|\le 1`$, $`\int_0^1v=0`$. For $`\lambda>0`$, $`\omega\inℝ`$, $`\theta=(\theta_1,\theta_2)\inℝ^2`$ and $`f:ℤ\toℝ`$ with $`f(k)=0`$ for $`|k|>R`$,
```math
(H_{\omega,\theta}\psi)(n)=\sum_{|n'-n|_1=1}\psi(n')+\big[\lambda v(\theta_1+n_1\omega)+\lambda v(\theta_2+n_2\omega)+f(n_1-n_2)\big]\psi(n)\quad\text{on }\ell^2(ℤ^2).
```

**Theorem 1.** Let $`v`$ be as above, $`R\in\{0,1,2,\dots\}`$, $`m>0`$, $`\eta\in(0,1/2)`$, $`\varepsilon\in(0,1)`$. There is $`\lambda_0=\lambda_0(v,R,m,\eta,\varepsilon)`$ such that for all $`\lambda\ge\lambda_0`$ and all real $`\varphi`$, where $`\|\varphi-1/2\|\ge\eta`$ is assumed if $`v(x+1/2)=-v(x)`$ for all $`x`$, there is a set $`\Omega_\varphi\subset[0,1]`$ with $`|[0,1]\setminus\Omega_\varphi|\le\varepsilon`$, not depending on $`f`$, such that for all $`f`$ with $`f(k)=0`$ for $`|k|>R`$ and $`|f|\le m\lambda`$: for almost every $`(\omega,\theta_1)\in\Omega_\varphi\timesℝ`$ the operator $`H_{\omega,\theta}`$, $`\theta=(\theta_1,\theta_1+\varphi)`$, has pure point spectrum and all its eigenfunctions decay exponentially.

This is the claim that was to be proved or disproved, for general potentials.

### 0.2 Frequencies

$`\delta:=1/100`$ throughout. We say that $`v`$ is of **type I** if there is $`c_I\in[0,1)`$ with $`v(-x+c_I)=-v(x)`$ for all $`x`$; of **type II** if $`v(x+1/2)=-v(x)`$ for all $`x`$. (The cosine has both types, $`c_I=1/2`$.) Put $`a:=\min(\eta,\varepsilon/300)`$ and let $`\Omega_\varphi`$ be the set of all $`\omega\in[0,1]`$ with

* (0.1) $`\|k\omega\|\ge a|k|^{-1-\delta}`$ for all $`k\inℤ\setminus\{0\}`$;
* (0.2) if $`v`$ is of type II: $`\|\varphi-\tfrac12-\kappa\omega\|\ge a/(1+\kappa^2)`$ for all $`\kappa\inℤ`$.

Since $`|\{\omega\in[0,1]:\|k\omega+x\|<s\}|\le 2s`$ for $`k\ne0`$, the first condition removes at most $`\sum_{k\ge1}2ak^{-1-\delta}\le 2a(1+100)`$, and the second one at most $`\sum_{\kappa\neq0}2a/(1+\kappa^2)\le5a`$ (for $`\kappa=0`$ it holds by assumption, as $`a\le\eta`$). Hence $`|[0,1]\setminus\Omega_\varphi|\le207a\le\varepsilon`$. The set $`\Omega_\varphi`$ depends on $`v,\varphi,\eta,\varepsilon`$ only, **not on $`f`$**. All estimates below hold for all $`\omega\in\Omega_\varphi`$, uniformly.

### 0.3 Conventions

$`C,c>0`$ denote constants depending only on $`v,R,m,\eta,\varepsilon`$ and on the exponents fixed below; they may change from line to line, and never depend on $`\lambda,\omega,\varphi,f`$, energies, phases or scales. "For $`\lambda`$ large" means for $`\lambda\ge\lambda_0`$ with $`\lambda_0`$ depending on the same data; the finitely many largeness conditions on $`\lambda`$ are collected in $`\lambda_0`$. $`|n|=\max(|n_1|,|n_2|)`$ on $`ℤ^2`$, $`|n|_1=|n_1|+|n_2|`$. $`\Delta`$ is the sum over nearest neighbours (on $`ℤ`$ or $`ℤ^2`$). $`\|\cdot\|`$ is also the $`\ell^2`$ operator norm, $`\|\cdot\|_{HS}`$, $`\|\cdot\|_1`$ the Hilbert–Schmidt and trace norms. $`1_S`$ is the multiplication by the indicator function of $`S`$. For a matrix $`A`$ we write $`\|A^{-1}\|=\infty`$ if $`A`$ is singular.

```math
h(x):=\Delta+\lambda v(x+n\omega)\ \text{ on }\ell^2(ℤ),\qquad H_0(\theta):=h(\theta_1)\otimes1+1\otimes h(\theta_2),\qquad H_{\omega,\theta}=H_0(\theta)+F,\quad F=f(n_1-n_2).
```
$`h_I(x)`$ and $`H_Q`$ are the restrictions to finite sets (Dirichlet restrictions). $`I_L(p)=[p-L,p+L]\capℤ`$, $`Q_L(p)=I_L(p_1)\times I_L(p_2)`$, $`I_L=I_L(0)`$, $`Q_L=Q_L(0)`$. Only energies $`|E|\le(m+5)\lambda`$ matter, because $`\|H\|\le 4+(2+m)\lambda`$.

*Translations.* The translation by $`p\inℤ^2`$ carries $`H_{\omega,\theta}`$ to the operator with phases $`(\theta_1+p_1\omega,\theta_2+p_2\omega)`$ and interaction $`f(\cdot+p_1-p_2)`$. If $`\theta_2=\theta_1+\varphi`$, the new phases are $`(y,y+\varphi-\kappa\omega)`$ with $`y=\theta_1+p_1\omega`$, $`\kappa=p_1-p_2`$.

*Exponents.* $`b=\tfrac{19}{20}`$, $`\beta=\tfrac9{10}`$, $`c_1=\tfrac14`$. Small exponents $`\tau,\tau_2,c_2,\tau_0,\tau_1,c_3`$ and $`c',c'',c_*`$ are fixed where they are introduced; each is chosen small depending only on $`v`$ and on those chosen before it (see Sections 2, 3 and the lists in 0.5 and in Section 5.3). The letter $`m`$ (the bound $`|f|\le m\lambda`$) will also be used for scales, and $`a`$ (the constant in (0.1), (0.2)) for indices; $`\tau`$ without an index is an exponent in Section 2 and, unless something else is said, a sign $`\pm1`$ in the other sections; this will cause no confusion.

*Scales.* $`L_0:=[(\log\lambda)^3]`$. A **scale** is an integer $`L\ge L_0`$, or $`L=0`$ (single sites). Note that $`\log\lambda\le 2L^{1/3}`$ for every scale $`L\ge L_0`$. So factors $`\lambda^{C}`$ and $`L^C`$ are negligible against $`e^{cL^{s}}`$ for every fixed $`s>\frac13`$, in particular for $`s=b`$, and factors $`L^C`$ for every fixed $`s>0`$. Since $`L_0\to\infty`$ as $`\lambda\to\infty`$, an inequality with fixed exponents and constants which is true for all large integers $`L`$, such as $`CL^{s'}\le L^{s}`$ with $`s'<s`$, is true for all scales $`L\ge L_0`$ if $`\lambda`$ is large. And since $`\lambda^{c}\ge(\log\lambda)^{C}`$ for $`\lambda`$ large, $`[L^{s}]`$ is a scale $`\ge L_0`$ whenever $`L\ge\lambda^{c}`$, for fixed $`c,s>0`$. These are some of the largeness conditions on $`\lambda`$ mentioned above; all this is used without comment.

*More letters with two meanings.* $`C_1`$ (the contour in the proof of Lemma 4.1; the exponent in $`N_1=(\log\lambda)^{C_1}`$ in 5.1), $`r_0`$ (a radius in Section 6; the number $`30`$ in Sections 7 and 8) and $`R`$ (the range of $`f`$; an operator in 6.1).

### 0.4 Published facts that are used

1. **Semialgebraic sets.** We use the definition of degree and the properties (sa1)–(sa3), (sa7) of [BK, Section 4.1]: the degree of unions, intersections and projections (Tarski–Seidenberg) of semialgebraic sets of degree $`\le B`$ in a fixed dimension is $`\le B^C`$; such a set has at most $`B^C`$ connected components (for subsets of $`ℝ`$: is a union of at most $`B^C`$ intervals). (These facts are classical; [BK] gives references.) We use them also for sets described with strict inequalities and for complements (quantifiers "for all"); for these sets, too, "degree $`\le B`$" means that the set can be described by conditions on the signs of $`s`$ polynomials of degree $`\le d`$ with $`sd\le B`$. The facts remain true for them: for unions and intersections (and for complements) this is clear, and for the rest we argue as follows. Let $`Q_1,\dots,Q_s`$ be polynomials of degree $`\le d`$ in $`n`$ variables, $`n`$ fixed. At most $`(2+sd)^C`$ sign vectors $`\sigma=(\mathrm{sgn}\,Q_i(x))_{i\le s}`$, $`x\inℝ^n`$, occur: choose a point $`x_\sigma`$ for each of them, and $`\delta'>0`$ smaller than all non-zero numbers $`|Q_i(x_\sigma)|`$; the points $`x_\sigma`$ lie in different components of $`\{P\ne0\}`$, $`P=\prod_i(Q_i^2-\delta'^2)`$ (on a component each $`Q_i`$ either has a constant sign and $`|Q_i|>\delta'`$, or $`|Q_i|<\delta'`$, and then $`Q_i=0`$ at the points $`x_\sigma`$ of this component), and this set is homeomorphic to the closed set $`\{(x,t):tP(x)=1\}`$. A set described by conditions on the signs of the $`Q_i`$, and also its complement, is the union of the sets $`\{x:\mathrm{sgn}\,Q_i(x)=\sigma_i\text{ for all }i\}`$ over some of these $`\sigma`$, and each of them is the projection of the closed set of all $`(x,t)`$ with $`\sigma_iQ_i(x)\ge0`$ if $`\sigma_i\ne0`$, $`Q_i(x)=0`$ if $`\sigma_i=0`$, and $`t\prod_{\sigma_i\ne0}Q_i(x)=1`$. So (sa7) also bounds the number of components of such sets. For their projections, and for all sets defined by formulas with quantifiers, we use the Tarski–Seidenberg theorem in the general form [Ba, Theorem 2.27]: a formula with quantifiers in a fixed number of real variables, which contains $`s`$ polynomials of degree $`\le d`$, is equivalent to a formula without quantifiers which contains at most $`(2+sd)^C`$ polynomials, all of degree $`\le(2+sd)^C`$.
2. **Lattice points on thin sets** [BK, Theorem 5.1 and Remark 5.2]: *let $`\omega`$ satisfy (0.1) and let $`𝒜\subset[0,1]^2`$ be a closed semialgebraic set of degree $`\le B`$ which contains no line segment of length $`\ge\min_{1\le|k|\le2N}\|k\omega\|`$. Then the number of $`(k_1,k_2)\inℤ^2`$, $`|k_1|,|k_2|\le N`$, with $`(\{k_1\omega\},\{k_2\omega\})\in𝒜`$ is at most $`C B^CN^{3/4+3\delta}`$.* Here $`C`$ depends on $`a`$ only. Since a translation modulo $`1`$ cuts $`𝒜`$ into at most four pieces, the same bound holds for the points $`(\{x_1+k_1\omega\},\{x_2+k_2\omega\})`$, uniformly in $`x_1,x_2`$. As $`3/4+3\delta<4/5`$, we shall use it with the bound $`B^CN^{4/5}`$ ($`N`$ large).

Nothing else is taken from the literature; in particular the large deviation estimates, also in dimension one, are proved here, and the existence of polynomially bounded generalized eigenfunctions for spectrally almost every energy is proved in Section 8.1. The references [BGS], [B4], [BK], [Ba] are given in full at the end of Section 9.

### 0.5 Order of the constants

1. $`\delta=\frac1{100}`$, $`a`$, $`b=.95`$, $`\beta=.9`$, $`b_1=.91`$, $`c_1=\frac14`$.
2. $`c_v`$ from Lemmas 1.5 and 1.6(d); then $`c''=\frac18`$, $`c'=c_vc''/16`$, $`c_*=c'c_v/100`$.
3. $`C_0\ge10`$, absolute. It concerns only subsets of $`ℝ`$ of degree $`\le CL^4`$, so it does not depend on anything later. Then $`\tau=1/(100C_0)`$, $`\tau_2=1/(1000C_0)`$, $`c_2=3\tau_2`$.
4. $`\tau_1\le\frac1{300}`$ and $`\tau_4`$ small, $`C_1\ge400`$ and $`C_1\ge4/\tau_4`$ large, from absolute degree constants; then $`c_3=\min(\frac1{2C_1},\frac{c_2}4,10^{-3})`$, $`c_4=\tau_4c_3/4`$, $`\tau_0=\tau_1c_2c_4/10`$; then the constants of Section 6 (see 5.3); then $`\lambda_0`$.
5. Section 7: $`C_M\ge4/c_4`$, $`r_0=30`$, $`\nu=5`$, and $`N`$ large last.

## 1. Tools

### 1.1 Comparison lemma

Let $`\Lambda\subsetℤ^d`$ ($`d=1,2`$) be finite, $`G`$ a Hermitian matrix on $`\ell^2(\Lambda)`$ and $`S`$ a diagonal matrix with entries in $`\{0\}\cup[1,3]`$. Let $`M\ge1`$. We say that $`G`$ has an **$`M`$-good local inverse at $`p\in\Lambda`$** if there are sets $`p\in D_p\subset B_p\subset\Lambda`$ and a matrix $`𝒜_p`$ on $`\ell^2(B_p)`$ such that $`G1_{D_p}=𝒜_p1_{D_p}`$ (in particular $`G`$ maps $`\ell^2(D_p)`$ into $`\ell^2(B_p)`$), $`\|𝒜_p^{-1}\|\le M`$, and
```math
\Big|\sum_{q}𝒜_p^{-1}(p,q)\,([G,1_{D_p}]u)(q)\Big|\le\tfrac12\|u\|_\infty\qquad\text{for all }u\in\ell^2(\Lambda).\qquad(1.1)
```

**Lemma 1.1.** *Suppose that $`\lambda\ge3`$ and that $`G`$ has an $`M`$-good local inverse at every $`p`$ with $`S(p)=0`$. Then $`\|(G-i\lambda S)^{-1}\|\le50\lambda M^2|\Lambda|`$.*

*Proof.* Let $`\|u\|=1`$, $`g=(G-i\lambda S)u`$, $`\kappa=\|g\|`$; we may assume $`\kappa\le1`$. Taking the imaginary part of $`\langle u,g\rangle`$ we get $`\lambda\langle u,Su\rangle\le\kappa`$. Hence $`\|\lambda Su\|\le\lambda(3\langle u,Su\rangle)^{1/2}\le(3\lambda\kappa)^{1/2}`$, and $`|u(p)|\le(\kappa/\lambda)^{1/2}`$ if $`S(p)\ne0`$. If $`S(p)=0`$, then $`𝒜_p1_{D_p}u=G1_{D_p}u=1_{D_p}Gu+[G,1_{D_p}]u=1_{D_p}(g+i\lambda Su)+[G,1_{D_p}]u`$; apply $`𝒜_p^{-1}`$ and take the value at $`p`$: $`|u(p)|\le M(\kappa+(3\lambda\kappa)^{1/2})+\frac12\|u\|_\infty`$. So $`\|u\|_\infty\le2M(\kappa+(3\lambda\kappa)^{1/2})+(\kappa/\lambda)^{1/2}\le7M(\lambda\kappa)^{1/2}`$. Since $`\|u\|_\infty\ge|\Lambda|^{-1/2}`$, $`\kappa\ge(49\lambda M^2|\Lambda|)^{-1}`$. $`\square`$

The point of the lemma is that the absorption $`-i\lambda S`$ is, on approximate null vectors, automatically a *small source*. So it may be put on an arbitrary set of bad sites, and no decay of Green's functions has to be proved for regions of complicated shape.

### 1.2 Determinants

**Lemma 1.2.** *Let $`X=X_1+X_2`$ be a square matrix with $`\mathrm{rank}\,X_1\le k`$, $`\|X_1\|\le K`$, $`\|X_2\|_1\le\frac12`$, and put $`\Phi=e(K+2)^k`$. Then $`|\det(1+X)|\le\Phi`$, and $`\|(1+X)^{-1}\|\le\Phi/|\det(1+X)|`$ if $`1+X`$ is invertible.*

*Proof.* The singular values satisfy $`s_j(X)\le K+\frac12`$ for all $`j`$ and $`s_{j+k}(X)\le s_j(X_2)+s_{k+1}(X_1)=s_j(X_2)`$. Hence $`\prod_j(1+s_j(X))\le(K+\frac32)^ke^{\|X_2\|_1}\le\Phi`$. As $`s_j(1+X)\le1+s_j(X)`$, we get $`|\det(1+X)|=\prod_js_j(1+X)\le\Phi`$ and $`\|(1+X)^{-1}\||\det(1+X)|=\prod_{j}{}^{'}s_j(1+X)\le\Phi`$, where the smallest singular value is omitted in $`\prod'`$. $`\square`$

### 1.3 Two constants, Cartan step

**Lemma 1.3.** *Let $`F`$ be analytic in the open disc $`\{|z-x_0|<8\varrho\}`$, $`x_0\inℝ`$, with $`|F|\le e^U`$ there. Let $`G\subset[x_0-\varrho,x_0+\varrho]`$ be measurable, $`|G|\ge\ell>0`$, and $`|F|\le e^{U-q}`$ on $`G`$, $`q\ge0`$. Then*
```math
\log|F(z)|\le U-\frac{q}{2\log(80\varrho/\ell)}\qquad(|z-x_0|\le2\varrho).
```

*Proof.* Choose a compact $`G'\subset G`$ with $`\ell'=|G'|\ge\ell/2`$ and put $`p(z)=\frac1{\ell'}\int_{G'}\log|z-x|\,dx`$. For all $`z`$, $`p(z)\ge\frac1{\ell'}\int_{-\ell'/2}^{\ell'/2}\log|x|dx=\log(\ell'/2e)`$. Put $`h=(\log7\varrho-p)/(\log7\varrho-\log(\ell'/2e))`$. Then $`h`$ is harmonic off $`G'`$, $`h\le1`$ everywhere, $`\limsup h\le0`$ as $`|z-x_0|\to8\varrho`$ (then $`|z-x|\ge7\varrho-o(1)`$ for $`x\in G'`$), and for $`|z-x_0|\le2\varrho`$ we have $`p\le\log3\varrho`$, so $`h\ge\log(7/3)/\log(14e\varrho/\ell')\ge\frac12/\log(80\varrho/\ell)`$. The function $`\log|F|-U+qh`$ is subharmonic in $`\{|z-x_0|<8\varrho\}\setminus G'`$ with boundary values $`\le0`$ in the sense of $`\limsup`$. By the maximum principle it is $`\le0`$. $`\square`$

**Lemma 1.4 (Cartan step).** *Let $`\lambda\ge1`$, and let $`𝒜(z)`$ be a matrix on $`\ell^2(\Lambda)`$, analytic in the open disc $`\{|z-x_0|<8\varrho\}`$, $`x_0\inℝ`$, and $`𝔅\subset\Lambda`$. Suppose $`\|(𝒜(z)-i\lambda1_{𝔅})^{-1}\|\le M_0`$ in this disc and $`\|𝒜(z_1)^{-1}\|\le M_1`$ for some $`|z_1-x_0|\le2\varrho`$, where $`M_0,M_1\ge1`$. Put $`U=(|𝔅|+1)\log(8\lambda M_0M_1)`$. Then for* $`s>0`$
```math
|\{x\in[x_0-\varrho,x_0+\varrho]:\|𝒜(x)^{-1}\|\ge M_0e^s\}|\le80\varrho\,e^{-s/(4U)}.
```

*Proof.* Let $`\tilde{𝒜}=𝒜-i\lambda1_{𝔅}`$, $`X=i\lambda1_{𝔅}\tilde{𝒜}^{-1}`$, so $`𝒜=(1+X)\tilde{𝒜}`$, and $`F=\det(1+X)`$. By Lemma 1.2 (with $`X_2=0`$) $`|F|\le e^U`$ and $`\|𝒜^{-1}\|\le M_0e^U/|F|`$. Also $`1/F(z_1)=\det(\tilde{𝒜}𝒜^{-1})(z_1)=\det(1-i\lambda1_{𝔅}𝒜(z_1)^{-1})`$, so $`|F(z_1)|\ge e^{-U}`$. If the set in question has measure $`\ell>0`$, then $`|F|\le e^{U-s}`$ on it, and Lemma 1.3 gives $`-U\le U-s/(2\log(80\varrho/\ell))`$. $`\square`$

### 1.4 Non-flat families

**Lemma 1.5.** *Let $`𝒦`$ be a compact metric space, $`J\subsetℝ`$ a compact interval, $`O\subsetℂ`$ a connected open set containing $`J`$, and $`F:𝒦\times O\toℂ`$ continuous, analytic in the second variable, with $`F(\kappa,\cdot)\not\equiv0`$ for every $`\kappa`$. Then there are $`C,c>0`$ with $`|\{x\in J:|F(\kappa,x)|\le s\}|\le Cs^c`$ for all $`\kappa\in𝒦`$, $`s>0`$.*

*Proof.* For $`(\kappa_0,x_0)\in𝒦\times J`$ there is $`j`$ with $`\partial_x^jF(\kappa_0,x_0)\neq0`$; by continuity (Cauchy's formula) and after multiplication by a constant, $`\mathrm{Re}\,\partial^j_xF\ge c`$ in a neighbourhood $`𝒦'\times J'`$ of this point. If $`j=0`$ the sublevel set is empty in $`J'`$ for small $`s`$; if $`j\ge1`$, then $`|\{x\in J':|\mathrm{Re}\,F|\le s\}|\le C_j(s/c)^{1/j}`$ by the classical sublevel estimate. Finitely many neighbourhoods suffice. $`\square`$

### 1.5 The symmetries of $`v`$

For $`\tau\in\{1,-1\}`$ let $`\mathrm{Sym}_\tau`$ be the set of all $`(s,c,e)\in[-2,2]\timesℝ/ℤ\timesℝ`$ with $`v(x)+\tau v(sx+c)=e`$ for all $`x\inℝ`$, and for $`(s,c,e)\in[-2,2]\timesℝ/ℤ\timesℝ`$ let
```math
\epsilon_\tau(s,c,e):=\min\Big\{1,\min_{(s_0,c_0,0)\in\mathrm{Sym}_\tau}\max(|s-s_0|,\|c-c_0\|,|e|)\Big\}\qquad(=1\text{ if }\mathrm{Sym}_\tau=\emptyset).
```

**Lemma 1.6.** (a) *If $`(s,c,e)\in\mathrm{Sym}_\tau`$, then $`s\in\{1,-1\}`$ and $`e=0`$; for given $`\tau,s`$ there is at most one such $`c`$.* (b) *$`(1,c,0)\in\mathrm{Sym}_{-1}`$ iff $`c=0`$; $`(1,c,0)\in\mathrm{Sym}_{1}`$ iff $`v`$ is of type II and $`c=\frac12`$; $`(-1,c,0)\in\mathrm{Sym}_1`$ iff $`v`$ is of type I and $`c=c_I`$.* (c) *If $`v`$ is of type I and $`(-1,c_e,0)\in\mathrm{Sym}_{-1}`$, then $`v`$ is of type II and $`c_I-c_e=\frac12`$ in $`ℝ/ℤ`$.* (d) *There are $`C,c_v>0`$ such that for all $`\tau=\pm1`$, all $`(s,c,e)`$ as above with $`\epsilon_\tau(s,c,e)>0`$ and all* $`0<\sigma\le1`$
```math
|\{x\in[-2,3]:|v(x)+\tau v(sx+c)-e|\le\sigma\,\epsilon_\tau(s,c,e)\}|\le C\sigma^{c_v}.
```
*Moreover $`|\{x\in[-2,3]:|v'(x)(s'x+c')-e'|\le\sigma\}|\le C\sigma^{c_v}`$ for all real $`(s',c',e')`$ with $`\max(|s'|,|c'|,|e'|)=1`$.*

*Proof.* (a) $`v`$ is not constant, so $`s\ne0`$; the smallest periods of $`v`$ and of $`e-\tau v(s\,\cdot+c)`$ are $`1`$ and $`1/|s|`$, so $`|s|=1`$; taking means, $`e=0`$. If $`v(sx+c)=v(sx+c')`$ for all $`x`$, then $`c=c'`$ in $`ℝ/ℤ`$, as $`1`$ is the smallest period. (b) If $`v(x)+v(x+c)=0`$, then $`v(x+2c)=v(x)`$, $`2c\inℤ`$, and $`c\notinℤ`$. The rest is clear. (c) $`v(x+c_I-c_e)=-v(-x+c_e)=-v(x)`$; now use (b).

(d) By (a) $`\mathrm{Sym}_\tau`$ has at most two points, and two different points of it have distance $`\ge2`$, because their first coordinates are $`1`$ and $`-1`$. Fix $`\epsilon_0\in(0,\frac12)`$. On the compact set $`\{\epsilon_\tau\ge\epsilon_0,|e|\le4\}`$ the functions are not identically zero, and Lemma 1.5 applies; for $`|e|>4`$ the set is empty when $`\sigma\leq 1`$. If $`\epsilon=\epsilon_\tau(s,c,e)<\epsilon_0`$ is attained at $`(s_0,c_0,0)`$, write $`s=s_0+\epsilon s'`$, $`c=c_0+\epsilon c'`$, $`e=\epsilon e'`$ with $`\max(|s'|,|c'|,|e'|)=1`$. Since $`v(x)=-\tau v(s_0x+c_0)`$,
```math
\epsilon^{-1}\big(v(x)+\tau v(sx+c)-e\big)=\tau\epsilon^{-1}\big(v(s_0x+c_0+\epsilon(s'x+c'))-v(s_0x+c_0)\big)-e'.
```
This extends continuously to $`\epsilon=0`$, with the value $`\tau v'(s_0x+c_0)(s'x+c')-e'`$. For $`0<\epsilon\le\epsilon_0`$ the function does not vanish identically, because $`(s,c,e)\notin\mathrm{Sym}_\tau`$. For $`\epsilon=0`$ it does not vanish identically either: $`v'`$ has zeros, so it would follow that $`e'=0`$, and then $`s'x+c'\equiv0`$ because $`v'\not\equiv0`$; this contradicts $`\max(|s'|,|c'|,|e'|)=1`$. Apply Lemma 1.5 with the compact parameter set $`\{(\epsilon,s',c',e')\}`$. The last statement is the same with $`\epsilon=0`$, $`s_0=1`$, $`c_0=0`$, $`\tau=1`$ formally. $`\square`$

*Unitary form of the symmetries.* Let $`(Uu)(n)=(-1)^nu(n)`$, $`(Pu)(n)=u(-n)`$ on $`\ell^2(ℤ)`$. If $`(s_0,c_0,0)\in\mathrm{Sym}_\tau`$ and $`𝒱=U^{(1+\tau)/2}P^{(1-s_0)/2}`$, then
```math
𝒱\,h(s_0x+c_0)\,𝒱^{-1}=-\tau h(x)\qquad(x\inℝ).\qquad(1.2)
```
Indeed the potential of $`h(s_0x+c_0)`$ at $`n`$ is $`\lambda v(s_0(x+s_0n\omega)+c_0)=-\tau\lambda v(x+s_0n\omega)`$; $`P`$ turns $`s_0n`$ into $`n`$ if $`s_0=-1`$, and $`U`$ changes the sign of $`\Delta`$ if $`\tau=1`$.

### 1.6 Polynomial approximation, equidistribution

**Lemma 1.7.** *There is $`\rho_v>0`$ such that for every $`N\ge1`$ there is a real polynomial $`P_N`$ of degree $`\le CN^3`$ with $`|v(z)-P_N(z)|\le e^{-N^2}`$ whenever $`\mathrm{dist}(z,[-3N,3N])\le\rho_v`$.*

*Proof.* $`v`$ is analytic and bounded in $`|\mathrm{Im}\,z|\le4\rho_v`$ for some $`\rho_v>0`$, so its Fourier series truncated at $`|k|\le C'N^2`$ is within $`\frac12e^{-N^2}`$ for $`|\mathrm{Im}\,z|\le\rho_v`$. On $`|z|\le4N`$ replace each $`e^{2\pi ikz}`$ by its Taylor polynomial of degree $`C''N^3`$, and take real parts of the coefficients; this does not spoil the approximation, because $`v(\bar z)=\overline{v(z)}`$. $`\square`$

We call the operators obtained from $`h,H`$ by replacing the values $`v(t)`$ in the potential by $`P_{2N}(t)`$, $`|t|\le6N`$, their **$`N`$-approximants**. This covers $`t=x+n\omega`$ and $`t=x+\varphi-\kappa\omega+n\omega`$ for $`|n|\le2N`$, $`x\in[-1,2]`$, $`\omega,\varphi\in[0,1]`$, $`|\kappa|\le2N+R`$ (for $`N\ge R+3`$); phases outside of this range are first replaced by their representatives modulo $`1`$ in $`[0,1)`$. The approximants differ from the original operators by at most $`2\lambda e^{-N^2}`$ in norm, and their potentials have degree $`\le CN^3`$. A bad set defined by an inequality for approximants is semialgebraic; since all thresholds below for norms of inverses and for their matrix elements lie between $`e^{-N^{3/2}}`$ and $`e^{N}`$, the approximants may be used instead of the original operators at the cost of a factor $`2`$ in the thresholds. Indeed, in all applications $`N\ge L_0`$, so that $`4\lambda e^{N-N^2}\le\frac12`$ for $`\lambda`$ large. So if one of two matrices with $`\|A-\tilde A\|\le2\lambda e^{-N^2}`$ has an inverse of norm $`\le K\le2e^N`$, then the inverse of the other one exists and has norm $`\le K/(1-2\lambda e^{-N^2}K)\le2K`$, and the two inverses differ by at most $`4\lambda K^2e^{-N^2}\le e^{-2N^{3/2}}`$.

**Lemma 1.8.** *Let $`\omega`$ satisfy (0.1), let $`J\subsetℝ/ℤ`$ be an arc of length $`\ell`$, $`x\inℝ`$, and $`A\subsetℤ`$ a set of $`D\ge1`$ consecutive integers. Then $`\#\{n\in A:x+n\omega\in J\}\le C(D^{1/2}+D\ell)`$. If $`\ell<aD^{-1-\delta}`$, this number is at most $`1`$.*

*Proof.* The second statement is clear. For the first one we may assume $`\omega\in(0,1)`$. Let $`q_k\le D<q_{k+1}`$ be denominators of convergents of $`\omega`$. As $`a q_k^{-1-\delta}\le\|q_k\omega\|\le1/q_{k+1}`$, we have $`q_k\ge(aD)^{1/(1+\delta)}`$. In a block of $`q_k`$ consecutive integers the points $`x+n\omega`$ are separated by at least $`\min_{1\le j<q_k}\|j\omega\|\ge\|q_{k-1}\omega\|\ge1/(2q_k)`$, so at most $`1+2q_k\ell`$ of them lie in $`J`$. $`A`$ is covered by $`D/q_k+1`$ blocks. $`\square`$

### 1.7 Approximate eigenvectors

**Lemma 1.9.** *Let $`A`$ be a self-adjoint matrix, $`u_1,\dots,u_n`$ vectors, $`E_1,\dots,E_n\in[t_1,t_2]`$ and $`0\le\kappa\le\frac1{10n}`$, such that $`|\langle u_i,u_j\rangle-\delta_{ij}|\le\kappa`$ and $`\|(A-E_i)u_i\|\le\kappa`$ for all $`i,j`$. Then $`A`$ has at least $`n`$ eigenvalues (with multiplicities) in $`[t_1-\kappa',t_2+\kappa']`$, $`\kappa':=4n\kappa(1+t_2-t_1)`$.*

*Proof.* Let $`t=\frac12(t_1+t_2)`$, $`r=\frac12(t_2-t_1)`$, $`u=\sum c_iu_i`$, $`|c|^2=\sum|c_i|^2`$. Then $`(1-n\kappa)|c|^2\le\|u\|^2\le(1+n\kappa)|c|^2`$, and in the same way $`\|\sum c_i(E_i-t)u_i\|\le(1+n\kappa)^{1/2}r|c|`$. Moreover $`\|\sum c_i(A-E_i)u_i\|\le\sqrt n\,\kappa|c|`$. So $`\|(A-t)u\|\le(r+2n\kappa(r+1))\|u\|`$ on the $`n`$-dimensional space spanned by the $`u_i`$, and the assertion follows from the minimax principle for $`(A-t)^2`$. $`\square`$

---

Next part: [`INDEPENDENT-PROOF-2.md`](INDEPENDENT-PROOF-2.md) (Sections 2 and 3).
