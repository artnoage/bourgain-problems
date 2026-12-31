*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the paper `papers/p189-random-discrete-nls-typical-data-localized-for-all-times.tex`. The part of this auditor: Sections 4 to 8. The report is about the version of the paper before the corrections (64 pages, sha256 of the .tex `bf93ada13e69bef85911447c6482772456421cedb33cf115fae228e21c5e1c3d`); line numbers refer to that version. All five findings are carried out in the published version. For finding 1 and for F8 of the first report there is one common text; so its wording is not the one which is proposed here. The programs are in `checks/paper-all-times-2/`. No human has checked the paper or this report. sha256 of the original report: `6f83ad17d143710c1b8fe687c458d4111c52503183ee561feb91e50caeed28cf`.*

# Audit of Sections 4–8 of "Typical small solutions of the discrete nonlinear Schrödinger equation with a random potential stay localized for all times"

## 1. Result

- **Paper as a whole: VALID WITH MINOR FIXES.**
- **Sections 4–8: every numbered statement is VALID.** I found no gap and no mathematical error in them, so there was nothing to repair in a proof.
- **What should be fixed:** the figures for $`M_0`$ and $`\rho_0`$ in the introduction and in Sections 1.2 and 10.5, which are true but misleading, and eight hyperlinks which lead to the wrong formula. Three further wording changes are optional. No fix touches a proof.

What this rests on:

- Sections 4–8: the first reading and four further line-by-line passes, in which every formula was derived again.
- Sections 9 and 10, which use my part: two line-by-line passes.
- Sections 1–3, Section 11 and Appendices A–D, which belong to other auditors: at least one complete line-by-line pass. I found no error there.
- Introduction and Sections 12–14: read. I did not compare the quotations and credits with their sources.

So every step of the proof has been derived again at least once. The two most critical steps of my part have a second derivation by another route (Section 6). There is still no independent second proof of Theorem 1. The numerical tests below are evidence, not proof.

## 2. Findings

The corrected texts are given after the table. With them the file compiles to 64 pages without new warnings.

| No. | Place | What is wrong | How serious | Correction |
|---|---|---|---|---|
| 1 | l.75 (Sec. 0.2), l.187 (Sec. 1.2), l.1336 (Sec. 10.5) | The figures for $`M_0`$ and $`\rho_0`$ are true, but very far from what the proof gives, and l.187 names the wrong main reason (details below). | Minor. No statement or proof uses them. | New figures and one new explanation, see below. |
| 2 | l.2060, formula (D.0) | All 8 links on "(D.1)" lead to (D.0), because `\tag{D.0}` inside `equation` still steps the counter. The other 385 links on formula numbers are right. | Cosmetic. | Use `equation*` for (D.0). Tested: no wrong link remains. |
| 3 | l.949, proof of Lemma 12 | "sets $`𝖠_j`$, $`j\in\,\mathrm{supp}\,\mu`$" suggests one set for each $`j`$. But $`\hat b_j^{m_j}`$ has $`m_j`$ factors, and each gives its own set. (R2) allows any number of sets, so the conclusion is right. | Wording. | "finitely many sets $`𝖠`$, for each of which there is $`j\in\,\mathrm{supp}\,\mu`$ with $`𝖠\cup\{j\}\inℛ_{\ell_1}`$". |
| 4 | l.891, proof of Lemma 11(a) | The $`n`$ in $`(1+X_j)^{n/2}`$ is the exponent $`𝐚_j+𝐚'_j`$ of $`\lvert u_j\rvert`$, not the degree $`n`$ of the lemma. | Notation. | Write $`(1+X_j)^{n'/2}`$, $`0\le n'\le n`$. |
| 5 | l.1336 (Sec. 10.5) | It is claimed, correctly, that the numbers $`C'`$ do not depend on $`\beta`$. The reason for repeated use of $`\prec`$ is not given. | Optional. | One added sentence: a factor $`a_j^{-C'\beta}`$ from an earlier step changes the loss to at most $`a_k^{-(\lvert x\rvert+2C')\beta}`$. |

**Finding 1 in detail.**

