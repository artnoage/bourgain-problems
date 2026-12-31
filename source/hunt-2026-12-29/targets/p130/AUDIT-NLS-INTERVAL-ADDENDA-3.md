*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the texts. No human has checked it. The object is the audited version of `NOTE-NLS-INTERVAL-DIRICHLET-SMOOTH-DATA.md` = [D] (one file at that time) and of `NOTE-NLS-INTERVAL-OTHER-CONDITIONS.md` = [N]: Theorem N1, that is [N], and the statements of the theorems and the summaries in [D] and [N]; the other parts are the subject of the reports `AUDIT-NLS-INTERVAL-ADDENDA-1.md` and `AUDIT-NLS-INTERVAL-ADDENDA-2.md`. [L] is the audited version of `NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.md` (one file at that time), [K], [P] and [S] are the notes on the circle `NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md`, `../p138/NOTE-INVARIANT-MEASURE.md` and `../p138/NOTE-SMOOTH-DATA.md`; they are taken as given. The five findings are carried out in the published version; Theorem N1 is stated there completely, with the text of Section 10 of this report. The programs are in `checks/nls-interval-addenda-audit-3`. sha256 of the original report: 33e95381884ebabff691f30dbf21f1072f298b8b3369d4b7e79166e0737869cf.*

# Audit of Theorem N1 (Neumann and mixed boundary conditions), and of the statements of [D] and [N] for a general reader

Objects: the audited versions of [N] (sha256 a5caaeb6…3815) and of [D] (sha256 0c6660d1…7cd8), and a new text on the density $`h_A`$ in D.6, item 2, which the author had written after this version ("the author's correction 1"), with the audited version of [L] (sha256 6fcefa69…b5f3) as the main text. "l. 846" means line 846 of the audited version. All verdicts are relative to [L], whose statements are taken as given.

## 1. Result in brief

* **Theorem N1 is proved, for (N) and for (DN).** I found no gap and no wrong formula in [N].
* **The main danger did not materialize.** I went through Sections 1–10 of [L] and D.2–D.5 of [D] line by line, once with the additional mode 0 and once with the odd modes only. There is no place where a change that matters for the proof is missing in [N]. Three trivial changes are not written down (rows 2, 9, 38 of Table 4.1).
* **The exact computations (N.2)–(N.4) are right.** They were repeated by hand and in exact rational arithmetic by two different routes. The frequency modulation has three further derivations (Section 7).
* **The two decisive points are right.** The quartic term $`-\frac12\beta I_0^2`$ keeps the modulation nondegenerate for $`j=0`$. The new term $`-\frac12\hat b^2I_0^2\sum I_jj^{-2}`$ has the same sign as the contributions of the low modes in Lemma 6.5.
* **There are five findings, all editorial** (Section 3). The first two concern the question what exactly is claimed: [N] does not say that $`f(y)=by`$ is integrable, and Theorem N1 is stated only by reference. A full text is in Section 10.
* I found no error in [L]. The author's correction 1 (density $`h_A`$) is right.

**Verdict for my part as a whole: VALID WITH MINOR FIXES** (the fixes concern the wording only).

## 2. Verdicts

