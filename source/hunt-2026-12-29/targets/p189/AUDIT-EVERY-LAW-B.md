*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `RESULT-EVERY-LAW.md` (Section 5). The findings are corrected in the published version. sha256 of the original report: 1fd5ee4f14a0aa1b102f34f11e35c7e925b340a0d91a49159d7dad1c8d79e43e.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# Audit of `RESULT-EVERY-LAW.md`: Section 5 (small denominators) and Proposition C

**Object.** `RESULT-EVERY-LAW.md` in its first version, sha256 `322d5b84…cb61e001`. Checked part: Section 5 completely (Lemmas 6, 7, 8, Sections 5.4 to 5.6, Claims 1 and 2, proof of Proposition C, the three remarks after it), and in Section 0 the statement of Proposition C and "The idea of Proposition C".

**Taken as given:** Propositions A and B, Corollary A, Lemmas 1 to 4 (referee A). I checked that they are used with the right hypotheses and constants. Lemma 5 is also given, but I derived it again, because its signs and the definitions of $`u^+,u^0,𝔤`$ matter for Claims 1 and 2; it is correct.

**Not checked:** Sections 6 to 9, the notes [G], [M], [O], [R], and the claim that Proposition C is new.

## 1. Verdicts

| Item | Verdict | Remarks |
|---|---|---|
| Lemma 6 (two energies) | VALID | |
| Lemma 7 (products of diagonal matrices) | VALID | wording: E3, E4 |
| Lemma 8 (many energies) | VALID | |
| 5.4 (parameters, typical potentials) | VALID | |
| 5.5, statements (i) to (v) | VALID | |
| 5.6, Claim 1 | VALID | wording: E5 |
| 5.6, Claim 2 | VALID | |
| Proposition C (statement in Section 0, proof in Section 5) | VALID | |
| "The idea of Proposition C" (informal text in Section 0) | VALID | wording: E1, E2 |
| Remarks (1) to (3) after the proof | VALID | |
| **The part as a whole** | **VALID** | given Propositions A, B and Lemmas 1 to 5 |

I found no error and no gap, no constant that is used before it is chosen, and no hidden genericity or smallness assumption. For the step that I consider most critical (Lemma 7) Section 5 below gives a complete second proof by another method; Section 6 gives a second proof of (5.1).

## 2. Findings

All findings are editorial. None of them affects a proof.

**E1.** *Section 0, idea of Proposition C.* "cut the interval at points $`z_1<z_2<\dots<z_J`$". With $`J`$ cuts there are only $`J-1`$ steps, but the bound $`(1-\frac cm)^J`$ needs $`J`$ steps; the proof uses $`J+1`$ cuts. Seriousness: none (informal text). Corrected text: "cut the interval at points $`z_1<z_2<\dots<z_{J+1}`$ to the right of $`y_0`$".

**E2.** *Same paragraph*, "with a probability at least $`\frac cm`$, whatever happened before". Claim 1 proves this if the eigenvalues of the operator to the left of $`z_j`$ have gaps at least $`\gamma`$ (event $`ℰ_j`$). Corrected text: "whatever happened before, as long as the eigenvalues of the operator on $`[b-R,z_j]`$ have gaps of at least a fixed power of $`\frac1R`$".

**E3.** *5.2, introduction.* "one can choose $`q-1`$ indices $`k`$": they have to be different, otherwise the proportion $`2^{-(q-1)}`$ does not follow in this way. This is possible, because there are many $`k`$ for every pair. Corrected text: "one can choose $`q-1`$ different indices $`k`$". (The sentence is not used in the proof.)

**E4.** *Proof of the second inequality in (5.6).* If $`v`$ belongs to both ellipsoids, one also needs $`v\in𝖰\vee𝖰'`$, so that the right-hand side is 2. Corrected text: "If $`v`$ belongs to both, then $`v\in𝖰\vee𝖰'`$, because $`𝖰\le𝖰\vee𝖰'`$, and with $`y=𝖶^{-1}v`$ …".

**E5.** *5.6, "Then $`ℬ_j\in𝔉_{j+1}`$".* The reason is not given. One can add: "because $`\psi_\lambda(z_j)^2=P_{[-R,z_j-1]}(\lambda)/P_{[-R,z_j]}'(\lambda)`$ (notation of (2.3), derivative with respect to $`e`$) and the ordered eigenvalues are continuous functions of the potential; the same formula gives $`𝔤_\lambda`$".

## 3. Line-by-line check

