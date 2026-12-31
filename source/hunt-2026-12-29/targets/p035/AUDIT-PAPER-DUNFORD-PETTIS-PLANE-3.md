*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the paper or the notes from which it is composed; the same agent had written `AUDIT-PLANE-UNIFORM-MODULI-5.md` and `AUDIT-DUNFORD-PETTIS-PLANE-5.md` before. No human has checked the paper or this report. The object is the paper `papers/p035-dunford-pettis-lipschitz-functions-plane.tex` in the version before the corrections (80 pages, sha256 of the .tex `fbd054f5b5cee64ff3150e340f5db1113bb71ee4d309db4d84dee1c25b77b60f`); line numbers refer to that version. The five findings are carried out in the published version; F1 also in `NOTE-FLOWS-ARBITRARY-SLICES-2.md`, and F4 (credit) in `NOTE-FLOWS-ARBITRARY-SLICES.md`. The programs are in `checks/paper-dunford-pettis-plane-3/`. sha256 of the original report: `295aa910994e983241be50950a5ed4f20d2312da618a191a9939b4570d34c74e`.*

# Audit of the paper: Appendix V and Appendix B

(31 December 2026; the auditor is an AI agent who had no part in writing the text. I had audited Sections 4 to 7 of the main text before, but not Appendices V and B.)

**Object.** The paper in the version before the corrections: the .tex, sha256 `fbd054f5b5cee64ff3150e340f5db1113bb71ee4d309db4d84dee1c25b77b60f` (checked before and after the audit), and the PDF of 80 pages. This audit is about Appendix V (l. 1352-2313) and Appendix B (l. 2315-2434). Appendix G and the main text were read only in order to see what is used of V and B. Line numbers are those of the .tex. Numbers without a prefix are those of Appendix V.

## 0. Verdict

**Every numbered statement of Appendix V and of Appendix B is VALID.** One paragraph with data (9.1) contains a superfluous half sentence and gets VALID WITH MINOR FIXES. I found no gap, no wrong constant, no constant that is used before it is chosen, and no use of anything that is left out.

**The paper as a whole, as far as this audit goes: VALID WITH MINOR FIXES.** The fixes are corrections of wording and one credit. No proof changes.

This verdict covers V, B and the places where Appendix G uses them. It does not cover the main text (for its Sections 4 to 7 see my earlier report, `AUDIT-DUNFORD-PETTIS-PLANE-5.md`), Appendices R and P, or the rest of Appendix G.

I read V nine times and B eight times line by line, the last time in order to check this report, and derived every formula again by hand. The identities were also checked with exact computer algebra. The reports of the earlier audits were read only after my own opinion was formed (Section 8).

