*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the texts. No human has checked it. The object is the audited version of `NOTE-BOUNDED-EXPONENT.md` (the note) and of `NOTE-BOUNDED-EXPONENT-2.md` (the supplement): Section 2 of the note and Section 1 of the supplement. Its verdict on this part is VALID: no error and no gap. The findings 1 to 4 concern wording; they are carried out in the published versions (finding 2 in the form of formula (1.2) of the supplement). Section 4 contains a second proof of the differential inequality in Section 2 of the note. The report is on version 1 of the supplement; the published supplement follows version 2, and its head names the differences. sha256 of the original report: abd025a1ec4e6fe53154082e463e30cdba91f63d34f5e5ca68daa640987c4980.*

# Audit A of `NOTE-BOUNDED-EXPONENT.md` and its supplement: Section 2 of [M] and Section 1 of [S]

**Object.** [M] = `NOTE-BOUNDED-EXPONENT.md` (sha256 fbd64c76…648f2f) and [S] = `NOTE-BOUNDED-EXPONENT-2.md` (sha256 26d9d6d7…733e6442), both in the audited version. My part is the proof of Theorem 2 in Section 2 of [M] and the relative form (Fact 0 and Proposition 1) in Section 1 of [S].

## 1. Result

**Both sections are correct. I found no error and no gap.** Theorem 2 of [M] and Proposition 1 of [S] are proved as stated, with the stated constants.

I derived every line again. For the critical step, the differential inequality, I give a complete second proof in Section 4; it uses neither Lemma 2.1 nor Fatou's lemma nor Dini derivatives. I tested the inequalities with my own programs (Section 5).

| Statement | Verdict |
|---|---|
| [M] 2.1: the maximiser, facts (a), (b), (c) | VALID |
| [M] Lemma 2.1 | VALID |
| [M] 2.2: (2.3), (2.4), Lemma 2.2 | VALID |
| [M] 2.3: inequality (2.5) | VALID |
| [M] Lemma 2.3 | VALID |
| [M] 2.4: inequality (2.6) | VALID |
| [M] 2.5: expectations, differential inequality, conclusion | VALID |
| [M] Theorem 2 | VALID |
| [S] Fact 0 (families with repetitions) | VALID |
| [S] Proposition 1 | VALID |
| **The part as a whole** | **VALID** |

## 2. Findings

None of these affects a proof.

**Finding 1. [S], Section 1, Fact 0. Editorial.** Fact 0 is proved by the remark that Section 2 of [M] uses only that the $`a_i`$ are nontrivial characters, that their number is $`K_Zd_Z`$, and that $`d_Z`$ is the logarithm of the order of the group. Together with $`NZ=\{0\}`$, which is assumed there, this is true; I checked it in every line of Section 2. But the second reference in the audited version is to a text that is not available to a reader, and the reader should not have to repeat this check. I suggest stating the core of Section 2 of [M] in this generality:

> **Proposition 2.4.** Let $`N\ge2`$, $`\delta\in(0,1)`$, $`\kappa\in(0,1]`$. Let $`Z\ne\{0\}`$ be a finite abelian group with $`NZ=\{0\}`$, $`d=\log|Z|`$, let $`(a_i)_{i\in I}`$ be a finite nonempty family in $`Z\setminus\{0\}`$ (repetitions are allowed; the family need not generate $`Z`$), $`K=|I|/d`$, $`F(s)=\log\int_{\hat Z}\exp\bigl(\frac sK\sum_i\mathrm{Re}\,a_i\bigr)dy`$. Let $`V`$ be the functional (2.1) for $`G=\hat Z`$ and $`H_M=\mathrm{Re}\sum_iM_ia_i`$, and let the real and imaginary parts of the $`M_i`$ be independent Gaussian variables with mean 0 and variance $`\kappa^2/K`$. If $`F(3\kappa^2)\le\kappa^2e^{-L_\delta}d`$, then $`𝔼\,V(M)\ge\frac14\kappa^2d`$.

