*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of Part 5 of the note (now `NOTE-PART-5.md`, `NOTE-PART-5-2.md` and `NOTE-PART-5-3.md`), Sections 30.1 to 30.6, 30.8, 32.1, 32.2 and 32.4. Findings F2, F6 and F7 are carried out in the published version of the note. Findings F1, F4 and F5 concern the short text for the public page of the problem and are carried out there (F4 in other words, because the third auditor noted that the identity of Lemma 27.1 can be reduced to the case $`d=1`$); the restriction in F3 is put into the remark at the end of 19.4 in Part 4, and the public page does not contain the condition of Theorem 8(c) for $`\beta=d`$. sha256 of the original report: c21c1ae1f263b41fd3055daeeb917eb2e98657e60064da6969b92b3dde8b5464.*

# Audit of Part 5 of the note (audited version, sha256 e70b9aa8…c7dc), part B: Sections 30.1–30.6, 30.8, 32.1, 32.2 and 32.4

*Written by an AI agent, 31 December 2026. I used only the audited version, Parts 1 to 4 of the note, the programs of the author and of the two agents who checked earlier versions of the text for him, and the public page of the problem. I did not look at other files of the author. The reports of these two agents were not opened before Sections 1 to 6 of this report were written; see Section 7. Sections 27 to 29 and the audited Parts 1–4 are taken as given. I read 27 to 29, re-derived the formulas which are used in my part, and saw no error.*

## 1. Result

I re-derived every step of my part by hand, in three separate passes, each time with the earlier proofs beside it to which the text refers. **I found no gap and no false lemma, proposition, theorem or corollary.** The most relevant finding, F1, is about the public text and not about the paper: the improved clause for item (7) of the sheet is proved only under the condition on $`\mathrm{tr}(GS)`$, and not under the weaker condition for algebraic entries. The other findings concern one quantifier and wording.

| Statement | Verdict |
|---|---|
| Lemma 30.1 | VALID |
| Proposition 30.2 | VALID |
| General step (30.4)–(30.5) | VALID WITH MINOR FIXES (F2) |
| Theorem 11(a), proof in 30.3 | VALID |
| Theorem 11(b), proof in 30.4, with Remarks 1 and 2 | VALID (trivial remark F7) |
| Theorem 11(c), proof in 30.5 | VALID |
| Proposition 30.3 (30.6) | VALID |
| Proposition 30.5(i) (30.8) | VALID |
| Proposition 30.5(ii) (30.8), and the last two sentences of 30.8 | VALID |
| Section 32.1 | VALID |
| Section 32.2 | VALID WITH MINOR FIXES (F6) |
| Section 32.4 | VALID |
| The short text for the public page of the problem | VALID WITH MINOR FIXES (F1, F3–F5) |
| **Part B as a whole** | **VALID WITH MINOR FIXES** |

(Theorem 11 is judged here under the assumption that Sections 27 to 29 are right.)

## 2. Findings

No finding affects a statement or a proof of the note. F1 should be corrected before the text is published.

**F1. Text for the public page, the changed clause of item (7) (minor, but the sentence is not proved in all cases which it covers).** The clause "$`|t|\le c\,\varepsilon^{-4}L^{\varrho}`$, $`\varrho=\varrho(d)>0`$" is to be replaced by "$`|t|\le c\,\varepsilon^{-4}L^{s/(4d)}`$". The old exponent $`\varrho(d)`$ was the same under (DC) and under the weaker conditions (A1), (A2) (Theorem 8′ changes only the time in (a)). The new one is not: Proposition 30.5(i) gives $`\frac s{4d}`$ under (DC), and Proposition 30.5(ii) gives $`\frac s{2d(d+1)}`$ under (A1), (A2). Item (10) speaks of "the weaker condition there [in (7)] for algebraic entries", and a report of the first agent also says that (7) contains a sentence on this case. So the new clause claims too much for it.

This is not only a matter of a missing reference. For $`d\ge3`$ the method of 30.8 does not give $`\frac s{4d}`$ under (A1), (A2): with $`M=\frac s4`$ the exponent in Step 1 is $`M-\frac s{d+1}+O(1)`$, and the sum over $`q_3`$ in Step 2 needs $`s-(d+1)M-\sigma_1>\frac d2`$. Both conditions fail for $`d\ge3`$. (For $`d=1`$ the two exponents are equal. For $`d=2`$ the choice $`M=\frac s4`$ would be possible for large $`s`$.) The note itself is right in all places (introduction, 30.8, 32.1), and so is item W-2 in the author's list of corrections to Part 4.

