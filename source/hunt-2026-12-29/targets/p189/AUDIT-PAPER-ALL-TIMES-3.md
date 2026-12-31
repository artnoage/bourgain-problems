*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the paper `papers/p189-random-discrete-nls-typical-data-localized-for-all-times.tex`. The part of this auditor: Sections 9 and 10, Appendices A and B. The report is about the version of the paper before the corrections (64 pages, sha256 of the .tex `bf93ada13e69bef85911447c6482772456421cedb33cf115fae228e21c5e1c3d`); line numbers refer to that version. The findings F1, F2, F3, F5 and F6 are carried out in the published version; F4 asks for no change. The bounds for $`M_0`$ and $`\rho_0`$ which are quoted in Section 3(h) are those of the old version; after the two other reports they were replaced by better ones. The programs are in `checks/paper-all-times-3/`. No human has checked the paper or this report. sha256 of the original report: `d8973a988bc72fc71589765ff72e1465d4ce6214aedc766e38f9fec17201b780`.*

# Audit 3 of the paper "Typical small solutions of the discrete nonlinear Schrödinger equation with a random potential stay localized for all times"

Part: Sections 9 and 10, Appendices A and B (Theorem 3, its proof and its application, the limit to infinite volume).

**Object.** `p189-random-discrete-nls-typical-data-localized-for-all-times.tex`, 2409 lines, 64 pages, sha256 `bf93ada13e69bef85911447c6482772456421cedb33cf115fae228e21c5e1c3d` (checked). Line numbers refer to this file. The text of the given PDF is identical with the text of the PDF that I compiled from the .tex.

**How it was done.** I read the whole paper once. Then I derived my part line by line from the text, several times, with my own computation of every estimate. The other sections with proofs (2–8, 11, Appendices C and D) I derived line by line at least twice, because my part rests on them; other agents have them as their own part. After this report had been written, I went once more through all proofs with only the text of the paper in front of me, and found nothing new. I computed all exponents in exact fractions, tested several lemmas numerically, ran a KAM iteration with three modes, and derived two critical steps a second time. I opened the notes from which the paper was made only after my opinion on my part was written down; they do not contradict it.

## 1. Verdict

**Paper as a whole: VALID.**

**My part (Theorem 3, Lemmas 14–16 and 19–25, the proof of Theorem 2(a)–(d)): VALID.**

I found no error and no gap. No constant is used before it is chosen. No sentence about the results is stronger than what is proved. Section 7 lists six remarks on the wording. All are optional, and no proof has to be changed. For five of them a new text is given there.

In this version the sentences on the audits of the paper were still missing in the section "Provenance" (line 2319).

## 2. Verdict for every numbered statement

### My part

"$`A`$ small" means: small depending on $`d,W,r_T,b_*,C_{𝔞}`$ and the constants in (H).

| Statement | Lines | Verdict | Constants depend on |
|---|---|---|---|
| (9.1), (9.2) | 1020–1027 | VALID | nothing |
| Theorem 3, (a)–(d) | 1034–1053, proof 1679–1996 | VALID | only the absolute number $`m_*`$; not on $`\Lambda,I,\tau,v^0`$ |
| (9.3)–(9.5), check of (H1)–(H4) | 1055–1095 | VALID | $`A`$ small |
| Set $`𝐆'`$, (9.6) | 1097–1104 | VALID | $`t_l`$ on $`l,A,𝔞`$; not on $`N`$ |
| (9.7)–(9.10) | 1106–1145 | VALID | $`A`$ small |
| Lemma 14 | 1178–1206 | VALID | $`A`$ small |
| Lemma 15 | 1210–1229 | VALID | $`C,c`$ as in Theorem 2, not on $`N`$ |
| Set $`𝒢`$, proof of (a), (b) | 1231–1266 | VALID | as in Theorem 2 |
| Lemma 16, proof of (c), (d) | 1272–1332 | VALID | losses $`C'`$ only on $`d`$ |
| Section 10.5 (order of the constants) | 1334–1336 | VALID | see below |
| (A.1)–(A.4), Lemma 19 | 1593–1648 | VALID | absolute |
| Lemma 20 | 1650–1677 | VALID | absolute; $`C=16`$, $`c=s/(128c_s)`$ |
| (B.1)–(B.7) | 1685–1732 | VALID | absolute |
| Lemmas 21, 22, 23 | 1736, 1755, 1763 | VALID | absolute; $`c_1=s/(4c_s)`$, $`c_2=c_1/8`$ |
| (B.10)–(B.13), Lemma 24 | 1782–1836 | VALID | (a): $`m_0`$ large, absolute; (b): explicit |
| Lemma 25 | 1840–1855 | VALID | explicit |
| Iteration (B.14)–(B.23) | 1857–1935 | VALID | absolute |
| Measure of $`𝐆`$ | 1937–1960 | VALID | absolute |
| Tori (B.24)–(B.26), (a)–(d) | 1962–1996 | VALID | one Lipschitz constant in "Dynamics" depends on $`\Lambda`$; this is said and harmless |

