*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.md` (one file at that time), Section 2 and Sections 3.1 to 3.5; the other parts are the subject of the reports `AUDIT-NLS-INTERVAL-DIRICHLET-2.md`, `AUDIT-NLS-INTERVAL-DIRICHLET-3.md`, `AUDIT-NLS-INTERVAL-DIRICHLET-4.md`, `AUDIT-NLS-INTERVAL-DIRICHLET-5.md`, `AUDIT-NLS-INTERVAL-DIRICHLET-6.md`, `AUDIT-NLS-INTERVAL-DIRICHLET-7.md`. The findings F1 to F8 concern wording and notation; all are carried out in the published version. [K] is the note on the circle, `NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md`. The programs are in `checks/nls-interval-dirichlet-audit-1`. sha256 of the original report: 3c26b3c954cd8c25a241397642cd10765b63c6f88fa22ab5d2d9f0ed2b00ffda.*

# Audit of Sections 2 and 3.1 to 3.5 (NLS on an interval, Dirichlet conditions)

**Object.** The audited version of `NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.md` (one file at that time), 268,740 bytes, sha256 `6fcefa69a89b778c9c12810d0392d98e17a08640eff043142c1907d95088b5f3` (checked before and after the work). I did not look for reports of other auditors on this text. I audited the corresponding part of [K] earlier. For the new text I recomputed every step again, also where the wording is the same as in [K].

"Section" means a section of the text, "Part" a part of this report.

## Part 1. Verdict

**Sections 2 and 3.1 to 3.5 as a whole: VALID.** I found no gap, and no error in a statement, an estimate or a constant. Seven remarks concern the wording of my part (F1 to F7), one concerns Section 3.6 (F8). All are cosmetic, and no later step depends on them.

| Item | Verdict |
|---|---|
| 2.1: odd points, (2.1) to (2.4), equal flows | VALID (F4) |
| 2.2: brackets, monomials, (2.5), symmetry $`𝖲`$, folded index | VALID (F1) |
| Lemma 2.1 | VALID (F2, F3: two wordings should be made precise) |
| (2.6), Lemma 2.2, last paragraph of 2.3 | VALID (F3) |
| 3.1: norm, (3.1), trees | VALID (F5) |
| Lemma 3.1 with its last assertion, *Majorants*, (3.2) | VALID (F6) |
| (3.3) and the injective choice of the leaves | VALID |
| Lemma 3.2(a), (b) and the remark after the proof | VALID |
| Lemma 3.3 | VALID |
| Lemma 3.4(a), (b) | VALID |
| 3.4: (3.4), (3.5), diagonal and non-diagonal $`\lambda'`$ | VALID |
| Lemma 3.5 | VALID |
| 3.5: class $`𝒢`$, uniqueness of the $`c_k`$, norm, remarks (i), (ii) | VALID (F7) |
| Lemma 3.6 with (3.7), (3.8) | VALID (second derivation in Part 5) |
| The set $`𝒫`$ and (3.9) | VALID |
| Lemma 3.7(a), (b), (c) | VALID (second derivation of (b) in Part 5) |

My part contains no propositions, theorems or corollaries.

## Part 2. Findings

**F1. Section 2.2, the letter $`I_n`$.** In "For $`u_n=I_n^{1/2}e^{-\mathrm i\theta_n}`$ (one variable for every $`n\inℤ`$)" the number $`I_n`$ is $`|u_n|^2`$. But (2.2) defines $`I_j=|u_j|^2+|u_{-j}|^2`$, and the next sentence uses this meaning. The proof of Lemma 2.1 writes $`𝖨_h`$ for $`|u_h|^2`$. Severity: notation. *Corrected text:* "For $`u_n=𝖨_n^{1/2}e^{-\mathrm i\theta_n}`$, $`𝖨_n=|u_n|^2`$ (one variable for every $`n\inℤ`$), the equations are $`\dot\theta_n=\partial_{𝖨_n}F`$, $`\dot{𝖨}_n=-\partial_{\theta_n}F`$."

**F2. Lemma 2.1, "it does not change if the modes are renamed injectively".** Read literally, this is stronger than what is proved. It holds only for renamings which preserve (2.5). Example for $`p=1`$: $`u_0^2\bar u_1\bar u_{-1}`$ has a non-zero coefficient; after the renaming $`-1\mapsto2`$ the monomial $`u_0^2\bar u_1\bar u_2`$ violates (2.5) and has the coefficient $`0`$. By the convention in 2.2 all monomials satisfy (2.5), so the right version is meant; the proof gives it, and Proposition 3.9 assumes exactly this version. Severity: wording. *Corrected text:* "… if the modes are renamed injectively such that (2.5) remains true."

