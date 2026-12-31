*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of Part 8 of the note (now `NOTE-PART-8.md` and `NOTE-PART-8-2.md`), Section 44, its use in Section 45, and the quotations. Findings F1 to F4 are carried out in the published version of the note: F1 with the text which Section 3 discusses, F3 together with finding F4 of the first report, the second half of F4 with the text of finding F3 of the first report. sha256 of the original report: 6a5a984b5b18b8a2e2ceca2be89be5c9f5eb2613d6e7f95f6e5e0c9e5bab714f.*

# Audit of Part 8 (KdV), auditor 2: Section 44, its use in Section 45, and the quotations

*31 December 2026. The audited text was written by an AI system, and nobody outside the author's team has checked it. This audit was written by an AI agent, too. It does not replace a human referee.*

**Object.** The audited version of Part 8 of the note (66271 bytes, sha256 `8534aa60e6534f54b9ba68ccd9c161b4354e5fd1e304da8dc8f8edf2042efba1`) and the proposed text for the problem sheet (2004 bytes, sha256 `a0b0239e88daf276e750f397f9167c4e64e01fee998d006eba1ea43b765e19cc`). My part is Section 44 line by line, its use in 45.2, 45.3 and 45.5, and the quotations from the literature.

**Method.** I read the whole text once, with Part 6 as background, and Section 44 three times, and I redid its computations by hand. I gave second derivations of Lemma 44.1 and of the whole of Proposition 44.3, wrote eight numerical tests of my own (no script of the author was opened), and opened the quoted sources. My findings were fixed in my notes before I opened the author's list of corrections. I have not looked for reports of other readers.

## 1. Verdicts

I found no gap and no wrong statement, formula or constant. One step in the proof of Lemma 44.1 is too short in version 2 (F1). Correction AA-28 closes it.

| Statement | Verdict |
|---|---|
| 44.1, estimates (44.1) | VALID |
| 44.2: (W1)–(W4), (44.2), (44.3) | VALID |
| Lemma 44.1, with (44.4)–(44.6) | VALID WITH MINOR FIXES (F1) |
| Lemma 44.2, with (44.8)–(44.12) | VALID |
| Proposition 44.3, Steps 1 to 6 | VALID |
| Lemma 44.4, with (44.27), (44.28) | VALID |
| Use of Section 44 in 45.2, 45.3, 45.5 | VALID |
| Quotations from [KMMT], [HK], [K] | VALID WITH MINOR FIXES (F2, one incomplete reference) |
| Credits in 46.3 | VALID WITH MINOR FIXES (F3) |
| Theorem 16 and Corollary 16.1, as far as they rest on my part | VALID WITH MINOR FIXES (F1 only) |
| **My part as a whole** | **VALID WITH MINOR FIXES** |

With AA-28 entered, the verdict for Lemma 44.1 is VALID. The line on Theorem 16 is not a verdict on Section 43 or on Proposition 34.1.

## 2. Findings

### F1. Joint analyticity of $`w^2`$ near the ray $`(-\infty,\lambda_0]`$ (minor)

*Place.* 44.3, "Variation of the actions": "In the same way $`w^2`$ is analytic in $`(\lambda,I)`$ near $`\lambda_0`$", and the next sentence with the large circle.

*What is wrong.* "The same way" is Cauchy's formula over a small circuit around the gap. Every circuit around $`\lambda_0`$ crosses the ray $`(-\infty,\lambda_0)`$, and so does the large circle. At this point joint analyticity is not yet known there: [KMMT], Lemma 4.2(i), gives it only outside of the neighbourhoods $`U_n`$, $`n\ge0`$, and $`U_0`$ contains the ray; Lemma 4.3 gives analyticity of $`w^2`$ in $`\lambda`$ only. It is also needed on the ray itself: the statement that $`\dot w`$ is "odd and analytic in $`\Omega\setminus\{0\}`$" as a function of $`z`$ includes the imaginary axis of $`z`$.

*How serious.* Minor. The claim is true, the repair is short, and nothing else changes.

