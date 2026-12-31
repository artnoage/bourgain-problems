*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.md` (one file at that time), Sections 4 and 5; the other parts are the subject of the reports `AUDIT-NLS-INTERVAL-DIRICHLET-1.md`, `AUDIT-NLS-INTERVAL-DIRICHLET-2.md`, `AUDIT-NLS-INTERVAL-DIRICHLET-4.md`, `AUDIT-NLS-INTERVAL-DIRICHLET-5.md`, `AUDIT-NLS-INTERVAL-DIRICHLET-6.md`, `AUDIT-NLS-INTERVAL-DIRICHLET-7.md`. Findings 1 to 10 are carried out in the published version. [K] is the note on the circle, `NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md`. The programs are in `checks/nls-interval-dirichlet-audit-3`. sha256 of the original report: a53a67eec181ebf9018541faff55fa52713692eded0b84cbf7e6f146697bd84c.*

# Audit 3: Sections 4 and 5 (NLS on an interval with Dirichlet conditions)

This audit was made by an AI system.

**Object.** The audited version of `NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.md` (one file at that time) (268740 bytes, sha256 `6fcefa69a89b778c9c12810d0392d98e17a08640eff043142c1907d95088b5f3`, checked). Line numbers refer to this file. From Sections 2 and 3 I take as given (2.4), (2.5), (3.6), (3.16), Lemma 3.12, and that $`P'`$ has the order 6. Lemma 3.11 I derived again, because Lemma 5.4(c) rests on it.

## 1. Verdict

**Sections 4 and 5 as a whole: VALID.**

I derived every statement twice by hand, in two separate passes, and read both sections a third time against a list of the differences to [K]. I checked the numbers and the combinatorial statements with exact programs. At the end I read both sections once more and compared every statement of this report with the text. I found no mathematical error and no gap. No constant is used before it is chosen. No constant depends on $`N`$, the generation, the box or the angles, apart from the explicit factors $`\#\Lambda`$ in Lemma 4.4(b) and $`\#𝒩`$ in Lemma 4.5. The ten findings in Section 3 are editorial: none of them changes a formula or a constant, and none affects a later use.

| Item (line) | Verdict | Finding |
|---|---|---|
| 4.1: systems, directions, series, quasi-norms, (4.2)–(4.5) (531–585) | VALID | 7 |
| (4.6), Lemma 4.1 (599, 601) | VALID | |
| Lemma 4.2 (615) | VALID | |
| (4.7), Lemma 4.3(a), (b) (621, 627) | VALID | |
| Lemma 4.4(a), (b) (639) | VALID | 1 |
| Lemma 4.5 with its last statement, (4.8), (4.9) (655–679) | VALID | |
| (4.10), (4.11), Lemma 4.6(a), (b), (4.12) (681–711) | VALID | |
| 4.6: the sharp quasi-norms, Lemma 4.7(a), (b) (713–729) | VALID | |
| 5.1: the numbers, (5.1)–(5.3) (733–751) | VALID | |
| 5.2: modes and units, (5.4)–(5.6) (753–777) | VALID | 2 |
| 5.3: boxes, systems, the given point, (5.7), (5.9) (779–803) | VALID | 2, 5 |
| Lemma 5.1 (805) | VALID | 9 |
| 5.4: mixed systems, Lemma 5.2(a), (b) (811, 820) | VALID | 3, 10 |
| Polar coordinates, Lemma 5.3 (830, 836) | VALID | |
| 5.5: the two replacements, (5.10), (5.11) (840–860) | VALID | |
| Lemma 5.4(a), (b), (c) (862) | VALID | |
| Amplitudes, (5.12), (5.13) (876–882) | VALID | |
| Lemma 5.5 (884) | VALID | |
| Lemma 5.6(a), (b), (c), (d) (894) | VALID | 4, 6, 8 |
| **Sections 4 and 5 as a whole** | **VALID** | |

(5.8) is a hypothesis in Section 5. It is trivial for $`n=0`$ and is proved in 6.6. The two sections contain no proposition, theorem or corollary, and they quote no theorem from the literature. The verdict is conditional on (3.6) and (3.16), which other auditors check.

## 2. What is different from [K]

I audited the corresponding sections of [K]. The following points are new, and I treated each of them as unchecked.

| New | Result of the check |
|---|---|
| Two modes $`\pm j`$ with one action; spectators enter through $`s_i=\lvert u_i\rvert^2+\lvert u_{-i}\rvert^2`$ | (4.1) and the signs in (4.7) derived for one variable per $`n\inℤ`$. For a spectator $`i`$ the numbers $`s_i`$ and $`u_i\bar u_{-i}`$ are constant under the flow (4.7). |
| Directions $`\kappa`$ (quadruples), $`d_{\kappa j}=j^{-8}`$ | (4.3) holds for all pairs $`\iota`$ and all disjoint $`e,e'`$, also with empty $`A`$ or $`A'`$. |
| $`d_{ij}=\min\{\max(i,j),\lvert i-j\rvert^8\}`$ | Section 4 uses only $`d_\iota\le\langle\iota_1\rangle\langle\iota_2\rangle`$ and (4.12). The term $`\lvert i-j\rvert^8`$ is necessary, see 4(a). |
| Larger constants in Lemmas 4.4 and 4.5 (sums of two letters) | See 4(b), 4(c). |
| (4.12) in Lemma 4.6(a) | It is exactly what the cases $`e=\{1\},\{2\}`$ with a new mode $`h`$ need, also for $`\iota_1=\kappa`$. |
| Lemma 4.7 | Derived from the beginning; no counterpart in [K]. |
| Units with 1.01, 1.6, 0.1; the functions $`S_*,S_V,S_E`$; $`n_2`$; $`𝒜_n'`$ | Section 5 below. |
| First and second replacement, true and mirrored pairs, Lemma 5.4, last line of Lemma 5.5 | Section 6 below and 4(f). |
| Lemma 5.6(b) for $`\lvert\kappa\rvert=4`$, and 5.6(d) | Section 8 below and 4(f). |

## 3. Findings

All are cosmetic: none affects the validity of a statement. Findings 1–6 should be corrected, 7–10 are optional. Findings 6 and 8 are new. The others concern places with a counterpart in [K]: findings 1, 2, 3, 4, 5, 7, 9, 10 correspond to findings 1, 2, 3, 6, 7, 4, 9, 8 of my report on [K], `AUDIT-NLS-CIRCLE-2.md`.

1. **Proof of Lemma 4.4(b) (651).** "$`g_0=g(2J(v),s,m)\in𝒜`$" does not follow from the hypotheses, because nothing is assumed about the size of $`g`$ as a function of $`v`$ and $`m`$. Only $`1/g_0\in𝒜`$ and $`g_a/g_0\in𝒜`$ are used, and both are true. The proof also uses without a word that $`D_\sigma\subset𝒫_Q(v)`$. This follows from the hypothesis: $`\#\Lambda\ge2`$, so $`Q\ge10^5\,(2\#\Lambda)^{10}>10^{11}`$.
   *Suggested text:* "Let $`g_0=g(2J(v),s,m)`$; by assumption $`1/g_0\in𝒜`$ and $`\|1/g_0\|\le1/\chi`$. By the assumption on $`Q`$ we have $`e^2<Q`$, so the points of $`D_\sigma`$ belong to $`𝒫_Q(v)`$."

