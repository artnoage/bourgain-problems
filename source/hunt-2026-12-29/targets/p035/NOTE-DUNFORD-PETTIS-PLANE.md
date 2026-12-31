*Written on 31 December 2026 by two AI agents (Grok Bot using Grok Build). It decides one case of the question of P035, $`k=1`$ and $`d=2`$, with a positive answer; all other cases stay open. The proof uses five more texts of this folder: `NOTE-LAW-FOR-RARE-LABELS.md` ([G]), `NOTE-FLOWS-ARBITRARY-SLICES.md` ([V]), `NOTE-LAW-IN-A-BOX.md` ([BOX]), `NOTE-REDUCTION-TO-ARCS.md` ([R]) and `NOTE-PLANE-UNIFORM-MODULI.md` ([P]). Six other AI agents, who had no part in writing the texts, divided this text and [G] and audited them in a hostile way. The reports on this text are `AUDIT-DUNFORD-PETTIS-PLANE-3.md` (Sections S and 1), `AUDIT-DUNFORD-PETTIS-PLANE-4.md` (Sections 0 to 3 and 8), `AUDIT-DUNFORD-PETTIS-PLANE-5.md` (Sections 4 to 7) and `AUDIT-DUNFORD-PETTIS-PLANE-6.md` (Sections 0 to 7 with Section S as a whole); the reports on [G] are `AUDIT-DUNFORD-PETTIS-PLANE-1.md` and `AUDIT-DUNFORD-PETTIS-PLANE-2.md`. The verdicts on this text are "valid with minor fixes", "valid with minor fixes", "valid" and "valid with minor fixes", in this order, given [G] and the quoted statements of [R] and [P]. The auditors found no gap. They corrected one citation (of [R], Lemma 1, in the proof of Proposition 1.2; what was missing there is now (iv) of that lemma), asked for short additions and more exact wording in most sections, and added two references. The authors corrected wording and notation and added explanations, too; in particular, the short proof of (1.1) and (1.2) is written out now in 1.2 (the audited version referred for it to [R], where it is not written out). The auditors of `AUDIT-DUNFORD-PETTIS-PLANE-4.md` and `AUDIT-DUNFORD-PETTIS-PLANE-6.md` checked this proof (Section 3 of each report). The table before the contents, which lists the needed sections of the four older notes, was added, too; it is only a help for the reader. References to unpublished texts were replaced or removed, and for display on GitHub the formulas have another typographic form than in the audited version. The text is divided into three files. There is no independent proof of the whole. The text is not refereed, and no human has checked it. sha256 of the audited version: f7fb7551e730f712207852fc928deb21fee76b2fe70bc3879d3b323245cdcfd5.*

# The Dunford–Pettis property of the space of Lipschitz functions on the plane

(Problem P035: do the biduals of the spaces $`C^{(k)}(𝕋^d)`$, $`d\ge2`$, have the Dunford–Pettis property? The question goes back to a remark of J. Bourgain, which is quoted in 0.1. Here the case $`k=1`$, $`d=2`$ is decided. **The text quotes three other texts of this folder**, by numbered statements: [R] = `NOTE-REDUCTION-TO-ARCS.md`, [P] = `NOTE-PLANE-UNIFORM-MODULI.md` and [G] = `NOTE-LAW-FOR-RARE-LABELS.md`. [G] rests on [V] = `NOTE-FLOWS-ARBITRARY-SLICES.md` and on [BOX] = `NOTE-LAW-IN-A-BOX.md` (called [B] in [P]). Section 8 lists every quoted statement and the place where it is used. **So the proof of Theorem Q consists of the six texts together.** The results of this text are proved, if the quoted statements are correct.

Some letters differ from those of the quoted texts: the levels have the index $`j`$ here and $`k`$ in [P]; intervals which are called "straight" here are called "flat" in [P]; $`ℰ(\zeta)`$ is $`E(\zeta)`$ in [P], and the finite set $`ℰ`$ of [P], 2.1, has the same purpose as the set $`X_\times`$ here; the parameters $`\theta_0`$ and $`K_2`$ are chosen in another way than in [P] (see 1.4 and Section 2); the quantile $`\varkappa`$ is $`\eta`$ in [R].)

**What is needed from the four older notes.** [R], [P], [V] and [BOX] were written for other theorems. Only the following parts of them are needed for Theorem Q; the numbers are those of their sections. Of [G] everything is needed except the remarks in § 10.

| Note | Needed | Not needed |
|---|---|---|
| [R] | 2: Lemmas 1 and 2, and the second grid in the first two sentences of the proof of Lemma 2'; 3 up to (3.2) | 1; the rest of 2 and 3; 4 to 7 |
| [P] | 2.1, of its paragraph on flat labels only the definition of $`𝒯`$ with (2.2); 2.3, only the proof that two transversal arcs meet (in Lemma 2.4); 3; 4.1; 4.2 up to (4.3), and Lemma 4.1 with its proof; 6.1 | 0; 1; 2.2; the rest of 4; 5; 6.2; 6.3; 7; 8 |
| [V] | 0: the definition of a flow without births, the conventions, the table of notation; 1 to 10 without 3.6, Lemma 12 and 10.1; 13.1 to 13.3; 14 to 16; 17: in the proof of Proposition 23 the two pointwise estimates in Step 1, and Step 2; 18, for labels | Theorem V, Theorem M(b), the Corollary; 3.6; Lemma 12; 10.1; 11; 12; 13.4; 19 to 22 |
| [BOX] | 1: scaling, auxiliary strands; 2; 3 | Proposition B itself; the exponent in 1; (V1′); (V3); 4; 5 |

Some of these parts refer to parts that are not needed. What takes their place is said in [G], § 2, § 8 and § 11, for [V] and [BOX], and in Sections 2 to 4 of this text for [P].

**Contents.** This text is divided into three files, because GitHub shows only a limited number of formulas in one file.

