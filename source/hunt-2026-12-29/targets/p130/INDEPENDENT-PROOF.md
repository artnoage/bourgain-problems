*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build) that was given only the statement of the claim (Theorem 1 of `RESULT.md` for couplings of degree at least four, that is r = 1, and for the actions ⟨j⟩<sup>−M</sup>, M > d; the other sequences of actions of that theorem are not treated) and the open literature. It did not see `RESULT.md`, and its method is different: the final frequencies are the parameters, the iteration is organised by trees with coefficients that do not depend on the frequencies, and Proposition 4.2 bounds the products of the small divisors along all trees at once. The coordinating AI agent read the text line by line, Appendix A included, and found no gap. Two other AI agents, who had no part in writing the text, audited it on 31 December 2026, each of them a part: Sections 0 to 3 and 5 to 7 (`AUDIT-INDEPENDENT-PROOF-1.md`; verdict: VALID) and Section 4 and Appendix A (`AUDIT-INDEPENDENT-PROOF-2.md`; verdict: VALID). Corrected on 31 December 2026 after the audit (`AUDIT-INDEPENDENT-PROOF-1.md`): a sentence on the union bound (Section 0), a credit in 7.4 and the description of a computer check in 7.5 (b) were made more exact. Corrected on 31 December 2026 after the audit (`AUDIT-INDEPENDENT-PROOF-2.md`): Section 7.6 was added (the rate for M close to d, a fixed system with small actions, Fourier coefficients and analyticity in t); it was written by the second auditor and is not a part of the blind proof. Without its first two points the text is slightly weaker than Theorem 1 of the sheet for r = 1; as a second proof of that theorem the report calls it VALID WITH MINOR FIXES. The sentence on the scope here, the beginning of Appendix A and the list of textbook facts in 7.4 were made more exact. The proof of Theorem 1 is unchanged. sha256 of the audited version: 95de5f810a007f6e227995cb2fcb774319215baf3ef395ee9839288a4878f89f. It is unrefereed, and no human has checked it. The programs are in `checks/independent-proof`. sha256 of the original file: 118b56c1cec21d7bb0b58de3d7f569866b4c526027ad7875f0439df5f0cb0bc7; apart from the corrections after the audits only a few phrases about the order that the agent was given are changed here.*

*Display version of 31 December 2026: simple formulas are written as plain text, because GitHub renders only a limited number of formulas per page. Apart from the corrections after the audits the content is unchanged.*

# Invariant tori of full dimension with polynomially decaying actions for random lattice oscillators: the claim is true for every M > d

(proof written from the statement alone, 30 December 2026)

## 0. Result

**Setting.** d ≥ 1, J = ℤ<sup>d</sup>; |·| is the Euclidean norm (any norm with |j| ≥ 1 for $`j\inℤ^d\setminus\{0\}`$ can be used);
$`\langle x\rangle:=\max(1,|x|)`$; R ≥ 1, D ≥ 4; $`𝕋=ℝ/2\piℤ`$. The v<sub>j</sub> (j ∈ J) are independent and uniform on [0,1]; P<sub>x</sub> (x ∈ J) is a real
valued polynomial in $`z_k,\bar z_k`$, |k−x| ≤ R, all of whose monomials have degree between 4 and D and coefficients of modulus ≤ 1. The system is
```math
i\dot z_j=v_jz_j+\varepsilon\,\frac{\partial P}{\partial\bar z_j},\qquad j\in J,\qquad P=\sum_xP_x .\qquad(0.1)
```
(For each j only the finitely many x with |x−j| ≤ R contribute.) No gauge invariance is assumed.

**Theorem 1.** Let M > d. There are ε<sub>0</sub> > 0, C < ∞ and a function p(ε) → 0 (ε → 0), all depending only on (d,R,D,M), such that for every
family (P<sub>x</sub>) as above and every 0 < ε ≤ ε<sub>0</sub> there is a Borel set $`𝒱\subset[0,1]^J`$ with $`ℙ(v\in𝒱)\ge1-p(\varepsilon)`$ and the
following property. (One can take $`p(\varepsilon)=C\varepsilon^\kappa`$, $`\kappa=\min\{\frac1{20},\frac{M-d}{10}\}`$; by 7.6(a) even $`p(\varepsilon)=C\varepsilon^{1/20}`$ for every M > d.) For every v ∈ 𝒱 there are $`\omega\in[0,1]^J`$ and a continuous injective map $`K:𝕋^J\toℂ^J`$ (product topologies) with

1. for every θ ∈ 𝕋<sup>J</sup> the curve $`t\mapsto K(\theta+t\omega)`$ is a solution of (0.1);
2. ⟨k,ω⟩ ≠ 0 for every finitely supported $`k\inℤ^J\setminus\{0\}`$;
3. $`|\omega_j-v_j|\le C\varepsilon\langle j\rangle^{-M}`$ for all j;
4. $`|K_j(\theta)-\langle j\rangle^{-M/2}e^{-i\theta_j}|\le C\varepsilon^{1/2}\langle j\rangle^{-M/2}`$ for all j and θ; hence $`|K_j(\theta)|^2=\langle j\rangle^{-M}(1+O(\varepsilon^{1/2}))`$
   uniformly in j and θ.

This is the Claim that was to be proved or disproved, for all M > d, in all dimensions, without gauge invariance.

**Idea of the proof.** (a) The *final* frequency vector ω is the parameter: we look for v = ω+U(ω). Then all small divisors are ⟨k,ω⟩ with
one fixed ω, and the KAM scheme is an algebraic scheme for formal power series in ε, whose terms are indexed by trees: a tree has nodes (one for each factor
P<sub>x</sub>), edges (Poisson brackets) and "marked" connected subsets α of nodes, one for each small divisor ⟨k<sub>α</sub>,ω⟩. The KAM step number ν treats
the orders $`2^\nu\le n<2^{\nu+1}`$. The divisors are never estimated in the analytic part; the scheme gives bounds of the coefficients which are independent of ω
(Section 3). (b) A union bound gives $`|\langle k_\alpha,\omega\rangle|\ge\varepsilon^{\kappa}\langle x\rangle^{-d-\kappa}e^{-C|\alpha|}`$, and the factor $`e^{-C|\alpha|}`$ is really attained in an
infinite system. It costs a factor e<sup>C</sup> per node *in every dyadic scale*, i.e. a power ⟨x⟩<sup>C′</sup> at a node x. (Together with (4.6), by which only about log⟨x⟩ scales matter at a node x, this would give the claim for $`M>M_0(d,R,D)`$; see also Appendix A.)
For all M > d one has to show that bad divisors do not occur in many scales on top of each other. This is the probabilistic Proposition 4.2: with probability close to 1, for all trees at once,
the product of all factors $`e^{-C|\alpha|}`$ can be replaced by $`\prod_{\rm nodes}\varepsilon^{\kappa}\langle x(v)\rangle^{-\kappa}`$ with arbitrarily small κ. Its proof finds, inside a hypothetical bad tree, a large linearly
independent family of vectors k<sub>α</sub>, for which the events "⟨k<sub>α</sub>,ω⟩ is small" have at most the product probability. (c) The law of v = ω+U(ω) is compared with the uniform law by a
change of variables in finite volume (Section 6).

**Conventions.** C denotes constants ≥ 1 which depend only on (d,R,D,M) and may change from line to line; in Section 4 they depend only on (d,R,D) if nothing else is
said. Constants never depend on the family (P<sub>x</sub>), on the volume Λ, on the site, on the KAM step, on the scale, on ε or on ω.
log is the natural logarithm, $`\log^+=\max(\log,0)`$. $`B(x,s)=\{j\in J:|j-x|\le s\}`$, $`K_R=\#B(0,R)`$. e<sub>j</sub> is the j-th unit vector of ℤ<sup>J</sup>. For k ∈ ℤ<sup>J</sup> with finite
support $`|k|_1=\sum|k_j|`$. Note that ⟨x⟩ is 1-Lipschitz and
```math
\langle x\rangle\le(1+|x-x'|)\,\langle x'\rangle.\qquad(0.2)
```

## 1. Coordinates, finite volume, the algebra

**1.1 Amplitudes.** $`a_j:=\langle j\rangle^{-M/2}\in(0,1]`$. By (0.2), $`a_x^2\le(1+2R)^Ma_{x'}^2`$ if $`|x-x'|\le2R`$.

**1.2 Finite volume.** Let Λ ⊂ J be finite and $`\Lambda^\circ:=\{x\in J:B(x,R)\subset\Lambda\}`$. We consider first
$`H_\Lambda=\sum_{j\in\Lambda}v_j|z_j|^2+\varepsilon\sum_{x\in\Lambda^\circ}P_x`$. If $`B(j,R)\subset\Lambda^\circ`$, the equation $`i\dot z_j=\partial H_\Lambda/\partial\bar z_j`$ is the j-th equation of (0.1).

**1.3 Coordinates.** Put $`v_j=\omega_j+u_j`$ and, for |y<sub>j</sub>| < 1,
```math
z_j=a_j(1+y_j)^{1/2}e^{-i\theta_j},\qquad \bar z_j=a_j(1+y_j)^{1/2}e^{i\theta_j}.\qquad(1.1)
```
For functions f, g of $`\theta=(\theta_j)_{j\in\Lambda},y=(y_j)_{j\in\Lambda},u=(u_j)_{j\in\Lambda}`$ let
```math
\{f,g\}=\sum_{j\in\Lambda}a_j^{-2}\bigl(\partial_{\theta_j}f\,\partial_{y_j}g-\partial_{y_j}f\,\partial_{\theta_j}g\bigr).
```
This is a Poisson bracket (antisymmetric, Leibniz rule, Jacobi identity); functions of u alone are Casimir functions. For a polynomial H in z, z̄ one has, as an algebraic identity,
```math
\{z_j,H\}=-i\,\partial H/\partial\bar z_j .\qquad(1.2)
```
(With s = 1+y<sub>j</sub>: $`\partial_{\theta_j}z_j=-iz_j`$, $`\partial_{y_j}z_j=z_j/2s`$, $`\partial_{y_j}H=(z_jH_{z_j}+\bar z_jH_{\bar z_j})/2s`$, $`\partial_{\theta_j}H=-iz_jH_{z_j}+i\bar z_jH_{\bar z_j}`$, so
$`\{z_j,H\}=a_j^{-2}\frac{z_j}{2s}\bigl(-iz_jH_{z_j}-i\bar z_jH_{\bar z_j}+iz_jH_{z_j}-i\bar z_jH_{\bar z_j}\bigr)=-i\frac{|z_j|^2}{a_j^2s}H_{\bar z_j}`$.)

We treat the u<sub>j</sub> as variables of the same kind as the y<sub>j</sub>. "Degree" always means the total degree in (y,u). Let
```math
N=\sum_{j\in\Lambda}\omega_ja_j^2y_j,\qquad Q=\sum_{j\in\Lambda}u_ja_j^2y_j .
```
Then $`\sum_{j\in\Lambda}(\omega_j+u_j)|z_j|^2=N+Q+(\text{a function of }u)`$.

**1.4 The algebra.** Let 𝔅 = 𝔅<sub>Λ</sub> be the algebra of finite sums $`f=\sum_{k\inℤ^\Lambda}f_k(y,u)e^{i\langle k,\theta\rangle}`$, where $`f_k(y,u)=\sum_{m,q}f_{k,m,q}y^mu^q`$ is a
power series which is polynomial in u and has $`\sum_{m}|f_{k,m,q}|r^{|m|}<\infty`$ for all r < 1. It is closed under products, derivatives and brackets. 𝔅[[ζ]]
is the algebra of formal power series in one variable ζ with coefficients in 𝔅; at the end we put ζ = ε. We write f = O(ζ<sup>n</sup>) if the coefficients of
$`\zeta^0,\dots,\zeta^{n-1}`$ vanish. 𝒰 ⊂ 𝔅 is the space of functions of u alone, and f ≡ g means $`f-g\in𝒰[[\zeta]]`$.

Let $`b:J\to[1,\infty)`$ be a function with
```math
b_x\le\Gamma b_{x'}\quad\text{if }|x-x'|\le2R,\qquad\Gamma:=(1+2R)^{M+1}.\qquad(1.3)
```
We shall use b ≡ 1 and $`b_x=\varepsilon^{-\kappa}\langle x\rangle^{d+\kappa}`$, 0 < κ ≤ 1, 0 < ε ≤ 1; both satisfy (1.3) by (0.2), because M > d. Also $`a_x^2\le\Gamma a_{x'}^2`$ for $`|x-x'|\le2R`$. For $`0<r\le\frac12`$ and
$`f(y,u)=\sum f_{m,q}y^mu^q`$ let
```math
\|f\|_r=\sum_{m,q}|f_{m,q}|\,r^{|m|}\prod_j(r/b_j)^{q_j}.
```
Then $`\|fg\|_r\le\|f\|_r\|g\|_r`$, and for 0 < r′ < r
```math
\sum_j\|\partial_{y_j}f\|_{r'}\le\frac{\|f\|_r}{r-r'},\qquad\sum_jb_j^{-1}\|\partial_{u_j}f\|_{r'}\le\frac{\|f\|_r}{r-r'},\qquad(1.4)
```
because $`n r'^{\,n-1}\le(r^n-r'^{\,n})/(r-r')`$ for $`n=|m|+|q|`$.

**1.5 The perturbation.** For x ∈ J let $`𝒦_x:=\{k\inℤ^J:\mathrm{supp}\,k\subset B(x,R),|k|_1\le D\}`$. By (1.1) a monomial $`z^\alpha\bar z^\beta`$ is
$`\prod_ja_j^{\alpha_j+\beta_j}(1+y_j)^{(\alpha_j+\beta_j)/2}\,e^{i\langle\beta-\alpha,\theta\rangle}`$. Hence $`P_x=\sum_{k\in𝒦_x}P_{x,k}(y)e^{i\langle k,\theta\rangle}`$, where P<sub>x,k</sub> depends only on
y<sub>j</sub>, j ∈ B(x,R). Since $`\|(1+y_j)^{1/2}\|_{1/2}=2-(1-\frac12)^{1/2}\le2`$, since a<sub>j</sub> ≤ 1 and $`a_j^2\le\Gamma a_x^2`$ on B(x,R), and since every monomial has at least four factors,
```math
\|P_{x,k}\|_{1/2}\le C_0a_x^4,\qquad C_0=C_0(d,R,D,M).\qquad(1.5)
```

## 2. Trees and norms

**Definition 2.1.** A *tree* T is a finite graph-theoretic tree with node set V(T) ≠ ∅ and edge set E(T), with maps x: V(T) → J (position), $`k:V(T)\toℤ^J`$, $`s:E(T)\to\{0,1,2,\dots\}`$
(step), and with a finite set 𝒟(T) of *marks* (ν,ι,α), where ν ∈ {0,1,…}, ι ∈ {0,1}, ∅ ≠ α ⊂ V(T), such that

* (T1) $`k(v)\in𝒦_{x(v)}`$ for every node v and $`|x(v)-x(v')|\le2R`$ for every edge {v,v′}.

Trees which differ only by the names of the nodes are identified. Notation: $`|T|=\#V(T)`$; for α ⊂ V(T): $`k_\alpha=\sum_{v\in\alpha}k(v)`$, $`S(\alpha)=\bigcup_{v\in\alpha}B(x(v),R)`$; $`k_T=k_{V(T)}`$, $`S(T)=S(V(T))`$.
Thus $`\mathrm{supp}\,k_\alpha\subset S(\alpha)`$. For ν ≥ 0 the *ν-constituents* of T are the node sets of the connected components of the graph $`(V(T),\{e:s(e)<\nu\})`$. The tree is *admissible* if for every mark (ν,ι,α)

* (T2) k<sub>α</sub> ≠ 0; $`2^\nu\le|\alpha|<2^{\nu+1}`$; α is a union of ν-constituents, and α is connected by the edges e ⊂ α with s(e) ≤ ν;
* (T3) if (ν,ι,α′) is another mark with the same ν and ι, then α∩α′ = ∅;
* (T4) for every ν′ ≥ 0 at most $`4|\alpha|2^{-\nu'}`$ edges e ⊂ α have s(e) = ν′.

T is *of level ν* if it is admissible, s(e) < ν for all edges, ν′ < ν for all marks (ν′,ι,α), and for every ν′ at most $`4|T|2^{-\nu'}`$ edges of T have step ν′.
Trees of level 0 are single nodes without marks. A tree of level ν is also of level ν+1.

