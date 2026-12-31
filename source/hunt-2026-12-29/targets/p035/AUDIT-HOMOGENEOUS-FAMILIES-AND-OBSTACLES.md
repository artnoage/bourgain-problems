*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the texts. No human has checked it. The objects are the audited versions of `NOTE-DUNFORD-PETTIS-HOMOGENEOUS-FAMILIES.md` and `NOTE-OBSTACLES.md`, and a draft of the lines on the sheet of the problem. The findings are carried out in the published texts. The corrections F1, F3, F6 and F7 had been made by the author before he saw this report; for F1 his text is used, which contains the points of this report and a short proof that $`C^{(1)}(𝕋^2)^m`$ is isomorphic to a complemented subspace of $`C^{(1)}(𝕋^2)`$. F9 is carried out in the words of the author, with the same argument; the optional remark there is not added. Of the literature in F13 only the papers under the last point are not cited. F2 and the last sentence of F12 concern the draft of nine lines, which is not published in this form: the sheet of the problem has the lines 3, 4, 5 and 7 of the shorter version in Section 5, in three items and with small changes of wording. Another AI agent has read Section 4 and found no error. The programs are in `checks/homogeneous-families-and-obstacles/`. sha256 of the original report: 905a9ce07baceb86b0f30b0de4cf1849aeb980aa16a0c27414187b92565e70e4.*

# Audit of `NOTE-DUNFORD-PETTIS-HOMOGENEOUS-FAMILIES.md` and `NOTE-OBSTACLES.md`, and of a draft of nine lines on the sheet of the problem

31 December 2026. Written by an AI agent who had no part in writing the texts. I did not look for earlier reports on the texts.

**Object (sha256).**

| File | Hash | What was audited |
|---|---|---|
| `NOTE-DUNFORD-PETTIS-HOMOGENEOUS-FAMILIES.md`, audited version, called [HF] here | c88e15bb4454baaa66ea1cf3731bab7dd7b35e46d8cd41140131c007e1400869 | Sections 0 to 5 |
| `NOTE-OBSTACLES.md`, audited version | a8b7667f875aa64edf1884df33806eaa7f44e9c70f7822229ef2d2b8abd10857 | Propositions A and B, with the paragraphs "What this says" |
| Draft of nine lines on the sheet of the problem | 5f648a5f321646d4e7c6a65c8c03a8d8ca34fd12f7a3c9e0ac3803cdc4098f7f | the nine lines |

[FS] is `NOTE-DUNFORD-PETTIS-FURTHER-SPACES.md`, [Q] is `NOTE-DUNFORD-PETTIS-PLANE.md`, [R] is `NOTE-REDUCTION-TO-ARCS.md`. Their numbered statements are taken as given. So every statement on the DPP outside the class $`C(K)`$, $`L^\infty`$ is confirmed only on the condition that Theorem Q′ holds.

## 1. Result

**The part as a whole: VALID WITH MINOR FIXES.** I derived every statement again, line by line, and I give a second proof of Theorem 11.1(c) (Section 4). I found no gap. Two corrections are necessary before publication: the credit of Theorem 11.1(c) (F1) and one false bracket in the nine lines (F2). The other findings concern citations, credits and wording. No finding changes a statement. The proofs stay as they are; F9 adds one sentence to a proof, and F3 replaces one reference.

| Item | Verdict |
|---|---|
| (9.1) as quoted, (1.1), Lemma 11.6 | VALID (wording: F8) |
| Proposition 11.2 | VALID (missing credit: F4) |
| Theorem 11.1(a), (b) | VALID |
| Theorem 11.1(c) | VALID (statement and proof; the credit must be corrected: F1) |
| Corollary 11.3 | VALID |
| Theorem 11.4 | VALID |
| Theorem 11.5(a) | VALID (one sentence should be added: F9) |
| Theorem 11.5(b) | VALID WITH MINOR FIXES (F3, F5) |
| Section 5, Remarks 1 to 4 | VALID WITH MINOR FIXES (Remark 4: F6) |
| Proposition A, with "What this says" | VALID |
| Proposition B, with "What this says" | VALID (one sentence on $`m=1`$: F10) |
| The nine lines | VALID WITH MINOR FIXES (F2) |

## 2. Findings

### Necessary before publication

**F1. [HF], Section 0, "Credits", last sentence. The credit of Theorem 11.1(c) is too narrow.** The text credits A. Skvortsov only "for $`m=1`$ and these spaces", that is for $`C^{(k)}(𝕋^d)`$. But his draft contains Theorem 11.1(c) for $`m=1`$ and *all* families $`𝒯`$. Theorem 4.1 there says: "If each nonzero component of $`P`$ is a scalar multiple of a single differential monomial and there are at most $`N`$ nonzero components, then for every polynomial system $`Q`$, $`X_P\twoheadrightarrow X_Q\Longrightarrow N\ge\rho(Q)`$." Here $`X_P=C^{\{P_j(D)\}}(𝕋^d)`$, and $`\rho(Q)\ge r_a(Q)`$, the dimension of the span of the senior parts of $`Q`$ for a weight $`a`$. Take $`P=(\partial_1,\partial_2)`$, $`Q=𝒯`$, $`a=(1,1)`$; so the letter $`N`$ of the quotation has the value $`2`$. Then $`X_P`$ is $`C^{(1)}(𝕋^2)`$ modulo constants, hence isomorphic to $`C^{(1)}(𝕋^2)`$, and $`r_a(𝒯)`$ is the number $`N`$ of Theorem 11.1. Moreover $`C^{(1)}(𝕋^2)^m\cong C^{(1)}(𝕋^2)`$ for every $`m`$ (proof in Section 4 below), so the statement for all $`m`$ is equivalent to the one for $`m=1`$. The origin of the method, S. Hamad, is named in the published audit of [FS] and in Skvortsov's introduction, but not in [HF]. The other half of the credit is right: the proof is the one of Section 4.4 of the published audit, written for a general family. *Corrected text:*

