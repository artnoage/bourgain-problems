*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in finding or writing the proof. No human has checked it. The object is the text in which the proof of Theorem Q was submitted to the audit (sha256 c167f1fda82697a31d43829b236b277de4f64b7bf6d9b515266cd23fb7e4a044), not the published note `NOTE-QUESTION-Q.md`; for the differences see the head of that note. The verdict is VALID: no error and no gap. All findings, F1 to F6, are carried out in the published note; F3 is mentioned there after Step 5. Section 4 contains a second proof of Steps 4 and 5, written with knowledge of the text. The same agent wrote `AUDIT-SUMSETS-AND-THE-FIRST-PART-1.md`. The programs and their outputs are in `checks/question-q-1/`. sha256 of the original report: e8898ce90ae93ff1037c627f9ae5aec0ca59579e17f21c529665f626bc959d4d.*

# Audit of the proof of Theorem Q (first report)

31 December 2026, 11:03 to 11:30 UTC. Written by an AI agent. No human has checked this report.

**Object.** The text "Question Q has a positive answer", 13924 bytes, sha256 c167f1fda82697a31d43829b236b277de4f64b7bf6d9b515266cd23fb7e4a044, with the background notes [SF] (`NOTE-SUMSETS-AND-THE-FIRST-PART.md`, 47667 bytes, 8f7defb9…) and [W] (`NOTE-WHERE-THE-METHOD-STOPS-FOR-Z.md`, 45134 bytes, 6a53ba3d…), both in the audited versions.

**Result.** I found no error and no gap. Theorem Q is proved for finite subsets of all abelian groups, and Consequences 1 to 4 follow from it. My findings (Section 2) concern missing program files, an attribution, one lemma that is not needed, and wording. No statement and no step of the proof has to be changed.

**What I did.** I read the whole text line by line and derived every step by hand before I wrote a program. I then gave a second proof of Steps 4 and 5 which uses neither mutual information nor (R2) (Section 4.4), read Proposition C, Theorem B and statements (I), (II) again, and tested the steps with my own programs. I have not seen any other report on this text (the text itself was written by the author of `AUDIT-SUMSETS-AND-THE-FIRST-PART-2.md`).

## 1. Verdicts

| Statement | Verdict |
|---|---|
| Lemma B1, with (B.2) and (B.3) | VALID |
| Step 2: (i), (ii), (iii), (B.4) | VALID |
| (B.5) to (B.8) | VALID |
| Step 3: convergence, convexity of $`L`$, (B.9), $`H(Q_\beta)=L(\beta)+n(\beta)`$ | VALID |
| Step 4: the two standard facts, (R1) | VALID |
| Step 4: (R2) | VALID (but not needed, see F3) |
| Step 5 and (B.1) | VALID |
| Theorem Q, with its last sentence | VALID |
| Consequence 1 | VALID |
| Consequence 2, with Proposition C (a), (b) of [SF] for groups with torsion | VALID |
| Consequence 3 (Theorem B without (F); (I) for connected groups; (II) alone suffices for torsion-free $`\Gamma`$) | VALID |
| Consequence 4 | VALID |
| **My part as a whole** | **VALID** |

I also read Consequence 5 and the second construction of $`\rho`$ (torsion-free groups). I found no error there; they are not part of my verdict.

## 2. Findings

**F1. Two program files are missing (not mathematical, but to be repaired before publication).**
* `t11_exact_identity.py` is cited in "Status" and in "Numerical checks" (60 identities, 2922 pairs). It was not among the programs that I received.
* `t10_recursion_gaussian.py` stops with `ModuleNotFoundError`, because it imports `q_of` from a module `t9_q` which was not among them either. I copied the functions `red`, `qi`, `q_of` from `t9_gaussian_greedy.py` into a file `t9_q.py`. Then the program runs and gives the numbers of the text (56 cases, 0.01363, 0.11182). (Added for the publication: both missing files are now in `checks/question-q/`, with the other programs of the author.)

Add both files, or delete the sentences about `t11` and repair the import. The other programs run. `t9` and `t9b` confirm the numbers of the text; the smallest quotient in my run of `t9` was $`1-2.33\cdot10^{-10}`$ (text: $`1-2.4\cdot10^{-10}`$).

