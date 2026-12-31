*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the texts. No human has checked it. The object is the audited version of `NOTE-BOUNDED-EXPONENT.md` (the note) and of `NOTE-BOUNDED-EXPONENT-2.md` (the supplement): Sections 0, 1 and 4 to 7 of the note, Section 4 of the supplement, the quoted facts, the logic of the whole and the literature. Its verdict on this part is VALID WITH MINOR FIXES: no error in a proof and no gap; the findings concern references, credits and what depends on what. F1, F2, F4, F6 and F9 are carried out in the published versions; for F5 the note now says that Corollary 1 gives no explicit bound; F7 is not about the two texts; for F8 the published version of `NOTE-FINITE-FORM.md` already names the paper of 1975, and a remark at reference 3 now points to it. The report used an earlier version of `NOTE-LAYERED-SETS.md`, which quoted the fact on sumsets from the first note; the published version proves it (Lemma 4.3), and F3 is carried out in this sense. Theorem E and Corollary E1 say the same in both versions, and the numbers of the other statements of that note which are named here did not change. Section 4.1 contains a second proof of the fact on layered sets that the note uses (Fact 2); no other auditor has read it. The report is on version 1 of the supplement; the published supplement follows version 2, and its head names the differences. sha256 of the original report: 45130fb6ab75f10703919632320f3f83c5955c0a1fbd8c0be02b6562c7f0b074.*

# Audit C of `NOTE-BOUNDED-EXPONENT.md` and `NOTE-BOUNDED-EXPONENT-2.md`: the logic of the whole

**Object.** The audited versions. All hashes were checked before reading.

| Name | File | sha256 |
|---|---|---|
| [M] | `NOTE-BOUNDED-EXPONENT.md` | fbd64c766b391fed31c0d4226f71329fcd08ddb77e912b11b1c71a6fca648f2f |
| [S] | `NOTE-BOUNDED-EXPONENT-2.md` | 26d9d6d7a7c7038d6f1cedf123635edcf373493f9b176f141b7bb519733e6442 |
| [FF] | `NOTE-FINITE-FORM.md`, audited version | b3968799a3fca0446f9fd810c0e641ac25ca03cdc623b1f65f802d78d98a10d8 |
| [LS] | an earlier version of `NOTE-LAYERED-SETS.md` | fe5ea540d0f2b870d8323764359cf6f997349127d17a39ce948899671042d746 |
| [TP] | `NOTE-TILDE-PROBLEM.md` | 3ca7758f884ffc7cbe12aa3f3214ede3d37266ebefb9c60abbacd30ed5470367 |

[N] is the first note on this problem, `NOTE-SETS-WITH-PROPERTY-S.md`. [LS] uses it.

**My part.** The logic of the whole; Sections 0, 1, 4, 5, 6, 7 of [M]; Section 4 of [S]; the three quoted facts; the literature.

**Independence.** I read no other report on these texts, and I did not open the author's test programs. I had audited [N] in part and [TP] before. The parts of them that are used here were read again.

**Result.** I found no error in any proof. Theorem 1 of [M] follows from Theorems 2 and 3 of [M] and the three quoted facts exactly as written. The three facts are proved in the quoted notes in the generality that is used. I checked these proofs down to the first note. The corrections (F1 to F4) concern references, credits and two passages on what depends on what. No formula, constant or logical step has to be changed.

Two more things:

* For the step that I find most critical (Fact 2, taken from an earlier version of [LS]) I give a second proof in Section 4.1. It uses (S) only through Fact 1, and from [LS] only one selection lemma and one counting argument, which is written out again.
* Theorems 2 and 3 of [M], and Proposition 1 and Lemmas 2 to 4 of [S], belong to the other auditors. Everything rests on them, so I also read them line by line, in three separate passes, and recomputed every constant. I found no error there either (3.9).

## 1. Verdicts

| Item | Verdict | Remarks |
|---|---|---|
| [M] Section 0, definition of (S), properties of $`N_\delta`$ | VALID | |
| Fact 1 ([FF], Lemma 3.1) | VALID | every discrete abelian group; $`\delta,\Phi`$ depend on $`\Lambda,c`$ only |
| [FF], Theorem A | VALID | used for Corollary 1 |
| Fact 2 ([LS], Theorem E and Corollary E1) | VALID | second proof in 4.1 |
| Fact 3 ([TP], Theorem R) | VALID | |
| [M] Section 1, Corollary 1 | VALID | remark F5 |
| [M] Lemma 4.1 | VALID | second proof in 4.2 |
| [M] Theorem 1 (Section 5) | VALID | |
| [M] Section 6 | VALID WITH MINOR FIXES | F3 |
| [M] Section 7 | VALID WITH MINOR FIXES | F1, F2 |
| [S] Section 4 (second proof of Theorem 1) | VALID | F4 concerns the introduction of [S] |
| Not my part, but read and recomputed: Theorems 2 and 3 of [M] with their lemmas; Proposition 1, Lemmas 2, 3, 4 of [S] | VALID | 3.9 |
| **My part as a whole** | **VALID WITH MINOR FIXES** | |

There is no gap.

## 2. Findings

**F1 (minor). [M], Section 7, bullet on Lemma 4.1: a reference that does not exist.**

*Place.* "Both are special cases of a theorem of Pisier, which is Proposition 9 in the draft of [TP] that I have read."

*What is wrong.* [TP] has no Proposition 9. A reader cannot find the theorem.

*Corrected text.* "Both are special cases of a theorem of Pisier: a set $`\Lambda\subset\Gamma\setminus\{0\}`$ is a Sidon set if there is $`\varepsilon>0`$ such that every finite $`A\subset\Lambda`$ contains a quasi-independent set with at least $`\varepsilon|A|`$ elements. It is Theorem 4, (3) $`\Rightarrow`$ (1), in Bourgain's preprint IHES/M/85/11; see also G. Pisier, *Arithmetic characterizations of Sidon sets*, Bull. Amer. Math. Soc. 8 (1983), 87–89 (quoted from [TP], Section 9). Over $`𝔽_p`$ the criterion is older; the sources are in Sections 5 and 9 of [TP]."

**F2 (minor, credit). [M], Summary and Section 7: the source of the question and the earlier results for the same groups are not named.**

*What is wrong.* The text says that the question of Pigno and Saeki has a positive answer for these groups, but it cites no paper of Pigno and Saeki. It refers to Section 7 of [FF] for the history. There only the announcement of 1973 is cited, not the paper of 1975 in which the question is asked. ([TP], Section 9, does cite it with the page.) Also missing is what was known for all sets with (S) in exactly this class of groups.

*Corrected text, as a new first bullet of Section 7.* "*The question.* L. Pigno and S. Saeki, *Fourier–Stieltjes transforms which vanish at infinity*, Math. Z. 141 (1975), 83–91. (S) is property (α) there (p. 90), and Remark (1) on p. 91 reads: 'We do not know whether or not property (α) characterizes Sidon sets if $`G`$ is compact.' J. Bourgain worked on the question in *Some properties of sets satisfying* $`A(E)=B_0(E)`$, Bull. Soc. Math. Belg. Sér. B 36 (1984), 171–191, and in Section 6 of the preprint IHES/M/85/11 (Lecture Notes in Math. 1153 (1985), 96–127). According to the review Zbl 0565.43006 the first paper contains, for $`G`$ of bounded order, that is for the groups of Theorem 1, the estimate $`d(F)\ge\exp\exp(c(\log|F|)^{1/2})`$ for the arithmetical diameter of all large finite subsets $`F`$ of a set with (S). The bound $`|\Lambda\cap W|\le C(1+\log|W|)^2`$ for finite subgroups $`W`$ is Theorem 2 of [TP]. Theorem 1 contains both for these groups."

**F3 (minor). [M], Section 6, "Dependence on other texts": the chain of proofs is not complete.**