*Repair (complete).* Let $`A(D)=(\arccos\frac D2)^2`$. This function is analytic in $`ℂ\setminus(-\infty,-2]`$, because $`\arccos`$ only changes its sign across $`(1,\infty)`$ and is bounded near $`1`$. For real $`I`$ we have $`\Delta\ge2`$ on $`(-\infty,\lambda_0]`$. As $`2\cos w=\Delta`$ and $`w(\lambda_0)=0`$, we have $`w^2=A(\Delta(\lambda,I))`$ near $`\lambda_0`$, and by the identity theorem near the whole ray. $`\Delta`$ is analytic in $`(\lambda,I)`$, so $`w^2`$ is analytic in $`(\lambda,I)`$ near every point of the ray, $`\lambda_0`$ included. By compactness one neighbourhood of $`I`$ serves the whole large circle.

### F2. A reference (cosmetic)

*Place.* 44.2, proof of (W1): "By [KMMT], Lemma 4.2, … it is continuous up to the sides of these sets". The continuity is stated in the paragraph before Lemma 4.2 ("$`F(\lambda)`$ continuously extends to $`G_n^\pm`$ for any $`n\ge0`$"), not in the lemma. *Correction:* "By [KMMT], Lemma 4.2 and the paragraph before it".

### F3. Credits (minor)

*Place.* 46.3: "We have not opened a source for them … The same holds for (44.28)." Open sources exist, and I have read them at the places named here.

*Suggested text.* "Formulas for the KdV frequencies of finite gap potentials in terms of periods of an Abelian differential on the spectral curve are due to A. Its and V. Matveev; see T. Kappeler, B. Schaad, P. Topalov, *Qualitative features of periodic solutions of KdV*, arXiv:1110.0455v4 (14 June 2013), Remark 1.2. The last formula in the proof of Lemma 44.1, $`-48\sum k\int v^2\dot v\,d\lambda`$, is in other notation Lemma 3.2 of T. Kappeler, J.-C. Molnar, *On the extension of the frequency maps of the KdV and the KdV2 equations*, arXiv:1605.06690v1 (21 May 2016). Formula (44.28) is Lemma 4.11 there, and the terms of (44.26) are those of Theorem D.1(ii) there. (W3), (44.3) and (W4) are also in E. Korotyaev, S. Kuksin, *KdV Hamiltonian as function of actions*, arXiv:1110.4475v1 (20 October 2011), (2.25), (2.14) and Lemma 4.1. We prove (44.5) and (44.28) for completeness and do not claim that they are new."

### F4. Notation (cosmetic)

$`N`$ is $`|E|`$ in the proof of Lemma 44.1, the smallest mode in Step 6, and the number of steps in 45.4 and 45.5, where $`N(S)`$ is also used. In 45.3 (44.1) is applied to $`I=\kappa\tilde J(P)`$, which needs $`\kappa|\tilde J(P)|\le r_0`$. This holds for small $`\kappa_p`$, because $`|\tilde J(P)|\le C`$, but it is not said. *Correction:* write $`N_E=|E|`$ in the proof of Lemma 44.1, and in 45.3 insert after "$`|\tilde J(P)|\le C`$ in $`\ell^2`$": ", so $`\kappa|\tilde J(P)|\le r_0`$ if $`\kappa_p`$ is small enough".

## 3. The correction AA-28 of the author (the new text for the step in F1)

