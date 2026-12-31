*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the texts. No human has checked it. The object is the audited version of `NOTE-NLS-INTERVAL-DIRICHLET-SMOOTH-DATA.md` = [D] (one file at that time) and of `NOTE-NLS-INTERVAL-OTHER-CONDITIONS.md` = [N]: Theorem D1, Sections D.0 to D.4 of [D]; the other parts are the subject of the reports `AUDIT-NLS-INTERVAL-ADDENDA-2.md` and `AUDIT-NLS-INTERVAL-ADDENDA-3.md`. [L] is the audited version of `NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.md` (one file at that time), [K], [P] and [S] are the notes on the circle `NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md`, `../p138/NOTE-INVARIANT-MEASURE.md` and `../p138/NOTE-SMOOTH-DATA.md`; they are taken as given. Findings 1 and 2 are carried out in the published version. The programs are in `checks/nls-interval-addenda-audit-1`. sha256 of the original report: d690b2253ccf9d4ec50193e3d9651994b2799015e02315175154df356d6fce94.*

# Audit of Theorem D1 ([D], Sections D.0 to D.4)

*This audit was made by an AI system. It does not replace a check by a human expert.*

**Object.** The audited versions of [D] (SHA-256 `0c6660d1ab15e4bd5e535e6bf78742c3811048690d3e33dae2b9c568dc817cd8`) and of [L] (`6fcefa69a89b778c9c12810d0392d98e17a08640eff043142c1907d95088b5f3`). Line numbers refer to these versions. I have read completely [D], [N], a correction of D.6, item 2, which the author had made after this version, [L] and [S], and besides [K, Section 13] and [P, Section 4.1]. Every statement of D.1–D.4 which belongs to Theorem D1 was derived again, line by line, and D.4 was compared with the text of [L, Sections 3.7–10] in several complete passes. I have not seen any other report on this text.

## 1. Result

**Theorem D1 with its proof (Sections D.0–D.4) is VALID.** I found no mathematical error and no gap. In particular I found no place of [L] which needs a change that D.4 does not contain. D.4 does not name seven places where the numbers $`a_j`$ or $`K_n`$ occur; at all of them the text of [L] remains literally true, for short reasons (Finding 1). I found no error in [L].

| Item | Verdict |
|---|---|
| D.1: flow, variances, $`\rho_A(ℋ)=1`$, examples (as far as used for Theorem D1) | VALID |
| D.2: (D.4), (D.5), (D.6), the numbers | VALID |
| Lemma D.1 (a), (b), (c), (d) | VALID (each part) |
| D.3: mixture (D.7), (D.8); (D.10) | VALID |
| Lemma D.2 | VALID |
| Reduction to (R), measurability, Borel–Cantelli | VALID |
| Lemma D.3 | VALID |
| D.4: (D.12); Section 5.2 with (D.13); Section 5.3 | VALID |
| D.4: Lemma 5.2, new Lemma 5.3 with (D.14), Lemmas 5.4, 5.5, 5.6 | VALID |
| D.4: Sections 6.1–6.3, (6.10), Lemma 6.4 | VALID |
| D.4: new Lemma 6.5 | VALID |
| D.4: Section 6.6 with (D.15), hence Proposition 6.1 | VALID |
| D.4: Section 7 (Lemmas 7.1, 7.2) | VALID |
| D.4: Section 8 (Lemma 8.1, Proposition 8.2, Lemma 8.3) | VALID |
| D.4: Section 9 (Lemmas 9.1–9.4, Proposition 9.5, Lemma 9.6) | VALID |
| D.4: Section 10 ((10.1), Lemma 10.1 with (D.16), Lemma 10.2, Section 10.3) | VALID |
| Theorem D1 (i), (ii), the statement for almost all $`(\gamma_j)`$, and the remarks after the theorem | VALID |
| D.0–D.4 as a whole | **VALID** |

## 2. Findings

All findings are editorial. None of them is needed for the correctness of the proof.

**Finding 1 (D.4, places which are not named; not serious).** D.4 says that all changes are listed. As the list is the proof, the reader has to check also the places which are not in the list. There are seven of them (2, 4 and 5 are covered by general sentences of D.4: "Nothing else changes" for Sections 6.1–6.3, the sentence on (5.8), (5.9) and Lemma 5.1, and the rule for upper bounds):

1. the polar units (lines 830–834): $`𝔲^{\rm a}_{n,j}\le\frac1{100}a_j`$, and they are nonincreasing in $`n`$;
2. line 972: $`𝔲^{\rm a}_{n',h}\le\frac1{100}a_h\le\frac1{25}v_h`$;
3. the proof of Lemma 6.4(b) (lines 1054–1058): $`2K_{n+1}Y_n(|b|+1)\le D_n^{1/2}`$, and the sum of $`2.2a_j`$ over the far modes;
4. the assumptions (i), (ii) of Lemma 4.5 in the proof of Lemma 8.1 (line 1240);
5. two sentences of the proof of Lemma 9.1(a): $`I_i^{(n)}(v)+0.6\,𝔲_{n,i}<p_{n,i}`$ for $`i\in S_n`$ (line 1342), and $`\sum_{l\in S_n}𝔲_l\le𝔲_{n,*}`$ (line 1346);
6. the first step of the proof of Lemma 9.3 (line 1380): $`𝔲_{n,h}\le2^{-1.01m_n}h^{-q}`$ for all modes;
7. the number $`n_N`$ (line 1382): all modes of $`ℕ_N`$ become active.

All seven are true as they stand. Number 3 deserves a remark: the general upper bound $`a_j\le A^{1-\epsilon}j^{-M_0+0.1}`$ alone would not be enough for the sum over the far modes, because a far mode can be a low mode; one has to use the definition of $`\Lambda_n^{\rm c}`$, and this is what [L] does. *Suggested text at the end of the second paragraph of D.4:*

> At the places which are not mentioned nothing has to be changed. In particular the $`a_j`$ or $`K_n`$ occur also in the properties of the polar units (Section 5.4), after (6.5), in the proof of Lemma 6.4(b), in the assumptions (i), (ii) in the proof of Lemma 8.1, in the first and in the last sentence of the proof of Lemma 9.1(a), at the beginning of the proof of Lemma 9.3, and in the definition of $`n_N`$ in Section 9.2. There only the definition of $`\Lambda_n^{\rm c}`$, (5.4), (5.6), (D.10), $`(a_j^-,a_j^+)\subset(\frac14a_j,2a_j)`$, $`\bar a_j>0`$ and $`K_{n+1}\le2^{m_{n+1}/(2M_0)}`$ are used; $`n_N`$ may depend on $`N`$ and $`ℒ`$. (In the proof of Lemma 6.4(b) $`\sum_{j\in\Lambda_{n,+}^{\rm f}}2.2a_j\le C2^{-(1.01+g)m_n}`$ by the definition of $`\Lambda_n^{\rm c}`$.)

