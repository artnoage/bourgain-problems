*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-SMOOTH-DATA.md` = [S]: Sections S.1, S.2 and S.3, and Section S.4 for Sections 2 to 6 of [K]; the other parts are the subject of the reports `AUDIT-SMOOTH-DATA-B.md` and `AUDIT-SMOOTH-DATA-C.md`. [K], [P] and [Q] are the audited versions of `../p130/NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md` (one file at that time), of `NOTE-INVARIANT-MEASURE.md` and of `../p130/ADDENDUM-NLS-CIRCLE-FOURIER-MULTIPLIERS.md`; they are taken as given. The remarks R1 to R4 are carried out in the published version; the shorter proof of Lemma S.3 (R5, Section 4.4) is not repeated there, only named. The programs are in `checks/smooth-data-a`. sha256 of the original report: 1200c602c7c3c71bac25cb279b6fa5ae1467ed47c26252ba5756b23eea8bfab1.*

# Audit A of `NOTE-SMOOTH-DATA.md`: Sections S.1 to S.3, and Section S.4 for Sections 2 to 6 of [K]

"Infinitely differentiable data for the nonlinear Schrödinger equation on the circle: invariant tori of full dimension and an invariant measure on $`C^\infty(𝕋)`$" = [S].

## 1. Result

**Part A as a whole (S.1, S.2, S.3, and S.4 for Sections 2–6 of [K]): VALID.**

I found no gap and no error. The proofs of Sections 2–6, 13.1 and 13.2 of [K] go through with the new variances, and the list of changes in [S] is complete for these sections. There are five optional remarks on the wording (Section 3 below); none of them concerns the truth of a statement or a missing idea.

*What this verdict covers.* [K], [P], [Q] are taken as given where nothing changes. Sections 7–10 of [K] and S.5, S.6 belong to the other auditors. So "VALID" for Theorem S1 means here: the reduction to (R′), and all changes up to the end of Section 6, are right.

*What I did.* The SHA-256 hashes of the four files are those of the versions which I was asked to read. I read S.1–S.4 and Sections 2–6, 13.1–13.3 of [K] completely (S.1–S.4, Sections 4, 5, 6 and 13 several times), and [P, Section 4.1]. All estimates of my part were re-derived by hand. For Lemma S.3 (the most critical new step), for part (A) of Lemma S.2 and for (4.9) in the new Lemma 5.3 I give second derivations. I have not looked at any other report. Numerical tests (Section 7) are evidence, not proof.

## 2. Verdicts

| Statement | Verdict |
|---|---|
| Class of functions $`ℒ`$, (S.1)–(S.3), $`M_\infty`$, $`ℋ`$, almost sure smoothness | VALID |
| Examples 1, 2 (with $`ℒ'`$, $`ℒ''`$, and slowly growing slopes), 3 | VALID |
| The support of $`\rho_A`$ is $`C^\infty(𝕋)`$ | VALID |
| Consequences stated after Theorem S1 (dense orbit, compact torus, almost periodic, bounded norms, $`u\in C^\infty(ℝ\times𝕋)`$) | VALID |
| Comments 1, 4, 6 as far as they concern Theorem S1; Comment 3 (given Theorem S2(b)); Comment 5 | VALID |
| (S.5)–(S.8) | VALID |
| Lemma S.1 (a), (b), (c) | VALID (each) |
| (S.10), (S.11), Lemma 13.1 with the new $`\bar a_n`$ | VALID |
| (R′) implies Theorem S1 (i) and (ii), with $`A=2^{-l}`$, the density at $`A=0`$, the disc, measurability | VALID |
| Lemma S.3 | VALID |
| Lemma S.2 (part (A), part (B), $`\theta_*`$, the flows stay in $`𝔻^{(6)}`$) | VALID |
| Sections 2, 3, 4 of [K] do not change; (S.13) | VALID |
| Sections 5.1, 5.2: (13.6), (5.3), (5.5), $`𝒜_0=\emptyset`$, $`𝒜_n\subset\Lambda_n^{\rm c}\subset\Lambda_n`$ | VALID |
| Section 5.3: $`a_j^\pm`$, (5.6), (5.7), (5.8), Lemma 5.1 | VALID |
| Lemma 5.2 | VALID |
| New Lemma 5.3 with (S.14) | VALID |
| (5.11), (5.12), Lemma 5.4, Lemma 5.5 (a), (b), (c) | VALID |
| Lemma 6.2, (6.8), Lemma 6.3 (a), (b), (c), (6.11) | VALID |
| Section 6.5 with (13.7), hence Proposition 6.1 for the new variances | VALID |
| Completeness of the list of changes for Sections 2–6, 13.1, 13.2 | VALID |
| Theorem S1, as far as it depends on part A (Sections 7–10 of [K] not checked here) | VALID |
| **Part A as a whole** | **VALID** |