**F2. Attribution of (B.2) (please change).** The text quotes Regev and Stephens-Davidowitz from memory and says "the proof is included". I have now read the paper. Not only the inequality is theirs: the proof of the text (sum and difference, cosets of $`2N`$, Cauchy–Schwarz, the case $`y=0`$) is the proof of their Theorem 2.1. Corrected text for the parenthesis after Lemma B1:

> (For Gaussian sums over lattices, (B.2) is Theorem 2.1 of O. Regev and N. Stephens-Davidowitz, *An inequality for Gaussians on lattices*, SIAM J. Discrete Math. 31 (2017), 749–757; arXiv:1502.04796v3. The proof above is their proof, written for the cosets of the lattice $`\ker\pi`$ in $`ℤ^m`$.)

I read version 3 of the arXiv paper (24 December 2016), Theorem 2.1 on page 3; the data of the journal are from the arXiv record.

**F3. (R2) can be omitted (optional).** Take $`V'\sim Q_{\beta'}`$ with any $`\beta'\ge2`$ in the proof of (R1). The same proof gives
```math
I_m(\beta)\le I_{m/2}(\beta')+\frac{4\beta}{\beta'}\,n(\beta')+2(\log2)\beta m .\qquad(R1')
```
With $`\beta=\beta_k`$ and $`\beta'=\beta_{k+1}=\frac32\beta_k`$ the second term is $`\frac83n(\beta_{k+1})`$. Then (R2) and the sum of the brackets disappear from Step 5, and $`14a`$ becomes $`\frac{41}3a`$.

**F4. A slightly larger range (remark).** Consequence 3 and (I) hold for every $`A`$ for which the group $`\langle A\rangle`$ is torsion-free, in any compact abelian group, because $`N_\delta(A)`$, $`F`$ and the condition on $`d`$ depend only on $`A`$ as a subset of $`\langle A\rangle`$.

**F5. The size of the constant (remark; one sentence would help the reader).** For $`q\le6\cdot10^{41}`$ the trivial bound $`|qT_0|\le(2q+1)^q`$ of [SF] is better than $`e^{97q}`$. The content of the theorem is that the constant does not depend on $`q`$. For the same reason no numerical test of the last sentence of Theorem Q has any value; tests can only concern the single steps.

**F6. Wording.**
* Proof of (R1): before "By (B.7), (B.6) and $`E\le\log2`$" insert "Given $`x`$, the signs $`\sigma_j`$ are still independent and fair." The $`t_i`$ are functions of $`x`$, so (B.7) is applied conditionally on $`x`$.
* Consequence 3, last sentence: "would now be enough" should read "would now be enough for a positive answer to the question of Pigno and Saeki in $`\Gamma`$".
* The heading (it calls the text a part of another report) and the paragraph "Status" ("Nobody else has checked it") must be brought up to date when the text is published.

## 3. Details, points (a) to (g)

**(a) Step 1.**
* *Bijection.* If $`k'=k+l`$ and $`l'=k-l`$ with $`k,l\in N`$, then $`k'-l'=2l\in2N`$. Conversely, let $`k',l'\in N`$ and $`k'-l'=2l`$ with $`l\in N`$. Then $`l`$ is unique because $`ℤ^m`$ has no torsion, and $`k=k'-l\in N`$ satisfies $`k-l=l'`$. So the image is exactly the set of the pairs in one coset of $`2N`$ in $`N`$.
* *Elements of order 2.* The classes must be taken in $`N/2N`$ and not in $`ℤ^m/2ℤ^m`$. For $`\Gamma=ℤ/2`$ and $`Y=(1)`$ we have $`N=2ℤ`$ and $`2N=4ℤ`$, while all elements of $`N`$ are even. The text uses $`N/2N`$. Torsion of $`\Gamma`$ plays no other role: the substitution is made in $`ℤ^m`$, not in $`\Gamma`$.
* *Characters outside of the image of $`\pi`$.* (B.3) is stated for $`x_0,y_0\inℤ^m`$ only. If $`\chi`$ or $`\chi'`$ is not in $`\pi(ℤ^m)`$, the right side of (B.2) is $`0`$.
* *$`\rho\le1`$.* The maximum exists because $`\rho`$ is summable. $`\mu^4\le\rho(2\chi_1)\rho(0)\le\mu`$ and $`\mu\ge1`$ give $`\mu=1`$.
* *$`m=0`$.* $`\rho`$ is the indicator function of $`\{0\}`$, and (B.2) is clear.

