*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-LAYERED-SETS.md`: Sections 0, 2 and 3. Its verdict on this part is VALID: no error and no gap. The findings are editorial: F1 to F4 and the remark on the hypothesis on the coefficients are carried out in the published version, and F5 needs no change. The report uses the letters of the audited version; the thresholds that are called θ_2 and θ_3 there (Section 3.2 of the note) are now called σ and τ. Section 6 contains a second, complete proof of this critical step (two sets with equal numbers of slots) by another method. sha256 of the original report: a5786563175b687163f380246d56788f75ca8bbdff4dd17e8eb37ac528f21f05.*

# Audit A of `NOTE-LAYERED-SETS.md`: Sections 0, 2 and 3

**Object.** The audited version of `NOTE-LAYERED-SETS.md` (61320 bytes, sha256 `e98a6d052a84c3a6ddc6617f3e29879b70e8a76da3d4c1eba3c9dc12765bc164`) and a proposal for the text on the problem sheet. The hashes were checked. I went through Sections 0, 2 and 3 line by line twice, and read the rest of the note once. I opened no report of another agent.

**Result.** The part as a whole is **VALID**. I found no error and no gap. No constant is used before it is chosen, none depends on something it must not depend on, and no statement claims more than its proof gives. There are five editorial remarks (Section 2 below); correctness depends on none of them. The step I consider most critical is Section 3.2 of the note (two sets with equal numbers of slots). Section 6 below gives a second, complete proof of it by a different method.

## 1. Verdicts

| Item | Verdict |
|---|---|
| Section 0: quasi-independence modulo $`\Gamma_1`$, duality remarks | VALID |
| (0.1): $`n(F)`$ is monotone, $`n(F)\le\log\lvert W\rvert`$, $`n(F)\le2\lvert F\rvert\log5`$ | VALID |
| (0.2) | VALID |
| (0.3) | VALID |
| (0.4) | VALID |
| Lemma 0.1 (quantitative form of (S)) | VALID |
| Section 2: definition of *m*-free sets and the remarks after it | VALID |
| Lemma 2.1 | VALID |
| Lemma 2.2 (a), (b), (c) | VALID |
| Section 3: ov is symmetric and translation invariant | VALID |
| Lemma 3.1 (i), (ii) | VALID |
| Theorem 3.2, case 3.1 (different numbers of slots) | VALID |
| Theorem 3.2, case 3.2 (equal numbers of slots) | VALID |
| Theorem 3.2, case 3.3 (three or more sets, induction) | VALID |
| Theorem 3.2 | VALID |
| Closing remark of Section 3 ($`a=2`$: the maximum of $`r_\Sigma`$ is ov) | VALID |
| **Sections 0, 2 and 3 as a whole** | **VALID** |

## 2. Findings

All findings are editorial. None of them is needed for correctness.

**F1. Section 3.2, Step 2, choice of $`\theta_3`$.** The number *J* in (3.3) depends on the sets, while the text says that $`\theta_3`$ depends on $`k,\eta_1,\theta_2`$ only. This is true, because Step 1 gives $`J\le4k/\eta_1`$, but it is not said. Corrected text: "and then $`\theta_3`$, depending on $`k,\eta_1,\theta_2`$, so small that (3.3), with *J* replaced by its bound $`4k/\eta_1`$ and with $`\nu=\lceil\theta_2^{-1}\log(1/\theta_3)\rceil`$, is at most $`\frac{\eta_1}{4k}d`$."

**F2. Section 3.2, notation.** $`\theta_2,\theta_3`$ are thresholds there, but the assertion $`T(s,a,\eta)`$ has already introduced $`\theta_s(a,\eta)`$ for $`s=2,3,\dots`$. Suggestion: call the thresholds $`\sigma`$ and $`\tau`$, and close 3.2 with "so for systems with equal numbers of slots $`T(2,2k,\eta)`$ holds with $`\theta_2(2k,\eta)=\eta_1\tau/8`$ and $`d_2(2k,\eta)=16k/(\tau\eta_1)`$".

**F3. Theorem 3.2 and $`T(s,a,\eta)`$, uniformity.** The proof gives $`\theta`$ and $`d_0`$ that do not depend on $`\Gamma`$, *m*, the types $`q_x`$ or $`|I|`$. The notation $`\theta(a,\eta)`$ says so, and Lemma 4.1 needs it. A half-sentence would make it explicit.

**F4. Section 3.3, final choice of the constants.** It is left to the reader. It is correct; for the record: let $`C\ge1`$ be the constant $`C(a)`$ in the last estimate of $`\sum_w\beta(w)`$. Take $`\eta'=\eta^2/(4a!)`$, $`\eta''=\eta'/(4C)`$, let $`\theta_s(a,\eta)`$ be the minimum of $`\theta_{s'}(p,\eta'')`$, and let $`d_s(a,\eta)`$ be the maximum of $`(4a!/\eta)^2`$, $`(4C/\eta')^2`$ and the $`d_{s'}(p,\eta'')`$, over the finitely many pairs $`2\le s'\le s-1`$, $`s'\le p\le2a`$. Then the two terms of (3.7) are at most $`\frac\eta2d^{a/2}`$ each.

**F5. Harmless surplus.** In Lemma 2.1 the bound $`t=2+\lfloor\log_2m\rfloor`$ is one more than needed, and $`q_i=1`$ never occurs (it would force $`|H_i|=1`$, but $`|H_i|>|H_{i-1}|^{1/2}\ge1`$). In Section 0 the net argument for $`n(F)\le2|F|\log5`$ gives an empty net if $`F=\emptyset`$, where the bound is trivial. No change is needed.

**A remark that is not a finding.** The hypothesis $`c_b=\pm1`$ in Theorem 3.2 cannot be dropped. If $`A\subsetℤ`$ is $`2m`$-free of type $`\infty`$ with *d* elements ($`m\ge2`$) and $`B=2A`$, then *A* and *B* are *m*-free and $`\mathrm{ov}(A,B)=1`$, but $`2h-g=0`$ has $`d=d^{a/2}`$ solutions ($`a=2`$). The note uses the theorem only with $`c_b=\pm1`$, and Lemma 3.1 (i) in all other cases. One sentence after the theorem could tell the reader why.

## 3. Section 0, line by line

* **Quasi-independence.** $`n_x=1,\ n_{x'}=-1`$ shows that the elements are distinct modulo $`\Gamma_1`$. The duality statements are standard.
* **Norming number.** Monotone, since $`C_{F'}\subset C_F`$. If $`F\subset W`$, one point in each of the $`|W|`$ cosets of $`W^\perp`$ gives $`\|q\|_\infty=\max_{𝒩}|q|`$. For the net: a maximal $`\frac12`$-separated subset of the unit sphere of the real $`2|F|`$-dimensional space $`C_F`$ has at most $`(5/4)^{2|F|}/(1/4)^{2|F|}=5^{2|F|}`$ elements; $`\|q-q'\|_\infty\le\frac12`$ and $`|q'(g)|=1`$ give $`|q(g)|\ge\frac12`$.
* **(0.2).** $`\prod_b(1+\mathrm{Re}\,b)=\sum_n2^{-|n|}\sum_bn_bb`$. A character of *G* is trivial on $`\Gamma_1^\perp`$ exactly if it belongs to $`\Gamma_1`$. So the integral over $`\Gamma_1^\perp`$ is the term $`n=0`$, and the left side of (0.2) is a Fourier coefficient of a probability density. Elements with $`2b\in\Gamma_1`$ cause no problem. The bound is sharp (one element of order 2 modulo $`\Gamma_1`$, $`\chi=b`$).
* **(0.3).** $`\sum_k(\lambda/2)^{2k}/(k!)^2\le e^{\lambda^2/4}`$. With $`\lambda=\sqrt2\,s/n`$ the exponent is $`-s^2/n+s^2/(2n)`$. Four directions suffice, since $`\max_l\mathrm{Re}(\mathrm i^lz)\ge|z|/\sqrt2`$.
* **(0.4).** The derivative of $`s-s^2+s^4/4`$ is $`1-2s+s^3=(s-1)(s^2+s-1)`$.

**Lemma 0.1.**

1. *Negation.* The strict inequality gives $`p\ne0`$; normalise $`\|p\|_\infty=1`$. For $`c\ge1`$ the assertion is trivial, so $`c<1`$.
2. *Smoothing.* $`k=|H|^{-1}|\sum_{\chi\in H}\chi|^2`$ has $`\hat k(\gamma)=|H\cap(H+\gamma)|/|H|`$. As $`\int p\,d(\nu*k)=\sum_\gamma\hat p(\gamma)\hat\nu(-\gamma)\hat k(-\gamma)`$, the set $`E=-F`$ is the right one, and small $`\varepsilon`$ keeps the strict inequality.
3. *Choice of $`\delta_{J+1}`$.* $`\delta_{J+1}\le(c/16)/(7/8)<1`$. The sets $`F_J`$ are disjoint because $`F_{J+1}\subset\Lambda\setminus\Phi_{J+1}`$.
4. *Translation.* By Fubini the average over *t* of $`\int U_Jp_tu_t`$ is $`\int U_J\int pu>c\int U_J`$, so some *t* has real part at least $`c\int U_J`$. Translation changes neither the spectrum and the norm of *p* nor $`|\hat u|`$.
5. *(0.6).* The term $`\chi'=\chi`$ is $`\hat U_J(\chi)`$, since $`\hat u_t(0)=1`$. The rest is at most $`\delta_{J+1}\|\hat U_J\|_{\ell^1}`$. At $`\chi=0`$ the deviations add up to at most $`\sum_{i\ge0}c2^{-i-4}=c/8`$. So $`\int U_{J+1}\in[\frac78,\frac98]`$; only earlier instances of (0.6) are used, so there is no circularity.
6. *Limit.* A uniform limit of finitely supported functions is in $`c_0(\Gamma)`$. A bounded sequence of measures has a weak* cluster point (along a net if *G* is not metrizable), and its transform is the pointwise limit.
7. *Lower bound.* $`\mathrm{Re}\int p_jU_j\ge c\int U_{j-1}\ge\frac78c`$, and the later changes add up to at most $`\sum_{J\ge1}c2^{-J-4}=\frac c{16}`$. The note's $`\frac c2-\frac c8>\frac c4`$ is weaker and correct.
8. *Contradiction.* The reflected measure has the transform $`\gamma\mapsto\hat\mu(-\gamma)\in c_0(\Gamma)`$. (S) is used once, for this measure. $`\int p_jd\mu=\int f(g)p_j(-g)dg`$; for large *j* the spectrum of *h* misses $`F_j`$, so the modulus is less than $`c/8`$.

$`\delta`$ and $`\Phi`$ depend on $`\Lambda`$ and *c* only. The statement and the proof are those of Lemma 1 of [N] (`NOTE-SETS-WITH-PROPERTY-S.md`), with more details.

## 4. Section 2, line by line

**Remarks on *m*-free sets.** One element: $`1\cdot0=0`$ would give $`q\mid1`$; for $`q<\infty`$ the order divides *q* and is a multiple of *q*; for $`q=\infty`$ an order $`\le m`$ would contradict (F1). For $`q<\infty`$ an *m*-free set is simply a basis of a direct sum of copies of $`ℤ_q`$, because coefficients can be reduced modulo *q* to modulus $`\le q/2\le m`$. So composite *q* needs no special treatment.

**Lemma 2.1.**

* *Invariant* $`q_i(h-v_i)=0`$ on $`H_i`$ if $`q_i<\infty`$. For $`h\in H_{i+1}`$ we have $`c(h-v_{i+1})=c(h-v_i)-c(v_{i+1}-v_i)=0`$ and, as $`v_{i+1}\in H_i`$, $`q_i(h-v_{i+1})=0`$. Bezout gives the gcd.
* *Number of steps.* The first step leads from $`\infty`$ to some $`c\le m`$. Every later step passes to a proper divisor. So there are at most $`1+\lfloor\log_2m\rfloor\le t`$ steps, and $`|H^*|\ge|H|^{2^{-t}}`$.
* *(2.1)* is the stopping rule. $`q=1`$ is impossible because $`|H^*|>1`$.
* *Greedy choice.* For fixed $`c,(c_j)`$ the forbidden *h* form one fibre of $`h\mapsto c(h-v)`$, so there are at most $`|H^*|^{1/2}`$ of them, and there are at most $`m(2m+1)^d`$ choices. The case $`c=1`$ gives $`g_i\ne0`$ and distinctness.
* *(F1).* Let *i* be the largest index with $`q\nmid c_i`$. The later terms vanish by (F2), or because $`c_j=0`$ if $`q=\infty`$. Then $`|c_i|g_i=\sum_{j<i}(\mp c_j)g_j`$, which was excluded.
* *Mixed orders.* The proof uses only divisibility and Bezout, so finite and infinite orders may be mixed. $`K_0`$ depends on *m* and *d* only.

**Lemma 2.2.**

* (a) $`ℙ(|S|\ge s)\le4e^{-s^2/4}`$ and $`1+\int_0^\infty se^{-s^2/8}ds=5`$. Only quasi-independence is used.
* (b) The coefficients of the relation are in $`\{-2,\dots,2\}`$. No element occurs at exactly one position, hence none at exactly three. So there is a pairing, the number of quadruples is at most $`3d^2`$, and (0.4) gives $`1-\frac34`$.
* (c) The coefficients are $`\pm c`$ and $`n_hc`$.

(F1) is used with coefficients up to $`\max(2,|c|)\le m`$ only.

## 5. Section 3, line by line

**Overlaps.** $`(H+v)\cap H'`$ is a translate of $`H\cap(H'-v)`$, and $`x\mapsto v-x`$ maps $`(H+v)\cap(-H')`$ onto $`(H'+v)\cap(-H)`$. A translation of *H* or *H*′ only changes *v*.

**Lemma 3.1.** (i) Dropping the distinctness only adds solutions. Hölder's inequality with *a* factors and Lemma 2.2 (c), (a) give the bound; $`C(a)`$ does not depend on *m*, *q* or $`\Gamma`$. (ii) Two solutions give functions $`n,n'`$ with values in $`\{-1,0,1\}`$ and $`|n_h-n'_h|\le2\le m`$. If exactly one of them is nonzero at *h*, then $`q\mid\pm1`$, which is impossible. So the sets of elements agree.

**Reduction.** A system in Theorem 3.2 has $`2\le s\le a`$ values, and $`2^aa+2\ge2^sa+2`$. The induction is on *s*, for all lengths *a* at once; the base $`s=2`$ is proved for all lengths. So it is well founded.

**3.1.** $`r_\Sigma(u)\le l!\,d^k`$ with $`k\le(a-1)/2`$.

**3.2.**

* $`|\Omega|\ge\eta_1d^k`$, since every first half has at most $`k!`$ second halves.
* *Step 1.* *z* is determined by the other $`k-1`$ coordinates. The $`C_j`$ are disjoint, so $`J\le4k/\eta_1`$. At most $`k\,d^{k-1}\frac{\eta_1}{4k}d=\frac{\eta_1}4d^k`$ elements of $`\Omega`$ are lost; $`1-\frac14=\frac34`$.
* *Step 2.* The new data of $`C^{yes}`$ are again those of a class. A history has at most *k* *yes* steps and at most $`\nu`$ *no* steps, and $`(\nu+1)\sum_{i\le k}\binom{k+\nu}i\le(k+\nu+1)^{k+1}`$. Small final classes cost another $`\frac{\eta_1}4d^k`$. The products of final classes are disjoint, so one of them has density at least $`\eta_1/2`$.
* *Step 3.* In (3.6) the coefficients differ by at most $`2(k+1)=a+2\le m`$. The exceptional probability is at most $`6k^3\theta_2+k/(\theta_3d)\le\frac{\eta_1}{16}+\frac{\eta_1}{16}`$. For the remaining tuples (at least $`\frac{\eta_1}4|𝒫|`$) the $`k+1`$ sets are disjoint. Counting the points where (3.6) is not 0 modulo *q*′ gives $`k=|N^*|+\sum_i|\mathrm{supp}\,n^{(i)}_{h_i}|`$. All *k* supports are nonempty, so each has one element. This gives an overlap of at least $`\frac{\eta_1\theta_3}8d`$.
* The constants are chosen in the order $`\eta,\eta_1,\theta_2,\theta_3,\theta,d_0`$. Of *H* only $`|H|=d`$ is used; only *H*′ has to be free.

**3.3.**

* $`b_0\le a/3\le(a-1)/2`$ for $`a\ge3`$. The convolution formula is right because no condition links slots with different *x*.
* Small values of $`\rho_1`$ contribute at most $`2b_1!\,d^{b_0}`$, and $`\sum_w\rho_0(w)^2\le b_0!\,d^{b_0}`$. This gives (3.7).
* The relation "$`x(b)=x(b')`$ and $`h_b=h'_{b'}`$" is a matching. If all pairs are inert, *h*′ is determined by *h* and a bijection. So $`\beta\ge\rho_1^2-b_1!\,\rho_1\ge\frac12\rho_1^2`$ above the threshold.
* The pairs and singles that remain form a system with right side 0: different ones with the same *x* carry different elements, and their coefficients have modulus at most 2 and are not divisible by the type.
* $`p_2\ge1`$: the exponent is $`i+\frac{p+p_2}2=b_1-\frac{p_2}2`$, by Lemma 3.1 (i) alone.
* $`p_2=0`$: all coefficients are $`\pm1`$ and $`p=2(b_1-i)\ge2`$. One value of *x* gives at most $`p!\,d^i`$ with $`i\le b_1-1`$. Otherwise $`T(s',p,\eta'')`$ applies with $`2\le s'\le s-1`$, $`s'\le p\le2a`$, $`2^{s'}p+2\le2^sa+2\le m`$.

**Single questions.**

* *Coincidences.* The definition of $`r_\Sigma`$ excludes equal elements in slots with the same *x*. Slots with different *x* may carry the same element. These solutions are counted, and no step of the proof excludes them.
* *Different types.* 3.1 uses Lemma 3.1 (ii) for one set only, 3.2 uses the type of *H*′ only, and in 3.3 every pair is judged by its own $`q_x`$.
* *Size of m.* (F1) is applied with coefficients up to 2 in Lemma 3.1 (ii) and in 3.3, and up to $`a+2`$ in (3.6).
* *Common translate, $`H_1=-H_2`$, containment.* If $`H_2=H_1+v`$ or $`H_2=v-H_1`$, there are about $`d^{a/2}`$ solutions for suitable signs ($`a=4`$: $`h_1-h_2+g_1-g_2=0`$ with $`g_1=h_2+v`$, $`g_2=h_1+v`$). In both cases $`\mathrm{ov}=d`$, so the hypothesis excludes them; this is why both signs are needed in the definition of ov. All sets have *d* elements, so containment means equality. A common part of $`\beta d`$ elements gives $`\mathrm{ov}\ge\beta d`$.
* *Power of d.* These examples show that for even *a* the order $`d^{a/2}`$ is reached if the overlaps are of order *d*. So the exponent is the right one, and the factor $`\eta`$ can come only from small overlaps.

## 6. Second proof of the critical step $`T(2,2k,\eta)`$

The method differs from that of the note. There is no covering of *H* by finitely many sets $`A_z`$ and no comparison with one fixed solution. Instead, one dense product of classes is found by the Cauchy–Schwarz inequality, popular pairs are removed by a density increment, and solutions at neighbouring vertices of a cube are compared.

**Claim.** For $`k\ge1`$ and $`\eta\in(0,1)`$ there are $`\theta\in(0,1)`$ and $`d_0`$, depending only on *k* and $`\eta`$, such that the following holds. Let $`m\ge3`$, let $`H,H'\subset\Gamma`$ have $`d\ge d_0`$ elements each, and let *H*′ be *m*-free of type *q*′. Let $`c_i,c'_j=\pm1`$ and $`u\in\Gamma`$. If (3.1) has more than $`\eta d^k`$ solutions, then $`\mathrm{ov}(H,H')\ge\theta d`$.

*Notation.* Let $`\Omega\subset H^k`$ be the set of first halves of solutions. By Lemma 3.1 (ii), $`|\Omega|\ge\eta_1d^k`$ with $`\eta_1=\eta/k!`$. For $`y\in\Omega`$ fix one solution $`(y,g_1,\dots,g_k)`$ and let $`N_y=\sum_jc'_j𝟏_{\{g_j\}}`$. This function on *H*′ has values in $`\{-1,0,1\}`$ and exactly *k* nonzero values, and

```math
\sum_ic_iy_i+\langle N_y\rangle=u.\qquad(S1)
```

Classes $`(C,z,(n_h)_{h\in C})`$ are defined as in the note, with $`C\ne\emptyset`$: $`h=z+\langle n_h\rangle`$, $`n_h:H'\to\{-1,0,1\}`$, $`|\mathrm{supp}\,n_h|\le k`$. The density of $`\Omega`$ in a product set $`P\subset H^k`$ is $`|\Omega\cap P|/|P|`$.

**(A) A dense product of classes.** Put $`\delta_0=\eta_1`$, $`\delta_i=\delta_{i-1}^2`$. We find successively classes $`C^{(1)},\dots,C^{(k)}`$ with $`|C^{(i)}|\ge\delta_id`$ such that $`\Omega`$ has density at least $`\delta_i`$ in $`P_i=C^{(1)}\times\dots\times C^{(i)}\times H^{k-i}`$. For $`i=0`$ this holds. Suppose that it holds for $`i-1`$. Write the points of $`P_{i-1}`$ as $`(h,y')`$, where *h* is the *i*-th coordinate. Let $`\Omega(y')=\{h\in H:(h,y')\in\Omega\}`$, and let $`w(h)`$ be the proportion of the *y*′ with $`(h,y')\in\Omega`$. The average over *y*′ of

```math
\frac{|\{y\in\Omega\cap P_{i-1}:y_i\in\Omega(y')\}|}{|P_{i-1}|}
```

is $`d^{-1}\sum_hw(h)^2\ge\bigl(d^{-1}\sum_hw(h)\bigr)^2\ge\delta_{i-1}^2`$. Fix *y*′ for which the quotient is at least $`\delta_{i-1}^2`$, and let $`C^{(i)}=\Omega(y')`$. The numerator is $`|\Omega\cap P_i|`$, and $`|P_i|=|P_{i-1}|\,|C^{(i)}|/d`$. So $`|C^{(i)}|/d`$ and the density of $`\Omega`$ in $`P_i`$ are both at least $`\delta_i`$. By (S1), $`C^{(i)}`$ is a class with $`z^{(i)}=c_i\bigl(u-\sum_{i'\ne i}c_{i'}y'_{i'}\bigr)`$ and $`n_h=-c_iN_{(h,y')}`$.

Result: $`\Omega`$ has density at least $`\delta_k=\eta_1^{2^k}`$ in $`P=\prod_iC^{(i)}`$, and $`|C^{(i)}|\ge\delta_kd`$.

**(B) Removal of popular pairs.** Let $`\kappa\in(0,1)`$. Suppose that for some *i* and some $`(g,e)\in H'\times\{1,-1\}`$ the proportion *t* of the $`h\in C^{(i)}`$ with $`n_h(g)=e`$ is at least $`\kappa`$. Let $`\delta`$ be the present density of $`\Omega`$ in *P*, and define $`C^{yes},C^{no}`$ as in the note.

* *Yes step.* If the density in the product with $`C^{yes}`$ in place of $`C^{(i)}`$ is at least $`\delta/2`$, pass to this product.
* *No step.* Otherwise $`t<1`$, and the density in the product with $`C^{no}`$ is at least $`\delta\frac{1-t/2}{1-t}\ge\delta(1+\frac t2)\ge\delta(1+\frac\kappa2)`$. Pass to this product. Since a density is at most 1, $`1-t\ge\delta(1-\frac t2)\ge\frac\delta2`$; so $`|C^{no}|\ge\frac\delta2|C^{(i)}|`$.

Repeat this as long as possible. Every *yes* step removes one point from all supports in $`C^{(i)}`$, so there are at most $`k^2`$ *yes* steps in total. A *no* step does not lower the density. So the density is always at least $`\delta_*:=2^{-k^2}\delta_k`$, which does not depend on $`\kappa`$. Since the density stays at most 1, there are at most $`R=\log(1/\delta_*)/\log(1+\frac\kappa2)`$ *no* steps. At the end $`\Omega`$ has density at least $`\delta_*`$ in $`P=\prod_iC^{(i)}`$, we have

```math
|C^{(i)}|\ge\tau d,\qquad\tau=\delta_k\min(\kappa,\delta_*/2)^{k^2+R},
```

and in every $`C^{(i)}`$ every pair $`(g,e)`$ has proportion less than $`\kappa`$.

**(C) Cubes.** Choose $`h_i^0,h_i^1\in C^{(i)}`$ $`(1\le i\le k)`$ independently and uniformly. By *k* applications of the Cauchy–Schwarz inequality all $`2^k`$ points $`(h_1^{w_1},\dots,h_k^{w_k})`$, $`w\in\{0,1\}^k`$, belong to $`\Omega`$ with probability at least $`\delta_*^{2^k}=:4\rho`$. Let $`S_i^\varepsilon=\mathrm{supp}\,n_{h_i^\varepsilon}`$. For fixed *g* we have $`ℙ(g\in S_i^\varepsilon)\le2\kappa`$, and $`𝔼|S_i^\varepsilon|\le k`$. So, by independence, some two of these 2*k* sets meet with probability at most $`\binom{2k}2\,2\kappa k\le4k^3\kappa`$. Moreover $`S_i^\varepsilon=\emptyset`$ only for $`h_i^\varepsilon=z^{(i)}`$, which has probability at most $`1/(\tau d)`$. Take $`\kappa=\rho/(4k^3)`$; this is allowed, since $`\rho`$ depends only on *k* and $`\eta`$. Let $`d\ge d_0:=2k/(\tau\rho)`$. Then with probability at least $`4\rho-\rho-\rho=2\rho`$

```math
\text{all these points are in }\Omega,\text{ and the }2k\text{ sets }S_i^\varepsilon\text{ are nonempty and pairwise disjoint.}\qquad(S2)
```

Consider such a choice. Let $`y=(h_1^0,\dots,h_k^0)`$, let $`y^{(i)}`$ be the point *y* with $`h_i^1`$ in place of $`h_i^0`$, and let $`M_i=n_{h_i^1}-n_{h_i^0}`$. By (S2) the function $`M_i`$ has values in $`\{-1,0,1\}`$, $`\mathrm{supp}\,M_i=S_i^0\cup S_i^1`$ has at least 2 elements, and the sets $`\mathrm{supp}\,M_i`$ are pairwise disjoint. As $`\langle M_i\rangle=h_i^1-h_i^0`$, (S1) for $`y`$ and $`y^{(i)}`$ gives

```math
\bigl\langle N_{y^{(i)}}-N_y+c_iM_i\bigr\rangle=-c_i(h_i^1-h_i^0)+c_i\langle M_i\rangle=0 .
```

The coefficients have modulus at most $`3\le m`$. So by (F1) for *H*′

```math
N_{y^{(i)}}\equiv N_y-c_iM_i\pmod{q'}\quad\text{on }H'\qquad(\text{equality if }q'=\infty).\qquad(S3)
```

Each of $`N_y`$ and $`N_{y^{(i)}}`$ is $`\not\equiv0`$ at exactly *k* points, and by (S3) they agree modulo *q*′ outside $`\mathrm{supp}\,M_i`$. So both are $`\not\equiv0`$ at the same number $`A_i`$ of points of $`\mathrm{supp}\,M_i`$. At every point of $`\mathrm{supp}\,M_i`$ we have $`M_i=\pm1\not\equiv0`$, so by (S3) at least one of the two functions is $`\not\equiv0`$ there. Hence $`2A_i\ge|\mathrm{supp}\,M_i|\ge2`$. On the other hand $`\sum_iA_i\le|\mathrm{supp}\,N_y|=k`$, because the sets $`\mathrm{supp}\,M_i`$ are disjoint. So $`A_i=1`$ and $`|\mathrm{supp}\,M_i|=2`$ for all *i*, and every $`S_i^\varepsilon`$ has exactly one element.

In particular $`h_1^0=z^{(1)}+eg`$ with $`g\in H'`$, $`e=\pm1`$. Since (S2) has probability at least $`2\rho`$, this holds for at least $`2\rho|C^{(1)}|`$ elements of $`C^{(1)}`$, and with one of the two signs *e* for at least $`\rho|C^{(1)}|\ge\rho\tau d`$ of them. So $`\mathrm{ov}(H,H')\ge|(H-z^{(1)})\cap eH'|\ge\rho\tau d`$. This proves the claim with $`\theta=\rho\tau`$. □

*Remark on the size of m.* This proof needs only $`m\ge3`$. Besides the induction hypothesis, 3.1 and 3.3 use only Lemma 3.1, i.e. $`m\ge2`$. So Theorem 3.2 is true for all $`m\ge3`$, and the condition $`m\ge2^aa+2`$ of the note has ample room. This answers the question whether *m* is large enough compared with the length of the equations.

## 7. Attempts to break the statements, computer tests

This is evidence, not proof; no verdict depends on it. All counts are exact, and *r* is the maximum over all *u*. The programs are in the folder `checks/layered-sets-a/`.

| Test | Range | Outcome |
|---|---|---|
| Lemma 2.1 run as an algorithm (`test_sec2.py`) | 2508 runs in 18 groups ($`ℤ`$, $`ℤ^2`$, torsion 2 to 30, mixed with $`ℤ`$), $`m=2,\dots,6`$ | every claim holds; type and freeness confirmed by brute force; at most 2 steps (in 45 runs the set was too small for the greedy choice, as the lemma allows) |
| Lemma 2.2 (`test_lemma22.py`) | types 2, 3, 4, 5, 6, 8, $`\infty`$, $`d\le12`$ | $`\int e^{\lvert S\rvert^2/8}\le1.153`$ (bound 5), $`\int\lvert S\rvert^4\le2.834`$ (bound 3), $`\int\min\ge0.682`$ (bound 1/4) |
| (0.2) (`test_lemma22.py`) | 400 random triples (group, subgroup, set), exact fractions | at most 1; the value 1 occurs |
| Theorem 3.2, random free sets (`exp1.cpp`) | $`𝔽_2^n,𝔽_3^n,ℤ_4^n,ℤ`$; two and three sets; $`a=2,\dots,6`$; $`d=6,10,14`$ | $`\mathrm{ov}\le2`$; all $`r/d^{a/2}\le0.12`$ at $`d=14`$ |
| 3.2 run as an algorithm, with the cubes of Section 6 (`check_32b.py`, `check_32c.py`) | 772 runs, types 2, 3, 4, 5, 6, 8, $`\infty`$, $`k=2,3`$, $`d\le120`$ | 553 runs reach good tuples; every claim holds, including those of Section 6 (C) |
| Second proof (Section 6), parts (A), (B), (C) run as an algorithm (`check_second_proof.py`, `check_second_proof_cubes.py`) | 1754 runs, types 2, 3, 4, 5, 6, 8, $`\infty`$, $`k=2,3`$, $`d\le60`$; unions of translates and Hamming cubes; 8104 *yes* and 296 *no* steps | 627 runs reach good cubes; every inequality and identity holds |
| Bookkeeping of 3.3 (`check_33.py`) | 738 systems, types 2, 3, 4, $`\infty`$ and mixed 4/2/$`\infty`$ | every claim holds |

**Structured families** (`exp1.cpp`, `exp2.cpp`), chosen to violate Theorem 3.2:

* *$`B=A+v`$, $`B=v-A`$.* $`\mathrm{ov}=d`$, and $`r/d^2`$ is between 0.9 and 2 for matching signs ($`a=4`$, $`d=12,24`$). Excluded by the hypothesis.
* *B a union of C partial translates of A.* $`\mathrm{ov}\approx d/C`$. For $`+A-A+B-B`$, $`d=24`$ and $`C=1,2,3,4,6,12`$ the ratio $`r/d^2`$ is 1.92, 1.00, 0.58, 0.42, 0.25, 0.08 in $`𝔽_2^n`$ and 0.96, 0.46, 0.29, 0.21, 0.13, 0.04 in $`ℤ`$.
* *B a Hamming cube $`[2]^D`$ in the span of A.* (*B* is not free, but for two sets with equal numbers of slots the proofs need only one free set.) Every element lies in *D* partial translates and $`\mathrm{ov}=2`$. In $`𝔽_2^n`$ the ratio $`r/d^2`$ is 0.50, 0.31, 0.19 for $`d=16,32,64`$.
* *Matched sums $`\{a_i+b_i\}`$ together with $`\{a_i\}`$, $`\{b_i\}`$.* All overlaps are 1. For $`a=3`$ we get $`r=d`$. For $`a=6`$ we get $`r=4d(d-1)`$ in $`𝔽_2^n`$ and $`r=d(d-1)`$ in the other groups. Both are smaller than $`d^{a/2}`$ by a power of *d*.
* *Search for bad examples by simulated annealing with the restriction* $`\mathrm{ov}\le2`$ (`anneal.cpp`). $`𝔽_2^n`$, $`+A-A+B-B`$: $`r/d^2=1.33,1.25,0.96,0.89,0.59,0.49`$ for $`d=6,8,10,12,16,20`$. $`𝔽_3^n`$ and $`ℤ_4^n`$, $`+A+A+B+B`$: from 0.89 at $`d=6`$ down to 0.33 and 0.34 at $`d=16`$.

In every family the ratio becomes small together with $`\mathrm{ov}/d`$, as the theorem predicts.

## 8. Use of Sections 0, 2 and 3 in the rest of the note

I read the rest once and found no error. The results of my part are used under their hypotheses:

* *Lemma 4.1.* Theorem 3.2 is applied only if all active blocks are single slots, so $`c_b=\pm1`$, and only for $`2\le a\le r_1`$ with $`m\ge m(r_1)\ge m(a)`$. In the other cases Lemma 3.1 is used, with $`|c_b|\le a_0\le m`$.
* *Section 5.4.* The sets $`H''_x-v_x`$ are *m*-free as subsets of *m*-free sets, and ov is translation invariant. (0.2) is used modulo $`\Gamma_1`$, and Lemma 2.2 (b) for the translated sums.
* *Lemma 4.3 and Section 5.3.* (0.2) with $`\Gamma_1=\{0\}`$, (0.3) and Lemma 0.1 (for probability densities with small coefficients) are used correctly.
* *`NOTE-BOUNDED-EXPONENT.md`.* Its Fact 2 states Corollary E1 correctly.
* *Proposed text for the problem sheet.* Its two items are Theorem E and Corollary E1 as stated in the note. I saw no claim that goes beyond them.

## 9. Limits

Sections 1 and 4 to 7 were read once and not checked line by line; they are the parts of the reports B and C. I did not look up [B] or the paper of Pigno and Saeki. Lemma 0.1 does not depend on them, because its proof in the note is complete.
