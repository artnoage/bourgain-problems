*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-MARYLAND-MODEL.md`, Sections 1, 2, 3 and 5. The findings F1 to F5 are carried out in the published version (F5 with one sentence in Section 1.1, not in the theorems). F6 is mentioned there in a remark at the end of Section 11; Theorem 1 was not changed. The programs are in `checks/maryland-audit-a`. sha256 of the original report: 4b640e0f4fdbade68d9bedf05a6ecdbd704552289aacecf1a27f81dbf97ec142.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# Audit A of `NOTE-MARYLAND-MODEL.md`: Sections 1, 2, 3, 5

30 December 2026. Object: the audited version of `NOTE-MARYLAND-MODEL.md`, 118194 bytes, sha256 `ac94fb2b273eee5f14d12255a61a187bb745e3fb6168762cc80aeb419071ed5b` (checked). The whole text was read once, my part three times line by line, and every displayed formula of my part was re-derived. No other report on the text was looked for or seen. The programs and their outputs are in `checks/maryland-audit-a`. The companions are called [A] = `RESULT.md`, [D] = `NOTE-GIVEN-DATUM.md` and [E] = `NOTE-LATTICE-WITHOUT-PARAMETERS.md`, as in the note.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| Section 1.1, 1.2: Theorem 1, statement and Comments 1, 2, 4 | VALID (given Theorem 3; F4 suggests a clearer wording of Comment 4) |
| Comment 3 after Theorem 1 = Remark after Proposition 1 | VALID (F3 suggests one half-sentence more) |
| Section 1.3: Theorem 2, statement | VALID (given Theorem 3 and the quoted theorem of Pöschel) |
| Section 1.4: Theorem 3, formulation and Comments 1–3 (the proof is not in my part) | VALID as a formulation: the assumptions are consistent, the comments are correct |
| Lemma 1 | VALID |
| Lemma 2 | VALID |
| Lemma 3 | VALID |
| Lemma 4 | VALID WITH MINOR FIXES (one half-sentence in the proof of (b), F1; the statement is right) |
| Lemma 5 | VALID |
| Proposition 1 | VALID |
| Section 2.6, proof of Theorem 1 | VALID |
| Lemma 6 | VALID |
| Section 3.2, part (1) of Theorem 2 | VALID (relative to the quoted theorem, which I compared in two open sources) |
| Section 3.3, part (2) of Theorem 2 | VALID |
| Lemma 9 | VALID |
| The count of the divisors, "The sizes", $`2n_*`$, condition (1.8) | VALID |
| **Sections 1, 2, 3, 5 as a whole** | **VALID WITH MINOR FIXES** (no gap; no statement has to be changed) |

## 2. Result in words

I found no gap and no false statement in my part. No constant is used before it is chosen. $`\varepsilon_0`$ in Theorem 1 depends only on $`d,\alpha,b_*,M`$; the null set of phases depends only on $`\varepsilon,\alpha`$; $`C,c,A_0`$ depend on $`\vartheta`$ only through $`C_\vartheta`$ of Lemma 5. The count of the divisors is right: a coefficient of degree $`n`$ contains at most $`\frac{n-4}2`$ divisors (at most $`\frac{n-2}2`$ in $`F_n`$), these numbers are attained, and they give $`M>\frac{4d}{p-3}+\varsigma`$, so $`M>4d`$ for $`p=5`$, $`\varsigma>2d`$.

The step which I consider most critical is Lemma 4(b)/Lemma 5, because it decides about $`\varsigma`$. A second derivation by a different method (Section 5.1) confirms it, and gives more than is needed.

## 3. Findings

**F1. Lemma 4(b), proof (minor).** *Place:* "We may assume that $`\varepsilon_4`$ is so small that $`|\delta_\varepsilon'|\le\frac1{10}`$ on the real line", and later "by Cauchy's estimates $`|f^{(k)}|\le C_d\rho^{-k-1}`$ on $`𝒮`$". *What is wrong:* Cauchy's estimates need $`|\Lambda_\varepsilon|\le C_d/\rho`$ in a complex neighbourhood of $`𝒮+\beta_i`$ of width $`\sim\rho`$. The bound $`|\delta_\varepsilon|\le C_d\varepsilon^2`$ alone does not give this for $`\rho\ll\varepsilon^2`$, and the bound of $`\delta_\varepsilon'`$ is stated only for real $`\phi`$. *Severity:* a half-sentence; the estimate is true. *Corrected text:* "… so small that $`|\delta_\varepsilon'|\le\frac1{10}`$ for $`|\mathrm{Im}\,\phi|\le\frac14`$ (Lemma 2 and Cauchy's estimate). As $`\delta_\varepsilon`$ vanishes on $`\frac12+ℤ`$, the distance of $`\phi+\delta_\varepsilon(\phi)`$ to $`\frac12+ℤ`$ is for these complex $`\phi`$ at least $`\frac9{10}`$ of the distance of $`\phi`$, hence $`|\Lambda_\varepsilon(\phi)|\le C_d/\mathrm{dist}(\phi,\frac12+ℤ)`$ for $`|\mathrm{Im}\,\phi|\le\frac14`$."

**F2. Section 3.2, the quotation (cosmetic).** The theorem is quoted correctly. But the source used, arXiv:1207.5881v1, Theorem 4.1, contains a misprint ("$`\tilde Q-Q\in M^\infty`$" where $`\tilde D-D\in M^\infty`$ is meant), and just this assertion is needed for "$`V\inℳ`$, so $`V`$ is limit-periodic". The older paper of the same authors, arXiv:1003.1695v3 (3 May 2010), Theorem 5.1, p. 9, quotes the same Theorem A of Pöschel, for sequences on $`ℤ^\tau`$, with the correct line $`\tilde D-D\in M^\infty`$. On p. 10 it gives Pöschel's own example with exactly the algebra $`ℳ`$ of Section 3.2 (closure of the sequences of period $`2^n`$), and uses "distal for the algebra" in the sense of the bracket in Section 3.2 of the note. *Suggestion:* cite this source too. Both sources add that the matrix can be chosen unitary for Hermitian $`𝒫`$, so the normalisation of the columns could be omitted (it is correct as it is).

**F3. Comment 3 / Remark after Proposition 1 (cosmetic).** "The rest of the proof is the same" is true, but the Lipschitz constant $`2d|\varepsilon|+3b_*X^2`$ in the proof of uniqueness changes. *Add:* "and $`\partial Q/\partial\bar q_x`$ is Lipschitz on $`\{\sup|q_y|\le X\}`$ in the supremum norm, with a constant depending on $`d,D,c_Q,\gamma_Q,X`$, since at most $`C(1+r)^{(D-1)d}`$ monomials of diameter $`r`$ contain $`x`$."

**F4. Comment 4 after Theorem 1 (cosmetic).** $`4d`$ does not come only from the lower bound for $`\lambda_{j_1}+\lambda_{j_2}-\lambda_{j_3}-\lambda_{j_4}`$: $`2d`$ is $`\frac{4d}{p-3}`$ for $`p=5`$ (degree 6 of the remaining coupling), and $`2d`$ is the exponent of the lower bound. *Suggestion:* "The condition is (1.8) with $`p=5`$ and the exponent $`\varsigma>2d`$ of Lemma 5."

**F5. Quantifiers (cosmetic).** In Theorems 1–3 one could say that the exceptional set of $`z`$ depends on $`A`$ and on the equation (on $`b`$). In Lemma 5 $`C_\vartheta`$ depends also on $`\varsigma`$ (the order of the quantifiers in the text is right), $`𝗊`$ only on $`d,\sigma_\alpha`$. In Section 2.3 $`\varepsilon_4\le\varepsilon_3`$ is used silently.

**F6. By-product, not a defect.** By the second derivation in 5.1 Lemma 5 holds for every $`\varsigma>d`$, with a shorter proof. With $`\varsigma\in(d,M-2d)`$, Section 2.6 would then give Theorem 1 for $`M>3d`$. The text does not claim that $`4d`$ is optimal, so nothing has to be changed. I only record this; nobody but me has checked it.

## 4. What was checked, statement by statement

**Section 1.** *Theorem 1:* the statement is exactly what Proposition 1 and Section 2.6 give. *Comments:* 1 and 2 are immediate; 3 see below. *Theorem 2:* $`\varepsilon_0`$ may depend on $`𝖤`$; one event of probability one serves all $`p`$, hence all $`M,b_*`$. $`\sum_x|q^0_x|^2=\infty`$ for $`M\le d`$ because $`|q_x^0|^2\ge\frac12a_x`$. *Theorem 3, Comment 1:* [E], Theorem 1 ($`M>\frac{2d}{r-1}`$, coupling of degree $`\ge2r+2`$, $`2r\in\{3,4,\dots\}`$) and Proposition 1 (sharp for integers $`r\ge2`$) are quoted correctly, and $`\frac{2d}{r-1}=\frac{4d}{p-3}`$ for $`r=\frac{p-1}2`$. Comments 2 and 3 are correct; $`\varepsilon_1`$ does not depend on $`p,\varsigma,\Omega,c_0`$ (see (6.1)), which is needed in Proposition 1.

**Lemma 1.** (2.1)–(2.5) and the reduction to (2.2) were recomputed. $`|t(k)|\le2d\cosh1<4d`$; $`|1+w^2|\ge1-(\mathrm{Im}\,w)^2\ge\frac34`$; $`|\chi_E|\le\frac{16}3d|\varepsilon|`$; all bounds are uniform in $`E\inℝ`$, so $`C_1,\varepsilon_2`$ depend on $`d,c_\alpha,\sigma_\alpha`$ only and not on $`\vartheta`$ or on the size of the potential. The sign of $`\varepsilon`$ is nowhere used. *Self-adjointness:* a real multiplication operator plus a bounded symmetric one; $`\varphi_j`$ is in the domain since $`\tan(\cdot)\varphi_j=\lambda_j\varphi_j-\varepsilon𝐓\varphi_j\in\ell^2`$; different eigenvalues give orthogonality. *Completeness:* $`U`$ is an isometry with $`\|U-1\|\le C|\varepsilon|<1`$ (Schur). *Simplicity and labelling:* $`\Lambda_\varepsilon`$ is injective modulo 1 and $`\alpha\cdot(i-j)\notinℤ`$; $`\varphi_j`$ is concentrated at $`j`$.

**Lemma 2.** (2.6) verified symbolically and numerically (also for complex $`\phi`$). The factor $`\cos^3`$ gives $`\nu_\varepsilon(\frac12)=0`$, hence $`\delta_\varepsilon(\frac12)=0`$: the poles do not move, and they are simple, since $`\phi\mapsto\phi+\delta_\varepsilon(\phi)`$ is injective. The contraction argument uses $`|\mathrm{Im}\,\phi'|\le\frac34`$, where (2.6) is holomorphic.

**Lemma 3.** $`𝗐_0`$ and the homogeneous Vandermonde determinant verified symbolically. $`\Delta_\varepsilon`$ and $`\Delta_0`$ vanish where $`\phi_{i'}-\phi_i\inℤ`$ (two rows agree up to the sign), and the six sines have simple zeros there; so the quotient is holomorphic, $`|𝒬|`$ is periodic, and on $`|\mathrm{Im}\,\phi_i|=\frac i{20}`$ all six sines have modulus $`\ge\sinh\frac\pi{20}`$. *Near the poles* the bound $`|𝗐_\varepsilon-𝗐_0|\le C_d\varepsilon^2`$ is carried over by the maximum principle: correct, because $`\cos^3`$ cancels the pole of order 3 of $`\Lambda_\varepsilon''`$. The bound is uniform also when points coincide or lie on a pole.

**Lemma 4.** *(a)* Cramer's rule is applied correctly ($`|l_1|\ge1`$, $`|\cos^{-3}|\ge1`$, the first entry is $`\sum l_i=0`$). For $`m<4`$ the added points can be chosen (excluded measure $`\le\frac35`$). *Types of $`l`$:* $`\sum l_i=0`$, $`|l|\le5`$ leaves $`\pm(1,-1)`$, $`\pm(2,-2)`$, $`\pm(2,-1,-1)`$, $`\pm(1,1,-1,-1)`$; all have $`2\le m\le4`$ different points, repeated indices are the coefficients $`\pm2`$. *(b) near the poles:* $`0.99\cdot\frac{400}{11\pi}=11.46>11`$, $`(\pi\cdot0.9\cdot\frac{39}{40})^{-1}=0.363<0.4`$, $`\sum_{i'\ne i}|l_{i'}|\le4`$: correct. *Away from the poles:* F1; the three cases $`k=0,1,2`$ give $`C_d\rho^{-3}\eta^{1/2}`$ on each of the $`C_d\rho^{-10}`$ intervals: correct. Three functions $`f,f',f''`$ are used, so the exponent is $`\frac12`$. Close $`\beta_i`$ cost only powers of $`\rho`$.

**Lemma 5.** $`\rho\ge c_\alpha R^{-\sigma_\alpha}`$ (since $`m\ge2`$, $`R\ge1`$). For fixed $`j`$ there are at most $`C(1+R)^{3d}`$ vectors $`l\ni j`$ with diameter $`R`$. $`\sum_jw_j^{-\varsigma/2}<\infty`$ if and only if $`\varsigma>2d`$; $`\frac{𝗊}2>3d+13\sigma_\alpha+1`$ suffices for the sum over $`R`$. So $`\varsigma=2d+`$ comes out as expected, and $`M>2d+\varsigma`$ becomes $`M>4d`$. The finitely many exceptional pairs are absorbed by $`C_\vartheta`$, because $`\{l\cdot\lambda=0\}`$ is a null set. $`\Omega(r)=C_\vartheta(1+r)^{𝗊}`$ is polynomial, so (N) allows every Diophantine $`\alpha`$. The null set is a countable union over $`l`$ and over $`\varsigma_i\downarrow2d`$; it depends on $`\varepsilon,\alpha`$ only.

**Proposition 1.** *(P):* the four distances are split into two halves; $`\gamma=\frac12\gamma_1`$; infinitely many monomials are allowed in Theorem 3. *(T):* the factor 2 in $`B_{ij}`$ is right (coefficient 4 for unordered pairs in $`|\sum_jU_{xj}u_j|^4`$); $`\sum_{i\ne j}|B_{ij}|\le C\varepsilon^2`$ uses only unitarity; $`b_0=\frac12`$. *(E):* $`C_1|\varepsilon|\le\varepsilon_1(d,\gamma,\frac12,b_*,M)`$. *(c):* $`a_j\le(1+|x-j|)^Ma_x`$; $`|u^0_x-q^0_x|`$ and $`|𝒦_x-K_x|`$ are $`\le C(M)|\varepsilon|a_x^{1/2}`$, so $`\frac14a_x\le|𝒦_x|^2\le2a_x`$ for small $`\varepsilon`$ and $`A`$. $`\varepsilon_0`$ has to depend on $`M`$ here, as is stated (see the simulation in Section 6). *(a):* $`|U_{xj}\lambda_j|\le(|V_x|+2d|\varepsilon|)\cdot C`$ justifies the termwise differentiation for unbounded $`\lambda`$; the interchange of sums and $`UU^*=1`$ are used on bounded sequences with exponentially decaying kernels; Gronwall with $`e^{\mathrm iV_xt}`$ removes the unbounded potential. *(b):* uniform convergence and $`|𝒦_x|^2\le2a_x`$ give continuity into $`\ell^2`$ $`(M>d)`$ or $`c_0`$; injectivity by $`U^*U=1`$. *(d)* is (ii), (iii) of Theorem 3. *Remark:* with $`\gamma_m=\min(\gamma_1,\gamma_Q)`$, $`\frac{\gamma_m}2\,\mathrm{diam}\{j_i\}\le\frac{\gamma_m}2\,\mathrm{diam}\{x_i\}+\gamma_m\max_i|x_i-j_i|`$; what remains, $`e^{-\frac{\gamma_m}2\,\mathrm{diam}\{x_i\}-\gamma_m(\sum_i-\max_i)|x_i-j_i|}`$, is summable over $`x_1,\dots,x_n`$, $`n\ge2`$. Correct.

**Section 2.6.** $`\varsigma\in(2d,M-2d)`$, $`p=5`$; the countable set of $`\vartheta`$ with a pole is included in the null set. Correct.

**Lemma 6.** The density bound, the number $`(C_p2^{nd})^p`$ of different variables, the tail $`\le2p\,2^{-(n+1)^3}\le\frac12\eta_n`$ and $`8/(\log2)^2=16.7<30`$ are right. The exceptional event is a countable union over $`p`$.

**Section 3.2, 3.3.** $`ℳ`$ is a translation invariant Banach algebra with unit of norm one and closed under inverses of sequences bounded away from 0, so $`(𝖤_i-𝖤_{i+k})^{-1}\inℳ`$ with norm $`\le\Omega_2(|k|)`$. $`\Omega_2`$ is an approximation function ($`t_i=2^{-i-1}t`$ gives $`\log𝗊(t_i)\le C_t(1+i)^3`$). $`s=2`$, $`\sigma=1`$ is admissible, $`\|\varepsilon𝐓\|_2=e^2|\varepsilon|`$, $`[𝐓]=0`$, so $`\|V-𝖤\|_\infty\le C\varepsilon^2`$ and the decay rate is $`s-\sigma=1`$, for whichever norm $`|k|`$ on $`ℤ^d`$ is used in the source. $`V\inℳ`$ is limit-periodic. $`\varepsilon_{𝖤}`$, $`C_{𝖤}`$ depend on $`d,𝖤`$ only, not on $`M`$, $`p`$, $`b_*`$; $`M`$ enters only through $`\varepsilon_0`$ of Proposition 1.

**Lemma 9 and the count.** (4.5), (4.6), (5.2) and all signs were recomputed: $`\{N_\lambda,F_n\}=Z_n-Y_n`$. At every degree $`4\le n\le p`$ *all* monomials with $`𝐚\ne𝐚'`$ are removed, also those with $`|𝐚-𝐚'|<n`$. (N) is used only at the division, with $`l=𝐚-𝐚'`$, $`1\le|l|\le n\le p`$, $`\sum l_j=0`$ in the gauge invariant case. The divisor at a site $`k`$ of the monomial is $`\succ a_k^\beta`$: $`w_j^{-\varsigma}=(a_j/A)^\beta\ge a_j^\beta`$ for $`j\in\mathrm{supp}\,l`$, (R1) passes from $`j`$ to $`k`$, and $`\Omega(\ell\varrho_k)\prec1`$. The exponential decay is not carried along; it is replaced by the support condition $`\mathrm{supp}\inℛ_\ell`$, which Lemma 7 preserves with a new $`\ell`$ depending only on the number of brackets (Lemma 7, (R1)–(R3) were checked as far as they are used here). *Line by line:* $`P_m`$ with $`F_{n_1},\dots,F_{n_k}`$: exponent $`\sum\frac{n_i-2}2=\frac{n-m}2\le\frac{n-4}2`$. $`N_\lambda`$ with $`k\ge2`$ factors: the innermost bracket is $`Z_{n_k}-Y_{n_k}`$ and not $`F_{n_k}`$, so one divisor is saved, $`\frac{n_k-4}2+\sum_{i<k}\frac{n_i-2}2=\frac{n-4}2`$. Division gives $`\frac{n-2}2`$ for $`F_n`$. In degree $`n>p`$ there is no term $`\{N_\lambda,F_n\}`$, so $`T_1,T_2`$ obey the same count. The terms of degree $`\le p`$ have at most $`p\le K_1`$ brackets, so the Taylor polynomial contains them completely. *Sizes:* $`\frac n2-\frac{n-4}2\beta=2+\frac{n-4}2(1-\beta)`$, at $`n=p+1`$ equal to $`\frac{p+1}2-\frac{p-3}2\beta=2n_*`$; $`M(n_*-1)=\frac{(p-3)(M-\varsigma)}4>d`$ is (1.8). The later sections use the exponents in this form (looked up in Lemma 10, Section 7.2 with (7.6), and Lemma 13).

## 5. Second derivations

### 5.1 Lemma 4(b) and Lemma 5 without determinants

Let $`|\varepsilon|`$ be small, depending on $`d`$, and $`h=1/𝒩_\varepsilon'`$, so that $`\Lambda_\varepsilon'=h(\Lambda_\varepsilon)`$.

**(1)** *$`h(E)=\pi(1+E^2)+\varepsilon^2\kappa(E)`$ with $`|\kappa|,|\kappa'|,|\kappa''|\le C_d`$ on $`ℝ`$.* We have $`\pi𝒩_\varepsilon'(E)=\int(1+(E-\varepsilon t)^2)^{-1}dk`$. As $`\int t\,dk=0`$,
```math
\pi𝒩'_\varepsilon(E)-\frac1{1+E^2}=\int\frac{2E\varepsilon t\,(2E\varepsilon t-\varepsilon^2t^2)}{(1+(E-\varepsilon t)^2)(1+E^2)^2}\,dk-\int\frac{\varepsilon^2t^2}{(1+(E-\varepsilon t)^2)(1+E^2)}\,dk .
```
For $`|\mathrm{Im}\,E|\le\frac12`$ this is $`\le C_d\varepsilon^2(1+|E|^2)^{-2}`$. So $`h(E)-\pi(1+E^2)`$ is holomorphic and $`\le C_d\varepsilon^2`$ there; use Cauchy's estimates.

**(2)** *If $`x=\Lambda_\varepsilon(\phi)`$, $`y=\Lambda_\varepsilon(\psi)`$, $`\|\phi-\psi\|\ge\rho`$, then $`|x-y|\ge1.8\,\rho\,(1+x^2)^{1/2}(1+y^2)^{1/2}`$.* By (1) $`\frac1\pi(\arctan\Lambda_\varepsilon)'=\frac{h(\Lambda_\varepsilon)}{\pi(1+\Lambda_\varepsilon^2)}\in[0.9,1.1]`$, so $`\|\frac1\pi(\arctan x-\arctan y)\|\ge0.9\,\rho`$. Use $`\tan a-\tan b=\sin(a-b)/(\cos a\cos b)`$ and $`|\sin\pi t|\ge2\|t\|`$.

**(3)** *For real $`x_1,\dots,x_4`$ let $`F=x_1+x_2-x_3-x_4`$, $`G=h(x_1)+h(x_2)-h(x_3)-h(x_4)`$. Then $`G=-(x_3-x_1)(x_3-x_2)\,h_*+O\bigl(|F|(1+|x_4|+|F|)\bigr)`$, where $`h_*=2\pi+O(\varepsilon^2)`$ is a mean value of $`h''`$.* Put $`x^*=x_1+x_2-x_3=x_4+F`$. Then $`h(x_1)+h(x_2)-h(x_3)-h(x^*)=(x_3-x_1)(x_2-x_3)\int_0^1\!\int_0^1h''(x_1+s(x_3-x_1)+r(x_2-x_3))\,dr\,ds`$, and $`|h(x^*)-h(x_4)|\le C_d|F|(1+|x_4|+|F|)`$. The same is true with 3 and 4 exchanged, and with the pairs exchanged: $`G=+(x_1-x_3)(x_1-x_4)h_{**}+O(|F|(1+|x_2|+|F|))`$, and so on.

**(4)** Let $`f`$ be as in Lemma 4. Then $`\pm f`$ or $`\pm2f`$ is $`F`$ for $`x_a=\Lambda_\varepsilon(\phi+b_a)`$, where $`b_1,b_2`$ are the $`\beta_i`$ with $`l_i>0`$ and $`b_3,b_4`$ those with $`l_i<0`$, with multiplicities. So $`\|b_a-b_c\|\ge\rho`$ for $`a\in\{1,2\}`$, $`c\in\{3,4\}`$, and $`F'=G`$. Let $`|F|\le c_d\rho^2`$, and let $`|x_i|`$ be the largest of the $`|x_a|`$. By (3) for this $`i`$ and (2), $`|F'|\ge(2\pi-C_d\varepsilon^2)(1.8\rho)^2(1+x_i^2)-C_dc_d\rho^2(1+x_i^2)\ge\rho^2`$.

**(5)** Let $`ℐ`$ be an interval between consecutive poles. On $`ℐ`$ the signs of $`x_a-x_c`$, $`a\in\{1,2\}`$, $`c\in\{3,4\}`$, are constant. If $`|F|\le c_d\rho^2<1.8\rho`$, one pair lies strictly between the numbers of the other pair; otherwise $`F`$ would be a sum of two terms of equal sign and of modulus $`\ge1.8\rho`$. So it is the same pair for all such $`\phi\inℐ`$, and by (3) $`F'>0`$ if $`\{x_1,x_2\}`$ is the outer pair and $`F'<0`$ if it is the inner one. Hence for $`\eta\le c_d\rho^2`$ the set $`\{\phi\inℐ:|F|\le\eta\}`$ is an interval (if $`|F|>\eta`$ somewhere between two of its points, $`F'`$ would have both signs on it), of length at most $`2\eta\rho^{-2}`$. As $`[0,1]`$ meets at most 5 intervals $`ℐ`$, and the case $`\eta>c_d\rho^2`$ is trivial,
```math
|\{\phi\in[0,1]:|f(\phi)|\le\eta\}|\le C_d\,\rho^{-2}\eta\qquad(\eta>0).
```

For $`\eta\le1`$ this is stronger than Lemma 4(b), and Lemmas 2–4 were not used. The proof of Lemma 5 then works for every $`\varsigma>d`$ ($`\sum_jw_j^{-\varsigma}<\infty`$, $`𝗊>3d+2\sigma_\alpha+1`$), in particular for every $`\varsigma>2d`$. So the condition $`M>4d`$ is confirmed independently of Lemmas 3 and 4 (and see F6).

*Cross-check of the determinant.* The method of Lemma 3 also works without derivatives. With $`D_\varepsilon=\prod_{i,a}\cos\pi(\phi_a+\beta_i)\cdot\det(1,\Lambda_\varepsilon(\phi_1+\beta_i),\Lambda_\varepsilon(\phi_2+\beta_i),\Lambda_\varepsilon(\phi_3+\beta_i))_{i\le4}`$ one has exactly $`D_0=-\prod_{i<i'}\sin\pi(\beta_i-\beta_{i'})\prod_{a<b}\sin\pi(\phi_a-\phi_b)`$ (a Cauchy type determinant), and the quotient argument of Lemma 3 (in $`\phi_a`$ and $`\beta_i`$) gives $`|D_\varepsilon|\ge\frac12|D_0|`$. If $`|f(\phi_a)|\le\eta`$ for $`a=1,2,3`$, expand by Cramer's rule along the row $`(0,f(\phi_1),f(\phi_2),f(\phi_3))`$. The minor of $`f(\phi_a)`$ vanishes if the other two points agree modulo 1, so with the cosines it is at most $`C_d|\sin\pi(\phi_b-\phi_c)|`$, $`\{a,b,c\}=\{1,2,3\}`$. Hence $`c_d\rho^6\prod_{a<b}|\sin\pi(\phi_a-\phi_b)|\le C_d\,\eta\sum_{b<c}|\sin\pi(\phi_b-\phi_c)|`$. So $`\{|f|\le\eta\}`$ contains no three points with all distances (modulo 1) larger than $`C_d\rho^{-3}\eta^{1/2}`$, and its measure is at most $`C_d\rho^{-3}\eta^{1/2}`$. Lemma 3 is the confluent case $`\phi_a\to\phi`$.

### 5.2 The count of the divisors by homogeneity

Replace $`(\lambda,P)`$ by $`(\sigma\lambda,\sigma P)`$, $`\sigma>0`$. By induction the recursion of Lemma 9 gives the same $`F_n`$, and $`\sigma Y_n,\sigma Z_n,\sigma T_{i,n}`$. $`\lambda`$ occurs only in the denominators, since $`\{N_\lambda,F_n\}=Z_n-Y_n`$. So a term which contains $`r`$ coefficients of $`P`$ contains exactly $`r`$ divisors in $`F_n`$ and exactly $`r-1`$ divisors in $`Y_n,Z_n,T_{i,n}`$. A bracket of polynomials of degrees $`m,m'`$ has the degree $`m+m'-2`$, so $`n-2=\sum_{i=1}^r(m_i-2)\ge2r`$. Hence there are at most $`\frac{n-2}2`$ divisors in $`F_n`$, and at most $`\frac{n-4}2`$ in $`Y_n,Z_n,T_{i,n}`$. This is (5.3).

*Why (1.8) is the natural condition for this size (heuristic):* a coupling of size $`a_j^{2n_*}`$ produces resonance zones of width $`a_j^{n_*}`$ in $`|u_j|^2`$, that is, of relative measure $`a_j^{n_*-1}`$, and $`\sum_ja_j^{n_*-1}<\infty`$ if and only if $`M(n_*-1)>d`$.

## 6. Numerical tests (evidence only, not used in the verdicts)

| Test | Result |
|---|---|
| Lemma 1: $`d=1`$ ($`\alpha=\frac{\sqrt5-1}2,\sqrt2-1,e-2`$; $`\lvert x\rvert\le120`$; $`\varepsilon=\pm0.05,\pm0.125`$), $`d=2`$ ($`\alpha=(\sqrt2-1,\sqrt3-1),(\frac{\sqrt5-1}2,\sqrt2-1)`$; $`\lvert x\rvert\le17`$; $`\varepsilon=\pm0.03,\pm0.0625`$), random $`\vartheta`$ | eigenvalues of the box matrix against $`\Lambda_\varepsilon(\vartheta+\alpha\cdot j)`$: relative error $`\le2\cdot10^{-11}`$, with the claimed labelling; explicit eigenfunctions: residual $`\le1.2\cdot10^{-11}`$; $`\sup\lvert\varphi_j(x)-\delta_{jx}\rvert e^{\lvert x-j\rvert_1/2}/\lvert\varepsilon\rvert`$ between 1.06 and 1.83 for both signs of $`\varepsilon`$ and all $`\vartheta`$ |
| Lemma 2 (50 digits, also complex $`\phi`$) | (2.6) confirmed; $`\lvert\delta_\varepsilon\rvert/\varepsilon^2`$ bounded; $`\delta_\varepsilon(\frac12+x)=O(x^3)`$ |
| Lemma 3 (50 digits; four points within $`10^{-8}`$, two close pairs, points within $`10^{-10}`$ of a pole) | $`\det/(\pi^3\prod\sin)`$ in $`[1.98,2.03]`$ for $`\lvert\varepsilon\rvert=0.05`$, in $`[1.63,2.28]`$ for $`\varepsilon=0.25`$, $`d=1`$, in $`[1.95,2.10]`$ for $`\varepsilon=-0.1`$, $`d=2`$; claimed $`\ge1`$ in modulus |
| Lemma 4 (all types of $`l`$, $`d=1,2`$, clusters of $`\beta`$) | (a) minimum $`\ge4900\,\rho^6`$ (in fact $`\ge29\,\rho^2`$); near the poles $`\lvert f\rvert\rho\ge11.8`$ (claimed 9.4); (b) measure $`\le0.081\,\rho^{-1}\eta^{1/2}`$ and $`\le0.032\,\rho^{-2}\eta`$ |
| Lemma 5: $`d=1`$, $`\lvert j\rvert\le20000`$, diameter $`\le6`$ (3 vectors $`\alpha`$); $`d=2`$, $`\lvert j\rvert\le120`$, diameter $`\le2`$ (2 vectors $`\alpha`$); 4 phases each | minimum of $`\lvert l\cdot\lambda\rvert`$ in the shell $`\lvert j\rvert\sim2^i`$ is $`\sim2^{-id}`$ up to fluctuations; multiplied by $`2^{2id}`$ it grows |
| Lemma 9: exact Gaussian rationals, $`p=5,6,7,9`$, terms of degree 4–8, gauge invariant and not, up to degree 12 | (5.4) in degrees $`\le p`$ exactly $`N_\lambda+Z_B`$; reality; maximal number of divisors in degree $`n`$ exactly $`\lfloor\frac{n-4}2\rfloor`$, in $`F_n`$ $`\lfloor\frac{n-2}2\rfloor`$ |
| Identities (Vandermonde, $`𝗐_0`$, (2.6), $`D_0`$) | verified symbolically |
| Section 5.1 | $`\kappa,\kappa',\kappa''`$ bounded; $`\lvert f'\rvert\ge45\rho^2(1+\max x_a^2)`$ on $`\{\lvert f\rvert\le\frac12\rho^2\}`$; one component between two poles |
| Theorem 2 (1), boxes of 16 and 32 sites, 300 digits | for very small $`\varepsilon`$ ($`10^{-9}`$) $`V`$ exists, $`\lVert V-𝖤\rVert_\infty/\varepsilon^2=29.8`$ and $`\sup\lvert U-1\rvert e^{\lvert x-j\rvert}/\lvert\varepsilon\rvert=40.5`$ for both sizes. For $`\varepsilon=10^{-7}`$ the last number is $`4\cdot10^5`$ in the larger box, for $`10^{-5}`$ the labelling is lost. This is expected, because the gaps at the distance $`2^n`$ are $`\sim2^{-(n+1)^3}`$: $`\varepsilon_{𝖤}`$ is tiny |
| Theorem 1 (c), (d), direct integration in boxes | $`d=1`$, $`M=4.5`$ and 5, $`\varepsilon=\pm0.05`$, and $`d=2`$, $`M=8.2`$ and 9, $`\varepsilon=\pm0.004`$: for the times computed (up to 4000, respectively 1500) (c) holds, and the deviations in (d) are small, and smaller far from the origin. $`d=2`$, $`M=9`$, $`\varepsilon=0.03`$, $`A=0.05`$: (c) fails ($`\lvert q_x\rvert^2/a_x`$ between 0.000 and 2.8). This is no contradiction: $`\varepsilon_0`$ depends on $`M`$, as stated (here $`\lvert\varepsilon\rvert\,2^{M/2}\approx0.7`$) |

## 7. Sources opened

* arXiv:1207.5881v1 (Damanik, Gan): Definitions 3.1, 3.2, Theorem 4.1, Theorem 4.2 and its proof. Quoted correctly in Section 3.2 (F2).
* arXiv:1003.1695v3 (Damanik, Gan, 3 May 2010): Section 4 (distal sequences), Theorems 5.1, 5.2 (p. 9), Pöschel's example (p. 10).
* arXiv:2502.16397v1 (Liu, Shi, Zhang): Theorem 1.1, Remark 1.1 (3), p. 3 (the sentence quoted in Section 0 is verbatim), Theorem 2.4, (2.16), Remark 2.4 (2).
* Companions [D] (Theorem 3 and Section 2.1), [A] (Section 2 with corrections), [E] (Theorem 1, Proposition 1): the quotations which concern my part are exact.
* Not opened: the original of Pöschel (Comm. Math. Phys. 88 (1983), 447–463). Project Euclid answered with an automatic access check; I did not try to get around it. So part (1) of Theorem 2 rests on two concordant quotations by Damanik and Gan.

## 8. Not judged here

Sections 4, 6–12 were read once, and only looked at where my part uses them (Section 4.1–4.3, (6.1), the places where the exponents of Lemma 9 enter Sections 6 and 7). The verdicts on Theorems 1 and 2 presuppose Theorem 3.