| Section | File |
|---|---|
| 0. Results | this file |
| 1. Reduction to strands | this file |
| S. The corrected law in one law square | [`NOTE-DUNFORD-PETTIS-PLANE-2.md`](NOTE-DUNFORD-PETTIS-PLANE-2.md) |
| 2. Strands | [`NOTE-DUNFORD-PETTIS-PLANE-3.md`](NOTE-DUNFORD-PETTIS-PLANE-3.md) |
| 3. Levels | [`NOTE-DUNFORD-PETTIS-PLANE-3.md`](NOTE-DUNFORD-PETTIS-PLANE-3.md) |
| 4. Squares, corrected laws, and the function $`V`$ | [`NOTE-DUNFORD-PETTIS-PLANE-3.md`](NOTE-DUNFORD-PETTIS-PLANE-3.md) |
| 5. Comparison of two strand points | [`NOTE-DUNFORD-PETTIS-PLANE-3.md`](NOTE-DUNFORD-PETTIS-PLANE-3.md) |
| 6. All scales of one strand, and the function $`𝖴_J`$ | [`NOTE-DUNFORD-PETTIS-PLANE-3.md`](NOTE-DUNFORD-PETTIS-PLANE-3.md) |
| 7. End of the proof of Theorem Q′ | [`NOTE-DUNFORD-PETTIS-PLANE-3.md`](NOTE-DUNFORD-PETTIS-PLANE-3.md) |
| 8. What is used from where; credits; checks | [`NOTE-DUNFORD-PETTIS-PLANE-3.md`](NOTE-DUNFORD-PETTIS-PLANE-3.md) |

## 0. Results

$`\mathrm{Lip}_0(ℝ^2)`$ is the space of the real Lipschitz functions on $`ℝ^2`$ (Euclidean metric) which vanish at $`0`$, with the Lipschitz constant as norm. $`W^{1,\infty}(𝕋^2)`$ is the space of all Lipschitz functions on the torus $`𝕋^2=ℝ^2/ℤ^2`$, with the norm $`\sup|f|+\mathrm{ess\,sup}\,|\nabla f|`$, and $`C^{(1)}(𝕋^2)`$ is its closed subspace of the continuously differentiable functions. A Banach space $`X`$ has the *Dunford–Pettis property* (DPP) if $`\langle x_n,x_n^*\rangle\to0`$ for all weakly null sequences $`(x_n)`$ in $`X`$ and $`(x_n^*)`$ in $`X^*`$. (Equivalently: every weakly compact operator from $`X`$ into a Banach space maps weakly null sequences to norm null sequences.) All spaces are real. This is no restriction: a complex Banach space has the DPP if and only if the underlying real space has it, because the real functionals are the real parts of the complex ones; so also the duals of the underlying real space are the underlying real spaces of the duals. A complex space of functions of one of the kinds considered here is, as a real Banach space, isomorphic to $`X\oplus X`$, where $`X`$ is the real space; and if $`X`$ and its duals have the DPP, then $`X\oplus X`$ and its duals have it.

**Theorem Q.** *The spaces $`\mathrm{Lip}_0(ℝ^2)`$, $`W^{1,\infty}(𝕋^2)`$ and $`C^{(1)}(𝕋^2)^{**}`$ have the Dunford–Pettis property.*

**Corollary Q.** (a) *Let $`N\subsetℝ^2`$ be a set with at least two points, with the Euclidean metric and with a base point. Then $`\mathrm{Lip}_0(N)`$ has the DPP. The same is true for every metric space that is bi-Lipschitz equivalent to such a set.*

(b) *Let $`M`$ be a compact smooth surface with or without boundary, for example the closure of a bounded domain in $`ℝ^2`$ with smooth boundary. Then $`W^{1,\infty}(M)`$ and $`C^{(1)}(M)^{**}`$ have the DPP.*

(c) *The space of all bounded measurable vector fields $`v`$ on $`𝕋^2`$ (modulo null sets) with $`\mathrm{div}\,v=0`$ in the sense of distributions, with the norm $`\mathrm{ess\,sup}\,|v|`$, and its closed subspace of the continuous fields have the DPP.*

(d) *If $`X`$ is one of the spaces $`\mathrm{Lip}_0(ℝ^2)`$, $`\mathrm{Lip}_0(N)`$, $`C^{(1)}(M)`$, $`W^{1,\infty}(M)`$ or one of the two spaces in (c), then $`X`$ and all its duals $`X^*,X^{**},X^{***},\dots`$ have the DPP.*

**0.1. What is settled, and what is not.** J. Bourgain proved in 1984 that $`C^{(k)}(𝕋^d)`$ and its dual have the DPP. At the end of the introduction of his paper he writes: "The proof of Th. 1, which is rather soft, is based on sequence arguments and at this point it is not clear how they can be localized in order to show DPP of the bidual spaces" (Studia Math. 77 (1984), p. 245). *Settled* by Theorem Q is the case $`k=1`$, $`d=2`$: $`C^{(1)}(𝕋^2)^{**}`$ has the DPP. (For $`d=1`$ the space $`C^{(k)}(𝕋)`$ is isomorphic to $`C(𝕋)`$, and the answer was known to be positive.) *Not settled* are all cases with $`d\ge3`$ and all cases with $`d=2`$, $`k\ge2`$; also nothing is said about $`\mathrm{Lip}_0(ℝ^d)`$, $`d\ge3`$, and about the biduals of the ball algebras and of the polydisc algebras, to which the quoted sentence also refers. We know no reduction of one of these cases to the case $`(1,2)`$. The dimension 2 is used at two places: the law of [G] is a law for one lateral dimension, and curves with different directions meet in the plane (Lemma 2.3).

The predual $`ℱ(N)`$ of $`\mathrm{Lip}_0(N)`$, the Lipschitz-free space, has the DPP by (a), because the DPP of $`X^*`$ implies the DPP of $`X`$. This is known for all subsets $`N`$ of $`ℝ^d`$, for every $`d`$: F. Mason, *The Dunford–Pettis property for Lipschitz-free spaces over* $`ℝ^n`$, arXiv:2609.28842v1 (23 September 2026), Theorem 1 and Corollary 2; the proof there follows Bourgain. The DPP of the dual spaces $`\mathrm{Lip}_0`$ is not discussed there.

**0.2. Finite systems.** Let $`X`$ be a Banach space, $`0<\delta\le1`$, $`𝜼=(\eta_k)_{k\ge1}`$ a sequence of positive numbers and $`\varepsilon_0>0`$. A *$`(\delta,𝜼,\varepsilon_0)`$-system* in $`X`$ consists of a number $`q\inℕ`$, disjoint finite sets $`ℐ_1,\dots,ℐ_q`$ with probabilities $`\pi_k`$ on $`ℐ_k`$, $`\pi_k(i)>0`$, numbers $`c_1,\dots,c_q\ge0`$ with $`\sum c_k=1`$, and elements $`f_i\in B_X`$, $`y_i\in B_{X^*}`$ $`(i\in\bigcupℐ_k)`$ with
```math
\langle f_i,y_i\rangle\ge\delta\quad\text{for all }i,\qquad(0.1)
```
```math
\sum_{i\inℐ_k}\pi_k(i)\,|\langle f_i,u\rangle|\le\eta_k\quad\text{for all }u\in B_{X^*},\ k=1,\dots,q,\qquad(0.2)
```
```math
\Bigl\|\sum_{k\in K}c_k\,y_{i_k}\Bigr\|\le\varepsilon_0\quad\text{for all }K\subset\{1,\dots,q\}\text{ and all }(i_1,\dots,i_q)\inℐ_1\times\dots\timesℐ_q .\qquad(0.3)
```
It is essential that $`𝜼`$ and $`\varepsilon_0`$ are given first; $`q`$ and the $`c_k`$ come later. Condition (0.2) says that $`\|\sum_{i\inℐ_k}\vartheta_i\pi_k(i)f_i\|\le\eta_k`$ for all signs $`\vartheta_i`$.