**2.2 Weights.** For α ⊂ V(T) put $`a_*(\alpha)=\min_{v\in\alpha}a_{x(v)}`$, $`b_*(\alpha)=\min_{v\in\alpha}b_{x(v)}`$, $`b^*(\alpha)=\max_{v\in\alpha}b_{x(v)}`$ and $`a_*(T)=a_*(V(T))`$ etc. Let
```math
W(T)=\frac{a_*(T)^2}{b^*(T)}\prod_{v\in V(T)}a_{x(v)}^2b_{x(v)}\prod_{(\nu,\iota,\alpha)\in𝒟(T)}\frac1{b_*(\alpha)} .
```
For a single node at x without marks W = a<sub>x</sub><sup>4</sup>.

**2.3 Families.** Fix a finite Λ and ω ∈ ℝ<sup>Λ</sup> with ⟨k,ω⟩ ≠ 0 for $`k\inℤ^\Lambda\setminus\{0\}`$. From now on we consider only trees with k<sub>α</sub> ≠ 0 for all marks. For a tree with $`x(V(T))\subset\Lambda^\circ`$ let
```math
\mathrm d_T(\omega)=\prod_{(\nu,\iota,\alpha)\in𝒟(T)}\frac1{i\langle k_\alpha,\omega\rangle}.
```
A *family* f assigns to every tree T with $`x(V(T))\subset\Lambda^\circ`$ a function $`\hat f_T(y,u)`$ (with f̂<sub>T</sub> ≠ 0 for only finitely many T of each size), which is polynomial in u and a power series in y as in 1.4, depends only on y<sub>j</sub>, u<sub>j</sub> with j ∈ S(T), and does **not depend on ω**. It represents
```math
\sum_T\zeta^{|T|}f_T\in𝔅[[\zeta]],\qquad f_T:=\mathrm d_T(\omega)\hat f_T(y,u)e^{i\langle k_T,\theta\rangle}.
```
We denote this series again by f. Write T ∋ x if x ∈ x(V(T)). For β > 0, $`0<r\le\frac12`$ let
```math
|f|_{\beta,r}=\sup_{x}\sum_{T\ni x}\beta^{|T|}\frac{\|\hat f_T\|_r}{W(T)},\qquad|f|^\sharp_{\beta,r}=\sup_x\sum_{T\ni x}\beta^{|T|}\frac{\|\hat f_T\|_r}{W(T)b_*(T)} .
```

**2.4 Joining trees.** Let T, T′ be trees, v ∈ V(T), v′ ∈ V(T′), $`|x(v)-x(v')|\le2R`$. Joining T and T′ by the new edge {v,v′} with step ν we get a tree T″ with $`V(T'')=V(T)\sqcup V(T')`$ and $`𝒟(T'')=𝒟(T)\sqcup𝒟(T')`$. Clearly $`\mathrm d_{T''}=\mathrm d_T\mathrm d_{T'}`$, $`k_{T''}=k_T+k_{T'}`$.

**Lemma 2.2.** In this situation let $`j\in B(x(v),R)\cap B(x(v'),R)`$. Then
```math
W(T)W(T')b_*(T')\le\Gamma^2a_j^2W(T''),\qquad b_jW(T)W(T')\le\Gamma^2a_j^2W(T'').
```

*Proof.* Since $`a_*(T'')=\min(a_*(T),a_*(T'))`$ and $`b^*(T'')=\max(b^*(T),b^*(T'))`$,
```math
\frac{W(T)W(T')}{W(T'')}=\frac{\max(a_*(T)^2,a_*(T')^2)}{\min(b^*(T),b^*(T'))}.
```
Here $`a_*(T)^2\le a_{x(v)}^2\le\Gamma a_j^2`$ and $`a_*(T')^2\le\Gamma a_j^2`$. Moreover $`b_*(T')\le b^*(T')`$ and $`b_*(T')\le b_{x(v')}\le\Gamma b_{x(v)}\le\Gamma b^*(T)`$, so $`b_*(T')\le\Gamma\min(b^*(T),b^*(T'))`$; and $`b_j\le\Gamma b_{x(v)}\le\Gamma b^*(T)`$, $`b_j\le\Gamma b^*(T')`$. □

**2.5 Operations.** Let f, F, E be families and ν ≥ 0. Assume that E has only trees with k<sub>T</sub> = 0 and that every Ê<sub>T</sub> is linear in y, $`\hat E_T=\sum_jy_jE_{T,j}(u)`$. Put $`M_T(j)=\#\{v\in V(T):|x(v)-j|\le R\}`$; it is ≥ 1 iff j ∈ S(T). We define three families.

(Trees are isomorphism classes. We fix one representative with named nodes for each class; the sums below run over the representatives T, T′ and over all pairs of nodes v ∈ V(T), v′ ∈ V(T′), and T″ is the class of the joined tree.)

*Bracket* {f,F}: $`\widehat{\{f,F\}}_{T''}`$ is the sum, over all $`(T,T',v,v')`$ for which joining T, T′ by {v,v′} with step ν gives T″, of
```math
\sum_{j\in B(x(v),R)\cap B(x(v'),R)}a_j^{-2}\Bigl(\frac{ik(v)_j}{M_{T'}(j)}\hat f_T\,\partial_{y_j}\hat F_{T'}-\frac{ik(v')_j}{M_T(j)}\hat F_{T'}\,\partial_{y_j}\hat f_T\Bigr).
```

*The derivation* D<sub>E</sub> f: in the same way with $`\displaystyle\sum_ja_j^{-2}\frac1{M_T(j)M_{T'}(j)}\,(\partial_{y_j}\hat E_{T'})(\partial_{u_j}\hat f_T)`$.

*The bracket with Q*: $`\widehat{\{Q,F\}}_T:=-i\sum_ju_j(k_T)_j\hat F_T`$ (same tree).

These families represent the functions {f,F}, $`D_Ef:=\sum_ja_j^{-2}(\partial_{y_j}E)(\partial_{u_j}f)`$ and {Q,F}. Indeed $`\partial_{\theta_j}f_T=i\sum_vk(v)_jf_T`$, where k(v)<sub>j</sub> ≠ 0 only if $`|x(v)-j|\le R`$; $`\partial_{y_j}F_{T'}=0`$ if j ∉ S(T′), and otherwise $`\partial_{y_j}F_{T'}`$ is distributed in M<sub>T′</sub>(j) equal parts among the nodes v′ with $`|x(v')-j|\le R`$; the same holds for $`\partial_{u_j}`$. Finally $`\partial_{\theta_j}Q=0`$ and $`\partial_{y_j}Q=a_j^2u_j`$, so $`\{Q,F\}=-\sum_ju_j\partial_{\theta_j}F`$. Two nodes v, v′ which are within distance R of the same j satisfy $`|x(v)-x(v')|\le2R`$, so (T1) holds.

**Lemma 2.3.** Let $`0<r'<r\le r_1\le\frac12`$, $`0<\beta'<\beta\le\beta_1`$ and
```math
𝔭=\frac1{r-r'}+\frac1{\log(\beta/\beta')},\qquad𝔮=\frac1{r_1-r'}+\frac1{\log(\beta_1/\beta')}.
```
Then
```math
|\{f,F\}|_{\beta',r'}\le C𝔭𝔮\,|f|_{\beta,r}|F|^\sharp_{\beta_1,r_1},\qquad|D_Ef|_{\beta',r'}\le C𝔭𝔮\,|f|_{\beta,r}|E|_{\beta_1,r_1},\qquad|\{Q,F\}|_{\beta',r'}\le C𝔮\,|F|^\sharp_{\beta_1,r_1}.
```

*Proof.* We use $`n(\beta'/\beta)^n\le1/\log(\beta/\beta')`$ for n ≥ 0, and that j ∈ S(T) implies T ∋ x′ for some x′ ∈ B(j,R). Put $`K_T(j)=\sum_v|k(v)_j|`$; then $`K_T(j)\le\sum_lK_T(l)\le D|T|`$. By Lemma 2.2 the sum over v, v′ of the norms ‖·‖<sub>r′</sub> of the contributions of a pair T, T′ to the bracket, divided by W(T″), is at most
```math
\Gamma^2\sum_j\Bigl[K_T(j)\frac{\|\hat f_T\|_{r'}}{W(T)}\cdot\frac{\|\partial_{y_j}\hat F_{T'}\|_{r'}}{W(T')b_*(T')}+\frac{\|\partial_{y_j}\hat f_T\|_{r'}}{W(T)}\cdot K_{T'}(j)\frac{\|\hat F_{T'}\|_{r'}}{W(T')b_*(T')}\Bigr],
```
where j runs through S(T)∩S(T′). We multiply by $`\beta'^{|T|+|T'|}`$ and sum over all pairs with T ∋ x or T′ ∋ x. For the pairs with T ∋ x the first term gives at most
```math
\Gamma^2\sum_{T\ni x}\beta'^{|T|}\frac{\|\hat f_T\|_{r'}}{W(T)}\,D|T|\cdot\sup_j\sum_{x'\in B(j,R)}\sum_{T'\ni x'}\beta'^{|T'|}\frac{\|\partial_{y_j}\hat F_{T'}\|_{r'}}{W(T')b_*(T')}\le\Gamma^2DK_R\,\frac{|f|_{\beta,r}}{\log(\beta/\beta')}\cdot\frac{|F|^\sharp_{\beta_1,r_1}}{r_1-r'},
```
and the second at most
```math
\Gamma^2\sum_{T\ni x}\beta'^{|T|}\sum_j\frac{\|\partial_{y_j}\hat f_T\|_{r'}}{W(T)}\cdot\sup_j\sum_{x'\in B(j,R)}\sum_{T'\ni x'}\beta'^{|T'|}D|T'|\frac{\|\hat F_{T'}\|_{r'}}{W(T')b_*(T')}\le\Gamma^2DK_R\,\frac{|f|_{\beta,r}}{r-r'}\cdot\frac{|F|^\sharp_{\beta_1,r_1}}{\log(\beta_1/\beta')}.
```
For the pairs with T′ ∋ x the roles of the two sums are exchanged (sum over T′ ∋ x outside, $`\sup_j\sum_{T:j\in S(T)}`$ inside), with the same two bounds. This proves the first inequality. For D<sub>E</sub> f the second inequality of Lemma 2.2 gives the bound
```math
\Gamma^2\sum_j\frac{b_j^{-1}\|\partial_{u_j}\hat f_T\|_{r'}}{W(T)}\cdot\frac{\|\partial_{y_j}\hat E_{T'}\|_{r'}}{W(T')}
```
for a pair T, T′, and by (1.4) both sums of pairs are at most $`\Gamma^2K_R(r-r')^{-1}(r_1-r')^{-1}|f|_{\beta,r}|E|_{\beta_1,r_1}`$. For the last inequality, $`\|\sum_ju_j(k_T)_j\hat F_T\|_{r'}\le\sum_{j}b_j^{-1}|(k_T)_j|\,\|\hat F_T\|_{r'}`$, and $`b_*(T)\le\Gamma b_j`$ for j ∈ S(T); so $`\|\widehat{\{Q,F\}}_T\|_{r'}/W(T)\le\Gamma D|T|\,\|\hat F_T\|_{r'}/(W(T)b_*(T))`$. □

**2.6 Rooted trees.** Let j ∈ Λ. A *rooted tree* at j is a tree with one distinguished node o (the root) with x(o) = j and k(o) = k<sub>o</sub>, where $`k_o\in\{0,e_j,-e_j\}`$ is given; the root is not contained in any mark, and it is not counted in $`|T|:=\#V(T)-1`$, which may be 0. Admissibility is defined by (T2)-(T4) as before. (The root is counted in k<sub>T</sub>, S(T) and M<sub>T</sub>.) Given w<sub>o</sub> > 0 let
```math
W_o(T)=w_o\prod_{v\ne o}a_{x(v)}^2b_{x(v)}\prod_{(\nu,\iota,\alpha)\in𝒟(T)}\frac1{b_*(\alpha)},\qquad|f|^o_{\beta,r}=\sum_T\beta^{|T|}\frac{\|\hat f_T\|_r}{W_o(T)}
```
for families f indexed by rooted trees at j (with fixed k<sub>o</sub>, and with x(v) ∈ Λ<sup>∘</sup> for all v ≠ o; only j ∈ Λ is required for the root). If a rooted tree T is joined to a tree T′ by an edge {v,v′}, v ∈ V(T) (v = o is allowed), and $`l\in B(x(v),R)\cap B(x(v'),R)`$ (so l ∈ Λ, because $`x(v')\in\Lambda^\circ`$), then
```math
\frac{W_o(T)W(T')}{W_o(T'')}=\frac{a_*(T')^2}{b^*(T')},\quad\text{so}\quad W_o(T)W(T')b_*(T')\le\Gamma a_l^2W_o(T''),\quad b_lW_o(T)W(T')\le\Gamma^2a_l^2W_o(T'').
```
Hence, if f is a rooted family and F, E are families, the first two inequalities of Lemma 2.3 hold with |f|<sub>β,r</sub> and $`|\cdot|_{\beta',r'}`$ replaced by $`|f|^o_{\beta,r}`$ and $`|\cdot|^o_{\beta',r'}`$: only the pairs "T ∋ x" occur, and D|T| is replaced by D(|T|+1), where $`(n+1)(\beta'/\beta)^n\le1+1/\log(\beta/\beta')\le2𝔭`$ since $`𝔭\geq 1/(r-r')\ge2`$.

## 3. The formal scheme

In this section Λ is a fixed finite set, ω ∈ ℝ<sup>Λ</sup> with ⟨k,ω⟩ ≠ 0 for all $`k\inℤ^\Lambda\setminus\{0\}`$, and $`\omega\cdot\partial_\theta=\sum_{j\in\Lambda}\omega_j\partial_{\theta_j}`$.

**3.1 Notation.** For a family f: [f]<sub>i</sub> is the part of degree i in (y,u); f<sub>[ν]</sub> the part with $`2^\nu\le|T|<2^{\nu+1}`$; ⟨f⟩ the part with k<sub>T</sub> = 0; $`f^{\ne}=f-\langle f\rangle`$; ⟨f⟩<sub>y</sub> and ⟨f⟩<sub>uy</sub> are the parts of ⟨f⟩ which consist of the monomials y<sub>j</sub>, respectively u<sub>l</sub> y<sub>j</sub>. These operations do not increase norms. If $`f=f^{\ne}=f_{[\nu]}`$, ι ∈ {0,1}, and if no tree of f has a mark (ν,ι,·), let $`F=ℒ_\iota^{-1}f`$ (for the given ν) be the family $`\hat F_{T^\iota}:=\hat f_T`$, where T<sup>ι</sup> is T with the additional mark (ν,ι,V(T)). Then $`F_{T^\iota}=f_T/(i\langle k_T,\omega\rangle)`$, and since $`\{N,F\}=-\omega\cdot\partial_\theta F`$ and $`W(T^\iota)\,b_*(T)=W(T)`$,
```math
\{N,ℒ_\iota^{-1}f\}=-f,\qquad|ℒ_\iota^{-1}f|^\sharp_{\beta,r}=|f|_{\beta,r}.\qquad(3.1)
```

**3.2 One step.** Let ν ≥ 0 and let $`H\equiv N+Q+G+P`$, where

* (I1) $`P=O(\zeta^{2^\nu})`$ has only terms of degree ≤ 1;
* (I2) G = O(ζ) has only terms of degree ≥ 2, and $`\langle G\rangle_{uy}=O(\zeta^{2^\nu})`$;
* (I3) G, P are represented by families supported by trees of level ν, and by trees with |T| ≥ 2<sup>ν</sup> in the case of P.

Define successively (all brackets and derivations D with edges of step ν)
```math
\begin{aligned} R_0&=([P]_0)^{\ne}_{[\nu]}, & F^0&=ℒ_0^{-1}R_0,\\ E_1^*&=\bigl([P]_1+\{Q,F^0\}+[\{G,F^0\}]_1\bigr)_{[\nu]}, & E_1&=\langle E_1^*\rangle_y,\\ R_1&=\bigl(E_1^*-[D_{E_1}G]_1\bigr)^{\ne}_{[\nu]}, & F^1&=ℒ_1^{-1}R_1,\qquad F=F^0+F^1,\\ E_2&=\bigl(\langle G+\{G,F\}-D_{E_1}G\rangle_{uy}\bigr)_{[\nu]}, & E&=E_1+E_2, \end{aligned}\qquad(3.2)
```
```math
𝒳f=\{f,F\}-D_Ef,\qquad H^+=\exp(𝒳)H=\sum_{p\ge0}\frac1{p!}𝒳^pH.\qquad(3.3)
```
(The trees of R<sub>0</sub> have only marks with index < ν, those of R<sub>1</sub> in addition at most one mark (ν,0,·); so $`ℒ_0^{-1}R_0`$ and $`ℒ_1^{-1}R_1`$ are defined.) F<sup>0</sup> has degree 0, F<sup>1</sup> degree 1; $`E_1=\sum_je_jy_j`$ and $`E_2=\sum_{j,l}e_{jl}u_ly_j`$ with $`e_j,e_{jl}\inℂ[[\zeta]]`$; and $`F,E=O(\zeta^{2^\nu})`$. So 𝒳 maps O(ζ<sup>n</sup>) into $`O(\zeta^{n+2^\nu})`$ and exp(𝒳) is well defined on 𝔅[[ζ]]. $`D_E=\sum_jc_j(u)\partial_{u_j}`$ with $`c_j=a_j^{-2}\partial_{y_j}E\in𝒰[[\zeta]]`$, hence D<sub>E</sub> is a derivation of the product and also of the bracket (the c<sub>j</sub> are Casimir functions). By the Jacobi identity the same is true for 𝒳. Therefore *exp(𝒳) is an automorphism of the algebra 𝔅[[ζ]] and of the bracket, and it maps 𝒰[[ζ]] into itself.*

