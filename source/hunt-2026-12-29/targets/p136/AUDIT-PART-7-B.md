*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of Part 7 of the note (now `NOTE-PART-7.md`), Sections 40.1, 40.3, 40.5 and Theorem 14. Findings C1 and C2 and the remarks R1 to R3 are carried out in the published version of the note. sha256 of the original report: bbcf4be26c946748e99e5f891e6eeaafbd3f8bde3c052b0536b898786e4130c7.*

# Audit 2 of Part 7: Sections 40.1, 40.3 and 40.5 (functional, flow, proof of Theorem 14)

Object: the audited version of Part 7 of the note, 49247 bytes, sha256 `e9fbdf097dabf677d077f3b6baee5dd4b5dd2119b9d7059ea9fd63e6d6fd956c` (checked). Date: 31 December 2026. The auditor is an AI agent. I did not look at reports of other readers. I ran the author's `check7.py` only after my own checks (it passes).

## 1. Verdict

**My part as a whole: VALID WITH MINOR FIXES.** I found no gap, no wrong number, no wrong exponent and no wrong dependence of a constant. The two corrections (C1, C2) concern one missing word and one wrong word in 40.5. No statement changes.

| Item | Verdict |
|---|---|
| 40.1: supports, (40.1), chains, (40.2), (40.3) | VALID |
| **Lemma 40.1** | VALID |
| (40.4) and the properties (F1), (F2) of Theorem 14 | VALID |
| 40.3: $`\omega_n`$, (40.5) | VALID |
| **Lemma 40.3** (a) | VALID |
| **Lemma 40.3** (b), with uniqueness | VALID |
| **Lemma 40.3** (c) | VALID |
| Comment 1 in 39.3 (proof in 40.3) | VALID |
| 40.5: time bounds, exponents $`408s+643`$, $`205`$ | VALID |
| 40.5 (i): (40.15), $`C(s,\kappa)<\infty`$, $`C(s,\kappa)\to0`$ | VALID |
| 40.5 (i): $`u_0^*`$, limit of the initial values | VALID WITH MINOR FIXES (C1) |
| 40.5 (ii), (iii): (40.16), lists of modes and eigenvalues | VALID |
| 40.5 (iv): (40.17), table, sums, limit | VALID WITH MINOR FIXES (C2) |
| **Theorem 14**, given Proposition 40.4 | VALID WITH MINOR FIXES (C1, C2 in the proof; the statement is correct as it stands) |

Taken as given: Proposition 34.1, Proposition 40.4 (I read its proof as a second reader and found no error), and the quoted theorems. Their statements were compared with the sources.

## 2. Findings

**C1 (cosmetic). 40.5 (i), "Limit of the initial values", definition of $`\zeta^*`$.**
*What is wrong.* Only $`(\zeta_n^*)^2`$ is defined, not the sign of $`\zeta_n^*`$. The next inequality $`|\zeta_n(0)-\zeta_n^*|^2\le|\zeta_n(0)^2-(\zeta_n^*)^2|`$ holds for two nonnegative numbers. With a negative root it is false, and $`\zeta(0)\to\zeta^*`$ fails.
*Corrected text.* "Let $`\zeta_n^*\ge0`$ be the numbers with $`\zeta_n^*=0`$ for all $`n`$ which do not belong to one of the sets $`\mathrm{supp}\,D_{2j}`$, $`\mathrm{supp}\,Y_{2j}`$, $`j\ge0`$, and $`(\zeta_n^*)^2=\dots`$"
*Repair complete:* yes.

**C2 (cosmetic). 40.5 (iv), "for small real $`\eta`$".**
*What is wrong.* For a finite gap $`u`$ we have $`\lambda_n=n`$ for all large $`n`$. So $`1+\eta L_u`$ is not invertible for $`\eta=-\frac1n`$, $`n`$ large, and in every neighbourhood of $`0`$ there are negative $`\eta`$ for which the left side is not defined.
*Corrected text.* "for small $`\eta>0`$", and in the next sentence "as asymptotic expansions for $`\eta\downarrow0`$". Nothing else is used.
*Repair complete:* yes. (4.1 below gives (40.17) without the generating function.)

