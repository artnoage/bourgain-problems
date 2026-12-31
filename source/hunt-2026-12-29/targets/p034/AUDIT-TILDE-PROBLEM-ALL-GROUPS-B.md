*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-TILDE-PROBLEM-ALL-GROUPS.md` (the note) and of `NOTE-TILDE-PROBLEM-LIMIT-OF-METHOD.md` (the supplement): Sections 4 and 5 of the note. Its verdict on this part is VALID: no gap, no wrong constant and no unstated assumption. The remarks in Section 9 are optional: 2 (the constant in Proposition 8 does not depend on the group; the values are given), 3 (as a pointer to Section 7.3 of the report) and 4 (as a sentence on the letters in Section 3.1) are carried out in the published version; 1 concerns a sentence in a proposal for the problem sheet, and the sheet has it in a corrected form. Section 7 contains second derivations of Lemma 7 (d) and of the three steps in the proof of Proposition 8. sha256 of the original report: e44af3df0cab0f511f04118fcda122b636f11a64e2193c650b85138a987501bd.*

# Audit B of `NOTE-TILDE-PROBLEM-ALL-GROUPS.md`: Sections 4 and 5

**Object.** The audited version of `NOTE-TILDE-PROBLEM-ALL-GROUPS.md`, 72334 bytes, sha256 `34b2d7b72077e7e326ee5829f990dfc2e5ef1905df2dff6d57c0a61ab25c9a39`. Sizes and hashes of the note and of the supplement were checked. My part: Section 4 (kernel with a small spectrum) and Section 5 (volume argument), line by line. Taken as given: Lemma 1, Proposition 5, Corollary 6. The whole note was read once. No report of another agent was consulted.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| Lemma 7, parts (a), (b), (c), (d) | **VALID** |
| Proposition 8 | **VALID** |
| Sections 4 and 5 as a whole | **VALID** |

I found no gap, no wrong constant, no constant that depends on $`A`$, and no unstated assumption. Nothing in Sections 4 and 5 has to be changed. Section 9 has optional remarks; one of them concerns a sentence in a proposed text for the problem sheet.

Everything in this part rests on three points:

1. a cell $`K(g_0,\dots,g_3)`$ of the covering is never larger than $`K_0`$; this is (5.6);
2. $`q(S_\delta)\le C_\delta\,q(A)`$; this is Lemma 7 (a) and (d);
3. averages of $`k\asymp_\delta1+q(S)`$ characters are enough, without a factor $`\log|S|`$; this is Step 2.

For each of them there is a second derivation in Section 7. They are independent of the text to different degrees. For point 3 it is a different proof. For point 1 it uses Brunn–Minkowski, too, but replaces the averaging over random points by a convexity and barycentre argument (the idea of the parenthesis after (5.6)); a cross-check with the mean width, which does not use Brunn–Minkowski, confirms a weaker inequality. For point 2 it is only another form of the same idea.

## 2. Lemma 7, line by line

**(a)** Corollary 6 with $`\eta=\frac14`$ gives $`|U|\ge\exp(-H(\frac14)q(A))\ge e^{-Cm}`$ with $`C=\max(1,H(\frac14))`$. This is absolute, because *H* depends on η only. *U* is open and contains 0.

**(b)** $`U=-U`$, so $`\hat\kappa`$ is real and even. The mean over *A* of $`1-\hat\kappa(\gamma)`$ is $`\frac12\int\rho_A(x,0)^2d\kappa\le\frac12\cdot\frac1{16}=\frac1{32}`$. All terms are $`\ge0`$. Each $`\gamma\in A\setminus A_1`$ contributes more than $`\frac1{2|A|}`$, so $`|A\setminus A_1|\le|A|/16`$. In particular $`A_1\ne\emptyset`$.

**(c)** Plancherel: $`\sum_\chi|\hat\kappa(\chi)|^2=\int(1_U/|U|)^2dx=1/|U|`$. So $`S_\delta`$ is finite.

**(d)** With $`\hat\kappa(\psi-b)=\int\overline\psi\,b\,d\kappa`$ we get $`\delta|B|<\int\overline\psi F\,d\kappa\le\int|F|\,d\kappa`$.

* *Translation.* ψ disappears in the modulus. Only the quasi-independence of *B* itself is used, not that of $`\psi-B`$. This matters: *q* is not invariant under translations, and Section 7 needs exactly this form, for subsets of $`\Lambda'`$.
* *Real form.* $`e^{ts}\le\cosh t+s\sinh t`$ on $`[-1,1]`$. The product contains only the characters $`\sum n_bb`$ with $`n\in\{-1,0,1\}^B`$; so quasi-independence is the right hypothesis, and elements with $`2b=0`$ do no harm. Result: $`\int e^{t\,\mathrm{Re}(\zeta F)}dx\le(\cosh t)^{|B|}\le e^{t^2|B|/2}`$.
* *Complex form.* $`e^{\lambda|F|}\le\frac12\sum_{j=0}^3e^{2\lambda\mathrm{Re}(\mathrm i^jF)}`$ gives $`\int e^{\lambda|F|}dx\le\frac12\cdot4\cdot e^{(2\lambda)^2|B|/2}=2e^{2\lambda^2|B|}`$.
* *Constant.* $`\lambda=\delta/4`$ gives $`\frac{\delta^2}4|B|-\frac{\delta^2}8|B|=\frac{\delta^2}8|B|\le\log(2/|U|)`$, as stated. This λ is optimal.
* *Use of 0.* $`0\notin B`$ holds automatically. The cases $`\psi=0`$, $`\psi\in B`$ and $`\psi-b=0`$ are allowed and need no separate treatment.