- *$`M_0`$.* The paper says "more than $`1.8\cdot10^6`$" for $`d=1`$ and "more than $`6\cdot10^4`$" for $`d=2`$. This is $`400K_0`$, so only $`\beta\le\frac1{100}`$ was used. But Section 10.5 also demands $`C'\beta\le\frac\kappa{1000}`$ for every $`C'`$ which occurs, and $`C'=1`$ occurs in (R3). So $`\beta\le\frac1{32000}`$ and $`M_0\ge4K_0/\beta\ge128000K_0`$. This is $`5.9\cdot10^8`$ for $`d=1`$ ($`K_0=4608`$) and $`1.96\cdot10^7`$ for $`d=2`$ ($`K_0=153`$). The value which the written proof gives is much larger still.
- *Main reason.* l.187 says that for $`d=1`$ the main reason is the bad exponent $`K_0`$. The main reason is the factor $`4/\beta\ge128000`$. Section 13 (l.1548) describes this correctly.
- *$`\rho_0`$.* The paper says "less than $`10^{-5}`$" times the rate $`\gamma_0`$. Already $`\beta\le\frac1{32000}`$ gives $`\rho_0\le2.6\cdot10^{-8}\gamma_0`$. With the ranges as they are written, $`\ell_*\ge10^{4660}`$ and so $`\rho_0<10^{-4660}\gamma_0`$ for $`d=1`$. The reason is that Lemmas 5 and 6 multiply the range by at least 10 for each bracket, and there are more than $`K_2=4659`$ brackets. The inequality $`\rho_0\le10^{-5}\gamma_0`$ in l.508 is true and is used in proofs; it should stay.

### Corrected texts

- **l.75:** "… it is very large: more than $`5\cdot10^8`$ for $`d=1`$, and more than $`10^7`$ for $`d=2`$. (These are only simple lower bounds; the numbers which the proof gives are much larger.) The rate $`\rho_0`$ is an extremely small multiple of the rate of the decay of the eigenfunctions, far below $`10^{-5}`$ times this rate, and $`A`$ has to be extremely small as well."
- **l.187:** "… more than $`5\cdot10^8`$ for $`M_0`$ in dimension one, more than $`10^7`$ for $`M_0`$ in dimension two, and less than $`10^{-7}\gamma_0`$ for $`\rho_0`$; see Section 10.5. These are only simple bounds, and the values which the proof gives are much worse. In particular $`\rho_0`$ contains the factor $`1/\ell_*`$, and $`\ell_*`$ grows exponentially with the number of the steps of the two normal forms. For $`M_0`$ the main reason is the factor $`1/\beta`$ (see Section 4.1), which has to be large in comparison with the number of these steps. In dimension one $`M_0`$ becomes still larger, because the lower bound for the combinations of four eigenvalues in Section 3 has a very bad exponent."
- **l.891:** "Hence for $`0\le n'\le n`$ the binomial series of $`(1+X_j)^{n'/2}`$ has a sum … of at most $`\sum_{i\ge0}\lvert\binom{n'/2}i\rvert^s2^{-i}\le C`$."
- **l.949:** "… is contained in the union of $`\mathrm{supp}\,\mu`$ and of finitely many sets $`𝖠`$, for each of which there is $`j\in\,\mathrm{supp}\,\mu`$ with $`𝖠\cup\{j\}\inℛ_{\ell_1}`$ (Lemma 9(b); each of the $`m_j`$ factors $`\hat b_j`$ gives such a set). … If the support of such a monomial contains $`k`$, then $`k\in𝖠\cup\{j\}`$ for one of these sets and the corresponding $`j\in\,\mathrm{supp}\,\mu`$."
- **l.1336, inside the parenthesis:** "If $`a_j^x`$ is accompanied by a factor $`a_j^{-C'\beta}`$ from an earlier step, both factors together give at most $`Ca_k^{x-(\lvert x\rvert+2C')\beta}`$, as $`\beta\le\frac1{100}`$. So after finitely many steps the numbers $`C'`$ are bounded independently of $`\beta`$."
- **l.1336, instead of "In particular $`M_0\ge4K_0/\beta\ge400K_0`$":** "The number $`C'=1`$ occurs, for instance in (R3). So $`\beta\le\frac\kappa{1000}=\frac1{32000}`$ and $`M_0\ge4K_0/\beta\ge128000\,K_0`$; the number which the proof really gives is much larger."
- **l.2060 and l.2062:** `\begin{equation*}\tag{D.0}\label{eq:D.0}` … `\end{equation*}`.

## 3. Verdict and constants for every statement