**R1 (optional, for the reader). (40.4) for $`-\frac12<s<0`$.** Here $`\nabla F(u)`$ is a priori only an element of $`H^{-s}`$, and the reader has to believe that "(B2)" covers this case. [BG], Theorem 2.1, states (B2) for all $`s>-\frac12`$, so this is not an error. A reference would help: "For $`-\frac12<s\le0`$ (40.4) follows from $`\{\zeta_n,\zeta_k\}=0`$, $`\{\zeta_n,\bar\zeta_k\}=-i\delta_{nk}`$ and $`\nabla\zeta_n(u)\in H^{s+1}`$ ([GKT], Corollary 4.1 and Proposition 4.1); for $`s>0`$ it is the restriction of the case $`s=0`$." The proof is in 4.2 below.

**R2 (optional, simplification). Lemma 40.1.** The ratio $`n\le72n'`$ is correct and is attained ($`n=72\in\,\mathrm{supp}\,Y_2`$, $`n'=1\in\,\mathrm{supp}\,D_0`$), but it is not needed. By the first sentence of the proof of Lemma 40.3(c) every monomial contains each of its modes at least twice. So its derivative with respect to $`\bar\zeta_n`$ still contains a factor $`\zeta_n`$ or $`\bar\zeta_n`$, and $`|(𝖷_{𝖯}(\zeta))_n|\le C(1+|\zeta|_0)^{78}|\zeta_n|`$. This gives the estimate of the lemma with the exponent $`78`$ and a constant which does not depend on $`r`$, and also $`|\dot\gamma_n|\le C\varepsilon(1+|\zeta|_0)^{78}\gamma_n`$.

**R3 (cosmetic, outside my part). 39.3, comment 2, "So the smallness condition on the high modes cannot be replaced by a bound for Sobolev norms".** For $`N\ge4`$ this does not follow from the solutions of Theorem 14, because there $`\gamma_4=0`$ (the mode $`4=b_0`$ is not in $`E`$), so they do not satisfy $`E_m\le\gamma_n`$ for $`n\le N`$. It follows for every $`N`$ from Proposition 40.4(c), used as in 40.6 with an $`N`$-gap state $`\zeta^{low}`$ and a small fixed $`\kappa`$. Add "(for $`N\ge4`$ see 40.6, with an $`N`$-gap state as $`\zeta^{low}`$)".

## 3. The delicate points

**(a) 40.1.**
* *Chains.* $`c+1=2^\nu(2j+1)`$ is unique, and $`c\mapsto c^+`$ is injective and raises $`j`$ by one. So a cell occurs in its own term and, if $`j\ge1`$, in that of its predecessor, and in no other term.
* *(40.3).* All four monomials of $`R_c`$ have the modulus $`\gamma^{[D_c]}(\gamma^{[Y_c]})^2(\gamma^{[Y_{c^+}]})^2`$, with the factors $`1,1,-\frac12,-\frac12`$. Their phases are $`A_c`$, $`B_c`$, $`A_c+B_c=2y_{c^+}-d_c`$, $`A_c-B_c=d_c-2y_c`$. With $`\cos A+\cos B-\frac12\cos(A+B)-\frac12\cos(A-B)=1-(1-\cos A)(1-\cos B)`$ this is (40.3).
* *Degrees.* $`16+32=48`$, $`2+16=18`$, and $`80`$ for each of the four monomials of $`R_c`$.
* *Lemma 40.1.* Each monomial of degree $`d\in\{18,48,80\}`$ is $`\le|\zeta|_0^{d-2}\max|\zeta_n|^2`$ over the two cells. A cell is used at most twice, so the series converges absolutely on $`h^0`$ (complexified), and the partial sums are bounded on bounded sets. Pointwise limit plus common bound gives holomorphy on complex lines and local boundedness, hence analyticity. A locally bounded map into $`h^r`$ with analytic components is analytic, because finite sequences are dense in the dual space. No uniform convergence is claimed or needed. Exponent and constant are correct ($`79`$ could be $`78`$). The Lipschitz property follows by Cauchy's estimate in the complexified space.
* *Invariance.* $`\sum k_n=\sum nk_n=0`$ for every exponent, so every single term is invariant. (Also $`\sum n^2k_n=\sum n^3k_n=0`$. Therefore $`𝖷_{𝖯}`$ commutes with the linear flow, and the second term of $`\dot z`$ in Lemma 40.3(a) does not depend on $`t`$. The text does not need this.)