*What is wrong.* The proof of Fact 2 in [LS] itself uses two results of the first note [N]: Lemma 1 (this is Fact 1) and Corollary C (no large sumsets), which follows from Theorem A of [N] for $`r=2`$. [M] mentions the fact on sumsets but not where it is proved. Moreover the version of [LS] that I had is not final. Theorem 1 is only as complete as this chain, so a reader must be able to follow it. When the final version of [LS] is public, its Corollary E1 has to be compared with Fact 2 once more.

*Corrected text.* Replace the sentence on Fact 2 by: "Fact 2 is the deepest of them. Its proof in Sections 2 to 5 of [LS] uses a counting theorem for linear equations in free sets, which is proved there, and the fact that a set with $`A(\Lambda)=B_0(\Lambda)`$ contains no large sumsets. The latter is Corollary C of the first note [N], `NOTE-SETS-WITH-PROPERTY-S.md`; it is deduced there from Theorem A of [N] for $`r=2`$ (Sections 3 to 5 of [N])."

**F4 (minor). [S], "Purpose", last sentence: it describes the second proof wrongly.**

*Place.* "The result is a second proof of the step 'Theorem 2 and Theorem 3 of [D] imply Theorem 1 of [D]' for composite exponents."

*What is wrong.* Section 4 of [S] does not use Theorem 3. It proves Theorem 1 again. But the second proof is not independent of the first one, and the reader should know this.

*Corrected text.* "The result is a second proof of Theorem 1 of [D]. It shares with the first proof the variational argument of Section 2 of [D] (Fact 0), the three quoted facts and Lemma 4.1 of [D]. Theorem 3 of [D] is replaced by Lemmas 2, 3 and 4."

**F5 (remark). Corollary 1 gives no explicit $`S_0`$.** The proof is by contradiction, so it says nothing on the size of $`S_0`$. One sentence would be fair. A direct proof seems possible: apply the proof of Theorem 1 to $`F`$ itself, with the hypothesis $`N_\delta(F)\le c(\delta)`$ in place of Fact 1 and with $`\Phi=\emptyset`$. The proof of Fact 2 in 4.1 below uses (S) only through Fact 1, so its constants would depend only on the function $`c`$ and on $`L`$.

**F6 (remark). A consequence that is not stated.** Since $`A(\Lambda)\subset B_0(\Lambda)\subset B(\Lambda)\cap c_0(\Lambda)`$, Theorem 1 also settles the tilde problem for all groups of bounded exponent. [TP] has it for vector spaces over $`𝔽_p`$ only. Possible text for Section 6: "If $`A(\Lambda)=B(\Lambda)\cap c_0(\Lambda)`$, then $`A(\Lambda)=B_0(\Lambda)`$. So Theorem 1 contains a positive answer to the tilde problem for all groups of bounded exponent. For vector spaces over $`𝔽_p`$ this is Theorem 1 of [TP]."

**F7 (wording of the announcement, not of [M]).** A description of the result that I was given speaks of "Fourier–Stieltjes transforms which tend to 0 at infinity on Lambda". This describes $`B(\Lambda)\cap c_0(\Lambda)`$, the tilde algebra, and not $`B_0(\Lambda)`$. [M] has the right definition: $`\hat\mu\in c_0(\Gamma)`$, on the whole group. With the other wording the statement would still be true, but it would be the weaker theorem of F6, and the reference to Pigno and Saeki would be wrong. For the same reason the tilde property is the *stronger* hypothesis, not the weaker one.

**F8 (cosmetic). [FF], Section 7, reference 3.** Add the paper of 1975 with p. 91, because the question is asked there. The statement that the name "Riesz sets of type 0" comes from the announcement of 1973 is correct.

**F9 (cosmetic). [S], references to working files.** The audited version of [S] cites three texts under names that a reader cannot find. Replace them by the titles of the published notes. The proof does not need the Proposition 3.1 that is cited there.

## 3. Line by line

### 3.1 Sections 0 and 1 of [M]

* *Definition of (S).* It is used throughout with $`\hat\mu\in c_0(\Gamma)`$. This is property (α) of Pigno and Saeki, which I read at the source: "We call $`E`$ a Riesz set of type 0 if $`M_0(G)^\wedge|_E=M_a(G)^\wedge|_E`$" (p. 90). The question is Remark (1) on p. 91. Bourgain uses the same definition in Section 6 of the preprint, and so does the review of his paper of 1984.
* *$`N_\delta(F)`$ depends only on $`F\subset\langle F\rangle`$.* The image of $`\nu\in P_\delta(G)`$ in the dual $`H`$ of $`\langle F\rangle`$ has the coefficients $`\hat\nu|_{\langle F\rangle}`$. Conversely a measure in $`P_\delta(H)`$ has an invariant lift to $`G`$, whose coefficients vanish outside $`\langle F\rangle`$. Correct.
* *$`F_A`$.* It is convex with $`F_A(0)=0`$ and $`F_A'(0)=\int X_A=0`$, because $`0\notin A`$. So it is nonnegative and nondecreasing on $`[0,\infty)`$. Correct.
* *$`d\ge\log2`$.* $`A`$ contains a nonzero element. Correct.
* *The converse of Theorem 1* is in Pigno and Saeki, p. 90, and is proved in Section 1 of [TP].

### 3.2 Section 5 of [M]

*Order of the choices.*

| Step | Chosen | Depends on |
|---|---|---|
| 1 | $`s_0=\frac1{64\,\Omega(N)\log N}`$, $`\kappa=(s_0/3)^{1/2}`$ | $`N`$ |
| 2 | $`\delta,\Phi`$ from Fact 1 for $`\kappa/17`$ | $`\Lambda,\kappa`$ |
| 3 | $`\rho=\kappa^2e^{-L_\delta}`$ | $`N,\kappa,\delta`$ |
| 4 | $`c,C`$ from Theorem 3 | $`N,\rho`$ |
| 5 | $`K_*=K(\Lambda,C+1)`$ from Fact 2 | $`\Lambda,C`$ |
| 6 | $`K_0=\max(1/\rho,K_*/c)`$ | $`\rho,c,K_*`$ |
| 7 | $`A_0`$, then $`A`$ and $`K`$ | everything above |

There is no circle. Inside its proof Fact 2 uses another pair $`\delta',\Phi'`$, chosen for another constant. This pair does not enter steps 1 to 4.

* *(5.1).* As $`3\kappa^2=s_0`$, the hypothesis of Theorem 2 is $`F_A(s_0)\le\rho\log|\langle A\rangle|`$. It would give $`N_\delta(A)\ge\kappa/16`$, but $`N_\delta(A)\le\kappa/17`$. The inequality is strict.
* *The maximal ratio is attained.* $`A_0`$ has finitely many nonempty subsets, and $`\log|\langle A\rangle|\ge\log2`$ for each of them since $`0\notin A_0`$. For the maximal $`A`$ we have $`K>K_0`$.
* *(1.1) for all subgroups $`U\subset\langle A\rangle`$.* If $`A\cap U\ne\emptyset`$, it is one of the subsets that were compared, and $`\langle A\cap U\rangle\subset U`$. So $`|A\cap U|\le K\log|\langle A\cap U\rangle|\le K\log|U|`$. If $`A\cap U=\emptyset`$, in particular if $`U=\{0\}`$, there is nothing to prove.
* *Theorem 3 can be applied:* $`K>K_0\ge1/\rho`$, (1.1), and $`F_A(s_0)>\rho\log|\langle A\rangle|`$ by (5.1).
* *Theorem 3 and Fact 2 fit exactly.* Both use the same definition of quasi-independence modulo $`V`$. $`V`$ is finite, as a subgroup of the finite group $`\langle A\rangle`$. Quasi-independence modulo $`V`$ makes the cosets $`x_i+V`$ distinct. Fact 2 counts points of $`\Lambda`$, not of $`\Lambda'`$, and $`|\Lambda\cap(x_i+V)|\ge|A\cap(x_i+V)|\ge cK>cK_0\ge K_*`$. So all $`m`$ elements are counted.
* *The end.* $`m\le\frac1{C+1}\log|V|\le\frac C{C+1}m<m`$, because $`m\ge1`$. For $`V=\{0\}`$ the first inequality gives $`m\le0`$.
* *Finitely many elements.* $`K_0\ge1`$ because $`\rho<1`$, so Lemma 4.1 applies to $`\Lambda'`$. The bound $`n+(1+n)S`$ for the elements of $`\Phi`$ and for $`0`$ is right, since every coefficient of $`q`$ is at most $`\|q\|_\infty`$ in modulus.