> The proof of (c) is the one which the outside auditor of [FS] gave for the spaces $`C^{(k)}(𝕋^d)`$ (Section 4.4 of `AUDIT-DUNFORD-PETTIS-FURTHER-SPACES.md`). For $`m=1`$ the statement (c) is contained in Theorem 4.1 of A. Skvortsov, *On the isomorphic classification of spaces of smooth functions* (draft of 11 December 2026, doi 10.5281/zenodo.25092722, unrefereed): take $`P=(\partial_1,\partial_2)`$, $`Q=𝒯`$ and the weight $`(1,1)`$ there. The case of general $`m`$ is not more general, because $`C^{(1)}(𝕋^2)^m\cong C^{(1)}(𝕋^2)`$. The method goes back to S. Hamad (Hexagon 2611.01083v1).

**F2. The nine lines, second line. The bracket is false as written.** It says that the proofs in Section 1 of [Q] and in [R] "are written for the plane, but use no property of it". For [R] as a whole this is wrong. Lemma 6 (crossing), in Section 5 of [R], uses the Jordan curve theorem in the plane, and (5.4) rests on it. Lemma 7, in Section 6, orders graphs over an axis with *one* lateral variable. These are exactly the two properties of the plane which the next lines call missing for $`d\ge3`$. The bracket is right for Section 1 of [Q] and for Sections 1 to 4 of [R] (and for Lemma 5). *Corrected text:*

> [*remark*: the proofs in Section 1 of `NOTE-DUNFORD-PETTIS-PLANE.md` and in Sections 1 to 4 of `NOTE-REDUCTION-TO-ARCS.md` are written for the plane, but use no property of it]

### Should be corrected

**F3. [HF], Section 4(b), last sentence. The quoted proof of Kaufmann's Theorem 3.7 fails in the case that is used.** The theorem is right. But its printed proof (arXiv:1403.6605v2) uses Theorem 3.6 there, an embedding of the whole compact space into the *same* $`ℝ^n`$. For $`S^2`$ and $`n=2`$ no such embedding exists. [FS] says this in Section 5, Remark 2, and repairs it; [HF] is silent. *Corrected text:*

> $`\mathrm{Lip}_0(S^2)\cong\mathrm{Lip}_0(ℝ^2)`$ by Kaufmann, Theorem 3.7 (for the proof in the case of a sphere see [FS], Section 5, Remark 2, or F. Albiac, J. L. Ansorena, M. Cúth, M. Doucha, arXiv:2005.06555v2, Theorem 4.21).

The survey of R. J. Aliaga, arXiv:2612.39652v1 (text after Corollary 6.3), names the same source for spheres. A short direct proof: let $`L=\mathrm{Lip}_0(ℝ^2)`$; then $`L\cong\ell_\infty(L)`$ (Kaufmann, Theorem 3.1). Charts and a partition of unity show that $`\mathrm{Lip}_0(S^2)`$ is complemented in $`L^M\cong L`$. The closed hemisphere is a $`1`$-Lipschitz retract of $`S^2`$ (reflection) and bi-Lipschitz equivalent to a disc, so $`L`$ is complemented in $`\mathrm{Lip}_0(S^2)`$ (Corollary 3.5 there). Pełczyński's decomposition method gives the isomorphism.

**F4. [HF], Proposition 11.2. A credit is missing.** For divisors that are products of $`\partial_1`$ and $`\partial_2`$ the proposition is known. [KMS], Section 2.1: $`f\mapsto\partial_1^u\partial_2^vf`$ is an isomorphism of $`C_0^{\{T_j\partial_1^u\partial_2^v\}}(𝕋^2)`$ onto $`C_0^{\{T_j\}}(𝕋^2)`$, the subspaces of the functions without frequencies on the axes. [KMS], Section 1.4: "In [KM1] it was explained that passage to quite proper functions does not change the isomorphic type of the spaces we treat here" ("quite proper": no frequencies on finitely many given rational lines). These are step (i) and the result of steps (ii) to (iv) of the proof. In particular the examples after Theorem 11.1(b) follow in this way. For a general $`D`$ one only has to add that a linear factor $`a\cdot\partial`$, $`a\inℂ^2\setminus\{0\}`$, has its integer zeros on one rational line or only at $`0`$. *Text to be added to the credits:*

> For divisors which are products of $`\partial_1`$ and $`\partial_2`$ Proposition 11.2 follows from [KMS], Sections 1.4 and 2.1, where a part is quoted from S. V. Kislyakov and D. V. Maksimov, Zap. Nauchn. Sem. POMI 327 (2005), 78–97. For one operator ($`N=1`$) see also [KMS], Proposition 1.6.

**F5. [HF], Theorem 11.5(b). Credits are missing: both parts of (b) are known, for every Banach space $`X`$ in the place of $`ℝ^3`$.**

1. That $`ℋ`$ is isomorphic to a space of Lipschitz functions on the sphere (with the origin added as base point) is Proposition 3.5 of A. Mandal, arXiv:2512.04454v1 (4 December 2025).
2. That $`ℋ`$ is complemented is in Section 4.1.1 of A. Mandal, arXiv:2609.25931v1 (22 September 2026). Theorem 4.1 there gives the projection $`𝖡`$, by the same formula with an invariant mean. For an older projection, $`f\mapsto|x|f(x/|x|)`$, the author quotes his thesis.

The general principle is Lemma 3.2(4) of M. Cúth and M. Doucha, arXiv:2104.11519v1: if an amenable group acts by isometries on a Banach space, then the invariant elements of the dual are $`1`$-complemented. (Take the Lipschitz-free space over $`ℝ^3`$ and the isometries $`\delta_x\mapsto\lambda\delta_{x/\lambda}`$, $`\lambda>0`$.) What remains is the combination with Kaufmann's theorem and the consequence for the DPP. *Text to be added to the credits:*

> In (b) both parts are known for all Banach spaces: the isomorphism of $`ℋ`$ with a space of Lipschitz functions on the sphere (A. Mandal, arXiv:2512.04454v1, Proposition 3.5), and the projection by an invariant mean (A. Mandal, arXiv:2609.25931v1, Theorem 4.1; see also Lemma 3.2(4) of Cúth and Doucha).