**F3. Lemmas 2.1 and 2.2 with infinitely many modes.** In [K] only the modes $`|n|\le N`$ occur. Here all $`n\inℤ`$ occur, so $`P_{\rm red}`$ is not a polynomial but a series with terms of degree $`\le2d+2`$. Lemma 2.2 says "is the solution", although existence and uniqueness for the infinite system are not discussed there. Nothing is missing later: convergence is settled in 3.7, and Proposition 9.5(a) uses only the computation in the proof of Lemma 2.2, with an error term. Severity: wording. *Corrected text, to be added after Lemma 2.1:* "$`P_{\rm red}`$ is a series with infinitely many monomials of degree at most $`2d+2`$. It converges absolutely if $`\sum_n|u_n|<\infty`$, and all identities are used only for such $`u`$." *In Lemma 2.2:* "is a solution" in place of "is the solution".

**F4. Section 2.1, equal flows, and the component $`\theta_*`$.** The italic statement after (2.4) concerns the components $`u_n`$. In 5.5 the Hamiltonian is replaced by another one with the same values at the odd points, and later (Sections 9.1 to 9.3, for instance in Lemma 9.4 and in the proof of Proposition 9.5(a)) the component $`\theta_*`$ of the flow is used as well. Severity: a trivial half-sentence is missing. *Text to be added at the end of 2.3:* "If two functions of $`(u;m)`$ which are invariant under $`𝖲`$ coincide at all odd points for all $`m`$, then their derivatives $`\partial_m`$ coincide there, too. So on the odd points their flows have also the same component $`\theta_*`$."

**F5. Section 3.1, "times a multinomial coefficient $`\le`$ (number of orderings)".** The factor is equal to the number of different orderings of $`\lambda`$, and the proof of Lemma 5.5 uses this exact number. Severity: cosmetic. *Corrected text:* "times the number of different orderings of $`\lambda`$".

**F6. Lemma 3.1, partial sums over trees.** In 3.6 (Step 1 (3), (4), Step 2 (3), (4)) the lemma is applied to those trees which satisfy one alternative of Lemma 3.4, with a weight at a vertex which depends on the tree. The first part of the lemma is stated only for the sum over all trees. The last statement of *Majorants* covers what is needed. Severity: wording. *Text to be added there:* "So the estimates hold also for the sum of the absolute values of the contributions of any set of trees, if the hypothesis on the weights is satisfied for the trees of this set."

**F7. Section 3.5, definition of $`b_r(F)`$.** "for every $`\lambda'`$ with $`r-2`$ letters" should be "for every $`\lambda'`$ with $`r-2`$ letters and $`c'\in\{0,\pm2\}`$", because $`F_{\lambda'}`$ is defined only for these $`\lambda'`$. For "(The numbers $`c_k`$ are holomorphic functions of $`m`$.)" a reason could be added: "as uniform limits, $`c_0=\lim F_{\lambda'}(h)`$, $`c_1=\lim h(F_{\lambda'}(h)-c_0)`$, and so on". Severity: cosmetic.

**F8 (outside my part, Section 3.6).** Lemma 3.1 requires weights $`\ge1`$. The weights $`|D|`$, $`|D|/D_l`$, $`V_1|D|/D_l`$, $`V_1|D|`$ are $`\ge1`$ only on the support of $`F`$, which is sufficient. Severity: cosmetic. *Corrected text:* $`\max(1,\cdot)`$, or in Lemma 3.1 "$`𝔴_1\ge1`$ on the support of $`F`$".

## Part 3. Answers to six groups of questions

**(a) Sections 2.1, 2.2: odd points, folded index, symmetry, brackets.** All right.

- *Invariance of the odd points.* $`𝖲`$ is linear, preserves the brackets, and $`F\circ𝖲=F`$. So $`𝖲`$ commutes with the flow of $`F`$, and the set of its fixed points is invariant. I checked the hypothesis for all flows in the text: $`F_{(1)}`$; the functions $`F_i`$, $`F_j`$ of the sweeps (all sets $`𝒮`$ satisfy $`𝖲𝒮=𝒮`$, and $`D(𝖲\lambda)=D(\lambda)`$); the truncated compositions $`\Xi_L`$ in 10.1; the functions $`F_n`$ of Section 6; $`K`$, $`H_0`$, $`h_n`$.
- *Brackets.* If $`F`$ is invariant under $`𝖲`$, then at odd points $`\{G,F\}`$ is equal to the bracket of $`G_{\rm odd}`$ and $`F_{\rm odd}`$ in the variables $`q_j`$. Nothing about $`G`$ is needed.
- *The factor 2.* $`\partial_{\bar q_j}F_{\rm odd}=\sqrt2\,\mathrm i\,\partial_{\bar u_j}F=\mathrm i\dot q_j`$; no factor is lost in (2.4). The action conjugate to $`\vartheta_j`$ is $`I_j=|q_j|^2=2|u_j|^2`$. In the whole phase space $`\{h,X^\lambda\}=-\mathrm i(\kappa(\lambda)\cdot\partial_Ih)X^\lambda`$ for functions $`h`$ of the $`I_j`$. Both forms are used later, and they agree.
- *Folded index.* At odd points $`X^\lambda`$ has the phase $`e^{\mathrm i\kappa\cdot\vartheta}`$, or vanishes if the mode $`0`$ occurs. So the criterion $`\kappa=0`$ is right, and the example with $`a-c+l=0`$ is right (its momentum is $`2(a-c+l)`$).