2. **5.2 and (5.7) (775–777, 789).** "$`m_0`$ large" is not said in 5.2, but the proof of (5.6) and the inclusion $`𝒜_n\subset𝒜_n'`$ ($`m_n\ge100`$) use it. The proof of (5.6) bounds $`a_i/p_{n',i}`$, but does not mention this part again in the sum. (The assertion (5.6) is true for every $`m_0`$: if the sum is not empty, then $`Y_n\ge2`$, so $`m_n\ge q/3`$, and $`2^{-4.97\cdot10^{-6}m_n}\le2^{-165}`$.)
   *Suggested text:* at the beginning of 5.2 "$`m_0`$ is assumed to be large", and in the proof of (5.6) "the part with $`a_i`$ contributes at most $`C\sum_{i\ge2}i^{-Ms/2}`$, which is negligible".

3. **Lemma 5.2 and the definition before it (813, 820).** $`𝔖_{n'}(B)`$ and $`𝔖_{n',l}(B)`$ are systems only if (5.8) holds on $`B_{n'}`$ (it gives $`J_j\ge8𝔲_j`$). Lemmas 5.1 and 5.3 say this, Lemma 5.2 does not.
   *Suggested text:* "Let $`m_0`$ be large, $`0\le n'\le l`$, let (5.8) hold for $`J^{(n')}`$ on $`B_{n'}`$, and $`B\subset B_{n'}`$."

4. **Proof of Lemma 5.6 (904).** The factors $`r^{C(q)}`$ cannot be absorbed by (5.2), since $`r`$ is not bounded. They are absorbed by (5.12): every unused letter gives a factor $`A^{1/50}`$, and $`\sum_rr^{C(q)}A^{(r-6)/50}\le C(q)`$.
   *Suggested text:* "… are allowed, by (5.12) and (5.2)."

5. **5.3 (791).** The $`\sigma`$-algebra $`𝔉_n`$ is never used; 8.3 conditions on the box $`B_n`$ directly. It can be deleted.

6. **Convention in 6.1 (948), for Lemma 5.6(d).** "All their monomials satisfy (2.5)" is not true for $`V^{(l)*}`$ and its transforms in Lemma 6.2, because there mirrored pairs have been replaced by $`-\frac12s_i`$. This does no harm: only Lemmas 4.7(a), 5.2(b) and 5.6(d) are applied to these functions, and they do not need (2.5). Lemma 5.2(a), which needs it, is applied to $`F_{n'}`$ only.
   *Suggested text:* add "(except for $`V^{(l)*}`$ in Lemma 5.6(d) and its transforms in the proof of Lemma 6.2, where (2.5) is not needed)".

7. **4.1 (545, 585), optional.** $`D_\sigma`$ is defined for all $`\sigma\ge0`$, but $`(J_j+𝔲_jy_j)^{1/2}`$ is certain to be holomorphic on it only for $`e^\sigma<8`$. Where this matters, only $`\sigma\le1`$ occurs. One could add "($`\sigma\le1`$ in all applications)". Two immediate facts are used without being said: a function determines the coefficients of its series if the quasi-norm is finite, and the quasi-norms are countably subadditive.

8. **Lemma 5.6(c) (926), optional.** This is the tightest place of the section: the reserve covers the factor $`\Upsilon_l`$ twice, but not three times. The proof uses it once. One could say so.

9. **Lemma 5.1 (805), optional.** The product of the factors $`2^{0.17\Delta_n}`$ over all $`n`$ is not bounded. The text does not claim this, but a reader may expect it. One could add: "This loss is compensated in Section 8.3 by the probability of a resonance."

10. **5.4 and 6.5 (811, 1116), optional.** The flow of $`F_n`$ is used in $`𝔖_n`$ and in $`𝔖_{n,l}`$. One sentence could say that for $`\sigma\le1`$ the domain $`D_\sigma`$ of $`𝔖_{n,l}`$ is contained in that of $`𝔖_n`$, so that both flows are the same map. (The units do not increase, and $`e^2`$ times the unit of a new mode $`i`$ is much smaller than $`p_{n,i}`$, by (ii) of Lemma 4.5.)

## 4. Seven groups of questions

**(a) Section 4.1.**

* *Where $`\partial_i`$ and $`\partial_\kappa`$ act.* Monomials contain only letters of dynamic modes. The spectators occur only in the coefficients $`G_{𝔪}(v;s,m)`$. A quadruple is a direction only if $`\mathrm{supp}\,\kappa\subset S`$, so $`\partial_\kappa`$ is the derivative of the coefficients in the direction of a fixed real vector. The modes of $`\kappa`$ never belong to $`\mathrm{supp}\,𝔪`$. If a coefficient does not depend on $`s_j`$, then its derivative $`\partial_{s_j}`$ is $`0`$. The substitution $`s\mapsto s+\varepsilon_1𝐞_{\iota_1}+\varepsilon_2𝐞_{\iota_2}`$ is a homomorphism of rings, also for $`\iota_1=\iota_2`$, where the $`\varepsilon_1\varepsilon_2`$-term is the second derivative. So $`\partial_\kappa`$ is well defined on series and obeys the product and the chain rule.
* *Actions of dynamic (close and far) modes.* The quasi-norm contains no derivatives with respect to them. They are taken later by Cauchy's estimate, at the price $`1/𝔲_j`$ (Section 6.3). If one mode of $`\kappa`$ becomes dynamic, $`\kappa`$ is no longer a direction. Lemma 4.5 needs only that every direction of the new system is a direction of the old one, and this is true because $`\widetilde S\subset S`$.
* *Finite norm.* For fixed $`N`$ every polynomial in the letters, the $`s_i`$ and $`m`$ has a finite norm. The content is a bound which does not depend on $`N`$. For $`g=\sum_ii^{-2}s_i`$ we have $`\partial_\kappa g=1`$ for all $`\kappa`$. For $`g=\sum_ii^{-1}s_i`$ we have $`\partial_\kappa g\ge\frac38a(\kappa)`$, which is unbounded for $`N\to\infty`$. For $`g=s_j`$ the derivative $`\partial_\kappa g=\kappa_j/(\kappa\cdot z)`$ can have the size $`j^4`$. So the norm contains the cancellation which the quadruples need. It is proved for $`h_0`$, $`𝖯_0`$ and $`V^{(l)}`$ by Lemma 5.4(c), and it is preserved by the iteration because of the ring property.
* *The numbers $`d_\iota`$.* $`d_\iota\le\langle\iota_1\rangle\langle\iota_2\rangle`$ holds in all cases ($`\max(i,j)\le ij`$, $`1\le i^2`$, $`j^{-8}\le j`$). A gain $`1/\max(i,j)`$ for all $`i\ne j`$, as in [K], does not follow from (3.16). For example, $`\{(j{+}1,+),(-j{-}1,-),(-j,+),(j,-),(-1,+),(1,-)\}`$ satisfies (2.5), has $`\kappa=0`$, no simple pair and $`W=1`$; so (3.16) gives only $`C_0^6`$, and $`d_{j+1,j}=1`$ is the correct number.
* (4.3), (4.5) and the subadditivity are correct. The first line of (4.3) needs a common mode $`h`$ of both sets, and in all applications there is one.