**Lemma 3.1.** H<sup>+</sup> satisfies (I1) and (I2) with ν+1 instead of ν: the terms of degree ≤ 1 of H<sup>+</sup> − N − Q are $`O(\zeta^{2^{\nu+1}})`$ modulo 𝒰[[ζ]], and its terms u<sub>l</sub> y<sub>j</sub> with k = 0 are $`O(\zeta^{2^{\nu+1}})`$.

*Proof.* Write f ≈ g if $`f-g\in𝒰[[\zeta]]+O(\zeta^{2^{\nu+1}})`$. Since $`𝒳^2=O(\zeta^{2^{\nu+1}})`$ and $`𝒳P=O(\zeta^{2^{\nu+1}})`$, we have $`H^+\approx H+𝒳(N+Q+G)`$. Here $`\{N,F\}=-R_0-R_1`$, D<sub>E</sub> N = 0, and $`D_EQ=\sum_ja_j^{-2}(\partial_{y_j}E)a_j^2y_j=E`$ because E is linear in y. Hence
```math
H^+\approx N+Q+G+P-R_0-R_1+\{Q,F\}+\{G,F\}-E-D_EG.
```
The bracket of terms of degrees m, n has degree m+n−1; $`D_{E_1}`$ lowers the degree by one, $`D_{E_2}`$ preserves it.

*Degree 0.* Only $`[P]_0-R_0\approx\langle[P]_0\rangle`$ occurs, and this is constant, so ≈ 0.

*Degree 1.* We get $`[P]_1-R_1+\{Q,F^0\}+[\{G,F^0\}]_1-E_1-[D_{E_1}G]_1\approx\langle E_1^*\rangle-E_1-\langle[D_{E_1}G]_1\rangle`$. The part $`\langle E_1^*\rangle-E_1`$ consists of monomials u<sub>l</sub>, so it is ≈ 0. Modulo monomials u<sub>l</sub> we have $`\langle[D_{E_1}G]_1\rangle=\sum_ja_j^{-2}e_j\,\partial_{u_j}\langle G\rangle_{uy}=O(\zeta^{2^\nu+2^\nu})`$ by (I2). So the sum is ≈ 0.

*Terms u<sub>l</sub> y<sub>j</sub> with k = 0.* {Q,F} has only trees with k<sub>T</sub> ≠ 0. So these terms are $`\langle G+\{G,F\}-D_{E_1}G\rangle_{uy}-E_2-\langle D_{E_2}G\rangle_{uy}\approx-\langle D_{E_2}G\rangle_{uy}`$, by the definition of E<sub>2</sub> and because $`\langle G\rangle_{uy},F,E_1`$ are $`O(\zeta^{2^\nu})`$. Finally $`\langle D_{E_2}G\rangle_{uy}=\sum_ja_j^{-2}\bigl(\sum_le_{jl}u_l\bigr)\partial_{u_j}\langle G\rangle_{uy}=O(\zeta^{2^\nu+2^\nu})`$. □

By (3.3), $`\{N,F\}=-R_0-R_1`$ and D<sub>E</sub> Q = E,
```math
H^+-N-Q\equiv\sum_{p\ge0}\frac{𝒳^p(G+P)}{p!}+\sum_{p\ge1}\frac{𝒳^{p-1}(\{Q,F\}-E-R_0-R_1)}{p!}.\qquad(3.4)
```
We read the right side as a family, by means of 2.5 (step ν for all new edges), and drop from it all monomials which belong to 𝒰 (those with k<sub>T</sub> = 0 and without a factor y<sub>j</sub>). Let G<sup>+</sup> be its part of degree ≥ 2, and P<sup>+</sup> its part of degree ≤ 1, where in P<sup>+</sup> we also drop all trees with $`|T|<2^{\nu+1}`$. By Lemma 3.1 this does not change the function modulo 𝒰[[ζ]\]: $`H^+\equiv N+Q+G^++P^+`$.

**Lemma 3.2.** G<sup>+</sup> and P<sup>+</sup> are supported by trees of level ν+1; so (I1)-(I3) hold for H<sup>+</sup> with ν+1.

*Proof.* Call a tree T a *ν-block* if $`2^\nu\le|T|<2^{\nu+1}`$ and if it is obtained from trees of level ν by at most three joinings with step ν and by adding at most one mark (ν,0,α) and at most one mark (ν,1,α), where each α is the node set of a tree occurring in this construction, k<sub>α</sub> ≠ 0, $`2^\nu\le|\alpha|<2^{\nu+1}`$. The trees of the families $`R_0,F^0,E_1^*,E_1,R_1,F^1,E_2`$ in (3.2) and of {Q,F} in (3.4) are ν-blocks; the number of joinings and the possible new marks are

| family | joinings ≤ | new marks |
|---|---|---|
| R<sub>0</sub>; F<sup>0</sup> | 0 ; 0 | none ; (ν,0) |
| E<sub>1</sub><sup>\*</sup>, E<sub>1</sub> | 1 | at most (ν,0) |
| R<sub>1</sub> | 2 | at most (ν,0) |
| F<sup>1</sup> | 2 | at most (ν,0), and (ν,1) |
| {Q,F} | as F | as F |
| E<sub>2</sub> | 3 | at most (ν,0) and (ν,1) |

A tree in (3.4) arises from a tree T<sub>0</sub>, which is of level ν or a ν-block, by p ≥ 0 joinings with step ν to ν-blocks $`T_1,\dots,T_p`$. Let T be such a tree. Its ν′-constituents for ν′ ≤ ν are those of the trees of level ν from which it is built, since all other edges have step ν; its ν-constituents are the node sets of these trees of level ν. So (T2)-(T4) for marks with index < ν are inherited. A mark (ν,ι,α) satisfies (T2) by construction, and (T3) because each ν-block contains at most one such mark for each ι, and T<sub>0</sub>, if it is of level ν, contains none. (T4) for this α: for ν′ < ν the numbers of edges of step ν′ add up over the trees of level ν which form α; and there are at most $`3\le4|\alpha|2^{-\nu}`$ edges of step ν. Finally, the number of edges of step ν′ < ν in T is at most $`4|T|2^{-\nu'}`$ by additivity; the number of edges of step ν is at most $`4p\le4|T|2^{-\nu}`$ if T<sub>0</sub> is of level ν, and at most $`3+4p\le4(p+1)\le4|T|2^{-\nu}`$ if T<sub>0</sub> is a ν-block. □

**3.3 Estimates.** Let $`\delta_\nu=\frac18(1+\nu)^{-2}`$, $`\varsigma_\nu=\exp(-2^\nu\delta_\nu/8)`$, $`r_0=\frac12`$, $`r_{\nu+1}=r_\nu-\delta_\nu`$, $`\beta_{\nu+1}=\beta_\nu e^{-\delta_\nu}`$, with $`\beta_0\in(0,1]`$ to be chosen. Since $`\sum\delta_\nu<\frac14`$, $`r_\nu>\frac14`$ and $`\beta_\nu>\beta_\infty:=e^{-1/4}\beta_0`$.

**Lemma 3.3.** There is $`C_1=C_1(d,R,D,M)`$ such that the following holds for every ν ≥ 0, every $`\beta_0\in(0,1]`$ and every b with (1.3). If G, P satisfy (I1)-(I3), $`|G+P|_{\beta_\nu,r_\nu}\le\eta\le1`$ and $`C_1\delta_\nu^{-8}\varsigma_\nu\eta\le1`$, then
```math
|G^++P^+|_{\beta_{\nu+1},r_{\nu+1}}\le(1+C_1\delta_\nu^{-8}\varsigma_\nu)\,\eta,\qquad|\exp(𝒳)f-f|^o_{\beta_{\nu+1},r_{\nu+1}}\le C_1\delta_\nu^{-8}\varsigma_\nu\eta\,|f|^o_{\beta_\nu,r_\nu}
```
for every rooted family f with $`|f|^o_{\beta_\nu,r_\nu}<\infty`$.

*Proof.* Write δ = δ<sub>ν</sub>, ς = ς<sub>ν</sub>, and |·|<sub>(i)</sub> for the norm with $`\beta=\beta_\nu e^{-i\delta/8}`$, $`r=r_\nu-i\delta/8`$, 0 ≤ i ≤ 8; similarly for |·|<sup>♯</sup>, |·|<sup>o</sup>. For families with trees |T| ≥ 2<sup>ν</sup> only, $`|f|_{(i+1)}\le\varsigma|f|_{(i)}`$. From one level to the next one Lemma 2.3 holds with $`𝔭,𝔮\le16/\delta`$. Using (3.1) and η ≤ 1 we get successively
```math
|F^0|^\sharp_{(1)}=|R_0|_{(1)}\le\varsigma\eta;\quad|E_1^*|_{(2)}\le C\delta^{-2}\varsigma\eta;\quad|F^1|^\sharp_{(3)}=|R_1|_{(3)}\le C\delta^{-4}\varsigma\eta;\quad|E_2|_{(4)}+|\{Q,F\}|_{(4)}\le C\delta^{-6}\varsigma\eta .
```
So $`\varphi:=|F|^\sharp_{(4)}+|E|_{(4)}\le C\delta^{-6}\varsigma\eta`$, and $`g:=\{Q,F\}-E-R_0-R_1`$ has $`|g|_{(4)}\le C\delta^{-6}\varsigma\eta`$. To estimate 𝒳<sup>p</sup> f we divide the passage from level 5 to level 8 into p equal parts and apply Lemma 2.3 (or its rooted version in 2.6) p times with $`(\beta_1,r_1)`$ at level 4; then 𝔭 ≤ 6p/δ, but 𝔮 ≤ 16/δ in all steps. Hence
```math
|𝒳^pf|_{(8)}\le(Cp\,\delta^{-2}\varphi)^p|f|_{(5)}\le p!\,(eC\delta^{-2}\varphi)^p|f|_{(5)},
```
and the same with |·|<sup>o</sup>. If $`eC\delta^{-2}\varphi\le\frac12`$, which follows from $`C_1\delta^{-8}\varsigma\eta\le1`$ with C<sub>1</sub> large, the sums over p ≥ 1 of $`|𝒳^pf|_{(8)}/p!`$ and of $`|𝒳^{p-1}g|_{(8)}/p!`$ are at most $`2eC\delta^{-2}\varphi|f|_{(5)}`$ and $`2|g|_{(5)}`$. This gives both claims. □

**3.4 The number of marks.** Let $`\hat f^{[q]}_T`$ be the part of f̂<sub>T</sub> of degree q in u. We say that a family is of type I if $`\hat f_T^{[q]}\ne0`$ implies $`\#𝒟(T)\le|T|-1+q`$, and of type II if it implies $`\#𝒟(T)\le|T|+q`$.

**Lemma 3.4.** If G, P are of type I, then $`R_0,R_1,E,G^+,P^+`$ are of type I and F is of type II. If moreover f is a rooted family of type I (recall that the root is not counted in |T|), then D<sub>E</sub> f is of type I.

*Proof.* ℒ<sup>−1</sup><sub>ι</sub> adds one mark and changes type I into type II. If f is of type I and F of type II, then {f,F} is of type I, because the bracket does not change the total degree in u and $`(|T|-1+q)+(|T'|+q')=|T''|-1+(q+q')`$. {Q,F} is of type I if F is of type II: the tree is the same and the degree in u increases by one. If f, E are of type I, so is D<sub>E</sub> f: $`(|T|-1+q)+(|T'|-1+q')=|T''|-1+(q+q'-1)`$. The claim follows by going through (3.2) and (3.4). (The same calculation shows that the inequalities are equalities.) □

**3.5 The iteration.** Start with $`H^{(0)}=N+Q+\zeta\sum_{x\in\Lambda^\circ}P_x`$, where P<sub>x</sub> is written in the variables θ, y as in 1.5. The corresponding families are supported by single nodes (x(v) = x, $`k(v)=k\in𝒦_x`$, $`\hat f_T=P_{x,k}`$ or parts of it, $`W(T)=a_x^4`$); (I1)-(I3) hold for ν = 0, the families are of type I, and by (1.5) $`|G^{(0)}+P^{(0)}|_{\beta_0,1/2}\le C_0(\#𝒦_0)\beta_0=:\eta_0`$. The product $`C_\Pi:=\prod_\nu(1+C_1\delta_\nu^{-8}\varsigma_\nu)`$ is finite. C<sub>1</sub> and C<sub>Π</sub> do not depend on β<sub>0</sub>, since only quotients β/β′ enter Lemma 2.3. We fix $`\beta_0=\beta_0(d,R,D,M)`$ so small that $`C_\Pi\eta_0\le1`$ and $`C_1C_\Pi\eta_0\sup_\nu\delta_\nu^{-8}\varsigma_\nu\le1`$. Then the step can be repeated for ever: we get $`H^{(\nu)}\equiv N+Q+G^{(\nu)}+P^{(\nu)}`$, 𝒳<sub>ν</sub>, $`H^{(\nu+1)}=\exp(𝒳_\nu)H^{(\nu)}`$, with $`|G^{(\nu)}+P^{(\nu)}|_{\beta_\nu,r_\nu}\le C_\Pi\eta_0`$ for all ν. The families, but not the norms, are independent of the function b; the same β<sub>0</sub> works for every b with (1.3).

Let $`\Phi_\nu=\exp(𝒳_{\nu-1})\cdots\exp(𝒳_0)`$. Since $`\exp(𝒳_\nu)-1`$ maps 𝔅[[ζ]] into $`O(\zeta^{2^\nu})`$, the limit Φ = lim Φ<sub>ν</sub> exists coefficientwise; Φ is a homomorphism of the algebra 𝔅[[ζ]] and of the bracket, $`\Phi\,𝒰[[\zeta]]\subset𝒰[[\zeta]]`$, and
```math
\Phi H^{(0)}\equiv N+Q+G^{(\infty)},\qquad\text{all terms of }G^{(\infty)}\text{ have degree}\ge2.\qquad(3.5)
```

**Proposition 3.5.** There are β<sub>∞</sub> > 0, C<sub>2</sub> < ∞, depending only on (d,R,D,M), and for every j ∈ J sets $`𝒯^z_j,𝒯^u_j`$ of admissible rooted trees at j with |T| ≥ 1 and numbers c<sub>T</sub> ∈ ℂ, which depend on the polynomials P<sub>x</sub> but not on Λ, ω, b, such that for every finite Λ ∋ j and every ω ∈ ℝ<sup>Λ</sup> with ⟨k,ω⟩ ≠ 0 $`(k\inℤ^\Lambda\setminus\{0\})`$ the formal series
```math
K_j^\Lambda=a_je^{-i\theta_j}+\sum_{T\in𝒯_j^z(\Lambda)}\zeta^{|T|}c_T\,\mathrm d'_T(\omega)\,e^{i\langle k_T,\theta\rangle},\qquad U_j^\Lambda=\sum_{T\in𝒯_j^u(\Lambda)}\zeta^{|T|}c_T\,\mathrm d'_T(\omega),\qquad\mathrm d'_T(\omega)=\prod_{(\nu,\iota,\alpha)\in𝒟(T)}\frac1{\langle k_\alpha,\omega\rangle},
```
where 𝒯<sub>j</sub>(Λ) is the set of T ∈ 𝒯<sub>j</sub> with x(v) ∈ Λ<sup>∘</sup> for all v ≠ o, have the following properties.

1. $`\omega\cdot\partial_\theta K_j^\Lambda=-i(\omega_j+U^\Lambda_j)K^\Lambda_j-i\zeta\sum_{x\in\Lambda^\circ}\dfrac{\partial P_x}{\partial\bar z_j}(K^\Lambda,\overline{K^\Lambda})`$ for all j ∈ Λ, as an identity of formal power series in ζ whose coefficients are trigonometric polynomials; here $`\overline{K^\Lambda}`$ is the series with complex conjugate values for real θ, ζ. U<sub>j</sub><sup>Λ</sup> has real coefficients.
2. For every b with (1.3)

   $`\displaystyle \sum_{T\in𝒯_j^z}\beta_\infty^{|T|}|c_T|\frac{\prod_{(\nu,\iota,\alpha)\in𝒟(T)}b_*(\alpha)}{\prod_{v\ne o}a_{x(v)}^2b_{x(v)}}\le C_2\,a_j,`$

   $`\displaystyle \sum_{T\in𝒯_j^u}\beta_\infty^{|T|}|c_T|\frac{\prod_{(\nu,\iota,\alpha)\in𝒟(T)}b_*(\alpha)}{\prod_{v\ne o}a_{x(v)}^2b_{x(v)}}\le\frac{C_2}{b_j}.`$
