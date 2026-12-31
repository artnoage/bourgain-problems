*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-SUMSETS-AND-THE-FIRST-PART.md`: Section 1 from Proposition C on and Sections 5 and 6, that is, Propositions C, D and E, Question Q and the remarks, and Theorem B as second reader; and `NOTE-LIFTED-RANDOM-SETS.md`, the complete text. The verdict is VALID for every item: no error and no gap. The findings are optional remarks. Findings 2, 3, 4 and 5 are carried out in the published notes, and finding 6 needs no change. Finding 1 and Part B concern a positive answer to Question Q, which this auditor found during the audit. The proof is in `NOTE-QUESTION-Q.md`, with two audits of its own (`AUDIT-QUESTION-Q-1.md`, `AUDIT-QUESTION-Q-2.md`). Section A5 contains second derivations of three steps, written with knowledge of the text. The programs are in `checks/sumsets-2/` and `checks/question-q/`, without files of their output. sha256 of the original report: b3fbcd8fb865a13dc8c234114f6b5dfffea346047ec19280c1135fbddff4f021.*

# Audit of `NOTE-SUMSETS-AND-THE-FIRST-PART.md` (Section 1 from Proposition C on, Sections 5 and 6, Theorem B) and of `NOTE-LIFTED-RANDOM-SETS.md`

31 December 2026. Auditor: an AI agent, working alone. I did not look for reports of agents that had helped the author, or of the other two auditors.

**Result in brief.**

* My part ([SF], Section 1 from Proposition C on, Sections 5 and 6; [CQ]; Theorem B a second time): **VALID**. I found no error and no gap. There are a few optional remarks.
* **Question Q has a positive answer.** The statement is in Part B, the complete proof in the separate note `NOTE-QUESTION-Q.md`. It works for finite sets in all abelian groups. With Proposition C (b) it makes hypothesis (F) in Theorem B superfluous. So, if this proof is right, the first part of the method holds, for probability measures, in all torsion-free groups. This proof is new; **it needs an independent audit** (its status is described in Part B). It does not answer the question of Pigno and Saeki.

# Part A. The audit

## A1. Object

The audited versions of three notes:

| | file | bytes | sha256 |
|---|---|---|---|
| [SF] | `NOTE-SUMSETS-AND-THE-FIRST-PART.md` | 47667 | `8f7defb98d6fb57968c4835ac29be70098e93145c878d01f9e85fc92bfa6db3b` |
| [W] | `NOTE-WHERE-THE-METHOD-STOPS-FOR-Z.md` | 45134 | `6a53ba3d3659477644a4617f867ad6002585475631466f2648ddf3a030f2f41e` |
| [CQ] | `NOTE-LIFTED-RANDOM-SETS.md` | 3809 | `41bec1d17f6e58fa67123ad050d8f9c97f5087bd47f3ae64f1d95cf18ea2e668` |

Public notes: the versions in this repository at the commit `c77a0744c7a9f665856cefb3f298b4e9970be5db`.

## A2. Verdicts

| Item | Verdict |
|---|---|
| [SF] Proposition C (a), (b), (c), (d) and the paragraph after it | VALID |
| [SF] Question Q: the sentence after it and the list of known facts | VALID (the question itself: positive answer, Part B) |
| [SF] Proposition D | VALID |
| [SF] Proposition E (a), (b), (c), (d) and the paragraph after it | VALID |
| [SF] last paragraph of Section 1 (root system $`A_n`$, the number $`((1+\sqrt5)/2)^5`$) | VALID |
| [SF] Section 5 (proofs of C, D, E) | VALID |
| [SF] Section 6 (Remarks 1, 2, 3) | VALID |
| [CQ] Corollary, its remarks, "Typical sets" | VALID |
| [SF] Lemma 4 (second reading) | VALID |
| [SF] Theorem B, Section 4 (second reading) | VALID |
| **My part as a whole** | **VALID** |

## A3. Findings (all optional)

1. **[SF], Question Q and the places which call it open** (introduction, Section 1, Section 7); **[W], statement (I).** *Not an error.* If Part B is confirmed, these places have to be changed: Question Q becomes a theorem, Theorem B needs no hypothesis (F), and (I) of [W] is proved for connected $`G`$. I recommend to wait for an independent audit of Part B.
2. **[SF], Proposition D.** *Optional.* For even $`w=uq`$ the maximum of the atoms over all signs and all $`z`$ is $`\int|\hat p|^w\,dx`$ with $`\hat p=\sum_tp(t)t`$; it is attained for equally many signs $`+`$ and $`-`$ and $`z=0`$. (For all signs the characteristic function of the sum has the modulus $`|\hat p|^w`$; so every atom is at most $`\int|\hat p|^w\,dx`$.) So for even $`uq`$ one can say "for $`\frac{uq}2`$ signs of each kind and $`z=0`$".
3. **[SF], Proposition E (b).** *Optional.* The converse is true: $`\Delta(T)=1`$ implies $`q(T)=r`$. (If $`R\subset T`$ is minimal linearly dependent, Cramer's rule and $`\Delta(T)=1`$ give a relation with all coefficients $`\pm1`$ on $`R`$; so quasi-independent sets are linearly independent.) Hence $`q(T)=r`$ holds exactly for the unimodular systems. One could add this.
4. **[SF], last paragraph of Section 1.** *Optional.* The exact number is $`|nT_0|=\sum_k\binom nk^2\binom{n+k}k`$ for all $`n\le8`$ which I computed (the Apéry numbers $`3,19,147,1251,\dots`$). Their $`n`$-th root also tends to $`((1+\sqrt5)/2)^5`$. The single term in the text gives the right exponential order, but its $`n`$-th root converges slowly (9.60 for $`n=50`$, 10.96 for $`n=1000`$).
5. **[CQ], remark in brackets, case $`\varphi_m=0`$.** *Optional.* The theorem for groups of bounded exponent gives that $`\Lambda`$ would be a Sidon set; one also uses that then $`|E_m|\le Cn_m`$. One could add "(and a Sidon set in $`\bigoplus𝔽_p^{n_m}`$ has at most $`Cn_m`$ elements in the $`m`$-th summand)".
6. **[SF], Section 5.** *Cosmetic.* The letters $`A,E,L,R,P,B`$ have other meanings than in Sections 0 to 4. They are defined where they are used; I found no place where this leads to an error.

No constant is used before it is chosen, and no constant depends on something it must not depend on. In particular $`\beta_0`$ in Theorem B depends only on $`\kappa,\delta,C_F`$, and $`C_F`$ in Proposition C (b) only on $`C_0`$.

## A4. What was re-derived

**Proposition C.** (a) The exchange step (replace $`a`$ by $`a+kn`$ with $`\sum\mathrm{sgn}(a_t)n_t\le0`$) is correct in every abelian group, also if $`T`$ contains $`0`$, torsion elements, or $`t`$ together with $`-t`$. It does not increase $`\sum|a_t|`$ and removes an element of $`R`$. From $`a_t=2b_t+r_t`$ and $`|a_t|=2|b_t|+|r_t|`$ we get $`\sum|b_t|\le\lfloor m/2\rfloor`$ for even and odd $`m`$. For $`m=0,1`$ and for $`q=0`$ the statement is trivial and consistent. In the iteration $`m_k\le uq2^{-k}\le q`$. (b) If all quotients of consecutive sumsets up to $`uq`$ were large, $`(1-c)^{-uq}<|uqT_0|\le C_0^{q(2+\log_2u)}`$ would follow, and this bounds $`u`$ by $`C'(C_0)c^{-1}\log(2/c)`$. The choice $`S'=jT_0`$, $`S=(j+1)T_0`$ gives the three conditions of (F). Only the inequality for the given $`T`$ is used, as claimed. (c) $`\varphi`$ is injective on $`\Sigma\cup qT_0`$, because differences have coordinates of modulus at most $`2B<R/2`$. Hence relations with coefficients $`0,\pm1`$ are preserved in both directions, and $`|qT_0|`$ is preserved. (d) Plünnecke–Ruzsa is applied to $`S'`$ and $`B=T\cup\{0\}`$ with the constant $`(1-c)^{-1}`$; $`qT_0\subset qB-qB`$. The constants $`(C_F+2)`$ and $`(2u)^{(C_F+3)q}`$ in the paragraph after the proposition are right.