**(b) Section 2.3: simple pairs, the mass with an angle, independence of $`N`$.** All right.

- *Simple pairs.* When $`\sum_h𝖨_h`$ is replaced by $`m`$, only the sums $`\sum_h𝖨_h^a`$ with $`a\ge2`$ and powers of $`𝖨_h`$ with $`h\in\,\mathrm{supp}\,\varkappa`$ remain. Neither can create a simple pair.
- *Independence of $`N`$.* $`P_{\rm red}`$ is defined with all modes, before any truncation. The restriction to $`|n|\le N`$ is made only in 5.5, for $`K\circ\Xi`$, by setting variables equal to $`0`$. So no coefficient depends on $`N`$.
- *The mass.* $`m`$ stays a parameter in all transformations, and $`𝐦(u)`$ is preserved by all flows with (2.5). On the orbits in Section 9 the condition $`m=𝐦`$ of Lemma 2.2 is satisfied (Lemma 9.2(c)), and $`\theta_*(0)=0`$.

**(c) Sections 3.1 to 3.3.** All right.

- *Lemma 3.1.* The factor $`r_1r_2`$, the sign and $`\mathrm{Sym}`$ in (3.1) are right. Every bracket costs at most $`3n/\delta`$, and $`n^n\le e^nn!`$. The last two assertions are right.
- *(3.3).* The leaves of a branch have the total charge $`\pm1`$. So every branch contains a leaf, also if the letter has the mode $`0`$.
- *Lemma 3.2.* I recomputed all four sign cases (Part 4).
- *Lemmas 3.3, 3.4.* I recomputed every alternative. The tests with 660 million random trees gave no violation, and every alternative of Lemma 3.4 is really needed (Part 6).

**(d) Section 3.4: true and mirrored pairs, $`h'=-h`$, (3.9).** All right. A pair has the charge $`0`$ or $`\pm2`$, so $`c'\in\{0,\pm2\}`$ is complete. Pairs whose modes are $`h`$ and $`\pm h`$:

- *True pair* $`\{(h,+),(h,-)\}`$: $`c'=0`$, $`p'=0`$, diagonal. $`D(\lambda)=D(\lambda')`$ does not depend on $`h`$.
- *Mirrored pair* $`\{(h,+),(-h,-)\}`$: $`c'=0`$, $`p'=2h`$. It carries the momentum $`2h`$, which $`\lambda'`$ must compensate. So $`2|h|\le(r-2)v(\lambda')<𝗊(\lambda')`$: a mirrored pair is never high, it is not in $`𝒫`$, and size bounds are sufficient for it (remark (i), Lemma 5.4(a)).
- *Pair of equal charge* $`\{(h,+),(-h,+)\}`$: $`c'=2`$, $`p'=0`$, non-diagonal, $`D=-2h^2+D'`$, and $`|h|`$ can be arbitrarily large. For large $`|h|`$ it belongs to $`𝒫`$ and is removed by the sweeps.

(3.9) follows from Lemma 3.2(b), because $`𝒫\subsetℛ`$ with room to spare ($`32`$ in place of $`8`$).

**(e) Section 3.5.** All right.

- *Existence and uniqueness.* For $`P`$ the expansion exists because $`P_{\lambda'}(h)`$ is constant for large $`|h|`$. The $`c_k`$ are unique, since they are successive limits for $`|h|\to\infty`$. So the infimum in $`b_r`$ is attained, $`b_r`$ is a seminorm, and $`c_k`$ is linear in $`F`$.
- *Remark (i).* With $`x=𝗊^2/|h|\ge1/K`$: $`B+\sum_{k\le5}Bx^k\le7B(Kx)^6`$. Right.
- *$`|h|>2𝗊`$ against $`|h|>2𝗊^2`$.* For $`|h|>2𝗊`$ the letters of the pair do not occur in $`\lambda'`$, so $`P_{\lambda'}(h)`$ is constant. For $`|h|\ge2𝗊^2`$ the expansion of $`1/D`$ converges (Lemma 3.5). For $`|h|\ge4\Gamma𝗊^2`$ membership in $`𝒮`$ is decided by $`\lambda'`$ alone. For smaller $`|h|`$ only sizes are used, by remark (i). The text keeps these ranges apart correctly.
- *The zero of order $`\ge1`$.* $`1/D=\zeta e(\zeta)`$ with $`\zeta=1/h`$ and one function $`e`$ for both signs of $`h`$. So a division raises the order by one (for $`c'=\pm2`$ even by two).
- *Constants for all $`r`$.* They are absolute in Lemma 3.7 and polynomial in $`R=r+2n`$ in Lemma 3.6. By (3.2) such powers cost only $`\delta^{-C}`$. No constant depends on $`\lambda'`$, $`m`$ or the number of the sweep, and none is used before it is chosen.