The parallel note [S, Section S.4] contains such a sentence; together with its remarks on Lemmas 9.1 and 9.3 it names all these places except numbers 2 and 7.

**Finding 2 (D.2, definition of $`𝒜_n,𝒜_n'`$; not serious).** It should be said that for finite $`N`$ these sets are subsets of $`ℕ_N`$, as in [L, Section 5.2], while $`𝗐_n,𝗐_n'`$ are minima over all $`j\inℕ`$. The cases $`𝒜_n=ℕ_N`$ and $`𝒜_n\neqℕ_N`$ of Lemma 7.1 make sense only with this reading. *Suggested text:* "(as subsets of $`ℕ_N`$, if $`N`$ is finite)".

**Remark (where $`\alpha_*<1`$ is used).** In the third inequality of Lemma D.1(a), in Lemma D.1(d), in (D.11) (that is [S, Lemma S.3]) and in item (2) of the new Lemma 6.5. The assumption is stated in the theorem, so this is only information.

## 3. Section D.2

*The function $`\Gamma`$.* $`\bar a_j\ge2^{-x}A`$ means $`ℒ(\log j)\le x\log2`$, i.e. $`j\le2^{\Gamma(x)}`$. As $`ℒ`$ is convex with $`ℒ(0)=0`$, $`ℒ'\ge M_0>0`$, the function $`\Gamma`$ is concave, increasing, $`\Gamma(0)=0`$, and this gives (D.5). $`ℒ(t)\le C_*(1+t)^{1+\alpha_*}`$ gives the lower bound for $`2^{\Gamma(x)}`$. (D.6) follows from $`\Gamma'(x)=1/ℒ'(\Gamma(x)\log2)`$ and $`\Gamma(x)\log2\le x`$.

*Where (D.6) is needed.* Only in Lemma D.1(d). Concavity gives only upper bounds for the increments of $`\Gamma`$, and (d) needs the lower bound of $`\Gamma(y+0.005m_n)-\Gamma(y)`$. (a) uses the lower bound of $`2^\Gamma`$, and (b), (c) use only (D.5).

*Lemma D.1.*

* (a) $`m_n\ge(1+\mu)^nm_0`$ gives $`2^n\le(m_n/m_0)^{694}`$, so $`m_{n+1}/\delta_n\le2^7m_{n+1}^{695}`$. On the other side $`K_{n+1}\ge\exp\bigl(\frac12(m_{n+1}\log2/C_*)^{1/(1+\alpha_*)}-\frac12\bigr)`$, and the exponent $`1/(1+\alpha_*)`$ is larger than $`\frac12`$. The logarithm of $`(𝖬_n/\delta_n)^{𝖬_n}`$ is at most $`C(1+m_n)^{\alpha_*}(1+\log m_n)`$, so $`10^{-6}`$ in place of the constant $`10^{-5}`$ of [S] is justified.
* (b) Let $`y=\max(0,0.99(m_n-m_0)-3)`$. By (5.1) $`𝗐_n\ge2^{\Gamma(y)}`$, and $`\frac12m_{n+1}\le y+m_0+4`$ (check $`y>0`$ and $`y=0`$ separately). So $`\frac12\Gamma(m_{n+1})\le\Gamma(\frac12m_{n+1})\le\Gamma(y)+(m_0+4)/M_0`$.
* (c) The assumption gives $`\Gamma(y)<\frac12\Gamma(m_{n+1})+5`$. If $`y\ge\frac34m_{n+1}`$, then $`\Gamma(m_{n+1})<20`$ and $`K_{n+1}<2^{10}`$. Otherwise $`m_n\le4.2m_0+16`$ and $`K_{n+1}\le2^{(2.2m_0+9)/M_0}`$.
* (d) $`𝗐_n=\lfloor2^{\Gamma(y)}\rfloor+1\le2\cdot2^{\Gamma(y)}`$ with $`y=0.99m_n+\log_2A\ge0`$, $`𝗐_n'>2^{\Gamma(y+0.005m_n)}`$, and by (D.6) the difference of the two values of $`\Gamma`$ is at least $`0.005m_n/(C_*(1+m_n)^{\alpha_*})\ge3`$. So $`𝗐_n'>8\cdot2^{\Gamma(y)}\ge4𝗐_n`$.

*The case* $`ℒ(t)=Mt`$ ($`C_*=M`$, $`\alpha_*=0`$, $`s_j=1`$) gives $`\Gamma(x)=x/M`$, $`K_n=2^{m_n/(2M)}`$, $`𝖬_n=M`$, the same $`𝒜_n,\Lambda_n^{\rm c},𝗐_n`$, and (b), (d) are (6.10), (7.1). So [L] is recovered, up to two harmless differences: the threshold of $`𝒜_n'`$ is $`2^{-0.995m_n}`$ instead of $`2\cdot2^{-m_n}`$, and $`\tau_j`$ is about $`9A^{1/2}/j`$ instead of $`A^{1/2}/j`$. The assumption $`m_0\ge M^2`$ of [L] is used there at lines 1070, 1162–1164 and 1202 only, and all three places are replaced (lower bound of $`2^\Gamma`$, Lemma D.1(d), (c)).

## 4. Section D.3

*Mixture.* $`SU`$ has the density $`\int_t^\infty x^{-1}\,xe^{-x}dx=e^{-t}`$. Given $`S`$ and $`i`$, $`2^iU`$ is uniform on $`(\frac12,1]`$. So $`|\zeta_j|^2=2^iU`$ is uniform on this interval and independent of $`(S,i)`$, hence of $`s_j=2^{-i}S`$; the phase is uniform and independent of both. Therefore, given the sequence $`(s_j)`$, the numbers $`|q_j|^2`$ are independent and uniform on $`[\frac12a_j,a_j]`$, as claimed. (D.8) follows from $`|\gamma_j|^2\le s_j\le2|\gamma_j|^2`$; the exact values are $`𝐄s_j=\frac43`$, $`𝐄s_j^{-1/2}=(2+\sqrt2)\sqrt\pi/4\approx1.513`$.

*Small and large actions.* There is no uniform lower bound for $`|q_j|^2/\bar a_j`$; (G1) gives $`a_j\ge A^\epsilon j^{-1.1}\bar a_j`$ for all $`j`$ at the same time, and fails with a probability $`\le CA^\epsilon`$. The proof needs lower bounds only for the following modes: $`a_j\ge2^{-0.99002m_n}`$ for $`j\in𝒜_n`$, $`a_j\ge2^{-0.99502m_n}`$ for $`j\in𝒜_n'`$, and $`a_1\ge A^{1+\epsilon}`$. For all other modes only quotients occur ((D.14), (D.15)), and divisions by $`v_j^{1/2}\ge\frac12a_j^{1/2}`$ of quantities which are themselves proportional to $`a_j^{1/2}`$ (Lemma D.3), or for fixed $`j`$ (Proposition 9.5(c)). So modes with a tiny action do no harm. The large values are bounded by $`a_j\le A^{-\epsilon}j^{0.1}\bar a_j`$.

