*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is Section S and Section 1 of the audited version of `NOTE-DUNFORD-PETTIS-PLANE.md`. The findings are carried out in the published version: for F1 the missing assertion was added to [R] as Lemma 1(iv), and F2 to F6 are carried out as proposed here. Section 5 contains second derivations of (S2) and of Case A3 of (S5). Proposition G and Lemma G1 are taken as given; `AUDIT-DUNFORD-PETTIS-PLANE-1.md` and `AUDIT-DUNFORD-PETTIS-PLANE-2.md` are about them. sha256 of the original report: 1f60bf194de32445254db104a4ee8b825e9376cadb3940f1ce952e231e06dc5e.*

# Audit, part 3: Section S (Theorem S) and Section 1 of `NOTE-DUNFORD-PETTIS-PLANE.md`

31 December 2026. The auditor is an AI agent. Object: the audited versions of the following texts; their sha256 values agree with the values that were given to me.

[Q] = `NOTE-DUNFORD-PETTIS-PLANE.md`, [G] = `NOTE-LAW-FOR-RARE-LABELS.md`, [R] = `NOTE-REDUCTION-TO-ARCS.md`, [P] = `NOTE-PLANE-UNIFORM-MODULI.md`. $`C`$ denotes absolute constants, $`a:=\bar A+1`$.

## 1. Verdicts

| Item | Verdict |
|---|---|
| S.0: setting, (S.1)–(S.4), use of Proposition G | VALID (wording: F2, F3) |
| Lemma S0 | VALID |
| (S.5), Lemma S1 (Bessel) | VALID |
| (S.6), finiteness of $`𝒜_*`$ | VALID |
| Lemma S2 (partition of unity) | VALID |
| Reference points, (S.7), Lemma S3 (o), (a), (b) | VALID |
| (S1) | VALID |
| Lemma S4, (S2) | VALID, for every $`J`$ |
| (S3) | VALID (wording: F6) |
| (S4) | VALID |
| (S5) | VALID |
| **Theorem S** | **VALID** |
| (1.0), (1.1), (1.2), (1.3) | VALID |
| Lemma 1.1 | VALID |
| **Proposition 1.2** | **VALID WITH MINOR FIXES** (one citation, F1) |
| 1.4, parameters and their order | VALID |
| **Part 3 as a whole** | **VALID WITH MINOR FIXES** |

I found no gap. The fixes concern one citation and some wording. No inequality, constant, quantifier or order of choices has to be changed.

The verdicts are relative to Proposition G, Lemma G1 and the background texts, which I took as given. Section 9 says what was not checked.

## 2. Findings

**F1 (minor; Proposition 1.2, proof).** *Text:* "The arcs of a chain have the same length $`\rho`$, and two points of the chain have a distance at most $`4\rho`$ ([R], Lemma 1)." The *statement* of [R], Lemma 1, contains neither fact. Both are true and follow from its *proof*. (The remark after [R], Proposition 4, mentions the factor 4 without a proof. [P], Proposition 1.1, has the same citation.) *Corrected text:* "(see the proof of [R], Lemma 1: a chain consists of one arc of length $`\rho`$, or of the four quarters of a closed polygon of length $`4\rho`$; so two of its points have a distance at most $`2\rho`$)."

**F2 (cosmetic; S.0, "Box and strands").** "$`I`$ is an interval of length $`10\ell`$" should be "a *compact* interval", because [G], § 0.1, requires this. In 4.2 $`I_P=[t_P-5\ell,t_P+5\ell]`$, so the hypothesis is satisfied where the theorem is used. For the same reason $`𝒲\ne\emptyset`$ should be required ($`\mu(𝒲)>0`$ there); for $`𝒲=\emptyset`$ there is nothing to prove.

**F3 (cosmetic; S.0, "Points").** $`𝖲_{J\setminus k}(p)`$ is used from (S.5) on without a definition. *Add:* "$`𝖲_{J\setminus k}(p)`$ is the same condition for the function $`W_{J\setminus k}`$; it does not depend on $`i_k`$."

**F4 (cosmetic; Section S, "Purpose").** "for which *every* admissible point is good with high probability" should be "every admissible point of $`𝒜`$ outside of a finite set $`𝒜_*`$". Theorem S itself is stated correctly.

