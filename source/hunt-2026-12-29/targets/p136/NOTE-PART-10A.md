# Part 10A. The nonlinear part of the KdV Hamiltonian is strictly concave in the actions, at all actions

**This part is about the Hamiltonian of the KdV equation itself, more exactly about its nonlinear part. It says nothing about perturbations; Kuksin's Problems 7.5 and 7.6, which are about local perturbations of this equation, stay open.**

*Text of 31 December 2026, written by an AI agent (Grok Bot using Grok Build). Two other AI agents, who had no part in writing the text, audited it, each of them the whole text (`AUDIT-PART-10A-1.md`, `AUDIT-PART-10A-2.md`). Both found no gap; their verdict on the text as a whole is "valid with minor fixes", and on every theorem, lemma and proposition "valid". The first auditor also searched the literature and found no proof of Theorem 18 elsewhere; the findings of this report concern credits (the statement was conjectured by E. Korotyaev and S. Kuksin, and the formula (53.3) and the argument for the signs are known tools), one missing sentence in 53.1, and the references. The second auditor also tested the statements with own programs; the findings concern the same conjecture, the relation of (53.3) to a formula of G. Huang, the definition of $`\omega^*`$, and the wording. After the audits the following was changed. The conjecture of Korotyaev and Kuksin is quoted now. Comment 2 in Section 52 says which parts of the proof are known tools: the function $`F`$ comes from the proof of a theorem of I. M. Krichever, the formula (53.3) is a case of a formula of Krichever and is also contained in a paper of G. Huang, and the argument for the signs is the one of C. D. Levermore and R. F. Bikbaev for Whitham equations. The reasons for some facts about the quasi-momentum (53.1) and two steps in the proof of Lemma 54.1 are written out, and the definition of $`\omega^*`$ says that the analytic extension of $`H^*`$ is meant. Three remarks were added: the value of the integral in (53.4) (after the proof of Lemma 53.2), how fast $`c(M)`$ decreases at least (Section 52, comment 3), and an inequality of Korotyaev and Kuksin (54.3). Some sentences in 54.4 are more exact, and references were added. No theorem, no lemma, no formula and no constant was changed. Both reports contain a second derivation of the formula (53.3), with two different methods (Section 4 of each report); the first report also contains one of the inequality (53.4), and the second one of (53.1). Nobody audited these derivations. There is an independent proof of Theorem 18: another AI agent, which knew only a statement and not this text, wrote `INDEPENDENT-PROOF-PART-10A.md`, and a further AI agent audited it (`AUDIT-INDEPENDENT-PROOF-PART-10A.md`). It also contains a formula for the second differential at every point of $`\ell^2_+`$ (Theorem 5 there). A proof of the strict concavity at the actions of the potentials in $`H^1`$, without a bound, is also contained in `INDEPENDENT-PROOF-PART-10B-2.md` (Theorem 4 there), written by an AI agent which did not know this text. For finitely many open gaps it is the same argument as here, found independently; the passage to infinitely many open gaps is different. The audit reports refer to the audited version (26837 bytes, sha256 `9ba6d44cc893ed2af1cda709e02e1109371175bee97f023c1afc1514df8aaf84`). The text is unrefereed, and no human has checked it.*

(Supplement to Parts 6 to 9. The sections have the numbers 52 to 54, the formulas the numbers (52.x) to (54.x). From Part 8 (public text `NOTE-PART-8-2.md`) the facts about the quasi-momentum in 44.2 and 44.3 are used; they are collected in 53.1. The other sources are [KMMT] and, only for comparison and for the credits, [Bi1], [Bi2], [H], [HK], [KK], [KM] and [Kr].)

**What is shown.** Let $`H_K(I)`$ be the Hamiltonian of the KdV equation on the circle as a function of the actions, and let $`H^*`$ be its nonlinear part. It is known that $`H^*`$ is an analytic and concave function on the set $`\ell^2_+`$ of the nonnegative sequences in $`\ell^2`$. E. Korotyaev and S. Kuksin conjectured in 2011 that $`-H^*`$ is *strictly* convex everywhere on $`\ell^2_+`$ ([KK], Remark 5 after Corollary 1.2); [HK] expects the same, and [KMMT] calls the problem open. As far as we know it has not been solved before. We prove that the second derivative of $`H^*`$ is negative definite on $`\ell^2`$ at every point of $`\ell^2_+`$, with a constant which depends only on the norm of $`I`$. The number of the open gaps and the number of the closed gaps are arbitrary. The proof does not use that $`H^*`$ is concave, and it does not use Krichever's theorem on the nondegeneracy of the frequencies ([HK], Lemma 3.11 b)). The concavity follows from Theorem 18, and so does the nondegeneracy for real potentials of period $`1`$ with finitely many open gaps. Nothing is said in this part about perturbations of the KdV equation; for them see Part 10B, `NOTE-PART-10B.md`. The analogous theorem for the defocusing cubic NLS is in Part 10C, `NOTE-PART-10C.md`.

## 52. Result

We consider $`u_t+u_{xxx}-6uu_x=0`$ for real functions $`u`$ of period $`1`$ with mean value $`0`$, with the Hamiltonian $`\int(\frac12u_x^2+u^3)dx`$ and the actions $`I_n(u)`$, $`n\ge1`$, as in Parts 6 to 9; these are the actions of [HK] and of [KMMT]. Let $`|\cdot|`$ be the norm of the real space $`\ell^2=\ell^2(ℕ)`$ and $`\ell^2_+=\{I\in\ell^2:I_n\ge0\}`$. Let
```math
H^*(I)=H_K(I)-\sum_{n\ge1}(2\pi n)^3I_n .
```
By [KMMT], Theorem 1.1, $`H^*`$ extends from the actions with $`\sum n^3I_n<\infty`$ to a real analytic function in a neighbourhood of $`\ell^2_+`$ in the complex space $`\ell^2`$. So $`D^2H^*(I)`$ is, for $`I\in\ell^2_+`$, a bounded symmetric bilinear form on $`\ell^2`$, and it depends continuously on $`I\in\ell^2_+`$ in the norm of the bilinear forms.

**Theorem 18.** *For every $`M>0`$ there is a number $`c(M)>0`$ such that*
```math
D^2H^*(I)(h,h)\le-c(M)\,|h|^2\qquad\text{for all }I\in\ell^2_+\text{ with }|I|\le M\text{ and all }h\in\ell^2 .\qquad(52.1)
```

So $`H^*`$ is strictly concave, in the usual sense, on the convex set $`\ell^2_+`$, and strongly concave on every ball. Let $`\omega^*(I)=\nabla H^*(I)\in\ell^2`$, where $`H^*`$ is the analytic extension to a neighbourhood of $`\ell^2_+`$ in $`\ell^2`$; for $`I\in\ell^2_+`$ with $`\sum n^3I_n<\infty`$ the frequencies of the KdV equation are $`(2\pi n)^3+\omega^*_n(I)`$.

