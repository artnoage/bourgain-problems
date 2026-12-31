*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.md` (one file at that time), Sections 6 and 7; the other parts are the subject of the reports `AUDIT-NLS-INTERVAL-DIRICHLET-1.md`, `AUDIT-NLS-INTERVAL-DIRICHLET-2.md`, `AUDIT-NLS-INTERVAL-DIRICHLET-3.md`, `AUDIT-NLS-INTERVAL-DIRICHLET-5.md`, `AUDIT-NLS-INTERVAL-DIRICHLET-6.md`, `AUDIT-NLS-INTERVAL-DIRICHLET-7.md`. The findings F1 and F2 are carried out in the published version, and the sentence proposed in remark R1 is added in the proof of Lemma 6.5. Remark R2 needs no change. [K] is the note on the circle, `NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md`. The programs are in `checks/nls-interval-dirichlet-audit-4`. sha256 of the original report: 6544b630e4794ba1db5eadb3feb11bb7fa29adff1bb8ed9e4e9bb572bf4cfead.*

# Audit of Sections 6 and 7 of the text on the NLS on an interval with Dirichlet boundary conditions

*Object.* The audited version of `NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.md` (one file at that time), 268740 bytes, sha256 6fcefa69a89b778c9c12810d0392d98e17a08640eff043142c1907d95088b5f3 (hash checked). Line numbers refer to this file.

*Part.* Section 6 (one step of the iteration, with Lemma 6.5 on the resonant quadruples) and Section 7 (the probability of small divisors).

*How I worked.* Two complete passes by hand; in the second one I tried to break every statement. All exponents were recomputed in exact rational arithmetic. Lemma 6.5 has a second derivation (Section 4 of this report). The numerical tests (Section 7 of this report) are evidence, not proof. I did not look for reports of other auditors.

## 1. Verdicts

| Item | Verdict |
|---|---|
| 6.1: neutral, weak and strong terms, statement $`(𝒮_n)`$, start $`(𝒮_0)`$ | VALID WITH MINOR FIXES (F1) |
| (6.6) | VALID |
| Lemma 6.2 | VALID WITH MINOR FIXES (F2, one sentence of the proof) |
| Lemma 6.3 (a), (b), with (6.8), (6.9) | VALID |
| (6.10), Lemma 6.4 (a), (b), (c) | VALID |
| **Lemma 6.5**, with (6.11) | **VALID** |
| (6.12), (6.13) | VALID |
| 6.5: $`E_n`$, (6.14), (6.15); (6.3) and (6.5) for $`n+1`$ | VALID |
| 6.6: (6.16); (6.1) and (6.2) for $`n+1`$; remark on $`\theta_*`$ | VALID |
| **Proposition 6.1** | **VALID** |
| (7.1), (7.2), **Lemma 7.1** | **VALID** |
| **Lemma 7.2** | **VALID** |
| **The part as a whole** | **VALID WITH MINOR FIXES** |

The part contains no theorem and no corollary. All rows after the first one are judged with $`(𝒮_n)`$ in the completed form F1.

I found no gap and no wrong estimate. F1 and F2 correct the wording only; no exponent, constant or conclusion changes. The verdict takes the statements of the other parts as given. Section 8 of this report says which of them I read closely.

**Where the margins are thin.** The number 2.1 in the definition of $`n_2`$ must lie in a window. Lemma 6.5 needs $`m_n\ge2.0\,m_0`$, so that $`a_a<A^2`$, and $`m_n\ge1.98\,m_0`$ for the comparison with $`\chi_{n+1}`$. On the other side, the resonant quadruples of $`𝖯_0`$ may stay in $`W_n`$ only up to about $`m_n=2.14\,m_0`$ (Lemma 5.6(b); at $`2.103\,m_0`$ its margin is $`0.0086\,m_n`$). So the window is $`(2.0,\,2.14)`$, and 2.1 is inside.

## 2. Findings

### F1. Statement $`(𝒮_n)`$, line 950. Formal.

*What is wrong.* For the larger boxes $`B_{n'}`$, $`n'<n`$, the statement lists only that they are good, that $`F_{n'}`$ is given by (6.12), and that (6.13), (6.14), (6.15) hold; (6.3) adds the estimate of $`E_{n'}`$. The proofs use more:

* Lemma 6.2 uses (6.5) for $`V^{(l)}_{(n')}`$ with $`n'<l\le n`$;
* Lemma 6.3 uses the estimate of $`T_{n'}`$ in (6.4) for $`n'<n`$;
* the word "good" for $`B_{n'}`$ presupposes $`R_{n'}`$ and $`r_{n'}`$, which belong to $`(𝒮_{n'})`$.

*Corrected text.* Replace "The boxes $`B_0,\dots,B_{n-1}`$ are good (see the definition below)" by

> The statements $`(𝒮_{n'})`$ hold for the boxes $`B_{n'}`$ $`(n'<n)`$, and these boxes are good (see the definition below).

*Effect.* None. The construction produces the statements one after the other along the chain of boxes, so the completed statement is what is in fact available.

### F2. Proof of Lemma 6.2, line 998. Formal.

*What is wrong.* "In the monomials of $`V^{(l)}\circ\Phi_0\circ\dots\circ\Phi_{n^\circ}`$ the exponents of the letters of the modes $`\pm i`$, $`i>Y_{n^\circ}`$, are therefore the same as in the monomials of $`V^{(l)}`$ from which they arise." This is not literally true. The phase factors depend on the $`s_j`$ of the high modes, and their expansion can add powers of the $`s_j`$, i.e. true pairs.

*Corrected text.*

> In the monomials of $`V^{(l)}\circ\Phi_0\circ\dots\circ\Phi_{n^\circ}`$ the components $`𝗄_{\pm i}`$, $`i>Y_{n^\circ}`$, of the index are therefore the same as in the monomials of $`V^{(l)}`$ from which they arise, and mirrored pairs of these modes remain mirrored pairs, because $`u_i`$ and $`u_{-i}`$ get the same phase factor. Only powers of the $`s_j`$ can be added.

*Effect.* None. The next sentence of the text needs only this: a monomial with $`\kappa_i\ne0`$ for some $`i>Y_{n^\circ}`$ never contributes to the neutral part. The quasi-norm of Section 4.6 and Lemma 4.7(a) allow the additional powers of $`s_j`$.

### Remarks (no correction needed)

* **R1. For small $`a`$ the bound of Lemma 6.5 would be false.** Take $`\kappa=(2,9;6,7)`$, i.e. $`4+81=36+49`$, and let only the mode 1 be large. Then $`\kappa\cdot\Omega=-(0.129116\,b^2+\frac34f_2)I_1^2+O(I_1^3)`$, where $`f(y)=by+f_2y^2+\dots`$. For $`f_2\approx-0.1722\,b^2`$ this vanishes to leading order. The term with $`f_2`$ comes from $`-\frac34f_2I_1^2I_2`$, which belongs to class (2) of the proof. The text excludes such quadruples: for $`n\ge n_2`$ a quadruple without active modes has $`a\ge2^{1.08m_0/M}`$ by (6.11), and (6.11) is used exactly in class (2). One could add a sentence saying that (6.11) is indispensable there.
* **R2.** The bound $`\kappa\cdot z\ge\frac12a^{-4}`$ is not sharp for large $`a`$. With $`c=a+s`$, $`d=a+t`$ one has $`(a+s+t)^2-b^2=2st>0`$, so $`2st\ge a+s+t+b>2b`$, and this gives $`\kappa\cdot z\ge\frac14a^{-3}`$. The text does not need this.

## 3. Line by line

### 3.1 Section 6.1

*The classification.* By (2.5) $`\sum_j\kappa_j=0`$, so $`|\kappa|`$ is even. If $`|\kappa|=2`$, then $`D=\pm(a^2-b^2)\ne0`$. If $`|\kappa|=4`$ and $`D=0`$, then $`\kappa=\pm(e_a+e_b-e_c-e_d)`$ is a quadruple (3.17), where $`c=d`$ is possible, for instance $`(1,7;5,5)`$. So the three classes are disjoint and exhaustive. The sets $`𝒜_n,\Lambda_n`$ grow and "$`n<n_2`$" can only become false, so strong at $`n`$ implies strong at $`n+1`$.

*Is every term removed, kept as weak, or a function of the actions at odd points?* Every term has a place:

| Term after step $`n`$ | What happens to it |
|---|---|
| strong, $`\lvert\kappa\rvert\le K_{n+1}`$, divisor $`\ge\chi_{n+1}`$ | removed by $`F_n`$ |
| strong, $`\lvert\kappa\rvert>K_{n+1}`$ | stays in $`R`$, gains $`e^{-32s\delta_nK_{n+1}}`$ on the smaller domain |
| strong, $`\lvert\kappa\rvert\le K_{n+1}`$, divisor $`<\chi_{n+1}`$ | stays in $`R`$; it contains an active mode by Lemmas 6.4(c) and 6.5; Lemma 7.1 controls the probability |
| weak | stays in $`W`$ until a mode becomes active, or until $`n_2`$ if $`\lvert\kappa\rvert=4`$ |
| neutral | is a function of $`(I,m)`$ at odd points and goes into $`h_{n+1}`$ |
| some mode outside $`\Lambda_n`$ | belongs to $`V^{(l)}`$, $`l>n`$ |

*Neutral terms with $`𝗄\ne0`$.* If $`\kappa(𝗄)=0`$, the letters of the modes $`\pm j`$ form true pairs, with the value $`\frac12I_j`$ at odd points, and mirrored pairs $`u_j\bar u_{-j}`$, with the value $`-\frac12I_j`$. So the value is a function of the actions. Replacing $`T_n+[E_n]_{\rm neutral}`$ by this function is allowed: both are $`𝖲`$-invariant and agree at odd points, so by (2.4) they have the same flow there. The identity $`\{h_n,G\}=-\mathrm i(\kappa\cdot\partial_Ih_n)G`$ is needed in the whole phase space, not only at odd points. It holds, because $`h_n`$ is a function of $`I_j=|u_j|^2+|u_{-j}|^2`$.

*$`(𝒮_0)`$.* $`𝒜_0=\emptyset`$. By Lemma 5.6(a) $`[\![𝖯_0]\!]\le2^{-1.95sm_0}`$, and what is needed is $`1.67m_0`$ for $`R_0`$ and $`1.72m_0`$ for $`W_0`$. (6.5) is Lemma 5.6(c).

*Is $`(𝒮_n)`$ complete?* With F1, yes. The proof uses only the following.

| Place | What is used |
|---|---|
| Lemma 6.2 | (6.13), (6.14), (6.5) for $`n'<l`$; Lemmas 4.7(a), 5.2, 5.6(d) |
| Lemma 6.3 | (6.1), hence (5.8); (6.3); (6.4) for $`T_{n'}`$; Lemmas 5.5, 6.2; (6.6) |
| Lemma 6.4 | (6.2), (6.8), (6.9), (5.7), (6.10) |
| Lemma 6.5 | (5.8), (6.3), (6.4) for $`T_{n'}`$; Lemmas 3.11, 3.12, 5.4 |
| (6.13) | $`B_n`$ good; Lemmas 4.4(a), 6.4(b) |
| 6.5 | (6.13), (6.4), (6.5), (6.6), Lemmas 4.3, 5.1, 5.2, and (6.1) for $`n'=n`$ |
| 6.6 | (6.13), (6.2), Lemmas 4.1, 4.3, 5.3 |

There is no circle: 6.5 uses (6.1) for $`n'=n`$, and its proof in 6.6 uses (6.13) but nothing from 6.5.

*Is all of $`(𝒮_{n+1})`$ proved?* Yes, except the first estimate in (6.4), as the text says. Lemma 6.5 is not needed for Proposition 6.1 itself, because $`F_n`$ contains by definition only terms with divisor $`\ge\chi_{n+1}`$. It is needed in Section 8 of the text, where every remaining resonant term must contain an active mode.

### 3.2 Lemmas 6.2 and 6.3

*(6.6).* $`S_E(x)-1.6x`$ is minimal at $`x=2m_0`$, with the value $`0.24m_0`$. $`S_*(x)-1.032x\ge0.368x`$, with equality for $`x\ge2m_0`$. Correct.

*Why the splitting is needed.* $`1.6x-S_V(x)=2\cdot10^{-5}x-0.98m_0`$ is positive for $`x>49000\,m_0`$. So the general quasi-norm does not control the second derivatives of $`T_l`$ uniformly in $`l`$. The remark at line 1004 is right.

*$`T_l^{**}`$.* For $`n'\ge n_*`$ one has $`0.036\,m_{n'}\ge0.00036\,m_l`$, so (6.14) gives the additional factor $`2^{-0.0035sm_l}`$. The exponent is $`1.60348m_l+0.98m_0\ge1.603m_l+0.98m_0`$. Correct.

*$`T_l^*`$.*
* It vanishes for $`m_l\le100m_0`$, because the monomials of $`V^{(l)}`$ itself are not neutral.
* Otherwise its neutral part comes only from terms of $`V^{(l)}`$ with $`\kappa_i=0`$ for all $`i>Y_{n^\circ}`$ (F2). These contain a mirrored pair of a mode in $`(Y_{l-1},Y_l]`$.
* If two derivatives remove this pair, there is no decay in $`m_l`$, only the factor $`A^{1/27}`$ in the quasi-norm. But then $`i`$ or $`j`$ is in $`(Y_{l-1},Y_l]`$. In all other cases a power of $`\zeta`$ remains. This is the statement with $`\tau`$.
* I checked the constants: $`\zeta\le𝔲^-_{n^\circ}`$, since $`0.016m_l\le0.1m_l`$. $`(2A^{1/27})^{10}\le A^{0.365}`$. Cauchy's estimates give $`\zeta^2/𝔲^-\le\zeta^{1.84}`$ and $`\zeta^3/(𝔲^-)^2\le\zeta^{2.68}`$. $`d_{ij}\le Y_{n^\circ}\le\zeta^{-1/4}`$ for two low modes. The points (6.7), with the distance needed for Cauchy's estimates, are inside the domain, because $`\sigma_{n^\circ}-4\delta_{n^\circ}>\frac12`$.

*Lemma 6.3(a).* All cases are correct (close, far, spectator, a spectator at $`n'`$ that is dynamic at $`n`$, and $`m`$). The key numbers are $`𝔲_{n,j}\le2^{-1.01t}𝔲_{n',j}`$, also when the mode changes from far to close, and $`Q_n\le2^{t/20}`$ with $`t\ge\frac\mu2m_n`$.

*Lemma 6.3(b), (6.8).* The contributions to $`|\partial_i\partial_jh_n+\frac b2\delta_{ij}|\,d_{ij}`$ are:

| Source | Bound | Reason |
|---|---|---|
| $`h_0`$ | $`2A^{1/3}`$ | Lemma 5.5, $`\beta(m)=b+O(m)`$ |
| $`[E_{n'}]_{\rm neutral}`$, sum over $`n'`$ | $`C2^{-0.22m_0}`$ | $`S_E-1.6x\ge\max(0.12x,0.24m_0)`$ |
| $`T^{**}_{n'}`$, sum | $`2^{-0.9m_0}`$ | exponent $`1.603x'+0.98m_0`$ |
| $`T^*_{n'}`$, sum | $`3A^{0.36}`$ | at most two $`l`$ with $`i`$ or $`j`$ in $`(Y_{l-1},Y_l]`$; the rest has the factor $`\zeta^{1/2}`$ |

All are smaller than $`\frac18A^{1/25}`$. The first derivatives and the derivatives in $`m`$ are at most $`2^{-0.5x'}`$.

*(6.9).* The third derivatives give $`1.60002x'\le1.599x+2`$ for $`h\in\Lambda_{n'}`$, and $`0.10002x'+1.5x\le1.59993x`$ for $`h\in\Lambda_n\setminus\Lambda_{n'}`$. Allowed is $`1.602x`$. The direction $`\kappa`$ costs a factor $`h^8\le Y_n^8`$, and the factor $`j^8`$ is part of the statement. Correct.

### 3.3 (6.10) and Lemma 6.4

*(6.10).* $`0.5005m_n-0.99(m_n-m_0)+4\le m_0+4`$ for $`m_n\ge m_0`$, and $`(m_0+4)/M`$ is much smaller than $`\frac\gamma2\cdot0.99m_0`$. Correct.

*(a)* The derivative is bounded by $`C(f)`$, and $`\sum_ib_{n+1,i}\le C2^{-m_{n+1}(1-1.1/M)}`$. As $`2/M<\mu/8`$, the variation is much smaller than $`\chi_{n+1}`$.

*(b)* I checked every hypothesis of Lemma 4.4(b):
* $`1/d_{ih}\le2Y_n/i`$ for $`h\le Y_n<i`$, and the third derivatives by (6.9);
* the base point of Lemma 4.4 differs from the given point by the actions of the far modes and by $`s`$, $`m`$. This changes the divisor by at most $`CD_n2^{-1.01m_n}=C2^{-1.006m_n}`$, against $`\chi_{n+1}\ge2^{-1.0009m_n-1}`$;
* $`\#\Lambda_n(10^5/Q_n)^s`$ is small, because $`s\mu/40=2.5\cdot10^{-6}`$ and $`Y_n=2^{3\cdot10^{-8}m_n}`$;
* $`0.1006>0.10009`$ in the last inequality.

*(c)* $`K_{n+1}A^\gamma/𝗐_n\le A^{\gamma/2}\le\frac12`$, and $`D(\kappa)`$ is a nonzero integer. Correct.

### 3.4 Lemma 6.5

Let $`a`$ be the smallest mode of $`\kappa`$. The scale is $`A^2\,\kappa\cdot z\ge\frac12A^2a^{-4}`$. By (6.11) $`a_a<2^{-2.079m_0}`$ and $`a\ge2^{1.08m_0/M}`$. This is my complete list of the contributions to $`\kappa\cdot\Omega^{(n)}`$:

| Contribution | Value or bound | Divided by $`A^2\,\kappa\cdot z`$ |
|---|---|---|
| degree 2 | $`D(\kappa)=0`$ | 0 |
| mass: $`\partial_m`$-part and functions of $`m`$ alone | $`\sum\kappa_j=0`$; $`m`$ is an independent variable and enters otherwise only through bounded coefficients such as $`\beta(m),\hat b(m)`$ | 0 |
| degree 4: $`-\frac14\beta(m)\sum I_j^2`$ | $`-\frac12\beta\,\kappa\cdot I=O(a_a)`$ | $`\le2^{-0.08m_0}`$ |
| **(1)** degree 6, $`k=0`$, first sum of $`\partial_j𝒵`$, $`l<a`$ | $`\le-\frac{\hat b^2}4I_1^2\,\kappa\cdot z`$ | **main term**, $`\le-\frac{b^2}{22}`$ |
| (1) the rest: $`l\ge a`$; $`I_j\sum I_l(\dots)`$; $`I_j^2/j^2`$; $`\frac34\hat b_6I_j^2`$ | $`O(a_a)`$ | $`\le2^{-0.08m_0}`$ |
| (2) $`k\ne0`$, mirrored pair removed, $`r\ge6`$ | $`C(f,M)A^2a^{1-M}`$ | $`\le2^{-m_0}`$ |
| (3) $`k\ne0`$, true pair removed, $`r\ge8`$ | $`C(f,M)A^3\,\kappa\cdot z`$ | $`\le CA`$ |
| (4) $`k=0`$, $`r\ge8`$ | $`C(f,M)A^3\,\kappa\cdot z`$ | $`\le CA`$ |
| $`e_{n'}`$, $`\mathrm{supp}\,\kappa\subset S_{n'}`$ | $`2\varepsilon\,\kappa\cdot z`$ | $`\le2^{-0.3m_0}`$ |
| $`e_{n'}`$, some mode of $`\kappa`$ in $`\Lambda_{n'}`$ | $`C\varepsilon\le CY_{n'}^4\varepsilon\,\kappa\cdot z`$ | sum $`\le2^{-0.2m_0}`$ |

*The main term.* $`G_l(t)=2(t+l^2)/(t-l^2)^2=\sum_{p\ge0}2(2p+1)l^{2p}t^{-p-1}`$ for $`t>l^2`$. Each $`t^{-p-1}`$ is convex, so $`\sum_j\kappa_jj^{-2(p+1)}>0`$ for a quadruple, and the first term of the series gives (3.20). $`I_1\ge0.45A`$, because $`v_1\ge\frac12A`$, and $`\frac14(0.45)^2=0.0506>\frac1{22}`$. The bound $`b^2/25`$ leaves room for the negligible terms and for $`\hat b=b+O(A)`$.

*Are the classes (1) to (4) exhaustive?* Yes. A term $`\lambda`$ of $`h_0`$ that contributes to $`\partial_{I_j}`$ has $`\kappa(\lambda)=0`$ and contains a pair of mode $`j`$. Either $`k=0`$, and all pairs are true: $`r=4`$, $`r=6`$ (1), $`r\ge8`$ (4). Or $`k\ne0`$, and the removed pair is mirrored (2) or true (3). For $`r=4`$ the case $`k\ne0`$ does not occur.

*Class (2).* After the removal the rest has the momentum $`\pm2j`$, so it contains two letters of a mode $`l\ge2a/r`$. This gives the factor $`(2a/r)^{-M}`$. The terms are negligible only because $`a`$ is huge (R1).

*Class (3): why $`\sum_{l\ge1}l\,k'_l=0`$ excludes $`|k'|=2`$ and $`|k'|=4`$.* Since $`\kappa(\lambda')=0`$, $`k'_{-l}=-k'_l`$, so $`|k'|=2\sum_{l\ge1}|k'_l|`$, and the momentum is $`2\sum_{l\ge1}l\,k'_l=0`$.
* If $`\sum|k'_l|=1`$, the sum is $`\pm l\ne0`$.
* If $`\sum|k'_l|=2`$, it is $`\pm2l\ne0`$, or $`\pm l\pm l'\ne0`$ with $`l\ne l'`$.

So $`|k'|\ge6`$ and $`r\ge8`$. An example with $`|k'|=6`$ is $`k'_1=2`$, $`k'_2=-1`$. Hence there is no term of the critical size $`A^2\,\kappa\cdot z`$ in this class.

*The powers of $`1/h`$ in (3) and (4).* For fixed $`\lambda'`$ with charge 0 and momentum 0 the coefficient is one function of $`1/h`$, the same for both signs of $`h`$ (Lemma 3.6). So in $`P'(h)+P'(-h)`$ the odd powers cancel. The constant drops out by $`\sum\kappa_j=0`$. The powers $`h^{-2}`$, $`h^{-4}`$ are bounded by $`\kappa\cdot z`$ through Lemma 3.11(a). The remainder $`O(h^{-6})`$ is at most $`Ca^{-6}\le Ca^{-2}\,\kappa\cdot z`$. So the order 6 is sufficient. If the power $`h^{-1}`$ survived, the lemma would fail for large $`a`$, because $`\sum_j\kappa_jj^{-1}\ge\frac38a\,\kappa\cdot z`$ is not bounded by $`C\,\kappa\cdot z`$.

*The combinatorial weights in (3) and (4).* The cancellation needs the same weight for all four modes. If $`\lambda`$ contains $`t_j`$ pairs of mode $`j`$, then $`\partial_{I_j}X^\lambda`$ is $`\frac1{2t_j}`$ times the sum over all removed pairs. So the weights agree if $`\lambda'`$ contains no letter of a mode of $`\kappa`$ (then $`t_j=1`$). Otherwise $`a`$ is at most the largest mode of $`\lambda'`$, and the trivial bound $`4C_0^r\le8C_0^ra^4\,\kappa\cdot z`$ is sufficient. The text has both cases (third case of Lemma 5.4(c); proof of Lemma 5.5).

*The parts $`e_{n'}`$, mixed case.* If at least one mode of $`\kappa`$ is in $`\Lambda_{n'}`$, then the smallest mode satisfies $`a\le Y_{n'}`$. It does not matter where the other three modes are, because $`|\partial_je_{n'}|\le C\varepsilon`$ holds for dynamic modes and for spectators. As $`\kappa\cdot z\ge\frac12Y_{n'}^{-4}`$ and $`\varepsilon\le\min(2^{-2.3m_0},2^{10-1.59998m_{n'}})`$, the sum over $`n'`$ is at most $`2^{-2.2m_0}\,\kappa\cdot z`$. If all four modes are spectators of $`𝔖_{n'}`$, the single derivatives are only bounded by $`\varepsilon/a`$, and this is not $`O(\varepsilon\,\kappa\cdot z)`$ for large $`a`$. So the new direction $`\partial_\kappa`$ is really needed here.

*$`c-a`$ much smaller than $`a`$.* No estimate uses $`c-a`$. In fact $`c-a`$ and $`d-a`$ cannot both be small (R2), so $`\kappa\cdot z`$ is never smaller than about $`a^{-3}`$.

*$`b`$ much larger than $`a`$.* From $`b^2-d^2=c^2-a^2`$ one gets $`b+d\le c^2-a^2`$. The bound in the lemma does not depend on $`b`$. The amplitudes of $`b,c,d`$ are smaller than $`a_a`$, and in Lemma 3.11(b) the mode $`a`$ gives the largest remainder.

*Comparison with $`\chi_{n+1}`$.* One needs $`1.99m_0+1.2\cdot10^{-7}m_n<1.0008m_n-1`$. At $`m_n=2.1m_0`$ the right side is $`2.1017m_0-1`$, so the margin is $`0.11m_0`$, and it grows with $`n`$.

### 3.5 Quadruples with active modes, and $`|\kappa|\ge6`$ with $`D(\kappa)=0`$

* *Quadruples with at least one active mode* are strong. They satisfy the hypotheses of Lemma 7.1: $`\sum\kappa_j=0`$, $`|\kappa|=4\le K_{n+1}`$, and an active mode in the support. So Section 7 of the text covers them. This includes quadruples such as $`(1,8;4,7)`$ from $`n=1`$ on.
* *$`|\kappa|\ge6`$, $`D(\kappa)=0`$, no active mode:* weak for all $`n`$. They stay in $`W_n`$ until a mode becomes active. Then they enter $`R`$ with the bound (8.3), and Lemma 7.1 applies. No lower bound for their divisor is claimed or needed. They are small enough because they contain at least six letters of modes that are not active (Lemma 5.6(b), Lemma 8.1).
* *$`D(\kappa)\ne0`$, no active mode:* the divisor is at least $`\frac12`$ by Lemma 6.4(c).
* *Quadruples with a mode outside* $`\Lambda_n`$ are in $`V^{(l)}`$ and are treated when they enter.

### 3.6 Sections 6.5 and 6.6

*(6.12), (6.13).* I re-derived $`\{h_n,F_n\}=-Y_{(n)}`$. $`F_n`$ is real and $`𝖲`$-invariant, because the classes depend only on $`\kappa`$. The exponent is $`(1-\frac\mu8)(1+\mu)=1.000874875`$, and $`1.0009+0.03<1.032`$.

*The quadratic error.* $`[\![E_n]\!]`$ has the exponent $`2S_*-1.062m_n`$ from the product of (6.13) and $`r_n`$, against $`S_E=2S_*-1.08m_n`$. The difference absorbs $`C\delta_n^{-2}`$. $`W_n`$ and $`T_n`$ are smaller, by (6.4) and $`S_V\ge S_*+0.18x`$. The domains are $`\sigma_n-4\delta_n>\sigma_{n+1}`$, and $`2e^2<2Q_n`$. Correct.

*(6.14), (6.15).* The exponents $`0.0368\to0.0365\to0.036`$ are correct. The components of the indices of $`V^{(l)}`$ outside $`\Lambda_{l-1}`$ do not change, because $`F_n`$ lives on $`\Lambda_n\subset\Lambda_{l-1}`$. (6.15) is an identity.

*The generations $`n<n_2`$.* The resonant quadruples stay in $`W_n`$. This is consistent.
* For the terms of $`𝖯_0`$ it is Lemma 5.6(b): exponent $`0.99m_0+0.967x`$ against $`S_*(x)+0.03x`$, valid up to $`2.103m_0`$.
* For the terms from $`E'_{n'}`$ and $`V'_{n'}`$ it is Lemma 8.1 with $`\nu=4`$; I get a margin of at least $`0.29m_0`$ in (8.2).
* At $`n=n_2`$ these terms enter $`R_{n_2}`$ with the bound $`S_*+0.02m_n`$, and Lemma 6.5 shows that all with $`|\kappa|=4`$ and without active mode are removed at once.

*The given point.*
* By Lemma 5.3 the polar quasi-norm costs $`2^{2sgm_n}`$. The hypotheses of Lemma 4.6(b) hold: for far modes $`𝔲^{\rm a}_j=\frac1{100}a_j`$ and $`10\,𝔲_j^{\rm a}\le J_j\le110\,𝔲_j^{\rm a}`$ by (5.8), and (4.10) holds with $`C_L=2^{2gm_n}`$, $`C_R=M`$.
* I checked all entries of $`\Delta`$, including $`h\in S_n`$, $`l\in\Lambda_n`$. The unified bounds use $`𝔲_l\ge𝔲_h`$, $`𝔲_n^{\rm a-}\ge𝔲_hh/Y_n`$, and $`h\,d_{hl}\ge\frac12l`$; all three hold.
* The chain rule with $`𝐗_i+𝐗_*`$ is correct, because $`F_n`$ does not depend on $`v\in B_{n+1}`$.
* $`CY_n^42^{2gm_n}\varepsilon'\le2^{-0.3m_n}`$, so (6.2) holds for $`n+1`$. The remark on $`\theta_*`$ is correct.

### 3.7 Section 7

*Independence.* $`v`$ is uniform in the box $`B_n`$, so its coordinates are independent. $`\kappa\cdot\Omega^{(n)}`$ is a fixed smooth function on $`B_n`$, because $`h_n`$ does not depend on $`v\in B_n`$. Correct.

*(7.1).* $`𝗐'\ge(𝗐-1)2^{(0.01m_n-1)/M}`$, and $`m_0\ge M^2`$ makes the last factor huge. Correct.

*(7.2).* $`\sum_hh^{-2}/d_{hj}\le C/j`$. The terms with $`𝐗_*`$ and $`\partial_m`$ cancel in the difference. The error has the form stated.

*Why $`𝒜_n'`$ and $`\rho`$ are needed: the neutral terms near the diagonal.* The action part of $`\frac{f_2}3\langle|u|^6\rangle`$ contains $`-3f_2I_iI_jI_h`$ for $`i=j+h`$, $`j\ne h`$. So $`\partial_{I_j}\partial_{I_{j+1}}h_0=-3f_2I_1+\dots`$ has the size $`A`$, without decay in $`j`$. This is why $`d_{ij}`$ contains $`|i-j|^8`$. If $`i`$ is chosen among the active modes only, $`\kappa=e_{𝗐-1}-(L+1)e_{𝗐}+Le_{5𝗐}`$ gives $`\Sigma_i/|\kappa_i|\ge L+1`$, and the argument breaks down. With $`\rho`$ one chooses $`i=𝗐`$, and $`\Sigma_i/|\kappa_i|\le0.1`$ for $`L\ge10`$.

*Lemma 7.1, case (1).* I checked:
* $`i<\frac12𝗐'`$: otherwise $`|\kappa_i|\ge\frac1{256}𝗐'^{3.5}>K_{n+1}`$;
* $`\Sigma_i\le C|\kappa_i|`$ for $`i\le𝗐`$ and for $`i>𝗐`$;
* the existence of $`i'`$: at least $`15K_{n+1}-K_{n+1}`$ candidates, and the sum over them is at most $`3K_{n+1}`$;
* $`\Sigma_{i'}\le5|\kappa_i|+1`$ and $`(\frac1i+\frac1{i'})\rho(i)\le3`$.

*Case (2).* The mode $`i'`$ exists because of $`\sum\kappa_j=0`$: $`0.49\,\kappa_ii`$ against $`0.2\,\kappa_ii`$. Correct, also for small $`N`$.

*Case (3).* $`m_n\le2.03m_0+11M`$, and $`A^\gamma K_{n+1}\le A^{\gamma/2}`$. Here one derivative in one direction is sufficient. Correct.

*The measure.* The function is monotone on lines. The interval has the length at most $`16\chi/|b|`$. $`b_{n,i}\ge\frac122^{-m_n}`$ holds on $`𝒜_n'`$. The coordinates $`v_i`$, $`v_i+v_{i'}`$ give the factor 32. Correct.

*Lemma 7.2.* Both cases are correct. In case 1 $`|p|A^\gamma/i\le A^\gamma|\kappa_i|`$. In case 2 $`\partial_m^2h_n=2b+O(A^\gamma)`$ dominates.

*Union over $`\kappa`$ and boxes.* Section 8 of the text takes no union over $`\kappa`$. It uses the expectation of $`\sum_\kappa[\![R_{n,\kappa}]\!]𝟏_{\{\text{resonant}\}}`$, with weights that depend only on $`B_n`$ and have the sum $`r_n`$. So the number of indices does not matter. By Lemma 6.4(a) the centre of the box can be replaced by $`v`$, and the probability is at most $`\frac{64}{|b|}2^{m_n}\chi_{n+1}`$. Chebyshev's inequality gives $`2\cdot2^{-0.005m_n}`$ for generation $`n`$, in total at most $`A^{0.004}`$.

## 4. Second derivation of Lemma 6.5

This derivation does not use the normal form of the text. It computes the frequencies $`\nu_n`$ of small perturbations $`w`$ of a solution $`U`$ that consists of low modes, on the circle with odd data.

### 4.1 Direct perturbation computation, $`f(y)=by`$

Let $`U=\sum_pU_pe^{ipx}`$, $`J_p=|U_p|^2`$, $`U_p\sim e^{-ip^2t}`$. Then
```math
\mathrm i\dot w_n=n^2w_n+2b\sum_{p,p'}U_p\bar U_{p'}w_{n-p+p'}+b\sum_{p,p'}U_pU_{p'}\bar w_{p+p'-n}.
```
The first order gives $`2b\sum_pJ_p`$, which does not depend on $`n`$.

*Second order, coupling to $`w_{n-p+p'}`$, $`p\ne p'`$.* The divisor is $`p'^2-p^2+n^2-(n-p+p')^2=2(p-p')(n-p)`$. An unordered pair $`\{p,p'\}`$ gives
```math
\frac{2b^2J_pJ_{p'}}{p-p'}\Bigl(\frac1{n-p}-\frac1{n-p'}\Bigr)=+\frac{2b^2J_pJ_{p'}}{(n-p)(n-p')} .
```

*Second order, coupling to $`\bar w_{p+p'-n}`$.* The divisor is $`n^2+(p+p'-n)^2-p^2-p'^2=2(n-p)(n-p')`$. For $`p\ne p'`$ this gives $`-2b^2J_pJ_{p'}/((n-p)(n-p'))`$. It cancels the first contribution exactly. For $`p=p'`$ it gives $`-b^2J_p^2/(2(n-p)^2)`$.

*Sum.* With $`J_{\pm l}=\frac12I_l`$
```math
\nu_n=n^2+2b\sum_pJ_p-\frac{b^2}8\sum_lI_l^2\Bigl(\frac1{(n-l)^2}+\frac1{(n+l)^2}\Bigr)+O(A^3).
```
This is the first sum in $`\partial_n𝒵`$, i.e. (3.19).

*One quadruple, low mode 1.* $`\kappa\cdot\nu=-\frac{b^2}8I_1^2\sum_j\kappa_jG_1(j^2)+O(A^3)\le-\frac{b^2}4I_1^2\,\kappa\cdot z+O(A^3)`$. The error term is not yet compared with $`\kappa\cdot z`$. This is done in 4.2 and 4.3, for general $`f`$.

### 4.2 General $`f`$, any odd low-mode solution: expansion in $`1/n`$

The perturbation satisfies $`\mathrm iw_t=-w_{xx}+Vw+𝒲\bar w`$ with $`y=|U|^2`$, $`V=f(y)+yf'(y)`$, $`𝒲=f'(y)U^2`$. Put $`w=e^{\mathrm i\theta}\alpha+e^{-\mathrm i\theta}\bar\beta`$, $`\theta=nx-\nu t`$. Then $`\beta=-\overline{𝒲}\alpha/(2n^2)+O(n^{-3})`$, and
```math
2\mathrm in\alpha_x=-\mathrm i\alpha_t-(\nu-n^2)\alpha-\alpha_{xx}+V\alpha-\frac{|𝒲|^2}{2n^2}\alpha+O(n^{-3}).
```
Let $`\nu=n^2+c_0+c_1n^{-1}+c_2n^{-2}+\dots`$ and $`\alpha=\alpha_0(1+a_1n^{-1}+a_2n^{-2}+\dots)`$. Let $`\langle\cdot\rangle_x`$ be the mean in $`x`$ and $`\langle\cdot\rangle`$ the mean in $`(t,x)`$. Put $`\tilde V=V-\langle V\rangle_x`$, $`\Phi=\partial_x^{-1}\tilde V`$.

* Order $`n^0`$: $`c_0=\langle V\rangle`$, $`\alpha_0=\exp(-\mathrm i\int(\langle V\rangle_x-c_0)dt)`$, $`a_1=-\frac{\mathrm i}2\Phi`$.
* Order $`n^{-1}`$: $`c_1=-\frac{\mathrm i}2\langle\Phi_x\Phi\rangle=0`$, and $`a_2=\frac{\mathrm i}4\partial_x^{-1}\Phi_t+\frac14\tilde V-\frac18(\Phi^2-\langle\Phi^2\rangle_x)+g_2(t)`$.
* Order $`n^{-2}`$: the mean of the equation gives, up to a time derivative that is absorbed by $`g_2`$,
```math
c_2=\tfrac14\bigl\langle\tilde V^2\bigr\rangle-\tfrac12\bigl\langle|𝒲|^2\bigr\rangle .
```

For $`f(y)=by`$: $`c_2=b^2(\frac12\langle|U|^4\rangle-m^2)`$, and $`\langle|U|^4\rangle=2m^2-\frac12\sum_lI_l^2+O(A^3)`$. The higher coefficients of $`f`$ change $`c_2`$ only by $`O(A^3)`$. So for every $`f`$
```math
c_2=-\frac{b^2}4\sum_lI_l^2+O(A^3).
```
The terms $`\pm b^2m^2`$ cancel; without this cancellation $`c_2`$ could have the wrong sign.

### 4.3 Evenness and conclusion

For odd $`U`$ the functions $`|U|^2`$ and $`U^2`$ are even in $`x`$, so $`V`$ and $`𝒲`$ are even. The reflection $`x\mapsto-x`$ maps the perturbation with number $`n`$ to the one with number $`-n`$. The recursion for the $`c_p`$ is the same for both signs of $`n`$. So all odd coefficients vanish.

All $`c_p`$, $`p\ge2`$, and the remainder of the expansion are $`O(A^2)`$, because the terms of first order in $`A`$ do not depend on $`n`$. By Lemma 3.11(a)
```math
\kappa\cdot\nu=c_2\,\kappa\cdot z+c_4\sum_j\kappa_jj^{-4}+O(A^2a^{-6})=\bigl(c_2+O(A^2a^{-2})\bigr)\,\kappa\cdot z .
```
With $`I_1\ge0.45A`$ this gives
```math
|\kappa\cdot\nu|\ge\bigl(0.0506\,b^2-CA-Ca^{-2}\bigr)A^2\,\kappa\cdot z\ge\frac{b^2}{25}A^2\,\kappa\cdot z
```
for small $`A`$ and large $`a`$, and $`a`$ is large by (6.11). The bound is uniform in $`b,c,d`$.

*A check of the next term.* By 4.1 $`c_4=-\frac{3b^2}4\sum_ll^2I_l^2+O(A^3)`$. For the quadruples $`(a,3a+5;a+3,3a+4)`$ this predicts $`a^2\bigl(\frac{\kappa\cdot\nu}{c_2\,\kappa\cdot z}-1\bigr)\to10.884`$ for the low modes (1,2) and $`11.363`$ for the low modes (1,3), with the ratios of the actions $`0.6`$ and $`0.35`$. The frequencies computed with 60 digits at quasi-periodic solutions of the cubic equation give $`10.884`$ and $`11.362`$ for $`a=10^6`$, $`|q_1|^2=10^{-3}`$.

This confirms the main term, its sign, the constant $`\frac14`$, and the cancellation of the odd powers. It also covers low solutions with several modes, where the terms (3) with $`k'\ne0`$ are present. It is a formal computation with low modes only. It does not replace the proof, which also has to treat the modes $`\ge a`$ and the parts $`e_{n'}`$.

## 5. Quadruples with explicit numbers

Let $`M=10^{15}`$, $`m_0=10^{30}`$, $`\log_2A=-(0.99m_0+2.5)`$. Then $`n_2=743`$, $`m_{742}=2.0994m_0`$, $`m_{743}=2.1015m_0`$. All thresholds are computed exactly (`walkthrough.py`). The table gives exponents of 2 in units of $`m_0`$.

| | $`(1,8;4,7)`$ | $`(a,3a+5;a+3,3a+4)`$, $`\log_2a=1.1\cdot10^{15}`$ |
|---|---|---|
| $`\kappa\cdot z`$ | $`46800/50176=0.9327`$ | about $`5.93\,a^{-3}`$ |
| amplitude $`a_a`$ | $`-0.99`$ | $`-2.09`$ |
| resonant monomial | $`-\frac32f_2\lvert q_1\rvert^2q_1q_8\bar q_4\bar q_7`$ | $`-3f_2\lvert q_1\rvert^2q_aq_b\bar q_c\bar q_d`$ |
| size of the monomial | $`-2.97`$ | $`-5.17`$ |
| all modes in $`\Lambda_n`$ | from $`n=0`$ | from $`n=0`$ |
| close | from $`n=0`$ | from $`n=728`$ ($`m_n=2.070m_0`$) |
| active | from $`n=1`$ | from $`n=748`$ ($`m_n=2.112m_0`$) |
| weak | $`n=0`$ | $`0\le n\le742`$ |
| removed at | $`n=1`$ | $`n=743`$ |
| divisor there | twist, at least $`0.2\lvert b\rvert A`$: $`-0.99`$ | low modes, Lemma 6.5: $`-1.98`$ |
| twist term $`\frac b2\kappa\cdot I`$ there | is the divisor | $`-2.09`$, smaller by $`2^{-0.11m_0}`$ |
| $`\chi_{n+1}`$ | $`-1.0019`$ | $`-2.1033`$ |
| generator divided by the unit | $`-0.97`$ | $`-1.07`$ |
| allowed by (6.13) | $`-0.67`$ | $`-0.77`$ |

* *$`(1,8;4,7)`$.* Since $`8^{-M},4^{-M},7^{-M}`$ are tiny, $`\kappa\cdot\Omega\approx-\frac b2(I_1+I_8-I_4-I_7)\approx-\frac b2I_1`$. So this quadruple is in fact never resonant for the $`M`$ of the theorem. The general Lemma 7.1 gives the probability bound $`2^{-0.00088m_0}`$.
* *The long quadruple.* Before $`n_2`$ it is kept: at $`n_2`$ its size divided by the unit is $`2^{-3.047m_0}`$, below the target $`2^{-S_*}=2^{-2.942m_0}`$. At $`n_2`$ the divisor exceeds $`2\chi_{744}`$ by the factor $`2^{0.123m_0}`$. New small terms with this $`\kappa`$, produced later, are covered by Lemma 6.5 for $`743\le n\le747`$ and by Lemma 7.1 for $`n\ge748`$, with probability at most $`2^{-0.0018m_0}`$.
* *$`\log_2a=1.5\cdot10^{15}`$.* $`a_a=2^{-2.49m_0}`$. Lemma 6.5 is used for $`743\le n\le922`$, with the same or a larger margin; the mode $`a`$ is active from $`n=923`$.
* *$`b\gg a`$:* $`c\approx a^2`$, $`b\approx d\approx\frac12a^4`$, $`\log_2a=1.1\cdot10^{15}`$. $`a_b=2^{-5.39m_0}`$; the margin at $`n=743`$ is the same.

*Why these resonances are harmless.* The coupling of the four modes has the strength $`f_2I_1a_a`$, and the low modes detune them by $`\frac{b^2}4I_1^2\,\kappa\cdot z`$. The ratio is about $`a_aa^3/A\ll1`$.

## 6. General points

* *Order of the constants.* $`q,\mu,g,s,\gamma`$ are numbers. The constants $`C(f)`$, $`C(f,M)`$ are fixed in Sections 2 to 5. $`m_*(f,M)`$ is chosen last. No constant in Sections 6 and 7 is used before it is chosen.
* *Forbidden dependence.* The constants do not depend on $`N`$, $`n`$, $`l`$, $`v`$, the angles or the box. The number of steps enters only through $`\delta_n^{-2}`$ and through sums over $`n'`$, both absorbed by $`2^{10^{-6}m_n}`$.
* *Hidden assumptions.* None. $`f'(0)\ne0`$ is used for the twist $`-\frac b2`$ and for the main term of Lemma 6.5. That lemma also needs $`I_1\ge0.45A`$, i.e. $`|\zeta_1|^2\ge\frac12`$, which is a hypothesis of the theorem. No genericity of $`f`$ is used.
* *Sentences stronger than what is proved.* Only the sentence in F2.
* *Quoted theorems.* Sections 6 and 7 quote no external theorem. They use the lemmas of Sections 2 to 5, whose hypotheses I checked at each place, Cauchy's estimates, uniqueness for ordinary differential equations, and Fubini's theorem.
* *Differences from [K].* I treated the following as new and did not carry them over from the circle text: the units $`1.01`$ and $`1.6`$, $`d_{ij}`$, the directions $`\partial_\kappa`$, the exponents $`S_*,S_V,S_E`$, $`D_n`$, the neutral terms $`T_l`$, and $`𝒜_n'`$ with $`\rho`$.

## 7. Exact and numerical checks (evidence only, not used in any proof)

The programs and their outputs are in `checks/nls-interval-dirichlet-audit-4`.

| Script | Content | Result |
|---|---|---|
| `check_exponents_L.py` | about 80 inequalities between exponents in 5.1 to 5.3, 5.6, 6.2 to 6.6, 7, 8.1 to 8.3; exact fractions | all hold |
| `check_sextic.py` | sextic normal form computed directly for the $`q_j`$, without the circle; exact | 560 coefficients of $`I_iI_jI_l`$, $`i\le j\le l\le14`$, agree with (3.19); no nontrivial resonant quartic term for modes up to 42 |
| `check_resonant_coeff.py` | coefficients of $`\lvert q_l\rvert^2q_aq_b\bar q_c\bar q_d`$; exact | 0 for $`f=by`$; for $`f_2\ne0`$ and $`l=1`$ equal to $`-3f_2`$ for the long quadruples tested: no decay in $`a`$. So the difficulty is real |
| `check_quadruples.py` | 3,684,291 quadruples with $`b\le3000`$ | $`\min a^4\kappa\cdot z=0.933`$ (text $`\frac12`$); $`\max a^2\sum\kappa_jj^{-4}/\kappa\cdot z=2.85`$ (text 3); $`\min\sum\kappa_jG_l/\kappa\cdot z=2.000002`$ (text 2) |
| `check_linearization.py`, `check_linearization2.py` | frequencies at the standing wave of mode 1, $`f=by+f_2y^2`$, 50 to 80 digits | the bound of Lemma 6.5 holds in all cases. For $`I_1=10^{-4}`$ and $`a`$ from 10 to $`10^6`$ the ratio to (3.19) is 1.00002 ($`f_2=0`$) and 1.0024 ($`f_2=3`$), constant in $`a`$. For $`a=2`$ the excess is $`-\frac34f_2I_1^2`$ (R1) |
| `check_two_modes.py`, `check_two_modes2.py`, `check_two_modes3.py` | frequencies at quasi-periodic solutions with the low modes (1,2) and (1,3), 60 digits; this contains class (3) | $`(\kappa\cdot\nu)/(\kappa\cdot z)=c_2(1+O(a^{-2}))`$ with $`c_2`$ from 4.2; deviation about $`11/a^2`$, down to $`10^{-11}`$ for $`a=10^6`$; also for $`c-a\ll a`$ and $`b\gg a`$ |
| `check_c4.py` | prediction of this deviation from 4.1; exact | see 4.3; agreement in four digits |
| `check_lemma71.py` | Lemma 7.1, constants and random $`\kappa`$ | $`\Sigma_i\le22\lvert\kappa_i\rvert`$ uniformly in $`𝗐`$ up to $`10^5`$; without $`\rho`$ unbounded |
| `walkthrough.py` | thresholds for the four quadruples in Section 5 of this report; exact | see there |

Some runs need a comment. In `check_two_modes.py` the four runs with the low modes (1,3) and $`f_2\ne0`$ did not converge (residual $`10^{-5}`$ to $`10^{-7}`$), and the two runs with (1,3) and $`f_2=0`$ reached only $`10^{-10}`$ and $`10^{-13}`$. None of these six is used; `check_two_modes2.py` repeats them with another ratio of the amplitudes and residuals below $`10^{-44}`$. In `check_two_modes2.py` some values for $`f_2\ne0`$ deviate by up to $`6\cdot10^{-7}`$ from the formula. For the largest deviation `check_two_modes3.py` shows that it is a truncation error: with more Fourier modes it decreases to $`1.2\cdot10^{-11}`$.

## 8. Outside my part, and what I did not check

* I read these parts line by line as far as Sections 6 and 7 use them: 3.4 to 3.6 (with Lemmas 3.6, 3.10, 3.11, 3.12), 4.1 to 4.7, 5.1 to 5.6. I also read 8.1 to 8.3, for Section 3.6 of this report. I found no error there. My verdict does not cover these sections.
* I did not check the convergence estimates of Sections 2 and 3 in full, nor Sections 9 to 12.