## 3. Proposition 8, line by line

**The operator *T*.** *Tp* has the coefficients $`\hat p(\gamma)\hat\kappa(-\gamma)`$, and $`\int Tp\,d\sigma=\int p\,d(\sigma*\kappa)`$. The signs agree with the hypothesis $`|\hat\kappa(-\gamma)|\ge\frac12`$. κ may be any probability measure; no symmetry and no density is used.

**Step 1 (duality).** Sion's theorem applies. Δ is convex and weak* compact for every compact *G*. *L* is finite, affine and weak* continuous in σ (the integrands are continuous), and convex and continuous in $`a\inℂ^S`$; $`ℂ^S`$ need not be compact. The value $`-\infty`$ of $`\inf_aL(\sigma,\cdot)`$ is harmless. By (5.1) $`\inf_a\max_\sigma L\le c_*<2c_*`$; so a suitable *a* exists, although the infimum need not be attained. $`\lambda\ge0`$ needs $`0\notin A_1`$ and $`0\notin S`$; both are hypotheses. This gives $`\mathrm{Re}\,Tp\le2c_*+\mathrm{Re}\,g`$ and $`\sum|a_\chi|\le2c_*/\delta`$.

**Step 2 (averages of *k* characters).**

* $`\sum_jb_{\chi j}=|\mathrm{Re}\,a_\chi|+|\mathrm{Im}\,a_\chi|\le\sqrt2|a_\chi|`$; so $`\beta=2\sqrt2c_*/\delta`$ is right.
* $`𝒵`$ has $`4|S|+1`$ elements, and there are $`\binom{4|S|+k}k\le(e(4|S|+k)/k)^k`$ multisets of size *k*. (5.2) is right.
* (5.3) is the standard symmetrisation, for random elements with finitely many values.
* The family $`𝒯`$ is random and has repetitions. Section 3.1 defines ρ and *q* for such families, $`q(𝒯)\le q(S)`$, and the bound of Proposition 5 does not depend on $`|𝒯|`$. This is the decisive point, and it is used correctly.
* Cauchy–Schwarz: $`\frac1k\sum_{l}|\cdot|\le\frac1{k_1}\sum_l|\cdot|\le\rho_{𝒯}`$ (sums over the $`k_1\le k`$ members of $`𝒯`$).
* Hoeffding for the real and the imaginary part at level $`\eta/\sqrt2`$ gives $`4e^{-k\eta^2/4}`$. The expected maximum over *X* is at most $`\eta+4|X|e^{-k\eta^2/4}`$, and the last term is $`\le\eta`$ under the stated condition on *k*.
* $`6\beta\eta=6\cdot\frac{2\sqrt2c_*}\delta\cdot\frac\delta{18}=\frac{2\sqrt2}3c_*<c_*`$.
* So $`C_\delta=\frac4{\eta^2}\max\{H(\eta),\log\frac4\eta\}`$ with $`\eta=\delta/18`$ is a possible choice. It depends on δ only.

**Step 3 (volume).**