**(f) The cancellation of the odd powers between $`h`$ and $`-h`$.**

- *Where it is proved.* It is built into (3.6): the $`c_k`$ are the same for $`h>0`$ and $`h<0`$. It is not a consequence of $`𝖲`$, because $`𝖲`$ also changes $`\lambda'`$. It holds for $`P`$ (constant for large $`|h|`$) and for $`F_{(1)}`$ (Lemma 3.5). It is preserved by brackets (Lemma 3.6: $`h_w=\pm h+s_w`$, where the sign and $`s_w`$ depend on the scheme and not on $`h`$) and by truncations and divisions (Lemma 3.7).
- *Where it is used.* Only for the coefficients of $`P'`$ with diagonal $`\lambda'`$, in (3.18). There $`c_0=0`$ by the weight $`V_2`$, and the sum over $`h=\pm j`$ is $`2c_2j^{-2}+2c_4j^{-4}+O(j^{-6})`$. From there it enters Lemma 3.11(b), Lemma 5.4(c), Lemmas 5.5 and 5.6, and steps (3), (4) in the proof of Lemma 6.5.
- *Does it hold for every function used later?* Yes. The functions $`h_0`$, $`𝖯_0`$, $`V^{(l)}`$ are built from the coefficients of $`P'`$. In them $`|u_i|^2`$ and $`|u_{-i}|^2`$ are replaced by the same variable, so the two terms $`h=\pm i`$ occur together, with the same sign. If $`\lambda'`$ contains no letter of the modes in question, they also have the same number of orderings. If it contains such a letter, then $`a(\kappa)\le v(\lambda')`$, and sizes are sufficient; the same is true for mirrored pairs. The functions which are produced later are controlled by norms which contain the derivative $`\partial_\kappa`$ itself. No further cancellation is claimed or needed.

## Part 4. What was recomputed

**4.1 Differences from [K].** A program compared the two texts word by word. Lemmas 2.1, 2.2, 3.2, 3.3, 3.4 and their proofs are the same as in [K], apart from equation numbers, the letter $`𝖨_h`$ and the sentence on renaming in Lemma 2.1. New are 2.1, the symmetry and the folded index in 2.2, *Majorants* in Lemma 3.1, and all of 3.4 and 3.5. The old lemmas are now used with all $`n\inℤ`$ in place of $`|n|\le N`$. In Section 3 this does no harm: every statement concerns one monomial, and for given leaves there are only finitely many trees.

**4.2 Section 2.**

- *(2.1) to (2.4).* $`u_j=q_j/(\sqrt2\,\mathrm i)`$ follows from (1.2). $`\bar u_{\pm j}=\pm\mathrm i\bar q_j/\sqrt2`$ gives the formula for $`\partial_{\bar q_j}`$. At odd points $`\partial_{\bar u_{-n}}F=-\partial_{\bar u_n}F`$.
- *2.2.* $`\{𝒩,X^\lambda\}=-\mathrm iD(\lambda)X^\lambda`$ with $`k_n=\#(n,-)-\#(n,+)`$. $`X^\lambda\circ𝖲=X^{𝖲\lambda}`$, because $`|\lambda|`$ is even. $`D(\bar\lambda)=-D(\lambda)`$, so the generating functions are real.
- *Lemma 2.1.* The multiplicities of a mode of $`\varkappa`$ are not $`(1,1)`$ and do not become $`(1,1)`$ after multiplication by a power of $`𝖨_h`$. All $`\varkappa`$ which belong to a given monomial $`\lambda`$ have $`k(\varkappa)=k(\lambda)`$. So (2.5) holds for $`\varkappa`$ if and only if it holds for $`\lambda`$, and the coefficient depends only on multiplicities. In degree $`4`$ with $`k=0`$ only $`|u_n|^4`$ occurs, with $`-\frac b2`$ for $`p=1`$ and a multiple of $`m^{p-1}`$ for $`p\ge2`$. The term of degree $`0`$ is $`bm^2+O(m^3)`$.
- *Lemma 2.2.* $`\partial_{\bar u_n}H=\partial_{\bar u_n}K+u_n\partial_mK`$ at $`m=𝐦(u)`$, and $`\partial_{\bar u_n}K(e^{-\mathrm i\varphi}w)=e^{-\mathrm i\varphi}\partial_{\bar u_n}K(w)`$.