## 3. Findings

No finding affects a statement. The following remarks are optional.

| | Place | Remark | Seriousness | Suggested text |
|---|---|---|---|---|
| R1 | S.1, before (S.2) | (S.5) with $`w'=1`$ and (S.8) use $`ℒ(t)=\int_0^tℒ'`$. A convex function on $`[0,\infty)`$ could jump at $`0`$; here it does not. | cosmetic | "$`ℒ`$ is continuous at $`0`$, since $`0\leℒ(t)\le tℒ(1)`$ for $`t\le1`$; so $`ℒ(t)=\int_0^tℒ'(t')dt'`$." |
| R2 | S.4, new Lemma 5.3, last display | The last inequality absorbs $`\frac1{50}\langle j'\rangle^{-q}`$ silently. | cosmetic | "because $`\frac1{50}\langle j'\rangle^{-q}\ge\frac1{50}2^{-2\cdot10^{-7}m_n}\ge2^{-gm_n}`$ for $`m_0`$ large" |
| R3 | S.3, proof of Lemma S.2 (A) | Two small steps are left to the reader. | cosmetic | "The at most $`r-1`$ positions of $`𝔠`$ are contained in $`C^r`$." And for bad $`\lambda`$: "the unused part of the exponent of each $`\langle𝔬_i\rangle`$ is $`-\frac18M_0+0.05\le-1`$, and $`\langle𝔬_i\rangle^{-1}\le2\langle n\rangle^{-1}`$." |
| R4 | S.4, sentence after the new Lemma 5.3 | $`(𝖬_n/\delta_n)^{s𝖬_n}`$ is not literally one of the factors in (5.2), since its exponent grows with $`n`$. Section 6.5 in [S] treats it correctly. | cosmetic | "by Lemma S.1(a) it is at most $`\Upsilon_n^s`$, and it is treated like the factors in (5.2)" |
| R5 | S.3, Lemma S.3 | There is a shorter proof, with $`C^{r-2}`$ and without powers of $`\log r`$. | none | see 4.4 |

## 4. Re-derivation

### 4.1 Section S.1

*The flow.* The statements on $`ℬ`$, $`𝒳`$, $`\Phi_t`$ are those of [P, Section 4.1], quoted correctly; they do not contain the variances.

*(S.1), (S.3).* $`ℒ'`$ is nondecreasing, so $`M_\infty`$ exists. If $`2\sigma+1<M'<M_\infty`$, then $`ℒ'\ge M'`$ on some $`[t_1,\infty)`$ and $`ℒ(t)\ge M't-M't_1`$ for all $`t\ge0`$ (for $`t\le t_1`$ because $`ℒ\ge0`$). Hence $`\sum\langle n\rangle^{2\sigma}\bar a_n\le Ae^{M't_1}\sum\langle n\rangle^{2\sigma-M'}<\infty`$. A sequence $`\sigma_i\uparrow\frac{M_\infty-1}2`$ suffices for $`\varphi\inℋ`$ almost surely.

*Example 2.* With $`x=\log(e^t+16)`$, $`y=\log x`$, $`\xi=x'`$: $`ℒ=t(M_0+\log y)`$, $`ℒ'=M_0+\log y+\frac{t\xi}{xy}`$. As $`\xi'=\xi(1-\xi)`$ and $`(xy)'=\xi(y+1)`$, $`ℒ''=\frac\xi{xy}\bigl[2+t(1-\xi)-\frac{t\xi(y+1)}{xy}\bigr]`$. Since $`t\xi\le x`$, the last term is at most $`1+\frac1y\le2`$; here $`y\ge\log\log17=1.041\ldots`$. So $`ℒ''\ge0`$ and $`M_0\leℒ'\le M_0+1+\log y`$, which gives (S.1) for every $`\alpha_*>0`$. For the functions with $`\eta`$: $`ℒ'=M_0+\eta\le(M_0+1)(1+t)^{1/2}`$ is nondecreasing. Example 3 is clear.

*Support.* The norms of $`C^\infty(𝕋)`$ are increasing in $`\sigma`$, so one norm suffices for a neighbourhood. Trigonometric polynomials are dense; the tail event has a positive probability for large $`N`$ by Markov's inequality and (S.3), the finite part has a positive density, and the two are independent.