*Optional simplification:* no invariant mean is needed. The estimates in the second half of the proof show that $`f\mapsto|x|f(x/|x|)`$ is a bounded projection of $`\mathrm{Lip}_0(ℝ^3)`$ onto $`ℋ`$.

**F6. [HF], Section 5, Remark 4. "I could not open this text" is out of date.** The PDF is openly available on Zenodo (record 25092722, file `smooth_spaces_unified.pdf`, 28 pages; the title of the record, "Isomorphic classification of C^k spaces on cubes", differs from that of the PDF). What the remark says is right. The proof of Theorem 4.6 there shows that every space $`X_P`$, $`P\ne0`$, has a complemented subspace isomorphic to $`C[0,1]`$, and that $`X_P\oplus Z\cong X_P`$ for complemented subspaces $`Z`$ of $`C(𝕋^{d+1})`$. The version on Hexagon (2612.01236v1) does not contain Section 4. *Corrected text:* delete the words that name the reader of an earlier version, and "; I could not open this text".

**F7. [HF], header.** "$`C^{(1)}(𝕋^2)^2`$" does not agree with Theorem 11.1(b) and the convention of complex functions. It is not false, by the Lemma in Section 4 below, but one should write "$`C^{(1)}(𝕋^2)`$". Internal names and the remarks on versions and readers have to be replaced for publication. `NOTE-OBSTACLES.md` has to be public if the lines on the sheet cite it.

### Small points of wording

**F8. [HF], (9.1).** Write "$`N\subsetℝ^2`$ with at least two points", as in [FS]. [FS] states the result on $`Z_d`$ for $`\partial_1,\partial_2`$: add "(permute the coordinates)". Lemma 11.6 uses complemented subspaces *of the duals*; the list does not name them, but they inherit the DPP.

**F9. [HF], Section 4, circle case.** "In the same way" hides a small argument. *Add:* "A curve whose length is the distance of its end points is an arc of the circle. For two points close to a given point it is the small arc between them, because the other one contains a point at a fixed distance. So small arcs are isometric to intervals, $`\Sigma`$ has a finite length $`2\ell`$, and the distance of two points is the length of the shorter of the two arcs between them." An optional remark: the circle occurs only for $`d=2`$, for finite groups of rotations. For $`d\ge3`$ the sphere is simply connected, so its quotient by the identity component of $`G`$ is an interval, and so is $`\Sigma`$.

**F10. Proposition B, sentence on $`m=1`$.** "because every bounded function on $`ℝ`$ is a derivative" is false as it stands (jumps). *Corrected:* "because every bounded measurable function on $`ℝ`$ is almost everywhere the derivative of a Lipschitz function".

**F11. Trivial cases, no effect on any statement.**
- Section 4(b): $`s=0`$ is not treated ($`|f(x)|\le|x|\,\|\varphi\|_\infty`$).
- 11.1(c), step (2): "in particular $`w(\omega)\ne0`$" needs $`\lambda\ne0`$. This holds, because otherwise $`U=0`$. One can also choose $`\omega`$ outside of the finitely many zeros of $`w`$ on $`S^1`$.
- 11.1(c), step (4): $`u_r`$ lies in a completion. So $`\hat u_r(\zeta)`$ should be defined by $`\widehat{T_ju_r}(\zeta)=\mathrm i^kT_j(\zeta)\hat u_r(\zeta)`$ for some $`j`$ with $`T_j(\zeta)\ne0`$, which exists for large $`r`$.
- Theorem 11.5: if $`\mathrm{Lip}_0(ℝ^d)^G\cong L^\infty`$, the DPP does not need Theorem Q′. The title says $`d\ge3`$, part (a) says $`d\ge2`$; both are right, and for $`d=2`$ the DPP is clear from (9.1), because the space is complemented in $`\mathrm{Lip}_0(ℝ^2)`$.

**F12. "What this says", (1), after Proposition A, and the fourth of the nine lines.** Write "can in general not be made" instead of "cannot be made". This agrees with (2) there and with the eighth line. In the fourth line the reference is not exact: that the strands meet is shown in `NOTE-PLANE-UNIFORM-MODULI.md`, proof of Lemma 2.4, which the proof of Lemma 2.3 quotes.

**F13. Optional literature.**
- *Theorem 11.1(c).* A forerunner of "no surjection" is A. Tselishchev, arXiv:2001.04456v1, Theorems 1 and 2: if $`N\ge2`$, then $`C^{𝒯}(𝕋^2)`$ is not isomorphic to a quotient of a space $`C(S)`$ and has no local unconditional structure.
- *Part A, "Order 1 (well known)".* P. Bonicatto and N. A. Gusev, *On the structure of divergence-free measures on* $`ℝ^2`$, arXiv:1912.10936v2 (23 November 2020), Main Theorem; or L. Baratchart, D. Hardin and C. Villalobos-Guillén, *Divergence-free measures in the plane and inverse potential problems in divergence form*, arXiv:2006.09072v2 (11 January 2021), Theorem 4.5. Both treat all finite measures.
- *Part A, (2) after the proof (square grids).* See also J.-F. Babadjian and F. Iurlano, *Piecewise rank-one approximation of vector fields with measure derivatives*, arXiv:2311.05335v1 (9 November 2023), Theorem 3.3: every function of bounded deformation on a bounded Lipschitz domain is an $`L^1`$-limit of piecewise rigid functions, and the masses converge if they are measured in a suitable norm.
- *Context of Proposition A.* G. De Philippis and F. Rindler, arXiv:1911.01356v2 (5 February 2020), Section 1: "no analogue of the coarea formula is known in BD". K. Bredies, J. A. Iglesias and D. Walter, arXiv:2404.12831v2 (22 September 2025), Theorem 5.5: for suitable norms the functions $`w𝟏_E`$ ($`w`$ an infinitesimal rigid motion, $`E`$ a simple set whose boundary is not flat) are extreme points of balls of the total deformation. Neither paper states Proposition A.

## 3. What was checked, line by line

### 3.1 [HF], Section 1