"Data" means $`d,T,W,b_*,C_{𝔞}`$ and the constants of (H). $`\beta`$ depends only on $`d`$. Nothing depends on $`N`$, $`b`$, $`𝔞`$, $`\alpha_0`$, $`𝖰`$ or $`V^0`$.

| Statement | Line | Verdict | On what the constants depend |
|---|---|---|---|
| (4.1), (4.2) | 499 | VALID | none hidden |
| (4.3), (4.4) and the sum $`\sum a_j^x`$ | 509–513 | VALID | (4.3) explicit; $`C(d,\gamma_0,C_{𝔞},x)`$ |
| Relation $`\prec`$, (4.5) | 517–518 | VALID | $`C'`$: only $`d`$; $`C`$ and $`A_0`$: data, $`\beta`$, $`\ell`$, $`n`$ |
| (4.6), (4.7) | 525–536 | VALID | $`c=c_H\beta/(4K_0)`$; $`C`$: data, $`\beta`$ |
| (4.8), (R1)–(R4) | 543–552 | VALID | $`A_0`$: $`C_{𝔞},\beta,C_0,K_0,\ell_*`$ |
| (4.9), (4.10) | 570–574 | VALID | identities |
| Lemma 5 | 578 | VALID | $`C'`$: $`d,n,n'`$ and the $`C'`$ of $`G,H`$ |
| (4.11), Lemma 6 | 591–596 | VALID | the same, and $`C`$ also on $`\delta`$ |
| (5.1)–(5.6) | 614–636 | VALID | (5.3): $`C(b_*,\gamma_0,d)`$ |
| (5.7), (5.8), Lemma 7, (5.9) | 643–654 | VALID | $`\ell_0,n_{\max}`$: only $`K_1`$, i.e. $`d`$ |
| (6.1), (6.2), constant density | 687–698 | VALID | $`A_0`$: data, $`\beta`$ |
| Lemma 8, (6.3) | 706 | VALID | $`A_0`$: $`b_*,\gamma_0,\beta,C_{𝔞},d`$ |
| (6.4)–(6.7) | 728–745 | VALID | $`A_0`$: data, $`\beta`$ |
| Lemma 9 | 750 | VALID | $`\ell_1`$: $`\ell_0,K_1`$ |
| Lemma 10 | 780 | VALID | $`c=\frac1{64}`$ is possible; $`C,A_0`$: data, $`\beta`$, $`L`$ |
| Remark that $`𝒰^1`$ is a Borel set | 834 | VALID | – |
| (7.1)–(7.3) | 843–859 | VALID, quoted as proved (Lemmas 19, 20) | absolute constants $`c_\star,C_\star`$ |
| (7.4) | 870 | VALID | data, $`\beta`$, $`\ell`$ |
| Lemma 11 | 882 | VALID | data, $`\beta`$, $`\ell`$, $`n`$, $`K_1`$ |
| (7.5)–(7.10) | 877–923 | VALID | data, $`\beta`$, $`K_1`$ |
| Lemma 12 | 927 | VALID | $`\ell_2`$: $`\ell_0,\ell_1`$ |
| (7.11) | 957 | VALID | data, $`\beta`$, $`K_1`$ |
| (8.1), Lemma 13, (8.2), (8.3) | 965–982 | VALID | $`L`$: $`K_2,\ell_1,\ell_2`$, not $`L`$ itself |
| (8.4), (8.5) | 1001–1009 | VALID | data, $`\beta`$, $`K_2`$ |

Outside my part (other auditors are responsible; I checked these because the verdict on the paper depends on them):

| Statement | Verdict | Remark |
|---|---|---|
| Theorems 1 and 2, Corollary in Section 1.2 | VALID | Theorem 1 follows from Theorem 2 with $`K_0=4608`$ for $`d=1`$ and $`K_0=56d+41`$ for $`d\ge2`$. |
| Lemmas 1–4, Propositions 1 and 2 ((H) for $`d=1`$) | VALID | Constants depend only on $`W`$. $`576/32=18`$, $`K_0=8\cdot576`$. |
| (9.1)–(9.10), Lemmas 14, 15, 16, Section 10.5 | VALID | |
| Lemmas 17, 18, Proposition 3 ((H) for $`W>32d^2`$) | VALID | Constants depend only on $`d,W`$. $`4\varsigma+1=56d+41`$. |
| Lemmas 19–25, Theorem 3 (Appendices A, B) | VALID | Absolute constants. The smallest margin is $`0.0025\,m_n`$. |
| Lemmas 26–34 (Appendices C, D) | VALID | $`L_0`$ depends only on $`d`$ and is chosen before $`c_4`$: no circle. |

