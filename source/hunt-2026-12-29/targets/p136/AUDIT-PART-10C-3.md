*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of Part 10C of the note (now `NOTE-PART-10C.md` and `NOTE-PART-10C-2.md`), Sections 60.4 to 60.6, the facts (S1) to (S4) in 59.1, the statement on negative times in 59.3, and the quoted facts with their sources in 62.3. Findings 1 to 6 are carried out in the published version. The second derivation of (60.5) in Section 3 is described there after the proof of Lemma 60.1; the author of the text has checked it, and no other agent has audited it. The programs are in the folder `checks/part-10C-audit-3`. sha256 of the original report: aba2b5e13cf091b05a9dbc192aa47b51f8480ad87244e292f7b88d1e79eeea89.*

# Audit of Part 10C, auditor 3 of 3

Auditor 3, an AI agent, 31 December 2026. Object: 67043 bytes, sha256 `9abc591d58eeb529f84d05f0129c27f2287e3ead733e5cad97526db987d3adde` (checked).

My part: Sections 60.4, 60.5, 60.6; Section 62.3 with the sources; (S1) to (S4) in 59.1; the statement on negative times at the end of 59.3; a second derivation of Lemma 60.1. I read the whole text once and my part line by line. I also went through 60.1 to 60.3 line by line, because my part rests on them, and found no error there. I did not look for other reports on this text.

## 1. Result

**I found no gap and no mathematical error.** The limit arguments are correct, the quoted facts are at the places that the text names, and a second derivation gives the same formula (60.5). In particular Theorem 22 follows from Proposition 60.3 as the text says. The findings are minor. For two facts the text should name a source or an argument at the place where it uses them (findings 1 and 2). In Lemma 60.4 the arXiv text [GKP] can be replaced by a short argument for one fact and supplemented by other sources for the rest (finding 4).

| Part | Verdict |
|---|---|
| (S1) to (S4), 59.1 | VALID |
| Negative times, end of 59.3 | VALID |
| Lemma 60.1, formula (60.5) | VALID (second derivation in Section 3) |
| Lemma 60.4 | VALID |
| 60.5(i), i.e. Theorem 22(i) from Prop. 60.3 | VALID |
| 60.5(ii), i.e. Theorem 22(ii) from Prop. 60.3 | VALID WITH MINOR FIXES (finding 2) |
| 60.6, proof of (S4) | VALID |
| Remark in 60.6 | VALID WITH MINOR FIXES (finding 3) |
| 62.3 | VALID WITH MINOR FIXES (findings 1, 4, 6) |
| **My part as a whole** | **VALID WITH MINOR FIXES** |

## 2. Findings

No statement of the text becomes false by any of them.

**1. Section 62.3, item 4. A fact is used without a source. Minor; should be corrected.**
"We use that the actions $`|z_n|^2`$ in [KST] and [KaMo] are the same functions." This is essential: (S1) to (S4) speak of $`|z_n|^2`$, and Section 60 works with the contour integrals. The fact is true, and [M1] contains what is needed.
*Corrected text:* "The actions $`|z_n|^2`$ in [KST] and [KaMo] are the same functions. Both papers quote the coordinates from the book of B. Grébert and T. Kappeler, and [M1] recalls from this book the coordinates with $`I_n=\frac12(x_n^2+y_n^2)`$ (Introduction) and the definition of these $`I_n`$ by the contour integrals (Section 2)."
The Introduction of [M1] also contains (S1), the canonical property and the dependence of $`H_S`$ on the actions alone. So it can be cited for these facts, too.

**2. Section 60.5(ii), also 59.2 and 62.3, item 8. The proof in the source is only a reference. Minor; one sentence.**
The statement is in [M2]: Theorem 18.3(ii), page 85, for the set $`V_2`$ of page 84, which is open in the complex $`\ell^2`$ and contains $`\ell^1_+`$. But for the step from functions of $`u`$ to functions of the actions the proof (page 98) only says "by the same arguments as in the proof of Theorem 20.3 in [23]", and [23] is the book that the author has not read. The text says this in the Remark in 60.6, but not where the fact is used. The Remark closes the point: it uses only Theorem 14.1 (page 73) and Theorem 18.3(i) (Proposition 21.3, page 98) of [M2], and I checked that the proof of 60.6 carries over (finding 3).
*Corrected text in 60.5(ii):* "By [M2], Theorem 18.3(ii) (for the step to functions of the actions see the Remark in 60.6), $`D^2H_S^*`$ is continuous on $`\ell^1_+`$, …"

