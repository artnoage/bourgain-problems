*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md` (one file at that time), Sections 6 and 7; the other sections are the subject of the reports `AUDIT-NLS-CIRCLE-1.md`, `AUDIT-NLS-CIRCLE-2.md`, `AUDIT-NLS-CIRCLE-4.md`, `AUDIT-NLS-CIRCLE-5.md`, `AUDIT-NLS-CIRCLE-6.md`. The editorial remarks 1 to 6 in Section 6, and the remark on Lemma 7.2 in number 7, are carried out in the published version; the two other points in number 7 need no change. In this report v1 is the audited version, and v0 is an earlier version of the same day; v0 and the author's list of the 18 small changes from v0 to v1 ("items") are not published. The programs are in `checks/nls-circle-audit-3`. sha256 of the original report: 27f2216da6ff7791e32776c64e0ce8856903992a3bc86a42a939810d24f37a62.*

# Audit 3 of `NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md`: Sections 6 and 7

*Object.* v0: an earlier version, 205988 bytes, sha256 48f451ed69de6181829ceb6f997b39ac8f50949976b67336ce24f88cc2fdb553. v1: the audited version, 209266 bytes, sha256 f50d5e5fe0cbe084bdd659a85e4d55eff4eced12f33b489ac20935b8ba968c0a. I checked both hashes. Sections 6 and 7 are byte-identical in v0 and v1 (Sections 8 and 10 too). **The verdicts below hold for v0 and for the final version v1.**

*Part.* Section 6 (one step of the iteration) and Section 7 (probability of small divisors). I also checked the changes of these two sections for Gaussian data (Section 13.3).

## 1. Verdicts

| Item | Verdict |
|---|---|
| 6.1: strong and weak terms, statement $`(𝒮_n)`$, start $`(𝒮_0)`$ | VALID |
| Lemma 6.2 (a), (b), with (6.6), (6.7) | VALID |
| (6.8), Lemma 6.3 (a), (b), (c) | VALID |
| Definition (6.10) of $`F_n`$, estimate (6.11) | VALID |
| 6.4: (6.12), (6.13), (6.14); (6.3) and (6.5) for $`n+1`$ | VALID |
| 6.5: (6.15); (6.1) and (6.2) for $`n+1`$ | VALID |
| Remark on $`\theta_*`$ at the end of Section 6 | VALID |
| **Proposition 6.1** | **VALID** |
| **Lemma 7.1** | **VALID** |
| **Lemma 7.2** | **VALID** |
| Sections 6, 7 for Gaussian data ((13.6), (13.7), list in 13.3) | VALID |
| **The part as a whole** | **VALID** |

I found no error and no gap. Section 6 of this report contains editorial remarks only. The verdict takes the statements of the other parts as given; Section 7 says which of them I re-derived.

**How thin the margins are.** Let a box be good if $`r_n\le2^{-0.1\,r\,m_n}`$ (the text has $`r=1.725`$). The scheme needs two things.

* $`2r-(1-\frac\mu8)(1+\mu)>2.4`$, i.e. $`r>1.70044`$. Otherwise the new error is not smaller than the smallest unit $`𝔲_n^-=2^{-2.4m_n}`$, and the second derivatives of $`e_n`$ can destroy the twist $`-b`$.
* $`r<1.752`$. Weak terms, and terms that have just become strong, have only the bound $`2^{-0.1752m_n}`$, and Chebyshev's inequality needs room below it.

The window for $`r`$ has the width 0.05, and $`1.725`$ is close to its midpoint. So every exponent matters. I recomputed all of them by hand and in exact rational arithmetic (Section 5); they are correct.

## 2. Line by line, with the answers to eight groups of questions, (a) to (h)

### 2.1 Section 6.1 (questions (a))

*Is $`(𝒮_n)`$ complete?* Yes. The proof of Proposition 6.1 uses only the following.

| Place | What is used |
|---|---|
| Lemma 6.2 | (6.1) for $`n'<n`$, hence (5.7), (5.8); (6.3); (5.5), (5.12), Lemma 5.4 |
| Lemma 6.3 | (6.6), (6.7), (6.2), (5.6), (5.8), (6.8), Lemma 4.4 |
| (6.11) | $`B_n`$ good, Lemma 4.4(a), Lemma 6.3(b) |
| 6.4 | (6.11), (6.4), (6.5), Lemmas 4.3, 5.1, 5.2, and (6.1) for $`n'=n`$ |
| 6.5 | (6.11), Lemmas 4.1, 4.3, 5.3, and (5.7), (6.2) for $`n`$ |

There is no circle: (6.1) for $`n'=n`$ is used in 6.4, but its proof in 6.5 uses (6.11) and nothing from 6.4.

*Is all of $`(𝒮_{n+1})`$ proved?* Yes, except (6.4), as the text says. (6.4) for $`n+1`$ is proved in Section 8.2 under the same assumptions. That proof uses Lemma 8.1, which needs (6.1) on $`B_{n+1}`$, and this comes from 6.5; so there is no circle here either. It starts from the original pieces $`𝖯_0,E'_{n'},𝖵_{n'}`$ and not from $`W_n`$, so constants do not accumulate.

*Quoted theorems:* none. Sections 6 and 7 use only Cauchy's estimates, uniqueness for ordinary differential equations and Fubini's theorem.

*Which terms are not removed at step $`n`$?* Four kinds, and each has a place in $`(𝒮_{n+1})`$:

* weak terms (they stay in $`W`$, or become strong when a mode becomes active);
* strong terms with $`|k|>K_{n+1}`$ (gain $`e^{-32s\delta_nK_{n+1}}`$ from the loss of analyticity);
* resonant $`k`$, $`|k\cdot\Omega^{(n)}(c)|<\chi_{n+1}`$ (controlled by probability);
* the pieces $`V^{(l)}`$, $`l>n`$.

Terms of index $`0`$ arise only in $`E_n`$ and go to $`h_{n+1}`$. Strong at $`n`$ implies strong at $`n+1`$, because $`𝒜_n,\Lambda_n`$ are nondecreasing. Weak implies $`D(k)=0`$, hence $`|k|\ge6`$.

*(6.1) implies (5.7):* $`\sum_{n'}2^{-0.7m_{n'}}\frac4{50}v_h\le\frac1{20}v_h`$, and $`\Phi_{n'}`$ preserves $`\sum|u_h|^2`$ by (2.2).

### 2.2 Lemma 6.2 (questions (b))

(a) Put $`t=m_n-m_{n'}\ge\frac\mu2m_n`$. Then $`Q_n\le2^{t/2}`$ and $`Q_n𝔲_{n,j}\le2^{-0.7t}𝔲_{n',j}`$ in all cases (close/close, far/close, far/far). For $`i\in\Lambda_n\setminus\Lambda_{n'}`$ the three quotients by $`p_{n',i}`$ are $`2.1\langle i\rangle^{-M/2}`$, $`2^{(\mu-0.3)m_n}`$, $`2^{t/2-0.9t}`$. For spectators the quotient is $`2^{-0.9t}`$, for $`m`$ it is $`2^{-(1.2+2g)t}`$. Correct.