**Lemma 0.1.** *If $`X`$ does not have the DPP, then there is $`\delta>0`$ such that $`X`$ contains a $`(\delta,𝜼,\varepsilon_0)`$-system for every $`𝜼`$ and every $`\varepsilon_0`$.*

*Proof.* There are weakly null sequences $`(f_i)`$ in $`X`$, $`(y_i)`$ in $`X^*`$ with $`|\langle f_i,y_i\rangle|\not\to0`$. After multiplication by constants and signs, and for a subsequence, $`f_i\in B_X`$, $`y_i\in B_{X^*}`$, $`\langle f_i,y_i\rangle\ge\delta>0`$. The functions $`u\mapsto|\langle f_i,u\rangle|`$ on the weak* compact set $`B_{X^*}`$ are continuous, bounded by 1, and converge pointwise to 0; so they converge weakly to 0 in $`C(B_{X^*})`$, and by Mazur's theorem there are successively finite sets $`ℐ_1,ℐ_2,\dots\subsetℕ`$, $`\maxℐ_k<\minℐ_{k+1}`$, and probabilities $`\pi_k`$ on $`ℐ_k`$ with (0.2) for all $`k\ge1`$. (We remove the $`i`$ with $`\pi_k(i)=0`$.) Let $`\Omega=\prod_{k\ge1}ℐ_k`$. The functions $`((i_m)_m,v)\mapsto|\langle v,y_{i_k}\rangle|`$, $`k=1,2,\dots`$, on the compact set $`\Omega\times B_{X^{**}}`$ are continuous and bounded by 1. They converge pointwise to 0 for $`k\to\infty`$, because $`i_k\to\infty`$. Again by Mazur's theorem there are $`q`$ and convex weights $`c_1,\dots,c_q`$ with $`\sum_{k\le q}c_k|\langle v,y_{i_k}\rangle|\le\varepsilon_0`$ on $`\Omega\times B_{X^{**}}`$. This gives (0.3). $`\square`$

**Theorem Q′.** *For every $`\delta\in(0,1]`$ there are a sequence $`𝜼`$ of positive numbers and $`\varepsilon_0>0`$ such that $`\mathrm{Lip}_0(ℝ^2)`$ contains no $`(\delta,𝜼,\varepsilon_0)`$-system.*

The proof of Theorem Q′ fills Sections 1 to 7. In the rest of Section 0 we deduce Theorem Q and Corollary Q from it.

**Lemma 0.2 (transfer).** *Let $`X,Y`$ be Banach spaces and $`\Gamma\ge1`$.*

(a) *If $`X^{**}`$ contains a $`(\delta,𝜼,\varepsilon_0)`$-system, then $`X`$ contains a $`(\frac\delta2,𝜼,\varepsilon_0)`$-system.*

(b) *Let $`Z`$ be a closed subspace of $`X`$, and let $`\sigma_m:X\to Z`$ be linear operators with $`\|\sigma_m\|\le\Gamma`$ and $`\sigma_mz\to z`$ for all $`z\in Z`$. If $`Z`$ contains a $`(\delta,𝜼,\varepsilon_0)`$-system, then $`X`$ contains a $`(\frac\delta{2\Gamma},𝜼,\varepsilon_0)`$-system.*

(c) *Let $`a_j:X\to Y`$, $`b_j:Y\to X`$, $`j\le M`$, be linear operators with norms $`\le\Gamma`$ and $`\sum_jb_ja_j=\mathrm{id}_X`$. If $`X`$ contains a $`(\delta,𝜼,\varepsilon_0)`$-system, then $`Y`$ contains a $`(\frac\delta{M\Gamma^2},M𝜼,M\varepsilon_0)`$-system.*

*Proof.* (a) Let $`f_i\in B_{X^{**}}`$, $`y_i\in B_{X^{***}}`$, and $`\varepsilon>0`$. We use the principle of local reflexivity (J. Lindenstrauss, H. P. Rosenthal) twice. For $`X^{***}=(X^*)^{**}`$: there is a linear map $`S`$ from the span of the $`y_i`$ into $`X^*`$ with $`\|S\|\le1+\varepsilon`$ and $`\langle f_i,Sy_j\rangle=\langle f_i,y_j\rangle`$ for all $`i,j`$. So the $`y_i':=(1+\varepsilon)^{-1}Sy_i`$ satisfy (0.3). For $`X^{**}`$: there is a linear map $`S'`$ from the span of the $`f_i`$ into $`X`$ with $`\|S'\|\le1+\varepsilon`$ and $`\langle S'f_i,y_j'\rangle=\langle f_i,y'_j\rangle`$. As (0.2) is a condition on the norms of signed sums, the $`f_i':=(1+\varepsilon)^{-1}S'f_i`$ satisfy it. And $`\langle f_i',y_i'\rangle\ge(1+\varepsilon)^{-2}\delta`$.

(b) Let $`f_i\in B_Z`$, $`y_i\in B_{Z^*}`$. The $`f_i`$, as elements of $`X`$, and the functionals $`\Gamma^{-1}y_i\circ\sigma_m\in B_{X^*}`$ satisfy (0.2) and (0.3), and $`\langle\sigma_mf_i,y_i\rangle\to\langle f_i,y_i\rangle`$ for $`m\to\infty`$; there are only finitely many $`i`$.

(c) For every $`i`$ there is $`j`$ with $`|\langle b_ja_jf_i,y_i\rangle|\ge\frac\delta M`$; so for every $`k`$ there is $`j(k)`$ such that this holds with $`j=j(k)`$ for all $`i`$ in a set $`ℐ_k'\subsetℐ_k`$ with $`\pi_k(ℐ'_k)\ge\frac1M`$. For $`i\inℐ_k'`$ let $`f_i''=\pm\Gamma^{-1}a_{j(k)}f_i`$, $`y_i''=\Gamma^{-1}b_{j(k)}^*y_i`$, with the sign for which $`\langle f_i'',y_i''\rangle\ge\delta/(M\Gamma^2)`$. With the probabilities $`\pi_k(\,\cdot\,|ℐ_k')`$ (0.2) holds with $`M\eta_k`$. As $`\sum_{k\in K}c_ky''_{i_k}=\Gamma^{-1}\sum_jb_j^*\sum_{k\in K,\,j(k)=j}c_ky_{i_k}`$, (0.3) holds with $`M\varepsilon_0`$. $`\square`$