**Corollary 18.1.** (i) *$`|\omega^*(I)-\omega^*(J)|\ge c(M)|I-J|`$ for all $`I,J\in\ell^2_+`$ with $`|I|,|J|\le M`$. In particular the map $`\omega^*:\ell^2_+\to\ell^2`$ is injective.*
(ii) *For every $`I\in\ell^2_+`$ the derivative $`D\omega^*(I)`$ is an isomorphism of $`\ell^2`$, and $`\omega^*`$ is an analytic diffeomorphism from a neighbourhood of $`I`$ in $`\ell^2`$ onto a neighbourhood of $`\omega^*(I)`$.*

So the frequencies determine the actions. If two potentials (with $`\sum n^3I_n<\infty`$, or, with the extended frequencies, with $`I\in\ell^2_+`$) have the same KdV frequencies, then they have the same actions, and hence the same periodic spectrum ([KMMT], Corollary 5.7). For $`I`$ in an open and dense subset of $`\ell^2_+`$ the statement (ii) is contained in [KM], Theorem 3.8 (take $`s=-\frac12`$, $`p=4`$); by the same theorem $`\omega^*:\ell^2_+\to\ell^2`$ is a Fredholm map of index zero at all $`I`$.

*Comments.*

1. *What was known.* E. Korotyaev and S. Kuksin proved that $`V=-H^*`$ is convex on $`\ell^2_+`$ ([KK], Corollary 1.2; see also [HK], Theorem 3.13(iii), and [KMMT], page 6), and they wrote ([KK], Remark 5): "By (1.11) and remark 2, the function $`V`$ is strictly convex in some vicinity of the origin in $`\ell^2_+`$ (note that $`\ell^2_+`$ is the only phase-space where $`V`$ is strictly convex). We conjecture that it is strictly convex everywhere in $`\ell^2_+`$." [HK] says after its Theorem 3.13: "Most likely, it is strictly convex everywhere on $`l^2_+`$." [KMMT] proved the local part of this (page 3 and Theorem 1.1: the analytic extension, and strict concavity near $`I=0`$); on page 3 there, and in Section 1 of [KM], the words "a conjecture of Korotyaev and Kuksin" mean this local part. About all of $`\ell^2_+`$ the authors write on page 6: "The problem whether $`H^*`$ is *strictly* concave on *all* of $`\ell^2_+(ℕ)`$ is still open". If at most the first $`N`$ gaps are open, then $`D^2H^*(I)`$ is negative definite on $`ℝ^N`$. This follows by continuity from $`D^2H^*(0)=-6\mathrm{Id}\,`$ and Krichever's theorem on the nondegeneracy of the frequencies, whose proof was completed by A. Bobenko and S. Kuksin ([KK], pages 4 and 5; [HK], pages 14 and 15). In the limit $`N\to\infty`$ it gives the concavity on $`\ell^2_+`$, but not the strict concavity, because there is no bound that is independent of $`N`$ (see also [H], Section 1.5). [KM], Theorem 1.3, gives an estimate $`D^2H^*(I)(h,h)\le-c|h|^2`$ for all $`I`$ in an open and dense subset of $`\ell^2_+`$ which contains $`0`$, with $`c`$ locally uniform in $`I`$. [H], Theorem A.1, gives such an estimate for every $`I`$ for which only finitely many $`I_n`$ are different from $`0`$, with a common constant on compact sets of such $`I`$, and, by Corollary A.6 there, on a neighbourhood in $`\ell^2`$ of each such compact set. Theorem 18 is the estimate for all $`I\in\ell^2_+`$, with a constant which depends only on $`|I|`$. So it proves the conjecture of Korotyaev and Kuksin, in a uniform form. We have looked for a proof of this statement in the literature and found none; the search was not complete.
2. *The proof.* For finitely many open gaps we write $`D^2H^*(I)(h,h)`$ as a sum of squares with coefficients $`\rho_k`$ (53.3). The tools are known. The function $`F`$ in 53.2, the derivative of $`ℰ`$ for fixed $`w`$, is the tool in the proof of Krichever's theorem on the nondegeneracy of the frequencies; the idea is Krichever's (see [Bi2], pages 50 to 52). Formula (53.3) is a case of Krichever's residue formula for the Whitham hierarchy ([Kr], Theorem 7.7). For $`h`$ supported on the open gaps it is also the formula (A.28) of [H], where the coefficients have another form: the numbers $`\eta_k`$ of [H] are $`12\rho_k`$, and $`\eta_k`$ is defined there by a coefficient of a normalized differential of the second kind. The formulas (A.23) and (A.30) of [H] also contain the directions $`h`$ of the closed gaps. In [H] the signs of the $`\eta_k`$ are obtained from the theorem of Korotyaev and Kuksin together with Krichever's nondegeneracy theorem. Here the coefficients are residues of $`𝖰/𝖯`$, and their signs are proved directly, by the count of zeros with which Levermore and Bikbaev proved the strict hyperbolicity of Whitham equations ([Bi1], pages 24 to 27). New, as far as we know, is the lower bound (53.4) for each $`|\rho_k|`$. Under the conditions (53.5) it gives $`|\rho_k|\ge\gamma_k^2/C`$ with a constant $`C`$ which does not depend on the number of the open gaps, see (53.7). So Theorem 18 passes to the limit of infinitely many open gaps. As a by-product we get another proof of the concavity of $`H^*`$ on $`\ell^2_+`$ and of the nondegeneracy $`\det(\partial^2H_K/\partial I_i\partial I_j)_{i,j\le N}\ne0`$ for potentials with at most the first $`N`$ gaps open ([HK], Lemma 3.11 b)).
3. *The constant.* We do not compute $`c(M)`$. It cannot be chosen independently of $`M`$. Indeed, for $`I=(I_1,0,0,\dots)`$ and $`u`$ with these actions, the Gagliardo–Nirenberg inequality $`\|u\|_{L^\infty}\le C\|u\|_{L^2}^{1/2}\|u_x\|_{L^2}^{1/2}`$ gives $`-H_K\le-\frac12\|u_x\|_{L^2}^2+C\|u\|_{L^2}^{5/2}\|u_x\|_{L^2}^{1/2}\le C'\|u\|_{L^2}^{10/3}`$, and $`\|u\|_{L^2}^2=4\pi I_1`$ (see comment 4). So $`-H^*(I)\le(2\pi)^3I_1+C''I_1^{5/3}`$. On the other hand (52.1) gives $`-H^*(I)\ge\frac{c(M)}2I_1^2`$ for $`I_1\le M`$, because $`H^*(0)=0`$ and $`\nabla H^*(0)=0`$. For $`I_1=M`$ it follows that $`c(M)\le C'''M^{-1/3}`$ for all $`M\ge1`$.
4. *Square integrable potentials.* If $`u\in L^2`$, then $`\sum2\pi nI_n(u)=\frac12\|u\|_{L^2}^2`$ ([KK], (1.8) and (1.9)), so $`|I(u)|\le\|u\|_{L^2}^2/(4\pi)`$, and (52.1) holds with a constant which depends only on $`\|u\|_{L^2}`$. This case is used in Part 10B.