**3. Section 60.6, Remark. Wording, and two small steps should be said. Minor.**
"The functions with Fourier coefficients in $`\ell^4`$" are in general distributions. And the proof of 60.6 uses that $`f(x)`$ does not change if some $`x_n`$ change their signs; here this is known at first only on the dense subset $`𝔥^1`$. Also, for $`\ell^4`$ it is not known whether $`𝒵`$ is onto ([M2], Remark 14.2(ii)); so one should say why the centres of the balls are in the image.
*Corrected text:* "In the same way one gets the extension of $`H_S^*`$ to a neighbourhood of $`\ell^1_+`$ in $`\ell^2`$ from two other statements in [M2]: $`𝒵`$ extends to a real analytic, injective local diffeomorphism from the space of the periodic distributions with Fourier coefficients in $`\ell^4`$ to $`\ell^4`$ (Theorem 14.1), and $`H_S^*`$, as a function of $`u`$, has a real analytic extension to this space (Theorem 18.3(i)). One replaces $`𝔥^1`$ by $`\ell^4`$ and $`\ell^{1,2}`$ by $`\ell^2`$, and one takes $`I^0\in\ell^1_+`$. Then $`x^0\in𝔥^0`$, so $`x^0`$ is in the image of $`𝒵`$ by (S1) with $`m=0`$. From $`|x_n-x_n^0|^2\le|I_n-I_n^0|`$ one gets $`\sum|x_n-x_n^0|^4\le\sum|I_n-I_n^0|^2`$. That $`f`$ does not depend on the signs of the real numbers $`x_n`$ is clear on $`𝔥^1`$ and follows in $`\ell^4`$ by continuity."

**4. Section 60.4 and 62.3, item 5 and last paragraph. The arXiv text is not the only possible basis. Optional, but I recommend it.**
(i) The properness follows from (S1) with $`m=0`$, by the argument which 61.2 uses for $`ℬ_\rho`$.
*Text for the first two sentences of the proof of Lemma 60.4:* "The set $`𝒬=\{u\in L^2:I(u)\in𝒦\}`$ is compact in $`L^2`$. Indeed, by (S1) with $`m=0`$ it is the image under $`𝒵^{-1}`$ of the set of the sequences $`(e^{i\theta_n}\sqrt{I_n})_n`$ with $`I\in𝒦`$ and real $`\theta_n`$. This set is compact in $`𝔥^0`$, because $`(I,\theta)\mapsto(e^{i\theta_n}\sqrt{I_n})_n`$ is continuous from $`𝒦\times(ℝ/2\piℤ)^{ℤ}`$ to $`𝔥^0`$, by $`|\sqrt a-\sqrt b|^2\le|a-b|`$ and dominated convergence. (This is the properness of $`u\mapsto I(u)`$, [GKP], Proposition 18.2.)"
(ii) The facts in item 3 which Lemma 60.4 needs are also in [M2], with proofs and with $`p=2`$: Theorem 1.1 (Counting Lemma with a neighbourhood), Theorem 1.2 ($`\sum|\lambda_n^\pm-\pi n|^2`$ locally bounded), Lemma 8.2 with (2.5) (order, $`\Delta(\lambda_n^\pm)=2(-1)^n`$, continuity). (The middle box in Theorem 1.1 is larger, $`|\lambda|<\pi n_0+\frac\pi2`$ for real $`\lambda`$. With it the second case in 60.4 reads $`\pi(|j|-n_0)-\frac{3\pi}4\ge\frac\pi4(|j|-n_0)`$.) [M1], Section 2, states directly, locally uniformly on $`L^2`$, the estimate $`\mathrm{dist}(U_n,U_m)\ge c^{-1}|m-n|`$ for discs $`U_n\supset G_n`$ ("isolating neighbourhoods").
If the author reads these places, the sentence "So for the items 3 and 5 the only source which we have read is the arXiv text [GKP]" can be dropped.

**5. Section 59.1, (S4), and end of 60.6. One sentence is missing. Minor.**
$`\ell^{1,2}_+`$ has no interior points, so $`D^2H_S(I)`$ in Theorem 22 is a derivative of the extension. The last argument in 60.6 shows that it does not depend on the extension; this should be said.
*Text to add at the end of 60.6:* "The last argument also shows: two analytic functions near a point $`I\in\ell^{1,2}_+`$ which agree on $`\ell^{1,2}_+`$ agree near $`I`$. So the derivatives of $`H_S`$ at the points of $`\ell^{1,2}_+`$ do not depend on the extension. The same is true for $`H_S^*`$ with $`\ell^1_+`$ and $`\ell^2`$."