**(b) Step 2.**
* *Repetitions.* Fact 1 of [SF] is stated for sequences. An index set without relation has different $`y_i`$ which form a quasi-independent set, so it has at most $`q(T)`$ elements. The proof ([W], Lemma 1, by shattering) uses no division and holds with torsion.
* *Pairs.* If $`r(s)`$ is the number of the subsets $`I`$ with the sum $`s`$, the number of the pairs $`(I,J)`$ is $`\sum_sr(s)^2\ge4^m/B(m)`$. A vector $`x\in\{-1,0,1\}^m`$ comes from exactly $`2^{m-|x|^2}`$ pairs, because only the coordinates with $`x_i=0`$ leave a choice.
* *(i).* The terms $`k=\pm1`$ give together $`\frac12\rho(t)+\frac12\rho(-t)=\rho(t)<\frac12`$; the others are at most $`2^{-k^2}`$, in total $`\theta-1`$. So the sum is less than $`\theta-\frac12`$.
* *Numbers.* $`\theta=2.1289368\ldots`$, $`\log\frac2{\theta-1/2}=0.2052196\ldots`$, $`\log\frac\theta2=0.0624755\ldots`$. At $`u=20`$: $`0.205\cdot20=4.1>3.99574>1+\log20`$, and $`0.205u-1-\log u`$ increases for $`u>4.9`$. $`20\cdot0.0624756+3.99574=5.24526\le5.25`$. $`14\cdot5.25+33\log2<96.38<97`$.
* *$`m<q`$.* Then $`B(m)=2^m`$, and $`a\le m\log\theta<0.76q`$.
* *$`0\in T`$, or $`t,-t\in T`$.* $`0`$ is never appended since $`\rho(0)=1`$. For $`t,-t`$ nothing changes: $`\rho(t)=\rho(-t)`$, and Fact 1 takes care of sequences which contain both. $`T\subset\{0\}`$ is excluded by $`q\ge1`$.

**(c) Step 3.** For $`\beta>1`$, $`\rho^\beta E\le\rho/(e(\beta-1))`$, because $`s^{\beta-1}\log\frac1s\le\frac1{e(\beta-1)}`$ on $`(0,1]`$. So $`\sum\rho^\beta E\le e^a/(e(\beta-1))`$, locally uniformly in $`\beta>1`$, and $`L`$ is differentiable on $`(1,\infty)`$ with $`L'=-\langle E\rangle_\beta`$. $`L`$ is finite and convex on $`[1,\infty)`$ (Hölder), nonincreasing ($`\rho\le1`$), and $`0\le L\le a`$. The tangent at $`\beta`$ gives $`L(\beta/2)\ge L(\beta)+\frac\beta2\langle E\rangle_\beta`$; this is (B.9), also for $`\beta=2`$, where $`L(1)=a`$ is finite. $`-\sum Q_\beta\log Q_\beta=\sum Q_\beta(\beta E+L)=n+L`$.

**(d) Step 4.**
* *Independence.* $`V`$ is independent of $`(x,\text{coins},V')`$, hence of $`(x,Y)`$; this is what the second standard fact needs. $`V'`$ is independent of $`(x,\text{coins})`$, hence $`x\to x'\to Y`$ is a Markov chain and $`I(x;Y)\le I(x';Y)`$.
* *The law of $`x'`$.* It depends on the law of $`x`$ and on the coins. This is harmless: $`x'`$ is some random element of $`\frac m2T_0`$ which is independent of $`V'`$, and $`I_{m/2}(4\beta)`$ is the supremum over all of them.
* *Finiteness.* $`I_m(\beta)\le\log|mT_0|<\infty`$. By (B.6) $`\sum_vQ_\beta(v)E(v+z)\le2\langle E\rangle_\beta+2E(z)<\infty`$ for $`z\in\Gamma_1`$. So the formula for $`D(Q_\beta(\cdot-x)\|Q_\beta(\cdot-2y))`$ is a difference of two convergent series.
* *Symmetry.* $`V`$ and $`-V`$ have the same law, so (B.8) gives $`D(\ldots)\le\beta E(x-2y)`$. $`-2V'`$ is symmetric and independent of $`w`$, so $`𝔼\,E(w-2V')\le𝔼\,E(w)+4\langle E\rangle_{4\beta}`$.
* *Signs.* $`w=x-2x'`$ is in each pair the element which is not chosen minus the chosen one, so $`w=\sum\sigma_j(t_{2j}-t_{2j-1})`$. In (R2), $`x-Y=-V'`$, and the sum of the terms with $`\langle E\rangle_{\beta_1}`$ is $`-(\beta_1-\beta_2)\langle E\rangle_{\beta_1}\le0`$.