**(b) Sections 4.2, 4.3.**

* *Lemma 4.1.* The suprema over $`\iota`$, $`h`$ and the component stand inside the sum over the relative index, and $`h_l\in\,\mathrm{supp}\,𝔪`$. So the choice of $`r`$ letters costs $`\binom{|𝔪|}r`$ and nothing else; the number of modes does not enter. $`c_s=6.6428`$; $`\sup_rre^{-s\delta r}=3.68/\delta\le4/\delta`$.
* *Lemma 4.2.* $`c_1=s/(4c_s)=3.76\cdot10^{-3}`$. The induction over the powers of $`t`$ closes, because the coefficient of $`t^{r+1}`$ depends only on the lower ones. Every component of $`w(t)`$ is at most $`\eta^{1/s}\le\eta\le0.0076\,\delta`$, so the flow stays in $`D_{\sigma+\delta}`$.
* *Lemma 4.3.* All four components of $`X_F`$ have the relative index $`𝗄(𝔪)`$, and their support together with $`h`$ is $`\mathrm{supp}\,𝔪`$. $`c_2=c_1/4`$, $`C=16c_s/s=1063`$.
* *Lemma 4.4(a)* is the second line of (4.3).
* *Lemma 4.4(b).* Every hypothesis is used. (1) $`\Lambda\ne\emptyset`$ and $`\sigma\le1`$: the letters of $`(y_j+y_{-j})^{a}`$ or $`(z_j\bar z_j+z_{-j}\bar z_{-j})^{a}`$ cost at most $`(a+1)2^{sa}e^{2sa}\le15133^{sa}`$. (2) $`\#\Lambda(10^5/Q)^s\le\frac12`$: convergence of the sum over the exponents, and $`D_\sigma\subset𝒫_Q(v)`$. (3) The bound of $`\partial_{I_j}g`$, used for a mode with minimal unit: $`\|g_a\|\le D\,𝔲(\mathrm{supp}\,a)\,Q^{1-|a|}`$, which is the weight for $`e=\emptyset`$. (4) The bounds of $`\partial_{\iota_1}g`$, $`\partial_{\iota_1}\partial_{\iota_2}g`$: the parts with $`e\ne\emptyset`$, also for $`a=0`$. (5) The lower bound at $`(2J(v),s,m)`$: $`1/g_0`$. (6) $`C\#\Lambda(𝔲^+D)^s\le\chi^s`$: the Neumann series. I get $`(2(2\cdot10^4)^s\#\Lambda+6)D^s\le8.4\,\#\Lambda\,D^s`$ for the quasi-norm of $`g^\iota-g_0`$, so $`C=16.8`$ is sufficient. All six hypotheses are verified in Lemma 6.4(b), also for $`\iota_1=\kappa'`$. A second derivation is in Section 7.

**(c) Sections 4.4–4.6.**

* *Lemma 4.5.* The change of the units costs $`L^s`$ once for each monomial and not once for each letter, because the weight contains only the smallest unit. Each letter costs a factor at most $`1`$ by (i), also if its mode changes from far to close: $`\frac1{2e^s}\cdot e^s\cdot2=1`$. For a new pair of modes $`\pm i`$ the sum over the letters is at most $`2^s+2e^s=3.28`$ in units of $`(\widetilde J_i+\widetilde{𝔲}_i)^s`$, and $`4e^{2s}=4.89`$ is allowed. The factor $`\widetilde{𝔲}_i`$ is recovered from $`\partial_{s_i}G`$, with the pair $`(i,i)`$. These pairs do not depend on $`𝔪`$, so the supremum over $`\iota`$ may stand outside the sum over $`𝔪`$, and the cost is $`\#𝒩`$. I get $`C=5.8`$.
* *Momentum.* **It is treated correctly.** (4.11) uses $`\sum_jj\,𝗄_j=0`$ for the *unfolded* index. If the mode $`h`$ has two letters, these two alone give $`R_h`$. If it has one letter, then $`𝗄_h=\pm1`$, and there is $`j'\ne h`$ with $`𝗄_{j'}\ne0`$ and $`|j'|\ge|h|/(r-1)`$; $`j'=-h`$ is allowed and gives $`R_h`$ at once. So the question is only whether the functions satisfy (2.5) for the unfolded index. They do. The first replacement in 5.5 turns monomials with $`\kappa=0`$ into functions of the actions, which have the unfolded index $`0`$. In the second replacement only modes with $`k_i=k_{-i}=0`$ are touched, so only true pairs disappear, and the index does not change. The factor $`1/(\kappa\cdot\partial_Ih_n)`$ has only monomials of the unfolded index $`0`$. Hence $`F_n`$ satisfies (2.5), and $`F_n`$ is the only function to which Lemmas 5.2(a) and 5.3 are applied. Lemma 8.1 uses the same argument for $`E'_{n'}`$ and $`V'_{n'}`$, which satisfy (2.5), too.
* *The distinction is necessary.* The monomial $`\{(h,+),(1,-),(-i,+),(i,-)\}`$ with $`h`$ odd and $`i=\frac{h-1}2`$ satisfies (2.5). If its mirrored pair is replaced by $`-\frac12s_i`$, one letter of the mode $`h`$ remains without a partner; then $`\varrho=R_h^{1/2}`$, and (4.11) is false. Replacements of this kind occur in $`V^{(l)*}`$, and the text does not apply (4.11) to it.
* *Lemma 4.6(a).* For a new mode $`h`$ the parts $`e=\{1\},\{2\}`$ need $`\widetilde{𝔲}^-\langle\iota_1\rangle\le𝔲^-d_{\iota_1h}`$. This is (4.12), for $`\iota_1=\kappa`$ in the form $`\widetilde{𝔲}^-\le𝔲^-h^{-8}`$. The pair $`(\kappa,h)`$ contains one quadruple and is admissible. The norm $`\langle\cdot\rangle^\flat`$ has a supremum over $`h`$, so there is no factor $`\#𝒩`$.
* *Lemma 4.6(b).* I get $`200^{s/2}e^s/(1-(e/8)^s)=14.1`$ for each letter, times $`R_j^{s/2}`$. At most two letters are used for (4.11), and all others cost at most $`1`$ by the choice of $`c_3`$.
* *Section 4.6.* The inequality $`\omega^\sharp_\iota(e)\,\omega^\flat_\iota(e')\le𝔲^-\omega^\sharp_\iota(e\cup e')`$ holds in all cases if $`\zeta\le𝔲^-`$. It replaces the last line of (4.3), and the proof of Lemma 4.1 needs nothing else. Lemma 4.7(b) needs only (i) of Lemma 4.5, since the weights do not depend on the support and are the same in both systems.

