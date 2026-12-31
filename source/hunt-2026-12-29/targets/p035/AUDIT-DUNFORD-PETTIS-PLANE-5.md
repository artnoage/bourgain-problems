*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is Sections 4 to 7 of the audited version of `NOTE-DUNFORD-PETTIS-PLANE.md`. The findings are carried out in the published version: R1 to R3, R5, R6 and R8 with the texts of this report, R4 with the text of item Q-18 of the authors' own list of corrections; for R7 there is a pointer to Section 4.1 below, which contains a second derivation of Lemma 6.1. Theorem S, Sections 1 to 3 and the quoted statements of [G], [R] and [P] are taken as given; `AUDIT-DUNFORD-PETTIS-PLANE-3.md` and `AUDIT-DUNFORD-PETTIS-PLANE-4.md` are about Theorem S and Sections 1 to 3, `AUDIT-DUNFORD-PETTIS-PLANE-1.md` and `AUDIT-DUNFORD-PETTIS-PLANE-2.md` about [G], `AUDIT-PLANE-UNIFORM-MODULI-4.md` and `AUDIT-PLANE-UNIFORM-MODULI-5.md` about [R] and [P]. sha256 of the original report: 47e925e21f5bd0773d950fcd0df35b3063ae182d782f93028720f0afa29290ec.*

# Audit of `NOTE-DUNFORD-PETTIS-PLANE.md`, Sections 4, 5, 6 and 7