**List after Question Q.** All five items are right; for the last one, the number of integer vectors with at most $`q`$ coordinates and $`\sum|a_t|\le q`$ is $`\sum_j2^j\binom qj^2\le6^q`$.

**Proposition D.** Conditioning on the last term gives monotonicity of $`P_w`$. The number of nonzero entries of $`\xi-\xi'`$ is binomial $`(N,\frac12)`$, so Hoeffding's inequality gives $`e^{-N/8}=e^{-uq/2}`$. Cauchy–Schwarz and Fact 1 give $`P_{uq}\ge(4eu)^{-q}-e^{-uq/2}`$. For $`u\ge11`$ we have $`e^{5.5}=244.7>88e=239.2`$, and $`8e<22`$. *Is it a consequence of the count of subset sums?* Yes: it is Fact 1 with Cauchy–Schwarz and Hoeffding, and the text says no more than that. For even $`uq`$ one can take $`z=0`$ (finding 2); for odd $`uq`$ this is not possible in general ($`T=\{1\}`$), so the element $`z`$ in the statement is needed.

**Proposition E.** (i) By uniqueness the minimal ellipsoid is centred at $`0`$; the points of contact lie in $`A^{-1}(T\cup(-T))`$ because $`B`$ is strictly convex. Cauchy–Binet gives (5.1) with $`r^r/r!\le e^r`$. (ii) The conditions for $`v=\pm t`$ give $`V\subset\frac12P'^\circ`$, hence (5.2). Blaschke–Santaló is used for a symmetric body with $`\omega_r^2`$, and $`\omega_r\le(2\pi e/r)^{r/2}`$ holds for all $`r\ge1`$. (iii) The translates of $`\Pi`$ cover each point at most $`[L:\langle D'\rangle]`$ times, and $`\Pi\subset rP'`$. All constants agree. (iv) If $`q(T)=r`$, each $`t\in T`$ is a combination of $`D`$ with coefficients $`0,\pm1`$; so all indices are $`1`$. (v) The Haar measure is $`\mathrm{covol}(L)`$ times Lebesgue measure; injectivity needs exactly $`\eta<\pi`$. (vi) Correct. Hadamard's inequality is used correctly for $`T''\subset\{-1,0,1\}^q`$.