- **(9.1)** agrees with Theorem 9.1 of [FS], apart from F8.
- **(1.1)** $`\langle\mathrm ix,y\rangle=\mathrm i\langle x,y\rangle`$ gives $`\mathrm{Im}\,\langle x,y\rangle=-\mathrm{Re}\,\langle\mathrm ix,y\rangle`$, and $`x_n\to0`$ weakly implies $`\mathrm ix_n\to0`$ weakly. The argument repeats for all duals.
- **Lemma 11.6.** $`J:y\mapsto\tilde y`$ is linear with $`\|J\|\le1`$. For $`g\in Z_d^c`$ we have $`\langle g,Jy\rangle=\lim\langle g*\phi_n,y\rangle=\langle g,y\rangle`$, because $`g*\phi_n\to g`$ in norm. So $`RJ=\mathrm{id}`$ for the restriction $`R`$, and $`JR`$ is a projection of $`Z_d^*`$ onto a copy of $`(Z_d^c)^*`$. The adjoints of $`J`$ and $`R`$ do the same for all higher duals. The direct argument for $`Z_d^c`$ is right, and so is the passage to complex functions.

### 3.2 Proposition 11.2

- *Complex coefficients, lines without integer points.* For $`a\inℂ^2\setminus\{0\}`$ the group $`\{n\inℤ^2:a\cdot n=0\}`$ has rank at most $`1`$, and it contains $`n`$ if it contains a multiple $`jn`$, $`j\ne0`$. So it is $`\{0\}`$ or $`ℤm`$ with $`m`$ primitive. All cases are covered; $`\rho=0`$ is possible.
- *$`𝖰`$ for a seminorm with null space.* $`𝖰`$ is a convolution with a finite measure and commutes with $`T'_j`$. So $`\|T'_j𝖰f\|_\infty=\|𝖰T'_jf\|_\infty\le\|𝖰\|\|T'_jf\|_\infty`$. Hence $`𝖰`$ maps the null space into itself and passes to the quotient and to the completion. That the null space is $`\{0\}`$ is not needed.
- *(i)* $`D`$ maps the trigonometric polynomials onto $`𝖰`$(polynomials), and this is dense in the closed space $`𝖰Y`$. So the isometry is onto $`𝖰Y`$.
- *(ii)* $`x\mapsto m\cdot x`$ maps $`𝕋^2`$ onto $`𝕋`$, so the norms agree. If all $`T'_j(m)=0`$, then $`Y_m=\{0\}`$, as the text says, and this summand is absent from $`F`$.
- *(iii)* $`𝖤_0Y`$ is $`\{0\}`$ for $`\kappa>0`$ and one-dimensional for $`\kappa=0`$.
- *(iv)* $`D(km)=k^{\deg D}D(m)\ne0`$ for $`k\ne0`$, so $`Y_m\subset𝖰Y`$. $`Y'`$ is the kernel of a bounded projection of $`𝖰Y`$, so it is closed. The absorption is right.

### 3.3 Theorem 11.1(a), (b)

Milutin's theorem for complex functions follows from the real one by complexification. In (b) the $`L_j`$ span all linear forms, so $`\max_j\|L_jf\|_\infty`$ is equivalent to $`\max(\|\partial_1f\|_\infty,\|\partial_2f\|_\infty)`$. $`C^{(1)}_0`$ has a complemented copy of $`C[0,1]`$, so it absorbs the constants. The DPP of all duals follows from (9.1) for $`C^{(1)}(𝕋^2;ℝ^2)`$ and (1.1).

### 3.4 Theorem 11.1(c)

- *(1)* For fixed $`x`$ the integrand is a sum over $`j`$ of $`(𝖲H_j(x,\cdot))_j(x)`$, where $`H_j(x,\cdot)\in C^{(1)}(K)`$ is the $`j`$-th component of $`H(x,\cdot)`$. This gives the estimate. The functional is dominated by the seminorm $`C\int\sup_z|G(x,z)|\,dx`$ on the continuous functions on the compact space $`𝕋^2\times K`$. Hahn–Banach preserves this bound, and Riesz gives a measure. For open $`O\subset𝕋^2`$ the bound gives $`\lambda(O\times K)\le C|O|`$, so the first marginal is at most $`C\,dx`$.
- *(2)* The set $`\{(\omega,x,z):w(\omega)\in\mathrm{ran}\,B_1(x,z)\}`$ is Borel (a rank condition). Its sections in $`\omega`$ are finite, because a homogeneous polynomial $`\ne0`$ in two variables has finitely many real zeros on $`S^1`$, also with complex coefficients. So Fubini applies.
- *(3)* Arzelà–Ascoli on $`K`$; $`L^1(\lambda)`$ is separable, so weak* convergent subsequences exist.
- *(4)* The terms without $`\nabla f_r`$ are integrals of $`e^{-\mathrm i\xi_r\cdot x}`$ against measures on $`𝕋^2`$ with bounded density, up to an error $`C\|f_r-f\|_\infty`$. A commutation of $`𝖲`$ with the multiplication by $`\beta`$ is neither used nor true. The proof applies (1) to the function $`\beta f_r\in C^{(1)}(K)`$, and this is all it needs. The frequencies are $`\zeta=\xi_r+O(1)`$ with $`O(1)`$ from the finite spectrum of $`a`$, and $`\zeta/|\zeta|\to\omega`$. The products $`a\beta`$ span a dense subspace of $`C(𝕋^2\times K)`$, so $`\ell(B_1h)=0`$ $`\lambda`$-almost everywhere. A basis of the functionals $`\ell`$ suffices.
- *(5)* is right.
- Surjections which are only real-linear are covered by complexification. For $`N=2`$ step (2) fails, as it must by (b).

### 3.5 Corollary 11.3 and Theorem 11.4

