*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-TILDE-PROBLEM-ALL-GROUPS.md` (the note) and of `NOTE-TILDE-PROBLEM-LIMIT-OF-METHOD.md` (the supplement): Sections 1, 10 and 11 of the note, the supplement, the logic of the whole and the literature. Its verdict on this part is VALID WITH MINOR FIXES: no gap, and none of the findings touches a proof. The findings in Section 10 are carried out in the published versions: F2, F4, F6, F8 to F12 and F15 as proposed; F5 together with the same finding of report C. F3: the note on groups of bounded exponent is published now; Section 10 names it and says what is proved there, and `NOTE-FINITE-FORM.md` has a dated addition at the sentence that is quoted in F3. F1, F7 and F14 are about the problem sheet, and its text is changed accordingly. The optional remarks in F13 are carried out, too. Section 3 contains second derivations of Lemma 1, of two steps in the proof of Proposition 8 and of the last step in the proof of Theorem 1. sha256 of the original report: 198244221fcbfd06a9a45ff29ae7ba7cf26676067599c4b1c20e7430753bd4dd.*

# Audit D of `NOTE-TILDE-PROBLEM-ALL-GROUPS.md`: the whole, Sections 1, 10 and 11, and the supplement

My part is the whole (logic, statements, literature), Sections 1, 10 and 11, the supplement and a proposed text for the problem sheet ("the sheet" below). I also re-derived all other sections line by line. The hashes of the audited files were checked: note 34b2d7b7…, supplement 50fac73b….

## 0. Result

**The part as a whole: VALID WITH MINOR FIXES.** I found no gap. Theorems 1 and 2 are proved as stated, and the sources justify the title. All findings concern wording, credits, references and the sheet. None touches a proof.

| Place | Verdict |
|---|---|
| Section 1: kernels, the two other definitions of $`\tilde A`$, Sidon $`\Leftrightarrow A(\Lambda)=c_0(\Lambda)`$, "only if" in Pisier's theorem | VALID |
| Lemma 1, for (S) and for (T) | VALID |
| Lemma 2, Lemma 3, Lemma 4, Proposition 5, Corollary 6 | VALID |
| Lemma 7, Proposition 8 | VALID |
| Theorem 2; Corollary 3 (a), (b), (c) | VALID |
| Theorem 1 | VALID |
| Section 7, Remarks 1, 3, 4 | VALID |
| Section 7, Remark 2 | VALID WITH MINOR FIXES (F5) |
| Proposition 9, Lemma 10, Theorem R | VALID |
| Section 10 | VALID WITH MINOR FIXES (F2, F3, F4, F8) |
| Section 11 | VALID WITH MINOR FIXES (F2, F6, F8 to F12, F15) |
| Supplement | VALID WITH MINOR FIXES (F4); the example itself is right |
| Proposed text for the sheet | VALID WITH MINOR FIXES (F1, F3, F7); its claims (1) and (2) are right |

Three things should be fixed before publication:

* F1: the "Method" paragraph of the proposed text for the sheet describes the covering and the set $`S`$ inaccurately.
* F2: Bourgain's theorem of 1984 is missing in the credits. It contains Theorem 1 for subsets of $`D^r`$, $`D`$ dissociate.
* F3: two places suggest that the question of Pigno and Saeki is answered for groups of bounded exponent in other notes. A public reader finds no such note, and the public note that treats the Cantor group (`NOTE-FINITE-FORM.md`) says that the question is open there.

## 1. What the note proves, and what it leaves open

1. Proved: for every discrete abelian $`\Gamma`$, a set $`\Lambda\subset\Gamma`$ with (T) is a Sidon set. The converse is classical.
2. Proved: if $`\Lambda`$ has (S), every finite $`A\subset\Lambda\setminus\{0\}`$ contains a quasi-independent set with at least $`c(\Lambda)|A|^{1/2}`$ elements; growth bounds with $`(1+\log)^2`$ and $`\log d(A)\ge c|A|^{1/2}`$ follow.
3. Proved: a bound for the Sidon constant in terms of the numbers $`\delta,|\Phi|,|\Psi|`$ of Lemma 1 (which come from an argument by contradiction), and a uniform version for finite sets.
4. Open: whether (S) implies the Sidon property (Pigno and Saeki), also for $`ℤ`$, and whether the exponent 2 in Theorem 2 can be lowered. The supplement limits one method only.
5. Not touched: the question of Katznelson and McGehee on countable compact sets and Helson sets.

## 2. The chain from (T) to "Sidon"

Absolute constants, fixed first: $`B_0`$ (Khinchine), $`c_1=1/(2048e^2B_0^2)`$, $`C_2=2048/c_1`$, $`H(\eta)=2C_2C_4(\eta)\eta^{-2}`$, $`C=\max(1,H(\frac14))`$, $`c_*=e^{-2}/(3\sqrt2)=0.0318\ldots`$

1. (T) and Lemma 1 with $`R=-\Lambda\cup\{0\}`$, $`c=c_*`$ give $`\delta\in(0,1)`$ and finite sets $`\Phi\subset\Lambda`$, $`\Psi\ne\emptyset`$, which depend only on $`\Lambda`$, such that $`|\int p\,d\nu|\le c_*\|p\|_\infty`$ for all $`p\in C_{\Lambda\setminus\Phi}`$ and all probability measures $`\nu`$ with $`|\hat\nu|\le\delta`$ on $`(R+\Psi)\setminus\{0\}`$.
2. (T) implies (S). Lemma 1 with $`R=\Gamma`$ gives other numbers $`\delta_S,\Phi_S`$, and Section 6 gives Theorem 2. Put $`\Lambda'=\Lambda\setminus(\Phi\cup\{0\})`$ and $`f(m)=\sup\{|A|:A\subset\Lambda'\text{ finite},\ q(A)\le m\}`$. Then $`f(m)\le D_2m^2`$ with $`D_2=D_2(\Lambda)`$.
3. Choose an integer $`M\ge\max(2,8\delta^{-2}(C+1))`$, then $`C_\delta`$ from Proposition 8, then $`C'=C'(\delta)`$ such that for every $`m\ge1`$ there is an integer $`k`$ with $`\max(m,C_\delta(1+Mm))\le k\le C'm`$.
4. Now let $`m\ge1`$ and a finite nonempty $`A\subset\Lambda'`$ with $`q(A)\le m`$ be given. The entropy estimate (Lemmas 2 to 4, Proposition 5, Corollary 6) gives $`|U|\ge e^{-Cm}`$ for $`U=\{\rho_A(\cdot,0)<\frac14\}`$. Put $`\kappa=1_U/|U|`$. Then $`\hat\kappa\ge\frac12`$ on a set $`A_1\subset A`$ with $`|A_1|\ge\frac{15}{16}|A|`$.
5. Put $`S_\delta=\{\chi\ne0:|\hat\kappa(\chi)|>\delta\}`$ and $`S=((-\Lambda\cup\{0\})+\Psi)\cap S_\delta`$. If $`|\hat\sigma|\le\delta`$ on $`S`$, then $`\nu=\sigma*\kappa`$ is admissible in step 1; this is hypothesis (5.1). Lemma 7 (d) gives $`q(S)\le Mm`$ and $`q(\Lambda'_\psi)\le Mm`$, hence $`|S|\le|\Psi|(f(Mm)+|\Phi|+1)`$.
6. Proposition 8 gives $`|A_1|\le2k\log(e(1+4|S|/k))`$, hence (7.2): $`f(m)\le D_3m\log(2+f(Mm)/m)`$ with $`D_3=D_3(\delta,|\Phi|,|\Psi|)`$.
7. Choose $`D\ge1`$ with $`z>D_3\log(2+M^3z)`$ for all $`z>D`$. If $`f(m_0)>Dm_0`$, then (7.2) forces $`f(M^im_0)\ge M^{3i}f(m_0)`$ for all $`i`$, which contradicts step 2. So $`f(m)\le Dm`$ for all $`m`$.
8. So $`|A|\le D\,q(A)`$ for all finite nonempty $`A\subset\Lambda'`$. Proposition 9 (Lemma 10, (8.1), Theorem R with $`\varrho=1/(C_5D)`$) gives the Sidon constant at most $`4(C_5D)^4`$ for $`\Lambda'`$. Each of the finitely many removed elements changes a constant $`C''`$ into at most $`1+2C''`$. So $`\Lambda`$ is a Sidon set.