*After Theorem S1.* $`(1+5A^{1/2})^{1/2}\le1+3A^{1/2}`$. The rest follows from Kronecker's theorem with (1.3), from the continuity of $`𝒦`$ on a compact space, and from the equation.

*Comments.* Comment 3 is the law of large numbers for $`|\gamma_n|^2`$. Comment 5 is right, and its list of the uses of $`\alpha_*<1`$ agrees with mine for Sections S.2–S.4. Comment 4 for Theorem S1: $`s'_n=s_nb_n/\bar a_n`$ changes only the constants in (13.2); the proof of Lemma 13.1 uses independence, not identical distribution. Comment 6 for Theorem S1: replace $`ℒ'`$ by $`M_0`$ on $`[0,t_0]`$ and leave it unchanged on $`[t_0,\infty)`$; the result is convex and satisfies (S.1), and it differs from $`ℒ`$ by a bounded function. So Comment 4 applies.

### 4.2 Section S.2

*(S.5)–(S.8).* (S.5): integrate (S.1). (S.6): $`\bar a_j\ge2^{-x}A\iffℒ(\log\langle j\rangle)\le x\log2`$, and $`ℒ`$ is strictly increasing; so $`\bar a_j<2^{-x}A\iff\langle j\rangle>2^{\Gamma(x)}`$. $`\Gamma`$ is the inverse of a convex increasing function with $`ℒ(0)=0`$, hence concave and increasing with $`\Gamma(0)=0`$, hence subadditive. (S.8): $`ℒ(t)\le C_*t(1+t)^{\alpha_*}\le C_*(1+t)^{1+\alpha_*}`$.

*Lemma S.1 (a).*
- First inequality: $`\Gamma(x)\le x/M_0`$.
- Second: $`n\le1001\log m_n`$, so $`2^n\le m_n^{694}`$, and $`K_{n+1}\ge\exp\bigl(\frac12(m_{n+1}\log2/C_*)^{1/2}-\frac12\bigr)`$ is larger than $`2^7m_{n+1}^{695}`$ for $`m_0\ge m_*(C_*)`$.
- Third: $`𝖬_n\log_2(𝖬_n/\delta_n)\le C(1+m_n)^{\alpha_*}(1+\log m_n)\le10^{-5}m_n`$ for $`m_0\ge m_*(C_*,\alpha_*)`$, also for $`n=0`$. Here $`\alpha_*<1`$ is needed, and the threshold tends to infinity for $`\alpha_*\to1`$. It depends on $`C_*,\alpha_*`$ only.

*(b).* Let $`y=\max(0,0.99(m_n-m_0)-3)`$. By (5.1) and (S.6) $`𝗐_n\ge2^{\Gamma(y)}`$ in all cases. $`\frac12m_{n+1}\le0.5005m_n+0.5\le y+m_0+4`$: for $`y>0`$ the right side is $`0.99m_n+0.01m_0+1`$; for $`y=0`$ $`m_n\le m_0+3.1`$. By (S.7) $`\frac12\Gamma(m_{n+1})\le\Gamma(y)+(m_0+4)/M_0`$. Finally $`A^{-\kappa/2}\ge2^{0.99m_0/50}`$.

*(c).* $`\Gamma(y)<\frac12\Gamma(m_{n+1})+5`$. If $`y\ge\frac34m_{n+1}`$, then $`\Gamma(m_{n+1})<20`$ and $`K_{n+1}<2^{10}`$. Otherwise $`0.23925m_n<0.99m_0+3.75`$, so $`m_n\le4.138m_0+15.7`$, $`m_{n+1}\le4.3m_0+18`$, $`K_{n+1}\le2^{(2.2m_0+9)/M_0}`$. Both bounds are $`\le A^{-\kappa/2}`$.

### 4.3 The mixture and the passage to Theorem S1

- (13.1)–(13.3), the first two properties in (13.4), and $`\tau_n\le A^{1/3}\langle n\rangle^{-0.4}`$ do not contain $`\bar a_n`$. (S.10) follows from $`𝐄s_n\le2`$ and (S.3); up to Section 6 it is not used. (S.11) is the first property in (13.4) together with $`\bar a_n\le A\langle n\rangle^{-M_0}`$. No other property of $`s`$ is needed in my part.
- Measurability: $`\bigcap_\sigma C(𝕋^{ℤ},H^\sigma)`$ over a sequence of $`\sigma`$ is a separable complete metric space. The conditions are closed except for countable intersections of open sets, as in [K]. So the set of good pairs $`(A,u(0))`$ is analytic, and Fubini's theorem may be used for the completed measures.
- (ii): $`A^{\epsilon/2}+A^{0.0015}\le A^{10^{-6}}`$ for small $`A`$; Borel–Cantelli for $`A=2^{-l}`$; the density at $`A=0`$ as in [K], for a fixed $`ℒ`$, where $`\bar a_n`$ is $`A`$ times a constant. For the disc $`S=1`$, and (13.2) holds.
- (i): for $`s_n=1`$ one has $`\tau_n\le CA^{1/2}/\langle n\rangle`$, so (13.4) and (S.10) hold for small $`A`$, and $`A^{0.0015}\le A^{1/1000}`$.