*(D.10).* $`s_{|j+d|}/s_j\le A^{-2\epsilon}|j+d|^{0.1}j^{1.1}`$ and $`|j+d|\le2j\langle d\rangle`$ give $`\tau_j\le CA^{1/2-\epsilon}j^{-0.4}`$. Correct.

*Lemma D.2.* $`𝐄(s_j^*)^{-1}\le1+\epsilon\log\frac1A+1.1\log j`$. $`𝐄\eta_j\le\sqrt2\cdot2`$ by independence and (D.8). $`\{j,|j+d|\}`$ and $`\{j',|j'+d|\}`$ can meet only for $`j'\in\{j,|j+d|,j-d,-j-d,-j-2d\}`$. So the variance of a block is $`\le C2^{-\beta}(\beta+\log\frac eA)`$, Minkowski's inequality allows the sum over $`d`$, and Chebyshev's inequality gives a total failure probability $`\le CA^{1/5}\log\frac eA\le A^{1/6}`$. Then $`\sum_{j\le Y}\tau_j\le CA^{1/2-1/10}\log(eY)\le A^{1/3}\log(eY)`$. Correct. (G2) is needed only for the density in Lemma 10.1, and (G3) only in Section 10.3.

*Reduction.* $`A^{\epsilon/2}+A^{0.0015}\le A^{10^{-6}}`$, as $`\epsilon/2=5\cdot10^{-6}`$. See Section 9 for the measurability.

*Lemma D.3.* I checked the hypotheses of the results which are quoted, and the proof of [L, Lemma 3.10] line by line with the new weights:

* *Domains.* At odd points $`|X_{(\pm j,\cdot)}|\le5(\frac12a_j)^{1/2}\le\frac5{\sqrt2}A^{(1-\epsilon)/2}j^{-M'/2}`$, and $`\frac5{\sqrt2}<4`$, $`\frac6{\sqrt2}<6`$. So $`𝔻^{(5)}\subset𝔻_{M',2\varpi}`$, $`𝔻^{(6)}\subset𝔻_{M',3\varpi}`$, and Lemma 3.10 applies with $`M'=M_0-0.1\ge8`$. Only (G1) is used.
* *(A).* By (2.5) the sign in $`c=\pm n+d`$ is determined by the charges. Taking the sum over both signs and $`d\to-d`$ one gets $`\sum_{d\ne-j}2\langle d\rangle^{-10}(s_{|j+d|}/s_j)^{1/2}`$; the term $`c=0`$ vanishes at odd points. [S, Lemma S.3] needs $`r\ge4`$, $`|n|\le|c|+\sum|o_i|`$, $`|o_i|\le|c|`$; all this is satisfied. Its proof is correct (I derived it again; a second proof of (A) without it is in Section 7). $`\frac12M'-\frac18M_0=\frac38M_0-0.05\ge\frac14M_0`$.
* *Gains.* The factors $`N_i^{-1}𝟏_{\{j<2N_i\}}`$, $`2/j`$, $`8/j`$ do not depend on the weights. For bad $`\lambda`$ all letters have modes $`\ge\frac12j`$, and the unused part $`-\frac18M_0+0.05`$ of the exponent of $`𝔬_1`$ gives $`C/j`$.
* *(B).* $`|X_{\bar{𝔫}}|\le6(\frac12a_j)^{1/2}`$, and the factor $`C/j`$ is paid by the "$`1+`$" in (D.9) (term $`d=0`$). (A) is paid by the second part of (D.9).
* *Total:* $`C\varpi^2A^{-1/2}\tau_j(\frac12a_j)^{1/2}=4CA^{1/2-\epsilon}\tau_j(\frac12a_j)^{1/2}\le A^{1/3}\tau_j(\frac12a_j)^{1/2}`$, and in the $`q`$-coordinates this is $`A^{1/3}\tau_ja_j^{1/2}`$. As $`A^{1/3}\tau_j\le1`$, the flows stay in $`𝔻^{(6)}`$. Only absolute values of coefficients are used, so monomials can be omitted.

So the lemma is true as stated, for real and for complex odd points.

## 5. Section D.4: all places of [L, Sections 5–10]

*How the list was made.* A search in lines 730–1546 of [L] for the amplitudes $`a_j`$ (with any index) and for $`M`$ gives 229 occurrences in 80 lines. I classified all of them. Then I read the text several times for implicit uses (active modes, $`𝗐_n`$, $`K_n`$, $`\Lambda_n^{\rm c}`$, "uniform", "annuli", "nonincreasing", $`v_j`$, powers of $`A`$). Finally I compared the result with the parallel lists for the circle in [K, Section 13.3] and [S, Section S.4]; the latter names five of the seven places of Finding 1 (all except numbers 2 and 7), with the same reasons. Constants $`C(f,M)`$, $`m_*(f,M)`$, $`A_*(f,M)`$ (lines 743, 904, 978, 1070, 1176, 1214, 1234, 1294, 1402, 1470, 1506) become $`C(f,C_*,\alpha_*)`$ etc.; this is stated in D.4.

Sections 2–4 of [L] contain no amplitude of the data. This was checked, too.

