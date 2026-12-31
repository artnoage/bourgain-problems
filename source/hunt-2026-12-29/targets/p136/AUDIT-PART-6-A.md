*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of Part 6 of the note (now `NOTE-PART-6.md` and `NOTE-PART-6-2.md`), Section 34. Findings M1 to M5 and the remark O1 are carried out in the published version of the note; the proof in Section 5 of this report is now Section 34.7 of the note. sha256 of the original report: 383e0c30f11d1c6af27d48808fc32ff8fa842bf5d050f102b6da8eb558b6b98a.*

# Audit A of Part 6: Section 34 (orbits along a network of lines)

Object: the audited version of Part 6 of the note, 65365 bytes, sha256 `dcf564f2...220de00` (checked). Date: 31 December 2026. This audit was written by an AI agent; no human has checked it.

**Section 34 as a whole: VALID WITH MINOR FIXES.**

I re-derived every formula, lemma and step of Section 34 and recomputed every constant. I found no error and no gap. No statement, constant or argument has to be changed. The one fix that matters is in Lemma 34.2: its proof uses standard facts of Finsler geometry that are neither proved nor cited. A complete proof for insertion is in section 5. The other fixes are clarifications of wording.

## 1. Verdicts

| Item | Verdict |
|---|---|
| 34.1: forms, vectors v_i, (D1) to (D3), points P_i, consistency of (A1) to (A4) | VALID |
| (34.5), (34.6), (34.7) | VALID |
| Lemma 34.2 | VALID WITH MINOR FIXES (M1) |
| Lemma 34.3, with (34.8) and (34.9) | VALID |
| Lemma 34.4 (a), (b), (c), with (34.10) to (34.12) | VALID |
| Lemma 34.5 | VALID |
| Lemma 34.6, with (34.13) | VALID |
| 34.6, Step 1 | VALID |
| 34.6, Step 2 and Conclusion | VALID |
| Proposition 34.1 | VALID (it uses Lemma 34.2, see M1) |
| **Section 34 as a whole** | **VALID WITH MINOR FIXES** |

My part contains no theorem and no corollary.

## 2. Findings

All findings are minor. None of them affects a later step.

**M1. Lemma 34.2.**
- *What is wrong.* The lemma is true and the sketch of the proof is correct. But the existence of minimal curves for a non-reversible metric and the smoothness of Lipschitz minimizers are used without proof and without reference. The header of Part 6 says that, apart from [HK] and [KM], "everything else is proved here, by hand".
- *How serious.* Minor; these are classical facts and their hypotheses are satisfied.
- *Correction.* Cite a textbook for the Hopf–Rinow theorem and the regularity of geodesics of non-reversible Finsler metrics, or insert the proof in section 5.

**M2. (A2).** The norm of $`\partial_P^2𝖧-\mathrm{Id}`$ is not named. It is used as the operator norm (constants 0.495 and 0.505), and 36.5 verifies it in this norm. *Correction:* add "(operator norm)".

**M3. (A4).** With $`c_*\approx3.55\cdot10^{-44}`$ the conditions in (A4) are compatible only for $`m\ge303`$ (checked in rational arithmetic). For smaller $`m`$ the proposition is true but empty. This is harmless, because $`m\to\infty`$ in the application. *Suggested sentence:* "(A4) can hold only for $`m\ge303`$. For such $`m`$ the hypotheses are consistent, for example $`𝗁=\frac12|P|^2`$, $`\Lambda=1`$, constant $`U_j=𝗎`$, $`W_j=𝗐`$ with $`\sqrt{𝗐}=2^{-m}K^{15}/c_*`$ and $`𝗎=(20K)^4𝗐`$."

**M4. 38.4, item 2 (comment on Section 34).** "$`G_i`$ vanishes exactly on the line in direction $`v_i`$" is false if it is read as a statement about the zero set of $`G_i`$. All $`G_i`$ have the same zero set: all $`e_j\in2\piℤ`$, and for every $`j`$ $`A_j\in2\piℤ`$ or $`B_j\in2\piℤ`$. It contains the lines in all directions $`v_k`$ through all points of $`2\piℤ^n`$. *Corrected text (this is what the proof uses):* "$`V(P,\cdot)`$ vanishes identically on the line $`g_i+ℝv_i`$, for every value of $`P`$."

