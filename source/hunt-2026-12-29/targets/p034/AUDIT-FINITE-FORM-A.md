*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-FINITE-FORM.md`, Sections 1, 2, 3, 6.1 and 7. Its verdict on this part is VALID WITH MINOR FIXES: no error and no gap in a statement or a proof; the findings concern credit, sources and wording. The findings F1 to F8 are corrected in the published version; the sentence that the second point of F5 names is deleted there. The paragraph on refused requests in Section 7 is shortened here. sha256 of the original report: c8a14fb48b66b8e3cc9bd671bbd16b8e051c234d46c0611070ea10615910ea26.*

# Audit A of `NOTE-FINITE-FORM.md` (P034, exact finite form of the Pigno–Saeki question): Sections 1, 2, 3, 6.1 and 7

**Object:** the audited version of `NOTE-FINITE-FORM.md`, 48906 bytes, sha256 b3968799a3fca0446f9fd810c0e641ac25ca03cdc623b1f65f802d78d98a10d8 (checked). References [1] to [6] are those of the object.

**Read:** the object completely. Sections 4 and 5 belong to the other auditor. I read them once, as far as Part A needs them, and saw no error, but this is not an audit of them. I opened the two earlier notes on the problem and the report `AUDIT-SETS-WITH-PROPERTY-S-B.md` (called *Audit B* below) only after my line-by-line check and my second derivation were written down. From the repository I also read the problem sheet of P034 and the catalogue lines about it. I opened no other material of the author or of other agents.

## 1. Result in brief

1. **I found no mathematical error and no gap in Part A.** Every lemma and every implication is correct as proved. The constants are chosen in the right order, and no assumption is hidden (for example metrizability or countability).
2. **What has to be changed is the text on credit and sources in Section 7,** and a few words in Sections 1, 3.1, 3.3 and 5.4. The most important point is F1. The main step of 2 ⇒ 1 is also contained in the proof of Proposition X0 of Audit B, so it cannot be called new without mentioning that text. The device of independent blocks with the constant $`\pi`$ is older (F2). The primary place of the question is not cited (F3).
3. A second derivation of 2 ⇒ 1 is in Section 5. It uses neither Lemma 3.3 nor the partition of Step 1.
4. I found Theorem A, as an equivalence, in no source that I could read.

## 2. Verdicts

| Item | Verdict | Remark |
|---|---|---|
| Section 0: $`N_\delta`$, images and lifts of measures | VALID | |
| Lemma 3.1 | VALID | the example for the kernel $`k`$: F8 |
| Lemma 3.2 | VALID | |
| Lemma 3.3 | VALID | known, credit missing (F2) |
| Lemma 3.4 | VALID | well known |
| Theorem A, 1 ⇒ 2 | VALID | |
| Theorem A, 2 ⇔ 3 | VALID | |
| Theorem A, 2 ⇒ 1 with (3.2), and the "Moreover" statement | VALID | credit: F1 |
| Theorem A, versions for $`𝔽_2`$-spaces, countable $`\Gamma`$, Cantor group | VALID | one sentence to add (F8) |
| **Theorem A as a whole** | VALID | |
| Section 1, remarks after Theorem A, example after Theorem B | VALID | the reference to a "Theorem E" cannot be checked (F5) |
| Section 2 | VALID | |
| (6.1), first inequality | VALID | |
| (6.1), second inequality | VALID | |
| Section 6.1, equivalence with (Q) | VALID | |
| Section 7 | VALID WITH MINOR FIXES | F1 to F8 |
| **Part A as a whole** | **VALID WITH MINOR FIXES** | |

Theorem B and Corollaries B1 to B3 are not in my part. I checked only that their statements in Sections 1 and 2 agree with what is proved in Sections 4 and 5.

## 3. Findings

### F1. Section 7, "What I believe to be new": the implication 2 ⇒ 1. Credit. Moderate.

Audit B is dated 30 and 31 December 2026 and has been in the repository since 31 December, 00:26 UTC (commit 0aae0b67). In its Section 4.1, the proof of Proposition X0 contains a paragraph "L' has (S)". There $`\delta_k>0`$ and finite sets $`F_m`$ are given with $`N_{\delta_k}(F_m)\le1/k`$ for all $`m\ge k`$, and it is proved that the union $`L'`$ of independent copies of the $`F_m`$ has (S). The steps are:

* $`M_0`$ is a band (Lemma 3.4), so one may assume $`\mu\ge0`$;
* the marginals of $`\mu`$ have small coefficients;
* $`\sum\|q_m\|\le\pi\|q\|`$ (Lemma 3.3);
* Hahn–Banach, and $`A(L')`$ is closed in $`B(L')`$.

