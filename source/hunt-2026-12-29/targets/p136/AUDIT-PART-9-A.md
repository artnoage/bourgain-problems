*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of Part 9 of the note (now `NOTE-PART-9.md`), Sections 47 and 48 and the subsections 51.1 to 51.4. Findings F1 to F5 are carried out in the published version: F1 with other words for the classical fact, F3 with a reference to 51.7, F5 on the problem sheet. The sentence on $`H^2`$ in comment 4 of Section 47, which Section 6 of the report mentions, is no longer in the note, because the example which it is about was taken out of Part 8. sha256 of the original report: 72d96eb097347034e474fff8ba561e4eeab3fd7f0a1df1a6c7a345ff23f84ed7.*

# Audit of Part 9, auditor 1: Sections 47 and 48, subsections 51.1 to 51.4, sheet text

31 December 2026.

**Object.** The audited version of Part 9 of the note (37941 bytes, sha256 `b40372fb…53d1c8`) and the proposed text for the problem sheet (1578 bytes, sha256 `9f769ebf…8dd6`).

**What I read.** The whole text twice, my part three times. Parts 6 and 8 of the note, with the author's corrections to Part 8, completely; the proof of Proposition 34.1 three times with the weights. G. Huang, arXiv:2610.34601v3 (source and PDF): introduction, Sections 2.1 to 2.3, the statements in Section 6, Sections 7.4 to 7.6. [HK]: equation (4.1) and Problem 4.18. I opened no report of the first readers or of the second auditor.

---

## 1. Verdicts

| Statement | Verdict |
|---|---|
| Proposition 48.1 | **VALID** |
| Theorem 17, the parts proved in 51.1 to 51.4: the time (47.1), (ii), "u(t) stays in K_kappa", the bound C_p kappa^(1/2) | **VALID** (Lemma 49.1 and Proposition 50.1 taken as given; they belong to auditor 2) |
| Corollary 17.1 | **VALID** (given Theorem 17) |
| Section 47, comments 1 to 5 | correct; three optional additions (F1 to F3) |
| Sheet text | correct |
| **My part as a whole** | **VALID** |

I found no error and no gap. No formula, constant or statement has to be changed. The five findings below are optional improvements of the wording. In the rest of the text (Sections 49, 50, 51.5 to 51.7), which I only read, I noticed nothing wrong.

The three limits which the text must state are stated: F is constructed for the purpose and not local (first page, comment 4, sheet); Kuksin's Problems 7.5 and 7.6 are not decided (first page, 51.7); nothing is proved for data bounded in a space of analytic functions (first page, comment 3, 51.7).

---

## 2. Findings (all optional)

**F1. Section 47, comment 3. A known fact is used without being said.** "The present construction does not give them" is true, but the reason is only complete with the fact that the actions of a real analytic function decrease exponentially. This is classical (decay of the gap lengths); I did not open a source for it. *Seriousness:* very small, a comment only. *Text to add after that sentence:*

> (If the initial values $`u^\varepsilon(0)`$ were bounded, for a sequence $`\varepsilon\to0`$, in a space of functions which are analytic in a fixed strip, then $`u_0^*`$ would be analytic. But the actions of a real analytic function decrease exponentially; this is a known fact on the lengths of the gaps.)

**F2. 51.7, "Not settled". One open case is missing.** Theorem 17 does not give a fixed change up to a time $`T_0/\varepsilon`$ with fixed $`T_0`$, and the construction cannot give it. *Proof.* Let $`\sigma\le1536\kappa T_0/\varepsilon`$ and $`\tau_i\le\sigma\le\tau_{i+1}`$. On each $`[\tau_l,\tau_{l+1}]`$ the coordinate $`d_0`$ grows by $`2\pi2^m`$ with speed at most $`1.02`$, so $`i\le1.02\cdot1536\,\kappa T_0/(2\pi\varepsilon2^m)`$. By (34.6) with weights and $`4^m\ge1536\,\ell^{40}/\varepsilon`$ we get $`|P_i-P_0|_{𝖼}\le1.05K^{1/2}2^{-m}i\le0.18\,\kappa T_0\ell^{-39}`$. With (48.1) all actions change by at most $`2\kappa(2\delta_*+0.18\,\kappa T_0\ell^{-39})\to0`$ up to the time $`T_0/\varepsilon`$. Huang's theorem does not exclude such changes either, because his bound does not tend to $`0`$ for fixed $`r_0`$. *Seriousness:* small. *Text to add to the list "Not settled":*