**(d) Section 5.1.** My table is in Section 5. All inequalities hold for all $`n\ge0`$ and all $`m_0\ge M^2`$. In (5.2) the factor $`Y_n^{30}`$ uses $`9\cdot10^{-7}m_n`$, and $`10^{-7}m_n`$ is left for $`(C_12^nm_n)^{C_1}`$. This is enough, since $`n\le10^3m_n/m_0`$. (5.2) is used in Lemma 5.1, Lemma 5.6(a)–(c), (6.9), the estimate of $`E_n`$, (6.14), 6.6, Lemma 8.1 and (9.2). Each of these estimates has its own reserve for it (in 6.6 there are several estimates in a row, each with its own reserve). The losses of different generations do not accumulate: (6.5) has the convergent product $`\prod(1+2^{-0.035m_n})`$, the weak terms are estimated directly from $`𝔖_{n'}`$ to $`𝔖_n`$, and the loss of Lemma 5.1 is compensated in 8.3.

**(e) Sections 5.2–5.4.**

* *Modes.* $`𝒜_n\subset𝒜_n'\subset\Lambda_n^{\rm c}\subset\Lambda_n`$, and all four sets increase with $`n`$. By (5.4) close modes are very low, $`|j|\le2^{1.1m_n/M}\le Y_n^{1/16}`$. So a spectator never becomes close in one step, and $`|j|^q`$ is harmless for close modes. The two numbers in $`u_n(w)`$ are equal at $`w=Y_n^{0.59/3}`$, so $`u_n(i)=2^{-1.6m_n}`$ for $`i>Y_{n-1}`$.
* *(5.5), (5.6).* $`p_{n,i}`$ is defined such that it equals $`𝔲_n^-`$ at $`i=Y_n`$. At a later generation $`n`$ the unit $`2^{-1.6m_n}`$ is smaller than $`p_{n',i}`$ by $`2^{-0.1(m_n-m_{n'})}`$. This small gain, at least $`2^{-5\cdot10^{-6}m_n}`$ for the $`s`$-th power, has to pay for $`Y_n=2^{3\cdot10^{-8}m_n}`$ new modes, and it does.
* *Boxes.* They are dyadic and refine each other. (5.7) is correct, because $`\frac12(a_j^+-a_j^-)\in[\frac14a_j,\frac12a_j]`$ and $`a_j\ge2\cdot2^{-m_n}`$ on $`𝒜_n'`$.
* *The given point* lies in $`D_0`$: $`y_j=0`$ and $`\theta_j`$ is real for close modes; $`|z_j|^2\le1.1\cdot2^{-gm_n}`$ for far modes; $`s_i\le2.2a_i\le\frac12p_{n,i}`$ for spectators.
* *Lemma 5.1.* The three cases of the units are correct. In the third case $`|j|\le Y_{n+1}^{1/16}\le Y_n^{0.19}`$ is needed to know which of the two numbers $`u_n(|j|)`$ is, and the text says this. The exponent is $`0.1\cdot1.6=0.16`$, plus $`0.001`$ for $`1+\#𝒩`$.
* *Mixed systems.* The units $`u_{n'}[i]^{1-\psi_l}u_l(i)^{\psi_l}`$ lie between $`𝔲_l^-`$ and $`𝔲_{n'}^+`$ and do not increase with $`n'`$. In Lemma 5.2(a), (4.10) holds with $`C_L=1`$, $`C_R=10q`$: the slope of $`\psi_l\phi`$ is at most $`\frac{128}{15}q+q\le9.54q`$ (the largest value which I found is $`7.32q`$), and a close partner $`j'`$ forces $`r^{10q}\ge2^{1.87m_l}`$. (4.12) holds, because $`d_{ih}=i`$ for $`i\ge2h`$ (here $`h\ge2`$), and for $`i<2h`$ the ratio $`𝔲_l^-/𝔲_{n'}^-`$ pays for $`2Y_l`$ and $`Y_l^8`$. In (b) $`\psi_l=0`$ on $`\Lambda_{n'+1}^{\rm c}`$, so the verification of (i) is the one of Lemma 5.1, and there is no loss at all.
* *Lemma 5.3.* (4.10) holds with $`C_L=2^{2gm_n}`$, $`C_R=M`$, and $`J_j/𝔲^{\rm a}_{n,j}\in[11.8,105]\subset[8,200]`$.

**(f) Sections 5.5, 5.6.**

* *Lemma 5.4(a), (b).* I checked all combinations of true and mirrored pairs with the exact definitions of $`i_1,i_2,v_1,v_2`$ (in $`V_2`$ the numerator is $`\langle i_1\rangle`$). The case in which only the lower pair is mirrored needs one more thought: if $`i>rv`$, then $`\pm i`$ is the largest simple pair, because $`\lambda'`$ contains no letter of this mode.
* *Lemma 5.4(c)* is derived again in Section 6. The four modes of $`\kappa`$ enter with the same combinatorial factor, unless $`\lambda'`$ contains a letter of one of them, and then the third case applies.
* *Lemma 5.5.* Second derivatives: at least two letters remain, which gives $`A^{1/2}`$. Third derivatives: possibly no letter remains, which gives $`C(f)h^8/d_{ij}`$, better than stated. Last line: $`\lambda'`$ contains the pair of mode $`j`$, which gives $`j^8`$. The terms of degree 4 give $`\partial_\kappa\partial_{I_j}`$ of the size $`C|\beta|a^4\le C|\beta|j^4`$.
* *Lemma 5.6 (a)–(c)* is derived again in Section 8. For $`e\ne\emptyset`$ the removed pairs belong to spectators, so all letters with modes in $`\mathrm{supp}\,k`$ remain. The bounds are uniform in $`\iota`$ for each $`\lambda'`$, and the index is the same for $`\lambda`$ and $`\lambda'`$. So the four modes of a quadruple stay together in every partial sum that is used, and the supremum over $`\iota`$ may be taken inside the sum over the index, as (4.4) requires.
* *Lemma 5.6(d).* Every monomial contains a mirrored pair of a mode $`i_0\inℋ`$, because $`Y_{l-1}>Y_{n^\circ}`$. Every letter with $`\langle𝔠\rangle\ge Y_{l-1}/r`$ gives $`2^{-m_{l-1}/4}\le\zeta^2`$. For $`e=\emptyset`$ there are two such letters ($`\zeta^4`$ against $`\zeta^3`$). For $`e=\{1\}`$ at least one remains, by Lemma 5.4(a) also if the only pair of the mode $`i_0`$ is removed ($`\zeta^2`$). For $`e=\{1,2\}`$ and $`i,j\notinℋ`$ both remain. At least two letters remain in all cases, which gives $`A^{2/50}`$.