| Place in [L] (lines) | What is used there | Stated in D.4? | Is it right? |
|---|---|---|---|
| Section 5.1 (735–745) | $`K_n=2^{m_n/(2M)}`$, "$`m_0`$ large", $`m_0\ge M^2`$, $`C_1(f,M)`$ in (5.2) | yes (D.2) | Right. The other numbers and (5.2) do not contain $`M`$. |
| Section 5.2 (755–757) | $`a_j=Aj^{-M}`$; $`𝒜_n,𝒜_n',\Lambda_n^{\rm c}`$ | yes | Right: $`𝒜_n,𝒜_n'`$ by $`\bar a_j`$, $`\Lambda_n^{\rm c}`$ by $`a_j`$. The exponents in (D.13) are $`0.9900099`$, $`0.9950099`$, $`0.9899901`$, $`0.9899901`$ (rounded). |
| (5.4) (759–761) | $`j^{M-q}\le2^{1.0101m_n}`$ | yes | Right: $`1.0101/(M_0-0.1-q)\le1.1/M_0`$, and $`1.1\,q/M_0\le2\cdot10^{-7}`$. |
| After (5.4) (763) | $`𝒜_0=\emptyset`$, $`𝒜_n\subset\Lambda_n^{\rm c}\subset\Lambda_n`$, monotone in $`n`$ | yes | Right: $`0.99002<1.01`$, and (5.4). |
| (5.6) (775–777) | $`a_i/p_{n',i}\le2^{0.1m_{n'}}i^{-M+q/2}`$ | yes | Right: $`2^{0.1m_{n'}}\le i^{q/30}`$ for $`i>Y_{n'}`$. |
| Section 5.3 (783–785) | $`a_j^\pm`$ with $`A^{1/2}/j`$; $`v`$ uniform; $`𝗆(v)\le CA`$ | yes | Right: $`\tau_j`$ in place of $`A^{1/2}/j`$; $`CA^{1-\epsilon}`$. |
| (5.7) (787–789) | $`\frac14a_j\le\frac12(a_j^+-a_j^-)\le\frac12a_j`$; lower bound of $`b_{n,j}`$ on $`𝒜_n'`$ | yes | Right: $`\frac12(a_j^+-a_j^-)=\frac14a_j(1+3\tau_j)`$, and $`\frac142^{-0.99502m_n}\ge\frac122^{-m_n}`$. |
| (5.8), (5.9) (795–803) | $`0.1a_j\le J_j\le1.1a_j`$, $`J_j\ge8𝔲_j`$, far modes, spectators | yes | Right: only $`\Lambda_n^{\rm c}`$, $`(\frac14a_j,2a_j)`$, (5.6). |
| Lemma 5.1 (805–809) | (5.4), (5.6), $`\Lambda_n^{\rm c}`$ | yes | Right, unchanged. |
| Mixed systems, Lemma 5.2 (813–828) | $`r\ge2^{(3/(16q)-1.1/M)m_l}`$ for a close mode $`j'`$ | yes | Right with $`M_0`$: $`10q\,(3/(16q)-1.1/M_0)>1.87\ge1.6`$. |
| Polar units (830–834) | $`𝔲^{\rm a}\le\frac1{100}a_j`$, nonincreasing in $`n`$ | **not named** | True: for close modes $`𝔲_{n,j}=2^{-(1.01+2g)m_n}j^{-q}\le2^{-gm_n}a_j`$. |
| Lemma 5.3 (836–838) | $`R_j`$ monotone, slope $`\ge-M`$, $`C_R=M`$, $`A\ge2^{-(1.01+g)m_n}w'^{M-q}`$ | yes, new statement | Right, see 6.1. |
| (5.12), (5.13) (876–882) | $`\alpha=C_\alpha a_j^{1/2}`$, $`\lvert I_i\rvert\le A^{1/2}i^{-q/3}`$ | yes | Right: upper bounds; $`A^{(1-\epsilon)/2}\le A^{1/4}/C`$, $`A^{1-\epsilon}\le A^{1/2}/C`$. |
| Lemmas 5.4, 5.5 (862–890) | only (5.13) | yes | Right, unchanged. |
| Lemma 5.6(a) (904–916) | $`\alpha\lesssim2^{-0.495m_0}`$ | yes | Right: $`1.97998`$ and $`1.9597698`$, both $`>1.95`$. |
| Lemma 5.6(b) (918–924) | $`\alpha\lesssim2^{-0.495x^-}`$ for $`\kappa`$-letters | yes | Right, see 6.2. |
| Lemma 5.6(c) (926–930) | two further letters give $`2^{-0.99m_0}`$ | yes | Right: $`0.98999>0.98`$, and $`1.6>1.59998`$ pays the powers of $`Y_l`$. |
| Lemma 5.6(d) (932–938) | only (5.12) | yes | Right, unchanged. |
| Section 6.1 (946, 972) | weak and strong by $`𝒜_n`$; $`\frac1{100}a_h\le\frac1{25}v_h`$ | first part yes (D.2), second part **not named** ("Nothing else changes") | True: $`v_h\ge\frac14a_h`$. |
| Lemma 6.2 (984–1006) | no $`a_j`$ | yes | Right. |
| Lemma 6.3 (1008–1030) | $`1.1a_j`$, $`2.2a_i\le2.2i^{-M/2}p_{n',i}`$, $`\lvert m\rvert\le CA+𝔲_{n,*}`$ | yes | Right. |
| (6.10) (1034–1038) | $`𝗐_n^M\ge\dots`$, $`K_{n+1}\le\dots`$ | yes | Right: Lemma D.1(b). |
| Lemma 6.4(a) (1048–1052) | $`\sum_i\min(2^{-m_{n+1}},Ai^{-M})`$, $`K_{n+1}`$ | yes | Right: $`1/(M_0-0.1)\le1.1/M_0`$; total $`2^{-(1-1.6/M_0)m_{n+1}}\ll\chi_{n+1}`$. |
| Lemma 6.4(b) (1054–1058) | $`2K_{n+1}Y_n(\lvert b\rvert+1)\le D_n^{1/2}`$; $`\sum_{\rm far}2.2a_j\le C2^{-1.01m_n}`$ | **not named** | True: Lemma D.1(a) gives $`K_{n+1}\le2^{m_{n+1}/(2M_0)}`$; the sum by the definition of $`\Lambda_n^{\rm c}`$ (Finding 1). |
| Lemma 6.4(c) (1060) | inactive modes are $`\ge𝗐_n`$ | yes (D.2) | Right, because $`𝒜_n=\{j<𝗐_n\}`$ is defined by the monotone numbers $`\bar a_j`$. |
| Lemma 6.5 (1062–1088) | order of the $`a_j`$, $`I_1\ge0.45A`$, $`A^2\ge\dots`$, (6.11) | yes, new statement | Right, see 6.3 and Section 7. |
| (6.12), (6.13), Section 6.5 (1090–1128) | no $`a_j`$ | – | Unchanged. |
| Section 6.6 (1132) | Lemma 5.3 | yes | Right: $`-0.0368+2.3\cdot10^{-5}+10^{-7}<-0.0367`$. |
| Section 6.6 (1148–1156) | $`𝔲_l\ge𝔲_h`$, $`𝔲_n^{\rm a-}\ge𝔲_hh/Y_n`$, $`a_hh\le AY_n^{1-M}`$, $`𝔲_h\le2^{-1.01m_n}`$ | yes, (D.15) | Right, see 6.4. |
| (7.1) (1162–1164) | $`𝗐'`$, $`m_0\ge M^2`$ | yes | Right: Lemma D.1(d). |
| (7.2), Lemma 7.1, cases (1), (2) (1170–1200) | $`𝒜_n=\{j<𝗐\}`$, $`𝒜_n'=\{j<𝗐'\}`$, $`𝗐'\ge4𝗐`$, $`K_{n+1}/𝗐\le\frac1{32}`$ | yes ("nothing else changes") | Right: only these properties are used. |
| Lemma 7.1, case (3) (1202) | $`5M`$, $`11M`$, $`K_{n+1}\le2^{1.02m_0/M+7}`$ | yes | Right: Lemma D.1(c). |
| Lemma 7.1, the measure (1208) | uniform $`v`$, $`b_{n,i}\ge\frac122^{-m_n}`$ for $`i\in𝒜_n'`$ | yes | Right, (D.13). The constant $`\frac{32}{\lvert b\rvert}`$ does not change. |
| Lemma 7.2 (1214–1228) | active modes, (5.7) | yes ("nothing else changes") | Right. |
| Lemma 8.1, assumptions (i), (ii) (1240–1242) | (5.6), $`J_j\le1.1a_j`$ | **not named** (covered by the sentence on Lemma 5.1 and by (5.6)) | True: as for Lemma 5.1. |
| (8.1) (1244–1246) | $`a_j<2^{-0.99x^-}`$ for $`\kappa`$-letters | yes | Right, see 6.5. |
| Rest of Lemma 8.1, (8.2), (8.3) (1248–1288) | no $`a_j`$ | – | Unchanged (they use only $`G`$ and the units). |
| Proposition 8.2 (1294–1306) | $`\delta_nK_{n+1}\ge m_{n+1}^2`$ | yes | Right: $`m_{n+1}`$ is enough, $`e^{-3.2m_{n+1}}`$ is much smaller than $`2^{-0.87\Delta_n}`$. |
| Lemma 8.3 (1310) | $`\frac12a_j\le2^{-m_{n'}}`$ for $`j>2^{m_n/M}`$ | yes | Right: $`2^{m_n/(M_0-0.1)}\le Y_n`$. |
| (9.1), (9.2) (1316–1324) | loss in Lemma 5.3 | yes | Right: the spare factor is $`2^{0.0495m_0}`$ for $`m_n\le2m_0`$, and larger powers of $`2^{m_n}`$ after that. |
| Lemma 9.1 (1334–1348) | $`𝔲_ll\le Y_n𝔲_n^{\rm a-}`$; $`I_i+0.6𝔲_{n,i}<p_{n,i}`$ $`(i\in S_n)`$; $`\sum_{S_n}𝔲_l\le𝔲_{n,*}`$ | first part yes, the other two **not named** (covered by (5.9) and the rule for upper bounds) | Right, see 6.4. $`0.006\,a_i\le i^{-M_0/2}p_{n,i}`$; $`\sum_{l>Y_n}a_l\le CA^{1-\epsilon}Y_n^{-M_0+1.1}`$. |
| Lemma 9.2 (1354–1368) | $`\frac1{100}a_h`$ as units at $`n=0`$ | yes | Right, unchanged. |
| Lemma 9.3 (1372–1380) | $`𝔲_{n,h}\le2^{-1.01m_n}h^{-q}`$; $`\lvert m\rvert\le CA`$ | second part yes, first part **not named** | True: outside $`\Lambda_n^{\rm c}`$ by its definition, also for spectators. |
| $`n_N`$ (1382) | all modes become active | **not named** | True, since $`\bar a_j>0`$; $`n_N`$ depends on $`N,ℒ`$, which is allowed. |
| Lemmas 9.4, 9.6 (1384–1390, 1452–1454) | no $`a_j`$; $`K_{n+1}`$ | yes | Right. |
| Proposition 9.5(a) (1420–1440) | $`𝔻_{M,\varpi}`$, $`𝔻_{M/2,\varpi}`$, $`N^{-M/8}`$ | yes | Right with $`M'`$, $`\varpi=2A^{(1-\epsilon)/2}`$: $`\frac14M'>\frac18M_0`$. |
| Proposition 9.5(b) (1442–1446) | $`\lvert\zeta_{𝔫}\rvert\le CA^{3/2}\langle𝔫\rangle^{-M/2-1}`$, $`v_j^{1/2}\ge\frac12A^{1/2}j^{-M/2}`$ | yes | Right, see 6.6. This place really needs Lemma D.3. |
| Proposition 9.5(c) (1448) | $`4a_l^{1/2}\le4L^{-M/4}A^{1/2}l^{-M/4}`$, division by $`v_j^{1/2}`$ | yes | Right; $`\varepsilon_j(L)`$ may depend on $`s,ℒ`$, as $`s`$ is fixed when it is used. |
| Section 10, the data (1458) | $`𝒰`$, $`𝐪`$ uniform in $`𝒰`$ | yes | Right for fixed $`s`$. |
| (10.1) (1462–1466) | $`\lvert𝗊_j-𝐪_j\rvert\le CA^{3/2}j^{-M/2-1}`$ | yes | Right: $`2A^{1/3}\tau_j+A^{2/3}\tau_j^2\le3A^{1/3}\tau_j<\frac12\tau_j`$. |
| Lemma 10.1, approximation (1476) | $`M`$, $`\frac M2`$, $`\varpi=2A^{1/2}`$, $`(\frac12a_n)^{1/2}<\frac12\varpi n^{-M/2}`$ | yes | Right with $`M'`$ and the new $`\varpi`$. |
| Lemma 10.1, (10.2), injectivity, determinant (1482–1492) | $`CA/\langle𝔫\rangle`$ | yes, (D.16) | Right, see 6.7. |
| Lemma 10.1, density (1490–1494) | $`\frac2{\pi a_j}`$, areas $`\frac{\pi a_j}2(1+3A^{1/2}/j)`$ | yes | Right: $`\frac{\pi a_j}2(1+3\tau_j)`$, and (G2). |
| Section 10.2 (1498–1510) | $`n_\iota`$, $`L_\iota<𝗐_n`$, $`(eY_n)^{A^{1/3}}`$ | yes | Right: $`n_\iota`$ depends on $`ℒ`$, not on $`s`$; $`(eY_n)^{A^{1/4}}`$ is enough. |
| Section 10.3 (1514–1546) | $`𝔻_{M/2,1}`$, $`\sum j^{2\sigma}a_j`$, $`3a_j^{1/2}`$, $`N_r^{-M/8}`$, $`\frac{M-1}2`$ | yes | Right: $`𝔻_{M'/2,1}`$, (G3). |