* *Dimension.* $`C_{A_1}`$ is a complex space of real dimension $`2n`$, $`n=|A_1|`$. This is also right if γ and −γ both belong to $`A_1`$, because the coefficients are independent complex numbers. All bodies live in $`ℝ^{2n}`$.
* *Bodies.* The four directions $`\mathrm i^j`$ bound $`\mathrm{Re}\,h`$ and $`\mathrm{Im}\,h`$ from both sides; so $`K(g_0,\dots,g_3)`$ is convex and compact. It may be empty or have volume 0; then (5.6) is trivial.
* *Covering.* $`T(\mathrm i^jp)=\mathrm i^jTp`$ and $`\mathrm i^jℬ=ℬ`$; so $`Tℬ`$ is covered by $`|𝒢|^4`$ cells.
* *Volumes.* $`|\det_{ℝ}T|=\prod|\hat\kappa(-\gamma)|^2\ge4^{-n}`$, and $`K_0\subset3\sqrt2c_*ℬ=e^{-2}ℬ`$ gives $`\mathrm{vol}\,K_0\le e^{-4n}\mathrm{vol}\,ℬ`$.
* *(5.6).* The only tool is the Brunn–Minkowski inequality for finitely many nonempty compact sets in $`ℝ^{2n}`$, $`\mathrm{vol}(\frac1M\sum K_l)^{1/2n}\ge\frac1M\sum(\mathrm{vol}\,K_l)^{1/2n}`$. No symmetry of the bodies, no Santaló inequality, no sections and no projections are needed. $`\tau_y`$ is diagonal with unimodular entries, hence orthogonal. The points $`y_l`$ exist, because $`𝔼\sum_{\chi\in S}|\frac1M\sum_l\chi(y_l)|^2=|S|/M`$; here $`0\notin S`$ is used. The coefficients of $`g_j\in𝒢`$ have $`\ell^1`$-norm at most β; so the averaged right sides are at most $`3c_*+\beta\varepsilon`$, and $`\overline K\subset(1+\frac{\beta\varepsilon}{3c_*})K_0`$. Then $`\varepsilon\to0`$ with *K* fixed; *M* may depend on ε.
* *Conclusion.* $`4^{-n}\le|𝒢|^4e^{-4n}`$; so $`n\le\frac4{4-\log4}\log|𝒢|\approx1.53\log|𝒢|\le2\log|𝒢|`$.

The case $`S=\emptyset`$ is covered: $`q(\emptyset)=0`$, $`𝒢=\{0\}`$, and the proof shows that then $`A_1=\emptyset`$.

**The final inequality.** Let *k* be the smallest integer with $`k\ge\max\{m,C_\delta(1+q(S))\}`$, $`m=\max(1,q(A))`$. Since $`q(S)\le C'_\delta m`$, this is at most $`C''_\delta m`$, and Proposition 8 gives $`|A|\le\frac{16}{15}|A_1|\le C'''_\delta\,m\log(2+|S|/m)`$.

## 4. Which spectrum has to be controlled?

* **Case (S).** $`R=\Gamma`$ in Lemma 1, so $`S=S_\delta`$: all characters $`\ne0`$ with $`|\hat\kappa|>\delta`$. Here $`|S_\delta|\le\delta^{-2}e^{Cm}`$ and therefore $`|A|\le C_\delta m^2`$.
* **Case (T).** $`R=-\Lambda\cup\{0\}`$, so only $`S=((-\Lambda\cup\{0\})+\Psi)\cap S_\delta`$. On the rest of $`S_\delta`$ the measure σ is not restricted, and Lemma 1 for (T) does not ask for it. Each element of *S* is $`\psi-\lambda`$ with $`\psi\in\Psi`$ and $`\lambda\in\Lambda'_\psi\cup\Phi\cup\{0\}`$, and Lemma 7 (d) with this ψ gives $`q(\Lambda'_\psi)\le Mm`$. So $`|S|\le|\Psi|(f(Mm)+|\Phi|+1)`$.
* **(5.1) holds in both cases.** $`\nu=\sigma*\kappa`$ satisfies $`|\hat\nu|=|\hat\sigma||\hat\kappa|\le\delta`$ on $`(R+\Psi)\setminus\{0\}`$: on *S* because of σ, off $`S_\delta`$ because of κ. Also $`A_1\subset\Lambda\setminus(\Phi\cup\{0\})`$.
* **Is *S* finite?** Yes: $`S\subset S_\delta`$ and Lemma 7 (c).
* **Is $`q(S)\le Cm`$ proved?** Yes: $`q(S)\le q(S_\delta)\le8\delta^{-2}\log(2/|U|)\le8\delta^{-2}(1+Cm)`$, by (d) with $`\psi=0`$ ($`\hat\kappa`$ is even) and (a). Through (a) it rests on Proposition 5.

## 5. Order of the constants