**F5 (cosmetic; 1.1).** "We omit the $`k`$ with $`c_k=0`$." *Add:* "the remaining groups keep their numbers $`\eta_k`$". The omission is needed: in 1.3 the weight $`c_k\pi_i(\sigma)`$ above $`z`$ must be positive.

**F6 (cosmetic; S.4, proof of (S3)).** Lemma S3(b) is stated for $`ℋ\ne\emptyset`$ only. *Add*, as in the proof of (S2): "(this is trivial if $`ℋ_{k,i_k}=\emptyset`$)".

## 3. Section S, line by line

**S.0.**
- *Hypotheses of Proposition G.* $`f^x`$ is $`\|x\|`$-Lipschitz in $`t`$ and in $`y`$. The strands are $`2\theta_0\le1`$-Lipschitz, so $`c_1=1`$ is allowed. The index sets are $`ℐ_k\cup\{0\}`$, all probabilities are positive, and $`x_{k,0}=0`$ is allowed there. $`\sum\eta_k^{1/2}\le1`$ is assumed. $`L=10\ell`$ only changes the constant in $`\varepsilon_*`$. As $`m_w>0`$ and $`𝒲`$ is finite, "for almost every $`w`$" in (W1) means every $`w`$.
- *(S.2).* $`J\setminus k`$ under $`ℙ^{k,i}`$ has the law of $`J`$ under $`ℙ^{k,0}`$, and $`ℙ(i_k=0)=\frac12`$ gives the factor 2. So (W2) for $`W_{J\setminus k}`$ under $`ℙ^{k,i}`$ is (W2) for the label $`0`$.
- *(S.3).* $`\sqrt{1+4\theta_0^2}+\kappa\le1.0002+0.5\le2`$.

**Lemma S0.** If $`𝖲_J(p)`$ fails at $`t'`$, the smallest interval containing $`t,t',t''`$ lies in $`I`$ and has length $`\le|t-t'|+\frac D4\le\frac54\Delta`$; so the mean of $`|g_{J,w}|`$ over it exceeds $`\frac45\eta_S`$. If $`𝖥_J(p)`$ fails, it fails for $`k_0=k`$; the resulting event for the maximal function does not depend on $`i_k`$, so its $`ℙ^{k,i}`$-probability is its $`ℙ`$-probability. The difference quotients are functionals of norm $`\le1+2\theta_0`$ which do not depend on $`(k,i)`$; Fatou's lemma gives $`𝔼 g^{𝖿}\le2\sum\eta_k`$. The $`L^2`$ and the weak $`(1,1)`$ maximal theorems give the two terms.

**Lemma S1.** $`\varphi_{k'}`$ depends on $`i_{k'}`$ only and has mean 0, so the $`\varphi_{k'}`$ are orthogonal, $`\langle\varphi,\varphi_{k'}\rangle=\|\varphi_{k'}\|^2`$, and $`\sum\|\varphi_{k'}\|^2\le\|\varphi\|^2\le\nu_3`$. The threshold is $`\nu_2-\nu_3\ge\frac12\nu_2`$. By Chebyshev's inequality the sum over all labels is $`\le4\nu_3/\nu_2^2`$, without $`q`$. For $`k'\ne k`$ the event $`k'\in K_p(J)`$ has the same probability under $`ℙ^{k,i}`$ and $`ℙ`$. Only the *unconditional* bound $`ℙ(𝖲_J(p)^c)\le\nu_3`$ is used.

**(S.6).** $`D\in\{0\}\cup[h_*,\ell]`$ forces $`D(z_n)=0`$ for large $`n`$, so $`w'\in𝒲^0`$. Failure of $`𝖲_J(w,t,0)`$ is an open condition in $`t`$ for each of the finitely many $`J`$. Two different affine functions meet at most once. The case $`w'=w`$ is contained in "$`Y_{w'}=Y_w`$".