Theorem 2 follows with $`Z=\langle A\rangle`$ and the last paragraph of 2.5. Fact 0 is the proposition itself.

**Finding 2. [S], proof of Proposition 1. Very small.** The text takes the expectation of $`\mathrm{Re}\int p_M\,d\nu_{(M)}`$ without saying that $`M\mapsto\nu^*_M`$ is measurable. It is even continuous, because the maximiser is unique and $`P_\delta(\hat Z)`$ is compact. One can also avoid the question:

> For every $`M`$ we have $`|V|^{-1}\sum_\zeta𝒱(M^\zeta)\le\mathrm{Re}\int p_M\,d\nu_{(M)}\le N_\delta(A)\|p_M\|_\infty`$. We take expectations of the first and the last member, which are continuous in $`M`$.

**Finding 3. [M], Section 6, item 1 (a comment on 2.4, outside my part). Wording.** The sentence says that "by Lemma 2.3 $`n`$ is small compared with $`d`$". This is more than what is proved for each $`t`$. By Section 2.5 the bound for $`n\log N`$ in (2.6) has an expectation of at most $`(L_\delta-1)(4y(t)+\beta)d\le(L_\delta-1)\beta e^{L_\delta t}d`$. At $`t=1`$ this is only $`(L_\delta-1)\kappa^2d`$, which is larger than $`d`$ for small $`\delta`$. Averaged over $`t\in[0,1]`$ it is at most $`\kappa^2d`$. Suggested text:

> … and by the estimates of 2.5 the expectation of the bound for $`n\log N`$ in (2.6), averaged over $`t\in[0,1]`$, is at most $`\kappa^2d`$.

**Finding 4. Optional remark for the reader of Theorem 2.** The hypothesis forces $`K`$ to be very large:
```math
K\ \ge\ \tfrac{9\log2}4\,\kappa^2e^{L_\delta}.
```
Indeed $`e^{u\cos\theta}=\sum_nI_n(u)e^{in\theta}`$ has nonnegative coefficients, so $`F_A(s)\ge|A|\log I_0(s/K)\ge Kd\log\bigl(1+\frac{s^2}{4K^2}\bigr)`$ for every $`A`$. Put $`s=3\kappa^2`$ and $`v=\frac{9\kappa^4}{4K^2}`$. If $`v\le1`$, use $`\log(1+v)\ge v\log2`$. If $`v>1`$, the hypothesis would give $`K\log2<e^{-L_\delta}`$, which is impossible because $`K\ge1/\log N`$ and $`e^{-L_\delta}<e^{-1}N^{-4}`$. So the theorem is a statement about sets with a very large ratio $`K`$; a basis, or any family of sets with bounded $`K`$, is no test case against it.

**On the definition of $`B_0(\Lambda)`$.** If one describes $`B_0(\Lambda)`$ by transforms that tend to 0 "on Λ", one gets the class $`\tilde A(\Lambda)`$ of [TP], Section 1, and the condition becomes property (T) of the tilde problem, which is stronger than (S). [M] correctly requires $`\hat\mu\in c_0(\Gamma)`$, as [FF] does. With the other wording one would announce a weaker theorem than the one in [M].

## 3. The single points

**(a) Section 2.1 and Lemma 2.1.**
$`P_\delta(G)`$ is compact and convex ($`|\hat\nu(\chi)|\le\delta`$ is a convex condition also for complex coefficients), and $`\nu\mapsto\int H_M\,d\nu-D(\nu\|dx)`$ is continuous and strictly concave. So there is exactly one maximiser. Let $`f=H_\xi-𝔼_M(H_\xi)`$.