The claim of D.4 that the order of the $`a_j`$ is used only in Lemma 5.3, Lemma 6.5, Section 6.6, Lemma 9.1 and for $`𝒜_n,𝒜_n'`$ is correct. It is nowhere used that $`\Lambda_n^{\rm c}`$ is an interval, or that close modes are lower than far modes.

## 6. Comments on the delicate entries

**6.1. The new Lemma 5.3.** (D.12): in the proof of Lemma 4.6(b) $`C_R`$ occurs only in $`r^{sC_R}`$, and $`r^{C_R}\le(C_R/(e\delta))^{C_R}e^{\delta r}`$; $`C`$ and $`c_3`$ are absolute. This matters, because $`C_R=𝖬_n`$ is unbounded in $`n`$. (4.10) for $`w'\ge w/r`$: (i) $`j`$ close: $`R_j=1`$. (ii) $`j,j'`$ far, $`w'\le w`$: the quotient of the $`\bar a`$ is $`\le r^{𝖬_n}`$, and $`u_n(w)\le u_n(w')`$. (iii) $`j,j'`$ far, $`w'\ge w`$: the quotient is $`\le(w'/w)^{-M_0+q}\le1`$. (iv) $`j`$ far, $`j'`$ close: $`a_{w'}\ge2^{-(1.01+g)m_n}w'^{-q}`$, $`u_n(w)\le2^{-1.01m_n}`$, and $`\frac1{100}w'^{-q}\ge2^{-gm_n}`$ by (5.4). In (ii)–(iv) the quotient $`s_{w'}/s_w\le A^{-2\epsilon}Y_n^{1.2}`$ is contained in $`C_L`$. Finally $`1.98\epsilon m_0+0.006\epsilon m_n+6\epsilon\le3\epsilon m_n`$. The other assumptions: $`R_j\le\frac1{100}2^{-gm_n}\le c_3`$, and $`0.118a_j\le J_j\le1.05a_j`$ gives $`8\widetilde{𝔲}_j\le\widetilde J_j\le200\widetilde{𝔲}_j`$.