**Lemma S2.**
- $`d(x)\le\frac{21}{19}d(x_a)`$, $`\|x-x_a\|\le\frac2{19}d(x_a)\le\frac18d(x_a)`$.
- $`\psi_a(x)>0`$ implies $`\frac45d(x)\le d(x_a)\le\frac43d(x)`$ and $`B(x_a,\frac1{20}d(x_a))\subset B(x,0.4\,d(x))`$.
- *Area.* With $`m=\min(\frac r{\theta_0},\frac{|I|}2)`$ one side of the centre contributes $`2rm-\theta_0m^2\ge rm=\frac r2\min(\frac{2r}{\theta_0},|I|)`$. The quotient of the areas is $`\le4\cdot25^2=2500`$, independent of $`\theta_0`$ and $`|I|`$.
- $`\frac74\cdot\frac43=\frac73\le3`$. *Last claim:* trivial for $`\|x-x'\|\ge\frac14d(x)`$; otherwise $`d(x_a)\ge\frac35d(x)`$, at most 5000 indices occur, and $`\sum_b\psi_b\ge1`$.

**Reference points.** A point $`p\in𝒩_{k,i}`$ with $`D(p)=0`$ and $`d(\hat x(p))=0`$ lies in $`𝒩_{k,i}\cap𝒜_0`$, hence in $`𝒜_*`$. So $`D(p)>0`$ in the third rule, and the first $`z\inℋ'`$ with maximum $`<D(p)`$ exists by density. A reference point may itself lie in $`𝒜_*`$, because of another label. This does no harm: only its $`𝖲`$-events are used, and (S.5) holds on all of $`𝒜`$.

**Lemma S3.**
- (o) $`𝖣_J=U_J-U_{J\setminus k}-f_{k,i}`$ is laterally $`(2\bar A+1)`$-Lipschitz. The total is $`\le(4\bar A+4)\|\hat x(z)-x'\|+2D(z)`$.
- (a) follows, because $`c_J(p)`$ is a convex combination.
- (b) If $`d\le4m`$, then $`r(p),r(p')\le5m`$. If $`d>4m`$, both distances are positive, (S.8) is legitimate because both sums of the $`\varphi_a`$ are 1, and the points $`z_a`$ satisfy even $`\le4d`$.
- *A trap that the text avoids.* Only the points of $`\mathrm{Ref}(p)\cup\mathrm{Ref}(p')`$ are known to be good. Integrating the gradient of the interpolation along the segment from $`\hat x(p)`$ to $`\hat x(p')`$ would need good reference points for all places in between. (S.8) does not.

**(S1).** The probability that $`p`$ is discarded is $`\le\frac{4\nu_3}{\nu_2^2}+\nu_2+\nu_3`$ for $`p\inℋ_{k,i}`$ and $`\le\frac{4\nu_3}{\nu_2^2}+3\nu_3+C(\nu_2+2\nu_3)`$ for $`p\in𝒩_{k,i}`$. The union is over at most $`C`$ fixed reference points. They belong to $`ℋ_{k,i}\subset𝒜`$, so (S.5) applies to them. The bound holds for every $`p\in𝒜\setminus𝒜_*`$ and every $`(k,i)`$, including $`i=0`$.

**Lemma S4 and (S2)** are deterministic for fixed $`J`$. All combinations:

| $`K_p(J)`$ | $`K_{p'}(J)`$ | Why it works |
|---|---|---|
| $`\emptyset`$ | $`\emptyset`$ | both near |
| $`\{k\}`$ | $`\emptyset`$ | $`p'\inℋ_{k,i_k}`$, so $`d_{k,i_k}(\hat x(p))\le(1+\theta_0)R`$: near |
| $`\{k\}`$ | $`\{k'\}`$, $`k'\ne k`$ | $`p'\inℋ_{k,i_k}`$ and $`p\inℋ_{k',i_{k'}}`$: both near |
| $`\{k\}`$ | $`\{k\}`$ | both near, or $`d>2R`$ and Lemma S3(b) |
| $`\{k\}`$, $`ℋ_{k,i_k}=\emptyset`$ | then $`k\in K_{p'}(J)`$, so $`\{k\}`$ | $`c_J=0`$ for both; only $`U_{J\setminus k}+f_{k,i_k}`$ is used |

For $`R=0`$ the second and third rows would put $`p`$ into $`𝒜_*`$, which is excluded; in the fourth row $`c_J`$ depends on the position only.

**(S3).** On $`𝖳_0`$: $`𝖲_J(p)`$ with $`D=0`$. On $`𝖳_k`$: $`𝖲_{J\setminus k}(p)`$ and Lemma S3(b) with $`\|\hat x(p)-\hat x(p')\|\le3\theta_0|t-t'|`$; for $`ℋ_{k,i_k}=\emptyset`$ $`c_J=0`$. The sets are Borel because $`𝒩_{k,i}`$ and the set of kept points are.