### 4.4 Lemma S.3

*The proof in [S]* is right. If $`w\le w'`$, nothing is to be shown. If $`w>w'`$, then $`w=|n|`$, $`c\ne0`$, $`w-w'\le(r-2)\max|o_i|`$ and $`w\le(r-1)w'`$. Case $`o\le w^{1/2}`$, $`w'\ge\frac12w`$: $`E\le2C_*r(1+\log w)w^{-1/2}\le Cr`$. Case $`o\le w^{1/2}`$, $`w'<\frac12w`$: $`w<4r^2`$. Case $`o>w^{1/2}`$: Young's inequality with the exponents $`1/\alpha_*`$, $`1/(1-\alpha_*)`$ and the small factor $`M_0/(8C_*)`$ gives $`\frac{M_0}8+\frac{M_0}4\log o+C(\log r)^{1/(1-\alpha_*)}`$. This is (S.12), and $`\frac12\cdot\frac{M_0}4=\frac{M_0}8`$. Repeated modes, the mode $`0`$ and $`r=4`$ need no special treatment. (In [S] $`𝔠`$ has the largest $`|\text{mode}|`$; in [K] the largest $`\langle\text{mode}\rangle`$. The choice in [S] is what the lemma needs.)

*Second derivation (letter by letter).* **Claim:** there is $`C_1=C_1(C_*,\alpha_*)`$ such that for all real $`a\ge m\ge1`$
```math
ℒ(\log(a+m))-ℒ(\log a)\le C_1+\tfrac{M_0}4\log m.
```
*Proof.* By (S.5) the left side is at most $`C_*(1+\log2a)^{\alpha_*}\frac ma`$. If $`m\le a^{1/2}`$, this is at most $`C_*\sup_{a\ge1}(1+\log2a)a^{-1/2}\le2C_*`$. If $`m>a^{1/2}`$, then $`\log a<2\log m`$, and it is at most $`C_*(2+2\log m)^{\alpha_*}\le C_1+\frac{M_0}4\log m`$, because $`\alpha_*<1`$. ∎

Let $`a_0=\langle c\rangle`$, $`a_k=a_{k-1}+|o_k|`$. If $`o_k\ne0`$, then $`1\le|o_k|\le|c|\le a_{k-1}`$, and the claim applies to the step from $`a_{k-1}`$ to $`a_k`$; if $`o_k=0`$, nothing changes. As $`\langle n\rangle\le a_{r-2}`$ and $`ℒ`$ is increasing,
```math
ℒ(\log\langle n\rangle)-ℒ(\log\langle c\rangle)\le(r-2)C_1+\tfrac{M_0}4\sum_k\log\langle o_k\rangle,
```
which is Lemma S.3 with $`C^{r-2}`$. ∎

*The condition $`\alpha_*<1`$ is really needed.* Let $`ℒ'(t)=C_*(1+t)`$ (that is $`\alpha_*=1`$), $`C_*\ge M_0`$, $`r=4`$, $`o_1=o_2=c`$, $`n=3c`$. Then $`E\ge C_*\log3\cdot\log c`$, while the lemma would allow only $`\frac{M_0}2\log c+C`$. So it fails for large $`c`$.

### 4.5 Lemma S.2