### The other statements (not my part)

| Statement | Verdict | Constants depend on |
|---|---|---|
| Theorem 1 | VALID | $`M_0`$: $`d`$. $`\gamma_0,\rho_0`$: $`d,W`$. $`C_1,c_1,A_0`$: $`d,W,b_*,C_{𝔞}`$ |
| Corollary (line 175), Remark (211) | VALID | $`n_0`$ on $`V`$, or on $`(V,z)`$ |
| Theorem 2 | VALID | $`M_0`$: $`d,K_0`$. $`\rho_0`$: $`d,\gamma_0`$. $`C_1,c_1,A_0`$: $`d,W,r_T,b_*,C_{𝔞}`$, (H) |
| Lemmas 1–4, Remark (435), Propositions 1, 2 | VALID | $`W`$ |
| Lemmas 5–13 | VALID | $`\ell_0,n_{\max},\ell_1,\ell_2,L`$ and all $`C'`$: $`d`$. The constants $`C`$ as in Theorem 2 |
| Lemmas 17, 18, Proposition 3 | VALID | $`d,W`$ ($`K_0`$ and $`L_0`$ only on $`d`$) |
| Lemmas 26, 29, 34 | VALID | explicit |
| Lemmas 27, 28, 30, 32, 33 | VALID | $`d,W`$ |
| Lemma 31 | VALID | $`d,W,t`$ |

### Order of the constants

$`s,\kappa,n_*`$ (absolute), then $`K_1(d)`$, then $`\ell_0,n_{\max},\ell_1,\ell_2`$ and $`K_2(d)`$, then $`L`$, then $`\ell_*`$ and the finitely many $`C'`$ (all only on $`d`$), then $`\beta(d)`$, then $`C_0(d,\gamma_0)`$, $`M_0(d,K_0)`$, $`\rho_0(d,\gamma_0)`$, then the profile, and at last $`A_0,C_1,c_1`$. There is no circle, because $`K_1,K_2`$ are defined by $`n_*,\kappa,d`$ alone and the numbers $`C'`$ are uniform for $`\beta\le\frac1{100}`$.

## 3. Record of the check, in eight groups (a) to (h)

### (a) Appendix A

- **Weights.** There is no loss in the weights. In Lemma 19 every factor $`\epsilon_k^\pm`$ or $`b_k`$ belongs to a site $`k\in\,\mathrm{supp}\,\mu`$. So (A.3) can be used once for every factor and gives exactly $`𝒲(\mu)\prod𝒲_k(𝖠)`$.
- **Products and compositions.** (A.4) has the constant 1. A composition costs $`\delta/4`$ in $`\sigma`$ (Lemma 19), and $`\delta/8`$ where Lemma 20 uses it.
- **Flows.** With $`u_k=\frac{16}\delta\langle F\rangle_{\sigma+\delta/2}`$ the induction over the powers of $`t`$ closes, since $`c_su_k\le\frac{s\delta}8`$. This gives (A.6) with $`C=16`$, and $`u_k\le\frac\delta{80}`$, so the flow stays in $`D_{\sigma+\delta}`$.
- **Brackets.** Appendix A contains no estimate of brackets, and none is missing. Brackets occur only for functions of logarithmic range (Lemmas 5 and 6, factor $`(4/\delta)^2`$), and (7.4) translates these estimates into the weighted quasi-norms.
- **Integrals over $`t`$.** For $`s<1`$ the quasi-norm of an integral is not bounded by the integral of the quasi-norms. The paper avoids this by summing also over the powers of $`t`$ in the definition (lines 1622, 1707). This is necessary, and it is used correctly.
- **Measurability.** In Appendix A the coefficients are numbers, since $`\eta`$ is a variable of the series. In Appendix B $`r_n,q_n`$ are constant on each of the finitely many boxes of generation $`n`$.

### (b) Appendix B