**(S4).** (S.9) with $`b=5\ell`$, $`\eta'=\frac\eta{50}`$ gives $`|W_{J'}(t_0,\cdot)|\le\frac\eta{10}\ell`$ on $`[y_0-5\ell,y_0+5\ell]`$. Then $`|W_{J'}(\hat x(z))|\le\frac\eta{10}\ell+10\eta_S\ell\le\frac\eta5\ell`$, and in case (ii) $`(1+2)\frac\eta5=\frac35\eta`$.

**(S5).**
- *Net.* Cells of diameter $`\le\frac14\theta_3\rho`$ times $`1+C\log\frac2{\theta_3}`$ classes of $`D`$: at most $`C\theta_3^{-3}`$ points. $`D(e)\le2\max(D(p),\theta_3\rho)`$ holds also for $`D(p)=0`$ (first class).
- *(n1)–(n4).* (n1): Lemma S1 for each point of $`E\cup E'`$. (n2), (n3): (S.9) with $`b=100\rho`$ and $`b=100d_*`$, at the single place $`x_*`$; $`d_*`$ depends on $`(k,i)`$ and $`x_*`$ only. (n4): Lemma G1 on the square with side $`200\rho`$ and Chebyshev's inequality, for the labels $`\ne k`$.
- *(S.10).* $`26\eta_S/\theta_0\le c_1\eta`$ and $`26b+2\theta_0\cdot26b/\theta_0=78b\le100b`$.
- *A1:* error $`\le2c_1\eta\rho`$. *A2:* $`d(\hat x(p))\le8\rho`$, reference points within $`26\rho`$, error $`\le6c_1\eta\rho`$.
- *A3:* (n1) for the point $`e`$ of the net gives $`e\inℋ_{k',i_{k'}}`$, so $`d_{k',i_{k'}}(\hat x(p))\le2\rho_p`$ and the reference points lie within $`6\rho_p`$. *No probability under a condition on two labels is used*: the events for the reference points are part of "kept".
- *B:* $`\rho<\frac16d_*`$, so $`d(\hat x(p)),d(\hat x(p_1))\in[\frac23d_*,\frac43d_*]`$ and $`\|\hat x(z_a)-x_*\|\le5d_*\le26d_*`$. The factor $`C\rho/d_*`$ of Lemma S2 compensates $`4c_1\eta d_*`$.
- *Order of the constants.* $`c_1`$ is chosen after the constant of Lemma S2, and $`c\le c_1/26`$ after $`c_1`$. Both are absolute; they do not depend on $`\eta,\theta_0,\theta_3,\#E`$.
- *All kept points of the ball.* The probability involves the finite set $`E\cup E'`$ only; the passage to all kept $`p`$ is deterministic.

## 4. Section 1, line by line

**(1.0).** Local reflexivity for $`ℱ(ℝ^2)`$ gives a linear map $`S`$ on the span of the $`y_i`$ with $`\|S\|\le1+\varepsilon`$ which preserves the pairings with the $`f_i`$. After division by $`(1+\varepsilon)^2`$ there is room for a norm approximation by finitely supported measures of mass 0. Finitely many conditions occur, and $`\delta\to\frac\delta2`$, $`\varepsilon_0\to2\varepsilon_0`$ is enough. (0.2) concerns the $`f_i`$ only and is untouched.

**(1.1), (1.2).** The cycles have weighted length $`\le1+2\varepsilon_0\le\frac32`$. By [R], Lemma 1(ii), the pieces of each cycle are covered exactly once; so for almost every $`z`$ on $`\sigma\in\Sigma_i`$ the arcs of $`J`$ through $`z`$ have total weight $`c_k\pi_i(\sigma)`$, for *every* $`J`$ with $`i_k=i`$. The $`\mu`$-part is $`\le2\varepsilon_0+2\varepsilon'\cdot\frac32`$, the total $`\le\frac32+3\varepsilon'\le\frac{15}8`$, the gaps $`\le3\varepsilon'`$. The sets $`ℐ_k`$ are disjoint (0.2), so an element $`i`$ determines $`k`$.