1. $`c_*=e^{-2}/(3\sqrt2)`$ and the constant *C* of Lemma 7 (a) are absolute.
2. Lemma 1 with $`c=c_*`$ gives δ, Φ, Ψ. They depend on Λ only.
3. Then $`\eta=\delta/18`$, $`H(\eta)`$ and $`C_\delta`$. They depend on δ only.
4. In Section 7: *M* and $`C'`$ depend on δ (and *C*); $`D_3`$ and *D* on δ, |Φ|, |Ψ|; $`D_2`$ on Λ.
5. Only now *A* is chosen, and then *m*, *U*, κ, $`A_1`$, *S*, *k*. In the proof of (5.6) ε and *M* come last and disappear.

No constant is used before it is chosen, and none of the constants in 1–4 depends on *A*.

## 6. The two examples

### $`A=\{1,\dots,n\}\subsetℤ`$

* *Kernel.* *U* is the set where $`\frac1n\sum_{j\le n}\cos jx>\frac{31}{32}`$. This is an interval $`(-c_n/n,c_n/n)`$ with $`c_n\to c\approx0.435`$, where $`\frac{\sin c}c=\frac{31}{32}`$. So $`|U|=\frac{c_n}{\pi n}`$ and $`\hat\kappa(j)=\frac{\sin(jc_n/n)}{jc_n/n}>\frac{31}{32}`$ for $`1\le j\le n`$. Hence $`A_1=A`$.
* *Spectrum.* $`|S_\delta|`$ is of the order $`n/\delta`$, and $`q(A)=\log_2n+O(\log\log n)`$: the powers of 2 are quasi-independent, and distinct subset sums give $`2^q\le1+qn`$. So (a), (c) and (d) are true.
* *Conclusion.* $`|A|\le C_\delta\,m\log(2+|S|/m)`$ is false for large *n*. So (5.1) must fail for large *n*, and it does. Let $`2^r\le n<2^{r+1}`$, and let *f* be the Rudin–Shapiro polynomial with coefficients ±1 on $`\{1,\dots,2^r\}`$, $`2^{r/2}\le\|f\|_\infty\le\sqrt2\cdot2^{r/2}`$. The probability measure $`\sigma=(1+\mathrm{Re}f/\|f\|_\infty)dx`$ has coefficients of modulus at most $`\frac1{2\cdot2^{r/2}}\le\frac1{\sqrt{2n}}`$ off 0; this is $`\le\delta`$ if $`n\ge\frac1{2\delta^2}`$. And $`\int f\,d(\sigma*\kappa)\ge\frac{31}{32}\cdot\frac{2^r}{2\|f\|_\infty}\ge0.24\|f\|_\infty>c_*\|f\|_\infty`$.
* *Small n.* For $`n<\frac1{2\delta^2}`$ the conclusion of Proposition 8 is trivially true, since every admissible *k* satisfies $`k\ge\frac4{\eta^2}\log\frac4\eta=1296\,\delta^{-2}\log\frac{72}\delta`$.

So Proposition 8 is true here for every *n* and δ.

### $`A=W\setminus\{0\}`$, *W* a subgroup with *N* elements

* *Kernel.* $`\rho_A(x,0)^2=\frac{2N}{N-1}`$ for $`x\notin W^\perp`$, and 0 on $`W^\perp`$. So $`U=W^\perp`$, $`|U|=\frac1N`$, $`\hat\kappa=1_W`$, $`A_1=A`$ and $`S_\delta=W\setminus\{0\}`$.
* *(a) and (d).* $`\log_3N\le q(A)\le\log_2N`$: maximality of *B* gives $`W\subset\{\sum n_bb\}`$, and distinct subset sums give the upper bound. So $`|U|\ge3^{-q(A)}`$. A quasi-independent $`B\subset\psi+W`$ has $`2^{|B|}\le(|B|+1)N`$, in agreement with (d).
* *Conclusion.* $`N-1\le C_\delta\,q(A)\log(2+N/q(A))`$ is false for large *N*, and (5.1) fails there. Let *f* be a random balanced ±1 function on $`G/W^\perp`$ (with one value 0 if *N* is odd). If $`N\ge100\,\delta^{-2}\log\frac2\delta`$, then with positive probability all its coefficients are at most δ (Hoeffding for sampling without replacement, and a union bound). For $`p=f`$ and $`\sigma=(1+f)dx=\sigma*\kappa`$ we get $`\int p\,d\sigma\ge(1-\frac1N)\|p\|_\infty>c_*\|p\|_\infty`$. For smaller *N* the conclusion is trivial by the lower bound for *k*.

So Proposition 8 is true here, too.

### A third test, for Lemma 7 (a)