*Corrected text:* "`\(|t|\le c\,\varepsilon^{-4}L^{s/(4d)}\)` (under the weaker condition for algebraic entries: `\(L^{s/(2d(d+1))}\)`)". I could not see the exact wording of item (7). If the sentence on algebraic entries there does not include the Sobolev case, nothing has to be changed.

**F2. 30.2, General step (minor).** This is F1 of my report on Part 4 again. $`P`$ and $`S_0`$ are given numbers, and the claim is stated "for small $`\varepsilon`$". In 30.3 and 30.4 $`P`$ and $`S_0`$ depend on $`\varepsilon`$, so the threshold must not depend on them. The proof gives this. It uses only $`\eta^{1.8}\le P`$, $`C\eta^{1/8}\le\frac14L^{-2-d/2}P`$ and $`A^{\#B_L}\eta^{1/4}\le1`$, and the first two follow from $`P\ge\eta^{1/100}`$. *Corrected text:* "There are $`C_6=C_6(s,K)`$ and $`\varepsilon_0=\varepsilon_0(s,K)>0`$, both independent of $`P`$ and $`S_0`$, such that for $`0<\varepsilon\le\varepsilon_0`$ the following holds: …"

**F3. Text for the public page, item (10): "Then (7) holds with $`\varepsilon^{-6}`$ instead of $`\varepsilon^{-4}`$" (minor, depends on the wording of (7)).** In Theorem 8(c) the condition for $`\beta=d`$ is $`a>3^d\log(6\sqrt5)`$, in Theorem 11(c) it is $`a>3^d\log(8\sqrt5)`$. If (7) contains the first number, then (10) claims slightly too much. *Corrected text:* "Then (7) holds with $`\varepsilon^{-6}`$ instead of $`\varepsilon^{-4}`$ (and with $`8\sqrt5`$ instead of $`6\sqrt5`$), and …". The same half-sentence is missing in item W-3 of the author's list of corrections to Part 4 ("the times of Theorem 8 are true with $`\varepsilon^{-6}`$ …").

**F4. Text for the public page, last sentence of item (10) (wording).** "For $`d\ge2`$ there is no integrability behind the cancellation" is stronger than what is proved. Corollary 26.3 excludes that an action can be corrected to an analytic integral of motion, and item 4 of 32.2 says correctly that nothing is proved about integrability in another sense. *Corrected text:* "For $`d\ge2`$ the cancellation is not explained by Birkhoff coordinates: on no flat torus with $`d\ge2`$ can the actions …".

**F5. Text for the public page, *What remains open* (trivial).** "In both cases we do not know whether every power is possible for data in a fixed strip, or whether exponentially long times are possible for all entire data." The second case (no quintic term) contains the cubic equation on the circle. For it both answers are known and positive, because it is integrable; item (10) says that "much more is known". *Corrected text:* "In both cases we do not know (except for the cubic equation on the circle) whether …". The rest of the paragraph agrees with the texts.

**F6. 32.2, *What is trivial* (trivial, wording).** "… the times $`c\,\varepsilon^{-6}`$ for data in $`H^s`$ follow by the known methods." This is neither proved nor attributed. In the text these times come from the remark after Lemma 29.4, and that remark uses Lemmas 29.2 and 29.3, which 32.3 lists as new. *Corrected text:* "… follow, for large $`s`$, by the method of 20.2 (see the remark after Lemma 29.4)."

**F7. 30.4, Step 4 (trivial).** Say that $`C_8'\ge K_0^2`$ may be assumed. Then $`\|v(0)\|_s<K`$ and $`T_*>0`$.

## 3. Answers to the special questions

**(a) Lemma 30.1 and Proposition 30.2: what is changed in comparison with 20.7 and 20.8.**