*Quantifiers.* $`\delta,\Phi,\Psi,M,C_\delta,C',D_3,D`$ are fixed before $`m`$ and $`A`$. Only $`U,\kappa,A_1,S`$ depend on $`A`$, and $`k`$ on $`m`$.

*Circularity.* There is none. The number $`f(Mm)`$ on the right of (7.2) belongs to a larger scale, but it is finite, it enters only through a logarithm, and step 7 uses a growth bound that was proved before.

*Silent assumptions.* I looked for the following.

* Countability and metrizability are not used; weak* cluster points replace subsequences.
* Connectedness and absence of torsion are not used. Quasi-independence with the coefficients $`-1,0,1`$ is what the Riesz products need, also for elements of order 2.
* $`0\in\Lambda`$ is allowed: $`0\in R`$ anyway, 0 is removed in $`\Lambda'`$ and restored in step 8.
* Symmetry of $`\Lambda`$ is not used. $`\hat\kappa`$ is even because $`U=-U`$, and this takes care of $`-\Lambda`$.
* A finite $`\Lambda`$ is trivial.

*If the theorem were wrong*, the error would be in one of three places: Lemma 1 for (T), where the test measures are controlled only on translates of $`-\Lambda`$; inequality (5.6); or the step from (7.2) to a linear bound. I give a second derivation of each.

## 3. Second derivations

### A. Lemma 1 by the Baire category theorem, without the gliding hump

*Countable $`\Gamma=\{\chi_1,\chi_2,\dots\}`$.* Let $`R`$ be as in Lemma 1 and $`\varepsilon=c/2`$. Let $`𝒫`$ be the set of all positive measures $`\mu`$ with $`\frac12\le\mu(G)\le2`$ and $`\hat\mu|_R\in c_0(R)`$, with the metric
```math
d(\mu,\nu)=\sup_R|\hat\mu-\hat\nu|+\sum_i2^{-i}\min(1,|\hat\mu(\chi_i)-\hat\nu(\chi_i)|).
```
$`𝒫`$ is complete (take weak* limits) and contains $`dx`$. For $`\mu\in𝒫`$ the hypothesis, applied to $`\mu(-E)`$, gives $`f\in L^1(G)`$ with $`\hat f(\gamma)=\int\gamma\,d\mu`$ on $`\Lambda`$. Let $`h`$ be a trigonometric polynomial with $`\|f-h\|_1\le\varepsilon`$ and $`\Phi=\Lambda\cap\mathrm{spec}\,h`$. Then $`|\int p\,d\mu|\le\varepsilon\|p\|_\infty`$ for all $`p\in C_{\Lambda\setminus\Phi}`$. So $`𝒫`$ is a countable union of the closed sets $`E_\Phi`$ defined by this inequality, and by Baire there are $`\Phi`$, $`\mu_0`$ and $`r>0`$ such that the ball of radius $`r`$ around $`\mu_0`$ lies in $`E_\Phi`$.