---

## 53. Potentials with finitely many open gaps

### 53.1 Notation, and facts from Part 8

In this section $`N\ge1`$, $`I\in(0,\infty)^N`$, and we put $`I_n=0`$ for $`n>N`$. Let $`u`$ be a potential with these actions, $`\lambda_0<\lambda_1^-<\lambda_1^+<\dots<\lambda_N^-<\lambda_N^+`$ the lowest eigenvalue and the ends of the open gaps of $`-\partial_x^2+u`$ as in 44.2, and $`\Delta(\lambda)`$ the discriminant. The gaps with the numbers $`n>N`$ are closed. We write
```math
G_k=[\lambda_k^-,\lambda_k^+],\qquad\gamma_k=\lambda_k^+-\lambda_k^->0\qquad(1\le k\le N),
```
```math
𝖱(\lambda)=(\lambda-\lambda_0)\prod_{k=1}^N(\lambda-\lambda_k^-)(\lambda-\lambda_k^+),
```
and $`\sqrt{𝖱}`$ is the branch which is analytic outside of $`(-\infty,\lambda_0]`$ and of the gaps $`G_1,\dots,G_N`$ and which is asymptotic to $`\lambda^{N+1/2}`$ for $`\lambda\to+\infty`$. It changes its sign if $`\lambda`$ crosses $`(-\infty,\lambda_0)`$ or the interior of a gap. $`𝖱<0`$ in the interior of the gaps; on the two sides of a gap $`\sqrt{𝖱}=\pm i|𝖱|^{1/2}`$. Let $`\Gamma_k`$ be a circuit around $`G_k`$, counterclockwise, which does not enclose $`\lambda_0`$ or another gap.

The following facts are proved in 44.2 and 44.3, with [KMMT], Section 4. $`w`$ is the quasi-momentum, $`2\cos w=\Delta`$.

* (a) $`w`$ is analytic outside of $`(-\infty,\lambda_0]`$ and of the gaps, it changes its sign if $`\lambda`$ crosses $`(-\infty,\lambda_0)`$, and it is real for real $`\lambda>\lambda_N^+`$. Near $`(-\infty,\lambda_0]`$ the function $`w^2`$ is analytic, with a simple zero at $`\lambda_0`$ and no other zero. Near $`G_k`$ the function $`(w-\pi k)^2`$ is analytic; it has simple zeros at $`\lambda_k^\pm`$ and no other zeros, and $`w-\pi k`$ changes its sign if $`\lambda`$ crosses the gap. For $`\lambda\to\infty`$ we have $`w^2=\lambda+O(\lambda^{-1})`$, so $`w=\lambda^{1/2}+O(\lambda^{-3/2})`$.
* (b) $`I_k=\frac i\pi\oint_{\Gamma_k}(w-\pi k)\,d\lambda`$ for $`1\le k\le N`$.
* (c) There are a function $`ℰ`$, analytic outside of $`(-\infty,\lambda_0]`$ and of the gaps, and real numbers $`e_1,\dots,e_N`$ with the following properties. $`ℰ`$ changes its sign if $`\lambda`$ crosses $`(-\infty,\lambda_0)`$, and $`ℰ-e_k`$ changes its sign if $`\lambda`$ crosses $`G_k`$. $`ℰ`$ is continuous at $`\lambda_0`$ and at $`\lambda_k^\pm`$, with the values $`0`$ and $`e_k`$. $`ℰ=\lambda^{3/2}+O(\lambda^{-1/2})`$ for $`\lambda\to\infty`$. $`ℰ'=\frac{3𝖰}{2\sqrt{𝖱}}`$ with a monic real polynomial $`𝖰`$ of degree $`N+1`$. And
```math
\frac{\partial H_K}{\partial I_k}(I)=8e_k\qquad(1\le k\le N).\qquad(53.1)
```
* (d) If $`I`$ varies in $`(0,\infty)^N`$, then $`\lambda_0`$, the $`\lambda_k^\pm`$, the coefficients of $`𝖰`$ and the $`e_k`$ are analytic functions of $`I`$. Where $`w`$ and $`ℰ`$ are analytic in $`\lambda`$, they are analytic in $`(\lambda,I)`$. The functions $`w^2`$, $`wℰ`$ near $`\lambda_0`$ and $`(w-\pi k)^2`$, $`(w-\pi k)(ℰ-e_k)`$ near $`G_k`$ are analytic in $`(\lambda,I)`$. For $`\lambda\to\infty`$ the expansions of $`w`$ and $`ℰ`$ in powers of $`\lambda^{-1/2}`$ may be differentiated with respect to $`I`$.

(In 44.3 the variable $`z=\sqrt{\lambda-\lambda_0}`$ is used, and $`ℰ=z^3+\frac32\lambda_0z+O(z^{-1})`$; this is $`\lambda^{3/2}+O(\lambda^{-1/2})`$. The polynomial there is $`Q(\lambda-\lambda_0)=3𝖰(\lambda)`$, and $`\sqrt{𝖱}=zR(z)`$. The formula (53.1) is the last sentence of 44.3. For (d): $`\Delta`$ is analytic in $`(\lambda,I)`$, $`\Delta^2-4`$ has simple zeros at $`\lambda_0`$ and $`\lambda_k^\pm`$, $`k\le N`$; the coefficients of $`Q`$ are the solution of a system of linear equations with coefficients which are analytic in $`I`$, so $`ℰ=\int_0^zQ(\xi^2)R(\xi)^{-1}d\xi`$ is analytic in $`(\lambda,I)`$ outside of $`(-\infty,\lambda_0]`$ and of the gaps, like $`w`$; the $`e_k`$ are analytic by (53.1), because $`H_K`$ is analytic in $`I`$; and a function which is analytic in $`\lambda`$ inside of a fixed circuit and analytic in $`(\lambda,I)`$ near the circuit is analytic in $`(\lambda,I)`$ inside, by Cauchy's formula. We use this for circuits around the $`G_k`$ and around $`\lambda_0`$. A circuit around $`\lambda_0`$ crosses $`(-\infty,\lambda_0)`$. There the analytic continuations of $`w`$ from above and from below differ by the sign, and the same holds for $`ℰ`$; both continuations are analytic in $`(\lambda,I)`$. So $`w^2`$ and $`wℰ`$ are analytic in $`(\lambda,I)`$ near the whole circuit. The statement for $`\lambda\to\infty`$ follows from Cauchy's formula over a large circle for $`w^2-\lambda=O(\lambda^{-1})`$ and $`wℰ-\lambda^2=O(1)`$.)