**(b) (40.4), (F1), (B2).**
* (B1) says that $`\Phi:H^s_{r,0}\to h^{s+1/2}`$ is a real analytic diffeomorphism for every $`s>-\frac12`$. So $`d\Phi(u)^{-1}=d(\Phi^{-1})(\Phi(u))`$ is a bounded map $`h^{s+1/2}\to H^s`$ which depends analytically on $`u\in H^s`$. As $`𝖷_{𝖯}`$ is analytic on $`h^{s+1/2}`$ ($`s+\frac12>0`$), (40.4) is an analytic map $`H^s\to H^s`$. This is exactly (F1). The text rightly does not claim that $`\partial_x\nabla F`$ is bounded on bounded sets of $`H^s`$.
* *Sign and factor.* With $`\{F,G\}=\frac1{2\pi}\int(\partial_x\nabla F)\nabla G\,dx`$ we have $`\dot G=\{ℋ,G\}`$ and $`\{\zeta_n,\bar\zeta_k\}=-i\delta_{nk}`$ ([GK], Theorem 1). So $`\dot\zeta_n=\{ℋ,\zeta_n\}=i\,\partialℋ/\partial\bar\zeta_n`$, which is [BG], (2.4).
* *Test 1.* $`ℋ=\frac12\|u\|^2=\sum n\gamma_n`$ gives $`u_t=u_x`$ and $`\dot\zeta_n=in\zeta_n`$, in agreement with $`\zeta_n(u(\cdot+\tau))=e^{in\tau}\zeta_n(u)`$.
* *Test 2.* Near $`0`$ $`\zeta_n=-\hat u_n/\sqrt n+\dots`$, and the linear equation gives $`\dot{\hat u}_n=in^2\hat u_n`$, in agreement with $`\omega_n(0)=n^2`$ from (B3).
* *Numerically* (40 digits): the brackets, $`d\zeta_n[u_x]=in\zeta_n`$, $`d\zeta_n[\partial_x\nablaℋ_{BO}]=i\omega_n\zeta_n`$ and (40.4) for a test polynomial hold with errors $`\le10^{-11}`$, consistent with the truncation of the gradients at 16 Fourier modes.

**(c) Lemma 40.3.**
* *(a)* $`\sum_k\min(k,n)|z_k|^2\le|z|_{1/2}^2`$, and the difference for $`z,w`$ is $`\le|z-w|_{1/2}(|z|_{1/2}+|w|_{1/2})`$, uniformly in $`n`$. So the first term is Lipschitz on bounded sets of $`h^r`$, $`r\ge\frac12`$. The second one is conjugated with a strongly continuous unitary group. For the conserved sums one needs $`\sum_nn|\zeta_n||\partial𝖯/\partial\bar\zeta_n|\le C|\zeta|_{1/2}^2`$, which is true. As $`|\zeta|_0`$ is constant, Gronwall's lemma gives global existence.
* *(b)* $`\zeta\in C(h^{s+1/2})\cap C^1(h^{s-3/2})`$, and $`s-2\ge0>-\frac12`$, so $`\Phi^{-1}:h^{s-3/2}\to H^{s-2}`$ may be used. The identity for the Benjamin–Ono vector field holds for smooth $`u`$ and extends by continuity $`H^s\to H^{s-2}`$, as the text says. *Uniqueness:* $`w\in C^1([0,T],L^2)`$. The closed $`H^1`$ ball is convex and compact in $`L^2`$, and $`d𝒳:L^2\toℒ(L^2)`$ is continuous, so it is bounded on this ball, and the mean value inequality gives $`\|𝒳(u_1)-𝒳(u_2)\|\le C\|w\|`$. Both integrations by parts are correct for $`u_1,u_2\in H^2`$.
* *(c)* Correct. The exponents are $`\pm2`$, $`\pm4`$ and the factors $`\gamma_n`$ count twice.