**M5. (D1), optional.** If $`\theta_j(x_i)=2^{-j-1}`$, both $`A_j`$ and $`B_j`$ vanish at $`v_i`$, and $`\varsigma_{i,j}`$ is not unique. Either choice works: then $`b'=0`$ in Lemma 34.4, and (34.12) covers this case.

## 3. Line-by-line check

**(a) 34.1.**
- $`\theta_{j+1}\in[0,2^{-j-1}]`$, it is 1-Lipschitz, and it maps the grid $`2^{-m}ℤ`$ to itself up to $`j+1=m+1`$, because only $`2^0,\dots,2^{-m}`$ occur. So $`\theta_m(x_i)\in\{0,2^{-m}\}`$ and $`\theta_{m+1}(x_i)=0`$.
- (D1): $`\theta_{j+1}=\theta_j`$ gives $`A_j(v_i)=0`$, and $`\theta_{j+1}=2^{-j}-\theta_j`$ gives $`B_j(v_i)=0`$.
- (D2): $`\frac43+\frac14+\frac13=\frac{23}{12}`$, with root 1.3844.
- (D3): the $`d_j`$ and $`y_{m+1}`$ do not change, so the difference is at most $`\sqrt{m+1}\,2^{-m}`$.
- $`P_i`$ exists and is unique, because $`\partial_P^2𝗁\ge0.99`$. Since $`𝗁(0)\le0.01<\frac12`$, the multiplier exists and $`\mu_i>0`$.
- $`a_i\in[0.97995,1.01995]`$, $`\mu_i\ge0.7068`$, $`\delta_*\le0.0281`$.
- The hypotheses are consistent with each other for $`m\ge303`$, see M3.

**(b) Lemma 34.2.**
- $`𝖧(\cdot,X)`$ is strictly convex for every $`X`$, because (A2) is assumed for $`𝖧`$ and not only for $`𝗁`$. The dependence of $`V`$ on $`P`$ does no harm.
- $`𝖧(0,X)\le0.01<\frac12`$. So 0 is an interior point of $`𝒟_X`$, and $`\partial_P𝖧\ne0`$ on the boundary.
- $`\{|P|^2\le0.98\}\subset𝒟_X\subset\{|P|^2\le1.02\}`$ gives (34.5), hence completeness in both directions.
- The change of parameter from the $`ℒ`$-length to $`\sigma`$ is increasing (section 5), so the orientation is right.

**(c) (34.6), (34.8), Lemma 34.3.**
- (34.6): $`1.02/0.99=1.0303\le1.04`$.
- (34.8): $`\sqrt V`$ has the Lipschitz constant $`\frac12\cdot10^{-2}`$, also at zeros of $`V`$ (use $`\sqrt{V+\epsilon}`$); $`101\cdot0.005^2=0.002525\le0.003`$.
- Lemma 34.3 (a): the bound for $`𝖧(P_i+\beta,X)`$ is $`\frac12-0.0177\chi-0.005G\le\frac12`$, and $`\beta\cdot v\ge0.792G+0.0392\chi`$. Both hold for all $`\chi\in[0,2]`$, so for every angle $`\phi\in[0,\pi]`$.
- Lemma 34.3 (b): $`1.01/0.979=1.0317\le1.04`$, $`0.5\cdot0.492/1.02=0.2412\ge0.24`$, $`1/(4\cdot0.24)=1.0417\le1.05`$.