**4.3 Section 3.1.** $`re^{-\delta(r-2)}\le\frac1{e\delta}+2\le\frac3\delta`$; $`r-2=(r_1-2)+(r_2-2)`$ makes $`\rho^{r-2}`$ multiplicative; $`r+2n\le3nr`$. For Lemma 3.1 the majorants are used with $`g=\sup𝔴_0|\widetilde G|`$, $`f=\sup𝔴_1|\widetilde F|`$. For the leaf map: summing (2.5) over the vertices of a branch gives the charge and the momentum of the letter; the branches at one vertex are disjoint, hence the injectivity.

**4.4 Lemma 3.2.** (a) $`|D|=2|a-c||a-d|`$. If $`|D|<w_1/8`$, then $`|b-a|\le w_1/8`$. (b) With $`n_1+\varsigma_2n_2+\varsigma_3n_3=-s`$, $`|s|\le w_1^{1/2}/8`$:

- $`(+,+,+)`$: $`D'\ge w_1^2`$.
- $`(+,-,+)`$ and $`(+,+,-)`$: $`D'=-2(n_1+s)(n_\nu+s)+s^2`$, $`\nu=3`$ or $`2`$.
- $`(+,-,-)`$: $`D'=2(n_2-s)(n_3-s)-s^2`$, $`|n_2|\ge\frac12(w_1-|s|)`$.

A vanishing factor would give a pair of conjugate letters, which was cancelled before. The bounds $`w_1`$, $`w_1`$, $`\frac34w_1`$ and the loss $`w_1/64`$ are right. The remark ($`D=0`$, $`k\ne0`$ imply $`|k|\ge6`$) follows from (a) for the reduced monomial.

**4.5 Lemmas 3.3, 3.4.** The points where an error could hide:

- *Preparation.* The root may have $`k_i\ne0`$ at first; the sum over its component shows that it does not. A component with $`t`$ vertices has $`2(t-1)`$ letters of mode $`i`$ on edges, so only one component exists, and each of its vertices has exactly two letters of mode $`i`$.
- *(a).* A bad vertex would give four leaves $`\ge\langle i\rangle/(2R)>v_1`$, but only two leaves are larger than $`v_1`$.
- *(b), the claim.* At the first $`v_s`$ with $`𝔠_s\neq𝔠`$ all letters with the mode of $`𝔠`$ are large. So they are $`\bar{𝔠}`$ and possibly $`𝔠_s=\bar{𝔠}`$, and nothing cancels. The vertex has at most two large letters, so it is not bad.
- *(b), Case 1.* At least three of the four letters are leaves or have branches without the root. If all three are equal (as letters) to their large leaves, two of them are conjugate, against Lemma 3.2(a). Otherwise the claim gives a good vertex which is not the root.
- *(b), Case 2.* The cases are $`O=\emptyset`$; one letter; two conjugate letters; two other letters with $`v`$ the root or not. In the last case $`\langle𝔠\rangle\ge\frac34\langle j\rangle`$.
- "Good" and "bad" do not exclude each other, $`\langle i\rangle=\langle j\rangle`$ (for instance $`i=-j`$) is allowed, and the proof is right in these cases, too.

**4.6 Section 3.4 and Lemma 3.5.** (3.4) and (3.5) are right in the three cases.

- $`c'=0`$: $`\tau=(p'^2+D')/(2p')`$ satisfies $`|\tau|\le(r-2)v^2\le\frac18𝗊^2`$, since $`8(r-2)\le r^2`$. So $`|D^{-1}|\le\frac8{15}|\zeta|`$.
- $`c'=\pm2`$: the factor in parentheses in $`D=\mp2\zeta^{-2}(1\mp p'\zeta+\dots)`$ differs from $`1`$ by at most $`\frac14`$. So $`|D^{-1}|\le\frac23|\zeta|^2`$.

**4.7 Section 3.5.**

