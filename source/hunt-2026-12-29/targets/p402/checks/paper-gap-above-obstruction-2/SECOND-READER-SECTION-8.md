*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. It was started by auditor B (`AUDIT-PAPER-GAP-ABOVE-OBSTRUCTION-2.md`) as a second reader of Section 8 and got only the .tex of version 1 (here called `paper.tex`, sha256 08c927f9…) and a list of questions, not the notes or the opinion of auditor B. Remarks of auditor B: its finding F1 and its remarks R1, R2 are finding F7 in `AUDIT-PAPER-GAP-ABOVE-OBSTRUCTION-2.md`; the notation $`\check P_A`$ of its remark R3 is explained in line 776 of the .tex.*

# Second reader's report on Section 8, "Bad windows"

Object: `paper.tex`, lines 904–1001 (Proposition 8.1 and its proof). Read on 31 December 2026. I read no other file and made no web search. Taken as given: Sections 2, 3, 4, 6 and Theorem 2.

## 1. Verdicts

| Item | Lines | Verdict |
|---|---|---|
| Proposition 8.1, statement and proof | 927–999 | **VALID** |
| Formula (8.1) | 948–950 | **VALID** |
| Formula (8.2) | 958–963 | **VALID** |
| Formula (8.3) | 971–973 | **VALID** |
| Formula (8.4) | 986–988 | **VALID** |
| Text of Subsection 8.1 (the only subsection), with the introduction and the closing remark | 904–1001 | **VALID WITH MINOR FIXES**: one sentence in line 1001; lines 904–999 need no change |

I found no gap. The proof is complete as written. In Sections 9–15, what is used of Proposition 8.1 is what has been proved (part 5 below).

## 2. Findings

**F1. Line 1001, closing remark. Cosmetic; nothing depends on it.** The text says: "In the words $`𝐦\in𝖥`$ the blocks $`b_h`$ need not come from the same path of $`𝒬`$". Taken literally this contradicts (ii): by (i) the sets $`𝖣(𝐦)`$, $`𝖣'(𝐦)`$ are not empty, so some $`(y;l,𝐦,R)`$ is in $`𝒬`$, and all blocks of $`𝐦`$ come from this one path. What is meant is that the blocks are *chosen* independently. Corrected text, which repairs this completely:

> The blocks $`b_h`$ of a word $`𝐦\in𝖥`$ are chosen independently of each other, each one from some path of $`𝒬`$ with the same $`A`$. That the composed word again belongs to paths of $`𝒬`$ is the product structure, that is, (ii).

**Optional remarks on presentation. These are not errors.**

- R1, lines 947–949. If $`A`$ does not occur in $`𝒬`$, then $`𝖡_h(A)=\emptyset`$ and $`𝔼_A`$ is not defined. One may add: "$`A`$ runs through the tuples that occur for paths in $`𝒬`$; for all other $`𝐦`$ the integral is $`0`$."
- R2, line 947. (4.2) gives only $`𝗆(𝖡_h)\ge c`$. The upper bound is $`𝗆_a(𝖶_a)\le C`$ from Section 4.2. The set $`𝖡_h`$ also depends on $`A`$, through $`q_{a_{h-1}}`$ and $`p_{a_h}`$.
- R3, line 964. The normalised restrictions need $`\mu(Y_A),\mu(X_A)>0`$. This is true for every $`A`$ that occurs. The prescribed functions do not depend on $`y`$, so $`𝒫_A^-`$ contains with $`(y_0,l)`$ all $`(y,l)`$ with $`y\in\Lambda`$, $`|y-p_{e_1}|\ge c_\Gamma`$, a set of positive measure for small $`c_\Gamma`$. And $`X_A`$ contains some $`\Lambda\cap B(p_R,C_2r^{n-v})`$. The notation $`\check P_A`$ (image of $`P_A`$ under $`\xi\mapsto-\xi`$) is not explained; line 989 makes it clear.

## 3. The proof, derived again