Use of these results in my part and after it:

- **(H)** is used in (4.6) exactly as it is stated in (1.9), and Propositions 2 and 3 prove it in this form.
- **Theorem 3** is quoted in Section 9.1 exactly as it is proved in Appendix B.
- **The hypotheses of Theorem 3** hold for small $`A`$: (H1) $`a_j^{1-\kappa}+a_j^{\kappa}`$; (H2) $`A^{20}`$; (H3) $`A^{0.06\kappa}`$ against $`A^{0.04\kappa}`$; (H4) $`a_j^{2\kappa}`$.

## 4. Record of the check, in eight groups (a) to (h)

### (a) Constants, and the order of the choices

There is no circle. The order is:

1. $`K_1`$ and $`K_2`$, from $`d`$ by (5.7) and (8.1).
2. $`\ell_0,n_{\max}`$ (Lemma 7), then $`\ell_1`$ (Lemma 9), then $`\ell_2`$ (Lemma 12), then $`L`$ (Lemma 13). Lemma 10 is proved for every $`L`$, and $`L`$ is defined without reference to itself.
3. $`\ell_*`$, the maximum of all $`\ell`$; then $`\beta`$, depending only on $`d`$.
4. $`C_0(d,\gamma_0)`$, $`M_0(d,K_0,\beta)`$, $`\rho_0(d,\gamma_0)`$.
5. $`A_0`$, last, from all of these and the data.

**It is true that $`C'`$ and $`\ell`$ do not depend on $`\beta`$.** Every $`C'`$ arises by finitely many operations: sums, maxima, and $`C'\mapsto(1+\beta)C'+\text{const}`$ for a change of the index by (R1). So $`C'`$ is a polynomial in $`\beta`$ with nonnegative coefficients which depend only on $`d`$, and it is bounded by its value at $`\beta=\frac1{100}`$. The numbers $`\ell`$ come only from (R2) and never see $`\beta`$, $`K_0`$ or $`\gamma_0`$.

I checked in particular that no infinite expansion uses $`\prec`$ infinitely often. The binomial series (Lemmas 9, 11), the powers $`\hat b_j^{m_j}`$ (Lemma 12), the geometric series (Lemma 13) and the compositions with flows all use exact inequalities for the weights.

### (b) The first normal form

- **Removed terms:** all terms of $`P^\le`$ with $`𝐚\ne𝐚'`$. These are $`h_xu_i\bar u_j`$, $`i\ne j`$, with divisor $`\lambda_i-\lambda_j`$, and $`u_iu_j\bar u_m\bar u_n`$ with $`\{i,j\}\ne\{m,n\}`$, with divisor $`\lambda_i+\lambda_j-\lambda_m-\lambda_n`$.
- **Coinciding indices:** after cancellation $`l`$ is of the type $`(1,-1)`$, $`(1,1,-1,-1)`$, $`(2,-1,-1)`$ or $`(2,-2)`$. All have $`\sum l_i=0`$ and $`\lvert l\rvert\in\{2,4\}`$, so (4.6) covers them. The terms which stay have $`𝐚=𝐚'`$; their coefficients in (5.6) are right, also for $`i=j`$.
- **Terms outside the range:** they form $`P^>`$, are never divided by anything, and satisfy $`[P^>]_{𝒲,2}\le A^{20}`$.
- **Change of coordinates:** it differs from the identity by $`\prec a_k^{1-\kappa}`$ in the units of (7.5), on the complex domain $`D_{15/8}`$, see (7.6).
- **Remainder of order six:** $`T_1\prec a_k^3\le\nu_kI_ka_k^{4\kappa}`$ in the quasi-norm with $`\sigma=2`$. This is the whole domain which is used later.

### (c) Effective potential and first exclusion

