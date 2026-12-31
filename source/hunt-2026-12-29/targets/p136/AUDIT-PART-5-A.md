*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of Part 5 of the note (now `NOTE-PART-5.md`, `NOTE-PART-5-2.md` and `NOTE-PART-5-3.md`), the introduction, the statements in 26.1 and 26.2, and Sections 27 to 29. Findings 1 and 3 and the optional remarks 2 to 7 are carried out in the published version of the note. Finding 2 is carried out there and on the public page of the problem, but in other words, because the third auditor noted that the identity of Lemma 27.1 can be reduced to the case $`d=1`$. The second proof of Lemma 27.1 is mentioned in the note, after Remark 2 of Section 27. Finding 4 needs no change, because the public page does not contain the condition of Theorem 8(c) for $`\beta=d`$. sha256 of the original report: c032778a0c2980842209aad29389093c4f395ebbfccb5910f6012311fd710311.*

# Audit of Part 5, part A: introduction, Sections 26.1 and 26.2 (statements), 27, 28, 29

Object: the audited version of Part 5 of the note, 136592 bytes, sha256 `e70b9aa8fdb8f4e7a732e5bb4b84ea3bc4c40e0343a0472c608affafbf60c7dc` (checked). 31 December 2026. The opinion below was formed and saved before I read any other report on Part 5; Section 9 compares it with the reports of the two agents who checked earlier versions for the author.

**Result.** I found no gap and no error in a proof. The cancellation (Lemma 27.1, Proposition 27.2) is correct, and I have a second proof that uses no angles. The critical point, an inner index outside of the finite set of modes, is treated correctly. Two small corrections are needed: a missing statement on the dependence of a constant in Lemma 28.1, and one sentence in 26.2 that says more than is proved.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| Introduction, table "What is used from Part 4", "What is trivial for $`d=1`$" | VALID |
| 26.1 and the comments in 26.2 | VALID WITH MINOR FIXES (finding 2) |
| Theorem 11, Propositions 26.1, 26.2, Corollary 26.3: statements only, the proofs were not my part | VALID (as statements: hypotheses, constants and agreement with Sections 30 and 31) |
| Lemma 27.1, the example, Remarks 1 and 2 | VALID |
| Proposition 27.2 and the last paragraph of Section 27 | VALID |
| Lemma 28.1 | VALID WITH MINOR FIXES (finding 1) |
| 28.3: (28.3), (28.4), (28.5) | VALID |
| Lemma 28.2 | VALID |
| (28.7), (28.8), (28.9) | VALID |
| Lemma 29.1 | VALID |
| (29.1) to (29.4), Lemma 29.2 | VALID |
| Lemma 29.3 with (29.5) | VALID |
| (29.8), (29.9), Lemma 29.4 and the remark after it | VALID |
| **Part A as a whole** | **VALID WITH MINOR FIXES** (findings 1 and 2; no later argument changes) |

## 2. Findings

**Finding 1. Lemma 28.1, the constants. Minor, should be corrected.** Lemma 20.5 of Part 4 ends with "The constants $`C`$ depend on $`s`$ and $`R`$". This sentence is missing in Lemma 28.1. By the convention in 28.1, a $`C`$ without comment depends only on $`d,𝖦,\gamma,\tau,\lambda,C_0`$. For $`|R_\varepsilon|+|X_{R_\varepsilon}|\le C𝐁^5`$ on $`\{|z|<2R\}`$ the proof does not give this: $`R_\varepsilon`$ begins with a polynomial of degree 12 whose coefficients are only bounded by $`𝐁^5`$, so the constant of the proof grows like $`(2R)^{12}`$. All later uses have $`R=R(s,K)`$ and are not affected. The same remark is missing for $`|\zeta_1|`$, $`|X_{h_1^\sharp}(z)|`$ and (28.5) in 28.3.

*Text to add at the end of Lemma 28.1:* "The constants $`C`$ in (20.12) and in the estimate of $`R_\varepsilon`$ depend on $`s`$ and $`R`$; the constant in (ii) does not." *Text to add in 28.3 after "The errors":* "(here and in (28.5) $`C=C(s,K)`$)".

**Finding 2. Section 26.2, "For $`d\ge2`$ there is no such explanation". Minor, a sentence stronger than what is proved.** Corollary 26.3 excludes analytic integrals $`|u_{n_0}|^2+O(\|u\|_s^3)`$ and Birkhoff coordinates tangent to the identity. It does not exclude integrability in every sense, and 32.2, item 4, says so correctly. The same applies to "So for $`d\ge2`$ the cancellation is not a consequence of integrability" in 32.3 and to "For $`d\ge2`$ there is no integrability behind the cancellation" in the short text for the public page of the problem.