### 3.1 Lemma 6
- (5.2), (5.3): $`𝖱`$ is a representation, and the product telescopes to $`P_{k_l}\cdots P_{k_1}`$ with increasing $`k_i`$. The map $`X\mapsto𝖱_b^{-1}X𝖱_b`$ on the 81-dimensional space has determinant $`\det(𝖱_b)^{-9}\det(𝖱_b)^{9}=1`$, so the constant coefficient in Cayley–Hamilton is $`\pm1`$, and one can solve for $`P_k`$ with bounded coefficients.
- $`𝖩𝖥𝖩^{-1}=-𝖤`$, $`𝖩𝖤𝖩^{-1}=-𝖥`$, $`U_y𝖥U_y^{-1}=𝖥+y𝖧-y^2𝖤`$; hence $`\ell_1,\ell_2`$ as stated, $`\frac12[\ell_0-\ell_2,\ell_1]=\frac12d𝖱(y[𝖧,𝖤],y'[𝖧,𝖤])=d𝖱(y𝖤,y'𝖤)`$, and $`(\lambda-\lambda')d𝖱(𝖤,0)=\frac12[\ell_0-\ell_2,\ell_1]+y'\ell_1`$. All correct. The only loss is one factor $`\gamma^{-1}`$ for each use of $`d𝖱(\cdot,0)`$, $`d𝖱(0,\cdot)`$.
- Step 3: outer tensor product of two irreducible modules, Burnside over $`ℂ`$, then real span because the operators are real. The substitution "$`P_{-j_i}`$ by $`P_k`$, $`81(i-1)\le k<81i`$" makes all products ordered; $`h=81\nu_1`$. The rank-one operator $`X`$ exists by Hahn–Banach.
- Step 4: degree at most 4 in each $`w_j`$ is right (2 from $`\zeta`$, 2 from $`\zeta'`$); $`\|Q\|_2=0`$ implies $`Q=0`$ on $`(\mathrm{supp}\,\varrho)^h`$ by continuity; Paley–Zygmund gives $`p_2=\frac1{4C'^2}`$. So $`h`$ is absolute, and $`p_2,c_5,C_8`$ depend only on $`\varrho`$.

### 3.2 Lemma 7
- (1) $`𝗇_{𝖰}`$ is the stated convolution; $`\int_s^\infty𝗇_{𝖰}=\log\det(1+e^{-s}𝖰)`$; $`\partial_i\partial_j𝖿=-e^{-2s}\langle𝗐_i,(\cdot)^{-1}𝗐_j\rangle^2\le0`$, and the two increments are compared in the right direction.
- (2) $`𝗉(q-1)=1-\frac{q+1}{2q^2}`$. In (5.7) the decomposition into three terms is an identity; $`𝗉'(𝗇'(s))`$ is non-decreasing and positive, so the integration by parts gives a nonnegative first term; the second term costs at most $`\frac1q\int(𝗇(s-c)-𝗇(s))ds=c`$.
- (3) $`𝖰_T\in𝒬_g`$, both new ellipsoids are in $`𝒬_g`$; (5.8) needs $`𝗅+\frac12\log2+2n_0𝗅\le4n_0𝗅`$, true for $`n_0,𝗅\ge1`$. It holds for every fixed $`k\in𝖪_{g+1}`$.
- (4) $`\int_0^1\frac{e^y}{(1+e^y)^2}dy=0.2310…\ge\frac15`$; at most $`2q-1`$ intervals, the short ones contribute at most $`2q(2q-1)`$.
- (5) The Lagrange product is the projection $`𝖤_i`$, also if some $`k(j)`$ coincide. $`\|𝖰^{-1/2}𝖤_i𝖰^{1/2}\|^2=𝖰_{ii}(𝖰^{-1})_{ii}`$. $`k`$ depends on $`𝖰`$, not on $`T`$. The $`\rho_i`$ are the eigenvalues of $`𝖬𝖬^T`$ and do not depend on $`T`$. $`\ell_T\ge\frac{𝖫_1}q-4q𝗅`$ needs $`𝗅+1\le q𝗅`$, true for $`q\ge2`$. The last step needs $`𝖫_1\ge1600q^3n_0𝗅`$; we have $`20000m^4n_0𝗅`$.
- (6) Correct; $`s_->-𝖫_0`$ holds because $`𝖫_0=8m𝖫_1`$.
- (7) $`n\frac{𝖫_1}{400q^3𝖫_0}=(m/q)^3\ge1`$. The bound of $`𝖥(𝖰)`$ is correct (I obtain $`(1-\frac1{2q})𝖫_0+\frac74h_n+\log2q+1.04`$). $`𝖫_1+3h_n+2\log2q+2\le2𝖫_1`$. The final value is $`1-\frac1{2q}+\frac1{4m}\le1-\frac1{4q}`$.