**$`r^*(z)`$.** $`F_z`$ is nonincreasing, left-continuous, has finitely many values, and $`F_z(0)=1`$. So the maximum exists, $`F_z(r^*)\ge\varkappa`$ and $`ℙ^{k,i}(|A|>r^*)<\varkappa`$ in the mean over $`\omega_{J,z}`$. $`𝒜`$, $`\Lambda`$, $`𝒵`$, $`\lambda`$, $`\varpi_z`$ are formed from *all* $`J`$ with their probabilities; they do not depend on the random $`J`$.

**Lemma 1.1.** The total $`\Lambda`$-weight of the points of $`𝒵`$ above $`z`$ is $`ℙ(i_k=i)\,c_k\pi_i(\sigma)F_z(r^*)\ge\varkappa\,ℙ(i_k=i)\,c_k\pi_i(\sigma)`$. The factor $`ℙ(i_k=i)\,c_k`$ stands on both sides and cancels. As $`\varpi_z`$ does not depend on $`J`$, $`g_J`$ may be replaced by $`𝔼^{k,i}g_J`$.

**Proposition 1.2.**
- *Lipschitz property on one chain.* $`|\zeta|\ge r^*(z)\ge\rho`$, and two points of a chain have a distance $`\le2\rho`$; so (P1) applies (see F1).
- *Derivative relative to a set.* On one arc $`|A(s)-A(s')|\le|A|`$, so (P1) gives a Lipschitz function on $`\{s:(A,s)\in𝖦_J\}`$. $`A`$ and $`A_\zeta`$ are translates of each other in the parameter near $`z`$; both sets have density 1 there for almost every $`z`$ (finitely many arcs), so the two derivatives are limits along common points and agree.
- *Numbers.* $`2\varepsilon_0A_0\le\frac\delta{64}`$; $`6\varepsilon'A_0\le\frac{6\delta}{400}`$; points of $`G_{𝒞}`$: $`\frac{2\beta_0}\varkappa\le\frac\delta{128A_0}`$; other points: $`2A_0(\varkappa+\frac{2\beta_0}\varkappa)\le\frac\delta{32}`$. Sum $`\le0.0697\,\delta<\frac\delta4`$.

**1.4.** The order $`K_A,\tau,C_0,\beta_1,K_0,\theta,K_3,K_4,K_6,\epsilon_2,m_0,K_7,K_8,\epsilon,c_\sigma,K_9`$, then $`\eta,\kappa,\theta_3,\eta_S`$, then $`\nu_4,\nu_2,\nu_3`$, then $`(\eta_k)`$ is free of circles. In particular $`m_0=m_0(C_0,K_0,\epsilon_2)`$ precedes (6.2), and $`\hat A`$ depends on $`\bar A`$ only, so $`\theta_0`$ may be chosen after $`\hat A`$. $`\varepsilon_0`$ and $`(\eta_k)`$ are fixed before the system, as Lemma 0.1 requires.

## 5. Second derivations

**5.1. (S2) without the distinction "near / not near".** Let $`J`$ be fixed. For a kept $`p`$ put $`F(p)=f_J(\hat x(p))+\widehat W_J(p)`$. If $`K_p(J)=\{k\}`$, let $`V_k:=f_J+W_{J\setminus k}=U_{J\setminus k}+f_{k,i_k}`$ and $`𝖣:=W_J-W_{J\setminus k}`$. Then $`U_J=V_k+𝖣`$ and $`F(p)=V_k(\hat x(p))+c_J(p)`$. If $`K_p(J)=\emptyset`$, then $`F(p)=U_J(\hat x(p))`$.

(i) Let $`D(p)\le R`$, $`|\hat x(p)-x'|\le R`$. Go along the strand of $`p`$ to the time of $`x'`$, then laterally. By (S.3), $`𝖲_J(p)`$ or $`𝖲_{J\setminus k}(p)`$, and (W0): $`U_J`$ (if $`K_p=\emptyset`$) or $`V_k`$ (if $`K_p=\{k\}`$) changes by at most $`3R+2aR`$ between $`\hat x(p)`$ and $`x'`$.

(ii) If $`K_p=\{k\}`$ and $`ℋ_{k,i_k}\ne\emptyset`$, then $`|c_J(p)-𝖣(x')|\le Ca\,(d_{k,i_k}(\hat x(p))+D(p)+\|\hat x(p)-x'\|)`$. For each reference point $`z`$ go along the strand of $`z`$ to the time of $`x'`$ (both $`W_J`$ and $`W_{J\setminus k}`$ are flat there), then laterally, where $`𝖣`$ is $`(2\bar A+1)`$-Lipschitz.