- **Filtration.** $`𝔉_n`$ is generated by the finitely many boxes of generation $`n`$. $`R_n`$, with its $`C^1`$ norm on $`𝖡_n`$, is determined by $`𝖡_n`$. Only the decision "$`l`$ is postponed" depends on the next box $`𝖡_{n+1}`$. So the conditional expectation acts only on the indicator of $`l\inℬ`$.
- **Independence.** The only property used is that $`v`$, given $`𝔉_n`$, is uniformly distributed in $`𝖡_n(v)`$.
- **Derivative of $`l\cdot\omega`$.** The paper does not differentiate with respect to one parameter, but in the direction $`e=\mathrm{sgn}\,l`$. Then $`\frac d{dt}l\cdot\omega\ge|l|-\frac12|l|`$ for all $`l\ne0`$, because $`\sum_i\sup|\partial_{v_i}(\omega_j-v_j)|\le\frac12`$ for every $`j`$. One parameter would not be enough for long $`l`$, since the sums over $`j`$ for fixed $`i`$ are not controlled. The entering faces of the box give $`\sum_{j\in\,\mathrm{supp}\,l}\frac1{2b_{n,j}}`$, and $`\#\mathrm{supp}\,l\le|l|`$ removes the number of the faces.
- **Sum over infinitely many $`l`$.** There is no union bound. With $`r_n=\sum_lg_n(l)x_l`$ the expectation is taken term by term, and (B.13) gives $`g_{n+1}(l)\min\{1,p_l\}\le8\cdot2^{m_n}\chi_{n+1}g_n(l)`$. So the sum converges with the same weight. The weight $`g`$ compensates that the parameters of distant sites move very little. The $`l`$ with $`|l|>𝖪_{n+1}`$ are controlled by $`e^{-s\delta_n𝖪_{n+1}}`$.
- **$`𝔼|\text{divisor}|^{-s}`$.** It is finite by Lemma 24(b), but the proof does not need it. It uses the probability of a small divisor for the postponed terms, and the deterministic bound $`(3/\chi_{n+1})^s`$ for the others.
- **The given point.** By (B.21) $`\Phi_n(𝗑_{n+1},c^{(n)})=(𝗑_n,0)`$, and $`𝒟_n`$ moves the origin to $`c^{(n)}`$. The point and the shift are functions of $`v`$. Their derivatives are absorbed by the weight, $`\|e^{\mathrm il\cdot𝗑_n}\|_{n+1}\le g_{n+1}(l)e^{|l|/8}`$, which gives (B.22) and keeps (B.14). The frequency change that the shift causes is the linear part of $`R_{n+1}`$ with $`l=0`$; it enters $`\omega^{(n+2)}`$ by (B.16). By (B.17) Lemma 24 stays applicable for all $`n`$.
- **The torus contains exactly the point.** (B.25) is an identity for every $`n`$, not an approximation. As $`\Psi_n(\cdot,0)\to𝐊`$ uniformly and $`𝗑_n\to𝗑^*`$, it follows that $`𝐊(𝗑^*)=(\theta^*,0)`$.

### (c) Hypotheses of Theorem 3

Theorem 3 assumes no relation between the exponents of $`I_j`$ and $`\tau_j`$. It needs $`I_j>0`$, $`0<\tau_j\le2^{-m_0}`$ and (H1)–(H4). The sizes of the modes enter only through the weights $`I_k^{-s}𝒲_k^\flat`$ and $`g_0`$.

In Section 9 $`\nu,\tau,I`$ have the exponents $`\frac{41}{32},\frac{42}{32},\frac{43}{32}`$. All four hypotheses hold:

- (H1): $`a_j^{1-\kappa}`$ and $`a_j^{\kappa}`$ have to be small.
- (H2): $`CA^{20}\le A^{\kappa/20}`$.
- (H3): $`CA^{0.06\kappa}\le A^{0.04\kappa}`$. It matters here that $`Z`$ does not depend on $`\theta`$, so that $`g_0(0)=1`$ and only $`g_{0,k}^s`$ has to be paid.
- (H4): $`a_j^{2\kappa}`$ has to be small.

### (d) Section 9