(b) *Second derivatives.* Let $`\varepsilon=2^{-2.448m_{n'}}`$. Only monomials which contain both modes contribute to $`\partial_i\partial_je_{n'}`$, and their sum is at most $`\min(𝔲_i,𝔲_j)\varepsilon`$. Cauchy's estimate gives $`C\varepsilon/\max(𝔲_i,𝔲_j)\le C\varepsilon/𝔲^-=C2^{-0.048m_{n'}}`$. (This is the reason for the minimum in the weights. From $`|e_{n'}|\le𝔲^+\varepsilon`$ alone one would get only $`C𝔲^+\varepsilon/(𝔲_i𝔲_j)`$, which is useless for small units.)

*Decay.* For two dynamic modes $`d_{ij}\le Y_{n'}=2^{3\cdot10^{-8}m_{n'}}`$, which costs almost nothing. If one mode is a spectator, the factor $`1/d_{ij}`$ comes from the weights. So the bound is $`2^{-0.047m_{n'}}/d_{ij}`$, and the sum over $`n'`$ is at most $`2\cdot2^{-0.047m_0}\le\frac14A^\kappa`$, because $`A^\kappa\ge2^{-0.0396m_0-0.12}`$.

*Mass.* $`\varepsilon/𝔲_*=2^{-1.2478m_{n'}}`$ and $`𝔲^+\varepsilon/𝔲_*^2=2^{-1.2476m_{n'}}`$, both below $`2^{-1.2m_{n'}}`$ with room for $`CY_{n'}`$.

*(6.7).* The three contributions are $`C2^{2.352m_{n'}}`$, $`C2^{0.852m_{n'}+1.5m_n}`$, $`C(f)Y_n^2`$, all much smaller than $`2^{2.4m_n}`$ after summation over $`n'<n`$.

*Sums over all modes* converge uniformly in $`N`$: they contain $`\langle h\rangle^{-2}`$, or run over $`\Lambda_n`$ with $`\#\Lambda_n\le3Y_n`$.

### 2.3 Section 6.3 (questions (c))

*(6.8):* $`\log_2(K_{n+1}/𝗐_n)\le(0.99m_0-0.4895m_n+4)/M\le(m_0+4)/M`$, and $`A^{\kappa/2}\le2^{-0.0198m_0}`$. Correct.

*Lemma 6.3(a), size of the box against the divisor.* The derivative (6.9) is bounded by $`C(f)`$, and $`\sum_ib_{n+1,i}\le C2^{-(1-1.1/M)m_{n+1}}`$. So $`k\cdot\Omega^{(n)}`$ varies on $`B_{n+1}`$ by at most $`2^{-(1-2/M)m_{n+1}+C}`$. This is much smaller than $`\chi_{n+1}=2^{-(1-\mu/8)m_{n+1}}`$, because $`\mu/8=1.25\cdot10^{-4}\gg2/M`$. So the lower bound at the centre holds on the whole box.

*(b), all points of the domain.* The hypotheses of Lemma 4.4(b) hold with $`D=(|b|+1)K_{n+1}`$:

* $`j\in\Lambda_n`$: $`|\partial_jg_k|\le|b||k_j|+A^\kappa|k|\le D`$;
* $`i\in S_n`$: the diagonal term is absent, $`d_{hi}=\langle i\rangle`$, so $`|\partial_{s_i}g_k|\le D/\langle i\rangle`$; the second derivatives are (6.7);
* the passage from the point $`J^{(n)}(v)`$ to the point of Lemma 4.4 (far actions $`0`$, arbitrary $`s,m`$) costs $`CD2^{-1.2m_n}\le\frac14\chi_{n+1}`$;
* $`3Y_ne^{0.2}2^{-2.5\cdot10^{-5}m_n}\le\frac12`$, and $`CY_n2^{-0.119m_n}\le(\frac12\chi_{n+1})^s`$, where the right side is about $`2^{-0.1001m_n}`$.

The result is $`2\cdot2^{0.1}\chi_{n+1}^{-s}\le4\chi_{n+1}^{-s}`$. *Powers of $`1/\chi`$:* only one (to the power $`s`$) is lost, because the domain in the actions has size $`\approx2^{-1.2m_n}`$, much smaller than $`\chi_{n+1}/D`$.

*(c)* $`|k\cdot\Omega^{(n)}-D(k)|\le A^\kappa K_{n+1}/𝗐_n\le\frac12`$, and $`D(k)`$ is a non-zero integer.

*(6.10).* The sign is right for the bracket of Section 2.1 (checked by hand and numerically). $`F_n`$ is real, since $`𝒩(B_{n+1})=-𝒩(B_{n+1})`$. It does not depend on $`v\in B_{n+1}`$.

*(6.11).* $`s(1-\frac\mu8)m_{n+1}\le0.1000875m_n+0.1`$, so $`4\chi_{n+1}^{-s}r_n\le2^{2.1-0.0724125m_n}\le2^{-0.0724m_n}`$.

*Loss of analyticity:* $`32\delta_n=2^{-n-2}`$ per step, $`\frac12`$ in total. The flow uses $`4\delta_n`$, Lemma 8.1 the remaining $`28\delta_n`$. The terms of $`R_n`$ with $`|k|>K_{n+1}`$ are not transformed, so for them the whole $`32\delta_n`$ is available.

### 2.4 Section 6.4 (questions (d))

*Quadratic error.* The identity for $`H_{n+1}`$ is correct. In (6.12) $`0.0724+0.1725=0.2449>0.2448`$, and $`3C\delta_n^{-2}\le\Upsilon_n=2^{10^{-5}m_n}`$. A second derivation is in Section 3.1.

*Weak terms.* $`W_n`$ enters $`E_n`$ only through $`\{W_n,F_n\}`$, with the smaller factor $`2^{-0.1752m_n}`$.

*The pieces $`V^{(l)}`$, $`l>n`$.* In $`𝔖_{n,l}`$ Lemma 5.2(a) gives $`\langle F_n\rangle^\flat\le2^{-0.0723m_n}`$, with constants that do not depend on $`l`$, and Lemma 4.3(b) gives the factor $`1+2^{-0.07m_n}`$. The product over all $`n`$ is at most $`2`$. The indices of $`F_n`$ are supported in $`\Lambda_n\subset\Lambda_{l-1}`$, so the part of an index outside $`\Lambda_{l-1}`$ does not change and is not $`0`$. For $`l=n+1`$: $`2\cdot2^{-0.239m_{n+1}}\le2^{-0.2385m_{n+1}}`$.

*Change of the system.* Lemma 5.1 applies because of (6.1) for $`n'=n`$; it costs $`2^{0.28\Delta_n}`$. In Section 6 it is used only for $`r_{n+1}<\infty`$; the size of $`r_{n+1}`$ is the subject of Section 8.

### 2.5 Section 6.5 (questions (e))

*Polar system.* Lemma 5.3 costs $`2^{2sgm_n}=2^{2\cdot10^{-5}m_n}`$, and $`0.0724-0.00002-0.00001>0.0723`$. The very small units $`\frac1{50}a_h`$ of the far modes are paid for by a second letter of comparable frequency, which exists by conservation of momentum. Therefore the bound in (6.1) is relative to $`a_h`$ for every $`h`$; (1.4) needs this.

*(6.15).* I re-derived all five estimates; they are correct. For $`w_i^\theta`$, $`i\in S_n`$, see remark 3 in Section 6.

*Entries of $`\Delta`$.* All five groups are correct. For $`h\in S_n`$, $`l\in\Lambda_n`$ the inequalities $`𝔲_l\ge𝔲_h`$, $`𝔲_n^{\rm a-}\ge𝔲_h\langle h\rangle/Y_n`$ follow from $`a_h/a_l\le(Y_n/\langle h\rangle)^M`$ for far $`l`$, and from $`AY_n^{1-M}\ll2^{-2.4m_n}`$ for close $`l`$ and for $`𝔲_n^-`$.

*(6.2) for $`n+1`$.* The sums over $`l`$ converge uniformly in $`N`$, because $`|𝐗_iJ_l-\delta_{il}|`$ contains $`\langle l\rangle^{-2}`$. (The factor $`\log N`$ of item 12 in the list of changes concerns Section 9.1 only and does not appear here.) At the end $`CY_n^42^{2gm_n}\varepsilon'\le2^{-0.7m_n}`$, since $`0.72-0.0002-1.2\cdot10^{-7}-10^{-5}>0.7`$.

*Is the point in the domain of all later transformations?* Yes. By (5.7), (5.8) it has in every $`𝔖_n`$ the coordinates $`y_j=0`$ (close), $`|z_j|^2\le2.1\cdot2^{-gm_n}`$ (far), $`s_i\le\frac12p_{n,i}`$ (spectators), $`m=𝗆(v)`$, with real angles. So it lies in $`D_0`$.

*Remark on $`\theta_*`$.* $`C𝔲_n^+\varepsilon/𝔲_{n,*}=C2^{(2g-0.72)m_n}\le2^{-0.7m_n}`$. Correct.

### 2.6 Lemma 7.1 (questions (f))

*(7.1)* follows from $`\sum_j\langle j\rangle^{-1/2}/\max(\langle i'\rangle,\langle j\rangle)\le C\langle i'\rangle^{-1/2}`$, $`\sum_j\langle j\rangle^{-3/2}<\infty`$, and $`\langle j\rangle\ge𝗐_n`$ for $`j\notin𝒜_n`$.

*Choice of $`i,i'`$.* The three cases cover everything, also the case that all active modes belong to $`\mathrm{supp}\,k`$.

1. $`𝒜_n\neℤ_N`$, $`𝗐_n\ge32K_{n+1}`$. There are $`2\lfloor\frac12𝗐_n\rfloor\ge32K_{n+1}-1>K_{n+1}`$ active modes with $`\langle j\rangle\ge\frac12𝗐_n`$. So one of them has $`k_{i'}=0`$.
2. $`𝒜_n=ℤ_N`$. Here, and only here, $`\sum k_j=0`$ is needed for the choice of $`i'`$. If no admissible $`i'`$ exists, then $`k_j>\frac12k_i`$ for all $`\langle j\rangle\ge\frac1{100}\langle i\rangle`$. For $`\langle i\rangle\le100`$ these are all modes, a contradiction. For $`\langle i\rangle>100`$ their sum is at least $`0.98k_i\langle i\rangle`$, and the other modes contribute at most $`0.7k_i\langle i\rangle`$, a contradiction. I checked the counts.
3. $`𝒜_n\neℤ_N`$, $`𝗐_n<32K_{n+1}`$. Then $`m_n\le2.03m_0+11M`$ and $`A^\kappa K_{n+1}\le A^{\kappa/2}`$. The single direction $`e_i`$ suffices, because the mass terms are $`O(A^{\kappa/2})`$.

*The mass cancels* in the direction $`e_i-e_{i'}`$: $`𝐗_*`$ and $`\partial_m`$ occur with the same coefficient in every $`\frac d{dv_i}`$.

*The derivative* is $`-b(k_i-k_{i'})`$ up to $`C(f)A^\kappa(|k_i|+|k_{i'}|+K_{n+1}/𝗐_n)`$. As $`|k_i-k_{i'}|`$ is at least $`\frac12|k_i|`$, $`|k_{i'}|`$ and $`\frac12`$, the error is absorbed for large $`m_0`$, and the derivative is at least $`\frac14|b|`$.

*The measure.* The interval has length at most $`8\chi/|b|`$. In the coordinates $`(v_i,v_i+v_{i'})`$ (Jacobian $`1`$) the factor is $`\frac12(b_{n,i}^{-1}+b_{n,i'}^{-1})\le2\cdot2^{m_n}`$, because $`i,i'`$ are active. Result $`\frac{16}{|b|}2^{m_n}\chi`$. In case (3) it is $`\frac8{|b|}2^{m_n}\chi`$.

*Independence.* The lemma uses only that $`v`$ is uniformly distributed in the product box $`B_n`$, given $`B_n`$. All earlier decisions are functions of the box and of the fixed angles, so $`\Omega^{(n)}`$ is one smooth function on $`B_n`$. Nothing else is used.

*Union over $`k`$ and over boxes.* There is no union bound. Proposition 8.2 uses the lemma for each $`k`$ with the weight $`[\![R_{n,k}]\!]_{n,\sigma_n}`$, which is constant on $`B_n`$, and the weights add up to $`r_n`$. This is linearity of the expectation. Every resonant $`k`$ has an active mode by Lemma 6.3(c), so the lemma applies. The conditional probability is at most $`\frac{32}{|b|}2^{m_n}\chi_{n+1}\le2^{C-0.874875\Delta_n}`$, which beats the loss $`2^{0.28\Delta_n}`$.

### 2.7 Lemma 7.2

*Case 1.* As $`k_{i'}=0`$, the error of $`\partial_\sharp(k\cdot\Omega^{(n)})`$ is $`C(f)A^\kappa|k_i|`$, and $`|p||\partial_\sharp\Omega_*^{(n)}|\le CA^{3\kappa/2}|k_i|`$. *Case 2.* $`\partial_\sharp\Omega_*^{(n)}=2b+O(A^\kappa)`$, $`|p|\ge1`$, and the other part is at most $`C(f)A^{\kappa/2}|p|`$. Both correct. In Section 10.2 the lemma is applied with $`i'=L_\iota`$; this mode is active, lies in $`ℤ_N`$ and not in $`\mathrm{supp}\,k`$, so the hypotheses hold there.

### 2.8 Constants (questions (g))

*Order of the choices:* $`f`$, then $`\rho_0(f),C_0(f)`$; then the fixed numbers $`q,\mu,g,s,\kappa`$ and $`M\ge10^{15}`$; then $`m_*(f,M)`$. No constant is used before it is chosen. None depends on $`N`$, $`\vartheta`$, $`v`$ or $`n`$.

*One lower bound for $`m_0`$ serves all generations.* Every smallness condition has the form $`C_1(\log_2C_1+n+\log_2m_n)\le c\,m_n`$, or $`C_1\le c\,\Delta_n`$, with fixed $`C_1(f,M)`$ and $`c>0`$. Since $`m_n\ge(1+n\mu)m_0`$ and $`\Delta_n\ge\mu m_0`$, we have $`n/m_n\le1/(\mu m_0)`$ and $`\log_2m_n/m_n\le\log_2m_0/m_0`$. So one condition on $`m_0`$ is enough. Constants do not pile up: (6.3), (6.4), (6.12) are proved anew at each $`n`$, and (6.5) contains a convergent product.

### 2.9 Gaussian data (Section 13.3)

* (13.6): $`0.99+0.99\cdot10^{-5}+1.1/M<0.99002`$ and $`0.99-0.99\cdot10^{-5}-3.003\cdot10^{-9}>0.98999`$.
* Lemma 5.3 with $`s(2g+3\epsilon)=2.3\cdot10^{-5}`$: $`0.0724-0.000023-0.00001>0.0723`$.
* (13.7): for far $`l`$ $`𝔲_h\langle h\rangle^2/𝔲_l\le A^{-2\epsilon}\langle h\rangle^{2.1-M}\langle l\rangle^{M+1.1}\le A^{-2\epsilon}Y_n^{3.2}`$.
* End of 6.5: $`0.72-0.0002-2\cdot10^{-5}-2.4\cdot10^{-7}-10^{-5}>0.7`$.
* Section 7 uses only $`𝒜_n`$ (defined with $`\bar a_j`$, so an interval), $`𝗐_n`$, (5.6), (6.2), (6.6). It does not change.

All correct.

## 3. Second derivations

### 3.1 The new error (6.12)

*Exact formula.* Let $`G_t=(R_n-Y_{(n)}+W_n)+tY_{(n)}`$. Then

```math
E_n=\int_0^1\{G_t,F_n\}\circ\varphi^t\,dt . \qquad(A1)
```

Indeed $`(R_n+W_n)\circ\Phi_n-(R_n+W_n)=\int_0^1\{R_n+W_n,F_n\}\circ\varphi^tdt`$ and $`\int_0^1(Y_{(n)}\circ\varphi^t-Y_{(n)})dt=\int_0^1(1-\tau)\{Y_{(n)},F_n\}\circ\varphi^\tau d\tau`$.

*Bracket.* For $`0<\delta\le1`$

```math
[\![\{G,F\}]\!]_\sigma\le(4/\delta)^2\,[\![G]\!]_{\sigma+\delta}\,[\![F]\!]_{\sigma+\delta}. \qquad(A2)
```

*Proof.* The bracket of two monomials $`𝔪,𝔪'`$ is a sum over the modes $`h`$ in both supports. Each term is a monomial with index $`\kappa(𝔪)+\kappa(𝔪')`$, degree $`\le|𝔪|+|𝔪'|`$, support in $`\mathrm{supp}\,𝔪\cup\,\mathrm{supp}\,𝔪'`$, and coefficient $`c_h/𝔲_h`$ with $`|c_h|\le|𝔪|_h|𝔪'|_h`$, where $`|𝔪|_h`$ is the number of letters of the mode $`h`$. The shift $`s\mapsto s+\varepsilon_1𝐞_i+\varepsilon_2𝐞_j`$ of the spectators commutes with the bracket. For this $`h`$ the first line of (4.2) says $`1/(𝔲_h\,\omega_\iota(A\cup A',e\cup e'))\le1/(\omega_\iota(A,e)\,\omega_\iota(A',e'))`$. As $`x^s\le x`$ for integers $`x\ge0`$, $`\sum_h(|𝔪|_h|𝔪'|_h)^s\le|𝔪||𝔪'|\le(4/\delta)^2e^{s\delta(|𝔪|+|𝔪'|)}`$ by (4.5). ∎

*Conclusion.* The indices of $`R_n-Y_{(n)}`$ and of $`Y_{(n)}`$ are disjoint, so their quasi-norms add up to $`r_n`$. By Lemma 4.3(a) the flow is $`T_{w(t)}`$; by Lemma 4.1 the composition costs a factor $`2`$ and one $`\delta_n`$; the powers of $`t`$ are included in the quasi-norms. Hence

```math
[\![E_n]\!]_{n,\sigma_n-4\delta_n}\le32\,\delta_n^{-2}\,[\![F_n]\!]_{n,\sigma_n}\bigl(r_n+[\![W_n]\!]_{n,\sigma_n}\bigr)\le2^{-(0.0724+0.1725)m_n+2n+20}\le2^{-0.2448m_n}.
```

This is the bound of the text, obtained without the second assertion of Lemma 4.3. (A Lie series $`\sum\frac1{r!}\mathrm{ad}_F^r`$ could not be summed with (A2) alone, because $`(r!)^{-s}`$ does not compensate $`r^{2r}`$. The author's way through the displacement $`w`$ and the recursion in powers of $`t`$ avoids this, and it is correct.)

*Why this error is small enough.* (i) $`2^{-2.448m_n}\ll𝔲_n^-`$, so the second derivatives of $`e_n`$ are at most $`2^{-0.047m_n}/d_{ij}`$. (ii) $`2^{0.28\Delta_n-0.2448m_n}\le2^{-0.2m_{n+1}}`$ for the strong part. (iii) Lemma 8.1 for the weak part.

### 3.2 Lemma 7.1 with $`\ell^2`$ directions

Let $`a=k|_{𝒜_n}\ne0`$. There are three situations.

* (α) $`𝒜_n=ℤ_N`$. Let $`\xi=a=k`$; then $`\sum\xi_i=0`$.
* (β) $`𝒜_n\neℤ_N`$, $`𝗐_n<32K_{n+1}`$. Let $`\xi=a`$.
* (γ) $`𝒜_n\neℤ_N`$, $`𝗐_n\ge32K_{n+1}`$. Let $`\xi=a-\frac{\sum a_j}{\#𝒜_n}𝟏_{𝒜_n}`$; then $`\sum\xi_i=0`$. Since $`\#\mathrm{supp}\,a\le K_{n+1}\le\frac12\#𝒜_n`$, we have $`\|\xi\|_2^2=\|a\|_2^2-\frac{(\sum a_j)^2}{\#𝒜_n}\ge\frac12\|a\|_2^2`$.

In all situations $`a\cdot\xi=\|\xi\|_2^2`$. As $`a`$ is an integer vector, $`\|a\|_1\le\|a\|_2^2`$, hence $`\|\xi\|_1\le2\|a\|_1\le4\|\xi\|_2^2`$.

Let $`\partial_\xi=\sum_i\xi_i\frac d{dv_i}`$. The main term of $`\partial_\xi(k\cdot\Omega^{(n)})`$ is $`-b\,a\cdot\xi=-b\|\xi\|_2^2`$. The errors are as follows.

* *Mass terms.* In (α), (γ) they cancel. In (β) they are at most $`\|a\|_1C(f)A^\kappa K_{n+1}\le C(f)A^{\kappa/2}\|\xi\|_2^2`$.
* *Second derivatives, $`j\in𝒜_n`$.* By Schur's test with the weight $`\langle j\rangle^{-1/2}`$ the kernel $`1/\max(\langle i\rangle,\langle j\rangle)`$ is bounded in $`\ell^2(ℤ)`$. So the error is at most $`CA^\kappa\|a\|_2\|\xi\|_2`$.
* *Second derivatives, $`j\notin𝒜_n`$.* At most $`A^\kappa\frac{K_{n+1}}{𝗐_n}\|\xi\|_1\le4A^{\kappa/2}\|\xi\|_2^2`$, by (6.8).
* *Terms with $`\eta_n`$.* At most $`C(f)\eta_n\|\xi\|_2(\|a\|_2+K_{n+1}/𝗐_n)`$.

Hence $`|\partial_\xi(k\cdot\Omega^{(n)})|\ge\frac12|b|\|\xi\|_2^2`$ on $`B_n`$ for large $`m_0`$.

*Measure.* A set which meets every line $`v+\tau\xi`$ in a $`\tau`$-interval of length $`\le\ell`$ has in $`B_n`$ at most the relative measure $`\ell\sum_i|\xi_i|/(2b_{n,i})\le\ell\,2^{m_n}\|\xi\|_1`$. (The projection of a box along $`\xi`$ is covered by its faces.) With $`\ell=4\chi/(|b|\|\xi\|_2^2)`$ we get

```math
ℙ\le\frac4{|b|}2^{m_n}\chi\,\frac{\|\xi\|_1}{\|\xi\|_2^2}\le\frac{16}{|b|}2^{m_n}\chi. \qquad∎
```

This proof needs no maximal mode $`i`$, no search for $`i'`$ and no counting. It gives the constant of the text.

### 3.3 Lemma 7.2 in the same way

Let $`p=\sum k_j`$, $`G=k\cdot\Omega^{(n)}+p\Omega_*^{(n)}`$ and $`\xi=k-2p\,e_{i'}`$, so $`\sum\xi_i=-p`$. The main term of $`\partial_\xi G`$ is $`-b\|k\|_2^2-2bp^2`$; both parts have the same sign. All errors are at most $`C(f)A^\kappa(\|k\|_2^2+p^2)`$, and $`\|\xi\|_1\le\|k\|_2^2+2p^2`$. So the probability is at most $`\frac4{|b|}2^{m_n}\chi`$. No distinction of cases is needed, and the assumption $`\langle i'\rangle\ge\max\langle j\rangle`$ is not used. ∎

## 4. Questions (h): four resonant indices with explicit numbers

$`M=10^{15}`$, $`m_0=10^{28}`$, $`\log_2A=-0.99m_0-2.5`$, $`b=1`$. Script `walkthrough_h.py`, exact rational exponents. *Size* means: coefficient of the monomial in the letters of $`𝔖_n`$, divided by the smallest unit of its support. The power $`s=\frac1{10}`$ of the size enters $`r_n`$ and $`[\![W_n]\!]`$. All four indices have $`\sum k_j=\sum jk_j=\sum j^2k_j=0`$.

**(L) Low modes $`\{0,4,5\,|\,1,2,6\}`$** (sum $`9`$, sum of squares $`41`$).

* $`n=0`$. No mode is active and $`D(k)=0`$: the term is weak and lies in $`W_0`$. Size $`2^{-1.7698m_0}`$; allowed $`2^{-1.752m_0}`$.
* $`n=1`$. All modes $`\langle j\rangle\le2^{9.9\cdot10^9}`$ are active. The term is strong and enters $`R_1`$ by (6.14). Size $`2^{-1.76683m_1}`$; good means $`2^{-1.725m_1}`$. The divisor is $`\approx-b(v_0-v_1)`$, typically $`2^{-0.98901m_1}`$, against $`\chi_2=2^{-1.000875m_1}`$. Here $`𝗐_1<32K_2\approx2^{5.01\cdot10^{12}}`$, so this is case (3) of Lemma 7.1 with $`i=6`$ and derivative $`-bk_6=b`$.
* If it is not resonant, it is removed at $`n=1`$. Its part of $`F_1`$ has size $`2^{-0.7778m_1}`$ (allowed $`2^{-0.724m_1}`$), its contribution to $`E_1`$ has size $`2^{-2.5447m_1}`$ (allowed $`2^{-2.448m_1}`$).
* If it is resonant, it stays in $`R_2,R_3,\dots`$ with the size $`2^{-2.97m_0+1.2002m_n}`$. It violates the good bound at $`n=16`$. The probability that it is still resonant then is about $`2^{-0.026m_0}`$, much smaller than $`A^{0.002}\approx2^{-0.002m_0}`$. In each step Lemma 7.1 gives the conditional probability $`2^{5-0.874875\Delta_n}`$, while the quasi-norm grows by at most $`2^{0.28\Delta_n}`$.

**(H1) High modes only $`\{L,L+4,L+5\,|\,L+1,L+2,L+6\}`$**, $`\log_2L=\log_2Y_1-1\approx3\cdot10^{20}`$.

* It belongs to $`V^{(1)}`$. Six letters $`2^{-1.2m_1}`$ give the coefficient $`2^{-7.2m_1}`$ and the flat size $`2^{-4.8m_1}`$ (allowed $`2^{-2.39m_1}`$). By (6.13), (6.14) it joins $`W_1`$.
* $`1\le n\le17236`$: weak. The modes are far up to $`n=17043`$, with size $`2^{-4.8m_n}`$ while $`m_n\le2.5m_1`$, and $`2^{-2.4m_n-6m_1}`$ afterwards. From $`n=17044`$ on they are close. At $`n=17236`$ the size is $`2^{-1.7709m_n}`$ (allowed $`2^{-1.752m_n}`$); this is the last weak generation and the tightest one.
* $`n=17237`$, $`m_n\approx3.03\cdot10^7m_1`$: the modes become active and the term strong. Size $`2^{-1.76793m_n}`$, below the good bound. Now $`𝗐_n\ge32K_{n+1}`$: case (1) with $`i=L+6`$ and for example $`i'=L+3`$, derivative $`\pm b`$. $`|b|a_L=2^{-0.98938m_n}`$ against $`\chi_{n+1}=2^{-1.000875m_n}`$. If not resonant, its part of $`F_n`$ has size $`2^{-0.7786m_n}`$.
* The value of $`k\cdot\Omega^{(n)}`$ may be dominated by shifts of size up to $`A^{1+\kappa}/L`$ that come from the low modes. This does no harm, because Lemma 7.1 uses only the derivatives in $`v_i`$ and $`v_{i'}`$.
* If it stays resonant, it violates the good bound at $`n=17252`$, with probability about $`2^{-0.025m_n}`$.

**(H2) High, medium, low $`\{h,x+1,-x\,|\,h+1,0,0\}`$**, $`h=x^2+x`$, $`\log_2h=\log_2Y_1-1`$. It is strong at $`n=1`$, because the mode $`0`$ is active. Size $`2^{-3.389m_1}`$. The divisor is $`\approx2bv_0`$, at least $`\frac12|b|A`$ in absolute value. So it is never resonant and is removed at $`n=1`$.

**(H3) Four high modes and a low difference $`\{h,\frac{h+3}2,0\,|\,h+1,\frac{h-1}2,1\}`$**, $`h`$ odd. Such an index exists for every odd $`h`$, and all of them have the same divisor $`\approx-b(v_0-v_1)`$. For $`N\to\infty`$ these are infinitely many conditions on one divisor. So the scheme must tolerate smaller and smaller divisors for larger $`h`$. It does.

* An index which enters at $`l=1`$ has size $`2^{-3.389m_1}`$. If it stays resonant, its size is $`2^{-1.2m_n-3m_1-0.99m_0}`$ (once $`m_n\ge2.5m_1`$). It violates the good bound only at $`m_n\approx7.6m_1`$. This needs $`|v_0-v_1|\lesssim2^{-7.6m_1}`$, which has probability $`2^{-6.6m_0}`$.
* An index which enters at generation $`l`$ survives long enough only with probability about $`2^{-5.7m_l-0.9m_0}`$, and there are at most $`Y_l=2^{3\cdot10^{-8}m_l}`$ of them. The sum converges. The first-moment argument of Proposition 8.2 takes this into account automatically.

All numbers agree with the bounds in the text.

## 5. Exact and numerical checks (evidence only, not used in any proof)

The six scripts and their outputs are in `checks/nls-circle-audit-3`. I ran each of them twice, with identical output.

1. `check_exponents.py`: 61 inequalities between exponents from Sections 5–8, in exact rational arithmetic, with the true integers $`m_{n+1}=\lceil(1+\mu)m_n\rceil`$, $`m_0=10^{28}`$, and factors $`(C_12^nm_n)^{C_1}`$ with $`C_1=40M`$; all $`n\le3000`$, then every 97th up to $`60000`$. No failure. Examples of margins (in the exponent, divided by $`m_n`$): $`7\cdot10^{-6}`$ in (5.2), $`1.25\cdot10^{-5}`$ in (6.11), $`9\cdot10^{-5}`$ in (6.12), $`4.9\cdot10^{-6}`$ in the factor $`2^{-0.59\Delta_n}`$ of Proposition 8.2. They are small, but bounded below uniformly in $`n`$, so constants are absorbed for large $`m_0`$.
2. `test_one_step.py` (40 digits): one step for the resonant sextet (L) with a perturbed Hessian. $`\{h,F\}=-R`$. For $`R\sim\epsilon^3`$ the new error is $`O(\epsilon^4)`$, i.e. quadratic with one divisor $`\sim\epsilon`$. For small $`\epsilon`$ it agrees with (A1) to 11 digits.
3. `test_lemma71.py`: the rule for $`i,i'`$ on all $`1576`$ vectors with $`\sum k_j=0`$ for $`N=1`$ ($`|k_j|\le6`$) and $`N=2`$ ($`|k_j|\le3`$), and on $`2849`$ random and adversarial vectors for $`N\le400`$ (full support, critical profile $`\langle j\rangle^{-1/2}`$, one-sided signs). An admissible $`i'`$ always exists. The error sum divided by $`|k_i-k_{i'}|`$ stays below $`100`$, without growth from $`N=100`$ to $`N=400`$. In the proofs of 3.2 and 3.3 the corresponding quotient stays below $`10`$.
4. `test_flow_quasinorm.py`: Lemma 4.3 and (A2) for random series with $`s=\frac1{10}`$ and three spectators. All ratios are far below the bounds.
5. `check_hessian_h6.py` (exact coefficients): for the truncated cubic equation the part of degree $`6`$ of the normal form with index $`0`$ satisfies $`\max_{i\ne j}d_{ij}|\partial_i\partial_jh_6|\le4.8`$ for $`N=4,8,16,32`$ and $`I_l=\langle l\rangle^{-2}`$. The maximum is attained at pairs with one mode $`\pm N`$, and $`\max d_{ij}^2|\partial_i\partial_jh_6|`$ grows like $`N`$. So (6.6) has the right form, and a better decay cannot be expected uniformly in $`N`$. The text uses none.

## 6. Editorial remarks (no effect on any statement or estimate)

1. *6.1, "(Its derivatives.)".* $`𝐗_i,𝐗_*`$ are used in $`(𝒮_n)`$ but defined only in 6.5. Suggested addition: "(the vectors $`𝐗_i=𝐗_i^{(n)}`$, $`𝐗_*=𝐗_*^{(n)}`$ are defined recursively in Section 6.5)".
2. *Proof of Lemma 6.3(b), before the displayed formula.* The comparison of the two points also uses the derivative in $`m`$. Suggested addition: "and $`|\partial_mg_k|\le A^\kappa K_{n+1}\le D`$ by (6.6)".
3. *6.5, before (6.15), "omit the components of $`w^\iota`$ with $`\varepsilon_1`$".* This is correct but very short. Suggested text: "Let $`\widetilde w=w+\varepsilon_2\partial_{s_j}w`$. In $`F_n^\iota\circ T_{\widetilde w}`$ the coefficient of $`\varepsilon_1`$ is $`(\partial_{s_i}F_n)\circ T_w`$, and the coefficient of $`\varepsilon_1\varepsilon_2`$ is $`\partial_{s_j}[(\partial_{s_i}F_n)\circ T_w]`$. The proof of Lemma 4.1 applies to $`\widetilde w`$, because omitting components makes the sums smaller."
4. *6.5, last item of the list for $`\Delta`$.* The bounds use $`𝔲_{n,h}^{\rm a}\le𝔲_n^+`$ for all $`h`$. This is true (for modes that are not close, $`a_h<2^{-(1.2+g)m_n}`$) and could be said.
5. *6.4, new system.* It is used without a word that the domain of $`𝔖_{n+1}`$ is contained in that of $`𝔖_n`$. Suggested addition: "By (i), (ii) in Lemma 4.5 the domain $`D_{\sigma_{n+1}}`$ of $`𝔖_{n+1}(B_{n+1})`$ is contained in the domain $`D_{\sigma_{n+1}}`$ of $`𝔖_n(B_{n+1})`$."
6. *Notation.* $`Y_{(n)}`$ is a function and $`Y_n`$ a number. $`𝒩`$ denotes the quadratic Hamiltonian, the set of new modes in Lemma 4.5 and the set of indices in (6.10). $`p`$ in Lemma 7.2 has nothing to do with $`p_{n,i}`$ or with $`p=4q`$.
7. *Not optimal, harmless.* In (6.12) $`r_n`$ can replace $`2r_n`$. At the end of 6.5 $`CY_n^3`$ can replace $`CY_n^4`$. In Lemma 7.2 the assumption $`\langle i'\rangle\ge\max\langle j\rangle`$ can be dropped (Section 3.3).

## 7. Outside my part

*Re-derived, no error found.* These are single passes; the other auditors are responsible for these parts.

* Input of Sections 6, 7: Lemmas 2.1, 2.2; Lemmas 3.1–3.4, Proposition 3.5, (3.7), Lemma 3.6; (4.2)–(4.5), Lemmas 4.1–4.6; (5.2)–(5.12), Lemmas 5.1–5.5.
* Use of Sections 6, 7: Lemma 8.1 (all cases; exponents $`-1.9676`$, $`-2.9576`$, $`-1.75383`$), (8.2), Proposition 8.2, Lemma 8.3; Lemmas 9.1–9.4, 9.6, Proposition 9.5(a); Lemmas 10.1, 10.2.

*Read, but not re-derived line by line:* Sections 0, 1, 3.7, Proposition 9.5(b)–(d), Section 10.3, Sections 11, 12, 13.1, 13.2, and Section 13.3 except for the points in 2.9. I noticed no error there.

*Not checked:* the statements about the literature.

*Changes from v0 to v1.* Items 9, 10, 11 concern sections on which my part depends. They are explanations and correct; for item 10, $`\langle j\rangle\le Y_{n+1}^{1/8}\le Y_n^{0.4}`$ holds, since $`\frac18(1+\mu)<0.4`$. I also checked items 6, 7, 8, 12, 16, 17, 18; they are correct. No change touches a statement or an estimate that Sections 6 and 7 use.