- **11.3.** A quadratic form on $`ℂ^2`$ has a zero $`\ne0`$. A binary quadratic form $`\ne0`$ with discriminant $`0`$ is a square. The identity $`q+\frac{a^2}{4b}\xi_1^2=b(\xi_2+\frac a{2b}\xi_1)^2`$ is right, and $`b\ne0`$ gives independence.
- **11.4.** The integer zeros of $`a\cdot\xi`$, $`a\inℂ^d`$, form a subgroup, of any rank less than $`d`$. An elliptic factor contributes $`\{0\}`$. For $`P=1`$ we have $`𝒵=\emptyset`$, $`𝖰_P=1`$. $`𝖰_P`$ and $`𝖤`$ are convolutions with finite measures; they commute with each other and with $`\partial_i,\partial_j`$, so $`(1-𝖤)𝖰_P`$ is a bounded projection of $`Z_d^c(ℂ)`$. The estimate of $`\|\Phi f\|_\infty`$ is right, even with the factor $`\frac14`$. The image of $`\Phi`$ is $`(1-𝖤)𝖰_P`$(polynomials), dense in the closed space $`(1-𝖤)𝖰_PZ_d^c(ℂ)`$.

### 3.6 Theorem 11.5

- **(a), orbits.** If an orbit is open, it is compact and open in the connected sphere, so $`\Sigma`$ is a point. Hence $`\dim\,V\ge1`$ otherwise, and the maximal orbit dimension is $`d-2`$. The points with orbits of maximal dimension are dense ($`X\mapsto X\xi`$ on the Lie algebra is linear in $`\xi`$, so its rank is maximal off a proper analytic set). They are dense in every slice too, because the tube is open and invariant.
- **(a), slices.** Only dimension and compactness are used, so $`G`$ and $`G_\xi`$ need not be connected. An orbit of $`G_\xi`$ in a sphere of $`V`$ which has the full dimension $`\dim\,V-1`$ is open and compact. For $`\dim\,V\ge2`$ the spheres are connected, also the circle for $`\dim\,V=2`$. For $`\dim\,V=1`$ the sphere is $`S^0`$, and $`V/G_\xi`$ is $`[0,\infty)`$ or $`ℝ`$, depending on whether $`G_\xi`$ contains $`v\mapsto-v`$.
- **(a), metric.** On an interval, a shortest curve from $`p`$ to $`q`$ passes every point between them. So the metric is additive and $`\Sigma`$ is isometric to $`[0,\ell]`$. (4.1) is right because $`\cos`$ decreases on $`[0,\pi]`$. The sector is right up to $`\ell=\pi`$ (a half plane). The bi-Lipschitz constants for the circle are $`1`$ and $`\lambda`$.
- **(a), end.** $`\mathrm{Lip}_0([0,\infty))\cong L^\infty`$ by $`f\mapsto f'`$. Kaufmann's Corollary 3.5 is stated for an arbitrary subset of $`ℝ^n`$ with nonempty interior and is quoted correctly.
- **(b).** $`\lambda^{-1}f(\lambda x)`$ is bounded in $`\lambda`$ by $`\mathrm{Lip}(f)|x|`$; the invariance of $`𝖬`$ gives homogeneity. $`s\,\angle(\xi,\zeta)\le\frac\pi2s|\xi-\zeta|\le\frac\pi2|x-y|`$ is right. So $`ℋ\cong W^{1,\infty}(S^2)`$. The last steps are right, with F3.

### 3.7 Section 5

1. The example is right. $`i_1(f)=[(f,0)]`$ and $`i_2(g)=[(0,g)]`$ are isomorphisms onto closed subspaces, because $`\|[(f,0)]\|\ge\frac12\|f\|`$, and $`i_1(f)=i_2(g)`$ if and only if $`f=g\in Z`$. "Intersection of $`k`$ spaces" is informal, because the $`k`$ seminorms have different null spaces.
2. Right: restrict the functionals to the complemented subspace.
3. Right: $`ℤ^d\cap\mathrm{span}(a,b)`$ is a direct summand of rank $`2`$.
4. See F6.

### 3.8 Proposition A

- *Step 1.* All identities are right (also checked with a computer algebra system). $`E(u)=0`$ on a connected open set gives a rigid motion, also if the set is not simply connected. $`u`$ has compact support and is a sum of convolutions of finite measures with first derivatives of $`\frac1{2\pi}\log|x|`$, which are locally integrable; so $`u\in L^1`$.
- *Step 2.* $`E(u_j)`$ is carried by $`\Gamma`$, so $`u_j`$ is a rigid motion in the interior $`\Omega`$ and $`0`$ in the exterior. As $`|\Gamma|=0`$, $`u_j=r𝟏_\Omega`$ as an element of $`L^1`$. $`ℋ^1(\partial\Omega)<\infty`$ implies finite perimeter (Federer), so the product rule gives $`Du_j`$ completely: there is no other part on $`\Gamma`$ than the one on $`\partial^*\Omega`$. $`|r\odot\nu|^2=\frac12(|r|^2+(r\cdot\nu)^2)\ge\frac12|r|^2`$. The Gauss–Green formula and the constant $`(1+\frac1{\sqrt2})\sqrt2=1+\sqrt2`$ are right. A disc that rotates about its centre attains the constant.
- *Step 3.* The total variation is lower semicontinuous under weak convergence in $`L^2`$. Bounded sets of measures are metrizable in the weak* topology, so sequences suffice. $`u'-u\in L^2(ℝ^2)`$ is a rigid motion, hence $`0`$.
- *Ornstein's theorem.* Faraco–Guerra, Theorem 5, is stated for bounded open $`\Omega\subsetℝ^2`$ and $`\varphi\in C_c^\infty(\Omega,ℝ^2)`$: the inequality implies $`P_1=T\circ P_2`$ with a linear $`T`$. Kirchheim–Kristensen, Theorem 1.3, says the same with coefficients. $`D`$ is not a linear function of $`E`$ (rotations), so both apply.
- *"What this says", (1).* $`u_i=\int\pm𝟏_{\{\ldots\}}\,d\lambda`$ with smooth level sets, $`|e_i\odot\nu|\le1`$, and $`\int|\nabla u_1|+|\nabla u_2|\le\sqrt2\int|Du|`$. Right.
- *(2)* The jump across a side is $`hE(u)e+O(h^2)`$. The mass is at most $`\sum_Qh^2(|Ee_1|+|Ee_2|)+o(1)\le\sqrt2\|M\|+o(1)`$. A connected graph has a closed walk through every edge twice. For winding numbers, $`|D|w||\le|Dw|`$ and the product rule give $`1+\sqrt2`$ again. All sentences are right.
- *Remark.* The proposition also excludes *integrals* of simple relations with the bound for the mass, because such an integral is a weak* limit of finite sums of the same kind.

