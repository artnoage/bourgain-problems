*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md` (one file at that time): the architecture of the proof, all exponents and the order of their choice, Sections 0, 1, 11 and 12, the literature; a line-by-line report on the other sections is the subject of the reports `AUDIT-NLS-CIRCLE-1.md`, `AUDIT-NLS-CIRCLE-2.md`, `AUDIT-NLS-CIRCLE-3.md`, `AUDIT-NLS-CIRCLE-4.md`, `AUDIT-NLS-CIRCLE-5.md`. The findings F1 to F12 are carried out in the published version, F12 in the heading of the text. (a) to (g) are groups of questions. Section 10 is shortened to one sentence, and Section 11, a comparison with the reports of four earlier readers, which are not published, is left out. In this report v1 is the audited version, and v0 is an earlier version of the same day; v0 and the author's list of the 18 small changes from v0 to v1 ("items") are not published. The programs are in `checks/nls-circle-audit-6`. sha256 of the original report: 122ed7de2f76d9c1a6a1304fd4abed612cced10ae744cfd9a4b6f28ec9fb01af.*

# Audit 6 of `NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md`: architecture, exponents, literature

*Object.* The audited version v1 (209266 bytes, sha256 `f50d5e5f…a968c0a`, confirmed) and the author's list of changes; "l. 1183" means line 1183 of the audited version.
*My part.* The architecture of the whole proof, all exponents and the order of the choices, Sections 0, 1, 11, 12.
*Basis.* I read v0 once and v1 completely three times, and re-derived all lemmas of Sections 2–10 and 13 by hand, because the architecture cannot be judged otherwise. All inequalities between exponents were checked with exact rational arithmetic. My verdict and the findings F1–F12 were fixed and saved at 23:29 UTC on 30 December 2026. Only then I read the reports of four earlier readers, who had checked the text for the author; they changed nothing. Afterwards I sharpened F3 and F4 after a further check of my own (influence of the low modes on the divisors). I have not read the reports of the auditors 1–5. This audit was made by an AI system.

---

## 1. Verdict

**My part as a whole: VALID WITH MINOR FIXES.** No error was found in the mathematics, neither in my part nor in the other parts. The fixes concern sentences in Sections 0, 1.2, 11 and 12; no statement or proof has to be changed. The verdict refers to v1.

| Item | Verdict |
|---|---|
| Architecture (Sections 5–10), order of the choices, no circle | VALID |
| All exponents of Sections 5–10 and 13 | VALID |
| Theorem 1 | VALID |
| Corollary (Section 1.1) | VALID |
| Theorem 2 | VALID |
| Comments 1, 3, 4, 5, 6 (Section 1.2) | VALID |
| Comment 2 | VALID WITH MINOR FIXES (F7) |
| Section 1.3 | VALID |
| Section 0 | VALID WITH MINOR FIXES (F3, F4, F5) |
| Section 11 | VALID WITH MINOR FIXES (F1, F2, F8, F9) |
| Section 12 | VALID WITH MINOR FIXES (F2, F5, F6) |
| Changes v0 → v1, items 1–18 | all correct; the logical order is not affected |

The verdicts on Theorems 1 and 2 use the lemmas of the other parts. I re-derived them and found no error, but this does not replace the audits 1–5.

---

## 2. Findings

All findings are minor. F1, F2 and F4 should be repaired before the text is shown to anybody, because a reader who knows the equation and the literature will notice them.

**F1 (Section 11, item 3, l. 1173; Section 0, l. 18): the size of $`A_0(f,M)`$ is not mentioned.** The estimate (1.4) itself forces
```math
A_0(f,M)\le C(f)\,3^{-M}.
```
So for $`M\ge10^{15}`$ the theorems concern amplitudes $`A\le C(f)3^{-10^{15}}`$ only. This is not an error (the statement is "for $`0<A\le A_0(f,M)`$"), but it belongs into the list of limitations.

*Proof.* The cubic term contains $`b\,u_1^2\bar u_{-1}`$ in the equation for $`u_3`$ $`(1+1+1=3)`$, with the divisor $`1+1-1-9=-8`$. Put $`w=e^{9\mathrm it}u_3`$, $`P=u_1(0)^2\bar u_{-1}(0)`$; then $`|P|\ge(A/2)^{3/2}`$, and for $`0\le t\le1`$
```math
w(t)=w(0)-\tfrac b8(e^{8\mathrm it}-1)P+O\bigl(C(f)(A^{3/2}2^{-M/2}+A^{5/2})\bigr),
```
because every other cubic term in this equation contains a mode with $`|n|\ge2`$. So $`w`$ runs, up to the error, through a circle with the centre $`c=w(0)+\frac b8P`$ and the radius $`\varrho=|b||P|/8`$; on it $`|w|^2`$ has the oscillation $`4|c|\varrho`$, so $`\sup_t\bigl||u_3(t)|^2-|u_3(0)|^2\bigr|\ge2|c|\varrho`$ up to the error. With probability $`\frac12`$ we have $`\mathrm{Re}(\bar w(0)bP)\ge0`$, hence $`|c|\ge|w(0)|=|u_3(0)|`$, and (1.4) gives $`\frac14|b||P|\le5A^{1/2}|u_3(0)|`$ up to the error, i.e. $`A\lesssim3200\cdot3^{-M}/b^2`$. ∎ (Numerical check at $`A=0.001`$, 8 runs for each $`M`$: $`\sup_t`$ of the relative change of $`|u_{\pm3}|^2`$ has the median 0.016, 0.038, 0.100, 0.286 and the maximum 0.022, 0.054, 0.150, 0.451 for $`M=6,8,10,12`$; it grows approximately like $`3^{M/2}`$. For Theorem 2 the same argument works on an event whose probability is bounded from below.)

*Text to add to item 3:* "Also the amplitudes are extremely small. By (1.4) $`A_0(f,M)`$ is at most $`C(f)3^{-M}`$, because the term $`u_1^2\bar u_{-1}`$ of the equation changes $`|u_3|^2`$ by about $`\frac14|b||u_1|^2|u_{-1}||u_3|`$. The theorems are statements on the limit $`A\to0`$ for fixed $`M`$."

**F2 (Section 11, last paragraph, l. 1183; Section 12, "Long times", l. 1199): Bourgain's question and the Dirichlet problem.** "For Dirichlet boundary conditions the question remains open, as far as we know" does not say which question. Bourgain's remark of 1996 asks for *long times*. For exactly this equation, with Dirichlet conditions and without any other parameter, there are results on long times which the text does not mention:

* D. Bambusi, *Long time stability of some small amplitude solutions in nonlinear Schrödinger equations*, Commun. Math. Phys. 189 (1997), 205–226. Theorem 2.3: for $`\mathrm iu_t+u_{xx}=ug(|u|^2)`$, $`g(0)=0`$, $`g'(0)\ne0`$, and data close to a finite-dimensional torus with diophantine actions all actions are nearly constant for exponentially long times.
* D. Bambusi, *Nekhoroshev theorem for small amplitude solutions in nonlinear Schrödinger equations*, Math. Z. 230 (1999), 345–387. Theorem 1.1: the same if all but a small part of the energy is in finitely many modes. Corollary 1.3: for *all* small data in certain classes of entire functions of finite order, for times longer than every negative power of the size.
* J. Pöschel, *On Nekhoroshev estimates for a nonlinear Schrödinger equation and a theorem by Bambusi*, Nonlinearity 12 (1999), 1587–1600: a simpler proof.