* *Lemma 30.1.* Only the numbers. The harmonics are integer vectors with $`|\kappa|\le|\kappa|_1\le8`$, so $`d_{i+1}\le8`$. One step gives $`(r^{(i+1)})^2=(r^{(i)})^2(1+256/d_{i+1}^2)\le320\,(r^{(i)})^2/d_{i+1}^2`$, and $`320=A^2`$. The product of the $`d_i`$ is the square root of a Gram determinant of independent integer vectors, so it is $`\ge1`$. There are at most $`\#B_L\le(3L)^d`$ steps. $`J^{(i)}`$ is a projection of $`J`$, so $`|J^*|\le|J|`$. The harmonics with six indices are covered, since only $`|\kappa|\le8`$ is used.
* *Which harmonics remain.* In $`𝒰`$ we have $`|\kappa\cdot(J-J^*)|\le8\cdot\frac32r=12r`$. For $`\kappa\in𝒩^*`$ this gives $`|\kappa\cdot J|>4r`$ and $`\rho_\kappa\in(\frac47,4)`$. I checked the signs: $`\{h_2^\kappa,h_0\}=-i\lambda(\kappa\cdot J)h_2^\kappa`$, because $`\nabla h_0=2\lambdaℳ_N(1,\dots,1)-\lambda J`$ and $`\kappa\cdot(1,\dots,1)=0`$. So (30.2) is exact, also for the six-index harmonics with a factor $`\sum c_l|z_l|^2`$. A remaining $`\kappa`$ with support in $`B_L`$ has $`\kappa\cdot J^*=0`$ by Lemma 30.1. Every other remaining $`\kappa`$ has $`|q_1|>L`$ and $`|\kappa\cdot J^*|\le16r`$, so together they give at most $`16r\,\theta_L`$.
* *Where the degree eight enters.* In three places: $`|h_2|\le𝐁^3`$, hence $`|Q_1|\le C𝐁^3`$ and $`|X_{Q_1}|\le C𝐁^3/r`$; the factor $`\eta^3`$ in front of $`\theta_L`$; and the weights $`|q_3|^{8\tau}`$ of Lemma 28.2 in $`𝒮_X`$.
* *Powers of $`𝐁`$.* The errors are $`\eta^4𝐁^5/r`$ (from $`\{Q_1,h_1^0\}`$; $`\{Q,h_3\}`$ is smaller), $`\eta^5𝐁^6/r`$, $`\eta^6𝐁^7/r`$, $`\eta^7𝐁^8/r`$ and $`\varepsilon^{20}𝐁^3/r`$. With $`𝐁^{15}\le\eta^{-1/50}`$ and $`r\ge\eta^{1/4}`$ the sum is at most $`\eta^{3.9}/r\le r\eta^{3.4}`$.
* *Short steps and continuity.* As long as $`\int_{t_0}^t\varpi\le\frac r2`$, the bound is $`\frac74r^2<\frac94r^2`$, so the solution stays in $`𝒰`$, and $`\sqrt{7/4}+1<\frac52`$. A completed step costs $`\frac52r=5\int\varpi`$. Only the last step costs $`\frac52A^{\#B_L}r_0`$. The number of completed steps is at most $`2r_0^{-1}\int_0^{t_1}\varpi<\infty`$. So short steps do no harm.

**(b) The general step is closed for all data.** The hypotheses (30.4) are about $`z(0)`$ only. If $`D(t_2)\le L^{-2-d/2}P`$, then (28.8), (28.9) and (28.7) give $`\theta_L\le CL^{-2}P(S_0+L^{8\tau+d}P^{1/4})`$, and (30.1) with (30.5) gives $`D(t_2)\le\frac12L^{-2-d/2}P`$. So the set of times with $`D\le L^{-2-d/2}P`$ is open and closed. The factor $`P`$ on the right side is essential, and it is there because $`\theta_L`$ is linear in $`𝒯_{L/7}`$. The order of the constants is $`s,K\to C_6\to\varepsilon_0`$. The dependence of $`C_6`$ on $`K`$ is harmless, because for fixed $`K`$ the left side of (30.5) tends to $`0`$ in all applications. *The restriction on the time* is satisfied everywhere: $`T\le\eta^{-3.1}`$ is stated in 30.3 and 30.4 and is true, because $`a_2L^{\beta/2}=O((\log\frac1\eta)^{1/2})`$ and $`L^M`$ is a power of $`\log\frac1\eta`$. In 30.8 the condition $`T\le\eta^{-2.1}`$ is stated in (i), and it holds for the $`M`$ of (ii) for the same reason. In 30.5 the general step is not used, and there $`\delta_1<0.1`$. So the omission W-1 of Part 4 is not repeated.