**(d) Lemma 34.4.**
- (a): the two cases give the constants $`\frac1{10}`$ and $`\frac1{40}`$.
- *Phases modulo $`2\pi`$.* $`g\in2\piℤ^n`$, so the phases at $`g+\xi`$ are $`a`$ and $`b`$ modulo $`2\pi`$, and only $`1-\cos`$ is used.
- *Orientation.* The curve is read from the point $`g+\xi`$. For $`\iota=-1`$ only the sign of $`b'`$ changes, and (34.12) holds for all real $`b'`$.
- *Sizes.* $`\delta=\sqrt3\sqrt{2\eta}`$, and $`|a|,|b|\le0.2+\frac1{60}<\frac14`$.
- *(34.12), slow and fast phases.* If $`x\le|b|/4`$, the integrand is at least $`0.1b^2`$. Otherwise the mean value is at least $`1-|\sin x|/x\ge0.15\min(1,x^2)`$, because $`\frac16-\frac1{120}=0.1583`$ and $`1-\sin1=0.1585`$; and $`0.15/16=0.009375\ge0.009`$.
- *(34.11).* $`\sqrt{6000}=77.5\le80`$ and $`1700^{1/4}=6.42\le7`$.
- *The chain.* In both cases $`|y_j|\le|y_{j+1}|+|e|_\infty+80\eta^{1/4}`$. The start is $`|y_{m+1}|=|e_m|`$, and there are $`m+1`$ steps. So $`r\le K|e|_\infty+80K\eta^{1/4}`$.
- (c): $`2K|e|_\infty\le|y|_\infty`$ follows from $`2Kr_e\le\frac1{10}`$. All four cases are right.
- *Both functionals at $`g_i`$.* $`ℐ_{i-1}`$ at $`g_i`$ is the case of index $`i-1`$ with $`g=g_{(i-1)+1}`$. The forms $`\varsigma_{i-1,j}`$ and $`\varsigma_{i,j}`$ may differ, but (34.11) is symmetric in the two forms.

**(e) Lemma 34.5.**
- $`𝗅\ge4L_1`$, so the corrections at the two ends do not overlap.
- The mixed terms of $`\xi_e`$ and $`\xi_y`$ are treated by $`(x+y)^2\le2x^2+2y^2`$, both in $`\int|\tau|^2`$ and in $`\varsigma_{i,j}^2`$.
- With $`𝗐L_e\le\sqrt{𝗎}`$ the coefficients in $`\int G_i`$ are $`\frac16+\frac83=\frac{17}6`$ and $`\frac83`$, both at most 3.
- (34.9) may be used, because $`\cos\phi\ge\frac12`$. The total is $`2(2.0202+3.03)=10.1\le25`$, and $`E_+\le25.25K\Lambda\sqrt{𝗐}`$ on $`𝒢`$.

**(f) Lemma 34.6.**
- $`|\gamma|\ge2\pi2^m-\frac25K^{1/2}\ge2L_1`$, and $`ℰ_i(\gamma)\le50.5K\Lambda\sqrt{𝗐}`$.
- (34.13) follows from the convexity in $`P`$ and $`𝖧(P_i,X)=\frac12-G_i`$.
- $`|\partial_XV|\le8.53K\Lambda𝗎\le1`$, so $`f=|P-P_i|`$ is 1-Lipschitz.
- The $`\sigma`$-length is at least $`2L_1/1.02`$, much larger than $`M`$. So there is a one-sided interval of length $`M/2`$ at the maximum, also if the maximum is at an end point.
- $`8\cdot51/0.495=824.3\le825`$, and $`825^{1/3}=9.38\le9.4`$.
- $`\frac{d}{d\sigma}z\ge0.651`$, so $`z`$ is strictly increasing and the $`\sigma`$-length is at most $`4\pi2^m`$.

**(g) 34.6.**
- *Existence of the minimum.* $`𝖽`$ is Lipschitz by (34.5), and $`𝒢^N`$ is compact.
- *Counting.* A bad corner $`i`$ uses the initial arc of $`\gamma_i`$ and the final arc of $`\gamma_{i-1}`$. The two arcs of one curve are disjoint, and the rest of the curve has excess $`\ge0`$. So nothing is counted twice.
- *Ends.* If $`i_-=1`$ or $`i_+=N`$, the neighbour is $`\xi_0=0`$ or $`\xi_{N+1}=0`$, which lies in $`𝒢'`$. The indices $`0,\dots,N`$ of $`P_i`$ suffice.
- *Linear terms.* With $`\zeta_i=\xi_i-\xi_i^*`$, which vanishes outside $`[i_-,i_+]`$, summation by parts gives $`\sum P_i\cdot(\zeta_{i+1}-\zeta_i)=\sum(P_{i-1}-P_i)\cdot\zeta_i`$.
- *Positivity.* $`25\cdot5000^2=6.25\cdot10^8`$. The barrier of each further bad corner exceeds the linear term by the factor 7.6.
- *Step 2.* The minimal curve from $`X_-`$ to $`X_+`$ meets $`\{z=z(g_i)\}`$ by the intermediate value theorem. Its length is at most $`2.09\varrho`$, and Step 1 gives $`X^*-g_i\in𝒢`$. The replacement of one corner is admissible, and the comparison of the lengths is correct.
- *Conclusion.* $`P`$ is determined by $`X`$ and the direction of $`X'`$, so (34.4) holds on every interval, end points included. $`N+1=2^{m-1}+1\le2^m`$ gives $`\sigma_1\le4\pi4^m`$.