The $`F_m`$ come from a set with (S), but only the displayed bound, finiteness and $`0\notin F_m`$ are used. So this is a proof of 2 ⇒ 1. The first note on the problem says the same in its Section 2: "by Lemma 1 the union has (S), but it is not Sidon (Proposition X0 …)". What is not there: the statement as an equivalence, statement 3, and the form (Q).

The mathematics is not affected. I do not know when the author found his proof. If he found it independently, he can say so, but the published text has to be mentioned. The corrected text is given after F2.

### F2. Lemma 3.3 and Step 2 of 2 ⇒ 1. Credit. Minor to moderate.

* Lemma 3.3 with the constant $`\pi`$ is [4, Lemma 12.2.2, p. 370], as quoted in [5, proof of Theorem 17].
* L. T. Ramsey uses it in [5, proof of Theorem 17] for independent copies of sets $`E_m\not\ni0`$ in $`\bigoplus\Gamma_m`$ and for the same purpose as here, to get a uniform finite statement from a qualitative one. He calls such a family a sup-norm partition. [2] attributes the method to R. Blei ("R. Blei's method of sup-norm partitioning", line before Lemma 5, with a reference to [4]). In $`ℤ`$, with dilations $`k_mF_m`$ and the constant $`2\pi`$, the method is in [5, proof of Theorem 16].
* The same two arguments are in K. J. Harrison, L. T. Ramsey, *On partitioning Sidon sets with quasi-independent sets*, Colloq. Math. 69 (1995), 117–131, DOI 10.4064/cm-69-1-117-131, proofs of Theorems 13 and 8.

I know [4, Section 12.2] only through these quotations. The object cites [4] and [5], but not for this. What goes beyond these sources in 2 ⇒ 1 is Step 1, the passage from probability measures with small coefficients to all $`\mu\in M_0(G)`$.

**Corrected text for F1 and F2** ([7] is the paper of Harrison and Ramsey):

> Lemma 3.3 is [4, Lemma 12.2.2, p. 370] (quoted in [5, proof of Theorem 17]). Unions of independent copies of sets, with this inequality, are sup-norm partitions (see [4, Section 12.2]); the method is attributed to R. Blei in [2, before Lemma 5]. It is used in [5, Theorem 17] and [7, Theorem 13], and with dilations in $`ℤ`$ in [5, Theorem 16] and [7, Theorem 8], to derive uniform finite statements from qualitative ones. Lemma 3.4 ($`M_0(G)`$ is a band) is well known.
>
> **What I believe to be new.** Theorem A as an equivalence, with statement 3 and the form (Q); Theorem B with Lemmas 4.2, 4.3, 4.4, and Corollaries B1, B2, B3; for Theorem B see the remark after its statement in Section 1. The main step of 2 ⇒ 1 is also contained in the proof of Proposition X0 in `AUDIT-SETS-WITH-PROPERTY-S-B.md` of this collection (30 and 31 December 2026). It is shown there that a union of independent copies of finite sets $`F_m\not\ni0`$ has (S) if for every $`k`$ there is $`\delta_k>0`$ with $`N_{\delta_k}(F_m)\le1/k`$ for all large $`m`$; nothing else about the $`F_m`$ is used.

### F3. Section 7, "The problem": the primary source is missing. Minor.

The question is asked in L. Pigno, S. Saeki, *Fourier-Stieltjes transforms which vanish at infinity*, Math. Z. 141 (1975), 83–91, DOI 10.1007/BF01236986. Definition (α) on p. 90 is (S). Remark (1) on p. 91 says: "We do not know whether or not property (α) characterizes Sidon sets if G is compact." I read these pages in the open scan of GDZ Göttingen. [3] is the announcement of this paper. In the text that I could read it contains the definition, but not the question. Corrected text:

> L. Pigno and S. Saeki introduced sets with (S) in [3] under the name "Riesz sets of type 0" and asked in *Fourier-Stieltjes transforms which vanish at infinity*, Math. Z. 141 (1975), 83–91, Remark (1) on p. 91, whether they must be Sidon sets if $`G`$ is compact; see also [2, Section 6].

### F4. Reference 2 is published. Bibliography. Minor.

Add: *Probability in Banach Spaces V*, Lecture Notes in Math. 1153, Springer 1985, 96–127, DOI 10.1007/BFb0074947, Zbl 0583.43008.

### F5. "Found no later work on (S)" (Section 7) and "Theorem E in the text on layered sets" (Section 1). Wording. Minor.

* This collection contains later work on (S), namely `NOTE-SETS-WITH-PROPERTY-S.md` (30 December 2026, the first note on the problem, in the repository since 31 December). Suggested text:

> Outside this collection the search found no later work on (S) than [1], [2] and the remark in [5]. In this collection, `NOTE-SETS-WITH-PROPERTY-S.md` (30 December 2026) contains Lemma 3.1 in the same form and with essentially the same proof (Lemma 1 there), a bound for the number of words of bounded length in sets with (S), with a uniform constant (Theorem A there), a result on sumsets (Corollary C there), and an elementary proof of the theorem of Section 5.4 for all compact abelian groups (Theorem B there).

* The "text on layered sets" is neither among the files that I had nor in the repository (commit 0c68e87b), and I looked nowhere else. So I could not check the remark after Theorem B. Give the file name and version, or omit the remark.

### F6. Section 7, "it is also the main result of [1]". Wording. Minor.

The review Zbl 0565.43006 does not use these words. It says: "The author's partial answer is as follows: If E has property (S) and D is a dissociated set in Γ then E∩D^k is a Sidon set for every k∈ℕ." The proof that it describes is for subsets of $`D_1\times\dots\times D_k`$ with disjoint $`D_j`$ whose union is a Kronecker set, with the remark that some assumptions can be weakened. Suggested text:

> According to the review of [1] (Zbl 0565.43006) it is announced there as the partial answer. The proof described in the review is for letters from disjoint sets whose union is a Kronecker set, with the remark that some assumptions can be weakened.

### F7. Relation to [2] (Sections 3.1, 5.4 and 7). Cosmetic.

* "The same statement with a finite partition": for $`0\notin\Lambda`$ Lemma 3.1 implies the partition version (take $`\Lambda\setminus\Phi`$ and the singletons of $`\Phi`$, and use $`N_\delta(\{\gamma\})\le\delta`$). The converse is not formal, because the parts of $`p`$ that belong to the partition are not controlled by $`\|p\|_\infty`$. So Lemma 3.1 is formally stronger. This helps: with the partition version one would use Drury's theorem for 1 ⇒ 2.
* [2, Proposition 14] is stated for sets that satisfy the condition of [2, Lemma 6] for one small $`\varepsilon`$, not for sets with (S). So the theorem of Section 5.4 is [2, Lemma 6 and Proposition 14] together with Drury's theorem.

Suggested text: "[2, Lemma 6] has a finite partition of $`\Lambda`$ in place of the finite exceptional set, which is formally weaker." and "The theorem of Section 5.4 follows from [2, Lemma 6 and Proposition 14] and Drury's theorem on unions."

### F8. Three small additions. Cosmetic.

* End of 3.3. "This proves the last statement of Theorem A" covers only the version for $`𝔽_2`$-spaces. Add: "By Section 0, $`\Gamma_m`$ can be replaced by the group generated by $`F_m`$, which is finitely generated; so $`\Gamma`$ can be taken countable. For $`𝔽_2`$-spaces it is then countably infinite, because $`S(F_m)\to\infty`$."
* Section 3.1, "for example a product of Fejér kernels". If the characters in $`F`$ are dependent, the product has to be divided by its mean, and one has to say why its coefficients on $`-F`$ are then still close to $`1`$. An example without this problem is $`k=|A|^{-1}\bigl|\sum_{\chi\in A}\chi\bigr|^2`$ with $`A=A_N=\{\sum_{\gamma\in F}n_\gamma\gamma:0\le n_\gamma<N\}`$. Here $`k\ge0`$, $`\int k=1`$ and $`\hat k(\pm\gamma)=|A\cap(A+\gamma)|/|A|\ge2-|A_{N+1}|/|A_N|`$ for $`\gamma\in F`$. As $`|A_N|\le N^{|F|}`$, the last quotient is close to $`1`$ for suitable large $`N`$.
* Section 7. [6, Theorem 4.1] is stated for finite index sets. Write: "for finite families see [6, Theorem 4.1]; for infinite families and finitely many classes by compactness". In 6.1 the finite version is enough: apply it to the given finite $`A\subset\Lambda`$.

### Optional remarks (nothing is wrong; the author may ignore them)