**(c) 30.3.** All choices are consistent. $`a_1<a7^{-\beta}`$ gives $`𝒯_{L/7}(z(0))\le P`$. $`a_1c_5^d\le\frac1{100}`$ gives $`P\ge\eta^{1/100}`$, here $`\beta\le d`$ is used. $`2a_2<\frac a224^{-\beta}`$ gives $`𝒮_X(z(0))\le S_0`$. The three groups of modes cover all $`n`$. In the middle group $`|n|\le C\eta^{-1/(400s)}\ll N`$ and $`\Theta^{s-1}P=P^{(s+1)/(2s)}\le P^{1/2}`$. In the last group $`e^{a_2L^{\beta/2}}x_\Theta^{-\rho}\le C\exp(a_2L^{\beta/2}-\frac{\rho a_1}{4s}L^\beta)\le C\exp(-\frac{\rho a_1}{8s}L^\beta)`$ for large $`L`$. Since $`L^\beta\le c_5^d\log\frac1\eta`$, the terms $`\eta^{0.9}`$ are smaller than the right side of (30.6). The relation between $`L`$ and $`\log\frac1\varepsilon`$ gives $`T\ge\varepsilon^{-6}\exp(c(\log\frac1\varepsilon)^{\beta/(2d)})`$ with $`c=a_2(c_5/2)^{\beta/2}2^{\beta/(2d)}`$, which does not depend on $`s`$.

**(d) 30.4.**

* *Step 1.* The two exponents of $`L`$ are right. $`D\le L^{-2-d/2}P`$ gives $`L^{2s+d/2}D\le L^{2s-2}P=C'`$ for $`|n|<L/7`$.
* *Step 2* is right; I give a second derivation in Section 4. The important points: $`W_b`$ is a function of $`J(z)`$, so only exact resonances occur. If $`\kappa\cdot w^b\ne0`$, then $`x\ge g_+^{-1/2}L`$. The factor $`x^{2s}`$ is distributed as $`L^{-M}|q_1|^s|q_2|^s|q_3|^{2M}`$ with $`x\le7|q_2|`$ and $`x\le576|q_3|^2`$; in particular $`q_3\ne0`$. The sum over $`q_3`$ converges, because $`s-2M-8\tau=\frac s2-8\tau>\frac d2`$. The errors are at most $`C\Theta_h^s\eta^4𝐁^5\le\eta^{3.7}`$, since $`\Theta_h^s=\eta^{-1/5}`$; after the time $`T`$ this is $`\eta^{0.6}`$. The main term contributes $`\eta^3T\cdot CL^{-M}=Cc_7`$, and $`C`$ depends on $`K`$; this is why $`c_7`$ is chosen after $`K`$. With $`M=\frac s4`$ and $`L\sim(\log\frac1\varepsilon)^{1/d}`$ the time is $`\varepsilon^{-6}`$ times the power $`\frac s{4d}`$ of the logarithm.
* *Step 3.* $`x_{\Theta_h}^{-\rho}\le C\varepsilon^{\rho/(5s)}`$ beats every power of the logarithm. Lemma 29.4 is uniform in $`\Theta`$, as stated there.
* *Constants.* $`P`$, $`S_0`$ and all bounds $`C'`$ depend on $`s,K_0`$ only. This uses that the constant in the first inequality of the general step, $`𝒯_{L/7}\le CP`$, does not depend on $`K`$. The order $`K_0\to C_8'\to K\to C_9\to c_7\to\varepsilon_0`$ is right.
* *Limit in $`H^s`$.* $`K`$ and $`T`$ are the same for all truncations $`\Pi_{N'}v(0)`$, because $`\|\Pi_{N'}v(0)\|_s\le K_0`$. So the uniform bound and the local theory give convergence on $`[0,T]`$.
* *Second estimate in (26.4).* The four terms are at most $`CP`$, or smaller than every power of $`\log\frac1\varepsilon`$.
* *Remark 1.* The most restrictive condition is the second exponent in Step 1. It gives $`M<\frac s2-8\tau-\frac{3d+1}2`$, as stated.

