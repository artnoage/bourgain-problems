*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-EVERY-BOUNDARY-CONDITION.md` (now in three files), Sections 1, 2 and 5. The verdict is VALID WITH MINOR FIXES; no gap and no error in a proof was found. F1 to F7 and F9 are carried out in the published version (F2 and F4 also at further places of the same kind; F6 as a remark after Theorem 2.2, which keeps the hypothesis (P)), F8 on the sheet of the problem; on the title see the first paragraph of Section 1. Section 5 contains second derivations of the lower bound in Theorem 2.2, of Theorem 5.2(a) and of Lemma 5.1, and Section 6.3 an additional statement of the auditor (Proposition R) with a proof; nobody else has checked these two sections. Line numbers refer to the audited version. There Section 1 begins in line 21, Section 2 in line 49 (2.1: 54, 2.2: 76, 2.3: 122, 2.4: 141), Section 3 in line 163 (3.1: 175, 3.2: 202, 3.3: 226, 3.4: 242, 3.5: 310, 3.6: 374, 3.7: 395), Section 4 in line 473, Section 5 in line 534, Section 6 in line 591, Section 7 in line 613 and Section 8 in line 637. sha256 of the original report: 6b0c0e254cc6b8b08c2b382ebedaf7f7a4a19b9d1e528718138966b20ed1aeaf.*

# Audit 1 of "Moebius Schroedinger operators II": Sections 1, 2 and 5

Auditor: an AI agent (Grok Bot using Grok Build), not involved in writing the text. 31 December 2026 (UTC).
Object: the audited version of `NOTE-EVERY-BOUNDARY-CONDITION.md`, 106527 bytes, sha256 `23f8bfbed7c8a43650d631de401c9a86e1379070e9aebee46ac479a16ce562a4`; a proposal for the text on the sheet of Problem P258, 2076 bytes, sha256 `e2db466f957491ff2cc4b518852b44d92ae769cfe9fd1b6aea7bd034f78d661e`.
"Line n" is line n of the audited version. "Version 1" and "the paper" are used as in the text; their statements were taken as given.

What I did: I read the whole text once and Sections 1, 2, 5 line by line three times. I derived every step again, compared the quotations with their sources (Section 8), gave second derivations of Theorem 2.2 (lower bound), of Theorem 5.2(a) and of Lemma 5.1, tried to break each statement with examples, and made numerical tests.
I did not look at drafts, or at reports of other AI agents on this text.

---------------------------------------------------------------------------------------------------

## 1. Verdict

| Item | Verdict |
|---|---|
| Theorem 2.1 (a), (b), (c) | **VALID** |
| Theorem 2.2, with (E1), (E2) | **VALID** |
| Lemma 2.3 | **VALID** |
| Theorem 2.4 | **VALID** |
| Theorem 2.5 (conditional) | **VALID** |
| Remark on (Ch) in Section 2.4 (identity, $`4^n`$, $`O(\log\log N/\log N)`$) | **VALID** |
| Last sentence of Section 2.4 (line 161) | **VALID WITH MINOR FIXES** (F1, wording) |
| Lemma 5.1 | **VALID** |
| Theorem 5.2 (a), (b), (c), with (E7), (E8) | **VALID** |
| Proposition 5.3 | **VALID** |
| Remark after Proposition 5.3 (line 588) | **VALID WITH MINOR FIXES** (F2, wording) |
| Section 1 | **VALID WITH MINOR FIXES** (F3, F4, wording) |
| **The part as a whole (Sections 1, 2, 5)** | **VALID WITH MINOR FIXES** |

There is no gap and no error in a proof. All fixes concern wording or credit; no estimate, constant or conclusion changes. In particular:

* The inequality in Fatou's lemma has the right direction, and it gives exactly the *lower* logarithmic density. "At most scales" is described correctly wherever it is used.
* (E1), (E2) and Steps 3 to 6 of Theorem 2.2 are right. The second derivation (Section 5.1 below) uses neither Lemma 8a nor (2.2) and gives the same lower bound.
* Pure point spectrum for the Liouville function is honestly left open. I can add a proof that (NP) alone cannot give it, and that "lower" in Theorem 5.2(b) cannot be replaced by "upper" for the class (NP) (Section 6.3 below).

---------------------------------------------------------------------------------------------------

## 2. Findings

Corrected texts are given below.

**F1. Line 161, last sentence of Section 2.4. Too strong; minor.**
"… is a question on the sign patterns of $`\mu`$ of length $`\asymp\log\log N`$ only." Theorem 2.2 shows that (F) is *sufficient*. Nothing is shown about necessity.
*Corrected:* "So for $`\lambda\mu`$ and a.e. $`t`$ the passage from (1.1) to true exponential decay at all scales would follow from information on the frequencies of the sign patterns of $`\mu`$ of length $`O(\log\log N)`$ alone. (We do not claim that (F) is necessary.)"

**F2. Line 588, remark after Proposition 5.3. Too strong; minor.**
"localization for a.e. boundary condition would follow". Proposition 5.3 gives pure point spectrum and eigenfunctions $`O(n^{-20})`$, not exponential decay. (Version 1 says itself, in its summary, that many authors use "localization" only for exponential decay.) Also the rate is needed for every compact interval $`I`$.
*Corrected:* "pure point spectrum for a.e. boundary condition, with eigenfunctions $`O(n^{-20})`$, would follow from *any* rate in Theorem 5.2(a), for every compact interval $`I`$, which is summable along a sequence of tower type, for instance".

**F3. Line 38, Section 1, item 4. Imprecise; minor.**
"the frequencies of the words of length $`C\log\log N`$ in $`V|_{[1,N]}`$ converge in total variation". The length of the words changes with $`N`$, so there is no fixed space in which they converge. (F) itself (line 84) is stated correctly.
*Corrected:* "… approach those of one shift-invariant measure in total variation, for every $`C`$".

**F4. Lines 40 and 43, Section 1, items 5 and 6. Missing hypothesis; minor.**
"$`\lambda\ne0`$" is missing (items 1 and 2 have it). For $`\lambda=0`$ the statements are false. *Corrected:* begin both items with "Let $`\lambda\ne0`$."

**F5. Lines 539–540, (NP). Credit; minor.**
(NP) is equivalent to the hypothesis (4.1) of [B, Theorem 2]. That hypothesis asks for the same double limit for each periodic sequence in the pointwise closure of the shifts of $`V`$. There are at most $`|𝒜|^q`$ sequences of period $`q`$ with values in $`𝒜`$, and a periodic sequence outside the closure has no long matching window at all.
*Add after (NP):* "There are only finitely many sequences of period $`q`$ with values in the range of $`V`$; so (NP) is equivalent to the hypothesis (4.1) of [B, Theorem 2]."

**F6. Theorem 2.2, hypothesis (P). Optional, no error.**
(P) is used only in the last sentence of Step 1, for $`L_\nu>0`$ a.e. So the theorem holds for every $`V`$ with finitely many values, (F), and $`L_\nu(E)>0`$ for a.e. $`E`$. By (E7) this is also true under (NP). *Possible text:* "Let $`V`$ have finitely many values and satisfy (F), and let (P) or (NP) hold."
Consequence: if (F) holds for $`\lambda\ell`$, $`\lambda\ne0`$, with the measure of independent fair signs, then all conclusions of Theorem 2.2 hold for $`\lambda\ell`$. (P) and (NP) are independent of each other: $`\lambda\ell`$ has (NP) but not (P); the potential in Section 6.1 below has (P) but not (NP).

**F7. Letters. Formal.**
In Section 2 the letter $`\eta`$ is the density bound in Theorem 2.1(c), the ratio of the scales in Steps 3 to 5 of Theorem 2.2, and $`\mu^2`$ in Sections 2.3 and 2.4. One could write $`\theta`$, which is not used in the text, for the ratio of the scales.

**F8. Proposed text for the sheet (and title). Formal.**
"every eigenfunction decays exactly like $`\exp(-L(E)n)`$". What is proved is $`\lim\frac1n\log|\cdot|=-L(E)`$; a factor $`e^{o(n)}`$ is not controlled.
*Corrected (sheet):* "every eigenfunction decays exponentially with the exact rate $`L(E)`$, where $`L(E)>0`$ is the Lyapunov exponent". The words "every boundary condition" in the title can be misread as pure point spectrum for every $`t`$; Section 1 itself is clear.

**F9. For the third auditor, not my part.**
[SZ] is cited with the numbers of the authors' preprint, as the list of references says. In the printed version (J. Funct. Anal. 140 (1996)) the theorems are 3.1, 3.2, 3.8, 4.1, 4.2, and 3.3 is a lemma.

---------------------------------------------------------------------------------------------------

## 3. Answers to six groups of questions, (a) to (f)

**(a) Theorem 2.1.** Every inequality is in the right direction: $`\int_I\liminf_N\le\liminf_N\int_I`$. For the *upper* density Fatou would need the opposite inequality, and Proposition 10 gives no summable bound for a fixed $`c`$; so the text claims only what the proof gives.
"At most scales" is described correctly wherever it occurs (lines 37, 38, 43, 54, 536, 599, 601, 618, 634, 635, and the proposed text for the sheet): the exceptional $`n`$ have lower logarithmic density at most $`\eta`$, so most $`n\le N`$ are good for arbitrarily large $`N`$, not for all large $`N`$. (c): the null set, Lemma 8 and the factor $`n^{15}`$ are used correctly (4.1).

**(b) Theorem 2.2.** All six steps are right (4.2). Lemma 4.1 of the paper is applied with its exact hypothesis $`|w_i|\ge\delta|w_0|`$, $`1\le i\le n`$, and its exact constant. The sum over all $`x`$ is harmless, because only linearity of the integral is used and no independence of blocks. The factor $`\frac1n`$ comes from the telescoping sum.

**(c) Lemma 2.3.** The bound $`Cn/\log N`$ holds with an absolute $`C`$, uniformly for $`1\le n\le N`$, $`N\ge2`$. It does not depend on $`\lambda`$.

**(d) Remark on (Ch).** The identity is right, because $`\mu^3=\mu`$ (also checked in exact arithmetic). The factor is $`\sum_S(2^{|S|}-1)2^{n-|S|}\le4^n\le4(\log N)^{C\log4}`$ with $`\log4<2`$. With $`A=2C+1`$ one gets $`O(1/\log N)+O(n/\log N)=O(\log\log N/\log N)`$.

**(e) Section 5.** From the literature on $`\ell`$ only [MRT, Theorem 1.3] is used: the *natural* average over $`x\in[0,X]`$, with the supremum over $`\alpha`$ *outside* the integral. It is quoted correctly. In fact only $`\alpha=0`$ is needed (5.3). Theorem 5.2 holds for a.e. $`E`$ and a.e. $`t`$ as stated.
Proposition 5.3 is right. The statement that pure point spectrum does not follow is honest, and it can be strengthened (6.3).

**(f) Section 1.** The quantifiers (every $`t`$; a.e. $`t`$; all $`t`$ outside a set of dimension 0; all $`(t_0,t_1)`$ outside a set of dimension 1) agree with Theorems 2.1, 2.2, 2.4, 2.5, 3.1, 3.2, 3.3, 4.1, 4.2, 5.2 and Propositions 3.12, 3.13, 3.16, 5.3 *as they are stated*. The proofs in Sections 3 and 4 are not my part. Only F3 and F4 should be changed.

---------------------------------------------------------------------------------------------------

## 4. Line-by-line checks

### 4.1. Theorem 2.1

(a) Proposition 10 with $`m\ge m_1`$, $`e^{-cm/3}\le\varepsilon`$, $`c_1=\exp(-\Lambda^m)`$, $`n_0=\lceil\exp(\Lambda^m)\rceil`$. Order of choice: $`I`$, then $`\Lambda,c,m_1`$, then $`\varepsilon`$, $`m`$, $`c_1,n_0`$.

(b) For $`c\le c_1(\varepsilon)`$
```math
\int_If_c\,dE\le\liminf_N\frac1{\log N}\sum_{n\le N}\frac1n|\{E\in I:\log R_E(n)< cn\}|\le\limsup_N\frac1{\log N}\Bigl(|I|\sum_{n< n_0}\frac1n+\varepsilon\sum_{n_0\le n\le N}\frac1n\Bigr)=\varepsilon .
```
$`f_c`$ is measurable and non-decreasing in $`c`$, so $`\lim_{c\to0}f_c`$ exists; its integral is $`\le\varepsilon`$ for every $`\varepsilon`$. If $`\limsup\frac1n\log R_E(n)\le0`$, then $`f_c(E)=1`$ for every $`c>0`$. Right.
(The lower logarithmic density is at least the lower natural density, so the statement is the stronger one of the two.)

(c) Enlarging the null set is allowed in Lemma 8: its hypothesis is a statement on all $`E\notin𝒩`$, and $`\rho_t(𝒩)=0`$ for a.e. $`t`$ for every fixed null set. For a given $`\eta`$ take $`c`$ with $`f_{2c}(E)\le\eta`$. If $`\log R_E(n)\ge2cn`$, then (2.4) gives
$`Cn^{15}e^{-2cn}\le e^{-cn}`$ for $`n\ge n(E,c)`$; finitely many $`n`$ do not change a logarithmic density. For the last sentence use $`\eta<1`$: the set of good $`n`$ is infinite.

### 4.2. Theorem 2.2

*Definitions.* $`\log\|M_w\|\ge0`$ because $`\det M_w=1`$. Subadditivity follows from shift-invariance. (F) for one $`C`$ implies convergence for each fixed $`n`$, because $`P_{N,n}`$ is *exactly* the marginal of $`P_{N,n'}`$, $`n'\ge n`$, on the first $`n`$ letters (the starting points are always $`0\le x<N`$).

*Step 1.* For each $`s`$ at most $`s+(n-1)\le2(n-1)`$ matrices at the ends are not covered. Each $`x\in[0,N-n]`$ occurs for exactly one pair $`(s,j)`$. $`R_E(N)\le\|M_N(0,E)\|`$ because $`R_E(0)=1`$. $`L_\nu>0`$ a.e. follows from Theorem 2.1(b). Here (P) is used, and nowhere else.

*Step 2.* (2.2) with $`\delta=e^{-\varepsilon n}`$ for the pairs $`(x,x+i)`$, $`1\le i\le n`$, gives $`2\pi ne^{-2\varepsilon n}`$ (also for $`x=0`$). Outside of $`ℬ_x^{(n)}`$ we have $`|w_i|\ge\delta|w_0|`$ for $`1\le i\le n`$, which is the hypothesis of Lemma 4.1 of the paper; its bound is $`s\delta^2/(2+nM)`$.
On $`ℬ^{(n)}_x`$: $`-n\log M\ge\log\|M_n\|-2n\log M`$. Telescoping, valid for every $`N\ge n`$ (also for $`N<2n`$):
```math
\sum_{x=0}^{N-n}\bigl[\log R_E(x+n)-\log R_E(x)\bigr]=\sum_{y=N-n+1}^N\log R_E(y)-\sum_{y=0}^{n-1}\log R_E(y)\le n\log R_E(N)+n(n-1)\log M .
```
Division by $`n`$ gives (E1); the text has $`2n\log M`$ where $`(n-1)\log M`$ suffices. (E1) holds for all $`E\in I`$, $`N\ge n`$ and every bounded $`V`$.

*Step 3.* $`\int_IZ_{N,n}\le(N-n+1)2\pi ne^{-2\varepsilon n}`$ and Markov's inequality give (E2). With $`n_k\ge\frac2\varepsilon\log(k+1)`$: $`2\pi n_ke^{-\varepsilon n_k}=O(\log(k+1)(k+1)^{-2})`$, summable.

*Step 4.* For $`0\le f\le S`$: $`|\int f\,dP-\int f\,dQ|\le S\,d_{TV}(P,Q)`$ with $`d_{TV}=\sup_A|P(A)-Q(A)|`$; here $`S=n\log M`$, and the factor $`n`$ cancels. The $`n-1`$ values of $`x`$ with $`N-n<x<N`$ cost at most $`\frac{n\log M}N`$. $`\frac1n\int\log\|M_w\|d\nu_n\ge L_\nu(E)`$ because $`L_\nu`$ is the infimum.
$`\log\log N_k=\log k+O(1)`$, so $`n_k\le\frac3\varepsilon\log\log N_k`$ for large $`k`$; so $`C`$ is chosen after $`\varepsilon`$ and the ratio of the scales, and (F) is assumed for every $`C`$. There is no circle.
In (E1) the three other terms divided by $`N_k`$ tend to $`-2\varepsilon`$, because $`n_k\to\infty`$ and $`n_k/N_k\to0`$.

*Step 5.* (2.3) with $`a=N_k`$, $`b=n`$. $`N_k/n\ge N_k/N_{k+1}\to(1+\eta)^{-1}`$; the positivity of $`L_\nu(E)-2\varepsilon`$ is needed for the product and is assumed. Countably many null sets.

*Step 6.* The hypotheses of Lemma 7 hold, since $`R_E(n)\ge e^{L_\nu n/2}\ge\exp(n^{1/2})`$ for large $`n`$. Upper bound: (2.4). Lower bound: the determinant of $`\Psi_E(n)`$ and $`(u_E(n+1),u_E(n))^T`$ is a constant $`d\ne0`$, so $`|(u_E(n+1),u_E(n))|\ge|d|/R_E(n)`$. Together the limit is $`-L_\nu(E)`$.

### 4.3. Lemma 2.3 and Theorem 2.4

* The words at $`x`$ differ only if some $`x+i\le N+n-1`$ is divisible by $`p^2`$ with $`p>y`$. Each such integer serves at most $`n`$ values of $`x`$. So there are at most $`n\sum_{p>y}\frac{N+n}{p^2}`$ such $`x`$; the "+1" of the text is superfluous and harmless.
* $`\sum_{p>y}p^{-2}\le\frac1y`$ for every real $`y\ge1`$: for $`1\le y<2`$ the sum is $`0.4522\ldots<\frac12`$; for $`y\ge2`$ compare the sum over all odd integers $`>y`$ with an integral (convexity): it is at most $`\frac1{2\lfloor y\rfloor}\le\frac1{\lfloor y\rfloor+1}<\frac1y`$.
* The law of $`x`$ mod $`Q_y`$ differs from the uniform law by $`\frac{r(Q_y-r)}{NQ_y}\le\frac{Q_y}{4N}`$, $`r=N`$ mod $`Q_y`$. $`Q_y\le16^y`$ by $`\prod_{p\le y}p\le4^y`$.
* $`y=\frac{\log N}{2\log16}`$ gives $`8\log16\,\frac n{\log N}+2nN^{-1/2}+N^{-1/2}\le\frac{Cn}{\log N}`$. For $`y<1`$, i.e. $`N<256`$, the claim is trivial with $`C\ge6`$.
* The Cauchy argument, consistency and shift-invariance of $`\nu_n`$ are right.

Theorem 2.4: (P) from Lemma 11 of version 1; (F) from the lemma, as $`\log\log N/\log N\to0`$; density of the eigenvalues from the proof of Theorem 2 in Section 5 of version 1, which covers $`\lambda\mu^2`$. Right.

### 4.4. Theorem 2.5 and (Ch)

Theorem 2.5 is Theorem 2.2. For the remark: for $`i\in S`$ we have $`1\{\mu=w_i\}=\frac12\mu^2(1+w_i\mu)`$. The indicator $`1\{\eta(x+i)=1_S(i)\ \forall i\}`$ is $`\sum_{S'\supset S}(-1)^{|S'\setminus S|}\prod_{i\in S'}\mu^2(x+i)`$; multiplied by $`\prod_{i\in T}\mu(x+i)`$, $`T\subset S`$, it gives by $`\mu^3=\mu`$ the sums of (Ch) with $`T'=S'\setminus T`$, which is disjoint from $`T`$.
$`T=\emptyset`$ gives exactly $`2^{-|S|}P^\eta_{N,n}(1_S)`$. The number of terms, with the weights $`2^{-|S|}`$ and the $`2^{|S|}`$ words with support $`S`$, is $`\sum_S(2^{|S|}-1)2^{n-|S|}\le4^n`$.
(Ch) with $`A=2C+1`$ covers $`n\le C\log\log N+1`$ for large $`N`$. The passage from $`P^\eta`$ to $`\nu_n`$ costs exactly $`d_{TV}(P^\eta_{N,n},\nu^\eta_n)`$, because the signs are independent of $`\eta`$. Right.

### 4.5. Lemma 5.1

For $`m\in(x,x+h]`$, $`q\mid m`$, we get $`\ell(m+q)=\ell(m)`$, so $`\ell`$ is constant on the multiples of $`q`$ in the window; there are at least $`h/q-1`$. For integer $`h`$ and real $`x'\in(x,x+1)`$ the two sums are even identical. $`h/q-2\ge h/(2q)`$ for $`h\ge4q`$.
With $`X=N+1`$ Markov's inequality gives the stated bound; the limits $`N\to\infty`$, then $`h\to\infty`$ are in the order of (NP). $`q`$ is fixed, so the factor $`2q`$ is harmless.

### 4.6. Theorem 5.2

(a) *Negation:* for $`c=\frac1j`$, $`n_0=j`$ one gets $`N_j\ge j`$. After passing to a subsequence the inequality with the new index is still true, because $`\frac1{j_i}\le\frac1i`$. *Limit measure:* diagonal choice; the marginal of $`P_{N,n+1}`$ on the last $`n`$ letters differs from $`P_{N,n}`$ by $`O(1/N)`$, so $`\nu`$ is shift-invariant.
*Periodic sequences:* $`\nu\{s(i+q)=s(i),1\le i\le h\}\le\limsup_N\frac1N\#\{\dots\}`$ for each $`h`$; then $`h\to\infty`$, (NP). *Kotani:* the survey [D] (pp. 2–3 and Theorem 9) works with an invertible ergodic transformation; the text has the extension to $`𝒜^{ℤ}`$, so the hypotheses hold for almost every ergodic component. A two-sided periodic sequence has a periodic right half, so the half-line statement is enough.
*(E7):* $`\inf\int\ge\int\inf`$; joint measurability is clear (continuous in $`E`$, measurable in $`\alpha`$); Fubini. *End:* the order $`\varepsilon`$, $`n\ge n(\varepsilon)`$, $`j\ge j(n,\varepsilon)`$ is right; on the set in question $`L_\nu(E)-4\varepsilon\le\frac1j\le\varepsilon`$. Then $`n\to\infty`$ for fixed $`\varepsilon`$, then $`\varepsilon\to0`$, with $`L_\nu\ge0`$. Right.

(b) As 2.1(b), for every compact $`I\subsetℝ`$.

(c) $`\int\varphi(n)^2d\rho_t=1`$ gives $`|\varphi(n)|\le Cn`$ for $`\rho_t`$-a.e. $`E`$. $`b\ne0`$: otherwise $`|\Phi(n)|=|a|R_E(n)`$ would grow exponentially along a sequence. (E8): $`|a+b\alpha_N|\le|\Phi(N)|/R_E(N)\le CN/R_E(N)`$; by (2.5) and (2.3) $`|\alpha_N-\alpha_n|\le CR_E(n)^{-2}\sum_{j\le N}j^4`$. $`C`$ depends on $`E,t`$, not on $`n,N`$.
With $`A=2+2c^{-1}\log M_E`$ and $`n\le N/A`$: $`n\log M_E\le\frac{cN}2`$. Then $`|\Phi(n)|\le C(Ne^{-cN/2}+(A^2n)^5e^{-cn})\le e^{-cn/3}`$ for large $`n`$, because $`N\ge2n`$. *Covering:* $`[An,An+A)\subset[An,A^2n]`$ because $`A\ge2`$; the intervals are disjoint; each has at least $`A-1`$ integers, all $`<A(n+1)`$, so the sum of the reciprocals is $`\ge\frac{A-1}{A(n+1)}\ge\frac1{4n}`$.
So the factor is $`1+4=5`$. The lower density passes on with $`N=\lfloor K/A\rfloor-1`$, $`\log N\sim\log K`$, along the sequence of $`K`$ that realises the lower density of $`ℬ`$. $`A`$ depends on $`c`$, and $`c`$ is chosen after $`E`$ and $`\eta`$. Right.

### 4.7. Proposition 5.3 and the remark

For $`N_i\le n<N_{i+1}`$: $`e^{c_iN_i}\ge N_{i+1}^{100}>n^{100}`$, so $`R_E(n)\ge c_En^{98}`$ (for $`n=N_i`$ trivially). $`J=R_E(n)^{1/10}\ge n`$ for large $`n`$. The terms $`n<j\le J`$ contribute at most $`c_E^{-2}J^5R_E(n)^{-2}=c_E^{-2}R_E(n)^{-3/2}`$, the terms $`j>J`$ at most $`J^{-99}=R_E(n)^{-9.9}`$.
So $`|U_n|\le CR_E(n)^{-1/2}\le Cn^{-49}`$, better than the $`n^{-40}`$ of the text. A solution that is $`O(n)`$ is a multiple of $`u_E`$, so $`\rho_t|_I`$ is carried by the countable set of eigenvalues. The exponent $`-20`$ is right with room.
*The $`\log^*`$ example:* take $`N_{i+1}=\lfloor\exp(c_iN_i/100)\rfloor`$, $`c_i=1/\log^*N_i`$; then $`\log N_{i+1}\ge N_i^{1/2}`$ for large $`i`$, so $`\log^*N_i\ge i-i_0`$, and $`\sum(\log^*N_i)^{-2}<\infty`$. Right. The last sentence, on (P), is right too: with $`m_i\asymp\log\log N_i`$ the bounds $`e^{-cm_i/3}`$ are summable along such a sequence.

### 4.8. Does a constant depend on something it must not depend on?

| Place | Order of choice |
|---|---|
| 2.1(a) | $`I`$; $`\Lambda,c,m_1`$; $`\varepsilon`$; $`m`$; $`c_1,n_0`$ |
| 2.1(c) | $`t,u,E`$; $`\eta`$; $`c`$; $`n`$ large |
| 2.2 | $`I`$, $`M`$; $`\varepsilon,\eta`$; $`n_k,N_k`$; $`C(\varepsilon,\eta)`$; (F) for this $`C`$ |
| 2.3 | $`C`$ absolute |
| (Ch) | $`C`$; $`A=2C+1`$; $`N_0(A)`$ |
| 5.2(a) | $`\varepsilon_0`$; $`N_j`$; $`\nu`$; $`\varepsilon`$; $`n(\varepsilon)`$; $`j(n,\varepsilon)`$ |
| 5.2(c) | $`t`$; $`E`$; $`a,b,C`$; $`\eta`$; $`c`$; $`A(c,E)`$; $`n`$ large |
| 5.3 | $`(c_i),(N_i)`$; $`E`$; $`i_0,c_E`$ |

No constant is used before it is chosen.

---------------------------------------------------------------------------------------------------

## 5. Second derivations

### 5.1. Theorem 2.2, lower bound (the step I regard as the most critical one)

This derivation uses Boole's identity and the inequality of the arithmetic and geometric means. It uses neither Carmona's identity (2.2) nor Lemma 8a, and it has no exceptional blocks.

**Claim (\*).** *Let $`V`$ be real, $`x\ge0`$, $`b\ge x+2`$, $`P=A_b(E)\cdots A_{x+1}(E)`$, $`0<\eta\le1`$. Then*
```math
\Bigl|\Bigl\{E\inℝ:\ R_E(b)<\frac\eta{3\sqrt2}\,\|P\|\,R_E(x)\Bigr\}\Bigr|\le16\,\eta .
```

*Proof.* For $`\beta=0,1`$ let $`\psi^\beta`$ be the solution of (2.1) with $`\Psi^\beta(b)=e_\beta`$, $`e_0=(0,1)^T`$, $`e_1=(1,0)^T`$. $`W_\beta=\det(\Psi_E(n),\Psi^\beta(n))`$ does not depend on $`n`$; at $`n=b`$ it is $`\psi_E(b+1)`$ for $`\beta=0`$ and $`-\psi_E(b)`$ for $`\beta=1`$. So $`|W_\beta|\le R_E(b)`$.
Let $`H'=H_{[1,b]}`$ for $`\beta=0`$ and $`H'=H_{[1,b-1]}`$ for $`\beta=1`$. Then $`G(y,y')=\langle\delta_y,(E-H')^{-1}\delta_{y'}\rangle=\psi_E(y)\psi^\beta(y')/W_\beta`$ for $`y\le y'`$.
For a unit vector $`\phi`$ the function $`\langle\phi,(E-H')^{-1}\phi\rangle`$ is $`\sum_jp_j/(E-E_j)`$ with $`p_j\ge0`$, $`\sum p_j=1`$. By Boole's identity it is larger than $`1/\eta`$ in modulus on a set of measure exactly $`2\eta`$.

Let $`x\ge1`$. Use $`\phi=\delta_x,\ \delta_{x+1},\ (\delta_x\pm\delta_{x+1})/\sqrt2`$. Outside of a set of measure $`8\eta`$ we get $`|G(x,x)|,|G(x+1,x+1)|,|G(x,x+1)|\le1/\eta`$; so three of the four products $`\psi_E(x+i)\psi^\beta(x+j)`$, $`i,j\in\{0,1\}`$, are at most $`|W_\beta|/\eta`$, and the fourth differs from one of them by $`\pm W_\beta`$, so it is at most $`2|W_\beta|/\eta`$.
Hence $`R_E(x)|\Psi^\beta(x)|\le\sqrt7|W_\beta|/\eta\le3R_E(b)/\eta`$. For $`x=0`$ we have $`\psi_E(0)=0`$, $`\psi_E(1)=1`$, $`|\psi^\beta(0)|=|W_\beta|`$, $`|\psi^\beta(1)|=|W_\beta G(1,1)|`$, with the same result.
Finally $`\Psi^\beta(x)=P^{-1}e_\beta`$, and $`\max_\beta|P^{-1}e_\beta|\ge\|P^{-1}\|/\sqrt2=\|P\|/\sqrt2`$. $`\square`$

**The lower bound.** Let $`I,M,\varepsilon`$ be as in Step 2, $`n\ge2`$, and $`g_x(E)=\|M_n(x,E)\|R_E(x)/R_E(x+n)`$. By (\*) $`|\{g_x>s\}|\le48\sqrt2/s`$ for $`s\ge3\sqrt2`$, so $`\int_Ig_x^{1/2}dE\le C_I`$, where $`C_I`$ depends only on $`|I|`$, not on $`x,n,V`$.
Let $`K=N-n+1`$. The geometric mean of the $`g_x^{1/2}`$, $`0\le x\le N-n`$, is at most the arithmetic mean, so $`\int_I\exp\bigl(\frac1{2K}\sum_x\log g_x\bigr)dE\le C_I`$. By Markov's inequality $`\sum_x\log g_x\le\varepsilon nN`$ outside of a set of measure at most $`C_Ie^{-\varepsilon n/2}`$.
With the telescoping sum of Step 2 this gives there
```math
\log R_E(N)\ \ge\ \frac1n\sum_{0\le x\le N-n}\log\|M_n(x,E)\|-\varepsilon N-n\log M .
```
Take $`n_k=\lceil\frac4\varepsilon\log(k+1)\rceil`$, $`N_k`$ as in the text; the exceptional measures are summable. Step 4 is as in the text. In Step 5 one can replace (2.3) by its analogue from (\*): with $`\eta=b^{-3}`$, $`\|P\|\ge1`$ and Borel–Cantelli, $`R_E(b)\ge c_Eb^{-3}R_E(x)`$ for a.e. $`E`$ and all $`b\ge x+2`$. This proves $`\liminf\frac1n\log R_E(n)\ge L_\nu(E)`$ for a.e. $`E`$ again. $`\square`$

### 5.2. Theorem 5.2(a) with logarithmic potentials instead of (E1), (E2)

Let $`\sigma_N`$ be the normalised eigenvalue counting measure of $`H_{[1,N]}`$; then $`\frac1N\log|\psi_E(N+1)|=\int\log|E-y|\,d\sigma_N(y)`$. Along $`N_j`$ (as in the proof of 5.2(a)) the moments of $`\sigma_{N_j}`$ converge, because they are determined by the frequencies of words of fixed length; so $`\sigma_{N_j}\to k_\nu=\int k_\alpha\,d\alpha`$ weakly.
The map $`y\mapsto\log|\cdot-y|\in L^1(I)`$ is norm continuous, so $`\frac1{N_j}\log|\psi_E(N_j+1)|\to\int\log|E-y|\,dk_\nu(y)`$ in $`L^1(I)`$. By the Thouless formula [D, (4)] for the ergodic components the limit is $`\int\gamma_\alpha(E)d\alpha`$ for a.e. $`E`$, and this is positive for a.e. $`E`$ by Kotani's theorem and Fubini.
As $`R_E(N)\ge|\psi_E(N+1)|`$, $`|\{E\in I:\log R_E(N_j)<N_j/j\}|>\varepsilon_0`$ for all $`j`$ would give $`|\{E\in I:\text{limit}=0\}|\ge\varepsilon_0`$, a contradiction. $`\square`$

By-product: if along a sequence of $`N`$ the words of each fixed length have frequencies $`\nu_n`$ (no rate), then along this sequence $`\frac1N\log R_E(N)\to L_\nu(E)=\int\gamma_\alpha(E)d\alpha`$ *in measure* on every compact interval (upper bound: Step 1 of the proof of Theorem 2.2). So in Theorem 2.2 the rate in (F) serves only to get convergence for almost every $`E`$ along all $`N`$.

### 5.3. Lemma 5.1 with $`\alpha=0`$ only

$`\ell(qk)=\ell(q)\ell(k)`$. So if $`\ell(x+i+q)=\ell(x+i)`$ for $`1\le i\le h`$, then $`\ell`$ is constant on the integers $`k\in(\frac xq,\frac{x+h}q]`$, and $`|\sum_{y\le k\le y+h/q}\ell(k)|\ge\frac hq-1`$ for all real $`y\in(\frac xq,\frac{x+1}q)`$. These intervals of $`y`$ are disjoint and lie in $`[0,\frac Nq]`$.
[MRT, Theorem 1.3] with $`\alpha=0`$, $`H=h/q`$, $`X=N/q`$ and Markov's inequality give at most $`2C\bigl(\frac{\log\log(h/q)}{\log(h/q)}+(\log(N/q))^{-1/700}\bigr)N`$ such $`x<N`$, if $`h\ge10q`$. $`\square`$

---------------------------------------------------------------------------------------------------

## 6. Attempts to break the statements

### 6.1. (F) cannot be dropped in Theorem 2.2

Let $`V=0`$ on $`(4^j,2\cdot4^j]`$ and $`V=\lambda\mu^2`$ on $`(2\cdot4^j,4^{j+1}]`$, $`j\ge0`$. (P) holds, with a larger $`\Lambda`$: repeat the proof of Lemma 11 in the last complete block of $`\lambda\mu^2`$ below $`N`$. By 5.2, on compact subintervals of $`(-2,2)`$ $`\frac1N\log R_E(N)`$ tends in measure to $`\frac13L(E)`$ along $`N=2\cdot4^j`$ and to $`\frac23L(E)`$ along $`N=4^{j+1}`$.
So for a.e. $`E\in(-2,2)`$ the limit does not exist. (The numbers in Section 7 agree.) So the hypothesis (F) is not superfluous. This $`V`$ does not have (NP).

### 6.2. The limit measure need not be ergodic

Let $`V`$ be 0 and $`\lambda\mu^2`$ on alternate blocks, where a block near $`x`$ has a length of about $`\sqrt x`$. Then (P) holds (as in Lemma 11), and (F) holds: take $`y=(\log\log N)^2`$ in the proof of Lemma 2.3 in each block beyond $`\sqrt N`$; there $`16^y`$ is much smaller than the length $`\ge N^{1/4}`$ of the block.
The measure $`\nu`$ is half the sum of two ergodic measures, and $`L_\nu=\frac12(L_0+L)`$. Theorem 2.2 allows this, and nothing in its proof uses ergodicity. The numbers agree (Section 7).

### 6.3. (NP) alone does not give pure point spectrum, and "lower" cannot be replaced by "upper" in Theorem 5.2(b)

This is my own addition. It is not needed for any verdict, and nobody else has checked it. It shows that the honest statement in Section 5 cannot be improved for the class (NP).

**Proposition R.** *For every $`\delta>0`$ there are $`V:ℤ_+\to\{0,1\}`$ with (NP) and a Borel set $`S\subset(-2,2)`$, $`|S|\ge4-\delta`$, such that for $`E\in S`$ equation (2.1) has no solution $`\ne0`$ in $`\ell^2(ℤ_+)`$, and $`\{n:\log R_E(n)<cn\}`$ has upper logarithmic density 1 for every $`c>0`$.*

*Consequence.* No $`H_t`$ has an eigenvalue in $`S`$. As $`\int\rho_t(S)dt=|S|>0`$, there is a set of $`t`$ of positive measure for which $`H_t`$ does not have pure point spectrum. (For these $`t`$ the measure $`\rho_t`$ is purely singular continuous on $`S`$, by Remling's theorem as quoted in [B, Proposition 1].)
The lower bound for all solutions in Step C also shows that "lower" cannot be replaced by "upper" in Theorem 5.2(c) for the class (NP).

*Proof.* For a periodic $`U:ℤ\to\{0,1\}`$ let $`𝔅(U)`$ be the set of $`E`$ at which the trace of the monodromy matrix has modulus $`<2`$. For $`E\in𝔅(U)`$ let $`K_U(E)<\infty`$ be the supremum of the norms of all transfer matrices of $`U`$.

*Step A.* Let $`U`$ have the period $`2^a`$, $`U(s)=0`$, and $`U_b=U+1_{s+2^bℤ}`$, $`b>a`$. *For all $`\varepsilon>0`$ and $`b_0`$ finitely many $`b\ge b_0`$ suffice for $`|𝔅(U)\setminus\bigcup_b𝔅(U_b)|\le\varepsilon`$.* Let $`M(E)`$ be the monodromy matrix of $`U`$ over the sites $`s+1,\dots,s+2^a`$. Changing the value at one site from 0 to 1 multiplies its matrix from the left by $`𝖭=\begin{pmatrix}1&-1\\0&1\end{pmatrix}`$.
So the trace for $`U_b`$ is $`\mathrm{tr}(𝖭M(E)^R)`$, $`R=2^{b-a}`$. On $`𝔅(U)`$ $`M(E)`$ is conjugate to the rotation by $`\theta(E)`$, $`2\cos\theta=\mathrm{tr}\,M`$, so this trace is $`\varrho(E)\cos(R\theta(E)+\chi(E))`$ with continuous $`\varrho\ge2`$ and $`\chi`$; and $`\theta`$ is analytic with $`\theta'\ne0`$.
By the Riemann–Lebesgue lemma $`|Y\cap𝔅(U_b)|\to\int_Y\frac2\pi\arcsin\frac2{\varrho(E)}\,dE`$, $`b\to\infty`$, for every measurable $`Y\subset𝔅(U)`$. The integrand is positive. Choose the $`b`$ one after the other, each time with $`Y`$ = the part of $`𝔅(U)`$ that is not yet covered; after finitely many steps the rest is $`\le\varepsilon`$.

*Step B (a tree of periodic potentials).* Level 0 is $`U=0`$, $`𝔅(0)=(-2,2)`$. Let $`U=1_{A_1}+\dots+1_{A_{l-1}}`$ be of level $`l-1`$, $`A_i=s_i+2^{b_i}ℤ`$ pairwise disjoint, $`b_1<\dots<b_{l-1}`$. Choose $`s_l`$ with $`U(s_l)=0`$ and, by Step A, finitely many $`b_l\ge G_{l-1}+2l+4`$; the potentials $`U+1_{A_l}`$, $`A_l=s_l+2^{b_l}ℤ`$, are its successors of level $`l`$.
$`A_l`$ is disjoint from the other $`A_i`$, because $`U`$ has the period $`2^{b_{l-1}}`$. $`G_l`$ is the largest exponent of level $`l`$, $`G_0=0`$. With small errors in Step A the union $`F_l`$ of the $`𝔅(U)`$, $`U`$ of level $`l`$, satisfies $`|(-2,2)\setminus F_l|\le\delta`$ for all $`l`$.

*Step C (the potential).* Let $`W_1,W_2,\dots`$ be all potentials of level 1, then all of level 2, and so on. Let $`V=W_j`$ on $`(N_{j-1},N_j]`$, $`N_0=0`$, where $`N_j`$ grows so fast that $`N_j\ge j(N_{j-1}+\text{periods of }W_j,W_{j+1})`$, $`4^{N_{j-1}}\le N_j^{1/8}`$, and $`X_j=\{E\in𝔅(W_j)\cap(-2,2):K_{W_j}(E)>N_j^{1/8}\}`$ has measure $`\le2^{-j}`$.
Let $`S`$ be the set of the $`E\in(-2,2)`$ that are in infinitely many $`𝔅(W_j)`$ and in finitely many $`X_j`$. By Fatou's lemma and Borel–Cantelli $`|S|\ge\limsup_l|F_l\cap(-2,2)|\ge4-\delta`$. If $`E\in𝔅(W_j)\setminus X_j`$, then $`\|M_n(0,E)\|\le4^{N_{j-1}}N_j^{1/8}\le N_j^{1/4}`$ for $`n\le N_j`$.
So each solution $`u\ne0`$ has $`|(u(n+1),u(n))|\ge c_uN_j^{-1/4}`$ for $`n\le N_j`$, and $`\sum_{n\le N_j}(u(n)^2+u(n+1)^2)\ge c_u^2N_j^{1/2}`$, for infinitely many $`j`$: $`u\notin\ell^2`$. And $`\log R_E(n)\le\frac14\log N_j<cn`$ for $`\frac1{4c}\log N_j<n\le N_j`$, which gives the upper density 1.

*Step D (NP).* Fix $`q=2^vq'`$, $`q'`$ odd. Let $`r`$ be large and $`h=2^{G_r+r}`$. Windows $`(x,x+h+q]`$ which meet two blocks, or a block of a level $`<r`$, have density 0. In the other blocks $`V=1_{A_1}+\dots+1_{A_k}`$, $`k\ge r`$, and the windows which meet some $`A_l`$, $`l>r`$, have upper density at most $`\sum_{l>r}2h\,2^{-b_l}\le\sum_{l>r}2^{r-2l-3}\le2^{-r-4}`$.
Suppose that another window satisfies $`V(x+i+q)=V(x+i)`$, $`1\le i\le h`$. Let $`z`$ be the first element of $`A_r`$ with $`z>x`$; $`z\le x+2^{G_r}\le x+\frac h2`$. Then $`V(z+mq)=1`$, so $`z+mq\in A_1\cup\dots\cup A_r`$, for $`0\le m\le m_*`$, where $`m_*+1\ge\frac h{2q}`$. For $`l<r`$, $`b_l\le v`$ there is no $`m`$ with $`z+mq\in A_l`$, because $`z+mq\equiv z`$ mod $`2^{b_l}`$ and $`z\notin A_l`$.
For $`b_l>v`$ these $`m`$ are in one residue class mod $`2^{b_l-v}`$; these are at most $`2^{v-b_l}(m_*+1)+1`$. As $`b_{l+1}\ge b_l+8`$, the sum over $`l\le r`$ is at most $`0.51(m_*+1)+r`$. So $`\frac h{2q}\le m_*+1\le3r`$, which is false for large $`r`$.
So the upper density of the $`x`$ in (NP) for $`h=2^{G_r+r}`$ is at most $`2^{-r-4}`$ for large $`r`$; it is non-increasing in $`h`$, and (NP) follows. $`\square`$

There is no contradiction to Theorem 5.2. By part (a) the measures of the single sets $`𝔅(W_j)`$ must tend to 0, and this is compatible with unions $`F_l`$ that cover almost everything. So a.e. $`E`$ is outside of $`𝔅(W_j)`$ for infinitely many $`j`$, and part (b) concerns the *lower* density.

---------------------------------------------------------------------------------------------------

## 7. Numerical tests (evidence only, no part of a proof)

$`V=\lambda\mu^2`$, $`\lambda=1`$. The rate $`\frac1n\log R_E(n)`$ and the exponent $`L(E)`$, computed in independent ways; in brackets the standard error in the last digits:

| | $`E=0.5`$ | $`E=1.3`$ | $`E=-1.7`$ | $`E=2.6`$ |
|---|---|---|---|---|
| $`\frac1n\log R_E(n)`$, $`n=10^6`$ | 0.05867 | 0.01975 | 0.42821 | 0.10468 |
| $`\frac1n\log R_E(n)`$, $`n=10^7`$ | 0.05868 | 0.01980 | 0.42813 | 0.10465 |
| $`L(E)`$, 60 random Mirsky windows of length $`10^6`$ | 0.058679(4) | 0.019840(12) | 0.428132(12) | 0.104646(17) |
| $`L(E)`$, Thouless formula, from eigenvalue counts only | 0.05868 | 0.01980 | 0.42811 | 0.10466 |
| decay rate of the decaying solution (backward recursion), $`n=10^6`$ | 0.05867 | 0.01975 | 0.42821 | 0.10467 |

One window of length $`10^6`$ fluctuates by about $`10^{-4}`$, so the agreement at $`E=1.3`$ is within the expected range.

* *Grid:* 2000 energies over the spectrum, $`n=4\cdot10^6`$: $`|\frac1n\log R_E(n)-L(E)|`$ is at most $`1.7\cdot10^{-4}`$, $`2.5\cdot10^{-4}`$, $`2.4\cdot10^{-4}`$ for $`\lambda=0.3,1,3`$ ($`L`$ from one random window); medians $`1\cdot10^{-5}`$, $`3\cdot10^{-5}`$, $`3\cdot10^{-5}`$. No energy misbehaves.
* *Lemma 2.3:* exact values of $`d_{TV}(P_{N,n},\nu_n)`$ for $`N=10^3,\dots,10^7`$, $`n\le20`$ are below $`0.18\,n/\log N`$.
* *(Ch):* the identity for $`P_{N,n}(w)`$ was checked in exact arithmetic for $`(n,N)=(1,50),(2,97),(3,200),(4,300)`$, all $`w`$.
* *(E1), (E2), (\*):* true with a large margin for $`\mu^2,\mu,\ell`$, $`\lambda=1,3`$, $`N=3000`$, $`n=10,40,100`$.
* *Example 6.1:* $`\frac1N\log R_E(N)/L(E)`$ at $`N=2^{23},2^{24},2^{25},2^{26}`$: $`0.3333,0.6667,0.3334,0.6667`$ ($`E=0.5`$); $`0.3316,0.6653,0.3326,0.6663`$ ($`E=1.3`$).
* *Example 6.2:* $`\frac1n\log R_E(n)`$ at $`n=10^8`$: $`0.02933,\ 0.00994,\ 0.21408,\ 0.43048`$ against $`\frac12(L_0+L)=0.02934,\ 0.00992,\ 0.21407,\ 0.43054`$ at the four energies.
* *Liouville function:* the growth rates agree with those for independent signs (2000 energies, $`n=4\cdot10^6`$: differences at most $`2.0\cdot10^{-3}`$, which is the size of the random fluctuations). The share of windows of length $`h`$ with period $`q\le6`$ is close to $`2^{-h}`$ ($`h\le16`$, $`N=2^{25}`$).
* *Step A of 6.3:* the formula for the trace was checked for a $`U`$ of period 16, $`b=5,\dots,12`$ (rounding errors only); $`|𝔅(U)\cap𝔅(U_b)|`$ is between 1.168 and 1.172, the limit is 1.1713. $`𝔅(1_{2^bℤ})`$ has 61.8 per cent of the length of $`(-2,2)`$ for each $`b=4,\dots,11`$; the unions have 61.8, 79.1, 88.0, 92.6, 95.1, 96.6, 97.5, 98.1 per cent.

---------------------------------------------------------------------------------------------------

## 8. Sources, and what was not checked

*Opened, at the places cited:* version 1, Sections 1 to 5 (Lemmas 5 to 8a, 11, Proposition 10, proofs of Theorems 2 and 4); the paper, Lemma 4.1, remark (ii) at the end of Section 6, Section 9; the table of correspondence in lines 10–12 is right.
[B] arXiv:1012.5217v1 (23 Dec 2010), Theorem 1 and Proposition 1 (p. 1), Theorem 2 with (4.1) (p. 8). [D] arXiv:math-ph/0605054v1, pp. 2–3 with (4), Theorem 9. [MRT] arXiv:1503.05121v3 (1 Mar 2022), Theorem 1.3, p. 3. [SZ] printed version, Theorems 3.1, 3.2, 3.8, 4.1, 4.2.
All quotations in Sections 1, 2, 5 agree with these sources, and the hypotheses hold where they are used.

*Not opened:* Kotani's paper [K] (quoted from [D], as the text says); Remling's paper (only as quoted in [B]).

*Not checked:* the proofs in Sections 3 and 4 (parts of the other auditors); I compared only their statements with Section 1.

*Programs* (in `checks/every-boundary-condition-1`): `growth.c`, `thouless.c`, `grid.c`, `extra.c`, `attack.c`, `attack2.c`, `exact_mirsky.py`, `checks.py`, `np_example.py`, `stepA.py`.