### 3.3 Lemma 8
- *Resampling.* For every fixed $`S`$, $`w^S`$ has the law of $`w`$; $`\tilde S`$ is independent of $`(w,w')`$; this gives (5.10). The event $`𝒢`$ and the numbers $`\vartheta_{ik},b_i,Z_i`$ depend only on $`(w,w')`$, so Lemma 7 is used for fixed $`(w,w')\in𝒢`$, with $`\tilde S`$ as the only randomness.
- (5.11), (5.12): Wronskians, correct with signs.
- *Hypotheses of Lemma 1.* Lemma 1(c) needs $`\delta\ge M_0^{-n}`$: $`\delta_0=N^{-𝖺_0}\ge M_0^{-d}`$ since $`d\ge𝖺_0\log N`$ and $`\log M_0>1`$, and the last interval has $`G-y\ge𝖺_0\log N`$ points. In (G3) one needs $`\delta=M_0\delta_0`$, as stated. In (G2) to (G4) the two vectors are always independent, or one of them is fixed ($`𝐜_i`$).
- (G6): $`𝒟_k\in𝔄_{k+1}`$, $`ℙ(𝒟_k'|𝔄_k)\ge c_0p_2`$; $`\|f\|\ge d_0^2\delta_0^4M_0^{-4}`$; $`\frac{m^2}2\cdot3200m^4\cdot\frac{c_0}{12800m^6}=\frac{c_0}8`$. Altogether $`ℙ(𝒢)\ge c_0-\frac{c_0}8-CmrN^{-2}\ge\frac{c_0}2`$, because $`mr\le Cm^6`$ and $`N\ge C_{11}m^3`$.
- Step 4: the formula for $`T`$ is $`\det T=1`$ written out; the induction for $`𝗁_k`$ is correct; (5.14), (5.15) with $`(1-x)^{-2}-1\le3x`$ for $`x\le\frac1{12}`$.
- Steps 5, 6: the error $`m\frac{3\varepsilon_1}{\delta_0}\Theta_*^r`$ is at most half of the main term $`\frac12e^{-𝖫_0/2}`$ by (5.9). (5.9) can be satisfied, because $`r\log\frac{2M_0}{\delta_0}`$, $`r\log\Theta_*`$, $`𝖫_0`$ are $`O(m^5\log(2m)\log N)`$ and do not contain $`d`$. The lower bound of $`|b_{i_0}|`$ is correct. $`c_{10}=\frac{c_0}{16}`$.

### 3.4 Sections 5.4 to 5.6
- *Order of choice:* $`𝖺_1,\gamma\to C_{11}(𝖺_1)\to𝖺_2,𝖺_3\to𝖺_4,G,\eta\to J\to C_*`$. No circularity. (5.17) and (5.18) can be satisfied: the exponents $`𝖺_2,𝖺_3`$ are $`O(m^{10})`$, and $`\eta=e^{-g_2G}`$ with $`G=𝖺_4m^{10}\log N`$.
- *Typical potentials.* (T1) to (T3) are counted over all $`y_0`$ and $`j`$: the sum is at most $`CN^{-A-2}`$.
- (i) to (v): all constants are correct (for example $`2(\eta+\frac{2\eta}\gamma)\le\frac{6\eta}\gamma\le\frac\gamma8`$; $`\mathrm{dist}(E,\sigma(H_{\Lambda_j^+}))\ge\frac{3\gamma}4`$). In (iii), $`\varphi(z_{j+1})=-\varphi(z_j)\langle\delta_{z_{j+1}},(H_{\Lambda_j^+}-E)^{-1}\delta_{z_j+1}\rangle`$, and each $`\chi_l`$ is small at one of the two end points.
- *Claim 1.* Conditionally on $`𝔉_j`$ everything in (5.19) except $`u^+_\lambda,u^0_\lambda`$ is fixed, $`|𝔤_\lambda|\le\frac1\gamma`$, $`\max|\beta_\lambda|\ge\omega>0`$. Lemma 8 applies with $`𝖺=𝖺_1`$.
- *Claim 2.* The three terms are each at most $`N^{-𝖺_2-1}\omega_j`$: $`\kappa`$ by (iv) and (5.18), $`\frac{2m}\gamma\omega_{j+1}`$ by (iii), $`\frac{8m}{\gamma^3}\omega_j^2`$ by (i) and (5.17).
- *End.* $`ℙ(\bigcapℬ_j)\le(1-\frac{c_{10}}m)^J\le N^{-A-2m-3}`$, and $`N(2N+1)^m\le N^{2m+1}`$.
- *Reduction to $`\varepsilon=1`$:* the combination is multiplied by $`\varepsilon`$; this is absorbed in $`C_*`$.