- *Lemma 3.6.* A path vertex has exactly two path letters, with modes $`\pm h+s`$, $`|s|\le(r-2)v\le𝗊`$; all other letters are $`\le(r-2)v`$ and independent of $`h`$. $`𝗊_w\le R𝗊`$. With $`\zeta_*=1/(8R^2𝗊^2)`$: $`|s_w\zeta|\le\frac12`$, $`2𝗊_w^2\zeta_*\le\frac14`$, $`|g_w|\le\frac43B_w`$, $`|\rho_w|\le B_w(2R^2𝗊^2/|h|)^6`$. The telescoping, Cauchy's estimate and the use of remark (i) with $`K=16R^2`$ are right. The sum over the schemes is bounded by *Majorants*. If all path vertices were diagonal, the two leaves of the pair would be conjugate.
- *$`𝒫`$.* Both letters of the pair are larger than all letters of $`\lambda'`$, so $`\lambda'`$ is determined by $`\lambda`$. $`w_4(\lambda)\le v(\lambda')=𝗊/r\le w_1^{1/2}/(32r)`$.
- *Lemma 3.7(a), (b).* For $`|h|\ge4\Gamma𝗊^2`$ both modes are $`\ge2\Gamma𝗊^2`$, and $`\lambda\in𝒮`$ if and only if $`\lambda'`$ is non-diagonal and $`𝗊\in Q`$. In the disc $`|\zeta|\le1/(2𝗊^2)`$ the product is at most $`\frac1{2𝗊^2}\cdot2B`$. The rest is remark (i) with $`K=4\Gamma`$.
- *Lemma 3.7(c).* For diagonal $`\lambda'`$ and $`|h|\ge v(\lambda')`$ the numbers $`D`$, $`w_1(k)`$ and $`w_4`$ do not depend on $`h`$, nor on its sign. So the truncation multiplies all $`c_k`$ by the same number.

## Part 5. Second derivation of Lemma 3.6 and of Lemma 3.7(b)

This derivation uses no holomorphic functions, only the binomial series and explicit formulas for the $`c_k`$.

**Lemma A (shift).** Let $`\varphi(h)=\sum_{k\le5}c_kh^{-k}+\rho(h)`$, $`|c_k|\le BQ^k`$, $`|\rho(h)|\le B(Q/|h|)^6`$ for $`h\ne0`$. Let $`\varsigma=\pm1`$, $`|s|\le S`$, $`Q'=Q+S`$. Then $`\psi(h)=\varphi(\varsigma h+s)`$ has the coefficients
```math
c_0^*=c_0,\qquad c^*_m=\varsigma^m\sum_{k=1}^m(-1)^{m-k}\binom{m-1}{k-1}s^{m-k}c_k\quad(1\le m\le5),
```
the same for both signs of $`h`$; $`|c_m^*|\le BQ'^m`$; and for $`|h|\ge2Q'`$ the remainder is at most $`66B(Q'/|h|)^6`$.

*Proof.* $`(\varsigma h+s)^{-k}=\sum_{m\ge k}\varsigma^m(-1)^{m-k}\binom{m-1}{k-1}s^{m-k}h^{-m}`$ for $`|h|>|s|`$, for both signs of $`h`$. As $`\sum_k\binom{m-1}{k-1}S^{m-k}Q^k=Q(Q+S)^{m-1}\le Q'^m`$, the coefficients are bounded as asserted, and the terms with $`m\ge6`$ give at most $`2B(Q'/|h|)^6`$. Since $`|\varsigma h+s|\ge\frac12|h|`$, $`|\rho(\varsigma h+s)|\le64B(Q/|h|)^6`$. ∎

**Lemma B (product).** For $`i\le t`$ let $`|\varphi_i|\le B_i`$, $`|c^{(i)}_k|\le B_iQ^k`$, with remainders at most $`66B_i(Q/|h|)^6`$ for $`|h|\ge2Q`$. Then $`\prod\varphi_i`$ has the coefficients $`c_k=\sum_{k_1+\dots+k_t=k}\prod_ic^{(i)}_{k_i}`$, $`|c_k|\le2^{t+4}Q^k\prod B_i`$, and for $`|h|\ge4Q`$ the remainder is at most $`\bigl(66\,t(\tfrac43)^{t-1}+2^{t+6}\bigr)\prod B_i\,(Q/|h|)^6`$.

*Proof.* There are $`\binom{k+t-1}k\le2^{k+t-1}`$ terms in $`c_k`$. For $`|h|\ge4Q`$ the polynomials $`p_i=\sum_{k\le5}c^{(i)}_kh^{-k}`$ satisfy $`|p_i|\le\frac43B_i`$. Telescoping bounds $`\prod\varphi_i-\prod p_i`$. The terms of $`\prod p_i`$ with $`k\ge6`$ give at most $`2^{t-1}\sum_{k\ge6}(2Q/|h|)^k\prod B_i\le2^{t+6}(Q/|h|)^6\prod B_i`$. ∎