### 3.9 Proposition B

$`f`$ is Lipschitz with a constant at most $`((L/R_0)^2+1)^{1/2}`$. On $`B(se\pm2R_0e',R_0)`$ with $`|s|\le L-R_0`$ we have $`f=\ell_{\pm e}`$. The balls of radius $`r_0`$ cover convex open neighbourhoods of the two segments, so the bound for $`\nabla u\mp e`$ gives an increase of at least $`2(1-\varepsilon-\eta)(L-R_0)`$ on the first segment and a decrease of the same size on the second. This contradicts $`|D(s)|\le4R_0A`$ as soon as $`L/R_0>1+\frac{2A}{1-\varepsilon-\eta}`$. The map $`\tau`$ need not be linear or invariant under translations. No hypothesis can be dropped: the identity violates only (a), $`\tau=0`$ violates only (b), $`\tau(h)=h/\max(1,\|h\|)`$ violates only (c), and truncation shows that $`m\ge2`$ is needed. "What this says" is right. (If $`\tau`$ is random and only its *law* is local, one can apply the proposition to the expectation of $`\tau(h)`$; so such rules are excluded, too.) The credit fits: at the beginning of Section 4 of ECCC TR12-075 a function is built that looks like one function around $`y`$ and like another one around $`x`$.

### 3.10 General points

- *Order of the choices.* 11.1(c): $`U`$, then $`\lambda,B_0,B_1`$, then $`\omega`$, then $`\xi_r,f_r,h`$; the functions $`a,\beta`$ and the functional $`\ell`$ are arbitrary afterwards. Proposition A: $`C`$, then $`u`$, then the sequence. Proposition B: $`\tau,A,R_0,r_0,\varepsilon,\eta`$, then $`L`$, then $`f`$. No constant is used before it is chosen, and there is no circular dependence.
- *Hidden assumptions.* None, except the trivial ones in F11.
- *Attempts to break the statements.* Divisors with complex and irrational coefficients; families with $`T'_j(m_s)=0`$ for all $`j`$; pencils of quadratic forms; $`C_n`$, dihedral groups, $`O(m)\times O(d-m)`$, and $`SO(3)`$ on $`ℝ^5`$, where $`\ell=\pi/3`$; rotating discs; self-intersecting polygons. None of them gave a contradiction.

## 4. Second derivation of Theorem 11.1(c), and general $`m`$

This derivation starts from the kernel (1) and the direction $`\omega`$ of (2). Steps (3) to (5) are replaced by an argument in the dual space, without lifts $`f_r`$, subsequences and weak* limits. It is close to Lemma 4.4 of Skvortsov's draft, whose conclusion is of the same kind.

**Notation.** $`\|g\|`$ is the norm of $`C^{𝒯}(𝕋^2)`$. For $`A\in C(𝕋^2;(ℂ^N)^*)`$ and $`F\in L^1(\lambda;(ℂ^N)^*)`$ let

```math
\Phi_{r,A}(g)=\int e^{-\mathrm i\xi_r\cdot x}A(x)\,(T_jg)_j(x)\,dx,\qquad
G_{r,F}(f)=\int e^{-\mathrm i\xi_r\cdot x}F(x,z)B_1(x,z)\nabla f(z)\,d\lambda .
```

These are functionals on $`C^{𝒯}(𝕋^2)`$ and on $`C^{(1)}(K)`$, and $`\|G_{r,F}\|\le C\|F\|_{L^1(\lambda)}`$.

**(α)** *Let $`a`$ be a scalar trigonometric polynomial and $`L`$ a functional with $`L(w(\omega))=0`$. Then $`\|\Phi_{r,aL}\|\to0`$.* The value $`\Phi_{r,aL}(g)`$ is a finite sum of terms $`a_n\mathrm i^kL(w(\zeta_n))\hat g(\zeta_n)`$, $`\zeta_n=\xi_r-2\pi n`$. As $`|w(\zeta_n)||\hat g(\zeta_n)|\le C\|g\|`$, it is at most $`C\sum_n|a_n|\frac{|L(w(\zeta_n))|}{|w(\zeta_n)|}\|g\|`$. The quotients tend to $`|L(w(\omega))|/|w(\omega)|=0`$.

**(β)** *For $`a,L`$ as in (α) and $`\beta\in C^\infty(K)`$ we have $`\|G_{r,a\beta L}\|\to0`$.* By (1), $`\Phi_{r,aL}(U(\beta f))=G_{r,a\beta L}(f)+R_r(f)`$, where $`R_r(f)`$ contains $`f`$ but not $`\nabla f`$. The functionals $`R_r`$ are uniformly bounded on $`C(K)`$. They tend to $`0`$ at every $`f\in C(K)`$, by the Riemann–Lebesgue lemma, because the first marginal of $`\lambda`$ has a bounded density. So they tend to $`0`$ uniformly on compact subsets of $`C(K)`$, in particular on the unit ball of $`C^{(1)}(K)`$. With (α) the assertion follows.

**(γ)** *$`\|G_{r,F}\|\to0`$ for every $`F\in L^1(\lambda;(ℂ^N)^*)`$ with $`F(w(\omega))=0`$.* The sums of the functions $`a\beta L`$ are dense in this space, and $`\|G_{r,F}\|\le C\|F\|_{L^1(\lambda)}`$.