- **From $`\eta`$ to $`v`$.** $`\sum_i\sup|\partial_{v_i}f|\le\sum_\alpha|f_\alpha||\alpha|\max_{\mathrm{supp}\,\alpha}\tau_i^{-1}`$ and $`\tau_i^{-1}=2^{m_0}g_{0,i}`$ give (9.1). For (9.2) use $`𝒲_k(\alpha)\ge\max(g_{0,i}/g_{0,k})^2`$. For $`\alpha=0`$ both are true because $`g_{0,k}\ge1`$.
- **Conventions.** $`g_0(0)=1`$ is the same in (9.1), before Theorem 3 and in Appendix B, where it is compatible with $`g(l+l')\le g(l)g(l')`$. "$`(l,m)\ni k`$" means $`(l_k,m_k)\ne(0,0)`$. So the constant term never contributes, and terms with $`l=0`$, $`m\ne0`$ do.
- **Finite volume.** The widths are $`2\to\frac{15}8\to\frac32\to\frac{11}8\to\frac54\to1`$. Every loss is covered.
- **Actions.** (A4) gives $`|K_j(\theta)|\le\sqrt2|u_j|\le\sqrt2\sum_y|\varphi_j(y)|a_y^{1/2}`$. The sum over $`j`$ contains $`D_{xy}\le1`$ and decays for $`|x-y|>R_x`$. With $`8\rho_0/\gamma_0\le10^{-4}`$ this gives $`|q_x(t)|^2\le a_x^{99/100}`$.
- **Probability.** $`𝐏`$ has a constant density in $`(g,v,\theta^0)`$. For every admissible $`(𝖡,g,\theta^0)`$ the bad $`v`$ have relative measure at most $`3A^{0.007\kappa}`$. The set $`𝒰^2`$ is compact, so Fubini's theorem can be applied without any measurability of $`𝐆'`$ in $`(g,\theta^0)`$. If a triple is not admissible, the set $`𝖡\times\{(g,\theta^0)\}`$ does not meet $`𝒰^1`$. The sum over the boxes $`𝖰`$ and (4.7) then give the bound for $`(V,z)`$. So a set of good parameters of large probability does give a set of large probability for $`(V,z)`$.

### (e) Section 10

- **Comparison of boxes.** None is made, and none is needed. For $`(V,z)\in𝒢`$ the finite-volume event holds for infinitely many $`N`$, and Lemma 14 shows that all properties pass to a limit of a subsequence. By (4.6) the eigenfunction with the label $`j`$ stays localized at the site $`j`$, so the limit can be taken for every $`j`$ separately. The eigenfunctions of $`V`$ and of the limit $`V^0`$, both on $`ℤ^d`$, are compared once, in Lemma 16, and this proof is correct.
- **Limit of tori and frequencies.** Coefficients converge by a diagonal argument. The tails are uniformly small by (A1), since $`ℒ_X`$ is finite because $`I_i\to0`$. So $`g_j^{(n)}\to g_j`$ uniformly on the torus.
- **All times.** (A5) is an integral equation with finitely many terms at every site, and the convergence is locally uniform in $`t`$. So the limit solves the equation for all $`t\inℝ`$.
- **Almost periodicity in $`\ell^2`$.** $`𝒦:𝕋^J\to\ell^2`$ is continuous by the bound $`Ca_x^{1/2-3\beta}`$. The approximation by functions of finitely many angles and by Fejér means is correct.
- **Injectivity.** The estimate gives $`\sup_jd_j\le\frac\pi{18}\sup_id_i`$, hence $`\theta=\theta'`$.
- **Rational independence.** $`|l\cdot\omega|\ge t_l>0`$ passes to the limit, because $`t_l`$ does not depend on $`N`$.
- **Measurability.** $`𝒜_N`$ is compact for $`N<\infty`$. So the events are closed, and $`𝒢`$ is a Borel set. $`ℙ(\limsup)\ge\limsupℙ`$ is used in the right direction.

### (f) Exponents

See Section 4.

### (g) A small example with a resonance

**By hand.** Let $`H=\omega\cdot y+\epsilon\cos(l\cdot\theta)`$, $`I_j=1`$ and $`\delta=l\cdot\omega`$.

- If $`\delta\ne0`$, the torus $`y=\frac{\epsilon l}\delta(\cos l\cdot\theta^*-\cos l\cdot\theta)`$ is invariant and contains $`(\theta^*,0)`$ exactly. This is what (B.21) and (B.25) produce.
- If $`\delta=0`$, then $`l\cdot\theta`$ is constant and $`y(t)=\epsilon l\,t\sin(l\cdot\theta^*)`$. For a generic phase there is no torus through the point.

**What the proof does with such a term.** A postponed term is multiplied by $`\varepsilon_n^{-1}`$ in every rescaling. There are two cases.

- The term makes $`r_n>2^{-0.4m_n}`$ at some finite $`n`$. Then $`v`$ is removed from $`𝐆`$. This is what happens to a generic exact resonance.
- $`v`$ stays in $`𝐆`$. Then every postponed term is at most $`2^{-4m_n}`$ in the units of step $`n`$, and it disappears in the limit. So (a)–(c) hold for every $`v\in𝐆`$, also if $`l\cdot\omega(v)=0`$.

By (d) the set of the $`v\in𝐆`$ with $`l\cdot\omega(v)=0`$ for some $`l\ne0`$ has probability zero, and $`𝐆'`$ excludes it completely. For almost every $`v\in𝐆`$ each $`l`$ is postponed only finitely often.

**Numerically** (`kam_toy.py`: three modes, $`l^*=(1,-1,0)`$, rescaling by $`\frac1{20}`$ in each of six steps):