- **Jacobian:** $`d^2u_j=\frac12d\xi_jd\theta^0_j`$. For fixed $`u`$ the map $`h\mapsto g`$ is a translation, and $`v_j=-G_j\xi_j`$ with a constant $`G_j`$. So the density is constant.
- **Independence:** the $`h_x`$ and $`q_x`$ are independent, and only this is used in (1) and (2). In the new coordinates only the constant density is used; no independence is claimed.
- **Coverage:** the boxes $`𝖡`$ with $`v_j^0/G_j<0`$ cover all points with $`u_j\ne0`$. Boxes which are not contained in $`𝒰`$ cost at most $`8\sum_xa_x^{1/4}`$.
- **Eigenfunctions:** all $`\varphi_j,\lambda_j`$ belong to the one potential $`V^0(𝖰)`$. No derivative of an eigenfunction with respect to the potential occurs. The difference $`V-V^0`$ is the quadratic term $`h`$, and the true eigenfunctions of $`V`$ enter only in Lemma 16.

### (d) Coordinates around the given point

By (6.5) $`\frac12a_j^{33/32}\le\xi_j\le a_j^{1-4\beta}`$, and $`\hat I_j/\xi_j\le2^{-15}`$. So $`(\xi_j+\hat I_jy_j)^{1/2}`$ is analytic for $`\lvert y_j\rvert\le e^2`$; the sum in the proof of Lemma 11(a) is $`2^{-3/2}e^{1/5}+o(1)=0.43+o(1)<\frac12`$. The term $`V-V^0`$ is treated in the same way, with $`\lvert h_x\rvert\le a_x^{33/32}`$. All sizes in Section 7 are right.

### (e) Twist and resonant neighbours

**The matrix of derivatives is nearly the identity, also for resonant neighbours.** For $`\varpi=\lambda+Sh+B\xi`$ one has exactly
```math
\frac{\partial\varpi_i}{\partial v_j}\Big|_{g,\theta^0}=\frac1{G_j}\Bigl(2\sum_xb_xS_{ix}S_{jx}-B_{ij}\Bigr)=\delta_{ij},
```
because $`B_{ij}=(2-\delta_{ij})\sum_xb_xS_{ix}S_{jx}`$. The size of the overlap does not matter. The cut-offs change this by at most $`a_j^{10-\beta}`$, and all other derivatives are $`\prec a_j^{1-\kappa}`$, with $`\prec1`$ of them different from zero. The lower bound $`\lvert G_j\rvert\ge a_j^\beta`$ comes from the second inequality in (4.6).

*Two sites by hand* ($`b_x=1`$, eigenfunctions $`(c,s)`$, $`(-s,c)`$, $`p=c^2s^2`$): $`G_1=G_2=1-2p`$, $`B_{12}=4p`$ and $`\det B=(1-6p)(1+2p)`$.

- $`B`$ is singular for $`p=\frac16`$, i.e. when $`V_1-V_2`$ is $`\sqrt2`$ times the hopping, and indefinite for larger $`p`$.
- So the actions alone do not move the frequencies independently. With $`g`$ fixed, however, $`\partial\varpi_2/\partial v_1=(4p-4p)/G_1=0`$ and $`\partial\varpi_1/\partial v_1=1`$.

*Three sites by hand* (symmetric trimer): $`G=(\frac38,\frac12,\frac38)`$, $`\det B=-\frac3{128}`$, and $`B-2S\,\mathrm{diag}(b)S^T=-\mathrm{diag}(G)`$ exactly. By this identity $`Bl`$ and $`S^Tl`$ cannot vanish together for $`l\ne0`$.

*Numerically* (true frequencies of 2 and 3 coupled sites; resonant, singular $`B`$, either sign of $`b`$, different $`\lvert b_x\rvert`$):

- $`\max\lvert\partial\omega_i/\partial v_j-\delta_{ij}\rvert`$ is between $`0.13a`$ and $`1.17a`$, also when $`\det B=0`$.
- The derivative with respect to the actions at fixed $`V`$ agrees with $`B`$ and is far from diagonal.

### (f) Uniformity, and all sums

There is one small parameter, $`A`$, and finitely many conditions on it. None depends on $`\#\Lambda`$.