**3.0 Order of the choices.** $`\beta\to\varkappa(d,\beta)\to\varpi\to(k,\varepsilon_5,\varepsilon_6)\to c_*\to K\to N_0\to T`$. The constant $`C_0`$ needed for Theorem 2 depends on $`\Gamma,N_0,k`$. This is not circular, because in Theorem 2 only $`M_0`$ depends on $`C_0`$.

**3.1 Splittings (908–925).** A splitting needs $`(2k+1)\cdot6K'=(12k+6)K'`$ letters; the window has $`N_0-K'`$. As $`K'\le3K`$, $`(12k+7)K'\le(36k+21)K\le57kK\le100kK\le N_0`$. Two different sets among $`(-\infty,u],𝖨_1,\dots,𝖨_k,(v,\infty)`$ are separated by at least $`6K'`$ letters. So every range with at most $`6K'+1`$ letters is compatible with every splitting, in particular the adjacency conditions (2 letters).

*Admissibility.* $`𝒬^-`$ collects the conditions on $`(y,l,𝐦)`$, $`𝒬^+`$ those on $`(𝐦,R)`$. No adjacency condition involves $`l`$ and $`R`$ together, since $`𝐦`$ is not empty, and no compatible range meets both $`(-\infty,u]`$ and $`(v,\infty)`$. If the parts of $`𝒬^\pm`$ over $`𝐦`$ are both non-empty, $`𝒬`$ determines them; if one is empty, the term of $`𝐦`$ in (4.8) is $`0`$. So $`𝒮(𝒬;u,v)`$ depends only on $`𝒬`$.

**3.2 Product structure (941–945).** Fix an $`A`$ that occurs. Each adjacency condition, the condition $`|y-p_{e_1}|\ge c_\Gamma`$ (here $`u\ge1`$ is used) and each prescribed function depends on $`A`$ and at most one coordinate. Its value at a composed path is its value at the path of $`𝒬`$ from which that coordinate was taken. So the paths of $`𝒬`$ with this $`A`$ are exactly $`𝒫_A^-\times\prod_h𝖡_h(A)\times𝒫_A^+`$. If $`Y(𝐦)`$ and $`X(𝐦)`$ are not empty, then $`b_h\in𝖡_h(A)`$, and even $`Y(𝐦)=Y_A`$, $`X(𝐦)=X_A`$. The path measure is multiplicative, so the $`k+2`$ coordinates are exactly independent.

**3.3 Formula (8.1).** $`𝖡_h(A)\subset𝖡_h`$, because passing from letters to words moves $`p,q`$ by $`\le Cr`$. For $`G\ge0`$ that vanishes unless all $`b_h\in𝖡_h(A)`$, there is an identity:
```math
\sum_{𝐦}r^{(v-u)\delta}G(𝐦)=\sum_Ar^{|A|\delta}\prod_h𝗆(𝖡_h(A))\,𝔼_AG=\sum_Ag(A)\prod_h𝗆(𝖡_h)\,𝔼_AG .
```
With $`c\le𝗆(𝖡_h)\le C`$ this gives (8.1), and also the reverse inequality that is needed in line 994. Moreover $`\sum_Ar^{|A|\delta}\le\prod_j𝗆(𝖶_{|a_j|})\le C^{k+1}`$.

