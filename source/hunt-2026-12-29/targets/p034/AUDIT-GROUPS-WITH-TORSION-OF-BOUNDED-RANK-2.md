*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-GROUPS-WITH-TORSION-OF-BOUNDED-RANK.md`: Section 3, that is, Lemma 2 and the proof of Theorem B, and Section 4 (proofs of the corollaries) as second reader. The verdict on this part is VALID in every point: no error and no gap. The remarks F1 to F4 are carried out in the published version; F5 needs no change. Section 4 contains second derivations: formula (3.3) and statement (a) with other kernels (4.1), and a direct proof of "only if" in Corollary 2 (4.2). Section 5 shows that the constant C in Lemma 2 has to grow with k. sha256 of the original report: c9faa84aa161edbed72f7e5235a83ae0e33a37e1eee3900bdf71555eb907be2f.*

# Audit 2 of `NOTE-GROUPS-WITH-TORSION-OF-BOUNDED-RANK.md` (Section 3 line by line, Section 4 as second reader)

By an AI agent that had no part in writing the note. Audited version: 24276 bytes, sha256 `8765150bc3b9d58d3a93efcb31c81f77c8bb988a2c8403d03c717f90a9ac5479`; text that was proposed for the problem sheet: 938 bytes, sha256 `959e2a502b24986e80c5c37696c85869491b806a0356852e0c312befb203c141`. The numbered statements of [T] and [FF] were taken as given; I checked that they are quoted correctly and used within their hypotheses. I did not look for reports of other readers.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| Lemma 2 (Section 3), Steps 1 to 4 | VALID |
| Theorem B (Section 3) | VALID |
| Corollary 1 (Section 4, second reader) | VALID |
| Corollary 2 (Section 4, second reader) | VALID |
| **My part as a whole** | **VALID** |

No error, no gap, no constant that is used before it is chosen or that depends on something it must not depend on, and no sentence that claims more than is proved. Nothing in Sections 3 and 4 has to be changed. The findings in Section 2 are optional remarks; only F4 (two dates in Section 6, outside my part) should be corrected in any case. The most critical step is formula (3.3) together with statement (a). I derived both a second time with other kernels (Section 4) and tested both derivations in exact arithmetic (Section 7).

## 2. Findings

**F1. Section 3, Step 1, after statement (a). Cosmetic.** The measure $`\int\kappa_z\,d\nu(z)`$ is used without a word on measurability in $`z`$. It is clear, because all densities are continuous in $`z`$. Possible addition:

```text
(For every $f\in C(H)$ the function $z\mapsto\int f\,d\kappa_z$ is continuous, because $f$ and the densities are continuous; so this measure is well defined.)
```

**F2. Section 3, proof of Theorem B, the line with the limsup. Cosmetic.** Two small facts are used silently: $`N_\delta(F_m^\tau)\le N_\delta(F_m)`$, and Fact 3 (d) for the passage from the group of $`\Lambda`$ to $`\Gamma_m`$ (it is cited before, but only for the union). Possible addition after "Then $`S(\tilde F_j)\to\infty`$ and [display]":

```text
Here $N_\delta(F^\tau_m)\le N_\delta(F_m)$, because $F^\tau_m\subset F_m$, and by Fact 3 (d) the numbers $S(F_m)$ and $N_\delta(F_m)$ are the same in $\Gamma_m$ and in the group which contains $\Lambda$.
```

**F3. Section 5, second item, last sentence. Optional.** "The number $`k`$ must be bounded, because the constant $`C`$ in Lemma 2 grows with $`k`$" is correct, but it is only asserted, and the number $`(k+1)^3`$ of the parts is a second place where $`k`$ enters (Drury's theorem needs finitely many parts). Section 5 of this report proves that $`C`$ really grows. Possible text:

```text
In the proof of Theorem B the number $k$ must be bounded, because the number of the parts and the constant $C$ in Lemma 2 depend on $k$. The constant in $\|\tilde p\|_\infty\le C\|p\|_\infty$ really grows: for $\omega=e^{2\pi i/3}$ and $p=\prod_{j\le k}\frac13(\varepsilon_{j,0}+\omega\varepsilon_{j,1}+\omega^2\varepsilon_{j,2})$ on $\{1,-1\}^{3k}$ one has $\|p\|_\infty=(2/3)^k$ and $\|\tilde p\|_\infty=1$.
```

**F4. Section 6, the items [T] and [FF] (part of auditor 1). Trivial, but should be corrected.** Both are cited with the date 31 December 2026. The first line of each of the two files says "Written on 30 December 2026". Correction: "30 December 2026" in both items.

**F5. Last sentence of Lemma 2. No change necessary.** It is true, and it is used only as a label $`\tau`$ for the parts. The proof of Theorem B would work with any numbering of the parts, because $`C`$ is the same for all of them.

## 3. Line-by-line check

**(a) Step 1.**

* *Tent.* $`(1-\theta|t|/M)_+`$ is positive definite on $`ℝ`$ also if $`M/\theta`$ is not an integer. Its restriction to $`ℤ`$ is positive definite with finite support, so $`\omega_\theta\ge0`$ (Herglotz). The support is $`|j|<M/\theta\le M/2`$.
* *$`W_\theta`$.* $`\int\zeta^\lambda\bar x^j\zeta^jd\zeta\ne0`$ only for $`j\equiv-\lambda`$; replacing $`j`$ by $`-j`$ gives the sum in the text. At most one $`j\equiv\lambda`$ has $`|j|<M/2`$. If $`|\lambda|_M=M/2`$, there is none, and the factor $`(1-\theta/2)_+`$ is $`0`$. The same applies to $`\lambda\mp\gamma_M`$ in (3.1), so an ambiguous $`(\cdot)^*`$ always has the factor $`0`$.
* *(3.1).* $`\mathrm{Re}(y\zeta^{-\gamma})=\frac12y\zeta^{-\gamma}+\frac12\bar y\zeta^{\gamma}`$ gives $`\frac12yW(\lambda-\gamma)+\frac12\bar yW(\lambda+\gamma)`$. The signs and conjugations are right.
* *Mass.* $`\gamma_M\ge M/3`$ holds for all $`M\ge2`$ ($`M`$ even: $`M/2`$; $`M=2m+1`$: $`m\ge(2m+1)/3`$ for $`m\ge1`$), with equality for $`M=3`$; then $`1-\theta_1\gamma_M/M\le0`$ for $`\theta_1\ge3`$. So the mass is $`\alpha+(1-\alpha)=1`$.
* *Coefficients.* They are $`\ge0`$; their sum is the value at $`(1,1,1)`$, an integral of $`\zeta^\lambda`$ against a probability measure, so $`\le1`$. For $`\lambda\not\equiv0`$ the exponents are $`\lambda^*\ne0`$ for $`x_0`$ or $`x_1`$, or $`\pm1`$ for $`y`$: no trivial character.
* *By hand.*

| $`M`$ | $`\gamma_M`$ | $`\lambda`$ | result |
|---|---|---|---|
| 2 | 1 | 1 | $`t=\frac12`$ big, $`\tilde\chi=y`$, $`\int\zeta\,dK_z=(1-\alpha)\mathrm{Re}\,y`$ |
| 3 | 1 | $`\pm1`$ | $`t=\frac13=s_0`$ lies in $`[s_0,s_1)`$, so $`g\ge1`$, small, $`\theta_0\le1/s_1<3`$ |
| 4 | 2 | $`\pm1`$ | $`t=\frac14`$ small |
| 4 | 2 | 2 | big, $`\lambda-\gamma=0`$ |
| 5 | 2 | $`\pm1`$ | $`t=\frac15`$ small |
| 5 | 2 | $`\pm2`$ | $`t=\frac25=s_{k+1}`$ big for every $`g`$; $`\lambda-\gamma=0`$ or $`\equiv1`$, $`\frac15\le\frac14`$ |

**(b) Statement (a).** $`\int\chi\,d\kappa_z=w^l\prod_i\int\zeta^{\lambda_i}dK_{z_i}`$. The factors belong to separate variables, and those with $`\lambda_i\equiv0`$ are $`1`$. If some $`\lambda_i\not\equiv0`$, every character in the product is nontrivial in the $`i`$-th block; if all $`\lambda_i\equiv0`$, then $`l\ne0`$ and $`w^l`$ is nontrivial. Nonnegative coefficients with sums $`\le1`$ multiply to such. The mean against $`\nu`$ therefore has coefficients of modulus $`\le\delta`$ off $`0`$. Measurability: F1.

**(c) Step 2.** $`k+1`$ disjoint intervals and at most $`k`$ numbers $`t_i`$: a free interval exists. Every $`t_i`$ is then $`<s_g`$ or $`\ge s_{g+1}`$. Numbers $`<\frac13`$ are always small, numbers $`\ge\frac25`$ always big. For big $`i`$: $`u>M/3`$, so $`3u\ge M+1`$. The two distances are $`\lfloor M/2\rfloor-u`$ and $`\lceil M/2\rceil-u`$, both $`\ge0`$ and $`\le\frac{M+1}6`$, and $`\frac{M+1}6\le\frac M4`$ is equivalent to $`M\ge2`$. The case $`u=M/2`$ gives $`0`$. The triple $`(g,a,b)`$ takes at most $`(k+1)^3`$ values, for all $`r,n,M_i,F`$.

**(d) $`\tilde\chi`$ and $`h`$.** For small $`i`$ one has $`t_i<\frac25`$, for big $`i`$ $`\rho_i\le\frac14`$, so all $`(\cdot)^*`$ in $`\tilde\chi`$ are unique. $`\zeta_i^{\gamma}\zeta_i^{(\lambda_i-\gamma)^*}=\zeta_i^{\lambda_i}`$, so $`\tilde\chi\circ h=\chi`$. Hence $`\chi\mapsto\tilde\chi`$ is injective, and $`\tilde\chi=0`$ would give $`\chi=0`$. If $`\chi`$ has only a component in $`ℤ^r`$, then $`\tilde\chi=w^l`$ with $`l\ne0`$.

**(e) Step 3.**

* The polynomials $`\alpha^{a'}(1-\alpha)^{a+b-a'}`$ are, up to factors, the Bernstein basis of degree $`a+b`$. So $`a+b+1`$ suitable points in $`[0,1]`$ and the numbers $`\beta_u`$ exist.
* $`|c-d-b|\le2k<2k+1`$, so $`c-d\equiv b`$ means $`c-d=b`$. With $`c+d\le b`$ this gives $`d=0`$, $`c=b`$; the second term of (3.1) is never chosen.
* The chosen set $`J`$ has $`b`$ elements. The factor $`(1-\theta_0t_i)_+`$ vanishes for big $`i`$, because $`\theta_0\ge1/s_{g+1}`$. So $`J`$ contains the $`b`$ big indices, and $`J`$ is this set.
* On the chosen intervals nothing is truncated: $`\theta_0t_i<1`$ for small $`i`$ and $`\theta_1\rho_i\le1`$ for big $`i`$. So the factor is a polynomial of degree at most $`a`$ in $`\theta_0`$ and at most $`b`$ in $`\theta_1`$, and Lagrange's formula in both variables applies at $`(0,0)`$. The value there is $`2^{-b}`$, so the numbers $`B_Q`$ contain the factor $`2^b`$.
* Special cases: $`a+b=0`$ (formula $`w^l=w^l`$); $`b=0`$ (then $`c=d=0`$); $`a=0`$; $`s_{g+1}=\frac25`$ (then $`\theta_0\ge\frac52`$ and $`t_i\ge\frac25`$ for big $`i`$, product $`\ge1`$). All are correct.
* All points depend only on $`k,g,a,b`$, and all $`M_i`$ use the same $`(\alpha,\theta_0,\theta_1)`$. So $`C`$ depends only on $`k`$.

**(f) Step 4.** $`\|p\|_\infty\le\|\tilde p\|_\infty`$ by (3.2) and $`\|\tilde p\|_\infty\le C\|p\|_\infty`$ by (3.3); the first inequality follows. $`\nu^Q`$ is a probability measure on $`H`$; the translation $`y_i\to v_Qy_i`$ multiplies coefficients by numbers of modulus $`1`$; so $`|\hat\nu^Q|\le\delta`$ off $`0`$. Both inequalities hold for every $`\delta>0`$.

**(g) Theorem B.**

* The infinite $`C_i`$ together with $`\Phi`$ form a torsion-free group, and the other components still number at most $`k`$. The index set $`I`$ may be infinite, also uncountable, because every $`F_m`$ is finite.
* Finitely generated subgroups of $`\Phi`$ are free. Lemma 2 applies to $`F_m\subset\Gamma_m`$.
* The union of the $`F_m`$ is not a Sidon set and is a union of $`(k+1)^3`$ sets; Drury's theorem gives $`\tau`$. If $`\sup_mS(F_m^\tau)`$ were finite, the consequence of [FF], Lemma 3.3, would make $`\bigcup_mF_m^\tau`$ a Sidon set. Each $`S(F_m^\tau)`$ is finite (some $`F_m^\tau`$ may be empty), so a subsequence tends to infinity.
* $`S(\tilde F_j)\ge S(F^\tau_{m_j})/C`$ and $`N_\delta(\tilde F_j)\le C\,N_\delta(F^\tau_{m_j})\le C\,N_\delta(F_{m_j})`$, with the same $`C`$ for all $`j`$. Fact 3 (b) and [T], Corollary 4, are used exactly as stated.

**(h) Section 4.**

* *Corollary 1.* The torsion subgroup of $`\Gamma_m`$ is a finite subgroup of $`\Gamma`$, so it is generated by $`s`$ elements and is a direct sum of at most $`s`$ cyclic groups. The elements of $`\Lambda_0`$ lie in one summand $`\Gamma_m`$ each, so $`k=\max(s,1)`$ is right, although the number of all $`C_i`$ is infinite. The case $`s=0`$ is covered. "(P) for $`ℤ`$ implies (P) for $`\Gamma`$" does not need the unbounded exponent; the converse does (Theorem A).
* *Corollary 2.* The order of the quantifiers is right: for a given infinite set of $`N`$, a bound for every admissible $`c`$ gives (P) for $`ℤ`$ by [T], Corollary 5 (there the infinite set could even depend on $`c`$), and (P) for $`ℤ`$ gives a bound for all $`N\ge2`$ at the same time. In the proof $`N_\delta(F_m)\le c(\delta)`$ for all $`m`$ gives the condition of Fact 3 (b).
* *Quotations.* [T], Theorem 1 (a), Corollary 4, last statement of Corollary 5, Fact 3 (a), (b), (d), and [FF], Lemma 3.3, are quoted correctly.

I read Sections 0, 1, 2, 5, 6 and the sheet once, as asked, and found no error in them except F4.

## 4. Second derivations

Both were found after a first reading of the note, so they are independent of its kernels, but not blind.

### 4.1. Formula (3.3), $`\|\tilde p\|_\infty\le C\|p\|_\infty`$ and statement (a), with other kernels

This proof uses interpolation on the $`M`$-th roots of unity with signed kernels (de la Vallée-Poussin kernels) inside every factor; there is no parameter $`\alpha`$ and no Lagrange formula. Step 2 of the note is kept. Let $`T_\theta(t)=(1-\theta|t|)_+`$, $`s=s_g`$, $`s'=s_{g+1}`$, $`B=\frac{s+s'}{s'-s}<12(k+1)`$ and
```math
V=\frac{s'T_{1/s'}-sT_{1/s}}{s'-s},\qquad U=4T_3-3T_4 .
```
Then $`V=1`$ for $`|t|\le s`$ and $`V=0`$ for $`|t|\ge s'`$; $`U=1`$ for $`|t|\le\frac14`$ and $`U=0`$ for $`|t|\ge\frac13`$; $`0\le U,V\le1`$. For one factor $`R_M`$, $`\gamma=\gamma_M`$, $`z=(x_0,x_1,y)`$, let
```math
D^0_z(\zeta)=\sum_jV(j/M)(\overline{x_0}\zeta)^j-1,\qquad D^1_z(\zeta)=y\,\zeta^{-\gamma}\sum_jU(j/M)(\overline{x_1}\zeta)^j .
```
$`D^0_z`$ is real. As $`V`$ and $`U`$ vanish for $`|t|\ge\frac25`$, aliasing is as in Step 1 of the note, and for $`\lambda\not\equiv0`$
```math
\int\zeta^\lambda D^0_z=V\bigl(\tfrac{|\lambda|_M}M\bigr)x_0^{\lambda^*},\quad\int\zeta^\lambda D^1_z=U\bigl(\tfrac{|\lambda-\gamma|_M}M\bigr)y\,x_1^{(\lambda-\gamma)^*},\quad\int\zeta^\lambda\overline{D^1_z}=U\bigl(\tfrac{|\lambda+\gamma|_M}M\bigr)\bar y\,x_1^{(\lambda+\gamma)^*}.
```
Both functions have mean $`0`$ on $`R_M`$ (for $`D^1_z`$ because $`\gamma/M\ge\frac13`$). Moreover $`|D^0_z|\le E^0_z:=\frac{s'\omega_{1/s'}+s\,\omega_{1/s}}{s'-s}(\overline{x_0}\zeta)+1`$ and $`|D^1_z|\le E^1_z:=(4\omega_3+3\omega_4)(\overline{x_1}\zeta)`$, with the means $`B+1`$ and $`7`$. So for $`v=(v_0,v_1)\in𝕋^2`$
```math
K^v_z=\frac1{B+9}\Bigl(1+E^0_z+E^1_z+\mathrm{Re}(v_0D^0_z+v_1D^1_z)\Bigr)\ \ge\ \frac1{B+9}
```
is the density of a probability measure on $`R_M`$. For $`\lambda\not\equiv0`$ its integral against $`\zeta^\lambda`$ is a linear combination of nontrivial characters of $`𝕋^3`$, and the sum of the moduli of the coefficients is at most $`\frac{B+7+1+1}{B+9}=1`$. Let $`\kappa^v_z`$ be the product of the unit mass at $`w`$ and of the $`K^v_{z_i}`$. As in the note it follows that statement (a) holds for $`\kappa^v_z`$, with "coefficients $`\ge0`$ and with sum at most $`1`$" replaced by "sum of the moduli at most $`1`$", which is what is used.

Let $`\chi\in F'`$, so $`|\mathrm{supp}\,\chi|=a+b`$. We expand $`\int\chi\,d\kappa^v_z`$ and take the mean over all $`v_0,v_1`$ with $`v_0^{2k+1}=v_1^{2k+1}=1`$ with the weights $`v_0^{-a}v_1^{-b}`$. A product in which $`v_0,\bar v_0,v_1,\bar v_1`$ occur $`c_0,d_0,c_1,d_1`$ times remains only if $`c_0-d_0\equiv a`$ and $`c_1-d_1\equiv b`$ modulo $`2k+1`$. The differences are at most $`2k`$ in modulus, so equality holds; and $`c_0+d_0+c_1+d_1\le a+b`$ gives $`c_0=a`$, $`c_1=b`$, $`d_0=d_1=0`$. What remains is
```math
(2(B+9))^{-(a+b)}\,w^l\sum_{|J|=b}\ \prod_{i\in\mathrm{supp}\chi\setminus J}V(t_i)\,x_{i,0}^{\lambda_i^*}\ \prod_{i\in J}U(\rho_i)\,y_i\,x_{i,1}^{(\lambda_i-\gamma_{M_i})^*} .
```
As $`V(t_i)=0`$ for big $`i`$, only the set $`J`$ of the big $`i`$ contributes, and there $`V(t_i)=1`$ for small $`i`$ and $`U(\rho_i)=1`$ for big $`i`$. Hence
```math
\tilde\chi(z)=\frac{(2(B+9))^{a+b}}{(2k+1)^2}\sum_{v_0^{2k+1}=v_1^{2k+1}=1}v_0^{-a}v_1^{-b}\int\chi\,d\kappa^v_z\qquad(\chi\in F').
```
This is (3.3) with other measures, and Step 4 gives Lemma 2 with $`C=(24k+42)^k`$. (The value is of no importance; it shows once more that $`C`$ depends only on $`k`$.) $`\square`$

### 4.2. A direct proof of "only if" in Corollary 2

For one cyclic group two parts are enough, and the general Lemma 2 is not needed. Let $`N\ge2`$, $`\gamma=\lfloor N/2\rfloor`$, $`F\subset(ℤ/N)\setminus\{0\}`$, $`F^0=\{\lambda\in F:|\lambda|_N<\frac38N\}`$ and $`F^1=F\setminus F^0`$. For $`\lambda\in F^1`$ we have $`|\lambda-\gamma|_N\le N/4`$, as in Step 2 of the note. With the notation of Step 1 ($`M=N`$)
```math
x^{\lambda^*}=4\int\zeta^\lambda\omega_2(\bar x\zeta)\,d\zeta-3\int\zeta^\lambda\omega_{8/3}(\bar x\zeta)\,d\zeta\qquad(\lambda\in F^0),
```
```math
y\,x^{(\lambda-\gamma)^*}=\frac23\sum_{v^3=1}\bar v\int\zeta^\lambda\bigl(1+\mathrm{Re}(vy\zeta^{-\gamma})\bigr)(4\omega_3-3\omega_4)(\bar x\zeta)\,d\zeta\qquad(\lambda\in F^1),
```
because $`4(1-2t)-3(1-\frac83t)=1`$ and $`4(1-3\rho)-3(1-4\rho)=1`$. All measures on the right are combinations of probability measures with the property (a). So the sets $`\tilde F^0=\{\lambda^*\}\subsetℤ\setminus\{0\}`$ and $`\tilde F^1=\{((\lambda-\gamma)^*,1)\}\subsetℤ^2\setminus\{0\}`$ satisfy $`S(F^i)\le14\,S(\tilde F^i)`$ and $`N_\delta(\tilde F^i)\le14\,N_\delta(F^i)`$. If $`S(F_m)\to\infty`$ and $`N_\delta(F_m)\le c(\delta)`$, then by Drury's theorem and [FF], Lemma 3.3, $`\sup_mS(F_m^i)=\infty`$ for $`i=0`$ or for $`i=1`$; by Fact 3 (b) (P) fails for a direct sum of groups $`ℤ`$ or $`ℤ^2`$, and by [T], Corollary 4, for $`ℤ`$. $`\square`$

## 5. Attempts to break Theorem B: unbounded number of components, growing $`k`$

1. **Without the bound on the number of components Theorem B is exactly the open implication "(P) for $`ℤ`$ implies (P) for all groups".** Every subset of $`\bigoplus_Nℤ/N`$ would be allowed, and by [T], Corollary 5, this group decides the question for all groups. So a counterexample without the bound would settle the question which Section 5 of the note leaves open. The note does not claim anything here. From groups of bounded exponent no counterexample can come, because (P) holds there ([T], Fact 1).
2. **The proof uses the bound in three places:** the free interval $`[s_g,s_{g+1})`$, the finite number of parts (Drury), and the constant $`C`$.
3. **In this proof $`C`$ cannot be chosen independently of $`k`$.**
   * *Norms.* For $`p=\prod_{j\le k}\frac13(\varepsilon_{j,0}+\omega\varepsilon_{j,1}+\omega^2\varepsilon_{j,2})`$ on $`\{1,-1\}^{3k}`$, $`\omega=e^{2\pi i/3}`$, all characters have $`k`$ components, $`M_i=2`$, all are big, and the class is $`(g,a,b)=(0,0,k)`$. As $`|\varepsilon_0+\omega\varepsilon_1+\omega^2\varepsilon_2|`$ is $`0`$ or $`2`$, $`\|p\|_\infty=(2/3)^k`$. But $`\tilde p`$ is the same product with free variables $`y_{j,m}\in𝕋`$, so $`\|\tilde p\|_\infty=1`$. Hence $`C\ge(3/2)^k`$ in $`\|\tilde p\|_\infty\le C\|p\|_\infty`$.
   * *Sidon constants.* Let $`Y_t\subset\{0,1\}^n`$, $`n=2^t`$, be the quasi-independent set of [T], Remark 2, with $`\frac12n\log_2n`$ elements. Put $`\tilde F=\{(u,𝟏-u):u\in Y_t\}\subset\{0,1\}^{2n}`$, where $`𝟏`$ is the vector with all coordinates $`1`$, and let $`F`$ be its image in $`(ℤ/2)^{2n}`$. All elements of $`F`$ have exactly $`n`$ components, all big. So $`F`$ is one part, of class $`(0,0,n)`$, and its set $`\tilde F`$ according to Lemma 2 is the one just defined (in the coordinates $`y_i`$). $`\tilde F`$ is quasi-independent, so $`S(\tilde F)`$ is at most an absolute constant (see [T], Section 5, for the reference). On $`\{1,-1\}^{2n}\ni(\varepsilon,\varepsilon')`$ the character $`(u,𝟏-u)`$ is $`\prod_i\varepsilon'_i\prod_i(\varepsilon_i\varepsilon'_i)^{u_i}`$; up to the common factor $`\prod_i\varepsilon'_i`$ of modulus $`1`$ these are the characters of $`Y_t`$ modulo $`2`$, so $`S(F)\ge c(\log n)^{1/2}`$ by [T], Remark 2. Hence $`C\ge c'(\log k)^{1/2}`$ in $`S(F')\le C\,S(\tilde F)`$ for $`k=n`$, and then for all $`k\ge2`$ (take the largest $`2^t\le k`$), for the sets $`\tilde F`$ of the proof.

   This is no counterexample to Theorem B, since the group has exponent $`2`$. It shows that the hypothesis is used where the text says so.

I also tried the borderline cases $`t_i=s_g`$, $`t_i=s_{g+1}`$, $`M_i=2,3`$, elements without components in the $`C_i`$, empty parts $`F_m^\tau`$, and mixed orders $`M_i`$ in one element. The proof covers all of them.

## 6. General questions

* *Is a constant used before it is chosen?* No. The points $`\alpha_u`$, $`\theta_0`$, $`\theta_1`$ are fixed once for each $`(k,g,a,b)`$; then $`B_Q`$ and $`C`$ are defined.
* *Does a constant depend on something it must not depend on?* No. $`C`$ depends on $`k`$ only. In Theorem B this is needed for all $`m`$ at once, and it is there.
* *Is a sentence stronger than what is proved?* No. (For the reason given in Section 5 of the note see F3.)
* *Hidden assumptions?* None, except the trivial facts in F1 and F2.

## 7. Tests (folder `checks/bounded-rank-2/`, with the outputs; numerical evidence is not a proof)

| Program | What was tested | Result |
|---|---|---|
| `t1_kernels.py` | (3.1), computed from the definition of $`K_z`$, rational arithmetic, $`M=2,\dots,24`$, all $`\lambda`$, 60 parameter triples | exact in 53820 cases; coefficients $`\ge0`$, sum $`\le1`$, no trivial character for $`\lambda\not\equiv0`$ |
| same, floating point | density, mass and (3.1) for random $`z`$, $`M\le40`$ | density $`\ge0`$, mass 1, error $`3\cdot10^{-14}`$ |
| `t2_formula33.py` | Step 2 and (3.3), rational arithmetic, $`k=1,2,3`$, 14044 elements $`\chi`$, among them all with one component for $`M\le80`$ ($`k=1`$) and all with two components for $`M_i\le13`$ ($`k=2`$) | exact in all cases, for all classes $`(g,a,b)`$ that were met |
| same, floating point | the measures $`\kappa^Q_z`$ as arrays on $`H`$, $`k=1,2`$, up to three factors, 242 characters | error $`2\cdot10^{-11}`$, all densities $`\ge0`$ |
| `t3_second_derivation.py` | Section 4.1, rational arithmetic, 12914 elements $`\chi`$; and with measures on $`H`$ | exact; error $`10^{-13}`$; densities positive |
| `t4_norms.py` | best constants in $`\Vert \tilde p\Vert _\infty\le C\Vert p\Vert _\infty`$ for small groups (convex optimisation); the examples of Section 5; statement (a) for random $`\nu`$ | constants found between 1.0 and 2.7 for $`k\le2`$; ratio $`1.5`$ for one factor and $`2.25`$ for two; statement (a) confirmed |
| `t5_one_cyclic_group.py` | both formulas of Section 4.2, rational arithmetic, $`N=2,\dots,160`$, all $`\lambda`$ | exact in all 12720 cases |

## 8. Limits

The proofs of the results quoted from [T] and [FF], Drury's theorem and the theorem on quasi-independent sets (used only in Section 5 of this report) were not checked again. I made no search in the literature; credits are not part of my audit. Section 2 of the note (Lemma 1, Theorem A) was read once, not audited line by line.