## 4. Answers to the special questions

**(a) Lemma 7.** Derived again completely, see 3.2, and proved a second time in Section 5. Coefficients $`b_i`$ of very different size are covered (every unit vector $`b`$ is allowed, the slab ellipsoid in (7) treats them all). For complex $`b`$ apply the lemma to the real or the imaginary part (a factor $`\frac1{\sqrt2}`$); in Lemma 8 all $`b_i`$ are real. Equal rows are excluded by the hypothesis; without it the lemma is false ($`b=(1,-1)/\sqrt2`$), and (G6) is exactly what excludes them. $`q=1`$ is trivial and treated separately. I could not break the lemma by examples or by programs.

**(b) Lemma 8.** See 3.3. The proportion $`\frac1{4q}`$ comes only from Lemma 7, the factor $`\frac12`$ from the choice between $`S`$ and $`S\cup\{r+1\}`$, and $`\frac{c_0}2`$ from $`𝒢`$; so $`c_{10}`$ depends only on $`\varrho`$. The exponent $`C_{11}m^{10}`$ comes from $`M_0^{2y}`$ with $`y=(r+1)(d+1)=O(m^9(\log2m)^2\log N)`$.

**(c) Parameters.** $`𝖺_1,\gamma,C_{11},𝖺_2,𝖺_3,𝖺_4,G,\eta,J,C_*`$ depend on $`A`$; $`c_{10}`$ does not. $`R\ge C_*m^{13}`$ is used to put $`J+1=O(m^2\log N)`$ blocks of length $`G=O(m^{10}\log N)`$ between $`y_0`$ and $`R`$, and to make $`N`$ large.

**(d) From cut to cut.** Close eigenvalues of one operator are excluded by (T1). All centres in $`\mathrm{supp}\,k`$ are at most $`y_0`$, so their distance from every cut is at least $`G`$. Other eigenvectors may have their centre near a cut; they enter only through $`|𝔤_\lambda|\le\frac1\gamma`$. Several $`k_i`$ near $`y_0`$, or $`\psi_\lambda(z_j)^2`$ of very different size, need no special treatment, because Lemma 8 allows all $`\beta`$. Injectivity of $`k\mapsto𝐤^{(1)}`$ is not needed: the union bound runs over all fixed pairs $`(y_0,𝐤^{(1)})`$.

**(e) Conditioning.** $`ℬ_j`$ depends only on $`(V_x)_{x\le z_{j+1}}`$. The combination $`𝐤^{(j)}`$ is defined from the left part only, not from $`E_i,x_i`$, which depend on the whole potential. Claim 1 would be meaningless otherwise; the text does this correctly. The union costs $`N^{2m+1}`$, the gain is $`N^{-A-2m-3}`$.

**(f) Use of $`|x_i-b|\le\frac R2`$.** Only $`x_i\le b+\frac R2`$ is used, and only once: $`z_{J+1}\le R-2`$. Combinations with $`\sum k_i=0`$ are not special (the energy is never shifted in the proof). For a single $`k_i\ne0`$ the claim $`|E_i|\ge\kappa`$ is proved by the same argument with $`q=1`$, for every distribution, including the symmetric Bernoulli distribution; it is weaker than Lemma 4 at $`e=0`$. The energy 0 is not exceptional, because $`q_0`$ in (1.4) does not depend on the energy. An exact eigenvalue 0 has positive but exponentially small probability (Section 7).

**(g)** Section 7.

**Other attempts to break the proof.** (1) Long constant stretches of a Bernoulli potential: they have length $`O(\log R)`$, and exact relations between the eigenvalues of the isolated stretch are destroyed by its surroundings; to keep a combination below $`\exp(-Cm^{12}(\log R)^2)`$ all $`J`$ blocks would have to cooperate, which is what the proof excludes. (2) $`w_{𝗑_k}=w'_{𝗑_k}`$ with positive probability (Bernoulli): then $`\vartheta_{ik}=1`$ for all $`i`$; this is allowed, (G6) needs one good $`k`$ per group. (3) A denominator $`u^0+𝔤u^+=0`$ with positive probability: $`X=\infty`$ counts as "not small", and in Claim 2 Lemma 5 shows that it does not occur. (4) $`𝔤`$ large: $`𝔪=1/(𝔤+u^0/u^+)`$ has a spread of order $`𝔤^{-2}`$; this is the factor $`N^{2𝖺}`$ in Step 6.

## 5. Second derivation of the critical step (Lemma 7)