| Object | Verdict |
|---|---|
| **Theorem N1** (contains Theorem 1 and the Corollary of [L] and Theorems D1, D2 for (N) and (DN)) | **VALID WITH MINOR FIXES**: statement and proof are right for both boundary conditions; findings 1–3 concern the wording |
| N.2: reduction to the Dirichlet problem for $`4f`$ in the subspace of the odd modes | VALID |
| N.2: invariance of the subspace for every Hamiltonian with (2.5); restriction of brackets | VALID |
| N.2: the six items on Sections 4–10 of [L] and on D.1(d), (D.9), D.3 | VALID |
| N.3: formulas (N.2), (N.3), (N.4) | VALID |
| N.3: general rules, "Section 2", "Section 3", "Formula (3.19)" | VALID |
| N.3: "Quadruples" | VALID WITH MINOR FIXES (finding 4, one clarifying sentence) |
| N.3: "Section 4" to "Sections 9, 10", i.e. Lemmas 4.4–4.7, 5.1–5.6, 6.2–6.5, Proposition 6.1, Lemmas 7.1, 7.2, 8.1, Proposition 8.2, Lemmas 8.3, 9.1–9.4, Proposition 9.5, Lemmas 9.6, 10.1, 10.2 for even points | VALID |
| N.3: "Sections D.2–D.5", i.e. Lemmas D.1–D.6 for even points | VALID |
| N.1: summary after the theorem; N.4: remarks 1–4 | VALID |
| Theorem D1 (statement) | VALID |
| Theorem D2 (statement) | VALID |
| D.0; D.1 with examples and comments 1–3 | VALID |
| D.6 | VALID WITH MINOR FIXES (the author's correction 1, and finding 5) |
| **Part as a whole** | **VALID WITH MINOR FIXES** |

## 3. Findings, with corrected texts

None of them affects the truth of a theorem or the completeness of a proof.

**Finding 1. The integrable case is not mentioned in [N].** Place: N.1, after Theorem N1. Only [L, Section 11, item 5] and [D, D.1, comment 3] say it. A reader of [N] alone could think that the cubic case is new. *Editorial, but it should be done.* Add:

> For $`f(y)=by`$ the equation is completely integrable, also under the boundary conditions (N.1), because the extended functions solve the cubic equation on the circle. The content of the theorem is the case of degree $`\ge2`$.

**Finding 2. Theorem N1 is stated only by reference.** Place: N.1, l. 13–20. The claim can be reconstructed without ambiguity, but the reader has to combine [L, 1.1], [D, D.1] and the list of changes. *Editorial.* A complete text is given in Section 10.

**Finding 3. The function spaces.** Place: N.1, list of changes. [L] (l. 54) and [D] (l. 18) describe $`H^\sigma`$ by the *odd $`2\pi`$-periodic* extension; the list does not change this sentence. The list gives the compatibility conditions only for $`C^\infty`$, not for finite $`\sigma`$. *Editorial.* Add to the list:

> * The odd $`2\pi`$-periodic extension is replaced by the even $`2\pi`$-periodic extension in the case (N), and by the $`4\pi`$-periodic extension which is odd about $`0`$ and even about $`\pi`$ in the case (DN). For $`\sigma-\frac12\notinℤ`$ the space $`H^\sigma`$ consists of the $`u\in H^\sigma(0,\pi)`$ with $`\partial_x^{2k+1}u(0)=\partial_x^{2k+1}u(\pi)=0`$ for $`2k+1<\sigma-\frac12`$ in the case (N), and with $`\partial_x^{2k}u(0)=0`$ for $`2k<\sigma-\frac12`$, $`\partial_x^{2k+1}u(\pi)=0`$ for $`2k+1<\sigma-\frac12`$ in the case (DN).

**Finding 4. Quadruples with $`a=0`$.** Place: N.3, "Quadruples" (l. 53). [N] extends the word "quadruple" to $`a=0`$, where $`\kappa\cdot z`$ is not defined. Lemma 5.5 is formulated for all $`\kappa\in𝒦_N`$, and its proof uses $`a\ge1`$ (l. 890: "$`C\lvert\beta\rvert a^4\le C\lvert\beta\rvert j^4`$"). The text is right, because $`𝒦_N`$ is defined in [L] by (3.17), i.e. with $`1\le a`$. This should be said, together with what happens to the other quadruples. *Editorial.* Add at the end of the paragraph:

> So $`𝒦_N`$ (Section 4.1) is still the set of the quadruples (3.17) with $`1\le a`$, $`b\le N`$. A quadruple with $`a=0`$ is weak at $`n=0`$, because $`𝒜_0=\emptyset`$. It is strong for all $`n\ge1`$, because $`0\in𝒜_n`$, and then it is treated by Lemma 7.1.

At the same occasion two trivial changes can be written down: $`𝐦=\sum_{j\ge0}I_j`$ at even points (Section 2.3); in (5.11) $`\lvert X_{(0,\pm)}\rvert`$ stands for $`\lvert I_0\rvert^{1/2}`$, and there is only one pair of the mode $`0`$.

**Finding 5. Contradicting remarks in [L] and [D].** If the three texts are published together, [L, Section 11, item 6] (l. 1566: "We expect that the proof can be adapted, but we have not done it. We have not studied mixed boundary conditions…") and [D, D.6, item 2] (l. 385: "Neumann boundary conditions, a potential $`V(x)`$… are not treated") are outdated. *Editorial; necessary for a joint publication.* New texts:

> [L]: The changes for the Neumann condition and for mixed conditions are given in the second addendum. We have not studied other dispersion relations or other equations.
>
> [D]: A potential $`V(x)`$ in the equation and nonlinear terms which depend on $`x`$ are not treated. For Neumann and mixed boundary conditions see the second addendum.

## 4. Every place of [L] and [D] where the Dirichlet condition is used

How the table was made: several complete readings of [L], l. 1–1590, with the question "what happens here if $`u_{-n}=u_n`$ and $`u_0\ne0`$?"; then a mechanical search in [L] for "odd", "Dirichlet", "$`u_0`$", "mode 0", "$`n=0`$", "$`j\ge1`$", "$`1\le`$", "$`ℕ`$", "$`\frac12I`$", "$`2J`$", "$`2𝔲`$", "sin", "$`\sqrt2`$", "$`\frac\pi2`$", "mirrored", "$`𝖲`$" and the like (`check_table.py`; 196 lines). Every hit lies in a row of Table 4.1, with these exceptions: the summary and the comments (l. 1–48, 82–112), l. 473 (the degree 4 part of $`P'`$ on the circle, all $`n\inℤ`$, no change), and Sections 11, 12.

"Rule" means the general rules in [N], l. 47 and l. 63: modes $`\{0,1,\dots\}`$; $`\langle0\rangle=1`$; $`\langle j\rangle`$ for the size of a mode, but not in $`i-j`$ and $`j^2`$; $`2J_0`$ is replaced by $`J_0`$.

### 4.1 Neumann conditions, [L]

| No. | Place in [L] | What is used | Change for (N) | Stated in [N]? | Right? |
|---|---|---|---|---|---|
| 1 | (1.2), (1.3), l. 52–58; Theorem 1, l. 60–76; Corollary, l. 78 | $`\sqrt2\sin jx`$, $`j\ge1`$, $`Aj^{-M}`$, $`j^{2\sigma}`$, $`j^2`$, $`1/j`$ | $`e_j`$, $`j\ge0`$, $`Aw_j^{-M}`$, $`w_j^{2\sigma}`$, $`\lambda_j`$, $`1/w_j`$ | yes, list in N.1 | yes |
| 2 | l. 54, 86; [D] l. 18 | "odd $`2\pi`$-periodic extension" | even $`2\pi`$-periodic extension | **no** (finding 3) | trivial |
| 3 | §2.1, l. 116 | the odd extension solves the equation on $`𝕋`$, the restriction has the boundary values $`0`$ | $`f(\lvert u\rvert^2)u`$ is even; $`u_x`$ is odd, so $`u_x(0)=u_x(\pi)=0`$ | yes, l. 43 | yes |
| 4 | (2.1), l. 118 | $`u_j=q_j/(\sqrt2\,\mathrm i)`$, $`u_{-j}=-u_j`$, $`u_0=0`$ | (N.2) | yes | yes |
| 5 | (2.2), l. 122, 140 | $`I_j=2\lvert u_j\rvert^2=\lvert q_j\rvert^2`$ | also $`I_0=\lvert u_0\rvert^2=\lvert q_0\rvert^2`$, without the factor 2 | yes, (N.2) | yes |
| 6 | $`𝖲`$, (2.4), l. 128–132 | $`(𝖲u)_n=-u_{-n}`$, $`\partial_{\bar q_j}=\frac{\mathrm i}{\sqrt2}(\partial_{\bar u_j}-\partial_{\bar u_{-j}})`$ | $`(𝖲u)_n=u_{-n}`$, $`\frac1{\sqrt2}(\partial_{\bar u_j}+\partial_{\bar u_{-j}})`$, $`\partial_{\bar q_0}=\partial_{\bar u_0}`$ | yes, l. 47 | yes |
| 7 | §2.2, l. 146 | $`X^\lambda\circ𝖲=X^{𝖲\lambda}`$, because $`\lvert\lambda\rvert`$ is even | the same without a sign | yes, l. 51 | yes |
| 8 | folded index, l. 148–152; (5.10), l. 844 | $`\kappa\inℤ^{ℕ}`$; $`X^\lambda=0`$ if the mode 0 occurs; $`\sum_{j\ge1}\kappa_j=0`$ | $`\kappa_0=k_0`$; monomials with the mode 0 do not vanish; $`\sum_{j\ge0}\kappa_j=0`$; $`D`$ does not see $`\kappa_0`$ | yes, l. 47, 49 | yes |
| 9 | §2.3, l. 156 | $`𝐦=\sum_{j\ge1}I_j`$ | $`\sum_{j\ge0}I_j`$ | **no** (finding 4) | trivial |
| 10 | Lemmas 2.1, 2.2, l. 158–178 | all $`n\inℤ`$ on the circle | none | – | yes |
| 11 | §3.1–3.7, l. 182–462 (Lemmas 3.1–3.8, 3.10, Proposition 3.9) | all $`n\inℤ`$ with $`\langle0\rangle=1`$; $`𝖲`$ only through "$`\lambda`$ and $`𝖲\lambda`$ have the same coefficient" (l. 182, 366, 436); expansions only for $`h\ne0`$ | none | yes, l. 51 | yes |
| 12 | (3.17), l. 475–479; Lemma 3.11 and the remark after it, l. 481–501 | $`1\le a<c\le d<b`$, $`z_j=j^{-2}`$ | needed only for $`a\ge1`$; $`\lambda'`$ may contain the mode 0 | yes, l. 53 | yes; see 6.4 |
| 13 | Lemma 3.12, l. 503–515 | all $`a,h\inℤ`$ | none | yes, l. 55–59 | yes |
| 14 | (3.19), l. 517–519 | $`\lvert u_l\rvert^2=\frac12I_{\lvert l\rvert}`$, $`u_0=0`$ | additional terms (N.3) | yes | yes, exact check |
| 15 | (3.20), l. 521–525 | the contributions of the modes $`1\le l<a`$ have one sign | the mode 0 has the same sign | yes, l. 59 | yes, **essential**; see 6.5 |
| 16 | §4.1, l. 533 | "The mode 0 vanishes at odd points"; $`ℕ_N=\{1,\dots,N\}`$ | $`\lvert n\rvert\le N`$, $`\{0,\dots,N\}`$ | yes, l. 47, 61 | yes |
| 17 | $`𝒦_N`$, l. 533 | quadruples (3.17) | unchanged, $`a\ge1`$ | implicitly (finding 4) | yes |
| 18 | $`\Lambda_+`$, $`S`$, l. 537–539 | $`\Lambda_+=\Lambda\capℕ`$ | $`\Lambda_+=\{j\in\Lambda:j\ge0\}`$; 0 is always close, never a spectator | yes, l. 61 | yes |
| 19 | odd point, l. 545 | $`\theta_{-j}=\theta_j+\pi`$, $`z_{-j}=-z_j`$, $`I_j=2J_j+2𝔲_jy_j`$ | $`\theta_{-j}=\theta_j`$, $`z_{-j}=z_j`$, $`I_0=J_0+𝔲_0y_0`$ | yes, l. 61 | yes |
| 20 | folded index, directions, (4.2), l. 551–569 | $`i\ge1`$, $`d_{ij}`$, $`d_{\kappa j}=j^{-8}`$ | $`d_{0j}=j`$, $`d_{00}=1`$, $`d_{\kappa0}=1`$; the support of a direction is $`\ge1`$ | yes, l. 47, 53 | yes |
| 21 | (4.3)–(4.9), Lemmas 4.1–4.3, 4.5–4.7 | no parity; new modes and far modes | none, since 0 is never new and never far | – | yes |
| 22 | Lemma 4.4(b), l. 641–651 | radius $`2Q𝔲_j`$, point $`2J_j`$, $`y_j+y_{-j}`$ | $`\lvert I_0-J_0\rvert<Q𝔲_0`$, point $`J_0`$, one letter $`y_0`$ | yes, l. 61 | yes |
| 23 | (4.10), (4.11), l. 683–691 | $`\langle j'\rangle\ge\langle j\rangle/r`$ | $`j'=0`$ is allowed in (4.10), with $`\langle0\rangle=1`$; in (4.11) $`h`$ is far, so $`h\ne0`$, and momentum gives $`j'\ne0`$ | yes, l. 61 | yes |
| 24 | §5.2, (5.4)–(5.6), l. 755–777 | $`a_j=A\lvert j\rvert^{-M}`$, $`𝒜_n`$, $`𝒜_n'`$, $`\Lambda_n^{\rm c}`$, units | $`a_0=A`$; $`0\in\Lambda_n^{\rm c}`$ for all $`n`$; $`𝒜_0=\emptyset`$; $`0\in𝒜_n`$ for $`n\ge1`$ | yes, l. 53, 63, 69 | yes: $`A\ge2^{-0.99m_0-3}\ge2^{-(1.01+g)m_0}`$ |
| 25 | $`𝒱`$, boxes, (5.7), l. 783–789 | $`j\ge1`$, $`A^{1/2}/j`$ | factor $`(a_0^-,a_0^+)`$ | yes, l. 63 | yes |
| 26 | given point, l. 793–797 | $`J_j=\frac12v_{\lvert j\rvert}`$, $`\theta_j=\vartheta_j+\frac\pi2`$, $`\theta_{-j}=\theta_j+\pi`$ | $`J_0=v_0`$, $`\theta_{\pm j}=\vartheta_j`$ | yes, l. 63 | yes |
| 27 | (5.8), l. 799–803 | $`\lvert2J_j-v_j\rvert\le\frac1{20}v_j`$, $`\sum2J_j=𝗆`$ | $`\lvert J_0-v_0\rvert\le\frac1{20}v_0`$, $`J_0+\sum_{j\ge1}2J_j=𝗆`$ | yes, l. 63 | yes |
| 28 | Lemmas 5.1–5.3, l. 805–838 | (4.10) with $`j'`$ close; modes $`\pm i`$, $`i\ge1`$ | $`j'=0`$, $`w'=1`$ | yes, l. 61 | yes |
| 29 | $`H_0`$, l. 842 | restriction to $`u_0=0`$, $`\lvert n\rvert\le N`$ | $`u_0`$ is kept | yes, l. 63 | yes |
| 30 | first replacement, l. 846 | $`X^\lambda=\pm\prod(\frac12I_j)^{t_j}`$ | $`I_0^{t_0}\prod_{j\ge1}(\frac12I_j)^{t_j}`$ | yes, l. 63 | yes |
| 31 | second replacement, l. 848 | $`i\in S_l`$ | none, since $`i\ge1`$ | – | yes |
| 32 | mirrored pairs, l. 854 | $`-\frac12I_j`$ | $`+\frac12I_j`$; none for the mode 0; its pair is $`I_0`$ | yes, l. 63 | yes; the sign is never used for a cancellation |
| 33 | quartic term of $`h_0`$, l. 854 | $`-\frac14\beta\sum_{j\ge1}I_j^2`$ | (N.4) | yes | yes, exact check |
| 34 | Lemma 5.4(a), (b), l. 862–872 | pairs of modes $`i\ne j`$, $`i,j\ge1`$ | $`i=0`$ or $`j=0`$ | yes, l. 67 | yes |
| 35 | Lemma 5.4(c), l. 868, 874 | quadruples (3.17) | only $`a\ge1`$ | yes, l. 53 | yes |
| 36 | amplitudes, (5.12), (5.13), l. 876–882 | $`C_\alpha a_j^{1/2}`$, $`i\ge1`$ | $`C_\alpha A^{1/2}`$ for the mode 0 | rule | yes |
| 37 | Lemma 5.5, l. 884–890 | $`-\frac12\beta\delta_{ij}`$ | $`-\frac12\beta(1+\delta_{i0})\delta_{ij}`$ | yes, l. 67 | yes |
| 38 | (5.11), l. 856–860 | $`\lvert X_{\pm i}\rvert=(\frac12\lvert I_i\rvert)^{1/2}`$, four pairs | $`\lvert X_0\rvert=\lvert I_0\rvert^{1/2}`$, one pair | **no** (finding 4) | trivial |
| 39 | Lemma 5.6(a)–(c), l. 896–930 | $`\lvert\kappa\rvert=2\Rightarrow D\ne0`$; close modes of $`\mathrm{supp}\,\kappa`$ are not in $`𝒜_{n-1}`$ | $`D=\pm(i^2-j^2)\ne0`$ also for $`j=0`$; quadruples with $`a=0`$ occur in (b) for $`n=1`$ | yes, l. 67 | yes: $`\alpha(0)\lesssim2^{-0.495m_0}`$ |
| 40 | Lemma 5.6(d), l. 902, 932–938 | mirrored pairs $`\to-\frac12s_i`$ | $`+\frac12s_i`$ | yes, l. 63 | yes |
| 41 | neutral, weak, strong, l. 946; $`\langle\!\langle G\rangle\!\rangle`$, l. 948 | $`\lvert\kappa\rvert=4`$, $`D=0`$ is a quadruple | also $`a=0`$ | yes, l. 53, 67 | yes |
| 42 | $`(𝒮_n)`$: (6.1)–(6.3), l. 950–972 | $`1\le h\le N`$, $`h^{-2}`$, $`I_h=2J_h`$ | $`h\ge0`$, $`\langle h\rangle^{-2}`$, $`I_0=J_0`$ | yes, l. 47, 63 | yes |
| 43 | Lemma 6.2, (6.7), l. 988–1002 | $`\lvert I_j-2J_j\rvert\le𝔲_j`$ | $`\lvert I_0-J_0\rvert\le𝔲_0`$, $`\lvert y_0\rvert\le\frac54`$ | yes, l. 69 | yes |
| 44 | Lemma 6.3, (6.8), (6.9), l. 1008–1030 | $`y_j=(I_j-2J_j)/(2𝔲_j)`$, $`\delta_{ij}`$ | $`\lvert y_0\rvert\le\frac32<e^{1/2}`$; $`(1+\delta_{i0})\delta_{ij}`$ | yes, l. 67, 69 | yes |
| 45 | $`𝗐_n`$, (6.10), Lemma 6.4, l. 1034–1060 | minimum over $`j\ge1`$; $`1/j\le1/𝗐_n`$ on $`\mathrm{supp}\,\kappa`$ | for $`n=0`$ $`\langle0\rangle=1=𝗐_0`$; for $`n\ge1`$ $`0\in𝒜_n`$; $`d_{i0}=i`$ in (b) | yes, l. 69 | yes |
| 46 | Lemma 6.5, l. 1062–1088 | modes $`1\le l<a`$; $`k'_{-l}=-k'_l`$, $`\sum_{l\ge1}lk'_l=0`$ | two more terms from (N.3); $`k'_0=0`$ | yes, l. 53, 59, 69 | yes; see 6.5 |
| 47 | (6.12), l. 1090–1094 | $`h_n`$ depends on $`\lvert u_j\rvert^2+\lvert u_{-j}\rvert^2`$ | $`\partial_{\bar u_0}h_n=(\partial_0h_n)u_0`$ | rule | yes |
| 48 | §6.5, l. 1102 | points of $`D_\sigma`$ belong to $`𝒫_{Q_n}(v)`$ | $`\lvert I_0-J_0\rvert\le e\,𝔲_0<Q_n𝔲_0`$ | with row 22 | yes |
| 49 | §6.6, l. 1132–1158 | coordinates $`(I_h,\theta_h)_{h\ge1}`$, $`I_h=2J_h`$, factor $`\frac12`$ for $`\partial_{I_l}`$ | $`h\ge0`$; no factor $`\frac12`$ for $`l=0`$ | yes, l. 69 | yes |
| 50 | $`𝗐'`$, (7.1), l. 1162–1164 | minimum over $`j\ge1`$ | none | yes, l. 69 | yes |
| 51 | (7.2), l. 1166–1174 | $`-\frac b2(\kappa_i-\kappa_{i'})`$ | $`-\frac b2(\kappa_i^*-\kappa_{i'}^*)`$, $`\kappa_0^*=2\kappa_0`$ | yes, l. 71 | yes; see 6.3 |
| 52 | Lemma 7.1, l. 1176–1208 | $`\rho(j)=j^{1/2}`$, counts of modes | $`\rho(0)=1`$, $`i=0`$ is possible, $`i'\ge1`$ in (1) | yes, l. 73–75 | yes; see 6.6 |
| 53 | Lemma 7.2, l. 1214–1228 | $`i'\ge\max\,\mathrm{supp}\,\kappa`$ | $`i'\ge1`$, main term $`-\frac b2\kappa_i^*`$ | yes, l. 75 | yes |
| 54 | Lemma 8.1, l. 1234–1272 | $`\kappa`$-letters are not active at $`n-1`$; (4): $`h`$ far | $`0\in\,\mathrm{supp}\,\kappa\Rightarrow n=1,n'=0,G=0`$; $`h\ne0`$ | yes, l. 77 | yes |
| 55 | §8.2, Proposition 8.2, Lemma 8.3, l. 1274–1310 | only through Lemmas 6.4, 6.5, 7.1 | none; at $`n=0`$ "strong" means $`D\ne0`$, and Lemma 6.4(c) applies | – | yes |
| 56 | §9, l. 1314 | the angles of $`q_h`$ and $`u_h`$ differ by $`\frac\pi2`$ | no shift | yes, l. 79 | yes |
| 57 | $`𝒪_n`$, Lemma 9.1(a), l. 1332–1346 | $`\lvert y_h\rvert\le0.3`$ | $`\lvert y_0\rvert\le0.6`$ | yes, l. 79 | yes: with the radius $`𝔲_0`$ one needs $`0.6+1<e^{1/2}=1.6487`$ |
| 58 | Lemmas 9.2–9.4, l. 1354–1390 | sums over $`h\ge1`$, $`1/j`$ | $`\langle h\rangle`$ | rule | yes |
| 59 | §9.3, l. 1394–1450 | restriction to $`1\le\lvert n\rvert\le N`$ (l. 1394), "and for $`n=0`$" (l. 1424), $`𝒦_j=\sqrt2\,\mathrm i\,𝒦_{u_j}`$ (l. 1400), $`\varpi=2A^{1/2}`$ (l. 1420) | $`\lvert n\rvert\le N`$; $`𝒦_j=\sqrt2\,𝒦_{u_j}`$, $`𝒦_0=𝒦_{u_0}`$; $`\varpi=3A^{1/2}`$ | yes, l. 47, 79 | yes |
| 60 | §10, (10.1), l. 1458–1466 | (2.1), $`j\ge1`$, $`\varpi`$ | $`j\ge0`$, (N.2), $`\varpi=3A^{1/2}`$ | yes, l. 47, 79 | yes |
| 61 | Lemma 10.1, l. 1470–1494 | $`ℂ^L`$, $`\prod_{j\le Y}`$, $`\lvert u_n\rvert\le(\frac12a_{\lvert n\rvert})^{1/2}<\frac12\varpi\lvert n\rvert^{-M/2}`$ (l. 1476) | $`ℂ^{L+1}`$, $`\prod_{0\le j\le Y}`$, $`\lvert u_0\rvert\le A^{1/2}<\frac12\varpi`$ | yes, l. 47, 79 | yes; this is why $`\varpi=2A^{1/2}`$ had to be changed |
| 62 | §10.2, l. 1498–1510 | $`L_\iota=1+\max\,\mathrm{supp}\,k^{(\iota)}`$ | $`k\inℤ^{\{0,1,\dots\}}`$; $`L_\iota\ge1`$ | yes, l. 47, 75 | yes |
| 63 | §10.3, l. 1514–1546 | $`\sqrt2\sum𝒦_j\sin jx`$, "odd solution", $`𝕋^{ℕ}`$ | $`\sum_{j\ge0}𝒦_je_j`$, even solution | list in N.1 | yes |

The heuristics in §1.3 (l. 94–106) are not used in the proofs. Section 11 of [L]: item 5 see finding 1, item 6 see finding 5, item 7 (regularity in time) holds with the same proof.

### 4.2 Mixed conditions, [L] and D.2 of [D]: places where the set of the modes matters

Notation: $`𝖩=\{1,3,5,\dots\}`$, $`K=K_{n+1}`$.

| Place | What is used for $`ℕ`$ | For $`𝖩`$ | Stated in [N]? | Right? |
|---|---|---|---|---|
| Theorem 1, (1.6) | $`j^2`$, $`1/j`$ | $`\widehat\omega_j=\frac14\widehat\omega'_{2j-1}`$, $`\lambda_j=\frac14w_j^2`$ | yes, l. 26 | yes; the bounds are even 4 times better |
| Sections 2, 3 | – | the flows preserve $`u_n=0`$ for even $`n`$ | yes, l. 28–30 | yes |
| All upper bounds: $`\#\Lambda_n`$, Lemmas 4.4–4.7, (5.4)–(5.7), (5.12), Lemmas 5.4–5.6, 6.2–6.4, $`\Sigma_i`$ | sums over $`ℕ_N`$ | partial sums | yes, l. 30 | yes |
| $`𝗐_n`$, (6.10), Lemmas 6.4(c), 7.1(3), D.1(b), (c) | lower bounds for the minimum over $`ℕ`$ | the minimum over $`𝖩`$ is not smaller | yes, l. 32 | yes |
| (7.1), l. 1162–1164 | $`𝗐-1`$ is active | $`𝗐\ge3`$ is odd, $`𝗐-2\ge\frac13𝗐`$ is active, so $`𝗐'\ge\frac13𝗐\,2^{(0.01m_n-1)/M}\ge4𝗐`$ | yes, l. 32 | yes, as $`2^{(0.01m_n-1)/M}\ge12`$ |
| Lemma 6.5 | the mode $`l=1<a`$ | $`1\in𝖩`$, $`a\ne1`$; such quadruples exist, $`1^2+7^2=5^2+5^2`$ | yes, l. 33 | yes |
| Lemma 7.1(1), l. 1194 | at least $`\frac12𝗐-1\ge15K`$ modes in $`[\frac12𝗐,𝗐)`$ | at least $`\frac14𝗐-1\ge7K`$; at most $`K`$ of them are in $`\mathrm{supp}\,\kappa`$; the sum of all sums is $`\le3K`$ | yes, l. 34 | yes; $`N\ge𝗐`$ also holds |
| Lemma 7.1(2), l. 1198 | $`0.99i`$ modes; $`0.49`$ against $`0.2`$ | exactly at least $`0.495i`$ odd numbers in $`[\frac i{100},i]`$, so $`\ge0.2475\,\kappa_ii`$, against $`0.1\,\kappa_ii`$ | yes, l. 35 (0.24 against 0.1) | yes; $`\sum_{j\in𝖩,j<x}j^{-1/2}\le x^{1/2}`$ by induction |
| Lemma 7.2, $`L_\iota`$, l. 1498, 1510 | $`L_\iota=1+\max\,\mathrm{supp}\,`$ | next number of $`𝖩`$ | yes, l. 36 | yes |
| Lemma 10.1; D.4, D.5 | symplectic maps of $`ℂ^L`$ | of $`ℂ^{𝖩\cap[1,L]}`$, because restrictions of brackets are brackets of restrictions | yes, l. 28 | yes |
| Lemma D.1(d) | $`𝗐_n\le2\cdot2^{\Gamma(y)}`$, gap 3 | $`𝗐_n\le2^{\Gamma(y)}+2\le3\cdot2^{\Gamma(y)}`$, gap 4: $`16\ge12`$ | yes, l. 32 | yes |
| (D.9), Lemmas D.2, D.3 | $`s_{\lvert j+d\rvert}`$ | $`s_l=0`$ for even $`l`$; terms with an even mode $`c`$ vanish | yes, l. 37 | yes |

### 4.3 Neumann conditions, [D]

| Place in [D] | What is used | Change for (N) | Stated in [N]? | Right? |
|---|---|---|---|---|
| D.1: (D.2), (D.3), $`ℋ`$, $`r_0`$, $`\Phi_t`$ | $`j\ge1`$ | $`\bar a_0=A`$, $`\gamma_0`$; the norm is exactly $`\sum_n\langle n\rangle^{2\sigma}\lvert u_n\rvert^2`$ of [P, S] | list in N.1 | yes |
| D.2, Lemma D.1 | $`𝒜_n`$, $`𝗐_n`$ | $`0\in𝒜_n`$ for $`n\ge1`$; minimum over $`j\ge1`$ | yes, l. 69, 81 | yes |
| (D.9), (G1)–(G3), l. 114–124 | $`j\ge1`$, $`d\ne-j`$ | $`j\ge0`$, all $`d\inℤ`$, $`\langle j\rangle`$ | yes, l. 81 | yes; the additional term $`d=-j`$ belongs to the mode 0; it is not needed, because $`c\ne0`$, and it does no harm |
| Lemma D.2, l. 126–128 | $`\eta_j=1`$ if $`\lvert j+d\rvert\in\{0,j\}`$; five exceptional $`j'`$ | $`\eta_j=1`$ only if $`\lvert j+d\rvert=j`$; again $`j'\in\{j,\lvert j+d\rvert,j-d,-j-d,-j-2d\}`$ | yes, l. 81 | yes |
| $`𝔻^{(c)}`$, l. 136 | $`X_{(0,\pm)}=0`$ | $`\lvert X_{(0,\cdot)}\rvert\le c\,a_0^{1/2}`$ | yes, l. 81 | yes |
| Lemma D.3, l. 138–162 | "If $`c=0`$, the term vanishes at odd points"; $`\varpi=2A^{(1-\epsilon)/2}`$ | $`c\ne0`$ for $`\lvert n\rvert\ge1`$ (otherwise all letters of $`\varkappa`$ have the mode 0 and the momentum is $`\pm n\ne0`$); for $`n=0`$ (D.11) is trivial; $`\varpi=3A^{(1-\epsilon)/2}`$ | yes, l. 47, 81 | yes: $`5a_0^{1/2}\le2\varpi`$, $`6a_0^{1/2}\le3\varpi`$ |
| D.4, new forms of Lemmas 5.3, 6.5, (D.13)–(D.15) | $`j\ge1`$ | $`\langle0\rangle=1`$, $`a_0\ge A^{1+\epsilon}`$, 0 is close; (N.3): first term right sign, second one $`\le CA^{-\epsilon}a^{0.1}\bar a_a`$, negligible | yes, l. 63, 69, and rule | yes |
| D.5: $`\rho_N`$, $`ℰ_N`$, $`𝖻_j`$, Lemma D.4 | $`ℂ^N`$, $`n\ne0`$, "monomials with the mode $`0`$ vanish at odd points" (l. 279) | $`ℂ^{N+1}`$; $`ℰ_L=\sum_{\lvert n\rvert\le L}\lvert u_n\rvert^2/\bar a_{\lvert n\rvert}`$; $`\Psi`$ with $`n=0`$ | yes, l. 79, 81 | yes; see Section 8 |
| D.5.2, Lemmas D.5, D.6, D.5.3, D.5.4 | $`1\le\lvert n\rvert\le N`$ | $`\lvert n\rvert\le N`$ | yes, l. 79 | yes |

## 5. Mixed conditions, derivation

*Scaling.* With $`\widetilde u(s,y)=u(4s,2y)`$ we have $`\mathrm i\widetilde u_s=4\mathrm iu_t=-4u_{xx}+4f(\lvert u\rvert^2)u=-\widetilde u_{yy}+4f(\lvert\widetilde u\rvert^2)\widetilde u`$, $`\widetilde u(s,0)=0`$, $`\widetilde u_y(s,\frac\pi2)=2u_x(4s,\pi)=0`$. The even reflection about $`\frac\pi2`$ gives $`\widetilde u(s,\pi)=0`$. As $`\sin j(\pi-y)=(-1)^{j+1}\sin jy`$, exactly the odd $`w`$ occur, and $`\sin((j-\frac12)2y)=\sin((2j-1)y)`$ gives $`q'_{2j-1}(s)=q_j(4s)`$. The coefficients, variances and norms agree, because $`w_j=2j-1`$. $`4f'(0)\ne0`$.

*Frequencies.* $`\widehat\omega_j=\frac14\widehat\omega'_{w_j}`$, so $`\lvert\widehat\omega_j-\lambda_j-\omega_*\rvert\le A^{1/25}/(2w_j)`$, $`\lvert\omega_*\rvert\le\frac14A^{1/4}`$. Rational independence is not changed by the factor $`\frac14`$.

*Invariance.* Let $`\lambda`$ satisfy (2.5). $`\sum_nn\,k_n=0`$ means that the number of the letters with an odd mode is even; $`\sum_nk_n=0`$ means that $`\lvert\lambda\rvert`$ is even. So the number of the letters with an even mode is even, and for even $`n`$ every monomial of $`\partial_{\bar u_n}X^\lambda`$ contains a letter with an even mode. This is true for *every* Hamiltonian with (2.5), so for all generating functions of [L]. In a bracket the terms $`\partial_{u_n}G\,\partial_{\bar u_n}F`$ with even $`n`$ vanish on the subspace; so the restricted flows are the Hamiltonian flows of the restrictions. This is needed for the volume in Lemma 10.1, D.4 and D.5.

*Important.* Theorem 1 of [L] cannot be quoted for data with $`q'_w=0`$ for even $`w`$ (they form a null set). [N] does not do this; it repeats the proof in the subspace, which is correct. The list of the places is Table 4.2.

## 6. Neumann conditions

### 6.1 (N.2)–(N.4) by hand

*(N.2).* $`q_0+\sum_{j\ge1}\sqrt2q_j\cos jx=q_0+\sum_{j\ge1}\frac{q_j}{\sqrt2}(e^{\mathrm ijx}+e^{-\mathrm ijx})`$. *(2.4):* for $`j\ge1`$ $`\partial_{\bar q_j}F_{\rm even}=\frac1{\sqrt2}(\partial_{\bar u_j}F+\partial_{\bar u_{-j}}F)=\sqrt2\,\partial_{\bar u_j}F`$, so $`\mathrm i\dot q_j=\sqrt2\,\mathrm i\dot u_j=\partial_{\bar q_j}F_{\rm even}`$; for $`j=0`$ it is trivial.

*(N.4).* $`\sum_n\lvert u_n\rvert^4=I_0^2+\sum_{j\ge1}2(\frac12I_j)^2=I_0^2+\frac12\sum_{j\ge1}I_j^2`$; multiply by $`-\frac12\beta`$.

*(N.3).* In $`-\frac12\hat b^2\sum_{a\ne h}\lvert u_a\rvert^4\lvert u_h\rvert^2(a-h)^{-2}`$ put $`\lvert u_0\rvert^2=I_0`$, $`\lvert u_{\pm j}\rvert^2=\frac12I_j`$:

* $`a=0`$, $`h=\pm j`$: $`-\frac12\hat b^2\cdot2\cdot I_0^2\cdot\frac12I_j\,j^{-2}=-\frac12\hat b^2I_0^2I_jj^{-2}`$;
* $`h=0`$, $`a=\pm j`$: $`-\frac12\hat b^2\cdot2\cdot\frac14I_j^2\cdot I_0\,j^{-2}=-\frac14\hat b^2I_0I_j^2j^{-2}`$;
* $`a,h\ne0`$: the coefficients $`-\frac18`$ and $`-\frac1{32}`$ of (3.19);
* $`\hat b_6\sum_a\lvert u_a\rvert^6`$ gives $`\hat b_6I_0^3+\frac14\hat b_6\sum_{j\ge1}I_j^3`$.

### 6.2 (N.3), (N.4) by computer algebra

`ca_normalform.py`, exact rational arithmetic, all external modes $`\le6`$, all intermediate modes. Route 1 uses only the overlap integrals of $`1,\sqrt2\cos jx`$ and the second order normal form in the variables $`q_j`$. Route 2 enumerates the monomials on the circle. Results: (N.4) is confirmed; (3.19) for odd points and (3.19)+(N.3) for even points are confirmed; both routes agree in every coefficient. The terms with $`\kappa=0`$, $`k\ne0`$ of degree 6 come only from $`f_2`$: $`3f_2I_aI_lI_{a+l}`$ $`(a<l)`$ and $`\frac34f_2I_a^2I_{2a}`$ at even points, with the opposite sign at odd points; none contains the mode 0.

### 6.3 Nondegeneracy, also for $`j=0`$

The matrix of the second derivatives of the quartic part, with $`m`$ as an independent parameter, is $`-\frac12\beta\,\mathrm{diag}(2,1,1,\dots)`$. The mode 0 has *twice* the modulation of the others. In Lemma 7.1 this enters through $`-\frac b2(\kappa_i^*-\kappa_{i'}^*)`$, $`\kappa_0^*=2\kappa_0`$. It cannot vanish for all pairs: $`\kappa_j=2\kappa_0`$ for all $`j\ge1`$ and $`\sum\kappa_j=0`$ give $`\kappa=0`$. With the mass term the matrix is $`2b\,𝟏𝟏^T-\frac b2\mathrm{diag}(2,1,\dots,1)`$; for the modes $`0,\dots,N`$ its determinant contains the factor $`1-4(N+\frac12)=-(1+4N)\ne0`$.

### 6.4 Resonances with $`k_0`$

* $`\lvert\kappa\rvert=2`$: $`D=\pm(i^2-j^2)\ne0`$, also for $`j=0`$.
* $`\lvert\kappa\rvert=4`$, $`D=0`$: quadruples, now also with $`a=0`$, e.g. $`0^2+5^2=3^2+4^2`$. They are weak only at $`n=0`$, where $`\kappa\cdot z`$ is not used (Lemma 5.6(b)); for $`n\ge1`$ they contain an active mode.
* $`D`$ does not see $`\kappa_0`$, so there are more resonances, e.g. $`\kappa=𝐞_2-4𝐞_1+3𝐞_0`$. Its divisor is $`-b(3I_0-2I_1+\frac12I_2)+O(A^2)`$ and vanishes on a surface inside the support of the data. This is no defect: such indices also exist for Dirichlet conditions, they are strong for $`n\ge1`$, and Lemma 7.1 bounds the measure.
* *Momentum.* $`\sum nk_n=0`$ is used only for Hamiltonians on the circle. At even points only the parity of $`\sum_jj\kappa_j`$ remains, as at odd points; no step uses more. The change $`n\to-n`$ changes the sign of the mirrored pairs; no step uses this sign for a cancellation (only absolute values in Lemmas 5.4–5.6, 6.2, 6.5(2)–(4)).

### 6.5 The critical lemma: Lemma 6.5 at even points

Let $`n\ge n_2\ge1`$, $`\kappa`$ a quadruple with $`\mathrm{supp}\,\kappa\cap𝒜_n=\emptyset`$. As $`0,1\in𝒜_n`$, $`a\ge2`$ (in fact $`a\ge2^{1.08m_0/M}`$), so $`\kappa_0=0`$. From (N.3)

```math
\sum_j\kappa_j\partial_{I_j}(\text{N.3})=-\tfrac12\hat b^2I_0^2\,\kappa\cdot z-\tfrac12\hat b^2I_0\sum_j\kappa_jI_jj^{-2}.
```

The first number has the sign of the main term. *This sign is essential*, because $`I_0^2`$ has the same size as $`I_1^2`$; it is confirmed by 6.1, 6.2 and Section 7. The second number is $`\le CAa_a`$, hence negligible. (2) If a mirrored pair of a mode $`j\ge a`$ is removed, the momentum of $`\lambda'`$ is $`\pm2j\ne0`$; so $`\lambda'`$ contains a mode $`l\ge2a/r`$, $`l\ge1`$, and twice because of $`\kappa(\lambda')=0`$. (3) $`k'_0=\kappa_0(\lambda')=0`$ and $`\sum_{l\ge1}lk'_l=0`$, so $`\lvert k'\rvert\ge6`$, $`r\ge8`$. (4) and the parts $`e_{n'}`$ as in [L]. So the lower bound $`\frac{b^2}{25}A^2\kappa\cdot z`$ holds.

### 6.6 Lemma 7.1 at even points

*(1)* $`𝗐\ge32K`$. If $`i=0`$ is the maximal mode, then $`\Sigma_0\le\sum_{j\ge1}\lvert\kappa_j\rvert/j\le\lvert\kappa_0\rvert\sum_jj^{-3/2}+1`$. The mode $`j=0`$ contributes at most $`\lvert\kappa_0\rvert/i\le\lvert\kappa_i\rvert\rho(i)/i`$ to $`\Sigma_i`$ for $`i\ge1`$, and similarly to $`\Sigma_{i'}`$. $`i'\ge\frac12𝗐\ge1`$, $`\kappa_{i'}=0`$, main term $`-\frac b2\kappa_i^*`$, $`\lvert\kappa_i^*\rvert\ge\lvert\kappa_i\rvert`$.

*(2)* All modes active. If there were no $`i'`$ as claimed, all $`\kappa_j`$ with $`\langle j\rangle\ge\frac1{100}\langle i\rangle`$ would have the sign of $`\kappa_i`$. For $`i\le100`$ these are all modes, a contradiction to $`\sum\kappa_j=0`$. For $`i>100`$ $`\sum_{j\ge i/100}\kappa_j\ge0.49\kappa_ii`$, while the other modes give at most $`0.2\kappa_ii+\kappa_ii^{1/2}\le0.3\kappa_ii`$. In both cases of the alternative $`\lvert\kappa_i^*-\kappa_{i'}^*\rvert\ge\frac12\lvert\kappa_i\rvert`$ and $`\ge\lvert\kappa_{i'}\rvert`$.

*(3)* One derivative, main term $`-\frac b2\kappa_i^*`$. The measure is estimated as in [L], since $`0\in𝒜_n'`$.

## 7. Second derivations of the frequency modulation (Neumann)

**A. Overlap integrals.** With $`G_{ijkl}=\frac1\pi\int_0^\pi e_ie_je_ke_l`$: $`G_{0000}=1`$, $`G_{jjjj}=\frac32`$, $`G_{iijj}=1`$ $`(i\ne j`$, also $`i=0)`$. The angular mean of $`\frac b2\sum G\,q_iq_j\bar q_k\bar q_l`$ is $`\frac b2\bigl(\sum_iG_{iiii}I_i^2+2\sum_{i\ne j}I_iI_j\bigr)=bm^2-\frac b2I_0^2-\frac b4\sum_{j\ge1}I_j^2`$. This is (N.4).

**B. Second order perturbation theory in the $`q_j`$.** In the conventions of [L, 2.2] ($`k_n=\#(n,-)-\#(n,+)`$, $`D=\sum n^2k_n`$, $`\{𝒩,Z\}=-\mathrm iDZ`$) a term $`c(Z+\bar Z)`$ contributes $`\frac{\mathrm ic^2}D\{Z,\bar Z\}`$ to the terms with $`k=0`$.

* $`Z=q_0^2\bar q_j^2`$, $`c=\frac b2`$, $`D=2j^2`$: $`\frac{b^2}{2j^2}(I_0I_j^2-I_0^2I_j)`$;
* $`Z=q_j^2\bar q_0\bar q_{2j}`$, $`c=\frac b{\sqrt2}`$, $`D=2j^2`$: $`-\frac{b^2}{4j^2}I_0I_j^2`$ and $`+\frac{b^2}{j^2}I_0I_jI_{2j}`$;
* $`Z=\lvert q_j\rvert^2q_0\bar q_{2j}`$, $`c=\sqrt2b`$, $`D=4j^2`$: $`-\frac{b^2}{2j^2}I_0I_j^2`$.

Sum: $`-\frac{b^2}{2j^2}I_0^2I_j-\frac{b^2}{4j^2}I_0I_j^2`$, which is (N.3). Control: the term $`I_0I_jI_{2j}`$ must cancel (Lemma 3.12). The three monomials with the letters $`0,j,2j,3j`$, $`c=\sqrt2b`$, $`D=12j^2,6j^2,4j^2`$, give $`-(\frac16+\frac13+\frac12)\frac{b^2}{j^2}`$, and this cancels the $`+\frac{b^2}{j^2}`$ above.

**C. Exact frequencies at the constant solution.** For $`u=\sqrt{I_0}\,e^{-\mathrm if(I_0)t}(1+w)`$ the linearized equation is $`\mathrm iw_t=-w_{xx}+c(w+\bar w)`$, $`c=I_0f'(I_0)`$. So without any normal form

```math
\omega_0=f(I_0),\qquad\omega_j=f(I_0)+\sqrt{j^4+2cj^2}=f(I_0)+j^2+c-\frac{c^2}{2j^2}+O\Bigl(\frac{c^3}{j^4}\Bigr)\quad(j\ge1).
```

For $`f(y)=by`$ this is $`\omega_0=2bm-bI_0`$, which confirms $`-\frac12bI_0^2`$ in (N.4) (with $`-\frac14bI_0^2`$ one would get $`\frac32bI_0`$), and $`\omega_j=j^2+2bm-\frac12b^2I_0^2j^{-2}+\dots`$, which confirms the first term of (N.3). Moreover $`G(t)=\sqrt{t^2+2ct}`$ has $`G''=-c^2(t^2+2ct)^{-3/2}<0`$; by Lemma 3.11(a) $`\kappa\cdot\omega<0`$ for *every* quadruple with $`a\ge1`$, $`\kappa\cdot\omega=-\frac12c^2\,\kappa\cdot z\,(1+O(c))`$. For $`a=0`$ one gets $`\kappa\cdot\omega=-c+O(c^2)`$. So the mode 0 alone gives the lower bound of Lemma 6.5, for all $`f`$ and both signs of $`b`$.

## 8. Theorem D2

*The measure.* For (N) $`\rho_A`$ has the additional factor with the variance $`\bar a_0=A`$, $`ℰ_L=\lvert q_0\rvert^2/\bar a_0+\sum_{j\ge1}\lvert q_j\rvert^2/\bar a_j=\sum_{\lvert n\rvert\le L}\lvert u_n\rvert^2/\bar a_{\lvert n\rvert}`$ at even points, so $`\{ℰ_L,X^\lambda\}=-\mathrm i\Psi(\lambda)X^\lambda`$ with $`\Psi=\sum_{n\inℤ}k_n/\bar a_{\lvert n\rvert}`$. For (DN) everything is restricted to $`𝖩`$.

*The cancellation (D.19).* I checked [P, Section 3] and [S, Section S.5]: there $`w_i=\langle n_i\rangle\ge1`$, all modes of the circle are admitted, and only (2.5), $`\lvert D\rvert\ge1`$, and the bound (S.15) are used. (S.15) holds for the mode 0: $`\lvert X_{(0,\pm)}\rvert\le6\,𝖻_0^{1/2}=6A^{(1-\epsilon)/2}`$. The dangerous monomials with the mode 0:

* $`u_0^2\bar u_a\bar u_{-a}`$: there is no cancellation in $`\Psi`$, but $`D=2a^2`$; the term is $`\lesssim A^{1-2\epsilon}a^{-1.9}`$, summable.
* $`u_0u_a\bar u_c\bar u_d`$, $`a=c+d`$: $`D=-2cd`$; if $`d\ll a`$, $`\Psi`$ contains $`\frac1{\bar a_c}-\frac1{\bar a_a}`$ with $`a-c=d`$, and $`D`$ contains the factor $`d`$.
* If the two largest modes have opposite signs in $`k`$ and the divisor contains only their difference $`\sigma`$, then $`\sigma\ne0`$, since otherwise they are a conjugate pair.

So (D.19) holds with the mode 0. *Numerical control* (`num_D19.c`): for $`M=8,20,60`$ and $`w=128,256,512`$ the part of degree 4 of (D.19) with largest mode $`w`$ decreases about like $`w^{-1.9}`$, and so does its part with the mode 0. Without the cancellation it would decrease only about like $`w^{-0.9}`$, which is not summable.

*Other points.* $`\Lambda_L`$ and $`\Psi_t^N`$ act on $`ℂ^{L+1}`$, $`ℂ^{N+1}`$ (respectively $`ℂ^{𝖩\cap[1,L]}`$) and preserve the volume. $`𝐏(\lvert\gamma_0\rvert^2>A^{-\epsilon})=e^{-A^{-\epsilon}}`$. $`r_0`$ exists, because the $`H^1`$-norm for (N) is the norm $`\sum\langle n\rangle^2\lvert u_n\rvert^2`$ of [P, 4.1], and for (DN) it is the Dirichlet norm of $`\widetilde u`$. Theorem D2(a)–(d) follow for both boundary conditions.

## 9. Numerical tests (evidence, not proof)

The programs and their outputs are in `checks/nls-interval-addenda-audit-3`.

1. **Linearization at the even standing wave $`\sqrt2\,q_1\cos x+\dots`$** (`num_linearization.py`; $`b=\pm1`$, $`f_2=0,1`$; $`I_1=0.02,0.01,0.005`$). For $`b=1`$, $`f_2=0`$, $`I_1=0.005`$ the numbers $`(\omega_j-j^2-2bI_1)/I_1^2`$, measured / predicted by (3.19)+(N.3): $`j=0`$: $`-0.24969/-0.25`$; $`j=2`$: $`-0.13875/-0.13889`$; $`j=3`$: $`-0.03909/-0.03906`$; $`j=5`$: $`-0.01130/-0.01128`$. Quadruples: $`(2,11;5,10)`$: $`-0.12699/-0.12715`$; $`(3,11;7,9)`$: $`-0.03257/-0.03255`$; $`(0,5;3,4)`$: $`-0.20299/-0.20333`$. The differences are proportional to $`I_1`$.
2. **Time integration of the even system** (`num_time.c`, `num_time.py`; splitting of order 8, 24 modes; modes $`0,\dots,5`$ excited with $`I_j=\varepsilon c_j`$, two generic vectors $`c`$; $`b=\pm1`$, $`f_2=0,\pm0.05`$; $`\varepsilon=0.02,0.01,0.005`$). $`(\omega_j-\omega_j^{\rm pred})/\varepsilon^3`$ is at most $`2.9`$ in absolute value and nearly independent of $`\varepsilon`$, for $`j=0,\dots,5`$. For $`(0,5;3,4)`$, $`\varepsilon=0.01`$, $`b=1`$, $`f_2=0`$: measured $`-0.00820394`$, predicted $`-0.00820493`$; with $`-\frac14\beta I_0^2`$ in (N.4) the prediction would be $`-0.0032`$.
3. **Mixed conditions** (`num_time_dn.c`, `num_time_dn.py`; six modes): the frequencies agree with the Dirichlet normal form for $`4f`$ on $`w=1,3,\dots,11`$, divided by 4, up to $`0.2\,\varepsilon^3`$.
4. **Exact small checks** (`check_small.py`, `num_lemma71.py`): Lemma 3.2(a) with the mode 0 (all modes $`\le60`$); samples for Lemma 3.2(b); $`\lvert\kappa\rvert=2\Rightarrow D\ne0`$; the parity statement of N.2 (all monomials of degree $`\le6`$, modes $`\le4`$); the sign of $`\kappa\cdot\omega`$ at the constant solution for all 22391 quadruples with $`1\le a`$, $`b\le300`$, $`c=\pm\frac1{10},\pm\frac1{100}`$; the counts in Lemma 7.1(2) for $`100<i\le10^6`$ (margin $`0.295\,i`$ for (N), $`0.147\,i`$ for (DN)). No violation.

## 10. What exactly is claimed; a complete text of Theorem N1

*Answer.* The claim is precise, but only by reference. The function spaces are fixed by the norm with $`w_j`$; the compatibility conditions are stated for $`C^\infty`$ only (finding 3); the numerical constants are those of [L] and [D], and only $`A_0,A_1,A_2`$ (and $`r_0`$ in the definition of $`ℬ`$) change. That $`f(y)=by`$ is integrable is *not* said in [N] (finding 1). I checked that the following text is what N.2 and N.3 prove.

> **Theorem N1.** Let $`f`$ be as in (1.1), and consider $`\mathrm iu_t=-u_{xx}+f(\lvert u\rvert^2)u`$ on $`(0,\pi)`$ with the boundary conditions (N) or (DN), with $`e_j,\lambda_j,w_j`$ as in (N.1). Let $`𝖨=\{0,1,2,\dots\}`$ in the case (N), $`𝖨=\{1,2,\dots\}`$ in the case (DN), and $`H^\sigma=\{u=\sum_{j\in𝖨}q_je_j:\ \lVert u\rVert_{H^\sigma}^2=\sum_{j\in𝖨}w_j^{2\sigma}\lvert q_j\rvert^2<\infty\}`$.
>
> **(I)** Let $`M\ge M_0=10^{15}`$. There is $`A_0=A_0(f,M)>0`$ such that for $`0<A\le A_0`$ the following is true with probability at least $`1-A^{1/1000}`$ for $`u(0)=\sum_{j\in𝖨}(Aw_j^{-M})^{1/2}\zeta_je_j`$, where the $`\zeta_j`$ are independent and uniformly distributed (with respect to the area) on $`\frac12\le\lvert\zeta\rvert^2\le1`$.
>
> (a) There are $`\widehat\omega\inℝ^{𝖨}`$ with $`k\cdot\widehat\omega\ne0`$ for all $`k\inℤ^{𝖨}\setminus\{0\}`$ with finite support, $`𝗑\in𝕋^{𝖨}`$, and an injective map $`𝒦:𝕋^{𝖨}\to\bigcap_{\sigma<(M-1)/2}H^\sigma`$, continuous into every $`H^\sigma`$, $`\sigma<\frac{M-1}2`$, such that $`t\mapsto𝒦(\theta+t\widehat\omega)`$, $`t\inℝ`$, is a solution for every $`\theta\in𝕋^{𝖨}`$, and $`𝒦(𝗑)=u(0)`$. The solution $`u(t)=𝒦(𝗑+t\widehat\omega)`$ is almost periodic with values in $`H^\sigma`$, and its orbit is dense in the compact set $`𝒦(𝕋^{𝖨})`$.
>
> (b) For all $`j\in𝖨`$, $`\theta\in𝕋^{𝖨}`$: $`\bigl\lvert\lvert𝒦_j(\theta)\rvert^2-\lvert q_j(0)\rvert^2\bigr\rvert\le5A^{1/2}\lvert q_j(0)\rvert^2`$, and $`𝒦_j(\theta)=v_j^{1/2}e^{-\mathrm i\theta_j}(1+g_j(\theta))`$ with $`v_j>0`$ and continuous $`g_j`$, $`\lvert g_j\rvert\le A^{1/2}`$.
>
> (c) There is $`\omega_*\inℝ`$, $`\lvert\omega_*\rvert\le A^{1/4}`$, with $`\lvert\widehat\omega_j-\lambda_j-\omega_*\rvert\le2A^{1/25}/w_j`$ for all $`j\in𝖨`$.
>
> For almost all $`(\zeta_j)`$ (a)–(c) are true for all $`A=2^{-l}`$, $`l\ge l_0((\zeta_j))`$.
>
> **(II)** Let $`C_*\ge M_0`$, $`0\le\alpha_*<1`$. There is $`A_1=A_1(f,C_*,\alpha_*)>0`$ with the following property. Let $`ℒ:[0,\infty)\to[0,\infty)`$ be convex, $`ℒ(0)=0`$, $`M_0\leℒ'(t)\le C_*(1+t)^{\alpha_*}`$ for almost all $`t`$, $`M_\infty=\lim_{t\to\infty}ℒ'(t)\in[M_0,\infty]`$, $`ℋ=\bigcap_{\sigma<(M_\infty-1)/2}H^\sigma`$, $`0<A\le A_1`$, $`\bar a_j=A\exp(-ℒ(\log w_j))`$. Then (a)–(c), with $`M_\infty`$ in place of $`M`$, are true with probability at least $`1-A^{1/1000}`$ for $`u(0)=\sum_{j\in𝖨}\bar a_j^{1/2}\zeta_je_j`$ with $`\zeta_j`$ as in (I), and with probability at least $`1-A^{10^{-6}}`$ for $`u(0)=\sum_{j\in𝖨}\bar a_j^{1/2}\gamma_je_j`$ with independent standard complex Gaussian $`\gamma_j`$. In the second case, for fixed $`ℒ`$ and almost all $`(\gamma_j)`$, they are true for all $`A=2^{-l}`$, $`l\ge l_0((\gamma_j))`$.
>
> **(III)** Let $`ℒ,\bar a_j,ℋ`$ be as in (II), and let $`\rho_A`$ be the distribution of $`\sum_{j\in𝖨}\bar a_j^{1/2}\gamma_je_j`$. Let $`r_0(f)`$, $`ℬ`$, $`𝒳`$, $`\Phi_t`$ be defined as in [D, Section D.1], for the present equation, boundary conditions and $`H^1`$-norm. There is $`A_2=A_2(f,C_*,\alpha_*)>0`$ such that for $`0<A\le A_2`$ there is a Borel probability measure $`\mu_A`$ on $`ℋ`$ with: (a) $`\mu_A(𝒳)=1`$, $`(\Phi_t)_*\mu_A=\mu_A`$ for all $`t\inℝ`$; (b) $`\mu_A=h_A\rho_A`$, $`0\le h_A\le1+A^{10^{-7}}`$, $`\sup_B\lvert\mu_A(B)-\rho_A(B)\rvert\le A^{10^{-7}}`$; (c) $`\mu_A`$ can be chosen such that in addition $`\mu_A`$-almost every $`\varphi`$ lies on a torus $`𝒦(𝕋^{𝖨})`$ as in (II), and then the ergodic components of $`\mu_A`$ are the images of the Haar measure of $`𝕋^{𝖨}`$ under these maps; (d) $`\sup_{t\inℝ}\sup_B\lvert\rho_A(\{\varphi\inℬ:\Phi_t\varphi\in B\})-\rho_A(B)\rvert\le A^{10^{-7}}`$.
>
> If $`M_\infty=\infty`$, $`ℋ`$ is the space of the $`u\in C^\infty([0,\pi])`$ with $`\partial_x^{2k+1}u(0)=\partial_x^{2k+1}u(\pi)=0`$ in the case (N), and $`\partial_x^{2k}u(0)=\partial_x^{2k+1}u(\pi)=0`$ in the case (DN), for all $`k\ge0`$.

*Order of the constants.* $`M_0,q,\mu,g,s,\epsilon`$ are absolute; $`A_0,A_1,A_2`$ depend on $`f`$ (for (DN) on $`4f`$) and on $`M`$, respectively $`C_*,\alpha_*`$, but not on $`ℒ`$, $`N`$, the data, or the sequence $`(s_j)`$. $`\varpi=3A^{1/2}`$ is chosen after $`c'(f,M')`$ of Lemma 3.10. I found no constant which is used before it is chosen.

## 11. The statements of [D] and [N] for a general reader

* **D.0:** correct, including "$`\le1+o(1)`$" (for $`A\to0`$).
* **D.1:** $`H^\sigma`$, $`C^\infty_{\rm odd}`$, $`r_0`$, $`𝒳`$ open, $`\Phi_t`$ homeomorphisms, $`\Phi_t(𝒳\cap H^\sigma)=𝒳\cap H^\sigma`$, and $`\sum j^{2\sigma}\bar a_j<\infty`$ for $`\sigma<\frac{M_\infty-1}2`$ are correct. The example $`\bar a_j=Aj^{-M_0-\log\log\log(j+16)}`$ satisfies the assumptions: with $`\ell=\log(e^t+16)\ge t`$, $`p=e^t/(e^t+16)`$ and $`ℒ(t)=t(M_0+\log\log\ell)`$ one finds $`ℒ''\ge\frac p{\ell\log\ell}\bigl(1-\frac1{\log\ell}\bigr)>0`$, because $`\log\ell\ge\log\log17>1`$; and $`M_0\leℒ'\le M_0+1+\log\log\ell`$.
* **Theorem D1:** correct and complete. The probabilities follow from $`A^{0.0015}`$, respectively $`A^{\epsilon/2}+A^{0.0015}\le A^{10^{-6}}`$. The factor $`1+3A^{1/2}`$ for the norms follows from (b), relative to the initial norm. The good event is measurable for the completion of the measure (analytic set).
* **Theorem D2:** correct and complete. The densities in the proof are $`1+4A^{\epsilon/2}`$, and $`1+3A^{10^{-6}}`$ after the restriction to the tori; both are $`\le1+A^{10^{-7}}`$ for small $`A`$.
* **Comments 1–3:** correct. In comment 1 "for different $`A`$" uses the law of large numbers for $`\lvert q_j\rvert^2/\bar a_j`$.
* **D.6:** item 1 is correct. Item 2 needs the author's correction 1, which I confirm: $`\varkappa_0`$ and all $`(\Phi_t)_*\varkappa_0`$ are carried by the orbits which meet $`\Lambda(D^{(\sqrt2)})`$; there $`\lVert\cdot\rVert_{H^1}<\frac12r_0`$, so $`h_A=0`$ almost everywhere on $`\{\frac12r_0<\lVert\varphi\rVert_{H^1}<r_0\}`$, which has a positive Gaussian measure. "It is not ergodic" is right. The two papers cited there (arXiv:1506.03672, arXiv:1508.00824) have the content which is attributed to them (title and abstract checked online).
* **N.1:** the two summary sentences after Theorem N1 are correct. So is the reduction of $`u_x(t,0)=u(t,\pi)=0`$ by $`x\mapsto\pi-x`$, and the description of the $`C^\infty`$-space.
* **N.4:** correct. For the conditions $`u_x=\alpha u`$, $`u_x=\beta u`$ the text claims only that the method does not apply. Antiperiodic functions have $`u_n=0`$ for even $`n`$, and the text does not claim a theorem for them.

I found no sentence which is stronger than what is proved, apart from the one in D.6 which the author has already corrected.

## 12. Attempts to break the statements

* *Quadruples with the mode 0* in the monomial $`\lvert q_1\rvert^2q_0q_5\bar q_3\bar q_4`$ (it occurs for $`f_2\ne0`$): the divisor is about $`-bI_0`$, not small in comparison with the term. No obstruction.
* *A quadruple with $`a=2`$ and $`f_2\ne0`$.* At the standing wave of $`\cos x`$ with $`b=1`$, $`f_2=1`$, $`\kappa\cdot\omega/I_1^2=+0.615`$ for $`(2,11;5,10)`$: the term $`\frac34f_2I_1^2I_2`$ ($`\kappa=0`$, $`k\ne0`$) beats the main term and changes the sign. For $`f_2\approx0.17\,b^2`$ the two cancel. So Lemma 6.5 would be *false* for small $`a`$, and the sign of this term is different for (N) and Dirichlet. It is not a counterexample: for $`n\ge n_2`$ a quadruple without active modes has $`a\ge2^{1.08m_0/M}`$, and then such terms contain $`I_l^2`$ with $`l\ge2a/r`$ (part (2) of the proof, only absolute values).
* *Focusing sign* $`b<0`$: $`\omega_j=f(I_0)+\sqrt{j^4+2cj^2}`$ is real for $`\lvert c\rvert<\frac12`$, so the constant solution is not modulationally unstable for small $`A`$; the signs in Section 7C do not depend on the sign of $`b`$.
* *Wrong factor in (N.4)*: excluded exactly (Section 7C) and numerically (Section 9, item 2).
* *First order resonant data*, e.g. $`I_1+2I_4=I_5+2I_2`$: with $`f_2\ne0`$ the numerical agreement fails, as it must; these data belong to the exceptional set.
* *(DN) with sets of modes that are too thin*: the counts in Lemma 7.1 need only a positive density of $`𝖩`$; they were checked in 4.2 with the constants of the text.

## 13. What was read, and what was not checked

Read completely: [N], [D], [L] (several times), the author's correction 1, [S], [P], and of [K] Sections 7 and 13. [K], [P], [S] were checked only at the places which are quoted. The truth of [L] for Dirichlet conditions was not a subject of this audit; I read it with the two questions of Section 4 and noticed no error. Explicit constants were checked where they change, not optimized. I did not look at any report of another auditor. All numerical results are evidence only; the derivations in Sections 5–8 do not depend on them.