- *Inclusion.* By (S.11) $`6a_n^{1/2}\le3\varpi\langle n\rangle^{-M'/2}`$ with $`\varpi=2A^{(1-\epsilon)/2}`$, $`M'=M_0-0.1`$. So the constants of Lemma 3.6 do not depend on $`ℒ`$.
- *Part (A).* By (2.2) sign and mode of $`𝔠`$ are determined, and the mode is $`\pm n+d`$. The exponent of each $`\langle𝔬_i\rangle`$ is $`-\frac12M'+\frac18M_0=-\frac38M_0+0.05`$; with $`10`$ from $`1\le r^{10}\langle d\rangle^{-10}\prod\langle𝔬_i\rangle^{10}`$ it is $`\le10-\frac14M_0`$. The sum over $`r\ge4`$ with the weights $`r(c\rho)^{2-r}`$ of Lemma 3.6 is a geometric series with the first term $`C\varpi^2`$.
- *Factor $`\langle n\rangle^{-1}`$.* For $`F_j`$: $`\sum_jN_j^{-1}𝟏_{\{\langle n\rangle<2N_j\}}\le4/\langle n\rangle`$. For $`F_{(1)}`$, good $`\lambda`$: $`8/\langle n\rangle`$. For bad $`\lambda`$: $`r=4`$, all four letters are $`\ge\frac12\langle n\rangle`$, and the unused exponent $`-\frac18M_0+0.05`$ of one letter gives $`2/\langle n\rangle`$.
- *Sum.* $`C\varpi^2A^{-1/2}\tau_na_n^{1/2}=4CA^{1/2-\epsilon}\tau_na_n^{1/2}\le A^{1/3}\tau_na_n^{1/2}`$ with $`C=C(f,C_*,\alpha_*)`$.
- *Part (B)* uses only $`|X_{\bar{𝔫}}|\le6a_n^{1/2}`$, the inclusion, and $`\langle n\rangle^{-1}\le A^{-1/2}\tau_n`$ (from the $`1`$ in (13.3)). $`\theta_*`$: $`C\varpi^4\rho^{-2}\le A^{3/2}`$ because $`2(1-\epsilon)>\frac32`$. As $`A^{1/3}\tau_n\le1`$, the flows stay in $`𝔻^{(6)}`$.

*Second derivation of the sum over the other letters.* After Lemma S.3 each $`𝔬_i`$ carries $`3\varpi\langle𝔬_i\rangle^{-\beta}`$, $`\beta=\frac38M_0-0.05\ge11`$. Since $`(\langle\cdot\rangle^{-10}*\langle\cdot\rangle^{-10})(d)\le C\langle d\rangle^{-10}`$, the sum over all $`(𝔬_i)`$ with given $`d`$ is at most $`(C\varpi)^{r-2}\langle d\rangle^{-10}`$, directly by an $`(r-2)`$-fold convolution. For bad $`\lambda`$ use $`\langle𝔬_1\rangle^{-\beta}\le\langle𝔬_1\rangle^{-10}\cdot2/\langle n\rangle`$. The result is the display in [S].

### 4.6 (S.13) and the new Lemma 5.3

*(S.13).* In the proof of Lemma 4.6(b) $`C_R`$ enters only through $`r^{sC_R}`$ and $`C_L`$ only through $`C_L^s`$; this comes from (4.10), which is used once for each monomial. The other constants (from $`\sum_a(e/8)^{sa}`$, $`c_3`$, and the four sets $`e`$) are absolute. The maximum of $`r^{C_R}e^{-\delta r}`$ is $`(C_R/(e\delta))^{C_R}`$, so $`r^{sC_R}\le(C_R/\delta)^{sC_R}e^{s\delta r}`$. For the terms without this factor use $`C_R\ge1\ge\delta`$.

*(4.9), the four cases.*
- $`j`$ close: $`R_j=1\ge R_{j'}`$.
- $`j,j'`$ far: for $`w'\le w`$ the quotient of the $`\bar a`$ is $`\le r^{𝖬_n}`$ and $`u_n(w)\le u_n(w')`$; for $`w'\ge w`$ the two quotients together are $`\le(w'/w)^{q-M_0}\le1`$.
- $`j`$ far, $`j'`$ close: the display in [S], with remark R2. It is also right if the close mode is higher than the far mode.
- $`C_L`$: $`2g+1.986\cdot10^{-5}<2g+3\epsilon`$.

The other assumptions hold: $`R_j\le\frac1{50}2^{-gm_n}\le c_3`$, and $`J_j/𝔲^{\rm a}_{n,j}\in[10,105]`$.

*Second derivation of (4.9).* Put $`\widetilde R_i=a_i/(50u_n(\langle i\rangle))`$ for all $`i\in\Lambda_n`$. (1) $`\widetilde R_{j'}\le A^{-2\epsilon}Y_n^2r^{𝖬_n}\widetilde R_j`$ for all $`j,j'\in\Lambda_n`$ with $`w'\ge w/r`$, as in the far/far case. (2) If $`j'`$ is close, then $`w'\le Y_n^{1/8}`$, $`u_n(w')=2^{-1.2m_n}w'^{-q}`$, and the definition of $`\Lambda_n^{\rm c}`$ says $`\widetilde R_{j'}\ge\frac1{50}2^{-gm_n}`$. So $`R_{j'}\le50\cdot2^{gm_n}\widetilde R_{j'}`$ in all cases, and for far $`j`$ $`R_{j'}\le50\cdot2^{gm_n}A^{-2\epsilon}Y_n^2r^{𝖬_n}R_j`$. This is better than $`C_L`$ in [S].