**(g) Uniformity in $`N`$.** $`N`$ enters Sections 4 and 5 only as the upper end of the set of modes.

* $`\#\Lambda_n\le2Y_n`$ and $`\#𝒩\le Y_{n+1}`$ do not depend on $`N`$.
* All sums over letters converge uniformly, by (5.12). $`C_0`$, $`b`$, $`\beta`$ come from the Hamiltonian on the whole circle and do not depend on $`N`$.
* The supremum over the spectators $`i\le N`$ and over all $`\kappa\in𝒦_N`$ is a supremum of bounds without $`N`$. Here (3.16) and Lemma 3.11 are essential.
* The number of the $`V^{(l)}\ne0`$ depends on $`N`$, but no estimate contains their sum; each of them has its own bound $`2^{-sS_V(m_l)}`$.
* The supremum over $`v\in B`$ and the bound $`𝗆(v)\le CA`$ are uniform in $`N`$.

**General points.** The order of the choices is $`s,q,\mu,g`$; then $`f`$ and $`M`$; then $`C(f),C_0(f),C(q),C(M)`$ and $`C_1(f,M)`$ in (5.2); then $`m_0\ge m_*(f,M)`$, that is, $`A`$. $`c_1,c_2,c_3,C_\alpha`$ are absolute constants. No genericity assumption is used in Sections 4 and 5. Apart from the places in findings 2 and 3 every smallness assumption is stated. The only sentences which say more than is proved, or give an insufficient reason, are those in findings 1, 4 and 6.

## 5. Table of the numbers

Exponents of $`2`$; $`x=m_n`$.

| Number | Exponent |
|---|---|
| $`A`$ | between $`-0.99m_0-3`$ and $`-0.99m_0-2`$ |
| $`\chi_n`$; $`K_n`$; $`Y_n`$; $`\Upsilon_n`$ | $`-0.999875\,x`$; $`x/(2M)`$; $`3\cdot10^{-8}x`$; $`10^{-6}x`$ |
| $`Q_n`$ | $`\max(5\cdot10^{-5}m_0,\ (m_n-m_{n-1})/20)`$ |
| $`𝔲_n^+`$; $`𝔲_{n,*}`$; $`𝔲_n^-`$; $`p_{n,i}`$ | $`-1.01x`$; $`-1.0102x`$; $`-1.6x`$; $`-0.1x-\frac q2\log_2i`$ |
| $`S_*`$; $`S_V`$; $`S_E`$ | $`\max(0.6m_0+1.1x,1.4x)`$; $`0.98m_0+1.59998x`$; $`\max(1.2m_0+1.12x,1.72x)`$ |

`numbers_exact.py` proves 86 claims about these numbers: those of Sections 5.1–5.6, and those of Sections 6.2–6.5 which use them. Most claims are affine inequalities in $`m_0,m_{n-1},m_n,m_{n+1},m_{n'},-\log_2A`$, under the constraints which define these numbers (the ceiling is replaced by its two bounds). They are proved for all real values with $`m_0\ge10^{30}`$ by Fourier–Motzkin elimination in exact fractions, for all $`n\ge0`$ (separately for $`n=0`$ and $`n\ge1`$ where the definitions differ). The claims with $`M`$ are affine in $`M`$ and hold for all $`M\ge10^{15}`$. The others are relations between fixed numbers. There is no failure. The smallest reserves:

| Place | What has to hold | Reserve |
|---|---|---|
| (5.2) | $`Y_n^{30}`$ against $`\Upsilon_n`$ | $`10^{-7}x`$ |
| (5.4) | $`1.1/M\le3/(16q)`$ | $`1.1\cdot10^{-15}`$ against $`1.875\cdot10^{-9}`$ |
| (5.6), $`s`$-th power | $`2^{-5\cdot10^{-6}x}`$ against $`Y_n`$ | $`4.97\cdot10^{-6}x`$ |
| Lemma 5.1 | $`2g\,m_{n+1}\le0.21\Delta_n`$ | $`9.8\cdot10^{-6}x`$ |
| Lemma 5.1, $`s`$-th power | $`0.16+0.001\le0.17`$ (times $`\Delta_n`$) | $`9\cdot10^{-3}\Delta_n`$ |
| Lemma 5.2(a) | slope $`9.54q\le10q`$; $`1.87\ge1.6`$ | $`0.46q`$; $`0.27m_l`$ |
| Lemma 5.3 | $`100\cdot2^{(g+2\cdot10^{-7})x}\le2^{2gx}`$ | $`9.98\cdot10^{-5}x`$ |
| (5.12) | $`\alpha(𝔫)\le A^{1/4}\langle𝔫\rangle^{-q/6}`$: $`0.3\ge0.2475`$ | $`0.052x`$ |
| (5.13) | $`Q_n𝔲_{n,j}`$ against $`A^{1/2}j^{-q/3}`$: $`0.6\ge0.495`$ | $`0.104x`$ |
| Lemma 5.6(a) | $`-1.9597998`$ against $`-1.95`$ | $`9.7\cdot10^{-3}m_0`$ |
| Lemma 5.6(b), $`\lvert\kappa\rvert=4`$, $`x=2.103m_0`$ | $`-1.43858`$ against $`-1.43`$ | $`8.5\cdot10^{-3}x`$ |
| Lemma 5.6(c), $`s`$-th power | one factor $`\Upsilon_l=2^{10^{-6}m_l}`$ against $`2\cdot10^{-6}m_l+10^{-3}m_0`$ | $`10^{-6}m_l+10^{-3}m_0`$ |
| Lemma 5.6(d) | $`2^{-m_{l-1}/4}\le\zeta^2`$ | $`0.0497m_l`$ |
| (6.6) | $`S_*(x)-1.032x\ge0.368x`$ | $`0`$ for $`x\ge2m_0`$ (equality) |
| Lemma 6.4(b) | $`\#\Lambda_n(10^5/Q_n)^s\le\frac12`$ | $`4.96\cdot10^{-6}x`$ |
| Lemma 6.4(b) | $`C\#\Lambda_n(𝔲_n^+D_n)^s\le\chi^s`$ | $`5.1\cdot10^{-4}x`$ |
| (6.13), $`s`$-th power | $`1.0009+0.03\le1.032`$ | $`1.1\cdot10^{-4}x`$ |

## 6. Second derivation of Lemma 5.4(c), with Lemma 3.11

I consider this the most critical step of my part. It is the only place in Sections 4 and 5 where a quantity is compared with $`\kappa\cdot z`$, which can be as small as a multiple of $`a^{-4}`$, and it has no counterpart in [K].