### 3.3 Lemma 4.1

* *Greedy choice.* $`A_s=\{|c_g|\ge s\}`$ is an initial segment. By induction $`E\cap A_s`$ generates $`\langle A_s\rangle`$, so $`|\langle A_s\rangle|\le N^{|E\cap A_s|}`$ and $`|A_s|\le D\log|\langle A_s\rangle|\le D\log N\,|E\cap A_s|`$. Integration over $`s`$ gives the first inequality.
* *Extension of characters.* $`q_i\ge2`$ because $`g_i\notin W_{i-1}`$. A character of $`W_{i-1}`$ has exactly $`q_i`$ extensions to $`W_i`$; their values at $`g_i`$ are the solutions $`z`$ of $`z^{q_i}=x(q_ig_i)`$, that is $`\zeta\eta`$ with $`\eta\in U_{q_i}`$.
* *Independence.* $`x_{i-1}`$ is a function of $`\omega_{g_1},\dots,\omega_{g_{i-1}}`$ by the fixed rule. So $`\omega_{g_i}`$ is independent of it, and $`\omega_{g_i}c_{g_i}\zeta`$ has a uniformly distributed argument. The mean of $`\max_\eta\mathrm{Re}(\omega\eta)`$ is $`\frac q\pi\sin\frac\pi q\ge\frac2\pi`$.
* *$`x_n`$ is realised by a point of $`G`$,* since every character of a subgroup of $`\Gamma`$ extends to $`\Gamma`$. The later choices do not change the values at the earlier $`g_i`$.
* *Fact 3* is needed for all $`c\inℂ^A`$, and the estimate is proved for all of them. Here $`\alpha=\frac2{\pi D\log N}<1`$.
* *Infinite sets.* The bound $`4\alpha^{-4}`$ does not depend on $`A`$. By the definition in Section 0 an infinite set is a Sidon set if the constants of its finite subsets are bounded. So $`\Lambda'`$ is a Sidon set.

### 3.4 Fact 1, Theorem A of [FF] and Corollary 1

*Fact 1.* I checked the proof of Lemma 3.1 in [FF] line by line.

* The polynomials $`G_j\ge0`$ satisfy $`\|\hat G_j-\hat G_{j-1}\|_\infty\le\delta_j\|G_{j-1}\|_A`$. So the $`\hat G_j`$ converge uniformly on $`\Gamma`$, and the weak* limit $`\mu`$ has $`\hat\mu\in c_0(\Gamma)`$.
* The translation $`t_j`$ exists because the double integral equals $`\hat G_{j-1}(0)\int g_jp_j`$.
* The lower bound $`\frac34c-\frac14c`$ is right: $`\hat G_{j-1}(0)\ge\frac34`$, and the later changes sum up to at most $`\frac14c`$.
* The contradiction uses that the $`F_j`$ are disjoint and that trigonometric polynomials are dense in $`L^1(G)`$.

Nothing is assumed about $`G`$; it need not be metrizable. $`\delta`$ and $`\Phi`$ depend on $`\Lambda`$ and $`c`$ only.

*Theorem A.* Lemmas 3.2, 3.3 (constant $`\pi`$) and 3.4 are correct. In 2 $`\Rightarrow`$ 1, Step 1 reduces complex measures to positive ones by a partition into sets where $`u=d\mu/d|\mu|`$ is almost constant. For $`\lambda\ge0`$ the numbers $`d_m`$ tend to $`0`$ because the sets $`\Gamma_m\setminus\{0\}`$ are disjoint in $`\bigoplus\Gamma_m`$. Step 2 sums over blocks. Both are correct.

*Corollary 1.* If it fails, there are $`F_m\subset\Gamma_m\setminus\{0\}`$ with $`S(F_m)\to\infty`$ and $`N_\delta(F_m)\le c(\delta)`$ for all $`m`$ and $`\delta`$. Then $`\limsup_mN_\delta(F_m)\le c(\delta)\to0`$, which is statement 2 of Theorem A. So $`\bigcup F_m\subset\bigoplus\Gamma_m`$ has (S) and is not a Sidon set. The sum has exponent dividing $`N`$. This contradicts Theorem 1. Correct.

### 3.5 Fact 2

*Statement.* Corollary E1 of [LS] is word for word what [M] uses: $`W`$ finite, $`X`$ finite and quasi-independent modulo $`W`$, $`L\ge1`$, $`K`$ depends on $`\Lambda`$ and $`L`$ only, any discrete abelian group.

*Proof.* I read Sections 0 to 5 of [LS] twice line by line.

* *Lemma 2.1 ($`m`$-free subsets).* At each step $`q`$ becomes finite or is replaced by a proper divisor. So there are at most $`2+\lfloor\log_2m\rfloor`$ steps, and each of them keeps the square root of the number of elements. The final choice of $`h_1,\dots,h_d`$ excludes all relations. Correct.
* *Lemma 2.2.* The moments and the count of quadruples (three pairings, by (F1) with $`m\ge2`$) are correct.
* *Theorem 3.2.* I checked the order $`\eta_1\to\theta_2\to\theta_3\to d`$ in 3.2, the count of the histories, the comparison (3.6) modulo $`q'`$ with $`2(k+1)\le m`$, and the final count $`k=|N^*|+\sum|\mathrm{supp}\,n^{(i)}|`$. In 3.3 the induction runs over the number of different sets, and $`2^{s'}p+2\le2^sa+2\le m`$ is what is needed. Correct.
* *Lemma 4.1.* The approximation by polynomials (Hahn–Banach), the change of at most $`r_02^{r_0}\eta_0`$, and the blocks are correct. For each $`x`$ there is an active block because $`\alpha_x-\beta_x=\pm1`$ is not divisible by the type.
* *Section 5.* The order of the constants is $`A,c_*\to\delta,\Phi\to m,\theta,d_0\to M\to d\to d_1\to K`$. $`M`$ does not depend on $`d`$; this is essential for (5.1), and it is true. The final comparison is $`\frac1{16}`$ against $`\frac1{24}`$. Correct.

*What it rests on.* Corollary C of [N] (no sumsets $`A_1+A_2`$ with large $`A_1,A_2`$). I read its proof and the proof of Theorem A of [N] for $`r=2`$ again: correct. Nothing in this chain uses a result of [M].

*Second supports.* Over $`𝔽_2`$, Theorem B of [FF] proves the same without [N]. I read Section 4 of [FF] line by line and found no error. The remark in Section 6 of [M] is right: Corollary B1 with $`\varepsilon<\log2/C`$ gives $`m\le\varepsilon\dim V\le\varepsilon Cm/\log2<m`$. For all groups see 4.1 below.

### 3.6 Fact 3

The statement in [M] is Theorem R of [TP] with $`\alpha`$ for $`\kappa`$. The proof is correct, including the two delicate places. For $`g'=-g\in A`$ the term $`m=-e_{g'}`$ disappears because $`k_b(-e_{g'})=0`$. If $`2g=0`$, then $`m=e_g`$ and $`m=-e_g`$ both represent $`g`$, and again only $`m=e_g`$ contributes. The theorem holds for every discrete abelian group, and $`0\notin A`$ is needed and assumed.

### 3.7 Section 4 of [S]

*Order of the choices.* $`N\to e,M_N,\eta,\kappa,c_*\to`$ (Fact 1) $`\delta,\Phi\to\varepsilon_1,\rho_*\to`$ (Lemma 4, all primes $`p\mid N`$) $`c,K_1\to L=\max(1,2/c)\to`$ (Fact 2) $`C`$. There is no circle.