*Use.* Lemma 5.3 is used in [K] only in Section 6.5, with $`\sigma=\sigma_n-\delta_n`$, $`\delta=\delta_n`$ (and quoted in 13.3); it does not occur in [P] or [Q].

### 4.7 Section 5

| Place | With the new variances | Needed |
|---|---|---|
| (13.6), active modes | $`-0.99-0.99\cdot10^{-5}-1.1\cdot10^{-15}`$ | $`\ge-0.99002`$ |
| (13.6), not active, $`\langle j\rangle\le Y_{n+1}`$ | $`-0.99+0.99\cdot10^{-5}+3.1\cdot10^{-9}`$ | $`\le-0.98999`$ |
| (13.6), all modes | $`-0.99(1-\epsilon)=-0.9899901`$ | $`\le-0.98999`$ |
| (5.3) | $`1.21/(M_0-q-0.1)`$ | $`\le1.3/M_0`$ |
| (5.5) | $`\langle i\rangle^{-M_0+0.1+0.8q}`$ | $`\le\langle i\rangle^{-M_0/2}`$ |
| Lemma 5.5 (a), $`n=0`$ | $`s\cdot1.76976=0.176976`$ | $`>0.1769`$ (margin $`7.6\cdot10^{-5}`$) |
| Lemma 5.5 (b), $`n\ge1`$ | $`0.999\cdot2.96997-1.20021=1.76679`$, so $`0.17667`$ | $`>0.1765`$ (margin $`1.7\cdot10^{-4}`$) |

The margins in Lemma 5.5 are larger than the cost $`10^{-5}`$ of $`\Upsilon_n`$.

- (5.6): $`\frac12(a_j^+-a_j^-)=a_j(\frac14+\frac34\tau_j)\in[\frac14a_j,\frac12a_j]`$, and active modes satisfy $`a_j\ge2\cdot2^{-m_n}`$.
- (5.7), (5.8): $`J_j\in[0.2375a_j,2.1a_j]`$; $`J_j\ge8𝔲_{n,j}`$ for close modes and $`|z_j|^2\le2.1\cdot2^{-gm_n}`$ for far modes by the definition of $`\Lambda_n^{\rm c}`$; $`2.1a_i\le\frac12p_{n,i}`$ for spectators by (5.5).
- Lemma 5.1: a mode which becomes close at $`n+1`$ satisfies $`\langle j\rangle\le Y_{n+1}^{1/8}\le Y_n^{0.4}`$ by (5.3), whatever $`s`$ is. Lemma 5.2: only (5.3), in the form $`r^{8q}\ge2^{2.9999m_l}\ge2^{2.4m_l}`$.
- (5.11), (5.12), Lemma 5.4: only upper bounds for close modes.
- Lemma 5.5: the letters used in (a), (b) belong to modes not active at $`n-1`$ with $`\langle j\rangle\le Y_n`$; this is why (13.6) is formulated for $`\langle j\rangle\le Y_{n+1}`$. Case (3) with a close $`j'`$ gives $`\langle h\rangle\le r2^{1.3x/M_0}`$. In (c) only the units and (5.3) are used.
- *Close modes need not be an interval.* I checked every occurrence of $`\Lambda^{\rm c}`$ in Sections 5 and 6: only the inequality in its definition and (5.3) are used. Also $`\Lambda_n^{\rm c}`$ is nondecreasing in $`n`$ for every sequence $`a_j`$.

### 4.8 Section 6