* *Active characters.* $`f`$ is orthogonal in $`L^2(\nu^M)`$ to all functions which are constant on the cells, in particular to $`\chi`$. Hence $`\int f\overline\chi\,d\nu^M=0`$ as a complex number. The active coefficients of $`(1+f)\nu^M`$ are the same as before, not only to first order, and $`|\cdot|=\delta`$ is preserved exactly.
* *All other characters.* Their coefficients move by at most $`\int|f|\,d\nu^M\le2|\xi|_1`$. So one can take $`r_M=\min\{\frac14,\ \frac12\min_\chi(\delta-|\widehat{\nu^M}(\chi)|)\}`$, the inner minimum over the finitely many $`\chi\ne0`$ which are not active.
* *Dependence of $`r_M`$ on $`M`$.* It has no positive lower bound, and this is harmless. In Lemma 2.2 it is used only for a fixed $`M`$ in the limit $`h\to0`$. No expectation over $`M`$ contains it, and neither $`r_M`$ nor $`\omega`$ has to be measurable.
* *The scalar inequality.* For $`0\le f\le\frac12`$ one has $`(1+f)\log(1+f)\le f+\frac12f^2`$. For $`-\frac12\le f<0`$ the remainder is $`|f|^3(\frac16+\frac{|f|}{12}+\frac{|f|^2}{20}+\dots)<|f|^3`$.
* $`\ell=0`$ follows from optimality for $`\tau\xi`$ with $`\tau\to0`$ from both sides.

**(b) Section 2.2.**
$`𝔼_\xi\int H_\xi\,d\nu^M=0`$, and the bracket in $`q_h`$ is nonnegative by (a) of 2.1. So $`q_h\ge0`$, and $`q_h`$ is continuous because $`V`$ is Lipschitz. Summing over the $`2|A|`$ real directions gives $`𝔼_\xi\|H_\xi-𝔼_M(H_\xi)\|^2=\kappa^2hd(1-\omega(M))`$. The part with $`|\xi|_1>r_M`$ contributes $`O(h^2)`$, the cubic term $`O(h^{3/2})`$.

Fatou's lemma is applied to the functions $`q_h\ge0`$. Pointwise $`\liminf q_h\ge\frac{\kappa^2d}2(1-\omega)\ge\frac{\kappa^2d}2(1-\Phi)`$. The last function may be negative, but it is integrable. So the direction is right, and only $`\omega\le\Phi`$ is needed. This gives $`\liminf\frac{u(t+h)-u(t)}h\ge\frac{\kappa^2d}2(1-𝔼\,\Phi)`$, that is $`D^+y\le\frac{\kappa^2}2𝔼\,\Phi`$.

Gronwall: $`z=4y+\beta`$ is continuous on $`[0,1]`$ and $`D^+z\le L_\delta z`$, so $`e^{-L_\delta t}z`$ has a nonpositive upper right derivative and is nonincreasing. Hence $`z(1)\le e^{L_\delta}\beta`$.

**(c) Section 2.3, derived in another way.**
Let $`p_E=\nu(E)`$, $`\nu_E=\nu(\cdot\,|E)`$ and $`h=\sum_Ep_E\log\frac1{p_E}`$. Then $`\nu=\sum_Ep_E\nu_E`$ and $`\nu_2=\sum_Ep_E\,\nu_E\otimes\nu_E`$, both with disjoint supports. The chain rule gives
```math
D(\nu\|\mu)=\sum_Ep_ED(\nu_E\|\mu)-h,\qquad D(\nu_2\|\mu\otimes\mu)=2\sum_Ep_ED(\nu_E\|\mu)-h=2D(\nu\|\mu)+h .
```
There are at most $`|U_M|`$ cells, so $`h\le\log|U_M|`$. Also $`\int|𝔼_M(a)|^2d\nu=\int a(x)\overline{a(x')}\,d\nu_2`$, which gives $`d\,\omega(M)=\int X(x-x')\,d\nu_2`$. With (0.1) this is (2.5).