(In the author's list of corrections, version of 31 December 2026, 06:24 UTC.)

The corrected text is right: near a point of $`(-\infty,\lambda_0)`$ we have $`\Delta>2`$, so the boundary values of $`w`$ from the two sides are branches of $`\arccos(\Delta/2)`$ (the same ones for all $`I`$ near the given one, since $`w`$ is analytic in $`(\lambda,I)`$ off the ray); they are analytic in $`(\lambda,I)`$ and opposite, and $`w^2`$ is their common square. It is also complete: it covers every point of the ray, hence the imaginary axis of $`z`$ and the point where the large circle crosses the ray, and then Cauchy's formula over a small circuit gives the point $`\lambda_0`$. With it F1 is settled. It would help the reader, but is not necessary, to add after "over a large circle": "(it meets the ray at one point, where $`w^2`$ is analytic in $`(\lambda,I)`$ by the above)".

Two other items touch the quotations, so I looked at them, too. *AA-29* (the data of the reference [KMMT]) is right; the data agree with Crossref. *AA-31* (the last paragraph of 46.3): I opened G. Huang, arXiv:2610.34601v3 (17 December 2026). Theorem 2.2 and Corollary 7.5 say what is quoted, and there is no contradiction with Theorem 16. The set of open gaps of the reference tori is fixed there and the times are $`T_0/\varepsilon`$. Let $`r_0`$ be the norm of the other Birkhoff coordinates at $`t=0`$. The results there for longer times either need $`r_0\to0`$ as $`\varepsilon\to0`$ (Theorem 6.2, Corollary 6.5), or their time is of order $`\varepsilon^{-1}`$ for fixed $`r_0`$ (Theorem 6.4). In Theorem 16 $`r_0`$ does not tend to $`0`$ for any fixed finite set of gaps, because $`u_0^*`$ has infinitely many open gaps.

## 4. The delicate points

**(a) 44.1.** Equation, period, bracket, Hamiltonian and actions of [KMMT] are those of the text; (2.6) there, contracted to the gap, is the formula in [HK], 3.2. Theorem 1.1 of [KMMT] contains the analyticity near $`0`$ in the complex $`\ell^2`$ and $`d^2H^*(0)=-6\,\mathrm{Id}`$, so (44.1) follows from Cauchy's estimates with absolute constants.

**(b) Quasi-momentum.** The sign $`w=\pi n\pm iv`$, $`v\ge0`$, follows from $`\mathrm{Im}\,w>0`$ for $`\mathrm{Im}\,\lambda>0`$. For the counterclockwise circuit $`\oint(w-\pi n)\,d\lambda=-2i\int v\,d\lambda`$, which gives (W3); $`\frac1\pi\oint(𝖥+in\pi)^3d\lambda=-\frac2\pi\int v^3d\lambda`$ gives the factor $`-16n`$ in (W4). The hypotheses (real finite gap potential, mean value $`0`$) hold.

**(c) Lemma 44.1.** $`Q`$ exists and is unique, $`ℰ`$ is one-valued and odd, and $`\mathrm{Re}\,ℰ=e_n`$ on both sides of $`g_n`$. The function $`2zG\dot w`$ is analytic at $`z=0`$, because $`z\dot w`$ is, and $`O(z^{-3})`$ at infinity. It is odd, so the circuits around $`g_k`$ and $`g_{-k}`$ give equal integrals. The terms $`\Gamma\dot v`$ cancel, and $`\frac\pi2r_n+3\pi\sum k\int v^2\dot v\,d\lambda=0`$ with (W4) gives $`-48\cdot(-\frac{r_n}6)=8r_n`$. All signs and factors are right. For the second derivation and for one, two and three gaps see Sections 5 and 7.

**(d) Lemma 44.2.** Correct. In both uses $`\phi`$ is $`C^1`$, because $`v^2`$ is analytic near $`g_n`$.

**(e) Proposition 44.3.** The constants come from (44.16), from the number $`2B+1`$ of modes in a block, from the Lipschitz constant of $`\Psi^{-1}:h^p\to H^p`$ near $`0`$, and from Lemma 43.1(b). They depend only on $`p`$, not on $`m`$, $`\varepsilon`$ or the angles.
* *Step 1.* $`\pi|k-n|-\frac\eta{|k|}-\frac\eta{|n|}\ge2|k-n|`$ holds for $`\eta\le\frac1{10}`$.
* *Step 3.* $`g_*`$ is a maximum over finitely many intervals of smooth functions. So it is finite, and $`C\kappa g_*`$ may be absorbed.
* *Step 4.* The two terms of size $`I_n`$ cancel. In Section 6 the cancellation is exact.
* *Step 6.* The points $`\pi n`$ form an exact arithmetic progression with difference $`2^{\nu+1}\pi`$. The $`r+1`$ differences on the scale $`N`$ give $`N^{-(r+1)}`$, and the size of $`G_<`$ gives one more factor $`N^{-1}`$; together $`N^{-M}`$ with $`M=r+2`$. Modes with $`|k|\ge\frac N2`$ lie in blocks $`j'`$ with $`j'+1\ge\frac13(j+1)`$, so $`I_k\le C\kappa\rho_j`$. Both sums over $`k`$ are bounded uniformly in $`n`$. The estimate (44.1) alone would lose a factor $`j^{1/2}`$ for these modes, so the explicit kernels are needed.

**(f) Lemma 44.4.** I repeated the recursion for $`\chi_3,\chi_5,\chi_7`$, the argument that the even terms vanish, the signs with $`\sqrt\lambda=iK`$, the residue of $`w^6`$, and the constants $`\frac52`$, $`\frac{640}3\pi^2`$, $`64`$ and $`40\pi^2`$. All are right.

**(g) Use in Section 45.**
* *45.2, 45.3.* $`I=\kappa\tilde J(P)`$ satisfies (44.14) for every real $`P`$: $`3\kappa\rho_j\le I_n\le9\kappa\rho_j`$ on the supports and $`I_{b_m}=\kappa\rho\le\kappa\rho_m`$. The actions with $`n\in E`$ are positive and all others vanish, as (44.14) requires. The bounds hold on the whole space, as (A2) requires, and not only near the orbit. Second derivatives are taken from (44.1); Proposition 44.3 is needed only for first derivatives and for the diagonal term with $`\Upsilon_0''`$. So no complex neighbourhood is needed in 44.3.
* *45.5.* The factor $`-160\pi^2\kappa^2`$, the constancy of the other terms (moments $`2`$ and $`5\le r`$), $`\frac34`$, $`\frac6{11}`$, $`\frac{164}{27}`$ and $`\frac23Q`$ are right. In exact arithmetic the bracket is $`1.108\,Q`$, $`1.118\,Q`$, $`1.120\,Q`$ for $`p=2,3,4`$; the text needs $`\frac23Q`$.

**(h) Is the formula known?** Yes, in substance; see F3. The text says so and claims no novelty. This is fair, but the sources should be named.

## 5. Second derivation of Lemma 44.1

It uses neither (W4) nor the second formula in (44.6). Let $`\omega_n=\partial H_K/\partial I_n`$. By [KMMT], Lemma 4.4, and $`\int u^2dx=4\pi\sum kI_k`$,
```math
w=\lambda^{1/2}-\tfrac\pi2\sum_kkI_k\,\lambda^{-3/2}-\tfrac{H_K}{16}\lambda^{-5/2}+O(\lambda^{-7/2}),\qquad\dot w=-\tfrac{\pi n}2\lambda^{-3/2}-\tfrac{\omega_n}{16}\lambda^{-5/2}+O(\lambda^{-7/2}).
```
Since $`\lambda^{3/2}=z^3+\frac32\lambda_0z+O(z^{-1})`$, we have $`ℰ=\lambda^{3/2}+O(\lambda^{-1/2})`$. The function $`ℰ\dot w`$ is one-valued in $`\lambda`$ outside of the open gaps and bounded at $`\lambda_0`$. Its coefficient of $`\lambda^{-1}`$ is $`-\frac{\omega_n}{16}`$, so its integral over a large circle is $`-\frac{\pi i}8\omega_n`$.

On the two sides of the $`k`$-th gap $`ℰ=e_k\pm i\eta_k`$ and $`\dot w=\pm i\dot v`$. The circuit around it gives $`-2ie_k\int\dot v\,d\lambda=-\pi i\,e_n\delta_{kn}`$. Hence $`\omega_n=8e_n=(2\pi n)^3+8r_n`$, which is (44.5). $`\square`$

*One gap, exactly.* For $`E=\{n\}`$ we have $`ℰ=zR+\frac12(\lambda_0+\lambda_n^-+\lambda_n^+)\,w`$, because both sides have the same expansion at infinity and vanishing integrals over the gap. So
```math
8e_n=4\pi n\,(\lambda_0+\lambda_n^-+\lambda_n^+),
```
which is $`-2\pi n`$ times the classical speed $`-2(\lambda_0+\lambda_n^-+\lambda_n^+)`$ of the cnoidal wave.

## 6. Second derivation of Step 6 and of Proposition 44.3

**Claim.** *Under the hypotheses of Proposition 44.3, for small $`\kappa`$, $`|S\cdot\partial V_3(I)|\le C(p)\,\kappa^2\rho_j/(j+1)`$ for $`S=D_j`$ and $`S=Y_j`$.* This contains (44.15).

*1. The $`w`$-plane.* Let $`H_k=\max_{g_k}v`$ and $`\Gamma_k=\pi k+i[-H_k,H_k]`$, $`k\in\pm E`$. The function $`w`$ maps $`\Omega`$ one-to-one onto $`ℂ\setminus\bigcup\Gamma_k`$: $`w\sim z`$ at infinity, and the image of a circuit around $`g_k`$ runs along $`\Gamma_k`$ and does not wind around points outside of it, so every value outside of the $`\Gamma_k`$ is taken exactly once; a value on $`\Gamma_k`$ is not taken in $`\Omega`$, because $`w`$ is open and nearby values would then be taken twice. On $`g_k`$ $`v`$ has only one maximum, because $`w'=P(z^2)/R(z)`$ with one zero of $`P`$ in each gap. So $`L=\lambda-w^2=O(w^{-2})`$ and $`𝒢=G=O(w^{-1})`$ are functions of $`w`$. On both sides of $`\Gamma_k`$, at $`\pi k+iy`$,
```math
\mathrm{Im}\,L=-2\pi ky\quad(\lambda\text{ is real}),\qquad\,\mathrm{Re}\,𝒢=r_k+3\pi ky^2\quad\text{by (44.4)}.
```

*2. Splitting.* By Cauchy's formula $`L=\sum L_k`$ and $`𝒢=\sum𝒢_k`$ with $`L_k,𝒢_k`$ analytic outside of $`\Gamma_k`$. The jump of $`L`$ across $`\Gamma_k`$ is the difference of the two values of $`\lambda`$ with $`v=|y|`$. It is real and of one sign, and the integral of its modulus is $`2\int v\,d\lambda=\pi I_k`$ by (W3). So $`|L_k'(w)|\le I_k/(2d^2)`$ with $`d=\mathrm{dist}(w,\Gamma_k)`$.

*3. An exact formula.* Let $`\langle f\rangle_n=\frac1\pi\int f(y)(H_n^2-y^2)^{-1/2}dy`$ and $`\zeta_n=((w-\pi n)^2+H_n^2)^{1/2}`$, and let the index $`(n)`$ denote the sum over all $`k\ne n`$. The integrals of $`𝒢_n/\zeta_n`$ and of $`L_n\,(w-\pi n)/\zeta_n`$ over circuits around $`\Gamma_n`$ give
```math
r_n=-\tfrac{3\pi n}2H_n^2+\langle\,\mathrm{Re}\,𝒢_{(n)}(\pi n+iy)\rangle_n,\qquad I_n=2\pi nH_n^2+2\langle y\,\mathrm{Im}\,L_{(n)}(\pi n+iy)\rangle_n ,
```
```math
r_n+\tfrac34I_n=\langle\,\mathrm{Re}\,𝒢_{(n)}(\pi n+iy)\rangle_n+\tfrac32\langle y\,\mathrm{Im}\,L_{(n)}(\pi n+iy)\rangle_n .\qquad(*)
```
So the cancellation of Step 4 is exact. $`L_{(n)}`$ is real on the real axis, hence $`|\mathrm{Im}\,L_{(n)}(\pi n+iy)|\le C\kappa|y|`$. For small $`\kappa`$ this gives $`H_n^2\le I_n/(6n)`$, and the last term in $`(*)`$ is $`O(\kappa I_n/n)`$.

*4. The size of $`𝒢_k`$.* The real parts of $`𝒢_k`$ on the two sides of $`\Gamma_k`$ are equal to $`\phi_k(y)=r_k+3\pi ky^2-\mathrm{Re}\,𝒢_{(k)}(\pi k+iy)`$, which is even in $`y`$. The imaginary parts are $`\pm h_k`$ (reflection in $`\mathrm{Re}\,w=\pi k`$), and as in Lemma 44.2
```math
h_k(t)=(H_k^2-t^2)^{1/2}\Big\langle\frac{\phi_k(y)-\phi_k(t)}{y-t}\Big\rangle_k .
```
Let $`g=\max_k\max_{\Gamma_k}|𝒢_{(k)}''|`$, which is finite. Then $`|h_k(t)|\le(H_k^2-t^2)^{1/2}H_k(6\pi|k|+g)`$. Since $`h_k`$ is odd, we may subtract the kernel at $`y=0`$:
```math
𝒢_k(w)=-\frac1\pi\int\frac{y\,h_k(y)\,dy}{(\pi k+iy-w)(\pi k-w)},\qquad|𝒢_k|\le\frac{H_k^4(6\pi|k|+g)}{d^2},\qquad|𝒢_k''|\le\frac{3H_k^4(6\pi|k|+g)}{d^4}.
```
The sum over $`k\ne n`$ with $`d\ge\pi|k-n|`$ gives $`g\le C\kappa^2(1+g)`$. So $`g\le C\kappa^2`$ and $`|𝒢_k(w)|\le C\,\frac{I_k^2}{|k|}\,d^{-2}`$.

*5. Conclusion.* For $`j<4`$ $`(*)`$ gives $`|r_n+\frac34I_n|\le C\kappa^2`$, which is enough. Let $`j\ge4`$ and $`n\in\,\mathrm{supp}\,S`$, so $`N\le n\le\frac98N`$. Divide $`𝒢_{(n)}=𝒢_<+𝒢_\ge`$ into the parts with $`|k|<\frac N2`$ and $`|k|\ge\frac N2`$. On $`\Gamma_n`$ $`|𝒢_\ge|\le C(\kappa\rho_j)^2/N`$, since $`I_k\le C\kappa\rho_j`$ for $`|k|\ge\frac N2`$. In the disc $`|w-\pi N|<0.4\pi N`$ the function $`𝒢_<`$ is analytic and $`|𝒢_<|\le C\kappa^2N^{-2}`$; on $`\Gamma_n`$ $`|𝒢_<''|\le C\kappa^2N^{-4}`$. Hence
```math
r_n+\tfrac34I_n=𝒢_<(\pi n)+O(\kappa^2\rho_j/N),
```
with one function $`𝒢_<`$ for all $`n\in\,\mathrm{supp}\,S`$, taken at the points $`\pi n`$ themselves. By Lemma 43.1(b) the sum $`\sum_a\tau_a𝒢_<(\pi N+2^{\nu+1}\pi a)`$ is at most $`CN^{-(r+1)}\kappa^2N^{-2}=C\kappa^2N^{-M-1}\le C\kappa^2\rho_j/N`$. With (44.5) and $`N\ge j+1`$ this is the claim. $`\square`$

This proof uses (44.4), (44.5), (W1) to (W3), $`\sum I_k\le C\kappa`$, and $`I_k\le C\kappa\rho_j`$ for $`|k|\ge\frac N2`$. It does not use the min-max principle, the norm of $`u`$, the function $`\psi`$ or the midpoints $`c_n`$. So it confirms Steps 1 to 6 by another way. To lowest order $`(*)`$ gives
```math
\frac{\partial V_3}{\partial I_n}=\frac{9I_n^2}{16\pi^3n^3}-\frac{6I_n}{\pi^3}\sum_{k\in E,k\ne n}\frac{kI_k}{(k^2-n^2)^2}-\frac{3n}{\pi^3}\sum_{k\in E,k\ne n}\frac{I_k^2}{(k^2-n^2)^2}+\dots
```
The first term is the term $`\frac92I^2/k^3`$, $`k=2\pi n`$, of the one-gap expansion in Test E.

## 7. Numerical tests

Floating point computations; they are evidence, not proof. Scripts and outputs are in the folder `checks/part-8-b`.

| Test | What was tested | Result |
|---|---|---|
| A, `testA_hill.py` | Hill's equation with 40 digits, three potentials: (W3) through $`\int u^2`$, (W4), (44.28) | relative error $`\le2\cdot10^{-17}`$ for $`\int u^2`$; absolute error $`\le10^{-12}`$ in $`H`$ and $`\le5\cdot10^{-9}`$ in $`𝒥_2`$, which is up to $`6.8\cdot10^5`$ |
| B, `testB_curve.py` | Lemma 44.1 on curves with 1, 2, 3 gaps, 50 digits: differences of $`H^*`$ against $`8r_n`$ | agreement to $`6\cdot10^{-16}`$ or better, six curves |
| C, `testC_4415.py`, `testC2_long.py`, `testC3_identity.py` | (44.15) with the full solution of (44.8)–(44.12), $`\lvert E\rvert`$ up to 5057 | see below |
| D, `testD_comb_4415.py` | the same with an independent solver in the $`w`$-plane (`comb.py`), built on $`(*)`$ of Section 6 | relative difference to C at most $`7\cdot10^{-14}`$ for the vector $`\partial V_3`$ and $`2\cdot10^{-13}`$ for the values $`S\cdot\partial V_3`$ (relative to the largest one) |
| E, `testE2_onegap.py` | one gap against the Stokes expansion from the differential equation alone, $`\omega=k^3-6I+\frac92\frac{I^2}{k^3}-\frac{21}2\frac{I^3}{k^6}+O(I^4)`$ | $`(8e_n-\text{expansion})/(I^4k^{-9})`$ is between $`32.2`$ and $`32.4`$ in six cases; cnoidal speed formula to $`10^{-30}`$ |
| F, `testF_J2.py` | (44.26) and the numbers in 45.5 | the error divided by $`\kappa^3`$ is constant, so the error is better than $`O(\kappa^{5/2})`$ |
| G, `testG_adversarial.py` | (44.15) with actions chosen to make $`\lvert S\cdot\partial V_3\rvert`$ large, $`p=2`$, $`m=40`$, $`\kappa=0.03`$ | ratio $`\le0.89`$ |
| H, `testH_flow.py` | direct integration of $`u_t+u_{xxx}-6uu_x=0`$; mean phase velocities against $`8e_n`$ | agreement to $`10^{-9}`$ (one mode), $`7\cdot10^{-7}`$ or better (three modes) |

*Test of (44.15).* The table shows $`\max_j|S\cdot\partial V_3|/(\kappa^{3/2}\rho_j)`$ over all $`D_j,Y_j`$ and up to six kinds of actions in (44.14), among them $`I_n=9\kappa\rho_j`$ and actions correlated with $`\tau`$.

| $`p`$ | $`m`$ | $`\kappa`$ | maximum |
|---|---|---|---|
| 2 | 3 | 0.1 | 1.08 |
| 2 | 1, 4, 8, 16, 38 | 0.03 | 0.59 |
| 2 | 3 | 0.01 | 0.34 |
| 2 | 1, 3, 4, 16, 38 | 0.001 | 0.11 |
| 3 | 1, 2, 3 | 0.03 | 0.074 |

The maximum is always at $`D_0`$, and to two digits it is the same for all $`m`$ in a row. In the last blocks for $`m=38`$ the ratio is below $`3\cdot10^{-7}`$. The quantity $`(j+1)|S\cdot\partial V_3|/(\kappa^2\rho_j)`$ stays below $`3.5`$ for $`p=2`$ and below $`0.43`$ for $`p=3`$ (Test D), and below $`5.1`$ for the actions of Test G. This fits the claim in Section 6. So (44.15) is not sharp in $`\kappa`$, which does no harm.

## 8. Quotations

* **[KMMT]**, arXiv:1502.05857v1 (Comm. Math. Phys. 346 (2016), 191–236). Theorem 1.1, Theorem 2.3(iii), (2.4), (2.6), (4.3), Lemmas 4.2 to 4.4 and Proposition 4.5 exist with these numbers and say what is quoted, except for F2. Their hypotheses hold where they are used.
* **[HK]**, arXiv:1309.1597v2 (Nonlinearity 27 (2014), R61–R88). Theorem 3.2, the formula for $`I_n`$ in 3.2, equation (4.1), the phrase from Section 4.6 and Problem 4.18 are quoted correctly. The functional $`F`$ of Theorem 16 belongs to the class of (4.1).
* **[K]**, doi 10.3929/ethz-a-004447062. Problem 7.6 is quoted word for word, and equation (4.8) and Problem 7.5 are described correctly. The text says rightly that they concern local perturbations and are not decided.
* The proposed text for the problem sheet agrees with Theorem 16.

## 9. Not checked

I read Section 43 and 45.6 without finding a contradiction, but did not check them line by line. Proposition 34.1 and the proofs in [KMMT] and [HK] were taken as given. The works of Its–Matveev, Flaschka–McLaughlin and McKean–Trubowitz were not opened. No explicit constants were computed.