3. For $`T\in𝒯_j^u`$: $`\#𝒟(T)\le|T|-1`$. For every n the number of $`T\in𝒯_j^z\cup𝒯_j^u`$ with |T| = n is finite and bounded by a constant $`C(n;d,R,D)`$.

*Proof.* Let |<sub>0</sub> denote the restriction to y = 0, u = 0, and $`K_j:=(\Phi z_j)|_0`$, $`\tilde K_j:=(\Phi\bar z_j)|_0`$, $`U_j:=(\Phi u_j)|_0`$, where $`z_j,\bar z_j,u_j\in𝔅`$ are the functions in 1.3. *Identity 1.* For f ∈ 𝔅 we have $`\Phi\{f,H^{(0)}\}=\{\Phi f,\Phi H^{(0)}\}`$. By (3.5) $`\partial_{\theta_l}(\Phi H^{(0)})|_0=0`$ and $`\partial_{y_l}(\Phi H^{(0)})|_0=\omega_la_l^2`$. Hence
```math
\bigl(\Phi\{f,H^{(0)}\}\bigr)|_0=\omega\cdot\partial_\theta\,(\Phi f)|_0 .\qquad(3.6)
```
Take f = z<sub>j</sub>. By (1.2), $`\{z_j,H^{(0)}\}=-i(\omega_j+u_j)z_j-i\zeta\sum_x\partial P_x/\partial\bar z_j`$, a polynomial in u, z, z̄. Since Φ is a homomorphism, (3.6) becomes the identity in 1, with K̃ instead of K̅. For real ω all functions F, E of all steps are real for real arguments: P<sub>x</sub> is real; if f is real with ⟨f⟩ = 0, then $`\overline{ℒ^{-1}f}`$ solves the same equation $`\omega\cdot\partial_\theta F=f`$, ⟨F⟩ = 0, and so equals ℒ<sup>−1</sup>f; the other operations in (3.2) preserve reality. So Φ commutes with complex conjugation, K̃ = K̅ and U is real.

*Trees.* z<sub>j</sub> is the rooted family with the only tree {o}, $`k_o=-e_j`$, $`\hat f=a_j(1+y_j)^{1/2}`$. With w<sub>o</sub> = a<sub>j</sub> its norm $`|\cdot|^o_{\beta_0,1/2}`$ is ≤ 2. u<sub>j</sub> is the rooted family {o} with k<sub>o</sub> = 0, f̂ = u<sub>j</sub>; with $`w_o=1/b_j`$ its norm is ½. We apply successively exp(𝒳<sub>ν</sub>) by means of 2.5 and 2.6; for u<sub>j</sub> we use $`𝒳f=-D_Ef`$, which is correct as {f,F} = 0 for f ∈ 𝒰[[ζ]]. As in Lemma 3.2 all trees which occur are admissible: new edges have step ν, new marks are contained in ν-blocks, and the root lies in no ν-block. By Lemma 3.3 the norms $`|\cdot|^o_{\beta_\nu,r_\nu}`$ of Φ<sub>ν</sub> z<sub>j</sub> and Φ<sub>ν</sub> u<sub>j</sub> are at most 2C<sub>Π</sub>. Since $`\exp(𝒳_\nu)f-f`$ contains only trees with |T| ≥ 2<sup>ν</sup>, the function f̂<sub>T</sub> in Φ<sub>ν</sub> z<sub>j</sub> or Φ<sub>ν</sub> u<sub>j</sub> does not change any more as soon as 2<sup>ν</sup> > |T|; this is f̂<sub>T</sub> in Φz<sub>j</sub> or Φu<sub>j</sub>. Let c<sub>T</sub> be its value at y = 0, u = 0 multiplied by the factors 1/i of $`\mathrm d_T`$, and let 𝒯<sub>j</sub><sup>z</sup>, 𝒯<sub>j</sub><sup>u</sup> be the sets of all T, |T| ≥ 1, with c<sub>T</sub> ≠ 0 which occur in this way for some Λ. The coefficient f̂<sub>T</sub> is computed from the P<sub>x(v)</sub>, v ∈ V(T), by a finite recursion which involves only subtrees of T; so c<sub>T</sub> does not depend on Λ, nor on ω or b. *Bound 2.* Every finite set of trees occurs in some Λ and is final for some ν. Since β<sub>ν</sub> > β<sub>∞</sub>, the sums in 2 over any finite set of trees are therefore at most 2C<sub>Π</sub> a<sub>j</sub> and $`2C_\Pi/b_j`$. Taking the supremum over all finite sets we get 2 with $`C_2=2C_\Pi`$. *Number of marks.* The rooted family u<sub>j</sub> is of type I (|T| = 0, q = 1, no mark). By Lemma 3.4 all Φ<sub>ν</sub> u<sub>j</sub> are of type I; at u = 0 only q = 0 remains. Finally an edge of step ν or a mark of index ν is created only together with a ν-block, so 2<sup>ν</sup> ≤ |T|; hence the number of possible T with |T| = n is finite, and bounded independently of j. □

(The algebra of this section was also checked by a computer calculation, see 7.5.)

## 4. Products of small divisors

In this section $`\omega=(\omega_j)_{j\in J}`$ are independent and uniform on [0,1], 0 < κ ≤ 1, 0 < ε < 1 and
```math
b_x=\varepsilon^{-\kappa}\langle x\rangle^{d+\kappa}\ \ (\ge1).
```
Constants $`C,C_3,C_4,\dots`$ depend only on (d,R,D), constants C<sub>κ</sub> also on κ. Let $`S(\alpha),k_\alpha,b_*(\alpha)`$ be as in Section 2.

**Definition 4.1.** A *hierarchy* 𝔥 is a finite forest with node set V, with maps x, k, s as in Definition 2.1 which satisfy (T1), and with a finite set 𝒟<sub>ν</sub> of subsets α ⊂ V for every ν ≥ 0, such that for each ν the sets in 𝒟<sub>ν</sub> are pairwise disjoint and satisfy (T2) and (T4). For α ∈ 𝒟<sub>ν</sub> let
```math
\lambda(\alpha)=\log^+\frac1{b_*(\alpha)\,|\langle k_\alpha,\omega\rangle|}\in[0,\infty].
```

*If T is an admissible tree or rooted tree and ι ∈ {0,1}, we get a hierarchy by deleting the root (if there is one) and putting $`𝒟_\nu=\{\alpha:(\nu,\iota,\alpha)\in𝒟(T)\}`$.* (The root is in no α; the ν-constituents which do not contain the root remain connected components when the root is deleted.)

**Proposition 4.2.** There is a function $`p_1(\varepsilon)=p_1(\varepsilon;d,R,D,\kappa)`$, p<sub>1</sub>(ε) → 0 as ε → 0, such that with probability at least 1−p<sub>1</sub>(ε) the inequality
```math
\sum_{\nu\ge0}\sum_{\alpha\in𝒟_\nu}\lambda(\alpha)\le\kappa\sum_{v\in V}\Bigl(\log\frac1\varepsilon+\log\langle x(v)\rangle\Bigr)\qquad(4.1)
```
holds for all hierarchies 𝔥 simultaneously. (Hierarchies which differ only by the names of the nodes are identified; so there are only countably many, and this is an event.)

The rest of the section is the proof.

**4.1 Preliminaries.** *(a) Linearly independent vectors.* Let $`k^{(1)},\dots,k^{(m)}\inℤ^J`$ be finitely supported and linearly independent, and $`\delta_1,\dots,\delta_m>0`$. Then
```math
ℙ\bigl(|\langle k^{(i)},\omega\rangle|\le\delta_i,\ i=1,\dots,m\bigr)\le\prod_{i=1}^m2\delta_i.\qquad(4.2)
```
For there is a set I of m sites such that $`\det(k^{(i)}_j)_{i\le m,j\in I}`$ is a nonzero integer. For fixed ω<sub>j</sub>, j ∉ I, the map $`\omega_I\mapsto(\langle k^{(i)},\omega\rangle)_i`$ is affine with a determinant of modulus ≥ 1, so the preimage of a box of volume ∏2δ<sub>i</sub> has volume $`\le\prod2\delta_i`$.

*(b) k-trees.* A *k-tree* is a finite tree with maps x, k which satisfy (T1) (no steps, no marks); we denote it, like its node set, by α. The number of k-trees with n nodes which have a node at a given position is at most C<sub>3</sub><sup>n</sup>: there are at most 4<sup>n</sup> rooted plane trees with n nodes, at most #B(0,2R) possible displacements along an edge, and at most #𝒦<sub>0</sub> possible vectors k(v) for a given x(v). Each α ∈ 𝒟<sub>ν</sub> in a hierarchy is a k-tree (it is connected by (T2)).

*(c) All scales.* Let $`C_4=1+\log C_3`$. With probability at least $`1-C_\kappa\varepsilon^\kappa`$,
```math
\lambda(\alpha)\le C_4|\alpha|\quad\text{for every }k\text{-tree }\alpha\text{ with }k_\alpha\ne0.\qquad(4.3)
```
For if x is the position of a node of α at which ⟨x(v)⟩ is minimal, $`\lambda(\alpha)>C_4n`$ implies $`|\langle k_\alpha,\omega\rangle|<\varepsilon^\kappa\langle x\rangle^{-d-\kappa}e^{-C_4n}`$, and by (4.2) the probability that this happens for some α is at most $`\sum_x\sum_nC_3^n\,2\varepsilon^\kappa\langle x\rangle^{-d-\kappa}e^{-C_4n}\le C_\kappa\varepsilon^\kappa`$.

**4.2 Parameters and blocks of scales.** Let
```math
\vartheta=\frac{\kappa}{500d},\qquad\vartheta_1=\frac{\kappa}{200d}.
```
We shall choose, in this order, $`c_1\in(0,1)`$ depending on ϑ; $`\varrho\in(0,\frac1{32d}]`$ depending on κ, c<sub>1</sub>; an integer h ≥ 1 depending on ϑ; $`c_0\in(0,\frac1{32d}]`$ depending on ϑ<sub>1</sub>, ϱ, h; all depend also on (d,R,D). Finally there is an integer ν<sub>\*</sub>, which is assumed to be larger than a number ν<sub>0</sub> depending on (d,R,D,κ); "for ν<sub>\*</sub> large" refers to such conditions. At the end ν<sub>\*</sub> will be proportional to κ log(1/ε). Define
```math
N_0=\nu_*,\quad N_{i+1}=\lceil(1+\varrho)N_i\rceil,\quad\ell_i=N_{i+1}-N_i,\quad\rho_i=2^{N_i/(8d)}\qquad(i\ge0).
```
For ν<sub>\*</sub> large, $`\varrho N_i\le\ell_i\le2\varrho N_i`$ and $`N_{i+1}\le2N_i`$. The scales ν with $`N_i\le\nu<N_{i+1}`$ form the *block* i. A node v is *i-near* if $`\langle x(v)\rangle\le\rho_i`$ and *i-far* otherwise; a site j is *i-far* if $`\langle j\rangle>3\rho_i`$. For a set α of nodes with $`2^\nu\le|\alpha|<2^{\nu+1}`$, ν in block i, let

* m(α) be the number of i-far nodes in α,
* $`k_\alpha^{\rm f}`$ be the restriction of k<sub>α</sub> to the i-far sites, and $`w(\alpha)=\#\mathrm{supp}\,k_\alpha^{\rm f}`$.

We note: (i) there are at most $`C\rho_i^d=C2^{N_i/8}`$ sites which are not i-far. (ii) If j is i-far and $`|x(v)-j|\le R`$, then $`\langle x(v)\rangle\ge3\rho_i-R>2\rho_i`$ for ν<sub>\*</sub> large; so $`w(\alpha)\le K_Rm(\alpha)`$. (iii) If a node v is i-far, then $`N_i<8d\log_2\langle x(v)\rangle`$; hence
```math
\sum_{i:\,v\ i\text{-far}}\ell_i\le16d\log_2\langle x(v)\rangle,\qquad(4.4)
```
because the sum is at most $`N_{i_0+1}\le2N_{i_0}`$ for the largest such i<sub>0</sub>. In the same way $`\ell_i\le2\varrho N_i\le16d\varrho\log_2\langle j\rangle`$ if the site j is i-far.

**4.3 One divisor in a large scale.**

**Lemma 4.3.** There are constants C<sub>5</sub> and $`C_6\ge eK_R`$ such that for ν<sub>\*</sub> large, with probability at least $`1-C_\kappa\exp(-\frac12 2^{\nu_*/4})`$, the following holds for all i ≥ 0, all ν in block i and all k-trees α with $`2^\nu\le|\alpha|<2^{\nu+1}`$ and k<sub>α</sub> ≠ 0: with m = m(α), w = w(α),
```math
\lambda(\alpha)\le\vartheta m+2^{\nu/4}+C_5\,w\log\frac{C_6m}w\qquad(\text{the last term is }0\text{ if }w=0).\qquad(4.5)
```

*Proof.* Fix i, ν, m, w. We count the vectors k<sub>α</sub> which can occur. *The part* $`k_\alpha-k_\alpha^{\rm f}`$ is an integer vector on at most C2<sup>ν/8</sup> sites with $`|\cdot|_1\le D2^{\nu+1}`$; for ν<sub>\*</sub> large there are at most $`\exp(\frac142^{\nu/4})`$ such vectors.

*The part* $`k_\alpha^{\rm f}`$, w ≥ 1. Let $`Y_1,\dots,Y_c`$ be those connected components of the subgraph of α induced by its i-far nodes which contain a node with $`\langle x(v)\rangle>2\rho_i`$. By (ii) only nodes in ⋃Y<sub>l</sub> contribute to $`k^{\rm f}_\alpha`$. So $`\mathrm{supp}\,k^{\rm f}_\alpha\subset\bigcup_lS(Y_l)`$ and $`|k_\alpha^{\rm f}|_1\le Dm`$.

*Case I: α contains an i-near node.* Since α is connected, each Y<sub>l</sub> contains a node y<sub>l</sub> adjacent to an i-near node; so $`\langle x(y_l)\rangle\le\rho_i+2R`$. As Y<sub>l</sub> also contains a node with $`\langle x(v)\rangle>2\rho_i`$, $`|Y_l|\ge(\rho_i-2R)/2R\ge\rho_i/4R`$, hence $`c\le c_{\max}:=4Rm/\rho_i`$. For each l take a walk in the tree Y<sub>l</sub> which starts at y<sub>l</sub> and visits all nodes in $`2|Y_l|-2`$ steps; write the nodes of these walks one after the other: $`v_1,\dots,v_L`$, L ≤ 2m. For $`j\in\mathrm{supp}\,k^{\rm f}_\alpha`$ let t(j) be the smallest t with $`|x(v_t)-j|\le R`$, and enumerate $`\mathrm{supp}\,k^{\rm f}_\alpha=\{j_1,\dots,j_w\}`$ such that $`t(j_1)\le\dots\le t(j_w)`$; put t(j<sub>0</sub>) = 1 and $`j_0=x(v_1)`$. The set $`\mathrm{supp}\,k_\alpha^{\rm f}`$ is determined by the following data.

* The number c, the times at which the walks start, and the positions x(y<sub>l</sub>). The number of possibilities is at most $`\sum_{1\le c\le c_{\max}}\binom{2m}c(C\rho_i^d)^c\le e^{\varpi_im}`$ with $`\varpi_i:=\frac{4R}{\rho_i}(1+\log(C\rho_i^{d+1}))`$. (Use $`\binom{2m}c\le(2em/c)^c`$ and that (A/c)<sup>c</sup> increases for c < A/e.)
* The times t(j<sub>q</sub>): at most $`\binom{2m+w}w\le(e(2m+w)/w)^w`$ possibilities.
* The points j<sub>q</sub>. Let $`g_q=t(j_q)-t(j_{q-1})`$. If $`t(j_{q-1})`$ and t(j<sub>q</sub>) belong to the same walk, then $`|j_q-j_{q-1}|\le2R+2Rg_q`$; otherwise $`|j_q-x(y_l)|\le R+2Rg_q`$ for the walk l to which t(j<sub>q</sub>) belongs. So the number of possibilities is at most $`\prod_qC(1+g_q)^d\le C^w(1+2m/w)^{dw}`$, by the inequality of the arithmetic and geometric means.

