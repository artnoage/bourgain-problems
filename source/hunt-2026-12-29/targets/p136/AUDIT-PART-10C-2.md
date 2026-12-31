*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of Part 10C of the note (now `NOTE-PART-10C.md` and `NOTE-PART-10C-2.md`), Sections 59.3, 59.4 (Comments 3 to 5), 59.5, 61 and 62.1, the literature on the stability, and the proposed text for the problem sheet. Findings W1 to W3 are carried out on the problem sheet; W4 and W5 and the optional remarks O1 to O5 are carried out in the published version of the text, W5 and O5 with other words than in this report. The second proof in Section 4 is named in 61.4 of the text, and the example in Section 5.2 in 59.3; the author of the text has checked both, and no other agent has audited them. The programs are in the folder `checks/part-10C-audit-2`. sha256 of the original report: 9572c9e1503dff7dcd029d1baff212806e895f4e112a49a1c8dab8eca684f76f.*

# Audit of Part 10C (auditor 2): Sections 59.3, 59.4 (comments 3 to 5), 59.5, 61 and 62.1, and the sheet text

*31 December 2026. Written by an AI agent. No human has checked this report.*

**Object.** The audited version of Part 10C (67043 bytes, sha256 `9abc591d58eeb529f84d05f0129c27f2287e3ead733e5cad97526db987d3adde`) and the proposed text for the problem sheet (3854 bytes, sha256 `84e0558ad8f1d253749f0a871fa13f44cf9b05d1927cb09162f45282eedecaa2`). I compared them with `NOTE-PART-10B.md` before its corrections, with the list of these corrections (10B-1, 10B-2 and so on; they are carried out in the published version), with `NOTE-PART-6.md`, and with the public sheet and `NOTE-PART-8.md` in this repository (sheet of commit 09c1335a, 31 December 2026, 10:04 UTC; no later change of the sheet until 11:40 UTC).

**What I did.** I read the whole text once. I read my part line by line several times and recomputed every formula in it. Theorem 22(i) and (S1) to (S4) are taken as given; they belong to the parts of the other auditors. I did not open any report of a reader or of another auditor of Part 10C.

## 1. Result

I found no error and no gap in the theorems, lemmas and proofs of my part. No formula and no constant has to be changed. There are five small findings (W1 to W5) about sentences, three of them in the sheet text, and five optional remarks (O1 to O5).