*Suggested text for 26.2:* "For $`d\ge2`$ we know no such explanation: the equation has no Birkhoff coordinates near $`0`$ which are tangent to the identity (Corollary 26.3; see also 32.3)." *For the public page:* "For $`d\ge2`$ the cancellation does not come from Birkhoff coordinates: on no flat torus …".

**Finding 3. Section 28.4, the set $`ℛ`$. Cosmetic.** $`ℛ`$ depends on $`N`$, because the indices are in $`B_N`$. The constants in Lemma 28.2 and (28.7) do not depend on $`N`$ (checked), and this matters in Section 30. *Suggested:* "Let $`ℛ=ℛ_N`$ …; the constants below do not depend on $`N`$."

**Finding 4. Text for the public page, item (10). Outside of my part, please check.** The item says that "(7) holds with $`\varepsilon^{-6}`$ instead of $`\varepsilon^{-4}`$". For rapidly decaying data with $`\beta=d`$ the hypothesis changes too, from $`a>3^d\log(6\sqrt5)`$ to $`a>3^d\log(8\sqrt5)`$. If item (7) contains the number $`6\sqrt5`$, item (10) must say "with $`8\sqrt5`$ instead of $`6\sqrt5`$". I did not have the text of item (7), so I could not compare.

**Optional remarks (nothing is wrong).**

1. *Lemma 29.2* is a formal consequence of Proposition 27.2, for arbitrary weights (Section 5.1 below). The map $`\iota`$ and a second use of Lemma 27.1 are not needed. This could be added to the remark after the lemma.
2. *29.2:* one sentence would help the reader: "In this section the sums are over all of $`ℤ^d`$. There is no truncation, so no term of the sum over $`(c,k)`$ is missing."
3. *Lemma 27.1, Step 3:* add "Since no $`D_{c,k}`$ vanishes, (27.2) shows that no $`1+x_j`$ vanishes."
4. *Lemma 29.4:* the hypothesis $`2s\ge4\tau+1`$ follows from $`s>\sigma_2+\frac d2`$, because $`\sigma_2\ge8(8\tau+2)`$.
5. *26.2, "The condition (DC) is needed here":* for the cancellation only $`\mathrm{tr}(𝖦S)\ne0`$ for integer $`S\ne0`$ is used, not the lower bound.
6. *Proposition 26.1(i):* $`h_2`$ depends on $`N`$. The proof says $`N\ge10`$; the statement could say it too.
7. *32.3, resonances of order six:* Staffilani and Wilson, arXiv:1806.01635v2, Remark 8 (pp. 11–12), say that on irrational rectangular tori the term of order six is "similar to the order six term for the Hamiltonian for the quintic NLSE". This does not contradict Section 27: (DC) fails on these tori, and there are resonances with $`S\ne0`$, where the sum does not vanish. The remark could be mentioned.

## 3. The most delicate points

**(a) Lemma 27.1.** Step 1 is correct for every rank of $`T`$. The points may be collinear or equal, and $`d=1`$ is included. In rank 0 or 1 the isometry between the ranges has several extensions to $`O(2)`$, and each one is good. A reflection only permutes the $`n_c`$. (27.2) is correct; computer algebra confirms it as an identity in free $`p,q,\phi`$. For fixed $`r=c+k`$ we have $`k-c=r-2c`$, which runs through all residues modulo 3. The numerator is $`3+2\cdot0-3=0`$. The factor $`1+x_j`$ divides $`D_{c,k}\ne0`$, so it is not 0. The table of the example is correct. A second proof is in Section 4.

**(b) Proposition 27.2 and the inner index.**