**(d) Section 2.4.**
The constant: $`\theta\delta^2-\theta^2`$ is largest at $`\theta=\delta^2/2`$, with value $`\delta^4/4`$; and $`\cosh^n(2\theta)\le e^{2\theta^2n}`$ contributes $`\theta^2n`$ after the square root. The constant term of $`\prod_i(1+\tau\,\mathrm{Re}\,\chi_i)`$ is a sum of positive weights over the $`\varepsilon\in\{-1,0,1\}^n`$ with $`\sum\varepsilon_i\chi_i=0`$, so it is 1 for a quasi-independent set. This includes characters of order 2, where $`\varepsilon_i=1`$ and $`\varepsilon_i=-1`$ both give $`\chi_i\ne0`$.

If $`Q`$ is a maximal quasi-independent subset of $`\mathrm{Act}(M)`$ and $`\chi\in\mathrm{Act}(M)\setminus Q`$, then the relation in $`Q\cup\{\chi\}`$ has coefficient $`\pm1`$ at $`\chi`$. So $`\chi\in\langle Q\rangle`$, $`U_M=\langle Q\rangle`$ and $`|U_M|\le N^{|Q|}`$.

**(e) Section 2.5.**

* *Last term.* Half the variance of $`H_M(x)+H_M(x')`$ is $`\kappa^2td+\kappa^2tX(x-x')`$. The two terms $`\kappa^2td`$ cancel, and $`F(2\kappa^2+\kappa^2t)+2yd`$ remains.
* *Fourth moments.* The six differences of the four points are $`z,z,w,w,z+w,z-w`$ up to sign. Half the variance is $`2\kappa^2td+\kappa^2t(2X(z)+2X(w)+X(z+w)+X(z-w))`$. With $`f=e^{2\kappa^2tX}`$, Cauchy–Schwarz for the measure $`f(z)f(w)\,dz\,dw`$ and Young's inequality with exponents $`\frac32,\frac32,\frac32`$ (sum of the reciprocals 2, constant 1 for normalised Haar measure) give $`\|f\|_{3/2}^3=e^{2F(3\kappa^2t)}`$.
* *Sum.* $`2yd+4\delta^{-4}\log N\,(4yd+F)+F+2yd=L_\delta(4yd+F)`$ with $`F=F(3\kappa^2)`$. Hence $`D^+y\le\frac{L_\delta}4(4y+\beta)`$.
* $`\Phi`$ is continuous, nonnegative and integrable, as the text says.
* *The maximum is taken over the whole group, not over a net.* After the reduction to $`\Gamma=\langle A\rangle`$, $`G`$ has exactly $`e^d`$ points. A polynomial in $`C_A`$ has the same norm on the original compact group, because the restriction map to the dual of $`\langle A\rangle`$ is onto. Since $`d\ge\log2`$, $`\log(2e^d)\le2d`$, and $`𝔼\|p\|_\infty\le4\kappa d`$. So $`\frac14\kappa^2d\le4\kappa d\,N_\delta(A)`$.

**(f) The normalisation $`d=\log|\langle A\rangle|`$, and exact examples.**
$`d`$ enters at three places: $`X(0)=|A|/K=d`$, $`|G|=e^d`$, and $`\log(2e^d)\le2d`$. In (2.6) $`\log N`$ is the natural logarithm. All this is consistent. For every nonempty $`A`$ and $`\delta\le\frac12`$ one has trivially $`N_\delta(A)\ge\delta`$, so Theorem 2 says something new only if $`\kappa/16>\delta`$.