* **O1. What Theorem A says about a single set.** Theorem A compares the existence of counterexamples. For one given $`\Lambda`$ the text proves only that (S) implies the conclusion of Lemma 3.1. For block sets $`\Lambda=\bigcup F_m\subset\bigoplus\Gamma_m`$ with finite $`F_m\subset\Gamma_m\setminus\{0\}`$ the same proofs give more: $`\Lambda`$ has (S) if and only if $`\lim_{\delta\to0}\limsup_mN_\delta(F_m)=0`$, and it is a Sidon set if and only if $`\sup_mS(F_m)<\infty`$, since $`S(\Lambda)\le\pi\sup_mS(F_m)`$ by Lemma 3.3. Whether the conclusion of Lemma 3.1 implies (S) for every $`\Lambda`$ I did not decide; the text does not claim it. This matters for one sentence in Section 7. Ramsey's remark in [5] is about single sets: he says that it is not known whether the class of all $`E`$ with $`A(E)=B_0(E)`$ is an $`F_\sigma`$ in $`2^\Gamma`$. Theorem A does not decide this. One could end the sentence with "Theorem A gives a finite form of the problem, not of property (S) for a single set".
* **O2. Subsets of $`ℤ`$.** In [4, Chapter 13] the question is asked in $`ℤ`$, and Theorem A does not say whether a counterexample can be placed there. A few lines suffice: *there is a counterexample in $`ℤ`$ if and only if there are $`F_m\subsetℤ\setminus\{0\}`$ as in statement 2.* "Only if" is 1 ⇒ 2. For "if" take $`\Lambda=\bigcup k_mF_m`$ with $`k_m`$ increasing so fast that $`\sum\|p_m\|\le2\pi\|\sum p_m\|`$ ([5, proof of Theorem 16]). For $`0\le\mu\in M_0(𝕋)`$ the image of $`\mu`$ under $`x\mapsto k_mx`$ has the coefficients $`\hat\mu(k_mn)`$, so $`a_m\to0`$ as in Step 1. In Step 2 the $`f_j`$ may now have coefficients on other blocks. Use instead that the distance of $`\hat\mu|_\Lambda`$ in $`B(\Lambda)`$ from the finitely supported functions is at most $`2\pi\sup_{m\ge M}a_m`$ for every $`M`$, and that $`A(\Lambda)`$ is closed in $`B(\Lambda)`$.
* **O3. The tilde problem for block sets is settled.** R. C. Blei, *Some thin sets in discrete abelian groups*, Trans. Amer. Math. Soc. 193 (1974), 55–65, Theorem A(ii): $`A(E)\ne B(E)\cap c_0(E)`$ for every non-Sidon $`E`$ such that $`(\Delta+E)\cap E`$ is finite for all finite $`\Delta\not\ni0`$. The sets $`\bigcup F_m`$ of Theorem A have this property. For (S), on the other hand, they carry the whole problem.
* **O4. Simplifications.** (i) In Step 1 the partition $`E_i`$ can be replaced by the four positive parts of $`\mathrm{Re}\,\mu`$ and $`\mathrm{Im}\,\mu`$. They have bounded densities with respect to $`|\mu|`$, so they are in $`M_0(G)`$ by Lemma 3.4, and no $`\eta`$ is needed. (ii) At the end of 5.4, $`|A|\le K\ell\,\mathrm{rank}(A)`$, the second inequality of (6.1) and the elementary removal of a finite set (as in 1 ⇒ 2) replace the infinite Rado–Horn theorem and Drury's theorem.
* **O5. Section 2, third bullet.** If Theorem 2 of `NOTE-TILDE-PROBLEM.md` is correct (I did not audit it), the remaining case is smaller: one may add $`|\Lambda\cap W|\le C(1+\dim W)^2`$ for all finite subspaces $`W`$.

## 4. The single points and the line-by-line check

**(a) $`N_\delta`$ depends only on $`F`$ in the group that it generates: correct, also for non-metrizable groups.** Let $`H`$ be the annihilator of $`\Gamma'`$ and $`\pi:G\to G'=G/H`$.

* *Images.* If $`\nu`$ is regular, so is $`\pi_*\nu`$: for compact $`K\subset\pi^{-1}(B)`$ the set $`\pi(K)\subset B`$ is compact and $`\pi_*\nu(\pi(K))\ge\nu(K)`$. Its transform is the restriction of $`\hat\nu`$ to $`\Gamma'`$.
* *Lifts.* $`f\mapsto\int_{G'}\int_Hf(x+h)\,dh\,d\nu'`$ is a positive functional on $`C(G)`$. By the Riesz theorem it is a regular probability measure. Its transform is $`\hat\nu'`$ on $`\Gamma'`$ and $`0`$ off $`\Gamma'`$.
* Since $`\pi`$ is onto, $`\|p\circ\pi\|_\infty=\|p\|_\infty`$. The bounds $`N_\delta(F)\le\delta|F|`$ and $`N_\delta(F)\le\delta S(F)`$ follow from $`\int p\,d\nu=\sum\hat p(\gamma)\hat\nu(-\gamma)`$, where $`-\gamma\ne0`$.

**(b) Lemma 3.1: correct.**