$`A=\{-1,0,1\}^m\setminus\{0\}\subsetℤ^m`$ has rank *m*, but $`\log\frac1{|U|}=\frac m2\log m+O(m)`$. So Lemma 7 (a) says that $`q(A)\ge c\,m\log m`$, which is not obvious. It is true. Put $`D_0=(1)`$ and
```math
D_{r+1}=\begin{pmatrix}D_r&D_r&I\\D_r&-D_r&0\end{pmatrix}.
```
If $`D_{r+1}(u,v,w)^T=0`$ with entries in $`\{-1,0,1\}`$, then $`2D_ru=-w`$, so $`w=0`$ and $`D_ru=D_rv=0`$, and $`u=v=0`$ by induction. For $`m=2^r`$ the columns are $`\frac m2(\log_2m+2)`$ quasi-independent elements of *A*.

## 7. Second derivations

### 7.1 Lemma 7 (d) by relative entropy

If $`\kappa=w\,dx`$ is a probability measure and $`D=\int w\log w\,dx`$, then $`\int f\,d\kappa\le D+\log\int e^fdx`$ for bounded *f*. For $`f=\lambda|F|`$ this gives $`\lambda\delta|B|\le D+\log2+2\lambda^2|B|`$, and $`\lambda=\delta/4`$ gives $`|B|\le8\delta^{-2}(D+\log2)`$. For $`w=1_U/|U|`$ we have $`D=\log(1/|U|)`$: the same constant, and again the translate does not matter. (Rudin's inequality $`\|F\|_p\le C\sqrt p\,|B|^{1/2}`$ and Hölder's inequality with $`p=\max(1,\log(1/|U|))`$ give the same with another constant.)

### 7.2 Step 1 by separation, without a minimax theorem

Let $`f=\mathrm{Re}\,Tp`$ with $`\|p\|_\infty\le1`$, and let
```math
𝒟=\{\mathrm{Re}\,g_a+u:\ a\inℂ^S,\ u\in C_{ℝ}(G),\ \delta\|a\|_1+\max_Gu\le2c_*\}.
```
This convex set has interior points in $`C_{ℝ}(G)`$. Suppose $`f\notin𝒟`$. Then there is a real measure $`\sigma\ne0`$ with $`\int f\,d\sigma\ge\sup_{h\in𝒟}\int h\,d\sigma`$.

* $`h=-tv`$ with $`v\ge0`$, $`t\to\infty`$, shows $`\sigma\ge0`$; normalise σ to mass 1.
* $`a=0`$, $`u=2c_*`$ gives $`\int f\,d\sigma\ge2c_*`$.
* $`h=\mathrm{Re}\,g_{ta}+2c_*-\delta t\|a\|_1`$, $`t\to\infty`$, gives $`\mathrm{Re}\sum a_\chi\hat\sigma(\chi)\le\delta\|a\|_1`$ for all *a*; so $`|\hat\sigma|\le\delta`$ on *S*.

By (5.1) $`\int f\,d\sigma=\mathrm{Re}\int p\,d(\sigma*\kappa)\le c_*`$, a contradiction. So $`f\in𝒟`$, i.e. $`f=\mathrm{Re}\,g_a+u`$. Integration over *G* gives $`\int u\,dx=0`$, so $`\max u\ge0`$ and $`\|a\|_1\le2c_*/\delta`$.

### 7.3 The volume inequality (Step 3) in my own words

*Setting.* Let *V* be the finite-dimensional real space of all $`𝐠=(g_0,\dots,g_3)`$ with $`g_j=\sum_{\chi\in S}b_{j\chi}\overline\chi`$. Let $`\rho>0`$,
```math
K(𝐠)=\{h\in C_{A_1}:\mathrm{Re}(\mathrm i^jh)\le\rho+\mathrm{Re}\,g_j,\ 0\le j\le3\},\qquad v(𝐠)=\mathrm{vol}_{2n}K(𝐠).
```
*G* acts on *V* and on $`C_{A_1}`$ by translations, $`K(\tau_y𝐠)=\tau_yK(𝐠)`$, and $`\tau_y`$ preserves volumes. So $`v(\tau_y𝐠)=v(𝐠)`$.

*Claim: $`v(𝐠)\le v(0)`$.* Let $`t=v(𝐠)>0`$ and $`M_t=\{𝐠'\in V:v(𝐠')\ge t\}`$.