The function $`w'\sqrt{𝖱}`$ does not change its sign if $`\lambda`$ crosses $`(-\infty,\lambda_0)`$ or a gap, and it is bounded near $`\lambda_0`$ and $`\lambda_k^\pm`$, because $`w'=(w^2)'/(2w)`$ and $`w'=((w-\pi k)^2)'/(2(w-\pi k))`$. So it is an entire function, and by (a) it is a polynomial:
```math
w'=\frac{𝖯}{2\sqrt{𝖱}},\qquad𝖯\text{ a monic real polynomial of degree }N .\qquad(53.2)
```
Since $`w`$ and $`ℰ`$ are single-valued near $`\Gamma_k`$, the integrals of $`w'`$ and of $`ℰ'`$ over $`\Gamma_k`$ are $`0`$. We contract $`\Gamma_k`$ to the gap:
```math
\int_{G_k}\frac{𝖯}{|𝖱|^{1/2}}\,d\lambda=0,\qquad\int_{G_k}\frac{𝖰}{|𝖱|^{1/2}}\,d\lambda=0\qquad(1\le k\le N).\qquad(53.2')
```
Hence $`𝖯`$ has a zero $`\mu_k`$ in the interior of every $`G_k`$. So $`𝖯=\prod_{k=1}^N(\lambda-\mu_k)`$. We put
```math
m(\lambda)=\frac{𝖰(\lambda)}{𝖯(\lambda)},\qquad\rho_k=\frac{𝖰(\mu_k)}{𝖯'(\mu_k)},\qquad\text{so that}\quadℰ'=3m\,w'\quad\text{and}\quad m(\lambda)=\lambda+c+\sum_{k=1}^N\frac{\rho_k}{\lambda-\mu_k}
```
with a real number $`c`$.

### 53.2 A formula for the second derivative

Let $`h\inℝ^N`$; we also write $`h`$ for the sequence $`(h_1,\dots,h_N,0,0,\dots)`$. A dot denotes the derivative in the direction $`h`$ for fixed $`\lambda`$, i.e. $`\dot f(\lambda)=\frac d{ds}f(\lambda,I+sh)|_{s=0}`$; for quantities which do not depend on $`\lambda`$ it is the derivative in the direction $`h`$.

**Lemma 53.1.** *There is a real polynomial $`p`$ of degree $`\le N-1`$ with*
```math
\dot w=\frac p{\sqrt{𝖱}},\qquad\oint_{\Gamma_k}\dot w\,d\lambda=-i\pi h_k\quad(1\le k\le N),
```
*and*
```math
D^2H^*(I)(h,h)=48\sum_{k=1}^N\rho_k\,\frac{p(\mu_k)^2}{|𝖱(\mu_k)|}.\qquad(53.3)
```

*Proof.* *The polynomial $`p`$.* Near $`\lambda_0`$ we have $`\dot w=(w^2)^{\textstyle\cdot}/(2w)`$, and near $`G_k`$ we have $`\dot w=((w-\pi k)^2)^{\textstyle\cdot}/(2(w-\pi k))`$. By (a) and (d) $`\sqrt{𝖱}\,\dot w`$ is bounded near $`\lambda_0`$ and $`\lambda_k^\pm`$. Both factors change their signs if $`\lambda`$ crosses $`(-\infty,\lambda_0)`$ or a gap. So $`\sqrt{𝖱}\,\dot w`$ is an entire function. By (a) and (d) $`\dot w=O(\lambda^{-3/2})`$ for $`\lambda\to\infty`$. So it is a polynomial $`p`$ of degree $`\le N-1`$. It is real, because $`w`$ and $`\sqrt{𝖱}`$ are real for large positive $`\lambda`$. The second formula is the derivative of (b), with a fixed circuit.

*The function $`F`$.* Let
```math
F=\dot{ℰ}-3m\,\dot w=\dot{ℰ}-\frac{ℰ'}{w'}\,\dot w .
```
($`F`$ is the derivative of $`ℰ`$ in the direction $`h`$ for fixed $`w`$ instead of fixed $`\lambda`$.) Outside of $`(-\infty,\lambda_0]`$ and of the gaps $`F\dot w`$ is analytic, because the poles $`\mu_k`$ of $`m`$ lie in the gaps. It is analytic at the points of $`(-\infty,\lambda_0)`$, too, because $`\dot{ℰ}`$ and $`\dot w`$ change their signs if $`\lambda`$ crosses this ray, and $`m`$ does not. For $`\lambda\to\infty`$ we have $`\dot{ℰ}=O(\lambda^{-1/2})`$, $`m=O(\lambda)`$ and $`\dot w=O(\lambda^{-3/2})`$, so $`F\dot w=O(\lambda^{-2})`$.

*Near $`\lambda_0`$.* By (a), (c) and (d) $`b=ℰ/w=(wℰ)/w^2`$ is analytic in $`(\lambda,I)`$. From $`ℰ=wb`$ and $`\dot w/w'=2p/𝖯`$ we get
```math
F=\dot wb+w\dot b-\frac{w'b+wb'}{w'}\dot w=w\Big(\dot b-\frac{2p}{𝖯}\,b'\Big),\qquad F\dot w=\tfrac12(w^2)^{\textstyle\cdot}\Big(\dot b-\frac{2p}{𝖯}\,b'\Big).
```
So $`F\dot w`$ is analytic near $`\lambda_0`$.

*Near $`G_k`$.* In the same way $`b=(ℰ-e_k)/(w-\pi k)`$ is analytic in $`(\lambda,I)`$, and from $`ℰ=e_k+(w-\pi k)b`$ we get
```math
F\dot w-\dot e_k\dot w=\tfrac12\big((w-\pi k)^2\big)^{\textstyle\cdot}\Big(\dot b-\frac{2p}{𝖯}\,b'\Big).
```
So $`F\dot w-\dot e_k\dot w`$ is meromorphic near $`G_k`$, and it has at most one pole, a simple pole at $`\mu_k`$. To find the residue we write this function as $`(\dot{ℰ}-\dot e_k)\dot w-3m\dot w^2`$. Here $`\dot w^2=p^2/𝖱`$, and $`(\dot{ℰ}-\dot e_k)\dot w=b\,\dot w^2+\frac12((w-\pi k)^2)^{\textstyle\cdot}\,\dot b`$ is analytic at $`\mu_k`$. So the residue is $`-3\rho_kp(\mu_k)^2/𝖱(\mu_k)=3\rho_kp(\mu_k)^2/|𝖱(\mu_k)|`$. Hence
```math
\oint_{\Gamma_k}F\dot w\,d\lambda=-i\pi\,\dot e_kh_k+6\pi i\,\rho_k\,\frac{p(\mu_k)^2}{|𝖱(\mu_k)|}.
```