**(d) 40.5 (i).**
* The modes of the cell $`2j`$ are $`\le48(j+1)`$, and $`J_n^0+\Delta(P)_n\le14.08\rho_j`$ ($`17\rho_j`$ in the text is enough).
* $`\sum_{j\le m+1}(j+1)^{2s+1}\rho_j\le\sum_j(j+1)^{2s+1}2^{-j}+K^{2s+2}\rho`$ and $`K\le\ell`$. In the second case $`\ell^{2s+2}\rho=\ell^{-1}`$. In the first case $`\sup_{\ell>0}\ell^{2s+2}e^{-\ell^{1/2}}<\infty`$ for every $`s`$, with the same $`\varepsilon_0`$ for all $`s`$. So (i) holds for all $`s`$ simultaneously, and $`C_s`$ does not depend on $`\kappa`$. This gives $`C(s,\kappa)\to0`$.
* *Initial values.* In the cell $`c_j`$ the difference of the squares is $`\le\kappa(12.04\rho+2|\mu_0-\frac{\sqrt3}2|2^{-j})`$, for the other $`n`$ it is $`\le(12+\sqrt3)\kappa2^{-j}\le14\kappa2^{-j}`$. $`K^{2s+2}\rho\to0`$ in both cases. So $`u^\varepsilon(0)\to u_0^*`$ in $`H^s`$, in the first case for all $`s`$, i.e. in $`C^\infty`$.
* $`\zeta^*`$ is $`\sqrt\kappa`$ times a fixed sequence. So $`u_0^*`$ depends only on $`\kappa`$ and is the same function for both choices of $`\rho`$.

**(e) 40.5 (ii), (iii).** $`2(\frac12\cdot0.70-\frac\rho{25})\ge0.68`$ for $`\rho\le\frac14`$. The limit is $`\sqrt{6/11}=0.73854\dots`$ With $`t=13`$: $`\mathrm{supp}\,Y_0=\{13,14,15,17,20,22,23,24\}`$. $`S_{n+1}(Y_0)=\pm2`$ exactly for $`n+1\in\{14,16,17,21,22,24\}`$, i.e. $`n\in\{13,15,16,20,21,23\}`$, and no other block contributes to these sums. I also computed the eigenvalues of $`L_u`$ from the Fourier coefficients of $`u=\Phi^{-1}(\zeta)`$ for such states: among $`\lambda_0,\dots,\lambda_{23}`$ the ones which change by $`2\kappa|P_{y_0}(T)-P_{y_0}(0)|`$ are exactly these six. (Since also $`P_{y_1}\to\frac12\mu_N`$, the eigenvalues with $`n=61,63,64,68,69,71`$, which belong to $`Y_2`$, have the same limit of the change. The text does not claim that its list is complete.)