* *$`A`$ a basis of $`(ℤ/2)^n`$.* $`K=1/\log2`$, $`F_A(s)=n\log\cosh(s\log2)`$. The hypothesis forces $`\kappa^2\le(1+o(1))\,\frac{2}{9\log2}e^{-L_\delta}`$; for $`\delta=\frac12`$ this means $`\kappa/16\le5\cdot10^{-12}`$. The truth is $`\delta\le N_\delta(A)\le\frac\pi2\delta`$ for $`\delta\le\frac12`$. Consistent.
* *$`A`$ all nonzero characters, $`m=|\Gamma|`$.* $`F_A(s)=\log\bigl(\frac1me^{sd}+(1-\frac1m)e^{-sd/(m-1)}\bigr)`$. The hypothesis holds from about $`(1-3\kappa^2)d=L_\delta-\log(\kappa^2d)`$ on. For $`(ℤ/2)^n`$, $`\kappa=\frac12`$, $`\delta=0.01`$ this is $`n\ge1\,599\,999\,894`$. There $`N_\delta(A)=1`$: take $`S\subset G`$ with $`|S|=m/2`$ such that $`d\nu=2\cdot1_S\,dx`$ has nontrivial coefficients at most $`\delta`$ (a random $`S`$ will do), and $`p=2\cdot1_S-1`$. The theorem claims $`0.031`$. Consistent, and in the range where the claim is not trivial.
* *Quasi-independent plus others.* For $`A=\{e_{k+1},\dots,e_n\}\cup(H\setminus\{0\})`$, $`H=\langle e_1,\dots,e_k\rangle\subset(ℤ/2)^n`$,
```math
F_A(s)=(n-k)\log\cosh\tfrac sK+\log\bigl(2^{-k}e^{s(2^k-1)/K}+(1-2^{-k})e^{-s/K}\bigr).
```
With few others $`K`$ is bounded, and by Finding 4 the hypothesis allows only $`\kappa^2\le\mathrm{const}\cdot e^{-L_\delta}`$, as for a basis. With many others it can hold (for example $`n=100`$, $`k=15`$, $`\kappa^2=0.02`$, $`\delta=0.9`$). For the same $`\kappa,\delta`$ it fails again when $`H\setminus\{0\}`$ is too dense ($`n=1000`$, $`k=20`$), as it must, since $`F_A(s)\ge\frac sK|A\cap H|-\log|H|`$.

**(g) Proposition 1 of [S].**

* *Coefficients on* $`V\setminus\{0\}`$ are exactly 0: $`\chi`$ is a nontrivial character of $`\hat W/\hat Z`$, and the inner factor is 1.
* *Coefficients off* $`V`$ are averages of $`|V|`$ numbers of modulus at most $`\delta`$.
* *Twisted coefficients.* $`M_aa(\zeta)`$ with $`|a(\zeta)|=1`$ has the same law as $`M_a`$, independently for the different $`a`$.
* *Constants.* $`\|p\|_\infty\le\sqrt2\max_j\mathrm{Re}(i^jp)`$; there are $`4|W|`$ variables of variance $`\kappa^2d_Z`$; $`4|W|\le|W|^3`$; so $`𝔼\|p_M\|_\infty\le\kappa\sqrt{12\,d_Z\log|W|}`$ and $`\sqrt{12}<\frac72`$. This gives $`\frac\kappa{14}(d_Z/\log|W|)^{1/2}`$.
* *(0.1) of [S]* is correct. The images of the elements of $`A`$ in $`W/V`$ may coincide; this is why Fact 0 is needed for families.

**(h)** See Section 5.

**General points.** No constant is used before it is chosen. The only quantity that depends on $`M`$ is $`r_M`$, see (a). The assumption $`\kappa\le1`$ is not used in Section 2. It follows from the hypothesis anyway: the point $`x=0`$ gives $`F_A(s)\ge(s-1)d`$, so $`3\kappa^2\le1+\kappa^2e^{-L_\delta}`$.

## 4. Second derivation of the differential inequality

This is a complete proof of $`𝔼\,V(M(1))\ge\frac14\kappa^2d`$, under the hypothesis $`\beta=F(3\kappa^2)/d\le\kappa^2e^{-L_\delta}`$ of Theorem 2, by Ito's formula with a smoothed constraint. The notation is that of [M]; $`G`$ is finite.