* *Order of choices.* $`\delta_j`$ depends only on $`G_{j-1}`$ and $`p_i`$, $`i<j`$. Then $`F_j,p_j,g_j`$ are chosen for $`(\delta_j,\Phi_j)`$, and then $`t_j`$. So nothing is used before it is chosen. Since $`\|G_{j-1}\|_A\ge\hat G_{j-1}(0)\ge\frac34`$, we have $`\delta_j\le\frac16<1`$.
* *(3.1).* $`\hat G_j(\chi)-\hat G_{j-1}(\chi)=\sum_{\psi\ne\chi}\hat G_{j-1}(\psi)\,((g_j)_{t_j})^{\wedge}(\chi-\psi)`$, because the coefficient of $`(g_j)_{t_j}`$ at $`0`$ is $`1`$. The sum of the bounds over all $`j`$ is at most $`c/4`$. So the convergence is uniform, the limit is in $`c_0(\Gamma)`$, and $`\hat G_j(0)\in[\frac34,\frac54]`$.
* *Lower bound.* For $`i>j`$ the factor $`1+\max_{l<i}\|p_l\|_A`$ contains $`\|p_j\|_A`$, so $`|\int P_j(G_i-G_{i-1})\,dx|\le2^{-i}c/4`$. This gives $`\mathrm{Re}\int P_j\,d\mu\ge\frac34c-\frac18c>\frac c2`$, a little more than stated.
* *Contradiction.* The $`F_j`$ are nonempty and pairwise disjoint, so $`\hat q=0`$ on $`F_j`$ for large $`j`$, and $`c/4<c/2`$.
* *Exceptional set and $`0`$.* $`\Phi`$ and $`0`$ are excluded from every $`F`$. This is used for disjointness and for $`-\gamma\ne0`$.
* *The kernel* $`k`$ exists for every finite $`F`$, also for dependent characters and elements of finite order (F8).

**(c) Lemmas 3.2 to 3.4 and 2 ⇒ 1: correct.**

* *Lemma 3.2.* The open unit ball of $`\|\cdot\|_{A(F)}`$ is the image of the open ball of $`L^1`$. The dual norm of $`(a_\gamma)`$ is $`\|\sum a_\gamma\gamma\|_\infty`$, and in $`ℂ^F`$ the bidual norm is the norm.
* *Lemma 3.3.* $`\max\mathrm{Re}(e^{-i\theta}p_m)\ge\|p_m\|\max(0,\cos(\alpha_m-\theta))`$ uses the mean $`0`$, hence $`0\notin F_m`$. The mean of $`\max(0,\cos)`$ is $`1/\pi`$. The constant $`\pi`$ cannot be improved, neither here nor in (3.2) (Section 6).
* *Lemma 3.4.* Trigonometric polynomials are dense in $`L^1(|\mu|)`$, because $`|\mu|`$ is regular (so $`C(G)`$ is dense) and by Stone–Weierstrass. No metrizability is needed.
* *Step 1, positive measures.* The sets $`\Gamma_m\setminus\{0\}`$ are pairwise disjoint, so $`d_m\to0`$. For fixed $`\delta>0`$ we have $`d_m/\|\lambda\|\le\delta`$ for large $`m`$, so $`\limsup_mN_{d_m/\|\lambda\|}(F_m)\le\limsup_mN_\delta(F_m)`$, and the right side tends to $`0`$ with $`\delta`$. This is exactly the condition in statement 2. The case $`d_m=0`$ is covered, since $`N_0\le N_\delta`$.
* *Step 1, complex measures.* The number of pieces depends only on $`\eta`$ and $`\mu`$. It is fixed before $`m\to\infty`$.
* *Step 2.* (3.2) follows from Lemmas 3.2 and 3.3 with the constant $`\pi`$. Since $`\pi2^{-j}<4\cdot2^{-j}`$, $`f_j`$ exists although the infimum need not be attained. $`\hat f_j=0`$ on the other blocks, because $`\Gamma^{(i)}\cap\Gamma^{(j)}=\{0\}`$ and $`0\notin\Lambda`$. $`\sum\|f_j\|_1<\infty`$ gives convergence in $`L^1(G)`$. No bound is needed for $`I_1`$.
* *$`\Lambda`$ is not Sidon,* since $`S(\Lambda)\ge S(F_m)`$, and $`S(F_m)`$ is the same in $`\Gamma_m`$ and in $`\Gamma`$.
* *1 ⇒ 2.* The removal of a finite set is elementary ($`|\hat p(\gamma)|\le\|p\|_\infty`$); Drury's theorem is not used. $`F_k\subset\Lambda\setminus(\Phi_j\cup\{0\})`$ for $`k\ge j`$, because the $`\Phi_k`$ increase.