* $`M_t`$ is convex. For $`𝐠',𝐠''\in M_t`$ both bodies are nonempty and $`(1-s)K(𝐠')+sK(𝐠'')\subset K((1-s)𝐠'+s𝐠'')`$. By Brunn–Minkowski $`v((1-s)𝐠'+s𝐠'')^{1/2n}\ge(1-s)v(𝐠')^{1/2n}+s\,v(𝐠'')^{1/2n}\ge t^{1/2n}`$.
* $`M_t`$ is invariant under translations, so it contains the convex hull of the orbit $`\{\tau_y𝐠:y\in G\}`$. The orbit is compact, and in finite dimension its convex hull is compact, too. So the hull contains the mean $`\int_G\tau_y𝐠\,dy`$.
* This mean is 0, because the coefficient of $`\overline\chi`$ is multiplied by $`\int_G\chi(y)dy=0`$. Here $`0\notin S`$ is used.

Hence $`0\in M_t`$, i.e. $`v(0)\ge v(𝐠)`$. No random points, no *M* and no ε are needed.

*Counting.* Let $`\alpha=(\prod_{\gamma\in A_1}|\hat\kappa(-\gamma)|)^{1/n}\ge\frac12`$. $`Tℬ`$ is covered by $`|𝒢|^4`$ sets $`K(𝐠)`$, and $`K(0)\subset\sqrt2\rho\,ℬ`$. So $`\alpha^{2n}\mathrm{vol}\,ℬ\le|𝒢|^4(\sqrt2\rho)^{2n}\mathrm{vol}\,ℬ`$, that is
```math
n\log\frac\alpha{\sqrt2\rho}\le2\log|𝒢| .
```
For $`\rho=3c_*`$ the logarithm on the left is at least $`2-\log2`$, so $`n\le\frac2{2-\log2}\log|𝒢|\approx1.53\log|𝒢|`$, as in the text. The value of $`c_*`$ is not critical: every $`\rho<\alpha/\sqrt2`$ gives $`n\le C(\rho/\alpha)\log|𝒢|`$.

*A cross-check with another functional.* Let $`W(K)=𝔼\max_{h\in K}\mathrm{Re}\sum_\gamma\hat h(\gamma)\omega_\gamma`$ with independent complex Gaussian $`\omega_\gamma`$ (real and imaginary parts independent, of variance 1). *W* is additive for Minkowski sums, monotone and invariant under $`\tau_y`$. So the averaging argument gives $`W(K(𝐠))\le W(K_0)\le e^{-2}W(ℬ)`$ for nonempty $`K(𝐠)`$, without Brunn–Minkowski. $`Tℬ`$ has radius at most 1 in $`\ell^2`$, and $`W(Tℬ)\ge\frac12W(ℬ)`$ by the contraction principle. So Gaussian concentration gives $`(\frac12-e^{-2})W(ℬ)\le(8\log|𝒢|)^{1/2}`$. This is weaker than the volume inequality, but it confirms by a different functional that the cells are small.

### 7.4 Step 2 by smoothing: no symmetrisation, no random family, no net

Let $`g=\sum b_{\chi j}\mathrm i^j\overline\chi`$ and $`g'=\frac1k\sum Z_l`$ be as in the text, and $`w_\chi=\beta^{-1}\sum_jb_{\chi j}`$; so $`\sum w_\chi\le1`$. If $`w=0`$, take $`g'=0`$. Let $`N=\{y\in G:\sum_\chi w_\chi|\chi(y)-1|^2<\eta^2\}`$.

* *Measure of N.* Approximate $`w/\sum w`$ by rational weights $`m_\chi/m`$ with total error at most $`\eta^2/8`$, and let $`𝒯`$ be the family in which χ occurs $`m_\chi`$ times. Then $`\{\rho_{𝒯}(\cdot,0)<\eta/\sqrt2\}\subset N`$, and Corollary 6 gives $`|N|\ge\exp(-H(\eta/\sqrt2)q(S))`$.
* *Smoothing.* Let $`\kappa'=1_N\,dx/|N|`$ and $`h^\flat(x)=\int h(x+y)\,d\kappa'(y)`$. By Cauchy–Schwarz $`\|g-g^\flat\|_\infty\le\beta\int\sum w_\chi|\chi-1|\,d\kappa'\le\beta\eta`$. In the same way $`𝔼\|g'-g'^\flat\|_\infty\le𝔼\|Z_1-Z_1^\flat\|_\infty\le\beta\eta`$.
* *The smoothed difference.* Let $`r=g'-g`$ and $`\lambda>0`$. By Jensen's inequality $`\lambda|r^\flat(x)|\le\log\bigl(|N|^{-1}\int_Ge^{\lambda|r(z)|}dz\bigr)`$ for all *x*, and the right side does not depend on *x*. By Hoeffding's lemma and the four directions $`\mathrm i^j`$, $`𝔼\,e^{\lambda|r(z)|}\le2e^{2\lambda^2\beta^2/k}`$ for each *z*. So $`\lambda\,𝔼\|r^\flat\|_\infty\le H(\eta/\sqrt2)q(S)+\log2+2\lambda^2\beta^2/k`$. With $`\lambda=\frac{k\eta}{2\beta}`$ this gives $`𝔼\|r^\flat\|_\infty\le2\beta\eta`$ if $`k\ge2\eta^{-2}(H(\eta/\sqrt2)q(S)+\log2)`$.