| Case | $`l^*\cdot v`$ | Steps postponed | Error in (B.25), $`y`$-part | Solution minus torus, $`t\le4000`$ |
|---|---|---|---|---|
| A | no small divisor | 0 | $`3\cdot10^{-23}`$ | $`7\cdot10^{-11}`$ |
| B | $`2\cdot10^{-3}`$ | 2 | $`3\cdot10^{-21}`$ | $`7\cdot10^{-11}`$ |
| C | $`2\cdot10^{-5}`$ | 3 | $`8\cdot10^{-22}`$ | $`1\cdot10^{-10}`$ |
| D | 0 | all 6 | $`3\cdot10^{-27}`$ | $`5\cdot10^{-6}`$, no agreement |

The $`\theta`$-parts in (B.25) agree in all digits of double precision, although $`𝗑_N`$ is up to $`1.5\cdot10^{-3}`$ away from $`\theta^*`$.

In case D the coefficient grows by the factor 20 in every step, from $`3.5\cdot10^{-11}`$ to $`1.1\cdot10^{-4}`$. The true solution drifts linearly: $`y_1=-3.96,\,-7.91,\,-15.8`$ (times $`10^{-8}`$) at $`t=1000,2000,4000`$.

### (h) Form

- The author line is exactly "Curated by Paata Ivanisvili" (line 24, also in the PDF data and in the page heads). There is no affiliation, address or e-mail.
- The abstract, line 109 and "Provenance" say that the proofs were generated using Grok Bot using Grok Build and that no human has checked them.
- The paths in lines 1586 and 2315 are folders of the public repository, and they exist there. The same holds for the three companion papers.
- The abstract and the introduction claim no result that is not proved. (Line 93 contains one motivating statement without proof: almost surely there are infinitely many pairs of eigenfunctions over the same sites. It is true, by mirror-symmetric local configurations and independence, and it is not used.) The limits (very large $`M_0`$, very small $`\rho_0`$ and $`A`$, no finite support) are stated clearly. The numbers in lines 75 and 187 are right: $`M_0\ge400K_0`$ is 1843200 for $`d=1`$ ($`K_0=4608`$) and 61200 for $`d=2`$ ($`K_0=153`$), and $`\rho_0\le8.3\cdot10^{-6}\gamma_0`$.

## 4. Exponents of my part in exact arithmetic

All inequalities hold (`exponents.py`). "Identity" means that no constant has to be absorbed.

**Appendix B** (decay exponents of $`2^{-m_n}`$, unless another unit is given)

| Place | Have | Need | Margin |
|---|---|---|---|
| Line 1890, $`[\![F_n]\!]`$ | 0.27625 | 0.27 | 1/160 |
| (B.18) | 0.27 | 0.265 | 1/200 |
| (B.20) | 0.27625 | 0.27 | 1/160 |
| Line 1928, $`\varkappa_n\le\varepsilon_n`$ | 2.65 | 1.25 | 7/5 |
| Line 1928, $`\varepsilon_n^{-s}\varkappa_n^{2s}`$ | 0.405 | 0.25 | 31/200 |
| (B.23), $`2\varkappa_n^s`$ | 0.265 | 0.25 | 3/200 |
| Line 1935, $`q_{n+1}`$ (per $`m_{n+1}-m_n`$) | 0.5 | 0.4 | 1/10 |
| Line 1948, $`2^{m_n}\chi_{n+1}`$ | 0.2375 | 0.2375 | identity |
| Line 1952, first term | 0.1125 | 0.11 | **1/400** |
| Line 1952, second term | 0.145 | 0.11 | 7/200 |
| Line 1953 | 0.65 | 0.64 | 1/100 |
| Line 1955, start $`n=0`$ | 0.5 | 0.43 + 0.07 | identity |
| Lines 1957–1958, first term | 0.54 | 0.5375 | **1/400** |
| Lines 1957–1958, second term | 0.1025 | 0.07 | 13/400 |
| Line 1960, Markov | 0.43 − 0.4 | 0.03 | identity |
| (B.26) | 0.265 | 0.2 | 13/200 |
| Line 1983, $`z^*`$ | 2.65 | 2.6 | 1/20 |
| Line 1990, first part of (d) | 5 | 5 | identity (constants $`1+2=3`$) |
| Lemma 24(a) (per $`m_{n+1}`$) | 0.9995 | 0.99 | 19/2000 |
| Line 1996, second part of (d) | 3 | 2 | 1 |

**Section 9** (exponents of $`a_k`$ or $`A`$, $`\kappa=\frac1{32}`$)