**(d) Statement 3 is the exact negation of the displayed question.** "Not 3" means: for every $`c`$ with $`c(\delta)\to0`$ there is $`K(c)`$ with $`S(F)\le K(c)`$ for all finite $`F\not\ni0`$ with $`N_\delta(F)\le c(\delta)`$ for all $`\delta\in(0,1]`$. $`N_1(F)=1`$ for $`F\ne\emptyset`$ (unit masses), so only functions with $`c(1)=1`$ matter; this is harmless in statement 3 and in (Q). In 2 ⇒ 3 the bound $`N_\delta(F_m)\le\delta|F_m|`$ is needed for the finitely many small $`m`$, and it is used. The remarks on countable $`\Gamma`$ and on the Cantor group are correct (F8).

**(e) (6.1) and (Q): correct.**

* *First inequality.* Hoeffding's inequality and the union bound over $`2^d`$ points need $`2\cdot2^de^{-3d/2}<1`$. This is true: $`2(2e^{-3/2})^d\le0.893`$ for $`d\ge1`$.
* *Second inequality.* $`\|\mu\|\le2k^2`$. If $`e\notin E_j`$, then $`e\ne0`$ is the sum of at least two elements of $`E_j`$, in exactly one way, or it is no such sum. So the error at $`e`$ is at most $`(k-1)\cdot2k(2k)^{-2}=\frac{k-1}{2k}<\frac12`$. For real coefficients $`\int p\,d\mu\ge\frac12\sum|\hat p|`$, which gives $`4k^2`$; for complex ones $`8k^2`$.
* *Rado–Horn* holds for infinite families and finitely many classes by compactness, but the finite version is enough (F8).
* *(Q).* "(S) ⇒ Sidon" is "not 1", hence "not 3" (all for $`𝔽_2`$-spaces), and then $`|A|\le3K'(c)^2\,\mathrm{rank}(A)`$. Conversely $`N_\delta(A)\le N_\delta(F)`$ for $`A\subset F`$ gives $`\kappa(F)\le K`$ and $`S(F)\le8\lceil K\rceil^2`$. Both directions use the same function $`c`$.

**(f) Section 7.** The following is correct as far as I could check: the attributions to [2, Section 6] (Lemma 6, Propositions 14 and 16, up to F7), the definition in [3], the quotations from [4, Chapter 13] and [5], and what is said about [6] and quoted from there (the theorems of Rado and Horn, of Drury, and of Malliavin-Brameret and Malliavin), up to F8. To be changed: F1 to F8.

*Is Theorem A, or its difficult direction, already known?* As an equivalence I found it nowhere, and I found no converse of Bourgain's Lemma 6 outside this collection. The device of independent blocks is known (F2). The difficult direction is contained in the proof of Proposition X0 (F1). One reservation: I could not read [1], where according to the review (S) enters through a "Proposition 1", nor [4, Chapter 12] on tilde algebras. So I cannot exclude a related reduction there.

**Quoted theorems.** In Part A the text uses Hahn–Banach (in $`ℂ^F`$), Hoeffding's inequality and the theorem of Rado and Horn. Their hypotheses are satisfied where they are used.

**Sections 1 and 2.** The example after Theorem B is right: $`x_1\notin V`$ makes $`x_1+C_1`$ linearly independent, and $`S\le\pi/2<2`$. It is consistent with Theorem B, since $`K_1(\delta)>\delta^{-2}`$ in 4.5. The remaining case in the third bullet of Section 2 is described correctly: by Corollary B1 all other sets with $`S(\Lambda)=\infty`$ fail to have (S).

**Attempts to break the statements.**

* $`F=\emptyset`$, singletons, $`\Gamma_m=\{0\}`$, elements of order 2 and pairs $`\gamma,-\gamma`$ make no difference.
* *Large $`F`$.* Let $`F=𝔽_2^n\setminus\{0\}`$, let $`E`$ be a random subset of the group with $`2^{n-1}`$ elements, $`\nu=2\cdot1_E\,dx`$ and $`p=2\cdot1_E-1`$. Then $`p`$ has mean $`0`$, $`\|p\|_\infty=1`$ and $`\int p\,d\nu=1`$, and for large $`n`$ some $`E`$ gives $`\nu\in P_\delta`$. So $`N_\delta(F)=1`$ for $`n\ge n(\delta)`$, and these sets do not satisfy statement 2.
* *Independent sets over $`𝔽_2`$.* Here $`N_\delta\le\frac\pi2\delta`$, so the second condition in statement 2 holds, but $`S\le\frac\pi2`$ is bounded. This is no counterexample either, in agreement with Theorem A.

## 5. Second derivation of 2 ⇒ 1

It uses neither Lemma 3.3 nor the partition of Step 1. The constant is 4 in place of $`\pi`$.