**3.4 Formula (8.2) and the phase.** Let $`N(e)=|e|^{-2}R_e=N(-e)`$, which is Lipschitz for $`c\le|e|\le C`$. Then (2.4) reads $`\lambda_{g_1g_2}O_{g_1g_2}=\lambda_{g_1}O_{g_1}N(p_{g_2}-q_{g_1})\lambda_{g_2}O_{g_2}`$. Split off the parts $`a_0,b_1,a_1,\dots`$ one after the other from the left. In each step $`g_1`$ is a single part, so $`q_{g_1}`$ is exact. By (4.1), $`p_{g_2}`$ differs from the point $`p`$ of the first part of $`g_2`$ by $`O(\tau)`$, since every part has at least $`6K'`$ letters. Hence
```math
\lambda_{𝐦}O_{𝐦}=\sigma_A\Bigl(\prod_{h=1}^kO_{a_{h-1}}\tau^{-1}\lambda_{b_h}N(p_{b_h}-q_{a_{h-1}})O_{b_h}N(q_{b_h}-p_{a_h})\cdot O_{a_k}+O(\tau)\Bigr),
```
which is (8.2). $`X_h`$ contains only data of $`b_h`$ and $`A`$, so the $`X_h`$ are exactly independent. $`\sigma_A`$ has the size $`r^{v-u}`$ and $`Tr^{v-u}=M`$, so $`t_A\in[C^{-1},C]`$; and $`\lambda_{𝐦}/\sigma_A=\lVert X_1\cdots X_k\rVert+O(\tau)\in[C^{-1},C]`$. By (2.1), $`|J(y'-p_{𝐦})-\xi(y')|\le C\tau`$, and similarly for $`x`$. With $`2T\sigma_A=t_AM`$ the phase is $`M\langle\xi(y'),H𝗎(x)\rangle+O(M\tau)`$, $`M\tau=M^{-5}`$, uniformly on $`Y_A\times X_A`$.

**3.5 Formula (8.3), by two Cauchy–Schwarz steps.** Let $`a=\mu(Y_A)`$, $`b=\mu(X_A)`$, $`e(y',x)=e^{iM\langle\xi(y'),H𝗎(x)\rangle}`$. Then
```math
\Bigl|\iint\alpha\beta e\Bigr|\le b^{1/2}\Bigl(\int_{X_A}\Bigl|\int\alpha e\,d\mu(y')\Bigr|^2d\mu(x)\Bigr)^{1/2},\qquad \int_{X_A}\Bigl|\int\alpha e\Bigr|^2\le a\cdot\bigl(a^2b^2𝒥_H\bigr)^{1/2}.
```
Together this is $`ab\,𝒥_H^{1/4}`$, the same as in the paper, where $`\lVert𝖪\rVert^4\le\,\mathrm{tr}((𝖪^*𝖪)^2)`$ is an inequality and the formula for the trace is an identity. $`𝒥_H`$ is a normalised integral of $`|\cdot|^2`$, so it is real and in $`[0,1]`$. Only $`|\alpha_{𝐦}|,|\beta_{𝐦}|\le1`$ is used, so their dependence on $`𝐦`$ is harmless.

**3.6 Choice of $`A`$ (975–979).** $`|I_{𝐦}|\le1`$, so $`E_A\le1`$, and $`M^{-c_*}<C_1\sum_Ag(A)E_A`$. Let $`\sum_Ar^{|A|\delta}\le C_2`$ and $`\vartheta=cM^{-c_*}`$. There are $`k+1`$ classes of bad $`A`$: those with $`E_A<\vartheta`$, and for each $`h`$ those with $`P_h(A)<\vartheta`$, where $`g(A)\le r^{|A|\delta}\vartheta`$. Each class contributes at most $`C_1C_2\vartheta`$. With $`c\le1/(2C_1C_2(k+1))`$ the good $`A`$ contribute at least $`\frac12M^{-c_*}`$, so $`\sum_{A\in𝒜}g(A)\ge c'M^{-c_*}`$. For $`A\in𝒜`$, (8.3) gives $`\vartheta\le\mu(Y_A)\mu(X_A)\,𝔼_A𝒥_H^{1/4}+CM^{-5}`$, and the last term is $`\le\vartheta/2`$ because $`c_*<1/8`$. So $`\mu(Y_A)\mu(X_A)\ge\vartheta/2`$ and $`𝔼_A𝒥_H^{1/4}\ge\vartheta/2`$. By the triangle inequality and Jensen, $`𝒥(P_A^0;X_1,\dots,X_k;\nu_A^0)\ge𝔼_A𝒥_H\ge(\vartheta/2)^4\ge M^{-\varepsilon_6}`$, as $`4c_*\le\varepsilon_6/2`$.