Given the support, there are at most $`2^w\binom{Dm}w\le(2eDm/w)^w`$ vectors $`k^{\rm f}_\alpha`$. Since w ≤ K<sub>R</sub> m, the number of possible $`k^{\rm f}_\alpha`$ is at most $`\exp(\varpi_im+C_5w\log(C_6m/w))`$ with suitable C<sub>5</sub>, $`C_6\ge eK_R`$.

*Case II: all nodes of α are i-far.* Let v<sub>1</sub> be a node with minimal ⟨x(v<sub>1</sub>)⟩ and x = x(v<sub>1</sub>). We use one walk through α, starting at v<sub>1</sub>. For given x the number of possible $`k_\alpha^{\rm f}`$ is at most $`\exp(C_5w\log(C_6m/w))`$.

Let t<sub>0</sub> be the right side of (4.5). λ(α) > t<sub>0</sub> implies $`|\langle k_\alpha,\omega\rangle|<b_*(\alpha)^{-1}e^{-t_0}`$, where b<sub>\*</sub>(α) ≥ 1 and $`b_*(\alpha)^{-1}=\varepsilon^\kappa\langle x\rangle^{-d-\kappa}`$ in Case II. By (4.2), if ν<sub>\*</sub> is so large that ϖ<sub>i</sub> ≤ ϑ for all i, the probability that (4.5) is violated for some α with the given ν, m, w is at most
```math
\exp\bigl(\tfrac142^{\nu/4}+\varpi_im+C_5w\log\tfrac{C_6m}w\bigr)\cdot2e^{-t_0}\bigl(1+\textstyle\sum_x\varepsilon^\kappa\langle x\rangle^{-d-\kappa}\bigr)\le C_\kappa\exp(-\tfrac342^{\nu/4}).
```
(For w = 0 the same holds, with $`k^{\rm f}_\alpha=0`$.) There are at most C4<sup>ν</sup> pairs (m,w); summing over them and over ν ≥ ν<sub>\*</sub> we get the claim. □

Since $`\tau\log(C_6/\tau)\le C_6/e`$ for τ > 0, (4.5) implies, with $`C_7=1+C_5C_6/e`$,
```math
\lambda(\alpha)\le C_7\,(m(\alpha)+2^{\nu/4}).\qquad(4.6)
```

**4.4 Serious sets.** From now on let ω be such that (4.3) and (4.5) hold, and let 𝔥 be a hierarchy. We call α ∈ 𝒟<sub>ν</sub>, ν in block i, *serious* if
```math
m(\alpha)\ge2^{(1-c_0)\nu}\quad\text{and}\quad\lambda(\alpha)>2\vartheta m(\alpha)+2^{\nu/4}.
```
If α is not serious, then
```math
\lambda(\alpha)\le2C_72^{-c_0\nu}|\alpha|+3\vartheta\,m(\alpha).\qquad(4.7)
```
Indeed, if the first condition fails, use (4.6) and $`2^{\nu/4}\le2^{(1-c_0)\nu}\le2^{-c_0\nu}|\alpha|`$; if only the second fails, $`\lambda(\alpha)\le2\vartheta m(\alpha)+2^{\nu/4}\le3\vartheta m(\alpha)`$, as $`2^{\nu/4}\le\vartheta2^{\nu/2}\le\vartheta m(\alpha)`$ for ν<sub>\*</sub> large. If α is serious, then by (4.5) $`\vartheta m<C_5w\log(C_6m/w)`$. The function $`\tau\log(C_6/\tau)`$ is increasing on $`(0,C_6/e]`$ and $`w/m\le K_R\le C_6/e`$; hence there is $`c_1=c_1(\vartheta;d,R,D)\in(0,1)`$ with
```math
w(\alpha)\ge c_1m(\alpha),\qquad2\vartheta m(\alpha)<\lambda(\alpha)\le2C_7m(\alpha)\qquad(\alpha\text{ serious}).\qquad(4.8)
```

*Nested or disjoint.* Let α′ ∈ 𝒟<sub>ν′</sub>, α ∈ 𝒟<sub>ν</sub>, ν′ < ν. By (T2) α′ is connected by edges of step ≤ ν′ < ν, so it is contained in a ν-constituent; α is a union of ν-constituents. So α′ ⊂ α or α′∩α = ∅. For ν′ = ν the sets are disjoint or equal. Let 𝒮<sub>i</sub> be the set of all serious $`\alpha\in\bigcup_{N_i\le\nu<N_{i+1}}𝒟_\nu`$ and 𝒮<sub>i</sub><sup>max</sup> the set of its maximal elements with respect to inclusion. The sets in 𝒮<sub>i</sub><sup>max</sup> are pairwise disjoint, and every α ∈ 𝒮<sub>i</sub> is contained in exactly one $`A\in𝒮_i^{\max}`$.

*Constituents.* Every ν-constituent with ν ≥ N<sub>i</sub> is a union of N<sub>i</sub>-constituents; so every α ∈ 𝒟<sub>ν</sub> with ν in block i is a union of N<sub>i</sub>-constituents. For $`A\in𝒮_i^{\max}`$ and a site j let n<sub>A</sub>(j) be the number of N<sub>i</sub>-constituents ξ ⊂ A with j ∈ S(ξ). An i-far site j is *shared in A* if n<sub>A</sub>(j) ≥ 2. A set α ∈ 𝒮<sub>i</sub>, $`\alpha\subset A\in𝒮_i^{\max}`$, is *crowded* if at least half of the sites of $`\mathrm{supp}\,k_\alpha^{\rm f}`$ are shared in A, otherwise it is *free*.

**4.5 Crowded sets.** Let $`A\in𝒮^{\max}_i`$ and ν in block i. By (4.8), since the sets in 𝒟<sub>ν</sub> are disjoint unions of N<sub>i</sub>-constituents,
```math
\sum_{\alpha\in𝒟_\nu,\,\alpha\subset A\text{ crowded}}\lambda(\alpha)\le\frac{2C_7}{c_1}\sum_\alpha w(\alpha)\le\frac{4C_7}{c_1}\sum_\alpha\#\{j\in S(\alpha):j\text{ shared in }A\}\le\frac{4C_7}{c_1}\sum_{j\text{ shared in }A}n_A(j)\le\frac{8C_7}{c_1}\sum_{j\ i\text{-far}}(n_A(j)-1)^+ .
```
Let n<sub>i</sub>(j) be the number of all N<sub>i</sub>-constituents ξ of 𝔥 with j ∈ S(ξ). Each $`A\in𝒮^{\max}_i`$ is connected by edges of step < N<sub>i+1</sub>, so it lies in one N<sub>i+1</sub>-constituent. If Ξ is an N<sub>i+1</sub>-constituent with j ∈ S(Ξ) and n<sub>Ξ</sub>(j) is the number of N<sub>i</sub>-constituents ξ ⊂ Ξ with j ∈ S(ξ), then $`\sum_{A\subset\Xi}(n_A(j)-1)^+\le n_\Xi(j)-1`$, because the A's are disjoint. Summing over Ξ we get $`\sum_{A\in𝒮_i^{\max}}(n_A(j)-1)^+\le n_i(j)-n_{i+1}(j)`$. Therefore the sum of λ(α) over all crowded α of all blocks is at most
```math
\frac{8C_7}{c_1}\sum_i\ell_i\sum_{j\ i\text{-far}}(n_i(j)-n_{i+1}(j))\le\frac{8C_7}{c_1}\sum_j16d\varrho\,\log_2\langle j\rangle\;n_0(j)\le\frac{128\,d\,C_7K_R\,\varrho}{c_1}\sum_{v\in V}\bigl(\log_2\langle x(v)\rangle+\log_2(1+R)\bigr),
```
where we used that n<sub>i</sub>(j) is nonincreasing in i, the bound for ℓ<sub>i</sub> after (4.4), and $`n_0(j)\le\#\{v:|x(v)-j|\le R\}`$. *We choose $`\varrho\le\frac1{32d}`$ such that $`128\,d\,C_7K_R\,\varrho\,c_1^{-1}(1+\log_2(1+R))\le\kappa/8`$.* Then
```math
\sum_{\text{crowded }\alpha}\lambda(\alpha)\le\frac\kappa8\sum_{v\in V}(1+\log_2\langle x(v)\rangle).\qquad(4.9)
```

**4.6 Free sets.** *We choose*
```math
h=\Bigl\lceil\log_2\frac{8C_7}\vartheta\Bigr\rceil,\qquad c_0=\min\Bigl\{\frac1{32d},\ \frac{\vartheta_1\varrho}{8h(C_8+3)}\Bigr\},
```
where $`C_8=C_8(d,R,D)`$ is the constant which appears in the counting argument (c) below; it does not depend on $`\vartheta,\vartheta_1,c_1,\varrho,h,c_0`$.

**Lemma 4.4.** Consider the inequality
```math
\sum_{\alpha\in𝒮_i,\ \alpha\subset A,\ \alpha\text{ free}}\lambda(\alpha)\le\vartheta_1\,\ell_i\,m(A).\qquad(4.10)
```
For ν<sub>\*</sub> large, the probability that (4.5) holds (for all α as in Lemma 4.3) and that (4.10) is violated for some hierarchy, some i ≥ 0 and some $`A\in𝒮_i^{\max}`$ is at most $`C_\kappa\exp(-2^{\nu_*/2})`$.

*Proof.* Suppose that (4.5) holds and that (4.10) is violated for some 𝔥, i, A. Let 𝒜 be the set of free α ∈ 𝒮<sub>i</sub> with α ⊂ A, and n := m(A).

*(a) Selection of a subfamily.* For integers σ ≥ 0 let $`𝒜_\sigma=\{\alpha\in𝒜:2^\sigma\le m(\alpha)<2^{\sigma+1}\}`$. If $`\alpha\in𝒜_\sigma\cap𝒟_\nu`$, then $`2^{(1-c_0)\nu}\le m(\alpha)<2^{\sigma+1}`$ and $`2^\sigma\le m(\alpha)\le|\alpha|<2^{\nu+1}`$. So $`\sigma-1<\nu<(\sigma+1)/(1-c_0)`$ and $`\sigma\le\nu<N_{i+1}\le2N_i`$. The number of such integers ν is at most
```math
\frac{\sigma+1}{1-c_0}-(\sigma-1)+1\le2c_0(\sigma+1)+3\le5c_0N_i ,
```
if $`c_0\nu_*\ge4`$. Hence for every σ with 𝒜<sub>σ</sub> ≠ ∅ there is a ν<sub>σ</sub> such that $`𝒜'_\sigma:=𝒜_\sigma\cap𝒟_{\nu_\sigma}`$ satisfies $`\sum_{𝒜'_\sigma}\lambda\ge(5c_0N_i)^{-1}\sum_{𝒜_\sigma}\lambda`$. Moreover there is a residue class σ<sub>0</sub> modulo h such that $`𝒜':=\bigcup_{\sigma\equiv\sigma_0}𝒜'_\sigma`$ satisfies
```math
\sum_{\alpha\in𝒜'}\lambda(\alpha)\ge\frac1{5c_0hN_i}\sum_{\alpha\in𝒜}\lambda(\alpha)>\frac{\vartheta_1\ell_in}{5c_0hN_i}\ge\frac{\vartheta_1\varrho}{5c_0h}\,n .\qquad(4.11)
```
The sets of one 𝒜′<sub>σ</sub> are pairwise disjoint. Now we go through the σ ≡ σ<sub>0</sub> in decreasing order. When we come to σ, we choose for every α ∈ 𝒜′<sub>σ</sub> which has not been deleted before a site
```math
j_\alpha\in\mathrm{supp}\,k^{\rm f}_\alpha\quad\text{which is not shared in }A;
```
it exists since α is free and w(α) > 0. Then we delete all $`\alpha'\in\bigcup_{\sigma'<\sigma}𝒜'_{\sigma'}`$ with $`j_\alpha\in S(\alpha')`$. As j<sub>α</sub> is not shared, j<sub>α</sub> ∈ S(ξ) for exactly one N<sub>i</sub>-constituent ξ ⊂ A; every $`\alpha'\in𝒜'_{\sigma'}`$ is a union of N<sub>i</sub>-constituents; so $`j_\alpha\in S(\alpha')`$ if and only if ξ ⊂ α′, and this happens for at most one $`\alpha'\in𝒜'_{\sigma'}`$. By (4.8) the sum of λ(α′) over the sets deleted because of α is at most
```math
\sum_{\sigma'\le\sigma-h}2C_72^{\sigma'+1}\le8C_72^{\sigma-h}\le\vartheta2^\sigma\le\vartheta m(\alpha)\le\tfrac12\lambda(\alpha).
```
Let ℐ be the set of all α ∈ 𝒜′ which are not deleted. Then $`\sum_{𝒜'}\lambda\le\frac32\sum_{ℐ}\lambda`$, and by (4.11) and the choice of c<sub>0</sub>
```math
\sum_{\alpha\inℐ}\lambda(\alpha)\ge\frac{2\vartheta_1\varrho}{15c_0h}\,n\ge(C_8+3)\,n .\qquad(4.12)
```

*(b) Independence.* The vectors k<sub>α</sub>, α ∈ ℐ, are linearly independent. For let α ≠ α′ be in ℐ, $`\alpha\in𝒜'_\sigma,\alpha'\in𝒜'_{\sigma'}`$, and suppose $`k_{\alpha}(j_{\alpha'})\ne0`$. Then $`j_{\alpha'}\in S(\alpha)`$. If σ < σ′, α would have been deleted. If σ = σ′, then α∩α′ = ∅ and the only constituent ξ ⊂ A with $`j_{\alpha'}\in S(\xi)`$ is contained in α′, a contradiction. So σ > σ′. Therefore the square matrix $`(k_\alpha(j_{\alpha'}))_{\alpha,\alpha'\inℐ}`$ is triangular if ℐ is ordered by σ, and its diagonal elements k<sub>α</sub>(j<sub>α</sub>) are not 0.

*(c) Counting.* We bound the number of families $`(k_\alpha,l_\alpha)_{\alpha\inℐ}`$, $`l_\alpha:=\lfloor\lambda(\alpha)\rfloor`$, which can occur for given i and n. All bounds below hold for ν<sub>\*</sub> large. Let $`A\in𝒟_{\nu_A}`$. As A is serious, $`n\ge2^{(1-c_0)\nu_A}\ge2^{(1-c_0)N_i}`$; with $`\nu_A<N_{i+1}\le2N_i`$ and $`N_{i+1}\le(1+\varrho)N_i+1`$ this gives
```math
|A|<2^{\nu_A+1}\le2^{1+2c_0N_i}\,n,\qquad n\le|A|<2^{\nu_A+1}\le2^{(1+\varrho)N_i+1}.\qquad(4.13)
```
The sets of 𝒜′<sub>σ</sub> are disjoint subsets of A with m(α) ≥ 2<sup>σ</sup>, so $`\#𝒜'_\sigma\le n2^{-\sigma}`$; and $`2^{\sigma+1}>2^{(1-c_0)N_i}`$ if 𝒜′<sub>σ</sub> ≠ ∅. Hence, using (4.13),
```math
\#ℐ\le4n\,2^{-(1-c_0)N_i}\le8\cdot2^{(\varrho+c_0)N_i}.\qquad(4.14)
```
By (T4) for A the number of edges e ⊂ A with s(e) ≥ N<sub>i</sub> is at most $`\sum_{\nu'\ge N_i}4|A|2^{-\nu'}=8|A|2^{-N_i}\le e_i:=16\cdot2^{-(1-2c_0)N_i}n`$. The N<sub>i</sub>-constituents contained in A are the connected components of A after deletion of these edges.

Let $`Y_1,\dots,Y_c`$ be the components of the subgraph of A induced by the i-far nodes which contain a node with $`\langle x(v)\rangle>2\rho_i`$. As in the proof of Lemma 4.3, $`k^{\rm f}_\alpha`$ is, for every α ⊂ A, the restriction of $`\sum_{v\in\alpha\cap\bigcup Y_l}k(v)`$ to the i-far sites.

*Case I: A contains an i-near node.* Then $`c\le4Rn/\rho_i`$ and each Y<sub>l</sub> has a node y<sub>l</sub> with $`\langle x(y_l)\rangle\le\rho_i+2R`$. *Case II: all nodes of A are i-far.* Then |A| = n, and c = 1, Y<sub>1</sub> = A (some $`k^{\rm f}_\alpha`$ is not 0); in this case let α<sub>1</sub> be a fixed element of ℐ and x the position of a node of α<sub>1</sub> with minimal ⟨x(v)⟩. We count the families as ordered lists, in Case II with α<sub>1</sub> as the first member. For every isomorphism class of $`(Y_1,\dots,Y_c)`$ we fix one representative, so that its nodes and edges have names. The list is determined by the following data.