Altogether $`𝔼\|g'-g\|_\infty\le4\beta\eta=\frac{4\sqrt2}9c_*<c_*`$ for $`\eta=\delta/18`$. This is the claim of Step 2 for $`k\ge C'_\delta(1+q(S))`$, with another constant. One sees why no $`\log|S|`$ appears: the supremum over *x* costs only $`\log\frac1{|N|}\le H(\eta/\sqrt2)\,q(S)`$.

## 8. If the claim were wrong, where would the error be?

* **Not in the numerical constants.** Lemma 1 holds for every $`c>0`$, so $`c_*`$ may be as small as one likes. A wrong factor in place of $`4^{-n}`$ or $`e^{-4n}`$, or a wrong number of directions, could not destroy the theorem.
* **Not in the sharp form of Proposition 5.** (This is a sketch; nothing in the note depends on it.) Suppose that the exponent there had an additional factor $`\log(2+|T|/q(T))`$; this weaker form follows from (3.1) and (3.2) alone, without the second step of 3.5. Proposition 8 would remain true with another $`C_\delta`$, because $`𝒯`$ has at most *k* members. In Lemma 7 (a) one would get $`\log\frac1{|U|}\le Cm\log(2+\frac{|A|}m)`$, and Theorem 2 would lose logarithmic factors. In Section 7, with $`z=f(m)/m`$ and $`m'\asymp m\log(2+z)`$ in place of $`Mm`$, (7.2) would become $`z\le C\log(2+z)\log(2+f(m')/m')`$, and at a scale with $`f(m')\le(m'/m)^3f(m)`$ this still bounds *z*. But the trivial bound, with $`\log(2q(T))`$ in place of $`\log(2+|T|/q(T))`$, would not be enough: it gives only $`|A|\le C\,q(A)(\log2q(A))^C`$.
* **What must be right** is: (5.6); the count $`\log|𝒢|\lesssim_\delta(1+q(S))\log(2+\frac{|S|}{1+q(S)})`$; $`q(S)\lesssim_\delta q(A)`$; and Lemma 1 for (T), which says that only $`(-\Lambda\cup\{0\})+\Psi`$ has to be controlled. The first three are my part; see Sections 2, 3 and 7. Lemma 1 is not my part; in one reading I found no error in it.
* **The hypotheses $`0\notin A_1`$ and $`0\notin S`$** are used in two places ($`\lambda\ge0`$ in Step 1, mean 0 in (5.6)). They hold in the applications: $`A\subset\Lambda\setminus(\Phi\cup\{0\})`$, and $`0\notin S_\delta`$ by definition.

## 9. Optional remarks (none is needed for correctness)

1. **Proposed text for the problem sheet, "Method".** (Not my part, but the sentence describes Section 4.) "*this gives a probability measure κ with $`\hat\kappa\ge\frac12`$ on most of A and with a small set S of other large coefficients*" is imprecise. For $`\delta<\frac12`$ the set $`S_\delta`$ contains $`\pm A_1`$, so these are not only "other" coefficients; and $`|S_\delta|`$ is only bounded by an exponential of $`q(A)`$. What is small is $`q(S)`$. Seriousness: wording only. Suggested text: "*this gives a probability measure κ with $`\hat\kappa\ge\frac12`$ on most of A, whose set S of large coefficients satisfies $`q(S)\le C\,q(A)`$ and $`\log|S|\le C\,q(A)`$.*"
2. **Uniformity in Γ.** Remark 4 in Section 7 states a constant $`C(\delta)`$ for all groups Γ. It uses that *C* in Lemma 7 (a) and $`C_\delta`$ in Proposition 8 do not depend on Γ or *G*. This is true by the proofs, but Proposition 8 does not say it. Suggested text: "*For every δ∈(0,1) there is a constant $`C_\delta`$, which depends on δ only (not on Γ), with the following property.*" One could also give the values: $`C=\max(1,H(\frac14))`$, and $`C_\delta=\frac4{\eta^2}\max\{H(\eta),\log\frac4\eta\}`$ with $`\eta=\delta/18`$.
3. **The parenthesis after (5.6)** is correct. With the convex invariant set and the compact orbit of 7.3 it becomes a complete proof, and the paragraph with *M*, ε and the random points could be omitted. A matter of taste.
4. **Letters.** *S* and *T* denote properties, but also a set of characters, an operator and a family; *k* is a kernel in Sections 1 and 2 and an integer in Sections 3 and 5; *M* has different meanings in Sections 5 and 7. I found no place where this is ambiguous. One warning sentence in Section 1 would be enough.