**3.7 Hypothesis (7.1) (979–983).** Use Proposition 6.1 with $`K_1=6K'\le18K\le9N_0`$, $`y=q_{a_{h-1}}`$, $`x=p_{a_h}\in𝖡_0`$. Its range $`\tau^{1/6}\le\rho\le1`$ is exactly $`[M^{-1},1]`$. As $`K'\varepsilon_5/10\ge100(d+3)`$, $`r^{-64(d+3)}\le M^{\varepsilon_5/10}`$. The law of $`b_h`$ is uniform on $`𝖡_h(A)`$, so
```math
ℙ(|\lVert X_h\rVert-t|\le\rho)\le\frac{Cr^{-64(d+3)}\rho^\varkappa}{𝗆(𝖡_h(A))}\le C'\vartheta^{-1}M^{\varepsilon_5/10}\rho^\varkappa\le C''M^{(\frac18+\frac1{10})\varepsilon_5}\rho^\varkappa\le M^{\varepsilon_5}\rho^\varkappa .
```

**3.8 Theorem 2, (8.4) and the way back (985–998).** For $`A\in𝒜`$ let $`\Omega_A`$ be the set of the $`(b_h)`$ for which $`E,E'`$ exist; its probability is $`\ge M^{-\varpi}`$, and (8.4) is (7.2) with $`\varepsilon=\frac14`$. From $`P_A^0(E)=\int P_A(\xi'+E)\,dP_A(\xi')`$ one gets $`\xi'`$, and $`\mu(D_1)=\mu(Y_A)P_A(\xi'+E)\ge\frac\vartheta2M^{-\varpi}\ge M^{-2\varpi}`$, because $`c_*\le\varpi/8`$. The same holds for $`D_1'`$.

- *Mass of $`𝖥`$.* $`𝗆(𝖥)=\sum_{A\in𝒜}g(A)\prod_h𝗆(𝖡_h)\,ℙ_A(\Omega_A)\ge cM^{-c_*-\varpi}\ge M^{-2\varpi}\ge\varrho^{6\varpi}`$.
- *(i).* By (3.1) and $`|l'(y')|\ge cr^{-u}`$ from (4.7), the left mass is $`\ge c\mu(D_1)`$: every $`y'\in D_1`$ has at least one $`l`$. The balls $`B(p_R,C_2r^{n-v})`$, $`R\in𝖣'(𝐦)`$, cover $`D_1'`$, so $`𝗆(𝖣'(𝐦))\ge c\mu(D_1')`$. Both are $`\ge c\varrho^{6\varpi}\ge\varrho^{10\varpi}`$.
- *(ii).* This is 3.2.
- *(iii).* By (8.2), $`O_{𝐦}=(\sigma_A/\lambda_{𝐦})(HO_{a_k}+O(\tau))`$. So for $`y',\bar y'\in D_1`$, $`x,\bar x\in D_1'`$ the scalar product is
```math
\frac{\sigma_A}{\lambda_{𝐦}t_A}\bigl\langle\xi(y')-\xi(\bar y'),H(𝗎(x)-𝗎(\bar x))\bigr\rangle+O(\tau)=O(M^{-3/4}+M^{-6}).
```
Replacing $`x,\bar x`$ by $`p_R,p_{\bar R}`$ costs $`O(r^{n-v})=O(T^{-3})`$, since $`n-v\ge3N_0`$. As $`M\ge\varrho^{-1}`$, the total is $`\le C\varrho^{3/4}\le\varrho^{1/2}`$. This holds for *all* pairs in $`𝖣(𝐦)`$ and $`𝖣'(𝐦)`$, not only for most.