> changes which do not tend to $`0`$ up to a time $`T_0/\varepsilon`$ with a fixed $`T_0`$ (in the construction all actions change only by $`o(1)`$ up to this time);

**F3. Section 47, comment 5. The decisive reason comes second.** "$`r_0`$ does not tend to $`0`$, and neither does the bound" does not by itself exclude a contradiction: the change $`0.6\kappa`$ is fixed too, and $`C`$ depends on the set of open gaps in an unknown way. The second reason, $`T_\varepsilon>T_0/\varepsilon`$, is sufficient alone. Both are in the text, so the conclusion is justified; only the order is misleading. *Seriousness:* small. *Suggested text, in place of the sentences from "This does not contradict Theorem 17. There the initial values" to "all small $`\varepsilon`$.":*

> This does not contradict Theorem 17. The times in our construction satisfy $`\varepsilon T_\varepsilon\to\infty`$ (51.4), so $`T_\varepsilon>T_0/\varepsilon`$ for every fixed $`T_0`$ and all small $`\varepsilon`$; up to the time $`T_0/\varepsilon`$ the actions of $`u^\varepsilon`$ change only by $`o(1)`$. Moreover, the initial values converge to a function with infinitely many open gaps. So for every fixed finite set of open gaps $`r_0`$ does not tend to $`0`$, and neither does the bound.

**F4. Section 48, item 4.** The reason given (two inequalities for $`\xi_e,\xi_y`$) is right but not everything that is used: $`𝗅=2\pi2^m|v_i|_{𝖼*}\ge2\pi2^m\ge4L_1`$ needs $`|v_i|_{𝖼*}\ge1`$, that is item 1. *Seriousness:* none, a pointer. *Text to add:* "The length $`𝗅=2\pi2^m|v_i|_{𝖼*}`$ is at least $`4L_1`$ by item 1 and (A4')."

**F5. Sheet.** The new sentence is correct. It is even true with one compact set for all small $`\kappa`$, since $`𝒱_\kappa`$ increases with $`\kappa`$ and therefore $`𝒦_\kappa\subset𝒦_{\kappa_*}`$. A quick reader may not see that the changes of the actions are the same as before. *Optional wording:*

> For another such $`F`$ the same changes occur for solutions that stay in one compact subset of $`C^\infty`$ that does not depend on $`\varepsilon`$, with $`T\le\varepsilon^{-1}\exp(L^{2/3})`$.

---

## 3. Proposition 48.1

### 3.1 The list of the six items is complete

With $`\hat P_k=𝖼_k^{1/2}P_k`$, $`\hat X_k=𝖼_k^{-1/2}X_k`$ the pairing and (34.3) are preserved, $`|\cdot|_{𝖼*}`$ is the dual norm of $`|\cdot|_{𝖼}`$, and (A2'), (A3') are (A2), (A3). $`P_i`$, $`\mu_i`$ and $`ℒ`$ are defined through the pairing, so they do not change. The norm of a linear form with respect to $`|\cdot|_{𝖼*}`$ is its $`|\cdot|_{𝖼}`$ norm. I went through every line of 34.1 to 34.7:

| Place in Section 34 | What is used | With weights | Item |
|---|---|---|---|
| (34.5), Lemma 34.2 with 34.7, Lemma 34.3, (34.9) | only Euclidean geometry, (A2), (A3) | unchanged in the new variables | – |
| (D1), lattice points, (34.10), coordinates $`z,e,y`$ | values of the forms | no norm | – |
| (D2) | $`1\le\lvert v_i\rvert\le1.385`$ | lower bound: $`𝖼_0=1`$, $`d_0(v_i)=1`$; upper bound: $`𝖼_k\ge1`$ | 1 |
| (D3), (34.6), $`\mu_i`$ | $`\lvert v_i-v_{i-1}\rvert`$; $`v/\lvert v\rvert`$ is 1-Lipschitz on $`\lvert v\rvert\ge1`$ | $`𝖼_k\ge1`$ and (D2); $`\mu_i\in[0.706,1.02]`$ | 1 |
| (34.7) | number of terms | no norm; $`6K\Lambda𝗎\le6K_{𝖼}\Lambda𝗎\le0.006`$ | 1 |
| $`𝒢`$ | $`\lvert\xi\rvert\le\frac15K^{1/2}`$ | $`𝖼_k\ge1`$ | 2 |
| Lemma 34.4 | norms of $`e_j,A_j,B_j`$ | see 3.2 | 3 |
| Lemma 34.5 | $`\lvert\xi_e\rvert,\lvert\xi_y\rvert`$, $`𝗅\ge4L_1`$, number of terms | $`𝖼_k\ge1`$ and (D2); 25 and $`K`$ unchanged | 4 |
| Lemma 34.6 | $`\lvert\partial_XV\rvert`$, the component $`d_0`$ | see 3.3 | 5 |
| 34.6, Step 1 | (34.6), Lemmas 34.4 and 34.5 | see 3.4 | 6 |
| 34.6, Step 2 and conclusion | (34.5), continuity, monotonicity of $`z`$ | unchanged | 6 |