**Step 1: the combinatorial identity.** Let $`r\ge6`$ be even, let $`h_0^{(r)}`$ be the part of degree $`r`$ of $`h_0`$, and let $`N(\lambda)`$ be the number of orderings of $`\lambda`$. If $`\kappa(\lambda)=0`$, let $`t_j(\lambda)`$ be the number of letters $`(\pm j,+)`$ in $`\lambda`$, which is also the number of letters $`(\pm j,-)`$. At odd points $`X^\lambda=\pm\prod(\frac12I_j)^{t_j}`$, so $`I_j\partial_{I_j}X^\lambda=t_jX^\lambda`$. If a letter $`𝔠`$ with sign $`+`$ and a letter $`𝔠'`$ with sign $`-`$ of the modes $`\pm j`$ have the multiplicities $`\mu,\mu'`$ in $`\lambda`$, and $`\lambda'=\lambda-\{𝔠,𝔠'\}`$, then $`N(\lambda)\mu\mu'=r(r-1)N(\lambda')`$. The sum of $`\mu\mu'`$ over the four pairs is $`t_j(\lambda)^2`$, and $`t_j(\lambda)=1+t_j(\lambda')`$. A true pair is $`\frac12I_j`$ and a mirrored pair is $`-\frac12I_j`$. Hence

```math
\begin{gathered}\partial_{I_j}h_0^{(r)}=\sum_{\lambda'}\frac{r(r-1)N(\lambda')}{2(1+t_j(\lambda'))}X^{\lambda'}\Bigl[\widetilde P'(\lambda'{+}(j,\pm))+\widetilde P'(\lambda'{+}(-j,\pm))\\ -\widetilde P'(\lambda'{+}\{(j,+),(-j,-)\})-\widetilde P'(\lambda'{+}\{(-j,+),(j,-)\})\Bigr],\end{gathered}
```

where $`\lambda'`$ runs over the multisets of $`r-2`$ letters with $`\kappa(\lambda')=0`$. If $`\lambda'`$ contains no letter of a mode of $`\kappa`$, the first factor is $`\frac12r(r-1)N(\lambda')`$ for all $`j\in\,\mathrm{supp}\,\kappa`$. For $`𝖯_0`$ and $`V^{(l)}`$ the same holds with true pairs only and with the letters of $`\mathrm{supp}\,k`$ in $`\lambda'`$. So it is enough to bound $`\sum_j\kappa_jc_j`$ for each $`\lambda'`$ and each type of pair.

**Step 2: algebra, without the integral formula.** Let $`\sigma=a^2+b^2=c^2+d^2`$ and $`a<c\le d<b`$. As $`a^{-2}+b^{-2}=\sigma a^{-2}b^{-2}`$ and $`c^{-2}+d^{-2}=\sigma c^{-2}d^{-2}`$, a short computation gives

```math
\frac{\sum_j\kappa_jj^{-4}}{\kappa\cdot z}=a^{-2}+b^{-2}+c^{-2}+d^{-2}-\frac2\sigma,\qquad\kappa\cdot z=\frac1{a^2}\cdot\frac\sigma{b^2}\Bigl(1-\frac{a^2}{c^2}\Bigr)\Bigl(1-\frac{a^2}{d^2}\Bigr).
```

Since $`2a^2<\sigma<2b^2`$, we have $`b^{-2}<2/\sigma<a^{-2}`$, and the first quotient lies in $`(0,3a^{-2})`$. As $`\sigma>b^2`$ and $`c,d\ge a+1`$, the second formula gives $`\kappa\cdot z\ge a^{-2}\bigl(\frac{2a+1}{(a+1)^2}\bigr)^2\ge\frac9{16}a^{-4}`$, because $`4a(2a+1)-3(a+1)^2=(5a+3)(a-1)\ge0`$.

**Step 3: true pairs.** Let $`B=C_0^r`$, $`v=\max_{\lambda'}\langle𝔠\rangle`$, $`𝗊=rv`$, $`F(h)=\widetilde P'(\lambda'+(h,\pm))`$. If $`\lambda'`$ does not have zero charge and momentum, $`F=0`$. Otherwise $`|F(h)|\le Bv/|h|`$ for $`|h|>v`$ by the factor $`V_2^{-1}`$ in (3.16), so $`c_0=0`$ in (3.6). In $`F(j)+F(-j)`$ the terms with $`c_1,c_3,c_5`$ cancel. So for $`a\ge𝗊^2`$

```math
\begin{gathered}\Bigl|\sum_j\kappa_j(F(j)+F(-j))\Bigr|\le2B𝗊^4\,\kappa\cdot z+2B𝗊^8\cdot\frac3{a^2}\,\kappa\cdot z+4\cdot\frac{2B𝗊^{12}}{a^6}\\ \le\Bigl(2𝗊^4+6𝗊^4+\tfrac{128}9𝗊^8\Bigr)B\,\kappa\cdot z\le24B𝗊^8\,\kappa\cdot z ,\end{gathered}
```

because $`a^{-4}\le\frac{16}9\kappa\cdot z`$ and $`a^{-2}\le𝗊^{-4}`$. For $`a<𝗊^2`$ the sum is at most $`8B\le\frac{128}9Ba^4\,\kappa\cdot z\le24B𝗊^8\,\kappa\cdot z`$.

**Step 4: mirrored pairs.** $`\widetilde P'(\lambda'+\{(j,+),(-j,-)\})\ne0`$ only if the momentum of $`\lambda'`$ is $`2j`$ (for the other type $`-2j`$). So at most one $`j\in\,\mathrm{supp}\,\kappa`$ contributes, $`|\kappa_j|\le2`$, and $`a\le j\le\frac12rv`$. The sum is at most $`2B\le\frac{32}9Ba^4\,\kappa\cdot z\le B𝗊^4\,\kappa\cdot z`$.

**Step 5: $`\lambda'`$ contains a letter of a mode of $`\kappa`$.** Then $`a\le v`$, and for each type of pair the sum is at most $`4B\le\frac{64}9Ba^4\,\kappa\cdot z\le8Bv^4\,\kappa\cdot z`$. The different factors $`1/(1+t_j)\le1`$ do no harm, because no cancellation is used.

**Conclusion.** In all cases the bound is $`24B\,𝗊^8\,\kappa\cdot z`$; the text claims $`40`$. In the sum over $`\lambda'`$ the factor $`𝗊^8=r^8\max\langle𝔠\rangle^8`$ is given to one letter, and (5.12) makes the sum over the ordered tuples finite, uniformly in $`\kappa`$ and $`N`$. ∎

*What would go wrong otherwise.* If a term $`c_1/h`$ did not cancel between $`h`$ and $`-h`$, $`\partial_\kappa`$ would be at least of the size $`\frac38c_1a`$, unbounded. If only the size of the coefficients were known, one would get no better bound than a multiple of $`a^4`$. So the class $`𝒢`$ and the symmetry of the $`c_k`$ in (3.6) are really needed.