**(f) 40.5 (iv).**
* (40.17) is correct: derived again by hand from the product formula, a second time by 4.1, exactly for 40 random rational sequences $`\gamma`$ (from the residues of the product), and with 50 digits from the matrix of $`L_u`$ for trigonometric polynomials of degree $`1`$ to $`4`$ (largest deviation $`2\cdot10^{-42}`$).
* *Exact example.* For $`u=2N\sum_{k\ge1}r^k\cos kNx`$ we have $`\gamma_N=Nc`$, $`c=\frac{r^2}{1-r^2}`$, all other $`\gamma_n=0`$, and directly $`E_4=N^4(c-c^2+c^3)`$. This is (40.17).
* *Table and sums.* All entries, the five sums which vanish, and $`6,36,30`$ are correct. The block formula was compared with (40.17) exactly for the true $`J^0`$, $`m=1,2,3`$. The switch mode gives in the block of $`D_{c_m}`$ exactly $`-24\kappa^2\rho p-144\kappa^3\rho\rho_mp+24\kappa^3\rho p^2=O(\rho^2)`$ for fixed $`\kappa`$.
* $`2160`$, $`1530`$, $`17280`$, $`4050`$ and the limit $`-\frac{4320}{11}\kappa^2-\frac{14580}{11}\kappa^3`$ are exact; $`\frac{4320}{11}=392.72\dots`$ For the passage to the limit already $`K\rho\to0`$ is enough.
* $`E_4=\|L_u\Pi u\|^2`$ with $`L_u\Pi u=-i\partial_x\Pi u-\Pi(u\Pi u)`$ and $`\|\partial_x\Pi u\|^2=\frac12\|u_x\|^2`$. So $`E_4=\frac12\|u_x\|^2+`$ terms of degree $`3`$ and $`4`$. It is continuous on $`H^1`$ and bounded on bounded sets of $`H^1`$. In the proof it is used only for smooth finite gap functions and only through (40.17), so no continuity in $`u`$ is needed (at $`t=T`$ only the actions converge, not $`u`$).

**(g)** $`4\cdot41+40=204`$, $`31+204(2s+3)=408s+643`$, and $`\ell^{31}e^{204\ell^{1/2}}\le e^{205\ell^{1/2}}`$ as soon as $`31\log\ell\le\ell^{1/2}`$.

## 4. Second derivations of the critical steps

### 4.1 Formula (40.17) and the limit in (iv), without the generating function

Let $`u=\Phi^{-1}(\zeta)`$ with $`\zeta_n=0`$ for $`n>N`$, let $`f_n`$ be the normalized eigenfunctions of $`L_u`$ and $`S`$ the multiplication by $`e^{ix}`$. By [GK], Lemmas 2.1 and 2.4, $`\langle1|f_n\rangle=0`$ and $`f_n=Sf_{n-1}`$ for $`n>N`$. So $`1\in V:=\mathrm{span}(f_0,\dots,f_N)`$, and as $`(Sf_n)_{n\ge0}`$ is an orthonormal basis of $`1^\perp`$, $`V':=V\cap1^\perp=\mathrm{span}(Sf_0,\dots,Sf_{N-1})`$. From $`L_uSf_n=(\lambda_n+1)Sf_n-\langle Sf_n|u\rangle1`$ we see that the compression $`L'`$ of $`L_u`$ to $`V'`$ has the eigenvalues $`\lambda_n+1`$, $`0\le n<N`$. Let $`L=L_u|_V`$ and $`b=L_u1=-\Pi u\in V'`$. In $`V=ℂ1\oplus V'`$
```math
L=\begin{pmatrix}0&b^*\\b&L'\end{pmatrix},\qquad E_2=|b|^2,\quad E_3=\langle L'b|b\rangle,\quad E_4=|Lb|^2=|b|^4+|L'b|^2,
```
```math
\mathrm{tr}\,L^2-\mathrm{tr}\,L'^2=2|b|^2,\quad\,\mathrm{tr}\,L^3-\mathrm{tr}\,L'^3=3\langle L'b|b\rangle,\quad\,\mathrm{tr}\,L^4-\mathrm{tr}\,L'^4=4|L'b|^2+2|b|^4 .
```
Since $`\lambda_n=n-S_{n+1}`$ and $`\lambda_{n-1}+1=n-S_n`$,
```math
E_4-\tfrac12E_2^2=\tfrac14\big(\mathrm{tr}\,L^4-\mathrm{tr}\,L'^4\big)=\tfrac14\Big[S_1^4+\sum_{n=1}^N\big((n-S_{n+1})^4-(n-S_n)^4\big)\Big].
```
Expanding and summing by parts gives $`\sum n^3\gamma_n-\frac32\sum(2n-1)S_n^2+\sum S_n^3`$, which is (40.17). In the same way $`E_2=\sum n\gamma_n`$ and $`E_3=\sum n^2\gamma_n-\sum S_n^2`$.