* *Identities.* $`s_*=6\kappa^2/\eta=1/(8\log N)\le1/(8\log p)`$ and $`\rho_*=\varepsilon_1\eta/(6\kappa^2)=\frac\eta6e^{-L_\delta}`$.
* *$`W`$ and (2.1).* The maximum over subgroups $`Y\ne\{0\}`$ is at least the ratio of $`A_0`$, so $`K>C`$. $`A\cap Y=A_0\cap Y`$ for $`Y\subset W`$.
* *(4.2).* (b) and (c) of Lemma 2, with $`\eta K'=2^{-e}K`$ and $`\log|W'|\le\log|W|`$.
* *(4.3) and $`\eta K'\le K_Z\le K'`$.* Both follow from (4.2) and $`d_Z\le\log|W'|`$.
* *Few relations.* $`A'\subset\Lambda_0`$ is finite and nonempty. Proposition 1 with (4.3) gives $`N_\delta(A')\ge\frac\kappa{14}\sqrt\eta=2c_*>c_*`$.
* *Many relations.* $`s'=3\kappa^2K'/K_Z\le s_*/2\le K'/2`$, so Lemma 3 applies. The first term is at most $`\frac{s_*^2}{8K'}d_Z\le\frac{\varepsilon_1}8d_Z`$. Then $`𝔼|C_{s_*}|\ge\frac{\varepsilon_1K'd_Z}{2s'}\ge\rho_*K'd_Z\ge\rho_*|A'|`$.
* *Hypotheses of Lemma 4* for $`V\subsetneq W'`$, $`A'`$, $`K'`$: (a) is (a) of Lemma 2, (b) and (c) are (4.2), (d) was just shown, and $`K'\ge K_1`$ by the choice of $`C`$.
* *Conclusion.* The $`x_j`$ are independent modulo $`V'`$ over $`𝔽_p`$, so they are quasi-independent modulo $`V'`$. $`m\le\frac1L\log|V'|\le\frac c2\log|W'|<c\log|W'|\le m`$, because $`\log|W'|>0`$.

So Proposition 1, Lemmas 2, 3, 4 and Fact 2 give Theorem 1 again.

### 3.8 Sections 6 and 7 of [M]

* *"Settled".* The two sentences are exactly Theorem 1 with its converse, and Corollary 1.
* *"Not settled".* The three places where the exponent enters are named correctly. I found no fourth one, apart from the finiteness of $`\langle A\rangle`$, which the text mentions.
* *Section 7, "New in this text".* The claims are relative to the scheme of the author of [FF] and are not too strong. The sources that I could read contain no earlier version of Theorems 2 and 3.
* Corrections: F1, F2, F3.

### 3.9 Theorems 2 and 3 of [M], Sections 1 to 3 of [S] (not my part)

These are the places where an error would be fatal. I recomputed each of them and found them correct.

* *Lemma 2.1.* $`f`$ is orthogonal to all functions that are constant on the cosets of $`U_M^\perp`$. So $`(1+f)\nu^M`$ has exactly the same active coefficients. The linear term $`\ell`$ vanishes because $`\nu^M`$ is optimal and $`\ell`$ is linear over $`ℝ`$.
* *Lemma 2.2.* $`q_h\ge0`$ by (a), so Fatou's lemma can be used. $`𝔼_\xi\|H_\xi-𝔼_M(H_\xi)\|^2=\kappa^2hd(1-\omega(M))`$ is right for complex coefficients.
* *(2.5), (2.6).* The relative entropy of $`\nu_2`$ is $`2D_M+\sum_E\nu(E)\log\frac1{\nu(E)}`$, with at most $`|U_M|`$ cosets. In Lemma 2.3 $`\theta\delta^2-\theta^2=\delta^4/4`$.
* *Section 2.5.* The two variances, Young's inequality with the exponents $`\frac32`$, and the sum $`L_\delta(4y(t)d+F(3\kappa^2))`$ are right. Then $`4y(1)\le\beta(e^{L_\delta}-1)\le\kappa^2`$, and the expected norm is at most $`4\kappa d`$. So the lower bound $`\kappa/16`$ does not depend on $`\delta`$.
* *Section 3.* Correct are (ii) to (iv) and (3.1) for the chain; the order of the layers in Lemma 3.2; the choice of the layer with $`\frac1{2s}=32\,\Omega\log N`$; the conditioning on $`R`$ and its times in Lemma 3.3; $`4\Omega\log N\cdot4s=\frac14`$; $`|A^3|\ge4cN\,KD`$; $`m\ge D/C`$.
* *[S], Proposition 1.* The coefficients of $`\nu_{(M)}`$ vanish on $`V\setminus\{0\}`$ and are at most $`\delta`$ outside $`V`$. Fact 0 holds for families with repetitions, since only $`|I|=K_Zd_Z`$ and $`a_i\ne0`$ are used.
* *[S], Lemmas 2 to 4.* $`|A\cap T_e|\le2^{-e-1}Kd`$ contradicts $`|A\cap T_e|\ge2^{-e}Kd`$. At most one $`b`$ absorbs $`a`$, and this gives (3.3). In (iii) of Lemma 4 $`u\log p\le\frac14`$ and $`4\log p/H=\frac\rho4`$.

## 4. Second derivations

### 4.1 Fact 2 from Fact 1

I find Fact 2 the most critical step. It is the deepest quoted result, I had it only in an earlier version, and both proofs of Theorem 1 need it. The following proof uses Fact 1, Lemma 2.1 of [LS], the central limit theorem, the box theorem of Erdős and the sunflower lemma. It does not use [N], nor Theorem 3.2 and Lemma 4.1 of [LS]; only for three or more sets the counting in Step F follows [LS], 3.3. The measures are explicit.

**Claim.** *Let $`\Lambda`$ have (S) and $`L\ge1`$. There is $`K`$ such that $`\log|V|>L|X|`$ whenever $`V`$ is a finite subgroup, $`X\ne\emptyset`$ is finite and quasi-independent modulo $`V`$, and $`|\Lambda\cap(x+V)|\ge K`$ for all $`x\in X`$.* Applied to the elements $`x`$ counted in Fact 2, this is Fact 2.

*Notation.* $`\psi(u)=u/\max(1,|u|)`$, a map with Lipschitz constant $`1`$; $`u^{(1)}=u`$, $`u^{(-1)}=\bar u`$. For $`w\in\{-1,0,1\}^H`$ let $`|w|=\sum|w_h|`$ and $`\langle w\rangle=\sum w_hh`$. For "$`m`$-free of type $`q`$", (F1) and (F2) see [LS], Section 2. For finite $`H,H'\subset V`$ let $`\mathrm{ov}(H,H')`$ be the maximum of $`|(H+v)\cap eH'|`$ over $`v\in V`$, $`e=\pm1`$.

**Step A: no large sumsets.**

*Lemma G.* For $`\delta\in(0,1)`$ there is $`k(\delta)`$ such that $`N_\delta(\{b_j+b'_l:j,l\le k\})\ge\frac1{16}`$ whenever $`k\ge k(\delta)`$ and $`B=\{b_1,\dots,b_k,b_1',\dots,b_k'\}`$ is quasi-independent with $`2k`$ elements.

*Proof.* On $`𝕋^k\times𝕋^k`$ with coordinates $`(z,y)`$ let $`\theta_{jl}=e^{2\pi ijl/k}`$ and
```math
S_j=k^{-1/2}\sum_l\theta_{jl}y_l,\qquad P=\sum_{j,l}\theta_{jl}z_jy_l=k^{1/2}\sum_jz_jS_j,\qquad d\sigma=\prod_j\bigl(1+\mathrm{Re}(z_j\psi(S_j))\bigr)dz\,dy .
```
The matrix $`k^{-1/2}(\theta_{jl})`$ is unitary, so $`\sum_j|S_j|^2=k`$ and $`|P|\le k^{3/2}`$. $`\sigma`$ is a probability measure, and
```math
\int P\,d\sigma=\tfrac12k^{1/2}\sum_j𝔼\min(|S_j|,|S_j|^2)\ge\tfrac14k^{3/2},
```
because $`\min(t,t^2)\ge t^2-\frac14t^4`$, $`𝔼|S_j|^2=1`$ and $`𝔼|S_j|^4\le2`$.