**6. Small points.**
* Section 62.4, item 2: "$`l'=\pm l`$" can be made exact: $`l'=-l`$ (Section 4(e)). This agrees with $`z_n(u)=-u_{-n}+\dots`$
* References, [M2]: the list of the read parts (introduction, Section 18, end of Section 21) does not contain Section 14, but Theorem 14.1 is cited in 60.6. If (ii) of finding 4 is used, add Sections 1 and 8.
* References, [M2]: the thesis is openly available on its author's page, https://janbernloehr.de/Download/fs16/diss.pdf (145 pages).

## 3. Second derivation of (60.5)

Notation as in 60.1. For fixed $`\lambda`$ let $`w_j=\partial w/\partial I_j`$ and $`w_{jl}=\partial^2w/\partial I_j\partial I_l`$. By the first step in the proof of Lemma 60.1, $`w_j=p_j/\sqrt{𝖱}`$, where $`p_j`$ is a polynomial of degree $`\le N-1`$ in which $`\lambda^{N-1}`$ has the coefficient $`-\frac12`$. I use only this and (a) to (d) of 60.1. The equation $`\partial H_S/\partial I_k=4e_k`$, the derivatives of $`ℰ`$ and $`e_k`$, and the function $`\Psi`$ are not used.

*Step 1 (a large circle).* By (b) $`\oint_{\Gamma_k}(w-\pi k)\,d\lambda=-i\pi I_k`$ and $`c_1=-\frac12\sum I_k`$ are linear in $`I`$. So $`\oint_{\Gamma_k}w_{jl}\,d\lambda=0`$ and $`w_{jl}=(\partial^2_{jl}c_2)\lambda^{-2}+(\partial^2_{jl}c_3)\lambda^{-3}+\dots`$ With $`ℰ=\lambda^2+O(\lambda^{-1})`$ and $`H_S=-8c_3`$ we get
```math
\sum_k\oint_{\Gamma_k}(ℰ-e_k)\,w_{jl}\,d\lambda=\sum_k\oint_{\Gamma_k}ℰ\,w_{jl}\,d\lambda=2\pi i\,\partial^2_{jl}c_3=-\frac{\pi i}4\,\partial^2_{jl}H_S .
```

*Step 2 (near $`G_k`$).* The functions $`W=(w-\pi k)^2`$ and $`b=(ℰ-e_k)/(w-\pi k)`$ are analytic in $`(\lambda,I)`$ near $`G_k`$. From $`w_j=W_j/(2(w-\pi k))`$ we get
```math
(ℰ-e_k)\,w_{jl}=b\Big(\frac12W_{jl}-\frac{W_jW_l}{4W}\Big).
```
So this function is meromorphic near $`G_k`$, and its only possible poles are simple poles at $`\lambda_k^\pm`$, the simple zeros of $`W`$. Let $`e`$ be one of these two points. Then $`𝖯(e)\ne0`$, because $`\mu_k`$ lies in the interior of $`G_k`$, and $`w-\pi k=\frac{2𝖯(e)}{𝖱'(e)}\sqrt{𝖱}\,(1+O(\lambda-e))`$. Hence
```math
W'(e)=\frac{4𝖯(e)^2}{𝖱'(e)},\qquad W_j(e)=\frac{4𝖯(e)\,p_j(e)}{𝖱'(e)},\qquad b(e)=\frac{2𝖰(e)}{𝖯(e)},
```
and the residue at $`e`$ is $`-\dfrac{b(e)W_j(e)W_l(e)}{4W'(e)}=-\dfrac{2\,𝖰(e)\,p_j(e)\,p_l(e)}{𝖯(e)\,𝖱'(e)}`$.