- *Lemma 6.2.* (a) needs (6.1), the definition of $`\Lambda_{n'}^{\rm c}`$ and the estimate in (5.5). (b) needs only $`|m|\le CA^{1-\epsilon}+𝔲_{n,*}`$.
- *(6.8)* is Lemma S.1(b).
- *Lemma 6.3.* (a) $`\sum_i\min(2^{-m},\langle i\rangle^{-M_0+0.1})\le C2^{-m(1-1/(M_0-0.1))}`$; times $`K_{n+1}\le2^{m/(2M_0)}`$ this is $`\le2^{-(1-2/M_0)m+C}`$ ($`m=m_{n+1}`$). (b) $`D\le C(f)2^{m_n/M_0}`$, and $`\sum_{\rm far}a_j\le C2^{-1.2m_n}`$ from the definition of $`\Lambda_n^{\rm c}`$. (c) is (6.8), with $`𝒜_n=\{\langle j\rangle<𝗐_n\}`$.
- *(6.11).* $`-0.1725+0.10009=-0.07241<-0.0724`$.
- *Section 6.5.* $`-0.0724+2.3\cdot10^{-5}+10^{-6}=-0.072376<-0.0723`$.
- *(13.7).* Far $`l`$: $`A^{-2\epsilon}\langle h\rangle^{2.1}\langle l\rangle^{1.1}(\langle l\rangle/\langle h\rangle)^{M_0}\le A^{-2\epsilon}\langle l\rangle^{3.2}`$; only the lower bound of the slope is used, so it does not matter that $`\langle h\rangle`$ may be much larger than $`Y_n`$. Close $`l`$, and $`2^{-2.4m_n}`$: $`a_h\langle h\rangle^2\le Y_n^{-M_0/2}=2^{-1.5\cdot10^7m_n}`$. Since $`𝔲_n^{\rm a-}`$ is the minimum of these numbers, the second inequality follows, although $`𝔲_n^{\rm a-}`$ may now be smaller than every power of $`Y_n^{-1}`$.
- *The end.* For $`h\in S_n`$: $`|\Delta^{\theta J}_{hl}|\le A^{-2\epsilon}Y_n^4\varepsilon'/(𝔲_h\langle l\rangle)`$, also for $`h=l`$, and $`|\Delta^{\theta\theta}_{hl}|\le A^{-2\epsilon}Y_n^4𝔲_l\varepsilon'/𝔲_h`$. The sums need $`CA^{-2\epsilon}Y_n^5\varepsilon'`$, $`CY_n^4\varepsilon'`$ and $`CY_n^22^{2gm_n}\varepsilon'`$; the bound in [S] covers all three, and its exponent is $`-0.71978<-0.7`$. The estimate of $`\partial_m\theta_h`$ needs $`𝔲_h\le2^{-1.2m_n}`$ for all $`h`$, and [S] says so. Section 6.4 contains no $`a_j`$.

### 4.9 Completeness for Sections 2–6, 13.1, 13.2

I listed by a script, and read, every line of these sections which contains $`M`$, $`a_j`$, $`\bar a_j`$, $`K_n`$, $`𝗐_n`$, a power of $`A`$, or the words close/active. Line numbers refer to the audited version of [K].

| [K] | Use | Treated in [S] |
|---|---|---|
| 2, 3, 4 | only the generic exponent $`M'`$ (3.5, 3.6) and notation | no change needed |
| 5.1 (508–518) | $`m_*(f,M)`$, $`K_n`$, $`C_1(f,M)`$ | S.2 "Numbers"; S.4, 5.1 |
| 5.2 (524–546) | $`𝒜_n`$, $`\Lambda_n^{\rm c}`$, (5.3), $`𝒜_0=\emptyset`$, inclusions, (5.5) | S.4, introduction and 5.2 |
| 5.3 (552–578) | $`a_j^\pm`$, $`𝗆(v)`$, (5.6)–(5.8), $`J_j\ge8𝔲_{n,j}`$, Lemma 5.1 | S.4, introduction and 5.3 |
| 5.4 (587–607) | $`\psi_l=0`$ on close modes, Lemma 5.2, polar units, Lemma 5.3 | S.4 |
| 5.5 (629–670) | (5.11), (5.12), Lemmas 5.4, 5.5, constants $`C(f,M)`$ | S.4, 5.1 and 5.5 |
| 6.1 (705, 711) | $`𝔲^{\rm a}_{n,h}\le\frac1{50}a_h\le\frac4{50}v_h`$, $`m_*(f,M)`$ | S.4, introduction; S.2 |
| 6.2 (729, 731) | $`2.1a_i/p_{n',i}`$, $`\lvert m\rvert\le CA`$ | S.4, Lemma 6.2 |
| 6.3 (741–767) | $`𝗐_n`$, (6.8), $`\sum b_{n+1,i}`$, $`D`$, $`\sum_{\rm far}a_j`$ | S.4, Lemma 6.3; Lemma S.1(b) |
| 6.5 (815, 829, 831) | Lemma 5.3, $`𝔲_h\le2^{-1.2m_n}`$, $`𝔲_l\ge𝔲_h`$ | S.4, 6.5 |
| 13.1 (1215, 1229, 1243, 1245) | $`\bar a_n`$, last property in (13.4), $`A_*(f,M)`$, $`\sigma<\frac{M-1}2`$ | S.3 |
| 13.2 (1251, 1261–1271) | (13.5), $`M'=M-0.1`$, $`r^{M/2}`$ | S.3 |