Let $`\psi(s)=\max(s,0)^3`$. It is convex, nondecreasing and $`C^2`$, and $`\psi=\psi'=\psi''=0`$ on $`(-\infty,0]`$. For $`\varepsilon>0`$ and probability measures $`\nu`$ on $`G`$ let
```math
P_\varepsilon(\nu)=\frac1\varepsilon\sum_{\chi\ne0}\psi\bigl(|\hat\nu(\chi)|^2-\delta^2\bigr),\qquad V_\varepsilon(M)=\max_\nu\Bigl(\int H_M\,d\nu-D(\nu\|dx)-P_\varepsilon(\nu)\Bigr),
```
the maximum over **all** probability measures.

**Step 1 (regularity).** $`P_\varepsilon`$ is convex and $`C^2`$. So the maximiser $`\nu=\nu_{\varepsilon,M}`$ is unique. Its density is positive, because $`-D`$ has the derivative $`+\infty`$ in the direction of $`dx`$ at a measure whose density has a zero. The second derivative of the functional in a direction $`f\nu`$ with $`\int f\,d\nu=0`$ is $`-\int f^2d\nu-P_\varepsilon''(\nu)[f\nu,f\nu]`$, which is negative for $`f\ne0`$. By the implicit function theorem $`\nu_{\varepsilon,M}`$ is $`C^1`$ in $`M`$. Hence $`V_\varepsilon\in C^2`$, $`DV_\varepsilon(M)[\xi]=\int H_\xi\,d\nu`$, and by differentiating the equation for the maximiser
```math
D^2V_\varepsilon(M)[\xi,\xi]=\max_{\int f\,d\nu=0}\Bigl(2\int H_\xi f\,d\nu-\int f^2\,d\nu-P_\varepsilon''(\nu)[f\nu,f\nu]\Bigr).\qquad(4.1)
```
In particular $`0\le D^2V_\varepsilon(M)[\xi,\xi]\le|\xi|_1^2`$.

**Step 2 (lower bound).** Let $`\mathrm{Act}_\varepsilon=\{\chi\ne0:|\hat\nu(\chi)|>\delta\}`$, $`U=\langle\mathrm{Act}_\varepsilon\rangle`$, and let $`𝔼_U`$ be the conditional expectation with respect to $`\nu`$ on the cosets of $`U^\perp`$. Put $`f=H_\xi-𝔼_U(H_\xi)`$ in (4.1). For $`\chi\in\mathrm{Act}_\varepsilon`$ the coefficient of $`f\nu`$ at $`\chi`$ is 0. For the other $`\chi\ne0`$ both $`\psi'`$ and $`\psi''`$ vanish at $`|\hat\nu(\chi)|^2-\delta^2\le0`$. So $`P_\varepsilon''(\nu)[f\nu,f\nu]=0`$ and
```math
D^2V_\varepsilon(M)[\xi,\xi]\ge\|H_\xi-𝔼_U(H_\xi)\|^2_{L^2(\nu)} .
```
Summing over the $`2|A|`$ real coordinate directions we get $`\Delta V_\varepsilon(M)\ge|A|(1-\omega_\varepsilon(M))`$ with $`\omega_\varepsilon(M)=|A|^{-1}\sum_a\int|𝔼_U(a)|^2d\nu`$.

**Step 3 (Ito).** The first two derivatives of $`V_\varepsilon`$ are bounded. So $`u_\varepsilon(t)=𝔼\,V_\varepsilon(M(t))`$ is $`C^1`$ on $`[0,1]`$, and
```math
u_\varepsilon'(t)=\frac{\kappa^2}{2K}\,𝔼\,\Delta V_\varepsilon(M(t)).
```