This proof does not use the submodularity in (5.6), the function $`𝗉`$, the functional $`𝖥`$, (5.7), (5.8) or step (4). It takes from the text only the projection argument in step (5), the simple estimate in step (6) and the ellipsoid in step (7). The powers of $`m`$ are worse.

**Lemma 7\*.** *Let $`1\le q\le m`$, $`m\ge2`$, $`n_0\ge1`$, $`𝗅\ge1`$, $`n=82000\,m^7`$, $`r=nn_0`$, and let $`\vartheta_{ik}`$, $`S`$ be as in Lemma 7, with this $`n`$. Put $`𝖫_1=328000\,m^7n_0𝗅`$ and $`𝖫_0=24m𝖫_1`$. Then $`ℙ(|\sum_ib_i\prod_{k\in S}\vartheta_{ik}|\ge\frac12e^{-𝖫_0/2})\ge\frac1{2q}`$ for every unit vector $`b`$.*

*Proof.* For $`q=1`$ the sum is at least $`e^{-r𝗅}`$ and $`r𝗅=\frac14𝖫_1`$. Let $`q\ge2`$. Use $`\Theta_T,𝗏_g`$, $`h_g=2gn_0𝗅`$, $`𝒬_g`$, $`𝖧`$ and "$`v\in𝖰`$" as in the text; $`h_n=\frac12𝖫_1`$. Let $`\pi_g(𝖰)=ℙ(𝗏_g\in𝖰)`$ and $`M(𝖰)=\log\det𝖰+q𝖫_0`$. On $`𝒬_g`$ we have $`M\ge0`$.

*1. Two ellipsoids.* For $`𝖰_1,𝖰_2\in𝒬`$ let $`𝖠_+=𝖰_1+𝖰_2`$ and $`𝖠_-=2(𝖰_1^{-1}+𝖰_2^{-1})^{-1}`$. Then $`1_{v\in𝖰_1}+1_{v\in𝖰_2}\le1_{v\in𝖠_+}+1_{v\in𝖠_-}`$: we have $`𝖰_1,𝖰_2\le𝖠_+`$, and if $`v`$ is in both, $`\langle v,𝖠_-^{-1}v\rangle=\frac12(\langle v,𝖰_1^{-1}v\rangle+\langle v,𝖰_2^{-1}v\rangle)\le1`$. Since $`𝖰_1^{-1}+𝖰_2^{-1}=𝖰_1^{-1}(𝖰_1+𝖰_2)𝖰_2^{-1}`$,
```math
\det𝖠_+\det𝖠_-=2^q\det𝖰_1\det𝖰_2,\qquad\frac{\det𝖠_+}{\det𝖠_-}=\prod_i\frac{(1+\rho_i)^2}{2\rho_i},
```
where $`\rho_i`$ are the eigenvalues of $`𝖰_1^{-1}𝖰_2`$. Every factor is at least 2 and at least $`\frac1{2\rho_i}`$.

*2. One group.* Let $`𝖰\in𝒬_{g+1}`$, $`k\in𝖪_{g+1}`$. For $`T\subset𝖪_{g+1}\setminus\{k\}`$ let $`𝖠^T_\pm`$ be formed with $`𝖰_1=𝖰_T`$, $`𝖰_2=𝖰_{T\cup\{k\}}`$, $`𝖰_T=\Theta_T^{-1}𝖰\Theta_T^{-1}`$. Then $`𝖠_\pm^T\in𝒬_g`$, $`\|𝖠_\pm^T\|\le2e^{2n_0𝗅}\|𝖰\|`$, and by 1
```math
\pi_{g+1}(𝖰)\le\text{mean over }T\text{ of }\tfrac12\bigl(\pi_g(𝖠_+^T)+\pi_g(𝖠_-^T)\bigr),\qquad\Bigl|\tfrac12\bigl(M(𝖠_+^T)+M(𝖠_-^T)\bigr)-M(𝖰)\Bigr|\le e_0:=2qn_0𝗅,
```
because the difference is $`\frac q2\log2-2\log\det\Theta_T-\log\det\Theta_k`$, at most $`\frac q2\log2+2q(n_0-1)𝗅+q𝗅`$.

*3. If* $`\log𝖧(𝖰)\ge𝖫_1`$, the projection argument of step (5) of the text gives $`k\in𝖪_{g+1}`$ such that for all $`T`$ the smallest $`\rho_i`$ is at most $`e^{-2𝗌}`$, $`𝗌=\frac{𝖫_1}{2q}-𝗅-1\ge\frac{𝖫_1}{4q}`$. By 1, $`\frac12(M(𝖠_+^T)-M(𝖠_-^T))\ge\frac12\log(2^{q-1}\cdot\frac12e^{2𝗌})\ge𝗌`$.