**(e) 30.5.** With $`c_5^d=(8\cdot3^d\log A)^{-1}`$ and $`a'>3^d\log A`$ we have $`2a'c_5^d>\frac14`$. This is exactly what is needed for $`r_0=\eta^{1/4}`$, and it is the only place where the threshold for $`a`$ is used (the second inequality in (30.9) needs only $`7^{-d}ac_5^d>2c_8`$, which is weaker). *All harmonics:* the construction starts with $`J|_{B_L}`$. The vectors $`\kappa''`$ are in $`ℝ^{B_L}`$, so all increments are orthogonal to each other and to $`J-J|_{B_L}`$. $`J^*`$ has support in $`B_L`$, so $`\kappa\cdot J^*`$ depends only on $`\kappa|_{B_L}`$, which is an integer vector with $`|\cdot|_1\le8`$. So the alternative holds for all $`\kappa\inℛ`$, and the right side of (30.2) is $`0`$. The number $`\delta=2\delta_1=\frac{\rho c_8}{2(s-1)}`$ depends on $`d`$ and $`s`$ only (and on $`\tau`$ through $`s_0`$). For $`\beta>d`$ all sums over $`|n|\ge cL`$ are smaller than every power of $`\eta`$.

**(f) 30.6.** The cancellation is used correctly. Proposition 27.2 and Lemma 29.2 are statements on $`\frac12\{H_4,\chi_2\}`$ and $`\{E_4,H_4\}`$, and $`F_6`$ does not enter there. $`[F_6]_{\rm res}`$ goes into $`h_1^0`$, about which only is used that it is a function of the actions of size $`𝐁^2`$. The new term in $`h_2`$ is $`[\{F_6,\chi_2\}]_{\rm res}`$; I re-derived it from the Lie series and checked it by exact algebra. In the modified energy $`\{W,F_6\}`$ is compensated by $`E_6^\flat`$ without a remainder, because the resonant monomials of $`F_6`$ have $`g=0`$. (29.5) holds for the coefficients of $`E_6^\flat`$ in all three cases ($`x^\rho<C_{10}y^2`$, (D1), (D2)). The new terms of order $`\eta^3`$, $`\{E_4,F_6\}`$ and $`\{E_6^\flat,H_4\}`$, are $`O(x_\Theta^{-\rho})`$. The two examples for $`F_6`$ are in the class.

**(g) 30.8.** (i) is 30.4 one order lower. I checked every quoted formula of Section 20: $`x\le5|q_2|`$, $`x\le256|q_3|^2`$, the weight $`|q_3|^{4\tau}`$, the error $`C\Theta_h^s(\eta^3𝐁^4+\varepsilon^{12})\le\eta^{2.7}`$ with the $`𝐁`$ of 20.3. (ii) With $`x\le C|q_3|^{d+1}`$ and $`\sigma_1=2(d+1)\tau`$ both exponents in Step 1 are right, and $`s-(d+1)M-\sigma_1=\frac s2-\sigma_1>\frac d2`$. For $`d=1`$ the result agrees with (i). *The last sentences are covered:* Corollary 4.1.3 of Part 2 has the exponent $`s-\frac12`$, and Proposition 19.3 with Corollary 7.1.1 of Part 3 gives $`804(1+s)`$ up to constant factors, which are absorbed by $`805(1+s)`$.

**(h) The public page.** Every sentence of item (10) is proved in the text, with the restrictions F3 and F4. "The weaker condition is not enough for our proof" is Proposition 26.1(ii). The changed clause of (7) needs F1. "What remains open" is correct with F5: the function in Proposition 30.4 is not local, the texts contain no upper bound for the cubic equation under (DC), and the sentences on (5), (6) and (9) agree with the present sheet and with Part 4. The three LaTeX blocks compile inside a copy of the present `problem.tex` (without the packages `lmodern` and `enumitem`, which are not installed on my machine).

**The author's list of corrections to Part 4.** W-1, W-2 and W-4 are right, and W-3 is right with the half-sentence of F3. In W-2 the two exponents $`\frac s{4d}`$ and $`\frac s{2d(d+1)}`$ are attributed to the right hypotheses.

**32.1, 32.2, 32.4.** Each item agrees with a statement of the text or of the earlier parts. I looked up the quoted places: item 2 of 32.1 (Part 2, Section 11, *Not settled* 1), item 3 of 32.2 (Part 4, Section 24, *Growth and exchange of energy*), and the remark on $`\varphi(z)=O(z^q)`$ in *What is trivial* (speed $`O(\varepsilon^{2q+2})`$, time $`c\,\varepsilon^{-2q}`$). The delicate steps 1 to 8 in 32.4 describe the proofs correctly, and the numbers in the list of tests agree with the stored outputs. The table "What is used from Part 4" is complete for my sections.

## 4. Second derivations

### 4.1 The critical estimate (30.3), without the functional $`Q+\eta^2Q_1`$ and without the conservation law (28.5)