**(e) Step 5.** (R1) is used for $`m_k=2^{K-k}`$ with $`k<K`$, which is even, and $`\beta_k\ge2`$. (R2) is used with $`3\le\beta_{k+1}<4\beta_k`$. The intervals are $`(3(\frac32)^k,8(\frac32)^k)`$, $`((\frac32)^{k+1},2(\frac32)^{k+1})`$ and $`(4(\frac32)^k,8(\frac32)^k)`$. A given $`\beta`$ lies in the $`k`$-th one if $`k`$ is in an open interval of length $`\log\frac83/\log\frac32=2.419\ldots`$ or $`\log2/\log\frac32=1.709\ldots`$, so for at most $`3`$, $`2`$ and $`2`$ values of $`k`$. All intervals are contained in $`[1,\infty)`$. The sum is $`3a+4a+4a+(a+\log2)=12a+\log2`$, and $`\sum\beta_km_k\le8M`$. At the end $`x=(x+V)-V`$, so $`H(x|x+V)\le H(V|x+V)\le H(V)\le2a`$. $`K=0`$ is included.

**(f)** See Section 5. $`\beta_0`$ depends only on $`\kappa`$ and $`\delta`$. The groups are exactly those named in the text, or a little more generally those of F4.

**(g)** See Section 6.

**Order of the choices.** $`T`$ determines $`q`$; then $`Y`$, and with it $`\rho`$, $`E`$, $`a`$, $`L`$, $`Q_\beta`$, is fixed at the end of Step 2, before $`M`$, $`m`$ and $`\beta`$ appear. No constant is used before it is chosen, and none depends on $`\Gamma`$, on $`|T|`$ or on $`M`$. From [SF] the proof of Theorem Q uses only Fact 1; so there is no circular argument. I found no hidden assumption and no sentence that is stronger than what is proved.

## 4. The proof, derived again

### 4.1 The function $`\rho`$

Let $`N=\ker\pi\subsetℤ^m`$ and let $`k,l`$ be independent random elements of $`N`$ with the law $`p(k)=2^{-|k|^2}/f(0)`$. For $`x\inℤ^m`$
```math
\rho(\pi(x))=\frac1{f(0)}\sum_{k\in N}2^{-|x+k|^2}=2^{-|x|^2}A(x),\qquad A(x)=𝔼\,4^{-\langle x,k\rangle}=𝔼\,4^{\langle x,k\rangle}.
```
Put $`u=k+l`$ and $`v=k-l`$. By (a) above the pair $`(u,v)`$ takes the values in $`\{(u,v)\in N^2:u-v\in2N\}`$, each from one pair $`(k,l)`$, and since $`|k|^2+|l|^2=\frac12|u|^2+\frac12|v|^2`$, with probability $`f(0)^{-2}2^{-|u|^2/2}2^{-|v|^2/2}`$. So, *given the common class $`\kappa`$ of $`u`$ and $`v`$ modulo $`2N`$, $`u`$ and $`v`$ are independent and have the same law*. Let $`\Phi_\kappa(z)=𝔼[2^{\langle z,u\rangle}|\kappa]`$. As $`2\langle x,k\rangle+2\langle y,l\rangle=\langle x+y,u\rangle+\langle x-y,v\rangle`$,
```math
A(x)A(y)=𝔼\,\Phi_\kappa(x+y)\,\Phi_\kappa(x-y)\qquad(x,y\inℤ^m).
```
For $`y=0`$ this is $`A(z)=𝔼\,\Phi_\kappa(z)^2`$. By the Cauchy–Schwarz inequality $`A(x)^2A(y)^2\le A(x+y)A(x-y)`$. Multiplication by $`2^{-2|x|^2-2|y|^2}=2^{-|x+y|^2-|x-y|^2}`$ gives (B.2) for $`\chi=\pi(x)`$, $`\chi'=\pi(y)`$. (All series converge absolutely, because $`2^{-|k|^2}`$ decreases faster than every exponential function.) This is the proof of the text in other words, and it shows what is used: only that $`N`$ is a subgroup of $`ℤ^m`$.