Mix $`\mu_0`$ with a little $`dx`$ and convolve with a kernel. This gives a trigonometric polynomial $`G_0\ge0`$ with $`\frac12<\int G_0<2`$ and $`d(G_0dx,\mu_0)<r/2`$. Let $`2^{-N}<r/8`$, $`\Psi=\{\chi-\psi:\chi\in\{0,\chi_1,\dots,\chi_N\},\psi\in\mathrm{spec}\,G_0\}`$, and choose $`\delta\in(0,1)`$ with $`\delta\|\hat G_0\|_{\ell^1}<\min(\frac r8,\int G_0-\frac12,2-\int G_0)`$.

Let $`\nu`$ be a probability measure with $`|\hat\nu|\le\delta`$ on $`(R+\Psi)\setminus\{0\}`$; as in the note we may assume $`\nu=g\,dx`$ with a trigonometric polynomial $`g`$. For every $`t\in G`$ the measure $`\mu_t=G_0(x)g(x-t)dx`$ satisfies $`|\hat\mu_t-\hat G_0|\le\delta\|\hat G_0\|_{\ell^1}`$ on $`R\cup\{\chi_1,\dots,\chi_N\}`$. So $`\mu_t\in𝒫`$, $`d(\mu_t,G_0dx)<\frac{3r}8`$ and $`\mu_t\in E_\Phi`$. Apply this to $`q(\cdot-t)`$ with $`q\in C_{\Lambda\setminus\Phi}`$: for all $`t`$ we get $`|\int q(y)g(y)G_0(y+t)dy|\le\varepsilon\|q\|_\infty`$. Integration over $`t`$ gives $`|\int q\,d\nu|\int G_0\le\varepsilon\|q\|_\infty`$, hence $`|\int q\,d\nu|\le c\|q\|_\infty`$.

*Arbitrary $`\Gamma`$.* Suppose the lemma fails for $`(\Gamma,\Lambda,c)`$. Collect counterexamples $`(F,p,g)`$ for all $`\delta=1/n`$ and all finite $`\Phi,\Psi`$ in a countable subgroup, enlarge the subgroup by their spectra, and iterate. The lemma then fails for $`\Lambda\cap\Gamma_\infty`$ in a countable group $`\Gamma_\infty`$. But (T) and (S) pass to $`\Lambda\cap\Gamma_\infty`$: lift a measure from $`G/\Gamma_\infty^\perp`$ to $`G`$ (its transform is 0 off $`\Gamma_\infty`$), and average the function $`f`$ over $`\Gamma_\infty^\perp`$. This is a contradiction. □

### B. Proposition 8

*Step 1 by separation.* Let $`P=\mathrm{Re}\,Tp`$ and $`\ell=c_*/\delta`$. Suppose that $`P\le c_*+\mathrm{Re}\,g`$ holds for no $`g=\sum_Sa_\chi\overline\chi`$ with $`\sum|a_\chi|\le\ell`$. Then the compact convex set of all $`c_*+\mathrm{Re}\,g-P`$ does not meet the cone $`\{u\ge0\}`$, and separation gives a probability measure $`\sigma`$ and $`s>0`$ with
```math
\int P\,d\sigma\ge c_*+s+\ell s_1,\qquad s_1=\max_S|\hat\sigma|.
```
If $`s_1\le\delta`$, this contradicts (5.1). If $`s_1>\delta`$, let $`\sigma'=\frac\delta{s_1}\sigma+(1-\frac\delta{s_1})dx`$. Because $`0\notin S`$, $`|\hat\sigma'|\le\delta`$ on $`S`$; because $`0\notin A_1`$, $`\int P\,d\sigma'=\frac\delta{s_1}\int P\,d\sigma`$. So (5.1) gives $`\int P\,d\sigma\le c_*s_1/\delta=\ell s_1`$, again a contradiction. (This is Step 1 even with $`c_*`$ and $`c_*/\delta`$.)

*Inequality (5.6) without the Brunn–Minkowski inequality.* Let $`K`$ have interior points; $`K_l=\tau_{y_l}K`$ is the image of $`K`$ under an orthogonal map. Let $`\theta_l:\mathrm{int}\,K\to\mathrm{int}\,K_l`$ be Knothe's triangular maps, with $`\partial_i\theta_{l,i}>0`$ and Jacobian 1. Then $`\theta=\frac1M\sum_l\theta_l`$ is triangular and injective, has values in $`\overline K`$, and
```math
\det D\theta=\prod_i\frac1M\sum_l\partial_i\theta_{l,i}\ge\prod_l(\det D\theta_l)^{1/M}=1.
```
So $`\mathrm{vol}\,K\le\mathrm{vol}\,\overline K`$, and $`\overline K\subset(1+\frac{\beta\varepsilon}{3c_*})K_0`$ as in the note. The reason behind the inequality is this: $`K(g_0,\dots,g_3)`$ is defined by one-sided bounds, and the mean of these bounds over translations is the constant $`3c_*`$, because $`0\notin S`$.

### C. From (7.2) to a linear bound without Theorem 2

For every $`\Lambda`$ we have $`f(m)\le3^m`$: if $`B`$ is a maximal quasi-independent subset of $`A`$, each element of $`A`$ is a combination of $`B`$ with coefficients in $`\{-1,0,1\}`$. Let $`\varphi(m)=f(m)/m`$ and $`L(z)=D_3\log(2+Mz)`$. $`L`$ is increasing and strictly concave with $`L(0)>0`$; so it has one positive fixed point $`z_*`$, and $`\theta=L'(z_*)<1`$. By (7.2) $`\varphi(m)\le L^i(\varphi(M^im))\le L^i(3^{M^im})`$ for all $`i`$. Here $`L^2(3^{M^im})\le b(1+i)`$ with $`b`$ independent of $`i`$, and $`L(z)-z_*\le\theta(z-z_*)`$ for $`z\ge z_*`$. So $`\varphi(m)\le z_*+\theta^{i-2}b(1+i)\to z_*`$, that is, $`f(m)\le z_*m`$ with $`z_*`$ depending only on $`D_3`$ and $`M`$.