**Lemma 3.6.** Fix a scheme. For a path vertex $`w`$ the factor is $`F_{\lambda_w'}(\varsigma_wh+s_w)`$ (with $`G`$ in place of $`F`$ for the root), where $`|s_w|\le𝗊`$ and $`𝗊_w^2\le R^2𝗊^2`$. Lemma A with $`Q=R^2𝗊^2`$, $`S=𝗊`$ gives $`Q'\le2R^2𝗊^2`$. The factors at the other vertices do not depend on $`h`$. Lemma B with $`2R^2𝗊^2`$ in place of $`Q`$ and $`t\le n+1`$ bounds the $`c_k`$ of the scheme, and its remainder for $`|h|\ge8R^2𝗊^2`$. For smaller $`|h|`$ remark (i) with $`K=8R^2`$ applies. So the scheme satisfies (3.6) with $`C^{n+1}R^C\Pi`$ in place of $`B`$. The sum over the schemes is bounded by *Majorants*, and (3.2) gives the lemma.

*Order and (3.8).* In Lemma A, $`c^*_m`$ contains only $`c_k`$ with $`k\le m`$. In Lemma B, if the coefficients of one factor vanish for $`k<\mu'`$, then those of the product vanish for $`k<\mu'`$. If $`\lambda'`$ is non-diagonal, at least one path vertex is non-diagonal. This gives the last assertion of Lemma 3.6 and (3.8).

**Lemma 3.7(b).** Let $`\lambda'`$ be non-diagonal, $`𝗊\in Q`$, $`F'=-\mathrm iF/D`$ on $`𝒮`$, $`|h|\ge4\Gamma𝗊^2`$.

- $`c'=0`$: $`D^{-1}=-\frac{\zeta}{2p'}\sum_{j\ge0}\tau^j\zeta^j`$, so
```math
c_k(F',\lambda')=\frac{\mathrm i}{2p'}\sum_{l=\mu}^{k-1}\tau^{k-1-l}c_l(F,\lambda'),\qquad|c_k(F',\lambda')|\le\tfrac47B𝗊^{-2}𝗊^{2k}.
```
This is $`0`$ for $`k\le\mu`$. The remainder is at most $`(\frac4{15}+\frac87)B𝗊^{-2}(𝗊^2/|h|)^6`$.
- $`c'=\pm2`$: $`D^{-1}=\mp\frac{\zeta^2}2\sum_{j\ge0}a_j\zeta^j`$ with $`a_{-1}=0`$, $`a_0=1`$, $`a_j=\pm p'a_{j-1}-\frac12(p'^2\mp D')a_{j-2}`$, $`|a_j|\le(1.37\,𝗊)^j`$, so
```math
c_k(F',\lambda')=\pm\frac{\mathrm i}2\sum_{l=\mu}^{k-2}a_{k-2-l}\,c_l(F,\lambda'),
```
which is $`0`$ even for $`k\le\mu+1`$. Here $`1.37\,𝗊\le0.35\,𝗊^2`$, so $`|c_k(F',\lambda')|\le B𝗊^{-4}𝗊^{2k}`$, and the remainder is at most $`2B𝗊^{-4}(𝗊^2/|h|)^6`$.

For $`|h|<4\Gamma𝗊^2`$ use $`|F'_{\lambda'}|\le2B/(\Gamma Q_0^2)`$ and remark (i) with $`K=4\Gamma`$. If $`\lambda'`$ is diagonal or $`𝗊\notin Q`$, then $`F'_{\lambda'}(h)=0`$ for $`|h|\ge4\Gamma𝗊^2`$, and all $`c_k`$ vanish. ∎

All formulas of this part were also compared with exact expansions by a program (Part 6).

## Part 6. Tests by programs

All programs were written for this audit. The comparisons are exact (rational numbers or 128 bit integers), except the weight $`W`$ in Lemma 3.3 (long double) and the test of Lemma 2.2 (double precision). The tests are evidence, not proof; the verdicts rest on Parts 3 to 5.