| Sum | Where | Why it is bounded |
|---|---|---|
| $`\sum_x\lvert\varphi_j(x)\rvert a_x^{1/2}`$ and similar | (6.1), Lemma 10(2) | (4.4) |
| $`\sum_xe^{-\gamma_0(\lvert x-i\rvert+\lvert x-j\rvert)}`$ | (5.3), Lemma 8 | exponential decay |
| $`\sum_ja_j^{\kappa-}`$ | Lemma 10(1) | $`200d\cdot\frac1{32}=6.25d>d`$ |
| $`\sum_xa_x^{\kappa/2}`$ | volume of $`𝒰^+`$ | $`200d\cdot\frac1{64}=3.1d>d`$ |
| $`\sum_xa_x^{1/4}`$, $`\sum_ja_j^{1/8}`$ | Lemma 10(2), (3) | clear |
| number of $`l`$ with $`j\in\,\mathrm{supp}\,l`$ | Lemma 10(3) | $`\prec1`$ by (R3) |
| $`\sum_R(1+R)^{4d}e^{7\rho_0R-\gamma_0R/40}`$ | Lemma 11(b) | $`\rho_0\le10^{-5}\gamma_0`$ |
| $`\sum_ka_k^{23+2d}`$ | Lemma 11(b), (8.5) | clear |
| $`\sum_l8\cdot2^{-m_{n_l}}`$ | (9.6) | choice of $`n_l`$, independent of $`N`$ |

### (g) Exponents

See Section 5.

### (h) Form

- The author line is exactly "Curated by Paata Ivanisvili". There is no affiliation, address or e-mail.
- The abstract and "Provenance" say that the proofs were generated using Grok Bot using Grok Build and that no human has checked them.
- The only paths are public folders of the repository, and they exist.
- The abstract and the introduction claim nothing which is not proved. The only sentences in them which should be changed are those of finding 1.
- In this version the sentences on the audits of the paper were still missing in "Provenance" (l.2319).

## 5. Exponents

All values were checked in exact rational arithmetic (`checks/paper-all-times-2/exponents.py`). In units of $`\frac1{32}=\kappa`$ the exponents are: $`\nu`$ 41, $`\tau`$ 42, $`I`$ 43, $`\hat I`$ 33, edge of the boxes of potentials 33, lower bound for $`\xi`$ 33, shift $`𝗍_j`$ in Lemma 10(3) 34. Furthermore $`I^2=\nu Ia^{2\kappa}`$ has 86, $`a^{2n_*}`$ has 88 and $`T_1`$ has 96.

| $`d`$ | $`K_1`$ | $`K_2`$ | $`\gamma_0C_0`$ |
|---|---|---|---|
| 1 | 292 | 4659 | 1205 |
| 2 | 312 | 4979 | 1285 |
| 3 | 332 | 5299 | 1365 |

The loss which has to be absorbed is $`\kappa/500=0.002\kappa`$, see (4.5). The smallest margins are:

| Margin | Place | Comparison |
|---|---|---|
| $`0.02\kappa`$ | (H3) | exponents of $`A`$: $`0.06\kappa`$ against $`0.04\kappa`$ (losses already absorbed) |
| $`0.25\kappa`$ | volume of $`𝒰^+`$ | $`\kappa/2=\frac1{64}`$ against the threshold $`\frac1{128}`$ (no loss) |
| $`0.5\kappa`$ | Lemma 10(1), (2), (3) | sum over $`j`$; change of $`\lvert q_x\rvert^2`$; staying in $`𝒰^+`$ |
| $`1\kappa`$ | $`\tau`$ against $`\nu`$; $`𝗍_j`$ against $`\xi_j`$; change of $`h_x`$; (H1) | |
| $`2\kappa`$ | flow of $`F`$, (8.4); (H4) | |
| $`3\kappa`$ | probability in Lemma 10(3) | $`\frac7{32}`$ against the $`\frac18`$ which is used |
| $`8\kappa`$ | $`T_1`$ against $`a^{2n_*}`$ | $`3`$ against $`\frac{11}4`$ |

Where the margin is zero there is no loss to absorb: $`\hat I_j/\xi_j\le2^{-15}`$, the probability $`a^{1/4}`$ in Lemma 10(2), and the quadratic part of $`P_*`$.

## 6. Second derivation of the two most critical steps

### A. Twist and first exclusion (Lemmas 8 and 10(3)) without derivatives of $`\xi'`$

Fix $`l`$ as in (3) and any $`j\in\,\mathrm{supp}\,l`$. Let $`\varpi=\lambda+S^\le h+B^\le\xi`$.