| Place | Have | Need | Margin |
|---|---|---|---|
| (4.2) | 43/16 and 11/4 | the same | identity |
| (7.10) | $`5/16=10\kappa`$ | the same | identity |
| (H1), $`r_j`$ and $`\zeta_j^{(2)}`$ | 31/32 and 1/32 | > 0 | 31/32, 1/32 |
| (H2) | 20 | 1/640 | large |
| (H3) | $`0.06\kappa`$ | $`0.04\kappa`$ | 1/1600 |
| (H4) | 1/16 | > 0 | 1/16 |
| (9.6) | $`0.007\kappa`$ | the same | identity |
| (9.8), $`𝖺,𝖻`$ | $`\kappa/50`$ | the same | identity |
| (9.8), $`z^*`$ | $`0.026\kappa`$ | $`0.02\kappa`$ | 3/16000 |
| (9.8), $`y^*`$ and $`a^\pm`$ | 1/160 | 1/1600 | 9/1600 |
| $`a^B`$ in $`a^{(3)}`$ | 31/320 | 1/1600 | 77/800 |
| (9.9), $`g_k`$ | $`\kappa/50`$ | $`\kappa/60`$ | **1/9600** |
| (9.9), $`\lvert K_k\rvert^2`$ | 5/16 | 1/4 | 1/16 |
| (9.10), $`P_*`$ | 43/32 | 42/32 | 1/32 |
| (9.10), result | 21/16 | 5/4 | 1/16 |

**Section 10**

| Place | Have | Need | Margin |
|---|---|---|---|
| Injectivity | $`(\kappa/60)/s`$ | $`\kappa/6`$ | identity |
| (1.6), upper bound | $`1-8\cdot10^{-5}`$ | 99/100 | 31/3125 |
| (1.6), lower bound | $`2-2\beta\ge1.98`$ | 7/4 | 23/100 |
| Lemma 16, $`\pi(i)`$ is unique | $`2\beta`$ | $`\beta+\beta^2`$ | $`\beta-\beta^2`$ |
| (10.8) to (1.7) | $`2+\kappa`$ | $`\frac32+\kappa`$ | 1/2 |
| (1.7) | 1/4 | 1/5 | 1/20 |
| (1.7), lower bound | 33/32 | 33/32 | identity (constant $`\frac12\to\frac14`$) |
| (1.8) | 5/4 | 9/8 | 1/8 |
| Bound for $`\hat\psi_j`$ | loss $`\kappa/500`$ | loss 1/100 | 159/16000 |

**Appendix A** contains no exponents, only constants. $`\frac{10}e<4`$ in (A.2); $`16\,c\,c_s=\frac s8`$ in Lemma 20; the losses $`\frac\delta8,\frac\delta4,\frac\delta2`$ are at most $`\delta`$.

**Smallest margins.** $`\frac1{9600}=\frac\kappa{300}`$ in (9.9), $`\frac3{16000}`$ for $`z^*`$, $`\frac1{1600}`$ in (H3), and $`\frac1{400}`$ twice in Section B.6. Each has to absorb only an absolute constant or a constant of the type $`C`$, which is allowed since $`m_0`$ is large or $`A`$ is small. Roughly, the strongest condition on $`m_0`$ is $`e^{-s\delta_0𝖪_1}\le2^{-0.27m_0}`$ (line 1939), which needs $`m_0`$ of about $`3.4\cdot10^4`$. So "$`A`$ has to be extremely small" (line 75) is an honest description.

## 5. Attempts to break the statements

These computations are evidence, not proof.

| Test | Result |
|---|---|
| (B.3), (B.7), Lemmas 21 and 25, 400 random families | no violation; largest quotients left/right: 0.30, 0.34, 0.45, 0.93 |
| Lemma 19, the inequality with $`\prod_k(1+c_su_k)^{\lvert l_k\rvert+m_k}`$ in its proof, 300 random samples with 3 sites | no violation; largest quotient 0.88 |
| (B.13), 500000 samples, computed with logarithms | no violation; equality occurs |
| Lemma 24(b) with an unfavourable $`\zeta`$ | largest quotient probability/bound 0.990, so the bound is nearly sharp |
| Lemma 16, 41 sites, $`W=10`$, 300 potentials, $`A=10^{-2}`$ to $`10^{-6}`$; used are the samples with smallest gap at least $`4A`$ (1, 214, 293, 298, 300 of them) | $`\pi`$ exists in all of them; the two errors in (10.3), divided by the powers of $`a_j`$ there and multiplied by the gap, are at most 0.77 and 0.27, and do not grow for $`A\to0`$ |
| (1.8), 7 sites, $`W=4`$, measured frequencies for actions of the size $`\epsilon=4,2,1,0.5`$ (times $`10^{-2}`$) | $`\max\lvert\omega-E\rvert`$ is proportional to $`\epsilon`$ ($`6.1\cdot10^{-2}`$ to $`7.6\cdot10^{-3}`$); after subtraction of the term with $`B`$ there remain $`3.9,1.3,0.38,0.11`$ (times $`10^{-4}`$), i.e. a factor 3.1 to 3.4 per halving, which is better than linear, as (1.8) says |
| Effective potential, same system | at fixed $`g`$ the action $`j`$ changes only $`\omega_j`$ (0.986 and 1.002 on the diagonal, at most 0.017 elsewhere); at fixed $`V`$ it changes all $`\omega_i`$ |