**(δ)** *Let $`L_0(w(\omega))=1`$. Then $`\|G_{r,L_0}\|\to0`$.* Let $`P^\perp(x,z)`$ be the orthogonal projection onto $`(\mathrm{ran}\,B_1(x,z))^\perp`$. It is a Borel function, as the limit of $`\varepsilon(\varepsilon+B_1B_1^*)^{-1}`$ for $`\varepsilon\to0`$. Let $`\ell_{x,z}(v)=\langle v,P^\perp w(\omega)\rangle/|P^\perp w(\omega)|^2`$. By (2) this is defined $`\lambda`$-almost everywhere, $`\ell_{x,z}B_1(x,z)=0`$ and $`\ell_{x,z}(w(\omega))=1`$. Let $`\Omega_M=\{|\ell_{x,z}|\le M\}`$ and $`F_M=𝟏_{\Omega_M}(L_0-\ell_{x,z})`$. Then $`F_M(w(\omega))=0`$ and $`F_MB_1=𝟏_{\Omega_M}L_0B_1`$. By (γ), $`\limsup_r\|G_{r,L_0}\|\le C\lambda(\Omega_M^c)`$, and this tends to $`0`$ for $`M\to\infty`$.

**(ε)** *End.* As in (β), with $`a=\beta=1`$, (1) and (δ) give $`\|U^*\Phi_{r,L_0}\|\to0`$. But the functions $`g_r=|\xi_r|^{-k}e^{\mathrm i\xi_r\cdot x}`$ are bounded in $`C^{𝒯}(𝕋^2)`$, and $`\Phi_{r,L_0}(g_r)=\mathrm i^kL_0(w(\xi_r/|\xi_r|))\to\mathrm i^k`$. So $`\|\Phi_{r,L_0}\|\ge c>0`$ for large $`r`$. Hence $`U^*`$ is not bounded below, and $`U`$ is not onto. $`\square`$

**Lemma.** *$`C^{(1)}(𝕋^2)^m\cong C^{(1)}(𝕋^2)`$ for all $`m\ge1`$.* (I give a proof, because I have no reference at hand. [FS], Section 5, Remark 5, has the analogue for $`W^{1,\infty}(𝕋^2)`$.)

*Proof.* Let $`X=C^{(1)}(𝕋^2)`$, let $`𝖣`$ be the closed unit disc, and let $`E`$ be a bounded linear extension operator from $`C^{(1)}(𝖣)`$ to the $`C^1`$ functions with compact support in the interior of $`2𝖣`$. Let $`p\in𝕋^2`$, $`\rho_n=c4^{-n}`$ with a small $`c`$, and $`p_n=p+16\rho_ne_1`$. The discs $`p_n+2\rho_n𝖣`$ are disjoint, and $`p_n+3\rho_ne_2`$ lies in none of them. For $`h=(h_n)\in c_0(C^{(1)}(𝖣))`$ and $`g\in X`$ let

```math
𝖠(h)=\sum_n\rho_n(Eh_n)\Bigl(\frac{\cdot-p_n}{\rho_n}\Bigr),\qquad
(𝖡g)_n(y)=\frac{g(p_n+\rho_ny)-g(p_n+3\rho_ne_2)}{\rho_n}-\nabla g(p)\cdot(y-3e_2).
```

$`𝖠(h)\in X`$, because the supports are disjoint and $`\|h_n\|\to0`$. $`𝖡g\in c_0(C^{(1)}(𝖣))`$, because $`\nabla g`$ is continuous at $`p`$. $`𝖠(h)`$ vanishes at $`p_n+3\rho_ne_2`$, and its gradient vanishes at $`p`$. So $`𝖡𝖠=\mathrm{id}`$, and $`X\cong c_0(C^{(1)}(𝖣))\oplus Z`$. Charts and a partition of unity give $`C^{(1)}(𝖣)^M\cong X\oplus W`$ for some $`M`$. So $`c_0(C^{(1)}(𝖣))\cong c_0(C^{(1)}(𝖣)^M)\cong c_0(X)\oplus c_0(W)`$. Hence $`X\cong c_0(X)\oplus Z'`$, and $`X\oplus X\cong X\oplus c_0(X)\oplus Z'\cong c_0(X)\oplus Z'\cong X`$. $`\square`$

## 5. The nine lines

| Line | Result |
|---|---|
| 1 (open cases) | Right. By Theorem 4 of `NOTE-NUMBER-OF-SCALES.md` $`(k,3)`$ with $`k\ge2`$ contains $`(2,2)`$, and $`(k,d)`$ with $`d\ge4`$ contains $`(1,3)`$. The pairs $`(k,2)`$, $`k\ge3`$, are minimal in this order too; "not compared" covers this. Theorem 4 is stated for $`W^{k,\infty}(𝕋^d)`$; for the biduals $`C^{(k)}(𝕋^d)^{**}`$ themselves [FS], Theorem 9.2, gives the same directly and could be cited as well. |
| 2 (closed curves) | The statement is right; the bracket is false for the whole of [R]: **F2**. |
| 3 (law) | Right. Proposition G is for strands $`I\toℝ`$. |
| 4 (crossing) | Right; for the reference see F12. The example with functions of $`x_3`$ is right. |
| 5, 6 (local rules) | Right, and not stronger than Proposition B: a rule that leaves functions with small slopes unchanged satisfies (b), after scaling, with $`\eta=0`$. |
| 7 (derivatives) | Right (Proposition 9.3; Theorem 36 of Curcă and Wojciechowski). For $`k=2`$ one can add G. M. Henkin, as the sheet does. |
| 8 (splitting for $`k=2`$) | Right, with "in general" and "at most a fixed constant times". |
| 9 | Right as a marked heuristic remark. |

"None of this is evidence for a negative answer" is kept: it stands in the heading, and lines 6 and 9 do not contradict it. Apart from the bracket in line 2, no line is stronger than what is proved.

**Proposal: a shorter version (seven lines).** Here "(1)" is item (1) of the list "Our progress" on the sheet.