**Step 4 (two replicas).** We have $`D(\nu\|\nu_M)=\log Z_M-V_\varepsilon(M)-P_\varepsilon(\nu)\le D_\varepsilon(M):=\log Z_M-V_\varepsilon(M)`$. The proofs of (2.5) and of Lemma 2.3 work for every probability measure $`\nu`$, and $`|\hat\nu(\chi)|>\delta`$ on $`\mathrm{Act}_\varepsilon`$. So $`\omega_\varepsilon\le\Phi_\varepsilon`$, where $`\Phi_\varepsilon`$ is the function $`\Phi`$ of [M] with $`D_\varepsilon(M)`$ in place of $`D_M`$; it is continuous. Let $`y_\varepsilon(t)=\frac{\kappa^2t}2-\frac{u_\varepsilon(t)}d`$. Then $`𝔼\,D_\varepsilon(M(t))\le y_\varepsilon(t)d`$ and $`𝔼\log Z_{M(t)}\ge u_\varepsilon(t)`$, as in (2.4). The computation of 2.5 does not change, and with Steps 2 and 3
```math
y_\varepsilon'(t)\le\frac{\kappa^2}2\,𝔼\,\Phi_\varepsilon(M(t))\le\frac{L_\delta}4\bigl(4y_\varepsilon(t)+\beta\bigr),\qquad y_\varepsilon(0)=0 .
```
This is an ordinary derivative. So $`4y_\varepsilon(1)\le\beta(e^{L_\delta}-1)\le\kappa^2`$ and $`𝔼\,V_\varepsilon(M(1))\ge\frac14\kappa^2d`$ for every $`\varepsilon>0`$.

**Step 5 ($`\varepsilon\to0`$).** $`P_\varepsilon=0`$ on $`P_\delta(G)`$, so $`V\le V_\varepsilon`$. $`V_\varepsilon`$ decreases as $`\varepsilon\downarrow0`$, and $`0\le V_\varepsilon(M)\le|M|_1`$ (take $`\nu=dx`$ for the lower bound). From $`V_\varepsilon(M)\ge0`$ we get $`P_\varepsilon(\nu_{\varepsilon,M})\le|M|_1`$, so $`\sum_{\chi\ne0}\psi(|\hat\nu_{\varepsilon,M}(\chi)|^2-\delta^2)\le\varepsilon|M|_1\to0`$. Hence every limit point $`\nu_0`$ of $`\nu_{\varepsilon,M}`$ lies in $`P_\delta(G)`$, and $`\lim V_\varepsilon(M)\le\int H_M\,d\nu_0-D(\nu_0\|dx)\le V(M)`$. So $`V_\varepsilon(M)\downarrow V(M)`$ for every $`M`$, and dominated convergence gives $`𝔼\,V(M(1))\ge\frac14\kappa^2d`$. $`\square`$

**A shorter variant.** $`V`$ itself has a Lipschitz gradient, because for all $`M,\xi`$
```math
0\le V(M+\xi)-V(M)-\int H_\xi\,d\nu^M\le\tfrac12|\xi|_1^2 .\qquad(4.2)
```
The lower bound is (a) of 2.1. For the upper bound let $`g>0`$ be the density of $`\nu^M`$ and $`\rho\in P_\delta(G)`$. Since $`\nu^M`$ is the maximiser, $`\int(H_M-\log g)\,d(\rho-\nu^M)\le0`$, that is $`\int H_M\,d\rho-D(\rho\|dx)\le V(M)-D(\rho\|\nu^M)`$. Add $`\int H_\xi\,d\rho`$ and apply (0.1) and Hoeffding's lemma: $`V(M+\xi)\le V(M)+\log\int e^{H_\xi}d\nu^M\le V(M)+\int H_\xi\,d\nu^M+\frac12|\xi|_1^2`$.

So $`u`$ is $`C^1`$ on $`(0,1]`$ with $`u'(t)=\frac{\kappa^2}{2K}𝔼\,\Delta V(M(t))`$, and Lemma 2.1 gives $`\Delta V(M)\ge|A|(1-\omega(M))`$ for almost every $`M`$. This is Lemma 2.2 for $`t>0`$ with an ordinary derivative and without Fatou's lemma. The author may use it as a simplification; the proof in [M] does not need it.

## 5. Numerical tests

These are my own programs. I wrote them before I looked at the author's, except the test of (4.2) and two small later changes (a trivial lower bound in the examples for 3(f), and counters). The maximiser is computed by a barrier method with a Newton iteration on the active set, and each value of $`V`$ comes with a dual certificate. The author's programs use another algorithm. Numerical evidence is not proof, and no proof depends on it.