**(h) Dimension.** The dimension enters only at the following places, always through $`K`$:
- $`\sqrt{m+1}`$ in (D3) and (34.6);
- $`|\xi|\le\frac15K^{1/2}`$, $`|\xi_e|^2\le K|e|_\infty^2`$ and $`|\xi_y|^2\le K|y|_\infty^2`$;
- the sums over $`j`$ in (34.7), in Lemma 34.5 and in $`|\partial_XV|`$;
- the $`m+1`$ steps of the chain in Lemma 34.4 (b).

(A2) and (A3) are hypotheses on the full gradient and the full Hessian, and 36.5 verifies them in this form, with factors $`K^{7/2}`$ and $`K^7`$. I found no hidden factor.

## 4. Second derivations

### 4.1 Lemma 34.4 (b) by time averages, without (34.12)

Let $`\eta=ℐ/\sqrt{𝗐}=L_1ℐ\le1`$, and $`r=|y|_\infty`$. Fix $`j`$, and use $`a,b,b',\delta=\sqrt{6\eta}`$ as in the text.

1. *Averages.* Let $`p_j(s)=(1-\cos A_j)(1-\cos B_j)`$ along $`\gamma`$. By (34.7) $`𝗐\int_0^{L_1}p_j\,ds\leℐ`$, so the mean value of $`p_j`$ is at most $`\eta`$. Hence $`S=\{s:p_j(s)\le4\eta\}`$ has measure at least $`\frac34L_1`$.
2. *On* $`S`$ one of the factors is at most $`2\sqrt\eta`$. As $`1-\cos t\ge\frac2{\pi^2}\,\mathrm{dist}(t,2\piℤ)^2`$, one of the phases $`A_j,B_j`$ has distance at most $`\pi\eta^{1/4}`$ from $`2\piℤ`$.
3. *Transport to $`s=0`$.* Let $`\epsilon=\pi\eta^{1/4}+\sqrt{6\eta}\le5.6\,\eta^{1/4}`$. For every $`s\in S`$, $`a`$ or $`b+sb'`$ has distance at most $`\epsilon`$ from $`2\piℤ`$.
   - If this holds for $`a`$ at one $`s\in S`$, then $`|a|\le\epsilon`$, because $`|a|\le\frac14`$.
   - Otherwise it holds for $`b+sb'`$ for all $`s\in S`$. If $`\epsilon\ge\frac14`$, then $`|b|\le\frac14\le\epsilon`$.
   - Let $`\epsilon<\frac14`$ and $`\ell_0=|b'|L_1`$. The values $`b+sb'`$, $`s\in S`$, fill a set of measure at least $`\frac34\ell_0`$. It is contained in the intervals $`[2\pi k-\epsilon,2\pi k+\epsilon]`$, of which at most $`1+\frac{\ell_0+2\epsilon}{2\pi}`$ are met. So $`\frac34\ell_0\le2\epsilon\big(1+\frac{\ell_0+2\epsilon}{2\pi}\big)`$, hence $`\ell_0\le3.3\epsilon<0.83`$. Then $`|b+sb'|<\pi`$ for all $`s`$, and $`|b|\le\epsilon+\ell_0\le4.3\epsilon`$.

   In all cases $`\min(|a|,|b|)\le4.3\epsilon\le25\,\eta^{1/4}`$.
4. *Chain.* $`|y_j|\le|y_{j+1}|+|e|_\infty+25\eta^{1/4}`$ and $`|y_{m+1}|\le|e|_\infty`$. So $`r\le K|e|_\infty+25K\eta^{1/4}\le\frac r2+25K\eta^{1/4}`$, and $`\eta\ge(50K)^{-4}r^4`$.

This is (b), with $`50^{-4}`$ in place of $`160^{-4}`$.

### 4.2 Step 1 as a discrete minimization problem