*Case 1: $`K_p=K_{p'}=\emptyset`$.* Use (i).

*Case 2: $`K_p=\{k\}`$, $`k\notin K_{p'}`$.* Then $`p'\inℋ_{k,i_k}`$, so $`d_{k,i_k}(\hat x(p))\le(1+\theta_0)R`$. (For $`R=0`$ this case cannot occur, because then $`p\in𝒜_*`$.) By (i) and (ii) with $`x'=\hat x(p')`$: $`F(p)=V_k(\hat x(p'))+𝖣(\hat x(p'))+O(aR)=U_J(\hat x(p'))+O(aR)`$. If $`K_{p'}=\emptyset`$, then $`F(p')=U_J(\hat x(p'))`$. If $`K_{p'}=\{k'\}`$, then $`p\inℋ_{k',i_{k'}}`$, and (ii) for $`p'`$ at its own place gives $`F(p')=U_J(\hat x(p'))+O(aR)`$.

*Case 3: $`K_p=K_{p'}=\{k\}`$.* Both values contain the *same* function $`V_k`$. By (i) $`V_k(\hat x(p))-V_k(\hat x(p'))=O(aR)`$, and by Lemma S3(b) $`c_J(p)-c_J(p')=O(aR)`$ (both are 0 if $`ℋ_{k,i_k}=\emptyset`$).

Up to the exchange of $`p`$ and $`p'`$ these are all cases. $`\square`$

This shows what is essential. A kept $`p'`$ with $`K_{p'}=\emptyset`$ need *not* satisfy $`𝖲_{J\setminus k}(p')`$; so $`p'`$ itself cannot serve as a reference point for $`c_J`$. It only bounds the distance $`d_{k,i_k}`$, and the good behaviour comes from the reference points. That is why their events have to be part of the definition of "kept".

**5.2. (S5), Case A3, by Lemma S4.** Let $`K_p(J)=\{k'\}`$, $`k'\ne k`$, let $`z`$ be a reference point of $`p`$, and $`x''=(t(p),Y_{w(z)}(t(p)))`$. As in A3 $`d_{k',i_{k'}}(\hat x(p))\le2\rho_p`$ and $`|x''-\hat x(p)|\le18\rho_p`$. Write

```math
\widehat W_J(p)-v=\bigl[f_J(\hat x(p))+\widehat W_J(p)-U_J(x'')\bigr]+\bigl[f_J(x'')-f_J(\hat x(p))\bigr]+\bigl[W_J(x'')-W_J(\hat x(z))\bigr]+\bigl[W_J(\hat x(z))-v\bigr].
```

- First bracket: $`\le Ca\rho_p`$ by Lemma S4 for the label $`k'`$, with $`R=18\rho_p`$.
- Second: $`\le18\rho_p+\eta_O\rho`$; the label $`k`$ is 1-Lipschitz, the others are controlled by (n4).
- Third: $`\le\eta_S\cdot6\rho_p/\theta_0\le\rho_p`$ by $`𝖲_J(z)`$.
- Fourth: $`\le2c_1\eta\rho`$ by (S.10).

So $`|\widehat W_J(p)-v|\le\hat A\rho_p+\eta\rho`$. $`\square`$

## 6. Attempts to break the statements