> **Obstacles** (where the proof for $`(k,d)=(1,2)`$ stops; none of this is evidence for a negative answer)
> 1. A positive answer for any pair $`(k,d)`$ with $`d\ge3`$ would give one for $`(1,3)`$ or for $`(2,2)`$.
> 2. *$`d\ge3`$, $`k=1`$.* The reduction to closed curves works in every dimension; two later steps use the plane.
> 3. In squares that are crossed by nearly parallel curves the proof uses a stochastic law. It is proved for one variable across the curves; for $`d=3`$ there are two, and we have no such law.
> 4. In the plane, two curves that cross a small square in different directions meet near it. So a function that is almost constant along both has almost the same values on both. In $`ℝ^3`$ they need not meet: a function of $`x_3`$ is constant on every line parallel to $`e_1`$ or $`e_2`$.
> 5. In one variable one can bound the slopes of a function, and keep functions with small slopes, by truncating the derivative, which is a local rule. In two or more variables no rule with a finite range does this (`NOTE-OBSTACLES.md`, Proposition B; the idea is known: P. Awasthi, M. Jha, M. Molinaro, S. Raskhodnikova, ECCC TR12-075). But a law for $`d\ge3`$ need not come from a local rule.
> 6. *$`k\ge2`$, $`d=2`$.* The derivatives of order $`k-1`$ embed $`W^{k,\infty}(𝕋^2)`$, up to constants, into $`W^{1,\infty}(𝕋^2;ℝ^k)`$, which has the DPP by (1). But the image is not complemented (G. M. Henkin for $`k=2`$; E. Curcă and M. Wojciechowski), and closed subspaces need not inherit the DPP.
> 7. For $`k=1`$ a vanishing sum of functionals splits into closed curves without loss of mass. For $`k=2`$ there is in general no splitting into *simple* closed curves with a total mass of at most a fixed constant times the given one: it would give Korn's inequality in $`L^1`$, which is false by a theorem of D. Ornstein (`NOTE-OBSTACLES.md`, Proposition A). Other elementary pieces are not excluded.

Lines 1 and 6 repeat what the sheet already says under "What stays open", and line 2 repeats a sentence of "Idea of the proof". If space is short, lines 3, 4, 5 and 7 are enough.

## 6. Literature and novelty

**Is a claim of novelty too strong?** The texts claim little. [HF] says itself that its spaces are not new as Banach spaces. Too strong is only the silence about known parts, that is F1, F4 and F5. After these corrections I know no source for the following:
- Proposition 11.2 and Theorem 11.1(b) for divisors with other linear factors than $`\partial_1,\partial_2`$ (a small step from [KMS]), Corollary 11.3 and Theorem 11.4;
- the combination of facts in Theorem 11.5(a), and in (b) the combination of the two known parts with Kaufmann's theorem;
- Propositions A and B in this form.

All of them are short consequences of known facts. I searched in open sources for spaces generated by families of derivatives, quotients of $`C^{(1)}(𝕋^2)`$, invariant and positively homogeneous Lipschitz functions, fields with $`\mathrm{div}\,\mathrm{div}\,M=0`$, functions of bounded deformation, and local filters. Such a search is limited and cannot prove novelty. So "probably new" is the most that one should say.

**Opened, at the places I cite.**
- A. Skvortsov: Zenodo 25092722 (introduction, Section 3.1, and all of Section 4), Hexagon 2612.01236v1, Hexagon 2612.00965v1.
- S. Hamad, Hexagon 2611.01083v1: abstract page only.
- [KMS], arXiv:1209.2078v2: introduction, Proposition 1.6, Sections 1.4 and 2.1. The credits in [HF] to Kislyakov and Maksimov agree with its introduction.
- A. Tselishchev, arXiv:2001.04456v1: Theorems 1, 2; arXiv:2104.03104v1: abstract.
- M. Cúth, M. Doucha, arXiv:2104.11519v1: Theorem A, Lemma 3.2, Lemma 4.2, Theorem 4.5. The credits in [HF] are right.
- P. L. Kaufmann, arXiv:1403.6605v2: Theorems 3.1, 3.6, 3.7, Corollaries 3.3, 3.5.
- F. Albiac, J. L. Ansorena, M. Cúth, M. Doucha, arXiv:2005.06555v2: Theorem 4.21. R. J. Aliaga, arXiv:2612.39652v1 (23 December 2026): the paragraph after Corollary 6.3, on spheres.
- A. Mandal, arXiv:2512.04454v1: Propositions 3.5 and 3.7; arXiv:2609.25931v1: introduction, Sections 3.4 and 4.1. Neither paper mentions the DPP or Kaufmann's theorem. I did not see the thesis.
- D. Faraco, A. Guerra, arXiv:2006.09060v2: Theorem 5. B. Kirchheim, J. Kristensen, arXiv:1505.04654v1: Theorem 1.3.
- E. Curcă, M. Wojciechowski, arXiv:2604.23161v1: Theorem 36.
- P. Awasthi, M. Jha, M. Molinaro, S. Raskhodnikova, ECCC TR12-075: beginning of Section 4.
- The papers in F13, at the places named there. I found no source that states Proposition A.

**Not opened.** The papers of Ornstein (1962) and Henkin (1967). Kislyakov and Maksimov (2005): I read only the abstract, because the servers with the text did not answer. Their second paper is known to me only through [KMS].

## 7. Computer checks (no proofs)

The scripts and logs are `exact.py`, `checks.py` and the two files `.log` in `checks/homogeneous-families-and-obstacles/`.

- *Exact:* the identities of Proposition A, Step 1; $`|r\odot\nu|^2`$; the constant $`1+\sqrt2`$ for the disc; the jump $`hE(u)e+O(h^2)`$; the identity in Corollary 11.3; the symbol of $`𝖰`$ for all products of at most four out of seven linear forms with rational, Gaussian and irrational coefficients. No error.
- *Numerical:* (4.1) and the bi-Lipschitz constants for the rotation groups $`C_n`$, $`n=1,2,3,5,12`$; the orbit space of $`SO(3)`$ on $`ℝ^5`$; the Lipschitz bound in 11.5(b); 2000 random complex pencils; the estimate for $`\Phi`$ in 11.4; the constant $`1+\sqrt2`$ for random polygons, also with self-intersections; the masses on square grids (quotient $`1.262\le\sqrt2`$ in one example). All agree with the texts.

## 8. Limits

- Theorem Q′ and the numbered statements of the background notes were not audited.
- Ornstein's theorem, the slice theorem and Milutin's theorem are used as quoted theorems.
- Nothing here decides a case $`(k,d)`$ with $`k\ge2`$ or $`d\ge3`$.