For $`\xi,\xi'\in𝒢`$ let $`c_i(\xi,\xi')=𝖽(g_i+\xi,g_{i+1}+\xi')-P_i\cdot(g_{i+1}+\xi'-g_i-\xi)`$. Summation by parts with $`\xi_0=\xi_{N+1}=0`$ gives, with a constant $`C_0`$,
```math
\Sigma(\xi_1,\dots,\xi_N)=C_0+\sum_{i=0}^Nc_i(\xi_i,\xi_{i+1})+\sum_{i=1}^N(P_{i-1}-P_i)\cdot\xi_i .
```
Let
```math
\beta_2=\tfrac1{50}c_2K^{-4}\sqrt{𝗐},\qquad\beta_1=\tfrac1{50}c_1K^{-4}r_1^4\sqrt{𝗐},\qquad\kappa_0=0.21K2^{-m},
```
and let $`\beta(\xi)=\beta_2`$ on $`\partial𝒢`$, $`\beta(\xi)=\beta_1`$ on the rest of $`𝒢\setminus𝒢'`$, and $`\beta(\xi)=0`$ on $`𝒢'`$. The lemmas say:
- $`c_i(\xi,\xi')\ge\beta(\xi)+\beta(\xi')`$ (two disjoint end arcs, Lemma 34.4 (c));
- $`0\le c_i(\xi,\xi')\le E_+(\xi)+E_+(\xi')`$ (Lemma 34.5);
- $`|(P_{i-1}-P_i)\cdot\xi|\le\kappa_0`$ on $`𝒢`$;
- $`2\sup_{𝒢'}E_+\le100K\Lambda r_1^2\sqrt{𝗐}=\beta_2`$, by the choice of $`r_1`$.

Let $`B`$ be the maximal block of bad indices that contains $`i_0`$, and let $`\xi^*`$ be the chain with zeros on $`B`$. In $`\sum c_i`$ every $`\beta(\xi_i)`$, $`i\in B`$, occurs twice, from $`c_{i-1}`$ and from $`c_i`$. The good neighbours of $`B`$ contribute at most $`2\sup_{𝒢'}E_+\le\beta_2`$ to the new sum. So
```math
\Sigma(\xi)-\Sigma(\xi^*)\ \ge\ 2\beta_2+2(|B|-1)\beta_1-\beta_2-|B|\kappa_0\ =\ (\beta_2-\kappa_0)+(|B|-1)(2\beta_1-\kappa_0).
```
By (A4) $`\kappa_0<2\beta_1/7.6`$, and $`2\beta_1<\beta_2`$. So the right side is positive for every length of the block, which contradicts minimality.

### 4.3 Lemma 34.4 (a)

Let $`f(s)=\min\big(\mathrm{dist}(e_j(\gamma(s)),2\piℤ),1\big)`$. Then $`|f'|\le\sqrt5\sin\phi`$, and the integrand of $`ℐ`$ is at least $`\frac1{10}f'^2+0.4\,𝗎f^2\ge0.2\sqrt{𝗎}\,|(f^2)'|`$. With $`f_0=\min_{[0,L_e]}f`$ this gives $`ℐ\ge\sqrt{𝗎}\max\big(0.2(e_*^2-f_0^2),\,0.4f_0^2\big)\ge\frac2{15}\sqrt{𝗎}\,e_*^2`$, which is more than $`\frac1{40}\sqrt{𝗎}\,e_*^2`$.

## 5. Corrected text for M1: proof of Lemma 34.2

*Regularity of $`ℒ`$.* Let $`v\ne0`$. The maximum of $`P\cdot v`$ on $`𝒟_X`$ is attained at exactly one point $`p=p(X,v)`$, and $`p`$ is characterized by $`\partial_P𝖧(p,X)=\lambda v`$, $`𝖧(p,X)=\frac12`$, $`\lambda>0`$. The linearization of these equations in $`(p,\lambda)`$ is injective: if $`\partial_P^2𝖧\,\delta=\mu v`$ and $`v\cdot\delta=0`$, then $`\delta\cdot\partial_P^2𝖧\,\delta=0`$, so $`\delta=0`$ and $`\mu=0`$. By the implicit function theorem $`p`$ and $`\lambda`$ are smooth for $`v\ne0`$, and
```math
ℒ=p\cdot v,\qquad\partial_vℒ=p,\qquad\partial_Xℒ=-\lambda^{-1}\partial_X𝖧(p,X).
```