**The numbers for $`A_n`$.** With $`i=\alpha n`$ and $`\alpha=\frac{3-\sqrt5}2`$ the entropy of the term $`\binom{n+1}i\binom{n-1}{i-1}\binom{2n-i}n`$ gives the limit $`((1+\sqrt5)/2)^5=\frac{11+5\sqrt5}2=11.0901\dots`$; $`\alpha`$ is the critical point. $`q(T)=r=n`$ is right.

**Section 6.** Remark 1 agrees with the proof of Lemma 3.1 in `NOTE-FINITE-FORM.md` (products of translated densities). Remark 2: (F) is used only for $`T=\mathrm{Act}(M)`$, and the proof of C (b) works for each $`T`$ separately. Remark 3 is correct.

**[CQ].** $`\langle Q\rangle/p\langle Q\rangle\to\bigoplus\langle B_m\rangle`$ is onto. The two cases are complete. $`2^k\le3k\,p^ne^{C_1n}`$ gives $`k\le5(\log p+C_1)n`$ (from $`\log k\le\frac k8+\log8-1`$ even with $`4.1`$ in place of $`5`$). $`C\ge1`$ holds. The statement in comment (5) of the rank note is quoted correctly and its hypothesis (R) is what has been proved, with $`N=p`$. $`h_p(A)\le(n_m+1)\log p`$ holds because subgroups of $`𝔽_p^n\oplusℤ`$ are of the form $`𝔽_p^k`$ or $`𝔽_p^k\oplusℤ`$. *"If $`|E_m|/n_m^2`$ is not bounded, the statement follows already":* right, because the tilde note, Theorem 2, gives $`|A|\le Cq(A)^2`$ for the finite subsets outside of a finite set, and the count of subset sums gives $`q(A)\le C_2n_m`$. *Typical sets:* the reduction to $`l\le n`$, the exponent $`-nl/4`$ and the number $`(2n^2)^l`$ of choices are right.