1. The k-trees $`Y_1,\dots,Y_c`$. In Case I there are at most $`n\,2^{2n}\,(C\rho_i^d)^{4Rn/\rho_i}C_3^n\le e^{Cn}`$ possibilities (number c, sizes, positions of the y<sub>l</sub>, k-trees). In Case II there are at most C<sub>3</sub><sup>n</sup> possibilities for given x.
2. The set of the edges of ⋃Y<sub>l</sub> which have step ≥ N<sub>i</sub>: at most $`(n+1)^{\lfloor e_i\rfloor}\le e^n`$ possibilities, since $`e_i\log(n+1)\le16\cdot2^{-(1-2c_0)N_i}\,3N_i\,n\le n`$. After deletion of these edges ⋃Y<sub>l</sub> falls into at most c+e<sub>i</sub> connected pieces. Each piece is contained in one N<sub>i</sub>-constituent; so for every α ∈ ℐ the set $`\alpha\cap\bigcup Y_l`$ is a union of pieces.
3. The number #ℐ ≤ n, and for each α ∈ ℐ the set of the pieces contained in α: at most $`n2^{(c+e_i)\#ℐ}`$ possibilities. By (4.14) and $`\varrho+c_0\le\frac1{16d}`$, $`\frac{4Rn}{\rho_i}\#ℐ\le32R\,2^{(\varrho+c_0-\frac1{8d})N_i}n\le n`$ and $`e_i\#ℐ\le n`$; in Case II $`c\,\#ℐ=\#ℐ\le n`$. So there are at most e<sup>3n</sup> possibilities. Data 1-3 determine all $`k^{\rm f}_\alpha`$.
4. The vectors $`k_\alpha-k_\alpha^{\rm f}`$, α ∈ ℐ: integer vectors on at most $`C2^{N_i/8}`$ sites with $`|\cdot|_1\le D|\alpha|\le D2^{2N_i}`$. There are at most $`\exp(CN_i2^{N_i/8}\#ℐ)\le e^n`$ possibilities, by the first inequality in (4.14).
5. The integers $`l_\alpha\in[0,2C_72^{2N_i}]`$: at most $`(3C_72^{2N_i})^{\#ℐ}\le e^n`$ possibilities.

Altogether there are at most $`e^{C_8n}`$ families (in Case II: for each x), with $`C_8=C_8(d,R,D)`$.

*(d) Conclusion.* For α ∈ ℐ, $`|\langle k_\alpha,\omega\rangle|\le b_*(\alpha)^{-1}e^{-l_\alpha}`$, where $`b_*(\alpha)^{-1}\le1`$, and $`b_*(\alpha_1)^{-1}=\varepsilon^\kappa\langle x\rangle^{-d-\kappa}`$ in Case II. By (b), (4.2) and (4.12) the probability that this holds for a given family is at most
```math
2^{\#ℐ}e^{-\sum_{ℐ}l_\alpha}\le(2e)^{\#ℐ}e^{-(C_8+3)n}\le e^{-(C_8+2)n},
```
in Case II with the additional factor $`\varepsilon^\kappa\langle x\rangle^{-d-\kappa}`$. We sum over the families, over x ∈ J in Case II, over the integers $`n\ge2^{(1-c_0)N_i}\ge2^{N_i/2}`$ and over i ≥ 0. The result is at most $`C_\kappa\sum_i\sum_{n\ge2^{N_i/2}}e^{-2n}\le C_\kappa\exp(-2^{\nu_*/2})`$. □

**4.7 Proof of Proposition 4.2.** For given ε let $`\nu_*=\lfloor\kappa\log(1/\varepsilon)/(2C_4)\rfloor`$. This tends to ∞ as ε → 0, so all conditions "ν<sub>\*</sub> large" are satisfied for $`\varepsilon\le\varepsilon_1(d,R,D,\kappa)`$. Let ω be such that (4.3), (4.5) and (4.10) hold; by 4.1(c), Lemma 4.3 and Lemma 4.4 the probability of the complement is at most $`p_1(\varepsilon)=C_\kappa\bigl(\varepsilon^\kappa+\exp(-\frac122^{\nu_*/4})+\exp(-2^{\nu_*/2})\bigr)\to0`$ (for ε > ε<sub>1</sub> put p<sub>1</sub>(ε) = 1). Let 𝔥 be a hierarchy. Then:

* scales ν < ν<sub>\*</sub>: by (4.3) and since the sets of 𝒟<sub>ν</sub> are disjoint, $`\sum_{\nu<\nu_*}\sum_{\alpha\in𝒟_\nu}\lambda(\alpha)\le C_4\nu_*\#V\le\frac\kappa2\log\frac1\varepsilon\,\#V`$;
* scales ν ≥ ν<sub>\*</sub>, sets which are not serious: by (4.7), the disjointness, and (4.4) their sum is at most $`\sum_{\nu\ge\nu_*}2C_72^{-c_0\nu}\,\#V+3\vartheta\sum_v16d\log_2\langle x(v)\rangle\le\#V+\frac{48}{500}\kappa\sum_v\log_2\langle x(v)\rangle`$ for ν<sub>\*</sub> large;
* crowded sets: (4.9);
* free sets: by (4.10), the disjointness of the $`A\in𝒮^{\max}_i`$, and (4.4) their sum is at most $`\vartheta_1\sum_i\ell_i\#\{v:v\ i\text{-far}\}\le16d\,\vartheta_1\sum_v\log_2\langle x(v)\rangle=\frac{16}{200}\kappa\sum_v\log_2\langle x(v)\rangle`$.

Since $`\log_2s=\log s/\log2\le\frac32\log s`$ for s ≥ 1 and $`\frac32(\frac{48}{500}+\frac18+\frac{16}{200})<\frac12`$, the total sum is at most $`(\frac\kappa2\log\frac1\varepsilon+2)\#V+\frac\kappa2\sum_v\log\langle x(v)\rangle`$, which is at most the right side of (4.1) if $`\kappa\log(1/\varepsilon)\ge4`$. □

*Remark (the simple case of large M).* The bound (4.3) alone gives a loss of $`e^{C_4}`$ per node in every scale. The point of 4.3-4.6 is that for the nodes at x only the scales $`\nu\lesssim16d\log_2\langle x\rangle`$ matter, and that in these scales the average loss per node and scale is as small as we want.

## 5. Good frequencies and their tori

From now on M > d is fixed and
```math
\kappa:=\min\Bigl\{\frac1{20},\frac{M-d}{10}\Bigr\},\qquad b_x:=\varepsilon^{-\kappa}\langle x\rangle^{d+\kappa},\qquad q:=M-d-5\kappa\ge\frac{M-d}2,\qquad n_1:=\Bigl\lceil\frac{d+1}q\Bigr\rceil+1 .
```
Constants C depend on (d,R,D,M). "For small ε" means for $`0<\varepsilon\le\varepsilon_2(d,R,D,M)`$; the finitely many conditions of this kind are independent of j, T, N, ω. For n ≥ 1 let 𝒦<sub>j</sub><sup>(n)</sup> be the set of all $`k\inℤ^J\setminus\{0\}`$ with $`\mathrm{supp}\,k\subset B(j,(2n+1)R)`$, $`|k|_1\le Dn`$. If T is a rooted tree at j with |T| ≤ n, then $`|x(v)-j|\le2Rn`$ for all its nodes, and $`k_\alpha\in𝒦^{(n)}_j`$ for its marks.

**5.1 The good set.** Fix numbers γ<sub>k</sub> > 0 ($`k\inℤ^J\setminus\{0\}`$ finitely supported; this set is countable) with $`\sum_k\gamma_k\le1`$. Let 𝒢 = 𝒢<sub>ε</sub> be the set of all $`\omega\in[0,1]^J`$ with

* (G1) $`|\langle k,\omega\rangle|\ge\varepsilon\gamma_k`$ for all finitely supported $`k\inℤ^J\setminus\{0\}`$;
* (G2) (4.1) holds for all hierarchies;
* (G3) $`|\langle k,\omega\rangle|\ge\varepsilon^\kappa\langle j\rangle^{-d-\kappa}`$ for all j ∈ J, $`k\in𝒦_j^{(n_1)}`$, and $`\displaystyle\sum_{j\in J}\sum_{k\in𝒦_j^{(n_1)}}\Bigl(\frac{\varepsilon\langle j\rangle^{-M}}{|\langle k,\omega\rangle|}\Bigr)^2\le\varepsilon`$.

**Lemma 5.1.** $`ℙ(𝒢)\ge1-p_2(\varepsilon)`$ with p<sub>2</sub>(ε) → 0, p<sub>2</sub> depending only on (d,R,D,M).

*Proof.* (G1) fails with probability at most 2ε by (4.2), (G2) with probability at most p<sub>1</sub>(ε). The first part of (G3) fails with probability at most $`\sum_j\#𝒦_j^{(n_1)}2\varepsilon^\kappa\langle j\rangle^{-d-\kappa}\le C\varepsilon^\kappa`$. If X = ⟨k,ω⟩, then $`ℙ(|X|\le s)\le2s`$, so for δ ∈ (0,1] we have $`𝔼(X^{-2}1_{|X|\ge\delta})\le\int_0^{\delta^{-2}}2\tau^{-1/2}d\tau=4/\delta`$. With $`\delta=\varepsilon^\kappa\langle j\rangle^{-d-\kappa}`$ the expectation of the double sum in (G3), restricted to the event that the first part holds, is at most $`C\sum_j\varepsilon^2\langle j\rangle^{-2M}\varepsilon^{-\kappa}\langle j\rangle^{d+\kappa}\le C\varepsilon^{2-\kappa}`$, because $`2M-d-\kappa>d`$. So the double sum is > ε with probability at most Cε<sup>1−κ</sup>. □

*Finite volume.* Let $`\Lambda_N=B(0,N)`$, and let $`𝒢_N\subset[0,1]^{\Lambda_N}`$ be defined by the same conditions, restricted to $`k\inℤ^{\Lambda_N}`$, to hierarchies with $`x(v)\in\Lambda_N^\circ`$ for all v, and to j ∈ Λ<sub>N</sub>. On the set where (G1) holds, each λ(α) is a continuous function of ω; hence 𝒢<sub>N</sub> is compact. If ω ∈ 𝒢, then $`(\omega_j)_{j\in\Lambda_N}\in𝒢_N`$. So the Lebesgue measure of 𝒢<sub>N</sub> is at least 1−p<sub>2</sub>(ε).

**5.2 Bounds for the terms.** For $`T\in𝒯^z_j\cup𝒯^u_j`$ put
```math
g_T:=\beta_\infty^{|T|}|c_T|\frac{\prod_{(\nu,\iota,\alpha)\in𝒟(T)}b_*(\alpha)}{\prod_{v\ne o}a_{x(v)}^2b_{x(v)}},\qquad𝔴_T:=\prod_{v\ne o}\beta_\infty^{-1}\varepsilon^{1-5\kappa}\langle x(v)\rangle^{-q}.
```
By Proposition 3.5, $`\sum_{T\in𝒯_j^z}g_T\le C_2a_j`$ and $`\sum_{T\in𝒯_j^u}g_T\le C_2/b_j`$. Let ω ∈ 𝒢<sub>N</sub> and $`T\in𝒯_j(\Lambda_N)`$, or ω ∈ 𝒢. For each mark, $`|\langle k_\alpha,\omega\rangle|^{-1}\le b_*(\alpha)e^{\lambda(\alpha)}`$. Applying (G2) to the two hierarchies of T (ι = 0, 1) we get $`\prod_\alpha e^{\lambda(\alpha)}\le\prod_{v\ne o}\varepsilon^{-2\kappa}\langle x(v)\rangle^{2\kappa}`$, and since $`\varepsilon a_x^2b_x=\varepsilon^{1-\kappa}\langle x\rangle^{-(M-d-\kappa)}`$,
```math
\varepsilon^{|T|}|c_T|\,|\mathrm d'_T(\omega)|\le g_T\prod_{v\ne o}\beta_\infty^{-1}\varepsilon^{1-3\kappa}\langle x(v)\rangle^{-(M-d-3\kappa)}\le g_T\,𝔴_T.\qquad(5.1)
```
As $`1-5\kappa\ge\frac34`$, for small ε and all T with |T| = n ≥ 1
```math
D(1+n)^2(1+2Rn)^{d+1}\,𝔴_T\le D(1+n)^2(1+2Rn)^{d+1}(\beta_\infty^{-1}\varepsilon^{1/4})^n\varepsilon^{n/2}\le\varepsilon^{n/2}.\qquad(5.2)
```
So the series
```math
K_j(\theta)=a_je^{-i\theta_j}+\sum_{T\in𝒯_j^z}\varepsilon^{|T|}c_T\,\mathrm d'_T(\omega)e^{i\langle k_T,\theta\rangle},\qquad U_j=\sum_{T\in𝒯_j^u}\varepsilon^{|T|}c_T\,\mathrm d'_T(\omega)\qquad(\omega\in𝒢)\qquad(5.3)
```
converge absolutely, even with the additional factors $`(1+|T|)^2`$ (U<sub>j</sub> is real by Proposition 3.5.1), and the same holds, with the same bounds, for the series $`K_j^{\Lambda_N},U_j^{\Lambda_N}`$ at ζ = ε if ω ∈ 𝒢<sub>N</sub>.

**Proposition 5.2.** Let ε be small.

1. $`|U_j(\omega)|\le C\varepsilon\langle j\rangle^{-M}`$ for ω ∈ 𝒢, j ∈ J; and $`\sum_{T}\varepsilon^{|T|}|c_T\,\mathrm d'_T(\omega)|\le C\varepsilon\langle j\rangle^{-M}`$ for ω ∈ 𝒢<sub>N</sub>, where T runs through $`𝒯_j^u(\Lambda_N)`$.
2. Let ω ∈ 𝒢 and v := ω+U(ω). Then the map K in (5.3) is continuous and injective, $`t\mapsto K(\theta+t\omega)`$ solves (0.1) for every θ ∈ 𝕋<sup>J</sup>, and $`|K_j(\theta)-a_je^{-i\theta_j}|\le C\varepsilon^{1/2}a_j`$.

*Proof.* *1.* Let $`T\in𝒯_j^u`$. If |T| = 1, T has no mark by Proposition 3.5.3, and the sum of these terms is at most $`C\varepsilon\sup\{a_{x}^2:|x-j|\le2R\}\le C\varepsilon a_j^2`$ by Proposition 3.5.2 with b ≡ 1. If |T| ≥ 2, at least two nodes v ≠ o satisfy $`|x(v)-j|\le4R`$, since T is connected. So by the first inequality in (5.1) the sum of these terms is, for small ε, at most
```math
\frac{C_2}{b_j}\,C\varepsilon^{2(1-3\kappa)}\langle j\rangle^{-2(M-d-3\kappa)}=C\varepsilon^{2-5\kappa}\langle j\rangle^{-(2M-d-5\kappa)}\le C\varepsilon\langle j\rangle^{-M}.
```

*2.* The last bound follows from (5.1), (5.2). *Equation.* First let Λ = Λ<sub>N</sub>; the restriction of ω is in 𝒢<sub>N</sub>. All series in Proposition 3.5.1 converge absolutely at ζ = ε in the norm "sum of the moduli of the Fourier coefficients", which is submultiplicative; for the left side note that $`|\langle k_T,\omega\rangle|\le|k_T|_1\le D|T|+1`$. So the identity between the coefficients of all powers of ζ implies the identity for ζ = ε. Now let N → ∞. For fixed j all x with |x−j| ≤ R belong to Λ<sub>N</sub><sup>∘</sup> for large N, and $`K_l^{\Lambda_N}\to K_l`$, $`\omega\cdot\partial_\theta K_l^{\Lambda_N}\to\omega\cdot\partial_\theta K_l`$, $`U_j^{\Lambda_N}\to U_j`$ in the same norm, for each l. Hence
```math
\omega\cdot\partial_\theta K_j=-iv_jK_j-i\varepsilon\sum_{|x-j|\le R}\frac{\partial P_x}{\partial\bar z_j}(K,\overline K),
```
where the left side is the series (5.3) differentiated term by term. Since $`\frac{d}{dt}e^{i\langle k,\theta+t\omega\rangle}=i\langle k,\omega\rangle e^{i\langle k,\theta+t\omega\rangle}`$ and the differentiated series converges uniformly, $`\frac d{dt}K_j(\theta+t\omega)=(\omega\cdot\partial_\theta K_j)(\theta+t\omega)`$. This is (0.1).

*Continuity.* Each K<sub>j</sub> is a uniformly convergent series of continuous functions of finitely many θ<sub>l</sub>.

