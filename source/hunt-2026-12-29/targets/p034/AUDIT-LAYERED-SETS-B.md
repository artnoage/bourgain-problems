*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-LAYERED-SETS.md`: Sections 4 and 5. Its verdict on this part is VALID: no gap and no error. The findings are optional remarks on the wording: 1 to 6 are carried out in the published version; 7 concerns a sentence in a proposal for the problem sheet, and the sheet has it in a corrected form. Section 4 contains a second derivation of the central estimate in Section 5 of the note, with a second proof of the case of two sets in the counting theorem (Theorem 3.2). sha256 of the original report: 891934f768d3e9c57d02a32d92f19827588e5dc73931618068116c75c060425e.*

# Audit B of `NOTE-LAYERED-SETS.md`: Sections 4 and 5

Object: the audited version of `NOTE-LAYERED-SETS.md` (61320 bytes, sha256 `e98a6d052a84c3a6ddc6617f3e29879b70e8a76da3d4c1eba3c9dc12765bc164`) and a proposal for the text on the problem sheet. The hashes were checked. I have not looked at reports of other agents.

## 0. Verdict

| Item | Verdict |
|---|---|
| Lemma 4.1 (mixed moments) | **VALID** |
| Lemma 4.2 (one set, orthogonal coefficients) | **VALID** |
| Lemma 4.3 (no sum of two large sets in $`\Lambda`$) | **VALID** |
| Theorem E, proof in Section 5 (constants, 5.1 to 5.4), the results of Sections 2 and 3 being given | **VALID** |
| **My part as a whole (Sections 4 and 5)** | **VALID** |

I found no gap and no error. Nothing has to be corrected; Section 6 lists seven optional remarks on wording. The central step, $`|\widehat{N^t}(\chi)|\le\delta`$ for all $`\chi\ne0`$ uniformly in $`|X|`$, has a second derivation in Section 4 of this report.

I also read the rest of the note once and re-derived Lemma 0.1, (0.2) to (0.4), Lemmas 2.1, 2.2 and 3.1, Theorem 3.2 and Corollaries E1 to E3. I found no error there. The verdict on those parts belongs to the other two auditors.

Numbers such as (0.2), (4.3), 5.2 are those of the note. $`C(\cdot)`$ denotes constants that depend only on the arguments shown.

## 1. Section 4 line by line

### Lemma 4.1

**Reduction.** $`|\psi|\le1`$ bounds the left side by $`2^{-|I_0|}`$, so only $`|I_0|<r_0`$ matters, and $`r_0`$ depends only on $`\delta`$. This is the whole reason for the uniformity in $`|I|`$: nothing later depends on the number of sets.

**Step 1.** Multiplication by $`e^{-\alpha t}`$ maps the weighted space isometrically onto $`C_0[0,\infty)`$. So a functional that vanishes on all polynomials has the form $`f\mapsto\int f(t)e^{-\alpha t}d\mu(t)`$ with a finite measure $`\mu`$. The function $`z\mapsto\int e^{-zt}e^{-\alpha t}d\mu`$ is holomorphic for $`\mathrm{Re}\,z>-\alpha`$ and all its derivatives at 0 vanish, so it is 0, and Stone–Weierstrass for the span of $`e^{-kt}`$, $`k\ge1`$, gives $`\mu=0`$. A complex approximating polynomial may be replaced by its real part, because $`\omega`$ is real. With $`\alpha r_0=\frac1{16}`$ the Cauchy–Schwarz inequality gives $`\eta^{r_0}(5\cdot8^{r_0}r_0!)^{1/2}5^{1/2}`$, as stated. Only Lemma 2.2 (a) is used, and $`P`$ depends only on $`\eta_0`$ and $`r_0`$.

**Step 2.** There are at most $`r_0-1`$ factors, with norms at most 2 in $`L^{r_0}`$, so all replacements together cost at most $`r_02^{r_0}\eta_0\le\delta/2`$. As $`P`$ is real, every monomial has $`\alpha_x-\beta_x=e_x`$, hence $`|\alpha_x-\beta_x|=1`$, and $`a_0\le(r_0-1)(2\deg P+1)=r_1`$.

**Step 3.** $`|𝒥|\le d^{-a_0/2}N`$, where $`N`$ counts the families with $`\chi+\sum_\tau s(\tau)h_\tau=0`$. For a fixed decomposition into blocks:

- An inert block contributes 0 to the equation, by (F2) if $`q<\infty`$ and because $`c_b=0`$ if $`q=\infty`$. It has at least two slots, since $`q\nmid\pm1`$.
- Every $`x\in I_0`$ has an active block, because the $`c_b`$ of all blocks at $`x`$ add up to $`\alpha_x-\beta_x=\pm1`$ and $`q_x\ge2`$.
- With $`i`$ inert blocks and $`l`$ slots in active blocks we have $`2i+l\le a_0`$. So the contribution is at most $`d^{i-a_0/2}\max_ur_\Sigma(u)\le d^{-l/2}\max_ur_\Sigma(u)`$.
- The active blocks form a system in the sense of Section 3: $`|c_b|\le a_0\le r_1\le m`$, $`q\nmid c_b`$, and different blocks with the same $`x`$ carry different elements.
- If $`l>a`$, Lemma 3.1 (i) gives $`C(r_1)d^{-1/2}`$. If $`l=a`$ and only one $`x`$ occurs, Lemma 3.1 (ii) gives $`a!\,d^{-1/2}`$. If $`l=a`$ and at least two $`x`$ occur, then all $`c_b=\pm1`$, $`2\le a\le r_1`$, and Theorem 3.2 gives $`\eta`$. There is no other case.

**Order of the choices.** $`\delta\to r_0\to\eta_0\to P\to r_1\to m\to\eta\to(\theta,d_0)`$. This is not circular, because $`\theta(a,\eta)`$ and $`d_0(a,\eta)`$ in Theorem 3.2 do not depend on $`m`$. That theorem only requires $`m\ge m(a)`$, and $`m(r_1)\ge m(a)`$ for $`a\le r_1`$. All numbers depend only on $`\delta`$.

### Lemma 4.2

Steps 1 and 2 need only Lemma 2.2 (a) for the $`k`$ coordinate functions. In the expansion $`n_{y_b}=-c_b`$, so a block with $`c_b\ne0`$ has its number $`y_b`$ in the support of $`n`$, which has at most $`a_0`$ elements. If $`f`$ blocks have $`c_b=0`$, then $`2f\le a_0`$, and at most $`a_0^{a_0}k^f`$ families have the given decomposition.

- $`2f\le a_0-1`$: the contribution is at most $`C(r_1)k^{-1/2}`$.
- $`2f=a_0`$: then $`n=0`$ and every block consists of two slots with the signs $`+1`$ and $`-1`$. Dropping the condition that the $`y_b`$ are different adds at most $`C(r_1)k^{f-1}`$ terms. If $`x(\tau_b)=x(\tau'_b)`$ held for all blocks, we would have $`\alpha_x=\beta_x`$ for all $`x`$, which is excluded. So one factor is a complete character sum with $`x\ne x'`$ in $`\{1,\dots,k\}`$, and this is 0.

### Lemma 4.3

(i) At most $`|\Phi|\,3^{2k}`$ elements $`a`$ satisfy $`(a+A'_2)\cap\Phi\ne\emptyset`$, so $`|A'_1|\ge3^{2k}`$. From $`|M_*|\le3^{|M|}`$ we get $`|M|\ge2k`$ and $`|M'|\ge k`$; in the second selection $`(M'\cup Y)_*`$ also contains the elements of $`A'_1\cap Y`$. So $`X\cap Y=\emptyset`$, and $`X\cup Y`$ is quasi-independent with $`2k`$ elements. This disjointness is needed in (iii) and (iv), and the selection ensures it.

(ii) I recomputed the signs: $`a_x=1`$ gives $`\frac12\psi(S_x)`$, and $`a_x=-1`$ gives $`\frac12\overline{\psi(S_x)}`$. For $`a\ne0`$ (4.3) is Lemma 4.2 with the exponent $`-b`$. For $`a=0`$, $`b\ne0`$ the integral is 0.

(iii) For $`\chi\ne0`$ only $`n\ne0`$ occur, and (0.2) with $`\Gamma_1=\{0\}`$ gives $`|\widehat{N^t}(\chi)|\le\delta`$.

(iv) $`\|p^t\|_\infty\le k^{3/2}`$, because the matrix $`k^{-1/2}(\varepsilon_{xy})`$ is unitary. The mean over $`t`$ selects $`n_x=n_y=-1`$ and equals $`\frac{\sqrt k}8\sum_x\int\min(|S_x|,|S_x|^2)\ge\frac1{32}k^{3/2}`$, by Lemma 2.2 (b) for the coordinate functions (2-free of type $`\infty`$). As $`\frac1{32}>\frac1{33}`$, this contradicts (0.5). $`N_1=(1+|\Phi|)\,3^{2k_0(\delta)}`$ depends only on $`\Lambda`$.

The lemma agrees with the "in particular" statement of Corollary C of [N].

## 2. Section 5 line by line

**Constants.** $`L`$ determines $`A`$ and $`c_*`$; these and $`\Lambda`$ determine $`\delta,\Phi`$; $`\delta`$ determines $`m,\theta,d_0`$; $`\Lambda`$ determines $`N_1`$. Then come $`\theta_1=\theta^2/9`$, $`M=2N_1(2/\theta_1)^{N_1}`$, $`d`$, $`d_1`$ and $`K=K_0(m,d_1)+|\Phi|`$. All of them are fixed before $`\Gamma_1,X,(H_x)`$ appear. (5.1) can be satisfied, since $`d^2e^{-\theta d}\to0`$. $`d_1\le8d/\theta+1\le9d/\theta`$, because $`d/\theta\ge1`$.

**5.1.** $`h\mapsto x+h`$ is injective, so each fibre loses at most $`|\Phi|`$ elements, and Lemma 2.1 applies to the rest. $`v_x\in H_x\subset\Gamma_1`$.

**5.2 (partners).**

- $`\theta_1d_1\le\frac{\theta^2}9\cdot\frac{9d}\theta=\theta d\le|Q_i|`$ and $`|Q_i|\ge2N_1`$. So each factor $`\frac{|Q_i|-j}{d_1-j}`$ is at least $`\frac{|Q_i|-N_1}{d_1}\ge\frac{|Q_i|}{2d_1}\ge\frac{\theta_1}2`$.
- Double counting gives one set $`Q`$ with $`N_1`$ elements that lies in at least $`l(\theta_1/2)^{N_1}`$ of the $`Q_i`$, and at least half of these indices have the same sign $`s`$.
- $`Q+v_i\subset sH^1_{x_i}`$ gives $`sQ+sv_i\subset H^1_{x_i}`$, so $`x_i+sv_i+sQ\subset\Lambda`$. As $`Q_i\ne\emptyset`$, $`v_i\in\Gamma_1`$. The $`x_i+sv_i`$ are distinct, because the $`x_i`$ are distinct modulo $`\Gamma_1`$. Lemma 4.3 gives $`|R|<N_1`$, hence $`l<M`$.

**5.3 (overlaps).**

- $`\mathrm{ov}`$ is symmetric, so there are at most $`\frac12M|X|`$ pairs of partners. This makes the number of bad pairs linear in $`|X|`$. Without Lemma 4.3 it could be of order $`|X|^2`$, for example if all fibres are equal.
- For fixed $`(v,s)`$ and $`H''_{x'}`$ the set $`H''_x`$ is still uniformly distributed. With $`|R|\le d`$, $`d/d_1\le\theta/8`$ and $`j=\lceil\theta d\rceil\in[1,d]`$ the probability is at most $`(e/8)^j\le e^{-j}\le e^{-\theta d}`$. There are at most $`2d_1^2`$ pairs $`(v,s)`$.
- The expected number of bad pairs is at most $`M|X|d_1^2e^{-\theta d}\le\frac1{16}|X|`$. By Markov's inequality there are at most $`\frac14|X|`$ of them with probability at least $`\frac34`$.
- **So at most $`\frac14|X|`$ fibres are lost and at least $`\frac34|X|>0`$ remain.**

**5.3 (norm).** This part is conditional on the sets $`H''_x`$. (0.3) with $`n=d`$ gives $`ℙ(|S_x(g)|\ge s)\le4e^{-s^2/2}`$, and $`𝔼e^{|S_x(g)|^2/4}\le5`$. With $`A^2/16=L+4`$ and a union over at most $`e^{L|X|}`$ points the probability of failure is at most $`(5e^{-4})^{|X|}<0.092`$. The spectrum of $`S_x`$ is in $`H''_x\subset F`$, so $`\sum_xb_xS_x\in C_F`$, and (5.2) follows. Both events occur together with probability at least $`\frac12`$. (5.3) uses $`A|X|\le\frac43A|X'|`$.

**5.4 (positivity, mass, coefficients).**

- $`N^t\ge2^{-|X'|}>0`$.
- $`\psi(S_x)`$ is constant on the cosets of $`\Gamma_1^\perp`$, so the term $`e`$ contributes to $`\widehat{N^t}(\chi)`$ only if $`\chi-\sum_xe_xx\in\Gamma_1`$.
- For $`\chi\in\Gamma_1`$ only $`e=0`$ remains, by quasi-independence modulo $`\Gamma_1`$. So $`\int N^t=1`$, and the coefficients on $`\Gamma_1\setminus\{0\}`$ are exactly 0.
- For $`\chi\ne0`$, $`e\ne0`$ the term is at most $`4^{-|e|}|\int\dots|=2^{-|e|}\cdot\bigl(2^{-|e|}|\int\dots|\bigr)\le2^{-|e|}\delta`$. Lemma 4.1 is applied to the $`m`$-free sets $`H''_x-v_x`$ and the character $`\chi'+\sum_{x\in I_0}e_xv_x`$. Overlaps do not change under translations.
- (0.2) for $`X'\subset X`$ gives $`\sum2^{-|e|}\le1`$ over the $`e`$ with $`\sum_xe_xx\in\chi+\Gamma_1`$.

Hence $`|\widehat{N^t}(\chi)|\le\delta`$ for **all** $`\chi\ne0`$ and all $`t`$, and $`|X'|`$ does not enter. The factor $`\frac12`$ in the product gives $`4^{-|e|}`$: one factor $`2^{-|e|}`$ is used by Lemma 4.1, the other one makes the sum over $`e`$ at most 1.

**5.4 (contradiction).** Only $`e=-𝟏_x`$ survives the mean over $`t`$. It gives $`\frac{\sqrt d}4\int\min(|S_x|,|S_x|^2)\ge\frac{\sqrt d}{16}`$ for each $`x\in X'`$. (0.5) gives at most $`c_*\cdot\frac43A\sqrt d\,|X'|=\frac1{24}\sqrt d\,|X'|`$. As $`\frac1{24}<\frac1{16}`$, this is a contradiction.

## 3. Single questions

**(a) Section 4.** The expansion, the inert blocks and the three cases are right, and the bound is uniform in $`|X|`$. Small overlaps are a hypothesis in Section 4, so no pairs are counted there; this happens in 5.2 and 5.3. $`\psi`$ is handled correctly.

**(b) Section 5.** Every point was checked in Section 2 above. The lower bound is $`\frac1{16}\sqrt d\,|X'|\ge\frac3{64}\sqrt d\,|X|`$. The exceptional set $`\Phi`$ costs at most $`|\Phi|`$ elements per fibre, and this is contained in $`K`$.

**(c) $`K`$ does not depend on $`\Gamma_1`$, $`X`$ and the fibres.** Confirmed. $`K`$ is a function of $`L`$ and of the numbers $`\delta,|\Phi|`$ that Lemma 0.1 gives for $`c=\frac1{33}`$ and $`c=c_*`$.

**(d) Special cases.**

- $`|X|=1`$: the hypothesis says $`x\notin\Gamma_1`$. The proof works unchanged (no pairs, $`X'=X`$). The statement is trivial here: a polynomial in $`C_H`$ that vanishes on $`𝒩`$ is 0, so $`|𝒩|\ge|H|`$ and $`n(H)\ge\log|H|>L`$ if $`|H|>e^L`$.
- $`\Gamma_1=\{0\}`$: $`|H_x|\le1`$, so the statement is empty for every $`K\ge2`$. $`K=1`$ is impossible if $`\Lambda`$ contains some $`x\ne0`$, because $`n(\{0\})=0`$. The proof is consistent with this, since its $`K`$ is at least $`d_1\ge9`$.
- $`\Gamma_1=\Gamma`$: no nonempty $`X`$ is quasi-independent modulo $`\Gamma`$, so the statement is empty. It is also empty if $`|\Gamma_1|<K`$.

**(e) Computer test.** See Section 5; no violation was found.

**Hypotheses of the quoted results at the places of use.**

- Lemma 0.1 (in 4.3 with $`c=\frac1{33}`$, in 5 with $`c=c_*`$): $`N^tdg`$ is a probability measure, its coefficients are at most $`\delta`$ off 0, and the spectrum of $`p^t`$ is in $`\Lambda\setminus\Phi`$.
- (0.2) (in 4.3 for $`V_0`$ and $`\Gamma_1=\{0\}`$, in 5.4 for $`X'`$): the set is quasi-independent.
- Lemma 2.1 (in 5.1): at least $`K_0(m,d_1)`$ elements are left.
- Lemma 2.2 (a) (in Step 1 of 4.1 and 4.2): the set is quasi-independent with $`d`$ or $`k`$ elements. Lemma 2.2 (b) (in 4.3 (iv) and 5.4): the set is $`m`$-free with $`m\ge2`$.
- Lemma 3.1 and Theorem 3.2 (in Step 3 of 4.1): $`|c_b|\le m`$, $`q\nmid c_b`$; for Theorem 3.2 also $`m\ge m(a)`$, $`c_b=\pm1`$, two different $`x`$, $`\mathrm{ov}<\theta d`$, $`d\ge d_0`$.

All of them hold.

## 4. Second derivation of the estimate of the coefficients

Setting: $`X'`$ is finite and quasi-independent modulo $`\Gamma_1`$; $`F_x=t_x\psi(S_x)`$, so $`|F_x|\le1`$ and $`F_x`$ is constant on the cosets of $`\Gamma_1^\perp`$; $`N^t=\prod_x(1+\frac12\mathrm{Re}(x\,F_x))`$; $`F_e=\prod_{e_x\ne0}F_x^{(e_x)}`$ for $`e\in\{-1,0,1\}^{X'}`$.

### A. Reduction to a bounded number of factors by random signs (replaces (0.2))

Let $`a_x,b_x`$ $`(x\in X')`$ be independent and uniform on $`\{0,1\}`$, and $`\xi_x=a_x-b_x`$. Then $`ℙ(\xi=e)=2^{-|X'|-|e|}`$, so $`4^{-|e|}=2^{|X'|}\,ℙ(\xi=e)\,2^{-|e|}`$ and
```math
\widehat{N^t}(\chi)=\sum_e4^{-|e|}\,\widehat{F_e}\Bigl(\chi-\sum_xe_xx\Bigr)=2^{|X'|}\,𝔼\Bigl[2^{-|\xi|}\,\widehat{F_\xi}\Bigl(\chi-\sum_x\xi_xx\Bigr)\Bigr].
```
$`\widehat{F_e}`$ vanishes outside $`\Gamma_1`$, and for $`\chi\ne0`$ the term $`e=0`$ is 0. With $`D=\max_{e\ne0}2^{-|e|}\|\widehat{F_e}\|_\infty`$ we get for $`\chi\ne0`$
```math
|\widehat{N^t}(\chi)|\le D\cdot2^{|X'|}\,ℙ\Bigl(\sum_x\xi_xx\in\chi+\Gamma_1\Bigr).
```
Let $`U,V`$ be the classes of $`\sum a_xx`$ and $`\sum b_xx`$ in $`\Gamma/\Gamma_1`$. They are independent and have the same distribution. By the Cauchy–Schwarz inequality, in $`\Gamma/\Gamma_1`$,
```math
ℙ(U-V=\chi)=\sum_wℙ(U=w+\chi)\,ℙ(V=w)\le\sum_wℙ(U=w)^2=ℙ(U=V)=ℙ(\xi=0)=2^{-|X'|}.
```
The last but one equality is the quasi-independence of $`X'`$ modulo $`\Gamma_1`$. So $`|\widehat{N^t}(\chi)|\le D`$ for all $`\chi\ne0`$.

If $`|e|\ge r_0`$, then $`2^{-|e|}\|\widehat{F_e}\|_\infty\le2^{-r_0}\le\delta`$. It remains to bound $`\int\chi\prod_{j\le r}\psi(S_j)^{(e_j)}`$ for $`r<r_0`$ sets with small overlaps.

### B. From $`\psi`$ to polynomials by Fourier inversion (replaces Hahn–Banach in Step 1)

Let $`r_0\ge2`$ (otherwise nothing is left) and $`\eta_0\in(0,1)`$. We use only $`ℙ(|S|\ge s)\le4e^{-s^2/4}`$ and $`\int|S|^{2n}\le5\cdot8^nn!`$.

1. Choose $`\varrho`$ with $`(4e^{-\varrho^2/4})^{1/r_0}\le\eta_0/4`$. Let $`\varphi(z)=\psi(z)\kappa(|z|)`$, where $`\kappa=1`$ on $`[0,\varrho]`$, $`\kappa=0`$ on $`[2\varrho,\infty)`$, and $`\kappa`$ is linear between. Then $`\|\psi(S)-\varphi(S)\|_{r_0}\leℙ(|S|\ge\varrho)^{1/r_0}\le\eta_0/4`$.
2. Convolution with a radial smooth function of small support gives $`\varphi_1\in C_c^\infty(ℂ)`$ with $`|\varphi-\varphi_1|\le\eta_0/4`$ and $`\varphi_1(\zeta z)=\zeta\varphi_1(z)`$ for $`|\zeta|=1`$.
3. $`\varphi_1(z)=\int g(\xi)e^{\mathrm i\,\mathrm{Re}(z\bar\xi)}d\xi`$ with $`g\in L^1(ℂ)`$ and $`g(\zeta\xi)=\zeta g(\xi)`$. Choose $`\Xi`$ with $`\int_{|\xi|>\Xi}|g|\le\eta_0/4`$.
4. $`Q_J(z)=\int_{|\xi|\le\Xi}g(\xi)\sum_{j\le J}\frac{(\mathrm i\,\mathrm{Re}(z\bar\xi))^j}{j!}d\xi`$ is a polynomial in $`z,\bar z`$ with $`Q_J(\zeta z)=\zeta Q_J(z)`$, so $`Q_J(z)=zP_J(|z|^2)`$. The Taylor error is at most $`\|g\|_1(\Xi|z|)^{J+1}/(J+1)!`$. As $`\||S|^{J+1}\|_{r_0}\le5\,(8r_0(J+1))^{(J+1)/2}`$ and $`(J+1)!\ge((J+1)/e)^{J+1}`$, its norm in $`L^{r_0}`$ is at most $`5\|g\|_1\bigl(e\,\Xi\,(8r_0)^{1/2}(J+1)^{-1/2}\bigr)^{J+1}\to0`$. Take $`J`$ large and replace $`P_J`$ by its real part.

This proves the assertion of Step 1 again. Steps 2 and 3 of the text reduce everything to $`r_\Sigma(u)\le\eta d^{a/2}`$ for systems with coefficients $`\pm1`$ and at least two different $`x(b)`$.

### C. Two sets: a second proof of the counting theorem with boxes and sunflowers

If the two sets have different numbers $`k<l`$ of slots, then $`r_\Sigma(u)\le l!\,d^k`$, as in 3.1. Let both numbers be $`k`$.

**Claim.** For $`k\ge1`$, $`\eta\in(0,1)`$ there are $`\lambda>0`$ and $`d_2`$ such that the following holds. Let $`|H|=|H'|=d\ge d_2`$, and let $`H'`$ be $`m`$-free with $`m\ge2k+2`$. If (3.1) has more than $`\eta d^k`$ solutions for some $`u`$ and some signs, then $`\mathrm{ov}(H,H')\ge\lambda d/8`$.

*Proof.* Let $`q'`$ be the type of $`H'`$. For $`n:H'\toℤ`$ put $`\langle n\rangle=\sum_gn_gg`$ and $`\mathrm{supp}'n=\{g:q'\nmid n_g\}`$. By (F2) $`\langle n\rangle`$ depends only on $`n`$ modulo $`q'`$. By (F1), if $`\langle n\rangle=0`$ and $`|n_g|\le m`$, then $`n\equiv0`$ modulo $`q'`$. Let $`\Omega\subset H^k`$ be the set of all $`(h_1,\dots,h_k)`$ that occur in solutions. By Lemma 3.1 (ii), $`|\Omega|\ge\eta_1d^k`$ with $`\eta_1=\eta/k!`$.

(i) *Boxes.* Let $`R=R(k)`$ be the number fixed in (iii). For $`\omega=(h_i^\sigma)_{i\le k,\,\sigma\le R}\in H^{kR}`$ and $`\rho\in\{1,\dots,R\}^k`$ let $`\omega_\rho=(h_1^{\rho_1},\dots,h_k^{\rho_k})`$. Jensen's inequality, used in the variables $`h_1,\dots,h_k`$ one after the other, shows that at least $`\eta_1^{R^k}d^{kR}`$ of the $`\omega`$ have $`\omega_\rho\in\Omega`$ for all $`\rho`$. At most $`\frac12kR^2d^{kR-1}`$ of the $`\omega`$ have $`h_i^\sigma=h_i^\tau`$ for some $`i`$ and $`\sigma\ne\tau`$. So for $`d\ge d_2:=kR^2\eta_1^{-R^k}`$ there are at least $`\frac12\eta_1^{R^k}d^{kR}`$ *good* boxes, which have the first property and no such coincidence.

(ii) *Coordinates.* Fix a good box. For each $`\rho`$ choose $`g_1,\dots,g_k`$ that solve (3.1) with $`\omega_\rho`$, and let $`N_\rho=-\sum_jc'_j𝟏_{\{g_j\}}`$. This function is $`\pm1`$ at exactly $`k`$ points and 0 elsewhere, and $`\sum_ic_ih_i^{\rho_i}=u+\langle N_\rho\rangle`$. Let $`o=(1,\dots,1)`$ and $`D_i^\sigma=N_{(1,\dots,\sigma,\dots,1)}-N_o`$, with $`\sigma`$ in place $`i`$. Then $`\langle D_i^\sigma\rangle=c_i(h_i^\sigma-h_i^1)`$, so $`\langle N_\rho-N_o-\sum_iD_i^{\rho_i}\rangle=0`$. The function in brackets is bounded by $`2k+2\le m`$. By (F1)
```math
N_\rho\equiv N_o+\sum_iD_i^{\rho_i}\pmod{q'}\qquad\text{for all }\rho.
```
For fixed $`i`$ the $`D_i^\sigma`$ are pairwise incongruent modulo $`q'`$, since otherwise $`h_i^\sigma=h_i^\tau`$.

(iii) *Sunflowers.* The sets $`\mathrm{supp}'D_i^\sigma`$ have at most $`2k`$ elements. As the values of $`D_i^\sigma`$ are in $`\{-2,\dots,2\}`$, each set occurs for at most $`5^{2k}`$ indices $`\sigma`$. Let $`R'=4k^2+7k+3`$. If $`R`$ is large enough, depending on $`k`$, the sunflower lemma of Erdős and Rado and the pigeonhole principle give for each $`i`$ a set $`P_i`$ of $`R'`$ indices, a core $`Y_i`$ with at most $`2k`$ elements and a function $`\kappa_i:Y_i\toℤ`$ such that for $`\sigma\in P_i`$: $`D_i^\sigma=\kappa_i`$ on $`Y_i`$, and the petals $`\mathrm{supp}'D_i^\sigma\setminus Y_i`$ are pairwise disjoint and nonempty. (At most one petal is empty, by incongruence, and it is dropped.) Extend $`\kappa_i`$ by 0 and let $`\pi_i^\sigma=D_i^\sigma-\kappa_i`$, $`N_0=N_o+\sum_i\kappa_i`$. Then $`|\mathrm{supp}'N_0|\le k+2k^2`$.

(iv) *Three points.* Choose three indices in $`P_1`$ whose petals do not meet $`\mathrm{supp}'N_0`$; this is possible, since at most $`k+2k^2\le R'-3`$ of the disjoint petals meet it. Then choose $`\rho_2\in P_2,\dots,\rho_k\in P_k`$ one after the other, so that each new petal avoids $`\mathrm{supp}'N_0`$, the three petals and the petals chosen before. These are at most $`(k+2k^2)+6k+2k(k-2)<R'`$ points for $`k\ge2`$, so this is possible. For each of the three choices of $`\rho_1`$ we have $`N_\rho\equiv N_0+\sum_i\pi_i^{\rho_i}`$ with disjoint supports modulo $`q'`$. Counting the $`k`$ points of $`\mathrm{supp}'N_\rho`$ we get $`k=|\mathrm{supp}'N_0|+\sum_{i=1}^k|\text{petal}_i|`$, and all $`k`$ petals are nonempty. So $`N_0\equiv0`$ and every petal is a single point. There $`\pi_1^{\rho_1}\equiv N_\rho=\pm1`$. Therefore $`h_1^{\rho_1}=z\pm g`$ with $`g\in H'`$ and $`z=h_1^1+c_1\langle\kappa_1\rangle`$. $`z`$ is the same for the three indices, and the three $`g`$ are different.

(v) *Counting.* Each good box gives three indices. By the pigeonhole principle, at least $`\lambda d^3`$ triples $`(h,h',h'')\in H^3`$, with $`\lambda=\frac12R^{-3}\eta_1^{R^k}`$, have the form $`(z+eg,\,z+e'g',\,z+e''g'')`$ with signs $`e,e',e''`$ and three different elements $`g,g',g''`$ of $`H'`$. Fix $`h,h'`$ that belong to at least $`\lambda d`$ of these triples. If $`h=z+eg=\tilde z+\tilde e\tilde g`$ and $`h'=z+e'g'=\tilde z+\tilde e'\tilde g'`$ are two representations of this kind, with $`g\ne g'`$ and $`\tilde g\ne\tilde g'`$, then $`eg-e'g'-\tilde e\tilde g+\tilde e'\tilde g'=0`$, and (F1) gives $`\{\tilde g,\tilde g'\}=\{g,g'\}`$. As $`\tilde z=h-\tilde e\tilde g`$, $`z`$ takes at most 4 values for the given pair $`h,h'`$. For one $`z`$ and one sign $`e''`$ at least $`\lambda d/8`$ elements $`h''`$ of $`H`$ are in $`z+e''H'`$. □

So $`T(2,2k,\eta)`$ holds with $`\theta=\lambda/8`$.

This uses neither the greedy choice of translates nor the splitting into classes with popular pairs in 3.2. Only the last counting step in (iv), $`k`$ nonempty disjoint supports in a set of $`k`$ points, is the same idea as in Step 3 there.

### D. Three or more sets (a variant of 3.3, not an independent proof)

Let $`s\ge3`$, let $`x_0`$ be a value with the smallest number $`b_0`$ of slots, $`b_1=a-b_0`$, and $`\rho_0,\rho_1`$ as in 3.3. Then $`b_0\le a/3\le(a-1)/2`$. Let $`W=\{w:\rho_0(u-w)>0\}`$ and $`T=\sum_{w\in W}\rho_1(w)`$. Then $`|W|\le d^{b_0}`$, $`r_\Sigma(u)\le b_0!\,T`$, and
```math
T^2\le|W|\sum_{w\in W}\rho_1(w)^2\le d^{b_0}\Bigl(b_1!\,T+\sum_w\beta(w)\Bigr),
```
where $`\beta(w)`$ counts the pairs $`(h,h')`$ that do not consist of inert pairs only. Hence $`T\le b_1!\,d^{b_0}+\bigl(d^{b_0}\sum_w\beta(w)\bigr)^{1/2}`$, and the threshold $`\rho_1(w)>2b_1!`$ is not needed.

To bound $`\sum_w\beta(w)`$, fix the decomposition of the $`2b_1`$ slots into $`i`$ inert pairs, $`p_2`$ other pairs and $`p`$ singles, $`2i+2p_2+p=2b_1`$, $`p+p_2\ge1`$. If $`p_2\ge1`$, Lemma 3.1 (i) gives at most $`C(a)d^{i+(p+p_2)/2}\le C(a)d^{b_1-1/2}`$. If $`p_2=0`$, then $`p\ge2`$ and all coefficients are $`\pm1`$. One value of $`x`$ gives at most $`p!\,d^i\le C(a)d^{b_1-1}`$ by Lemma 3.1 (ii). At least two and at most $`s-1`$ values give at most $`\eta''d^{i+p/2}=\eta''d^{b_1}`$ by induction; the condition on $`m`$ is $`2^{s'}p+2\le2^{s-1}\cdot2a+2=2^sa+2`$. So
```math
r_\Sigma(u)\le C(a)\Bigl(d^{-1/2}+(d^{-1/2}+\eta'')^{1/2}\Bigr)d^{a/2}.
```

**Conclusion.** A to D, together with Lemmas 2.2 and 3.1 and the block expansion, prove again: there are $`m,\theta,d_0`$ depending only on $`\delta`$ such that $`|\widehat{N^t}(\chi)|\le\delta`$ for all $`\chi\ne0`$, all $`t`$ and all finite $`X'`$.

## 5. Attempts to break the statements, computer tests

These are tests, not proofs (programs in `checks/layered-sets-b/`). They use double precision unless stated otherwise. "Bound $`B`$" means $`\max_{e\ne0}2^{-|e|}\max_{\chi'}|\int\chi'\prod\psi(S_x)^{(e_x)}|`$, the quantity that Lemma 4.1 bounds by $`\delta`$.

1. **`test_exact.py` (exact integer arithmetic).** $`\Gamma_1=𝔽_2^8`$, $`d=4`$, and $`\Gamma_1=𝔽_2^{10}`$, $`d=9`$; all $`\varepsilon_{xh},t_x=\pm1`$; $`|X|=1,\dots,9`$; $`X`$ quasi-independent modulo $`\Gamma_1`$ with images in $`ℤ_M`$, $`M=\max(8,2^{|X|})`$. In 179 examples all coefficients of $`N^t`$ are at most $`B`$, $`\int N^t=1`$, and the coefficients on $`\Gamma_1\setminus\{0\}`$ are 0. For random free fibres the largest coefficient found is the same fraction for every $`|X|`$ from 1 to 9: $`\frac3{16}`$ for $`d=4`$ and $`\frac{91}{768}`$ for $`d=9`$, equal to $`B`$. The formula for the mean over $`t`$ of $`\int p^tN^t`$ and its lower bound hold in 48 further cases. For one free set of type 2 with real signs, $`\sqrt d\,\max_w|\int w\,\psi(S)|`$ falls from 0.750 ($`d=4`$) to 0.683 ($`d=1600`$).
2. **`test_products.py`.** 288 random examples with $`|X|=3,4,5`$, dual groups built from $`ℤ_2,ℤ_3,ℤ_4,ℤ_5,ℤ_6`$, cyclic and mixed groups. All coefficients of $`N^t`$ for five values of $`t`$ are at most $`B`$, and equality occurs, so the bound cannot be improved in this form. $`\int N^t=1`$ and, for $`|X|=3`$, the formula for the mean over $`t`$ hold up to $`10^{-14}`$.
3. **`test_uniform.py`.** $`X`$ quasi-independent but mostly not independent modulo $`\Gamma_1`$, $`d=6`$. The largest coefficient is 0.083 and 0.086 for $`|X|=1,2`$ and between 0.150 and 0.179 for $`|X|=3,\dots,9`$. *Negative control:* with a relation $`y_3=y_1+y_2`$ modulo $`\Gamma_1`$ one gets $`\int N^t=\frac{33}{32}`$ and the value $`\frac54`$ in (0.2). So the hypothesis on $`X`$ is really used.
4. **`test_mixed.py`.** Fibres $`\{a_i\},\{b_i\},\{a_i+b_i\},\{a_i-b_i\}`$ (or $`\{a_i+b_{i+1}\}`$ for $`q=2`$): pairwise overlap 1, but algebraically dependent. For $`d\le10`$ ($`q=2`$), $`d\le6`$ ($`q=3`$), $`d\le5`$ ($`q=4`$), $`d\le4`$ ($`q=5`$), $`\sqrt d`$ times the largest mixed integral is at most 0.91, 0.46, 0.63, 0.45 for $`|I_0|=1,2,3,4`$. *Negative control:* two equal fibres with equal coefficients give 0.50 to 0.78 for $`|I_0|=2`$, without decay. So large overlaps must be removed.
5. **`test_section5.py`.** Section 5 as a whole, one random choice of fibres, $`\varepsilon`$ and $`t`$ per case, $`|X|=40>\log|\Gamma_1|`$. The largest coefficient falls from 0.2538 ($`d=3`$) to 0.1443 ($`d=9`$) for $`\Gamma_1=𝔽_2^{10}`$, and from 0.2185 ($`d=4`$) to 0.1235 ($`d=12`$) for $`\Gamma_1=𝔽_2^{12}`$. The mean over $`t`$ of $`\int p^tN^t`$, divided by $`\sqrt d\,\sup_g\sum_x|S_x(g)|`$, stays between 0.164 and 0.180. This is the mechanism of the proof.
6. **`test_combinatorics.py`.** Step 3 of Lemma 4.1 by brute force in 150 cases (types 2, 3, 4, 5, $`\infty`$): the block decomposition is exact and all inequalities hold. (4.2): $`\sqrt k\,|𝒥|\le1.90`$ for eight patterns of exponents, $`4\le k\le10`$, up to six sets $`I_0`$ each. $`\int\min(|S|,|S|^2)\ge0.68`$ in all examples (the note claims $`\frac14`$). Lemma 4.3 (ii) to (iv) for $`k=2,3`$: all formulas confirmed.
7. **`test_lemma42.py` (grids, approximate).** $`k\le6`$: $`\sqrt k`$ times the largest integral is at most 1.00, 0.78, 0.75, 0.38 for $`|I_0|=1,2,3,4`$; the integrals are not monotone in $`k`$. Control with all $`S_x`$ equal: 0.65 to 0.68 for $`|I_0|=2`$, without decay.
8. **`test_counting.py` (exact counts for $`𝔽_2^n`$; generic torsion-free sets are mapped to $`ℤ_p`$, $`p=2^{61}-1`$, which can only increase the counts).** $`\max_ur_\Sigma(u)/d^{a/2}`$ for $`d=6,12,24,48`$: it falls for all families with overlaps at most 2, for example 0.408, 0.289, 0.204, 0.144 for $`\{a_i\},\{b_i\},\{a_i+b_i\}`$ with one slot each. For two equal sets with two slots each it grows from 1.67 to 1.96.
9. **`test_prob.py`.** The tail estimate of 5.3 against exact hypergeometric sums (70 cases) and the proportion in 5.2 (45 cases, rational arithmetic): no violation. The constants $`5`$, $`5e^{-4}`$, $`\frac1{24}`$ and $`c_*=\frac1{128}(L+4)^{-1/2}`$ are right.

**Consistency with the classical case.** If $`\Lambda`$ is a Sidon set with constant $`𝒮`$, the inequality of Corollary E1 holds with $`K=C𝒮^2(L+1)`$: for $`E=\bigcup_{x\in X_0}\Lambda\cap(x+W)`$ test $`\sum_{\gamma\in E}\gamma`$ against $`k=|W|𝟏_{W^\perp}\prod_{x\in X_0}(1+\mathrm{Re}\,x)`$. Here $`\int k=1`$, $`\hat k\ge\frac12`$ on $`X_0+W`$, $`\|k\|_\infty\le2^{|X_0|}|W|`$, and Rudin's inequality $`\|f\|_p\le C𝒮\sqrt p\,\|f\|_2`$ with $`p\approx|X_0|+\log|W|`$ gives $`|E|\le C𝒮^2(|X_0|+\log|W|)`$. So Theorem E does not contradict the known case.

## 6. Findings

There is no finding that affects the correctness of a statement or of a proof. The following remarks are optional; all of them concern only the wording.

1. *Lemma 4.1, first line of the proof.* "Fix an integer $`r_0\ge1`$ with $`2^{-r_0}\le\delta`$." To make "depending only on $`\delta`$" literal: "Let $`r_0`$ be the smallest integer $`r\ge1`$ with $`2^{-r}\le\delta`$."
2. *Theorem 3.2.* Lemma 4.1 chooses $`m`$ before $`\eta`$. This is allowed because $`\theta(a,\eta)`$ and $`d_0(a,\eta)`$ do not depend on $`m`$, which the statement says only implicitly. Add: "The numbers $`\theta`$ and $`d_0`$ do not depend on $`m`$."
3. *Lemma 4.1, Step 1.* The duality argument with complex measures gives a complex polynomial. Add: "(take the real part)".
4. *Section 5.4.* The passage from $`S_x`$ to $`S_x^\circ`$ changes the character. Write: "So the inequality follows from Lemma 4.1, applied to the sets $`H''_x-v_x`$ and the character $`\chi'+\sum_{x\in I_0}e_xv_x`$."
5. *After Theorem E.* One could add: "For $`|X|=1`$ the theorem is trivial, since $`n(H)\ge\log|H|`$. It is empty if $`|\Gamma_1|<K`$."
6. *Sections 5.2 and 5.3.* $`R`$ is a set of indices in 5.2 and a subset of $`H^1_x`$ in 5.3. Another letter in 5.3 would help.
7. *Proposal for the sheet, "Method".* "If translates of two fibres had a large overlap for many pairs" is loose. Precise: "If one fibre had a large overlap with translates of $`\pm`$ many other fibres".

**Rest of the note (one reading).** The value $`c=\frac1{128}(L+4)^{-1/2}`$ in Remark 3 of Section 6 agrees with $`c_*`$. The finite form stated there follows from the proof, because (S) enters only through (0.5). Apart from remark 7, the summary, the plan of the proof and the proposed text for the sheet do not claim more than is proved. Fact 2 of `NOTE-BOUNDED-EXPONENT.md` is Corollary E1.

## 7. What I did not check

The statements on literature and novelty in Section 7 of the note, the text of [B], and the proofs in `NOTE-BOUNDED-EXPONENT.md`. Rudin's inequality in Section 5 is quoted as well known; it is used only for a plausibility check.
