*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). It decides no case of the question of P035. The proof uses three more texts of this folder: `NOTE-REDUCTION-TO-ARCS.md` ([R]), `NOTE-LAW-IN-A-BOX.md` ([B]) and, through [B], `NOTE-FLOWS-ARBITRARY-SLICES.md` ([V]). Five other AI agents, who had no part in writing the four texts, divided them and audited them in a hostile way. The reports on this text are `AUDIT-PLANE-UNIFORM-MODULI-4.md` (Sections 0 to 4 and 8, and [R]) and `AUDIT-PLANE-UNIFORM-MODULI-5.md` (Sections 3 to 7); the reports on [B] and [V] are `AUDIT-PLANE-UNIFORM-MODULI-3.md` ([B], and Sections 13 to 19 of [V]), `AUDIT-PLANE-UNIFORM-MODULI-1.md` (Sections 1 to 7 of [V]) and `AUDIT-PLANE-UNIFORM-MODULI-2.md` (Sections 0, 8 to 12 and 20 to 22 of [V]). The verdicts on this text are "valid with minor fixes" (Sections 0 to 4 and 8) and "valid" (Sections 3 to 7), given Theorem 1.2, that is Proposition B of [B]. No gap and no circle in the choice of the parameters was found. One intermediate bound in the proof of Theorem P⁺ was not justified and could be wrong by at most $`2\varepsilon`$; this is repaired by a division by $`1+2\varepsilon`$. The other corrections are missing half-sentences, the removal of a finite set of points in Section 2.1, a sentence on measurability in 4.4, references, and formal corrections of the author. No statement was changed. The reports contain second derivations of Proposition 1.1, of the crossing of curves in Lemma 2.4, of Lemma 4.1, of the main cases of Proposition 5.2 and of Lemma 6.1. References to unpublished texts were replaced or removed, and for display on GitHub the formulas have another typographic form than in the audited version. The text is divided into two files. There is no independent proof of the whole. The text is not refereed, and no human has checked it. sha256 of the audited version: a5f2f6d3272c7bba4e6ad6287115ed538c39b0b17f954f88a04b61c099a50009.*

# Lipschitz functions on the plane: the Dunford–Pettis property does not fail with uniform moduli