Let $`F_m\subset\Gamma_m\setminus\{0\}`$ be as in statement 2 of Theorem A, $`G=\prod G_m`$, and $`\mu\in M_0(G)`$. Functions on $`G_m`$ are regarded as functions of $`x_m`$ on $`G`$. For $`\rho\in M(G)`$ put
```math
b_m(\rho)=\sup\Bigl\{\Bigl|\int p(-x)\,d\rho(x)\Bigr|:p\in C_{F_m},\ \|p\|_\infty\le1\Bigr\}.
```
This is a seminorm with $`b_m(\rho)\le\|\rho\|`$.

1. *Positive measures.* Let $`0\le\rho\in M_0(G)`$, $`\rho\ne0`$. The image of $`\rho/\|\rho\|`$ under $`x\mapsto-x_m`$ lies in $`P_{\delta_m}(G_m)`$ with $`\delta_m=\|\rho\|^{-1}\sup_{\Gamma_m\setminus\{0\}}|\hat\rho|\to0`$. So $`b_m(\rho)\le\|\rho\|\,N_{\delta_m}(F_m)\to0`$ by statement 2 of Theorem A and the monotonicity of $`N_\delta`$ in $`\delta`$.
2. *Multiplication by characters.* We have $`\chi=(1+\mathrm{Re}\,\chi)+i(1+\mathrm{Im}\,\chi)-(1+i)`$. The measures $`(1+\mathrm{Re}\,\chi)\rho`$ and $`(1+\mathrm{Im}\,\chi)\rho`$ are positive, and they are in $`M_0(G)`$, because their transforms are finite combinations of translates of $`\hat\rho`$. By item 1, $`b_m(\chi\rho)\to0`$, hence $`b_m(g\rho)\to0`$ for every trigonometric polynomial $`g`$.
3. *All $`\mu`$.* Write $`\mu=u|\mu|`$, $`|u|=1`$; $`|\mu|\in M_0(G)`$ by Lemma 3.4. For $`\eta>0`$ choose a trigonometric polynomial $`g`$ with $`\int|u-g|\,d|\mu|\le\eta`$. Then $`b_m(\mu)\le b_m(g|\mu|)+\eta`$. So $`b_m(\mu)\to0`$.
4. *One block.* The functional $`p\mapsto\int p(-x)\,d\mu=\sum\hat p(\gamma)\hat\mu(\gamma)`$ on $`C_{F_m}\subset C(G_m)`$ has the norm $`b_m(\mu)`$. Hahn–Banach, Riesz and a reflection give $`\rho_m\in M(G_m)`$ with $`\|\rho_m\|=b_m(\mu)`$ and $`\hat\rho_m=\hat\mu`$ on $`F_m`$. Convolve with $`k\in L^1(G_m)`$, $`\|k\|_1\le2`$, $`\hat k=1`$ on $`F_m`$. This gives $`h_m\in L^1(G_m)`$ with $`\hat h_m=\hat\mu`$ on $`F_m`$ and $`\|h_m\|_1\le2b_m(\mu)`$.
5. *Finitely many blocks.* Let $`I`$ be finite, $`a>0`$ and $`\|h_m\|_1\le a`$ for $`m\in I`$. Write $`h_m=\sum_{r=0}^3i^rh_m^{(r)}`$, where the $`h_m^{(r)}`$, $`0\le h_m^{(r)}\le|h_m|`$, are the positive and negative parts of $`\mathrm{Re}\,h_m`$ and $`\mathrm{Im}\,h_m`$. The functions $`u_m^{(r)}=a^{-1}h_m^{(r)}+1-a^{-1}\int h_m^{(r)}`$ are $`\ge0`$ and have mean $`1`$. Put
```math
H(x)=a\sum_{r=0}^3i^r\prod_{m\in I}u_m^{(r)}(x_m).
```
Then $`\|H\|_1\le4a`$. For $`\gamma\in\Gamma_m\setminus\{0\}`$, $`m\in I`$, the other factors contribute their mean $`1`$, so $`\hat H(\gamma)=\sum_ri^r(h_m^{(r)})^\wedge(\gamma)=\hat h_m(\gamma)`$. For $`l\notin I`$ we have $`\hat H=0`$ on $`\Gamma_l\setminus\{0\}`$.
6. *Summation.* Take consecutive finite intervals $`I_1,I_2,\dots`$ with $`2b_m(\mu)\le2^{-j}`$ for $`m\in I_j`$, $`j\ge2`$, and let $`H_j`$ be the function of item 5 for $`I_j`$ and $`a=2^{-j}`$ (for $`j=1`$ any admissible $`a`$). Then $`f=\sum_jH_j`$ converges in $`L^1(G)`$, and $`\hat f=\hat\mu`$ on $`\bigcup F_m`$. $`\square`$