All coefficients $`\hat\sigma(a,v)`$, $`(a,v)\ne0`$, are at most $`\delta`$ in modulus if $`k`$ is large. They vanish unless $`a\in\{-1,0,1\}^k`$. Let $`J=\mathrm{supp}\,a`$. For $`J=\emptyset`$ the coefficient is $`0`$. In general it is $`2^{-|J|}\,𝔼\,\bar y^v\prod_{j\in J}\psi(S_j)^{(a_j)}`$, which is small if $`2^{-|J|}\le\delta`$. Let $`|J|`$ be smaller than this. If $`v_l\ne0`$ for some $`l`$, we may subtract from the product its mean over $`y_l`$. A change of $`y_l`$ changes each $`S_j`$ by at most $`2k^{-1/2}`$, so the coefficient is at most $`2|J|k^{-1/2}`$. If $`v=0`$, use $`𝔼 S_i\overline{S_j}=\delta_{ij}`$ and $`𝔼S_iS_j=0`$. By the central limit theorem $`(S_j)_{j\in J}`$ tends to independent complex Gaussian variables $`g_j`$, uniformly in $`J`$, and $`𝔼\psi(g_j)=0`$ by rotation invariance.

*Transfer to $`G`$.* For $`\tau\in𝕋^B`$ and $`w=(z,y)`$ let
```math
N^\tau(g)=\int\prod_{b\in B}\bigl(1+\mathrm{Re}(b(g)\tau_b\overline{w_b})\bigr)d\sigma(w)=\sum_{n\in\{-1,0,1\}^B}2^{-|n|}\tau^n\hat\sigma(n)\,\langle n\rangle(g)\ \ge0 .
```
$`B`$ is quasi-independent, so $`\int N^\tau=1`$, and by (0.2) of [LS] all other coefficients are at most $`\delta`$. Let $`p^\tau(g)=P((\tau_bb(g))_b)`$; its norm is at most $`k^{3/2}`$, and its spectrum is in $`\{b_j+b'_l\}`$. In the mean over $`\tau`$ only $`n=-(e_j+e_l')`$ contributes to $`\int p^\tau N^\tau`$. So the mean is $`\frac14\int P\,d\sigma\ge\frac1{16}k^{3/2}`$. $`\square`$

*Consequence: there is $`s\ge2`$, depending only on $`\Lambda`$, such that $`\Lambda`$ contains no $`A_1+A_2`$ with $`|A_1|,|A_2|\ge s`$.* Let $`\delta,\Phi`$ be as in Fact 1 for $`c=\frac1{17}`$, $`k=k(\delta)+|\Phi|`$, $`s=3^{2k+1}`$. A maximal quasi-independent set $`M\subset A_2`$ satisfies $`|A_2|\le3^{|M|}`$; let $`B'\subset M`$ have $`k`$ elements. A maximal $`B_1\subset A_1\setminus B'`$ with $`B_1\cup B'`$ quasi-independent satisfies $`|A_1|\le3^{|B_1|+k}`$, so it has at least $`k`$ elements; keep $`k`$ of them. The $`k^2`$ sums are distinct and different from $`0`$, and at most $`|\Phi|`$ of them lie in $`\Phi`$. Delete $`|\Phi|`$ elements of $`B_1`$, among them all that occur in such sums, and $`|\Phi|`$ elements of $`B'`$. The remaining grid contradicts Lemma G and Fact 1.

**Step B: constants.** Let $`A=(8(L+4))^{1/2}`$, $`\kappa_0=\frac1{2\sqrt e}`$, $`c_*=\frac{3\kappa_0}{32A}`$. Let $`\delta,\Phi`$ be as in Fact 1 for $`c_*`$, and $`s`$ as in Step A. Choose in this order

1. $`h_0`$ with $`2^{-h_0}\le\delta`$, and $`q_0`$ with $`h_02^{-q_0}e^{2h_0+h_0^2/2}\le\delta/2`$;
2. $`\eta=\frac12\delta q_0^{-h_0}`$, $`n_0=h_0q_0`$ and $`m=2^{n_0}n_0+2`$;
3. $`D\ge4`$ with $`q_0\,q_0!\,D^{-1/2}\le\delta/2`$ and $`D\ge D_0(n,s,\eta)`$ (Step F) for $`2\le n\le n_0`$;
4. $`K_1\ge D`$ with $`K_1^{s-1}\ge16D^{2s}`$, and $`K=K_0(m,K_1)+|\Phi|+1`$ with $`K_0`$ from Lemma 2.1 of [LS].

Suppose that the claim fails for this $`K`$ with $`V`$ and $`X`$, so $`|V|\le e^{L|X|}`$.

**Step C: selection.** By Lemma 2.1 of [LS] there are for $`x\in X`$ a set $`H^1_x\subset V`$ and $`v_x\in V`$ with $`|H_x^1|=K_1`$, $`x+H_x^1\subset\Lambda\setminus(\Phi\cup\{0\})`$ and $`H_x^1-v_x`$ $`m`$-free. Let $`H_x\subset H^1_x`$ be independent random subsets, uniformly distributed among those with $`D`$ elements.

*For each $`x`$ the expected number of $`x'\ne x`$ with $`\mathrm{ov}(H_x,H_{x'})\ge s`$ is at most $`\frac1{16}`$.* If the overlap is at least $`s`$, there are $`S\subset H_x`$ with $`s`$ elements, $`e=\pm1`$ and $`z\in V`$ with $`z+eS\subset H_{x'}`$. Fix $`S\subset H_x^1`$ and $`e`$. At most $`s-1`$ indices $`x'`$ have a translate $`z+eS\subset H^1_{x'}`$: with $`s`$ indices $`x_i'`$ and translates $`z_i`$, the set $`\Lambda`$ would contain $`\{x'_i+z_i\}+eS`$, and the $`x'_i+z_i`$ are distinct because the $`x_i'`$ are distinct modulo $`V`$. For each such $`x'`$ there are at most $`K_1`$ values $`z`$. As $`P(S\subset H_x)\le(D/K_1)^s`$, the expectation is at most
```math
2\binom{K_1}s(s-1)K_1\Bigl(\frac D{K_1}\Bigr)^{2s}\le D^{2s}K_1^{1-s}\le\tfrac1{16}.
```
So with probability at least $`\frac78`$ at most $`\frac14|X|`$ pairs $`\{x,x'\}`$ have an overlap $`\ge s`$.

*Norm.* Let $`\varepsilon_{xh}=\pm1`$ be independent random signs and $`S_x=D^{-1/2}\sum_{h\in H_x}\varepsilon_{xh}h`$. Hoeffding's inequality for the real and the imaginary part gives $`P(|S_x(g)|\ge u)\le4e^{-u^2/4}`$, so $`𝔼e^{|S_x(g)|^2/8}\le5`$. The $`|S_x|`$ take on $`G`$ at most $`|V|`$ different systems of values. Hence $`\sum_x|S_x|^2>A^2|X|`$ somewhere with probability at most $`|V|\,5^{|X|}e^{-A^2|X|/8}\le e^{(\log5-4)|X|}<\frac14`$. Otherwise $`\sum_x|S_x|\le A|X|`$ on $`G`$.

Fix a choice for which both events occur, and delete one element of each pair with overlap $`\ge s`$. This leaves $`X'`$ with $`|X'|\ge\frac34|X|`$, overlaps smaller than $`s`$, and $`\sum_{x\in X'}|S_x|\le\frac43A|X'|`$.

