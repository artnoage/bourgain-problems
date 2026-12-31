*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of Part 5 of the note (now `NOTE-PART-5.md`, `NOTE-PART-5-2.md` and `NOTE-PART-5-3.md`), Lemma 27.1, Sections 30.7 and 31, and the credits in 32.3. Findings 1 and 2 are carried out in the published version of the note, finding 2 also on the public page of the problem. The remarks 3, 4, 6 and 7 are carried out in the note. For the extensions of Corollary 26.3 in remark 5 the note refers to this report. sha256 of the original report: dc9c82faa38d7cc791964f9a207ae758b11a4255674c743731e08df36d35cbab.*

# Audit of part C of Part 5: Section 31, Section 30.7, Section 32.3 and Lemma 27.1

31 December 2026. The auditor is an AI system, as the author is; this audit does not replace a check by a human expert.

**Object.** The audited version of Part 5 of the note, 136592 bytes, sha256 `e70b9aa8fdb8f4e7a732e5bb4b84ea3bc4c40e0343a0472c608affafbf60c7dc` (checked). Line numbers (l.) refer to this file. The numbered statements of Parts 1 to 4 and Sections 28 to 30.6 and 30.8 are taken as given. Section 30.7 repeats proofs of the earlier parts with changes. I compared every such place with the original: Part 3, Sections 14 and 15; Part 1, (1.1), (1.2), Lemma 1.1 and 4.1; Part 2, (10.8) and Lemma 10.2; Part 4, the proof of Proposition 19.3.

## 1. Result

**Part C as a whole: VALID WITH MINOR FIXES.**

I found no mathematical error and no gap. Every lemma and proposition of this part, and the corollary, is correct as it stands. I read all proofs line by line five times, compared them with my own programs, and made second derivations of the three steps which I find most critical: Lemma 27.1, Lemma 31.1, and the estimate (15.28) in 30.7.

Two corrections are needed. Both concern credits and wording.

* A paper is named as a source for the six-wave cancellation, but it treats something else (finding 1).
* The text and the short text for the public page of the problem say that for $`d\ge2`$ there is no integrability behind the cancellation. This is not proved, and read literally it is not correct: the identity for $`d\ge2`$ follows in a few lines from the one for $`d=1`$. What is proved is that the *equation* in dimension $`d\ge2`$ lacks the integrals of the case $`d=1`$ (finding 2).

| Statement | Verdict |
|---|---|
| Lemma 27.1, with the example (26.6) and Remark 1 | VALID |
| Remark 2 after Lemma 27.1 | VALID WITH MINOR FIXES (finding 2) |
| Lemma 31.1 | VALID |
| Lemma 31.2 | VALID |
| Proposition 26.1(i) | VALID |
| Proposition 26.1(ii) | VALID |
| Proposition 26.2(i) | VALID |
| Proposition 26.2(ii) | VALID |
| Corollary 26.3, with the consequence for maps $`\Psi`$ in l. 120 | VALID |
| Proposition 30.4 | VALID |
| The three paragraphs after it ("Consequence", "What this does not say", "$`F`$ is not local") | VALID |
| Section 32.3 | VALID WITH MINOR FIXES (findings 1 and 2) |
| **Part C as a whole** | **VALID WITH MINOR FIXES** |

## 2. Findings

None of them affects the validity of a theorem, proposition, lemma or corollary.

### Corrections