**3.9 How large $`T`$ has to be.** Four conditions occur: $`r`$ is small in (4.1), (4.2), (4.7) and for $`𝖡_h(A)\subset𝖡_h`$; Proposition 6.1 holds for the finitely many $`K_1=6K'`$; $`M\ge T^{K/N_0}\ge M_0(C_0,d,\varkappa,\varpi,\frac14)`$; finitely many inequalities $`M^s\ge C`$, $`\varrho^{s'}\le c`$ with fixed $`s,s'>0`$ hold. None of them involves the functions, $`𝒬`$, $`A`$, $`\alpha_{𝐦}`$ or $`\beta_{𝐦}`$. So the last sentence of the proposition is right.

## 4. Answers to (a)–(h)

- **(a) Definitions.** Correct, and possible with (11.1), where $`N_0=10^4kK`$ leaves much room (3.1). Nothing is used before it is chosen (3.0).
- **(b) Product structure.** For fixed $`A`$ it is an exact product set and the coordinates are exactly independent (3.2). The law of $`X_h`$ is the one in Proposition 6.1, conditioned on $`𝖡_h(A)`$. The conditioning costs $`P_h(A)^{-1}\le CM^{c_*}\le CM^{\varepsilon_5/8}`$, and there is room for this in (7.1).
- **(c) Schatten norm.** An inequality for the operator norm and an identity for the trace. The weights are right, and $`𝒥_H\in[0,1]`$. The phase error is $`O(M^{-5})`$, uniformly (3.4, 3.5).
- **(d) Good $`A`$.** The bad $`A`$ are removed by $`k+1`$ thresholds, each of which costs $`O(\vartheta)`$. The thresholds are consistent (3.6).
- **(e) Hypotheses of Theorem 2.** $`P_A^0,\nu_A^0`$ are probability measures on a fixed ball, $`C_0^{-1}\le\lVert X_h\rVert\le C_0`$, and there are exactly $`k`$ independent factors with finitely many values. (7.1) holds on the whole range of $`\rho`$, and $`M\to\infty`$ uniformly in the window. The small masses $`\mu(Y_A),\mu(X_A)`$ enter only on the way back. The bilinear form depends on $`𝐦`$ only through $`A`$ (fixed) and $`H`$ (random), and $`\alpha,\beta`$ are removed before Theorem 2 is applied.
- **(f) Conclusion.** See 3.8. The exponents $`10\varpi`$ and $`\frac12`$ are correct with room to spare; the proof gives about $`6\varpi`$ and $`\frac34`$. $`k,\varepsilon_5,\varepsilon_6,c_*`$ depend only on $`d,\beta,\varpi`$, and on $`\beta`$ only through $`\varkappa`$. Only the size of $`T`$ depends on $`\Gamma`$.
- **(g) Degenerate cases.** All sums over words are finite, and the sections in $`y`$ and the sets $`D_1,D_1'`$ are Borel. If $`𝒬`$ is empty, the hypothesis fails. $`P_h(A)^{-1}`$ occurs only for $`A\in𝒜`$. For $`k=1`$ nothing changes. Ranges have $`i<i'`$, so there is none of length $`0`$. $`K'=K`$ is the worst case for (iii), $`K'=3K`$ for the masses, and both are covered. $`u=1`$ and $`v=4N_0`$ are covered.
- **(h) Attempts to break it.** None succeeded.
  - $`d=1`$: the chords are numbers and $`O_{𝐦}=\pm1`$. Sets of mass $`\varrho^{10\varpi}`$ contain points at distance $`\ge c\varrho^{10\varpi/\delta}`$, so (iii) is impossible for $`\varpi<\delta/40`$, and the proposition gives decay of $`𝒮`$. This agrees with the known case $`d=1`$, and for $`\delta\to0`$ with fixed $`\varpi`$ there is no contradiction.
  - A function that fixes $`l`$ for $`u=1`$: then $`\mu(Y_A)`$ and the whole mass available in (i) both have the size $`r^\delta`$. If this is much smaller than $`\vartheta`$, the hypothesis on $`𝒮`$ fails; otherwise (i) is possible.
  - A function that fixes letters of a block: either $`P_h(A)<\vartheta`$ and $`A`$ is discarded, or the loss is $`\le CM^{c_*}`$.
  - $`\mu|_{Y_A}`$ and $`\mu|_{X_A}`$ concentrated in balls of radius $`M^{-1/2}`$, or orthogonal families of chords: $`𝒮`$ may be large, but then (iii) is true.
  - Incompatible ranges: the product structure fails in general, so the proof needs this hypothesis. (I did not look for a counterexample to the proposition without it.) The functions of Section 11 satisfy it.