- *(DC) implies (27.1):* for a resonant sextuple $`S`$ is an integer symmetric matrix with $`\mathrm{tr}(𝖦S)=\Omega=0`$, so $`S=0`$.
- *(27.4):* re-derived with all signs. It agrees exactly with brackets of polynomials from my own program.
- *Repeated indices:* each pair $`(c,k)`$ occurs 4 times among the 36 permutations, and each different ordered sextuple is counted $`|\mathrm{Stab}|`$ times. The coefficient in $`\frac12\{H_4,\chi_2\}`$ is $`\frac4{|\mathrm{Stab}|}\big(-\frac{\lambda^2}2\big)\sum1/D_{c,k}`$.
- *Common index:* the other four indices form a trivial quadruple, so the monomial is a function of the actions.
- *Nothing else has degree six:* the full term is $`F_6+\frac12\{H_4,\chi_2\}+\frac12\{h_0,\chi_2\}`$ with $`F_6=0`$, and the last bracket has no resonant part.
- *Truncation in 28.2:* an inner index can lie outside of $`B_N`$, and then the cancellation is really lost. For $`d=2`$, $`N=6`$ the full coefficient is 0 for all 11166 non-trivial resonant sextuples, but the truncated one is not 0 for 10208 of them. This happens only if $`x>N/3`$, as the text says. These monomials form $`h_1^\sharp`$. Each has two indices $`>N/15`$, so $`|X_{h_1^\sharp}|\le C𝐁^2\varepsilon^{19.9}`$, and this goes into $`\zeta_2`$. The argument is complete.
- *29.2:* there is no truncation. $`E_4`$, $`H_4`$ and $`E_6`$ are sums over all of $`ℤ^d`$, so nothing is lost. With truncated sums Lemma 29.2 would be false; I checked this on examples.

**(c) Lemma 28.1 and 28.3.** I read the proof of Lemma 20.5 again. Everything up to (20.12) remains true with the additional step $`j=5`$: the monomials have degree $`\le10`$, $`|S|\le10N^2`$, and each of the four steps costs $`CN^{2\tau}`$. This gives $`𝐁=C_4N^{8\tau}`$ and $`|h_i|\le𝐁^{i+1}`$. The terms of degree $`\ge12`$ form $`\eta^5R_\varepsilon`$. In $`𝐁^{15}N^{10d}\le\eta^{-1/50}`$ the exponent is $`(1200\tau+100d)/s\le0.012<0.02`$. The formula for $`h_2`$ is correct: $`\frac12-\frac16=\frac13`$, and $`\{h_0,\chi_3\}`$ has no resonant part. The inner indices of a chain have modulus $`\le3x`$, so the bound $`C(1+x)^{4\tau}`$ is independent of $`N`$. In 28.3, $`N^{d/2-s}=\varepsilon^{20-10d/s}\le\varepsilon^{19.9}`$, and $`|\zeta_2|\le\varepsilon^{20}`$ and (28.5) follow.

**(d) Lemma 28.2.** The case distinction is complete. $`|q_1|\le7|q_2|`$ holds because there are at most seven other indices. In the case of opposite signs $`\alpha\ne0`$, $`|\alpha|\le6b`$ and $`\sqrt2x|\alpha|\le6b^2+|\alpha|^2`$ are correct, and both subcases give $`b\ge\sqrt x/24`$. Since $`x\le576b^2`$ and $`b\ge1`$, the coefficients are at most $`Cb^{8\tau}`$, uniformly in $`N`$. The estimates (28.7) to (28.9) are correct.

**(e) Lemma 29.1.** Correct, also for repeated indices, because only the places of $`P,P'`$ must be different. The numbers $`54g_+y^2`$, $`18y`$ and $`(2/7)^{1/8}\ge0.8`$ are right. Small $`x,y`$ make no problem, because $`x^\rho\ge C_{10}y^2`$ and $`y\ge1`$ force $`x`$ to be large. $`C_{10}`$ depends only on $`d`$ and $`𝖦`$.

**(f) Lemmas 29.2 and 29.3.** All cases (A, B1, B2, C1, C2a, C2b, also with one trivial quadruple where this is possible) are complete, and all exponents are right. Case A is the one that determines $`\sigma_2=(8\tau+2)/\rho`$. The condition $`2s\ge4\tau+1`$ is used only in (29.7). The sign argument at the beginning of C2 is correct. Second derivations are in Section 5.

**(g) Lemma 29.4.** The derivative was computed again term by term.

| Order | Terms | Result |
|---|---|---|
| $`\eta`$ | $`\{W,H_4\}+\{E_4,\Lambda\}`$ | $`0`$ |
| $`\eta^2`$ | $`\{E_4,H_4\}+\{E_6,\Lambda\}`$ | $`0`$ |
| $`\eta^3`$ | $`\{W,F_8\}+\{E_8,\Lambda\}+\{E_6,H_4\}`$ | $`O(x_\Theta^{-\rho})`$ |
| $`\eta^4`$ | $`\{W,F_{10}\}+\{E_8,H_4\}+\{E_4,F_8\}`$ | $`O(1)`$; the first term has no decay in $`\Theta`$ |