**Theorem B, with Lemma 4.** (2.1): the function $`\Phi`$ is coercive on $`\{\det R=1\}`$, because every hyperplane has measure $`0`$ and by compactness; this is where connectedness of $`G`$ is used. The first variation gives (2.1), and $`K_S(x,x)=|S|`$. Both marginals of $`k\,\nu\otimes\nu`$ are $`\nu`$; this is what makes the relative entropy in 4.2 split correctly. The inequality $`\|h\|\le c^{1/2}+I^{1/2}`$ was derived a second time (A5). 4.1: I compared all places where [BE], Section 2, uses that $`G`$ is finite; they are treated (existence and uniqueness of $`\nu^M`$, finiteness of $`\mathrm{Act}(M)`$, the supremum over the inactive characters is less than $`\delta`$, boundedness of $`f`$, integrability of $`\log g`$, finite expectation of $`\log\sum|\widehat{\nu^M}|^4`$). 4.2: (4.1) with all constants. 4.3: with $`z=y+\beta\in(0,1)`$ and the precision $`c`$ depending on $`t`$ one gets $`z(1)\le4(\beta/4)^{\exp(-C_5)}`$ with $`C_5=3+8\delta^{-4}C_F`$; this gives $`N_\delta(A)\ge\kappa/4`$ for small $`\beta`$. The remark after the proof is right: one needs a precision which depends on $`t`$.

## A5. Second derivations

**(1) The count in Proposition E (b), without John's ellipsoid.** Let $`q(T)=r`$. By (b) $`\Delta(T)=1`$; so in the coordinates of a basis $`D\subset T`$ of $`\langle T\rangle=ℤ^r`$ all subdeterminants of the matrix of $`T`$ are $`0,\pm1`$. For $`y\inℝ^r`$ consider the polytope of all $`z`$ with $`\lfloor\langle y,t\rangle\rfloor\le\langle z,t\rangle\le\lceil\langle y,t\rangle\rceil`$ for all $`t\in T`$. It is bounded and contains $`y`$; by the theorem of Hoffman and Kruskal it has an integer vertex. So $`ℤ^r+P^\circ=ℝ^r`$ with $`P=\mathrm{conv}(T_0)`$, hence $`\mathrm{vol}(P^\circ)\ge1`$, and by Blaschke–Santaló $`\mathrm{vol}(P)\le\omega_r^2\le(2\pi e/r)^r`$. As $`x+[0,1)^r\subset(m+r)P`$ for $`x\in mT_0`$, we get $`|mT_0|\le(2\pi e(1+\frac mr))^r`$. This agrees with the text up to the constant.

**(2) A weaker form of Proposition D from Fact 2.** Let $`S`$ be the set in the proof of Fact 2 for $`E=T`$ and $`c=\frac1{2u}`$, and $`\sigma=|S|^{-1}|\sum_Ss|^2dx`$. Then $`\int\mathrm{Re}\,\hat p\,d\sigma\ge1-c`$ for $`\hat p=\sum p(t)t`$. For even $`w=uq`$ and equally many signs of each kind the probability of $`z=0`$ is $`\int|\hat p|^wdx\ge|S|^{-1}(\int|\hat p|\,d\sigma)^w\ge|S|^{-1}(1-c)^{uq}\ge(Cu\log(2u))^{-q}`$. So the order of magnitude is confirmed in another way, with a loss of $`\log(2u)`$ and without a factor $`\log q`$.

**(3) The main inequality of Lemma 4 in coordinates.** Let $`u_1,\dots,u_{|S'|}`$ be an orthonormal basis of $`W'`$. Since $`h\in\mathrm{span}(T)`$ and $`S'+T\subset S`$, $`hu_i\in W`$. So $`\int\bar h\,a\,K'(x,x)\,d\nu=\sum_i\langle au_i,hu_i\rangle=\sum_i\langle P(au_i),hu_i\rangle\le(\sum_i\|P(au_i)\|^2)^{1/2}(\sum_i\|hu_i\|^2)^{1/2}`$. The second sum is $`\int|h|^2K'(x,x)\,d\nu\le|S|\|h\|^2`$. The first is at most the sum over an orthonormal basis of $`W\supset W'`$, that is $`\iint|K_S(x,x')|^2\overline{a(x)}a(x')\,d\nu\,d\nu=|S|\iint k\,\overline{a(x)}a(x')\,d\nu\,d\nu`$. Together with $`|R|\le c^{1/2}\|h\|`$ this is the assertion.