(31 December 2026; the auditor is an AI agent outside of the authors' team)

**Object.** The audited version of [Q] = `NOTE-DUNFORD-PETTIS-PLANE.md` (sha256 `f7fb7551…`), Sections 4 to 7, with the quotations of the audited version of [P] = `NOTE-PLANE-UNIFORM-MODULI.md` (sha256 `a5f2f6d3…`) in them. All hashes agree with the values that were given to me. Theorem S (with (S.6), Lemma S0 and the event $`𝒩'`$), Sections 1 to 3 of [Q] and the quoted statements of [P], [R], [G] are taken as given. At every place where they are used I checked that the statement says what is needed and that its hypotheses hold.

## 0. Verdicts

| Statement | Verdict |
|---|---|
| 4.1: (4.1), (4.2), independence, existence of the squares | VALID |
| 4.2: (4.3), (4.4), $`𝒲_P`$, application of Proposition G and Theorem S, $`p^\sharp\notin𝒜_*`$ | VALID |
| 4.3: recursive definition of $`B_j`$ | VALID |
| Lemma 4.1 | VALID |
| Lemma 4.2 | VALID |
| 4.4: (4.5), (4.6) | VALID |
| (5.1) and the definition of good points | VALID |
| Lemma 5.1 | VALID |
| Proposition 5.2 | VALID |
| (6.1) and $`\#ℰ(\zeta)\le m_0`$ | VALID |
| Lemma 6.1 | VALID |
| (6.5) | VALID |
| Lemma 6.2 | VALID |
| Section 7: (P1), (P2), (P3), conclusion | VALID |
| **Part 5 as a whole** | **VALID** |

I read the part five times line by line (the last time after all tests), recomputed every constant, and tried to break the statements by examples and by computer. I found no gap, no wrong constant, no constant that is used before it is chosen, and no estimate that is needed under $`ℙ^{k,i}`$ but proved only in the mean. There are eight remarks; all of them are editorial.

## 1. Findings

None of the following points is an error, and the proof is complete without them. The seriousness is "editorial" for all of them.

**R1** (4.2, coordinates). Directions have no orientation, so "the coordinates for this axis" are fixed only up to signs; and the nearest lattice point can fail to be unique (for a null set of $`\omega`$). *Add:* "For every direction which occurs we fix an orientation and an orthogonal unit vector once and for all; if the nearest lattice point is not unique, we take the first one in a fixed order." ([P], 4.2, has the second half.)

**R2** (4.2 and proof of Lemma 4.2, "$`𝖨_1`$ determines the phase"). A pair $`w=(A,𝖨)`$ must not be a piece and an interval of a phase at the same time; otherwise $`𝒲_P^0`$ and the sentence would be ambiguous. This cannot happen: pieces have lengths $`\le2K_A\beta_1h_0<K_Ah_0=h_1`$, intervals of phases have lengths $`\ge h_1`$. *Add* this half-sentence.

**R3** (1.4, table, last row). The negligible quantities are also used in (P2), where $`2\sum_k\eta_k`$ has to be small against $`\beta_0`$. This is contained in item 7 of 1.4. *Add* "(P2)" in the last column.

**R4** ((G6) and (N3) of Case (β)). If the law square in question has no active points, no law was chosen in it. Then the conditions are void: a point $`o\in𝒪(p)`$ with $`x(o)\in P`$, $`D(o)\le3\delta_j(x)\le\ell(P)`$ would be active, and in Case (β) all points to which (N3) is applied are active in $`P_0`$. *Add:* "If $`P`$ (or $`P_0`$) has no active points, the condition is void."

**R5** (Section 7, conclusion). $`\omega`$ also has to be chosen outside of the null set of the $`\omega`$ for which one of the sections in question is not measurable (the functions are measurable for the completed measures only). This is possible, because the set of the $`\omega`$ with sum of the integrals $`\le\beta_0`$ has probability $`\ge\frac12`$.

**R6** (Lemma 5.1, (G5)). The proof says "(S4) for fixed $`\omega`$". It is meant for $`p`$ and for each of the at most $`C`$ points of $`𝒪(p)`$, as in (G4). *Add* "for each of the at most $`C+1`$ points".

**R7** (Lemma 6.1). The proof is correct. It becomes shorter if the level is chosen by the function $`\delta_n(x_0)`$ and not by the points of $`𝒞`$; then neither (S2), nor $`\mathrm{PF}(x_0,4\rho)`$, nor the device with $`2\rho`$ is needed. This is my second derivation, Section 4.1 below.

**R8** (4.2, measurability). Whether a given pair $`w`$ belongs to $`𝒲_P`$ is a condition of the form "there is $`p\in F_j`$ with $`x(p)\in P`$, …", with an uncountable set of $`p`$. The claim of the text ("measurable with respect to the completed measures") is right for a simple reason, which could be added: for a fixed side $`2^r`$ and a fixed index $`z`$ the set of the translations $`u`$ for which this holds is a union of translates of a half-open square. Such a union is always Lebesgue measurable, because it differs from the union of the open squares only by points at which this open set has a lower density $`\ge\frac14`$, and these form a null set.

## 2. Line-by-line check

The numbers in this section are my own; the text usually has more room.

### 2.1. Random squares (4.1)

* (4.1). Let $`\ell=\ell(P)`$. The parent of $`P`$, if it belongs to the grid, contains $`z`$ with $`\sigma(z)<2\ell`$; so $`\sigma\le2\ell+\frac1{20}2\sqrt2\,\ell\le2.15\,\ell`$ on $`P`$. If $`\ell=2^{r_0}`$, then $`\sigma\le\ell`$.
* (4.2). $`\ell(P)\in[\frac13\sigma(x),\sigma(x)]`$ leaves at most two powers of 2; for each of them the probability is $`1-(1-2u)_+^2\le4u`$.
* $`\sigma_j`$ and $`\frac1{20}\delta_j`$ are bounded ($`s_j\le T_j^*\le\max T`$). Their Lipschitz constants are $`\le10^{-4}`$ (this needs $`\epsilon\le\frac1{50}`$) and $`\frac1{20}`$. They depend neither on $`J`$ nor on $`\omega`$. So all grids can be taken independent of each other and of $`J`$.
* Existence of the squares at $`x=x(p)`$, $`p\in F_j`$: $`s_j(x)>0`$ by Lemma 3.1(e); $`D_j(x),D_{j-1}(x)>0`$, because $`x\notin X_\times`$; $`s_{j-1}(x)>T(p)/\epsilon`$ by Lemma 3.1(c); $`d_j\ge s_j`$, hence $`\delta_j(x)>0`$; $`\delta_{j-1}\ge s_{j-1}`$ for $`j\ge3`$.

### 2.2. The laws (4.2)

* *Directions.* Two active points of $`P`$ with an angle $`\ge\theta_0`$ would give $`D_j\le\sqrt2\,\ell`$ at their positions, but $`D_j\ge10^4\ell`$ on $`P`$.
* *Position.* $`|t(x(p))-t_P|`$ and $`|y(x(p))-y_P|`$ are $`\le0.73\,\ell`$. So $`t(x(p))\in I_P`$, with a distance $`\ge4\ell`$ from the ends, and $`|Y_w-y_P|\le(0.73+\beta_5+2\theta_0\cdot5.73)\ell\le0.85\,\ell`$ on $`I_P`$.
* *$`𝖨(p)`$ is an interval of the phase:* $`2D(p)\le2\ell\le K_2\ell`$ and $`2K_2\ell\le\epsilon s_j(x(p))\le T(p)`$.
* *Last phases.* $`\epsilon s_j(x(p))\le T(p)=\ell_b`$ gives (4.3). In the coordinate $`t`$ the piece extends at least $`2K_2\ell\cos\,\theta_0\ge199\,\ell`$ to both sides of $`t(x(p))`$, and $`I_P`$ lies within $`5.73\,\ell`$ of $`t(x(p))`$. So on $`I_P`$ $`Y_w`$ is the affine function whose graph is a part of the closed piece.
* *Hypotheses of Proposition G and Theorem S.* $`𝒳_0=\mathrm{Lip}_0(ℝ^2)`$, $`\|f_i\|\le1`$; the $`i_k`$ are independent, all values have positive probability, $`ℙ(i_k=0)=\frac12`$; $`𝔼|𝗎(f_{i_k})|\le\frac12\eta_k`$ by (0.2); $`\bar\eta\le1`$ (item 7); $`\theta_0\le\frac1{100}`$; $`|I_P|=10\ell`$; $`𝒲_P`$ is finite, $`m_w=\Lambda(A)>0`$; $`Y_w`$ is $`2\theta_0`$-Lipschitz (so $`c_1=1`$), $`|Y_w-y_P|\le5\ell`$, affine for $`w\in𝒲_P^0`$; $`\eta_S\le\theta_0`$, $`\kappa\le\frac12`$, $`\nu_3\le\frac12\nu_2\le\frac14`$; $`D=0`$ for last phases only, and $`h_*\le D\le\ell`$ for all other active points. All of them hold.
* *$`p^\sharp\notin𝒜_*`$.* By (S.6) a point of $`𝒜_*`$ is $`(w,t,0)`$ with $`w\in𝒲_P^0`$, such that another affine function $`Y_{w'}\ne Y_w`$, $`w'\in𝒲_P^0`$, agrees with $`Y_w`$ at $`t\in I_P`$. As both graphs over $`I_P`$ are parts of closed pieces on different lines, $`(t,Y_w(t))\in X_\times`$. But $`(t,Y_w(t))=x(p)\notin X_\times`$ if $`(w,t,0)=p^\sharp`$. (Coincident graphs are excluded in the proof of (S.6), and points with $`D>0`$ never belong to $`𝒜_*`$.)
* *Countably many data.* $`\ell(P)=2^r`$, finitely many $`e_P`$, lattice points, finite sets of pairs $`(A,𝖨)`$ from a countable set. Neither the translation $`u`$ of the grid nor $`J`$ occurs in the data. So one choice of the law, of $`ℋ'`$, of the reference points etc. for each of the data is possible, and it is the same for all $`J`$.

### 2.3. Base points (4.3)

* *Recursion.* $`B_1,\dots,B_{j-1}`$ determine $`d_j,\mathrm{Rem}_j,s_j,F_j,D_j,\sigma_j`$; these and $`𝒟_j`$ determine $`𝒫_j`$, the data and the admissible points; then $`B_j`$ is defined by a probability over $`\omega`$. Admissibility is defined by probabilities over the labels, so it does not depend on the random $`J`$. Hence $`B_j`$ depends neither on $`J`$ nor on $`\omega`$.
* *Lemma 4.1.* I went through the proof of [P], Lemma 4.1(i), with the present $`\sigma_j`$. Charge $`m_w\ell(P)`$ to the points $`s'\in𝖨'`$, $`(A,s')\in𝒯_1`$, where $`2\ell(P)\le|𝖨'|<4\ell(P)`$. For given $`s'`$ there are at most $`C_0`$ phases (with the same $`T`$); two charging points satisfy $`|x(p_1)-x(p_2)|\le8c_\sigma\max s\le\frac4{K_2}T\le2T`$, so at most two levels occur by Lemma 3.1; for a given level $`\sigma_j`$ changes between $`x(p)`$ and $`A(s')`$ by at most $`\frac{4\ell(P)}{100K_2}`$, so at most two values of $`\ell(P)`$, at most $`C`$ squares $`P`$, and one $`𝖨(p)\supset𝖨'`$ are possible. This needs $`K_2\ge2`$ only; the classes of [P] and the labels do not occur. The bound does not depend on the number of levels.
* *Lemma 4.2.* The map $`p\mapsto(A,s,𝖨(p))`$ is injective, so the measure is $`\sum_{P,w}m_w|S_w|`$. Last phases: $`|\frac d{ds}t(A(s))|\ge\cos\,\theta_0`$, so $`|S_w|\le2|E_w|`$. Other phases: $`|t(A(s'))-t_p|\le2D(p)`$ implies $`|s'-s|\le4.01D(p)/\varepsilon'`$ by (2.2) (with $`h=|s'-s|`$, if this is $`\ge D(p)`$); Vitali with $`\frac14D+\frac14D_\nu\le\frac34D_\nu\le2D_\nu`$; the disjoint intervals lie in $`I_P`$ (distance $`\ge4\ell`$ from its ends) and so in $`E_w`$ by Lemma S0; hence $`|S_w|\le\frac{17}{\varepsilon'}|E_w|`$. Points which are not active are admissible by definition. Then Lemma S0, Lemma 4.1, the mean over $`\omega`$ and Chebyshev's inequality give the claim. The bound is negligible in the sense of 1.4, because $`\eta_S,\kappa,\nu_4,\varepsilon',C_0`$ are fixed before $`\nu_2,\nu_3,𝜼`$.

### 2.4. The function $`V`$ (4.4)

* $`0<\delta_j(y_Q)`$, since $`y_Q\in Q`$ and $`\ell(Q)\le\frac1{20}\delta_j`$ on $`Q`$. For an attached $`Q`$ $`d_j(y_Q)<\infty`$, so there is a base point of a level $`<j`$ with maximum $`\le\frac32d_j(y_Q)`$ (also in the countable dense subset, since the infimum is strictly smaller). A base point of level $`i\le j-2`$ has the maximum $`\ge d_{i+1}(y_Q)\ge d_{j-1}(y_Q)\ge s_{j-1}(y_Q)>2d_j(y_Q)`$. So $`o(Q)\in B_{j-1}`$.
* The recursion (4.6) goes down by one level in each step and ends at $`j=1`$ or at a square which is not attached. $`V(Q)`$ is defined for every $`Q`$, and for given $`(J,\omega)`$ it is one number.
* The jump between attached and not attached squares does no harm: in all comparisons the two points lie in the same $`Q`$, or both squares are attached. I checked this in every case below.

### 2.5. Good points, Lemma 5.1

* (5.1). With $`\delta=\delta_j(x)`$: $`\frac\delta{120}\le\ell(Q')\le\frac{3\delta}{40}`$, $`|y_{Q'}-x|\le0.554\,\delta`$, $`d_j(y_{Q'})=\delta_j(y_{Q'})\le1.554\,\delta`$, $`D(o)\le2.34\,\delta`$, $`|x(o)-x|\le2.89\,\delta`$. The $`Q'`$ are disjoint, so $`\#𝒪(p)\le\pi(0.607)^2\,120^2<1.7\cdot10^4`$.
* Witnesses exist, because $`D_i(x)>0`$ for $`i=j-1,j`$.
* *Lemma 5.1.* (G1) five points of $`𝒯_1`$: $`5\nu_3`$. (G2) $`4\cdot8\theta`$. (G3) (2.5) twice, with radii that depend on $`p`$ only. (G4) $`(1+C)(\nu_4+C_*(\nu_2+\nu_3\nu_2^{-2}))`$. (G5) (S4) for at most $`1+C`$ points. (G6) (S5) with $`x_*=x\in P`$, $`\rho=4\delta_j(x)\le\ell(P)`$, $`|\hat x(o)-x|\le2.9\,\delta_j(x)`$, $`D(o)\le2.4\,\delta_j(x)`$; the number $`v`$ gives $`2\cdot\frac\eta8\cdot4\delta_j(x)=\eta\delta_j(x)`$. (G7) the label $`k`$ contributes at most $`\beta_5D`$, the others exceed $`D`$ with probability $`\le\beta_5\sum\eta_{k'}`$, for each of at most $`1+C`$ points. All these bounds hold under every $`ℙ^{k,i}`$, also for $`i=0`$; $`(k,i)`$ is arbitrary and has nothing to do with the own label of $`p`$ or $`o`$. The order of the randomness is discussed in Section 4.2.

### 2.6. Proposition 5.2

*The cases are complete.* By Lemma 3.1(d) ($`R\le\epsilon_2T(p)\le T(p)/\epsilon`$) $`j'\in\{j,j-1\}`$. Case I is $`j'=j`$ with $`j=1`$ or $`\delta_j(x)\ge K_3R`$. Everything else ($`j'=j\ge2`$ with $`\delta_j(x)<K_3R`$, or $`j'=j-1`$) has $`j\ge2`$ and goes through the preparation; then II or III according to $`\ell(P_{j-1}(x))`$, and II(a) or II(b). For $`j=2`$ the term $`V(Q_1)`$ does not exist and (5.4) is trivial. In Case I with $`j=1`$ $`d_1=\infty`$, $`V(p)=\widehat W(p)`$.

| Case | What is used at $`p`$ and $`p'`$ | Bound that I get |
|---|---|---|
| I, $`j\ge2`$ | $`\ell(Q_j(x))\ge\frac{K_3R}{60}`$, layer $`\frac{100}{60}R>R`$: same $`Q_j`$ | $`V`$-terms cancel |
| I.1 | layer $`\ge10R`$: same $`P`$, both active and kept; (S2) with $`2R`$; (G7) | $`(2\hat A+4)R`$ |
| I.2(i) | $`\sigma_j(x')\le4K_4R`$, (G5); $`\mathrm{PF}(x,s_j(x))`$, $`s_j(x)\ge R`$ | $`2R+2`$ small |
| I.2(ii) | $`2D_j(x)\le R'`$; Lemma 2.3 with $`4R'`$ | $`5R+2`$ small |
| Preparation | $`Q,Q'`$ attached: $`2.1(K_3+1)R<s_{j-1}(y_Q)`$; (5.3): $`1.59`$, $`1.56`$ | $`V(p)-V(p')=V(o)-V(o')+`$ small |
| (5.4) | $`\theta\ell(Q_{j-1}(x))\ge10K_3R`$, $`\lvert x(o')-x\rvert\le1.7(K_3+1)R+R`$ | $`V(o)-V(o')=\widehat W(o)-\widehat W(o')`$ |
| II(a) | $`\lvert\hat x(o)-\hat x(o')\rvert\le11.3R`$, $`D\le4.8R`$; (S2) with $`12R`$; (G7) $`2\cdot9.6R`$; $`\mathrm{PF}`$ $`2\cdot5.1R`$ | $`(12\hat A+29.4)R+`$ small |
| II(b) | both $`\delta_j`$ in $`[2R,(K_3+1)R]`$; $`o'\in𝒪(p)`$; (G6) and $`\mathrm{PF}(x,4\delta_j(x))`$ at $`p`$ | $`2R+3`$ small |
| III | $`3K_6R<c_\sigma s_{j-1}(x)`$, so $`c_DD_{j-1}(x)\le3K_6R`$; (G5) at $`o,o'`$; Lemma 2.3 with $`4R'`$ | $`5R+4`$ small |

* *The witnesses of $`p`$ are enough.* Lemma 2.3 needs $`\mathrm{Fl}_J`$ at $`p_1,p_2,p,p'`$. At $`p,p_1,p_2`$ this is (G1) of $`p`$, at $`p'`$ it is (G1) of $`p'`$ itself. The transversality of the pair $`p_1,p_2`$ near $`x`$ is enough also for $`p'`$, because $`|x-x'|\le R`$. The conditions on $`T(p_a)`$ follow from $`s_j(x(p_a))\ge s_j(x)-R'`$ and from (5.2), those on $`T(p),T(p')`$ from $`R\le\epsilon_2\min(T(p),T(p'))`$.
* *The four labels in Lemma 2.3.* The exceptional labels $`k_0`$ at the four points may be different; this costs the factor 4 and nothing else.
* No Lipschitz bound for $`f_J`$ is used apart from $`\mathrm{Fl}`$, $`\mathrm{PF}`$, (S2), (G7). This is important, since $`f_J`$ has only the Lipschitz constant $`q`$.

### 2.7. Section 6

* (6.1): take the smallest $`i`$ with $`D_i\le r`$. For an exceptional $`r`$ this $`i`$ satisfies $`\epsilon_2T_i<r\le4K_0T_i`$, so $`\#ℰ(\zeta)\le C_0(\log_2\frac{4K_0}{\epsilon_2}+2)+C_0`$. This number depends only on $`C_0,K_0,\epsilon_2`$, which are chosen before $`m_0,K_7,K_8,\epsilon`$, and not on the system.
* *Lemma 6.1.* (6.4) needs $`\epsilon\le\frac1{80K_0}`$ and $`\epsilon\le\frac1{100K_0K_7}`$. Levels: a point of level $`i\le j-2`$ would give $`d_{j-1}(x_0)\le2\rho`$.
 *Case (α).* Failure of (N1) $`\le1440/K_7`$, of (N2) $`\le72/K_8`$, (N3) by (2.5). $`x(p)\in Q_j(x_0)`$ gives the same $`v_1`$. $`\sigma_j(x_0)<K_8\rho`$: (G5) gives $`2K_8\eta\rho`$. Otherwise (S2) with $`3\rho\ge2\rho+2\beta_5\rho`$, and $`\mathrm{PF}(x_0,4\rho)`$ for $`f_J(\hat x(p))-f_J(\hat x(p'))`$: $`(3\hat A+3+4\kappa)\rho`$.

 *Case (β).* Failure of (N1) $`\le48000K_7K_0\epsilon`$, of (N2) $`\le240K_7/K_8`$; (S5) with $`\rho_1=10K_7\rho\le\frac13K_8\rho\le\ell(P_0)`$, $`\theta_3\rho_1=\rho`$, $`\#E\le\pi(1+\sqrt2)^2<19`$. For $`p`$ of level $`j`$: $`d_j(x)\le(K_7+1)\rho`$, $`\ell(P_j(x))\le\rho`$, $`Q`$ attached since $`2.1(K_7+1)\rho<s_{j-1}(y_Q)`$, $`o\in𝒪(p)`$ kept, $`|x(o)-x_0|,D(o)\le(1.7K_7+2.7)\rho\le5K_7\rho`$. If $`\ell(Q)\ge\rho`$, then $`o^\sharp\in E`$; if $`\ell(Q)<\rho`$, then $`d_j(y_Q)=\delta_j(y_Q)\le60\rho`$, $`D(o)\le90\rho`$. Totals $`(90\hat A+1+\eta)\rho`$ for the level $`j`$, $`(\hat A+1)\rho`$ for the level $`j-1`$.

 *One number $`v`$.* $`v_1=V(Q_{j-1}(x_0))`$ and the number $`v'`$ of (S5) depend on $`(x_0,\rho,J,\omega)`$ only, so $`v`$ is the same for all points of both levels.

 *The event.* $`𝒞,j`$, the case, $`P_0`$, $`Q_{j-1}(x_0)`$, $`E`$ are defined by $`(x_0,\rho,\omega)`$; no point $`p`$, $`p'`$ and no label occurs. (N1), (N2) depend on $`\omega`$ only and $`\omega`$ is independent of $`J`$; (N3) is estimated for fixed $`\omega`$ under every $`ℙ^{k,i}`$.

 *Measurability of $`j`$.* With $`<2\rho`$ the set $`\{x_0:j\ge j_1\}`$ is open. In (A2) $`\rho`$ takes only countably many values, so measurability for each fixed $`\rho`$ is enough.
* (6.5): the points $`p_{i'}(\zeta),p_{i'+1}(\zeta)`$ satisfy (6.3) with $`\rho=D_{i'}`$; $`\sum_{i'\ge i}2A_3D_{i'}\le4A_3D_i`$.
* *Lemma 6.2.* $`r=0`$: $`R\to0`$ in Proposition 5.2. Case 1: $`(A_2+8A_3)r`$. Case 2: $`\rho\inℰ(\zeta)`$ because $`r\le4|\zeta|`$; (6.1) is used for $`\zeta`$ and for $`\zeta'`$ ($`r\le4|\zeta'|`$); only the event at $`x(\zeta)`$ is used, and it covers $`p_{i'}(\zeta')`$, too, because $`𝒩(x_0,\rho)`$ speaks about all good points with (6.3); $`(12A_3+2)r`$. The constant $`A_0=A_2+12A_3+2`$ covers both. The case that the pair is missing on the side of $`\zeta'`$ is symmetric.

### 2.8. Section 7

* (P3). $`\lambda(𝒯^c)\le3(\beta+\nu)`$; Lemma 4.2; $`2C_0(32\theta+C\nu_4+\nu)`$; $`2m_0(\theta_1+2\nu)`$. With $`\beta=c_0\beta_0`$, $`C_0\theta\le c_0\beta_0`$, $`C_0\nu_4\le c_0\beta_0`$, $`m_0\theta_1\le c_0\beta_0`$ the sum is $`\le Cc_0\beta_0+`$ negligible $`\le\frac14\beta_0`$. The points with $`A(s)\in X_\times`$ form a null set. Every estimate is applied with $`(k,i)=l(\zeta)`$, which is allowed, because it holds for every $`(k,i)`$.
* (P2). On one arc $`|x(\zeta)-x(\zeta')|\le|s-s'|\le|A|`$, so Lemma 6.2 applies to all pairs, and $`𝖴_J(A,\cdot)`$ is Lipschitz on $`𝖦`$. The decomposition (level, $`P`$, $`Q`$, piece, index $`r\le q`$ of $`𝖳_r`$) is countable and Borel for fixed $`(J,\omega)`$; almost every point of $`𝖦`$ is a point of density of its set, and there the derivative relative to $`𝖦`$ is the one relative to this set. On one set the terms $`V(Q)`$ cancel, and (S3) gives the slope $`\le\eta_S+\hat A\theta_0`$. The integral is $`\le2(\eta_S+\hat A\theta_0+\sum\eta_k)\le\frac{\beta_0}{25}+2\sum\eta_k\le\frac{\beta_0}4`$.
* *Conclusion.* The mean over $`\omega`$ of the sum of both integrals is $`\le\frac{\beta_0}2`$; fix $`\omega`$ with a sum $`\le\beta_0`$. For this $`\omega`$ (P1) holds for every $`J`$, and Proposition 1.2 applies.

## 3. Quoted statements and their hypotheses

| Quotation | Where | Check |
|---|---|---|
| [P], 4.1, (4.1), (4.2) | 4.1 | same definitions; Lipschitz constant $`\le\frac1{20}`$, boundedness hold; the grid is written out here |
| [P], Lemma 4.1(i) | Lemma 4.1 | $`\sigma_j`$ differs from [P] only through the pairs which are admitted in $`D_j`$; the proof uses only its Lipschitz constant $`\frac1{100K_2}`$, $`\sigma_j\le c_\sigma s_j`$, (4.1), Lemma 3.1 and the definition of $`𝒯`$; $`K_2\ge2`$ suffices |
| [P], (2.3) = (2.2) here | Lemma 4.2, Lemma 2.3 | $`D(p)\le h\le T(p)`$, $`\lvert s'-s\rvert\le\frac{K_A}8h`$ hold with $`h=\lvert s'-s\rvert`$ |
| [P], Lemma 3.1 | 4.1, 4.4, 5.2, 6 | holds for arbitrary $`B_j\subset F_j`$, so for the present $`B_j`$ |
| [P], 6.1 | 6.1 | word for word the same argument |
| Lemma 2.3 (from [P], Lemma 2.4) | I.2, III | distances, $`D\le4R'`$, $`T\ge\frac{400R'}{\theta_0\varepsilon'}`$ checked |
| Proposition G, Theorem S, (S.6), Lemma S0 | 4.2, 4.3 | hypotheses listed in 2.2 |
| (S1), (S4), (S5) | Lemma 5.1, Lemma 6.1 | for fixed $`\omega`$, points in $`𝒜\setminus𝒜_*`$; $`\eta_S\le c\theta_0\cdot\frac\eta8`$; $`x_*\in I_P\timesℝ`$, $`\rho\le\ell`$, $`E`$ finite and independent of $`J`$ |
| (S2), (S3) | I.1, II(a), 6.1(α); (P2) | statements for every $`J`$ about kept points of one and the same data |
| [G], Lemma G1 | (2.5) | the condition on $`i_k`$ does not matter, because the inequality is used for $`k_0=k`$ |

## 4. Second derivations

### 4.1. Lemma 6.1 (the step that I find most critical, because its form is new)

Let $`K:=K_7`$, $`\delta_1:=\infty`$. For $`i\ge1`$ we have $`\delta_{i+1}\le s_i`$, and $`s_i\le\delta_i`$, since $`s_i\le d_i`$ and $`s_i\le\epsilon s_{i-1}`$. So $`\delta_1\ge\delta_2\ge\dots`$, and $`\delta_i=0`$ for large $`i`$, as there are only finitely many levels. For $`x_0\inℝ^2`$, $`\rho>0`$ let $`n=n(x_0,\rho)\ge1`$ be the index with
```math
\delta_n(x_0)>K\rho\ge\delta_{n+1}(x_0).
```
The $`\delta_i`$ are continuous, so $`n`$ is a Borel function of $`(x_0,\rho)`$. It does not refer to any strand point, to $`J`$ or to $`\omega`$.

**Claim.** *A point $`p\in B_i`$ with (6.3) has the level $`i=n`$ or $`i=n+1`$. The case $`i=n+1`$ is possible only if $`s_n(x_0)\ge\frac\rho{10K_0\epsilon}`$ $`(\ge10K\rho)`$.*

*Proof.* If $`i<n`$, then $`\delta_n(x_0)\le d_n(x_0)\le\max(|x_0-x(p)|,D(p))\le\rho`$, a contradiction. If $`i>n`$, then $`s_{i-1}(x(p))>T(p)/\epsilon`$ by Lemma 3.1(c), so $`s_{i-1}(x_0)\ge\frac\rho{8K_0\epsilon}-\rho\ge\frac\rho{10K_0\epsilon}\ge10K\rho`$. For $`i\ge n+2`$ this contradicts $`s_{i-1}(x_0)\le s_{n+1}(x_0)\le\delta_{n+1}(x_0)\le K\rho`$. $`\square`$

*(a) $`s_n(x_0)<\frac\rho{10K_0\epsilon}`$.* All points with (6.3) have the level $`n`$. Let $`𝒩(x_0,\rho)`$ be the event that $`n=1`$ or $`\mathrm{dist}(x_0,\partial Q_n(x_0))\ge3\rho`$; by $`\delta_n(x_0)>K\rho`$ and (4.2) it fails with probability at most $`1440/K`$. On it $`V(p)=\widehat W(p)+v_1`$, $`v_1:=V(Q_n(x_0))`$ ($`:=0`$ for $`n=1`$), and $`\ell(P_n(x(p)))\le c_\sigma(s_n(x_0)+\rho)\le\rho`$. So $`|V(p)-v_1|\le\eta\rho`$ by (G5).

*(b) $`s_n(x_0)\ge\frac\rho{10K_0\epsilon}`$.* Then $`d_{n+1}(x_0)=\delta_{n+1}(x_0)\le K\rho`$, and $`\delta_n(x_0)\ge s_n(x_0)`$ for $`n\ge2`$. Let $`P_0:=P_n(x_0)`$, and let $`𝒩(x_0,\rho)`$ be given by

* (M1) $`n=1`$ or $`\mathrm{dist}(x_0,\partial Q_n(x_0))\ge10K\rho`$ [fails with probability $`\le48000KK_0\epsilon`$ ];
* (M2) if $`\sigma_n(x_0)\ge K_8\rho`$: $`\mathrm{dist}(x_0,\partial P_0)\ge10K\rho`$ [ $`\le240K/K_8`$ ];
* (M3) if $`\sigma_n(x_0)\ge K_8\rho`$: the event of (S5) in $`P_0`$ for $`x_*=x_0`$, $`\rho_1=10K\rho`$, $`\theta_3=\frac1{10K}`$ and the set $`E`$ of the text, with $`𝒬_{n+1}`$ in the place of $`𝒬_j`$ [ $`\le\nu`$ ].

Let $`p`$ be good with (6.3), $`x=x(p)`$. We define its *carrier* $`a\in B_n`$: $`a:=p`$ if $`p`$ has the level $`n`$, and $`a:=o(Q)`$, $`Q:=Q_{n+1}(x)`$, if it has the level $`n+1`$. In the second case $`d_{n+1}(x)\le(K+1)\rho`$, hence $`2d_{n+1}(y_Q)\le2.1(K+1)\rho<s_n(y_Q)`$, so $`Q`$ is attached and $`a\in𝒪(p)`$; $`|x(a)-x_0|,D(a)\le5K\rho`$; and $`|\widehat W(p)|\le\eta c_\sigma(K+1)\rho\le\eta\rho`$. In both cases $`a`$ is kept and satisfies (G5), $`x(a)\in Q_n(x_0)`$ by (M1), and therefore
```math
|V(p)-v_1-\widehat W(a)|\le\eta\rho,\qquad v_1:=V(Q_n(x_0))\ (:=0\text{ for }n=1).
```
If $`\sigma_n(x_0)<K_8\rho`$, then $`\ell(P_n(x(a)))\le2K_8\rho`$ and $`|\widehat W(a)|\le2K_8\eta\rho\le\rho`$; $`v:=v_1`$. If $`\sigma_n(x_0)\ge K_8\rho`$, then $`a`$ is active in $`P_0`$ by (M2), and (M3) gives a number $`v'`$ with $`|\widehat W(a)-v'|\le\eta\rho_1\le\rho`$ if $`a^\sharp\in E`$, and $`|\widehat W(a)-v'|\le\hat A\max(D(a),\rho)+\eta\rho_1`$ always. The first case occurs if $`p`$ has the level $`n+1`$ and $`\ell(Q)\ge\rho`$. If $`p`$ has the level $`n+1`$ and $`\ell(Q)<\rho`$, then $`d_{n+1}(y_Q)=\delta_{n+1}(y_Q)\le60\ell(Q)\le60\rho`$ and $`D(a)\le90\rho`$. If $`p`$ has the level $`n`$, then $`D(a)=D(p)\le\rho`$. So $`v:=v_1+v'`$ satisfies $`|V(p)-v|\le(90\hat A+1+\eta)\rho\le A_3\rho`$. $`\square`$

This proves Lemma 6.1 with the same $`\theta_1`$ and the same $`A_3`$. It uses (G4), (G5), (4.6), (4.2) and (S5) only. The case (α) of the text is $`n=j`$, the case (β) is $`n=j-1`$; I checked this also by computer.

### 4.2. Lemma 5.1: the order of the randomness

Fix $`p\in B_j`$ and $`(k,i)`$. (1) Reveal $`𝒟_j'`$. This determines $`𝒬_j`$, all $`o(Q')`$, hence $`𝒪(p)`$, at most $`C`$ points of $`B_{j-1}`$. (2) $`𝒟_{j-1}`$ is independent of $`𝒟_j'`$. A point $`o\in B_{j-1}`$ is not admissible with probability $`\le\nu_4`$ over $`𝒟_{j-1}`$, because only $`P_{j-1}(x(o))`$ and its data matter; so all $`o\in𝒪(p)`$ are admissible up to $`C\nu_4`$. If the same grid were used for $`𝒫_{j-1}`$ and $`𝒬_j`$, this step would fail, because the rule for $`o(Q)`$ could prefer points which are not admissible. (3) $`𝒟_j`$ decides whether $`p`$ is admissible, up to $`\nu_4`$. (4) Now $`\omega`$ is fixed. $`p^\sharp`$, the $`o^\sharp`$, the squares, $`E`$, $`x_*`$, $`\rho`$ are fixed objects, and $`J`$ has the law $`ℙ^{k,i}`$, since $`\omega`$ and $`J`$ are independent. (S1), (S4), (S5), (2.5) and the definition of $`𝒯_1`$ are now applied to a number of points which is bounded by an absolute constant.

### 4.3. Proposition 5.2: no union over scales is hidden

Proposition 5.2 is a statement for all $`R`$ and all $`p'`$ at the same time, while the probability that $`p`$ is not good must not contain a sum over scales or over neighbours. I checked for each case which random events of $`p`$ are used when $`R`$ runs through all values. Large squares (I.1, II(a)): (S2) is deterministic. $`\ell(P_j(x))<K_4R`$, $`s_j(x)\le K_9R`$: the one event $`\mathrm{PF}(x,s_j(x))`$ for all these $`R`$. $`\ell(P_j(x))<K_4R`$, $`s_j(x)>K_9R`$, and Case III: $`\mathrm{Fl}_J`$ at $`p`$, at the witnesses and at $`p'`$, one event for all $`R`$. $`\frac{\delta_j(x)}{K_3}<R<\frac{\delta_j(x)}2`$ (II(b)) and $`R\ge\frac{\delta_j(x)}3`$ (II(a)): (G6) and $`\mathrm{PF}(x,4\delta_j(x))`$, one event each. So at most a bounded number of events belongs to each $`p`$, and no event refers to $`p'`$ (what is needed at $`p'`$ is contained in the goodness of $`p'`$).

## 5. Answers to seven questions that were given to me

**(a)** All correct, see 2.1 and 2.2. $`p^\sharp\in𝒜_0`$ for last phases, $`p^\sharp\in𝒜_+`$ otherwise, if it is admissible; never in $`𝒜_*`$. The data do not contain the translation of the grid or $`J`$.

**(b)** $`B_j`$ does not depend on $`J`$ or $`\omega`$. Lemma 4.1 holds with $`K_2=100`$ ($`K_2\ge2`$ suffices). The covering argument and the change of variables in Lemma 4.2 are correct.

**(c)** Correct. $`V(Q)`$ is one number for given $`(J,\omega)`$; $`o(Q)`$ depends on $`\omega`$ only through $`Q`$.

**(d)** $`𝒪(p)`$ depends on $`p`$ and $`𝒟_j'`$, admissibility of its points on $`𝒟_{j-1}`$, see 4.2. All estimates hold under every $`ℙ^{k,i}`$. (G6) follows from (S5) with the constants of the text.

**(e)** The cases are complete, all constants are right, the witnesses of $`p`$ are enough, see 2.6.

**(f)** Lemma 6.1 is correct in the new form; there is one $`v`$ for both levels; the event does not depend on $`p,p'`$; $`j`$ is measurable. $`m_0`$ depends only on $`C_0,K_0,\epsilon_2`$, see 2.7 and 4.1.

**(g)** (P1), (P2), (P3) are correct with the stated sums, see 2.8. The parameters can be chosen in the order of 1.4; I checked 100 inequalities in exact arithmetic (Section 7).

## 6. Common points

**(1) Order of the choices.** $`\epsilon_2`$ and $`m_0`$ come before $`K_7,K_8,\epsilon`$; the condition $`\epsilon\epsilon_2\le\frac\theta{600K_3}`$ is one for $`\epsilon`$; $`K_9`$ comes after $`\epsilon`$, $`\kappa`$ after $`K_9`$, $`\eta`$ after $`K_8`$, $`\eta_S,\theta_3`$ after $`\eta,K_7`$; $`\nu_4`$ before $`\nu_2,\nu_3,𝜼`$. No constant depends on $`q`$, $`c_k`$, $`\pi_k`$, $`ℙ(i_k=i)`$, the number of levels or $`h_0`$.

**(2) Conditional probabilities.** Under every $`ℙ^{k,i}`$: (G1) to (G7), (N1) to (N3), $`\mathrm{PF}`$ at the exceptional scales. Only in the mean, but over $`\omega`$ or for the definition of the sets: Lemma 4.2 (Lemma S0). Events independent of $`i_k`$ are used in (2.5), (2.1) and (G7), each time after the choice $`k_0=k`$ or for the sum over $`k'\ne k`$.

**(3) Dependence.** Neither on $`J`$ nor on $`\omega`$: $`𝒫,F_j,B_j,d_j,T_j^*,s_j,D_j,\sigma_j,\delta_j`$, the witnesses, $`j`$ (or $`n`$) in Lemma 6.1, $`ℰ(\zeta)`$. On $`\omega`$ only: $`𝒫_j,𝒬_j,o(Q),𝒪(p),p^\sharp,\hat x(p)`$, admissibility, $`E`$. On $`(J,\omega)`$: kept, $`\widehat W,V,𝖴`$, good, $`v`$.

**(4) "For every $`J`$".** Proposition 5.2, (6.5), Lemma 6.2 are deterministic consequences of goodness and (A2). They hold for every $`(J,\omega)`$, and (S2), (S3), which they use, are statements for every $`J`$.

**(5) Measurability.** See R5, R8.

**(6) Dangerous examples.** *One label only.* For $`q=1`$ $`ℙ^{1,i}`$ is a point mass; $`\mathrm{Fl}`$, $`\mathrm{PF}`$ and $`𝖥`$ hold trivially with $`k_0=1`$, and everything is consistent. (By (0.1), (0.3) there is no system with $`q=1`$.) *The strands of label $`i`$ are the strands on which $`W_J`$ is bad when $`i_k=i`$.* In Sections 4 to 7 $`W_J`$ is never evaluated at a strand point; only $`\widehat W_J`$ at kept points occurs, and "kept" has a large probability under $`ℙ^{k,i}`$ for every single point. $`W_J`$ itself occurs only in the definition of admissibility, with the unconditional probability. *$`f_i`$ oscillating at many scales.* Differences of $`f_J`$ are estimated only by $`\mathrm{Fl}`$, $`\mathrm{PF}`$, (S2), (G7), which allow one exceptional label (Lemma 2.3: four). In II(b) and in (β), where $`|x(o)-x|`$ is much larger than $`R`$ or $`\rho`$, only $`\widehat W`$ is compared, not $`f_J`$. *Strands of all lengths through one point:* Lemma 3.1(c), (d), (6.4); at most two levels meet in each comparison, and longer strands enter only through $`V(Q_{j-1})`$, which cancels. *Small $`ℙ(i_k=i)`$:* see (2). *Large $`q`$:* $`q`$ occurs only as the number of the sets $`𝖳_r`$ in (S3), where a countable decomposition is allowed.

## 7. Numerical tests (numerical evidence is not proof)

The programs and their outputs are in `checks/dunford-pettis-plane-5`. They test the deterministic content of Sections 4 to 7 only. The probabilities (Lemmas 4.2, 5.1, the bound for $`𝒩(x_0,\rho)^c`$), Theorem S and the quoted texts are not tested.

**`params_q.py`** (exact rational arithmetic). The parameters are chosen in the order of 1.4 with the conditions of the table there. 100 inequalities which are used in Sections 4 to 7 are checked: every numerical constant of 4.1, 4.2, (5.1) to (5.4), Proposition 5.2, (6.2), (6.4), Lemmas 6.1, 6.2 and (P2). None is violated, also not in a sweep over $`\delta,\bar A,C_0,c_0`$.

**`lpq.py`** (Proposition 5.2, Lemma 6.1). A configuration consists of random strand points (position, $`T`$, $`D`$, direction; on the average 23 base points) with lengths over more than 100 decades, computed with integers of 1400 bits; random subsets $`B_j`$; the levels of Section 3; random grids, some of them shifted such that points have critical distances from the boundaries; attached squares; $`o(Q)`$ as the first suitable point of a random enumeration; and (4.6). The functions $`f_J`$ and $`\widehat W`$ are not chosen: for every pair of points with (G2) a linear program computes the *largest* value of $`|𝖴(p)-𝖴(p')|`$ over all real values of $`f_J,\widehat W,V(Q)`$ which satisfy (S2), (G3), (G5), (G6), (G7) and the conclusion of Lemma 2.3 where its hypotheses hold, and nothing else. So a missing case would show as an unbounded program or as a value above the bound. Lemma 6.1 is tested in the same way, with (N1), (N2) as geometric conditions and (N3) as constraints with an unknown number $`v'`$. The parameters are $`\theta=\frac1{50}`$, $`\frac1{\theta_0\varepsilon'}=10^4`$, $`K_0=100`$, $`K_7=1000`$, $`K_8=10^5`$, and $`K_3,K_4,K_6,c_D,\epsilon_2,\epsilon,K_9,\kappa,\eta`$ according to 1.4.

*Result.* 28 000 configurations with 6 grids each, 2.26 million pairs of points for Proposition 5.2 and 955 000 places $`(x_0,\rho)`$ for Lemma 6.1: no violation. None of the geometric statements of the text failed ((4.1), the level of $`o(Q)`$ in (4.5), (5.1), (5.3), (5.4), Lemma 3.1(d), "attached", "active", the inclusions in the squares, (6.4), the levels in Lemma 6.1). Largest values of the linear programs, divided by $`R`$ or $`\rho`$, with the bound of the text in brackets (for Lemma 6.1 this is $`2A_3`$):

| Case | $`\hat A=1`$ | $`\hat A=50`$ | $`\hat A=1000`$ |
|---|---|---|---|
| I.1 | 5.00 (6) | 54.0 (104) | 1004 (2004) |
| I.2(i) | 1.00 (5.2) | 1.00 (5.2) | 1.00 (5.2) |
| I.2(ii) | 4.00 (5.2) | 4.00 (5.2) | 4.00 (5.2) |
| II(a), $`j'=j`$ | 14.8 (42) | 231 (630) | 4604 (12030) |
| II(a), $`j'=j-1`$ | 7.8 (42) | 128 (630) | 2512 (12030) |
| II(b) | 1.00 (3) | 1.00 (3) | 1.00 (3) |
| III | 4.00 (5.4) | 4.02 (5.4) | 4.00 (5.4) |
| Lemma 6.1 (α) | 3.75 (186) | 94.4 (9006) | 1705 (180006) |
| Lemma 6.1 (β) | 3.80 (186) | 187 (9006) | 2274 (180006) |

Two other sets of parameters ($`\theta=\frac14,K_0=4,K_7=100,\frac1{\theta_0\varepsilon'}=100`$ and $`\theta=\frac1{200},K_0=1000,K_7=10^4,\frac1{\theta_0\varepsilon'}=10^5`$; 300 configurations each): no violation.

*Control runs, in which one hypothesis is removed.* Without (G6) exactly the pairs of Case II(b) with $`o\ne o'`$ violate the bound (31 against 3). Without (S5) in (N3) Case (β) fails (1150 and unbounded, against 186). Without (G2) the claims $`x'\in Q_j(x)`$, $`x'\in P_j(x)`$ fail. With $`R\le\min(T(p),T(p'))`$ in the place of $`R\le\epsilon_2\min(T(p),T(p'))`$ a first run with 40 configurations showed nothing; in a second run with 300 configurations Case III is unbounded for 37 pairs. So the test sees these hypotheses, and the argument of the text needs each of them.

**`second.py`** (all claims of Section 4.1): 2300 configurations, 184 000 places, 760 000 points, 0 failures. Largest value 42.0 for $`\hat A=1`$ (bound 92) and 1672 for $`\hat A=50`$ (bound 4502).

**`chain62.py`** ((6.5) and Lemma 6.2 with the complete recursion, strands with up to 6 phases at one place, (N1) and (N2) at all exceptional scales): 7873 accepted strands, 10 610 pairs, no violation. Largest values for $`\hat A=1`$: Case 1 4.00, Case 2 1.07 ($`A_0=1161`$), (6.5) 1.001 ($`4A_3=372`$); for $`\hat A=50`$: 50.0 in both cases ($`A_0=54669`$), (6.5) 50.01 ($`4A_3=18012`$).

**`scales.py`** ((6.1) and the number of exceptional scales): 60 000 random sequences $`(T_i,D_i)`$ with extreme quotients; (6.1) holds, and $`\#ℰ`$ is at most $`m(\log_2\frac{4K_0}{\epsilon_2}+2)+m-1`$.

*Errors of my own programs*, all repaired: $`V(Q_{j-1})`$ was expanded one level too deep for $`p'`$ of level $`j-1`$; the first generator never produced Case II(b) with $`o\ne o'`$; in `chain62.py` (6.5) was first evaluated in the unit $`r`$ and not $`D_i`$, which amplified the tolerance of the solver and gave false alarms. The programs found no error of the text.

## 8. Scope

Read completely: [Q]; [P], Sections 1 to 7; [G], Section 0; the first state of the list of corrections that the authors had made (it contains nothing about Sections 4 to 7). Not audited here: the proofs of Theorem S, of Proposition G and Lemma G1, Sections 0 to 3 of [Q], [R], [V], [BOX]. The verdict VALID for this part is conditional on them. I did not look for reports of the authors' readers or of other auditors. Section 8.4 of the audited version of [Q], which I read as a part of the text, mentions computer tests that were made before the audits; my programs are written independently. Files in `checks/dunford-pettis-plane-5`: the programs `params_q.py`, `lpq.py` (`lpq_main_version.py` is the form used for the first seven runs), `second.py`, `chain62.py`, `scales.py`, `collect.py`, and their outputs `results_*.txt`.