The constants do not depend on $`\Theta`$: it enters only through $`x_\Theta^{-\rho}`$. For smooth solutions all sums converge absolutely. The remark after the lemma (time $`c\,\varepsilon^{-6}`$ for $`s>\sigma_2+\frac d2`$) follows with $`\Theta=\Theta_1`$, a bootstrap in $`K`$, and the approximation of 20.6.

**(h) What is trivial for $`d=1`$ and new for $`d\ge2`$.** All statements are correct.

- $`d=1`$, $`F=0`$: Theorem 11 follows from Birkhoff coordinates, because $`c_s`$ and $`\delta`$ are existential constants.
- $`d=1`$, $`F\ne0`$: the speed $`O(\varepsilon^8)`$ and the time $`c\,\varepsilon^{-6}`$ are elementary.
- The parenthesis on Part 1 is correct: Corollary 1.1 with the weight $`\langle n\rangle^2`$ needs $`a>\log(12\sqrt5)\approx3.29`$, and $`3\log(8\sqrt5)\approx8.65`$ is larger.
- The words "near $`0`$" are essential in the focusing case: Kappeler and Topalov (arXiv:1807.02455v2, Theorem 1.2) show that near some constant potentials such gauge invariant coordinates do not exist.
- For $`d\ge2`$ I found no earlier statement of the cancellation. For equations without external parameters I found no earlier time beyond $`\varepsilon^{-4}`$ for all small data, except Theorem 8.

*Table "What is used from Part 4":* I compared it with all references in the text. It is complete and correct.

*Order of the constants:* $`\rho(d)`$, $`\sigma_2(d,\tau)`$, $`s_0(d,\tau)`$, then $`s`$ and $`N(\varepsilon,s)`$; $`C_4(d,𝖦,\gamma,\tau,\lambda,C_0)`$; $`C_{10}(d,𝖦)`$; then $`K`$, $`R(s,K)`$, $`\varepsilon_0`$. Nothing is used before it is chosen. Section 30 uses the results of my part only in the form in which they are stated.

## 4. Second proof of Lemma 27.1 (no angles, any dimension)

For a linear form $`\ell`$ on $`ℝ^d`$ let $`P_\ell(X)=\prod_i(X-\ell(n_i))`$ and $`Q_\ell(X)=\prod_k(X-\ell(m_k))`$. By (27.1) they have the same coefficients of $`X^2`$ and $`X`$. So $`P_\ell-Q_\ell=c_0(\ell)`$ is a constant, and it is a cubic form in $`\ell`$. Inserting $`X=\ell(m_k)`$ and $`X=\ell(n_c)`$ gives, for all $`k`$ and $`c`$,
```math
\prod_{i}\ell(m_k-n_i)=c_0(\ell)=\prod_{j}\ell(m_j-n_c).\qquad(1)
```
Since no $`D_{c,k}`$ is 0, all $`m_k-n_c`$ are different from 0, so $`c_0\not\equiv0`$. By unique factorization of polynomials in $`\ell`$ there are vectors $`R_1,R_2,R_3\ne0`$ with $`c_0(\ell)=\prod_\lambda\ell(R_\lambda)`$, and in every row and every column of the matrix $`(m_k-n_c)_{k,c}`$ the three entries are multiples of $`R_1,R_2,R_3`$ in some order.

*The three lines are different.* Then $`m_k-n_c=s_{k,c}R_{\lambda(k,c)}`$, where $`\lambda`$ is a Latin square, and by (1) the product of the $`s_{k,c}`$ over each row is 1. With $`\{\lambda(k,c),\mu,\nu\}=\{1,2,3\}`$ we get
```math
D_{c,k}=b(m_k-n_i,m_k-n_j)=s_{k,i}s_{k,j}\,b(R_\mu,R_\nu)=\frac{b(R_\mu,R_\nu)}{s_{k,c}} .
```
Fix a letter $`\lambda`$. Its three pairs $`(k,c)`$ have different $`k`$ and different $`c`$. So $`\big(\sum s_{k,c}\big)R_\lambda=\sum_km_k-\sum_cn_c=0`$, and the sum of $`1/D_{c,k}`$ over the letter is 0.

*Exactly two lines are equal:* impossible. Let $`R_1\parallel R_2\nparallel R_3`$. In each row and column exactly one difference is not a multiple of $`R_1`$. Modulo $`ℝR_1`$ the other six relations make all six points congruent, so the remaining three differences are multiples of $`R_1`$ too, a contradiction.