*(i)* Let $`\gamma_k:[0,1]\toℝ^n`$ be a minimizing sequence, parametrized proportionally to the Euclidean arc length. By (34.5) it is equi-Lipschitz. So for a subsequence $`\gamma_k\to\gamma`$ uniformly and $`\dot\gamma_k\to\dot\gamma`$ weakly-* in $`L^\infty`$. Let $`Q=p(\gamma,\dot\gamma)`$ where $`\dot\gamma\ne0`$, and $`Q=0`$ elsewhere. Since $`ℒ`$ is continuous and homogeneous in $`v`$, there are $`\omega_k\to0`$ with $`ℒ(\gamma_k,\dot\gamma_k)\geℒ(\gamma,\dot\gamma_k)-\omega_k|\dot\gamma_k|\ge Q\cdot\dot\gamma_k-\omega_k|\dot\gamma_k|`$. Hence $`𝖽(X,X')=\limℒ(\gamma_k)\ge\int Q\cdot\dot\gamma\,dt=ℒ(\gamma)`$.

*(ii)* Parametrize a minimal arc by $`ℒ(\gamma,\dot\gamma)=1`$. By the Cauchy–Schwarz inequality it minimizes $`\int𝒯(\gamma,\dot\gamma)dt`$, $`𝒯=\frac12ℒ^2`$, among the Lipschitz curves with the same end points on the same interval. $`𝒯`$ is of class $`C^1`$, also at $`v=0`$. By the lemma of du Bois-Reymond $`Q:=\partial_v𝒯(\gamma,\dot\gamma)=p(\gamma,\dot\gamma)`$ is (after a change on a null set) Lipschitz, and $`\dot Q=\partial_X𝒯(\gamma,\dot\gamma)`$. For $`Q\ne0`$ the equation $`Q=\partial_v𝒯(X,v)`$ has the solution
```math
v=\frac{\tau\,\partial_P𝖧(q,X)}{q\cdot\partial_P𝖧(q,X)},\qquad q=Q/\tau\in\partial𝒟_X,\quad\tau=ℒ^*(X,Q),
```
and no other one. Here $`q\cdot\partial_P𝖧(q,X)>0`$, because 0 is an interior point of $`𝒟_X`$. So $`\tau`$, and with it $`v`$, depends smoothly on $`(X,Q)`$, by the implicit function theorem for $`𝖧(Q/\tau,X)=\frac12`$. So $`(\gamma,Q)`$ solves a smooth ordinary differential equation and is smooth. As $`ℒ(\gamma,\dot\gamma)=1`$, we have $`𝖧(Q,\gamma)=\frac12`$ and
```math
\dot\gamma=\kappa\,\partial_P𝖧(Q,\gamma),\qquad\dot Q=-\kappa\,\partial_X𝖧(Q,\gamma),\qquad\kappa=\frac1{Q\cdot\partial_P𝖧(Q,\gamma)}>0 .
```
With $`d\sigma=\kappa\,dt`$ and $`P=Q`$ this is (34.3), and $`P\cdot X'=ℒ(X,X')`$. For a locally minimizing curve the arcs fit together, because $`Q`$ is determined by $`\gamma`$ and the direction of $`\dot\gamma`$. $`\square`$

## 6. Computer tests

The first two rows are exact or interval arithmetic. All other rows are numerical experiments, which are evidence and not proof.