A single product over all $`m`$ would not do, because an infinite product of densities can be singular. This is why finite intervals are needed here, as in the text.

## 6. Numerical tests

The programs are in `checks/finite-form-a/`. The first four use floating point arithmetic and mostly linear programs, the last one is exact. Numerical evidence is not proof; no verdict depends on these tests.

* `t1_invariance.py`: $`N_\delta(F)`$ for 14 random $`F\subset𝔽_2^3`$ and their images in $`𝔽_2^4`$, $`\delta\in\{0.05,0.2,0.5,0.8,1\}`$, from the extreme points of the unit ball of $`C_F`$ and one linear program for each. The two values differ by at most $`4\cdot10^{-16}`$. The bound $`N_\delta\le\min(1,\delta|F|,\delta S(F))`$, the monotonicity and the duality of Lemma 3.2: no violation.
* `t2_blocks.py`: (3.2) for 60 random real measures on products of 2 or 3 groups, no violation. The function $`H`$ of Section 5 in 200 random cases: coefficient error $`2.5\cdot10^{-16}`$, $`\|H\|_1\le1.54a`$ (proved: $`4a`$). Lemma 3.3 in 20000 random cases: ratio at most $`2.49`$; with rare large values in equidistributed directions $`3.14159`$.
* `t2b_extremal.py`: for $`F_1=F_2=𝔽_2^n\setminus\{0\}`$ and the values $`1`$ on $`F_1`$, $`-1`$ on $`F_2`$ each block has the norm $`1`$ and the union $`2-2^{1-n}`$ (found: 1, 1.5, 1.75 for $`n=1,2,3`$). So (3.2) is false with the constant $`1`$. For many blocks $`ℤ_q\setminus\{0\}`$ with equidistributed phases the ratio found is $`3.14146`$. It tends to $`\pi`$ when $`q`$ and then the number of blocks grow (short computation), so $`\pi`$ is the best constant.
* `t3_sidon_rank.py`: both inequalities of (6.1), and the measure $`\mu`$ of the second one with a true partition, for 60 random $`A\subset𝔽_2^n`$, $`n\le4`$, $`|A|\le8`$: no violation. The largest ratios of the two sides are $`0.5`$ and $`0.125`$, with $`S`$ formed for real coefficients.
* `t4_kernel.py`: the kernel of F8 for four dependent characters in $`ℤ\timesℤ_4`$; for $`N=14`$ its coefficients on $`F`$ are at least $`0.96`$.

## 7. Literature: what I read, and where

* L. Pigno, S. Saeki, Math. Z. 141 (1975): pages 83, 89, 90, 91, open scan of GDZ Göttingen. The announcement [3]: text returned by a search engine.
* [2], preprint IHES/M/85/11, February 1985: Sections 5 and 6 and the references, in the machine-read text that a search engine returned; many formulas are garbled.
* Review Zbl 0565.43006 of [1], complete, zbMATH Open.
* [4]: Chapter 13 (the passages on the tilde problem, on $`A(E)=B_0(E)`$ and on Sidon sets), machine-read text from a search engine.
* [5], manuscript of 23 May 1995 on the author's page: Section 2 (Lemma 2 to the remark after Proposition 5), Theorems 16 and 17 with proofs.
* K. J. Harrison, L. T. Ramsey, Colloq. Math. 69 (1995): Theorems 7, 8, 12, 13 with proofs, machine-read text from a search engine.
* R. C. Blei, Trans. Amer. Math. Soc. 193 (1974), DOI 10.1090/S0002-9947-1974-0340980-5: abstract, introduction and Theorem A, machine-read text, partly garbled.
* [6], arXiv:2606.06669v1, 4 June 2026: abstract, Section 1 and Theorem 4.1.
* Searches in zbMATH Open, arXiv and a general search engine for later work on (S), for a finite form, and for a converse of Bourgain's Lemma 6. The notion "Riesz set of type 0" occurs in one later paper, on vector measures (J. Math. Anal. Appl. 323 (2006), 1300–1310; I saw only the review). I found nothing on the question itself. "Not found" means: not found in the sources listed here.

Not accessible to me: [1] itself; [4, Chapter 12]; López–Ross, *Sidon Sets*, p. 165 (cited in [2] for the question); C. C. Graham, K. E. Hare, *Interpolation and Sidon Sets for Compact Groups* (2013).

**Refused requests.** The servers of the IHES and of the AMS refused the PDF files of [2] and [3].

## 8. Remarks on the work

The order of the work was: line-by-line check, literature, tests and second derivation first, then the two earlier notes and Audit B. From this later reading come F1, the first point of F5, the second point of F7, O5, and the pointer to the primary source in F3. I then checked F3 and F7 in the sources themselves.