*Step 3 (from the edges to the $`\mu_k`$).* Steps 1 and 2 give, with the sum over the $`2N`$ edges $`e`$,
```math
\partial^2_{jl}H_S=16\sum_e\frac{𝖰(e)\,p_j(e)\,p_l(e)}{𝖯(e)\,𝖱'(e)}=16\sum_e\mathrm{Res}_{\lambda=e}\frac{𝖰\,p_j\,p_l}{𝖯\,𝖱}\,d\lambda .
```
The rational function on the right is $`\frac14\lambda^{-1}+O(\lambda^{-2})`$ at infinity, so the sum of all its residues is $`\frac14`$. Its other poles are the $`\mu_k`$, with the residues $`\rho_k\,p_j(\mu_k)p_l(\mu_k)/𝖱(\mu_k)`$, and $`𝖱(\mu_k)<0`$. Therefore
```math
\partial^2_{jl}H_S=4+16\sum_k\rho_k\,\frac{p_j(\mu_k)\,p_l(\mu_k)}{|𝖱(\mu_k)|} .
```
We multiply by $`h_jh_l`$ and take the sum; with $`p=\sum_jh_jp_j`$ this is (60.5). $`\square`$

*Remarks.* This derivation and the one in 60.2 both rest on (a) to (d) of 60.1; the numerical test in 4(g) does not. The term $`4(\sum h_k)^2`$ is the contribution of $`\lambda=\infty`$, as 62.4, item 1, says. Since $`\partial e/\partial I_j=-p_j(e)/𝖯(e)`$, the formula over the edges is $`\partial^2_{jl}H_S=16\sum_e\frac{𝖯(e)𝖰(e)}{𝖱'(e)}\,\partial_je\,\partial_le`$. The coefficients there do not all have the same sign; the passage to the $`\mu_k`$ gives the sign. This is no new tool: a formula of this type is Krichever's residue formula, which Part 10A credits.

## 4. The delicate points

**(a) (S1) to (S4).** All of them are in the cited papers, with the normalisations of the text: period 1, $`\langle n\rangle=\max(1,|n|)`$, $`H_S=\int(|u_x|^2+|u|^4)`$, $`z_n=(x(n)-iy(n))/\sqrt2`$, $`I_n=|z_n|^2`$.

| | Place | Remark |
|---|---|---|
| (S1) | [KST] Theorem 2.1 with (B2); [KaMo] Theorem 1.1 (B1) | for all integers $`m\ge0`$; $`m=0`$ is included |
| (S2) | [KST] (B1); [KaMo] (B2) | sign derived below |
| (S3) | [GKP] Prop. 13.4; [M1] Introduction and formula (2) | on $`L^2`$ |
| (S4) | [KST] (B3); [KaMo] (B3) | function of the actions alone, real analytic on $`\ell^{1,2}_+`$ |

*Sign in (S2).* The bracket of [KST] is $`\{F,G\}=-i\int(\partial_uF\,\partial_{\bar u}G-\partial_{\bar u}F\,\partial_uG)`$, with $`\{z_n,\bar z_n\}=-i`$. For real $`F,G`$ with $`f=\partial_{\bar u}F`$, $`g=\partial_{\bar u}G`$ it is $`2\mathrm{Im}\,\int\bar fg`$. So the Hamiltonian field of $`F`$ is $`-if`$, and the symplectic form is $`2\mathrm{Im}\,\int\bar ab`$. On the side of the sequences the same calculation gives $`2\sum\,\mathrm{Im}(\bar x_ny_n)`$. Since $`d𝒵(u)`$ is invertible, "canonical" is (S2). The linear part agrees: (B4) gives $`z_n=-u_{-n}+\dots`$ The bracket of [GKP] has the opposite sign, but there $`\{x_m,y_n\}=+\delta_{mn}`$; this is the same form.

**(b) Lemma 60.4.** Proposition 18.2 of [GKP] (pages 100 to 102) is stated and proved for $`L^2`$; I checked the proof, it is complete. Lemma 3.2 gives $`n_0`$ for a whole neighbourhood in $`L^2`$. Proposition 3.3 says explicitly that the constant is locally uniform. Proposition 5.5 gives weak continuity on $`L^2`$, so continuity. The three cases are right:
* $`|j|,|k|>n_0`$: $`\pi a-\frac\pi2\ge\frac\pi2a`$ for $`a=|j-k|\ge1`$.
* $`|k|\le n_0<|j|`$: with $`a=|j|-n_0\ge1`$ we have $`|j|+n_0=a+2n_0\le(2n_0+1)a`$.
* $`|j|,|k|\le n_0`$: finitely many positive continuous functions on a compact set.

$`n_0`$ may be increased, because the discs $`D_n`$ with $`n_0<|n|\le n_0'`$ lie in $`|\lambda|<\pi n_0'+\frac\pi4`$. $`C_0`$ depends only on $`𝒦`$.