(Problem P035, Bourgain's question on the Dunford–Pettis property of the biduals of the spaces $`C^{(k)}(𝕋^d)`$, here for $`k=1`$, $`d=2`$. Inputs from other texts in this folder: (i) `NOTE-REDUCTION-TO-ARCS.md`, called [R]; (ii) the lateral law, in the form of Proposition B of `NOTE-LAW-IN-A-BOX.md`, called [B]. [B] rests on the text `NOTE-FLOWS-ARBITRARY-SLICES.md`, called [V]. The rest is proved here. **So the proof of Theorem P consists of the four texts together.**)

**Contents.** This text is divided into two files, because GitHub shows only a limited number of formulas in one file.

| Section | File |
|---|---|
| 0. Result | this file |
| 1. Inputs | this file |
| 2. Strands | this file |
| 3. Levels | this file |
| 4. Squares, laws, and the function $`V`$ | this file |
| 5. Comparison of two strand points | [`NOTE-PLANE-UNIFORM-MODULI-2.md`](NOTE-PLANE-UNIFORM-MODULI-2.md) |
| 6. All scales of one strand, and the function $`𝖴_J`$ | [`NOTE-PLANE-UNIFORM-MODULI-2.md`](NOTE-PLANE-UNIFORM-MODULI-2.md) |
| 7. End of the proof of Theorem P | [`NOTE-PLANE-UNIFORM-MODULI-2.md`](NOTE-PLANE-UNIFORM-MODULI-2.md) |
| 8. A stronger form, and remarks | [`NOTE-PLANE-UNIFORM-MODULI-2.md`](NOTE-PLANE-UNIFORM-MODULI-2.md) |

## 0. Result

Let $`\mathrm{Lip}_0(ℝ^2)`$ be the space of the real Lipschitz functions on $`ℝ^2`$ (Euclidean metric) which vanish at $`0`$, with the Lipschitz constant as norm. Let $`M_F,M_G:ℕ\toℕ`$, $`0<\delta\le1`$. An $`(M_F,M_G,\delta)`$-*system of length* $`N`$ in a Banach space $`X`$ consists of $`f_1,\dots,f_N\in B_X`$, $`y_1,\dots,y_N\in B_{X^*}`$ with $`|\langle f_l,y_l\rangle|\ge\delta`$ for all $`l`$ and
```math
\#\{l:|\langle f_l,u\rangle|>1/r\}\le M_F(r)\ (u\in B_{X^*}),\qquad\#\{l:|\langle g,y_l\rangle|>1/r\}\le M_G(r)\ (g\in B_X),\qquad r\inℕ .\qquad(0.1)
```

**Theorem P.** *For all $`M_F,M_G,\delta`$ there is $`N_0`$ such that $`\mathrm{Lip}_0(ℝ^2)`$ contains no $`(M_F,M_G,\delta)`$-system of length $`N\ge N_0`$.* (The proof uses Proposition B of [B].)

The proof gives more: the second modulus $`M_G`$ is not needed, if one looks at the averages $`\frac1n\sum_{l\in J}y_l`$; see Theorem P⁺ in Section 8.

**Corollary.** (a) *The same is true for $`W^{1,\infty}(𝕋^2)`$ and for $`C^{(1)}(𝕋^2)^{**}`$.* (b) *Call a sequence $`(x_l)`$ in a Banach space uniformly weakly null if for every $`r\inℕ`$ there is $`M(r)`$ such that $`\#\{l:|\langle x_l,u\rangle|>1/r\}\le M(r)`$ for all functionals $`u`$ of norm $`\le1`$. Let $`X`$ be one of the spaces in (a). If $`(f_l)`$ in $`X`$ and $`(y_l)`$ in $`X^*`$ are uniformly weakly null, then $`\langle f_l,y_l\rangle\to0`$.* (c) *For every $`\Gamma`$ there is $`N`$ such that there are no operators $`a:\ell_2^N\to X`$, $`b:X\to\ell_2^N`$ with $`ba=\mathrm{id}`$ and $`\|a\|\|b\|\le\Gamma`$.*

*Proof from Theorem P.* (a) *$`X=W^{1,\infty}(𝕋^2)`$.* Let $`(\chi_j)_{j\le M}`$ be a smooth partition of unity on $`𝕋^2`$ with small supports, and let $`\tilde\chi_j`$ be smooth with a small support and $`\tilde\chi_j=1`$ on $`\mathrm{supp}\,\chi_j`$. We consider the supports as subsets of $`ℝ^2`$ which do not contain $`0`$. For at least $`N/M`$ labels $`l`$ one has $`|\langle\chi_jf_l,y_l\rangle|\ge\delta/M`$ with the same $`j`$. For these $`l`$ the functions $`\chi_jf_l\in\mathrm{Lip}_0(ℝ^2)`$ and the functionals $`g\mapsto\langle\tilde\chi_jg,y_l\rangle`$ on $`\mathrm{Lip}_0(ℝ^2)`$, divided by a constant, are a system with the moduli $`M_F(Cr),M_G(Cr)`$ and with $`c\delta`$. *$`Z^{**}`$, $`Z=C^{(1)}(𝕋^2)`$.* Let $`(x_l),(y_l)`$ be a system in $`Z^{**}`$. By the principle of local reflexivity for $`Z^{***}=(Z^*)^{**}`$, and then for $`Z^{**}`$, there are $`y_l^\circ\in B_{Z^*}`$, $`x_l^\circ\in B_Z`$ with $`|\langle x_l^\circ,y_l^\circ\rangle|\ge\frac\delta2`$, which satisfy (0.1) with $`M_F(2r),M_G(2r)`$ [a functional on the span of the $`y_l`$ of norm $`\le1+\varepsilon`$ is approximated by elements of $`(1+\varepsilon)B_{Z^{**}}`$, by Goldstine's theorem]. Let $`\sigma_m:W^{1,\infty}(𝕋^2)\to Z`$ be contractions given by convolution with $`\sigma_mz\to z`$ for $`z\in Z`$. Then $`(x_l^\circ)`$, $`(y_l^\circ\circ\sigma_m)`$ is, for large $`m`$, a system in $`W^{1,\infty}(𝕋^2)`$ with $`\frac\delta4`$. (b) Uniformly weakly null sequences are bounded, by the uniform boundedness principle; after division by constants, which changes only the moduli and $`\delta`$, they lie in the unit balls. Then a subsequence with $`|\langle f_l,y_l\rangle|\ge\delta`$ would give systems of every length with the same moduli. (c) $`f_l=\|a\|^{-1}a(e_l)`$, $`y_l=\|b\|^{-1}b^*(e_l)`$ is an $`(M,M,\Gamma^{-1})`$-system with $`M(r)=r^2`$. $`\square`$

**What is not decided.** Bourgain's question asks for the DPP of $`C^{(k)}(𝕋^d)^{**}`$, $`d\ge2`$. If the DPP fails, there are weakly null sequences with $`\langle f_l,y_l\rangle\not\to0`$; but weakly null sequences need not be uniformly weakly null. Theorem P says that for $`(k,d)=(1,2)`$ a counterexample cannot be uniform. It does not say that $`C^{(1)}(𝕋^2)^{**}`$ has the DPP. (*Added on 31 December 2026:* this is proved in `NOTE-DUNFORD-PETTIS-PLANE.md`, Theorem Q.)

**Idea.** For a random set $`J`$ of $`n`$ labels the functional $`\frac1n\sum_{l\in J}y_l`$ is small, so it is almost a sum of closed curves, and it suffices to construct for typical $`J`$ a function $`𝖴_J`$ with an *absolute* Lipschitz constant at the good points of one curve, whose derivative along the curve is close to that of $`f_l`$ on the part with the label $`l`$ ([R], Proposition 4, and Section 1.1 below). The curves give a measure on arcs ("strands") that does not depend on $`J`$. For strands which are graphs over one axis and which all cross the region under consideration, the law of [B] gives $`𝖴_J=\sum_{l\in J}f_l+W_J`$, where $`W_J`$ is almost constant along most strands. Here we organize the strands of all lengths and directions. They are divided into phases with constant direction, and they are admitted level by level: a strand is admitted when its length is no longer small compared with a scale which is given by the older strands and by the longest strands which are not yet admitted. Every point of a strand uses one law only, in a square which is small compared with its length. The laws are normalized by constants, which are values of the function that belongs to the older strands. The main point is that two strands have to be compared only at distances which are small compared with their lengths, and that at such distances only two consecutive levels are present (Lemma 3.1). Where strands of different directions meet, nothing has to be constructed, because there $`\sum_{l\in J}f_l`$ itself is good ([R], Lemma 6).

## 1. Inputs

### 1.1. The reduction ([R])
Suppose that for every $`N`$ there is an $`(M_F,M_G,\delta)`$-system of length $`N`$ in $`\mathrm{Lip}_0(ℝ^2)`$. As in [R], Section 1, we may assume $`\langle f_l,y_l\rangle\ge\delta`$, and that the $`y_l`$ are finitely supported measures $`\sum_{\sigma\in\Sigma_l}\pi_l(\sigma)(\delta_{q_\sigma}-\delta_{p_\sigma})`$ with $`\sum\pi_l(\sigma)|q_\sigma-p_\sigma|\le1`$ (with new $`\delta`$, $`M_G`$); $`𝒟_l`$ is the disjoint union of the segments $`[p_\sigma,q_\sigma]`$, $`\sigma\in\Sigma_l`$, and $`v_l`$ is $`\pi_l(\sigma)`$ times the length on them. For $`n\le N`$ let $`J`$ be a random set of $`n`$ labels, uniformly distributed, $`\varepsilon_n=\inf_r(\frac1r+\frac{M_G(r)}n)\to0`$, and $`ℙ^l=ℙ(\,\cdot\,|\,l\in J)`$.

Let $`0<\varepsilon'\le\frac18`$, $`0<\varkappa<1`$, $`h_0>0`$. [R], Section 3, gives for every $`J`$ a finite set $`𝒞_J`$ of chains with weights; their arcs are polygons $`A:[0,|A|]\toℝ^2`$, parametrized by length, $`(\varepsilon',h_0)`$-chord-arc: $`|A(s)-A(s')|\ge\varepsilon'|s-s'|`$ if $`|s-s'|>h_0`$. Moreover: a measure $`\Lambda`$ on the finite set $`𝒜`$ of all arcs of all $`J`$, $`\sum_A\Lambda(A)|A|\le2`$; labels $`\lambda_A(s)\in\{1,\dots,N\}\cup\{\mu\}`$; for $`\lambda_A(s)=l`$ a point $`z_A(s)\in𝒟_l`$ with the position $`A(s)`$, such that $`A'(s)`$ is the direction of the segment of $`z_A(s)`$; and a function $`r^*`$ on $`\bigcup𝒟_l`$ such that for almost every $`z\in𝒟_l`$ under $`ℙ^l`$ an arc of $`T_J`$ through $`z`$, chosen with probability proportional to its weight $`w_J`$, as in [R], Section 3, is longer than $`r^*(z)`$ with probability at most $`\varkappa`$. Let $`𝒵`$ be the set of all $`\zeta=(A,s)`$ with $`\lambda_A(s)\ne\mu`$, $`|A|\ge r^*(z_A(s))`$, with the measure $`\Lambda\otimes ds`$, which we also denote by $`\lambda`$; $`x(\zeta)=A(s)`$, $`l(\zeta)=\lambda_A(s)`$, $`z(\zeta)=z_A(s)`$, $`|\zeta|=|A|`$. [R], Proposition 3: for almost every $`z\in𝒟_l`$ there is a probability $`\varpi_z`$ on $`\{\zeta\in𝒵:z(\zeta)=z\}`$ such that for measurable $`g\ge0`$
```math
\int\Bigl(\int g\,d\varpi_z\Bigr)dv_l(z)\le\frac N\varkappa\int_{\{l(\zeta)=l\}}g\,d\lambda .\qquad(1.1)
```
($`\varpi_z`$ gives $`\zeta=(A,s)`$ a weight proportional to $`\Lambda(A)`$. By the proof of [R], Proposition 3, for $`z`$ on the segment of $`\sigma\in\Sigma_l`$ the sum of these $`\Lambda(A)`$ is at least $`\frac{\varkappa\pi_l(\sigma)}N`$; this is (1.1).) If $`g=g_J`$ depends on $`J`$, we take the mean over $`l\in J`$ and over $`J`$; since $`ℙ(l\in J)=n/N`$,
```math
𝔼_J\frac1n\sum_{l\in J}\int\Bigl(\int g_J\,d\varpi_z\Bigr)dv_l(z)\le\frac1\varkappa\int_{𝒵}𝔼^{l(\zeta)}[g_J(\zeta)]\,d\lambda(\zeta).\qquad(1.2)
```

**Proposition 1.1.** *Let $`A_0\ge1`$, and suppose that $`A_0(\varepsilon_n+6\varepsilon')<\frac\delta4`$ and $`\varkappa\le\frac\delta{32A_0}`$. Let $`\beta_0=\frac{\varkappa\delta}{64A_0}`$. Then it is impossible that for some $`N`$, some $`h_0`$ and every $`J`$ there are a measurable set $`𝖦_J\subset𝒵`$ and a function $`𝖴_J:𝖦_J\toℝ`$ with*

(P1) $`|𝖴_J(\zeta)-𝖴_J(\zeta')|\le A_0|x(\zeta)-x(\zeta')|`$ *for $`\zeta,\zeta'\in𝖦_J`$ with $`|x(\zeta)-x(\zeta')|\le4\min(|\zeta|,|\zeta'|)`$;*

(P2) $`\int_{𝒵}𝔼^{l(\zeta)}\bigl[𝟏_{𝖦_J}(\zeta)\,|\partial𝖴_J(\zeta)-(f_{l(\zeta)}\circ A)'(s)|\bigr]d\lambda\le\beta_0`$, *where for $`\zeta=(A,s)`$ $`\partial𝖴_J(\zeta)`$ is the derivative of $`𝖴_J(A,\cdot)`$ at $`s`$ relative to $`\{s':(A,s')\in𝖦_J\}`$; it exists almost everywhere on $`𝖦_J`$ by (P1);*

(P3) $`\int_{𝒵}ℙ^{l(\zeta)}(\zeta\notin𝖦_J)\,d\lambda\le\beta_0`$.

*Proof.* This follows from [R], Proposition 4. Let $`𝒞\in𝒞_J`$, and let $`G_{𝒞}`$ be the set of the points $`(A,s)`$ of $`𝒞`$ with $`\lambda_A(s)=l\ne\mu`$, $`|A|\le r^*(z)`$, $`z=z_A(s)`$, and $`\varpi_z(𝖦_J)\ge\frac12`$. For such a point let $`\Psi_{𝒞}(A,s)=𝖴_J(\zeta)`$ with some $`\zeta\in𝖦_J`$, $`z(\zeta)=z`$; by (P1) with $`x(\zeta)=x(\zeta')`$ this does not depend on $`\zeta`$. The arcs of a chain have the same length $`\rho`$, and two points of the chain have a distance at most $`4\rho`$ ([R], Lemma 1). As $`|\zeta|\ge r^*(z(\zeta))\ge\rho`$, (P1) gives (a) of [R], Proposition 4. For almost every point, $`\Psi_{𝒞}`$ has along $`A`$ the derivative $`\partial𝖴_J(\zeta)`$, because $`A`$ and the arc of $`\zeta`$ run through the same segment near $`z`$ (two of them agree at almost all $`z`$ for the same reason). So the left side of (b) in [R], Proposition 4, is at most $`𝔼_J\frac1n\sum_{l\in J}\int2\int𝟏_{𝖦_J}|\partial𝖴_J-(f_l\circ A)'|d\varpi_zdv_l\le\frac{2\beta_0}\varkappa\le\frac\delta4`$ by (1.2), (P2). In the same way the left side of (c) is at most $`\varkappa+\frac{2\beta_0}\varkappa\le\frac\delta{8A_0}`$. Now [R], Proposition 4, gives $`A_0(\varepsilon_n+6\varepsilon')\ge\frac\delta4`$, a contradiction. $`\square`$

(A second proof is in Section 6.1 of `AUDIT-PLANE-UNIFORM-MODULI-4.md`: there one strand through every point is chosen at random, and nothing has to be said about derivatives at points of density.)

### 1.2. The law for one class of strands without births
Let $`𝐞`$ be a unit vector. We write $`x=(t,y)`$ for the coordinates of $`x\inℝ^2`$ with respect to $`𝐞`$ and a unit vector orthogonal to $`𝐞`$. For a set $`J`$ of labels let $`f_J=\sum_{l\in J}f_l`$. $`J`$ is a random set of $`n`$ labels as in 1.1. If $`I`$ is an interval and $`Y:I\toℝ`$, $`g:I\timesℝ\toℝ`$, we write $`\partial_tg(t,Y)`$ for the derivative of $`t\mapsto g(t,Y(t))`$.

**Theorem 1.2** ([B], Proposition B, with $`𝖺=12`$, $`c_1=1`$). *There are an absolute constant $`\bar A\ge1`$ and a constant $`C'=C'(n,M_F)`$ with the following property. Let $`I`$ be a compact interval of length $`L>0`$, $`(t_0,y_0)\in I\timesℝ`$, $`𝒲`$ a finite set, $`m_w>0`$ and $`Y_w:I\toℝ`$ a $`1`$-Lipschitz function for $`w\in𝒲`$; $`m(𝒲)=\sum m_w`$. Then there are continuous functions $`W_J:I\timesℝ\toℝ`$, one for every $`J`$, such that*

(L1) *$`|(f_J+W_J)(t,y)-(f_J+W_J)(t,y')|\le\bar A|y-y'|`$ for every $`J`$, every $`t\in I`$ and all $`y,y'`$;*

(L2) *the functions $`t\mapsto W_J(t,Y_w(t))`$ are absolutely continuous, and $`𝔼_J\sum_wm_w\int_I|\partial_tW_J(t,Y_w)|^2dt\le C'N^{-12}L\,m(𝒲)`$;*

(L3) *$`𝔼_J\mathop{\mathrm{osc}}\nolimits_{[y,y']}W_J(t,\cdot)\le C'N^{-12}|y-y'|`$ for every $`t\in I`$ and all $`y<y'`$;*

(L4) *$`W_J(t_0,y_0)=0`$ and $`𝔼_J\sup\{|W_J(t,y)|:t\in I,|y-y_0|\le L\}\le C'N^{-12}L`$.*

It is essential that $`\bar A`$ does not depend on $`n`$, and that (L1) holds for every $`J`$. The law was found by the AI agent that wrote [V]. (Here the normed space $`𝒳_0`$ of [B] is $`\mathrm{Lip}_0(ℝ^2)`$ with the Euclidean metric; a function of norm $`\le1`$ is $`1`$-Lipschitz in $`t`$ and in $`y`$.) By (L1), $`W_J(t,\cdot)`$ is $`(\bar A+n)`$-Lipschitz.

### 1.3. Parameters
We fix, in this order, each one depending on the preceding ones and on $`\delta,M_F,M_G`$ only:

1. $`b_0:=3`$; $`A_*:=200(\bar A+1)`$; $`A_0:=A_*+1`$. These are absolute constants.
2. $`n`$ with $`A_0\varepsilon_n<\frac\delta8`$; $`\varepsilon':=\frac\delta{100A_0}`$; $`\varkappa:=\frac\delta{32A_0}`$; $`\beta_0:=\frac{\varkappa\delta}{64A_0}`$. So the assumptions of Proposition 1.1 hold.
3. $`\theta_0:=\frac{c_0}n`$, where $`c_0`$ is a small absolute constant; $`H:=\lceil1/\theta_0\rceil`$; $`\beta_5:=\frac{\theta_0\varepsilon'}{100}`$; $`\beta:=c_0\beta_0`$.
4. $`K_A`$ (large); $`\tau`$ (small); $`C_0`$ (large, Lemma 2.1); $`\beta_1`$ (small); $`K_0`$ (large, Lemma 2.1); $`K_2:=\frac{100}{\varepsilon'\beta_1}`$, $`c_D:=\frac1{100K_2}`$; $`\theta`$ (small); $`K_3:=\frac{100}\theta`$, $`K_4:=\frac{10}\theta`$, $`K_6:=\frac{100K_3}\theta`$; $`\epsilon_2`$ (small); $`K_7`$, $`K_8`$ (large, Section 6); $`\epsilon`$ (small); $`c_\sigma:=\frac\epsilon{2K_2}`$; $`K_9`$ (large, proof of Proposition 5.2, Case I.2).
5. $`\kappa`$ (small); $`\eta`$ (small); $`N`$ (large). For the given $`N`$ and the given system finally $`h_0`$ (small).

$`C,c>0`$ are absolute constants. $`C'`$ are constants which depend only on the parameters in 1–4 and on $`M_F`$. $`C''`$ may depend also on $`\kappa,\eta`$. None of them depends on $`N`$, $`h_0`$, on the system, on the arcs, or on the measure $`\Lambda`$. So terms like $`C'\kappa`$, $`C'\eta`$, $`C''N^{-1}`$ are as small as we want.

*The main inequalities for the parameters in 4*, for orientation: $`K_A\ge\frac{128}{\varepsilon'}+\frac C\beta`$; $`12\tau K_A\le\frac{\theta_0\varepsilon'\beta_5}{800}`$; $`\beta_1\le\frac{c\beta}{K_A}`$ and $`HC_0\beta_1^{1/2},\,HC_0\theta\le c\beta_0`$; $`K_0=2^{C_0+2}K_A/\beta_1`$; $`\frac1{\epsilon_2}\ge\frac{5\cdot10^5K_2K_6}{\theta_0\varepsilon'}`$; $`K_7,K_8,\epsilon`$ as in (6.2); $`\epsilon\epsilon_2\le\frac\theta{600K_3}`$, $`\epsilon<\min(\frac1{50},\frac{K_2}{K_3},\frac1{100K_0K_7})`$. Here $`C_0`$ does not depend on $`\beta_1`$, and $`\epsilon_2`$ does not depend on $`K_7,K_8,\epsilon`$.

## 2. Strands

### 2.1. Flat intervals and phases
Let $`A\in𝒜`$. Let $`𝒢_0(A)`$ be the family of the dyadic subintervals of $`[0,|A|]`$ (their lengths are $`2^{-i}|A|`$). For an interval $`I=[a,b]\subset[0,|A|]`$ let $`m_I=(A(b)-A(a))/(b-a)`$; so $`|m_I|\ge\varepsilon'`$ if $`|I|>h_0`$. $`K_AI`$ denotes the interval with the same midpoint and the length $`K_A|I|`$. As in [R], proof of Lemma 2', there is a second nested grid $`𝒢_1`$ of intervals in $`ℝ`$ with the lengths $`2^{-i}|A|`$, $`i\inℤ`$, such that every interval $`I'`$ lies in an interval $`I`$ with $`|I|<6|I'|`$ which belongs to $`𝒢_1`$ or to the dyadic grid of $`ℝ`$ that extends $`𝒢_0(A)`$. For $`𝖨\in𝒢_0(A)`$ let $`𝖨^\sharp`$ be such an $`I`$ for $`I'=K_A𝖨`$. We call $`𝖨`$ *flat* if $`𝖨^\sharp=[a,b]\subset[0,|A|]`$ and $`|A(s)-A(a)-(s-a)m_{𝖨^\sharp}|\le\tau|𝖨^\sharp|`$ for all $`s\in 𝖨^\sharp`$. Let $`h_1:=K_Ah_0`$.

**(2.1)** *Let $`𝖨`$ be flat and $`|𝖨|\ge h_1`$. Then $`|A(s')-A(s)-(s'-s)m_{𝖨^\sharp}|\le\frac{\theta_0\varepsilon'}{100}|s'-s|`$ for all $`s,s'\in K_A𝖨`$ with $`|s-s'|\ge\frac{\beta_5}8|𝖨|`$.* Indeed, the left side is at most $`2\tau|𝖨^\sharp|\le12\tau K_A|𝖨|`$, and $`\tau`$ is small.

*Phases.* Let $`s\in[0,|A|]`$ be not a dyadic point, and let $`𝖨_i=𝖨_i(s)\in𝒢_0(A)`$ be the interval of length $`2^{-i}|A|`$ that contains $`s`$; we use only the $`i`$ with $`|𝖨_i|\ge h_1`$. The first phase of $`(A,s)`$ begins with the first flat $`𝖨_i`$. If a phase begins with $`𝖨^{top}=𝖨_i`$, then it contains $`𝖨_{i'}`$, $`i'\ge i`$, as long as $`𝖨_i,\dots,𝖨_{i'}`$ are all flat and $`|m_{𝖨_{i''}}-m_{𝖨^{top}}|\le\frac{\theta_0\varepsilon'}{100}`$ for $`i\le i''\le i'`$. Let $`S`$ be the first interval $`𝖨_{i'}`$ for which this is false, or, if it is true for all $`i'`$ with $`|𝖨_{i'}|\ge h_1`$, the first $`𝖨_{i'}`$ with $`|𝖨_{i'}|<h_1`$. The next phase begins with the first flat interval among $`S`$ and the following ones. For a phase let
```math
T:=|𝖨^{top}|,\qquad D:=|S|\le\tfrac12T,\qquad e:=\text{the direction of }m_{𝖨^{top}} .
```
So the intervals of the phase are the $`𝖨_i(s)`$ with $`2D\le|𝖨_i(s)|\le T`$. Directions are understood without orientation, angles are in $`[0,\frac\pi2]`$.

*The last phase.* Let $`\ell_b:=\beta_1h_0`$. Every maximal straight segment of $`A`$ of length at least $`K_A\ell_b`$ is divided into intervals with lengths in $`[K_A\ell_b,2K_A\ell_b]`$, the *pieces* of $`A`$. If $`A`$ has no vertex and no end point at a distance $`\le K_A\ell_b`$ from $`s`$ (in the parameter), and if $`s`$ has a distance at least $`\ell_b`$ from the ends of the piece which contains it, we give $`(A,s)`$ one more phase, the *last phase*, with $`T:=\ell_b`$, $`D:=0`$, $`e:=`$ the direction of $`A'(s)`$.

**Lemma 2.1.** *There are $`C_0`$, and (for given $`\beta_1`$) $`K_0`$, and for the given system a number $`h_0>0`$, and a set $`𝒯_0`$ of pairs $`(A,s)`$, such that $`\lambda(𝒯_0^c)\le\beta`$ and every $`(A,s)\in𝒯_0`$ has a last phase and at most $`C_0`$ phases, and if $`T_1>D_1\ge T_2>D_2\ge\dots`$ are the numbers of its consecutive phases, then $`T_1\ge|A|/K_0`$ and $`T_{i+1}\ge D_i/K_0`$ for all $`i`$. Here $`\lambda=\Lambda\otimes ds`$ on the set of all $`(A,s)`$, $`A\in𝒜`$, $`s\in[0,|A|]`$.*

*Proof.* We show that the number of the phases plus the number of the $`𝖨_i(s)`$, $`|𝖨_i(s)|\ge h_1`$, which belong to no phase is at most $`C_0-1`$ off a set of measure $`\frac\beta2`$. An interval which belongs to no phase is not flat. If $`𝖨=𝖨_i(s)`$ is not flat, then (1) $`𝖨^\sharp\not\subset[0,|A|]`$, or (2) $`𝖨^\sharp`$ is bad in the sense of [R], Lemma 2, for the number $`\tau`$. If $`s`$ has a distance $`\ge c\beta|A|`$ from $`0`$ and $`|A|`$, then (1) happens for at most $`C'`$ of the $`𝖨_i(s)`$. The intervals $`𝖨^\sharp\subset[0,|A|]`$ belong to $`𝒢_0(A)`$, or they belong to $`𝒢_1`$ and lie in one of the at most two intervals of $`𝒢_1`$ of length $`|A|`$ that meet $`[0,|A|]`$ (we extend $`A`$ by constants). By [R], Lemma 2, for these at most three intervals the number of the bad $`I`$ containing $`s`$ has an integral at most $`C'|A|`$; and every $`I`$ is $`𝖨^\sharp`$ for at most $`4`$ of the $`𝖨_i(s)`$. A phase which is not followed by a non-flat interval and does not go down to $`h_1`$ ends with a flat $`S`$ with $`|m_S-m_{𝖨^{top}}|>\frac{\theta_0\varepsilon'}{100}`$. Since $`𝖨^{top}\supset S\supset`$ the top interval of the next phase, the differences $`m_S-m_{𝖨^{top}}`$ of the phases of $`s`$ are differences of the martingale $`𝔼(A'|\text{dyadic intervals of generation }i)`$ between consecutive stopping times; so the sum of their squares has an integral at most $`|A|`$, and the number of these phases has an integral at most $`(100/\theta_0\varepsilon')^2|A|`$. Now $`\sum_A\Lambda(A)|A|\le2`$ and Chebyshev's inequality give the claim. *Last phase.* In the proof of [R], Lemma 1, a cycle of length $`L`$ is cut in at most $`2L/h_0`$ steps; in every step at most $`4`$ new vertices or end points arise, and at the end at most $`8`$. So $`\sum_A\Lambda(A)\#\{\text{vertices and end points of }A\}\le V_0+C/h_0`$, where $`V_0`$ does not depend on $`h_0`$. The $`s`$ which are too near to a vertex or an end point have the measure $`\le2K_A\beta_1h_0(V_0+C/h_0)`$, and those which are too near to the end of a piece $`\le C/K_A`$. These numbers are $`\le\frac\beta8`$ if $`K_A\ge C/\beta`$, $`\beta_1\le c\beta/K_A`$, and $`h_0\le1/V_0`$. *The numbers $`T_i,D_i`$.* Between $`|A|`$ and $`T_1`$, and between $`D_i`$ and $`T_{i+1}`$, there are only intervals which belong to no phase; for the last phase one has to add the quotient of $`h_1`$ and $`\ell_b`$. So $`K_0=2^{C_0+2}K_A/\beta_1`$ is sufficient (also for $`|A|<h_1`$). $`\square`$

*Flat labels.* A label $`i\le N`$ is called *flat at* $`(A,s)`$ if $`|f_i(A(s'))-f_i(A(s))|\le\kappa|s'-s|`$ for all $`s'\in[0,|A|]`$. By [R], Lemma 5, $`\int_0^{|A|}\#\{i:i\text{ is not flat at }(A,s)\}ds\le C''|A|`$. Let $`𝒯_1`$ be the set of the $`(A,s)\in𝒯_0`$ at which at most $`N^{1/4}`$ labels are not flat; $`\lambda(𝒯_0\setminus𝒯_1)\le C''N^{-1/4}\le\beta`$. Let $`ℰ`$ be the finite set of the common points of two non-parallel straight segments of arcs of $`𝒜`$; it depends only on $`𝒜`$. Let $`𝒯`$ be the set of the $`(A,s)\in𝒯_1`$ with $`A(s)\notinℰ`$ such that
```math
|\{s'\in 𝖨:(A,s')\in𝒯_1\}|\ge\tfrac12|𝖨|\qquad\text{for all }𝖨\in𝒢_0(A)\text{ with }s\in 𝖨 .\qquad(2.2)
```
By the maximal inequality for dyadic intervals $`\lambda(𝒯^c)\le C\beta`$ (for every $`A`$ there are only finitely many $`s`$ with $`A(s)\inℰ`$).

**Definition.** $`𝒫`$ is the set of the *strand points* $`p=(A,s,\text{phase})`$, where $`(A,s)\in𝒯`$ and the phase is one of the phases of $`(A,s)`$. We write $`x(p)=A(s)`$ for the position, and $`T(p),D(p),e(p)`$. On $`𝒫`$ we use the measure $`\Lambda\otimes ds`$ for every phase, which we denote by $`\lambda`$, too. So $`\lambda(𝒫)\le2C_0`$. Statements about points of $`𝒫`$ are meant up to null sets; the sets $`𝒫`$, $`F_k`$, $`B_k`$ themselves (Section 3) are fixed once and for all.

**(2.3)** *Let $`p=(A,s,\cdot)\in𝒫`$, $`D(p)\le h\le T(p)`$, $`h>0`$, and let $`|s'-s|,|s''-s|\le\frac{K_A}8h`$, $`|s'-s''|\ge\beta_5h`$. Then $`A`$ is defined at $`s',s''`$, $`A(s'')-A(s')`$ has the direction $`e(p)`$ up to an angle $`\frac{\theta_0}{20}`$, and $`|A(s'')-A(s')|\ge\frac{\varepsilon'}2|s''-s'|`$. The orientation of $`A(s'')-A(s')`$ with respect to $`e(p)`$ depends only on the sign of $`s''-s'`$.*

*Proof.* For a last phase this is clear. Otherwise there is an interval $`𝖨\ni s`$ of the phase with $`\frac h2<|𝖨|\le2h`$ (for $`h\ge2D(p)`$ take $`|𝖨|\le h`$, for $`h<2D(p)`$ take $`|𝖨|=2D(p)`$). As $`\frac{K_A}8h\le\frac{K_A}4|𝖨|`$, $`s',s''\in K_A𝖨`$, and $`|s'-s''|\ge\frac{\beta_5}2|𝖨|`$. So (2.1) applies to $`s',s''`$, and also to the end points of $`𝖨`$; hence $`|m_{𝖨}-m_{𝖨^\sharp}|\le\frac{\theta_0\varepsilon'}{100}`$, $`|m_{𝖨^\sharp}-m_{𝖨^{top}}|\le\frac{\theta_0\varepsilon'}{50}`$, while $`|m_{𝖨^\sharp}|,|m_{𝖨^{top}}|\ge\varepsilon'`$. $`\square`$

### 2.2. Classes and graphs
Let $`\varphi\in[0,\frac\pi4)`$. The *boundaries* are the four directions $`\varphi+j\frac\pi4`$, $`j=0,1,2,3`$, and the four *sectors* are the sets of directions between two neighbouring boundaries. The *class* of $`p\in𝒫`$ is the sector that contains $`e(p)`$, and its *axis* is the bisector of the sector. With respect to the axis every direction whose angle with $`e(p)`$ is at most $`\theta_0`$ has a slope of absolute value at most $`\tan(\frac\pi8+\theta_0)<\frac12`$. We shall use $`H`$ numbers $`\varphi_1,\dots,\varphi_H`$ with distances $`\frac\pi{4H}`$ in $`[0,\frac\pi4)`$, chosen such that no $`e(p)`$ is a boundary (this is possible by a small common shift, because only finitely many directions occur). *In the rest of Section 2 and in Sections 3–5 $`\varphi`$ is one of these numbers. The constructions depend on it.*

Consider one class and the coordinates $`(t,y)`$ with respect to its axis; $`t(x),y(x)`$ are the coordinates of $`x\inℝ^2`$. Let $`A\in𝒜`$, and let $`𝖨\subset[0,|A|]`$ be an interval. For $`s\in 𝖨`$ let $`D_𝖨(s)`$ be the infimum of the numbers $`\varrho\ge0`$ such that $`A(s')-A(s)`$ has a slope of absolute value $`\le\frac12`$ (the vector $`0`$ counts as having the slope $`0`$) for all $`s'\in 𝖨`$ with $`|s'-s|>\varrho`$. So for $`s,s'\in 𝖨`$
```math
|y(A(s))-y(A(s'))|\le\tfrac12|t(A(s))-t(A(s'))|+D_𝖨(s).\qquad(2.4)
```
Let $`Y_𝖨(t):=\inf_{s\in 𝖨}\bigl[y(A(s))+D_𝖨(s)+\frac12|t-t(A(s))|\bigr]`$, $`t\inℝ`$. This is a $`\frac12`$-Lipschitz function, and by (2.4)
```math
0\le Y_𝖨(t(A(s)))-y(A(s))\le D_𝖨(s)\qquad(s\in 𝖨).\qquad(2.5)
```

**Lemma 2.2.** *Let $`p=(A,s,\cdot)`$ belong to the class, let $`𝖨`$ be an interval of its phase, or, if the phase is a last phase, the piece that contains $`s`$. Let $`D(p)\le h\le|𝖨|`$, $`h>0`$, $`s'\in 𝖨`$, $`|s'-s|\le\frac{K_A}{16}h`$. Then $`D_𝖨(s')\le\beta_5h`$. For a last phase $`D_{𝖨}=0`$, and $`Y_𝖨(t(A(s')))=y(A(s'))`$ for all $`s'\in 𝖨`$.*

*Proof.* The statement about last phases is clear. Let $`s''\in 𝖨`$, $`|s''-s'|\ge\beta_5h`$, and $`h'=\max(h,|s''-s'|)\le|𝖨|\le T(p)`$. Then $`|s'-s|\le\frac{K_A}{16}h'`$, $`|s''-s|\le h'+\frac{K_A}{16}h'\le\frac{K_A}8h'`$, $`|s''-s'|\ge\beta_5h'`$. By (2.3) for $`h'`$ the slope of $`A(s'')-A(s')`$ is at most $`\frac12`$. $`\square`$

**Lemma 2.3 (moving along a strand).** *Let $`p=(A,s,\cdot)`$ and $`𝖨`$ be as in Lemma 2.2, let $`R>0`$, $`R\ge D(p)`$, and suppose that the distance of $`s`$ from the ends of $`𝖨`$ is at least $`8R/\varepsilon'`$. Let $`|t'-t(x(p))|\le R`$ and $`\hat x=(t',Y_𝖨(t'))`$. Then $`|\hat x-x(p)|\le2R`$. If $`J_*`$ is a set of $`n`$ labels of which at most $`b_0`$ are not flat at $`(A,s)`$, then $`|f_{J_*}(\hat x)-f_{J_*}(x(p))|\le(2b_0+2)R`$.*

*Proof.* If the phase is not a last phase, then $`R<|𝖨|\le T(p)`$ and $`8R/\varepsilon'\le\frac{K_A}{16}R`$, as $`K_A`$ is large. By (2.3) with $`h=R`$ we have $`|t(A(s'))-t(A(s))|\ge\frac{\varepsilon'}3|s'-s|`$ for $`\beta_5R\le|s'-s|\le8R/\varepsilon'`$, and the sign of the difference is different on the two sides of $`s`$. By continuity there is $`s'\in 𝖨`$ with $`t(A(s'))=t'`$, $`|s'-s|\le\frac{4R}{\varepsilon'}`$. If $`|s'-s|\ge\beta_5R`$, then $`|A(s')-A(s)|\le|t'-t(x(p))|\sqrt{1+\frac14}\le\frac54R`$. So in any case $`|A(s')-A(s)|\le\frac54R`$, and $`|\hat x-A(s')|\le D_𝖨(s')\le\beta_5R`$ by (2.5) and Lemma 2.2. The labels which are flat change between $`x(p)`$ and $`A(s')`$ by at most $`4\kappa R/\varepsilon'`$, and all labels change between $`A(s')`$ and $`\hat x`$ by at most $`\beta_5R`$. As $`n\beta_5\le1`$ and $`4n\kappa/\varepsilon'\le1`$, the claim follows. For a last phase $`A`$ is a straight segment on $`𝖨`$, and the same proof works for every $`R`$. $`\square`$

### 2.3. Transversal strands
**Lemma 2.4.** *Let $`R'>0`$, and let $`p_1,p_2,p,p'\in𝒫`$ (not necessarily different) have positions with mutual distances $`\le R'`$, and $`D(\cdot)\le R'`$, $`T(\cdot)\ge h:=\frac{100R'}{\theta_0\varepsilon'}`$. Suppose that the angle between $`e(p_1)`$ and $`e(p_2)`$ is at least $`\theta_0`$. Let $`J_*`$ be a set of $`n`$ labels, such that at each of the four points at most $`b_0`$ labels of $`J_*`$ are not flat. Then*
```math
|f_{J_*}(x(p))-f_{J_*}(x(p'))|\le4b_0|x(p)-x(p')|+C'\kappa R'.\qquad(2.6)
```

*Proof.* (Cf. [R], Lemma 6.) Let $`L=\frac{50R'}{\theta_0}=\frac{\varepsilon'}2h`$. Let $`q=(A,s,\cdot)`$ be one of the four points. By (2.3) $`|A(s\pm h)-A(s)|\ge L`$. Let $`\gamma_q`$ be the part of the arc around $`A(s)`$ between the first points on both sides at which the distance from $`A(s)`$ is $`L`$; it belongs to parameters $`s'`$ with $`|s'-s|\le h`$. For $`|s'-s|\le\beta_5h`$ we have $`|A(s')-A(s)|\le\beta_5h=\frac{\theta_0L}{50}`$; so by (2.3) $`\gamma_q`$ lies in the strip $`S_q`$ of all points whose distance from the line $`\{x(q)+ue(q)\}`$ is at most $`\frac{\theta_0L}{20}`$, and its two end points lie within $`\frac{\theta_0L}{20}`$ of $`x(q)\pm Le(q)`$. *If the angle $`\alpha`$ between $`e(q)`$ and $`e(q')`$ is at least $`\frac{\theta_0}2`$, then $`\gamma_q`$ and $`\gamma_{q'}`$ meet:* the points $`x(q')\pm Le(q')`$ lie on different sides of the line of $`q`$, at distances $`\ge L\sin\,\alpha-R'\ge\frac{\theta_0L}\pi-\frac{\theta_0L}{50}>\frac{\theta_0L}{10}`$. So the end points of $`\gamma_{q'}`$ lie on different sides of the strip $`S_q`$, and those of $`\gamma_q`$ on different sides of $`S_{q'}`$. Therefore $`\gamma_q`$ contains a curve in the parallelogram $`S_q\cap S_{q'}`$ which connects two opposite sides of it, and $`\gamma_{q'}`$ contains a curve in it which connects the other two sides. These curves meet. At a common point $`z`$ we have $`|f_i(z)-f_i(x(q))|\le\kappa h`$ for every label $`i`$ which is flat at $`q`$, and $`|f_i(z)-f_i(x(q'))|\le\kappa h`$ if $`i`$ is flat at $`q'`$. Now $`e(p)`$ has an angle $`\ge\frac{\theta_0}2`$ with $`e(p_1)`$ or with $`e(p_2)`$, and the same is true for $`e(p')`$. So for a label $`i`$ which is flat at all four points $`|f_i(x(p))-f_i(x(p'))|\le6\kappa h`$ (at most three steps, through $`p_1`$ or $`p_2`$ or both). There are at most $`4b_0`$ other labels in $`J_*`$. $`\square`$

(That the two curves meet follows also from the theorem of Poincaré and Miranda, see Section 6.3 of `AUDIT-PLANE-UNIFORM-MODULI-4.md`.)

## 3. Levels

We define successively sets $`F_1,F_2,\dots\subset𝒫`$ and subsets $`B_k\subset F_k`$, the sets of *base points*. How $`B_k`$ is chosen, when $`F_k`$ is known, is said in 4.4; for the moment the $`B_k\subset F_k`$ are arbitrary. Let $`\mathrm{Rem}_1=𝒫`$, and for $`k\ge1`$, $`x\inℝ^2`$,
```math
d_k(x)=\inf\{\max(|x-x(p)|,D(p)):p\in B_1\cup\dots\cup B_{k-1}\},\qquad T^*_k(x)=\sup\{(T(p)-|x-x(p)|)^+:p\in\mathrm{Rem}_k\},
```
```math
s_k=\min(d_k,T_k^*),\qquad F_k=\{p\in\mathrm{Rem}_k:T(p)\ge\epsilon\,s_k(x(p))\},\qquad\mathrm{Rem}_{k+1}=\mathrm{Rem}_k\setminus F_k .
```
Here $`\inf\emptyset=\infty`$, $`\sup\emptyset=0`$.

**Lemma 3.1.** (a) *The functions $`d_k,T_k^*,s_k`$ are $`1`$-Lipschitz (or $`\equiv\infty`$), $`d_{k+1}\le d_k`$, $`s_{k+1}\le T_{k+1}^*\le\epsilon s_k`$.* (b) *After finitely many levels $`\mathrm{Rem}_k=\emptyset`$; so $`𝒫`$ is the disjoint union of the $`F_k`$.* (c) *If $`p\in F_k`$, then $`\epsilon s_k(x(p))\le T(p)`$, and $`d_j(x(p))\ge s_j(x(p))>T(p)/\epsilon`$ for all $`j<k`$.* (d) *If $`p\in F_k`$, $`o\in B_j`$, $`j<k`$, and $`\max(|x(p)-x(o)|,D(o))\le T(p)/\epsilon`$, then $`j=k-1`$.* (e) *$`s_k(x(p))>0`$ for $`p\in F_k`$.*

*Proof.* (a) If $`p\in\mathrm{Rem}_{k+1}`$, then $`T(p)<\epsilon s_k(x(p))\le\epsilon s_k(x)+|x-x(p)|`$, so $`T(p)-|x-x(p)|\le\epsilon s_k(x)`$. (b) By (a) $`\sup\{T(p):p\in\mathrm{Rem}_{k+1}\}\le\epsilon\sup\{T(p):p\in\mathrm{Rem}_k\}`$, and $`T\ge\ell_b`$. (c) $`p`$ was not admitted at the levels $`j<k`$. (d) If $`j\le k-2`$, then $`d_{k-1}(x(p))\le T(p)/\epsilon`$, against (c). (Here it is essential that $`o`$ is a base point; $`p`$ need not be one.) (e) $`T_k^*(x(p))\ge T(p)>0`$. Suppose $`d_k(x(p))=0`$. Then there are $`p_i\in B_j`$, with one $`j<k`$, such that $`D(p_i)\to0`$, $`x(p_i)\to x(p)`$. Since $`D`$ is $`0`$ or $`\ge\frac{h_1}2`$, the $`p_i`$ belong to last phases for large $`i`$, so $`\ell_b=T(p_i)\ge\epsilon s_j(x(p_i))\to\epsilon s_j(x(p))>T(p)\ge\ell_b`$ by (c), a contradiction. $`\square`$

*Places where two directions meet.* Let $`D_k(x)`$ be the infimum of $`\max(|x-x(p)|,|x-x(p')|,D(p),D(p'))`$ over all pairs $`p,p'\in F_k`$ of different classes, and let $`D_k^{tr}(x)`$ be the same infimum over all pairs $`p,p'\in F_k`$ for which the angle between $`e(p)`$ and $`e(p')`$ is at least $`\theta_0`$. These functions are $`1`$-Lipschitz (or $`\equiv\infty`$). They vanish only at points which are limits of positions of points of last phases with two different directions, that is, only at points of the finite set $`ℰ`$ (Section 2.1), which does not depend on $`k`$, $`\varphi`$ or the $`B_j`$. Let
```math
\sigma_k:=\min(c_\sigma s_k,\,c_DD_k),\qquad\delta_k:=\min(d_k,s_{k-1})\quad(k\ge2);\qquad c_\sigma=\frac\epsilon{2K_2},\quad c_D=\frac1{100K_2}.
```
As $`\epsilon`$ is small, the Lipschitz constant of $`\sigma_k`$ is at most $`\frac1{100K_2}`$. The sets $`F_k,B_k`$ and all these functions depend on $`\varphi`$, but they depend neither on $`J`$ nor on the random grids of Section 4.

## 4. Squares, laws, and the function $`V`$

### 4.1. Random squares
Let $`\sigma:ℝ^2\to[0,\infty)`$ be bounded, with Lipschitz constant $`\le\frac1{20}`$. For a dyadic grid $`𝒟`$ of half-open squares let $`𝒲(\sigma,𝒟)`$ be the family of the maximal $`P\in𝒟`$ with $`\ell(P)\le\sigma(x)`$ for all $`x\in P`$; $`\ell(P)`$ is the side length. These squares are disjoint, they cover $`\{\sigma>0\}`$, and
```math
\ell(P)\le\sigma(x)\le3\ell(P)\qquad(x\in P\in𝒲(\sigma,𝒟)),\qquad(4.1)
```
because the parent of $`P`$ contains a point with $`\sigma<2\ell(P)`$. We say that $`x\in P`$ lies in the *layer* of $`P`$ if $`\mathrm{dist}(x,\partial P)\le\theta\ell(P)`$. Let $`𝒟`$ be random, such that for each of the relevant scales the position of a given point in its square is uniformly distributed. By (4.1) for given $`x`$ only two scales are possible, so for $`x\in\{\sigma>0\}`$ and $`0<u<1`$
```math
ℙ\bigl(\mathrm{dist}(x,\partial P)\le u\,\ell(P)\text{ for the square }P\in𝒲(\sigma,𝒟)\text{ with }x\in P\bigr)\le8u .\qquad(4.2)
```
We take independent random grids for all families and put $`𝒫_k=𝒲(\sigma_k,𝒟_k)`$ (*law squares*), $`k\ge1`$, and $`𝒬_k=𝒲(\frac1{20}\delta_k,𝒟_k')`$ (*base squares*), $`k\ge2`$. $`P_k(x)\in𝒫_k`$ and $`Q_k(x)\in𝒬_k`$ are the squares which contain $`x`$, and $`y_Q`$ is the centre of $`Q`$. $`\omega`$ denotes all these grids; $`\omega`$ and $`J`$ are independent. $`ℙ`$ is the probability for $`(J,\omega)`$, and $`ℙ^l=ℙ(\,\cdot\,|\,l\in J)\le\frac Nnℙ`$. For almost every $`\omega`$ no centre $`y_Q`$ belongs to $`ℰ`$.

### 4.2. The laws
Let $`P\in𝒫_k`$. A point $`p\in F_k`$ with $`x(p)\in P`$ is called *active* if $`D(p)\le\ell(P)`$. (Every $`p\in F_k`$ lies in a square of $`𝒫_k`$: $`s_k(x(p))>0`$ by Lemma 3.1(e), and $`D_k(x(p))>0`$ because $`x(p)\notinℰ`$. This is true for every single point of $`F_k`$, so also for the points $`o(p)`$ in Section 5.1.) All active points of $`P`$ belong to one class; otherwise $`D_k<2\ell(P)`$ at a point of $`P`$, whereas $`D_k\ge\ell(P)/c_D`$ on $`P`$. Let there be active points, and let $`(t,y)`$ be the coordinates for the axis of their class. For an active $`p=(A,s,\cdot)`$ which is not in a last phase let $`𝖨(p)\in𝒢_0(A)`$ be the interval with
```math
s\in 𝖨(p),\qquad K_2\ell(P)\le|𝖨(p)|<2K_2\ell(P).
```
It is an interval of the phase of $`p`$, because $`2D(p)\le K_2\ell(P)`$ and $`2K_2\ell(P)\le2K_2c_\sigma s_k(x(p))=\epsilon s_k(x(p))\le T(p)`$. If $`p`$ is in a last phase, then $`𝖨(p)`$ is the piece which contains $`s`$; in this case
```math
\ell(P)\le c_\sigma s_k(x(p))\le\frac{\ell_b}{2K_2},\text{ and the distance of }s\text{ from the ends of }𝖨(p)\text{ is }\ge\ell_b\ge2K_2\ell(P)\ge\frac{100}{\varepsilon'}\ell(P).\qquad(4.3)
```
Let $`𝒲_P`$ be the finite set of the pairs $`w=(A,𝖨(p))`$, $`p`$ active in $`P`$, with $`m_w=\Lambda(A)`$ and $`Y_w=Y_{𝖨(p)}`$ (Section 2.2). Let $`(t_P,y_P)`$ be the point of the lattice $`2^{-5}\ell(P)ℤ^2`$ (in the coordinates of the class) which is nearest to the centre of $`P`$ (in case of doubt the first one in a fixed order), and let $`I_P=[t_P-5\ell(P),t_P+5\ell(P)]`$. Let $`W^P=W^P_J`$ be the function of Theorem 1.2 for these data, $`I=I_P`$ and $`(t_0,y_0)=(t_P,y_P)`$. If $`P`$ has no active points, let $`W^P=0`$ (with the coordinates of an arbitrary class). *Measurability:* the data consist of the class, the number $`\ell(P)`$, the point $`(t_P,y_P)`$ and the set $`𝒲_P`$; since $`\ell(P)`$ is a power of $`2`$ and the pairs $`(A,𝖨)`$ which can occur (dyadic intervals and pieces of finitely many arcs) form a countable set, only countably many data occur. We choose $`W`$ once for each of them. Then all functions of $`(x,\omega)`$ which occur below are measurable (with respect to the completed measure). So for every $`P`$, and for fixed $`\omega`$,
```math
𝔼_J\sup\{|W^P(t,y)|:t\in I_P,\ (t,y)\text{ within }5\ell(P)\text{ of }P\}\le C'N^{-12}\ell(P),\qquad𝔼_J\mathop{\mathrm{osc}}\nolimits_{[y,y']}W^P(t,\cdot)\le C'N^{-12}|y-y'|\ \ (t\in I_P).\qquad(4.4)
```
For $`p\in F_k`$ and $`P=P_k(x(p))`$ let $`\hat x(p)=\bigl(t(x(p)),Y_{𝖨(p)}(t(x(p)))\bigr)`$ if $`p`$ is active, and $`\hat x(p)=x(p)`$ if not. By (2.5) and Lemma 2.2 with $`h=D(p)`$
```math
|\hat x(p)-x(p)|\le\beta_5D(p),\qquad\text{and }\hat x(p)=x(p)\text{ for last phases}.\qquad(4.5)
```

**Lemma 4.1.** *For every $`\omega`$:* (i) $`\sum_k\sum_{P\in𝒫_k}m(𝒲_P)\ell(P)\le CC_0`$. (ii) $`\sum\Lambda(A)|𝖨|\le CC_0`$, *where the sum is over the different pairs $`(A,𝖨)`$ with $`𝖨=𝖨(p)`$ for some $`p=(A,s,\cdot)`$ which is active in its square and not in a last phase.*

*Proof.* For (ii) choose for every pair such a point $`p`$, and let $`𝖨'=𝖨`$. For (i) choose for every $`P`$ and every $`w\in𝒲_P`$ an active point $`p=(A,s,\cdot)`$ with $`w=(A,𝖨(p))`$, and let $`𝖨'\in𝒢_0(A)`$ be the interval with $`s\in 𝖨'`$, $`2\ell(P)\le|𝖨'|<4\ell(P)`$. By (2.2) at least half of $`𝖨'`$ consists of points $`s'`$ with $`(A,s')\in𝒯_1`$; we charge the summand, which is at most $`\Lambda(A)|𝖨'|`$, to these $`s'`$. We show that every $`s'`$ is charged at most $`CC_0`$ times; since $`\sum\Lambda(A)|A|\le2`$, this proves the Lemma. If $`p`$ is not in a last phase, then $`𝖨'`$ is an interval of the phase of $`p`$. The intervals of $`𝒢_0(A)`$ which contain $`𝖨'`$ are the same for $`s`$ and $`s'`$; so $`𝖨'`$ belongs to a phase of $`(A,s')`$ with the same $`𝖨^{top}`$, and so with the same $`T`$. If $`p`$ is in a last phase, then $`|𝖨'|<\ell_b`$, and $`(A,s')`$ has a last phase, too. So there are at most $`C_0`$ possibilities for the phase of $`s'`$. Let it be fixed; then $`T=T(p)`$ is known. Suppose that $`s'`$ is charged at the levels $`k_1<k_2`$, by $`p_1\in F_{k_1}`$, $`p_2\in F_{k_2}`$. Then $`|x(p_1)-x(p_2)|\le4K_2c_\sigma\max_is_{k_i}(x(p_i))\le2T`$. If $`k_2\ge k_1+2`$, then by Lemma 3.1
```math
T<\epsilon s_{k_1+1}(x(p_2))\le\epsilon^2s_{k_1}(x(p_2))\le\epsilon^2\bigl(s_{k_1}(x(p_1))+2T\bigr)\le\epsilon^2(T/\epsilon+2T)< T,
```
a contradiction. So at most two levels are possible. For a given level $`k`$ we have $`|\sigma_k(x(p))-\sigma_k(A(s'))|\le\frac{|𝖨'|}{100K_2}\le\frac{\ell(P)}{50}`$, because $`|𝖨'|\le2K_2\ell(P)`$; so by (4.1) $`\frac{49}{50}\ell(P)\le\sigma_k(A(s'))\le\frac{151}{50}\ell(P)`$, and only two values of $`\ell(P)`$ are possible. They determine $`|𝖨'|`$, hence $`𝖨'\ni s'`$. This proves (ii). In (i) the square $`P`$ contains the point $`x(p)`$ with $`|x(p)-A(s')|\le4\ell(P)`$, so there are at most $`C`$ squares; and for given $`P`$ the interval $`𝖨(p)\supset 𝖨'`$ is determined by its length (for last phases it is the piece that contains $`s'`$). $`\square`$

(A second proof is in Section 6.2 of `AUDIT-PLANE-UNIFORM-MODULI-4.md`. It shows that all strand points of one phase, if it is not a last phase, lie in two consecutive levels.)

### 4.3. The function $`V`$
For $`x\notinℰ`$ with $`s_k(x)>0`$ let
```math
V_1(x)=W^{P_1(x)}(x),\qquad V_k(x)=W^{P_k(x)}(x)+V_{k-1}(y_{Q_k(x)})\quad(k\ge2).
```
This is meaningful, since $`|x-y_{Q_k(x)}|\le\ell(Q_k(x))\le\frac1{20}s_{k-1}(x)`$, so $`s_{k-1}(y_{Q_k(x)})>0`$ if $`s_{k-1}(x)>0`$, and $`s_{k-1}\ge s_k/\epsilon`$. For $`p\in F_k`$ let $`V_0:=0`$, and
```math
y(p)=y_{Q_k(x(p))}\ (k\ge2),\qquad V(p)=W^{P_k(x(p))}(\hat x(p))+V_{k-1}(y(p)),\qquad𝖴(p)=f_J(x(p))+V(p).\qquad(4.6)
```
By (4.1), $`|y(p)-x(p)|\le\ell(Q_k(x(p)))\le\frac1{20}\delta_k(x(p))`$. All these are functions of $`(J,\omega)`$.

### 4.4. The base points
Let $`p=(A,s,\cdot)\in F_k`$, and let $`\omega`$ be such that $`p`$ is active in $`P=P_k(x(p))`$. We write $`t_p=t(x(p))`$ and $`g_p(t)=W^P(t,Y_{𝖨(p)}(t))`$, $`t\in I_P`$.

* $`\mathrm{Sl}(p)`$ is the event that $`|g_p(t)-g_p(t_p)|>\eta\max(|t-t_p|,D(p))`$ for some $`t\in I_P`$.
* $`\mathrm{Tr}(p)`$ is the event that $`p`$ is not in a last phase and the distance of $`s`$ from the ends of $`𝖨(p)`$ is less than $`\beta_1|𝖨(p)|`$.

If $`p`$ is not active, neither of them occurs. $`\mathrm{Tr}(p)`$ depends on $`\omega`$ only. Let
```math
B_k:=\{p\in F_k:\ ℙ(\mathrm{Sl}(p))\le N^{-4},\ ℙ(\mathrm{Tr}(p))\le\beta_1^{1/2}\}.
```
($`F_k`$ depends on $`B_1,\dots,B_{k-1}`$ only, and the laws in $`𝒫_k`$ depend on $`F_k`$; so this is a correct recursive definition.) We replace $`B_k`$ by a Borel subset of full measure; this changes nothing else, because only the two bounds in the definition and $`\lambda(𝒫\setminus\bigcup_kB_k)`$ are used. Then the set of the $`x_0`$ for which $`B_k`$ contains a point $`p`$ with (6.3) is a projection of a Borel set, hence universally measurable; this is needed for Fubini's theorem in (P3), Section 7. If $`p`$ is active and $`\mathrm{Tr}(p)`$ does not occur, then by the choice of $`K_2`$ and by (4.3)
```math
\text{the distance of }s\text{ from the ends of }𝖨(p)\text{ is at least }\frac{100}{\varepsilon'}\ell(P).\qquad(4.7)
```

**Lemma 4.2.** $`\lambda\bigl(𝒫\setminus\bigcup_kB_k\bigr)\le CC_0\beta_1^{1/2}+C''N^{-8}`$.

*Proof.* *Tr.* For fixed $`\omega`$ the set of the $`p`$ for which $`\mathrm{Tr}(p)`$ occurs has measure at most $`\sum2\beta_1\Lambda(A)|𝖨|`$ with the sum in Lemma 4.1(ii). So $`\intℙ(\mathrm{Tr}(p))d\lambda(p)\le CC_0\beta_1`$. *Sl.* If $`p=(A,s,\cdot)`$ is active in $`P`$ and $`𝖨(p)=𝖨_1`$, then $`p`$ is determined by $`A,s,𝖨_1`$, because $`𝖨_1`$ determines the phase, and the phase determines the level and so $`P`$. (A piece has length at most $`2K_A\ell_b=2\beta_1h_1<h_1`$, so it is not an interval of another phase.) So for fixed $`(J,\omega)`$ the measure of the $`p`$ for which $`\mathrm{Sl}(p)`$ occurs is $`\sum_{P,w}m_w|B|`$ with the following sets $`B`$. Fix $`(J,\omega)`$, $`P`$ and $`w=(A,𝖨_1)\in𝒲_P`$. Let $`g(t)=W^P(t,Y_w(t))`$, let $`B`$ be the set of the $`s\in 𝖨_1`$ for which there is an active $`p=(A,s,\cdot)`$ with $`𝖨(p)=𝖨_1`$ such that $`\mathrm{Sl}(p)`$ occurs, and let $`E`$ be the set of the $`t\in I_P`$ at which the uncentred maximal function of $`|g'|`$ on $`I_P`$ is at least $`\frac\eta2`$. Then $`|E|\le C\eta^{-2}\int_{I_P}|g'|^2`$. Let $`s\in B`$, $`p`$ the corresponding point, $`D=D(p)\le\ell(P)`$, and $`t\in I_P`$ with $`|g(t)-g(t_p)|>\eta\Delta`$, $`\Delta=\max(|t-t_p|,D)`$. If $`|t''-t_p|\le\frac D4`$, then $`t''\in I_P`$, and the smallest interval that contains $`t'',t_p,t`$ has a length at most $`\frac54\Delta`$; so $`t''\in E`$. *Last phases:* $`D=0`$, so $`t_p\in E`$, and $`|B|\le2|E|`$, as $`s\mapsto t(A(s))`$ is affine on $`𝖨_1`$ with a slope of absolute value $`\ge\frac12`$. *Other phases:* by (2.3) and the proof of Lemma 2.3 the set of the $`s'\in 𝖨_1`$ with $`|t(A(s'))-t_p|\le2D`$ has a diameter at most $`CD/\varepsilon'`$ [(2.3) holds for $`|s'-s|=h`$, $`D\le h\le|𝖨_1|`$ ]. By Vitali's covering lemma there are finitely or countably many $`s_i\in B`$, with $`p_i,D_i`$, such that the intervals $`[t_{p_i}-\frac{D_i}4,t_{p_i}+\frac{D_i}4]`$ are disjoint, and for every $`s\in B`$ the number $`t(A(s))`$ lies in some $`[t_{p_i}-2D_i,t_{p_i}+2D_i]`$. So $`|B|\le\frac C{\varepsilon'}\sum_iD_i\le\frac C{\varepsilon'}|E|`$. In both cases $`|B|\le C'\eta^{-2}\int_{I_P}|g'|^2`$. Multiply by $`m_w`$, sum over $`w`$ and $`P`$, and take the mean: by (L2) and Lemma 4.1(i) $`\intℙ(\mathrm{Sl}(p))d\lambda(p)\le C''N^{-12}\sum_{k,P}m(𝒲_P)\ell(P)\le C''N^{-12}`$. Chebyshev's inequality gives the claim. $`\square`$

---

Next part: [`NOTE-PLANE-UNIFORM-MODULI-2.md`](NOTE-PLANE-UNIFORM-MODULI-2.md) (Sections 5 to 8).