| Statement | Line | Verdict | The constants depend on |
|---|---|---|---|
| Theorem M (a), (0.3), (0.4) | 1367 | VALID | $`A`$ on $`𝖺`$; $`C'`$ on $`𝖺,𝗇,M_F`$ |
| Theorem M (b), (0.5) | 1376 | VALID | absolute |
| Section 1, (1.1)-(1.3) | 1426 | VALID | identities |
| Lemma 1, (2.1), (2.2) | 1455 | VALID (credit: F4) | absolute |
| Lemma 2, (2.3)-(2.5) | 1475 | VALID | the numbers 2 and 17; $`c_0`$ in the proof depends on $`\lambda_0`$ and does not enter the result |
| 2.1, (2.6)-(2.8), (2.7a) | 1496 | VALID | absolute |
| Lemma 3, (2.9) | 1518 | VALID | absolute; $`C_j`$ on $`j`$ |
| 3.1; Proposition 4, (3.1)-(3.13) | 1532, 1547 | VALID | $`K_0,R_0`$; not on $`\bar n-n_0`$ |
| Lemma 5 | 1629 | VALID | (i) explicit; (ii) absolute; (iii), (iv) $`K_0,R`$ |
| Lemma 6, (3.14), (3.15) | 1647 | VALID | $`M_0`$ on $`K_0,R`$; the constant on $`K_0,R,M`$ |
| Theorem 7 (a)-(d) | 1666 | VALID | $`M_0`$ on $`R_0`$; $`\kappa_0,C_*`$ on $`\delta_0,R_0,K_2,M`$ |
| Section 4, (4.1)-(4.3) | 1692 | VALID | none |
| Lemma 8, (5.1)-(5.3) | 1739 | VALID | absolute; for the killed kernel $`C`$ also on $`K_0`$ |
| (5.4), (5.5) | 1756, 1764 | VALID | $`c,c_1,p`$; $`p`$ |
| Lemma 9: (C1), (C2), (C3), (6.1), (6.2) | 1775 | VALID | absolute |
| Lemma 9: (C4), (6.3) | 1831 | VALID | $`K_0`$ |
| Lemma 10, (7.1) | 1862 | VALID | $`R_0^*`$ absolute; $`C(R_0)`$ |
| 8.1, (8.1)-(8.3) | 1895 | VALID | $`C_M`$ on $`M`$ |
| Lemma 11, (8.4) | 1913 | VALID | absolute, independent of $`\nu`$ |
| 8.2, (8.5) | 1925 | VALID | absolute |
| 9.1 | 1932 | VALID WITH MINOR FIXES (F2) | - |
| 9.2, 9.3, (9.1)-(9.3) | 1934, 1940 | VALID | $`C_0`$ absolute |
| Lemma 13, (9.4) | 1954 | VALID | $`S`$ on $`R_*,f,\lambda_0,A`$; (9.4) absolute; $`\bar C`$ on everything, in no result |
| Proposition 14, (10.1)-(10.8), Steps 1-5 | 1975 | VALID (one sentence: F1) | $`\kappa,K_1,C,c`$ absolute |
| 10.1, (10.9); Lemma 15, (10.10) | 2078, 2084 | VALID | $`A`$ on $`𝖺`$; $`C'`$ on $`𝖺,𝗇,M_F`$ |
| 13.1-13.4, (13.1)-(13.5) | 2099-2140 | VALID | as in the quoted statements |
| Lemma 17, (14.1) | 2146 | VALID | constant 1 |
| Lemma 18, (14.2), (14.3) | 2163 | VALID | absolute |
| Lemma 19 | 2176 | VALID | absolute, independent of $`\dim\,𝖤`$ |
| Lemma 20, (15.1), (15.2) | 2186 | VALID | absolute |
| (16.1); Proposition 21, (16.2) | 2211 | VALID | identity |
| Theorem 22, (16.3) | 2224 | VALID | the number 16 |
| Proposition 23, (17.1), (17.2) | 2237 | VALID | absolute, respectively $`𝖺,𝗇,M_F`$ |
| 18.1-18.5, (18.1), (18.2) | 2270-2313 | VALID | as in Theorem M |
| **B**: Proposition B, (V0) | 2330 | VALID | $`A`$ on $`𝖺`$ only |
| **B**: (V1), (V1'), (V2), (V3) | 2334-2346 | VALID | $`C'`$ on $`𝖺,𝗇,M_F`$; not on $`c_1,L,m`$, the strands, $`𝗉,s_0,\varepsilon`$ |
| **B**, Section 1 (scaling, auxiliary strands) | 2350 | VALID | - |
| **B**, Section 2, (2.1)-(2.5) | 2358 | VALID | $`𝖺,𝗇,M_F`$ |
| **B**, Section 3, (3.1), (3.2), continuity, (V2) | 2396 | VALID | $`𝖺,𝗇,M_F`$ |
| **B**, Section 4, (V3) | 2421 | VALID | $`𝖺,𝗇,M_F`$ |

As texts: Appendix V VALID WITH MINOR FIXES, Appendix B VALID (no change needed).

## 1. Findings

None of them affects a proof.

**F1 (l. 2070; Step 5 of the proof of Proposition 14). Wording, minor.** "Therefore the last two sums are at most ..." is meant for the sums *without* the factors $`C_M\theta_0`$ and $`C`$ which stand in front of them in the display before. If a reader includes the factor $`C_M\theta_0`$, the first bound seems to have lost its $`\theta_0`$, and then the next formula $`ℳ\le C_M(\varepsilon_1/\kappa+\theta_0ℳ)`$ would not follow. The computation is right: by (d) and $`\theta_0\le1`$, $`\kappa\le1`$
```math
𝔼\langle u\rangle_1\le C_M\theta_0(\varepsilon_1+\kappaℳ)+C(\varepsilon_1+\theta_0\kappaℳ)+C_M\theta_0\cdot\frac{\varepsilon_1+\kappaℳ}\kappa+C\,\frac{\varepsilon_1+\theta_0\kappaℳ}\kappa\le C_M\Bigl(\frac{\varepsilon_1}\kappa+\theta_0ℳ\Bigr).
```
*Correction:* "the last two sums (without the factors $`C_M\theta_0`$ and $`C`$ in front of them) are at most ...".

**F2 (l. 1932, 9.1, and the row l. 1416 of the table of notation). Superfluous, minor.** "we apply Section 8 to $`h=f(t,\cdot)`$ *and to* $`q=\partial_tf(t,\cdot)`$", with $`q_s=\partial_th_s`$, $`\dot G=\partial_tG`$, $`\partial_tg=\dot G/\alpha`$. These functions were used in Section 11 of the note, which is left out; here nothing uses them. Taken literally the sentence is not covered by 8.1, which assumes $`|h'|\le1`$, while nothing is assumed about $`\partial_y\partial_tf`$. Also the dot gets another meaning ($`𝖣_t`$) from Section 14 on. *Correction:* delete "and to $`q=\ldots`$" and the sentence "So $`q_s=\ldots`$"; in the table let the row begin with $`\dot h,\dot G,\dot{\bar Q}`$ and refer to 14, 16, 18.

**F3 (l. 1891). Wording, minor.** "Conventions for Parts 3 and 4": Part 4 is not in the paper. *Correction:* "Conventions for Part 3".

**F4 (Lemma 1, l. 1455-1473). Credit.** The two inequalities of Lemma 1 are classical for $`\partial_su=\Delta(u^m)`$, here with $`m=\frac12`$ in dimension 1. $`𝔭\ge0`$, that is $`s𝖼''\le\frac23`$, is the estimate of Aronson and Bénilan ($`\kappa=n/(n(m-1)+2)=\frac23`$); $`\gamma\ge0`$, that is $`s\partial_s\lambda\le2\lambda`$, is the estimate of Bénilan and Crandall ($`\partial_tu\le u/((1-m)t)`$). Neither the paper nor the public note names them. The proof in the text is complete and correct, so this is only a question of credit. *Suggestion:* after the proof "(The two inequalities $`𝔭\ge0`$, that is $`s𝖼''\le\frac23`$, and $`\gamma\ge0`$, that is $`s\,\partial_s\lambda\le2\lambda`$, are known. They are the case $`m=\frac12`$, in dimension 1, of the estimates of D. G. Aronson and P. Bénilan and of P. Bénilan and M. G. Crandall for the equation $`\partial_su=\Delta(u^m)`$; see P. Lu, L. Ni, J.-L. Vázquez, C. Villani, arXiv:0806.1142v1, (1.2), and M. Bonforte, J. L. Vázquez, arXiv:0805.4823v2, p. 12.)", and two entries in the list of papers. (In the first paper see also footnote 1, p. 2.)

**F5 (l. 1354). Optional.** The statements are numbered 1 to 23, but 12 and 16 do not occur, because they were in left-out sections. One sentence helps a reader who looks for them: "(So the numbers 12 and 16 of statements do not occur.)"

## 2. Single points, (a) to (g)

**(a) Sections 1 to 7.**
- *Identities.* (1.1)-(1.3), (2.2)-(2.5), (2.9), (3.3)-(3.13), (4.2), (6.2), (6.3) are right, with all signs and constants.
- *Absolute constants.* Lemma 1 uses two linear parabolic equations, (2.2) for $`𝔭`$ with $`𝔭\to\frac23`$ as $`s\to0`$, and $`\partial_s𝒢=(\frac12𝖼𝒢)''`$ for $`𝒢=2\lambda\gamma`$ with $`𝒢=2\lambda_0`$ at $`s=0`$; only the sign of $`\lambda_0`$ enters. Lemma 2: $`\frac23K-4\sqrt K|a|+\frac32Ka^2\ge\frac23K-\frac83>0`$ for $`K>4`$, and $`\alpha^2\le288`$. Lemma 3: a cylinder of size $`(1+\Xi_*)^{-1/2}`$ gives $`\Xi_*\le C(1+\Xi_*)^{1/2}`$. After this all coefficients are bounded in arc length with all derivatives, and every later constant is absolute.
- *No circle.* The Harnack inequality (2.8) is needed only for $`\alpha`$; its proof uses (5.3), and (5.3) uses only Lemma 3, whose proof uses (2.7) but not (2.8). The distances are in the range of (5.3): $`\frac19+4e^{2/3}=7.9<8`$.
- *Path estimate.* In (3.9) all terms with $`\bar rD\bar r`$ cancel. $`12\cdot3\varepsilon=\frac12`$ for $`\varepsilon=\frac1{72}`$. In Step 5 $`-\frac43+\frac13+\frac13=-\frac23`$. In Lemma 6 I get $`2\le j\le2\ell_0+5`$, so the bound $`2\ell_0+8`$ of the text is right. In Theorem 7 the order is $`C_V,K_0`$; $`R`$; the constant of Proposition 4; $`M_0`$; $`M`$; $`C_M`$; $`\kappa_0`$; $`C_*`$.
- *Local estimates.* (C1) needs $`p<\frac32`$, and $`p=\frac54`$. The damping of the sources with $`i\ge4`$ starts at $`n+2`$ and ends at $`t_i=n+i-1\ge n+3`$. In (C4) the measure does not depend on $`u`$, because $`|𝗐^{t'}|\le\tilde{𝗐}^{t'}`$. This is essential for Step 5 of Proposition 14.
- *Clock.* Lemma 10: $`i+2`$ steps in a time that lies in $`[i+2,i+5]\subset[i+2,2i+4]`$; (5.3) is used only for distances below 5.
- *Quoted theorems:* Section 7 below. Their hypotheses hold with constants independent of the density, because in the coordinate $`\theta=\int dz/l(z,n)`$, on five units of $`n`$, $`\bar l\in[1,e^{10/3}]`$ and all $`\theta`$-derivatives of $`\bar l,a,k`$ have absolute bounds.

**(b) Sections 8 to 10** (11, 12 and Lemma 12 are left out).
- (8.2), (8.5), (9.3), (10.4) are right; in $`\chi_1`$ all terms with $`a`$ cancel. Lemma 11 is independent of the dimension, because it is applied to $`\alpha\pm\langle v,G\rangle`$.
- *Existence and sure bound.* $`|\Theta|\le\frac18`$ holds for all real $`u`$, so the equation is uniformly parabolic before any bound of $`u`$ is known. On $`\{u>A_1\}`$ the truncation is switched off and the maximum principle gives $`|u|\le A_1`$. In the $`H^2`$ bound only $`C\theta_0\le\frac12`$ with an absolute $`C`$ is needed; $`\bar C`$ may depend on everything and enters no result.
- *Rarity.* The order is $`N=24`$, $`M_1`$, $`R_0=\max(R_0^*,2M_1)`$, $`R=\max(R_0,C_V)`$, $`M`$, $`C_M`$, $`\kappa_0`$, $`\kappa`$, $`K_1`$. No condition on $`\kappa,K_1`$ involves $`A`$, $`\varepsilon_1`$ or the law of $`\xi`$. (c) in Step 3 uses $`\frac12\int_n^{n+j}V+\frac14\int_{n+j}^{\bar n}V=\frac14\int_n^{n+j}V+\frac14\int_n^{\bar n}V`$, exactly the form of Theorem 7(b). In Step 5 every term with $`ℳ`$ has the factor $`\theta_0`$, because the damping $`-\kappa\Delta u`$ is taken into the killing rate, and $`\kappa\Delta u`$ enters $`\chi_1`$ only with the factor $`\Theta/(1+\Theta)`$.
- *Labels.* At one place at most $`M_F(𝗇)+M_F(\lceil C_1𝗇\rceil)`$ labels are active, and an exceptional $`𝖩`$ contains at least $`𝖺+2`$ of them. This gives $`\varepsilon_1=C'𝖭^{-𝖺-1}`$; one power of $`𝖭`$ is lost in $`\langle\xi_{𝖩},Dg\rangle^2\le𝗇𝖭|Dg|^2`$.

**(c) Sections 13 to 18** (19 is left out).
- Lemma 17: $`\partial_s(𝗏\lambda)=\frac12(𝖼(𝗏\lambda)')'`$, so $`\partial_t\lambda+(𝗏\lambda)'`$ stays 0. Lemma 18, (14.2), and the general rule before (14.3) are right; I derived them also in Section 5 B.
- Lemma 19 is independent of $`\dim\,𝖤`$, because the equations act on every coordinate and the estimates are quadratic. For (ii) the cells must stay above $`n_1+1`$, and $`n'-2\ge n_1+1`$.
- Lemma 20: the splitting is needed because in (14.3) a derivative falls on $`𝗏'\bar Q`$; $`𝖪`$ takes exactly this term. (15.1): coefficient $`1-\frac72k\le8`$; then $`8-48+24=-16`$. The initial term is controlled over $`[n_1-2,n_1+1]`$ by Lemma 19(i), which has no restriction on $`n'`$.
- Proposition 21 is an exact identity (second derivation in Section 5 B). Theorem 22: $`\frac1{32}𝖾^2+4𝒴^2+8|𝗏'|^2(𝖥^2+u^2)`$ is right for $`|\Theta|\le\frac18`$, and after the absorption the factor is 16.
- 18.1-18.5: the order is $`\varepsilon`$, smooth data, $`s_0`$ (from $`\lambda_0,𝐟,R_*`$ only), the law, $`n_*`$, the limit $`\varepsilon\to0`$. The weak limit keeps the strands: only the $`L^2`$ bound of $`A_\xi`$ and dominated convergence are used. 18.5 is right for arbitrary finite measures: the support of the image measure in the separable space $`C([0,1])^2`$ has full measure, and the essential infimum gives (18.2) for all $`t`$. Measurability is all right (limits of means over small intervals; Tonelli).

**(d) Appendix B.** The order is $`𝖺`$, $`\hat{𝖺}=3𝖺`$, $`A_0`$, $`A`$; then $`\varepsilon`$, $`s_0`$ with (2.1), the law; then $`\varepsilon\to0`$; at the end $`K`$ and $`\delta=𝖭^{-𝖺}`$. The auxiliary strands double the mass, which changes only a constant. (V1') has the factor $`1+K^2`$ from the weight, and after scaling $`c_1^3(1+K/c_1)^2\le(c_1+K)^3`$. (2.4) holds for every $`t`$ before the limit, (V2) for every $`t`$ after it, by weak lower semicontinuity and the continuity of $`W_J`$ in $`(t,y)`$; the continuity comes from the auxiliary strands near a point. (V3): $`𝖭^{𝖺/2}𝖭^{-3𝖺/2}=𝖭^{-𝖺}`$; this is the reason for $`3𝖺`$. Measurability: there are finitely many $`J`$, and one set $`𝒲^0`$ of full measure serves all of them.

**(e) What is left out.** I compared V and B with the public notes by my own program. Apart from the left-out passages (3.6, Lemma 12, Sections 11, 12, 19 to 22, comments), half sentences which refer to them, the place of the definition $`W:=s/𝖼`$, and three added explanations, which are correct, no word, sign, exponent or constant differs. **Nothing that is left out is used.** The only traces are F2 and F3.

**(f) Numerical tests:** Section 6. Nothing contradicts the text.

**(g) Form.** The abstract and 8.4 say that the proofs were generated using Grok Bot using Grok Build and that no human has checked them. The paths in the text are those of the public repository (l. 818, 822), and the files of [V] and [BOX] there are identical (sha256) with those I compared with. What the abstract and the introduction say about V and B is proved there: the estimates for the fast diffusion are uniform in the initial measure. In 8.4 there is a free place for the audits of the paper. In the PDF the pages of V and B are inside the margins; the three pages I looked at as pictures (43, 61, 64) are typeset correctly.

## 3. What the paper uses of V and B

- The main text and Appendices R and P use no statement of V or B. Only Appendix G does. Its list (l. 925-941) is right, and so is its "Not used" (l. 943). So Theorem M, 10.1 with Lemma 15, 13.4, Proposition B and Section 4 of B are **not needed for Theorem Q**. The paper says this (l. 1356, 2319).
- For this I read §§ 2 to 8 of G against V and B and recomputed them. The hypotheses hold at every place of use:
  - $`𝐟`$ of (G.3) satisfies (13.1) by (G.5).
  - The law with $`Q_J,\bar Q_J`$ needs only smoothness, $`0\le Q_J\le\bar Q_J\le\alpha`$, (8.5) and $`\Delta_J\ge0`$.
  - (10.5) needs $`|\Theta|\le\theta_0\alpha`$ and $`|D(Q_J+\bar Q_J)|\le C\bar\alpha`$ for $`n\ge n_0`$.
  - Lemma 10 needs only $`\Delta^\circ\le C`$.
  - (C4) is applied with the rate $`\kappa\Delta^\circ`$, which does not depend on $`J`$. With $`\kappa\Delta_J`$ the argument would fail, as G says.
  - The factor 32 is $`2\cdot16`$.
- I found no error there. This is not a complete audit of Appendix G.

## 4. General points

- **Is a constant used before it is chosen?** No. The three critical chains (Theorem 7, Proposition 14, Appendix B) are given above.
- **Is a sentence stronger than what is proved?** No. F1 is the only sentence that can be misread.
- **Attempts to break the statements.**
  - Theorem 7 without damping is false: for constant $`\lambda_0`$ one has $`\alpha=1`$, and the integral is $`\bar n-n_0`$. The theorem has $`\delta_0>0`$, and Proposition 4 has $`\int\!\int\varrho\,𝔢`$ in $`ℋ`$.
  - The path estimate cannot be replaced by a pointwise bound $`\alpha\le C𝔢`$. For the exact front between two poles, $`𝔢=\frac43\cosh^{-2}(\sqrt3\theta)`$, $`𝔭=2𝔢`$, $`\gamma=0`$, one has $`\alpha=3.252\cosh^{-4/3}(\sqrt3\theta)`$, so $`\alpha\sim𝔢^{2/3}`$.
  - Without the clock ($`\kappa=0`$) the error grew with the number of scales in test 3 (a numerical observation). So the clock is not an ornament of the proof.
  - A proof of Proposition 14 with Theorem 7(a) alone fails, because $`\mathrm{Win}`$ has the slope $`R_0`$ and $`\varphi_M`$ the larger slope $`M`$. So both (a) and (b), and the order "$`R_0`$ before $`M`$", are needed.
  - Degenerate cases (one strand, crossing strands, constant density, $`𝖭=𝗇`$, $`𝗇<𝖺+2`$, $`\bar n-n_0\le1`$, $`c_1<1`$) are all right.
- **Readability.** The text is dense but complete. The table of notation, the paragraphs on the order of the constants and the lists in § 1 and § 11 of G make it possible to check it. Many letters differ only by the font ($`n,𝗇`$; $`a,𝖺`$; $`M,𝖬,ℳ`$; $`X,𝒳,𝒳_0`$); the table is therefore necessary. Superfluous: only F2.

## 5. Second derivations of the two most critical steps

### A. Proposition 4 without the cut-off $`\zeta`$

This is the estimate which is uniform in the number of scales. Setting of 3.1, $`𝗐(n_0)`$ smooth and positive, $`R=\max(R_0,4K_0)`$, so $`|r|\le R`$. Constants depend on $`K_0,R_0`$.

For every smooth $`F`$
```math
\text{(F1)}\quad\tfrac d{dn}\!\int\!\varrho F=\int\varrho\,[(𝔳-d)F+(\partial_n+L)F+2r\,DF],\qquad
\text{(F2)}\quad\tfrac d{dn}\!\int\!\varrho F=\int\varrho\,[(𝔳-d)F+(\partial_n-L)F+(a-2\bar r)\,DF].
```
(F1) is (3.7), and (F2) follows from it with $`\int\varrho LF=\int\varrho(\frac a2-\hat r)DF`$. With (F2) the forward quantities need no cancellation:

- $`(\partial_n-L)\alpha=-2aD\alpha-2k\alpha`$ gives (3.13);
- $`(\partial_n-L)\bar r=(2\bar r-a)D\bar r+\frac V2\bar r+\frac12Df`$ gives (3.9);
- $`(\partial_n+L)r=-2rDr+\frac V2r+D𝔳`$ and (F1) give (3.8).

Let $`S=(Dr)^2+(D\bar r)^2`$. As in the text $`\int\varrho\hat r^4\le18\int\varrho S`$. The estimates (ii), (iii) of Step 4 with $`\varepsilon=\frac1{72}`$, and those of Step 5, give at every time
```math
\tfrac d{dn}\!\int\!\varrho(\bar r^2-r^2)\le-\!\int\!\varrho S+C\!\int\!\varrho(𝔢+d),\qquad
\tfrac d{dn}\!\int\!\varrho\alpha\le-\tfrac23\!\int\!\varrho\alpha+C_5\!\int\!\varrho(𝔢+S).
```
Let $`A_*=C_5+1`$ and $`𝒴=\int\varrho\,(\alpha+A_*(\bar r^2-r^2))`$. Then
```math
𝒴'\le-\tfrac23\int\varrho\alpha-\int\varrho S+C_7\int\varrho(𝔢+d),\qquad𝒴(\bar n)\ge-A_*R^2ℋ .\qquad(1)
```
*Claim: if $`\bar n\ge n_0+1`$, there is $`n_1\in[n_0,n_0+1]`$ with $`𝒴(n_1)\le Kℋ`$, $`K=K(K_0,R_0)`$.* Suppose $`𝒴>Kℋ`$ on $`[n_0,n_0+1]`$.

1. As $`𝒴\le(17+2A_*R^2)ℋ+2A_*\int\varrho\hat r^2`$, for $`K\ge2(17+2A_*R^2)`$ we have $`\int\varrho\hat r^2\ge𝒴/(4A_*)`$.
2. $`(\int\varrho\hat r^2)^2\leℋ\int\varrho\hat r^4\le18ℋ\int\varrho S`$, so $`\int\varrho S\ge c\,𝒴^2/ℋ`$ with $`c=1/(288A_*^2)`$.
3. Let $`z(n)=𝒴(n)-C_7\int_{n_0}^n\!\int\varrho(𝔢+d)`$. For $`K\ge2C_7`$ we have $`\frac12𝒴\le z\le𝒴`$, and $`z'\le-c\,z^2/ℋ`$. So $`z(n_0+1)\leℋ/c`$, whatever $`𝒴(n_0)`$ is.
4. But $`z(n_0+1)>\frac12Kℋ`$. This is a contradiction if $`K\ge2/c`$.

Integrate (1) over $`[n_1,\bar n]`$ and use $`\alpha\le17`$ on $`[n_0,n_1]`$:
```math
\int_{n_0}^{\bar n}\!\!\int\varrho\alpha\le17ℋ+\tfrac32\,(K+A_*R^2+C_7)\,ℋ .
```
For $`\bar n\le n_0+1`$ the bound $`17ℋ`$ is trivial. $`\square`$ (The differential inequality $`z'\le-cz^2/ℋ`$ forgets the initial value; this replaces the weight $`\zeta`$, and it shows why the *fourth* moment of $`\hat r`$ avoids the logarithm.)

### B. The energy identity (16.2) and Lemma 18 in the mass coordinate

Let $`x`$ be the mass coordinate, $`\partial_yx=\lambda`$, $`\partial_sx=(𝖼\lambda)'`$, $`\partial_tx=-𝗏\lambda`$. This is consistent: $`\partial_s\lambda=(𝖼\lambda)''`$, $`\partial_t\lambda=-(𝗏\lambda)'`$, and $`\partial_t(𝖼\lambda)'=-\frac12(𝖼(𝗏\lambda)')'=-\partial_s(𝗏\lambda)`$. For fixed $`x`$ the derivatives are $`𝖣_t=\partial_t+𝗏\partial_y`$, $`𝖣_s=\partial_s+𝖼'\partial_y`$, $`\partial_x=\lambda^{-1}\partial_y`$, and *they commute*. Let $`b=𝖼\lambda=\lambda^{1/2}`$. Then
```math
𝖣_sh=(\lambda^{3/2}h_x)_x,\quad T_x=\lambda^{-1}(𝖥+u),\quad-𝖣_sT=(b(u-𝖥))_x,\quad𝖣_t\lambda=-𝗏'\lambda,\quad𝖣_tb=-\tfrac12𝗏'b .
```
Let $`X_1=𝖣_tu+\frac34𝗏'𝖥+\frac14𝗏'u`$, $`X_2=𝖣_t𝖥+\frac14𝗏'𝖥+\frac34𝗏'u`$. Apply $`𝖣_t`$ to the second and third equation; for $`\omega=𝖣_tT`$
```math
\omega_x=\lambda^{-1}(X_1+X_2),\qquad-𝖣_s\omega=(b(X_1-X_2))_x .
```
Therefore, with $`dx=\lambda\,dy`$,
```math
-\frac d{ds}\int\omega^2dx=-2\int\omega_x\,b\,(X_1-X_2)\,dx=-2\int𝖼\lambda\,(X_1^2-X_2^2)\,dy ,
```
and integration over $`s`$ with $`𝖼\lambda\,ds=W\,dn`$ is (16.2). In the same way $`𝖣_t`$ of the first equation is $`𝖣_s\dot h=(\lambda^{3/2}\dot h_x-\frac32𝗏'\lambda^{3/2}h_x)_x`$, which is Lemma 18; and the general rule before (14.3) follows. $`\square`$

*Remark on Steps 3 and 4 of Proposition 14.* By (C1) and (10.6) $`𝒳\le C𝒢(C_M\theta_0\varphi_M𝒳+b)`$ with a positive operator $`𝒢`$ (sum over the scales, damping $`\frac12V`$). Theorem 7(b) says that $`𝒢(\varphi_M\tilde u)\le C_M\tilde u`$ for the majorant $`\tilde u`$, which has the weaker damping $`\frac14V`$. So the Neumann series converges for small $`\theta_0`$. The absorption $`\rho\le C_M\theta_0\rho+C`$ is this statement in one line; $`\rho<\infty`$ is ensured by $`\epsilon>0`$.

*Overlap with the earlier audits.* (F1), (F2) are also in the first of the earlier reports; the end of derivation A is different. Derivation B is also in the third one, and the remark in the second one. I found them independently.

## 6. Numerical tests

Numerical evidence is not proof. The programs and their outputs are named here with their file names.

**0. Computer algebra** (`identities.py`, `identities2.py`; exact rational arithmetic on random jets). The identities of Sections 1 to 5, 8 to 10, 14 to 16 and the one in Theorem 22 hold (60 checks). Five deliberately wrong versions are detected.

**1. Geometry** (`fd.py`, `test_geometry.py`, `test_dev.py`): seven densities (contrast up to $`e^{\pm10}`$, or many poles with masses between $`10^{-6}`$ and 1) with structure on all scales between $`10^{-10}`$ and 1. Extreme values on the finer mesh (on the coarser mesh one value of $`|m-y|/l`$ was 2.30, which is an error of the discretization: 1.72 on the finer mesh and on four other meshes):

| Quantity | Found | Theorem |
|---|---|---|
| $`\min𝔭`$, $`\min\gamma`$ | $`-1.5\cdot10^{-4}`$, $`-3.1\cdot10^{-4}`$ (coarser mesh: $`-6.6\cdot10^{-4}`$, $`-1.3\cdot10^{-3}`$; so an error of the discretization) | $`>0`$ |
| $`𝔭/𝔢`$ | 1.997 | $`<2`$ |
| $`\lvert m-y\rvert/l`$ | 1.75 | $`\le2`$ |
| $`\alpha`$ | 3.25 | $`\le17`$ |
| $`\lvert D𝔢\rvert/𝔢`$ | 3.28 | $`\le2\sqrt3=3.46`$ |
| $`\lvert D𝔭\rvert/𝔢`$, $`\lvert DV\rvert/V`$, $`\lvert\partial_n𝔢\rvert/𝔢`$ | 6.57, 3.34, 2.24 | absolute constants (Lemma 3) |

**2. Path estimate** (`test_path.py`, `test_path2.py`): Theorem 7(a), (b) for $`\delta_0=\frac14`$, $`M=3`$ and $`10`$, eight densities, supremum over all starting points. The quotient of the two sides in (a) is at most 5.12 without killing and 7.14 with the killing rate $`0.05\varphi_M`$, in (b) at most 6.32. With peaked $`\psi`$ ($`R_0=3`$) and $`\bar n`$ also in the middle of the scales it is at most 6.44. There is no growth: in (a), for one irregular density, it is 3.22, 4.72, 5.05, 5.11, 5.11, 5.11, 5.11 for $`\bar n-n=5,15,\dots,65`$. Control: for $`\delta_0=0`$ it grows linearly (58 at 55, 68 at 65).

**3. The law for a vector with one label per scale** (`law.py`, `test_law.py`; 18 labels, 56 units of $`n`$, $`K_1=10`$, 96 samples). $`|g|\le1`$, $`\bar Q\le\alpha`$; $`\max|u|=0.252A_1`$; $`\max|U'|=4.11A`$. For $`A=1`$ and constant density the supremum over $`y`$ of $`𝔼|u|`$ grows without the clock from 0.03 to 0.34; for $`\kappa=0.2`$ it stays between 0.17 and 0.21 over the last 26 units. At the end it is about 0.2, 0.04, 0.01 for $`A=1,1.5,2`$.

**4. Moving slices** (`moving.py`, `moving2.py`; complete nonlinear law with active truncations). Left side divided by right side of (16.2) at the finest scale: 0.9991 to 1.0008 for the first data; for the second data $`0.9973\to0.9995`$ and $`0.9979\to1.0003`$ under refinement. (16.3) holds with a margin of a factor of about 10.

**5. The law for few labels** (`test_labels.py`; $`𝗇=6`$ of $`𝖭`$ labels, four per logarithmic shell, six shells, $`K_1=10`$, $`\kappa=0.1`$, 960 samples), $`A=2`$:

| $`𝖭`$ | 12 | 24 | 48 | 96 |
|---|---|---|---|---|
| error $`𝔼_{𝖩}\lvert u\rvert`$ (mean over $`\log\,\lvert y\rvert`$, finest scale), constant density | 9.4e-2 | 1.2e-2 | 1.2e-3 | 1.1e-4 |
| Lipschitz constant $`\max\lvert U'_{𝖩}\rvert`$ | 4.60 | 4.63 | 3.44 | 3.26 |
| error, irregular density (contrast $`e^{\pm6}`$) | 3.5e-2 | 4.9e-3 | 6.9e-4 | 1.2e-4 |
| Lipschitz constant, irregular density | 8.6 | 7.6 | 6.6 | 4.3 |

The error falls by a factor 6 to 11 for each doubling of $`𝖭`$ (for $`A=2`$ at least three active labels are necessary), while the Lipschitz constant stays bounded. For $`𝖭=24`$ the error is 0.24, 0.059, 9.6e-3, 4.4e-5, 0 for $`A=1,1.5,2,3,4`$.

**6. The same on moving slices** (`test_labels_t.py`; $`𝗇=6`$, two labels per scale, $`A=2`$, $`K_1=4`$, $`\kappa=0.1`$, 480 samples): the two quantities of (17.1).

| $`𝖭`$ | 12 | 24 | 48 | 96 |
|---|---|---|---|---|
| $`𝔼_{𝖩}\int\lambda\lvert𝖣_tT\rvert^2(n_0)`$ | 1.6e-3 | 7.6e-5 | 1.0e-5 | 5.4e-7 |
| $`𝔼_{𝖩}\int_{n_0}^{n_0+1}\!\int\lambda\lvert T'\rvert^2`$ | 5.0e-3 | 1.7e-4 | 7.1e-6 | 2.5e-7 |
| $`\max\lvert U'_{𝖩}\rvert`$ | 4.5 | 3.7 | 3.3 | 3.4 |

The relative statistical errors are 16 % for $`𝖭=12`$, 35 to 60 % for 24 and 48, and 80 % for 96. (For $`𝖭=192`$ one single sample determines the result; I do not use it.)

*Errors of my own programs, all repaired, none in the text:* a singular random point in the test of (9.3); a mesh at $`y=0`$ that was far finer than $`l`$, so that $`k`$ was rounding error; pole densities with a jump that the mesh did not resolve (this gave $`|m-y|/l=73`$; with periodic images it is 1.72 and stable under refinement); interpolation of $`g`$ by splines, which violated $`|g|\le1`$; a first version of test 6 with labels that were too weak.

## 7. Quoted theorems (read at the quoted places, open sources)

- N. V. Krylov, arXiv:math/0511731v1 (30 November 2005), Theorem 2.1 ($`W^{1,2}_p`$ estimate) and Theorem 2.4 (divergence form), p. 4. The leading coefficient has to be VMO in $`x`$, uniformly in time, the other coefficients bounded and measurable; the constants depend only on bounds and moduli. Used in (2.7a) and (5.5): correct.
- S. Menozzi, A. Pesce, X. Zhang, arXiv:2006.07158v1 (12 June 2020), Theorem 1.2(i), (ii), (iv), pp. 3-4. The hypotheses hold for $`\sqrt2\,\bar l`$ and the bounded smooth drift on a time interval of length at most 5, with absolute constants. Used in Lemma 8: correct. The remark on the centre of the Gaussian functions is right, because the drift is bounded.
- C. Mantegazza, L. Martinazzi, arXiv:1010.0733v3 (30 April 2011), Theorem 1.1, p. 2 (short time existence, uniqueness and smoothness on compact manifolds). Used in Lemma 13: correct. The continuation up to $`s_0`$ is proved in the text.
- For F4: arXiv:0806.1142v1 (6 June 2008), p. 2, (1.2) and footnote 1; arXiv:0805.4823v2 (1 December 2008), p. 12 (printed number; page 13 of the PDF file), Step 4.

## 8. Comparison with the earlier audits

After my own opinion was formed I read the three earlier reports on [V] and [BOX] (`AUDIT-PLANE-UNIFORM-MODULI-1.md`, `-2.md` and `-3.md`: Sections 1 to 7; 0 and 8 to 12; 13 to 19 and [BOX]) and the author's list of changes. All three say "valid with minor fixes" and no gap. All their findings on passages which are in the paper are carried out, among them l. 1432, 1524, 1666, 1718, 1722, 1739, 1746, 1831, 1881, 1955, 2000, 2111, 2319-2321, 2360. Nothing about V or B is still open. My findings F1 to F5 are not in them; F3 and F5 exist only because parts were left out.

## 9. Scope and limits

- The theorems quoted from the literature were checked for their statements and hypotheses, not for their proofs.
- Appendix G was checked only as a user of V and B. The other parts of the paper were not audited here.
- For the list of the audits in 8.4 I suggest: "Appendices V and B, and their use in Appendix G. Every statement is valid; minor corrections of wording and one credit."

*Files:* the programs named in Section 6 and their outputs `results_*.txt`. The programs for the comparison with the notes and for the links are not published.