*Checks (exact).* The identity of Step 1 for all $`\lambda'`$ with $`N=3`$, $`r=4,6,8`$ and $`N=5`$, $`r=6`$ (467 monomials with $`\kappa=0`$, 44 of them with $`k\ne0`$). Step 2 for all 106863 quadruples with $`b\le600`$: the largest value of $`\sum\kappa_jj^{-4}/(3a^{-2}\kappa\cdot z)`$ is $`0.889`$, the smallest value of $`2a^4\,\kappa\cdot z`$ is $`1.865`$. For the explicit terms (3.19) of degree 6, with the pair $`|u_l|^4`$ as $`\lambda'`$, the quotient of $`\sum_j\kappa_jG_l(j^2)`$ and $`l^8\,\kappa\cdot z`$ is at most $`4.89`$ (128412 cases), and (3.20) holds in all of them.

## 7. Second derivation of Lemma 4.4(b)

This proof estimates $`1/g`$ directly on a smaller polydisc and uses no Neumann series. It needs the slightly stronger hypothesis $`C\,(\#\Lambda)^{11}\,𝔲^+D\le\chi`$ instead of $`(C\,\#\Lambda)^{10}\,𝔲^+D\le\chi`$. In the only application, Lemma 6.4(b), this makes no difference: $`Y_n^{11}=2^{3.3\cdot10^{-7}m_n}`$, and $`𝔲_n^+D_n/\chi_{n+1}\le2^{-0.005m_n+1}`$.

Let $`\rho=\#\Lambda\ge2`$ and $`Q'=2\cdot10^4(2\rho)^{10}`$. By the hypothesis on $`Q`$ we have $`Q\ge10^5(2\rho)^{10}=5Q'`$. On $`𝒫_{Q'}(v)`$

```math
|g-g_0|\le\sum_{j\in\Lambda_+}D\cdot2Q'𝔲_j\le\rho\,Q'\,𝔲^+D\le\tfrac12\chi,\qquad\text{so }|g|\ge\tfrac12\chi .
```

Hence $`G=1/g`$ is holomorphic there, and

```math
|\partial_{I_j}G|\le\frac{4D}{\chi^2},\qquad|\partial_{\iota_1}G|\le\frac{4D}{\chi^2\langle\iota_1\rangle},\qquad|\partial_{\iota_1}\partial_{\iota_2}G|\le\frac{16D^2}{\chi^3\langle\iota_1\rangle\langle\iota_2\rangle}+\frac{4D}{\chi^2\,𝔲^-d_\iota}\le\frac{5D}{\chi^2\,𝔲^-d_\iota} ,
```