*Second confirmation.* Let $`c=(\log2/\pi)^{1/2}`$. In the linear span of $`N`$, (B.2) is Theorem 2.1 of Regev and Stephens-Davidowitz for the lattice $`cN`$. The component of $`x`$ orthogonal to $`N`$ gives only a factor $`2^{-|x_2|^2}`$, for which (B.2) is an equality.

### 4.2 The sequence $`Y`$

(i) $`f_{Y'}(0)/f_Y(0)=\sum_j2^{-j^2}\rho_Y(jt)\le(\theta-1)+\rho_Y(t)<\theta-\frac12`$.

(ii) Let $`\xi,\xi'`$ be independent and uniformly distributed in $`\{0,1\}^m`$. The coordinates of $`\xi-\xi'`$ are independent and take the values $`j\in\{-1,0,1\}`$ with probability $`\frac12\,2^{-j^2}`$. Hence
```math
ℙ(\pi(\xi)=\pi(\xi'))=2^{-m}\sum_{x\in N\cap\{-1,0,1\}^m}2^{-|x|^2}\le2^{-m}f(0).
```
$`\pi(\xi)`$ has at most $`B(m)`$ values by Fact 1, so the left side is at least $`1/B(m)`$. Therefore $`f(0)\ge2^m/B(m)`$.

(iii) As in the text, with the numbers in (b) above. The result is (B.4): $`\rho\ge\frac12`$ on $`T_0`$ and $`\sum\rho=e^a`$ with $`0\le a\le5.25q`$.

(B.5) is $`-\log`$ of (B.2). (B.6) follows since $`E\ge0`$ and $`E(0)=0`$; (B.7) and (B.8) follow by taking the mean of (B.5) over one sign.

### 4.3 Gibbs laws

See (c) above. I use in 4.4, for $`\beta\ge2`$ and $`z\in\Gamma_1`$,
```math
D\bigl(Q_\beta(\cdot-x)\,\|\,Q_\beta(\cdot-z)\bigr)=\beta\sum_vQ_\beta(v)\bigl(E(v+x-z)-E(v)\bigr)\le\beta E(x-z).\qquad(1)
```

### 4.4 Second derivation of Steps 4 and 5

This is my own derivation of the step that I consider most critical. It works for each single $`x`$ and needs no mutual information, no supremum over laws, and no (R2).

**Lemma.** *Let $`m`$ be even, $`\beta,\beta'\ge2`$, let $`R'`$ be a probability law on $`\Gamma_1`$ with $`R'>0`$, and $`R(u)=\sum_yR'(y)Q_\beta(u-2y)`$. Then*
```math
\max_{x\in mT_0}D\bigl(Q_\beta(\cdot-x)\|R\bigr)\le\max_{x'\in\frac m2T_0}D\bigl(Q_{\beta'}(\cdot-x')\|R'\bigr)+2(\log2)\beta m+\frac{4\beta}{\beta'}\,n(\beta').\qquad(2)
```