1. By (6.3) $`\varpi=\lambda+S^\le g+v+\Delta\xi`$. For fixed $`g,\theta^0`$ and $`v_i`$, $`i\ne j`$, the number $`l\cdot\varpi`$ is an affine function of $`v_j`$ with the slope $`l_j-(\Delta^Tl)_j/G_j`$. Its modulus is at least $`1-La_j^{10-\beta}\ge\frac12`$.
2. $`\omega^B-\varpi=B^\le(\xi'-\xi)\prec a^2`$, and $`2>\frac{41}{32}`$. So $`\lvert l\cdot\omega^B\rvert<2\nu(l)`$ implies $`\lvert l\cdot\varpi\rvert<3\nu(l)`$. Hence on every line in the direction $`v_j`$ the bad set lies in an interval of length at most $`12\nu(l)`$.
3. If a line meets the bad set $`ℰ_l`$ at $`v_j^*`$, all points with $`\lvert v_j-v_j^*\rvert\le𝗍_j=a_j^{34/32}`$ are in $`𝒰^+`$. Indeed $`h_x`$ moves by $`\prec a_x^{1+2\kappa}`$ (allowed: $`a_x^{1+3\kappa/2}`$), and $`\lvert q_x\rvert^2`$ by $`\prec a_x^{1+3\kappa/2}`$ (allowed: $`a_x^{1+\kappa}`$). So the line meets $`𝒰^+`$ in a set of length at least $`2𝗍_j`$.
4. By Fubini's theorem and the constant density
```math
𝐏(ℰ_l)\le\frac{12\nu(l)}{2𝗍_j}\cdot\frac{\mathrm{Vol}(𝒰^+)}{\mathrm{Vol}(𝒰)}\le\frac{12\nu(l)}{𝗍_j}\prec a_j^{7/32}.
```
The sum over $`l`$ and $`j`$ gives $`CA^{1/8}`$.

This uses only $`\lvert\xi'_j-\xi_j\rvert\prec a_j^2`$. It needs no derivative of $`\xi'`$, no division into intervals, and no inverse of $`B`$ or $`S`$.

### B. Second normal form (Lemmas 12, 13, (8.5)) in $`K_2`$ successive steps

Let $`H_q=N_0+Z_q+R_q+T_q`$ with $`Z_1=0`$, $`R_1=P_*`$, $`T_1=T_4`$ of Lemma 12. Let $`[R_q]`$ be the part with $`l=0`$, and let $`F_q`$ solve $`\{N_0,F_q\}_I=-(R_q-[R_q])`$. Taylor's formula of first order for $`Z_q,R_q`$ and of second order for $`N_0`$ gives
```math
(N_0+Z_q+R_q)\circ\varphi^1_{F_q}=N_0+Z_q+[R_q]+\int_0^1\bigl\{Z_q+tR_q+(1-t)[R_q],F_q\bigr\}_I\circ\varphi^t_{F_q}\,dt .
```

1. *Divisors.* At $`\eta^1`$ we have $`\lvert l\cdot\omega^B\rvert\ge2\nu(l)`$. In the box it varies by $`\prec\tau_j=\nu_ja_j^\kappa`$. So the division costs $`\prec\nu_k^{-1}`$.
2. *Sizes.* If $`R_q\prec\nu_kI_ka_k^{2q\kappa}`$, then $`F_q\prec I_ka_k^{2q\kappa}`$. The bracket under the integral is $`\prec I_k^{-1}\cdot\nu_kI_ka_k^{2\kappa}\cdot I_ka_k^{2q\kappa}=\nu_kI_ka_k^{2(q+1)\kappa}`$.
3. *Range.* The composition with $`\varphi^t_{F_q}`$ has infinite range. So it is expanded by Taylor's formula to the order $`K_2`$. The finite sum is $`R_{q+1}`$. The remainder goes into $`T_{q+1}`$ and is measured only in $`[\cdot]_{𝒲}`$, where (7.3) loses no factor.
4. *Result.* After $`K_2`$ steps all remainders are at most $`\sum_ka_k^{-3n_*}(\nu_kI_ka_k^{2(K_2+1)\kappa})^{s}a_k^{-}\le\sum_ka_k^{23+2d}`$ by (8.1). This is (8.5) with the same $`K_2`$.

The exponents of both derivations were checked exactly (`second_derivation_exponents.py` in the same folder).

## 7. Attempts to break the statements