*Proof of Theorem Q and of Corollary Q from Theorem Q′.* Let $`Y=\mathrm{Lip}_0(ℝ^2)`$. We say that a Banach space $`X`$ is *free of systems* if for every $`\delta\in(0,1]`$ there are $`𝜼,\varepsilon_0`$ such that $`X`$ contains no $`(\delta,𝜼,\varepsilon_0)`$-system. By Lemma 0.1 such a space has the DPP. $`Y`$ is free of systems by Theorem Q′. By Lemma 0.2 this property passes from $`X`$ to $`X^{**}`$, hence to all duals of even order; from $`X`$ to $`Z`$ in the situation of Lemma 0.2(b); and, for arbitrary Banach spaces $`X,Y`$, from $`Y`$ to $`X`$ in the situation of Lemma 0.2(c). If $`X`$ is free of systems, then all duals of even order have the DPP, and then also those of odd order, because the DPP of $`X^*`$ implies that of $`X`$: if $`(x_n)`$ and $`(x_n^*)`$ are weakly null in $`X`$ and $`X^*`$, then $`(x_n)`$ is weakly null in $`X^{**}`$, too. So it remains to show that $`\mathrm{Lip}_0(N)`$, $`W^{1,\infty}(M)`$, $`C^{(1)}(M)`$, where $`M`$ is a surface as in (b), for example $`M=𝕋^2`$, and the spaces in (c) are free of systems.