- *Arbitrary bad functions.* The linear programmes in Section 7 maximise the left side of (S2) over *all* functions that satisfy only what the proof uses, for arbitrary exceptional sets.
- *One label only ($`q=1`$).* $`𝖥_J`$ always occurs. $`𝒩_{1,i}`$ is the set where $`𝖲_J`$ fails for $`J=(i)`$. $`𝖲_{J\setminus1}`$ holds at every admissible point, because $`ℙ(i_1=0)=\frac12>\nu_3`$. So every point of $`𝒜\setminus𝒜_*`$ is kept for every $`J`$.
- *The strands of label $`i`$ are exactly the bad ones.* They lie in $`𝒩_{k,i}`$ and use $`W_{J\setminus k}`$, which is good for them by (S.2). The size of $`ℙ(i_k=i)`$ enters nowhere.
- *A bad part without lateral variation: for $`i_k=i`$ $`W_J`$ contains a function $`g(t)`$ that violates $`𝖲_J`$ everywhere.* Then $`ℋ_{k,i}=\emptyset`$ and $`\widehat W_J=W_{J\setminus k}`$ removes it. All points are exceptional together, so (S2) compares like with like.
- *Many exceptional labels at one point.* Bessel's inequality bounds their expected number by $`4\nu_3/\nu_2^2`$.
- *$`f_i`$ oscillating at many scales.* One label is free in $`𝖥_J`$; in (S5) the conditioned label is excluded in (n4) and is used only through its Lipschitz constant.
- *$`q`$ much larger than all constants.* Sums over labels occur only in Lemma S0 and (n4) ($`\sum\eta_k`$, $`\sum\eta_k^{1/2}`$) and in Lemma S1 (Bessel).
- *Strands of all lengths through one point.* Section S sees only finitely many strands over $`I`$. Crossings with good strands lead to $`𝒜_*`$ (finite) for $`D=0`$, and to the third rule for $`\mathrm{Ref}(p)`$ for $`D>0`$.

None of these gives a counterexample.

## 7. Numerical tests (evidence, not proof)

The scripts and the logs (`NUMERICS.txt`) are in `checks/dunford-pettis-plane-3`. "Ratio" is the left side of (S2) divided by $`(\bar A+1)R`$.

| Test | Result |
|---|---|
| (S2) by linear programming: maximum over *all* $`f_j,W_J,W_{J\setminus1},W_{J\setminus2}`$ allowed by (W0) and the events in "kept"; arbitrary $`𝒩`$-sets; $`\bar A=1,5,9`$; 59439 configurations | ratio at most 0.95 without exceptional labels; 4.1 with one; 6.2 with two different labels; 26.6 with the same label; 1.35 for $`ℋ=\emptyset`$ |
| the same for $`d=0,D>0`$, for $`R/d`$ down to $`3\cdot10^{-6}`$, and for the slope in (S3); 32000 configurations | at most 4.3 for $`d=0`$; at most 27.6 for the same label; slope at most $`52.3\,\theta_0(\bar A+1)`$ |
| the same label, with the configuration, the partition of unity and $`p`$ fixed and $`p'\to p`$, $`R/d=10^{-1},\dots,10^{-7}`$; 2400 configurations | at most 28.5; the maxima converge (from $`10^{-4}`$ on they change by at most 0.01). One single configuration still grew at $`10^{-7}`$ (from 5.0 to 6.8): there $`p`$ lies at the distance $`3\cdot10^{-7}d`$ from the edge of a set $`\{\varphi_a>0\}`$; for still smaller $`R`$ the ratio is constant |
| one label replaced by a sum of $`10^4`$ labels; 6000 configurations | at most 3.7 for $`d=0`$; 22.7 for the same label; slope at most $`40.4\,\theta_0(\bar A+1)`$ |
| (n1)–(n4) imply $`𝒩`$, with $`c_1=0.05`$; 5800 configurations | A1, A2, B: at most $`0.05,\ 0.103,\ 0.131`$ times $`\eta\rho`$; A3: excess over $`\eta\rho`$ at most $`0.35(\bar A+1)\rho_p`$ |
| toy law, $`q=5`$, all 1024 $`J`$, exact probabilities, $`ℙ(i_k=i)`$ down to $`5\cdot10^{-8}`$; 21 runs, 8 of them with crossings ($`\#𝒜_*`$ from 16 to 46) | (S1) and Lemma S1 hold; (S2) at most 0.76; (S3) at most $`3.4\,\theta_0(\bar A+1)`$ |
| Lemma S1 for adversarial events: local search in 480 random product spaces, and "at least $`m`$ rare labels occur" with $`q`$ up to $`10^4`$ | the left side is at most 0.42 times the bound |
| Section 1 in small random systems, all $`J`$; 6 runs | (1.1), (1.2), $`r^*`$, Lemma 1.1 hold up to rounding; chain distances at most $`2\rho`$ |

*Negative controls.* Without the events for the reference points, without $`c_J`$, or without $`𝖲_{J\setminus k}(p)`$, the linear programme is unbounded for some configurations. With $`10^4`$ labels and without $`𝖥_J`$ the ratio is about 5000 (for $`\bar A=1`$). So the tests can fail, and each ingredient of "kept" is needed for the deduction of (S2).