**6.2. Lemma 5.6(b), $`|\kappa|=4`$.** This is the smallest margin in D.4. $`1.97998/1.001-1.0102002=0.9678018`$, so the exponent is $`\le-(0.98999m_0+0.9678x)+C`$. At $`x=2m_0`$ the first claimed inequality has the reserve $`0.00559m_0`$, and at $`x=2.103m_0`$ the second one has the reserve $`0.00798m_0`$, in addition to the stated $`0.06m_0`$, $`0.01m_0`$. Both are correct.

**6.3. The new Lemma 6.5.**

* The mode $`a`$ is not active: $`\bar a_a<2^{-2.079m_0}`$, $`\bar a_a/A\le2^{-1.089m_0+3}`$, $`a\ge2^{\Gamma(1.08m_0)}\to\infty`$, $`a^{M_0}\le1/\bar a_a`$. For $`l\ge a`$ $`I_l\le2.2A^{-\epsilon}a^{0.1}\bar a_a`$, and this needs no order of the $`a_l`$.
* $`I_1\ge0.95\cdot\frac12(1-A^{1/3})a_1\ge0.45A^{1+\epsilon}`$. $`A^{2+2\epsilon}\ge2^{-1.98002m_0-7}`$.
* Negligible: $`A^{-\epsilon}a^7\bar a_a\le2^{-2.07m_0}`$, and $`2.07>1.98002+0.01`$.
* (1): $`\frac14\cdot0.45^2=0.0506>\frac1{22}`$. (3.20) holds for every $`l<a`$ separately, so $`\sum_j\kappa_j\sum_{l<a}I_l^2G_l(j^2)\ge2I_1^2\,\kappa\cdot z`$ for arbitrary $`I_l\ge0`$. The other terms contain a factor $`I_l`$ with $`l\ge a`$.
* (2): see Section 7. (3), (4): $`r\ge8`$, so three pairs remain, and Lemma 5.4(c) gives $`C(f)A^{3-3\epsilon}\kappa\cdot z`$.
* The parts $`e_{n'}`$ contain no $`a_j`$: $`2^{-2.2m_0}\kappa\cdot z`$.
* End: $`\frac{b^2}{50}A^{2+2\epsilon}Y_n^{-4}\ge2^{-1.991m_0}Y_n^{-4}`$, $`(1.0008-1.2\cdot10^{-7})\cdot2.1>2.1016>1.991`$, and $`(1-\frac\mu8)(1+\mu)=1.000874875>1.0008`$.

**6.4. (D.15), Section 6.6, Lemma 9.1.** For far $`l`$ $`𝔲_hh^2/𝔲_l\le A^{-2\epsilon}h^{2.1}|l|^{1.1}(|l|/h)^{M_0}\le A^{-2\epsilon}|l|^{3.2}`$. For close $`l`$ and $`𝔲_n^-`$: $`a_hh^2\le Y_n^{-M_0/2}\le2^{-1.6m_n}`$. As $`𝔲_n^{\rm a-}`$ is the minimum of these numbers, the second inequality follows. Entries of $`\Delta`$ for $`h\in S_n`$: $`\varepsilon'/(𝔲_lh)\le A^{-2\epsilon}Y_n^4\varepsilon'/(𝔲_hh^3)`$, $`\varepsilon'/(𝔲_n^{\rm a-}d_{hl})\le A^{-2\epsilon}Y_n^4\varepsilon'/(𝔲_hh^2d_{hl})`$, and $`h^2d_{hl}\ge\frac12l`$. So the bounds in D.4 are right, and in (6.2) the total exponent is about $`-0.3598`$, which is less than $`-0.3`$. In Lemma 9.1 the normalized entries are $`\le A^{-2\epsilon}Y_n^4\varepsilon'l^{-3}`$ ($`h\in\Lambda_n,l\in S_n`$), $`\le\varepsilon'`$ ($`h\in S_n,l\in\Lambda_n`$) and $`\le A^{-2\epsilon}Y_n^4\varepsilon'/(l^2d_{hl})`$ ($`h,l\in S_n`$), in accordance with D.4.

**6.5. (8.1).** First case: $`0.494995x^-\le\frac12(1.01+g+2\cdot10^{-7})x'=0.5050501x'`$, so $`0.495x^--0.505x'\le5.52\cdot10^{-5}x\le10^{-4}x`$. The second case contains no $`a_j`$. Third case: the additional exponent is at most $`5.1\cdot10^{-6}x`$. The definition of $`G`$ and (8.2) do not change.