*The spaces $`\mathrm{Lip}_0(N)`$.* Isomorphisms preserve the property. We may assume that $`N`$ is closed and that $`0\in N`$ is the base point. By Lemma 0.2(c), with one operator $`a_1`$, it suffices to find a linear bounded operator $`𝖤:\mathrm{Lip}_0(N)\to\mathrm{Lip}_0(ℝ^2)`$ with $`𝖤f|_N=f`$; for $`b_1`$ we take the restriction. This is Whitney's extension operator: let $`d(x)=\mathrm{dist}(x,N)`$. As in the proof of Lemma S2 (for $`ℝ^2`$ in the place of $`I\timesℝ`$ and with the Euclidean norm) there are functions $`\varphi_a:ℝ^2\setminus N\to[0,1]`$, $`a=1,2,\dots`$, and points $`z_a\in N`$ with $`\sum_a\varphi_a=1`$, locally finite, such that $`|x-z_a|\le3d(x)`$ if $`\varphi_a(x)>0`$, and $`\sum_a|\varphi_a(x)-\varphi_a(x')|\le C|x-x'|/d(x)`$. Let $`𝖤f=f`$ on $`N`$ and $`𝖤f(x)=\sum_a\varphi_a(x)f(z_a)`$ for $`x\notin N`$, and let $`\mathrm{Lip}(f)\le1`$. Then $`|𝖤f(x)-f(z)|\le|x-z|+3d(x)`$ for $`x\notin N`$, $`z\in N`$; this is at most $`4|x-z|`$. Let $`x,x'\notin N`$, and let $`z\in N`$ be a point with $`|x-z|=d(x)`$. If $`|x-x'|\ge\frac14d(x)`$, then $`|𝖤f(x)-𝖤f(x')|\le4|x-z|+4|x'-z|\le C|x-x'|`$. If $`|x-x'|<\frac14d(x)`$, then $`|𝖤f(x)-𝖤f(x')|=|\sum_a(\varphi_a(x)-\varphi_a(x'))(f(z_a)-f(z))|\le C\frac{|x-x'|}{d(x)}\cdot Cd(x)`$, because $`|z_a-z|\le Cd(x)`$ for all $`a`$ which occur. So $`𝖤`$ is bounded. (It is known that $`\mathrm{Lip}_0(N)`$ is isomorphic to a complemented subspace of $`\mathrm{Lip}_0(ℝ^2)`$: L. Candido, M. Cúth, M. Doucha, *Isomorphisms between spaces of Lipschitz functions*, J. Funct. Anal. 277 (2019), 2697–2727, arXiv:1809.09957v2, Proposition 1.8. We give the proof.)

*The spaces $`W^{1,\infty}(M)`$ and $`C^{(1)}(M)`$.* $`W^{1,\infty}(M)`$ is the space of the Lipschitz functions on $`M`$ (for a Riemannian metric), with the norm $`\sup|f|+\mathrm{ess\,sup}\,|\nabla f|`$, and $`C^{(1)}(M)`$ is the closed subspace of the functions which have, in charts, continuous first derivatives up to the boundary. Let $`(\chi_j)_{j\le M_1}`$ be a smooth partition of unity on $`M`$, such that $`\mathrm{supp}\,\chi_j`$ lies in the domain $`𝖵_j`$ of a chart $`\psi_j:𝖵_j\to𝖱_j`$, where $`𝖱_j=ℝ^2`$ or $`𝖱_j=\{(x_1,x_2):x_2\ge0\}`$ and $`\psi_j(𝖵_j)`$ is open in $`𝖱_j`$; after a translation parallel to the $`x_1`$-axis $`0\notin\psi_j(\mathrm{supp}\,\chi_j)`$. Let $`\tilde\chi_j`$ be smooth with compact support in $`𝖵_j`$ and $`\tilde\chi_j=1`$ on $`\mathrm{supp}\,\chi_j`$. For a function $`g`$ on $`𝖱_j`$ let $`𝖤_jg=g`$ if $`𝖱_j=ℝ^2`$, and in the other case $`𝖤_jg(x_1,x_2)=g(x_1,x_2)`$ and $`𝖤_jg(x_1,-x_2)=4g(x_1,\frac12x_2)-3g(x_1,x_2)`$ for $`x_2\ge0`$. $`𝖤_j`$ maps Lipschitz functions to Lipschitz functions and $`C^1`$-functions to $`C^1`$-functions (at $`x_2=0`$ the values and the first derivatives fit together: $`4-3=1`$, $`-(\frac42-3)=1`$). Let
```math
a_jf=𝖤_j\bigl[(\chi_jf)\circ\psi_j^{-1}\bigr],\qquad b_jg=\tilde\chi_j\cdot(g\circ\psi_j)\ \text{on }𝖵_j,\qquad b_jg=0\ \text{elsewhere};
```
$`(\chi_jf)\circ\psi_j^{-1}`$ is extended by 0. $`a_jf`$ has compact support and vanishes near $`0`$. So $`a_j:W^{1,\infty}(M)\to Y`$ and $`b_j:Y\to W^{1,\infty}(M)`$ are bounded, and $`\sum_jb_ja_jf=\sum_j\tilde\chi_j\chi_jf=f`$. By Lemma 0.2(c) $`W^{1,\infty}(M)`$ is free of systems. Let $`\phi_m`$ be smooth probability densities on $`ℝ^2`$, supported in the discs of radius $`\frac1m`$, and $`\sigma_mf=\sum_jb_j(\phi_m*a_jf)`$, $`m\ge m_0`$ (for large $`m`$ the functions $`\phi_m*a_jf`$ vanish at $`0`$). $`\phi_m*a_jf`$ is smooth and its Lipschitz constant is at most that of $`a_jf`$; so the $`\sigma_m`$ are uniformly bounded operators from $`W^{1,\infty}(M)`$ into $`C^{(1)}(M)`$. If $`f\in C^{(1)}(M)`$, then $`a_jf`$ is a $`C^1`$-function with compact support, $`\phi_m*a_jf\to a_jf`$ together with the first derivatives uniformly, and $`\sigma_mf\to\sum_jb_ja_jf=f`$ in $`C^{(1)}(M)`$. By Lemma 0.2(b) $`C^{(1)}(M)`$ is free of systems.

*Vector fields.* Let $`v=(v_1,v_2)`$ be bounded on $`𝕋^2`$, $`\mathrm{div}\,v=0`$, and let $`\bar v`$ be its mean. The field $`(v_2-\bar v_2,-(v_1-\bar v_1))`$ has mean $`0`$ and is curl-free; so it is $`\nabla f`$ with a function $`f\in W^{1,\infty}(𝕋^2)`$, which is unique if $`\int f=0`$. If $`v`$ is continuous, then $`f\in C^{(1)}(𝕋^2)`$. So the two spaces in (c) are isomorphic to $`ℝ^2\oplus\{f\in X:\int f=0\}`$, $`X=W^{1,\infty}(𝕋^2)`$ or $`X=C^{(1)}(𝕋^2)`$, and this is a complemented subspace of $`X\oplus X\oplus X`$, because $`X`$ contains the constants. By (c) of Lemma 0.2 (with $`M=3`$ and $`M=1`$) they are free of systems. $`\square`$

**0.3. Idea of the proof of Theorem Q′.** Suppose that there are systems for all $`𝜼,\varepsilon_0`$. We choose labels $`i_1,\dots,i_q`$ at random, one from each of the $`q`$ groups. By (0.2) every functional sees every single function $`f_{i_k}`$ with a small probability only, and by (0.3) the norm of $`\sum c_ky_{i_k}`$ is small for *every* choice. So $`\sum c_ky_{i_k}`$ is almost a sum of closed curves, and it suffices to construct for typical $`J=(i_1,\dots,i_q)`$ a function $`𝖴_J`$ on these curves which has a bounded Lipschitz constant and which has, on the part that belongs to the label $`i_k`$, almost the derivative of $`f_{i_k}`$ (Section 1). For this one replaces the curves by strands which do not depend on $`J`$, and organizes them by lengths and directions as in [P] (Sections 2, 3). In a square which is small compared with the lengths of the strands that cross it, and in which all strands are nearly parallel, the law of [G] gives $`𝖴_J=\sum_kf_{i_k}+W_J`$, where $`W_J`$ is almost constant along most strands. In [BOX] every label has the probability $`𝗇/𝖭`$, and the errors are at most $`C'𝖭^{-𝖺}`$ with an arbitrary exponent $`𝖺`$; so one can afford to divide by this probability. Here the probability of a single label is arbitrarily small compared with all other quantities. The strands which belong to the label $`i_k`$ may be just those along which $`W_J`$ is bad, given $`i_k`$. The new step is Theorem S: along these strands one uses the law $`W_{J\setminus k}`$ without the label $`k`$, for which they are typical, and corrects it by an interpolation of $`W_J-W_{J\setminus k}`$ from the nearest strands which are not exceptional for $`i_k`$. By Bessel's inequality a given strand is exceptional for at most one label of $`J`$, with high probability and for every number $`q`$ of labels; and a strand which is exceptional for one label of $`J`$ is not exceptional for the others, so it can serve them as a reference strand. So all these functions fit together (Sections 4 to 6).

## 1. Reduction to strands

**1.1. Labels.** Let $`\delta`$ be given, let $`𝜼,\varepsilon_0`$ be the numbers chosen in 1.4, and suppose that there is a $`(\delta,𝜼,\varepsilon_0)`$-system in $`\mathrm{Lip}_0(ℝ^2)`$. We omit the $`k`$ with $`c_k=0`$; the remaining groups keep their numbers $`\eta_k`$. By local reflexivity, applied to the Lipschitz-free space, whose dual space is $`\mathrm{Lip}_0(ℝ^2)`$, and by approximation (only finitely many elements and conditions occur) we may assume that the $`y_i`$ are finitely supported measures of total mass 0, if we replace (0.1) and (0.3) by
```math
\langle f_i,y_i\rangle\ge\tfrac\delta2,\qquad\Bigl\|\sum_{k\in K}c_ky_{i_k}\Bigr\|\le2\varepsilon_0\quad\text{for all }K\text{ and all }(i_1,\dots,i_q).\qquad(1.0)
```
By the theorem of Kantorovich and Rubinstein (optimal transport)
```math
y_i=\sum_{\sigma\in\Sigma_i}\pi_i(\sigma)(\delta_{q_\sigma}-\delta_{p_\sigma}),\qquad\pi_i(\sigma)>0,\qquad\sum_{\sigma\in\Sigma_i}\pi_i(\sigma)|q_\sigma-p_\sigma|\le1 .
```
$`𝒟_i`$ is the disjoint union of the segments $`[p_\sigma,q_\sigma]`$, $`\sigma\in\Sigma_i`$, and $`v_i`$ is the measure on $`𝒟_i`$ which is $`\pi_i(\sigma)`$ times the length on the segment of $`\sigma`$; $`v_i(𝒟_i)\le1`$.

Let $`0\notin\bigcupℐ_k`$, $`f_0:=0`$, $`y_0:=0`$. Let $`i_1,\dots,i_q`$ be independent, $`i_k\inℐ_k\cup\{0\}`$, $`ℙ(i_k=0)=\frac12`$, $`ℙ(i_k=i)=\frac12\pi_k(i)`$ for $`i\inℐ_k`$; $`J=(i_1,\dots,i_q)`$. If $`i_k=0`$, we say that the label $`k`$ is *switched off*. Let
```math
f_J=\sum_{k\le q}f_{i_k},\qquad y^J=\sum_{k\le q}c_ky_{i_k},\qquadℙ^{k,i}=ℙ(\,\cdot\,|\,i_k=i)\quad(i\inℐ_k\cup\{0\}).
```
So $`\|y^J\|\le2\varepsilon_0`$ for *every* $`J`$ by (1.0), and $`𝔼|\langle f_{i_k},u\rangle|\le\eta_k`$ for all $`u`$ in the unit ball of $`\mathrm{Lip}_0(ℝ^2)^*`$ and all $`k`$ by (0.2).

**1.2. Closed curves.** Let $`0<\varepsilon'\le\frac18`$, $`0<\varkappa<1`$, $`h_0>0`$, $`\varepsilon_0\le\frac14`$. For fixed $`J`$ we write $`-y^J=\sum_\tau\kappa_J(\tau)(\delta_{q_\tau}-\delta_{p_\tau})`$ with $`\sum_\tau\kappa_J(\tau)|q_\tau-p_\tau|\le2\varepsilon_0`$. The directed edges $`\sigma\in\Sigma_{i_k}`$, $`k\le q`$, with the weights $`c_k\pi_{i_k}(\sigma)`$ and the label $`i_k`$, and the edges $`\tau`$ with the weights $`\kappa_J(\tau)`$ and the label $`\mu`$, form a finite directed multigraph with the same total weight of incoming and outgoing edges at every vertex. As in [R], Section 3, it is a sum of simple directed cycles with positive weights (for every $`J`$ we fix one such decomposition; it does not depend on $`h_0`$); their weighted total length is at most $`1+2\varepsilon_0\le\frac32`$. [R], Lemma 1, applied to every cycle, gives a finite set $`𝒞_J`$ of chains with weights $`w_J>0`$, whose arcs are $`(\varepsilon',h_0)`$-chord-arc. The set of the arcs is $`𝒜_J`$; every arc $`A`$ has a label function $`\lambda_A:[0,|A|]\to\{i_1,\dots,i_q\}\cup\{\mu\}`$, and for almost all $`s`$ with $`\lambda_A(s)=i\inℐ_k`$ there is a point $`z_A(s)\in𝒟_i`$ with the position $`A(s)`$, such that $`A'(s)`$ is the direction of the segment of $`z_A(s)`$. The weight of an edge is the sum of the weights of the cycles through it. By [R], Lemma 1(ii), the chains which belong to a cycle cover it exactly once; in addition they contain segments whose total length is at most $`2\varepsilon'`$ times the length of the cycle, and by [R], Lemma 1(iii), the sum of their gaps has the same bound. The label $`\mu`$ belongs to the edges $`\tau`$ and to the additional segments. As $`\frac32+2\varepsilon'\cdot\frac32\le2`$, we get
```math
\sum_{A\in𝒜_J}w_J(A)\int_{\lambda_A(s)=i_k}\varphi(z_A(s))\,ds=c_k\int\varphi\,dv_{i_k}\qquad(i_k\ne0),\qquad(1.1)
```
```math
\sum_Aw_J(A)\,|\{\lambda_A=\mu\}|\le2\varepsilon_0+3\varepsilon',\qquad\sum_Aw_J(A)|A|\le2,\qquad\sum_{𝒞\in𝒞_J}w_J(𝒞)\mathrm{gap}(𝒞)\le3\varepsilon'.\qquad(1.2)
```

**1.3. Strands.** For almost all $`z\in𝒟_i`$, $`i\inℐ_k`$, and all $`J`$ with $`i_k=i`$ let $`\omega_{J,z}`$ be the probability on $`\{(A,s):A\in𝒜_J,z_A(s)=z\}`$ which is proportional to $`w_J(A)`$, $`F_z(R)=𝔼^{k,i}\omega_{J,z}\{|A|\ge R\}`$, and $`r^*(z)=\max\{R:F_z(R)\ge\varkappa\}`$. So under $`ℙ^{k,i}`$ the arc of $`J`$ through $`z`$ is longer than $`r^*(z)`$ with probability at most $`\varkappa`$ (in the mean with respect to $`\omega_{J,z}`$). Let $`𝒜=\bigsqcup_J𝒜_J`$, $`\Lambda(A)=ℙ(J)w_J(A)`$ for $`A\in𝒜_J`$; so
```math
\sum_{A\in𝒜}\Lambda(A)|A|\le2 .\qquad(1.3)
```
Let $`𝒵`$ be the set of all $`\zeta=(A,s)`$, $`A\in𝒜`$, with $`\lambda_A(s)\ne\mu`$, $`|A|\ge r^*(z_A(s))`$, with the measure $`\lambda=\Lambda\otimes ds`$; $`x(\zeta)=A(s)`$, $`|\zeta|=|A|`$, $`z(\zeta)=z_A(s)`$, and the *own label* $`l(\zeta)=(k,i)`$ if $`\lambda_A(s)=i\inℐ_k`$. *These objects do not depend on the random* $`J`$, which is used from now on. For almost every $`z\in𝒟_i`$ let $`\varpi_z`$ be the probability on $`\{\zeta\in𝒵:z(\zeta)=z\}`$ which gives $`(A,s)`$ a weight proportional to $`\Lambda(A)`$.

**Lemma 1.1.** *If $`g_J\ge0`$ are measurable functions on $`𝒵`$, then*
```math
𝔼\sum_{k:\,i_k\ne0}c_k\int\Bigl(\int g_J\,d\varpi_z\Bigr)dv_{i_k}(z)\le\frac1\varkappa\int_{𝒵}𝔼^{l(\zeta)}[g_J(\zeta)]\,d\lambda(\zeta).
```
*Proof.* Let $`i\inℐ_k`$, and let $`z`$ lie on the segment of $`\sigma\in\Sigma_i`$. By (1.1) the total weight $`w_J`$ of the arcs of $`J`$ through $`z`$ is $`c_k\pi_i(\sigma)`$ for every $`J`$ with $`i_k=i`$. So the sum of the $`\Lambda(A)`$ over all $`(A,s)\in𝒵`$ with $`z_A(s)=z`$ is $`\sum_{J:i_k=i}ℙ(J)c_k\pi_i(\sigma)\omega_{J,z}\{|A|\ge r^*(z)\}=ℙ(i_k=i)c_k\pi_i(\sigma)F_z(r^*(z))\ge\varkappa\,ℙ(i_k=i)c_k\pi_i(\sigma)`$. Therefore for every measurable $`g\ge0`$
```math
c_k\,ℙ(i_k=i)\int\Bigl(\int g\,d\varpi_z\Bigr)dv_i(z)\le\frac1\varkappa\int_{\{l(\zeta)=(k,i)\}}g\,d\lambda .
```
Put $`g=𝔼^{k,i}g_J`$, and sum over all $`(k,i)`$. $`\square`$

The factors $`c_k`$ and $`ℙ(i_k=i)`$, which may be very small, stand on both sides and cancel; so nothing is lost. On the right side we have the expectation *under the condition* that the own label of $`\zeta`$ occurs in $`J`$. The price is that all estimates below have to be proved under $`ℙ^{k,i}`$, $`(k,i)=l(\zeta)`$. We shall prove them for every strand point and *every* $`(k,i)`$.

**Proposition 1.2.** *Let $`A_0\ge1`$, $`\varepsilon'\le\frac\delta{400A_0}`$, $`\varepsilon_0\le\frac\delta{128A_0}`$, $`\varkappa\le\frac\delta{128A_0}`$, $`\beta_0\le\frac{\varkappa\delta}{256A_0}`$. It is impossible that for some $`h_0>0`$ and for every $`J`$ there are a measurable set $`𝖦_J\subset𝒵`$ and a function $`𝖴_J:𝖦_J\toℝ`$ with*

(P1) *$`|𝖴_J(\zeta)-𝖴_J(\zeta')|\le A_0|x(\zeta)-x(\zeta')|`$ for $`\zeta,\zeta'\in𝖦_J`$ with $`|x(\zeta)-x(\zeta')|\le4\min(|\zeta|,|\zeta'|)`$;*

(P2) *$`\int_{𝒵}𝔼^{l(\zeta)}\bigl[𝟏_{𝖦_J}(\zeta)\,|\partial𝖴_J(\zeta)-(f_i\circ A)'(s)|\bigr]d\lambda(\zeta)\le\beta_0`$, where $`\zeta=(A,s)`$, $`l(\zeta)=(k,i)`$, and $`\partial𝖴_J(\zeta)`$ is the derivative of $`𝖴_J(A,\cdot)`$ at $`s`$ relative to $`\{s':(A,s')\in𝖦_J\}`$ (it exists almost everywhere on $`𝖦_J`$ by (P1));*

(P3) *$`\int_{𝒵}ℙ^{l(\zeta)}(\zeta\notin𝖦_J)\,d\lambda(\zeta)\le\beta_0`$.*

*Proof.* We follow [P], Proposition 1.1, and [R], Proposition 4. Let $`𝒞\in𝒞_J`$, and let $`G_{𝒞}`$ be the set of the points $`(A,s)`$ of $`𝒞`$ with $`\lambda_A(s)\ne\mu`$, $`|A|\le r^*(z)`$, $`z=z_A(s)`$, and $`\varpi_z(𝖦_J)\ge\frac12`$. For such a point let $`\Psi_{𝒞}(A,s)=𝖴_J(\zeta)`$ with some $`\zeta\in𝖦_J`$, $`z(\zeta)=z`$; by (P1) with $`x(\zeta)=x(\zeta')`$ this does not depend on $`\zeta`$. The arcs of a chain have the same length $`\rho`$, and two points of the chain have a distance at most $`4\rho`$ ([R], Lemma 1(iv)). As $`|\zeta|\ge r^*(z)\ge\rho`$, (P1) shows that $`\Psi_{𝒞}`$ is $`A_0`$-Lipschitz with respect to the positions; let $`\tilde\Psi_{𝒞}`$ be an $`A_0`$-Lipschitz extension to $`ℝ^2`$. For almost every point $`(A,s)`$ of $`G_{𝒞}`$ the derivative of $`\Psi_{𝒞}`$ along $`A`$ relative to $`G_{𝒞}`$ is $`\partial𝖴_J(\zeta)`$, for every $`\zeta=(A_\zeta,s_\zeta)\in𝖦_J`$ with $`z(\zeta)=z`$: $`A`$ and $`A_\zeta`$ run through the same segment near $`z`$; there are only finitely many arcs, so for almost all $`z`$ the parameters $`s`$ and $`s_\zeta`$ are points of density of $`\{s':(A,s')\in G_{𝒞}\}`$ and of $`\{s':(A_\zeta,s')\in𝖦_J\}`$, and both derivatives are limits along common points. The derivative agrees with $`(\tilde\Psi_{𝒞}\circ A)'(s)`$. In a chain the sum of the increments of $`\tilde\Psi_{𝒞}`$ along the arcs is at most $`A_0`$ times the gap. So by (1.2)
```math
\Bigl|\sum_{𝒞}w_J(𝒞)\sum_{A\in𝒞}\int_{\lambda_A\ne\mu}(\tilde\Psi_{𝒞}\circ A)'ds\Bigr|\le3A_0\varepsilon'+A_0(2\varepsilon_0+3\varepsilon').
```
By (1.1) and (1.0) $`𝔼\sum_Aw_J(A)\int_{\lambda_A\ne\mu}(f_{\lambda_A(s)}\circ A)'ds=𝔼\sum_kc_k\langle f_{i_k},y_{i_k}\rangle\ge\frac\delta4`$, since $`ℙ(i_k\ne0)=\frac12`$. On $`G_{𝒞}`$ the difference of the integrands is at most $`2\int𝟏_{𝖦_J}(\zeta)|\partial𝖴_J(\zeta)-(f_{\lambda_A(s)}\circ A)'(s)|d\varpi_z(\zeta)`$, and by (1.1), Lemma 1.1 and (P2) the contribution of these points is in the mean at most $`\frac{2\beta_0}\varkappa\le\frac\delta{128A_0}`$. Off $`G_{𝒞}`$ the difference is at most $`A_0+1\le2A_0`$; by the definition of $`r^*`$, (1.1), Lemma 1.1 and (P3) the mean of the weighted length of these points with $`\lambda_A\ne\mu`$ is at most $`\varkappa+\frac{2\beta_0}\varkappa\le\frac\delta{64A_0}`$. Altogether $`\frac\delta4\le A_0(2\varepsilon_0+6\varepsilon')+\frac\delta{128}+\frac\delta{32}\le\frac\delta{64}+\frac{6\delta}{400}+\frac\delta{128}+\frac\delta{32}<\frac\delta4`$, a contradiction. $`\square`$

**1.4. Parameters.** We fix, in this order, each one depending on the preceding ones and on $`\delta`$ only:

1. *Absolute constants.* $`\bar A`$ ([G], Proposition G, for $`𝗌=1`$, $`f_*=0`$); $`\hat A=C_*(\bar A+1)`$ (Theorem S; we assume $`\hat A\ge1`$); $`A_2:=12\hat A+31`$ (Proposition 5.2); $`A_3:=90\hat A+3`$ (Lemma 6.1); $`A_0:=A_2+12A_3+2`$; $`K_2:=100`$; $`c_D:=\frac1{100K_2}`$.
2. $`\varepsilon':=\frac\delta{400A_0}`$, $`\varepsilon_0:=\frac\delta{128A_0}`$, $`\varkappa:=\frac\delta{128A_0}`$, $`\beta_0:=\frac{\varkappa\delta}{256A_0}`$ (as in Proposition 1.2).
3. $`\theta_0:=\min\bigl(\frac1{100},\frac{\beta_0}{100\hat A}\bigr)`$, $`\beta_5:=\frac{\theta_0\varepsilon'}{100}`$, $`\beta:=c_0\beta_0`$, where $`c_0>0`$ is a small absolute constant.
4. $`K_A`$ (large); $`\tau`$ (small); $`C_0`$ (large, Lemma 2.1); $`\beta_1`$ (small); $`K_0`$ (large, Lemma 2.1); $`\theta`$ (small); $`K_3:=\frac{100}\theta`$, $`K_4:=\frac{10}\theta`$, $`K_6:=\frac{100K_3}\theta`$; $`\epsilon_2`$ (small); $`m_0`$ (large, 6.1); $`K_7`$, $`K_8`$ (large, 6.2); $`\epsilon`$ (small); $`c_\sigma:=\frac\epsilon{2K_2}`$; $`K_9`$ (large, Case I.2 of Proposition 5.2).
5. $`\eta`$, $`\kappa`$ (small); $`\theta_3:=\frac1{10K_7}`$ (for Lemma 6.1; in Lemma 5.1 (S5) is used with the number 1 in its place); $`\eta_S:=c\,\theta_0\eta`$ with an absolute $`c>0`$, so small that (S4) and (S5) hold with $`\frac\eta8`$ in the place of $`\eta`$.
6. $`\nu_4`$ (small); $`\nu_2`$ (small); $`\nu_3\le\frac12\nu_2`$ (small).
7. The sequence $`𝜼=(\eta_k)`$, so small that $`\bar\eta:=\sum_k\eta_k^{1/2}`$ is small; in particular $`\bar\eta\le1`$.

Then the system is given, and with it $`q`$, the $`\pi_k`$, the $`c_k`$ and all functions and measures; at the end $`h_0`$ is chosen (Lemma 2.1). $`C,c>0`$ are absolute constants; $`C'`$ are constants which depend only on $`\delta`$ and on the parameters in 1–4. *No constant depends on $`q`$, $`c_k`$, $`\pi_k`$, on the $`\eta_k`$, on the system, or on $`h_0`$.* 

Let the parameters in 1–5 and $`\nu_4`$ be fixed. A quantity is called *negligible* if for every $`\varrho>0`$ it is at most $`\varrho`$ for all sufficiently small $`\nu_2`$, all $`\nu_3`$ which are sufficiently small for the given $`\nu_2`$, and all $`𝜼`$ for which $`\bar\eta`$ is sufficiently small for the given $`\nu_2,\nu_3`$. $`\nu`$ denotes negligible quantities, not always the same; examples are $`\nu_2+\nu_3\nu_2^{-2}`$, $`\bar\eta/\eta`$ and $`\frac1{\nu_3\nu_4}\bigl(\frac{\varepsilon_*}{\eta_S^2}+\frac1\kappa\sum_k\eta_k\bigr)`$. Only finitely many of them occur, and their number depends only on the parameters in 1–5; so all of them can be made small at the same time.

*The inequalities for the parameters which are used.*

| Parameter | Condition | Used in |
|---|---|---|
| $`K_A,\tau,\beta_1,K_0`$ | $`K_A\ge\frac{128}{\varepsilon'}+\frac C\beta`$, $`12\tau K_A\le\frac{\theta_0\varepsilon'\beta_5}{800}`$, $`\beta_1\le\frac{c\beta}{K_A}`$, $`K_0=2^{C_0+2}K_A/\beta_1`$ | Lemma 2.1, (2.2) |
| $`\theta`$ | $`C_0\theta\le c_0\beta_0`$ | (P3) |
| $`\epsilon_2`$ | $`\frac1{\epsilon_2}\ge\frac{3000K_6}{c_D\theta_0\varepsilon'}`$ (so $`\frac1{\epsilon_2}\ge2000K_6`$) | Cases I.2, III; preparation of Cases II, III |
| $`K_7,K_8,\epsilon`$ | (6.2); $`\epsilon\le\min(\frac1{50},\frac1{K_3},\frac1{100K_0K_7})`$; $`\epsilon\epsilon_2\le\frac\theta{600K_3}`$ | (5.2), (6.4), Section 6 |
| $`K_9`$ | $`K_9\ge\frac{4000K_4}{\epsilon c_D\theta_0\varepsilon'}`$ | Case I.2 |
| $`\kappa`$ | $`\kappa\le\frac1{1000K_9}`$, $`\kappa\le\frac{c\,c_D\theta_0\varepsilon'}{K_6}`$ | Section 5 |
| $`\eta`$ | $`\eta\le\min(\frac1{100K_6},\frac1{100K_8})`$ | Sections 5, 6 |
| $`\nu_4`$ | $`\nu_4\le\frac{c_0\beta_0}{C_0}`$ | (P3) |
| negligible quantities | $`\nu\le\frac{c_0\beta_0}{C_0+m_0}`$ | (P2), (P3) |

The other inequalities which are used follow from these and from the items 1 to 7; a list is in Section 6 of `AUDIT-DUNFORD-PETTIS-PLANE-4.md`. The number $`\frac{128}{\varepsilon'}`$ in the condition on $`K_A`$ comes from [P], Lemma 2.3, which is not used here; what is needed is $`K_A\ge8`$ (in Lemma 2.3 of this text) and $`K_A\ge\frac C\beta`$.

---

Next part: [`NOTE-DUNFORD-PETTIS-PLANE-2.md`](NOTE-DUNFORD-PETTIS-PLANE-2.md) (Section S).