**Step D: measures.** Let $`H^\circ_x=H_x-v_x`$, with the signs carried over, and
```math
\varphi_x^\circ=\kappa_0\,\mathrm{Im}\prod_{h\in H_x^\circ}\bigl(1+iD^{-1/2}\varepsilon_h\mathrm{Re}\,h\bigr)=\kappa_0\sum_{|w|\text{ odd}}\pm(4D)^{-|w|/2}\varepsilon^w\langle w\rangle,\qquad\varphi_x=v_x\varphi_x^\circ .\qquad(4.1)
```
$`\varphi^\circ_x`$ is real, and $`|\varphi_x^\circ|\le\kappa_0(1+\frac1D)^{D/2}\le\frac12`$. For $`t\in𝕋^{X'}`$ let
```math
p^t=\sum_{x\in X'}\sum_{h\in H_x}t_x\varepsilon_{xh}(x+h),\qquad N^t=\prod_{x\in X'}\bigl(1+\mathrm{Re}(t_x\,x\,\varphi_x)\bigr)>0 .
```
Then $`\|p^t\|_\infty\le\frac43A\sqrt D|X'|`$, and the spectrum of $`p^t`$ lies in $`\Lambda\setminus(\Phi\cup\{0\})`$. As the spectrum of $`\varphi_x`$ is in $`V`$, $`\int N^t=1`$.

By (F1) the only $`w`$ with $`\langle w\rangle=h\in H_x^\circ`$ is the unit vector at $`h`$, and also its negative if $`q=2`$. So the coefficient of $`\varphi_x`$ at $`h\in H_x`$ is $`\frac12\kappa_0D^{-1/2}\varepsilon_{xh}`$, or twice this. In the mean over $`t`$ only the first-order terms of $`N^t`$ contribute, and
```math
\int\!\!\int p^tN^t\,dg\,dt\ge\tfrac12\cdot|X'|D\cdot\tfrac12\kappa_0D^{-1/2}=\tfrac14\kappa_0\sqrt D\,|X'| .
```
So for some $`t`$ the quotient $`|\int p^tN^t|/\|p^t\|_\infty`$ is at least $`\frac{3\kappa_0}{16A}=2c_*`$. By Fact 1 this is a contradiction if $`|\widehat{N^t}(\chi)|\le\delta`$ for all $`\chi\ne0`$. Expanding the product one gets
```math
\widehat{N^t}(\chi)=\sum_{n\in\{-1,0,1\}^{X'}}2^{-|n|}\zeta_n\int u_n\prod_{x:\,n_x\ne0}\varphi_x^\circ\,dg,\qquad|\zeta_n|=1,\quad u_n=\sum_xn_x(x+v_x)-\chi .
```
Only the $`n`$ with $`u_n\in V`$ contribute, and $`n=0`$ does not contribute if $`\chi\ne0`$. By (0.2) of [LS] the sum of $`2^{-|n|}`$ over the $`n`$ with $`u_n\in V`$ is at most $`1`$. So it is enough to show
```math
\Bigl|\int u\prod_{x\in I_0}\varphi_x^\circ\,dg\Bigr|\le\delta\qquad(\emptyset\ne I_0\subset X',\ u\in V).\qquad(4.2)
```

**Step E: proof of (4.2).** For $`k=|I_0|\ge h_0`$ it is trivial, because $`|\varphi_x^\circ|\le\frac12`$. Let $`k<h_0`$ and insert (4.1). The integral is at most the sum of $`\prod_x(4D)^{-|w_x|/2}`$ over all families $`(w_x)_{x\in I_0}`$ with $`|w_x|`$ odd and $`u+\sum\langle w_x\rangle=0`$.

*Families with $`|w_a|>q_0`$ for some $`a`$.* Let $`g_{x,\tau}=\prod_{h\in H_x^\circ}(1+\tau D^{-1/2}\mathrm{Re}\,h)`$, which is $`\ge0`$ for $`\tau\le2`$. For fixed $`a`$ these families contribute at most $`2^{-q_0}\int g_{a,2}\prod_{x\ne a}g_{x,1}`$. By $`1+r\le e^r`$, by $`e^{\lambda r}\le\cosh\lambda\,(1+r\tanh\lambda)`$ and by the quasi-independence of $`H_x^\circ`$ we have $`\|g_{x,\tau}\|_{L^k}\le e^{k\tau^2/2}`$. Hölder's inequality and summation over $`a`$ give at most $`h_02^{-q_0}e^{2h_0+h_0^2/2}\le\delta/2`$.

*Short families.* Fix the numbers $`l_x=|w_x|\le q_0`$ and let $`n=\sum l_x\le n_0`$. Such families correspond to solutions of
```math
\sum_{b\in B}c_bh_b=v,\qquad h_b\in H^\circ_{x(b)},\ c_b=\pm1,\ h_b\ne h_{b'}\text{ for }b\ne b',\,x(b)=x(b'),\qquad(4.3)
```
with $`|B|=n`$. If $`r`$ is the largest number of solutions of (4.3) for given signs, their contribution is at most $`(4D)^{-n/2}2^nr=D^{-n/2}r`$. If $`k=1`$, then $`r\le n!`$ by (F1), and all short families contribute at most $`q_0\,q_0!\,D^{-1/2}\le\delta/2`$. If $`k\ge2`$, then $`r\le\eta D^{n/2}`$ by Step F, and they contribute at most $`q_0^{h_0}\eta=\delta/2`$.

**Step F: counting.** *For $`n\ge2`$, $`s\ge2`$, $`\eta\in(0,1)`$ there is $`D_0(n,s,\eta)`$ such that (4.3) has at most $`\eta D^{n/2}`$ solutions, for every $`v`$ and all signs, if $`D\ge D_0`$, all overlaps of different $`H^\circ_x`$ are smaller than $`s`$, $`x(b)`$ takes exactly $`j\ge2`$ values, and $`m\ge2^jn+2`$.*

*(i) Two values, taken $`k<k'`$ times.* Fix the $`k`$ elements. There are at most $`k'!`$ choices for the others. So there are at most $`n!\,D^{(n-1)/2}`$ solutions.

*(ii) Two values, both taken $`k`$ times.* Let $`H,H'`$ be the two sets, $`q'`$ the type of $`H'`$, and let the equation be $`\sum_ic_ih_i+\sum_jc_j'g_j=v`$ with $`h_i\in H`$, $`g_j\in H'`$. Suppose that there are more than $`\eta D^k`$ solutions.