**(c) Section 60.5.** (i) Prop. 60.3 may be used for $`I^{(m)}`$: 60.1 treats exactly the case that the gaps with $`|k|\le m`$ are open and all others are closed. $`M'`$ is finite, the set $`\{|I|_{1,2}\le M'\}`$ is closed in $`\ell^1`$ with uniformly small tails, so it is compact, and $`c`$ depends only on $`M`$. In the directions $`|k|\le m`$ the form $`D^2H_S(I^{(m)})`$ is the second derivative of 60.2. By (S4) all three terms of the inequality converge. (ii) The union of all $`I^{(m)}`$ with $`𝒦`$ is compact: if $`m`$ stays bounded, by the continuity for fixed $`m`$; if $`m\to\infty`$, by the uniform estimate ($`\sum2^{-|n|}=3`$). For the source see finding 2.

**(d) Section 60.6.** I checked every step.
* *Choice of the roots.* For fixed signs $`\sigma`$ the set $`\{x\in B:\sigma x\in B\}`$ is convex, open and invariant under complex conjugation, so it contains $`\mathrm{Re}\,x`$, and the identity theorem applies. So any sequence of roots in $`B`$ gives the same value.
* *$`x\in B`$:* $`|x_n-x_n^0|^2\le|x_n-x_n^0||x_n+x_n^0|=|I_n-I_n^0|`$.
* *$`I_n^0=0`$ and $`I_n=0`$:* the function is continuous at $`I_n=0`$ and analytic near this point for $`I_n\ne0`$, so the singularity is removable.
* *Vitali:* the truncated sequences stay in the ball, the functions are bounded by the same number and converge pointwise. So the limit is analytic on complex lines, and since it is bounded, it is analytic.
* *Gluing:* two balls which intersect have a common point on the segment between their centres, and $`\ell^{1,2}_+`$ is convex. The radius in which the two functions agree at $`I+y`$ does not depend on the finite set of indices of $`y`$, so by density they agree near $`I`$. The intersection of two balls is convex, so connected.

**(e) Examples.** For $`u=Ae^{2\pi ilx}`$ the substitution $`f=(e^{\pi ilx}g_1,e^{-\pi ilx}g_2)`$ gives $`\Delta(\lambda)=(-1)^l2\cos\sqrt{(\lambda+\pi l)^2-A^2}`$. The open gap is $`|\lambda+\pi l|\le A`$, with the index $`l'=-l`$. With $`a=\pi l'`$: $`w=a+\sqrt{(\lambda-a)^2-A^2}`$, $`c_1=-\frac12A^2`$, $`c_3=-\frac12a^2A^2-\frac18A^4`$, so $`I_{l'}=A^2`$ and $`H_S=(2\pi l)^2A^2+A^4`$, equal to the integral. Moreover $`𝖰=(\lambda-a)^2+a(\lambda-a)-\frac12A^2`$, $`\rho=-\frac12A^2`$, $`p=-\frac12h`$, and (60.5) gives $`4h^2-2h^2=2h^2`$, as it must be. $`l=0`$ is the constant potential.

**(f)** Section 3.

**(g) Own program (test, not proof).** `own_direct_nls.py`, 170 bits, nothing taken from the author's programs. From the branch points it computes the potential $`u(x)`$ (stationary equations), then $`\Delta(\lambda)`$ by integrating $`f_x=𝖴f`$, then the edges and $`I_n=\frac2\pi\int_{G_n}\,\mathrm{arcosh}(|\Delta|/2)\,d\lambda`$ from $`\Delta`$, and $`H_S=\int(|u_x|^2+|u|^4)`$ from $`u`$. The actions from $`\Delta`$ agree with the prescribed values $`I+sh`$ up to $`10^{-37}`$, and $`\int|u|^2=\sum I_n`$ up to $`10^{-37}`$.