| Tested | Cases | Result |
|---|---|---|
| Lemma 2.1 with the explicit $`r_M`$ of 3(a), 12 groups of order 5 to 27 | 864 | no violation; primal and dual values agree to $`6\cdot10^{-15}`$ |
| Formula for $`\omega`$ and identity for $`D(\nu_2\Vert\mu\otimes\mu)`$, 15 groups | 600 | error at most $`8\cdot10^{-15}`$ |
| (2.5), the same measures, five values of $`\kappa`$ | 3000 | smallest slack $`1.2\cdot10^{-4}`$; largest quotient left/right 0.985 |
| (2.6), measures with active characters | 526 | smallest slack 2.16 |
| Lemma 2.3, optimised over $`\nu`$ and $`\mu`$ | 9 sets | smallest quotient right/left found: 1.22 |
| Cauchy–Schwarz and Young step in 2.5, 11 groups | 1320 | no violation |
| Lemma 2.1 and (2.5) for 610 values of $`M`$, two fifths of them within 0.1 % of a change of the active set, 5 groups | 1830 and 1220 | no violation beyond rounding ($`2\cdot10^{-14}`$) |
| Expectations in (2.4) and in 2.5, $`y'\le\frac{\kappa^2}2𝔼\Phi`$, $`u'=\frac{\kappa^2}{2K}𝔼\Delta V`$ (Monte Carlo), 10 groups with 12 to 128 points | 23 parameter values | consistent, see below |
| Formula (4.1) against difference quotients, and the lower bound of Step 2 | 80 | agreement to $`2.1\cdot10^{-6}`$; quotient at least 1.019 |
| Inequality (4.2) | 960 | no violation beyond rounding ($`10^{-14}`$) |
| Averaged measure of Proposition 1, 16 pairs $`V\subset W`$ | 192 | coefficients on $`V\setminus\{0\}`$ at most $`1.1\cdot10^{-15}`$; off $`V`$ at most $`\delta+4\cdot10^{-16}`$ |
| (2.5) and (2.6) for families with repetitions | 300 | no violation |

*Monte Carlo.* In one of the 23 cases ($`(ℤ/4)^3`$, $`t=0.3`$, 80 samples) the two sides of the identity for $`u'`$ differed by 3.5 standard errors, and one inequality was exceeded by 2.8 standard errors. In three new runs of this case with 1200 samples each the deviations were 0.7, 0.0 and −0.1 standard errors, and all inequalities held. So this was a fluctuation. In the other 22 cases the identity held up to 2.6 standard errors, and no inequality was exceeded by more than 0.5 standard errors.

*Limits of the tests.* The hypothesis of Theorem 2 cannot hold with a useful conclusion in a group that a computer can enumerate, because then $`\kappa/16>\delta`$ and Finding 4 gives $`|A|\ge K\log2`$ with $`K\ge\frac{9\log2}4\kappa^2e^{L_\delta}`$. So the theorem itself was tested only by the closed formulas in 3(f), and otherwise through its ingredients.

## 6. What I did and did not check

* Checked line by line: Section 2 of [M]; Section 1 of [S]; the statements of Section 0 of [M] that are used there. The reduction to $`\Gamma=\langle A\rangle`$ is proved in Section 0 of [FF], and that proof is correct.
* Sections 3 to 5 of [M] and Sections 2 to 4 of [S]: I followed the proofs and saw no error. This was not a line-by-line audit, so I give no verdict on them. Sections 6 and 7 of [M]: read, with Finding 3 as the only remark.
* Facts 1, 2, 3: I compared the quotations in [M] with Lemma 3.1 of [FF], Theorem E and Corollary E1 of an earlier version of [LS], and Theorem R of [TP]. They agree. I did not check their proofs in this audit.
* I did not see any report of other agents who had helped the author.

The programs are in the folder `checks/bounded-exponent-a/`.