| Statement | Place | Verdict |
|---|---|---|
| What is used from Part 10B: Theorem 19 and (P1) to (P3) | 59.5 | **VALID** |
| Variant of Theorem 19 with (H2') | 61.1 | **VALID** |
| Theorem 23 | 59.3, proof in 61.2 | **VALID** |
| Lemma 61.1 | 61.3 | **VALID** |
| Lemma 61.2 | 61.3 | **VALID** |
| Theorem 24 | 59.3, proof in 61.4 | **VALID** |
| Corollary 24.1 | 59.3, proof in 61.4 | **VALID** |
| Negative times | 59.3, end | **VALID** |
| The other sentences of 59.3 | 59.3 | **VALID WITH MINOR FIXES** (a reason is missing, W5) |
| Comments 3 and 5 | 59.4 | **VALID** |
| Comment 4 | 59.4 | **VALID WITH MINOR FIXES** (heading, W4) |
| What remains open | 62.1 | **VALID** |
| Introduction, as far as it concerns my part | introduction | **VALID** (O1, O2 are optional) |
| Sheet text | the proposed text for the problem sheet | **VALID WITH MINOR FIXES** (W1 to W3) |
| **The part as a whole** | | **VALID WITH MINOR FIXES** |

The fixes for the part as a whole are changes of wording: three places in the sheet text, one heading, and one sentence without a reason. All theorems and lemmas and the corollary are valid as they stand.

## 2. Findings

### W1. Sheet text, Section 3 ("What this means for the question"). Small, but it must be changed

*Text:* "for the defocusing cubic NLS and perturbations which conserve $`\int|u|^2`$ this is (16)."

*What is wrong:* This is stronger than (16), which is only about the perturbations $`\varepsilon\,g(x,|u|^2)u`$. Let $`a`$ be a smooth real function and $`F(u)=\int a(x)|u_x|^2dx`$, so $`\partial_{\bar u}F(u)=-(au_x)_x`$. This perturbation is local and Hamiltonian, and $`F(e^{i\theta}u)=F(u)`$, so it conserves $`\int|u|^2`$. But $`\partial_{\bar u}F`$ loses two derivatives, and neither Theorem 23 nor Theorem 24 covers it. The text itself says so under "What is not shown" (third item).

*Corrected text:*

```latex
For local perturbations and all bounded data of both equations, strict concavity in the actions gives a little more than the trivial time, by (15); for the defocusing cubic NLS and the perturbations \(\varepsilon\,g(x,|u|^2)u\) this is (16).
```

### W2. Sheet text, Section 2 ("What remains open"), last clause. Small

*Text:* "for local perturbations of the cubic NLS which do not conserve $`\int|u|^2`$ we have not proved a statement like (16)."

*What is wrong:* The clause is true, but it names only one of the two kinds of local perturbations which are not covered. A reader will conclude that (16) covers all local perturbations which conserve $`\int|u|^2`$. That is right for densities without derivatives, but not for densities with derivatives (see W1). (Densities without derivatives: let $`\int P(x,u(x))\,dx`$ be invariant under $`u\mapsto e^{i\theta}u`$, and let $`q(x,w)`$ be the derivative of $`P(x,e^{i\theta}w)`$ at $`\theta=0`$. Then $`\int q(x,u(x))\,dx=0`$ for all smooth $`u`$. So $`q(x,w)`$ does not depend on $`w`$, and $`q(x,0)=0`$. Hence $`q=0`$, and $`P(x,w)`$ is a function of $`x`$ and $`|w|^2`$.)

*Corrected text (the whole sentence; only the words "or which contain derivatives of $`u`$" are new):*

```latex
For such local perturbations of KdV and of the Benjamin--Ono equation, for the perturbations of the defocusing cubic NLS in (16), and for data of size one, we have no rate, no stability up to a time \(\varepsilon^{-1-b}\), \(b>0\), and no example of instability; for local perturbations of the cubic NLS which do not conserve \(\int|u|^2\) or which contain derivatives of \(u\) we have not proved a statement like (16).
```

### W3. Sheet text, Section 1, item (16): $`I_n`$ is not defined. Small, but it should be changed

*Text:* "$`\sum\max(1,|n|)^{2p-2}|I_n(t)-I_n(0)|=o(1)`$ there, uniformly; … The reason: these perturbations conserve $`\int|u|^2=\sum I_n`$ …"

*What is wrong:* The sheet says in the setting for (1) to (10): "Let $`I_n=|u_n|^2`$ be the actions". Item (16) is about the same cubic equation and does not say that $`I_n`$ now has another meaning. Since $`\sum|u_n|^2=\int|u|^2`$, the last sentence of (16) also fits the wrong meaning. With $`I_n=|u_n|^2`$ statement (16) is false: already for $`\varepsilon=0`$ and data of size one these numbers are not constant. Example: for $`u(0)=a_0+a_1e^{2\pi ix}+a_{-1}e^{-2\pi ix}`$ the derivative of $`|u_0(t)|^2`$ (the coefficient with the number $`0`$) at $`t=0`$ is $`8\mathrm{Im}(a_1a_{-1}\bar a_0^2)`$. The text of Part 10C itself is clear here (59.1).

*Corrected text of the item:*

```latex
\item \emph{The same for the defocusing cubic NLS.} For \(iu_t=-u_{xx}+2|u|^2u+\varepsilon\,g(x,|u|^2)u\) on the circle, \(g\) smooth and real, \(p\ge2\) an integer, all solutions which start in a given ball of \(H^p\) exist up to a time \(T(\varepsilon)/\varepsilon\), and \(\sum\max(1,|n|)^{2p-2}|I_n(t)-I_n(0)|=o(1)\) there, uniformly; \(T(\varepsilon)\to\infty\) depends on \(g\), \(p\) and the ball, and we have no rate. Here \(I_n\) are, as in (11), the actions of the equation with \(\varepsilon=0\), not \(|u_n|^2\). The reason: these perturbations conserve \(\int|u|^2=\sum I_n\), and for fixed \(\sum I_n\) the Hamiltonian is strictly concave in the actions, at all actions.
```

### W4. 59.4, comment 4, heading "Loss of stability". Small, wording

*What is wrong:* In this part "stability" means that the changes of the actions tend to $`0`$. In the example of comment 4 they do tend to $`0`$, as the comment itself says. What is shown is that no bound by a power of $`\varepsilon`$ holds up to the time $`\varepsilon^{-1-b}`$. So the heading says more than the comment. The comment itself is right, see 3(g).

*Corrected heading:* "*Longer times: no bound by a power of $`\varepsilon`$.*"

### W5. 59.3, the parenthesis after Theorem 23. Small, a reason is missing; no proof depends on it

*Text:* "(The continuity of $`\partial_{\bar u}F`$ alone does not guarantee that solutions exist. So the solution is a hypothesis here.)"

*What is missing:* The first sentence is a negative statement without a proof, an example or a source. In Part 10B the same point was supplied with an example (correction 10B-24). The analogue of that example, a linear functional of $`u`$, does not satisfy (59.6), so it cannot be used here. The sentence is true: Section 5.2 below gives an example with a proof.

*Corrected text, if the example is not wanted:* "(We do not claim that for every such $`F`$ solutions in $`H^p`$ exist. So the solution is a hypothesis here.)"

### Optional remarks

* **O1.** Introduction, "Which perturbations are covered", item on Theorem 24: "It is proved that all solutions with initial values in a ball of $`H^p`$ exist up to the time $`T_0/\varepsilon`$". Add "for all sufficiently small $`\varepsilon`$". The second item of "What is shown" says it, this sentence does not.
* **O2.** 62.1, item 1: "everything beyond the time $`T(\varepsilon)/\varepsilon`$ is open" (similarly the first item of "What is not shown"). For the class of Theorem 23, comment 4 in 59.4 says something about longer times. Possible text: "and about the times beyond $`T(\varepsilon)/\varepsilon`$ we know only what is said in 59.4, comment 4."
* **O3.** 61.4: "*The same estimate* (61.4) *holds for every solution $`u\in C([0,T],H^p)`$ with …*". The conditions $`0<\varepsilon\le1`$ and $`T\le T_0/\varepsilon`$ are meant here, too. Possible text: "holds for every solution $`u\in C([0,T],H^p)`$ of (59.7), $`0<\varepsilon\le1`$, $`T\le T_0/\varepsilon`$, with …".
* **O4.** 62.2, tests (not in my part). The last of the numbers $`4.5`$, $`3.3`$, $`2.1`$, $`1.1`$ is too small because the grid of the 24 initial values is coarse. The author's own program with 32 values $`33\le b\le39`$ gives $`1.5676`$ for $`\varepsilon=0.01`$ (at $`b=37.645`$), and my program gives $`1.5678`$ at the same $`b`$. With the finer grid the ratio of the change to $`\sqrt\varepsilon`$ is $`16.1`$, $`17.0`$, $`15.1`$, $`15.7`$. This agrees with the remark on $`\sqrt\varepsilon`$ in 62.1, while the step from $`2.1`$ to $`1.1`$ looks like the order $`\varepsilon`$. Possible addition: "(With 32 values $`33\le b\le39`$ the last number is $`1.57`$.)"
* **O5.** 59.4, comment 5. Two related works could be added. D. Bambusi, A. Maiocchi and L. Turri, *A large probability averaging theorem for the defocusing NLS*, Nonlinearity 32 (2019), no. 10, 3661–3694, arXiv:1805.10072v1: for initial data in a set of large Gibbs measure the moduli of the Fourier coefficients are approximately constant for times of the order $`\beta^{2+\varsigma}`$, where $`\beta`$ is the inverse temperature. T. Kappeler and Z. Liang, *A KAM theorem for the defocusing NLS equation*, J. Differential Equations 252 (2012), no. 6, 4068–4113: the persisting tori need not be small. (Read: the abstract of the first paper; the abstract and the beginning of the introduction of the second.)

## 3. Answers to single questions

**(a) 59.5 against Section 56 of Part 10B.** Yes, 59.5 is exactly what is proved there.

* (H0) to (H3), (55.1), (55.2) and Theorem 19 are those of 55.1, with $`n\inℤ`$ in the place of $`n\ge1`$. The numbering is used in Part 10B only for the truncation $`\xi^N=(\xi_1,\dots,\xi_N,0,\dots)`$ in Step 2 of 56.3. With any enumeration of $`ℤ`$ this is the same argument.
* In 56.2 the curve $`J`$ is defined on $`[0,T_0]`$. In 59.5 it is restricted to $`[0,\theta_1]`$ with the $`\theta_1`$ of (56.3), so $`|J(\theta_1)-J(0)|_E\ge\delta/2>0`$. Lemma 56.2 and (56.4) are proved for almost every $`\tau\in(0,\theta_1)`$, so nothing is lost.
* (P1) is Lemma 56.2(c), (P2) is Lemma 56.2(d), (P3) is (56.4).
* (H2) is not used for them. In the proof it occurs only after (56.4) ("So $`h=0`$ by (H2)"). The proof of (56.4) uses (H1) for the chain rule in Lemma 56.2(e) and for $`\xi=D\Omega(J)h\in E'`$, and it uses (55.1) for (56.5).
* I read Section 56 once more line by line for this question. None of the corrections 10B-1 to 10B-27 changes these statements or their proofs. 10B-23 says itself that (56.4) was proved without (H2).

**(b) 61.1 and the hypotheses in 61.2.** Right.

* *61.1.* $`\eta\in E'`$ is a continuous functional on $`E`$, and (P1) is a Bochner integral in $`E`$. So $`\langle\eta,J'\rangle=\int\langle\eta,g\rangle\,d\mu_\tau=0`$. With (P2) and (P3), (H2') gives $`J'=0`$ almost everywhere.
* $`ℬ_\rho`$ is the continuous image of the compact set $`(ℝ/2\piℤ)^{ℤ}\times𝒵(\{\|u\|_p\le\rho\})`$. It is invariant, because $`R^\eta_1`$ and $`R^\xi_r`$ combine to $`R^{\eta+r\xi}_1`$.
* *(H0):* $`\sum\langle n\rangle^2\big||z_n|^2-|z_n'|^2\big|\le|z-z'|_1(|z|_1+|z'|_1)`$. *(H1):* $`\nabla H_S`$ maps a neighbourhood $`W`$ of $`\ell^{1,2}_+`$ in $`E=\ell^{1,2}`$ analytically to $`E'`$ by (S4), $`\lambda=((2\pi n)^2)\in E'`$, and $`\ell^{1,2}_+`$ is convex.
* *(H3):* with $`a=-i\,\partial_{\bar u}F`$ we have $`2\mathrm{Re}\,\int\bar b\,ia=2\mathrm{Im}\,\int\bar ab`$, which is (61.1). Along $`R^\xi_rz`$ we have $`y_n=-i\xi_nz_n`$ and $`2\mathrm{Im}(\bar X_n(-i\xi_nz_n))=-\xi_n\,2\mathrm{Re}(\bar X_nz_n)=-\xi_ng_n`$. This is the sign in (55.1).
* *(H2'):* $`\sum g_n=d\big(\int|u|^2\big)[-i\,\partial_{\bar u}F]=2\mathrm{Re}\,\int\overline{iu}\,\partial_{\bar u}F=dF(u)[iu]=0`$ by (S3) and (59.6). The definiteness on $`\sum h_n=0`$ is Theorem 22(i), since $`K`$ is a bounded subset of $`\ell^{1,2}_+`$.

**(c) "Solutions" and the end of the proof of Theorem 23.** Right.

* (61.2): (S2) with $`a=W_n`$ gives $`\mathrm{Im}\,y_n`$, and with $`a=W_n^*`$ it gives $`\mathrm{Im}(\bar i\,y_n)=-\mathrm{Re}\,y_n`$. Since $`W_n,W_n^*\in H^{p-1}`$, the right side is defined for $`b\in H^{1-p}`$.
* $`u\in C([0,T],H^{p-1})`$ and (59.4) give $`u_t\in C([0,T],H^{p-3})`$, and $`H^{p-3}\subset H^{1-p}`$ holds if and only if $`p\ge2`$.
* The difference quotient: $`z_n`$ is $`C^1`$ on $`H^{p-1}`$, the segments lie in $`H^{p-1}`$, $`W_n`$ and $`W_n^*`$ converge in $`H^{p-1}`$ uniformly in $`\sigma`$, and the quotient of $`u`$ converges in $`H^{1-p}`$. The limit is continuous in $`t`$.
* The first term: for smooth $`u`$ one gets $`x_n=-i\omega_nz_n`$ from (S2) and (S4), because $`y`$ runs through all of $`𝔥^1`$. Both sides are continuous on $`H^{p-1}`$. On the left $`u_{xx}\in H^{p-3}\subset H^{1-p}`$ is paired with $`W_n,W_n^*\in H^{p-1}`$. On the right $`\omega_n(I(u))`$ is continuous on $`H^1`$. The smooth functions are dense.
* The end: $`u_j(0)`$ and $`u_j(t_j)`$ lie in a compact subset of $`H^{p-1}`$. The variant of Theorem 19 is used for every small number in the place of $`\delta`$, so $`I(w)=I(u_*)`$. The convergence of $`𝒵(u_j(0))`$ and $`𝒵(u_j(t_j))`$ in $`𝔥^{p-1}`$ gives the first quantity in (59.5) with the weight $`\langle n\rangle^{2p-2}`$. The functions $`w_j=𝒵^{-1}(R^\eta_1𝒵(u_j(0)))`$ give the second one.

**(d) Lemmas 61.1 and 61.2.** Right.

* *61.1(iii):* two factors of order $`q-1`$ need $`2(q-1)\le q`$, i.e. $`q\le2`$. For $`q=2`$ this is $`u_x`$ twice, bounded by $`\|u_x\|_{L^\infty}\|u_x\|_0\le C\|u\|_2\|u\|_1`$. For $`q\ge3`$ there is at most one such factor. The case $`q=1`$ is elementary.
* *61.1(i):* $`T_j^*\le T_{j-1}^*`$ by uniqueness. $`T_j^*<T_{j-1}^*`$ contradicts the blow-up of $`\|u\|_j`$, by (iii) and Gronwall's lemma. So all $`T_j^*`$ are equal to $`T_1^*`$, and the criterion for $`q=1`$ is that $`\|u\|_1`$ is unbounded.
* *61.2, zero curvature:* I computed all four entries of $`𝖴_t-𝖵_x+𝖴𝖵-𝖵𝖴`$. The diagonal is $`\pm\big(i(|u|^2)_x-i(|u|^2)_x\big)=0`$. The entry $`(1,2)`$ is $`iu_t+u_{xx}-2|u|^2u`$, and the entry $`(2,1)`$ is its complex conjugate. $`𝖭_x=𝖴𝖭`$, $`𝖭(t,0)=0`$ and the periodicity of $`𝖵`$ give that $`\Delta`$ is constant.
* *61.2, the source:* [M1], Theorem 4, says $`\sum_nJ_{n,k}=-(2i)^{1-k}H_k`$ for $`k\ge2`$. Corollary 22 says $`(-1)^{m+1}H_{2m+1}=\int(|\psi^{(m)}|^2+p_{2m})`$, where $`p_{2m}`$ contains derivatives of order $`\le m-1`$, is homogeneous of degree $`2m+2`$, and has in every term the same degree in $`\psi`$ and $`\bar\psi`$. The sign $`(-1)^{p+1}J_p=H_{2p+1}`$ in the text is right.
* *61.2, the count:* three factors of order $`p-1`$ force a fourth factor, and $`3p+1>2p+2`$ for $`p\ge2`$. So there are at most two, and at most one in the derivative of $`P`$ with respect to $`\partial_x^{p-1}u`$. The estimates $`L^1`$ against $`L^\infty`$ ($`j\le p-2`$) and $`L^2`$ against $`L^2`$ ($`j=p-1`$) are right, with $`v=-igu`$ and Lemma 61.1(iii) for $`q=p`$ and $`q=p-1`$.
* An exact program confirms the form of $`J_p`$ for $`p\le6`$ (Section 6).

**(e) 61.4 and Corollary 24.1.** Right.

* *Order of the constants:* $`R\to𝒯_R\to M\to𝒞_M\to R'\to\varepsilon_0`$. $`R'`$ depends on $`R`$, $`M`$, $`𝒞_M`$ and $`T_0`$, and not on $`\varepsilon`$, $`\varepsilon_0`$ or $`\delta`$. There is no circle.
* *(61.4):* $`Y\ge\|\partial_x^pu\|_0^2+(M+1)^2+1\ge1+\|u\|_p^2`$, since $`\|u\|_0\le\|u\|_{p-1}\le M+1`$. $`Y(0)\le Y_0`$. $`Y'=\varepsilon\,dJ_p(u)[-igu]\le\varepsilon\,𝒞_M(1+\|u\|_p^2)\le\varepsilon\,𝒞_MY`$.
* *Data in $`H^p`$:* a solution in $`C([0,T],H^p)`$ on the closed interval has $`T<T^*`$, so Lemma 61.1(ii) can be used. For large $`k`$ the smooth solutions satisfy the bounds with $`R+1`$ and $`M+1`$.
* *Theorem 23* is used for $`u`$ on $`[0,T]`$, $`T<t_1\le T_0/\varepsilon`$, with $`\rho=R'`$. All its hypotheses hold there. It gives $`\|u(t)\|_{p-1}\le M-\frac12`$ for $`t<t_1`$.
* $`t_1=T^*`$ would give $`T^*<\infty`$ with a bounded $`\|u\|_1`$, a contradiction to Lemma 61.1(i). $`t_1<T_0/\varepsilon`$ contradicts the definition of $`t_1`$ by continuity. At $`t=T_0/\varepsilon`$ all bounds hold by continuity in $`H^p`$.
* *Corollary 24.1:* the $`\varepsilon_k`$ can be chosen strictly decreasing to $`0`$, because every smaller number has the property, too.

**(f)** See Section 4.

**(g) Sentences which could be stronger than what is proved.**

* *"for example with a small potential"*: right, $`g(x,s)=V(x)`$ with a smooth real $`V`$.
* *"strictly concave … at all actions"*: right. Theorem 22(i) holds at all $`I\in\ell^{1,2}_+`$, i.e. for all potentials in $`H^1`$, where $`H_S`$ is defined, and it gives a negative definite second derivative on $`\sum h_n=0`$.
* *Comment 3:* right.
* *Comment 4:* the content is right. By Theorem 13 of Part 6, $`F`$ is real analytic on $`L^2`$, $`\partial_{\bar u}F`$ is real analytic from $`H^p`$ to $`H^p`$ for all integers $`p\ge0`$, $`T\le\varepsilon^{-1}\ell^{1196p+2820}`$, $`\sup\|u\|_p^2\le C_p\ell^{-4p-11}`$, and the actions with the fixed numbers $`13,14,15,17,20,22,23,24`$ change by at least $`\frac12\ell^{-4p-11}`$. (59.6) follows from the invariance under $`\varphi_n\mapsto\varphi_n+\alpha`$ (Lemma 35.1) and from $`𝒵(e^{i\theta}u)=e^{i\theta}𝒵(u)`$. I checked the sign: the Hamiltonian $`-\int|u|^2`$ gives $`u_t=iu`$ and $`z_n'=iz_n`$. The remark on KdV is right (Part 8, Theorem 16 and Corollary 16.1). Only the heading says too much (W4).
* *Comment 5:* right, compared with the abstract and the introduction of arXiv:1603.09252v1.
* *Negative times:* right. $`v(t)=\bar u(-t)`$ solves the equation with the functional $`u\mapsto F(\bar u)`$, whose gradient is the complex conjugate of $`(\partial_{\bar u}F)(\bar u)`$. If $`L(u)f=\lambda f`$, then $`(f_2,-f_1)`$ solves $`L(\bar u)f=-\lambda f`$; I checked both components. Also $`𝒯(\bar u)=\overline{𝒯(u)}`$, so the second estimate in (59.5) carries over, too.
* *62.1:* right. In item 2, $`D^2H_S(0)(h,h)=4(\sum h_n)^2-2\sum h_n^2`$ is $`2`$ for $`h=𝟏_0`$ and $`-4`$ for $`h=𝟏_1-𝟏_{-1}`$, and both vectors are orthogonal to $`((2\pi n)^2)_n`$. By continuity the form is indefinite on the orthogonal space of $`\nabla H_S(I)`$ for small $`I`$ with $`I_{-1},I_0,I_1>0`$.
* *Kuksin's Problems 7.5 and 7.6* stay open. The introduction and the sheet text say this correctly.
* *Sheet text, item (16)*, agrees with Theorem 24, Corollary 24.1 and Theorem 22(i), compared word by word, if $`I_n`$ is understood as in 59.1; the item has to say this (W3). Sections 2 and 3 need W2 and W1. The two old texts agree word for word with Section 10 of the first audit report on Part 10B. The numbers in Section 4 fit the public sheet after the changes for (15). Section 5 agrees with correction 10B-27. "There is no second proof of (16)" was right when it was written; see Section 4 below.

**(h)** See Section 7. I found no earlier theorem of this kind.

## 4. Second derivations of the critical steps

The two critical steps of the part are the use of Theorem 19 although $`D\Omega`$ is indefinite (61.1), and the bound in $`H^p`$ (Lemma 61.2 and (61.4)). I derived both in another way. Together, 4.1 to 4.3 are a second proof of Theorems 23 and 24. It uses neither 61.1 nor (P1) to (P3) nor Lemma 61.2 nor [M1]. It still uses Theorem 19 itself, Theorem 22(i), the verification of (H0), (H1) and (H3), the paragraph "Solutions" and the end of the proof in 61.2, and Lemma 61.1. In addition it uses the published theorem that $`𝒵`$ minus its linear part gains one derivative (see 4.2). Nobody has audited this section.

### 4.1 Theorem 23 from Theorem 19 itself

Let $`ℬ=ℬ_\rho`$ and $`X(z)=d𝒵(u)[-i\,\partial_{\bar u}F(u)]`$ as in 61.2.

*Step 1: $`X(e^{i\theta}z)=e^{i\theta}X(z)`$.* The derivative of $`F(e^{i\theta}u)=F(u)`$ in the direction $`v`$ gives $`\mathrm{Re}\,\int\overline{e^{i\theta}v}\,\partial_{\bar u}F(e^{i\theta}u)=\mathrm{Re}\,\int\bar v\,\partial_{\bar u}F(u)`$ for all $`v`$. So $`\partial_{\bar u}F(e^{i\theta}u)=e^{i\theta}\partial_{\bar u}F(u)`$. The derivative of $`𝒵(e^{i\theta}u)=e^{i\theta}𝒵(u)`$ gives $`d𝒵(e^{i\theta}u)[e^{i\theta}v]=e^{i\theta}d𝒵(u)[v]`$. Both together prove the claim.

*Step 2: a change of the phase.* Let $`z`$ be a solution of (55.2) in $`ℬ`$ on $`[0,T]`$. Since $`\sum g_n=0`$, the number $`S=\sum I_n(z(t))`$ is constant. Let $`\tilde z(t)=e^{4iSt}z(t)`$. Then $`\tilde z(t)\inℬ`$ and $`I(\tilde z)=I(z)`$, and by Step 1
```math
\tilde z_n'=-i\Big(\omega_n(I(\tilde z))-4\sum_mI_m(\tilde z)\Big)\tilde z_n+\varepsilon X_n(\tilde z).
```
This is (55.2) with the same $`\lambda`$, $`X`$ and $`F`$ and with $`\tilde\Omega_n(I)=\Omega_n(I)-4\sum_mI_m`$. It is the system of the Hamiltonian $`H_S-2(\sum I_n)^2`$. (For the equation: $`\tilde u=e^{4iSt}u`$ solves (59.4) with the additional term $`-4\|\tilde u\|_0^2\tilde u`$ on the right side.)

*Step 3: (H2) holds for the new system.* The map $`\tilde\Omega`$ is of class $`C^1`$ from $`W`$ to $`E'`$. By (59.3)
```math
\langle D\tilde\Omega(I)h,h\rangle=D^2H_S(I)(h,h)-4\Big(\sum h_n\Big)^2\le-c(M)\sum h_n^2<0\qquad\text{for all }I\in K,\ h\in E,\ h\ne0 .
```
(H0) and (H3) do not contain $`\Omega`$. So Theorem 19 can be applied to $`\tilde z`$ as it stands, and $`|I(z(t))-I(z(0))|_E=|I(\tilde z(t))-I(\tilde z(0))|_E\le\delta`$. The rest is as in 61.2. $`\square`$

### 4.2 The bound in $`H^p`$ without the integrals of the hierarchy

Let $`L_0u=(-u_{-n})_n`$, an isometry from $`H^s`$ onto $`𝔥^s`$ for every $`s`$, and $`A=𝒵-L_0`$. For every integer $`s\ge1`$ the map $`A`$ is real analytic from $`H^s`$ to $`𝔥^{s+1}`$ (arXiv:1505.04455v1, Theorem 1.1; arXiv:1607.04454v1, Theorem 1.1 (B5)). We use $`s=p-1`$.

**Claim.** *Let $`R,T_0>0`$, and let $`𝒯_R`$ and $`M`$ be as in 61.4. There are $`\delta_1\in(0,1]`$ and $`R''`$, which depend only on $`p,g,R,T_0`$, such that the following is true. Let $`0<\varepsilon\le1`$, $`T\le T_0/\varepsilon`$, and let $`u\in C([0,T],H^p)`$ be a solution of (59.7) with $`\|u(0)\|_p\le R`$ and $`\mathrm{dist}_{H^{p-1}}(u(t),𝒯_R)\le\delta_1`$ for $`0\le t\le T`$. Then $`\|u(t)\|_p\le R''`$ for $`0\le t\le T`$.*

*Proof.* $`A`$ and $`dA`$ are continuous, so they are bounded near every point of the compact set $`𝒯_R\subset H^{p-1}`$. Hence there are $`\delta_1\in(0,1]`$ and $`C_1`$ such that $`|A(u)|_p\le C_1`$ and $`\|dA(u)\|_{H^{p-1}\to𝔥^p}\le C_1`$ if $`\mathrm{dist}_{H^{p-1}}(u,𝒯_R)\le\delta_1`$. For such $`u`$ we have $`\|u\|_{p-1}\le M`$. Let $`z=𝒵(u)`$ and $`v=-ig(x,|u|^2)u`$. By Lemma 61.1(iii) $`\|v\|_p\le C(1+\|u\|_p)`$ and $`\|v\|_{p-1}\le C`$, with $`C=C(M)`$. Moreover $`\|u\|_p=|z-A(u)|_p\le|z|_p+C_1`$. So $`X=d𝒵(u)[v]=L_0v+dA(u)[v]`$ satisfies
```math
|X|_p\le\|v\|_p+C_1\|v\|_{p-1}\le C_3(1+|z|_p).
```
Along the solution $`z\in C([0,T],𝔥^p)`$ by (S1), and $`z_n'=-i\omega_nz_n+\varepsilon X_n`$ by 61.2. So $`\frac d{dt}|z_n|^2=2\varepsilon\,\mathrm{Re}(\bar z_nX_n)`$. We multiply by $`\langle n\rangle^{2p}`$, take the sum over $`|n|\le N`$, integrate, and let $`N\to\infty`$:
```math
|z(t)|_p^2\le|z(0)|_p^2+2\varepsilon C_3\int_0^t|z|_p(1+|z|_p)\,ds\le|z(0)|_p^2+3\varepsilon C_3\int_0^t(1+|z|_p^2)\,ds .
```
Since $`|z(0)|_p\le R+C_1`$, Gronwall's lemma gives $`1+|z(t)|_p^2\le(1+(R+C_1)^2)e^{3C_3T_0}`$. So
```math
\|u(t)\|_p\le R'':=(1+(R+C_1)^2)^{1/2}e^{3C_3T_0/2}+C_1 .\qquad\square
```

### 4.3 Theorem 24 from 4.2

Let $`\varepsilon_0\le1`$ be a number for which Theorem 23 holds with $`\rho=R''`$, $`T_0`$ and $`\min(\delta,\delta_1/2)`$. The constants are chosen in the order $`R`$, $`𝒯_R`$, $`(\delta_1,C_1)`$, $`C_3`$, $`R''`$, $`\varepsilon_0`$. Let $`t_1`$ be the supremum of the $`t<T^*`$, $`t\le T_0/\varepsilon`$, with $`\mathrm{dist}_{H^{p-1}}(u(s),𝒯_R)\le\delta_1`$ for $`0\le s\le t`$. We have $`t_1>0`$, because the distance is $`0`$ for $`s=0`$. For $`T<t_1`$ the claim in 4.2 gives $`\|u\|_p\le R''`$ on $`[0,T]`$. So Theorem 23 gives (59.5), and the distance is $`\le\delta_1/2`$ for $`t<t_1`$. As in 61.4, $`t_1=T^*`$ is impossible by the criterion in $`H^1`$, and $`t_1<T_0/\varepsilon`$ is impossible by continuity. $`\square`$

## 5. Attempts to break the statements

### 5.1 Simple perturbations

1. *Trivial perturbations.* $`g=`$ const gives $`F=c\int|u|^2`$, and the actions are constant. $`g(x,s)=s`$ gives again a cubic equation: $`v=(1+\varepsilon/2)^{1/2}u`$ solves (59.1), so $`I_n(v)`$ is constant, and the $`I_n(u)`$ change by $`O(\varepsilon)`$ for all times. Both agree with the theorems.
2. *The resonance $`n,-n`$.* A potential $`V`$ couples the modes $`n`$ and $`-n`$ by its Fourier coefficient with the number $`2n`$. For the free equation this would change the actions by a fixed amount within the time $`C/\varepsilon`$. For the cubic equation the frequencies differ by about $`-2(I_n-I_{-n})`$. By a heuristic count, this limits the change to the order $`\sqrt\varepsilon`$ if the actions are much larger than $`\varepsilon`$. If the actions are of the order $`\varepsilon`$, the change is at most of this order. The weighted actions with large $`|n|`$ are small in a ball of $`H^p`$. So I see no contradiction to the uniformity. Test B in Section 6 is about this case.
3. *Focusing sign of $`g`$.* $`g(x,s)=-s^2`$ is allowed. In 61.4 a blow-up before the time $`T_0/\varepsilon`$ is excluded for $`\varepsilon\le\varepsilon_0(R)`$, because $`\|u\|_{p-1}`$ stays bounded.

### 5.2 The existence of the solution in Theorem 23 is a real hypothesis (example for W5)

**Example.** *Let $`p\ge2`$ be an integer and $`\varepsilon>0`$. There are a functional $`F`$ as in Theorem 23 and a smooth $`u_0`$ such that for no $`T>0`$ equation (59.4) has a solution in $`H^p`$ on $`[0,T]`$ with $`u(0)=u_0`$.*

*Proof.* For $`z\in𝔥^{p-1}`$ with $`z_0,z_1\ne0`$ let $`e_j=z_j/|z_j|`$ and
```math
𝖯(z)=\chi(|z_0|^2,|z_1|^2)\;2\mathrm{Re}\,\sum_{n\ge2}\phi_n\,\bar z_n\,e_1^{\,n^2}e_0^{\,1-n^2},\qquad\phi_n=n^{-p-1/2}.
```
Here $`\chi`$ is smooth with compact support, $`\chi=1`$ if both arguments lie in $`[\frac12,2]`$, and $`\chi=0`$ if one of them is $`\le\frac14`$. For $`z_0z_1=0`$ let $`𝖯=0`$. The derivatives with respect to $`\bar z_n`$, $`n\ge2`$, are $`\chi\phi_ne_1^{n^2}e_0^{1-n^2}`$, and $`\sum n^{2p-2}\phi_n^2<\infty`$. The derivatives with respect to $`\bar z_0`$ and $`\bar z_1`$ are bounded by $`C\sum n^2\phi_n|z_n|\le C(\sum n^2\phi_n^2)^{1/2}|z|_1`$. The sums converge uniformly on bounded sets. So $`𝖯`$ is of class $`C^1`$ on $`𝔥^{p-1}`$, and its gradient is a continuous map from $`𝔥^{p-1}`$ to $`𝔥^{p-1}`$. $`𝖯(e^{i\theta}z)=𝖯(z)`$, because $`-1+n^2+(1-n^2)=0`$. The derivative of $`H_S^*(I)`$, $`I_n=|z_n|^2`$, with respect to $`\bar z_n`$ is $`\omega_n^*(I)z_n`$ with $`\omega^*=\nabla H_S^*`$, and $`\omega^*`$ is continuous from $`\ell^1_+`$ to $`\ell^2`$ (see 59.2). Let
```math
F(u)=\varepsilon^{-1}\big(𝖯(𝒵(u))-H_S^*(I(u))\big).
```
By (S2) $`-i\,\partial_{\bar u}F(u)=d𝒵(u)^{-1}[Y]`$, where $`Y_n`$ is $`-i`$ times the derivative of $`F\circ𝒵^{-1}`$ with respect to $`\bar z_n`$. So $`\partial_{\bar u}F`$ is continuous from $`H^{p-1}`$ to $`H^{p-1}`$ by (S1), and $`F`$ satisfies all hypotheses of Theorem 23.

By (59.2) $`H_S+\varepsilon F=\sum(2\pi n)^2I_n+2(\sum I_n)^2+𝖯`$ in the coordinates $`z`$. Let $`z(0)=𝒵(u_0)`$ with $`z_0=z_1=1`$ and $`z_n=0`$ for the other $`n`$. By (S1) $`u_0`$ is smooth. Suppose that $`u`$ is a solution in $`H^p`$ on $`[0,T]`$, and let $`S=\sum I_n`$, which is constant. As in 61.2 the coordinates of $`z(t)=𝒵(u(t))`$ satisfy the equations of this Hamiltonian. As long as $`|z_0|^2`$ and $`|z_1|^2`$ lie in $`(\frac12,2)`$, $`𝖯`$ depends on $`z_0`$ and $`z_1`$ only through their arguments $`\theta_0`$, $`\theta_1`$. So $`\theta_0'=-4S`$ and $`\theta_1'=-(4\pi^2+4S)`$, and $`e_1^{n^2}e_0^{1-n^2}=e^{-i((2\pi n)^2+4S)t}`$. For $`n\ge2`$ the function $`w_n=e^{i((2\pi n)^2+4S)t}z_n`$ then satisfies $`w_n'=-i\phi_n`$, $`w_n(0)=0`$. So $`|z_n(t)|=\phi_nt`$ for small $`t`$, and $`\sum n^{2p}|z_n(t)|^2=t^2\sum n^{-1}=\infty`$. This contradicts $`u(t)\in H^p`$. $`\square`$

This $`F`$ depends on $`\varepsilon`$. For the sentence in 59.3 that is enough.

## 6. Tests with programs (no proofs)

All programs and outputs are in the folder `checks/part-10C-audit-2`.

* **`hierarchy_exact.py`** (integer arithmetic), $`p=1,\dots,6`$. With the recursion of [M1], Appendix B, $`J_p`$ is an integral of (59.1) (tested exactly), homogeneous of degree $`2p+2`$, with equal degrees in $`u`$ and $`\bar u`$ and with the coefficient $`1`$ of $`|\partial_x^pu|^2`$. The orders in $`P`$ are $`\le p-1`$. For $`p\ge2`$ no monomial has more than two factors of order $`p-1`$. For example, $`J_1=H_S`$ and $`J_2=\int(|u_{xx}|^2+u^2\bar u_x^2+8|u|^2|u_x|^2+\bar u^2u_x^2+2|u|^6)\,dx`$.
* **`energy_bound.py`**, $`p=2,3`$. For 400 random functions with $`\|u\|_{p-1}\le2`$ the quotient $`|dJ_p(u)[-igu]|/(1+\|u\|_p^2)`$ does not grow with $`\|u\|_p`$.
* **`sim_split4.cpp`**, an own integrator of fourth order with an own computation of the actions from $`\Delta`$. Check: $`\sum_{|n|\le8}I_n=13.37999985`$ against $`\int|u|^2=13.38`$, and $`|I_n(u)-I_{-n}(\bar u)|\le4\cdot10^{-14}`$. For $`\varepsilon=0`$ the actions stay constant to four decimals up to the times $`200`$ (test A) and $`800`$ (test B). The table shows the largest change of an action, $`|n|\le3`$, up to the time $`2/\varepsilon`$, for 32 initial values and 60 sampling times:

| Test | $`g(x,s)`$ | initial values | $`\varepsilon`$ | largest change |
|---|---|---|---|---|
| A | $`8\cos2\pi x`$ | the author's family, $`33\le b\le39`$ | $`0.08,\ 0.04,\ 0.02,\ 0.01`$ | $`4.56,\ 3.40,\ 2.13,\ 1.57`$ |
| B | $`4\cos4\pi x`$ | modes $`\pm1`$, $`\int\lvert u\rvert^2=2`$ | $`0.04,\ 0.02,\ 0.01,\ 0.005,\ 0.0025`$ | $`0.755,\ 0.520,\ 0.360,\ 0.205,\ 0.125`$ |
| C | $`3\cos(4\pi x)s+2\sin2\pi x-s^2`$ | as in B, with small modes $`0`$ and $`2`$ | $`0.04,\ 0.02,\ 0.01,\ 0.005,\ 0.0025`$ | $`1.000,\ 0.680,\ 0.446,\ 0.329,\ 0.206`$ |

  The changes decrease roughly like $`\sqrt\varepsilon`$. In test A the mean frequency difference of the two large modes vanishes near $`b=37`$, as 62.2 says.
* **`author_program_finer_grid-output.txt`**: the author's program with 32 values $`33\le b\le39`$ (see O4). For $`\varepsilon=0.04`$ it gives $`3.32`$ with 40 sampling times. My program gives $`3.40`$ with 60 and $`3.45`$ with 900 sampling times at the same $`b`$ (`sim_fine_sampling-output.txt`). So the difference is due to the sampling.
* **`example_no_solution.py`**: the formula $`|z_n(t)|=\phi_nt`$ of 5.2, with modes up to $`7`$.
* **`fourier_moduli.py`** (for W3): $`\varepsilon=0`$, $`a_0=a_{-1}=1`$, $`a_1=e^{0.8i}`$. The formula for the derivative is confirmed, and $`|u_0(t)|^2`$ changes by $`0.16`$ for $`0\le t\le2`$.

## 7. Literature

*Question:* is there an earlier theorem on the stability of all actions of the defocusing cubic NLS on the circle, for all data in a ball, up to times longer than $`1/\varepsilon`$?

*Answer:* I found none. A search cannot prove that there is none.

*Searched:*

* the arXiv interface, 58 queries: combinations of Schrödinger, NLS, dNLS and defocusing with actions, action variables, perturbation, averaging, adiabatic invariants, Nekhoroshev, Birkhoff coordinates, finite gap, integrable, convexity, long time, Whitham, small potential and Gibbs measure, and the authors Kappeler, Kuksin, Huang, Bambusi, Montalto, Maiocchi, Deift and Zhou. (The queries of the first round with the spelling "Schrodinger" had almost no hits. The important ones were repeated with "Schrödinger".)
* OpenAlex (11 queries), zbMATH Open (11 queries, 5 of them without hits), Crossref (3 queries), and three general web searches.

*The nearest results, and why they are different:*

* *KAM theorems* for (59.1) with a small Hamiltonian perturbation: B. Grébert and T. Kappeler (J. Nonlinear Math. Phys. 8 (2001), Supplement, 133–138), T. Kappeler and Z. Liang (2012, see O5), M. Berti, T. Kappeler and R. Montalto (arXiv:1603.09252v1). They are about the persistence of many finite-dimensional tori, not about all data. Long time stability near KAM tori: X. He, J. Shi and X. Yuan (arXiv:2112.03464v1), S. Hu, H. Xue and X. Yuan (arXiv:2401.11639v1, derivative NLS).
* *Data of large probability:* D. Bambusi, A. Maiocchi and L. Turri (arXiv:1805.10072v1), see O5.
* *Averaging with a linear unperturbed equation, times of the order $`1/\varepsilon`$:* G. Huang (arXiv:1312.0759v1), G. Huang, S. Kuksin and A. Maiocchi (arXiv:1411.2143v4).
* *Small solutions:* D. Bambusi (Math. Z. 230 (1999)), J. Pöschel (Nonlinearity 12 (1999)), J. Bourgain (J. Anal. Math. 80 (2000)), J. Bernier, E. Faou and B. Grébert (arXiv:1812.11414v1), B. Yu and Y. Li (arXiv:2512.16299v3, arXiv:2610.29307v1), and others.
* *KdV:* G. Huang (arXiv:2610.34601v3), data near compact families of finite-gap tori, up to $`T_0/\varepsilon`$. T. Kappeler and R. Montalto (arXiv:2009.02721v2), a large class of finite-gap solutions, times of the order $`\varepsilon^{-2}`$; they write: "To the best of our knowledge, this is the first stability result of such type for periodic multi-solitons of large size of an integrable PDE." G. Huang and S. Kuksin (arXiv:1309.1597v2), Section 4.6, on convexity and stability for the perturbed KdV equation: "But at the moment of writing no exact statement is available." (Part 6, 33.3, quotes this section and its Problem 4.18.)
* *Convexity for the NLS:* J. C. Molnar (dissertation 2016, https://doi.org/10.5167/uzh-126931, introduction) writes: "It is expected that convexity properties of the Hamiltonian will also play an important role for developing a corresponding theory for perturbations of infinite dimensional integrable systems." This suggests that no such theorem was known then.
* *The line instead of the circle:* P. Deift and X. Zhou (Acta Math. 188 (2002), 163–262) describe the behaviour for long times with the perturbation $`\varepsilon|q|^\ell q`$, $`\varepsilon>0`$, $`\ell>2`$. On the circle there is no dispersive decay.

If nothing else is said, I have read the abstracts of these papers. For Bambusi (1999), Pöschel (1999), Bourgain (2000) and Deift–Zhou (2002) I have read only the review or the summary in zbMATH Open.

## 8. Sources, with the places which I have read

* [M1] J.-C. Molnar, *New estimates of the nonlinear Fourier transform for the defocusing NLS equation*, arXiv:1403.1369v2 (6 October 2015): formula (2), Theorem 4, Corollary 22, Appendix B.
* T. Kappeler, R. Montalto, *Canonical coordinates with tame estimates for the defocusing NLS equation on the circle*, arXiv:1607.04454v1 (15 July 2016): Theorem 1.1.
* T. Kappeler, B. Schaad, P. Topalov, *Scattering-like phenomena of the periodic defocusing NLS equation*, arXiv:1505.07394v1 (27 May 2015): Theorem 2.1.
* T. Kappeler, B. Schaad, P. Topalov, *Semi-linearity of the non-linear Fourier transform of the defocusing NLS equation*, arXiv:1505.04455v1 (17 May 2015): Section 1 with Theorem 1.1.
* M. Berti, T. Kappeler, R. Montalto, *Large KAM tori for perturbations of the dNLS equation*, arXiv:1603.09252v1 (30 March 2016): abstract, introduction, Theorem 1.1.
* G. Huang, S. Kuksin, *KdV equation under periodic boundary conditions and its perturbations*, arXiv:1309.1597v2 (23 October 2013): introduction, Section 4.6.
* Abstracts: arXiv:1805.10072v1 (25 May 2018), arXiv:1812.11414v1 (29 December 2018), arXiv:2009.02721v2 (29 March 2021), arXiv:2112.03464v1 (7 December 2021), arXiv:2401.11639v1 (22 January 2024), arXiv:2512.16299v3 (8 July 2026), arXiv:2610.29307v1 (21 October 2026), arXiv:2610.34601v3 (17 December 2026), arXiv:1411.2143v4 (11 December 2015), arXiv:1312.0759v1 (3 December 2013).

## 9. Not checked

* Theorem 22, Section 60, and 62.2 to 62.4: read once, no objection; they are not my part. (S1) to (S4) are taken from the sources.
* The proofs of Theorem 13 in Part 6 and of Theorem 16 in Part 8. I compared only the statements.
* The compilation of the sheet and the number of its pages (Section 6 of the sheet text). I had no LaTeX system.
* The rate $`\sqrt\varepsilon`$ in 62.1, item 1. The text says that it is heuristic and not proved.
* The book of B. Grébert and T. Kappeler, *The defocusing NLS equation and its normal form*. It is not openly available, and I have not read it.