The exact power $`\langle n\rangle^{-M}`$ (and not only a one-sided bound) enters at four places: $`𝗐_n`$ against $`K_{n+1}`$ in (6.8), the logarithmic derivative $`\ge-M`$ in Lemma 5.3, the quotient $`\bar a_{𝔠}/\bar a_n`$ in 13.2, and the quotient $`𝔲_h/𝔲_l`$ in Section 6.5. [S] treats all four. I found no other place.

## 5. Attempts to break the statements

- $`\alpha_*=1`$: Lemma S.3 becomes false (4.4), and so does the third inequality of Lemma S.1(a). The hypothesis $`\alpha_*<1`$ is stated and used.
- Slopes which jump from $`M_0`$ to the largest admissible value $`C_*(1+t)^{\alpha_*}`$, with the jump at every scale, together with extreme values of $`s`$ in (13.4) (t11); the minimal slope, the maximal slope, and random slopes with jumps (t3, t5, t7): no failure in Lemma S.1, (13.6), (5.3), (5.5), (4.9), (13.7).
- A close mode above a far mode: possible because of $`s`$, harmless (4.6, 4.7).
- $`n=0`$; $`y=0`$ in Lemma S.1(b); $`r=4`$; repeated modes; the mode $`0`$: covered.
- $`ℒ(t)=M_0t`$: all new formulas reduce to those of [K] with $`M=M_0`$.

## 6. General questions

- *Order of the constants.* $`q,\mu,g,\epsilon,\kappa,s,M_0`$ are absolute; then $`f,C_*,\alpha_*`$; then $`C`$ in Lemma S.3 and $`m_*(f,C_*,\alpha_*)`$; then $`A`$; then the sequence $`s`$ and $`N`$. No constant is used before it is chosen. $`𝖬_n`$ and $`K_n`$ enter only through Lemma S.1, and the threshold there depends on $`C_*,\alpha_*`$ only.
- *Forbidden dependence.* None: nothing in my part depends on $`N`$, on $`s`$ beyond (13.4), or on $`ℒ`$ beyond $`C_*,\alpha_*`$.
- *Statements stronger than what is proved; unstated smallness or genericity assumptions.* None found in my part.
- *Quoted theorems* (Kronecker, Fubini for completed measures, Borel–Cantelli, the law of large numbers): the hypotheses are satisfied where they are used.

## 7. Numerical checks (evidence, not proof)

The scripts are in the folder `checks/smooth-data-a`.

| Script | Content | Result |
|---|---|---|
| t1 | 53 inequalities between exponents, exact rational arithmetic | all right |
| t2 | $`ℒ'`$, $`ℒ''`$ in Example 2, high precision, 4000 points | agree to $`8\cdot10^{-62}`$; $`ℒ''>0`$ |
| t3, t3b | Lemma S.1 for 40 functions $`ℒ`$, $`\alpha_*\le0.97`$, real parameters, 1500 generations each | no violation above the threshold |
| t4, t4b | Lemma S.3 and an explicit form of (S.12), 120000 samples | no violation; failure for $`\alpha_*=1`$ confirmed |
| t5 | (4.9) with the constants of [S], and (13.7), 3.24 million pairs | no violation |
| t6 | toy version of Lemma S.2 (A), $`r=4`$, small $`M_0`$ | ratio bounded in $`n`$ up to $`n=1500`$ |
| t7 | (13.6), (5.3), (5.5), inclusions, 202500 points | no violation |
| t8 | an explicit form of (S.12), all configurations with small modes, $`r=4,5`$, scaled numbers | no violation |
| t9 | second derivation of Lemma S.3, 48000 + 16000 samples | no violation |
| t10 | second derivation of (4.9), 5.29 million pairs | no violation |
| t11 | functions with one jump of the slope from $`M_0`$ to $`C_*(1+t)^{\alpha_*}`$, the jump at every scale: Lemma S.1 (3938 inequalities); (13.6), (5.3), (5.5), inclusions, (4.9), (13.7) (2.58 million inequalities) | no violation |

From t3b: for $`C_*=10^{15}`$ the third inequality of Lemma S.1(a) holds from about $`m_0=10^{23},10^{38},10^{68},10^{160},10^{317},10^{797}`$ on for $`\alpha_*=0,\,0.5,\,0.75,\,0.9,\,0.95,\,0.98`$. So the constants are finite for each $`\alpha_*<1`$ and deteriorate for $`\alpha_*\to1`$, as the statement allows.

## 8. Not checked

The changes in Sections 7–10 of [K] (rest of S.4), Theorems S2 and S3 (S.5, S.6), Comment 2 (it concerns Theorem S2), and [K], [P], [Q] themselves.