(The two papers of Bambusi: read in the author's versions on his home page, files `schroedinger.ps.gz` and `geoschro.ps.gz` of 30 June 1999, p. 1–4 and 7. The statements are for vanishing boundary conditions; periodic ones can be treated, too. Both papers compare their results with Bourgain's paper of 1996. Pöschel: only the summary, zbMATH Open 1385161.) The data are special in all three papers, so nothing is taken away from Theorems 1 and 2.

*Corrected text for l. 1183:* "Bourgain has there stability for long times in mind. For long times there are results for typical data of finite regularity on the circle (Bourgain 2000; Bernier, Faou and Grébert) and for special data also with Dirichlet conditions (Bambusi 1997, 1999; Pöschel 1999); see Section 12. For periodic boundary conditions Theorem 1 gives, for the data (1.2), a statement for all times. For Dirichlet boundary conditions we do not know a statement for all times and typical data."
*To add in Section 12, "Long times":* "For special small data there are results for longer times, also with Dirichlet conditions. D. Bambusi (Commun. Math. Phys. 189 (1997), Theorem 2.3; Math. Z. 230 (1999), Theorem 1.1 and Corollary 1.3) proved for this equation that the actions are nearly constant for exponentially long times if almost all of the energy is in finitely many modes, and for times longer than every power of the inverse size for all small data in certain classes of entire functions; a simpler proof is due to J. Pöschel (Nonlinearity 12 (1999), after the summary)."

**F3 (Section 0, "The proof", l. 20): the description of the main difficulty is not correct as it stands.** "a combination of the frequencies which contains the mode $`n`$ can be controlled only up to a precision which is much smaller than $`A\langle n\rangle^{-M}`$" is wrong for combinations which contain also a low mode; the proof uses just that these are controlled by the low mode.
*Corrected text:* "This is the main difficulty: for a combination $`\sum k_j\omega_j`$ with $`\sum k_jj^2=0`$, all of whose modes satisfy $`|j|\ge n`$, a change of the actions of these modes gives only lower bounds which are smaller than $`A\langle n\rangle^{-M}`$, whereas the usual estimates for the iteration need lower bounds for all combinations at the same time."