*4. If $`\log𝖧(𝖰)<𝖫_1`$ and* $`𝖰\in𝒬_g`$, then $`\pi_g(𝖰)=0`$, or all $`𝖰_{ii}\ge e^{-h_g}`$, $`\mathrm{tr}\,𝖰^{-1}\le qe^{𝖫_1+h_g}`$ and so $`M(𝖰)\ge M_*:=q(𝖫_0-𝖫_1-h_n-\log q)`$.

*5. A random process.* Start with $`𝖰^{(0)}=e^{h_n-𝖫_0}bb^T+2qe^{h_n}(1-bb^T)\in𝒬_n`$. Let $`𝖰^{(t)}\in𝒬_{n-t}`$ be given. If $`t=n`$ or $`\log𝖧(𝖰^{(t)})<𝖫_1`$, stop, $`\tau=t`$. Otherwise take $`k`$ from 3, a random $`T`$ and a random sign, and let $`𝖰^{(t+1)}=𝖠_\pm^T\in𝒬_{n-t-1}`$. By 2 and 4
```math
\pi_n(𝖰^{(0)})\le𝔼\,\pi_{n-\tau}(𝖰^{(\tau)})\leℙ(\tau=n)+ℙ(M(𝖰^{(\tau)})\ge M_*).
```
Let $`M_t=M(𝖰^{(t)})`$. We have $`\|𝖰^{(t)}\|\le2^ne^{h_n}\cdot2qe^{h_n}`$ and $`n\log2\le h_n`$, so $`0\le M_t\le K:=q(𝖫_0+3h_n+\log2q)`$. By 2 and 3, before the process stops, $`𝔼[M_{t+1}|\text{past}]\le M_t+e_0`$ and $`𝔼[M_{t+1}^2|\text{past}]\ge M_t^2-2Ke_0+𝗌^2`$. Hence
```math
𝔼M_\tau\le M_0+ne_0=M_0+qh_n,\qquad n\,ℙ(\tau=n)\,(𝗌^2-2Ke_0)\le K^2.
```

*6. Numbers.* $`K\le1.05\,q𝖫_0=25.2\,qm𝖫_1`$. $`2Ke_0\le\frac12𝗌^2`$, because $`𝖫_1\ge3226\,mq^4n_0𝗅`$. So $`ℙ(\tau=n)\le\frac{(25.2\,qm𝖫_1)^2\cdot32q^2}{n𝖫_1^2}\le\frac{20322\,m^2q^4}n\le\frac1{4q}`$. Moreover $`M_0=(q-1)𝖫_0+qh_n+(q-1)\log2q`$, and by Markov's inequality
```math
ℙ(M_\tau\ge M_*)\le\frac{(q-1)𝖫_0+2qh_n+(q-1)\log2q}{q(𝖫_0-𝖫_1-h_n-\log q)}\le\Bigl(1-\frac1q\Bigr)\Bigl(1+\frac{3.6}{23.2\,m}\Bigr)\le1-\frac1q+\frac1{4q}.
```
So $`ℙ(𝗏_n\in𝖰^{(0)})\le1-\frac1{2q}`$, and $`𝗏_n\notin𝖰^{(0)}`$ implies $`|\langle b,𝗏_n\rangle|>\frac12e^{-𝖫_0/2}`$ as in step (7) of the text. $`\square`$

*Consequence.* With Lemma 7\* in place of Lemma 7 the rest of Section 5 works, if only the parameters are changed: in Lemma 8 $`n_0=\lceil\frac1{p_3}\log\frac{328000m^9}{c_0}\rceil`$ and $`N\ge C_{11}m^5`$; then $`d=O(m^8\log(2m)\log N)`$, $`y=O(m^{16}\log N)`$, $`G=O(m^{16}\log N)`$, $`(J+1)G=O(m^{18}(\log N)^2)`$. This proves Proposition C with $`R\ge C_*m^{19}`$ and $`\kappa\le\exp(-C_*m^{18}(\log R)^2)`$. So Proposition C, up to the powers of $`m`$, does not depend on the argument with $`𝗉`$ and $`𝖥`$.

## 6. Second derivation of (5.1) (the algebraic part of Lemma 6)