| Open gaps | $`I`$ | $`h`$ | second difference of $`H_S`$ | relative difference to (60.5) |
|---|---|---|---|---|
| $`-1,0,1`$ | 0.7, 1.3, 0.4 | 0.9, −0.5, 0.3 | −0.279908736528972 | $`8\cdot10^{-25}`$ |
| $`-1,0,1`$ | 2.1, 0.35, 3.0 | 0.2, 1, 0.6 | 9.175774945980868 | $`7\cdot10^{-26}`$ |
| $`0,1`$ | 1.1, 0.8 | 1, −1 | −3.817392004118971 | $`3\cdot10^{-25}`$ |
| $`0,3`$ | 0.5, 2.5 | 0.7, 0.4 | 3.507164510707959 | $`4\cdot10^{-30}`$ |
| $`-2,-1,1`$ | 0.9, 1.7, 0.6 | −0.3, 0.8, 0.5 | 2.028328715524184 | $`8\cdot10^{-27}`$ |

In these five cases the formula over the edges in Section 3 agrees with (60.5) up to $`10^{-48}`$, and $`4\sum e_kh_k`$ agrees with the first differences of $`H_S`$ in all 22 printed digits.

*Attempts to break the statements.*
* *Closing gaps, in closed form.* At the constant solution with $`I_0>0`$, let the gap $`n\ne0`$ close. The limit of (60.5) is $`\partial^2H_S/\partial I_0\partial I_n=2+2k(k^2+4I_0)^{-1/2}`$, $`k=2\pi|n|`$. This is the derivative of the exact frequency $`2I_0+\sqrt{k^4+4I_0k^2}`$ of the linearized equation. This confirms (60.5) at boundary points of $`\ell^{1,2}_+`$, where 60.5 takes the limit.
* 140 random curves with one to seven gaps: all $`\rho_k<0`$, $`D^2H_S^*`$ negative definite, (60.6) satisfied.
* $`I_n=aq^{|n|}`$ for $`|n|\le m`$, $`m=0,\dots,4`$: the smallest eigenvalue of $`-D^2H_S^*`$ does not decay in this range. For $`a=8`$, $`q=\frac12`$ it is 2, 1.429, 1.452, 1.463, 1.466.

**Negative times (59.3).** From $`if_1'+uf_2=\lambda f_1`$, $`-if_2'+\bar uf_1=\lambda f_2`$ one gets $`L(\bar u)(f_2,-f_1)=-\lambda(f_2,-f_1)`$. The matrix of the substitution is constant, so $`\Delta(\lambda,\bar u)=\Delta(-\lambda,u)`$, $`G_n(\bar u)=-G_{-n}(u)`$ and $`I_n(\bar u)=I_{-n}(u)`$. The function $`v=\bar u(-t)`$ solves the equation with $`\tilde F(v)=F(\bar v)`$, because $`\partial_{\bar v}\tilde F(v)=\overline{\partial_{\bar u}F(\bar v)}`$, and $`\tilde F`$ satisfies the hypotheses of Theorem 23. Also $`𝒯(\bar u)=\overline{𝒯(u)}`$. For Theorem 24 the function $`g`$ is the same.

## 5. Sources, and what I could not check

* Opened and compared, every place named in 62.3: arXiv:1505.07394v1 [KST], 1607.04454v1 [KaMo], 0907.3938v1 [GKP], 1403.1369v2 [M1], and the dissertation [M2] on its author's page. The quotations in 59.4, comment 1, agree with page 12 of [M2].
* https://doi.org/10.5167/uzh-126931 did not answer (no connection). So I cannot confirm that the copy on the author's page is identical with the deposited version. Title, author, year and university agree with the DataCite record of this DOI.
* The bibliographic data of the three articles and of the book in the reference list agree with Crossref, and the arXiv versions named there are the current ones.
* I have not read the book of B. Grébert and T. Kappeler, and not the printed versions of the articles.
* In the sources I checked the proofs only of [GKP], Proposition 18.2, and of [M2], Lemmas 21.1, 21.2 and Proposition 21.3. All other quoted theorems I compared as statements, with their hypotheses. In particular I did not check the proof of [M2], Theorem 14.1.
* [M2], Lemma 21.2, has a wrong sign ($`+\frac43`$); its proof and Proposition 21.3, on which Theorem 18.3(i) rests, have the right one ($`-\frac43`$). I checked the formula, which reads $`H_S^*=-\frac8{3\pi}\sum_n\int_{G_n}|w-\pi n|^3d\lambda`$, from the $`\lambda^{-1}`$ coefficient of $`w^3`$ and numerically.
* In Section 61 I verified only the identity $`𝖴_t-𝖵_x+𝖴𝖵-𝖵𝖴=0`$ (computer algebra). The rest of 61 I read once; it is not my part.

The programs and their outputs are in the folder `checks/part-10C-audit-3`.