**6.6. Proposition 9.5(b).** Here a bound of $`\Xi-\mathrm{id}`$ by powers of $`j`$ would not be enough, as $`v_j`$ can be much smaller than $`A^{1-\epsilon}j^{-M_0}`$. Lemma D.3 gives $`|\zeta_j|/v_j^{1/2}\le2A^{1/3}\tau_j\le2A^{2/3}`$. The points $`𝒯(\theta)`$ belong to $`𝔻^{(2)}`$, as $`|𝒯_j|\le1.1a_j^{1/2}`$. In Cauchy's estimate the point $`X+z(X'-X)/\tau`$, $`|z|\le3`$, stays in $`𝔻^{(5)}`$. Together $`|g_j|\le CA^{0.55}+2A^{3/2}+2A^{2/3}\le A^{1/2}`$, and the same for the Lipschitz constant.

**6.7. Lemma 10.1.** For $`|X_{𝔠}|\le2a_{𝔠}^{1/2}`$ the point $`X+z(a_{𝔠}^{1/2}e^{\mathrm i\varphi_{𝔠}})_{𝔠}`$, $`|z|\le3`$, belongs to $`𝔻^{(5)}`$ (in the $`q`$-coordinates), and there $`|𝐦|\le CA^{1-\epsilon}<\frac12`$; this gives (D.16). The Lipschitz constant of $`\tau-\mathrm{id}`$ is $`\le A^{2/3}<1`$ on $`\{|𝗊_j|^2\le2a_j\}`$. The proof of volume preservation and Jacobi's identity do not see the $`a_j`$. The product of the factors is $`\le\prod_{j\le Y}(1-A^{1/3}\tau_j)^{-2}(1+3\tau_j)\le\exp(4\sum_{j\le Y}\tau_j)\le(eY)^{4A^{1/3}}`$ by (G2).

## 7. A second derivation of the most critical step

I consider the new Lemma 6.5 as the most critical step of D.4, and in it item (2), the mirrored pairs. There the size of low modes has to be compared with $`\bar a_a`$, and for general $`ℒ`$ this costs a factor which grows with $`r`$. The following proof uses neither Lemma 5.4(a) nor Young's inequality in $`r`$.

**Lemma R.** *Let $`0\le m\le\frac12M_0`$ and $`G(l)=ℒ(\log l)-m\log l`$ for real $`l\ge1`$. Then $`G`$ is nondecreasing, $`G(1)=0`$, and $`G(l_1+l_2)\le G(l_1)+G(l_2)+C`$ for $`l_1\ge l_2\ge1`$, with $`C=C(C_*,\alpha_*)`$.*

*Proof.* The derivative with respect to $`\log l`$ is $`\ge\frac12M_0`$. By (D.1) $`G(l_1+l_2)-G(l_1)\le C_*(1+\log2l_1)^{\alpha_*}\log(1+l_2/l_1)`$. If $`l_2\ge l_1^{1/2}`$, this is at most $`C_*(2+2\log l_2)^{\alpha_*}\log2\le\frac12M_0\log l_2+C\le G(l_2)+C`$, because $`\alpha_*<1`$. If $`l_2<l_1^{1/2}`$, it is at most $`C_*(2+\log l_1)^{\alpha_*}l_1^{-1/2}\le C`$. ∎

*Consequence.* If $`l_1,\dots,l_p\ge1`$ and $`l_1+\dots+l_p\ge a\ge1`$, then $`G(a)\le\sum G(l_i)+(p-1)C`$, i.e.

```math
\prod_{i=1}^p\frac{\bar a_{l_i}}A\le C^p\,a^m\,\frac{\bar a_a}A\,\prod_{i=1}^pl_i^{-m}. \qquad(R)
```

*Item (2).* Let $`\lambda=\lambda'+`$ a mirrored pair of the mode $`j\in\,\mathrm{supp}\,\kappa`$, $`j\ge a`$, $`|\lambda|=r\ge6`$, $`\kappa(\lambda)=0`$. Then $`\kappa(\lambda')=0`$. So $`\lambda'`$ can be divided into $`p=\frac{r-2}2\ge2`$ true or mirrored pairs of modes $`l_1,\dots,l_p\ge1`$. A true pair has the momentum $`0`$, a mirrored pair $`\pm2l_i`$, and $`\lambda'`$ has the momentum $`\pm2j`$; hence $`\sum l_i\ge j\ge a`$. With $`|X_{\pm l}|^2=\frac12I_l\le1.1A^{-\epsilon}l^{0.1}\bar a_l`$ and (R) for $`m=4`$

```math
|X^{\lambda'}|\le(CA^{1-\epsilon})^p\,a^4\,\frac{\bar a_a}A\prod_{𝔠\in\lambda'}\langle𝔠\rangle^{-1.95}.
```

The sum over all ordered $`(r-2)`$-tuples of letters converges, and no factorial appears. By (5.11) the sum of all these terms is at most $`\sum_{p\ge2}C(f)^p(CA^{1-\epsilon})^pa^4\bar a_a/A\le C(f,C_*,\alpha_*)A^{1-2\epsilon}a^4\bar a_a`$. As $`a^4\le2a^8\kappa\cdot z`$ and $`a^8\bar a_a\le\bar a_a^{1-8/M_0}\le2^{-2.078m_0}`$, while $`A^{1+4\epsilon}\ge2^{-0.9901m_0-4}`$, this is negligible in the sense of D.4. The result agrees with the bound $`CA^{1-2\epsilon}a^{2.1}\bar a_a`$ of [D] up to a harmless power of $`a`$. ∎

*The same lemma gives a second proof of part (A) of Lemma D.3 without [S, Lemma S.3].* Apply (R) with $`m=42`$ to the $`r-1`$ numbers $`|c|,|o_1|,\dots,|o_{r-2}|\ge1`$ (the mode $`0`$ vanishes at odd points), whose sum is $`\ge j=|n|`$, and use $`j\le(r-1)|c|`$: $`(\bar a_{|c|}/\bar a_j)\prod_i(\bar a_{|o_i|}/A)\le C^rr^{42}\prod_i|o_i|^{-42}`$. Hence on $`𝔻^{(6)}`$

```math
|X_{𝔠}|\prod_i|X_{𝔬_i}|\le C^r\Bigl(\frac{s_{|c|}}{s_j}\Bigr)^{1/2}(\tfrac12a_j)^{1/2}(A^{1-\epsilon})^{(r-2)/2}r^{21}\prod_i|o_i|^{-20.95},
```

and with $`\langle d\rangle\le r\prod\langle o_i\rangle`$ the sum over the $`(𝔬_i)`$ with given $`d`$ is $`\le C^rr^{31}\langle d\rangle^{-10}(A^{1-\epsilon})^{(r-2)/2}(\frac12a_j)^{1/2}(s_{|c|}/s_j)^{1/2}`$; a factor $`|o_1|^{-1}\le2/j`$ is still available for bad $`\lambda`$. This is the estimate of [D].

## 8. Measure estimates

* *Law of the actions.* For fixed $`s`$ the law of $`𝐪`$ is uniform on $`𝒰`$. The density of $`(𝗊_j)_{j\le Y}`$ is at most $`(eY)^{A^{1/4}}`$ times the uniform density on $`\prod_{j\le Y}\{a_j^-<|q_j|^2<a_j^+\}`$ (6.7). The $`\tau_j`$ can be large relative to $`1/j`$ for single modes with a small $`s_j`$; only their sum enters, and this is the reason for (G2).
* *Small divisors for modes with tiny actions.* In Lemma 7.1 only modes of $`𝒜_n'`$ are moved. There $`a_j\ge2^{-0.99502m_n}`$, so the interval of $`v_j`$ in a box of generation $`n`$ has at least the length $`2^{-m_n}`$, and the bound $`\frac{32}{|b|}2^{m_n}\chi`$ holds with the same constant. A mode with a small $`s_j`$ can become close later than its neighbours, but it is active by definition as soon as $`\bar a_j\ge2^{-0.99m_n}`$, and then (D.13) shows that it is also close. If all modes of $`\mathrm{supp}\,\kappa`$ are inactive, no probability is needed (Lemmas 6.4(c), 6.5).
* *Sum over $`n`$.* $`ℙ_{\rm unif}(𝔅_n)\le2\cdot2^{-0.005m_n}`$ as in [L], and the density costs $`(eY_n)^{A^{1/4}}\le2^{10^{-5}m_n}`$. So $`\sum_{n\ge1}2^{-0.0049m_n}\le\frac12A^{0.0015}`$ (compare $`0.0049`$ with $`0.0015\cdot0.99=0.001485`$). The second sum over $`\iota`$ is $`\le CA`$.
* *Exponents.* (i): $`1-A^{0.0015}\ge1-A^{1/1000}`$, and $`s_j=1`$ satisfies (G1)–(G3). (ii): $`A^{\epsilon/2}+A^{0.0015}\le A^{10^{-6}}`$, because $`\epsilon/2=5\cdot10^{-6}`$. Both are correct. The loss from $`\frac1{1000}`$ to $`10^{-6}`$ comes only from the failure of (G1).