*Sanity checks by computer (no proof).* (8.2) and the phase formula for $`d=3`$, $`k\le4`$, $`\tau=10^{-2},10^{-3},10^{-4}`$: the error divided by $`\tau`$ (by $`M\tau`$ for the phase) stays bounded. The trace identity in (8.3) holds up to rounding. In a toy model with 11 letters the product structure and the identity behind (8.1) held in 25 of 25 cases with compatible ranges; with incompatible ranges the product structure held in 2 of 25.

## 5. Where Proposition 8.1 is used

| Place | What is used | Result |
|---|---|---|
| Section 11.2 (1212–1214), 1249 | Every $`𝒬`$ of Proposition 11.1 satisfies the hypothesis for every window | Correct. The ranges $`(j,j'+𝗌_1]`$ have length $`\le L+𝗌_1\le2L\le K/50<6K'`$. The extra conditions on $`u,v`$ only restrict the windows. |
| 1249, 1264 | "Bad" means $`𝒮>r^{K'c_*}=M^{-c_*}`$ | Correct. Same $`\varpi,k,c_*`$, and $`N_0=10^4kK\ge100kK`$. |
| Section 11.4, (11.5), (11.6) | (i), (ii), (iii) | Correct, word for word. (11.7) comes from Lemma 4.1 and (4.3), not from Proposition 8.1. |
| Lemma 11.2 | Masses $`\ge\varrho^{10\varpi}`$ for every $`𝐦\in𝖥`$; Fubini | Correct. The sets $`𝖣(𝐦)`$, $`𝖣'(𝐦)`$ lie in measure spaces that do not depend on $`𝐦`$. |
| Lemma 11.3, (11.10) | (iii) for arbitrary pairs, with the same $`𝐦`$ on both sides | Correct, also in the mirror image of (b), which I computed. |
| Section 14.3 | (ii), and that $`𝖣(𝐦)`$, $`𝖣'(𝐦)`$ are not empty | Correct. |
| Section 14.4 | (i) minus an exceptional set of mass $`\varrho^{c_0}`$, $`c_0\gg\varpi`$; (iii) for pairs $`R,\bar R`$ with the same first letters; (ii) at the end | Correct. These pairs have very small measure in $`𝖣'(𝐦)^2`$, so "for all pairs" in (iii) is essential here, and it is proved. |
| Lemma 15.1 (1652) | (ii): a function with range in $`(u,v]`$ that is constant on $`𝒬`$ has this value at every $`𝐦\in𝖥`$ | Correct. The proof of Claim 2 (1680) uses nothing else of Proposition 8.1 directly. |

## 6. What I did not check

- Theorem 2 was taken as given, and Proposition 8.1 depends fully on it. I read its proof (Section 7) once, to see whether it needs an assumption on $`\nu,\nu',X_j`$ that Section 8 does not supply. It does not, and I noticed no error, but this was not a complete check. I did not check the published theorems quoted there.
- Sections 2, 3, 4 and 6 were taken as given. I derived again only what Section 8 uses: (2.1)–(2.5), (4.7), Lemma 4.1, the use of (4.1) and (4.2). I also followed the exponents and the determinant in the proof of Proposition 6.1 and saw no error there.
- Section 5, and whether (4.8) is the right quantity for resonances, beyond a quick look.
- Sections 9–15 outside the places in part 5.
- The literature.
