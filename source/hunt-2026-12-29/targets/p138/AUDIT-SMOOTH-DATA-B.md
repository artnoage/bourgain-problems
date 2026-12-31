*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-SMOOTH-DATA.md` = [S]: Section S.4 for Sections 7 to 10 of [K], Comments 1 and 4, and Section S.6; the other parts are the subject of the reports `AUDIT-SMOOTH-DATA-A.md` and `AUDIT-SMOOTH-DATA-C.md`. [K], [P] and [Q] are the audited versions of `../p130/NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md` (one file at that time), of `NOTE-INVARIANT-MEASURE.md` and of `../p130/ADDENDUM-NLS-CIRCLE-FOURIER-MULTIPLIERS.md`; they are taken as given. The findings 1 to 3 in Section 7 are carried out in the published version; the other choice of the numbers $`K_n`$ in Section 6 is not repeated there, only named. The programs are in `checks/smooth-data-b`. sha256 of the original report: f0abfd1a933bd7b3f44e8bc16744fd00d2bfdad4c008420f2e8957a8723a624e.*

# Audit B of `NOTE-SMOOTH-DATA.md`: Section S.4 for Sections 7 to 10 of [K], and Section S.6

Object: [S], sha256 52f69e01…cfa684cf. The hashes of [S], [K], [P], [Q] are those of the versions which I was asked to read.
Part B: S.4 for Sections 7–10 of [K], Comments 1 and 4 (end of S.4), S.4 as replacement of Section 13.3 of [K], and S.6 with [Q].

## 0. Result

**Part B as a whole: VALID.** I found no gap and no error. There are three cosmetic remarks (Section 7), none of which affects a statement.

What this means and what it does not mean:

- [K], [P], [Q] are taken as given wherever nothing changes. So all verdicts are conditional on them.
- S.2, S.3 and the changes in Sections 2–6 belong to other auditors. I read them. I re-derived Lemma S.1 and (13.7) completely, because everything in part B rests on them. I checked Lemmas S.2 and S.3 more quickly. I found nothing wrong there.
- Theorem S3(ii) also uses Section S.5, which I read only as far as S.6 needs it.
- I did not look for other reports on this text, and not into other files of the author.

## 1. Verdicts

| Statement (with the variances (S.2)) | Verdict |
|---|---|
| Lemma S.1 (used everywhere in part B, re-derived) | VALID |
| Lemma 7.1, all three cases | VALID |
| Lemma 7.2 | VALID |
| Lemma 8.1 with (8.1) | VALID |
| Section 8.2: (6.4) and (8.2) | VALID |
| Proposition 8.2 | VALID |
| Lemma 8.3 | VALID |
| Lemma 9.1 with (13.7) | VALID |
| Lemma 9.2 | VALID |
| Lemma 9.3 and (9.1) | VALID |
| Section 9.2 (all modes become active), Lemma 9.4 | VALID |
| Proposition 9.5(a), (b), (c), (d) | VALID |
| Lemma 9.6 | VALID |
| Lemma 10.1 with the factor $`(eY)^{A^{1/4}}`$ | VALID |
| Section 10.2, Lemma 10.2 | VALID |
| Section 10.3, (R′), and with Section 13.1 Theorem S1 | VALID |
| S.4 as complete replacement of Section 13.3 | VALID |
| Comments 1 and 4 for Theorem S1 | VALID |
| Theorem S3(i) | VALID |
| Theorem S3(ii) | VALID |
| [Q, Lemma A.1] as used in S.6 (re-derived), [Q, Corollary 1] and the examples after Theorem S3 | VALID |
| **Part B as a whole** | **VALID** |

## 2. Answers to nine groups of questions, (a) to (i)

**(a) Is S.4 a complete replacement of 13.3?** Yes. Every item of 13.3 is contained in S.4:

| Item of 13.3 | Place in S.4 |
|---|---|
| preamble with the list of harmless places | preamble (same list) |
| 5.2: $`𝒜_n`$ with $`\bar a_j`$, (13.6), (5.3), (5.5) | Section 5.2 |
| 5.3: $`\tau_j`$ in $`a_j^\pm`$, $`𝗆(v)`$, (5.6) | Section 5.3 |
| Lemma 5.3 | new Lemma 5.3 with $`C_R=𝖬_n`$ |
| 5.5: exponents 0.494995 | Section 5.5 |
| 6: $`\lvert m\rvert`$, $`\sum b_{n+1,i}`$, 6.5, (13.7) | Section 6 |
| 7, 8, 9, 10 | same headings |

S.4 has in addition what is new because $`K_n`$, $`𝗐_n`$ and $`M`$ change: the definition of $`K_n`$ (Section 5.1), the constant (S.13), Lemma 5.2, (6.8), Lemma 6.3(b), case (3) of Lemma 7.1, $`\delta_nK_{n+1}\ge m_{n+1}`$, Lemma 9.6, Section 10.2. Only the Remarks 1, 2 of 13.3 are not repeated. They are not used, and Comment 4 takes the place of Remark 2.

**(b) Section 7.** The three cases are correct (Section 3.2). The slow growth of $`K_n`$ does no harm: there is no union bound over $`k`$. The probability of a resonance is weighted with $`[\![R_{n,k}]\!]`$, and these numbers have the sum $`r_n`$. $`K_{n+1}`$ enters the probability only through $`e^{-32s\delta_nK_{n+1}}\le e^{-3.2m_{n+1}}`$. The sum over $`n`$ is at most $`4\cdot2^{-0.0027m_0}\le A^{0.002}`$, as in [K]. Lemma 7.2 contains neither $`K_n`$ nor $`𝗐_n`$.

**(c) Section 8.** (8.1) holds in all three cases. The minimal margins in the exponent are $`5.3\cdot10^{-5}x`$ (close→close), $`10^{-4}x`$ (far→far) and $`9.4\cdot10^{-5}x`$ (far→close), which absorb the constants for $`m_0`$ large. The assumptions (i), (ii) of Lemma 4.5 hold, $`\delta_nK_{n+1}\ge m_{n+1}`$ is Lemma S.1(a), and Lemma 8.3 holds with $`2^{m_{n'}/(M_0-0.1)}\le Y_{n'}`$.

**(d) Section 9.** Correct, see Section 3.4. $`\varepsilon_j(L)`$ depends on $`f,A,j,s,ℒ`$ only, not on $`N`$, $`v`$ or the angles. The tail $`\langle l\rangle>L`$ gives the factor $`L^{-M_0/8}`$.

**(e) Section 10.** Correct, see Section 3.5. The slow growth of $`K_n`$, $`𝗐_n`$ only makes the numbers $`n_\iota`$ larger. By their definition the event belonging to $`\iota`$ has at most the probability $`\frac{32}{|b|}2^{-\iota}A`$, however large $`n_\iota`$ is. So $`1-A^{0.0015}`$ in (R′) is right.

**(f) Constants.** Checked at every place, see Section 5. No smallness condition depends on $`N`$ or $`s`$, or on $`ℒ`$ other than through $`C_*,\alpha_*`$. Only the qualitative objects $`n_N`$, $`n_\iota`$, $`\varepsilon_j(L)`$ depend on more, and the text says so.

**(g) Comments 1 and 4.** Correct, see Section 3.6.

**(h) Section S.6.** The list of exceptions is complete. The lower bounds for $`|D(\lambda)|`$ hold in all cases, $`𝖾\le10^{14}`$ is sufficient, the flow argument does not use the sign of $`f'(0)`$ or of the leading coefficient, and [Q, Corollary 1] and the examples are correct. See Section 3.7.

**(i) Unlisted places with the exact power?** None. See the index in Section 4.

## 3. Derivations

### 3.1 Lemma S.1

Let $`y=\max(0,0.99(m_n-m_0)-3)`$.

*(b)* If $`\bar a_j<2^{-0.99m_n}`$ and $`y>0`$, then $`A\ge2^{-0.99m_0-3}`$ gives $`\bar a_j<A2^{-y}`$, so $`\langle j\rangle>2^{\Gamma(y)}`$. Hence $`𝗐_n\ge2^{\Gamma(y)}`$ in all cases. Moreover $`\frac12m_{n+1}\le0.5005m_n+0.5\le y+m_0+4`$. For $`y>0`$ the right side is $`0.99m_n+0.01m_0+1`$. For $`y=0`$ we have $`m_n\le m_0+3.04`$. By concavity and $`\Gamma(0)=0`$
```math
\tfrac12\Gamma(m_{n+1})\le\Gamma(\tfrac12m_{n+1})\le\Gamma(y)+\Gamma(m_0+4)\le\Gamma(y)+\frac{m_0+4}{M_0}.
```
So $`K_{n+1}/𝗐_n\le2^{(m_0+4)/M_0}`$, while $`A^{-\kappa/2}\ge2^{0.0198m_0}`$.

*(c)* Now $`\Gamma(y)<\frac12\Gamma(m_{n+1})+5`$. If $`y\ge\frac34m_{n+1}`$, then $`\Gamma(m_{n+1})<20`$ and $`K_{n+1}<2^{10}`$. Otherwise $`0.23925\,m_n<0.99m_0+3.75`$, so $`m_{n+1}\le4.3m_0+18`$ and $`K_{n+1}\le2^{(2.15m_0+9)/M_0}`$.

*(a)* From (S.8), $`2^n\le m_n^{694}`$ and $`𝖬_n\le C_*(1+m_n)^{\alpha_*}`$.

### 3.2 Section 7

**Lemma 7.1.** $`i`$ maximizes $`|k_i|\langle i\rangle^{1/2}`$ on $`\mathrm{supp}\,k\cap𝒜_n`$. (7.1) uses only $`𝒜_n=\{\langle j\rangle<𝗐_n\}`$ and $`|k|\le K_{n+1}`$. For $`n=0`$ the set $`𝒜_0`$ is empty and the lemma is void.

- *Case (1), $`𝒜_n\neℤ_N`$, $`𝗐_n\ge32K_{n+1}`$.* Then $`N\ge𝗐_n`$. The number of modes with $`\frac12𝗐_n\le\langle j\rangle<𝗐_n`$ is $`2\lfloor𝗐_n/2\rfloor\ge𝗐_n-1>K_{n+1}\ge\#\mathrm{supp}\,k`$, and all are active. So $`i'`$ exists.
- *Case (2), $`𝒜_n=ℤ_N`$.* The argument (0.98 against 0.7) is combinatorial. No variance occurs.
- *Case (3), $`𝗐_n<32K_{n+1}`$.* $`A^\kappa K_{n+1}\le A^{\kappa/2}`$ is Lemma S.1(c). It replaces the bound $`2^{1.02m_0/M+7}`$ of [K].

In the cases (1), (2) the error of $`\partial_\sharp(k\cdot\Omega^{(n)})=-b(k_i-k_{i'})+\dots`$ is at most
```math
C(f)A^\kappa\Bigl(|k_i|+|k_{i'}|+\frac{K_{n+1}}{𝗐_n}\Bigr)\le C(f)A^{\kappa/2}|k_i-k_{i'}|
```
by (6.8) and $`|k_i-k_{i'}|\ge\frac12`$. In case (3) it is at most $`C(f)A^\kappa K_{n+1}\le C(f)A^{\kappa/2}`$. So $`|\partial_\sharp|\ge\frac14|b|`$ for $`m_0\ge m_*(f)`$.

*Measure.* With the new $`a_j^\pm`$ we have $`\frac12(a_j^+-a_j^-)=a_j(\frac14+\frac34\tau_j)\ge\frac14a_j`$, and $`a_j\ge2^{-0.99002m_n}\ge2\cdot2^{-m_n}`$ on $`𝒜_n`$. So $`b_{n,j}\ge\frac12 2^{-m_n}`$ for active $`j`$, and the bound $`\frac{16}{|b|}2^{m_n}\chi`$ follows.

**Lemma 7.2.** With $`k_{i'}=0`$, $`\langle i'\rangle\ge\max_{\mathrm{supp}\,k}\langle j\rangle`$, $`p=\sum k_j`$:

- If $`|p|\le A^{\kappa/2}|k_i|\langle i\rangle^{1/2}`$, then $`\partial_\sharp G=-bk_i+O(C(f)A^\kappa|k_i|)`$.
- Otherwise, with $`\partial_\sharp=d/dv_{i'}`$, $`\partial_\sharp G=2bp+O(C(f)A^{\kappa/2}|p|)`$.

Only (6.2), (6.6), (7.1) for $`𝒜_n`$ and (5.6) are used.

### 3.3 Section 8

**(8.1).** Notation: $`x=m_n`$, $`x^-=m_{n-1}`$, $`x'=m_{n'}`$, $`G=\max(0,0.495x^--0.6x')`$. (13.6) is applied at the generation $`n-1`$, and this is allowed since $`\langle j\rangle\le Y_{n'}\le Y_n`$.

- *$`j`$ close at $`n'`$, $`\alpha=1`$.* From $`2^{-(1.2+g+2\cdot10^{-7})x'}\le a_j\le2^{-0.98999x^-}`$ we get $`0.495x^--0.6x'\le5\cdot10^{-6}x^-+(\frac g2+10^{-7})x'\le5.52\cdot10^{-5}x`$. (The exact maximum is $`4.64\cdot10^{-5}x`$, attained near $`x'=0.825x`$; this gives the margin in Section 2(c).)
- *$`j`$ far at $`n'`$ and at $`n`$.* No $`a_j`$ occurs. $`\varrho_j\le2^{-1.2(x-x')}`$ and $`0.6(x-x')\ge G`$.
- *$`j`$ far at $`n'`$, close at $`n`$.* $`(a_j/𝔲_{n',j})^{1/2}\le2^{-0.494995x^-+0.6x'+10^{-7}x}`$, and $`5\cdot10^{-6}x^-+10^{-7}x\le10^{-4}x`$. If $`G=0`$, use $`a_j\le𝔲_{n',j}`$.

**Assumptions of Lemma 4.5.** The quantities are $`|\alpha|\le2\cdot2^{-0.7x'}`$, $`J_j^{(n)}/𝔲_{n',j}\le2.1\cdot2^{-gx'}`$, $`𝔲_{n,j}/J_j^{(n)}\le5\cdot2^{-gx}`$, and (5.5). They use only the definition of $`\Lambda_n^{\rm c}`$ and $`\langle i\rangle^{-M_0/2}`$ in (5.5).

**Rest of Lemma 8.1.** The loss cases (1)–(4) use units and (5.3) only. The final exponents $`-1.965x+2`$ and $`-1.75383x+3`$ are those of [K].

**(6.4), (8.2).** Only the monotonicity of $`𝒜_n`$ in $`n`$ is used.

**Proposition 8.2.** $`\delta_nK_{n+1}\ge m_{n+1}`$ gives the tail $`e^{-3.2m_{n+1}}`$. The resonant part is at most $`\frac{32}{|b|}2^{0.28\Delta_n}2^{m_n}\chi_{n+1}\le\frac{32}{|b|}2^{-0.5948\Delta_n}\le\frac12 2^{-0.59\Delta_n}`$. Hence $`𝔼[r_{n+1}|B_n]\le2^{-0.59\Delta_n}r_n+2^{-0.1752m_{n+1}}`$. Solving this recursion directly,
```math
x_n\le2^{-0.59(m_n-m_0)}x_0+\sum_{l=1}^n2^{-0.59(m_n-m_l)-0.1752m_l}\le2\cdot2^{-0.1752m_n},
```
a geometric series, since $`0.59>0.1752`$ and $`m_n-m_l\ge\mu m_0(n-l)`$. Chebyshev gives $`ℙ(𝒢_{n-1}\setminus𝒢_n)\le2\cdot2^{-0.0027m_n}`$.

**Lemma 8.3.** In a direction with $`a_j(\frac14+\frac34\tau_j)\le2^{-m_{n'}}`$ there is only one interval, and this is implied by $`\frac12a_j\le2^{-m_{n'}}`$ because $`\tau_j\le\frac13`$. $`\frac12a_j>2^{-m_{n'}}`$ implies $`\langle j\rangle\le2^{m_{n'}/(M_0-0.1)}\le Y_{n'}`$. The Borel argument is unchanged.

### 3.4 Section 9

**(13.7), re-derived.** For far $`l\in\Lambda_n`$ and $`h\in S_n`$
```math
\frac{𝔲_h\langle h\rangle^2}{𝔲_l}\le A^{-2\epsilon}\langle h\rangle^{2.1}\langle l\rangle^{1.1}\Bigl(\frac{\langle l\rangle}{\langle h\rangle}\Bigr)^{M_0}\le A^{-2\epsilon}\langle l\rangle^{3.2}.
```
For close $`l`$ and for $`𝔲_n^-`$: $`a_h\langle h\rangle^2\le Y_n^{-M_0/2}\le2^{-2.4m_n}\le𝔲_l`$.

$`𝔲_n^{\rm a-}`$ can now be smaller than every power of $`2^{-m_n}`$. This is harmless: Section 4 of [K] contains no lower bound for $`𝔲^-`$, and no condition $`p_i\le𝔲^-`$.

**Lemma 9.1.** In the normalization of $`|\cdot|_n`$, with $`\varepsilon'=C\delta_n^{-1}2^{-0.72m_n}`$, the entries of $`D\widehat\Phi_n-1`$ are bounded by:

| $`h`$ | $`l`$ | bound |
|---|---|---|
| $`\Lambda_n`$ | $`\Lambda_n`$ | $`\varepsilon'`$ |
| $`\Lambda_n`$ | $`S_n`$ | $`A^{-2\epsilon}Y_n^4\varepsilon'\langle l\rangle^{-3}`$ |
| $`S_n`$ | $`\Lambda_n`$ | $`\varepsilon'/\langle h\rangle`$ |
| $`S_n`$ | $`S_n`$ | $`A^{-2\epsilon}Y_n^4\varepsilon'/(\langle l\rangle^2d_{hl})`$ |

The row sums are at most $`CA^{-2\epsilon}Y_n^4\varepsilon'\le\frac12 2^{-0.7m_n}`$. For $`\alpha_n`$ one needs $`\sum_{l\in S_n}𝔲_l\le CY_n^{-M_0+1.1}\le𝔲_{n,*}`$. The points of $`𝒪_{n+1}`$ are in the domain, since $`2.112\,a_i<p_{n,i}`$ for spectators.

**Lemma 9.2.** No variances.

**Lemma 9.3.** $`𝔲^{\rm a}_{n,h}\le2^{-1.2m_n}\langle h\rangle^{-q}`$ holds for every $`h`$, directly from the definition of $`\Lambda_n^{\rm c}`$. $`|\omega_*|\le C(f)A^{1-\epsilon}+A^{1/3}+\dots\le A^{1/4}`$.

**Section 9.2.** $`𝗐_n\ge2^{-(m_0+4)/M_0}K_{n+1}\to\infty`$, so $`n_N`$ exists. It is used only qualitatively.

**Proposition 9.5(b).** $`X(\theta)\in𝔻^{(2)}`$, and the complex line through $`X,X'`$ stays in $`𝔻^{(5)}`$ for $`|z|\tau\le3`$. With $`|\zeta_j|\le A^{2/3}a_j^{1/2}`$ and $`v_j^{1/2}\ge\frac12a_j^{1/2}`$ both $`|g_j|`$ and its Lipschitz constant are at most $`CA^{2/3}\le A^{1/2}`$.

**Proposition 9.5(c).** Lemma 3.6 is applied with $`M'=M_0/2`$, $`\varpi=A^{0.4}`$.

- For $`\langle l\rangle\le L`$: $`|X_l-X_l'|\le C2^{-0.7m_{\nu(L)}}a_l^{1/2}`$.
- For $`\langle l\rangle>L`$: $`4a_l^{1/2}\le4A^{(1-\epsilon)/2}\langle l\rangle^{-M_0/2+0.05}\le L^{-M_0/8}\varpi\langle l\rangle^{-M_0/4}`$.

So $`\varepsilon_j(L)=2A^{1/2}`$ for $`L<\langle j\rangle`$, and $`\varepsilon_j(L)=C_j(2^{-0.7m_{\nu(L)}}+L^{-M_0/8})`$ otherwise, where $`C_j`$ contains $`a_j^{-1/2}`$.

**(a), (d) and Lemma 9.4.** Unchanged. **Lemma 9.6** needs $`4|k|2^{-1.8m_n}\le\frac14\chi_{n+1}`$, which follows from $`K_{n+1}\le2^{m_{n+1}/(2M_0)}`$.

### 3.5 Section 10

**Lemma 10.1.**

- *Holomorphy.* On $`𝔻^{(4)}`$ $`|𝐦|\le16\sum a_n\le CA^{1-\epsilon}<\frac12`$. So $`G`$ is holomorphic there and $`|G_{𝔫}|\le A^{1/3}\tau_{𝔫}a_{𝔫}^{1/2}`$.
- *Cauchy.* For $`X\in𝔻^{(3)}`$, $`|z|<1`$, the point $`X+z\eta`$ with $`\eta_{𝔠}=a_{𝔠}^{1/2}e^{\mathrm i\varphi_{𝔠}}`$ is in $`𝔻^{(4)}`$. A choice of the $`\varphi_{𝔠}`$ gives the new (10.1).
- *Range.* $`||𝗊_j|^2-|u_j|^2|\le3A^{1/3}\tau_ja_j<\frac12\tau_ja_j`$, so $`|𝗊_j|^2\in(a_j^-,a_j^+)`$.
- *Injectivity.* $`\tau-\mathrm{id}`$ has the Lipschitz constant $`\le A^{2/3}<1`$ in the norm $`\max_ja_j^{-1/2}|\cdot|`$.
- *Determinant.* The conjugation is with a finite diagonal matrix, so it does not change the determinant, however different the $`a_{𝔫}`$ are. With $`t_{𝔫}=A^{1/3}\tau_{𝔫}`$ and two letters per mode, $`\prod(1-t_{𝔫})\ge(eY)^{-2.2A^{2/3}}\ge(eY)^{-A^{1/3}}`$.
- *Annuli.* Their area is $`\frac{\pi a_j}2(1+3\tau_j)`$, and $`\prod_{J_1}(1+3\tau_j)\le(eY)^{3A^{1/3}}`$. Together $`(eY)^{4A^{1/3}}\le(eY)^{A^{1/4}}`$.

**Lemma 10.2.** $`n_\iota`$ exists because $`K_n,𝗐_n\to\infty`$ and $`2^{m_n}\chi_{n+1}eY_{n+1}\to0`$. It does not depend on $`s`$ or $`N`$, because $`𝗐_n`$ is defined with $`\bar a_j`$, not with $`a_j`$, and for all $`j\inℤ`$. $`𝐏(𝔅_n)\le(eY_n)^{A^{1/4}}2\cdot2^{-0.0027m_n}\le2^{-0.0026m_n}`$, with sum $`\le\frac12A^{0.0015}`$. The mode $`i'=L_\iota<𝗐_n`$ is active, so $`𝐏(ℭ_\iota)\le\frac{32}{|b|}2^{-\iota}A`$, with sum $`\le\frac12A^{0.0015}`$.

**Section 10.3.** $`|𝒦_j^{(r)}|\le2a_j^{1/2}`$ and (S.10) give uniform convergence in $`H^\sigma`$ for every $`\sigma<\frac{M_\infty-1}2`$ by dominated convergence. So $`𝒦`$ is continuous into $`ℋ`$, which is $`C^\infty(𝕋)`$ for $`M_\infty=\infty`$. Injectivity uses only $`v_j\ge a_j^->0`$ and the Lipschitz constant $`A^{1/2}`$ of all $`g_j`$. (1.3) follows from Lemma 9.6 with $`n_\iota`$ independent of $`r`$.

### 3.6 Comments 1 and 4

**Comment 1.** All conditions "$`m_0`$ large" are of the form $`m_0\ge m_*(f,C_*,\alpha_*)`$, see Section 5.

**Comment 4, part (i).** $`s_n=b_n/\bar a_n\in[c_1,c_2]`$. Then $`\tau_n\le CA^{1/2}(c_2/c_1)^{1/2}/\langle n\rangle`$, so (13.4) and (S.10) hold for $`A\le A_*(c_1,c_2)`$.

**Comment 4, part (ii).** $`s_n'=s_nb_n/\bar a_n`$ satisfies $`𝐏(s_n'<x)\le x/c_1`$, $`𝐏(s_n'>y)\le e^{1-y/(2c_2)}`$, $`𝐄s_n'\le2c_2`$, $`𝐄(s_n')^{-1/2}\le2c_1^{-1/2}`$. The proof of Lemma 13.1 uses independence and these four bounds, not that the variables are identically distributed. The assumption that the $`b_n`$ are Borel functions of $`A`$ is needed only for the statement on the density at $`A=0`$ (Fubini), and the text states it there.

### 3.7 Section S.6

**Part (i), the exceptions.** I went through [Q, A.1–A.3] and compared each change with S.3, S.4.

- *The numbers $`𝖫_j`$ in place of* $`j^2`$ (Lemma 5.4, (6.6), (9.1), 9.5(d), 10.3): independent of the variances.
- *Strong and weak indices, new Lemma 6.3(c):* the proof uses $`4A^\kappa\le\frac12𝖽`$ and (6.6), not (6.8).
- *Lemma 5.5(b), Lemma 8.1:* only $`|k|\ge6`$, with the exponents of S.4.
- *$`(𝒮_0)`$:* $`𝒜_0=\emptyset`$ remains true, since $`\bar a_j\le A`$.
- *$`4\le K_{n+1}`$:* Lemma S.1(a) gives $`K_{n+1}\ge128`$.
- *Lemma S.2:* the gains $`(c_1\langle n\rangle)^{-1}`$ (good $`\lambda`$) and $`𝖽^{-1}`$ (bad $`\lambda`$). A bad $`\lambda`$ has $`w_1\ge\langle n\rangle`$, so all its letters satisfy $`\langle𝔠\rangle\ge\frac12\langle n\rangle`$.
- *Section 7:* $`D(k)`$ does not occur.

There is no further interaction.

**Part (ii), the flow.** $`H^{𝖾/2}`$ is an algebra, and the linear group is unitary in it. Mass and energy are conserved, and only $`|P(u)|\le C\|u\|^4_{H^{𝖾/2}}`$ for small $`u`$ is used. So the sign of $`f'(0)`$ and of the leading coefficient of $`f`$ is irrelevant. $`\sum(1+|n|^{𝖾})|u_n|^2\le\sum𝖫_n|u_n|^2+(1+\|V\|)\sum|u_n|^2`$ is correct. With $`𝖾\le10^{14}`$: $`\sum\langle n\rangle^{𝖾}\bar a_n\le CA`$, and $`ℋ\subset H^{𝖾/2}`$.

**Part (ii), the divisors.** Always $`|D|\ge𝖽_1=\min(𝖽,\frac14)`$: $`𝖽`$ for $`F_{(1)}`$, $`\frac14N_j`$ for the sweeps.

- *Case 2, $`w_1\ge\|V\|^2`$.* From $`w_3\ge1`$: $`r\le\frac18w_1^{1/2}`$, so $`r\|V\|\le\frac18w_1`$. Moreover $`r(w_1^{1/2}/(8r))^{𝖾}\le\frac1{64}w_1^{𝖾/2}\le\frac1{64}w_1^{𝖾-1}`$.
  - *$`\varsigma_2=-\varsigma_1`$:* $`n_1,n_2`$ have the same sign, since otherwise $`|\sigma_3|=|n_1|+|n_2|\ge w_1`$. So $`||n_1|-|n_2||=|\sigma_3|\ge1`$. From $`y^{𝖾}\le yx^{𝖾-1}`$ we get $`x^{𝖾}-y^{𝖾}\ge(x-y)x^{𝖾-1}`$, and $`|D|\ge(1-\frac1{64}-\frac18)|\sigma_3|w_1\ge\frac12|\sigma_3|w_1`$.
  - *$`\varsigma_2=\varsigma_1`$:* $`|D|\ge(1-\frac1{64}-\frac18)w_1^{𝖾}\ge\frac12w_1^2`$.
  - So (S.16) holds.
- *Case 2, $`w_1<\|V\|^2`$.* Finitely many $`𝔫_1,𝔫_3`$. The contribution is $`C^rA^{\frac12-\frac32\epsilon}(CA^{(1-\epsilon)/2})^{r-3}`$.
- *Case 1.* Only $`|D|\ge𝖽_1`$ is needed.

**[Q, Lemma A.1].** I re-derived (a), (b), (c). In (b) the integration of $`𝖦'\ge𝖾2^{-𝖾}\xi\max(s,\xi)^{𝖾-2}`$ gives $`|D^0|\ge c_2|a-c||a-d|w_1^{𝖾-2}`$. In (c) $`\|V\|`$ enters only through $`r\|V\|\le\frac18w_1^{1/2}\|V\|\le\frac18w_1`$ for $`w_1\ge N_*`$. No variance occurs.

**[Q, Corollary 1].** $`𝖦_s`$ is even and convex, its increments are nondecreasing in $`\xi`$ and in $`s`$, and $`x\ge y+2`$ by parity. The minimal increment is $`2`$ for $`y_0=0`$ and $`2^{𝖾}`$ for $`y_0=1`$. So $`𝖽\ge2-2(\sup V-\inf V)`$. For $`\sup|V_n|<\frac12`$ we have $`\sup V-\inf V<1`$. Both examples after Theorem S3 are covered.

## 4. Completeness: index of all places

Line numbers of the audited version of [K], Sections 5–10. I listed every occurrence of $`a_j`$, $`M`$, $`K_n`$, $`𝗐_n`$ by a text search and by reading.

| Lines | Content | Where in S.4 |
|---|---|---|
| 524–530, 544–546 | modes, (5.3), (5.5) | Section 5.2 |
| 552–558 | $`a_j^\pm`$, (5.6) | Section 5.3 |
| 570, 601–603, 705, 729 | (5.7), (5.8), polar units, Lemma 6.2(a) | preamble, Section 6 |
| 595 | Lemma 5.2 | Lemma 5.2 |
| 605–607 | Lemma 5.3 | Lemma 5.3 |
| 627, 649–659 | amplitudes, (5.11), (5.12), Lemma 5.5 | Section 5.5 |
| 741–745 | $`𝗐_n`$, (6.8) | Lemma S.1(b) |
| 759–769 | Lemma 6.3 | Section 6 |
| 831 | inequalities replaced by (13.7) | Section 6 |
| 847–873 | Lemma 7.1 | Section 7 |
| 909–913 | (8.1) | Section 8 |
| 955–959 | Proposition 8.2 | Section 8 |
| 967 | Lemma 8.3 | Section 8 |
| 993 | Lemma 9.1 | Section 9 |
| 1027 | Lemma 9.3 | Section 9 |
| 1065–1071 | Proposition 9.5(b), (c) | Section 9 |
| 1075–1077 | Lemma 9.6 | Section 9 |
| 1081–1109 | Lemma 10.1 | Section 10 |
| 1113–1115 | $`n_\iota`$ | Section 10 |
| 1141–1143 | convergence in $`H^\sigma`$ | Section 10 |

*Why nothing else can occur.* A lower bound or a regularity of the variances is used at only four kinds of places:

1. the quotients in Lemma 5.3,
2. (13.7),
3. the first transformation (Lemmas S.2, S.3),
4. the comparison of $`𝗐_n`$ with $`K_{n+1}`$ (Lemma S.1(b), (c)).

Everywhere else either an upper bound is used, where $`M`$ becomes $`M_0`$, or only the definitions of $`𝒜_n`$ and $`\Lambda_n^{\rm c}`$ with (13.4), the units, (5.3), (5.5), (5.6), or only that $`a_j>0`$ for a fixed mode $`j`$ (Proposition 9.5(c), Section 10.3).

The upper bound in (S.1) is not needed in an essential way in part B. It enters through $`K_{n+1}\ge m_{n+1}/\delta_n`$, and there any power growth of $`ℒ'`$ would be enough. This agrees with Comment 5, which names Lemma S.3, Case 1 of S.5 and Lemma 5.3 as the places where $`\alpha_*<1`$ is used.

## 5. Dependence of the constants

| Statement | "$`m_0`$ large" or constant depends on |
|---|---|
| Lemmas 7.1, 7.2 | $`f`$ (through $`C(f)`$, $`\lvert b\rvert`$) |
| Lemma 8.1 | $`q`$, and (5.2) |
| Proposition 8.2 | $`\lvert b\rvert`$, $`C_*,\alpha_*`$ through S.1(a) |
| Lemma 9.1 | absolute |
| Lemmas 9.3, 9.6 | $`f`$ |
| Proposition 9.5(b) | $`f,C_*,\alpha_*`$ (Lemma S.2) |
| Proposition 9.5(c) | $`f,M_0`$; $`\varepsilon_j(L)`$ depends on $`f,A,j,s,ℒ`$ |
| Lemma 10.1 | $`f,C_*,\alpha_*`$ (Lemma S.2) |
| Lemma 10.2 | $`\lvert b\rvert`$; $`n_\iota`$ depends on $`ℒ,A,\iota`$ |
| Comment 4 | in addition $`c_1,c_2`$ |
| Section S.6 | in addition $`𝖾,\lVert V\rVert,𝖽`$; also $`𝖶(\lVert V\rVert^2)\le\exp(C_*(1+2\log\lVert V\rVert)^{1+\alpha_*})`$ for $`\lVert V\rVert\ge1`$ |

No condition depends on $`N`$ or $`s`$. The order of the choices is $`f,C_*,\alpha_*`$ (and $`𝖾,\|V\|,𝖽`$), then the constants, then $`m_*`$, then $`A`$, then $`s`$, then $`n_\iota`$ and $`\varepsilon_j(L)`$. Nothing is used before it is chosen.

## 6. Second derivation of the most critical step

The most critical step is the balance between $`K_{n+1}`$, $`𝗐_n`$, $`\delta_n`$ and $`A`$. $`K_{n+1}`$ must be large enough for the tail and small enough against $`𝗐_n`$. Collecting all uses, the proof needs only:

1. $`m_{n+1}/\delta_n\le K_{n+1}\le2^{m_{n+1}/(2M_0)}`$;
2. for every $`n`$: $`K_{n+1}\le A^{-\kappa/2}`$ or $`𝗐_n\ge32K_{n+1}`$.

*These are sufficient.* In the first alternative $`A^\kappa K_{n+1}/𝗐_n\le A^\kappa K_{n+1}\le A^{\kappa/2}`$, because $`𝗐_n\ge1`$. This is (6.8) and what case (3) of Lemma 7.1 needs. In the second alternative $`A^\kappa K_{n+1}/𝗐_n\le A^\kappa`$, and case (3) does not occur. $`K_{n+1},𝗐_n\to\infty`$ is clear.

*A different choice of $`K_n`$.* Take the smallest possible number $`K^*_{n+1}=2^{n+7}m_{n+1}\le2^7m_{n+1}^{695}`$. (1.) holds for $`m_0`$ large. For (2.):

- If $`m_{n+1}\le4.3m_0+18`$, then $`K^*_{n+1}\le2^7(4.3m_0+18)^{695}\le2^{0.0198m_0}\le A^{-\kappa/2}`$.
- Otherwise $`y=0.99(m_n-m_0)-3\ge\frac34m_{n+1}`$, and by (S.8)
```math
𝗐_n\ge2^{\Gamma(\frac34m_{n+1})}\ge\exp\Bigl(\Bigl(\frac{3m_{n+1}\log2}{4C_*}\Bigr)^{1/2}-1\Bigr)\ge32K^*_{n+1}\qquad\text{for }m_0\ge m_*(C_*).
```

So the proof also runs with $`K^*_n`$, without the concavity argument of Lemma S.1. The balance does not depend on the special choice (S.9).

## 7. Findings (all cosmetic, no effect on validity)

1. *S.6, proof of (i).* The dependence of the constants could be repeated. Suggested sentence: "The constants $`C_1`$ in (5.2), those in (3.7), and those of Lemma 3.6, also where it is used with $`M'=M_0/2`$ in Proposition 9.5(c), depend now also on $`𝖾,\|V\|,𝖽`$; in part (B) of the proof of Lemma S.2 we use that by Lemma A.1(b) a monomial with $`r=4`$, $`k\ne0`$ has no pair of conjugate letters." Both facts are contained in [Q, A.2].
2. *S.6, proof of (ii), Case 2 with $`w_1<\|V\|^2`$.* Suggested addition: "Here $`𝖶(\|V\|^2)\le\exp\bigl(C_*(1+2\log\|V\|)^{1+\alpha_*}\bigr)`$, so the constant depends on $`ℒ`$ only through $`C_*,\alpha_*`$."
3. *Theorem S3(ii) and Comment 2 after Theorem S2.* For (S.17) that comment has to be read with $`H^{𝖾/2}`$ and $`C(1+\|V\|)^{1/2}r_0`$ in place of $`H^1`$ and $`2r_0`$. One half sentence would be enough.

## 8. Attempts to break the statements

**These are numerical checks. They are evidence, not proof.** The scripts are in the folder `checks/smooth-data-b`.

- *Lemma S.1* (`lemS1.py`): 16 shapes of $`ℒ`$, including sudden jumps of the slope, $`m_0`$ from $`10^{24}`$ to $`10^{200}`$, $`n`$ up to $`6\cdot10^4`$. (b) and (c) never fail. (a) fails only if $`m_0`$ is too small for $`(C_*,\alpha_*)`$, as the text allows. For $`\alpha_*=0.9`$, $`C_*=M_0`$ it fails at $`m_0=10^{100}`$ and holds at $`10^{200}`$, so $`A_1`$ is extremely small.
- *Exponents* (`exponents.py`, `lem81.py`, `lem81_exact.py`): exact rational arithmetic for the exponent inequalities of S.4 in Sections 5–10. All hold. The smallest margins are $`5.3\cdot10^{-5}x`$ in (8.1), $`2.7\cdot10^{-5}x`$ for the exponent $`1.75383x`$, $`7\cdot10^{-8}m_n`$ for $`\langle j\rangle^q`$ in (5.3), and $`9.7\cdot10^{-8}m_n`$ in (13.6).
- *Case (2) of Lemma 7.1* (`lem71.py`, `lem71_all.py`): $`i'`$ was found for all of about 22000 random vectors. In the extremal configuration $`\sum_jk_j\ge0.594\,k_i\langle i\rangle>0`$ for all $`\langle i\rangle\le2\cdot10^5`$.
- *(4.9) and (13.7)* (`lem53_137.py`): six shapes of $`ℒ`$, extreme $`s`$, $`m_0`$ from $`10^8`$ to $`10^{40}`$, no violation.
- *Determinant bound in Lemma 10.1* (`det.py`): 20000 random matrices, no violation.
- *Divisors in S.6* (`s6.py`): about $`8\cdot10^4`$ random cases with adversarial $`V`$. $`|D|`$ was always at least 3.7 times the claimed bound.
- *(A.4)* (`corA.py`): the minimum is exactly 2 for eight values of $`𝖾\in[2,8]`$ and all modes up to 30.
- *Flow in* $`H^{𝖾/2}`$ (`flow_e.py`): for both signs of the nonlinearity and $`𝖾=2,2.5,4`$ the norm grew by at most 0.3 percent.

## 9. What was not checked

- The proofs of [K], [P], [Q] where nothing changes. I read [K] Sections 2–10 and 13, [Q] and [P] Sections 2–4, but I did not audit them as such.
- Section S.5 beyond what S.6 needs, and Comment 6.
- The literature statements in S.7.