Let $`t_0,J^*,r,𝒰,𝒩^*,\rho_\kappa`$ be as in the proof of Proposition 30.2, and $`G_2=\sum_{\kappa\in𝒩^*}\rho_\kappa h_2^\kappa`$. As long as $`z\in𝒰`$, (28.4) gives
```math
\dot J=-i\eta^3\sum_{\kappa\inℛ}\kappa\,h_2^\kappa+E,\qquad|E|\le C(\eta^4𝐁^4+\eta^5𝐁^5+\varepsilon^{20})\le\eta^{3.9},
```
and therefore
```math
\tfrac12\tfrac d{dt}|J-J^*|^2=-i\eta^3\sum_\kappa(\kappa\cdot J)h_2^\kappa+i\eta^3\sum_\kappa(\kappa\cdot J^*)h_2^\kappa+O(r\,\eta^{3.9}).
```

*First sum.* It is $`\frac{\eta^3}\lambda\{h_2,h_0\}`$. By (28.4) $`\frac d{dt}h_2(z(t))=\eta\{h_2,h_0\}+\eta^2\{h_2,h_1^0\}+\eta^4\{h_2,h_3\}+\dots`$, so the first sum is $`\frac{\eta^2}\lambda\frac d{dt}h_2+O(\eta^4𝐁^5)`$.

*Second sum, $`\kappa\in𝒩^*`$.* Here $`(\kappa\cdot J^*)h_2^\kappa=\rho_\kappa(\kappa\cdot J)h_2^\kappa`$. So this part is $`-\frac{\eta^3}\lambda\{G_2,h_0\}=-\frac{\eta^2}\lambda\frac d{dt}G_2+O(\eta^4𝐁^5/r)`$.

*Second sum, $`\kappa\notin𝒩^*`$.* It vanishes for support in $`B_L`$, and otherwise $`|q_1|>L`$. So this part is at most $`16r\,\eta^3\theta_L`$.

Since $`|h_2|+|G_2|\le C𝐁^3`$, integration gives
```math
|J(z(t))-J^*|^2\le r^2+C\eta^2𝐁^3+C\,\frac{\eta^{3.9}(t-t_0)}r+32\,r\,\eta^3\int_{t_0}^t\theta_L\,dt',
```
which implies (30.3). In the situation of 30.5 the last term is absent. The derivation shows where the convexity enters: the coefficient of $`J`$ in $`\nabla h_0`$ is a multiple of the identity, so $`\sum_\kappa(\kappa\cdot J)h_2^\kappa`$ is a total derivative up to higher order. It also shows that $`h_1^0`$ enters only through $`\{h_2,h_1^0\}`$ and $`\{G_2,h_1^0\}`$, which are one order smaller. The algebraic identity behind it was checked exactly (`t2_brackets_exact.py`).

### 4.2 Step 2 of 30.4, without the function $`W_b`$

By the formula for $`\dot J`$ above, for $`0\le t<T_*`$,
```math
\sum_{2\Theta<\omega_n\le2\Theta_h}\omega_n^s\big|J_n(z(t))-J_n(z(0))\big|\le\int_0^t\Big(\eta^3\sum_{\kappa\inℛ}\ \sum_{2\Theta<\omega_n\le2\Theta_h}|\kappa_n|\,\omega_n^s\,|h_2^\kappa|+C\Theta_h^s(\eta^4𝐁^4+\eta^5𝐁^5+\varepsilon^{20})\Big)dt'.
```
If the inner sum is not empty for a harmonic $`\kappa`$, then $`g_+x^2>2\Theta=2L^2`$, and $`\sum_n|\kappa_n|\omega_n^s\le8g_+^sx^{2s}`$. As in the text $`x^{2s}\le CL^{-M}|q_1|^s|q_2|^s|q_3|^{2M}`$, and with Lemma 28.2 the sum over $`\kappa`$ is at most $`CL^{-M}\|z\|_s^3|z|^{2k-3}`$, where $`2k=|\kappa|_1`$. So the left side is at most $`C(c_7+\eta^{0.6})`$. This gives the same bound for $`\sum_{2\Theta<\omega_n\le2\Theta_h}\langle n\rangle^{2s}|v_n(t)|^2`$ and the same exponent $`\frac s{4d}`$. It is even a little stronger than (30.8), since the single actions are estimated. So the exponent in Theorem 11(b) does not depend on the special choice of $`w^b`$.

## 5. Attempts to break the statements