- **Singular and indefinite $`B`$; $`l`$ with $`Bl=0`$; $`l`$ with $`S^Tl\approx0`$.** Lemma 10(3) survives. Monte Carlo with two sites, $`\det B=0`$, $`l=(1,-1)`$, $`Bl=0`$, $`a=10^{-10}`$, worst value of $`-l\cdot\lambda`$: measured $`2.4\cdot10^{-3}`$, bound $`16a^{7/32}=0.10`$. For Lemma 10(2): measured $`2.9\cdot10^{-3}`$, bound $`0.05`$. For larger $`a`$ the bounds are close to or above 1 and say little.
- **Normal forms with 2 and 3 sites in high precision.** The error in (5.9) has the order $`K_1+2`$ in $`a`$ (5.0 for $`K_1=3`$, 4.0 for $`K_1=2`$), and only 3 if $`T_1`$ is left out. $`\xi'-𝒥`$ has the order 2. (6.3) and (6.7) hold up to $`10^{-41}`$, also with an artificial cut-off and $`b<0`$. The error in (8.2) has the orders 2.0, 3.0, 4.0 for $`K_2=1,2,3`$.
- **True frequencies.** $`\omega-\omega^B`$ has the order 2, and $`\omega-\omega^B-\partial\langle T_1\rangle`$ the order 3, in all four examples.
- **Extreme profiles.** For $`𝔞_x=e^{-\rho_0\lvert x\rvert}`$ the loss in (R1) is attained, so (R1) cannot be improved, but it is also not violated. For boxes smaller than the range, $`P^>=0`$ and everything stays uniform in $`N`$.
- **Boxes $`𝖡`$ which touch $`v_j=0`$.** Property (1) keeps $`\xi_j\ge\frac12a_j^{1+\kappa}`$ on the whole box. The set in l.834 is closed also for these boxes, since $`(g,v,\theta^0)\mapsto(h,u)`$ is continuous up to $`v_j=0`$.
- **Order of the quantifiers.** $`L`$ is used in Lemma 10 before it is fixed, but the lemma holds for every $`L`$. No constant is used before it can be chosen.

## 8. Comparison with the notes

I opened the notes from which the paper was made only after my own opinion was written down. The formulas of Sections 4–8 agree with those of `NOTE-RANDOM-POTENTIAL-FIXED-HOPPING.md` up to layout. So the rewriting has introduced no error in my part. The note for $`d\ge2`$ says that $`M_0`$ is "in fact much larger" than $`400(56d+41)`$. These words were lost in the paper (finding 1).

## 9. Readability

An expert can read Sections 4–8. The relation $`\prec`$ is defined carefully enough to be checked, and the reasons for the coordinates (l.700) are well explained. Some remarks, none of them necessary:

- **The recentring at $`\xi'`$ is correct but not needed.** One can put the origin at $`\xi`$. Then $`\omega^B`$ becomes $`\varpi=\lambda+S^\le g+v+\Delta\xi`$, $`\Psi`$ is only a change of the unit, and the given point has $`\lvert y^1_j\rvert\prec\hat I_j a_j^{1-\kappa}/I_j=a_j^{21/32}`$. In (9.3) only $`a_j^{2\kappa}`$ is needed. Then (6.6), Lemma 9, most of the proof of Lemma 12 and the Taylor formula before (7.11) can be omitted. I do not recommend this change now, because every rewriting needs a new check.
- In the proof of Lemma 10(3) (l.810) the choice of $`j`$ with $`\lvert l_j\rvert=\max_i\lvert l_i\rvert`$ is superfluous. Any $`j\in\,\mathrm{supp}\,l`$ works.
- The parameter $`v_j`$ and the divisor bound $`\nu_j`$ look almost the same in print and occur side by side in Sections 6 and 8. The letter $`g`$ has four meanings in Sections 6–10 ($`g_x`$, $`g_{0,j}`$, $`g_0(\alpha)`$, $`g_k(\theta)`$). Section 1.4 (l.219) explains three of them, but not $`g_0(\alpha)`$ from Theorem 3 (l.1020).

## 10. Programs and limits

All programs and their outputs are in `checks/paper-all-times-2/`; the file `README.md` there says which program belongs to which part of this report. `rho0_and_M0_figures.py` belongs to finding 1, and `appendix_D_checks.py` contains exact checks of the algebra in Section 11 and Appendix D.

- The paper was compiled with tectonic, not with TeX Live, because TeX Live could not be installed in time. The check of the links was also made on the delivered PDF.
- The Monte Carlo test and the numerical normal forms concern 2 and 3 sites only.