* The set $`\Omega\subset H^k`$ of all $`(h_1,\dots,h_k)`$ that occur has at least $`\frac\eta{k!}D^k`$ elements. By the box theorem it contains a product $`S_1\times\dots\times S_k`$ with $`|S_t|=M_1`$, if $`D`$ is large; $`M_1`$ is a number that depends only on $`k`$ and $`s`$ and is large enough for the next steps. The $`S_t`$ are disjoint, because the $`h_i`$ of a solution are distinct.
* Choose $`g_1,\dots,g_k`$ for each $`\sigma\in\prod S_t`$ and put $`n_\sigma=\sum_jc_j'𝟏_{\{g_j\}}`$, a function on $`H'`$ with exactly $`k`$ values $`\pm1`$ and the value $`0`$ elsewhere. Fix $`o=(o_1,\dots,o_k)`$ with $`o_t\in S_t`$. For $`h\in S_t\setminus\{o_t\}`$ let $`y_{t,h}=n_{\sigma'}-n_o`$, where $`\sigma'`$ is $`o`$ with $`h`$ in place of $`o_t`$. Then $`\langle y_{t,h}\rangle=-c_t(h-o_t)`$, and $`y_{t,h}`$ has at most $`2k`$ nonzero values, all of modulus at most $`2`$. If $`\sigma_t\ne o_t`$ for all $`t`$, the function $`n_\sigma-n_o-\sum_ty_{t,\sigma_t}`$ represents $`0`$, and its values are at most $`2k+2\le m`$ in modulus. By (F1)
```math
n_\sigma\equiv n_o+\sum_ty_{t,\sigma_t}\pmod{q'}.
```
* For fixed $`t`$ the $`y_{t,h}`$ with different $`h`$ are different. By the sunflower lemma and the pigeonhole principle there are $`S_t'\subset S_t\setminus\{o_t\}`$ with $`M=2s+2+k+4k^2`$ elements and functions $`Q_t`$, $`R_{t,h}`$ with $`y_{t,h}=Q_t+R_{t,h}`$ for $`h\in S'_t`$, such that $`Q_t`$ lives on at most $`2k`$ points and the supports of the $`R_{t,h}`$, $`h\in S'_t`$, are pairwise disjoint. By (F2) $`R_{t,h}\equiv0`$ modulo $`q'`$ for at most one $`h\in S_t'`$. Omit it.
* Let $`Z=n_o+\sum_tQ_t`$, so $`|\mathrm{supp}\,Z|\le k+2k^2`$. For all but at most $`k+2k^2`$ elements $`h_1\in S'_1`$ the set $`\mathrm{supp}\,R_{1,h_1}`$ is disjoint from $`\mathrm{supp}\,Z`$. For such an $`h_1`$ choose $`h_2\in S_2',\dots,h_k\in S_k'`$ successively such that $`\mathrm{supp}\,Z`$ and all $`\mathrm{supp}\,R_{t,h_t}`$ are pairwise disjoint; at most $`k+4k^2`$ elements are forbidden each time. For $`\sigma=(h_1,\dots,h_k)`$ count the points where the two sides are $`\not\equiv0`$:
```math
k=\#\{Z\not\equiv0\}+\sum_t\#\{R_{t,h_t}\not\equiv0\}\ge k .
```
So $`Z\equiv0`$, and $`R_{1,h_1}\equiv\pm𝟏_{\{g\}}`$ for one $`g\in H'`$. By (F2) $`-c_1(h_1-o_1)=\langle Q_1\rangle\pm g`$. So $`h_1\in z\pm H'`$ with the *fixed* element $`z=o_1-c_1\langle Q_1\rangle`$.
* This holds for at least $`M-1-k-2k^2>2s`$ elements $`h_1`$, so at least $`s`$ of them have the same sign, and $`\mathrm{ov}(H,H')\ge s`$. This is a contradiction.

*(iii) $`j\ge3`$ values.* Suppose that the statement holds for $`2,\dots,j-1`$ values and all $`n,\eta`$. Let $`x_0`$ be a value that is taken least often, $`b_0\le n/3`$ times, and $`b_1=n-b_0`$. Let $`\rho_0(w)`$ and $`\rho_1(w)`$ be the numbers of solutions of the two equations (with right side $`w`$) that contain only the elements of $`H^\circ_{x_0}`$, or only the others. So the number of solutions is $`\sum_w\rho_0(v-w)\rho_1(w)`$, and $`\rho_0\le b_0!`$ by (F1).

* The $`w`$ with $`\rho_1(w)\le2b_1!`$ contribute at most $`2b_1!\,D^{b_0}\le2n!\,D^{(n-1)/2}`$. By the Cauchy–Schwarz inequality the others contribute at most $`\bigl(b_0!\,D^{b_0}\sum'\rho_1(w)^2\bigr)^{1/2}`$, where $`\sum'`$ is the sum over $`\rho_1(w)>2b_1!`$. So it is enough to show $`\sum'\rho_1(w)^2\le\eta'D^{b_1}`$ for given $`\eta'>0`$ and large $`D`$.
* $`\rho_1(w)^2`$ is the number of pairs of solutions. Subtract the two equations and join equal elements of the same set. A joined pair gets the coefficient $`0`$ or $`\pm2`$. Call it inert if the type of its set divides this coefficient; then it drops out of the equation. If all elements are joined in inert pairs, the second solution is a permutation of the first. This happens for at most $`b_1!\,\rho_1(w)\le\frac12\rho_1(w)^2`$ pairs of solutions. So $`\sum'\rho_1^2`$ is at most twice the number of the other pairs of solutions.
* Fix the pattern: $`i`$ inert pairs, $`p'`$ other pairs, $`p`$ single elements, $`2i+2p'+p=2b_1`$, $`p+p'\ge1`$. The number of patterns depends on $`n`$ only. There are at most $`D^i`$ choices for the inert pairs.
* If $`p'\ge1`$, the remaining equation has $`p+p'`$ elements and coefficients $`c`$ with $`|c|\le2`$ that are not divisible by the type. The sets $`\{ch:h\in H\}`$ are quasi-independent by (F1), so $`\|\sum_{h\in H}ch\|_{L^a}\le C_aD^{1/2}`$, and by Hölder's inequality the equation has at most $`C_nD^{(p+p')/2}`$ solutions. Together with the inert pairs this is at most $`C_nD^{b_1-1/2}`$.
* If $`p'=0`$, then $`p=2(b_1-i)\ge2`$, and all coefficients are $`\pm1`$. If only one set occurs, there are at most $`p!`$ solutions, together at most $`C_nD^{b_1-1}`$. Otherwise between $`2`$ and $`j-1`$ sets occur. Since $`2^{j-1}p+2\le2^jn+2\le m`$, there are at most $`\eta''D^{p/2}`$ solutions for large $`D`$, together at most $`\eta''D^{b_1}`$. $`\square`$

This proves the claim. (S) is used only through Fact 1, for the two constants $`\frac1{17}`$ and $`c_*`$.

### 4.2 Lemma 4.1 without extension of characters

The greedy set $`E`$ is quasi-independent: in a relation $`\sum n_gg=0`$, $`n_g\in\{-1,0,1\}`$, the last $`g`$ with $`n_g\ne0`$ would lie in the group generated by its predecessors. Let $`u_g=c_g/|c_g|`$ (we may assume $`c_g\neq0`$) and let $`\omega`$ be uniformly distributed on $`𝕋^E`$. The Riesz product $`R_\omega=\prod_{g\in E}(1+\mathrm{Re}(\omega_gu_gg))\ge0`$ has integral $`1`$, and
```math
𝔼_\omega\Bigl\|\sum_{g\in E}\omega_gc_gg\Bigr\|_\infty\ge𝔼_\omega\int\sum_{g\in E}\omega_gc_gg\,R_\omega\,dx=\tfrac12\sum_{g\in E}|c_g| ,
```
since only the first-order terms survive the mean over $`\omega`$. With $`\sum_E|c_g|\ge\frac1{D\log N}\sum_A|c_g|`$ the hypothesis of Fact 3 holds for $`\alpha=\frac1{2D\log N}`$. This gives Lemma 4.1 with another constant. It also shows directly that Lemma 4.1 is a case of Pisier's theorem, since $`|E|\ge|A|/(D\log N)`$.

## 5. Attempts at refutation

### 5.1 Does the proof prove too much?

| Property | Sets with it that are not Sidon sets | Where the proof stops |
|---|---|---|
| tilde property $`A=B\cap c_0`$ | none known | it does not stop: this property implies (S), see F6 |
| Rosenthal sets | unions of independent blocks $`F_m=𝔽_2^m\setminus\{0\}`$ | Fact 1. For $`m\ge m(\delta)`$ there is a function $`p=\pm1`$ on the dual of $`𝔽_2^m`$ with mean $`0`$ and all coefficients at most $`\delta`$. With $`\nu=(1+p)\,dx`$ we get $`N_\delta(F_m)=1`$ |
| $`\Lambda(p)`$ for all $`p<\infty`$ | $`\{e_i+e_j:i<j\}`$ | Fact 1. $`N_\delta\ge\frac1{16}`$ on large grids by Lemma G |
| (S) in $`ℤ`$ | unknown | Facts 1, 2, 3 hold. $`\log\lvert\langle A\rangle\rvert=\infty`$, so Theorems 2 and 3 have no meaning; the bound $`\lvert U_M\rvert\le N^n`$ in (2.6) and the chain in 3.1 are not available |