*Limits.* The maximal family in Lemma S2 was maximal only in a random finite sample. In the test with $`p'\to p`$ the solver failed for 4 of 151200 linear programmes. The toy law is not the law of [G], and its failure probabilities (about $`10^{-5}`$) are so far below the bounds that it is no serious test of (S1). Three errors of my own (wrong maxima in the first notes, a wrong enumeration in a script, a solver tolerance that made values for $`R/d\approx10^{-7}`$ too small) are corrected, and the runs were repeated.

## 8. Answers to the questions that were given to me

- **(a)** *These depend on $`J`$:* $`f_J,U_J,W_J,𝖣_J`$, the events $`𝖲_J,𝖥_J`$, $`K_p(J)`$, $`c_J(p)`$, the set of kept points, $`\widehat W_J`$ and the sets $`𝖳_r`$. *These do not:* admissibility, $`𝒩_{k,i},ℋ_{k,i},d_{k,i},ℋ',\varphi_a,z_a`$, $`\mathrm{Ref}(p)`$ for given $`(k,i)`$, $`𝒜_*`$, $`E'`$. In the definition of admissible points the condition on $`𝖲_J`$ is unconditional, and the condition on $`𝖥_J`$ is required for every $`(k,i)`$.
- **(b)–(d), (f)** See Section 3. **(g)** See Section 4.
- **(e)** $`q+1`$ sets are enough in Section 7: there $`(J,\omega)`$ is fixed, and $`𝖦`$ is split into countably many measurable sets on which the level, the squares, the piece and $`𝖳_r`$ are constant. Almost every point is a density point of its part, and the derivative relative to $`𝖦`$ exists by (P1). So it equals the derivative relative to the part, and the number of parts plays no role.
- **(1) Order.** No constant depends on $`q,c_k,\pi_k`$ or $`ℙ(i_k=i)`$.
- **(2) Conditions.** (S1) and (S4) hold for every point, (S5) for every place $`x_*`$, each of them for every $`(k,i)`$. (W1) is used only without a condition, (W2) at boundedly many places depending on $`(k,i)`$ only. Unions are over at most $`C`$ reference points or $`\#E+C\theta_3^{-3}`$ points.
- **(3), (4)** See (a). (S2) and (S3) are proved for every $`J`$ without exceptional events.
- **(5) Measurability.** The remarks in S.3 and S.5 suffice: the $`𝖲`$-conditions are closed in $`(t,D)`$, $`𝖥_J`$ is a finite union of closed conditions, and $`\{\varphi_a>0\}`$ is open.
- **(6)** See Section 6.

**Uses of Theorem S and Proposition 1.2 in Sections 4–7.** I checked the hypotheses at these places.
- 4.2: $`I_P`$ is compact, $`|Y_w-y_P|\le5\ell`$, last-phase strands are affine on $`I_P`$, $`𝒜_*`$ lies over $`X_\times`$.
- (G4) uses (S1), (G5) uses (S4), (G6) uses (S5) with $`\rho=4\delta_j(x)\le\ell(P)`$, $`\theta_3=1`$.
- Proposition 5.2, Cases I.1 and II(a), uses (S2) with $`2R`$ and $`12R`$.
- Lemma 6.1, Case (α), uses (S2) with $`3\rho`$. Case (β) uses (S5) with $`\rho_1=10K_7\rho\le\ell(P_0)`$, $`\theta_3=\frac1{10K_7}`$ and a set $`E`$ that is independent of $`J`$ for fixed $`\omega`$.
- Section 7: (P2) uses (S3) for points with $`D=0`$; the conclusion fixes $`\omega`$ and then applies Proposition 1.2.

## 9. What was not checked

- Proposition G was taken as given. I read [G], § 0 to § 3 and the short proof of Lemma G1, which I found correct, but auditing [G] was not my part.
- [V] and [BOX] were not read. Sections S and 1 do not quote them directly.
- [R] was read completely and [P] in Sections 0 to 2, but I audited only the statements that Sections S and 1 quote, and the proof of [R], Lemma 1.
- Sections 2 to 7 of [Q] were read, but checked only where they use Theorem S, Proposition 1.2 and the parameters.
- Explicit values of $`C_*`$, $`c`$, $`c_1`$ were not computed.
- I did not look at other folders of the authors or at reports of other readers.