### D. A test in which the hypothesis has to fail

Let $`E`$ consist of all $`2^{2r}-1`$ nonzero characters of $`𝔽_2^{2r}`$, let $`b=\pm1`$ be a bent function with mean $`2^{-r}`$, $`p=b-2^{-r}`$, $`\nu=(1+b)dx/(1+2^{-r})`$. Then $`\|p\|_\infty\le1+2^{-r}`$, $`|\hat\nu|\le2^{-r}`$ off 0 and $`\int p\,d\nu=1-2^{-r}`$. So the hypothesis of the finite form (Remark 4) fails for every $`\delta`$ when $`r`$ is large, as it must, because the Sidon constants of these sets are unbounded. (For the set $`E`$ itself the finite form needs neither the kernel nor the iteration: Proposition 8 with $`\kappa`$ = unit mass at 0, $`A_1=E`$, $`S=-E`$ gives $`|E|\le C(\delta)q(E)`$ at once. Kernel and iteration are needed for the subsets of $`E`$.)

## 4. The problem in the literature

* **Graham and McGehee 1979.** In Chapter 13, "Questions on Subsets $`E`$ of the Integer Group" (Section 13.8 by the table of contents, p. 409 by [B1]), the name "tilde problem" is given to the question for $`E\subsetℤ`$: does $`A(E)=\tilde A(E)`$ imply $`A(E)=C_0(E)`$? The quotation in the note is right. In the text of Chapter 13 that I could read, no question on compact sets has this name. Chapter 12, "Tilde Algebras", defines $`\tilde A(E)`$ for closed subsets of any locally compact abelian group (publisher's abstract). It has a Section 12.2 on subsets of discrete groups, and by Ramsey's citation questions (1) and (1′) are on p. 369.
* **Other formulations for discrete groups.** Bourgain (IHES/M/85/11, Section 6) writes "tilde problem" for "$`A(\Lambda)=\tilde A(\Lambda)`$ implies that $`\Lambda`$ is a Sidon set", for all compact abelian $`G`$. Blei asked the same in 1974 for every discrete abelian group. **So the title is justified.** The addition "for discrete abelian groups" would exclude every misunderstanding.
* **Compact sets.** Beurling asked whether $`A(E)=\tilde A(E)`$ for all closed sets (reported by Körner 1973). Katznelson and McGehee (Math. Scand. 1968) proved $`A(E)\ne\tilde A(E)`$ for countable compact non-Helson $`E\subsetℝ`$ with finitely many accumulation points, and asked it for all countable ones (question (3), p. 67). For uncountable compact sets $`A=\tilde A`$ does not imply Helson: it holds if every portion of $`E`$ carries a nonzero measure whose transform tends to 0 (Indiana 1971), for example for an interval. Varopoulos (Acta Math. 125 (1970), 109–154, Theorem 3; known to me through Katznelson–McGehee 1971, p. 420, and Körner) found $`E`$ with $`A(E)`$ not closed in $`\tilde A(E)`$; Katznelson and Körner (Israel J. Math. 17 (1974), abstract read) found one with $`A(E)`$ dense in $`\tilde A(E)`$. None of this concerns the discrete question.
* **$`B_0`$ against $`\tilde A`$.** Katznelson and McGehee, C. R. Acad. Sci. Paris 280 (1975), 31–32 (title only); proof for all infinite compact abelian groups in Host–Méla–Parreau, Astérisque 135–136 (1986), pp. 191–192 (read).
* **Pigno and Saeki.** Bull. Amer. Math. Soc. 79 (1973), 800–801, introduces property (S), by the definition (α) $`M_0(G)^\wedge|_E=L^1(G)^\wedge|_E`$, under the name "Riesz set of type 0" (indexed text read). The question is Remark (1) on p. 91 of Math. Z. 141 (1975) (scan read).
* **Kahane.** I found nothing by him on this question.
* **Later solutions, 1979 to December 2026.** I found none for discrete sets and none for countable compact sets (zbMATH, arXiv, web; also under "Riesz set of type 0"). The "Open Problem Index" of Graham and Hare (2013, p. 249) lists neither problem. This does not mean that they were solved.
* **A neighbouring preprint.** A. Uyar, *The Sidon–analyticity dichotomy on the integers*, 28 December 2026, [doi:10.5281/zenodo.25705883](https://doi.org/10.5281/zenodo.25705883), not refereed, claims that every $`E\subsetℤ`$ is a Sidon set or a set of analyticity. (I read Sections 1, 2 and 9 and all statements in the LaTeX source; I did not check the proofs.) It treats neither $`\tilde A`$ nor $`B_0`$, and I see no deduction of Theorem 1 from it. For compact sets analyticity and $`A=\tilde A`$ are compatible (an interval), so there is no formal implication. The growth proved there, $`\|e^{\mathrm iu}\|_{B(E)}>e^{\gamma m}`$ for some real $`u`$ with $`\|u\|\le m`$ and with a very small $`\gamma`$, gives after division by $`e^m`$ a measure $`\sigma`$ with $`\|\sigma\|\le1`$, $`|\hat\sigma|=\delta=e^{-m}`$ and $`\|\hat\sigma\|_{B(E)}\ge\delta^{1-\gamma}`$. This tends to 0 with $`\delta`$; a contradiction to Lemma 1 needs a lower bound that does not depend on $`\delta`$, and positive measures. A machine-written summary in a search engine says that this preprint settles the problem of Pigno and Saeki; the text does not say or prove that (F15).

## 5. Known theorems and examples

*What (T) says.* $`A(\Lambda)`$ is isometrically the closure of the finitely supported functions in $`B(\Lambda)=(C_\Lambda)^*`$. So (T) says that for every $`\varphi\in B(\Lambda)\cap c_0(\Lambda)`$ the norm of $`\varphi|_{\Lambda\setminus\Phi}`$ in $`B(\Lambda\setminus\Phi)`$ tends to 0 when the finite set $`\Phi`$ grows. That $`A(\Lambda)`$ is closed in $`c_0(\Lambda)`$ is formally much more; this is classically equivalent to "Sidon".

*Consistency with known theorems.* There is no contradiction with Blei's theorem (sets in the class $`𝒫`$), the case of $`𝔽_p`$, Bourgain's theorem on $`\Lambda\cap D^r`$, Drury's union theorem (so finite unions of sets with (T) have (T)), Bourgain's theorem (quoted by Ramsey) that $`\Lambda`$ is an $`I_0`$ set if every $`\hat\mu|_\Lambda`$ is the restriction of the transform of a discrete measure, or the set of Katznelson and McGehee with $`B_0\ne\tilde A`$. I know no example of a set with (T) that is not a Sidon set.

*$`\Lambda=ℕ`$.* That $`ℕ`$ is a Riesz set is a statement on measures whose transform vanishes off $`ℕ`$; (T) concerns all measures whose transform tends to 0 on $`ℕ`$. Let $`\mu=\prod_{j\ge1}(1+j^{-1/2}\cos(2\pi4^jx))`$, a Riesz product. If $`J`$ is the largest index in $`n=\sum\varepsilon_j4^j`$, then $`|\hat\mu(n)|\le\frac12J^{-1/2}`$, so $`\hat\mu\in c_0(ℤ)`$. $`\mu`$ is singular, because $`\sum1/j=\infty`$ (Zygmund). If $`\hat f=\hat\mu`$ on $`ℕ`$ with $`f\in L^1`$, then $`\mu-f\,dx`$ is absolutely continuous by the theorem of F. and M. Riesz, and so is $`\mu`$, a contradiction. So (S) and (T) fail for $`ℕ`$, and for $`ℤ`$ by the same measure.

*$`\Lambda`$ = squares.* Let $`A_N=\{n^2:N<n\le2N\}`$, $`L=4N^2`$, $`D_N(x)=\frac1N\sum_{N<n\le2N}e^{2\pi\mathrm in^2x}`$, $`M=\lceil N^{1/2}\rceil`$, and let $`x_1,\dots,x_M`$ be independent and uniformly distributed. Put $`\nu=\frac1M\sum_i\delta_{x_i}`$ and $`p(x)=\sum_iD_N(x-x_i)\in C_{A_N}`$. With probability tending to 1 the following hold.

* $`\int p\,d\nu\ge\frac34`$: it is 1 plus a random variable with mean 0 and variance at most $`1/N`$.
* $`\|p\|_\infty\le8`$. From $`\int|D_N|^4\le C_\epsilon N^{-2+\epsilon}`$ we get $`|\{|D_N|>N^{-1/8}\}|\le CN^{-5/4}`$. So for fixed $`x`$, up to probability $`CN^{-9/4}`$, at most two terms are larger than $`N^{-1/8}`$, and the other terms have a sum of modulus at most $`\frac32`$ (Bernstein's inequality for sums of independent variables). A net of $`O(N^2)`$ points and Bernstein's inequality for polynomials cost a factor 2.
* $`|\hat\nu(k)|\le\delta_N=5(\log N)^{1/2}N^{-1/4}`$ for $`0<|k|\le L^2`$ (Hoeffding).

Let $`g_N`$ be the convolution of $`\nu`$ with the Fejér kernel of order $`L^2`$. Then $`g_N\ge0`$, $`\int g_N=1`$, $`|\hat g_N|\le\delta_N`$ off 0 and $`\int pg_N\ge\frac12`$. As in the proof of Lemma 1 with $`R=ℤ`$, products $`\prod_jg_{N_j}(x-t_j)`$ with rapidly increasing $`N_j`$ converge to a positive measure $`\mu`$ with $`\hat\mu\in c_0(ℤ)`$ and $`|\int q_jd\mu|\ge\frac14`$ for translates $`q_j`$ of $`p_{N_j}`$, $`\|q_j\|_\infty\le8`$. If $`\hat f(n^2)=\int e^{2\pi\mathrm in^2x}d\mu`$ for some $`f\in L^1`$, these integrals would tend to 0. So (S) and (T) fail for the squares.

*Grids, with an explicit measure.* Let $`\Gamma`$ be the dual of the Cantor group. For $`n=2^k`$ take $`2n`$ new coordinates $`s_1,\dots,s_n,t_1,\dots,t_n`$, $`\Lambda_k=\{s_it_j\}`$, $`\Lambda=\bigcup_k\Lambda_k`$. Let $`H`$ be the symmetric Hadamard matrix of order $`n`$ and $`p_k=n^{-3/2}\sum H_{ij}s_it_j`$; then $`\|p_k\|_\infty\le1`$. Under $`\nu_k`$ let $`s`$ be uniformly distributed and, for given $`s`$, let the $`t_j`$ be independent with mean $`\frac12\mathrm{sgn}((Hs)_j)`$. By Khinchine's inequality $`\int p_kd\nu_k\ge2^{-3/2}`$. The coefficients of $`\nu_k`$ off 0 are $`2^{-|B|}\,𝔼\bigl[\prod_{i\in A}s_i\prod_{j\in B}\mathrm{sgn}((Hs)_j)\bigr]`$. They tend to 0 uniformly as $`k\to\infty`$. If $`A\ne\emptyset`$, change the sign of one $`s_i`$, $`i\in A`$: the expectation is at most the probability that one of the numbers $`\mathrm{sgn}((Hs)_j)`$, $`j\in B`$, changes, hence at most $`C|B|n^{-1/2}`$. If $`A=\emptyset`$, the factor $`2^{-|B|}`$ is small for large $`|B|`$, and for bounded $`|B|`$ the expectation tends to 0 by the central limit theorem, because the rows of $`H`$ are orthogonal. So $`\mu=\bigotimes_k\nu_k`$ has $`\hat\mu\in c_0(\Gamma)`$ and $`\int p_kd\mu\ge2^{-3/2}`$ for all $`k`$. Hence (S) and (T) fail. (Densities of this kind are in [B1], Section 6, after Proposition 15. That (S) fails here follows also from Proposition 14 there, from Corollary C of the first note and from Theorem B of `NOTE-FINITE-FORM.md`.) But $`|A|\le q(A)^2`$ for every finite $`A\subset\Lambda`$, since a connected bipartite graph with $`a+b`$ vertices has at most $`ab\le(a+b-1)^2`$ edges and rank $`a+b-1`$. So the conclusion of Theorem 2 does not imply (S), and this natural candidate does not show that the exponent 2 is sharp.

## 6. Section 10 and the supplement

The example is right. I checked:

* Hoeffding's bound $`2^{m+1}e^{-8m}`$ and the bound $`n^22^{-m}`$ for coincidences;
* $`\kappa'(U')\ge\frac13`$, $`|U'|\le64`$, hence $`1/576`$; this is larger than $`\delta^2`$, because $`\delta\le c_*`$ and $`c_*^2=0.00102`$; the reason given for $`\delta\le c_*`$ is right;
* the dimension of the span of $`S_\delta(\kappa)`$, and that the right side of (1) increases with $`k`$ and with $`|S_\delta(\kappa)|`$;
* the count of subspaces, the sum $`\sum_d(n^42^{-m})^d`$, the case $`d\ge m/2`$, the bound $`|A'|\le2^{17}q(A')`$ for the union, and the use of Proposition 9.

One sentence, in two versions, says more than is proved (F4). The rest of Section 10 is right: the quotation, Blei's question, the comparison of (S) and (T), and the role of $`S`$. "For $`\Gamma=ℤ`$ we know no solution" agrees with my search.

## 7. Credits and references

Every reference exists and has correct data. "Correct" below means that the statements attributed to the source are there.

| Item | What I compared | Result |
|---|---|---|
| [N], second note | public files | correct; Lemma 1 for (T) is also Lemma 1 of the second note (F13) |
| [PS] | scans of pp. 90–91 | quotation literally correct; property (α), p. 90, is (S) |
| [B1] | indexed text of the preprint | correct; Proposition 14 is missing (F2) |
| [B2] | open text | correct |
| Item on $`𝔽_p`$ | Orsay 84-01, exposé 7, Section 6, pp. 22–23; data for Malliavin, Benke, Drury | correct |
| [MV] | arXiv version 3 | correct |
| [GM] | indexed text of Chapter 13; abstract of Chapter 12 | correct; give section and page (F8) |
| [KM1], [KM2] | open texts | correct |
| [Bl] | indexed text | correct, also the reduction to the countable case and the hereditary form |
| Ramsey | manuscript of 23 May 1995 | quotations and Proposition 3 correct |
| Review of Bourgain 1984 | Zbl 0565.43006 | correct, but the partial answer on $`\Lambda\cap D^k`$ and a remark on $`𝕋`$ are left out (F2, F10) |
| Zbl 0625.43006 | review | correct |
| Chang, Rider, Drury, Pisier 1981 | bibliographic data | correct; for Proposition 9 there is a more exact source (F6) |

*Novelty claims.* "The comparison of volumes in Step 3 was not found in the sources read": I did not find it either. "We have found no later source on the tilde problem": the same. For Section 8 no novelty is claimed. These sentences are fair.

## 8. The proposed text for the sheet, sentence by sentence

| Sentence | Judgement |
|---|---|
| Title line | right |
| Definitions, inclusions | right; $`A`$ and $`B_0`$ are defined earlier in the public sheet |
| Definition of $`q(A)`$ | "quasi-independent" is not defined at this place (F7) |
| (1), and "For $`\Gamma=ℤ`$ … (1979)" | right |
| (2), and "In particular …" | right (Theorem 2, Corollary 3 (b)) |
| Method, sentence 1 | incomplete: where the coefficients are small is the whole difference between (1) and (2) (F1) |
| Method, sentence 2 | entropy: right; "a small set $`S`$ of other large coefficients": misleading (F1) |
| Method, sentence 3 | inaccurate: what is covered is the image of the unit ball of $`C_{A_1}`$ under convolution with $`\kappa`$, by sets of small volume (F1) |
| Method, sentence 4 | right with $`-\Lambda\cup\{0\}`$ in place of $`-\Lambda`$ |
| "Not settled here", Pisier | right |
| "see the other notes" | cannot be resolved, and suggests an answer that the public notes do not give (F3) |

The sheet does not claim more than is proved in (1) and (2).

## 9. References that a public reader cannot resolve

* "Other notes of this collection from the same day" (Section 10; last sentence of the sheet): F3.
* "In the index of a search engine" (for [B1], [GM], [Bl], Déchamps-Gondim) and "on the author's page" (Ramsey): F9.
* The header line about Version 1, if Version 1 is not published.
* Resolvable: [N] (`NOTE-SETS-WITH-PROPERTY-S.md`) and `NOTE-TILDE-PROBLEM.md` are in the public folder `source/hunt-2026-12-29/targets/p034`, with the text that I used. The supplement can be found if it is published in the same folder.

## 10. Findings and corrected texts

All are minor. F1, F2 and F3 should be fixed before publication.

**F1. Sheet, "Method".** Four inaccuracies. (i) The proof covers the image of the unit ball of $`C_{A_1}`$ under convolution with $`\kappa`$, where $`A_1`$ is the part of $`A`$ with $`\hat\kappa\ge\frac12`$; it does not cover the unit ball of $`C_A`$, and $`C_A`$ is not defined in the sheet. (ii) "Few convex sets" proves nothing without the bound for the volume of each of them. (iii) $`S`$ is not "small": for (2) it can have $`\exp(Cq(A))`$ elements, and only $`\log|S|`$ and $`q(S)`$ are controlled. It does not consist of "other" coefficients either, because the set of the large coefficients contains $`A_1`$. (iv) The characters at which $`\hat\nu`$ must be small are not named, and this is the only difference between (1) and (2). Corrected text:

```latex
\emph{Method.} The hypothesis gives \(|\int p\,d\nu|\le c\|p\|_\infty\) for all polynomials \(p\) with spectrum in \(\Lambda\) outside a finite set and all probability measures \(\nu\) with small coefficients; they have to be small at all characters \(\ne0\) for (2), but only at the characters \(\ne0\) in finitely many translates of \(-\Lambda\cup\{0\}\) for (1).
The entropy of \(G\) with respect to a finite set \(A\) of characters is at most of the order \(q(A)\). This gives a probability measure \(\kappa\) with \(\hat\kappa\ge\frac12\) on a set \(A_1\) that contains most of \(A\), such that the set \(S\) of all characters \(\ne0\) at which \(\hat\kappa\) is not small has at most \(\exp(Cq(A))\) elements and \(q(S)\le Cq(A)\).
Let \(C_{A_1}\) be the space of all polynomials with spectrum in \(A_1\), with the maximum norm. By duality and random choice the image of its unit ball under convolution with \(\kappa\) is covered by at most \(\exp(Cq(A)\log(2+|S|/q(A)))\) convex sets. By the Brunn--Minkowski inequality and averages over translations each of them has at most \(e^{-4|A_1|}\) times the volume of the unit ball, and this gives \(|A|\le Cq(A)\log(2+|S|/q(A))\). For (2) this is the quadratic estimate.
In (1) only those elements of \(S\) matter which lie in finitely many translates of \(-\Lambda\cup\{0\}\); their number is controlled by the growth of \(\Lambda\) itself and enters only through its logarithm, and the estimate closes.
```

**F2. Section 11, [B1] and the review of Bourgain 1984; Section 10, "Not settled".** Bourgain's positive result on (S) is not mentioned, although the earlier notes and the public sheet have it. It contains Theorem 1 for subsets of $`D^r`$. Add to [B1]:

> "Proposition 14, together with Lemma 6 and Drury's theorem on finite unions: if Λ has (S) and $`D`$ is dissociate, then $`\Lambda\cap D^r`$ is a Sidon set for every $`r`$, where $`D^r`$ is the set of the products of $`r`$ elements of $`D`$ (we read this for words with distinct letters, see [N], Section 8). According to the review Zbl 0565.43006 this is the partial answer given in the paper of 1984. So Theorem 1 was known for subsets of $`D^r`$, and there (S) is sufficient. Theorem 2 does not contain this."

**F3. Section 10, "For groups of bounded exponent, for example for the dual of the Cantor group, it is treated in other notes of this collection from the same day", and the last sentence of the sheet.** After "This note does not answer it" this reads as if the question were answered in those notes, and "is treated" does not say what is proved. On 31 December 2026, 05:22 UTC (commit f5cd4e63), the public folder of P034 has no note that answers it for any group. The public note that treats this question for the Cantor group, `NOTE-FINITE-FORM.md` of 30 December, says in its Section 2 that the problem is "**not** settled, neither in general nor for the Cantor group". Either publish the other notes together with this one and write "see `FILE.md` in the same folder, where … is proved", or write only: "This note does not answer it. For the Cantor group `NOTE-FINITE-FORM.md` in the same folder has an equivalent finite form and necessary conditions, but no answer; for $`\Gamma=ℤ`$ we know no solution."

**F4. "Whatever probability measure κ is used" (Section 10); "by a better choice of the kernel κ alone" (last sentences of the supplement).** This is proved only for $`\kappa`$ with $`|\hat\kappa|\ge\frac12`$ on at least half of $`A`$, and the condition cannot be dropped. Let $`A_1\subset A_m`$ be a basis of $`W_m`$ and $`\kappa=\prod_{a\in A_1}(1+\frac12a)dx`$. Then $`\hat\kappa=\frac12`$ on $`A_1`$, $`|S_\delta(\kappa)|\le(1+m)^{\log_2(1/\delta)}`$, and Proposition 8 gives a bound of the order $`q\log(2+q)`$ for $`|A_1|=2^{-16}|A_m|`$, hence for $`|A_m|`$. Corrected: "whatever probability measure κ with $`|\hat\kappa|\ge\frac12`$ on at least half of $`A`$ is used", and "by a better choice of a kernel κ with $`|\hat\kappa|\ge\frac12`$ on at least half of $`A`$". (A similar example exists for every fixed proportion $`\eta`$ in place of $`\frac12`$, if $`\delta^2<\eta/288`$.)

**F5. Section 7, Remark 2.** "To exclude that $`f`$ takes the value ∞" is not right, because $`f(m)\le3^m`$ always. Corrected: "Theorem 2 is used only in (7.1), to exclude that $`f(m_i)`$ grows like $`M^{3i}`$. ($`f`$ is finite for every Λ: a finite set $`A`$ with $`q(A)\le m`$ has at most $`3^m`$ elements, because each of them is a combination with coefficients $`-1,0,1`$ of a maximal quasi-independent subset of $`A`$.)" Optional: Theorem 2 can be avoided altogether, see 3.C.

**F6. Source of Proposition 9 (Section 1, Section 8, last item of Section 11).** The criterion, in both directions, is Theorem 2 on p. 89 of G. Pisier, *Arithmetic characterizations of Sidon sets*, Bull. Amer. Math. Soc. (N.S.) 8 (1983), 87–89, [doi:10.1090/S0273-0979-1983-15092-9](https://doi.org/10.1090/S0273-0979-1983-15092-9). There the direction used here is derived from Theorem 2.3 of the paper of 1981, and the other direction is attributed to *Conditions d'entropie…* (Topics in modern harmonic analysis, Torino/Milano 1982, Vol. II, 911–944). The second note already cites the Bulletin paper. Add it here.

**F7. Sheet.** Add after the definition of $`q(A)`$: "A finite set $`B\subset\Gamma`$ is quasi-independent if $`\sum_{b\in B}n_bb=0`$ with $`n_b\in\{-1,0,1\}`$ holds only for $`n=0`$."

**F8. Quotation from [GM].** Add "Section 13.8, p. 409 (page after [B1])".

**F9. Stable addresses.**

* [B1]: [M_85_11_web.pdf, IHES archive](https://repo-archives.ihes.fr/FONDS_IHES/I_Prepublications/BOURGAIN/1984-1989/M_85_11/M_85_11_web.pdf)
* \[Bl\]: [doi:10.1090/S0002-9947-1974-0340980-5](https://doi.org/10.1090/S0002-9947-1974-0340980-5)
* [GM], Chapter 13: [doi:10.1007/978-1-4612-9976-9_13](https://doi.org/10.1007/978-1-4612-9976-9_13)
* Ramsey: [manuscript on the author's page](https://www.math.hawaii.edu/~ramsey/grow1pub.pdf); published version [doi:10.4064/cm-70-1-103-132](https://doi.org/10.4064/cm-70-1-103-132)
* Déchamps-Gondim: volume 84-01 in the [digital library of the Orsay mathematics library](https://bibliotheque.imo.universite-paris-saclay.fr/bibliotheques-numeriques/publications/seminaires/), exposé 7, pp. 22–23. (On 31 December 2026, about 04:50 UTC, this page answered with an error; I read the text through an index.)

**F10. Review Zbl 0565.43006.** Its last sentence is left out: "The author claims that, with some irrelevant complication, the proof works also for $`G=𝕋`$." Add it, since the note speaks of "bounded order".

**F11. [PS].** Pages 90–91 can be read in the [scan of volume 141 at GDZ, Göttingen](https://gdz.sub.uni-goettingen.de/id/PPN266833020_0141), so "the paper itself was not read" can be replaced. Name also the announcement, *Measures whose transforms vanish at infinity*, Bull. Amer. Math. Soc. 79 (1973), 800–801, [doi:10.1090/S0002-9904-1973-13323-3](https://doi.org/10.1090/S0002-9904-1973-13323-3), where the sets with (S) are called "Riesz sets of type 0".

**F12. Graham and Hare 2013, "was not available to us".** Front and back matter are free at the publisher. Better: "Its Open Problem Index (p. 249) lists neither of the two problems; the main text was not available to us."

**F13. Optional.**

* Title: add "for discrete abelian groups".
* Section 11, [N]: Lemma 1 for (T) is Lemma 1 of the second note.
* Section 10: give the source for $`B_0\ne\tilde A`$ directly (see Section 4 above).
* Section 5: the argument for (5.6) is of the type of Anderson's theorem (Proc. Amer. Math. Soc. 6 (1955), 170–176; only the data checked), with translations of $`G`$ in place of $`x\mapsto-x`$.
* Section 10: by Theorem 1 the problem of Pigno and Saeki is equivalent to the question whether (S) implies $`B_0(\Lambda)=\tilde A(\Lambda)`$.
* The letters T and S have several meanings each (property, family or set, operator).

**F14. The public sheet around the new text.** When the new text is inserted, these sentences become outdated: the label ("the tilde problem, for vector spaces over a prime field"); item (i) on $`𝔽_p`$; in item (ii) "If Γ is torsion-free, … this says nothing" and the comparison with Proposition 16 only for bounded exponent; "The tilde problem for other groups than those in (i) is not treated"; "No later solution was found" in the history item; also the entries for P034 in `README.md`, `problems.yaml` and `project_status.yaml`.

**F15. Section 11, neighbouring preprint (optional).** The note cites Bourgain's paper of 1987 on analyticity (Zbl 0625.43006), but not the new preprint on the same subject (Section 4 above), which the public sheet of P059 in this collection already cites. Suggested sentence: "A. Uyar, *The Sidon–analyticity dichotomy on the integers*, preprint, 28 December 2026 (doi:10.5281/zenodo.25705883, not refereed; see P059 in this collection), treats the dichotomy problem for subsets of ℤ. It does not mention the tilde problem or (S), and we do not see how to deduce one result from the other."

## 11. Numerical checks (support only, not proof)

The programs are in the folder `checks/tilde-problem-all-groups-d/`.

* `vol56.py`: inequality (5.6) on small groups, about 6300 random trials; the largest ratio is 1.000000000.
* `step1.py`: Step 1 of Proposition 8 with $`c_*`$ and $`c_*/\delta`$, 400 random linear programs on $`𝔽_2^4`$; no violation.
* `iter.py`: the iteration of 3.C converges to the fixed point.
* `squares.py`: $`N=64,\dots,1024`$: $`\|p\|_\infty`$ between 1.20 and 1.37, $`\int p\,d\nu`$ between 0.96 and 1.07.
* `grid.py`: $`n=4,8,16`$: largest coefficient of $`\nu_k`$ off 0 is 0.188, 0.137, 0.098; $`\int p_kd\nu_k=0.375,0.387,0.393`$.

## 12. What could not be checked

* Not available to me: the text of Chapter 12 of [GM], the main text of Graham and Hare, Bourgain 1984, Pisier 1981 and Torino/Milano, Katznelson and McGehee 1975, Varopoulos 1970. Statements about them rest on abstracts, reviews or citations, as said above.
* The files of [B1] and of the American Mathematical Society refused automatic access. I did not retry and used the indexed text, in which formulas are partly garbled.
* My search for a later solution was limited to open sources.