For $`p=(\zeta,\zeta')`$ let $`\delta_p\in𝒫^*`$, $`\delta_p(f)=f(p)`$, and let $`T_v`$ be the linear map of $`𝒫^*`$ with $`T_v\delta_{(\zeta,\zeta')}=\delta_{(A_\lambda(v)^T\zeta,A_{\lambda'}(v)^T\zeta')}`$. Let $`W_h`$ be the span of the functionals $`f\mapsto f(A_\lambda(w)^T\xi,A_{\lambda'}(w)^T\xi')`$, $`w\in\{a,b\}^h`$. Then $`W_{h+1}=T_aW_h+T_bW_h`$, so $`\dim W_h`$ does not decrease; it is at least 1.

*If $`\lambda\ne\lambda'`$ and $`\dim W_h=\dim W_{h+1}=\dim W_{h+2}=\dim W_{h+3}`$, then $`W_{h+1}=𝒫^*`$.* Indeed, then $`W_{l+1}=T_aW_l=T_bW_l`$ for $`l=h,h+1,h+2`$. So $`u=T_aT_b^{-1}`$ maps $`W_{h+1}`$, $`W_{h+2}=T_bW_{h+1}`$ and $`W_{h+3}=T_b^2W_{h+1}`$ onto themselves, and $`W_{h+1}`$ is invariant under $`u`$, $`T_b^{-1}uT_b`$, $`T_b^{-2}uT_b^2`$. With $`A_\lambda(b)^T=𝖩^{-1}e^{y𝖥}`$, $`y=\lambda-b`$, $`y'=\lambda'-b`$, these are the exponentials of $`(a-b)`$ times
```math
D(𝖤,𝖤),\qquad-D(𝖥,𝖥),\qquad D(𝖤+y𝖧-y^2𝖥,\ 𝖤+y'𝖧-y'^2𝖥),
```
where $`D`$ is the representation of $`{𝔰𝔩}_2\oplus{𝔰𝔩}_2`$ on $`𝒫^*`$. These operators are nilpotent, so $`W_{h+1}`$ is invariant under them (logarithm of a unipotent operator), hence under $`\frac12[\,\cdot\,,\cdot\,]`$ of (third minus first) with $`D(𝖥,𝖥)`$, which is $`-D(y𝖥,y'𝖥)`$. As $`y\ne y'`$, it is invariant under $`D(𝖥,0)`$, $`D(0,𝖥)`$, and by commutators with $`D(𝖤,𝖤)`$ under the whole Lie algebra. $`𝒫^*`$ is irreducible, so $`W_{h+1}=𝒫^*`$.