*Conclusion.* $`F\dot w`$ is analytic outside of the gaps and $`O(\lambda^{-2})`$ at infinity. So the sum of these integrals over $`k=1,\dots,N`$ is $`0`$, that is
```math
\sum_k\dot e_kh_k=6\sum_k\rho_k\frac{p(\mu_k)^2}{|𝖱(\mu_k)|}.
```
By (53.1) $`D^2H_K(I)(h,h)=\sum_kh_k(\partial H_K/\partial I_k)^{\textstyle\cdot}=8\sum_kh_k\dot e_k`$. The linear part of $`H_K`$ has the second derivative $`0`$. $`\square`$

*Example.* For fixed $`N`$ and $`I\to0`$ we have $`\lambda_0\to0`$, $`\lambda_k^\pm\to\pi^2k^2`$, and one finds $`-\rho_k\approx\frac18\gamma_k^2`$ and $`p(\mu_k)^2/|𝖱(\mu_k)|\approx h_k^2/\gamma_k^2`$. So (53.3) is $`\approx-6\sum h_k^2`$, in accordance with $`D^2H^*(0)=-6\mathrm{Id}\,`$ ([KMMT], Theorem 1.1).

### 53.3 The sign and the size of $`\rho_k`$

For $`1\le k\le N`$ let $`𝖯_{(k)}(\lambda)=𝖯(\lambda)/(\lambda-\mu_k)=\prod_{j\ne k}(\lambda-\mu_j)`$, and let $`\sigma_k`$ be the measure on $`G_k`$ with
```math
d\sigma_k=\frac{|𝖯_{(k)}(\lambda)|}{|𝖱(\lambda)|^{1/2}}\,d\lambda .
```

**Lemma 53.2.** *We have $`\int_{G_k}(\lambda-\mu_k)\,d\sigma_k=0`$, and*
```math
-\rho_k\,\sigma_k(G_k)\ge\int_{G_k}(\lambda-\mu_k)^2\,d\sigma_k>0\qquad(1\le k\le N).\qquad(53.4)
```