## 9. Almost all $`(\gamma_j)`$, continuity, smoothness

* *Fubini.* The set of the initial values with (a)–(c) is the projection of a Borel set: the conditions are closed, except $`k\cdot\widehat\omega\ne0`$, $`v_j>0`$ and the injectivity of $`𝒦`$, which are countable intersections of open conditions. $`\bigcap_\sigma C(𝕋^{ℕ},H^\sigma)`$ with $`\sigma<\frac{M_\infty-1}2`$ is a Polish space (a sequence of $`\sigma`$ is enough). So the set is analytic and universally measurable, and Fubini's theorem applies. The threshold $`A_*`$ in (R) does not depend on $`s`$; this is necessary here, and it is true, because all constants use only (G1)–(G3). Quantities which depend on $`s`$, $`ℒ`$ or $`N`$ ($`\varepsilon_j(L)`$, $`n_\iota`$, $`n_N`$) are used only in limits for fixed $`s`$, $`ℒ`$, $`N`$.
* *Borel–Cantelli.* For fixed $`ℒ`$ and the same $`(\gamma_j)`$ for all $`A=2^{-l}`$ the probabilities of failure are $`\le2^{-10^{-6}l}`$, and their sum is finite. Correct. The text does not claim more (for instance nothing for all small $`A`$ at the same time).
* *Continuity.* $`|𝒦_j^{(r)}|\le3a_j^{1/2}`$ and (G3) give uniform convergence in $`H^\sigma`$ for all $`\sigma<\frac{M_\infty-1}2`$; so $`𝒦`$ is continuous into $`H^\sigma`$, and injective by the Lipschitz estimate. If $`M_\infty=\infty`$, $`𝒦`$ is continuous into $`C^\infty_{\rm odd}`$ with its Fréchet topology, and the tori are compact there. (The theorem claims continuity of $`𝒦`$, not smoothness in $`\theta`$.)
* *Norms.* From (1.5) for two points of the torus the squares of the norms have a quotient $`\le1+5A^{1/2}`$, so the norms change at most by the factor $`1+3A^{1/2}`$.
* *D.1.* [P, Section 4.1] proves global existence and $`\|u(t)\|_{H^1}\le2r_0`$ for small data in $`H^1`$; odd functions are invariant. For Theorem D1 only uniqueness in $`H^1`$ is needed. The three examples satisfy (D.1); for the example with $`\log\log\log`$ every $`\alpha_*>0`$ is allowed.

## 10. Attempts to break the statements; numerics

Numerical evidence is not proof; it was used only to look for mistakes. All programs are in `checks/nls-interval-addenda-audit-1`.

| Script | What was tested | Result |
|---|---|---|
| `exponents.py` | about 60 exponents and margins of D.2–D.4 in exact rational arithmetic | all correct |
| `lemmaD1.py` | Lemma D.1 (a)–(d) for all generations $`n\le4000`$, $`m_0`$ from $`10^{31}`$ to $`10^{240}`$, several $`ℒ`$, also with large jumps of $`ℒ'`$ at the critical arguments | no violation |
| `logscale.py` | (D.13), (5.4), (5.6), (4.10) with the constants of the new Lemma 5.3, (D.15), the inequalities of Lemma 6.5, with extreme $`s_j`$ allowed by (G1); 4000 samples in each of 20 cases | no violation |
| `quad.py` | exact arithmetic, 21740 quadruples ($`a\le60`$, $`b\le400`$): $`\kappa\cdot z\ge\frac12a^{-4}`$, (3.20), the formula for $`\partial_j𝒵`$; a model of Lemma 6.5(1) with random $`s_l`$ | no violation; smallest quotient in (3.20) is $`2.0018`$ |
| `mc.py` | mixture, (D.8), (G2), $`6\cdot10^6`$ samples | consistent |
| `subadd.py` | Lemma R with $`M_0=6`$ | consistent |
| `convex_example.py` | convexity of the $`\log\log\log`$ example | consistent |
| `lemmaD3_toy.py` | the first order displacement by $`F_{(1)}`$ for odd data with toy exponents $`6`$, $`9`$, with single $`s_j`$ changed by factors $`10^{\pm8}`$ to $`10^{\pm14}`$ | divided by $`\tau_ja_j^{1/2}`$ it stays bounded, divided by $`a_j^{1/2}/j`$ it does not; so $`\tau_j`$ is the right weight |

Other attempts: $`s_1`$ as small as (G1) allows (this is the reason for $`A^{2+2\epsilon}`$ in Lemma 6.5, and it is taken into account); a low mode with a very small $`s_j`$, which is far while higher modes are close (allowed, see 6.1 (iii), (iv) and Finding 1, number 3); the largest $`s_h`$ for a spectator $`h`$ just above $`Y_n`$ and the smallest $`s_l`$ for $`l`$ just below $`Y_n`$ (this is the worst case of (D.15), and the factor $`A^{-2\epsilon}Y_n^4`$ covers it); jumps of $`ℒ'`$ between $`M_0`$ and the upper bound in (D.1) at the arguments which matter for $`𝗐_n,𝗐_n',K_{n+1}`$; $`\alpha_*=0`$; $`\alpha_*`$ near $`1`$; $`n=0`$, $`n=1`$; small $`N`$. None of them gives a contradiction.

## 11. Remarks on the other parts

* *[L]:* I took its statements as given, but I read all of it. I found no error.
* *D.5, D.6:* read once (they are the subject of another report). I noticed nothing wrong, except the point on D.6, item 2, which the author had already corrected.
* *[N]:* read once (it is the subject of another report). I checked quickly the reduction in N.2, the counting arguments for Lemma 7.1 in N.2 and N.3, (N.3) and (N.4). I noticed nothing wrong.

## 12. What this audit does not say

I checked the proof of Theorem D1 relative to the statements of [L, Sections 2–10], [S, Lemmas S.1, S.3], [K, Section 13.1] and [P, Section 4.1]. The first two lemmas and the measurability argument were derived again; for [L] I rely on the other audits, although I found no error in it. Theorem D2 and Theorem N1 were not audited here. The audit was made by one AI system.