| Statement | Test | Result |
|---|---|---|
| 2.1, 2.2 | 60 pairs of random $`𝖲`$-invariant functions of degree 4 and 6: (2.4), brackets at odd points, inheritance of (2.5) and $`𝖲`$; folded index for 836 monomials | right; without $`𝖲`$-invariance the bracket identity fails in 20 of 20 cases, as it must |
| Lemma 2.1 | complete identity for $`p=1,\dots,4`$ and small $`N`$, dependence on multiplicities, $`𝖲`$ | right |
| Lemma 2.2 | both flows solved numerically, $`N=2`$, $`f(y)=0.7y-0.9y^2`$ | difference below $`10^{-14}`$; odd data stay odd |
| Lemma 3.2(a) | all 85,493,200 quadruples with modes up to 400 | no violation |
| Lemma 3.2(b) | 176.7 million monomials of degree 4 to 10 near the threshold, all signs | no violation; smallest quotient of the divisor and $`w_1`$: 1.99 (claimed: 0.5) |
| Lemma 3.3 | 660 million random trees with 2 to 7 vertices | no violation; largest quotient of the two sides: 0.016 |
| Lemma 3.4(a), (b) | 214.9 million of these trees satisfy the hypothesis | no violation; for each alternative there are more than 900,000 trees which satisfy only this one |
| (3.4), (3.5), $`𝒫`$, (3.9) | 16,338 decompositions; 151,412 elements of $`𝒫`$ | right; decomposition unique |
| Lemma 3.5 | 831,166 divisors | right; largest value of $`h/D`$: 0.516 |
| Lemmas 3.6, 3.7 | 6,300 cases with random functions of $`𝒢`$ of order 0, 1, 2, 3, 5, 6; three more runs with $`h`$ up to about $`10^{32}`$ | the same $`c_k`$ for both signs of $`h`$; order preserved by $`\mathrm{ad}_F^nG`$ ($`n=1,2`$), raised by one by the division |
| the same for the true functions, $`f(y)=y`$ | $`P`$, $`F_{(1)}`$, $`\{P,F_{(1)}\}`$, $`\mathrm{ad}^2_{F_{(1)}}P`$ | right |
| one complete symbolic sweep of 3.6 | degrees 8 and 10, 80 non-diagonal and 40 diagonal $`\lambda'`$ | order $`\ge1`$ after the sweep in all 80 non-diagonal cases ($`c_0\ne0`$ before the sweep in the cases where this was computed); the same $`c_k`$ for both signs of $`h`$ in all cases |
| Part 5 | shift lemma 4,000, product lemma 1,500, formula for $`c_k(F')`$ 374 cases | right |

Two observations for group (f):

- For diagonal $`\lambda'`$ the coefficient $`c_3`$ is in general not $`0`$ after the sweep. So the odd powers are really present, and they cancel only in the sum over $`h=\pm j`$.
- If the truncations by the later sets $`𝒮_{l+1},𝒮_{l+2},\dots`$ in (3.12) are left out, $`c_0\ne0`$ in 15 of 40 cases in which $`\lambda'`$ itself contains a high pair. With the truncations, as in the text, the order is always $`\ge1`$. So the program distinguishes the right procedure from a wrong one.

## Part 7. Later uses of my part

I followed the uses of Sections 2 and 3.1 to 3.5 in the following places and found no error there.

- *Proposition 3.9*, "The class $`𝒢`$", Step 1 (1), (2) and Step 2 (5). The formula $`c_k(P^{(\infty)},\lambda')=\sum_{l\ge s}c_k(\Delta_l,\lambda')`$ follows from Lemma 3.7(a). The gain of one order follows from (3.8) with $`\mu'=\mu+1`$.
- *Lemma 3.8* was tested with the random trees of Part 6: 10.6 million cases, no violation.
- *Lemma 3.11(b) and (3.18).* The sum is at most $`24B𝗊^8\,\kappa\cdot z`$ if $`a\ge𝗊^2`$, and at most $`16B𝗊^8\,\kappa\cdot z`$ otherwise; so $`40`$ is sufficient.
- *Lemma 3.12 and (3.19).* I recomputed the coefficients.
- *Sections 5.4, 5.5.* The two replacements do not change the values at the odd points, for any $`m`$. Lemma 5.4(a), (b), (c) and the last line of Lemma 5.5 are right.
- *Lemma 6.5, (1) to (4).* In (3), $`k(\lambda')\ne0`$ and $`\kappa(\lambda')=0`$ imply $`|\lambda'|\ge6`$; right.
- *Section 6.4*, bracket with $`h_n`$; *Proposition 9.5(a)*, all formulas with $`\theta_*`$, $`𝖺_1`$ and $`\widehat\omega`$; *Section 10.1*, $`\Xi_L`$ preserves $`𝐦`$ and the odd points, and $`\det D\Theta_L=1`$.

## Part 8. Limits of this audit

- Assigned part: Sections 2 and 3.1 to 3.5. I read Sections 0 to 6, 9 and 10 completely, but I judged them only where they use my part. In Sections 7, 8, 11 and 12 I looked only at the lines which use my part. This report is no verdict on Sections 3.6 to 12.
- My part quotes no theorem from the literature and no result of [K] as a step of a proof, so there were no foreign hypotheses to check.
- In the tests of Lemmas 3.6 and 3.7 the $`c_k`$ were computed from exact values at $`h=\pm H,\dots,\pm6H`$ with very large $`H`$. So "the same $`c_k`$" means: equal up to the error $`O(𝗊^{12}H^{k-6})`$ of this method.
- The programs and their outputs are in `checks/nls-interval-dirichlet-audit-1`.