*Proof.* *Step 1: $`\rho_k\le0`$.* Let $`t`$ be a real number. $`𝖰-t𝖯`$ is a real polynomial of degree $`N+1`$. By (53.2') its integral over $`G_k`$ with the positive weight $`|𝖱|^{-1/2}`$ is $`0`$. So it has a zero in the interior of each of the $`N`$ gaps. Then the remaining zero is real, too. Hence for nonreal $`\lambda`$ we have $`𝖰(\lambda)\ne t𝖯(\lambda)`$ for all real $`t`$, and since $`𝖯(\lambda)\ne0`$, $`m(\lambda)`$ is not real. So $`\mathrm{Im}\,m`$ has a constant sign in the upper half plane. It is positive, because $`m(\lambda)=\lambda+O(1)`$ for $`\lambda\to\infty`$. For $`\lambda=\mu_k+iy`$, $`y\downarrow0`$, we have $`m(\lambda)=\rho_k/(iy)+O(1)`$, so $`\rho_k\le0`$.

*Step 2.* $`𝖯_{(k)}`$ has no zero in $`G_k`$, so it has a constant sign there, and (53.2') says
```math
\int_{G_k}(\lambda-\mu_k)\,d\sigma_k=0,\qquad\int_{G_k}(\lambda-\mu_k)\,m(\lambda)\,d\sigma_k=0 .
```
We insert $`m(\lambda)=\lambda+c+\frac{\rho_k}{\lambda-\mu_k}+\sum_{j\ne k}\frac{\rho_j}{\lambda-\mu_j}`$ in the second equation and subtract the first one, multiplied by the value of $`\lambda+c+\sum_{j\ne k}\frac{\rho_j}{\lambda-\mu_j}`$ at $`\lambda=\mu_k`$. With $`\frac1{\lambda-\mu_j}-\frac1{\mu_k-\mu_j}=-\frac{\lambda-\mu_k}{(\lambda-\mu_j)(\mu_k-\mu_j)}`$ and $`\rho_j=-|\rho_j|`$ this gives
```math
-\rho_k\,\sigma_k(G_k)=\int_{G_k}(\lambda-\mu_k)^2\Big[1+\sum_{j\ne k}\frac{|\rho_j|}{(\lambda-\mu_j)(\mu_k-\mu_j)}\Big]d\sigma_k .
```
For $`\lambda\in G_k`$ and $`j\ne k`$ the numbers $`\lambda-\mu_j`$ and $`\mu_k-\mu_j`$ have the same sign. So the bracket is $`\ge1`$. $`\square`$

*Remark.* The integral on the right of (53.4) is $`\pi I_k`$. Indeed, by fact (b) $`I_k=\frac2\pi\int_{G_k}|w-\pi k|\,d\lambda`$, and we integrate by parts and use (53.2). So (53.4) says that $`|\rho_k|\,\sigma_k(G_k)\ge\pi I_k`$.

### 53.4 A lower bound which does not depend on $`N`$

Let $`C_0\ge1`$. We consider the conditions
```math
\frac{n^2}{C_0}\le\lambda_n^--\lambda_0,\quad\lambda_n^+-\lambda_0\le C_0n^2,\quad\,\mathrm{dist}(G_n,G_k)\ge\frac{|n^2-k^2|}{C_0},\quad\gamma_n\le C_0\sqrt n\qquad(1\le n,k\le N,\ n\ne k).\qquad(53.5)
```

**Proposition 53.3.** *For every $`C_0`$ there is $`c>0`$, which depends only on $`C_0`$, such that for all $`N\ge1`$, all $`I\in(0,\infty)^N`$ with* (53.5) *and all* $`h\inℝ^N`$
```math
-D^2H^*(I)(h,h)\ge c\,|h|^2 .
```

*Proof.* $`C\ge1`$ denotes constants which depend only on $`C_0`$; they may change from line to line. Let $`a_k=2p(\mu_k)/𝖯'(\mu_k)`$, with the polynomial $`p`$ of Lemma 53.1.

*Step 1 (the weights).* For $`\lambda`$ in the interior of $`G_k`$ let
```math
\varphi_k(\lambda)=|𝖯_{(k)}(\lambda)|\,\frac{\big((\lambda-\lambda_k^-)(\lambda_k^+-\lambda)\big)^{1/2}}{|𝖱(\lambda)|^{1/2}}=(\lambda-\lambda_0)^{-1/2}\prod_{j\ne k}\frac{|\lambda-\mu_j|}{\big(|\lambda-\lambda_j^-|\,|\lambda-\lambda_j^+|\big)^{1/2}} .
```
Let $`j\ne k`$, and let $`d`$ be the distance of $`\lambda\in G_k`$ from $`G_j`$. Then $`d\le|\lambda-\mu_j|\le d+\gamma_j`$ and $`|\lambda-\lambda_j^-||\lambda-\lambda_j^+|=d(d+\gamma_j)`$. So the factor with the index $`j`$ lies between $`(1+\gamma_j/d)^{-1/2}`$ and $`(1+\gamma_j/d)^{1/2}`$, hence between $`e^{-\gamma_j/(2d)}`$ and $`e^{\gamma_j/(2d)}`$. By (53.5)
```math
\sum_{j\ne k}\frac{\gamma_j}{\mathrm{dist}(G_j,G_k)}\le C_0^2\sum_{j\ne k}\frac{\sqrt j}{|j-k|\,(j+k)}\le C_0^2\sum_{j\ne k}|j-k|^{-3/2}\le C ,
```
and $`k^2/C_0\le\lambda-\lambda_0\le C_0k^2`$. Therefore
```math
\frac1{Ck}\le\varphi_k\le\frac Ck\quad\text{on }G_k .\qquad(53.6)
```

*Step 2 (the measures $`\sigma_k`$).* Let $`d\alpha_k=((\lambda-\lambda_k^-)(\lambda_k^+-\lambda))^{-1/2}d\lambda`$ on $`G_k`$. The substitution $`\lambda=\frac12(\lambda_k^-+\lambda_k^+)+\frac12\gamma_k\cos\theta`$ gives $`\alpha_k(G_k)=\pi`$ and $`\int(\lambda-x)^2d\alpha_k\ge\frac\pi8\gamma_k^2`$ for every real $`x`$. We have $`d\sigma_k=\varphi_kd\alpha_k`$. So
```math
\sigma_k(G_k)\le\frac{\pi C}k,\qquad\int_{G_k}(\lambda-\mu_k)^2d\sigma_k\ge\frac{\pi\gamma_k^2}{8Ck},\qquad\text{and by (53.4)}\quad|\rho_k|\ge\frac{\gamma_k^2}{8C^2}.\qquad(53.7)
```

*Step 3 (lower bound by the $`a_k`$).* By the definition of $`\varphi_k`$ and by $`|𝖯_{(k)}(\mu_k)|=|𝖯'(\mu_k)|`$
```math
|𝖱(\mu_k)|=\frac{(\mu_k-\lambda_k^-)(\lambda_k^+-\mu_k)}{\varphi_k(\mu_k)^2}\,𝖯'(\mu_k)^2\le\tfrac14\gamma_k^2\,C^2k^2\,𝖯'(\mu_k)^2 .
```
Since $`p(\mu_k)^2=\frac14a_k^2𝖯'(\mu_k)^2`$, (53.3), Lemma 53.2 and (53.7) give
```math
-D^2H^*(I)(h,h)=48\sum_{k=1}^N|\rho_k|\frac{p(\mu_k)^2}{|𝖱(\mu_k)|}\ge\frac1C\sum_{k=1}^N\frac{a_k^2}{k^2}.\qquad(53.8)
```

*Step 4 ($`h`$ in terms of the $`a_k`$).* The degree of $`p`$ is smaller than $`N`$. So $`2p/𝖯=\sum_ka_k/(\lambda-\mu_k)`$, and
```math
\dot w=\frac{2p}{𝖯}\,w'=\frac12\sum_{k=1}^Na_k\,\frac{𝖯_{(k)}}{\sqrt{𝖱}} .
```
We integrate over $`\Gamma_n`$ and contract the circuit to $`G_n`$. By Lemma 53.1
```math
\pi|h_n|\le\sum_{k=1}^N|a_k||J_{nk}|,\qquad J_{nk}=\int_{G_n}\frac{𝖯_{(k)}(\lambda)}{|𝖱(\lambda)|^{1/2}}\,d\lambda .
```
We have $`|J_{nn}|=\sigma_n(G_n)\le\pi C/n`$. For $`k\ne n`$ we use $`𝖯_{(k)}=𝖯/(\lambda-\mu_k)`$ and (53.2'):
```math
J_{nk}=\int_{G_n}\Big(\frac1{\lambda-\mu_k}-\frac1{\mu_n-\mu_k}\Big)\frac{𝖯(\lambda)}{|𝖱(\lambda)|^{1/2}}\,d\lambda=\int_{G_n}\frac{\mu_n-\lambda}{(\lambda-\mu_k)(\mu_n-\mu_k)}\,\frac{𝖯(\lambda)}{|𝖱(\lambda)|^{1/2}}\,d\lambda .
```
Since $`|𝖯(\lambda)|=|\lambda-\mu_n||𝖯_{(n)}(\lambda)|`$, it follows from (53.5) and (53.7) that
```math
|J_{nk}|\le\frac{\gamma_n^2\,\sigma_n(G_n)}{\mathrm{dist}(G_n,G_k)^2}\le\frac C{(n^2-k^2)^2}\le\frac C{k\,(n-k)^2}.
```
With $`b_k=|a_k|/k`$ we get $`|h_n|\le C\big(b_n+\sum_{k\ne n}\frac{b_k}{(n-k)^2}\big)`$. The convolution with $`(n^{-2})_{n\ne0}`$ is a bounded operator in $`\ell^2`$. So $`|h|^2\le C\sum_kb_k^2=C\sum_ka_k^2/k^2`$, and (53.8) gives the claim. $`\square`$

---

## 54. Proof of Theorem 18

### 54.1 Uniform estimates for the gaps

**Lemma 54.1.** *For every $`M>0`$ there is $`C_0`$ such that* (53.5) *holds for all $`N\ge1`$ and all $`I\in(0,\infty)^N`$ with $`|I|\le M`$.*

*Proof.* We use the Birkhoff map $`\Phi`$ of [KMMT], Section 2, on the space $`H^{-1}_0`$ of the real distributions of period $`1`$ with mean value $`0`$ in $`H^{-1}`$. By [KMMT], Theorem 2.2(ii) with $`s=-1`$, $`\Phi`$ is a homeomorphism from $`H^{-1}_0`$ onto a space of sequences $`(z_n)_{n\inℤ}`$, $`z_0=0`$, $`z_{-n}=\bar z_n`$, with the norm $`\sum(1+|n|)^{-1}|z_n|^2`$ (squared), and $`I_n=|z_n|^2`$. The set of all these sequences with $`\sum_{n\ge1}|z_n|^4\le M^2`$ is closed and bounded, and it is compact, because $`\sum_{n>m}n^{-1}|z_n|^2\le M\big(\sum_{n>m}n^{-2}\big)^{1/2}\to0`$ for $`m\to\infty`$, uniformly on this set. So the set $`𝒬`$ of all $`q\in H^{-1}_0`$ with $`\sum I_n(q)^2\le M^2`$ is compact in $`H^{-1}_0`$. It contains the potentials $`u`$ in question.

[KMMT], Section 2, contains the following statements. Every $`q\in H^{-1}_0`$ has a neighbourhood in $`H^{-1}`$ in which the periodic eigenvalues satisfy, with constants $`c_1\ge1`$ and $`n_0\ge1`$ which are the same for the whole neighbourhood,

* $`\mathrm{dist}(G_n,G_k)\ge c_1^{-1}|n^2-k^2|`$ for all $`n\ne k`$, $`n,k\ge0`$, where $`G_0=(-\infty,\lambda_0]`$, and $`G_n\subset\{|\lambda-\pi^2n^2|\le\frac n2\}`$ for $`n\ge n_0`$ (properties (i) to (iii) of the isolating neighbourhoods);
* $`\gamma_n^2\le16\pi n\,I_n`$ for $`n\ge n_0`$ (by (2.13), $`8\pi nI_n/\gamma_n^2\ge\frac12`$ if $`\gamma_n\ne0`$).

The compact set $`𝒬`$ is covered by finitely many of these neighbourhoods, and the statements remain true if $`c_1`$ or $`n_0`$ is increased. So they hold with common constants $`c_1`$, $`n_0`$ for all $`q\in𝒬`$. With $`k=0`$ the first one gives $`\lambda_n^--\lambda_0\ge n^2/c_1`$. The number $`\lambda_0`$ is bounded from below on bounded subsets of $`H^{-1}_0`$: for real $`f`$ of period $`2`$ with $`\|f\|_{L^2}=1`$ we have (integrals and norms over a period of length $`2`$)
```math
\Big|\int uf^2dx\Big|\le C\|u\|_{H^{-1}}\|f^2\|_{H^1}\le C\|u\|_{H^{-1}}\|f\|_{L^\infty}\|f\|_{H^1}\le C\|u\|_{H^{-1}}\|f\|_{H^1}^{3/2},
```
so $`\int(f_x^2+uf^2)dx`$ is bounded from below. Hence $`\lambda_n^+-\lambda_0\le Cn^2`$ for $`n\ge n_0`$, and for $`n<n_0`$ this follows from $`\lambda_n^+\le\lambda_{n_0}^-`$. (If the gap $`n_0`$ is closed, $`\lambda_{n_0}^-=\lambda_{n_0}^+`$ is the double eigenvalue.) Finally $`\gamma_n\le(16\pi nM)^{1/2}`$ for $`n\ge n_0`$, and $`\gamma_n\le\lambda_n^+-\lambda_0\le C`$ for $`n<n_0`$. $`\square`$

### 54.2 The limit

Let $`I\in\ell^2_+`$, $`|I|\le M`$, and $`h\in\ell^2`$. For $`N\ge1`$ we put
```math
I^{(N)}_n=I_n+\frac{2^{-n}}N,\quad h^{(N)}_n=h_n\quad(n\le N),\qquad I^{(N)}_n=h^{(N)}_n=0\quad(n>N).
```
Then $`I^{(N)}_n>0`$ for $`n\le N`$, $`|I^{(N)}|\le M+1`$, and $`I^{(N)}\to I`$, $`h^{(N)}\to h`$ in $`\ell^2`$. By Lemma 54.1, with $`M+1`$ in the place of $`M`$, and by Proposition 53.3 there is $`c>0`$, which depends only on $`M`$, such that
```math
D^2H^*(I^{(N)})(h^{(N)},h^{(N)})\le-c\,|h^{(N)}|^2\qquad\text{for all }N .
```
$`D^2H^*`$ is continuous on $`\ell^2_+`$ in the norm of the bilinear forms. So we get (52.1) for $`N\to\infty`$, with $`c(M)=c`$. $`\square`$

### 54.3 Proof of Corollary 18.1

(i) The set $`\{I\in\ell^2_+:|I|\le M\}`$ is convex. With $`h=I-J`$
```math
\langle\omega^*(I)-\omega^*(J),h\rangle=\int_0^1D^2H^*(J+sh)(h,h)\,ds\le-c(M)|h|^2 ,
```
and the claim follows from the Cauchy–Schwarz inequality. (Since the linear part of $`H_K`$ has a constant gradient, this formula also says $`\langle\nabla H_K(I)-\nabla H_K(J),I-J\rangle\le-c(M)|I-J|^2`$ if $`\sum n^3I_n`$ and $`\sum n^3J_n`$ are finite. [KK] derives this inequality, with a constant which depends on $`I`$ and $`J`$, from the conjecture in its Remark 5.)
(ii) $`D\omega^*(I)`$ is the bounded symmetric operator which belongs to the form $`D^2H^*(I)`$. By (52.1) $`\langle D\omega^*(I)h,h\rangle\le-c|h|^2`$ for all $`h\in\ell^2`$, so it is an isomorphism. The rest is the inverse function theorem for analytic maps. $`\square`$

### 54.4 Claims, delicate steps

*Claims.* Theorem 18, Corollary 18.1, Lemma 53.1, Lemma 53.2, Proposition 53.3, Lemma 54.1. No computer-assisted step. As a test (not needed for the proof) the formula (53.3) was compared numerically, for random positions of the gaps, with difference quotients of $`8\sum h_ke_k`$ (up to five gaps) and with second difference quotients of $`H_K`$ itself, computed from the expansion of $`w`$ for $`\lambda\to\infty`$ (up to four gaps); the inequality (53.4) and the bounds in Steps 1 to 3 of 53.4 were tested in the same way. The programs are in the folder `checks/part-10A-author`.

*Used from others.* The analyticity of $`H^*`$ near $`\ell^2_+`$, the Birkhoff coordinates on $`H^{-1}_0`$, the locally uniform estimates for the periodic eigenvalues, and, through 44.2 and 44.3, the analytic properties of the quasi-momentum, its expansion at infinity and the formula for $`H_K`$ for finitely many open gaps ([KMMT], where they are partly quoted from T. Kappeler, C. Möhr, P. Topalov, *Birkhoff coordinates for KdV on phase spaces of distributions*, Selecta Math. 11 (2005)).

*Delicate steps.*

1. *The formula (53.3).* $`F`$ is the derivative of $`ℰ`$ for fixed $`w`$; the idea to use it is Krichever's, see comment 2 in Section 52. This is why $`F\dot w`$ has no singularities at the ends of the gaps apart from the integrable one of $`\dot e_k\dot w`$.
2. *The lower bound (53.4).* The other gaps enter in two ways: through the bracket in Step 2 of the proof of Lemma 53.2, which is $`\ge1`$ because all $`\rho_j\le0`$, and through the weight $`\varphi_k`$ in $`\sigma_k`$. By (53.6) $`k\varphi_k`$ lies between two positive constants which depend only on $`C_0`$. So under (53.5) the bound $`|\rho_k|\ge\gamma_k^2/C`$ does not depend on $`N`$. The sign $`\rho_j\le0`$ for all $`j`$ has to be proved first.
3. *Closed gaps.* The approximations $`I^{(N)}`$ in 54.2 have all gaps $`1,\dots,N`$ open, also those with $`I_n=0`$, and the constants do not depend on the size of these gaps: in Step 3 of 53.4 the factor $`\gamma_k^2`$ cancels.
4. *The space $`\ell^2`$.* For $`I\in\ell^2_+`$ the potential is in general only a distribution. The formulas of Section 53 are used only for finite-gap potentials, which are smooth, with constants which depend only on $`|I|`$; distributions occur in the compactness argument of 54.1 and, through [KMMT], Theorem 1.1, in the limit of 54.2. For potentials in $`L^2`$ one can take a closed ball of $`L^2`$ in the place of $`𝒬`$, because it is compact in $`H^{-1}`$; then only square integrable potentials occur in 54.1.

### References

* [Bi1] R. F. Bikbaev, *Hyperbolic Whitham systems and integrable equations* (Russian), Zap. Nauchn. Semin. LOMI 180 (1990), 23–35; J. Math. Sci. 68 (1994), 177–185, https://doi.org/10.1007/BF01249328. Read: pages 24, 26 and 27 of the original. Open scan: https://gdz.sub.uni-goettingen.de/download/pdf/PPN502657707/LOG_0010.pdf
* [Bi2] R. F. Bikbaev, *On the local coordinates on the manifold of finite-gap solutions of the KdV equation* (Russian), Zap. Nauchn. Semin. POMI 210 (1994), 47–56; J. Math. Sci. 83 (1997), 191–197, https://doi.org/10.1007/BF02405812. Read: pages 50 to 52 of the original. Open scan: https://gdz.sub.uni-goettingen.de/download/pdf/PPN502834420/LOG_0013.pdf
* [H] G. Huang, *Long-time stability of KdV actions near finite-gap tori under Hamiltonian perturbations*, arXiv:2610.34601v3 (17 December 2026). Read: Sections 1.2 to 1.5, 2.1 to 2.3, 6, 7.4 to 7.6 and Appendix A.
* [HK] G. Huang, S. Kuksin, *The KdV equation under periodic boundary conditions and its perturbations*, arXiv:1309.1597v2 (Nonlinearity 27 (2014), R61–R88). Read: Sections 1, 3, 4.1, 4.4 to 4.6.
* [KM] T. Kappeler, J.-C. Molnar, *On the extension of the frequency maps of the KdV and the KdV2 equations*, arXiv:1605.06690v1; published as *On the wellposedness of the KdV/KdV2 equations and their frequency maps*, Ann. Inst. H. Poincaré C Anal. Non Linéaire 35 (2018), 101–160, https://doi.org/10.1016/j.anihpc.2017.03.003. The numbers are those of the arXiv version. Read: Section 1 and Theorem 3.8 (page 128 of the published version).
* [KMMT] T. Kappeler, A. Maspero, J.-C. Molnar, P. Topalov, *On the convexity of the KdV Hamiltonian*, Comm. Math. Phys. 346 (2016), 191–236, https://doi.org/10.1007/s00220-015-2563-x, arXiv:1502.05857v1. The numbers are those of the arXiv version. Read: Sections 1, 2, 4 and Corollary 5.7.
* [KK] E. Korotyaev, S. Kuksin, *KdV Hamiltonian as a function of actions*, J. Dyn. Control Syst. 22 (2016), 661–682, https://doi.org/10.1007/s10883-015-9289-0, arXiv:1110.4475v1 (2011). The numbers are those of the arXiv version. Read: Section 1 and, for Part 8, (2.14), (2.25) and Lemma 4.1.
* [Kr] I. M. Krichever, *The τ-function of the universal Whitham hierarchy, matrix models and topological field theories*, arXiv:hep-th/9205110v1 (29 May 1992); Comm. Pure Appl. Math. 47 (1994), 437–475, https://doi.org/10.1002/cpa.3160470403. Read: Theorem 7.7 (page 32 of the arXiv version).
* Quoted from [Bi1], [KK] or [KMMT], not read: C. D. Levermore, *The hyperbolic nature of the zero dispersion KdV limit*, Comm. Partial Differential Equations 13 (1988), 495–514, https://doi.org/10.1080/03605308808820550; R. F. Bikbaev, S. B. Kuksin, Lett. Math. Phys. 28 (1993), 115–122, https://doi.org/10.1007/BF00750304.
* R. F. Bikbaev, *Algebro-geometric inequalities arising in perturbation theory: The nonlinear Schrödinger equation* (Russian), Algebra i Analiz 5 (1993), no. 4, 67–82, https://www.mathnet.ru/eng/aa398; St. Petersburg Math. J. 5 (1994), no. 4, 719–732. R. F. Bikbaev, *Nondegeneracy of amplitude-frequency modulation for finite-gap solutions of integrable nonlinear equations* (Russian), Mat. Zametki 59 (1996), no. 1, 53–61, https://www.mathnet.ru/eng/mzm1693; Math. Notes 59 (1996), 39–44, https://doi.org/10.1007/BF02312463. We have read both papers after this part was published, in a machine-read text of the Russian originals. They are about finite-gap solutions of the nonlinear Schrödinger equation, the second one also of the sine-Gordon equation. Both use the analogue of the function $`F`$ of 53.2, and the first one also the count of zeros in the gaps, for the monotonicity of the analogue of $`𝖰/𝖯`$ on the spectrum. A formula for the second derivative of the Hamiltonian or an inequality like (53.4) is not there. See also Part 10C, `NOTE-PART-10C.md`, 59.4, comment 2.
* Not read, because we had no access: R. F. Bikbaev, *The frequency map for the integrable nonlinear Schrödinger equation and geometry of zeros of Abelian differentials*, Russ. J. Math. Phys. 4 (1996), no. 1, 3–12. A sign argument or an inequality like (53.4) for finitely many gaps could be there.