So the proof stops at the right place for the other thinness conditions. (S) enters only through Fact 1 (Fact 2 also uses it only in this way), and the conclusion of Fact 1 is false for these sets.

I found no example in the literature of a set in a group of bounded exponent that would contradict Theorem 1.

### 5.2 Examples for the single statements

* *$`A=𝔽_2^n\setminus\{0\}`$.* $`F_A(s)`$ is exponentially small in $`n`$ for $`s<1`$. Theorem 2 gives $`N_\delta(A)\ge\kappa/16`$; the true value is $`1`$ for large $`n`$.
* *Independent sets.* $`N_\delta(A)\le2\delta`$. The hypothesis of Theorem 2 forces $`\kappa^2\le C e^{-L_\delta}`$, so its conclusion is far below $`2\delta`$. No contradiction.
* *Grids $`\{e_i+f_j\}`$, $`i,j\le k`$.* $`F_A(s)`$ stays bounded for small $`s`$ while $`d\sim2k\log2`$. So Theorem 2 applies and gives a lower bound for $`N_\delta`$. This agrees with Lemma G, which is proved in another way.
* *$`A=\bigcup_{i\le m}(x_i+V)`$, $`\dim V`$ fixed, $`m\to\infty`$.* $`F_A(s)\ge m\log\cosh(s\log2)-\dim V\log2`$, so there are many relations. The structure in Theorem 3 is there.
* *Random sets with $`Kn`$ elements in $`𝔽_2^n`$.* Gibbs measures with random signs give $`N_\delta\ge`$ const as soon as $`K\ge C\delta^{-2}`$ (heuristic). This agrees with Theorem 2, where $`K`$ has to be large depending on $`\delta`$.

### 5.3 Numerical tests

I wrote my own programs (folder `checks/bounded-exponent-c/`). They are evidence, not proof.

| Test | Result |
|---|---|
| Section 5 and 3.1 of [M] and Lemma 2 of [S]: maximal ratio, (1.1), chain (i) to (iv), (3.1), (3.2), selection of the layer; 800 sets in 16 groups of composite or prime power exponent, all subgroups enumerated | no violation |
| Lemma 4.1: weights, exactly $`q_i`$ extensions, quasi-independence of $`E`$, means of the norms; 325 cases in 13 groups | no violation; $`\sum_E\lvert c\rvert\ge\sum_A\lvert c\rvert/(D\log N)`$ is attained |
| Lemma 3 of [S], exact enumeration of all subsets, 3240 cases | no violation; smallest quotient of the two sides 1.51 |
| Lemma G: $`\int P\,d\sigma`$ and coefficients for $`k\le64`$ | $`0.39\,k^{3/2}`$; coefficients of order $`k^{-1/2}`$ and smaller |
| Step D of 4.1: coefficients of $`\varphi_x^\circ`$ for $`q=2,\dots,6`$; products over $`𝔽_2`$ for $`D\le22`$ | exact values confirmed; products are small if the overlaps are bounded, and not small if $`H_x=H_{x'}`$ |
| Step D of 4.1 as a whole, two elements $`x`$, $`q=2,\dots,6`$: the measures $`N^t`$ | $`N^t>0`$ with integral $`1`$; the mean of $`\int p^tN^t`$ over $`t`$ agrees with the formula; $`\lvert\widehat{N^t}(\chi)\rvert`$ is at most the maximum in (4.2) |
| Step F of 4.1: numbers of solutions for pairs and triples of sets, $`D\le32`$ | number divided by $`D^{n/2}`$ decreases if the overlaps are bounded, and is $`1`$ for full overlap |

## 6. Literature

**Is any part already known?** I found no source from 1975 to 2026 that settles the question for the Cantor group or for groups of bounded exponent.

*Read at the source or as text* (31 December 2026):

* L. Pigno and S. Saeki, Math. Z. 141 (1975), 83–91, pp. 83, 89 to 91 (page images, GDZ). Definition and question as in 3.1.
* J. Bourgain, preprint IHES/M/85/11, introduction, Theorem 4, Corollary 6 and Section 6 (text of a search engine, formulas partly garbled). Same definition of (S). "A positive solution to this question would solve the tilde problem affirmatively." Proposition 14: words of bounded length. Proposition 16: $`\log d(\Lambda_0)>\exp(c(\log|\Lambda_0|)^{1/2})`$ for large finite $`\Lambda_0\subset\Lambda`$. Theorem 4: the criterion of Pisier.
* C. C. Graham and O. C. McGehee, *Essays in Commutative Harmonic Analysis*, 1979, Chapter 13 (text of a search engine). It lists the tilde problem and "Perhaps $`A(E)=C_0(E)`$ whenever $`A(E)=B_0(E)`$" among the unsolved problems.
* L. T. Ramsey, *Comparisons of Sidon and $`I_0`$ sets*, manuscript of 23 May 1995 (text of a search engine): "Equally unknown is the status of sets $`E`$ such that $`A(E)=B_0(E)`$." So the question was regarded as open in 1995.
* M. Lewko, arXiv:2606.06669v1, 4 June 2026: in groups of bounded torsion every Sidon set without $`0`$ is a finite union of quasi-independent sets. (S) is not treated. Together with Theorem 1: for $`\Lambda\not\ni0`$ in a group of bounded exponent, (S), "Sidon set" and "finite union of quasi-independent sets" are equivalent.

*Read only as review or abstract:*

* J. Bourgain, Bull. Soc. Math. Belg. Sér. B 36 (1984), 171–191 (review by S. Hartman, Zbl 0565.43006). See F2.
* The review of Bourgain's paper of 1985 (Zbl 0583.43008) calls the question an "open problem considered by Pigno and Saeki" and says that the author "proves this in some particular cases and gives some estimates".
* R. C. Blei, Trans. Amer. Math. Soc. 193 (1974), 55–65 (abstract and part of the first pages; see also [TP], Section 9). The tilde problem for sets whose "pace tends to infinity", in all discrete abelian groups. This does not give Theorem 1, because (S) is weaker than the tilde property.
* J. Bourgain, Lecture Notes in Math. 1267 (1987), 151–156 (Zbl 0625.43006). Groups of bounded order, but another problem (dichotomy).
* C. C. Graham and K. E. Hare, *Interpolation and Sidon Sets for Compact Groups*, 2013 (review and table of contents only). It ends with 18 open problems, which I could not see.

*Searches.*

* zbMATH Open, class 43A46 (thin sets), 1985 to 2026, 509 entries: titles and reviews searched for transforms vanishing at infinity, $`B_0`$, tilde algebras, Pigno, Saeki, bounded order or exponent, Cantor group. After Bourgain's paper of 1985 no entry treats (S).
* zbMATH Open by author with "Sidon" in the title: Bourgain, Pisier, Rider, Hare, Ramsey, Pigno, Benke, Lust-Piquard, Queffélec. Nothing on (S).
* OpenAlex: 14 works cite the paper of 1975, 6 cite the announcement, 30 cite Bourgain's paper of 1985. None of the titles points to a later result on (S).
* arXiv, Crossref and a general search engine: nothing further.

**Missing credits:** F1 and F2. **Claims of novelty:** none is too strong. "For these groups the question of Pigno and Saeki has a positive answer" is exact.

## 7. Limits of this audit

* Bourgain's paper of 1984 is not accessible in open sources. It treats groups of bounded order and is known here only from a review. I recommend that a human looks at it before publication. The review states partial results only, and in 1985 Bourgain himself calls the results of that paper "partial solutions".
* The announcement of 1973 and Blei's paper (site of the AMS) and pages of Project Euclid could not be opened.
* Theorems 2 and 3 of [M] and Lemmas 2 to 4 of [S] were read and recomputed, but I give no second proof of them. That is the task of the other auditors.
* My second proof in 4.1 has been checked by nobody else.