Outside the list there are only trivial uses of (A4), such as $`2^m\ge\max(L_1,K)`$, and (A4') is stronger than (A4).

### 3.2 Lemma 34.4 with the stated constants

* **(a)** The norms are $`(𝖼_j+4𝖼_{j+1})^{1/2}\le(5𝖢)^{1/2}`$ and $`𝖢^{1/2}`$ for $`e_m`$. The two alternatives give $`\frac1{10}`$ and $`\frac1{40𝖢}`$, so $`\frac1{40𝖢}`$ is right.
* **(b)** The norms are $`(𝖼_{j+1}+𝖼_j)^{1/2}`$ and $`(𝖼_{j+1}+2𝖼_j)^{1/2}\le(3𝖢)^{1/2}`$, so $`\delta=(3𝖢)^{1/2}(2\eta)^{1/2}=(6𝖢\eta)^{1/2}`$. First case: $`(1000\cdot6𝖢\eta)^{1/2}\le77.5\,𝖢^{1/2}\eta^{1/2}\le80\,𝖢^{1/2}\eta^{1/4}`$ for $`\eta\le1`$ (for $`\eta>1`$ the claim is trivial). Second case: $`0.0006\,a^2b^2\le\eta`$, so $`\min\le6.4\,\eta^{1/4}`$ without $`𝖢`$. (34.12) holds for every slope $`b'`$, so the changed velocities in the direction of $`v_i`$ do not matter.
* **Descent.** $`|y_j|\le|y_{j+1}|+|e|_\infty+80𝖢^{1/2}\eta^{1/4}`$ uses only real numbers and (34.10). There are $`m+1`$ steps, starting from $`|y_{m+1}|\le|e|_\infty`$. The result is $`|y|_\infty\le K|e|_\infty+80K_{𝖼}\eta^{1/4}`$, and with the hypothesis $`|y|_\infty\ge2K|e|_\infty`$ this is $`|y|_\infty\le160K_{𝖼}\eta^{1/4}`$.
* **(c)** $`K_{𝖼}^4=𝖢^2K^4`$, so $`\frac1{40𝖢}\ge c_2K_{𝖼}^{-4}`$ and $`\frac{r_1^2}{40𝖢}\ge c_1K_{𝖼}^{-4}r_1^4`$. In the other cases $`|y|_\infty=\frac1{10}\ge2Kr_e`$, or $`|y|_\infty>r_1\ge2Kr_1r_e`$, and (b) applies.

### 3.3 Lemma 34.6 and the component $`d_0`$

$`|\partial_XV|_{𝖼}\le𝖢^{1/2}K(\sqrt5\Lambda𝗎+2(\sqrt2+\sqrt3)\Lambda𝗐)\le8.6K_{𝖼}\Lambda𝗎\le1`$. As $`E_+`$ is unchanged, $`M^3\le825K\Lambda\sqrt{𝗐}`$ with the old $`K`$, so $`\delta_*`$ is right as stated.

*Why weight 1 at $`d_0`$ is needed.* It is used twice. (1) It gives $`|v_i|_{𝖼*}\ge1`$, hence the bounds for $`\mu_i`$, (34.6), and the lengths. (2) A bound in $`|\cdot|_{𝖼}`$ or $`|\cdot|_{𝖼*}`$ is a bound with the same constant for the component $`d_0`$: $`|(P_i)_{d_0}-\mu_i|\le0.01`$, $`|P_{d_0}-(P_i)_{d_0}|\le\delta_*`$, $`|\frac{dz}{d\sigma}-P_{d_0}|\le0.01`$. With a large weight $`𝖼_0`$ the errors $`0.01`$ of (A2') would become $`0.01\,𝖼_0^{1/2}`$ in this component, and the sign of $`\frac{dz}{d\sigma}`$ would not follow with the old numbers.

*Why it is enough.* $`\frac{dz}{d\sigma}\ge0.69-0.029-0.01\ge\frac12`$. The other components of $`P-P_i`$ are needed only in the norm.

### 3.4 Step 1 with (A4')

* New sum: $`100K\Lambda r_1^2\sqrt{𝗐}=\frac{c_2}{50}\frac K{K_{𝖼}^5}\sqrt{𝗐}\le\frac{c_2}{50}K_{𝖼}^{-4}\sqrt{𝗐}`$. This is at most half of the first term $`\frac{c_2}{25}K_{𝖼}^{-4}\sqrt{𝗐}`$ of the old sum.
* Gain for each of the other $`n_b-1`$ bad indices: $`\frac1{25}c_1K_{𝖼}^{-4}r_1^4\sqrt{𝗐}=1.6\cdot10^{-9}\,c_1c_2^2K_{𝖼}^{-14}\Lambda^{-2}\sqrt{𝗐}`$. The remaining half of the first term is larger than this.
* Loss for each of the $`n_b`$ bad indices: $`0.21K2^{-m}\le0.21\cdot10^{-9}\,c_1c_2^2K_{𝖼}^{-14}\Lambda^{-2}\sqrt{𝗐}`$ by (A4'). So the difference is positive.

### 3.5 Hidden dependence on $`m`$ or on the weights

There is none. The dimension enters only through $`m+1\le K`$ terms, $`m+1\le K`$ steps and $`|\xi|\le\frac15K^{1/2}`$. The weights enter only through $`𝖼_k\ge1`$, $`𝖼_0=1`$ and $`𝖼_k\le𝖢`$.

---

## 4. Second derivation of the critical step: Lemma 34.4(b) with weights

The text uses the whole length $`L_1`$. I use a window $`[0,T]`$ with a free $`T\le L_1`$; this gives an independent proof with a better power of $`𝖢`$.

Let $`\mu=\min(|a|,|b|)\le\frac14`$. On $`[0,T]`$ both forms deviate from $`a`$ and $`b+sb'`$ by at most $`\delta_T=(6𝖢Tℐ)^{1/2}`$. If $`\mu^2<1000\,\delta_T^2`$, then $`ℐ>\mu^2/(6000\,𝖢T)`$. Otherwise the second case of the text, with (34.12) on $`[0,T]`$, gives $`ℐ\ge0.0006\,𝗐T\mu^4`$. So for every $`T\le L_1`$
```math
ℐ\ge\min\Big(\frac{\mu^2}{6000\,𝖢T},\ 0.0006\,𝗐T\mu^4\Big).
```
The two terms are equal at $`T_*=L_1/(\sqrt{3.6\,𝖢}\,\mu)`$.

* If $`3.6\,𝖢\mu^2\ge1`$, take $`T=T_*`$: $`ℐ\ge0.000316\,𝖢^{-1/2}\sqrt{𝗐}\,\mu^3`$.
* If $`3.6\,𝖢\mu^2<1`$, take $`T=L_1`$: $`ℐ\ge0.0006\sqrt{𝗐}\,\mu^4`$.

As $`\mu\le\frac14`$, always $`ℐ\ge0.0006\,𝖢^{-1/2}\sqrt{𝗐}\,\mu^4`$, that is $`\mu\le6.4\,𝖢^{1/8}\eta^{1/4}`$. The descent gives
```math
ℐ\ge(12.8)^{-4}K^{-4}𝖢^{-1/2}\sqrt{𝗐}\,|y|_\infty^4\qquad\text{if }|y|_\infty\ge2K|e|_\infty .
```
This is stronger than the bound $`160^{-4}K^{-4}𝖢^{-2}`$ of the text and confirms it. Nothing in the text has to be changed for this.

---

## 5. Subsections 51.1 to 51.4

### 5.1 Parameters

*Order of the choices.* $`\kappa_*`$ is absolute; then $`\kappa`$; then $`\varepsilon`$, small depending on $`\kappa`$; $`\ell,\lambda,\rho,\beta`$ from $`\varepsilon`$; $`𝗎,𝗐,\Lambda`$ from $`\varepsilon,\kappa`$; then $`m`$; then $`K`$ and $`𝖢=K^{1/2}`$. The weights $`𝖼_j`$ do not depend on $`m`$. There is no circle: $`𝗎,𝗐,\Lambda`$ are defined with $`\rho,\beta`$, not with $`K`$, and (51.2) is checked afterwards.

*Size of $`m`$.* $`\beta\log\frac9{\kappa\rho}=64(\ell+1)^{1/2}\big[\log\frac9\kappa+\frac{\log2}8\lambda^2\big]`$, so $`m\le\frac\ell{2\log2}+C'\ell^{1/2}(\log\ell)^2`$ with $`\frac1{2\log2}=0.7213`$. Hence $`K\le\ell`$ for small $`\varepsilon`$ is correct.

*(51.2).* For $`j\le m+1`$ we have $`j+1\le K\le\ell`$. So $`\beta_j\le64(j+1)^{1/2}\le\beta`$, $`\lambda_j\le\lambda`$ and $`\rho_j\ge\rho`$, $`𝖼_j\le(j+1)^{1/2}\le K^{1/2}=𝖢`$. The last inequality of (51.2) has the left side $`\varepsilon\exp(O(\ell^{1/2}(\log\ell)^2))`$.

*Size of $`\varepsilon_0`$.* I tested all inequalities of 51.1, 51.3 and 51.4 in logarithmic form with 800 digits, for $`\kappa`$ between $`10^{-30}`$ and $`1`$ and with $`10^8`$ in the place of the absolute constants $`C`$. All hold from about $`\ell=10^{12}`$ on, except (47.1), which needs about $`\ell=10^{38}`$ for this choice of the parameters. This agrees with the remark in 51.7 that $`\varepsilon_0`$ is extremely small; it is not an error.

### 5.2 Slow variables

* The supports of the $`S_k`$ are disjoint and $`|S_k|^2=256\,𝖼_k`$, so $`|\Delta(P)|^2=256|P|_{𝖼}^2`$. $`J^0`$ is constant on each support, $`\sum_n(S_k)_n=0`$, and $`b_m`$ is outside the supports; so $`J^0\perp\Delta(P)`$. The factors agree: $`\frac3{1536}=\frac1{512}`$ and $`\frac{256}{512}=\frac12`$.
* $`\sum_nn^3k_n=0`$ for all exponents, because $`r_j\ge5`$. So the phases $`(2\pi n)^3t`$ drop out, also in monomials which contain blocks of different lengths. All monomials of $`R_j`$ have the same modulus.
* The powers of $`\kappa`$ and the signs in (51.4), and (51.3), are right. $`J_{b_m}`$ is constant, because no monomial which is present on $`h_E`$ contains the phase of $`b_m`$.
* On the open set $`\{|P_k|<1.1\rho_k\text{ for all }k\}`$ the truncated Hamiltonian is the true one minus a constant. The orbit satisfies $`|P_k|\le1.04\rho_k`$. So along the orbit the equations are the true ones.

### 5.3 The hypotheses

* **(A1)** There are at most $`3\beta`$ factors in $`U_j`$ and $`5\beta`$ in $`W_j`$, each between $`\rho`$ and $`9`$, and the powers of $`\kappa`$ are at most $`3\beta`$ and $`5\beta`$. $`\Lambda𝗎\ge\frac\varepsilon{1536}9^{3\beta}`$, and $`\Lambda𝗐=\frac\varepsilon{1536}9^{5\beta}`$ exactly.
* **(A2'), first derivatives.** $`\kappa\tilde J(P)`$ satisfies the hypothesis of Proposition 50.1 for every $`P`$, including the mode $`b_m`$. As $`\beta_j=64\,𝖼_j`$, the factor $`\beta_j`$ of (50.1) is exactly the weight, up to the constant 64. In the norm $`|\cdot|_{𝖼*}`$ this gives $`C\kappa^{1/2}(\sum_k𝖼_k\rho_k^2)^{1/2}\le C\kappa^{1/2}`$. After division by $`𝖼_k`$ the error of $`P_k`$ is $`C\kappa^{1/2}\rho_k`$ without $`\beta_j`$; this is what (51.7) and (51.8) need.
* **(A2'), second derivatives of $`V_3`$ as a quadratic form.** First part: $`\xi=\sum_k\pi_k\Upsilon_0'S_k`$ has $`|\xi|^2=256\sum_k𝖼_k(\Upsilon_0')^2\pi_k^2\le C|\pi|_{𝖼}^2`$, and $`\|\partial^2V_3(\kappa\tilde J)\|\le C\kappa`$ by (44.1). Second part: diagonal, entries at most $`C𝖼_k\kappa^{1/2}`$. Both are small relative to $`|\pi|_{𝖼}^2`$ with absolute constants.
* **(A2'), the functions $`U_j,W_j`$.** $`|\cdot|_{𝖼*}\le|\cdot|\le|\cdot|_{𝖼}`$ points in the right direction in all three places.
* **(A3')** All summands of $`V`$ are nonnegative, $`V\le6K\Lambda𝗎`$ and $`|\partial_PV|\le C\beta\rho^{-1}V`$. Correct.
* **(A4')** $`r_e=(\kappa\rho)^{\beta/2}\le\rho^{32}`$ since $`\beta\ge64`$; $`K_{𝖼}^{15}=K^{75/4}\le\ell^{20}`$ since $`K\le\ell`$; the condition on $`2^{-m}`$ is the choice of $`m`$. Correct.

### 5.4 The orbit

* **(51.8)** $`|P_k-(P_i)_k|\le|P-P_i|_{𝖼}\le\delta_*\le\frac\rho{100}\le\frac{\rho_k}{100}`$ uses $`𝖼_k\ge1`$, and (51.7) is divided by $`𝖼_k`$. Correct. $`0\le(v_i)_k\le2^{-j}\le\rho_j`$ gives $`|P_k|\le1.04\rho_k`$.
* **Compactness.** $`𝒱_\kappa`$ is closed with uniformly small tails in every $`h^p`$, so it is compact there. A set which is compact in every $`H^p`$ is compact in $`C^\infty`$ (diagonal sequence). $`C_p`$ does not depend on $`\kappa`$: $`d\Psi^{-1}`$ is bounded on the convex compact set $`𝒱_1\ni0`$, and the segments from $`0`$ to $`v\in𝒱_\kappa`$ stay in it.
* **(ii)** $`S(Y_0)=\{2i+1:64\le i<128\}`$ is the set of all 64 odd numbers from 129 to 255, and $`J_n=6\pm2P_{y_0}`$ for each of them. $`P_{y_0}`$ goes from at most $`0.02`$ to at least $`0.70\cdot\frac12-0.02=0.33`$. So every one of these actions changes by at least $`0.62\,\kappa`$, and $`0.6\,\kappa`$ is right.
* **Time.** $`4^m\le4c_*^{-2}\ell^{40}\Lambda^4𝗐^{-1}`$ by the minimality of $`m`$, and $`\log(\varepsilon4^m)\le C'\ell^{1/2}(\log\ell)^2`$. With $`\sigma_1\le4\pi4^m`$ this gives (47.1).
* **Last paragraph, $`\varepsilon T_\varepsilon\ge\ell^{40}`$.** I checked each number. $`d_0`$ grows by $`2\pi2^m(2^{m-1}+1)\ge\pi4^m`$; the points $`\xi_i`$ lie in $`\{z=0\}`$, so they do not matter. $`\frac12|P|_{𝖼}^2\le\frac12+\frac1{100}`$ gives $`|P|_{𝖼}\le\sqrt{1.02}<1.01`$, and $`𝖼_{d_0}=1`$ gives the speed at most $`1.02`$. So $`\sigma_1\ge\frac\pi{1.02}4^m\ge3.07\cdot4^m`$. $`4^m\ge c_*^{-2}\ell^{40}\Lambda^4𝗐^{-1}\ge\ell^{40}𝗐^{-1}\ge1536\,\ell^{40}\varepsilon^{-1}`$. So $`T_\varepsilon\ge3\ell^{40}/(\kappa\varepsilon)`$. **Correct.**

*"As in" references.* "As in 45.2, 45.3, 45.4 and 36.6" are really the same arguments. The differences are only the ones the text gives: number of factors $`5\beta`$ instead of a constant, hence $`\beta,\beta^2`$ in (51.6); weights in the norms; block lengths which depend on $`j`$. $`\vartheta(0)=0`$ is allowed because $`X(0)=0`$.

---

## 6. Section 47 and the sheet

* **Corollary 17.1.** A neighbourhood of $`0`$ in $`C^\infty`$ contains $`\{\|u\|_p<R\}`$ for some $`p,R`$, because the norms increase with $`p`$. $`0.6\kappa\ge\kappa^2`$ for $`\kappa\le\frac12`$, and $`\exp(\ell^{2/3})\le\varepsilon^{-b}`$ for small $`\varepsilon`$. Correct.
* **Comments 1 and 2.** Correct. $`F`$ belongs to the class of [HK] (4.1), so a stability theorem for all functionals of the class is refuted by one of them. The wording is careful: nothing is claimed for every single functional.
* **Comment 3.** Every sentence is proved or marked as unknown, apart from F1. $`I_n(u_0^*)\ge\kappa(6-2.08)\rho_j`$ on the supports, so infinitely many actions are really of the size $`\exp(-c(\log n)^2)`$. The lower bound for $`\Xi_j`$ holds for every choice of $`r_j`$: with $`𝖱=r_j+1`$ and $`q=\log_2\frac{\theta N}{10}`$ we have $`\log_2\Xi_j\ge\frac{𝖱(𝖱-1)}2-𝖱q\ge-\frac12(q+\frac12)^2`$. The conclusion is limited to "in the proof", as it should be.
* **Comment 4.** I checked comments 2, 3 and 5 to 7 of 42.2 one by one. The lowest degree is $`130`$, from the $`j`$ with $`|S(Y_{j+1})|=64`$; every monomial of this part contains 65 different modes, so the argument with $`u=\cos2\pi x`$ applies. "Only in $`H^2`$" is right: $`n^{2p+1-5}`$ is bounded for $`n\to\infty`$ only if $`p\le2`$.
* **Comment 5 against arXiv:2610.34601v3.** The report is accurate.
  * Theorem 2.2: Assumption 2.1 asks for analyticity at two regularity levels and for a strong solution on $`[0,T_0/\varepsilon]`$ with a bound in $`h^{\sigma+1}`$. The conclusion is $`C_\delta(r_0^2+\varepsilon^{2\delta})`$ in the weighted $`\ell^1`$ norm for $`0<\delta<\frac14`$. The constants depend on $`\delta`$, $`A`$, $`T_0`$ and other data.
  * Corollary 7.5(3): densities $`f(x,u)`$, smooth in $`x`$ and analytic in $`u`$; smooth data bounded in $`H^{N+1}`$; every fixed $`T_0`$; small $`r_0`$ and $`\varepsilon`$.
  * Longer times: Theorem 6.2 needs $`r_0\le C_0\varepsilon^\kappa`$; Theorem 6.4 gives $`\varepsilon^{-1}\max\{\varepsilon,r_0^{1/\delta}\}^{-\alpha}`$, which for fixed $`r_0`$ is of order $`\varepsilon^{-1}`$; Corollary 6.5 needs $`r_0=O(\varepsilon^{1/4})`$; Corollary 7.6 needs $`r_0=o(\varepsilon^\delta)`$. So "only if $`r_0\to0`$" is right for general $`F`$. (For the Gardner equation there are bounds for all times, so the words "for general $`F`$" are needed.)
  * Kuksin's statement of 2008 is reported as in Section 1.3 of [H].
  * "Does not contradict" is justified, see F3. By F2 there is no conflict even if Huang's bound for some large finite set of gaps is smaller than $`0.6\kappa`$.
* **Sheet.** "A bound $`o(1)`$ for these changes that holds for all functionals of this kind … is impossible" is not too strong: it is refuted by one functional. "Uniformly for smooth data in a ball" is needed and present, since the initial values depend on $`\varepsilon`$.

---

## 7. Numerical tests (illustration, not proof)

(A4') needs $`m\ge303`$ and cannot be reached numerically. The tests concern the formulas and the mechanism with moderate parameters. The scripts and outputs are in the folder `checks/part-9-a`.

1. **`check_numbers.py`, exact integers.** (N1) to (N3) for $`j<2.2\cdot10^6`$; (49.3) with exactly $`r_j`$ vanishing moments, also for $`r_j=6,7,8,10`$; $`|D_j|^2=256𝖼_j`$; $`S(Y_0)`$; resonance, moduli and powers of $`\kappa`$ at the changes of the block length ($`j=4094`$ and $`16382`$); (D1) to (D3) with weights. All correct.
2. **`barrier_test.py`, Lemma 34.4 with weights.** 1560 minimisations of the functional to leading order in the transversal part of the tangent, $`𝖢`$ up to 256. The bound of the text holds with a factor of at least $`2.5\cdot10^6`$. The minimum of $`\eta\,𝖢^{1/2}/\mu^4`$ is $`0.062`$, against the $`0.0006`$ of my derivation. For large $`𝖢\mu^2`$ the minimum scales like $`𝖢^{-1/2}`$, so $`𝖢^{-1/2}`$ is the right power there.
3. **`chain_min.py`, minimal chains with constant $`U_j,W_j`$ and weights up to 4** ($`m=3,4`$). Along each segment $`P`$ is close to $`\mu_i𝖼^{-1}v_i`$ (largest distance $`0.04`$ to $`0.06`$ for $`m=4`$, $`𝗎=𝗐=0.05`$), and at a distance of at least $`0.25`$ from the direction without weights. $`P_{y_0}`$ goes from $`0`$ to $`0.3925`$; $`\frac{\mu_N}2=0.3927`$.
4. **`corner_min.py`, Step 1 at one lattice point** ($`𝖢=1,4,16`$). The minimal $`\xi_i`$ tends to $`0`$ as $`m`$ grows: $`|y(\xi_i)|_\infty`$ falls from $`1.35`$ at $`m=3`$ to $`0.16`$ at $`m=9`$ ($`𝖢=1`$), and from $`1.25`$ to $`0.043`$ at $`m=11`$ ($`𝖢=4`$). For $`m=1`$ the curve cuts the corners, as expected: $`2^{-m}`$ has to be small against $`\sqrt{𝗐}`$.
5. **`chain_weights.py`, the reduced system (51.4) with weights.** $`m=3`$, blocks $`\beta=(16,32,32,64,64)`$, weights $`(1,2,2,4,4)`$, amplitudes $`U_j(P),W_j(P)`$ as in (51.4), without $`V_3`$, 353 modes up to 839. The boundary value problem from $`X=0`$ to $`g_5`$ converges with an energy error of at most $`3\cdot10^{-11}`$. For $`\varepsilon=0.3`$: $`|P-P_i|_{𝖼}\le0.104`$ everywhere and at most $`0.006`$ in the middle thirds of the segments; $`P_{y_0}`$ goes from $`0.000`$ to $`0.410`$.
6. **The full system against (51.4).** The vector field of all monomials of (49.4) agrees with (51.4) at 200 random points up to $`1.4\cdot10^{-12}`$. Integration of the full system in 12 windows along the orbit agrees up to $`7\cdot10^{-9}`$. This includes neighbouring blocks of different lengths. (The orbit is strongly hyperbolic, so the full system cannot be followed over its whole length.)
7. **`param_check.py`.** All inequalities between the parameters, see 5.1.

---

## 8. What I did not check

* Lemma 49.1, Proposition 50.1, 51.5 to 51.7: only read (auditor 2). Theorem 17(iii) and the limit in (i) depend on them.
* The numbered statements of Parts 6 and 8 that are quoted, and the theorems in [HK], [K], [KMMT]: taken as given. The proof of Proposition 34.1 was checked, since Section 48 repeats it.
* The proofs in Huang's paper: only hypotheses and conclusions were compared.
* Explicit values of $`\kappa_*`$ and $`\varepsilon_0`$.