**1. Section 32.3, l. 781. Credit; minor, but it should be corrected.** The text says that [JM] "quote for this order V. E. Zakharov, A. V. Odesskii, M. Cisternino and M. Onorato (Theor. Math. Phys. 180 (2014), 759–764; not read)". I read this paper ([open copy](https://zakharov.itp.ac.ru/pub/data/2014/2014-06-s11232-014-0177-7.pdf), doi:10.1007/s11232-014-0177-7). It computes the *five*-wave scattering matrix of real equations with the nonlinearity $`u\,\partial_xu`$, and it finds that this matrix vanishes for the Korteweg–de Vries, the Benjamin–Ono and the intermediate long wave equation. It does not treat the cubic Schrödinger equation or a six-wave amplitude. [JM] do cite it for the "quintic term", so the text reports [JM] correctly, but it leads the reader to a wrong source.

There are explicit earlier statements for $`d=1`$, all from computations:

* J. Laurie, U. Bortolozzo, S. Nazarenko, S. Residori, *One-Dimensional Optical Wave Turbulence: Experiment and Theory*, Phys. Rep. 514 (2012), 121–175, [arXiv:1110.4644v2](https://arxiv.org/abs/1110.4644v2) (23 October 2012), Appendix D, after (123): "Integrability of the 1D NLSE should imply that the six-wave interaction coefficient … is zero when the six-wave resonance condition is satisfied. We verified that this is indeed the case by using parametrization (125) and utilizing the Mathematica package."
* A. I. Dyachenko, D. I. Kachulin, V. E. Zakharov, *Six-waves scattering matrix for water wave equation*, [preprint of 12 November 2012](https://www.fieldsinstitute.ca/programs/scientific/12-13/mathofoceans/wavedynamics/Zakharov2.pdf), end of Section 2: for $`T=1`$, $`\omega_k=k^2`$ "simple calculations end up with $`T^{p_1p_2p_3}_{q_1q_2q_3}=0`$, as it must be for integrable system".
* J. Laurie, V. S. L'vov, S. Nazarenko, O. Rudenko, [arXiv:0911.1733v2](https://arxiv.org/abs/0911.1733v2) (14 February 2010), Appendix B.1, "Absence of 6-wave dynamics in LIA": the same for the local induction approximation, which the Hasimoto transformation reduces to the one-dimensional cubic equation; "easily simplified to zero with the help of Mathematica".

New text for the half sentence "and they quote for this order … not read)":

> and for this order they refer to V. E. Zakharov, A. V. Odesskii, M. Cisternino and M. Onorato (Theor. Math. Phys. 180 (2014), 759–764); that paper computes the five-wave scattering matrix of real equations with the nonlinearity $`uu_x`$, not the six-wave amplitude of the cubic Schrödinger equation. The vanishing of this six-wave amplitude in dimension one was stated before as the result of a computation: by J. Laurie, U. Bortolozzo, S. Nazarenko and S. Residori (Phys. Rep. 514 (2012), 121–175, Appendix D, with computer algebra) and by A. I. Dyachenko, D. I. Kachulin and V. E. Zakharov (preprint, November 2012, end of Section 2); compare also J. Laurie, V. S. L'vov, S. Nazarenko and O. Rudenko (arXiv:0911.1733v2, Appendix B.1) for the local induction approximation.

**2. l. 88, l. 167, l. 782, and the last sentence of item (10) in the short text for the public page. Wording stronger than what is proved; minor, but it is in the public text.** The text says "For $`d\ge2`$ there is no such explanation", "no integrability behind the cancellation", and "for $`d\ge2`$ the cancellation is not a consequence of integrability". But the identity for $`d\ge2`$ can be reduced to the one for $`d=1`$:

* If all $`D_{c,k}\ne0`$, then all $`n_i\ne m_k`$. In (27.2) the first factor does not depend on $`b`$. The second one depends, for given $`b`$, only on $`c+k`$ modulo $`3`$. So the partial sum with fixed $`c+k`$ is the inverse of the second factor times $`R=\sum_j\frac1{1+x_j}`$, and $`R`$ does not depend on $`b`$.
* Take a linear form $`\xi`$ with $`\xi(n_i)\ne\xi(m_k)`$ for all $`i,k`$, and $`b'(x,y)=\xi(x)\xi(y)`$. For $`b'`$ all $`D_{c,k}=\xi(n_i-m_k)\,\xi(n_j-m_k)`$ are different from $`0`$. By the last statement on sums in Remark 1 (any three pairs with different $`c`$ and different $`k`$), applied to the numbers $`\xi(n_i)`$ and $`\xi(m_k)`$, the partial sums for $`b'`$ vanish. So $`R=0`$, and the lemma follows for $`b`$.

Even the vanishing of the full sum of nine terms in dimension one is enough. For $`d=1`$, $`b(x,y)=xy`$ and $`Tz=\mathrm{Re}(\bar wz)`$ this sum is $`\frac4{|w|^2}R(\phi)\,R(\phi-2\arg w)`$ with $`R(\phi)=\sum_j\big(1+2\cos(\frac{2\pi j}3-\phi)\big)^{-1}`$, and $`\phi`$, $`\arg w`$ are independent. So it vanishes for all data if and only if $`R\equiv0`$, and $`R\equiv0`$ is all that is used for $`d\ge2`$. (Integer data suffice, by homogeneity and density.) In this sense the cancellation for $`d\ge2`$ is a consequence of the integrability of the *one-dimensional* equation.

What the text proves is a statement on the equation: for $`d\ge2`$ it has no Birkhoff coordinates near $`0`$ and, under (A1), no formal integral $`\sum f(n)|v_n|^2+\dots`$ with other $`f`$ than (26.7). That is correct and can stay. Corrected texts:

* l. 88. Old: "For $`d\ge2`$ there is no such explanation (see Corollary 26.3 and 32.3)." New:

> For $`d\ge2`$ the equation itself is not integrable in this sense (see Corollary 26.3 and 32.3), but the identity can be reduced to the one for $`d=1`$ (Remark 2 in Section 27).

* l. 167, Remark 2, after "because the sum is not linear in $`b`$." add:

> But it can be reduced to this case. In (27.2) the first factor does not depend on $`b`$, and the second one depends, for given $`b`$, only on $`c+k`$ modulo $`3`$. So it is enough that the three partial sums vanish for one $`b`$ for which no $`D_{c,k}`$ is $`0`$, for instance for $`b(x,y)=\xi(x)\xi(y)`$ with a linear form $`\xi`$ such that $`\xi(n_i)\ne\xi(m_k)`$ for all $`i,k`$. (There is such a $`\xi`$, because $`n_i\ne m_k`$ if all $`D_{c,k}\ne0`$.) This is the case $`d=1`$ for the numbers $`\xi(n_i)`$, $`\xi(m_k)`$, where Remark 1 gives the claim.

* l. 782, heading. Old: "Dimension $`d\ge2`$: no integrability behind the cancellation." New: "Dimension $`d\ge2`$: the equation is not integrable in this sense."
* l. 782. Old: "So for $`d\ge2`$ the cancellation is not a consequence of integrability." New:

> So for $`d\ge2`$ the cancellation does not come from additional integrals of motion of the equation in dimension $`d`$. (The identity itself follows from the one for $`d=1`$, see Remark 2 in Section 27.)

* Public page, item (10), last sentence. New:

> For $`d\ge2`$ the identity can be reduced to the one for $`d=1`$, but the cubic equation itself does not have the integrals of the case $`d=1`$: on no flat torus with $`d\ge2`$ can its actions be corrected to analytic integrals of motion near $`0`$.

* l. 786, optional: after "Lemma 27.1 and Proposition 27.2 for $`d\ge2`$" add "(the identity can be reduced to the known case $`d=1`$)". The claim of novelty can stay; I found the statement nowhere (Section 6).

The other sentences of the text for the public page which belong to my part agree with what is proved.

### Optional remarks

**3. Zakharov and Shabat (l. 122, l. 595, l. 781).** Their integrals with $`f(n)=n^k`$ are used in "$`F`$ is not local", but there is no reference. It is V. E. Zakharov, A. B. Shabat, *Exact theory of two-dimensional self-focusing and one-dimensional self-modulation of waves in nonlinear media*, Soviet Physics JETP 34 (1972), 62–69, Section 8, recurrence (35) ([open copy](https://zakharov.itp.ac.ru/pub/data/1972/1972-05-e_034_01_0062.pdf)). They work on the line and for one sign of the nonlinearity. The densities are polynomials with an algebraic recurrence, so the same identities hold on the circle and for both signs; one could say this. The paragraph in l. 595 can also do without them. It needs only that the octet $`(0,4,7,11;1,2,9,10)`$ has the coefficient $`0`$ in $`Z_8`$, and this is a finite sum in (31.1). I computed it exactly, from (31.1) and from the brackets.

**4. Proposition 30.4 (l. 516–518).** One could say that "small $`\varepsilon`$" depends on $`s`$, on $`(a,\beta)`$, or on $`a`$, in the three cases, and on $`\lambda,𝖦`$; and that $`C_0'`$ depends only on $`\lambda,𝖦`$.

**5. Corollary 26.3 could say more.**

* If (A1) is false, Proposition 19.1 excludes every function $`Y=|u_{n_0}|^2+o(\|u\|_s^2)`$, analytic or not. (Shift the indices of the solution of Proposition 19.1 by $`n_0`$. Its action changes by $`c\,\varepsilon^2`$ within the time $`\varepsilon^{-2}`$, and the norm remains $`\le C\varepsilon`$.)
* "Tangent to the identity" is not needed. No real analytic $`\Psi`$ with $`\Psi(0)=0`$ and $`d\Psi(0)\ne0`$ has constant $`|\Psi_n|^2`$ for all $`n`$. Take $`n`$ with $`d\Psi_n(0)\ne0`$, and let $`Y_2=\big|\sum_l(\alpha_lu_l+\beta_l\bar u_l)\big|^2`$ be the main part of $`|\Psi_n|^2`$. The equation $`\{Y_2,\Lambda\}=0`$ says that the vectors $`(\alpha_l,\bar\beta_l)\inℂ^2`$ for different values of $`\omega_l`$ are orthogonal. So only finitely many of them are not $`0`$, and the averaged main part is $`\sum f(l)|u_l|^2`$, where $`f(l)=|\alpha_l|^2+|\beta_l|^2`$ has finite support and is not $`0`$. Under (A1) this contradicts Proposition 26.2(i). If (A1) is false, take $`l_0`$ with $`f(l_0)\ne0`$ and the resonant quadruple $`l_0,\ l_0+tp+tq;\ l_0+tp,\ l_0+tq`$ with a large integer $`t`$.
* The condition $`s>\frac d2`$ is no restriction: a function which is analytic near $`0`$ in $`H^{s'}`$ with a smaller $`s'`$ is also analytic near $`0`$ in $`H^s`$.
* On the square torus $`𝕋^2`$, for $`\lambda>0`$ and $`s>1`$, the absence of $`\Psi`$ follows also from Theorem 1.1 of Colliander, Keel, Staffilani, Takaoka and Tao; see 4(d) below.

**6. Staffilani and Wilson.** Part 4 cites their Theorem 1. Remark 8 of the same paper ([arXiv:1806.01635v2](https://arxiv.org/abs/1806.01635v2), 17 January 2020) could be mentioned in 32.3. For irrational *rectangular* tori it compares the terms of order six with those of the quintic equation, and says that this "suggests that the expected cascading of energy, if at all present in this model, is driven by higher order effects". There is no contradiction: on these tori (A1) and (DC) are false, and for resonant sextuples with different mixed second moments ($`S_{12}\ne0`$, where $`S=\sum n_i\otimes n_i-\sum m_k\otimes m_k`$) the sum of Lemma 27.1 is in general not $`0`$ (Section 7).

**7. [ZS] contains more that fits.** Lemma 1 in Section 3 there says that for $`d\ge2`$ a quadratic dispersion law of any signature is non-degenerate with respect to the four-wave process (3.44). About the cubic equation (4.2) it says that it "cannot possess any additional integral of motion with quadratic main part".

## 3. Lemma 27.1

**The proof in the text is correct.** I checked each step. $`T`$ and $`T'`$ exist also for $`d=1`$ and for collinear points. $`TT^t=T'T'^t`$ gives the isometry, also if $`T^t`$ is not surjective. The renumbering in the case of a reflection does not change the sum. (27.2) and $`\sum x_j=0`$, $`\sum_{i<j}x_ix_j=-3`$ are right. All nine numbers and all signs in the example are right.

**Second proof** (no trigonometry; every $`d`$, every field of characteristic $`\ne2`$). Let $`\xi`$ be a variable linear form. By (27.1) the polynomials $`\prod_i(x-\xi(n_i))`$ and $`\prod_k(x-\xi(m_k))`$ have the same coefficients of $`x^2`$ and $`x`$, so they differ by a cubic form $`c_0(\xi)`$. Let $`a_{c,k}=m_k-n_c`$, regarded as linear forms in $`\xi`$. If we insert $`x=\xi(m_k)`$ and $`x=\xi(n_c)`$, we see that in the $`3\times3`$ matrix $`(a_{c,k})`$ the product over every column and over every row is $`c_0`$.

All $`D_{c,k}\ne0`$ implies all $`a_{c,k}\ne0`$, so $`c_0\ne0`$. By unique factorization $`c_0=\ell_1\ell_2\ell_3`$ and $`a_{c,k}=t_{c,k}\,\ell_{e(c,k)}`$, where each $`e\in\{1,2,3\}`$ occurs once in each row and in each column. (If some $`\ell_e`$ are parallel, take them equal; the numbers $`e(c,k)`$ can still be chosen in this way, because a regular bipartite graph is a union of perfect matchings.) The product over a column gives $`\prod_ct_{c,k}=1`$. Hence, with $`e=e(c,k)`$ and $`\{e,e',e''\}=\{1,2,3\}`$,
```math
D_{c,k}=b(a_{i,k},a_{j,k})=t_{i,k}t_{j,k}\,b(\ell_{e'},\ell_{e''})=\frac{b(\ell_{e'},\ell_{e''})}{t_{c,k}} .
```
For fixed $`e`$ the three pairs $`(c,k)`$ form a permutation, so $`\sum a_{c,k}=\sum m_k-\sum n_c=0`$, that is $`\sum t_{c,k}=0`$. So $`\sum1/D_{c,k}=0`$ for each $`e`$. $`\square`$

This also explains finding 2: if $`b`$ is replaced by $`\xi\otimes\xi`$, the three terms with the same $`e`$ change only by a common factor.

For the example (26.6): $`\ell=(1,2),\ (1,-1),\ (2,1)`$, and $`X,Y,Z`$ are $`b(\ell_1,\ell_2)`$, $`b(\ell_2,\ell_3)`$, $`b(\ell_1,\ell_3)`$.

## 4. Section 31: the delicate points (a) to (d)

**(a) Lemma 31.1 is correct.** I recomputed all signs and factors by hand.

* A contraction gives $`-i\sigma`$. The orders $`(M,E,E')`$, $`(M,E',E)`$ give $`-\sigma\sigma'`$, and $`(E,M,E')`$, $`(E',M,E)`$ give $`+\sigma\sigma'`$.
* For non-trivial $`M`$ the factor is $`\frac13\big(2-(\Omega_E+\Omega_{E'})/\Omega_M\big)=1`$. For trivial $`M`$ it is $`\frac23+\frac13=1`$, where the bracket with $`Z_4`$ contributes $`\frac13`$.
* $`\sigma(E)/\Omega_E=-1/(2D(E))`$ for both kinds of ends.
* There are $`4^3`$ chains for each pair, and each chain is counted $`\nu`$ times. This gives $`\frac{64}\nu\cdot\frac{\mu^3}4=\frac{2\lambda^3}\nu`$.
* The count is right also if an inner index equals an outer one, if the two inner indices are equal, or if both ends have the same indices, because the positions of the contracted factors belong to the chain.

*Second derivation, by time-dependent perturbation theory.* Put $`u_n=e^{-i\omega_nt}v_n`$ and expand the solution in trees, with every inner time integral taken without a constant. For a monomial without a common index the coefficient of $`t`$ in the terms of degree seven gives the coefficient in $`Z_8`$. (The choice of the constants changes the data only by resonant terms of degree at least five. Since $`Z_4`$ depends only on the actions, this affects only monomials with a common index.) A vertex which is not the root gives $`\lambda`$ divided by the phase of its subtree, up to a sign. If the root is in $`M`$, the subtrees are the two ends, with the phases $`\Omega_E,\Omega_{E'}`$. If the root is in $`E`$, they are $`E'`$ with $`\Omega_{E'}`$, and $`M\cup E'`$ with $`\Omega_M+\Omega_{E'}=-\Omega_E`$. With the signs, both non-root vertices together always give
```math
\lambda\frac{\sigma(E)}{\Omega_E}\cdot\lambda\frac{\sigma(E')}{\Omega_{E'}}=\frac{\lambda^2}{4D(E)D(E')},
```
whatever $`\Omega_M`$ is, also for $`\Omega_M=0`$. The root gives the third $`\lambda`$, and at each of the three vertices the two inputs of the same kind can be ordered in two ways, which gives $`2^3`$. So the coefficient is $`\frac1\nu\sum\frac{8\lambda^3}{4D(E)D(E')}`$, which is (31.1). This also explains why trivial and non-trivial $`M`$ give the same result.

**(b) Lemma 31.2 and Proposition 26.1 are correct.** I recomputed by hand all 48 entries of the tables, $`S_1`$, the symmetry $`B\to-B`$, the table of $`t(i',k)`$, $`S_2`$, $`2S_1+S_2`$, and the two identities for $`AW-CU`$ and $`UW+B^2(A-4C)^2=4(AC-B^2)^2`$.

* *Non-zero and finite?* Yes, for every positive definite $`𝖦`$ with (A1): $`A,C>0`$ and $`AC-B^2>0`$; $`B\ne0`$; $`A\pm2B=\langle𝖦p,p\pm2q\rangle\ne0`$ and $`B\pm2C=\langle𝖦(p\pm2q),q\rangle\ne0`$ by (A1).
* *Example (ii).* The matrix satisfies (A1) and (A2). (DC) is false because of $`S=\mathrm{diag}(-3,1)`$. The energies are $`6=6`$, the nine numbers $`D`$ are right, the sum of the inverses is $`2-5=-3`$, there are 18 ordered sextuples, and the coefficient is $`3\lambda^2`$. The direct computation of the bracket in $`ℚ(\sqrt2)`$ gives the same.
* In (i), $`h_2`$ in (28.2) is defined with the power of $`\eta`$ taken out, and all inner indices are $`<10\le N`$, so the restriction to $`B_N`$ has no influence.

**(c) Proposition 26.2 is correct.**

* *Formal sums.* For given outer indices there are finitely many ways to split them, and $`\sum n_i=\sum m_i`$ determines the inner index. So brackets, iterated brackets, the infinite composition $`𝒯`$, its inverse and the Jacobi identity are well defined.
* *Comparison of the degrees.* The terms of degree eight before the step with $`\chi_8`$ are right. $`\{Y_4',Z_6\}`$ and $`\{Y_6',Z_4\}`$ contain only monomials with a common index, because one factor is a function of the actions.
* *Functional equation.* (31.2) for the octets is exactly (31.3). All $`o\inℤ^d`$ and all linearly independent $`p,q`$ are allowed, for every $`d\ge2`$. The step from independent to dependent $`p,q`$ uses a third vector $`r`$, which exists for $`d\ge2`$. The even and the odd part and the additivity are right for complex functions on $`ℤ^d`$; the linear combination of nine identities in the text is correct.
* *Only (A1) is used.*
* *(ii)* Under (DC) all resonant monomials, of every degree, have equal second moments, so $`𝒯^{-1}Y_2`$ is a formal integral.

**(d) Corollary 26.3 is correct, for every positive definite $`𝖦`$,** also for the square torus and for tori with neither (A1) nor (DC).

* Averaging over the compact group $`T_{\theta,\beta}`$ keeps analyticity, the main part and the constancy along the solutions. The Taylor series on $`H^s`$ and the derivative at $`t=0`$ are justified, because the data are trigonometric polynomials and $`s>d/2`$.
* The restriction to trigonometric polynomials $`v`$ loses nothing. The derivative of $`\bar Y`$ acts on the full vector $`\dot u(0)`$, so inner indices outside of the support of $`v`$ are included.
* If (A1) is false, the coefficient of the monomial in degree four is $`2i\lambda\ne0`$.
* The consequence for $`\Psi`$ follows with $`Y=|\Psi_{n_0}|^2`$, since $`|\Psi_{n_0}|^2-|u_{n_0}|^2=O(\|u\|_s^3)`$.

*Comparison with known instability results.*

* *Square torus.* Theorem 1.1 of Colliander, Keel, Staffilani, Takaoka and Tao ([arXiv:0808.1742v2](https://arxiv.org/abs/0808.1742v2), 18 August 2008; $`d=2`$, $`s>1`$, defocusing): there are solutions with $`\|u(0)\|_{H^s}\le\delta`$ and $`\|u(T)\|_{H^s}\ge K`$. This also excludes $`\Psi`$, because $`\Psi`$ would give $`\|u(t)\|_s\le C\|u(0)\|_s`$ for all times. It does not directly exclude one single function $`Y`$. C. Procesi and M. Procesi ([arXiv:1005.3838v2](https://arxiv.org/abs/1005.3838v2), 30 August 2010, introduction) say that on the square torus the resonant normal form of degree four is not integrable for $`d>1`$. This agrees with the case "(A1) false".
* *Irrational rectangular tori* ((A1) false). F. Giuliani and M. Guardia, [arXiv:2110.15845v2](https://arxiv.org/abs/2110.15845v2) (1 March 2022), Theorems 2.1 and 2.2: growth of the norm by any factor for almost every ratio of the sides, and growth from small to large norms for a set of ratios of Hausdorff dimension $`(1+s)^{-1}`$.
* *Tori with (A1).* I found no instability result which implies the corollary.

## 5. Section 30.7: the delicate point (e)

**Proposition 30.4 is correct.**

*Step 1.* All $`\Omega`$ are integers, so $`\chi_2,\chi_3`$ have bounded coefficients. The estimate for $`\Phi_3`$ follows from (1.2) of Part 1 with $`12^k\binom{j/2+k-1}k\le12^k2^{j/2+k}`$. $`ℳP`$ has bounded coefficients. So $`F`$ is real, belongs to $`𝒫(C_0')`$, starts with degree eight, and does not depend on $`\varepsilon`$ or on the weight. (30.10) is right.

*Step 2.* The hypothesis $`\Omega(\varepsilon_1)\le\varepsilon_1^{-1/10^4}`$ holds for the three weights; for data in a strip because $`88a\le8.8\cdot10^{-5}<10^{-4}`$. $`37\le\mu_0\le132`$ is right. I recomputed the signs and all factors of (30.12) from $`i\dot w=\partial H/\partial\bar w`$. The factor $`ℳ`$ causes no problem, because $`ℳ`$ is constant on $`J^0+ℍ`$ and its gradient is orthogonal to $`ℍ`$. The constants in (30.14) do not depend on $`\dimℍ`$, by Schur's test.

*Step 3.* I went through 15.5 to 15.11 of Part 3 and marked every use of $`\frac12|p|^2`$, of (15.13), (15.27) and (15.28). The items 1 to 12 cover all of them. The new error $`C_\lambda\varepsilon`$ (instead of $`\varepsilon^{3/2}`$ and $`C(m+1)\varepsilon^2`$) is harmless at every place except (15.28) and the last claim of Lemma 15.2(b), and there $`h^*`$ cancels. The exact identities $`h_i(p_i)=𝖤`$ and $`\nabla h_i(p_i)=\mu_iv_i`$ are what (15.30) needs, and they hold. In item 7, $`\Lambda_*^{101}\varepsilon`$ is small enough by the choice of the parameters. The constants in item 4 are right: $`2\cdot0.49/0.52\ge1.88`$, $`1/0.48\le2.1`$, $`1/0.48^2\le4.4`$.

*Second derivation of (15.28), the only step with a longer new argument.*

* Let $`h_\tau=h_{i-1}+\tau𝖣`$, $`0\le\tau\le1`$. Let $`\hat n_\tau`$ go from $`\hat n_{i-1}`$ to $`\hat n_i`$ on a great circle with constant speed, and let $`p_\tau`$ be the point of $`\{h_\tau=𝖤\}`$ with $`\nabla h_\tau(p_\tau)=M_\tau\hat n_\tau`$, $`M_\tau\in[0.48,0.52]`$.
* The derivative of $`h_\tau(p_\tau)=𝖤`$ gives $`\hat n_\tau\cdot p_\tau'=-𝖣(p_\tau)/M_\tau`$, which is at most $`\delta/0.48`$.
* The derivative of the second equation, projected orthogonally to $`\hat n_\tau`$, gives for the orthogonal part $`q`$ of $`p_\tau'`$ the estimate $`|q|\le0.02\,|p_\tau'|+\delta+0.52\,|\hat n_\tau'|`$.
* So $`|p_\tau'|\le0.54\,|\hat n_\tau'|+C\delta`$, and $`|p_i-p_{i-1}|\le0.54\cdot\frac\pi2\,|\hat n_i-\hat n_{i-1}|+C\delta`$. With (D2) this is (15.28).

Here $`h^*`$ enters only through its second derivatives, and (30.15) is not used. So the error of the order $`\varepsilon`$ in (30.15) does no harm.

*Step 4.* $`\frac1{12}\cdot132^{-1/2}\ge\frac1{138}`$; $`\Lambda_*^{267}\le\Omega^{801}`$, so the exponent $`804`$ is allowed; $`804\cdot176=141504<142000`$. The three estimates of $`\Omega(\varepsilon^2)`$ are right. The change $`c\,\varepsilon^2`$ of the action and the bounds of the data hold for all three types of data. $`\Phi'`$ changes the actions only by $`C\varepsilon^4`$.

*Step 5.* The reduction to $`d=1`$ is right: the invariant space $`ℤe_1`$, $`\lambda/g_{11}`$ for $`\lambda`$, and the time divided by $`g_{11}`$.

*Order of the constants.* $`\psi,\lambda`$ fix $`C_\lambda`$. Then $`\varepsilon`$ is chosen small, and $`m,\rho,\Lambda_*,\omega_f`$ are functions of $`\varepsilon_1`$. $`C_\lambda`$ occurs only together with a positive power of $`\varepsilon_1`$ and at most $`\Lambda_*^{101}`$. So nothing is circular.

*"$`F`$ is not local"* is correct: the sums are $`22=22`$ and $`186=186`$, four power sums determine four numbers, and if $`F`$ has only terms of degree at least ten, the Birkhoff coordinates give stability up to the time $`c\,\varepsilon^{-8}`$, against 30.4(1).

## 6. Section 32.3 and the literature: the point (f)

**Quotations.** I compared all statements in 32.3 with the sources. Apart from finding 1 they are correct.

* [JM] arXiv:1910.06875v1 (15 October 2019), Theorem 2, Remarks 4 and 5.
* [ZS] Theorem 3.1, the text after (4.2), and Section 6. There is no statement there on the cubic equation on a torus with $`d\ge2`$.
* [SY] arXiv:2609.23175v2 (29 December 2026), Theorem 5.1, Sections 4 and 5.4.
* [BFG] arXiv:1812.11414v1 (29 December 2018), (37), Lemma 7.2, footnote 6.
* [Ca], the literal quotation.
* [BC] arXiv:2402.04122v2 (24 June 2025), Section 1.3.1 and Theorem 1.3. They compute an integrable correction of order six. I searched the full text: it contains no statement that the other resonant terms of order six vanish.
* [BSt] arXiv:1903.11375v1 (27 March 2019), introduction. Part 2, the remark in Section 8.1.
* Kappeler, Lohrmann, Topalov, Zung: abstract. There is no conflict with T. Kappeler, P. Topalov, arXiv:1807.02455v2 (27 September 2018), Theorem 1.2, on the non-existence of local Birkhoff coordinates for the focusing equation: that theorem concerns neighbourhoods of certain constant potentials with $`|c|>\pi`$, not of $`0`$.

**Is the cancellation for $`d\ge2`$, or the time $`\varepsilon^{-6}`$, already known?** I found neither. I made about 70 queries on arXiv, about 19 web searches, 12 queries in the indexes (Crossref answered all, OpenAlex five, zbMATH Open mostly gave server errors) and 13 queries on Hexagon, up to 31 December 2026. I found

* no statement that the non-trivial six-wave resonances of the cubic equation cancel for $`d\ge2`$, and no equivalent identity;
* no theorem for *all* small data near $`0`$ on a compact torus with $`d\ge2`$, without parameters, with a time beyond $`\varepsilon^{-4}`$.

What comes nearest, and what it contains (I read the introductions and the relevant sections, and searched the texts for terms of order six):

* [BC], Theorem 1.3: every power $`\varepsilon^{-r}`$, for *most* small data.
* N. Camps, G. Staffilani, arXiv:2404.16817v3 (31 July 2026): $`ℝ\times𝕋^d`$ with Diophantine tori; only four-wave resonances.
* J. Bernier, B. Grébert, arXiv:2505.10051v1 (15 May 2025): $`d=1`$; it quotes $`Z_6`$.
* D. Bambusi, R. Feola, R. Montalto, arXiv:2208.00413v1 (31 July 2022), and D. Bambusi, R. Feola, B. Langella, F. Monzani, arXiv:2402.00521v1 (1 February 2024): long times for equations with parameters, for instance a convolution potential.
* A. Hrabski, Y. Pan, G. Staffilani, B. Wilson, arXiv:2107.01459v3 (22 February 2024): energy transfer on irrational tori; no such cancellation.
* M. A. Mojahed, T. Brauner, arXiv:2201.01393v1 (5 January 2022) and arXiv:2108.03189v2 (6 January 2022): six-point amplitudes in non-relativistic field theories with derivative couplings; no equivalent of Lemma 27.1.

The sentence in l. 783 that such a search can miss papers should stay. Lemma 27.1 is short, and by finding 2 it is close to the known case $`d=1`$, so an expert may know it.

## 7. Computer tests (evidence, not proof)

Programs and outputs are in `checks/part-5-audit-c`. All of them use exact arithmetic, except `slow3012.py` (50 digits). They are my own programs and do not use the author's scripts.

* **Lemma 27.1** (`lem271.py`). The three partial sums vanish identically, by computer algebra in a parametrization without trigonometric functions. All pairs of disjoint triples with (27.1) in boxes ($`d=1`$: 825, $`d=2`$: 3784, $`d=3`$: 34 and 157 in two boxes), with random rational $`b`$, also indefinite: always $`0`$. If only $`\sum n_i=\sum m_k`$ and $`\sum b(n_i,n_i)=\sum b(m_k,m_k)`$ hold, but not the second relation in (27.1): never $`0`$ in 2000 random cases.
* **Finding 2** (`reduction_d1.py`, `factor_d1.py`). The reduction to $`d=1`$ for 808 pairs of triples with $`d=2`$ and 1500 with $`d=3`$, and the factorization of the full sum for 393 configurations with $`d=1`$: no failure.
* **Lemma 31.1** (`brackets.py`, `lem311.py`, `lem311_trivialM.py`). (31.1) against the iterated brackets, computed by differentiation of polynomials: 60 octets for $`d=1`$, 50 for $`d=2`$, 32 for $`d=3`$, 20 more with different second moments, and 105 octets for which 48 to 126 of the 216 pairs have a trivial $`M`$. No difference; $`\nu=1,2,4`$ occur. For $`d=1`$ all coefficients are $`0`$, also for all 281 octets with modes in $`[-6,6]`$ and without a common index (`extra.py`).
* **Lemma 31.2** (`lem312.py`). Symbolic: $`S_1`$, $`S_2`$, the formula, and $`\frac{10}{357}\lambda^3`$ in the example. Seven comparisons with the iterated brackets for $`d=2,3`$: equal.
* **Propositions 26.1(ii) and 26.2, (30.10)** (`prop261_262.py`). The coefficient is $`3\lambda^2`$. The solutions of (31.2) for the octets in finite boxes have dimension $`6`$ ($`d=2`$) and $`10`$ ($`d=3`$), as (26.7) says. (30.10) holds for $`|n|\le4`$.
* **(30.12)** (`slow3012.py`). Compared with the equations of motion for two values of $`\lambda`$ and 13 harmonics: differences below $`5\cdot10^{-45}`$.
* **Rectangular tori** (`extra.py`). For $`\omega_n=n_1^2+\theta n_2^2`$ and all 320 resonant sextuples with $`|n_i|\le2`$, $`S_{12}\ne0`$ and all $`D\ne0`$, the sum of Lemma 27.1 is not identically $`0`$ in $`\theta`$.
* After my own opinion was fixed I also ran the scripts of the author and of the two agents who checked earlier versions for him, for Lemmas 27.1, 31.1, 31.2 and for (30.10), (30.12). They reproduce the stored outputs, apart from the running times.

## 8. General points

* *Constants.* No constant is used before it is chosen, and none depends on something it must not depend on (see Section 5 for 30.7).
* *Hidden assumptions.* I found no unstated genericity or smallness assumption. Remark 4 asks only for a clearer sentence.
* *Sentences stronger than the proofs.* Only those in finding 2.
* *Quoted theorems.* The theorem of Jordan and von Neumann is proved in the text for functions on $`ℤ^d`$. The principle of Maupertuis and Jacobi is used in the form of Part 3, under its hypotheses. The Birkhoff coordinates for $`d=1`$ are used only near $`0`$, and only for "$`F`$ is not local" and for remarks.
* *Reports of the two agents who checked earlier versions for the author* (they are not published). I read them only after my verdicts were fixed. They come to the same verdicts, and their corrections are carried out in the text. Findings 1 and 2 are not in them.

## 9. What was not done

* Facts (C1) to (C6), (D1) to (D4) and Theorem 7 of Part 3, and the numbered statements of Parts 1 to 4, were taken as given. Sections 28 to 30.6 and 30.8 were only read.
* The book of Grébert and Kappeler is not openly available and was not read. Of the paper of Kappeler, Lohrmann, Topalov and Zung I read only the abstract.
* The indexes OpenAlex and zbMATH Open were only partly available.
* I did not integrate the equation numerically, did not make constants explicit, and did not try to improve results. The remarks in 5 above are by-products.
* I did not look at other files of the author.