I also tried simple special cases by hand: $`\Lambda`$ with one site; $`R_0=0`$; $`l`$ with large support and all $`|l_j|=1`$; $`\alpha_0=0`$ and $`\alpha_0=\frac12`$; one parameter that hardly moves. All statements are true for them.

The last case is the most dangerous one, and it shows what the weight $`g`$ does. Let $`\tau_1=2^{-pm_0}`$ with large $`p`$, and let $`R_0`$ contain a term $`e^{\mathrm i\theta_1}`$ whose divisor is exactly 0 at the centre of $`𝖡`$. It stays postponed until $`m_n`$ is about $`pm_0`$. In this time the rescaling multiplies its $`s`$-th power by $`2^{(p-1)m_0/2}`$. By (H2) this $`s`$-th power is at first at most $`2^{-m_0/2-(p-1)m_0}`$. So at the end $`r_n`$ is about $`2^{-pm_0/2}`$, which is still below the threshold $`2^{-0.4pm_0}`$.

## 6. Second derivation of the two most critical steps

### 6.1 The measure of $`𝐆`$ without the mean values $`\bar r_n`$

On $`𝐆_n`$ let $`𝖬_n=[\![X_1]\!]_{n+1,\sigma_{n+1}}`$. As in the paper $`𝔼(𝖬_n\mid𝔉_n)\le8\cdot2^{-0.2375m_n}r_n`$. By the conditional inequality of Markov, $`𝖬_n\le2^{-0.2275m_n}r_n`$ outside of an event of conditional probability at most $`8\cdot2^{-0.01m_n}`$. If this is true, (B.23) gives without any expectation

```math
r_{n+1}\le2^{0.125m_n+1.5}\bigl(2^{-0.2275m_n}+2\cdot2^{-0.27m_n}\bigr)r_n+6\cdot2^{-0.65m_n}\le2^{2.5-0.1025m_n}r_n+2^{-0.64m_n}.
```

I claim $`r_n\le2^{-0.4m_n-0.05m_0}`$ for all $`n`$ for which no exceptional event has occurred.

- Start: $`r_0\le2^{-0.5m_0}\le2^{-0.45m_0}`$ by (H2).
- Step: $`0.4m_{n+1}\le0.5m_n+0.4`$. So the two terms are at most $`2^{2.9-0.0025m_n}`$ and $`2^{0.4-0.14m_n+0.05m_0}`$ times $`2^{-0.4m_{n+1}-0.05m_0}`$. Both factors are at most $`\frac12`$ for large $`m_0`$.

The condition on $`q_n`$ follows as in line 1935. So $`ℙ(𝖡\setminus𝐆)\le\sum_n8\cdot2^{-0.01m_n}\le2^{-0.009m_0}`$. This is the same theorem with 0.009 in place of 0.07, which would only change $`c_1`$. It confirms the choice of the thresholds independently of the claim on $`\bar r_n`$.

### 6.2 The torus through the given point

Let $`\Psi_n`$ be any sequence of real canonical maps with $`\Psi_{n+1}=\Psi_n\circ\Phi_n\circ𝒟_n`$, and $`P_n=\Psi_n^{-1}(\theta^*,0)`$. Then $`P_{n+1}=𝒟_n^{-1}\Phi_n^{-1}(P_n)`$.

The translation in $`y`$ can be chosen freely in every step. It changes neither the form $`\sum I_jdy_j\wedge d\theta_j`$ nor the angles. If $`P_n=(𝗑_n,0)`$ and $`c^{(n)}`$ is the $`y`$-component of $`\Phi_n^{-1}(P_n)`$, then $`P_{n+1}=(𝗑_{n+1},0)`$. So the point stays at $`y=0`$ by the choice of coordinates, for every $`n`$ and without an equation to solve.

The price is that $`H_n`$ is expanded at another action. The linear part for $`l=0`$ of $`𝒮(X+Q_n+E)`$ changes the frequencies. This change is of the size of $`R_{n+1}`$, and it is a $`C^1`$ function of $`v`$ because $`c^{(n)}`$ and $`𝗑_n`$ are. So the frequencies follow the point, and $`l\cdot\omega^{(n)}`$ still has slope at least $`\frac12|l|`$ in the direction $`\mathrm{sgn}\,l`$.