*Proof.* Fix $`x=t_1+\dots+t_m`$ with $`t_i\in T_0`$. Choose one element of each pair $`(t_{2j-1},t_{2j})`$ by a fair coin, and let $`x'`$ be the sum of the chosen elements and $`w=x-2x'`$. Let $`V'\sim Q_{\beta'}`$ be independent of the coins, and let $`P'`$ be the law of $`Y=x'+V'`$. Consider on $`\Gamma_1\times\Gamma_1`$ the two probability laws
```math
𝒫(u,y)=Q_\beta(u-x)\,P'(y),\qquadℛ(u,y)=R'(y)\,Q_\beta(u-2y).
```
Their first marginals are $`Q_\beta(\cdot-x)`$ and $`R`$. The relative entropy does not increase if one passes to marginals, so by the chain rule and (1)
```math
D(Q_\beta(\cdot-x)\|R)\le D(𝒫\|ℛ)=D(P'\|R')+\sum_yP'(y)\,D(Q_\beta(\cdot-x)\|Q_\beta(\cdot-2y))\le D(P'\|R')+\beta\,𝔼\,E(x-2Y).
```
$`P'`$ is a mixture of the laws $`Q_{\beta'}(\cdot-x')`$, $`x'\in\frac m2T_0`$. As the relative entropy is convex, $`D(P'\|R')`$ is at most the maximum on the right side of (2). Finally $`x-2Y=w-2V'`$, and by (B.8), (B.6), (B.7)
```math
𝔼\,E(w-2V')\le𝔼\,E(w)+4\langle E\rangle_{\beta'},\qquad𝔼\,E(w)\le\sum_jE(t_{2j}-t_{2j-1})\le\sum_i2E(t_i)\le2(\log2)m .\qquad\square
```

*Iteration.* Let $`M=2^K`$, $`m_k=2^{K-k}`$ and $`\beta_k=2(\frac32)^k`$ for $`0\le k\le K`$. Put $`R_K=|T_0|^{-1}\sum_{t\in T_0}Q_{\beta_K}(\cdot-t)`$ and $`R_k(u)=\sum_yR_{k+1}(y)Q_{\beta_k}(u-2y)`$ for $`k<K`$. Let $`\Delta_k`$ be the maximum of $`D(Q_{\beta_k}(\cdot-x)\|R_k)`$ over $`x\in m_kT_0`$. Then $`\Delta_K\le\log|T_0|\le a+\log2`$, because $`R_K\ge|T_0|^{-1}Q_{\beta_K}(\cdot-t)`$. The lemma with $`\beta'=\beta_{k+1}`$ gives $`\Delta_k\le\Delta_{k+1}+2(\log2)\beta_km_k+\frac83n(\beta_{k+1})`$. By (B.9) and since a number lies in at most two of the intervals $`(\frac12\beta_k,\beta_k)`$, $`\sum_{k=1}^Kn(\beta_k)\le4a`$. Hence
```math
\Delta_0\le a+\log2+16(\log2)M+\tfrac{32}3a=\tfrac{35}3a+\log2+16(\log2)M .
```

*End.* Let $`X=MT_0`$. For $`x\in X`$, $`D(Q_2(\cdot-x)\|R_0)+H(Q_2)=\sum_vQ_2(v)\log\frac1{R_0(x+v)}`$. Take the mean over $`x\in X`$ and use that $`\log\frac1s`$ is convex and that $`\sum_{x\in X}R_0(x+v)\le1`$ for every $`v`$:
```math
\Delta_0+H(Q_2)\ge\sum_vQ_2(v)\log\frac{|X|}{\sum_{x\in X}R_0(x+v)}\ge\log|X| .
```
With $`H(Q_2)\le2a`$ we obtain $`\log|MT_0|\le\frac{41}3a+\log2+16(\log2)M`$. This implies (B.1). $`\square`$

The text and this derivation are dual to each other: for every law $`R`$ on $`\Gamma_1`$, $`I_m(\beta)\le\max_{x\in mT_0}D(Q_\beta(\cdot-x)\|R)`$.

### 4.5 Steps 4 and 5 of the text

I checked them line by line with the remarks in (d) and (e). Both inequalities and the summation are correct as they stand.

## 5. The consequences

**Consequence 1.** Let $`Q\subset T`$ be quasi-independent with $`q`$ elements. The $`2^q`$ subset sums of $`Q`$ are different and belong to $`qT_0`$. With Theorem Q, $`2^q\le|qT_0|\le e^{97q}`$. Question Q of [SF] asks for a constant $`C_0`$ for finite $`T\subsetℤ`$ with $`q(T)\ge1`$; $`C_0=e^{97}`$ is one.