**F4 (Section 0, item 3, l. 26): the reason given for keeping the weak terms is not correct.** The text says that such a term "cannot be removed at the generation $`n`$, since its divisor cannot be made larger than its size by a choice of the parameters". (i) The size of the divisor is nowhere compared with the size of the term. (ii) The *low* modes do move this divisor: $`\omega_n`$ contains the term $`-\frac12f'(0)^2\sum_{j\ne n}|u_j|^4/(n-j)^2`$ (order six of the normal form; exact calculation in `sextic.py` and `detune.py`, and for one low mode Bogoliubov's formula gives the same). For the index $`k=2e_l+e_{l+3}-2e_{l+2}-e_{l-1}`$, for example, the low modes contribute about $`24f'(0)^2\bigl(\sum_j|u_j|^4\bigr)l^{-5}`$ to $`k\cdot\omega`$, and for large $`l`$ this is much more than the actions $`\approx Al^{-M}`$ of the modes of $`k`$. So "cannot" is not proved, and for many $`k`$ it is false. What is true: the proof has no lower bound for this influence, and it does not need one. The sentence occurs only in the summary.
*Corrected text:* "… is not removed at the generation $`n`$: the actions of its own modes move its divisor only by about $`|k|\max_ja_j`$, which is hardly larger than the number $`\chi_{n+1}\approx2^{-1.001m_n}`$ that is needed for the removal, and for the influence of the other actions we use only bounds from above."

**F5 (Section 0, l. 18; Section 12, l. 1195): "actions which decrease faster than exponentially" (Bernier–Procesi).** On p. 7 this is said of the *parameters* $`\xi`$ of the tori, with the warning "this does not imply that the solutions in (5) have space Fourier coefficients which decay super-exponentially"; on p. 14 they write "the actions decay superexponentially".
*Corrected text for l. 1195:* "The sequences $`\xi`$ of the actions by which these tori are parameterized decrease faster than exponentially (p. 7, 14); for the Fourier coefficients of the solutions this is not claimed (p. 7)." (Precision only. In the same line "the first tori of full dimension" should be "… for the non-integrable equation". In l. 18 "a case with a random potential" should be "a case with a random convolution potential", as in l. 1193.)

**F6 (Section 12, l. 1191): Bourgain's equation (5.19).** Printed is $`iu_t+u_{xx}+cu+f(|u|^2)=0`$: there is an additional term $`cu`$, and the factor $`u`$ is missing (obviously a misprint). The text writes "with a term $`uf(|u|^2)`$" without saying so. *Add:* "(in print (5.19) contains a further term $`cu`$, and the factor $`u`$ at $`f(|u|^2)`$ is missing, obviously by a misprint)."

**F7 (Section 1.2, comment 2, l. 90): "he asks for 'a more realistic decay'".** The sentence on p. 202 is "The argument would need to be considerably refined to reach a more realistic decay". Better: "In 1996 he writes that his argument 'would need to be considerably refined to reach a more realistic decay' (p. 202)".

**F8 (Section 11, item 5, l. 1177).** (i) "$`f'(0)\ne0`$ is needed": only the proof needs it. *Write:* "is needed in our proof". (ii) The item names Sections 3 and 7 as the places where momentum and mass are used in an essential way. The most important place is missing. *Write:* "… in Section 3 (…), in Sections 4 and 5 (a monomial with a high mode contains a second mode of comparable size; Lemmas 4.6, 5.3), in Section 7, and in Section 8 (a resonant index has at least six letters)."

**F9 (Section 11, optional additions to the list).** (i) $`𝒦`$ is only shown to be continuous (the $`g_n`$ are Lipschitz for the sup distance of the angles); no smoothness of the torus is claimed. (ii) The good set depends on $`A`$: for almost every $`\zeta`$ one gets all $`A=2^{-l}`$, $`l\ge l_0(\zeta)`$, not all small $`A`$. (iii) $`𝕋^d`$, $`d\ge2`$: there are exact resonances with four letters (rectangles), so Lemma 3.2 and with it the treatment of the weak terms fails. (iv) No quantitative lower bound for $`k\cdot\widehat\omega`$ is stated.

**F10 (cosmetic).** (i) Section 13.3, l. 1275: the list of the places where $`a_j`$ occurs lacks two trivial ones: Lemma 9.3 ($`𝔲_h\le2^{-1.2m_n}\langle h\rangle^{-q}`$) and the sum $`\sum_{l\in S_n}𝔲_l`$ in the proof of Lemma 9.1. Both follow from the definition of the close modes and (5.3), as the text says for the others. The claim that nothing has to be changed is right. (ii) Conventions, l. 34: "$`n`$ denotes … the number of a generation in Sections 5–10"; in Sections 10.3 and 13 it denotes also a mode.

**F11 (optional, literature).** To the list of lattice systems without external parameters (l. 1195) one could add Z. Tong and Y. Li, arXiv:2508.13501v3 (31 March 2026; Legendre-type nondegeneracy, prescribed frequencies) and D. Dolgopyat, B. Fayad and J. Paradela, arXiv:2605.15928v1 (15 May 2026; particles with decaying masses, long range interaction); the second one is also quoted by Bernier and Procesi, p. 4.

**F12 (optional, l. 1185).** The sentence at the end of Section 11 on the checks of the text does not say that the text was written by an AI system. The README of the repository says this for the whole collection, but a reader who gets only this file does not see it. *Write (in the words of the README):* "This text was generated by an AI system and was checked only by other AI agents of the same system. It is not refereed, and no mathematician has checked it."

---

## 3. Numbers, exponents, order of the choices (questions (a))

### 3.1 Table

(A number $`g_1`$, about which I was asked, does not occur in the text.) "Forced by" names the constraints which fix the number up to a window.

| Number | Value | Chosen in | Used in | Forced by |
|---|---|---|---|---|
| $`s`$ | 1/10 | Sect. 4 | all quasi-norms, L4.1–4.6, (5.5), (5.11), L5.1–5.5, L6.3(b), (6.11), Sect. 8 | $`s(2.4+0.2+1.752)<0.875`$, i.e. $`s<0.2`$ |
| $`q`$ | $`10^8`$ | 3.6, Sect. 4 | $`Y_n`$, units, $`p_{n,i}`$, (5.2)–(5.5), 5.4, 5.5, 8.1 | below: $`3/q\le4\cdot10^{-8}`$; above: $`1.3q/M\le2\cdot10^{-7}`$ |
| $`p=4q`$ | $`4\cdot10^8`$ | 3.6, 5.1 | (3.7), L5.5(c) only | $`w_1^{-2q}\le2^{-6m_{l-1}}`$ |
| $`M`$ | $`\ge10^{15}`$ | Thm 1 | (5.3), L5.3 ($`C_R=M`$), $`K_n`$, (6.8), L6.3(a), 9.3, 10, 13 | $`M\ge6.5\cdot10^6q`$ |
| $`\mu`$ | $`10^{-3}`$ | 5.1 | $`m_n,\chi_n,Q_n`$, (5.5), L5.5(b), L6.2(a), L6.3, 8 | below: $`2g(1+\mu)\le0.21\mu`$, $`10^{-5}\le0.01\mu`$, $`2/M<\mu/8`$; above: $`2.97/(1+\mu)-1.2002>1.752`$ ($`\mu<0.006`$) |
| $`g`$ | $`10^{-4}`$ | 5.1 | close modes, their units, (5.8), L5.1, L5.3, 6.5, 9.1, 9.4 | below: $`\langle j\rangle^q\le2^{2\cdot10^{-7}m_n}`$ has to be absorbed in L5.3; above: $`2g(1+\mu)\le0.21\mu`$ |
| $`\kappa`$ | 1/25 | Sect. 6 | (6.6), (6.8), L6.3(c), L7.1, L7.2, (9.1), (1.5) | $`1/M<0.495\kappa`$, $`0.99\kappa<0.047`$ |
| $`\rho_0,\varepsilon_1,C_0,c'`$ | from $`f`$ ($`c'`$ also from $`M'`$) | 3.4–3.6 | 3.6, 5.5, 9.3, 10.1, 13.2 | – |
| $`m_*(f,M)`$ | – | 5.1 ff. | everywhere | finitely many conditions of the type (5.2) |
| $`m_0`$ | from $`A`$ by (5.1) | 5.1 | everywhere | – |
| $`m_{n+1}=\lceil(1+\mu)m_n\rceil`$, $`\Delta_n`$ | | 5.1 | everywhere | – |
| $`\chi_n=2^{-(1-\mu/8)m_n}`$ | | 5.1 | 6.3, (6.11), 8.3, 9.6, 10.2, 10.3 | above the variation in a box $`2^{-(1-2/M)m_n}`$; $`2^{m_n}\chi_{n+1}\le2^{-0.874875\Delta_n}`$ |
| $`K_n=2^{m_n/(2M)}`$ | | 5.1 | 6.3, (6.8), 7, 8.3, 9.6, 10.2 | $`K_{n+1}/𝗐_n\le2^{(m_0+4)/M}`$; $`\delta_nK_{n+1}\ge m_{n+1}`$ |
| $`Y_n=2^{3m_n/q}`$ | | 5.1 | $`\Lambda_n`$, 5.2–5.5, 6, 8–10 | $`p_{n,i}\le𝔲_n^-`$ on $`S_n`$ (5.4) |
| $`\delta_n=2^{-n-7}`$, $`\sigma_n=\frac12+2^{-n-1}`$ | | 5.1 | 6.4, 6.5, 8.1–8.3, 9.1 | $`\sigma_n-\sigma_{n+1}=32\delta_n`$ |
| $`Q_n=2^{\frac12\max(\mu m_0,m_n-m_{n-1})}`$ | | 5.1 | (5.12), L6.2, L6.3(b) | $`\#\Lambda_n(e^2/Q_n)^s\le\frac12`$; $`Q_n𝔲_{n,j}\le2^{-0.7t}𝔲_{n',j}`$ |
| activity $`2^{-0.99m_n}`$ | | 5.2 | 5.5, 6.1–6.3, 7, 8 | below 1: box side $`\approx2^{-m_n}\ll a_j`$; above 0.9895: six letters suffice |
| units $`2^{-(1.2+2g)m_n}\langle j\rangle^{-q}`$, $`u_n(w)`$, $`𝔲_n^-=2^{-2.4m_n}`$, $`p_{n,i}`$, $`𝔲_{n,*}`$ | | 5.2 | everywhere | window in 3.4 |
| $`\psi_l`$, $`u_{n'}[i]`$ | | 5.4 | L5.2, L5.5(c), (6.5) | (4.9) with $`C_R=8q`$ |
| $`b_{n,j}`$ | | 5.3 | (5.6), L6.3(a), 7, 8.3 | – |
| $`𝗐_n`$, $`\eta_n`$ | | 6.3, 6.1 | (6.8), 6.3(c), 7, 10.2; (6.2), 7 | – |
| $`n_\iota`$ | | 10.2 | L10.2, 10.3 | from $`\iota,f,M,A`$ |
| $`\epsilon=10^{-5}`$, $`\tau_n`$ | | 13.1 | Sect. 13 | (13.6) |

Sizes, written as exponents of the $`s`$-th powers (the true exponents are ten times larger):

| Size | Exponent per $`m_n`$ | Proved in | Used in |
|---|---|---|---|
| $`𝖯_0`$; $`𝖯_{0,n}`$ | 0.1769; 0.1765 | L5.5(a), (b) | 6.1, 8.3; 8.2 |
| $`V^{(l)}`$; on entry | 0.239; 0.2385 | L5.5(c), (6.5); (6.13) | 8.1, 8.2 |
| good box | 0.1725 | definition 6.1 | (6.11), (6.12), 8.3, 9.4 |
| $`W_n`$; one old piece | 0.1752; 0.1753 | 8.2; L8.1 | (6.12), (8.2), 8.3 |
| $`F_n`$; flat, polar; $`w`$; (6.1) | 0.0724; 0.0723; 0.0722; 0.7 (true) | (6.11), 6.4, 6.5 | 6.4, 6.5, 9.1 |
| $`E_n`$ | 0.2448 | (6.12) | (6.3), (6.6), (6.7), 8.2 |
| change of units; mean contraction (per $`\Delta_n`$) | 0.28; 0.59 | L5.1; 8.3 | 8.2, 8.3 |
| probabilities | $`2^{-0.0027m_n}`$, $`A^{0.002}`$, $`A^{0.0015}`$, $`A^{1/1000}`$, $`A^{10^{-6}}`$ | 8.2, 10.2, 10.3, 13.1 | – |

### 3.2 Order, circles

The order is: first the absolute numbers $`s,q,p,\mu,g,\kappa`$ and $`M`$; then $`\rho_0(f),\varepsilon_1,C_0(f),c'(f,M')`$; then $`m_*(f,M)`$; then $`A`$, hence $`m_0`$; all sequences are functions of $`m_0`$ and $`n`$; then $`n_\iota`$. No constant depends on $`N`$, on the angles $`\vartheta`$, on $`v`$ or on the box. This is necessary for Fubini in Section 10.2 and for $`N\to\infty`$, and it is satisfied. **There is no circle** (`refs.py` lists every use of every statement and formula). Two places look circular and are not:

* (6.4) for $`n+1`$ is missing in Proposition 6.1 and is proved in 8.2; the proof there uses only (6.12), (6.13) for $`n'\le n`$, (6.1) on $`B_{n+1}`$ and Lemma 5.5(b). The representation of $`W_{n+1}`$ by old pieces follows from (6.14) by induction.
* Lemmas 5.1 and 5.2(b), used in 6.4, need (6.1) for $`n'=n`$, which is proved in 6.5; the proof in 6.5 uses only Lemma 5.3, (6.11) and Lemma 4.3, not 6.4.

### 3.3 Margins

`exponents.py` checks 123 inequalities of Sections 5–10 and 13 with rational numbers: **none is violated**; 14 are equalities by construction (e.g. $`\sigma_n-\sigma_{n+1}=32\delta_n`$, $`\Upsilon_n\le2^{0.01\Delta_n}`$, the crossing of the two branches of $`u_n`$ at $`Y_n^{0.4}`$, $`w_4^{3q}\le2^{3.6x}`$). The smallest positive margins, per $`m_n`$ unless stated:

| Margin | Place |
|---|---|
| 0.09/M and 0.4/M | (5.3), L6.3(a): rounding of quantities of order $`1/M`$; enough, because $`m_0\gg M`$ |
| $`3.7\cdot10^{-9}`$; $`10^{-8}`$; $`7\cdot10^{-8}`$ | $`1.3/M\le3/(8q)`$; $`3/q\le4\cdot10^{-8}`$ in (5.5); $`1.3q/M\le2\cdot10^{-7}`$ in (5.3) |
| $`9.7\cdot10^{-8}`$; $`1.0\cdot10^{-5}`$ | (13.6): inactive modes; active modes |
| $`1.0\cdot10^{-6}`$; $`2.4\cdot10^{-6}`$ | $`1/(1+\mu)\ge0.999`$; rounding at the end of L8.1 |
| $`7\cdot10^{-6}`$ | (5.2) |
| $`9.8\cdot10^{-6}`$; $`1.0\cdot10^{-5}`$ | L5.5: $`1/𝔲_h\le2^{1.20021x}`$; L5.1: $`1+3Y_{n+1}\le\Upsilon_n`$ |
| $`1.25\cdot10^{-5}`$ | **(6.11)**: $`0.1725-0.1\cdot1.000874875\ge0.0724`$ |
| $`1.5\cdot10^{-5}`$; $`2.0\cdot10^{-5}`$; $`2.5\cdot10^{-5}`$; $`4\cdot10^{-5}`$ | L5.2(ii); L5.5(b); L6.3(b) and L8.1; (5.5) |
| $`6.9\cdot10^{-5}`$; $`7.0\cdot10^{-5}`$; $`7.3\cdot10^{-5}`$ | L5.5(a); polar units in 6.5; end of L8.1 |
| $`9\cdot10^{-5}`$; $`10^{-4}`$ | (6.12); sum of the $`2n+1`$ old pieces in 8.2 |
| 0.0027 | structural: weak terms against good boxes |
| 0.0049 per $`\Delta_n`$ | structural: $`-0.874875+0.28\le-0.59`$ |

The small margins are caused by rounding or have to absorb only factors $`\Upsilon_n=2^{10^{-5}m_n}`$ or constants, and this is done correctly at every place.

### 3.4 Windows

*One number at a time* (`window1.py`; the rounded decimals of the text are kept): $`q\in[0.7501,1.538]\cdot10^8`$, $`M\ge6.501\cdot10^{14}`$, $`g\in[2.1\cdot10^{-7},1.048\cdot10^{-4}]`$, $`\kappa\le0.0474`$. So $`M_0=10^{15}`$ is the first power of ten that is allowed for this $`q`$.

*The scheme itself.* Let the units be $`2^{-\alpha m}`$, $`𝔲^-=2^{-2\alpha m}`$, and "good" mean $`2^{-rm}`$. The proof needs, up to terms of order $`\mu,g`$:
(i) $`\alpha>1`$ (the domain is small compared with the divisor);
(ii) $`2r-1>2\alpha`$ (the new integrable part does not destroy the twist: (6.6), (6.7));
(iii) $`r<3\cdot0.99-\alpha`$ (six letters of inactive modes).
This gives $`\alpha+0.5004<r<2.9668-\alpha`$, which is possible exactly for $`1.001<\alpha<1.233`$. The text has $`\alpha=1.2`$, $`r=1.725`$; the window for $`r`$ is then $`(1.7004,1.7668)`$. With four letters (iii) becomes $`r<1.98-\alpha`$, and the window is empty. So the scheme depends on $`|k|\ge6`$ in an essential way, and this comes from the conservation of momentum and mass (Lemma 3.2).

---

## 4. Are the lemmas used with the hypotheses with which they are proved? (questions (b))

Yes. I checked every use. (A number in the second column means the section, or the lemma or proposition, in whose proof the statement is used.)

| Lemma | Used in | Hypotheses there |
|---|---|---|
| 2.1; 2.2 | 3.6, 5.5; 9.5(a) | $`\vert m\vert <1`$; $`m=𝐦(w(0))`$ by L9.2(c), $`\Xi`$ preserves $`𝐦`$ |
| 3.1–3.4 | Prop. 3.5; 3.2 also in 5.5, 6.1 | (2.2) holds for all monomials; vertices good or bad |
| Prop. 3.5 | 3.6 | $`\varepsilon\le\varepsilon_1`$ by the choice of $`\rho_0(f)`$ |
| 3.6 | 9.5(b), 10.1; 9.5(c); 13.2 | $`M'=M`$, $`\varpi=2A^{1/2}`$; $`M'=M/2\ge8`$; $`M'=M-0.1`$ |
| 4.3(a) | 6.4, 6.5 | $`[\![F_n]\!]\le2^{-0.0724m_n}\le c_2\delta_n^2`$, $`\delta=\delta_n`$, $`\sigma=\sigma_n-4\delta_n`$; in 6.5 with the polar norm |
| 4.3(b) | the terms $`V`$ in 6.4 | L5.2(a) with (6.11) |
| 4.4 | (6.11) | L6.3(b): $`Q=Q_n`$, $`D=(\vert b\vert +1)K_{n+1}`$, $`\chi=\frac12\chi_{n+1}`$, $`\#\Lambda_n(e^2/Q_n)^s\le\frac12`$ |
| 4.5 | 5.1, 5.2(b), 4.6, 8.1 | (i) by (4.8), (ii) by (5.5) |
| 4.6(a); (b) | 5.2(a); 5.3 | (4.9) with $`C_R=8q`$; with $`C_R=M`$, $`8\le\widetilde J_j/\widetilde{𝔲}_j\le200`$, $`R_j\le c_3`$ |
| 5.1, 5.2, 5.3 | 6.4, 8.2, 8.3; 6.4; 6.5 | (5.7) and $`\vert J^{(n+1)}-J^{(n)}\vert \le2^{-0.5m_n}𝔲`$, both from (6.1) |
| 5.4 | 6.2 | $`𝒫_{Q_n}(v)\subset𝒬`$ (5.12) |
| 5.5(a), (c); (b) | $`(𝒮_0)`$; 8.2 | (b) with $`n+1`$ in place of $`n`$ |
| 6.2(a), 6.3 | Sections 6.3, 6.4, 8.3; L9.3, L9.6 | $`(𝒮_n)`$ on $`B_n`$ |
| 7.1 | 8.3 | $`\mathrm{supp}\,k\cap𝒜_n\ne\emptyset`$ by L6.3(c); $`\sum k_j=0`$ |
| 7.2 | 10.2 | $`i'=L_\iota`$ is active and not in $`\mathrm{supp}\,k`$ |
| 8.1 | 8.2 | with $`n+1`$; gap $`28\delta_{n'}`$; (6.1) on $`B_{n+1}`$ |
| Prop. 8.2, L8.3, L10.1 | 10.2 | the bad sets depend only on $`v_j,\vartheta_j`$, $`\langle j\rangle\le Y_n`$ |
| 9.1–9.4 | 9.5, 9.6 | – |
| Prop. 9.5, L9.6, L10.2 | 10.3 | good pairs for infinitely many $`N`$ |

---

## 5. Why no precision is lost (questions (c))

### 5.1 In own words

Three things have to be controlled for a high mode $`h`$, whose action $`a_h=A\langle h\rangle^{-M}`$ is tiny.

*Its action.* A generating function changes $`I_h`$ by $`\partial_{\theta_h}F`$, which has to be small compared with $`a_h`$. A term with $`k_h\ne0`$ contains, by conservation of momentum, a second letter $`h'`$ with $`\langle h'\rangle\ge\langle h\rangle/r`$. So it contains the factor $`(a_ha_{h'})^{1/2}\le r^{M/2}a_h`$, i.e. the whole action $`a_h`$. Relative to $`a_h`$ the term is as small as a term without high modes. (Here the polynomial decay helps: comparable modes have comparable actions.) This is Lemma 4.6.

*Its phase.* The phase of a spectator $`i`$ is changed by $`\partial_{s_i}F`$. This is a derivative and not a quotient by $`a_i`$, and it is $`\le2^{-0.72m_n}/\langle i\rangle`$, because the norms contain the derivatives with respect to the spectators.

*The divisors.* Let $`k`$ be an index, $`D(k)=\sum k_jj^2`$, and let $`a_{\max}(k)`$ be the *largest* action among its modes.

* If $`D(k)\ne0`$ and all modes are inactive, the divisor is at least $`\frac12`$: the frequencies differ from $`j^2`$ by at most $`A^\kappa/\langle j\rangle`$ (up to a common summand), and $`K_{n+1}A^\kappa/𝗐_n\le\frac12`$.
* If $`a_{\max}(k)\ge2^{-0.99m_n}`$, the action of this *one* mode moves the divisor by $`2^{-m_n}`$, and the divisor has to be only larger than $`\chi_{n+1}\approx2^{-1.001m_n}`$. So the term is removed with a precision of about $`a_{\max}(k)^{1.011}`$. The smaller actions of the other modes play no role.
* If $`D(k)=0`$ and all modes are inactive, no divisor is used. The term is kept. It has at least six letters, each of the size $`\le2^{-0.495m}`$, so it is at most $`2^{-2.97m}`$, and at most $`2^{-1.77m}`$ relative to the unit $`2^{-1.2m}`$ of its smallest mode. This is less than what is demanded of a good box, $`2^{-1.725m}`$.

So **no step needs a divisor with a precision better than the action of the smallest mode; the precision is always tied to the largest action in $`k`$**.

### 5.2 Places where a hidden loss could sit

| Place | What is needed | What is available |
|---|---|---|
| variation of $`k\cdot\partial h_n`$ in the domain, L6.3(b) | $`\ll\chi_{n+1}=2^{-1.0009m_n}`$ | $`K_{n+1}2^{-1.2m_n}`$ |
| variation in a box, L6.3(a) | $`\ll\chi_{n+1}`$ | $`2^{-(1-2/M)m_{n+1}}`$, against $`2^{-(1-\mu/8)m_{n+1}}`$ |
| $`F_n`$ relative to the smallest unit | small | $`2^{-0.724m_n}`$ |
| $`F_n`$ relative to $`a_h`$ for far $`h`$, L5.3 | small | $`2^{-0.72m_n}`$; loss $`2^{2gm_n}`$ only |
| a spectator becomes dynamic, (5.5), (5.10), L4.5 | $`\partial_{s_i}`$ bounded, $`\partial_{s_i}\partial_{s_j}`$ bounded by $`1/(𝔲^-d_{ij})`$ | weights of the norm |
| terms with modes $`>Y_n`$ (the $`V^{(l)}`$) | relative to $`𝔲_l^-=2^{-2.4m_l}`$ at most $`2^{-2.39m_l}`$ | $`2^{-2.4m_l}`$ in the worst case |
| rational independence of the limit, 10.2 | $`k\cdot\widehat\omega\ne0`$ for each fixed $`k`$ | $`n_\iota`$ is so large that *all* modes of $`k`$ are active |

I found no hidden loss.

### 5.3 Dangerous families

`family.py` follows exactly resonant indices ($`\sum k=\sum nk=\sum n^2k=0`$) through all generations for $`m_0=10^{21}`$, $`M=10^{15}`$, $`q=10^8`$. It uses only the definitions of Sections 5 and 6, not the lemmas. "Weak" and "strong": exponent $`\rho`$ of the size $`2^{-\rho m_n}`$ relative to the unit of the smallest mode (smallest value while weak; value when the term becomes strong). "Spoils after": number of generations in which the term must be resonant again and again before it alone violates the bound for a good box. The last column bounds the probability of this, as a power of the largest action in $`k`$.

| Family | Enters at generation | Weak until | Weak $`\rho`$ (needed 1.752) | Strong $`\rho`$ (needed 1.725) | Spoils after | Probability |
|---|---|---|---|---|---|---|
| six modes $`N=2`$ | 0 | 0 | 1.7698 | 1.7668 | 15 | $`a^{0.0134}`$ |
| six modes $`N=2^{10^6}`$ | 0 | 698 | 1.7714 | 1.7684 | 15 | $`a^{0.0134}`$ |
| six modes $`N=2^{10^9}`$ | 0 | 6922 | 1.7706 | 1.7676 | 15 | $`a^{0.0134}`$ |
| six modes $`N=2^{10^{14}}`$ | 1205 (size 4.80 relative to $`𝔲^-`$, needed 2.39) | 18439 | 1.7726 | 1.7696 | 16 | $`a^{0.0142}`$ |
| two modes $`N`$, four $`\sqrt N`$, $`N=2^{10^9}`$ | 0 | 6229 | 1.9813 | 1.9793 | 138 | $`a^{0.131}`$ |
| four modes $`N`$, two $`\sqrt N`$, $`N=2^{10^9}`$ | 0 | 6229 | 2.1905 | 2.1896 | 526 | $`a^{0.61}`$ |
| four modes $`N=2^{10^{14}}`$, and $`0,\pm1`$ | 1205 | strong at once | – | 2.9937 | 1925 | $`a^{17}`$ |

*Six modes of the size $`N`$, step by step.* As long as $`a_N<2^{-0.99m_n}`$ the term is weak. While the modes are far, its size is $`𝔲^3`$ and the relative size $`𝔲^2\le2^{-2.4m_n}`$. When they are close, it is $`a_N^3/𝔲_{n,N}\approx a_N^32^{1.2002m_n}`$; the exponent decreases to $`2.97-1.2002=1.7698`$ just before the modes become active. At the first generation with $`a_N\ge2^{-0.99m_n}`$ the term is strong with $`\rho\ge1.7668`$. If its divisor is $`\ge\chi_{n+1}`$, it is removed with a generating function of the relative size $`2^{-0.766m_n}`$. If not (probability $`\le C2^{-0.8749\Delta_n}`$), it is kept, its relative size grows like the reciprocal unit, and only after 15 consecutive resonances ($`m_n`$ has grown by 1.5 per cent) it violates 1.725. **This family is the worst one**; scans over other distributions of the sizes give nothing smaller than 1.7698, and an independent search over all configurations of six letters (`weakmax.py`) gives 1.7675 for terms of $`𝖯_0`$ (Lemma 5.5(b) claims 1.765) and 1.7552 for old pieces (Lemma 8.1 claims 1.753).

---

## 6. Second derivation of the critical step

The construction depends most on the treatment of the terms which are *not* removed: that an old term which has been weak for thousands of generations is still small in the new units when it becomes strong (Lemma 8.1), and that the terms which are resonant again and again disappear in the mean (Proposition 8.2). I derive both again, the first with Schwarz' lemma on domains in place of series and coefficient norms, the second with an explicit formula in place of a recursion. Given are Lemma 3.2 ($`|k|\ge6`$ if $`D(k)=0`$), (5.3), (6.1), (6.2), (6.6), (6.12), (6.13).

**Set-up.** Let $`n'<n`$, $`x'=m_{n'}\le x^-=m_{n-1}`$, $`x=m_n`$ ($`x^-\ge0.999x-1`$); units $`𝔲'_j`$ at $`n'`$, $`𝔲_j`$ at $`n`$; domains $`D'\supset D`$ around the given point. Let $`P`$ be a piece which was created at $`n'`$, and let $`P_k`$ be its part with $`P_k(e^{-\mathrm i\varphi}u)=e^{\mathrm ik\cdot\varphi}P_k(u)`$. Its size $`\lambda'\le2^{-2.385x'}`$ at $`n'`$ means: $`|P_k|\le\lambda'𝔲'_j`$ on $`D'`$ for every $`j\in\,\mathrm{supp}\,k`$, and $`|\partial_{I_h}P_k|\le\lambda'`$ for $`h\notin\,\mathrm{supp}\,k`$ (for spectators with the weights of the norm). Its size at $`n`$ is defined in the same way with $`𝔲_j`$ and $`D`$. These are the quantities which enter the vector field.

**Claim 1.** *If $`k`$ is weak at $`n-1`$, the size of $`P_k`$ at $`n`$ is at most $`C|k|^q2^{-1.7538x}`$.*

*(1) Schwarz' lemma.* Let $`k_j\ne0`$, $`j`$ far at $`n'`$. As a function of $`(u_j,\bar u_j)`$ in the bidisc of radius $`\rho'_j\approx𝔲_j'^{1/2}`$, $`P_k`$ is divisible by $`u_j^{|k_j|}`$ or $`\bar u_j^{|k_j|}`$. In $`D`$ both variables are at most $`\rho_j\approx\max(𝔲_j,a_j)^{1/2}`$ ($`a_j`$ if $`j`$ is close at $`n`$). So $`P_k`$ becomes smaller by the factor $`(\rho_j/\rho_j')^{|k_j|}`$; the same is true for $`\partial_{I_h}P_k`$, $`h\notin\,\mathrm{supp}\,k`$, since it has the same index. As $`k`$ is weak, $`a_j<2^{-0.99x^-}`$; and $`𝔲_j/𝔲_j'\le2^{-1.2(x-x')}`$ if $`j`$ stays far, $`𝔲_j'\ge2^{-1.2x'-2\cdot10^{-7}x}`$ if $`j`$ has become close. In both cases
```math
\rho_j/\rho_j'\le C2^{-G+10^{-4}x},\qquad G=\max(0,\,0.495x^--0.6x').
```
If $`j`$ was close already at $`n'`$, there is no gain, but then $`2^{-(1.2+g+2\cdot10^{-7})x'}\le a_j<2^{-0.99x^-}`$, so $`G\le10^{-4}x`$, and the inequality is true for this letter, too. There are at least six such factors.

*(2) The loss of the units.* Let $`h`$ be a mode.
(i) $`h\notin\,\mathrm{supp}\,k`$: only $`\partial_{I_h}P_k`$ matters, and it has the gain of six letters without any loss.
(ii) $`h\in\,\mathrm{supp}\,k`$ with $`𝔲_h^{-1}\le|k|^q2^{1.20021x}`$ (this is so if $`h`$ is close, or if a close mode $`h'`$ with $`\langle h'\rangle\ge\langle h\rangle/|k|`$ occurs in $`k`$): from $`|P_k|\le\lambda'2^{-1.2x'}`$ on $`D'`$ and six letters we get $`|P_k|/𝔲_h\le C|k|^q2^{1.2009x-3.585x'-6G}`$.
(iii) $`h\in\,\mathrm{supp}\,k`$ in all other cases, $`h`$ far. If $`|k_h|\ge2`$, two letters of $`h`$ give the factor $`𝔲_h/𝔲_h'`$. If $`|k_h|=1`$, $`\sum jk_j=0`$ gives a mode $`h'\ne h`$ of $`k`$ with $`\langle h'\rangle\ge\langle h\rangle/|k|`$, which is far; as $`u_n(w)/u_{n'}(w)`$ does not increase in $`w`$ and decreases at most like $`w^{-q}`$, the letters of $`h`$ and $`h'`$ give at most $`|k|^{q/2}𝔲_h/𝔲'_h`$. In both cases this pays the change of the unit of $`h`$ completely, and four letters remain: $`|P_k|/𝔲_h\le C|k|^{q/2}2^{-2.385x'-4G+0.0004x}`$.

*(3) Arithmetic.* $`3.585x'+6G`$ is $`2.97x^--0.015x'`$ for $`x'\le0.825x^-`$ and $`3.585x'`$ for $`x'\ge0.825x^-`$, so its minimum is $`3.585\cdot0.825\,x^-=2.957625x^-`$. In the same way $`2.385x'+4G\ge1.967625x^-`$. With $`x^-\ge0.999x-1`$ the two sizes are at most $`2^{-1.7538x}`$ and $`2^{-1.965x}`$ (times $`C|k|^q`$). ∎

*In words:* either the piece is young ($`x'\ge0.825x^-`$), then it is small because it was created small; or it is old, then its at least six letters have become small. For the terms of the original Hamiltonian there is only the second reason: $`6\cdot0.495\,x^--1.2002x=1.7668x`$. The factor $`|k|^q`$ is absorbed by $`\delta`$-losses of the domain. The text proves the same inequality for each monomial, because it needs sums of $`s`$-th powers; the exponents are the same.

**Claim 2.** $`𝔼[𝟏_{𝒢_{n-1}}r_n]\le2\cdot2^{-0.1752m_n}`$.

Let $`T_{n_0}`$ be the sum of the terms which become strong at the generation $`n_0`$ (or are created there); by Claim 1 ($`s`$-th powers, at most $`2n_0+1`$ old pieces) and (6.12), (6.13) its norm is at most $`2^{-0.1752m_{n_0}}`$ on good boxes. At every later generation $`l`$ the whole part with the index $`k`$ is either removed or kept. It is kept only if

* $`|k|>K_{l+1}`$: then the loss of the domain gives a factor $`e^{-32s\delta_lK_{l+1}}\le2^{-\Delta_l}`$; or
* $`k`$ is resonant, $`|k\cdot\Omega^{(l)}(c)|<\chi_{l+1}`$. By (6.2) and (6.6), if $`v_i`$ increases and $`v_{i'}`$ decreases with speed 1 ($`i,i'`$ as in Section 7), $`k\cdot\Omega^{(l)}`$ moves with speed $`\ge\frac14|b|`$, and the box has the side $`\approx2^{-m_l}`$ in these directions. So the conditional probability, given $`B_l`$, is at most $`C2^{m_l}\chi_{l+1}\le C2^{-0.874\Delta_l}`$.

The new units multiply the norm by at most $`2^{0.28\Delta_l}`$. $`\|T_{n_0,k}\|`$ is determined by $`B_{n_0}`$, and the decision at $`l`$ by $`B_{l+1}`$; so the conditional probabilities can be multiplied. The norm is linear in the parts $`T_{n_0,k}`$, and therefore
```math
𝔼[𝟏_{𝒢_{n-1}}r_n]\le\sum_{n_0\le n}2^{-0.1752m_{n_0}}\prod_{l=n_0}^{n-1}2^{-0.59\Delta_l}=2^{-0.1752m_n}\sum_{n_0\le n}2^{-(0.59-0.1752)(m_n-m_{n_0})}\le2\cdot2^{-0.1752m_n}.
```
By Chebyshev $`ℙ(𝒢_{n-1}\setminus𝒢_n)\le2\cdot2^{-0.0027m_n}`$, as in Proposition 8.2. ∎

**What would destroy the step** (`second.py`): four or five letters instead of six (exponents 0.78 and 1.27 instead of 1.754); an activity threshold below 0.9895 instead of 0.99; $`s\ge0.2`$ (the change of the units enters with the power $`s`$, the probability does not; with $`s=1`$ the loss $`2^{2.6\Delta}`$ would be larger than the gain $`2^{-0.875\Delta}`$); a term with $`D(k)=0`$ and fewer than six letters, i.e. an equation without conservation of momentum. None of these occurs.

---

## 7. Momentum and mass (questions (d))

Every transformation is the time-1 flow of a function all of whose monomials satisfy $`\sum k_j=\sum jk_j=0`$ (2.2): the functions $`F_{(1)},F_1,F_2,\dots`$ of Section 3 and the $`F_n`$ of (6.10), whose indices are indices of $`R_n`$. Brackets, flows, changes of the units and the expansion $`s_i=𝔲_iz_i\bar z_i`$ preserve (2.2). So momentum and mass are preserved by every transformation; $`m`$ is a parameter, and $`\theta_*`$ only gets an additional function.

Used in: Lemmas 2.1, 2.2; 3.1 (inner lines of the trees are determined); Lemma 3.2 ($`|k|\ge6`$, $`|D|\ge cw_1`$); Lemma 3.6(A); (4.10) and so Lemmas 4.6, 5.2(a), 5.3; Lemma 5.5(b), case (3), and (c); Lemma 8.1, case (4); Lemma 7.1 ($`\sum k_j=0`$ cancels the derivative of the mass); 9.1(c), 9.5(a); 10.1. In Lemma 7.2, where $`\sum k_j\ne0`$ is allowed, the frequency $`\Omega_*`$ is included, as it must be.

---

## 8. Known results and a numerical test (questions (e))

**I see no contradiction.**

* *Growth of Sobolev norms, cascades, beating.* The known examples concern two dimensions, equations without the cubic term, or special data. The six-wave resonance $`u_{-1}^2u_2\leftrightarrow u_1^2u_{-2}`$ exists here too, but the cubic term detunes it, in leading order by $`-b(2v_{-1}+v_2-2v_1-v_{-2})`$. An exchange is possible only if this number is $`\lesssim A^{3/2}`$, i.e. in a set of relative measure of order $`A^{1/2}`$. The theorem allows an exceptional set of measure $`A^{1/1000}`$, which is much more.
* *Instability of plane waves.* A plane wave of amplitude $`a`$ is unstable only if $`n^2<-2ba^2`$ for some $`n\ne0`$, hence not for small $`a`$.
* *Long times.* The results of Bourgain (2000) and Bernier–Faou–Grébert (times $`\varepsilon^{-M}`$, typical data) are consistent with Theorem 1 and weaker for the data (1.2).
* *Bernier–Procesi; Biasco–Corsi–Gentile–Procesi.* Bernier and Procesi write (p. 2) that KAM theory "suggests that one might hope" for such a statement, and that it is "still fully open" without a random convolution potential. The result of Biasco et al. for such a potential is of the same type.
* *Tong–Li, arXiv:2610.22072v4, Theorem 1.1* (non-persistence for a special Fourier multiplier) concerns another equation and one special value of the parameters.

**Numerical test** (`sim.c`; an illustration, not a proof). Galerkin truncation $`|n|\le4`$ of $`\mathrm iu_t=-u_{xx}+(b|u|^2+c|u|^4)u`$, data (1.2) with $`M=6`$; $`D_n(T)=\sup_{t\le T}\bigl||u_n(t)|^2/|u_n(0)|^2-1\bigr|`$; $`x=2v_{-1}+v_2-2v_1-v_{-2}`$; "zone" is the predicted resonance zone $`|x|\le10(0.4\cdot6|c/b|\,v_1v_{-1}(v_2v_{-2})^{1/2})^{1/2}`$.

144 runs; the relative error of the energy at the end is at most $`6\cdot10^{-7}`$. Entries: median / maximum over the runs.

| Runs | Position | Number | $`D_0,D_{\pm1}`$ | $`D_{\pm2}`$ | $`\max_nD_n(T)/D_n(T/10)`$ |
|---|---|---|---|---|---|
| $`A=0.01`$, $`T=2\cdot10^5`$, $`b=1,c=0`$ (integrable) | all | 24 | 0.026 / 0.035 | 0.22 / 0.34 | 1.04 / 1.15 |
| $`A=0.01`$, $`T=2\cdot10^5`$, $`b=c=1`$ | outside 1.5 zones | 32 | 0.028 / 0.037 | 0.29 / 0.51 | 1.07 / 1.24 |
| same | 1 to 1.5 zones | 6 | 0.030 / 0.038 | 0.50 / 0.77 | 1.06 / 1.31 |
| same | inside the zone | 10 | 0.037 / 0.042 | 0.74 / 1.35 | 1.24 / 3.86 |
| $`A=0.01`$, $`T=2\cdot10^5`$, $`b=-1,c=1`$ | outside 1.5 zones | 18 | 0.026 / 0.033 | 0.32 / 0.58 | 1.06 / 2.11 |
| same | 1 to 1.5 zones | 3 | 0.028 / 0.033 | 0.55 / 0.62 | 1.09 / 1.10 |
| same | inside the zone | 3 | 0.050 / 0.055 | 1.11 / 1.26 | 3.39 / 7.88 |
| $`A=0.04`$, $`T=4\cdot10^4`$, $`b=c=1`$ | outside 1.5 zones | 19 | 0.127 / 0.159 | 1.20 / 2.25 | 1.04 / 1.52 |
| same | 1 to 1.5 zones | 9 | 0.153 / 0.200 | 1.93 / 5.70 | 1.07 / 3.51 |
| same | inside the zone | 20 | 0.131 / 0.189 | 1.55 / 3.27 | 1.07 / 2.67 |

At $`A=0.01`$ and away from the zone the non-integrable equation behaves like the integrable one: the deviations are reached early and hardly grow later (one exception: ratio 2.11 for the modes $`-3,-4`$, which do not occur in the monitored resonance). At $`A=0.04`$ the zone is wide and the picture is less sharp. Inside the zone the modes $`\pm2`$ exchange their actions slowly. This is the expected picture: a set of data of small measure is exceptional, the others do not drift.

The range of validity $`A\le C3^{-M}`$ of (1.4) cannot be tested in this way; what is tested is the mechanism.

---

## 9. Sections 0, 1, 11, 12 (questions (f), (g))

**Quotations.** I compared all of them with the sources:

| Source (version read) | Places | Result |
|---|---|---|
| Bourgain, GAFA 6 (1996), scan at GDZ | p. 202; 214–215 (iii), (5.17)–(5.19) | word for word; F6, F7 |
| Bourgain, Russ. Math. Surv. 59 (2004), p. 243 | | not openly available to me; the same words and page stand in the problem file P130 of the repository (second hand) |
| Bernier–Procesi, arXiv:2610.26044v1 | p. 2, 4, 7, 9, 11 (11), 12 (15), L6.4, Thm 2.4, Cor. 2.5 | word for word; F5 |
| Bernier–Grébert–Robert 2412.11845v2; Bernier–Grébert 2505.10051v1 | dates, content | correct |
| Wu–Yuan 2611.24652v1 | Table 1, p. 6; $`\sum1/j<\infty`$ | correct |
| Huang 2612.03140v2 | abstract | correct |
| Corsi–Gentile–Procesi 2404.09025v1; Bottini–Corsi 2612.20670v1 | Thm 2.6; Thm 2.21 | correct |
| Biasco–Corsi–Gentile–Procesi 2412.02648v2 | Thm 2.3, abstract | correct |
| Tong–Li 2610.22072v4; Wu 2512.16283v1; Bernier–Faou–Grébert 1812.11414v1 | Section 12 | correct |
| Cong–Liu–Zhang–Zhao, J. Stat. Phys. 193 (2026), 132 | title, number, date | correct; the content (short range, decay faster than every power) could not be checked, the text is not openly available |

* "Used for the first time the cubic term as the source of the parameters" (Kuksin–Pöschel) is supported by Bernier–Procesi, p. 2 ("Thanks to an observation due to Kuksin–Pöschel").
* "Nothing from these notes is quoted in the proofs" is true: [A]–[G] occur only in Sections 0, 1.2, 11, 12. Theorem 1 of [D] and Theorem 1 of [E] say what is ascribed to them.
* *Dirichlet versus periodic:* the difference is said clearly and three times (l. 18, 1179, 1191), with a correct reason why the proof fails ($`|u_1|^2u_1u_8\bar u_4\bar u_7`$, index with four letters). Only the last paragraph of Section 11 needs F2. The wording "does not apply without a new idea" is right; I looked for a reason why the statement itself should be false for typical odd data and found none. (The four-letter terms $`|u_1|^2u_{3l+5}u_l\bar u_{3l+4}\bar u_{l+3}`$ are resonant for all $`l`$, and the ratio of their coupling to the twist of their own modes does not tend to $`0`$ as $`l\to\infty`$. But the low modes detune them by about $`3f'(0)^2(\sum_j|u_j|^4)l^{-3}`$, see F4, and this is much more.)
* *Earlier results:* about 50 arXiv queries (up to 30 December 2026) and searches in zbMATH Open gave no paper which contains Theorem 1 or 2.
* *Is any sentence stronger than what is proved?* No sentence about the results of the text is. The inexact sentences are those in F2–F8; they concern the literature and the description of the proof. The title, the summary and Theorems 1, 2 say exactly what is proved; the qualifications (typical data, large $`M`$, no statement on the exceptional set, no stability) are there.
* *Section 11, list of what is not proved:* the items 1–7 are correct. Missing: F1 (important for a fair reading) and, optionally, F9.

---

## 10. Changes v0 → v1

The list of the 18 changes is complete (applied to v0 by a script it gives v1 byte for byte), all 18 are correct, and none changes the logical order (`refs.py` gives the same order of definitions and uses).

---

## 12. What this audit does not cover

* I did not try to improve constants or exponents.
* Not available to me: Bourgain 2004 (original), Bourgain 2000 (only the review zbMATH 1506549), Pöschel 1999 (only the summary), Cong–Liu–Zhang–Zhao (only bibliographic data). Bambusi 1997 and 1999 were read in the author's versions, not in print.
* The numerical test illustrates the mechanism and proves nothing.
* I checked the lemmas of the other parts by hand; a line-by-line report on them is the subject of the other reports.

*Files in `checks/nls-circle-audit-6`:* `exponents.py/.out`, `window1.py/.out` (exponents); `family.py/.out`, `weakmax.py`, `second.py/.out` (weak terms); `refs.py`, `symbols.py` (dependencies; they read the audited version as one file `v1.md`, which is not published in this form); `arith.py` (Lemma 3.2); `sextic.py/.out`, `detune.py/.out` (normal form of order six, F4); `sim.c`, `ana.py`, `ana2.py`, `runall.sh`, `out.txt`, `m3.txt` (simulation).