*Injectivity.* Let dist be the distance in 𝕋, and $`\Delta:=\sup_l\mathrm{dist}(\theta_l,\theta'_l)`$. Write $`K_j(\theta)=a_je^{-i\theta_j}(1+\chi_j(\theta))`$, $`\chi_j(\theta)=a_j^{-1}\sum_T\varepsilon^{|T|}c_T\mathrm d'_T(\omega)e^{i\langle k_T+e_j,\theta\rangle}`$; here $`|k_T+e_j|_1\le D|T|`$, as $`k(o)=-e_j`$. By (5.1), (5.2), $`|\chi_j|\le C\varepsilon^{1/2}`$ and $`|\chi_j(\theta)-\chi_j(\theta')|\le C\varepsilon^{1/2}\Delta`$. If K(θ) = K(θ′), then $`(e^{-i\theta_j}-e^{-i\theta'_j})(1+\chi_j(\theta))=e^{-i\theta'_j}(\chi_j(\theta')-\chi_j(\theta))`$, hence $`\frac2\pi\mathrm{dist}(\theta_j,\theta'_j)\cdot\frac12\le C\varepsilon^{1/2}\Delta`$ for all j, so $`\Delta\le C\varepsilon^{1/2}\Delta`$ and Δ = 0 for small ε. □

## 6. The law of v = ω+U(ω); end of the proof of Theorem 1

For N ∈ ℕ and j ∈ Λ<sub>N</sub> let
```math
V_N(\omega)_j=\omega_j+U_j^{(N)}(\omega),\qquad U_j^{(N)}(\omega)=\sum_{T\in𝒯_j^u(\Lambda_N),\,|T|\le N}\varepsilon^{|T|}c_T\,\mathrm d'_T(\omega),\qquad\omega\in𝒢_N .
```
This is a finite sum of rational functions, whose denominators do not vanish on 𝒢<sub>N</sub>; so it is defined and smooth in an open neighbourhood O<sub>N</sub> of the compact set 𝒢<sub>N</sub> in $`ℝ^{\Lambda_N}`$. It is real valued: the condition |T| ≤ N is a truncation in powers of ζ, so $`U_j^{(N)}(\omega)`$ is real by Proposition 3.5.1 for all ω ∈ O<sub>N</sub> with ⟨k,ω⟩ ≠ 0 for all $`k\inℤ^{\Lambda_N}\setminus\{0\}`$; these ω are dense in O<sub>N</sub>, and U<sup>(N)</sup><sub>j</sub> is continuous. Thus $`V_N:O_N\toℝ^{\Lambda_N}`$.

**Lemma 6.1.** For small ε and all N, V<sub>N</sub> is injective on 𝒢<sub>N</sub>.

*Proof.* Let $`\omega,\omega'\in𝒢_N`$ and $`\eta=\max_j|\omega_j-\omega_j'|`$. Let $`T\in𝒯^u_j(\Lambda_N)`$, let $`\alpha_1,\dots,\alpha_p`$ be the sets in its marks (enumerated with multiplicity), and $`X_i=\langle k_{\alpha_i},\omega\rangle`$, $`X_i'=\langle k_{\alpha_i},\omega'\rangle`$. Then
```math
\Bigl|\prod_i\frac1{X_i}-\prod_i\frac1{X'_i}\Bigr|\le\sum_{s=1}^p\prod_{i< s}\frac1{|X'_i|}\cdot\frac{|X_s-X_s'|}{|X_sX'_s|}\cdot\prod_{i>s}\frac1{|X_i|},\qquad|X_s-X'_s|\le D|T|\eta .
```
We have $`|X_i|^{-1}\le b_*(\alpha_i)e^{\lambda(\alpha_i)(\omega)}`$, similarly for X′<sub>i</sub>, and only the factor b<sub>\*</sub>(α<sub>s</sub>) occurs twice. As λ ≥ 0, (G2) for ω and for ω′ and for ι = 0, 1 gives the bound $`\prod_{v\ne o}\varepsilon^{-4\kappa}\langle x(v)\rangle^{4\kappa}`$ for the product of all exponentials. Moreover $`b_*(\alpha_s)\le(1+2R|T|)^{d+1}b_j`$, because α<sub>s</sub> contains a node within distance 2R|T| of j. Since p < |T|,
```math
\varepsilon^{|T|}|c_T|\,|\mathrm d'_T(\omega)-\mathrm d'_T(\omega')|\le\eta\,D|T|^2(1+2R|T|)^{d+1}\,b_jg_T\,𝔴_T\le\eta\,b_jg_T\,\varepsilon^{|T|/2}\qquad(6.1)
```
by (5.2). The terms with |T| = 1 do not depend on ω. Summing over T we get $`|U_j^{(N)}(\omega)-U_j^{(N)}(\omega')|\le C_2\varepsilon\eta\le\frac12\eta`$ for all j. So $`V_N(\omega)=V_N(\omega')`$ implies η ≤ ½η, η = 0. □

**Lemma 6.2.** There is p<sub>3</sub>(ε) → 0, depending only on (d,R,D,M), such that for small ε, all N and all ω ∈ 𝒢<sub>N</sub>
```math
\sum_{j,l\in\Lambda_N}\Bigl|\frac{\partial U_j^{(N)}}{\partial\omega_l}(\omega)\Bigr|\le p_3(\varepsilon),\qquad\text{and hence}\qquad|\det DV_N(\omega)-1|\le e^{p_3(\varepsilon)}-1 .
```

*Proof.* With the notation above, $`\sum_l|\partial_{\omega_l}\mathrm d'_T|\le\sum_{i=1}^p|k_{\alpha_i}|_1|X_i|^{-1}|\mathrm d'_T|\le D|T|\sum_{i=1}^p|X_i|^{-1}|\mathrm d'_T|`$. Trees without marks (p = 0), in particular those with |T| = 1, give nothing; so let p ≥ 1.

*(a) $`n=|T|\ge n_1`$.* As in the proof of Lemma 6.1 (with ω′ = ω) the contribution of T is at most $`Dn^2(1+2Rn)^{d+1}b_jg_T𝔴_T`$. We need decay in j. If $`n\le\langle j\rangle/4R`$, then $`\langle x(v)\rangle\ge\langle j\rangle-2Rn\ge\langle j\rangle/2`$ for all v, so $`𝔴_T\le(2^q\beta_\infty^{-1}\varepsilon^{3/4})^n\langle j\rangle^{-qn}`$, where $`qn\ge qn_1\ge d+1`$. If $`n>\langle j\rangle/4R`$, then $`𝔴_T\le(\beta_\infty^{-1}\varepsilon^{3/4})^n`$ and $`\varepsilon^{n/4}\le\varepsilon^{\langle j\rangle/16R}`$. For small ε we have $`Dn^2(1+2Rn)^{d+1}(2^q\beta_\infty^{-1}\varepsilon^{1/4})^n\le1`$ for all n ≥ 1. So the contribution of T is at most $`b_jg_T\,\varepsilon^{1/4}(\langle j\rangle^{-d-1}+\varepsilon^{\langle j\rangle/16R})`$. Since $`\sum_{T\in𝒯_j^u}b_jg_T\le C_2`$, the sum over T and j is at most Cε<sup>1/4</sup>.

*(b) $`2\le n=|T|<n_1`$.* Here we use Proposition 3.5.2 with b ≡ 1: $`|c_T|\le C_2\beta_\infty^{-n}\prod_{v\ne o}a_{x(v)}^2\le Ca_j^{2n}`$, because $`|x(v)-j|\le2Rn_1`$. The number of such T for given j is at most C, and p ≤ n−1 by Proposition 3.5.3. Let $`Y=\max_i|X_i|^{-1}`$. Since $`|X_i|\le|k_{\alpha_i}|_1\le Dn_1`$, Dn<sub>1</sub>Y ≥ 1, and so $`|X_i|^{-1}|\mathrm d'_T|\le Y^{p+1}\le(Dn_1Y)^n`$. Hence the contribution of T is at most $`C(\varepsilon a_j^2Y)^n`$. By the first part of (G3), $`\varepsilon a_j^2Y\le\varepsilon^{1-\kappa}\langle j\rangle^{-(M-d-\kappa)}\le1`$. As n ≥ 2, the contribution is at most
```math
C(\varepsilon a_j^2Y)^2\le C\sum_{k\in𝒦_j^{(n_1)}}\Bigl(\frac{\varepsilon\langle j\rangle^{-M}}{|\langle k,\omega\rangle|}\Bigr)^2
```
(the sum over those k which are supported in Λ<sub>N</sub>). By the second part of (G3) the sum over T and j is at most Cε.

This proves the first claim. For a matrix $`L=(L_{jl})_{j,l\in\Lambda_N}`$ we have $`\det(1+L)=\sum_{S\subset\Lambda_N}\det(L_{jl})_{j,l\in S}`$ and $`|\det(L_{jl})_{j,l\in S}|\le\prod_{j\in S}\sum_l|L_{jl}|`$, so $`|\det(1+L)-1|\le\prod_j(1+\sum_l|L_{jl}|)-1\le\exp(\sum_{j,l}|L_{jl}|)-1`$. □

**6.3 The measure of the image.** Let $`𝒢_N^\flat=\{\omega\in𝒢_N:V_N(\omega)\in[0,1]^{\Lambda_N}\}`$, a compact set. By Proposition 5.2.1, $`|V_N(\omega)_j-\omega_j|\le C\varepsilon\langle j\rangle^{-M}`$. So for $`\omega\in𝒢_N\setminus𝒢_N^\flat`$ there is a j such that ω<sub>j</sub> has distance $`\le C\varepsilon\langle j\rangle^{-M}`$ from {0,1}. This has probability at most $`\sum_j2C\varepsilon\langle j\rangle^{-M}\le C\varepsilon`$, since M > d. Therefore $`\mathrm{Leb}(𝒢_N^\flat)\ge1-p_2(\varepsilon)-C\varepsilon`$.

For small ε, $`\det DV_N\ne0`$ on 𝒢<sub>N</sub>. By the inverse function theorem and compactness, 𝒢<sup>♭</sup><sub>N</sub> is a finite disjoint union of Borel sets each of which has a neighbourhood on which V<sub>N</sub> is a diffeomorphism onto its image. The images of these sets are disjoint by Lemma 6.1. So the change of variables formula gives
```math
\mathrm{Leb}\bigl(V_N(𝒢_N^\flat)\bigr)=\int_{𝒢_N^\flat}|\det DV_N|\,d\omega\ge(2-e^{p_3(\varepsilon)})(1-p_2(\varepsilon)-C\varepsilon)=:1-p(\varepsilon),\qquad p(\varepsilon)\to0 .
```

**6.4 The limit N → ∞.** Let $`𝒱_N=\{v\in[0,1]^J:(v_j)_{j\in\Lambda_N}\in V_N(𝒢^\flat_N)\}`$, a closed set with $`ℙ(𝒱_N)\ge1-p(\varepsilon)`$ for the uniform product measure, and
```math
𝒱=\limsup_{N\to\infty}𝒱_N=\bigcap_{N'}\bigcup_{N\ge N'}𝒱_N .
```
𝒱 is a Borel set and $`ℙ(𝒱)\ge\limsup_Nℙ(𝒱_N)\ge1-p(\varepsilon)`$.

Let v ∈ 𝒱. There are $`N_1<N_2<\dots`$ and $`\omega^{(r)}\in𝒢_{N_r}`$ with $`v_j=\omega^{(r)}_j+U_j^{(N_r)}(\omega^{(r)})`$ for $`j\in\Lambda_{N_r}`$. Passing to a subsequence we may assume that $`\omega_j^{(r)}\to\omega_j\in[0,1]`$ for every j ∈ J.

*ω ∈ 𝒢.* For fixed k the inequality (G1) involves finitely many coordinates and holds for ω<sup>(r)</sup> if r is large; so it holds for ω. In particular ⟨k,ω⟩ ≠ 0 for all k, and all λ(α) and $`|\langle k,\omega\rangle|^{-1}`$ are continuous at ω. So (4.1) for a fixed hierarchy, the first part of (G3) for fixed j, k, and the second part of (G3) for every finite partial sum pass to the limit.

*v = ω+U(ω).* Fix j. For every n there are only finitely many $`T\in𝒯_j^u`$ with |T| ≤ n; they belong to $`𝒯_j^u(\Lambda_{N_r})`$ for large r, and $`\mathrm d'_T(\omega^{(r)})\to\mathrm d'_T(\omega)`$. By (5.1), (5.2) the sums of the terms with |T| > n are at most $`C_2b_j^{-1}\varepsilon^{n/2}`$, for all r and for ω. Hence $`U_j^{(N_r)}(\omega^{(r)})\to U_j(\omega)`$ and $`v_j=\omega_j+U_j(\omega)`$.

By Proposition 5.2, (G1) and $`a_j=\langle j\rangle^{-M/2}`$, all assertions of Theorem 1 hold for this v, with the torus K of (5.3). $`\blacksquare`$

## 7. Remarks

**7.1 What this does and does not settle.**

* The Claim is proved for all M > d, all d ≥ 1, all finite ranges R and degrees D, without gauge invariance. In addition $`\omega_j-v_j=O(\varepsilon\langle j\rangle^{-M})`$, the relative error of the amplitudes is $`O(\varepsilon^{1/2})`$, and the exceptional probability is O(ε<sup>κ</sup>) with $`\kappa=\min\{\frac1{20},\frac{M-d}{10}\}`$: in the proof $`p_1(\varepsilon)=O(\varepsilon^\kappa)`$ (the other two terms in 4.7 are smaller than every power of ε, because $`2^{\nu_*}`$ is of the order of a positive power of 1/ε), $`p_2=O(\varepsilon^\kappa)`$, $`p_3=O(\varepsilon^{1/4})`$, so $`p(\varepsilon)=O(\varepsilon^\kappa)`$. Hence the weaker versions which were also asked for are contained in Theorem 1.
* Of the numbers a<sub>j</sub> the proof uses only $`a_x^2\le\Gamma a_{x'}^2`$ for $`|x-x'|\le2R`$ and $`a_j^2\le\langle j\rangle^{-M}`$. So the same proof applies to every such profile of actions a<sub>j</sub><sup>2</sup> (for example $`a_j^2=A_j\langle j\rangle^{-M}`$ with A<sub>j</sub> between two positive constants, after an obvious change of constants); this is a remark and not used.
* Not settled: M ≤ d, actions without decay, infinite range couplings, couplings of degree 2 (linear hopping), other distributions of the v<sub>j</sub>. The restriction M > d is used in three places: $`\varepsilon a_x^2b_x\le1`$ (one divisor $`\langle x\rangle^{-d-\kappa}`$ per node), $`\sum_j\varepsilon\langle j\rangle^{-M}<\infty`$ (6.3), and 2M−κ > 2d in Lemma 5.1.
* Nothing is claimed about the measure (in phase space) of the union of the tori, or about the stability of the tori.

**7.2 Uniformity.** The points where a constant could depend on something it must not depend on:

* *Site and volume:* the norms are suprema over sites of sums over trees through the site; Lemma 2.3 only uses K<sub>R</sub>, D, Γ.
* *KAM step:* the losses in step ν are powers of (1+ν), compensated by $`\varsigma_\nu=\exp(-2^\nu/(64(1+\nu)^2))`$ (the resulting β<sub>∞</sub> and ε<sub>0</sub> are absurdly small; nothing was optimised); the factor p<sup>p</sup>/p! in Lemma 3.3 appears only once because F and E are always estimated at level 4.
* *Small divisors* do not occur in Sections 2 and 3: the coefficients c<sub>T</sub> do not depend on ω.
* *Entropy:* the constant C<sub>8</sub> in 4.6 must not depend on c<sub>0</sub>, because c<sub>0</sub> is chosen after C<sub>8</sub>. The numbers of possibilities in the items 2-5 of (c) are at most e<sup>6n</sup> as soon as ν<sub>\*</sub> is larger than a number depending on all parameters; and ν<sub>\*</sub> → ∞ as ε → 0.

**7.3 Steps which I regard as delicate.**

1. Property (T4) and its proof in Lemma 3.2: in the step ν only $`O(|T|2^{-\nu})`$ edges are created. This needs that every new edge belongs to a cluster F or E with at least 2<sup>ν</sup> nodes. For this reason the averages ⟨G⟩<sub>uy</sub> are removed by E<sub>2</sub>; otherwise the equation for the shift E<sub>1</sub> would be an implicit one, with arbitrarily many edges in one step.
2. The selection of the family ℐ in 4.6(a) and the counting in 4.6(c), in particular that the entropy is e<sup>O(n)</sup> with n the number of *far* nodes, not the number |A| of all nodes, which can be larger.
3. The telescoping sum in 4.5, which takes care of sites which are visited many times.
4. For M close to d: the number of marks is ≤ |T|−1 in U<sub>j</sub> (Lemma 3.4), and small trees in Lemma 6.2 must be treated by the expectation in (G3), not by the worst case bound.