**Consequence 2.** I checked the proof of Proposition C with torsion in mind.
* *(a)* Take a representation $`x=\sum_{t\in R}a_tt`$ with $`\sum|a_t|\le m`$ and $`|R|`$ minimal. A relation $`\sum_{t\in R}n_tt=0`$ with $`n_t\in\{-1,0,1\}`$, not all $`0`$, and $`\sum\mathrm{sgn}(a_t)n_t\le0`$ can be added $`k`$ times until a coefficient vanishes; $`\sum|a_t|`$ does not increase. This contradicts the choice of $`R`$, so $`R`$ is quasi-independent and $`|R|\le q`$. With $`a_t=2b_t+r_t`$ and $`|a_t|=2|b_t|+|r_t|`$ we get $`x=2x'+y`$ with $`x'\in\lfloor m/2\rfloor T_0`$ and $`y\in qT_0`$. There is no division in $`\Gamma`$; multiples of the relation are relations in every abelian group.
* *(b)* With $`C_0=e^{97}`$, (a) gives $`|uqT_0|\le C_0^{q(2+\log_2u)}`$. If $`|jT_0|<(1-c)|(j+1)T_0|`$ for all $`j<uq`$, then $`cu<(2+\log_2u)\log C_0`$, so $`u\le C'c^{-1}\log(2/c)`$. For the next integer $`u`$ there is $`j<uq`$ with $`|jT_0|\ge(1-c)|(j+1)T_0|`$, and $`S'=jT_0`$, $`S=(j+1)T_0`$ satisfy (1.1) with $`C_F`$ depending only on $`C_0`$. As $`C_0`$ is absolute, $`C_F`$ is absolute.