*The change of $`E_4`$.* Since $`\lambda_N=N`$, the same identities read $`2E_2=N^2-\sum_{n<N}(2\lambda_n+1)`$, $`3E_3=N^3-\sum_{n<N}(3\lambda_n^2+3\lambda_n+1)`$, $`4E_4-2E_2^2=N^4-\sum_{n<N}(4\lambda_n^3+6\lambda_n^2+4\lambda_n+1)`$. For constant $`E_2`$ the differences between two times therefore satisfy
```math
\delta E_4=-\delta\sum\lambda_n^3+\tfrac32\,\delta E_3,\qquad\delta E_3=\deltaℋ_{BO}=-24\kappa^2\,\delta|P|^2\to0 .
```
With $`\lambda_n=n-S_{n+1}`$ a block contributes to $`-\sum\lambda_n^3`$ the part $`-\kappa^2p^2(72t'+360)+\kappa^3p^2(2160\rho_j+72R)`$. Now $`\sum_j4^{-j}(3456j+432)=2112`$ and $`\frac14(1296+4752)=1512`$ replace $`2160`$ and $`1530`$, and
```math
-\Big(\tfrac6{11}(2112+1512)-\tfrac34\cdot2112\Big)=-\tfrac{4320}{11},\qquad\tfrac6{11}(17280+4050)-\tfrac34\cdot17280=-\tfrac{14580}{11}.
```
This is the limit in (iv), with different intermediate numbers.

### 4.2 Formula (40.4) for all $`s>-\frac12`$ from the Poisson brackets

Let $`-\frac12<s\le0`$ and $`u\in H^s_{r,0}`$. By [GKT], Corollary 4.1, $`X_n:=\partial_x\nabla\zeta_n(u)\in H^s`$. By [GKT], Proposition 4.1, $`d\zeta_k(u)[X_n]=\{\zeta_n,\zeta_k\}=0`$ and $`d\bar\zeta_k(u)[X_n]=\{\zeta_n,\bar\zeta_k\}=-i\delta_{nk}`$. So $`d\Phi(u)X_n=-i\,\partial/\partial\bar\zeta_n`$, i.e.
```math
d\Phi(u)^{-1}\frac{\partial}{\partial\bar\zeta_n}=iX_n,\qquad d\Phi(u)^{-1}\frac\partial{\partial\zeta_n}=-i\overline{X_n}.
```
$`𝖷_{𝖯}`$ has the components $`i𝖯_{\bar\zeta_n}`$ in the direction $`\partial/\partial\zeta_n`$ and $`-i𝖯_{\zeta_n}`$ in the direction $`\partial/\partial\bar\zeta_n`$. It lies in $`h^{s+1/2}`$, so with convergence in $`H^s`$
```math
d\Phi(u)^{-1}𝖷_{𝖯}(\Phi(u))=\sum_n\big(𝖯_{\bar\zeta_n}\overline{X_n}+𝖯_{\zeta_n}X_n\big).
```
On the other hand $`dF(u)=\sum_n(𝖯_{\zeta_n}d\zeta_n+𝖯_{\bar\zeta_n}d\bar\zeta_n)`$ converges in the dual space of $`H^s`$, so $`\nabla F(u)=\sum_n(𝖯_{\zeta_n}\nabla\zeta_n+𝖯_{\bar\zeta_n}\nabla\bar\zeta_n)`$ in $`H^{-s}`$, and $`\partial_x\nabla F(u)`$ is the same series in $`H^{-s-1}\supset H^s`$. This proves (40.4) with sign and factor. For $`s>0`$ the identity holds in $`L^2`$ by the case $`s=0`$, and the right side is in $`H^s`$ by (B1). $`\square`$

