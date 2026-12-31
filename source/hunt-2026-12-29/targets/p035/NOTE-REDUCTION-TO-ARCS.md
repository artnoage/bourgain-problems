*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). It is a part of the proof in `NOTE-PLANE-UNIFORM-MODULI.md`; alone it decides nothing. Another AI agent, who had no part in writing the text, audited it in a hostile way (`AUDIT-PLANE-UNIFORM-MODULI-4.md`). The verdict is "valid with minor fixes"; all numbered statements are valid, and no gap was found. A remark on "conflicts" in Section 5, which no proof uses, was false as written, because two conditions were missing; it has now the text that the report proposes. Besides, two references were replaced, and the italic sentences at the beginning of Section 7 were added. No numbered statement was changed. (Added on 31 December 2026: the assertion (iv) of Lemma 1 is new; its proof gave it already. See the remark after the proof.) References to unpublished texts were replaced or removed, and for display on GitHub the formulas have another typographic form than in the audited version. There is no independent proof of the whole. The text is not refereed, and no human has checked it. sha256 of the audited version: 3fa2cb03200818c2ca5094d0f4da6dbd8440b71b783a51636b2c30193ddd086c.*

# Lipschitz functions on the plane, uniform moduli: reduction to single arcs

(Problem P035. This is the first, geometric part of the proof in `NOTE-PLANE-UNIFORM-MODULI.md`, where it is called [R]. The numbered statements in Sections 1–6 have complete proofs here; Lemma 2' and (5.4) are due to an AI agent that checked the text before the audit. **They do not decide any case of the question**; Section 7 says what is missing. [BA] is the paper *A betting argument for the Dunford–Pettis property* (`papers/p035-betting-dunford-pettis.pdf` in this collection).)

## 1. Setting

Let $`M_F,M_G:ℕ\toℕ`$, $`0<\delta\le1`$. All Lipschitz constants are with respect to the Euclidean norm of $`ℝ^2`$. Suppose that for every $`N`$ there are $`1`$-Lipschitz functions $`f_1,\dots,f_N`$ on $`ℝ^2`$ and $`y_1,\dots,y_N`$ in the unit ball of $`\mathrm{Lip}_0(ℝ^2)^*`$ with $`\langle f_l,y_l\rangle\ge\delta`$ and
```math
\#\{l:|\langle f_l,u\rangle|>1/r\}\le M_F(r)\ (\|u\|\le1),\qquad\#\{l:|\langle g,y_l\rangle|>1/r\}\le M_G(r)\ (\mathrm{Lip}(g)\le1),\qquad r\inℕ .\qquad(1.1)
```
(A system of length $`L`$ in $`W^{1,\infty}(𝕋^2)`$ gives one of length at least $`cL-C`$ in $`\mathrm{Lip}_0(ℝ^2)`$, with other moduli and another $`\delta`$; see the proof of the Corollary in `NOTE-PLANE-UNIFORM-MODULI.md`, Section 0, and Section 4(h) of `AUDIT-PLANE-UNIFORM-MODULI-4.md`.) By local reflexivity we may assume that the $`y_l`$ belong to the Lipschitz-free space, with $`\delta/2`$ in place of $`\delta`$ and the same $`M_G`$; the argument is written out in Section 4(a) of `AUDIT-PLANE-UNIFORM-MODULI-4.md`. We approximate them by finitely supported measures with total mass $`0`$. There is $`r_1`$ with $`M_G(r)\ge N`$ for $`r\ge r_1`$ (take $`g`$ with $`\langle g,y_l\rangle\ne0`$ for all $`l`$). If the error is at most $`\min(\frac\delta4,\frac3{4r_1})`$, then $`|\langle g,\cdot\rangle|>\frac1r`$ becomes $`>\frac1{4r}`$ for $`r\le r_1`$, and for $`r>r_1`$ there is nothing to show, because $`M_G(4r)\ge N`$. So we may assume that the $`y_l`$ are finitely supported measures with total mass $`0`$ in the unit ball, with new names $`\delta`$ for $`\delta/4`$ and $`M_G(r)`$ for $`M_G(4r)`$. In the rest of this text $`\delta`$, $`M_G`$ and $`y_l`$ have this new meaning. Then
```math
y_l=\sum_{\sigma\in\Sigma_l}\pi_l(\sigma)(\delta_{q_\sigma}-\delta_{p_\sigma}),\qquad\pi_l(\sigma)>0,\qquad\sum_{\sigma\in\Sigma_l}\pi_l(\sigma)|q_\sigma-p_\sigma|=\|y_l\|\le1 ,
```
with a finite set $`\Sigma_l`$ (optimal transport). Let $`𝒟_l`$ be the disjoint union of the segments $`[p_\sigma,q_\sigma]`$, $`\sigma\in\Sigma_l`$, and let $`v_l`$ be the measure on $`𝒟_l`$ which is $`\pi_l(\sigma)`$ times the length on the segment of $`\sigma`$. So $`v_l(𝒟_l)\le1`$. A point of $`𝒟_l`$ is written $`z=(\sigma,x)`$, $`x\in[p_\sigma,q_\sigma]`$.

By (1.1) for every set $`J`$ of $`n`$ labels
```math
\Bigl\|\frac1n\sum_{l\in J}y_l\Bigr\|\le\varepsilon_n:=\inf_r\Bigl(\frac1r+\frac{M_G(r)}n\Bigr)\to0\quad(n\to\infty).\qquad(1.2)
```
*What we want to contradict:* (1.2) for a large fixed $`n`$ and $`N\to\infty`$.

## 2. Closed polygons and arcs

An *arc* is a polygonal curve $`A:[0,\ell]\toℝ^2`$ which is parametrized by its length; $`|A|=\ell`$. For $`h_0>0`$ we call it $`(c,h_0)`$-*chord-arc* if $`|A(s)-A(s')|\ge c|s-s'|`$ for all $`s,s'`$ with $`|s-s'|>h_0`$. A *chain* is a cyclic sequence of one or four arcs; its *gap* is the sum of the distances between the end of an arc and the beginning of the next one (for one arc: the distance between its end points).

**Lemma 1.** *Let $`0<\varepsilon'\le\frac18`$, $`h_0>0`$, and let $`\Gamma`$ be a closed polygon of length $`L`$. There are finitely many chains such that*

(i) *all their arcs are $`(\varepsilon',h_0)`$-chord-arc;*

(ii) *the arcs consist of pieces of $`\Gamma`$, traversed in the orientation of $`\Gamma`$, which together cover $`\Gamma`$ exactly once (up to finitely many points), and of additional segments of total length at most $`2\varepsilon'L`$;*

(iii) *the sum of the gaps of the chains is at most $`2\varepsilon'L`$;*

(iv) *the arcs of a chain have the same length $`\rho`$, and two points of a chain have a distance at most $`4\rho`$.*

*Proof.* Let $`\Gamma_0=\Gamma`$, and let $`\Gamma_j:ℝ/L_jℤ\toℝ^2`$ be the closed polygon which we have after $`j`$ steps, $`d_j`$ the distance on $`ℝ/L_jℤ`$. If there are $`s,s'`$ with $`d_j(s,s')\ge h_0`$ and $`|\Gamma_j(s)-\Gamma_j(s')|\le\varepsilon'd_j(s,s')`$, we choose such a pair for which $`\ell=d_j(s,s')`$ is minimal; it exists by compactness. Let $`A`$ be a part of $`\Gamma_j`$ of length $`\ell`$ between the two points. For $`u,u'\in A`$ with $`h_0\le|u-u'|<\ell`$ we have $`d_j(u,u')=|u-u'|`$, since $`\ell\le L_j/2`$, and so $`|A(u)-A(u')|>\varepsilon'|u-u'|`$ by the choice of the pair. If $`\ell>h_0`$, then $`|A(0)-A(\ell)|\ge\varepsilon'\ell`$ by continuity. So $`A`$ is $`(\varepsilon',h_0)`$-chord-arc (for $`\ell=h_0`$ there is nothing to show). The arc $`A`$ alone is a chain with the gap $`g_j=|\Gamma_j(s)-\Gamma_j(s')|\le\varepsilon'\ell`$. Let $`\Gamma_{j+1}`$ be the rest of $`\Gamma_j`$, closed by the segment $`[\Gamma_j(s),\Gamma_j(s')]`$. So $`L_{j+1}=L_j-\ell+g_j\le L_j-(1-\varepsilon')h_0`$, and the procedure stops after finitely many steps with a polygon $`\Gamma_m`$. We cut $`\Gamma_m`$ into four arcs of equal length; they form a chain with gap $`0`$, and since two points of one of them have a distance $`|u-u'|\le L_m/4`$ in $`ℝ/L_mℤ`$, they are chord-arc. So a chain consists of one arc, or of these four arcs of a closed polygon of length $`4\rho`$; this is (iv). If $`\ell_j`$ is the length of the arc removed in step $`j`$, then $`\sum_j(\ell_j-g_j)=L-L_m\le L`$ and $`g_j\le\varepsilon'\ell_j`$, so $`\sum\ell_j\le L/(1-\varepsilon')`$ and $`\sum g_j\le2\varepsilon'L`$. The additional segments have the total length $`\sum g_j`$. $`\square`$

(*Added on 31 December 2026:* the assertion (iv) and the sentence on it in the proof. The assertion is used in the proof of Proposition 1.1 of `NOTE-PLANE-UNIFORM-MODULI.md` and in the proof of Proposition 1.2 of `NOTE-DUNFORD-PETTIS-PLANE.md`, but it was not stated here; three auditors of the second text noticed this, see F1 in `AUDIT-DUNFORD-PETTIS-PLANE-4.md`.)

(The number $`h_0`$ will be smaller than all lengths that matter.)

**Lemma 2 (straightness).** *Let $`A:[0,\ell]\toℝ^2`$ be $`1`$-Lipschitz and $`0<\tau\le1`$. For a dyadic subinterval $`I=[a,b]`$ of $`[0,\ell]`$ let $`m_I=(A(b)-A(a))/(b-a)`$. Call $`I`$ bad if $`\sup_{s\in I}|A(s)-A(a)-(s-a)m_I|>\tau|I|`$. Then $`\sum_{I\text{ bad}}|I|\le C(\tau)\ell`$. Moreover, for $`c>0`$ the number of the changes of $`m_I`$ by at least $`c`$ along the chain of the dyadic intervals containing $`s`$ (that is, the largest $`q`$ for which there are $`I_0\supset I_1\supset\dots\supset I_q\ni s`$ with $`|m_{I_{i}}-m_{I_{i-1}}|\ge c`$) has an integral over $`[0,\ell]`$ of at most $`4c^{-2}\ell`$.*

*Proof.* Let $`j`$ be the smallest integer with $`2^{-j}\le\tau/4`$. At the end points of the dyadic subintervals $`I'`$ of $`I`$ with $`|I'|=2^{-j}|I|`$ the deviation $`|A(s)-A(a)-(s-a)m_I|`$ is at most $`\sum_{I'}|I'||m_{I'}-m_I|\le|I|\max_{I'}|m_{I'}-m_I|`$, and between them it changes by at most $`2\cdot2^{-j}|I|\le\frac\tau2|I|`$. So if $`I`$ is bad, then $`|m_{I'}-m_I|>\tau/2`$ for some $`I'`$, and $`\sum_{I'}|I'||m_{I'}-m_I|^2\ge2^{-j}\frac{\tau^2}4|I|`$. Let $`𝔼_i`$ be the conditional expectations for the dyadic intervals of generation $`i`$ (normalized length on $`[0,\ell]`$). For the generation $`i`$ of $`I`$ the sum over all $`I`$ of this generation of the left sides is $`\ell\,\|𝔼_{i+j}A'-𝔼_iA'\|_2^2=\ell\sum_{i\le i'<i+j}\|𝔼_{i'+1}A'-𝔼_{i'}A'\|_2^2`$. The sum over $`i`$ is at most $`j\ell\|A'\|_2^2\le j\ell`$. This gives the first claim with $`C(\tau)=4j2^j\tau^{-2}`$. For the second claim define stopping times: $`I_0=[0,\ell]`$, $`I_{i+1}`$ = the first interval below $`I_i`$ with $`|m_{I_{i+1}}-m_{I_i}|\ge c/2`$. If there are $`q`$ changes by at least $`c`$, then there are at least $`q`$ such stopping times (between two consecutive intervals of the given sequence there is a stopping time). And $`\frac{c^2}4𝔼(\text{number of stopping times})\le𝔼\sum_i|m_{I_{i+1}}-m_{I_i}|^2\le\|A'\|_2^2\le1`$. $`\square`$

**Lemma 2' (straight scales).** *Let $`A`$ be $`(\varepsilon',h_0)`$-chord-arc of length $`\ell`$, $`C_1=400/\varepsilon'`$, $`0<\vartheta<1`$. Call a dyadic number $`R\in[h_0,\ell]`$ straight at $`s`$ if there are $`s_-<s<s_+`$ in $`[0,\ell]`$, $`s_+-s_-\le C_1R`$, and a segment $`S`$ of length $`200R`$ with midpoint $`A(s)`$ such that $`A([s_-,s_+])`$ lies within $`R/100`$ of $`S`$ and $`A(s_-),A(s_+)`$ lie within $`R/100`$ of the two end points of $`S`$. There is $`C=C(\varepsilon',\vartheta)`$ such that the set of all $`s`$ for which more than $`C`$ dyadic numbers in $`[h_0,\ell]`$ are not straight has measure at most $`\vartheta\ell`$.*

*Proof.* Extend $`A`$ by constants to $`ℝ`$. Let $`𝒢_0`$ be the dyadic grid and $`𝒢_1`$ the grid whose intervals of length $`2^{-i}`$ are shifted by $`(-1)^i2^{-i}/3`$; both are nested, and every interval $`I'`$ lies in some $`I\in𝒢_0\cup𝒢_1`$ with $`3|I'|\le|I|<6|I'|`$. Let $`\tau=\varepsilon'/960000`$, $`\rho=400R/\varepsilon'`$, and suppose that $`I'=[s-\rho,s+\rho]\subset[0,\ell]`$ and that $`I\supset I'`$ is not bad in the sense of Lemma 2. For $`u\in I`$ we have $`|A(u)-A(s)-(u-s)m_I|\le2\tau|I|\le24\tau\rho=R/100`$. Since $`2\rho>h_0`$, $`2\rho\varepsilon'\le|A(s+\rho)-A(s-\rho)|\le2\rho|m_I|+48\tau\rho`$, so $`|m_I|\ge\varepsilon'-24\tau\ge\varepsilon'/2`$. Let $`t=100R/|m_I|\le\rho/2`$, $`s_\pm=s\pm t`$, and let $`S`$ be the segment with the end points $`A(s)\pm tm_I`$. So $`R`$ is straight at $`s`$, and $`s_+-s_-=2t\le C_1R`$. It remains to count the exceptions. (1) $`I'\not\subset[0,\ell]`$: the $`s`$ at a distance less than $`\vartheta\ell/4`$ from $`0`$ or $`\ell`$ have measure at most $`\vartheta\ell/2`$; for the other $`s`$ this happens only for $`R>\vartheta\varepsilon'\ell/1600`$, that is for at most $`\log_2\frac{1600}{\vartheta\varepsilon'}+1`$ dyadic $`R\le\ell`$. (2) $`I'\subset[0,\ell]`$, but $`I`$ is bad: since $`\frac16|I|<|I'|=800R/\varepsilon'\le\frac13|I|`$, every $`I`$ belongs to only one dyadic $`R`$, and $`|I|<12\rho\le6\ell`$. So all these $`I`$ lie in the at most four intervals of $`𝒢_0,𝒢_1`$ with length in $`[6\ell,12\ell)`$ which meet $`[0,\ell]`$. By Lemma 2, applied to these four intervals, the number of the bad $`I\ni s`$ has an integral of at most $`48C(\tau)\ell`$ over $`[0,\ell]`$; so it is at most $`96C(\tau)/\vartheta`$ off a set of measure $`\vartheta\ell/2`$. $`\square`$

If $`A`$ is $`(\varepsilon',h_0)`$-chord-arc, then $`|m_I|\ge\varepsilon'`$ for $`|I|>h_0`$. So the unoriented direction of $`m_I`$ is defined, and it changes by a fixed amount only a bounded number of times above a typical point. If $`I`$ is not bad with $`\tau\ll\varepsilon'`$, then $`A(I)`$ is close to a segment of length $`\ge\varepsilon'|I|`$, which is traversed once.

## 3. A measure on arcs that does not depend on $`J`$

Let $`0<\varepsilon'\le\frac18`$, $`h_0>0`$, let $`n`$ be so large that $`\varepsilon_n\le\frac12`$, $`n\le N`$, and let $`J`$ be a random set of $`n`$ labels with the uniform distribution. For fixed $`J`$ let $`-\frac1n\sum_{l\in J}y_l=\sum_\tau\kappa_J(\tau)(\delta_{q_\tau}-\delta_{p_\tau})`$ with $`\sum_\tau\kappa_J(\tau)|q_\tau-p_\tau|\le\varepsilon_n`$ (a finite sum). The directed edges $`\sigma\in\Sigma_l`$, $`l\in J`$, with the weights $`\pi_l(\sigma)/n`$ and the label $`l`$, and the edges $`\tau`$ with the weights $`\kappa_J(\tau)`$ and the label $`\mu`$, form a finite directed multigraph with the same total weight of incoming and outgoing edges at every vertex. So it is a finite sum of simple directed cycles with positive weights, and the weight of every edge is the sum of the weights of the cycles through it. (*Corrected on 31 December 2026:* the word "simple" was missing. A cycle which passes an edge twice would count twice for this edge.) We apply Lemma 1 to every cycle. The result is a finite set $`𝒞_J`$ of chains with weights $`w_J>0`$; let $`𝒜_J`$ be the set of their arcs, each with the weight of its chain. (We write $`T_J`$ for this weighted family of arcs.) Every arc $`A`$ has a label function $`\lambda_A:[0,|A|]\to J\cup\{\mu\}`$ (additional segments have the label $`\mu`$), and for almost all $`s`$ with $`\lambda_A(s)=l`$ a point $`z_A(s)=(\sigma,A(s))\in𝒟_l`$; there $`A'(s)`$ is the direction $`e_\sigma`$ of $`\sigma`$. For $`l\in J`$ and measurable $`\varphi`$ on $`𝒟_l`$ which are nonnegative or bounded
```math
\sum_{A\in𝒜_J}w_J(A)\int_{\lambda_A(s)=l}\varphi(z_A(s))\,ds=\frac1n\int\varphi\,dv_l ,\qquad(3.1)
```
```math
\sum_Aw_J(A)\,|\{\lambda_A=\mu\}|\le\varepsilon_n+3\varepsilon',\qquad\sum_Aw_J(A)|A|\le2,\qquad\sum_{\text{chains}}w_J\cdot\text{gap}\le3\varepsilon' .\qquad(3.2)
```

*Quantile.* Let $`0<\eta<1`$. For almost all $`z\in𝒟_l`$ (all points except the vertices and the finitely many end points of the arcs of all $`J`$) and $`J\ni l`$ let $`\omega_{J,z}`$ be the probability on the pairs $`(A,s)`$, $`A\in𝒜_J`$, $`z_A(s)=z`$, which is proportional to $`w_J(A)`$. (By (3.1) the total weight is $`\pi_l(\sigma)/n`$.) Let
```math
F_z(R)=𝔼_J\bigl[\omega_{J,z}\{|A|\ge R\}\,\big|\,l\in J\bigr],\qquad r^*(z)=\max\{R:F_z(R)\ge\eta\}.
```
So $`F_z(r^*(z))\ge\eta`$, and under the condition $`l\in J`$ the arc of $`J`$ through $`z`$ has a length $`>r^*(z)`$ with probability at most $`\eta`$.

**Proposition 3.** *Let $`𝒜=\bigsqcup_J𝒜_J`$ and $`\Lambda(A)=ℙ(J)w_J(A)`$ for $`A\in𝒜_J`$. Then $`\sum_A\Lambda(A)|A|\le2`$, and for all $`l\le N`$ and all measurable $`\varphi\ge0`$ on* $`𝒟_l`$
```math
\int\varphi\,dv_l\le\frac N\eta\sum_{A\in𝒜}\Lambda(A)\int𝟏[\lambda_A(s)=l,\ |A|\ge r^*(z_A(s))]\,\varphi(z_A(s))\,ds .
```

*Proof.* By (3.1) and the definition of $`\omega_{J,z}`$ the sum over $`A\in𝒜_J`$, $`J\ni l`$, is $`ℙ(J)\frac1n\int\varphi(z)\,\omega_{J,z}\{|A|\ge r^*(z)\}dv_l(z)`$. Summation over $`J\ni l`$ gives $`\frac nN\cdot\frac1n\int\varphi(z)F_z(r^*(z))\,dv_l\ge\frac\eta N\int\varphi\,dv_l`$. $`\square`$

So $`v_l`$-almost every point of $`𝒟_l`$ lies on arcs which are at least as long as the arcs of most $`T_J`$, $`J\ni l`$, through this point, and which come from a measure $`\Lambda`$ of total length $`\le2`$ that does not depend on $`J`$. The price is the density $`N/\eta`$.

## 4. What is sufficient

**Proposition 4.** *Let $`A_0\ge1`$. Suppose that for some $`n,N`$ and for every $`J`$ there are, for every chain $`𝒞\in𝒞_J`$, a measurable set $`G_{𝒞}`$ of points $`(A,s)`$, $`A`$ an arc of $`𝒞`$, $`\lambda_A(s)\ne\mu`$, and a function $`\Psi_{𝒞}:G_{𝒞}\toℝ`$ with the following properties.*

(a) *$`|\Psi_{𝒞}(A,s)-\Psi_{𝒞}(A',s')|\le A_0|A(s)-A'(s')|`$ for all $`(A,s),(A',s')\in G_{𝒞}`$.*

(b) *For almost all $`(A,s)\in G_{𝒞}`$ the derivative $`\Psi'(A,s)`$ of $`\Psi_{𝒞}(A,\cdot)`$ at $`s`$ with respect to the set $`\{s':(A,s')\in G_{𝒞}\}`$ exists (it does by (a)), and*
```math
𝔼_J\sum_{𝒞}w_J(𝒞)\int_{G_{𝒞}}\bigl|\Psi'(A,s)-(f_{\lambda_A(s)}\circ A)'(s)\bigr|ds\le\frac\delta4 .
```
(c) *$`𝔼_J\sum_{𝒞}w_J(𝒞)\,|\{(A,s):\lambda_A(s)\ne\mu\}\setminus G_{𝒞}|\le\frac\delta{8A_0}`$.*

*Then $`A_0(\varepsilon_n+6\varepsilon')\ge\frac\delta4`$.* So, if such functions exist for one $`n`$ with $`A_0\varepsilon_n<\frac\delta8`$, for $`\varepsilon'=\frac\delta{100A_0}`$, for some $`h_0>0`$ and for some $`N`$, then (1.1) is impossible for this $`N`$.

*Proof.* By McShane's theorem $`\Psi_{𝒞}`$ extends to an $`A_0`$-Lipschitz function $`\tilde\Psi_{𝒞}`$ on $`ℝ^2`$ (points of $`G_{𝒞}`$ with the same position have the same value by (a)). In a chain the sum of the increments of $`\tilde\Psi_{𝒞}`$ along the arcs is at most $`A_0`$ times the gap. So by (3.2) $`\bigl|\sum_{𝒞}w_J\sum_A\int(\tilde\Psi_{𝒞}\circ A)'ds\bigr|\le3A_0\varepsilon'`$. The part of the integrals over $`\{\lambda_A=\mu\}`$ is at most $`A_0(\varepsilon_n+3\varepsilon')`$. At almost all points of $`G_{𝒞}`$ the derivative of $`\tilde\Psi_{𝒞}\circ A`$ is $`\Psi'`$. Off $`G_{𝒞}`$ we use $`|(\tilde\Psi_{𝒞}\circ A)'|\le A_0`$ and $`|(f_l\circ A)'|\le1`$. Therefore
```math
𝔼_J\sum_Aw_J(A)\int_{\lambda_A\ne\mu}(f_{\lambda_A(s)}\circ A)'(s)\,ds\le A_0(\varepsilon_n+6\varepsilon')+\frac\delta4+(A_0+1)\frac\delta{8A_0}\le A_0(\varepsilon_n+6\varepsilon')+\frac\delta2 .
```
By (3.1) the left side is $`𝔼_J\frac1n\sum_{l\in J}\langle f_l,y_l\rangle\ge\delta`$. So $`A_0(\varepsilon_n+6\varepsilon')\ge\frac\delta2`$. $`\square`$

Two things are gained. The Lipschitz condition (a) is needed only for *good* points of *one* chain, that is, at distances at most four times the length of its arcs, and for most $`(J,z)`$ this length is at most $`4r^*(z)`$. And (b), (c) are linear in the measures $`v_l`$, so that they can be checked with Proposition 3 along arcs that do not depend on $`J`$.

## 5. Good points, and what happens where strands cross

Fix $`0<\kappa<1`$. Let $`z\in𝒟_l`$, $`l\in J`$, and let $`\alpha\in𝒜`$, $`\alpha(s_z)=x`$, be an arc through $`z`$ with $`|\alpha|\ge r^*(z)`$ (a "strand" of $`z`$, independent of $`J`$ for given $`z`$). We say that $`J`$ is *flat along* $`\alpha`$ at $`z`$ if
```math
|f_i(\alpha(s))-f_i(x)|\le\kappa|s-s_z|\qquad\text{for all }s\in[0,|\alpha|]\text{ and all }i\in J\setminus\{l\}.\qquad(5.1)
```

**Lemma 5.** *There is $`M=M(\kappa,M_F)`$ such that for every arc $`\alpha`$ with $`\beta(\alpha,s)=\{i\le N:(5.1)\text{ fails for }i\text{ at the point }\alpha(s)\}`$, that is, $`|f_i(\alpha(s'))-f_i(\alpha(s))|>\kappa|s'-s|`$ for some $`s'`$,*
```math
\int_0^{|\alpha|}\#\beta(\alpha,s)\,ds\le M\,|\alpha| .\qquad(5.2)
```
*Therefore, with the measure of Proposition 3,*
```math
𝔼_J\,\frac1n\sum_{l\in J}\frac N\eta\sum_{\alpha\in𝒜}\Lambda(\alpha)\int𝟏[\lambda_\alpha(s)=l]\;𝟏[(J\setminus\{l\})\cap\beta(\alpha,s)\ne\emptyset]\,ds\le\frac{2(n-1)M}{\eta(N-1)}\longrightarrow0\quad(N\to\infty).\qquad(5.3)
```
So for large $`N`$ and most $`J`$ the set $`J`$ is flat along the strands at most points.

*Proof.* If $`i\in\beta(\alpha,s)`$, then the uncentred maximal function of $`g_i=|(f_i\circ\alpha)'|`$ on $`[0,|\alpha|]`$ is greater than $`\kappa`$ at $`s`$, so the one of $`g_i𝟏[g_i\ge\kappa/2]`$ is at least $`\kappa/2`$. By the weak type inequality the set of these $`s`$ has measure at most $`\frac4\kappa\int g_i𝟏[g_i\ge\frac\kappa2]`$. At almost every $`s`$ the derivatives of all $`f_i\circ\alpha`$, $`i\le N`$, exist and are the limits of $`\langle f_i,u_h\rangle`$, $`u_h=(\delta_{\alpha(s+h)}-\delta_{\alpha(s)})/h`$, $`\|u_h\|\le1`$, $`h\to0`$; so by (1.1) at most $`M_F(\lceil4/\kappa\rceil)`$ labels have $`g_i(s)\ge\kappa/2`$. This gives (5.2) with $`M=\frac4\kappa M_F(\lceil4/\kappa\rceil)`$. For given $`l`$ and $`B\subset\{1,\dots,N\}`$ we have $`ℙ(l\in J,\ (J\setminus\{l\})\cap B\ne\emptyset)\le\frac nN\cdot\frac{n-1}{N-1}\#B`$. For given $`(\alpha,s)`$ there is at most one $`l=\lambda_\alpha(s)`$. So the left side of (5.3) is at most $`\frac1\eta\cdot\frac{n-1}{N-1}\sum_\alpha\Lambda(\alpha)\int\#\beta(\alpha,s)\,ds`$, and $`\sum\Lambda(\alpha)|\alpha|\le2`$. $`\square`$

**Lemma 6 (crossing).** *Let $`\kappa\le1`$, $`R>0`$, and let $`z_1,z_2,z_3`$ be points at which $`J`$ is flat along the strands $`\alpha_1,\alpha_2,\alpha_3`$, with labels $`l_1,l_2,l_3`$ and positions $`x_1,x_2,x_3`$, $`|x_a-x_b|\le R`$. Suppose that for $`a=1,2,3`$ there are parameters $`s_-<s_{z_a}<s_+`$ of $`\alpha_a`$, $`s_+-s_-\le C_1R`$, and a segment $`S_a`$ of length $`200R`$ with midpoint $`x_a`$ such that $`\alpha_a([s_-,s_+])`$ lies within $`R/100`$ of $`S_a`$ and $`\alpha_a(s_-),\alpha_a(s_+)`$ lie within $`R/100`$ of the two end points of $`S_a`$, and that the directions of $`S_1`$ and $`S_2`$ have an angle $`\ge\frac1{10}`$. Then for all* $`i\in J\setminus\{l_1,l_2,l_3\}`$
```math
|f_i(x_a)-f_i(x_b)|\le4C_1\kappa R\qquad(a,b\in\{1,2,3\}).
```

*Proof.* Two segments of length $`200R`$ whose midpoints have a distance $`\le R`$ and whose directions have an angle $`\ge\frac1{20}`$ intersect in a point which has a distance $`\le30R`$ from both midpoints, and the end points of each of them have a distance $`\ge3R`$ from the line of the other one, on different sides. So the two arcs cross, by the Jordan curve theorem. The direction of $`S_3`$ has an angle $`\ge\frac1{20}`$ with one of the directions of $`S_1,S_2`$. At a common point $`p`$ of the arcs of $`\alpha_a`$ and $`\alpha_b`$ (5.1) gives $`|f_i(p)-f_i(x_a)|\le C_1\kappa R`$ and $`|f_i(p)-f_i(x_b)|\le C_1\kappa R`$. So $`|f_i(x_a)-f_i(x_b)|\le2C_1\kappa R`$ for the pairs that cross, and we need at most two steps. $`\square`$

(That the arcs cross, also if they are not graphs, follows also from the theorem of Poincaré and Miranda, see Section 6.3 of `AUDIT-PLANE-UNIFORM-MODULI-4.md`.)

**(5.4)** *Let $`z_1,z_2`$ be as in Lemma 6, and let $`z,z'`$ be two more points at which $`J`$ is flat along strands with the property in Lemma 6, with labels $`l,l'`$ and positions $`x,x'`$; all four positions have mutual distances $`\le R`$. Then $`|f_i(x)-f_i(x')|\le8C_1\kappa R`$ for all $`i\in J\setminus\{l_1,l_2,l,l'\}`$. So $`\bigl|\sum_{i\in J}(f_i(x)-f_i(x'))\bigr|\le4|x-x'|+8C_1n\kappa R`$, and this is at most $`(4+16C_1n\kappa)|x-x'|`$ if $`|x-x'|\ge R/2`$.*

*Proof.* Lemma 6 for $`(z_1,z_2,z)`$ and for $`(z_1,z_2,z')`$, both compared with $`x_1`$. $`\square`$

We say that there is a *conflict* at the scale $`R`$ between two points at which $`J`$ is flat along their strands if their distance is between $`R/2`$ and $`R`$ and more than four labels of $`J`$ change between them by more than $`8C_1\kappa R`$. We call a strand of $`z`$ *good* at the scale $`R`$ if $`J`$ is flat along it at $`z`$ and it has the property in Lemma 6. *A conflict at the scale $`R`$ between two points with good strands is possible only at places where all good strands are parallel up to an angle $`\frac1{10}`$;* this is (5.4). By Lemma 2' the property in Lemma 6 holds for most points and all but a bounded number of scales: we apply the lemma to all $`\alpha\in𝒜`$ with $`\vartheta=\eta\vartheta_1`$. The exceptional set does not depend on $`J`$, so by Proposition 3 the mean over $`J`$ of the $`\frac1n\sum_{l\in J}v_l`$-measure of the points $`z`$ all of whose strands are exceptional is at most $`\frac1\eta\sum_\alpha\Lambda(\alpha)\,\vartheta|\alpha|\le2\vartheta_1`$. The constant $`C_1`$ depends on $`\varepsilon'`$, so $`\kappa`$ has to be small compared with $`\varepsilon'/n`$. Nothing is said about scales below $`h_0`$.

## 6. Parallel strands can be ordered

**Lemma 7.** *Let $`I`$ be an interval, $`(\Omega,\rho)`$ a finite measure space of mass $`m`$, and $`Y_\omega:I\toℝ`$, $`\omega\in\Omega`$, $`L`$-Lipschitz functions (measurable in $`\omega`$). For $`t\in I`$ let $`\lambda_t`$ be the image of $`\rho`$ under $`\omega\mapsto Y_\omega(t)`$, and $`Y(t,z)=\inf\{y:\lambda_t(-\infty,y]\ge z\}`$, $`0<z<m`$. Then $`Y(t,\cdot)`$ is nondecreasing, $`Y(\cdot,z)`$ is $`L`$-Lipschitz, and the image of $`dz`$ under $`Y(t,\cdot)`$ is $`\lambda_t`$.*

*Proof.* If $`\lambda_t(-\infty,y]\ge z`$, then $`\lambda_{t'}(-\infty,y+L|t-t'|]\ge z`$, because $`Y_\omega(t)\le y`$ implies $`Y_\omega(t')\le y+L|t-t'|`$. So $`Y(t',z)\le Y(t,z)+L|t-t'|`$. The other statements are clear. $`\square`$

So any family of graphs over one axis, with crossings and with arbitrary orientations, can be replaced by an ordered family with the same slices. If one uses at the scale $`r`$ only the graphs whose intervals are longer than $`Cr`$, then the slices depend on the scale ("births"); in the mean over $`t`$ the newborn masses are absolutely summable, because the total length is finite. (This is an explanation; it is not used in Sections 1–6.)

## 7. What is missing

*This section was written before `NOTE-PLANE-UNIFORM-MODULI.md`. There the missing functions are constructed, for systems with uniform moduli, with the help of the law in `NOTE-LAW-IN-A-BOX.md`.*

It would be sufficient to have, for most $`J`$, functions $`\Psi_{𝒞}`$ as in Proposition 4 with a constant $`A_0`$ that does not depend on $`n`$. I expect that the difficulty is concentrated on the places where all good strands are parallel, because of Lemma 6 and (5.4); but in the transversal case the functions have to be constructed, too. For parallel strands the problem is the *directed model with births*: 1-Lipschitz ordered graphs $`Y(t,z)`$, functions $`f_l(t,z)=f_l(t,Y(t,z))`$, and for every $`J`$ a function $`U_J`$ which is surely $`A_0`$-Lipschitz between the strands at every time, and whose derivative along the strands is close to that of $`\sum_{l\in J}f_l`$, such that the *square* of the norm of the difference in $`L^2(dt\,dz)`$ has a mean $`o(n/N)`$ over $`J`$ (this compensates the density $`N/\eta`$ in Proposition 3), at all scales (maximal function). The laws at different places have to fit together where the direction changes. None of this is proved here.

The restriction to uniform moduli is used in Sections 1, 3 and 5 (counting). For arbitrary moduli one has to replace the random $`n`$-set by a vector of labels from groups $`I_j`$ with probabilities $`\pi_j`$, as in [BA].