In the limit $`𝐊(𝗑^*)=\lim\Psi_n(𝗑_n,0)=(\theta^*,0)`$. In the example of 3(g) this is the explicit formula given there.

## 7. Findings

None of these is an error. With the new texts for F1, F2, F3, F5 and F6 the file compiles (64 pages, no undefined references).

**F1. Lemma 14(b), lines 1191 and 1203. Optional.** For $`N=\infty`$ the numbers $`\omega_j^{(n)},𝗑_j^{(n)}`$ with $`j\notin\Lambda_{N_n}`$ are used before they are defined. The convention for $`\omega^{(n)}`$ comes 12 lines later, and the one for $`𝗑^{(n)}`$ is missing. Text for line 1191: "We regard $`g_j^{(n)}`$ as functions on $`𝕋^{\Lambda_N}`$, put $`g_{j,l}^{(n)}=0`$ if $`\mathrm{supp}\,l\not\subset\Lambda_{N_n}`$, and put $`\omega_j^{(n)}=0`$, $`𝗑_j^{(n)}=0`$ if $`j\notin\Lambda_{N_n}`$ (these components do not occur in $`g^{(n)}`$ and $`K^{(n)}`$)." In line 1203 the bracket becomes "(If $`N=\infty`$, the components of $`\theta`$ outside of $`\Lambda_{N_n}`$ do not occur in $`g^{(n)}`$.)"

**F2. Section B.6, line 1955. Optional.** $`r_n`$ is defined only on $`𝐆_{n-1}`$. Text: "Let $`\bar r_n=𝔼(r_n𝟏_{𝐆_{n-1}})`$; outside of $`𝐆_{n-1}`$, where $`r_n`$ is not defined, the product is read as $`0`$, and $`\bar r_n<\infty`$ because $`𝔉_n`$ is finite."

**F3. Lemma 25, line 1841. Optional.** The lemma speaks of $`𝖡_n`$ and is applied to $`𝖡_{n+1}`$ (line 1928). Put in front: "Let $`𝖡_n`$ be a box of any generation $`n\ge0`$."

**F4. Lines 846 and 1595. Remark.** The assumption $`𝖨_k\le1`$ is not used in Lemmas 19 and 20; $`𝖨_k>0`$ is enough. It is harmless.

**F5. End of Section B.7, after line 1996. Optional addition for the reader.** The text does not say what becomes of terms that are postponed again and again. Text: "By (d) $`l\cdot\omega(v)\ne0`$ for all $`l\ne0`$ and almost every $`v\in𝐆`$. For these $`v`$ and every fixed $`l\ne0`$ Lemma 24(a) and $`|\omega-\omega^{(n)}(v)|_\infty\le2\cdot2^{-4m_n}`$ show $`|l\cdot\omega^{(n)}(v^{(n+1)})|\ge\chi_{n+1}`$ for all large $`n`$. So the terms with this $`l`$ are postponed only finitely often. This is not used."

**F6. Section 12, item 4, line 1532 (not my part). Optional.** "For these, and only for these, the third inequality in (4.6) is used" can be misread, since Lemma 16 uses it too, for $`|l|=2`$. Text: "For these the third inequality in (4.6) is used. (It is used once more, for $`|l|=2`$, in Lemma 16, where the eigenfunctions of $`V`$ and $`V^0`$ are compared.)"

## 8. Readability

An expert can read the paper without the notes behind it. Section 9.1 separates the abstract theorem from its application, and Appendix B is self-contained. Everywhere it is said on what "$`m_0`$ large" and "$`A`$ small" depend.

The notation is heavy. The letter $`g`$ has at least four meanings and $`a_k`$ has two; the paper warns the reader (lines 219, 851, 1125). The quasi-norms of Appendices A and B look alike but are different. The passage from one to the other is in the check of (H2) and (H3) (lines 1082–1091), and this is the place where a reader has to be most careful. I found no passage that is wrong or superfluous, apart from the small points above.

## 9. What was not checked

- Quotations, the bibliography, and the statements about the literature, including "We know of no other proof" (line 85).
- Explicit values of $`A_0`$, $`c_1`$, $`m_*`$. The number in Section 4 is a rough estimate.
- The statements about earlier audits in "Provenance" I compared only with the reports in the public repository; they agree.
- There is no formal verification. The authors and the auditors are AI agents that may share systematic errors, and there is still no independent second proof of Theorem 1.

Programs: `exponents.py`, `second_derivation_exponents.py`, `lemma_tests.py`, `lemma19_test.py`, `lemma24_b13.py`, `lemma16_test.py`, `nls_frequencies.py`, `kam_toy.py`. `run_all.sh` runs them, and `results.txt` is its output. All are in `checks/paper-all-times-3/`; the file `README.md` there says which program belongs to which part of this report.