the last step because $`d_\iota\le\langle\iota_1\rangle\langle\iota_2\rangle`$ and $`16\,𝔲^-D\le\chi`$. Let $`G_a`$ be the Taylor coefficients of $`G`$ in the variables $`(I_j-2J_j)/𝔲_j`$. For $`a\ne0`$ let $`j`$ be a mode with $`a_j\ge1`$ and minimal unit. Cauchy's estimate for $`\partial_{I_j}G`$ gives $`\|G_a\|\le4D\chi^{-2}\,𝔲_j\,Q'^{\,1-|a|}`$, and $`𝔲_j`$ is the weight of all monomials which arise. The letters cost at most $`(2\cdot10^4)^{s|a|}`$, and there are at most $`\rho^k`$ exponents with $`|a|=k`$. As $`\rho\,(2\cdot10^4/Q')^s=\frac12`$, the part $`e=\emptyset`$, multiplied by $`(𝔲^+)^s`$, is at most

```math
(𝔲^+)^s\Bigl[\frac1{(\chi𝔲^+)^{s}}+\Bigl(\frac{4DQ'}{\chi^2}\Bigr)^s\sum_{k\ge1}2^{-k}\Bigr]=\chi^{-s}\Bigl[1+\Bigl(\frac{4Q'𝔲^+D}\chi\Bigr)^s\Bigr],
```

and the three parts with $`e\ne\emptyset`$ give together at most $`\chi^{-s}\cdot6\,(5\,𝔲^+D/\chi)^s`$, because their sums start with $`k=0`$. If $`C`$ is large, all of this is at most $`2\chi^{-s}`$. All monomials have the index $`0`$, since $`G`$ is a function of the actions. ∎

## 8. Second derivation of Lemma 5.6(a)–(c)

*Reduction to exponents.* For one ordered tuple $`\lambda`$ the sum of the $`s`$-th powers of the new coefficients, multiplied by $`e^{s|𝔪|}`$, is at most $`(|\widetilde P'(\lambda)|\prod\alpha(𝔫_i))^s`$. At most six letters are used; their choice costs $`r^6\cdot CY^6`$, and every other letter gives a factor $`A^{1/50}`$. So one factor $`\Upsilon`$ pays for the sum over all tuples, and it is enough to find the largest exponent of one term. Write all sizes as $`2^{(\cdots)x}`$, with $`x=m_n`$ in (a), (b), $`x=m_l`$ in (c), $`\xi=m_0/x`$, and $`|j|=Y^t`$, so that $`|j|^q=2^{3tx}`$. The exponent of $`u_n`$ is $`U(t)=\max(-1.01-3t,-1.6)`$. A far letter has the exponent $`\frac12U(t)\in[-0.8,-0.505]`$, a spectator at most $`-0.8`$, a close $`\kappa`$-letter in (b) at most $`-0.495\,m_{n-1}/x\le-0.495/1.001`$ (up to a constant factor), and any other letter at most $`-0.495\xi`$.

*(a), (b), $`e=\emptyset`$.* Let $`h`$ be the mode of $`𝔪`$ with the smallest unit.

* *$`h\in\,\mathrm{supp}\,k`$ is close:* the reciprocal unit has the exponent $`1.0102002`$, and all six letters count.
* *$`h\in\,\mathrm{supp}\,k`$ is far:* either two letters cancel the unit (two letters of mode $`h`$, or one of mode $`h`$ and one of a far partner, by the unfolded momentum), and at least four others remain, among them all $`\kappa`$-letters except at most two; or the partner is close, then $`t\le10^{-7}`$ up to a power of $`r`$, and this is the first case again.
* *$`h\notin\,\mathrm{supp}\,k`$:* the coefficient contains the factor $`𝔲_h`$, and at least four letters of $`\mathrm{supp}\,k`$ remain, among them all $`\kappa`$-letters.

For $`e\ne\emptyset`$ all letters of $`\mathrm{supp}\,k`$ remain, and no unit has to be paid. The maximum for $`e=\emptyset`$ is attained in the first case:

| Part | Largest exponent, $`e=\emptyset`$ | $`e\ne\emptyset`$ | Needed |
|---|---|---|---|
| (a) | $`-6\cdot0.495+1.0102002=-1.9597998`$ | $`-1.98`$ | $`-1.95`$ |
| (b), $`\lvert\kappa\rvert\ge6`$ | $`-2.97/1.001+1.0102002=-1.9568328`$ | $`-2.967`$ | $`-S_*/x-0.03\ge-1.73`$ |
| (b), $`\lvert\kappa\rvert=4`$, $`\xi=1/2.103`$ | $`-1.98/1.001-0.99\xi+1.0102002=-1.43858`$ | $`-1.978`$ | $`-1.43`$ |
| (b), $`\lvert\kappa\rvert=4`$, $`\xi=\frac12`$ | $`-1.46282`$ | $`-1.978`$ | $`-1.43`$ |
| (b), $`\lvert\kappa\rvert=4`$, $`\xi=1`$ | $`-1.95782`$ | $`-1.978`$ | $`-1.73`$ |

For $`|\kappa|=4`$ the function $`-0.96782-0.99\xi+\max(0.6\xi+1.13,1.43)`$ is convex on $`[\frac1{2.103},1]`$, so the two end points decide. The restriction $`n-1<n_2`$, which gives $`\xi\ge1/2.103`$, is necessary for this estimate: for $`\xi<0.4668`$ it would fail. This is why quadruples are treated as strong from the generation $`n_2`$ on; from there on Lemma 6.5 shows that they are not resonant, as long as none of their modes is active.

*(c).* The letter $`𝔫_1`$ has $`t\ge0.998`$ and the exponent $`-0.8`$. The second letter $`𝔫_2`$ of $`\mathrm{supp}\,k`$ also has the exponent $`-0.8`$: if it is lower than $`Y_l^{0.2}`$, then $`r\ge Y_l^{1/2}`$, and a power of $`r`$ pays for it. For $`e=\{1\},\{2\}`$ at least two other letters remain, which gives $`-1.6-0.99\xi`$. For $`e=\{1,2\}`$ the factor $`𝔲_l^-`$ gives $`-3.2`$. Let $`e=\emptyset`$ and $`w_4=Y_l^{t_4}`$. There are two more letters of height $`\ge t_4`$ and two further ones, and (3.16) gives the additional exponent $`\min(0,12t_4-5.98)`$. The total, divided by the flat weight $`2^{-1.6x}`$, is

* $`t_4\ge0.2`$: at most $`-1.6-1.6-0.99\xi+1.6=-1.6-0.99\xi`$;
* $`\frac18\le t_4<0.2`$: at most $`-1.6-(1+3t_4)+12t_4-5.98+1.6<-5.1`$;
* $`t_4<\frac18`$: at most $`-1.6+1.5-5.98+1.6<-4.4`$.

Needed is $`-S_V/x=-1.59998-0.98\xi`$. The reserve $`2\cdot10^{-5}+0.01\xi`$ becomes $`2\cdot10^{-6}x+10^{-3}m_0`$ in the $`s`$-th powers and covers one factor $`\Upsilon_l=2^{10^{-6}x}`$. ∎

`lemma56_second.py` finds the same maxima by enumerating all vertices of the piecewise linear problem in exact fractions, without the case distinction of the text.

## 9. Computer checks

The programs and their outputs are in `checks/nls-interval-dirichlet-audit-3`.

**Exact arithmetic**, no failure:

* `numbers_exact.py`: see Section 5.
* `brute_struct.py`: (4.2), (4.3) and the inequality of Lemma 4.7 in 144000 cases; (4.11) for 36752 monomials; Lemma 5.4(a) for 73190 and Lemma 5.4(b) for 574596 monomials with up to 12 letters; Lemma 3.11(a) for all quadruples with $`b\le600`$.
* `lemma54c_test.py`: Section 6. It also computes the largest value of $`|\sum_j\kappa_j(F(j)+F(-j))|`$ which (3.6) allows: at most $`0.076\,B𝗊^8\,\kappa\cdot z`$ for 42997 quadruples and $`4\le𝗊\le40`$.
* `hyp_52_53.py`: the hypotheses (4.10), (4.12), (ii) for Lemmas 5.2 and 5.3 with the true $`q,M,g,\mu`$, 810 cases at all break points.
* `lemma56_second.py`: Section 8. `small_examples.py`: the examples in 4(a), 4(c). `check_82.py`: (8.2), see Section 10.

**Floating point, random examples** (`series_test.py`: folded modes, spectators, quadruple directions with modes up to 16). This is not proof; I used it only to try to break the statements. The number is the largest quotient of the left side and the claimed bound.

| Statement | Largest quotient |
|---|---|
| Lemma 4.1, difference: full, flat, sharp (Lemma 4.7(a)) | 0.008; 0.008; 0.006 |
| Lemma 4.3: $`\lvert X_F\rvert`$; first order in $`t`$ (the bracket): full, flat, sharp | 0.226; 0.031; 0.029; 0.026 |
| Lemma 4.4(b): $`(𝔲^+)^s\,[\![1/g]\!]\,\chi^s`$ | 1.139 (2 is allowed) |
| Lemma 4.5 with $`(1+\#𝒩)L^s`$; flat statement; Lemma 4.7(b) | 1.000; 1.000; 1.000 |
| Lemma 4.6(a), (b) with $`C_L^s`$ only | 0.990; 0.990 |

## 10. Outside my part

I checked the places where Sections 4 and 5 are used, with all hypotheses, and found no error there:

* Lemma 6.2: $`\zeta\le𝔲^-`$, Lemmas 4.7(a), 5.2(a), (b), 5.6(d).
* Lemma 6.3 and (6.9): the third derivatives with $`p_{n',h}`$ and $`𝔲^-`$.
* Lemma 6.4(b): the hypotheses of Lemma 4.4(b), also for $`\iota_1=\kappa'`$, and $`1/d_{ih}\le2Y_n/i`$ for spectators.
* Lemma 6.5: Lemma 5.4(c) in the cases (3), (4), and $`\partial_\kappa e_{n'}`$ from (4.5).
* (6.13), $`E_n`$, (6.14), (6.5): Lemmas 4.4(a), 4.3, 5.2. In (6.13) $`\sum_\kappa[\![R_{n,\kappa}]\!]=[\![R_n]\!]`$, because (4.4) is a sum over the unfolded index.
* 6.6: Lemma 5.3 together with Lemma 4.3(a), and (6.16) from the definition of $`|w|`$. (6.1), which Lemmas 5.1 and 5.2(b) need, is proved there without them; there is no circle.
* Lemma 8.1: it uses the *proof* of Lemma 4.5 for $`n'<n`$ which need not be neighbours. I derived all four cases and (8.2) again. In case (4) the inequality $`\varrho_{h'}\le r^q\varrho_h`$ is correct. The smallest reserve in (8.2) is $`0.296m_0`$ (without the additive constants), attained for $`|\kappa|=4`$, $`x'=m_0`$, $`x=2.1021m_0`$.
* 8.2, 8.3: (8.3), and the factor $`2^{0.17\Delta_n}`$ of Lemma 5.1 against the probability; $`2^{-0.7\Delta_n}`$ remains.
* 9.1: $`|y_h|\le0.3`$ and $`|s_i|<p_{n,i}`$ on $`𝒪_n`$.

Not checked by me: the proofs in Sections 2 and 3, except Lemma 3.11; Section 7; Sections 8 and 9 beyond the uses above; Sections 0, 1, 10, 11, 12. These I only read, and I did not see an error.
