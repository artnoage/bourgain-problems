*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of Part 10A of the note (now `NOTE-PART-10A.md`), the whole text. Findings F1 to F5 and the optional remark after F5 are carried out in the published version, F1 together with finding 1 and F2 together with findings 3 and 4 of the second report. sha256 of the original report: 699bd74cabacb2cb7896f3cbb9e5587d7476fc059258060617df910ce9bab100.*

# Audit of NOTE-PART-10A.md (auditor 1: the whole text and the literature)

31 December 2026.

**Object.** `NOTE-PART-10A.md`, 26837 bytes, sha256 `9ba6d44cc893ed2af1cda709e02e1109371175bee97f023c1afc1514df8aaf84` (checked). I have not opened any other report on Part 10A.

## 1. Result

| Statement | Verdict |
|---|---|
| 53.1 (facts (a) to (d), (53.2), (53.2')) | VALID WITH MINOR FIXES (F4) |
| Lemma 53.1, formula (53.3) | VALID |
| Lemma 53.2, inequality (53.4) | VALID |
| Proposition 53.3 | VALID |
| Lemma 54.1 | VALID |
| Theorem 18 (with 54.2) | VALID |
| Corollary 18.1 (i), (ii) and the sentence after it | VALID |
| "What is shown", Comments 1 to 4, references | VALID WITH MINOR FIXES (F1, F2, F3, F5) |
| **The part as a whole** | **VALID WITH MINOR FIXES** |

I found no gap. Theorem 18 is proved, on the basis of the quoted results: [KMMT] (Theorem 1.1, Theorem 2.2(ii), (2.13), the isolating neighbourhoods) and Sections 44.2, 44.3 of Part 8. I found no proof of Theorem 18 elsewhere.

The fixes should be made before the text is published. The most important ones concern credits; a specialist would notice at once that they are missing:

* Theorem 18 is an explicit **conjecture of Korotyaev and Kuksin** (arXiv:1110.4475v1, Remark 5, page 5). The text does not say this (F1).
* The formula (53.3), the function $`F`$ and the argument for $`\rho_k\le0`$ are **known tools** (Krichever; Levermore, Bikbaev). New, as far as I can see, are the lower bound (53.4) and the constant that does not depend on $`N`$ (F2).

## 2. Findings

### F1. Theorem 18 is a conjecture of Korotyaev and Kuksin (credit; fix before publication)

*Place.* "What is shown"; Comment 1; the last entry of the references.

*What is wrong.* The text knows the paper of Korotyaev and Kuksin only through [HK] and [KMMT]. The paper is open. After Corollary 1.2 ("The function $`V(I)`$ is convex on $`\ell^2_+`$", $`V=-H^*`$) it says in Remark 5, page 5: "We conjecture that it is strictly convex everywhere in $`\ell^2_+`$." So the text proves a conjecture and does not say whose. Also, "It was not known whether" is stronger than "the search was not complete" in Comment 1.

*Corrected text*, "What is shown", instead of "It was not known whether … expects a positive answer.":

> E. Korotyaev and S. Kuksin conjectured that $`H^*`$ is *strictly* concave everywhere on $`\ell^2_+`$ ([KK], Remark 5). [HK] expects the same, and [KMMT] calls the problem open. We have found no proof in the literature (Comment 1).

*Corrected text*, Comment 1, first sentence:

> E. Korotyaev and S. Kuksin proved that $`V=-H^*`$ is convex on $`\ell^2_+`$ ([KK], Corollary 1.2; see also [HK], Theorem 3.13(iii), and [KMMT], page 6), and they wrote ([KK], Remark 5): "We conjecture that it is strictly convex everywhere in $`\ell^2_+`$."

The last entry of the references is to be replaced by the entry [KK] in Section 6.5.

### F2. The formula and the sign argument are known tools (credit; fix before publication)

*Place.* Comment 2; "Delicate steps", item 1.

*What is wrong.* Comment 2 says only that [H] contains "a formula of the same structure". More is known; the exact places are in Section 6.

* The function $`F`$ (derivative of $`ℰ`$ for fixed $`w`$) is the tool in the proof of Krichever's nondegeneracy theorem; the idea is Krichever's. It is written out in Bikbaev 1994, page 51, (10) to (13).
* (53.3) is a case of Krichever's residue formula (arXiv:hep-th/9205110v1, Theorem 7.7). For $`h`$ supported on the open gaps it is not only "of the same structure" as [H], (A.28): it is the same formula, with $`\eta_k=12\rho_k`$.
* Step 1 of Lemma 53.2 (zeros of $`𝖰-t𝖯`$ in every gap) is the argument for the strict hyperbolicity of the Whitham equations: Levermore 1988 and, independently, Bikbaev 1988; open presentation in Bikbaev 1990, pages 26 and 27.

*Corrected text* for Comment 2:

> *The proof.* For finitely many open gaps we write $`D^2H^*(I)(h,h)`$ as a sum of squares with coefficients $`\rho_k`$ (53.3). The tools are known. The function $`F`$ in 53.2, the derivative of $`ℰ`$ for fixed $`w`$, is the tool in the proof of Krichever's theorem on the nondegeneracy of the frequencies; the idea is Krichever's (see [Bi2], pages 50 to 52). Formula (53.3) is a case of Krichever's residue formula for the Whitham hierarchy ([Kr], Theorem 7.7), and for $`h`$ supported on the open gaps it is the formula (A.28) of [H], with $`\eta_k=12\rho_k`$. In [H] the signs of the coefficients are obtained from the theorem of Korotyaev and Kuksin together with Krichever's nondegeneracy theorem. Here they are proved directly, by the count of zeros with which Levermore and Bikbaev proved the strict hyperbolicity of Whitham equations ([Bi1], pages 24 to 27). New, as far as we know, is the lower bound (53.4) for each $`|\rho_k|`$. It does not depend on the number of the open gaps, so Theorem 18 passes to the limit of infinitely many open gaps. As a by-product we get another proof of the concavity of $`H^*`$ on $`\ell^2_+`$ and of the nondegeneracy $`\det(\partial^2H_K/\partial I_i\partial I_j)_{i,j\le N}\ne0`$ for potentials with at most the first $`N`$ gaps open ([HK], Lemma 3.11(b)).

### F3. What was known for finitely many gaps (wording and credit; small)

*Place.* "What is shown", "both follow from it"; Comment 1.

*What is wrong.* (i) Krichever's theorem concerns all real curves, that is also quasi-periodic potentials (Bikbaev 1994, Theorem Â, page 50). From Theorem 18 it follows only for real potentials of period 1, as Comment 2 says correctly. (ii) Comment 1 does not say that for finitely many gaps the definiteness on the first $`N`$ actions was known.

*Corrected text*, "What is shown": instead of "both follow from it":

> the concavity follows from it, and so does the nondegeneracy for real potentials of period 1 with finitely many open gaps.

*Corrected text*, Comment 1, to be added before "[KM], Theorem 1.3":

> If at most the first $`N`$ gaps are open, then $`D^2H^*(I)`$ is negative definite on $`ℝ^N`$. This follows by continuity from $`D^2H^*(0)=-6\mathrm{Id}\,`$ and Krichever's theorem ([KK], pages 4 and 5; [HK], pages 14 and 15). In the limit $`N\to\infty`$ it gives the concavity on $`\ell^2_+`$, but not the strict concavity, because there is no bound that is independent of $`N`$.

### F4. One sentence is missing in 53.1 (wording in a proof; small)

*Place.* 53.1, the bracket after (d), last sentence ("a function which is analytic in $`\lambda`$ inside of a fixed circuit …").

*What is wrong.* A circuit around $`\lambda_0`$ crosses the ray $`(-\infty,\lambda_0)`$. There $`w`$ and $`ℰ`$ are not analytic, so "analytic in $`(\lambda,I)`$ near the circuit" is not covered by the sentence "Where $`w`$ and $`ℰ`$ are analytic in $`\lambda`$, they are analytic in $`(\lambda,I)`$". The claim itself is true.

*Text to be added:*

> A circuit around $`\lambda_0`$ crosses $`(-\infty,\lambda_0)`$. There the analytic continuations of $`w`$ from above and from below differ by the sign, and the same holds for $`ℰ`$; both continuations are analytic in $`(\lambda,I)`$. So $`w^2`$ and $`wℰ`$ are analytic in $`(\lambda,I)`$ near the whole circuit.

(Proof: $`2\cos w=\Delta`$ with $`\Delta>2`$ on the ray, and $`ℰ`$ is an odd function of $`z=\sqrt{\lambda-\lambda_0}`$ which is analytic in $`(z,I)`$ near the imaginary axis. The circuits around $`G_k`$ do not cross a cut.)

### F5. References (small)

*Place.* References; Corollary 18.1(ii).

* [KM] has appeared with another title: T. Kappeler, J.-C. Molnar, *On the wellposedness of the KdV/KdV2 equations and their frequency maps*, Ann. Inst. H. Poincaré C Anal. Non Linéaire 35 (2018), 101–160 (open: https://ems.press/content/serial-article-files/16625). Its Theorem 1.3 is the quoted one. Its Theorem 3.8 (page 128; take $`s=-\frac12`$, $`p=4`$) contains Corollary 18.1(ii) for $`I`$ in an open and dense subset of $`\ell^2_+`$. This should be said after Corollary 18.1.
* The entries to be added are in Section 6.5.

### Remark (optional, not a finding)

$`\int_{G_k}(\lambda-\mu_k)^2d\sigma_k=\pi I_k`$ exactly (integrate $`I_k=\frac2\pi\int_{G_k}|w-\pi k|\,d\lambda`$ by parts and use (53.2)). So (53.4) says $`|\rho_k|\,\sigma_k(G_k)\ge\pi I_k`$, with equality for $`N=1`$.

## 3. The special points

**(a) Facts of 53.1.** They are proved in 44.2, 44.3 with the same normalisations. I checked: period 1, periodic eigenvalues with period 2; $`\sqrt{𝖱}=zR(z)`$; $`3𝖰(\lambda)=Q(\lambda-\lambda_0)`$; $`ℰ=\lambda^{3/2}+O(\lambda^{-1/2})`$ without a constant and without a term $`\lambda^{1/2}`$ (mean value 0). The formula (b) is [KMMT], (2.6): on $`(\lambda_0,\lambda_1^-)`$ one has $`\Delta^{\bullet}/\sqrt[c]{\Delta^2-4}=-iw'`$, and $`-\frac i\pi\oint\lambda w'd\lambda=\frac i\pi\oint(w-\pi k)d\lambda`$. $`\partial H_K/\partial I_k=8e_k`$ with $`H_K=\int(\frac12u_x^2+u^3)dx`$ is right (also tested with explicit potentials, Section 5). The joint analyticity is right, with the sentence of F4. The expansions at infinity may be differentiated with respect to $`I`$: $`w/\lambda^{1/2}`$ and $`ℰ/\lambda^{3/2}`$ are convergent power series in $`1/\lambda`$, with a radius that is locally uniform in $`I`$.

**(b) Lemma 53.1.** Right. $`\sqrt{𝖱}\,\dot w`$ is entire and $`O(\lambda^{N-1})`$. $`F=w(\dot b-\frac{2p}{𝖯}b')`$ near $`\lambda_0`$, so $`F\dot w`$ is analytic there; it is analytic on $`(-\infty,\lambda_0)`$, because $`\dot{ℰ}`$ and $`\dot w`$ change their signs and $`m`$ does not. Near $`G_k`$ only the pole at $`\mu_k`$ is left, with the residue $`-3\rho_kp(\mu_k)^2/𝖱(\mu_k)=+3\rho_kp(\mu_k)^2/|𝖱(\mu_k)|`$. $`\oint\dot w=-i\pi h_k`$. At infinity $`F\dot w=O(\lambda^{-2})`$. So $`\sum h_k\dot e_k=6\sum\rho_kp(\mu_k)^2/|𝖱(\mu_k)|`$, and $`8\cdot6=48`$. The example ($`-6\sum h_k^2`$ for $`I\to0`$) is right. Second derivation: Section 4.1.

**(c) Lemma 53.2.** Right. $`𝖰-t𝖯`$ has degree $`N+1`$ and a zero in each of the $`N`$ gaps for every real $`t`$, so all zeros are real; $`\mathrm{Im}\,m>0`$ in the upper half plane; $`\rho_k\le0`$. Step 2 is an exact identity, and the bracket is $`\ge1`$, because $`\lambda-\mu_j`$ and $`\mu_k-\mu_j`$ have the same sign for $`\lambda\in G_k`$. The conclusion stays right for a very small gap (both sides are of the order $`\gamma_k^2\sigma_k(G_k)`$) and for close neighbours (they can only make the bracket larger). Second derivation: Section 4.2.

**(d) Proposition 53.3.** Right; no constant depends on $`N`$. Step 1: each factor lies between $`(1+\gamma_j/d)^{\mp1/2}`$, and $`\sum_{j\ne k}\gamma_j/\mathrm{dist}(G_j,G_k)\le C_0^2\sum_{j\ne k}|j-k|^{-3/2}`$, because $`\sqrt j\,|j-k|^{1/2}\le j+k`$. Step 2: the variance of the arcsine law gives $`\frac\pi8\gamma_k^2`$. Step 3: $`|\rho_k|\ge\gamma_k^2/(8C^2)`$ and $`|𝖱(\mu_k)|\le\frac14\gamma_k^2C^2k^2𝖯'(\mu_k)^2`$, so $`\gamma_k^2`$ cancels. Step 4: $`|J_{nk}|\le C/(n^2-k^2)^2\le C/(k(n-k)^2)`$, a bounded convolution. I tried to find a degenerating sequence with nine families of actions and up to 20 gaps (Section 5) and found none.

**(e) Lemma 54.1.** Right. [KMMT], Theorem 2.2(ii), is stated for every $`s\ge-1`$ (bianalytic diffeomorphism onto the whole space, so a homeomorphism for $`s=-1`$). The isolating neighbourhoods are defined for $`n\ge0`$, with $`G_0=(-\infty,\lambda_0]`$, with one constant for all $`m\ne n`$, and they are common for a neighbourhood of $`q`$. (2.13) is locally uniform for $`n\ge n_0`$. The set $`\{\sum|z_n|^4\le M^2\}`$ is closed and has uniformly small tails in the weighted space, so it is compact, and finitely many neighbourhoods suffice. The bound for $`\lambda_0`$ from below is right.

**(f) 54.2.** Right. [KMMT], Theorem 1.1: $`H^*`$ has a real analytic extension to a complex neighbourhood $`V\subset\ell^2_{ℂ}(ℕ)`$ of the whole positive quadrant $`\ell^2_+(ℕ)`$, sequences with zeros included. So $`D^2H^*`$ is continuous on $`\ell^2_+`$ in the norm of the forms. (It does not depend on the choice of the extension: on each $`ℝ^N`$ the octant has interior points, and the union of the $`ℝ^N`$ is dense.) $`I^{(N)}\to I`$ and $`h^{(N)}\to h`$ in $`\ell^2`$, and $`h`$ may be arbitrary, also with $`h_n<0`$ where $`I_n=0`$.

**(g) Corollary 18.1.** Right, also the sentence after it: equal frequencies give equal actions by (i), and [KMMT], Corollary 5.7, gives the same periodic spectrum. (Bikbaev 1994, page 54, calls the injectivity for $`g>1`$ gaps open, for general real curves. For finitely many gaps and period 1 it follows already from [KK], pages 4 and 5.)

**(h) Comments 1 to 4.** The quotations from [KMMT], page 6, and [HK], page 15, are right word for word ([KMMT] prints "strictly" and "all" in italics). The descriptions of [HK], Theorem 3.13(iii), [KMMT], Theorem 1.1, [KM], Theorem 1.3, and [H], Theorem A.1 and (A.28) to (A.30), are right, apart from F2. Comment 3 is right: $`-H^*(I)\le(2\pi)^3I_1+C''I_1^{5/3}`$ and $`\|u\|^2=4\pi I_1`$; so $`c(M)\to0`$ for $`M\to\infty`$. The numerical values agree with this (Section 5). Comment 4 is right.

**(i) Literature.** Section 6.

**General points.** No constant is used before it is chosen, and no constant depends on $`N`$, on the size of the gaps or on the number of closed gaps. No genericity or smallness assumption is hidden. The quoted theorems are used with their hypotheses. Two sentences are stronger than what is shown: "It was not known whether" (F1) and "both follow from it" (F3).

## 4. Second derivations

### 4.1 Formula (53.3) by the flow of the branch points

This derivation does not use $`F`$, $`b`$ or the division at $`\mu_k`$. Let $`\beta`$ run through the $`2N+1`$ branch points. Let $`\dot w=p/\sqrt{𝖱}`$, and let $`p_k`$ be the polynomial $`p`$ for the $`k`$-th unit vector.

1. Near $`\beta`$ we have $`w=\mathrm{const}+A\sqrt{\lambda-\beta}+\dots`$, so $`\dot w/w'\to-\dot\beta`$, that is $`\dot\beta=-2p(\beta)/𝖯(\beta)`$.
2. Regard $`ℰ`$ as a function of all branch points, normalised by $`ℰ=\lambda^{3/2}+O(\lambda^{-1/2})`$ and (53.2'). The product $`\partial_\betaℰ\cdot p_k/\sqrt{𝖱}`$ is $`O(\lambda^{-2})`$ at infinity and analytic outside of the gaps (and of $`\lambda_0`$, if $`\beta=\lambda_0`$). Near $`G_j`$ it is $`\partial_\beta e_j\cdot p_k/\sqrt{𝖱}`$ plus a function that is meromorphic near $`G_j`$, with at most one pole, at $`\beta`$. The residue at $`\beta`$ is $`-\frac{3𝖰(\beta)p_k(\beta)}{2𝖱'(\beta)}`$. The sum of all circuit integrals is 0, that is $`-i\pi\,\partial_\beta e_k+2\pi i\cdot\text{(residue)}=0`$. So $`\partial_\beta e_k=-3𝖰(\beta)p_k(\beta)/𝖱'(\beta)`$, also for $`\beta=\lambda_0`$.
3. Hence
```math
\sum_kh_k\dot e_k=6\sum_\beta\frac{𝖰\,p^2}{𝖯\,𝖱'}(\beta)=-6\sum_k\mathrm{res}_{\mu_k}\frac{𝖰p^2}{𝖯𝖱}=6\sum_k\rho_k\frac{p(\mu_k)^2}{|𝖱(\mu_k)|},
```
because the rational function $`𝖰p^2/(𝖯𝖱)`$ is $`O(\lambda^{-2})`$ at infinity and $`𝖱(\mu_k)<0`$. With the factor 8 this is (53.3).

A third check is [H], Proposition A.4, which has an independent proof: $`\eta_k=12\rho_k`$ turns (A.28) into (53.3).

### 4.2 Inequality (53.4) without the half plane

Put $`A_k=-\rho_k`$, without any assumption on the sign. Step 2 gives $`A=b+KA`$ with $`b_k=\frac1{\sigma_k(G_k)}\int(\lambda-\mu_k)^2d\sigma_k>0`$, $`K_{kk}=0`$ and $`K_{kj}=\frac1{\sigma_k(G_k)}\int\frac{(\lambda-\mu_k)^2}{(\lambda-\mu_j)(\mu_k-\mu_j)}d\sigma_k>0`$ for $`j\ne k`$. Let $`r`$ be the Perron eigenvalue of $`K`$ and $`y>0`$ a left eigenvector. Then $`(1-r)\,y\cdot A=y\cdot b>0`$, so $`r\ne1`$ for every position of the gaps. If all gaps shrink to points, then $`r\to0`$. By continuity $`r<1`$ always. So $`A=\sum_nK^nb\ge b`$, and this is (53.4).

## 5. Numerical tests (evidence, not proof)

* **The Hamiltonian itself** (`test4.py`, 60 digits). $`u=A\cos2\pi x`$ ($`A=5,30`$) and $`u=A(\cos2\pi x+\frac12\cos4\pi x)`$ ($`A=10,-25`$); all gaps are open, and $`H_K`$ is known in closed form. From the periodic eigenvalues: $`\sum2\pi kI_k=\frac12\|u\|^2`$; $`\frac{dH_K}{dA}=\sum8e_kI_k'`$ (a test of (53.1)); $`\frac{d^2H_K}{dA^2}=\sum8e_kI_k''+{}`$(right side of (53.3) with $`h=I'(A)`$). All 15 printed digits agree in all four cases. For $`A=30`$ the term (53.3) is $`-20.50`$ and the sum is $`2\pi^2=19.739\ldots`$
* **Formula (53.3)** against difference quotients of $`8e_k`$ for nine potentials with 1 to 5 gaps (`test1.py`): relative difference $`9\cdot10^{-12}`$ to $`4\cdot10^{-7}`$. All $`\rho_k<0`$.
* **Search for degeneration** (`test2.py`): nine families (flat, $`n^{-1/2}`$, $`n^{-1}`$, first, last, neighbouring pair, alternating, random, random over six decades), $`N=2,5,10,20`$, $`|I|=1,10,40`$; 97 of 108 cases (11 cases with $`|I|=40`$ failed, because the step of my continuation was too large). In the deterministic families the smallest eigenvalue of $`-D^2H^*`$ on $`ℝ^N`$ goes up with $`N`$ or converges ("first", $`|I|=10`$: 5.496, 5.485, 5.485, 5.485). The minima over all computed cases are 5.94, 5.48 and 4.82. (53.4) holds in all cases; the smallest quotient of its two sides (over $`k`$) is between 1.0000 and 1.0611.
* **Dependence on $`M`$** (`test3.py`): $`I_1=20`$: 5.10; $`I_1=40`$: 4.55. It goes down slowly, as Comment 3 says.

## 6. Literature (searched on 31 December 2026)

Searched: arXiv, OpenAlex, zbMATH Open, Crossref, the digitised Zapiski (Göttingen); the papers that cite [KMMT] (11 in OpenAlex), Korotyaev–Kuksin (6) and the published [KM] (about 25).

### 6.1 Is Theorem 18 known?

I found no proof of the strict concavity at all actions, and no proof that the frequency map is nondegenerate at every action with infinitely many open gaps. The nearest results are:

* Korotyaev–Kuksin, arXiv:1110.4475v1 (20 October 2011), page 5: convex on $`\ell^2_+`$; strict convexity is their conjecture (Remark 5).
* [KM], published version, Theorem 1.3: strict concavity on an open and dense subset; page 104: "by and large, this indeed holds". Theorem 1.2(iv): $`D\omega^*(I)+6\mathrm{Id}\,`$ is compact on $`\ell^2`$ for every $`I\in\ell^2_+`$. Theorem 3.8 (page 128): Fredholm of index 0 everywhere, local diffeomorphism on an open and dense subset. So, with $`D^2H^*\le0`$, the strict concavity at $`I`$ was reduced to the injectivity of $`D\omega^*(I)`$, and this was missing.
* [H], arXiv:2610.34601v3 (17 December 2026; this is the newest version), page 6: "Without a common positive lower bound, positive definiteness of all finite principal blocks does not imply injectivity on $`\ell^2`$." This is exactly the point that Proposition 53.3 settles.

Analogues. Toda lattice (finite-dimensional): strictly convex in the open quadrant, Henrici–Kappeler, arXiv:0812.4912v1, Theorem 1.2. Benjamin–Ono: the Hessian in the actions is constant, $`-2Q`$ with $`Q(h,h)=\sum_n(\sum_{k\ge n}h_k)^2`$, Gérard–Kappeler–Topalov, arXiv:2103.09291v1, page 10, (12), and Proposition 2; so the question is elementary there. Papers on soliton gases: I found no Hessian in the actions and no formula like (53.3).

### 6.2 Finitely many gaps

Nondegeneracy: Krichever; proofs by Bobenko–Kuksin 1991, Bikbaev–Kuksin 1993, Bikbaev 1994 (complete and open, pages 50 to 52). [KK], (1.14), page 4, says that it was "proven in [Kri] with serious omissions, fixed in [BoKu]". [HK], Lemma 3.11(b), page 14, is the nondegeneracy in the "by-product" of Comment 2, closed gaps included. [KK], page 5, and [HK], page 15: the Hessian of $`-H^*`$ is positive definite on every finite octant.

### 6.3 Formula (53.3)

Known in general form: I. M. Krichever, arXiv:hep-th/9205110v1, Theorem 7.7, (7.50), page 32: $`\partial^3_{ABC}F=\sum_{q_s}\mathrm{res}_{q_s}\frac{d\Omega_Ad\Omega_Bd\Omega_C}{dQ\,dE}+\eta_{ABC}`$, where the $`q_s`$ are the zeros of $`dE`$. Dictionary: $`dE=dw`$, $`Q=\lambda`$; $`A,B`$ are two actions, with $`d\Omega=\mp\frac{p}{\sqrt{𝖱}}d\lambda`$; $`C`$ is the KdV time, $`d\Omega_C\sim dℰ`$; $`\eta_{ABC}=0`$. The residue at $`\mu_k`$ is $`3\rho_kp_A(\mu_k)p_B(\mu_k)/𝖱(\mu_k)`$ on each sheet, up to the common normalisation, and by (7.46) the second derivatives of $`F`$ are the periods of $`dℰ`$, that is the $`e_i`$. The proof there is a sketch; the proof in the text is complete and direct. In Dubrovin's paper arXiv:hep-th/9209040 (searched by keywords only) I found residue formulas for other cases, not (53.3).

The device "derivative at fixed $`w`$": R. F. Bikbaev 1994, page 50 (idea of Krichever: change of the local parameter $`P\to\Omega_1(P)`$) and page 51, (10) to (13), with the poles at the zeros of $`d\Omega_1`$, one in every gap.

### 6.4 The sign argument

R. F. Bikbaev 1990, pages 26 and 27 ("Variant 2"): $`\xi\Omega_1+\Omega_2`$ has a zero in every gap for every real $`\xi`$, so the quotient is monotone outside of the gaps. It is written there for the sinh-Gordon equation. According to pages 23 and 24, the strict hyperbolicity for KdV was first proved by Bikbaev and Novokshenov 1988 with determinants, and the proof by zeros is in a preprint of Bikbaev (Ufa 1988) and, independently, in Levermore 1988. The abstract of Levermore's paper says that the speeds have the opposite order of the Riemann invariants (the paper itself is not open). For the nonlinear Schrödinger equation: Y. Kodama, arXiv:solv-int/9709012v1, Lemma 4.1, page 21, following Levermore. I did not find the inequality (53.4) in this literature.

### 6.5 What the text has to cite

* [KK] E. Korotyaev, S. Kuksin, *KdV Hamiltonian as function of actions*, arXiv:1110.4475v1 (20 October 2011); J. Dyn. Control Syst. 22 (2016), 661–682. Corollary 1.2, (1.14), Remark 5 (pages 4, 5).
* [Kr] I. M. Krichever, *The τ-function of the universal Whitham hierarchy, matrix models and topological field theories*, arXiv:hep-th/9205110v1 (29 May 1992); Comm. Pure Appl. Math. 47 (1994), 437–475. Theorem 7.7 (page 32).
* [Bi1] R. F. Bikbaev, *Hyperbolic Whitham systems and integrable equations* (Russian), Zap. Nauchn. Semin. LOMI 180 (1990), 23–35; J. Math. Sci. 68 (1994), 177–185. Pages 24 to 27. Open scan: https://gdz.sub.uni-goettingen.de/download/pdf/PPN502657707/LOG_0010.pdf
* [Bi2] R. F. Bikbaev, *On the local coordinates on the manifold of finite-gap solutions of the KdV equation* (Russian), Zap. Nauchn. Semin. POMI 210 (1994), 47–56; J. Math. Sci. 83 (1997), 191–197. Pages 50 to 52. Open scan: https://gdz.sub.uni-goettingen.de/download/pdf/PPN502834420/LOG_0013.pdf
* Quoted from [Bi1], [KK] or [KMMT], not read: C. D. Levermore, *The hyperbolic nature of the zero dispersion KdV limit*, Comm. Partial Differential Equations 13 (1988), 495–514; R. F. Bikbaev, S. B. Kuksin, Lett. Math. Phys. 28 (1993), 115–122.
* The published version of [KM] (F5).

Optional: Bobenko–Kuksin, Phys. Lett. A 161 (1991), 274–276; the Toda and Benjamin–Ono papers of 6.1.

### 6.6 Not read

* Not openly available: Levermore 1988 (only the abstract was read); Bikbaev–Kuksin 1993; Bobenko–Kuksin 1991; Krichever, Sov. Sci. Rev. C 9 (1992), no. 2, 1–103; Kuksin's book (2000); R. F. Bikbaev, *The frequency map for the integrable nonlinear Schrödinger equation and geometry of zeros of Abelian differentials*, Russ. J. Math. Phys. 4 (1996), no. 1, 3–12.
* Not reachable today (the server www.mathnet.ru dropped the connection in all attempts): Bikbaev, Mat. Zametki 59 (1996), 53–61, and Algebra i Analiz 5 (1993), no. 4, 67–82. By their titles and reviews they concern the nondegeneracy for finite-gap solutions, and inequalities for the nonlinear Schrödinger equation. The author should look at the three papers of Bikbaev before publication, if a library has them: a sign argument or an inequality like (53.4) could be there for finitely many gaps.

## 7. What I did not check

* The proofs in [KMMT] of the results that are quoted (Theorem 1.1, Section 2). I checked only that they are quoted with their hypotheses and that these are satisfied.
* Part 10B, and the numerical tests of the author that are mentioned in 54.4.

The programs `gaps.py` and `test1.py` to `test4.py` and their outputs are in the folder `checks/part-10A-1`.