| Test | Range | Result | Claim in the text |
|---|---|---|---|
| (D1) to (D3), integrality, norms of the forms, (34.10) | m = 1 to 12, all i; m = 40, 100, 303, sampled | no failure | |
| all numerical inequalities of Section 34 | | all true | |
| Lemma 34.3 (a), Hamiltonians that saturate (A2), (A3) | 96000 cases, n = 5, 7, 9, 23 | quotient ≥ 0.989 | ≥ 0.02 |
| Lemma 34.3 (b), same cases | | quotient ≤ 1.010 | ≤ 2 |
| Lemma 34.4 (a), minimization over curves, slow and fast phases | 480 cases, m = 1, 2, 3, 6 | quotient ≥ 0.23 | ≥ 0.025 |
| Lemma 34.4 (b), same cases | | η/r⁴ ≥ 0.031 | ≥ 1.5·10⁻⁹ K⁻⁴ |
| (34.11), same cases | | quotient ≤ 1.53 | ≤ 80 |
| Lemma 34.5 with u, w, r_e as in (A4) and a longer lattice step, P-dependent V, 60 digits | 46 cases, m = 1, 2, 3 | quotient ≤ 0.39 | ≤ 25 |
| Lemma 34.2, V strongly dependent on P and not even in P | m = 1, 2 | P·X' = L(X,X') up to 10⁻¹¹; first variation zero up to the discretization error; second variation positive | |
| whole chain of 17, 65, 129 segments (h = P²/2, relaxed constants) | m = 5, 7, 8 | strict local minimum; the y-component of P in the 0-th cell moves from 0 to 0.369 | |
| the same with √w below 2⁻ᵐ | m = 5, w = 10⁻⁴ and 10⁻⁵ | the corners run away from the lattice points (distance about 70 and 120) | a condition like the last one in (A4) is needed |

The chain tests are not in the regime of (A4), which needs $`m\ge303`$. They show only that the mechanism is real.

## 7. General points

- *Order of the constants.* $`c_1,c_2`$ come from Lemma 34.4, $`r_1`$ from Lemmas 34.4 and 34.5, and $`c_*`$ from Step 1. No constant is used before it is chosen, and none depends on $`m`$ except through $`K`$.
- *Unstated assumptions.* None. $`m\ge1`$ gives $`K\ge3`$, which is used for $`r_e\le\frac1{60}`$.
- *Sentences stronger than the proof.* Only M4, and the header's "everything else is proved here" (M1).
- *Quoted theorems.* Only the facts behind Lemma 34.2. Their hypotheses (smoothness for $`v\ne0`$, strong convexity, completeness) are satisfied.
- *Computations.* No step of Section 34 depends on a computation.

## 8. Remarks outside my part

I read Sections 33 and 35 to 38 once.

**O1. Kuksin's Problem 7.5 (introduction; 33.3, comment 3; references).** This is a matter of presentation, but it should be corrected before publication. According to an excerpt from the lecture the problem is posed for his equation (4.8), $`\dot u=\frac14\partial_x\big(u''+3u^2+\varepsilon f(x,u)\big)`$, so for *local* perturbations. For these the text proves nothing, as it says itself in 33.3, comment 4 (a). So Theorem 12 does not answer Problem 7.5 as it was posed. The introduction and comment 3 quote the problem without saying that it concerns local perturbations. The source is open access, so "We could not open the original text" and "Not read" can go once it has been read. *Suggested text:*

> Kuksin's Problem 7.5 is posed for $`\dot u=\frac14\partial_x(u''+3u^2+\varepsilon f(x,u))`$, i.e. for local perturbations. Theorem 12 does not answer it, because our functional is not local. It shows that the statement of the problem fails if $`\varepsilon f(x,u)`$ is replaced by $`\varepsilon\nabla F(u)`$ with a general analytic functional $`F`$.

Problem 7.6 asks for a change $`\delta`$ that does not depend on $`\varepsilon`$. This is not obtained either (38.2, item 2), and one could say so.

**O2. Use of Proposition 34.1.** 36.5 verifies (A1) to (A4) in the form in which Section 34 needs them, for all $`(P,X)`$, thanks to the truncation. The signs in (36.6) and (36.7), the form (36.8), the invariance of $`h_E`$, (36.11), (36.12) and the time reversal in Section 37 are correct. This was a reading, not a line-by-line audit.

## 9. Limits of this audit

- I did not check [HK] and [KM], and I did not audit Sections 33 and 35 to 38 line by line.
- The script `check6.py` mentioned in 38.4 was not among my files (it is now in the folder `checks/part-6`). Section 34 does not need it.
- I did not look at other reports.

The programs are in the folder `checks/part-6-audit-a`: `check_constants.py`, `check_network.py`, `check_second_derivation.py`, `check_use.py`, `test_lemma342.py`, `test_lemma343.py`, `test_lemma344.py`, `test_lemma344_forms.py`, `test_lemma344_scaled.py`, `test_lemma345.py`, `test_chain.py`.