*All three lines are equal.* Then $`m_k-n_c=s_{k,c}R`$ with $`\prod_cs_{k,c}=C_0`$ for every $`k`$, so $`1/D_{c,k}=s_{k,c}/(C_0\,b(R,R))`$. The sum is 0, because $`\big(\sum_{k,c}s_{k,c}\big)R=3\sum m_k-3\sum n_c=0`$. This is Remark 1 of the text. $`\square`$

The letters are the classes $`c+k`$ of Step 3. The proof is valid over every field of characteristic 0. I tested its structure exactly on 4300 different integer sextuples: there are always one or three lines, never two.

## 5. Second derivations in Section 29

### 5.1 Lemma 29.2 from Proposition 27.2

Let $`Z_4`$ be the part of $`H_4`$ with the trivial quadruples; it is a function of the actions. Then $`E_4=-\{W,\chi_2\}`$, $`\{\Lambda,\chi_2\}=Z_4-H_4`$ and $`\{W,H_4\}=-\{E_4,\Lambda\}`$. The Jacobi identity, used twice, gives
```math
\{E_4,H_4\}=\{W,\{H_4,\chi_2\}\}+\{\{E_4,\Lambda\},\chi_2\},\qquad\{\{E_4,\Lambda\},\chi_2\}=\{E_4,Z_4\}-\{E_4,H_4\}+\{\{E_4,\chi_2\},\Lambda\},
```
```math
2\{E_4,H_4\}=\{W,\{H_4,\chi_2\}\}+\{E_4,Z_4\}+\{\{E_4,\chi_2\},\Lambda\}.
```
The last two terms have no resonant part, and $`\{W,\cdot\}`$ acts diagonally on monomials. Therefore
```math
[\{E_4,H_4\}]_{\rm res}=\big\{W,[\tfrac12\{H_4,\chi_2\}]_{\rm res}\big\}.
```
By Proposition 27.2 the inner function depends only on the actions, so the right side is 0, for arbitrary weights. Every coefficient is a finite sum, so the formal computation is allowed. I confirmed the identity exactly, also on finite sets of modes where the right side is not 0.

### 5.2 The critical case C2 of Lemma 29.3

Here $`P\in V_1`$ and $`P'\in V_2`$ have opposite signs and $`[P]=[P']`$, so $`w_P=w_{P'}`$. Put $`A=w_P-w_l`$ if $`P`$ has the sign $`+`$, and $`A=-(w_P+w_l)`$ if it has the sign $`-`$. Then $`g_1=A+s_1`$ and $`g_2=-A+s_2`$ with $`|s_i|\le C_sy^{2s}`$. If both quadruples are non-trivial, $`\Omega=\Omega_1+\Omega_2`$ gives
```math
\frac\Delta\Omega=-\frac A{\Omega_1\Omega_2}+\frac1\Omega\Big(\frac{s_2}{\Omega_2}-\frac{s_1}{\Omega_1}\Big).
```
So the dangerous factor $`1/\Omega`$ cancels exactly in the large term. The second term is at most $`C_sy^{2s}x^{4\tau}`$. In the first term, $`A=0`$ if $`P`$ has the sign $`+`$ and $`[l]=[P]`$. In all other cases (D1) holds for both quadruples, so $`|\Omega_1|,|\Omega_2|\ge\frac12x^\rho`$, and the term is at most $`C_sx^{2s-2\rho}`$. If one quadruple is trivial, then $`|\Delta/\Omega|=|g|/\Omega^2\le C_sy^{2s}x^{4\tau}`$. With (29.7) this gives (29.5).

## 6. Tests

All programs and outputs are in `checks/part-5-audit-a`. Unless marked otherwise the arithmetic is exact. Tests are not proofs.