If one is content with $`M\ge M_0(d,R,D)`$, the steps 2-4 are not needed: see Appendix A.

**7.4 What is due to others.** The question is from J. Bourgain, *Recent progress on quasi-periodic lattice Schrödinger operators and Hamiltonian partial differential equations*, Russian Math. Surveys 59:2 (2004), 231-246, Section 3 (quoted here from the statement that was given to me; I have not seen the text). It is repeated in J. Bourgain, *Nonlinear Schrödinger equation with a random potential*, Illinois J. Math. 50 (2006), 183-188 ("the case of polynomial decay rate remains open"; read in the web text of doi 10.1215/ijm/1258059474), and as Problem 1 in X. Yuan, *KAM theorems and open problems for infinite dimensional Hamiltonian with short range*, arXiv:1212.4559 (2012). The earlier results for faster decay are due to J. Fröhlich, T. Spencer, C. E. Wayne, J. Stat. Phys. 42 (1986), 247-274, and J. Pöschel, Comm. Math. Phys. 127 (1990), 351-393 (known to me from that statement and from the introduction of arXiv:1212.4559). For a different model, the quintic NLS on the circle with a random Fourier multiplier, tori with polynomially decaying actions |j|<sup>−M</sup>, M > 4, are announced in Z. Tong, Y. Li, arXiv:2610.22072v4 (20 December 2026, unrefereed; I have read the introduction only); that paper mentions for lattices only a result with site dependent coupling strengths (arXiv:2508.13501). Its introduction (1.4.2) also announces the strategy to prescribe the frequencies, to construct a counterterm by a Newton iteration and to recover the frequencies from the potential, with one tree vertex per order; so this general strategy is not new here. I have found no paper which treats the question answered here; this was a short search and not a complete one.

The general ideas - quadratically convergent KAM schemes, counterterms with a fixed final frequency, spatial structure, counting of small divisors along trees - are classical. No theorem from the literature is used in the proof except textbook facts (inverse function theorem, change of variables, Fatou's lemma, the number of plane trees and, in Appendix A, of connected sets of lattice sites). In particular no step rests on an unrefereed text. The organisation of the scheme by trees with an ω-independent bound (Section 3), Proposition 4.2 and its proof, and the comparison of the laws of v and ω in Section 6 were found for this proof.

**7.5 Computer checks (not a part of the proof).** (a) The formal scheme of Section 3 (formulas (3.2), (3.3)) was carried out in exact arithmetic modulo the prime 998244353: (i) three sites in a chain, a non gauge invariant interaction with terms of degree 4, 5 and 6, steps ν = 0, 1, orders ≤ 3; (ii) two sites, a non gauge invariant interaction of degree 4, steps ν = 0, 1, 2, orders ≤ 7; (iii) three sites in a chain, the same interaction as in (ii), steps ν = 0, 1, 2, orders ≤ 5. In all cases all terms of degree ≤ 1 of the transformed Hamiltonian vanish up to these orders (Lemma 3.1), and identity 1 of Proposition 3.5 holds up to these orders for all sites. (b) In example (ii) the coefficient of ζ<sup>n</sup> in U<sub>j</sub> is, for n ≤ 4, homogeneous in ω of degree exactly −(n−1), in accordance with Lemma 3.4 (where equality holds) and with the scaling (ω,ε) → (λω,λε). (c) Properties (T2), (T3), (T4) and the number of marks (Lemmas 3.2, 3.4) were tested on about 440000 random trees with up to 140 nodes which were generated by the rules (3.2), (3.4), steps ν = 0, …, 4. No violation was found. (d) Two agents, who saw only this text, checked it line by line (one Sections 0-3, 6.1, 6.2, the other Sections 4-6). They found no error; their corrections (one missing limit argument in Proposition 3.5, the remark that V<sub>N</sub> is real valued, and small inaccuracies) are included. They also repeated the tests (a)-(c) with their own programs, among them an implementation of the scheme with explicit trees, and tested the combinatorial steps of Section 4 on random and adversarial hierarchies. This is no substitute for an independent referee. The scripts are `check_scheme.py`, `check_scheme3.py`, `check_scheme4.py`, `pole_order.py`, `check_trees.py`.

**7.6 Supplements (added on 31 December 2026 after an outside audit, written by the auditor; not a part of the blind proof).** They complete the comparison with the statement on the public sheet. Apart from the remark on p(ε) in Theorem 1 nothing above depends on them.

(a) *The rate for M close to d.* For d < M < d+½ the exponent κ in p(ε) = Cε<sup>κ</sup> is smaller than 1/20. This can be avoided. Put $`\kappa_1=\frac1{20}\ge\kappa`$, replace b by $`b_x=\varepsilon^{-\kappa_1}\langle x\rangle^{d+\kappa}`$ in 1.4 and in Sections 4, 5, 6, and leave κ, ν<sub>\*</sub>, q and the inequality (4.1) unchanged. (1.3) holds as before. Of b Section 4 uses only that $`b_x\ge1`$ is an increasing function of ⟨x⟩, and the sum $`\sum_xb_x^{-1}`$, which is now at most $`C_\kappa\varepsilon^{\kappa_1}`$; so (4.3), and with it Proposition 4.2, holds with probability at least $`1-C_\kappa\varepsilon^{\kappa_1}`$. The first condition in (G3) becomes $`|\langle k,\omega\rangle|\ge\varepsilon^{\kappa_1}\langle j\rangle^{-d-\kappa}`$, and the proof of Lemma 5.1 gives $`p_2(\varepsilon)\le C\varepsilon^{\kappa_1}`$. The powers of ε with the exponents 1−κ (before (5.1) and in Lemma 6.2(b)), 1−3κ, 1−5κ (in 5.2) and 2−5κ (in Proposition 5.2) become those with 1−κ<sub>1</sub>, 1−κ<sub>1</sub>−2κ, 1−κ<sub>1</sub>−4κ and 2−κ<sub>1</sub>−4κ. As $`\kappa_1+4\kappa\le\frac14`$, all estimates remain true. So $`p(\varepsilon)=C\varepsilon^{1/20}`$ is possible in Theorem 1 for every M > d, with C = C(d,R,D,M).

(b) *A fixed system.* Let M > d and (P<sub>x</sub>) be as in Section 0, and put ε = 1 in (0.1). There are C and c > 0, depending only on (d,R,D,M), and for almost every $`v\in[0,1]^J`$ there is A<sub>0</sub>(v) > 0 such that for every A ∈ (0,A<sub>0</sub>(v)) the system has a torus with the properties 1 and 2 of Theorem 1, $`|\omega_j-v_j|\le CA\langle j\rangle^{-M}`$ and $`\bigl||z_j|^2-A\langle j\rangle^{-M}\bigr|\le CA^{1+c}\langle j\rangle^{-M}`$ on the torus, for all j. *Proof.* The substitution $`z=A^{1/2}\zeta`$ turns the system into (0.1) for ζ with ε = A and with the polynomials $`A^{-2}P_x(A^{1/2}\zeta)`$; a coefficient of degree q is multiplied by $`A^{q/2-2}\le1`$. For A ≤ ε<sub>0</sub> let 𝒱(A) be the set which Theorem 1 gives for this system; $`ℙ(𝒱(A))\ge1-CA^\kappa`$. Let Q = ⌈2/κ⌉ and $`A_i=i^{-Q}`$. Since $`\sum_iA_i^\kappa<\infty`$, almost every v lies in 𝒱(A<sub>i</sub>) for all i ≥ i<sub>0</sub>(v). For $`A_{i+1}<A\le A_i`$ take the torus which belongs to A<sub>i</sub>. On it $`|z_j|^2=A_i\langle j\rangle^{-M}(1+O(A_i^{1/2}))`$, and $`1\le A_i/A\le(1+1/i)^Q\le1+C/i\le1+CA^{1/Q}`$. □

(c) *Fourier coefficients, analyticity in t.* Let σ > 0. For $`T\in𝒯^z_j`$ we have $`|k_T+e_j|_1\le D|T|`$. So (5.1) and (5.2), with the additional factor $`e^{\sigma D|T|}`$, give for $`\varepsilon\le\varepsilon_0(d,R,D,M,\sigma)`$ that $`K_j(\theta)=a_je^{-i\theta_j}\bigl(1+\sum_l\chi_{j,l}e^{i\langle l,\theta\rangle}\bigr)`$ with $`\sum_l|\chi_{j,l}|e^{\sigma|l|_1}\le C\varepsilon^{1/2}`$ for all j. Since $`0\le\omega_j\le1`$, every component of $`t\mapsto K(\theta+t\omega)`$ is an almost periodic function which extends to a bounded holomorphic function in the strip |Im t| < σ.

## Appendix A. A short proof for large M (independent of 4.2-4.7)

This appendix proves Theorem 1 for $`M\ge M_0(d,R,D)`$ by a short argument (one union bound and a deterministic estimate) instead of Proposition 4.2. Of Section 4 it uses only Definition 4.1, the notion of a k-tree, (4.2) and the remark "Nested or disjoint" in 4.4, which rests on (T2) alone. It is logically not needed, but it gives the theorem for large M without the more delicate parts of Section 4. λ(α) and hierarchies are defined as in Definition 4.1.

**Proposition A.1.** There is $`C_9=C_9(d,R,D)`$ such that for 0 < κ ≤ 1, with probability at least $`1-C_\kappa\varepsilon^\kappa`$, for all hierarchies
```math
\sum_{\nu\ge0}\sum_{\alpha\in𝒟_\nu}\lambda(\alpha)\le C_9\sum_{v\in V}(1+\log\langle x(v)\rangle).\qquad\text{(A.1)}
```

*Proof.* For a finite set α of nodes let μ<sub>α</sub>(x) be the number of v ∈ α with x(v) = x, and $`X(\alpha)=\{x:\mu_\alpha(x)\ge1\}`$.

*Step 1.* With probability at least $`1-C_\kappa\varepsilon^\kappa`$ we have, for every k-tree α with k<sub>α</sub> ≠ 0,
```math
\lambda(\alpha)\le C\sum_{x\in X(\alpha)}(1+\log\mu_\alpha(x)).\qquad\text{(A.2)}
```
X = X(α) is connected in the graph on J with edges $`|x-x'|\le2R`$; there are at most C<sup>p</sup> such sets with p elements which contain a given point. Let $`S=\bigcup_{x\in X}B(x,R)`$. For $`0\ne k\inℤ^S`$ put $`t(X,k)=C'p+2\sum_{j\in S}\log(1+|k_j|)`$. By (4.2) the probability that $`|\langle k,\omega\rangle|<(\min_Xb_x)^{-1}e^{-t(X,k)}`$ for some X, k is at most $`\sum_{x_0}2\varepsilon^\kappa\langle x_0\rangle^{-d-\kappa}\sum_pC^pe^{-C'p}\bigl(\sum_{l\inℤ}(1+|l|)^{-2}\bigr)^{K_Rp}\le C_\kappa\varepsilon^\kappa`$ if C′ is large. Otherwise $`\lambda(\alpha)\le t(X,k_\alpha)`$. Since $`|(k_\alpha)_j|\le D\sum_{|x-j|\le R}\mu_\alpha(x)\le DK_R\max_{|x-j|\le R}\mu_\alpha(x)`$, this implies (A.2).

*Step 2.* For $`\mu:J\to\{0,1,2,\dots\}`$ with finite support and $`|\mu|=\sum\mu(x)`$ let $`\Psi(\mu)=\log\bigl(|\mu|!/\prod_x\mu(x)!\bigr)\ge0`$. Then

* (i) $`\Psi(\mu+\mu')\ge\Psi(\mu)+\Psi(\mu')`$, because $`\prod_x\binom{\mu(x)+\mu'(x)}{\mu(x)}\le\binom{|\mu|+|\mu'|}{|\mu|}`$;
* (ii) there is c > 0 such that, if $`\mu=\mu_1+\mu_2`$ and $`\frac14|\mu|\le|\mu_1|\le\frac34|\mu|`$, then $`\Psi(\mu)-\Psi(\mu_1)-\Psi(\mu_2)\ge c\sum_{x:\mu(x)\ge1}(1+\log\mu(x))-\log(|\mu|+1)`$;
* (iii) $`\Psi(\mu)\le\sum_x\mu(x)\log(1/p(x))`$ for every probability distribution p > 0 on J, by the multinomial theorem; with $`p(x)=c\langle x\rangle^{-d-1}`$ this gives $`\Psi(\mu)\le\sum_x\mu(x)(C+(d+1)\log\langle x\rangle)`$.

For (ii) let n = |μ|, $`n_1=|\mu_1|`$, $`p=n_1/n\in[\frac14,\frac34]`$. The left side is the logarithm of
```math
\frac{\binom n{n_1}p^{n_1}(1-p)^{n-n_1}}{\prod_x\binom{\mu(x)}{\mu_1(x)}p^{\mu_1(x)}(1-p)^{\mu(x)-\mu_1(x)}} .
```
The numerator is at least 1/(n+1), since n<sub>1</sub> = np is the most probable value of the binomial distribution with parameters n, p. A binomial probability with parameters m ≥ 1, p is at most $`\max(p,1-p)\le\frac34`$ (condition on the first m−1 trials) and at most $`C m^{-1/2}`$ (its characteristic function has modulus $`\le e^{-cmt^2}`$ on [−π,π]). As $`\log\max(\frac43,m^{1/2}/C)\ge c(1+\log m)`$ for all m ≥ 1, (ii) follows.

*Step 3.* Let ω be such that (A.2) holds, and let 𝔥 be a hierarchy. We consider only the sets in $`𝒟^{\rm ev}=\bigcup_{\nu\text{ even}}𝒟_\nu`$; odd ν are treated in the same way. Two such sets are nested or disjoint (see 4.4; this uses only (T2)). For α ∈ 𝒟<sub>ν</sub>, ν even, let $`\alpha_1,\alpha_2,\dots`$ be the maximal elements among the sets of 𝒟<sup>ev</sup> properly contained in α. They belong to scales ≤ ν−2, so $`|\alpha_i|<2^{\nu-1}\le\frac12|\alpha|`$. If |α| ≥ 2, then α is the disjoint union of the α<sub>i</sub> and of single nodes, that is, of parts of size ≤ ½|α|, and these parts can be collected in two groups, each of size between ¼|α| and ¾|α|. (If there is a part of size ≥ ¼|α| it is one of the groups; otherwise we add parts until the size ¼|α| is reached.) Since Ψ = 0 for a single node, (i), (ii) and (A.2) give
```math
\lambda(\alpha)\le C\Bigl(\Psi(\mu_\alpha)-\sum_i\Psi(\mu_{\alpha_i})+\log(|\alpha|+1)\Bigr),
```
and this is trivially true also for |α| = 1. We sum over all $`\alpha\in𝒟^{\rm ev}`$. The terms Ψ telescope: only the maximal elements α of 𝒟<sup>ev</sup> remain, and by (i) the sum is at most CΨ(μ<sub>V</sub>), which is estimated by (iii). Finally $`\#𝒟_\nu\le2^{-\nu}\#V`$, so $`\sum_\alpha\log(|\alpha|+1)\le\sum_\nu(\nu+1)2^{-\nu}\#V\le C\,\#V`$. □

**Corollary A.2.** Theorem 1 holds for all $`M\ge M_0:=2d+2+4C_9`$.

*Proof.* We repeat Sections 5 and 6 with $`\kappa=\frac1{20}`$, with (A.1) instead of (4.1) in (G2), without (G3), and with $`q:=M-d-\kappa-4C_9\ge d+1`$, $`𝔴_T:=\prod_{v\ne o}\beta_\infty^{-1}e^{4C_9}\varepsilon^{1-\kappa}\langle x(v)\rangle^{-q}`$. For the two hierarchies of a tree T we have $`\prod_\alpha e^{\lambda(\alpha)}\le\prod_{v\ne o}e^{2C_9}\langle x(v)\rangle^{2C_9}`$. So (5.1) (with the middle term $`g_T\prod_{v\neq o}\beta_\infty^{-1}e^{2C_9}\varepsilon^{1-\kappa}\langle x(v)\rangle^{-(M-d-\kappa-2C_9)}`$), (5.2), (6.1) and Proposition 5.2 hold as before; in the proof of Proposition 5.2.1 the terms with |T| ≥ 2 are at most $`Cb_j^{-1}\varepsilon^{2(1-\kappa)}\langle j\rangle^{-2(M-d-\kappa-2C_9)}=C\varepsilon^{2-\kappa}\langle j\rangle^{-(2M-d-\kappa-4C_9)}\le C\varepsilon\langle j\rangle^{-M}`$, because $`M\ge d+\kappa+4C_9`$. In Lemma 6.2 part (a) applies to all |T| ≥ 2, as q ≥ d+1, and part (b) is not needed. The rest of Section 6 is unchanged. □