**Consequence 3.**
* *The constant.* In the proof of Theorem B ([SF], 4.3) $`\beta_0=4(\kappa^2/16)^{\exp(C_5)}`$ with $`C_5=3+8\delta^{-4}C_F`$. With the absolute $`C_F`$ of Consequence 2 it depends only on $`\kappa`$ and $`\delta`$, not on $`A`$, $`d`$, $`|A|`$ or the group. (F) is used there for the random sets $`\mathrm{Act}(M)`$ and for a $`c`$ which depends on $`t`$; this is allowed because $`C_F`$ is the same for all $`T`$ and all $`c`$.
* *The groups.* All finite nonempty $`A\not\ni0`$ in torsion-free groups; see F4.
* *Comparison with (I).* (I) reads: "There are absolute constants $`c_0,C_0>0`$, and for all $`\kappa,\delta\in(0,1)`$ there are $`\beta\in(0,1)`$ and $`K_0`$ such that for every compact abelian group and every finite nonempty $`A\subset\Gamma\setminus\{0\}`$ with (0.1), $`|A|\ge K_0d`$ and $`F(C_0\kappa^2)\le\beta d`$ we have $`N_\delta(A)\ge c_0\kappa`$." The objects $`P_\delta`$, $`N_\delta`$, $`K`$, $`X`$, $`F`$ and the condition on $`d\ge1`$ ((0.1) in [W], (0.3) in [SF]) are the same in both notes. $`G`$ is connected if and only if $`\Gamma`$ is torsion-free. So (I) with "connected compact abelian group" is Consequence 3 with $`C_0=3`$, $`c_0=\frac14`$, $`\beta=\beta_0(\kappa,\delta)<1`$, and $`K_0=1`$, since $`|A|\ge K_0d`$ is not needed.
* *(II) alone.* The deduction in [W] applies (I) and (II) only to finite subsets of $`\Lambda'\subset\Gamma`$. So for torsion-free $`\Gamma`$ statement (II), even only for finite subsets of $`\Gamma`$, would give a positive answer in $`\Gamma`$, together with the theorems quoted there (Bourgain's lemma, Rider, Pisier).

**Consequence 4.** The hypothesis "connected" in Lemma 4 of [SF] cannot be omitted; an example for $`\Gamma=ℤ/2`$ is remark W3 in `AUDIT-SUMSETS-AND-THE-FIRST-PART-1.md`, which is my report, too. So for groups with torsion only (F) follows. The text claims no more.

## 6. Numerical tests (evidence, not proof)

My own programs; they are in `checks/question-q-1/` with their outputs. No violation occurred.

| Program | Arithmetic | What was tested |
|---|---|---|
| `exact_b3.py` | integers | (B.3) as an identity of formal power series up to degree 10: 60 identities in 10 groups; in 46 of them there are pairs in $`N\times N`$ which violate $`k'-l'\in2N`$, so the condition matters |
| `exact_checks.py` | fractions, rigorous tails | 53 sets, $`q(T)`$ computed exhaustively: $`\{-1,0,1\}^n`$ for $`n\le3`$ ($`q=1,3,5`$), $`\{1,\dots,24\}`$, $`\{1,2,\dots,2^9\}`$ ($`q=10`$, rank 1), all of $`ℤ/2^k`$ for $`k=1,2,3,5,7`$, all of $`𝔽_2^n`$ for $`n=1,2,4,7`$, random sets there and in mixed groups, sets with $`0`$ or $`\pm t`$. (i), (ii), $`m<20q`$, $`a\le5.25q`$, $`\lvert T_0\rvert\le2e^a`$, $`\rho\le1`$, (B.1) for $`M\le8`$. (B.2): 12250 pairs proved by enclosures; in 3650 further pairs the enclosures overlap (equality cases among them), and there is no contradiction. Largest $`m/q=1.80`$, largest $`a/q=1.02`$ |
| `repetitions_and_large.py` | integers; floating point | Step 2 (ii) for 382 sequences, 288 with repetitions. $`\{-1,0,1\}^4`$ with $`q\ge8`$, (B.1) for $`M\le1024`$; three sets in $`ℤ/1024`$ |
| `capacity.py` | floating point | $`I_m(\beta)`$ computed as a capacity (Blahut–Arimoto), 12 finite groups, 432 cases: (R1), (R1'), (R2), (B.9), and $`R_0`$ of Section 4.4. Smallest difference $`5.7`$ in (R1) and $`6.3`$ in (R1'); it is $`1.1`$ if $`2(\log2)m`$ is replaced by the maximum over $`x`$ of the actual mean of $`E(w)`$ |
| `pointwise.py` | floating point | the lemma of Section 4.4 for 1548 random $`x`$, $`\beta`$, $`\beta'`$, $`R'`$; smallest difference $`2\cdot10^{-6}`$ |
| `chain_in_Z.py` | floating point | the complete chain of Section 4.4 in the infinite group $`ℤ`$, six sets $`T`$, $`M\le64`$: every step, and $`\log\lvert MT_0\rvert\le\Delta_0+H(Q_2)\le\frac{41}3a+\log2+16(\log2)M`$. Example: for $`T=\{1,2,4,8,16\}`$ and $`M=16`$ the three numbers are $`6.19`$, $`7.25`$, $`225.2`$ |

*By hand.* For $`T=\{t\}`$ with $`t`$ of infinite order, $`Y=(t)`$, $`\rho(t)=\frac12`$ and $`a=\log\theta=0.756`$. For $`t`$ of order $`2`$, $`Y=(t)`$, $`\rho(t)=0.892`$ and $`a=0.638`$. For $`T=\{-1,0,1\}^n`$ we have $`|MT_0|=(2M+1)^n`$; so (B.1) with $`n\le M<2n`$ gives $`q(T)\ge c\,n\log n`$ for large $`n`$. The trivial bound $`(2q+1)^q`$ gives only $`q(T)\ge n`$. The stronger bound is true: it is proved in [W], Section 2, with random vectors, and $`2^q\le(2q+1)^n`$ shows that the order is right. So Theorem Q passes this test, in a family for which $`q(T)/\mathrm{rank}`$ is not bounded.

In (R2) the difference of the two sides is exactly $`n(\beta_1)`$ if $`mT_0=\Gamma_1`$ is a finite group, so (R2) has no slack as $`\beta_1\to\infty`$. (Take $`x`$ uniform; then $`I_m(\beta)=\log|\Gamma_1|-L(\beta)-n(\beta)`$.) This was seen in 284 cases and confirms the signs in (R2).

I also ran the author's programs `t7` to `t10` (for `t10` see F1). They finish without violation.

## 7. What I did not check

* The literature on Theorem Q itself, and the texts for the changes in [SF] and [W] (they were a task of the second auditor).
* The theorems of Rider and Pisier and the notes [BE], [LS], [TR] behind the remark on (II). For Theorem B I rely on my report `AUDIT-SUMSETS-AND-THE-FIRST-PART-1.md`, in which I found it valid.
* The author's program `t11_exact_identity.py`, because I did not have it.