## 10. Attempts to break the statements numerically

These are sanity checks. They are not proofs, and no verdict rests on them. No violation was found.

* **(5.6) in exact rational arithmetic** (`test_volume_exact.py`, Lasserre's recursion): $`ℤ_4`$, $`ℤ_4^2`$, $`ℤ_2^2`$, $`ℤ_2^3`$, $`ℤ_2\timesℤ_4`$; real dimension 2, 4, 6; 892 random $`(g_0,\dots,g_3)`$, 755 bodies of positive volume.
* **(5.6) in floating point** (`test_volume.py`): also $`ℤ_5`$, $`ℤ_7`$, $`ℤ_8`$, $`ℤ_{12}`$; 2200 random cases, 1673 bodies of positive volume, and 34 hill climbs. Largest ratio $`\mathrm{vol}\,K/\mathrm{vol}\,K_0`$: 0.999999.
* **Lemma 7** (`test_lemma7.py`, `test_chang.py`): $`ℤ_{97}`$, $`ℤ_{128}`$, $`ℤ_2^7`$ and one set in $`ℤ_3^5`$ with all translates ψ; $`ℤ_{4096}`$, $`ℤ_{10007}`$, $`ℤ_{30030}`$ with random translates and greedy lower bounds for *q*. The first program reached its time limit of 20 minutes and did not finish the other sets and groups on its list. This is a weak test of (d), whose right side is far from sharp in such groups. In 2100 random cases, also with 2-torsion, the exponential moments are at most 0.567 (complex form) and 1.000000 (real form) of the bounds.
* **Step 1** (`test_constants_duality.py`): the primal and the dual linear program agree in 10 random cases with complex characters and complex $`\hat\kappa`$; so the signs are right.
* **Step 2** (`test_smoothing.py`): (5.3) and the bound of 7.4 hold in 30 cases.
* **Contrapositive** (`test_contrapositive.py`): random $`E\subset𝔽_2^r`$, $`r=6,8,9`$, κ = unit mass at 0. Linear programs give *p* and ν with $`|\hat\nu|\le\delta`$ and $`\int p\,d\nu\approx c\,\delta\|p\|_\infty`$, where *c* grows from 1 to about 5 while $`|E|/r`$ grows from 1 to 25, roughly like $`(|E|/r)^{1/2}`$. This is consistent with Proposition 8, by which (5.1) must fail when $`|E|/r`$ is large in terms of δ.
* **Examples** (`examples.py`, `check_details.py`): the numbers in Section 6 for $`n=2^6,2^{10},2^{14}`$, for four subgroups with 729 to 1024 elements, and for the matrices $`D_r`$.

## 11. The other sections (one reading, no verdict)

I found no error in Sections 1–3 and 6–9 and in the formulas of the supplement. In particular my part is used as it is stated:

* Section 6: $`A_1`$ and $`S_\delta`$ satisfy the hypotheses of Proposition 8, and $`\frac{16}{15}\cdot2\le4`$. One factor *m* comes from *k*, the other one from $`\log|S_\delta|`$.
* Section 7, Step 1: $`k\le C'm`$ is used in front of the logarithm and $`k\ge m`$ inside it; *k* is chosen with both properties. $`\Lambda'_\psi`$ is finite, also if $`\psi\in\Lambda'`$.
* Section 7, Step 2: the choice of a scale in (7.3) is correct; it needs only $`f(m)=O(m^2)`$.
* Section 7, Remark 4: Steps 1 and 2 with $`\Phi=\emptyset`$, $`\Psi=\{0\}`$ are correct.

I did not check the literature (Sections 10 and 11), nor the attribution of (d) for $`\psi=0`$ to Chang; the text proves (d) completely.

## 12. Programs

The programs are in the folder `checks/tilde-problem-all-groups-b/`.