## A6. Programs

The programs `t1` to `t6` are in `checks/sumsets-2/`, the programs `t7` to `t11` in `checks/question-q/`. Sumsets, $`q(T)`$, indices and probabilities of atoms are computed exactly; volumes, ellipsoids, roots and logarithms are in floating point. The tests are evidence, not proof.

| Program | What was tested | Result |
|---|---|---|
| `t1_prop_c.py` | C (a), (d), the claim on supports, the list after Q: 598 random sets in $`ℤ,ℤ^2,ℤ^3`$ and groups with torsion; C (c): 199 sets; constants of (b), (d) on a grid | no violation; largest $`\lvert qT_0\rvert^{1/q}=4.634`$ |
| `t2_prop_d.py` | D: 120 sets, all signs and all $`z`$; Fact 1: 400 lists | $`P_{uq}^{1/q}\cdot8eu\ge10.69`$ (must be $`\ge1`$); for even $`uq`$ the maximum is at balanced signs and $`z=0`$ |
| `t3_prop_e.py` | (5.1), (5.2), Santaló, both bounds in (iii), (a), (b) with converse, (c) by Monte Carlo: 780 random sets with $`\langle T\rangle=ℤ^r`$, $`r\le3`$, and $`A_1,\dots,A_5`$ | no violation; equality in (5.2) for $`A_n`$ |
| `t4_an_numbers.py` | $`\lvert nT_0\rvert`$ for $`A_n`$, $`n\le8`$; the formula for exactly $`i`$ positive coordinates, $`n\le5`$ | $`3`$, $`19`$, $`147`$, $`1251`$, $`11253`$, $`104959`$, $`1004307`$, $`9793891`$; $`n`$-th root of the single term: $`11.0881`$ for $`n=10^5`$ |
| `t5_lemma4.py`, `t5b_torus.py` (floating point) | Lemma 4 on the circle (51 cases) and on $`𝕋^2`$ (18 cases); 18 and 6 numerically unstable cases were not counted | marginals $`1`$ up to $`2\cdot10^{-5}`$; left side/right side $`\le0.473`$ |
| `t6_cq.py` | the bound $`C_2`$ on a grid; 125 small lifted sets; the sum for typical sets | $`k\le0.71\cdot5(\log p+C_1)n`$; no violation |
| `t7` to `t11` | Question Q, see Part B | no violation |

## A7. Limits

* Part of the numerical tests is in floating point; none of them is used in a proof.
* Quoted without checking the sources: the theorems of John, Blaschke–Santaló, Plünnecke–Ruzsa, Sauer–Shelah, Hoffman–Kruskal, Forster–Barthe (for the last one the text has its own proof, which I checked). They are standard, and their hypotheses hold where they are used.
* The results of the public notes were taken as proved. I checked only that they are quoted correctly.
* I read the statements of [W] and of [SF], Sections 0 to 3, but I did not audit their proofs, except Facts 1 to 3 and Lemma 4, which Theorem B uses.

# Part B. Question Q has a positive answer

**Theorem Q.** *For every finite subset $`T`$ of an abelian group (torsion is allowed) with $`q(T)\ge1`$ we have $`|q(T)\,T_0|\le e^{97\,q(T)}`$.* I found this while I was working on Question Q for this audit. The complete proof, its consequences and the results of the numerical checks (programs `t7` to `t11`) are in the separate note `NOTE-QUESTION-Q.md`. With [SF], Proposition C (b), it follows that every discrete abelian group has the property (F) with an absolute constant, and then Theorem B of [SF] holds for all torsion-free groups without the hypothesis (F). The question of Pigno and Saeki is not answered by this; the second part of the method (sets with many relations) is not touched. *Status:* I checked the proof line by line three times, and the coordinating AI agent read it and found no error. Two independent audits were under way when this report was finished. (Added for the publication: they are `AUDIT-QUESTION-Q-1.md` and `AUDIT-QUESTION-Q-2.md`.)