## 5. Attempts to break the statements

* *Sign of $`\zeta^*`$, negative $`\eta`$, $`s<0`$:* these gave C1, C2, R1.
* *Large $`\kappa`$.* $`S_1`$ is about $`240\kappa`$, so $`\lambda_0`$ is very negative, but (40.17) and the block formula are exact, and both coefficients of the limit are negative. (iv) holds for all $`\kappa>0`$.
* *Real functions.* For $`m=1,2`$ and $`\kappa=0.002,0.003,0.01`$ I computed $`u=\Phi^{-1}(\zeta)`$ for the states $`P=v_0/|v_0|`$, $`P=v_N/|v_N|`$ (true $`J^0`$) with random phases by the inverse formula of [GK], Section 4, and then $`\|u\|^2`$, $`E_3`$, $`E_4`$ and the spectrum of $`L_u`$ from the Fourier coefficients of $`u`$ alone. The errors against (B4), (B3), (40.17) (relative) and (39.3) are $`\le2\cdot10^{-11}`$.
* *Vector field.* (40.5), computed from the monomials in (40.2) with 80 digits at random points ($`m\le3`$, $`\nu\le2`$, with low modes), agrees with the reduced equations (40.12) with relative deviations $`\le2\cdot10^{-39}`$, and $`\sum n^r\dot\gamma_n=0`$ for $`r=0,1,2,3`$ up to rounding.
* *Order of the constants.* $`\kappa`$, then the choice of $`\rho`$ (with $`s`$ in the second case), then $`\varepsilon_0(\kappa,\rho)`$. In the first case $`\varepsilon_0`$ does not depend on $`s`$. No constant is used before it is chosen.

These computations support the text. They are not part of a proof.

## 6. The rest of the text

I read the whole text once. As a second reader I recomputed Lemma 40.2, the steps 1 to 3 of 40.4 with (A1)–(A4), (40.13), (40.14) and the time, Remark 40.5, 40.6 and 40.7, and found no error. The only remark is R3.

Not checked: the proofs of the quoted theorems (except [GK], Lemmas 2.1, 2.4 and 2.5, which I read), Section 34 of Part 6, and the statements on the literature in Sections 39.3 and 41.

## 7. Programs and sources

Programs (in the folder `checks/part-7-audit-b`, with output): `audit_exact7.py` (integers and fractions only: all numbers of 40.1 and 40.5), `audit_lax7.py` (matrix of $`L_u`$, 50 digits), `audit_brackets7.py` (brackets, (B2), (40.4), 40 digits), `audit_states7.py` (finite gap functions, double precision), `audit_reduced7.py` ((40.2), (40.5), (40.12), 80 digits), `audit_final7.py` (single numbers quoted in this report).

Sources read:
* [BG] arXiv:2312.02833v1 (5 December 2023): Sections 1 and 2. (2.4), (2.5)–(2.7), (2.9) and Theorems 2.1, 2.2 are quoted correctly.
* [GK] arXiv:1905.01849v2 (4 November 2019): Sections 1 to 4, 6 and 8, the statements and parts of the proofs. Theorem 1, Lemma 2.5, (2.17), Proposition 3.1, (3.13) and Proposition 8.1 are quoted correctly.
* [GKT] arXiv:2109.08988v1 (18 September 2021): Section 1, Section 4 from Lemma 4.4 on, beginning of Section 6.
* P. Gérard, T. Kappeler, P. Topalov, arXiv:2004.04857v1 (9 April 2020): Theorem 6 and Proposition 5. They contain the statement in (B1) on bounded sets for $`-\frac12<s<0`$ and for $`s\ge0`$.