So the dimension grows at least once in three steps until it is 9, and $`W_{24}=𝒫^*`$ for all $`\lambda\ne\lambda'`$ and all $`\xi,\xi'\ne0`$. The Gram determinant of the $`2^{24}`$ functionals is a polynomial in $`(\lambda,\lambda',\xi,\xi')`$, nonnegative, and on the compact set $`𝖨^2\times(S^1)^2`$ it vanishes at most for $`\lambda=\lambda'`$. By Łojasiewicz's inequality it is at least $`c|\lambda-\lambda'|^C`$, and so is the smallest eigenvalue of the Gram matrix, because the others are bounded. This gives (5.1) with $`h=24`$, without Burnside's theorem and without ordered products. (In exact tests $`h=4`$ or $`5`$ is always enough.)

## 7. Numerical tests

They are not proofs. All programs and outputs are in `checks/every-law-audit-b`.

- **Lemma 6** (`lemma6.py`, `lemma6_dims.py`). Exact rational arithmetic: (5.2), (5.3), $`\ell_1,\ell_2`$ and all commutators are right; the products of at most four of the six operators span all 81 dimensions. $`W_h=𝒫^*`$ for $`h=4`$ (20988 cases) or $`h=5`$ (1188 cases) in 22176 exact cases, including $`\lambda-b\in\{0,\pm1,\pm2\}`$, $`\lambda'=-\lambda`$, $`\xi=\xi'\in\{e_1,e_2\}`$; for $`\lambda=\lambda'`$, $`\xi=\xi'`$ the dimension stays at 5. The smallest singular value behaves like $`\gamma^2`$ for $`\gamma=10^{-1},…,10^{-6}`$.
- **Lemma 7** (`lemma7_ineq.py`, `submod.py`, `constants.py`, `lemma7_brute.py`). No violation of (5.6), (5.7) and steps (4) to (7) in 400 random cases ($`q\le5`$, eigenvalues $`e^{\pm60}`$); 4500 tests of the submodularity with 150 digits, no violation. All numerical inequalities between the constants of the proof and of Section 5 above: 350460 checks for $`2\le q\le m\le60`$ in rational arithmetic, no failure. Largest proportion of exact zeros of $`\sum_ib_i\prod_{k\in S}\vartheta_{ik}`$ over all $`b`$ and many integer $`\vartheta`$: $`q=3`$: $`\frac34`$ for $`n=2,3`$, $`\frac58`$ for $`n=4,5`$, $`\frac{35}{64}`$ for $`n=6`$; $`q=4`$: $`\frac78`$ for $`n=3,4`$, $`\frac{25}{32}`$ for $`n=5`$. The random walk bound of the "idea of the proof" ($`\frac34,\frac{11}{16},\frac{43}{64}`$ and $`\frac78,\frac{13}{16}`$) is attained for small $`n`$ and never exceeded.
- **Second derivation of Lemma 7** (`second.py`). Items 1 to 3 in 250 random cases with 120 digits, and the inequality for $`\pi_n`$ in item 5 by complete enumeration in 60 small cases ($`n\le8`$): no violation.
- **Lemma 8** (`lemma8_test.py`, `lemma8_conc.py`). Bernoulli letters $`\{1,-1\},\{0,1\},\{2,-2\},\{0,3\}`$, $`q\le4`$, $`r\le5`$, 1200 digits, also energies at distance $`10^{-6}`$ and $`10^{-10}`$: (5.11), (5.12) hold up to rounding; the errors in (5.14), (5.15) are at most $`10^{-7}`$ times the stated bounds; the lower bound of Step 6 holds. For adversarial $`\beta,ℒ`$ (hyperplanes through sample points, finite differences at close energies) the proportion of small $`|X|`$ is far below $`1-\frac cm`$ (at most 0.032 at the scale $`10^{-12}\omega`$).
- **Condition (G6) and Lemma 7 together** (`g6.py`). The same Bernoulli letters, segments of 60 sites. For energies at distance $`10^{-2},10^{-4},10^{-6}`$ the inequality $`|\vartheta_{ik}-\vartheta_{jk}|\ge10^{-2}|\lambda_i-\lambda_j|`$ holds for 49 to 52 per cent of the sites $`k`$, that is, for almost all sites with $`w_{𝗑_k}\ne w'_{𝗑_k}`$. For random energies and for the special pairs $`\{0,1\}`$, $`\{\pm\frac12\}`$, $`\{\pm1\}`$ the inequality $`|\vartheta_{ik}-\vartheta_{jk}|\ge10^{-2}`$ holds for 48 to 53 per cent. For 14 sites, random energies and adversarial $`b`$ (orthogonal to $`q-1`$ of the $`2^{14}`$ vectors) the largest proportion of sums below $`10^{-6}\max|b_i|`$ is $`0.09`$, $`0.38`$, $`0.75`$ for $`q=2,3,4`$, always less than $`1-\frac1{4q}`$.
- **5.5 and Claim 2** (`cuts.py`). 12 Bernoulli samples, $`n`$ between 320 and 460, 3 to 5 cuts, 420 digits: (i), (iii), (iv), (v), Lemma 5(a)(b)(c) and $`|F_{j+1}-X_j|\le\frac{8m}{\gamma^3}\omega_j^2`$ hold with large margins; $`|X_j-F_\infty|/\omega_j`$ lies between $`10^{-33}`$ and $`10^{-8}`$.
- **Smallest combinations** (`combos.py`). Four Bernoulli laws, $`m=2`$ ($`n\le321`$), $`m=4`$ ($`n\le161`$), $`m=6`$ ($`n\le61`$). The median of $`\min|\sum k_iE_i|`$ is between $`n^{-0.7m}`$ and $`n^{-1.35m}`$; for $`\pm1`$: $`10^{-5.2}`$ ($`m=2,n=321`$), $`10^{-7.9}`$ ($`m=4,n=161`$), $`10^{-9.1}`$ ($`m=6,n=61`$). This is far above the bound of Proposition C.
- **Exact zeros** (`zero_energy.py`, `pairs.py`). For $`V\in\{0,1\}`$ the number 0 is an eigenvalue with probability 0.12, 0.062, 0.021, 0.0085, 0.0036, 0.0016, 0.0008 for $`n=20,40,80,120,160,200,240`$. Both $`E`$ and $`-E\ne0`$ are eigenvalues with probability 0.017 ($`n=20`$), 0.002 ($`n=40`$), 1 of 6000 samples ($`n=80,81`$). So no such statement can hold for short intervals. The observed decay is exponential (about $`e^{-0.02n}`$ for $`\{0,1\}`$), in agreement with Lemma 1.

## 8. Quoted theorems

Cayley–Hamilton, Burnside, Hahn–Banach, Paley–Zygmund, simultaneous diagonalisation of two positive definite forms, resolvent identity: all are used with their hypotheses satisfied. No theorem from the research literature is used in Section 5.