All programs are in `checks/part-5-audit-b`, their outputs are in `out_tests.txt` there. "Exact" means rational numbers. None of this is a proof.

* `t1_confinement_exact.py` (exact): Lemma 30.1 and its version in 30.5, with all harmonics of six and eight indices in a box ($`652`$ for $`d=1`$, $`1126`$ for $`d=2`$), random and nearly resonant actions, up to $`9`$ steps. Size of $`r`$, the alternative, orthogonality of the increments, and the Gram determinant are right in all $`360`$ cases.
* `t2_brackets_exact.py` (exact, at random points of $`ℚ(i)^n`$, $`d=2`$): formula (30.2), $`\{W_b,h_2\}=-i\sum(\kappa\cdot w)h_2^\kappa`$, and the complete identity behind 4.1. $`h_2`$ contains harmonics with eight indices and with six indices times $`|z_l|^2`$, and $`h_1^0,h_3`$ are random. In general $`\{Q_1,h_1^0\}\ne0`$, as the text says.
* `t3_normalform_F6.py` (exact polynomial algebra, $`d=1,2`$): the formula for $`h_2`$ with the additional term of 30.6, $`\{W,F_6\}+\{E_6^\flat,\Lambda\}=0`$, and the derivative of the modified energy order by order.
* `t4_flow.cpp` (floating point): a system with $`12`$ modes, the octet of Proposition 26.1(i), the sextuple (26.6) with a factor $`\sum c_l|z_l|^2`$, and a random $`h_1^0`$. Up to $`t=4\eta^{-3}`$ the actions change by about $`0.43\,\eta`$ to $`0.44\,\eta`$ at an exact resonance, and by about $`12\,\eta^2`$ to $`20\,\eta^2`$ away from it, for $`\eta=0.08,0.04,0.02`$. So the actions do not drift, as (30.3) says.
* `t5_enumeration.py` (integers): Lemma 28.2 for all harmonics in boxes, $`d=1,2,3`$ (about $`29000`$ harmonics), and the injectivity of $`q_1\mapsto q_2`$ which is used in (28.7) and (30.8).
* `t6_exponents.py` (exact): all exponents in 30.3 to 30.5 and 30.8, Remark 1 of 30.4, and the claim in F1 about $`M=\frac s4`$ under (A1), (A2).
* I ran again four of the author's programs which concern my part (`p5_identities.py`, `p5_brackets.py`, `p5v7_checks.py`, `check_p5v2_exponents.py`). The results are the stored ones.

By hand I tried to contradict the statements with one large mode, with data on the edge $`|n|\approx L/7`$ or $`|n|\approx L`$, with $`\kappa\cdot J^*=0`$ for many harmonics at the same time, with both signs of $`\lambda`$, with harmonics which have only few indices in $`B_L`$, and with the case $`d=1`$, $`F=0`$, where the actions are almost constant for all times. No contradiction.

## 6. What I did not check

* Sections 27 to 29 were only read and re-derived quickly. The verdict on Theorem 11 depends on them. Sections 30.7, 31 and 32.3 were only read.
* I did not search the literature.
* I did not re-run the programs which belong to the other sections.

## 7. Comparison with the reports of the two agents who checked earlier versions for the author

After Sections 1 to 6 were written, I read six reports of these two agents and one file with suggestions. (They are not published. I did not read a second file with suggestions; it is about 30.7 and Section 31.) After that no finding and no verdict was added, removed or changed. I only added the reference in F1, the compile test and the paragraph on the author's list of corrections to Part 4, and I made the wording of F1, F5 and of a few sentences in Sections 3 and 6 more precise.

* Both agents reach the same verdict for my sections. Their exponents and constants agree with mine.
* All their corrections to my sections are carried out in v1: $`T\le\eta^{-3.1}`$ in 30.4, the terms $`\{E_4,F_6\}`$, $`\{E_6^\flat,H_4\}`$ and $`\{E_6^\flat,F_{2i}\}`$ and the new example in 30.6, the reference to Corollary 7.1 in 30.8, and the restriction to tori with (DC) in 32.1 and 32.2.
* None of the findings F1 to F7 is in these reports. F1 is close to a remark of the first agent on item (10), which was carried out there; the same care is needed for the new clause of (7).
* Step 2 of 30.4 and Proposition 30.5 were proposed by the second agent and checked by the first agent. My check is independent of both, and 4.2 is a different derivation of the decisive estimate.