| Program | What was tested | Result |
|---|---|---|
| `sym271.py` | (27.2) and the partial sums with free $`p,q,\phi`$ | identities, for rotation and reflection |
| `lemma271.py` | Lemma 27.1: random rational configurations, $`d\le5`$ (generic, collinear, two equal $`n_i`$); all integer sextuples in boxes, 190 of them with repeated indices | all sums and partial sums are 0 |
| `second271.py` | structure of the second proof, 4300 different integer sextuples | confirmed |
| `prop272.py` | (27.4) against brackets of polynomials, $`d=1,2,3`$ | equal for all monomials |
| `trunc.py` | full and truncated coefficient for all non-trivial resonant sextuples: $`d=1`$, $`N=30,45`$; $`d=2`$, $`N=5,6`$; $`d=3`$, $`N=2`$ | full: always 0; truncated: not 0 in most cases, always with $`x>0.44N`$ and second modulus $`>0.35N`$ |
| `rect.py` | control on rectangular tori $`\mathrm{diag}(1,\theta)`$, where (DC) fails; all resonant sextuples with $`\lVert n_i\rVert_\infty\le2`$ and no vanishing divisor | as a function of $`\theta`$ the sum is not 0 for all 320 with $`S\ne0`$, and 0 for all 38 with $`S=0`$ |
| `nf281.py` | normal form with 5 or 6 modes up to degree 8 or 10, random $`F_8,F_{10}`$, also with $`F_6`$ | formulas for $`h_0,h_1,h_2`$ confirmed |
| `lemma282.py` | extremal search for (28.6), degrees 6 and 8, $`d=1,2,3`$ | $`\min\lvert q_3\rvert/\sqrt x=0.577`$, $`\min\lvert q_2\rvert/x=0.5`$ |
| `energy29.py`, `second29.py`, `s29b.py` | (29.2), (29.3), the identity of 5.1, with arbitrary weights | confirmed |
| `second29.py` | Proposition 26.1: (i) for four random rational $`𝖦`$, (ii) | formula confirmed; $`3\lambda^2`$ confirmed |
| `lemma293.cpp` | (29.5) with true clusters (test value $`\rho=\frac13`$), $`x=10^3,\dots,10^6`$, large index chosen to make a divisor small (**floating point**, 128 bit) | ratio at most $`5.04\cdot10^{-4}`$, no growth; stopped at $`10^7`$ because of the running time |

## 7. Literature

*Read at the cited place, and quoted correctly in the text:* [BFG] arXiv:1812.11414v1, footnote 6 (p. 38) and Lemma 7.2; [JM] arXiv:1910.06875v1, Theorem 2 and Remarks 4, 5; [SY] arXiv:2609.23175v2, Section 5; [BSt] arXiv:1903.11375v1, pp. 2–3; [Ca] doi:10.5802/jedp.684, Section 3.2; [ZS] Physica D 29 (1988), 283–320, Theorem 3.1, Section 4 up to (4.3), and Section 6, in the text of the open copy on the author's page (`archive.math.arizona.edu/zakharov/papers/pdf/1988_PD_ZS.pdf`). [ZS] says after (4.2) that the cubic equation "cannot possess any additional integral of motion with quadratic main part", and it says that its results on the periodic case are "on the level of formal series". Both statements are used correctly.

*Read in addition:* Kappeler and Topalov, arXiv:1807.02455v2 (27 September 2018), pp. 1–3; Staffilani and Wilson, arXiv:1806.01635v2, Remark 8.

*Only the abstract or a review read:* Kappeler, Lohrmann, Topalov and Zung, Comm. Math. Phys. 285 (2009), 1087–1107 (publisher's abstract: Birkhoff coordinates for the focusing equation "near the zero solution"); Grébert and Kappeler, EMS 2014 (review Zbl 1298.35002: global real analytic Birkhoff coordinates in the defocusing case). Both agree with the introduction.

*Search:* 46 queries on arXiv and two web searches for the cancellation. I found no statement of it for $`d\ge2`$. Such a search can miss papers.

## 8. Limits of this audit

- I did not audit the proofs of Propositions 26.1, 26.2, of Corollary 26.3, or Sections 30 to 32. I read them only where they use or explain my part.
- Statements of Parts 1 to 4 were taken as given. Where the text says "as in the proof of …", I read the earlier proof: Lemmas 20.4 and 20.5, (20.9), (20.15) to (20.17), (20.20), (20.21).
- The remarks in the text on its own history and on the two AI agents cannot be checked by me.

## 9. Comparison with the reports of the two agents who checked earlier versions for the author (read after the opinion was fixed)

After saving the verdicts and findings I read the first reports of these two agents and searched their later texts for remarks on Sections 26 to 29. (These reports are not published.) They also found no gap in these sections, and nothing in them changes a verdict. The second agent counted the truncated coefficients for $`d=2`$ with a different program and has the same numbers (3476 of 3804 for $`N=5`$, 10208 of 11166 for $`N=6`$). It also called "no integrability behind the cancellation" a strong phrase, which agrees with finding 2. I did not find finding 1 in these reports. The point of finding 4 was made by the first agent for Section 26.2 and is corrected there, but not for the public page.
